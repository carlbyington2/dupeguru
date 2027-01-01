# Copyright 2017 Virgil Dupras
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import heapq
import itertools
import os
from xml.etree import ElementTree as ET
from defusedxml.ElementTree import parse as safe_parse
import logging
from pathlib import Path

from dupeguru.hscommon.jobprogress import job
from dupeguru.hscommon.util import FileOrPath
from dupeguru.hscommon.trans import trn

from dupeguru.core import fs

__all__ = [
    "Directories",
    "DirectoryState",
    "AlreadyThereError",
    "InvalidPathError",
    "UnreachablePathError",
]


def _real_path(path) -> str:
    """``path`` with its links resolved, in the form used to compare it with other folders."""
    return os.path.normcase(os.path.realpath(path))


def _is_through_link(path) -> bool:
    return _real_path(path) != os.path.normcase(os.path.abspath(path))


class DirectoryState:
    """Enum describing how a folder should be considered.

    * DirectoryState.Normal: Scan all files normally
    * DirectoryState.Reference: Scan files, but make sure never to delete any of them
    * DirectoryState.Excluded: Don't scan this folder
    """

    NORMAL = 0
    REFERENCE = 1
    EXCLUDED = 2


class AlreadyThereError(Exception):
    """The path being added is already in the directory list"""


class InvalidPathError(Exception):
    """The path being added is invalid"""


class UnreachablePathError(InvalidPathError):
    """The path being added can't be probed at all

    We don't know whether it exists: it might be a disconnected network share, or a folder
    we don't have the permission to access.
    """


class Directories:
    """Holds user folder selection.

    Manages the selection that the user make through the folder selection dialog. It also manages
    folder states, and how recursion applies to them.

    Then, when the user starts the scan, :meth:`get_files` is called to retrieve all files (wrapped
    in :mod:`core.fs`) that have to be scanned according to the chosen folders/states.
    """

    # ---Override
    def __init__(self, exclude_list=None):
        self._dirs = []
        # {path: state}
        self.states = {}
        # The paths get_state() put in states with their default state, the exclude list's, as
        # opposed to a state set by hand or loaded: forget_default_states() drops them when the
        # exclude list changes.
        self._default_states = set()
        self._exclude_list = exclude_list
        # For the order of the links that _get_files() has still to walk.
        self._link_counter = itertools.count()
        #: The symlinks to files that the last :meth:`get_files` met, by the real path of
        #: their target (``os.path.normcase``-d): the scan skips them, and the results
        #: mark their targets.
        self.symlinks = {}

    def __contains__(self, path):
        for p in self._dirs:
            if path == p or p in path.parents:
                return True
        return False

    def __delitem__(self, key):
        self._dirs.__delitem__(key)

    def __getitem__(self, key):
        return self._dirs.__getitem__(key)

    def __len__(self):
        return len(self._dirs)

    # ---Private
    def _default_state_for_path(self, path):
        # New logic with regex filters
        if self._exclude_list is not None and self._exclude_list.mark_count > 0:
            # We iterate even if we only have one item here
            for denied_path_re in self._exclude_list.compiled:
                if denied_path_re.match(str(path.name)):
                    return DirectoryState.EXCLUDED
            return DirectoryState.NORMAL
        # Override this in subclasses to specify the state of some special folders.
        if path.name.startswith("."):
            return DirectoryState.EXCLUDED
        return DirectoryState.NORMAL

    def _scan_priority(self, path):
        """Of several links to the same folder, only one is walked: the one with the lowest value."""
        order = (DirectoryState.REFERENCE, DirectoryState.NORMAL, DirectoryState.EXCLUDED)
        return order.index(self.get_state(Path(path)))

    def _add_linked(self, linked, path):
        # ``linked`` is a heap. The counter keeps the links with the same priority in order.
        heapq.heappush(linked, (self._scan_priority(path), next(self._link_counter), path))

    def _references_through_links(self):
        """The folders set to Reference by hand whose path goes through a link."""
        return [
            path
            for path, state in self.states.items()
            if state == DirectoryState.REFERENCE and path in self and _is_through_link(path)
        ]

    def _get_files(self, from_path, fileclasses, j, walked=None, linked=None):
        # Directory links (junctions on Windows, symlinks elsewhere) are followed, so a
        # link pointing back into one of its own parents makes this walk loop until the
        # interpreter stack overflows (#1188, #1275, #1430). Deep trees can exhaust the
        # stack as well, so walk iteratively and skip directories already handled.
        # A folder reached through a symlink or a junction is the same folder as its target:
        # walking both would list each of its files twice, and the scan would then offer to
        # delete a file as a duplicate of itself. ``walked`` holds the real path of each folder
        # walked, and whether it was excluded: that must not keep us from walking it through a
        # link that isn't. The folders behind links wait in ``linked`` until everything else is
        # walked, so that a file keeps its own path when it can be reached without a link.
        # get_files() shares both between the added folders; on its own, a walk ends with
        # the folders behind its links.
        if walked is None:
            walked = set()
        own_linked = linked is None
        if own_linked:
            linked = []
        stack = [from_path]
        while stack or (own_linked and linked):
            current_path = stack.pop() if stack else heapq.heappop(linked)[-1]
            root_path = Path(current_path)
            state = self.get_state(root_path)
            try:
                real_path = _real_path(current_path)
            except OSError:
                real_path = None
            if real_path is not None:
                walk_key = (real_path, state == DirectoryState.EXCLUDED)
                if walk_key in walked:
                    continue
                walked.add(walk_key)
            try:
                with os.scandir(current_path) as iter:
                    # if we have no un-excluded dirs under this directory skip going deeper
                    skip_dirs = state == DirectoryState.EXCLUDED and not any(
                        p.parts[: len(root_path.parts)] == root_path.parts for p in self.states
                    )
                    count = 0
                    subdirs = []
                    for item in iter:
                        j.check_if_cancelled()
                        try:
                            if item.is_dir():
                                if skip_dirs:
                                    continue
                                if fs.is_link(item):
                                    self._add_linked(linked, item.path)
                                else:
                                    subdirs.append(item.path)
                                continue
                            if item.is_symlink():
                                target = os.path.normcase(os.path.realpath(item.path))
                                self.symlinks.setdefault(target, []).append(item.path)
                            if state == DirectoryState.EXCLUDED:
                                continue
                            # File excluding or not
                            if (
                                self._exclude_list is None
                                or not self._exclude_list.mark_count
                                or not self._exclude_list.is_excluded(str(current_path), item.name)
                            ):
                                file = fs.get_file(item, fileclasses=fileclasses)
                                if file:
                                    file.is_ref = state == DirectoryState.REFERENCE
                                    count += 1
                                    yield file
                        except (OSError, fs.InvalidPath):
                            pass
                    logging.debug(
                        "Collected %d files in folder %s",
                        count,
                        str(root_path),
                    )
                    # Reversed so subdirectories are walked in the order scandir() listed them.
                    stack.extend(reversed(subdirs))
            except OSError:
                pass

    def _get_folders(self, from_folder, j, real_path, listed, references):
        # Links in folders aren't followed here, but the added folders can lead to the same one
        # through links. Listed twice, it would be a duplicate of itself, and deleting it would
        # delete the one to keep. ``listed`` holds the real paths of the folders already listed,
        # and ``references`` those set to Reference through a link, with their own path.
        j.check_if_cancelled()
        try:
            for subfolder in from_folder.subfolders:
                subfolder_real_path = real_path / os.path.normcase(subfolder.path.name)
                yield from self._get_folders(subfolder, j, subfolder_real_path, listed, references)
            state = self.get_state(from_folder.path)
            if state != DirectoryState.EXCLUDED and real_path not in listed:
                listed.add(real_path)
                from_folder.is_ref = state == DirectoryState.REFERENCE or any(
                    self.get_state(path / real_path.relative_to(real_reference)) == DirectoryState.REFERENCE
                    for real_reference, path in references
                    if real_path.is_relative_to(real_reference)
                )
                logging.debug("Yielding Folder %r state: %d", from_folder, state)
                yield from_folder
        except (OSError, fs.InvalidPath):
            pass

    # ---Public
    def add_path(self, path):
        """Adds ``path`` to self, if not already there.

        Raises :exc:`AlreadyThereError` if ``path`` is already in self. If path is a directory
        containing some of the directories already present in self, ``path`` will be added, but all
        directories under it will be removed. Can also raise :exc:`InvalidPathError` if ``path``
        does not exist, or its :exc:`UnreachablePathError` subclass if we can't even tell whether
        it exists.

        :param Path path: path to add
        """
        if path in self:
            raise AlreadyThereError()
        try:
            if not path.exists():
                raise InvalidPathError(f"'{path}' does not exist")
        except OSError as e:
            # Path.exists() only swallows a handful of "not found" errors. Anything else
            # (unreachable network share, unauthenticated SMB guest access, permission
            # denied, ...) propagates and would otherwise crash our callers.
            raise UnreachablePathError(f"'{path}' could not be probed: {e}") from e
        self._dirs = [p for p in self._dirs if path not in p.parents]
        self._dirs.append(path)

    @staticmethod
    def get_subfolders(path):
        """Returns a sorted list of paths corresponding to subfolders in ``path``.

        :param Path path: get subfolders from there
        :rtype: list of Path
        """
        try:
            subpaths = [p for p in path.glob("*") if p.is_dir()]
            subpaths.sort(key=lambda x: x.name.lower())
            return subpaths
        except OSError:
            return []

    def get_files(self, fileclasses=None, j=job.nulljob):
        """Returns a list of all files that are not excluded.

        Returned files also have their ``is_ref`` attr set if applicable.
        """
        if fileclasses is None:
            fileclasses = [fs.File]
        self.symlinks = {}
        file_count = 0
        walked = set()
        linked = []
        # The added folders reached without a link first, as with the folders found in them. But before
        # those, the ones set to Reference through a link: walked without the link, their files
        # wouldn't be protected.
        paths = self._references_through_links()
        paths += sorted(self._dirs, key=lambda path: (_is_through_link(path), self._scan_priority(path)))
        while paths or linked:
            path = paths.pop(0) if paths else heapq.heappop(linked)[-1]
            for file in self._get_files(path, fileclasses, j, walked, linked):
                file_count += 1
                if not isinstance(j, job.NullJob):
                    j.set_progress(
                        -1,
                        trn(
                            "Collected {file_count} file to scan",
                            "Collected {file_count} files to scan",
                            file_count,
                        ).format(file_count=file_count),
                    )
                yield file

    def get_folders(self, folderclass=None, j=job.nulljob):
        """Returns a list of all folders that are not excluded.

        Returned folders also have their ``is_ref`` attr set if applicable.
        """
        if folderclass is None:
            folderclass = fs.Folder
        folder_count = 0
        listed = set()
        references = [(Path(_real_path(path)), path) for path in self._references_through_links()]
        # As in get_files(), a folder is listed under its own path when it can be.
        for path in sorted(self._dirs, key=lambda path: (_is_through_link(path), self._scan_priority(path))):
            from_folder = folderclass(path)
            for folder in self._get_folders(from_folder, j, Path(_real_path(path)), listed, references):
                folder_count += 1
                if not isinstance(j, job.NullJob):
                    j.set_progress(
                        -1,
                        trn(
                            "Collected {folder_count} folder to scan",
                            "Collected {folder_count} folders to scan",
                            folder_count,
                        ).format(folder_count=folder_count),
                    )
                yield folder

    def get_state(self, path):
        """Returns the state of ``path``.

        :rtype: :class:`DirectoryState`
        """
        # direct match? easy result.
        if path in self.states:
            return self.states[path]
        state = self._default_state_for_path(path)
        # Save non-default states in cache, necessary for _get_files()
        if state != DirectoryState.NORMAL:
            self.states[path] = state
            self._default_states.add(path)
            return state
        # find the longest parent path that is in states and return that state if found
        # NOTE: path.parents is ordered longest to shortest
        for parent_path in path.parents:
            if parent_path in self.states:
                return self.states[parent_path]
        return state

    def has_set_state_below(self, path: Path) -> bool:
        """Whether a folder below ``path`` was set to Reference or Excluded.

        Only states set by hand count. :meth:`get_state` also keeps in :attr:`states` the folders
        the exclude list excludes, which are recognisable by their state being their default.
        """
        return any(
            state in (DirectoryState.REFERENCE, DirectoryState.EXCLUDED)
            and path in p.parents
            and state != self._default_state_for_path(p)
            for p, state in self.states.items()
        )

    def has_any_file(self):
        """Returns whether selected folders contain any file.

        Because it stops at the first file it finds, it's much faster than get_files().

        :rtype: bool
        """
        try:
            next(self.get_files())
            return True
        except StopIteration:
            return False

    def load_from_file(self, infile):
        """Load folder selection from ``infile``.

        :param file infile: path or file pointer to XML generated through :meth:`save_to_file`
        """
        try:
            root = safe_parse(infile).getroot()
        except Exception:
            return
        for rdn in root.iter("root_directory"):
            attrib = rdn.attrib
            if "path" not in attrib:
                continue
            path = attrib["path"]
            try:
                self.add_path(Path(path))
            except AlreadyThereError:
                # Not a failure: the file we're loading has both a folder and one of its
                # subfolders in it, and add_path() legitimately keeps only the parent.
                logging.debug("Directory %s is already covered by another one", path)
            except (InvalidPathError, OSError, ValueError) as e:
                # Don't let a folder that became unavailable since the last session
                # (unplugged drive, disconnected network share, malformed path, ...)
                # prevent the rest of the selection from loading.
                logging.warning("Could not load directory %s from the last session: %s", path, e)
        only_set_by_hand = root.get("states") == "set_by_hand"
        for sn in root.iter("state"):
            attrib = sn.attrib
            if not ("path" in attrib and "value" in attrib):
                continue
            path = Path(attrib["path"])
            state = int(attrib["value"])
            if (
                not only_set_by_hand
                and state == DirectoryState.EXCLUDED
                and self._default_state_for_path(path) == DirectoryState.EXCLUDED
            ):
                # Older versions also saved the folders the exclude list excludes. Loaded as if set
                # by hand, they would stay excluded after the list changes.
                continue
            self.states[path] = state
            self._default_states.discard(path)

    def save_to_file(self, outfile):
        """Save folder selection as XML to ``outfile``.

        :param file outfile: path or file pointer to XML file to save to.
        """
        with FileOrPath(outfile, "wb") as fp:
            # get_state() finds the default states again, with the exclude list of then.
            root = ET.Element("directories", {"states": "set_by_hand"})
            for root_path in self:
                root_path_node = ET.SubElement(root, "root_directory")
                root_path_node.set("path", str(root_path))
            for path, state in self.states.items():
                if path in self._default_states:
                    continue
                state_node = ET.SubElement(root, "state")
                state_node.set("path", str(path))
                state_node.set("value", str(state))
            tree = ET.ElementTree(root)
            tree.write(fp, encoding="utf-8")

    def set_state(self, path, state):
        """Set the state of folder at ``path``.

        :param Path path: path of the target folder
        :param state: state to set folder to
        :type state: :class:`DirectoryState`
        """
        if self.get_state(path) == state:
            return
        for iter_path in list(self.states.keys()):
            if path in iter_path.parents:
                del self.states[iter_path]
                self._default_states.discard(iter_path)
        self.states[path] = state
        self._default_states.discard(path)

    def forget_default_states(self) -> None:
        """Drop the default states :meth:`get_state` kept, for the exclude list has changed.

        Kept, a folder the old list excluded would stay excluded, and as its state would no
        longer be its default, it would count as set by hand in :meth:`has_set_state_below`.
        """
        for path in self._default_states:
            self.states.pop(path, None)
        self._default_states.clear()

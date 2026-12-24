# Copyright 2016 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import logging
import re
import os.path as op
from collections import defaultdict, namedtuple

from dupeguru.hscommon.jobprogress import job
from dupeguru.hscommon.util import rem_file_ext, get_file_ext
from dupeguru.hscommon.trans import tr, trn

from dupeguru.core import engine
from dupeguru.core.zip_scan import (
    DEFAULT_HARD_LIMIT,
    DEFAULT_WARNING_LIMIT,
    ZipAnalyzer,
    is_virtual_file,
    make_readonly_group,
)

# It's quite ugly to have scan types from all editions all put in the same class, but because there's
# there will be some nasty bugs popping up (ScanType is used in core when in should exclusively be
# used in core_*). One day I'll clean this up.


class ScanType:
    FILENAME = 0
    FIELDS = 1
    FIELDSNOORDER = 2
    TAG = 3
    FOLDERS = 4
    CONTENTS = 5

    # PE
    FUZZYBLOCK = 10
    EXIFTIMESTAMP = 11


ScanOption = namedtuple("ScanOption", "scan_type label")

SCANNABLE_TAGS = ["track", "artist", "album", "title", "genre", "year"]

RE_DIGIT_ENDING = re.compile(r"\d+|\(\d+\)|\[\d+\]|{\d+}")


def is_same_with_digit(name, refname):
    # Returns True if name is the same as refname, but with digits (with brackets or not) at the end
    if not name.startswith(refname):
        return False
    end = name[len(refname) :].strip()
    return RE_DIGIT_ENDING.match(end) is not None


def remove_dupe_paths(files):
    # Returns files with duplicates-by-path removed. Files with the exact same path are considered
    # duplicates and only the first file to have a path is kept. In certain cases, we have files
    # that have the same path, but not with the same case, that's why we normalize. However, we also
    # have case-sensitive filesystems, and in those, we don't want to falsely remove duplicates,
    # that's why we have a `samefile` mechanism.
    result = []
    path2file = {}
    for f in files:
        normalized = str(f.path).lower()
        if normalized in path2file:
            try:
                if op.samefile(str(f.path), str(path2file[normalized].path)):
                    continue  # same file, it's a dupe
                else:
                    pass  # We don't treat them as dupes
            except OSError:
                continue  # File doesn't exist? Well, treat them as dupes
        else:
            path2file[normalized] = f
        result.append(f)
    return result


WORD_SCAN_TYPES = {ScanType.FILENAME, ScanType.FIELDS, ScanType.FIELDSNOORDER, ScanType.TAG}


def _words_key(words):
    """``words`` (a list of words, or of lists of words) as a key: equal for equal words."""
    return tuple(tuple(w) if isinstance(w, list) else w for w in words)


class Scanner:
    def __init__(self):
        self.discarded_file_count = 0
        self.zip_problems = []
        self.zip_subset_hints = []
        self.readonly_groups = []

    def _set_incomplete(self):
        self.incomplete = True

    def _getmatches(self, files, j):
        if (
            self.size_threshold
            or self.large_size_threshold
            or self.scan_type
            in {
                ScanType.CONTENTS,
                ScanType.FOLDERS,
            }
        ):
            j = j.start_subjob(1)
            if self.size_threshold:
                files = [f for f in files if f.size >= self.size_threshold]
            if self.large_size_threshold:
                files = [f for f in files if f.size <= self.large_size_threshold]
        if self.scan_type in {ScanType.CONTENTS, ScanType.FOLDERS}:
            return engine.getmatches_by_contents(files, bigsize=self.big_file_size_threshold, j=j)
        else:
            files, kw, j = self._prepare_word_scan(files, j)
            return engine.getmatches(files, j=j, **kw)

    def _prepare_word_scan(self, files, j):
        """Reads the words of ``files`` for a word-based scan type. Returns the files, the keyword
        arguments of :func:`~core.engine.getmatches` and the job to give it."""
        # Shares of the time taken. Merging similar words, in engine.get_word_matches(), takes most of
        # it. Otherwise, reading the words and matching them are both in proportion to the files.
        j = j.start_subjob([1, 9] if self.match_similar_words else [45, 55])
        kw = {}
        kw["match_similar_words"] = self.match_similar_words
        kw["weight_words"] = self.word_weighting
        kw["min_match_percentage"] = self.min_match_percentage
        if self.scan_type == ScanType.FIELDSNOORDER:
            self.scan_type = ScanType.FIELDS
            kw["no_field_order"] = True
        func = {
            ScanType.FILENAME: lambda f: engine.getwords(rem_file_ext(f.name)),
            ScanType.FIELDS: lambda f: engine.getfields(rem_file_ext(f.name)),
            ScanType.TAG: lambda f: [
                engine.getwords(str(getattr(f, attrname)))
                for attrname in SCANNABLE_TAGS
                if attrname in self.scanned_tags
            ],
        }[self.scan_type]
        # TRANSLATORS: The plural form is chosen by {total}.
        progress_msg = trn(
            "Read metadata from {count} of {total} file",
            "Read metadata from {count} of {total} files",
            len(files),
        )
        for f in j.iter_with_progress(files, progress_msg):
            logging.debug("Reading metadata of %s", f.path)
            f.words = func(f)
        return files, kw, j

    def _get_word_matches(self, files, ignored, j):
        """Matches for a word-based scan type, as ``(matches, identical_sets, matched_files)``.

        Files with exactly the same words are a list that all match each other at 100%, split the
        way :meth:`_split_identical_set` does; a file left out of its list stays, on its own. Only
        one file of each list is compared with the others (see
        :func:`~core.engine.get_word_matches`), so each match stands for every pair of files of its
        two lists, and the rules on pairs of files apply to the lists: kinds of files aren't mixed
        unless allowed, missing files are left out, and two lists can't be together when that
        would put two ref files, or two files of the ignore list, together.

        ``matched_files`` are the files that would have had a match left after these rules, had
        every pair of files been matched: the files that :attr:`discarded_file_count` counts.
        """
        if self.size_threshold or self.large_size_threshold:
            j = j.start_subjob(1)
            if self.size_threshold:
                files = [f for f in files if f.size >= self.size_threshold]
            if self.large_size_threshold:
                files = [f for f in files if f.size <= self.large_size_threshold]
        files, kw, j = self._prepare_word_scan(files, j)
        words2files = defaultdict(list)
        for f in files:
            if f.words:  # without words, a file matches nothing
                words2files[_words_key(f.words)].append(f)
        flags = engine.word_match_flags(**{k: v for k, v in kw.items() if k != "min_match_percentage"})
        lists = []
        matched_files = set()
        for same_words in words2files.values():
            if len(same_words) == 1 or engine.compare(same_words[0].words, same_words[0].words, flags) != 100:
                # Files with the same words that don't match each other at 100%, as an empty field
                # of tags makes them score 0, are matched one by one.
                lists += [[f] for f in same_words]
                continue
            kept, left_out = self._split_identical_set(same_words, ignored)
            lists += kept
            lists += [[f] for f in left_out]
            # Which of them still have one of the others to match.
            for subset in kept:
                if len(subset) > 1:
                    matched_files.update(subset)
            if left_out:
                kinds = defaultdict(list)
                for subset in kept:
                    kinds[self._kind(subset[0])] += subset
                for f in left_out:
                    kinds[self._kind(f)].append(f)
                for f in left_out:
                    if any(self._may_match(f, g, ignored) for g in kinds[self._kind(f)] if g is not f):
                        matched_files.add(f)
                        matched_files.update(g for g in kinds[self._kind(f)] if self._may_match(f, g, ignored))
        matches, identical_sets = engine.get_word_matches(lists, j=j, on_incomplete=self._set_incomplete, **kw)
        list_of = {files[0]: files for files in identical_sets}
        kept_matches = []
        for m in matches:
            first, second = list_of.get(m.first, [m.first]), list_of.get(m.second, [m.second])
            if not self.mix_file_kind and self._kind(m.first) != self._kind(m.second):
                continue
            if self.include_exists_check and not (m.first.exists() and m.second.exists()):
                continue  # a single file: the files of lists exist already
            refs = m.first.is_ref and m.second.is_ref  # a list starts with its ref file
            blocked = refs or (ignored and self._any_ignored(first, second, ignored))
            if not blocked:
                kept_matches.append(m)
                matched_files.update(first)
                matched_files.update(second)
            else:
                # Not together, but the pairs that the rules allow still count as matched.
                for a in first:
                    for b in second:
                        if self._may_match(a, b, ignored):
                            matched_files.add(a)
                            matched_files.add(b)
        return kept_matches, identical_sets, matched_files

    def _kind(self, f):
        return get_file_ext(f.name) if not self.mix_file_kind else None

    @staticmethod
    def _may_match(a, b, ignored):
        """Whether the rules leave the match of ``a`` and ``b``: they aren't both ref files, and not
        a pair of the ignore list."""
        if a.is_ref and b.is_ref:
            return False
        return str(b.path) not in ignored.get(str(a.path), ())

    @staticmethod
    def _any_ignored(first, second, ignored):
        if len(first) > len(second):
            first, second = second, first
        second_paths = {str(f.path) for f in second}
        return any(not ignored.get(str(f.path), set()).isdisjoint(second_paths) for f in first)

    def _get_identical_sets(self, files, j):
        """Lists of files that all match each other at 100%, for the scan types that find them
        directly, or None for the others, which get matches from :meth:`_getmatches`.

        Unlike a match for each pair of them, these lists take time and memory in proportion to the
        number of files. For a Contents scan, see :func:`~core.engine.get_identical_sets`.
        """
        if self.scan_type != ScanType.CONTENTS:
            return None
        j = j.start_subjob(1)
        if self.size_threshold:
            files = [f for f in files if f.size >= self.size_threshold]
        if self.large_size_threshold:
            files = [f for f in files if f.size <= self.large_size_threshold]
        return engine.get_identical_sets(files, bigsize=self.big_file_size_threshold, j=j)

    def _filter_identical_sets(self, identical_sets, ignore_list):
        """Applies to lists of identical files what the scan applies to matches: kinds of files
        aren't mixed unless allowed, missing files are left out, two ref files never match, and
        neither do two files of the ignore list.

        When one file of a pair has to go, the match pairs would have kept the other in the group:
        the ref file, or else the one that comes first.
        """
        ignored = self._ignored_partners(ignore_list)
        result = []
        for files in identical_sets:
            kept, _ = self._split_identical_set(files, ignored)
            result += [subset for subset in kept if len(subset) > 1 and any(not f.is_ref for f in subset)]
        return result

    @staticmethod
    def _ignored_partners(ignore_list):
        """The ignore list as a dict: path -> the paths it is ignored with."""
        ignored = defaultdict(set)
        for first, second in ignore_list or ():
            ignored[first].add(second)
            ignored[second].add(first)
        return ignored

    def _split_identical_set(self, files, ignored):
        """Splits a list of files that all match each other the way the scan would split their
        matches. Returns ``(kept, left_out)``: the lists of files that can still be together, by
        kind of file if kinds can't be mixed, and the existing files that can be with none of them:
        a second ref file, or one ignored with a file kept. Each list starts with its ref file.
        """
        if self.mix_file_kind:
            subsets = [files]
        else:
            by_kind = defaultdict(list)
            for f in files:
                by_kind[get_file_ext(f.name)].append(f)
            subsets = list(by_kind.values())
        kept = []
        left_out = []
        for subset in subsets:
            if self.include_exists_check:
                subset = [f for f in subset if f.exists()]
            refs = [f for f in subset if f.is_ref]
            if len(refs) > 1:
                kept_ref = min(refs, key=lambda f: str(f.path))
                left_out += [f for f in refs if f is not kept_ref]
                subset = [f for f in subset if not f.is_ref or f is kept_ref]
            subset.sort(key=lambda f: not f.is_ref)  # stable, the ref first
            if ignored:
                kept_files = []
                kept_paths = set()
                for f in subset:
                    path = str(f.path)
                    if path in ignored and not ignored[path].isdisjoint(kept_paths):
                        left_out.append(f)
                        continue
                    kept_files.append(f)
                    kept_paths.add(path)
                subset = kept_files
            if subset:
                kept.append(subset)
        return kept, left_out

    @staticmethod
    def _key_func(dupe):
        # Real filesystem objects must always precede read-only archive members.
        return (is_virtual_file(dupe), -dupe.size)

    @staticmethod
    def _tie_breaker(ref, dupe):
        if is_virtual_file(ref) != is_virtual_file(dupe):
            return is_virtual_file(ref)
        refname = rem_file_ext(ref.name).lower()
        dupename = rem_file_ext(dupe.name).lower()
        if "copy" in dupename:
            return False
        if "copy" in refname:
            return True
        if is_same_with_digit(dupename, refname):
            return False
        if is_same_with_digit(refname, dupename):
            return True
        return len(dupe.path.parts) > len(ref.path.parts)

    @staticmethod
    def get_scan_options():
        """Returns a list of scanning options for this scanner.

        Returns a list of ``ScanOption``.
        """
        raise NotImplementedError()

    def get_dupe_groups(self, files, ignore_list=None, j=job.nulljob):
        for f in (f for f in files if not hasattr(f, "is_ref")):
            f.is_ref = False
        files = remove_dupe_paths(files)
        self.incomplete = False
        self.zip_problems = []
        self.zip_subset_hints = []
        self.readonly_groups = []
        zip_matches = []
        if self.scan_zip_contents and self.scan_type == ScanType.CONTENTS:
            analysis = ZipAnalyzer(
                warning_limit=self.zip_warning_limit,
                hard_limit=self.zip_hard_limit,
                threshold_decider=self.zip_threshold_decider,
            ).analyze_files(files, j)
            self.zip_problems = analysis.problems
            self.zip_subset_hints = analysis.subset_hints
            zip_matches = analysis.equivalence_matches
            files.extend(analysis.virtual_members)
        logging.info("Getting matches. Scan type: %d", self.scan_type)
        # Files that all match each other at 100% come as lists, not as a match for each of their
        # pairs, whose number grows with the square of the number of files.
        ignored = self._ignored_partners(ignore_list)
        identical_sets = self._get_identical_sets(files, j)
        sets_filtered = False
        if identical_sets is not None:
            matches = []
        elif self.scan_type in WORD_SCAN_TYPES:
            matches, identical_sets, word_matched_files = self._get_word_matches(files, ignored, j)
            sets_filtered = True
        else:
            identical_sets = []
            matches = self._getmatches(files, j)
        matches.extend(zip_matches)
        logging.info(
            "Found %d matches and %d sets of identical files (%d files)",
            len(matches),
            len(identical_sets),
            sum(len(files) for files in identical_sets),
        )
        j.set_progress(100, tr("Almost done! Fiddling with results..."))
        # In removing what we call here "false matches", we first want to remove, if we scan by
        # folders, we want to remove folder matches for which the parent is also in a match (they're
        # "duplicated duplicates if you will). Then, we also don't want mixed file kinds if the
        # option isn't enabled, we want matches for which both files exist and, lastly, we don't
        # want matches with both files as ref.
        if self.scan_type == ScanType.FOLDERS and matches:
            allpath = {m.first.path for m in matches}
            allpath |= {m.second.path for m in matches}
            sortedpaths = sorted(allpath)
            toremove = set()
            last_parent_path = sortedpaths[0]
            for p in sortedpaths[1:]:
                if last_parent_path in p.parents:
                    toremove.add(p)
                else:
                    last_parent_path = p
            matches = [m for m in matches if m.first.path not in toremove or m.second.path not in toremove]
        if not self.mix_file_kind:
            matches = [m for m in matches if get_file_ext(m.first.name) == get_file_ext(m.second.name)]
        if self.include_exists_check:
            matches = [m for m in matches if m.first.exists() and m.second.exists()]
        # Contents already handles ref checks, other scan types might not catch during scan
        if self.scan_type != ScanType.CONTENTS:
            matches = [m for m in matches if not (m.first.is_ref and m.second.is_ref)]
        if ignore_list:
            matches = [m for m in matches if not ignore_list.are_ignored(str(m.first.path), str(m.second.path))]
        if not sets_filtered:
            identical_sets = self._filter_identical_sets(identical_sets, ignore_list)
        logging.info("Grouping matches")
        groups = engine.get_groups(matches, identical_sets, on_incomplete=self._set_incomplete)
        self.readonly_groups = [make_readonly_group(g) for g in groups if all(is_virtual_file(f) for f in g)]
        groups = [g for g in groups if any(not is_virtual_file(f) for f in g)]
        if self.scan_type in {
            ScanType.FILENAME,
            ScanType.FIELDS,
            ScanType.FIELDSNOORDER,
            ScanType.TAG,
        }:
            if sets_filtered:
                matched_files = word_matched_files
            else:
                matched_files = {m.first for m in matches} | {m.second for m in matches}
            self.discarded_file_count = len(matched_files) - sum(len(g) for g in groups)
        else:
            # Ticket #195
            # To speed up the scan, we don't bother comparing contents of files that are both ref
            # files. However, this messes up "discarded" counting because there's a missing match
            # in cases where we end up with a dupe group anyway (with a non-ref file). Because it's
            # impossible to have discarded matches in exact dupe scans, we simply set it at 0, thus
            # bypassing our tricky problem.
            # Also, although ScanType.FuzzyBlock is not always doing exact comparisons, we also
            # bypass ref comparison, thus messing up with our "discarded" count. So we're
            # effectively disabling the "discarded" feature in PE, but it's better than falsely
            # reporting discarded matches.
            self.discarded_file_count = 0
        groups = [g for g in groups if any(not f.is_ref for f in g)]
        logging.info("Created %d groups" % len(groups))
        for g in groups:
            # Matches come in an order that can change from run to run (contents scans collect
            # files in sets), and files that tie on every rule below keep that order. Putting each
            # group in path order first makes the reference of such files the same in every scan:
            # the first of them by path.
            g.prioritize(lambda f: str(f.path))
            g.prioritize(self._key_func, self._tie_breaker)
        return groups

    # Whether the last scan stopped early, for too many matches or too little memory: what it found is
    # right, but duplicates are missing.
    incomplete = False
    match_similar_words = False
    min_match_percentage = 80
    mix_file_kind = True
    scan_type = ScanType.FILENAME
    scanned_tags = {"artist", "title"}
    size_threshold = 0
    large_size_threshold = 0
    big_file_size_threshold = 0
    word_weighting = False
    include_exists_check = True
    scan_zip_contents = True
    zip_warning_limit = DEFAULT_WARNING_LIMIT
    zip_hard_limit = DEFAULT_HARD_LIMIT
    zip_threshold_decider = None

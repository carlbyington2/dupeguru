# Created By: Virgil Dupras
# Created On: 2006/01/29
# Copyright 2015 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import difflib
import itertools
import logging
import string
from collections import defaultdict, namedtuple
from unicodedata import normalize

from dupeguru.hscommon.util import flatten, multi_replace
from dupeguru.hscommon.trans import trn
from dupeguru.hscommon.jobprogress import job
from dupeguru.core.fs import Folder

(
    WEIGHT_WORDS,
    MATCH_SIMILAR_WORDS,
    NO_FIELD_ORDER,
) = range(3)

JOB_REFRESH_RATE = 100


def progress_message(match_count: int, group_count: int) -> str:
    # TRANSLATORS: Inserted as {from_groups} in "{match_count} matches found {from_groups}".
    from_groups = trn("from {group_count} group", "from {group_count} groups", group_count).format(
        group_count=group_count
    )
    # TRANSLATORS: Scan progress. {from_groups} is the translation of "from {group_count} groups".
    return trn(
        "{match_count} match found {from_groups}",
        "{match_count} matches found {from_groups}",
        match_count,
    ).format(match_count=match_count, from_groups=from_groups)


def contents_progress_message(match_count: int, group_count: int, checked: int, total: int) -> str:
    """The progress message of :func:`get_identical_sets`: :func:`progress_message`, and how many
    of the files are checked: whose contents are known to match others or not."""
    # TRANSLATORS: Scan progress. {matches_found} is the translation of "{match_count} matches found
    # {from_groups}". The plural form is chosen by {total}.
    return trn(
        "{matches_found}, checked {count} of {total} file",
        "{matches_found}, checked {count} of {total} files",
        total,
    ).format(matches_found=progress_message(match_count, group_count), count=checked, total=total)


def getwords(s):
    # We decompose the string so that ascii letters with accents can be part of the word.
    s = normalize("NFD", s)
    s = multi_replace(s, "-_&+():;\\[]{}.,<>/?~!@#$*", " ").lower()
    # logging.debug(f"DEBUG chars for: {s}\n"
    #               f"{[c for c in s if ord(c) != 32]}\n"
    #               f"{[ord(c) for c in s if ord(c) != 32]}")
    # HACK We shouldn't ignore non-ascii characters altogether. Any Unicode char
    # above common european characters that cannot be "sanitized" (ie. stripped
    # of their accents, etc.) are preserved as is. The arbitrary limit is
    # obtained from this one: ord("\u037e") GREEK QUESTION MARK
    s = "".join(
        c
        for c in s
        if (ord(c) <= 894 and c in string.ascii_letters + string.digits + string.whitespace) or ord(c) > 894
    )
    return [_f for _f in s.split(" ") if _f]  # remove empty elements


def getfields(s):
    fields = [getwords(field) for field in s.split(" - ")]
    return [_f for _f in fields if _f]


def unpack_fields(fields):
    result = []
    for field in fields:
        if isinstance(field, list):
            result += field
        else:
            result.append(field)
    return result


def compare(first, second, flags=()):
    """Returns the % of words that match between ``first`` and ``second``

    The result is a ``int`` in the range 0..100.
    ``first`` and ``second`` can be either a string or a list (of words).

    The result is the same whichever of them comes first. With ``MATCH_SIMILAR_WORDS``, a word of
    ``first`` is matched with the most similar word of ``second`` left, which can score differently
    the other way round: the higher of both scores is the result.
    """
    if not (first and second):
        return 0
    if any(isinstance(element, list) for element in first):
        return compare_fields(first, second, flags)
    result = _compare_words(first, second, flags)
    if MATCH_SIMILAR_WORDS in flags:
        result = max(result, _compare_words(second, first, flags))
    return result


def _compare_words(first, second, flags):
    """:func:`compare` for lists of words, in that order."""
    second = second[:]  # We must use a copy of second because we remove items from it
    match_similar = MATCH_SIMILAR_WORDS in flags
    weight_words = WEIGHT_WORDS in flags
    joined = first + second
    total_count = sum(len(word) for word in joined) if weight_words else len(joined)
    match_count = 0
    in_order = True
    for word in first:
        if match_similar and (word not in second):
            similar = difflib.get_close_matches(word, second, 1, 0.8)
            if similar:
                word = similar[0]
        if word in second:
            if second[0] != word:
                in_order = False
            second.remove(word)
            match_count += len(word) if weight_words else 1
    result = round(((match_count * 2) / total_count) * 100)
    if (result == 100) and (not in_order):
        result = 99  # We cannot consider a match exact unless the ordering is the same
    return result


def compare_fields(first, second, flags=()):
    """Returns the score for the lowest matching :ref:`fields`.

    ``first`` and ``second`` must be lists of lists of string. Each sub-list is then compared with
    :func:`compare`.

    The result is the same whichever of them comes first. With ``NO_FIELD_ORDER``, each field of
    ``first`` is paired with the best-matching field of ``second`` left, which can pair them
    differently the other way round: the higher of both scores is the result.
    """
    result = _compare_fields(first, second, flags)
    if NO_FIELD_ORDER in flags:
        result = max(result, _compare_fields(second, first, flags))
    return result


def _compare_fields(first, second, flags):
    """:func:`compare_fields` with the fields of ``first`` paired in their order."""
    if len(first) != len(second):
        return 0
    if NO_FIELD_ORDER in flags:
        results = []
        # We don't want to remove field directly in the list. We must work on a copy.
        second = second[:]
        for field1 in first:
            max_score = 0
            matched_field = None
            for field2 in second:
                r = compare(field1, field2, flags)
                if r > max_score:
                    max_score = r
                    matched_field = field2
            results.append(max_score)
            if matched_field:
                second.remove(matched_field)
    else:
        results = [compare(field1, field2, flags) for field1, field2 in zip(first, second)]
    return min(results) if results else 0


def build_word_dict(objects, j=job.nulljob):
    """Returns a dict of objects mapped by their words.

    objects must have a ``words`` attribute being a list of strings or a list of lists of strings
    (:ref:`fields`).

    The result will be a dict with words as keys, lists of objects as values.
    """
    result = defaultdict(set)
    # Without a message: this is quick, and ``objects`` may be fewer than the files scanned.
    for object in j.iter_with_progress(objects, every=JOB_REFRESH_RATE):
        for word in unpack_fields(object.words):
            result[word].add(object)
    return result


def merge_similar_words(word_dict, j=job.nulljob):
    """Take all keys in ``word_dict`` that are similar, and merge them together.

    ``word_dict`` has been built with :func:`build_word_dict`. Similarity is computed with Python's
    ``difflib.get_close_matches()``, which computes the number of edits that are necessary to make
    a word equal to the other.
    """
    keys = list(word_dict.keys())
    keys.sort(key=len)  # we want the shortest word to stay
    count = len(keys)
    j.start_job(count)
    while keys:
        # Each word is compared to fewer words than the one before, but is as long or longer: the time
        # taken stays about the same.
        j.set_progress(count - len(keys))
        key = keys.pop(0)
        similars = difflib.get_close_matches(key, keys, 100, 0.8)
        if not similars:
            continue
        objects = word_dict[key]
        for similar in similars:
            objects |= word_dict[similar]
            del word_dict[similar]
            keys.remove(similar)
    j.set_progress(max(1, count))


def reduce_common_words(word_dict, threshold, weight=None):
    """Remove all objects from ``word_dict`` values where the object count >= ``threshold``

    ``word_dict`` has been built with :func:`build_word_dict`.

    The exception to this removal are the objects where all the words of the object are common.
    Because if we remove them, we will miss some duplicates!

    :param weight: how many objects each object counts for, when it stands for a list of objects
                   with the same words. 1 for each if None.
    """

    def count(objects):
        return len(objects) if weight is None else sum(weight[o] for o in objects)

    counts = {word: count(objects) for word, objects in word_dict.items()}
    uncommon_words = {word for word, word_count in counts.items() if word_count < threshold}
    for word, objects in list(word_dict.items()):
        if counts[word] < threshold:
            continue
        reduced = set()
        for o in objects:
            if not any(w in uncommon_words for w in unpack_fields(o.words)):
                reduced.add(o)
        if reduced:
            word_dict[word] = reduced
        else:
            del word_dict[word]


# Writing docstrings in a namedtuple is tricky. From Python 3.3, it's possible to set __doc__, but
# some research allowed me to find a more elegant solution, which is what is done here. See
# http://stackoverflow.com/questions/1606436/adding-docstrings-to-namedtuples-in-python


class Match(namedtuple("Match", "first second percentage")):
    """Represents a match between two :class:`~core.fs.File`.

    Regarless of the matching method, when two files are determined to match, a Match pair is created,
    which holds, of course, the two matched files, but also their match "level".

    .. attribute:: first

        first file of the pair.

    .. attribute:: second

        second file of the pair.

    .. attribute:: percentage

        their match level according to the scan method which found the match. int from 1 to 100. For
        exact scan methods, such as Contents scans, this will always be 100.
    """

    __slots__ = ()


def get_match(first, second, flags=()):
    # it is assumed here that first and second both have a "words" attribute
    percentage = compare(first.words, second.words, flags)
    return Match(first, second, percentage)


def getmatches(
    objects,
    min_match_percentage=0,
    match_similar_words=False,
    weight_words=False,
    no_field_order=False,
    j=job.nulljob,
):
    """Returns a list of :class:`Match` within ``objects`` after fuzzily matching their words.

    :param objects: List of :class:`~core.fs.File` to match.
    :param int min_match_percentage: minimum % of words that have to match.
    :param bool match_similar_words: make similar words (see :func:`merge_similar_words`) match.
    :param bool weight_words: longer words are worth more in match % computations.
    :param bool no_field_order: match :ref:`fields` regardless of their order.
    :param j: A :ref:`job progress instance <jobs>`.
    """
    matches, _ = get_word_matches(
        [[o] for o in objects],
        min_match_percentage=min_match_percentage,
        match_similar_words=match_similar_words,
        weight_words=weight_words,
        no_field_order=no_field_order,
        j=j,
    )
    return matches


def word_match_flags(match_similar_words=False, weight_words=False, no_field_order=False):
    """The flags of :func:`compare` for these options of :func:`getmatches`."""
    match_flags = []
    if weight_words:
        match_flags.append(WEIGHT_WORDS)
    if match_similar_words:
        match_flags.append(MATCH_SIMILAR_WORDS)
    if no_field_order:
        match_flags.append(NO_FIELD_ORDER)
    return match_flags


# get_word_matches() stops there, so as not to run out of memory.
MAX_MATCHES = 5000000


def get_word_matches(
    identical_sets,
    min_match_percentage=0,
    match_similar_words=False,
    weight_words=False,
    no_field_order=False,
    j=job.nulljob,
    on_incomplete=None,
):
    """Fuzzily matches the words of lists of objects, the objects of each list having the same words.

    Returns ``(matches, identical_sets)``. Each match is between the first objects of two lists,
    and stands for every pair of objects of these lists: their match percentage depends on their
    words only. The identical sets are the lists of more than one object, whose objects all match
    each other at 100%. A list whose objects don't, as a list of :ref:`fields` with an empty one
    scores 0, is split into objects of their own.

    Objects with the same words are compared once, so the time and memory taken grow with the
    square of the number of different lists of words, not of objects. A word is common when the
    objects having it, counting every object of each list, are many, as with one object per list.

    ``on_incomplete``, if given, is called when the matching stops early, with :data:`MAX_MATCHES`
    matches or out of memory, so that matches are missing.

    The other parameters are those of :func:`getmatches`.
    """
    COMMON_WORD_THRESHOLD = 50
    # Shares of the time taken: preparing the words is quick, unless similar words are merged.
    j = j.start_subjob([8, 2] if match_similar_words else [1, 5])
    sj = j.start_subjob([1, 19] if match_similar_words else 1)
    match_flags = word_match_flags(match_similar_words, weight_words, no_field_order)
    sets = []
    for objects in identical_sets:
        for o in objects:
            if not hasattr(o, "words"):
                o.words = getwords(o.name)
        if len(objects) > 1 and get_match(objects[0], objects[0], match_flags).percentage != 100:
            sets += [[o] for o in objects]
        else:
            sets.append(list(objects))
    weight = {objects[0]: len(objects) for objects in sets}
    word_dict = build_word_dict(list(weight), sj)
    reduce_common_words(word_dict, COMMON_WORD_THRESHOLD, weight)
    if match_similar_words:
        merge_similar_words(word_dict, sj)
    identical_sets = [objects for objects in sets if len(objects) > 1]
    # The objects of a word are compared to each other. Counting words would have the progress race
    # through the rare ones, which mostly come first, and crawl through the common ones.
    j.start_job(sum(len(items) ** 2 for items in word_dict.values()), progress_message(0, 0))
    compared = defaultdict(set)
    result = []
    try:
        word_count = 0
        # This whole 'popping' thing is there to avoid taking too much memory at the same time.
        while word_dict:
            items = word_dict.popitem()[1]
            cost = len(items) ** 2
            while items:
                ref = items.pop()
                compared_already = compared[ref]
                to_compare = items - compared_already
                compared_already |= to_compare
                for other in to_compare:
                    m = get_match(ref, other, match_flags)
                    if m.percentage >= min_match_percentage:
                        result.append(m)
                        if len(result) >= MAX_MATCHES:
                            logging.warning("Too many matches: stopped at %d", len(result))
                            if on_incomplete is not None:
                                on_incomplete()
                            return result, identical_sets
            word_count += 1
            j.add_progress(cost, progress_message(len(result), word_count))
    except MemoryError:
        # This is the place where the memory usage is at its peak during the scan.
        # Just continue the process with an incomplete list of matches.
        del compared  # This should give us enough room to call logging.
        logging.warning("Memory Overflow. Matches: %d. Word dict: %d" % (len(result), len(word_dict)))
        if on_incomplete is not None:
            on_incomplete()
        return result, identical_sets
    return result, identical_sets


def _buckets(files, attrname, after_each=None):
    """Splits ``files`` by the value of their ``attrname`` digest; returns the buckets with more
    than one file. Files whose digest is None never match anything. ``after_each(f)``, if given, is
    called once each file's digest is read."""
    buckets = defaultdict(list)
    for f in files:
        value = getattr(f, attrname)
        if after_each is not None:
            after_each(f)
        if value is not None:
            buckets[value].append(f)
    return [bucket for bucket in buckets.values() if len(bucket) > 1]


# For the progress of get_identical_sets(): what reading a file costs, in bytes, on top of the bytes
# read. Reading the partial digest of a file costs this; reading its full digest, its size.
FILE_PROGRESS_COST = 64 * 1024


def _has_non_ref(files):
    return any(not f.is_ref for f in files)


def get_identical_sets(files, bigsize=0, j=job.nulljob):
    """Returns lists of files from ``files`` whose contents are the same.

    Every file of a list matches every other file of it: same size and same digests. Files are
    grouped by size, then by digest, so the time taken grows with the number of files, not with the
    number of pairs among files of the same size. A list made only of ref files is left out, and
    the files of a size, or of a partial digest, that are all ref files are never hashed further.

    :param bigsize: The size in bytes over which files are first compared by samples taken at a
                    few places in them, so that big files that differ there are never read in full.
                    Files whose samples match are still fully hashed before they can match. If 0,
                    files are fully hashed as soon as their partial digests match.
    :param j: A :ref:`job progress instance <jobs>`. Its progress moves as files are read, so that
              a long stretch of reading, as for many big files of the same size, shows, and can be
              cancelled within a file.
    """
    j.set_cancel_effect(job.CancelEffect.KEPT)  # the digests, in the hash cache
    size2files = defaultdict(dict)  # a dict keeps the files in order and each one once
    for f in files:
        size2files[f.size][f] = None
    del files
    file_count = sum(len(files) for files in size2files.values())
    possible_matches = [list(files) for files in size2files.values() if len(files) > 1]
    del size2files
    result = []
    match_count = 0
    # Files checked: whose contents are known to match others or not. A file whose size no other
    # file has is checked from the start.
    checked = file_count - sum(len(group) for group in possible_matches)
    # Each file can cost FILE_PROGRESS_COST and its size: see after_partial() and after_full().
    total = sum(len(group) * (FILE_PROGRESS_COST + group[0].size) for group in possible_matches)
    j.start_job(total, contents_progress_message(0, 0, checked, file_count))
    done = 0
    group_count = 0
    for group in possible_matches:
        checked_before = checked

        def after_partial(f):
            j.add_progress(FILE_PROGRESS_COST, contents_progress_message(match_count, group_count, checked, file_count))

        def after_full(f):
            nonlocal checked
            checked += 1
            j.add_progress(f.size, contents_progress_message(match_count, group_count, checked, file_count))

        if _has_non_ref(group):
            if group[0].size == 0:
                # Skip hashing for zero length files. A folder without any data can still hold links,
                # empty files or other folders.
                candidates = _buckets(group, "digest") if isinstance(group[0], Folder) else [group]
            else:
                candidates = []
                for bucket in _buckets(group, "digest_partial", after_partial):
                    if not _has_non_ref(bucket):
                        continue
                    if bigsize > 0 and bucket[0].size > bigsize:
                        # Samples can only tell that big files differ: files that differ outside the
                        # sampled parts have the same samples, so a match still needs the full digest.
                        candidates += [b for b in _buckets(bucket, "digest_samples") if _has_non_ref(b)]
                    else:
                        candidates.append(bucket)
                # Only the files left are read in full: the others are checked now.
                checked += len(group) - sum(len(bucket) for bucket in candidates)
                candidates = [b for bucket in candidates for b in _buckets(bucket, "digest", after_full)]
            for identical in candidates:
                if _has_non_ref(identical):
                    result.append(identical)
                    ref_count = sum(1 for f in identical if f.is_ref)
                    # Two ref files never match each other.
                    match_count += len(identical) * (len(identical) - 1) // 2 - ref_count * (ref_count - 1) // 2
        group_count += 1
        # Up to the end of the group, for what wasn't read: files told apart by their partial
        # digest, or that don't need reading at all.
        done += len(group) * (FILE_PROGRESS_COST + group[0].size)
        checked = checked_before + len(group)
        j.set_progress(done, contents_progress_message(match_count, group_count, checked, file_count))
    return result


def getmatches_by_contents(files, bigsize=0, j=job.nulljob):
    """Returns a list of :class:`Match` within ``files`` if their contents is the same.

    The matches of each list from :func:`get_identical_sets`: every pair of its files, but two ref
    files. Their number grows with the square of the number of identical files, so the scanner
    builds groups from :func:`get_identical_sets` when it can.

    :param bigsize: See :func:`get_identical_sets`.
    :param j: A :ref:`job progress instance <jobs>`.
    """
    result = []
    for identical in get_identical_sets(files, bigsize=bigsize, j=j):
        for first, second in itertools.combinations(identical, 2):
            if not (first.is_ref and second.is_ref):
                result.append(Match(first, second, 100))
    return result


# In Group.candidates, stands for the files added with Group.add_identical(): see add_match().
_IDENTICAL = object()


class Group:
    """A group of :class:`~core.fs.File` that match together.

    This manages match pairs into groups and ensures that all files in the group match to each
    other.

    .. attribute:: ref

        The "reference" file, which is the file among the group that isn't going to be deleted.

    .. attribute:: ordered

        Ordered list of duplicates in the group (including the :attr:`ref`).

    .. attribute:: unordered

        Set duplicates in the group (including the :attr:`ref`).

    .. attribute:: dupes

        An ordered list of the group's duplicate, without :attr:`ref`. Equivalent to
        ``ordered[1:]``

    .. attribute:: percentage

        Average match percentage of match pairs containing :attr:`ref`.

    Files added together with :meth:`add_identical` all match each other at 100% without a
    :class:`Match` for each pair: :attr:`matches` only holds the other matches, and
    :meth:`get_match_of` makes the match of such a file with :attr:`ref` when asked. These files
    are the same for whatever matched them, such as their words or contents, so another file that
    matches one of them matches them all, at the same percentage: one match with any of them is
    enough for it to join the group.
    """

    # ---Override
    def __init__(self):
        self._clear()

    def __contains__(self, item):
        return item in self.unordered

    def __getitem__(self, key):
        return self.ordered.__getitem__(key)

    def __iter__(self):
        return iter(self.ordered)

    def __len__(self):
        return len(self.ordered)

    # ---Private
    def _clear(self):
        self._percentage = None
        self._matches_for_ref = None
        self._ref_match_of = None
        self.identical = set()
        self._singles = set()  # the files of the group that aren't identical ones
        self._identical_percentage = {}  # file -> its match percentage with the identical files
        self.matches = set()
        self.candidates = defaultdict(set)
        self.ordered = []
        self.unordered = set()

    def _get_matches_for_ref(self):
        if self._matches_for_ref is None:
            ref = self.ref
            matches = [match for match in self.matches if ref in match]
            ref_match_of = {(m.second if m.first is ref else m.first): m for m in matches}
            if self.identical:
                ref_is_identical = ref in self.identical
                for item in self.ordered:
                    if item is ref or item in ref_match_of:
                        continue
                    if item in self.identical:
                        percentage = 100 if ref_is_identical else self._identical_percentage.get(ref)
                    elif ref_is_identical:
                        percentage = self._identical_percentage.get(item)
                    else:
                        continue
                    if percentage is not None:
                        match = Match(ref, item, percentage)
                        matches.append(match)
                        ref_match_of[item] = match
            self._matches_for_ref = matches
            self._ref_match_of = ref_match_of
        return self._matches_for_ref

    def _invalidate(self):
        self._percentage = None
        self._matches_for_ref = None
        self._ref_match_of = None

    # ---Public
    def add_identical(self, files):
        """Adds ``files``, which all match each other at 100%, to the group.

        Unlike adding a :class:`Match` for each of their pairs, this takes time and memory in
        proportion to the number of files. Only for a group that has no files yet.
        """
        assert not self.ordered, "add_identical() is only for an empty group"
        files = list(dict.fromkeys(files))
        self.ordered = files
        self.unordered = set(files)
        self.identical = set(files)
        self._invalidate()

    def add_match(self, match):
        """Adds ``match`` to internal match list and possibly add duplicates to the group.

        A duplicate can only be considered as such if it matches all other duplicates in the group.
        This method registers that pair (A, B) represented in ``match`` as possible candidates and,
        if A and/or B end up matching every other duplicates in the group, add these duplicates to
        the group.

        :param tuple match: pair of :class:`~core.fs.File` to add
        """

        def add_candidate(item, other):
            matches = self.candidates[item]
            # A match with one identical file is a match with them all.
            matches.add(_IDENTICAL if other in self.identical else other)
            if self._singles <= matches and (_IDENTICAL in matches or not self.identical):
                self.ordered.append(item)
                self.unordered.add(item)
                self._singles.add(item)

        if match in self.matches:
            return
        first, second, percentage = match
        if first in self.identical:
            if second in self.identical:
                return  # they match already
            self._identical_percentage[second] = percentage
        elif second in self.identical:
            self._identical_percentage[first] = percentage
        self.matches.add(match)
        if first not in self.unordered:
            add_candidate(first, second)
        if second not in self.unordered:
            add_candidate(second, first)
        self._invalidate()

    def discard_matches(self):
        """Remove all recorded matches that didn't result in a duplicate being added to the group.

        You can call this after the duplicate scanning process to free a bit of memory.
        """
        discarded = {m for m in self.matches if not all(obj in self.unordered for obj in [m.first, m.second])}
        self.matches -= discarded
        self.candidates = defaultdict(set)
        self._identical_percentage = {f: p for f, p in self._identical_percentage.items() if f in self.unordered}
        return discarded

    def get_match_of(self, item):
        """Returns the match pair between ``item`` and :attr:`ref`."""
        if item is self.ref:
            return
        self._get_matches_for_ref()
        return self._ref_match_of.get(item)

    def prioritize(self, key_func, tie_breaker=None):
        """Reorders :attr:`ordered` according to ``key_func``.

        :param key_func: Key (f(x)) to be used for sorting
        :param tie_breaker: function to be used to select the reference position in case the top
                            duplicates have the same key_func() result.
        """
        # tie_breaker(ref, dupe) --> True if dupe should be ref
        # Returns True if anything changed during prioritization.
        new_order = sorted(self.ordered, key=lambda x: (-x.is_ref, key_func(x)))
        changed = new_order != self.ordered
        if changed:
            self.ordered = new_order
            self._invalidate()
        if tie_breaker is None:
            return changed
        ref = self.ref
        key_value = key_func(ref)
        for dupe in self.dupes:
            if key_func(dupe) != key_value:
                break
            if tie_breaker(ref, dupe):
                ref = dupe
        if ref is not self.ref:
            self.switch_ref(ref)
            return True
        return changed

    def remove_dupe(self, item, discard_matches=True):
        try:
            self.ordered.remove(item)
            self.unordered.remove(item)
            self.identical.discard(item)
            self._singles.discard(item)
            self._identical_percentage.pop(item, None)
            self._invalidate()
            if (len(self) > 1) and any(not getattr(item, "is_ref", False) for item in self):
                if discard_matches:
                    self.matches = {m for m in self.matches if item not in m}
            else:
                self._clear()
        except ValueError:
            pass

    def sort_dupes(self, key_func) -> bool:
        """Reorders :attr:`dupes` according to ``key_func``; :attr:`ref` keeps its place.

        The sort is stable: duplicates ``key_func`` ties keep their order. Returns True if the
        order changed.
        """
        dupes = self.ordered[1:]
        new_order = sorted(dupes, key=key_func)
        if new_order == dupes:
            return False
        self.ordered[1:] = new_order
        return True

    def switch_ref(self, with_dupe):
        """Make the :attr:`ref` dupe of the group switch position with ``with_dupe``."""
        if getattr(with_dupe, "is_virtual", False):
            return False
        if self.ref.is_ref:
            return False
        try:
            self.ordered.remove(with_dupe)
            self.ordered.insert(0, with_dupe)
            self._invalidate()
            return True
        except ValueError:
            return False

    def matches_to_save(self):
        """The matches to save so that loading them builds this group again: those between its
        files, but one match per other file with one of the identical files still in the group,
        as the identical file it matched may have been removed since.
        """
        unordered = self.unordered
        identical = self.identical
        result = [
            m
            for m in self.matches
            if m.first in unordered and m.second in unordered and not (m.first in identical or m.second in identical)
        ]
        if identical:
            some_identical = next(f for f in self.ordered if f in identical)
            result += [
                Match(f, some_identical, percentage)
                for f, percentage in self._identical_percentage.items()
                if f in unordered
            ]
        return result

    dupes = property(lambda self: self[1:])

    @property
    def percentage(self):
        if self._percentage is None:
            if self.dupes:
                matches = self._get_matches_for_ref()
                self._percentage = sum(match.percentage for match in matches) // len(matches)
            else:
                self._percentage = 0
        return self._percentage

    @property
    def ref(self):
        if self:
            return self[0]


def get_groups(matches, identical_sets=(), on_incomplete=None):
    """Returns a list of :class:`Group` from ``matches``.

    Create groups out of match pairs in the smartest way possible.

    :param identical_sets: lists of files that all match each other at 100%, such as those of
                           :func:`get_identical_sets`, each made into a group of its own first.
                           A file must be in one list at most.
    :param on_incomplete: called, if given, when groups are missing for lack of memory.
    """
    matches.sort(key=lambda match: -match.percentage)
    dupe2group = {}
    groups = []
    for files in identical_sets:
        if len(files) < 2:
            continue
        group = Group()
        group.add_identical(files)
        groups.append(group)
        for f in group:
            dupe2group[f] = group
    try:
        for match in matches:
            first, second, _ = match
            first_group = dupe2group.get(first)
            second_group = dupe2group.get(second)
            if first_group:
                if second_group:
                    if first_group is second_group:
                        target_group = first_group
                    else:
                        continue
                else:
                    target_group = first_group
                    dupe2group[second] = target_group
            else:
                if second_group:
                    target_group = second_group
                    dupe2group[first] = target_group
                else:
                    target_group = Group()
                    groups.append(target_group)
                    dupe2group[first] = target_group
                    dupe2group[second] = target_group
            target_group.add_match(match)
    except MemoryError:
        del dupe2group
        del matches
        # should free enough memory to continue
        logging.warning(f"Memory Overflow. Groups: {len(groups)}")
        if on_incomplete is not None:
            on_incomplete()
    # Now that we have a group, we have to discard groups' matches and see if there're any "orphan"
    # matches, that is, matches that were candidate in a group but that none of their 2 files were
    # accepted in the group. With these orphan groups, it's safe to build additional groups
    matched_files = set(flatten(groups))
    orphan_matches = []
    for group in groups:
        orphan_matches += {
            m for m in group.discard_matches() if not any(obj in matched_files for obj in [m.first, m.second])
        }
    if groups and orphan_matches:
        groups += get_groups(
            orphan_matches, on_incomplete=on_incomplete
        )  # no job, as it isn't supposed to take a long time
    return groups

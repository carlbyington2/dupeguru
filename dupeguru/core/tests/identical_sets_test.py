# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

"""Contents, EXIF Timestamp and word-based scans group identical files without a match for each
pair of them (#1208, #1440)."""

import io
import itertools
import time
from xml.etree import ElementTree as ET

from dupeguru.hscommon.jobprogress.job import nulljob
from dupeguru.hscommon.testutil import eq_

from dupeguru.core import engine
from dupeguru.core.ignore import IgnoreList
from dupeguru.core.pe import matchexif
from dupeguru.core.pe.scanner import ScannerPE
from dupeguru.core.scanner import Scanner, ScanType
from dupeguru.core.tests.base import DupeGuru, NamedObject


def no(name, content=None, size=1, is_ref=False, folder=None):
    f = NamedObject(name, size=size, folder=folder)
    content = name if content is None else content
    f.digest_partial = f.digest = f.digest_samples = content
    f.is_ref = is_ref
    f.exists = lambda: True
    return f


def names(groups):
    return sorted(sorted(f.name for f in g) for g in groups)


class TestGetIdenticalSets:
    def test_groups_by_contents(self):
        files = [no("a", "x"), no("b", "x"), no("c", "y"), no("d", "x", size=2), no("e", "x", size=2)]
        eq_(names(engine.get_identical_sets(files)), [["a", "b"], ["d", "e"]])

    def test_empty_files_are_never_hashed(self):
        files = [no(str(i), size=0) for i in range(3)]
        for f in files:
            f.digest_partial = f.digest = None  # would keep them apart if read
        eq_(names(engine.get_identical_sets(files)), [["0", "1", "2"]])

    def test_only_refs_are_left_out_and_not_hashed_further(self):
        files = [no("a", "x", is_ref=True), no("b", "x", is_ref=True)]
        for f in files:
            f.digest = None  # would fail the test if compared
        eq_(engine.get_identical_sets(files), [])

    def test_big_files_need_the_same_samples(self):
        files = [no("a", "x", size=10), no("b", "x", size=10)]
        files[1].digest_samples = "other"
        eq_(engine.get_identical_sets(files, bigsize=5), [])
        eq_(names(engine.get_identical_sets(files, bigsize=50)), [["a", "b"]])

    def test_getmatches_by_contents_still_matches_every_pair_but_two_refs(self):
        files = [no("a", "x", is_ref=True), no("b", "x", is_ref=True), no("c", "x"), no("d", "x")]
        pairs = sorted(tuple(sorted((m.first.name, m.second.name))) for m in engine.getmatches_by_contents(files))
        eq_(pairs, [("a", "c"), ("a", "d"), ("b", "c"), ("b", "d"), ("c", "d")])


class TestGroup:
    def test_identical_files_need_no_matches(self):
        files = [no(str(i), "x") for i in range(4)]
        g = engine.Group()
        g.add_identical(files)
        eq_(len(g), 4)
        eq_(g.matches, set())
        eq_(g.percentage, 100)
        eq_([g.get_match_of(f).percentage for f in g.dupes], [100] * 3)
        assert g.get_match_of(g.ref) is None
        g.switch_ref(files[2])
        assert files[2] in g.get_match_of(files[0])

    def test_a_file_matching_one_of_them_matches_them_all(self):
        files = [no("a", "x"), no("b", "x")]
        other = no("c", "y")
        g = engine.Group()
        g.add_identical(files)
        g.add_match(engine.Match(files[0], other, 90))
        assert other in g
        eq_(g.get_match_of(other).percentage, 90)
        eq_(g.percentage, 95)
        g.switch_ref(other)
        eq_(g.get_match_of(files[1]).percentage, 90)
        g.remove_dupe(files[0])  # the identical file it matched
        eq_(g.get_match_of(files[1]).percentage, 90)

    def test_other_files_must_match_each_other(self):
        files = [no("a", "x"), no("b", "x")]
        c, d = no("c", "y"), no("d", "z")
        g = engine.Group()
        g.add_identical(files)
        g.add_match(engine.Match(files[0], c, 90))
        g.add_match(engine.Match(files[1], d, 90))
        assert d not in g  # doesn't match c
        g.add_match(engine.Match(c, d, 85))
        assert d in g

    def test_remove_dupe(self):
        files = [no(str(i), "x") for i in range(3)]
        g = engine.Group()
        g.add_identical(files)
        g.remove_dupe(files[1])
        eq_(list(g), [files[0], files[2]])
        assert files[1] not in g.identical
        g.remove_dupe(files[2])
        eq_(len(g), 0)

    def test_get_groups_with_identical_sets_and_matches(self):
        a, b, c, d = (no(n, "x") for n in "abcd")
        e, f = no("e", "y"), no("f", "y")
        groups = engine.get_groups([engine.Match(e, f, 100)], [[a, b, c, d]])
        eq_(names(groups), [["a", "b", "c", "d"], ["e", "f"]])


def scan(files, ignore_list=None, **options):
    s = Scanner()
    s.scan_type = ScanType.CONTENTS
    s.scan_zip_contents = False
    for name, value in options.items():
        setattr(s, name, value)
    return s.get_dupe_groups(files, ignore_list)


class TestScanner:
    def test_many_identical_files_quickly(self):
        # 20,000 identical files were 200 million matches: hours and tens of GB.
        files = [no(f"{i:05d}", "x", folder="f") for i in range(20000)]
        start = time.monotonic()
        groups = scan(files)
        assert time.monotonic() - start < 30
        eq_(len(groups), 1)
        eq_(len(groups[0]), 20000)
        eq_(groups[0].matches, set())

    def test_kinds_are_not_mixed_unless_allowed(self):
        files = [no("a.jpg", "x"), no("b.jpg", "x"), no("c.png", "x"), no("d.png", "x")]
        eq_(names(scan(files, mix_file_kind=False)), [["a.jpg", "b.jpg"], ["c.png", "d.png"]])
        eq_(len(scan(files, mix_file_kind=True)), 1)

    def test_missing_files_are_left_out(self):
        files = [no("a", "x"), no("b", "x"), no("c", "x")]
        files[2].exists = lambda: False
        eq_(names(scan(files)), [["a", "b"]])

    def test_one_ref_per_group(self):
        files = [no("b", "x", is_ref=True), no("a", "x", is_ref=True), no("c", "x")]
        groups = scan(files)
        eq_(names(groups), [["a", "c"]])  # the ref first by path
        assert groups[0].ref.name == "a"

    def test_ignored_pairs_are_not_grouped(self):
        files = [no("a", "x", is_ref=True), no("b", "x"), no("c", "x")]
        ignore_list = IgnoreList()
        ignore_list.ignore(str(files[0].path), str(files[1].path))
        eq_(names(scan(files, ignore_list)), [["a", "c"]])  # the ref stays


class TestSaveAndLoad:
    def test_round_trip_without_a_match_per_pair(self):
        app = DupeGuru()
        files = [no(f"{i:04d}", "x") for i in range(1000)]
        other = no("other", "y")
        group = engine.Group()
        group.add_identical(files)
        group.add_match(engine.Match(other, files[0], 80))
        group.discard_matches()  # as get_groups() does
        group.remove_dupe(files[0])  # the identical file that other matched
        app.results.groups = [group]
        f = io.BytesIO()
        app.results.save_to_xml(f)
        root = ET.fromstring(f.getvalue())
        eq_(len(root.findall("group/match")), 1)  # other's, with an identical file still there
        eq_(len([e for e in root.iter("file") if e.get("identical") == "y"]), 999)
        f.seek(0)
        by_path = {str(x.path): x for x in files + [other]}
        app.results.load_from_xml(f, lambda path: by_path[path])
        loaded = app.results.groups[0]
        eq_(list(loaded), files[1:] + [other])
        eq_(loaded.get_match_of(other).percentage, 80)
        eq_(loaded.percentage, (999 * 100 + 80) // 1000)


class Picture(NamedObject):
    def __init__(self, name, timestamp, dimensions=(10, 10)):
        super().__init__(name, folder="pictures")
        self.exif_timestamp = timestamp
        self._dimensions = dimensions
        self.dimensions_read = False
        self.is_ref = False
        self.exists = lambda: True

    @property
    def dimensions(self):
        self.dimensions_read = True
        return self._dimensions


class TestExifTimestamp:
    def test_groups_by_timestamp(self):
        pictures = [
            Picture("a", "2026:12:22 11:48:00"),
            Picture("b", "2026:12:22 11:48:00"),
            Picture("c", "2026:12:22 11:48:01"),
            Picture("d", ""),
            Picture("e", ""),
            Picture("f", "0000:00:00 00:00:00"),
            Picture("g", "0000:00:00 00:00:00"),
        ]
        eq_(names(matchexif.get_identical_sets(pictures, False, nulljob)), [["a", "b"]])
        assert not pictures[2].dimensions_read  # its timestamp is unique

    def test_dimensions_must_match_unless_scaled(self):
        pictures = [
            Picture("a", "2026:12:22 11:48:00", (10, 10)),
            Picture("b", "2026:12:22 11:48:00", (10, 10)),
            Picture("c", "2026:12:22 11:48:00", (20, 10)),
        ]
        eq_(names(matchexif.get_identical_sets(pictures, False, nulljob)), [["a", "b"]])
        eq_(names(matchexif.get_identical_sets(pictures, True, nulljob)), [["a", "b", "c"]])

    def test_getmatches_still_matches_every_pair(self):
        pictures = [Picture(name, "2026:12:22 11:48:00") for name in "abc"]
        pairs = sorted(
            tuple(sorted((m.first.name, m.second.name))) for m in matchexif.getmatches(pictures, True, nulljob)
        )
        eq_(pairs, [("a", "b"), ("a", "c"), ("b", "c")])

    def test_a_long_burst_quickly(self):
        # 20,000 pictures taken in the same second were 200 million matches.
        pictures = [Picture(f"IMG_{i:05d}.jpg", "2026:12:22 11:48:00") for i in range(20000)]
        s = ScannerPE()
        s.scan_type = ScanType.EXIFTIMESTAMP
        start = time.monotonic()
        groups = s.get_dupe_groups(pictures)
        assert time.monotonic() - start < 30
        eq_(len(groups), 1)
        eq_(len(groups[0]), 20000)
        eq_(groups[0].matches, set())

    def test_progress_ends_at_its_end(self):
        # For more than 100 pictures, it went back: to 6% for 1500 of them.
        from dupeguru.hscommon.jobprogress.job import Job

        s = ScannerPE()
        s.scan_type = ScanType.EXIFTIMESTAMP
        progress = []
        s.get_dupe_groups(
            [Picture(f"{i}.jpg", str(i)) for i in range(1500)],
            j=Job(1, lambda p, desc="": progress.append(p) or True),
        )
        eq_(progress, sorted(progress))
        eq_(progress[-1], 100)


def word_scan(files, ignore_list=None, scan_type=ScanType.FILENAME, **options):
    s = Scanner()
    s.scan_type = scan_type
    for name, value in options.items():
        setattr(s, name, value)
    groups = s.get_dupe_groups(files, ignore_list)
    return groups, s


def named(name, i, is_ref=False):
    f = no(name, folder=f"d{i}")
    f.is_ref = is_ref
    return f


class TestWordScan:
    def test_many_same_names_quickly(self):
        # 20,000 files with the same name were 200 million matches.
        files = [named("untitled document.txt", i) for i in range(20000)]
        start = time.monotonic()
        groups, _ = word_scan(files)
        assert time.monotonic() - start < 30
        eq_(len(groups), 1)
        eq_(len(groups[0]), 20000)
        eq_(groups[0].matches, set())

    def test_one_match_stands_for_every_file_with_the_same_name(self):
        files = [named("untitled document.txt", i) for i in range(3)]
        other = named("untitled document copy.txt", 9)
        groups, s = word_scan(files + [other], min_match_percentage=80)
        eq_(len(groups), 1)
        g = groups[0]
        eq_(len(g), 4)
        eq_(len(g.matches), 1)
        g.switch_ref(other)
        eq_([g.get_match_of(f).percentage for f in g.dupes], [80, 80, 80])
        eq_(s.discarded_file_count, 0)

    def test_same_words_scoring_0_are_matched_one_by_one(self):
        # An empty tag field makes any comparison score 0, so these files don't match each other.
        files = []
        for i in range(3):
            f = named(f"{i}.mp3", i)
            f.words = [["song"], []]
            files.append(f)
        matches, identical_sets = engine.get_word_matches([files], min_match_percentage=50)
        eq_(matches, [])
        eq_(identical_sets, [])

    def test_ignored_pair_across_sets(self):
        files = [named("untitled document.txt", i) for i in range(3)]
        other = named("untitled document copy.txt", 9)
        ignore_list = IgnoreList()
        ignore_list.ignore(str(files[1].path), str(other.path))
        groups, s = word_scan(files + [other], ignore_list, min_match_percentage=80)
        eq_(names(groups), [["untitled document.txt"] * 3])
        eq_(s.discarded_file_count, 1)  # other matched, but can't be with files[1]

    def test_file_left_out_of_its_set_still_matches_others(self):
        files = [named("untitled document.txt", i) for i in range(3)]
        other = named("untitled document copy.txt", 9)
        ignore_list = IgnoreList()
        ignore_list.ignore(str(files[0].path), str(files[2].path))  # files[2] can't be with files[0]
        ignore_list.ignore(str(files[0].path), str(other.path))  # and neither can other
        groups, s = word_scan(files + [other], ignore_list, min_match_percentage=80)
        eq_(sorted(sorted(f.path.parent.name for f in g) for g in groups), [["d0", "d1"], ["d2", "d9"]])
        eq_(s.discarded_file_count, 0)

    def test_second_ref_is_discarded(self):
        files = [named("same.txt", 0, is_ref=True), named("same.txt", 1, is_ref=True), named("same.txt", 2)]
        groups, s = word_scan(files)
        eq_([sorted(f.path.parent.name for f in g) for g in groups], [["d0", "d2"]])
        eq_(s.discarded_file_count, 1)

    def test_common_words_count_every_file(self):
        # "common" is in 60 files but only 2 different names: still a common word, as before.
        files = [named("common alpha.txt", i) for i in range(30)] + [
            named("common beta.txt", 30 + i) for i in range(30)
        ]
        files.append(named("common gamma delta.txt", 99))
        by_name = {}
        for f in files:
            f.words = engine.getwords(f.name.rsplit(".", 1)[0])
            by_name.setdefault(f.name, []).append(f)
        old = engine.getmatches(files, min_match_percentage=0)
        matches, identical_sets = engine.get_word_matches(list(by_name.values()), min_match_percentage=0)
        set_of = {s[0]: s for s in identical_sets}
        expanded = {
            frozenset((a, b))
            for m in matches
            for a in set_of.get(m.first, [m.first])
            for b in set_of.get(m.second, [m.second])
        }
        expanded |= {frozenset(p) for s in identical_sets for p in itertools.combinations(s, 2)}
        eq_({frozenset((m.first, m.second)) for m in old}, expanded)


class TestProgress:
    def test_progress_moves_within_a_size_group_and_can_be_cancelled(self):
        # One size group of big identical files: the progress used to move once, at its end, and
        # cancelling was only seen then.
        from dupeguru.hscommon.jobprogress.job import Job, JobCancelled
        from pytest import raises

        files = [no(f"big{i}", "x", size=10 * 1024 * 1024) for i in range(20)]
        progress = []
        engine.get_identical_sets(files, j=Job(1, lambda p, desc="": progress.append(p) or True))
        eq_(progress[-1], 100)
        assert all(a <= b for a, b in zip(progress, progress[1:]))
        assert len(set(progress)) > 20  # many steps for one group

        updates = []

        def cancel_after_10(p, desc=""):
            updates.append(p)
            return len(updates) < 10

        with raises(JobCancelled):
            engine.get_identical_sets(files, j=Job(1, cancel_after_10))
        eq_(len(updates), 10)  # within the group

    def test_message_counts_the_files_checked_within_a_size_group(self):
        # Within one size group, the matches found can't change before its end: the message also
        # counts the files checked, which moves with every file read in full.
        from dupeguru.hscommon.jobprogress.job import Job

        files = [no(f"big{i}", "x", size=10 * 1024 * 1024) for i in range(5)]
        files.append(no("other", "y", size=10 * 1024 * 1024))  # told apart by its partial digest
        files.append(no("alone", "z", size=5))  # no other file has its size
        messages = []
        engine.get_identical_sets(files, j=Job(1, lambda p, desc="": messages.append(desc) or True))
        messages = list(dict.fromkeys(messages))  # each once, in order
        # "other" is checked with the partial digests, and shows with the first file read in full.
        eq_(
            messages,
            [
                "0 matches found from 0 groups, checked 1 of 7 files",
                "0 matches found from 0 groups, checked 3 of 7 files",
                "0 matches found from 0 groups, checked 4 of 7 files",
                "0 matches found from 0 groups, checked 5 of 7 files",
                "0 matches found from 0 groups, checked 6 of 7 files",
                "0 matches found from 0 groups, checked 7 of 7 files",
                "10 matches found from 1 group, checked 7 of 7 files",
            ],
        )


def cancel_effects(run):
    """What cancelling would do at each update of the progress of ``run(job)``, each once in order."""
    from dupeguru.hscommon.jobprogress.job import Job

    effects = []
    j = Job(1, lambda p, desc="": effects.append(j.cancel_effect) or True)
    run(j)
    return list(dict.fromkeys(effects))


def test_contents_scans_keep_their_progress_but_word_scans_lose_it():
    files = [no(f"foo bar {i}", "x", size=10) for i in range(5)]
    eq_(cancel_effects(lambda j: engine.get_identical_sets(files, j=j)), ["kept"])
    for f in files:
        f.exists = lambda: True
    s = Scanner()
    s.scan_type = ScanType.FILENAME
    eq_(cancel_effects(lambda j: s.get_dupe_groups(files, j=j)), ["all_lost"])

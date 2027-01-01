# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

"""Picture blocks scans only compare pictures that can match."""

import pytest
from pytest import raises, skip

from dupeguru.hscommon.testutil import eq_

try:
    from dupeguru.core.pe import matchblock
    from dupeguru.core.pe.cache_sqlite import SqliteCache
except ImportError:
    skip("Can't import the picture modules, probably haven't been compiled.")


class Picture:
    def __init__(self, cache_id, dimensions=(200, 150)):
        self.cache_id = cache_id
        self.dimensions = dimensions


def chunk_pairs_ids(chunk_pairs):
    return [
        (sorted(p.cache_id for p in chunk), None if other is None else sorted(p.cache_id for p in other))
        for chunk, other in chunk_pairs
    ]


def test_color_totals(tmpdir):
    c = SqliteCache(str(tmpdir.join("cache.db")))
    c["a"] = [[(1, 2, 3), (4, 5, 6)]] + [[(0, 0, 0), (0, 0, 1)]] * 7
    rowid = c.get_id("a")
    eq_(list(c.get_color_totals([rowid])), [(rowid, 2, [21])])
    eq_(list(c.get_color_totals([rowid], orientations=8)), [(rowid, 2, [21] + [1] * 7)])
    c.close()


def test_pictures_of_other_dimensions_or_block_counts_are_never_compared():
    pictures = [Picture(1), Picture(2), Picture(3, (150, 200)), Picture(4), Picture(5)]
    totals = {1: (225, [1000]), 2: (225, [1000]), 3: (225, [1000]), 4: (100, [1000]), 5: (0, [])}
    pairs, _ = matchblock.get_comparison_chunks(pictures, totals, 95, match_scaled=False, match_rotated=False)
    eq_(sorted(chunk_pairs_ids(pairs)), [([1, 2], None), ([3], None), ([4], None)])  # 5 has no blocks
    pairs, _ = matchblock.get_comparison_chunks(pictures, totals, 95, match_scaled=False, match_rotated=True)
    eq_(sorted(chunk_pairs_ids(pairs)), [([1, 2, 3], None), ([4], None)])
    pairs, _ = matchblock.get_comparison_chunks(pictures, totals, 95, match_scaled=True, match_rotated=False)
    eq_(sorted(chunk_pairs_ids(pairs)), [([1, 2, 3], None), ([4], None)])


def test_chunks_of_far_colors_are_never_compared(monkeypatch):
    monkeypatch.setattr(matchblock, "get_chunk_size", lambda count: 2)
    # With a threshold of 95, two pictures of 10 blocks whose totals differ by 60 (6 a block) or
    # more can't match.
    pictures = [Picture(i) for i in range(1, 7)]
    totals = {1: 0, 2: 10, 3: 69, 4: 80, 5: 500, 6: 510}
    color_totals = {i: (10, [t]) for i, t in totals.items()}
    pairs, extra = matchblock.get_comparison_chunks(pictures, color_totals, 95, False, False)
    eq_(
        chunk_pairs_ids(pairs),
        [([1, 2], None), ([1, 2], [3, 4]), ([3, 4], None), ([5, 6], None)],  # 69 - 10 < 60
    )
    eq_(extra[3], (69, 69, 10))


def test_async_compare_skips_pairs_too_far_to_match(tmpdir, monkeypatch):
    db = str(tmpdir.join("cache.db"))
    c = SqliteCache(db)
    # 3 blocks. With a threshold of 95, a pair matches only if its blocks differ by 5 or less in all,
    # on average: totals that differ by (5 + 1) * 3 = 18 or more can't.
    c["base"] = [[(10, 10, 10)] * 3] * 8
    c["near"] = [[(10, 10, 15)] * 3] * 8  # differs by 5 a block: matches
    c["edge"] = [[(10, 10, 15), (10, 10, 15), (10, 10, 17)]] * 8  # total 17 away: compared, too far to match
    c["far"] = [[(10, 10, 16)] * 3] * 8  # total 18 away: skipped
    ids = {name: c.get_id(name) for name in ("base", "near", "edge", "far")}
    totals = {rowid: (min(t), max(t), n) for rowid, n, t in c.get_color_totals(list(ids.values()))}
    c.close()
    picinfo = {rowid: ((10, 10), False) for rowid in ids.values()}
    calls = []
    real_avgdiff = matchblock.avgdiff

    def avgdiff(first, second, limit, min_iterations):
        calls.append(1)
        return real_avgdiff(first, second, limit, min_iterations)

    monkeypatch.setattr(matchblock, "avgdiff", avgdiff)
    base, near, edge, far = ids["base"], ids["near"], ids["edge"], ids["far"]
    result = matchblock.async_compare([base], [near, edge, far], db, 95, picinfo, totals=totals)
    eq_(result, [(base, near, 95)])
    eq_(len(calls), 2)  # near and edge, not far
    calls.clear()
    eq_(matchblock.async_compare([base], [near, edge, far], db, 95, picinfo), result)  # all compared
    eq_(len(calls), 3)


def test_preparing_pictures_has_a_share_for_those_not_cached(tmpdir, monkeypatch):
    # It used to set its progress without starting its job: the progress was unknown while
    # pictures were analyzed, and the comparing took the analyzing's share, ending at 27%.
    from dupeguru.hscommon.jobprogress.job import Job

    class Path:
        def __init__(self, name):
            self.path = self.unicode_path = str(tmpdir.join(name))

    db = str(tmpdir.join("cache.db"))
    monkeypatch.setattr(matchblock, "_extract_blocks", lambda picture, *args: (picture, [[(1, 2, 3)]] * 8))
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)  # these files don't exist
    pictures = [Path(f"{i}.jpg") for i in range(8)]
    # Of 8 pictures, those analyzed: none in the cache, then half, then all.
    for count, share in [(4, 90), (8, 45), (8, 0)]:
        progress = [0]
        effects = []

        def callback(p, desc=""):
            progress.append(p)
            if desc and top.cancel_effect not in effects:
                effects.append(top.cancel_effect)
            return True

        top = Job(1, callback)
        prepared, j = matchblock.prepare_pictures(pictures[:count], db, False, False, j=top)
        eq_(len(prepared), count)
        assert -1 not in progress, share
        eq_(effects, ["kept"] if share else [])
        eq_(top.cancel_effect, "step_lost")  # the comparing isn't kept
        eq_(progress[-1], share)
        j = j.start_subjob([9, 1])  # the comparing gets the rest
        j.start_job(10)
        j.set_progress(10)
        eq_(progress[-1], share + (100 - share) * 9 // 10)
        eq_(progress, sorted(progress))


def test_cancelling_stops_the_workers(tmpdir, monkeypatch):
    # Cancelling was only seen between chunks, and left the workers running until dupeGuru quit.
    from dupeguru.hscommon.jobprogress.job import Job, JobCancelled

    calls = []

    class NeverReady:
        def ready(self):
            return False

        def wait(self, timeout):
            calls.append("wait")

    class Pool:
        def apply_async(self, func, args):
            return NeverReady()

        def __getattr__(self, name):
            return lambda: calls.append(name)

    dbname = str(tmpdir.join("cache.db"))
    pictures = []
    c = SqliteCache(dbname)
    for i in range(3):
        picture = Picture(None)
        picture.unicode_path = f"p{i}"
        picture.is_ref = False
        c[picture.unicode_path] = [[(1, 2, 3)]] * 8
        pictures.append(picture)
    c.close()
    monkeypatch.setattr(matchblock, "prepare_pictures", lambda pictures, *args, **kwargs: (pictures, kwargs["j"]))
    monkeypatch.setattr(matchblock.multiprocessing, "Pool", Pool)
    with raises(JobCancelled):
        matchblock.getmatches(pictures, dbname, 95, j=Job(1, lambda *args: calls.count("wait") < 3))
    eq_(calls, ["wait"] * 3 + ["terminate", "join"])


def test_analysis_counts_the_pictures_in_the_cache(tmpdir, monkeypatch):
    # A scan started again after it was cancelled goes on from the pictures analyzed before. The
    # progress is of the pictures left, whose analysis has 90% of 3/10 of it.
    from dupeguru.hscommon.jobprogress.job import Job

    monkeypatch.setattr(matchblock, "_extract_blocks", lambda picture, *args: (picture, [[(1, 2, 3)]] * 8))
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)
    pictures = []
    for i in range(10):
        picture = Picture(None)
        picture.path = picture.unicode_path = f"p{i}"
        pictures.append(picture)
    dbname = str(tmpdir.join("cache.db"))

    def analyze(pictures):
        updates = []
        j = Job(1, lambda progress, desc="": updates.append((progress, desc)) or True)
        eq_(len(matchblock.prepare_pictures(pictures, dbname, False, False, j=j)[0]), len(pictures))
        return [(progress, desc) for progress, desc in updates if desc]

    eq_(analyze(pictures[:7])[0], (0, "Analyzed 0 of 7 pictures"))
    eq_(
        analyze(pictures),
        [
            (0, "Analyzed 7 of 10 pictures"),
            (9, "Analyzed 8 of 10 pictures"),
            (18, "Analyzed 9 of 10 pictures"),
            (27, "Analyzed 10 of 10 pictures"),
        ],
    )
    eq_(analyze(pictures), [])  # nothing left to analyze


def test_cancelling_the_analysis_does_not_wait_for_the_pictures_left(tmpdir, monkeypatch):
    # Every picture left was analyzed before the scan ended, and a new one couldn't start until then.
    import time

    from dupeguru.hscommon.jobprogress.job import Job, JobCancelled

    analyzed = []

    def extract_blocks(picture, *args):
        time.sleep(0.005)
        analyzed.append(picture)
        return (picture, [[(1, 2, 3)]] * 8)

    monkeypatch.setattr(matchblock, "_extract_blocks", extract_blocks)
    monkeypatch.setattr(matchblock.os, "cpu_count", lambda: 2)
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)
    pictures = []
    for i in range(300):
        picture = Picture(None)
        picture.path = picture.unicode_path = f"p{i}"
        pictures.append(picture)
    dbname = str(tmpdir.join("cache.db"))
    updates = []

    def cancel_at_the_fourth_picture(progress, desc=""):
        if desc:
            updates.append(desc)
        return len(updates) < 5  # the first is for none of them

    with raises(JobCancelled):
        matchblock.prepare_pictures(pictures, dbname, False, False, j=Job(1, cancel_at_the_fourth_picture))
    assert len(analyzed) < 100
    c = SqliteCache(dbname)
    eq_(len(c), 3)  # those analyzed so far are kept
    c.close()


@pytest.mark.parametrize("step", [None, "analysis", "matching"])
def test_running_out_of_memory_is_told(tmpdir, monkeypatch, step):
    def out_of_memory(*args):
        raise MemoryError()

    class Result:
        def __init__(self, func, args):
            self.get = lambda: out_of_memory() if step == "matching" else func(*args)

        def ready(self):
            return True

        def wait(self, timeout):
            pass

    class Pool:
        def apply_async(self, func, args):
            return Result(func, args)

        def __getattr__(self, name):
            return lambda: None

    def extract_blocks(picture, *args):
        return out_of_memory() if step == "analysis" else (picture, [[(1, 2, 3)]] * 8)

    monkeypatch.setattr(matchblock, "_extract_blocks", extract_blocks)
    monkeypatch.setattr(matchblock.multiprocessing, "Pool", Pool)
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)
    pictures = []
    for i in range(3):
        picture = Picture(None)
        picture.path = picture.unicode_path = f"p{i}"
        picture.is_ref = False
        picture.digest = b"same"
        pictures.append(picture)
    incomplete = []
    matches = matchblock.getmatches(
        pictures,
        str(tmpdir.join("cache.db")),
        95,
        match_scaled=True,
        on_incomplete=lambda: incomplete.append(True),
    )
    eq_((len(matches), incomplete), (0, [True]) if step else (3, []))


@pytest.mark.parametrize("match_rotated", [False, True])
def test_pictures_that_cannot_be_read_are_not_cached(tmpdir, monkeypatch, match_rotated):
    # They were kept without any blocks, and never read again.
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)
    pictures = []
    for name in ["good", "bad"]:
        picture = Picture(None)
        picture.path = picture.unicode_path = name
        picture.get_orientation = lambda: 0
        picture.get_blocks = lambda *args, name=name: [(1, 2, 3)] if name == "good" else []
        pictures.append(picture)
    dbname = str(tmpdir.join("cache.db"))
    prepared, _ = matchblock.prepare_pictures(pictures, dbname, False, match_rotated)
    eq_(prepared, pictures[:1])
    c = SqliteCache(dbname)
    eq_(list(c), ["good"])
    c.close()


@pytest.mark.parametrize("error", [PermissionError, BlockingIOError, ImportError])
def test_pictures_are_compared_without_other_processes(tmpdir, monkeypatch, error):
    # The scan failed when the system didn't let us start them.
    from dupeguru.hscommon.jobprogress.job import Job, JobCancelled

    def denied():
        raise error("denied")

    colors = {"a": (1, 2, 3), "b": (1, 2, 3), "c": (200, 200, 200)}
    monkeypatch.setattr(matchblock, "_extract_blocks", lambda picture, *args: (picture, [[colors[picture.path]]] * 8))
    monkeypatch.setattr(matchblock.multiprocessing, "Pool", denied)
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)
    pictures = []
    for name in colors:
        picture = Picture(None)
        picture.path = picture.unicode_path = name
        picture.is_ref = False
        picture.digest = b"same"
        pictures.append(picture)
    dbname = str(tmpdir.join("cache.db"))
    matches = matchblock.getmatches(pictures, dbname, 95)
    eq_([({m.first.path, m.second.path}, m.percentage) for m in matches], [({"a", "b"}, 100)])

    # It can still be cancelled.
    updates = []
    with raises(JobCancelled):
        matchblock.getmatches(pictures, dbname, 95, j=Job(1, lambda *args: updates.append(args) or len(updates) < 3))


@pytest.mark.parametrize(
    "digests, threshold, expected",
    [
        ([b"same", b"same"], 100, [100]),
        ([b"one", b"other"], 99, [99]),
        # A file that can't be read has no digest. Two of them used to match at 100%.
        ([None, None], 99, [99]),
        ([None, None], 100, []),
        ([None, b"one"], 99, [99]),
        ([b"one", None], 99, [99]),
    ],
)
def test_only_known_same_contents_are_a_full_match(tmpdir, monkeypatch, digests, threshold, expected):
    monkeypatch.setattr(matchblock, "_extract_blocks", lambda picture, *args: (picture, [[(1, 2, 3)]] * 8))
    monkeypatch.setattr(matchblock.multiprocessing, "Pool", matchblock.SerialPool)
    monkeypatch.setattr(SqliteCache, "purge_outdated", lambda self: None)
    pictures = []
    for name, digest in zip("ab", digests):
        picture = Picture(None)
        picture.path = picture.unicode_path = name
        picture.is_ref = False
        picture.digest = digest
        pictures.append(picture)
    matches = matchblock.getmatches(pictures, str(tmpdir.join("cache.db")), threshold)
    eq_([match.percentage for match in matches], expected)

# Created By: Virgil Dupras
# Created On: 2007/02/25
# Copyright 2015 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import logging
import multiprocessing
from collections import defaultdict
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from itertools import combinations

from dupeguru.hscommon.util import extract, iterconsume
from dupeguru.hscommon.trans import tr, trn
from dupeguru.hscommon.jobprogress import job

from dupeguru.core.engine import Match
from dupeguru.core.pe.block import avgdiff, DifferentBlockCountError, NoBlocksError
from dupeguru.core.pe.cache_sqlite import SqliteCache

# OPTIMIZATION NOTES:
# The bottleneck of the matching phase is CPU, which is why we use multiprocessing. However, another
# bottleneck that shows up when a lot of pictures are involved is Disk IO's because blocks
# constantly have to be read from disks by subprocesses. This problem is especially big on CPUs
# with a lot of cores. Therefore, we must minimize Disk IOs. The best way to achieve that is to
# separate the files to scan in "chunks" and it's by chunk that blocks are read in memory and
# compared to each other. Each file in a chunk has to be compared to each other, of course, but also
# to files in other chunks. So chunkifying doesn't save us any actual comparison, but the advantage
# is that instead of reading blocks from disk number_of_files**2 times, we read it
# number_of_files*number_of_chunks times.
# Determining the right chunk size is tricky, because if it's too big, too many blocks will be in
# memory at the same time and we might end up with memory thrashing, which is awfully slow. So,
# because our *real* bottleneck is CPU, the chunk size must simply be enough so that the CPU isn't
# starved by Disk IOs.

MIN_ITERATIONS = 3
BLOCK_COUNT_PER_SIDE = 15
DEFAULT_CHUNK_SIZE = 1000
MIN_CHUNK_SIZE = 100
PRESCALE_MULTIPLIERS = [0, 30, 10]  # 0 = no scaling, 30 = 450px, 10 = 150px

# Enough so that we're sure that the main thread will not wait after a result.get() call
# cpucount+1 should be enough to be sure that the spawned process will not wait after the results
# collection made by the main process.
try:
    RESULTS_QUEUE_LIMIT = multiprocessing.cpu_count() + 1
except Exception:
    # I had an IOError on app launch once. It seems to be a freak occurrence. In any case, we want
    # the app to launch, so let's just put an arbitrary value.
    logging.warning("Had problems to determine cpu count on launch.")
    RESULTS_QUEUE_LIMIT = 8

# How long to wait for a result, in seconds, before looking at the others and whether the scan was
# cancelled.
RESULTS_WAIT = 0.05


def get_cache(cache_path, readonly=False):
    return SqliteCache(cache_path, readonly=readonly)


def _extract_blocks(picture, with_dimensions, match_rotated, prescale_multiplier):
    """Extract blocks for one picture. Returns (picture, blocks) or (picture, None) on error."""
    picture._prescale_multiplier = prescale_multiplier
    if not picture.path:
        logging.warning("We have a picture with a null path here")
        return (picture, None)
    logging.debug("Analyzing picture at {file_path}".format(file_path=picture.unicode_path))
    if with_dimensions:
        picture.dimensions  # pre-read dimensions
    try:
        if match_rotated:
            blocks = [picture.get_blocks(BLOCK_COUNT_PER_SIDE, orientation) for orientation in range(1, 9)]
        else:
            blocks = [[]] * 8
            blocks[max(picture.get_orientation() - 1, 0)] = picture.get_blocks(BLOCK_COUNT_PER_SIDE)
        if not any(blocks):
            # Not cached: a later version, or another plugin, may be able to read it.
            logging.warning("Could not read picture %s", picture.unicode_path)
            return (picture, None)
        return (picture, blocks)
    except (OSError, ValueError) as e:
        logging.warning(str(e))
        return (picture, None)
    except MemoryError:
        logging.warning(
            "Ran out of memory while reading %s of size %d",
            picture.unicode_path,
            picture.size,
        )
        if picture.size < 10 * 1024 * 1024:
            raise
        return (picture, None)


def prepare_pictures(
    pictures, cache_path, with_dimensions, match_rotated, picture_prescale=1, j=job.nulljob, on_incomplete=None
):
    """Analyzes the ``pictures`` that aren't in the cache.

    Returns the pictures that can be compared, and the job for comparing them. How ``j`` is shared
    between the two depends on how many pictures were in the cache. ``on_incomplete``, if given, is
    called when pictures are left out for lack of memory.
    """
    prescale_multiplier = PRESCALE_MULTIPLIERS[picture_prescale]
    cache = get_cache(cache_path)
    cache.purge_outdated()
    prepared = []
    needs_extraction = []
    for picture in pictures:
        if not picture.path:
            continue
        try:
            if picture.unicode_path not in cache or (
                match_rotated and any(block == [] for block in cache[picture.unicode_path])
            ):
                needs_extraction.append(picture)
            else:
                prepared.append(picture)
        except (OSError, KeyError):
            needs_extraction.append(picture)
    if needs_extraction:
        # Analyzing a picture takes much longer than matching it, so the analysis has 90% of the
        # progress when no picture is in the cache, and less when some are.
        share = max(1, 90 * len(needs_extraction) // (len(prepared) + len(needs_extraction)))
        j = j.start_subjob([share, 100 - share])
        j.start_job(len(needs_extraction))
        j.set_cancel_effect(job.CancelEffect.KEPT)
        try:
            executor = ThreadPoolExecutor(max_workers=os.cpu_count())
            try:
                futures = {
                    executor.submit(_extract_blocks, pic, with_dimensions, match_rotated, prescale_multiplier): pic
                    for pic in needs_extraction
                }
                # Pictures in the cache count as analyzed in the message, so that a scan started again
                # after it was cancelled goes on from where it was. The progress is of those left.
                cached = len(prepared)
                total = cached + len(futures)
                # TRANSLATORS: The plural form is chosen by {total}.
                progress_msg = trn(
                    "Analyzed {count} of {total} picture",
                    "Analyzed {count} of {total} pictures",
                    total,
                )
                j.set_progress(0, progress_msg.format(count=cached, total=total))
                for count, future in enumerate(as_completed(futures), start=cached + 1):
                    j.set_progress(count - cached, progress_msg.format(count=count, total=total))
                    picture, blocks = future.result()
                    if blocks is not None:
                        cache[picture.unicode_path] = blocks
                        prepared.append(picture)
            finally:
                # When the scan is cancelled, don't wait for the pictures left: "with executor" does.
                executor.shutdown(cancel_futures=True)
                # Those analyzed so far stay in the cache.
                cache.commit()
        except MemoryError:
            logging.warning("Ran out of memory while preparing pictures")
            if on_incomplete is not None:
                on_incomplete()
        j.set_progress(len(needs_extraction))
    else:
        j = j.start_subjob(1)
    j.set_cancel_effect(job.CancelEffect.STEP_LOST)  # the matching isn't kept, only the analysis
    cache.close()
    return prepared, j


def get_chunks(pictures):
    chunk_size = get_chunk_size(len(pictures))
    logging.info("Creating chunks with a chunk size of %d for %d pictures", chunk_size, len(pictures))
    return [pictures[i : i + chunk_size] for i in range(0, len(pictures), chunk_size)]


def get_comparison_chunks(pictures, color_totals, threshold, match_scaled, match_rotated):
    """Returns ``(chunk_pairs, picinfo_extra)``: the pairs of chunks of ``pictures`` to compare,
    a chunk paired with None being compared with itself, and, for each picture's cache id,
    ``(lowest total, highest total, block count)``, for async_compare() to skip pairs.

    Only pictures that can match are put in the same chunks, or chunks that are compared:
    pictures with the same number of blocks, of the same dimensions unless ``match_scaled`` (or
    rotated ones with ``match_rotated``); and with near color totals. The average difference of
    two pictures' blocks, which has to be at most ``100 - threshold`` for them to match, is at
    least the difference of their color totals over their number of blocks. Within each such set,
    pictures are sorted by color total, so that only chunks of near pictures are compared.
    """
    limit = 100 - threshold
    sets = defaultdict(list)
    extra = {}
    for picture in pictures:
        block_count, totals = color_totals.get(picture.cache_id, (0, []))
        if not block_count or not totals:
            continue  # without blocks, a picture matches nothing
        if match_scaled:
            dimensions = None
        elif match_rotated:
            dimensions = tuple(sorted(picture.dimensions))
        else:
            dimensions = picture.dimensions
        extra[picture.cache_id] = (min(totals), max(totals), block_count)
        sets[(dimensions, block_count)].append(picture)
    chunk_size = get_chunk_size(len(extra))
    chunk_pairs = []
    for (_, block_count), same in sets.items():
        same.sort(key=lambda p: extra[p.cache_id][0])
        reach = (limit + 1) * block_count  # a pair whose totals differ by this much can't match
        chunks = [same[i : i + chunk_size] for i in range(0, len(same), chunk_size)]
        for index, chunk in enumerate(chunks):
            chunk_pairs.append((chunk, None))
            highest = max(extra[p.cache_id][1] for p in chunk)
            for other in chunks[index + 1 :]:
                if extra[other[0].cache_id][0] - highest >= reach:
                    break  # sorted: the chunks after it are even further
                chunk_pairs.append((chunk, other))
    return chunk_pairs, extra


def get_chunk_size(picture_count):
    min_chunk_count = multiprocessing.cpu_count() * 2  # have enough chunks to feed all subprocesses
    chunk_count = max(min_chunk_count, picture_count // DEFAULT_CHUNK_SIZE)
    return max(MIN_CHUNK_SIZE, (picture_count // chunk_count) + 1)


def get_match(first, second, percentage):
    if percentage < 0:
        percentage = 0
    return Match(first, second, percentage)


class SerialPool:
    """Stands in for a multiprocessing.Pool, and does the work in this process."""

    class Result:
        def __init__(self, value):
            self.value = value

        def ready(self):
            return True

        def wait(self, timeout=None):
            pass

        def get(self):
            return self.value

    def apply_async(self, func, args):
        return self.Result(func(*args))

    def close(self):
        pass

    join = terminate = close


def create_pool():
    try:
        return multiprocessing.Pool()
    except (OSError, ImportError) as e:
        # The system, a sandbox or a security program can deny us new processes, or the shared memory
        # they need. ImportError is for systems without the semaphores.
        logging.warning("Can't start other processes to compare pictures, so this will be slower: %s", e)
        return SerialPool()


def async_compare(ref_ids, other_ids, dbname, threshold, picinfo, match_rotated=False, totals=None):
    # The list of ids in ref_ids have to be compared to the list of ids in other_ids. other_ids
    # can be None. In this case, ref_ids has to be compared with itself
    # picinfo is a dictionary {pic_id: (dimensions, is_ref)}
    # totals, if given, is a dictionary {pic_id: (lowest color total, highest, block count)}: pairs
    # whose totals are too far apart to match are skipped (see get_comparison_chunks()).
    cache = get_cache(dbname, readonly=True)
    limit = 100 - threshold
    ref_pairs = list(cache.get_multiple(ref_ids))  # (rowid, [b, b2, ..., b8])
    if other_ids is not None:
        other_pairs = list(cache.get_multiple(other_ids))
        comparisons_to_do = [(r, o) for r in ref_pairs for o in other_pairs]
    else:
        comparisons_to_do = list(combinations(ref_pairs, 2))
    results = []
    for (ref_id, ref_blocks), (other_id, other_blocks) in comparisons_to_do:
        ref_dimensions, ref_is_ref = picinfo[ref_id]
        other_dimensions, other_is_ref = picinfo[other_id]
        if ref_is_ref and other_is_ref:
            continue
        if totals is not None:
            ref_low, ref_high, block_count = totals[ref_id]
            other_low, other_high, _ = totals[other_id]
            reach = (limit + 1) * block_count
            if other_low - ref_high >= reach or ref_low - other_high >= reach:
                continue
        if ref_dimensions != other_dimensions:
            if match_rotated:
                rotated_ref_dimensions = (ref_dimensions[1], ref_dimensions[0])
                if rotated_ref_dimensions != other_dimensions:
                    continue
            else:
                continue

        orientation_range = 1
        if match_rotated:
            orientation_range = 8

        for orientation_ref in range(orientation_range):
            try:
                diff = avgdiff(ref_blocks[orientation_ref], other_blocks[0], limit, MIN_ITERATIONS)
                percentage = 100 - diff
            except (DifferentBlockCountError, NoBlocksError):
                percentage = 0
            if percentage >= threshold:
                results.append((ref_id, other_id, percentage))
                break

    cache.close()
    return results


def getmatches(
    pictures,
    cache_path,
    threshold,
    match_scaled=False,
    match_rotated=False,
    picture_prescale=1,
    j=job.nulljob,
    on_incomplete=None,
):
    def get_picinfo(p):
        if match_scaled:
            return ((None, None), p.is_ref)
        else:
            return (p.dimensions, p.is_ref)

    def collect_results(total_comparisons, collect_all=False):
        # collect results and wait until the queue is small enough to accomodate a new results.
        nonlocal matches, comparison_count
        limit = 0 if collect_all else RESULTS_QUEUE_LIMIT
        while len(async_results) > limit:
            async_results[0].wait(RESULTS_WAIT)
            j.check_if_cancelled()
            ready, working = extract(lambda r: r.ready(), async_results)
            for result in ready:
                matches += result.get()
                async_results.remove(result)
                comparison_count += 1
        # About the NOQA below: I think there's a bug in pyflakes. To investigate...
        # TRANSLATORS: The plural form is chosen by {total}.
        progress_msg = trn(
            "Performed {count} of {total} chunk match",
            "Performed {count} of {total} chunk matches",
            total_comparisons,
        ).format(
            count=comparison_count,
            total=total_comparisons,
        )  # NOQA
        j.set_progress(comparison_count, progress_msg)

    pictures, j = prepare_pictures(
        pictures, cache_path, not match_scaled, match_rotated, picture_prescale, j=j, on_incomplete=on_incomplete
    )
    j = j.start_subjob([9, 1], tr("Preparing for matching"))
    cache = get_cache(cache_path)
    id2picture = {}
    for picture in pictures:
        try:
            picture.cache_id = cache.get_id(picture.unicode_path)
            id2picture[picture.cache_id] = picture
        except ValueError:
            pass
    cache.close()
    pictures = [p for p in pictures if hasattr(p, "cache_id")]
    totals = None
    if threshold > 0:
        # Only near pictures are compared. With a threshold of 0, every pair matches, even pictures
        # that can't be compared (0%), so every pair is compared as before.
        cache = get_cache(cache_path)
        orientations = 8 if match_rotated else 1
        color_totals = {
            rowid: (block_count, totals)
            for rowid, block_count, totals in cache.get_color_totals([p.cache_id for p in pictures], orientations)
        }
        cache.close()
        comparisons_to_do, totals = get_comparison_chunks(
            pictures, color_totals, threshold, match_scaled, match_rotated
        )
        del color_totals
        logging.info("%d chunk comparisons for %d pictures", len(comparisons_to_do), len(pictures))
    else:
        chunks = get_chunks(pictures)
        # We add a None element at the end of the chunk list because each chunk has to be compared
        # with itself. Thus, each chunk will show up as a ref_chunk having other_chunk set to None
        # once.
        comparisons_to_do = list(combinations(chunks + [None], 2))
    pool = create_pool()
    async_results = []
    matches = []
    comparison_count = 0
    j.start_job(len(comparisons_to_do))
    try:
        for ref_chunk, other_chunk in comparisons_to_do:
            picinfo = {p.cache_id: get_picinfo(p) for p in ref_chunk}
            ref_ids = [p.cache_id for p in ref_chunk]
            if other_chunk is not None:
                other_ids = [p.cache_id for p in other_chunk]
                picinfo.update({p.cache_id: get_picinfo(p) for p in other_chunk})
            else:
                other_ids = None
            chunk_totals = None
            if totals is not None:
                chunk_totals = {pic_id: totals[pic_id] for pic_id in picinfo}
            args = (ref_ids, other_ids, cache_path, threshold, picinfo, match_rotated, chunk_totals)
            async_results.append(pool.apply_async(async_compare, args))
            collect_results(len(comparisons_to_do))
        collect_results(len(comparisons_to_do), collect_all=True)
    except MemoryError:
        # Rare, but possible, even in 64bit situations (ref #264). What do we do now? We free us
        # some wiggle room, log about the incident, and stop matching right here. We then process
        # the matches we have. The rest of the process doesn't allocate much and we should be
        # alright.
        comparisons_to_do = chunks = pictures = None  # some wiggle room for the next statements
        logging.warning("Ran out of memory when scanning! We had %d matches.", len(matches))
        del matches[-len(matches) // 3 :]  # some wiggle room to ensure we don't run out of memory again.
        if on_incomplete is not None:
            on_incomplete()
    except BaseException:
        # The scan was cancelled, or failed. Without this, the workers would go on with the chunks
        # they have, and stay until dupeGuru quits, when they'd fail to send their results.
        pool.terminate()
        pool.join()
        raise
    pool.close()
    result = []
    # TRANSLATORS: The plural form is chosen by {total}.
    progress_msg = trn(
        "Verified {count} of {total} match",
        "Verified {count} of {total} matches",
        len(matches),
    )
    myiter = j.iter_with_progress(
        iterconsume(matches, reverse=False),
        progress_msg,
        every=10,
        count=len(matches),
    )
    for ref_id, other_id, percentage in myiter:
        ref = id2picture[ref_id]
        other = id2picture[other_id]
        if percentage == 100 and (ref.digest is None or ref.digest != other.digest):
            # Only the same file contents are 100%. Without a digest, as with a file that can't be
            # read, we don't know.
            percentage = 99
        if percentage >= threshold:
            ref.dimensions  # pre-read dimensions for display in results
            other.dimensions
            result.append(get_match(ref, other, percentage))
    pool.join()
    return result


multiprocessing.freeze_support()

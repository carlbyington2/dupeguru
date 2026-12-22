# Created By: Virgil Dupras
# Created On: 2011-04-20
# Copyright 2015 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

from collections import defaultdict
from itertools import combinations

from dupeguru.hscommon.trans import trn

from dupeguru.core.engine import Match


def get_identical_sets(files, match_scaled, j):
    """Returns lists of pictures from ``files`` that have the same EXIF timestamp, and the same
    dimensions unless ``match_scaled``.

    Every picture of a list matches every other one of it at 100%. Grouping them this way takes
    time and memory in proportion to the number of pictures, where a match for each pair grows with
    the square of the number of pictures that share a timestamp, as burst shots or a camera whose
    clock was never set do.
    """
    timestamp2pics = defaultdict(dict)  # a dict keeps the pictures in order and each one once
    # TRANSLATORS: The plural form is chosen by {total}.
    progress_msg = trn(
        "Read EXIF from {count} of {total} picture",
        "Read EXIF from {count} of {total} pictures",
        len(files),
    )
    for picture in j.iter_with_progress(files, progress_msg):
        timestamp = picture.exif_timestamp
        if timestamp:
            timestamp2pics[timestamp][picture] = None
    if "0000:00:00 00:00:00" in timestamp2pics:  # very likely false matches
        del timestamp2pics["0000:00:00 00:00:00"]
    result = []
    for pictures in timestamp2pics.values():
        if len(pictures) < 2:
            continue
        if match_scaled:
            result.append(list(pictures))
        else:
            # Dimensions are only read for pictures that share a timestamp.
            dimensions2pics = defaultdict(list)
            for picture in pictures:
                dimensions2pics[picture.dimensions].append(picture)
            result += [pics for pics in dimensions2pics.values() if len(pics) > 1]
    return result


def getmatches(files, match_scaled, j):
    """Returns a :class:`~core.engine.Match` for every pair of pictures of each list from
    :func:`get_identical_sets`. The scanner builds groups from those lists instead."""
    matches = []
    for pictures in get_identical_sets(files, match_scaled, j):
        matches += [Match(p1, p2, 100) for p1, p2 in combinations(pictures, 2)]
    return matches

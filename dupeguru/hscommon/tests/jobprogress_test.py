# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import pytest

from dupeguru.hscommon.jobprogress.job import Job
from dupeguru.hscommon.testutil import eq_


@pytest.mark.parametrize("count", [0, 1, 7, 100, 250, 5000])
@pytest.mark.parametrize("every", [1, 100])
def test_iter_with_progress_ends_at_its_end(count, every):
    # It ended at 100 elements, whatever their number: the progress of 5000 went back to 2%.
    progress = []
    descs = []

    def callback(p, desc=""):
        progress.append(p)
        descs.append(desc)
        return True

    j = Job(1, callback)
    eq_(list(j.iter_with_progress(range(count), "{count} of {total}", every)), list(range(count)))
    eq_(progress, sorted(progress))
    eq_(progress[-1], 100)
    eq_(descs[-1], f"{count} of {count}")

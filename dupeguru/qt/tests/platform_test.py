# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import pytest

from dupeguru.hscommon.testutil import eq_
from dupeguru.qt.platform import find_base_path


@pytest.mark.parametrize("folder, expected", [("locale", "."), ("dupeguru/locale", "dupeguru")])
def test_find_base_path(tmp_path, folder, expected):
    # The Debian package was English only: its locale folder is beside the dupeguru folder.
    package = tmp_path / "dupeguru"
    package.mkdir()
    (tmp_path / folder).mkdir()
    eq_(find_base_path(str(package)), str(tmp_path / expected))


def test_find_base_path_prefers_the_package(tmp_path):
    # With pip, the parent is site-packages, where a locale folder belongs to something else.
    package = tmp_path / "dupeguru"
    (package / "locale").mkdir(parents=True)
    (tmp_path / "locale").mkdir()
    eq_(find_base_path(str(package)), str(package))

# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import pytest

pytest.importorskip("PyQt6")
from PyQt6.QtGui import QImage  # noqa: E402

pytest.importorskip("dupeguru.qt.dg_rc", reason="The build makes it.")

ICONS = ["logo_se", "logo_se_big", "plus", "minus", "search_clear_13", "exchange", "error"]
ICONS += ["zoom_in", "zoom_out", "zoom_original", "zoom_best_fit"]


def test_logo_loads():
    from dupeguru.qt.app import DupeGuru

    assert not QImage(f":/{DupeGuru.LOGO_NAME}").isNull()
    assert not QImage(f":/{DupeGuru.LOGO_NAME}_big").isNull()


@pytest.mark.parametrize("name", ICONS)
def test_icons_load(name):
    assert not QImage(f":/{name}").isNull()

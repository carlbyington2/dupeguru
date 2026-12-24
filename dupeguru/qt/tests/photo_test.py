# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import struct

import pytest

pytest.importorskip("PyQt6")
from PyQt6.QtGui import QColor, QImage, QImageReader  # noqa: E402

try:
    from dupeguru.qt.pe import photo as photo_module  # noqa: E402
    from dupeguru.qt.pe.photo import File  # noqa: E402
except ImportError:
    pytest.skip("Can't import the block module, probably hasn't been compiled.", allow_module_level=True)

BLOCKS_PER_SIDE = 15

# Where the pixel (x, y) of the upright w x h picture is stored, for each EXIF orientation.
STORED_AT = {
    1: lambda x, y, w, h: (x, y),
    2: lambda x, y, w, h: (w - 1 - x, y),
    3: lambda x, y, w, h: (w - 1 - x, h - 1 - y),
    4: lambda x, y, w, h: (x, h - 1 - y),
    5: lambda x, y, w, h: (y, x),
    6: lambda x, y, w, h: (y, w - 1 - x),
    7: lambda x, y, w, h: (h - 1 - y, w - 1 - x),
    8: lambda x, y, w, h: (h - 1 - y, x),
}


def save_picture(path, w, h, orientation):
    """Saves the same w x h picture, stored as ``orientation`` has it."""
    size = (h, w) if orientation >= 5 else (w, h)
    image = QImage(*size, QImage.Format.Format_RGB888)
    for y in range(h):
        for x in range(w):
            # No symmetry, and no two channels alike: any mixup shows.
            color = QColor(40 + 150 * x // w, 30 + 120 * y // h, 200 - 100 * x * y // (w * h))
            image.setPixelColor(*STORED_AT[orientation](x, y, w, h), color)
    assert image.save(str(path))


@pytest.mark.parametrize("prescale_multiplier", [0, 10])  # 0: not prescaled. 10: to 150 pixels
@pytest.mark.parametrize("orientation", range(1, 9))
def test_blocks_are_those_of_the_upright_picture(tmp_path, orientation, prescale_multiplier):
    # Orientations 5 and 7, a flip and a rotation together, used to have wrong blocks.
    def get_blocks(name, orientation):
        path = tmp_path / name
        save_picture(path, 300, 210, orientation)
        photo = File(path)
        photo._prescale_multiplier = prescale_multiplier
        return photo.get_blocks(BLOCKS_PER_SIDE, orientation)

    upright = get_blocks("upright.png", 1)
    assert len(set(upright)) > 100
    blocks = get_blocks("stored.png", orientation)
    assert len(blocks) == len(upright)
    # Scaling a rotated picture may round differently.
    assert max(abs(a - b) for p, q in zip(blocks, upright) for a, b in zip(p, q)) <= 1


def test_pictures_of_a_plugin_are_handled_when_it_is_installed(tmp_path, monkeypatch):
    def handled(name):
        path = tmp_path / name
        path.write_bytes(b"x")
        return File.can_handle(path)

    monkeypatch.setattr(photo_module, "supported_exts", lambda: frozenset({"jpg", "ico", "svg"}))
    assert handled("a.jpg") and handled("a.JFIF") and handled("a.jpe")
    assert not handled("a.heic") and not handled("a.cr2")
    assert not handled("a.ico") and not handled("a.svg")  # though Qt supports them
    monkeypatch.setattr(photo_module, "supported_exts", lambda: frozenset({"jpg", "heic", "cr2", "eps"}))
    assert handled("a.heic") and handled("a.CR2")
    assert not handled("a.avif") and not handled("a.eps")


def test_supported_exts():
    assert {"png", "bmp"} <= photo_module.supported_exts()


def test_the_orientation_of_a_picture_that_a_plugin_reads_is_left_to_it(tmp_path):
    # Some have EXIF data in reach: we'd turn upright pictures.
    tiff = b"II*\0" + struct.pack("<IHHHIII", 8, 1, 0x112, 3, 1, 6, 0)  # its only tag: Orientation = 6
    exif = b"\xff\xd8\xff\xe1" + struct.pack(">H", len(tiff) + 8) + b"Exif\0\0" + tiff
    for name, orientation in [("a.jpg", 6), ("a.raf", 0), ("a.JXL", 0)]:
        path = tmp_path / name
        path.write_bytes(exif)
        assert File(path).get_orientation() == orientation


def test_large_pictures_are_read(tmp_path):
    # Of 95 megapixels: more than the 256 MB that Qt allows by default.
    path = tmp_path / "large.png"
    image = QImage(10000, 9500, QImage.Format.Format_Grayscale8)
    image.fill(100)
    image = image.convertToFormat(QImage.Format.Format_RGB888)
    assert image.save(str(path))
    assert QImageReader.allocationLimit() >= 1024
    assert len(File(path).get_blocks(BLOCKS_PER_SIDE)) == BLOCKS_PER_SIDE**2

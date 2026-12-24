# Copyright 2016 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import logging

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QImage, QImageReader, QTransform

from dupeguru.core.pe.photo import Photo as PhotoBase

from dupeguru.qt.pe.block import getblocks


class File(PhotoBase):
    def _plat_get_dimensions(self):
        try:
            ir = QImageReader(str(self.path))
            size = ir.size()
            if size.isValid():
                return (size.width(), size.height())
            else:
                return (0, 0)
        except OSError:
            logging.warning("Could not read image '%s'", str(self.path))
            return (0, 0)

    def _plat_get_blocks(self, block_count_per_side, orientation):
        image = QImage(str(self.path))
        image = image.convertToFormat(QImage.Format.Format_RGB888)
        if not isinstance(orientation, int):
            logging.warning(
                "Orientation for file '%s' was a %s '%s', not an int.",
                str(self.path),
                type(orientation),
                orientation,
            )
            try:
                orientation = int(orientation)
            except Exception as e:
                logging.exception(
                    "Skipping transformation because could not convert %s to int. %s",
                    type(orientation),
                    e,
                )
                return getblocks(image, block_count_per_side)
        if 2 <= orientation <= 8:
            t = QTransform()
            if orientation == 2:
                t.scale(-1, 1)
            elif orientation == 3:
                t.rotate(180)
            elif orientation == 4:
                t.scale(1, -1)
            elif orientation == 5:
                t.scale(-1, 1)
                t.rotate(90)
            elif orientation == 6:
                t.rotate(90)
            elif orientation == 7:
                t.scale(-1, 1)
                t.rotate(270)
            elif orientation == 8:
                t.rotate(270)
            # getblocks() reads 3 bytes per pixel. Qt keeps the format for a flip or a rotation, but
            # returns 4 bytes per pixel for both together, as orientations 5 and 7 are.
            image = image.transformed(t).convertToFormat(QImage.Format.Format_RGB888)
        prescale_multiplier = getattr(self, "_prescale_multiplier", 30)
        if prescale_multiplier > 0:
            target_size = block_count_per_side * prescale_multiplier
            if image.width() > target_size or image.height() > target_size:
                image = image.scaled(
                    target_size,
                    target_size,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
        return getblocks(image, block_count_per_side)

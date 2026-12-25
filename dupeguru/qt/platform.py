# Copyright 2016 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import os.path as op
from dupeguru.hscommon.plat import ISWINDOWS, ISOSX, ISLINUX


def find_base_path(package_path):
    """Returns the folder with our "locale" and "help" folders.

    They're in the dupeguru folder when installed with pip, and beside it in the Debian package, after
    "make install" and in the frozen Windows and macOS programs.
    """
    parent = op.dirname(package_path)
    if not op.isdir(op.join(package_path, "locale")) and op.isdir(op.join(parent, "locale")):
        return parent
    return package_path


BASE_PATH = find_base_path(op.dirname(op.dirname(op.abspath(__file__))))
HELP_PATH = op.join(BASE_PATH, "help", "en")

if ISWINDOWS:
    INITIAL_FOLDER_IN_DIALOGS = "C:\\"
elif ISOSX:
    INITIAL_FOLDER_IN_DIALOGS = "/"
elif ISLINUX:
    INITIAL_FOLDER_IN_DIALOGS = "/"
else:
    # unsupported platform, however '/' is a good guess for a path which is available
    INITIAL_FOLDER_IN_DIALOGS = "/"

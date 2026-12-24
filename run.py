#!/usr/bin/python3
# Copyright 2017 Virgil Dupras
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import sys
import os.path as op
import os
import logging
import multiprocessing.util

from PyQt6.QtCore import QDir
from PyQt6.QtGui import QIcon
from PyQt6.QtWidgets import QApplication, QDialog

from dupeguru.hscommon.trans import install_gettext_trans_under_qt
from dupeguru.qt.error_report_dialog import install_excepthook
from dupeguru.qt.util import setup_qt_logging, create_qsettings
from dupeguru.qt import dg_rc  # noqa: F401
from dupeguru.qt.platform import BASE_PATH
from dupeguru.core import __full_version__, __appname__

# SIGQUIT is not defined on Windows
if sys.platform == "win32":
    from signal import signal, SIGINT, SIGTERM

    SIGQUIT = SIGTERM
else:
    from signal import signal, SIGINT, SIGTERM, SIGQUIT

global dgapp
dgapp = None

# recommend Qt6 to use the X11 interfaces since Fedora now runs wayland
# and under wayland, Qt6 application window does not use the proper
# styling.
if sys.platform.startswith("linux"):
    os.environ.setdefault("QT_QPA_PLATFORM", "xcb")


def signal_handler(sig, frame):
    if dgapp is None:
        return
    if sig in (SIGINT, SIGTERM, SIGQUIT):
        dgapp.SIGTERM.emit()


def setup_signals():
    signal(SIGINT, signal_handler)
    signal(SIGTERM, signal_handler)
    signal(SIGQUIT, signal_handler)


def main():
    app = QApplication(sys.argv)
    app.setDesktopFileName("dupeguru")
    QApplication.setOrganizationName("Hardcoded Software")
    QApplication.setApplicationName(__appname__)
    QApplication.setApplicationVersion(__full_version__)
    QDir.addSearchPath("images", op.join(BASE_PATH, "images"))
    setup_qt_logging()
    settings = create_qsettings()
    lang = settings.value("Language")
    if "--smoke-test" not in sys.argv:
        if not lang:
            # First run: ask for the interface language before building the UI, so that it is
            # displayed in the chosen language right away (no restart needed).
            from dupeguru.qt.language_dialog import LanguageDialog

            dialog = LanguageDialog()
            if dialog.exec() == QDialog.DialogCode.Accepted:
                lang = dialog.selectedLanguage()
                settings.setValue("Language", lang)
                settings.sync()
    locale_folder = op.join(BASE_PATH, "locale")
    install_gettext_trans_under_qt(locale_folder, lang)
    # Handle OS signals
    setup_signals()
    # Let the Python interpreter runs every 500ms to handle signals.  This is
    # required because Python cannot handle signals while the Qt event loop is
    # running.
    from PyQt6.QtCore import QTimer

    timer = QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)
    # Many strings are translated at import time, so this is why we only import after the translator
    # has been installed
    from dupeguru.qt.app import DupeGuru

    app.setWindowIcon(QIcon(f"images:{DupeGuru.LOGO_NAME}_32.png"))
    global dgapp
    dgapp = DupeGuru()
    install_excepthook("https://github.com/carlbyington2/dupeguru/issues")
    # Verify frozen-app startup without relying on visible window handles in CI.
    if "--smoke-test" in sys.argv:
        QTimer.singleShot(1000, lambda: os._exit(0))
    result = app.exec()
    # Everything is saved in DupeGuru.shutdown(). Tearing down the QApplication and the
    # remaining top-level widgets one by one can crash in PyQt's cleanup (SEGV in
    # sip_api_get_address under release_QApplication), so exit without it.
    # That also skips what multiprocessing does at exit: stop the workers of a Picture scan that is
    # still running, and release its semaphores.
    multiprocessing.util._exit_function()
    logging.shutdown()
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(result)
    return result


if __name__ == "__main__":
    sys.exit(main())

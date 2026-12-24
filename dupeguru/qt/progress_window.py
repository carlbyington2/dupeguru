# Copyright 2016 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QKeySequence
from PyQt6.QtWidgets import QDialog, QMessageBox, QVBoxLayout, QLabel, QProgressBar, QPushButton

from dupeguru.hscommon.jobprogress.job import CancelEffect
from dupeguru.hscommon.trans import tr


class ProgressDialog(QDialog):
    """Escape and closing the window do what the Cancel button does. QDialog would only hide the
    window, and leave the job running."""

    def __init__(self, parent, flags, cancel_func):
        super().__init__(parent, flags)
        self._cancel_func = cancel_func

    def keyPressEvent(self, event):
        if event.matches(QKeySequence.StandardKey.Cancel):
            self._cancel_func()
        else:
            super().keyPressEvent(event)

    def closeEvent(self, event):
        # Only when the user closes it, not when ProgressWindow.close() does, or dupeGuru quitting.
        if event.spontaneous():
            event.ignore()
            QTimer.singleShot(0, self._cancel_func)
        else:
            super().closeEvent(event)


class ProgressWindow:
    def __init__(self, parent, model):
        self._window = None
        self.parent = parent
        self.model = model
        model.view = self
        # We don't have access to QProgressDialog's labels directly, so we se the model label's view
        # to self and we'll refresh them together.
        self.model.jobdesc_textfield.view = self
        self.model.progressdesc_textfield.view = self

    # --- Callbacks
    def refresh(self):  # Labels
        if self._window is not None:
            self._window.setWindowTitle(self.model.jobdesc_textfield.text)
            self._label.setText(self.model.progressdesc_textfield.text)

    def set_progress(self, last_progress):
        if self._window is not None:
            if last_progress < 0:
                self._progress_bar.setRange(0, 0)
            else:
                self._progress_bar.setRange(0, 100)
            self._progress_bar.setValue(last_progress)

    def show(self):
        flags = Qt.WindowType.CustomizeWindowHint | Qt.WindowType.WindowTitleHint | Qt.WindowType.WindowSystemMenuHint
        self._window = ProgressDialog(self.parent, flags, self.cancel)
        self._setup_ui()
        self._window.setModal(True)
        self._timer = QTimer(self._window)
        self._timer.timeout.connect(self.model.pulse)
        self._window.show()
        self._timer.start(500)

    def _setup_ui(self):
        self._window.setWindowTitle(tr("Cancel"))
        vertical_layout = QVBoxLayout(self._window)
        self._label = QLabel("", self._window)
        vertical_layout.addWidget(self._label)
        self._progress_bar = QProgressBar(self._window)
        self._progress_bar.setRange(0, 100)
        vertical_layout.addWidget(self._progress_bar)
        self._cancel_button = QPushButton(tr("Cancel"), self._window)
        self._cancel_button.clicked.connect(self.cancel)
        vertical_layout.addWidget(self._cancel_button)

    def cancel(self):
        if self._window is not None and self.model.confirm_cancel(self._confirm_cancel):
            self.close()

    def _confirm_cancel(self):
        # The job goes on while the question is open. If it passes to another step, what this says of
        # its progress until now stays true.
        messages = {
            CancelEffect.ALL_LOST: tr("Are you sure you want to cancel? All progress will be lost."),
            CancelEffect.STEP_LOST: tr(
                "Are you sure you want to cancel? Only the progress of the current step will be lost."
            ),
            CancelEffect.KEPT: tr(
                "Are you sure you want to cancel? The files analyzed so far won't need to be analyzed again."
            ),
            CancelEffect.NOT_UNDONE: tr("Are you sure you want to cancel? What has been done so far won't be undone."),
        }
        confirm_dialog = QMessageBox(
            QMessageBox.Icon.Question,
            tr("Cancel?"),
            messages[self.model.cancel_effect],
            QMessageBox.StandardButton.No | QMessageBox.StandardButton.Yes,
            self._window,
        )
        confirm_dialog.setDefaultButton(QMessageBox.StandardButton.No)
        return confirm_dialog.exec() == QMessageBox.StandardButton.Yes

    def close(self):
        # it seems it is possible for close to be called without a corresponding
        # show, only perform a close if there is a window to close
        if self._window is not None:
            self._timer.stop()
            del self._timer
            self._window.close()
            self._window.setParent(None)
            self._window = None

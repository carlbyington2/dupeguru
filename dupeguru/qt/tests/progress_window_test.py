# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

"""Cancelling a job from its progress window, while it runs and just after it ended."""

import threading

import pytest

pytest.importorskip("PyQt6")
from PyQt6.QtCore import Qt  # noqa: E402
from PyQt6.QtTest import QTest  # noqa: E402
from PyQt6.QtWidgets import QApplication, QMessageBox  # noqa: E402

from dupeguru.hscommon.gui.progress_window import ProgressWindow as ProgressWindowModel  # noqa: E402
from dupeguru.hscommon.jobprogress.job import CancelEffect  # noqa: E402
from dupeguru.hscommon.testutil import eq_  # noqa: E402
from dupeguru.qt import progress_window  # noqa: E402

YES = QMessageBox.StandardButton.Yes
NO = QMessageBox.StandardButton.No


class RunningJob:
    """A job that runs until ``end()``, and its window. ``answers`` are those to the confirmation,
    asked once each."""

    def __init__(self, monkeypatch, answers, discard=None, end_while_asked=False):
        self.app = QApplication.instance() or QApplication([])
        self.finished = []
        self.cancelled = []
        self.answers = answers
        self.end_while_asked = end_while_asked
        self._end = threading.Event()
        self.model = ProgressWindowModel(self.finished.append, None, discard, self.cancelled.append)
        self.window = progress_window.ProgressWindow(None, self.model)
        monkeypatch.setattr(progress_window.QMessageBox, "exec", lambda box: self._answer())
        self.model.run("job", "title", self._job)

    def _job(self, j):
        while not self._end.wait(0.005):
            j.check_if_cancelled()

    def _answer(self):
        if self.end_while_asked:
            self.end()
        self.model.pulse()  # as the timer does while the question is open
        eq_(self.finished, [])
        return self.answers.pop(0)

    def end(self):
        self._end.set()
        self.wait()

    def wait(self):
        for _ in range(400):
            if not self.model._job_running:
                return
            QTest.qWait(5)
        raise AssertionError("still running")


def press_button(window):
    window._cancel_button.click()


def press_escape(window):
    QTest.keyClick(window._window, Qt.Key.Key_Escape)


@pytest.mark.parametrize("cancel", [press_button, press_escape])
def test_cancel(monkeypatch, cancel):
    # Escape used to hide the window, without cancelling the job.
    job = RunningJob(monkeypatch, [NO, YES])
    cancel(job.window)
    assert job.window._window.isVisible()
    assert job.model._job_running
    cancel(job.window)
    assert job.window._window is None
    job.wait()
    eq_(job.finished, [])
    eq_(job.answers, [])


def test_job_that_ends_while_asked_is_finished_after_the_answer(monkeypatch):
    # It was finished at once, with its messages over the question, and answering Yes then crashed.
    job = RunningJob(monkeypatch, [NO], end_while_asked=True)
    press_button(job.window)
    job.model.pulse()
    eq_(job.finished, ["job"])
    assert job.window._window is None


@pytest.mark.parametrize("discarded, finished", [(True, []), (False, ["job"])])
def test_cancelling_a_job_that_ended_while_asked(monkeypatch, discarded, finished):
    asked = []
    job = RunningJob(monkeypatch, [YES], lambda jobid: asked.append(jobid) or discarded, end_while_asked=True)
    press_button(job.window)
    eq_(asked, ["job"])
    if not discarded:
        job.model.pulse()
    eq_(job.finished, finished)
    assert job.window._window is None


@pytest.mark.parametrize(
    "effect, expected",
    [
        (None, "All progress will be lost."),
        (CancelEffect.STEP_LOST, "Only the progress of the current step will be lost."),
        (CancelEffect.KEPT, "The files analyzed so far won't need to be analyzed again."),
        (CancelEffect.NOT_UNDONE, "What has been done so far won't be undone."),
    ],
)
def test_the_question_tells_what_cancelling_does(monkeypatch, effect, expected):
    job = RunningJob(monkeypatch, [NO])
    texts = []
    monkeypatch.setattr(progress_window.QMessageBox, "exec", lambda box: texts.append(box.text()) or NO)
    if effect is not None:
        job.model._job.start_subjob([3, 7]).start_subjob(1).set_cancel_effect(effect)
    press_button(job.window)
    job.end()
    eq_(texts, [f"Are you sure you want to cancel? {expected}"])


def test_cancelling_a_job_that_changes_files_waits_for_it_to_stop(monkeypatch):
    # Its window closed at once, while a file was still being copied, and nothing showed what it did.
    job = RunningJob(monkeypatch, [YES])
    stop = threading.Event()
    job.model._job.set_cancel_effect(CancelEffect.NOT_UNDONE)
    monkeypatch.setattr(job.model._job, "check_if_cancelled", lambda: stop.wait(5) and None)
    press_button(job.window)
    assert job.model.job_cancelled
    job.model.pulse()
    assert job.window._window.isVisible()
    press_button(job.window)  # doesn't ask again
    eq_(job.cancelled, [])
    stop.set()
    job.end()
    job.model.pulse()
    assert job.window._window is None
    eq_(job.cancelled, ["job"])
    eq_(job.finished, [])

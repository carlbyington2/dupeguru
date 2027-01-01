# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import logging
import sys

import pytest

from dupeguru.core.tests.base import NamedObject, TestApp, wait_for_custom_commands
from dupeguru.core.engine import Group, Match
from dupeguru.core.util import fill_command, split_command
from dupeguru.hscommon.testutil import eq_


@pytest.mark.parametrize(
    "command, expected",
    [
        (r"C:\Tools\diff.exe %d %r", [r"C:\Tools\diff.exe", "%d", "%r"]),
        (r'"C:\Program Files\Diff\diff.exe" "%d" "%r"', [r"C:\Program Files\Diff\diff.exe", "%d", "%r"]),
        (r'"\\server\share\diff.exe" "%d"', [r"\\server\share\diff.exe", "%d"]),
        (r"C:\Users\O'Brien\diff.exe %d", [r"C:\Users\O'Brien\diff.exe", "%d"]),
        (r'copy.exe "%d" "C:\My Files\"', ["copy.exe", "%d", "C:\\My Files\\"]),
        (r'diff.exe --left="%d" ""', ["diff.exe", "--left=%d", ""]),
    ],
)
def test_split_command_on_windows(command, expected):
    eq_(split_command(command, windows=True), expected)


@pytest.mark.parametrize(
    "command, expected",
    [
        ("diff %d %r", ["diff", "%d", "%r"]),
        (r"/opt/my\ tools/diff '%d' #1", ["/opt/my tools/diff", "%d", "#1"]),
        ("""sh -c 'diff "$1" "$2" > /tmp/x' sh %d %r""", ["sh", "-c", 'diff "$1" "$2" > /tmp/x', "sh", "%d", "%r"]),
    ],
)
def test_split_command_elsewhere(command, expected):
    eq_(split_command(command, windows=False), expected)


@pytest.mark.parametrize("windows", [True, False])
def test_split_command_with_a_quote_left_open(windows):
    with pytest.raises(ValueError):
        split_command('diff "%d', windows=windows)


def test_placeholders_in_file_names_are_kept():
    eq_(fill_command(["x", "%d", "--ref=%r"], "/a/50%ready", "/a/100%done"), ["x", "/a/50%ready", "--ref=/a/100%done"])


class TestInvoke:
    @pytest.fixture
    def app(self, monkeypatch):
        app = TestApp().app
        files = [NamedObject(name) for name in ("ref", "50%ready", "other")]
        group = Group()
        for file in files[1:]:
            group.add_match(Match(files[0], file, 100))
        group.add_match(Match(files[1], files[2], 100))
        app.results.groups = [group]
        app.selected_dupes = group.dupes
        app.messages = []
        monkeypatch.setattr(app.view, "show_message", app.messages.append)
        return app

    def invoke(self, app, monkeypatch, command):
        monkeypatch.setattr(app.view, "get_default", lambda key: command if key == "CustomCommand" else None)
        app.invoke_custom_command()
        return app.messages

    def test_runs_once_for_each_selected_file(self, app, monkeypatch, tmp_path):
        script = tmp_path / "my script.py"
        script.write_text("import sys\nopen(sys.argv[1], 'a').write(repr(sys.argv[2:]) + '\\n')\n")
        out = tmp_path / "out"
        eq_(self.invoke(app, monkeypatch, f'"{sys.executable}" "{script}" "{out}" %d "%r"'), [])
        wait_for_custom_commands()
        ref = app.results.groups[0].ref
        eq_(out.read_text().splitlines(), [repr([str(d.path), str(ref.path)]) for d in app.selected_dupes])

    def test_does_not_wait_for_the_program(self, app, monkeypatch, tmp_path, caplog):
        # The window was frozen until a diff viewer was closed.
        caplog.set_level(logging.INFO)
        script = tmp_path / "viewer.py"
        script.write_text(
            "import os, sys, time\n"
            "for _ in range(200):\n"
            "    if os.path.exists(sys.argv[1]):\n"
            "        sys.exit('closed ' + os.path.basename(sys.argv[2]))\n"
            "    time.sleep(0.05)\n"
            "sys.exit('dupeGuru is waiting')\n"
        )
        closed = tmp_path / "closed"
        eq_(self.invoke(app, monkeypatch, f'"{sys.executable}" "{script}" "{closed}" %d'), [])
        closed.touch()
        wait_for_custom_commands()
        outputs = [record.getMessage() for record in caplog.records if "Custom command" in record.getMessage()]
        eq_(len(outputs), 2)
        for output, dupe in zip(outputs, app.selected_dupes):
            # Not the path: the log shows the output as bytes, with each "\\" of Windows doubled.
            assert f"closed {dupe.name}" in output

    @pytest.mark.parametrize("command", [None, "", "  "])
    def test_no_command(self, app, monkeypatch, command):
        eq_(
            self.invoke(app, monkeypatch, command),
            ["You have no custom command set up. Set it up in your preferences."],
        )

    def test_a_program_that_cannot_run_is_reported_once(self, app, monkeypatch):
        eq_(len(app.selected_dupes), 2)
        messages = self.invoke(app, monkeypatch, "no-such-program-here %d")
        eq_(len(messages), 1)
        assert messages[0].startswith("Failed to execute custom command: ")

    def test_a_quote_left_open_is_reported(self, app, monkeypatch):
        messages = self.invoke(app, monkeypatch, 'diff "%d')
        eq_(len(messages), 1)
        assert messages[0].startswith("Invalid custom command syntax: ")

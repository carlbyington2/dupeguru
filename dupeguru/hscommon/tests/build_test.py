# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

from dupeguru.hscommon.build import fix_qt_resource_file
from dupeguru.hscommon.testutil import eq_


def test_fix_qt_resource_file_keeps_the_data(tmp_path):
    # Every line that started with "#" was removed, those of the images too: none of them loaded.
    path = tmp_path / "dg_rc.py"
    path.write_bytes(
        b"# Created by: The Resource Compiler for Qt version 6\n"
        b"# WARNING! All changes made in this file will be lost! \xe9\n"
        b"\n"
        b"from PySide6 import QtCore\n"
        b"\n"
        b'qt_resource_data = b"\\\n'
        b"PNG\\x0d\\\n"
        b"#\\x0c\\xca\\\n"
        b'#acc#"\n'
    )
    fix_qt_resource_file(path)
    contents = path.read_bytes()
    assert contents.isascii()
    assert b"from PyQt6 import QtCore" in contents
    namespace = {}
    exec(contents.replace(b"from PyQt6 import QtCore", b""), namespace)
    eq_(namespace["qt_resource_data"], b"PNG\x0d#\x0c\xca#acc#")

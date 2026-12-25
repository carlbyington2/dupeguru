from pathlib import Path
import shutil
import subprocess
import sys

from setuptools import setup, Extension
from setuptools.command.build_py import build_py
from setuptools.errors import SetupError

exts = [
    Extension(
        "dupeguru.core.pe._block",
        [
            str(Path("dupeguru", "core", "pe", "modules", "block.c")),
            str(Path("dupeguru", "core", "pe", "modules", "common.c")),
        ],
        include_dirs=[str(Path("dupeguru", "core", "pe", "modules"))],
    ),
    Extension(
        "dupeguru.core.pe._cache",
        [
            str(Path("dupeguru", "core", "pe", "modules", "cache.c")),
            str(Path("dupeguru", "core", "pe", "modules", "common.c")),
        ],
        include_dirs=[str(Path("dupeguru", "core", "pe", "modules"))],
    ),
    Extension("dupeguru.qt.pe._block_qt", [str(Path("dupeguru", "qt", "pe", "modules", "block.c"))]),
]

headers = [str(Path("dupeguru", "core", "pe", "modules", "common.h"))]


class BuildPy(build_py):
    """Also builds the translations and the help, and puts them in the package."""

    def run(self):
        if not Path("dupeguru", "qt", "dg_rc.py").exists():
            self.build_icons()
        super().run()
        if self.editable_mode:
            return
        for option, folder in [("--loc", "locale"), ("--alldoc", "help")]:
            subprocess.check_call([sys.executable, "build.py", option])
            dest = Path(self.build_lib, "dupeguru", folder)
            shutil.rmtree(dest, ignore_errors=True)
            # The dot files are only for sphinx to find out what to build again.
            shutil.copytree(Path("build", folder), dest, ignore=shutil.ignore_patterns(".doctrees", ".buildinfo*"))

    def build_icons(self):
        if shutil.which("pyside6-rcc") is None:
            raise SetupError(
                "pyside6-rcc is needed to build the icons. It's in the PySide6-Essentials package on PyPI, "
                "and in pyside6-tools on Fedora, Debian and Ubuntu."
            )
        subprocess.check_call([sys.executable, "build.py", "--icons"])


setup(ext_modules=exts, headers=headers, cmdclass={"build_py": BuildPy})

#!/usr/bin/env python3
"""Sets the version for a PyPI release from the last yyyymmdd tag in git.

It's 4.3.1.20261230 for the commit with the tag 20261230, and 4.3.1.20261230.post14 for the commit 14 commits
after it. PyPI doesn't take the other version numbers we use, with a git hash. The source archive has no git
history, so write the version to dupeguru/core/__init__.py. Don't commit that.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAG_PATTERN = "20[0-9][0-9][0-1][0-9][0-3][0-9]"


def main():
    command = ["git", "describe", "--tags", "--long", "--match", TAG_PATTERN]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"There's no yyyymmdd tag before this commit. {result.stderr.strip()}")
    date, commits, _ = result.stdout.strip().split("-")

    path = ROOT / "dupeguru" / "core" / "__init__.py"
    text = path.read_text(encoding="utf-8")
    base = re.search(r'^__version__ = "(\d+\.\d+\.\d+)', text, re.MULTILINE).group(1)
    version = f"{base}.{date}"
    if commits != "0":
        version += f".post{commits}"
    text = re.sub(r'^(__version__|__full_version__) = ".*"', rf'\1 = "{version}"', text, flags=re.MULTILINE)
    path.write_text(text, encoding="utf-8")
    print(version)


if __name__ == "__main__":
    main()

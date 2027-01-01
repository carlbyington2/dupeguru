# Copyright 2016 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import time
import logging
import re
import shlex
import subprocess
import sys
import os
import tempfile
import threading

from dupeguru.hscommon.plat import ISWINDOWS
from dupeguru.hscommon.util import format_time_decimal


def format_timestamp(t, delta):
    if delta:
        return format_time_decimal(t)
    else:
        if t > 0:
            return time.strftime("%Y/%m/%d %H:%M:%S", time.localtime(t))
        else:
            return "---"


def format_words(w):
    def do_format(w):
        if isinstance(w, list):
            return "(%s)" % ", ".join(do_format(item) for item in w)
        else:
            return w.replace("\n", " ")

    return ", ".join(do_format(item) for item in w)


def format_perc(p):
    return "%0.0f" % p


def format_dupe_count(c):
    return str(c) if c else "---"


def cmp_value(dupe, attrname):
    value = getattr(dupe, attrname, "")
    return value.lower() if isinstance(value, str) else value


def fix_surrogate_encoding(s, encoding="utf-8"):
    # ref #210. It's possible to end up with file paths that, while correct unicode strings, are
    # decoded with the 'surrogateescape' option, which make the string unencodable to utf-8. We fix
    # these strings here by trying to encode them and, if it fails, we do an encode/decode dance
    # to remove the problematic characters. This dance is *lossy* but there's not much we can do
    # because if we end up with this type of string, it means that we don't know the encoding of the
    # underlying filesystem that brought them. Don't use this for strings you're going to re-use in
    # fs-related functions because you're going to lose your path (it's going to change). Use this
    # if you need to export the path somewhere else, outside of the unicode realm.
    # See http://lucumr.pocoo.org/2013/7/2/the-updated-guide-to-unicode/
    try:
        s.encode(encoding)
    except UnicodeEncodeError:
        return s.encode(encoding, "replace").decode(encoding)
    else:
        return s


def split_command(command, windows=ISWINDOWS):
    """Returns the program and the arguments that ``command`` is made of.

    No shell is involved, only the quotes around what has spaces. On Windows, ``\\`` separates
    folders and ``'`` is an ordinary character in their names.

    Raises ``ValueError`` if a quote isn't closed.
    """
    lexer = shlex.shlex(command, posix=True, punctuation_chars=False)
    lexer.whitespace_split = True
    lexer.commenters = ""
    if windows:
        lexer.escape = ""
        lexer.quotes = '"'
    return list(lexer)


def fill_command(parts, dupe_path, ref_path):
    """Returns ``parts`` with ``%d`` and ``%r`` replaced by the paths.

    Both are replaced at once, because a path can itself contain ``%d`` or ``%r``.
    """
    paths = {"%d": str(dupe_path), "%r": str(ref_path)}
    return [re.sub("%[dr]", lambda match: paths[match.group()], part) for part in parts]


def run_commands(commands):
    """Runs ``commands`` one after the other in the background, and logs their output.

    The first one is started before returning, so that the caller gets the ``OSError`` of a program
    that can't run. The commands not started yet when dupeGuru quits don't run.
    """

    def start(command):
        # Not a pipe: nobody would read it after dupeGuru quits, and that could end the program.
        output = tempfile.TemporaryFile()
        try:
            return subprocess.Popen(command, stdout=output, stderr=subprocess.STDOUT), output
        except BaseException:
            output.close()
            raise

    def finish(command, process, output):
        with output:
            process.wait()
            output.seek(0)
            logging.info("Custom command %s: %s", command, output.read())

    def run():
        finish(commands[0], *first)
        for command in commands[1:]:
            try:
                finish(command, *start(command))
            except OSError as e:
                logging.error("Failed to execute custom command %s: %s", command, e)

    first = start(commands[0])
    threading.Thread(target=run, name="custom command", daemon=True).start()


def executable_folder():
    return os.path.dirname(os.path.abspath(sys.argv[0]))

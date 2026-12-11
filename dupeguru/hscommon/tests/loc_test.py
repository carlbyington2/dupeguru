# Tests for merging .pot files into .po files (loc.merge_pots_into_pos), which uses GNU msgmerge.
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import os.path as op
import shutil
import subprocess

import polib
import pytest

from dupeguru.hscommon import loc
from dupeguru.hscommon.testutil import eq_

needs_gettext = pytest.mark.skipif(
    shutil.which("msgmerge") is None or shutil.which("msgattrib") is None,
    reason="GNU gettext (msgmerge, msgattrib) is not installed",
)

POT = """\
#, fuzzy
msgid ""
msgstr ""
"Project-Id-Version: test\\n"
"Content-Type: text/plain; charset=UTF-8\\n"
"Content-Transfer-Encoding: 8bit\\n"
"Plural-Forms: nplurals=INTEGER; plural=EXPRESSION;\\n"

#: a.py:1
msgid "Folders"
msgstr ""

#: a.py:2
msgid "{count} file"
msgid_plural "{count} files"
msgstr[0] ""
msgstr[1] ""

#: a.py:3
msgid "{count} new folder"
msgid_plural "{count} new folders"
msgstr[0] ""
msgstr[1] ""
"""

PLURAL_FORMS = {
    "ja": "nplurals=1; plural=0;",
    "de": "nplurals=2; plural=(n != 1);",
    "ru": (
        "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);"
    ),
    "ar": (
        "nplurals=6; plural=(n==0 ? 0 : n==1 ? 1 : n==2 ? 2 : n%100>=3 && n%100<=10 ? 3 : n%100>=11 ? 4 : 5);"
    ),
}


def po_text(lang, body):
    return (
        'msgid ""\nmsgstr ""\n'
        '"Project-Id-Version: test\\n"\n'
        '"Language: %s\\n"\n'
        '"Content-Type: text/plain; charset=UTF-8\\n"\n'
        '"Content-Transfer-Encoding: 8bit\\n"\n'
        '"Plural-Forms: %s\\n"\n\n' % (lang, PLURAL_FORMS[lang])
    ) + body


def make_locale(tmpdir, po_bodies):
    folder = tmpdir.mkdir("locale")
    folder.join("core.pot").write_text(POT, encoding="utf-8")
    for lang, body in po_bodies.items():
        folder.mkdir(lang).mkdir(loc.LC_MESSAGES).join("core.po").write_text(po_text(lang, body), encoding="utf-8")
    return str(folder)


def load(folder, lang):
    return polib.pofile(op.join(folder, lang, loc.LC_MESSAGES, "core.po"))


@needs_gettext
def test_new_plural_entries_get_the_language_number_of_forms(tmpdir):
    folder = make_locale(tmpdir, {lang: "" for lang in PLURAL_FORMS})
    loc.merge_pots_into_pos(folder)
    for lang, plural_forms in PLURAL_FORMS.items():
        po = load(folder, lang)
        nplurals = int(plural_forms.split(";")[0].split("=")[1])
        eq_(po.metadata["Plural-Forms"], plural_forms)  # header kept
        for msgid in ["{count} file", "{count} new folder"]:
            eq_(sorted(po.find(msgid).msgstr_plural), list(range(nplurals)), (lang, msgid))
        eq_(po.find("Folders").msgstr, "")


@needs_gettext
def test_translations_kept_and_obsolete_entries_removed(tmpdir):
    ru_body = """\
msgid "Folders"
msgstr "Папки"

msgid "{count} file"
msgid_plural "{count} files"
msgstr[0] "{count} файл"
msgstr[1] "{count} файла"
msgstr[2] "{count} файлов"

msgid "Removed from the source"
msgstr "Удалено"

#~ msgid "Already obsolete"
#~ msgstr "Устарело"
"""
    folder = make_locale(tmpdir, {"ru": ru_body})
    loc.merge_pots_into_pos(folder)
    po = load(folder, "ru")
    eq_(po.find("Folders").msgstr, "Папки")
    eq_(
        po.find("{count} file").msgstr_plural,
        {0: "{count} файл", 1: "{count} файла", 2: "{count} файлов"},
    )
    eq_(sorted(po.find("{count} new folder").msgstr_plural), [0, 1, 2])
    eq_(po.obsolete_entries(), [])
    eq_([e.msgid for e in po], ["Folders", "{count} file", "{count} new folder"])
    # The merged file is valid for GNU msgfmt, which checks plural counts of translated entries.
    pofile = op.join(folder, "ru", loc.LC_MESSAGES, "core.po")
    subprocess.run(["msgfmt", "--check", "--output-file=/dev/null", pofile], check=True)


@needs_gettext
def test_normalizing_after_merge_keeps_plural_forms(tmpdir):
    # build.py runs --mergepot then --normpo (a polib load/save): the slots must survive it.
    folder = make_locale(tmpdir, {"ja": "", "ar": ""})
    loc.merge_pots_into_pos(folder)
    loc.normalize_all_pos(folder)
    eq_(sorted(load(folder, "ja").find("{count} file").msgstr_plural), [0])
    eq_(sorted(load(folder, "ar").find("{count} file").msgstr_plural), list(range(6)))


def test_missing_msgmerge_is_reported(tmpdir, monkeypatch):
    folder = make_locale(tmpdir, {"de": ""})
    monkeypatch.setattr(loc.shutil, "which", lambda name: None)
    with pytest.raises(RuntimeError, match="msgmerge was not found"):
        loc.merge_pots_into_pos(folder)

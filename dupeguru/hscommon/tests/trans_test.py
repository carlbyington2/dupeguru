# Tests for plural-aware translation (trans.trn) and plural extraction (pygettext).
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

import os

import polib
import pytest

from dupeguru.hscommon import pygettext, trans
from dupeguru.hscommon.testutil import eq_

RU_PLURAL_FORMS = (
    "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : "
    "n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);"
)


@pytest.fixture
def restore_trans():
    saved = (trans._trfunc, trans._trget, trans._trnfunc, trans.installed_lang, trans.installed_folder)
    yield
    trans._trfunc, trans._trget, trans._trnfunc, trans.installed_lang, trans.installed_folder = saved


def write_mo(folder, lang, domain, plural_forms, entries):
    po = polib.POFile()
    po.metadata = {
        "Content-Type": "text/plain; charset=utf-8",
        "Plural-Forms": plural_forms,
    }
    for entry in entries:
        po.append(entry)
    mo_folder = os.path.join(str(folder), lang, "LC_MESSAGES")
    os.makedirs(mo_folder, exist_ok=True)
    po.save_as_mofile(os.path.join(mo_folder, domain + ".mo"))


def test_trn_without_backend_uses_english_rule(restore_trans):
    trans._trfunc = trans._trget = trans._trnfunc = None
    eq_(trans.trn("{n} file", "{n} files", 1), "{n} file")
    eq_(trans.trn("{n} file", "{n} files", 0), "{n} files")
    eq_(trans.trn("{n} file", "{n} files", 2), "{n} files")


def test_trn_with_singular_only_backend(restore_trans):
    # A backend installed through set_tr() without a plural function still gets the English
    # form translated.
    trans.set_tr(lambda s, context=None: s.upper())
    eq_(trans.trn("{n} file", "{n} files", 1), "{N} FILE")
    eq_(trans.trn("{n} file", "{n} files", 5), "{N} FILES")


def test_gettext_trn_uses_language_plural_rules(tmpdir, restore_trans):
    write_mo(
        tmpdir,
        "ru",
        "core",
        RU_PLURAL_FORMS,
        [
            polib.POEntry(
                msgid="{count} file",
                msgid_plural="{count} files",
                msgstr_plural={0: "{count} файл", 1: "{count} файла", 2: "{count} файлов"},
            ),
            polib.POEntry(msgid="Folders", msgstr="Папки"),
        ],
    )
    write_mo(
        tmpdir,
        "ru",
        "ui",
        RU_PLURAL_FORMS,
        [
            polib.POEntry(
                msgid="{count} item",
                msgid_plural="{count} items",
                msgstr_plural={0: "{count} элемент", 1: "{count} элемента", 2: "{count} элементов"},
            )
        ],
    )
    trans.install_gettext_trans(str(tmpdir), "ru")
    for n, expected in [(1, "файл"), (3, "файла"), (5, "файлов"), (11, "файлов"), (21, "файл"), (22, "файла")]:
        eq_(trans.trn("{count} file", "{count} files", n).format(count=n), "%d %s" % (n, expected))
    eq_(trans.tr("Folders"), "Папки")
    eq_(trans.trn("{count} item", "{count} items", 4, "ui"), "{count} элемента")
    eq_(trans.trnget("ui")("{count} item", "{count} items", 25), "{count} элементов")
    # Untranslated messages fall back to the English rule.
    eq_(trans.trn("{count} dir", "{count} dirs", 1), "{count} dir")
    eq_(trans.trn("{count} dir", "{count} dirs", 2), "{count} dirs")


def test_gettext_trn_without_catalog(tmpdir, restore_trans):
    trans.install_gettext_trans(str(tmpdir), "fr")
    eq_(trans.trn("{count} file", "{count} files", 1), "{count} file")
    eq_(trans.trn("{count} file", "{count} files", 2), "{count} files")


def extract(tmpdir, source, keywords):
    srcpath = tmpdir.join("source.py")
    srcpath.write(source)
    outpath = str(tmpdir.join("out.pot"))
    pygettext.main([str(srcpath)], outpath=outpath, keywords=list(keywords))
    return polib.pofile(outpath)


def test_pygettext_extracts_plural_calls(tmpdir):
    source = """
a = tr("Hello")
b = trn("{n} file", "{n} files", len(x))
c = trn(
    "{n} folder "
    "to scan",
    "{n} folders "
    "to scan",
    count,
).format(n=count)
d = trn("{n} item", "{n} items", f(g(1), 2), "ui")
e = coltrn("{n} column", "{n} columns", 3)
"""
    pot = extract(tmpdir, source, ["tr"])
    eq_(pot.find("Hello").msgid_plural, "")
    eq_(pot.find("{n} file").msgid_plural, "{n} files")
    eq_(pot.find("{n} folder to scan").msgid_plural, "{n} folders to scan")
    eq_(pot.find("{n} item").msgid_plural, "{n} items")
    # Plural calls of other domains are not extracted.
    assert pot.find("{n} column") is None
    eq_(len(pot), 4)


def test_pygettext_translator_comments(tmpdir):
    source = """
# TRANSLATORS: Inserted in another message.
# Second line.
a = trn("{n} group", "{n} groups", n)
# Unrelated comment
b = tr("Plain")
# TRANSLATORS: Too far away.

c = tr("Other")
"""
    pot = extract(tmpdir, source, ["tr"])
    eq_(pot.find("{n} group").comment, "TRANSLATORS: Inserted in another message.\nSecond line.")
    eq_(pot.find("Plain").comment, "")
    eq_(pot.find("Other").comment, "")


def test_tr_in_lang_uses_the_requested_language(tmpdir, restore_trans):
    write_mo(tmpdir, "de", "ui", "nplurals=2; plural=(n != 1);", [polib.POEntry(msgid="Restart", msgstr="Neustart")])
    write_mo(tmpdir, "fr", "ui", "nplurals=2; plural=(n > 1);", [polib.POEntry(msgid="Restart", msgstr="Redémarrer")])
    trans.install_gettext_trans(str(tmpdir), "de")
    eq_(trans.tr("Restart", "ui"), "Neustart")
    eq_(trans.tr_in_lang("Restart", "fr", "ui"), "Redémarrer")
    eq_(trans.tr_in_lang("Restart", "de", "ui"), "Neustart")
    # No catalog for the language, or an untranslated message: the source string.
    eq_(trans.tr_in_lang("Restart", "it", "ui"), "Restart")
    eq_(trans.tr_in_lang("Other", "fr", "ui"), "Other")


def test_tr_in_lang_without_gettext(restore_trans):
    trans.installed_folder = None
    eq_(trans.tr_in_lang("Restart", "fr", "ui"), "Restart")

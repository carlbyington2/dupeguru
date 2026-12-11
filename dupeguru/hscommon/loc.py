import os
import os.path as op
import shutil
import subprocess
import tempfile
from typing import Any, List

import polib

from dupeguru.hscommon import pygettext

LC_MESSAGES = "LC_MESSAGES"


def get_langs(folder: str) -> List[str]:
    return [name for name in os.listdir(folder) if op.isdir(op.join(folder, name))]


def files_with_ext(folder: str, ext: str) -> List[str]:
    return [op.join(folder, fn) for fn in os.listdir(folder) if fn.endswith(ext)]


def dupeguru_header_info(domain: str) -> dict:
    # Values for the standard .pot header (see pygettext.pot_header).
    from dupeguru.core import __version__

    return {
        "package": "dupeGuru %s" % __version__,
        "package_name": "dupeGuru",
        "copyright_holder": "Hardcoded Software and the dupeGuru contributors",
        "bugs_address": "https://github.com/carlbyington2/dupeguru/issues/",
        "domain": domain,
    }


def generate_pot(
    folders: List[str],
    outpath: str,
    keywords: Any,
    merge: bool = False,
    plural_keywords: Any = None,
    header_info: Any = None,
) -> None:
    # ``plural_keywords`` name functions taking (singular, plural, n) arguments, which produce
    # msgid/msgid_plural entries. When None, every keyword gets an "n"-suffixed plural counterpart
    # ("tr" -> "trn").
    if merge and not op.exists(outpath):
        merge = False
    if merge:
        _, genpath = tempfile.mkstemp()
    else:
        genpath = outpath
    pyfiles = []
    for folder in folders:
        for root, dirs, filenames in os.walk(folder):
            keep = [fn for fn in filenames if fn.endswith(".py")]
            pyfiles += [op.join(root, fn) for fn in keep]
    if header_info is None:
        header_info = dupeguru_header_info(op.splitext(op.basename(outpath))[0])
    pygettext.main(
        pyfiles, outpath=genpath, keywords=keywords, plural_keywords=plural_keywords, header_info=header_info
    )
    if merge:
        merge_po_and_preserve(genpath, outpath)
        try:
            os.remove(genpath)
        except Exception:
            print("Exception while removing temporary folder %s\n", genpath)


def compile_all_po(base_folder: str) -> None:
    langs = get_langs(base_folder)
    for lang in langs:
        pofolder = op.join(base_folder, lang, LC_MESSAGES)
        pofiles = files_with_ext(pofolder, ".po")
        for pofile in pofiles:
            p = polib.pofile(pofile)
            p.save_as_mofile(pofile[:-3] + ".mo")


def merge_locale_dir(target: str, mergeinto: str) -> None:
    langs = get_langs(target)
    for lang in langs:
        if not op.exists(op.join(mergeinto, lang)):
            continue
        mofolder = op.join(target, lang, LC_MESSAGES)
        mofiles = files_with_ext(mofolder, ".mo")
        for mofile in mofiles:
            shutil.copy(mofile, op.join(mergeinto, lang, LC_MESSAGES))


def _run_gettext_tool(name: str, *args: str) -> None:
    # Runs one of the GNU gettext command line tools (msgmerge, msgattrib, ...).
    exe = shutil.which(name)
    if exe is None:
        raise RuntimeError(
            "%s was not found. Install GNU gettext (e.g. the 'gettext' package) to merge .pot files into .po files."
            % name
        )
    subprocess.run([exe, *args], check=True)


def merge_pot_into_po(potfile: str, pofile: str) -> None:
    """Updates ``pofile`` with the messages of ``potfile`` using GNU msgmerge.

    msgmerge (unlike polib's ``POFile.merge()``) gives every new plural entry the number of
    ``msgstr[n]`` slots required by the ``Plural-Forms`` header of ``pofile``. Existing translations
    are kept, messages whose msgid changed are matched to their old translation and flagged fuzzy
    (with the old msgid in "#|" comments), and obsolete entries are removed.
    """
    with tempfile.TemporaryDirectory() as tmpdir:
        merged = op.join(tmpdir, "merged.po")
        _run_gettext_tool("msgmerge", "--quiet", "--previous", "--no-fuzzy-matching" "--output-file=" + merged, pofile, potfile)
        _run_gettext_tool("msgattrib", "--no-obsolete", "--output-file=" + pofile, merged)


def merge_pots_into_pos(folder: str) -> None:
    # We're going to take all pot files in `folder` and for each lang, merge it with the po file
    # with the same name.
    potfiles = files_with_ext(folder, ".pot")
    for potfile in potfiles:
        refname = op.splitext(op.basename(potfile))[0]
        for lang in get_langs(folder):
            merge_pot_into_po(potfile, op.join(folder, lang, LC_MESSAGES, refname + ".po"))


def merge_po_and_preserve(source: str, dest: str) -> None:
    # Merges source entries into dest, but keep old entries intact
    sourcepo = polib.pofile(source)
    destpo = polib.pofile(dest)
    for entry in sourcepo:
        if destpo.find(entry.msgid) is not None:
            # The entry is already there
            continue
        destpo.append(entry)
    destpo.save()


def normalize_all_pos(base_folder: str) -> None:
    """Normalize the format of .po files in base_folder.

    When getting POs from external sources, such as Transifex, we end up with spurious diffs because
    of a difference in the way line wrapping is handled. It wouldn't be a big deal if it happened
    once, but these spurious diffs keep overwriting each other, and it's annoying.

    Our PO files will keep polib's format. Call this function to ensure that freshly pulled POs
    are of the right format before committing them.
    """
    langs = get_langs(base_folder)
    for lang in langs:
        pofolder = op.join(base_folder, lang, LC_MESSAGES)
        pofiles = files_with_ext(pofolder, ".po")
        for pofile in pofiles:
            p = polib.pofile(pofile)
            p.save()

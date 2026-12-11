# Created By: Virgil Dupras
# Created On: 2010-06-23
# Copyright 2015 Hardcoded Software (http://www.hardcoded.net)
#
# This software is licensed under the "GPLv3" License as described in the "LICENSE" file,
# which should be included with this package. The terms are also available at
# http://www.gnu.org/licenses/gpl-3.0.html

# Doing i18n with GNU gettext for the core text gets complicated, so what I do is that I make the
# GUI layer responsible for supplying a tr() function.

import locale
import logging
import os
import os.path as op
from typing import Callable, Union

from dupeguru.hscommon.plat import ISLINUX

_trfunc = None
_trget = None
_trnfunc = None
installed_lang = None
# Folder holding the gettext catalogs (<folder>/<lang>/LC_MESSAGES/<domain>.mo), set by
# install_gettext_trans(). Used by tr_in_lang().
installed_folder = None


def tr(s: str, context: Union[str, None] = None) -> str:
    if _trfunc is None:
        return s
    else:
        if context:
            return _trfunc(s, context)
        else:
            return _trfunc(s)


def trget(domain: str) -> Callable[[str], str]:
    # Returns a tr() function for the specified domain.
    if _trget is None:
        return lambda s: tr(s, domain)
    else:
        return _trget(domain)


def _english_plural(singular: str, plural: str, n: int) -> str:
    # Germanic plural rule, which is what our untranslated (English) msgids use.
    return singular if n == 1 else plural


def trn(singular: str, plural: str, n: int, context: Union[str, None] = None) -> str:
    """Plural-aware counterpart of :func:`tr`.

    Returns the translation of ``singular``/``plural`` that is appropriate for the count ``n``,
    following the plural rules of the installed language (``ngettext`` semantics). Placeholders
    are *not* substituted: call ``.format()`` on the result, exactly like with :func:`tr`. Both
    ``singular`` and ``plural`` should contain the same placeholders because some languages use
    the "singular" form for counts other than 1 (21, 31, ... in Russian, for example).

    The extractor (``hscommon.pygettext``) recognizes ``trn(...)`` calls and writes them to the
    .pot file as ``msgid``/``msgid_plural`` entries.
    """
    if _trnfunc is None:
        if _trfunc is None:
            return _english_plural(singular, plural, n)
        # A tr() backend without plural support was installed. Best effort: translate the form
        # that English would use.
        return tr(_english_plural(singular, plural, n), context)
    return _trnfunc(singular, plural, n, context)


def trnget(domain: str) -> Callable[[str, str, int], str]:
    # Returns a trn() function for the specified domain.
    return lambda singular, plural, n: trn(singular, plural, n, domain)


def set_tr(
    new_tr: Callable[[str, Union[str, None]], str],
    new_trget: Union[Callable[[str], Callable[[str], str]], None] = None,
    new_trn: Union[Callable[[str, str, int, Union[str, None]], str], None] = None,
) -> None:
    global _trfunc, _trget, _trnfunc
    _trfunc = new_tr
    if new_trget is not None:
        _trget = new_trget
    _trnfunc = new_trn


def get_locale_name(lang: str) -> Union[str, None]:
    # must match the table in dupeguru/qt/preferences.py
    LANG2LOCALENAME = {
        "ar": "ar_EG",
        "cs": "cs_CZ",
        "de": "de_DE",
        "el": "el_GR",
        "en": "en",
        "es": "es_ES",
        "fr": "fr_FR",
        "hy": "hy_AM",
        "it": "it_IT",
        "ja": "ja_JP",
        "ko": "ko_KR",
        "ms": "ms_MY",
        "nl": "nl_NL",
        "pl_PL": "pl_PL",
        "pt_BR": "pt_BR",
        "ru": "ru_RU",
        "tr": "tr_TR",
        "uk": "uk_UA",
        "vi": "vi_VN",
        "zh_CN": "zh_CN",
        "zh_TW": "zh_TW",
    }
    if lang not in LANG2LOCALENAME:
        return None
    result = LANG2LOCALENAME[lang]
    if ISLINUX:
        result += ".UTF-8"
    return result


# --- Qt
def install_qt_trans(lang: str = None) -> None:
    from PyQt6.QtCore import QCoreApplication, QTranslator, QLocale

    if not lang:
        lang = str(QLocale.system().name())[:2]
    localename = get_locale_name(lang)
    if localename is not None:
        try:
            locale.setlocale(locale.LC_ALL, localename)
        except locale.Error:
            logging.warning("Couldn't set locale %s", localename)
    else:
        lang = "en"
    qtr1 = QTranslator(QCoreApplication.instance())
    qtr1.load(":/qt_%s" % lang)
    QCoreApplication.installTranslator(qtr1)
    qtr2 = QTranslator(QCoreApplication.instance())
    qtr2.load(":/%s" % lang)
    QCoreApplication.installTranslator(qtr2)

    def qt_tr(s: str, context: Union[str, None] = "core") -> str:
        if context is None:
            context = "core"
        return str(QCoreApplication.translate(context, s, None))

    def qt_trn(singular: str, plural: str, n: int, context: Union[str, None] = "core") -> str:
        # Qt's numerus support (translate(..., n) with "%n" in a single source text) is not
        # compatible with gettext's msgid/msgid_plural pairs, so we look up the English form.
        return qt_tr(_english_plural(singular, plural, n), context)

    set_tr(qt_tr, new_trn=qt_trn)


# --- gettext
def install_gettext_trans(base_folder: os.PathLike, lang: str) -> None:
    import gettext

    translations = {}

    def get_translation(domain: str) -> gettext.NullTranslations:
        # NullTranslations (returned when there's no catalog) falls back to the source strings and
        # applies the English plural rule in ngettext().
        if domain not in translations:
            if not lang:
                translations[domain] = gettext.NullTranslations()
            else:
                try:
                    translations[domain] = gettext.translation(domain, localedir=base_folder, languages=[lang])
                except OSError:
                    translations[domain] = gettext.NullTranslations()
        return translations[domain]

    def gettext_trget(domain: str) -> Callable[[str], str]:
        return get_translation(domain).gettext

    def gettext_tr(s: str, context: Union[str, None] = None) -> str:
        return get_translation(context or "core").gettext(s)

    def gettext_trn(singular: str, plural: str, n: int, context: Union[str, None] = None) -> str:
        return get_translation(context or "core").ngettext(singular, plural, n)

    set_tr(gettext_tr, gettext_trget, gettext_trn)
    global installed_lang, installed_folder
    installed_lang = lang
    installed_folder = base_folder


def tr_in_lang(s: str, lang: str, domain: str = "core") -> str:
    """Translates ``s`` into ``lang`` (rather than into the installed language).

    Useful for messages that have to be shown in a language the UI isn't running in yet, like a
    newly chosen language that only takes effect after a restart. Falls back to ``s`` when there's
    no catalog for ``lang`` or no gettext translation was installed.
    """
    import gettext

    if not lang or installed_folder is None:
        return s
    return gettext.translation(domain, localedir=installed_folder, languages=[lang], fallback=True).gettext(s)


def install_gettext_trans_under_qt(base_folder: os.PathLike, lang: str = None) -> None:
    # So, we install the gettext locale, great, but we also should try to install qt_*.qm if
    # available so that strings that are inside Qt itself over which I have no control are in the
    # right language.
    from PyQt6.QtCore import QCoreApplication, QTranslator, QLocale, QLibraryInfo

    if not lang:
        lang = str(QLocale.system().name())[:2]
    localename = get_locale_name(lang)
    if localename is None:
        lang = "en"
        localename = get_locale_name(lang)
    try:
        locale.setlocale(locale.LC_ALL, localename)
    except locale.Error:
        logging.warning("Couldn't set locale %s", localename)
    qmname = "qt_%s" % lang
    if ISLINUX:
        # Under linux, a full Qt installation is already available in the system, we didn't bundle
        # up the qm files in our package, so we have to load translations from the system.
        qmpath = op.join(QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath), qmname)
    else:
        qmpath = op.join(base_folder, qmname)
    qtr = QTranslator(QCoreApplication.instance())
    qtr.load(qmpath)
    QCoreApplication.installTranslator(qtr)
    install_gettext_trans(base_folder, lang)

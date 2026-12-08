"""مولّد تلقائياً — مكتبة numerizer لـ APL.

مكتبة numerizer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية numerizer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NUMERIZER_FUNCS = {
    "نوميريزير_نوميريزير_انديتيون": "numerizer.numerizer.andition",
    "نوميريزير_نوميريزير_بريبروسيس": "numerizer.numerizer.preprocess",
    "نوميريزير_نوميريزير_بوستبروسيس": "numerizer.numerizer.postprocess",
    "نوميريزير_نوميريزير_ريجيستير_يكستينسيون": "numerizer.numerizer.register_extension",
    "نوميريزير_نوميريزير_ريجيكسيفي": "numerizer.numerizer.regexify",
    "نوميريزير_نوميريزير_سباسي_نوميريز": "numerizer.numerizer.spacy_numerize",
    "نوميريزير_نوميريزير_كلينوب_فراكتيونس": "numerizer.numerizer.cleanup_fractions",
    "نوميريزير_نوميريزير_نوميريز": "numerizer.numerizer.numerize",
    "نوميريزير_نوميريزير_نوميريز_بيج_بريفيكسيس": "numerizer.numerizer.numerize_big_prefixes",
    "نوميريزير_نوميريزير_نوميريز_فراكتيونس": "numerizer.numerizer.numerize_fractions",
    "نوميريزير_نوميريزير_نوميريز_نوميرالس": "numerizer.numerizer.numerize_numerals",
    "نوميريزير_نوميريزير_نوميريز_هالفيس": "numerizer.numerizer.numerize_halves",
    "نوميريزير_نوميريزير_نوميريز_وردينالس": "numerizer.numerizer.numerize_ordinals",
}

NUMERIZER_CONSTS = {
    "نوميريزير_كونستس_ALL_وردينالس_REGEX": "numerizer.consts.ALL_ORDINALS_REGEX",
    "نوميريزير_كونستس_بروناونس": "numerizer.consts.PRONOUNS",
    "نوميريزير_نوميريزير_SPACY_ينستاليد": "numerizer.numerizer.SPACY_INSTALLED",
}

IMPORT_MODULES = ['numerizer', 'numerizer.consts', 'numerizer.numerizer']
IMPORT_CHECK = r"(?<![\w.])(?:numerizer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NUMERIZER_HELP = [
    "# numerizer - مكتبة numerizer للغة APL",
]

_NUMERIZER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _numerizer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NUMERIZER_CONSTS:
        return NUMERIZER_CONSTS[word]
    if word in NUMERIZER_FUNCS:
        return NUMERIZER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NUMERIZER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NUMERIZER_TOKEN.sub(_numerizer_replace, text)

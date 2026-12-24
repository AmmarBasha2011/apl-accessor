"""مولّد تلقائياً — مكتبة accessor لـ APL.

مكتبة accessor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية accessor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ACCESSOR_FUNCS = {
    "اكسيسور_اكسيسورس_اكسيسور": "accessor.accessors.Accessor",
    "اكسيسور_اكسيسورس_اكسيسور_تشيك_كالابل": "accessor.accessors.Accessor.check_callable",
    "اكسيسور_اكسيسورس_اكسيسور_ريسولف": "accessor.accessors.Accessor.resolve",
    "اكسيسور_اكسيسورس_فيل_لاود_اكسيسور": "accessor.accessors.FailLoudAccessor",
    "اكسيسور_اكسيسورس_نون_كالينج_اكسيسور": "accessor.accessors.NonCallingAccessor",
    "اكسيسور_وتيلس_ينديكسجيتير": "accessor.utils.indexgetter",
    "اكسيسور_يكسيبتيونس_ريسولفير_استثناء": "accessor.exceptions.ResolverException",
}

ACCESSOR_CONSTS = {
}

IMPORT_MODULES = ['accessor', 'accessor.accessors', 'accessor.exceptions', 'accessor.utils']
IMPORT_CHECK = r"(?<![\w.])(?:accessor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ACCESSOR_HELP = [
    "# accessor - مكتبة accessor للغة APL",
]

_ACCESSOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _accessor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ACCESSOR_CONSTS:
        return ACCESSOR_CONSTS[word]
    if word in ACCESSOR_FUNCS:
        return ACCESSOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ACCESSOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ACCESSOR_TOKEN.sub(_accessor_replace, text)

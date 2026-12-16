"""مولّد تلقائياً — مكتبة immunum لـ APL.

مكتبة immunum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية immunum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IMMUNUM_FUNCS = {
    "يمونوم_انوتاتور": "immunum.Annotator",
    "يمونوم_انوتاتور_رقم": "immunum.Annotator.number",
    "يمونوم_انوتاتور_رقم_دومينس": "immunum.Annotator.number_domains",
    "يمونوم_انوتاتور_سيجمينت": "immunum.Annotator.segment",
    "يمونوم_انوتاتور_سيجمينت_دومينس": "immunum.Annotator.segment_domains",
    "يمونوم_خطأ": "immunum.Error",
    "يمونوم_ريجيونس_فور": "immunum.regions_for",
    "يمونوم_ستشيم_سوبورتس_سلسلة": "immunum.scheme_supports_chain",
    "يمونوم_سيجمينتاتيون_نتيجة": "immunum.SegmentationResult",
    "يمونوم_سيجمينتاتيون_نتيجة_اس_قاموس": "immunum.SegmentationResult.as_dict",
    "يمونوم_نومبيرينج_نتيجة": "immunum.NumberingResult",
}

IMMUNUM_CONSTS = {
    "يمونوم_تيبينج_TYPE_تشيكينج": "immunum.typing.TYPE_CHECKING",
}

IMPORT_MODULES = ['immunum', 'immunum.typing']
IMPORT_CHECK = r"(?<![\w.])(?:immunum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IMMUNUM_HELP = [
    "# immunum - مكتبة immunum للغة APL",
]

_IMMUNUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _immunum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IMMUNUM_CONSTS:
        return IMMUNUM_CONSTS[word]
    if word in IMMUNUM_FUNCS:
        return IMMUNUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IMMUNUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IMMUNUM_TOKEN.sub(_immunum_replace, text)

"""مولّد تلقائياً — مكتبة pyamit لـ APL.

مكتبة pyamit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyamit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYAMIT_FUNCS = {
    "بياميت_مين_رتّب_ليستس_ين_بيانات": "pyamit.main.sort_lists_in_data",
    "بياميت_مين_فورمات_يامل": "pyamit.main.format_yaml",
    "بياميت_مين_فورمات_يامل_فيليس": "pyamit.main.format_yaml_files",
    "بياميت_مين_يندينتيد_دومبير": "pyamit.main.IndentedDumper",
    "بياميت_مين_يندينتيد_دومبير_ينكريس_يندينت": "pyamit.main.IndentedDumper.increase_indent",
}

PYAMIT_CONSTS = {
}

IMPORT_MODULES = ['pyamit', 'pyamit.main']
IMPORT_CHECK = r"(?<![\w.])(?:pyamit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYAMIT_HELP = [
    "# pyamit - مكتبة pyamit للغة APL",
]

_PYAMIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyamit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYAMIT_CONSTS:
        return PYAMIT_CONSTS[word]
    if word in PYAMIT_FUNCS:
        return PYAMIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYAMIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYAMIT_TOKEN.sub(_pyamit_replace, text)

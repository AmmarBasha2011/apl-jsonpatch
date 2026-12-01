"""مولّد تلقائياً — مكتبة jsonpatch لـ APL.

ترقيع JSON.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jsonpatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSONPATCH_FUNCS = {
    "جيسون_باتش_أضف_وبيراتيون": "jsonpatch.AddOperation",
    "جيسون_باتش_ألحق_وبيراتيون": "jsonpatch.AppendOperation",
    "جيسون_باتش_ابلي_باتش": "jsonpatch.apply_patch",
    "جيسون_باتش_احذف_وبيراتيون": "jsonpatch.RemoveOperation",
    "جيسون_باتش_انسخ_وبيراتيون": "jsonpatch.CopyOperation",
    "جيسون_باتش_باتش_وبيراتيون": "jsonpatch.PatchOperation",
    "جيسون_باتش_باتش_وبيراتيون_ابلي": "jsonpatch.PatchOperation.apply",
    "جيسون_باتش_باتش_وبيراتيون_جلب_جزء": "jsonpatch.PatchOperation.get_part",
    "جيسون_باتش_باتش_وبيراتيون_ضبط_جزء": "jsonpatch.PatchOperation.set_part",
    "جيسون_باتش_تيست_وبيراتيون": "jsonpatch.TestOperation",
    "جيسون_باتش_جسون_باتش": "jsonpatch.JsonPatch",
    "جيسون_باتش_جسون_باتش_إلى_نص": "jsonpatch.JsonPatch.to_string",
    "جيسون_باتش_جسون_باتش_ابلي": "jsonpatch.JsonPatch.apply",
    "جيسون_باتش_جسون_باتش_استثناء": "jsonpatch.JsonPatchException",
    "جيسون_باتش_جسون_باتش_تيست_فيليد": "jsonpatch.JsonPatchTestFailed",
    "جيسون_باتش_جسون_باتش_جسون_دومبير": "jsonpatch.JsonPatch.json_dumper",
    "جيسون_باتش_جسون_باتش_جسون_لودير": "jsonpatch.JsonPatch.json_loader",
    "جيسون_باتش_جسون_باتش_فروم_ديف": "jsonpatch.JsonPatch.from_diff",
    "جيسون_باتش_جسون_باتش_فروم_نص": "jsonpatch.JsonPatch.from_string",
    "جيسون_باتش_جسون_باتش_كونفليكت": "jsonpatch.JsonPatchConflict",
    "جيسون_باتش_جسون_باتش_مسار_نوت_فاوند": "jsonpatch.JsonPatchPathNotFound",
    "جيسون_باتش_جسون_باتش_ويث_ألحق": "jsonpatch.JsonPatchWithAppend",
    "جيسون_باتش_جسون_باتش_ويث_ألحق_فروم_ديف": "jsonpatch.JsonPatchWithAppend.from_diff",
    "جيسون_باتش_ديف_بويلدير": "jsonpatch.DiffBuilder",
    "جيسون_باتش_ديف_بويلدير_أدرج": "jsonpatch.DiffBuilder.insert",
    "جيسون_باتش_ديف_بويلدير_احذف": "jsonpatch.DiffBuilder.remove",
    "جيسون_باتش_ديف_بويلدير_خذ_فهرس": "jsonpatch.DiffBuilder.take_index",
    "جيسون_باتش_ديف_بويلدير_ستور_فهرس": "jsonpatch.DiffBuilder.store_index",
    "جيسون_باتش_ديف_بويلدير_يكسيكوت": "jsonpatch.DiffBuilder.execute",
    "جيسون_باتش_ريبلاك_وبيراتيون": "jsonpatch.ReplaceOperation",
    "جيسون_باتش_ماك_باتش": "jsonpatch.make_patch",
    "جيسون_باتش_مسار_اربط": "jsonpatch.path_join",
    "جيسون_باتش_مسار_قسّم": "jsonpatch.path_split",
    "جيسون_باتش_موف_وبيراتيون": "jsonpatch.MoveOperation",
    "جيسون_باتش_موف_وبيراتيون_جلب_فروم_جزء": "jsonpatch.MoveOperation.get_from_part",
    "جيسون_باتش_موف_وبيراتيون_ضبط_فروم_جزء": "jsonpatch.MoveOperation.set_from_part",
    "جيسون_باتش_مولتيديكت": "jsonpatch.multidict",
    "جيسون_باتش_ينفاليد_جسون_باتش": "jsonpatch.InvalidJsonPatch",
}

JSONPATCH_CONSTS = {
}

IMPORT_MODULES = ['jsonpatch']
IMPORT_CHECK = r"(?<![\w.])(?:jsonpatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSONPATCH_HELP = [
    "# jsonpatch - ترقيع JSON",
]

_JSONPATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jsonpatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSONPATCH_CONSTS:
        return JSONPATCH_CONSTS[word]
    if word in JSONPATCH_FUNCS:
        return JSONPATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSONPATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSONPATCH_TOKEN.sub(_jsonpatch_replace, text)

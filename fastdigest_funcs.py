"""مولّد تلقائياً — مكتبة fastdigest لـ APL.

مكتبة fastdigest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastdigest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTDIGEST_FUNCS = {
    "فاستديجيست_T_ديجيست": "fastdigest.TDigest",
    "فاستديجيست_T_ديجيست_أدنى": "fastdigest.TDigest.min",
    "فاستديجيست_T_ديجيست_أقصى": "fastdigest.TDigest.max",
    "فاستديجيست_T_ديجيست_إلى_بايتات": "fastdigest.TDigest.to_bytes",
    "فاستديجيست_T_ديجيست_إلى_قاموس": "fastdigest.TDigest.to_dict",
    "فاستديجيست_T_ديجيست_انسخ": "fastdigest.TDigest.copy",
    "فاستديجيست_T_ديجيست_باتش_حدّث": "fastdigest.TDigest.batch_update",
    "فاستديجيست_T_ديجيست_بروبابيليتي": "fastdigest.TDigest.probability",
    "فاستديجيست_T_ديجيست_بيرسينتيل": "fastdigest.TDigest.percentile",
    "فاستديجيست_T_ديجيست_تريميد_متوسط": "fastdigest.TDigest.trimmed_mean",
    "فاستديجيست_T_ديجيست_حدّث": "fastdigest.TDigest.update",
    "فاستديجيست_T_ديجيست_ستد": "fastdigest.TDigest.std",
    "فاستديجيست_T_ديجيست_سكيو": "fastdigest.TDigest.skew",
    "فاستديجيست_T_ديجيست_فار": "fastdigest.TDigest.var",
    "فاستديجيست_T_ديجيست_فروم_بايتات": "fastdigest.TDigest.from_bytes",
    "فاستديجيست_T_ديجيست_فروم_قاموس": "fastdigest.TDigest.from_dict",
    "فاستديجيست_T_ديجيست_فروم_قيم": "fastdigest.TDigest.from_values",
    "فاستديجيست_T_ديجيست_كدف": "fastdigest.TDigest.cdf",
    "فاستديجيست_T_ديجيست_كدف_فيك": "fastdigest.TDigest.cdf_vec",
    "فاستديجيست_T_ديجيست_كوانتيل": "fastdigest.TDigest.quantile",
    "فاستديجيست_T_ديجيست_كوانتيل_فيك": "fastdigest.TDigest.quantile_vec",
    "فاستديجيست_T_ديجيست_كورتوسيس": "fastdigest.TDigest.kurtosis",
    "فاستديجيست_T_ديجيست_ماد": "fastdigest.TDigest.mad",
    "فاستديجيست_T_ديجيست_ماس": "fastdigest.TDigest.mass",
    "فاستديجيست_T_ديجيست_متوسط": "fastdigest.TDigest.mean",
    "فاستديجيست_T_ديجيست_مجموع": "fastdigest.TDigest.sum",
    "فاستديجيست_T_ديجيست_ميرج": "fastdigest.TDigest.merge",
    "فاستديجيست_T_ديجيست_ميرج_ينبلاك": "fastdigest.TDigest.merge_inplace",
    "فاستديجيست_T_ديجيست_هل_نورمال": "fastdigest.TDigest.is_normal",
    "فاستديجيست_T_ديجيست_هل_يمبتي": "fastdigest.TDigest.is_empty",
    "فاستديجيست_T_ديجيست_وسيط": "fastdigest.TDigest.median",
    "فاستديجيست_T_ديجيست_يقر": "fastdigest.TDigest.iqr",
    "فاستديجيست_T_ديجيست_يكوالس": "fastdigest.TDigest.equals",
    "فاستديجيست_فاستديجيست_ميرج_كل": "fastdigest.fastdigest.merge_all",
}

FASTDIGEST_CONSTS = {
}

IMPORT_MODULES = ['fastdigest', 'fastdigest.fastdigest']
IMPORT_CHECK = r"(?<![\w.])(?:fastdigest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTDIGEST_HELP = [
    "# fastdigest - مكتبة fastdigest للغة APL",
]

_FASTDIGEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastdigest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTDIGEST_CONSTS:
        return FASTDIGEST_CONSTS[word]
    if word in FASTDIGEST_FUNCS:
        return FASTDIGEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTDIGEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTDIGEST_TOKEN.sub(_fastdigest_replace, text)

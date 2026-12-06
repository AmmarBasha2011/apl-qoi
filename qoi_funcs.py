"""مولّد تلقائياً — مكتبة qoi لـ APL.

مكتبة qoi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qoi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QOI_FUNCS = {
    "قوي_QOI_كولور_سباك": "qoi.QOIColorSpace",
    "قوي_بينتشمارك_بروجريس": "qoi.benchmark.progress",
    "قوي_بينتشمارك_بينتش_بيل": "qoi.benchmark.bench_pil",
    "قوي_بينتشمارك_بينتش_قوي": "qoi.benchmark.bench_qoi",
    "قوي_بينتشمارك_بينتش_قوي_رس": "qoi.benchmark.bench_qoi_rs",
    "قوي_بينتشمارك_بينتش_قوي_لوسي": "qoi.benchmark.bench_qoi_lossy",
    "قوي_بينتشمارك_بينتش_ميثودس": "qoi.benchmark.bench_methods",
    "قوي_بينتشمارك_بينتش_وبينكف": "qoi.benchmark.bench_opencv",
    "قوي_بينتشمارك_بينتشمارك": "qoi.benchmark.benchmark",
    "قوي_بينتشمارك_توتابل": "qoi.benchmark.totable",
    "قوي_بينتشمارك_تيست_نتيجة": "qoi.benchmark.TestResult",
    "قوي_بينتشمارك_تيميت": "qoi.benchmark.timeit",
    "قوي_بينتشمارك_يمج_سيميلاريتي": "qoi.benchmark.img_similarity",
}

QOI_CONSTS = {
    "قوي_بينتشمارك_PIL_افيلابل": "qoi.benchmark.PIL_AVAILABLE",
    "قوي_بينتشمارك_QOIRS_افيلابل": "qoi.benchmark.QOIRS_AVAILABLE",
    "قوي_بينتشمارك_وبينكف_افيلابل": "qoi.benchmark.OPENCV_AVAILABLE",
}

IMPORT_MODULES = ['qoi', 'qoi.benchmark']
IMPORT_CHECK = r"(?<![\w.])(?:qoi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QOI_HELP = [
    "# qoi - مكتبة qoi للغة APL",
]

_QOI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qoi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QOI_CONSTS:
        return QOI_CONSTS[word]
    if word in QOI_FUNCS:
        return QOI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QOI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QOI_TOKEN.sub(_qoi_replace, text)

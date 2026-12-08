"""مولّد تلقائياً — مكتبة geotiff_tiler_res لـ APL.

مكتبة geotiff_tiler للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geotiff_tiler، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOTIFF_TILER_RES_FUNCS = {
    "جيوتيف_تيلير_تيلير_إنشاء_وفيرفيو_يماج": "geotiff_tiler.tiler.create_overview_image",
    "جيوتيف_تيلير_تيلير_هل_كومبليتيلي_بلاك": "geotiff_tiler.tiler.is_completely_black",
    "جيوتيف_تيلير_تيلير_يكسبورت_جيوتيف_تيليس": "geotiff_tiler.tiler.export_geotiff_tiles",
    "جيوتيف_تيلير_كلي_بروسيس_ديريكتوري": "geotiff_tiler.cli.process_directory",
    "جيوتيف_تيلير_كلي_مين": "geotiff_tiler.cli.main",
}

GEOTIFF_TILER_RES_CONSTS = {
}

IMPORT_MODULES = ['geotiff_tiler', 'geotiff_tiler.cli', 'geotiff_tiler.tiler']
IMPORT_CHECK = r"(?<![\w.])(?:geotiff_tiler)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOTIFF_TILER_RES_HELP = [
    "# geotiff_tiler_res - مكتبة geotiff_tiler للغة APL",
]

_GEOTIFF_TILER_RES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geotiff_tiler_res_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOTIFF_TILER_RES_CONSTS:
        return GEOTIFF_TILER_RES_CONSTS[word]
    if word in GEOTIFF_TILER_RES_FUNCS:
        return GEOTIFF_TILER_RES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOTIFF_TILER_RES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOTIFF_TILER_RES_TOKEN.sub(_geotiff_tiler_res_replace, text)

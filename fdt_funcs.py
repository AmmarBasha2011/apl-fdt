"""مولّد تلقائياً — مكتبة fdt لـ APL.

مكتبة fdt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fdt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FDT_FUNCS = {
    "فدت_FDT": "fdt.FDT",
    "فدت_FDT_أضف_عنصر": "fdt.FDT.add_item",
    "فدت_FDT_أضف_لابيل": "fdt.FDT.add_label",
    "فدت_FDT_إلى_دتب": "fdt.FDT.to_dtb",
    "فدت_FDT_إلى_دتس": "fdt.FDT.to_dts",
    "فدت_FDT_احذف_بروبيرتي": "fdt.FDT.remove_property",
    "فدت_FDT_احذف_نود": "fdt.FDT.remove_node",
    "فدت_FDT_جلب_بروبيرتي": "fdt.FDT.get_property",
    "فدت_FDT_جلب_نود": "fdt.FDT.get_node",
    "فدت_FDT_حدّث_فاندليس": "fdt.FDT.update_phandles",
    "فدت_FDT_سيرتش": "fdt.FDT.search",
    "فدت_FDT_ضبط_بروبيرتي": "fdt.FDT.set_property",
    "فدت_FDT_معلومات": "fdt.FDT.info",
    "فدت_FDT_ميرج": "fdt.FDT.merge",
    "فدت_FDT_والك": "fdt.FDT.walk",
    "فدت_FDT_يكسيست_بروبيرتي": "fdt.FDT.exist_property",
    "فدت_FDT_يكسيست_نود": "fdt.FDT.exist_node",
    "فدت_بارس_دتب": "fdt.parse_dtb",
    "فدت_بارس_دتس": "fdt.parse_dts",
    "فدت_ديف": "fdt.diff",
    "فدت_عناصر_أساس_عنصر": "fdt.items.BaseItem",
    "فدت_عناصر_أساس_عنصر_إلى_دتب": "fdt.items.BaseItem.to_dtb",
    "فدت_عناصر_أساس_عنصر_إلى_دتس": "fdt.items.BaseItem.to_dts",
    "فدت_عناصر_أساس_عنصر_ضبط_اسم": "fdt.items.BaseItem.set_name",
    "فدت_عناصر_أساس_عنصر_ضبط_بارينت": "fdt.items.BaseItem.set_parent",
    "فدت_عناصر_أساس_عنصر_ضبط_لابيل": "fdt.items.BaseItem.set_label",
    "فدت_عناصر_بروب_بايتات": "fdt.items.PropBytes",
    "فدت_عناصر_بروب_بايتات_ألحق": "fdt.items.PropBytes.append",
    "فدت_عناصر_بروب_بايتات_إلى_دتب": "fdt.items.PropBytes.to_dtb",
    "فدت_عناصر_بروب_بايتات_إلى_دتس": "fdt.items.PropBytes.to_dts",
    "فدت_عناصر_بروب_بايتات_اسحب": "fdt.items.PropBytes.pop",
    "فدت_عناصر_بروب_بايتات_امسح": "fdt.items.PropBytes.clear",
    "فدت_عناصر_بروب_بايتات_انسخ": "fdt.items.PropBytes.copy",
    "فدت_عناصر_بروب_سترينجس": "fdt.items.PropStrings",
    "فدت_عناصر_بروب_سترينجس_ألحق": "fdt.items.PropStrings.append",
    "فدت_عناصر_بروب_سترينجس_إلى_دتب": "fdt.items.PropStrings.to_dtb",
    "فدت_عناصر_بروب_سترينجس_إلى_دتس": "fdt.items.PropStrings.to_dts",
    "فدت_عناصر_بروب_سترينجس_اسحب": "fdt.items.PropStrings.pop",
    "فدت_عناصر_بروب_سترينجس_امسح": "fdt.items.PropStrings.clear",
    "فدت_عناصر_بروب_سترينجس_انسخ": "fdt.items.PropStrings.copy",
    "فدت_عناصر_بروب_كلمات": "fdt.items.PropWords",
    "فدت_عناصر_بروب_كلمات_ألحق": "fdt.items.PropWords.append",
    "فدت_عناصر_بروب_كلمات_إلى_دتب": "fdt.items.PropWords.to_dtb",
    "فدت_عناصر_بروب_كلمات_إلى_دتس": "fdt.items.PropWords.to_dts",
    "فدت_عناصر_بروب_كلمات_اسحب": "fdt.items.PropWords.pop",
    "فدت_عناصر_بروب_كلمات_امسح": "fdt.items.PropWords.clear",
    "فدت_عناصر_بروب_كلمات_انسخ": "fdt.items.PropWords.copy",
    "فدت_عناصر_بروب_ينك_بين": "fdt.items.PropIncBin",
    "فدت_عناصر_بروب_ينك_بين_إلى_دتس": "fdt.items.PropIncBin.to_dts",
    "فدت_عناصر_بروب_ينك_بين_انسخ": "fdt.items.PropIncBin.copy",
    "فدت_عناصر_بروبيرتي": "fdt.items.Property",
    "فدت_عناصر_بروبيرتي_إلى_دتب": "fdt.items.Property.to_dtb",
    "فدت_عناصر_بروبيرتي_إلى_دتس": "fdt.items.Property.to_dts",
    "فدت_عناصر_بروبيرتي_انسخ": "fdt.items.Property.copy",
    "فدت_عناصر_جديد_بروبيرتي": "fdt.items.new_property",
    "فدت_عناصر_نود": "fdt.items.Node",
    "فدت_عناصر_نود_ألحق": "fdt.items.Node.append",
    "فدت_عناصر_نود_إلى_دتب": "fdt.items.Node.to_dtb",
    "فدت_عناصر_نود_إلى_دتس": "fdt.items.Node.to_dts",
    "فدت_عناصر_نود_احذف_بروبيرتي": "fdt.items.Node.remove_property",
    "فدت_عناصر_نود_احذف_سوبنود": "fdt.items.Node.remove_subnode",
    "فدت_عناصر_نود_انسخ": "fdt.items.Node.copy",
    "فدت_عناصر_نود_جلب_بروبيرتي": "fdt.items.Node.get_property",
    "فدت_عناصر_نود_جلب_سوبنود": "fdt.items.Node.get_subnode",
    "فدت_عناصر_نود_ضبط_بروبيرتي": "fdt.items.Node.set_property",
    "فدت_عناصر_نود_ميرج": "fdt.items.Node.merge",
    "فدت_عناصر_نود_يكسيست_بروبيرتي": "fdt.items.Node.exist_property",
    "فدت_عناصر_نود_يكسيست_سوبنود": "fdt.items.Node.exist_subnode",
    "فدت_عنصر_نوع": "fdt.ItemType",
    "فدت_ميسك_جلب_فيرسيون_معلومات": "fdt.misc.get_version_info",
    "فدت_ميسك_ستريب_كومينتس": "fdt.misc.strip_comments",
    "فدت_ميسك_سطر_وفسيت": "fdt.misc.line_offset",
    "فدت_ميسك_قسّم_إلى_أسطر": "fdt.misc.split_to_lines",
    "فدت_ميسك_هل_نص": "fdt.misc.is_string",
    "فدت_ميسك_يكستراكت_نص": "fdt.misc.extract_string",
    "فدت_هيدير_هيدير": "fdt.header.Header",
    "فدت_هيدير_هيدير_بارس": "fdt.header.Header.parse",
    "فدت_هيدير_هيدير_معلومات": "fdt.header.Header.info",
    "فدت_هيدير_هيدير_يكسبورت": "fdt.header.Header.export",
}

FDT_CONSTS = {
    "فدت_DTB_BEGIN_NODE": "fdt.DTB_BEGIN_NODE",
    "فدت_DTB_END": "fdt.DTB_END",
    "فدت_DTB_END_NODE": "fdt.DTB_END_NODE",
    "فدت_DTB_NOP": "fdt.DTB_NOP",
    "فدت_DTB_PROP": "fdt.DTB_PROP",
    "فدت_عناصر_DTB_BEGIN_NODE": "fdt.items.DTB_BEGIN_NODE",
    "فدت_عناصر_DTB_END_NODE": "fdt.items.DTB_END_NODE",
    "فدت_عناصر_DTB_PROP": "fdt.items.DTB_PROP",
    "فدت_عنصر_نوع_ALL": "fdt.ItemType.ALL",
    "فدت_عنصر_نوع_NODE": "fdt.ItemType.NODE",
    "فدت_عنصر_نوع_PROP": "fdt.ItemType.PROP",
    "فدت_عنصر_نوع_PROP_BASE": "fdt.ItemType.PROP_BASE",
    "فدت_عنصر_نوع_PROP_BYTES": "fdt.ItemType.PROP_BYTES",
    "فدت_عنصر_نوع_PROP_WORDS": "fdt.ItemType.PROP_WORDS",
    "فدت_عنصر_نوع_PROP_سترينجس": "fdt.ItemType.PROP_STRINGS",
    "فدت_هيدير_DTB_BEGIN_NODE": "fdt.header.DTB_BEGIN_NODE",
    "فدت_هيدير_DTB_END": "fdt.header.DTB_END",
    "فدت_هيدير_DTB_END_NODE": "fdt.header.DTB_END_NODE",
    "فدت_هيدير_DTB_NOP": "fdt.header.DTB_NOP",
    "فدت_هيدير_DTB_PROP": "fdt.header.DTB_PROP",
    "فدت_هيدير_هيدير_MAGIC_رقم": "fdt.header.Header.MAGIC_NUMBER",
    "فدت_هيدير_هيدير_MAX_SIZE": "fdt.header.Header.MAX_SIZE",
    "فدت_هيدير_هيدير_MAX_فيرسيون": "fdt.header.Header.MAX_VERSION",
    "فدت_هيدير_هيدير_MIN_SIZE": "fdt.header.Header.MIN_SIZE",
}

IMPORT_MODULES = ['fdt', 'fdt.header', 'fdt.items', 'fdt.misc']
IMPORT_CHECK = r"(?<![\w.])(?:fdt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FDT_HELP = [
    "# fdt - مكتبة fdt للغة APL",
]

_FDT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fdt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FDT_CONSTS:
        return FDT_CONSTS[word]
    if word in FDT_FUNCS:
        return FDT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FDT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FDT_TOKEN.sub(_fdt_replace, text)

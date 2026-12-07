# مكتبة fdt للغة APL

مكتبة fdt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fdt`.

## التثبيت

```
عمار مكتبة تحميل fdt
```

أو من داخل مشروعك:

```apl
استورد fdt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fdt`، فلازم تكون متسطبة:

```
pip install fdt
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 79، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فدت_FDT` | `fdt.FDT` | دالة |
| `فدت_FDT_أضف_عنصر` | `fdt.FDT.add_item` | دالة |
| `فدت_FDT_أضف_لابيل` | `fdt.FDT.add_label` | دالة |
| `فدت_FDT_إلى_دتب` | `fdt.FDT.to_dtb` | دالة |
| `فدت_FDT_إلى_دتس` | `fdt.FDT.to_dts` | دالة |
| `فدت_FDT_احذف_بروبيرتي` | `fdt.FDT.remove_property` | دالة |
| `فدت_FDT_احذف_نود` | `fdt.FDT.remove_node` | دالة |
| `فدت_FDT_جلب_بروبيرتي` | `fdt.FDT.get_property` | دالة |
| `فدت_FDT_جلب_نود` | `fdt.FDT.get_node` | دالة |
| `فدت_FDT_حدّث_فاندليس` | `fdt.FDT.update_phandles` | دالة |
| `فدت_FDT_سيرتش` | `fdt.FDT.search` | دالة |
| `فدت_FDT_ضبط_بروبيرتي` | `fdt.FDT.set_property` | دالة |
| `فدت_FDT_معلومات` | `fdt.FDT.info` | دالة |
| `فدت_FDT_ميرج` | `fdt.FDT.merge` | دالة |
| `فدت_FDT_والك` | `fdt.FDT.walk` | دالة |
| `فدت_FDT_يكسيست_بروبيرتي` | `fdt.FDT.exist_property` | دالة |
| `فدت_FDT_يكسيست_نود` | `fdt.FDT.exist_node` | دالة |
| `فدت_بارس_دتب` | `fdt.parse_dtb` | دالة |
| `فدت_بارس_دتس` | `fdt.parse_dts` | دالة |
| `فدت_ديف` | `fdt.diff` | دالة |
| `فدت_عناصر_أساس_عنصر` | `fdt.items.BaseItem` | دالة |
| `فدت_عناصر_أساس_عنصر_إلى_دتب` | `fdt.items.BaseItem.to_dtb` | دالة |
| `فدت_عناصر_أساس_عنصر_إلى_دتس` | `fdt.items.BaseItem.to_dts` | دالة |
| `فدت_عناصر_أساس_عنصر_ضبط_اسم` | `fdt.items.BaseItem.set_name` | دالة |
| `فدت_عناصر_أساس_عنصر_ضبط_بارينت` | `fdt.items.BaseItem.set_parent` | دالة |
| `فدت_عناصر_أساس_عنصر_ضبط_لابيل` | `fdt.items.BaseItem.set_label` | دالة |
| `فدت_عناصر_بروب_بايتات` | `fdt.items.PropBytes` | دالة |
| `فدت_عناصر_بروب_بايتات_ألحق` | `fdt.items.PropBytes.append` | دالة |
| `فدت_عناصر_بروب_بايتات_إلى_دتب` | `fdt.items.PropBytes.to_dtb` | دالة |
| `فدت_عناصر_بروب_بايتات_إلى_دتس` | `fdt.items.PropBytes.to_dts` | دالة |
| `فدت_عناصر_بروب_بايتات_اسحب` | `fdt.items.PropBytes.pop` | دالة |
| `فدت_عناصر_بروب_بايتات_امسح` | `fdt.items.PropBytes.clear` | دالة |
| `فدت_عناصر_بروب_بايتات_انسخ` | `fdt.items.PropBytes.copy` | دالة |
| `فدت_عناصر_بروب_سترينجس` | `fdt.items.PropStrings` | دالة |
| `فدت_عناصر_بروب_سترينجس_ألحق` | `fdt.items.PropStrings.append` | دالة |
| `فدت_عناصر_بروب_سترينجس_إلى_دتب` | `fdt.items.PropStrings.to_dtb` | دالة |
| `فدت_عناصر_بروب_سترينجس_إلى_دتس` | `fdt.items.PropStrings.to_dts` | دالة |
| `فدت_عناصر_بروب_سترينجس_اسحب` | `fdt.items.PropStrings.pop` | دالة |
| `فدت_عناصر_بروب_سترينجس_امسح` | `fdt.items.PropStrings.clear` | دالة |
| `فدت_عناصر_بروب_سترينجس_انسخ` | `fdt.items.PropStrings.copy` | دالة |
| `فدت_عناصر_بروب_كلمات` | `fdt.items.PropWords` | دالة |
| `فدت_عناصر_بروب_كلمات_ألحق` | `fdt.items.PropWords.append` | دالة |
| `فدت_عناصر_بروب_كلمات_إلى_دتب` | `fdt.items.PropWords.to_dtb` | دالة |
| `فدت_عناصر_بروب_كلمات_إلى_دتس` | `fdt.items.PropWords.to_dts` | دالة |
| `فدت_عناصر_بروب_كلمات_اسحب` | `fdt.items.PropWords.pop` | دالة |
| `فدت_عناصر_بروب_كلمات_امسح` | `fdt.items.PropWords.clear` | دالة |
| `فدت_عناصر_بروب_كلمات_انسخ` | `fdt.items.PropWords.copy` | دالة |
| `فدت_عناصر_بروب_ينك_بين` | `fdt.items.PropIncBin` | دالة |
| `فدت_عناصر_بروب_ينك_بين_إلى_دتس` | `fdt.items.PropIncBin.to_dts` | دالة |
| `فدت_عناصر_بروب_ينك_بين_انسخ` | `fdt.items.PropIncBin.copy` | دالة |
| `فدت_عناصر_بروبيرتي` | `fdt.items.Property` | دالة |
| `فدت_عناصر_بروبيرتي_إلى_دتب` | `fdt.items.Property.to_dtb` | دالة |
| `فدت_عناصر_بروبيرتي_إلى_دتس` | `fdt.items.Property.to_dts` | دالة |
| `فدت_عناصر_بروبيرتي_انسخ` | `fdt.items.Property.copy` | دالة |
| `فدت_عناصر_جديد_بروبيرتي` | `fdt.items.new_property` | دالة |
| `فدت_عناصر_نود` | `fdt.items.Node` | دالة |
| `فدت_عناصر_نود_ألحق` | `fdt.items.Node.append` | دالة |
| `فدت_عناصر_نود_إلى_دتب` | `fdt.items.Node.to_dtb` | دالة |
| `فدت_عناصر_نود_إلى_دتس` | `fdt.items.Node.to_dts` | دالة |
| `فدت_عناصر_نود_احذف_بروبيرتي` | `fdt.items.Node.remove_property` | دالة |
| `فدت_عناصر_نود_احذف_سوبنود` | `fdt.items.Node.remove_subnode` | دالة |
| `فدت_عناصر_نود_انسخ` | `fdt.items.Node.copy` | دالة |
| `فدت_عناصر_نود_جلب_بروبيرتي` | `fdt.items.Node.get_property` | دالة |
| `فدت_عناصر_نود_جلب_سوبنود` | `fdt.items.Node.get_subnode` | دالة |
| `فدت_عناصر_نود_ضبط_بروبيرتي` | `fdt.items.Node.set_property` | دالة |
| `فدت_عناصر_نود_ميرج` | `fdt.items.Node.merge` | دالة |
| `فدت_عناصر_نود_يكسيست_بروبيرتي` | `fdt.items.Node.exist_property` | دالة |
| `فدت_عناصر_نود_يكسيست_سوبنود` | `fdt.items.Node.exist_subnode` | دالة |
| `فدت_عنصر_نوع` | `fdt.ItemType` | دالة |
| `فدت_ميسك_جلب_فيرسيون_معلومات` | `fdt.misc.get_version_info` | دالة |
| `فدت_ميسك_ستريب_كومينتس` | `fdt.misc.strip_comments` | دالة |
| `فدت_ميسك_سطر_وفسيت` | `fdt.misc.line_offset` | دالة |
| `فدت_ميسك_قسّم_إلى_أسطر` | `fdt.misc.split_to_lines` | دالة |
| `فدت_ميسك_هل_نص` | `fdt.misc.is_string` | دالة |
| `فدت_ميسك_يكستراكت_نص` | `fdt.misc.extract_string` | دالة |
| `فدت_هيدير_هيدير` | `fdt.header.Header` | دالة |
| `فدت_هيدير_هيدير_بارس` | `fdt.header.Header.parse` | دالة |
| `فدت_هيدير_هيدير_معلومات` | `fdt.header.Header.info` | دالة |
| `فدت_هيدير_هيدير_يكسبورت` | `fdt.header.Header.export` | دالة |
| `فدت_DTB_BEGIN_NODE` | `fdt.DTB_BEGIN_NODE` | ثابت |
| `فدت_DTB_END` | `fdt.DTB_END` | ثابت |
| `فدت_DTB_END_NODE` | `fdt.DTB_END_NODE` | ثابت |
| `فدت_DTB_NOP` | `fdt.DTB_NOP` | ثابت |
| `فدت_DTB_PROP` | `fdt.DTB_PROP` | ثابت |
| `فدت_عناصر_DTB_BEGIN_NODE` | `fdt.items.DTB_BEGIN_NODE` | ثابت |
| `فدت_عناصر_DTB_END_NODE` | `fdt.items.DTB_END_NODE` | ثابت |
| `فدت_عناصر_DTB_PROP` | `fdt.items.DTB_PROP` | ثابت |
| `فدت_عنصر_نوع_ALL` | `fdt.ItemType.ALL` | ثابت |
| `فدت_عنصر_نوع_NODE` | `fdt.ItemType.NODE` | ثابت |
| `فدت_عنصر_نوع_PROP` | `fdt.ItemType.PROP` | ثابت |
| `فدت_عنصر_نوع_PROP_BASE` | `fdt.ItemType.PROP_BASE` | ثابت |
| `فدت_عنصر_نوع_PROP_BYTES` | `fdt.ItemType.PROP_BYTES` | ثابت |
| `فدت_عنصر_نوع_PROP_WORDS` | `fdt.ItemType.PROP_WORDS` | ثابت |
| `فدت_عنصر_نوع_PROP_سترينجس` | `fdt.ItemType.PROP_STRINGS` | ثابت |
| `فدت_هيدير_DTB_BEGIN_NODE` | `fdt.header.DTB_BEGIN_NODE` | ثابت |
| `فدت_هيدير_DTB_END` | `fdt.header.DTB_END` | ثابت |
| `فدت_هيدير_DTB_END_NODE` | `fdt.header.DTB_END_NODE` | ثابت |
| `فدت_هيدير_DTB_NOP` | `fdt.header.DTB_NOP` | ثابت |
| `فدت_هيدير_DTB_PROP` | `fdt.header.DTB_PROP` | ثابت |
| `فدت_هيدير_هيدير_MAGIC_رقم` | `fdt.header.Header.MAGIC_NUMBER` | ثابت |
| `فدت_هيدير_هيدير_MAX_SIZE` | `fdt.header.Header.MAX_SIZE` | ثابت |
| `فدت_هيدير_هيدير_MAX_فيرسيون` | `fdt.header.Header.MAX_VERSION` | ثابت |
| `فدت_هيدير_هيدير_MIN_SIZE` | `fdt.header.Header.MIN_SIZE` | ثابت |

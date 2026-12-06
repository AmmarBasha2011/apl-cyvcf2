"""مولّد تلقائياً — مكتبة cyvcf2 لـ APL.

مكتبة cyvcf2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cyvcf2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CYVCF2_FUNCS = {
    "سيفكف_2_سيفكف_2_HREC": "cyvcf2.cyvcf2.HREC",
    "سيفكف_2_سيفكف_2_HREC_معلومات": "cyvcf2.cyvcf2.HREC.info",
    "سيفكف_2_سيفكف_2_HTS_ملف": "cyvcf2.cyvcf2.HTSFile",
    "سيفكف_2_سيفكف_2_HTS_ملف_أغلق": "cyvcf2.cyvcf2.HTSFile.close",
    "سيفكف_2_سيفكف_2_INFO": "cyvcf2.cyvcf2.INFO",
    "سيفكف_2_سيفكف_2_INFO_جلب": "cyvcf2.cyvcf2.INFO.get",
    "سيفكف_2_سيفكف_2_VCF": "cyvcf2.cyvcf2.VCF",
    "سيفكف_2_سيفكف_2_VCF_أضف_إلى_هيدير": "cyvcf2.cyvcf2.VCF.add_to_header",
    "سيفكف_2_سيفكف_2_VCF_أضف_صفّي_إلى_هيدير": "cyvcf2.cyvcf2.VCF.add_filter_to_header",
    "سيفكف_2_سيفكف_2_VCF_أضف_فورمات_إلى_هيدير": "cyvcf2.cyvcf2.VCF.add_format_to_header",
    "سيفكف_2_سيفكف_2_VCF_أضف_معلومات_إلى_هيدير": "cyvcf2.cyvcf2.VCF.add_info_to_header",
    "سيفكف_2_سيفكف_2_VCF_احذف_هيدير": "cyvcf2.cyvcf2.VCF.remove_header",
    "سيفكف_2_سيفكف_2_VCF_بلوت_ريلاتيدنيس": "cyvcf2.cyvcf2.VCF.plot_relatedness",
    "سيفكف_2_سيفكف_2_VCF_جلب_هيدير_نوع": "cyvcf2.cyvcf2.VCF.get_header_type",
    "سيفكف_2_سيفكف_2_VCF_جين_فاريانتس": "cyvcf2.cyvcf2.VCF.gen_variants",
    "سيفكف_2_سيفكف_2_VCF_حدّث": "cyvcf2.cyvcf2.VCF.update",
    "سيفكف_2_سيفكف_2_VCF_ريلاتيدنيس": "cyvcf2.cyvcf2.VCF.relatedness",
    "سيفكف_2_سيفكف_2_VCF_سيت_ريلاتيدنيس": "cyvcf2.cyvcf2.VCF.site_relatedness",
    "سيفكف_2_سيفكف_2_VCF_ضبط_ثريدس": "cyvcf2.cyvcf2.VCF.set_threads",
    "سيفكف_2_سيفكف_2_VCF_ضبط_سامبليس": "cyvcf2.cyvcf2.VCF.set_samples",
    "سيفكف_2_سيفكف_2_VCF_ضبط_فهرس": "cyvcf2.cyvcf2.VCF.set_index",
    "سيفكف_2_سيفكف_2_VCF_هيت_تشيك": "cyvcf2.cyvcf2.VCF.het_check",
    "سيفكف_2_سيفكف_2_VCF_هيدير_تكرار": "cyvcf2.cyvcf2.VCF.header_iter",
    "سيفكف_2_سيفكف_2_VCF_يبد": "cyvcf2.cyvcf2.VCF.ibd",
    "سيفكف_2_سيفكف_2_VCF_يحتوي": "cyvcf2.cyvcf2.VCF.contains",
    "سيفكف_2_سيفكف_2_اليل": "cyvcf2.cyvcf2.Allele",
    "سيفكف_2_سيفكف_2_جينوتيبيس": "cyvcf2.cyvcf2.Genotypes",
    "سيفكف_2_سيفكف_2_جينوتيبيس_اري": "cyvcf2.cyvcf2.Genotypes.array",
    "سيفكف_2_سيفكف_2_جينوتيبيس_اليليس": "cyvcf2.cyvcf2.Genotypes.alleles",
    "سيفكف_2_سيفكف_2_جينوتيبيس_فاسيد": "cyvcf2.cyvcf2.Genotypes.phased",
    "سيفكف_2_سيفكف_2_فاريانت": "cyvcf2.cyvcf2.Variant",
    "سيفكف_2_سيفكف_2_فاريانت_ريلاتيدنيس": "cyvcf2.cyvcf2.Variant.relatedness",
    "سيفكف_2_سيفكف_2_فاريانت_ضبط_بوس": "cyvcf2.cyvcf2.Variant.set_pos",
    "سيفكف_2_سيفكف_2_فاريانت_ضبط_فورمات": "cyvcf2.cyvcf2.Variant.set_format",
    "سيفكف_2_سيفكف_2_فاريانت_فورمات": "cyvcf2.cyvcf2.Variant.format",
    "سيفكف_2_سيفكف_2_وريتير": "cyvcf2.cyvcf2.Writer",
    "سيفكف_2_سيفكف_2_وريتير_أغلق": "cyvcf2.cyvcf2.Writer.close",
    "سيفكف_2_سيفكف_2_وريتير_اكتب_ريكورد": "cyvcf2.cyvcf2.Writer.write_record",
    "سيفكف_2_سيفكف_2_وريتير_اكتب_هيدير": "cyvcf2.cyvcf2.Writer.write_header",
    "سيفكف_2_سيفكف_2_وريتير_فاريانت_فروم_نص": "cyvcf2.cyvcf2.Writer.variant_from_string",
    "سيفكف_2_سيفكف_2_وريتير_فروم_نص": "cyvcf2.cyvcf2.Writer.from_string",
    "سيفكف_2_كلي_برينت_فاريانت": "cyvcf2.cli.print_variant",
    "سيفكف_2_كلي_برينت_هيدير": "cyvcf2.cli.print_header",
}

CYVCF2_CONSTS = {
    "سيفكف_2_سيفكف_2_ENC": "cyvcf2.cyvcf2.ENC",
}

IMPORT_MODULES = ['cyvcf2', 'cyvcf2.cli', 'cyvcf2.cyvcf2']
IMPORT_CHECK = r"(?<![\w.])(?:cyvcf2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CYVCF2_HELP = [
    "# cyvcf2 - مكتبة cyvcf2 للغة APL",
]

_CYVCF2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cyvcf2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CYVCF2_CONSTS:
        return CYVCF2_CONSTS[word]
    if word in CYVCF2_FUNCS:
        return CYVCF2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CYVCF2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CYVCF2_TOKEN.sub(_cyvcf2_replace, text)

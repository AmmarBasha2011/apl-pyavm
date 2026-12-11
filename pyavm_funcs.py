"""مولّد تلقائياً — مكتبة pyavm لـ APL.

مكتبة pyavm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyavm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYAVM_FUNCS = {
    "بيافم_افم_AVM": "pyavm.avm.AVM",
    "بيافم_افم_AVM_إلى_كسمب": "pyavm.avm.AVM.to_xmp",
    "بيافم_افم_AVM_إلى_كسمل": "pyavm.avm.AVM.to_xml",
    "بيافم_افم_AVM_إلى_وكس": "pyavm.avm.AVM.to_wcs",
    "بيافم_افم_AVM_عناصر": "pyavm.avm.AVM.items",
    "بيافم_افم_AVM_فروم_كسمل": "pyavm.avm.AVM.from_xml",
    "بيافم_افم_AVM_فروم_كسمل_ملف": "pyavm.avm.AVM.from_xml_file",
    "بيافم_افم_AVM_فروم_هيدير": "pyavm.avm.AVM.from_header",
    "بيافم_افم_AVM_فروم_وكس": "pyavm.avm.AVM.from_wcs",
    "بيافم_افم_AVM_فروم_يماج": "pyavm.avm.AVM.from_image",
    "بيافم_افم_AVM_كونتينير": "pyavm.avm.AVMContainer",
    "بيافم_افم_AVM_يمبيد": "pyavm.avm.AVM.embed",
    "بيافم_افم_اوتو_نوع": "pyavm.avm.auto_type",
    "بيافم_افم_بارس_افم_كونتينت": "pyavm.avm.parse_avm_content",
    "بيافم_افم_ديكود_اسي": "pyavm.avm.decode_ascii",
    "بيافم_افم_ريجيستير_ناميسباك": "pyavm.avm.register_namespace",
    "بيافم_افم_كابيتاليز": "pyavm.avm.capitalize",
    "بيافم_افم_نو_AVM_بريسينت": "pyavm.avm.NoAVMPresent",
    "بيافم_افم_نو_سباتيال_ينفورماتيون": "pyavm.avm.NoSpatialInformation",
    "بيافم_افم_وتف_8": "pyavm.avm.utf8",
    "بيافم_بنج_PNG_مقطع": "pyavm.png.PNGChunk",
    "بيافم_بنج_PNG_مقطع_اقرأ": "pyavm.png.PNGChunk.read",
    "بيافم_بنج_PNG_مقطع_اكتب": "pyavm.png.PNGChunk.write",
    "بيافم_بنج_PNG_ملف": "pyavm.png.PNGFile",
    "بيافم_بنج_PNG_ملف_اقرأ": "pyavm.png.PNGFile.read",
    "بيافم_بنج_PNG_ملف_اكتب": "pyavm.png.PNGFile.write",
    "بيافم_بنج_هل_بنج": "pyavm.png.is_png",
    "بيافم_جبيج_JPEG_سيجمينت": "pyavm.jpeg.JPEGSegment",
    "بيافم_جبيج_JPEG_سيجمينت_اكتب": "pyavm.jpeg.JPEGSegment.write",
    "بيافم_جبيج_JPEG_سيجمينت_فروم_بايتات": "pyavm.jpeg.JPEGSegment.from_bytes",
    "بيافم_جبيج_JPEG_ملف": "pyavm.jpeg.JPEGFile",
    "بيافم_جبيج_JPEG_ملف_اقرأ": "pyavm.jpeg.JPEGFile.read",
    "بيافم_جبيج_JPEG_ملف_اكتب": "pyavm.jpeg.JPEGFile.write",
    "بيافم_جبيج_هل_جبيج": "pyavm.jpeg.is_jpeg",
    "بيافم_داتاتيبيس_AVM_بيانات": "pyavm.datatypes.AVMData",
    "بيافم_داتاتيبيس_AVM_بيانات_تشيك_بيانات": "pyavm.datatypes.AVMData.check_data",
    "بيافم_داتاتيبيس_AVM_تاريخ_وقت_قائمة": "pyavm.datatypes.AVMDateTimeList",
    "بيافم_داتاتيبيس_AVM_تاريخ_وقت_قائمة_تشيك_بيانات": "pyavm.datatypes.AVMDateTimeList.check_data",
    "بيافم_داتاتيبيس_AVM_عشري": "pyavm.datatypes.AVMFloat",
    "بيافم_داتاتيبيس_AVM_عشري_إلى_كسمل": "pyavm.datatypes.AVMFloat.to_xml",
    "بيافم_داتاتيبيس_AVM_عشري_تشيك_بيانات": "pyavm.datatypes.AVMFloat.check_data",
    "بيافم_داتاتيبيس_AVM_لوكاليزيد_نص": "pyavm.datatypes.AVMLocalizedString",
    "بيافم_داتاتيبيس_AVM_لوكاليزيد_نص_إلى_كسمل": "pyavm.datatypes.AVMLocalizedString.to_xml",
    "بيافم_داتاتيبيس_AVM_نص": "pyavm.datatypes.AVMString",
    "بيافم_داتاتيبيس_AVM_نص_CV": "pyavm.datatypes.AVMStringCV",
    "بيافم_داتاتيبيس_AVM_نص_CV_تشيك_بيانات": "pyavm.datatypes.AVMStringCV.check_data",
    "بيافم_داتاتيبيس_AVM_نص_CV_تشيك_كف": "pyavm.datatypes.AVMStringCV.check_cv",
    "بيافم_داتاتيبيس_AVM_نص_CV_فورمات_بيانات": "pyavm.datatypes.AVMStringCV.format_data",
    "بيافم_داتاتيبيس_AVM_نص_CV_كابيتاليز": "pyavm.datatypes.AVMStringCVCapitalize",
    "بيافم_داتاتيبيس_AVM_نص_CV_كابيتاليز_فورمات_بيانات": "pyavm.datatypes.AVMStringCVCapitalize.format_data",
    "بيافم_داتاتيبيس_AVM_نص_CV_وبير": "pyavm.datatypes.AVMStringCVUpper",
    "بيافم_داتاتيبيس_AVM_نص_CV_وبير_فورمات_بيانات": "pyavm.datatypes.AVMStringCVUpper.format_data",
    "بيافم_داتاتيبيس_AVM_نص_إلى_كسمل": "pyavm.datatypes.AVMString.to_xml",
    "بيافم_داتاتيبيس_AVM_نص_تشيك_بيانات": "pyavm.datatypes.AVMString.check_data",
    "بيافم_داتاتيبيس_AVM_ورديريد_عشري_قائمة": "pyavm.datatypes.AVMOrderedFloatList",
    "بيافم_داتاتيبيس_AVM_ورديريد_عشري_قائمة_إلى_كسمل": "pyavm.datatypes.AVMOrderedFloatList.to_xml",
    "بيافم_داتاتيبيس_AVM_ورديريد_عشري_قائمة_تشيك_بيانات": "pyavm.datatypes.AVMOrderedFloatList.check_data",
    "بيافم_داتاتيبيس_AVM_ورديريد_قائمة": "pyavm.datatypes.AVMOrderedList",
    "بيافم_داتاتيبيس_AVM_ورديريد_قائمة_CV": "pyavm.datatypes.AVMOrderedListCV",
    "بيافم_داتاتيبيس_AVM_ورديريد_قائمة_CV_تشيك_بيانات": "pyavm.datatypes.AVMOrderedListCV.check_data",
    "بيافم_داتاتيبيس_AVM_ورديريد_قائمة_إلى_كسمل": "pyavm.datatypes.AVMOrderedList.to_xml",
    "بيافم_داتاتيبيس_AVM_ونورديريد_قائمة": "pyavm.datatypes.AVMUnorderedList",
    "بيافم_داتاتيبيس_AVM_ونورديريد_قائمة_إلى_كسمل": "pyavm.datatypes.AVMUnorderedList.to_xml",
    "بيافم_داتاتيبيس_AVM_ونورديريد_قائمة_تشيك_بيانات": "pyavm.datatypes.AVMUnorderedList.check_data",
    "بيافم_داتاتيبيس_AVM_ونورديريد_قائمة_تشيك_طول": "pyavm.datatypes.AVMUnorderedList.check_length",
    "بيافم_داتاتيبيس_AVM_ونورديريد_نص_قائمة": "pyavm.datatypes.AVMUnorderedStringList",
    "بيافم_داتاتيبيس_AVM_ونورديريد_نص_قائمة_إلى_كسمل": "pyavm.datatypes.AVMUnorderedStringList.to_xml",
    "بيافم_داتاتيبيس_AVM_ونورديريد_نص_قائمة_تشيك_بيانات": "pyavm.datatypes.AVMUnorderedStringList.check_data",
    "بيافم_داتاتيبيس_AVM_يميل": "pyavm.datatypes.AVMEmail",
    "بيافم_داتاتيبيس_AVM_يميل_تشيك_بيانات": "pyavm.datatypes.AVMEmail.check_data",
    "بيافم_داتاتيبيس_افمورل": "pyavm.datatypes.AVMURL",
    "بيافم_داتاتيبيس_افمورل_تشيك_بيانات": "pyavm.datatypes.AVMURL.check_data",
    "بيافم_وكس_وتيلس_ارج": "pyavm.wcs_utils.arg",
    "بيافم_وكس_وتيلس_جلب_كد": "pyavm.wcs_utils.get_cd",
    "بيافم_وكس_وتيلس_جلب_كديلت_كروتا": "pyavm.wcs_utils.get_cdelt_crota",
    "بيافم_يكستراكت_يكستراكت_كسمب": "pyavm.extract.extract_xmp",
    "بيافم_يكسيبتيونس_AVM_عنصر_نوت_ين_كونتروليد_فوكابولاري_خطأ": "pyavm.exceptions.AVMItemNotInControlledVocabularyError",
    "بيافم_يكسيبتيونس_AVM_قائمة_طول_خطأ": "pyavm.exceptions.AVMListLengthError",
    "بيافم_يكسيبتيونس_AVM_يمبتي_قيمة_خطأ": "pyavm.exceptions.AVMEmptyValueError",
    "بيافم_يكسيبتيونس_نو_XMP_باكيت_فاوند": "pyavm.exceptions.NoXMPPacketFound",
    "بيافم_يمبيد_يمبيد_كسمب": "pyavm.embed.embed_xmp",
}

PYAVM_CONSTS = {
    "بيافم_بنج_PNG_سيجناتور": "pyavm.png.PNG_SIGNATURE",
}

IMPORT_MODULES = ['pyavm', 'pyavm.avm', 'pyavm.datatypes', 'pyavm.embed', 'pyavm.exceptions', 'pyavm.extract', 'pyavm.jpeg', 'pyavm.png', 'pyavm.wcs_utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyavm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYAVM_HELP = [
    "# pyavm - مكتبة pyavm للغة APL",
]

_PYAVM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyavm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYAVM_CONSTS:
        return PYAVM_CONSTS[word]
    if word in PYAVM_FUNCS:
        return PYAVM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYAVM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYAVM_TOKEN.sub(_pyavm_replace, text)

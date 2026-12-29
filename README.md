Last updated: 2026-12-11

# مكتبة pyavm للغة APL

مكتبة pyavm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyavm`.

## التثبيت

```
عمار مكتبة تحميل pyavm
```

أو من داخل مشروعك:

```apl
استورد pyavm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyavm`، فلازم تكون متسطبة:

```
pip install PyAVM
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 81، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيافم_افم_AVM` | `pyavm.avm.AVM` | دالة |
| `بيافم_افم_AVM_إلى_كسمب` | `pyavm.avm.AVM.to_xmp` | دالة |
| `بيافم_افم_AVM_إلى_كسمل` | `pyavm.avm.AVM.to_xml` | دالة |
| `بيافم_افم_AVM_إلى_وكس` | `pyavm.avm.AVM.to_wcs` | دالة |
| `بيافم_افم_AVM_عناصر` | `pyavm.avm.AVM.items` | دالة |
| `بيافم_افم_AVM_فروم_كسمل` | `pyavm.avm.AVM.from_xml` | دالة |
| `بيافم_افم_AVM_فروم_كسمل_ملف` | `pyavm.avm.AVM.from_xml_file` | دالة |
| `بيافم_افم_AVM_فروم_هيدير` | `pyavm.avm.AVM.from_header` | دالة |
| `بيافم_افم_AVM_فروم_وكس` | `pyavm.avm.AVM.from_wcs` | دالة |
| `بيافم_افم_AVM_فروم_يماج` | `pyavm.avm.AVM.from_image` | دالة |
| `بيافم_افم_AVM_كونتينير` | `pyavm.avm.AVMContainer` | دالة |
| `بيافم_افم_AVM_يمبيد` | `pyavm.avm.AVM.embed` | دالة |
| `بيافم_افم_اوتو_نوع` | `pyavm.avm.auto_type` | دالة |
| `بيافم_افم_بارس_افم_كونتينت` | `pyavm.avm.parse_avm_content` | دالة |
| `بيافم_افم_ديكود_اسي` | `pyavm.avm.decode_ascii` | دالة |
| `بيافم_افم_ريجيستير_ناميسباك` | `pyavm.avm.register_namespace` | دالة |
| `بيافم_افم_كابيتاليز` | `pyavm.avm.capitalize` | دالة |
| `بيافم_افم_نو_AVM_بريسينت` | `pyavm.avm.NoAVMPresent` | دالة |
| `بيافم_افم_نو_سباتيال_ينفورماتيون` | `pyavm.avm.NoSpatialInformation` | دالة |
| `بيافم_افم_وتف_8` | `pyavm.avm.utf8` | دالة |
| `بيافم_بنج_PNG_مقطع` | `pyavm.png.PNGChunk` | دالة |
| `بيافم_بنج_PNG_مقطع_اقرأ` | `pyavm.png.PNGChunk.read` | دالة |
| `بيافم_بنج_PNG_مقطع_اكتب` | `pyavm.png.PNGChunk.write` | دالة |
| `بيافم_بنج_PNG_ملف` | `pyavm.png.PNGFile` | دالة |
| `بيافم_بنج_PNG_ملف_اقرأ` | `pyavm.png.PNGFile.read` | دالة |
| `بيافم_بنج_PNG_ملف_اكتب` | `pyavm.png.PNGFile.write` | دالة |
| `بيافم_بنج_هل_بنج` | `pyavm.png.is_png` | دالة |
| `بيافم_جبيج_JPEG_سيجمينت` | `pyavm.jpeg.JPEGSegment` | دالة |
| `بيافم_جبيج_JPEG_سيجمينت_اكتب` | `pyavm.jpeg.JPEGSegment.write` | دالة |
| `بيافم_جبيج_JPEG_سيجمينت_فروم_بايتات` | `pyavm.jpeg.JPEGSegment.from_bytes` | دالة |
| `بيافم_جبيج_JPEG_ملف` | `pyavm.jpeg.JPEGFile` | دالة |
| `بيافم_جبيج_JPEG_ملف_اقرأ` | `pyavm.jpeg.JPEGFile.read` | دالة |
| `بيافم_جبيج_JPEG_ملف_اكتب` | `pyavm.jpeg.JPEGFile.write` | دالة |
| `بيافم_جبيج_هل_جبيج` | `pyavm.jpeg.is_jpeg` | دالة |
| `بيافم_داتاتيبيس_AVM_بيانات` | `pyavm.datatypes.AVMData` | دالة |
| `بيافم_داتاتيبيس_AVM_بيانات_تشيك_بيانات` | `pyavm.datatypes.AVMData.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_تاريخ_وقت_قائمة` | `pyavm.datatypes.AVMDateTimeList` | دالة |
| `بيافم_داتاتيبيس_AVM_تاريخ_وقت_قائمة_تشيك_بيانات` | `pyavm.datatypes.AVMDateTimeList.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_عشري` | `pyavm.datatypes.AVMFloat` | دالة |
| `بيافم_داتاتيبيس_AVM_عشري_إلى_كسمل` | `pyavm.datatypes.AVMFloat.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_عشري_تشيك_بيانات` | `pyavm.datatypes.AVMFloat.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_لوكاليزيد_نص` | `pyavm.datatypes.AVMLocalizedString` | دالة |
| `بيافم_داتاتيبيس_AVM_لوكاليزيد_نص_إلى_كسمل` | `pyavm.datatypes.AVMLocalizedString.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_نص` | `pyavm.datatypes.AVMString` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV` | `pyavm.datatypes.AVMStringCV` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_تشيك_بيانات` | `pyavm.datatypes.AVMStringCV.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_تشيك_كف` | `pyavm.datatypes.AVMStringCV.check_cv` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_فورمات_بيانات` | `pyavm.datatypes.AVMStringCV.format_data` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_كابيتاليز` | `pyavm.datatypes.AVMStringCVCapitalize` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_كابيتاليز_فورمات_بيانات` | `pyavm.datatypes.AVMStringCVCapitalize.format_data` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_وبير` | `pyavm.datatypes.AVMStringCVUpper` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_CV_وبير_فورمات_بيانات` | `pyavm.datatypes.AVMStringCVUpper.format_data` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_إلى_كسمل` | `pyavm.datatypes.AVMString.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_نص_تشيك_بيانات` | `pyavm.datatypes.AVMString.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_عشري_قائمة` | `pyavm.datatypes.AVMOrderedFloatList` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_عشري_قائمة_إلى_كسمل` | `pyavm.datatypes.AVMOrderedFloatList.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_عشري_قائمة_تشيك_بيانات` | `pyavm.datatypes.AVMOrderedFloatList.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_قائمة` | `pyavm.datatypes.AVMOrderedList` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_قائمة_CV` | `pyavm.datatypes.AVMOrderedListCV` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_قائمة_CV_تشيك_بيانات` | `pyavm.datatypes.AVMOrderedListCV.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_ورديريد_قائمة_إلى_كسمل` | `pyavm.datatypes.AVMOrderedList.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_قائمة` | `pyavm.datatypes.AVMUnorderedList` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_قائمة_إلى_كسمل` | `pyavm.datatypes.AVMUnorderedList.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_قائمة_تشيك_بيانات` | `pyavm.datatypes.AVMUnorderedList.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_قائمة_تشيك_طول` | `pyavm.datatypes.AVMUnorderedList.check_length` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_نص_قائمة` | `pyavm.datatypes.AVMUnorderedStringList` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_نص_قائمة_إلى_كسمل` | `pyavm.datatypes.AVMUnorderedStringList.to_xml` | دالة |
| `بيافم_داتاتيبيس_AVM_ونورديريد_نص_قائمة_تشيك_بيانات` | `pyavm.datatypes.AVMUnorderedStringList.check_data` | دالة |
| `بيافم_داتاتيبيس_AVM_يميل` | `pyavm.datatypes.AVMEmail` | دالة |
| `بيافم_داتاتيبيس_AVM_يميل_تشيك_بيانات` | `pyavm.datatypes.AVMEmail.check_data` | دالة |
| `بيافم_داتاتيبيس_افمورل` | `pyavm.datatypes.AVMURL` | دالة |
| `بيافم_داتاتيبيس_افمورل_تشيك_بيانات` | `pyavm.datatypes.AVMURL.check_data` | دالة |
| `بيافم_وكس_وتيلس_ارج` | `pyavm.wcs_utils.arg` | دالة |
| `بيافم_وكس_وتيلس_جلب_كد` | `pyavm.wcs_utils.get_cd` | دالة |
| `بيافم_وكس_وتيلس_جلب_كديلت_كروتا` | `pyavm.wcs_utils.get_cdelt_crota` | دالة |
| `بيافم_يكستراكت_يكستراكت_كسمب` | `pyavm.extract.extract_xmp` | دالة |
| `بيافم_يكسيبتيونس_AVM_عنصر_نوت_ين_كونتروليد_فوكابولاري_خطأ` | `pyavm.exceptions.AVMItemNotInControlledVocabularyError` | دالة |
| `بيافم_يكسيبتيونس_AVM_قائمة_طول_خطأ` | `pyavm.exceptions.AVMListLengthError` | دالة |
| `بيافم_يكسيبتيونس_AVM_يمبتي_قيمة_خطأ` | `pyavm.exceptions.AVMEmptyValueError` | دالة |
| `بيافم_يكسيبتيونس_نو_XMP_باكيت_فاوند` | `pyavm.exceptions.NoXMPPacketFound` | دالة |
| `بيافم_يمبيد_يمبيد_كسمب` | `pyavm.embed.embed_xmp` | دالة |
| `بيافم_بنج_PNG_سيجناتور` | `pyavm.png.PNG_SIGNATURE` | ثابت |

Last updated: 2026-12-17

# مكتبة hijridate للغة APL

مكتبة hijridate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hijridate`.

## التثبيت

```
عمار مكتبة تحميل hijridate
```

أو من داخل مشروعك:

```apl
استورد hijridate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hijridate`، فلازم تكون متسطبة:

```
pip install hijridate
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 43، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
الأسماء القصيرة `هجري_اليوم`، `هجري_من_ميلادي`، `ميلادي_من_هجري`، `نسّق_هجري`، `اسم_شهر_هجري`، `عدد_ايام_شهر_هجري`، و`مدى_ام_القرى` مختصرات على نفس الدوال اللي تحت.

| `هيجريدات_كونفيرت_جريجوريان` | `hijridate.convert.Gregorian` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_إلى_جوليان` | `hijridate.convert.Gregorian.to_julian` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_إلى_هيجري` | `hijridate.convert.Gregorian.to_hijri` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_داتيتوبل` | `hijridate.convert.Gregorian.datetuple` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_دميفورمات` | `hijridate.convert.Gregorian.dmyformat` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_شهر_اسم` | `hijridate.convert.Gregorian.month_name` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_فرومدات` | `hijridate.convert.Gregorian.fromdate` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_نوتاتيون` | `hijridate.convert.Gregorian.notation` | دالة |
| `هيجريدات_كونفيرت_جريجوريان_يوم_اسم` | `hijridate.convert.Gregorian.day_name` | دالة |
| `هيجريدات_كونفيرت_هيجري` | `hijridate.convert.Hijri` | دالة |
| `هيجريدات_كونفيرت_هيجري_إلى_جريجوريان` | `hijridate.convert.Hijri.to_gregorian` | دالة |
| `هيجريدات_كونفيرت_هيجري_إلى_جوليان` | `hijridate.convert.Hijri.to_julian` | دالة |
| `هيجريدات_كونفيرت_هيجري_تودي` | `hijridate.convert.Hijri.today` | دالة |
| `هيجريدات_كونفيرت_هيجري_داتيتوبل` | `hijridate.convert.Hijri.datetuple` | دالة |
| `هيجريدات_كونفيرت_هيجري_دميفورمات` | `hijridate.convert.Hijri.dmyformat` | دالة |
| `هيجريدات_كونفيرت_هيجري_سنة_طول` | `hijridate.convert.Hijri.year_length` | دالة |
| `هيجريدات_كونفيرت_هيجري_شهر_اسم` | `hijridate.convert.Hijri.month_name` | دالة |
| `هيجريدات_كونفيرت_هيجري_شهر_طول` | `hijridate.convert.Hijri.month_length` | دالة |
| `هيجريدات_كونفيرت_هيجري_فروميسوفورمات` | `hijridate.convert.Hijri.fromisoformat` | دالة |
| `هيجريدات_كونفيرت_هيجري_نوتاتيون` | `hijridate.convert.Hijri.notation` | دالة |
| `هيجريدات_كونفيرت_هيجري_ويكدي` | `hijridate.convert.Hijri.weekday` | دالة |
| `هيجريدات_كونفيرت_هيجري_يسوفورمات` | `hijridate.convert.Hijri.isoformat` | دالة |
| `هيجريدات_كونفيرت_هيجري_يسويكدي` | `hijridate.convert.Hijri.isoweekday` | دالة |
| `هيجريدات_كونفيرت_هيجري_يوم_اسم` | `hijridate.convert.Hijri.day_name` | دالة |
| `هيجريدات_لوكاليس_ارابيك_لغة` | `hijridate.locales.ArabicLocale` | دالة |
| `هيجريدات_لوكاليس_بينجالي_لغة` | `hijridate.locales.BengaliLocale` | دالة |
| `هيجريدات_لوكاليس_توركيش_لغة` | `hijridate.locales.TurkishLocale` | دالة |
| `هيجريدات_لوكاليس_جلب_لغة` | `hijridate.locales.get_locale` | دالة |
| `هيجريدات_لوكاليس_لغة` | `hijridate.locales.Locale` | دالة |
| `هيجريدات_لوكاليس_لغة_جريجوريان_شهر_اسم` | `hijridate.locales.Locale.gregorian_month_name` | دالة |
| `هيجريدات_لوكاليس_لغة_شهر_اسم` | `hijridate.locales.Locale.month_name` | دالة |
| `هيجريدات_لوكاليس_لغة_يوم_اسم` | `hijridate.locales.Locale.day_name` | دالة |
| `هيجريدات_لوكاليس_ينجليش_لغة` | `hijridate.locales.EnglishLocale` | دالة |
| `هيجريدات_هيلبيرس_ترتيبي_إلى_جدن` | `hijridate.helpers.ordinal_to_jdn` | دالة |
| `هيجريدات_هيلبيرس_جدن_إلى_ترتيبي` | `hijridate.helpers.jdn_to_ordinal` | دالة |
| `هيجريدات_هيلبيرس_جدن_إلى_رجد` | `hijridate.helpers.jdn_to_rjd` | دالة |
| `هيجريدات_هيلبيرس_رجد_إلى_جدن` | `hijridate.helpers.rjd_to_jdn` | دالة |
| `هيجريدات_ومالكورا_HIJRI_وفسيت` | `hijridate.ummalqura.HIJRI_OFFSET` | ثابت |
| `هجري_اليوم` | `hijridate.convert.Hijri.today` | دالة |
| `هجري_من_ميلادي` | `hijridate.convert.Gregorian.to_hijri` | دالة |
| `ميلادي_من_هجري` | `hijridate.convert.Hijri.to_gregorian` | دالة |
| `نسّق_هجري` | `hijridate.convert.Hijri.dmyformat` | دالة |
| `اسم_شهر_هجري` | `hijridate.convert.Hijri.month_name` | دالة |
| `عدد_ايام_شهر_هجري` | `hijridate.convert.Hijri.month_length` | دالة |
| `مدى_ام_القرى` | `hijridate.ummalqura.HIJRI_RANGE` | ثابت |

"""مولّد تلقائياً — مكتبة hijridate لـ APL.

مكتبة hijridate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hijridate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HIJRIDATE_FUNCS = {
    "هيجريدات_كونفيرت_جريجوريان": "hijridate.convert.Gregorian",
    "هيجريدات_كونفيرت_جريجوريان_إلى_جوليان": "hijridate.convert.Gregorian.to_julian",
    "هيجريدات_كونفيرت_جريجوريان_إلى_هيجري": "hijridate.convert.Gregorian.to_hijri",
    "هيجريدات_كونفيرت_جريجوريان_داتيتوبل": "hijridate.convert.Gregorian.datetuple",
    "هيجريدات_كونفيرت_جريجوريان_دميفورمات": "hijridate.convert.Gregorian.dmyformat",
    "هيجريدات_كونفيرت_جريجوريان_شهر_اسم": "hijridate.convert.Gregorian.month_name",
    "هيجريدات_كونفيرت_جريجوريان_فرومدات": "hijridate.convert.Gregorian.fromdate",
    "هيجريدات_كونفيرت_جريجوريان_نوتاتيون": "hijridate.convert.Gregorian.notation",
    "هيجريدات_كونفيرت_جريجوريان_يوم_اسم": "hijridate.convert.Gregorian.day_name",
    "هيجريدات_كونفيرت_هيجري": "hijridate.convert.Hijri",
    "هيجريدات_كونفيرت_هيجري_إلى_جريجوريان": "hijridate.convert.Hijri.to_gregorian",
    "هيجريدات_كونفيرت_هيجري_إلى_جوليان": "hijridate.convert.Hijri.to_julian",
    "هيجريدات_كونفيرت_هيجري_تودي": "hijridate.convert.Hijri.today",
    "هيجريدات_كونفيرت_هيجري_داتيتوبل": "hijridate.convert.Hijri.datetuple",
    "هيجريدات_كونفيرت_هيجري_دميفورمات": "hijridate.convert.Hijri.dmyformat",
    "هيجريدات_كونفيرت_هيجري_سنة_طول": "hijridate.convert.Hijri.year_length",
    "هيجريدات_كونفيرت_هيجري_شهر_اسم": "hijridate.convert.Hijri.month_name",
    "هيجريدات_كونفيرت_هيجري_شهر_طول": "hijridate.convert.Hijri.month_length",
    "هيجريدات_كونفيرت_هيجري_فروميسوفورمات": "hijridate.convert.Hijri.fromisoformat",
    "هيجريدات_كونفيرت_هيجري_نوتاتيون": "hijridate.convert.Hijri.notation",
    "هيجريدات_كونفيرت_هيجري_ويكدي": "hijridate.convert.Hijri.weekday",
    "هيجريدات_كونفيرت_هيجري_يسوفورمات": "hijridate.convert.Hijri.isoformat",
    "هيجريدات_كونفيرت_هيجري_يسويكدي": "hijridate.convert.Hijri.isoweekday",
    "هيجريدات_كونفيرت_هيجري_يوم_اسم": "hijridate.convert.Hijri.day_name",
    "هيجريدات_لوكاليس_ارابيك_لغة": "hijridate.locales.ArabicLocale",
    "هيجريدات_لوكاليس_بينجالي_لغة": "hijridate.locales.BengaliLocale",
    "هيجريدات_لوكاليس_توركيش_لغة": "hijridate.locales.TurkishLocale",
    "هيجريدات_لوكاليس_جلب_لغة": "hijridate.locales.get_locale",
    "هيجريدات_لوكاليس_لغة": "hijridate.locales.Locale",
    "هيجريدات_لوكاليس_لغة_جريجوريان_شهر_اسم": "hijridate.locales.Locale.gregorian_month_name",
    "هيجريدات_لوكاليس_لغة_شهر_اسم": "hijridate.locales.Locale.month_name",
    "هيجريدات_لوكاليس_لغة_يوم_اسم": "hijridate.locales.Locale.day_name",
    "هيجريدات_لوكاليس_ينجليش_لغة": "hijridate.locales.EnglishLocale",
    "هيجريدات_هيلبيرس_ترتيبي_إلى_جدن": "hijridate.helpers.ordinal_to_jdn",
    "هيجريدات_هيلبيرس_جدن_إلى_ترتيبي": "hijridate.helpers.jdn_to_ordinal",
    "هيجريدات_هيلبيرس_جدن_إلى_رجد": "hijridate.helpers.jdn_to_rjd",
    "هيجريدات_هيلبيرس_رجد_إلى_جدن": "hijridate.helpers.rjd_to_jdn",
    # أسماء مختصرة كانت في مكتبة hijri، اتنقلت هنا على نفس دوال hijridate.
    "هجري_اليوم": "hijridate.convert.Hijri.today",
    "هجري_من_ميلادي": "hijridate.convert.Gregorian.to_hijri",
    "ميلادي_من_هجري": "hijridate.convert.Hijri.to_gregorian",
    "نسّق_هجري": "hijridate.convert.Hijri.dmyformat",
    "اسم_شهر_هجري": "hijridate.convert.Hijri.month_name",
    "عدد_ايام_شهر_هجري": "hijridate.convert.Hijri.month_length",
}

HIJRIDATE_CONSTS = {
    "هيجريدات_ومالكورا_HIJRI_وفسيت": "hijridate.ummalqura.HIJRI_OFFSET",
    "مدى_ام_القرى": "hijridate.ummalqura.HIJRI_RANGE",
}

IMPORT_MODULES = ['hijridate', 'hijridate.convert', 'hijridate.helpers', 'hijridate.locales', 'hijridate.ummalqura']
IMPORT_CHECK = r"(?<![\w.])(?:hijridate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HIJRIDATE_HELP = [
    "# hijridate - مكتبة hijridate للغة APL",
]

_HIJRIDATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hijridate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HIJRIDATE_CONSTS:
        return HIJRIDATE_CONSTS[word]
    if word in HIJRIDATE_FUNCS:
        return HIJRIDATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HIJRIDATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HIJRIDATE_TOKEN.sub(_hijridate_replace, text)

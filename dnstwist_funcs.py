"""مولّد تلقائياً — مكتبة dnstwist لـ APL.

مكتبة dnstwist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dnstwist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DNSTWIST_FUNCS = {
    "دنستويست_ب_هاش": "dnstwist.pHash",
    "دنستويست_بيرموتاتيون": "dnstwist.Permutation",
    "دنستويست_بيرموتاتيون_انسخ": "dnstwist.Permutation.copy",
    "دنستويست_بيرموتاتيون_هل_ريجيستيريد": "dnstwist.Permutation.is_registered",
    "دنستويست_دومين_تلد": "dnstwist.domain_tld",
    "دنستويست_سكانير": "dnstwist.Scanner",
    "دنستويست_سكانير_إيقاف": "dnstwist.Scanner.stop",
    "دنستويست_سكانير_شغّل": "dnstwist.Scanner.run",
    "دنستويست_سكانير_هل_ستوبيد": "dnstwist.Scanner.is_stopped",
    "دنستويست_فورمات": "dnstwist.Format",
    "دنستويست_فورمات_جسون": "dnstwist.Format.json",
    "دنستويست_فورمات_قائمة": "dnstwist.Format.list",
    "دنستويست_فورمات_كسف": "dnstwist.Format.csv",
    "دنستويست_فورمات_كلي": "dnstwist.Format.cli",
    "دنستويست_فوزير": "dnstwist.Fuzzer",
    "دنستويست_فوزير_تباديل": "dnstwist.Fuzzer.permutations",
    "دنستويست_فوزير_جينيرات": "dnstwist.Fuzzer.generate",
    "دنستويست_كلينير": "dnstwist.cleaner",
    "دنستويست_هيدليس_بروسير": "dnstwist.HeadlessBrowser",
    "دنستويست_هيدليس_بروسير_إيقاف": "dnstwist.HeadlessBrowser.stop",
    "دنستويست_ورل_بارسير": "dnstwist.UrlParser",
    "دنستويست_ورل_بارسير_فول_وري": "dnstwist.UrlParser.full_uri",
    "دنستويست_ورل_وبينير": "dnstwist.UrlOpener",
    "دنستويست_وهويس": "dnstwist.Whois",
    "دنستويست_وهويس_كويري": "dnstwist.Whois.query",
    "دنستويست_وهويس_وهويس": "dnstwist.Whois.whois",
}

DNSTWIST_CONSTS = {
    "دنستويست_FG_BLU": "dnstwist.FG_BLU",
    "دنستويست_FG_CYA": "dnstwist.FG_CYA",
    "دنستويست_FG_RND": "dnstwist.FG_RND",
    "دنستويست_FG_RST": "dnstwist.FG_RST",
    "دنستويست_FG_YEL": "dnstwist.FG_YEL",
    "دنستويست_ST_BRI": "dnstwist.ST_BRI",
    "دنستويست_ST_CLR": "dnstwist.ST_CLR",
    "دنستويست_ST_RST": "dnstwist.ST_RST",
    "دنستويست_USER_AGENT_نص": "dnstwist.USER_AGENT_STRING",
    "دنستويست_ثريد_COUNT_افتراضي": "dnstwist.THREAD_COUNT_DEFAULT",
    "دنستويست_جيوليتي2_MMDB": "dnstwist.GEOLITE2_MMDB",
    "دنستويست_ريكويست_ريتريس_DNS": "dnstwist.REQUEST_RETRIES_DNS",
    "دنستويست_ريكويست_مهلة_DNS": "dnstwist.REQUEST_TIMEOUT_DNS",
    "دنستويست_ريكويست_مهلة_HTTP": "dnstwist.REQUEST_TIMEOUT_HTTP",
    "دنستويست_ريكويست_مهلة_SMTP": "dnstwist.REQUEST_TIMEOUT_SMTP",
    "دنستويست_مودول_GEOIP": "dnstwist.MODULE_GEOIP",
    "دنستويست_مودول_PIL": "dnstwist.MODULE_PIL",
    "دنستويست_مودول_TLSH": "dnstwist.MODULE_TLSH",
    "دنستويست_مودول_دنسبيثون": "dnstwist.MODULE_DNSPYTHON",
    "دنستويست_مودول_سديب": "dnstwist.MODULE_SSDEEP",
    "دنستويست_مودول_سيلينيوم": "dnstwist.MODULE_SELENIUM",
    "دنستويست_هيدليس_بروسير_ويبدريفير_مهلة": "dnstwist.HeadlessBrowser.WEBDRIVER_TIMEOUT",
    "دنستويست_وهويس_WHOIS_IANA": "dnstwist.Whois.WHOIS_IANA",
    "دنستويست_وهويس_مهلة": "dnstwist.Whois.TIMEOUT",
}

IMPORT_MODULES = ['dnstwist']
IMPORT_CHECK = r"(?<![\w.])(?:dnstwist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DNSTWIST_HELP = [
    "# dnstwist - مكتبة dnstwist للغة APL",
]

_DNSTWIST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dnstwist_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DNSTWIST_CONSTS:
        return DNSTWIST_CONSTS[word]
    if word in DNSTWIST_FUNCS:
        return DNSTWIST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DNSTWIST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DNSTWIST_TOKEN.sub(_dnstwist_replace, text)

# مكتبة dnstwist للغة APL

مكتبة dnstwist للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dnstwist`.

## التثبيت

```
عمار مكتبة تحميل dnstwist
```

أو من داخل مشروعك:

```apl
استورد dnstwist
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dnstwist`، فلازم تكون متسطبة:

```
pip install dnstwist
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 26، الثوابت: 24).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دنستويست_ب_هاش` | `dnstwist.pHash` | دالة |
| `دنستويست_بيرموتاتيون` | `dnstwist.Permutation` | دالة |
| `دنستويست_بيرموتاتيون_انسخ` | `dnstwist.Permutation.copy` | دالة |
| `دنستويست_بيرموتاتيون_هل_ريجيستيريد` | `dnstwist.Permutation.is_registered` | دالة |
| `دنستويست_دومين_تلد` | `dnstwist.domain_tld` | دالة |
| `دنستويست_سكانير` | `dnstwist.Scanner` | دالة |
| `دنستويست_سكانير_إيقاف` | `dnstwist.Scanner.stop` | دالة |
| `دنستويست_سكانير_شغّل` | `dnstwist.Scanner.run` | دالة |
| `دنستويست_سكانير_هل_ستوبيد` | `dnstwist.Scanner.is_stopped` | دالة |
| `دنستويست_فورمات` | `dnstwist.Format` | دالة |
| `دنستويست_فورمات_جسون` | `dnstwist.Format.json` | دالة |
| `دنستويست_فورمات_قائمة` | `dnstwist.Format.list` | دالة |
| `دنستويست_فورمات_كسف` | `dnstwist.Format.csv` | دالة |
| `دنستويست_فورمات_كلي` | `dnstwist.Format.cli` | دالة |
| `دنستويست_فوزير` | `dnstwist.Fuzzer` | دالة |
| `دنستويست_فوزير_تباديل` | `dnstwist.Fuzzer.permutations` | دالة |
| `دنستويست_فوزير_جينيرات` | `dnstwist.Fuzzer.generate` | دالة |
| `دنستويست_كلينير` | `dnstwist.cleaner` | دالة |
| `دنستويست_هيدليس_بروسير` | `dnstwist.HeadlessBrowser` | دالة |
| `دنستويست_هيدليس_بروسير_إيقاف` | `dnstwist.HeadlessBrowser.stop` | دالة |
| `دنستويست_ورل_بارسير` | `dnstwist.UrlParser` | دالة |
| `دنستويست_ورل_بارسير_فول_وري` | `dnstwist.UrlParser.full_uri` | دالة |
| `دنستويست_ورل_وبينير` | `dnstwist.UrlOpener` | دالة |
| `دنستويست_وهويس` | `dnstwist.Whois` | دالة |
| `دنستويست_وهويس_كويري` | `dnstwist.Whois.query` | دالة |
| `دنستويست_وهويس_وهويس` | `dnstwist.Whois.whois` | دالة |
| `دنستويست_FG_BLU` | `dnstwist.FG_BLU` | ثابت |
| `دنستويست_FG_CYA` | `dnstwist.FG_CYA` | ثابت |
| `دنستويست_FG_RND` | `dnstwist.FG_RND` | ثابت |
| `دنستويست_FG_RST` | `dnstwist.FG_RST` | ثابت |
| `دنستويست_FG_YEL` | `dnstwist.FG_YEL` | ثابت |
| `دنستويست_ST_BRI` | `dnstwist.ST_BRI` | ثابت |
| `دنستويست_ST_CLR` | `dnstwist.ST_CLR` | ثابت |
| `دنستويست_ST_RST` | `dnstwist.ST_RST` | ثابت |
| `دنستويست_USER_AGENT_نص` | `dnstwist.USER_AGENT_STRING` | ثابت |
| `دنستويست_ثريد_COUNT_افتراضي` | `dnstwist.THREAD_COUNT_DEFAULT` | ثابت |
| `دنستويست_جيوليتي2_MMDB` | `dnstwist.GEOLITE2_MMDB` | ثابت |
| `دنستويست_ريكويست_ريتريس_DNS` | `dnstwist.REQUEST_RETRIES_DNS` | ثابت |
| `دنستويست_ريكويست_مهلة_DNS` | `dnstwist.REQUEST_TIMEOUT_DNS` | ثابت |
| `دنستويست_ريكويست_مهلة_HTTP` | `dnstwist.REQUEST_TIMEOUT_HTTP` | ثابت |
| `دنستويست_ريكويست_مهلة_SMTP` | `dnstwist.REQUEST_TIMEOUT_SMTP` | ثابت |
| `دنستويست_مودول_GEOIP` | `dnstwist.MODULE_GEOIP` | ثابت |
| `دنستويست_مودول_PIL` | `dnstwist.MODULE_PIL` | ثابت |
| `دنستويست_مودول_TLSH` | `dnstwist.MODULE_TLSH` | ثابت |
| `دنستويست_مودول_دنسبيثون` | `dnstwist.MODULE_DNSPYTHON` | ثابت |
| `دنستويست_مودول_سديب` | `dnstwist.MODULE_SSDEEP` | ثابت |
| `دنستويست_مودول_سيلينيوم` | `dnstwist.MODULE_SELENIUM` | ثابت |
| `دنستويست_هيدليس_بروسير_ويبدريفير_مهلة` | `dnstwist.HeadlessBrowser.WEBDRIVER_TIMEOUT` | ثابت |
| `دنستويست_وهويس_WHOIS_IANA` | `dnstwist.Whois.WHOIS_IANA` | ثابت |
| `دنستويست_وهويس_مهلة` | `dnstwist.Whois.TIMEOUT` | ثابت |

"""
ژنراتور هدرهای تصادفی — بیش از ۲۰۰ ترکیب User-Agent
هر درخواست یک هدر متفاوت میگیره
"""
import random

# ── سیستم‌عامل‌ها ──
WINDOWS_VERSIONS = [
    "Windows NT 10.0; Win64; x64",
    "Windows NT 10.0; WOW64",
    "Windows NT 11.0; Win64; x64",
    "Windows NT 6.3; Win64; x64",
    "Windows NT 6.1; Win64; x64",
    "Windows NT 6.1; WOW64",
]

MAC_VERSIONS = [
    "Macintosh; Intel Mac OS X 10_15_7",
    "Macintosh; Intel Mac OS X 10_14_6",
    "Macintosh; Intel Mac OS X 10_13_6",
    "Macintosh; Intel Mac OS X 11_6_0",
    "Macintosh; Intel Mac OS X 12_0_0",
    "Macintosh; Intel Mac OS X 12_3_1",
    "Macintosh; Intel Mac OS X 13_0",
    "Macintosh; Intel Mac OS X 13_4",
    "Macintosh; Intel Mac OS X 14_0",
    "Macintosh; Intel Mac OS X 14_2",
]

LINUX_VERSIONS = [
    "X11; Linux x86_64",
    "X11; Ubuntu; Linux x86_64",
    "X11; Fedora; Linux x86_64",
]

ANDROID_VERSIONS = [
    "Linux; Android 13; SM-S918B",
    "Linux; Android 14; Pixel 8 Pro",
    "Linux; Android 13; SM-A546B",
    "Linux; Android 12; SM-G991B",
    "Linux; Android 14; SM-S928B",
    "Linux; Android 13; Redmi Note 12",
    "Linux; Android 14; Pixel 7a",
    "Linux; Android 11; SAMSUNG SM-G781B",
]

IOS_VERSIONS = [
    "iPhone; CPU iPhone OS 17_0 like Mac OS X",
    "iPhone; CPU iPhone OS 16_6 like Mac OS X",
    "iPhone; CPU iPhone OS 17_2 like Mac OS X",
    "iPhone; CPU iPhone OS 15_7 like Mac OS X",
    "iPad; CPU OS 17_0 like Mac OS X",
    "iPad; CPU OS 16_6 like Mac OS X",
]

# ── نسخه‌های مرورگر ──
CHROME_VERSIONS = list(range(100, 132))
FIREFOX_VERSIONS = list(range(100, 125))
SAFARI_VERSIONS = ["605.1.15", "604.5.6", "604.4.7", "603.3.8"]
EDGE_VERSIONS = list(range(100, 132))

# ── Accept-Language ──
ACCEPT_LANGUAGES = [
    "fa-IR,fa;q=0.9,en-US;q=0.8,en;q=0.7",
    "fa,en-US;q=0.9,en;q=0.8",
    "fa-IR,fa;q=0.9,en;q=0.8",
    "en-US,en;q=0.9,fa;q=0.8",
    "fa-IR,fa;q=0.8,en-US;q=0.5,en;q=0.3",
    "fa;q=0.9,en-US;q=0.8,en;q=0.7,ar;q=0.6",
    "fa-IR,fa;q=0.9,en-US;q=0.7",
    "en,fa-IR;q=0.9,fa;q=0.8",
]

# ── Accept-Encoding ──
ACCEPT_ENCODINGS = [
    "gzip, deflate, br",
    "gzip, deflate",
    "gzip, deflate, br, zstd",
    "gzip",
]

# ── Connection ──
CONNECTIONS = ["keep-alive", "Keep-Alive"]

# ── sec-ch-ua ──
SEC_CH_UA_TEMPLATES = [
    '"Chromium";v="{v}", "Google Chrome";v="{v}", "Not=A?Brand";v="8"',
    '"Not_A Brand";v="8", "Chromium";v="{v}", "Google Chrome";v="{v}"',
    '"Google Chrome";v="{v}", "Chromium";v="{v}", "Not.A/Brand";v="24"',
    '"Microsoft Edge";v="{v}", "Chromium";v="{v}", "Not=A?Brand";v="8"',
]


def _random_chrome_ua():
    """ساخت Chrome User-Agent تصادفی"""
    cv = random.choice(CHROME_VERSIONS)
    os_str = random.choice(WINDOWS_VERSIONS + MAC_VERSIONS + LINUX_VERSIONS)
    minor = random.randint(0, 9)
    build = random.randint(3000, 7000)
    patch = random.randint(0, 300)
    return f"Mozilla/5.0 ({os_str}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{cv}.0.{build}.{patch} Safari/537.3{minor}"


def _random_firefox_ua():
    """ساخت Firefox User-Agent تصادفی"""
    fv = random.choice(FIREFOX_VERSIONS)
    os_str = random.choice(WINDOWS_VERSIONS + MAC_VERSIONS + LINUX_VERSIONS)
    return f"Mozilla/5.0 ({os_str}; rv:{fv}.0) Gecko/20100101 Firefox/{fv}.0"


def _random_safari_ua():
    """ساخت Safari User-Agent تصادفی"""
    sv = random.choice(SAFARI_VERSIONS)
    os_str = random.choice(MAC_VERSIONS + IOS_VERSIONS)
    cv = random.choice(range(14, 18))
    return f"Mozilla/5.0 ({os_str}) AppleWebKit/{sv} (KHTML, like Gecko) Version/{cv}.0 Safari/{sv}"


def _random_edge_ua():
    """ساخت Edge User-Agent تصادفی"""
    ev = random.choice(EDGE_VERSIONS)
    cv = ev
    os_str = random.choice(WINDOWS_VERSIONS + MAC_VERSIONS)
    build = random.randint(1000, 3000)
    return f"Mozilla/5.0 ({os_str}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{cv}.0.{build}.0 Safari/537.36 Edg/{ev}.0.{build}.0"


def _random_mobile_ua():
    """ساخت Mobile User-Agent تصادفی"""
    os_str = random.choice(ANDROID_VERSIONS + IOS_VERSIONS)
    cv = random.choice(CHROME_VERSIONS)
    build = random.randint(3000, 7000)
    if "Android" in os_str:
        return f"Mozilla/5.0 ({os_str}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{cv}.0.{build}.0 Mobile Safari/537.36"
    else:
        sv = random.choice(SAFARI_VERSIONS)
        return f"Mozilla/5.0 ({os_str}) AppleWebKit/{sv} (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/{sv}"


# ── مجموعه ژنراتورها ──
UA_GENERATORS = [
    (_random_chrome_ua, 40),   # ۴۰٪ کروم
    (_random_firefox_ua, 20),  # ۲۰٪ فایرفاکس
    (_random_safari_ua, 15),   # ۱۵٪ سافاری
    (_random_edge_ua, 15),     # ۱۵٪ اج
    (_random_mobile_ua, 10),   # ۱۰٪ موبایل
]


def get_random_user_agent() -> str:
    """یک User-Agent کاملاً تصادفی برگردان"""
    pool = []
    for gen_func, weight in UA_GENERATORS:
        pool.extend([gen_func] * weight)
    return random.choice(pool)()


def get_random_headers() -> dict:
    """هدرهای HTTP کاملاً تصادفی برای هر درخواست"""
    ua = get_random_user_agent()
    headers = {
        "User-Agent": ua,
        "Accept": random.choice([
            "application/json, text/plain, */*",
            "application/json",
            "*/*",
            "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        ]),
        "Accept-Language": random.choice(ACCEPT_LANGUAGES),
        "Accept-Encoding": random.choice(ACCEPT_ENCODINGS),
        "Referer": random.choice([
            "https://torob.com/",
            "https://torob.com/search/",
            "https://torob.com/browse/",
            "https://torob.com/p/",
        ]),
        "Origin": "https://torob.com",
        "Connection": random.choice(CONNECTIONS),
    }

    # ── اضافه کردن هدرهای امنیتی مرورگر (فقط برای کروم/اج) ──
    if "Chrome" in ua and "Firefox" not in ua:
        cv = "131"
        for v in CHROME_VERSIONS:
            if str(v) in ua:
                cv = str(v)
                break
        if random.random() > 0.3:
            tpl = random.choice(SEC_CH_UA_TEMPLATES)
            headers["sec-ch-ua"] = tpl.replace("{v}", cv)
            headers["sec-ch-ua-mobile"] = random.choice(["?0", "?1"])
            headers["sec-ch-ua-platform"] = random.choice([
                '"Windows"', '"macOS"', '"Linux"', '"Android"'
            ])
            headers["Sec-Fetch-Dest"] = random.choice(["empty", "document"])
            headers["Sec-Fetch-Mode"] = random.choice(["cors", "navigate", "no-cors"])
            headers["Sec-Fetch-Site"] = random.choice(["same-origin", "same-site"])

    # ── گاهی DNT اضافه کن ──
    if random.random() > 0.5:
        headers["DNT"] = "1"

    # ── گاهی Cache-Control اضافه کن ──
    if random.random() > 0.7:
        headers["Cache-Control"] = random.choice(["no-cache", "max-age=0"])
        headers["Pragma"] = "no-cache"

    return headers


if __name__ == "__main__":
    print("=== نمونه هدرهای تصادفی ===\n")
    for i in range(5):
        h = get_random_headers()
        print(f"--- درخواست {i+1} ---")
        for k, v in h.items():
            print(f"  {k}: {v}")
        print()

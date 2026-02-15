"""
تنظیمات مرکزی کراولر ترب پرو
"""
import os

# ── مسیرها ──
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CATEGORIES_FILE = os.path.join(BASE_DIR, "categories.txt")
DISCOVERED_KEYWORDS_FILE = os.path.join(DATA_DIR, "discovered_keywords.txt")
PROXY_WHITELIST_FILE = os.path.join(DATA_DIR, "proxy_whitelist.json")
PROXY_USED_FILE = os.path.join(DATA_DIR, "proxy_used.json")
PROXY_CONFIGS_FILE = os.path.join(DATA_DIR, "proxy_configs.txt")
CRAWL_STATE_FILE = os.path.join(DATA_DIR, "crawl_state.json")
XRAY_BIN = os.path.join(BASE_DIR, "xray", "xray")  # مسیر باینری xray

# ── آدرس‌های کانفیگ پروکسی ──
PROXY_CONFIG_URLS = [
    "https://raw.githubusercontent.com/ShatakVPN/ConfigForge-V2Ray/main/configs/all.txt",
    "https://raw.githubusercontent.com/miladtahanian/Config-Collector/main/mixed_iran.txt",
    "https://raw.githubusercontent.com/MrMohebi/xray-proxy-grabber-telegram/master/collected-proxies/row-url/all.txt",
    "https://manager.farsonline24.ir/",
]

# ── تنظیمات کراولر ──
MAX_PAGES = 40               # حداکثر صفحات برای هر کلمه
DELAY_SEARCH = (2, 5)        # تأخیر تصادفی بین صفحات (ثانیه)
DELAY_DETAILS = (1, 3)       # تأخیر تصادفی بین جزئیات محصول
DELAY_CONTACT = (0.5, 1.5)   # تأخیر تصادفی بین دریافت اطلاعات تماس
DELAY_BETWEEN_QUERIES = (30, 90)  # تأخیر بین کلمات مختلف
REQUEST_TIMEOUT = 20         # تایم‌اوت درخواست (ثانیه)
MAX_RETRIES = 3              # تعداد تلاش مجدد
FETCH_CONTACT_INFO = True    # دریافت اطلاعات تماس حضوری

# ── تنظیمات پروکسی ──
PROXY_REFRESH_INTERVAL = 1 * 3600    # هر ۱ ساعت آپدیت لیست (ثانیه)
PROXY_SWITCH_INTERVAL = 600          # هر ۱۰ دقیقه سویچ پروکسی (ثانیه)
PROXY_COOLDOWN = 24 * 3600           # ۲۴ ساعت فاصله بین استفاده مجدد
PROXY_TEST_TIMEOUT = 8               # تایم‌اوت تست پروکسی (ثانیه)
PROXY_TEST_URL = "https://www.gstatic.com/generate_204"
PROXY_MIN_SPEED = 500                # حداقل سرعت (کیلوبایت بر ثانیه)
PROXY_MAX_PING = 3000                # حداکثر پینگ (میلی‌ثانیه)
XRAY_SOCKS_PORT_START = 10800       # پورت شروع SOCKS5
XRAY_SOCKS_PORT_END = 13000         # پورت پایان SOCKS5
MAX_CONCURRENT_TESTS = 50            # حداکثر تست همزمان

# ── URL‌های ترب ──
TOROB_SEARCH_URL = "https://api.torob.com/v4/base-product/search/"

os.makedirs(DATA_DIR, exist_ok=True)
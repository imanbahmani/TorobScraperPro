"""
تنظیمات کراولر ترب
"""
import os

# ═══ مسیرها ═══
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

CATEGORIES_FILE = os.path.join(BASE_DIR, "categories.txt")
CRAWL_STATE_FILE = os.path.join(DATA_DIR, "crawl_state.json")
DISCOVERED_KEYWORDS_FILE = os.path.join(DATA_DIR, "discovered_keywords.txt")

# ═══ API ═══
TOROB_SEARCH_URL = "https://api.torob.com/v4/base-product/search/"
REQUEST_TIMEOUT = 15
MAX_PAGES = 200

# ═══ اطلاعات تماس ═══
FETCH_CONTACT_INFO = True

# ═══ تأخیرها (ثانیه) ═══
DELAY_SEARCH = (0.2, 0.5)         # بین صفحات
DELAY_DETAILS = (0.1, 0.3)        # بین جزئیات محصول
DELAY_CONTACT = (0.1, 0.3)        # بین دریافت اطلاعات تماس
DELAY_BETWEEN_QUERIES = (1, 3)    # بین کلمات مختلف

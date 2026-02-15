"""
🛒 کراولر حرفه‌ای ترب نسخه پرو
═══════════════════════════════════
- جستجوی تمام دسته‌بندی‌ها (تا ۴۰ صفحه)
- هدرهای تصادفی هر درخواست
- پروکسی Xray با روتیشن هوشمند
- ذخیره فوری بعد از هر کلمه (ضد کرش)
- کشف کلمات کلیدی جدید از نتایج
- قابلیت ادامه از نقطه توقف
"""

import os
import sys
import json
import time
import csv
import random
import signal
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as cfg
from user_agents import get_random_headers

# ── اختیاری: پروکسی ──
USE_PROXY = True
try:
    from proxy_manager import get_proxy_state, start_proxy_manager_thread, get_current_proxy
except ImportError:
    USE_PROXY = False
    print("⚠️ proxy_manager یافت نشد — بدون پروکسی اجرا میشه")

# ── وابستگی‌ها ──
try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:
    print("❌ نصب کنید: pip install requests")
    sys.exit(1)


# ═══════════════════════════════════════════
#  HTTP Session با Retry
# ═══════════════════════════════════════════

def create_session(proxy_url: str = None) -> requests.Session:
    """ساخت Session با retry و پروکسی اختیاری"""
    s = requests.Session()
    retry = Retry(total=cfg.MAX_RETRIES, backoff_factor=1,
                  status_forcelist=[429, 500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retry)
    s.mount("http://", adapter)
    s.mount("https://", adapter)
    if proxy_url:
        s.proxies = {"http": proxy_url, "https": proxy_url}
    return s


def api_get(session: requests.Session, url: str, params=None):
    """درخواست GET با هدر تصادفی"""
    headers = get_random_headers()
    try:
        resp = session.get(url, params=params, headers=headers, timeout=cfg.REQUEST_TIMEOUT)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.RequestException as e:
        return None


# ═══════════════════════════════════════════
#  مدیریت وضعیت (Resume)
# ═══════════════════════════════════════════

class CrawlState:
    """ذخیره و بازیابی وضعیت کراول برای ادامه بعد از توقف"""

    def __init__(self):
        self.completed_queries = set()
        self.current_query = None
        self.total_products = 0
        self.total_online = 0
        self.total_instore = 0
        self.total_contacts = 0
        self._load()

    def _load(self):
        try:
            if os.path.exists(cfg.CRAWL_STATE_FILE):
                with open(cfg.CRAWL_STATE_FILE, "r") as f:
                    data = json.load(f)
                    self.completed_queries = set(data.get("completed", []))
                    self.total_products = data.get("total_products", 0)
                    self.total_online = data.get("total_online", 0)
                    self.total_instore = data.get("total_instore", 0)
                    self.total_contacts = data.get("total_contacts", 0)
        except:
            pass

    def save(self):
        with open(cfg.CRAWL_STATE_FILE, "w") as f:
            json.dump({
                "completed": list(self.completed_queries),
                "current": self.current_query,
                "total_products": self.total_products,
                "total_online": self.total_online,
                "total_instore": self.total_instore,
                "total_contacts": self.total_contacts,
                "last_update": datetime.now().isoformat(),
            }, f, ensure_ascii=False, indent=2)

    def mark_done(self, query: str):
        self.completed_queries.add(query)
        self.save()

    def is_done(self, query: str) -> bool:
        return query in self.completed_queries


# ═══════════════════════════════════════════
#  ذخیره فوری CSV (Append Mode)
# ═══════════════════════════════════════════

class IncrementalSaver:
    """ذخیره فوری در CSV — بعد از هر محصول/فروشنده فوراً نوشته میشه"""

    def __init__(self, prefix: str = "torob_pro"):
        self.prefix = prefix
        self.files = {}
        self._init_files()

    def _init_files(self):
        """ساخت فایل‌ها با هدر (اگه وجود ندارن)"""
        specs = {
            "products": ["ردیف", "کلمه جستجو", "نام محصول", "قیمت", "فروشگاه", "لینک"],
            "online": ["کلمه جستجو", "نام محصول", "فروشگاه", "شناسه", "شهر",
                        "قیمت", "گارانتی", "امتیاز", "لینک خرید"],
            "instore": ["کلمه جستجو", "نام محصول", "فروشگاه", "شهر", "قیمت",
                         "تلفن", "تلفن ۲", "پیامرسان", "لینک پیامرسان",
                         "آدرس کامل", "عرض جغرافیایی", "طول جغرافیایی",
                         "ساعت کاری", "تصاویر"],
            "contacts": ["فروشگاه", "شناسه", "شهر", "تلفن", "تلفن ۲",
                          "پیامرسان", "لینک پیامرسان", "آدرس",
                          "عرض جغرافیایی", "طول جغرافیایی", "ساعت کاری", "تصاویر"],
        }
        for name, headers in specs.items():
            path = os.path.join(cfg.DATA_DIR, f"{self.prefix}_{name}.csv")
            self.files[name] = path
            if not os.path.exists(path):
                with open(path, "w", encoding="utf-8-sig", newline="") as f:
                    csv.writer(f).writerow(headers)

    def append(self, file_key: str, row: list):
        """اضافه کردن یک ردیف به CSV"""
        path = self.files[file_key]
        with open(path, "a", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerow(row)

    def append_many(self, file_key: str, rows: list):
        """اضافه کردن چند ردیف"""
        path = self.files[file_key]
        with open(path, "a", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            for row in rows:
                w.writerow(row)


# ═══════════════════════════════════════════
#  کشف کلمات کلیدی جدید
# ═══════════════════════════════════════════

class KeywordDiscoverer:
    """استخراج کلمات سرچ جدید از نام محصولات"""

    def __init__(self):
        self.discovered = set()
        self.existing = set()
        self._load()

    def _load(self):
        # بارگذاری دسته‌بندی‌های فعلی
        try:
            with open(cfg.CATEGORIES_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        self.existing.add(line)
        except:
            pass
        # بارگذاری کلمات کشف‌شده قبلی
        try:
            if os.path.exists(cfg.DISCOVERED_KEYWORDS_FILE):
                with open(cfg.DISCOVERED_KEYWORDS_FILE, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            self.discovered.add(line)
        except:
            pass

    def analyze(self, query: str, product_names: list):
        """تحلیل نام محصولات و استخراج کلمات جدید"""
        for name in product_names:
            # استخراج عبارات مفید
            candidates = self._extract_candidates(query, name)
            for c in candidates:
                if c not in self.existing and c not in self.discovered and len(c) > 3:
                    self.discovered.add(c)

    def _extract_candidates(self, query: str, name: str) -> list:
        """استخراج عبارات کاندید از نام محصول"""
        candidates = []
        name_lower = name.strip()

        # الگوی ۱: نام برند + مدل (مثل "آیفون ۱۴ پرو")
        import re
        # اعداد فارسی و لاتین
        models = re.findall(r'[\u0600-\u06FF]+\s+[\u06F0-\u06F9۰-۹0-9]+(?:\s*[\u0600-\u06FF]*)?', name_lower)
        candidates.extend(models)

        # الگوی ۲: نام انگلیسی محصول (مثل "iPhone 14 Pro Max")
        eng_models = re.findall(r'[A-Za-z]+\s+[A-Za-z0-9]+(?:\s+[A-Za-z0-9]+)?', name_lower)
        for m in eng_models:
            if len(m) > 5 and m.lower() != query.lower():
                candidates.append(m)

        # الگوی ۳: ترکیب برند فارسی (مثل "سامسونگ گلکسی")
        brand_patterns = re.findall(r'[\u0600-\u06FF]+\s+[\u0600-\u06FF]+', name_lower)
        for bp in brand_patterns:
            if len(bp) > 6 and bp != query:
                candidates.append(bp)

        return candidates

    def save(self):
        """ذخیره کلمات کشف‌شده"""
        with open(cfg.DISCOVERED_KEYWORDS_FILE, "w", encoding="utf-8") as f:
            f.write(f"# کلمات کلیدی کشف‌شده — {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"# تعداد: {len(self.discovered)}\n\n")
            for kw in sorted(self.discovered):
                f.write(kw + "\n")
        print(f"  💡 {len(self.discovered)} کلمه جدید کشف شد → {cfg.DISCOVERED_KEYWORDS_FILE}")


# ═══════════════════════════════════════════
#  کراولر اصلی
# ═══════════════════════════════════════════

def crawl_query(query: str, session: requests.Session, saver: IncrementalSaver,
                discoverer: KeywordDiscoverer, state: CrawlState,
                known_contacts: set, product_counter: list):
    """کراول یک کلمه جستجو — ذخیره فوری بعد از هر محصول"""

    print(f"\n{'='*60}")
    print(f"🔍 [{datetime.now().strftime('%H:%M')}] جستجوی: {query}")
    print(f"{'='*60}\n")

    state.current_query = query
    product_names = []

    for page in range(cfg.MAX_PAGES):
        print(f"  📄 صفحه {page + 1}/{cfg.MAX_PAGES}...")

        data = api_get(session, cfg.TOROB_SEARCH_URL, params={"q": query, "page": page})
        if not data:
            print(f"    ❌ خطا — تلاش مجدد...")
            time.sleep(3)
            data = api_get(session, cfg.TOROB_SEARCH_URL, params={"q": query, "page": page})
            if not data:
                print(f"    ❌ شکست — رد شدن")
                break

        if page == 0:
            total = data.get("count", 0)
            print(f"    📦 تعداد کل: {total}")
            if total == 0:
                break

        results = data.get("results", [])
        if not results:
            print(f"    📭 پایان نتایج")
            break

        print(f"    ✅ {len(results)} محصول")

        for product in results:
            product_counter[0] += 1
            num = product_counter[0]
            name_fa = product.get("name1", "")
            price = product.get("price", 0)
            shop_text = product.get("shop_text", "")
            web_url = product.get("web_client_absolute_url", "")
            more_info_url = product.get("more_info_url", "")

            product_names.append(name_fa)

            # ── ذخیره فوری محصول ──
            saver.append("products", [
                num, query, name_fa, price, shop_text,
                f"https://torob.com{web_url}" if web_url else ""
            ])
            state.total_products += 1

            if not more_info_url:
                continue

            # ── جزئیات محصول ──
            details = api_get(session, more_info_url)
            if not details:
                continue

            # ── فروشندگان اینترنتی ──
            online_info = details.get("products_info", {})
            online_sellers = online_info.get("result", []) if isinstance(online_info, dict) else []
            if online_sellers:
                rows = []
                for s in online_sellers:
                    rows.append([
                        query, name_fa, s.get("shop_name", "?"), s.get("shop_id", ""),
                        s.get("shop_name2", ""), s.get("price", 0),
                        s.get("name2", ""), s.get("shop_score", ""),
                        s.get("page_url", ""),
                    ])
                saver.append_many("online", rows)
                state.total_online += len(rows)

            # ── فروشندگان حضوری ──
            instore_info = details.get("products_in_store_info", {})
            instore_sellers = instore_info.get("result", []) if isinstance(instore_info, dict) else []
            if instore_sellers and cfg.FETCH_CONTACT_INFO:
                for s in instore_sellers:
                    s_name = s.get("shop_name", "?")
                    s_shop_id = s.get("shop_id", "")
                    s_city = s.get("shop_name2", "")
                    s_price = s.get("price", 0)
                    contact_url = s.get("page_url", "")

                    phone = phone2 = msg_phone = msg_type = msg_link = ""
                    addr_full = lat = lon = hours = images = ""

                    if contact_url:
                        contact = api_get(session, contact_url)
                        if contact:
                            phone = contact.get("phone", "") or ""
                            phone2 = contact.get("second_phone", "") or ""
                            msg_phone = contact.get("messenger_phone", "") or ""
                            msg_type = contact.get("messenger_type", "") or ""
                            msg_link = contact.get("messenger_link", "") or ""
                            addr_full = contact.get("address", "") or ""
                            hours = contact.get("working_hours_msg", "") or ""
                            images = ", ".join(contact.get("images", []))
                            coords = contact.get("coordinates", {})
                            if coords:
                                lat = coords.get("lat", "")
                                lon = coords.get("lon", "")

                        time.sleep(random.uniform(*cfg.DELAY_CONTACT))

                    # ذخیره فوری فروشنده حضوری
                    messenger_str = f"{msg_type}: {msg_phone}" if msg_phone else ""
                    saver.append("instore", [
                        query, name_fa, s_name, s_city, s_price,
                        phone, phone2, messenger_str, msg_link,
                        addr_full, lat, lon, hours, images,
                    ])
                    state.total_instore += 1

                    # ذخیره اطلاعات تماس یکتا
                    contact_key = f"{s_shop_id}_{phone}"
                    if contact_key not in known_contacts and phone:
                        known_contacts.add(contact_key)
                        saver.append("contacts", [
                            s_name, s_shop_id, s_city, phone, phone2,
                            messenger_str, msg_link, addr_full, lat, lon,
                            hours, images,
                        ])
                        state.total_contacts += 1

            time.sleep(random.uniform(*cfg.DELAY_DETAILS))

        # تأخیر بین صفحات
        delay = random.uniform(*cfg.DELAY_SEARCH)
        time.sleep(delay)

    # ── تحلیل کلمات جدید ──
    discoverer.analyze(query, product_names)

    # ── نشان‌گذاری تکمیل ──
    state.mark_done(query)
    print(f"\n  ✅ «{query}» تکمیل شد | محصولات: {state.total_products} | آنلاین: {state.total_online} | حضوری: {state.total_instore}")


# ═══════════════════════════════════════════
#  خواندن لیست دسته‌بندی‌ها
# ═══════════════════════════════════════════

def load_categories() -> list:
    """خواندن دسته‌بندی‌ها از فایل"""
    queries = []
    with open(cfg.CATEGORIES_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                queries.append(line)
    return queries


# ═══════════════════════════════════════════
#  اجرای اصلی
# ═══════════════════════════════════════════

def main():
    print("\n" + "═" * 60)
    print("  🛒  کراولر حرفه‌ای ترب — نسخه پرو")
    print("  🔒 با پروکسی Xray + هدر تصادفی + ذخیره فوری")
    print("═" * 60)

    # ── بارگذاری دسته‌بندی‌ها ──
    queries = load_categories()
    print(f"\n  📋 {len(queries)} دسته‌بندی بارگذاری شد")

    # ── بارگذاری وضعیت قبلی ──
    state = CrawlState()
    remaining = [q for q in queries if not state.is_done(q)]
    print(f"  ✅ {len(state.completed_queries)} تکمیل‌شده | ⏳ {len(remaining)} باقیمانده")

    if not remaining:
        print("\n  🎉 همه دسته‌بندی‌ها قبلاً کراول شدن!")
        return

    # ── شروع پروکسی (اختیاری) ──
    proxy_thread = None
    if USE_PROXY:
        try:
            proxy_thread = start_proxy_manager_thread()
            print("  🔒 مدیریت پروکسی شروع شد")
            time.sleep(5)  # صبر برای اولین پروکسی
        except Exception as e:
            print(f"  ⚠️ پروکسی شروع نشد: {e} — بدون پروکسی ادامه میدیم")

    # ── ساخت Session ──
    proxy_url = get_current_proxy() if USE_PROXY else None
    session = create_session(proxy_url)

    # ── ابزارها ──
    saver = IncrementalSaver()
    discoverer = KeywordDiscoverer()
    known_contacts = set()
    product_counter = [state.total_products]

    # ── سیگنال توقف ──
    running = [True]
    def signal_handler(sig, frame):
        print("\n\n  🛑 توقف درخواست شد... ذخیره وضعیت...")
        running[0] = False
        state.save()
        discoverer.save()
        if USE_PROXY:
            get_proxy_state().running = False
    signal.signal(signal.SIGINT, signal_handler)

    # ── لوپ اصلی ──
    print(f"\n  🚀 شروع کراول {len(remaining)} دسته‌بندی...\n")

    for i, query in enumerate(remaining):
        if not running[0]:
            break

        print(f"\n  ── [{i+1}/{len(remaining)}] ──")

        # بروزرسانی پروکسی Session
        if USE_PROXY:
            new_proxy = get_current_proxy()
            if new_proxy and new_proxy != proxy_url:
                proxy_url = new_proxy
                session = create_session(proxy_url)
                print(f"  🔄 پروکسی بروزرسانی شد")

        try:
            crawl_query(query, session, saver, discoverer, state, known_contacts, product_counter)
        except Exception as e:
            print(f"  ❌ خطا در «{query}»: {e}")
            state.save()

        # تأخیر بین کلمات
        if i < len(remaining) - 1 and running[0]:
            delay = random.uniform(*cfg.DELAY_BETWEEN_QUERIES)
            print(f"\n  ⏳ {delay:.0f} ثانیه تا کلمه بعدی...")
            time.sleep(delay)

    # ── ذخیره نهایی ──
    state.save()
    discoverer.save()

    print(f"\n{'='*60}")
    print(f"  📊 خلاصه نهایی")
    print(f"{'='*60}")
    print(f"  📦 محصولات: {state.total_products}")
    print(f"  🌐 فروشندگان اینترنتی: {state.total_online}")
    print(f"  🏬 فروشندگان حضوری: {state.total_instore}")
    print(f"  📞 اطلاعات تماس یکتا: {state.total_contacts}")
    print(f"  💡 کلمات جدید کشف‌شده: {len(discoverer.discovered)}")
    print(f"\n  📁 فایل‌ها در: {cfg.DATA_DIR}")
    print(f"\n  ✅ تمام!")


if __name__ == "__main__":
    main()

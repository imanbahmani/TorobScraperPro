"""
🛒 کراولر حرفه‌ای ترب — نسخه پرو v2.1
═══════════════════════════════════
- صبر تا پروکسی آماده بشه (poll)
- تا موفق نشه نمیره بعدی
- تشخیص بلاک ترب → بلک‌لیست + سویچ فوری
- هدرهای تصادفی هر درخواست
- ذخیره فوری بعد از هر محصول (ضد کرش)
- کشف کلمات کلیدی جدید از نتایج
- ادامه از نقطه توقف
"""

import os
import sys
import json
import time
import csv
import random
import signal
import re
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as cfg
from user_agents import get_random_headers

# ── پروکسی ──
USE_PROXY = True
try:
    from proxy_manager import (
        get_proxy_state, start_proxy_manager_thread,
        get_current_proxy, switch_proxy, TOROB_BLOCK_MARKERS
    )
except ImportError:
    USE_PROXY = False
    TOROB_BLOCK_MARKERS = ["آیا شما یک ربات هستید"]
    print("⚠️ proxy_manager یافت نشد — بدون پروکسی")

try:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry
except ImportError:
    print("❌ pip install requests")
    sys.exit(1)


# ═══════════════════════════════════════════
#  HTTP Session
# ═══════════════════════════════════════════

def create_session(proxy_url=None):
    s = requests.Session()
    retry = Retry(total=2, backoff_factor=0.5, status_forcelist=[500, 502, 503, 504])
    s.mount("http://", HTTPAdapter(max_retries=retry))
    s.mount("https://", HTTPAdapter(max_retries=retry))
    if proxy_url:
        s.proxies = {"http": proxy_url, "https": proxy_url}
    return s


def wait_for_proxy(timeout=300):
    """صبر تا پروکسی آماده بشه — poll هر ثانیه"""
    print("  ⏳ منتظر آماده شدن پروکسی...")
    for i in range(int(timeout)):
        proxy = get_current_proxy()
        if proxy:
            print(f"  ✅ پروکسی آماده: {proxy}")
            return proxy
        time.sleep(1)
    print("  ❌ پروکسی آماده نشد!")
    return None


def is_blocked(response):
    """تشخیص بلاک ترب"""
    if response is None:
        return False
    try:
        if response.status_code == 490:
            return True
        text = response.text[:500]
        if any(m in text for m in TOROB_BLOCK_MARKERS):
            return True
    except:
        pass
    return False


def handle_block(session_holder):
    """بلاک شدیم → بلک‌لیست + سویچ + session جدید"""
    if USE_PROXY:
        state = get_proxy_state()
        if state.current_config:
            state.mark_blocked(state.current_config["uri"])
        print("  🔄 سویچ پروکسی بعد از بلاک...")
        for attempt in range(3):
            if switch_proxy(state):
                new_proxy = get_current_proxy()
                session_holder[0] = create_session(new_proxy)
                time.sleep(2)
                return True
            time.sleep(5)
    return False


def api_get(session_holder, url, params=None, max_attempts=50):
    """درخواست GET — تا موفق نشه ادامه میده، پروکسی عوض میکنه"""
    for attempt in range(max_attempts):
        headers = get_random_headers()
        try:
            resp = session_holder[0].get(url, params=params, headers=headers, timeout=cfg.REQUEST_TIMEOUT)

            if is_blocked(resp):
                print(f"    🚫 بلاک ترب! (تلاش {attempt+1}) — سویچ پروکسی...")
                if handle_block(session_holder):
                    time.sleep(random.uniform(1, 3))
                    continue
                else:
                    print(f"    ⏳ صبر ۳۰ ثانیه برای پروکسی جدید...")
                    time.sleep(30)
                    if USE_PROXY:
                        new_proxy = get_current_proxy()
                        if new_proxy:
                            session_holder[0] = create_session(new_proxy)
                    continue

            resp.raise_for_status()
            return resp.json()

        except requests.exceptions.RequestException as e:
            print(f"    ⚠️ خطای اتصال (تلاش {attempt+1}) — سویچ...")
            if USE_PROXY:
                handle_block(session_holder)
            time.sleep(random.uniform(2, 5))
            continue
    print(f"    ❌ {max_attempts} تلاش شکست خورد!")
    return None


# ═══════════════════════════════════════════
#  مدیریت وضعیت (Resume)
# ═══════════════════════════════════════════

class CrawlState:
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
                    d = json.load(f)
                    self.completed_queries = set(d.get("completed", []))
                    self.total_products = d.get("total_products", 0)
                    self.total_online = d.get("total_online", 0)
                    self.total_instore = d.get("total_instore", 0)
                    self.total_contacts = d.get("total_contacts", 0)
        except:
            pass

    def save(self):
        with open(cfg.CRAWL_STATE_FILE, "w") as f:
            json.dump({"completed": list(self.completed_queries),
                "current": self.current_query,
                "total_products": self.total_products,
                "total_online": self.total_online,
                "total_instore": self.total_instore,
                "total_contacts": self.total_contacts,
                "last_update": datetime.now().isoformat()}, f, ensure_ascii=False, indent=2)

    def mark_done(self, q):
        self.completed_queries.add(q)
        self.save()

    def is_done(self, q):
        return q in self.completed_queries


# ═══════════════════════════════════════════
#  ذخیره فوری CSV
# ═══════════════════════════════════════════

class IncrementalSaver:
    def __init__(self, prefix="torob_pro"):
        self.prefix = prefix
        self.files = {}
        self._init_files()

    def _init_files(self):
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

    def append(self, key, row):
        with open(self.files[key], "a", encoding="utf-8-sig", newline="") as f:
            csv.writer(f).writerow(row)

    def append_many(self, key, rows):
        with open(self.files[key], "a", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            for r in rows:
                w.writerow(r)


# ═══════════════════════════════════════════
#  کشف کلمات کلیدی
# ═══════════════════════════════════════════

class KeywordDiscoverer:
    def __init__(self):
        self.discovered = set()
        self.existing = set()
        self._load()

    def _load(self):
        try:
            with open(cfg.CATEGORIES_FILE, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        self.existing.add(line)
        except: pass
        try:
            if os.path.exists(cfg.DISCOVERED_KEYWORDS_FILE):
                with open(cfg.DISCOVERED_KEYWORDS_FILE, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            self.discovered.add(line)
        except: pass

    def analyze(self, query, product_names):
        for name in product_names:
            models = re.findall(r'[\u0600-\u06FF]+\s+[\u06F0-\u06F9۰-۹0-9]+(?:\s*[\u0600-\u06FF]*)?', name)
            for m in models:
                if m not in self.existing and m not in self.discovered and len(m) > 3:
                    self.discovered.add(m)
            eng = re.findall(r'[A-Za-z]+\s+[A-Za-z0-9]+(?:\s+[A-Za-z0-9]+)?', name)
            for e in eng:
                if len(e) > 5 and e.lower() != query.lower():
                    self.discovered.add(e)

    def save(self):
        with open(cfg.DISCOVERED_KEYWORDS_FILE, "w", encoding="utf-8") as f:
            f.write(f"# کلمات کشف‌شده — {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
            f.write(f"# تعداد: {len(self.discovered)}\n\n")
            for kw in sorted(self.discovered):
                f.write(kw + "\n")
        print(f"  💡 {len(self.discovered)} کلمه جدید → {cfg.DISCOVERED_KEYWORDS_FILE}")


# ═══════════════════════════════════════════
#  کراول یک کلمه
# ═══════════════════════════════════════════

def crawl_query(query, session_holder, saver, discoverer, state, known_contacts, product_counter):
    print(f"\n{'='*60}")
    print(f"🔍 [{datetime.now().strftime('%H:%M')}] {query}")
    print(f"{'='*60}\n")

    state.current_query = query
    product_names = []
    query_products = 0

    for page in range(cfg.MAX_PAGES):
        print(f"  📄 صفحه {page+1}/{cfg.MAX_PAGES}...")

        data = api_get(session_holder, cfg.TOROB_SEARCH_URL, params={"q": query, "page": page})
        if not data:
            print(f"    ❌ شکست بعد از همه تلاش‌ها")
            break

        if page == 0:
            total = data.get("count", 0)
            print(f"    📦 مجموع: {total}")
            if total == 0:
                break

        results = data.get("results", [])
        if not results:
            print(f"    📭 پایان")
            break

        print(f"    ✅ {len(results)} محصول")

        for product in results:
            product_counter[0] += 1
            query_products += 1
            num = product_counter[0]
            name_fa = product.get("name1", "")
            price = product.get("price", 0)
            shop_text = product.get("shop_text", "")
            web_url = product.get("web_client_absolute_url", "")
            more_info_url = product.get("more_info_url", "")

            product_names.append(name_fa)

            saver.append("products", [
                num, query, name_fa, price, shop_text,
                f"https://torob.com{web_url}" if web_url else ""
            ])
            state.total_products += 1

            if not more_info_url:
                continue

            # ── جزئیات ──
            details = api_get(session_holder, more_info_url)
            if not details:
                continue

            # ── آنلاین ──
            online_info = details.get("products_info", {})
            online = online_info.get("result", []) if isinstance(online_info, dict) else []
            if online:
                rows = []
                for s in online:
                    rows.append([query, name_fa, s.get("shop_name","?"), s.get("shop_id",""),
                        s.get("shop_name2",""), s.get("price",0), s.get("name2",""),
                        s.get("shop_score",""), s.get("page_url","")])
                saver.append_many("online", rows)
                state.total_online += len(rows)

            # ── حضوری ──
            instore_info = details.get("products_in_store_info", {})
            instore = instore_info.get("result", []) if isinstance(instore_info, dict) else []
            if instore and cfg.FETCH_CONTACT_INFO:
                for s in instore:
                    s_name = s.get("shop_name", "?")
                    s_id = s.get("shop_id", "")
                    s_city = s.get("shop_name2", "")
                    s_price = s.get("price", 0)
                    contact_url = s.get("page_url", "")

                    phone = phone2 = msg_phone = msg_type = msg_link = ""
                    addr = lat = lon = hours = images = ""

                    if contact_url:
                        contact = api_get(session_holder, contact_url)
                        if contact:
                            phone = contact.get("phone","") or ""
                            phone2 = contact.get("second_phone","") or ""
                            msg_phone = contact.get("messenger_phone","") or ""
                            msg_type = contact.get("messenger_type","") or ""
                            msg_link = contact.get("messenger_link","") or ""
                            addr = contact.get("address","") or ""
                            hours = contact.get("working_hours_msg","") or ""
                            images = ", ".join(contact.get("images", []))
                            coords = contact.get("coordinates", {})
                            if coords:
                                lat = coords.get("lat","")
                                lon = coords.get("lon","")
                        time.sleep(random.uniform(*cfg.DELAY_CONTACT))

                    messenger = f"{msg_type}: {msg_phone}" if msg_phone else ""
                    saver.append("instore", [query, name_fa, s_name, s_city, s_price,
                        phone, phone2, messenger, msg_link, addr, lat, lon, hours, images])
                    state.total_instore += 1

                    ckey = f"{s_id}_{phone}"
                    if ckey not in known_contacts and phone:
                        known_contacts.add(ckey)
                        saver.append("contacts", [s_name, s_id, s_city, phone, phone2,
                            messenger, msg_link, addr, lat, lon, hours, images])
                        state.total_contacts += 1

            time.sleep(random.uniform(*cfg.DELAY_DETAILS))

        time.sleep(random.uniform(*cfg.DELAY_SEARCH))

    discoverer.analyze(query, product_names)
    state.mark_done(query)
    print(f"\n  ✅ «{query}» | {query_products} محصول | جمع: {state.total_products} محصول | {state.total_online} آنلاین | {state.total_instore} حضوری")


# ═══════════════════════════════════════════
#  بارگذاری دسته‌بندی‌ها
# ═══════════════════════════════════════════

def load_categories():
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
    print(f"\n{'═'*60}")
    print(f"  🛒  کراولر حرفه‌ای ترب — v2.1")
    print(f"  🔒 پروکسی + بلک‌لیست + هدر تصادفی + ذخیره فوری")
    print(f"{'═'*60}")

    queries = load_categories()
    print(f"\n  📋 {len(queries)} دسته‌بندی")

    state = CrawlState()
    remaining = [q for q in queries if not state.is_done(q)]
    print(f"  ✅ {len(state.completed_queries)} تکمیل | ⏳ {len(remaining)} باقیمانده")

    if not remaining:
        print("\n  🎉 همه تکمیل شدن!")
        return

    # ── پروکسی ──
    proxy_url = None
    if USE_PROXY:
        print("\n  🔒 شروع مدیریت پروکسی...")
        start_proxy_manager_thread()
        proxy_url = wait_for_proxy(timeout=300)
        if not proxy_url:
            print("  ❌ بدون پروکسی نمیشه ادامه داد (ترب بلاک کرده)")
            return

    session_holder = [create_session(proxy_url)]
    saver = IncrementalSaver()
    discoverer = KeywordDiscoverer()
    known_contacts = set()
    product_counter = [state.total_products]

    running = [True]
    def sig_handler(sig, frame):
        print("\n\n  🛑 توقف...")
        running[0] = False
        state.save()
        discoverer.save()
        if USE_PROXY:
            get_proxy_state().running = False
        sys.exit(0)
    signal.signal(signal.SIGINT, sig_handler)

    print(f"\n  🚀 شروع {len(remaining)} دسته‌بندی...\n")

    for i, query in enumerate(remaining):
        if not running[0]:
            break

        print(f"\n  ── [{i+1}/{len(remaining)}] ──")

        # بروزرسانی پروکسی
        if USE_PROXY:
            new_proxy = get_current_proxy()
            if new_proxy and new_proxy != proxy_url:
                proxy_url = new_proxy
                session_holder[0] = create_session(proxy_url)

        try:
            crawl_query(query, session_holder, saver, discoverer, state, known_contacts, product_counter)
        except Exception as e:
            print(f"  ❌ خطا: {e}")
            state.save()

        if i < len(remaining) - 1 and running[0]:
            delay = random.uniform(*cfg.DELAY_BETWEEN_QUERIES)
            print(f"\n  ⏳ {delay:.0f}s...")
            time.sleep(delay)

    state.save()
    discoverer.save()

    print(f"\n{'═'*60}")
    print(f"  📊 خلاصه")
    print(f"{'═'*60}")
    print(f"  📦 محصولات: {state.total_products}")
    print(f"  🌐 آنلاین: {state.total_online}")
    print(f"  🏬 حضوری: {state.total_instore}")
    print(f"  📞 تماس: {state.total_contacts}")
    print(f"  💡 کلمات جدید: {len(discoverer.discovered)}")
    print(f"  📁 {cfg.DATA_DIR}")


if __name__ == "__main__":
    main()
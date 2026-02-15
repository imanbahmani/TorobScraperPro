"""
🔍 Iranian Map API Discovery & Analysis Tool
================================================
این اسکریپت رو روی سیستم خودت اجرا کن.
سایت‌های بلد و نشان رو باز میکنه، سرچ انجام میده،
تمام API های داخلی رو پیدا میکنه و تحلیل میکنه.

نصب:
    pip install playwright
    playwright install chromium

اجرا:
    python map_api_discovery.py                              # هر دو سایت
    python map_api_discovery.py --site balad                 # فقط بلد
    python map_api_discovery.py --site neshan                # فقط نشان
    python map_api_discovery.py --query "رستوران شیراز"     # سرچ دلخواه
    python map_api_discovery.py --headed                     # با نمایش مرورگر (دیباگ)
"""

import json
import time
import sys
import argparse
from datetime import datetime
from urllib.parse import urlparse, parse_qs, unquote, urlencode
from dataclasses import dataclass, field
from typing import Optional
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright, Page, Request, Response
except ImportError:
    print("❌ لطفاً playwright نصب کن:")
    print("   pip install playwright")
    print("   playwright install chromium")
    sys.exit(1)


# =============================================
# Data Models
# =============================================

@dataclass
class CapturedAPI:
    url: str
    method: str
    path: str
    base_url: str
    query_params: dict
    request_headers: dict
    post_data: Optional[str]
    response_status: int
    response_headers: dict
    response_body: Optional[str]
    content_type: str
    body_size: int
    resource_type: str
    category: str
    timestamp: str
    trigger: str  # چه عملی باعث این ریکوئست شد


# =============================================
# Core Discovery Engine
# =============================================

class MapAPIDiscovery:
    
    SKIP_PATTERNS = [
        '.js', '.css', '.png', '.jpg', '.jpeg', '.gif', '.svg', '.ico',
        '.woff', '.woff2', '.ttf', '.eot', '.map', '.webp', '.avif',
        'google-analytics', 'googletagmanager', 'gtag/', 'ga.js',
        'sentry.io', 'hotjar', 'clarity.ms', 'doubleclick',
        'facebook.net', 'connect.facebook', 'adservice',
        '/sw.js', 'manifest.json', 'favicon', 'robots.txt',
    ]
    
    API_INDICATORS = [
        '/api/', '/v1/', '/v2/', '/v3/', '/v4/',
        '/search', '/suggest', '/autocomplete', '/complete',
        '/geocode', '/reverse', '/place', '/places',
        '/direction', '/route', '/routing',
        '/poi', '/branch', '/category', '/categories',
        '/config', '/init', '/setting',
        'graphql',
    ]
    
    def __init__(self, site_name: str, site_url: str):
        self.site_name = site_name
        self.site_url = site_url
        self.captured_apis: list[CapturedAPI] = []
        self.all_requests: list[dict] = []
        self.current_trigger = "page_load"
        self._pending_requests: dict[str, dict] = {}
    
    def _should_skip(self, url: str) -> bool:
        url_lower = url.lower()
        return any(p in url_lower for p in self.SKIP_PATTERNS)
    
    def _is_likely_api(self, url: str, resource_type: str, content_type: str) -> bool:
        if self._should_skip(url):
            return False
        
        url_lower = url.lower()
        
        # XHR/Fetch = likely API
        if resource_type in ('xhr', 'fetch'):
            return True
        
        # URL contains API patterns
        if any(p in url_lower for p in self.API_INDICATORS):
            return True
        
        # JSON response
        if 'json' in (content_type or '').lower():
            return True
        
        return False
    
    def _categorize(self, url: str) -> str:
        url_lower = url.lower()
        checks = [
            (['search', 'query', 'find', 'q='], "🔍 search"),
            (['suggest', 'autocomplete', 'complete', 'typeahead'], "💡 suggest"),
            (['geocode', 'reverse', 'address'], "📍 geocode"),
            (['place', 'poi', 'branch', 'venue', 'business', 'detail'], "🏪 place"),
            (['categor', 'type', 'tag'], "🏷️ category"),
            (['direction', 'route', 'navigate', 'path'], "🗺️ routing"),
            (['tile', 'raster', 'vector', 'pbf', 'mvt'], "🗾 tile"),
            (['config', 'setting', 'init', 'bootstrap'], "⚙️ config"),
            (['auth', 'token', 'login', 'session'], "🔑 auth"),
            (['track', 'log', 'event', 'metric', 'analytic'], "📊 analytics"),
            (['image', 'photo', 'media', 'upload'], "🖼️ media"),
        ]
        for keywords, cat in checks:
            if any(k in url_lower for k in keywords):
                return cat
        return "❓ other"
    
    def on_request(self, request: Request):
        """ضبط ریکوئست"""
        req_info = {
            'url': request.url,
            'method': request.method,
            'headers': dict(request.headers) if request.headers else {},
            'post_data': request.post_data,
            'resource_type': request.resource_type,
            'trigger': self.current_trigger,
            'timestamp': datetime.now().isoformat(),
        }
        self._pending_requests[request.url] = req_info
        self.all_requests.append(req_info)
    
    def on_response(self, response: Response):
        """ضبط و تحلیل ریسپانس"""
        url = response.url
        content_type = response.headers.get('content-type', '')
        
        req_info = self._pending_requests.get(url, {})
        resource_type = req_info.get('resource_type', '')
        
        if not self._is_likely_api(url, resource_type, content_type):
            return
        
        # خواندن body
        body = None
        body_size = 0
        try:
            if 'json' in content_type.lower() or 'text' in content_type.lower():
                body = response.text()
                body_size = len(body.encode('utf-8')) if body else 0
        except:
            pass
        
        parsed = urlparse(url)
        
        api = CapturedAPI(
            url=url,
            method=req_info.get('method', 'GET'),
            path=parsed.path,
            base_url=f"{parsed.scheme}://{parsed.netloc}",
            query_params={k: v[0] if len(v) == 1 else v 
                         for k, v in parse_qs(parsed.query).items()},
            request_headers=req_info.get('headers', {}),
            post_data=req_info.get('post_data'),
            response_status=response.status,
            response_headers=dict(response.headers) if response.headers else {},
            response_body=body[:5000] if body else None,
            content_type=content_type,
            body_size=body_size,
            resource_type=resource_type,
            category=self._categorize(url),
            timestamp=req_info.get('timestamp', ''),
            trigger=req_info.get('trigger', 'unknown'),
        )
        self.captured_apis.append(api)
    
    def set_trigger(self, trigger: str):
        self.current_trigger = trigger


# =============================================
# Site-Specific Crawlers
# =============================================

def find_search_input(page: Page) -> Optional[object]:
    """پیدا کردن باکس سرچ"""
    selectors = [
        'input[type="search"]',
        'input[placeholder*="جستجو"]',
        'input[placeholder*="جست"]',
        'input[placeholder*="search"]',
        'input[placeholder*="Search"]',
        'input[class*="search"]',
        'input[class*="Search"]',
        'input[id*="search"]',
        '#search-input',
        '#searchInput',
        '[data-testid*="search"] input',
        '[role="searchbox"]',
        '[role="combobox"]',
        'input[type="text"]',
    ]
    
    for sel in selectors:
        try:
            el = page.wait_for_selector(sel, timeout=2000)
            if el and el.is_visible():
                return el
        except:
            continue
    
    # تلاش با کلیک روی دکمه/آیکن سرچ
    click_selectors = [
        'button[class*="search"]',
        '[class*="search-icon"]',
        '[class*="search-btn"]',
        'svg[class*="search"]',
        '[aria-label*="جستجو"]',
        '[aria-label*="search"]',
    ]
    
    for sel in click_selectors:
        try:
            btn = page.wait_for_selector(sel, timeout=1500)
            if btn and btn.is_visible():
                btn.click()
                time.sleep(1)
                # دوباره سرچ کن
                for input_sel in selectors[:8]:
                    try:
                        el = page.wait_for_selector(input_sel, timeout=1500)
                        if el and el.is_visible():
                            return el
                    except:
                        continue
        except:
            continue
    
    return None


def type_slowly(element, text: str, delay: float = 0.15):
    """تایپ آهسته برای trigger کردن suggest/autocomplete"""
    element.fill("")
    time.sleep(0.2)
    for char in text:
        element.type(char, delay=int(delay * 1000))
        time.sleep(delay)


def crawl_balad(playwright, search_terms: list[str], headed: bool = False) -> MapAPIDiscovery:
    """کشف API های بلد"""
    discovery = MapAPIDiscovery("بلد (balad.ir)", "https://balad.ir")
    
    print(f"\n{'=' * 70}")
    print(f"  🗺️  بلد (balad.ir) - شروع کشف API")
    print(f"{'=' * 70}")
    
    browser = playwright.chromium.launch(
        headless=not headed,
        args=['--lang=fa-IR']
    )
    context = browser.new_context(
        viewport={"width": 1366, "height": 768},
        locale="fa-IR",
        timezone_id="Asia/Tehran",
        geolocation={"latitude": 29.5918, "longitude": 52.5837},  # شیراز
        permissions=["geolocation"],
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    )
    
    page = context.new_page()
    page.on("request", discovery.on_request)
    page.on("response", discovery.on_response)
    
    # --- مرحله 1: بارگذاری صفحه اصلی ---
    print("\n  [1/5] 📡 بارگذاری صفحه اصلی...")
    discovery.set_trigger("page_load")
    try:
        page.goto("https://balad.ir/", timeout=30000, wait_until="networkidle")
        time.sleep(3)
        print(f"        ✅ {len(discovery.captured_apis)} API کشف شد")
    except Exception as e:
        print(f"        ⚠️ {e}")
        try:
            time.sleep(5)
        except:
            pass
    
    # --- مرحله 2: بارگذاری صفحه نقشه با مختصات ---
    print("\n  [2/5] 📍 بارگذاری نقشه شیراز...")
    discovery.set_trigger("map_navigate_shiraz")
    try:
        page.goto("https://balad.ir/#11/29.5918/52.5837", timeout=20000, wait_until="networkidle")
        time.sleep(3)
        print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
    except:
        pass
    
    # --- مرحله 3: سرچ ---
    for i, term in enumerate(search_terms):
        print(f"\n  [3/5] 🔍 سرچ {i+1}/{len(search_terms)}: «{term}»")
        discovery.set_trigger(f"search:{term}")
        
        search_input = find_search_input(page)
        
        if search_input:
            print(f"        ✅ باکس سرچ پیدا شد")
            
            # تایپ آهسته (suggest)
            type_slowly(search_input, term)
            time.sleep(2)
            
            # اینتر
            discovery.set_trigger(f"search_submit:{term}")
            search_input.press("Enter")
            time.sleep(3)
            
            # اسکرول برای لود بیشتر
            try:
                page.mouse.wheel(0, 500)
                time.sleep(1)
            except:
                pass
            
            print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
        else:
            print(f"        🔄 باکس سرچ پیدا نشد - تلاش با URL مستقیم")
            try:
                encoded_term = term.replace(' ', '+')
                page.goto(f"https://balad.ir/search?query={encoded_term}", 
                         timeout=15000, wait_until="networkidle")
                time.sleep(3)
                print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
            except:
                pass
    
    # --- مرحله 4: صفحه مکان خاص ---
    print(f"\n  [4/5] 🏪 بارگذاری صفحه مکان خاص (افق کوروش شیراز)...")
    discovery.set_trigger("place_page:ofogh_koorosh")
    try:
        page.goto("https://balad.ir/branch/shiraz-ofogh-koorosh", 
                  timeout=15000, wait_until="networkidle")
        time.sleep(3)
        print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
    except:
        pass
    
    # --- مرحله 5: دسته‌بندی‌ها ---
    print(f"\n  [5/5] 🏷️ بررسی دسته‌بندی‌ها...")
    discovery.set_trigger("category_browse")
    try:
        # کلیک روی دسته‌بندی‌ها اگه وجود داره
        cat_selectors = [
            '[class*="category"]',
            '[class*="chip"]',
            '[class*="filter"]',
        ]
        for sel in cat_selectors:
            try:
                els = page.query_selector_all(sel)
                if els and len(els) > 0:
                    els[0].click()
                    time.sleep(2)
                    break
            except:
                continue
        print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
    except:
        pass
    
    browser.close()
    return discovery


def crawl_neshan(playwright, search_terms: list[str], headed: bool = False) -> MapAPIDiscovery:
    """کشف API های نشان"""
    discovery = MapAPIDiscovery("نشان (neshan.org)", "https://neshan.org")
    
    print(f"\n{'=' * 70}")
    print(f"  🗺️  نشان (neshan.org) - شروع کشف API")
    print(f"{'=' * 70}")
    
    browser = playwright.chromium.launch(
        headless=not headed,
        args=['--lang=fa-IR']
    )
    context = browser.new_context(
        viewport={"width": 1366, "height": 768},
        locale="fa-IR",
        timezone_id="Asia/Tehran",
        geolocation={"latitude": 29.5918, "longitude": 52.5837},
        permissions=["geolocation"],
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    )
    
    page = context.new_page()
    page.on("request", discovery.on_request)
    page.on("response", discovery.on_response)
    
    # --- صفحه اصلی ---
    print("\n  [1/4] 📡 بارگذاری صفحه نقشه...")
    discovery.set_trigger("page_load")
    try:
        page.goto("https://neshan.org/maps/", timeout=30000, wait_until="networkidle")
        time.sleep(3)
        print(f"        ✅ {len(discovery.captured_apis)} API کشف شد")
    except Exception as e:
        print(f"        ⚠️ {e}")
        try:
            time.sleep(5)
        except:
            pass
    
    # --- سرچ ---
    for i, term in enumerate(search_terms):
        print(f"\n  [2/4] 🔍 سرچ {i+1}/{len(search_terms)}: «{term}»")
        discovery.set_trigger(f"search:{term}")
        
        search_input = find_search_input(page)
        
        if search_input:
            print(f"        ✅ باکس سرچ پیدا شد")
            type_slowly(search_input, term)
            time.sleep(2)
            
            discovery.set_trigger(f"search_submit:{term}")
            search_input.press("Enter")
            time.sleep(3)
            
            print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
        else:
            print(f"        🔄 تلاش با URL...")
            try:
                page.goto(f"https://neshan.org/maps/@29.5918,52.5837,12z", 
                         timeout=15000, wait_until="networkidle")
                time.sleep(3)
            except:
                pass
    
    # --- صفحه دسته‌بندی ---
    print(f"\n  [3/4] 🏷️ صفحه دسته‌بندی شیراز...")
    discovery.set_trigger("category:department-stores")
    try:
        page.goto("https://neshan.org/maps/places/shiraz/department-stores", 
                  timeout=15000, wait_until="networkidle")
        time.sleep(3)
        print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
    except:
        pass
    
    # --- صفحه دسته‌بندی دیگه ---
    print(f"\n  [4/4] 🏷️ صفحه رستوران‌ها...")
    discovery.set_trigger("category:restaurants")
    try:
        page.goto("https://neshan.org/maps/places/shiraz/restaurants", 
                  timeout=15000, wait_until="networkidle")
        time.sleep(3)
        print(f"        ✅ {len(discovery.captured_apis)} API (تجمعی)")
    except:
        pass
    
    browser.close()
    return discovery


# =============================================
# Analysis Engine
# =============================================

def deduplicate(apis: list[CapturedAPI]) -> list[CapturedAPI]:
    """حذف تکراری‌ها - فقط بر اساس path نگه‌دار"""
    seen = {}
    for api in apis:
        # کلید: method + base_url + path
        key = f"{api.method}:{api.base_url}{api.path}"
        if key not in seen:
            seen[key] = api
        else:
            # نسخه با بیشترین اطلاعات رو نگه دار
            if (api.response_body and len(api.response_body or '') > len(seen[key].response_body or '')):
                seen[key] = api
    return list(seen.values())


def generate_curl(api: CapturedAPI) -> str:
    """تولید cURL command"""
    full_url = api.url
    parts = [f"curl '{full_url}'"]
    
    # هدرهای مهم
    important = ['api-key', 'x-api-key', 'authorization', 'cookie', 
                 'x-requested-with', 'x-csrf-token', 'accept']
    for h in important:
        val = api.request_headers.get(h, api.request_headers.get(h.title(), ''))
        if val:
            parts.append(f"  -H '{h}: {val}'")
    
    # Referer و Origin
    for h in ['referer', 'origin']:
        val = api.request_headers.get(h, '')
        if val:
            parts.append(f"  -H '{h}: {val}'")
    
    if api.method == 'POST':
        parts[0] = parts[0].replace("curl", "curl -X POST")
        if api.post_data:
            parts.append(f"  -d '{api.post_data}'")
    
    return " \\\n".join(parts)


def generate_python(api: CapturedAPI, func_name: str) -> str:
    """تولید کد پایتون آماده اجرا"""
    parsed = urlparse(api.url)
    base = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
    
    # هدرهای مهم
    headers = {}
    for h in ['api-key', 'x-api-key', 'authorization', 'cookie',
              'x-requested-with', 'accept', 'referer', 'origin']:
        val = api.request_headers.get(h, api.request_headers.get(h.title(), ''))
        if val:
            headers[h] = val
    
    if not headers.get('accept'):
        headers['accept'] = 'application/json'
    
    params_str = json.dumps(api.query_params, ensure_ascii=False, indent=8)
    headers_str = json.dumps(headers, ensure_ascii=False, indent=8)
    
    code = f'''def {func_name}(**kwargs):
    """
    {api.category}
    Base: {base}
    Trigger: {api.trigger}
    """
    import requests
    
    url = "{base}"
    params = {params_str}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {headers_str}
    
    response = requests.{"post" if api.method == "POST" else "get"}(url, {"json=kwargs, " if api.method == "POST" else ""}params=params, headers=headers)
    response.raise_for_status()
    return response.json()
'''
    return code


def build_report(discovery: MapAPIDiscovery) -> dict:
    """تحلیل و ساخت گزارش"""
    
    unique_apis = deduplicate(discovery.captured_apis)
    
    # فیلتر analytics و tiles
    important_apis = [a for a in unique_apis if a.category not in ('📊 analytics', '🗾 tile')]
    all_apis = unique_apis
    
    print(f"\n\n{'=' * 70}")
    print(f"  📊 گزارش: {discovery.site_name}")
    print(f"{'=' * 70}")
    
    print(f"\n  📈 آمار:")
    print(f"     کل ریکوئست‌ها:        {len(discovery.all_requests)}")
    print(f"     API Endpoints:        {len(discovery.captured_apis)}")
    print(f"     Endpoints یکتا:       {len(unique_apis)}")
    print(f"     Endpoints مهم:        {len(important_apis)}")
    
    # دسته‌بندی
    cats = {}
    for api in all_apis:
        cats.setdefault(api.category, []).append(api)
    
    print(f"\n  📂 دسته‌بندی:")
    for cat in sorted(cats.keys()):
        print(f"     {cat}: {len(cats[cat])}")
    
    # دامنه‌ها
    domains = set()
    for api in all_apis:
        domains.add(urlparse(api.url).netloc)
    
    print(f"\n  🌐 دامنه‌های API:")
    for d in sorted(domains):
        print(f"     • {d}")
    
    # جزئیات مهم
    report = {
        "site": discovery.site_name,
        "url": discovery.site_url,
        "timestamp": datetime.now().isoformat(),
        "stats": {
            "total_requests": len(discovery.all_requests),
            "api_endpoints": len(unique_apis),
            "important_endpoints": len(important_apis),
        },
        "domains": sorted(list(domains)),
        "endpoints": [],
    }
    
    print(f"\n  {'─' * 66}")
    print(f"  🔗 جزئیات API ها (مهم‌ترین‌ها):")
    print(f"  {'─' * 66}")
    
    for i, api in enumerate(important_apis, 1):
        print(f"\n  ┌─ [{i}] {api.category}")
        print(f"  │  URL:     {api.base_url}{api.path}")
        print(f"  │  Method:  {api.method}")
        print(f"  │  Status:  {api.response_status}")
        print(f"  │  Trigger: {api.trigger}")
        
        if api.query_params:
            print(f"  │  Params:")
            for k, v in api.query_params.items():
                print(f"  │    {k} = {v}")
        
        if api.post_data:
            print(f"  │  Body:    {api.post_data[:200]}")
        
        # ساختار JSON
        if api.response_body:
            try:
                body = json.loads(api.response_body)
                if isinstance(body, dict):
                    print(f"  │  Response keys: {list(body.keys())[:12]}")
                    
                    for dk in ['items', 'results', 'data', 'places', 'list', 'features']:
                        if dk in body and isinstance(body[dk], list) and len(body[dk]) > 0:
                            print(f"  │  📦 {dk}: {len(body[dk])} items")
                            first = body[dk][0]
                            if isinstance(first, dict):
                                print(f"  │  📋 Item keys: {list(first.keys())[:10]}")
                                # نام اولین نتیجه
                                for nk in ['title', 'name', 'label', 'display_name']:
                                    if nk in first:
                                        print(f"  │  📍 First: {first[nk]}")
                                        break
                            break
                    
                    for ck in ['count', 'total', 'totalCount']:
                        if ck in body:
                            print(f"  │  Count: {body[ck]}")
                            break
                            
            except:
                pass
        
        curl = generate_curl(api)
        print(f"  │")
        print(f"  │  📋 cURL:")
        for line in curl.split('\n'):
            print(f"  │    {line}")
        
        func_name = f"api_{i}_{api.category.split()[-1].replace('/', '_')}"
        func_name = ''.join(c if c.isalnum() or c == '_' else '' for c in func_name)
        python_code = generate_python(api, func_name)
        
        print(f"  └─")
        
        report["endpoints"].append({
            "index": i,
            "url": api.url,
            "base_url": api.base_url,
            "path": api.path,
            "method": api.method,
            "category": api.category,
            "trigger": api.trigger,
            "params": api.query_params,
            "status": api.response_status,
            "content_type": api.content_type,
            "response_preview": api.response_body[:1000] if api.response_body else None,
            "curl": curl,
            "python_code": python_code,
        })
    
    # اضافه کردن analytics و tiles هم (ولی فقط خلاصه)
    other_apis = [a for a in unique_apis if a.category in ('📊 analytics', '🗾 tile')]
    if other_apis:
        print(f"\n  ℹ️  {len(other_apis)} endpoint دیگه (analytics/tiles) — جزئیات در فایل JSON")
    
    return report


# =============================================
# File Output
# =============================================

def save_outputs(reports: list[dict], output_dir: str = "."):
    """ذخیره فایل‌های خروجی"""
    output = Path(output_dir)
    output.mkdir(exist_ok=True)
    
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # 1. JSON کامل
    json_path = output / f"api_report_{ts}.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(reports, f, ensure_ascii=False, indent=2)
    
    # 2. Python SDK آماده
    py_path = output / f"map_apis_{ts}.py"
    py_code = '"""'
    py_code += f'\n🔍 API های کشف شده - {datetime.now().strftime("%Y-%m-%d %H:%M")}'
    py_code += '\n\nاین فایل شامل توابع آماده استفاده از API های کشف شده هست.'
    py_code += '\n"""\n\nimport requests\nimport json\n\n'
    
    for report in reports:
        site = report['site']
        py_code += f"\n# {'=' * 60}\n# {site}\n# {'=' * 60}\n\n"
        
        for ep in report['endpoints']:
            if ep.get('python_code'):
                py_code += ep['python_code'] + "\n\n"
    
    py_code += '\n# =============================================\n'
    py_code += '# نمونه استفاده\n'
    py_code += '# =============================================\n\n'
    py_code += 'if __name__ == "__main__":\n'
    py_code += '    print("توابع موجود:")\n'
    py_code += '    import inspect\n'
    py_code += '    for name, obj in inspect.getmembers(sys.modules[__name__]):\n'
    py_code += '        if inspect.isfunction(obj) and name.startswith("api_"):\n'
    py_code += '            print(f"  • {name}: {obj.__doc__}")\n'
    
    with open(py_path, 'w', encoding='utf-8') as f:
        f.write(py_code)
    
    # 3. Markdown گزارش
    md_path = output / f"api_report_{ts}.md"
    md = f"# 🔍 گزارش کشف API نقشه‌های ایرانی\n\n"
    md += f"**تاریخ:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n---\n\n"
    
    for report in reports:
        md += f"## {report['site']}\n\n"
        md += f"| آمار | مقدار |\n|---|---|\n"
        for k, v in report['stats'].items():
            md += f"| {k} | {v} |\n"
        md += f"\n**دامنه‌ها:** {', '.join(report['domains'])}\n\n"
        
        for ep in report['endpoints']:
            md += f"### {ep['index']}. {ep['category']}\n\n"
            md += f"- **URL:** `{ep['url']}`\n"
            md += f"- **Method:** `{ep['method']}`\n"
            md += f"- **Trigger:** {ep['trigger']}\n"
            if ep['params']:
                md += f"- **پارامترها:** `{json.dumps(ep['params'], ensure_ascii=False)}`\n"
            md += f"\n```bash\n{ep['curl']}\n```\n\n"
            md += f"```python\n{ep['python_code']}\n```\n\n---\n\n"
    
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md)
    
    # 4. cURL collection
    curl_path = output / f"curls_{ts}.sh"
    curl_content = f"#!/bin/bash\n# API cURL Commands - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
    for report in reports:
        curl_content += f"\n# {'=' * 50}\n# {report['site']}\n# {'=' * 50}\n\n"
        for ep in report['endpoints']:
            curl_content += f"# {ep['category']}\n{ep['curl']}\n\n"
    
    with open(curl_path, 'w', encoding='utf-8') as f:
        f.write(curl_content)
    
    return {
        'json': str(json_path),
        'python': str(py_path),
        'markdown': str(md_path),
        'curl': str(curl_path),
    }


# =============================================
# Main
# =============================================

def main():
    parser = argparse.ArgumentParser(
        description="🔍 ابزار کشف API نقشه‌های ایرانی (بلد و نشان)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
مثال‌ها:
  python map_api_discovery.py                               # هر دو سایت
  python map_api_discovery.py --site balad                  # فقط بلد
  python map_api_discovery.py --site neshan                 # فقط نشان
  python map_api_discovery.py --query "رستوران" "هتل"      # سرچ دلخواه
  python map_api_discovery.py --headed                      # نمایش مرورگر
  python map_api_discovery.py --output ./results            # مسیر خروجی
        """
    )
    parser.add_argument("--site", choices=["balad", "neshan", "both"], default="both")
    parser.add_argument("--query", nargs="+", 
                       default=["فروشگاه زنجیره ای شیراز", "افق کوروش"])
    parser.add_argument("--headed", action="store_true",
                       help="مرورگر رو نمایش بده (برای دیباگ)")
    parser.add_argument("--output", default="./api_discovery_output",
                       help="مسیر ذخیره خروجی")
    args = parser.parse_args()
    
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║   🔍  Iranian Map API Discovery Tool                        ║
    ║       ابزار کشف API نقشه‌های ایرانی                         ║
    ║                                                              ║
    ║   سایت‌ها رو باز میکنه، سرچ میکنه،                        ║
    ║   و تمام API ها رو کشف و تحلیل میکنه                      ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    
    print(f"  ⚙️  تنظیمات:")
    print(f"     سایت:     {args.site}")
    print(f"     سرچ:      {args.query}")
    print(f"     حالت:     {'با مرورگر' if args.headed else 'بدون مرورگر (headless)'}")
    print(f"     خروجی:    {args.output}")
    
    reports = []
    
    with sync_playwright() as pw:
        if args.site in ("balad", "both"):
            disc = crawl_balad(pw, args.query, args.headed)
            report = build_report(disc)
            reports.append(report)
        
        if args.site in ("neshan", "both"):
            disc = crawl_neshan(pw, args.query, args.headed)
            report = build_report(disc)
            reports.append(report)
    
    # ذخیره
    files = save_outputs(reports, args.output)
    
    print(f"\n\n{'=' * 70}")
    print(f"  💾 فایل‌های خروجی ذخیره شدن:")
    print(f"     📄 JSON:     {files['json']}")
    print(f"     🐍 Python:   {files['python']}")
    print(f"     📝 Markdown: {files['markdown']}")
    print(f"     📋 cURL:     {files['curl']}")
    print(f"{'=' * 70}")
    
    # خلاصه
    total_apis = sum(r['stats']['important_endpoints'] for r in reports)
    print(f"\n  ✅ مجموع {total_apis} API مهم کشف شد!")
    print(f"     فایل پایتون رو باز کن و توابع آماده رو استفاده کن.")
    print()
    
    return reports


if __name__ == "__main__":
    main()

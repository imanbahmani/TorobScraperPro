"""
🗺️ Iranian Map Search SDK
============================
اسکریپت آماده مصرف برای سرچ در بلد و نشان
بر اساس API های کشف شده توسط Discovery Tool

نصب:
    pip install requests

استفاده:
    from iran_map_search import BaladSearch, NeshanSearch

    # بلد
    balad = BaladSearch()
    results = balad.search("افق کوروش", city="shiraz")
    for r in results:
        print(f"{r['name']} - {r['address']}")

    # نشان
    neshan = NeshanSearch()
    results = neshan.search("فروشگاه زنجیره ای", lat=29.5918, lng=52.5837)
    for r in results:
        print(f"{r['title']} - {r['address']}")
"""

import requests
import json
import base64
import re
import uuid
from urllib.parse import quote, urlencode
from typing import Optional


# =============================================
# 🗺️ بلد (balad.ir)
# بک‌اند: search.raah.ir + poi.raah.ir
# بدون نیاز به API Key یا توکن!
# =============================================

class BaladSearch:
    """
    کلاینت سرچ بلد
    
    ورکفلو:
    1. search.raah.ir/v6/ → پیشنهاد حین تایپ (autocomplete)
    2. search.raah.ir/v4/submit/ → سرچ کامل (→ poi-tokens)
    3. poi.raah.ir/web/v4/preview-bulk/{tokens} → جزئیات مکان‌ها
    """
    
    SEARCH_BASE = "https://search.raah.ir"
    POI_BASE = "https://poi.raah.ir"
    
    CITIES = {
        "tehran":   {"lng": 51.3890, "lat": 35.6892},
        "shiraz":   {"lng": 52.5837, "lat": 29.5918},
        "isfahan":  {"lng": 51.6675, "lat": 32.6546},
        "mashhad":  {"lng": 59.5641, "lat": 36.2972},
        "tabriz":   {"lng": 46.2919, "lat": 38.0962},
        "ahvaz":    {"lng": 48.6842, "lat": 31.3183},
        "kermanshah": {"lng": 47.0650, "lat": 34.3142},
        "karaj":    {"lng": 50.9915, "lat": 35.8400},
        "rasht":    {"lng": 49.5886, "lat": 37.2808},
        "kerman":   {"lng": 57.0788, "lat": 30.2839},
        "yazd":     {"lng": 54.3569, "lat": 31.8974},
        "qom":      {"lng": 50.8764, "lat": 34.6416},
    }
    
    HEADERS = {
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://balad.ir/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
    
    def _get_city_coords(self, city: str = "tehran") -> dict:
        return self.CITIES.get(city.lower(), self.CITIES["tehran"])
    
    def _make_polygon(self, lng: float, lat: float, radius: float = 0.15) -> str:
        w, e = lng - radius, lng + radius
        s, n = lat - radius, lat + radius
        return f"{w},{n}|{e},{n}|{e},{s}|{w},{s}|{w},{n}"
    
    def suggest(self, text: str, city: str = "tehran",
                lat: Optional[float] = None, lng: Optional[float] = None) -> list:
        """
        🔍 پیشنهاد حین تایپ (autocomplete)
        
        Returns: [{maintext, subtext1, type, id, icon, ...}, ...]
        """
        coords = self._get_city_coords(city)
        _lat = lat or coords["lat"]
        _lng = lng or coords["lng"]
        
        resp = self.session.get(f"{self.SEARCH_BASE}/v6/", params={
            "text": text,
            "location": f"{_lng},{_lat}",
            "polygon": self._make_polygon(_lng, _lat),
            "zoom": "11",
            "camera": f"{_lng},{_lat}",
        })
        resp.raise_for_status()
        return resp.json().get("results", [])
    
    def search(self, text: str, city: str = "tehran",
               lat: Optional[float] = None, lng: Optional[float] = None,
               get_details: bool = True) -> list:
        """
        🔍 سرچ کامل + جزئیات مکان‌ها
        
        Returns: [{name, address, telephone, geometry, category, token, rate, ...}, ...]
        """
        coords = self._get_city_coords(city)
        _lat = lat or coords["lat"]
        _lng = lng or coords["lng"]
        
        # مرحله 1: سرچ → poi-tokens
        resp = self.session.get(f"{self.SEARCH_BASE}/v4/submit/", params={
            "text": text,
            "polygon": self._make_polygon(_lng, _lat),
            "zoom": "11",
            "camera": f"{_lng},{_lat}",
        })
        resp.raise_for_status()
        data = resp.json()
        
        tokens = data.get("poi-tokens", [])
        if not tokens:
            return []
        
        if not get_details:
            features = data.get("geojson", {}).get("features", [])
            return [{
                "name": f.get("properties", {}).get("name", ""),
                "coordinates": f.get("geometry", {}).get("coordinates", []),
                "rate": f.get("properties", {}).get("rate"),
                "token": tokens[i] if i < len(tokens) else None,
            } for i, f in enumerate(features)]
        
        # مرحله 2: جزئیات
        return self.get_places_bulk(tokens)
    
    def get_places_bulk(self, tokens: list) -> list:
        """
        🏪 گرفتن جزئیات چند مکان (حداکثر 20 در هر ریکوئست)
        
        Returns: [{token, name, address, thumbnail, geometry, telephone, 
                   url_title, category, website, traits, image, rate, ...}, ...]
        """
        all_items = []
        for i in range(0, len(tokens), 20):
            chunk = tokens[i:i+20]
            resp = self.session.get(
                f"{self.POI_BASE}/web/v4/preview-bulk/{','.join(chunk)}"
            )
            resp.raise_for_status()
            all_items.extend(resp.json().get("items", []))
        return all_items
    
    def get_branch_list(self, branch_slug: str, page: int = 1) -> dict:
        """🏷️ لیست شعبات (مثلاً shiraz-ofogh-koorosh)"""
        resp = self.session.get(f"{self.SEARCH_BASE}/v4/placeslist/branch/", params={
            "name": branch_slug, "has_filter": "true", "page": str(page),
        })
        resp.raise_for_status()
        return resp.json()
    
    def get_homepage(self, city: str = "tehran") -> dict:
        """🏠 دسته‌بندی‌های صفحه اصلی"""
        coords = self._get_city_coords(city)
        resp = self.session.get(f"{self.SEARCH_BASE}/v1/web/homepage/", params={
            "zoom": "11", "camera": f"{coords['lng']},{coords['lat']}",
        })
        resp.raise_for_status()
        return resp.json()


# =============================================
# 🗺️ نشان (neshan.org)
# بک‌اند: neshan.org/maps/pwa-api
# JWT توکن خودکار
# =============================================

class NeshanSearch:
    """
    کلاینت سرچ نشان
    
    ورکفلو:
    1. pwa-api/login/tmp/ → JWT توکن (بدون لاگین)
    2. pwa-api/neshan-search/suggestion-v2 → autocomplete
    3. pwa-api/neshan-search → سرچ کامل
    4. pwa-api/lists/city-layer/v3 → لیست بر اساس دسته‌بندی
    """
    
    BASE = "https://neshan.org/maps/pwa-api"
    
    CITIES = {
        "tehran":   {"lng": 51.3890, "lat": 35.6892},
        "shiraz":   {"lng": 52.5837, "lat": 29.5918},
        "isfahan":  {"lng": 51.6675, "lat": 32.6546},
        "mashhad":  {"lng": 59.5641, "lat": 36.2972},
        "tabriz":   {"lng": 46.2919, "lat": 38.0962},
        "ahvaz":    {"lng": 48.6842, "lat": 31.3183},
        "kermanshah": {"lng": 47.0650, "lat": 34.3142},
        "karaj":    {"lng": 50.9915, "lat": 35.8400},
        "rasht":    {"lng": 49.5886, "lat": 37.2808},
        "kerman":   {"lng": 57.0788, "lat": 30.2839},
        "yazd":     {"lng": 54.3569, "lat": 31.8974},
        "qom":      {"lng": 50.8764, "lat": 34.6416},
    }
    
    HEADERS = {
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://neshan.org/maps",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)
        self.uuid = f"web_{uuid.uuid4()}"
        self.token = None
        self._login()
    
    def _login(self):
        """گرفتن JWT توکن خودکار — ریسپانس نشان فرمت خاص داره"""
        try:
            resp = self.session.get(
                f"{self.BASE}/login/tmp",
                params={"uuid": self.uuid},
                allow_redirects=True,
            )
            resp.raise_for_status()
            text = resp.text.strip()
            
            # حالت 1: JSON معمولی
            try:
                data = resp.json()
                self.token = data.get("token") or data.get("access_token")
                if self.token:
                    self.session.headers["Authorization"] = f"Bearer {self.token}"
                    return
            except Exception:
                pass
            
            # حالت 2: فرمت نشان — prefix باینری + base64(JSON با access_token)
            # ریسپانس: [garbage][eyJzY29wZSI6IiIsImFjY2Vzc190b2tlbiI6...][tail]
            for match in re.finditer(r'eyJ[A-Za-z0-9+/=_-]{50,}', text):
                candidate = match.group()
                
                # base64 padding fix: طول باید مضرب 4 باشه
                # 4n+1 نامعتبره → trim 1 کاراکتر و دوباره تست کن
                for trim in range(4):
                    trimmed = candidate[:len(candidate) - trim] if trim > 0 else candidate
                    mod = len(trimmed) % 4
                    if mod == 1:
                        continue  # 4n+1 همیشه نامعتبره
                    padded = trimmed + '=' * (-mod % 4)
                    
                    try:
                        decoded = base64.urlsafe_b64decode(padded).decode('utf-8', errors='ignore')
                    except Exception:
                        try:
                            decoded = base64.b64decode(padded).decode('utf-8', errors='ignore')
                        except Exception:
                            continue
                    
                    if 'access_token' not in decoded and '"token"' not in decoded:
                        continue
                    
                    # JWT توکن رو استخراج کن (فرمت: xxx.xxx.xxx)
                    jwt_match = re.search(
                        r'(eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)',
                        decoded
                    )
                    if jwt_match:
                        self.token = jwt_match.group(1)
                        break
                    
                    # فالبک: regex روی value
                    val_match = re.search(
                        r'"(?:access_token|token)"\s*:\s*"([^"]+)"',
                        decoded
                    )
                    if val_match:
                        self.token = val_match.group(1)
                        break
                
                if self.token:
                    break
            
            if self.token:
                self.session.headers["Authorization"] = f"Bearer {self.token}"
            else:
                print("  ⚠️  نشان: توکن پیدا نشد، بعضی API ها ممکنه کار نکنن")
                
        except Exception as e:
            print(f"  ⚠️  نشان: خطا در لاگین ({e}), ادامه بدون توکن...")
    
    def _encode_body(self, data: dict) -> str:
        """انکود پارامترها: JSON → URL-encode → Base64"""
        json_str = json.dumps(data, ensure_ascii=False)
        url_encoded = quote(json_str, safe='')
        return base64.b64encode(url_encoded.encode()).decode()
    
    def _get_city_coords(self, city: str = "tehran") -> dict:
        return self.CITIES.get(city.lower(), self.CITIES["tehran"])
    
    def _make_boundary(self, lng: float, lat: float, r: float = 0.25) -> dict:
        return {
            "south_west": {"x": lng - r, "y": lat - r},
            "south_east": {"x": lng + r, "y": lat - r},
            "north_east": {"x": lng + r, "y": lat + r},
            "north_west": {"x": lng - r, "y": lat + r},
        }
    
    def suggest(self, text: str, city: str = "tehran",
                lat: Optional[float] = None, lng: Optional[float] = None) -> dict:
        """💡 پیشنهاد حین تایپ"""
        coords = self._get_city_coords(city)
        _lat = lat or coords["lat"]
        _lng = lng or coords["lng"]
        
        resp = self.session.get(f"{self.BASE}/neshan-search/suggestion-v2", params={
            "data": self._encode_body({
                "term": text,
                "center": {"x": _lng, "y": _lat},
                "location": None,
                "uuid": self.uuid,
            })
        })
        resp.raise_for_status()
        return resp.json()
    
    def search(self, text: str, city: str = "tehran",
               lat: Optional[float] = None, lng: Optional[float] = None,
               limit: int = 30, zoom: int = 11) -> list:
        """
        🔍 سرچ کامل
        
        Returns: [{title, address, location, category, ...}, ...]
        """
        coords = self._get_city_coords(city)
        _lat = lat or coords["lat"]
        _lng = lng or coords["lng"]
        
        resp = self.session.get(f"{self.BASE}/neshan-search", params={
            "body": self._encode_body({
                "uuid": self.uuid,
                "term": text,
                "zoom": zoom,
                "limit": limit,
                "filters": {},
                "night": False,
                "location": None,
                "center": {"x": _lng, "y": _lat},
                "boundary": self._make_boundary(_lng, _lat),
            }),
            "search-in-bound": "false",
        })
        resp.raise_for_status()
        data = resp.json()
        return data.get("items", data.get("results", []))
    
    def list_by_category(self, category_type: str, city: str = "tehran",
                         lat: Optional[float] = None, lng: Optional[float] = None,
                         size: int = 50) -> dict:
        """
        🏷️ لیست مکان‌ها بر اساس دسته‌بندی
        
        Types: department_store, restaurant, cafe, pharmacy, hospital,
               gas_station, bank, atm, hotel, park, gym, mosque,
               bakery, supermarket, car_wash, parking
        """
        coords = self._get_city_coords(city)
        _lat = lat or coords["lat"]
        _lng = lng or coords["lng"]
        
        resp = self.session.get(f"{self.BASE}/lists/city-layer/v3", params={
            "body": self._encode_body({
                "type": category_type,
                "size": size,
                "center": {"x": _lng, "y": _lat},
            })
        })
        resp.raise_for_status()
        return resp.json()
    
    def city_info(self, city_slug: str) -> dict:
        """📍 اطلاعات شهر"""
        resp = self.session.get(f"{self.BASE}/lists/city-info/{city_slug}")
        resp.raise_for_status()
        return resp.json()
    
    def branch_related(self, city: str, category_type: str) -> dict:
        """🏪 فروشگاه‌های زنجیره‌ای مرتبط"""
        resp = self.session.get(f"{self.BASE}/branch-bazaar/related/{city}/{category_type}")
        resp.raise_for_status()
        return resp.json()


# =============================================
# 🖨️ Pretty Print
# =============================================

def print_balad_results(results: list, max_items: int = 20):
    print(f"\n{'─' * 60}")
    print(f"  📍 نتایج بلد ({len(results)} مکان)")
    print(f"{'─' * 60}")
    for i, item in enumerate(results[:max_items], 1):
        name = item.get("name", "بدون نام")
        address = item.get("address", "")
        phone = item.get("telephone", "")
        category = item.get("category", "")
        coords = item.get("geometry", {}).get("coordinates", [])
        rate = item.get("rate")
        print(f"\n  [{i}] {name}")
        if category:  print(f"      📂 {category}")
        if address:   print(f"      📍 {address}")
        if phone:     print(f"      📞 {phone}")
        if coords:    print(f"      🌐 {coords[1]:.6f}, {coords[0]:.6f}")
        if rate:      print(f"      ⭐ {rate}")


def print_neshan_results(results: list, max_items: int = 20):
    print(f"\n{'─' * 60}")
    print(f"  📍 نتایج نشان ({len(results)} مکان)")
    print(f"{'─' * 60}")
    for i, item in enumerate(results[:max_items], 1):
        title = item.get("title", item.get("name", "بدون نام"))
        address = item.get("address", "")
        category = item.get("category", item.get("type", ""))
        loc = item.get("location", {})
        print(f"\n  [{i}] {title}")
        if category: print(f"      📂 {category}")
        if address:  print(f"      📍 {address}")
        if loc:      print(f"      🌐 {loc.get('y','')}, {loc.get('x','')}")


# =============================================
# 🚀 CLI
# =============================================

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="🗺️ سرچ نقشه‌های ایرانی")
    parser.add_argument("query", nargs="?", default="فروشگاه زنجیره ای",
                       help="متن جستجو")
    parser.add_argument("--city", default="shiraz", help="نام شهر")
    parser.add_argument("--source", choices=["balad", "neshan", "both"],
                       default="both", help="سرویس")
    parser.add_argument("--category", help="دسته‌بندی (department_store, restaurant, ...)")
    parser.add_argument("--json", action="store_true", help="خروجی JSON")
    args = parser.parse_args()
    
    print(f"\n  🔍 سرچ: «{args.query}» در {args.city}")
    print(f"  🌐 سرویس: {args.source}\n")
    
    if args.source in ("balad", "both"):
        print("  ⏳ بلد...")
        try:
            balad = BaladSearch()
            results = balad.search(args.query, city=args.city)
            if args.json:
                print(json.dumps(results, ensure_ascii=False, indent=2))
            else:
                print_balad_results(results)
        except Exception as e:
            print(f"  ❌ بلد: {e}")
    
    if args.source in ("neshan", "both"):
        print("\n  ⏳ نشان...")
        try:
            neshan = NeshanSearch()
            if args.category:
                data = neshan.list_by_category(args.category, city=args.city)
                items = data if isinstance(data, list) else data.get("items", [])
            else:
                items = neshan.search(args.query, city=args.city)
            if args.json:
                print(json.dumps(items, ensure_ascii=False, indent=2))
            else:
                print_neshan_results(items)
        except Exception as e:
            print(f"  ❌ نشان: {e}")
    
    print()
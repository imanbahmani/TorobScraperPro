"""
🔍 API های کشف شده - 2026-02-16 02:17

این فایل شامل توابع آماده استفاده از API های کشف شده هست.
"""

import requests
import json


# ============================================================
# بلد (balad.ir)
# ============================================================

def api_1_other(**kwargs):
    """
    ❓ other
    Base: https://audience.yektanet.com/api/v1/scripts/preview/validate/
    Trigger: page_load
    """
    import requests
    
    url = "https://audience.yektanet.com/api/v1/scripts/preview/validate/"
    params = {
        "app_id": "0jqFGn5O"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://balad.ir/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_2_other(**kwargs):
    """
    ❓ other
    Base: https://ua.yektanet.com/cookie/set
    Trigger: page_load
    """
    import requests
    
    url = "https://ua.yektanet.com/cookie/set"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://ua.yektanet.com/cookie/iframe/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_3_other(**kwargs):
    """
    ❓ other
    Base: https://sentry.balad.ir/api/15/envelope/
    Trigger: page_load
    """
    import requests
    
    url = "https://sentry.balad.ir/api/15/envelope/"
    params = {
        "sentry_key": "859009a5a8064992b938b709e0c8f008",
        "sentry_version": "7"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://balad.ir/",
        "accept": "application/json"
}
    
    response = requests.post(url, json=kwargs, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_4_search(**kwargs):
    """
    🔍 search
    Base: https://search.raah.ir/v1/web/homepage/
    Trigger: page_load
    """
    import requests
    
    url = "https://search.raah.ir/v1/web/homepage/"
    params = {
        "zoom": "10.00",
        "camera": "51.411954,35.699521"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_5_search(**kwargs):
    """
    🔍 search
    Base: https://search.raah.ir/v4/history/
    Trigger: search:فروشگاه زنجیره ای شیراز
    """
    import requests
    
    url = "https://search.raah.ir/v4/history/"
    params = {
        "polygon": "52.349210559083474,29.70637481556325|52.81818944092001,29.70637481556325|52.81818944092001,29.477094923837285|52.349210559083474,29.477094923837285|52.349210559083474,29.70637481556325",
        "zoom": "11",
        "camera": "52.58370000000174,29.591734869700268"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_6_search(**kwargs):
    """
    🔍 search
    Base: https://search.raah.ir/v6/
    Trigger: search:فروشگاه زنجیره ای شیراز
    """
    import requests
    
    url = "https://search.raah.ir/v6/"
    params = {
        "text": "ف",
        "location": "52.5837,29.5918",
        "polygon": "52.349210559083474,29.70637481556325|52.81818944092001,29.70637481556325|52.81818944092001,29.477094923837285|52.349210559083474,29.477094923837285|52.349210559083474,29.70637481556325",
        "zoom": "11",
        "camera": "52.58370000000174,29.591734869700268"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_7_search(**kwargs):
    """
    🔍 search
    Base: https://search.raah.ir/v4/submit/
    Trigger: search_submit:فروشگاه زنجیره ای شیراز
    """
    import requests
    
    url = "https://search.raah.ir/v4/submit/"
    params = {
        "text": "فروشگاه زنجیره ای شیراز",
        "polygon": "52.349210559083474,29.70637481556325|52.81818944092001,29.70637481556325|52.81818944092001,29.477094923837285|52.349210559083474,29.477094923837285|52.349210559083474,29.70637481556325",
        "zoom": "11",
        "camera": "52.58370000000174,29.591734869700268"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_8_other(**kwargs):
    """
    ❓ other
    Base: https://native-removal.triboon.net/
    Trigger: search_submit:فروشگاه زنجیره ای شیراز
    """
    import requests
    
    url = "https://native-removal.triboon.net/"
    params = {
        "hash": "54032406,954610154,999551276,492295722,481676757"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://balad.ir/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_9_place(**kwargs):
    """
    🏪 place
    Base: https://poi.raah.ir/web/v4/preview-bulk/PwXLnMbjmYVg2m%2C4cmHJg6QZl37RE%2CPssEw88xc3hXSJ%2C77sQa7L8saXpBy%2CP2u2LFziXQHI2R%2C666TTSaAuC3IOQ%2C2zcd076JSRwCxo%2CPQKUHUUrRe0vAh%2CP9ExrTyFko6l2H%2C3BxgTQNQZ3lmw1%2C7e0rYmkoLyELQd%2C6XlOs9A6DRlI8g%2C7exkJ54gmRQaL8%2C2LKeA5ZxloOrs9%2CPLnsDFstBaYj5j%2CPtz2wXMdDU4XRd%2C6SieTv1YWaMRCT%2C4tMkFg66menKIl%2C1HuZhAsIgZzKRN%2CPCOlKXKQGMvBup
    Trigger: search_submit:فروشگاه زنجیره ای شیراز
    """
    import requests
    
    url = "https://poi.raah.ir/web/v4/preview-bulk/PwXLnMbjmYVg2m%2C4cmHJg6QZl37RE%2CPssEw88xc3hXSJ%2C77sQa7L8saXpBy%2CP2u2LFziXQHI2R%2C666TTSaAuC3IOQ%2C2zcd076JSRwCxo%2CPQKUHUUrRe0vAh%2CP9ExrTyFko6l2H%2C3BxgTQNQZ3lmw1%2C7e0rYmkoLyELQd%2C6XlOs9A6DRlI8g%2C7exkJ54gmRQaL8%2C2LKeA5ZxloOrs9%2CPLnsDFstBaYj5j%2CPtz2wXMdDU4XRd%2C6SieTv1YWaMRCT%2C4tMkFg66menKIl%2C1HuZhAsIgZzKRN%2CPCOlKXKQGMvBup"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_10_place(**kwargs):
    """
    🏪 place
    Base: https://poi.raah.ir/web/v4/preview-bulk/PwXLnMbjmYVg2m%2C4cmHJg6QZl37RE%2C6SieTv1YWaMRCT%2C6tkCHvqL1V47f9%2C3BxgTQNQZ3lmw1%2C2LKeA5ZxloOrs9%2CPssEw88xc3hXSJ%2C7e0rYmkoLyELQd%2C1HuZhAsIgZzKRN%2C5AqW9jbOZUDuFl%2C4tMkFg66menKIl%2C6LvAttKg8YORGI%2CPtz2wXMdDU4XRd%2CPQKUHUUrRe0vAh%2CP9ExrTyFko6l2H%2CPCOlKXKQGMvBup%2C666TTSaAuC3IOQ%2C2zcd076JSRwCxo%2C6XlOs9A6DRlI8g%2CP2u2LFziXQHI2R
    Trigger: search_submit:افق کوروش
    """
    import requests
    
    url = "https://poi.raah.ir/web/v4/preview-bulk/PwXLnMbjmYVg2m%2C4cmHJg6QZl37RE%2C6SieTv1YWaMRCT%2C6tkCHvqL1V47f9%2C3BxgTQNQZ3lmw1%2C2LKeA5ZxloOrs9%2CPssEw88xc3hXSJ%2C7e0rYmkoLyELQd%2C1HuZhAsIgZzKRN%2C5AqW9jbOZUDuFl%2C4tMkFg66menKIl%2C6LvAttKg8YORGI%2CPtz2wXMdDU4XRd%2CPQKUHUUrRe0vAh%2CP9ExrTyFko6l2H%2CPCOlKXKQGMvBup%2C666TTSaAuC3IOQ%2C2zcd076JSRwCxo%2C6XlOs9A6DRlI8g%2CP2u2LFziXQHI2R"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_11_place(**kwargs):
    """
    🏪 place
    Base: https://poi.raah.ir/web/v4/preview-bulk/5RMVJlXk54VQiB%2C4cmHJg6QZl37RE%2CPgddOrovWTKa6J%2CPEHd129C4YHZ8f%2CPQKUHUUrRe0vAh%2CP2u2LFziXQHI2R%2C5Y0yzbltWVgvLW%2CPr6GSzZdL9HsOx%2CP9ExrTyFko6l2H%2C6SieTv1YWaMRCT%2C75scbiO84WwMA6%2C1HuZhAsIgZzKRN%2C7e0rYmkoLyELQd%2CPeSSp1xjEDxkBC%2CPPgoI0VNCHiER9%2CPVNhcX1qqpckth%2CPssEw88xc3hXSJ%2CPwsMFQL8fZcaIy%2C666TTSaAuC3IOQ%2CPDpzhDNwyK6Cwk
    Trigger: search_submit:افق کوروش
    """
    import requests
    
    url = "https://poi.raah.ir/web/v4/preview-bulk/5RMVJlXk54VQiB%2C4cmHJg6QZl37RE%2CPgddOrovWTKa6J%2CPEHd129C4YHZ8f%2CPQKUHUUrRe0vAh%2CP2u2LFziXQHI2R%2C5Y0yzbltWVgvLW%2CPr6GSzZdL9HsOx%2CP9ExrTyFko6l2H%2C6SieTv1YWaMRCT%2C75scbiO84WwMA6%2C1HuZhAsIgZzKRN%2C7e0rYmkoLyELQd%2CPeSSp1xjEDxkBC%2CPPgoI0VNCHiER9%2CPVNhcX1qqpckth%2CPssEw88xc3hXSJ%2CPwsMFQL8fZcaIy%2C666TTSaAuC3IOQ%2CPDpzhDNwyK6Cwk"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_12_place(**kwargs):
    """
    🏪 place
    Base: https://balad.ir/branch/shiraz-ofogh-koorosh
    Trigger: place_page:ofogh_koorosh
    """
    import requests
    
    url = "https://balad.ir/branch/shiraz-ofogh-koorosh"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_13_place(**kwargs):
    """
    🏪 place
    Base: https://poi.raah.ir/web/v4/behtarino-ads/list
    Trigger: place_page:ofogh_koorosh
    """
    import requests
    
    url = "https://poi.raah.ir/web/v4/behtarino-ads/list"
    params = {
        "bundle_slug": "ofogh-koorosh",
        "city_slug": "shiraz",
        "page": "1",
        "page_size": "4"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_14_search(**kwargs):
    """
    🔍 search
    Base: https://search.raah.ir/v4/placeslist/branch/
    Trigger: category_browse
    """
    import requests
    
    url = "https://search.raah.ir/v4/placeslist/branch/"
    params = {
        "name": "shiraz-ofogh-koorosh",
        "f_pics": "41",
        "has_filter": "true",
        "page": "1"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_15_place(**kwargs):
    """
    🏪 place
    Base: https://poi.raah.ir/web/v4/preview-bulk/PssEw88xc3hXSJ%2CPwsMFQL8fZcaIy%2CPjszY9MSXtX23G%2CPLnsDFstBaYj5j%2C7qp7jhG6fsYRw7%2C6MI5CKSYAZ32FF%2C5E1q6jJfi0gLBz%2C4vKdKGgeQtcgG4%2C47oFYXzpaYOneK%2C43awit5tdKF3J2%2C3ngDTHqd2HfATu%2C1tXUzj7brgkIk7%2C1XMDrSK6DaELUr
    Trigger: category_browse
    """
    import requests
    
    url = "https://poi.raah.ir/web/v4/preview-bulk/PssEw88xc3hXSJ%2CPwsMFQL8fZcaIy%2CPjszY9MSXtX23G%2CPLnsDFstBaYj5j%2C7qp7jhG6fsYRw7%2C6MI5CKSYAZ32FF%2C5E1q6jJfi0gLBz%2C4vKdKGgeQtcgG4%2C47oFYXzpaYOneK%2C43awit5tdKF3J2%2C3ngDTHqd2HfATu%2C1tXUzj7brgkIk7%2C1XMDrSK6DaELUr"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json, text/plain, */*",
        "referer": "https://balad.ir/"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()



# ============================================================
# نشان (neshan.org)
# ============================================================

def api_1_other(**kwargs):
    """
    ❓ other
    Base: https://audience.yektanet.com/api/v1/scripts/preview/validate/
    Trigger: page_load
    """
    import requests
    
    url = "https://audience.yektanet.com/api/v1/scripts/preview/validate/"
    params = {
        "app_id": "61gF5zcF"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_2_other(**kwargs):
    """
    ❓ other
    Base: https://ua.yektanet.com/cookie/set
    Trigger: page_load
    """
    import requests
    
    url = "https://ua.yektanet.com/cookie/set"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://ua.yektanet.com/cookie/iframe/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_3_other(**kwargs):
    """
    ❓ other
    Base: https://native-removal.triboon.net/
    Trigger: page_load
    """
    import requests
    
    url = "https://native-removal.triboon.net/"
    params = {
        "hash": "677509566,901374107,196076491,905130049,433550488"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_4_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1317/805/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1317/805/navigator"
    params = {
        "x": "38736896",
        "y": "6000640"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_5_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1315/807/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1315/807/navigator"
    params = {
        "x": "38714368",
        "y": "6123520"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_6_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1316/806/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1316/806/navigator"
    params = {
        "x": "38725632",
        "y": "6062080"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_7_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1315/806/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1315/806/navigator"
    params = {
        "x": "38703104",
        "y": "6082560"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_8_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1316/806/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1316/806/navigator"
    params = {
        "x": "38725632",
        "y": "6062080"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_9_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1316/807/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1316/807/navigator"
    params = {
        "x": "38736896",
        "y": "6103040"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_10_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1317/805/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1317/805/navigator"
    params = {
        "x": "38736896",
        "y": "6000640"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_11_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1317/806/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1317/806/navigator"
    params = {
        "x": "38748160",
        "y": "6041600"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_12_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1317/807/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1317/807/navigator"
    params = {
        "x": "38759424",
        "y": "6082560"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_13_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1316/807/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1316/807/navigator"
    params = {
        "x": "38736896",
        "y": "6103040"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_14_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1315/807/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1315/807/navigator"
    params = {
        "x": "38714368",
        "y": "6123520"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_15_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1315/805/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1315/805/navigator"
    params = {
        "x": "38691840",
        "y": "6041600"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_16_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_17_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_18_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1315/806/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1315/806/navigator"
    params = {
        "x": "38703104",
        "y": "6082560"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_19_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1317/807/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1317/807/navigator"
    params = {
        "x": "38759424",
        "y": "6082560"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_20_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1316/805/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1316/805/navigator"
    params = {
        "x": "38714368",
        "y": "6021120"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_21_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1315/805/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1315/805/navigator"
    params = {
        "x": "38691840",
        "y": "6041600"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_22_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/11/1316/805/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/11/1316/805/navigator"
    params = {
        "x": "38714368",
        "y": "6021120"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_23_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/11/1317/806/navigator
    Trigger: page_load
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/11/1317/806/navigator"
    params = {
        "x": "38748160",
        "y": "6041600"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_24_search(**kwargs):
    """
    🔍 search
    Base: https://neshan.org/maps/pwa-api/dynamic-search-chips
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/dynamic-search-chips"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_25_auth(**kwargs):
    """
    🔑 auth
    Base: https://neshan.org/maps/pwa-api/login/tmp/
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/login/tmp/"
    params = {
        "uuid": "web_019c637c-0a37-73de-93f0-647647d8e630"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_26_auth(**kwargs):
    """
    🔑 auth
    Base: https://neshan.org/maps/pwa-api/login/tmp
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/login/tmp"
    params = {
        "uuid": "web_019c637c-0a37-73de-93f0-647647d8e630"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_27_category(**kwargs):
    """
    🏷️ category
    Base: https://neshan.org/maps/pwa-api/banners/main-page
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/banners/main-page"
    params = {
        "type": "image"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_28_config(**kwargs):
    """
    ⚙️ config
    Base: https://neshan.org/maps/pwa-api/general/online-config/config
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/general/online-config/config"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_29_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/explore-for-city
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/explore-for-city"
    params = {
        "body": "eyJjb29yZGluYXRlIjp7IngiOjUxLjM4OSwieSI6MzUuNjg5Mn19"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_30_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/spotlight/home/11/35.6892,51.389
    Trigger: page_load
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/spotlight/home/11/35.6892,51.389"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_31_search(**kwargs):
    """
    🔍 search
    Base: https://neshan.org/maps/pwa-api/neshan-search/suggestion-v2
    Trigger: search_submit:فروشگاه زنجیره ای شیراز
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/neshan-search/suggestion-v2"
    params = {
        "data": "JTdCJTIydGVybSUyMiUzQSUyMiVEOSU4MSVEOCVCMSVEOSU4OCVEOCVCNCVEQSVBRiVEOCVBNyVEOSU4NyUyMCVEOCVCMiVEOSU4NiVEOCVBQyVEQiU4QyVEOCVCMSVEOSU4NyUyMCVEOCVBNyVEQiU4QyUyMCVEOCVCNCVEQiU4QyVEOCVCMSVEOCVBNyVEOCVCMiUyMiUyQyUyMmNlbnRlciUyMiUzQSU3QiUyMnglMjIlM0E1MS4zMDQ4ODU5MjUyODkxNCUyQyUyMnklMjIlM0EzNS42ODkyMDAwMDAwMDAxODQlN0QlMkMlMjJsb2NhdGlvbiUyMiUzQW51bGwlMkMlMjJ1dWlkJTIyJTNBJTIyd2ViXzAxOWM2MzdjLTBhMzctNzNkZS05M2YwLTY0NzY0N2Q4ZTYzMCUyMiU3RA=="
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps/search/%D9%81%D8%B1%D9%88%D8%B4%DA%AF%D8%A7%D9%87%20%D8%B2%D9%86%D8%AC%DB%8C%D8%B1%D9%87%20%D8%A7%DB%8C%20%D8%B4%DB%8C%D8%B1%D8%A7%D8%B2",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_32_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/12/2632/1612/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/12/2632/1612/navigator"
    params = {
        "x": "168984576",
        "y": "26673152"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_33_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/12/2634/1611/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/12/2634/1611/navigator"
    params = {
        "x": "169058304",
        "y": "26492928"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_34_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/12/2634/1612/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/12/2634/1612/navigator"
    params = {
        "x": "169082880",
        "y": "26583040"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_35_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/12/2632/1611/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/12/2632/1611/navigator"
    params = {
        "x": "168960000",
        "y": "26583040"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_36_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/12/2633/1611/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/12/2633/1611/navigator"
    params = {
        "x": "169009152",
        "y": "26537984"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_37_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/12/2634/1611/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/12/2634/1611/navigator"
    params = {
        "x": "169058304",
        "y": "26492928"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_38_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/12/2633/1612/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/12/2633/1612/navigator"
    params = {
        "x": "169033728",
        "y": "26628096"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_39_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/12/2632/1612/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/12/2632/1612/navigator"
    params = {
        "x": "168984576",
        "y": "26673152"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_40_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/12/2633/1611/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/12/2633/1611/navigator"
    params = {
        "x": "169009152",
        "y": "26537984"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_41_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/12/2633/1612/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/12/2633/1612/navigator"
    params = {
        "x": "169033728",
        "y": "26628096"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_42_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/12/2632/1611/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/12/2632/1611/navigator"
    params = {
        "x": "168960000",
        "y": "26583040"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_43_place(**kwargs):
    """
    🏪 place
    Base: https://vts1.neshanmap.ir/poi/v3/12/2634/1612/navigator
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/poi/v3/12/2634/1612/navigator"
    params = {
        "x": "169082880",
        "y": "26583040"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_44_search(**kwargs):
    """
    🔍 search
    Base: https://neshan.org/maps/pwa-api/neshan-search
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/neshan-search"
    params = {
        "body": "JTdCJTIydXVpZCUyMiUzQSUyMndlYl8wMTljNjM3Yy0wYTM3LTczZGUtOTNmMC02NDc2NDdkOGU2MzAlMjIlMkMlMjJ0ZXJtJTIyJTNBJTIyJUQ5JTgxJUQ4JUIxJUQ5JTg4JUQ4JUI0JURBJUFGJUQ4JUE3JUQ5JTg3JTIwJUQ4JUIyJUQ5JTg2JUQ4JUFDJURCJThDJUQ4JUIxJUQ5JTg3JTIwJUQ4JUE3JURCJThDJTIwJUQ4JUI0JURCJThDJUQ4JUIxJUQ4JUE3JUQ4JUIyJTIyJTJDJTIyem9vbSUyMiUzQTExJTJDJTIybGltaXQlMjIlM0EzMCUyQyUyMmZpbHRlcnMlMjIlM0ElN0IlN0QlMkMlMjJuaWdodCUyMiUzQWZhbHNlJTJDJTIybG9jYXRpb24lMjIlM0FudWxsJTJDJTIyY2VudGVyJTIyJTNBJTdCJTIyeCUyMiUzQTUxLjMwNDg4NTkyNTI4OTE0JTJDJTIyeSUyMiUzQTM1LjY4OTIwMDAwMDAwMDE4NCU3RCUyQyUyMmJvdW5kYXJ5JTIyJTNBJTdCJTIyc291dGhfd2VzdCUyMiUzQSU3QiUyMnglMjIlM0E1MS4xNTQ1MTA1NTkwNzg2MyUyQyUyMnklMjIlM0EzNS41ODIwNTE4NzAzNjAwMyU3RCUyQyUyMnNvdXRoX2Vhc3QlMjIlM0ElN0IlMjJ4JTIyJTNBNTEuNjIzNDg5NDQwOTE1MjUlMkMlMjJ5JTIyJTNBMzUuNTgyMDUxODcwMzYwMDMlN0QlMkMlMjJub3J0aF9lYXN0JTIyJTNBJTdCJTIyeCUyMiUzQTUxLjYyMzQ4OTQ0MDkxNTI1JTJDJTIyeSUyMiUzQTM1Ljc5NjIwNDM5NDk3NDkzNiU3RCUyQyUyMm5vcnRoX3dlc3QlMjIlM0ElN0IlMjJ4JTIyJTNBNTEuMTU0NTEwNTU5MDc4NjMlMkMlMjJ5JTIyJTNBMzUuNzk2MjA0Mzk0OTc0OTM2JTdEJTdEJTdE",
        "search-in-bound": "false"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps/search/%D9%81%D8%B1%D9%88%D8%B4%DA%AF%D8%A7%D9%87%20%D8%B2%D9%86%D8%AC%DB%8C%D8%B1%D9%87%20%D8%A7%DB%8C%20%D8%B4%DB%8C%D8%B1%D8%A7%D8%B2",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_45_search(**kwargs):
    """
    🔍 search
    Base: https://neshan.org/maps/pwa-api/neshan-search/suggestion/log/v2
    Trigger: search:افق کوروش
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/neshan-search/suggestion/log/v2"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/search/%D9%81%D8%B1%D9%88%D8%B4%DA%AF%D8%A7%D9%87%20%D8%B2%D9%86%D8%AC%DB%8C%D8%B1%D9%87%20%D8%A7%DB%8C%20%D8%B4%DB%8C%D8%B1%D8%A7%D8%B2",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_46_place(**kwargs):
    """
    🏪 place
    Base: https://neshan.org/maps/places/shiraz/department-stores
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/places/shiraz/department-stores"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_47_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/lists/layer-slug
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/layer-slug"
    params = {
        "slug": "department-stores"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_48_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/lists/city-info/shiraz
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/city-info/shiraz"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/restaurants",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_49_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/breadcrumbs/list/shiraz/department_store
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/breadcrumbs/list/shiraz/department_store"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_50_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/lists/layer-info/department_store
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/layer-info/department_store"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_51_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/lists/description/shiraz/department-stores
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/description/shiraz/department-stores"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_52_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/related-layers/shiraz/department_store
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/related-layers/shiraz/department_store"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_53_place(**kwargs):
    """
    🏪 place
    Base: https://neshan.org/maps/pwa-api/branch-bazaar/related/shiraz/department_store
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/branch-bazaar/related/shiraz/department_store"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_54_search(**kwargs):
    """
    🔍 search
    Base: https://neshan.org/maps/pwa-api/lists/city-layer/v3
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/city-layer/v3"
    params = {
        "body": "JTdCJTIydHlwZSUyMiUzQSUyMmRlcGFydG1lbnRfc3RvcmUlMjIlMkMlMjJzaXplJTIyJTNBNTAlMkMlMjJjZW50ZXIlMjIlM0ElN0IlMjJ4JTIyJTNBNTIuNTM3ODgwNjI1MDY5NyUyQyUyMnklMjIlM0EyOS42MDYxMzE0MDE0OTY4MDclN0QlN0Q="
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps/places/shiraz/department-stores",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_55_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/658/402/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/658/402/navigator"
    params = {
        "x": "8796160",
        "y": "1345536"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_56_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/657/403/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/657/403/navigator"
    params = {
        "x": "8791040",
        "y": "1373184"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_57_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/658/403/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/658/403/navigator"
    params = {
        "x": "8801280",
        "y": "1363968"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_58_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/657/402/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/657/402/navigator"
    params = {
        "x": "8785920",
        "y": "1354752"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_59_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/329/201/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/329/201/navigator"
    params = {
        "x": "1979136",
        "y": "299008"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_60_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/328/201/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/328/201/navigator"
    params = {
        "x": "1974528",
        "y": "303104"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_61_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/329/202/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/329/202/navigator"
    params = {
        "x": "1981440",
        "y": "307200"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_62_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/328/202/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/328/202/navigator"
    params = {
        "x": "1976832",
        "y": "311296"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_63_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/164/100/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/164/100/navigator"
    params = {
        "x": "438272",
        "y": "64512"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_64_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/164/101/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/164/101/navigator"
    params = {
        "x": "439296",
        "y": "68096"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_65_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/165/100/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/165/100/navigator"
    params = {
        "x": "440320",
        "y": "62720"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_66_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/163/101/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/163/101/navigator"
    params = {
        "x": "437248",
        "y": "69888"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_67_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/163/100/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/163/100/navigator"
    params = {
        "x": "436224",
        "y": "66304"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_68_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/165/101/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/165/101/navigator"
    params = {
        "x": "441344",
        "y": "66304"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_69_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/82/50/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/82/50/navigator"
    params = {
        "x": "95872",
        "y": "13824"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_70_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/81/50/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/81/50/navigator"
    params = {
        "x": "94976",
        "y": "14592"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_71_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/83/50/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/83/50/navigator"
    params = {
        "x": "96768",
        "y": "13056"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_72_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/83/51/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/83/51/navigator"
    params = {
        "x": "97216",
        "y": "14592"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_73_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/81/51/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/81/51/navigator"
    params = {
        "x": "95424",
        "y": "16128"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_74_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/82/51/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/82/51/navigator"
    params = {
        "x": "96320",
        "y": "15360"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_75_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/81/52/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/81/52/navigator"
    params = {
        "x": "95872",
        "y": "17664"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_76_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/82/52/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/82/52/navigator"
    params = {
        "x": "96768",
        "y": "16896"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_77_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/83/52/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/83/52/navigator"
    params = {
        "x": "97664",
        "y": "16128"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_78_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/83/53/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/83/53/navigator"
    params = {
        "x": "98112",
        "y": "17664"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_79_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/82/53/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/82/53/navigator"
    params = {
        "x": "97216",
        "y": "18432"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_80_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/7/81/53/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/7/81/53/navigator"
    params = {
        "x": "96320",
        "y": "19200"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_81_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/164/105/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/164/105/navigator"
    params = {
        "x": "443392",
        "y": "82432"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_82_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/165/105/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/165/105/navigator"
    params = {
        "x": "445440",
        "y": "80640"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_83_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/165/104/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/165/104/navigator"
    params = {
        "x": "444416",
        "y": "77056"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_84_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/165/106/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/165/106/navigator"
    params = {
        "x": "446464",
        "y": "84224"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_85_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/166/105/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/166/105/navigator"
    params = {
        "x": "447488",
        "y": "78848"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_86_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/164/106/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/164/106/navigator"
    params = {
        "x": "444416",
        "y": "86016"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_87_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/166/106/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/166/106/navigator"
    params = {
        "x": "448512",
        "y": "82432"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_88_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/8/164/104/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/8/164/104/navigator"
    params = {
        "x": "442368",
        "y": "78848"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_89_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/331/212/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/331/212/navigator"
    params = {
        "x": "2013696",
        "y": "380928"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_90_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/330/211/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/330/211/navigator"
    params = {
        "x": "2006784",
        "y": "376832"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_91_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/330/212/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/330/212/navigator"
    params = {
        "x": "2009088",
        "y": "385024"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_92_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/9/331/211/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/9/331/211/navigator"
    params = {
        "x": "2011392",
        "y": "372736"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_93_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/662/423/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/662/423/navigator"
    params = {
        "x": "8944640",
        "y": "1695744"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_94_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/661/424/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/661/424/navigator"
    params = {
        "x": "8939520",
        "y": "1723392"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_95_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/661/423/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/661/423/navigator"
    params = {
        "x": "8934400",
        "y": "1704960"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_96_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/660/423/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/660/423/navigator"
    params = {
        "x": "8924160",
        "y": "1714176"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_97_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/660/424/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/660/424/navigator"
    params = {
        "x": "8929280",
        "y": "1732608"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_98_other(**kwargs):
    """
    ❓ other
    Base: https://vts1.neshanmap.ir/basemap/v2/10/662/424/navigator
    Trigger: category:department-stores
    """
    import requests
    
    url = "https://vts1.neshanmap.ir/basemap/v2/10/662/424/navigator"
    params = {
        "x": "8949760",
        "y": "1714176"
}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_99_place(**kwargs):
    """
    🏪 place
    Base: https://neshan.org/maps/places/shiraz/restaurants
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/places/shiraz/restaurants"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_100_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/breadcrumbs/list/shiraz/restaurant
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/breadcrumbs/list/shiraz/restaurant"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/restaurants",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_101_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/lists/layer-info/restaurant
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/layer-info/restaurant"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/restaurants",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_102_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/lists/description/shiraz/restaurants
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/lists/description/shiraz/restaurants"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/restaurants",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_103_other(**kwargs):
    """
    ❓ other
    Base: https://neshan.org/maps/pwa-api/related-layers/shiraz/restaurant
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/related-layers/shiraz/restaurant"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "referer": "https://neshan.org/maps/places/shiraz/restaurants",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()


def api_104_place(**kwargs):
    """
    🏪 place
    Base: https://neshan.org/maps/pwa-api/branch-bazaar/related/shiraz/restaurant
    Trigger: category:restaurants
    """
    import requests
    
    url = "https://neshan.org/maps/pwa-api/branch-bazaar/related/shiraz/restaurant"
    params = {}
    
    # پارامترهای سفارشی رو اضافه کن
    params.update(kwargs)
    
    headers = {
        "authorization": "Bearer eyJ0eXBlIjoiSldUIiwidmVyIjoxLCJhbGciOiJIUzM4NCJ9.eyJleHAiOjE3NzE0NTQ4MDAsImp0aSI6IjM3NTY2MzE0MjE1IiwiaWF0IjoxNzcxMTk1NjAwLCJ1c24iOiJ4Z2VjNTdAaz89Qm86PnBDSD9KR3l7RFFMwoBLSVNSVlZVWcKHXFzCilxcWlhUwoxiwpJiYGJmwpJjwpdmwppqwpnCmm_Cm250b8KjcXbConrCpnR1eX3CrXrCisK5wrHDgMK2wrDCvn_DgcOFwrsiLCJwaWQiOjI2NTQ3NTA1NzE4LCJ0cCI6dHJ1ZSwiZGlkIjozNzU2NTUzNjU5OX0.ScXWEzh6F0rjCBop9b11ZRwfmeSsOSrRcQmDaQ-vo11qg-skxeFApPQZ8NO-vVrj",
        "referer": "https://neshan.org/maps/places/shiraz/restaurants",
        "accept": "application/json"
}
    
    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()
    return response.json()



# =============================================
# نمونه استفاده
# =============================================

if __name__ == "__main__":
    print("توابع موجود:")
    import inspect
    for name, obj in inspect.getmembers(sys.modules[__name__]):
        if inspect.isfunction(obj) and name.startswith("api_"):
            print(f"  • {name}: {obj.__doc__}")

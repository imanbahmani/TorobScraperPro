"""
کراولر ترب نسخه 5 (نهایی)
- جستجوی محصول + لیست فروشندگان اینترنتی و حضوری
- استخراج اطلاعات تماس کامل فروشندگان حضوری (تلفن، تلگرام، آدرس، مختصات)
- ذخیره در CSV و JSON
"""
# 
import requests
import json
import time
import sys
import csv

SEARCH_URL = "https://api.torob.com/v4/base-product/search/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "Accept": "application/json",
    "Referer": "https://torob.com/",
    "Origin": "https://torob.com",
}

# ── تنظیمات ──
FETCH_CONTACT_INFO = True   # آیا اطلاعات تماس فروشندگان حضوری گرفته بشه؟
DELAY_SEARCH = 1.0          # تأخیر بین صفحات جستجو
DELAY_DETAILS = 0.7         # تأخیر بین دریافت جزئیات محصول
DELAY_CONTACT = 0.5         # تأخیر بین دریافت اطلاعات تماس


def api_get(url, params=None, timeout=15):
    try:
        resp = requests.get(url, params=params, headers=HEADERS, timeout=timeout)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        return None


def crawl_torob(query, max_pages=5):
    print(f"\n{'='*60}")
    print(f"🔍 جستجوی: {query}")
    print(f"{'='*60}\n")

    all_products = []
    all_online_sellers = []
    all_instore_sellers = []
    all_contacts = []  # اطلاعات تماس کامل
    num = 0

    for page in range(max_pages):
        print(f"📄 صفحه {page + 1}...")
        data = api_get(SEARCH_URL, params={"q": query, "page": page})
        if not data:
            print("  ❌ خطا")
            break

        if page == 0:
            print(f"  📦 تعداد کل: {data.get('count', '?')}")

        results = data.get("results", [])
        if not results:
            print(f"  📭 پایان.")
            break

        print(f"  ✅ {len(results)} محصول\n")

        for product in results:
            num += 1
            name_fa = product.get("name1", "")
            price = product.get("price", 0)
            shop_text = product.get("shop_text", "")
            web_url = product.get("web_client_absolute_url", "")
            more_info_url = product.get("more_info_url", "")
            prk = product.get("random_key", "")

            all_products.append({
                "num": num, "name_fa": name_fa, "price": price,
                "shop_text": shop_text,
                "url": f"https://torob.com{web_url}" if web_url else "",
                "prk": prk,
            })

            print(f"  [{num}] {name_fa}")
            if price:
                print(f"      💰 {price:,} تومان")
            print(f"      🏪 {shop_text}")

            if not more_info_url:
                print()
                continue

            # ── جزئیات محصول ──
            details = api_get(more_info_url)
            if not details:
                print(f"      ⚠️ خطا در دریافت جزئیات")
                print()
                continue

            # ── فروشندگان اینترنتی ──
            online_info = details.get("products_info", {})
            online_sellers = online_info.get("result", []) if isinstance(online_info, dict) else []
            if online_sellers:
                print(f"      🌐 {len(online_sellers)} فروشنده اینترنتی")
                for s in online_sellers:
                    all_online_sellers.append({
                        "product_num": num,
                        "product_name": name_fa,
                        "shop_name": s.get("shop_name", "?"),
                        "city": s.get("shop_name2", ""),
                        "price": s.get("price", 0),
                        "guarantee": s.get("name2", ""),
                        "page_url": s.get("page_url", ""),
                        "shop_id": s.get("shop_id", ""),
                        "shop_score": s.get("shop_score", ""),
                    })

            # ── فروشندگان حضوری + اطلاعات تماس ──
            instore_info = details.get("products_in_store_info", {})
            instore_sellers = instore_info.get("result", []) if isinstance(instore_info, dict) else []
            if instore_sellers:
                print(f"      🏬 {len(instore_sellers)} فروشنده حضوری", end="")
                if FETCH_CONTACT_INFO:
                    print(" (دریافت اطلاعات تماس...)")
                else:
                    print()

                for s in instore_sellers:
                    s_name = s.get("shop_name", "?")
                    s_city = s.get("shop_name2", "")
                    s_price = s.get("price", 0)
                    s_addr = s.get("address", s.get("name1", ""))
                    s_shop_id = s.get("shop_id", "")
                    contact_url = s.get("page_url", "")

                    seller_data = {
                        "product_num": num,
                        "product_name": name_fa,
                        "shop_name": s_name,
                        "shop_id": s_shop_id,
                        "city": s_city,
                        "price": s_price,
                        "address_short": s_addr,
                        "address_full": "",
                        "phone": "",
                        "phone2": "",
                        "messenger_phone": "",
                        "messenger_type": "",
                        "messenger_link": "",
                        "lat": "",
                        "lon": "",
                        "working_hours": "",
                        "images": "",
                    }

                    # ── دریافت اطلاعات تماس ──
                    if FETCH_CONTACT_INFO and contact_url:
                        contact = api_get(contact_url)
                        if contact:
                            seller_data["phone"] = contact.get("phone", "")
                            seller_data["phone2"] = contact.get("second_phone", "")
                            seller_data["messenger_phone"] = contact.get("messenger_phone", "")
                            seller_data["messenger_type"] = contact.get("messenger_type", "")
                            seller_data["messenger_link"] = contact.get("messenger_link", "")
                            seller_data["address_full"] = contact.get("address", "")
                            seller_data["working_hours"] = contact.get("working_hours_msg", "")
                            seller_data["images"] = ", ".join(contact.get("images", []))

                            coords = contact.get("coordinates", {})
                            if coords:
                                seller_data["lat"] = coords.get("lat", "")
                                seller_data["lon"] = coords.get("lon", "")

                            print(f"         📞 {s_name} ({s_city}): {seller_data['phone']} | {seller_data['address_full'][:50]}")

                            # ذخیره اطلاعات تماس یکتا
                            contact_entry = {
                                "shop_name": s_name,
                                "shop_id": s_shop_id,
                                "city": s_city,
                                "phone": seller_data["phone"],
                                "phone2": seller_data["phone2"],
                                "messenger_phone": seller_data["messenger_phone"],
                                "messenger_type": seller_data["messenger_type"],
                                "messenger_link": seller_data["messenger_link"],
                                "address": seller_data["address_full"],
                                "lat": seller_data["lat"],
                                "lon": seller_data["lon"],
                                "working_hours": seller_data["working_hours"],
                                "images": seller_data["images"],
                            }
                            # فقط اگه قبلاً اضافه نشده
                            if not any(c["shop_id"] == s_shop_id and c["phone"] == seller_data["phone"]
                                       for c in all_contacts):
                                all_contacts.append(contact_entry)

                        time.sleep(DELAY_CONTACT)

                    all_instore_sellers.append(seller_data)

            if not online_sellers and not instore_sellers:
                print(f"      🔗 فروشنده‌ای نیافت")

            time.sleep(DELAY_DETAILS)
            print()

        time.sleep(DELAY_SEARCH)

    # ══════════════════ ذخیره ══════════════════
    print(f"\n{'='*60}")
    print(f"📊 خلاصه نتایج")
    print(f"{'='*60}")
    print(f"  📦 محصولات: {len(all_products)}")
    print(f"  🌐 فروشندگان اینترنتی: {len(all_online_sellers)}")
    print(f"  🏬 فروشندگان حضوری: {len(all_instore_sellers)}")
    print(f"  📞 اطلاعات تماس یکتا: {len(all_contacts)}")

    safe = query.replace(" ", "_")

    # ── JSON کامل ──
    with open(f"torob_{safe}.json", "w", encoding="utf-8") as f:
        json.dump({
            "query": query,
            "products": all_products,
            "online_sellers": all_online_sellers,
            "instore_sellers": all_instore_sellers,
            "contacts": all_contacts,
        }, f, ensure_ascii=False, indent=2, default=str)
    print(f"\n  💾 torob_{safe}.json")

    # ── CSV محصولات ──
    with open(f"torob_{safe}_products.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ردیف", "نام", "قیمت", "فروشگاه", "لینک"])
        for p in all_products:
            w.writerow([p["num"], p["name_fa"], p["price"], p["shop_text"], p["url"]])
    print(f"  💾 torob_{safe}_products.csv")

    # ── CSV فروشندگان اینترنتی ──
    if all_online_sellers:
        with open(f"torob_{safe}_online.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["# محصول", "نام محصول", "فروشگاه", "شناسه فروشگاه", "شهر", "قیمت", "گارانتی", "امتیاز", "لینک خرید"])
            for s in all_online_sellers:
                w.writerow([s["product_num"], s["product_name"], s["shop_name"], s["shop_id"],
                            s["city"], s["price"], s["guarantee"], s["shop_score"], s["page_url"]])
        print(f"  💾 torob_{safe}_online.csv")

    # ── CSV فروشندگان حضوری (با اطلاعات تماس) ──
    if all_instore_sellers:
        with open(f"torob_{safe}_instore.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["# محصول", "نام محصول", "فروشگاه", "شهر", "قیمت",
                         "تلفن", "تلفن ۲", "پیامرسان", "لینک پیامرسان",
                         "آدرس کامل", "عرض جغرافیایی", "طول جغرافیایی",
                         "ساعت کاری", "تصاویر"])
            for s in all_instore_sellers:
                w.writerow([
                    s["product_num"], s["product_name"], s["shop_name"], s["city"], s["price"],
                    s["phone"], s["phone2"], f"{s['messenger_type']}: {s['messenger_phone']}" if s["messenger_phone"] else "",
                    s["messenger_link"], s["address_full"], s["lat"], s["lon"],
                    s["working_hours"], s["images"],
                ])
        print(f"  💾 torob_{safe}_instore.csv")

    # ── CSV اطلاعات تماس یکتا (بدون تکرار) ──
    if all_contacts:
        with open(f"torob_{safe}_contacts.csv", "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["فروشگاه", "شناسه", "شهر", "تلفن", "تلفن ۲",
                         "پیامرسان", "لینک پیامرسان",
                         "آدرس", "عرض جغرافیایی", "طول جغرافیایی",
                         "ساعت کاری", "تصاویر"])
            for c in all_contacts:
                w.writerow([
                    c["shop_name"], c["shop_id"], c["city"], c["phone"], c["phone2"],
                    f"{c['messenger_type']}: {c['messenger_phone']}" if c["messenger_phone"] else "",
                    c["messenger_link"], c["address"], c["lat"], c["lon"],
                    c["working_hours"], c["images"],
                ])
        print(f"  💾 torob_{safe}_contacts.csv")

    print(f"\n✅ تمام!")
    return all_products, all_online_sellers, all_instore_sellers, all_contacts


def interactive_mode():
    print("\n" + "═" * 60)
    print("  🛒  کراولر ترب (نسخه 5 — نهایی)")
    print("  📞 با استخراج اطلاعات تماس کامل فروشندگان")
    print("═" * 60)

    while True:
        print("\n📝 نام محصول (یا 'exit'):")
        query = input("  ➜ ").strip()
        if query.lower() in ("exit", "quit", "q", "خروج"):
            break
        if not query:
            continue

        print("📄 حداکثر چند صفحه؟ (پیش‌فرض: 3)")
        p = input("  ➜ ").strip()
        max_pages = int(p) if p.isdigit() else 3

        crawl_torob(query, max_pages=max_pages)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        crawl_torob(" ".join(sys.argv[1:]))
    else:
        interactive_mode()
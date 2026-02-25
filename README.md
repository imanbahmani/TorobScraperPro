<div align="center">

# 🛒 Torob Scraper Pro

**کراولر حرفه‌ای و مقیاس‌پذیر برای [torob.com](https://torob.com)**

**A professional, scalable crawler for [torob.com](https://torob.com) — Iran's largest price comparison engine**

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-4.4.1-green.svg)]()

[  فارسی](#-فارسی) · [🇬🇧 English](#-english)

⭐ اگه این پروژه بدردتون خورد، یه **ستاره** بزنید — انگیزه‌ی ادامه توسعه میشه!

⭐ If this project helped you, please **star** it — it motivates further development!

</div>

---

#   فارسی

## ✨ ویژگی‌ها

### پول پروکسی هوشمند
- 🔌 دانلود خودکار از **۲۰۰+ سابسکریپشن** پروکسی
- ⚡ تست TCP با **۱۰۰۰ ترد همزمان** (~۶۰ هزار پروکسی در ۷۰ ثانیه)
- 🚀 تست سرعت واقعی **۵۰۰ کاندید** با ۲۰ ترد
- 🔄 **جایگزینی موازی**: وقتی پروکسی میمیره، ۱۰ بکاپ همزمان تست میشه
- 🎲 انتخاب **رندم** کاندیدها برای تنوع هر ری‌استارت
- ♻️ رفرش خودکار هر ۲ ساعت

### کراولینگ پیشرفته
- 📦 استخراج **محصولات، فروشگاه‌های آنلاین و حضوری، اطلاعات تماس**
- 💾 **کش تماس** بر اساس `shop_id` (۸۰%+ صرفه‌جویی در API call)
- 🔁 **retry هوشمند**: دسته‌های ناقص در اجرای بعدی ادامه پیدا میکنن
- ⏭️ دسته‌های کامل **skip** میشن
- 🔍 **کشف کلمات کلیدی جدید** از نام محصولات
- 📊 پردازش موازی محصولات (قابل تنظیم)

### مقاومت و پایداری
- 🛡️ تشخیص **block/captcha** و تعویض خودکار پروکسی
- 💾 **ذخیره تدریجی** — هیچ داده‌ای از دست نمیره
- 🔒 **TLS Fingerprint** با curl_chrome116
- 📝 لاگ کامل (فایل + ترمینال) با زمان‌بندی دقیق
- ⏰ ری‌استارت خودکار هر ۱۰ ساعت

---

## 🏗️ معماری

```
┌─────────────────────────────────────────────────────┐
│              Subscription URLs (200+)                │
└───────────────────────┬─────────────────────────────┘
                        ▼
┌─────────────────────────────────────────────────────┐
│              🔌 Proxy Pool Builder                    │
│  TCP Test (1000t) → Speed Test (20t) → 10 Slots     │
│                                    + 34K TCP Backup  │
└───────────────────────┬─────────────────────────────┘
                        ▼
┌─────────────────────────────────────────────────────┐
│              🛒 Crawler Engine                        │
│  Search API → Detail API → Contact API + Cache       │
└───────────────────────┬─────────────────────────────┘
                        ▼
┌─────────────────────────────────────────────────────┐
│              💾 CSV Output                            │
│  products │ online shops │ in-store │ contacts        │
└─────────────────────────────────────────────────────┘
```

---

## 📋 پیش‌نیازها

| ابزار | نسخه | توضیح |
|-------|-------|-------|
| **Python** | 3.8+ | بدون نیاز به pip install |
| **Xray-core** | 1.8+ | هسته پروکسی |
| **curl_chrome116** | — | TLS fingerprint (اختیاری) |
| **tmux** | — | اجرای پس‌زمینه |

```bash
# Xray
bash -c "$(curl -L https://github.com/XTLS/Xray-install/raw/main/install-release.sh)" @ install

# curl-impersonate (اختیاری)
wget -O /usr/local/bin/curl_chrome116 "https://github.com/lwthiker/curl-impersonate/releases/download/v0.6.1/curl_chrome116"
chmod +x /usr/local/bin/curl_chrome116
```

---

## 📥 نصب

```bash
git clone https://github.com/YOUR_USERNAME/torob-scraper-pro.git
cd torob-scraper-pro
mkdir -p data xray
chmod +x run.sh
```

---

## ⚙️ پیکربندی

### ۱. سابسکریپشن‌ها (`subscriptions.txt`)
```
https://example.com/sub/abc123
https://raw.githubusercontent.com/user/repo/main/sub.txt
```

### ۲. کلمات جستجو (`categories.txt`)
```
گوشی سامسونگ
لپ تاپ ایسوس
تبلت اپل
```

### ۳. تنظیمات (`config.py`)
```python
FETCH_CONTACT_INFO = True       # اطلاعات تماس
REQUEST_TIMEOUT = 15             # timeout (ثانیه)
DELAY_SEARCH = (0.2, 0.5)       # تأخیر بین صفحات
DELAY_BETWEEN_QUERIES = (1, 3)   # تأخیر بین دسته‌ها
```

### ۴. تنظیمات پروکسی (`crawler_pro.py`)
```python
POOL_SIZE        = 10     # پروکسی فعال همزمان
SPEED_CANDIDATES = 500    # کاندیدای تست سرعت
PARALLEL_PRODUCTS = 1     # موازی (۱=امن، ۵=سریع)
```

---

## 🚀 اجرا

```bash
# ساده
ulimit -n 65535
python3 crawler_pro.py

# پایدار (پیشنهادی)
tmux new -s torob
./run.sh
# Ctrl+B → D برای detach
```

### بررسی وضعیت
```bash
tmux attach -t torob
tail -30 data/crawl.log
cat data/restart.log

python3 -c "
import json; d=json.load(open('data/crawl_state.json'))
print(f'کامل: {len(d[\"completed\"])} | محصول: {d[\"total_products\"]} | تماس: {d[\"total_contacts\"]}')
"
```

---

## 📊 خروجی‌ها

| فایل | محتوا |
|------|-------|
| `torob_pro_products.csv` | نام، قیمت، فروشگاه، لینک |
| `torob_pro_online.csv` | فروشگاه آنلاین + قیمت + امتیاز |
| `torob_pro_instore.csv` | فروشگاه حضوری + آدرس + تلفن + مختصات |
| `torob_pro_contacts.csv` | شماره تلفن یکتا + پیامرسان + آدرس |

---

## 📈 نمونه لاگ

```
── [15/2103] (جدید) | ⏱ 45.3m | 3.2 دسته/h | ETA: 670h ──
🔍 لپ تاپ ایسوس  |  🟢10 | بکاپ:33800 | تعویض:45
📦 850 محصول | 85 صفحه
📊 صفحه 1: 10 محصول در 4.2s | جمع: 10 | 🟢10
✅ 🔄 اسلات 3 → DE-9134 (5.7s, دور 1, تعویض #46)
✅ «لپ تاپ ایسوس» کامل! 850 محصول | 🌐4200 🏬1800 📞95 | ⏱ 340s
```

---

## 🔧 عیب‌یابی

| مشکل | راه‌حل |
|------|--------|
| `پروکسی نیست!` | صبر — جایگزینی خودکار ادامه داره |
| صفحه کند (>100s) | پروکسی ضعیف، صفحه بعدی خوبه |
| crash | `run.sh` خودکار ری‌استارت میکنه |
| کش ۰% | نسخه v4.4.1 لازمه (کش `shop_id`) |

---

## 📊 عملکرد

| متریک | مقدار |
|--------|-------|
| پروکسی TCP فعال | ~۳۵,۰۰۰ |
| سرعت بدون contact | **۳-۵ ثانیه/صفحه** |
| سرعت با contact + کش | **۵-۱۵ ثانیه/صفحه** |
| تعویض پروکسی | ۵-۱۵ ثانیه |

---

## 🏛️ ساختار

```
torob-scraper-pro/
├── crawler_pro.py       # موتور اصلی
├── config.py            # تنظیمات
├── user_agents.py       # چرخش User-Agent
├── categories.txt       # کلمات جستجو
├── subscriptions.txt    # لینک‌های سابسکریپشن
├── run.sh              # ری‌استارت خودکار
├── data/               # خروجی‌ها
└── xray/               # باینری xray
```

---
---

# 🇬🇧 English

## Features

### Smart Proxy Pool
- 🔌 Auto-download from **200+ proxy subscriptions** (vless, vmess, trojan, shadowsocks)
- ⚡ TCP test with **1,000 concurrent threads** (~60K proxies in 70s)
- 🚀 Real speed test of **500 candidates** with 20 threads
- 🔄 **Parallel replacement**: when a proxy dies, 10 backups tested simultaneously
- 🎲 **Random** candidate selection for diversity on each restart
- ♻️ Auto-refresh every 2 hours

### Advanced Crawling
- 📦 Extracts **products, online shops, physical stores, contact info**
- 💾 **Contact cache** based on `shop_id` (80%+ API call savings)
- 🔁 **Smart retry**: incomplete categories resume on next run
- ⏭️ Completed categories **skipped** automatically
- 🔍 **Auto-discovery** of new keywords from product names
- 📊 Parallel product processing (configurable)

### Resilience & Stability
- 🛡️ **Block/captcha detection** with automatic proxy rotation
- 💾 **Incremental saves** — no data loss on crash
- 🔒 **TLS Fingerprint** via curl_chrome116
- 📝 Full logging (file + terminal) with timestamps
- ⏰ Auto-restart every 10 hours via `run.sh`

---

## Architecture

```
Subscriptions (200+) → TCP Test (1000 threads) → Speed Test (20 threads)
    → 10 Active Proxy Slots + 34K TCP Backup Pool
    → Search API → Detail API → Contact API (cached by shop_id)
    → CSV Output: products | online | instore | contacts
```

---

## Requirements

| Tool | Version | Notes |
|------|---------|-------|
| **Python** | 3.8+ | No pip packages needed |
| **Xray-core** | 1.8+ | Proxy engine |
| **curl_chrome116** | — | TLS fingerprint (optional) |
| **tmux** | — | Background execution |

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/torob-scraper-pro.git
cd torob-scraper-pro
mkdir -p data xray
chmod +x run.sh
```

## Configuration

### 1. Proxy Subscriptions (`subscriptions.txt`)
Add URLs, one per line.

### 2. Search Keywords (`categories.txt`)
Add Persian search terms, one per line.

### 3. Settings (`config.py`)
```python
FETCH_CONTACT_INFO = True       # Fetch shop contact details
REQUEST_TIMEOUT = 15             # Per-request timeout (seconds)
DELAY_SEARCH = (0.2, 0.5)       # Delay between pages
DELAY_BETWEEN_QUERIES = (1, 3)   # Delay between categories
```

### 4. Proxy Settings (`crawler_pro.py`)
```python
POOL_SIZE        = 10     # Active proxy slots
SPEED_CANDIDATES = 500    # Speed test candidates
PARALLEL_PRODUCTS = 1     # Parallel products (1=safe, 5=fast)
```

---

## Usage

```bash
# Simple
ulimit -n 65535
python3 crawler_pro.py

# Production (recommended)
tmux new -s torob
./run.sh
# Ctrl+B then D to detach
```

### Check Status
```bash
tmux attach -t torob
tail -30 data/crawl.log

python3 -c "
import json; d=json.load(open('data/crawl_state.json'))
print(f'Done: {len(d[\"completed\"])} | Products: {d[\"total_products\"]} | Contacts: {d[\"total_contacts\"]}')
"
```

---

## Output

| File | Contents |
|------|----------|
| `torob_pro_products.csv` | Product name, price, shop, link |
| `torob_pro_online.csv` | Online shops + price + rating |
| `torob_pro_instore.csv` | Physical stores + address + phone + coordinates |
| `torob_pro_contacts.csv` | Unique phone numbers + messenger + address |

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No proxy available | Wait — auto-replacement is running |
| Slow page (>100s) | Weak proxy; next page usually fine |
| Crash after hours | `run.sh` handles auto-restart |
| Cache 0% | Ensure v4.4.1 (`shop_id` cache key) |

---

## Performance

| Metric | Value |
|--------|-------|
| Active TCP proxies | ~35,000 |
| Speed without contacts | **3-5 sec/page** |
| Speed with contacts + cache | **5-15 sec/page** |
| Proxy replacement | 5-15 seconds |

---

## Project Structure

```
torob-scraper-pro/
├── crawler_pro.py       # Main engine (950 lines)
├── config.py            # Settings
├── user_agents.py       # User-Agent rotation
├── categories.txt       # Search keywords
├── subscriptions.txt    # Proxy subscription URLs
├── run.sh              # Auto-restart wrapper
├── data/               # Output (gitignored)
└── xray/               # Xray binary (gitignored)
```

---

## License

MIT License — free for personal and commercial use.

---

<div align="center">

---

### ⭐ از این پروژه خوشت اومد؟

اگه **Torob Scraper Pro** بهت کمک کرد، لطفاً یه ⭐ **ستاره** بزن!
هر ستاره = انگیزه برای فیچر جدید 🚀

**Enjoyed this project?** Give it a ⭐ — every star fuels new features!

[![Star this repo](https://img.shields.io/github/stars/YOUR_USERNAME/torob-scraper-pro?style=social)](https://github.com/YOUR_USERNAME/torob-scraper-pro)

---

**Built with ❤️ for the Persian-speaking community**

</div>
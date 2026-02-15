"""
🔒 مدیریت پروکسی Xray
- دانلود و تست کانفیگ‌ها
- وایت‌لیست کانفیگ‌های سالم
- روتیشن هوشمند هر ۱۰ دقیقه
- کول‌داون ۲۴ ساعته بین استفاده مجدد
- اجرا به صورت موازی کنار کراولر
"""

import os
import sys
import json
import time
import base64
import random
import signal
import hashlib
import subprocess
import threading
import urllib.request
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as cfg

# ═══════════════════════════════════════════
#  وضعیت فعلی پروکسی
# ═══════════════════════════════════════════

class ProxyState:
    """وضعیت فعلی پروکسی — Thread-safe"""
    def __init__(self):
        self.lock = threading.Lock()
        self.current_port = None       # پورت SOCKS5 فعلی
        self.current_config = None     # کانفیگ فعلی
        self.current_process = None    # پروسه xray فعلی
        self.whitelist = []            # کانفیگ‌های تست‌شده
        self.used_configs = {}         # {config_hash: last_used_timestamp}
        self.all_configs = []          # همه کانفیگ‌ها
        self.running = True
        self._load_state()

    def _config_hash(self, config_uri: str) -> str:
        return hashlib.md5(config_uri.encode()).hexdigest()[:12]

    def _load_state(self):
        """بارگذاری وضعیت قبلی"""
        try:
            if os.path.exists(cfg.PROXY_WHITELIST_FILE):
                with open(cfg.PROXY_WHITELIST_FILE, "r") as f:
                    self.whitelist = json.load(f)
        except:
            self.whitelist = []
        try:
            if os.path.exists(cfg.PROXY_USED_FILE):
                with open(cfg.PROXY_USED_FILE, "r") as f:
                    self.used_configs = json.load(f)
        except:
            self.used_configs = {}

    def save_state(self):
        """ذخیره وضعیت"""
        with self.lock:
            try:
                with open(cfg.PROXY_WHITELIST_FILE, "w") as f:
                    json.dump(self.whitelist, f, indent=2)
                with open(cfg.PROXY_USED_FILE, "w") as f:
                    json.dump(self.used_configs, f, indent=2)
            except Exception as e:
                print(f"  ⚠️ خطا در ذخیره وضعیت پروکسی: {e}")

    def mark_used(self, config_uri: str):
        """ثبت استفاده از کانفیگ"""
        h = self._config_hash(config_uri)
        with self.lock:
            self.used_configs[h] = time.time()
        self.save_state()

    def is_on_cooldown(self, config_uri: str) -> bool:
        """آیا هنوز در کول‌داون ۲۴ ساعته هست؟"""
        h = self._config_hash(config_uri)
        last = self.used_configs.get(h, 0)
        return (time.time() - last) < cfg.PROXY_COOLDOWN

    def get_available_config(self):
        """یک کانفیگ آماده از وایت‌لیست بده (بدون کول‌داون)"""
        with self.lock:
            available = [c for c in self.whitelist if not self.is_on_cooldown(c["uri"])]
            if not available:
                # اگه همه در کول‌داون بودن، از قدیمی‌ترین استفاده کن
                available = sorted(
                    self.whitelist,
                    key=lambda c: self.used_configs.get(self._config_hash(c["uri"]), 0)
                )
            if available:
                chosen = random.choice(available[:5])  # از ۵ تای اول تصادفی انتخاب
                return chosen
        return None


# ── سینگلتون ──
_proxy_state = None

def get_proxy_state() -> ProxyState:
    global _proxy_state
    if _proxy_state is None:
        _proxy_state = ProxyState()
    return _proxy_state


# ═══════════════════════════════════════════
#  دانلود و پارس کانفیگ‌ها
# ═══════════════════════════════════════════

def fetch_configs() -> list:
    """دانلود کانفیگ‌ها از همه منابع"""
    all_uris = []
    for url in cfg.PROXY_CONFIG_URLS:
        try:
            print(f"  📥 دانلود از: {url[:60]}...")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                text = resp.read().decode("utf-8", errors="ignore")
                lines = [l.strip() for l in text.splitlines() if l.strip()]
                count = 0
                for line in lines:
                    if any(line.startswith(p) for p in ["vmess://", "vless://", "ss://", "trojan://", "hysteria2://"]):
                        all_uris.append(line)
                        count += 1
                print(f"    ✅ {count} کانفیگ")
        except Exception as e:
            print(f"    ❌ خطا: {e}")

    # حذف تکراری‌ها
    unique = list(set(all_uris))
    print(f"\n  📊 مجموع: {len(unique)} کانفیگ یکتا")
    return unique


def parse_vmess(uri: str) -> dict:
    """پارس vmess URI به json config"""
    try:
        b64 = uri.replace("vmess://", "")
        # اضافه کردن padding
        b64 += "=" * (4 - len(b64) % 4) if len(b64) % 4 else ""
        data = json.loads(base64.b64decode(b64).decode("utf-8", errors="ignore"))
        return {
            "protocol": "vmess",
            "address": data.get("add", ""),
            "port": int(data.get("port", 443)),
            "uuid": data.get("id", ""),
            "alter_id": int(data.get("aid", 0)),
            "security": data.get("scy", "auto"),
            "network": data.get("net", "tcp"),
            "tls": data.get("tls", ""),
            "sni": data.get("sni", data.get("host", "")),
            "host": data.get("host", ""),
            "path": data.get("path", ""),
            "name": data.get("ps", ""),
        }
    except:
        return None


def parse_vless(uri: str) -> dict:
    """پارس vless URI"""
    try:
        from urllib.parse import urlparse, parse_qs
        parsed = urlparse(uri)
        params = parse_qs(parsed.query)
        return {
            "protocol": "vless",
            "uuid": parsed.username or "",
            "address": parsed.hostname or "",
            "port": parsed.port or 443,
            "security": params.get("security", ["none"])[0],
            "network": params.get("type", ["tcp"])[0],
            "sni": params.get("sni", [""])[0],
            "host": params.get("host", [""])[0],
            "path": params.get("path", [""])[0],
            "flow": params.get("flow", [""])[0],
            "fp": params.get("fp", [""])[0],
            "pbk": params.get("pbk", [""])[0],
            "sid": params.get("sid", [""])[0],
            "name": parsed.fragment or "",
        }
    except:
        return None


def parse_trojan(uri: str) -> dict:
    """پارس trojan URI"""
    try:
        from urllib.parse import urlparse, parse_qs
        parsed = urlparse(uri)
        params = parse_qs(parsed.query)
        return {
            "protocol": "trojan",
            "password": parsed.username or "",
            "address": parsed.hostname or "",
            "port": parsed.port or 443,
            "sni": params.get("sni", [""])[0],
            "network": params.get("type", ["tcp"])[0],
            "host": params.get("host", [""])[0],
            "path": params.get("path", [""])[0],
            "name": parsed.fragment or "",
        }
    except:
        return None


def parse_ss(uri: str) -> dict:
    """پارس shadowsocks URI"""
    try:
        from urllib.parse import urlparse
        parsed = urlparse(uri)
        if "@" in uri.replace("ss://", ""):
            user_info = parsed.username or ""
            # ممکنه base64 باشه
            try:
                decoded = base64.b64decode(user_info + "==").decode()
                method, password = decoded.split(":", 1)
            except:
                method, password = user_info.split(":", 1) if ":" in user_info else ("aes-256-gcm", user_info)
            return {
                "protocol": "shadowsocks",
                "method": method,
                "password": password,
                "address": parsed.hostname or "",
                "port": parsed.port or 443,
                "name": parsed.fragment or "",
            }
        else:
            b64 = uri.replace("ss://", "").split("#")[0]
            b64 += "=" * (4 - len(b64) % 4) if len(b64) % 4 else ""
            decoded = base64.b64decode(b64).decode()
            method_pass, server = decoded.rsplit("@", 1)
            method, password = method_pass.split(":", 1)
            host, port = server.rsplit(":", 1)
            return {
                "protocol": "shadowsocks",
                "method": method,
                "password": password,
                "address": host,
                "port": int(port),
                "name": "",
            }
    except:
        return None


# ═══════════════════════════════════════════
#  ساخت کانفیگ Xray JSON
# ═══════════════════════════════════════════

def build_xray_config(parsed: dict, socks_port: int) -> dict:
    """ساخت فایل کانفیگ xray برای یک پروکسی خاص"""
    config = {
        "log": {"loglevel": "error"},
        "inbounds": [{
            "tag": "socks-in",
            "port": socks_port,
            "listen": "127.0.0.1",
            "protocol": "socks",
            "settings": {"auth": "noauth", "udp": True}
        }],
        "outbounds": []
    }

    proto = parsed["protocol"]

    if proto == "vmess":
        outbound = {
            "tag": "proxy",
            "protocol": "vmess",
            "settings": {
                "vnext": [{
                    "address": parsed["address"],
                    "port": parsed["port"],
                    "users": [{
                        "id": parsed["uuid"],
                        "alterId": parsed["alter_id"],
                        "security": parsed["security"],
                    }]
                }]
            },
            "streamSettings": _build_stream(parsed)
        }

    elif proto == "vless":
        user = {"id": parsed["uuid"], "encryption": "none"}
        if parsed.get("flow"):
            user["flow"] = parsed["flow"]
        outbound = {
            "tag": "proxy",
            "protocol": "vless",
            "settings": {
                "vnext": [{
                    "address": parsed["address"],
                    "port": parsed["port"],
                    "users": [user]
                }]
            },
            "streamSettings": _build_stream(parsed)
        }

    elif proto == "trojan":
        outbound = {
            "tag": "proxy",
            "protocol": "trojan",
            "settings": {
                "servers": [{
                    "address": parsed["address"],
                    "port": parsed["port"],
                    "password": parsed["password"],
                }]
            },
            "streamSettings": _build_stream(parsed)
        }

    elif proto == "shadowsocks":
        outbound = {
            "tag": "proxy",
            "protocol": "shadowsocks",
            "settings": {
                "servers": [{
                    "address": parsed["address"],
                    "port": parsed["port"],
                    "method": parsed["method"],
                    "password": parsed["password"],
                }]
            }
        }
    else:
        return None

    config["outbounds"] = [outbound, {"tag": "direct", "protocol": "freedom"}]
    return config


def _build_stream(parsed: dict) -> dict:
    """ساخت streamSettings"""
    ss = {"network": parsed.get("network", "tcp")}
    net = ss["network"]

    # TLS
    security = parsed.get("security", parsed.get("tls", ""))
    if security in ("tls", "xtls"):
        ss["security"] = "tls"
        ss["tlsSettings"] = {
            "serverName": parsed.get("sni", parsed.get("host", "")),
            "allowInsecure": True,
        }
        if parsed.get("fp"):
            ss["tlsSettings"]["fingerprint"] = parsed["fp"]
    elif security == "reality":
        ss["security"] = "reality"
        ss["realitySettings"] = {
            "serverName": parsed.get("sni", ""),
            "publicKey": parsed.get("pbk", ""),
            "shortId": parsed.get("sid", ""),
            "fingerprint": parsed.get("fp", "chrome"),
        }

    # WebSocket
    if net == "ws":
        ss["wsSettings"] = {
            "path": parsed.get("path", "/"),
            "headers": {"Host": parsed.get("host", "")} if parsed.get("host") else {}
        }
    # gRPC
    elif net == "grpc":
        ss["grpcSettings"] = {"serviceName": parsed.get("path", "")}
    # TCP with HTTP
    elif net == "tcp" and parsed.get("host"):
        ss["tcpSettings"] = {
            "header": {
                "type": "http",
                "request": {
                    "path": [parsed.get("path", "/")],
                    "headers": {"Host": [parsed.get("host", "")]}
                }
            }
        }

    return ss


# ═══════════════════════════════════════════
#  تست کانفیگ
# ═══════════════════════════════════════════

def test_single_config(uri: str, socks_port: int) -> dict:
    """تست یک کانفیگ — برگرداندن {uri, ping, speed, ok}"""
    result = {"uri": uri, "ping": 99999, "speed": 0, "ok": False, "name": ""}

    # پارس
    if uri.startswith("vmess://"):
        parsed = parse_vmess(uri)
    elif uri.startswith("vless://"):
        parsed = parse_vless(uri)
    elif uri.startswith("trojan://"):
        parsed = parse_trojan(uri)
    elif uri.startswith("ss://"):
        parsed = parse_ss(uri)
    else:
        return result

    if not parsed:
        return result

    result["name"] = parsed.get("name", "")[:40]

    # ساخت کانفیگ xray
    xray_conf = build_xray_config(parsed, socks_port)
    if not xray_conf:
        return result

    conf_path = os.path.join(cfg.DATA_DIR, f"xray_test_{socks_port}.json")
    proc = None

    try:
        # نوشتن کانفیگ
        with open(conf_path, "w") as f:
            json.dump(xray_conf, f)

        # اجرای xray
        proc = subprocess.Popen(
            [cfg.XRAY_BIN, "run", "-c", conf_path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(1.5)  # صبر برای بالا اومدن

        if proc.poll() is not None:
            return result

        # تست اتصال
        proxy_handler = urllib.request.ProxyHandler({
            "http": f"socks5h://127.0.0.1:{socks_port}",
            "https": f"socks5h://127.0.0.1:{socks_port}",
        })
        opener = urllib.request.build_opener(proxy_handler)

        start = time.time()
        req = urllib.request.Request(
            cfg.PROXY_TEST_URL,
            headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
        )
        with opener.open(req, timeout=cfg.PROXY_TEST_TIMEOUT) as resp:
            data = resp.read()
            elapsed = time.time() - start

        ping_ms = int(elapsed * 1000)
        speed_kbps = len(data) / elapsed / 1024 if elapsed > 0 else 0

        result["ping"] = ping_ms
        result["speed"] = round(speed_kbps)
        result["ok"] = ping_ms <= cfg.PROXY_MAX_PING

    except Exception:
        pass
    finally:
        if proc and proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=3)
            except:
                proc.kill()
        try:
            os.remove(conf_path)
        except:
            pass

    return result


def test_configs_batch(uris: list, max_workers: int = None) -> list:
    """تست دسته‌ای کانفیگ‌ها"""
    if not max_workers:
        max_workers = cfg.MAX_CONCURRENT_TESTS

    good = []
    total = len(uris)
    port = cfg.XRAY_SOCKS_PORT_START

    print(f"\n  🧪 تست {total} کانفیگ (حداکثر {max_workers} همزمان)...")

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {}
        for i, uri in enumerate(uris):
            p = port + (i % (cfg.XRAY_SOCKS_PORT_END - cfg.XRAY_SOCKS_PORT_START))
            futures[executor.submit(test_single_config, uri, p)] = uri

        done = 0
        for future in as_completed(futures):
            done += 1
            try:
                res = future.result()
                if res["ok"]:
                    good.append(res)
                    status = f"✅ {res['ping']}ms"
                else:
                    status = "❌"
                if done % 10 == 0 or res["ok"]:
                    print(f"    [{done}/{total}] {status} {res.get('name', '')[:30]}")
            except:
                pass

    print(f"\n  📊 نتیجه: {len(good)} از {total} سالم")
    return good


# ═══════════════════════════════════════════
#  شروع/توقف پروکسی فعلی
# ═══════════════════════════════════════════

def start_proxy(config_entry: dict, socks_port: int) -> subprocess.Popen:
    """شروع یک پروکسی xray روی پورت مشخص"""
    uri = config_entry["uri"]

    if uri.startswith("vmess://"):
        parsed = parse_vmess(uri)
    elif uri.startswith("vless://"):
        parsed = parse_vless(uri)
    elif uri.startswith("trojan://"):
        parsed = parse_trojan(uri)
    elif uri.startswith("ss://"):
        parsed = parse_ss(uri)
    else:
        return None

    if not parsed:
        return None

    xray_conf = build_xray_config(parsed, socks_port)
    if not xray_conf:
        return None

    conf_path = os.path.join(cfg.DATA_DIR, f"xray_active_{socks_port}.json")
    with open(conf_path, "w") as f:
        json.dump(xray_conf, f)

    proc = subprocess.Popen(
        [cfg.XRAY_BIN, "run", "-c", conf_path],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    time.sleep(1.5)

    if proc.poll() is not None:
        return None

    return proc


def stop_proxy(state: ProxyState):
    """متوقف کردن پروکسی فعلی"""
    if state.current_process and state.current_process.poll() is None:
        state.current_process.terminate()
        try:
            state.current_process.wait(timeout=3)
        except:
            state.current_process.kill()
    state.current_process = None
    state.current_port = None
    state.current_config = None


def switch_proxy(state: ProxyState) -> bool:
    """سویچ به پروکسی جدید"""
    stop_proxy(state)

    config_entry = state.get_available_config()
    if not config_entry:
        print("  ⚠️ هیچ کانفیگ آماده‌ای نیست!")
        return False

    port = random.randint(cfg.XRAY_SOCKS_PORT_START, cfg.XRAY_SOCKS_PORT_END)
    proc = start_proxy(config_entry, port)

    if proc:
        state.current_process = proc
        state.current_port = port
        state.current_config = config_entry
        state.mark_used(config_entry["uri"])
        name = config_entry.get("name", "")[:30]
        print(f"  🔄 پروکسی جدید: :{port} | {config_entry.get('ping', '?')}ms | {name}")
        return True
    else:
        print(f"  ❌ شکست در شروع پروکسی")
        return False


def get_current_proxy() -> str:
    """آدرس پروکسی فعلی (socks5://127.0.0.1:PORT)"""
    state = get_proxy_state()
    if state.current_port:
        return f"socks5h://127.0.0.1:{state.current_port}"
    return None


# ═══════════════════════════════════════════
#  لوپ اصلی مدیریت پروکسی (Thread موازی)
# ═══════════════════════════════════════════

def proxy_manager_loop():
    """
    لوپ اصلی مدیریت پروکسی:
    1. هر ۵ ساعت: دانلود + تست کانفیگ‌های جدید
    2. هر ۱۰ دقیقه: سویچ پروکسی
    """
    state = get_proxy_state()
    last_refresh = 0
    last_switch = 0

    print("\n" + "═" * 60)
    print("  🔒 مدیریت پروکسی Xray شروع شد")
    print("═" * 60)

    while state.running:
        now = time.time()

        # ── آپدیت لیست کانفیگ‌ها (هر ۵ ساعت) ──
        if now - last_refresh > cfg.PROXY_REFRESH_INTERVAL or not state.whitelist:
            print(f"\n  🔄 [{datetime.now().strftime('%H:%M')}] آپدیت لیست کانفیگ‌ها...")

            uris = fetch_configs()
            if uris:
                state.all_configs = uris
                # فقط کانفیگ‌های جدید رو تست کن
                existing_uris = {c["uri"] for c in state.whitelist}
                new_uris = [u for u in uris if u not in existing_uris]

                if new_uris:
                    # نمونه‌برداری تصادفی (حداکثر ۵۰ تا)
                    sample = random.sample(new_uris, min(50, len(new_uris)))
                    results = test_configs_batch(sample)
                    for r in results:
                        state.whitelist.append(r)

                # حذف وایت‌لیست‌های خیلی قدیمی (نگه‌داشتن حداکثر ۱۰۰ تا)
                state.whitelist.sort(key=lambda x: x.get("ping", 99999))
                state.whitelist = state.whitelist[:100]
                state.save_state()

                print(f"  📊 وایت‌لیست: {len(state.whitelist)} کانفیگ سالم")

            # پاکسازی کول‌داون‌های قدیمی (بیش از ۴۸ ساعت)
            old = [k for k, v in state.used_configs.items() if now - v > 48 * 3600]
            for k in old:
                del state.used_configs[k]
            state.save_state()

            last_refresh = now

        # ── سویچ پروکسی (هر ۱۰ دقیقه) ──
        if now - last_switch > cfg.PROXY_SWITCH_INTERVAL or not state.current_port:
            if state.whitelist:
                switch_proxy(state)
                last_switch = now
            else:
                print("  ⏳ منتظر تست کانفیگ‌ها...")

        time.sleep(10)  # هر ۱۰ ثانیه چک کن

    stop_proxy(state)
    print("  🛑 مدیریت پروکسی متوقف شد")


def start_proxy_manager_thread() -> threading.Thread:
    """شروع مدیریت پروکسی در Thread جداگانه"""
    t = threading.Thread(target=proxy_manager_loop, daemon=True, name="ProxyManager")
    t.start()
    return t


# ═══════════════════════════════════════════
#  CLI مستقل
# ═══════════════════════════════════════════

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="مدیریت پروکسی Xray")
    parser.add_argument("--test", action="store_true", help="فقط تست کانفیگ‌ها")
    parser.add_argument("--fetch", action="store_true", help="فقط دانلود کانفیگ‌ها")
    parser.add_argument("--run", action="store_true", help="اجرای مدیریت کامل")
    parser.add_argument("--status", action="store_true", help="وضعیت وایت‌لیست")
    args = parser.parse_args()

    if args.fetch:
        configs = fetch_configs()
        with open(cfg.PROXY_CONFIGS_FILE, "w") as f:
            f.write("\n".join(configs))
        print(f"ذخیره شد: {cfg.PROXY_CONFIGS_FILE}")

    elif args.test:
        configs = fetch_configs()
        sample = random.sample(configs, min(30, len(configs)))
        results = test_configs_batch(sample)
        state = get_proxy_state()
        state.whitelist = results
        state.save_state()

    elif args.status:
        state = get_proxy_state()
        print(f"وایت‌لیست: {len(state.whitelist)} کانفیگ")
        for c in state.whitelist[:10]:
            print(f"  {c.get('ping', '?')}ms | {c.get('name', '')[:40]}")

    elif args.run:
        def signal_handler(sig, frame):
            state = get_proxy_state()
            state.running = False
        signal.signal(signal.SIGINT, signal_handler)
        proxy_manager_loop()

    else:
        parser.print_help()

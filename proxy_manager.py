"""
🔒 مدیریت پروکسی Xray — نسخه ۲
═══════════════════════════════════
- تست همه کانفیگ‌ها (نه فقط ۵۰ تا)
- فاز ۱: تست پینگ سریع (فیلتر اولیه)
- فاز ۲: تست واقعی روی ترب
- بلک‌لیست IP‌های بلاک‌شده ترب
- مرتب‌سازی بر اساس کیفیت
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

TOROB_BLOCK_MARKERS = ["آیا شما یک ربات هستید", "ربات", "<title>"]


# ═══════════════════════════════════════════
#  وضعیت پروکسی — Thread-safe
# ═══════════════════════════════════════════

class ProxyState:
    def __init__(self):
        self.lock = threading.Lock()
        self.current_port = None
        self.current_config = None
        self.current_process = None
        self.whitelist = []
        self.blacklist = set()
        self.used_configs = {}
        self.all_configs = []
        self.running = True
        self.ready_event = threading.Event()
        self._load_state()

    def _config_hash(self, config_uri: str) -> str:
        return hashlib.md5(config_uri.encode()).hexdigest()[:12]

    def _load_state(self):
        try:
            if os.path.exists(cfg.PROXY_WHITELIST_FILE):
                with open(cfg.PROXY_WHITELIST_FILE, "r") as f:
                    self.whitelist = json.load(f)
        except:
            self.whitelist = []
        try:
            if os.path.exists(cfg.PROXY_USED_FILE):
                with open(cfg.PROXY_USED_FILE, "r") as f:
                    data = json.load(f)
                    self.used_configs = data.get("used", {})
                    self.blacklist = set(data.get("blacklist", []))
        except:
            self.used_configs = {}
            self.blacklist = set()

    def save_state(self):
        with self.lock:
            try:
                with open(cfg.PROXY_WHITELIST_FILE, "w") as f:
                    json.dump(self.whitelist, f, indent=2)
                with open(cfg.PROXY_USED_FILE, "w") as f:
                    json.dump({"used": self.used_configs, "blacklist": list(self.blacklist)}, f, indent=2)
            except Exception as e:
                print(f"  ⚠️ خطا در ذخیره: {e}")

    def mark_used(self, config_uri: str):
        h = self._config_hash(config_uri)
        with self.lock:
            self.used_configs[h] = time.time()
        self.save_state()

    def mark_blocked(self, config_uri: str):
        """ترب این IP رو بلاک کرده — حذف و بلک‌لیست"""
        h = self._config_hash(config_uri)
        with self.lock:
            self.blacklist.add(h)
            self.whitelist = [c for c in self.whitelist if self._config_hash(c["uri"]) != h]
        self.save_state()
        print(f"  🚫 بلک‌لیست شد (ترب بلاک کرده)")

    def is_on_cooldown(self, config_uri: str) -> bool:
        h = self._config_hash(config_uri)
        if h in self.blacklist:
            return True
        last = self.used_configs.get(h, 0)
        return (time.time() - last) < cfg.PROXY_COOLDOWN

    def get_available_config(self):
        with self.lock:
            available = [
                c for c in self.whitelist
                if not self.is_on_cooldown(c["uri"])
                and self._config_hash(c["uri"]) not in self.blacklist
            ]
            if not available:
                available = [
                    c for c in self.whitelist
                    if self._config_hash(c["uri"]) not in self.blacklist
                ]
                available.sort(key=lambda c: self.used_configs.get(self._config_hash(c["uri"]), 0))
            if available:
                return random.choice(available[:5])
        return None


_proxy_state = None
def get_proxy_state() -> ProxyState:
    global _proxy_state
    if _proxy_state is None:
        _proxy_state = ProxyState()
    return _proxy_state


# ═══════════════════════════════════════════
#  دانلود کانفیگ‌ها
# ═══════════════════════════════════════════

def fetch_configs() -> list:
    all_uris = []
    for url in cfg.PROXY_CONFIG_URLS:
        try:
            print(f"  📥 {url[:60]}...")
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                text = resp.read().decode("utf-8", errors="ignore")
                count = 0
                for line in text.splitlines():
                    line = line.strip()
                    if any(line.startswith(p) for p in ["vmess://", "vless://", "ss://", "trojan://"]):
                        all_uris.append(line)
                        count += 1
                print(f"    ✅ {count} کانفیگ")
        except Exception as e:
            print(f"    ❌ {e}")
    unique = list(set(all_uris))
    print(f"\n  📊 مجموع: {len(unique)} یکتا")
    return unique


# ═══════════════════════════════════════════
#  پارس URI‌ها
# ═══════════════════════════════════════════

def parse_uri(uri: str) -> dict:
    try:
        if uri.startswith("vmess://"):
            return _parse_vmess(uri)
        elif uri.startswith("vless://"):
            return _parse_vless(uri)
        elif uri.startswith("trojan://"):
            return _parse_trojan(uri)
        elif uri.startswith("ss://"):
            return _parse_ss(uri)
    except:
        pass
    return None

def _parse_vmess(uri):
    b64 = uri.replace("vmess://", "")
    b64 += "=" * (4 - len(b64) % 4) if len(b64) % 4 else ""
    d = json.loads(base64.b64decode(b64).decode("utf-8", errors="ignore"))
    return {"protocol": "vmess", "address": d.get("add",""), "port": int(d.get("port",443)),
            "uuid": d.get("id",""), "alter_id": int(d.get("aid",0)), "security": d.get("scy","auto"),
            "network": d.get("net","tcp"), "tls": d.get("tls",""), "sni": d.get("sni",d.get("host","")),
            "host": d.get("host",""), "path": d.get("path",""), "name": d.get("ps","")}

def _parse_vless(uri):
    from urllib.parse import urlparse, parse_qs
    p = urlparse(uri); q = parse_qs(p.query)
    return {"protocol": "vless", "uuid": p.username or "", "address": p.hostname or "",
            "port": p.port or 443, "security": q.get("security",["none"])[0],
            "network": q.get("type",["tcp"])[0], "sni": q.get("sni",[""])[0],
            "host": q.get("host",[""])[0], "path": q.get("path",[""])[0],
            "flow": q.get("flow",[""])[0], "fp": q.get("fp",[""])[0],
            "pbk": q.get("pbk",[""])[0], "sid": q.get("sid",[""])[0], "name": p.fragment or ""}

def _parse_trojan(uri):
    from urllib.parse import urlparse, parse_qs
    p = urlparse(uri); q = parse_qs(p.query)
    return {"protocol": "trojan", "password": p.username or "", "address": p.hostname or "",
            "port": p.port or 443, "sni": q.get("sni",[""])[0], "network": q.get("type",["tcp"])[0],
            "host": q.get("host",[""])[0], "path": q.get("path",[""])[0], "name": p.fragment or ""}

def _parse_ss(uri):
    from urllib.parse import urlparse
    p = urlparse(uri)
    if "@" in uri.replace("ss://",""):
        ui = p.username or ""
        try:
            dec = base64.b64decode(ui + "==").decode()
            m, pw = dec.split(":", 1)
        except:
            m, pw = (ui.split(":",1) if ":" in ui else ("aes-256-gcm", ui))
        return {"protocol":"shadowsocks","method":m,"password":pw,"address":p.hostname or "",
                "port":p.port or 443,"name":p.fragment or ""}
    b64 = uri.replace("ss://","").split("#")[0]
    b64 += "=" * (4 - len(b64) % 4) if len(b64) % 4 else ""
    dec = base64.b64decode(b64).decode()
    mp, srv = dec.rsplit("@",1); m, pw = mp.split(":",1); h, pt = srv.rsplit(":",1)
    return {"protocol":"shadowsocks","method":m,"password":pw,"address":h,"port":int(pt),"name":""}


# ═══════════════════════════════════════════
#  ساخت کانفیگ Xray
# ═══════════════════════════════════════════

def build_xray_config(parsed: dict, socks_port: int) -> dict:
    cfg_json = {"log":{"loglevel":"error"},
        "inbounds":[{"tag":"socks-in","port":socks_port,"listen":"127.0.0.1",
                     "protocol":"socks","settings":{"auth":"noauth","udp":True}}],
        "outbounds":[]}
    pr = parsed["protocol"]
    if pr == "vmess":
        ob = {"tag":"proxy","protocol":"vmess","settings":{"vnext":[{"address":parsed["address"],
              "port":parsed["port"],"users":[{"id":parsed["uuid"],"alterId":parsed["alter_id"],
              "security":parsed["security"]}]}]},"streamSettings":_stream(parsed)}
    elif pr == "vless":
        u = {"id":parsed["uuid"],"encryption":"none"}
        if parsed.get("flow"): u["flow"] = parsed["flow"]
        ob = {"tag":"proxy","protocol":"vless","settings":{"vnext":[{"address":parsed["address"],
              "port":parsed["port"],"users":[u]}]},"streamSettings":_stream(parsed)}
    elif pr == "trojan":
        ob = {"tag":"proxy","protocol":"trojan","settings":{"servers":[{"address":parsed["address"],
              "port":parsed["port"],"password":parsed["password"]}]},"streamSettings":_stream(parsed)}
    elif pr == "shadowsocks":
        ob = {"tag":"proxy","protocol":"shadowsocks","settings":{"servers":[{"address":parsed["address"],
              "port":parsed["port"],"method":parsed["method"],"password":parsed["password"]}]}}
    else:
        return None
    cfg_json["outbounds"] = [ob, {"tag":"direct","protocol":"freedom"}]
    return cfg_json

def _stream(p):
    ss = {"network": p.get("network","tcp")}
    sec = p.get("security", p.get("tls",""))
    if sec in ("tls","xtls"):
        ss["security"] = "tls"
        ss["tlsSettings"] = {"serverName":p.get("sni",p.get("host","")),"allowInsecure":True}
        if p.get("fp"): ss["tlsSettings"]["fingerprint"] = p["fp"]
    elif sec == "reality":
        ss["security"] = "reality"
        ss["realitySettings"] = {"serverName":p.get("sni",""),"publicKey":p.get("pbk",""),
                                  "shortId":p.get("sid",""),"fingerprint":p.get("fp","chrome")}
    if ss["network"] == "ws":
        ss["wsSettings"] = {"path":p.get("path","/"),"headers":{"Host":p.get("host","")} if p.get("host") else {}}
    elif ss["network"] == "grpc":
        ss["grpcSettings"] = {"serviceName":p.get("path","")}
    return ss


# ═══════════════════════════════════════════
#  Xray اجرا/توقف
# ═══════════════════════════════════════════

def _launch_xray(uri, socks_port):
    parsed = parse_uri(uri)
    if not parsed: return None, None
    xc = build_xray_config(parsed, socks_port)
    if not xc: return None, None
    cp = os.path.join(cfg.DATA_DIR, f"xray_{socks_port}.json")
    with open(cp,"w") as f: json.dump(xc,f)
    proc = subprocess.Popen([cfg.XRAY_BIN,"run","-c",cp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    if proc.poll() is not None:
        try: os.remove(cp)
        except: pass
        return None, None
    return proc, cp

def _kill_xray(proc, cp):
    if proc and proc.poll() is None:
        proc.terminate()
        try: proc.wait(timeout=3)
        except: proc.kill()
    try: os.remove(cp)
    except: pass


# ═══════════════════════════════════════════
#  فاز ۱: تست پینگ
# ═══════════════════════════════════════════

def test_ping(uri, socks_port):
    """فاز ۱: فقط تست اتصال — بدون ترب!"""
    result = {"uri":uri, "ping":99999, "ok":False, "blocked":False, "name":""}
    parsed = parse_uri(uri)
    if not parsed: return result
    result["name"] = parsed.get("name","")[:40]

    proc, cp = _launch_xray(uri, socks_port)
    if not proc: return result

    try:
        ph = urllib.request.ProxyHandler({"http":f"socks5h://127.0.0.1:{socks_port}",
                                          "https":f"socks5h://127.0.0.1:{socks_port}"})
        opener = urllib.request.build_opener(ph)
        start = time.time()
        # ⚠️ سایت بی‌طرف — ترب رو نسوزون!
        req = urllib.request.Request("https://www.gstatic.com/generate_204",
            headers={"User-Agent":"Mozilla/5.0"})
        with opener.open(req, timeout=cfg.PROXY_TEST_TIMEOUT) as resp:
            resp.read()
            elapsed = time.time() - start

        ping = int(elapsed * 1000)
        result["ping"] = ping
        result["ok"] = ping <= cfg.PROXY_MAX_PING
    except:
        pass
    finally:
        _kill_xray(proc, cp)
    return result


# ═══════════════════════════════════════════
#  فاز ۲: تست واقعی ترب
# ═══════════════════════════════════════════

def test_torob_real(uri, socks_port):
    result = {"uri":uri, "ping":99999, "speed_kbps":0, "ok":False, "blocked":False, "name":"", "products":0}
    parsed = parse_uri(uri)
    if not parsed: return result
    result["name"] = parsed.get("name","")[:40]

    proc, cp = _launch_xray(uri, socks_port)
    if not proc: return result

    try:
        ph = urllib.request.ProxyHandler({"http":f"socks5h://127.0.0.1:{socks_port}",
                                          "https":f"socks5h://127.0.0.1:{socks_port}"})
        opener = urllib.request.build_opener(ph)
        start = time.time()
        req = urllib.request.Request(
            "https://api.torob.com/v4/base-product/search/?q=%DA%AF%D9%88%D8%B4%DB%8C&page=0",
            headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                     "Accept":"application/json","Referer":"https://torob.com/"})
        with opener.open(req, timeout=12) as resp:
            data = resp.read()
            elapsed = time.time() - start

        text = data.decode("utf-8", errors="ignore")
        if any(m in text for m in TOROB_BLOCK_MARKERS):
            result["blocked"] = True
            return result

        j = json.loads(text)
        if j.get("count", 0) > 0:
            result["ok"] = True
            result["ping"] = int(elapsed * 1000)
            result["speed_kbps"] = round(len(data)/elapsed/1024) if elapsed > 0 else 0
            result["products"] = j["count"]
    except:
        pass
    finally:
        _kill_xray(proc, cp)
    return result


# ═══════════════════════════════════════════
#  تست ۲ فازی کامل
# ═══════════════════════════════════════════

def test_all_configs(uris, max_workers=None):
    if not max_workers:
        max_workers = cfg.MAX_CONCURRENT_TESTS
    state = get_proxy_state()

    # فیلتر بلک‌لیست
    clean = [u for u in uris if state._config_hash(u) not in state.blacklist]
    print(f"\n  {'═'*55}")
    print(f"  🧪 فاز ۱: تست پینگ {len(clean)} کانفیگ ({max_workers} همزمان)")
    print(f"  {'═'*55}")

    ping_ok = []
    blocked_count = 0
    port_base = cfg.XRAY_SOCKS_PORT_START

    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        futs = {}
        for i, uri in enumerate(clean):
            p = port_base + (i % (cfg.XRAY_SOCKS_PORT_END - cfg.XRAY_SOCKS_PORT_START))
            futs[ex.submit(test_ping, uri, p)] = uri

        done = 0
        for f in as_completed(futs):
            done += 1
            try:
                r = f.result()
                if r.get("blocked"):
                    blocked_count += 1
                    state.blacklist.add(state._config_hash(r["uri"]))
                elif r["ok"]:
                    ping_ok.append(r)
                if done % 50 == 0 or (r["ok"] and len(ping_ok) <= 10):
                    print(f"    [{done}/{len(clean)}] ✅ {len(ping_ok)} سالم | 🚫 {blocked_count} بلاک")
            except:
                pass

    print(f"\n  📊 فاز ۱: {len(ping_ok)} سالم | 🚫 {blocked_count} بلاک‌شده | ❌ {len(clean)-len(ping_ok)-blocked_count} خطا")
    if not ping_ok:
        return []

    ping_ok.sort(key=lambda x: x["ping"])

    # ── فاز ۲ ──
    top_n = min(20, len(ping_ok))
    tops = ping_ok[:top_n]
    print(f"\n  {'═'*55}")
    print(f"  🔬 فاز ۲: تست واقعی ترب — فقط {top_n} بهترین")
    print(f"  {'═'*55}")

    verified = []
    with ThreadPoolExecutor(max_workers=min(3, max_workers)) as ex:
        futs = {}
        for i, c in enumerate(tops):
            p = port_base + (i % (cfg.XRAY_SOCKS_PORT_END - cfg.XRAY_SOCKS_PORT_START))
            futs[ex.submit(test_torob_real, c["uri"], p)] = c

        for f in as_completed(futs):
            try:
                r = f.result()
                if r.get("blocked"):
                    state.blacklist.add(state._config_hash(r["uri"]))
                    print(f"    🚫 بلاک: {r.get('name','')[:30]}")
                elif r["ok"]:
                    verified.append(r)
                    print(f"    ✅ {r['ping']}ms | {r['speed_kbps']}kb/s | {r['products']} محصول | {r.get('name','')[:25]}")
            except:
                pass

    verified.sort(key=lambda x: (x["ping"], -x.get("speed_kbps",0)))
    state.save_state()

    print(f"\n  {'═'*55}")
    print(f"  📊 نتیجه نهایی: {len(verified)} تأیید | 🚫 {len(state.blacklist)} بلک‌لیست")
    if verified:
        print(f"\n  🏆 ۵ بهترین:")
        for i, v in enumerate(verified[:5]):
            print(f"    {i+1}. {v['ping']}ms | {v['speed_kbps']}kb/s | {v.get('name','')[:40]}")
    print(f"  {'═'*55}")

    verified_uris = {v["uri"] for v in verified}
    rest = [p for p in ping_ok if p["uri"] not in verified_uris]
    return verified + rest


# ═══════════════════════════════════════════
#  شروع/توقف/سویچ پروکسی
# ═══════════════════════════════════════════

def start_proxy(config_entry, socks_port):
    parsed = parse_uri(config_entry["uri"])
    if not parsed: return None
    xc = build_xray_config(parsed, socks_port)
    if not xc: return None
    cp = os.path.join(cfg.DATA_DIR, f"xray_active.json")
    with open(cp,"w") as f: json.dump(xc,f)
    proc = subprocess.Popen([cfg.XRAY_BIN,"run","-c",cp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    if proc.poll() is not None: return None
    return proc

def stop_proxy(state):
    if state.current_process and state.current_process.poll() is None:
        state.current_process.terminate()
        try: state.current_process.wait(timeout=3)
        except: state.current_process.kill()
    state.current_process = None
    state.current_port = None
    state.current_config = None

def switch_proxy(state=None):
    if state is None: state = get_proxy_state()
    stop_proxy(state)
    for attempt in range(5):
        ce = state.get_available_config()
        if not ce:
            print("  ⚠️ هیچ کانفیگ آماده نیست!")
            return False
        port = random.randint(cfg.XRAY_SOCKS_PORT_START, cfg.XRAY_SOCKS_PORT_END)
        proc = start_proxy(ce, port)
        if proc:
            state.current_process = proc
            state.current_port = port
            state.current_config = ce
            state.mark_used(ce["uri"])
            print(f"  🔄 پروکسی: :{port} | {ce.get('ping','?')}ms | {ce.get('name','')[:30]}")
            return True
    return False

def get_current_proxy():
    s = get_proxy_state()
    return f"socks5h://127.0.0.1:{s.current_port}" if s.current_port else None


# ═══════════════════════════════════════════
#  لوپ اصلی
# ═══════════════════════════════════════════

def proxy_manager_loop():
    state = get_proxy_state()
    last_refresh = 0
    last_switch = 0

    print(f"\n  {'═'*50}")
    print(f"  🔒 مدیریت پروکسی Xray v2")
    print(f"  {'═'*50}")

    # ── اگه وایت‌لیست از قبل هست، فوری وصل شو ──
    if state.whitelist:
        print(f"  📋 وایت‌لیست موجود: {len(state.whitelist)} کانفیگ")
        if switch_proxy(state):
            state.ready_event.set()
            last_switch = time.time()
            print(f"  ✅ پروکسی آماده — کراول شروع میشه!")
            last_refresh = time.time()  # تست رو بنداز ۱ ساعت بعد

    while state.running:
        now = time.time()

        if now - last_refresh > cfg.PROXY_REFRESH_INTERVAL or not state.whitelist:
            print(f"\n  🔄 [{datetime.now().strftime('%H:%M')}] آپدیت...")
            uris = fetch_configs()
            if uris:
                state.all_configs = uris
                results = test_all_configs(uris)
                if results:
                    state.whitelist = results[:200]
                    state.save_state()
            # پاکسازی قدیمی
            old = [k for k,v in state.used_configs.items() if now-v > 48*3600]
            for k in old: del state.used_configs[k]
            state.save_state()
            last_refresh = now

        if now - last_switch > cfg.PROXY_SWITCH_INTERVAL or not state.current_port:
            if state.whitelist:
                if switch_proxy(state):
                    state.ready_event.set()
                last_switch = now

        time.sleep(10)

    stop_proxy(state)
    print("  🛑 پروکسی متوقف شد")

def start_proxy_manager_thread():
    t = threading.Thread(target=proxy_manager_loop, daemon=True, name="ProxyManager")
    t.start()
    return t


if __name__ == "__main__":
    import argparse
    pa = argparse.ArgumentParser()
    pa.add_argument("--test", action="store_true")
    pa.add_argument("--run", action="store_true")
    pa.add_argument("--status", action="store_true")
    pa.add_argument("--workers", type=int, default=15)
    args = pa.parse_args()

    if args.test:
        configs = fetch_configs()
        results = test_all_configs(configs, max_workers=args.workers)
        s = get_proxy_state(); s.whitelist = results[:200]; s.save_state()
    elif args.status:
        s = get_proxy_state()
        print(f"  وایت: {len(s.whitelist)} | بلک: {len(s.blacklist)}")
        for c in s.whitelist[:10]:
            print(f"    {c.get('ping','?')}ms | {c.get('speed_kbps','?')}kb/s | {c.get('name','')[:40]}")
    elif args.run:
        signal.signal(signal.SIGINT, lambda s,f: setattr(get_proxy_state(), 'running', False))
        proxy_manager_loop()
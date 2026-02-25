"""
🛒 کراولر حرفه‌ای ترب — v4.4.1
═══════════════════════════════════
- پردازش موازی محصولات (قابل تنظیم)
- لاگ کامل با زمان‌بندی دقیق (فایل + ترمینال)
- پول پروکسی: TCP 1000 ترد + تست سرعت 20 ترد
- بکاپ = همه TCP فعال (~35,000)
- کش تماس فروشگاه بر اساس shop_id (80%+ صرفه‌جویی)
- retry هوشمند | ناقص = retry بعدی | کامل = skip
- جایگزینی موازی: 10 بکاپ همزمان تست
- انتخاب رندم کاندیدها (تنوع هر ری‌استارت)
- رفرش خودکار هر 2 ساعت
"""
import os, sys, json, time, csv, random, signal, re, subprocess, threading, socket
import base64, urllib.request, urllib.parse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as cfg
from user_agents import get_random_headers

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SUBS_FILE = os.path.join(SCRIPT_DIR, "subscriptions.txt")
WHITELIST_FILE = os.path.join(SCRIPT_DIR, "data", "proxy_whitelist.json")
CONTACT_CACHE_FILE = os.path.join(SCRIPT_DIR, "data", "contact_cache.json")

BASE_HTTP_PORT   = 11800
POOL_SIZE        = 10
XRAY_BIN         = os.environ.get("XRAY_BIN", "/opt/torob-crawler/xray/xray")
CONFIG_DIR       = "/tmp/xray_crawler_configs"
CURL_CHROME      = "/usr/local/bin/curl_chrome116"
USE_CURL_IMPERSONATE = os.path.isfile(CURL_CHROME)
REFRESH_INTERVAL = 7200

TCP_TIMEOUT       = 2
TCP_WORKERS       = 1000
SUB_WORKERS       = 30
SUB_TIMEOUT       = 12
SPEED_WORKERS     = 20
SPEED_CANDIDATES  = 500
SPEED_DL_URL      = "https://httpbin.org/bytes/51200"
SPEED_TIMEOUT     = 8

PAGE_RETRY        = 3
RETRY_WAIT        = 60
DETAIL_RETRY      = 2
PARALLEL_PRODUCTS = 1

BLOCK_SIGNS = ["ربات", "robot", "captcha", "<!DOCTYPE", "<html", "آیا شما یک ربات هستید"]

# ═══════════════════════════════════════════
#  لاگ
# ═══════════════════════════════════════════
LOG_FILE = os.path.join(SCRIPT_DIR, "data", "crawl.log")

def log(msg, level="INFO"):
    ts = datetime.now().strftime("%H:%M:%S")
    icons = {"INFO": "ℹ️", "OK": "✅", "WARN": "⚠️", "ERR": "❌", "SPEED": "🚀",
             "NET": "🔌", "PROG": "📊", "CACHE": "💾", "PARA": "⚡"}
    line = f"  [{ts}] {icons.get(level, '•')} {msg}"
    print(line, flush=True)
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] [{level}] {msg}\n")
    except: pass

def load_subscription_urls():
    if not os.path.exists(SUBS_FILE): log(f"{SUBS_FILE} نیست!", "ERR"); return []
    with open(SUBS_FILE, "r") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]

# ═══════════════════════════════════════════
#  کش تماس فروشگاه (thread-safe)
# ═══════════════════════════════════════════
class ShopContactCache:
    def __init__(self):
        self.cache = {}; self.hits = 0; self.misses = 0; self.lock = threading.Lock()
        self._load()
    def _load(self):
        try:
            if os.path.exists(CONTACT_CACHE_FILE):
                with open(CONTACT_CACHE_FILE, "r") as f: self.cache = json.load(f)
                log(f"کش تماس: {len(self.cache)} فروشگاه", "CACHE")
        except: pass
    def save(self):
        with self.lock:
            try:
                with open(CONTACT_CACHE_FILE, "w") as f: json.dump(self.cache, f, ensure_ascii=False)
            except: pass
    def get(self, key):
        with self.lock:
            if key in self.cache: self.hits += 1; return self.cache[key]
            return None
    def put(self, key, data):
        with self.lock: self.misses += 1; self.cache[key] = data
    def stats(self):
        with self.lock:
            total = self.hits + self.misses
            pct = self.hits * 100 // total if total > 0 else 0
            return f"{len(self.cache)} فروشگاه | {self.hits} کش/{self.misses} fetch ({pct}% صرفه‌جویی)"

# ═══════════════════════════════════════════
#  پارسرها
# ═══════════════════════════════════════════
def parse_proxy_url(url):
    try:
        if url.startswith("vless://"): return _parse_vless(url)
        elif url.startswith("vmess://"): return _parse_vmess(url)
        elif url.startswith("trojan://"): return _parse_trojan(url)
        elif url.startswith("ss://"): return _parse_ss(url)
    except: pass
    return None

def _parse_vless(url):
    u = url.replace("vless://", ""); name = ""
    if "#" in u: u, name = u.rsplit("#", 1); name = urllib.parse.unquote(name)
    uh, *qp = u.split("?", 1); qs = qp[0] if qp else ""
    uid, hp = uh.split("@", 1); hp = hp.split("/")[0]; host, port = hp.rsplit(":", 1)
    p = urllib.parse.parse_qs(qs)
    return {"protocol":"vless","uuid":uid,"address":host,"port":int(port),"name":name,
        "security":p.get("security",["none"])[0],"type":p.get("type",["tcp"])[0],
        "host":p.get("host",[""])[0],"path":p.get("path",[""])[0],
        "sni":p.get("sni",[""])[0],"fp":p.get("fp",[""])[0],
        "alpn":p.get("alpn",[""])[0],"encryption":p.get("encryption",["none"])[0],
        "flow":p.get("flow",[""])[0],"pbk":p.get("pbk",[""])[0],
        "sid":p.get("sid",[""])[0],"spx":p.get("spx",[""])[0]}

def _parse_vmess(url):
    raw = url.replace("vmess://", "")
    if "#" in raw: raw = raw.split("#")[0]
    try: d = json.loads(base64.b64decode(raw + "==").decode("utf-8"))
    except: return None
    return {"protocol":"vmess","uuid":d.get("id",""),"address":d.get("add",""),
        "port":int(d.get("port",443)),"name":d.get("ps",""),
        "security":d.get("tls","none"),"type":d.get("net","tcp"),
        "host":d.get("host",""),"path":d.get("path",""),
        "sni":d.get("sni",""),"aid":int(d.get("aid",0))}

def _parse_trojan(url):
    u = url.replace("trojan://", ""); name = ""
    if "#" in u: u, name = u.rsplit("#", 1); name = urllib.parse.unquote(name)
    ph, *qp = u.split("?", 1); qs = qp[0] if qp else ""
    pw, hp = ph.split("@", 1); hp = hp.split("/")[0]; host, port = hp.rsplit(":", 1)
    p = urllib.parse.parse_qs(qs)
    return {"protocol":"trojan","password":pw,"address":host,"port":int(port),
        "name":name,"security":p.get("security",["tls"])[0],
        "type":p.get("type",["tcp"])[0],"host":p.get("host",[""])[0],
        "path":p.get("path",[""])[0],"sni":p.get("sni",[host])[0]}

def _parse_ss(url):
    u = url.replace("ss://", ""); name = ""
    if "#" in u: u, name = u.rsplit("#", 1); name = urllib.parse.unquote(name)
    if "@" in u:
        ep, hp = u.split("@", 1)
        try: d = base64.b64decode(ep + "==").decode("utf-8"); method, password = d.split(":", 1)
        except: return None
        hp = hp.split("/")[0]; host, port = hp.rsplit(":", 1)
    else:
        try: d = base64.b64decode(u + "==").decode("utf-8"); mp, hp = d.rsplit("@", 1); method, password = mp.split(":", 1); hp = hp.split("/")[0]; host, port = hp.rsplit(":", 1)
        except: return None
    return {"protocol":"shadowsocks","method":method,"password":password,"address":host,"port":int(port),"name":name}

# ═══════════════════════════════════════════
#  Xray
# ═══════════════════════════════════════════
def build_xray_config(config, http_port):
    ob = _build_outbound(config)
    if not ob: return None
    return {"log":{"loglevel":"none"},
        "inbounds":[{"tag":"http-in","port":http_port,"listen":"127.0.0.1","protocol":"http","settings":{}}],
        "outbounds":[ob,{"tag":"direct","protocol":"freedom","settings":{}}]}

def _build_outbound(c):
    p = c["protocol"]
    if p == "vless":
        users = [{"id":c["uuid"],"encryption":c.get("encryption","none")}]
        if c.get("flow"): users[0]["flow"] = c["flow"]
        return {"tag":"proxy","protocol":"vless","settings":{"vnext":[{"address":c["address"],"port":c["port"],"users":users}]},"streamSettings":_build_stream(c)}
    elif p == "vmess":
        return {"tag":"proxy","protocol":"vmess","settings":{"vnext":[{"address":c["address"],"port":c["port"],"users":[{"id":c["uuid"],"alterId":c.get("aid",0),"security":"auto"}]}]},"streamSettings":_build_stream(c)}
    elif p == "trojan":
        return {"tag":"proxy","protocol":"trojan","settings":{"servers":[{"address":c["address"],"port":c["port"],"password":c["password"]}]},"streamSettings":_build_stream(c)}
    elif p == "shadowsocks":
        return {"tag":"proxy","protocol":"shadowsocks","settings":{"servers":[{"address":c["address"],"port":c["port"],"method":c["method"],"password":c["password"]}]}}
    return None

def _build_stream(c):
    s = {"network":c.get("type","tcp")}; sec = c.get("security","none")
    if sec == "tls":
        s["security"] = "tls"; t = {"allowInsecure":True}
        if c.get("sni"): t["serverName"] = c["sni"]
        if c.get("alpn"): t["alpn"] = c["alpn"].split(",")
        if c.get("fp"): t["fingerprint"] = c["fp"]
        s["tlsSettings"] = t
    elif sec == "reality":
        s["security"] = "reality"; r = {"show":False}
        if c.get("sni"): r["serverName"] = c["sni"]
        if c.get("fp"): r["fingerprint"] = c["fp"]
        if c.get("pbk"): r["publicKey"] = c["pbk"]
        if c.get("sid"): r["shortId"] = c["sid"]
        if c.get("spx"): r["spiderX"] = c["spx"]
        s["realitySettings"] = r
    n = c.get("type","tcp")
    if n == "ws":
        w = {}
        if c.get("path"): w["path"] = c["path"]
        if c.get("host"): w["headers"] = {"Host":c["host"]}
        s["wsSettings"] = w
    elif n == "grpc":
        g = {}
        if c.get("path"): g["serviceName"] = c["path"]
        s["grpcSettings"] = g
    return s

# ═══════════════════════════════════════════
#  TCP Ping
# ═══════════════════════════════════════════
def tcp_ping(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM); s.settimeout(TCP_TIMEOUT)
        t0 = time.time(); r = s.connect_ex((host, port)); t1 = time.time(); s.close()
        return round((t1 - t0) * 1000) if r == 0 else None
    except: return None

def tcp_test_batch(configs):
    results = []; lock = threading.Lock(); done = [0]; total = len(configs); start = time.time()
    stop_mon = threading.Event()
    def monitor():
        while not stop_mon.is_set():
            time.sleep(1)
            with lock: d = done[0]; r = len(results)
            el = time.time() - start; rate = d / el if el > 0 else 0
            eta = (total - d) / rate if rate > 0 else 0
            print(f"\r    ⚡ [{d*100//total:>3}%] {d:>6}/{total} | {r} فعال | {rate:.0f}/s | ETA: {eta:.0f}s   ", end="", flush=True)
    mon = threading.Thread(target=monitor, daemon=True); mon.start()
    def test(cfg):
        ping = tcp_ping(cfg["address"], cfg["port"])
        with lock:
            done[0] += 1
            if ping is not None: results.append((cfg, ping))
    with ThreadPoolExecutor(max_workers=TCP_WORKERS) as pool: pool.map(test, configs)
    stop_mon.set(); mon.join(timeout=2)
    print(f"\r    ✅ {total}/{total} | {len(results)} فعال | {time.time()-start:.1f}s                    ")
    return results

# ═══════════════════════════════════════════
#  curl
# ═══════════════════════════════════════════
def curl_request(url, proxy_port=None, timeout=10):
    pa = f'--proxy http://127.0.0.1:{proxy_port}' if proxy_port else ''
    if USE_CURL_IMPERSONATE:
        cmd = (f'{CURL_CHROME} -s --max-time {timeout} {pa} '
            f'-H "Accept: application/json, text/plain, */*" '
            f'-H "Accept-Language: fa-IR,fa;q=0.9,en-US;q=0.8,en;q=0.7" '
            f'-H "Origin: https://torob.com" '
            f'-H "Referer: https://torob.com/search?query=" '
            f'"{url}"')
    else:
        ua = get_random_headers().get("User-Agent", "Mozilla/5.0")
        cmd = (f'curl -s --max-time {timeout} {pa} '
            f'-H "User-Agent: {ua}" '
            f'-H "Accept: application/json, text/plain, */*" '
            f'-H "Origin: https://torob.com" -H "Referer: https://torob.com/search?query=" '
            f'"{url}"')
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout + 5)
    if r.returncode != 0: raise Exception(f"curl err {r.returncode}")
    if not r.stdout.strip(): raise Exception("Empty")
    return r.stdout

def is_blocked(text):
    if not text: return True
    for s in BLOCK_SIGNS:
        if s in text[:500]: return True
    return False

# ═══════════════════════════════════════════
#  تست سرعت
# ═══════════════════════════════════════════
def speed_test_one(cfg, tcp_ms, temp_port):
    cp = os.path.join(CONFIG_DIR, f"xray_sp_{temp_port}.json")
    xc = build_xray_config(cfg, temp_port)
    if not xc: return None
    with open(cp, "w") as f: json.dump(xc, f)
    proc = None
    try:
        proc = subprocess.Popen([XRAY_BIN, "run", "-c", cp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.0)
        if proc.poll() is not None: return None
        t0 = time.time()
        cmd = f'curl_chrome116 -s --max-time {SPEED_TIMEOUT} --proxy http://127.0.0.1:{temp_port} "https://httpbin.org/ip"'
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=SPEED_TIMEOUT + 3)
        delay_ms = round((time.time() - t0) * 1000)
        if r.returncode != 0 or "origin" not in r.stdout.lower(): return None
        t0 = time.time()
        cmd2 = f'curl_chrome116 -s --max-time {SPEED_TIMEOUT} --proxy http://127.0.0.1:{temp_port} -o /dev/null -w "%{{size_download}}" "{SPEED_DL_URL}"'
        r2 = subprocess.run(cmd2, shell=True, capture_output=True, text=True, timeout=SPEED_TIMEOUT + 3)
        dl_time = time.time() - t0
        try: dl_bytes = int(r2.stdout.strip())
        except: dl_bytes = 0
        speed_kbps = round(dl_bytes / 1024 / dl_time) if dl_time > 0 and dl_bytes > 0 else 0
        speed_penalty = max(0, 500 - speed_kbps)
        score = round(tcp_ms * 0.2 + delay_ms * 0.4 + speed_penalty * 0.4, 1)
        return {"config": cfg, "tcp_ping": tcp_ms, "delay": delay_ms, "speed": speed_kbps, "score": score}
    except: return None
    finally:
        if proc:
            try: proc.terminate(); proc.wait(timeout=2)
            except:
                try: proc.kill()
                except: pass

def speed_test_batch(candidates):
    ranked = []; lock = threading.Lock(); done = [0]; total = len(candidates); start = time.time()
    port_base = BASE_HTTP_PORT + POOL_SIZE + 200
    def do_test(args):
        idx, cfg, tcp_ms = args
        result = speed_test_one(cfg, tcp_ms, port_base + idx)
        with lock:
            done[0] += 1
            if result: ranked.append(result)
            print(f"\r    🚀 [{done[0]}/{total}] {len(ranked)} موفق | {time.time()-start:.0f}s   ", end="", flush=True)
    tasks = [(i, cfg, tcp_ms) for i, (cfg, tcp_ms) in enumerate(candidates)]
    with ThreadPoolExecutor(max_workers=SPEED_WORKERS) as pool: pool.map(do_test, tasks)
    print(f"\r    ✅ {total}/{total} | {len(ranked)} موفق | {time.time()-start:.1f}s                    ")
    ranked.sort(key=lambda x: x["score"])
    return ranked

def print_speed_table(ranked):
    print(f"\n  {'━'*82}")
    print(f"  📊 جدول سرعت — Score کمتر = بهتر")
    print(f"  {'━'*82}")
    print(f"  {'#':>3} │ {'پروتکل':>6} │ {'نام/آدرس':<26} │ {'Ping':>6} │ {'Delay':>7} │ {'Speed':>9} │ {'Score':>7}")
    print(f"  {'─'*82}")
    for i, item in enumerate(ranked[:40]):
        cfg = item["config"]; name = (cfg.get("name","") or cfg["address"])[:24]
        proto = cfg["protocol"][:5]
        if i < POOL_SIZE: mk = "🟢"
        elif i < POOL_SIZE + 15: mk = "🟡"
        else: mk = "⚪"
        spd = f"{item['speed']} KB/s" if item['speed'] > 0 else "—"
        print(f"  {mk}{i+1:>2} │ {proto:>6} │ {name:<26} │ {item['tcp_ping']:>4}ms │ {item['delay']:>5}ms │ {spd:>9} │ {item['score']:>7}")
    print(f"  {'━'*82}\n")

# ═══════════════════════════════════════════
#  ProxySlot
# ═══════════════════════════════════════════
class ProxySlot:
    def __init__(self, sid):
        self.slot_id = sid; self.http_port = BASE_HTTP_PORT + sid
        self.process = None; self.config = None; self.name = ""
        self.alive = False; self.blocked = False; self.req_count = 0; self.fail_count = 0
    def start(self, config):
        self.stop(); self.config = config; self.name = config.get("name", config["address"])[:40]
        cp = os.path.join(CONFIG_DIR, f"xray_{self.slot_id}.json")
        xc = build_xray_config(config, self.http_port)
        if not xc: return False
        with open(cp, "w") as f: json.dump(xc, f)
        try:
            self.process = subprocess.Popen([XRAY_BIN, "run", "-c", cp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(1.0)
            if self.process.poll() is not None: self.process = None; return False
            self.alive = True; self.blocked = False; self.req_count = 0; self.fail_count = 0; return True
        except: return False
    def stop(self):
        self.alive = False; self.blocked = False
        if self.process:
            try: self.process.terminate(); self.process.wait(timeout=2)
            except:
                try: self.process.kill()
                except: pass
            self.process = None
    def mark_blocked(self): self.blocked = True; self.alive = False

# ═══════════════════════════════════════════
#  ProxyPool
# ═══════════════════════════════════════════
class ProxyPool:
    def __init__(self):
        self.slots = [ProxySlot(i) for i in range(POOL_SIZE)]
        self.backup = []; self.backup_idx = 0; self.idx = 0
        self.lock = threading.Lock(); self.building = False
        self.replace_count = 0
        os.makedirs(CONFIG_DIR, exist_ok=True)

    def _fetch_one(self, url):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=SUB_TIMEOUT) as resp:
                raw = resp.read().decode("utf-8", errors="ignore").strip()
            try: lines = base64.b64decode(raw).decode("utf-8", errors="ignore").strip().split("\n")
            except: lines = raw.split("\n")
            return [c for c in (parse_proxy_url(l.strip()) for l in lines if l.strip()) if c]
        except: return []

    def fetch_all_configs(self):
        sub_urls = load_subscription_urls()
        if not sub_urls: return []
        log(f"دانلود {len(sub_urls)} سابسکریپشن ({SUB_WORKERS} ترد)...", "NET")
        t0 = time.time(); all_cfgs = []; ok = fail = 0; lock = threading.Lock()
        def fetch(url):
            nonlocal ok, fail
            cfgs = self._fetch_one(url)
            with lock:
                if cfgs: all_cfgs.extend(cfgs); ok += 1
                else: fail += 1
        with ThreadPoolExecutor(max_workers=SUB_WORKERS) as pool: pool.map(fetch, sub_urls)
        log(f"دانلود: {ok} موفق / {fail} خطا | {len(all_cfgs)} خام | {time.time()-t0:.1f}s", "OK")
        return all_cfgs

    def load_whitelist(self):
        cfgs = []
        if os.path.exists(WHITELIST_FILE):
            try:
                with open(WHITELIST_FILE, "r") as f: items = json.load(f)
                for item in items:
                    uri = item.get("uri", "")
                    if uri:
                        parsed = parse_proxy_url(uri)
                        if parsed: cfgs.append(parsed)
                if cfgs: log(f"وایت‌لیست: {len(cfgs)}", "OK")
            except: pass
        return cfgs

    def _replace_slot(self, slot):
        """جایگزینی موازی: ۱۰ بکاپ همزمان تست"""
        t0 = time.time()
        with self.lock: backups = list(self.backup)
        if not backups: return False
        port_base = 12500 + slot.slot_id * 10

        for round_num in range(10):
            batch = []
            with self.lock:
                for _ in range(10):
                    if not backups: break
                    ci = self.backup_idx % len(backups); self.backup_idx += 1
                    item = backups[ci]
                    cfg = item["config"] if isinstance(item, dict) else item
                    batch.append(cfg)
            if not batch: break

            winner = [None]; wlock = threading.Lock()
            def test_one(args):
                idx, cfg = args
                if winner[0]: return
                port = port_base + idx
                cp = os.path.join(CONFIG_DIR, f"xray_repl_{port}.json")
                xc = build_xray_config(cfg, port)
                if not xc: return
                with open(cp, "w") as f: json.dump(xc, f)
                proc = None
                try:
                    proc = subprocess.Popen([XRAY_BIN, "run", "-c", cp], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    time.sleep(1.0)
                    if proc.poll() is not None: return
                    cmd = f'curl_chrome116 -s --max-time 5 --proxy http://127.0.0.1:{port} "https://httpbin.org/ip"'
                    r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=8)
                    if r.returncode == 0 and "origin" in r.stdout.lower():
                        with wlock:
                            if not winner[0]: winner[0] = cfg
                except: pass
                finally:
                    if proc:
                        try: proc.terminate(); proc.wait(timeout=2)
                        except:
                            try: proc.kill()
                            except: pass

            threads = []
            for i, cfg in enumerate(batch):
                t = threading.Thread(target=test_one, args=((i, cfg),))
                t.start(); threads.append(t)
            for t in threads: t.join(timeout=15)

            if winner[0]:
                if slot.start(winner[0]):
                    slot.alive = True; slot.blocked = False
                    self.replace_count += 1
                    elapsed = round(time.time() - t0, 1)
                    log(f"🔄 اسلات {slot.slot_id} → {slot.name} ({elapsed}s, دور {round_num+1}, تعویض #{self.replace_count})", "OK")
                    return True
                slot.stop()

        elapsed = round(time.time() - t0, 1)
        log(f"💀 اسلات {slot.slot_id} جایگزین نشد ({elapsed}s, ۱۰ دور)", "ERR")
        return False

    def get_slot(self):
        with self.lock: alive = [s for s in self.slots if s.alive and not s.blocked]
        if not alive: return None
        with self.lock: idx = self.idx % len(alive); self.idx += 1
        return alive[idx]

    def mark_blocked(self, slot):
        slot.mark_blocked()
        threading.Thread(target=self._replace_slot, args=(slot,), daemon=True).start()

    def mark_failed(self, slot):
        slot.fail_count += 1
        if slot.fail_count >= 3:
            slot.mark_blocked()
            threading.Thread(target=self._replace_slot, args=(slot,), daemon=True).start()

    def alive_count(self):
        return sum(1 for s in self.slots if s.alive and not s.blocked)

    def wait_for_alive(self, timeout=300):
        start = time.time()
        while time.time() - start < timeout:
            if self.alive_count() > 0: return True
            time.sleep(5)
        return False

    def status(self):
        alive = self.alive_count()
        return f"🟢{alive} | بکاپ:{len(self.backup)} | تعویض:{self.replace_count}"

    def build(self):
        if self.building: return
        self.building = True; build_start = time.time()
        print(f"\n  {'━'*60}")
        log("شروع ساخت پول پروکسی", "INFO")
        print(f"  {'━'*60}")

        log("═══ مرحله ۱/۴: جمع‌آوری ═══", "INFO")
        all_cfgs = self.load_whitelist(); all_cfgs.extend(self.fetch_all_configs())
        if not all_cfgs: log("هیچ کانفیگی نیست!", "ERR"); self.building = False; return

        log("═══ مرحله ۲/۴: حذف تکراری ═══", "INFO")
        seen = set(); unique = []
        for c in all_cfgs:
            key = f"{c['address']}:{c['port']}"
            if key not in seen: seen.add(key); unique.append(c)
        all_cfgs = unique; log(f"{len(all_cfgs)} یکتا", "OK")

        log(f"═══ مرحله ۳/۴: TCP Ping ({TCP_WORKERS} ترد) ═══", "NET")
        tcp_results = tcp_test_batch(all_cfgs)
        if not tcp_results: log("هیچ سرور فعالی نیست!", "ERR"); self.building = False; return
        random.shuffle(tcp_results)  # رندم برای تنوع هر ری‌استارت
        log(f"{len(tcp_results)} فعال از {len(all_cfgs)}", "OK")
        print(f"\n    ⚡ Top 10:")
        for i, (cfg, ping) in enumerate(tcp_results[:10]):
            print(f"      {i+1:>2}. {ping:>4}ms │ {cfg['protocol'][:5]} │ {(cfg.get('name','') or cfg['address'])[:40]}")
        print()

        n_cand = min(SPEED_CANDIDATES, len(tcp_results))
        log(f"═══ مرحله ۴/۴: تست سرعت ({n_cand} کاندید, {SPEED_WORKERS} ترد) ═══", "SPEED")
        ranked = speed_test_batch(tcp_results[:n_cand])
        if not ranked: log("هیچ پروکسی کار نکرد!", "ERR"); self.building = False; return
        print_speed_table(ranked)

        log(f"پر کردن {POOL_SIZE} اسلات...", "INFO")
        for s in self.slots: s.stop()
        filled = 0; used = set()
        for i, item in enumerate(ranked):
            if filled >= POOL_SIZE: break
            slot = self.slots[filled]
            if slot.start(item["config"]):
                slot.alive = True; slot.blocked = False; used.add(i); filled += 1
                log(f"اسلات {slot.slot_id}: ping={item['tcp_ping']}ms delay={item['delay']}ms speed={item['speed']}KB/s", "OK")

        speed_backup = [ranked[i] for i in range(len(ranked)) if i not in used]
        tcp_backup = [{"config": cfg, "tcp_ping": ping, "delay": 0, "speed": 0, "score": 9999}
                      for cfg, ping in tcp_results if ping < 500]
        used_keys = set()
        for item in ranked: used_keys.add(f"{item['config']['address']}:{item['config']['port']}")
        tcp_backup = [item for item in tcp_backup
                      if f"{item['config']['address']}:{item['config']['port']}" not in used_keys]
        random.shuffle(tcp_backup)

        with self.lock:
            self.backup = speed_backup + tcp_backup
            self.backup_idx = 0

        log(f"پول آماده! {self.alive_count()} اسلات | {len(speed_backup)} سریع + {len(tcp_backup)} TCP = {len(self.backup)} بکاپ | {time.time()-build_start:.0f}s", "OK")
        print(f"  {'━'*60}\n")
        self.building = False

    def refresh_loop(self):
        while True:
            time.sleep(REFRESH_INTERVAL)
            log(f"⏰ رفرش خودکار ({REFRESH_INTERVAL//3600}h) — {self.status()}", "INFO")
            self.build()

    def stop_all(self):
        for s in self.slots: s.stop()

# ═══════════════════════════════════════════
#  API GET
# ═══════════════════════════════════════════
def api_get(pool, url, params=None, max_attempts=50):
    if params:
        qs = urllib.parse.urlencode(params, safe=",")
        full_url = f"{url}{'&' if '?' in url else '?'}{qs}"
    else: full_url = url
    for attempt in range(max_attempts):
        slot = pool.get_slot()
        if not slot:
            log(f"پروکسی نیست! صبر... ({attempt+1}) — {pool.status()}", "WARN")
            if not pool.wait_for_alive(timeout=120):
                log("rebuild...", "ERR"); pool.build()
                if pool.alive_count() == 0: return None
            continue
        try:
            raw = curl_request(full_url, proxy_port=slot.http_port, timeout=cfg.REQUEST_TIMEOUT)
            if is_blocked(raw):
                pool.mark_blocked(slot); time.sleep(random.uniform(1, 3)); continue
            slot.fail_count = 0; slot.req_count += 1; return json.loads(raw)
        except json.JSONDecodeError:
            pool.mark_failed(slot); time.sleep(random.uniform(2, 5))
        except subprocess.TimeoutExpired:
            pool.mark_failed(slot); time.sleep(random.uniform(2, 5))
        except:
            pool.mark_failed(slot); time.sleep(random.uniform(2, 5))
    return None

# ═══════════════════════════════════════════
#  State (thread-safe)
# ═══════════════════════════════════════════
class CrawlState:
    def __init__(self):
        self.completed_queries = set()
        self.partial_queries = {}
        self.current_query = None
        self.total_products = self.total_online = self.total_instore = self.total_contacts = 0
        self.lock = threading.Lock()
        self._load()
    def _load(self):
        try:
            if os.path.exists(cfg.CRAWL_STATE_FILE):
                with open(cfg.CRAWL_STATE_FILE, "r") as f:
                    d = json.load(f)
                    self.completed_queries = set(d.get("completed", []))
                    self.partial_queries = d.get("partial", {})
                    self.total_products = d.get("total_products", 0)
                    self.total_online = d.get("total_online", 0)
                    self.total_instore = d.get("total_instore", 0)
                    self.total_contacts = d.get("total_contacts", 0)
        except: pass
    def save(self):
        with self.lock:
            with open(cfg.CRAWL_STATE_FILE, "w") as f:
                json.dump({"completed": list(self.completed_queries), "partial": self.partial_queries,
                    "current": self.current_query,
                    "total_products": self.total_products, "total_online": self.total_online,
                    "total_instore": self.total_instore, "total_contacts": self.total_contacts,
                    "last_update": datetime.now().isoformat()}, f, ensure_ascii=False, indent=2)
    def mark_done(self, q):
        with self.lock:
            self.completed_queries.add(q)
            if q in self.partial_queries: del self.partial_queries[q]
        self.save()
    def mark_partial(self, q, last_page):
        with self.lock:
            self.partial_queries[q] = {"last_page": last_page, "time": datetime.now().isoformat()}
        self.save()
    def is_done(self, q):
        with self.lock: return q in self.completed_queries
    def get_start_page(self, q):
        with self.lock:
            if q in self.partial_queries: return self.partial_queries[q].get("last_page", 0)
            return 0
    def add_counts(self, products=0, online=0, instore=0, contacts=0):
        with self.lock:
            self.total_products += products
            self.total_online += online
            self.total_instore += instore
            self.total_contacts += contacts

# ═══════════════════════════════════════════
#  Saver (thread-safe)
# ═══════════════════════════════════════════
class IncrementalSaver:
    def __init__(self, prefix="torob_pro"):
        self.prefix = prefix; self.files = {}; self.lock = threading.Lock(); self._init()
    def _init(self):
        specs = {
            "products": ["ردیف","کلمه جستجو","نام محصول","قیمت","فروشگاه","لینک"],
            "online": ["کلمه جستجو","نام محصول","فروشگاه","شناسه","شهر","قیمت","گارانتی","امتیاز","لینک خرید"],
            "instore": ["کلمه جستجو","نام محصول","فروشگاه","شهر","قیمت","تلفن","تلفن ۲","پیامرسان","لینک پیامرسان","آدرس کامل","عرض جغرافیایی","طول جغرافیایی","ساعت کاری","تصاویر"],
            "contacts": ["فروشگاه","شناسه","شهر","تلفن","تلفن ۲","پیامرسان","لینک پیامرسان","آدرس","عرض جغرافیایی","طول جغرافیایی","ساعت کاری","تصاویر"],
        }
        for name, headers in specs.items():
            path = os.path.join(cfg.DATA_DIR, f"{self.prefix}_{name}.csv"); self.files[name] = path
            if not os.path.exists(path):
                with open(path, "w", encoding="utf-8-sig", newline="") as f: csv.writer(f).writerow(headers)
    def append(self, key, row):
        with self.lock:
            with open(self.files[key], "a", encoding="utf-8-sig", newline="") as f: csv.writer(f).writerow(row)
    def append_many(self, key, rows):
        with self.lock:
            with open(self.files[key], "a", encoding="utf-8-sig", newline="") as f:
                w = csv.writer(f)
                for r in rows: w.writerow(r)

class KeywordDiscoverer:
    def __init__(self): self.discovered = set(); self.existing = set(); self.lock = threading.Lock(); self._load()
    def _load(self):
        try:
            with open(cfg.CATEGORIES_FILE, "r", encoding="utf-8") as f:
                for l in f:
                    l = l.strip()
                    if l and not l.startswith("#"): self.existing.add(l)
        except: pass
        try:
            if os.path.exists(cfg.DISCOVERED_KEYWORDS_FILE):
                with open(cfg.DISCOVERED_KEYWORDS_FILE, "r", encoding="utf-8") as f:
                    for l in f:
                        l = l.strip()
                        if l and not l.startswith("#"): self.discovered.add(l)
        except: pass
    def analyze(self, query, names):
        with self.lock:
            for name in names:
                for m in re.findall(r'[\u0600-\u06FF]+\s+[\u06F0-\u06F9۰-۹0-9]+(?:\s*[\u0600-\u06FF]*)?', name):
                    if m not in self.existing and m not in self.discovered and len(m) > 3: self.discovered.add(m)
                for e in re.findall(r'[A-Za-z]+\s+[A-Za-z0-9]+(?:\s+[A-Za-z0-9]+)?', name):
                    if len(e) > 5 and e.lower() != query.lower(): self.discovered.add(e)
    def save(self):
        with self.lock:
            with open(cfg.DISCOVERED_KEYWORDS_FILE, "w", encoding="utf-8") as f:
                f.write(f"# {datetime.now().strftime('%Y-%m-%d %H:%M')} | {len(self.discovered)} کلمه\n\n")
                for kw in sorted(self.discovered): f.write(kw + "\n")

# ═══════════════════════════════════════════
#  پردازش یک محصول (برای اجرای موازی)
# ═══════════════════════════════════════════
def process_one_product(product, query, pool, saver, state, known_contacts,
                        known_lock, shop_cache, pcnt, pcnt_lock):
    """یک محصول کامل: detail + online + instore + contact"""
    name_fa = product.get("name1", "")
    price = product.get("price", 0)
    shop_text = product.get("shop_text", "")
    web_url = product.get("web_client_absolute_url", "")
    more_info_url = product.get("more_info_url", "")

    with pcnt_lock:
        pcnt[0] += 1
        row_num = pcnt[0]

    saver.append("products", [row_num, query, name_fa, price, shop_text,
        f"https://torob.com{web_url}" if web_url else ""])
    state.add_counts(products=1)

    result = {"name": name_fa, "online": 0, "instore": 0, "contacts": 0}

    if not more_info_url:
        return result

    details = None
    for retry in range(DETAIL_RETRY):
        details = api_get(pool, more_info_url)
        if details: break
        time.sleep(10)
    if not details:
        return result

    # آنلاین
    oi = details.get("products_info", {})
    ol = oi.get("result", []) if isinstance(oi, dict) else []
    if ol:
        rows = [[query, name_fa, s.get("shop_name","?"), s.get("shop_id",""),
            s.get("shop_name2",""), s.get("price",0), s.get("name2",""),
            s.get("shop_score",""), s.get("page_url","")] for s in ol]
        saver.append_many("online", rows)
        state.add_counts(online=len(rows))
        result["online"] = len(rows)

    # حضوری + تماس
    ii = details.get("products_in_store_info", {})
    il = ii.get("result", []) if isinstance(ii, dict) else []
    if il and cfg.FETCH_CONTACT_INFO:
        for s in il:
            sn = s.get("shop_name","?"); si = s.get("shop_id","")
            sc = s.get("shop_name2",""); sp = s.get("price",0); cu = s.get("page_url","")
            ph = ph2 = mp = mt = ml = ad = la = lo = hr = im = ""
            cache_key = f"shop_{si}" if si else cu
            if cu:
                cached = shop_cache.get(cache_key)
                if cached:
                    ct = cached
                else:
                    ct = None
                    for retry in range(DETAIL_RETRY):
                        ct = api_get(pool, cu)
                        if ct: break
                        time.sleep(10)
                    if ct: shop_cache.put(cache_key, ct)
                if ct:
                    ph = ct.get("phone","") or ""; ph2 = ct.get("second_phone","") or ""
                    mp = ct.get("messenger_phone","") or ""; mt = ct.get("messenger_type","") or ""
                    ml = ct.get("messenger_link","") or ""; ad = ct.get("address","") or ""
                    hr = ct.get("working_hours_msg","") or ""; im = ", ".join(ct.get("images", []))
                    co = ct.get("coordinates", {})
                    if co: la = co.get("lat",""); lo = co.get("lon","")
                if not cached: time.sleep(random.uniform(*cfg.DELAY_CONTACT))
            ms = f"{mt}: {mp}" if mp else ""
            saver.append("instore", [query, name_fa, sn, sc, sp, ph, ph2, ms, ml, ad, la, lo, hr, im])
            state.add_counts(instore=1)
            result["instore"] += 1
            ck = f"{si}_{ph}"
            with known_lock:
                if ck not in known_contacts and ph:
                    known_contacts.add(ck)
                    saver.append("contacts", [sn, si, sc, ph, ph2, ms, ml, ad, la, lo, hr, im])
                    state.add_counts(contacts=1)
                    result["contacts"] += 1

    return result

# ═══════════════════════════════════════════
#  کراول
# ═══════════════════════════════════════════
def crawl_query(query, pool, saver, discoverer, state, known_contacts, known_lock, pcnt, pcnt_lock, shop_cache):
    query_start = time.time()
    start_page = state.get_start_page(query)
    if start_page > 0:
        log(f"🔍 {query} (ادامه از ص{start_page+1})  |  {pool.status()}", "INFO")
    else:
        log(f"🔍 {query}  |  {pool.status()}", "INFO")
    print(f"  {'='*60}")

    state.current_query = query; names = []; qp = 0; complete = True
    total_online = total_instore = total_contacts = 0

    for page in range(start_page, cfg.MAX_PAGES):
        page_start = time.time()
        data = None
        for retry in range(PAGE_RETRY):
            data = api_get(pool, cfg.TOROB_SEARCH_URL, params={"q": query, "page": page})
            if data: break
            log(f"صفحه {page+1} شکست — retry {retry+1}/{PAGE_RETRY} ({RETRY_WAIT}s)", "WARN")
            time.sleep(RETRY_WAIT)
        if not data:
            log(f"صفحه {page+1} شکست نهایی!", "ERR")
            complete = False; state.mark_partial(query, page); break

        if page == start_page:
            total = data.get("count", 0); log(f"📦 {total} محصول | {(total+9)//10} صفحه", "INFO")
            if total == 0: break
        results = data.get("results", [])
        if not results: break

        # پردازش موازی محصولات
        with ThreadPoolExecutor(max_workers=PARALLEL_PRODUCTS) as executor:
            futures = []
            for product in results:
                f = executor.submit(
                    process_one_product,
                    product, query, pool, saver, state,
                    known_contacts, known_lock, shop_cache, pcnt, pcnt_lock
                )
                futures.append(f)

            for f in as_completed(futures):
                try:
                    r = f.result()
                    if r and r.get("name"):
                        names.append(r["name"])
                        qp += 1
                        total_online += r.get("online", 0)
                        total_instore += r.get("instore", 0)
                        total_contacts += r.get("contacts", 0)
                except Exception as e:
                    log(f"خطا محصول: {e}", "ERR")

        page_sec = round(time.time() - page_start, 1)
        elapsed = round(time.time() - query_start)
        log(f"صفحه {page+1}: {len(results)} محصول در {page_sec}s | جمع: {qp} | ⏱ {elapsed}s | {pool.status()}", "PROG")

        time.sleep(random.uniform(*cfg.DELAY_SEARCH))

    query_sec = round(time.time() - query_start)
    discoverer.analyze(query, names)
    if complete:
        state.mark_done(query)
        log(f"✅ «{query}» کامل! {qp} محصول | 🌐{total_online} 🏬{total_instore} 📞{total_contacts} | ⏱ {query_sec}s | 💾 {shop_cache.stats()}", "OK")
    else:
        state.save()
        log(f"⚠️ «{query}» ناقص ({qp} محصول) — retry بعدی | ⏱ {query_sec}s", "WARN")
    if len(state.completed_queries) % 10 == 0: shop_cache.save()
    return complete

def load_categories():
    with open(cfg.CATEGORIES_FILE, "r", encoding="utf-8") as f:
        return [l.strip() for l in f if l.strip() and not l.startswith("#")]

# ═══════════════════════════════════════════
#  main
# ═══════════════════════════════════════════
def main():
    sc = len(load_subscription_urls())
    print(f"\n{'━'*60}")
    print(f"  🛒  کراولر حرفه‌ای ترب — v4.4.1")
    print(f"  📡 {sc} سابسکریپشن | TCP: {TCP_WORKERS} ترد | Speed: {SPEED_WORKERS} ترد")
    print(f"  🔒 TLS: {'Chrome' if USE_CURL_IMPERSONATE else 'fallback'}")
    print(f"  🧪 httpbin | رفرش {REFRESH_INTERVAL//3600}h | کاندید: {SPEED_CANDIDATES}")
    print(f"  🆕 موازی: {PARALLEL_PRODUCTS} محصول/صفحه | جایگزینی ۱۰× | کش تماس | retry ناقص")
    print(f"  📝 لاگ: {LOG_FILE}")
    print(f"{'━'*60}")
    log("═══ شروع کراولر v4.4.1 ═══", "INFO")

    queries = load_categories()
    state = CrawlState()
    shop_cache = ShopContactCache()
    remaining = [q for q in queries if not state.is_done(q)]
    log(f"{len(queries)} دسته | {len(state.completed_queries)} کامل | {len(state.partial_queries)} ناقص | {len(remaining)} مانده", "INFO")
    if state.total_products > 0:
        log(f"ادامه از قبل: 📦{state.total_products} | 🌐{state.total_online} | 🏬{state.total_instore} | 📞{state.total_contacts}", "INFO")
    if not remaining: log("🎉 همه تکمیل!", "OK"); return

    pool = ProxyPool(); pool.build()
    if pool.alive_count() == 0: log("پروکسی نیست!", "ERR"); return
    threading.Thread(target=pool.refresh_loop, daemon=True).start()

    saver = IncrementalSaver(); discoverer = KeywordDiscoverer()
    known_contacts = set(); known_lock = threading.Lock()
    pcnt = [state.total_products]; pcnt_lock = threading.Lock()
    running = [True]; main_start = time.time()

    def sig_handler(sig, frame):
        log("🛑 توقف...", "WARN"); running[0] = False
        state.save(); discoverer.save(); shop_cache.save(); pool.stop_all(); sys.exit(0)
    signal.signal(signal.SIGINT, sig_handler)

    log(f"🚀 شروع {len(remaining)} دسته", "INFO")
    completed_this_run = 0
    for i, query in enumerate(remaining):
        if not running[0]: break
        tag = "ناقص-retry" if query in state.partial_queries else "جدید"
        elapsed_total = round((time.time() - main_start) / 60, 1)
        rate = completed_this_run / (elapsed_total / 60) if elapsed_total > 0 else 0
        eta_h = (len(remaining) - i) / rate if rate > 0 else 0
        print(f"\n  ── [{i+1}/{len(remaining)}] ({tag}) | ⏱ {elapsed_total}m | {rate:.1f} دسته/h | ETA: {eta_h:.0f}h ──")
        try:
            ok = crawl_query(query, pool, saver, discoverer, state, known_contacts, known_lock, pcnt, pcnt_lock, shop_cache)
            if ok: completed_this_run += 1
        except Exception as e:
            log(f"خطا: {e}", "ERR"); state.save()
        if i < len(remaining) - 1 and running[0]:
            time.sleep(random.uniform(*cfg.DELAY_BETWEEN_QUERIES))

    state.save(); discoverer.save(); shop_cache.save(); pool.stop_all()
    total_min = round((time.time() - main_start) / 60, 1)
    print(f"\n{'━'*60}")
    log(f"📦 {state.total_products} | 🌐 {state.total_online} | 🏬 {state.total_instore} | 📞 {state.total_contacts}", "OK")
    log(f"✅ {len(state.completed_queries)} کامل | ⚠️ {len(state.partial_queries)} ناقص | ⏱ {total_min}m", "INFO")
    log(f"💾 کش: {shop_cache.stats()}", "CACHE")
    log(f"📝 لاگ کامل: {LOG_FILE}", "INFO")
    print(f"{'━'*60}")

if __name__ == "__main__": main()

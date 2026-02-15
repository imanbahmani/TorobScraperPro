"""
🔍 دیباگ لاگین نشان - v2
تلاش برای استخراج توکن از ریسپانس غیراستاندارد
"""
import requests
import uuid
import re
import base64
import json

session = requests.Session()
session.headers.update({
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://neshan.org/maps",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
})

uid = f"web_{uuid.uuid4()}"
url = "https://neshan.org/maps/pwa-api/login/tmp"

print(f"UUID: {uid}")
print(f"URL:  {url}?uuid={uid}\n")

resp = session.get(url, params={"uuid": uid}, allow_redirects=True)

print(f"Status:       {resp.status_code}")
print(f"Content-Type: {resp.headers.get('Content-Type')}")
print(f"Length:       {len(resp.text)} chars")
print(f"First 200:    {repr(resp.text[:200])}")
print()

# Search for eyJ patterns (base64 JSON starts)
print("=" * 60)
print("  Searching for eyJ (base64 JSON) patterns...")
print("=" * 60)

for i, match in enumerate(re.finditer(r'eyJ[A-Za-z0-9+/=_-]{20,}', resp.text)):
    candidate = match.group()
    pos = match.start()
    print(f"\n--- Pattern #{i+1} at position {pos} (len={len(candidate)}) ---")
    print(f"  Start: {candidate[:60]}...")
    
    try:
        padded = candidate + '=' * (-len(candidate) % 4)
        decoded = base64.b64decode(padded).decode('utf-8', errors='replace')
        print(f"  Decoded ({len(decoded)} chars): {decoded[:300]}")
        
        if 'access_token' in decoded or '"token"' in decoded:
            print(f"  >>> CONTAINS TOKEN!")
            
            # Try to extract JWT
            jwt_match = re.search(
                r'"(?:access_token|token)"\s*:\s*"(eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)"',
                decoded
            )
            if jwt_match:
                token = jwt_match.group(1)
                print(f"  JWT Token (first 80): {token[:80]}...")
                print(f"  JWT Token length: {len(token)}")
                
                # Verify JWT structure
                parts = token.split('.')
                print(f"  JWT parts: {len(parts)}")
                for j, part in enumerate(parts[:2]):
                    try:
                        p = part + '=' * (-len(part) % 4)
                        d = base64.b64decode(p).decode('utf-8', errors='replace')
                        print(f"    Part {j}: {d[:150]}")
                    except:
                        pass
            else:
                print(f"  Could not extract JWT with regex from decoded")
    except Exception as e:
        print(f"  Decode error: {e}")

# Also check for JWT directly in text
print(f"\n{'=' * 60}")
print("  Searching for JWT pattern (xxx.xxx.xxx) directly...")
print("=" * 60)
jwt_direct = re.search(r'eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+', resp.text)
if jwt_direct:
    print(f"  Found JWT at position {jwt_direct.start()}: {jwt_direct.group()[:80]}...")
else:
    print(f"  No JWT found directly in response text")

# Check raw bytes
print(f"\n{'=' * 60}")
print("  Raw bytes analysis...")
print("=" * 60)
raw = resp.content
print(f"  Raw length: {len(raw)} bytes")
print(f"  First 20 bytes hex: {raw[:20].hex()}")
print(f"  First 20 bytes: {raw[:20]}")
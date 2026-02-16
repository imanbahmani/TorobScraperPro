"""
🔍 دیباگ لاگین نشان - v3
با فیکس padding مشکل base64
"""
import requests, uuid, re, base64, json

session = requests.Session()
session.headers.update({
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://neshan.org/maps",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
})

uid = f"web_{uuid.uuid4()}"
resp = session.get(
    "https://neshan.org/maps/pwa-api/login/tmp",
    params={"uuid": uid},
    allow_redirects=True,
)

print(f"Status: {resp.status_code} | Length: {len(resp.text)} chars")
print(f"First 100: {repr(resp.text[:100])}\n")

# Find eyJ patterns and try padding fixes
for match in re.finditer(r'eyJ[A-Za-z0-9+/=_-]{50,}', resp.text):
    candidate = match.group()
    print(f"Found eyJ at pos {match.start()}, length={len(candidate)}, mod4={len(candidate)%4}")
    
    for trim in range(4):
        trimmed = candidate[:len(candidate) - trim] if trim > 0 else candidate
        mod = len(trimmed) % 4
        if mod == 1:
            print(f"  trim={trim} → len={len(trimmed)} mod4=1 → SKIP (invalid)")
            continue
        padded = trimmed + '=' * (-mod % 4)
        
        try:
            decoded = base64.urlsafe_b64decode(padded).decode('utf-8', errors='ignore')
            print(f"  trim={trim} → len={len(trimmed)} mod4={mod} → DECODED OK ({len(decoded)} chars)")
            print(f"  Content: {decoded[:300]}...")
            
            if 'access_token' in decoded:
                print(f"\n  ✅ FOUND access_token!")
                # Extract JWT
                jwt_match = re.search(
                    r'(eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+)',
                    decoded
                )
                if jwt_match:
                    token = jwt_match.group(1)
                    print(f"  🔑 JWT Token ({len(token)} chars): {token[:80]}...")
                    
                    # Verify by decoding header
                    header_b64 = token.split('.')[0]
                    header_padded = header_b64 + '=' * (-len(header_b64) % 4)
                    header = base64.urlsafe_b64decode(header_padded).decode()
                    print(f"  JWT Header: {header}")
                else:
                    # fallback
                    val_match = re.search(r'"access_token"\s*:\s*"([^"]+)"', decoded)
                    if val_match:
                        print(f"  🔑 Token (regex): {val_match.group(1)[:80]}...")
                    else:
                        print(f"  ❌ Could not extract token from decoded content")
                break
            else:
                print(f"  (no access_token in decoded)")
        except Exception as e:
            print(f"  trim={trim} → len={len(trimmed)} mod4={mod} → ERROR: {e}")

print("\nDone!")
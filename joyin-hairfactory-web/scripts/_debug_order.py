import re
import requests

html = requests.get("https://fairhairfactory.com/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text
marker = "V tip hair extensions (aka K tip)"
idx = html.find(marker)
chunk = html[max(0, idx - 4000) : idx + 500]
# strip tags for readability
text = re.sub(r"<[^>]+>", "\n", chunk)
lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
for ln in lines[-40:]:
    print(ln[:120])

print("\n--- image urls in order before marker ---")
before = html[max(0, idx - 4000) : idx]
for u in re.findall(r'images/[a-z0-9/_.-]+\.(?:jpg|jpeg|webp|png)', before, re.I):
    print(u)

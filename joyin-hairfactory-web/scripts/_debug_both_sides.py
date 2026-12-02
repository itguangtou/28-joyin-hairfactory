import re
import requests

html = requests.get("https://fairhairfactory.com/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text

markers = {
    "V-Tip": "V tip hair extensions (aka K tip)",
    "Injected": "Injected weft:",
    "Tape weft": "Tape weft:",
    "Flip in": "Flip in hair extensions:",
    "Halo": "Halo weft:",
    "Classical Clip": "Flat clip in hair extensions:",
    "Lace Clip": "Lace clip In Hair",
    "Flat Clip": "sewing clips on the flat weft",
    "Injection Clip": "Injection clip in hair extensions are made",
    "Ponytail": "Ponytail Hair",
    "Customized": "As a direct supplier of hair extensions",
}

for name, marker in markers.items():
    idx = html.find(marker)
    before = html[max(0, idx - 3000) : idx]
    after = html[idx : idx + 3000]
    b_imgs = re.findall(r'images/[a-z0-9/_.-]+\.(?:jpg|jpeg|webp|png)', before, re.I)
    a_imgs = re.findall(r'images/[a-z0-9/_.-]+\.(?:jpg|jpeg|webp|png)', after, re.I)
    print(name)
    print("  before:", b_imgs[-3:] if b_imgs else [])
    print("  after:", a_imgs[:3] if a_imgs else [])
    print()

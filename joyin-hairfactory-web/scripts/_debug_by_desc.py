import re
import requests

BASE = "https://fairhairfactory.com"
html = requests.get(f"{BASE}/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text

# unique description snippets per product
MARKERS = [
    ("V-Tip Hair", "V tip hair extensions (aka K tip)"),
    ("Injected Wefts", "Injected weft:"),
    ("Tape weft", "Tape weft:"),
    ("Flip in hair extensions", "Flip in hair extensions:"),
    ("Halo Weft", "Halo weft:"),
    ("Classical Clip In Hair", "Flat clip in hair extensions:"),
    ("Lace Clip In Hair", "Lace clip In Hair"),
    ("Flat Clip in Hair", "The flat clip in hair extensions are made by sewing clips on the flat weft"),
    ("Injection Clip in Hair", "Injection clip in hair extensions are made by sewing clips onto injected wefts"),
    ("Ponytail", "Ponytail Hair"),
    ("Customized products", "As a direct supplier of hair extensions, we can make any hair extensions type you like"),
]


def find_image_before(marker: str) -> str | None:
    idx = html.find(marker)
    if idx < 0:
        return None
    chunk = html[max(0, idx - 10000) : idx]
    imgs = re.findall(
        r'(?:src|data-src|data-lazy-src)=["\']([^"\']*(?:jpg|jpeg|webp|png)[^"\']*)["\']',
        chunk,
        flags=re.I,
    )
    imgs = [
        u
        for u in imgs
        if "images/" in u
        and "logo" not in u.lower()
        and "favicon" not in u.lower()
    ]
    if not imgs:
        return None
    u = imgs[-1]
    if u.startswith("/"):
        u = BASE + u
    elif not u.startswith("http"):
        u = BASE + "/" + u.lstrip("/")
    return u


for title, marker in MARKERS:
    url = find_image_before(marker)
    print(f"{title}\n  {url or 'NOT FOUND'}\n")

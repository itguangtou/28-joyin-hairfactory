import re
import requests

html = requests.get("https://fairhairfactory.com/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text

checks = [
    ("V-Tip title", "V-Tip Hair"),
    ("V-Tip desc", "V tip hair extensions (aka K tip)"),
    ("Injected title", "Injected Wefts"),
    ("Injected desc", "Injected weft:"),
    ("Tape title", "Tape weft"),
    ("Tape desc", "Tape weft:"),
    ("Flip title", "Flip in hair extensions"),
    ("Halo title", "Halo Weft"),
    ("Classical title", "Classical Clip In Hair"),
    ("Lace title", "Lace Clip In Hair"),
    ("Flat clip title", "Flat Clip in Hair"),
    ("Injection clip title", "Injection Clip in Hair"),
    ("Ponytail title", "Ponytail"),
    ("Customized title", "Customized products"),
]

for label, marker in checks:
    idx = html.find(marker)
    after = html[idx : idx + 1200] if idx >= 0 else ""
    imgs = re.findall(r"images/[a-z0-9/_.-]+\.(?:jpg|jpeg|webp|png)", after, re.I)
    # dedupe preserving order
    seen = set()
    uniq = []
    for u in imgs:
        if u not in seen:
            seen.add(u)
            uniq.append(u)
    print(label, "->", uniq[:6])

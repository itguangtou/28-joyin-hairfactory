import re
import requests

html = requests.get("https://fairhairfactory.com/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text

for title in [
    "V-Tip Hair",
    "Injected Wefts",
    "Tape weft",
    "Flip in hair extensions",
    "Halo Weft",
    "Classical Clip In Hair",
    "Lace Clip In Hair",
    "Flat Clip in Hair",
    "Injection Clip in Hair",
    "Ponytail",
    "Customized products",
]:
    i = html.find(title)
    print("===", title, "at", i, "===")
    if i >= 0:
        snip = html[max(0, i - 2000) : i + 1200]
        imgs = re.findall(
            r'(?:src|data-src|data-lazy-src)=["\']([^"\']+)["\']', snip
        )
        for u in imgs:
            if "images/" in u:
                print(" ", u)
    print()

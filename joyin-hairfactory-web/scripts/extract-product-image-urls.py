"""Extract fairhairfactory product image URLs by description boundaries."""
from __future__ import annotations

import re
from dataclasses import dataclass

import requests

BASE = "https://fairhairfactory.com"

PRODUCTS = [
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


@dataclass
class Hit:
    title: str
    marker: str
    index: int


def load_html() -> str:
    return requests.get(f"{BASE}/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text


def image_urls(text: str) -> list[str]:
    urls = re.findall(
        r'(?:src|data-src|data-lazy-src)=["\']([^"\']*(?:jpg|jpeg|webp|png)[^"\']*)["\']',
        text,
        flags=re.I,
    )
    out: list[str] = []
    for u in urls:
        if "images/" not in u:
            continue
        if any(x in u.lower() for x in ("logo", "favicon", "apple-touch")):
            continue
        if u.startswith("/"):
            u = BASE + u
        elif not u.startswith("http"):
            u = f"{BASE}/{u.lstrip('/')}"
        out.append(u)
    return out


def image_key(url: str) -> str:
    name = url.split("/")[-1]
    name = re.sub(r"-\d+(?:x\d+)?(?:-\d+)?\.(?:jpg|jpeg|webp|png)$", "", name, flags=re.I)
    name = re.sub(r"-\d+\.(?:jpg|jpeg|webp|png)$", "", name, flags=re.I)
    return name.lower()


def score_url(url: str) -> tuple[int, int]:
    name = url.split("/")[-1]
    flat: list[int] = []
    for a, b in re.findall(r"-(\d+)(?:x(\d+))?", name):
        flat.append(int(a))
        if b:
            flat.append(int(b))
    if not flat:
        flat = [int(n) for n in re.findall(r"(\d+)", name)]
    return (1 if url.lower().endswith(".jpg") else 0, max(flat or [0]))


def pick_best(urls: list[str]) -> str | None:
    if not urls:
        return None
    groups: dict[str, list[str]] = {}
    for u in urls:
        groups.setdefault(image_key(u), []).append(u)
    last_key = image_key(urls[-1])
    candidates = groups[last_key]
    return sorted(candidates, key=score_url, reverse=True)[0]


def main() -> None:
    html = load_html()
    hits = []
    for title, marker in PRODUCTS:
        idx = html.find(marker)
        hits.append(Hit(title, marker, idx))

    for i, hit in enumerate(hits):
        if hit.index < 0:
            print(f"{hit.title}\n  NOT FOUND (marker)\n")
            continue
        prev_idx = hits[i - 1].index if i > 0 and hits[i - 1].index >= 0 else 0
        start = max(prev_idx, hit.index - 12000)
        chunk = html[start:hit.index]
        urls = image_urls(chunk)
        best = pick_best(urls)
        print(f"{hit.title}\n  {best or 'NOT FOUND'}\n")


if __name__ == "__main__":
    main()

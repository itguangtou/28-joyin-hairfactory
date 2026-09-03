"""Download product images from fairhairfactory.com for products missing source files."""
import re
import subprocess
import sys
from pathlib import Path

import requests
from PIL import Image

BASE = "https://fairhairfactory.com"
HTML_URL = f"{BASE}/"
DST = Path(__file__).resolve().parent.parent / "src" / "assets" / "images" / "products"

TARGETS = [
    ("flat-clip-in.jpg", "Flat Clip in Hair"),
    ("classical-clip-in.jpg", "Classical Clip In Hair"),
    ("lace-clip-in.jpg", "Lace Clip In Hair"),
    ("injection-clip-in.jpg", "Injection Clip in Hair"),
    ("halo-weft.jpg", "Halo Weft"),
    ("flip-in.jpg", "Flip in hair extensions"),
    ("injected-weft.jpg", "Injected Wefts"),
    ("tape-weft.jpg", "Tape weft"),
    ("hand-tied-weft.jpg", "Hand tied Hair Weft"),
    ("ponytail.jpg", "Ponytail"),
    ("customized-products.jpg", "Customized products"),
    ("seamless-tape.jpg", "Seamless Tape Hair"),
    ("vlight-tape.jpg", "V light hair extensions"),
    ("mini-tape.jpg", "Mini Tape Hair"),
    ("flexible-tip.jpg", "Flexible Tip Hair"),
    ("six-d.jpg", "6D Hair extensions"),
    ("v-tip.jpg", "V tip hair extensions"),
]


def find_image(html: str, title: str) -> str | None:
    marker = f">{title}<"
    idx = html.find(marker)
    if idx < 0:
        idx = html.find(title)
    if idx < 0:
        return None
    chunk = html[max(0, idx - 5000) : idx]
    imgs = re.findall(r"images/[a-z0-9/_.-]+\.(?:jpg|jpeg|webp|png)", chunk, flags=re.I)
    imgs = [
        u
        for u in imgs
        if "apple-touch" not in u and "favicon" not in u and "logo" not in u.lower()
    ]
    if not imgs:
        return None
    return sorted(
        set(imgs),
        key=lambda u: (
            any(x in u for x in ("1024", "1104", "768", "720")),
            "1024" in u,
            len(u),
        ),
    )[-1]


def save_jpeg(content: bytes, out: Path) -> tuple[int, int]:
    tmp = out.with_suffix(".tmp")
    tmp.write_bytes(content)
    with Image.open(tmp) as im:
        rgb = im.convert("RGB")
        size = rgb.size
        rgb.save(out, "JPEG", quality=92, optimize=True, progressive=True)
    tmp.unlink(missing_ok=True)
    return size


def main() -> int:
    html = requests.get(HTML_URL, timeout=30).text
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})

    for fname, title in TARGETS:
        rel = find_image(html, title)
        if not rel:
            print(f"SKIP (not found): {title}")
            continue
        url = f"{BASE}/{rel}"
        out = DST / fname
        try:
            resp = session.get(url, timeout=30)
            resp.raise_for_status()
            size = save_jpeg(resp.content, out)
            kb = out.stat().st_size // 1024
            print(f"OK {fname}: {size[0]}x{size[1]} {kb}KB <- {rel}")
        except Exception as exc:
            print(f"FAIL {fname}: {exc}", file=sys.stderr)
            return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

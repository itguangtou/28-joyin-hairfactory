"""Restore product images after accidental full screenshot crop."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path

import requests
from PIL import Image

TARGET_W, TARGET_H = 760, 506
TARGET_RATIO = TARGET_W / TARGET_H
BASE = "https://fairhairfactory.com"
DST = Path(__file__).resolve().parent.parent / "src" / "assets" / "images" / "products"
SRC = Path(__file__).resolve().parent.parent.parent / "doc" / "joyin-hairfactory-source" / "product"

DOWNLOADS = {
    "flexible-tip.jpg": f"{BASE}/images/p/3020242257-716.webp",
    "six-d.jpg": f"{BASE}/images/2/3022110557-730.webp",
    "hand-tied-weft.jpg": f"{BASE}/images/p/3023523671-750.jpg",
    "v-tip.jpg": f"{BASE}/images/l/3019765760-560.jpg",
    "injected-weft.jpg": f"{BASE}/images/e/jie-ping2024-08-10-15.31.32-800.jpg",
    "tape-weft.jpg": f"{BASE}/images/j/2984867903-2-799.jpg",
    "flip-in.jpg": f"{BASE}/images/p/flip_in_extensions_diamond-718.jpg",
    "halo-weft.jpg": f"{BASE}/images/8/what-are-halo-hair-extensions-1023.webp",
}

LOCAL_SOURCES = {
    "seamless-tape.jpg": "Seamless Tape Hair.webp",
    "vlight-tape.jpg": "V light hair extensions.webp",
    "injection-tape.jpg": "Injection Tape Hai.png",
    "stitched-tape.jpg": "Stitched Tape Hair.png",
    "classical-tape.jpg": "Classical Tape Hair.png",
    "mini-tape.jpg": "Mini Tape Hair.webp",
    "nano-tip.jpg": "Nano Tip Hair.jpg",
    "machine-made-weft.jpg": "Machine Made Weft.png",
    "flat-hair-weft.jpg": "Flat Hair Weft.jpg",
    "i-tip.jpg": "I-Tip Hair.png",
    "u-tip.jpg": "U-Tip Hair.png",
    "flat-tip.jpg": "Flat Tip Hair.png",
    "ultra-tip.jpg": "Ultra Tip Hair.png",
    "micro-ring.jpg": "Micro Ring Hair.png",
    "weft-feather.jpg": "WeftFeather Hair.jpg",
    "hair-bulk.jpg": "Hair Bulk.jpg",
}


def fit_to_target(im: Image.Image) -> Image.Image:
    w, h = im.size
    ratio = w / h
    if ratio > TARGET_RATIO:
        new_w = int(h * TARGET_RATIO)
        left = (w - new_w) // 2
        im = im.crop((left, 0, left + new_w, h))
    else:
        new_h = int(w / TARGET_RATIO)
        top = (h - new_h) // 2
        im = im.crop((0, top, w, top + new_h))
    return im.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)


def save_jpeg(im: Image.Image, dest: Path) -> None:
    im.convert("RGB").save(dest, "JPEG", quality=92, optimize=True, progressive=True)


def restore_download(name: str, url: str, session: requests.Session) -> None:
    resp = session.get(url, timeout=30)
    resp.raise_for_status()
    out = fit_to_target(Image.open(BytesIO(resp.content)))
    dest = DST / name
    save_jpeg(out, dest)
    print(f"download {name}: {dest.stat().st_size // 1024}KB")


def restore_local(name: str, filename: str) -> None:
    src = SRC / filename
    if not src.exists():
        raise FileNotFoundError(src)
    out = fit_to_target(Image.open(src))
    dest = DST / name
    save_jpeg(out, dest)
    print(f"local {name}: {dest.stat().st_size // 1024}KB")


def main() -> None:
    session = requests.Session()
    session.headers.update({"User-Agent": "Mozilla/5.0"})
    for name, url in DOWNLOADS.items():
        restore_download(name, url, session)
    for name, filename in LOCAL_SOURCES.items():
        restore_local(name, filename)
    print("clip-in block kept from screenshot crop (classical/lace/flat/injection/ponytail/customized)")


if __name__ == "__main__":
    main()

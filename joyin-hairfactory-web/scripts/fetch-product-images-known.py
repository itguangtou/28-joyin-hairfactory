"""Fetch specific product images by known fairhairfactory URLs."""
from io import BytesIO
from pathlib import Path

import requests
from PIL import Image

BASE = "https://fairhairfactory.com"
DST = Path(__file__).resolve().parent.parent / "src" / "assets" / "images" / "products"
PARENT = DST.parent

# filename -> relative image path on fairhairfactory
URLS = {
    "seamless-tape.jpg": "images/e/seamless-tape-in-hair-1-768x764-720.webp",
    "vlight-tape.jpg": "images/e/stitched-tape-in-hair-1-768x764-720.webp",
    "mini-tape.jpg": "images/q/mini-tape-in-hair-1-768x729-720.webp",
    "flexible-tip.jpg": "images/j/3022076080-1104.webp",
    "six-d.jpg": "images/h/3022110557-1095.webp",
    "hand-tied-weft.jpg": "images/h/3022110557-1095.webp",
    "v-tip.jpg": "images/8/u-tip-hair-2-1024x1024-1080.webp",
    "injected-weft.jpg": "images/l/3023577762-726.jpg",
    "tape-weft.jpg": "images/0/3023577762-870-1.webp",
    "flip-in.jpg": "images/l/2984867903-2-720.webp",
    "halo-weft.jpg": "images/8/what-are-halo-hair-extensions-1023.webp",
    "classical-clip-in.jpg": "images/p/classical-clip-in-hair-1-1024x933-1053.webp",
    "lace-clip-in.jpg": "images/r/lace-clip-in-hair-1-1024x933-702.webp",
    "flat-clip-in.jpg": "images/r/flat-clip-in-hair-1-1024x933-702.webp",
    "injection-clip-in.jpg": "images/p/classical-clip-in-hair-1-1024x933-1053.webp",
    "ponytail.jpg": "images/h/3023577883-702.jpg",
    "customized-products.jpg": "images/r/3023612903-720.webp",
}


def save(url_path: str, out: Path) -> None:
    url = f"{BASE}/{url_path}"
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    resp.raise_for_status()
    with Image.open(BytesIO(resp.content)) as im:
        rgb = im.convert("RGB")
        rgb.save(out, "JPEG", quality=92, optimize=True, progressive=True)
        kb = out.stat().st_size // 1024
        print(f"OK {out.name}: {rgb.size[0]}x{rgb.size[1]} {kb}KB <- {url_path}")


def main() -> None:
    # Prefer existing local high-res assets when available
    for fname in ("seamless-tape.jpg", "mini-tape.jpg", "vlight-tape.jpg"):
        parent = PARENT / fname
        if parent.exists() and parent.stat().st_size > 50_000:
            dst = DST / fname
            with Image.open(parent) as im:
                rgb = im.convert("RGB")
                rgb.save(dst, "JPEG", quality=92, optimize=True, progressive=True)
            print(f"LOCAL {fname}: {rgb.size[0]}x{rgb.size[1]} {dst.stat().st_size // 1024}KB")

    for fname, path in URLS.items():
        if fname in ("seamless-tape.jpg", "mini-tape.jpg", "vlight-tape.jpg") and (DST / fname).exists():
            if (DST / fname).stat().st_size > 50_000:
                continue
        try:
            save(path, DST / fname)
        except Exception as exc:
            print(f"FAIL {fname}: {exc}")


if __name__ == "__main__":
    main()

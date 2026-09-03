"""Export locally generated product images to unified 760x506 JPEG."""
from __future__ import annotations

from pathlib import Path

from PIL import Image

ASSETS = Path(r"C:\Users\A\.cursor\projects\d-ShanDan-code-28-joyin-hairfactory\assets")
DST = Path(__file__).resolve().parent.parent / "src" / "assets" / "images" / "products"
TARGET_W, TARGET_H = 760, 506
TARGET_RATIO = TARGET_W / TARGET_H

MAPPING = {
    "gen-seamless-tape.png": "seamless-tape.jpg",
    "gen-vlight-tape.png": "vlight-tape.jpg",
    "gen-v-tip.png": "v-tip.jpg",
    "gen-flexible-tip.png": "flexible-tip.jpg",
    "gen-six-d.png": "six-d.jpg",
    "gen-hand-tied-weft.png": "hand-tied-weft.jpg",
    "gen-injected-weft.png": "injected-weft.jpg",
    "gen-tape-weft.png": "tape-weft.jpg",
    "gen-flip-in.png": "flip-in.jpg",
    "gen-halo-weft.png": "halo-weft.jpg",
    "gen-classical-clip-in.png": "classical-clip-in.jpg",
    "gen-lace-clip-in.png": "lace-clip-in.jpg",
    "gen-flat-clip-in.png": "flat-clip-in.jpg",
    "gen-injection-clip-in.png": "injection-clip-in.jpg",
    "gen-ponytail.png": "ponytail.jpg",
    "gen-customized-products.png": "customized-products.jpg",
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


def main() -> None:
    for src_name, out_name in MAPPING.items():
        src = ASSETS / src_name
        if not src.exists():
            raise FileNotFoundError(src)
        out = fit_to_target(Image.open(src).convert("RGB"))
        dest = DST / out_name
        out.save(dest, "JPEG", quality=92, optimize=True, progressive=True)
        print(f"{out_name}: {TARGET_W}x{TARGET_H}, {dest.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()

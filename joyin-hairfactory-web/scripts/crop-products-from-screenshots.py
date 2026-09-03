"""Crop product images from prototype screenshots, output unified 760x506 JPEG."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageFilter

ASSETS = Path(r"C:\Users\A\.cursor\projects\d-ShanDan-code-28-joyin-hairfactory\assets")
DST = Path(__file__).resolve().parent.parent / "src" / "assets" / "images" / "products"
TARGET_W, TARGET_H = 760, 506
TARGET_RATIO = TARGET_W / TARGET_H

# screenshot file -> list of (cell_index 0-5, output_filename)
JOBS: list[tuple[Path, list[tuple[int, str]]]] = [
    (
        ASSETS
        / "c__Users_A_AppData_Roaming_Cursor_User_workspaceStorage_113789cf061e1f8cb977cac79572e784_images__FD3CE38D-5019-4E5A-908C-2DAD41C50EA4_-149429f3-91c3-4525-beeb-ad9ff3a2a226.png",
        [(1, "seamless-tape.jpg"), (4, "vlight-tape.jpg")],
    ),
    (
        ASSETS
        / "c__Users_A_AppData_Roaming_Cursor_User_workspaceStorage_113789cf061e1f8cb977cac79572e784_images__CDE32AFB-8235-4486-ADC6-F8E5CD046228_-43e6c338-fbb4-4060-b24e-a63c1a691fd6.png",
        [(2, "v-tip.jpg")],
    ),
    (
        ASSETS
        / "c__Users_A_AppData_Roaming_Cursor_User_workspaceStorage_113789cf061e1f8cb977cac79572e784_images__ECFD1016-FD64-4C62-9A6F-6E30AD3A6652_-89e44094-86fe-43b9-9998-dfb6cbcdf50d.png",
        [
            (1, "flexible-tip.jpg"),
            (2, "six-d.jpg"),
            (4, "hand-tied-weft.jpg"),
        ],
    ),
    (
        ASSETS
        / "c__Users_A_AppData_Roaming_Cursor_User_workspaceStorage_113789cf061e1f8cb977cac79572e784_images__CF0A35DD-82D8-49C6-BECC-5E86FE221EC9_-f4ffed58-f000-4e39-8d52-2819d8df91e9.png",
        [
            (0, "injected-weft.jpg"),
            (1, "tape-weft.jpg"),
            (4, "flip-in.jpg"),
            (5, "halo-weft.jpg"),
        ],
    ),
    (
        ASSETS
        / "c__Users_A_AppData_Roaming_Cursor_User_workspaceStorage_113789cf061e1f8cb977cac79572e784_images__5347B2B1-3C25-430F-B822-44D743FFA10D_-101f9c86-022c-4697-a1a9-2065fdd12e33.png",
        [
            (0, "classical-clip-in.jpg"),
            (1, "lace-clip-in.jpg"),
            (2, "flat-clip-in.jpg"),
            (3, "injection-clip-in.jpg"),
            (4, "ponytail.jpg"),
            (5, "customized-products.jpg"),
        ],
    ),
]


def crop_product_cell(img: Image.Image, index: int) -> Image.Image:
    w, h = img.size
    col_w = w // 3
    row_h = h // 2
    col = index % 3
    row = index // 3
    x0 = col * col_w
    y0 = row * row_h
    card = img.crop((x0, y0, x0 + col_w, y0 + row_h))
    cw, ch = card.size
    # product photo area below pink title
    top = int(ch * 0.11)
    bottom = int(ch * 0.56)
    left = int(cw * 0.05)
    right = int(cw * 0.95)
    return card.crop((left, top, right, bottom))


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
    out = im.resize((TARGET_W, TARGET_H), Image.Resampling.LANCZOS)
    return out.filter(ImageFilter.UnsharpMask(radius=1.2, percent=130, threshold=2))


def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    for shot, items in JOBS:
        if not shot.exists():
            raise FileNotFoundError(shot)
        with Image.open(shot) as src:
            rgb = src.convert("RGB")
            for index, filename in items:
                cropped = crop_product_cell(rgb, index)
                final = fit_to_target(cropped)
                out = DST / filename
                final.save(out, "JPEG", quality=92, optimize=True, progressive=True)
                print(f"{filename}: crop {cropped.size} -> {TARGET_W}x{TARGET_H}, {out.stat().st_size // 1024}KB")


if __name__ == "__main__":
    main()

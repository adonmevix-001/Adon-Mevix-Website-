"""Build the logo assets the site needs from one source image.

Usage:
    python tools/make_logo_assets.py path/to/logo.png

Writes:
    static/img/logo.png          logo with the white background removed
    static/img/favicon.png       64 x 64 browser icon
    static/img/apple-touch-icon.png  180 x 180 icon on the brand black
    static/data/logo_points.json particle positions that draw the logo in WebGL

Needs Pillow (pip install -r requirements-dev.txt). The website itself only
needs Flask: the generated files are committed, so this runs only when the
logo changes.
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "static" / "img"
DATA_DIR = ROOT / "static" / "data"
POINT_COUNT = 5200
BRAND_BLACK = (6, 3, 10, 255)


def enclosed_white(src: Image.Image) -> Image.Image:
    """Mask of white areas the logo surrounds (the knight's eye).

    Flood-fills the white background from the corners; white that the fill
    cannot reach is part of the artwork and must stay white.
    """
    rgb = src.convert("RGB")
    mask = Image.eval(rgb.convert("L"), lambda v: 255 if v > 236 else 0)
    w, h = mask.size
    for corner in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if mask.getpixel(corner) == 255:
            ImageDraw.floodfill(mask, corner, 128)
    return Image.eval(mask, lambda v: 255 if v == 255 else 0)


def remove_white(img: Image.Image) -> Image.Image:
    """Colour-to-alpha against white, the same idea as GIMP's tool.

    A pixel C on white is C = a*F + (1-a)*1. Taking alpha as 1 - min(C)
    recovers a dark foreground F with soft, glow-friendly edges.
    """
    src = img.convert("RGB")
    keep = enclosed_white(src).load()
    out = Image.new("RGBA", src.size)
    px_in, px_out = src.load(), out.load()
    w, h = src.size
    for y in range(h):
        for x in range(w):
            if keep[x, y]:
                px_out[x, y] = (248, 244, 255, 255)
                continue
            r, g, b = (c / 255 for c in px_in[x, y])
            a = 1 - min(r, g, b)
            if a < 0.02:
                px_out[x, y] = (0, 0, 0, 0)
                continue
            fr, fg, fb = ((c - (1 - a)) / a for c in (r, g, b))
            px_out[x, y] = tuple(max(0, min(255, round(v * 255))) for v in (fr, fg, fb)) + (round(a * 255),)
    return out


def make_points(logo: Image.Image) -> list[list[float]]:
    """Sample the logo into [x, y, brightness] points, height normalised to 1."""
    bbox = logo.getbbox()
    crop = logo.crop(bbox)
    # Work at a modest size: plenty of detail for particles, quick to scan.
    scale = 520 / crop.height
    crop = crop.resize((round(crop.width * scale), 520), Image.LANCZOS)
    w, h = crop.size
    px = crop.load()
    cands: list[tuple[float, float, float]] = []
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 150:
                continue
            lum = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255
            violet = b / 255
            # Dark body stays visible as a dim violet; lit edges glow; the
            # white eye is the brightest point.
            bright = 1.0 if lum > 0.9 else max(0.28, min(0.95, 0.28 + lum * 1.6 + violet * 0.35))
            cands.append(((x - w / 2) / h, (h / 2 - y) / h, bright))
    rng = random.Random(7)
    weights = [0.35 + c[2] ** 2 for c in cands]
    picks = rng.choices(cands, weights=weights, k=POINT_COUNT)
    return [[round(x, 4), round(y, 4), round(br, 3)] for x, y, br in picks]


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    src = Image.open(sys.argv[1])
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    logo = remove_white(src)
    logo = logo.crop(logo.getbbox())
    pad = round(max(logo.size) * 0.06)
    padded = Image.new("RGBA", (logo.width + pad * 2, logo.height + pad * 2), (0, 0, 0, 0))
    padded.paste(logo, (pad, pad))
    padded.thumbnail((440, 440), Image.LANCZOS)
    padded.save(IMG_DIR / "logo.png", optimize=True)

    for name, size, bg in (("favicon.png", 64, None), ("apple-touch-icon.png", 180, BRAND_BLACK)):
        canvas = Image.new("RGBA", (size, size), bg or (0, 0, 0, 0))
        icon = padded.copy()
        icon.thumbnail((round(size * 0.86), round(size * 0.86)), Image.LANCZOS)
        canvas.alpha_composite(icon, ((size - icon.width) // 2, (size - icon.height) // 2))
        canvas.save(IMG_DIR / name, optimize=True)

    points = make_points(logo)
    (DATA_DIR / "logo_points.json").write_text(json.dumps(points, separators=(",", ":")))
    print(f"logo.png {padded.size}, {len(points)} particle points written")


if __name__ == "__main__":
    main()

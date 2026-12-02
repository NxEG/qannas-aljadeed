#!/usr/bin/env python3
"""Brand assets for the reticle mark (mark C, الشبيكة).

Draws the same mark that the site puts in the header, as a 512 app icon, a 32
favicon and a 1200x630 brand card used as the default og:image. Pure geometry,
current palette: tile #0e7c6b, mint #17a589, centre dot #8fe3cd.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/sandbox/qannas-aljadeed"
OUT = os.path.join(ROOT, "assets")

TILE = (14, 124, 107)
TILE2 = (23, 165, 137)
WHITE = (255, 255, 255)
DOT = (143, 227, 205)
DARK = (18, 32, 25)


def reticle(d, cx, cy, r, w, colour, dot, dot_r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=w)
    for a, b in (((cx, cy - r - w * 1.6), (cx, cy - r + w * 0.9)),
                 ((cx, cy + r - w * 0.9), (cx, cy + r + w * 1.6)),
                 ((cx - r - w * 1.6, cy), (cx - r + w * 0.9, cy)),
                 ((cx + r - w * 0.9, cy), (cx + r + w * 1.6, cy))):
        d.line([a, b], fill=colour, width=w)
    d.ellipse([cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r], fill=dot)


def gradient(size, c1, c2):
    im = Image.new("RGB", size, c1)
    d = ImageDraw.Draw(im)
    for y in range(size[1]):
        t = y / max(1, size[1] - 1)
        d.line([(0, y), (size[0], y)],
               fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return im


def icon(px, tile=True, radius_ratio=0.22):
    S = px * 4
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    if tile:
        grad = gradient((S, S), TILE2, TILE).convert("RGBA")
        mask = Image.new("L", (S, S), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, S - 1, S - 1],
                                               radius=int(S * radius_ratio), fill=255)
        im.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(im)
    reticle(d, S / 2, S / 2, S * 0.30, max(2, int(S * 0.045)), WHITE, DOT, S * 0.075)
    return im.resize((px, px), Image.LANCZOS)


icon(512).save(os.path.join(OUT, "icon-512.png"), optimize=True)
icon(180).save(os.path.join(OUT, "apple-touch-icon.png"), optimize=True)
icon(32, radius_ratio=0.26).save(os.path.join(OUT, "favicon-32.png"), optimize=True)

# brand card, 1200x630, same mark beside the wordmark
W, H = 1200, 630
card = gradient((W, H), DARK, TILE).convert("RGBA")
d = ImageDraw.Draw(card)
reticle(d, W / 2, 232, 118, 16, WHITE, DOT, 30)
font_path = "/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf"
f = ImageFont.truetype(font_path, 96, layout_engine=ImageFont.Layout.RAQM)
f2 = ImageFont.truetype(font_path, 40, layout_engine=ImageFont.Layout.RAQM)
d.text((W / 2, 470), "قناص الجديد", font=f, fill=WHITE, anchor="ma", direction="rtl", language="ar")
d.text((W / 2, 560), "كل يوم، فقط ما هو جديد فعلاً", font=f2, fill=DOT, anchor="ma",
       direction="rtl", language="ar")
card.convert("RGB").save(os.path.join(OUT, "og-brand.jpg"), "JPEG", quality=88, optimize=True)

# standalone svg favicon (crisp at 16px, no raster)
svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">
<rect width="64" height="64" rx="14" fill="#0e7c6b"/>
<circle cx="32" cy="32" r="19" fill="none" stroke="#fff" stroke-width="4"/>
<path d="M32 8v7M32 49v7M8 32h7M49 32h7" stroke="#fff" stroke-width="4" stroke-linecap="round"/>
<circle cx="32" cy="32" r="5" fill="#8fe3cd"/>
</svg>
"""
open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8").write(svg)
print("brand assets written:", sorted(n for n in os.listdir(OUT) if n.startswith(("icon", "apple", "favicon", "og-"))))

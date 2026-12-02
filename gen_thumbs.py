#!/usr/bin/env python3
"""FALLBACK typographic covers (1200x630 PNG) for items with no usable real image.

Every item normally carries a real image from its own source (see gen_images.py).
Use this only when no compliant real image exists, and record the reason in the
item's image.fallback_reason. Colour field from the category,
Arabic typography only (the Noto Arabic faces here carry no Latin glyphs, so every
cover string must be Arabic + digits only), a short two-line cover phrase per item,
the item kind chip, the site mark and the Arabic date.
"""
import json, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
THUMBS = os.path.join(ROOT, "assets", "thumbs")
os.makedirs(THUMBS, exist_ok=True)

FD = "/usr/share/fonts/truetype/noto/"
KUFI_BLACK = FD + "NotoKufiArabic-Black.ttf"
KUFI_BOLD = FD + "NotoKufiArabic-Bold.ttf"
NASKH = FD + "NotoNaskhArabic-Regular.ttf"
NASKH_BOLD = FD + "NotoNaskhArabic-Bold.ttf"

W, H = 1200, 630
AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
             "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]

cats = {c["slug"]: c for c in json.load(open(os.path.join(ROOT, "data", "categories.json"), encoding="utf-8"))}
items = json.load(open(os.path.join(ROOT, "data", "items.json"), encoding="utf-8"))
items.sort(key=lambda x: x["date"], reverse=True)


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


def ar_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {AR_MONTHS[int(m) - 1]} {int(y)}"


def fit_font(draw, lines, path, max_w, start, minimum):
    size = start
    while size > minimum:
        f = ImageFont.truetype(path, size)
        widest = max(draw.textlength(t, font=f, direction="rtl", language="ar") for t in lines)
        if widest <= max_w:
            return f, size
        size -= 4
    return ImageFont.truetype(path, minimum), minimum


for idx, it in enumerate(items):
    cat = cats[it["category"]]
    base = hex2rgb(cat["color"])
    dark = mix(base, (12, 16, 24), 0.62)

    img = Image.new("RGB", (W, H))
    dr = ImageDraw.Draw(img)

    # diagonal gradient: darker at top-right (reading start), brighter toward bottom-left
    for y in range(H):
        for_x = y / H
        dr.line([(0, y), (W, y)], fill=mix(dark, mix(base, (255, 255, 255), 0.10), for_x * 0.9))
    glow = Image.new("RGB", (W, H), base)
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([W - 520, -260, W + 260, 420], fill=70)
    img = Image.composite(glow, img, mask.point(lambda v: int(v * 0.55)))
    dr = ImageDraw.Draw(img)

    # concentric arcs, corner alternates per item so covers do not look stamped
    flip = idx % 2 == 1
    cx, cy = (0, H) if flip else (W, 0)
    for r in range(90, 760, 96):
        dr.ellipse([cx - r, cy - r, cx + r, cy + r],
                   outline=mix(base, (255, 255, 255), 0.30), width=3)

    # thin baseline strip
    dr.rectangle([0, H - 10, W, H], fill=mix(base, (255, 255, 255), 0.45))

    # kind chip, top-right (reading start in RTL)
    f_kind = ImageFont.truetype(KUFI_BOLD, 34)
    kind = it["kind"]
    kw = dr.textlength(kind, font=f_kind, direction="rtl", language="ar")
    px, py, ph = 62, 52, 62
    x0 = W - px - (kw + 56)
    dr.rounded_rectangle([x0, py, W - px, py + ph], radius=31,
                         outline=mix(base, (255, 255, 255), 0.75), width=3)
    dr.text((W - px - 28, py + ph / 2), kind, font=f_kind,
            fill=(255, 255, 255), direction="rtl", language="ar", anchor="rm")

    # cover phrase
    lines = it.get("cover") or [it["catname"]]
    f_cover, size = fit_font(dr, lines, KUFI_BLACK, 950, 104, 46)
    line_h = int(size * 1.42)
    total = line_h * len(lines)
    top = (H - total) // 2 + 6
    for i, line in enumerate(lines):
        dr.text((W - 64, top + i * line_h), line, font=f_cover, fill=(255, 255, 255),
                direction="rtl", language="ar", anchor="ra")

    # footer: site mark (right) + Arabic date (left)
    f_site = ImageFont.truetype(NASKH_BOLD, 40)
    dr.text((W - 64, H - 40), "قنّاص الجديد", font=f_site,
            fill=mix(base, (255, 255, 255), 0.82), direction="rtl", language="ar", anchor="rs")
    f_date = ImageFont.truetype(NASKH, 38)
    dr.text((64, H - 40), ar_date(it["date"]), font=f_date,
            fill=mix(base, (255, 255, 255), 0.82), direction="rtl", language="ar", anchor="ls")

    img.save(os.path.join(THUMBS, it["slug"] + ".png"), optimize=True)
    print("thumb", it["slug"], size)

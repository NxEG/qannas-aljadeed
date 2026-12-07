#!/usr/bin/env python3
"""Today's gold graphic (6 Dec 2026), same drawing style as gen_charts.py.

Every number is one already published in the item. PIL with the RAQM layout
engine shapes the Arabic properly (matplotlib here has no Arabic shaping).
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "assets", "img")
FD = "/usr/share/fonts/truetype/noto/"
KUFI = FD + "NotoKufiArabic-Bold.ttf"
KUFI_B = FD + "NotoKufiArabic-Black.ttf"
KUFI_R = FD + "NotoKufiArabic-Regular.ttf"
NUM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NUM_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W, H = 1200, 630
BG = "#f6f2e9"
INK = "#14120e"
MUTED = "#6a6156"
ACCENT = "#a3231c"
ACCENT2 = "#1c4a3a"
LINE = "#ddd4c2"


def f(path, size):
    return ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)


def rtl(d, xy, text, font, fill, anchor="ra"):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, direction="rtl", language="ar")


def ar_then_num(d, x_right, y, ar_text, num_text, ar_font, num_font, ar_fill, num_fill):
    rtl(d, (x_right, y), ar_text, ar_font, ar_fill)
    w = d.textlength(ar_text, font=ar_font, direction="rtl")
    d.text((x_right - w - 8, y), num_text, font=num_font, fill=num_fill, anchor="ra")


def frame(d, title, sub):
    d.rectangle([0, 0, W, H], fill=BG)
    d.rectangle([0, 0, W, 6], fill=ACCENT2)
    rtl(d, (W - 64, 52), title, f(KUFI_B, 42), INK)
    rtl(d, (W - 64, 106), sub, f(KUFI_R, 22), MUTED)
    d.line([64, 150, W - 64, 150], fill=INK, width=2)


def source(d, text):
    d.line([64, H - 70, W - 64, H - 70], fill=LINE, width=1)
    rtl(d, (W - 64, H - 56), text, f(KUFI_R, 19), MUTED)


def bars(d, rows, top, bottom, maxv, minv=0.0, fmt="{:,.2f}", highlight_last=False):
    n = len(rows)
    slot = (bottom - top) / n
    lab_font = f(KUFI, 25)
    lab_w = max(d.textlength(lbl, font=lab_font, direction="rtl") for lbl, _ in rows)
    x_right = W - 64 - lab_w - 26
    x_left = 120
    span = x_right - x_left
    for i, (label, val) in enumerate(rows):
        cy = top + slot * i + slot / 2
        frac = max(0.02, min(1.0, (val - minv) / (maxv - minv)))
        bar_len = span * frac
        h = 34
        colour = ACCENT if (highlight_last and i == n - 1) else ACCENT2
        d.rounded_rectangle([x_right - bar_len, cy - h / 2, x_right, cy + h / 2], radius=6, fill=colour)
        rtl(d, (W - 64, cy - 13), label, lab_font, INK)
        d.text((x_right - bar_len - 16, cy), fmt.format(val), font=f(NUM, 24), fill=INK, anchor="rm")


def badge(d, text, num, fill_bg, fill_ink):
    bf = f(KUFI, 21)
    tw = d.textlength(text, font=bf, direction="rtl")
    bw = min(W - 128, tw + (d.textlength(num, font=f(NUM, 20)) + 20 if num else 40))
    d.rounded_rectangle([64, 486, 64 + bw, 545], radius=8, fill=fill_bg)
    if num:
        ar_then_num(d, 64 + bw - 20, 500, text, num, bf, f(NUM, 20), fill_ink, fill_ink)
    else:
        rtl(d, (64 + bw - 20, 500), text, bf, fill_ink)


def chart_gold():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    frame(d, "سعر جرام الذهب في مصر", "بالجنيه المصري بلا مصنعية أو ضريبة، قراءة قناص الجديد صباحاً، وآخر تحديث للمصدر عند السادسة و54 دقيقة")
    rows = [("عيار 24", 6595.92), ("عيار 21", 5771.43), ("عيار 18", 4946.94), ("عيار 14", 3847.62)]
    bars(d, rows, 190, 455, maxv=7000)
    badge(d, "عيار 21 نزل نحو 67 جنيهاً عن إغلاق أمس، أي 1 في المئة", None, "#f3e4e2", ACCENT)
    rtl(d, (W - 64, 490), "نطاق اليوم كله، أقل شراء وأعلى شراء", f(KUFI_R, 20), MUTED)
    d.text((W - 64 - d.textlength("نطاق اليوم كله، أقل شراء وأعلى شراء", font=f(KUFI_R, 20), direction="rtl") - 10, 490),
           "5,753.92 و5,856.05 ج", font=f(NUM_R, 19), fill=MUTED, anchor="ra")
    rtl(d, (W - 64, 522), "المحور، جنيه لكل جرام، القيم كما نشرها المصدر", f(KUFI_R, 17), MUTED)
    source(d, "المصدر، المصرف نيوز، أسعار الذهب في مصر، 7 ديسمبر 2026، رسم قناص الجديد من أرقام المادة")
    im.save(os.path.join(OUT, "gold-prices-2026-12-07.jpg"), "JPEG", quality=90, optimize=True, progressive=True)


def chart_usd():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    frame(d, "سعر الدولار في البنك المركزي", "سعر الدولار بالجنيه المصري، 4 ديسمبر 2026، المحور مكبّر لإظهار فرق القروش فقط")
    rows = [("شراء", 53.8714), ("بيع", 53.9714)]
    bars(d, rows, 190, 455, maxv=54.00, minv=53.80)
    badge(d, "الفارق بين الشراء والبيع", "0.10 ج", "#e6ece8", ACCENT2)
    rtl(d, (W - 64, 490), "الشراء، سعر البنك منك، البيع، سعره لك", f(KUFI_R, 20), MUTED)
    rtl(d, (W - 64, 522), "المحور، جنيه لكل دولار، مكبّر لإظهار فرق القروش", f(KUFI_R, 17), MUTED)
    source(d, "المصدر، البنك المركزي المصري، أسعار الصرف، 4 ديسمبر 2026، رسم قناص الجديد من أرقام المادة")
    im.save(os.path.join(OUT, "dollar-price-2026-12-04.jpg"), "JPEG", quality=90, optimize=True, progressive=True)


chart_gold()
print("charts written")

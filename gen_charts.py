#!/usr/bin/env python3
"""Our own market graphics for the three price items.

Every number is one already published in the item; nothing is estimated. Each
graphic names its source and the update time, labels its axis, and keeps the
Arabic labels in the Kufi face while numeric values use a face that carries the
Latin digits and separators (the Noto Arabic faces here have no period/colon).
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
    """Right-aligned Arabic run followed to its left by a numeric run."""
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


def chart_gold():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    frame(d, "سعر جرام الذهب في مصر", "بالجنيه المصري، بلا مصنعية أو ضريبة، آخر تحديث للمصدر بعد منتصف الليل بتوقيت القاهرة")
    rows = [("عيار 24", 6286.15), ("عيار 21", 5500.38), ("عيار 18", 4714.62), ("عيار 14", 3666.92)]
    bars(d, rows, 190, 455, maxv=7000)
    # change badge
    bt = "عيار 21 هبط اليوم"
    bf = f(KUFI, 21)
    bw = min(W - 128, d.textlength(bt, font=bf, direction="rtl") + 320)
    d.rounded_rectangle([64, 486, 64 + bw, 545], radius=8, fill="#f0e2df")
    ar_then_num(d, 64 + bw - 20, 500, bt, "-61.05 ج (-1.10%)", bf, f(NUM, 20), ACCENT, ACCENT)
    # range + axis
    rtl(d, (W - 64, 490), "نطاق اليوم لعيار 21", f(KUFI_R, 20), MUTED)
    d.text((W - 64 - d.textlength("نطاق اليوم لعيار 21", font=f(KUFI_R, 20), direction="rtl") - 10, 490),
           "5,489.31، 5,568.70 ج", font=f(NUM_R, 19), fill=MUTED, anchor="ra")
    rtl(d, (W - 64, 522), "المحور، جنيه لكل جرام، القيم كما نشرها المصدر", f(KUFI_R, 17), MUTED)
    source(d, "المصدر، المصرف نيوز، أسعار الذهب في مصر، 2 ديسمبر 2026، رسم قناص الجديد من أرقام المادة")
    im.save(os.path.join(OUT, "gold-prices-2026-12-02.jpg"), "JPEG", quality=90, optimize=True, progressive=True)


def chart_usd():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    frame(d, "سعر الدولار في البنوك المصرية", "سعر الشراء بالجنيه، 2 ديسمبر 2026، المحور مكبّر لإظهار فروق القروش فقط")
    rows = [("البنك المركزي", 53.94), ("البنك الأهلي", 53.97), ("بنك مصر", 53.97), ("بنك القاهرة", 53.98)]
    bars(d, rows, 190, 455, maxv=54.00, minv=53.90)
    bt = "الفارق بين أعلى وأقل بنك 4 قروش"
    bf = f(KUFI, 21)
    bw = d.textlength(bt, font=bf, direction="rtl") + 40
    d.rounded_rectangle([64, 486, 64 + bw, 545], radius=8, fill="#e6ece8")
    rtl(d, (64 + bw - 20, 500), bt, bf, ACCENT2)
    rtl(d, (W - 64, 490), "سعر البيع في البنوك", f(KUFI_R, 20), MUTED)
    d.text((W - 64 - d.textlength("سعر البيع في البنوك", font=f(KUFI_R, 20), direction="rtl") - 10, 490),
           "54.07، 54.08 ج", font=f(NUM_R, 19), fill=MUTED, anchor="ra")
    rtl(d, (W - 64, 522), "المحور، جنيه لكل دولار، مكبّر لإظهار فروق القروش", f(KUFI_R, 17), MUTED)
    source(d, "المصدر، اليوم السابع، سعر الدولار، 2 ديسمبر 2026، رسم قناص الجديد من أرقام المادة")
    im.save(os.path.join(OUT, "dollar-price-2026-12-02.jpg"), "JPEG", quality=90, optimize=True, progressive=True)


def chart_fuel():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    frame(d, "أسعار الوقود في مصر", "جنيه لكل لتر، 2 ديسمبر 2026، بلا تغيير عن المراجعة السابقة")
    rows = [("بنزين 95", 24.00), ("بنزين 92", 22.25), ("بنزين 80", 20.75), ("سولار وكيروسين", 20.50)]
    bars(d, rows, 185, 425, maxv=26.0)
    rtl(d, (W - 64, 440), "أسطوانة منزلية 12,5 كجم بـ275 ج، تجارية 25 كجم بـ550 ج، غاز طبيعي للسيارات 13 ج للمتر المكعب",
        f(KUFI_R, 19), MUTED)
    bt = "قرار لجنة التسعير التلقائي"
    bf = f(KUFI, 21)
    bw = d.textlength(bt, font=bf, direction="rtl") + 40
    d.rounded_rectangle([64, 486, 64 + bw, 545], radius=8, fill="#e6ece8")
    rtl(d, (64 + bw - 20, 500), bt, bf, ACCENT2)
    rtl(d, (W - 64, 490), "المحور، جنيه لكل لتر، القيم كما نشرها المصدر", f(KUFI_R, 17), MUTED)
    source(d, "المصدر، المصري اليوم، أسعار البنزين والسولار، 2 ديسمبر 2026، رسم قناص الجديد من أرقام المادة")
    im.save(os.path.join(OUT, "fuel-prices-2026-12-02.jpg"), "JPEG", quality=90, optimize=True, progressive=True)


chart_gold()
chart_usd()
chart_fuel()
print("charts written")

import glob
from PIL import Image, ImageDraw, ImageFont

def find(pat):
    hits = sorted(glob.glob(pat))
    return hits[0] if hits else None

kufi = '/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf'
num = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
print('fonts', kufi, num)

W, H = 1200, 630
im = Image.new('RGB', (W, H), (12, 32, 24))
d = ImageDraw.Draw(im)

f_title = ImageFont.truetype(kufi, 44, layout_engine=ImageFont.Layout.RAQM)
f_sub = ImageFont.truetype(kufi, 26, layout_engine=ImageFont.Layout.RAQM)
f_num = ImageFont.truetype(num, 24)
f_small = ImageFont.truetype(kufi, 20, layout_engine=ImageFont.Layout.RAQM)

d.text((W - 60, 50), 'عيار 21 في آخر 7 أيام', font=f_title, fill=(240, 233, 214), anchor='ra')
d.text((W - 60, 110), 'سعر الشراء بالجنيه المصري من 6 إلى 12 ديسمبر 2026', font=f_sub, fill=(150, 200, 170), anchor='ra')

days = ['6', '7', '8', '9', '10', '11', '12']
vals = [5814.51, 5788.85, 5767.42, 5885.94, 5658.31, 5751.05, 5750.58]

L, R, T, B = 110, W - 110, 210, 500
lo, hi = 5600, 5950
def y(v):
    return B - (v - lo) / (hi - lo) * (B - T)
def x(i):
    return L + i * (R - L) / (len(vals) - 1)

for g in range(5600, 5951, 100):
    d.line([(L, y(g)), (R, y(g))], fill=(30, 60, 46), width=1)
    d.text((L - 18, y(g)), f'{g:,}', font=f_num, fill=(120, 160, 135), anchor='rm')

pts = [(x(i), y(v)) for i, v in enumerate(vals)]
d.line(pts, fill=(212, 175, 55), width=5, joint='curve')
for (px, py), v in zip(pts, vals):
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=(212, 175, 55))
d.text((pts[-1][0], pts[-1][1] - 28), f'{vals[-1]:,.2f}', font=f_num, fill=(240, 233, 214), anchor='rb')

for i, dd in enumerate(days):
    d.text((x(i), B + 26), dd, font=f_num, fill=(150, 200, 170), anchor='ma')

d.text((W - 60, H - 60), 'المصدر بوابة المصرف، 12 ديسمبر 2026، الساعة 6 و54 دقيقة صباحا', font=f_small, fill=(120, 160, 135), anchor='ra')
d.text((60, 50), 'قناص الجديد', font=f_small, fill=(120, 160, 135))

im.save('assets/img/gold-prices-2026-12-12.jpg', quality=90)
print('saved', im.size)

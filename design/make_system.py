import json, os, html

ROOT = "/home/sandbox/qannas-aljadeed"
OUT = os.path.join(ROOT, "design")

def esc(s):
    return html.escape(s, quote=True)

def lin(c):
    c = c / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

def lum(hexcol):
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return round((hi + 0.05) / (lo + 0.05), 2)

DIRS = [
    dict(key="d1", name="اتجاه 1 — ورق تحريري", font_disp="Amiri", font_body="IBM Plex Sans Arabic",
         bg="#f6f2e9", surface="#fffdf7", ink="#14120e", muted="#6a6156",
         accent="#a3231c", accent2="#1c4a3a", border="#ddd4c2",
         scale=[("H1 عنوان المادة", "Amiri 700", "48 / 1.22"), ("H2 عنوان القسم", "Amiri 700", "30 / 1.3"),
                ("عنوان الكارت", "Amiri 700", "20 / 1.42"), ("نص الخبر", "Plex 400", "16 / 1.75"),
                ("ميتا وتاريخ", "Plex 600", "12 / 1.5")],
         price="أرقام جدولية بخط Plex، الرقم 25px بوزن 600 فوقه سطر رفيع، والوحدة 12px بجانبه",
         date="التاريخ بلون ink المخفف داخل شارة صغيرة، والتاريخ الكامل في الترويسة"),
    dict(key="d2", name="اتجاه 2 — زمرد ورمل", font_disp="Reem Kufi", font_body="Cairo",
         bg="#f1eadb", surface="#fbf7ee", ink="#0c2a22", muted="#566a60",
         accent="#14624b", accent2="#96651a", border="#dcd1ba",
         scale=[("H1 عنوان المادة", "Reem Kufi 600", "42 / 1.34"), ("H2 عنوان القسم", "Reem Kufi 600", "28 / 1.4"),
                ("عنوان الكارت", "Reem Kufi 600", "17 / 1.5"), ("نص الخبر", "Cairo 400", "16 / 1.75"),
                ("ميتا وتاريخ", "Cairo 600", "12 / 1.5")],
         price="شريحة كهرمانية بخط Reem Kufi 24px والوحدة 12px داخلها",
         date="شارة بإطار رمل رفيع، والرقم بخط Cairo 12px"),
    dict(key="d3", name="اتجاه 3 — حديث داكن", font_disp="Cairo 900", font_body="IBM Plex Sans Arabic",
         bg="#0d1210", surface="#151c18", ink="#f1efe9", muted="#9fa8a1",
         accent="#45d99b", accent2="#f2b45c", border="#26302b",
         scale=[("H1 عنوان المادة", "Cairo 900", "40 / 1.32"), ("H2 عنوان القسم", "Cairo 700", "26 / 1.4"),
                ("عنوان الكارت", "Cairo 700", "17 / 1.55"), ("نص الخبر", "Plex 400", "16 / 1.75"),
                ("ميتا وتاريخ", "Plex 600", "11 / 1.5")],
         price="بلاطة زجاجية، الرقم 21px بخط Cairo باللون الزمردي والتغيّر بالسالب بالكهرماني",
         date="ميكرو-ليبل بلون muted داخل شريط الميتا"),
]

def swatches(d):
    rows = []
    for role, key in (("الخلفية", "bg"), ("السطح", "surface"), ("الحبر", "ink"), ("حبر ثانوي", "muted"),
                      ("اللون الأساسي", "accent"), ("اللون الثاني", "accent2"), ("الحدود", "border")):
        c = d[key]
        r = ratio(c, d["bg"]) if key not in ("bg",) else None
        txt = "—" if r is None else f"{r}:1"
        ok = "" if r is None else ("AA ✓" if r >= 4.5 else ("AA كبير ✓" if r >= 3 else "منخفض"))
        rows.append(f'<div class="sw"><span class="chip" style="background:{c}"></span>'
                    f'<span class="role">{role}</span><code>{c}</code>'
                    f'<span class="ratio">{txt}</span><span class="ok">{ok}</span></div>')
    return "".join(rows)

def system_page():
    blocks = ""
    for d in DIRS:
        scale_rows = "".join(
            f'<tr><td>{esc(n)}</td><td><code>{esc(f)}</code></td><td><code>{esc(s)}</code></td></tr>'
            for n, f, s in d["scale"])
        blocks += f"""<section class="dir" style="--bg:{d['bg']};--surface:{d['surface']};--ink:{d['ink']};--muted:{d['muted']};--accent:{d['accent']};--accent2:{d['accent2']};--border:{d['border']}">
  <header><h2>{esc(d['name'])}</h2><p>خطوط: <b>{esc(d['font_disp'])}</b> للعناوين، <b>{esc(d['font_body'])}</b> للنصوص والميتا</p></header>
  <div class="swatches">{swatches(d)}</div>
  <table><thead><tr><th>المستوى</th><th>الخط</th><th>الحجم / السطر</th></tr></thead><tbody>{scale_rows}</tbody></table>
  <div class="notes"><p><b>الأسعار:</b> {esc(d['price'])}</p><p><b>التواريخ:</b> {esc(d['date'])}</p></div>
</section>"""
    return f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<style>
@import url("fonts/Amiri.css");@import url("fonts/IBM_Plex_Sans_Arabic.css");
@import url("fonts/Cairo.css");@import url("fonts/Reem_Kufi.css");
body{{margin:0;background:#f4f4f2;color:#15181a;font-family:"IBM Plex Sans Arabic",sans-serif;padding:28px}}
h1{{font-family:Cairo,sans-serif;font-size:1.6rem;margin:0 0 18px}}
.dir{{background:var(--bg);border:1px solid var(--border);border-radius:14px;padding:20px 22px;margin-bottom:18px}}
.dir header h2{{margin:0 0 4px;font-family:Cairo,sans-serif;font-size:1.12rem;color:var(--ink)}}
.dir header p{{margin:0 0 14px;font-size:.82rem;color:var(--muted)}}
.swatches{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-bottom:16px}}
.sw{{display:flex;align-items:center;gap:8px;background:var(--surface);border:1px solid var(--border);
  border-radius:9px;padding:7px 10px;font-size:.76rem;color:var(--ink)}}
.sw .chip{{width:20px;height:20px;border-radius:5px;border:1px solid rgba(0,0,0,.12);flex:none}}
.sw .role{{flex:1}}
.sw code{{font-family:ui-monospace,monospace;font-size:.72rem;color:var(--muted)}}
.sw .ratio{{font-variant-numeric:tabular-nums;font-size:.72rem;color:var(--ink)}}
.sw .ok{{font-size:.66rem;color:var(--accent)}}
table{{width:100%;border-collapse:collapse;font-size:.8rem;margin-bottom:12px}}
th,td{{text-align:right;padding:6px 8px;border-bottom:1px solid var(--border);color:var(--ink)}}
th{{color:var(--muted);font-weight:600;font-size:.74rem}}
.notes p{{margin:3px 0;font-size:.78rem;color:var(--ink)}}
.notes b{{color:var(--accent)}}
</style></head><body>
<h1>أنظمة الألوان والخطوط — ثلاثة اتجاهات</h1>
{blocks}
</body></html>"""

open(os.path.join(OUT, "system.html"), "w", encoding="utf-8").write(system_page())
print("wrote design/system.html")

# print contrast numbers for the report
for d in DIRS:
    print(d["key"], "ink/bg", ratio(d["ink"], d["bg"]), "| muted/bg", ratio(d["muted"], d["bg"]),
          "| accent/bg", ratio(d["accent"], d["bg"]), "| accent2/bg", ratio(d["accent2"], d["bg"]))

import os

OUT = "/home/sandbox/qannas-aljadeed/design"

MARKS = {
 "A": dict(name="الصقر — رأس صقر هندسي في مواجهة اليمين",
           meaning="القنص نفسه: عين ثابتة ومنقار حاد، مبني من خطوط مستقيمة وقوس واحد",
           svg="""<svg viewBox="0 0 64 64" fill="none">
<path d="M16 48V30Q16 14 32 14H41L52 25L41 31V48Z" fill="{ink}"/>
<path d="M52 25L62 31L52 34Z" fill="{accent}"/>
<rect x="30" y="23" width="7" height="7" fill="{accent}"/>
</svg>"""),
 "B": dict(name="القوس والسهم — قوس مفتوح وسهم يصيب نقطة",
           meaning="الرصد والوصول: القوس يحدّد المدى والسهم يثبت الإصابة",
           svg="""<svg viewBox="0 0 64 64" fill="none">
<path d="M44 12A22 22 0 0 0 44 52" stroke="{ink}" stroke-width="5" stroke-linecap="round"/>
<path d="M16 32H52" stroke="{accent}" stroke-width="5" stroke-linecap="round"/>
<path d="M52 32L41 26M52 32L41 38" stroke="{accent}" stroke-width="5" stroke-linecap="round"/>
</svg>"""),
 "C": dict(name="الشبيكة — حلقة وأربع علامات ونقطة مركزية",
           meaning="التحديد الدقيق: إطار تصويب هادئ بلا أي شكل سلاح",
           svg="""<svg viewBox="0 0 64 64" fill="none">
<circle cx="32" cy="32" r="21" stroke="{ink}" stroke-width="4"/>
<path d="M32 5V15M32 49V59M5 32H15M49 32H59" stroke="{ink}" stroke-width="4" stroke-linecap="round"/>
<circle cx="32" cy="32" r="6" fill="{accent}"/>
</svg>"""),
}

LIGHT = dict(bg="#f6f2e9", surface="#fffdf7", ink="#14120e", accent="#a3231c", muted="#6a6156", border="#ddd4c2")
DARK = dict(bg="#0d1210", surface="#151c18", ink="#f1efe9", accent="#45d99b", muted="#9fa8a1", border="#26302b")

def panel(key, m, theme, label):
    svg = m["svg"].format(ink=theme["ink"], accent=theme["accent"])
    return f"""<div class="panel" style="background:{theme['bg']};border-color:{theme['border']};color:{theme['ink']}">
  <div class="plabel" style="color:{theme['muted']}">{label}</div>
  <div class="row header-ctx">
    <span class="mark-sm" style="background:{theme['surface']};border-color:{theme['border']}">{svg}</span>
    <span class="word" style="color:{theme['ink']}">قناص الجديد</span>
  </div>
  <div class="row sizes">
    <div class="box"><span class="s32" style="background:{theme['surface']};border-color:{theme['border']}">{svg}</span><small style="color:{theme['muted']}">32px favicon</small></div>
    <div class="box"><span class="s512" style="background:{theme['surface']};border-color:{theme['border']}">{svg}</span><small style="color:{theme['muted']}">512px app / og</small></div>
  </div>
</div>"""

sections = ""
for k, m in MARKS.items():
    sections += f"""<section class="marksec">
  <div class="mhead"><h2>{k} — {m['name']}</h2><p>{m['meaning']}</p></div>
  <div class="panels">{panel(k, m, LIGHT, 'على سطح فاتح')}{panel(k, m, DARK, 'على سطح داكن')}</div>
</section>"""

html = f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<style>
@import url("fonts/Cairo.css");@import url("fonts/Amiri.css");
body{{margin:0;background:#eceae5;font-family:Cairo,sans-serif;padding:26px;color:#15181a}}
h1{{font-size:1.5rem;margin:0 0 6px}}
.lead{{color:#5d5a54;font-size:.85rem;margin:0 0 20px}}
.marksec{{background:#fff;border:1px solid #ddd;border-radius:14px;padding:16px 18px;margin-bottom:16px}}
.mhead h2{{margin:0 0 3px;font-size:1.02rem}}
.mhead p{{margin:0 0 12px;font-size:.8rem;color:#5d5a54}}
.panels{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.panel{{border:1px solid;border-radius:11px;padding:12px 14px}}
.plabel{{font-size:.7rem;margin-bottom:8px}}
.row{{display:flex;align-items:center;gap:12px}}
.header-ctx{{padding-bottom:10px;border-bottom:1px dashed rgba(128,128,128,.3);margin-bottom:10px}}
.mark-sm{{width:34px;height:34px;border:1px solid;border-radius:9px;display:grid;place-items:center}}
.mark-sm svg{{width:22px;height:22px}}
.word{{font-family:Amiri,serif;font-weight:700;font-size:1.3rem}}
.sizes{{align-items:flex-end;gap:18px}}
.box{{display:flex;flex-direction:column;align-items:center;gap:5px}}
.box small{{font-size:.62rem}}
.s32{{width:32px;height:32px;border:1px solid;border-radius:7px;display:grid;place-items:center}}
.s32 svg{{width:20px;height:20px}}
.s512{{width:104px;height:104px;border:1px solid;border-radius:18px;display:grid;place-items:center}}
.s512 svg{{width:66px;height:66px}}
</style></head><body>
<h1>ثلاثة اتجاهات للعلامة</h1>
<p class="lead">كل علامة بلون واحد + لون مميز واحد، بلا نص داخلها، وتظهر بجوار الكلمة «قناص الجديد» دون أن تنافسها.</p>
{sections}
</body></html>"""

open(os.path.join(OUT, "marks.html"), "w", encoding="utf-8").write(html)
print("wrote design/marks.html")

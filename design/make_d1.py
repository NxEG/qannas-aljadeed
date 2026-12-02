import json, os, html

ROOT = "/home/sandbox/qannas-aljadeed"
items = json.load(open(os.path.join(ROOT, "data", "items.json"), encoding="utf-8"))
cats = {c["slug"]: c for c in json.load(open(os.path.join(ROOT, "data", "categories.json"), encoding="utf-8"))}
for it in items:
    it["catname"] = cats[it["category"]]["name"]
by_id = {it["id"]: it for it in items}
FEATURED = by_id["gold-2026-12-02"]
CARDS = items[:6]
NAV = [("الرئيسية", "#"), ("كل الأقسام", "#"), ("أسعار اليوم", "#"), ("تريندات ريلز", "#"), ("كوبونات وعروض", "#")]

def esc(s):
    return html.escape(s, quote=True)

def card(it, i):
    return f"""<article class="card">
  <a class="media" href="#"><img src="../../{it['image']['file']}" alt="{esc(it['image']['alt'])}"><span class="credit">{esc(it['image']['credit'])}</span></a>
  <div class="body">
    <div class="meta"><span class="cat">{esc(it['catname'])}</span><span class="date">{it['date'][-2:]} ديسمبر</span></div>
    <h3><a href="#">{esc(it['title'])}</a></h3>
    <p class="excerpt">{esc(it['excerpt'][:118])}…</p>
    <a class="more" href="#">التفاصيل</a>
  </div>
</article>"""

CARDS_HTML = "\n".join(card(it, i) for i, it in enumerate(CARDS))
NAV_HTML = "".join(f'<a href="#">{esc(t)}</a>' for t, _ in NAV)

D1_CSS = """
@import url("../fonts/Amiri.css");
@import url("../fonts/IBM_Plex_Sans_Arabic.css");
:root{
  --bg:#f6f2e9; --surface:#fffdf7; --ink:#14120e; --muted:#6a6156;
  --accent:#a3231c; --accent2:#1c4a3a; --border:#ddd4c2;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font-family:"IBM Plex Sans Arabic",system-ui,sans-serif;
  font-size:16px;line-height:1.75;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}

/* ---------- header: light paper, hairline rules ---------- */
.masthead{background:var(--surface);border-bottom:1px solid var(--border)}
.topline{display:flex;justify-content:space-between;align-items:center;gap:16px;
  font-size:.74rem;color:var(--muted);padding:9px 0;border-bottom:1px solid var(--border);letter-spacing:.01em}
.topline .issue{color:var(--accent2);font-weight:600}
.brandrow{display:flex;align-items:center;justify-content:space-between;gap:28px;padding:18px 0 14px}
.brand{display:flex;align-items:baseline;gap:10px}
.brand .mark{width:14px;height:14px;background:var(--accent);display:inline-block;transform:translateY(-2px)}
.brand b{font-family:Amiri,serif;font-size:2.05rem;font-weight:700;letter-spacing:-.01em}
.brand span.tag{font-size:.72rem;color:var(--muted);letter-spacing:.06em}
.masthead nav{display:flex;gap:22px;font-size:.86rem;color:var(--muted)}
.masthead nav a:hover{color:var(--ink);border-bottom:2px solid var(--accent)}

/* ---------- hero: newspaper front page ---------- */
.front{display:grid;grid-template-columns:1.55fr 1fr;gap:38px;padding:34px 0 30px;border-bottom:2px solid var(--ink)}
.kicker{display:inline-flex;align-items:center;gap:8px;font-size:.74rem;font-weight:600;color:var(--accent);
  letter-spacing:.08em;text-transform:uppercase}
.kicker::before{content:"";width:22px;height:2px;background:var(--accent)}
.front h1{font-family:Amiri,serif;font-weight:700;font-size:3.05rem;line-height:1.22;margin:14px 0 12px;letter-spacing:-.015em}
.standfirst{font-size:1.02rem;color:#3d372f;margin:0 0 14px;max-width:56ch}
.byline{font-size:.78rem;color:var(--muted);display:flex;gap:10px;align-items:center;margin-bottom:20px}
.byline .dot{width:4px;height:4px;background:var(--border);border-radius:50%}
.front figure{margin:0}
.front figure img{width:100%;display:block;border:1px solid var(--border)}
.front figcaption{font-size:.74rem;color:var(--muted);padding-top:7px;display:flex;justify-content:space-between}
.stats{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--ink);margin-top:22px}
.stats div{padding:12px 0 4px;border-left:1px solid var(--border)}
.stats div:first-child{border-left:0}
.stats .k{font-size:.72rem;color:var(--muted)}
.stats .v{font-family:"IBM Plex Sans Arabic",sans-serif;font-variant-numeric:tabular-nums;
  font-size:1.55rem;font-weight:600;letter-spacing:-.01em}
.stats .u{font-size:.74rem;color:var(--muted);margin-inline-start:4px}

.rail h2{font-family:Amiri,serif;font-size:1.16rem;font-weight:700;margin:0 0 4px;padding-bottom:10px;border-bottom:2px solid var(--ink)}
.rail ol{list-style:none;margin:0;padding:0}
.rail li{display:grid;grid-template-columns:auto 1fr;gap:12px;padding:13px 0;border-bottom:1px solid var(--border)}
.rail .n{font-size:.72rem;color:var(--accent);font-weight:600;padding-top:3px;font-variant-numeric:tabular-nums}
.rail a{font-family:Amiri,serif;font-size:1.06rem;line-height:1.45}
.rail .src{display:block;font-size:.72rem;color:var(--muted);margin-top:3px}
.railnote{margin-top:16px;padding:12px 14px;background:#efe9db;font-size:.78rem;color:#4b443a;border-inline-start:3px solid var(--accent2)}

/* ---------- filter bar ---------- */
.filters{display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:22px 0 6px}
.filters input{flex:1 1 320px;padding:11px 14px;border:1px solid var(--border);background:var(--surface);
  font:inherit;font-size:.9rem;color:var(--ink)}
.filters select{padding:11px 12px;border:1px solid var(--border);background:var(--surface);font:inherit;font-size:.86rem;color:var(--muted)}
.filters .count{font-size:.78rem;color:var(--muted);margin-inline-start:auto}

/* ---------- cards: paper, hairline, no gradient ---------- */
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 24px;padding:18px 0 48px}
.card{background:var(--surface);border:1px solid var(--border);display:flex;flex-direction:column}
.card .media{position:relative;display:block;border-bottom:1px solid var(--border)}
.card .media img{width:100%;display:block;aspect-ratio:1200/630;object-fit:cover;filter:saturate(.92)}
.card .credit{position:absolute;inset-inline-start:8px;bottom:8px;background:rgba(20,18,14,.78);color:#fff;
  font-size:.64rem;padding:2px 7px;max-width:calc(100% - 16px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .body{padding:14px 15px 16px;display:flex;flex-direction:column;gap:8px;flex:1}
.card .meta{display:flex;justify-content:space-between;align-items:center;font-size:.7rem;letter-spacing:.02em}
.card .cat{color:var(--accent);font-weight:600}
.card .date{color:var(--muted);font-variant-numeric:tabular-nums}
.card h3{font-family:Amiri,serif;font-size:1.24rem;line-height:1.42;margin:0;font-weight:700}
.card .excerpt{font-size:.83rem;color:#4a443b;margin:0;flex:1}
.card .more{align-self:flex-start;font-size:.78rem;font-weight:600;color:var(--accent2);
  border-bottom:1px solid var(--accent2);padding-bottom:1px}

/* ---------- footer: dark block, opposite weight ---------- */
footer{background:var(--ink);color:#e9e3d6;margin-top:10px}
footer .wrap{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:34px;padding:40px 24px 26px}
footer h4{font-family:Amiri,serif;font-size:1.1rem;margin:0 0 12px;color:#fff}
footer p{margin:0;font-size:.84rem;color:#b9b1a1;max-width:42ch;line-height:1.85}
footer ul{list-style:none;margin:0;padding:0;font-size:.84rem;color:#b9b1a1}
footer li{padding:5px 0}
footer .fine{border-top:1px solid #2b2823;padding:14px 24px 26px;font-size:.74rem;color:#8d8577;
  display:flex;justify-content:space-between;gap:16px;max-width:1180px;margin:0 auto}

/* ---------- mobile ---------- */
@media (max-width:860px){
  .wrap{padding:0 16px}
  .topline{font-size:.68rem;gap:8px;padding:7px 0}
  .topline .issue{display:none}
  .brandrow{flex-direction:column;align-items:flex-start;gap:10px;padding:14px 0 10px}
  .brand b{font-size:1.72rem}
  .masthead nav{width:100%;overflow-x:auto;gap:18px;padding-bottom:6px;font-size:.8rem;
    border-top:1px solid var(--border);padding-top:10px;scrollbar-width:none}
  .masthead nav::-webkit-scrollbar{display:none}
  .front{grid-template-columns:1fr;gap:26px;padding:24px 0 22px}
  .front h1{font-size:2rem;line-height:1.28}
  .standfirst{font-size:.95rem}
  .stats .v{font-size:1.2rem}
  .filters{padding:16px 0 4px;gap:8px}
  .filters input{flex:1 1 100%}
  .filters select{flex:1 1 30%;font-size:.8rem}
  .grid{grid-template-columns:1fr;gap:18px;padding:12px 0 34px}
  footer .wrap{grid-template-columns:1fr;gap:22px;padding:28px 16px 18px}
  footer .fine{flex-direction:column;gap:6px;padding:12px 16px 22px}
}
"""

def hero_d1():
    f = FEATURED
    rail = [by_id["usd-2026-12-02"], by_id["fuel-2026-12-02"], by_id["carrefour-2026-12-02"], by_id["mercedes-glb-2026-11-26"]]
    rail_html = "".join(
        f'<li><span class="n">{i+1:02d}</span><span><a href="#">{esc(x["title"])}</a>'
        f'<span class="src">{esc(x["sources"][0]["name"].split("—")[0].strip())}</span></span></li>'
        for i, x in enumerate(rail))
    return f"""<section class="front wrap">
  <div class="lead">
    <span class="kicker">أسعار اليوم · ذهب</span>
    <h1>{esc(f['title'])}</h1>
    <p class="standfirst">{esc(f['excerpt'])}</p>
    <div class="byline"><span>{esc(f['sources'][0]['name'].split('—')[0].strip())}</span><span class="dot"></span><span>آخر تحديث 1:04 فجراً</span><span class="dot"></span><span>قراءة 3 دقائق</span></div>
    <figure>
      <img src="../../{f['image']['file']}" alt="{esc(f['image']['alt'])}">
      <figcaption><span>{esc(f['image']['credit'])}</span><span>2 ديسمبر 2026</span></figcaption>
    </figure>
    <div class="stats">
      <div><div class="k">عيار 24</div><div class="v">6,370<span class="u">جنيه/جرام</span></div></div>
      <div><div class="k">عيار 21</div><div class="v">5,574<span class="u">جنيه/جرام</span></div></div>
      <div><div class="k">عيار 18</div><div class="v">4,777<span class="u">جنيه/جرام</span></div></div>
    </div>
  </div>
  <aside class="rail">
    <h2>أهم ما في العدد</h2>
    <ol>{rail_html}</ol>
    <div class="railnote">الأرقام من مصادرها المعلنة، والصور منسوبة لأصحابها. لا ننشر سعراً بلا رابط مصدر.</div>
  </aside>
</section>"""

def page(title, css, body):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<style>{css}</style></head><body>
{body}
</body></html>"""

def build_d1():
    body = f"""<header class="masthead">
  <div class="wrap">
    <div class="topline"><span>الأربعاء 2 ديسمبر 2026 · القاهرة</span><span class="issue">العدد اليومي · 15 مادة في 19 قسماً</span><span>الجديد أولاً بأول</span></div>
    <div class="brandrow">
      <a class="brand" href="#"><span class="mark"></span><b>قناص الجديد</b><span class="tag">يومية عربية</span></a>
      <nav>{NAV_HTML}</nav>
    </div>
  </div>
</header>
<main>
{hero_d1()}
<div class="wrap">
  <div class="filters">
    <input placeholder="ابحث في كل الجديد… (مثال: ذهب، كارفور، ريلز)">
    <select><option>كل الأقسام</option></select>
    <select><option>كل الأنواع</option></select>
    <select><option>كل التواريخ</option></select>
    <span class="count">15 نتيجة</span>
  </div>
  <div class="grid">
{CARDS_HTML}
  </div>
</div>
</main>
<footer>
  <div class="wrap">
    <div><h4>قناص الجديد</h4><p>رصد يومي لكل جديد يستحق الذكر: أدوات وتطبيقات، ألعاب، موسيقى، أسعار اليوم، عروض، واكتشافات طبية — بمحتوى عربي أصيل ومصادر موثّقة.</p></div>
    <div><h4>الأقسام</h4><ul><li>أسعار اليوم</li><li>تريندات ريلز</li><li>كوبونات وعروض</li><li>أدوات الذكاء الاصطناعي</li><li>ألعاب</li></ul></div>
    <div><h4>المزيد</h4><ul><li>محلات ومولات</li><li>أماكن جديدة</li><li>أفكار بدون وجه</li><li>موسيقى عربية</li></ul></div>
  </div>
  <div class="fine"><span>© 2026 قناص الجديد — كل الروابط الداخلية نسبية والمصادر منسوبة لأصحابها.</span><span>آخر تحديث: 2 ديسمبر 2026</span></div>
</footer>"""
    d = os.path.join(ROOT, "design", "d1")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("اتجاه 1 — ورق تحريري | قناص الجديد", D1_CSS, body))
    print("wrote design/d1/index.html")

build_d1()

import json, os, html

ROOT = "/home/sandbox/qannas-aljadeed"
items = json.load(open(os.path.join(ROOT, "data", "items.json"), encoding="utf-8"))
cats = {c["slug"]: c for c in json.load(open(os.path.join(ROOT, "data", "categories.json"), encoding="utf-8"))}
for it in items:
    it["catname"] = cats[it["category"]]["name"]
    it["color"] = cats[it["category"]].get("color", "#14624b")
by_id = {it["id"]: it for it in items}
FEATURED = by_id["gold-2026-12-02"]
CARDS = items[:6]
NAV = ["الرئيسية", "كل الأقسام", "أسعار اليوم", "تريندات ريلز", "كوبونات وعروض"]
NAV_HTML = "".join(f'<a href="#">{html.escape(t)}</a>' for t in NAV)


def esc(s):
    return html.escape(s, quote=True)


def card(it):
    return f"""<article class="card">
  <a class="media" href="#"><img src="../../{it['image']['file']}" alt="{esc(it['image']['alt'])}"><span class="credit">{esc(it['image']['credit'])}</span></a>
  <div class="body">
    <div class="meta"><span class="cat">{esc(it['catname'])}</span><span class="date">{int(it['date'][-2:])} ديسمبر</span></div>
    <h3><a href="#">{esc(it['title'])}</a></h3>
    <p class="excerpt">{esc(it['excerpt'][:116])}…</p>
    <a class="more" href="#">التفاصيل</a>
  </div>
</article>"""


CARDS_HTML = "\n".join(card(it) for it in CARDS)

D2_CSS = """
@import url("../fonts/Reem_Kufi.css");
@import url("../fonts/Cairo.css");
:root{
  --bg:#f1eadb; --surface:#fbf7ee; --ink:#0c2a22; --muted:#566a60;
  --accent:#14624b; --accent2:#96651a; --border:#dcd1ba;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font-family:Cairo,system-ui,sans-serif;font-size:16px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}

/* header: sand, emerald ink, thin rule */
.site-head{background:var(--bg);border-bottom:1px solid var(--border)}
.site-head .wrap{display:flex;align-items:center;justify-content:space-between;gap:26px;padding:16px 24px}
.brand{display:flex;align-items:center;gap:11px}
.brand .mark{width:30px;height:30px;border-radius:9px;background:var(--accent);color:#f7f2e6;
  display:grid;place-items:center;font-family:"Reem Kufi",sans-serif;font-size:1rem}
.brand b{font-family:"Reem Kufi",sans-serif;font-size:1.3rem;letter-spacing:-.01em}
.brand small{display:block;font-size:.68rem;color:var(--muted);font-family:Cairo,sans-serif;letter-spacing:.04em}
.site-head nav{display:flex;gap:22px;font-size:.86rem;color:var(--muted)}
.site-head nav a:hover{color:var(--accent)}
.head-cta{background:var(--accent);color:#f7f2e6;font-size:.8rem;padding:8px 14px;border-radius:8px}

/* hero: featured block + pattern layer */
.hero{padding:30px 0 0}
.hero-grid{display:grid;grid-template-columns:1.08fr 1fr;gap:34px;align-items:center}
.hero-copy{position:relative;padding:26px 28px 26px 0}
.hero-copy::before{content:"";position:absolute;inset:-14px -18px -14px 40px;z-index:0;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='56' height='56' viewBox='0 0 56 56'><g fill='none' stroke='%2314624b' stroke-opacity='.13' stroke-width='1'><path d='M28 2 44 14v20L28 46 12 34V14z'/><path d='M28 12 36 18v12l-8 6-8-6V18z'/></g></svg>");
  opacity:.9}
.hero-copy>*{position:relative;z-index:1}
.chip{display:inline-block;background:#e7ddc9;color:var(--accent);font-size:.72rem;font-weight:600;
  padding:5px 11px;border-radius:999px;letter-spacing:.02em}
.hero h1{font-family:"Reem Kufi",sans-serif;font-weight:600;font-size:2.62rem;line-height:1.34;margin:16px 0 12px;letter-spacing:-.01em}
.hero p.stand{font-size:1rem;color:#2c463c;margin:0 0 18px;max-width:50ch}
.hero-meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:20px}
.price-pill{background:var(--accent2);color:#fff8ec;font-weight:700;font-size:.95rem;padding:6px 13px;border-radius:8px;
  font-variant-numeric:tabular-nums}
.price-pill small{font-weight:400;font-size:.72rem;opacity:.9;margin-inline-start:5px}
.date-pill{border:1px solid var(--border);color:var(--muted);font-size:.78rem;padding:6px 12px;border-radius:8px}
.cta{display:inline-flex;align-items:center;gap:8px;background:var(--accent);color:#f7f2e6;
  font-weight:600;font-size:.9rem;padding:11px 20px;border-radius:10px}
.hero-fig{position:relative;margin:0}
.hero-fig::after{content:"";position:absolute;inset:14px -14px -14px 14px;border:1px solid var(--accent);border-radius:14px;z-index:0}
.hero-fig img{position:relative;z-index:1;width:100%;display:block;border-radius:14px}
.hero-fig figcaption{position:relative;z-index:1;font-size:.72rem;color:var(--muted);padding-top:9px}

/* price strip */
.strip{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:30px 0 4px}
.strip .tile{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:14px 16px}
.strip .k{font-size:.74rem;color:var(--muted)}
.strip .v{font-family:"Reem Kufi",sans-serif;font-size:1.5rem;color:var(--accent2);font-variant-numeric:tabular-nums}
.strip .v small{font-family:Cairo,sans-serif;font-size:.72rem;color:var(--muted);margin-inline-start:4px}
.strip .d{font-size:.72rem;color:var(--accent)}

/* filters */
.filters{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:24px 0 8px}
.filters input{flex:1 1 300px;padding:11px 14px;border:1px solid var(--border);border-radius:10px;background:var(--surface);font:inherit;font-size:.9rem}
.filters select{padding:11px 12px;border:1px solid var(--border);border-radius:10px;background:var(--surface);font:inherit;font-size:.84rem;color:var(--muted)}
.filters .count{margin-inline-start:auto;font-size:.78rem;color:var(--muted)}

/* cards: category colour as a top rule, not a gradient */
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;padding:16px 0 46px}
.card{background:var(--surface);border:1px solid var(--border);border-radius:14px;overflow:hidden;
  display:flex;flex-direction:column;border-top:3px solid var(--accent)}
.card:nth-child(1){border-top-color:#b45309}
.card:nth-child(2){border-top-color:#1d4ed8}
.card:nth-child(3){border-top-color:#0f766e}
.card:nth-child(4){border-top-color:#7c3aed}
.card:nth-child(5){border-top-color:#0369a1}
.card:nth-child(6){border-top-color:#15803d}
.card .media{position:relative;display:block}
.card .media img{width:100%;display:block;aspect-ratio:1200/630;object-fit:cover}
.card .credit{position:absolute;inset-inline-start:8px;bottom:8px;background:rgba(12,42,34,.8);color:#f7f2e6;
  font-size:.63rem;padding:2px 7px;border-radius:999px;max-width:calc(100% - 16px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .body{padding:13px 15px 15px;display:flex;flex-direction:column;gap:7px;flex:1}
.card .meta{display:flex;justify-content:space-between;font-size:.7rem}
.card .cat{color:var(--accent);font-weight:600}
.card .date{color:var(--muted);font-variant-numeric:tabular-nums}
.card h3{font-family:"Reem Kufi",sans-serif;font-size:1.02rem;line-height:1.5;margin:0;font-weight:600}
.card .excerpt{font-size:.82rem;color:#3c544a;margin:0;flex:1}
.card .more{font-size:.78rem;font-weight:600;color:var(--accent2)}

/* footer: emerald block, sand text */
footer{background:var(--accent);color:#eee6d5;border-top:4px solid var(--accent2)}
footer .wrap{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:30px;padding:36px 24px 22px}
footer h4{font-family:"Reem Kufi",sans-serif;font-size:1rem;margin:0 0 10px;color:#fff}
footer p{margin:0;font-size:.83rem;color:#cfd9cd;max-width:44ch;line-height:1.85}
footer ul{list-style:none;margin:0;padding:0;font-size:.83rem;color:#cfd9cd}
footer li{padding:4px 0}
footer .fine{border-top:1px solid rgba(255,255,255,.16);padding:13px 24px 24px;font-size:.73rem;color:#b9c8b8;
  display:flex;justify-content:space-between;max-width:1180px;margin:0 auto}

@media (max-width:860px){
  .wrap{padding:0 16px}
  .site-head .wrap{padding:12px 16px;gap:12px}
  .brand b{font-size:1.1rem}
  .brand small{display:none}
  .site-head nav{display:none}
  .head-cta{font-size:.74rem;padding:7px 11px}
  .hero{padding:20px 0 0}
  .hero-grid{grid-template-columns:1fr;gap:22px}
  .hero-copy{padding:18px 0 0}
  .hero-copy::before{inset:-10px 0 -10px 0}
  .hero h1{font-size:1.72rem;line-height:1.42}
  .hero p.stand{font-size:.92rem}
  .strip{grid-template-columns:1fr 1fr;gap:10px;margin:22px 0 0}
  .strip .tile:first-child{grid-column:1/-1}
  .filters{padding:16px 0 6px}
  .filters input{flex:1 1 100%}
  .grid{grid-template-columns:1fr;gap:16px;padding:12px 0 32px}
  footer .wrap{grid-template-columns:1fr;gap:20px;padding:26px 16px 16px}
  footer .fine{flex-direction:column;gap:6px;padding:12px 16px 20px}
}
"""


def hero_d2():
    f = FEATURED
    return f"""<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <span class="chip">مادة اليوم · أسعار</span>
      <h1>{esc(f['title'])}</h1>
      <p class="stand">{esc(f['excerpt'][:150])}…</p>
      <div class="hero-meta">
        <span class="price-pill">5,574 ج<small>عيار 21</small></span>
        <span class="price-pill">6,370 ج<small>عيار 24</small></span>
        <span class="date-pill">2 ديسمبر 2026 · محدّث 1:04 فجراً</span>
      </div>
      <a class="cta" href="#">اقرأ التفاصيل الكاملة</a>
    </div>
    <figure class="hero-fig">
      <img src="../../{f['image']['file']}" alt="{esc(f['image']['alt'])}">
      <figcaption>{esc(f['image']['credit'])}</figcaption>
    </figure>
  </div>
</section>
<div class="wrap">
  <div class="strip">
    <div class="tile"><div class="k">الدولار · البنك المركزي</div><div class="v">53.94<small>جنيه شراء</small></div><div class="d">مستقر</div></div>
    <div class="tile"><div class="k">بنزين 92</div><div class="v">22.25<small>جنيه/لتر</small></div><div class="d">بلا تغيير</div></div>
    <div class="tile"><div class="k">عيار 21 · تغيّر اليوم</div><div class="v">-89.84<small>جنيه (-1.59%)</small></div><div class="d">تراجع</div></div>
  </div>
</div>"""


D3_CSS = """
@import url("../fonts/Cairo.css");
@import url("../fonts/IBM_Plex_Sans_Arabic.css");
:root{
  --bg:#0d1210; --surface:#151c18; --ink:#f1efe9; --muted:#9fa8a1;
  --accent:#45d99b; --accent2:#f2b45c; --border:#26302b;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font-family:"IBM Plex Sans Arabic",system-ui,sans-serif;font-size:16px;line-height:1.75}
a{color:inherit;text-decoration:none}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}

/* header: translucent dark, emerald accent only */
.topbar{position:sticky;top:0;z-index:5;background:rgba(13,18,16,.86);backdrop-filter:blur(10px);
  border-bottom:1px solid var(--border)}
.topbar .wrap{display:flex;align-items:center;gap:24px;padding:13px 24px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:1.06rem}
.brand .dot{width:9px;height:9px;border-radius:50%;background:var(--accent);box-shadow:0 0 0 4px rgba(69,217,155,.14)}
.topbar nav{display:flex;gap:20px;font-size:.84rem;color:var(--muted)}
.topbar nav a:hover{color:var(--ink)}
.live{margin-inline-start:auto;display:inline-flex;align-items:center;gap:7px;font-size:.72rem;color:var(--accent);
  border:1px solid rgba(69,217,155,.3);border-radius:999px;padding:5px 11px}
.live i{width:6px;height:6px;border-radius:50%;background:var(--accent);display:inline-block}

/* hero: leads with the newest item, glass edge over the image */
.hero{padding:26px 0 0}
.hero-card{position:relative;border:1px solid var(--border);border-radius:18px;overflow:hidden;
  background:var(--surface);box-shadow:0 24px 60px rgba(0,0,0,.45)}
.hero-card .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.26}
.hero-card .scrim{position:absolute;inset:0;background:linear-gradient(270deg,rgba(13,18,16,.97) 38%,rgba(13,18,16,.72) 66%,rgba(13,18,16,.32) 100%)}
.hero-inner{position:relative;z-index:1;display:grid;grid-template-columns:1.25fr .75fr;gap:26px;padding:34px 34px 30px;align-items:end}
.chip{display:inline-flex;align-items:center;gap:7px;background:rgba(69,217,155,.12);color:var(--accent);
  border:1px solid rgba(69,217,155,.28);font-size:.72rem;padding:5px 11px;border-radius:999px}
.hero h1{font-family:Cairo,sans-serif;font-weight:900;font-size:2.5rem;line-height:1.32;margin:15px 0 10px;letter-spacing:-.01em}
.hero p.stand{font-size:.98rem;color:#c9cfc9;margin:0 0 18px;max-width:52ch}
.hero-actions{display:flex;gap:10px;align-items:center}
.cta{background:var(--accent);color:#08120d;font-weight:700;font-size:.88rem;padding:11px 19px;border-radius:11px}
.ghost{border:1px solid var(--border);color:var(--muted);font-size:.84rem;padding:11px 16px;border-radius:11px}
.tiles{display:grid;gap:10px}
.tile{background:rgba(21,28,24,.72);border:1px solid var(--border);border-radius:13px;padding:12px 14px;backdrop-filter:blur(6px)}
.tile .k{font-size:.7rem;color:var(--muted)}
.tile .v{font-family:Cairo,sans-serif;font-weight:700;font-size:1.3rem;color:var(--accent);font-variant-numeric:tabular-nums}
.tile .v small{font-family:"IBM Plex Sans Arabic",sans-serif;font-weight:400;font-size:.7rem;color:var(--muted);margin-inline-start:4px}
.tile .d{font-size:.7rem;color:var(--accent2)}

/* filters */
.filters{display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:26px 0 10px}
.filters input{flex:1 1 300px;padding:11px 14px;border:1px solid var(--border);border-radius:11px;
  background:var(--surface);color:var(--ink);font:inherit;font-size:.9rem}
.filters select{padding:11px 12px;border:1px solid var(--border);border-radius:11px;background:var(--surface);
  color:var(--muted);font:inherit;font-size:.84rem}
.filters .count{margin-inline-start:auto;font-size:.78rem;color:var(--muted)}

/* cards: elevation + glass edges, category as accent text */
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:16px 0 48px}
.card{background:var(--surface);border:1px solid var(--border);border-radius:16px;overflow:hidden;
  display:flex;flex-direction:column;box-shadow:0 10px 30px rgba(0,0,0,.35);transition:transform .15s}
.card:hover{transform:translateY(-3px)}
.card .media{position:relative;display:block;margin:8px 8px 0;border-radius:11px;overflow:hidden}
.card .media img{width:100%;display:block;aspect-ratio:1200/630;object-fit:cover}
.card .credit{position:absolute;inset-inline-start:7px;bottom:7px;background:rgba(8,14,11,.78);color:#dfe6e0;
  font-size:.62rem;padding:2px 7px;border-radius:999px;max-width:calc(100% - 14px);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.card .body{padding:12px 15px 16px;display:flex;flex-direction:column;gap:7px;flex:1}
.card .meta{display:flex;justify-content:space-between;font-size:.69rem}
.card .cat{color:var(--accent);font-weight:600}
.card .date{color:var(--muted);font-variant-numeric:tabular-nums}
.card h3{font-family:Cairo,sans-serif;font-weight:700;font-size:1.02rem;line-height:1.55;margin:0}
.card .excerpt{font-size:.82rem;color:#a9b2ac;margin:0;flex:1}
.card .more{font-size:.78rem;font-weight:600;color:var(--accent2)}

/* footer: darker ground, emerald hairline */
footer{background:#080c0a;border-top:1px solid rgba(69,217,155,.22)}
footer .wrap{display:grid;grid-template-columns:1.5fr 1fr 1fr;gap:30px;padding:38px 24px 22px}
footer h4{font-family:Cairo,sans-serif;font-size:.98rem;margin:0 0 10px;color:var(--ink)}
footer p{margin:0;font-size:.83rem;color:var(--muted);max-width:44ch;line-height:1.85}
footer ul{list-style:none;margin:0;padding:0;font-size:.83rem;color:var(--muted)}
footer li{padding:4px 0}
footer .fine{border-top:1px solid var(--border);padding:13px 24px 26px;font-size:.73rem;color:#6f7a73;
  display:flex;justify-content:space-between;max-width:1180px;margin:0 auto}

@media (max-width:860px){
  .wrap{padding:0 16px}
  .topbar .wrap{padding:11px 16px;gap:12px}
  .topbar nav{display:none}
  .brand{font-size:.98rem}
  .hero{padding:16px 0 0}
  .hero-inner{grid-template-columns:1fr;padding:22px 18px 20px;gap:18px}
  .hero h1{font-size:1.62rem;line-height:1.44}
  .hero p.stand{font-size:.9rem}
  .tiles{grid-template-columns:1fr 1fr}
  .tile:first-child{grid-column:1/-1}
  .filters{padding:18px 0 8px}
  .filters input{flex:1 1 100%}
  .grid{grid-template-columns:1fr;gap:16px;padding:12px 0 34px}
  footer .wrap{grid-template-columns:1fr;gap:20px;padding:26px 16px 16px}
  footer .fine{flex-direction:column;gap:6px;padding:12px 16px 22px}
}
"""


def hero_d3():
    f = FEATURED
    return f"""<section class="hero"><div class="wrap">
  <div class="hero-card">
    <img class="bg" src="../../{f['image']['file']}" alt="">
    <div class="scrim"></div>
    <div class="hero-inner">
      <div>
        <span class="chip"><i style="width:6px;height:6px;border-radius:50%;background:currentColor;display:inline-block"></i> أحدث مادة · أسعار اليوم</span>
        <h1>{esc(f['title'])}</h1>
        <p class="stand">{esc(f['excerpt'][:140])}…</p>
        <div class="hero-actions"><a class="cta" href="#">التفاصيل</a><a class="ghost" href="#">كل مواد أسعار اليوم</a></div>
      </div>
      <div class="tiles">
        <div class="tile"><div class="k">عيار 21</div><div class="v">5,574<small>جنيه/جرام</small></div><div class="d">-89.84 (-1.59%)</div></div>
        <div class="tile"><div class="k">الدولار · المركزي</div><div class="v">53.94<small>جنيه</small></div><div class="d">مستقر</div></div>
        <div class="tile"><div class="k">بنزين 92</div><div class="v">22.25<small>جنيه/لتر</small></div><div class="d">بلا تغيير</div></div>
      </div>
    </div>
  </div>
</div></section>"""


def page(title, css, body):
    return f"""<!doctype html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<style>{css}</style></head><body>
{body}
</body></html>"""


def filters():
    return """<div class="filters">
    <input placeholder="ابحث في كل الجديد… (مثال: ذهب، كارفور، ريلز)">
    <select><option>كل الأقسام</option></select>
    <select><option>كل الأنواع</option></select>
    <select><option>كل التواريخ</option></select>
    <span class="count">15 نتيجة</span>
  </div>"""


def footer(extra=""):
    return f"""<footer>
  <div class="wrap">
    <div><h4>قناص الجديد</h4><p>رصد يومي لكل جديد يستحق الذكر: أدوات وتطبيقات، ألعاب، موسيقى، أسعار اليوم، عروض، واكتشافات طبية — بمحتوى عربي أصيل ومصادر موثّقة.</p></div>
    <div><h4>الأقسام</h4><ul><li>أسعار اليوم</li><li>تريندات ريلز</li><li>كوبونات وعروض</li><li>أدوات الذكاء الاصطناعي</li><li>ألعاب</li></ul></div>
    <div><h4>المزيد</h4><ul><li>محلات ومولات</li><li>أماكن جديدة</li><li>أفكار بدون وجه</li><li>موسيقى عربية</li></ul></div>
  </div>
  <div class="fine"><span>© 2026 قناص الجديد — كل الروابط الداخلية نسبية والمصادر منسوبة لأصحابها.</span><span>آخر تحديث: 2 ديسمبر 2026</span></div>
</footer>"""


def build_d2():
    body = f"""<header class="site-head"><div class="wrap">
  <a class="brand" href="#"><span class="mark">ق</span><span><b>قناص الجديد</b><small>الجديد أولاً بأول</small></span></a>
  <nav>{NAV_HTML}</nav>
  <a class="head-cta" href="#">الأقسام التسعة عشر</a>
</div></header>
<main>
{hero_d2()}
<div class="wrap">
  {filters()}
  <div class="grid">
{CARDS_HTML}
  </div>
</div>
</main>
{footer()}"""
    d = os.path.join(ROOT, "design", "d2")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("اتجاه 2 — زمرد ورمل | قناص الجديد", D2_CSS, body))
    print("wrote design/d2/index.html")


def build_d3():
    body = f"""<header class="topbar"><div class="wrap">
  <a class="brand" href="#"><span class="dot"></span>قناص الجديد</a>
  <nav>{NAV_HTML}</nav>
  <span class="live"><i></i> محدّث الآن</span>
</div></header>
<main>
{hero_d3()}
<div class="wrap">
  {filters()}
  <div class="grid">
{CARDS_HTML}
  </div>
</div>
</main>
{footer()}"""
    d = os.path.join(ROOT, "design", "d3")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("اتجاه 3 — حديث داكن | قناص الجديد", D3_CSS, body))
    print("wrote design/d3/index.html")


build_d2()
build_d3()

#!/usr/bin/env python3
"""قناص الجديد — static site builder.
Reads data/items.json + data/categories.json (single source of truth) and emits
index.html, category/<slug>/index.html, item/<slug>/index.html, sitemap.xml, robots.txt.
All internal links are relative; absolute URLs appear only in canonical, og:url and sitemap."""
import json, os, html, datetime, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")   # the only directory that ships
BASE = "https://ahmedashour3020.github.io/qannas-aljadeed"
SITE_NAME = "قناص الجديد"
SITE_DESC = "رصد يومي لكل جديد يستحق الذكر: أدوات وتطبيقات، ألعاب، موسيقى، اكتشافات طبية، سيارات، عروض، وأسعار اليوم — بمحتوى عربي أصيل ومصادر موثقة."

items = json.load(open(os.path.join(ROOT, "data", "items.json")))
cats = json.load(open(os.path.join(ROOT, "data", "categories.json")))
catmap = {c["slug"]: c for c in cats}
for it in items:
    it["color"] = catmap[it["category"]]["color"]
    it["catname"] = catmap[it["category"]]["name"]
items.sort(key=lambda x: x["date"], reverse=True)

AR_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
def ar_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {AR_MONTHS[int(m)-1]} {int(y)}"
def esc(s): return html.escape(str(s), quote=True)

def prefix(depth): return "../" * depth

def head(title, desc, depth, canonical_path, extra_head="", og_image=None, og_type="website", base_href=""):
    p = prefix(depth)
    canonical = BASE + canonical_path
    og_img = og_image or (BASE + "/" + (items[0]["image"]["file"] if items else "assets/img/cover.jpg"))
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">{('<base href="' + base_href + '">') if base_href else ''}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta property="og:locale" content="ar_AR">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&family=Noto+Kufi+Arabic:wght@700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%230e7c6b'/><text x='50' y='68' font-size='52' text-anchor='middle' fill='white'>ق</text></svg>">
{extra_head}
</head>"""

def header(depth, active=""):
    p = prefix(depth)
    nav = [("", "الرئيسية", "home"), ("categories/", "كل الأقسام", "categories"),
           ("category/prices-metals/", "أسعار اليوم", "prices-metals"),
           ("category/reels-trends/", "تريندات ريلز", "reels-trends"),
           ("category/coupons/", "كوبونات وعروض", "coupons")]
    links = ""
    for href, label, key in nav:
        cls = ' class="active"' if active == key else ""
        links += f'<a href="{p}{href}"{cls}>{esc(label)}</a>'

    return f"""<header class="site-header"><div class="wrap">
<a class="brand" href="{p}"><span class="mark">ق</span><span>{SITE_NAME}<span class="tagline">الجديد أولاً بأول</span></span></a>
<nav class="main-nav" aria-label="التنقل الرئيسي">{links}</nav>
</div></header>"""

def footer(depth):
    p = prefix(depth)
    cols = "".join(f'<li><a href="{p}category/{c["slug"]}/">{esc(c["name"])}</a></li>' for c in cats[:10])
    cols2 = "".join(f'<li><a href="{p}category/{c["slug"]}/">{esc(c["name"])}</a></li>' for c in cats[10:])
    return f"""<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><h4>{SITE_NAME}</h4><p>{esc(SITE_DESC)}</p>
<p style="margin-top:10px">نكتب محتوانا بأنفسنا ونوثّق مصادرنا. ونستبعد من الصور والمحتوى: العُري أو الإيحاء الجنسي، ورموز الأديان الأخرى، والقمار، والتمويل بالفوائد أو التداول بالهامش.</p></div>
<div><h4>الأقسام</h4><ul>{cols}</ul></div>
<div><h4>المزيد</h4><ul>{cols2}</ul></div>
</div>
<div class="fine">© {datetime.date.today().year} {SITE_NAME} — كل الروابط الداخلية نسبية والمصادر منسوبة لأصحابها. آخر تحديث: {ar_date(items[0]['date']) if items else ''}.</div>
</div></footer>"""

def badges(it):
    return (f'<span class="badge cat" style="--c:{it["color"]}">{esc(it["catname"])}</span>'
            f'<span class="badge kind">{esc(it["kind"])}</span>'
            f'<span class="badge date">{ar_date(it.get("event_date") or it["date"])}</span>')

def card(it, depth):
    p = prefix(depth)
    return f"""<article class="card">
<figure class="card-media"><a href="{p}item/{it['slug']}/"><img class="thumb" loading="lazy" src="{p}{it['image']['file']}" alt="{esc(it['image']['alt'])}" width="1200" height="630"></a><span class="credit">{esc(it['image']['credit'])}</span></figure>
<div class="pad">
<div class="badges">{badges(it)}</div>
<h3><a href="{p}item/{it['slug']}/">{esc(it['title'])}</a></h3>
<p class="excerpt">{esc(it['excerpt'])}</p>
<a class="btn-detail" href="{p}item/{it['slug']}/">التفاصيل <span class="arrow">◂</span></a>
</div></article>"""

def data_script():
    lite = [{k: it[k] for k in ("slug","title","excerpt","category","subcategory","kind","date","color","catname","tags")}
            | {"event_date": it.get("event_date") or it["date"],
               "image": {"file": it["image"]["file"], "alt": it["image"]["alt"], "credit": it["image"]["credit"]}} for it in items]
    return '<script>window.QANNAS_ITEMS = ' + json.dumps(lite, ensure_ascii=False) + ';</script>'

def filters_html(depth, in_category=False, floating=False):
    kinds = sorted({it["kind"] for it in items})
    kind_opts = "".join(f'<option value="{esc(k)}">{esc(k)}</option>' for k in kinds)
    cat_sel = ""
    if not in_category:
        opts = "".join(f'<option value="{c["slug"]}">{esc(c["name"])}</option>' for c in cats)
        cat_sel = f'<select id="f-cat" aria-label="القسم"><option value="">كل الأقسام</option>{opts}</select>'
    cls = "filters float" if floating else "filters"
    return f"""<div class="{cls}" role="search">
<input id="f-q" type="search" placeholder="ابحث في كل الجديد… (مثال: ذهب، كارفور، ريلز)" aria-label="بحث">
<div class="row">
{cat_sel}
<select id="f-sub" aria-label="القسم الفرعي"><option value="">كل الأقسام الفرعية</option></select>
<select id="f-kind" aria-label="النوع"><option value="">كل الأنواع</option>{kind_opts}</select>
<select id="f-date" aria-label="التاريخ"><option value="">كل التواريخ</option></select>
</div>
<div class="results-count" id="results-count"></div>
</div>"""

def crumbs(depth, trail):
    p = prefix(depth)
    parts = [f'<a href="{p}">الرئيسية</a>']
    for href, label in trail:
        parts.append(f'<span class="sep">‹</span><a href="{p}{href}">{esc(label)}</a>' if href
                     else f'<span class="sep">‹</span><span>{esc(label)}</span>')
    return '<nav class="crumbs" aria-label="مسار التصفح">' + "".join(parts) + "</nav>"

def ld_breadcrumb(trail_abs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                 for i, (n, u) in enumerate(trail_abs)]}

def ld_script(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"

def page(title, desc, depth, canonical_path, body, extra_head="", body_attrs="", og_image=None,
         og_type="website", base_href=""):
    # the item index is only needed on pages that actually filter client-side
    embed = data_script() + "\n" if 'id="cards"' in body else ""
    return (head(title, desc, depth, canonical_path, extra_head, og_image, og_type, base_href) +
            f"\n<body{body_attrs}>\n" + body + "\n" + embed +
            f'<script src="{prefix(depth)}assets/app.js" defer></script>\n</body>\n</html>')

def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)

def reset_out():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("img-src"))

# ---------- home ----------
def build_home():
    cards_html = "".join(card(it, 0) for it in items)
    cat_cards = "".join(
        f'<a class="cat-card" style="--c:{c["color"]}" href="category/{c["slug"]}/">'
        f'<div class="c-name">{esc(c["name"])}</div>'
        f'<div class="c-count">{sum(1 for it in items if it["category"] == c["slug"])} مادة • {len(c["subs"])} أقسام فرعية</div></a>'
        for c in cats)
    ld_web = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
              "url": BASE + "/", "description": SITE_DESC, "inLanguage": "ar"}
    ld_list = {"@context": "https://schema.org", "@type": "ItemList",
               "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                    "url": f"{BASE}/item/{it['slug']}/", "name": it["title"]}
                                   for i, it in enumerate(items[:20])]}
    body = f"""{header(0, "home")}
<section class="hero"><div class="wrap">
<h1>قنّاص الجديد — كل يوم، فقط ما هو جديد فعلاً ويستحق وقتك</h1>
<p>{esc(SITE_DESC)}</p>
<span class="date-chip">آخر رصد: {ar_date(items[0]['date'])}</span>
</div></section>
<main class="wrap">
{filters_html(0, floating=True)}
<section class="sec-head"><h2>أحدث ما رصدناه</h2></section>
<div class="cards" id="cards" data-count="{len(items)}">{cards_html}</div>
<section class="sec-head" id="cats"><h2>تصفح بالأقسام</h2></section>
<div class="cat-grid">{cat_cards}</div>
</main>
{footer(0)}"""
    write("index.html", page(f"{SITE_NAME} — كل جديد يستحق الذكر، يومياً", SITE_DESC, 0, "/",
                             body, extra_head=ld_script(ld_web) + ld_script(ld_list)))

# ---------- category pages ----------
def build_category(c):
    slug = c["slug"]
    cat_items = [it for it in items if it["category"] == slug]
    chips = '<button data-sub="">الكل</button>' + "".join(
        f'<button data-sub="{esc(s)}">{esc(s)}</button>' for s in c["subs"])
    if cat_items:
        listing = "".join(card(it, 2) for it in cat_items)
    else:
        listing = '<div class="empty">هذا القسم جاهز ونرصد له أول المواد — تابعنا خلال أيام.</div>'
    blurb = c.get("blurb") or ""
    desc = blurb or (f"كل جديد قسم {c['name']}: " + "، ".join(c["subs"]) + ". رصد يومي موثق بالمصادر على قناص الجديد.")
    while len(desc) < 80:
        desc += " نضيف الجديد منه أولاً بأول."
    intro = f'<p class="cat-intro">{esc(blurb)}</p>' if blurb else ""
    cross = [x for x in items if x["category"] != slug][:3]
    cross_html = "".join(card(x, 2) for x in cross)
    cross_sec = (f'<section class="related"><div class="sec-head"><h2>من أقسام أخرى</h2>'
                 f'<a class="more" href="{prefix(2)}">كل الجديد</a></div>'
                 f'<div class="cards" data-count="{len(cross)}">{cross_html}</div></section>') if cross else ""
    ld_col = {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["name"],
              "url": f"{BASE}/category/{slug}/", "description": desc, "inLanguage": "ar",
              "numberOfItems": len(cat_items)}
    ld_bc = ld_breadcrumb([("الرئيسية", BASE + "/"), (c["name"], f"{BASE}/category/{slug}/")])
    body = f"""{header(2, slug)}
<main class="wrap">
{crumbs(2, [("", c["name"])])}
<section class="sec-head"><h1>{esc(c['name'])}</h1><span class="more">{len(cat_items)} مادة منشورة</span></section>
{intro}
<div class="sub-chips" role="group" aria-label="الأقسام الفرعية">{chips}</div>
{filters_html(2, in_category=True)}
<div class="cards" id="cards" data-count="{len(cat_items)}">{listing}</div>
{cross_sec}
</main>
{footer(2)}"""
    write(f"category/{slug}/index.html",
          page(f"{c['name']} — كل جديد اليوم بمصادره | {SITE_NAME}", desc, 2, f"/category/{slug}/",
               body, extra_head=('<meta name="robots" content="noindex,follow">' if not cat_items else "") +
               ld_script(ld_col) + ld_script(ld_bc),
               body_attrs=f' data-category="{slug}" data-prefix="../../"'))

# ---------- all categories ----------
def build_categories_page():
    cat_cards = "".join(
        f'<a class="cat-card" style="--c:{c["color"]}" href="../category/{c["slug"]}/">'
        f'<div class="c-name">{esc(c["name"])}</div>'
        f'<div class="c-count">{sum(1 for it in items if it["category"] == c["slug"])} مادة • {len(c["subs"])} أقسام فرعية</div>'
        f'<div class="c-subs">{esc("، ".join(c["subs"]))}</div></a>'
        for c in cats)
    ld_col = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "كل أقسام قناص الجديد",
              "url": f"{BASE}/categories/", "inLanguage": "ar", "numberOfItems": len(cats),
              "description": "الأقسام التسعة عشر كلها مع أقسامها الفرعية وعدد المواد المنشورة في كل قسم."}
    body = f"""{header(1, "categories")}
<main class="wrap">
{crumbs(1, [("", "كل الأقسام")])}
<section class="sec-head"><h1>كل الأقسام</h1><span class="more">{len(cats)} قسماً</span></section>
<p class="cat-intro">هذه خريطة الموقع كاملة: كل قسم بأقسامه الفرعية وعدد ما نُشر فيه حتى الآن. الأقسام التي لم تحصل على مادة بعد تظهر بعدد صفر، ولا نملؤها بمادة ضعيفة.</p>
<div class="cat-grid">{cat_cards}</div>
</main>
{footer(1)}"""
    write("categories/index.html",
          page(f"كل الأقسام التسعة عشر في قناص الجديد — خريطة الموقع",
               "خريطة أقسام قناص الجديد كاملة: التسعة عشر قسماً كلها مع أقسامها الفرعية وعدد المواد المنشورة في كل قسم حتى الآن.",
               1, "/categories/", body, extra_head=ld_script(ld_col)))

# ---------- item pages ----------
def build_item(it):
    p = "../../"
    cat = catmap[it["category"]]
    facts = ""
    if it.get("facts"):
        rows = "".join(f"<tr><th>{esc(f['k'])}</th><td>{esc(f['v'])}</td></tr>" for f in it["facts"])
        facts = f'<h2>باختصار: الأرقام والحقائق</h2><table class="facts">{rows}</table>'
    def _sec(s):
        out = f"<h2>{esc(s['h'])}</h2>" + "".join(f"<p>{esc(par)}</p>" for par in s.get("p", []))
        if s.get("list"):
            out += '<ul class="plain-list">' + "".join(f"<li>{esc(x)}</li>" for x in s["list"]) + "</ul>"
        return out
    sections = "".join(_sec(s) for s in it["body"])
    links = ""
    if it.get("links"):
        lis = "".join(f'<li><a href="{esc(l["url"])}" rel="noopener" target="_blank">{esc(l.get("label") or l.get("name"))}</a></li>' for l in it["links"])
        links = f'<h2>روابط مباشرة</h2><ul class="link-list">{lis}</ul>'
    srcs = "".join(f'<li><a href="{esc(s["url"])}" rel="noopener" target="_blank">{esc(s["name"])}</a></li>' for s in it["sources"])
    note = ""
    if it.get("notes"):
        note = f'<div class="note-box"><b>ملاحظة تحقق</b>{esc(it["notes"])}</div>'
    claims = ""
    if it.get("claims"):
        rows = "".join(
            f'<tr><th>{esc(c["k"])}</th><td><span class="claim {"ok" if c.get("ok") else "no"}">{esc(c["v"])}</span></td></tr>'
            for c in it["claims"])
        claims = f'<h2>حالة التحقق</h2><table class="facts claims">{rows}</table>'
    related = [x for x in items if x["category"] == it["category"] and x["slug"] != it["slug"]][:3]
    if len(related) < 3:
        for x in items:
            if len(related) >= 3: break
            if x["slug"] != it["slug"] and x not in related:
                related.append(x)
    rel_html = "".join(card(x, 2) for x in related)
    og_img = f"{BASE}/{it['image']['file']}"
    ld_article = {"@context": "https://schema.org", "@type": "Article",
                  "headline": it["title"], "description": it["seo_desc"],
                  "image": og_img, "inLanguage": "ar",
                  "datePublished": it.get("published", it["date"]), "dateModified": it.get("published", it["date"]),
                  "author": {"@type": "Organization", "name": SITE_NAME},
                  "publisher": {"@type": "Organization", "name": SITE_NAME},
                  "mainEntityOfPage": f"{BASE}/item/{it['slug']}/",
                  "articleSection": cat["name"]}
    ld_bc = ld_breadcrumb([("الرئيسية", BASE + "/"), (cat["name"], f"{BASE}/category/{cat['slug']}/"),
                           (it["title"], f"{BASE}/item/{it['slug']}/")])
    body = f"""{header(2)}
<main class="wrap">
{crumbs(2, [(f"category/{cat['slug']}/", cat["name"]), ("", it["title"])])}
<article class="article">
<div class="meta-row"><span class="badge cat" style="--c:{it["color"]}">{esc(it["catname"])}</span><span class="badge kind">{esc(it["kind"])}</span><span class="badge date">نُشر: {ar_date(it.get('published', it['date']))}</span>{('<span class="badge date">تاريخ الحدث: ' + ar_date(it['event_date']) + '</span>') if it.get('event_date') and it['event_date'] != it.get('published', it['date']) else ''}{'<span class="badge warn">تحقق جزئي</span>' if it.get('status') == 'جزئي' else ''}</div>
<h1>{esc(it['title'])}</h1>
<p class="lead">{esc(it['excerpt'])}</p>
<figure class="article-hero"><img class="hero-img" src="{p}{it['image']['file']}" alt="{esc(it['image']['alt'])}" width="1200" height="630"><figcaption class="credit">{esc(it['image']['credit'])} · <a href="{esc(it['image']['source_page'])}" rel="nofollow noopener" target="_blank">صفحة المصدر</a></figcaption></figure>
{sections}
{facts}
{claims}
{links}
{note}
<h2>المصادر</h2>
<ul class="src-list">{srcs}</ul>
</article>
<section class="related">
<div class="sec-head"><h2>ذات صلة</h2><a class="more" href="{p}category/{cat['slug']}/">كل مواد {esc(cat['name'])}</a></div>
<div class="cards" data-count="{len(related)}">{rel_html}</div>
</section>
</main>
{footer(2)}"""
    write(f"item/{it['slug']}/index.html",
          page(it["seo_title"], it["seo_desc"], 2, f"/item/{it['slug']}/", body,
               extra_head=ld_script(ld_article) + ld_script(ld_bc), og_image=og_img, og_type="article"))

# ---------- 404 ----------
def build_404():
    """Served by GitHub Pages for any missing path. Its links are absolute on purpose:
    a relative link cannot resolve correctly from an arbitrary missing URL."""
    body = f"""{header(0)}
<main class="wrap">
<section class="hero"><div class="wrap">
<h1>هذه الصفحة غير موجودة</h1>
<p>الرابط الذي فتحته قد يكون قديماً أو مكتوباً خطأ. كل ما ننشره موجود في الصفحات التالية، ونضيف جديداً كل يوم.</p>
</div></section>
<main class="wrap">
<div class="cat-grid">
<a class="cat-card" href="" style="--c:#0e7c6b"><div class="c-name">الرئيسية</div><div class="c-count">أحدث ما رصدناه اليوم</div></a>
<a class="cat-card" href="categories/" style="--c:#b45309"><div class="c-name">كل الأقسام</div><div class="c-count">19 قسماً وأقسامها الفرعية</div></a>
</div>
<p class="cat-intro" style="margin-top:22px">إن وصلت إلى هنا من رابط داخلي في الموقع، فهذا خطأ منّا ونصلحه. راسلنا عبر حساب الموقع على GitHub.</p>
</main>
{footer(0)}"""
    # NOTE: the 404 base path is hardcoded to /qannas-aljadeed/ (GitHub Pages serves 404.html from the project root, so relative asset URLs would break).
    write("404.html", page(f"الصفحة غير موجودة (404) — {SITE_NAME}",
                           "هذه الصفحة غير موجودة في قناص الجديد. من هنا تعود إلى الرئيسية أو إلى قائمة الأقسام التسعة عشر كلها.",
                           0, "/404.html", body,
                           base_href="/qannas-aljadeed/"))

# ---------- sitemap & robots ----------
def build_sitemap():
    urls = [(BASE + "/", items[0]["date"] if items else "2026-12-02"),
            (BASE + "/categories/", items[0]["date"] if items else "2026-12-02")]
    for c in cats:
        own = [it["date"] for it in items if it["category"] == c["slug"]]
        if not own:
            continue  # empty categories stay out of the sitemap until they hold an item
        urls.append((f"{BASE}/category/{c['slug']}/", max(own)))
    for it in items:
        urls.append((f"{BASE}/item/{it['slug']}/", it["date"]))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod in urls:
        xml.append(f"<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>")
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write(".nojekyll", "")

reset_out()
build_home()
build_categories_page()
build_404()
for c in cats: build_category(c)
for it in items: build_item(it)
build_sitemap()
print(f"BUILD OK: {len(items)} items, {len(cats)} categories")

#!/usr/bin/env python3
"""قناص الجديد — static site builder.
Reads data/items.json + data/categories.json (single source of truth) and emits
index.html, category/<slug>/index.html, item/<slug>/index.html, sitemap.xml, robots.txt.
All internal links are relative; absolute URLs appear only in canonical, og:url and sitemap."""
import json, os, html, datetime, shutil
import evidence

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")   # the only directory that ships
BASE = "https://nxeg.github.io/qannas-aljadeed"

# ---------- lastmod floors ----------
# A page's modification date may never go backwards. Removing an old item from a
# listing lowers the newest item's date, and a lastmod that moves backwards is one
# Google ignores. Keep the high-water mark per page in data/lastmod-floor.json so
# the date stays a promise that holds even when content is removed.
FLOORS_PATH = os.path.join(ROOT, "data", "lastmod-floor.json")
try:
    FLOORS = json.load(open(FLOORS_PATH, encoding="utf-8"))
except Exception:
    FLOORS = {}
FLOORS_DIRTY = False


def floor_date(key, date):
    global FLOORS_DIRTY
    cur = str(FLOORS.get(key) or "")
    date = str(date or "")
    if date > cur:
        FLOORS[key] = date
        FLOORS_DIRTY = True
        return date
    return cur or date


def save_floors():
    if not FLOORS_DIRTY:
        return
    os.makedirs(os.path.dirname(FLOORS_PATH), exist_ok=True)
    json.dump(FLOORS, open(FLOORS_PATH, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, sort_keys=True)
SITE_NAME = "قناص الجديد"
SITE_DESC = "رصد يومي لكل جديد يستحق الذكر: أدوات وتطبيقات، ألعاب، موسيقى، اكتشافات طبية، سيارات، عروض، وأسعار اليوم — بمحتوى عربي أصيل ومصادر موثقة."

# The publisher entity, once, with an @id every page can point at. Without it the
# site has no named publisher: articles carried the name and nothing else.
ORG_ID = BASE + "/#organization"
ORG_JSON = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "@id": ORG_ID,
    "name": SITE_NAME,
    "url": BASE + "/",
    "description": SITE_DESC,
    "logo": {"@type": "ImageObject", "@id": ORG_ID + "#logo",
             "url": BASE + "/assets/icon-512.png", "width": 512, "height": 512},
    "image": {"@id": ORG_ID + "#logo"},
}
AUTHOR_JSON = {"@type": "Person", "name": "أحمد عاشور", "url": BASE + "/author/"}


items = json.load(open(os.path.join(ROOT, "data", "items.json")))

# The date every empty-data fallback uses. It is a fact in the repository, not the clock:
# a build with no items must produce the same bytes whenever it runs.
FALLBACK_DATE = "2026-12-02"
cats = json.load(open(os.path.join(ROOT, "data", "categories.json")))
catmap = {c["slug"]: c for c in cats}
for it in items:
    it["color"] = catmap[it["category"]]["color"]
    it["catname"] = catmap[it["category"]]["name"]
items.sort(key=lambda x: x["date"], reverse=True)

AR_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
import re as _re
_NUM = _re.compile(r'[-\u2212]?\d[\d,\.]*(?:\s?%|\s?٪)?')

def num_iso(text):
    """Escape text and isolate numeric tokens so signs and percents keep their order in RTL."""
    out = esc(text)
    return _NUM.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', out)


def ar_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {AR_MONTHS[int(m)-1]} {int(y)}"
def esc(s): return html.escape(str(s), quote=True)

def prefix(depth): return "../" * depth

# ---------- brand mark (C, the reticle) and the hero field ----------
MARK = ('<svg viewBox="0 0 64 64" fill="none" aria-hidden="true">'
        '<circle cx="32" cy="32" r="19" stroke="currentColor" stroke-width="4"/>'
        '<path d="M32 8v7M32 49v7M8 32h7M49 32h7" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>'
        '<circle cx="32" cy="32" r="5" fill="#8fe3cd"/></svg>')

_ICONS = {
    "phone": '<rect x="8" y="2.5" width="8" height="19" rx="2"/><path d="M11 18.5h2"/>',
    "laptop": '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2.5 19h19"/>',
    "gamepad": '<rect x="2.5" y="7.5" width="19" height="9.5" rx="4.7"/><path d="M7 12.2h3M8.5 10.7v3M15.5 11.8h.01M17.6 13.8h.01"/>',
    "headphones": '<path d="M4.5 14.5v-2a7.5 7.5 0 0 1 15 0v2"/><rect x="3" y="13.5" width="4" height="6" rx="1.6"/><rect x="17" y="13.5" width="4" height="6" rx="1.6"/>',
    "book": '<path d="M4 4.5h7.5A2.5 2.5 0 0 1 14 7v12.5a2.5 2.5 0 0 0-2.5-2.5H4z"/><path d="M20 4.5h-7.5A2.5 2.5 0 0 0 10 7v12.5a2.5 2.5 0 0 1 2.5-2.5H20z"/>',
    "camera": '<path d="M3 8.5h3l1.6-2.5h6.8L16 8.5h5v11H3z"/><circle cx="12" cy="14" r="3.4"/>',
    "car": '<path d="M3.5 16.5v-2l2-5h13l2 5v2"/><path d="M3.5 16.5h17"/><circle cx="7" cy="17.5" r="1.6"/><circle cx="17" cy="17.5" r="1.6"/>',
    "coin": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4"/>',
    "bar": '<path d="M6.5 16.5h11l-1.5-6h-8z"/><path d="M4 19.5h16"/>',
    "tag": '<path d="M3.5 12.5 12 4h7.5v7.5L11 20z"/><circle cx="16" cy="8" r="1.4"/>',
    "pump": '<rect x="4" y="4" width="8" height="16" rx="1.5"/><path d="M12 9h3.5v6.5a2 2 0 0 0 4 0V8l-2-2"/><path d="M6.5 7.5h3"/>',
    "washer": '<rect x="4" y="3" width="16" height="18" rx="2"/><circle cx="12" cy="13.5" r="4.5"/><path d="M7 6.5h2"/>',
    "bulb": '<path d="M9 15.5a5.2 5.2 0 1 1 6 0v2H9z"/><path d="M10 20.5h4"/>',
    "reticle": '<circle cx="12" cy="12" r="7"/><path d="M12 1.5v3.5M12 19v3.5M1.5 12H5M19 12h3.5"/><circle cx="12" cy="12" r="1.8" fill="currentColor" stroke="none"/>',
}

# x%, y%, size px, duration s, dx px, dy px, rotate deg, opacity, icon
_HERO = [
    (6, 12, 34, 41, 14, -10, 6, .16, "phone"),
    (17, 62, 26, 34, -12, 12, -8, .14, "laptop"),
    (29, 9, 30, 46, 10, 16, 5, .12, "gamepad"),
    (41, 66, 34, 38, -16, -8, -6, .13, "headphones"),
    (53, 13, 26, 44, 12, 10, 7, .15, "book"),
    (65, 63, 30, 36, -10, 14, -5, .12, "camera"),
    (77, 17, 32, 42, 16, -12, 6, .14, "car"),
    (89, 58, 28, 40, -14, 10, -7, .13, "coin"),
    (11, 36, 22, 48, 8, 12, 4, .10, "bar"),
    (23, 22, 24, 36, -10, -10, -5, .11, "tag"),
    (35, 42, 28, 45, 12, 8, 6, .12, "pump"),
    (47, 30, 26, 39, -12, 12, -6, .11, "washer"),
    (59, 40, 24, 47, 10, -10, 5, .12, "bulb"),
    (71, 36, 22, 41, -8, 12, -4, .10, "reticle"),
    (83, 42, 26, 37, 14, 8, 6, .12, "reticle"),
    (94, 26, 22, 43, -12, -8, -5, .11, "reticle"),
    (8, 82, 24, 40, 10, -12, 5, .11, "coin"),
    (20, 88, 20, 46, -10, 8, -4, .09, "tag"),
    (44, 86, 22, 38, 12, -10, 6, .10, "bulb"),
    (68, 84, 24, 44, -12, 10, -6, .10, "phone"),
    (86, 86, 20, 42, 10, -8, 4, .09, "laptop"),
]


def hero_art():
    """A calm field of thin line icons behind the hero text.

    One inline sprite, no library and no canvas. Decorative only: the layer is
    pointer-events:none, hidden from assistive tech, and it goes static under
    prefers-reduced-motion (the CSS media query, plus app.js which never wires
    the pointer or scroll listeners in that case).
    """
    syms = "".join(f'<symbol id="hx-{k}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
                   f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{v}</symbol>'
                   for k, v in _ICONS.items())
    uses = "".join(
        f'<svg class="hx" style="left:{x}%;top:{y}%;--s:{size}px;--o:{op};--d:{dur}s;'
        f'--dx:{dx}px;--dy:{dy}px;--r:{rot}deg" aria-hidden="true"><use href="#hx-{icon}"/></svg>'
        for x, y, size, dur, dx, dy, rot, op, icon in _HERO)
    return f'<svg class="hero-sprite" aria-hidden="true" focusable="false" width="0" height="0">{syms}</svg><div class="hero-art" aria-hidden="true">{uses}</div>'


def _clip(s, limit):
    """Trim to <= limit chars at a word boundary, marking the cut with an ellipsis."""
    s = s.strip()
    if len(s) <= limit:
        return s
    cut = s[:limit - 1]
    sp = cut.rfind(" ")
    if sp > limit // 2:
        cut = cut[:sp]
    cut = cut.rstrip(" ،:؛-—.,")
    for conj in (" و", " أو", " في", " من", " على"):
        if cut.endswith(conj):
            cut = cut[: -len(conj)]
    return cut.rstrip(" ،:؛-—.,") + "…"


def fit_title(s, limit=60):
    """Keep the site suffix when the title is too long, trim the part before it."""
    s = s.strip()
    if len(s) <= limit:
        return s
    if " | " in s:
        base, tail = s.rsplit(" | ", 1)
        suffix = " | " + tail
        if len(suffix) < limit // 2:
            return _clip(base, limit - len(suffix)) + suffix
    return _clip(s, limit)


def fit_desc(s, limit=160):
    return _clip(s, limit)


def head(title, desc, depth, canonical_path, extra_head="", og_image=None, og_type="website", base_href=""):
    title = fit_title(title)
    desc = fit_desc(desc)
    p = prefix(depth)
    canonical = BASE + canonical_path
    og_img = og_image or (BASE + "/assets/og-brand.jpg")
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
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{p}assets/apple-touch-icon.png">
{extra_head}
{ld_script(ORG_JSON)}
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
<a class="brand" href="{p}"><span class="mark">{MARK}</span><span>{SITE_NAME}<span class="tagline">الجديد أولاً بأول</span></span></a>
<nav class="main-nav" aria-label="التنقل الرئيسي">{links}</nav>
</div></header>"""

def footer(depth, desc=None):
    p = prefix(depth)
    cols = "".join(f'<li><a href="{p}category/{c["slug"]}/">{esc(c["name"])}</a></li>' for c in cats[:10])
    cols2 = "".join(f'<li><a href="{p}category/{c["slug"]}/">{esc(c["name"])}</a></li>' for c in cats[10:])
    return f"""<footer class="site-footer"><div class="wrap">
<div class="cols">
<div><h4>{SITE_NAME}</h4><p>{esc(desc or SITE_DESC)}</p>
<p style="margin-top:10px"><a href="{p}policy/">سياسة المحتوى</a> · <a href="{p}author/">الكاتب</a> · <a href="{p}contact/">اتصل بنا</a> — نكتب محتوانا بأنفسنا ونوثّق مصادرنا، ونستبعد كل ما يخالفها.</p></div>
<div><h4>الأقسام</h4><ul>{cols}</ul></div>
<div><h4>المزيد</h4><ul>{cols2}</ul></div>
</div>
<div class="fine">© {(items[0]['date'][:4]) if items else FALLBACK_DATE[:4]} {SITE_NAME} — كل الروابط الداخلية نسبية والمصادر منسوبة لأصحابها. آخر تحديث: {ar_date(items[0]['date']) if items else ar_date(FALLBACK_DATE)}.</div>
</div></footer>"""

# The copyright year is the edition's year, not the clock's. A build that reads the clock
# changes every page's bytes at midnight on 1 January, so the "build reproduces what is
# published" check screams about 184 files every new year - an alarm that is always right
# about the bytes and never about the site. Tied to the edition, the same data builds the
# same bytes whenever it is run, and the year still moves when the edition does.
def badges(it):
    return (f'<span class="badge cat" style="--c:{it["color"]}">{esc(it["catname"])}</span>'
            f'<span class="badge kind">{esc(it["kind"])}</span>'
            f'<span class="badge date">{ar_date(it.get("event_date") or it["date"])}</span>')

_DIRECT = [
    ("store.steampowered.com", "صفحة ستيم"),
    ("steampowered.com", "صفحة ستيم"),
    ("playstation.com", "صفحة بلايستيشن"),
    ("xbox.com", "صفحة إكس بوكس"),
    ("play.google.com", "جوجل بلاي"),
    ("apps.apple.com", "أبل ستور"),
    ("music.apple.com", "أبل ميوزك"),
    ("open.spotify.com", "سبوتيفاي"),
    ("youtube.com", "يوتيوب"),
    ("soundcloud.com", "ساوند كلاود"),
    ("anghami.com", "أنغامي"),
    ("f-droid.org", "F-Droid"),
    ("github.com", "جيت هَب"),
    ("instagram.com", "إنستجرام"),
    ("facebook.com", "فيسبوك"),
    ("tiktok.com", "تيك توك"),
    ("google.com/maps", "الخريطة"),
    ("maps.google.com", "الخريطة"),
    ("bandcamp.com", "باند كامب"),
    ("shoroukbookstores.com", "صفحة الكتاب"),
    ("diwanegypt.com", "صفحة الكتاب"),
    ("egbookfair.com", "صفحة الكتاب"),
    ("samawy.com", "صفحة الكتاب"),
    ("docker.com", "موقع دوكر"),
    ("microsoft.com", "موقع مايكروسوفت"),
    ("amazon.com", "موقع أمازون"),
    ("aws.amazon.com", "موقع AWS"),
    ("anthropic.com", "موقع Anthropic"),
    ("claude.com", "موقع Claude"),
    ("openai.com", "موقع OpenAI"),
    ("cursor.com", "موقع كرسر"),
    ("grok.com", "موقع Grok"),
    ("blog.google", "مدونة جوجل"),
    ("nature.com", "الورقة العلمية"),
    ("jamanetwork.com", "الورقة العلمية"),
    ("ema.europa.eu", "صفحة الدواء"),
    ("sfda.gov.sa", "قرار التسجيل"),
    ("cbe.org.eg", "البنك المركزي"),
    ("isagha.com", "أسعار السوق"),
]

def direct_info(it):
    pl = it.get("primary") or []
    if not pl:
        return None
    url = pl[0]["url"]
    label = it.get("cta") or ""
    if not label:
        low = url.lower()
        for frag, lab in _DIRECT:
            if frag in low:
                label = lab
                break
        else:
            label = "موقع الشركة"
    return {"url": url, "label": label}

def direct_btn(it):
    d = direct_info(it)
    if not d:
        return '<span class="btn-direct is-empty" aria-hidden="true"></span>'
    return (f'<a class="btn-direct" href="{esc(d["url"])}" target="_blank" rel="noopener">'
            f'{esc(d["label"])} <span class="ext" aria-hidden="true">↗</span></a>')


def card(it, depth, related=False):
    p = prefix(depth)
    return f"""<article class="card">
<figure class="card-media"><a href="{p}item/{it['slug']}/"><img class="thumb" loading="lazy" src="{p}{it['image']['file']}" alt="{esc(it['image']['alt'])}" width="1200" height="630"></a><span class="credit">{esc(it['image']['credit'])}</span></figure>
<div class="pad">
<div class="badges">{badges(it)}</div>
<h3><a href="{p}item/{it['slug']}/">{esc(it['title'])}</a></h3>
<p class="excerpt">{num_iso(it['excerpt'])}</p>
<div class="card-actions"><a class="btn-detail" href="{p}item/{it['slug']}/">التفاصيل <span class="arrow">◂</span></a>{"" if related else direct_btn(it)}</div>
</div></article>"""

def data_script():
    lite = [{k: it[k] for k in ("slug","title","excerpt","category","subcategory","kind","date","color","catname","tags")}
            | {"event_date": it.get("event_date") or it["date"],
               "image": {"file": it["image"]["file"], "alt": it["image"]["alt"], "credit": it["image"]["credit"]},
               "direct": direct_info(it)} for it in items]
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

def _stamp(html):
    """Give every local .css/.js reference a ?v=<sha256[:8]> of the file's bytes.

    The byte guard can only see a style change if the HTML that references the
    stylesheet changes too. The hash comes from the file's content, never from
    its mtime: an mtime moves without the file changing and does not move when
    a file changes twice in one day.
    """
    import hashlib, re as _re

    def one(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://", "//", "data:")):
            return m.group(0)
        bare = url.split("?")[0]
        if not bare.endswith((".css", ".js")):
            return m.group(0)
        # pages at depth link relatively ("../../assets/style.css"); resolve the
        # reference against the site root so a deep page gets the same hash as
        # the home page instead of being skipped.
        rel = bare
        while rel.startswith("../"):
            rel = rel[3:]
        if rel.startswith("./"):
            rel = rel[2:]
        target = os.path.join(OUT, rel.lstrip("/"))
        if not os.path.isfile(target):
            return m.group(0)
        digest = hashlib.sha256(open(target, "rb").read()).hexdigest()[:8]
        return '%s="%s?v=%s"' % (attr, bare, digest)

    return _re.sub(r'(href|src)="([^"]+\.(?:css|js)(?:\?[^"]*)?)"', one, html)


def write(path, content):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if path.endswith(".html"):
        content = _stamp(content)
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
              "url": BASE + "/", "description": SITE_DESC, "inLanguage": "ar",
              "dateModified": floor_date("home", items[0]["date"] if items else FALLBACK_DATE),
              "publisher": {"@id": ORG_ID}}
    ld_list = {"@context": "https://schema.org", "@type": "ItemList",
               "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                    "url": f"{BASE}/item/{it['slug']}/", "name": it["title"]}
                                   for i, it in enumerate(items[:20])]}
    body = f"""{header(0, "home")}
<section class="hero">{hero_art()}<div class="wrap">
<h1>قنّاص الجديد — كل يوم، فقط ما هو جديد فعلاً ويستحق وقتك</h1>
<p>{esc(SITE_DESC)}</p>
<span class="date-chip">آخر رصد: {ar_date(items[0]['date']) if items else ar_date(FALLBACK_DATE)}</span>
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
    if cat_items:
        # the listing changes when a new item lands in this category, so the page
        # declares its own modification date and the sitemap lastmod has evidence
        ld_col["dateModified"] = floor_date("category:" + slug, max(it["date"] for it in cat_items))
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
{footer(2, desc)}"""
    write(f"category/{slug}/index.html",
          page(f"{c['name']} — كل جديد اليوم بمصادره | {SITE_NAME}", desc, 2, f"/category/{slug}/",
               body, extra_head=('<meta name="robots" content="noindex,follow">' if not cat_items else "") +
               ld_script(ld_col) + ld_script(ld_bc),
               body_attrs=f' data-category="{slug}" data-prefix="../../"'))

# ---------- all categories ----------
def build_categories_page():
    desc = ("خريطة أقسام قناص الجديد كاملة: التسعة عشر قسماً كلها مع أقسامها الفرعية "
            "وعدد المواد المنشورة في كل قسم حتى اليوم.")
    cat_cards = "".join(
        f'<a class="cat-card" style="--c:{c["color"]}" href="../category/{c["slug"]}/">'
        f'<div class="c-name">{esc(c["name"])}</div>'
        f'<div class="c-count">{sum(1 for it in items if it["category"] == c["slug"])} مادة • {len(c["subs"])} أقسام فرعية</div>'
        f'<div class="c-subs">{esc("، ".join(c["subs"]))}</div></a>'
        for c in cats)
    ld_col = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "كل أقسام قناص الجديد",
              "url": f"{BASE}/categories/", "inLanguage": "ar", "numberOfItems": len(cats),
              "dateModified": floor_date("categories", items[0]["date"] if items else FALLBACK_DATE),
              "description": "الأقسام التسعة عشر كلها مع أقسامها الفرعية وعدد المواد المنشورة في كل قسم."}
    body = f"""{header(1, "categories")}
<main class="wrap">
{crumbs(1, [("", "كل الأقسام")])}
<section class="sec-head"><h1>كل الأقسام</h1><span class="more">{len(cats)} قسماً</span></section>
<p class="cat-intro">هذه خريطة الموقع كاملة: كل قسم بأقسامه الفرعية وعدد ما نُشر فيه حتى الآن. الأقسام التي لم تحصل على مادة بعد تظهر بعدد صفر، ولا نملؤها بمادة ضعيفة.</p>
<div class="cat-grid">{cat_cards}</div>
</main>
{footer(1, desc)}"""
    write("categories/index.html",
          page(f"كل الأقسام التسعة عشر في قناص الجديد — خريطة الموقع",
               "خريطة أقسام قناص الجديد كاملة: التسعة عشر قسماً كلها مع أقسامها الفرعية وعدد المواد المنشورة في كل قسم حتى الآن.",
               1, "/categories/", body, extra_head=ld_script(ld_col)))

# ---------- item pages ----------
def _first_sentence(txt, limit=240):
    """One standalone sentence. A FAQ answer has to read on its own, so a
    fragment lifted from the middle of a paragraph is not good enough."""
    txt = str(txt or "").strip()
    for sent in _re.split(r"(?<=[.!؟])\s+", txt):
        sent = sent.strip()
        if len(sent) > 20:
            return sent if len(sent) <= limit else sent[:limit].rsplit(" ", 1)[0] + "…"
    return txt[:limit]


def faq_for(it):
    """Questions this item's own facts answer, and nothing else. Only ai-tools
    carries a FAQ while the idea is on trial: a question the page cannot answer
    in plain words is worse than no question at all."""
    if it.get("category") != "ai-tools":
        return []
    out = []
    when = it.get("event_date") or it.get("date")
    src = ((it.get("sources") or [{}])[0].get("name") or "").split("—")[0].strip()
    if when:
        out.append(("متى نُشر هذا الخبر؟",
                    f"{ar_date(when)}" + (f"، بحسب {src}." if src else ".")))
    want = [("سعر", "كم يكلف استخدامه؟"), ("تكلفة", "كم يكلف استخدامه؟"),
            ("مجان", "هل هو مجاني؟"),
            ("منصة", "على أي منصة أو جهاز يعمل؟"), ("أجهزة", "على أي منصة أو جهاز يعمل؟"),
            ("تشغيل", "على أي منصة أو جهاز يعمل؟")]
    used = set()
    for f in it.get("facts") or []:
        k, v = str(f.get("k", "")), str(f.get("v", ""))
        for kw, q in want:
            if kw in k and q not in used and v:
                out.append((q, f"{k}: {v}." if not v.endswith(".") else f"{k}: {v}"))
                used.add(q)
                break
    for sec in it.get("body", []):
        if _re.search(r"حدود|ما لا|ما لم|لا تقول|لا يوضح|لا يذكر", sec.get("h", "")):
            first = (sec.get("p") or [""])[0]
            if first:
                out.append(("ما الذي لا يوضحه المصدر؟", _first_sentence(first)))
            break
    return out[:4] if len(out) >= 2 else []   # one lonely question is not a FAQ


def faq_block(pairs):
    if not pairs:
        return ""
    rows = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in pairs)
    return f'<section class="faq"><h2>أسئلة سريعة</h2>{rows}</section>'


def faq_ld(pairs):
    if not pairs:
        return ""
    return ld_script({"@context": "https://schema.org", "@type": "FAQPage",
                      "mainEntity": [{"@type": "Question", "name": q,
                                      "acceptedAnswer": {"@type": "Answer", "text": a}}
                                     for q, a in pairs]})

def _related_ring():
    """Every item, in one fixed order: category, then newest first, then slug.
    Pages without a date in their slug still sort by their date field, and the slug
    is the final tiebreaker, so the order never depends on dictionary order or on
    when the build ran. Same input, same ring, every build."""
    return sorted(items, key=lambda x: (x["category"], x.get("date") or "", x["slug"]))


_RELATED_RING = None
_RELATED_INDEX = None


def related_for(it, n=5):
    """The next n items in the ring, wrapping around.

    A ring is what makes the inlink floor real: every item sits in exactly n other
    items' blocks, so no page can be left with the homepage as its only inlink. The
    neighbours are mostly from the same category (the ring is category-major) and
    near in date, which is what "related" should mean here; at a category boundary
    it continues into the next one instead of padding with a weak match.
    """
    global _RELATED_RING, _RELATED_INDEX
    if _RELATED_RING is None:
        _RELATED_RING = _related_ring()
        _RELATED_INDEX = {x["slug"]: i for i, x in enumerate(_RELATED_RING)}
    n_items = len(_RELATED_RING)
    if n_items <= 1:
        return []
    start = _RELATED_INDEX[it["slug"]]
    out = []
    for k in range(1, min(n, n_items - 1) + 1):
        cand = _RELATED_RING[(start + k) % n_items]
        if cand["slug"] != it["slug"]:
            out.append(cand)
    return out


def build_item(it):
    p = "../../"
    desc = it["seo_desc"]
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
        links = f'<h2>مراجع ثانوية</h2><ul class="link-list">{lis}</ul>'
    primary = ""
    pl = it.get("primary") or []
    if pl:
        first, rest = pl[0], pl[1:]
        main_a = f'<a class="pb-main" href="{esc(first["url"])}" rel="noopener" target="_blank">{esc(first["label"])}</a>'
        rest_lis = "".join(f'<li><a href="{esc(x["url"])}" rel="noopener" target="_blank">{esc(x["label"])}</a></li>' for x in rest)
        rest_html = f'<ul class="pb-more">{rest_lis}</ul>' if rest else ""
        primary = ('<section class="primary-block"><p class="pb-eyebrow">الشيء نفسه — اضغط للوصول إليه</p>'
                   f'{main_a}{rest_html}</section>')
    else:
        why = esc(it.get("no_primary") or "لا يوجد للشيء صفحة رسمية تفتحه مباشرة.")
        primary = f'<section class="primary-block pb-none"><p class="pb-eyebrow">بلا رابط مباشر</p><p>{why}</p></section>'
    value = ""
    vl = it.get("value") or []
    if vl:
        rows = "".join(f'<div class="v-row"><dt>{esc(v["k"])}</dt><dd>{num_iso(v["v"])}</dd></div>' for v in vl)
        value = f'<section class="value-block"><h2>ما يضيفه قناص الجديد</h2><dl>{rows}</dl></section>'
    news = ""
    nl = it.get("news") or []
    about = it.get("about") or ""
    if nl or about or it.get("news_note"):
        parts = ""
        if about:
            parts += "".join(f"<p>{esc(x)}</p>" for x in ([about] if isinstance(about, str) else about))
        for n in nl:
            img = ""
            im = n.get("image") or {}
            if im.get("file"):
                img = (f'<figure class="news-img"><img src="{p}{esc(im["file"])}" alt="{esc(im.get("alt") or n["headline"])}" loading="lazy" width="800">'
                       f'<figcaption class="credit">{esc(im.get("credit") or n["outlet"])} · '
                       f'<a href="{esc(im.get("source_url") or n["url"])}" rel="nofollow noopener" target="_blank">المصدر</a></figcaption></figure>')
            parts += (f'<article class="news-item"><h3><a href="{esc(n["url"])}" rel="nofollow noopener" target="_blank">{esc(n["headline"])}</a></h3>'
                      f'<p class="news-meta">{esc(n["outlet"])} · {ar_date(n["date"])}</p>{img}'
                      f'<p class="news-sum">{esc(n["summary"])}</p></article>')
        if not nl and it.get("news_note"):
            parts += f'<p class="news-none">{esc(it["news_note"])}</p>'
        news = f'<section class="news-block"><h2>أخبار ومعلومات</h2>{parts}</section>'
    srcs = "".join(f'<li><a href="{esc(s["url"])}" rel="noopener" target="_blank">{esc(s["name"])}</a></li>' for s in it["sources"])
    note = ""
    repair = ""
    if it.get("repair"):
        r = it["repair"]
        repair = (f'<div class="note-box repair"><b>تحت الإصلاح — {ar_date(r.get("since"))}</b>'
                  f'{esc(r.get("reason", ""))}</div>')
    if it.get("notes"):
        note = f'<div class="note-box"><b>ملاحظة تحقق</b>{esc(it["notes"])}</div>'
    _bn = []
    for _e in (it.get("primary") or []) + (it.get("links") or []) + ((it.get("evidence") or {}).get("shots") or []):
        _t = str((_e or {}).get("blocked_note") or "").strip()
        if _t and _t not in _bn:
            _bn.append(_t)
    if _bn:
        note += '<div class="note-box nb-blocked"><b>ملاحظات على الوصول</b>' + "".join(f"<p>{esc(t)}</p>" for t in _bn) + '</div>'
    claims = ""
    if it.get("claims"):
        rows = "".join(
            f'<tr><th>{esc(c["k"])}</th><td><span class="claim {"ok" if c.get("ok") else "no"}">{esc(c["v"])}</span></td></tr>'
            for c in it["claims"])
        claims = f'<h2>حالة التحقق</h2><table class="facts claims">{rows}</table>'
    ev_html = evidence.render_block(it, p, esc, ar_date)
    related = related_for(it)
    rel_html = "".join(card(x, 2, related=True) for x in related)
    og_img = f"{BASE}/{it['image']['file']}"
    ld_article = {"@context": "https://schema.org", "@type": "Article",
                  "headline": it["title"], "description": it["seo_desc"],
                  "image": og_img, "inLanguage": "ar",
                  "datePublished": it.get("published", it["date"]), "dateModified": it.get("published", it["date"]),
                  "author": AUTHOR_JSON,
                  "publisher": {"@id": ORG_ID},
                  "mainEntityOfPage": f"{BASE}/item/{it['slug']}/",
                  "articleSection": cat["name"]}
    ld_bc = ld_breadcrumb([("الرئيسية", BASE + "/"), (cat["name"], f"{BASE}/category/{cat['slug']}/"),
                           (it["title"], f"{BASE}/item/{it['slug']}/")])
    faq_pairs = faq_for(it)
    faq_block_html = faq_block(faq_pairs)
    body = f"""{header(2)}
<main class="wrap">
{crumbs(2, [(f"category/{cat['slug']}/", cat["name"]), ("", it["title"])])}
<article class="article">
<div class="meta-row"><span class="badge cat" style="--c:{it["color"]}">{esc(it["catname"])}</span><span class="badge kind">{esc(it["kind"])}</span><span class="badge date">نُشر: {ar_date(it.get('published', it['date']))}</span>{('<span class="badge date">تاريخ الحدث: ' + ar_date(it['event_date']) + '</span>') if it.get('event_date') and it['event_date'] != it.get('published', it['date']) else ''}{'<span class="badge warn">تحقق جزئي</span>' if it.get('status') == 'جزئي' else ''}</div>
<h1>{esc(it['title'])}</h1>
<p class="lead">{num_iso(it['excerpt'])}</p>
{primary}
{value}
<figure class="article-hero"><img class="hero-img" src="{p}{it['image']['file']}" alt="{esc(it['image']['alt'])}" width="1200" height="630"><figcaption class="credit">{esc(it['image']['credit'])} · <a href="{esc(it['image']['source_page'])}" rel="nofollow noopener" target="_blank">صفحة المصدر</a></figcaption></figure>
{sections}
{facts}
{claims}
{news}
{links}
{repair}
{note}
{ev_html}
{faq_block_html}
<h2>المصادر</h2>
<ul class="src-list">{srcs}</ul>
</article>
<section class="related">
<div class="sec-head"><h2>ذات صلة</h2><a class="more" href="{p}category/{cat['slug']}/">كل مواد {esc(cat['name'])}</a></div>
<div class="cards" data-count="{len(related)}">{rel_html}</div>
</section>
</main>
{footer(2, desc)}"""
    write(f"item/{it['slug']}/index.html",
          page(it["seo_title"], it["seo_desc"], 2, f"/item/{it['slug']}/", body,
               extra_head=ld_script(ld_article) + ld_script(ld_bc) + faq_ld(faq_pairs), og_image=og_img, og_type="article"))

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

# ---------- redirects for pages that used to exist ----------

def build_redirects():
    """Every URL this site ever published keeps answering, even after its item leaves.

    Google kept sending visitors to /item/music-hala-rani-fihaa-2026-12-06/ months after the
    item was removed on 10 December (Apple pulled the album page, so the item lost its
    verified source). The page answered 404, the sitemap had forgotten it, and nothing in the
    repo said it had ever existed: gh-pages is force-pushed as a single commit, so it has no
    history to compare against. data/published-slugs.json is that record now.

    GitHub Pages serves static files only, so this is not an HTTP 301. It is the strongest
    thing static hosting allows: a meta refresh to the new URL, a canonical pointing there,
    noindex so the redirect page never competes with its target, and a visible link for
    anyone whose browser ignores the refresh.
    """
    mpath = os.path.join(ROOT, "data", "published-slugs.json")
    try:
        manifest = {x["slug"]: x for x in json.load(open(mpath, encoding="utf-8"))}
    except FileNotFoundError:
        manifest = {}
    live = {it["slug"]: it for it in items}
    for slug, it in live.items():
        e = manifest.setdefault(slug, {"slug": slug, "first": it.get("date")})
        e.update({"category": it.get("category"), "title": it.get("title"), "status": "published"})
    cat_slugs = {c["slug"] for c in cats}
    written = 0
    for slug, e in manifest.items():
        if slug in live:
            continue
        cat = e.get("category")
        target = f"/category/{cat}/" if cat in cat_slugs else "/"
        title = e.get("title") or slug
        body = f"""{header(2)}
<main class="wrap">
<section class="sec-head"><h1>هذه المادة لم تعد على الموقع</h1></section>
<article class="prose">
<p>«{esc(title)}» كانت منشورة هنا، ثم أُزيلت. سبب الإزالة مسجّل في <a href="{prefix(2)}policy/">سياسة المحتوى</a> وفي سجل الإزالة داخل المستودع، ولا نحذف عنواناً بصمت.</p>
<p>لو وصلت من رابط قديم، هذا هو المكان الذي انتقلت إليه المادة:</p>
<p><a class="btn-detail" href="{prefix(2)}{target.lstrip("/")}">{"كل مواد القسم" if cat in cat_slugs else "الصفحة الرئيسية"} <span class="arrow">◂</span></a></p>
</article>
</main>
{footer(2)}"""
        # absolute, not root-relative: this is a GitHub Pages *project* site, so
        # "/category/x/" would point at the domain root and land on GitHub's own 404.
        extra = (f'<meta http-equiv="refresh" content="0; url={BASE}{target}">\n'
                 f'<meta name="robots" content="noindex,follow">\n')
        # The head must not read like the article. A forwarder titled with the old headline
        # promises the article and delivers a notice: whoever reads the title (a crawler, a
        # search result, a reviewer) sees a page that lies about itself.
        cat_name = next((c["name"] for c in cats if c["slug"] == cat), "قسمها")
        write(f"item/{slug}/index.html",
              page(f"المادة لم تعد على الموقع — {cat_name}",
                   f"هذه المادة أُزيلت من قناص الجديد، والرابط يوصل إلى قسم {cat_name}.",
                   2, target, body, extra_head=extra))
        written += 1
    json.dump([manifest[k] for k in sorted(manifest)], open(mpath, "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    if written:
        print(f"redirects: {written} page(s) that used to exist")

# ---------- sitemap & robots ----------

def build_policy():
    desc = "سياسة المحتوى في قناص الجديد: نكتب محتوانا بأنفسنا، نوثّق كل مصدر، ونستبعد ما يخالف سياستنا."
    body = f"""{header(1, "policy")}
<main class="wrap">
{crumbs(1, [("policy/", "سياسة المحتوى")])}
<section class="sec-head"><h1>سياسة المحتوى</h1></section>
<article class="prose">
<p>نكتب محتوانا بأنفسنا ونوثّق مصادرنا.</p>
<p>ونستبعد من الصور والمحتوى: العُري أو الإيحاء الجنسي، ورموز الأديان الأخرى، والقمار، والتمويل بالفوائد أو التداول بالهامش.</p>
<p>كل مادة منشورة تحمل أدلتها: لقطات من صفحات المصادر، بتاريخ رصد مكتوب، وروابط تفتح الشيء المذكور مباشرة. وإن تعذّر فتح رابط قديم، نذكر ذلك صراحةً في المادة ولا نستبدله برابط آخر.</p>
<p>حين نخطئ في مادة منشورة، نصحّحها ونذكر التصحيح في مكانه، ولا نحذف المادة من عنوانها.</p>
</article>
</main>
{footer(1, desc)}"""
    write("policy/index.html", page("سياسة المحتوى — كيف نكتب ونوثّق | " + SITE_NAME, desc, 1, "/policy/", body))


def build_author():
    desc = "من يملك قناص الجديد: ما يُراجع قبل نشر أي مادة، وإفصاح عن استخدام الأدوات، وكيف تتواصل مع الموقع."
    body = f"""{header(1, "author")}
<main class="wrap">
{crumbs(1, [("author/", "الكاتب")])}
<section class="sec-head"><h1>أحمد عاشور</h1></section>
<article class="prose">
<p>قناص الجديد موقع عربي يرصد كل يوم ما يستحق الذكر: أدوات وتطبيقات، ألعاب، موسيقى، اكتشافات طبية، سيارات، عروض وأسعار.</p>
<h2>ما يُراجع قبل النشر</h2>
<ul>
<li>كل مادة تحمل أدلتها: لقطات من صفحات المصادر، بتاريخ رصد مكتوب، وروابط تفتح الشيء المذكور مباشرة.</li>
<li>الأرقام تُنقل كما تعرضها المنصة نفسها، وأي فرق بين رقمين يُذكر صراحةً بدل اختيار واحد منهما.</li>
<li>ما لا يمكن التحقق منه يُكتب على أنه غير مؤكد، ولا يُقدَّم كأنه مؤكد.</li>
</ul>
<h2>إفصاح</h2>
<p>الصياغة والتحرير يتمّان بمساعدة أدوات، والمراجعة النهائية ومسؤولية النشر على القائم على الموقع. وسياسة المحتوى كاملة في <a href="../policy/">صفحة السياسة</a>.</p>
<h2>كيف تتواصل معنا</h2>
<p>عبر <a href="../contact/">صفحة التواصل</a>: نموذج يصل إلى بريد الموقع مباشرة، والبريد نفسه لا يُعرض على الصفحة.</p>
</article>
</main>
{footer(1, desc)}"""
    write("author/index.html", page("أحمد عاشور — مالك قناص الجديد | " + SITE_NAME, desc, 1, "/author/", body))


def build_contact():
    desc = "راسل قناص الجديد: تصحيح مادة، أو ملاحظة على مصدر، أو اقتراح موضوع. النموذج يصل مباشرة إلى بريد الموقع."
    body = f"""{header(1, "contact")}
<main class="wrap">
{crumbs(1, [("contact/", "اتصل بنا")])}
<section class="sec-head"><h1>اتصل بنا</h1></section>
<article class="prose">
<p>استخدم النموذج ده لتصحيح مادة، أو للتنبيه إلى رابط لم يعد يفتح، أو لاقتراح موضوع. الرسالة تصل إلى بريد الموقع مباشرة، والبريد نفسه لا يُعرض على الصفحة.</p>
<form class="cform" action="https://api.web3forms.com/submit" method="POST" accept-charset="utf-8">
<input type="hidden" name="access_key" value="980be367-ce43-4e26-ac7d-12f7ddc91c86">
<input type="hidden" name="subject" value="قناص — رسالة جديدة">
<input type="hidden" name="from_name" value="قناص الجديد — نموذج التواصل">
<label class="fl"><span>اسمك</span><input type="text" name="name" required autocomplete="name"></label>
<label class="fl"><span>بريدك (لا يُنشر)</span><input type="email" name="email" required autocomplete="email"></label>
<label class="fl"><span>رابط الصفحة (اختياري)</span><input type="text" name="page" inputmode="url"></label>
<label class="fl"><span>رسالتك</span><textarea name="message" rows="6" required></textarea></label>
<button class="btn" type="submit">إرسال</button>
</form>
</article>
</main>
{footer(1, desc)}"""
    write("contact/index.html", page("اتصل بنا — تصحيح مادة أو ملاحظة على مصدر | " + SITE_NAME, desc, 1, "/contact/", body))

def build_sitemap():
    # lastmod is a promise that the page changed, so it is only emitted where the
    # page itself carries the date that backs it: item pages (their published date),
    # the home and category listings (dateModified in their JSON-LD). The policy,
    # author and contact pages are static text - they get no lastmod at all, because
    # borrowing the newest item's date there would be a false promise, and one false
    # promise weakens the 158 real ones.
    urls = [(BASE + "/", floor_date("home", items[0]["date"] if items else FALLBACK_DATE)),
            (BASE + "/categories/", floor_date("categories", items[0]["date"] if items else FALLBACK_DATE)),
            (BASE + "/policy/", None),
            (BASE + "/author/", None),
            (BASE + "/contact/", None)]
    for c in cats:
        own = [it["date"] for it in items if it["category"] == c["slug"]]
        if not own:
            continue  # empty categories stay out of the sitemap until they hold an item
        urls.append((f"{BASE}/category/{c['slug']}/", floor_date("category:" + c["slug"], max(own))))
    for it in items:
        urls.append((f"{BASE}/item/{it['slug']}/", it.get("published", it["date"])))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod in urls:
        if lastmod:
            xml.append(f"<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod></url>")
        else:
            xml.append(f"<url><loc>{loc}</loc></url>")
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml))
    # one sitemap at a fixed address that is rewritten on every build. A dated
    # filename dies the next day and leaves robots.txt pointing at a 404.
    write("robots.txt", (f"User-agent: *\nAllow: /\n"
                         f"Sitemap: {BASE}/sitemap.xml\n"))
    write(".nojekyll", "")
    save_floors()
    # files that must survive a rebuild (search-console verification, etc.)
    st = os.path.join(ROOT, "static")
    if os.path.isdir(st):
        shutil.copytree(st, OUT, dirs_exist_ok=True)

reset_out()
build_home()
build_categories_page()
build_policy()
build_author()
build_contact()
build_404()
for c in cats: build_category(c)
for it in items: build_item(it)
build_redirects()
build_sitemap()
print(f"BUILD OK: {len(items)} items, {len(cats)} categories")

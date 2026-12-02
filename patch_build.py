# -*- coding: utf-8 -*-
"""Reviewer round 1: navigation, publication dates, per-claim status, sitemap hygiene."""
import re

s = open("build.py", encoding="utf-8").read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:60], s.count(old))
    s = s.replace(old, new)

# 1) body sections support bulleted lists
rep('''    sections = "".join(
        f"<h2>{esc(s['h'])}</h2>" + "".join(f"<p>{esc(par)}</p>" for par in s["p"])
        for s in it["body"])''',
'''    def _sec(s):
        out = f"<h2>{esc(s['h'])}</h2>" + "".join(f"<p>{esc(par)}</p>" for par in s.get("p", []))
        if s.get("list"):
            out += '<ul class="plain-list">' + "".join(f"<li>{esc(x)}</li>" for x in s["list"]) + "</ul>"
        return out
    sections = "".join(_sec(s) for s in it["body"])''')

# 2) datePublished = the day this site published the page, not the event date
rep('"datePublished": it["date"], "dateModified": it["date"],',
    '"datePublished": it.get("published", it["date"]), "dateModified": it.get("published", it["date"]),')

# 3) meta row: published vs event date, plus partial-verification badge
rep('''<span class="badge date">نُشر: {ar_date(it['date'])}</span>{('<span class="badge date">تاريخ الحدث: ' + ar_date(it['event_date']) + '</span>') if it.get('event_date') and it['event_date'] != it['date'] else ''}''',
'''<span class="badge date">نُشر: {ar_date(it.get('published', it['date']))}</span>{('<span class="badge date">تاريخ الحدث: ' + ar_date(it['event_date']) + '</span>') if it.get('event_date') and it['event_date'] != it.get('published', it['date']) else ''}{'<span class="badge warn">تحقق جزئي</span>' if it.get('status') == 'جزئي' else ''}''')

# 4) per-claim verification table
rep('''    related = [x for x in items if x["category"] == it["category"] and x["slug"] != it["slug"]][:3]''',
'''    claims = ""
    if it.get("claims"):
        rows = "".join(
            f'<tr><th>{esc(c["k"])}</th><td><span class="claim {"ok" if c.get("ok") else "no"}">{esc(c["v"])}</span></td></tr>'
            for c in it["claims"])
        claims = f'<h2>حالة التحقق</h2><table class="facts claims">{rows}</table>'
    related = [x for x in items if x["category"] == it["category"] and x["slug"] != it["slug"]][:3]''')
rep('''{facts}
{links}''', '''{facts}
{claims}
{links}''')

# 5) navigation: every category reachable through one page
rep('''    nav = [("", "الرئيسية", "home")]
    for slug in ["ai-tools", "prices-metals", "coupons", "reels-trends"]:
        nav.append((f"category/{slug}/", catmap[slug]["name"], slug))''',
'''    nav = [("", "الرئيسية", "home"), ("categories/", "كل الأقسام", "categories"),
           ("category/prices-metals/", "أسعار اليوم", "prices-metals"),
           ("category/reels-trends/", "تريندات ريلز", "reels-trends"),
           ("category/coupons/", "كوبونات وعروض", "coupons")]''')

# 6) empty category pages: noindex until they hold an item
rep('''          page(f"{c['name']} — جديد اليوم | {SITE_NAME}", desc, 2, f"/category/{slug}/",
               body, extra_head=ld_script(ld_col) + ld_script(ld_bc),''',
'''          page(f"{c['name']} — جديد اليوم | {SITE_NAME}", desc, 2, f"/category/{slug}/",
               body, extra_head=('<meta name="robots" content="noindex,follow">' if not cat_items else "") +
               ld_script(ld_col) + ld_script(ld_bc),''')

# 7) all-categories page
rep('''# ---------- item pages ----------''',
'''# ---------- all categories ----------
def build_categories_page():
    cat_cards = "".join(
        f'<a class="cat-card" style="--c:{c["color"]}" href="../category/{c["slug"]}/">'
        f'<div class="c-name">{esc(c["name"])}</div>'
        f'<div class="c-count">{sum(1 for it in items if it["category"] == c["slug"])} مادة • {len(c["subs"])} أقسام فرعية</div>'
        f'<div class="c-subs">{esc("، ".join(c["subs"]))}</div></a>'
        for c in cats)
    ld_col = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "كل أقسام قناص الجديد",
              "url": f"{BASE}/categories/", "inLanguage": "ar",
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
          page(f"كل الأقسام — {SITE_NAME}", "الأقسام التسعة عشر في قناص الجديد مع أقسامها الفرعية وعدد المواد في كل قسم.",
               1, "/categories/", body, extra_head=ld_script(ld_col)))

# ---------- item pages ----------''')

# 8) sitemap: only categories that hold an item, plus the categories page
rep('''    urls = [(BASE + "/", items[0]["date"] if items else "2026-12-02")]
    for c in cats:
        lastmod = max([it["date"] for it in items if it["category"] == c["slug"]], default="2026-12-02")
        urls.append((f"{BASE}/category/{c['slug']}/", lastmod))''',
'''    urls = [(BASE + "/", items[0]["date"] if items else "2026-12-02"),
            (BASE + "/categories/", items[0]["date"] if items else "2026-12-02")]
    for c in cats:
        own = [it["date"] for it in items if it["category"] == c["slug"]]
        if not own:
            continue  # empty categories stay out of the sitemap until they hold an item
        urls.append((f"{BASE}/category/{c['slug']}/", max(own)))''')

# 9) build call
rep('''build_home()
for c in cats: build_category(c)''',
'''build_home()
build_categories_page()
for c in cats: build_category(c)''')

open("build.py", "w", encoding="utf-8").write(s)
print("build.py patched")

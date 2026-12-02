#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quality gate for قناص الجديد. Must pass before any deploy.

Checks the data AND the generated site/ output: required fields, per-claim
verification, unique titles/descriptions with length floors, canonical and
og:url against each page's own path, og:type, one H1 per page, valid JSON-LD of
the expected type, sitemap set equality in both directions, noindex on empty
categories, broken links, duplicate titles, and the halal content flags.
"""
import json, os, re, sys, datetime
from urllib.parse import urljoin, unquote

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
BASE = "https://ahmedashour3020.github.io/qannas-aljadeed"

errors, warnings = [], []

items = json.load(open(os.path.join(ROOT, "data", "items.json"), encoding="utf-8"))
cats = json.load(open(os.path.join(ROOT, "data", "categories.json"), encoding="utf-8"))
catmap = {c["slug"]: c for c in cats}

# ---------------------------------------------------------------- data checks
REQUIRED = ["id", "slug", "title", "seo_title", "seo_desc", "excerpt", "category",
            "subcategory", "kind", "date", "published", "body", "sources", "tags", "status"]
slugs, titles, descs = set(), set(), set()

for it in items:
    ref = it.get("slug", "?")
    for f in REQUIRED:
        if f not in it or it[f] in (None, ""):
            errors.append(f"{ref}: missing/empty field '{f}'")
    if it["slug"] in slugs:
        errors.append(f"{ref}: duplicate slug")
    slugs.add(it["slug"])
    if it["seo_title"] in titles:
        errors.append(f"{ref}: duplicate seo_title")
    titles.add(it["seo_title"])
    if it["seo_desc"] in descs:
        errors.append(f"{ref}: duplicate seo_desc")
    descs.add(it["seo_desc"])
    if not (30 <= len(it["seo_title"]) <= 70):
        warnings.append(f"{ref}: seo_title length {len(it['seo_title'])} outside 30-70")
    if not (80 <= len(it["seo_desc"]) <= 170):
        warnings.append(f"{ref}: seo_desc length {len(it['seo_desc'])} outside 80-170")
    if it["category"] not in catmap:
        errors.append(f"{ref}: unknown category {it['category']}")
    elif it["subcategory"] not in catmap[it["category"]]["subs"]:
        errors.append(f"{ref}: subcategory '{it['subcategory']}' not in {it['category']} subs")
    for dfield in ("date", "event_date", "published"):
        try:
            datetime.date.fromisoformat(it[dfield])
        except Exception:
            errors.append(f"{ref}: bad {dfield} '{it.get(dfield)}'")
    thumb = os.path.join(SITE, "assets", "thumbs", it["slug"] + ".png")
    if not os.path.exists(thumb):
        errors.append(f"{ref}: missing thumbnail {thumb}")
    if not it.get("sources"):
        errors.append(f"{ref}: no sources")
    for s in it.get("sources", []):
        if not s["url"].startswith("https://"):
            errors.append(f"{ref}: non-https source {s['url']}")
    if it.get("status") not in ("موثق", "جزئي"):
        errors.append(f"{ref}: status must be موثق or جزئي, got {it.get('status')!r}")
    if it.get("status") == "جزئي":
        cl = it.get("claims") or []
        if not cl:
            errors.append(f"{ref}: partial item without per-claim table")
        elif not any(c.get("ok") is False for c in cl):
            errors.append(f"{ref}: partial item but every claim marked ok")
    if it.get("claims") and it.get("status") != "جزئي" and any(c.get("ok") is False for c in it["claims"]):
        errors.append(f"{ref}: unconfirmed claim on an item marked موثق")
    if it["published"] < it["date"]:
        errors.append(f"{ref}: published before the event date")
    if not it.get("body") or sum(len(s.get("p", [])) for s in it["body"]) < 2:
        errors.append(f"{ref}: body too thin for a detail page")
    blob = json.dumps(it, ensure_ascii=False)
    for bad in ["قمار", "كازينو", "رافعة مالية", "خمر", "كحول"]:
        if bad in blob:
            errors.append(f"{ref}: forbidden term '{bad}' in content")

# ------------------------------------------------------- generated-site checks
if not os.path.isdir(SITE):
    print("QUALITY GATE FAILED — site/ was not built")
    sys.exit(1)

forbidden_at_root = ["build.py", "validate.py", "gen_thumbs.py", "PLAN.md", "data",
                     "qa-screenshots", "patch_items.py", "patch_build.py", "patch_build2.py"]
for name in forbidden_at_root:
    if os.path.exists(os.path.join(SITE, name)):
        errors.append(f"site/: build input '{name}' must not ship")

pages = []
for dirpath, _, files in os.walk(SITE):
    for fn in files:
        if fn.endswith(".html"):
            pages.append(os.path.join(dirpath, fn))

def page_path(full):
    rel = os.path.relpath(full, SITE).replace(os.sep, "/")
    if rel.endswith("index.html"):
        rel = rel[: -len("index.html")]
        return "/" + rel if rel else "/"
    return "/" + rel

JSONLD_FIELDS = {
    "Article": ["headline", "datePublished", "image", "mainEntityOfPage", "author", "publisher"],
    "CollectionPage": ["name", "url"],
    "BreadcrumbList": ["itemListElement"],
    "WebSite": ["name", "url"],
    "ItemList": ["itemListElement"],
}

def expected_types(path):
    if path == "/":
        return {"WebSite", "ItemList"}
    if path == "/categories/":
        return {"CollectionPage"}
    if path.startswith("/category/"):
        return {"CollectionPage", "BreadcrumbList"}
    if path.startswith("/item/"):
        return {"Article", "BreadcrumbList"}
    return set()

def is_empty_category(path):
    m = re.fullmatch(r"/category/([a-z0-9-]+)/", path)
    return bool(m) and not any(it["category"] == m.group(1) for it in items)

seen_titles, seen_descs = {}, {}
indexable = set()

for full in pages:
    txt = open(full, encoding="utf-8").read()
    rel = os.path.relpath(full, SITE).replace(os.sep, "/")
    path = page_path(full)

    m = re.search(r"<title>(.*?)</title>", txt, re.S)
    if not m:
        errors.append(f"{rel}: missing <title>")
        title = ""
    else:
        title = m.group(1).strip()
    m = re.search(r'<meta name="description" content="(.*?)">', txt, re.S)
    if not m:
        errors.append(f"{rel}: missing meta description")
        desc = ""
    else:
        desc = m.group(1).strip()

    if len(title) < 36:
        errors.append(f"{rel}: title only {len(title)} chars (floor 36)")
    elif len(title) > 70:
        warnings.append(f"{rel}: title {len(title)} chars (over 70)")
    if len(desc) < 80:
        errors.append(f"{rel}: description only {len(desc)} chars (floor 80)")
    elif len(desc) > 170:
        warnings.append(f"{rel}: description {len(desc)} chars (over 170)")
    if title:
        if title in seen_titles:
            errors.append(f"{rel}: duplicate title, also on {seen_titles[title]}")
        seen_titles[title] = rel
    if desc:
        if desc in seen_descs:
            errors.append(f"{rel}: duplicate description, also on {seen_descs[desc]}")
        seen_descs[desc] = rel

    # canonical + og:url must name this page's own address
    m = re.search(r'<link rel="canonical" href="(.*?)">', txt)
    if not m:
        errors.append(f"{rel}: missing canonical")
    else:
        want = BASE + path
        if m.group(1) != want:
            errors.append(f"{rel}: canonical {m.group(1)} != {want}")
    m = re.search(r'<meta property="og:url" content="(.*?)">', txt)
    if not m:
        errors.append(f"{rel}: missing og:url")
    elif m.group(1) != BASE + path:
        errors.append(f"{rel}: og:url {m.group(1)} != {BASE + path}")

    # og:type
    m = re.search(r'<meta property="og:type" content="(.*?)">', txt)
    want_type = "article" if path.startswith("/item/") else "website"
    if not m:
        errors.append(f"{rel}: missing og:type")
    elif m.group(1) != want_type:
        errors.append(f"{rel}: og:type {m.group(1)} should be {want_type}")

    # exactly one h1
    h1s = re.findall(r"<h1[ >]", txt)
    if len(h1s) != 1:
        errors.append(f"{rel}: {len(h1s)} <h1> tags (need exactly 1)")

    # JSON-LD blocks: valid JSON, expected types
    want = expected_types(path)
    found = set()
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
        try:
            obj = json.loads(block)
        except Exception as e:
            errors.append(f"{rel}: invalid JSON-LD ({e})")
            continue
        for o in (obj if isinstance(obj, list) else [obj]):
            if not isinstance(o, dict) or not o.get("@type"):
                continue
            t = o["@type"]
            found.add(t)
            need = JSONLD_FIELDS.get(t)
            if need:
                gone = [f for f in need if not o.get(f)]
                if gone:
                    errors.append(f"{rel}: JSON-LD {t} missing fields {gone}")
            if t == "CollectionPage" and "numberOfItems" not in o and not o.get("sameAs"):
                errors.append(f"{rel}: JSON-LD CollectionPage needs numberOfItems or sameAs")
            if t == "Article" and o.get("datePublished"):
                try:
                    datetime.date.fromisoformat(str(o["datePublished"]))
                except Exception:
                    errors.append(f"{rel}: Article datePublished '{o['datePublished']}' is not a date")
    missing = want - found
    if missing:
        errors.append(f"{rel}: JSON-LD missing types {sorted(missing)}")

    # robots / indexability
    noindex = 'name="robots" content="noindex' in txt
    empty = is_empty_category(path)
    if empty and not noindex:
        errors.append(f"{rel}: empty category page must be noindex")
    if noindex and not empty:
        errors.append(f"{rel}: unexpected noindex on {path}")
    if not noindex and path != "/404.html":
        indexable.add(path)

    # images need alt
    for im in re.findall(r"<img [^>]*>", txt):
        if "alt=" not in im:
            errors.append(f"{rel}: img without alt: {im[:70]}")

    # links: relative only (404 excepted), and every target must exist.
    # canonical is the one href that is meant to be absolute, so drop it first.
    link_txt = re.sub(r'<link rel="canonical"[^>]*>', "", txt)
    for attr in ("href", "src"):
        for mm in re.finditer(attr + r'="([^"]+)"', link_txt):
            u = mm.group(1)
            if u.startswith(("mailto:", "#", "data:", "tel:")):
                continue
            if u.startswith("http") or u.startswith("//"):
                if "ahmedashour3020.github.io" in u and path != "/404.html":
                    errors.append(f"{rel}: absolute site link {u}")
                continue
            if u.startswith("/"):
                if path != "/404.html":
                    errors.append(f"{rel}: root-relative {attr} {u}")
                target = u[len("/qannas-aljadeed"):] if u.startswith("/qannas-aljadeed") else u
                dest = os.path.join(SITE, target.lstrip("/"))
            elif path == "/404.html":
                # this page carries <base href="BASE/">, so its relative links
                # resolve against the site root, not the requested path
                dest = os.path.join(SITE, unquote(u.split("#")[0].split("?")[0]).lstrip("/"))
            else:
                dest = os.path.normpath(os.path.join(os.path.dirname(full), unquote(u.split("#")[0].split("?")[0])))
            if os.path.isdir(dest):
                dest = os.path.join(dest, "index.html")
            if not os.path.exists(dest):
                errors.append(f"{rel}: broken {attr} {u}")

# --------------------------------------------------------------- sitemap checks
sm_path = os.path.join(SITE, "sitemap.xml")
if not os.path.exists(sm_path):
    errors.append("sitemap.xml missing")
else:
    sm = open(sm_path, encoding="utf-8").read()
    locs = re.findall(r"<loc>(.*?)</loc>", sm)
    for u in locs:
        if u != BASE and not u.startswith(BASE + "/"):
            errors.append(f"sitemap: loc on a foreign base: {u}")
    sm_paths = {u[len(BASE):] or "/" for u in locs if u.startswith(BASE)}
    for block in re.findall(r"<url>(.*?)</url>", sm, re.S):
        loc = (re.search(r"<loc>(.*?)</loc>", block) or [None, ""])[1]
        lm = re.search(r"<lastmod>(.*?)</lastmod>", block)
        if lm:
            try:
                datetime.date.fromisoformat(lm.group(1))
            except Exception:
                errors.append(f"sitemap: {loc} lastmod '{lm.group(1)}' is not a date")
        elif "/item/" in loc or "/category/" in loc:
            errors.append(f"sitemap: {loc} has no lastmod")
    for p in indexable - sm_paths:
        errors.append(f"sitemap missing {p}")
    for p in sm_paths - indexable:
        errors.append(f"sitemap lists {p} which is not an indexable page")
    for c in cats:
        if not any(it["category"] == c["slug"] for it in items) and f"/category/{c['slug']}/" in sm_paths:
            errors.append(f"sitemap lists empty category {c['slug']}")

if not os.path.exists(os.path.join(SITE, "404.html")):
    errors.append("404.html missing from the published site")
if not os.path.exists(os.path.join(SITE, ".nojekyll")):
    errors.append(".nojekyll missing from the published site")

print(f"checked {len(items)} items, {len(cats)} categories, {len(pages)} pages")
for w in warnings:
    print("WARN:", w)
if errors:
    print(f"\nQUALITY GATE FAILED — {len(errors)} errors:")
    for e in errors:
        print("ERR:", e)
    sys.exit(1)
print(f"QUALITY GATE PASSED ({len(warnings)} warnings)")

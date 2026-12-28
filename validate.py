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
import evidence
import primary_gate
from urllib.parse import urljoin, unquote

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, "site")
BASE = "https://nxeg.github.io/qannas-aljadeed"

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
    if not it.get("sources"):
        errors.append(f"{ref}: no sources")
    for s in it.get("sources", []):
        if not s["url"].startswith("https://"):
            errors.append(f"{ref}: non-https source {s['url']}")
    if it.get("status") not in ("موثق", "جزئي"):
        errors.append(f"{ref}: status must be موثق or جزئي, got {it.get('status')!r}")
    if "primary" not in it:
        errors.append(f"{ref}: no 'primary' block (the link to the thing itself)")
    else:
        pl = it.get("primary") or []
        if not isinstance(pl, list):
            errors.append(f"{ref}: primary must be a list")
        elif not pl:
            if len(str(it.get("no_primary") or "")) < 20:
                errors.append(f"{ref}: empty primary needs a 'no_primary' reason of 20+ chars")
        else:
            for x in pl:
                if not str(x.get("label") or ""):
                    errors.append(f"{ref}: primary link without a label")
                try:
                    datetime.date.fromisoformat(str(x.get("checked") or ""))
                except Exception:
                    errors.append(f"{ref}: primary link without a checked date: {x.get('url')}")
                u = str(x.get("url") or "")
                if not u.startswith("https://"):
                    errors.append(f"{ref}: primary link is not https: {u}")
                    continue
                errors.extend(primary_gate.check_link(u, x, ref))
    vl = it.get("value") or []
    if not vl:
        errors.append(f"{ref}: no added-value block")
    else:
        for v in vl:
            if not str(v.get("k") or "").strip() or not str(v.get("v") or "").strip():
                errors.append(f"{ref}: added-value row with an empty side")
        errors.extend(primary_gate.check_value(it, ref))
        errors.extend(primary_gate.check_news(it, ref))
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

# --------------------------------------------------------------- image checks
from hashlib import sha256
from PIL import Image as PILImage

# The owner's image standard: only four kinds may appear. Anything that is a
# stock photo or stock illustration of a concept is banned outright.
IMG_KINDS = {"source", "screenshot", "chart", "typographic"}
STOCK_TERMS = ["stock", "shutterstock", "istock", "getty", "alamy", "dreamstime",
               "depositphotos", "freepik", "unsplash", "pexels", "pixabay",
               "adobe stock", "stockphoto", "stock photo", "stock image",
               "رويترز/صور", "صورة تعبيرية", "صور تعبيرية", "ستوك"]
IMG_MAX_BYTES = 400 * 1024
IMG_MIN_BYTES = 12 * 1024
BANNED_IMG_TERMS = ["عاري", "عري", "إباحي", "اباحي", "جنسي", "مثيرة جنسيا", "nude", "nudity",
                    "explicit", "sexual", "porn"]

img_hashes, img_alts = {}, {}
for it in items:
    ref = it.get("slug", "?")
    img = it.get("image")
    if not isinstance(img, dict):
        errors.append(f"{ref}: no image block")
        continue
    kind = img.get("kind")
    if kind not in IMG_KINDS:
        errors.append(f"{ref}: image kind {kind!r} not in {sorted(IMG_KINDS)}")
    alt = (img.get("alt") or "").strip()
    if not (25 <= len(alt) <= 190):
        errors.append(f"{ref}: image alt length {len(alt)} outside 25-190")
    if alt and alt in (it.get("title"), it.get("catname"), it.get("excerpt")):
        errors.append(f"{ref}: image alt repeats the title/category instead of describing the picture")
    if alt and alt in img_alts:
        errors.append(f"{ref}: image alt identical to {img_alts[alt]}")
    img_alts[alt] = ref
    blob = " ".join(str(img.get(k, "")) for k in ("alt", "credit", "license", "notes")).lower()
    for bad in BANNED_IMG_TERMS:
        if re.search(r"[\u0621-\u064A]", bad):
            # Arabic terms match as whole words only: "عري" must not fire inside "تعريفي"
            hit = re.search(r"(?<![\u0621-\u064A])" + re.escape(bad) + r"(?![\u0621-\u064A])", blob)
        else:
            hit = bad in blob
        if hit:
            errors.append(f"{ref}: image rejected by the indecency rule (term '{bad}')")
    for bad in STOCK_TERMS:
        if bad in blob:
            errors.append(f"{ref}: image rejected by the no-stock rule (term '{bad}')")
    if kind == "chart":
        # a chart is ours only if we drew it and it names the reading it came from
        if "قناص الجديد" not in (img.get("credit") or ""):
            errors.append(f"{ref}: chart image must credit our own drawing in the credit line")
        if "رسم أصلي" not in (img.get("license") or ""):
            errors.append(f"{ref}: chart image license must record that we drew it")
    if kind == "typographic":
        if not (img.get("fallback_reason") or "").strip():
            errors.append(f"{ref}: typographic cover without a recorded fallback reason")
        continue
    for f in ("credit", "license", "source_page", "src_url"):
        if not (img.get(f) or "").strip():
            errors.append(f"{ref}: image missing '{f}'")
    for f in ("source_page", "src_url"):
        if img.get(f) and not str(img[f]).startswith("https://"):
            errors.append(f"{ref}: image {f} is not https")
    rel = img.get("file") or ""
    if not rel.startswith("assets/img/"):
        errors.append(f"{ref}: image file must live under assets/img/, got {rel!r}")
    for base_dir in (ROOT, SITE):
        full = os.path.join(base_dir, rel)
        if not os.path.exists(full):
            errors.append(f"{ref}: image file missing at {rel}")
            continue
        size = os.path.getsize(full)
        if not (IMG_MIN_BYTES <= size <= IMG_MAX_BYTES):
            errors.append(f"{ref}: image {rel} is {size // 1024} KB (must be 12-400 KB)")
        try:
            dim = PILImage.open(full).size
            if dim != (1200, 630):
                errors.append(f"{ref}: image {rel} is {dim}, must be 1200x630")
        except Exception as e:
            errors.append(f"{ref}: image {rel} unreadable ({e})")
        if base_dir == ROOT:
            h = sha256(open(full, "rb").read()).hexdigest()
            if h in img_hashes:
                errors.append(f"{ref}: image identical to {img_hashes[h]}")
            img_hashes[h] = ref

# ------------------------------------------------------- generated-site checks
if not os.path.isdir(SITE):
    print("QUALITY GATE FAILED — site/ was not built")
    sys.exit(1)

forbidden_at_root = ["build.py", "validate.py", "gen_thumbs.py", "gen_images.py", "PLAN.md", "data",
                     "qa-screenshots", "patch_items.py", "patch_build.py", "patch_build2.py"]
for name in forbidden_at_root:
    if os.path.exists(os.path.join(SITE, name)):
        errors.append(f"site/: build input '{name}' must not ship")

# files copied verbatim from static/ (search-console verification, etc.) are not content pages
STATIC = os.path.join(ROOT, "static")
passthrough = set()
if os.path.isdir(STATIC):
    for dp, _, fs in os.walk(STATIC):
        for f in fs:
            passthrough.add(os.path.relpath(os.path.join(dp, f), STATIC).replace(os.sep, "/"))

pages = []
redirects = []
for dirpath, _, files in os.walk(SITE):
    for fn in files:
        if fn.endswith(".html"):
            rel_p = os.path.relpath(os.path.join(dirpath, fn), SITE).replace(os.sep, "/")
            if rel_p in passthrough:
                continue
            # A page that only forwards an old URL is not an article: it has no canonical of
            # its own, no Article JSON-LD and noindex on purpose. Its rules are the redirect
            # ones, checked by the published-slugs gate, not the item rules below.
            try:
                if 'http-equiv="refresh"' in open(os.path.join(dirpath, fn), encoding="utf-8").read():
                    redirects.append(rel_p)
                    continue
            except OSError:
                pass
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

# --------------------------------------------------- image usage in the output
import html as htmlmod

item_by_file = {it["image"]["file"]: it for it in items if isinstance(it.get("image"), dict)}
by_slug = {it["slug"]: it for it in items}
for full in pages:
    txt = open(full, encoding="utf-8").read()
    rel = os.path.relpath(full, SITE).replace(os.sep, "/")
    path = page_path(full)
    # credit lines must be real credit elements on the page, not a string that
    # happens to sit in the embedded JSON
    credit_lines = [re.sub(r"<[^>]+>", "", m.group(1)).strip()
                    for m in re.finditer(r'class="credit"[^>]*>(.*?)</(?:span|figcaption)>', txt, re.S)]
    for m in re.finditer(r'<img class="(thumb|hero-img)"[^>]*?src="([^"]+)"[^>]*?alt="([^"]*)"', txt):
        cls, src, alt = m.group(1), m.group(2), m.group(3)
        f = re.sub(r"^(\.\./)+", "", src)
        it = item_by_file.get(f)
        if not it:
            errors.append(f"{rel}: {cls} points at an unknown image {src}")
            continue
        if htmlmod.unescape(alt) != it["image"]["alt"]:
            errors.append(f"{rel}: {cls} alt does not match the item's recorded alt text")
        want_credit = htmlmod.unescape(it["image"]["credit"])
        if it["image"]["kind"] != "typographic" and not any(c.startswith(want_credit) for c in credit_lines):
            errors.append(f"{rel}: {cls} has no visible credit line")
    if "assets/thumbs/" in txt:
        errors.append(f"{rel}: still references the retired assets/thumbs/")
    if path.startswith("/item/") and path != "/item/":
        slug = path.strip("/").split("/")[1]
        it = by_slug.get(slug)
        if it:
            m = re.search(r'<meta property="og:image" content="([^"]+)"', txt)
            want = BASE + "/" + it["image"]["file"]
            if not m:
                errors.append(f"{rel}: missing og:image")
            elif m.group(1) != want:
                errors.append(f"{rel}: og:image {m.group(1)} != {want}")

if os.path.exists(os.path.join(SITE, "assets", "img-src")):
    errors.append("site/: image sources (assets/img-src) must not ship")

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

evidence.check_items(items, ROOT, errors)
evidence.check_pages(items, SITE, errors)

print(f"checked {len(items)} items, {len(cats)} categories, {len(pages)} pages")
for w in warnings:
    print("WARN:", w)
if errors:
    print(f"\nQUALITY GATE FAILED — {len(errors)} errors:")
    for e in errors:
        print("ERR:", e)
    sys.exit(1)
print(f"QUALITY GATE PASSED ({len(warnings)} warnings)")

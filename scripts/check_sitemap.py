#!/usr/bin/env python3
"""Every published page must be in the sitemap, and every sitemap entry must exist.

What this guard proves, and what it does not:

  it proves    every page on the site is listed in sitemap.xml, every listed URL resolves
               to a real file, and no listed URL points outside this site's own path.
  it does NOT  prove that Google has seen any of them.

That second line is not a technicality. Google's sitemap report for this property has read
"تعذّر جلب الملف" (couldn't fetch) with 0 pages discovered since 21 Dec 2026, on a sitemap
that returns 200 with the right content type. The same is true on the other nxeg.github.io
sites. On this host the sitemap is a claim about our own site, not a channel to Google, and
indexing moves through the daily manual submissions instead.

  python3 scripts/check_sitemap.py --site site
"""
import argparse
import os
import re
import sys
import xml.etree.ElementTree as ET

NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
SKIP = {"404.html"}


def is_listed_page(html):
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\'][^"\']*noindex', html, re.I):
        return False
    if re.search(r'<meta[^>]+http-equiv=["\']refresh', html, re.I):
        return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="site", help="directory holding the published site")
    ap.add_argument("--base", default="https://nxeg.github.io/qannas-aljadeed")
    args = ap.parse_args()
    site, base = args.site.rstrip("/"), args.base.rstrip("/")
    sm_path = os.path.join(site, "sitemap.xml")
    if not os.path.isfile(sm_path):
        print("FAIL: no sitemap.xml in %s" % site)
        return 1
    try:
        root = ET.parse(sm_path).getroot()
    except ET.ParseError as e:
        print("FAIL: sitemap.xml is not valid XML (%s)" % e)
        return 1
    locs = [e.text.strip() for e in root.iter(NS + "loc") if e.text]
    bad, listed = [], set()
    for loc in locs:
        if not loc.startswith(base + "/"):
            bad.append("%s is not under %s/" % (loc, base))
            continue
        rel = loc[len(base) + 1:]
        if rel == "" or rel.endswith("/"):
            cand = [(rel + "index.html") if rel else "index.html"]
        elif not rel.endswith(".html"):
            cand = [rel + ".html", rel + "/index.html"]
        else:
            cand = [rel]
        hit = next((c for c in cand if os.path.isfile(os.path.join(site, c))), None)
        if not hit:
            bad.append("%s is listed but no file serves it" % loc)
            continue
        listed.add(hit)
    pages = []
    for dirpath, _dirnames, files in os.walk(site):
        if "/.git" in dirpath:
            continue
        for f in files:
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(dirpath, f), site).replace(os.sep, "/")
            if rel in SKIP or f.startswith("google"):
                continue
            with open(os.path.join(dirpath, f), encoding="utf-8", errors="ignore") as fh:
                if is_listed_page(fh.read()):
                    pages.append(rel)
    missing = sorted(p for p in pages if p not in listed)
    for p in missing:
        bad.append("%s exists on the site but is in no sitemap" % p)
    print("sitemap entries: %d | published pages: %d | missing from sitemap: %d"
          % (len(locs), len(pages), len(missing)))
    if bad:
        for b in bad:
            print("FAIL:", b)
        return 1
    print("sitemap guard ok - every page is listed and every entry resolves "
          "(this says nothing about Google reading it)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

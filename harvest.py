#!/usr/bin/env python3
"""Fetch a source page and pull what an item needs: title, date, og:image, body text.

Usage: python3 harvest.py <slug> <url> [<slug> <url> ...]
Saves assets/img/<slug>.jpg (1200x630) and prints a JSON record per page.
Nothing is invented here: only what the page itself returns.
"""
import io
import json
import re
import subprocess
import sys

from PIL import Image

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def get(url, binary=False):
    out = subprocess.run(["curl", "-sS", "-L", "--max-time", "30", "-A", UA, url],
                         capture_output=True)
    return out.stdout if binary else out.stdout.decode("utf-8", "replace")


def meta(html, prop):
    m = re.search(r'<meta[^>]+(?:property|name)=["\']' + re.escape(prop) + r'["\'][^>]+content=["\']([^"\']+)', html)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']' + re.escape(prop) + r'["\']', html)
    return m.group(1) if m else ""


def text_of(html):
    body = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", html)
    ps = re.findall(r"(?is)<p[^>]*>(.*?)</p>", body)
    out = []
    for p in ps:
        t = re.sub(r"(?s)<[^>]+>", " ", p)
        t = re.sub(r"&nbsp;|&#160;", " ", t)
        t = re.sub(r"\s+", " ", t).strip()
        if len(t) > 60:
            out.append(t)
    return out


def cover(data, path):
    im = Image.open(io.BytesIO(data)).convert("RGB")
    w, h = im.size
    target = 1200 / 630
    if w / h > target:
        nw = int(h * target)
        im = im.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
    else:
        nh = int(w / target)
        top = 0 if h - nh < 0 else min(int((h - nh) * 0.35), h - nh)
        im = im.crop((0, top, w, top + nh))
    im.resize((1200, 630), Image.LANCZOS).save(path, "JPEG", quality=88, optimize=True, progressive=True)
    return im.size


for i in range(1, len(sys.argv), 2):
    slug, url = sys.argv[i], sys.argv[i + 1]
    html = get(url)
    rec = {"slug": slug, "url": url, "len": len(html),
           "title": meta(html, "og:title") or (re.search(r"(?is)<title[^>]*>(.*?)</title>", html) or [None, ""])[1],
           "date": meta(html, "article:published_time") or meta(html, "pubdate"),
           "site": meta(html, "og:site_name"),
           "img": meta(html, "og:image") or meta(html, "twitter:image"),
           "paras": text_of(html)[:8]}
    if rec["img"]:
        try:
            data = get(rec["img"], binary=True)
            rec["cover"] = cover(data, f"/home/sandbox/qannas-aljadeed/assets/img/{slug}.jpg")
        except Exception as e:
            rec["cover_err"] = str(e)
    print(json.dumps(rec, ensure_ascii=False))

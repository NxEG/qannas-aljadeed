#!/usr/bin/env python3
"""Attach a real, locally stored 1200x630 image to every item.

Provenance rules enforced here and by validate.py:
  - every image comes from the item's own cited source (or is a screenshot we took
    of the official product / documentation page), never a random search result;
  - the file is stored in the repo, never hotlinked;
  - source page, credit line and licence note are recorded with the item;
  - alt text describes what the picture shows, not the category.

Usage: python3 gen_images.py [--force]
"""
import json
import os
import subprocess
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
ITEMS = os.path.join(ROOT, "data", "items.json")
OUTDIR = os.path.join(ROOT, "assets", "img")
TMP = "/tmp/qannas-img"
W, H = 1200, 630

UAS = [
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)",
]


def fetch(url, referer=None):
    os.makedirs(TMP, exist_ok=True)
    ext = os.path.splitext(url.split("?")[0])[1] or ".bin"
    path = os.path.join(TMP, str(abs(hash(url))) + ext)
    if os.path.exists(path) and os.path.getsize(path) > 2000:
        return path
    for ua in UAS:
        cmd = ["curl", "-sL", "-m", "40", "-A", ua]
        if referer:
            cmd += ["-e", referer]
        cmd += [url, "-o", path]
        subprocess.run(cmd, check=False)
        if os.path.exists(path) and os.path.getsize(path) > 2000:
            try:
                Image.open(path).verify()
                return path
            except Exception:
                pass
    raise SystemExit(f"could not fetch a usable image: {url}")


def crop(im, spec):
    if spec == "asis":
        return im.resize((W, H), Image.LANCZOS) if im.size != (W, H) else im
    if isinstance(spec, list):
        return im.crop(tuple(spec)).resize((W, H), Image.LANCZOS)
    # cover: scale to fill, then centre-crop
    sw, sh = im.size
    scale = max(W / sw, H / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    im = im.resize((nw, nh), Image.LANCZOS)
    left, top = (nw - W) // 2, (nh - H) // 2
    return im.crop((left, top, left + W, top + H))


def main():
    force = "--force" in sys.argv
    items = json.load(open(ITEMS, encoding="utf-8"))
    os.makedirs(OUTDIR, exist_ok=True)
    missing = [it["slug"] for it in items if not it.get("image")]
    if missing:
        raise SystemExit("items without an image block: " + ", ".join(missing))
    for it in items:
        img = it["image"]
        dest = os.path.join(ROOT, img["file"])
        if os.path.exists(dest) and not force:
            print(f"  keep {img['file']}")
            continue
        local = img.get("local_src")
        if local:
            src = os.path.join(ROOT, local)
        else:
            src = fetch(img["src_url"], img.get("referer"))
        im = Image.open(src).convert("RGB")
        out = crop(im, img.get("crop", "cover"))
        out.save(dest, "JPEG", quality=86, optimize=True, progressive=True)
        print(f"  {it['slug']:34s} {im.size} -> {out.size} {os.path.getsize(dest)//1024} KB")
    print(f"done: {len(items)} images in assets/img/")


if __name__ == "__main__":
    main()

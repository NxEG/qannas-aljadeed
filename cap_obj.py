#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Capture the object page (primary[0]) for each item and attach it as shots[0].

Usage: python3 cap_obj.py REPO [limit] [skip-slug,skip-slug]
Cached PNGs under /tmp/ev/obj/ are reused, so re-running is cheap.
"""
import json, os, subprocess, sys
from PIL import Image

REPO = sys.argv[1]
LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 99
SKIP = set((sys.argv[3] if len(sys.argv) > 3 else "").split(",")) - {""}
OUT = os.path.join(REPO, "assets", "ev")
TMP = "/tmp/ev/obj"
os.makedirs(TMP, exist_ok=True)
DATE = "2026-12-02"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
PATH = os.path.join(REPO, "data", "items.json")

items = json.load(open(PATH, encoding="utf-8"))
todo = []
for it in items:
    if it["slug"] in SKIP:
        continue
    pl = it.get("primary") or []
    if not pl:
        continue
    if any(str((s or {}).get("file", "")).endswith("-obj.jpg") for s in (it.get("evidence") or {}).get("shots") or []):
        continue
    todo.append((it["slug"], pl[0]["url"], pl[0].get("label") or "صفحة المادة"))

print("to capture:", len(todo), "doing up to", LIMIT, flush=True)
done = 0
for slug, url, label in todo:
    if done >= LIMIT:
        break
    png = os.path.join(TMP, slug + ".png")
    ok = os.path.exists(png) and os.path.getsize(png) > 20000
    if not ok:
        subprocess.run(["timeout", "22", "google-chrome", "--headless=new", "--disable-gpu",
                        "--no-sandbox", "--hide-scrollbars", "--window-size=1200,900",
                        "--virtual-time-budget=12000", f"--user-agent={UA}",
                        f"--screenshot={png}", url], capture_output=True)
        ok = os.path.exists(png) and os.path.getsize(png) > 20000
    if not ok:
        print("FAIL", slug, url, flush=True)
        done += 1
        continue
    im = Image.open(png).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
    rel = "assets/ev/" + slug + "-obj.jpg"
    im.save(os.path.join(REPO, rel), "JPEG", quality=82, optimize=True)
    it = next(i for i in items if i["slug"] == slug)
    ev = it.get("evidence") or {}
    shots = [s for s in (ev.get("shots") or []) if not str(s.get("file", "")).endswith("-obj.jpg")]
    shot = {"file": rel, "source_url": url, "source_name": label,
            "credit": f"لقطة شاشة: قناص الجديد — {label}",
            "caption": f"صفحة المادة نفسها: {label} كما ظهرت عند الرصد في {DATE}.",
            "captured_at": DATE}
    ev["shots"] = [shot] + shots
    ev.setdefault("checked_at", DATE)
    it["evidence"] = ev
    json.dump(items, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", slug, os.path.getsize(os.path.join(REPO, rel)) // 1024, "KB", flush=True)
    done += 1

left = [i["slug"] for i in items if (i.get("primary") and i["slug"] not in SKIP and not any(
    str((s or {}).get("file", "")).endswith("-obj.jpg") for s in (i.get("evidence") or {}).get("shots") or []))]
print("left:", len(left), left[:10], flush=True)

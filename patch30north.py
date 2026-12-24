# -*- coding: utf-8 -*-
"""30 NORTH origin is answering again: put the primary button back, drop the repair
banner, keep both captures, and close the repair log with the evidence."""
import json, os, shutil
from PIL import Image

REPO = "/tmp/d6"
P = os.path.join(REPO, "data/items.json")
items = json.load(open(P, encoding="utf-8"))
it = next(x for x in items if x["slug"] == "shop-30north-mansoura")

# today's capture of the live site, in a real browser at 08:02 Cairo
src = "/downloads/cloud-browser-20261224-060255.png"
dst_rel = "assets/ev/shop-30north-mansoura-live-20261224.jpg"
im = Image.open(src).convert("RGB")
if im.width > 1100:
    im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
im.save(os.path.join(REPO, dst_rel), "JPEG", quality=84, optimize=True)

# 1. primary button back
it["primary"] = [{"label": "موقع 30 NORTH", "url": "https://30north.coffee/", "checked": "2026-12-24"}]
# 2. no more repair state and no more "no primary" explanation
it.pop("repair", None)
it.pop("no_primary", None)
it["notes"] = ("الموقع الرسمي رجع يرد 200 في 24 ديسمبر 2026 واتفتح كامل في متصفح حقيقي الساعة 8:02 "
               "(القائمة والمنيو وwww بيحوّل إلى /menu). اللقطة الأولى في المعرض من 2 ديسمبر وقت الإعلان، "
               "والثانية من 24 ديسمبر بعد رجوع الموقع. ولسه الموقع ما بيعرضش صفحة فرع المنصورة بمواعيد.")
# 3. the 2 Dec shot needs no blocked note any more; add today's shot
shots = it["evidence"]["shots"]
for s in shots:
    s.pop("blocked_note", None)
shots.append({
    "file": dst_rel,
    "source_url": "https://30north.coffee/menu/",
    "source_name": "موقع 30 NORTH",
    "credit": "لقطة شاشة: قناص الجديد — موقع 30 NORTH",
    "caption": "الموقع كما ظهر في متصفح كامل يوم 24 ديسمبر 2026 الساعة 8:02 صباحاً، بعد رجوع الخدمة: القائمة والمنيو.",
    "captured_at": "2026-12-24",
})
it["evidence"]["checked_at"] = "2026-12-24"
it["evidence"]["read_at"] = "24 ديسمبر 2026، 08:02 صباحاً بتوقيت القاهرة"
it["links"] = [
    {"label": "موقع 30 NORTH — القائمة", "url": "https://30north.coffee/menu/", "checked_at": "2026-12-24"},
    {"label": "الخبر — CAI Edit (1 ديسمبر 2026)",
     "url": "https://caiedit.com/ar/p/30-north-coffee-mall-of-mansoura-alexandria-branches-cai-20261201",
     "checked_at": "2026-12-02"},
]
# the value row that said the opening times were missing stays true, but the reason changes
for row in it["value"]:
    if row["k"] == "المواعيد":
        row["v"] = "الموقع شغال، لكنه لا ينشر مواعيد فرع المنصورة بعد"

json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

log = [{
    "slug": "shop-30north-mansoura",
    "status": "closed",
    "opened": "2026-12-23",
    "closed": "2026-12-24",
    "what_was_broken": "الرابط الأساسي https://30north.coffee/ لا يرد (كود 0) منذ 22 ديسمبر 2026",
    "outage_checks": ["2026-12-23T07:22+02:00", "2026-12-23T08:06+02:00", "2026-12-23T09:06+02:00"],
    "resolution": ("24 ديسمبر 2026: الأصل رد 200 (1921 بايت، عنوان الصفحة 30 NORTH)، وwww حوّل إلى "
                   "https://30north.coffee/menu/ ورد 200، والصفحة اتفتحت كاملة في متصفح حقيقي الساعة 08:02 "
                   "بتوقيت القاهرة. الزرار الأساسي رجع، واللافتة اتشالت، ولقطة 24 ديسمبر اتضافت للمعرض."),
    "evidence": ["assets/ev/shop-30north-mansoura-live-20261224.jpg"],
    "closed_checks": ["2026-12-24T08:02+02:00"],
}]
json.dump(log, open(os.path.join(REPO, "repair-log.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("patched item + repair-log")

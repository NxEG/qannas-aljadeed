# -*- coding: utf-8 -*-
"""Fix gate findings for the 24 Dec edition: 1200x630 covers, honest blocked notes, value rows."""
import json, os
from PIL import Image

REPO = "/tmp/d6"
P = os.path.join(REPO, "data/items.json")
items = json.load(open(P, encoding="utf-8"))
S = "/tmp/shots/"

KEW = "https://www.kew.org/about-us/press-media/press-releases/mistletoe"
UN = "https://press.un.org/en/2026/ga12821.doc.htm"

KEW_NOTE = ("أجاب 403 لهوست www.kew.org عند الفحص الآلي بتاريخ 2026-12-24 الساعة 07:55 بتوقيت القاهرة، "
            "وعُرضت الصفحة كاملة في متصفح حقيقي (سحابي) بالعنوان وتاريخ النشر والنقطتين الأوليين، "
            "فالحجب على الفاحص الآلي فقط لا على القارئ.")
UN_NOTE = ("أجاب 406 لهوست press.un.org عند الفحص الآلي بتاريخ 2026-12-24 الساعة 07:58 بتوقيت القاهرة، "
           "وعُرض البيان كاملاً في متصفح حقيقي (سحابي) بالعنوان وتاريخ 23 ديسمبر 2026، "
           "فالحجب على الفاحص الآلي فقط لا على القارئ.")

SRC = {
 "gold-isagha-egypt-2026-12-24": S + "gold2.png",
 "un-caretaker-secretary-general-pollard-2026-12-23": S + "un.png",
 "sec-mitel-micollab-cve-2026-158923-2026-12-23": S + "cve.png",
 "science-curiosity-longest-mars-mission-2026-12-23": S + "nasa.png",
 "science-mistletoe-largest-genome-2026-12-23": S + "kew-browser.png",
}

# 1. covers exactly 1200x630, centre crop
for slug, src in SRC.items():
    im = Image.open(src).convert("RGB")
    im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
    if im.height < 630:
        im = im.resize((round(im.width * 630 / im.height), 630), Image.LANCZOS)
    top = max(0, (im.height - 630) // 2)
    im = im.crop((0, top, 1200, top + 630))
    out = os.path.join(REPO, "assets/img", slug + ".jpg")
    im.save(out, "JPEG", quality=86, optimize=True)
    print("cover", slug, im.size, os.path.getsize(out))

# 2. value rows that restated the excerpt
NEW_VALUE = {
 "un-caretaker-secretary-general-pollard-2026-12-23": {"لماذا حدث": "11 مرشحاً و11 جولة تصويت بلا حسم"},
 "sec-mitel-micollab-cve-2026-158923-2026-12-23": {"الإصلاح": "ترقية الخدمة ثم مراجعة من يصل إليها من الخارج"},
 "science-mistletoe-largest-genome-2026-12-23": {"حدود اللقب": "الورقة العلمية مراجعة جزئية: موافقة وثلاث بتحفظات"},
}

for it in items:
    slug = it.get("slug")
    if slug in NEW_VALUE:
        for row in it.get("value") or []:
            if row.get("k") in NEW_VALUE[slug]:
                row["v"] = NEW_VALUE[slug][row["k"]]

    # 3. blocked notes where curl is refused but a real browser rendered the page
    if slug == "science-mistletoe-largest-genome-2026-12-23":
        for e in it.get("primary") or []:
            if e.get("url") == KEW:
                e["blocked_note"] = KEW_NOTE
        for s in (it.get("evidence") or {}).get("shots") or []:
            if s.get("source_url") == KEW:
                s["blocked_note"] = KEW_NOTE
        for l in it.get("links") or []:
            if l.get("url") == KEW:
                l["blocked_note"] = KEW_NOTE
    if slug == "un-caretaker-secretary-general-pollard-2026-12-23":
        for e in it.get("primary") or []:
            if e.get("url") == UN:
                e["blocked_note"] = UN_NOTE
        for s in (it.get("evidence") or {}).get("shots") or []:
            if s.get("source_url") == UN:
                s["blocked_note"] = UN_NOTE
        for l in it.get("links") or []:
            if l.get("url") == UN:
                l["blocked_note"] = UN_NOTE

json.dump(items, open(P, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("patched", len(items))

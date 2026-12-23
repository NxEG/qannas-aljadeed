# -*- coding: utf-8 -*-
"""Remove shop-30north-mansoura after its origin stopped answering, and record why.

Main's decision (23 Dec 07:22): no repointing, no alternative link. Three checks
first (07:22, 08:00, 09:00); only if the host is still silent does the item go.
"""
import json, os

P = 'data/items.json'
items = json.load(open(P, encoding='utf-8'))
gone = [x for x in items if x['slug'] == 'shop-30north-mansoura']
if not gone:
    print('already removed')
else:
    items = [x for x in items if x['slug'] != 'shop-30north-mansoura']
    json.dump(items, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rec = {
        "slug": "shop-30north-mansoura",
        "title": gone[0]["title"],
        "date": gone[0]["date"],
        "removed_at": "2026-12-23",
        "primary_url": "https://30north.coffee/",
        "reason": ("الموقع توقف عن الرد: الـDNS يحل إلى 172.67.162.32، والاتصال TLS يفتح ثم لا يعود أي بايت "
                   "حتى انتهاء المهلة عند 20 ثانية. www.30north.coffee يرد 301 إلى /menu بينما الأصل لا يرد، "
                   "وarchive.org كان Temporarily Offline وقت الفحص."),
        "internal_note": ("ليس حجباً آلياً: الصفحة لم تُعرض في متصفح كامل أيضاً، فلا يصح blocked_note. "
                          "أُزيل بعد ثلاث فحوص (07:22 و08:00 و09:00 بتوقيت القاهرة) بقرار من main. "
                          "الأصول باقية في assets/img وassets/ev، والبند يمكن إرجاعه إذا رجع الموقع."),
        "links_kept": gone[0].get("links"),
        "sources_kept": gone[0].get("sources"),
        "assets_kept": [gone[0]["image"]["file"]] + [s["file"] for s in (gone[0].get("evidence") or {}).get("shots", [])],
        "instagram": None,
    }
    R = 'removed-items.json'
    allr = json.load(open(R, encoding='utf-8')) if os.path.exists(R) else []
    if isinstance(allr, dict):
        allr = allr.get('removed', [])
    allr.append(rec)
    json.dump(allr, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('removed', len(gone), 'item(s); items now', len(items))

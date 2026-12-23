# -*- coding: utf-8 -*-
"""Restore shop-30north-mansoura as an honest archive page under repair.

Main's correction (23 Dec 09:22): an old indexed page never becomes a 404 for a
dead external link. The item comes back, the broken primary button goes, and the
page says out loud what is broken and when we checked.
"""
import json, os, subprocess

P = 'data/items.json'
items = json.load(open(P, encoding='utf-8'))
if any(x['slug'] == 'shop-30north-mansoura' for x in items):
    print('already present')
else:
    old = json.loads(subprocess.run(['git', 'show', 'HEAD~1:data/items.json'],
                                    capture_output=True).stdout.decode())
    it = [x for x in old if x['slug'] == 'shop-30north-mansoura'][0]
    CHECK = ('الموقع الرسمي https://30north.coffee/ بيرجع صفر رد من 22 ديسمبر 2026: الاتصال بيفتح وبعدها '
             'مفيش أي بايت بيرجع لحد انتهاء المهلة. اتفحص 3 مرات — 07:22 و08:06 و09:06 بتوقيت القاهرة يوم 23 ديسمبر — '
             'وفي كل مرة صفر، وwww بيرد 301 على /menu بينما الأصل مش بيرد. صفحة البند محفوظة هنا كما نُشرت، '
             'ولقطة شاشتنا من 2 ديسمبر موجودة في المعرض، ومفيش لينك بديل مخترع.')
    it['primary'] = []
    it['no_primary'] = CHECK
    it['repair'] = {"since": "2026-12-23", "reason": CHECK}
    for sh in (it.get('evidence') or {}).get('shots', []):
        if '30north.coffee' in str(sh.get('source_url', '')):
            sh['blocked_note'] = ('0 من 30north.coffee عند الفحص الآلي بتاريخ 2026-12-23 الساعة 09:06 بتوقيت القاهرة. '
                                  'الصفحة لم تُعرض في متصفح كامل أيضاً (انقطاع عند المصدر لا حجب آلي)، '
                                  'واللقطة المحفوظة في هذا المعرض من 2026-12-02 حين كان الموقع يعمل.')
    items.append(it)
    json.dump(items, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('restored; items now', len(items))

# removed-items.json described a removal that no longer happened
if os.path.exists('removed-items.json'):
    recs = json.load(open('removed-items.json', encoding='utf-8'))
    keep = [r for r in recs if r.get('slug') != 'shop-30north-mansoura']
    if keep:
        json.dump(keep, open('removed-items.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    else:
        os.remove('removed-items.json')
    print('removed-items.json cleaned; kept', len(keep))

R = 'repair-log.json'
log = json.load(open(R, encoding='utf-8')) if os.path.exists(R) else []
if not any(r.get('slug') == 'shop-30north-mansoura' for r in log):
    log.append({
        "slug": "shop-30north-mansoura",
        "status": "under_repair",
        "since": "2026-12-23",
        "what_is_broken": "الرابط الأساسي https://30north.coffee/ لا يرد (كود 0) منذ 22 ديسمبر 2026",
        "what_was_done": ("البند رجع للبيانات ولصفحته، والزرار الأساسي المكسور اتشال وحلّت محله ملاحظة صريحة. "
                          "الصفحة تفضل 200 ومفهرسة، ومش بتتحسب في بنود اليوم."),
        "checks": ["2026-12-23T07:22+02:00", "2026-12-23T08:06+02:00", "2026-12-23T09:06+02:00"],
        "not_a_removal": True,
    })
    json.dump(log, open(R, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('repair-log.json written')

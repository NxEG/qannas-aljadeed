import json

P = '/tmp/d6/data/items.json'
items = json.load(open(P))
changed = []
for it in items:
    hit = False
    for key in ('news', 'links', 'sources'):
        v = it.get(key)
        if isinstance(v, list) and v:
            keep = [x for x in v if 'big-n.fr' not in json.dumps(x, ensure_ascii=False)]
            if len(keep) != len(v):
                it[key] = keep
                hit = True
    if hit:
        if not it.get('news'):
            it['news_note'] = (it.get('news_note') or '') or \
                'لا نضيف تغطية صحفية هنا؛ مصدر الخبر الأصلي توقف عن العمل في ديسمبر 2026 فحذفناه بدل عرض رابط ميت.'
        changed.append(it['slug'])
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('changed:', changed)

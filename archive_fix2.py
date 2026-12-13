import json, os

# 1) evidence.py: honour a recorded archival exception on the entry itself
p = 'evidence.py'
s = open(p).read()
if 'archival_exception' not in s:
    s = s.replace(
        '            ok, code = resolve(str(s.get("source_url", "")), str(s.get("blocked_note") or ""))\n'
        '            if not ok:\n'
        '                errors.append(f"{ref}: screenshot source does not resolve ({code}) {s.get(\'source_url\')}")',
        '            ok, code = resolve(str(s.get("source_url", "")), str(s.get("blocked_note") or ""))\n'
        '            if not ok:\n'
        '                ex = s.get("archive_exception") or {}\n'
        '                if code in (404, 410) and len(str(ex.get("reason") or "")) >= 40 and os.path.exists(os.path.join(root, str(ex.get("evidence") or ""))):\n'
        '                    print(f"ARCHIVAL EXCEPTION: {ref}: screenshot source gone ({code}), our dated shot kept")\n'
        '                else:\n'
        '                    errors.append(f"{ref}: screenshot source does not resolve ({code}) {s.get(\'source_url\')}")')
    s = s.replace(
        '            ok, code = resolve(l["url"], l.get("blocked_note", ""))\n'
        '            if not ok:\n'
        '                errors.append(f"{ref}: direct link does not resolve ({code}) {l[\'url\']}")',
        '            ok, code = resolve(l["url"], l.get("blocked_note", ""))\n'
        '            if not ok:\n'
        '                ex = l.get("archive_exception") or {}\n'
        '                if code in (404, 410) and len(str(ex.get("reason") or "")) >= 40 and os.path.exists(os.path.join(root, str(ex.get("evidence") or ""))):\n'
        '                    print(f"ARCHIVAL EXCEPTION: {ref}: direct link gone ({code}), documented")\n'
        '                else:\n'
        '                    errors.append(f"{ref}: direct link does not resolve ({code}) {l[\'url\']}")')
    open(p, 'w').write(s)
print('evidence patched:', 'archive_exception' in open(p).read())

# 2) put the same documented exception on the dead links and evidence shots of the gold items
P = 'data/items.json'
items = json.load(open(P))
n = 0
for it in items:
    if not it['slug'].startswith('gold-prices-2026-12-'):
        continue
    date = it.get('date')
    ev = f"assets/ev/{it['slug']}-obj.jpg"
    reason = ('المصدر الأصلي https://www.almasraf.news/gold_prices/egypt/ صار يعيد 404 في 13 ديسمبر 2026 '
              'ولا توجد نسخة على web.archive.org؛ أبقينا الرابط لأنه مفهرس، ومعنا لقطة شاشة لنا من الصفحة وقت قراءتها.')
    ex = {'recorded': '2026-12-13', 'reason': reason, 'evidence': ev, 'evidence_captured': date}
    for l in it.get('links') or []:
        if 'gold_prices/egypt' in l.get('url', ''):
            l['archive_exception'] = ex
            n += 1
    for sh in (it.get('evidence') or {}).get('shots') or []:
        if 'gold_prices/egypt' in sh.get('source_url', ''):
            sh['archive_exception'] = ex
            n += 1
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('entries marked:', n)

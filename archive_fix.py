import json, os, re

# ---------- 1) gate: documented archival exception for old items ----------
p = 'primary_gate.py'
s = open(p).read()
if 'ARCHIVE_EXCEPTION' not in s:
    s = s.replace(
        "def check_link(url, entry, ref):",
        "ARCHIVE_EXCEPTION = 'archive_exception'\n\n\ndef _archival_exception(entry):\n"
        "    \"\"\"An old item whose source vanished: accepted only with a recorded reason and our own\n"
        "    dated screenshot of the page taken while it was live.\"\"\"\n"
        "    ex = (entry or {}).get(ARCHIVE_EXCEPTION)\n"
        "    if not isinstance(ex, dict):\n"
        "        return None\n"
        "    reason = str(ex.get('reason') or '').strip()\n"
        "    ev = str(ex.get('evidence') or '').strip()\n"
        "    if len(reason) < 40 or not ev or not os.path.exists(ev):\n"
        "        return None\n"
        "    return reason\n\n\ndef check_link(url, entry, ref):")
    s = s.replace(
        "        else:\n            errs.append(f\"{ref}: primary does not resolve ({code}) {url}\")\n        return errs",
        "        else:\n            arch = _archival_exception(entry) if code in (404, 410) else None\n"
        "            if arch:\n                print(f\"ARCHIVAL EXCEPTION: {ref}: source gone ({code}), evidence kept: {arch[:80]}\")\n"
        "            else:\n                errs.append(f\"{ref}: primary does not resolve ({code}) {url}\")\n        return errs")
    if 'import os' not in s.split('\n\n')[0]:
        s = s.replace('import json, re, socket, time', 'import json, os, re, socket, time')
    open(p, 'w').write(s)
print('gate has exception support:', 'ARCHIVE_EXCEPTION' in open(p).read())

# ---------- 2) the 11 gold items: visible notice + archival exception ----------
P = 'data/items.json'
items = json.load(open(P))
changed = []
for it in items:
    if not it['slug'].startswith('gold-prices-2026-12-'):
        continue
    date = it.get('date')
    ev = f"assets/ev/{it['slug']}-obj.jpg"
    notice = (f'الأرقام تاريخية ليوم {date} كما قرأناها من لوحة أسعار بوابة المصرف وقتها. '
              'رابط المصدر الأصلي (لوحة أسعار الذهب في مصر) توقف عن العمل وأصبح يعيد 404 اعتباراً من 13 ديسمبر 2026، '
              'ولا توجد نسخة محفوظة له في web.archive.org، فلم نتمكن من مراجعة الأرقام من مصدر مستقل. '
              'هذه ليست أسعار اليوم.')
    it['notes'] = notice
    if os.path.exists(ev):
        for pr in it.get('primary', []):
            pr['archive_exception'] = {
                'recorded': '2026-12-13',
                'reason': ('المصدر الأصلي https://www.almasraf.news/gold_prices/egypt/ صار يعيد 404 في 13 ديسمبر 2026 '
                           'ولا توجد نسخة على web.archive.org؛ أبقينا الرابط لأنه مفهرس، ومعنا لقطة شاشة لنا من الصفحة وقت قراءتها.'),
                'evidence': ev,
                'evidence_captured': date,
            }
        changed.append(it['slug'])
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('gold items updated:', len(changed))

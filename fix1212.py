import json, re

# 1) primary_gate: retry 429 with backoff (owner instruction 12 Dec)
p = 'primary_gate.py'
s = open(p).read()
if 'RETRY_CODES' not in s:
    s = s.replace(
        "def _resolve(u):\n    if u in _CACHE:\n        return _CACHE[u]\n    out = (False, 0, u)\n    for attempt in (0, 1):",
        "RETRY_CODES = (429,)\n\n\ndef _resolve(u):\n    if u in _CACHE:\n        return _CACHE[u]\n    out = (False, 0, u)\n    for attempt in (0, 1):")
    # after the loop, add a backoff retry for 429 before caching
    s = s.replace(
        "    if not out[0] and out[1] == 0:\n        out = _curl(u)\n    _CACHE[u] = out\n    return out",
        "    if not out[0] and out[1] == 0:\n        out = _curl(u)\n    tries = 0\n    while not out[0] and out[1] in RETRY_CODES and tries < 3:\n        tries += 1\n        time.sleep(2 * tries)\n        out = _curl(u)\n    _CACHE[u] = out\n    return out")
    if 'import time' not in s.split('\n\n')[0]:
        s = s.replace('import json, re, socket', 'import json, re, socket, time')
    open(p, 'w').write(s)
    print('gate patched:', 'RETRY_CODES' in open(p).read())

# 2) the Hela item: big-n.fr is fully down (503, no archive snapshot)
P = 'data/items.json'
items = json.load(open(P))
it = [x for x in items if x['slug'] == 'game-hela-mice-magic'][0]
BAD = 'big-n.fr'
STEAM = 'https://store.steampowered.com/app/3161310/Hela_of_Mice_Magic/'

it['links'] = [{'label': 'اللعبة على Steam — صفحة المتجر', 'url': STEAM, 'checked_at': '2026-12-12'}]
it['sources'] = [s for s in it['sources'] if BAD not in (s.get('url') or '')]
it['sources'].append({'name': 'Steam — Hela: of Mice & Magic (صفحة اللعبة)', 'url': STEAM})
it['image'] = {
    'kind': 'source',
    'src_url': 'https://cdn.akamai.steamstatic.com/steam/apps/3161310/header.jpg',
    'referer': STEAM,
    'source_page': STEAM,
    'source_name': 'Steam — صفحة اللعبة',
    'credit': 'صورة: Steam — صفحة اللعبة',
    'license': 'صورة من المصدر، مستخدمة مع الإسناد',
    'alt': 'غلاف لعبة Hela: of Mice & Magic على Steam',
    'crop': 'asis',
    'file': 'assets/img/game-hela-mice-magic.jpg'}
shots = [s for s in it['evidence']['shots'] if BAD not in (s.get('source_url') or '')]
it['evidence']['shots'] = shots
it['evidence']['checked_at'] = '2026-12-12'
it['internal_note'] = ('12 ديسمبر 2026: موقع big-n.fr صار يرد 503 على كل مساراته (الجذر أيضاً) ومفيش نسخة محفوظة على web.archive.org، '
                       'فاستبدلنا رابط الخبر بمصدر شغال (صفحة اللعبة على Steam) واستبدلنا صورة الغلاف التي كانت لقطة من صفحته '
                       'بغلاف اللعبة من Steam، وشلنا لقطة الإيفيدنس الخاصة بالصفحة الميتة. المادة نفسها سليمة: صفحة Steam والموقع الرسمي يعملان 200.')
json.dump(items, open(P, 'w'), ensure_ascii=False, indent=1)
print('hela links', it['links'], 'shots', len(it['evidence']['shots']))

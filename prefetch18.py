# -*- coding: utf-8 -*-
"""Prefetch link statuses in parallel, prime both caches, then run the gate.

The gate resolves every URL one at a time; with a handful of slow hosts that
takes longer than one command window. This does the same curl resolution in a
thread pool, fills primary_gate._CACHE and data/link-checks.json with exactly
the values the gate would have computed, then runs validate.py unchanged.
"""
import json
import os
import re
import subprocess
import sys
import runpy
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

items = json.load(open('data/items.json', encoding='utf-8'))
urls = []
seen = set()
for x in items:
    for e in (x.get('primary') or []):
        u = e.get('url')
        if u and u not in seen:
            seen.add(u); urls.append(u)
    for e in (x.get('links') or []):
        u = e.get('url')
        if u and u not in seen:
            seen.add(u); urls.append(u)
    for e in ((x.get('evidence') or {}).get('shots') or []):
        u = e.get('source_url')
        if u and u not in seen:
            seen.add(u); urls.append(u)


def resolve(u):
  for _try in (0,1,2):
    try:
        r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{url_effective}",
                            "-m", "35", "-L", "-A", UA, u],
                           capture_output=True, text=True, timeout=45)
        parts = (r.stdout or "").strip().split(" ", 1)
        code = int(parts[0]) if parts and parts[0].isdigit() else 0
        final = parts[1] if len(parts) > 1 else u
        if code and code < 500:
            return u, (200 <= code < 400, code, final)
    except Exception:
        pass
  return u, (False, 0, u)


import datetime
today = datetime.date.today().isoformat()
cp = 'data/link-checks.json'
cache = json.load(open(cp, encoding='utf-8')) if os.path.exists(cp) else {}

# A URL already resolved today is not fetched again: the answer is the same and
# re-hitting a host that just blocked us is how an IP gets a longer ban.
results = {}
todo = []
for u in urls:
    c = cache.get(u) or {}
    if c.get('checked_at') == today and isinstance(c.get('status'), int):
        code = c['status']
        results[u] = (200 <= code < 400, code, c.get('final') or u)
    else:
        todo.append(u)
print("reused %d cached, fetching %d" % (len(results), len(todo)), flush=True)

if todo:
    with ThreadPoolExecutor(max_workers=14) as ex:
        for u, out in ex.map(resolve, todo):
            results[u] = out

import primary_gate
primary_gate._CACHE.update(results)

for u, (ok, code, final) in results.items():
    cache[u] = {"status": code, "checked_at": today, "final": final}
json.dump(cache, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

bad = [(c, u) for u, (ok, c, f) in results.items() if not ok]
print("prefetched %d urls, %d non-2xx/3xx" % (len(results), len(bad)), flush=True)
# A page that was once live must still answer: a 404 where Google has a URL is worse than
# no page at all, because the visitor arrives from a search result and finds nothing. The
# manifest is the record of every slug this site has ever published; gh-pages is force-pushed
# as one commit, so it cannot answer this question.
import json as _json
_mpath = 'data/published-slugs.json'
if os.path.exists(_mpath):
    _manifest = _json.load(open(_mpath, encoding='utf-8'))
    _live = {x['slug'] for x in _json.load(open('data/items.json', encoding='utf-8'))}
    _missing = [x['slug'] for x in _manifest
                if not os.path.exists(os.path.join('site', 'item', x['slug'], 'index.html'))]
    _redirects = [x['slug'] for x in _manifest if x['slug'] not in _live]
    # An item that leaves the catalogue without a line in removed-items.json is a drop, not
    # a removal: app-kotobna left on 2 December with its reason only in a commit subject, and
    # nobody could say months later why it was gone. The reason is part of the removal.
    _gone = [x['slug'] for x in _manifest if x.get('status') == 'gone']
    # A forwarder is only as good as where it lands: the first version pointed at the domain
    # root and delivered GitHub's own 404 while its tag looked correct.
    _badtargets = []
    for _s in _redirects:
        _p = os.path.join('site', 'item', _s, 'index.html')
        if not os.path.exists(_p):
            continue
        _h = open(_p, encoding='utf-8').read()
        _m = re.search(r'http-equiv="refresh" content="0; url=([^"]+)"', _h)
        if not _m:
            _badtargets.append((_s, 'مفيش تحويل'))
            continue
        _t = _m.group(1).replace('https://nxeg.github.io/qannas-aljadeed', '').strip('/')
        _tf = os.path.join('site', _t, 'index.html') if _t else os.path.join('site', 'index.html')
        if not os.path.exists(_tf):
            _badtargets.append((_s, 'الهدف مش موجود: ' + _m.group(1)))
            continue
        _th = open(_tf, encoding='utf-8').read()
        if '<h1' not in _th:
            _badtargets.append((_s, 'الهدف بلا عنوان h1: ' + _m.group(1)))
        # 200 is not proof the page is right. A forwarder titled with the old headline
        # promises the article and delivers a notice: the title has to say what the page is.
        _title = (re.search(r'<title>([^<]*)</title>', _h) or [None, ''])[1]
        _h1 = (re.search(r'<h1[^>]*>(.*?)</h1>', _h, re.S) or [None, ''])[1]
        if 'لم تعد على الموقع' not in _title:
            _badtargets.append((_s, 'عنوان صفحة التحويل مش عنوان تحويل: ' + _title.strip()[:60]))
        if 'لم تعد على الموقع' not in _h1:
            _badtargets.append((_s, 'h1 صفحة التحويل مش تحويل: ' + _h1.strip()[:60]))
        if 'noindex' not in _h:
            _badtargets.append((_s, 'صفحة التحويل بلا noindex'))
        if 'rel="canonical"' not in _h:
            _badtargets.append((_s, 'صفحة التحويل بلا canonical'))
    print('published-slugs: %d منشور سابقاً، %d منها بتحويل، %d ناقصة، %d بلا سبب إزالة'
          % (len(_manifest), len(_redirects), len(_missing), len(_gone)))
    _fail = bool(_missing or _gone or _badtargets)
    for _s in _missing:
        print('ERR: %s كان منشوراً وبقى 404 — لازم صفحة أو تحويل' % _s)
    for _s in _gone:
        print('ERR: %s خرج من الكتالوج بلا سطر فى removed-items.json — الإزالة بسبب مش بس باختفاء' % _s)
    for _s, _why in _badtargets:
        print('ERR: %s صفحة تحويل وهدفها غلط — %s' % (_s, _why))
    if _fail:
        print('QUALITY GATE FAILED — صفحات متقاعدة مش مظبوطة')
        sys.exit(1)

sys.argv = ['validate.py']
runpy.run_path('validate.py', run_name='__main__')

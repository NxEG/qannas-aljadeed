# -*- coding: utf-8 -*-
"""Prefetch link statuses in parallel, prime both caches, then run the gate.

The gate resolves every URL one at a time; with a handful of slow hosts that
takes longer than one command window. This does the same curl resolution in a
thread pool, fills primary_gate._CACHE and data/link-checks.json with exactly
the values the gate would have computed, then runs validate.py unchanged.
"""
import json
import os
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
    print('published-slugs: %d منشور سابقاً، %d منها بتحويل، %d ناقصة'
          % (len(_manifest), len(_redirects), len(_missing)))
    if _missing:
        for _s in _missing:
            print('ERR: %s كان منشوراً وبقى 404 — لازم صفحة أو تحويل' % _s)
        print('QUALITY GATE FAILED — صفحات كانت منشورة وبقت 404: %d' % len(_missing))
        sys.exit(1)

sys.argv = ['validate.py']
runpy.run_path('validate.py', run_name='__main__')

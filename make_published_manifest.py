# -*- coding: utf-8 -*-
"""Record every slug this site has ever published, so a page that leaves the index can
never silently become a 404.

Why a manifest and not a query: the site is force-pushed to gh-pages as a single commit,
so gh-pages has no history to compare against, and data/items.json only ever shows the
present. The only durable record of "this URL was once live" is a file we keep.

On 28 December 2026 a page that Google still sends visitors to was answering 404 with no
redirect and no trace in the sitemap: music-hala-rani-fihaa-2026-12-06, removed on 10
December because Apple pulled the album page. Two more were in the same state. This file
and the redirect pages built from it exist so that the next removal leaves a signpost.
"""
import json, subprocess, os, datetime

REPO = '/tmp/d6'  # the checkout this runs in
P = os.path.join(REPO, 'data', 'published-slugs.json')


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True).stdout


def from_history():
    """The last state of every item that has ever been in data/items.json."""
    out = {}
    for line in sh('git', '-C', REPO, 'log', '--format=%h %ad', '--date=short',
                   '--', 'data/items.json').splitlines():
        h, date = line.split()
        raw = sh('git', '-C', REPO, 'show', f'{h}:data/items.json')
        if not raw.strip():
            continue
        try:
            d = json.loads(raw)
        except Exception:
            continue
        for it in (d['items'] if isinstance(d, dict) else d):
            slug = it.get('slug')
            if not slug:
                continue
            e = out.setdefault(slug, {'slug': slug, 'first': date, 'last': date,
                                      'category': it.get('category'),
                                      'title': it.get('title')})
            if date < e['first']:
                e['first'] = date
            if date >= e['last']:
                e['last'] = date
                e['category'] = it.get('category') or e['category']
                e['title'] = it.get('title') or e['title']
    return out


def main():
    manifest = {}
    if os.path.exists(P):
        manifest = {x['slug']: x for x in json.load(open(P, encoding='utf-8'))}
    hist = from_history()
    items = json.load(open(os.path.join(REPO, 'data', 'items.json'), encoding='utf-8'))
    removed = {x['slug']: x for x in json.load(open(os.path.join(REPO, 'data', 'removed-items.json'), encoding='utf-8'))}

    for slug, it in {**{x['slug']: x for x in items}, **hist}.items():
        e = manifest.setdefault(slug, {'slug': slug, 'first': hist.get(slug, {}).get('first', it.get('date')),
                                       'category': it.get('category'), 'title': it.get('title')})
        e['category'] = it.get('category') or e.get('category')
        e['title'] = it.get('title') or e.get('title')
        if it.get('date') and (not e.get('first') or it['date'] < e['first']):
            e['first'] = it['date']

    live = {x['slug'] for x in items}
    for slug, e in manifest.items():
        if slug in live:
            e['status'] = 'published'
        elif slug in removed:
            e['status'] = 'removed'
            e['note'] = removed[slug].get('internal_note')
        else:
            e['status'] = 'gone'          # left the index without an entry in removed-items.json

    rows = [manifest[k] for k in sorted(manifest)]
    json.dump(rows, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'published-slugs: {len(rows)} slugs — published {sum(1 for r in rows if r["status"]=="published")}, '
          f'removed {sum(1 for r in rows if r["status"]=="removed")}, gone {sum(1 for r in rows if r["status"]=="gone")}')
    for r in rows:
        if r['status'] != 'published':
            print(f"  {r['status']:8s} {r['slug']} ({r.get('category')}) last seen {r.get('last','?')}")


if __name__ == '__main__':
    main()

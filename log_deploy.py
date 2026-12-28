# -*- coding: utf-8 -*-
"""One line per deploy, in main, so "when did this page become what it is" has an answer.

gh-pages is force-pushed as a single commit, so the published site carries no history at
all: the only way to know what was live on a given day was to walk main's data/items.json
back through 83 commits. That worked, and it should not be the way anyone has to answer the
question again.

Each entry: the main commit that carried the data, the gh-pages commit that was published,
the page count, the item count, and the slugs that entered or left the catalogue since the
previous entry.
"""
import json, os, subprocess, sys, datetime

REPO = '/tmp/d6'
LOG = os.path.join(REPO, 'data', 'deploy-log.json')


def main():
    if len(sys.argv) < 3:
        print('usage: log_deploy.py <main-sha> <ghpages-sha> [files]')
        return 1
    main_sha, gh_sha = sys.argv[1], sys.argv[2]
    files = int(sys.argv[3]) if len(sys.argv) > 3 else None

    entries = []
    if os.path.exists(LOG):
        entries = json.load(open(LOG, encoding='utf-8'))

    items = json.load(open(os.path.join(REPO, 'data', 'items.json'), encoding='utf-8'))
    live = sorted(x['slug'] for x in items)
    manifest = {x['slug']: x for x in json.load(open(os.path.join(REPO, 'data', 'published-slugs.json'), encoding='utf-8'))}
    prev = set(entries[-1]['slugs']) if entries and 'slugs' in entries[-1] else set()
    added = sorted(set(live) - prev) if prev else []
    dropped = sorted(prev - set(live)) if prev else []

    entry = {
        'at': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'main': main_sha,
        'ghpages': gh_sha,
        'files': files,
        'items': len(live),
        'added': added,
        'dropped': dropped,
        'slug_count': len(live),
        'slugs': live,
    }
    entries.append(entry)
    json.dump(entries, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'deploy-log: entry {len(entries)} — {len(live)} items, added {len(added)}, dropped {len(dropped)}')
    for s in added:
        print('  + ' + s)
    for s in dropped:
        status = manifest.get(s, {}).get('status', 'مجهول')
        print(f'  - {s} ({status})')
    return 0


if __name__ == '__main__':
    sys.exit(main())

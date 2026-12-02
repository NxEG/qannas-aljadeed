#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
echo "--- categories title"
grep -o '<title>[^<]*' site/categories/index.html
python3 - <<'PY'
import re
t=open('site/categories/index.html',encoding='utf-8').read()
print('length', len(re.search(r'<title>(.*?)</title>',t,re.S).group(1).strip()))
PY
echo "--- GTA card badge (home)"
grep -o '24 نوفمبر' site/index.html | wc -l
grep -o '19 نوفمبر' site/index.html | wc -l
echo "--- gate"
python3 build.py >/dev/null
python3 validate.py | tail -3
rm -f /downloads/qannas-site.zip /downloads/qannas-source.zip
( cd site && zip -rq /downloads/qannas-site.zip . )
zip -rq /downloads/qannas-source.zip . -x 'site/*' '.git/*' 'qa-screenshots/*' '__pycache__/*' '*.pyc'
du -h /downloads/qannas-site.zip /downloads/qannas-source.zip

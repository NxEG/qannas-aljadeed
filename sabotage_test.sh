#!/usr/bin/env bash
# Runs twenty-one sabotages, each against a fresh copy of the project, and reports
# whether validate.py catches it.
set -uo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
pass=0; fail=0

run_case () {
  local name="$1"; shift
  local dir="/tmp/sab/$(echo "$name" | tr ' /' '__')"
  rm -rf "$dir"; mkdir -p "$dir"
  cp -R "$SRC/build.py" "$SRC/validate.py" "$SRC/data" "$SRC/assets" "$SRC/site" "$dir"/
  ( cd "$dir" && "$@" ) >/dev/null 2>&1
  local out; out="$(cd "$dir" && python3 validate.py 2>&1)"
  if echo "$out" | grep -q "QUALITY GATE FAILED"; then
    pass=$((pass+1))
    printf 'CAUGHT  %s\n' "$name"
    echo "$out" | grep '^ERR:' | head -2 | sed 's/^/          /'
  else
    fail=$((fail+1))
    printf 'MISSED  %s\n' "$name"
    echo "$out" | tail -2 | sed 's/^/          /'
  fi
}

run_case "1 wrong canonical" bash -c \
  "sed -i 's#<link rel=\"canonical\" href=\"[^\"]*category/cars/\">#<link rel=\"canonical\" href=\"https://ahmedashour3020.github.io/qannas-aljadeed/category/games/\">#' site/category/cars/index.html"

run_case "2 duplicate title" bash -c \
  "t=\$(grep -o '<title>[^<]*' site/categories/index.html); sed -i \"s#<title>[^<]*#\$t#\" site/category/books/index.html"

run_case "3 Article JSON-LD removed" bash -c \
  "python3 - <<'PY'
import re
p='site/item/gold-prices-2026-12-02/index.html'
s=open(p,encoding='utf-8').read()
s=re.sub(r'<script type=\"application/ld\+json\">.*?</script>','',s,flags=re.S)
open(p,'w',encoding='utf-8').write(s)
PY"

run_case "4 category missing from sitemap" bash -c \
  "sed -i '\#<loc>https://ahmedashour3020.github.io/qannas-aljadeed/category/cars/</loc>#d' site/sitemap.xml"

run_case "5 build.py at site root" bash -c "cp build.py site/build.py"

run_case "6 Article reduced to @type only" bash -c \
  "python3 - <<'PY'
import re
p='site/item/gold-prices-2026-12-02/index.html'
s=open(p,encoding='utf-8').read()
s=re.sub(r'<script type=\"application/ld\+json\">\s*\{[^<]*?\"@type\": \"Article\".*?</script>',
         '<script type=\"application/ld+json\">{\"@context\":\"https://schema.org\",\"@type\":\"Article\"}</script>',
         s, count=1, flags=re.S)
open(p,'w',encoding='utf-8').write(s)
PY"

run_case "7 CollectionPage reduced to @type only" bash -c \
  "python3 - <<'PY'
import re
p='site/category/cars/index.html'
s=open(p,encoding='utf-8').read()
s=re.sub(r'<script type=\"application/ld\+json\">\s*\{[^<]*?\"@type\": \"CollectionPage\".*?</script>',
         '<script type=\"application/ld+json\">{\"@context\":\"https://schema.org\",\"@type\":\"CollectionPage\"}</script>',
         s, count=1, flags=re.S)
open(p,'w',encoding='utf-8').write(s)
PY"

run_case "8 foreign loc in sitemap" bash -c \
  "sed -i 's#</urlset>#<url><loc>https://example.com/promo</loc><lastmod>2026-12-02</lastmod></url></urlset>#' site/sitemap.xml"

run_case "9 every lastmod deleted" bash -c \
  "sed -i 's#<lastmod>[^<]*</lastmod>##g' site/sitemap.xml"

run_case "10 invalid lastmod" bash -c \
  "python3 - <<'PY'
import re
p='site/sitemap.xml'
s=open(p,encoding='utf-8').read()
s=re.sub(r'<lastmod>[^<]*</lastmod>','<lastmod>not-a-date</lastmod>',s,count=1)
open(p,'w',encoding='utf-8').write(s)
PY"


# ---- image rules ----
run_case "11 image file deleted from the build" bash -c \
  "rm site/assets/img/gold-prices-2026-12-02.jpg"

run_case "12 same image used by two items" bash -c \
  "cp assets/img/gold-prices-2026-12-02.jpg assets/img/dollar-price-2026-12-02.jpg"

run_case "13 wrong image dimensions" bash -c \
  "python3 - <<'PY'
from PIL import Image
p='assets/img/fuel-prices-2026-12-02.jpg'
Image.open(p).resize((800,400)).save(p,'JPEG',quality=85)
PY"

run_case "14 oversized image" bash -c \
  "python3 - <<'PY'
p='assets/img/lg-vivace-evo-washers-egypt.jpg'
data=open(p,'rb').read()
open(p,'wb').write(data + b'\0' * (420*1024))
PY"

run_case "15 alt text repeats the title" bash -c \
  "python3 - <<'PY'
import json
p='data/items.json'
d=json.load(open(p,encoding='utf-8'))
d[0]['image']['alt']=d[0]['title']
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
PY"

run_case "16 image credit removed from the data" bash -c \
  "python3 - <<'PY'
import json
p='data/items.json'
d=json.load(open(p,encoding='utf-8'))
d[1]['image']['credit']=''
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
PY"

run_case "17 typographic cover with no fallback reason" bash -c \
  "python3 - <<'PY'
import json
p='data/items.json'
d=json.load(open(p,encoding='utf-8'))
d[2]['image']['kind']='typographic'
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
PY"

run_case "18 indecent term in the image metadata" bash -c \
  "python3 - <<'PY'
import json
p='data/items.json'
d=json.load(open(p,encoding='utf-8'))
d[3]['image']['alt']=d[3]['image']['alt']+' مشهد عاري'
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
PY"

run_case "19 credit line stripped from a card" bash -c \
  "python3 - <<'PY'
import re
p='site/index.html'
s=open(p,encoding='utf-8').read()
s2=re.sub(r'<span class=\"credit\">[^<]*</span>','',s,count=1)
assert s2!=s, 'no credit line found to strip'
open(p,'w',encoding='utf-8').write(s2)
PY"

run_case "20 og:image points at another item" bash -c \
  "python3 - <<'PY'
import re
p='site/item/gold-prices-2026-12-02/index.html'
s=open(p,encoding='utf-8').read()
s=re.sub(r'(<meta property=\"og:image\" content=\")[^\"]+', r'\1https://ahmedashour3020.github.io/qannas-aljadeed/assets/img/fuel-prices-2026-12-02.jpg', s, count=1)
open(p,'w',encoding='utf-8').write(s)
PY"

run_case "21 card alt text no longer matches the item" bash -c \
  "python3 - <<'PY'
import re
p='site/index.html'
s=open(p,encoding='utf-8').read()
s2=re.sub(r'alt=\"[^\"]{25,}\"','alt=\"صورة عامة لا تصف المادة ولا صورتها الحقيقية\"',s,count=1)
assert s2!=s, 'no card alt found to change'
open(p,'w',encoding='utf-8').write(s2)
PY"

echo
echo "caught $pass of $((pass+fail))"
[ "$fail" -eq 0 ]

# ---- image standard (three kinds only, no stock) -------------------------
mut () { python3 - "$@" <<'PY'
import json,sys
p='data/items.json'; d=json.load(open(p,encoding='utf-8'))
which=sys.argv[1]
tgt=[i for i in d if i['slug']=='gold-prices-2026-12-02'][0]
if which=='kind-photo': tgt['image']['kind']='photo'
if which=='stock-credit': tgt['image']['credit']='صورة ستوك من Shutterstock'
if which=='chart-no-credit': tgt['image']['credit']='صورة: المصرف نيوز'
if which=='chart-no-license': tgt['image']['license']='صورة من المصدر'
json.dump(d,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
PY
}
run_case "image kind is a stock photo kind" mut kind-photo
run_case "image credit admits a stock library" mut stock-credit
run_case "our chart loses its own credit" mut chart-no-credit
run_case "our chart loses its original-drawing license" mut chart-no-license
printf '\nTOTAL: %d caught, %d missed\n' "$pass" "$fail"
[ "$fail" -eq 0 ]

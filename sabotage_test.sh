#!/usr/bin/env bash
# Runs ten sabotages, each against a fresh copy of the project, and reports
# whether validate.py catches it.
set -uo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
pass=0; fail=0

run_case () {
  local name="$1"; shift
  local dir="/tmp/sab/$(echo "$name" | tr ' /' '__')"
  rm -rf "$dir"; mkdir -p "$dir"
  cp -R "$SRC/build.py" "$SRC/validate.py" "$SRC/data" "$SRC/site" "$dir"/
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

echo
echo "caught $pass of $((pass+fail))"
[ "$fail" -eq 0 ]

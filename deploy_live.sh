#!/usr/bin/env bash
# One-time deploy: create the repo, push main (source) and gh-pages (site output),
# enable Pages, and leave nothing secret in the repo or its config.
set -euo pipefail
cd "$(dirname "$0")"
REPO_SLUG="ahmedashour3020/qannas-aljadeed"
TOKEN_FILE="/home/sandbox/.vault/github-deploy-token-ahmedashour3020-c274b9/password"
TOKEN="$(cat "$TOKEN_FILE")"
API="https://api.github.com"
AUTH=(-H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json")

echo "== rebuild + gate"
python3 build.py >/dev/null
python3 validate.py | tail -2

echo "== create repo"
code=$(curl -s -o /tmp/repo_create.json -w '%{http_code}' -X POST "${AUTH[@]}" \
  "$API/repos" -d "{\"name\":\"qannas-aljadeed\",\"description\":\"قناص الجديد — رصد يومي لكل جديد يستحق الذكر\",\"private\":false,\"has_issues\":true,\"has_wiki\":false}")
echo "create status: $code"
python3 -c "
import json;d=json.load(open('/tmp/repo_create.json'))
print('repo:', d.get('full_name') or d.get('message'))
"

echo "== main branch (source)"
git init -q -b main 2>/dev/null || true
git config user.name "qannas-deploy"
git config user.email "deploy@localhost"
git add -A
git commit -qm "قناص الجديد: source tree (site output is published from gh-pages)" || echo "nothing to commit"
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$REPO_SLUG.git"
git push -q "https://x-access-token:$TOKEN@github.com/$REPO_SLUG.git" main:main
echo "pushed main: $(git rev-parse --short HEAD)"

echo "== gh-pages branch (generated output)"
TMP="$(mktemp -d)"
cp -R site/. "$TMP"/
cd "$TMP"
git init -q -b gh-pages
git config user.name "qannas-deploy"
git config user.email "deploy@localhost"
git add -A
git commit -qm "deploy $(date -u +%Y-%m-%dT%H:%M:%SZ)"
git push -q "https://x-access-token:$TOKEN@github.com/$REPO_SLUG.git" gh-pages:gh-pages
echo "pushed gh-pages: $(git rev-parse --short HEAD), $(git ls-files | wc -l) files"
cd - >/dev/null
rm -rf "$TMP"

echo "== enable Pages on gh-pages"
code=$(curl -s -o /tmp/pages.json -w '%{http_code}' -X POST "${AUTH[@]}" \
  "$API/repos/$REPO_SLUG/pages" -d '{"source":{"branch":"gh-pages","path":"/"}}')
echo "pages status: $code"
python3 -c "
import json;d=json.load(open('/tmp/pages.json'))
print('pages url:', (d.get('html_url') or d.get('message')))
"

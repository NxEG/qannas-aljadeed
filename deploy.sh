#!/usr/bin/env bash
# Publish the generated site to the gh-pages branch.
# Source stays on main; only site/ output ever reaches Pages.
set -euo pipefail
REPO="${REPO:-https://github.com/NxEG/qannas-aljadeed.git}"
cd "$(dirname "$0")"

python3 build.py
python3 validate.py          # gate must pass or nothing is pushed

tmp="$(mktemp -d)"
cp -R site/. "$tmp"/
cd "$tmp"
git init -q -b gh-pages
git add -A
git -c user.name="qannas-deploy" -c user.email="deploy@localhost" \
    commit -qm "deploy $(date -u +%Y-%m-%dT%H:%M:%SZ)"
git remote add origin "$REPO"
git push -f origin gh-pages
cd /
rm -rf "$tmp"
# never print credentials: strip anything before @ in the URL
safe_repo="$(printf '%s' "$REPO" | sed -E 's#//[^@/]*@#//***@#')"
echo "published to $safe_repo (gh-pages)"

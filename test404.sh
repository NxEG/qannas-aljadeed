#!/usr/bin/env bash
set -u
cd /tmp/srv || exit 1
python3 -m http.server 8813 >/tmp/srv2.log 2>&1 &
SRVPID=$!
sleep 1.5
echo "--- served head bits:"
curl -s http://127.0.0.1:8813/qannas-aljadeed/deep/nested/ | grep -oE '<base href="[^"]*">|<link rel="stylesheet" href="[^"]*">'
echo "--- css status:"
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8813/qannas-aljadeed/assets/style.css
google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
  --window-size=1440,1400 --force-device-scale-factor=1 --virtual-time-budget=4000 \
  --screenshot=/tmp/shot404b.png "http://127.0.0.1:8813/qannas-aljadeed/deep/nested/" >/dev/null 2>&1
kill $SRVPID 2>/dev/null
ls -la /tmp/shot404b.png /downloads/qannas-qa/QA-404-deep.png
md5sum /tmp/shot404b.png /downloads/qannas-qa/QA-404-deep.png

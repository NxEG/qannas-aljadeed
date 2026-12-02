#!/usr/bin/env bash
# Live-site captures from the published GitHub Pages URL (not local files).
set -euo pipefail
OUT=/downloads/qannas-live
mkdir -p "$OUT"
B=https://ahmedashour3020.github.io/qannas-aljadeed
shot () { # url width height name
  google-chrome --headless=new --disable-gpu --no-sandbox --hide-scrollbars \
    --force-device-scale-factor=1 --window-size="$2,$3" \
    --virtual-time-budget=6000 --screenshot="$OUT/$4.png" "$1" >/dev/null 2>&1
  python3 - "$OUT/$4.png" "$2" <<'PY'
import sys
from PIL import Image
im = Image.open(sys.argv[1])
print(f"{sys.argv[1].split('/')[-1]}: {im.width}x{im.height} (requested width {sys.argv[2]})")
PY
}
shot "$B/" 390 2600 live-home-390
shot "$B/" 1440 2400 live-home-1440
shot "$B/a/b/c/" 390 1400 live-404-deep-390
shot "$B/category/ai-tools/" 390 2200 live-category-390
shot "$B/item/gold-prices-2026-12-02/" 1440 2400 live-item-1440
echo "saved to $OUT"

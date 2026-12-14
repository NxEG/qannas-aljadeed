import io
import urllib.request
from PIL import Image

def cover_url(url, dst):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 Chrome/131.0'})
    data = urllib.request.urlopen(req, timeout=30).read()
    im = Image.open(io.BytesIO(data)).convert('RGB')
    _save(im, dst)

def cover_file(src, dst):
    im = Image.open(src).convert('RGB')
    _save(im, dst)

def _save(im, dst):
    w, h = 1200, 630
    sw, sh = im.size
    if sw / sh > w / h:
        nw = int(sh * w / h)
        x = (sw - nw) // 2
        im = im.crop((x, 0, x + nw, sh))
    else:
        nh = int(sw * h / w)
        y = (sh - nh) // 2
        im = im.crop((0, y, sw, y + nh))
    im.resize((w, h), Image.LANCZOS).save(dst, quality=90)
    print(dst, im.size)

cover_url('https://fdn.gsmarena.com/imgroot/news/26/12/whatsapp-call-screening-android-beta-users/-1220x526/gsmarena_001.jpg',
          'assets/img/apps-whatsapp-call-screening-2026-12-14.jpg')
cover_file('/downloads/cloud-browser-20261214-050602.png', 'assets/img/games-sega-classics-vote-2026-12-14.jpg')
cover_file('/downloads/cloud-browser-20261214-050526.png', 'assets/ev/apps-whatsapp-call-screening-2026-12-14-obj.jpg')
cover_file('/downloads/cloud-browser-20261214-050602.png', 'assets/ev/games-sega-classics-vote-2026-12-14-obj.jpg')

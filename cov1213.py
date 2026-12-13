import io
import urllib.request
from PIL import Image

def cover(url, dst):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 Chrome/131.0'})
    data = urllib.request.urlopen(req, timeout=30).read()
    im = Image.open(io.BytesIO(data)).convert('RGB')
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

cover('https://xboxwire.thesourcemediaassets.com/sites/2/2026/12/Halo-Firefight-93626211d221fff31684.jpg',
      '/tmp/d6/assets/img/games-halo-firefight-2026-12-12.jpg')
cover('https://blog.playstation.com/tachyon/2026/12/6b74010efad710d09ca86d50747a03080cf18a29-scaled.jpg',
      '/tmp/d6/assets/img/games-until-dawn-2-music-2026-12-12.jpg')

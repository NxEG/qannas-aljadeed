import io, json, urllib.request
from PIL import Image

def cover_url(url, dst):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 Chrome/131.0'})
    data = urllib.request.urlopen(req, timeout=30).read()
    _save(Image.open(io.BytesIO(data)).convert('RGB'), dst)

def cover_file(src, dst):
    _save(Image.open(src).convert('RGB'), dst)

def _save(im, dst):
    w, h = 1200, 630
    sw, sh = im.size
    if sw / sh > w / h:
        nw = int(sh * w / h); x = (sw - nw) // 2
        im = im.crop((x, 0, x + nw, sh))
    else:
        nh = int(sw * h / w); y = (sh - nh) // 2
        im = im.crop((0, y, sw, y + nh))
    im.resize((w, h), Image.LANCZOS).save(dst, quality=90)
    print(dst, im.size)

cover_url('https://storage.googleapis.com/gweb-uniblog-publish-prod/images/thumbnail_2784x1566_gemini-4-accelerating-sci.width-1300.png',
          'assets/img/ai-gemini-agent-2026-12-14.jpg')
cover_url('https://images.ctfassets.net/kftzwdyauwt9/6y5aYY5EyCijGgcWMLBTyH/741474c664d176a852c575a1244b08ef/meet-skydive-open-graph.png?w=1600&h=900&fit=fill',
          'assets/img/ai-openai-skydive-2026-12-14.jpg')
cover_file('/downloads/cloud-browser-20261215-050314.png', 'assets/img/apps-ios-27-3-2026-12-14.jpg')
cover_file('/downloads/cloud-browser-20261215-050237.png', 'assets/ev/ai-gemini-agent-2026-12-14-obj.jpg')
cover_file('/downloads/cloud-browser-20261215-050259.png', 'assets/ev/ai-openai-skydive-2026-12-14-obj.jpg')
cover_file('/downloads/cloud-browser-20261215-050314.png', 'assets/ev/apps-ios-27-3-2026-12-14-obj.jpg')

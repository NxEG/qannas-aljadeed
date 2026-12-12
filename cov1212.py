from PIL import Image

def cover(src, dst, w=1200, h=630):
    im = Image.open(src).convert('RGB')
    sw, sh = im.size
    target = w / h
    if sw / sh > target:
        nw = int(sh * target)
        x = (sw - nw) // 2
        im = im.crop((x, 0, x + nw, sh))
    else:
        nh = int(sw / target)
        y = (sh - nh) // 2
        im = im.crop((0, y, sw, y + nh))
    im = im.resize((w, h), Image.LANCZOS)
    im.save(dst, quality=88)
    print(dst, im.size)

cover('assets/img/ai-gpt-6-3-astra-2026-12-11.jpg', 'assets/img/ai-gpt-6-3-astra-2026-12-11.jpg')
cover('/tmp/health.png', 'assets/img/med-health-ai-decade-2026-12-11.jpg')

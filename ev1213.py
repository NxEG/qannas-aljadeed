from PIL import Image

def save(src, dst, w=1200, h=630):
    im = Image.open(src).convert('RGB')
    sw, sh = im.size
    if sw / sh > w / h:
        nw = int(sh * w / h)
        x = (sw - nw) // 2
        im = im.crop((x, 0, x + nw, sh))
    else:
        nh = int(sw * h / w)
        y = (sh - nh) // 2
        im = im.crop((0, y, sw, y + nh))
    im.resize((w, h), Image.LANCZOS).save(dst, quality=88)
    print(dst, im.size)

save('/downloads/cloud-browser-20261213-050741.png', 'assets/ev/games-until-dawn-2-music-2026-12-12-obj.jpg')
save('/downloads/cloud-browser-20261213-050749.png', 'assets/ev/apps-android-auto-open-beta-2026-12-12-obj.jpg')
save('/downloads/cloud-browser-20261213-050527.png', 'assets/ev/games-halo-firefight-2026-12-12-obj.jpg')
save('/downloads/cloud-browser-20261213-050749.png', 'assets/img/apps-android-auto-open-beta-2026-12-12.jpg')

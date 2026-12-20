from PIL import Image
def save(src,dst,w=1200,h=630):
    im=Image.open(src).convert('RGB'); sw,sh=im.size
    if sw/sh>w/h:
        nw=int(sh*w/h); x=(sw-nw)//2; im=im.crop((x,0,x+nw,sh))
    else:
        nh=int(sw*h/w); y=(sh-nh)//2; im=im.crop((0,y,sw,y+nh))
    im.resize((w,h),Image.LANCZOS).save(dst,quality=90); print(dst,im.size)
for slug,src in [
 ('ai-claude-conjectures-2026-12-17','/downloads/cloud-browser-20261220-060235.png'),
 ('biz-quest-diagnostics-breach-2026-12-18','/downloads/cloud-browser-20261220-060638.png'),
 ('games-halo-film-warcraft-series-2026-12-18','/downloads/cloud-browser-20261220-060254.png'),
 ('egypt-ai-exam-first-secondary-2026-12-20','/downloads/cloud-browser-20261220-060624.png')]:
    save(src,f'assets/img/{slug}.jpg'); save(src,f'assets/ev/{slug}-obj.jpg')

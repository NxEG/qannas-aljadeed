from PIL import Image
def save(src,dst,w=1200,h=630):
    im=Image.open(src).convert('RGB'); sw,sh=im.size
    if sw/sh>w/h:
        nw=int(sh*w/h); x=(sw-nw)//2; im=im.crop((x,0,x+nw,sh))
    else:
        nh=int(sw*h/w); y=(sh-nh)//2; im=im.crop((0,y,sw,y+nh))
    im.resize((w,h),Image.LANCZOS).save(dst,quality=90)
for slug,src in [
 ('ai-gpt-6-2-cyber-2026-12-21','/downloads/cloud-browser-20261222-061721.png'),
 ('gold-isagha-egypt-2026-12-22','/downloads/cloud-browser-20261222-061726.png'),
 ('app-ios-27-3-1-2026-12-21','/downloads/cloud-browser-20261222-061740.png')]:
    save(src,f'assets/img/{slug}.jpg'); save(src,f'assets/ev/{slug}-obj.jpg'); print(slug)

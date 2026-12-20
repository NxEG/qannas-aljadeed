from PIL import Image
def save(src,dst,w=1200,h=630):
    im=Image.open(src).convert('RGB'); sw,sh=im.size
    if sw/sh>w/h:
        nw=int(sh*w/h); x=(sw-nw)//2; im=im.crop((x,0,x+nw,sh))
    else:
        nh=int(sw*h/w); y=(sh-nh)//2; im=im.crop((0,y,sw,y+nh))
    im.resize((w,h),Image.LANCZOS).save(dst,quality=90); print(dst)
save('/downloads/cloud-browser-20261220-061012.png','assets/img/gold-spot-egypt-2026-12-20.jpg')
save('/downloads/cloud-browser-20261220-061012.png','assets/ev/gold-spot-egypt-2026-12-20-obj.jpg')

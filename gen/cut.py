import sys, numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
s=new_session(sys.argv[1] if len(sys.argv)>1 else 'isnet-general-use')
for n in ['fraise','abricot','mure','rhubarbe']:
    im=Image.open(f'/home/claude/demos/gen/brevault-{n}.png').convert('RGB').crop((0,0,1340,893))
    out=remove(im,session=s,post_process_mask=True)
    a=np.asarray(out).copy()
    al=a[...,3].astype(float)/255
    # retire le voile blanc/gris restant (ombres) : pixels clairs et peu satures
    rgb=a[...,:3].astype(float)/255; mx=rgb.max(-1); mn=rgb.min(-1); sat=(mx-mn)/(mx+1e-6)
    veil=(sat<0.10)&(mx>0.80)
    ys,xs=np.where(al>0.5); 
    a[...,3]=(al*255).astype(np.uint8)
    o=Image.fromarray(a,'RGBA')
    bb=o.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()
    o=o.crop((max(0,bb[0]-6),max(0,bb[1]-6),min(1340,bb[2]+6),min(893,bb[3]+6)))
    o.save(f'/home/claude/demos/b2/img/fruit-{n}.webp',quality=86,method=6)
    print(n,o.size,'veil px inside mask',int((veil&(al>0.5)).sum()))

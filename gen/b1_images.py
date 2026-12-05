# La Sarmoise : photos allégées (contrôle de vitesse du 02/12/2026).
# Ordinateur : AVIF 1680 x 1120 + WebP 1320 x 880 de secours. Téléphone : recadrage portrait 640 x 960, AVIF + WebP.
import os
from PIL import Image, ImageFilter
G='/home/claude/demos/gen/'; O='/home/claude/demos/b1/img/'
MAP={'matin':('08h',.24),'midi':('11h',.5),'apres':('16h',.6),'soir':('20h',.82),'nuit':('23h',.62),'fournil':('fournil',None),'grange':('grange',None)}
for name,(src,px) in MAP.items():
    im=Image.open(G+f'sarmoise-{src}.png').convert('RGB'); w,h=im.size
    im=im.crop(((w-1320)//2,(h-880)//2,(w-1320)//2+1320,(h-880)//2+880))
    im.save(O+name+'.webp',quality=76,method=6)
    if px is None: continue
    big=im.resize((1680,1120),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2,percent=45,threshold=2))
    big.save(O+name+'.avif',quality=52,speed=3)
    cw=int(880*640/960); x0=int(round((1320-cw)*px)); m=im.crop((x0,0,x0+cw,880)).resize((640,960),Image.LANCZOS)
    m.save(O+name+'-m.avif',quality=50,speed=3); m.save(O+name+'-m.webp',quality=62,method=6)
for f in sorted(os.listdir(O)): print(f,os.path.getsize(O+f)//1024,'Ko')

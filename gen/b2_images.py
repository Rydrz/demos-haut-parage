# Maison Brévault : vignettes des parfums et versions téléphone des photos de fabrication et de famille.
import os
from PIL import Image
O='/home/claude/demos/b2/img/'
TH={'fraise':(76,82),'abricot':(88,12),'mure':(86,22),'rhubarbe':(6,84)}
for n,(x,y) in TH.items():
    im=Image.open(O+f'champ-{n}-s.webp').convert('RGB'); W,H=im.size; w=W/5.2
    x0=(W-w)*x/100; y0=(H-w)*y/100
    im.crop((int(x0),int(y0),int(x0+w),int(y0+w))).resize((132,132),Image.LANCZOS).save(O+f'vignette-{n}.webp',quality=78,method=6)
for n,w in [('fab-1',720),('fab-2',720),('fab-3',760),('famille',800)]:
    im=Image.open(O+n+'.webp').convert('RGB'); h=round(im.height*w/im.width); im.resize((w,h),Image.LANCZOS).save(O+n+'-s.webp',quality=72,method=6)
for f in sorted(os.listdir(O)):
    if 'vignette' in f or f.endswith('-s.webp') and ('fab' in f or 'famille' in f): print(f,os.path.getsize(O+f)//1024,'Ko',Image.open(O+f).size)

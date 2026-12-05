import numpy as np, cv2
from PIL import Image, ImageFilter
G='gen/'
def photo(src,dst,w=1680,q=80):
    im=Image.open(G+src+'.png').convert('RGB').crop((0,0,1340,893))
    im=im.resize((w,round(w*893/1340)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.4,percent=55,threshold=2))
    im.save(dst,quality=q,method=6); return im
for s,d in [('sarmoise-08h','matin'),('sarmoise-11h','midi'),('sarmoise-16h','apres'),('sarmoise-20h','soir'),('sarmoise-23h','nuit'),('sarmoise-grange','grange'),('sarmoise-fournil','fournil')]:
    photo(s,f'b1/img/{d}.webp')
# ---- Cap Clair : clair + brume alignee, calculee depuis la photo claire ----
clair=photo('capclair-sentier','b3/img/clair.webp',q=80); a=np.asarray(clair).astype(float)/255; H,W=a.shape[:2]
ref=np.asarray(Image.open(G+'capclair-brouillard.png').convert('RGB')).astype(float)/255; fogc=ref[:int(ref.shape[0]*.35)].reshape(-1,3).mean(0); print('fog colour',(fogc*255).round())
yy=np.linspace(0,1,H)[:,None]*np.ones((1,W)); yh=0.34
t=np.clip((1-yy)/(1-yh),0,1)
rng=np.random.default_rng(4); n=cv2.GaussianBlur(rng.random((H,W)).astype(np.float32),(0,0),90); n=(n-n.min())/(n.max()-n.min())
dens=np.clip(t*(0.85+0.5*n),0,1.4)
T=np.exp(-9.5*dens**1.15)[...,None]
g=a.mean(-1,keepdims=True); flat=g+(a-g)*0.55; flat=0.5+(flat-0.5)*0.72; flat=flat*0.86+fogc*0.14
out=flat*T+fogc*(1-T)
grain=(rng.random((H,W,1))-.5)*0.012; out=np.clip(out+grain,0,1)
Image.fromarray((out*255).astype(np.uint8)).save('b3/img/brume.webp',quality=78,method=6)
m=Image.open(G+'capclair-marche.png').convert('RGB').crop((0,0,1340,893)); m.crop((560,90,1340,720)).resize((1040,840),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2)).save('b3/img/marche.webp',quality=80,method=6)
s=Image.new('RGB',(840*2+10,560),'#222'); s.paste(Image.open('b3/img/brume.webp').resize((840,560)),(0,0)); s.paste(Image.open('b3/img/marche.webp').resize((693,560)),(850,0)); s.save(G+'_fog.jpg',quality=80)
import os; print({f:os.path.getsize('b1/img/'+f)//1024 for f in sorted(os.listdir('b1/img'))}, {f:os.path.getsize('b3/img/'+f)//1024 for f in os.listdir('b3/img')})

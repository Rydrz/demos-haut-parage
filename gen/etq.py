# Mesure l'étiquette vierge d'une photo de pot (bords, courbure) et prépare l'image du site.
import sys, json, numpy as np, cv2
from PIL import Image, ImageFilter
CROP=(12,8,1332,888)   # retire les coins arrondis de la capture
def measure(name):
    im=Image.open(f'/home/claude/demos/gen/src/brevault-champ-{name}.png').convert('RGB').crop(CROP)
    a=np.asarray(im)
    hsv=cv2.cvtColor(a,cv2.COLOR_RGB2HSV).astype(np.int32)
    H,S,V=hsv[...,0],hsv[...,1],hsv[...,2]
    lab=(S<100)&(V>105)&(H>6)&(H<34)
    roi=np.zeros_like(lab); roi[240:680,400:920]=True
    lab=(lab&roi).astype(np.uint8)
    lab=cv2.morphologyEx(lab,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    lab=cv2.morphologyEx(lab,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8))
    n,cc,st,ce=cv2.connectedComponentsWithStats(lab,8)
    best=max(range(1,n),key=lambda i:st[i,cv2.CC_STAT_AREA])
    m=(cc==best)
    # bords gauche/droite : médiane sur les lignes du milieu
    ys=np.where(m.any(1))[0]; y0,y1=ys.min(),ys.max()
    rows=range(y0+(y1-y0)//4, y1-(y1-y0)//4, 6)
    L=int(np.median([np.argmax(m[r]) for r in rows])); Rr=int(np.median([m.shape[1]-1-np.argmax(m[r,::-1]) for r in rows]))
    cx=(L+Rr)/2; R=(Rr-L)/2
    def edge(u,top=True):
        c=int(round(cx+u*R)); col=m[:,c]
        return int(np.argmax(col)) if top else int(len(col)-1-np.argmax(col[::-1]))
    us=[-0.8,-0.6,-0.3,0,0.3,0.6,0.8]
    T=[edge(u) for u in us]; B=[edge(u,False) for u in us]
    # ajuste y = y_bord + sag*sqrt(1-u^2)
    A=np.array([[1,np.sqrt(1-u*u)] for u in us])
    (t0,ts),*_=np.linalg.lstsq(A,np.array(T,float),rcond=None)
    (b0,bs),*_=np.linalg.lstsq(A,np.array(B,float),rcond=None)
    g=dict(cx=round(cx,1),R=round(R,1),t0=round(float(t0),1),ts=round(float(ts),1),b0=round(float(b0),1),bs=round(float(bs),1))
    print(name,'L',L,'R',Rr,g,'haut',T,'bas',B)
    return im,g
if __name__=='__main__':
    out={}
    for name in sys.argv[1:]:
        im,g=measure(name); out[name]=g
        big=im.resize((1680,1120),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.2,percent=45,threshold=2))
        big.save(f'/home/claude/demos/labo/brevault-champ/img/champ-{name}.webp',quality=80,method=6)
        im.resize((840,560),Image.LANCZOS).save(f'/home/claude/demos/labo/brevault-champ/img/champ-{name}-s.webp',quality=74,method=6)
    json.dump(out,open('/home/claude/demos/labo/brevault-champ/geo.json','w'),indent=1)
    import os
    for f in sorted(os.listdir('/home/claude/demos/labo/brevault-champ/img')): print(f, os.path.getsize('/home/claude/demos/labo/brevault-champ/img/'+f)//1024,'Ko')

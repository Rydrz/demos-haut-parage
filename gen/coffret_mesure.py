# Mesure, sur les photos du coffret, la place des trois étiquettes vierges (repère : photo recadrée 1320 x 880).
import json, numpy as np, cv2
from PIL import Image
S='/home/claude/demos/gen/src/'; CROP=(12,8,1332,888)
def load(n): return np.asarray(Image.open(S+f'coffret-{n}.png').convert('RGB').crop(CROP))
def measure(P,verbose=True):
    hsv=cv2.cvtColor(P,cv2.COLOR_RGB2HSV).astype(np.int32); H,Sa,V=hsv[...,0],hsv[...,1],hsv[...,2]
    lab=((Sa<92)&(V>135)&(H>6)&(H<36)).astype(np.uint8)
    roi=np.zeros_like(lab); roi[385:610,250:1080]=1; lab&=roi
    lab=cv2.morphologyEx(lab,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); lab=cv2.morphologyEx(lab,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    n,cc,st,ce=cv2.connectedComponentsWithStats(lab,8)
    comps=sorted([i for i in range(1,n) if st[i,cv2.CC_STAT_AREA]>20000],key=lambda i:st[i,cv2.CC_STAT_LEFT])
    out=[]
    for i in comps:
        m=(cc==i); ys=np.where(m.any(1))[0]; y0,y1=int(ys.min()),int(ys.max())
        rows=range(y0+(y1-y0)//4,y1-(y1-y0)//4,4)
        L=int(np.median([np.argmax(m[r]) for r in rows])); R=int(np.median([m.shape[1]-1-np.argmax(m[r,::-1]) for r in rows]))
        cx=(L+R)/2; Rr=(R-L)/2
        us=[-0.8,-0.6,-0.3,0,0.3,0.6,0.8]
        def edge(u,top=True):
            col=m[:,int(round(cx+u*Rr))]; return int(np.argmax(col)) if top else int(len(col)-1-np.argmax(col[::-1]))
        A=np.array([[1,np.sqrt(1-u*u)] for u in us])
        (t0,ts),*_=np.linalg.lstsq(A,np.array([edge(u) for u in us],float),rcond=None)
        (b0,bs),*_=np.linalg.lstsq(A,np.array([edge(u,False) for u in us],float),rcond=None)
        out.append(dict(L=L,R=R,cx=round(cx,1),Rr=round(Rr,1),t0=round(float(t0),1),ts=round(float(ts),1),b0=round(float(b0),1),bs=round(float(bs),1)))
        if verbose: print('  ',out[-1])
    return out
if __name__=='__main__':
    res={}
    for n in ['fam','amr','mrf','rfa']:
        print(n); res[n]=measure(load(n))
    # géométrie commune : médiane des quatre photos, pot par pot
    slots=[]
    for k in range(3):
        slots.append({key:round(float(np.median([res[n][k][key] for n in res])),1) for key in res['fam'][k]})
    geo=dict(slots=slots,lidT=317,lidB=352,wall=642)
    json.dump(geo,open('/home/claude/demos/gen/coffret_geo.json','w'),indent=1); print('commun',slots)

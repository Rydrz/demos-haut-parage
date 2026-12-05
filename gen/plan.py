import cv2, numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
BLUE=np.array([0x1D,0x4E,0x89],float); INK=np.array([238,245,255.])
W,H=1340,893
def load(k):
    im=Image.open(f'gen/ormeval-{k}.png').convert('RGB').crop((0,0,W,H)); im.save(f'b4/img/{k}-bois.webp',quality=84,method=6); return np.asarray(im)
def edges(a,lo=35,hi=105):
    g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY); b=cv2.bilateralFilter(g,9,55,9); b=cv2.GaussianBlur(b,(0,0),1.1); return cv2.Canny(b,lo,hi)
def segs(e,thr=30,minlen=40,gap=14):
    L=cv2.HoughLinesP(e,1,np.pi/360,thr,minLineLength=minlen,maxLineGap=gap); return [] if L is None else [tuple(map(int,s)) for s in np.asarray(L).reshape(-1,4)]
def hv(S,tol=2.2):
    Hs,Vs,O=[],[],[]
    for x1,y1,x2,y2 in S:
        ang=abs(np.degrees(np.arctan2(y2-y1,x2-x1)))%180
        if ang<tol or ang>180-tol: Hs.append((round((y1+y2)/2),min(x1,x2),max(x1,x2)))
        elif abs(ang-90)<tol: Vs.append((round((x1+x2)/2),min(y1,y2),max(y1,y2)))
        else: O.append((x1,y1,x2,y2))
    def merge(L,d=3,g=22):
        L=sorted(L); out=[]
        used=[False]*len(L)
        for i,(c,a,b) in enumerate(L):
            if used[i]: continue
            grp=[(c,a,b)]; used[i]=True
            for j in range(i+1,len(L)):
                if not used[j] and abs(L[j][0]-c)<=d: grp.append(L[j]); used[j]=True
            cc=round(np.mean([q[0] for q in grp])); iv=sorted((q[1],q[2]) for q in grp); cur=list(iv[0])
            for a2,b2 in iv[1:]:
                if a2<=cur[1]+g: cur[1]=max(cur[1],b2)
                else: out.append((cc,cur[0],cur[1])); cur=[a2,b2]
            out.append((cc,cur[0],cur[1]))
        return out
    return merge(Hs),merge(Vs),O
def refine(a,x0,x1,y0,y1,w=16):
    g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),(0,0),1).astype(float)
    gx=np.abs(np.diff(g,axis=1)); gy=np.abs(np.diff(g,axis=0))
    def col(x): s=gx[y0+30:y1-30,max(0,x-w):x+w].mean(0); return max(0,x-w)+int(np.argmax(s))
    def row(y): s=gy[max(0,y-w):y+w,x0+30:x1-30].mean(1); return max(0,y-w)+int(np.argmax(s))
    return col(x0),col(x1),row(y0),row(y1)
def paper():
    out=np.empty((H,W,3),float); out[:]=BLUE; st=67
    for x in range(0,W,st): f=.20 if (x//st)%5==0 else .09; out[:,x:x+1]=out[:,x:x+1]*(1-f)+255*f
    for y in range(0,H,st): f=.20 if (y//st)%5==0 else .09; out[y:y+1,:]=out[y:y+1,:]*(1-f)+255*f
    return out
def compose(k,fa,strong,tint):
    out=paper(); t=cv2.GaussianBlur(tint,(0,0),1.5).astype(float)/255*.085
    out=out*(1-t[...,None])+255*t[...,None]
    al=np.clip(np.maximum(fa,strong.astype(float)/255*.96),0,1); out=out*(1-al[...,None])+INK*al[...,None]
    Image.fromarray(out.clip(0,255).astype(np.uint8)).save(f'b4/img/{k}-plan.webp',quality=86,method=6)
M={}
# ---------- escalier : silhouette du bois + barreaux ----------
a=load('escalier'); f=a.astype(float)/255; mx=f.max(-1); mn=f.min(-1); sat=(mx-mn)/(mx+1e-6)
oak=((sat>0.35)&(f[...,0]>f[...,1])&(f[...,1]>f[...,2])&(mx>0.45)).astype(np.uint8)
body=cv2.morphologyEx(oak,cv2.MORPH_OPEN,np.ones((23,5),np.uint8)); lab,n=ndi.label(body); sz=ndi.sum(body,lab,range(1,n+1)); body=(lab==1+int(np.argmax(sz))).astype(np.uint8)
body=ndi.binary_fill_holes(cv2.morphologyEx(body,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))).astype(np.uint8)*255
ys,xs=np.where(body>0); top=np.array([np.where(body[:,x]>0)[0].min() if body[:,x].any() else -1 for x in range(W)])
pl=[]; st=xs.min(); prev=top[st]
for x in range(xs.min()+1,xs.max()+1):
    if abs(int(top[x])-int(prev))>12: pl.append((st,x-1,int(np.median(top[st:x])))); st=x
    prev=top[x]
pl.append((st,xs.max(),int(np.median(top[st:xs.max()+1])))); pl=[p for p in pl if p[1]-p[0]>=8]
floor=int(ys.max()); x_first=pl[0][0]; x_land=pl[-1][0]; y_land=pl[-1][2]
M['escalier']=dict(risers=len(pl),floor=floor,land=y_land,x0=x_first,x1=x_land,xr=int(xs.max()),rise_px=(floor-y_land)/len(pl),go_px=(x_land-x_first)/(len(pl)-1))
e=edges(a); S=segs(e,thr=34,minlen=34,gap=6); strong=np.zeros((H,W),np.uint8)
for x1,y1,x2,y2 in S: cv2.line(strong,(x1,y1),(x2,y2),255,2,cv2.LINE_AA)
cs,_=cv2.findContours(body,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=cv2.contourArea); ap=cv2.approxPolyDP(c,2.0,True); thin=np.zeros((H,W),np.uint8); cv2.polylines(thin,[ap],True,255,1,cv2.LINE_AA)
pts=[(pl[0][0],floor)]
for i,(xa,xb,y) in enumerate(pl):
    pts.append((xa,y)); pts.append((pl[i+1][0] if i+1<len(pl) else xb,y))
cv2.polylines(strong,[np.array(pts,np.int32)],False,255,2,cv2.LINE_AA)
cv2.line(strong,(0,floor),(W,floor),255,2,cv2.LINE_AA)
for x in range(40,x_land,22): cv2.line(thin,(x,y_land),(min(x+12,x_land),y_land),255,2,cv2.LINE_AA)
compose('escalier',np.maximum(cv2.GaussianBlur(e,(0,0),.8).astype(float)/255*.26,thin.astype(float)/255*.55),strong,body)
# controle visuel du comptage
chk=Image.fromarray(a).copy(); d=ImageDraw.Draw(chk)
for i,(xa,xb,y) in enumerate(pl): d.line([(xa,y),(xb,y)],fill=(255,0,0),width=3); d.text(((xa+xb)//2-6,y-16),str(i+1),fill=(255,0,0))
d.line([(0,floor),(W,floor)],fill=(0,0,255),width=2); chk.crop((120,200,1340,893)).save('gen/_chk.jpg',quality=85)
# ---------- placard et bibliotheque : facade vue de face ----------
EST={'placard':(102,1260,73,796),'agencement':(81,1275,84,781)}
for k,(x0,x1,y0,y1) in EST.items():
    a=load(k); M[k]=dict(x0=x0,x1=x1,y0=y0,y1=y1,ratio=(x1-x0)/(y1-y0))
    e=edges(a); Hs,Vs,O=hv(segs(e,thr=30,minlen=40,gap=16)) if k=='placard' else hv(segs(e,thr=40,minlen=90,gap=5)); LMIN=44 if k=='placard' else 110; strong=np.zeros((H,W),np.uint8)
    for y,xa,xb in Hs:
        if y0-4<=y<=y1+4 and xa>=x0-6 and xb<=x1+6 and xb-xa>=LMIN: cv2.line(strong,(xa,y),(xb,y),255,2,cv2.LINE_AA)
    for x,ya,yb in Vs:
        if x0-4<=x<=x1+4 and ya>=y0-6 and yb<=y1+6 and yb-ya>=LMIN: cv2.line(strong,(x,ya),(x,yb),255,2,cv2.LINE_AA)
    cv2.rectangle(strong,(x0,y0),(x1,y1),255,2,cv2.LINE_AA); cv2.line(strong,(0,y1),(W,y1),255,2,cv2.LINE_AA)
    if k=='agencement':
        L=lambda xa,ya,xb,yb: cv2.line(strong,(xa,ya),(xb,yb),255,2,cv2.LINE_AA)
        for x in (461,488): L(x,y0,x,597 if x==461 else 645)
        for x in (859,891): L(x,y0,x,597 if x==891 else 645)
        L(110,y0,110,597); L(1256,y0,1256,597); L(x0,95,x1,95)
        for ya,yb in ((189,197),(296,307),(409,417),(503,511)):
            for y in (ya,yb):
                if ya<500: L(110,y,461,y)
                L(891,y,1256,y)
        for y in (189,197,296,307): L(488,y,859,y)
        L(488,645,859,645); L(x0,597,461,597); L(891,597,x1,597)
    tint=np.zeros((H,W),np.uint8); tint[y0:y1,x0:x1]=255
    fa=cv2.GaussianBlur(e,(0,0),.8).astype(float)/255*.24; fa[:y0-2]=0; fa[y1+3:]=0; fa[:,:x0-2]=0; fa[:,x1+3:]=0
    compose(k,fa,strong,tint)
M={k:{a:(float(b) if isinstance(b,(float,np.floating)) else int(b)) for a,b in v.items()} for k,v in M.items()}
json.dump(M,open('gen/measures.json','w'),indent=1); print(json.dumps(M))
s=Image.new('RGB',(670*3+20,447),'#222')
for i,k in enumerate(['escalier','placard','agencement']): s.paste(Image.open(f'b4/img/{k}-plan.webp').resize((670,447)),(i*680,0))
s.save('gen/_plan.jpg',quality=84)

a=np.asarray(Image.open('b4/img/agencement-bois.webp').convert('RGB')).astype(float); pl2=np.asarray(Image.open('b4/img/agencement-plan.webp').convert('RGB')).astype(float)
m=(pl2.min(-1)>200)[...,None]; o=np.where(m,np.array([255,0,60.]),a*.75+60); Image.fromarray(o.astype(np.uint8)).crop((40,40,1300,820)).resize((1008,624)).save('gen/_ovl.jpg',quality=80)

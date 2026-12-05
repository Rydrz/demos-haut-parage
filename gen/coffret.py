# Fabrique les images du coffret : boîte vide, devant de la boîte, et un calque par pot (emplacement x parfum),
# avec l'étiquette imprimée sur le papier vierge de la photo (même dessin que le premier écran).
import asyncio, base64, io, json, os, numpy as np, cv2
from PIL import Image
from playwright.async_api import async_playwright
ROOT='/home/claude/demos'; S=ROOT+'/gen/src/'; OUT=ROOT+'/b2/img/'; CROP=(12,8,1332,888)
geo=json.load(open(ROOT+'/gen/coffret_geo.json')); SL=geo['slots']; LIDT,WALL=geo['lidT'],geo['wall']
IDS=['fraise','abricot','mure','rhubarbe']
SRC={'fam':['fraise','abricot','mure'],'amr':['abricot','mure','rhubarbe'],'mrf':['mure','rhubarbe','fraise'],'rfa':['rhubarbe','fraise','abricot']}
PHI=[-0.09,0.05,0.12]          # trois pots posés à la main : pas tout à fait de face
TW,TH=2400,556
load=lambda n: np.asarray(Image.open(S+f'coffret-{n}.png').convert('RGB').crop(CROP)).astype(np.float32)

async def textures():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1440,'height':900}); await pg.goto('file://'+ROOT+'/b2/index.html'); await pg.wait_for_timeout(1800)
        tex=[await pg.evaluate(f'window.__pot.tex({i})') for i in range(4)]
        stamp=await pg.evaluate('''()=>{var c=document.createElement('canvas');c.width=1100;c.height=150;var x=c.getContext('2d');x.fillStyle='#241510';x.textAlign='center';x.textBaseline='alphabetic';
          x.font='500 21px "Bricolage"';var s='M A I S O N';x.fillText(s,550,34);x.font='condensed 800 104px "Bricolage"';x.fillText('Brévault',550,128);return c.toDataURL('image/png')}''')
        await b.close()
    dec=lambda u: np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA')).astype(np.float32)
    return [dec(t) for t in tex],dec(stamp)

def print_label(img,g,tex,phi):
    """multiplie l'encre de l'étiquette déroulée sur le papier de la photo, courbée comme le pot"""
    x0,x1=int(np.floor(g['cx']-g['Rr'])),int(np.ceil(g['cx']+g['Rr'])); y0,y1=int(g['t0']-4),int(g['b0']+g['bs']+4)
    xs=np.arange(x0,x1+1,dtype=np.float32); ys=np.arange(y0,y1+1,dtype=np.float32)
    u=np.clip((xs+.5-g['cx'])/g['Rr'],-.995,.995); th=np.arcsin(u); ct=np.cos(th)
    a=((th-phi)/(2*np.pi))%1.0; sx=((a+.5)%1.0)*TW
    top=g['t0']+g['ts']*ct; bot=g['b0']+g['bs']*ct
    X=np.tile(sx[None,:],(len(ys),1)).astype(np.float32)
    Y=((ys[:,None]+.5-top[None,:])/(bot-top)[None,:]*TH).astype(np.float32)
    t=cv2.remap(tex,X,Y,cv2.INTER_AREA if False else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    al=(t[...,3:4]/255.0)*0.93*np.clip(ct*2.6,0,1)[None,:,None]
    al[(Y<0)|(Y>TH)]=0
    reg=img[y0:y1+1,x0:x1+1]
    mult=reg*(t[...,:3]/255.0)
    img[y0:y1+1,x0:x1+1]=reg*(1-al)+mult*al
    return img

def slot_mask(s,shape):
    H,W=shape; m=np.zeros((H,W),np.float32)
    L,R=int(round(s['L']-6)),int(round(s['R']+6)); T=LIDT-6
    m[T:WALL+2,L:R+1]=1
    m=cv2.blur(m,(17,17))                 # bord doux de 8 px vers l'extérieur
    m[T+9:WALL+2,L+9:R-8]=1
    m[WALL+2:]=0
    return np.clip(m*1.0,0,1)

def save_rgba(rgb,alpha,path,q=80):
    a=np.clip(alpha*255,0,255).astype(np.uint8); im=Image.fromarray(np.dstack([np.clip(rgb,0,255).astype(np.uint8),a]),'RGBA')
    im.save(path,quality=q,method=6,alpha_quality=90)

async def main():
    tex,stamp=await textures()
    # les encres sont plus nettes si on réduit d'abord l'étiquette à l'échelle du pot (2400 px pour un tour -> ~740 px)
    E=load('vide'); H,W=E.shape[:2]
    # tampon « Maison Brévault » sur le devant de la boîte
    sw=330; sh=int(stamp.shape[0]*sw/stamp.shape[1]); st=cv2.resize(stamp,(sw,sh),interpolation=cv2.INTER_AREA)
    cxw=(SL[0]['L']+SL[2]['R'])/2; x0=int(cxw-sw/2); y0=WALL+38
    al=(st[...,3:4]/255.0)*0.78; reg=E[y0:y0+sh,x0:x0+sw]; E[y0:y0+sh,x0:x0+sw]=reg*(1-al)+reg*(st[...,:3]/255.0)*al
    Image.fromarray(np.clip(E,0,255).astype(np.uint8)).save(OUT+'coffret.webp',quality=76,method=6)
    Image.fromarray(np.clip(E,0,255).astype(np.uint8)).resize((880,587),Image.LANCZOS).save(OUT+'coffret-s.webp',quality=72,method=6)
    # devant de la boîte : tout ce qui est sous le bord avant
    a=np.zeros((H,W),np.float32); a[WALL+1:]=1; a[WALL]=.5
    save_rgba(E,a,OUT+'coffret-devant.webp',q=74)
    # un calque par pot
    photos={n:load(n) for n in SRC}
    for n,fl in SRC.items():
        for k,fid in enumerate(fl):
            img=photos[n].copy(); img=print_label(img,SL[k],tex[IDS.index(fid)],PHI[k])
            save_rgba(img,slot_mask(SL[k],(H,W)),OUT+f'coffret-{k}-{fid}.webp',q=80)
    for f in sorted(os.listdir(OUT)):
        if f.startswith('coffret'): print(f,os.path.getsize(OUT+f)//1024,'Ko')
asyncio.run(main())

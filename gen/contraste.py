# Mesure des contrastes (WCAG 2) : couleurs déclarées des boutons, et textes posés sur les photos (pire zone derrière chaque texte).
import asyncio, re, sys, numpy as np
from playwright.async_api import async_playwright
from PIL import Image
def lum(c):
    if isinstance(c,str): c=[int(c[i:i+2],16) for i in (1,3,5)]
    r=[(v/255/12.92 if v/255<=.03928 else ((v/255+.055)/1.055)**2.4) for v in c[:3]]; return .2126*r[0]+.7152*r[1]+.0722*r[2]
def cr(a,b): la,lb=lum(a),lum(b); return (max(la,lb)+.05)/(min(la,lb)+.05)
def show(name,fg,bg,need): r=cr(fg,bg); print(f'  {name:58s} {fg} sur {bg} : {r:5.2f}  {"OK" if r>=need else "INSUFFISANT (min "+str(need)+")"}'); return r>=need
ok=True
print('La Sarmoise — plaque de réservation, heure par heure')
S=[('8 h','#2F5B4A','#F4F7EC','#E3F1F4'),('11 h','#12303F','#E6F4FB','#C9E5F6'),('16 h','#3B2B0A','#FBEBB6','#F7DE8D'),('20 h','#FF9E5E','#2A1206','#2B3560'),('23 h','#F3EFD6','#0E1730','#0E1730'),('demain','#2A1830','#FFE9BF','#FFD98F')]
for n,acc,ink,bar in S:
    ok&=show(n+' : texte du bouton',ink,acc,4.5); ok&=show(n+' : bouton sur la barre',acc,bar,3)
h=open('/home/claude/demos/b4/index.html',encoding='utf-8').read(); v=dict(re.findall(r'--(\w+):(#[0-9A-Fa-f]{6})',h))
print('Atelier Ormeval —',{k:v[k] for k in ('ink','red','blue','dust','yellow') if k in v})
ok&=show('bouton : texte',v['ink'],'#FFFFFF',4.5); ok&=show('bouton survolé : texte','#FFFFFF',v['red'],4.5); ok&=show('trait de cote sur le bouton',v['red'],'#FFFFFF',3)
ok&=show('bouton blanc sur le fond bleu','#FFFFFF',v['blue'],3); ok&=show('barre fixe : « Devis »','#FFFFFF',v['red'],4.5); ok&=show('barre fixe : téléphone',v['ink'],v['dust'],4.5)
print('Maison Brévault — couleurs déclarées')
for n,f,b,need in [('bouton cuivre : texte','#FFF6E6','#9A4A1C',4.5),('bouton cuivre survolé','#FFF6E6','#7C3A14',4.5),('bouton sur le carton','#9A4A1C','#FFF6E6',3),('texte courant','#241510','#FFF6E6',4.5),('texte secondaire (stock, note des labels)','#665242','#FFF6E6',4.5),
  ('chiffres et dates cuivre (grands)','#9A4A1C','#FFF6E6',3),('coffret : bouton crème','#241510','#FFF6E6',4.5),('coffret : texte sur brun','#FFF6E6','#241510',4.5),
  ('pied fraise','#FFF4E6','#D62440',4.5),('pied abricot','#3A1C00','#FFB534',4.5),('pied mûre','#F6ECFF','#3F1A5C',4.5),('pied rhubarbe','#1E3A17','#CFE8B0',4.5),('bandeau de démonstration','#f3ece2','#14100e',4.5)]:
    ok&=show(n,f,b,need)
async def photo():
    global ok
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        for (w,h) in [(1440,900),(1024,700),(1920,1080)]:
            ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto('file:///home/claude/demos/b2/index.html'); await pg.wait_for_timeout(1500)
            for i,n in enumerate(['fraise','abricot','mûre','rhubarbe']):
                await pg.click(f'.fl:nth-child({i+1})'); await pg.wait_for_timeout(700)
                sel={'« Confiture de »':'.info h1','nom du fruit (grand)':'#nom','phrase':'#txt','65 % de fruits':'.info .meta','lieu':'#lieu','menu':'.nav a:nth-child(1)','parfums':'.fl:nth-child(2) span','marque':'.brand'}
                boxes=await pg.evaluate("(s)=>Object.fromEntries(Object.entries(s).map(([k,q])=>{var r=document.querySelector(q).getBoundingClientRect();return [k,[r.left,r.top,r.right,r.bottom]]}))",sel)
                await pg.add_style_tag(content='.info *,.nav a,.fl,.brand,.brand small{color:transparent!important;text-shadow:none!important}.lieu::before{background:transparent!important}'); await pg.wait_for_timeout(120)
                await pg.screenshot(path='/tmp/v/ct.png'); im=np.asarray(Image.open('/tmp/v/ct.png').convert('RGB')).astype(float)/255
                await pg.evaluate("document.head.lastElementChild.remove()")
                lin=np.where(im<=.03928,im/12.92,((im+.055)/1.055)**2.4); L=.2126*lin[...,0]+.7152*lin[...,1]+.0722*lin[...,2]
                line=[]
                for k,(x0,y0,x1,y1) in boxes.items():
                    z=L[int(y0):int(y1)+1,int(x0):int(x1)+1]; worst=float(np.percentile(z,97)); r=1.05/(worst+.05); need=3 if k in('nom du fruit (grand)','marque') else 4.5
                    if r<need: ok=False
                    line.append(f'{k} {r:.1f}'+('' if r>=need else ' !'))
                print(f'  {w}px {n:9s}: '+' | '.join(line))
            await ctx.close()
        await b.close()
print('Maison Brévault — texte blanc sur les photos (contraste dans la zone la plus claire derrière le texte)')
asyncio.run(photo())
print('TOUT PASSE' if ok else 'A CORRIGER')

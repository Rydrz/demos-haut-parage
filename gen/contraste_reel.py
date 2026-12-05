# Contraste réel de chaque texte visible : couleur du texte contre les pixels vraiment rendus derrière lui (photo, dégradé, aplat).
# python3 gen/contraste_reel.py <dossier ou url> [--js "code avant mesure"] [--sizes 1440x900,390x844] [--tout]
import asyncio, sys, numpy as np, io
from playwright.async_api import async_playwright
from PIL import Image
a=sys.argv[1:]; src=a[0]; url=src if src.startswith(('http','file')) else f'file:///home/claude/demos/{src}/index.html'
js=a[a.index('--js')+1] if '--js' in a else None
sizes=a[a.index('--sizes')+1] if '--sizes' in a else '1440x900,390x844'; tout='--tout' in a
COLLECT="""()=>{var out=[],vw=innerWidth,vh=innerHeight;
 document.querySelectorAll('body *').forEach(function(e){
  if(e.closest('dialog:not([open]),svg,canvas,script,style'))return;
  var t='';e.childNodes.forEach(function(n){if(n.nodeType===3)t+=n.nodeValue});t=t.replace(/\\s+/g,' ').trim();if(t.length<1)return;
  var cs=getComputedStyle(e);if(cs.visibility!=='visible'||cs.display==='none'||+cs.opacity===0)return;
  var op=1,p=e;while(p&&p.nodeType===1){op*=+getComputedStyle(p).opacity;p=p.parentElement}if(op<.05)return;
  var r=document.createRange(),rects=[];e.childNodes.forEach(function(n){if(n.nodeType===3&&n.nodeValue.trim()){r.selectNodeContents(n);[].forEach.call(r.getClientRects(),function(b){rects.push(b)})}});
  rects=rects.filter(function(b){return b.width>2&&b.height>2&&b.bottom>0&&b.top<vh&&b.right>0&&b.left<vw});if(!rects.length)return;
  function libre(b){return [.12,.5,.88].every(function(k){var x=Math.min(vw-1,Math.max(0,b.left+b.width*k)),y=Math.min(vh-1,Math.max(0,b.top+b.height/2)),el=document.elementFromPoint(x,y);return !el||el===e||e.contains(el)||el.contains(e)})}
  rects=rects.filter(libre);if(!rects.length)return;   /* recouvert par autre chose (barre fixe, panneau) */
  out.push({sel:e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/).slice(0,2).join('.'):''),txt:t.slice(0,38),color:cs.color,op:op,fs:parseFloat(cs.fontSize),fw:parseInt(cs.fontWeight)||400,deco:!!e.closest('[aria-hidden=true]'),dis:!!e.closest(':disabled,[aria-disabled=true]'),
   rects:rects.map(function(b){var hh=b.height;return [Math.max(0,b.left),Math.max(0,b.top+hh*.2),Math.min(vw,b.right),Math.min(vh,b.bottom-hh*.16)]})})});
 return out}"""
def lin(v): v=np.asarray(v,float)/255; return np.where(v<=.03928,v/12.92,((v+.055)/1.055)**2.4)
def L(rgb): l=lin(rgb); return .2126*l[...,0]+.7152*l[...,1]+.0722*l[...,2]
async def main():
    bad=0; seen=set()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        for s in sizes.split(','):
            w,h=map(int,s.split('x')); m=w<800
            ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=m,has_touch=m,reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto(url); await pg.wait_for_timeout(1800)
            if js: await pg.evaluate(js); await pg.wait_for_timeout(900)
            await pg.add_style_tag(content='html{scroll-behavior:auto!important}')
            H=await pg.evaluate('document.documentElement.scrollHeight'); n=0
            for y in range(0,max(1,H-h+1)+h,h-80):
                await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(350)
                els=await pg.evaluate(COLLECT)
                st=await pg.add_style_tag(content='*{color:transparent!important;text-shadow:none!important;-webkit-text-fill-color:transparent!important;caret-color:transparent!important}::placeholder{color:transparent!important}')
                await pg.wait_for_timeout(60); im=np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB')).astype(float)
                await st.evaluate('e=>e.remove()')
                for e in els:
                    c=[float(x) for x in e['color'][e['color'].index('(')+1:-1].replace('/',',').split(',')]; al=(c[3] if len(c)>3 else 1)*e['op']
                    px=np.concatenate([im[int(r[1]):int(r[3])+1,int(r[0]):int(r[2])+1].reshape(-1,3) for r in e['rects']]) if e['rects'] else None
                    if px is None or len(px)<4: continue
                    med=np.median(px,axis=0); fg=np.array(c[:3])*al+med*(1-al); lf=float(L(fg)); lb=L(px)
                    worst=float(np.percentile(lb,95)) if lf>float(np.median(lb)) else float(np.percentile(lb,8))
                    r=(max(lf,worst)+.05)/(min(lf,worst)+.05); big=e['fs']>=24 or (e['fs']>=18.66 and e['fw']>=700); need=3 if big else 4.5; n+=1
                    key=(w,e['sel'],e['txt'])
                    if (r<need or tout) and key not in seen and not e['dis']:
                        seen.add(key)
                        if r<need and not e['deco']: bad+=1
                        print(f"  {w}px {'DÉCOR ' if e['deco'] else ''}{r:4.1f} (min {need}) {e['sel'][:40]:40s} « {e['txt']} » {e['fs']:.0f}px/{e['fw']}")
            print(f'{src} {w}px : {n} textes mesurés'); await ctx.close()
        await b.close()
    print('AUCUN TEXTE SOUS LE SEUIL' if not bad else f'{bad} TEXTE(S) SOUS LE SEUIL')
asyncio.run(main())

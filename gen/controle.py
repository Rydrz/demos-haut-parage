# Contrôles d'une page servie en HTTP : parcours au clavier, liens, requêtes vers d'autres sites, identifiants en double,
# mouvement réduit, et ce qu'un lecteur d'écran reçoit (arbre d'accessibilité du premier écran).
# python3 gen/controle.py <url> [--arbre]
import asyncio, sys, re
from urllib.parse import urlparse
from playwright.async_api import async_playwright
URL=sys.argv[1]; ARBRE='--arbre' in sys.argv; host=urlparse(URL).netloc
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); reqs=[]; errs=[]
        pg.on('request',lambda r: reqs.append(r.url)); pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.on('requestfailed',lambda r: errs.append('ECHEC '+r.url))
        await pg.goto(URL); await pg.wait_for_timeout(2500)
        H=await pg.evaluate('document.documentElement.scrollHeight')
        for y in range(0,H,700): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(150)
        await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(300)
        tiers=sorted({urlparse(u).netloc for u in reqs if urlparse(u).netloc and urlparse(u).netloc!=host})
        print('requêtes :',len(reqs),'| vers d’autres sites :',tiers or 'aucune','| erreurs :',errs[:3] or 'aucune')
        info=await pg.evaluate("""()=>{var ids={},dup=[];document.querySelectorAll('[id]').forEach(e=>{ids[e.id]=(ids[e.id]||0)+1});for(var k in ids)if(ids[k]>1)dup.push(k);
          var bad=[],ext=[];document.querySelectorAll('a[href]').forEach(a=>{var h=a.getAttribute('href');if(h.startsWith('#')){if(h.length>1&&!document.getElementById(h.slice(1)))bad.push(h)}else ext.push(h)});
          var imgs=[...document.querySelectorAll('img')].filter(i=>!i.hasAttribute('alt')).length;
          var hs=[...document.querySelectorAll('h1,h2,h3')].filter(h=>!h.closest('dialog')).map(h=>h.tagName+' '+h.innerText.replace(/\\s+/g,' ').slice(0,34));
          var noms=[...document.querySelectorAll('button,a[href],input,select,textarea,[role=slider],[role=button]')].filter(e=>!e.closest('dialog')&&!(e.innerText||'').trim()&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')&&!e.labels?.length&&!e.getAttribute('title')).map(e=>e.outerHTML.slice(0,70));
          return {dup:dup,ancresCassees:bad,liens:[...new Set(ext)],imgSansAlt:imgs,titres:hs,sansNom:noms,lang:document.documentElement.lang,title:document.title}}""")
        print('langue',info['lang'],'| titre «',info['title'],'»'); print('identifiants en double :',info['dup'] or 'aucun','| ancres cassées :',info['ancresCassees'] or 'aucune','| images sans texte de remplacement :',info['imgSansAlt'],'| commandes sans nom :',info['sansNom'] or 'aucune')
        print('liens sortants :',info['liens']); print('titres :',' › '.join(info['titres']))
        # parcours au clavier
        seq=[]; invis=[]; nofocus=[]
        for i in range(70):
            await pg.keyboard.press('Tab'); await pg.wait_for_timeout(60)
            d=await pg.evaluate("""()=>{var e=document.activeElement;if(!e||e===document.body)return null;var r=e.getBoundingClientRect(),cs=getComputedStyle(e);
              var vis=r.width>0&&r.height>0&&cs.visibility==='visible'&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth;
              var ring=(cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>=2)||cs.boxShadow!=='none';
              return {n:(e.getAttribute('aria-label')||e.innerText||e.getAttribute('placeholder')||e.id||e.tagName).replace(/\\s+/g,' ').trim().slice(0,30),tag:e.tagName.toLowerCase()+(e.id?'#'+e.id:''),vis:vis,ring:ring}}""")
            if d is None: break
            if seq and d['tag']+d['n']==seq[0]: break
            seq.append(d['tag']+d['n'])
            if not d['vis']: invis.append(d['tag']+' «'+d['n']+'»')
            if not d['ring']: nofocus.append(d['tag']+' «'+d['n']+'»')
        print(f'clavier : {len(seq)} arrêts | hors écran ou cachés : {invis or "aucun"} | sans repère visible : {nofocus or "aucun"}')
        print('   ordre :',' → '.join(s.split('#')[-1][:22] if '#' in s else s[:22] for s in seq[:16]),'…')
        if ARBRE:
            snap=await pg.locator('body').aria_snapshot(); lines=[l for l in snap.split('\n')]
            print('--- arbre d’accessibilité (début) ---'); print('\n'.join(lines[:60]))
        await ctx.close()
        ctx=await b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto(URL); await pg.wait_for_timeout(2000)
        an=await pg.evaluate("document.getAnimations().filter(a=>a.playState==='running'&&(a.effect.getComputedTiming().duration>50)).map(a=>(a.animationName||a.transitionProperty||'?')+':'+Math.round(a.effect.getComputedTiming().duration))")
        print('mouvement réduit : animations encore en cours :',an or 'aucune')
        await b.close()
asyncio.run(main())

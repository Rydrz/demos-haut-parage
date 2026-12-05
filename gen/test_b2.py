# Essais de la page Maison Brévault : largeurs, débordements, parfums, rotation, panier, coffret, clavier, mouvement réduit.
import asyncio, json, sys
from playwright.async_api import async_playwright
URL=sys.argv[1] if len(sys.argv)>1 else 'file:///home/claude/demos/b2/index.html'
async def main():
    ok=True
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        for (w,h) in [(320,640),(360,740),(390,844),(768,1024),(1024,700),(1100,800),(1440,900),(1920,1080)]:
            m=w<800
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m)
            pg=await ctx.new_page(); errs=[]
            pg.on('console',lambda m_: errs.append(m_.text) if m_.type in('error','warning') and 'preload' not in m_.text else None); pg.on('pageerror',lambda e: errs.append('ERR '+str(e)))
            pg.on('requestfailed',lambda r: errs.append('ECHEC '+r.url))
            await pg.goto(URL); await pg.wait_for_timeout(2200)
            r=await pg.evaluate("""()=>{var d=document.documentElement,o=[];document.querySelectorAll('body *').forEach(e=>{var b=e.getBoundingClientRect();if(b.width>0&&b.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.scene,.back,.box,.drawer,.foot .big,.toast'))o.push(e.tagName+'.'+e.className+' '+Math.round(b.right))});
              var add=document.querySelector('#add').getBoundingClientRect();
              return {sw:d.scrollWidth,iw:innerWidth,hors:o.slice(0,5),addBas:Math.round(add.bottom),vh:innerHeight,h1:document.querySelector('h1').innerText.replace(/\\n/g,' ')}}""")
            vis=r['addBas']<=r['vh']
            if r['sw']>r['iw'] or errs or not vis: ok=False
            print(w,'x',h,'| largeur page',r['sw'],'/',r['iw'],'| débordent',r['hors'],'| bouton visible sans défiler',vis,'(bas à',r['addBas'],')','| erreurs',errs[:3])
            await ctx.close()
        # parcours complet sur ordinateur
        ctx=await b.new_context(viewport={'width':1440,'height':900}); pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e: errs.append('ERR '+str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(2200)
        res={}
        for i,n in enumerate(['Fraise','Abricot','Mûre','Rhubarbe']):
            await pg.click(f'.fl:nth-child({i+1})'); await pg.wait_for_timeout(1300)
            res[n]=await pg.evaluate("()=>({h1:document.querySelector('h1').innerText.replace(/\\n/g,' '),prix:document.querySelector('#prix').innerText,ship:document.querySelector('#ship').innerText,out:document.querySelector('#buy').classList.contains('out'),alt:document.querySelector('.ph.on').alt.slice(0,40),lab:document.querySelector('#lab').classList.contains('on'),pied:getComputedStyle(document.querySelector('.foot')).backgroundColor})")
        print(json.dumps(res,ensure_ascii=False,indent=0))
        # mûre épuisée : formulaire
        await pg.click('.fl:nth-child(3)'); await pg.wait_for_timeout(900)
        await pg.fill('#mail','essai@exemple.fr'); await pg.click('#notify button'); await pg.wait_for_timeout(200)
        print('mûre, après « Me prévenir » :',await pg.inner_text('#ship'),'| champ vidé :',(await pg.input_value('#mail'))=='')
        # rotation : bouton, clavier
        await pg.click('.fl:nth-child(1)'); await pg.wait_for_timeout(1300)
        await pg.click('#turn'); await pg.wait_for_timeout(1500)
        print('bouton :',await pg.inner_text('#turnT'),'| curseur :',await pg.get_attribute('#grab','aria-valuenow'),await pg.get_attribute('#grab','aria-valuetext'))
        await pg.focus('#grab'); await pg.keyboard.press('ArrowRight'); await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(1200)
        print('deux flèches :',await pg.get_attribute('#grab','aria-valuenow'),await pg.get_attribute('#grab','aria-valuetext'))
        await pg.keyboard.press('Home'); await pg.wait_for_timeout(1500)
        print('touche Début :',await pg.get_attribute('#grab','aria-valuenow'),await pg.get_attribute('#grab','aria-valuetext'),'|',await pg.inner_text('#turnT'))
        # glisser à la souris
        bx=await (await pg.query_selector('#grab')).bounding_box(); await pg.mouse.move(bx['x']+bx['width']/2,bx['y']+bx['height']/2); await pg.mouse.down(); await pg.mouse.move(bx['x']+bx['width']/2+120,bx['y']+bx['height']/2,steps=6); await pg.mouse.up(); await pg.wait_for_timeout(300)
        print('glissé de 120 px :',await pg.get_attribute('#grab','aria-valuenow'))
        await pg.keyboard.press('Home'); await pg.wait_for_timeout(1200)
        # panier
        await pg.click('#add'); await pg.click('#add'); await pg.wait_for_timeout(200)
        print('panier :',await pg.inner_text('#cartBtn'),'| message :',await pg.inner_text('#toast'))
        await pg.click('#cartBtn'); await pg.wait_for_timeout(500)
        print('tiroir :',(await pg.inner_text('#cartList')).replace('\n',' '),'| total',await pg.inner_text('#cartTot'),'|',await pg.inner_text('#orderNote'),'| focus sur',await pg.evaluate('document.activeElement.id'))
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(500)
        print('après Échap : focus sur',await pg.evaluate('document.activeElement.id'),'| tiroir caché',await pg.evaluate("getComputedStyle(document.querySelector('#drawer')).visibility"))
        # calendrier : épuisée, me prévenir
        await pg.click('.st.no'); await pg.wait_for_timeout(1500)
        print('calendrier → mûre :',await pg.inner_text('h1'),'| focus sur',await pg.evaluate('document.activeElement.id'),'| défilement',await pg.evaluate('scrollY'))
        # coffret
        await pg.evaluate("document.querySelector('#coffret').scrollIntoView()")
        await pg.click('#pick button:nth-child(1)'); await pg.click('#pick button:nth-child(2)'); await pg.wait_for_timeout(300)
        print('coffret 2 pots :',await pg.inner_text('#boxAdd'),'| mûre désactivée :',await pg.is_disabled('#pick button:nth-child(3)'))
        await pg.click('#pick button:nth-child(4)'); await pg.wait_for_timeout(900)
        print('coffret 3 pots :',await pg.inner_text('#boxAdd'),'| images',await pg.evaluate("[].map.call(document.querySelectorAll('.bj'),j=>j.getAttribute('src')+(j.classList.contains('in')?'':' (caché)')+' '+j.naturalWidth)"))
        await pg.click('.slot:nth-of-type(2)'); await pg.wait_for_timeout(400)
        print('retrait du pot 2 :',await pg.inner_text('#boxAdd'),'|',await pg.get_attribute('.slot:nth-of-type(2)','aria-label'))
        await pg.click('#pick button:nth-child(1)'); await pg.click('#boxAdd'); await pg.wait_for_timeout(300)
        print('coffret ajouté :',await pg.inner_text('#cartBtn'),'|',await pg.inner_text('#toast'))
        print('erreurs de script :',errs)
        await ctx.close()
        # mouvement réduit
        ctx=await b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto(URL); await pg.wait_for_timeout(1500)
        print('mouvement réduit : animation',await pg.evaluate("getComputedStyle(document.querySelector('#scene')).animationName"),'| classe live',await pg.evaluate("document.querySelector('#scene').classList.contains('live')"),'| angle',await pg.evaluate('window.__pot.phi()'))
        await ctx.close(); await b.close()
    print('LARGEURS OK' if ok else 'A REVOIR')
asyncio.run(main())

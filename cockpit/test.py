import asyncio, json
from playwright.async_api import async_playwright
SAMPLE={'idees':[
 {'id':'i1','title':'Le produit dans son paysage','metier':'Vente','etat':'testee','quoi':'Le pot est photographié là où pousse le fruit ; changer de parfum change de paysage.','inspiration':'Demande de Corentin du 02/12/2026 : un champ de fraisiers, un chemin de mûres.','raisonnement':'On voit d’où vient le produit avant de lire un mot : l’authentique vend mieux qu’un aplat de couleur.','essai':'https://claude.ai/artifact/FabZwCmMcyxsUo8JjM394f','poids':'Photo de 170 Ko sur ordinateur, 60 Ko sur téléphone.','controle':'Contrôle : objectif, téléphone, poids et contrastes passés.','updated':'2026-12-02'},
 {'id':'i2','title':'Le tampon rond qui reste à l’écran','metier':'Tous','etat':'reperee','quoi':'Un tampon rond fixe porte l’action principale.','inspiration':'Vu sur le site de Maison Dandoy le 01/12/2026.','source':'https://maisondandoy.com','raisonnement':'L’action reste visible sans barre fixe.','updated':'2026-12-01'},
 {'id':'i3','title':'Le reçu qui s’imprime','metier':'Vente','etat':'imaginee','quoi':'Le panier est un ticket de caisse qui s’allonge.','inspiration':'Imaginée à l’atelier.','raisonnement':'Le total reste lisible.','updated':'2026-12-02'},
 {'id':'i4','title':'La ligne du temps d’une journée','metier':'Hébergement','etat':'prise','prisePar':'La Sarmoise','quoi':'On avance de côté, heure par heure.','inspiration':'Conçue pour La Sarmoise.','raisonnement':'On se projette dans le séjour.','avis':'oui','avisTexte':'Très bien.','avisDate':'2026-12-01','updated':'2026-12-01'}]}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        for (w,h) in [(1440,1000),(390,844)]:
            ctx=await b.new_context(viewport={'width':w,'height':h}); pg=await ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e: errs.append('ERR '+str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'fonts.g' not in m.text and 'net::' not in m.text else None)
            await pg.add_init_script("try{if(!localStorage.getItem('seed')){var d=JSON.parse(localStorage.getItem('cockpit-sites')||'null')||{};localStorage.setItem('cockpit-sites',JSON.stringify(Object.assign(d,%s)));localStorage.setItem('seed','1')}}catch(e){}"%json.dumps(SAMPLE))
            await pg.goto('file:///home/claude/demos/cockpit/index.html#idees'); await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'/tmp/v/ck-{w}.png',full_page=True)
            if w==1440:
                print('onglets :',await pg.evaluate("[...document.querySelectorAll('#tabs a')].map(a=>a.textContent+(a.classList.contains('on')?'*':'')).join(' | ')"))
                print('indicateurs :',(await pg.inner_text('#ideaKpis')).replace('\n',' / '))
                await pg.check('input[data-avis="i1"][value="oui"]'); await pg.wait_for_timeout(300)
                print('après « Je valide » :',await pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('cockpit-sites')).idees.find(i=>i.id==='i1'),['etat','avis','avisDate'])"),'| message :',await pg.inner_text('#toast'))
                await pg.fill('textarea[data-avistxt="i1"]','Le paysage donne envie. À garder.'); await pg.keyboard.press('Tab'); await pg.wait_for_timeout(300)
                print('après le texte :',await pg.evaluate("JSON.parse(localStorage.getItem('cockpit-sites')).idees.find(i=>i.id==='i1').avisTexte"))
                await pg.check('input[data-avis="i2"][value="non"]'); await pg.wait_for_timeout(300)
                print('refus de i2 :',await pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('cockpit-sites')).idees.find(i=>i.id==='i2'),['etat','etatAvant','avis'])"))
                await pg.uncheck('input[data-avis="i2"][value="non"]'); await pg.wait_for_timeout(300)
                print('refus retiré :',await pg.evaluate("JSON.stringify(JSON.parse(localStorage.getItem('cockpit-sites')).idees.find(i=>i.id==='i2'),['etat','avis'])"))
                await pg.select_option('#f_ietat','a_juger'); await pg.wait_for_timeout(200); print('filtre « à juger » :',await pg.evaluate("document.querySelectorAll('#ideaList .idea').length"),'idée(s)')
                await pg.goto('file:///home/claude/demos/cockpit/index.html#cockpit'); await pg.wait_for_timeout(600)
                print('accueil du cockpit, à faire :',(await pg.inner_text('#todo'))[:160].replace('\n',' / '))
                for v in ['prospects','agents','connaissance','systeme','finances']:
                    await pg.goto(f'file:///home/claude/demos/cockpit/index.html#{v}'); await pg.wait_for_timeout(250)
            print(w,'erreurs :',errs or 'aucune'); await ctx.close()
        await b.close()
asyncio.run(main())

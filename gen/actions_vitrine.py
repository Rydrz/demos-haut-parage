# Captures « en action » des quatre démonstrations, pour le cadre du premier écran de la vitrine.
# Sortie : gen/vitrine/action-<slug>.webp (880 x 704), une par démonstration.
import asyncio, os
from playwright.async_api import async_playwright
from PIL import Image
B='http://127.0.0.1:8765/'; W,H=1250,1000; OUT='/home/claude/demos/gen/vitrine'; os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--lang=fr-FR"],env={**os.environ,'LANG':'fr_FR.UTF-8','LANGUAGE':'fr'})
        ctx=await b.new_context(viewport={'width':W,'height':H},reduced_motion='reduce',locale='fr-FR')
        pg=await ctx.new_page()
        # 1. La Sarmoise : 20 h, disponibilités ouvertes
        await pg.goto(B+'la-sarmoise/'); await pg.wait_for_timeout(1200)
        await pg.evaluate("document.querySelectorAll('#line button')[3].click()"); await pg.wait_for_timeout(900)
        await pg.click('.go'); await pg.wait_for_timeout(700)
        await pg.screenshot(path='/tmp/v/act/la-sarmoise.png')
        print('dates Sarmoise :',await pg.evaluate("document.querySelector('#when').textContent"))
        # 2. Maison Brévault : coffret rempli
        await pg.goto(B+'maison-brevault/'); await pg.wait_for_timeout(1500)
        await pg.evaluate("document.querySelector('#coffret').scrollIntoView()"); await pg.wait_for_timeout(600)
        btns=await pg.query_selector_all('#pick button')
        for i in [0,1,3]: await btns[i].click(); await pg.wait_for_timeout(500)
        inp=await pg.query_selector('#coffret input[type=text], #coffret textarea')
        if inp: await inp.fill('Bon anniversaire, Mamie.')
        await pg.wait_for_timeout(600)
        await pg.evaluate("window.scrollTo(0,document.querySelector('#box').getBoundingClientRect().top+scrollY-170)"); await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/v/act/maison-brevault.png')
        # 3. Cap Clair : trois réponses, puis un créneau choisi
        await pg.goto(B+'cap-clair/'); await pg.wait_for_timeout(1200)
        for k in range(3):
            o=await pg.query_selector_all('#opts button'); await o[1].click(); await pg.wait_for_timeout(700)
        await pg.evaluate("document.querySelector('#creneau').scrollIntoView()"); await pg.wait_for_timeout(500)
        free=await pg.query_selector_all('.day button:not(:disabled)')
        await free[4].click(); await pg.wait_for_timeout(400)
        f=await pg.query_selector_all('#book input'); await f[0].fill('Camille'); await f[1].fill('camille@courriel.example'); await pg.evaluate("document.activeElement.blur()")
        await pg.evaluate("window.scrollTo(0,document.querySelector('#creneau').getBoundingClientRect().top+scrollY-40)"); await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/v/act/cap-clair.png')
        # 4. Atelier Ormeval : curseur du plan à la pose
        await pg.goto(B+'atelier-ormeval/'); await pg.wait_for_timeout(1200)
        await pg.evaluate("(()=>{const r=document.querySelector('#rng');r.value=52;r.dispatchEvent(new Event('input',{bubbles:true}));const s=r.closest('section')||r.parentElement;window.scrollTo(0,s.getBoundingClientRect().top+scrollY-10)})()"); await pg.wait_for_timeout(800)
        await pg.screenshot(path='/tmp/v/act/atelier-ormeval.png')
        await b.close()
    tot=0
    for s in ['la-sarmoise','maison-brevault','cap-clair','atelier-ormeval']:
        im=Image.open(f'/tmp/v/act/{s}.png').convert('RGB').resize((880,704),Image.LANCZOS)
        f=f'{OUT}/action-{s}.webp'; im.save(f,'WEBP',quality=74,method=6); n=os.path.getsize(f); tot+=n; print(s,round(n/1024),'Ko')
    print('total',round(tot/1024),'Ko')
asyncio.run(main())

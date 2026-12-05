import asyncio, base64, sys, json, io
from playwright.async_api import async_playwright
from PIL import Image
RH=sys.argv[2] if len(sys.argv)>2 else "#9a8f33"
FL=[{"id":"fraise","name":"Fraise","jam":"#7d0518","band":"#e8334f","back":"Fraises de plein champ 65 %, sucre de canne, jus de citron.","lot":"0412"},
{"id":"abricot","name":"Abricot","jam":"#d05a00","band":"#f59e1b","back":"Abricots mûrs 65 %, sucre de canne, jus de citron.","lot":"0718"},
{"id":"mure","name":"Mûre","jam":"#1c0828","band":"#5a2a7a","back":"Mûres sauvages 65 %, sucre de canne, jus de citron.","lot":"0903"},
{"id":"rhubarbe","name":"Rhubarbe","jam":RH,"band":"#8fbf63","back":"Rhubarbe du jardin 65 %, sucre de canne, jus de citron.","lot":"0527"}]
def img(d): return Image.open(io.BytesIO(base64.b64decode(d.split(',')[1])))
async def main(mode):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={"width":1400,"height":800}); pg.on("pageerror",lambda e:print("ERR",e))
        await pg.goto("http://localhost:8765/render/jar2.html"); await pg.wait_for_function("window.__done===true",timeout=90000)
        if mode=='test':
            cols=["#8f8a2b","#a8963a","#b9a24d","#a67f2e"]; sheet=Image.new('RGB',(4*400+1400,600),'#CFE8B0')
            for i,c in enumerate(cols):
                f=dict(FL[3]); f["jam"]=c; f["name"]="Rhubarbe"; im=img(await pg.evaluate("([f,r])=>window.renderJar(f,r)",[f,0])).resize((400,500)); sheet.paste(im,(i*400,50),im)
            comp=Image.new('RGBA',(1400,600),(36,21,16,255))
            comp.alpha_composite(img(await pg.evaluate("()=>window.renderBox('back',0,null)")))
            for s,fi in ((0,0),(1,3),(2,1)): comp.alpha_composite(img(await pg.evaluate("([s,f])=>window.renderBox('jar',s,f)",[s,FL[fi]])))
            comp.alpha_composite(img(await pg.evaluate("()=>window.renderBox('front',0,null)")))
            sheet.paste(comp.convert('RGB'),(1600,0)); sheet.resize((1500,300)).save('gen/_jar2.jpg',quality=85)
        else:
            f=FL[3]
            for r in range(12): img(await pg.evaluate("([f,r])=>window.renderJar(f,r)",[f,r*30])).save(f"b2/img/rhubarbe-{r:02d}.webp","WEBP",quality=82,method=6)
            img(await pg.evaluate("()=>window.renderBox('back',0,null)")).save("b2/img/box-back.webp","WEBP",quality=84,method=6)
            img(await pg.evaluate("()=>window.renderBox('front',0,null)")).save("b2/img/box-front.webp","WEBP",quality=84,method=6)
            for s in range(3):
                for f in FL: img(await pg.evaluate("([s,f])=>window.renderBox('jar',s,f)",[s,f])).save(f"b2/img/box-{s}-{f['id']}.webp","WEBP",quality=82,method=6)
        await b.close()
asyncio.run(main(sys.argv[1]))

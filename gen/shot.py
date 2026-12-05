# Captures d'une page locale avec Chrome : python3 gen/shot.py <fichier.html> <prefixe> [--js "code"] [--sizes 1440x900,390x844] [--full]
import asyncio, sys, pathlib
from playwright.async_api import async_playwright
async def main():
    a=sys.argv[1:]; f=pathlib.Path(a[0]).resolve().as_uri() if not a[0].startswith('http') else a[0]; pre=a[1]
    js=a[a.index('--js')+1] if '--js' in a else None
    sizes=a[a.index('--sizes')+1] if '--sizes' in a else '1440x900,390x844'
    full='--full' in a; wait=float(a[a.index('--wait')+1]) if '--wait' in a else 1.6
    rm='--rm' in a
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        for s in sizes.split(','):
            w,h=map(int,s.split('x'))
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<800 else 1,reduced_motion='reduce' if rm else 'no-preference',is_mobile=w<800,has_touch=w<800)
            pg=await ctx.new_page(); errs=[]
            pg.on('console',lambda m: errs.append(m.text) if m.type in('error','warning') else None); pg.on('pageerror',lambda e: errs.append('ERR '+str(e)))
            pg.on('requestfailed',lambda r: errs.append('ECHEC '+r.url))
            await pg.goto(f); await pg.wait_for_timeout(int(wait*1000))
            if js: await pg.evaluate(js); await pg.wait_for_timeout(900)
            out=f'{pre}-{w}.png'; await pg.screenshot(path=out,full_page=full)
            print(out, 'erreurs:',errs[:6])
            await ctx.close()
        await b.close()
asyncio.run(main())

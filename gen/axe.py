# Audit d'accessibilité automatique (axe-core) sur les démonstrations, ordinateur et téléphone.
import asyncio, sys, json
from playwright.async_api import async_playwright
AXE=open('/home/claude/demos/node_modules/axe-core/axe.min.js',encoding='utf-8').read()
PAGES=sys.argv[1:] or ['b1','b2','b3','b4']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox","--allow-file-access-from-files"])
        for d in PAGES:
            url=d if d.startswith('http') or d.startswith('file') else f'file:///home/claude/demos/{d}/index.html'
            for (w,h,m) in [(1440,900,False),(390,844,True)]:
                ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=m,has_touch=m,reduced_motion='reduce'); pg=await ctx.new_page(); await pg.goto(url); await pg.wait_for_timeout(1800)
                await pg.add_script_tag(content=AXE)
                r=await pg.evaluate("axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}).then(r=>({v:r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,ex:v.nodes.slice(0,3).map(n=>n.target.join(' ')+' :: '+(n.failureSummary||'').split('\\n').slice(1,2).join(' ').slice(0,150))})),inc:r.incomplete.map(v=>v.id+'('+v.nodes.length+')'),ok:r.passes.length}))")
                print(f'{d} {w}px : {len(r["v"])} défaut(s), {r["ok"]} règles passées ; à vérifier à la main : {", ".join(r["inc"]) or "rien"}')
                for v in r['v']:
                    print(f'   - {v["id"]} [{v["impact"]}] x{v["n"]}')
                    for e in v['ex']: print('       ',e)
                await ctx.close()
        await b.close()
asyncio.run(main())

import asyncio, sys
from playwright.async_api import async_playwright
async def main(url):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        pg=await b.new_page(viewport={"width":1440,"height":900})
        pg.on("response",lambda r: print(r.status,r.url) if r.status>=400 else None)
        await pg.goto(url); await pg.wait_for_timeout(1500); await b.close()
asyncio.run(main(sys.argv[1]))

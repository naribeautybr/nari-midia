# Gera as 3 páginas de abertura (capas/*.html -> saida/capas/*.jpg)
import asyncio, os, glob
from playwright.async_api import async_playwright
from PIL import Image
BASE=os.path.dirname(os.path.abspath(__file__))
async def main():
    os.makedirs(BASE+'/saida/capas',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for f in sorted(glob.glob(BASE+'/capas/*.html')):
            await pg.goto('file://'+f); await pg.wait_for_timeout(300)
            await pg.screenshot(path='/tmp/c.png'); out=BASE+'/saida/capas/'+os.path.basename(f)[:-5]+'.jpg'
            Image.open('/tmp/c.png').convert('RGB').save(out,quality=93); print(out)
        await b.close()
asyncio.run(main())

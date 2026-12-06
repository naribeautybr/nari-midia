"""Confere tamanho mínimo de texto nas artes HTML antes da revisão (nari-direcao-arte).
Uso: python3 operacao/scripts/audit_tamanhos.py carrossel 'pasta/c*.html'   (mínimo 24 px, 1080x1350)
     python3 operacao/scripts/audit_tamanhos.py reel 'pasta/s*.html'        (mínimo 32 px, 1080x1920)
Sai com erro se achar texto abaixo do mínimo."""
import asyncio, sys, glob
from playwright.async_api import async_playwright
JS="""(lim)=>{const out=[];const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
while(w.nextNode()){const n=w.currentNode;const t=n.textContent.trim();if(!t)continue;const e=n.parentElement;if(e.closest('style,script'))continue;
const cs=getComputedStyle(e);if(cs.display==='none'||cs.visibility==='hidden')continue;const fs=parseFloat(cs.fontSize);if(fs<lim)out.push([Math.round(fs),t.slice(0,50)]);}return out;}"""
TIPOS={'carrossel':(1080,1350,24),'reel':(1080,1920,32),'story':(1080,1920,32)}
async def main(tipo,pat):
    w,h,lim=TIPOS[tipo]; ruim=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':w,'height':h})
        for f in sorted(glob.glob(pat)):
            await pg.goto('file://'+f); await pg.wait_for_timeout(150); r=await pg.evaluate(JS,lim)
            if r: ruim+=1; print(f, r)
        await b.close()
    print('OK' if not ruim else f'{ruim} arquivo(s) com texto pequeno'); return ruim
if __name__=='__main__': sys.exit(1 if asyncio.run(main(sys.argv[1],sys.argv[2])) else 0)

import asyncio, json, os, re, sys
BASE=os.path.dirname(os.path.abspath(__file__))
from playwright.async_api import async_playwright
from PIL import Image
J='file://'+BASE+'/fontes/jost-latin'
CR='#F5F4EF'; SEC='#CFE0D7'; MUS='#E2A33A'
STAMP=("<svg class='carimbo' viewBox='0 0 300 300' width='300' height='300'><circle cx='150' cy='150' r='146' fill='#FFC72C'/>"
"<circle cx='150' cy='150' r='124' fill='none' stroke='#1F4E3E' stroke-width='3'/>"
"<text x='150' y='143' text-anchor='middle' font-family='J' font-weight='600' font-size='50' fill='#1F4E3E'>Poucas</text>"
"<text x='150' y='195' text-anchor='middle' font-family='J' font-weight='600' font-size='50' fill='#1F4E3E'>unidades</text></svg>")
CK="<svg viewBox='0 0 40 40' width='46' height='46'><circle cx='20' cy='20' r='19' fill='#E2A33A'/><path d='M11 20.5l6 6 12-13' fill='none' stroke='#1F4E3E' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/></svg>"
CSS=f"""@font-face{{font-family:J;src:url({J}-400-normal.woff2);font-weight:400}}
@font-face{{font-family:J;src:url({J}-500-normal.woff2);font-weight:500}}
@font-face{{font-family:J;src:url({J}-600-normal.woff2);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:J;color:{CR};-webkit-font-smoothing:antialiased;
 background:radial-gradient(1000px 900px at 60% 40%,#3B7A64 0%,#306B57 55%,#275C49 100%)}}
.luz{{position:absolute;inset:-300px;background:repeating-linear-gradient(118deg,rgba(255,250,235,0) 0 90px,rgba(255,250,235,.09) 90px 190px,rgba(255,250,235,0) 190px 300px);filter:blur(18px)}}
.logo{{position:absolute;left:56px;top:64px;display:flex;align-items:center;gap:20px}}.logo img{{height:96px}}
.logo b{{display:block;font:500 64px/0.9 J;letter-spacing:.06em}}.logo span{{display:block;font:600 22px J;letter-spacing:.42em;color:{MUS};margin-top:8px}}
.carimbo{{position:absolute;right:40px;top:110px;transform:rotate(-10deg);filter:drop-shadow(0 10px 16px rgba(8,30,22,.35));z-index:5}}
.box{{position:absolute;left:64px;right:64px;top:430px;bottom:250px;display:flex;flex-direction:column}}
.m{{font:600 42px J;color:{MUS}}}
.n{{font:500 var(--fs,100px)/1.0 J;letter-spacing:-.015em;margin-top:8px;text-wrap:balance}}
.s{{font:500 42px J;color:{SEC};margin-top:14px}}
.bn{{font:600 54px/1.15 J;color:{MUS};margin-top:26px;text-wrap:pretty}}
.sv{{margin-top:26px}}.sv h4{{margin-bottom:8px}}.sv p{{font:500 50px/1.18 J;text-wrap:pretty}}
.pn{{flex:1;min-height:0;display:grid;grid-template-columns:440px 1fr;gap:36px;margin-top:30px;align-items:center}}
.ph{{height:100%;position:relative}}
.ph img{{position:absolute;left:0;bottom:40px;width:440px;height:calc(100% - 50px);object-fit:contain;object-position:50% 100%;filter:drop-shadow(18px 24px 20px rgba(8,30,22,.45)) drop-shadow(0 4px 4px rgba(8,30,22,.4))}}
.ph i{{position:absolute;left:10px;right:10px;bottom:10px;height:70px;border-radius:50%;background:radial-gradient(closest-side,#3E7D67,#2A5E4C);box-shadow:0 22px 36px rgba(8,30,22,.4)}}
h4{{font:600 40px J;color:{MUS};margin-bottom:18px}}
.it{{display:flex;gap:18px;align-items:flex-start;margin-bottom:var(--g,26px);font:500 var(--f,46px)/1.15 J}}.it svg{{flex:none;margin-top:4px}}
.at{{margin-top:26px}}
.chips{{display:flex;flex-wrap:wrap;gap:14px}}
.chips span{{font:500 40px J;border:3px solid {CR};border-radius:999px;padding:8px 26px}}
.rod{{position:absolute;left:64px;right:64px;bottom:186px;display:flex;justify-content:space-between;font:500 30px J;color:{SEC}}}.rod b{{color:{CR};font-weight:600}}
.cta{{position:absolute;left:0;right:0;bottom:0;height:160px;background:{CR};color:#245343;display:flex;align-items:center;padding:0 64px;font:500 50px J}}.cta b{{font-weight:600}}
"""
def html(d):
    checks="".join(f"<div class='it'>{CK}<span>{c}</span></div>" for c in d['checks'][:3])
    chips="".join(f"<span>{c}</span>" for c in d['chips'])
    return (f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='luz'></div>"
      f"<div class='logo'><img src='file://'+BASE+'/flor.png'><div><b>NARI</b><span>BEAUTY</span></div></div>{STAMP}"
      f"<div class='box'><div class='m'>{d['marca']}</div><div class='n' id='n'>{d['nome']}</div><div class='s'>{d['spec']}</div>"
      f"<div class='sv'><h4>Para que serve</h4><p>{d['serve']}</p></div>"
      f"<div class='pn'><div class='ph'><i></i><img src='file://{BASE}/recortes/{os.path.basename(d['img'])}'></div><div class='col'><h4>Benefícios</h4>{checks}</div></div>"
      f"<div class='at'><h4>No rótulo</h4><div class='chips'>{chips}</div></div></div>"
      f"<div class='rod'><span><b>@naribeautybr</b></span><span>Informação geral, não é prescrição.</span></div>"
      f"<div class='cta'><span>Quer o seu? <b>Responda este status.</b></span></div></body></html>")
FIT="""() => {const n=document.getElementById('n'), pn=document.querySelector('.pn'), col=document.querySelector('.col');
 let fs=100; const set=()=>n.style.setProperty('--fs',fs+'px'); set();
 while(n.getBoundingClientRect().height>fs*2.05 && fs>80){fs-=4;set()}
 let f=46,g=26; const ok=()=>col.scrollHeight<=pn.clientHeight+2;
 while(!ok() && g>12){g-=4;document.body.style.setProperty('--g',g+'px')}
 while(!ok() && f>40){f-=2;document.body.style.setProperty('--f',f+'px')}
 return [fs,f,g,Math.round(pn.clientHeight),col.scrollHeight,ok()]}"""
async def main(ids):
    D=json.load(open(BASE+'/dados.json',encoding='utf-8')); os.makedirs(BASE+'/saida/fichas',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1080,'height':1920})
        for d in D:
            if ids and d['id'] not in ids: continue
            f=BASE+f"/saida/fichas/{d['id']}.html"; open(f,'w').write(html(d)); await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_timeout(250)
            r=await pg.evaluate(FIT); print(d['id'],r,'' if r[-1] and r[3]>=380 else 'AJUSTAR')
            await pg.screenshot(path='/tmp/s.png'); Image.open('/tmp/s.png').convert('RGB').save(BASE+f"/saida/fichas/{d['id']}.jpg",quality=93)
        await b.close()
asyncio.run(main(sys.argv[1:]))

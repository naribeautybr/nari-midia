import asyncio, os, subprocess, sys
sys.path.insert(0,'/home/claude/nari/fichas')
from playwright.async_api import async_playwright
from build import PF, PX, P
OUT='/home/claude/nari/s50/reel_v2'
V="#8E1B2C"; A="#B8741F"; C="#FEF8F2"; INK="#2A1C1A"
CSS=f"""
@font-face{{font-family:PF;src:url({PF}-700-normal.woff2);font-weight:700}}
@font-face{{font-family:PF;src:url({PF}-600-italic.woff2);font-weight:600;font-style:italic}}
@font-face{{font-family:PX;src:url({PX}-400-normal.woff2);font-weight:400}}
@font-face{{font-family:PX;src:url({PX}-500-normal.woff2);font-weight:500}}
@font-face{{font-family:PX;src:url({PX}-600-normal.woff2);font-weight:600}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{C};color:{INK};font-family:PX;position:relative;overflow:hidden}}
.wm{{position:absolute;width:1500px;left:-210px;top:520px;opacity:.06;animation:spin 60s linear infinite}}
@keyframes spin{{from{{transform:rotate(0deg) scale(1)}}to{{transform:rotate(360deg) scale(1)}}}}
.tag{{position:absolute;top:250px;left:0;right:0;text-align:center;font:600 36px PX;letter-spacing:.3em;color:{V}}}
.c{{position:absolute;left:80px;right:80px;text-align:center}}
.h{{font:700 150px/1 PF;color:{V}}} .h i,.m i{{font-style:italic;font-weight:600;color:{A}}}
.m{{font:700 112px/1.04 PF;color:{V}}}
.s{{font:400 54px/1.4 PX}} .s b{{color:{V};font-weight:600}}
.foot{{position:absolute;bottom:230px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:22px;font:500 32px PX;letter-spacing:.3em;color:#7a6a63}}
.foot img{{height:54px}}
.up{{opacity:0;animation:up .55s cubic-bezier(.2,.8,.2,1) forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(70px)}}to{{opacity:1;transform:none}}}}
.pop{{display:inline-block;opacity:0;animation:pop .5s cubic-bezier(.3,1.6,.5,1) forwards}}
@keyframes pop{{from{{opacity:0;transform:scale(.4) rotate(-8deg)}}to{{opacity:1;transform:none}}}}
.card{{opacity:0;animation:card .8s cubic-bezier(.2,.9,.25,1.15) forwards}}
@keyframes card{{from{{opacity:0;transform:translate(-50%,500px) rotate(8deg)}}to{{opacity:1;transform:translate(-50%,0) rotate(-4deg)}}}}
.float{{animation:float 3s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-16px)}}}}
.shake{{display:inline-block;animation:shake .5s ease-in-out .5s 2}}
@keyframes shake{{0%,100%{{transform:none}}25%{{transform:rotate(-4deg)}}75%{{transform:rotate(4deg)}}}}
.under{{position:relative;display:inline-block}}
.under:after{{content:'';position:absolute;left:0;bottom:-6px;height:12px;width:100%;background:{A};opacity:.35;border-radius:6px;transform-origin:left;transform:scaleX(0);animation:ul .6s ease-out .7s forwards}}
@keyframes ul{{to{{transform:scaleX(1)}}}}
.arrow{{display:inline-block;animation:nudge 1s ease-in-out infinite}}
@keyframes nudge{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(18px)}}}}
"""

import re as _re
def piso(h):
    """Tamanho mínimo de leitura no celular (nari-direcao-arte): apoio >= 56 px, rótulos >= 44 px."""
    h=_re.sub(r'font-size:(\d+)px', lambda m: f"font-size:{max(int(m.group(1)),56)}px", h)
    h=_re.sub(r'font:(\d{3}) (\d+)px', lambda m: f"font:{m.group(1)} {max(int(m.group(2)),44)}px", h)
    return h
def page(b,tag=""):
    b=piso(b)
    return (f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"
            f"<img class='wm' src='{P}/nari_flor.png'><div class='tag'>{tag}</div>{b}"
            f"<div class='foot'><img src='{P}/nari_flor.png'>@NARIBEAUTYBR</div></body></html>")
d=lambda s: f"style='animation-delay:{s}s'"

def card(src,w=660,h=800,iw=None):
    return (f"<div class='card' style='position:absolute;left:50%;top:360px;width:{w+60}px;height:{h}px'><div class='float' style='width:100%;height:100%;background:#fff;border-radius:44px;box-shadow:0 30px 60px rgba(80,40,30,.18);display:flex;align-items:center;justify-content:center'>"
            f"<img src='{src}' style='max-width:{iw or w}px;max-height:{h-80}px'></div></div>")
def render(name, SC, audio=None):
    global OUT
    OUT=f'/home/claude/nari/s50/{name}'; os.makedirs(OUT,exist_ok=True)
    globals()['SC']=SC
    asyncio.run(main()); encode_mudo(audio)
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        t0=0.0
        for k,dur,h in SC:
            fd=f'{OUT}/{k}'; os.makedirs(fd,exist_ok=True)
            f=f'{OUT}/{k}.html'; open(f,'w').write(h); await pg.goto('file://'+f); await pg.wait_for_timeout(500)
            n=int(round(dur*30))
            for i in range(n):
                t=i/30
                await pg.evaluate(f"""(()=>{{for(const a of document.getAnimations()){{a.pause(); const n=a.animationName; a.currentTime = (n==='spin'? ({t0}+{t})*1000 : {t}*1000);}}}})()""")
                await pg.screenshot(path=f'{fd}/{i:04d}.jpg',type='jpeg',quality=92)
            t0+=dur
        await b.close()

def encode_mudo(audio):
    lst=[]
    for k,dur,_ in SC:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{OUT}/{k}/%04d.jpg','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30',f'{OUT}/tmp_{k}.mp4'],check=True)
        os.replace(f'{OUT}/tmp_{k}.mp4',f'{OUT}/{k}.mp4'); lst.append(f"file '{k}.mp4'")
    open(f'{OUT}/list.txt','w').write('\n'.join(lst))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{OUT}/list.txt','-c','copy',f'{OUT}/mudo.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','1.6','-i',f'{OUT}/mudo.mp4','-frames:v','1',f'{OUT}/capa.jpg'],check=True)
    if audio:
        tot=sum(d for _,d,_ in SC)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{OUT}/mudo.mp4','-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-af',f'afade=t=out:st={tot-1}:d=1','-shortest',f'{OUT}/reel.mp4'],check=True)

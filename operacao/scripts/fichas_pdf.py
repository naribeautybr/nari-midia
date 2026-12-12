"""Gera as fichas em PDF dos Reels de produto (uma A4 por produto) em pub/fichas-bolso/pdf.
  python3 operacao/scripts/fichas_pdf.py
Para completar uma ficha (ex.: lista de ingredientes pendente), edite o dict do produto em P e rode de novo.
Sem preço, importador ou contato (regras da casa).
"""
import base64,html,asyncio,os
from playwright.async_api import async_playwright
import pathlib
R=str(pathlib.Path(__file__).resolve().parents[2])+'/'
OUT=R+'pub/fichas-bolso/pdf/'
DATA='12/12/2026'
P=[
dict(slug='r08-cosrx-acne-pimple-master-patch',marca='COSRX',nome='Acne Pimple Master Patch',sub='decodificado',tipo='Adesivo hidrocoloide para espinhas · 24 unidades (10 de 7 mm, 5 de 10 mm, 9 de 12 mm)',quando='Antes dos demais passos da rotina, em pele limpa e seca',img='produtos/originais/cosrx-acne-pimple-master-patch.jpg',
 rows=[('Curativo hidrocoloide','adesivo de uso externo sobre a espinha'),('Goma de celulose','material listado pelo fabricante'),('Copolímero estireno-isopreno-estireno e poliisobutileno','base do adesivo, segundo o fabricante'),('Filme de poliuretano','camada externa, segundo o fabricante')],
 lista='Materiais listados: goma de celulose, copolímero em bloco de estireno-isopreno-estireno, poliisobutileno, resina de petróleo, filme de poliuretano, parafina líquida e tetrakis methane.',
 uso='Retire o adesivo da película e coloque sobre a área, em pele limpa e seca, antes dos outros passos da rotina. Troque todo dia ou quando o adesivo ficar branco.',
 freq='Troca diária, ou quando ficar branco',
 atencao='Somente uso externo. Guarde os adesivos que sobrarem na embalagem fechada, em local fresco e longe do sol. Se surgir irritação ou vermelhidão, pare de usar e procure um médico. Acne que não melhora: procure um dermatologista.',
 fonte='página do produto no varejista (dodoskin.com)'),
dict(slug='r09-dr-althea-345-relief-cream',marca='DR.ALTHEA',nome='345 Relief Cream',sub='decodificado',tipo='Creme calmante para o rosto · 50 ml',quando='Depois de limpar o rosto, como creme da rotina (inclusive depois de barbear)',img='produtos/originais/dr-althea-345-relief-cream.jpg',
 rows=[('Niacinamida (10.000 ppm)','apoia a barreira e o tom uniforme, segundo o fabricante'),('Pantenol (10.000 ppm)','hidratação e calma, segundo o fabricante'),('Extrato de cacto (10.000 ppm)','hidratação, segundo o fabricante'),('Sem fragrância e sem corantes artificiais','conforme o fabricante')],
 lista='Água, propanodiol, glicerina, ciclohexasiloxano, 1,2-hexanodiol, niacinamida, caprílico/cáprico triglicerídeo, pantenol, poliglicerina-3, poliglicéril-10 estearato, poli(C6-14 olefina) hidrogenada, polideceno hidrogenado, extratos de coptis, trigo-sarraceno, prímula, lavanda, centella asiática, cacto, gardênia, hibisco e coral, hialuronato de sódio, dicaprilil carbonato, álcool C14-22, copolímero amônio acriloildimetiltaurato/VP, polimetilsilsesquioxano, C12-20 alquil glicosídeo, butilenoglicol, acrilatos/C10-30 alquil acrilato crosspolymer, etilhexilglicerina, polyquaternium-51, trometamina, beta-glucano, resveratrol, ácido hialurônico hidrolisado, tocoferol, ceramida NP, fenoxietanol (INCI conforme o varejista).',
 uso='Pegue uma quantidade adequada e espalhe suavemente seguindo a textura da pele. O site do varejista cita aplicar depois do sérum; ordem e frequência não são especificadas.',
 freq='Não especificada pelo fabricante',
 atencao='O fabricante não indica advertências específicas. Tipo de pele listado: todos. Em caso de irritação, suspenda o uso.',
 fonte='página do produto no varejista (dodoskin.com)'),
dict(slug='r10-skin-aqua-tone-up-uv-essence',marca='SKIN AQUA (ROHTO)',nome='Tone Up UV Essence',sub='decodificado',tipo='Protetor solar com cor · Lavanda · FPS 50+ / PA+++ · 70 g',quando='Última etapa da rotina de dia, antes de sair',img='produtos/originais/skin-aqua-tone-up-uv-essence.jpg',
 rows=[('FPS 50+ / PA+++','proteção solar, conforme o rótulo'),('Ácido hialurônico e vitamina C','para evitar ressecamento, segundo o fabricante'),('Partículas "strobe pearl"','iluminam e corrigem a cor, segundo o fabricante')],
 lista='Lista completa de ingredientes: pendente. Não consta na página do varejista; conferir na embalagem antes de enviar.',
 uso='Aplique e espalhe uniformemente. Para rosto e pescoço, a medida é de dois dedos: uma linha de produto em cada dedo, do início à ponta. No sol, reaplique a cada 2 horas e de novo depois de suar ou entrar na água.',
 freq='Reaplicar a cada 2 horas no sol e ao suar',
 atencao='O fabricante não lista advertências na página. Reaplique ao suar ou esfregar a pele. Em caso de irritação, suspenda o uso.',
 fonte='página do produto no varejista (japanesetaste.com)'),
dict(slug='r11-tsubaki-premium-moist-repair-shampoo',marca='TSUBAKI (SHISEIDO)',nome='Premium Moist & Repair',sub='decodificado',tipo='Shampoo com óleo de camélia · 450 ml',quando='Na lavagem do cabelo',img='produtos/originais/tsubaki-premium-moist-repair-shampoo.png',
 rows=[('Óleo de camélia (tsubaki) e ácido oleico','ingredientes de destaque, segundo o varejista'),('Geleia real e proteína de soja','segundo a Fine Today, citada no cartão do Reel'),('Indicado para cabelo seco, frisado e danificado','conforme o varejista')],
 lista='Lista completa de ingredientes: pendente. Não consta na página do varejista; conferir na embalagem antes de enviar.',
 uso='Aplique no cabelo molhado, massageie até formar espuma e enxágue bem. Dica do Reel: o shampoo vai na raiz; a espuma que escorre limpa o comprimento.',
 freq='Não especificada pelo fabricante',
 atencao='O fabricante não lista advertências na página. Em caso de irritação no couro cabeludo ou nos olhos, suspenda o uso e enxágue bem.',
 fonte='página do produto no varejista (japanesetaste.com) e Fine Today'),
dict(slug='r12-biodance-bio-collagen-real-deep-mask',marca='BIODANCE',nome='Bio-Collagen Real Deep Mask',sub='decodificado',tipo='Máscara de hidrogel para o rosto · 4 unidades de 34 g',quando='Última etapa da rotina, à noite',img='produtos/recortes/biodance-bio-collagen-real-deep-mask.png',
 rows=[('Colágeno de baixo peso molecular','ingrediente de destaque da marca'),('Oligo-hialurônico','hidratação, segundo a marca'),('Três tipos de probióticos','apoio à barreira, segundo a marca'),('Niacinamida e adenosina','listadas pela marca')],
 lista='Água, extrato de colágeno, galactomyces ferment filtrate, glicerina, copolímero de acrilatos, niacinamida, goma de alfarroba, extrato de chondrus crispus, betaína, algina, dipropilenoglicol, ágar, hidroxiacetofenona, 1,2-hexanodiol, cloreto de potássio, poliglicéril-10 laurato, caprilil glicol, sacarose, butilenoglicol, alantoína, etilhexilglicerina, ácido hialurônico hidrolisado, adenosina, EDTA dissódico, extratos de pera, água de rosas, raiz de íris, melão e hera, glicirrizinato dipotássico, bifida ferment filtrate, tocoferol, lactobacillus ferment e lysate (INCI conforme o varejista).',
 uso='Depois de terminar a rotina, aplique a máscara e deixe agir por cerca de 3 a 4 horas antes de retirar, ou a noite toda, como última etapa. A máscara começa opaca e fica transparente conforme a pele absorve o gel.',
 freq='3 a 4 horas ou a noite toda, segundo a marca',
 atencao='A marca não indica advertências específicas e lista a máscara para todos os tipos de pele. Em caso de irritação, suspenda o uso.',
 fonte='página do produto no varejista (dodoskin.com)'),
]
def b64(p,m):
    return f"data:{m};base64,"+base64.b64encode(open(R+p,'rb').read()).decode()
logo=b64('pub/ref/logo_d1r.png','image/png')
E=html.escape
def page(d):
    m='image/png' if d['img'].endswith('png') else 'image/jpeg'
    rows=''.join(f"<div class=r><b>{E(a)}</b><span>{E(b)}</span></div>" for a,b in d['rows'])
    return f"""<section>
<div class=tag>FICHA DE PRODUTO · NARI</div>
<div class=top><div class=tl><div class=brand>{E(d['marca'])}</div><h1>{E(d['nome'])}</h1><h2>{E(d['sub'])}</h2>
<p class=meta>{E(d['tipo'])}</p><p class=meta>Quando: <b>{E(d['quando'])}</b></p></div>
<div class=ph><img src="{b64(d['img'],m)}"></div></div>
<h3>NA FÓRMULA</h3>{rows}
<h3>COMO USAR</h3><div class=box>{E(d['uso'])}<br><b class=v>Frequência:</b> {E(d['freq'])}</div>
<h3>ATENÇÃO</h3><div class="box warm">{E(d['atencao'])}</div>
<p class=inci>{E(d['lista'])}</p>
<div class=foot><span class=pp>✓ PROVA DE PELE</span><span class=ig>@naribeautybr</span></div>
<p class=src>Fonte: {E(d['fonte'])}, consultada em {DATA}. Informação geral, não é prescrição.</p>
</section>"""
CSS="""
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#FEF8F2;color:#2A1C1A;font-family:'DM Sans',sans-serif;font-size:11pt}
section{width:210mm;height:297mm;padding:16mm 16mm 12mm;page-break-after:always;position:relative;background:#FEF8F2}
.tag{font-weight:700;letter-spacing:.3em;font-size:9pt;color:#8E1B2C}
.top{display:flex;justify-content:space-between;gap:8mm;margin-top:5mm}
.tl{flex:1}.brand{font-weight:700;letter-spacing:.25em;font-size:10pt;color:#B8741F;margin-top:3mm}
h1{font-family:'Gelasio',serif;font-weight:700;font-size:31pt;line-height:1.05;color:#8E1B2C;margin-top:2mm}
h2{font-family:'Gelasio',serif;font-style:italic;font-weight:600;font-size:20pt;color:#B8741F;margin:2mm 0 4mm}
.meta{font-size:11pt;line-height:1.4;margin-top:1.5mm}.meta b,.v{color:#8E1B2C}
.ph{width:55mm;height:70mm;background:#fff;border:.3mm solid #ecdccd;border-radius:4mm;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ph img{max-width:100%;max-height:100%;object-fit:contain}
h3{font-weight:700;letter-spacing:.25em;font-size:9pt;color:#8E1B2C;margin:7mm 0 2mm}
.r{display:flex;justify-content:space-between;gap:6mm;padding:2.3mm 0;border-bottom:.3mm solid #ecdccd}
.r b{font-weight:700;flex:0 0 46%}.r span{color:#6b5a55;text-align:right;flex:1;font-size:10pt}
.box{background:#fff;border:.3mm solid #ecdccd;border-radius:3.5mm;padding:4mm 5mm;line-height:1.5}
.warm{background:#F6E3CB;border-color:#F6E3CB}
.inci{font-size:7.5pt;color:#6b5a55;line-height:1.35;margin-top:5mm}
.foot{position:absolute;left:16mm;right:16mm;bottom:17mm;display:flex;justify-content:space-between;font-weight:700;letter-spacing:.25em;font-size:9pt;color:#8E1B2C}
.src{position:absolute;left:16mm;right:16mm;bottom:11mm;font-size:7.5pt;color:#8a7a74}
"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        for d in P:
            await pg.set_content(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{page(d)}</body></html>")
            await pg.pdf(path=OUT+d['slug']+'.pdf',format='A4',print_background=True)
            pass
        await b.close()
asyncio.run(main())

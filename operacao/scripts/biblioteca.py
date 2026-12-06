"""Manifesto da biblioteca visual + verificação de pacote por produto.
Lê produtos/originais e produtos/tratadas, cruza com produtos/lista.txt, produtos/relatorio.csv e o git,
e grava biblioteca/manifesto.csv. Com --pacote <arquivo de produtos>, grava o relatório de prontidão."""
import csv, os, subprocess, sys, json
from urllib.parse import urlparse
from PIL import Image
R='produtos'
lista={}
for l in open(f'{R}/lista.txt'):
    l=l.strip()
    if l and not l.startswith('#') and '|' in l:
        n,src=l.split('|',2)[:2]; lista[n]=src
rel={}
if os.path.exists(f'{R}/relatorio.csv'):
    for r in csv.DictReader(open(f'{R}/relatorio.csv')): rel[r['nome']]=r
def gitdate(p):
    o=subprocess.run(['git','log','--diff-filter=A','--format=%as','--',p],capture_output=True,text=True).stdout.split()
    return o[-1] if o else ''
FAB={'medicube.us':'site do fabricante (Medicube)'}
rows=[]
for pasta,trat in [('originais','original'),('tratadas','tratada (recorte/limpeza feita pela NARI)')]:
    for f in sorted(os.listdir(f'{R}/{pasta}')):
        p=f'{R}/{pasta}/{f}'; nome=os.path.splitext(f)[0]
        try: w,h=Image.open(p).size
        except Exception: continue
        m=min(w,h); q='alta' if m>=1500 else 'média' if m>=800 else 'baixa'
        r=rel.get(nome,{}); src=lista.get(nome,'')
        pagina=r.get('pagina','') or (src if src.startswith('http') and not src.split('?')[0].endswith(('.jpg','.png','.webp')) else '')
        imagem=r.get('imagem','') or (src if src.startswith('http') else '')
        host=urlparse(pagina or imagem).netloc.replace('www.','')
        origem=FAB.get(host, f'loja varejista ({host})' if host else 'não registrada')
        rows.append(dict(arquivo=p,produto=nome,tratamento=trat,tipo='embalagem frontal',largura=w,altura=h,qualidade=q,
            origem=origem,pagina=pagina,url_imagem=imagem,baixado_em=gitdate(p),
            direitos='sem licença formal da marca; uso editorial informativo com produto identificado, autorizado pela cliente em 30/11/2026',
            restricoes='não alterar embalagem nem rótulo; não usar em anúncio pago sem autorização da marca; creditar a marca',
            status_registro='completo' if host else 'origem a registrar'))
os.makedirs('biblioteca',exist_ok=True)
with open('biblioteca/manifesto.csv','w',newline='') as fo:
    w=csv.DictWriter(fo,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows),'arquivos;', sum(r['status_registro']!='completo' for r in rows),'sem origem;', {q:sum(r['qualidade']==q for r in rows) for q in ['alta','média','baixa']})
if '--pacote' in sys.argv:
    spec=json.load(open(sys.argv[sys.argv.index('--pacote')+1]))
    TIPOS=['embalagem frontal','embalagem traseira','textura','aplicação','campanha oficial','vídeo promocional','logotipo','referências e links']
    out=['# Pacotes visuais · '+spec['titulo'],'','Regra: pronto para produção = pelo menos 1 embalagem frontal de qualidade média ou alta, com origem e direitos registrados, e os demais tipos que o formato da peça exige. Tipo ausente que o formato não exige é justificado, não bloqueia.','',
         '| Produto | Peça | Arquivo frontal | Qualidade | Tipos ausentes | Exige além da frontal | Status |','| --- | --- | --- | --- | --- | --- | --- |']
    for it in spec['itens']:
        fs=[r for r in rows if r['produto']==it['produto']]
        best=sorted(fs,key=lambda r:-min(r['largura'],r['altura']))[0] if fs else None
        ok_front=best and best['qualidade']!='baixa' and best['status_registro']=='completo'
        exige=it.get('exige',[])
        faltam=[t for t in exige if t!='embalagem frontal']
        if not ok_front: st='BLOQUEADO: sem frontal utilizável registrada'
        elif faltam: st='BLOQUEADO: falta '+', '.join(faltam)
        else: st='Pronto (tipos ausentes não exigidos pelo formato)'
        aus=', '.join(t for t in TIPOS[1:])
        out.append(f"| {it['produto']} | {it['peca']} | {os.path.basename(best['arquivo']) if best else '—'} | {best['qualidade'] if best else '—'} | {aus} | {', '.join(faltam) or 'nada'} | {st} |")
    open(spec['saida'],'w').write('\n'.join(out)+'\n'); print('pacote ->',spec['saida'])

"""Radar grátis: Google Trends (pytrends) + Google News RSS. Sem custo, sem chave.
Lê radar/termos.txt (um termo por linha) e grava radar/tendencias-AAAA-MM-DD.json e .md."""
import json, time, datetime, urllib.parse, os, traceback
import feedparser
hoje = datetime.date.today().isoformat()
termos = [l.strip() for l in open('radar/termos.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
out = {'data': hoje, 'fonte': 'Google Trends (pytrends) + Google News RSS', 'trends': {}, 'relacionadas_em_alta': {}, 'noticias': {}, 'erros': []}
try:
    from pytrends.request import TrendReq
    py = TrendReq(hl='pt-BR', tz=180, timeout=(10, 30), retries=3, backoff_factor=2)
    for i in range(0, len(termos), 5):
        lote = termos[i:i+5]
        try:
            py.build_payload(lote, timeframe='today 3-m', geo='BR')
            df = py.interest_over_time()
            for t in lote:
                if t in df:
                    s = df[t].tolist()
                    out['trends'][t] = {'ultimas4semanas': round(sum(s[-4:]) / 4, 1), 'anteriores4': round(sum(s[-8:-4]) / 4, 1), 'pico': int(max(s))}
            rq = py.related_queries()
            for t in lote:
                r = (rq.get(t) or {}).get('rising')
                if r is not None and len(r):
                    out['relacionadas_em_alta'][t] = r.head(8).to_dict('records')
        except Exception as e:
            out['erros'].append(f'trends {lote}: {e}')
        time.sleep(8)
except Exception as e:
    out['erros'].append('pytrends indisponível: ' + str(e))
for q in ['skincare coreano', 'k-beauty Brasil', 'skincare japonês', 'cosmético coreano Anvisa', 'protetor solar coreano']:
    try:
        url = 'https://news.google.com/rss/search?q=' + urllib.parse.quote(q + ' when:7d') + '&hl=pt-BR&gl=BR&ceid=BR:pt-419'
        f = feedparser.parse(url)
        out['noticias'][q] = [{'titulo': e.title, 'link': e.link, 'data': e.get('published', '')} for e in f.entries[:6]]
    except Exception as e:
        out['erros'].append(f'news {q}: {e}')
json.dump(out, open(f'radar/tendencias-{hoje}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
md = [f'# Tendências grátis · {hoje}', '', 'Fonte: Google Trends (Brasil, 3 meses) e Google News (7 dias). Índice do Trends é relativo (0–100) dentro de cada lote de 5 termos.', '', '| Termo | Últimas 4 semanas | 4 anteriores | Pico |', '|---|---|---|---|']
for t, v in sorted(out['trends'].items(), key=lambda x: -x[1]['ultimas4semanas']):
    md.append(f"| {t} | {v['ultimas4semanas']} | {v['anteriores4']} | {v['pico']} |")
md += ['', '## Buscas relacionadas em alta']
for t, rs in out['relacionadas_em_alta'].items():
    md.append(f"- **{t}**: " + '; '.join(f"{r.get('query')} ({r.get('value')})" for r in rs))
md += ['', '## Notícias da semana']
for q, ns in out['noticias'].items():
    md.append(f'### {q}')
    md += [f"- [{n['titulo']}]({n['link']})" for n in ns]
if out['erros']:
    md += ['', '## Falhas desta coleta'] + [f'- {e}' for e in out['erros']]
open(f'radar/tendencias-{hoje}.md', 'w', encoding='utf-8').write('\n'.join(md))
print('ok', len(out['trends']), 'termos;', len(out['erros']), 'erros')

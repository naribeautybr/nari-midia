"""Notícias e novidades grátis: Google News RSS filtrado por sites e temas. Grava radar/noticias-AAAA-MM-DD.md e .json."""
import json, datetime as dt, urllib.parse, feedparser
BUSCAS = [
 ("Lançamentos K-beauty (EN)", "k-beauty new launch OR launches when:7d", "en-US", "US", "US:en"),
 ("BeautyMatter", "site:beautymatter.com k-beauty OR j-beauty OR skincare when:7d", "en-US", "US", "US:en"),
 ("Cosmetics Business", "site:cosmeticsbusiness.com korean OR skincare when:7d", "en-US", "US", "US:en"),
 ("Cosmetic Innovation (BR)", "site:cosmeticinnovation.com.br k-beauty OR skincare when:14d", "pt-BR", "BR", "BR:pt-419"),
 ("K-beauty no Brasil", "skincare coreano lançamento OR chega ao Brasil when:7d", "pt-BR", "BR", "BR:pt-419"),
 ("Imprensa coreana", "화장품 신제품 스킨케어 출시 when:7d", "ko", "KR", "KR:ko"),
 ("J-beauty", "J-beauty Japanese skincare new launch when:7d", "en-US", "US", "US:en"),
 ("Ingredientes em alta", "PDRN OR exosome OR \"azelaic acid\" OR \"copper peptide\" skincare trend when:7d", "en-US", "US", "US:en"),
 ("Skincare masculino", "skincare masculino OR men's skincare korean when:7d", "pt-BR", "BR", "BR:pt-419"),
]
hoje = dt.date.today().isoformat(); out, vistos = [], set(); md = [f"# Notícias e novidades grátis · {hoje}", "", "Fonte: Google News (RSS), últimos 7 a 14 dias. Conferir a fonte antes de usar numa peça.", ""]
for nome, q, hl, gl, ceid in BUSCAS:
    url = "https://news.google.com/rss/search?q=" + urllib.parse.quote(q) + f"&hl={hl}&gl={gl}&ceid={ceid}"
    try: itens = feedparser.parse(url).entries[:8]
    except Exception as e: md += [f"## {nome}", f"- erro: {e}", ""]; continue
    md += [f"## {nome}", ""]
    for e in itens:
        if e.link in vistos: continue
        vistos.add(e.link); out.append({"tema": nome, "titulo": e.title, "link": e.link, "data": e.get("published", "")})
        md.append(f"- {e.title} ({e.get('published', '')[:16]}) — {e.link}")
    md.append("")
open(f"radar/noticias-{hoje}.md", "w", encoding="utf-8").write("\n".join(md)); json.dump(out, open(f"radar/noticias-{hoje}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("itens:", len(out))

"""Espião grátis: lê posts públicos de perfis comerciais/criadores pela API oficial (Business Discovery).
Lê radar/perfis.txt e grava radar/espiao-AAAA-MM-DD.json e .md. Sem IG_TOKEN, não faz nada."""
import json, os, sys, statistics, datetime as dt, urllib.parse, urllib.request
VER = os.environ.get("IG_API_VERSION", "v26.0")
# Opção A: IG_TOKEN (login do Instagram). Opção B: FB_TOKEN (login do Facebook) + IG_USER_ID, se a A não liberar o Business Discovery.
FB = os.environ.get("FB_TOKEN", "").strip(); TOKEN = os.environ.get("IG_TOKEN", "").strip(); IG_FIXO = os.environ.get("IG_USER_ID", "").strip()
if FB and IG_FIXO: TOKEN, HOST = FB, "graph.facebook.com"
else: HOST = os.environ.get("IG_GRAPH_HOST", "graph.instagram.com")
API = f"https://{HOST}/{VER}/"
def chamar(path, **p):
    p["access_token"] = TOKEN
    try:
        with urllib.request.urlopen(API + path + "?" + urllib.parse.urlencode(p), timeout=60) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return {"erro": f"{e.code} {e.read().decode()[:160]}"}
if not TOKEN: print("Sem IG_TOKEN/FB_TOKEN: espião grátis ainda não ativado."); sys.exit(0)
me = {} if IG_FIXO else chamar("me", fields="user_id,username"); ig = IG_FIXO or me.get("user_id") or me.get("id")
if not ig: print("Falha ao ler a conta:", me); sys.exit(0)
perfis = [l.strip().lstrip("@") for l in open("radar/perfis.txt", encoding="utf-8") if l.strip() and not l.startswith("#")]
corte = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=14); saida, erros = [], []
campos = "business_discovery.username({u}){{username,followers_count,media_count,media.limit(30){{caption,like_count,comments_count,media_type,permalink,timestamp}}}}"
for u in perfis:
    r = chamar(ig, fields=campos.format(u=u))
    if "erro" in r or "business_discovery" not in r: erros.append({"perfil": u, "erro": r.get("erro", "sem dados (conta pessoal ou privada?)")}); continue
    d = r["business_discovery"]; posts = d.get("media", {}).get("data", [])
    med = statistics.median([p.get("like_count", 0) for p in posts]) if posts else 0
    novos = []
    for p in posts:
        quando = dt.datetime.fromisoformat(p["timestamp"].replace("+0000", "+00:00"))
        if quando >= corte:
            novos.append({"data": p["timestamp"][:10], "tipo": p.get("media_type"), "curtidas": p.get("like_count"), "comentarios": p.get("comments_count"),
                          "x_mediana": round(p.get("like_count", 0) / med, 1) if med else None, "legenda": (p.get("caption") or "")[:140].replace("\n", " "), "link": p.get("permalink")})
    saida.append({"perfil": u, "seguidores": d.get("followers_count"), "mediana_curtidas": med, "posts_14d": sorted(novos, key=lambda x: -(x["curtidas"] or 0))})
hoje = dt.date.today().isoformat()
json.dump({"coletadoEm": hoje, "fonte": "Instagram Business Discovery (API oficial)", "perfis": saida, "erros": erros}, open(f"radar/espiao-{hoje}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
md = [f"# Espião grátis · {hoje}", "", "Fonte: API oficial do Instagram (Business Discovery), posts de 14 dias. `x mediana` = curtidas ÷ mediana dos últimos 30 posts do perfil (destaque a partir de 3x).", ""]
for s in saida:
    md += [f"## @{s['perfil']} ({s['seguidores']} seguidores, mediana {s['mediana_curtidas']} curtidas)", ""]
    for p in s["posts_14d"][:5]: md.append(f"- {p['data']} · {p['tipo']} · {p['curtidas']} curtidas · {p['comentarios']} coment. · {p['x_mediana']}x · {p['legenda']} — {p['link']}")
    md.append("")
if erros: md += ["## Sem leitura", ""] + [f"- @{e['perfil']}: {e['erro']}" for e in erros]
open(f"radar/espiao-{hoje}.md", "w", encoding="utf-8").write("\n".join(md)); print("perfis lidos:", len(saida), "| erros:", len(erros))

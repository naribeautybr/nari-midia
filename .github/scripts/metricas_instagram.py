"""Coleta semanal gratuita de métricas do Instagram da Nari (API oficial). Grava metricas/AAAA-MM-DD.json.
Sem o segredo IG_TOKEN, não faz nada."""
import json, os, sys, datetime as dt, urllib.parse, urllib.request
TOKEN = os.environ.get("IG_TOKEN", "").strip(); VER = os.environ.get("IG_API_VERSION", "v26.0")
API = f"https://graph.instagram.com/{VER}/"
def get(path, **p):
    p["access_token"] = TOKEN
    try:
        with urllib.request.urlopen(API + path + "?" + urllib.parse.urlencode(p), timeout=60) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return {"erro": f"{e.code} {e.read().decode()[:200]}"}
if not TOKEN: print("Sem IG_TOKEN: coleta gratuita ainda não ativada."); sys.exit(0)
hoje = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).date().isoformat()
conta = get("me", fields="user_id,username,followers_count,media_count")
ig = conta.get("user_id") or conta.get("id")
midias = get(f"{ig}/media", fields="id,caption,media_type,media_product_type,permalink,timestamp,like_count,comments_count", limit=30).get("data", [])
for m in midias:
    met = "reach,saved,shares,views,total_interactions"
    r = get(f"{m['id']}/insights", metric=met)
    m["insights"] = {i["name"]: i["values"][0]["value"] for i in r.get("data", [])} if "data" in r else r
os.makedirs("metricas", exist_ok=True)
json.dump({"coletadoEm": dt.datetime.now(dt.timezone.utc).isoformat(), "fonte": "API oficial do Instagram (GitHub Actions)",
           "conta": conta, "posts": midias}, open(f"metricas/{hoje}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("seguidores:", conta.get("followers_count"), "| posts lidos:", len(midias))

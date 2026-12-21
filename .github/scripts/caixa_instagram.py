"""Caixa de entrada gratuita do Instagram da Nari (API oficial, GitHub Actions).
Modo "ler": grava caixa/entrada.json com os comentários dos últimos 3 dias (dado público do próprio perfil).
Modo "enviar": envia só o que está em caixa/envios.json com aprovação da cliente registrada.
Directs NUNCA são gravados neste repositório público. Sem IG_TOKEN, não faz nada."""
import json, os, re, sys, datetime as dt, urllib.parse, urllib.request
TOKEN = os.environ.get("IG_TOKEN", "").strip(); VER = os.environ.get("IG_API_VERSION", "v26.0")
API = f"https://graph.instagram.com/{VER}/"
PROIBIDO = re.compile(r"concurso|sorteio|promo[cç][aã]o|pr[eê]mio|premia|brinde|giveaway|ganhador|desconto|cupom|frete gr[aá]tis|R\$", re.I)
def chamar(path, metodo="GET", **p):
    p["access_token"] = TOKEN
    try:
        if metodo == "GET":
            req = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(p))
        else:
            corpo = p.pop("_json", None)
            if corpo is not None:
                req = urllib.request.Request(API + path + "?" + urllib.parse.urlencode(p), json.dumps(corpo).encode(), {"Content-Type": "application/json"}, method="POST")
            else:
                req = urllib.request.Request(API + path, urllib.parse.urlencode(p).encode(), method="POST")
        with urllib.request.urlopen(req, timeout=60) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e: return {"erro": f"{e.code} {e.read().decode()[:200]}"}
def agora(): return dt.datetime.now(dt.timezone.utc)
def ler():
    conta = chamar("me", fields="user_id,username"); ig = conta.get("user_id") or conta.get("id")
    corte = agora() - dt.timedelta(days=3); itens = []
    midias = chamar(f"{ig}/media", fields="id,caption,permalink,timestamp", limit=30).get("data", [])
    for m in midias:
        for c in chamar(f"{m['id']}/comments", fields="id,text,username,timestamp,parent_id,hidden", limit=50).get("data", []):
            quando = dt.datetime.fromisoformat(c["timestamp"].replace("Z", "+00:00").replace("+0000", "+00:00"))
            if quando >= corte and c.get("username") != conta.get("username"):
                itens.append({**c, "media_id": m["id"], "post": (m.get("caption") or "")[:80], "permalink": m.get("permalink")})
    os.makedirs("caixa", exist_ok=True)
    json.dump({"coletadoEm": agora().isoformat(), "fonte": "API oficial do Instagram (GitHub Actions)", "conta": conta, "comentarios": itens},
              open("caixa/entrada.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("comentários nos últimos 3 dias:", len(itens))
def enviar():
    caminho = "caixa/envios.json"
    if not os.path.exists(caminho): print("Fila vazia."); return
    fila = json.load(open(caminho, encoding="utf-8")); conta = chamar("me", fields="user_id"); ig = conta.get("user_id") or conta.get("id")
    for e in fila:
        if e.get("enviadoEm") or e.get("bloqueio"): continue
        if not (e.get("aprovadoEm") and str(e.get("cartao", "")).startswith("r-")): e["bloqueio"] = "sem aprovação registrada"; continue
        if e["tipo"] != "ocultar" and PROIBIDO.search(e.get("texto", "")): e["bloqueio"] = "travado por tema"; continue
        if e["tipo"] == "direct":
            ult = e.get("ultimaMensagemEm")
            if not ult or agora() - dt.datetime.fromisoformat(ult.replace("Z", "+00:00")) > dt.timedelta(hours=24): e["bloqueio"] = "janela expirada"; continue
            r = chamar(f"{ig}/messages", "POST", _json={"recipient": {"id": e["alvo"]}, "message": {"text": e["texto"]}})
        elif e["tipo"] == "comentario": r = chamar(f"{e['alvo']}/replies", "POST", message=e["texto"])
        elif e["tipo"] == "ocultar": r = chamar(e["alvo"], "POST", hide="true")
        else: e["bloqueio"] = "tipo desconhecido"; continue
        if "erro" in r: e["erro"] = r["erro"]
        else: e["enviadoEm"] = agora().isoformat(); e["resposta"] = r; e.pop("erro", None)
    json.dump(fila, open(caminho, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("enviados:", sum(1 for e in fila if e.get("enviadoEm")), "| bloqueados:", sum(1 for e in fila if e.get("bloqueio")), "| com erro:", sum(1 for e in fila if e.get("erro")))
if __name__ == "__main__":
    if not TOKEN: print("Sem IG_TOKEN: caixa gratuita ainda não ativada."); sys.exit(0)
    modo = sys.argv[1] if len(sys.argv) > 1 else "ler"
    if modo == "ler": ler()
    elif modo == "enviar": enviar()

"""Publicador gratuito da Nari: publica no Instagram, pela API oficial, os posts aprovados em agenda/fila.json.

Roda no GitHub Actions (grátis em repositório público). Sem o segredo IG_TOKEN, não faz nada.
Formato de agenda/fila.json: lista de {id, titulo, tipo: image|carousel|video, scheduledAt (ISO com fuso),
caption, altText, files: [caminhos no repositório; vídeo: reel.mp4 e capa-reel.jpg]}.
Só entra na fila o que o Gelcimar aprovou no Escritório. O que foi publicado vai para agenda/publicados.json.
"""
import json, os, re, sys, time, datetime as dt, urllib.parse, urllib.request

TOKEN = os.environ.get("IG_TOKEN", "").strip()
VER = os.environ.get("IG_API_VERSION", "v26.0")
REPO = os.environ.get("GITHUB_REPOSITORY", "naribeautybr/nari-midia")
RAW = f"https://raw.githubusercontent.com/{REPO}/main/"
CDN = f"https://cdn.jsdelivr.net/gh/{REPO}@main/"
API = f"https://graph.instagram.com/{VER}/"
PROIBIDO = re.compile(r"concurso|sorteio|promo[cç][aã]o|pr[eê]mio|premia[cç][aã]o|brinde|giveaway|ganhador|regulamento|desconto|cupom", re.I)

def log(*a): print(*a, flush=True)

def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    url = API + path
    req = urllib.request.Request(url + ("?" + data.decode() if method == "GET" else ""), data=None if method == "GET" else data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {path}: {e.code} {e.read().decode()[:300]}")

def ok_url(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30) as r:
            return r.status == 200
    except Exception:
        return False

def esperar(container, limite=600):
    t0 = time.time()
    while time.time() - t0 < limite:
        st = call("GET", container, fields="status_code").get("status_code")
        if st == "FINISHED": return
        if st in ("ERROR", "EXPIRED"): raise RuntimeError(f"container {container}: {st}")
        time.sleep(10)
    raise RuntimeError(f"container {container}: tempo esgotado")

def publicar(ig, p):
    files = p["files"]
    if p["tipo"] == "video":
        video = next(f for f in files if f.endswith(".mp4")); capa = next((f for f in files if f.endswith(".jpg")), None)
        for base in (RAW, CDN):
            try:
                args = dict(media_type="REELS", video_url=base + video, caption=p["caption"], share_to_feed="true")
                if capa: args["cover_url"] = base + capa
                c = call("POST", f"{ig}/media", **args)["id"]; esperar(c); break
            except RuntimeError as e:
                log("  tentativa falhou:", e); c = None
        if not c: raise RuntimeError("vídeo recusado nas duas URLs")
    elif p["tipo"] == "carousel":
        filhos = []
        for f in files:
            a = dict(image_url=RAW + f, is_carousel_item="true")
            filhos.append(call("POST", f"{ig}/media", **a)["id"])
        for f in filhos: esperar(f, 120)
        c = call("POST", f"{ig}/media", media_type="CAROUSEL", children=",".join(filhos), caption=p["caption"])["id"]; esperar(c, 300)
    else:
        a = dict(image_url=RAW + files[0], caption=p["caption"])
        if p.get("altText"): a["alt_text"] = p["altText"]
        c = call("POST", f"{ig}/media", **a)["id"]; esperar(c, 120)
    return call("POST", f"{ig}/media_publish", creation_id=c)["id"]

def main():
    if not TOKEN:
        log("Sem IG_TOKEN: publicador gratuito ainda não ativado. Nada a fazer."); return 0
    fila = json.load(open("agenda/fila.json", encoding="utf-8")) if os.path.exists("agenda/fila.json") else []
    feitos = json.load(open("agenda/publicados.json", encoding="utf-8")) if os.path.exists("agenda/publicados.json") else {}
    agora = dt.datetime.now(dt.timezone.utc)
    alvo = [p for p in fila if p["id"] not in feitos
            and agora - dt.timedelta(hours=3) <= dt.datetime.fromisoformat(p["scheduledAt"]) <= agora + dt.timedelta(minutes=10)]
    if not alvo: log("nada a publicar"); return 0
    ig = call("GET", "me", fields="user_id,username")
    ig_id = ig.get("user_id") or ig["id"]; log("conta:", ig.get("username"))
    erro = 0
    for p in sorted(alvo, key=lambda x: x["scheduledAt"]):
        log("->", p["titulo"])
        texto = " ".join([p.get("titulo", ""), p.get("caption", ""), p.get("altText", "")])
        if PROIBIDO.search(texto):
            feitos[p["id"]] = {"status": "travado por tema proibido", "em": agora.isoformat()}; log("  TRAVADO por tema proibido"); continue
        faltando = [f for f in p["files"] if not ok_url(RAW + f)]
        if faltando:
            log("  ERRO: arquivos fora do ar:", faltando); erro = 1; continue
        try:
            mid = publicar(ig_id, p)
            feitos[p["id"]] = {"status": "publicado", "mediaId": mid, "em": dt.datetime.now(dt.timezone.utc).isoformat()}
            log("  publicado:", mid)
        except Exception as e:
            log("  ERRO:", e); erro = 1
    json.dump(feitos, open("agenda/publicados.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return erro

if __name__ == "__main__":
    sys.exit(main())

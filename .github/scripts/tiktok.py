"""Ligação direta e gratuita da Nari com o TikTok (API oficial), rodando no GitHub Actions.

Comandos:
  python3 tiktok.py trocar-codigo <code>   -> troca o código de autorização pelos tokens e salva nos segredos
  python3 tiktok.py publicar               -> envia os vídeos da agenda/fila-tiktok.json que chegaram no horário

Modo (variável TIKTOK_MODO): "rascunho" (padrão) manda o vídeo para os rascunhos/caixa do app do TikTok,
para o Gelcimar tocar em publicar; "direto" publica sozinho (só depois da auditoria do app no TikTok).
Segredos: TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET, TIKTOK_REFRESH_TOKEN e GH_PAT (para guardar o token renovado).
"""
import json, os, re, subprocess, sys, time, datetime as dt, urllib.parse, urllib.request

API = "https://open.tiktokapis.com/v2/"
KEY = os.environ.get("TIKTOK_CLIENT_KEY", ""); SECRET = os.environ.get("TIKTOK_CLIENT_SECRET", "")
REFRESH = os.environ.get("TIKTOK_REFRESH_TOKEN", ""); MODO = os.environ.get("TIKTOK_MODO", "rascunho")
REDIRECT = os.environ.get("TIKTOK_REDIRECT", "https://naribeautybr.github.io/nari-midia/tiktok-retorno.html")
PROIBIDO = re.compile(r"concurso|sorteio|promo[cç][aã]o|pr[eê]mio|premia[cç][aã]o|brinde|giveaway|ganhador|regulamento|desconto|cupom", re.I)

def log(*a): print(*a, flush=True)

def req(url, data=None, headers=None, method=None, form=False):
    h = dict(headers or {})
    if data is not None and not isinstance(data, bytes):
        if form:
            data = urllib.parse.urlencode(data).encode(); h["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            data = json.dumps(data).encode(); h["Content-Type"] = "application/json; charset=UTF-8"
    r = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=120) as resp:
            body = resp.read(); return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {e.read().decode()[:400]}")

def salvar_segredo(nome, valor):
    if not os.environ.get("GH_TOKEN"):
        log(f"Sem GH_PAT: não consegui guardar {nome}. Ele vence; configure o GH_PAT."); return
    subprocess.run(["gh", "secret", "set", nome, "--repo", os.environ["GITHUB_REPOSITORY"], "--body", valor], check=True)

def tokens(grant, **extra):
    d = dict(client_key=KEY, client_secret=SECRET, grant_type=grant, **extra)
    t = req(API + "oauth/token/", d, form=True)
    if "access_token" not in t: raise RuntimeError(f"token: {t}")
    if t.get("refresh_token") and t["refresh_token"] != REFRESH: salvar_segredo("TIKTOK_REFRESH_TOKEN", t["refresh_token"])
    return t["access_token"]

def enviar(token, p):
    video = next(f for f in p["files"] if f.endswith(".mp4")); dados = open(video, "rb").read(); n = len(dados)
    fonte = {"source": "FILE_UPLOAD", "video_size": n, "chunk_size": n, "total_chunk_count": 1}
    auth = {"Authorization": f"Bearer {token}"}
    if MODO == "direto":
        info = req(API + "post/publish/creator_info/query/", {}, auth, "POST")["data"]
        priv = "PUBLIC_TO_EVERYONE" if "PUBLIC_TO_EVERYONE" in info.get("privacy_level_options", []) else info["privacy_level_options"][0]
        corpo = {"post_info": {"title": p["caption"][:2200], "privacy_level": priv, "disable_comment": False,
                               "disable_duet": False, "disable_stitch": False}, "source_info": fonte}
        r = req(API + "post/publish/video/init/", corpo, auth, "POST")
    else:
        r = req(API + "post/publish/inbox/video/init/", {"source_info": fonte}, auth, "POST")
    d = r["data"]
    req(d["upload_url"], dados, {"Content-Type": "video/mp4", "Content-Range": f"bytes 0-{n-1}/{n}", "Content-Length": str(n)}, "PUT")
    for _ in range(30):
        s = req(API + "post/publish/status/fetch/", {"publish_id": d["publish_id"]}, auth, "POST")["data"]
        st = s.get("status")
        if st in ("PUBLISH_COMPLETE", "SEND_TO_USER_INBOX"): return d["publish_id"], st
        if st == "FAILED": raise RuntimeError(f"falhou: {s.get('fail_reason')}")
        time.sleep(10)
    return d["publish_id"], "processando"

def publicar():
    if not (KEY and SECRET and REFRESH):
        log("TikTok ainda não conectado (faltam segredos). Nada a fazer."); return 0
    fila = json.load(open("agenda/fila-tiktok.json", encoding="utf-8")) if os.path.exists("agenda/fila-tiktok.json") else []
    feitos = json.load(open("agenda/publicados-tiktok.json", encoding="utf-8")) if os.path.exists("agenda/publicados-tiktok.json") else {}
    agora = dt.datetime.now(dt.timezone.utc)
    alvo = [p for p in fila if p["id"] not in feitos and dt.datetime.fromisoformat(p["scheduledAt"]) <= agora + dt.timedelta(minutes=10)
            and agora - dt.datetime.fromisoformat(p["scheduledAt"]) <= dt.timedelta(hours=6)]
    if not alvo: log("nada a enviar"); return 0
    token = tokens("refresh_token", refresh_token=REFRESH); erro = 0
    for p in alvo:
        log("->", p["titulo"])
        if PROIBIDO.search(p.get("titulo", "") + " " + p.get("caption", "")):
            feitos[p["id"]] = {"status": "travado por tema proibido"}; continue
        try:
            pid, st = enviar(token, p); feitos[p["id"]] = {"status": st, "publishId": pid, "modo": MODO, "em": agora.isoformat()}; log("  ", st)
        except Exception as e:
            log("  ERRO:", e); erro = 1
    json.dump(feitos, open("agenda/publicados-tiktok.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return erro

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "trocar-codigo":
        tokens("authorization_code", code=sys.argv[2], redirect_uri=REDIRECT); log("TikTok conectado: token guardado nos segredos.")
    else:
        sys.exit(publicar())

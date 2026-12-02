import re, os, sys, csv, time, urllib.parse, urllib.request, html
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}
SITES = ["stylekorean.com", "stylevana.com", "yesstyle.com", "japanesetaste.com", "dodoskin.com"]
def get(url, binary=False):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
        return data if binary else data.decode("utf-8", "ignore")
def ddg(q):
    h = get("https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(q))
    out = []
    for m in re.finditer(r'class="result__a"[^>]*href="([^"]+)"', h):
        u = html.unescape(m.group(1))
        if "uddg=" in u:
            u = urllib.parse.unquote(re.search(r"uddg=([^&]+)", u).group(1))
        out.append(u)
    return out
def ogimage(page):
    h = get(page)
    for pat in [r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)',
                r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image']:
        m = re.search(pat, h)
        if m:
            u = html.unescape(m.group(1))
            if u.startswith("//"): u = "https:" + u
            return u
    return None
os.makedirs("produtos/originais", exist_ok=True)
rel_path = "produtos/relatorio.csv"
rows = {}
if os.path.exists(rel_path):
    for r in csv.DictReader(open(rel_path, encoding="utf-8")): rows[r["nome"]] = r
for line in open("produtos/lista.txt", encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"): continue
    nome, alvo = line.split("|", 1)
    if any(f.startswith(nome + ".") for f in os.listdir("produtos/originais")): continue
    pagina, img, erro = "", "", ""
    try:
        if re.search(r"\.(jpe?g|png|webp)(\?|$)", alvo, re.I):
            img = alvo
        else:
            if alvo.startswith("http"):
                pagina = alvo
            else:
                for site in SITES:
                    res = [u for u in ddg(f"site:{site} {alvo}") if site in u]
                    if res: pagina = res[0]; break
                    time.sleep(2)
            if pagina: img = ogimage(pagina)
        if img:
            ext = re.sub(r"\?.*", "", img).rsplit(".", 1)[-1].lower()
            if ext not in ("jpg", "jpeg", "png", "webp"): ext = "jpg"
            open(f"produtos/originais/{nome}.{ext}", "wb").write(get(img, True))
        else:
            erro = "sem imagem"
    except Exception as e:
        erro = str(e)[:120]
    rows[nome] = {"nome": nome, "pagina": pagina, "imagem": img, "erro": erro}
    print(nome, "|", pagina, "|", erro)
    time.sleep(2)
with open(rel_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["nome", "pagina", "imagem", "erro"]); w.writeheader()
    for r in rows.values(): w.writerow(r)

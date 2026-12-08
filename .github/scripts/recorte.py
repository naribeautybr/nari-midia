"""Recorte de fundo grátis com rembg (MIT, modelo isnet). Lê recorte/pedidos.txt: caminho da foto em produtos/. Gera produtos/recortes/<nome>.png sem alterar a embalagem."""
import os
from rembg import remove, new_session
from PIL import Image
sess = new_session('isnet-general-use')
os.makedirs('produtos/recortes', exist_ok=True)
for linha in open('recorte/pedidos.txt', encoding='utf-8'):
    p = linha.strip()
    if not p or p.startswith('#'): continue
    out = 'produtos/recortes/' + os.path.splitext(os.path.basename(p))[0] + '.png'
    if os.path.exists(out) or not os.path.exists(p): print('pulado', p); continue
    im = Image.open(p).convert('RGBA')
    r = remove(im, session=sess, post_process_mask=True)
    bb = r.getbbox(); r = r.crop(bb) if bb else r
    r.save(out); print('ok', out, r.size)

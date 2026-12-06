"""Monta e valida as Skills da NARI.
  python3 operacao/scripts/skills.py montar   -> injeta _base.md entre os marcadores de cada SKILL.md
  python3 operacao/scripts/skills.py validar  -> confere estrutura, regras e coerência (sai com erro se falhar)
  python3 operacao/scripts/skills.py pacote   -> gera dist/<nome>.skill (zip) para cada Skill
"""
import os, re, sys, zipfile, glob

D = 'operacao/skills'
BASE = open(f'{D}/_base.md').read().strip()
INI, FIM = '<!-- BASE:INICIO -->', '<!-- BASE:FIM -->'
SECOES = ['## Objetivo', '## Entradas', '## Passos', '## Saídas', '## Critérios de qualidade', '## Ferramentas', '## Não faz']
# frases das versões antigas que a Entrega 1.1 aboliu
PROIBIDAS = [r'12\s*[–-]\s*20\s*s', r'sem espaço vazio', r'nota (única|de 0 a 100 somando)', r'CTA FICHA em todo']
ESPERADAS = {
    'nari-qualidade': ['Nota técnica', 'Nota visual', '85', 'Não faz'],
    'nari-copy': ['CTA pelo objetivo', 'compartilhar', 'salvar', 'FICHA'],
    'nari-reels': ['Não há faixa fixa'],
    'nari-direcao-arte': ['Espaço negativo é permitido'],
    'nari-pesquisa-produto': ['(15%)', '(25%)', '(30%)'],
    'nari-command-center': ['tentativas', '30 min', 'bloqueado'],
    'nari-visual-intelligence': ['biblioteca.py --pacote'],
}

def skills():
    return sorted(p for p in glob.glob(f'{D}/*/SKILL.md'))

def montar():
    for p in skills():
        t = open(p).read()
        t = re.sub(re.escape(INI) + r'.*?' + re.escape(FIM), INI + '\n' + BASE + '\n' + FIM, t, flags=re.S)
        open(p, 'w').write(t)
    print('montadas', len(skills()))

def validar():
    erros = []
    nomes = []
    for p in skills():
        t = open(p).read(); pasta = p.split('/')[-2]
        m = re.match(r'---\nname: (.+)\ndescription: (.+)\n---\n', t)
        if not m: erros.append(f'{pasta}: frontmatter inválido'); continue
        nome, desc = m.group(1).strip(), m.group(2).strip()
        nomes.append(nome)
        if nome != pasta: erros.append(f'{pasta}: name "{nome}" diferente da pasta')
        if len(desc) > 1024: erros.append(f'{pasta}: description com {len(desc)} caracteres')
        if '<' in desc or '>' in desc: erros.append(f'{pasta}: description com < ou >')
        for s in SECOES:
            if s not in t: erros.append(f'{pasta}: falta seção {s}')
        if INI + '\n' + BASE + '\n' + FIM not in t: erros.append(f'{pasta}: base comum desatualizada (rode montar)')
        corpo = t.split(INI)[0]
        for pr in PROIBIDAS:
            if re.search(pr, corpo, re.I): erros.append(f'{pasta}: regra antiga encontrada: {pr}')
        for e in ESPERADAS.get(nome, []):
            if e not in corpo: erros.append(f'{pasta}: falta "{e}"')
        for ref in re.findall(r'`(nari-[a-z-]+)`', corpo):
            if not os.path.exists(f'{D}/{ref}/SKILL.md'): erros.append(f'{pasta}: cita Skill inexistente {ref}')
        for scr in re.findall(r'operacao/scripts/[\w.]+', corpo):
            if not os.path.exists(scr): erros.append(f'{pasta}: script inexistente {scr}')
    if len(nomes) != 13: erros.append(f'esperadas 13 Skills, há {len(nomes)}')
    print(f'{len(nomes)} Skills verificadas'); [print('ERRO', e) for e in erros]
    print('OK' if not erros else f'{len(erros)} erro(s)')
    return not erros

def pacote():
    os.makedirs('dist', exist_ok=True)
    for p in skills():
        n = p.split('/')[-2]
        with zipfile.ZipFile(f'dist/{n}.skill', 'w', zipfile.ZIP_DEFLATED) as z:
            z.write(p, f'{n}/SKILL.md')
    print('pacotes em dist/')

if __name__ == '__main__':
    acao = sys.argv[1] if len(sys.argv) > 1 else 'validar'
    if acao == 'montar': montar()
    elif acao == 'pacote': pacote()
    else: sys.exit(0 if validar() else 1)

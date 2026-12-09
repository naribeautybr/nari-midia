# Modelo de status do WhatsApp (venda)

Fichas 1080×1920 em verde-folha (cores da foto de perfil), aprovadas em 09/12/2026.

## Como usar numa conversa nova
Diga: **"use o modelo de status do WhatsApp em operacao/status-whatsapp"** e liste as mudanças no formato `número: texto novo`.

## Estrutura
| Arquivo | Para quê |
|---|---|
| `dados.json` | Um item por produto: marca, nome, spec, `serve` (Para que serve), `checks` (benefícios, só os 3 primeiros aparecem), `chips` (No rótulo), `img` (recorte) |
| `recortes/` | Fotos oficiais recortadas (fundo transparente) |
| `gerar_fichas.py` | `python3 gerar_fichas.py [id ...]` → `saida/fichas/<id>.jpg` (sem id = todas) |
| `capas/*.html` + `gerar_capas.py` | Capa da logo, "20 produtos com entrega imediata" e "Escolha pelo que sua pele pede" |
| `saida/` | Sequência final já numerada na ordem de postagem (000, 00a, 00b, 01…20) |
| `flor.png`, `fontes/` | Flor da logo e fonte Jost |

## Padrão visual
- Fundo verde #306B57, texto off-white #F5F4EF, destaques mostarda #E2A33A; nada de texto semitransparente.
- Carimbo amarelo cheio #FFC72C, letra verde #1F4E3E, só "Poucas unidades" (ou "Entrega imediata").
- Faixa de chamada off-white: "Quer o seu? Responda este status."
- Tamanhos mínimos: título 100 px (cai até 80 se precisar), textos 46–50 px, rótulos 40 px.
- Sem preço, sem promessa de tratamento; benefícios só do que a marca publica.

## Combinado de trabalho (para economizar)
1. Juntar todos os ajustes numa mensagem.
2. Indicar o número da ficha que muda.
3. Mudança visual: testar em 1 amostra antes das 20.
4. Entregar só o ZIP (arquivos soltos só se pedidos).
5. Uma conversa nova por lote, usando este modelo.

Requisitos: `pip install playwright pillow` e `playwright install chromium`.

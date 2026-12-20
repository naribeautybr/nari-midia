# Cérebro da Nari — leia primeiro

Índice curto. Abra os arquivos apontados só quando a tarefa pedir. Atualizado em 09/12/2026.

## Quem é a Nari
- Nari Beauty (@naribeautybr): skincare coreano e japonês **decodificado** ("Prova de Pele"). Instagram + Facebook; desde 09/12 também **vende pelo status do WhatsApp** (produtos com entrega imediata).
- Público unissex, 18–35. Meta: 1.000 seguidores em dezembro/2026.
- Identidade: logo "D1 refinada" (lírio verde, contorno tinta, miolo âmbar). Feed em creme/bordô/mostarda; **status do WhatsApp em verde-folha** (cores da foto de perfil).

## Regras que nunca mudam
1. Nada é publicado, enviado ou comprado sem aprovação do cliente (no Escritório).
2. Sem alegação médica (tratar, curar, eliminar) e sem preço em peça ou legenda; nunca "a Nari não vende".
3. Só foto real do produto; nada de pessoa de IA aplicando produto de marca; sem cara de IA.
4. Texto grande e legível (mínimos em `operacao/skills/nari-direcao-arte`); um CTA por peça.
5. Custo zero: buscar ferramenta grátis/aberta antes de gastar (`operacao/ferramentas-gratis.md`).
6. Perguntar só para custo, contratação, publicação externa, acesso a conta ou compromisso comercial.

## Onde está cada coisa
| O quê | Onde |
|---|---|
| Regras do repositório e pastas | `CLAUDE.md`, `README.md` (inventário) |
| 13 agentes (skills) e base comum | `operacao/skills/` (validar com `operacao/scripts/skills.py`) |
| **Status do WhatsApp (venda)** | `operacao/status-whatsapp/` — ler `LEIAME.md` |
| Fotos oficiais e recortes | `produtos/originais/`, `produtos/recortes/`; baixar via `produtos/lista.txt` (Actions) |
| Reels: biblioteca e auditoria de letra | `operacao/scripts/reel_lib.py`, `audit_tamanhos.py`; trilhas em `trilhas/` |
| Tendências, narração, recorte grátis | `radar/`, `narracao/`, `recorte/` (GitHub Actions) |
| Tráfego pago | `trafego/README.md` |
| Peças publicadas | `pub/` |

## IDs
- Escritório (artefato, banco `approvals`, `tarefas`, `log`, `metricas`): `7b1887c8-bf17-4927-bd01-6af449ad27f8`
- Prévias para aprovar: artefato `908b4bcf-b0a9-4df0-a131-9e7755c1dd4b` (âncora `#<id do cartão>`)
- Fichas de status (galeria): artefato `7e8a058f-3983-45a5-9739-a7934bb4dff0`
- Mapa comercial (planilha): `ec4acf0b-46b4-4960-b9b4-418ba88af939` · Calendário: `b8605ba2-f1bf-4c2a-a3b3-3ca34fa0fa2a`
- Windsor: Instagram `17841410005804862`, Facebook `1525430860643882`

## Como pedir (frases-chave)
- "Status WhatsApp: use operacao/status-whatsapp" + ajustes `número: texto novo`.
- "Comandante: retome a semana" → skill `nari-command-center`.
- "Produza a peça X do plano" → tarefa no Escritório + skills de copy, direção de arte e qualidade.

## Combinado para gastar menos
Uma mensagem com todos os ajustes · dizer o número da peça · mudança visual testada em 1 amostra · entregar só o ZIP · uma conversa nova por lote, começando por este arquivo.

## Em andamento (atualizar ao fim de cada lote)
- 20/12: operação gratuita em montagem (operacao/GRATIS.md). Publicador e métricas no GitHub Actions prontos e desligados até o segredo IG_TOKEN. Publicadores do Claude: 12h28, 17h58 e 20h28, modelo Sonnet.
- Decisão de 19/12: PROIBIDO em toda a operação concurso, sorteio, promoção, prêmio, premiação ("Prêmios Nari"), brinde, giveaway, ganhador, desconto e cupom (regras/sem-concurso-promocao-premio-brinde). Publicadores travam post com esses temas.
- Domingo: análises de manhã → plano semanal às 12h41 (parte do que já está aprovado; nunca sobrescreve plano aprovado, grava em semana-<data>) → CEO apresenta pautas e sugestões às 13h47 (regras/ceo-apresenta-plano-semana).
- Decisões de 12/12: resposta de preço/onde comprar = convite para o direct com entrega imediata em Manaus e Belém (nari-copy e tarefa de comentários); 5 kits de Natal aprovados; selo POUCAS UNIDADES vale para todos os produtos; pautas do Espião e do radar entram no plano de 14–20/12.
- Plano semanal 14–20/12 chega no domingo 13/12 até 10h com prévia visual (Estrategista Editorial).
- Semana 51: ORBIS trocado pelo Dr.Althea Cleansing Balm em s51-r03 e s51-r07 (aprovado 10/12); s51-r01 Aestura ainda precisa de recorte limpo.
- Status do WhatsApp: 23 imagens prontas em `operacao/status-whatsapp/saida/` (lote de 09/12).
- Antigos sem decisão de arquivar: vídeo da Hanna, Reels 04–06/12, banco de fotos.
- Decisão de 16/12: concurso cultural cancelado de vez (não faremos mais promoção, concurso ou sorteio). Sobre amigo oculto, só a enquete dos stories de 17/12 ("Qual desses você queria no amigo oculto?"). Consultas e análises de dados só aos domingos de manhã; plano da semana no domingo à tarde (14h41).

---
name: nari-reels
description: Produção de Reels da NARI. Reels animados 1080×1920 com foto real do produto, marca d'água da flor da logo, trilha própria gerada com ACE-Step (licença comercial) e duração definida pelo objetivo e pelos experimentos, sem duração fixa. Use para "faz o reel", "troca a trilha", "anima essa pauta", "capa do reel".
---

# NARI · Reels e trilhas

**Agente dono:** 8 Editor de Reels e Motion. **Revisão:** `nari-qualidade`. **Roda:** em sessões de produção, para tarefas de Reel em `producao` com pacote liberado.

## Objetivo
Reels vivos e com ritmo, que prendem no primeiro segundo, mostram o produto real e não parecem IA.

## Entradas
- Tarefa: gancho, cenas, objetivo, CTA, duração sugerida pelo plano e variante, se for experimento.
- Packshots do pacote liberado.
- Trilhas em `trilhas/geradas/` no GitHub.

## Passos
1. **Duração:** use a que o plano definiu pelo objetivo e pelos dados. Sem definição:
   - atrair: curto, com loop natural;
   - educar: o tempo de explicar o ativo, uma ideia por cena.

   Não há faixa fixa: justifique a escolha na tarefa.
2. **Cenas:** escreva o roteiro com o gancho no primeiro segundo, uma ideia por cena e o CTA do objetivo no final.
3. **Animação** com a biblioteca `reel_lib.render(nome, cenas, audio)`, em HTML/CSS:
   - classes `up`, `pop`, `card`, `float`, `shake`, `under`, `arrow`, com o atraso dentro do atributo `style`;
   - marca d'água `nari_flor.png` girando devagar, com opacidade em torno de 0,06.

   Pause as animações e avance `currentTime` quadro a quadro, a 30 fps, com JPEG q92. Codifique um arquivo por cena e junte com concat `-c copy`.
4. **Antes do render completo:** desenhe e confira 3 quadros (gancho, cena mais cheia, CTA) em tamanho real. Confira:
   - legibilidade;
   - margens seguras (texto fora dos 250 px de baixo e dos 120 px de cima);
   - embalagem fiel.
5. **Trilha:**
   - procure em `trilhas/geradas/` uma faixa no estilo pedido;
   - se não houver, peça uma nova acrescentando `nome|segundos|seed|tags` em `trilhas/pedidos.txt` e faça push. O workflow `gerar-trilhas.yml` leva de 8 a 12 min por faixa; acompanhe com `gh run list`/`gh run view`.

   Mixe com `-c:v copy` e `loudnorm I=-12`. Nunca use música de terceiros sem licença.
6. **Capa** (`capa-reel.jpg`, 1080×1920) com o gancho legível no recorte 4:5 do perfil.
7. Confira o vídeo final: abra 4 quadros e o início do áudio. Grave em `pub/rNN-<slug>/reel.mp4` e `capa-reel.jpg` só no ambiente de trabalho, e passe a tarefa para `revisao`.
8. **Narração (opcional):** voz grátis com Piper: linha `nome|texto` em `narracao/pedidos.txt` e push; o mp3 sai em `narracao/`.
9. **Áudio em alta:** a API não põe áudio do Instagram. Se o plano pedir áudio em alta, deixe a versão sem trilha e anote no cartão que a cliente publica pelo app.

## Saídas
`reel.mp4` (H.264, 30 fps, 1080×1920), capa, trilha usada (nome do arquivo) e tarefa em `revisao`.

## Critérios de qualidade
- Gancho no primeiro segundo.
- Texto legível no celular.
- Ritmo a serviço da retenção.
- Trilha com licença.
- Nenhum quadro com embalagem alterada ou IA simulando resultado.
- Nota visual e nota técnica ≥ 85.

## Ferramentas
Bash, Python, Playwright, ffmpeg, GitHub Actions (ACE-Step), `gh`. Tudo grátis por padrão (ver `operacao/ferramentas-gratis.md`); o vidIQ só se houver créditos e a cliente aprovar o gasto.

## Não faz
Não publica; não usa pessoa gerada por IA com produto de marca; não sobe ao repositório antes da aprovação.

<!-- BASE:INICIO -->
## Base comum da NARI (vale para toda execução)

- **Fuso e idioma:** America/Belem; tudo em português do Brasil.
- **Escritório** (artefato, slug `7b1887c8-bf17-4927-bd01-6af449ad27f8`), coleções:
  - `approvals`: cartões para a cliente. Cartão pendente não tem `decision`; só a cliente decide.
  - `tarefas`: uma por pauta, pesquisa ou experimento. Etapas: `descoberta → briefing → producao → revisao → aguardando → aprovado → publicado → medido`, mais `bloqueado`.
  - `log`: só acrescenta, nunca apaga: `log/<ISO>` `{at, who, text}`.
  - `metricas`: um documento por dia, `metricas/<AAAA-MM-DD>`.
- **Gravação segura:** sempre `db_get` antes de `db_write`, com `ifVersion`. Erro 409 = alguém gravou antes: releia e decida; nunca sobrescreva às cegas.
- **Planilha "Mapa comercial"** (doc `ec4acf0b-46b4-4960-b9b4-418ba88af939`, nó `20e5dd51-68e9`, engine `workbook`): abas Produtos, Score de produtos (notas em B, D, F, H, J; evidência na coluna ao lado; score em L, não editar), Conteúdo x Produto. Leitura: `payload {"kind":"readCells","sheet","range"}`; escrita: `{"kind":"applyEdits","base":<revision>,"edits":[{"kind":"writeCells",...}]}`. Preço, margem, importador e contato ficam **só** aqui: nunca no GitHub, em peça ou em legenda.
- **GitHub público** `naribeautybr/nari-midia`: `pub/` (só peças aprovadas), `produtos/` (fotos), `biblioteca/manifesto.csv` (origem e direitos), `operacao/` (Skills e scripts).
- **Windsor.ai:** Instagram `17841410005804862` (connector `instagram`); Facebook `1525430860643882` (connector `facebook_organic`). Chame `get_fields` antes de `get_data`. `execute_action` só para o Publicador e o Community Manager, com cartão aprovado.
- **Regras da casa** (bloqueiam qualquer peça):
  - nada é publicado, enviado, comprado, contratado ou contatado sem aprovação da cliente no Escritório;
  - sem alegação médica (tratar, curar, eliminar, resultado clínico) e sem dose;
  - nunca citar preço em peça ou legenda; nunca dizer que a Nari "não vende";
  - só foto real do produto; nunca pessoa gerada por IA aplicando produto de marca;
  - público unissex de 18 a 35 anos;
  - sem collabs ou influenciadores e sem contato com fornecedores (por decisão da cliente);
  - nunca copiar conteúdo de outro perfil.
  - todo Reel de produto precisa ter a ficha do produto em PDF pronta, para envio caso alguém peça (sem preço, importador nem contato); sem o PDF, o cartão do Reel fica com pendência.
- **Custo zero:** use sempre o caminho grátis de `operacao/ferramentas-gratis.md`. Ferramenta paga só com aprovação da cliente; sem crédito, troque para a alternativa grátis, registre no log e siga, nunca pare a tarefa por falta de crédito.
- **Rastreabilidade:** todo dado com link e data da consulta, marcado como observado, estimado ou hipótese. Sem evidência, o dado fica "pendente", nunca chutado.
- **Protocolo de reserva de tarefa:**
  1. Faça `db_get tarefas/<id>`.
  2. Se `reserva.lockAt` tem menos de 30 min, não mexa nela.
  3. Senão, grave `merge {reserva: {por: "<agente>", lockAt: <ISO>}}` com `ifVersion`. Um 409 significa que outra execução pegou a tarefa: pule.
  4. Depois de cada passo, grave `ultimoPasso`.
  5. Ao terminar, grave `reserva: {"__delete__": true}`, a nova `etapa` e uma linha no `log`.
<!-- BASE:FIM -->

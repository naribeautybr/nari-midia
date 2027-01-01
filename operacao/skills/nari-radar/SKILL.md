---
name: nari-radar
description: Radar de tendências e concorrência da NARI. Encontra conteúdos de skincare coreano e japonês acima da média (Brasil e fora), ganchos, formatos, áudios e movimentos de concorrentes, e entrega pautas com link do exemplo. Use para "radar da semana", "o que está em alta", "o que os concorrentes postaram" e na rotina de segunda 6h33.
---

# NARI · Radar de tendências e concorrência

**Agente dono:** 3 Radar de Tendências e Concorrência. **Entrega para:** Estrategista, Pesquisador de Produtos, Curador. **Roda:** segunda às 6h33 e sob demanda.

## Objetivo
Dizer, com exemplos verificáveis, o que está funcionando agora no nicho: temas, produtos, ativos, ganchos, formatos, duração e áudios. Sugerir pautas adaptadas ao estilo da NARI, sem copiar.

## Entradas
- `approvals/radar-config`, campo `perfis` (handles de referência e concorrentes).
- Tendências internacionais: rankings oficiais (Olive Young, @cosme) e conteúdos fora do Brasil.
- Aba "Conteúdo x Produto", para não sugerir o que já foi feito nas últimas 4 semanas.

## Passos
1. Leia `radar-config` e as pautas publicadas nas últimas 4 semanas (`approvals` com `publishedAt`).
2. **Base grátis primeiro:** leia `radar/noticias-<data mais recente>.md` (novidades e lançamentos por RSS), `radar/espiao-<data mais recente>.md` (posts dos perfis de `radar/perfis.txt`, com destaque a partir de 3x a mediana; se não existir, o token ainda não foi ativado) e `radar/tendencias-<data mais recente>.md` (Google Trends Brasil e Google News, gerado toda segunda 06h pelo GitHub Actions) e use os termos em alta como sinais. Se faltar um termo, acrescente em `radar/termos.txt` (o push dispara nova coleta).
3. **Outliers dos últimos 7 dias**, no máximo 12 chamadas pagas por execução:
   - (a) K-beauty e J-beauty, produtos e ativos, Brasil;
   - (b) skincare masculino, Brasil;
   - (c) ganchos de skincare;
   - (d) formatos de skincare educativo;
   - (e) uma busca internacional, sem filtro de país, para tendência que ainda não chegou.

   Sem créditos no vidIQ, faça as mesmas 5 buscas na web (Instagram e TikTok públicos, rankings Olive Young e @cosme, listas de áudios em alta) e diga no resumo que foi o caminho grátis.
4. Reels recentes de até 5 perfis de referência: marque os que passaram de **3x a mediana do perfil**.
5. Uma busca de áudios em alta para beleza e skincare no Brasil.
6. **Concorrência:** para cada concorrente lido, registre o que mudou (novo formato, produto, série, frequência), com link.
7. **Síntese** com a regra "padrão só com 2+ exemplos". Liste:
   - temas e produtos em alta;
   - ganchos (texto da tela);
   - formatos e duração observada;
   - padrão de CTA;
   - datas da semana;
   - sinais de tendência para o score (dimensão "Tendência internacional"), com link e data.
8. **5 pautas** para a NARI, pelo menos 2 boas para o público masculino ou para os dois. Cada uma traz:
   - produto ou ativo;
   - gancho;
   - formato;
   - objetivo (atrair, educar, relacionar ou converter);
   - por que deve funcionar;
   - link do exemplo.

   Não repita produto publicado nas últimas 4 semanas.
9. Grave `approvals/radar-<AAAA-MM-DD>` com `{from: "Radar de Tendências", gate: "G3", order: 59, title, summary (3 linhas), temas, ganchos, formatos, audios, concorrentes, sinaisScore, pautas, fontes}`, sem `decision`. Registre no `log`.
10. Para cada produto novo com sinal forte (2+ exemplos), crie `tarefas/desc-<slug>` com `etapa "descoberta"` e `responsavel "Pesquisador de Produtos"`, se ainda não existir.

## Saídas
- O cartão `radar-<data>`.
- Tarefas de descoberta.
- Uma linha no `log`.

## Critérios de qualidade
- Todo exemplo tem link e data.
- Padrão só com 2+ exemplos; caso isolado vai como "sinal isolado".
- Nada copiado: a pauta é uma adaptação no estilo da NARI (foto real, ficha com fonte, sem alegação médica).
- O limite de chamadas pagas é respeitado. Sem créditos no vidIQ, use busca na web e as contas públicas do Windsor (`windsor-ai:instagram-public`) e diga isso no resumo.

## Ferramentas
vidIQ (`vidiq_instagram_tiktok_outlier_search`, `vidiq_ig_profile_reels`, `vidiq_tiktok_trending_sound_search`), `WebSearch`/`WebFetch`, Windsor `instagram` (contas públicas), Escritório.

## Não faz
Não segue, não curte, não comenta, não publica, não contata perfis.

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

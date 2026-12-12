---
name: nari-performance
description: Coleta diária de métricas da NARI (Instagram e Facebook pelo Windsor), retrato do dia no Escritório, medição de cada post em 24 h e 7 dias e comparação semana contra semana e contra a meta de seguidores. Use para "como estão os números", "quantos seguidores", "mede o post", "coleta do dia" e na rotina diária das 23h.
---

# NARI · Performance (coleta e painel)

**Agente dono:** 12 Analista de Dados e Growth. **Usada por:** Estrategista, Comandante, Content Intelligence. **Roda:** diariamente às 23h (coleta) e sob demanda.

## Objetivo
Ter, todo dia, um retrato confiável dos números para o painel, o plano e o relatório executivo, sem estimativa disfarçada.

## Entradas
- Windsor `instagram`, conta `17841410005804862`:
  - perfil: `followers_count` (só o valor de hoje, sem histórico), `reach` (diário);
  - por post: `media_id`, `date`, `media_type`, `media_product_type`, `media_permalink`, `media_reach`, `media_views`, `media_like_count`, `media_comments_count`, `media_saved`, `media_shares`, `media_follows`, `media_profile_visits`.
- Windsor `facebook_organic`, Página `1525430860643882`: seguidores, alcance e posts (confira os nomes com `get_fields`).
- `approvals` publicados (`publishedAt`, `mediaId`), `tarefas` e a meta vigente (`approvals/meta-*`).

## Passos
1. Rode `get_fields` nos dois conectores. Campo inexistente vira "n/d", com o motivo no retrato.
2. **Retrato do dia:** grave `metricas/<AAAA-MM-DD>` com `{coletadoEm, instagram: {seguidores, alcanceDia, posts: [...]}, facebook: {...}, faltando: [...]}`.
   - `followers_count` só existe para hoje, então é este retrato diário que forma o histórico de seguidores. Não pule dias.
   - Se um dia ficou sem coleta, registre "sem coleta" no dia seguinte; não interpole.
3. **Medição de posts:** para cada post publicado há cerca de 24 h ou cerca de 7 dias, grave na tarefa:
   - `medicao24h` ou `medicao7d`, com alcance, visualizações, salvamentos, compartilhamentos, comentários, seguidores e visitas;
   - depois dos 7 dias, `etapa: "medido"`.
4. **Comparação** (sob demanda ou no domingo):
   - semana atual contra a anterior: seguidores ganhos, alcance, médias por formato;
   - seguidores contra a meta da semana;
   - melhor e pior post, com o motivo provável marcado como hipótese.
5. Registre no `log` uma linha curta. A resposta final só traz os números do dia e o que faltou.

## Saídas
`metricas/<data>`, medições nas tarefas e, quando pedido, a tabela de comparação para o Comandante ou o painel.

## Critérios de qualidade
- Todo número traz a data da coleta e a fonte. Se o Windsor devolver `cache_age`, anote a idade do dado.
- Campos não somáveis (seguidores, alcance) não são somados entre dias.
- "n/d" nunca vira zero.

## Ferramentas
Windsor `get_fields`/`get_data` (só leitura), Escritório. Relatórios prontos: `windsor-ai:instagram-report`, `windsor-ai:social-report`. Tráfego pago: `agente-trafego-pago` e as Skills `meta-*`, sem duplicar.

## Não faz
Não publica, não responde, não altera anúncio nem verba.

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

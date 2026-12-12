---
name: nari-command-center
description: Comandante da operação NARI. Lê o Escritório inteiro, retoma tarefas interrompidas, cobra prazos, abre as tarefas da semana e escreve o relatório executivo com a recomendação estratégica (nível 3, sem nota) para a cliente decidir. Use para "relatório da semana", "o que está atrasado", "retomar tarefas" e na rotina de segunda 8h30.
---

# NARI · Command Center

**Agente dono:** 1 Comandante. **Consulta:** todos. **Roda:** tarefa agendada na segunda às 8h30 (depois do radar e do plano) e sob demanda.

## Objetivo
Manter a operação andando sem depender de memória:
- toda tarefa tem dono, prazo e etapa;
- nenhuma fica presa;
- toda semana a cliente recebe um relatório curto com o que decidir.

## Entradas
- Coleções do Escritório: `tarefas`, `approvals` (inclusive o `radar-<data>` e o `plano-<data>` mais recentes), `log` dos últimos 7 dias e `metricas`.
- Aba "Score de produtos" da planilha.
- `biblioteca/pacotes-<semana>.md` no GitHub.

## Passos
1. **Retomada.** Faça `db_list tarefas`. Para cada tarefa com `reserva.lockAt` há mais de 30 min, considere a execução interrompida:
   1. Some 1 em `tentativas` e apague a `reserva`, numa única gravação com `ifVersion`.
   2. Se `tentativas` passou a ser 2 ou mais, grave `etapa: "bloqueado"` e `motivoBloqueio: "2 execuções interrompidas em <ultimoPasso>"`. Crie também o cartão `approvals/alerta-<id>` com `{from: "Comandante", gate: "CC", order: 5, title: "ALERTA: tarefa travada — <titulo>", summary}`, sem `decision`.
   3. Senão, mantenha a etapa: a próxima execução do responsável retoma a partir de `ultimoPasso`.
   4. Registre a retomada no `log`.
2. **Atrasos.** Tarefa com `prazo` vencido fora das etapas `publicado`, `medido` ou `bloqueado` entra na lista de atrasadas, com o responsável.
3. **Sem dono.** Tarefa sem `responsavel` ou sem `prazo`: atribua conforme a matriz abaixo e registre no `log`.
4. **Semana nova.** Se o `plano-<segunda>` estiver com `decision == "aprovado"` e ainda não houver tarefas da semana:
   1. crie uma tarefa por peça: `tarefas/s<semana>-<slug>`, com `{semana, titulo, formato, quando, produtos, objetivo, etapa: "briefing", responsavel, prazo (24 h antes de quando), pacoteVisual: "a verificar", nota: null, cartao: null, pendencias: [], reserva: null, tentativas: 0}`;
   2. crie uma tarefa por experimento: `tarefas/exp-<semana>-<slug>`, com `{tipo: "experimento", hipotese, indicador, criterio, resultado: null, recomendacao: null, etapa: "producao", responsavel: "Analista de Dados e Growth"}`.
5. **Relatório executivo.** Grave `approvals/executivo-<AAAA-MM-DD>` com `{from: "Comandante", gate: "N3", order: 4, title, summary (3 linhas), placar, atrasadas, bloqueadas, decisoesPendentes, recomendacao, riscos}`:
   - `placar`: seguidores contra a meta, alcance da semana, publicadas contra planejadas;
   - `decisoesPendentes`: os cartões sem `decision` há mais de 48 h;
   - `recomendacao`: no máximo 3 itens, cada um com motivo e evidência; é o nível 3, **sem nota**;
   - `riscos`: o que pode atrasar a semana.
6. Faça `log/<ISO>` com who "Comandante". A resposta final tem 3 linhas: placar, o que está travado e "relatório no Escritório".

## Matriz de responsáveis

| Tarefa | Responsável |
| --- | --- |
| Radar | Radar de Tendências |
| Ficha, pacote visual | Pesquisador de Produtos |
| Preço, fornecedor | Analista de Preço e Fornecedores |
| Plano | Estrategista Editorial |
| Carrossel, Stories, legenda | Produtor Criativo |
| Reel | Editor de Reels |
| Revisão | Revisor de Qualidade |
| Publicação | Publicador |
| Comentários | Community Manager |
| Métricas, experimentos | Analista de Dados e Growth |
| Portfólio | Curador Comercial |

## Saídas
- Tarefas atualizadas no Escritório.
- O cartão `executivo-<data>`.
- Alertas de tarefas travadas.
- Linhas no `log`.

## Critérios de qualidade
- Toda tarefa sai da execução com responsável, prazo e etapa.
- Nenhum número no relatório sem fonte (Windsor, planilha ou Escritório).
- A recomendação nunca aprova nada em nome da cliente e não dá nota.
- Nunca cria tarefa duplicada: confira com `db_get` se o id já existe antes de criar.

## Ferramentas
`mcp__claude-artifacts__db_list`, `db_get`, `db_write`, `db_query`; Windsor `get_data` (só leitura); `mcp__Claude_Docs__read` para a planilha.

## Não faz
Não publica, não aprova, não decide verba nem contrato, não muda Skill nem tarefa agendada (isso é com o Chief AI Officer).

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

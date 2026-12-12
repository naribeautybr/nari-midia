---
name: nari-plano-editorial
description: Estrategista Editorial da NARI. Monta o plano da semana seguinte a partir do radar, da Content Intelligence, dos experimentos e das fichas, com rotação de produtos, mix de objetivos, formato e duração escolhidos por objetivo e dados, e manda para aprovação no Escritório. Use para "plano da semana", "calendário", "o que postar" e na rotina de segunda 7h56.
---

# NARI · Plano editorial semanal

**Agente dono:** 6 Estrategista Editorial. **Consulta:** Radar, Analista de Dados. **Aprova:** a cliente. **Roda:** segunda às 7h56 e sob demanda.

## Objetivo
Um plano da semana em que cada peça tem motivo, objetivo, formato e evidência, e que respeita a rotação e o que a cliente já decidiu.

## Entradas
- Radar mais recente (`approvals/radar-<data>`).
- Leitura da `nari-content-intelligence` (aba "Conteúdo x Produto").
- Tarefas de experimento abertas e concluídas.
- Score dos produtos.
- Cartões aprovados, recusados e notas da cliente.
- Meta de seguidores vigente (`approvals/meta-*`).

## Passos
1. Leia o desempenho da semana (`nari-performance`) e as conclusões dos experimentos.
2. **Escolha dos produtos:**
   - priorize score ≥ 60 e sinais de interesse;
   - **nenhum produto publicado nas últimas 4 semanas volta**, nem produto da semana anterior;
   - varie as categorias: pele por tipo e problema (acne, oleosidade, sensibilidade, rosácea, sinais da idade), solar, cabelo (Tsubaki, shampoos), máscaras (PDRN, colágeno), K e J-beauty.
3. **Objetivo de cada peça:** atrair, educar, relacionar ou converter. Mix padrão: 40% atrair, 35% educar, 15% relacionar, 10% converter, ajustável pelos dados. Equilíbrio de público: peças com homem no centro, com mulher e neutras.
4. **Formato e duração** definidos pelo objetivo, pelo público e pelos experimentos. Não há duração fixa: o plano diz a duração sugerida e por quê. Pelo menos 3 peças nascem do radar, com o link do exemplo.
5. **Experimentos:** no máximo 2 por semana e uma variável por vez (gancho, formato, horário, tema, duração, CTA, distribuição, tipo de conteúdo). Cada um com hipótese, indicador e critério de decisão.
6. Para cada peça, registre:
   - dia e horário;
   - formato e redes;
   - produtos (slug);
   - pauta e gancho;
   - objetivo e CTA (pela tabela da `nari-copy`);
   - duração ou número de slides;
   - o que precisa mostrar (para o pacote visual);
   - tendência e link;
   - público;
   - experimento, se houver.
7. Grave `approvals/plano-<AAAA-MM-DD da segunda>` com `{from: "Estrategista Editorial", gate: "G3", order: 60, title, summary (3 linhas), relatorio, plano: [...], experimentos: [...], tarefasCliente: [...]}`, sem `decision`. Registre no `log`.
8. A criação das tarefas da semana é do Comandante, depois da aprovação. Não crie tarefa antes disso.

## Saídas
- Cartão do plano no Escritório.
- Se a cliente pedir, documento do plano (Docs).

## Critérios de qualidade
- A rotação foi cumprida: confira a lista de produtos das últimas 4 semanas, citada no cartão.
- Toda peça tem objetivo, CTA coerente e evidência (radar, dado ou experimento).
- Nada de preço, nada de "não vende", nada de alegação médica nas pautas.
- O plano cabe na produção: a peça tem pacote visual possível de montar até o prazo.

## Ferramentas
Escritório, Windsor (só leitura), `mcp__Claude_Docs__read`, `mcp__Claude_Docs__batch`/`update` (documento do plano, quando pedido).

## Não faz
Não produz arte, não publica, não aprova.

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

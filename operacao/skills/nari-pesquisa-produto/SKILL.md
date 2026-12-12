---
name: nari-pesquisa-produto
description: Ficha padronizada de produto K-beauty ou J-beauty (origem como parâmetro) com o NARI Product Intelligence Score de 0 a 100 (pesos 15/25/15/30/15), cada nota com evidência, link e data. Use para "pesquisa o produto X", "ficha do X", "dá nota para X" e para as tarefas em etapa descoberta.
---

# NARI · Pesquisa de produto e Product Intelligence Score

**Agente dono:** 4 Pesquisador de Produtos. **Consulta:** Analista de Preço (viabilidade). **Usada por:** Curador, Radar, Estrategista. **Roda:** quarta e sob demanda, e sempre que houver tarefa em `descoberta`.

## Objetivo
Transformar um produto em uma ficha verificável e numa nota comparável. Nenhum número sem link e data.

## Entradas
- Marca e produto, ou a `tarefas/desc-<slug>`.
- Origem: coreia ou japao.
- Fontes:
  - site oficial da marca;
  - INCI (lista de ingredientes) publicada pela marca ou por varejista autorizado;
  - rankings oficiais;
  - marketplaces brasileiros;
  - consultas públicas da Anvisa.

## Passos
1. Faça a reserva da tarefa, se houver uma.
2. **Identificação:**
   - nome exato, versão e volume;
   - origem e fabricante;
   - categoria (pele, cabelo, corpo, solar);
   - tipo de pele ou problema que a marca declara;
   - ativos principais com a concentração declarada (ou "não declarada");
   - modo de uso conforme a marca.
3. **Alegações:** copie só as alegações cosméticas que o fabricante publica, com o link. Nunca transforme alegação em promessa de resultado.
4. **Score:** preencha as 5 dimensões da aba "Score de produtos", com notas de 0 a 5. As notas 2 e 4 ficam entre os patamares e exigem a evidência escrita ao lado.

| Dimensão (peso) | 5 | 3 | 1 |
| --- | --- | --- | --- |
| Tendência internacional (15%) | 2+ conteúdos fora do Brasil com 10x a mediana do criador em 30 dias, ou top 10 em ranking oficial | 1 desses sinais ou matéria de veículo reconhecido | nenhum sinal |
| Interesse no Brasil (25%) | 2+ conteúdos BR com 10x a mediana, selo de vendas em marketplace (link e data) e pedidos da audiência | 2 desses 3 sinais | nenhum sinal |
| Concorrência e oportunidade (15%) | vendido em até 2 lojas nacionais conferidas e pouco explicado | 3 a 9 lojas | 10+ lojas, presente nas grandes redes, tema saturado |
| Viabilidade e margem (30%) | fornecedor verificado, Anvisa confirmada, margem estimada de 35%+ | fornecedor identificado, Anvisa confirmada, margem de 20% a 35% | sem fornecedor ou sem regularização |
| Potencial de conteúdo (15%) | pacote visual completo, tema com resultado acima da média em "Conteúdo x Produto" e pauta inédita | 2 desses 3 | 0 ou 1 |

   - A nota 0 é para quando a evidência mostra o contrário (por exemplo, produto irregular).
   - A viabilidade vem da Skill `nari-preco-fornecedor`. Sem ela, deixe a dimensão vazia.
   - O potencial de conteúdo vem de `nari-visual-intelligence` e `nari-content-intelligence`.
   - A célula vazia faz a fórmula mostrar "pendente": não preencha sem evidência.
5. **Gravação na planilha:** aba "Score de produtos", uma linha por produto. Cada nota fica na coluna da dimensão e a evidência (link + data + tipo) na coluna ao lado. Leia a revisão antes de escrever (`readCells`) e não altere a fórmula da coluna de score.
6. **Ficha pública:** escreva `inteligencia/produtos/<slug>.md` no GitHub, com identificação, ativos, alegações do fabricante e fontes. Ela **não** leva preço, margem, fornecedor nem contato.
7. **Foto:** se o produto não tem foto em `produtos/`, acrescente `<slug>|<url da página oficial ou do varejista>` em `produtos/lista.txt` (dispara o download) e marque a tarefa com `pendencias: ["pacote visual"]`.
8. Passe a tarefa para `briefing` se a nota for 60 ou mais, com as 5 dimensões preenchidas. Senão, `etapa "descoberta"` com o que falta. Registre no `log`.

## Saídas
- Linha na aba "Score de produtos".
- Ficha pública em `inteligencia/produtos/`.
- Pedido de foto, quando necessário.
- Tarefa atualizada.

## Critérios de qualidade
- Os campos estão preenchidos ou marcados como "não encontrado".
- Cada dado traz fonte e data, e o tipo: observado, estimado ou hipótese.
- A soma de compras da Amazon sem link e data não conta como evidência.
- Nenhuma nota é chutada.

## Ferramentas
`WebSearch`/`WebFetch`, `mcp__Claude_Docs__read`/`update` (planilha), Bash + git (ficha e `lista.txt`), Escritório.

## Não faz
Não contata marca nem fornecedor, não estima margem por conta própria (pede à `nari-preco-fornecedor`), não recomenda compra.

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

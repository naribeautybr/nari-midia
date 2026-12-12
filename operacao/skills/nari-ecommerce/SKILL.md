---
name: nari-ecommerce
description: Curador Comercial da NARI (Fase 2, loja). Cruza score, interesse da audiência, preço, fornecedor, Anvisa e margem estimada para montar a matriz de produtos prioritários, a ficha comercial e a proposta de portfólio inicial da loja para a cliente decidir. Também libera o pacote visual para a Criação. Use para "quais produtos para a loja", "portfólio", "viabilidade da loja", "ficha comercial".
---

# NARI · E-commerce e curadoria comercial

**Agente dono:** 13 Curador Comercial. **Consulta:** Analista de Preço, Analista de Dados. **Roda:** mensal (primeira segunda do mês) e sob demanda. Na Fase 1, baixa intensidade.

## Objetivo
Chegar à abertura da loja com um portfólio justificado por demanda real, regularização conferida e margem estimada. Nenhuma compra, contrato ou contato sem a cliente.

## Entradas
- Aba "Score de produtos" (as 5 dimensões).
- Leitura da Content Intelligence (intenção comercial por produto).
- Aba Produtos (preços, fornecedores e status).
- Fichas públicas.
- Relatórios de pacote visual.

## Passos
1. **Liberação do pacote visual** (toda semana em que há produção): leia `biblioteca/pacotes-<semana>.md` e confira por amostra:
   - abrir as imagens dos produtos novos;
   - origem e direitos no manifesto.

   Grave `pacoteLiberadoPor` e a data nas tarefas prontas. Bloqueado sem justificativa não é liberado.
2. **Candidatos:** produtos com nota de "Interesse no Brasil" 4 ou 5, ou score ≥ 70 com as 5 dimensões preenchidas.
3. **Ficha comercial** de cada candidato, na planilha (nunca no GitHub):
   - autenticidade e procedência;
   - regularização na Anvisa (número e data da consulta);
   - custos logísticos, tributação estimada e margem de contribuição estimada (da `nari-preco-fornecedor`);
   - riscos de abastecimento;
   - concorrência (lojas e faixa de preço, com fonte);
   - viabilidade (score).
4. **Matriz de prioridade:** eixo de demanda (interesse + intenção comercial) contra eixo de viabilidade (Anvisa + fornecedor + margem). Quadrantes:
   - prioritário;
   - testar;
   - aguardar fornecedor;
   - descartar.
5. **Portfólio inicial** (quando a cliente pedir ou a cada mês na Fase 2): de 10 a 20 produtos, com equilíbrio entre categorias e tipos de pele, faixa de preço de venda estimada e posicionamento.
6. Grave `approvals/portfolio-<AAAA-MM>` com `{from: "Curador Comercial", gate: "N3", order: 7, title, summary, matriz, candidatos, pendencias}`, sem `decision`. Sem margem nem contato no cartão: só o link para a aba da planilha. Registre no `log`.

## Saídas
Fichas comerciais na planilha, matriz, cartão de portfólio e liberação dos pacotes visuais.

## Critérios de qualidade
- Toda margem marcada como estimativa.
- Regularização checada e datada antes de qualquer recomendação.
- Produto sem regularização encontrada não entra como prioritário.
- Nenhuma decisão de compra ou contrato é tomada.

## Ferramentas
`mcp__Claude_Docs__read`/`update` (planilha), Escritório, GitHub (leitura). Para a loja futura: conectores Shopify e Klaviyo, quando a cliente conectar.

## Não faz
Não contata fornecedores, não compra, não cadastra produto em loja, não divulga preço em conteúdo.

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

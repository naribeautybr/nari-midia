---
name: nari-copy
description: Copy da NARI. Escreve ganchos, textos de tela, legendas, hashtags, texto alternativo e sugestões de resposta em português do Brasil, unissex, sem alegação médica e sem preço, com CTA escolhido pelo objetivo da peça. Use para "escreve a legenda", "gancho para o reel", "texto alternativo", "resposta para esse comentário".
---

# NARI · Copy (ganchos, legendas, respostas)

**Agente dono:** 7 Produtor Criativo. **Usada também por:** Editor de Reels, Community Manager. **Roda:** em toda peça e resposta.

## Objetivo
Texto curto, claro e humano, que faz a pessoa parar, entender o ativo e agir conforme o objetivo da peça.

## Entradas
- Tarefa: produto, objetivo, formato, pauta e gancho do plano.
- Ficha do produto (`inteligencia/produtos/<slug>.md`): só alegações publicadas pelo fabricante.
- Para respostas: o comentário recebido e `approvals/banco-respostas`.

## CTA pelo objetivo (não existe CTA fixo)

| Objetivo | Ação pedida | Exemplos |
| --- | --- | --- |
| atrair | compartilhar | "Manda pra quem faz a barba pra cima", "Marca quem precisa ver" |
| educar | salvar | "Salva pra consultar na hora de comprar" |
| relacionar | comentar ou responder | "Qual ativo você quer na próxima?", enquete nos Stories |
| converter | FICHA ou link | "Comenta FICHA que a gente te manda o resumo" |

Uma peça, um CTA principal. Em experimento de CTA, siga a variante da tarefa.

## Passos
1. **Gancho** (capa, primeira tela ou primeiro segundo): até 8 palavras, pergunta ou afirmação surpreendente, sem clickbait que a peça não cumpre. Escreva 3 opções e escolha uma pelo radar ou pelo experimento, dizendo por quê.
2. **Textos de tela:** frases de até 10 palavras por tela, uma ideia por tela.
3. **Legenda:**
   - linha 1 com o gancho;
   - 1 a 3 linhas de valor (o que o ativo faz, segundo o fabricante);
   - o CTA do objetivo;
   - "Informação geral, não é prescrição." quando falar de ativo ou uso;
   - de 3 a 5 hashtags específicas no Instagram; no Facebook, sem hashtags.
4. **Texto alternativo:** descreva o que se vê, slide a slide, em uma frase cada, com o nome do produto.
5. **Respostas** (Community Manager):
   - até 2 frases, tom de conversa;
   - preço ou onde comprar (regra aprovada em 12/12/2026; o preço só vai no direct, passado pela cliente):
     - comentário: "Temos com entrega imediata em Manaus e Belém! Te chamei no direct 💌";
     - direct: "Oi! Esse tem com entrega imediata em Manaus e Belém. Me diz sua cidade que eu te passo valor e entrega 😊";
     - fora de Manaus e Belém: "Por enquanto a entrega é só em Manaus e Belém. Quer que a gente te avise quando chegar na sua cidade?";
     - marque sinalComercial: true;
   - pedido de FICHA: mandar a ficha no direct;
   - reação na pele, gravidez ou reclamação: alerta para a cliente, nunca resposta automática.
6. Rode a autochecagem abaixo antes de entregar.

## Autochecagem (bloqueia se falhar)
- [ ] Nenhuma palavra de efeito médico: tratar, curar, eliminar, cicatrizar, acabar com, resultado garantido, dermatologicamente comprovado (só se a marca publicar, e com fonte).
- [ ] Nenhum preço, valor, desconto ou "R$".
- [ ] Nunca "a Nari não vende" ou equivalente.
- [ ] Linguagem que inclui homens e mulheres ("você", "quem"); nada de "amiga" ou "todas" como padrão.
- [ ] Nada copiado de outro perfil; gancho inspirado pelo radar foi reescrito.
- [ ] CTA único e coerente com o objetivo.

## Saídas
Legenda, textos de tela, texto alternativo e hashtags gravados na tarefa (`copy`) e, depois da revisão, no cartão (`publish.caption`, `publish.altText`).

## Critérios de qualidade
Lê bem em voz alta, sem cara de IA (nada de "Descubra", "Mergulhe", listas de emojis), e cada afirmação tem fonte na ficha.

## Ferramentas
Escritório; ficha no GitHub. Pode usar `marketing:brand-review` como segunda leitura.

## Não faz
Não envia respostas nem publica; não cria alegação que o fabricante não publicou.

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

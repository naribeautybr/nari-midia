---
name: nari-qualidade
description: Revisor de Qualidade da NARI. Dá duas notas separadas a cada peça, técnica (0 a 100) e visual (0 a 100), cada uma com mínimo de 85, aplica os bloqueios, lista correções e só então cria o cartão para a cliente. Não dá nota estratégica (nível 3 é da cliente). Use para "revisa essa peça", "nota da peça", "pode mandar pra aprovação?".
---

# NARI · Qualidade (níveis 1 e 2)

**Agente dono:** 9 Revisor de Qualidade. **Usada por:** todos, antes de enviar. **Roda:** em toda tarefa que entra em `revisao`.

## Objetivo
Nada chega à cliente com erro, risco ou cara de amador. A decisão estratégica continua sendo dela.

## Entradas
- Arquivos da peça (JPGs ou MP4 e capa) e prancha ou quadros.
- `copy` (legenda, textos de tela, texto alternativo).
- Ficha do produto e fontes.
- Manifesto da biblioteca.
- Tarefa (objetivo, CTA, experimento).

## Bloqueios (barram com qualquer nota)
- Erro factual relevante; produto, versão ou foto errados.
- Alegação médica ou não publicada pelo fabricante.
- Preço na peça ou na legenda; "não vende".
- Embalagem ou rótulo alterados; imagem de IA simulando resultado na pele ou pessoa aplicando produto de marca.
- Texto ilegível no celular; marca d'água de terceiros.
- Material sem registro de origem no manifesto.
- Conteúdo copiado de outro perfil.

## Nota técnica (0 a 100)

| Critério | Pontos |
| --- | --- |
| Dados e fontes corretos, com link e data | 30 |
| Produto, versão e foto certos; arquivos do manifesto | 20 |
| Só alegações cosméticas do fabricante; aviso "Informação geral, não é prescrição." quando cabe | 20 |
| Regras da casa e CTA coerente com o objetivo (tabela da `nari-copy`) | 15 |
| Especificação: tamanho, numeração, texto alternativo, hashtags, duração conforme o plano, áudio normalizado | 15 |

## Nota visual (0 a 100)

| Critério | Pontos |
| --- | --- |
| Leitura no celular: mensagem principal em até 2 s e nenhum texto abaixo dos tamanhos mínimos da `nari-direcao-arte` (texto abaixo do mínimo zera este critério) | 15 |
| Composição: equilíbrio, respiro, foco; espaço negativo com intenção | 15 |
| Tratamento do produto: embalagem fiel, recorte limpo, escala, luz e sombra | 15 |
| Tipografia e design editorial | 10 |
| Coerência de marca sem repetir o mesmo layout | 10 |
| Storytelling visual | 10 |
| Informação visualizada (infográfico, comparativo) | 10 |
| Movimento e ritmo (Reels). Em peça estática, estes pontos vão para Composição | 10 |
| Acabamento e originalidade (não parece modelo pronto nem IA) | 5 |

A régua é o padrão editorial de campanhas internacionais de skincare (Sulwhasoo, Laneige, Shiseido, Aesop), não uma fórmula fixa.

## Passos
1. Faça a reserva da tarefa.
2. Abra cada arquivo. Para imagens, veja todas e a prancha; para Reels, 4 a 6 quadros (gancho, meio, CTA) e a capa.
3. Confira os bloqueios. Se houver algum, a tarefa volta para `producao`: grave `bloqueios` e `correcoes` e pare.
4. Pontue a nota técnica e a nota visual separadamente, critério a critério, com uma frase de motivo em cada um.
5. Se alguma das duas ficar abaixo de 85, a tarefa volta para `producao` com `correcoes` objetivas (o quê, onde, como).
   - O limite é de 3 voltas. Na quarta, crie um alerta para o Comandante.
6. Se as duas ficarem em 85 ou mais:
   - Suba os arquivos para o **artefato privado de origem**, slug `908b4bcf-b0a9-4df0-a131-9e7755c1dd4b`, nos caminhos `pub/<id>/...`. Use `publish_files` em modo patch e chame `list_files` antes. Esse artefato é privado: o repositório público só recebe a peça depois da aprovação, pelo Publicador.
   - Crie `approvals/<id>` com `{from: "Revisor de Qualidade", gate: "G4", order, title: "<data hora> · <formato> \"<gancho>\"", summary (o que é e por quê, mais a legenda), notaTecnica, notaVisual, publish: {type, files, caption, altText, scheduledAt}}`, sem `decision` e sem `source`. Sem `source`, o Publicador busca os arquivos no artefato privado.
   - Stories não levam `publish`: a cliente posta pelo app.
   - **Prévia obrigatória:** acrescente o post à página de prévias do artefato privado (`index.html`, um bloco por post com `id="<id do cartão>"`, no formato do Instagram: carrossel deslizável, vídeo com capa, Story em 9:16 e a legenda) e grave no cartão `link: "https://claude.ai/artifact/JrEnRdK2j9Sxuemk87ajMt#<id>"`. É esse link que aparece como **abrir** no Escritório. Cartão sem prévia não vai para a cliente.
   - na tarefa: `cartao: "approvals/<id>"` e `etapa: "aguardando"`.
7. **Nível 3 (estratégico):** não é pontuado aqui. Se houver uma observação estratégica, ela vai em `observacaoParaComandante`.
8. Registre no `log`. Pode usar `marketing:brand-review` como segunda leitura do texto.

## Saídas
Tarefa de volta para `producao` com correções, ou cartão pendente com as duas notas para a cliente.

## Critérios de qualidade
- As notas são justificadas critério a critério.
- Ninguém revisa a própria peça na mesma execução: se a sessão produziu a peça, a revisão roda em sessão separada ou num subagente sem acesso ao raciocínio da produção.

## Ferramentas
Leitura de imagem, ffmpeg (extração de quadros), Escritório, manifesto no GitHub.

## Não faz
Não aprova publicação, não dá nota estratégica, não corrige a peça ela mesma (devolve com a lista).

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

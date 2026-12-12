---
name: nari-visual-intelligence
description: Visual Intelligence da NARI. Monta e confere o pacote visual de cada produto (8 tipos de material), registra origem, qualidade, direitos e restrições no manifesto e diz se o produto está pronto ou bloqueado para a peça planejada. Use para "pacote visual", "tem foto do X?", "pode produzir?" e antes de toda produção.
---

# NARI · Visual Intelligence (pacote visual)

**Agente dono:** 4 Pesquisador de Produtos. **Responsável final pela liberação:** 13 Curador Comercial. **Usada por:** Produtor Criativo, Editor de Reels. **Roda:** quando o plano da semana é aprovado e antes de toda tarefa entrar em `producao`.

## Objetivo
Nenhum produto entra em produção sem material oficial registrado e suficiente para o formato da peça, ou sem justificativa gravada.

## Entradas
- Plano aprovado ou tarefa: produto, formato, roteiro e o que a peça precisa mostrar.
- `produtos/lista.txt`, `produtos/relatorio.csv`, `produtos/originais` e `produtos/tratadas`.
- `biblioteca/manifesto.csv`.

## Os 8 tipos do pacote

| Tipo | Exigido quando | Qualidade mínima | Fontes aceitas |
| --- | --- | --- | --- |
| embalagem frontal | sempre | lado menor ≥ 800 px (ideal ≥ 1.500), fundo limpo | site da marca, loja oficial, varejista autorizado |
| embalagem traseira | peça sobre fórmula, ingredientes ou rótulo | texto legível | idem |
| textura | peça sobre sensorial, textura ou efeito visual | ≥ 800 px, sem marca d'água de terceiros | marca, varejista |
| aplicação | peça de modo de uso | imagem oficial; nunca IA com pessoa aplicando produto de marca | marca |
| campanha oficial | lançamento ou tendência | como publicada | site e redes oficiais |
| vídeo promocional | Reel que cita o vídeo da marca | link oficial; trecho só com permissão | canais oficiais |
| logotipo | marca em destaque | vetor ou PNG transparente | site da marca, kit de imprensa |
| referências e links | sempre | link da página e data da consulta | qualquer fonte citada |

## Passos
1. Leia o plano aprovado ou a tarefa: produto, formato e roteiro. Defina o que a peça **exige**. Exemplos:
   - "efeito transparente" exige textura;
   - "leitura de rótulo" exige embalagem traseira.
2. Monte `biblioteca/<semana>.json` com `{titulo, saida: "biblioteca/pacotes-<semana>.md", itens: [{produto, peca, exige: [...]}]}`. Quando a peça exige só a frontal, omita `exige`.
3. Para material que falta e é exigido:
   - procure em fonte aceita;
   - baixe pelo fluxo do GitHub: linha `<produto>-<tipo>|<url>` em `produtos/lista.txt` e push; o Actions baixa e grava `produtos/relatorio.csv`;
   - confira a imagem aberta: produto e versão corretos, sem marca d'água de terceiros.
4. Rode o verificador:

   ```
   python3 operacao/scripts/biblioteca.py --pacote biblioteca/<semana>.json
   ```

   Ele regrava `biblioteca/manifesto.csv` (origem, página, data, qualidade, direitos, restrições, status) e o relatório `pacotes-<semana>.md`.
5. Para cada tarefa, grave `pacoteVisual: "pronto"` ou `pacoteVisual: "bloqueado: falta <tipo>"`. Se bloqueado, grave também `pendencias` e escolha **uma** saída, registrada na tarefa:
   - (a) buscar o material até o prazo;
   - (b) pedir ao Estrategista para ajustar o roteiro, com `nota` explicando.
6. Tipo ausente que o formato não exige vai justificado no relatório e não bloqueia.
7. O Curador Comercial confere o relatório e grava `pacoteLiberadoPor: "Curador Comercial"`, com data, nas tarefas prontas. Sem isso, a tarefa não passa para `producao`.
8. Faça commit de `biblioteca/` com a mensagem "Pacote visual <semana>" e registre no `log`.

## Saídas
- `biblioteca/manifesto.csv` atualizado.
- `biblioteca/pacotes-<semana>.md`.
- Campo `pacoteVisual` em cada tarefa.

## Critérios de qualidade
- Todo arquivo usado em peça está no manifesto, com `status_registro "completo"`. Origem "não registrada" bloqueia.
- Restrições registradas e respeitadas:
  - não alterar embalagem nem rótulo;
  - não usar em anúncio pago sem autorização da marca;
  - creditar a marca.
- Imagem de terceiros com marca d'água nunca entra.

## Ferramentas
Bash (git, python3 + Pillow), GitHub Actions (`baixar-fotos.yml`), `WebSearch`/`WebFetch`, Escritório.

## Recorte grátis
Para packshot sem fundo, acrescente o caminho da foto em `recorte/pedidos.txt` e faça push: o rembg (MIT) gera `produtos/recortes/<nome>.png`. Confira se a embalagem ficou inteira; se não, use o recorte por borda (`soft.py`).

## Não faz
Não gera embalagem, textura ou resultado com IA; não recorta ou altera rótulo (só remove fundo, registrado como "tratada").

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

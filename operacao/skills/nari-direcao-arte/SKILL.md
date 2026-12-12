---
name: nari-direcao-arte
description: Direção de arte da NARI para carrosséis (1080×1350) e Stories (1080×1920) com foto real do produto, padrão editorial de campanhas internacionais de skincare e espaço negativo usado com intenção. IA generativa só para cenário em volta da foto real. Use para "faz o carrossel", "arte do story", "capa", "refaz o slide".
---

# NARI · Direção de arte (carrosséis e Stories)

**Agente dono:** 7 Produtor Criativo. **Revisão:** Revisor de Qualidade (`nari-qualidade`). **Roda:** em sessões de produção, para tarefas em `producao` com `pacoteVisual: "pronto"` liberado pelo Curador.

## Objetivo
Peças que a pessoa entende em 2 segundos no celular, que parecem campanha de marca e não modelo pronto ou IA, e que respeitam a embalagem real do produto.

## Identidade (referência, não fórmula)
- **Paleta:**
  - creme de fundo;
  - bordô nos títulos;
  - dourado ou mostarda no itálico de destaque;
  - verde-folha, tinta e pólen nas peças de marca e nos Stories (logo D1).
- **Tipografia:** Playfair Display (títulos e itálico) e IBM Plex Sans (texto).
- **Elementos:** numeração "n/8" e @naribeautybr no rodapé do carrossel, e a flor da logo como marca d'água sutil quando ajudar.
- **Prova de Pele é a identidade obrigatória** (aprovada pela cliente em 06/12): paleta, tipografia, selo "✓ PROVA DE PELE" e foto real do produto em toda peça, com liberdade de composição.
- **Layout:** variar de peça para peça. Espaço negativo é permitido e desejado quando dá foco; o critério é a intenção, não preencher tudo.

## Tamanhos mínimos de leitura (conforto no celular)
O post aparece com cerca de 375 px de largura no celular, um terço do tamanho original. Nenhum texto fica abaixo destes mínimos:

| Elemento | Carrossel 1080×1350 | Reel e Story 1080×1920 |
| --- | --- | --- |
| Título ou frase principal | 96 px | 100 px |
| Texto principal | 44 px | 56 px |
| Texto de apoio (subtítulo, legenda de produto) | 36 px | 56 px |
| Rótulos (marca, etiqueta, contador, selo, rodapé) | 28 px | 32 a 44 px |
| Fonte e aviso legal | 24 px, cor #6f625c | não usar em vídeo |

- Uma ideia por tela; texto de apoio em no máximo 2 linhas no Reel.
- Texto nunca encosta em produto, foto ou rodapé: deixe pelo menos 40 px livres.
- Os scripts aplicam o piso automaticamente (`piso()` em `reel_lib.py`) e `operacao/scripts/audit_tamanhos.py` confere: rode o script nos HTML da peça e corrija tudo o que ele listar antes da revisão.

## Entradas
- Tarefa: roteiro de slides, gancho, objetivo, CTA e textos da `nari-copy`.
- Pacote liberado: `produtos/originais` e `tratadas`, mais os packshots recortados (`*_soft.png`). Só arquivos com registro "completo" no manifesto.

## Passos
1. **Roteiro visual:** um slide = uma ideia.
   - Carrossel: capa com gancho e produto; desenvolvimento com ativo, como age segundo a marca, uso, combinações; slide final com o CTA do objetivo.
   - Número de slides livre (de 5 a 10); 8 é o padrão da série.
2. **Recorte:** use o packshot tratado (fundo removido por flood-fill de borda, sem alterar a embalagem). Nunca redesenhe rótulo, cor ou texto da embalagem.
3. **Composição** em HTML/CSS no tamanho final, com as fontes locais. Renderize com Playwright em JPEG de qualidade 92.
4. **IA generativa** (opcional): só para cenário, superfície, fundo ou luz em volta da foto real. Proibido:
   - recriar a embalagem;
   - inventar textura;
   - mostrar resultado na pele;
   - mostrar pessoa aplicando produto de marca.

   Registre no `log` qual parte foi gerada.
5. **Prancha de conferência:** monte todos os slides lado a lado, abra a imagem e confira:
   - legibilidade em 375 px de largura;
   - margens seguras (texto a 64 px da borda e fora da faixa de 250 px do rodapé nos Stories);
   - nome e versão do produto corretos.
6. Salve em `pub/dNN-<slug>/01.jpg…` (carrossel) ou `pub/stories-<semana>/<ddmm>.jpg` **apenas no ambiente de trabalho**. Não faça commit no GitHub antes da aprovação: quem sobe é o Publicador.
7. Passe a tarefa para `revisao`, com caminhos, prancha e `copy`.

## Saídas
JPGs no tamanho final, prancha de conferência e tarefa em `revisao`.

## Critérios de qualidade
- Nota visual ≥ 85 e nota técnica ≥ 85 na `nari-qualidade`.
- Nenhum bloqueio: embalagem alterada, IA simulando resultado, texto ilegível, marca d'água de terceiros, material sem registro.

## Ferramentas
Bash, Python, Playwright (Chromium), Pillow, fontes locais; Canva só se a cliente pedir edição manual.

## Não faz
Não publica, não sobe ao repositório público antes da aprovação, não usa foto sem registro.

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

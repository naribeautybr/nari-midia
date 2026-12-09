# Nari Beauty — guia do projeto para o Claude e o time

> Comece por [`operacao/CEREBRO.md`](operacao/CEREBRO.md): índice curto do que existe, onde está e o que está em andamento.

Nari Beauty (@naribeautybr) — **skincare coreano · decodificado**.
Este repositório guarda as mídias publicadas e as referências de marca.

## Identidade

- Linha editorial: "Prova de Pele" — cada produto é explicado ativo por ativo
  ("<Produto> decodificado"), em português do Brasil, tom claro e didático.
- Carrosséis 1080×1350, numeração "n/8" no canto, CTA "arrasta →",
  selo "✓ PROVA DE PELE" e @naribeautybr no rodapé.
- Paleta: creme de fundo, bordô para títulos, dourado/mostarda no itálico
  ("decodificado"); a capa de Facebook usa verde-folha. Logo em `pub/ref/`.
- Nunca prometer resultado clínico, cura ou tratamento; descrever ativos e uso.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `pub/dNN-<produto>/` | Carrossel do feed, slides `01.jpg`…`08.jpg` |
| `pub/rNN-<tema>/` | Reel (`reel.mp4`) e capa (`capa.jpg`) |
| `pub/sNN-<tema>/` | Série especial (ex.: `s01-origem`) |
| `pub/stories-serie/` | Sequência de stories |
| `pub/fichas-bolso/` | Fichas-resumo por produto |
| `pub/ref/` | Logo, capa de Facebook e referências visuais |
| `teste/` | Rascunhos — não publicar |
| `trafego/` | Sistema de tráfego pago: perfil de decisão, CAPI, um arquivo por cliente/projeto |

Novas peças seguem o mesmo padrão de nome (próximo número livre, slug em minúsculas com hífens).

## Skills ativas para a Nari

Use estas skills (instaladas na conta) conforme a etapa:

| Etapa | Skill |
|---|---|
| Planejar pauta / calendário | `marketing:campaign-plan`, `small-business:content-strategy`, `small-business:marketing-monday` |
| Escrever legendas, roteiros de reel, copy | `marketing:content-creation`, `marketing:draft-content`, `small-business:social-content-engine` |
| Revisar marca e tom | `marketing:brand-review`, `small-business:brand-style` |
| Criar/editar artes | `small-business:canva-creator` (Canva), conector vidIQ para reels, thumbnails e voiceover |
| Desempenho do Instagram | `windsor-ai:instagram-report`, `windsor-ai:social-report`, `windsor-ai:instagram` |
| Concorrentes / referências | `windsor-ai:instagram-public`, `marketing:competitive-brief` |
| Comentários e respostas | `windsor-ai:comment-inbox`, `windsor-ai:social-media-engage` |
| Publicar / agendar | `windsor-ai:publish-post` |
| SEO e visibilidade em IA | `marketing:seo-audit`, `small-business:seo-ai-visibility` |
| E-mail / loja | `marketing:email-sequence`, conectores Klaviyo e Shopify |
| Tráfego pago (Meta/Google Ads) | `agente-trafego-pago` (orquestra `meta-metrics-fetcher`, `meta-performance-analyzer`, `meta-budget-optimizer`, `meta-campaign-launcher`, `meta-creative-brief`) — ver `trafego/README.md` |

## Regras de trabalho

- Publicar, responder comentários ou enviar qualquer coisa para fora só com aprovação explícita de alguém do time, mostrando o texto final antes.
- Conectores que pedem login (Instagram via Windsor.ai, Klaviyo, Canva etc.) são autorizados por cada pessoa em claude.ai → Configurações → Conectores.
- Ao adicionar uma peça, atualize o inventário no `README.md`.

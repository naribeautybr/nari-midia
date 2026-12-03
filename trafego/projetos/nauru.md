# Projeto: Nauru (loja na Shopee)

| Campo | Valor |
|---|---|
| slug | `nauru` |
| Dashboard | https://claude.ai/artifact/CpFRTSejbv4LPBzifkgpsy |
| Plataformas | Meta Ads levando para a loja Shopee; Google Ads opcional |
| Conta de anúncio Meta | _a conectar no Windsor.ai_ |
| Destino | Links dos anúncios da Nauru na Shopee (com UTM / link de campanha da Shopee) |
| Resultado que importa | **Clique para a loja** (`cliques`): a compra acontece na Shopee, onde o Pixel/CAPI da Meta não roda |
| Perfil inicial | Custo por clique até R$ 0,60 · amostra: R$ 30 ou 50 cliques · frequência até 3 · sem ROAS (ajustar no dashboard) |
| Prefixo de nome | `NAURU` |
| Tom e regras de copy | Produtos úteis para o dia a dia; claro e direto. Anúncio do Meta precisa bater com o anúncio da Shopee, que segue o "Modelo de anúncio otimizado — Nauru Shopee" (https://claude.ai/artifact/19GvWbW2kjA1MWMSNzkfsf). Cosméticos só com regularização ANVISA. |
| Criativos | Fotos e vídeo do anúncio da Shopee (9 fotos na ordem do modelo + vídeo 10–60 s) |
| Moeda / fuso | BRL · America/Sao_Paulo |

## Vendas e ROAS

O Meta não vê as vendas da Shopee. Para ROAS, some as vendas do período no Seller Centre
(Shopee → Meus dados / Shopee Ads) por anúncio de destino e grave `revenue` e `conversions` nas
entidades de anúncio com o campo `source: "shopee"`; aí troque o perfil para `compras` e ligue o ROAS mínimo.
Os Anúncios Shopee (dentro da plataforma) não passam pelo Windsor: relatórios exportados do Seller Centre
podem ser lidos por arquivo.

## CAPI

Não se aplica enquanto a venda for na Shopee (não há Pixel na loja). Se abrir loja própria, seguir `trafego/capi.md`.

O dashboard começou com **dados de exemplo** (`example: true`), apagados na primeira coleta real.

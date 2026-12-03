---
name: meta-campaign-launcher
description: Monta campanha + conjuntos + anúncios a partir de uma frase em português ("campanha de conversão pro cliente X, R$80/dia, interesse em Y") no Meta Ads, ou campanha de pesquisa no Google Ads. Tudo sempre criado PAUSADO para revisão.
---

# Lançar campanha (sempre PAUSED)

1. **Extraia da frase**: projeto, plataforma (Meta padrão; "pesquisa"/"Google" → Google Ads), objetivo
   (vendas/leads/mensagens/tráfego), orçamento diário, público, criativos disponíveis, URL de destino e UTMs.
   Falta algo essencial (orçamento, destino)? Pergunte uma vez.
2. **Plano** antes de criar, em tabela: campanha (nome `<PREFIXO do projeto> | <objetivo> | <tema> | <aaaa-mm>`, objetivo,
   orçamento, CBO/ABO), 1–3 conjuntos (público, posicionamentos, evento de otimização = resultado do perfil),
   anúncios (criativo do projeto: Nari em `pub/`, Nauru nas fotos/vídeo do anúncio Shopee; texto principal, título, CTA, link com UTM
   `utm_source=meta&utm_medium=paid&utm_campaign=<slug>`). Copy segue o tom do arquivo do projeto e as políticas da Meta. Destino Shopee (Nauru): objetivo Tráfego, otimizar para cliques no link/visualização da página de destino, link do anúncio na Shopee
   (sem promessa clínica, sem "antes/depois" que implique resultado garantido).
3. Mostre o plano e espere o OK. Com OK, crie pela ação do conector (`windsor-ai:facebook-ads` /
   `windsor-ai:google-ads`) com **status PAUSED** em todos os níveis; leia de volta e confirme o status.
4. Rode `meta-metrics-fetcher` para a campanha aparecer no dashboard e devolva os IDs.

Ativar a campanha é outro pedido, com outro OK. Nunca crie ativo.

Google Ads (pesquisa): grupos por intenção, palavras em correspondência de frase/exata, 3 RSA por grupo
(15 títulos, 4 descrições), negativas iniciais (grátis, receita caseira, vaga), tudo PAUSADO.

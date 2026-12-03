---
name: meta-metrics-fetcher
description: Coleta insights de Meta Ads (e Google Ads) de um projeto pelo Windsor.ai e grava no dashboard de tráfego nas janelas de 4, 7, 14 e 30 dias, do nível conta até anúncio. Use para "coleta", "atualiza o dashboard", "quanto gastei".
---

# Coleta de métricas

Entrada: projeto (`trafego/projetos/<slug>.md`) e o perfil (`profile/decision`, para saber o tipo de resultado).

1. **Campos**: chame `get_fields` do conector `facebook` antes de ler. Precisa de: `account_id`, `account_name`,
   `campaign_id`, `campaign`, `campaign_status`/`effective_status`, `objective`, `adset_id`, `adset_name`,
   `ad_id`, `ad_name`, `spend`, `impressions`, `clicks` (link clicks quando houver), `reach`, e as ações de
   resultado + valor de compra (`actions_purchase`/`action_values_purchase`, leads, conversas — ver `trafego/decide.md`).
2. **Leia por anúncio** em quatro janelas: `last_4d`, `last_7d`, `last_14d`, `last_30d` (ou date_from/date_to
   terminando ontem). Alcance não soma entre anúncios: peça `reach` também nos níveis conjunto, campanha e conta
   em vez de somar.
3. **Monte as entidades** (coleção `entities`, um doc por id, prefixo `meta-`/`gads-` no id):
   ```json
   {"level":"account|campaign|adset|ad","parent":"<id do pai ou null>","name":"...","status":"ACTIVE|PAUSED",
    "platform":"meta|google","objectiveLabel":"...","audience":"...","creative":"...",
    "windows":{"4":{"spend":0,"impressions":0,"clicks":0,"reach":0,"conversions":0,"revenue":0},"7":{},"14":{},"30":{}}}
   ```
   `conversions` = só o tipo de resultado do perfil, sem dupla contagem Pixel × CAPI.
   Pais = soma dos filhos (exceto `reach`, que vem da leitura do próprio nível).
4. **Grave** com `ArtifactData` `batch` (até 50 por lote; `if_version` em docs que já existem — leia antes com `list`).
   Na primeira coleta real: apague as entidades com `example: true` e o doc `recommendations/rec-exemplo-1`.
5. Atualize `meta/run`: `{"source":"windsor","lastRunAt":"<ISO agora>","nextRunAt":"<próximo 8h/14h/20h BRT>","accountsLabel":"<nome da conta>"}`.
6. Responda com investimento, resultados e custo por resultado da janela de 7 dias e o link do dashboard.

Sem conta conectada: não grave nada e diga o que falta. Só leitura; nunca altera a conta de anúncio.

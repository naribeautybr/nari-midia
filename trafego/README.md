# Tráfego pago automatizado

Sistema de tráfego da Nari e da Nauru (Shopee), operado pelo Claude Code: coleta métricas 3× ao dia,
julga cada campanha, conjunto e anúncio pelos **seus** limiares e propõe verba.
Você decide; nada muda na conta sem o seu OK.

## Peças

| Peça | Onde |
|---|---|
| Dashboard (KPI × meta em semáforo, abas 4/7/14/30 dias, drill-down conta → campanha → conjunto → anúncio, veredito, verba para aprovar) | Projeto `nari`: ver `trafego/projetos/nari.md` |
| Perfil de decisão `decide()` | `trafego/decide.md` (regra) e o formulário no próprio dashboard (valores) |
| Orquestrador | skill `agente-trafego-pago` |
| Criar campanha (sempre PAUSADA) | skill `meta-campaign-launcher` |
| Coletar métricas | skill `meta-metrics-fetcher` |
| Veredito ESCALAR / MATAR / MANTER | skill `meta-performance-analyzer` |
| Realocar verba | skill `meta-budget-optimizer` |
| Briefing de criativo por ângulo | skill `meta-creative-brief` |
| Google Ads | mesmas skills com `plataforma: google` (pesquisa, sempre pausada) |
| CAPI / API de Conversões | `trafego/capi.md` (checklist) |
| Um projeto por cliente | `trafego/projetos/<slug>.md` — hoje: `nari.md` e `nauru.md` (Shopee) |

## Fonte de dados

Leitura e escrita nas contas de anúncio passam pelo **Windsor.ai**
(conectores `facebook` = Meta Ads e `google_ads`). Cada pessoa conecta a própria
conta em claude.ai → Configurações → Conectores (Windsor.ai) e, no Windsor,
adiciona a conta de anúncio. Sem esse conector o dashboard mostra só os dados de exemplo.

## Coleta automática

Tarefa agendada 3× ao dia (8h, 14h, 20h, horário de Brasília) que roda
`agente-trafego-pago` com o pedido "coleta e julga". Ela só lê e escreve no
dashboard; propostas de verba ficam esperando aprovação.

## Regras

- Campanha, conjunto e anúncio novos nascem **PAUSED**.
- Mudança de orçamento, pausa ou ativação só depois do OK explícito, mostrando a mudança exata antes.
- Copy de anúncio segue o `CLAUDE.md`: nunca prometer resultado clínico, cura ou tratamento.

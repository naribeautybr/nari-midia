# Perfil de decisão — `decide()`

Os **valores** ficam no dashboard (coleção `profile`, doc `decision`) e são editados
lá pelo formulário "Perfil de decisão". Esta é a **regra**, a mesma que o dashboard usa.
Todas as skills leem o perfil antes de julgar.

| Campo | Padrão | Significado |
|---|---|---|
| `objective` | `compras` | Resultado que importa: `compras`, `leads`, `mensagens` ou `cliques` (clique no link para a loja, ex.: Shopee) |
| `cpaMax` | 40 | Teto de custo por resultado (R$) |
| `roasMin` | 2.5 | Piso de ROAS (só para `compras`; 0 desliga) |
| `minSpend` | 60 | Amostra mínima: gasto na janela (R$) |
| `minConversions` | 3 | Amostra mínima: resultados na janela |
| `freqMax` | 3 | Frequência a partir da qual o criativo é tratado como cansado |
| `scaleBelow` | 80 | Escalar só se o custo estiver abaixo desta % do teto |

## Regra, por entidade e janela (padrão: 7 dias)

```
se gasto < minSpend E resultados < minConversions   → AGUARDAR (amostra mínima)
se resultados = 0                                    → MATAR
se custo > cpaMax × 1,3                              → MATAR
se objetivo = compras e ROAS < roasMin × 0,7         → MATAR
se custo ≤ cpaMax × scaleBelow% e ROAS ≥ roasMin
   e frequência < freqMax                            → ESCALAR
senão                                                → MANTER (com o motivo)
```

Métricas: CPA/CPL = gasto ÷ resultados; ROAS = receita ÷ gasto; CPM = gasto ÷ impressões × 1000;
CTR = cliques ÷ impressões; CPC = gasto ÷ cliques; frequência = impressões ÷ alcance.
Resultados: compras (`purchase`/`offsite_conversion.fb_pixel_purchase`), leads (`lead`, formulário
instantâneo e pixel somados) conversas iniciadas (`onsite_conversion.messaging_conversation_started_7d`) ou cliques no link (`inline_link_clicks`),
um tipo só por perfil, sem contar duas vezes Pixel e CAPI.

Todo veredito sai com a frase do motivo, com números.

---
name: meta-budget-optimizer
description: Propõe de onde tirar e para onde levar a verba entre campanhas e conjuntos com base no veredito e no perfil de decisão, e registra as propostas no dashboard para aprovação. Aplica só o que foi aprovado.
---

# Realocação de verba

1. Rode/leia o veredito (`meta-performance-analyzer`) na janela de 7 dias, conferindo a de 14.
2. **Tirar** de MATAR (tudo) e de MANTER com custo acima do teto (até 30%). **Levar** para ESCALAR,
   no máximo +20% do orçamento diário da entidade por vez (o aprendizado do Meta reinicia com saltos maiores).
   Orçamento total do projeto não muda, salvo pedido explícito. AGUARDAR não recebe nem perde.
3. Respeite onde está o orçamento: campanha (CBO/Advantage+) ou conjunto (ABO).
4. Grave cada proposta em `recommendations/<id>` do dashboard:
   `{"title":"Mover R$ X/dia de A para B","reason":"<números do veredito>","createdAt":"<ISO>","changes":[{"platform":"meta","entityId":"...","field":"daily_budget","from":0,"to":0}]}`
5. **Aplicar**: só documentos com `decision: "aprovado"` e sem `appliedAt`. Mostre a mudança exata, aplique com a
   ação de orçamento do conector, confirme lendo de volta e grave `appliedAt`. Recusados: não toque.

A tarefa agendada só cria propostas; aplicar exige alguém do time aprovando no dashboard.

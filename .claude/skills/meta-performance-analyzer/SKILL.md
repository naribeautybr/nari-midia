---
name: meta-performance-analyzer
description: Aplica o perfil de decisão do projeto a cada campanha, conjunto e anúncio e devolve ESCALAR / MATAR / MANTER (ou AGUARDAR amostra) com o motivo em números. Use para "o que escalo", "o que mato", diagnóstico ou relatório para o cliente.
---

# Veredito por entidade

1. Leia `profile/decision` e a coleção `entities` do dashboard do projeto. Se `meta/run.lastRunAt` tiver mais de
   8 h, rode antes `meta-metrics-fetcher`.
2. Para cada entidade, na janela pedida (padrão 7 dias), calcule as métricas e aplique **exatamente** a regra de
   `trafego/decide.md` — é a mesma do dashboard, então o veredito aqui bate com o da tela.
3. Saída, nesta ordem: MATAR, ESCALAR, MANTER, AGUARDAR. Cada linha: nível, nome, veredito, motivo com números.
   Compare janelas (4 × 14 dias) para dizer se está piorando ou melhorando.
4. Para relatório de cliente: resumo de 5 linhas (investimento, resultados, custo, ROAS, frequência) + vereditos
   + próximos passos. Rascunho para o time revisar; não enviar a ninguém sem aprovação.

Só leitura. Pausar o que deu MATAR é mudança na conta: proponha, mostre a lista exata e espere o OK.
Com OK, use a ação de pausa do conector (`windsor-ai:facebook-ads`) e registre em `meta/run.lastActions`.

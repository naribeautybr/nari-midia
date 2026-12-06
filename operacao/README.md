# Operação NARI — Skills e scripts

As 13 Skills dos agentes da NARI. Cada uma é um `SKILL.md` que roda numa tarefa agendada ou sob demanda, lendo e gravando no Escritório, na planilha e neste repositório.

| Skill | Agente dono | Quando roda |
| --- | --- | --- |
| `nari-command-center` | 1 Comandante | segunda 8h30 + sob demanda |
| `nari-radar` | 3 Radar de Tendências | segunda 6h33 |
| `nari-pesquisa-produto` | 4 Pesquisador de Produtos | quarta + tarefas em descoberta |
| `nari-visual-intelligence` | 4 Pesquisador (libera: 13 Curador) | plano aprovado e antes da produção |
| `nari-preco-fornecedor` | 5 Analista de Preço | sob demanda e mensal |
| `nari-plano-editorial` | 6 Estrategista Editorial | segunda 7h56 |
| `nari-copy` | 7 Produtor Criativo | toda peça e resposta |
| `nari-direcao-arte` | 7 Produtor Criativo | sessões de produção |
| `nari-reels` | 8 Editor de Reels | sessões de produção |
| `nari-qualidade` | 9 Revisor de Qualidade | toda tarefa em revisão |
| `nari-content-intelligence` | 12 Analista de Dados e Growth | semanal + experimentos |
| `nari-performance` | 12 Analista de Dados e Growth | diária 23h |
| `nari-ecommerce` | 13 Curador Comercial | mensal (Fase 2) |

O Publicador (10) e o Community Manager (11) seguem com os textos das próprias tarefas agendadas.

## Como manter

- **Regra comum:** a regra que vale para todas as Skills fica em `skills/_base.md`. Depois de editar esse arquivo, rode `python3 operacao/scripts/skills.py montar`.
- **Antes de cada commit**, rode `python3 operacao/scripts/skills.py validar`. Ele confere:
  - o cabeçalho e as 7 seções;
  - a base comum atualizada;
  - as referências a Skills e scripts;
  - a ausência das regras abolidas na Entrega 1.1: duração fixa de Reel, "sem espaço vazio", nota única e CTA fixo.
- **Pacotes:** `python3 operacao/scripts/skills.py pacote` gera um `.skill` por Skill em `dist/`.
- **Pacote visual:** `operacao/scripts/biblioteca.py` gera o manifesto da biblioteca e verifica o pacote visual da semana.

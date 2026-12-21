# Operação gratuita da Nari

Objetivo: tirar do Claude o trabalho mecânico (publicar, medir, renovar acesso) e deixar o Claude só para criar artes e vídeos, montar o plano da semana e a apresentação do CEO.

## O que roda de graça no GitHub (repositório público)

| Tarefa | Arquivo | Quando (Belém) |
|---|---|---|
| Publicar os posts aprovados | `.github/workflows/publicar-instagram.yml` | 12h28, 17h58 e 20h28 |
| Métricas da semana | `.github/workflows/metricas-instagram.yml` | domingo 7h47 |
| Renovar o token do Instagram | `.github/workflows/renovar-token.yml` | dia 1 de cada mês |
| Caixa de entrada: ler comentários e enviar respostas aprovadas | `.github/workflows/caixa-instagram.yml` | a cada 3 h e a cada mudança em `caixa/envios.json` |

Os três ficam **desligados até existir o segredo `IG_TOKEN`**. Sem ele, só registram "ainda não ativado".

- Fila de publicação: `agenda/fila.json`. Só entra o que foi aprovado no Escritório, com os arquivos já no repositório.
- Registro do que saiu: `agenda/publicados.json`.
- Trava de tema: nada com concurso, sorteio, promoção, prêmio, brinde, desconto ou cupom é publicado.
- Stories continuam pelo app (a API não publica stories com figurinha).

## Passo a passo do token (feito pelo Gelcimar; o Claude nunca vê o token)

1. Entre em developers.facebook.com com a conta que administra o Instagram da Nari → **Meus apps** → **Criar app** → caso de uso de gerenciar conteúdo e mensagens no **Instagram**.
2. No app, abra **Instagram** → **Configuração da API com login do Instagram** → **Gerar tokens de acesso** → **Adicionar conta** e entre com o @naribeautybr.
3. Aceite as permissões de conteúdo (`instagram_business_basic`, `instagram_business_content_publish` e, para métricas, `instagram_business_manage_insights`).
4. Copie o token gerado (vale 60 dias).
5. No GitHub: repositório **nari-midia** → **Settings** → **Secrets and variables** → **Actions** → **New repository secret** → nome `IG_TOKEN`, valor = o token.
6. (Opcional, para renovar sozinho) Crie em github.com/settings/tokens um token *fine-grained* só para o repositório nari-midia, com permissão **Secrets: Read and write**, e salve como segredo `GH_PAT`.
7. Avise o Claude: ele roda um teste de leitura da conta e, dando certo, desliga os publicadores pagos.

## Ordem da troca

1. Hoje (feito): publicadores do Claude só nos horários com post e com modelo mais leve.
2. Token configurado → teste de métricas → teste de publicação com 1 post.
3. Passou → desligar os 2 publicadores do Claude; a exportação da fila (posts aprovados + arquivos para o repositório) vira um passo curto, uma vez por semana, depois da aprovação do plano.

## Caixa de entrada (alternativa grátis ao Windsor)

- Precisa que o `IG_TOKEN` seja gerado de novo com `instagram_business_manage_comments` e `instagram_business_manage_messages`.
- Leitura: `caixa/entrada.json` (comentários dos últimos 3 dias; dado público do perfil). **Directs não são gravados neste repositório público**; leitura de direct só quando existir o repositório privado.
- Envio: a Community Manager acrescenta em `caixa/envios.json` só o que a cliente aprovou: `{tipo: comentario|direct|ocultar, alvo, texto, cartao: "r-...", aprovadoEm, ultimaMensagemEm (direct)}`. O script recusa item sem aprovação, com tema proibido (concurso, sorteio, promoção, prêmio, brinde, desconto, cupom, preço) ou direct fora da janela de 24 h.
- Facebook (comentários da Página) continua fora: precisa de outro token da Meta.

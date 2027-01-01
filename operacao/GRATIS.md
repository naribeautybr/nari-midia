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

## TikTok direto (sem Windsor)

Arquivos: `.github/workflows/tiktok.yml`, `.github/scripts/tiktok.py`, fila em `agenda/fila-tiktok.json`, registro em `agenda/publicados-tiktok.json`, páginas em `docs/` (início, termos, privacidade e retorno da autorização).

Regra do TikTok: enquanto o app não passa na auditoria, conteúdo publicado direto sai privado (só você vê) e a conta precisa estar privada. Por isso começamos no modo **rascunho**: o vídeo chega na caixa/rascunhos do app do TikTok da Nari e você toca em publicar. Depois da auditoria, criar a variável `TIKTOK_MODO` = `direto` (Settings → Secrets and variables → Actions → Variables) e ele publica sozinho.

Passo a passo (feito pelo Gelcimar; o Claude nunca vê chave secreta nem token):
1. GitHub → repositório nari-midia → **Settings → Pages** → Source "Deploy from a branch", branch `main`, pasta `/docs` → Save. O site fica em https://naribeautybr.github.io/nari-midia/
2. developers.tiktok.com → entrar com a conta do TikTok da Nari → **Manage apps → Connect an app**. Nome "Nari Beauty Publicador", categoria de ferramenta de criação, site, termos e privacidade apontando para as páginas acima.
3. Adicionar os produtos **Login Kit** e **Content Posting API** (ligar "Direct Post"). Escopos: `user.info.basic`, `video.upload`, `video.publish`.
4. Em Login Kit, redirect URI: `https://naribeautybr.github.io/nari-midia/tiktok-retorno.html`
5. Copiar **Client key** e **Client secret** para os segredos do GitHub: `TIKTOK_CLIENT_KEY` e `TIKTOK_CLIENT_SECRET`. Ter também o `GH_PAT` (ver Instagram, passo 6) para o token se renovar sozinho.
6. Mandar ao Claude só a Client key (ela aparece no link de autorização, não é secreta). Ele monta o link de autorização; você abre logado no TikTok da Nari, autoriza, e a página de retorno mostra um código.
7. GitHub → **Actions → TikTok da Nari (gratuito) → Run workflow**, colar o código e rodar. Pronto: conectado.
8. Para a auditoria (tirar do modo rascunho): no portal do TikTok, enviar o app para revisão com um vídeo curto mostrando o fluxo (aprovação → envio → post). O Claude prepara o roteiro e o texto do pedido.

## Espião e novidades (gratuito)

Arquivos: `.github/workflows/espiao-radar.yml`, `.github/scripts/noticias.py`, `.github/scripts/espiao.py`, lista em `radar/perfis.txt`. Roda toda segunda 6h10 (Belém), ao mudar `radar/perfis.txt` e sob demanda (Actions → Espião e novidades → Run workflow).

- **Novidades** (`radar/noticias-<data>.md`): funciona já, sem token (Google News RSS).
- **Espião de perfis** (`radar/espiao-<data>.md`): precisa de token. Só lê contas comerciais ou de criador.
  - Opção A: o mesmo segredo `IG_TOKEN` da caixa e dos publicadores. Teste rodando o workflow uma vez e lendo `radar/espiao-<data>.md`.
  - Opção B, se a A devolver erro no Business Discovery: gerar um token de login do Facebook (app Meta com `instagram_basic` e `pages_read_engagement`), salvar como segredo `FB_TOKEN` e criar a variável `IG_USER_ID` (Settings → Secrets and variables → Actions → Variables) com o ID da conta @naribeautybr.
- Para incluir ou tirar um perfil, edite `radar/perfis.txt` (um @ por linha).
- O Radar e o Espião do Claude leem esses arquivos antes de qualquer busca paga.

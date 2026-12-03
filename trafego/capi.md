# CAPI / API de Conversões — checklist

Feito junto com a pessoa dona do Business Manager; o Claude guia, não guarda token.

1. Gerenciador de Eventos → pixel da loja → Configurações → **API de Conversões** → gerar token de acesso.
2. Na loja (Shopify: app "Facebook & Instagram" → Compartilhamento de dados → **Máximo**), ou no servidor, enviar os eventos `PageView`, `ViewContent`, `AddToCart`, `InitiateCheckout`, `Purchase`.
3. **Deduplicação**: o mesmo `event_id` no Pixel e no CAPI para cada evento; `event_name` igual nos dois.
4. Parâmetros de correspondência: e-mail e telefone com hash, `fbp`, `fbc`, IP e user agent.
5. Validar em Gerenciador de Eventos → **Testar eventos**: cada evento aparece como "Navegador" e "Servidor", marcado "Desduplicado".
6. Conferir a **Qualidade da correspondência** (meta: 6,0 ou mais em `Purchase`).
7. Anotar em `trafego/projetos/<slug>.md` a data da validação e o ID do pixel (nunca o token).

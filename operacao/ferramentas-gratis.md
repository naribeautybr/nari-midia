# Custo zero: ferramentas grátis e de código aberto da NARI

Regra: toda atividade tem um caminho grátis. Ferramenta paga só entra com aprovação da cliente e nunca é o único caminho. Quando acabar crédito, a tarefa troca para a alternativa abaixo e segue, registrando a troca no log.

| Necessidade | Paga (quando houver crédito) | Alternativa grátis (padrão) | Onde roda | Licença |
| --- | --- | --- | --- | --- |
| Trilha sonora | vidIQ música | ACE-Step (`trilhas/pedidos.txt`) | GitHub Actions | Apache 2.0 |
| Narração | vidIQ voiceover | Piper TTS, voz pt_BR faber (`narracao/pedidos.txt`) | GitHub Actions | MIT (motor) / voz pública |
| Tendências e outliers | vidIQ outliers | Google Trends via pytrends + Google News RSS (`radar/termos.txt`, toda segunda 06h) + busca na web | GitHub Actions + WebSearch | MIT / grátis |
| Áudios em alta | vidIQ sons TikTok | Listas públicas semanais de áudios em alta (busca na web) | WebSearch | — |
| Concorrentes | vidIQ perfis | Windsor contas públicas (Business Discovery, quando disponível) + busca na web dos perfis | Windsor / WebSearch | plano atual |
| Recorte de produto | Canva remover fundo | rembg, modelo isnet (`recorte/pedidos.txt`) e o recorte por borda (`soft.py`) | GitHub Actions / local | MIT |
| Artes (carrossel, Story, capa) | Canva | HTML/CSS + Playwright, fontes Google (Playfair, IBM Plex) | local | OFL / Apache |
| Vídeo (Reels) | vidIQ / Runway | HTML animado + Playwright + ffmpeg (`reel_lib.py`) | local | LGPL/GPL (ffmpeg) |
| Imagem gerada (só cenário) | — | Evitar; usar fundo em CSS. Se precisar, Stable Diffusion 1.5 (OpenRAIL-M, uso comercial permitido) | GitHub Actions | OpenRAIL-M |
| Publicação e métricas | — | Windsor.ai (plano atual) | conector | — |
| Hospedagem pública das artes | — | GitHub público (só peças aprovadas) | GitHub | — |

Não usar (licença proíbe uso comercial): MusicGen (pesos CC-BY-NC), SDXL-Turbo, XTTS (CPML).

GitHub Actions é grátis e sem limite de minutos em repositório público, e o runner tem internet aberta; por isso as ferramentas pesadas rodam lá, disparadas por um arquivo de pedidos.

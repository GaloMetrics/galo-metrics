# Páginas fixas (SEO)

`python3 scripts/seo/gerar_paginas.py` (na raiz) refaz jogador/, adversario/, temporada/, tecnico/, competicao/, jogo/ e o sitemap.xml
a partir do próprio site (window.gmSeoTudo em app.js). Rode sempre que data/galo.json, data/esc.json ou os textos de gmSeoTudo mudarem,
e antes de atualizar a versão (version.json). Precisa de Playwright (Chromium).

## Avisar o Bing (IndexNow; o ChatGPT busca pelo índice do Bing)
Chave: arquivo a8d934c57f9a9976fa3e21e14b412a79.txt na raiz. Depois de publicar páginas novas, no navegador do app abra
https://api.indexnow.org/indexnow?url=https%3A%2F%2Fgalometrics.com.br%2F&key=a8d934c57f9a9976fa3e21e14b412a79
e, nessa aba, rode um fetch POST para /indexnow com {host:'galometrics.com.br', key, keyLocation, urlList} (urlList lida do sitemap.xml).
Resposta 200 ou 202 = recebido. (Feito em 16/12/2026 com as 9.058 páginas.)

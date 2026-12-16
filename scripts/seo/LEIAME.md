# Páginas fixas (SEO)

`python3 scripts/seo/gerar_paginas.py` (na raiz) refaz jogador/, adversario/, temporada/, tecnico/, competicao/, jogo/ e o sitemap.xml
a partir do próprio site (window.gmSeoTudo em app.js). Rode sempre que data/galo.json, data/esc.json ou os textos de gmSeoTudo mudarem,
e antes de atualizar a versão (version.json). Precisa de Playwright (Chromium).

# Sincronizar fichas com O Canto do Galo (galopedib.blogspot.com)

1. Baixar todas as fichas do blog (feed do Blogger, rodando no navegador, na página do blog):
   `/feeds/posts/default?alt=json&max-results=150&start-index=N` (1637 posts em 12/2026). O script de extração está no fim deste arquivo.
2. `cd <pasta de trabalho>; CANTO_JSON=<arquivo.json> CANTO_WORK=. python3 <repo>/scripts/canto/casa.py` → match.json
   (liga cada jogador da base à ficha pelas datas de primeiro/último jogo + nome)
3. `... python3 <repo>/scripts/canto/passo2.py` → aceitos.json (novas fichas aceitas: nome tem que bater; só data não basta)
4. `... python3 <repo>/scripts/canto/aplica.py` → grava bios.jogadores em data/galo.json (só a linha "jogadores" dentro de "bios") e resumo.json
5. Depois de gravar, rode `python3 scripts/seo/gerar_paginas.py` na raiz do repositório: refaz as páginas fixas (SEO) e o sitemap com as fichas novas.
Regras: ficha só entra com nome compatível; homônimos de épocas diferentes se separam em data/correcoes.json > jogadores_por_data (e esc.json/galo.json).

Extração (javascript, na página do blog):
const all=[]; for(let s=1;s<=3000;s+=150){ const r=await fetch(`/feeds/posts/default?alt=json&max-results=150&start-index=${s}`).then(r=>r.json()); if(!(r.feed.entry||[]).length) break; all.push(...r.feed.entry); }
const P=new DOMParser(); window.CANTO=all.map(e=>{ const h=e.content.$t.replace(/<br\s*\/?>/gi,'\n').replace(/<\/(div|p)>/gi,'\n'); const t=P.parseFromString(h,'text/html').body.textContent.replace(/\u00a0/g,' ');
 const g=re=>{ const m=t.match(re); return m?m[1].trim():''; }; const sec=a=>{ const i=t.indexOf(a); if(i<0) return ''; const r=t.slice(i+a.length); const j=r.search(/\n\s*\.\s*\n|\n\s*\.\s*$/); return (j<0?r:r.slice(0,j)).trim(); };
 return {t:e.title.$t.trim(), u:e.link.find(l=>l.rel=='alternate').href, upd:e.updated.$t, lab:(e.category||[]).map(c=>c.term), pos:g(/Posi[çc][ãa]o:\s*([^\n]+)/), nasc:g(/Data de Nascimento:\s*([^\n]+)/), fal:g(/Data de Falecimento:\s*([^\n]+)/), nat:g(/Local de Nascimento:\s*([^\n]+)/), per:g(/Per[íi]odo no Atl[ée]tico:\s*([^\n]+)/), tit:sec('Títulos:'), pu:sec('Primeiro e Último Jogos:'), tot:g(/Total:\s*([^\n]+)/), car:sec('Carreira:') }; });
// depois: baixar como arquivo (Blob + <a download>) e trazer para o container.

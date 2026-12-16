"""Gera as páginas fixas (SEO) do Galo Metrics a partir do próprio site.

Uso: python3 scripts/seo/gerar_paginas.py            (na raiz do repositório)
- Sobe um servidor local, abre o site no Playwright e chama window.gmSeoTudo() (app.js),
  que devolve título, descrição, h1, texto e blocos de cada página.
- Monta cada HTML a partir do index.html (mesmo cabeçalho, menu e scripts), com:
  meta/og/canonical próprios, texto visível em <main id="app"> e dados estruturados (JSON-LD).
- Jogadores com ficha (bios) ganham o bloco "Ficha" (posição, nascimento, cidade, período, títulos).
- Só regrava arquivos que mudaram; o sitemap.xml mantém o lastmod antigo das páginas que não mudaram.
- Páginas que deixaram de existir NÃO são apagadas (só listadas no fim), para nenhum link quebrar.
"""
import json, os, re, subprocess, time, html, sys, datetime
from playwright.sync_api import sync_playwright

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITE = 'https://galometrics.com.br'
PORTA = int(os.environ.get('GM_PORTA', '8791'))
os.chdir(RAIZ)
esc = lambda t: html.escape(str(t), quote=True)

LISTA = {'jogador': ('#jogadores', 'Jogadores'), 'adversario': ('#adversarios', 'Adversários'), 'temporada': ('#temporadas', 'Temporadas'),
         'tecnico': ('#tecnicos', 'Técnicos'), 'competicao': ('#competicoes', 'Competições'), 'jogo': ('#jogos', 'Jogos')}

def iso_br(d):
    m = re.match(r'(\d{4})-(\d\d)-(\d\d)', d or '')
    return f'{m.group(3)}/{m.group(2)}/{m.group(1)}' if m else ''

def gera_llms(resumo, hoje):
    def rk(o):
        m = re.search(r'o (\d+)º maior artilheiro|(o maior artilheiro)', o['lead'])
        return 1 if m and m.group(2) else int(m.group(1)) if m else 999
    jog = sorted([x for x in resumo if x[0] == 'jogador' and rk(x[1]) < 999], key=lambda x: rk(x[1]))[:30]
    def nj(o):
        m = re.search(r'tem ([\d.]+) jogos', o['lead']); return int(m.group(1).replace('.', '')) if m else 0
    adv = sorted([x for x in resumo if x[0] == 'adversario'], key=lambda x: -nj(x[1]))[:25]
    comp = [x for x in resumo if x[0] == 'competicao']
    L = ['# Galo Metrics', '',
         '> Arquivo estatístico do Clube Atlético Mineiro (o Galo): todos os jogos desde 1908, com placar, gols, escalações, artilheiros, técnicos e o retrospecto contra cada adversário. Site em português, feito por torcedores.', '',
         'Como os números são contados: a base é jogo a jogo (cada gol e cada escalação vêm de um jogo registrado). Para os maiores artilheiros, o site mostra a contagem aceita pelo clube e pela imprensa quando ela existe. Gols contra e jogos de times de transição (Sub-23, Galo B) não entram. Fontes: O Canto do Galo, RSSSF Brasil, Futebol80, Enciclopédia Galo Digital, ogol, Transfermarkt e pesquisa própria.',
         f'Atualizado em {iso_br(hoje)}.', '',
         '## Páginas principais',
         f'- [Início]({SITE}/): resumo da história do Galo em números',
         f'- [Mapa do site]({SITE}/sitemap.xml): todas as páginas de jogadores, jogos, adversários, temporadas, técnicos e competições', '',
         '## Maiores artilheiros']
    L += [f'- [{o["h1"]}]({u}): {o["lead"]}' for t, o, u in jog]
    L += ['', '## Confrontos com mais jogos']
    L += [f'- [{o["h1"]}]({u}): {o["lead"].split(" Próximo jogo")[0]}' for t, o, u in adv]
    L += ['', '## Competições']
    L += [f'- [{o["h1"]}]({u}): {o["lead"]}' for t, o, u in comp]
    L += ['', '## Endereços das páginas',
          f'- Jogador: {SITE}/jogador/<nome-sem-acento>/ (ex.: {SITE}/jogador/reinaldo/)',
          f'- Adversário: {SITE}/adversario/<clube>-<uf>/ (ex.: {SITE}/adversario/flamengo-rj/)',
          f'- Temporada: {SITE}/temporada/<ano>/ (ex.: {SITE}/temporada/1971/)',
          f'- Técnico: {SITE}/tecnico/<nome>/', f'- Competição: {SITE}/competicao/<nome>/', '']
    open('llms.txt', 'w').write('\n'.join(L))

def main():
    srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORTA)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(1.5)
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page()
            pg.goto(f'http://localhost:{PORTA}/', wait_until='domcontentloaded')
            pg.wait_for_function('typeof ESC_OK!=="undefined" && ESC_OK && typeof window.gmSeoTudo==="function"', timeout=120000)
            paginas = pg.evaluate('window.gmSeoTudo()')
            b.close()
    finally:
        srv.terminate()
    D = json.load(open('data/galo.json'))
    BJ = D['bios']['jogadores']; JOG = {j['id']: j for j in D['jogos']}
    base = open('index.html').read()
    linha_meta = re.search(r'^<title>.*$', base, re.M).group(0)
    hoje = datetime.date.today().isoformat()
    antigos = {}
    if os.path.exists('sitemap.xml'):
        for loc, lm in re.findall(r'<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>', open('sitemap.xml').read()):
            antigos[loc] = lm
    ROTA = {x['rota']: x['path'] for x in paginas}
    escritas = novas = 0; urls = [(SITE + '/', hoje)]; resumo = []
    for o in paginas:
        tipo, path = o['tipo'], o['path']; url = SITE + path
        og = f"{SITE}/assets/og/{tipo}_{path.strip('/').split('/')[-1]}.jpg"
        if not os.path.exists(og.replace(SITE + '/', '')): og = f'{SITE}/assets/posts/galo-metrics-og.jpg'
        tit = o['titulo']; desc = o['desc']
        blocos = list(o.get('blocos') or [])
        ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Galo Metrics', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': LISTA[tipo][1], 'item': SITE + '/' + LISTA[tipo][0]},
            {'@type': 'ListItem', 'position': 3, 'name': o['h1'], 'item': url}]}]
        if tipo == 'jogador':
            nome = o['h1']; bio = BJ.get(nome) or {}
            if bio:
                itens = []
                if bio.get('posicao'): itens.append({'t': f"Posição: {bio['posicao']}"})
                nasc = iso_br(bio.get('nascimento'))
                if nasc or bio.get('naturalidade'): itens.append({'t': 'Nascimento: ' + ', '.join(x for x in [nasc, bio.get('naturalidade') or ''] if x)})
                if bio.get('periodo'): itens.append({'t': f"No Galo: {bio['periodo']}"})
                for t in (bio.get('titulos') or [])[:6]: itens.append({'t': t})
                if itens: blocos.insert(0, {'h': 'Ficha', 'itens': itens})
            pe = {'@context': 'https://schema.org', '@type': 'Person', 'name': bio.get('nome_completo') or nome, 'alternateName': nome, 'url': url,
                  'jobTitle': 'Treinador de futebol' if False else 'Jogador de futebol', 'affiliation': {'@type': 'SportsTeam', 'name': 'Clube Atlético Mineiro'}}
            if bio.get('nascimento'): pe['birthDate'] = bio['nascimento']
            if bio.get('falecimento'): pe['deathDate'] = bio['falecimento']
            if bio.get('naturalidade'): pe['birthPlace'] = {'@type': 'Place', 'name': bio['naturalidade']}
            ld.append(pe)
        if tipo == 'tecnico':
            ld.append({'@context': 'https://schema.org', '@type': 'Person', 'name': o['h1'], 'url': url, 'jobTitle': 'Treinador de futebol',
                       'affiliation': {'@type': 'SportsTeam', 'name': 'Clube Atlético Mineiro'}})
        if tipo == 'jogo':
            j = JOG.get(int(o['rota'].split('-')[1]))
            if j:
                galo = {'@type': 'SportsTeam', 'name': 'Clube Atlético Mineiro'}; adv = {'@type': 'SportsTeam', 'name': j.get('adversario')}
                ev = {'@context': 'https://schema.org', '@type': 'SportsEvent', 'name': o['h1'], 'url': url, 'startDate': j['data'], 'sport': 'Futebol',
                      'homeTeam': galo if j.get('galo_mandante', True) else adv, 'awayTeam': adv if j.get('galo_mandante', True) else galo,
                      'eventStatus': 'https://schema.org/EventScheduled'}
                if j.get('estadio'): ev['location'] = {'@type': 'Place', 'name': j['estadio'], **({'address': j['cidade']} if j.get('cidade') else {})}
                if j.get('competicao'): ev['superEvent'] = {'@type': 'SportsEvent', 'name': j['competicao']}
                ld.append(ev)
        meta = (f'<title>{esc(tit)} · Galo Metrics</title><meta name="description" content="{esc(desc)}"><meta property="og:type" content="website">'
                f'<meta property="og:site_name" content="Galo Metrics"><meta property="og:title" content="{esc(tit)}"><meta property="og:description" content="{esc(desc)}">'
                f'<meta property="og:image" content="{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
                f'<meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">'
                f'<link rel="canonical" href="{url}">'
                + ('<meta name="robots" content="noindex">' if tipo == 'temporada' and ' fez 0 jogos' in o['lead'] else '')
                + ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
                + '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":' + json.dumps(tit, ensure_ascii=False) + ',"url":"' + url + '","inLanguage":"pt-BR","dateModified":"__ATUALIZADO__","isPartOf":{"@type":"WebSite","name":"Galo Metrics","url":"' + SITE + '/"}}</script>')
        corpo = ''.join(f"<h2>{esc(bl['h'])}</h2><ul>" + ''.join(
            (f"<li><a href=\"/{it['r'].split('-',1)[0]}/{it['r'].split('-',1)[1]}/\">{esc(it['t'])}</a></li>" if it.get('r') and not it['r'].startswith('jogo-')
             else (f"<li><a href=\"{ROTA.get(it['r'], '#'+it['r'])}\">{esc(it['t'])}</a></li>" if it.get('r') else f"<li>{esc(it['t'])}</li>"))
            for it in bl['itens']) + '</ul>' for bl in blocos)
        art = (f'<main id="app"><article class="seo-pre"><a class="back" href="{LISTA[tipo][0]}">← {LISTA[tipo][1]}</a><div class="kicker">{esc(o["kicker"])}</div>'
               f'<h1>{esc(o["h1"])}</h1><p>{esc(o["lead"])}</p>{corpo}<p class="fonte">Números da base Galo Metrics, jogo a jogo desde 1908. Atualizado em __ATUALIZADO_BR__.</p><p><a href="{path}">Abrir a página completa no Galo Metrics →</a></p></article></main>')
        out = base.replace(linha_meta, meta)
        out = re.sub(r'<main id="app">.*?</main>', lambda m: art, out, count=1, flags=re.S)
        arq = path.strip('/') + '/index.html'
        velho = open(arq).read() if os.path.exists(arq) else None
        if velho is None: novas += 1
        norm = lambda t: re.sub(r'\?v=\d+|GM_BUILD=\'\d+\'|Atualizado em \d\d/\d\d/\d{4}|"dateModified":"[\d-]+"|__ATUALIZADO(_BR)?__', '', t or '')
        mudou = velho is None or norm(velho) != norm(out)
        lm = hoje if mudou else antigos.get(url, hoje)
        out = out.replace('__ATUALIZADO_BR__', iso_br(lm)).replace('__ATUALIZADO__', lm)
        if velho != out:
            os.makedirs(os.path.dirname(arq), exist_ok=True); open(arq, 'w').write(out); escritas += 1
        urls.append((url, lm)); resumo.append((tipo, o, url))
    atuais0 = {o['path'].strip('/') for o in paginas}
    for t in LISTA:
        for x in sorted(os.listdir(t)):
            d = f'{t}/{x}'
            if os.path.isdir(d) and d not in atuais0 and f'{SITE}/{d}/' in antigos: urls.append((f'{SITE}/{d}/', antigos[f'{SITE}/{d}/']))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         ''.join(f'<url><loc>{u}</loc><lastmod>{lm}</lastmod></url>\n' for u, lm in urls) + '</urlset>\n'
    open('sitemap.xml', 'w').write(sm)
    gera_llms(resumo, hoje)
    atuais = {o['path'].strip('/') for o in paginas}
    orfas = [d for t in LISTA for d in (f'{t}/{x}' for x in os.listdir(t)) if os.path.isdir(d) and d not in atuais] if True else []
    print(f'{len(paginas)} páginas | {escritas} gravadas | {novas} novas | sitemap {len(urls)} URLs | sem dado novo (mantidas): {len(orfas)}')
    for d in orfas[:30]: print('  mantida sem dado:', d)

if __name__ == '__main__':
    main()

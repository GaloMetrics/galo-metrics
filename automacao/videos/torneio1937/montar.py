"""Episódio 2 (1937). Reaproveita o motor do episódio 1 (../iugoslavia/v2/template.html) e troca cenas, placar e final.
Uso: python3 montar.py [saida.html]   (a narração fica no ElevenLabs; ver README em FORMATOS.md > Narração)"""
import base64,json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); R='../../../'
sys.path.insert(0,'../iugoslavia/v2'); from logo import svg as logo_svg
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=[w for w in json.load(open('eleven_words.json')) if not w['text'].startswith('[')]
out=[]
for w in W:
    if w['text'].lower().startswith('galometrics'): out.append({'t':w['start'],'d':W[-1]['end']-w['start'],'p':'GALOMETRICS.COM.BR'}); break
    out.append({'t':w['start'],'d':round(w['end']-w['start'],3),'p':w['text'].replace('América','America')})
s=open('../iugoslavia/v2/template.html').read()
a=s.index("const AMARELO="); b=s.index("const FIM=38.66;")+len("const FIM=38.66;"); s=s[:a]+'const ESC=__ESCS__;\n'+open('cenas.js').read()+s[b:]
a=s.index("const GOLS=[["); b=s.index("/* ====",a); s=s[:a]+open('hud.js').read()+s[b:]
s=re.sub(r'  <div class="card ouro" id="cVice".*?(?=  <div id="leg">)','',s,flags=re.S)
T=[("const DUR = 44.3;","const DUR = 64.0;\nconst ANC="+open("ancoras.json").read()+";\nfunction warp(t){let i=1;while(i<ANC.length-1&&t>ANC[i][0])i++;const a=ANC[i-1],b=ANC[i];return lerp(a[1],b[1],(t-a[0])/(b[0]-a[0]));}"),("escala=narr.duration/44.24","escala=1"),("const R=rnd(1968)","const R=rnd(1937)"),
 ("{0:'c1',2:'m2',8:'f2'}","{0:'g1',1:'g2'}"),("if(tipo==='whip'){","if(tipo==='whip'){"),
 ("||/[.:,]$/.test(pv.p)","||/[.:,!?]$/.test(pv.p)"),("Ep. 1: De amarelo (1968)","Ep. 2: O Galo quase campeão carioca (1937)"),("EPISÓDIO 1 · 1968","EPISÓDIO 2 · 1937"),("Galo x Iugoslávia, 1968","Torneio Aberto do Rio, 1937"),
 ("ESSA E OUTRAS HISTÓRIAS DO GALO","TODOS OS JOGOS DO GALO EM 1937"),('<span class="t i">IUG</span>','<span class="t i"></span>')]
for x,y in T: assert x in s,x; s=s.replace(x,y)
E={k:b64(R+f'escudos/{v}.webp','image/webp') for k,v in dict(FLOR='flor-das-selvas-rj',AMER='america-rj',FLU='fluminense-rj',BONS='bonsucesso-rj',CARB='carbonifera-rj',FLA='flamengo-rj').items()}
E['BARR']=b64('escudo-barroso.webp','image/webp'); E['PORT']=b64('escudo-portuguesa-rj.webp','image/webp')
E['GALO']=b64(R+'escudos/galo/1937-1940.webp','image/webp')
for k,v in {'__ESCS__':json.dumps(E),'__WORDS__':json.dumps(out,ensure_ascii=False),'__NARR_URL__':'','__HINO__':'','__ESC__':E['GALO'],'__FONT__':b64(os.environ.get('FONTE','/tmp/fnt/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2'),'font/woff2'),'__LOGO_SVG__':json.dumps(logo_svg(largura=330))}.items(): s=s.replace(k,v)
d=sys.argv[1] if len(sys.argv)>1 else '/tmp/ep2.html'; open(d,'w').write(s); print(d,len(s)//1024,'KB')

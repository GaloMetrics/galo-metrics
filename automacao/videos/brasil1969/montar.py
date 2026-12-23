"""Episódio 4 (Galo 2 x 1 Brasil de Pelé, 1969). Motor do episódio 1 (../iugoslavia/v2/template.html), cenas e HUD próprios.
Uso: FONTE=<oswald-700.woff2> python3 montar.py [saida.html]   (narração final no ElevenLabs: eleven_words.json)"""
import base64,json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); R='../../../'
sys.path.insert(0,'../iugoslavia/v2'); from logo import svg as logo_svg
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=[w for w in json.load(open('eleven_words.json')) if not w['text'].startswith('[')]
out=[]
for w in W:
    if w['text'].lower().startswith('galometrics'): out.append({'t':w['start'],'d':W[-1]['end']-w['start'],'p':'GALOMETRICS.COM.BR'}); break
    out.append({'t':w['start'],'d':round(w['end']-w['start'],3),'p':w['text']})
s=open('../iugoslavia/v2/template.html').read()
a=s.index("const AMARELO="); b=s.index("const FIM=38.66;")+len("const FIM=38.66;"); s=s[:a]+open('cenas.js').read()+s[b:]
a=s.index("const GOLS=[["); b=s.index("/* ====",a); s=s[:a]+open('hud.js').read()+s[b:]
s=re.sub(r'  <div class="card ouro" id="cVice".*?(?=  <div id="ingresso">)','',s,flags=re.S)
T=[("const DUR = 44.3;","const DUR = 61.6;"),("escala=narr.duration/44.24","escala=1"),("const R=rnd(1968)","const R=rnd(1969)"),
 ("{0:'c1',2:'m2',8:'f2'}","{}"),("||/[.:,]$/.test(pv.p)","||/[.:,!?]$/.test(pv.p)"),
 ("Ep. 1: De amarelo (1968)","Ep. 4: Galo x Brasil de Pelé (1969)"),("EPISÓDIO 1 · 1968","EPISÓDIO 4 · 1969"),("Galo x Iugoslávia, 1968","Galo x Brasil de Pelé, 1969"),
 ("ESSA E OUTRAS HISTÓRIAS DO GALO","MAIS NÚMEROS DO GALO"),('<span class="t i">IUG</span>','<span class="t i">BRASIL</span>'),
 ("AMISTOSO INTERNACIONAL","4 ANOS DO MINEIRÃO"),("GALO x IUGOSLÁVIA","GALO x BRASIL"),("19 · DEZ · 1968","03 · SET · 1969"),("37.592 TORCEDORES","71.433 TORCEDORES")]
for x,y in T: assert x in s,x; s=s.replace(x,y)
G=b64(R+'escudos/galo/1960-1970.webp','image/webp')
for k,v in {'__WORDS__':json.dumps(out,ensure_ascii=False),'__NARR_URL__':'','__HINO__':'','__ESC__':G,'__FONT__':b64(os.environ['FONTE'],'font/woff2'),'__LOGO_SVG__':json.dumps(logo_svg(largura=330))}.items(): s=s.replace(k,v)
d=sys.argv[1] if len(sys.argv)>1 else '/tmp/ep4.html'; open(d,'w').write(s); print(d,len(s)//1024,'KB')

"""Episódio 3 (Campeão do Gelo, 1950). Reaproveita o motor do episódio 1 (../iugoslavia/v2/template.html), como o episódio 2.
Uso: python3 montar.py [saida.html]   (tempos das palavras: eleven_words.json, da voz final no ElevenLabs)"""
import base64,json,re,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); R='../../../'
sys.path.insert(0,'../iugoslavia/v2'); from logo import svg as logo_svg
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=json.load(open('eleven_words.json'))
out=[];i=0
while i<len(W):
    w=W[i]; tx=w['text']
    if tx.lower().startswith('galometrics'): out.append({'t':w['start'],'d':W[-1]['end']-w['start'],'p':'GALOMETRICS.COM.BR'}); break
    if tx=='mil' and i+3<len(W) and W[i+1]['text']=='oitocentos': out.append({'t':w['start'],'d':round(W[i+3]['end']-w['start'],3),'p':'1860,'}); i+=4; continue
    out.append({'t':w['start'],'d':round(w['end']-w['start'],3),'p':tx}); i+=1
s=open('../iugoslavia/v2/template.html').read()
a=s.index("const AMARELO="); b=s.index("const FIM=38.66;")+len("const FIM=38.66;"); s=s[:a]+open('mapas.js').read()+open('cenas.js').read()+s[b:]
a=s.index("const GOLS=[["); b=s.index("/* ====",a); s=s[:a]+open('hud.js').read()+s[b:]
s=re.sub(r'  <div class="card ouro" id="cVice".*?(?=  <div id="leg">)','',s,flags=re.S)
T=[("const DUR = 44.3;","const DUR = 82.6;"),("escala=narr.duration/44.24","escala=1"),("const R=rnd(1968)","const R=rnd(1950)"),
 ("{0:'c1',2:'m2',8:'f2'}","{}"),("||/[.:,]$/.test(pv.p)","||/[.:,!?]$/.test(pv.p)"),("Ep. 1: De amarelo (1968)","Ep. 3: Campeão do Gelo (1950)"),("EPISÓDIO 1 · 1968","EPISÓDIO 3 · 1950"),("Galo x Iugoslávia, 1968","Campeão do Gelo, 1950"),
 ("ESSA E OUTRAS HISTÓRIAS DO GALO","A HISTÓRIA COMPLETA, COM O FRIO DE CADA JOGO"),('<div class="u">GALOMETRICS.COM.BR</div>','<div class="u">GALOMETRICS.COM.BR/GELO</div>'),('<span class="t i">IUG</span>','<span class="t i"></span>')]
for x,y in T: assert x in s,x; s=s.replace(x,y)
E=b64(R+'escudos/galo/1950-1960.webp','image/webp')
for k,v in {'__WORDS__':json.dumps(out,ensure_ascii=False),'__NARR_URL__':'','__HINO__':'','__ESC__':E,'__FONT__':b64(os.environ.get('FONTE','/tmp/claude-0/fnt/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2'),'font/woff2'),'__LOGO_SVG__':json.dumps(logo_svg(largura=330))}.items(): s=s.replace(k,v)
d=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/ep3.html'; open(d,'w').write(s); print(d,len(s)//1024,'KB')

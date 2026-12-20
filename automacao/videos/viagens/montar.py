"""Reel "O Galo já viajou até a Lua". Rodar da raiz: python3 automacao/videos/viagens/montar.py saida.html"""
import sys,json,base64,os,math
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from km import *
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
P=sorted(pernas(J),key=lambda p:p[0]); ano=defaultdict(float)
for y,a,b in P: ano[y]+=hv(a,b)
cum=[]; s=0
for y in sorted(ano): s+=ano[y]; cum.append([y,round(s)])
arc={}
for y,a,b in P: arc.setdefault(tuple(sorted((a,b))),[y,0])[1]+=1
cid=lambda c:[C[c]['wx'],C[c]['wy']]
arcs=[[cid(a),cid(b),y,n] for (a,b),(y,n) in arc.items()]
pt={}
for y,a,b in P:
    for c in (a,b): pt.setdefault(c,y)
a14=[]; vis=set()
for y,a,b in P:
    if y==2014: a14.append([cid(a),cid(b)])
ex=[[[C[VJ]['bx'],C[VJ]['by']],[C[c]['bx'],C[c]['by']]] for VJ in ['Belo Horizonte, MG'] for c in ['Rio de Janeiro, RJ','São Paulo, SP','Porto Alegre, RS','Salvador, BA','Curitiba, PR','Fortaleza, CE','Goiânia, GO']]
W=[w for w in json.load(open(H+'/eleven_words.json')) if not w['text'].startswith('[')]; out=[]
for w in W:
    if w['text'].lower().startswith('galometrics'): out.append([w['start'],W[-1]['end'],'GALOMETRICS.COM.BR/VIAGENS']); break
    out.append([w['start'],w['end'],w['text']])
D_=dict(cum=cum,arcs=arcs,pts=[cid(c)+[y] for c,y in pt.items()],a14=a14,km14=round(ano[2014]),ex=ex,land=list(d['geo']['mundo']['p'].values()),br=list(d['geo']['br']['uf'].values()),words=out,esc=b64('escudos/galo/2006-2026.webp','image/webp'))
t=open(H+'/cena.html').read().replace('__D__',json.dumps(D_,ensure_ascii=False)).replace('__FONT__',b64(os.environ.get('FONTE','/tmp/fnt/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2'),'font/woff2'))
open(sys.argv[1],'w').write(t); print(cum[-1],len(a14),len(arcs))

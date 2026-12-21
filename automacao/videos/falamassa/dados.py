"""Escolhe 8 respostas para o Reel "Cite um... quanto mais alto, mais raiz", da mais conhecida para a mais rara.
Fama = (gols na categoria + 0,5 x gols pelo Galo + 0,2 x jogos pelo Galo) x 0,5^(anos desde o último jogo / 25), a mesma do site.
Uso: python3 dados.py <categoria> > spec.json   (categorias: sula, cdb, bra, mineirao, cruzeiro)"""
import json, sys, datetime
R='/home/claude/galo-metrics/'
d=json.load(open(R+'data/galo.json')); J=d['jogos']; P={p['nome']:p for p in d['jogadores']}
E=json.load(open(R+'data/esc.json'))
for j in J:
    x=E.get(str(j['id']))
    j['gols']=x[2] if x and len(x)>2 else []
cat=sys.argv[1] if len(sys.argv)>1 else 'sula'
F={'sula':(lambda j:j.get('grupo') in ('Libertadores','Sul-Americana','Outras Conmebol'),'CITE UM JOGADOR QUE FEZ GOL PELO GALO NA LIBERTADORES OU NA SUL-AMERICANA','gols'),
   'cdb':(lambda j:j.get('grupo')=='Copa do Brasil','CITE UM JOGADOR QUE FEZ GOL PELO GALO NA COPA DO BRASIL','gols'),
   'bra':(lambda j:j.get('grupo')=='Campeonato Brasileiro','CITE UM JOGADOR QUE FEZ GOL PELO GALO NO BRASILEIRÃO','gols'),
   'mineirao':(lambda j:j.get('estadio')=='Mineirão','CITE UM JOGADOR QUE FEZ GOL PELO GALO NO MINEIRÃO','gols'),
   'cruzeiro':(lambda j:j.get('adversario')=='Cruzeiro','CITE UM JOGADOR QUE FEZ GOL NO CRUZEIRO','gols')}
f,frase,un=F[cat]
V={}
for j in J:
    if not f(j): continue
    for g in j.get('gols') or []:
        if g.get('lado')=='galo' and 'contra' not in (g.get('tipo') or '') and g.get('jogador') and g['jogador']!='Não identificado':
            V[g['jogador']]=V.get(g['jogador'],0)+1
ano=datetime.date.today().year
def fama(n,v):
    p=P.get(n,{}); u=int(str(p.get('ultimo') or ano)[:4]); return (v+.5*(p.get('gols') or 0)+.2*(p.get('jogos') or 0))*.5**(max(0,ano-u)/25)
L=sorted([(fama(n,v),n,v) for n,v in V.items()],reverse=True)
N=len(L); fr=[0,.04,.12,.25,.42,.62,.82,.995]
out=[]
for k,x in enumerate(fr):
    i=min(N-1,round(x*(N-1)))
    while any(o['nome']==L[i][1] for o in out) or '(' in L[i][1]: i=min(N-1,i+1)
    s,n,v=L[i]; p=P.get(n,{}); a,b=str(p.get('primeiro',''))[:4],str(p.get('ultimo',''))[:4]
    pts=max(5,round(100*(i/(N-1))**1.5))
    out.append({'nome':n,'v':v,'un':'gol' if v==1 else 'gols','era':a if a==b else f'{a}–{b}','pts':pts})
json.dump({'cat':cat,'frase':frase,'total':N,'niveis':out},sys.stdout,ensure_ascii=False,indent=1)

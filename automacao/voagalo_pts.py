"""Pontos do Voa, Galo! (Cite um jogador que fez gol no Cruzeiro), modo RAIZ pela base, a mesma conta de fmPontua em app.js.
Uso: python3 automacao/voagalo_pts.py "Nome 1" "Nome 2" ...  -> (nome na base, gols no Cruzeiro, pontos de 100); None = não achou ou ambíguo."""
import json,sys,datetime,unicodedata,re
import os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
d=json.load(open(R+'data/galo.json')); J=d['jogos']; P={p['nome']:p for p in d['jogadores']}
E=json.load(open(R+'data/esc.json'))
V={}
for j in J:
    if j.get('adversario')!='Cruzeiro': continue
    x=E.get(str(j['id'])); gs=x[2] if x and len(x)>2 else []
    for g in gs or []:
        if g.get('lado')=='galo' and 'contra' not in (g.get('tipo') or '') and g.get('jogador') and g['jogador']!='Não identificado':
            V[g['jogador']]=V.get(g['jogador'],0)+1
import datetime; ano=datetime.date.today().year
def fama(n,v):
    p=P.get(n,{}); u=int(str(p.get('ultimo') or ano)[:4]); return (v+.5*(p.get('gols') or 0)+.2*(p.get('jogos') or 0))*.5**(max(0,ano-u)/25)
L=sorted([(fama(n,v),n,v) for n,v in V.items()],reverse=True); N=len(L)
norm=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()).strip()
idx={}
for i,(f,n,v) in enumerate(L):
    idx.setdefault(norm(n),(i,n,v))
def pts(nome):
    k=norm(nome)
    if k in idx: i,n,v=idx[k]; return n,v,max(5,round(100*(i/(N-1))**1.5))
    c=[x for x in idx if k and (x.startswith(k+' ') or (' '+k) in x)]
    if len(c)==1: i,n,v=idx[c[0]]; return n,v,max(5,round(100*(i/(N-1))**1.5))
    return None,c[:5],None
if __name__=='__main__':
    print('N',N)
    for a in sys.argv[1:]: print(a,'->',pts(a))

import os
CANTO=os.environ.get('CANTO_JSON','canto-do-galo-fichas.json'); BASE=os.environ.get('GM_BASE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))); WORK=os.environ.get('CANTO_WORK','.')
import json,re,unicodedata,collections
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'casa.py')).read().split("by1=collections")[0])
R=json.load(open('match.json'))
usados=set()
aceito={}
for r in R:
    m=r['m']
    if not m: continue
    if r['bio'] and m['ns']>0: usados.add(m['u'])
    if not r['bio'] and m['ns']>0 and (m['dts']==2 or m['ns']>=0.5): aceito[r['nome']]=m['u']; usados.add(m['u'])
def anos(s):
    ys=[int(y) for y in re.findall(r'(1[89]\d\d|20\d\d)',s or '')]
    out=set()
    for a,b in re.findall(r'(\d{4})\s*[-–]\s*(\d{4})',s or ''): out|=set(range(int(a),int(b)+1))
    return out|set(ys)
livres=[c for c in CP if c['u'] not in usados]
print('canto livres',len(livres))
idx=collections.defaultdict(list)
for c in livres:
    for a in c['apel']+[nrm(w) for w in c['t'].split() if w.isupper() and len(w)>2]:
        idx[a].append(c)
JJ={p['nome']:p for p in J}
novos=[]
for r in R:
    if r['bio'] or r['nome'] in aceito: continue
    p=JJ[r['nome']]; bn=base_nome(p['nome']); ya=set(range(int(p['primeiro'][:4]),int(p['ultimo'][:4])+1))
    cs=[c for c in idx.get(bn,[]) if anos(c['per'])&ya]
    cs={c['u']:c for c in cs}.values()
    if len(cs)==1: c=list(cs)[0]; novos.append((p['nome'],c)); 
    elif len(cs)>1: print('ambíguo',p['nome'],[c['t'] for c in cs])
print('passo2 novos',len(novos))
for n,c in novos[:60]: print(' ',n,JJ[n]['primeiro'][:4],JJ[n]['ultimo'][:4],JJ[n]['jogos'],'->',c['t'],c['per'],c['p'],c['d1'])
json.dump({'aceito':aceito,'novos':{n:c['u'] for n,c in novos}},open('aceitos.json','w'),ensure_ascii=False)

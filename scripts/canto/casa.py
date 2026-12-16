import os
CANTO=os.environ.get('CANTO_JSON','canto-do-galo-fichas.json'); BASE=os.environ.get('GM_BASE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))); WORK=os.environ.get('CANTO_WORK','.')
import json,re,unicodedata,collections
C=json.load(open(''+CANTO+''))
D=json.load(open(''+BASE+'/data/galo.json'))
J=D['jogadores']; BJ=D['bios']['jogadores']
def nrm(s): return ''.join(ch for ch in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(ch)!='Mn')
def dt(s):
    m=re.findall(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return [f'{y}-{mo}-{d}' for d,mo,y in m]
def posn(p):
    p=re.sub(r'Data de.*','',p).strip(' .'); p=p.replace('Centro-avante','Centroavante').replace('Quero-zagueiro','Quarto-zagueiro')
    return p[:1].upper()+p[1:].lower().replace('- ','-') if p else p
CP=[]
for c in C:
    p=posn(c['pos'])
    if p.startswith(('Treinador','Presidente')): continue
    ds=dt(c['pu'].split('Estatística')[0]); c['p']=p; c['d1']=ds[0] if ds else None; c['d2']=ds[-1] if ds else None
    caps=re.findall(r'"([^"]+)"',c['t']); 
    if not caps: caps=[' '.join(w for w in c['t'].split() if w.isupper() and len(w)>1)]
    c['apel']=[nrm(x) for x in caps if x]; c['nasc_iso']=(lambda d: d[0] if d else None)(dt(c['nasc']))
    m=re.match(r'(\d+)',c['tot'] or ''); c['jg']=int(m.group(1)) if m else None
    CP.append(c)
def base_nome(n): return nrm(re.sub(r'\s*\(.*?\)','',n))
def sim(a,b):
    A=set(re.findall(r'\w+',a)); B=set(re.findall(r'\w+',b)); return len(A&B)/max(1,len(A|B))
by1=collections.defaultdict(list); by2=collections.defaultdict(list)
for c in CP:
    if c['d1']: by1[c['d1']].append(c)
    if c['d2']: by2[c['d2']].append(c)
res=[]
for p in J:
    bn=base_nome(p['nome']); cand={}
    for c in by1.get(p['primeiro'],[])+by2.get(p['ultimo'],[]):
        k=c['u']; s=cand.get(k,(0,c))[0]
        s+= (1 if c['d1']==p['primeiro'] else 0)+(1 if c['d2']==p['ultimo'] else 0)
        cand[k]=(s,c)
    best=None
    for k,(s,c) in cand.items():
        ns=max([sim(bn,a) for a in c['apel']]+[sim(bn,nrm(c['t']))*0.8])
        sc=s/2*0.6+ns*0.4 if s<4 else 0
        sc=(min(s,2)/2)*0.6+ns*0.4
        if not best or sc>best[0]: best=(sc,c,ns,min(s,2))
    res.append((p,best))
json.dump([{'nome':p['nome'],'jogos':p['jogos'],'gols':p['gols'],'pri':p['primeiro'],'ult':p['ultimo'],'bio':p['nome'] in BJ,
  'bio_pos':(BJ.get(p['nome']) or {}).get('posicao'),'bio_nasc':(BJ.get(p['nome']) or {}).get('nascimento'),'bio_pri':(BJ.get(p['nome']) or {}).get('primeiro'),
  'm':({'sc':round(b[0],2),'ns':round(b[2],2),'dts':b[3],'t':b[1]['t'],'u':b[1]['u'],'p':b[1]['p'],'nasc':b[1]['nasc_iso'],'d1':b[1]['d1'],'d2':b[1]['d2'],'jg':b[1]['jg']} if b else None)} for p,b in res],open('match.json','w'),ensure_ascii=False)
R=json.load(open('match.json'))
print('total',len(R),'com match',sum(1 for r in R if r['m']), 'sem bio',sum(1 for r in R if not r['bio']),'sem bio c/ match',sum(1 for r in R if not r['bio'] and r['m']))

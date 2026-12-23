"""Lê as perguntas feitas na busca do site (coleção pública "perguntas" do Firestore) e resume um dia.
Uso: python3 perguntas_dia.py [AAAA-MM-DD]   (padrão: ontem, horário de Brasília)
Grava automacao/perguntas/<dia>.json e imprime: sem resposta, com 👎 e as mais feitas.
r = tipo de resposta que o site deu: '' = nada encontrado, '@' = só fichas (jogador/clube...), 'nat:...' = resposta direta, outro = lista."""
import json, sys, urllib.request, unicodedata, re, datetime, collections, os
K='AIzaSyDZlK3CNaq3sFxtVaP3ZnBhAfvG6L0zL_s'; U='https://firestore.googleapis.com/v1/projects/galo-metrics/databases/(default)/documents/perguntas'
dia=sys.argv[1] if len(sys.argv)>1 else (datetime.datetime.utcnow()-datetime.timedelta(hours=27)).strftime('%Y-%m-%d')
nrm=lambda s:re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')).strip()
L=[]; tok=''
while True:
    with urllib.request.urlopen(f'{U}?pageSize=300&key={K}'+(f'&pageToken={tok}' if tok else '')) as r: d=json.load(r)
    for doc in d.get('documents',[]):
        nome=doc['name'].rsplit('/',1)[1]
        if not nome.startswith(dia): continue
        try: L.append(json.loads(doc['fields']['_j']['stringValue']))
        except Exception: pass
    tok=d.get('nextPageToken')
    if not tok: break
G=collections.OrderedDict()
for o in L:
    k=nrm(o.get('q',''))
    if not k or k=='teste da rotina': continue   # teste de 23/12/2026 (só o dono apaga)
    g=G.setdefault(k,{'q':o['q'],'n':0,'r':collections.Counter(),'bom':0,'ruim':0})
    if 'fb' in o: g['bom' if o['fb'] else 'ruim']+=1
    else: g['n']+=1; g['r'][o.get('r','')]+=1
R=[{'q':g['q'],'n':g['n'],'resp':dict(g['r']),'bom':g['bom'],'ruim':g['ruim']} for g in G.values()]
os.makedirs(os.path.join(os.path.dirname(__file__),'..','perguntas'),exist_ok=True)
json.dump({'dia':dia,'total':sum(x['n'] for x in R),'perguntas':R},open(os.path.join(os.path.dirname(__file__),'..','perguntas',dia+'.json'),'w'),ensure_ascii=False,indent=1)
sem=[x for x in R if x['resp'].get('',0)]; ruim=[x for x in R if x['ruim']]
print(f"{dia}: {sum(x['n'] for x in R)} perguntas, {len(R)} diferentes, {len(sem)} sem resposta, {len(ruim)} com 👎")
for x in sem: print('SEM RESPOSTA |',x['q'],'| x',x['n'])
for x in ruim: print('👎 |',x['q'],'|',x['resp'],'| 👍',x['bom'],'👎',x['ruim'])
for x in sorted(R,key=lambda x:-x['n'])[:10]: print('MAIS FEITAS |',x['q'],'| x',x['n'],x['resp'])

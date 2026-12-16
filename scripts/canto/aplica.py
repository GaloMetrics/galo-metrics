import os
CANTO=os.environ.get('CANTO_JSON','canto-do-galo-fichas.json'); BASE=os.environ.get('GM_BASE',os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))); WORK=os.environ.get('CANTO_WORK','.')
import json,re,unicodedata
C={c['u']:c for c in json.load(open(''+CANTO+''))}
A=json.load(open(''+WORK+'/aceitos.json')); acc={**A['aceito'],**A['novos']}
P=''+BASE+'/data/galo.json'; D=json.load(open(P)); BJ=D['bios']['jogadores']; JJ={p['nome']:p for p in D['jogadores']}
def iso(s):
    m=re.search(r'(\d\d)/(\d\d)/(\d{4})',s or ''); return f'{m.group(3)}-{m.group(2)}-{m.group(1)}' if m else None
FIX={'centro-avante':'Centroavante','quero-zagueiro':'Quarto-zagueiro','lateral- esquerdo':'Lateral-esquerdo','lateral-esquerda':'Lateral-esquerdo','lateral-direita':'Lateral-direito','ponta de lança (meia)':'Meia-atacante','meia-armador':'Meia-armador'}
def pos(p):
    p=re.sub(r'Data de.*','',p).strip(' .'); k=p.lower(); 
    if k in FIX: return FIX[k]
    return p[:1].upper()+p[1:].lower()
def cap(w):
    if w.isupper() and len(w)>1: return w.capitalize() if '-' not in w else '-'.join(x.capitalize() for x in w.split('-'))
    return w
def nome_comp(t):
    t=re.sub(r'\s*["“][^"”]+["”]\s*',' ',t).strip()
    return ' '.join(cap(w) for w in t.split())
def lista(s): 
    s=s.strip().rstrip('.'); 
    if not s: return []
    parts=re.split(r';\s*|\s+e\s+(?=[A-ZÁÉÍÓÚ])',s); return [x.strip().rstrip('.') for x in parts if x.strip()]
def carreira(c):
    base=[];cl=[]
    for ln in [l.strip() for l in c.split('\n') if l.strip()]:
        m=re.match(r'Categorias? de [Bb]ase:\s*(.*)',ln); n=re.match(r'Profissional:\s*(.*)',ln)
        if m: base=lista(m.group(1))
        elif n: cl=lista(re.sub(r'\s*\(.*?\)','',n.group(1)))
    return base,cl
novos=0
for nome,u in acc.items():
    c=C[u]; p=JJ[nome]
    tot=c['tot'] or ''; g=re.search(r'Gols:\s*(\d+)',tot); j=re.match(r'(\d+)',tot)
    tt=re.split(r'Primeiro e [ÚU]ltimo|Estat[íi]stica|Carreira:',c['tit'])[0]; tit=[] if re.match(r'Nenhum',tt.strip()) else [l.strip() for l in tt.split('\n') if l.strip() and l.strip()!='.']
    base,cl=carreira(c['car']); ds=re.findall(r'(\d\d/\d\d/\d{4})',c['pu'].split('Estatística')[0])
    BJ[nome]={'nome_completo':nome_comp(c['t']),'conhecido':re.sub(r'\s*\(.*?\)','',nome),'posicao':(json.load(open(BASE+'/data/correcoes.json')).get('posicoes_dono',{}).get(nome) or pos(c['pos'])),'falecimento':iso(c['fal']),'nascimento':iso(c['nasc']),
      'naturalidade':c['nat'] or None,'periodo':c['per'] or None,'titulos':tit,'primeiro':iso(ds[0]) if ds else None,'ultimo':iso(ds[-1]) if ds else None,
      'jogos_canto':int(j.group(1)) if j else None,'gols_canto':int(g.group(1)) if g else 0,'base':base,'clubes':cl,'clube_atual_desde':None,'fonte_url':u}
    novos+=1
# posições: padroniza e confere com o Canto nos já fichados
R=json.load(open(''+WORK+'/match.json')); mud=[]
DONO=json.load(open(BASE+'/data/correcoes.json')).get('posicoes_dono',{})  # posição definida pelo dono vale mais que o Canto
for r in R:
    m=r['m']
    if r['bio'] and m and m['ns']>0 and r['nome'] in BJ:
        np=pos(C[m['u']]['pos']); op=BJ[r['nome']].get('posicao')
        if r['nome'] in DONO: np=DONO[r['nome']]
        if op and op!=np: mud.append((r['nome'],op,np)); BJ[r['nome']]['posicao']=np
L=open(P).read().split('\n'); ib=L.index('"bios":{'); assert L[ib+1].startswith('"jogadores":{')
fim=',' if L[ib+1].endswith(',') else ''
L[ib+1]='"jogadores":'+json.dumps(BJ,ensure_ascii=False,separators=(',',':'))+fim
open(P,'w').write('\n'.join(L)); json.load(open(P))
print('fichas novas',novos,'posições ajustadas',len(mud)); [print(' ',x) for x in mud]
json.dump({'novas':sorted(acc),'pos':mud},open(''+WORK+'/resumo.json','w'),ensure_ascii=False)

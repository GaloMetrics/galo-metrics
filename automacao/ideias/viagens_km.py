import json,math
from collections import Counter,defaultdict
from datetime import date
d=json.load(open('data/galo.json')); C=d['geo']['cidades']; BH='Belo Horizonte, MG'
def hv(a,b):
    a,b=C[a],C[b]; p=math.pi/180; x=math.sin((b['lat']-a['lat'])*p/2)**2+math.cos(a['lat']*p)*math.cos(b['lat']*p)*math.sin((b['lon']-a['lon'])*p/2)**2
    return 12742*math.asin(math.sqrt(x))
J=sorted([j for j in d['jogos'] if j.get('resultado') and j['data']<='2026-12-20'],key=lambda j:(j['data'],j['id']))
sem=[j for j in J if j.get('cidade') not in C]
SUL={'Brasil','Argentina','Uruguai','Paraguai','Bolívia','Chile','Peru','Equador','Colômbia','Venezuela'}
def pernas(J,br=4,sul=3,ext=10):
    # excursões ao exterior e jogos no Brasil são contados separados: em 1977 houve dois times ao mesmo tempo
    out=[]
    for fora in (False,True):
        loc=BH; ult=None
        for j in J:
            c=j.get('cidade')
            if c not in C or (C[c]['pais']!='Brasil')!=fora: continue
            dt=date.fromisoformat(j['data'])
            if loc!=BH:
                l=br if not fora else (sul if C[loc]['pais'] in SUL else ext)
                if (dt-ult).days>l: out.append((ult.year,loc,BH)); loc=BH
            if c!=loc: out.append((dt.year,loc,c))
            loc=c; ult=dt
        if loc!=BH: out.append((ult.year,loc,BH))
    return out
def viagem(J,*a):
    P=pernas(J,*a); ano=defaultdict(float)
    for y,p,q in P: ano[str(y)]+=hv(p,q)
    return sum(ano.values()),ano,len(P)
if __name__=='__main__':
    for x in ((2,2,8),(4,3,10),(7,4,14)):
        t,a,v=viagem(J,*x); print(x,round(t),'lua',round(t/384400,2),'terra',round(t/40075,1),[(y,round(k)) for y,k in sorted(a.items(),key=lambda z:-z[1])[:6]])

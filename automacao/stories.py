"""Stories 1080x1920 no padrão Galo Metrics (briefing de 19/12/2026: Stories diários como funil para o site).
Uso: python3 automacao/stories.py <spec.json> <saida.png>   (rodar na raiz do repositório)

Zonas seguras do Instagram: nada importante acima de y=250 (nome da conta) nem abaixo de y=1640 (caixa de resposta).
spec = {"tipo": "enquete"|"resposta"|"numero"|"episodio", "kicker": "...", "escudo": ano (opcional), ...}
  enquete:  "pergunta": "texto", "apoio": "frase curta opcional"            -> centro livre para o sticker de enquete
  resposta: "pergunta": "a pergunta de ontem (opcional)", "nome": "Dadá Maravilha",
            "numeros": [["211","gols"],["290","jogos"]], "frase": "...", "link": "texto do sticker de link"
            -> espaço para o sticker de link; rodapé "fonte: base Galo Metrics" ("fonte" no spec troca o texto)
  numero:   "numero": "211", "frase": "...", "criterio": "letra miúda (de onde vem o número)"
  episodio: "episodio": "2", "tema": "...", "quando": "segunda, 21/12, 19h30", "apoio": "frase opcional"
            -> espaço para o sticker de contagem regressiva
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=R+'/automacao'; F=A+'/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',sz); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',sz)
W,H=1080,1920; OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); LINHA=(52,50,46); OURO_E=(120,95,28)
TOPO, FUNDO = 270, 1640   # zonas seguras
im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
def larg(t,fo,sp=0): return sum(d.textlength(ch,font=fo) for ch in t)+sp*max(0,len(t)-1)
def esp(xy,t,fo,fill,sp=0):
    x,y=xy
    for ch in t: d.text((x,y),ch,font=fo,fill=fill); x+=d.textlength(ch,font=fo)+sp
    return x
def centro(y,t,fo,fill,sp=0): esp(((W-larg(t,fo,sp))/2,y),t,fo,fill,sp)
def quebra(t,fo,w):
    ls=[]; l=''
    for p in t.split():
        if larg((l+' '+p).strip(),fo)<=w: l=(l+' '+p).strip()
        else: ls.append(l); l=p
    return ls+[l] if l else ls
def bloco(t,y,szmax,szmin,w,linhas_max,cor=PAPEL,up=True,peso=900,alt=0.98):
    """Título condensado centralizado: diminui a fonte até caber em linhas_max linhas."""
    t=t.upper() if up else t; sz=szmax
    while sz>szmin:
        ls=quebra(t,arch(sz,peso),w)
        if len(ls)<=linhas_max: break
        sz-=4
    fo=arch(sz,peso)
    for l in quebra(t,fo,w): centro(y,l,fo,cor); y+=int(sz*alt)
    return y
def texto(t,y,sz,w,cor=CINZA,alt=1.32):
    fo=arch(sz,500,100)
    for l in quebra(t,fo,w): centro(y,l,fo,cor); y+=int(sz*alt)
    return y

# moldura: fio dourado e cantos, como as artes do feed
d.rectangle([40,40,W-40,H-40],outline=LINHA,width=2)
for x0,y0,sx,sy in ((40,40,1,1),(W-40,40,-1,1),(40,H-40,1,-1),(W-40,H-40,-1,-1)):
    d.line([x0,y0,x0+70*sx,y0],fill=OURO,width=6); d.line([x0,y0,x0,y0+70*sy],fill=OURO,width=6)

# escudo do Galo (época opcional), no rodapé junto do site
CRD=R+'/escudos/galo/'; ano=S.get('escudo',9999); esc=None
for fn in sorted(os.listdir(CRD)):
    m=fn[:-5].split('-')
    if len(m)==2 and m[0].isdigit() and int(m[0])<=ano<int(m[1]): esc=fn
cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); hh=92; ww=int(cr.width*hh/cr.height)
def rodape(txt='galometrics.com.br', fonte=None):
    y=FUNDO-150
    if fonte:
        fo=cour(24); centro(y-44,fonte,fo,CINZA)
    tw=larg(txt.upper(),cour(30),3); x=(W-(ww+22+tw))/2
    im.paste(cr.resize((ww,hh),Image.LANCZOS),(int(x),y),cr.resize((ww,hh),Image.LANCZOS)); esp((x+ww+22,y+30),txt.upper(),cour(30),OURO,3)

def kicker(t,y=TOPO+10):
    fo=cour(32); tw=larg(t.upper(),fo,5); x=(W-tw)/2
    d.rectangle([x-24,y-12,x+tw+24,y+46],fill=OURO); esp((x,y),t.upper(),fo,PRETO,5); return y+90

def area(y0,y1,rotulo):
    """Espaço livre para o sticker: só um fio tracejado discreto e o rótulo pequeno (o sticker cobre)."""
    for x in range(120,W-120,28): d.line([x,y0,x+14,y0],fill=LINHA,width=2); d.line([x,y1,x+14,y1],fill=LINHA,width=2)
    if rotulo: fo=cour(22); centro(y0-34,rotulo.upper(),fo,LINHA,4)

t=S['tipo']
if t=='enquete':
    y=kicker(S.get('kicker','Enquete do dia'))
    y=bloco(S['pergunta'],y+10,124,64,W-180,5)
    if S.get('apoio'): y=texto(S['apoio'],y+24,38,W-220)
    y0=max(y+60,900); area(y0,y0+330,'vote aqui')
    rodape()
elif t=='resposta':
    y=kicker(S.get('kicker','Resposta de ontem'))
    if S.get('pergunta'): y=texto(S['pergunta'],y,34,W-220)+10
    y=bloco(S['nome'],y+10,132,72,W-160,2,OURO)
    N=S.get('numeros',[]); y+=40
    if N:
        cw=(W-200)/len(N)
        for i,(v,r) in enumerate(N):
            cx=100+i*cw; fo=arch(220,900)
            while larg(v,fo)>cw-30: fo=arch(fo.size-8)
            esp((cx+(cw-larg(v,fo))/2,y),v,fo,PAPEL)
            fr=cour(34); esp((cx+(cw-larg(r.upper(),fr,4))/2,y+fo.size+6),r.upper(),fr,CINZA,4)
            if i: d.line([cx,y+20,cx,y+fo.size+40],fill=LINHA,width=2)
        y+=280
    if S.get('frase'): y=texto(S['frase'],y+10,40,W-200,PAPEL)
    y0=max(y+50,1230); area(y0,y0+170,'link')
    rodape(fonte=S.get('fonte','fonte: base Galo Metrics'))
elif t=='numero':
    y=kicker(S.get('kicker','Número do dia'))
    v=S['numero']; fo=arch(520,900)
    while larg(v,fo)>W-160: fo=arch(fo.size-10)
    y=max(y+40,560-fo.size//2); centro(y,v,fo,OURO); y+=int(fo.size*1.02)
    y=bloco(S['frase'],y+20,84,52,W-180,4)
    if S.get('criterio'): y=texto(S['criterio'],y+30,30,W-240)
    rodape(fonte=S.get('fonte','fonte: base Galo Metrics'))
elif t=='episodio':
    y=kicker(S.get('kicker','História animada'))
    fo=arch(60,800,100); centro(y+10,'EPISÓDIO',fo,CINZA); y+=80
    v=S['episodio']; fo=arch(400,900); centro(y-20,v,fo,OURO); y+=int(400*0.95)
    y=bloco(S['tema'],y,110,60,W-180,3)
    if S.get('apoio'): y=texto(S['apoio'],y+16,38,W-220)
    fo=arch(52,800,90); q=S['quando'].upper(); centro(y+40,q,fo,PAPEL); y+=120
    y0=max(y+30,1240); area(y0,y0+180,'contagem regressiva')
    rodape()
else: raise SystemExit('tipo desconhecido: '+t)
assert True
im.save(OUT); print(OUT)

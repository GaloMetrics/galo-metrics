"""Arte 'funil' (estilo 'quantos jogadores conseguiram?'): cada linha soma uma conquista e o número cai até sobrar um jogador do Galo.
Uso: python3 automacao/funil.py spec.json saida.png
spec = {"kicker":"...", "linhas":[{"icones":[["bola","Brasileirão"],["taca","Brasileirão"]], "texto":"...", "numero":"58", "unidade":"jogadores", "nomes":"opcional"}],
        "final":{"icones":[...], "texto":"...", "nome":"Hulk", "ano":"2021", "recorte":"automacao/fotos/recortes/hulk-2021.png"},
        "rodape":"..."}
Ícones: bola (artilheiro) e taca (campeão), desenhados em dourado; o último ícone de cada linha (o que entrou agora) fica cheio, os anteriores em contorno."""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=R+'/automacao/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',int(sz)); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',sz)
W,H=1080,1350; OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); LINHA=(52,50,46); PAINEL=(30,29,26)
im=Image.new('RGBA',(W,H),PRETO+(255,)); d=ImageDraw.Draw(im)
def larg(t,fo,sp=0): return sum(d.textlength(c,font=fo) for c in t)+sp*max(0,len(t)-1)
def esp(xy,t,fo,fill,sp=0):
    x,y=xy
    for c in t: d.text((x,y),c,font=fo,fill=fill); x+=d.textlength(c,font=fo)+sp
P=lambda p:p if p.startswith('/') else R+'/'+p

def icone(tipo,cheio,s=72):
    k=4; z=s*k; ic=Image.new('RGBA',(z,z),(0,0,0,0)); g=ImageDraw.Draw(ic); lw=int(z*0.06)
    cor=OURO+(255,) if cheio else (0,0,0,0); bord=OURO+(255,) if cheio else (150,122,40,255)
    if tipo=='bola':
        m=int(z*0.06); g.ellipse([m,m,z-m,z-m],fill=cor,outline=bord,width=lw)
        import math
        cx=cy=z/2; r=z*0.17; pts=[(cx+r*math.cos(math.radians(-90+72*i)),cy+r*math.sin(math.radians(-90+72*i))) for i in range(5)]
        g.polygon(pts,fill=PRETO+(255,) if cheio else bord)
        for (px,py) in pts:
            ex=cx+(px-cx)*2.35; ey=cy+(py-cy)*2.35; g.line([px,py,ex,ey],fill=PRETO+(255,) if cheio else bord,width=int(lw*0.8))
    else:  # taça
        g.polygon([(z*0.2,z*0.1),(z*0.8,z*0.1),(z*0.74,z*0.42),(z*0.6,z*0.56),(z*0.4,z*0.56),(z*0.26,z*0.42)],fill=cor,outline=bord,width=lw)
        g.arc([z*0.04,z*0.14,z*0.34,z*0.44],90,270,fill=bord,width=lw); g.arc([z*0.66,z*0.14,z*0.96,z*0.44],-90,90,fill=bord,width=lw)
        g.rectangle([z*0.45,z*0.56,z*0.55,z*0.76],fill=bord)
        g.rectangle([z*0.28,z*0.76,z*0.72,z*0.9],fill=cor,outline=bord,width=lw)
    return ic.resize((s,s),Image.LANCZOS)

TROF={'chuteira':'chuteira.png','brasileirao':'brasileirao.png','copa':'copa-do-brasil.png'}
def foto(tipo,bw=118,bh=84):
    t=Image.open(R+'/automacao/fotos/trofeus/'+TROF[tipo]).convert('RGBA'); sc=min(bw/t.width,bh/t.height)
    return t.resize((max(1,int(t.width*sc)),max(1,int(t.height*sc))),Image.LANCZOS)

def icones(lista,x,y,todos=False):
    slot=150
    for i,(tipo,rot) in enumerate(lista):
        novo=todos or i==len(lista)-1
        ic=foto(tipo) if tipo in TROF else icone(tipo,novo)
        im.alpha_composite(ic,(int(x+i*slot+(slot-ic.width)/2),int(y+84-ic.height)))
        fo=cour(15); yy=y+92
        for l in rot.upper().split('|'):
            d.text((x+i*slot+(slot-larg(l,fo))/2,yy),l,font=fo,fill=OURO if novo else CINZA); yy+=19
        if i>0: d.text((x+i*slot-9,y+28),'+',font=arch(34),fill=CINZA)

def texto(t,x,y,w,sz=34):
    fo=arch(sz,800,80); ls=[]; l=''
    for p in t.upper().split():
        if larg((l+' '+p).strip(),fo)<=w: l=(l+' '+p).strip()
        else: ls.append(l); l=p
    ls.append(l)
    for li in ls: d.text((x,y),li,font=fo,fill=PAPEL); y+=sz+4
    return y

# cabeçalho
esp((60,56),S['kicker'].upper(),cour(24),OURO,3)
CRD=R+'/escudos/galo/'; cr=Image.open(CRD+'2006-2026.webp').convert('RGBA'); hh=64; cr=cr.resize((int(cr.width*hh/cr.height),hh),Image.LANCZOS); im.paste(cr,(W-60-cr.width,40),cr)
COL=W-60-290  # divisória entre conquistas e número
y=126; RH=200
d.line([60,y,W-60,y],fill=OURO,width=3)
for L in S['linhas']:
    icones(L['icones'],60,y+16)
    texto(L['texto'],60,y+148,COL-70,28)
    d.line([COL,y,COL,y+RH],fill=LINHA,width=2)
    if L.get('nomes'):
        fv=arch(96); v=L['numero']; d.text((COL+(W-60-COL-larg(v,fv))/2,y+6),v,font=fv,fill=OURO)
        yy=y+112
        for n in L['nomes'].split('|'):
            n=n.strip().upper(); fo=arch(28,800,80); d.text((COL+(W-60-COL-larg(n,fo))/2,yy),n,font=fo,fill=PAPEL); yy+=32
    else:
        fv=arch(120); v=L['numero']; d.text((COL+(W-60-COL-larg(v,fv))/2,y+14),v,font=fv,fill=OURO)
        u=L.get('unidade','jogadores').upper(); fo=arch(30,800,80); d.text((COL+(W-60-COL-larg(u,fo))/2,y+136),u,font=fo,fill=PAPEL)
    y+=RH; d.line([60,y,W-60,y],fill=OURO if L is S['linhas'][-1] else LINHA,width=3 if L is S['linhas'][-1] else 2)
# linha final: destaque com o recorte
Fi=S['final']; FT=y; FB=H-110
d.rectangle([60,FT+3,W-60,FB],fill=PAINEL)
icones(Fi['icones'],60,FT+20,True)
yy=texto(Fi['texto'],60,FT+148,COL-60,34)
d.text((60,yy+14),Fi['nome'].upper(),font=arch(96),fill=OURO)
d.text((60+larg(Fi['nome'].upper(),arch(96))+24,yy+14),Fi['ano'],font=arch(96),fill=PAPEL)
cg=Image.open(P(Fi['recorte'])).convert('RGBA'); cg=cg.crop(cg.getbbox())
cg.putalpha(cg.split()[3].point(lambda v:0 if v<60 else min(255,int((v-60)*255/150))))
alt=FB-FT+40; sc=alt/cg.height; cg=cg.resize((int(cg.width*sc),alt),Image.LANCZOS)
cx=W-60-cg.width+Fi.get('dx',40); cy=FB-alt
lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.alpha_composite(cg,(cx,cy))
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rectangle([COL-200,FT-60,W-60,FB],fill=255)
a=Image.composite(lay.split()[3],Image.new('L',(W,H),0),mask); lay.putalpha(a); im.alpha_composite(lay); d=ImageDraw.Draw(im)
d.line([60,FB,W-60,FB],fill=OURO,width=3)
# rodapé
ry=H-90
for l in S.get('rodape','').split('|'): d.text((60,ry),l.strip(),font=cour(17),fill=CINZA); ry+=24
t='galometrics.com.br'; esp((W-60-larg(t,cour(24),2),H-56),t,cour(24),OURO,2)
im.convert('RGB').save(OUT); print(OUT)

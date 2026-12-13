"""Arte 'um ano melhor que...' com recortes dos jogadores (o do Galo estoura a moldura).
Uso: python3 automacao/versus_recorte.py spec.json saida.png
Recortes: python3 -c "from rembg import remove,new_session; ..." com new_session('u2net_human_seg'), salvos em automacao/fotos/recortes/.
spec = {"galo":{"nome":"Hulk","ano":"2021","recorte":"automacao/fotos/recortes/hulk-2021.png","rosto_x":0.53,"escala":0.62,"dx":0},
        "outro":{"nome":"Cristiano Ronaldo","ano":"2021","recorte":"...","rosto_x":0.5,"escala":0.43,"dy":0},
        "linhas":[["gols","36","34"],["títulos","3","2"]], "rodape":"Só por clubes, ano de 2021"}"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=R+'/automacao/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',int(sz)); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',sz)
W,H=1080,1350; OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); TINTA=(23,23,20); LINHA=(52,50,46); PAINEL=(30,29,26)
im=Image.new('RGBA',(W,H),PRETO+(255,)); d=ImageDraw.Draw(im)
def larg(t,fo,sp=0): return sum(d.textlength(c,font=fo) for c in t)+sp*max(0,len(t)-1)
def esp(xy,t,fo,fill,sp=0):
    x,y=xy
    for c in t: d.text((x,y),c,font=fo,fill=fill); x+=d.textlength(c,font=fo)+sp
P=lambda p:p if p.startswith('/') else R+'/'+p
esp((60,64),'TODA SEMANA UM JOGADOR DO GALO COM',cour(26),OURO,4)
d.text((60,104),'UM ANO MELHOR QUE...',font=arch(96),fill=PAPEL)
FT,FB=330,830  # moldura
d.rectangle([60,FT,W-60,FB],fill=PAINEL); 
# outro jogador: dentro da moldura, preto e branco, à direita
o=S['outro']; co=Image.open(P(o['recorte'])).convert('RGBA'); co.putalpha(co.split()[3].point(lambda v:0 if v<60 else min(255,int((v-60)*255/150)))); sc=o.get('escala',0.43)
co=co.resize((int(co.width*sc),int(co.height*sc)),Image.LANCZOS)
g=ImageOps.grayscale(co.convert('RGB')); g=ImageEnhance.Brightness(g).enhance(0.75).convert('RGBA'); g.putalpha(co.split()[3]); co=g
cx=int(W*0.73-co.width*o.get('rosto_x',0.5)); cy=FT+o.get('dy',10)
layer=Image.new('RGBA',(W,H),(0,0,0,0)); layer.paste(co,(cx,cy),co)
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rectangle([60,FT,W-60,FB],fill=255)
im=Image.composite(layer,im,Image.composite(layer.split()[3],Image.new('L',(W,H),0),mask)); d=ImageDraw.Draw(im)
# moldura dourada
d.rectangle([60,FT,W-60,FB],outline=OURO,width=4)
# jogador do Galo: cor, cabeça acima da moldura
gj=S['galo']; cg=Image.open(P(gj['recorte'])).convert('RGBA'); cg.putalpha(cg.split()[3].point(lambda v:0 if v<60 else min(255,int((v-60)*255/150)))); sc=gj.get('escala',0.62)
cg=cg.resize((int(cg.width*sc),int(cg.height*sc)),Image.LANCZOS)
fb_=gj.get('fade_base',110)
if fb_:
    import numpy as _np
    a_=_np.array(cg.split()[3]).astype(float); n_=min(fb_,a_.shape[0]); a_[-n_:]*=_np.linspace(1,0,n_)[:,None]; cg.putalpha(Image.fromarray(a_.astype('uint8')))
gx=int(W*0.30-cg.width*gj.get('rosto_x',0.53))+gj.get('dx',0); gy=FT-gj.get('acima',150)
lay=Image.new('RGBA',(W,H),(0,0,0,0)); lay.paste(cg,(gx,gy),cg)
m2=Image.new('L',(W,H),0); ImageDraw.Draw(m2).rectangle([0,0,W,FB],fill=255)
al=Image.composite(lay.split()[3],Image.new('L',(W,H),0),m2); lay.putalpha(al)
im.alpha_composite(lay); d=ImageDraw.Draw(im)
# degradê na base da moldura para os nomes
gr=Image.linear_gradient('L').resize((W-128,90)).point(lambda v:int(v*0.8))
im.paste(Image.new('RGBA',(W-128,90),PAINEL+(255,)),(64,FB-92),gr); d=ImageDraw.Draw(im)
d.line([60,FB,W-60,FB],fill=OURO,width=4)
col=(W-120)//2-20
for k,(lado,cor) in enumerate([(gj,OURO),(o,PAPEL)]):
    nm=lado['nome'].upper(); an=' '+lado['ano']; fo=arch(72 if k==0 else 54)
    while larg(nm,fo)+larg(an,arch(fo.size*0.7))>col: fo=arch(fo.size-2)
    fa=arch(int(fo.size*0.7)); tw=larg(nm,fo)+larg(an,fa); x=60 if k==0 else W-60-tw
    d.text((x,FB+22),nm,font=fo,fill=cor); d.text((x+larg(nm,fo),FB+22+fo.size*0.27),an,font=fa,fill=CINZA)
y=FB+110
for lab,va,vb in S['linhas']:
    fn=arch(150); ga=float(va)>float(vb)
    d.text((60,y-24),va,font=fn,fill=OURO if ga else CINZA)
    wb=larg(vb,fn); d.text((W-60-wb,y-24),vb,font=fn,fill=(90,88,84) if ga else PAPEL)
    fl=cour(30); wl=larg(lab.upper(),fl,4); esp(((W-wl)//2,y+50),lab.upper(),fl,PAPEL,4)
    y+=145
    if lab!=S['linhas'][-1][0]: d.line([60,y-10,W-60,y-10],fill=LINHA,width=2)
d.line([60,H-120,W-60,H-120],fill=LINHA,width=2)
u='GALOMETRICS.COM.BR'; wu=larg(u,cour(26),3)+30; d.rectangle([W-60-wu,H-100,W-60,H-56],fill=OURO); esp((W-60-wu+15,H-92),u,cour(26),TINTA,3)
if S.get('rodape'): esp((60,H-90),S['rodape'],cour(20),CINZA,1)
im.convert('RGB').save(OUT); print(OUT)

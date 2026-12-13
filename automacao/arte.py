"""Arte estática 1080x1350 (post de feed) no padrão Galo Metrics.
Uso: python3 automacao/arte.py <spec.json> <saida.png>   (rodar na raiz do repositório)
spec = {"tipo": "ranking"|"numeros"|"comparativo"|"texto", "kicker": "...", "titulo": ["linha 1","linha 2"],
        "escudo": ano (opcional, escudo do Galo daquela época; padrão atual),
        ranking:     "linhas": [["Nome", "valor", "detalhe opcional"], ...] (até 10; o 1º fica dourado)
        numeros:     "numeros": [["255","gols"],["476","jogos"],...] (2 a 6), "texto": "frase opcional"
        comparativo: "lados": [{"nome":"Fulano 2026","itens":[["gols","20"],...]},{"nome":"Beltrano 2013",...}]
        texto:       "texto": "parágrafo curto (curiosidade, neste dia...)", "destaque": "9 x 2" (opcional)
        "rodape": "fonte/observação curta"}"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=R+'/automacao'; F=A+'/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',sz); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',sz)
W,H=1080,1350; OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); TINTA=(23,23,20); LINHA=(52,50,46)
im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
def esp(xy,t,fo,fill,sp=0):
    x,y=xy
    for ch in t: d.text((x,y),ch,font=fo,fill=fill); x+=d.textlength(ch,font=fo)+sp
    return x
def larg(t,fo,sp=0): return sum(d.textlength(ch,font=fo) for ch in t)+sp*max(0,len(t)-1)
def quebra(t,fo,w):
    ls=[]; l=''
    for p in t.split():
        if larg((l+' '+p).strip(),fo)<=w: l=(l+' '+p).strip()
        else: ls.append(l); l=p
    return ls+[l] if l else ls
# escudo
CRD=R+'/escudos/galo/'; ano=S.get('escudo',9999); esc=None
for fn in sorted(os.listdir(CRD)):
    m=fn[:-5].split('-')
    if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
esc=esc or '2006-2026.webp'
cr=Image.open(CRD+esc).convert('RGBA'); hh=200; ww=int(cr.width*hh/cr.height)
if ww>180: ww=180; hh=int(cr.height*ww/cr.width)
cr=cr.resize((ww,hh),Image.LANCZOS); im.paste(cr,(W-60-ww,60),cr)
esp((60,64),S['kicker'].upper(),cour(26),OURO,4)
tsz=104
while tsz>60 and max(larg(l.upper(),arch(tsz)) for l in S['titulo'])>W-60-60-ww-30: tsz-=4
y=104
for l in S['titulo']: d.text((60,y),l.upper(),font=arch(tsz),fill=PAPEL); y+=int(tsz*0.95)
y=max(y,290)+24; d.line([60,y,W-60,y],fill=LINHA,width=2); y+=30
FIM=H-150; t=S['tipo']
if t=='ranking':
    L=S['linhas'][:10]; row=min(88,(FIM-y)//len(L)); mx=max(float(str(x[1]).replace('.','').replace(',','.') or 0) for x in L) or 1
    for i,x in enumerate(L):
        yy=y+i*row; lid=i==0; cor=OURO if lid else PAPEL
        d.text((60,yy+6),f'{i+1:02d}',font=arch(40),fill=CINZA if not lid else OURO)
        d.text((140,yy+2),x[0].upper(),font=arch(40,800,80),fill=cor)
        if len(x)>2 and x[2]: d.text((140+larg(x[0].upper(),arch(40,800,80))+18,yy+18),x[2],font=cour(20),fill=CINZA)
        vw=larg(str(x[1]),arch(56)); d.text((W-60-vw,yy-4),str(x[1]),font=arch(56),fill=cor)
        d.line([60,yy+row-8,W-60,yy+row-8],fill=LINHA,width=1)
elif t=='numeros':
    N=S['numeros']; cols=2 if len(N)>3 else len(N); rows=(len(N)+cols-1)//cols; cw=(W-120)/cols; ch=170
    for i,(v,r) in enumerate(N):
        cx=60+(i%cols)*cw; cy=y+(i//cols)*(ch+14); bg=PAPEL if (i%cols+i//cols)%2==0 else CINZA; fg=TINTA if bg==PAPEL else (255,255,255)
        d.rectangle([cx,cy,cx+cw-14,cy+ch],fill=bg); fv=arch(110)
        while larg(str(v),fv)>cw-60 and fv.size>50: fv=arch(fv.size-6)
        d.text((cx+22,cy+12),str(v),font=fv,fill=fg); esp((cx+24,cy+ch-40),r.upper(),cour(22),fg,2)
    y=y+rows*(ch+14)+20
    if S.get('texto'):
        for l in quebra(S['texto'],arch(40,500,90),W-120): d.text((60,y),l,font=arch(40,500,90),fill=PAPEL); y+=50
elif t=='comparativo':
    L=S['lados']; cw=(W-140)/2
    for k,lado in enumerate(L[:2]):
        cx=60+k*(cw+20); cor=OURO if k==0 else PAPEL
        nm=lado['nome'].upper(); fn=arch(52)
        while larg(nm,fn)>cw and fn.size>28: fn=arch(fn.size-4)
        d.text((cx,y),nm,font=fn,fill=cor); yy=y+90; n=len(lado['itens']); passo=(FIM-20-yy)/max(1,n); fz=min(170,int(passo*0.62))
        for r,v in lado['itens']:
            d.text((cx,yy),str(v),font=arch(fz),fill=cor); esp((cx+4,yy+fz*1.02),r.upper(),cour(26),CINZA,3); yy+=passo
    d.line([W//2,y,W//2,FIM-20],fill=LINHA,width=2)
elif t=='versus':
    A,B=S['lados'][:2]; col=(W-120)//2
    if S.get('fotos'):
        fh=430; y0=y-10
        for k,fp in enumerate(S['fotos'][:2]):
            ph=Image.open(fp if fp.startswith('/') else R+'/'+fp).convert('RGB'); hw=W//2
            r_=max(hw/ph.width,fh/ph.height); ph=ph.resize((int(ph.width*r_)+1,int(ph.height*r_)+1),Image.LANCZOS)
            ox=(ph.width-hw)//2; ph=ph.crop((ox,0,ox+hw,fh))
            if k==1: ph=Image.blend(ph,ph.convert('L').convert('RGB'),0.85)
            im.paste(ph,(k*hw,y0))
        g=Image.linear_gradient('L').resize((W,fh)).point(lambda v:max(0,min(255,int((v-100)*1.8))))
        im.paste(Image.new('RGB',(W,fh),PRETO),(0,y0),g); d=ImageDraw.Draw(im)
        d.line([W//2,y0,W//2,y0+fh],fill=PRETO,width=6)
        y=y0+fh-140
    for k,lado in enumerate([A,B]):
        cx=60 if k==0 else W-60; cor=OURO if k==0 else PAPEL
        for i,ln in enumerate(lado['nome']):
            fo=arch(64 if i==0 else 40)
            while larg(ln.upper(),fo)>col-20: fo=arch(fo.size-3)
            tw=larg(ln.upper(),fo); d.text((cx if k==0 else cx-tw,y+i*70),ln.upper(),font=fo,fill=cor if i==0 else CINZA)
    y+=170
    for lab,va,vb in S['linhas']:
        d.line([60,y,W-60,y],fill=LINHA,width=2); y+=26
        fn=arch(190 if S.get('fotos') else 250); ga=float(va)>float(vb)
        d.text((60,y-30),va,font=fn,fill=OURO if ga else CINZA)
        wb=larg(vb,fn); d.text((W-60-wb,y-30),vb,font=fn,fill=PAPEL if not ga else (90,88,84))
        fl=cour(30); wl=larg(lab.upper(),fl,4); esp(((W-wl)//2,y+(70 if S.get('fotos') else 95)),lab.upper(),fl,PAPEL,4)
        y+=200 if S.get('fotos') else 270
    if S.get('rodape_lados') and not S.get('fotos'):
        d.line([60,y,W-60,y],fill=LINHA,width=2); y+=24
        for k,tx in enumerate(S['rodape_lados']):
            fo=arch(30,500,90)
            for j,l in enumerate(quebra(tx,fo,col-20)):
                tw=larg(l,fo); d.text((60 if k==0 else W-60-tw,y+j*40),l,font=fo,fill=CINZA)
elif t=='texto':
    if S.get('destaque'):
        fd=arch(220)
        while larg(S['destaque'],fd)>W-120 and fd.size>80: fd=arch(fd.size-10)
        d.text((60,y-10),S['destaque'],font=fd,fill=OURO); y+=fd.size+10
    for l in quebra(S['texto'],arch(46,500,90),W-120): d.text((60,y),l,font=arch(46,500,90),fill=PAPEL); y+=58
d.line([60,H-120,W-60,H-120],fill=LINHA,width=2)
u='GALOMETRICS.COM.BR'; wu=larg(u,cour(26),3)+30; d.rectangle([W-60-wu,H-100,W-60,H-56],fill=OURO); esp((W-60-wu+15,H-92),u,cour(26),TINTA,3)
if S.get('rodape'):
    fr=cour(20); txt=S['rodape']
    while larg(txt,fr,1)>W-120-wu-30 and len(txt)>10: txt=txt[:-2]
    esp((60,H-90),txt,fr,CINZA,1)
im.save(OUT); print(OUT)

"""Carrossel de feed (várias imagens 1080x1350) no padrão Galo Metrics.
Uso: python3 automacao/carrossel.py <spec.json> <pasta_saida>   (rodar na raiz do repositório)
spec = {"kicker": "...", "escudo": ano, "rodape": "fonte curta", "slides": [ ... ]}
Tipos de slide:
  capa:     {"tipo":"capa","titulo":["linha","linha"],"sub":"frase curta","destaque":"1968"}
  texto:    {"tipo":"texto","titulo":["..."],"destaque":"3 x 2","texto":"parágrafo curto"}
  numeros:  {"tipo":"numeros","titulo":["..."],"numeros":[["186","jogos"],...],"texto":"opcional"}
  ranking:  {"tipo":"ranking","titulo":["..."],"linhas":[["Nome","valor","detalhe"],...]}
  jogo:     {"tipo":"jogo","titulo":["..."],"data":"19/12/1968","placar":["Galo","3","2","Iugoslávia"],
             "local":"Mineirão · 37.592 pessoas","gols":["Vaguinho 32'",...],"texto":"opcional"}
  escalacao:{"tipo":"escalacao","titulo":["..."],"nomes":["Mussula",...],"tecnico":"Yustrich"}
  cta:      {"tipo":"cta","titulo":["Qual cidade","você quer ver aqui?"],"texto":"Comenta aí..."}"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=R+'/automacao/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',int(sz)); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',int(sz))
W,H=1080,1350; OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); TINTA=(23,23,20); LINHA=(52,50,46)
CRD=R+'/escudos/galo/'
def escudo(ano,hh):
    esc=None
    for fn in sorted(os.listdir(CRD)):
        m=fn[:-5].split('-')
        if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
    cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); ww=int(cr.width*hh/cr.height)
    return cr.resize((ww,hh),Image.LANCZOS)
N=len(S['slides'])
for idx,sl in enumerate(S['slides']):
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
    def paragrafo(t,y,sz=44,cor=PAPEL,w=W-120):
        fo=arch(sz,500,90)
        for l in quebra(t,fo,w): d.text((60,y),l,font=fo,fill=cor); y+=int(sz*1.28)
        return y
    t=sl['tipo']; ano=sl.get('escudo',S.get('escudo',9999)); FIM=H-150
    if t=='capa' or t=='cta':
        cr=escudo(ano,300 if t=='capa' else 260); im.paste(cr,((W-cr.width)//2 if t=='cta' else W-60-cr.width,80 if t=='capa' else 110),cr)
        y=430 if t=='capa' else 420
        if t=='capa': esp((60,96),S['kicker'].upper(),cour(28),OURO,4)
        if sl.get('destaque'):
            fd=arch(260)
            while larg(sl['destaque'],fd)>W-120: fd=arch(fd.size-10)
            d.text((60,y-30),sl['destaque'],font=fd,fill=OURO); y+=fd.size-10
        tsz=110
        while max(larg(l.upper(),arch(tsz)) for l in sl['titulo'])>W-120: tsz-=4
        for l in sl['titulo']:
            x=60 if t=='capa' else (W-larg(l.upper(),arch(tsz)))//2
            d.text((x,y),l.upper(),font=arch(tsz),fill=PAPEL); y+=int(tsz*0.95)
        y+=24
        if sl.get('sub'): y=paragrafo(sl['sub'],y+10,44,CINZA)
        if t=='cta' and sl.get('texto'):
            fo=arch(48,500,90)
            for l in quebra(sl['texto'],fo,W-160): d.text(((W-larg(l,fo))//2,y),l,font=fo,fill=CINZA); y+=62
        if t=='capa': esp((60,FIM-10),'ARRASTA PARA O LADO >>',cour(26),OURO,3)
    else:
        esp((60,64),S['kicker'].upper(),cour(24),OURO,4)
        cr=escudo(ano,120); im.paste(cr,(W-60-cr.width,52),cr)
        tsz=88
        while max(larg(l.upper(),arch(tsz)) for l in sl['titulo'])>W-60-60-cr.width-30: tsz-=4
        y=104
        for l in sl['titulo']: d.text((60,y),l.upper(),font=arch(tsz),fill=PAPEL); y+=int(tsz*0.95)
        y=max(y,190)+22; d.line([60,y,W-60,y],fill=LINHA,width=2); y+=34
        if t=='texto':
            if sl.get('destaque'):
                fd=arch(200)
                while larg(sl['destaque'],fd)>W-120: fd=arch(fd.size-10)
                d.text((60,y-10),sl['destaque'],font=fd,fill=OURO); y+=fd.size+20
            paragrafo(sl['texto'],y,54)
        elif t=='numeros':
            Nn=sl['numeros']; cols=2 if len(Nn)>1 else 1; cw=(W-120)/cols; ch=190
            for i,(v,r) in enumerate(Nn):
                cx=60+(i%cols)*cw; cy=y+(i//cols)*(ch+14); bg=PAPEL if (i%cols+i//cols)%2==0 else CINZA; fg=TINTA if bg==PAPEL else (255,255,255)
                if i==0 and sl.get('ouro_primeiro'): bg=OURO; fg=TINTA
                d.rectangle([cx,cy,cx+cw-14,cy+ch],fill=bg); fv=arch(120)
                while larg(str(v),fv)>cw-60: fv=arch(fv.size-6)
                d.text((cx+22,cy+14),str(v),font=fv,fill=fg); esp((cx+24,cy+ch-42),r.upper(),cour(22),fg,2)
            y+=((len(Nn)+cols-1)//cols)*(ch+14)+24
            if sl.get('texto'): paragrafo(sl['texto'],y,46)
        elif t=='ranking':
            L=sl['linhas']; row=min(96,(FIM-y)//len(L))
            for i,x in enumerate(L):
                yy=y+i*row; cor=OURO if i==0 else PAPEL
                d.text((60,yy+6),f'{i+1:02d}',font=arch(42),fill=OURO if i==0 else CINZA)
                d.text((140,yy+2),x[0].upper(),font=arch(44,800,80),fill=cor)
                if len(x)>2 and x[2]: d.text((140+larg(x[0].upper(),arch(44,800,80))+18,yy+22),x[2],font=cour(20),fill=CINZA)
                vw=larg(str(x[1]),arch(60)); d.text((W-60-vw,yy-4),str(x[1]),font=arch(60),fill=cor)
                d.line([60,yy+row-8,W-60,yy+row-8],fill=LINHA,width=1)
            if sl.get('texto'): paragrafo(sl['texto'],y+len(L)*row+20,36,CINZA)
        elif t=='jogo':
            esp((60,y),sl['data'].upper(),cour(30),CINZA,3); y+=60
            a,ga,gb,b=sl['placar']; fn=arch(70); fs=arch(200)
            d.text((60,y+60),a.upper(),font=fn,fill=OURO); bw=larg(b.upper(),fn); 
            sc=f'{ga} x {gb}'; d.text(((W-larg(sc,fs))//2,y+180),sc,font=fs,fill=PAPEL)
            d.text((W-60-bw,y+60),b.upper(),font=fn,fill=PAPEL); y+=420
            esp((60,y),sl['local'].upper(),cour(24),CINZA,2); y+=56
            for gl in sl.get('gols',[]): d.text((60,y),gl.lstrip('★ '),font=arch(44,700,80),fill=OURO if gl.startswith('★') else PAPEL); y+=58
            if sl.get('texto'): paragrafo(sl['texto'],y+20,42,CINZA)
        elif t=='escalacao':
            n=sl['nomes']; col=(W-120)//2
            for i,nm in enumerate(n):
                cx=60+(i%2)*col; cy=y+(i//2)*92
                d.text((cx,cy),f'{i+1:02d}',font=arch(36),fill=CINZA); d.text((cx+70,cy-2),nm.upper(),font=arch(44,800,80),fill=PAPEL)
            yy=y+((len(n)+1)//2)*92+20
            if sl.get('tecnico'): esp((60,yy),'TÉCNICO',cour(24),CINZA,3); d.text((60,yy+36),sl['tecnico'].upper(),font=arch(52),fill=OURO)
    d.line([60,H-120,W-60,H-120],fill=LINHA,width=2)
    u='GALOMETRICS.COM.BR'; wu=larg(u,cour(26),3)+30; d.rectangle([W-60-wu,H-100,W-60,H-56],fill=OURO); esp((W-60-wu+15,H-92),u,cour(26),TINTA,3)
    rod=sl.get('rodape',S.get('rodape','')); pg=f'{idx+1}/{N}'
    tx=pg+('  ·  '+rod if rod else '')
    while larg(tx,cour(20),1)>W-120-wu-30: tx=tx[:-2]
    esp((60,H-90),tx,cour(20),CINZA,1)
    im.save(f'{OUT}/{idx+1:02d}.png')
print(OUT, N)

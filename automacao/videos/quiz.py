"""Reel de quiz "isso ou aquilo" para divulgar os Desafios do dia do site (estilo: 3 rodadas, cronômetro,
revelação com destaque, a última é a "final" mais apertada, cartão de chamada no fim e volta para o começo em loop).
Uso: python3 automacao/videos/quiz.py automacao/videos/quiz/<episodio>.json saida.mp4
     QUADROS=1.0,4.2,9.0 python3 ... saida.png   -> só exporta esses instantes (conferência visual)

Spec: {"rodadas":[{"pergunta":"QUEM FEZ MAIS GOLS?","tipo":"gols"|"jogos"|"estreia", "a":"Marques","b":"Diego Tardelli",
        "final":false}], "cta":{...opcional}}
Os números vêm da página do jogador no site (jogador/<slug>/index.html), que já usa a contagem aceita.
tipo gols/jogos: ganha quem tem mais. estreia: ganha quem estreou antes (pergunta "QUEM ESTREOU PRIMEIRO?")."""
import json, sys, os, re, math, subprocess, unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from desafio_lib import chute, marca
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F=R+'/automacao/fonts/'
SPEC=json.load(open(sys.argv[1])); OUT=sys.argv[2]
W,H,FPS=1080,1920,30
OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(12,12,11); LINHA=(52,51,47); CARD=(28,27,24); TINTA=(14,14,13)

@lru_cache(maxsize=None)
def _arch(sz,w,wd):
    x=ImageFont.truetype(F+'archivo.ttf',sz); x.set_variation_by_axes([w,wd]); return x
def arch(sz,w=900,wd=62): return _arch(max(6,int(sz)),w,wd)
@lru_cache(maxsize=None)
def cour(sz): return ImageFont.truetype(F+'courier.ttf',int(sz))
def L(d,t,fo): return d.textlength(t,font=fo)
def ease(t): t=max(0.,min(1.,t)); return 1-(1-t)**3
def eio(t): t=max(0.,min(1.,t)); return t*t*(3-2*t)
def back(t):
    t=max(0.,min(1.,t)); c=1.70158; return 1+(c+1)*(t-1)**3+c*(t-1)**2

# ---------- dados do site
def slug(n): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',n.lower()).encode('ascii','ignore').decode()).strip('-')
def site(nome):
    f=f'{R}/jogador/{slug(nome)}/index.html'; s=open(f,encoding='utf-8').read()
    m=re.search(r'fez ([\d.]+) jogos e ([\d.]+) gols pelo Galo, de (\d{4}) a (\d{4})',s)
    if not m: m=re.search(r'fez ([\d.]+) jogos? e ([\d.]+) gols? pelo Galo, em (\d{4})()',s)
    j,g,a1,a2=int(m[1].replace('.','')),int(m[2].replace('.','')),int(m[3]),int(m[4] or m[3])
    return dict(nome=nome,jogos=j,gols=g,a1=a1,a2=a2,periodo=f'{a1}–{a2}' if a1!=a2 else str(a1))
CRD=R+'/escudos/galo/'
@lru_cache(maxsize=None)
def crest(ano,hh):
    esc=None
    for fn in sorted(os.listdir(CRD)):
        m=fn[:-5].split('-')
        if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
    cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); return cr.resize((int(cr.width*hh/cr.height),hh),Image.LANCZOS)

REC=R+'/automacao/fotos/recortes/'
def tem_foto(nome): return os.path.exists(REC+slug(nome)+'.png')
@lru_cache(maxsize=None)
def foto(nome,hh):
    im=Image.open(REC+slug(nome)+'.png').convert('RGBA'); bb=im.getbbox(); im=im.crop(bb)
    im=im.crop((0,0,im.width,min(im.height,int(im.width*1.05))))  # do peito para cima
    s=min(hh/im.height,(CW-60)/im.width); return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
ROD=[]
for r in SPEC['rodadas']:
    a,b=site(r['a']),site(r['b']); tp=r['tipo']
    if tp=='estreia': va,vb=a['a1'],b['a1']; ga=va<vb; ra,rb=f'estreia {va}',f'estreia {vb}'
    else:
        va,vb=a[tp],b[tp]; ga=va>vb; u=lambda v:f'{v:,}'.replace(',','.')+(' gols' if tp=='gols' else ' jogos'); ra,rb=u(va),u(vb)
    assert va!=vb, f'empate em {r}'
    ff=tem_foto(a['nome']) and tem_foto(b['nome'])
    oc=tp=='estreia'
    ROD.append(dict(r,A=dict(a,val=ra,foto=ff,oculta=oc),B=dict(b,val=rb,foto=ff,oculta=oc),ganha='a' if ga else 'b'))
    print(f"{r['pergunta']} {a['nome']} {ra} x {rb} {b['nome']} -> {'a' if ga else 'b'}")

# ---------- tempos
RD=7.2; T_REV=5.6; INTRO_FINAL=0.7; CTA=3.6
starts=[]; t=0
for r in ROD:
    starts.append(t); t+=RD+(INTRO_FINAL if r.get('final') else 0)
T_CTA=t; DUR=t+CTA

# ---------- fundo: campo visto de cima, linhas bem discretas
def fundo():
    im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
    for i in range(10):
        d.rectangle([0,i*H/10,W,(i+1)*H/10],fill=(20,20,18) if i%2 else (16,16,15))
    m=70; c=(34,34,31); w=4
    d.rectangle([m,m,W-m,H-m],outline=c,width=w); d.line([m,H/2,W-m,H/2],fill=c,width=w)
    d.ellipse([W/2-190,H/2-190,W/2+190,H/2+190],outline=c,width=w)
    for y0,s in [(m,1),(H-m,-1)]:
        d.rectangle([W/2-330,min(y0,y0+s*300),W/2+330,max(y0,y0+s*300)],outline=c,width=w)
        d.rectangle([W/2-150,min(y0,y0+s*110),W/2+150,max(y0,y0+s*110)],outline=c,width=w)
    v=Image.radial_gradient('L').resize((int(W*1.6),int(H*1.6))).crop((int(W*.3),int(H*.3),int(W*1.3),int(H*1.3)))
    im=Image.composite(Image.new('RGB',(W,H),(4,4,4)),im,v.point(lambda p:max(0,min(255,(p-90)*2))))
    return im
BASE=fundo()
LOGO=crest(9999,70)

# ---------- cartão do jogador
CW,CH=450,690; GAP=40; CY=560
X_A=(W-2*CW-GAP)//2; X_B=X_A+CW+GAP
@lru_cache(maxsize=None)
def glow(cor,a):
    g=Image.new('RGBA',(CW+120,CH+120),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle([60,60,60+CW,60+CH],radius=40,fill=cor+(a,))
    return g.filter(ImageFilter.GaussianBlur(26))
def cartao(p,estado,rev):
    """estado: 'neutro' | 'ganhou' | 'perdeu'; rev 0..1 (animação da revelação)"""
    im=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(im)
    gan=estado=='ganhou'; per=estado=='perdeu'
    fill=OURO if gan else CARD
    d.rounded_rectangle([0,0,CW-1,CH-1],radius=38,fill=fill+(255,),outline=(OURO if not gan else (250,214,110))+(255,),width=5 if not per else 3)
    # escudo da época
    hh=300; esconde=p.get('oculta') and rev<=0  # pergunta de estreia: nada de ano nem escudo da época antes de revelar
    cr=foto(p['nome'],330) if p.get('foto') else crest(9999 if p.get('oculta') else int((p['a1']+min(p['a2'],p['a1']+4))/2),hh)
    if not gan:
        hal=Image.new('RGBA',(CW,CH),(0,0,0,0)); ImageDraw.Draw(hal).ellipse([CW/2-170,70,CW/2+170,410],fill=OURO+(40,))
        hal=hal.filter(ImageFilter.GaussianBlur(40)); im.alpha_composite(hal); d=ImageDraw.Draw(im)
    im.alpha_composite(cr,(int(CW/2-cr.width/2),80)); d=ImageDraw.Draw(im)
    # nome
    nm=p['nome']; fo=arch(64,880,66)
    while L(d,nm,fo)>CW-50: fo=arch(fo.size-2,880,66)
    cor_t=TINTA if gan else PAPEL
    d.text((CW/2-L(d,nm,fo)/2,418),nm,font=fo,fill=cor_t)
    per_t='' if esconde else p['periodo']
    fp=cour(30); d.text((CW/2-L(d,per_t,fp)/2,500),per_t,font=fp,fill=(70,58,20) if gan else CINZA)
    # pílula do valor
    pw,ph=CW-90,88; px,py=45,CH-130
    d.rounded_rectangle([px,py,px+pw,py+ph],radius=22,fill=TINTA if gan else (8,8,8),outline=None if gan else LINHA,width=3)
    if rev>0:
        tx=p['val']; fv=arch(50,900,70)
        while L(d,tx,fv)>pw-30: fv=arch(fv.size-2,900,70)
        d.text((px+pw/2-L(d,tx,fv)/2,py+ph/2-fv.size*0.62),tx,font=fv,fill=OURO if not per else (150,120,40))
    else:
        fv=arch(60); d.text((px+pw/2-L(d,'?',fv)/2,py+ph/2-38),'?',font=fv,fill=OURO)
    if gan:  # selo de certo
        s=int(70*back(rev*1.6));
        if s>4:
            sel=Image.new('RGBA',(80,80),(0,0,0,0)); sd=ImageDraw.Draw(sel); sd.ellipse([3,3,76,76],fill=PAPEL+(255,),outline=TINTA+(255,),width=4)
            sd.line([(22,42),(35,55),(58,27)],fill=TINTA+(255,),width=8,joint='curve'); sel=sel.resize((s,s),Image.LANCZOS)
            im.alpha_composite(sel,(CW-28-s//2-30,28+35-s//2))
    if per:
        a=im.getchannel('A').point(lambda v:int(v*(1-0.55*min(1,rev*2)))); im.putalpha(a)
    return im

def vs(im,cx,cy,s):
    if s<=0.02: return
    r=int(66*s); d=ImageDraw.Draw(im)
    d.ellipse([cx-r-6,cy-r-6,cx+r+6,cy+r+6],fill=PRETO); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=OURO)
    fo=arch(int(56*s),900,70); d.text((cx-L(d,'VS',fo)/2,cy-fo.size*0.62),'VS',font=fo,fill=TINTA)

def titulo(im,txt,a,y=300):
    if a<=0: return
    d=ImageDraw.Draw(im); fo=arch(104,900,64)
    while L(d,txt,fo)>W-120: fo=arch(fo.size-2,900,64)
    s=0.85+0.15*back(a); lay=Image.new('RGBA',(W,240),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    tw=L(ld,txt,fo); x=(W-tw)/2
    for dx,dy in [(0,7)]: ld.text((x+dx,40+dy),txt,font=fo,fill=(0,0,0,200))
    ld.text((x,40),txt,font=fo,fill=PAPEL+(255,))
    if s!=1: lay=lay.resize((int(W*s),int(240*s)),Image.LANCZOS)
    al=lay.getchannel('A').point(lambda v:int(v*min(1,a*1.5))); lay.putalpha(al)
    im.paste(lay,(int(W/2-lay.width/2),int(y-lay.height/2+40)),lay)

def pill(im,txt,x,y,a,cor=OURO,fg=TINTA,size=34,rot=0):
    if a<=0: return
    fo=arch(size,900,72); tmp=ImageDraw.Draw(im); tw=L(tmp,txt,fo)
    lay=Image.new('RGBA',(int(tw+60),int(size*1.9)),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    ld.rounded_rectangle([0,0,lay.width-1,lay.height-1],radius=lay.height//2,fill=cor+(255,))
    ld.text((30,lay.height/2-size*0.62),txt,font=fo,fill=fg)
    s=back(a); lay=lay.resize((max(1,int(lay.width*s)),max(1,int(lay.height*s))),Image.LANCZOS)
    if rot: lay=lay.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.paste(lay,(int(x-lay.width/2),int(y-lay.height/2)),lay)

def barra(im,frac,y=440):
    d=ImageDraw.Draw(im); x0,x1=90,W-90
    d.rounded_rectangle([x0,y,x1,y+16],radius=8,fill=(40,39,36))
    if frac>0: d.rounded_rectangle([x0,y,x0+(x1-x0)*frac,y+16],radius=8,fill=OURO if frac>0.25 else (214,90,40))

def rodape(im,a=1):
    d=ImageDraw.Draw(im); im.paste(LOGO,(int(W/2-LOGO.width/2),1285),LOGO); d=ImageDraw.Draw(im)
    s1='JOGUE TODO DIA NO SITE'; f1=arch(40,850,70); d.text((W/2-L(d,s1,f1)/2,1370),s1,font=f1,fill=PAPEL)
    s2='galometrics.com.br'; f2=cour(38); d.text((W/2-L(d,s2,f2)/2,1428),s2,font=f2,fill=OURO)

def rodada(im,r,i,t):
    """t = tempo dentro da rodada (já sem a intro da final)"""
    n=len(ROD)
    # entrada
    e_t=ease(t/0.45); sai=eio((t-(RD-0.32))/0.32)
    titulo(im,r['pergunta'],min(1,t/0.35)*(1-sai))
    if r.get('final'): pill(im,'FINAL · O MAIS APERTADO',W/2,205,min(1,t/0.3)*(1-sai),cor=(214,90,40),fg=PAPEL,size=32,rot=2)
    else: pill(im,f'{i+1}/{n}',W/2,205,min(1,t/0.3)*(1-sai),cor=PAPEL,fg=TINTA,size=30)
    barra(im,0 if t>=T_REV else 1-max(0,(t-0.45))/(T_REV-0.45)) if sai<1 else None
    rev=0 if t<T_REV else ease((t-T_REV)/0.35)
    for k,(p,x0) in enumerate([(r['A'],X_A),(r['B'],X_B)]):
        lado='a' if k==0 else 'b'
        est='neutro' if t<T_REV else ('ganhou' if r['ganha']==lado else 'perdeu')
        c=cartao(p,est,rev)
        ent=ease((t-0.08*k)/0.45); y=CY+(1-ent)*900
        if est=='ganhou' and rev<1:  # pulinho
            s=1+0.06*math.sin(rev*math.pi); c=c.resize((int(CW*s),int(CH*s)),Image.LANCZOS)
        x=x0-(c.width-CW)/2-sai*(W+200)*(1 if k==0 else 1); yy=y-(c.height-CH)/2
        if est=='ganhou':
            g=glow(OURO,int(150*rev)); im.paste(g,(int(x-60),int(yy-60)),g)
        im.paste(c,(int(x),int(yy)),c)
    vs(im,W/2-sai*(W+200),CY+CH/2-40,back((t-0.3)/0.3)*(1-min(1,rev*0)))

def intro_final(im,t):
    a=back(t/0.3); out=eio((t-(INTRO_FINAL-0.2))/0.2)
    pill(im,'FINAL · O MAIS APERTADO',W/2,H/2-200,a*(1-out)*1.0,cor=(214,90,40),fg=PAPEL,size=62,rot=4)

def cta(im,t):
    d=ImageDraw.Draw(im); a=ease(t/0.4); out=eio((t-(CTA-0.45))/0.45)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    f1=arch(118,900,64); s1='QUANTAS VOCÊ'; s2='ACERTOU?'
    ld.text((W/2-L(ld,s1,f1)/2,300),s1,font=f1,fill=PAPEL); ld.text((W/2-L(ld,s2,f1)/2,430),s2,font=f1,fill=OURO)
    f3=arch(48,700,80); s3='Tem 8 desafios novos todo dia no site'
    ld.text((W/2-L(ld,s3,f3)/2,610),s3,font=f3,fill=PAPEL)
    jogos=['Mais ou menos','Galodle','Quem é?','Placar do dia','Conexões','Impostor','Pela carreira','Escalação']
    fj=arch(40,850,72); y=720; linha=[]; rows=[]
    for j in jogos:
        linha.append(j)
        if sum(L(ld,x,fj)+70 for x in linha)>W-140: rows.append(linha[:-1]); linha=[j]
    rows.append(linha)
    for ri,row in enumerate(rows):
        tw=sum(L(ld,x,fj)+56 for x in row)+18*(len(row)-1); x=(W-tw)/2
        for ci,j in enumerate(row):
            k=ri*4+ci; aa=ease((t-0.15-0.06*k)/0.3)
            if aa<=0: x+=L(ld,j,fj)+56+18; continue
            w=L(ld,j,fj)+56; yy=y+ri*100+(1-aa)*40
            ld.rounded_rectangle([x,yy,x+w,yy+76],radius=38,fill=CARD+(255,),outline=OURO+(255,),width=3)
            ld.text((x+28,yy+14),j,font=fj,fill=PAPEL); x+=w+18
    yb=1000; ab=back((t-0.7)/0.35)
    if ab>0:
        s4='galometrics.com.br'; f4=arch(70,900,68); w4=L(ld,s4,f4)+90
        bt=Image.new('RGBA',(int(w4),130),(0,0,0,0)); bd=ImageDraw.Draw(bt); bd.rounded_rectangle([0,0,bt.width-1,129],radius=65,fill=OURO+(255,))
        bd.text((45,22),s4,font=f4,fill=TINTA); bt=bt.resize((max(1,int(bt.width*ab)),max(1,int(130*ab))),Image.LANCZOS)
        lay.paste(bt,(int(W/2-bt.width/2),int(yb+65-bt.height/2)),bt)
    f5=cour(36); s5='link na bio · menu Desafios'; ld.text((W/2-L(ld,s5,f5)/2,1160),s5,font=f5,fill=CINZA)
    al=lay.getchannel('A').point(lambda v:int(v*a*(1-out))); lay.putalpha(al); im.paste(lay,(0,0),lay)

def quadro(t):
    im=BASE.copy().convert('RGBA')
    if t>=T_CTA: cta(im,t-T_CTA); return marca(im).convert('RGB')
    else:
        i=max(k for k,s in enumerate(starts) if s<=t); r=ROD[i]; tt=t-starts[i]
        if r.get('final'):
            if tt<INTRO_FINAL: rodape(im); intro_final(im,tt); return marca(im).convert('RGB')
            tt-=INTRO_FINAL
        if 0.45<=tt<T_REV: chute(im,1310,tt,0.45,T_REV)
        else: rodape(im)
        rodada(im,r,i,tt)
    return marca(im).convert('RGB')

# ---------- som: tique-taque do cronômetro, whoosh na entrada, carimbo e brilho na revelação
ev=[]
for s,r in zip(starts,ROD):
    o=s+(INTRO_FINAL if r.get('final') else 0)
    if r.get('final'): ev.append([s,'impacto',0.9])
    ev.append([o,'whoosh',0.7]); ev.append([o+0.32,'pop',0.5])
    k=o+0.5
    while k<o+T_REV-0.05: ev.append([k,'tick',0.55 if k<o+T_REV-1 else 0.8]); k+=0.25
    ev.append([o+T_REV,'carimbo',0.9]); ev.append([o+T_REV+0.02,'brilho',0.6])
ev.append([T_CTA,'whoosh',0.7]); ev+= [[T_CTA+0.15+0.06*k,'pop',0.35] for k in range(8)]; ev.append([T_CTA+0.7,'impacto',0.7])
QU=os.environ.get('QUADROS')
if QU:
    for x in QU.split(','):
        quadro(float(x)).save(OUT.replace('.png',f'-{x}.png'))
    sys.exit()
tmpd=os.path.dirname(os.path.abspath(OUT)); evf=OUT+'.sfx.json'; wav=OUT+'.sfx.wav'
json.dump(ev,open(evf,'w')); subprocess.run(['python3',R+'/automacao/videos/sfx.py',evf,wav,str(DUR)],check=True,stdout=subprocess.DEVNULL)
cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,
     '-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{DUR:.2f}','-movflags','+faststart',OUT]
pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for f in range(int(DUR*FPS)): pr.stdin.write(quadro(f/FPS).tobytes())
pr.stdin.close(); pr.wait(); os.remove(evf); os.remove(wav); print(OUT, f'{DUR:.1f}s')

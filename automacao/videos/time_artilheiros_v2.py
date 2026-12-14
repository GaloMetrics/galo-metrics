"""Time dos artilheiros, versão 2: campo em perspectiva, foco em quem está sendo citado,
contador de gols ao vivo, banco por posição, legenda palavra a palavra sincronizada com a narração.
Uso: python3 automacao/videos/time_artilheiros_v2.py saida.mp4"""
import json, sys, os, subprocess, math, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F=R+'/automacao/fonts/'
A=R+'/automacao/videos/audio/'
OUT=sys.argv[1]
PAL=json.load(open(A+'time-artilheiros-palavras.json'))
EXIBE={'Evando':'Ewando','Galo':'Galo'}
W,H,FPS=1080,1920,30
OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(12,12,11); LINHA=(64,62,57); CARD=(30,29,26)
from functools import lru_cache
@lru_cache(maxsize=None)
def _arch(sz,w,wd):
    x=ImageFont.truetype(F+'archivo.ttf',sz); x.set_variation_by_axes([w,wd]); return x
def arch(sz,w=900,wd=62): return _arch(max(6,int(sz)),w,wd)
@lru_cache(maxsize=None)
def _cour(sz): return ImageFont.truetype(F+'courier.ttf',sz)
def cour(sz): return _cour(int(sz))
def tw(p): return next(w['t'] for w in PAL if w['p'].strip('.,?:!…')==p)
def tw_n(p,n): return [w['t'] for w in PAL if w['p'].strip('.,?:!…')==p][n]
DUR=PAL[-1]['f']+1.6
# ---------- escudos do Galo por época
CRD=R+'/escudos/galo/'
def crest(ano,hh):
    esc=None
    for fn in sorted(os.listdir(CRD)):
        m=fn[:-5].split('-')
        if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
    cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); return cr.resize((int(cr.width*hh/cr.height),hh),Image.LANCZOS)
# ---------- time
TIT=[ # nome, gols, anos, ano_escudo, x, y(0 ataque .. 1 gol), palavra-gatilho
 ('Ortiz',7,'1976-77',1976,.5,.95,'Ortiz'),
 ('Nelinho',52,'1982-87',1984,.88,.67,'Nelinho'),
 ('Paulo Roberto',39,'1986-96',1990,.12,.67,'Roberto'),
 ('Leonardo Silva',36,'2011-19',2014,.36,.78,'Silva'),
 ('Réver',31,'2010-23',2013,.64,.78,'Réver'),
 ('Danival',59,'1970-78',1974,.5,.53,'Danival'),
 ('Jairo',119,'1926-33',1930,.24,.38,'Jairo'),
 ('Tomazinho',112,'1954-60',1956,.76,.38,'Tomazinho'),
 ('Mário de Castro',195,'1925-40',1930,.17,.13,'Castro'),
 ('Dario',211,'1968-79',1971,.83,.13,'Maravilha'),
 ('Reinaldo',255,'1973-85',1977,.5,.05,'Reinaldo')]
TIT=[dict(nome=a,gols=b,anos=c,esc=d,x=e,y=f,t=tw(g)) for a,b,c,d,e,f,g in TIT]
BANCO=[('ATAQUE',[('Guará','168','Guará'),('Lucas','152','Lucas'),('Said','142','Said')]),
 ('MEIO',[('Alvinho','112','Alvinho'),('Marcelo Oliveira','103','Marcelo'),('Toninho Cerezo','52','Cerezo')]),
 ('ZAGA',[('Ewando','24','Evando'),('William','23','William')]),
 ('LATERAIS',[('Mancini','27','Mancini'),('Guilherme Arana','24','Arana')]),
 ('GOL',[('Everson','0*','Everson')])]
T_BANCO=tw_n('banco',0)-0.2; T_FORA=tw_n('banco',1)-1.4; T_TOTAL=tw('titulares')-0.6; T_CTA=tw('Quem')-0.15
T_SETE=[w['t'] for w in PAL if w['p'].strip('.,')=='sete'][-1]
FORA=[('Hulk','140',2021,'Hulk'),('Guilherme','139',2000,'Guilherme'),('Marques','133',2000,'Marques')]
T_JOGO=tw('Começa')-0.2
# ---------- campo em perspectiva
TOP,BOT=470,1450; WT,WB=720,980
def P(x,y):
    w=WT+(WB-WT)*y; return W/2+(x-.5)*w, TOP+y*(BOT-TOP)
def campo():
    im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
    n=12
    for i in range(n):
        y0,y1=i/n,(i+1)/n
        poly=[P(-0.04,y0),P(1.04,y0),P(1.04,y1),P(-0.04,y1)]
        d.polygon(poly,fill=(24,24,21) if i%2 else (19,19,17))
    def ln(pts,w=3): d.line(pts,fill=LINHA,width=w)
    ln([P(0,0),P(1,0),P(1,1),P(0,1),P(0,0)])
    ln([P(0,.5),P(1,.5)])
    pts=[P(.5+.17*math.cos(a)*(1),.5+.085*math.sin(a)) for a in [i/40*2*math.pi for i in range(41)]]; ln(pts)
    for y0,s in [(0,1),(1,-1)]:
        ln([P(.25,y0),P(.25,y0+s*.16),P(.75,y0+s*.16),P(.75,y0)])
        ln([P(.38,y0),P(.38,y0+s*.06),P(.62,y0+s*.06),P(.62,y0)])
    # vinheta
    v=Image.radial_gradient('L').resize((W*2,H*2)).crop((W//2,H//2,W//2+W,H//2+H)).point(lambda p:int(min(255,p*0.9)))
    im=Image.composite(Image.new('RGB',(W,H),PRETO),im,v.point(lambda p:max(0,p-120)))
    return im
BASE=campo()
CRESTS={p['nome']:crest(p['esc'],46) for p in TIT}
for nm,_,ano,_ in FORA: CRESTS[nm]=crest(ano,70)
LOGO=crest(9999,92)
@lru_cache(maxsize=None)
def _cr(nm,s):
    c=CRESTS[nm]; return c.resize((max(1,int(c.width*s)),max(1,int(c.height*s))),Image.LANCZOS)
def ease(t): t=max(0.,min(1.,t)); return 1-(1-t)**3
def pop(t): 
    if t<=0: return 0
    if t<0.25: return ease(t/0.25)*1.12
    return 1.12-0.12*ease((t-0.25)/0.25)
def L(d,t,fo): return d.textlength(t,font=fo)
def card(im,d,cx,cy,p,s,foco,alpha_dim):
    w,h=230*s,124*s; x0,y0=cx-w/2,cy-h/2
    if foco>0:
        g=Image.new('RGBA',(int(w+80),int(h+80)),(0,0,0,0)); gd=ImageDraw.Draw(g)
        gd.rounded_rectangle([40,40,40+w,40+h],radius=int(18*s),fill=OURO+(int(170*foco),))
        g=g.filter(ImageFilter.GaussianBlur(18)); im.paste(g,(int(x0-40),int(y0-40)),g); d=ImageDraw.Draw(im)
    fill=tuple(int(c*(1-alpha_dim)+PRETO[i]*alpha_dim) for i,c in enumerate(CARD))
    d.rounded_rectangle([x0,y0,x0+w,y0+h],radius=int(16*s),fill=fill,outline=OURO if foco>0.05 else LINHA,width=max(2,int(3*s)))
    cr=_cr(p['nome'],round(s,2))
    im.paste(cr,(int(x0+12*s),int(y0+12*s)),cr); d=ImageDraw.Draw(im)
    gtxt=str(p['_g']); fo=arch(62*s); col=OURO if alpha_dim<0.5 else (120,100,40)
    d.text((x0+w-14*s-L(d,gtxt,fo),y0+2*s),gtxt,font=fo,fill=col)
    fn=arch(30*s,850,68); nm=p['nome'].upper()
    while L(d,nm,fn)>w-24*s and fn.size>7: fn=arch(fn.size-1,850,68)
    d.text((x0+12*s,y0+h-62*s),nm,font=fn,fill=PAPEL if alpha_dim<0.5 else CINZA)
    d.text((x0+12*s,y0+h-28*s),p['anos'],font=cour(17*s),fill=CINZA)
    return d
# ---------- legenda
CH=[]; cur=[]
for w in PAL:
    cur.append(w)
    if len(cur)>=3 or re.search(r'[.,?:!…]$',w['p']): CH.append(cur); cur=[]
if cur: CH.append(cur)
def legenda(d,t):
    for ch in CH:
        if ch[0]['t']-0.05<=t<=ch[-1]['f']+0.12:
            fo=arch(58,900,70); ws=[EXIBE.get(w['p'].strip('.,?:!…'),w['p'].strip('.,?:!…')).upper() for w in ch]
            tot=sum(L(d,x,fo) for x in ws)+18*(len(ws)-1); x=(W-tot)/2; y=1600
            d.rounded_rectangle([x-24,y-10,x+tot+24,y+76],radius=14,fill=(0,0,0))
            for w,s in zip(ch,ws):
                ativo=w['t']<=t<=w['f']+0.08
                d.text((x,y),s,font=fo,fill=OURO if ativo else PAPEL); x+=L(d,s,fo)+18
            return
# ---------- render
cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-i',A+'time-artilheiros-narracao.mp3','-i',R+'/automacao/audio/hino-base.mp3',
     '-filter_complex',f'[2:a]volume=0.10,afade=t=out:st={DUR-3}:d=3[h];[1:a]volume=1.0[v];[v][h]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,alimiter=limit=0.95[a]',
     '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(DUR),OUT+'.tmp.mp4']
QU=os.environ.get('QUADROS')
if not QU: pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
LISTA=[int(float(x)*FPS) for x in QU.split(',')] if QU else range(int(DUR*FPS))
for f in LISTA:
    t=f/FPS; im=BASE.copy(); d=ImageDraw.Draw(im)
    # cabeçalho
    im.paste(LOGO,(60,90),LOGO); d=ImageDraw.Draw(im)
    d.text((170,96),'O TIME DOS',font=arch(44),fill=CINZA); d.text((170,138),'ARTILHEIROS',font=arch(74),fill=PAPEL)
    soma=0
    for p in TIT:
        if t>=p['t']: soma+=int(p['gols']*ease((t-p['t'])/0.7))
    st=f'{soma:,}'.replace(',','.'); fo=arch(92); d.text((W-60-L(d,st,fo),88),st,font=fo,fill=OURO)
    fl=cour(22); d.text((W-60-L(d,'GOLS NO TIME',fl),196),'GOLS NO TIME',font=fl,fill=CINZA)
    d.line([60,262,W-60,262],fill=LINHA,width=2)
    # quem está em foco
    ativos=[p for p in TIT if t>=p['t']]
    foco_nome=max(ativos,key=lambda p:p['t'])['nome'] if ativos and t<T_BANCO else None
    dim=0 if t<T_BANCO else min(.75,ease((t-T_BANCO)/0.6)*.75)
    for p in sorted(TIT,key=lambda p:p['y']):
        if t<p['t']: continue
        a=t-p['t']; s=(0.82+0.3*p['y'])*pop(a)
        if s<=0.25: continue
        p['_g']=int(p['gols']*ease(a/0.7))
        foco=1.0 if p['nome']==foco_nome else 0
        if p['nome']=='Reinaldo' and T_BANCO>t>=p['t']: foco=1.0
        cx,cy=P(p['x'],p['y'])
        d=card(im,d,cx,cy,p,s*(1.1 if foco else 1),foco,dim)
    # gancho
    if t<T_JOGO+0.5:
        a=1-ease((t-T_JOGO)/0.5) if t>T_JOGO else 1
        ov=Image.new('L',(W,H),int(230*a)); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        linhas=['E SE O GALO','MONTASSE UM TIME','SÓ COM OS MAIORES','ARTILHEIROS','DE CADA POSIÇÃO?']
        for i,l in enumerate(linhas):
            ti=PAL[0]['t']+i*0.55; aa=ease((t-ti)/0.3)
            if aa<=0: continue
            fo=arch(104 if i!=3 else 132); col=OURO if i==3 else PAPEL
            d.text(((W-L(d,l,fo))/2,560+i*130+(1-aa)*30+(30 if i==4 else 0)),l,font=fo,fill=col)
    # banco
    if T_BANCO<=t<T_FORA+0.4:
        a=ease((t-T_BANCO)/0.5); b=1-ease((t-T_FORA)/0.4) if t>T_FORA else 1; a*=b
        px=int(W-(W-120)*a)
        pan=Image.new('RGBA',(W-120,1180),(16,16,14,245)); im.paste(pan,(px,330),pan); d=ImageDraw.Draw(im)
        d.rectangle([px,330,px+6,1510],fill=OURO)
        d.text((px+50,360),'O BANCO',font=arch(96),fill=OURO)
        y=490
        for lab,itens in BANCO:
            d.text((px+50,y),lab,font=cour(26),fill=OURO); y+=40
            for nm,gl,pal_ in itens:
                tt=tw(pal_)
                if t>=tt:
                    aa=ease((t-tt)/0.3); fn=arch(48,850,70); d.text((px+50+(1-aa)*40,y),nm.upper(),font=fn,fill=PAPEL)
                    g=gl+(' GOLS' if gl!='0*' else ' GOL'); fg=arch(42,600,80); d.text((px+W-120-50-L(d,g,fg),y+4),g,font=fg,fill=CINZA)
                y+=58
            y+=22
        if t>=T_SETE-0.3:
            aa=ease((t-T_SETE+0.3)/0.4); fo=arch(32,600,90)
            d.text((px+50,y-6),'* 7 PÊNALTIS CONVERTIDOS EM DISPUTAS',font=fo,fill=OURO)
            d.text((px+50,y+36),'(não contam como gol)',font=arch(28,500,90),fill=CINZA)
    # fora
    if T_FORA<=t<T_TOTAL:
        a=ease((t-T_FORA)/0.4); ov=Image.new('L',(W,H),int(235*a)); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        fo=arch(72); tx='NEM NO BANCO COUBE'; d.text(((W-L(d,tx,fo))/2,470),tx,font=fo,fill=PAPEL)
        for i,(nm,gl,ano,pal_) in enumerate(FORA):
            tt=tw(pal_)-0.1
            if t<tt: continue
            aa=pop(t-tt); y=620+i*250; x0=170
            cr=CRESTS[nm]; im.paste(cr,(x0,int(y+20)),cr); d=ImageDraw.Draw(im)
            d.text((x0+110,y),nm.upper(),font=arch(96*aa if aa>0 else 1),fill=PAPEL)
            d.text((x0+110,y+110),gl+' GOLS',font=arch(52,600,80),fill=OURO)
            if t>tt+0.35:
                sx=x0+600; d.rounded_rectangle([sx,y+30,sx+190,y+110],radius=10,outline=OURO,width=5)
                d.text((sx+22,y+40),'FORA',font=arch(58),fill=OURO)
    # total
    if T_TOTAL<=t<T_CTA:
        a=ease((t-T_TOTAL)/0.4); ov=Image.new('L',(W,H),int(235*a)); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        v=f"{int(1116*ease((t-T_TOTAL)/1.4)):,}".replace(',','.'); fo=arch(300); d.text(((W-L(d,v,fo))/2,680),v,font=fo,fill=OURO)
        fo2=arch(60,700,80); tx='GOLS SÓ DOS TITULARES'; d.text(((W-L(d,tx,fo2))/2,1010),tx,font=fo2,fill=PAPEL)
    # cta
    if t>=T_CTA:
        a=ease((t-T_CTA)/0.4); ov=Image.new('L',(W,H),int(240*a)); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        for i,l in enumerate(['QUEM VOCÊ','MUDARIA','DESSE TIME?']):
            fo=arch(120 if i==1 else 100); d.text(((W-L(d,l,fo))/2,640+i*130),l,font=fo,fill=OURO if i==1 else PAPEL)
        if t>=tw('Comenta'):
            fo=arch(54,700,80); tx='COMENTA AÍ'; x=(W-L(d,tx,fo)-40)/2; d.rounded_rectangle([x-10,1080,x+L(d,tx,fo)+50,1170],radius=45,fill=OURO); d.text((x+20,1092),tx,font=fo,fill=PRETO)
        fo=cour(30); u='GALOMETRICS.COM.BR'; d.text(((W-L(d,u,fo))/2,1260),u,font=fo,fill=CINZA)
    if t>=T_JOGO-0.2 and t<T_CTA: legenda(d,t)
    # marca fixa em todo o vídeo
    fo=arch(34,800,70); m1='@GALOMETRICS'; fo2=cour(26); m2='GALOMETRICS.COM.BR'
    w1=L(d,m1,fo); w2=L(d,m2,fo2); tot=w1+40+w2; x=(W-tot)/2; y=1770
    d.rounded_rectangle([x-26,y-14,x+tot+26,y+54],radius=30,fill=(0,0,0),outline=OURO,width=2)
    d.text((x,y-2),m1,font=fo,fill=OURO); d.text((x+w1+40,y+4),m2,font=fo2,fill=PAPEL)
    if QU: im.save(f'/tmp/q_{t:05.1f}.png'); continue
    pr.stdin.write(im.tobytes())
if not QU: pr.stdin.close(); pr.wait(); os.replace(OUT+'.tmp.mp4',OUT); print(OUT)

"""Time das contratações mais caras do Galo (Transfermarkt), no estilo do time dos artilheiros v2.
Uso: python3 automacao/videos/time_caras.py palavras.json narracao.mp3 saida.mp4   (QUADROS=1,20 para conferir)"""
import json, sys, os, subprocess, math, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F=R+'/automacao/fonts/'
PAL=json.load(open(sys.argv[1])); VOZ=sys.argv[2]; OUT=sys.argv[3]
for w in PAL: w.setdefault('f',w['t']+w.get('d',0.3))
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
def tw(p,n=0): return [w['t'] for w in PAL if w['p'].strip('.,?:!…')==p][n]
DUR=PAL[-1]['f']+1.6
CRD=R+'/escudos/galo/'
def crest(ano,hh):
    esc=None
    for fn in sorted(os.listdir(CRD)):
        m=fn[:-5].split('-')
        if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
    cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); return cr.resize((int(cr.width*hh/cr.height),hh),Image.LANCZOS)
G=json.load(open(R+'/data/galo.json')); JOG={p['nome']:p for p in G['jogadores']}; CON={}
for c in sorted(G['contr'],key=lambda c:-c['eur']): CON.setdefault(c['nome'],c)
def val(e): return ('€%.2f'%(e/1e6)).rstrip('0').rstrip('.').replace('.',',')+' MI'
POS=[('Victor',.5,.95,'Victor'),('Angelo Preciado',.88,.67,'Preciado'),('Lyanco',.64,.78,'Lyanco'),('Ruan',.36,.78,'Ruan'),
 ('Douglas Santos',.12,.67,'Douglas'),('Alexsander',.5,.53,'Alexsander'),('Matías Zaracho',.24,.38,'Zaracho'),('Guilherme',.76,.38,'Guilherme'),
 ('Tomás Cuello',.17,.13,'Cuello'),('Mateo Cassierra',.5,.05,'Cassierra'),('Júnior Santos',.83,.13,'Júnior')]
EXIB={'Angelo Preciado':'Preciado','Douglas Santos':'Douglas Santos','Matías Zaracho':'Zaracho','Tomás Cuello':'Cuello','Mateo Cassierra':'Cassierra'}
TIT=[]
for nm,x,y,pal in POS:
    c=CON[nm]; j=JOG[c['jogador']]
    TIT.append(dict(nome=EXIB.get(nm,nm),eur=c['eur'],valor=val(c['eur']),jg=f"{j['jogos']} J · {j['gols']} G",esc=c['ano'],x=x,y=y,t=tw(pal)))
TOTAL=sum(p['eur'] for p in TIT)
BANCO=[]
for nm,pal in [('Alan Minda','Minda'),('Rony','Rony'),('Gustavo Scarpa','Scarpa'),('Réver','Réver'),('Everson','Everson')]:
    c=CON[nm]; j=JOG[c['jogador']]; BANCO.append((nm,val(c['eur']),f"{j['jogos']} jogos, {j['gols']} gols",tw(pal)))
JS=JOG[CON['Júnior Santos']['jogador']]; HK=JOG['Hulk']
T_JOGO=tw('No')-0.3; T_JR=tw('Júnior'); T_BANCO=tw('banco')-0.2; T_HULK=tw('Hulk')-0.3; T_TOTAL=tw('onze')-0.3; T_CTA=tw('Quem')-0.15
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
CRESTS['Hulk']=crest(2021,70); CRESTS['Júnior Santos G']=crest(2025,110)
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
    gtxt=p['valor']; fo=arch(48*s); col=OURO if alpha_dim<0.5 else (120,100,40)
    d.text((x0+w-14*s-L(d,gtxt,fo),y0+2*s),gtxt,font=fo,fill=col)
    fn=arch(30*s,850,68); nm=p['nome'].upper()
    while L(d,nm,fn)>w-24*s and fn.size>7: fn=arch(fn.size-1,850,68)
    d.text((x0+12*s,y0+h-62*s),nm,font=fn,fill=PAPEL if alpha_dim<0.5 else CINZA)
    d.text((x0+12*s,y0+h-28*s),p['jg'],font=cour(17*s),fill=CINZA)
    return d

# ---------- legenda (sem pontuação: corta por 3 palavras ou pausa)
CH=[]; cur=[]
for i,w in enumerate(PAL):
    cur.append(w); nx=PAL[i+1]['t'] if i+1<len(PAL) else 99
    if len(cur)>=3 or nx-w['f']>0.25: CH.append(cur); cur=[]
if cur: CH.append(cur)
def legenda(d,t):
    for ch in CH:
        if ch[0]['t']-0.05<=t<=ch[-1]['f']+0.12:
            fo=arch(58,900,70); ws=[w['p'].upper() for w in ch]
            tot=sum(L(d,x,fo) for x in ws)+18*(len(ws)-1); x=(W-tot)/2; y=1600
            d.rounded_rectangle([x-24,y-10,x+tot+24,y+76],radius=14,fill=(0,0,0))
            for w,s in zip(ch,ws):
                d.text((x,y),s,font=fo,fill=OURO if w['t']<=t<=w['f']+0.08 else PAPEL); x+=L(d,s,fo)+18
            return
def escurece(im,t0,t,k=235):
    a=ease((t-t0)/0.4); ov=Image.new('L',(W,H),int(k*a)); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); return ImageDraw.Draw(im)
def centro(d,y,tx,fo,col): d.text(((W-L(d,tx,fo))/2,y),tx,font=fo,fill=col)
def mi(e): return ('%.1f'%(e/1e6)).replace('.',',')
cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-i',VOZ,'-i',R+'/automacao/audio/hino-base.mp3',
     '-filter_complex',f'[2:a]volume=0.10,afade=t=out:st={DUR-3}:d=3[h];[1:a]volume=1.0,apad[v];[v][h]amix=inputs=2:duration=longest:dropout_transition=0:normalize=0,alimiter=limit=0.95[a]',
     '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(DUR),OUT+'.tmp.mp4']
QU=os.environ.get('QUADROS')
if not QU: pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
LISTA=[int(float(x)*FPS) for x in QU.split(',')] if QU else range(int(DUR*FPS))
for f in LISTA:
    t=f/FPS; im=BASE.copy(); d=ImageDraw.Draw(im)
    im.paste(LOGO,(60,90),LOGO); d=ImageDraw.Draw(im)
    d.text((170,96),'O TIME DAS',font=arch(44),fill=CINZA); d.text((170,138),'MAIS CARAS',font=arch(74),fill=PAPEL)
    soma=sum(p['eur']*ease((t-p['t'])/0.7) for p in TIT if t>=p['t'])
    st='€'+mi(soma)+' MI'; fo=arch(78); d.text((W-60-L(d,st,fo),96),st,font=fo,fill=OURO)
    fl=cour(22); d.text((W-60-L(d,'CUSTO DO TIME',fl),196),'CUSTO DO TIME',font=fl,fill=CINZA)
    d.line([60,262,W-60,262],fill=LINHA,width=2)
    ativos=[p for p in TIT if t>=p['t']]
    foco_nome=max(ativos,key=lambda p:p['t'])['nome'] if ativos and t<T_BANCO else None
    dim=0 if t<T_BANCO else min(.75,ease((t-T_BANCO)/0.6)*.75)
    for p in sorted(TIT,key=lambda p:p['y']):
        if t<p['t']: continue
        a=t-p['t']; s=(0.82+0.3*p['y'])*pop(a)
        if s<=0.25: continue
        foco=1.0 if p['nome']==foco_nome else 0
        cx,cy=P(p['x'],p['y'])
        d=card(im,d,cx,cy,p,s*(1.1 if foco else 1),foco,dim)
    # gancho
    if t<T_JOGO+0.5:
        a=1-ease((t-T_JOGO)/0.5) if t>T_JOGO else 1
        ov=Image.new('L',(W,H),int(230*a)); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        linhas=['E SE O GALO','MONTASSE UM TIME','SÓ COM AS','CONTRATAÇÕES','MAIS CARAS?']
        for i,l in enumerate(linhas):
            ti=PAL[0]['t']+i*0.55; aa=ease((t-ti)/0.3)
            if aa<=0: continue
            fo=arch(104 if i<3 else 124); col=OURO if i>=3 else PAPEL
            d.text(((W-L(d,l,fo))/2,560+i*130+(1-aa)*30),l,font=fo,fill=col)
        if t>=tw('Valores')-0.1:
            centro(d,1250,'VALORES DO TRANSFERMARKT, EM EURO',cour(30),CINZA)
    # a mais cara
    if T_JR+0.9<=t<T_BANCO:
        d=escurece(im,T_JR+0.9,t)
        centro(d,430,'A MAIS CARA DA HISTÓRIA',arch(58,800,75),CINZA)
        cr=CRESTS['Júnior Santos G']; im.paste(cr,((W-cr.width)//2,530),cr); d=ImageDraw.Draw(im)
        centro(d,670,'JÚNIOR SANTOS',arch(118),PAPEL)
        if t>=tw('Sete')-0.1: centro(d,820,'€7,6 MI',arch(170),OURO)
        if t>=tw('Vinte')-0.1:
            fo=arch(120); centro(d,1040,f"{JS['jogos']} JOGOS",fo,PAPEL)
        if t>=tw('Dois')-0.1:
            centro(d,1180,f"{JS['gols']} GOLS",arch(120),OURO)
    # banco
    if T_BANCO<=t<T_HULK+0.4:
        a=ease((t-T_BANCO)/0.5); b=1-ease((t-T_HULK)/0.4) if t>T_HULK else 1; a*=b
        px=int(W-(W-120)*a)
        pan=Image.new('RGBA',(W-120,1100),(16,16,14,245)); im.paste(pan,(px,360),pan); d=ImageDraw.Draw(im)
        d.rectangle([px,360,px+6,1460],fill=OURO)
        d.text((px+50,390),'O BANCO',font=arch(96),fill=OURO)
        y=540
        for nm,vl,jg,tt in BANCO:
            if t>=tt:
                aa=ease((t-tt)/0.3); dx=(1-aa)*40
                d.text((px+50+dx,y),nm.upper(),font=arch(56,850,70),fill=PAPEL)
                fg=arch(50,700,80); d.text((px+W-120-50-L(d,vl,fg),y+4),vl,font=fg,fill=OURO)
                d.text((px+50+dx,y+70),jg,font=cour(26),fill=CINZA)
            y+=170
    # Hulk
    if T_HULK<=t<T_TOTAL:
        d=escurece(im,T_HULK,t)
        centro(d,480,'E O HULK?',arch(120),PAPEL)
        if t>=tw('Nem')-0.1:
            centro(d,640,'NEM APARECE ENTRE',arch(64,800,75),CINZA); centro(d,720,'AS 100 MAIS CARAS',arch(64,800,75),CINZA)
        if t>=tw('Cento')-0.1:
            cr=CRESTS['Hulk']; im.paste(cr,((W-cr.width)//2,860),cr); d=ImageDraw.Draw(im)
            v=int(HK['gols']*ease((t-tw('Cento')+0.1)/0.9)); centro(d,950,str(v),arch(260),OURO)
            centro(d,1230,'GOLS PELO GALO',arch(60,700,80),PAPEL)
    # total
    if T_TOTAL<=t<T_CTA:
        d=escurece(im,T_TOTAL,t)
        centro(d,560,'OS 11 TITULARES',arch(70,800,75),PAPEL)
        v='€'+mi(TOTAL*ease((t-T_TOTAL)/1.4)); centro(d,680,v,arch(230),OURO)
        centro(d,950,'MILHÕES DE EUROS',arch(64,700,80),PAPEL)
    # cta
    if t>=T_CTA:
        d=escurece(im,T_CTA,t,240)
        for i,l in enumerate(['QUEM VOCÊ','TIRAVA','DESSE TIME?']):
            fo=arch(120 if i==1 else 100); centro(d,640+i*130,l,fo,OURO if i==1 else PAPEL)
        if t>=tw('Comenta'):
            fo=arch(54,700,80); tx='COMENTA AÍ'; x=(W-L(d,tx,fo)-40)/2; d.rounded_rectangle([x-10,1080,x+L(d,tx,fo)+50,1170],radius=45,fill=OURO); d.text((x+20,1092),tx,font=fo,fill=PRETO)
        centro(d,1260,'GALOMETRICS.COM.BR',cour(30),CINZA)
    if t>=T_JOGO-0.2 and t<T_CTA: legenda(d,t)
    fo=arch(34,800,70); m1='@GALOMETRICS'; fo2=cour(26); m2='GALOMETRICS.COM.BR'
    w1=L(d,m1,fo); w2=L(d,m2,fo2); tot=w1+40+w2; x=(W-tot)/2; y=1770
    d.rounded_rectangle([x-26,y-14,x+tot+26,y+54],radius=30,fill=(0,0,0),outline=OURO,width=2)
    d.text((x,y-2),m1,font=fo,fill=OURO); d.text((x+w1+40,y+4),m2,font=fo2,fill=PAPEL)
    if QU: im.save(os.environ.get('QDIR','/tmp')+f'/q_{t:05.1f}.png'); continue
    pr.stdin.write(im.tobytes())
if not QU: pr.stdin.close(); pr.wait(); os.replace(OUT+'.tmp.mp4',OUT); print(OUT)

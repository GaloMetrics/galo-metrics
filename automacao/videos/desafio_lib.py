"""Peças comuns dos Reels dos Desafios do dia (fundo, títulos, cronômetro, rodapé, cartão final, som e gravação).
Visual da casa: fundo preto com campo discreto, títulos condensados, dourado, nada de azul."""
import os, re, json, math, subprocess, unicodedata
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F=R+'/automacao/fonts/'
W,H,FPS=1080,1920,30
OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(12,12,11); LINHA=(52,51,47); CARD=(28,27,24); TINTA=(14,14,13)
LARANJA=(214,90,40); VERDE=(62,140,72); AMARELO=(201,160,40); CINZAESC=(58,57,53)
DESAFIOS=['Mais ou menos','Galodle','Quem é?','Linha do tempo','Conexões','Impostor','Pela carreira','Escalação']

@lru_cache(maxsize=None)
def _arch(sz,w,wd):
    x=ImageFont.truetype(F+'archivo.ttf',sz); x.set_variation_by_axes([w,wd]); return x
def arch(sz,w=900,wd=62): return _arch(max(6,int(sz)),w,wd)
@lru_cache(maxsize=None)
def cour(sz): return ImageFont.truetype(F+'courier.ttf',int(sz))
def L(d,t,fo): return d.textlength(t,font=fo)
TIMER=5.0  # tempo para a galera chutar antes da resposta
def ease(t): t=max(0.,min(1.,t)); return 1-(1-t)**3
def eio(t): t=max(0.,min(1.,t)); return t*t*(3-2*t)
def back(t):
    t=max(0.,min(1.,t)); c=1.70158; return 1+(c+1)*(t-1)**3+c*(t-1)**2
def lerp(a,b,t): return a+(b-a)*t
def mix(c1,c2,t): return tuple(int(lerp(a,b,t)) for a,b in zip(c1,c2))
def fit(d,txt,w,sz,wt=900,wd=62):
    fo=arch(sz,wt,wd)
    while L(d,txt,fo)>w and fo.size>8: fo=arch(fo.size-2,wt,wd)
    return fo
def centro(d,txt,y,fo,cor,x=W/2): d.text((x-L(d,txt,fo)/2,y),txt,font=fo,fill=cor)

def slug(n): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',n.lower()).encode('ascii','ignore').decode()).strip('-')
def nomeV(n): return re.sub(r'\s*\(\d{4}(?:[–-]\d{2,4})?\)$','',n)
def site(nome):
    """Números do jogador como o site mostra (contagem aceita): jogos, gols, primeiro e último ano."""
    s=open(f'{R}/jogador/{slug(nomeV(nome))}/index.html',encoding='utf-8').read()
    m=re.search(r'fez ([\d.]+) jogos e ([\d.]+) gols pelo Galo, de (\d{4}) a (\d{4})',s) or re.search(r'fez ([\d.]+) jogos? e ([\d.]+) gols? pelo Galo, em (\d{4})()',s)
    j,g,a1,a2=int(m[1].replace('.','')),int(m[2].replace('.','')),int(m[3]),int(m[4] or m[3])
    return dict(nome=nomeV(nome),jogos=j,gols=g,a1=a1,a2=a2,periodo=f'{a1}–{a2}' if a1!=a2 else str(a1))
def N(n): return f'{n:,}'.replace(',','.')

CRD=R+'/escudos/galo/'
@lru_cache(maxsize=None)
def crest(ano,hh):
    esc=None
    for fn in sorted(os.listdir(CRD)):
        m=fn[:-5].split('-')
        if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
    cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); return cr.resize((int(cr.width*hh/cr.height),hh),Image.LANCZOS)
@lru_cache(maxsize=None)
def imagem(caminho,w,h):
    im=Image.open(R+'/'+caminho).convert('RGBA'); s=min(w/im.width,h/im.height)
    return im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)

def fundo():
    im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
    for i in range(10): d.rectangle([0,i*H/10,W,(i+1)*H/10],fill=(20,20,18) if i%2 else (16,16,15))
    m=70; c=(34,34,31); w=4
    d.rectangle([m,m,W-m,H-m],outline=c,width=w); d.line([m,H/2,W-m,H/2],fill=c,width=w)
    d.ellipse([W/2-190,H/2-190,W/2+190,H/2+190],outline=c,width=w)
    for y0,s in [(m,1),(H-m,-1)]:
        d.rectangle([W/2-330,min(y0,y0+s*300),W/2+330,max(y0,y0+s*300)],outline=c,width=w)
        d.rectangle([W/2-150,min(y0,y0+s*110),W/2+150,max(y0,y0+s*110)],outline=c,width=w)
    v=Image.radial_gradient('L').resize((int(W*1.6),int(H*1.6))).crop((int(W*.3),int(H*.3),int(W*1.3),int(H*1.3)))
    return Image.composite(Image.new('RGB',(W,H),(4,4,4)),im,v.point(lambda p:max(0,min(255,(p-90)*2))))
BASE=fundo(); LOGO=crest(9999,70)
@lru_cache(maxsize=None)
def glow(w,h,cor,a,r=40,blur=26):
    g=Image.new('RGBA',(w+120,h+120),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle([60,60,60+w,60+h],radius=r,fill=cor+(a,))
    return g.filter(ImageFilter.GaussianBlur(blur))

def titulo(im,txt,a,y=300,cor=PAPEL,sz=104):
    if a<=0: return
    d=ImageDraw.Draw(im); fo=fit(d,txt,W-120,sz,900,64)
    lay=Image.new('RGBA',(W,240),(0,0,0,0)); ld=ImageDraw.Draw(lay); x=(W-L(ld,txt,fo))/2
    ld.text((x,47),txt,font=fo,fill=(0,0,0,200)); ld.text((x,40),txt,font=fo,fill=cor+(255,))
    s=0.85+0.15*back(a)
    if s!=1: lay=lay.resize((int(W*s),int(240*s)),Image.LANCZOS)
    lay.putalpha(lay.getchannel('A').point(lambda v:int(v*min(1,a*1.5))))
    im.paste(lay,(int(W/2-lay.width/2),int(y-lay.height/2+40)),lay)

def pill(im,txt,x,y,a,cor=OURO,fg=TINTA,size=34,rot=0,escudo=True):
    """pílula com o escudo do Galo à esquerda (o escudo fica sempre visível, fora da área que o Instagram cobre)"""
    if a<=0: return
    fo=arch(size,900,72); tw=L(ImageDraw.Draw(im),txt,fo); ph=int(size*2.3); cr=crest(9999,int(ph*0.82)) if escudo else None
    ex=(cr.width+14) if cr else 0
    lay=Image.new('RGBA',(int(tw+60+ex),ph),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    ld.rounded_rectangle([0,0,lay.width-1,lay.height-1],radius=lay.height//2,fill=cor+(255,))
    if cr: lay.alpha_composite(cr,(26,int(ph/2-cr.height/2))); ld=ImageDraw.Draw(lay)
    ld.text((30+ex,lay.height/2-size*0.62),txt,font=fo,fill=fg)
    s=back(a); lay=lay.resize((max(1,int(lay.width*s)),max(1,int(lay.height*s))),Image.LANCZOS)
    if rot: lay=lay.rotate(rot,expand=True,resample=Image.BICUBIC)
    im.paste(lay,(int(x-lay.width/2),int(y-lay.height/2)),lay)

def barra(im,frac,y=440):
    d=ImageDraw.Draw(im); x0,x1=90,W-90
    d.rounded_rectangle([x0,y,x1,y+16],radius=8,fill=(40,39,36))
    if frac>0: d.rounded_rectangle([x0,y,x0+(x1-x0)*frac,y+16],radius=8,fill=OURO if frac>0.25 else LARANJA)

def rodape(im,y=1285):
    im.paste(LOGO,(int(W/2-LOGO.width/2),y),LOGO); d=ImageDraw.Draw(im)
    centro(d,'JOGUE TODO DIA NO SITE',y+85,arch(40,850,70),PAPEL); centro(d,'galometrics.com.br',y+143,cour(38),OURO)

def seta(d,cx,cy,s,cor):
    d.polygon([(cx-s,cy-s*0.3),(cx+s,cy-s*0.3),(cx,cy+s*0.7)],fill=cor)
def chute(im,y,t,ini,fim,l1='DÊ SEU CHUTE',l2='NOS COMENTÁRIOS'):
    """faixa "dê seu chute nos comentários" no lugar do rodapé, durante o cronômetro"""
    a=ease((t-ini)/0.3)*(1-eio((t-(fim-0.2))/0.2))
    if a<=0: return
    lay=Image.new('RGBA',(W,200),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    s1=l1; s2=l2; f1=arch(64,900,64); f2=arch(46,850,72)
    w=max(L(ld,s1,f1),L(ld,s2,f2))+120; x0=(W-w)/2
    ld.rounded_rectangle([x0,10,x0+w,190],radius=36,fill=OURO+(255,))
    centro(ld,s1,26,f1,TINTA); centro(ld,s2,104,f2,TINTA)
    pul=1+0.04*math.sin((t-ini)*7)
    seta(ld,x0+w-48,100,16,TINTA); seta(ld,x0+48,100,16,TINTA)
    lay=lay.resize((int(W*pul*(0.9+0.1*a)),int(200*pul*(0.9+0.1*a))),Image.LANCZOS)
    lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a)))
    im.paste(lay,(int(W/2-lay.width/2),int(y+80-lay.height/2)),lay)
def rodape_ou_chute(im,y,t,ini,fim,**kw):
    if ini<=t<fim: chute(im,y,t,ini,fim,**kw)
    else: rodape(im,y)

def cabeca(im,jogo,pergunta,t,sai=0,y=300):
    """pílula com o nome do desafio + pergunta"""
    a=min(1,t/0.3)*(1-sai)
    pill(im,'DESAFIO · '+jogo.upper(),W/2,y-95,a,cor=PAPEL,fg=TINTA,size=36)
    titulo(im,pergunta,min(1,t/0.35)*(1-sai),y=y)

def cta(im,t,dur,destaque=None,chamada=None):
    a=ease(t/0.4); out=eio((t-(dur-0.45))/0.45)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    cr=crest(9999,120); lay.alpha_composite(cr,(int(W/2-cr.width/2),165)); ld=ImageDraw.Draw(lay)
    l1,l2=chamada or ('QUANTAS VOCÊ','ACERTOU?')
    f1=fit(ld,l1,W-120,118,900,64); f2=fit(ld,l2,W-120,118,900,64)
    centro(ld,l1,300,f1,PAPEL); centro(ld,l2,430,f2,OURO)
    centro(ld,'Tem 8 desafios novos todo dia no site',610,arch(48,700,80),PAPEL)
    fj=arch(40,850,72); y=720; rows=[]; linha=[]
    for j in DESAFIOS:
        linha.append(j)
        if sum(L(ld,x,fj)+74 for x in linha)>W-140: rows.append(linha[:-1]); linha=[j]
    rows.append(linha); k=0
    for ri,row in enumerate(rows):
        tw=sum(L(ld,x,fj)+56 for x in row)+18*(len(row)-1); x=(W-tw)/2
        for j in row:
            aa=ease((t-0.15-0.06*k)/0.3); k+=1; w=L(ld,j,fj)+56
            if aa>0:
                yy=y+ri*100+(1-aa)*40; on=j==destaque
                ld.rounded_rectangle([x,yy,x+w,yy+76],radius=38,fill=(OURO if on else CARD)+(255,),outline=OURO+(255,),width=3)
                ld.text((x+28,yy+14),j,font=fj,fill=TINTA if on else PAPEL)
            x+=w+18
    ab=back((t-0.7)/0.35)
    if ab>0:
        s4='galometrics.com.br'; f4=arch(70,900,68); w4=L(ld,s4,f4)+90
        bt=Image.new('RGBA',(int(w4),130),(0,0,0,0)); bd=ImageDraw.Draw(bt); bd.rounded_rectangle([0,0,bt.width-1,129],radius=65,fill=OURO+(255,))
        bd.text((45,22),s4,font=f4,fill=TINTA); bt=bt.resize((max(1,int(bt.width*ab)),max(1,int(130*ab))),Image.LANCZOS)
        lay.paste(bt,(int(W/2-bt.width/2),int(1065-bt.height/2)),bt)
    centro(ld,'link na bio · menu Desafios',1160,cour(36),CINZA)
    lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a*(1-out)))); im.paste(lay,(0,0),lay)

def ticks(ev,ini,fim,passo=0.25):
    k=ini
    while k<fim-0.05: ev.append([k,'tick',0.55 if k<fim-1 else 0.8]); k+=passo
def revela_som(ev,t): ev.append([t,'carimbo',0.9]); ev.append([t+0.02,'brilho',0.6])
def cta_som(ev,t): ev.append([t,'whoosh',0.7]); ev.extend([[t+0.15+0.06*k,'pop',0.35] for k in range(8)]); ev.append([t+0.7,'impacto',0.7])

MARCA=crest(9999,96)
def marca(im):
    """o escudo do Galo vai na pílula do topo (abaixo da área que o Instagram cobre) e no cartão final; aqui não desenha mais nada"""
    return im
def grava(quadro,dur,ev,out):
    quadro0=quadro; quadro=lambda t: marca(quadro0(t).convert('RGBA'))
    """quadro(t)->Image RGB. QUADROS=1.5,4 exporta só esses instantes em PNG (out .png)."""
    qu=os.environ.get('QUADROS')
    if qu:
        for x in qu.split(','): quadro(float(x)).convert('RGB').save(out.replace('.png',f'-{x}.png').replace('.mp4',f'-{x}.png'))
        return
    evf=out+'.sfx.json'; wav=out+'.sfx.wav'; json.dump(ev,open(evf,'w'))
    subprocess.run(['python3',R+'/automacao/videos/sfx.py',evf,wav,str(dur)],check=True,stdout=subprocess.DEVNULL)
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,
         '-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{dur:.2f}','-movflags','+faststart',out]
    pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for f in range(int(dur*FPS)): pr.stdin.write(quadro(f/FPS).convert('RGB').tobytes())
    pr.stdin.close(); pr.wait(); os.remove(evf); os.remove(wav); print(out,f'{dur:.1f}s')

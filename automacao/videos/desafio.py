"""Reels dos Desafios do dia: um formato para cada joguinho do site + Linha do tempo.
Uso: python3 automacao/videos/desafio.py automacao/videos/desafios/<spec>.json saida.mp4
     QUADROS=2,6,9 python3 ... saida.png   (só exporta quadros para conferir)
O "Mais ou menos" (isso ou aquilo em 3 rodadas) fica em quiz.py.
Tipos (campo "jogo"): galodle, quem, carreira, placar, conexoes, impostor, escalacao, linha. Exemplos em automacao/videos/desafios/."""
import sys, json, math, re
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from desafio_lib import *

SPEC=json.load(open(sys.argv[1])); OUT=sys.argv[2]
CTA=3.6

def cartao_nome(im,cx,y,w,h,nome,sub,rev,acesso=True,cr=None):
    """cartão vertical com escudo; antes da revelação mostra '?'"""
    lay=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle([0,0,w-1,h-1],radius=36,fill=(OURO if rev>=1 else CARD)+(255,),outline=OURO+(255,),width=5)
    c=cr or crest(9999,int(h*0.42))
    if rev<1:
        c=c.copy(); c.putalpha(c.getchannel('A').point(lambda v:int(v*0.25)))
    lay.alpha_composite(c,(int(w/2-c.width/2),int(h*0.08)))
    if rev>=1:
        fo=fit(d,nome,w-50,86,900,64); centro(d,nome,h*0.6,fo,TINTA,x=w/2)
        if sub: centro(d,sub,h*0.6+fo.size+18,cour(32),(70,58,20),x=w/2)
    else:
        centro(d,'?',h*0.58,arch(150),OURO,x=w/2)
    s=1+0.05*math.sin(min(1,rev)*math.pi) if 0<rev<1.3 else 1
    if s!=1: lay=lay.resize((int(w*s),int(h*s)),Image.LANCZOS)
    if rev>=1:
        g=glow(w,h,OURO,120); im.paste(g,(int(cx-w/2-60),int(y-60)),g)
    im.paste(lay,(int(cx-lay.width/2),int(y-(lay.height-h)/2)),lay)

# ------------------------------------------------------------------ GALODLE
def galodle(S):
    alvo=S['resposta'].upper(); tent=[x.upper() for x in S['chutes']]+[alvo]; n=len(alvo)
    def cores(g):
        c=['x']*n; resto=[a for a,b in zip(alvo,g) if a!=b]
        for i,(a,b) in enumerate(zip(alvo,g)):
            if a==b: c[i]='v'
        for i,b in enumerate(g):
            if c[i]!='v' and b in resto: c[i]='a'; resto.remove(b)
        return c
    T0=0.6; RT=1.05; nch=len(S['chutes']); T_TIM=T0+nch*RT; T_REV=T_TIM+TIMER; T_CTA=T_REV+2.4; dur=T_CTA+CTA
    tile=min(118,int((W-140-(n-1)*14)/n)); gx=(W-(n*tile+(n-1)*14))/2; gy=480
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Galodle'); return im
        rodape_ou_chute(im,1420,t,T_TIM,T_REV); cabeca(im,'Galodle',S.get('pergunta','QUEM É O JOGADOR?'),t)
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410)
        d=ImageDraw.Draw(im)
        for r in range(6):
            for i in range(n):
                x=gx+i*(tile+14); y=gy+r*(tile+14); fill=(10,10,10); txt=''; out=LINHA
                if r<len(tent):
                    ini=T0+r*RT if r<nch else T_REV; g=tent[r]
                    if t>=ini+0.05*i: txt=g[i]; out=CINZA
                    flip=(t-(ini+0.45+0.08*i))/0.18
                    if flip>0:
                        cc=cores(g)[i]; fill={'v':VERDE,'a':AMARELO,'x':CINZAESC}[cc]; out=fill
                    if r==nch and t<T_REV: txt='?'; out=OURO if t>=T_TIM-0.2 else LINHA
                    if r==nch and T_TIM-0.2<=t<T_REV: fill=CARD
                    sh=abs(math.cos(min(1,max(0,flip))*math.pi)) if 0<flip<1 else 1
                    hh=tile*sh
                else: hh=tile
                d.rounded_rectangle([x,y+(tile-hh)/2,x+tile,y+(tile+hh)/2],radius=12,fill=fill,outline=out,width=4)
                if txt and hh>tile*0.5: fo=arch(int(tile*0.62),900,70); centro(d,txt,y+tile*0.12,fo,PAPEL if txt!='?' else OURO,x=x+tile/2)
        if t>=T_REV:
            a=ease((t-T_REV-0.6)/0.4); nm=S.get('nome_exibido',alvo.title())
            if a>0: centro(d,nm.upper(),gy+6*(tile+14)+10-(1-a)*20,arch(64,900,64),OURO)
        return im
    ev=[[0,'whoosh',0.7]]
    for r in range(nch): ev+= [[T0+r*RT+0.05*i,'tick',0.4] for i in range(n)]+[[T0+r*RT+0.45,'pop',0.4]]
    ticks(ev,T_TIM,T_REV); revela_som(ev,T_REV+0.45); cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ QUEM É? e CARREIRA (pistas)
BIOS=None
def bio(nome):
    global BIOS
    if BIOS is None: BIOS=json.load(open(R+'/data/galo.json'))['bios']['jogadores']
    return BIOS.get(nome) or {}
CLUBE_NOME={'América-MG':'América Mineiro','Internacional-SP':'Inter de Limeira','Athlético-PR':'Athletico','Atlético-PR':'Athletico','Vasco da Gama-RJ':'Vasco',
 'América-RJ':'America-RJ','América-SP':'América de Rio Preto','Botafogo-SP':'Botafogo-SP','Atlético-GO':'Atlético Goianiense','Paraná-PR':'Paraná Clube','Internacional-RS':'Internacional'}
FAMOSOS={'Flamengo','Fluminense','Vasco','Botafogo','Corinthians','Palmeiras','São Paulo','Santos','Grêmio','Internacional','Bahia','Vitória','Sport','Athletico','Coritiba','Goiás',
 'Barcelona','Real Madrid','Milan','Inter de Milão','Juventus','Porto','Benfica','Paris Saint-Germain','PSV Eindhoven','Zenit','Shanghai SIPG','Boca Juniors','River Plate','Real Betis','Roma','Lazio'}
def clube(c): return CLUBE_NOME.get(c) or re.sub(r'-([A-Z]{2,3})$','',c)
def resolve(nome,v):
    """pistas automáticas da ficha (data/galo.json bios): @posicao @naturalidade @base @clubes @titulos @gols @jogos"""
    if not isinstance(v,str) or not v.startswith('@'): return v
    b=bio(nome); P=site(nome)
    if v=='@posicao': return b.get('posicao','')
    if v=='@naturalidade': return re.sub(r' - ([A-Z]{2,3})$',r' (\1)',b.get('naturalidade',''))
    if v=='@base': bs=[clube(c) for c in b.get('base',[]) if c!='ATLÉTICO']; return bs[-1] if bs else 'Galo'
    if v=='@clubes':
        out=[]
        for c in b.get('clubes',[]):
            c2=clube(c)
            if c=='ATLÉTICO' or c.startswith('Cruzeiro') or c2 in out or c in b.get('base',[]): continue
            out.append(c2)
        fam=[c for c in out if c in FAMOSOS]; out=(fam+[c for c in out if c not in fam])[:3]
        return ', '.join(out[:-1])+' e '+out[-1] if len(out)>1 else ''.join(out)
    if v=='@titulos': return f"{sum(len(re.findall(r'\d{4}',t)) for t in b.get('titulos',[]))} títulos"
    if v=='@gols': return N(P['gols'])
    if v=='@jogos': return N(P['jogos'])
    return v
def pistas(S,jogo,grafico=False):
    P=site(S['jogador']); pis=[(r,resolve(S['jogador'],v)) for r,v in S['pistas']]
    for r,v in pis: print(f'  pista {r}: {v}'); T0=0.6; PT=0.75 if not grafico else 0.7
    T_TIM=T0+len(pis)*PT+(1.0 if grafico else 0); T_REV=T_TIM+TIMER; T_CTA=T_REV+2.6; dur=T_CTA+CTA
    serie=S.get('serie') or {}
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,jogo); return im
        rodape_ou_chute(im,1560 if grafico else 1500,t,T_TIM,T_REV); cabeca(im,jogo,S.get('pergunta','QUEM É?'),t)
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410)
        d=ImageDraw.Draw(im); y=480
        if grafico:  # barras de gols por temporada
            ks=list(serie); mx=max(serie.values()) or 1; bw=min(110,int((W-220)/len(ks))-16); x0=(W-len(ks)*(bw+16)+16)/2; base_y=y+330
            d.text((110,y),S.get('rotulo_serie','GOLS POR TEMPORADA'),font=arch(34,850,72),fill=CINZA)
            for i,k in enumerate(ks):
                a=ease((t-T0-0.12*i)/0.5); hh=250*serie[k]/mx*a; x=x0+i*(bw+16)
                d.rounded_rectangle([x,base_y-max(6,hh),x+bw,base_y],radius=8,fill=OURO)
                if a>0.9: centro(d,str(serie[k]),base_y-hh-50,arch(40),PAPEL,x=x+bw/2)
                centro(d,"'"+str(k)[2:],base_y+12,cour(30),CINZA,x=x+bw/2)
            y=base_y+80; t0p=T0+1.0
        else: t0p=T0
        for i,(rot,val) in enumerate(pis):
            a=ease((t-t0p-PT*i)/0.35)
            if a<=0: continue
            yy=y+i*118+(1-a)*30
            lay=Image.new('RGBA',(W-180,100),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.rounded_rectangle([0,0,lay.width-1,99],radius=24,fill=CARD+(255,),outline=LINHA+(255,),width=3)
            ld.text((30,30),rot.upper(),font=arch(32,850,72),fill=CINZA)
            fv=fit(ld,val,lay.width-360,50,900,66); ld.text((lay.width-30-L(ld,val,fv),50-fv.size*0.62),val,font=fv,fill=OURO)
            lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a))); im.paste(lay,(90,int(yy)),lay)
        if t>=T_REV:
            a=back((t-T_REV)/0.4); h=260; w=760; yc=y+len(pis)*118+30+h/2
            lay=Image.new('RGBA',(w,h),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.rounded_rectangle([0,0,w-1,h-1],radius=36,fill=OURO+(255,))
            cr=crest(9999,180); lay.alpha_composite(cr,(40,int(h/2-90)))
            fo=fit(ld,P['nome'],w-300,96,900,62); ld.text((250,h/2-fo.size*0.9),P['nome'],font=fo,fill=TINTA)
            ld.text((252,h/2+20),P['periodo'],font=cour(36),fill=(70,58,20))
            lay=lay.resize((max(1,int(w*a)),max(1,int(h*a))),Image.LANCZOS); g=glow(w,h,OURO,int(140*min(1,a)))
            im.paste(g,(int(W/2-w/2-60),int(yc-h/2-60)),g); im.paste(lay,(int(W/2-lay.width/2),int(yc-lay.height/2)),lay)
        return im
    ev=[[0,'whoosh',0.7]]+[[T0+(1.0 if grafico else 0)+PT*i,'pop',0.5] for i in range(len(pis))]
    ticks(ev,T_TIM,T_REV); revela_som(ev,T_REV); cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ PLACAR DO DIA
def placar(S):
    T0=0.6; T_TIM=T0+1.6; T_REV=T_TIM+TIMER; T_CTA=T_REV+3.0; dur=T_CTA+CTA
    m,v=S['mandante'],S['visitante']; gm,gv=S['placar']
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Placar do dia'); return im
        rodape_ou_chute(im,1500,t,T_TIM,T_REV); cabeca(im,'Placar do dia',S.get('pergunta','QUAL FOI O PLACAR?'),t)
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410)
        d=ImageDraw.Draw(im)
        a=ease((t-T0)/0.4)
        for i,l in enumerate(S['contexto']):
            aa=ease((t-T0-0.25*i)/0.35)
            if aa>0: centro(d,l,500+i*58+(1-aa)*20,arch(44,700,80) if i else arch(46,850,72),OURO if i==0 else PAPEL)
        y=740; bh=380
        if a>0:
            d.rounded_rectangle([90,y,W-90,y+bh],radius=40,fill=CARD,outline=OURO,width=5)
            for k,(nm,gl) in enumerate([(m,gm),(v,gv)]):
                cx=90+(W-180)*(0.22 if k==0 else 0.78)
                cr=crest(9999,150) if nm=='Galo' else imagem(S['escudos'][nm],150,150)
                im.paste(cr,(int(cx-cr.width/2),int(y+125-cr.height/2)),cr); d=ImageDraw.Draw(im)
                centro(d,nm.upper(),y+225,fit(d,nm.upper(),300,48,900,66),PAPEL,x=cx)
                rv=ease((t-T_REV-0.15*k)/0.3)
                txt=str(gl) if rv>0 else '?'; fo=arch(170,900,60)
                centro(d,txt,y+60+(1-rv)*0,fo,OURO if txt!='?' else (120,100,40),x=W/2+(-95 if k==0 else 95))
            centro(d,'x',y+120,arch(70),CINZA)
        if t>=T_REV+0.6:
            for i,l in enumerate(S.get('gols',[])):
                aa=ease((t-T_REV-0.6-0.25*i)/0.3)
                if aa>0: centro(d,l,y+bh+40+i*56,arch(42,700,80),PAPEL)
        return im
    ev=[[0,'whoosh',0.7],[T0,'pop',0.5]]; ticks(ev,T_TIM,T_REV); revela_som(ev,T_REV); ev.append([T_REV+0.6,'pop',0.4]); cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ CONEXÕES (um grupo por vez: os 4 já juntos, a galera adivinha o que têm em comum)
def conexoes(S):
    G=S['grupos']; cores=[OURO,LARANJA,VERDE,(214,210,200)]
    T0=0.5; TM=S.get('timer',4.5); RD=0.6+TM+1.3; ini=[T0+k*RD for k in range(len(G))]
    T_CTA=T0+len(G)*RD+0.4; dur=T_CTA+CTA
    cw,ch,gap=220,122,12; gx=(W-(4*cw+3*gap))/2; gy=500; BH=ch+100
    def fases(k): a=ini[k]; return a, a+0.6, a+0.6+TM   # entra, começa cronômetro, revela
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Conexões'); return im
        k=min(len(G)-1,max(i for i in range(len(G)) if ini[i]<=t) if t>=ini[0] else 0)
        e,tt,rv=fases(k)
        rodape_ou_chute(im,1480,t,tt,rv); cabeca(im,'Conexões',S.get('pergunta','O QUE ELES TÊM EM COMUM?'),t)
        barra(im,1 if t<tt else max(0,1-(t-tt)/TM) if t<rv else 0,410)
        d=ImageDraw.Draw(im)
        for g in range(k+1):
            ge,gt,gr=fases(g); a=ease((t-ge)/0.4); y=gy+g*BH+(1-a)*60
            if a<=0: continue
            r=ease((t-gr)/0.35); cor=cores[g]
            # faixa do tema
            if r>0:
                tx=G[g]['tema'].upper(); fo=fit(d,tx,W-2*gx-40,40,900,68)
                d.rounded_rectangle([gx,y,W-gx,y+62],radius=16,fill=cor); centro(d,tx,y+31-fo.size*0.62,fo,TINTA)
            else:
                d.rounded_rectangle([gx,y,W-gx,y+62],radius=16,fill=CARD,outline=LINHA,width=3)
                centro(d,f'GRUPO {g+1} · ?',y+10,arch(40,900,68),OURO)
            for j,n in enumerate(G[g]['nomes']):
                aa=ease((t-ge-0.07*j)/0.3); x=gx+j*(cw+gap); yy=y+74+(1-aa)*30
                if aa<=0: continue
                d.rounded_rectangle([x,yy,x+cw,yy+ch],radius=16,fill=mix(CARD,cor,0.25*r),outline=cor if r>0 else OURO,width=4)
                fo=fit(d,n,cw-22,46,850,62); centro(d,n,yy+ch/2-fo.size*0.62,fo,PAPEL,x=x+cw/2)
        return im
    ev=[]
    for k in range(len(G)):
        e,tt,rv=fases(k); ev+=[[e,'whoosh',0.6]]+[[e+0.07*j,'pop',0.35] for j in range(4)]; ticks(ev,tt,rv); revela_som(ev,rv)
    cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ IMPOSTOR
def impostor(S):
    it=[(n,site(n)[S.get('campo','gols')]) for n in S['nomes']]; corte=S['corte']
    T0=0.7; T_TIM=T0+1.3; T_REV=T_TIM+TIMER; T_CTA=T_REV+3.2; dur=T_CTA+CTA
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Impostor'); return im
        rodape_ou_chute(im,1500,t,T_TIM,T_REV); cabeca(im,'Impostor',S['pergunta'],t)
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410); d=ImageDraw.Draw(im)
        a0=ease((t-T0)/0.3)
        if a0>0: centro(d,S['sub'],470,arch(40,700,80),CINZA)
        cw,ch=440,140; gx=(W-2*cw-30)/2
        for k,(n,v) in enumerate(it):
            a=ease((t-T0-0.06*k)/0.3)
            if a<=0: continue
            x=gx+(k%2)*(cw+30); y=560+(k//2)*(ch+18)+(1-a)*30
            rv=ease((t-T_REV-0.12*k)/0.25); imp=v<corte
            fill=CARD if rv<=0 else (mix(CARD,LARANJA,rv) if imp else CARD)
            out=LINHA if rv<=0 else (LARANJA if imp else OURO)
            d.rounded_rectangle([x,y,x+cw,y+ch],radius=22,fill=fill,outline=out,width=4)
            fo=fit(d,n,cw-150,48,880,64); d.text((x+26,y+ch/2-fo.size*0.65),n,font=fo,fill=PAPEL)
            vt=f"{v}" if rv>0 else '?'
            fv=arch(54,900,64); d.text((x+cw-26-L(d,vt,fv),y+ch/2-34),vt,font=fv,fill=(TINTA if imp else OURO) if rv>0 else OURO)
            if rv>0 and imp: d.text((x+26,y+ch-38),'IMPOSTOR',font=arch(26,900,80),fill=TINTA)
        return im
    ev=[[0,'whoosh',0.7]]+[[T0+0.06*k,'tick',0.3] for k in range(len(it))]; ticks(ev,T_TIM,T_REV)
    for k,(n,v) in enumerate(it): ev.append([T_REV+0.12*k,'carimbo' if v<corte else 'pop',0.7 if v<corte else 0.35])
    ev.append([T_REV+0.12*len(it),'brilho',0.6]); cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ ESCALAÇÃO
def escalacao(S):
    jog=S['jogadores']  # [nome, x 0..1, y 0..1 (0 = ataque)]
    T0=0.6; T_TIM=T0+1.4; T_REV=T_TIM+TIMER; ST=0.22; T_CTA=T_REV+len(jog)*ST+2.2; dur=T_CTA+CTA
    top,bot=640,1380; fx0,fx1=110,W-110
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Escalação'); return im
        cabeca(im,'Escalação',S.get('pergunta','COMPLETE A ESCALAÇÃO'),t)
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410); chute(im,1440,t,T_TIM,T_REV) if T_TIM<=t<T_REV else None; d=ImageDraw.Draw(im)
        for i,l in enumerate(S['contexto']):
            aa=ease((t-T0-0.2*i)/0.3)
            if aa>0: centro(d,l,470+i*54,arch(42 if i==0 else 38,850 if i==0 else 700,72 if i==0 else 80),OURO if i==0 else PAPEL)
        a=ease((t-T0)/0.4)
        if a>0:
            d.rounded_rectangle([fx0,top-30,fx1,bot+30],radius=30,fill=(18,24,18),outline=(46,60,46),width=4)
            d.line([fx0,top-30+40,fx1,top-30+40],fill=(46,60,46),width=3)
            d.rectangle([W/2-200,bot+30-150,W/2+200,bot+30],outline=(46,60,46),width=3)
        for k,(n,x,y) in enumerate(jog):
            aa=ease((t-T0-0.05*k)/0.3)
            if aa<=0: continue
            cx=lerp(fx0+70,fx1-70,x); cy=lerp(top+40,bot-60,y)
            rv=ease((t-T_REV-ST*k)/0.25)
            r=34; d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=OURO if rv>0 else CARD,outline=OURO,width=4)
            if rv>0: im.paste(crest(9999,40),(int(cx-14),int(cy-20)),crest(9999,40)); d=ImageDraw.Draw(im)
            else: centro(d,'?',cy-28,arch(44),OURO,x=cx)
            if rv>0:
                fo=fit(d,n,250,38,880,64); tw=L(d,n,fo)
                d.rounded_rectangle([cx-tw/2-14,cy+r+8,cx+tw/2+14,cy+r+8+fo.size+16],radius=12,fill=(8,8,8))
                centro(d,n,cy+r+12,fo,PAPEL,x=cx)
        if t>=T_REV+len(jog)*ST and S.get('tecnico'):
            aa=ease((t-T_REV-len(jog)*ST)/0.3); centro(d,'Técnico: '+S['tecnico'],bot+60+(1-aa)*20,arch(40,850,72),OURO)
        return im
    ev=[[0,'whoosh',0.7]]+[[T0+0.05*k,'tick',0.3] for k in range(len(jog))]; ticks(ev,T_TIM,T_REV)
    ev+= [[T_REV+ST*k,'pop',0.45] for k in range(len(jog))]; ev.append([T_REV+len(jog)*ST,'brilho',0.6]); cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ LINHA DO TEMPO (1908 até hoje, uma carta por vez: onde ela entra?)
def linha(S):
    base=[dict(x,fixo=True) for x in S.get('ancoras',[{"titulo":"Fundação do Galo","ano":1908},{"titulo":"Hoje","ano":2027}])]
    cartas=S['cartas']; TM=S.get('timer',TIMER); RD=0.7+TM+1.6
    ini=[0.5+k*RD for k in range(len(cartas))]; T_CTA=0.5+len(cartas)*RD+0.3; dur=T_CTA+CTA
    RH,SH,Y0=104,50,770
    def lay(itens,slots):
        ys=[]; y=Y0
        for i,it in enumerate(itens):
            if slots and i>0: y+=SH+8
            ys.append(y); y+=RH+8
        return ys
    def card(im,c,x,y,w,h,a=1):
        l=Image.new('RGBA',(w,h),(0,0,0,0)); ld=ImageDraw.Draw(l)
        ld.rounded_rectangle([0,0,w-1,h-1],radius=22,fill=(16,16,15,255),outline=PAPEL+(255,),width=4)
        img=imagem(c['imagem'],int(h*0.8),int(h*0.8)) if c.get('imagem') else crest(9999,int(h*0.62))
        l.alpha_composite(img,(26,int(h/2-img.height/2)))
        tx0=50+img.width; centro(ld,c.get('rotulo','').upper(),18,cour(26),CINZA,x=(tx0+w)/2)
        fo=fit(ld,c['titulo'],w-tx0-30,50,880,62); centro(ld,c['titulo'],62,fo,PAPEL,x=(tx0+w)/2)
        if c.get('sub'): centro(ld,c['sub'],62+fo.size+10,arch(30,600,80),CINZA,x=(tx0+w)/2)
        l.putalpha(l.getchannel('A').point(lambda v:int(v*a))); im.paste(l,(int(x),int(y)),l)
    def linha_item(d,it,y,novo=0):
        x0,x1=90,W-90
        d.rounded_rectangle([x0,y,x1,y+RH],radius=10,fill=(22,22,20))
        d.rectangle([x0,y,x0+8,y+RH],fill=OURO if not it.get('fixo') else PAPEL)
        d.text((x0+34,y+RH/2-38),str(it['ano']),font=arch(64,900,64),fill=OURO if novo else PAPEL)
        fo=fit(d,it['titulo'],x1-x0-260,46,750,78); d.text((x0+220,y+RH/2-fo.size*0.6),it['titulo'],font=fo,fill=PAPEL)
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,None,S.get('chamada',('ACERTOU','A ORDEM?'))); return im
        k=max([i for i in range(len(cartas)) if ini[i]<=t] or [0]); c=cartas[k]
        e=ini[k]; tt=e+0.7; rv=tt+TM; m=eio((t-rv)/0.7)
        rodape_ou_chute(im,1600,t,tt,rv)
        pill(im,'DESAFIO · LINHA DO TEMPO',W/2,205,min(1,t/0.3),cor=PAPEL,fg=TINTA,size=30)
        titulo(im,S.get('pergunta','ONDE ELE ENTRA?'),min(1,t/0.35),y=300,sz=96)
        d=ImageDraw.Draw(im); centro(d,f'Carta {k+1} de {len(cartas)}  ·  1908 a 2027',398,arch(36,700,80),CINZA)
        barra(im,1 if t<tt else max(0,1-(t-tt)/TM) if t<rv else 0,450)
        antes=sorted(base+cartas[:k],key=lambda x:x['ano']); depois=sorted(antes+[c],key=lambda x:x['ano'])
        ya=lay(antes,t>=tt and t<rv); yd=lay(depois,False); sl=ease((t-tt)/0.3)*(1-ease((t-rv)/0.2))
        ya_slots=lay(antes,True); ya0=lay(antes,False)
        d=ImageDraw.Draw(im)
        for i,it in enumerate(antes):
            y_a=lerp(ya0[i],ya_slots[i],sl) if t<rv else ya0[i]
            y=lerp(y_a,yd[depois.index(it)],m); linha_item(d,it,y)
        if sl>0 and t<rv+0.2:
            for i in range(1,len(antes)):
                y=lerp(ya0[i],ya_slots[i],sl)-SH-8
                dd=Image.new('RGBA',(W-180,SH),(0,0,0,0)); dl=ImageDraw.Draw(dd)
                for xx in range(0,W-180,24): dl.line([xx,0,xx+12,0],fill=OURO+(int(200*sl),),width=2); dl.line([xx,SH-2,xx+12,SH-2],fill=OURO+(int(200*sl),),width=2)
                centro(dl,'AQUI?',SH/2-17,cour(30),OURO,x=(W-180)/2); im.paste(dd,(90,int(y)),dd); d=ImageDraw.Draw(im)
        # carta da vez
        a=ease((t-e)/0.4)
        if m<=0: card(im,c,90,520+(1-a)*40,W-180,200,a)
        else:
            yt=yd[depois.index(c)]
            if m<1: card(im,c,90,lerp(520,yt,m),W-180,int(lerp(200,RH,m)),1-m*0.6)
            d=ImageDraw.Draw(im)
            if m>0.6: linha_item(d,c,yt,novo=1)
            if m>=1:
                ok=ease((t-rv-0.7)/0.3); centro(d,'✓ '+str(c['ano']) if False else str(c['ano']),520+60-(1-ok)*20,arch(120,900,60),OURO) if ok>0 else None
                if ok>0 and c.get('fato'): centro(d,c['fato'],520+60+130,fit(d,c['fato'],W-180,40,700,80),PAPEL)
        return im
    ev=[]
    for k in range(len(cartas)):
        e=ini[k]; tt=e+0.7; rv=tt+TM; ev+=[[e,'whoosh',0.6],[e+0.3,'pop',0.4]]; ticks(ev,tt,rv); ev+=[[rv,'whoosh',0.5],[rv+0.7,'carimbo',0.8],[rv+0.72,'brilho',0.5]]
    cta_som(ev,T_CTA)
    return q,dur,ev

J=SPEC['jogo']
if J=='galodle': q,dur,ev=galodle(SPEC)
elif J=='quem': q,dur,ev=pistas(SPEC,'Quem é?')
elif J=='carreira': q,dur,ev=pistas(SPEC,'Pela carreira',grafico=True)
elif J=='placar': q,dur,ev=placar(SPEC)
elif J=='conexoes': q,dur,ev=conexoes(SPEC)
elif J=='impostor': q,dur,ev=impostor(SPEC)
elif J=='escalacao': q,dur,ev=escalacao(SPEC)
elif J=='linha': q,dur,ev=linha(SPEC)
grava(q,dur,ev,OUT)

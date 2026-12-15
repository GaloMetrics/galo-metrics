"""Reels dos Desafios do dia: um formato para cada joguinho do site + Linha do tempo.
Uso: python3 automacao/videos/desafio.py automacao/videos/desafios/<spec>.json saida.mp4
     QUADROS=2,6,9 python3 ... saida.png   (só exporta quadros para conferir)
O "Mais ou menos" (isso ou aquilo em 3 rodadas) fica em quiz.py.
Tipos (campo "jogo"): galodle, quem, carreira, placar, conexoes, impostor, escalacao, linha. Exemplos em automacao/videos/desafios/."""
import sys, json, math
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from desafio_lib import *

SPEC=json.load(open(sys.argv[1])); OUT=sys.argv[2]
CTA=3.6; TIMER=3.0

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
        rodape(im,1420); cabeca(im,'Galodle',S.get('pergunta','QUEM É O JOGADOR?'),t)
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
def pistas(S,jogo,grafico=False):
    P=site(S['jogador']); pis=S['pistas']; T0=0.6; PT=0.75 if not grafico else 0.7
    T_TIM=T0+len(pis)*PT+(1.0 if grafico else 0); T_REV=T_TIM+TIMER; T_CTA=T_REV+2.6; dur=T_CTA+CTA
    serie=S.get('serie') or {}
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,jogo); return im
        rodape(im,1560 if grafico else 1500); cabeca(im,jogo,S.get('pergunta','QUEM É?'),t)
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
        rodape(im,1500); cabeca(im,'Placar do dia',S.get('pergunta','QUAL FOI O PLACAR?'),t)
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
                if nm=='Galo': cr=crest(9999,150); im.paste(cr,(int(cx-cr.width/2),y+50),cr); d=ImageDraw.Draw(im)
                else: d.rounded_rectangle([cx-75,y+50,cx+75,y+200],radius=75,fill=(10,10,10),outline=LINHA,width=3); centro(d,nm[0],y+70,arch(90),CINZA,x=cx)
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

# ------------------------------------------------------------------ CONEXÕES
def conexoes(S):
    G=S['grupos']; cores=[OURO,LARANJA,VERDE,(214,210,200)]
    nomes=[(gi,n) for gi,g in enumerate(G) for n in g['nomes']]
    ordem=S.get('ordem') or [5,12,0,9,14,3,7,10,1,15,6,11,4,8,13,2]
    emb=[nomes[i] for i in ordem]
    T0=0.6; T_TIM=T0+1.2; T_REV=T_TIM+TIMER+1.0; GT=1.0; T_CTA=T_REV+len(G)*GT+1.8; dur=T_CTA+CTA
    cw,ch,gap=215,120,14; gx=(W-(4*cw+3*gap))/2; gy=520
    def pos_emb(k): return gx+(k%4)*(cw+gap), gy+(k//4)*(ch+gap)
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Conexões'); return im
        rodape(im,1340); cabeca(im,'Conexões',S.get('pergunta','O QUE ELES TÊM EM COMUM?'),t)
        d=ImageDraw.Draw(im)
        if t<T_REV: barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/(TIMER+1.0)),410)
        else: centro(d,'4 grupos de 4',405,arch(40,700,80),CINZA)
        feitos=int((t-T_REV)//GT)+1 if t>=T_REV else 0
        # linhas já resolvidas ficam no topo; o resto reorganiza embaixo
        rest=[x for x in emb if x[0]>=feitos]
        for gi in range(min(feitos,len(G))):
            a=ease((t-T_REV-gi*GT)/0.45); y=gy+gi*(ch+gap)
            if a>=0.99:
                d.rounded_rectangle([gx,y,W-gx,y+ch],radius=18,fill=cores[gi])
                fo=fit(d,G[gi]['tema'].upper(),W-2*gx-40,40,900,68); centro(d,G[gi]['tema'].upper(),y+16,fo,TINTA)
                tx=' · '.join(G[gi]['nomes']); f2=fit(d,tx,W-2*gx-40,32,700,72); centro(d,tx,y+70,f2,TINTA)
            else:
                for j,n in enumerate(G[gi]['nomes']):
                    k0=emb.index((gi,n)); x0,y0=pos_emb(k0) if gi==0 else pos_emb(k0)
                    x1,y1=gx+j*(cw+gap),y; x=lerp(x0,x1,a); yy=lerp(y0,y1,a)
                    d.rounded_rectangle([x,yy,x+cw,yy+ch],radius=18,fill=mix(CARD,cores[gi],a),outline=cores[gi],width=4)
                    fo=fit(d,n,cw-24,40,850,62); centro(d,n,yy+ch/2-fo.size*0.62,fo,mix(PAPEL,TINTA,a),x=x+cw/2)
        for k,(gi,n) in enumerate(rest):
            if gi<feitos: continue
            kk=k+4*feitos if t>=T_REV else emb.index((gi,n))
            x,y=pos_emb(kk); a=ease((t-T0-0.04*emb.index((gi,n)))/0.35)
            if a<=0: continue
            y+= (1-a)*40
            d.rounded_rectangle([x,y,x+cw,y+ch],radius=18,fill=CARD,outline=LINHA,width=3)
            fo=fit(d,n,cw-24,40,850,62); centro(d,n,y+ch/2-fo.size*0.62,fo,PAPEL,x=x+cw/2)
        return im
    ev=[[0,'whoosh',0.7]]+[[T0+0.04*k,'tick',0.3] for k in range(16)]; ticks(ev,T_TIM,T_REV,0.33)
    for gi in range(len(G)): ev+= [[T_REV+gi*GT,'whoosh',0.4],[T_REV+gi*GT+0.45,'carimbo',0.7]]
    ev.append([T_REV+len(G)*GT-0.5,'brilho',0.6]); cta_som(ev,T_CTA)
    return q,dur,ev

# ------------------------------------------------------------------ IMPOSTOR
def impostor(S):
    it=[(n,site(n)[S.get('campo','gols')]) for n in S['nomes']]; corte=S['corte']
    T0=0.7; T_TIM=T0+1.3; T_REV=T_TIM+TIMER; T_CTA=T_REV+3.2; dur=T_CTA+CTA
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Impostor'); return im
        rodape(im,1500); cabeca(im,'Impostor',S['pergunta'],t)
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
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410); d=ImageDraw.Draw(im)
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

# ------------------------------------------------------------------ LINHA DO TEMPO (o que veio primeiro?)
def linha(S):
    it=S['itens']  # {nome, ano, rotulo, imagem opcional}
    ordem=sorted(range(len(it)),key=lambda i:it[i]['ano']); n=len(it)
    T0=0.6; T_TIM=T0+0.4*n+0.4; T_REV=T_TIM+TIMER+0.5; MV=0.9; T_CTA=T_REV+MV+0.6*n+1.6; dur=T_CTA+CTA
    cw,ch=440,300; gx=(W-2*cw-30)/2; gy=520
    def p_emb(k): return gx+(k%2)*(cw+30), gy+(k//2)*(ch+30)
    lh=150; ly0=520
    def p_lin(r): return 250, ly0+r*(lh+28)
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,None,S.get('chamada')); return im
        rodape(im,1500); cabeca(im,'Linha do tempo',S.get('pergunta','O QUE VEIO PRIMEIRO?'),t)
        d=ImageDraw.Draw(im)
        if t<T_REV: barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/(TIMER+0.5)),410)
        else: centro(d,S.get('sub','do mais antigo para o mais recente'),405,arch(38,700,80),CINZA)
        m=ease((t-T_REV)/MV)
        if m>0:
            d.line([170,ly0+20,170,ly0+n*(lh+28)-40],fill=OURO,width=6)
        for k,i in enumerate(range(n)):
            x0,y0=p_emb(k); r=ordem.index(i); x1,y1=p_lin(r)
            a=ease((t-T0-0.4*k)/0.35)
            if a<=0: continue
            w=lerp(cw,W-340,m); h=lerp(ch,lh,m); x=lerp(x0,x1,m); y=lerp(y0,y1,m)+(1-a)*40
            lay=Image.new('RGBA',(int(w),int(h)),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.rounded_rectangle([0,0,int(w)-1,int(h)-1],radius=26,fill=CARD+(255,),outline=(OURO if m>0.9 else LINHA)+(255,),width=4)
            ih=int(h*0.55) if m<0.5 else int(h*0.75)
            img=imagem(it[i]['imagem'],int(w*0.5),ih) if it[i].get('imagem') else crest(9999,ih)
            if m<0.5:
                lay.alpha_composite(img,(int(w/2-img.width/2),int(h*0.08)))
                fo=fit(ld,it[i]['nome'],w-40,48,880,64); centro(ld,it[i]['nome'],h*0.66,fo,PAPEL,x=w/2)
                centro(ld,it[i].get('rotulo',''),h*0.66+fo.size+8,cour(28),CINZA,x=w/2)
            else:
                lay.alpha_composite(img,(24,int(h/2-img.height/2)))
                fo=fit(ld,it[i]['nome'],w-330,52,880,64); ld.text((40+img.width,h/2-fo.size*0.95),it[i]['nome'],font=fo,fill=PAPEL)
                ld.text((42+img.width,h/2+12),it[i].get('rotulo',''),font=cour(28),fill=CINZA)
                ya=ease((t-T_REV-MV-0.6*r)/0.3)
                if ya>0:
                    ft=arch(64,900,64); s=str(it[i]['ano']); ld.text((w-30-L(ld,s,ft),h/2-42),s,font=ft,fill=OURO)
            im.paste(lay,(int(x),int(y)),lay)
            if m>0.9:
                ya=ease((t-T_REV-MV-0.6*r)/0.3); d=ImageDraw.Draw(im)
                d.ellipse([170-18,y+h/2-18,170+18,y+h/2+18],fill=OURO if ya>0 else CARD,outline=OURO,width=4)
        return im
    ev=[[0,'whoosh',0.7]]+[[T0+0.4*k,'pop',0.45] for k in range(n)]; ticks(ev,T_TIM,T_REV)
    ev.append([T_REV,'whoosh',0.7]); ev+= [[T_REV+MV+0.6*r,'carimbo',0.7] for r in range(n)]; ev.append([T_REV+MV+0.6*n,'brilho',0.6]); cta_som(ev,T_CTA)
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

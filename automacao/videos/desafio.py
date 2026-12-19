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
SEM=bool(SPEC.get('sem_resposta'))  # true: o vídeo acaba sem revelar e pede a resposta nos comentários (galodle, quem, carreira)
if SEM: revela_som=lambda ev,t: None  # sem revelação, sem carimbo
FIM=('QUEM É ELE?','COMENTA O NOME') if SEM else None
if SEM and SPEC['jogo'] not in ('galodle','quem','carreira'): sys.exit('sem_resposta só vale para galodle, quem e carreira')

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
    T0=0.6; RT=1.05; nch=len(S['chutes']); T_TIM=T0+nch*RT; T_REV=T_TIM+TIMER; T_CTA=T_REV+(0 if SEM else 2.4); dur=T_CTA+CTA
    tile=min(118,int((W-140-(n-1)*14)/n)); gx=(W-(n*tile+(n-1)*14))/2; gy=480
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Galodle',FIM); return im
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
    if v=='@estreia': return str(P['a1'])
    if v=='@clubes2':  # 2 clubes sorteados (fixos por jogador) entre os que ele defendeu, sem Galo e Cruzeiro
        import random
        cs=[]
        for c in b.get('clubes',[]):
            c2=clube(c)
            if c!='ATLÉTICO' and not c.startswith('Cruzeiro') and c2 not in cs: cs.append(c2)
        cs=random.Random(nome).sample(cs,min(2,len(cs))); return ' e '.join(cs)
    if v=='@gols': return N(P['gols'])
    if v=='@jogos': return N(P['jogos'])
    return v
J_ALL=None
def serie_gols(nome):
    """gols por temporada como o site calcula (data/galo.json + data/esc.json)"""
    global J_ALL
    if J_ALL is None:
        d=json.load(open(R+'/data/galo.json')); e=json.load(open(R+'/data/esc.json')); J_ALL=({j['id']:j for j in d['jogos']},e)
    JJ,E=J_ALL; c={}
    for k,v in E.items():
        if not isinstance(v,list) or int(k) not in JJ: continue
        j=JJ[int(k)]; g=v[0] or {}; ent=nome in g.get('titulares',[]) or any(x.get('entrou')==nome for x in g.get('substituicoes',[]))
        gl=sum(1 for x in (v[2] if len(v)>2 and v[2] else []) if x.get('lado')=='galo' and x.get('jogador')==nome and 'contra' not in str(x.get('tipo') or ''))
        if ent or gl: c[j['temporada']]=c.get(j['temporada'],0)+gl
    return dict(sorted(c.items()))

def dicas(S,jogo):
    """Pela carreira: dicas numeradas, uma de cada vez, com pausa para a galera palpitar ("em qual dica você acertou?")"""
    nome=S['jogador']; P=site(nome); DT=S.get('intervalo',2.6)
    its=[]
    for x in S['dicas']:
        if x[1]=='@grafico': its.append((x[0],serie_gols(nome),True))
        else: its.append((x[0],resolve(nome,x[1]),False))
    for r,v,g in its: print(f'  dica {r}: {v}')
    T0=0.6; n=len(its); T_TIM=T0+n*DT; TF=3.0; T_REV=T_TIM+TF; T_CTA=T_REV+(0 if SEM else 2.8); dur=T_CTA+CTA
    alt=[300 if g else 100 for _,_,g in its]; ys=[]; y=480
    for h in alt: ys.append(y); y+=h+14
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,jogo,FIM or ('EM QUAL DICA','VOCÊ ACERTOU?')); return im
        if T0<=t<T_REV: chute(im,ys[-1]+alt[-1]+20,t,T0,T_REV,*(FIM or ('EM QUAL DICA','VOCÊ ACERTOU?')))
        else: rodape(im,1560)
        cabeca(im,jogo,S.get('pergunta','QUEM É O JOGADOR?'),t)
        barra(im,1 if t<T0 else max(0,1-(t-T0)/(T_REV-T0)),410)
        for i,(rot,val,g) in enumerate(its):
            a=ease((t-T0-DT*i)/0.35)
            if a<=0: continue
            w=W-180; h=alt[i]; lay=Image.new('RGBA',(w,h),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.rounded_rectangle([0,0,w-1,h-1],radius=24,fill=CARD+(255,),outline=(OURO if T0+DT*i<=t<T0+DT*(i+1) else LINHA)+(255,),width=3)
            ld.rounded_rectangle([18,18,118,62],radius=22,fill=OURO+(255,)); ld.text((32,22),f'DICA {i+1}',font=arch(26,900,72),fill=TINTA)
            ld.text((136,24),rot.upper(),font=arch(30,850,72),fill=CINZA)
            if g:
                ks=list(val); mx=max(val.values()) or 1; bw=min(90,int((w-60)/len(ks))-10); x0=(w-len(ks)*(bw+10)+10)/2; by=h-42
                for k_,yr in enumerate(ks):
                    bb=ease((t-T0-DT*i-0.1-0.06*k_)/0.4); hh=140*val[yr]/mx*bb; xx=x0+k_*(bw+10)
                    ld.rounded_rectangle([xx,by-max(5,hh),xx+bw,by],radius=6,fill=OURO+(255,))
                    if bb>0.9: centro(ld,str(val[yr]),by-hh-40,arch(32),PAPEL,x=xx+bw/2)
                    centro(ld,"'"+str(yr)[2:],by+6,cour(26),CINZA,x=xx+bw/2)
            else:
                fv=fit(ld,str(val),w-360,54,900,66); ld.text((w-30-L(ld,str(val),fv),h/2-fv.size*0.62),str(val),font=fv,fill=OURO)
            lay.putalpha(lay.getchannel('A').point(lambda v:int(v*a))); im.paste(lay,(90,int(ys[i]+(1-a)*30)),lay)
        if t>=T_REV:
            a=back((t-T_REV)/0.4); dim=Image.new('RGBA',(W,H),(0,0,0,int(170*min(1,(t-T_REV)/0.3)))); im.alpha_composite(dim)
            h=300; w=820; lay=Image.new('RGBA',(w,h),(0,0,0,0)); ld=ImageDraw.Draw(lay)
            ld.rounded_rectangle([0,0,w-1,h-1],radius=36,fill=OURO+(255,)); cr=crest(9999,200); lay.alpha_composite(cr,(40,int(h/2-100)))
            fo=fit(ld,P['nome'],w-300,100,900,62); ld.text((260,h/2-fo.size*0.95),P['nome'],font=fo,fill=TINTA)
            ld.text((262,h/2+22),P['periodo'],font=cour(38),fill=(70,58,20))
            lay=lay.resize((max(1,int(w*a)),max(1,int(h*a))),Image.LANCZOS)
            im.paste(lay,(int(W/2-lay.width/2),int(960-lay.height/2)),lay)
        return im
    ev=[[0,'whoosh',0.7]]+[[T0+DT*i,'pop',0.55] for i in range(n)]; ticks(ev,T_TIM,T_REV); revela_som(ev,T_REV); cta_som(ev,T_CTA)
    return q,dur,ev

def info_tab(nome):
    """atributos da tabela do Quem é? do site"""
    b=bio(nome); P=site(nome); d=json.load(open(R+'/data/galo.json')) if 'POS' not in globals() else None
    global POS
    if d: POS={p['nome']:p.get('posicao','') for p in d['jogadores']}
    nat=b.get('naturalidade',''); m=re.match(r'(.*) - ([A-Z]{2,3})$',nat); cidade,uf=(m[1],m[2]) if m else (nat,'')
    c=b.get('clubes',[]); i=c.index('ATLÉTICO') if 'ATLÉTICO' in c else -1
    org='Base do Galo' if i==0 else (c[i-1] if i>0 else '?'); ouf=re.search(r'-([A-Z]{2,3})$',org); ouf=ouf[1] if ouf else ''
    return dict(nome=P['nome'],ano=P['a1'],gols=P['gols'],jogos=P['jogos'],pos=POS.get(nome,''),cidade=cidade,uf=uf,org=clube(org) if org!='Base do Galo' else org,ouf=ouf)

def quem_tabela(S,jogo='Quem é?'):
    A=info_tab(S['jogador']); G=[info_tab(n) for n in S['chutes']]+[A]; n=len(S['chutes'])
    for g in G: print('  ',g)
    def celulas(B):
        def seta(x,y): return ('v','') if x==y else ('a' if abs(x-y)<=3 else 'x','up' if y>x else 'dn')
        def seta2(x,y): return ('v','') if x==y else ('x','up' if y>x else 'dn')
        e=seta(B['ano'],A['ano']); gl=seta2(B['gols'],A['gols']); jg=seta2(B['jogos'],A['jogos'])
        return [('ESTREIA',str(B['ano']),)+e,('GOLS',str(B['gols']))+gl,('JOGOS',str(B['jogos']))+jg,
                ('POSIÇÃO',B['pos'],'v' if B['pos']==A['pos'] else 'x',''),
                ('NASCEU EM',f"{B['cidade']} ({B['uf']})",'v' if (B['cidade'],B['uf'])==(A['cidade'],A['uf']) else ('a' if B['uf']==A['uf'] else 'x'),''),
                ('VEIO DO',B['org'],'v' if B['org']==A['org'] else ('a' if B['ouf'] and B['ouf']==A['ouf'] else 'x'),'')]
    RT=1.9; T0=0.6; T_TIM=T0+n*RT; T_REV=T_TIM+TIMER; T_CTA=T_REV+(0 if SEM else 2.8); dur=T_CTA+CTA
    cw=int((W-120-5*8)/6); ch=140; BH=50+ch+16; gy=530
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,jogo,FIM); return im
        rodape_ou_chute(im,gy+4*BH+10,t,T_TIM,T_REV); cabeca(im,jogo,S.get('pergunta','QUEM É?'),t)
        barra(im,1 if t<T_TIM else max(0,1-(t-T_TIM)/TIMER),410); d=ImageDraw.Draw(im)
        if t>=0.3:
            centro(d,'Cada chute comparado com o jogador escondido:',448,arch(30,700,80),CINZA)
            centro(d,'DEPOIS = ele estreou depois · MAIS = ele fez mais · verde = igual · amarelo = perto/mesmo estado',486,arch(26,700,82),CINZA)
        for r,B in enumerate(G):
            ini=T0+r*RT if r<n else T_REV
            a=ease((t-ini)/0.3)
            if a<=0: continue
            y=gy+r*BH; certo=r==n
            nm=('CHUTE %d: '%(r+1)+B['nome'].upper()) if not certo else 'É ELE: '+B['nome'].upper()
            d.text((60,y+4),nm,font=arch(38,900,68),fill=OURO if certo else PAPEL)
            for i,(rot,val,cor,ar) in enumerate(celulas(B)):
                x=60+i*(cw+8); yy=y+50; fl=(t-(ini+0.15+0.12*i))/0.2
                fill={'v':VERDE,'a':AMARELO,'x':CINZAESC}[cor] if fl>0 else CARD
                sh=abs(math.cos(min(1,max(0,fl))*math.pi)) if 0<fl<1 else 1; hh=ch*sh
                d.rounded_rectangle([x,yy+(ch-hh)/2,x+cw,yy+(ch+hh)/2],radius=12,fill=fill,outline=LINHA if fl<=0 else fill,width=3)
                if hh<ch*0.6: continue
                centro(d,rot,yy+10,arch(20,850,78),PAPEL if fl>0 else CINZA,x=x+cw/2)
                if fl>0:
                    words=val.split(' '); lines=[val]
                    fo=fit(d,val,cw-14,36,880,62)
                    if fo.size<26 and len(words)>1:
                        mid=len(words)//2; lines=[' '.join(words[:mid]),' '.join(words[mid:])]; fo=arch(min(fit(d,lines[0],cw-14,30,880,62).size,fit(d,lines[1],cw-14,30,880,62).size),880,62)
                    for li,l in enumerate(lines): centro(d,l,yy+40+li*(fo.size+2)-(len(lines)-1)*10,fo,PAPEL,x=x+cw/2)
                    if cor=='a' and rot in ('NASCEU EM','VEIO DO'):
                        fo2=arch(20,900,74); pal='MESMO ESTADO'; tw=L(d,pal,fo2)+16; cx=x+cw/2; cy=yy+ch-17
                        d.rounded_rectangle([cx-tw/2,cy-13,cx+tw/2,cy+13],radius=13,fill=(10,10,10)); centro(d,pal,cy-12,fo2,OURO,x=cx)
                    if ar:  # no Reel, a seta vem escrita: o escondido estreou DEPOIS / fez MAIS
                        pal={'ESTREIA':('DEPOIS','ANTES'),'GOLS':('MAIS','MENOS'),'JOGOS':('MAIS','MENOS')}[rot][0 if ar=='up' else 1]
                        fo2=arch(24,900,72); tw=L(d,pal,fo2)+26; cx=x+cw/2; cy=yy+ch-26
                        d.rounded_rectangle([cx-tw/2,cy-15,cx+tw/2,cy+15],radius=15,fill=(10,10,10))
                        ax=cx-tw/2+11
                        if ar=='up': d.polygon([(ax-7,cy+5),(ax+7,cy+5),(ax,cy-7)],fill=OURO)
                        else: d.polygon([(ax-7,cy-5),(ax+7,cy-5),(ax,cy+7)],fill=OURO)
                        d.text((ax+12,cy-14),pal,font=fo2,fill=PAPEL)
        if t<T_REV and t>=T_TIM:
            y=gy+n*BH; d.rounded_rectangle([60,y+50,W-60,y+50+ch],radius=14,fill=CARD,outline=OURO,width=3)
            centro(d,'QUEM É?',y+50+ch/2-36,arch(60),OURO)
        return im
    ev=[[0,'whoosh',0.7]]
    for r in range(n): ev+=[[T0+r*RT+0.15+0.12*i,'tick',0.35] for i in range(6)]
    ticks(ev,T_TIM,T_REV); ev+=[[T_REV+0.15+0.12*i,'pop',0.4] for i in range(6)]; ev.append([T_REV+0.9,'brilho',0.6]); cta_som(ev,T_CTA)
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
    cw,ch,gap=220,122,12; gx=(W-(4*cw+3*gap))/2; gy=500
    if len(G)<=2: ch=250; gy=520  # poucos grupos: cartões maiores para ocupar a tela
    BH=ch+(150 if len(G)<=2 else 100)
    def fases(k): a=ini[k]; return a, a+0.6, a+0.6+TM   # entra, começa cronômetro, revela
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Conexões'); return im
        k=min(len(G)-1,max(i for i in range(len(G)) if ini[i]<=t) if t>=ini[0] else 0)
        e,tt,rv=fases(k)
        rodape_ou_chute(im,1480,t,tt,rv); cabeca(im,'Conexões',S.get('pergunta','O QUE ELES TÊM EM COMUM?'),t+0.4)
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
    it=[((n[1] if isinstance(n,list) else n),site(n[0] if isinstance(n,list) else n)[S.get('campo','gols')]) for n in S['nomes']]; corte=S['corte']
    for x in it: print('  ',x)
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
    cartas=S['cartas']; TM=S.get('timer',TIMER)
    tms=[0 if k==0 else TM for k in range(len(cartas))]  # a primeira carta só tem um lugar possível: entra direto
    ini=[0.5]
    for k in range(1,len(cartas)): ini.append(ini[-1]+0.7+tms[k-1]+(1.2 if k==1 else 1.6))
    T_CTA=ini[-1]+0.7+tms[-1]+1.9; dur=T_CTA+CTA
    RH,SH,Y0=86,42,690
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
        d.text((x0+34,y+RH/2-32),str(it['ano']),font=arch(54,900,64),fill=OURO if novo else PAPEL)
        fo=fit(d,it['titulo'],x1-x0-240,42,750,78); d.text((x0+200,y+RH/2-fo.size*0.6),it['titulo'],font=fo,fill=PAPEL)
    def q(t):
        im=BASE.copy().convert('RGBA')
        if t>=T_CTA: cta(im,t-T_CTA,CTA,'Linha do tempo',S.get('chamada',('ACERTOU','A ORDEM?'))); return im
        k=max([i for i in range(len(cartas)) if ini[i]<=t] or [0]); c=cartas[k]
        e=ini[k]; tt=e+0.7; rv=tt+tms[k]; m=eio((t-rv)/0.7)
        rodape_ou_chute(im,1560,t,tt,rv)
        pill(im,'DESAFIO · LINHA DO TEMPO',W/2,205,min(1,t/0.3),cor=PAPEL,fg=TINTA,size=36)
        titulo(im,S.get('pergunta','ONDE ELE ENTRA?'),min(1,t/0.35),y=300,sz=96)
        d=ImageDraw.Draw(im); centro(d,f'Carta {k+1} de {len(cartas)}  ·  1908 a 2027',398,arch(36,700,80),CINZA)
        barra(im,1 if t<tt else max(0,1-(t-tt)/max(0.01,tms[k])) if t<rv else 0,450)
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
        if m<=0: card(im,c,90,490+(1-a)*40,W-180,170,a)
        else:
            yt=yd[depois.index(c)]
            if m<1: card(im,c,90,lerp(490,yt,m),W-180,int(lerp(170,RH,m)),1-m*0.6)
            d=ImageDraw.Draw(im)
            if m>0.6: linha_item(d,c,yt,novo=1)
            if m>=1:
                ok=ease((t-rv-0.7)/0.3); centro(d,str(c['ano']),490+10-(1-ok)*20,arch(110,900,60),OURO) if ok>0 else None
                if ok>0 and c.get('fato'): centro(d,c['fato'],490+130,fit(d,c['fato'],W-180,40,700,80),PAPEL)
        return im
    ev=[]
    for k in range(len(cartas)):
        e=ini[k]; tt=e+0.7; rv=tt+tms[k]; ev+=[[e,'whoosh',0.6],[e+0.3,'pop',0.4]]; ticks(ev,tt,rv); ev+=[[rv,'whoosh',0.5],[rv+0.7,'carimbo',0.8],[rv+0.72,'brilho',0.5]]
    cta_som(ev,T_CTA)
    return q,dur,ev

J=SPEC['jogo']
if J=='galodle': q,dur,ev=galodle(SPEC)
elif J=='quem': q,dur,ev=quem_tabela(SPEC)
elif J=='carreira': q,dur,ev=dicas(SPEC,'Pela carreira')
elif J=='placar': q,dur,ev=placar(SPEC)
elif J=='conexoes': q,dur,ev=conexoes(SPEC)
elif J=='impostor': q,dur,ev=impostor(SPEC)
elif J=='escalacao': q,dur,ev=escalacao(SPEC)
elif J=='linha': q,dur,ev=linha(SPEC)
grava(q,dur,ev,OUT)

"""Reel narrado a partir de um spec (gancho, ranking com escudos, lista de anos, jogo com público, número, chamada final),
com variantes para Reels de teste: muda só uma coisa por vez (gancho, com ou sem hino).
Uso: python3 automacao/videos/ranking_narrado.py automacao/videos/rankings/<spec>.json <variante> <saida.mp4>
Conferência: QUADROS=1,12,25 (gera PNGs ao lado da saída, sem vídeo).
Cada cena entra quando a narração fala o gatilho: "palavra" ou ["palavra", n] (n = ocorrência, a partir de 0)."""
import re
from desafio_lib import *
import sys
SPEC=json.load(open(sys.argv[1])); VAR=sys.argv[2]; OUT=sys.argv[3]; V=SPEC['variantes'][VAR]
TMP=OUT.rsplit('.',1)[0]+'.voz'
open(TMP+'.txt','w').write(V['gancho']+' '+SPEC['corpo'])
# Voz do ElevenLabs: <spec>.voz-<variante>.json traz o tempo de cada palavra. O vídeo sai com a base (hino e efeitos)
# SEM a voz, que entra depois no ElevenLabs (creative_execute_sandbox), porque daqui não dá para baixar o áudio.
# RASCUNHO (regra de 20/12/2026): VOZ=generica usa a voz genérica (narrar.py), já misturada no vídeo. Nunca publicar assim.
GEN=os.environ.get('VOZ')=='generica'
if GEN:
    subprocess.run(['python3',R+'/automacao/videos/narrar.py',TMP+'.txt',TMP+'.mp3'],check=True,stdout=subprocess.DEVNULL)
    du=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',TMP+'.mp3'],capture_output=True,text=True).stdout)
    VZ={'duracao':du,'palavras':json.load(open(TMP+'.palavras.json'))}
else:
    VJ=sys.argv[1].replace('.json',f".voz-{V.get('voz',VAR)}.json")
    if not os.path.exists(VJ): sys.exit('falta a voz do ElevenLabs: '+VJ)
    VZ=json.load(open(VJ))
PAL=[]
for w in VZ['palavras']:  # a voz junta "em 1971" num bloco só: separa por tamanho
    ps=w['p'].split(); tot=sum(map(len,ps)); t=w['t']
    for p in ps: PAL.append({'p':p,'t':t,'d':w['d']*len(p)/tot}); t+=w['d']*len(p)/tot
def lp(p): return p.strip('.,?:!…').lower()
# fim do gancho: tempo da primeira palavra do corpo
pc=lp(SPEC['corpo'].split()[0]); ng=sum(1 for p in V['gancho'].split() if lp(p)==pc)
T0=[w['t'] for w in PAL if lp(w['p'])==pc][ng]
CORPO=[w for w in PAL if w['t']>=T0-0.001]
def tw(g):
    p,n=(g if isinstance(g,list) else (g,0)); c=[w['t'] for w in CORPO if lp(w['p'])==p.lower()]
    if len(c)<=n: sys.exit(f'gatilho não achado na narração: {g} em {[w["p"] for w in CORPO]}')
    return c[n]
DUR=max(VZ['duracao'],PAL[-1]['t']+PAL[-1]['d'])+1.0
CENAS=SPEC['cenas']
for i,c in enumerate(CENAS): c['t']=T0-0.1 if i==0 else tw(c['gatilho'])-0.15
for i,c in enumerate(CENAS): c['fim']=CENAS[i+1]['t'] if i+1<len(CENAS) else DUR+9
for c in CENAS:
    for it in c.get('itens',[]): it['t']=tw(it['gatilho'])-0.1
    if 'gatilho_numero' in c: c['tn']=tw(c['gatilho_numero'])-0.1
@lru_cache(maxsize=None)
def esc(nome,hh):
    cr=crest(9999,hh) if nome=='galo' else Image.open(f'{R}/escudos/{nome}.webp').convert('RGBA')
    if nome=='cruzeiro-mg':  # pedido do dono em 19/12/2026: de cabeça para baixo e em preto e branco
        al=cr.getchannel('A'); cr=cr.convert('L').convert('RGBA'); cr.putalpha(al); cr=cr.rotate(180)
    s=min(hh/cr.height,hh/cr.width); return cr.resize((int(cr.width*s),int(cr.height*s)),Image.LANCZOS)
def cola(im,e,cx,cy): im.paste(e,(int(cx-e.width/2),int(cy-e.height/2)),e)
def cab(im,c):
    d=ImageDraw.Draw(im); y=270
    for i,l in enumerate(c.get('titulo',[])):
        fo=fit(d,l,W-120,88,900,64); centro(d,l,y,fo,OURO if i==len(c['titulo'])-1 else PAPEL); y+=96
def ranking(im,c,t):
    cab(im,c); d=ImageDraw.Draw(im); it=c['itens']; mx=max(x['v'] for x in it); rh=min(160,960/len(it)); y=510
    ordem=sorted(it,key=lambda x:-x['v'])
    for k,x in enumerate(ordem):
        a=ease((t-x['t'])/0.6); yy=y+k*rh; g=x['escudo']=='galo'
        if a<=0: continue
        cola(im,esc(x['escudo'],int(rh*0.66)),125,yy+rh/2)
        d=ImageDraw.Draw(im); cor=OURO if g else (196,192,182)
        d.text((200,yy+6),x['nome'].upper(),font=arch(44,900,72),fill=OURO if g else PAPEL)
        w=max(10,650*x['v']/mx*a); d.rounded_rectangle([200,yy+64,200+w,yy+64+rh*0.34],radius=10,fill=cor)
        d.text((200+w+20,yy+rh*0.30),str(round(x['v']*a)),font=arch(84),fill=cor)
def lista(im,c,t):
    cab(im,c); d=ImageDraw.Draw(im); it=c['itens']; cols=c.get('colunas',1); n=-(-len(it)//cols)
    rh=min(150,1000/n); cw=(W-140-20*(cols-1))/cols; at=[i for i,x in enumerate(it) if t>=x['t']]
    for i,x in enumerate(it):
        a=ease((t-x['t'])/0.35)
        if a<=0: continue
        cx=70+(i//n)*(cw+20); yy=500+(i%n)*rh+(1-a)*40; on=i==at[-1] and t<x['t']+2.5
        d.rounded_rectangle([cx,yy,cx+cw,yy+rh-12],radius=16,fill=OURO if on else CARD,outline=OURO,width=3); cor=TINTA if on else PAPEL
        m=yy+(rh-12)/2
        if cols>1: f=arch(min(80,rh*0.62)); centro(d,x['ano'],m-f.size*0.62,f,cor if on else OURO,x=cx+cw/2); continue
        f=arch(64); d.text((cx+28,m-40),x['ano'],font=f,fill=cor if on else OURO)
        f=arch(58,900,68); d.text((cx+210,m-36),x['nome'].upper(),font=f,fill=cor)
        s=x.get('sub','')
        if s: f=arch(44,700,74); d.text((cx+cw-28-L(d,s,f),m-27),s,font=f,fill=cor if on else CINZA)
def numero(im,c,t,y0=0):
    d=ImageDraw.Draw(im); cab(im,c); a=ease((t-c.get('tn',c['t']))/1.0)
    if a>0:
        s=N(round(c['v']*a)); f=fit(d,N(c['v']),W-140,290); centro(d,s,700,f,OURO); centro(d,c['rotulo'].upper(),1010,fit(d,c['rotulo'].upper(),W-140,64,850,72),PAPEL)
        for i,l in enumerate(c.get('notas',[])): centro(d,l,1120+i*64,fit(d,l,W-140,44,600,84),CINZA)
def jogo(im,c,t):
    d=ImageDraw.Draw(im); cab(im,c); a=ease((t-c['t'])/0.5)
    cola(im,esc(c['casa'],int(230*max(.05,a))),270,650); cola(im,esc(c['fora'],int(230*max(.05,a))),W-270,650); d=ImageDraw.Draw(im)
    centro(d,c['placar'],570,arch(130),PAPEL)
    for i,l in enumerate(c['detalhes']): centro(d,l,830+i*62,fit(d,l,W-140,46,700,80),PAPEL if i==0 else CINZA)
    b=ease((t-c['tn'])/1.0)
    if b>0:
        f=fit(d,N(c['v']),W-160,250); centro(d,N(round(c['v']*b)),1050,f,OURO); centro(d,'PAGANTES',1330,arch(64,850,74),PAPEL)
def chamada(im,c,t):
    d=ImageDraw.Draw(im); cr=crest(9999,190); cola(im,cr,W/2,480); d=ImageDraw.Draw(im)
    for i,l in enumerate(c['linhas']): centro(d,l,660+i*140,fit(d,l,W-120,130,900,64),OURO if i==len(c['linhas'])-1 else PAPEL)
    y=700+140*len(c['linhas']); f=arch(60,900,70); w=L(d,c['botao'],f)+90
    d.rounded_rectangle([W/2-w/2,y,W/2+w/2,y+110],radius=55,fill=OURO); centro(d,c['botao'],y+18,f,TINTA)
def gancho(im,t):
    d=ImageDraw.Draw(im); ls=V['linhas']; y=(W-0)*0.62-len(ls)*30+0; cola(im,crest(9999,170),W/2,y-120); d=ImageDraw.Draw(im)
    # tudo visível já no primeiro quadro; a linha em dourado é a de destaque
    s=1+0.03*ease(t/0.5)
    for i,l in enumerate(ls): centro(d,l,y+i*150,fit(d,l,(W-130)*s/1.03,140,900,64),OURO if i in V['ouro'] else PAPEL)
CH=[]; cur=[]
for i,w in enumerate(PAL):
    cur.append(w); prox=PAL[i+1]['t'] if i+1<len(PAL) else 1e9
    if len(cur)>=3 or re.search(r'[.,?:!]$',w['p']) or prox-(w['t']+w['d'])>0.18: CH.append(cur); cur=[]
if cur: CH.append(cur)
def legenda(im,t):
    d=ImageDraw.Draw(im)
    for k,ch in enumerate(CH):
        f1=min(ch[-1]['t']+ch[-1]['d']+0.25,CH[k+1][0]['t']-0.04 if k+1<len(CH) else 1e9)
        if ch[0]['t']-0.04<=t<f1:
            ws=[w['p'].strip('.,?:!').upper() for w in ch]; fo=arch(58,900,70)
            while sum(L(d,x,fo) for x in ws)+18*(len(ws)-1)>W-160: fo=arch(fo.size-3,900,70)
            tot=sum(L(d,x,fo) for x in ws)+18*(len(ws)-1); x=(W-tot)/2; y=1530
            d.rounded_rectangle([x-24,y-10,x+tot+24,y+76],radius=14,fill=(0,0,0))
            for w,s in zip(ch,ws): d.text((x,y),s,font=fo,fill=OURO if w['t']<=t<=w['t']+w['d']+0.06 else PAPEL); x+=L(d,s,fo)+18
            return
F={'ranking':ranking,'lista':lista,'numero':numero,'jogo':jogo,'chamada':chamada}
def quadro(t):
    im=BASE.copy()
    if t<CENAS[0]['t']: gancho(im,t)
    else:
        c=next(c for c in CENAS if c['t']<=t<c['fim']); pill(im,SPEC['pilula'],W/2,185,1,size=34); F[c['tipo']](im,c,t); legenda(im,t)
        if c.get('fonte'): d=ImageDraw.Draw(im); centro(d,c["fonte"],1632,cour(28),CINZA)
    d=ImageDraw.Draw(im); centro(d,'galometrics.com.br',1690,cour(34),OURO)
    return im
qu=os.environ.get('QUADROS')
if qu:
    for x in qu.split(','): quadro(float(x)).save(OUT.rsplit('.',1)[0]+f'-{x}.png')
    print(f'{DUR:.1f}s',[(c['tipo'],round(c['t'],1)) for c in CENAS])
else:
    ev=[[0.02,'impacto',0.5]]
    for c in CENAS:
        ev.append([c['t'],'whoosh',0.5]); ev+=[[i['t'],'pop',0.4] for i in c.get('itens',[])]
        if 'tn' in c: ev.append([c['tn']+0.9,'impacto',0.6])
    json.dump(ev,open(TMP+'.json','w')); subprocess.run(['python3',R+'/automacao/videos/sfx.py',TMP+'.json',TMP+'.wav',str(DUR)],check=True,stdout=subprocess.DEVNULL)
    # com hino: hino baixo por baixo da voz. sem hino: só voz e efeitos.
    h=0.14 if V['hino'] else 0  # 0.14: o dono pediu o hino mais baixo em 19/12/2026 (era 0.22)
    cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-i',R+'/automacao/audio/hino-base.mp3','-i',TMP+'.wav',*(['-i',TMP+'.mp3'] if GEN else []),
     '-filter_complex',f'[1:a]anull[v];[2:a]volume={h},afade=t=out:st={DUR-2}:d=2[h];[3:a]volume=0.18[s];'+(f'[4:a]volume=1.6[n];[v][h][s][n]amix=inputs=4' if GEN else '[v][h][s]amix=inputs=3')+':duration=first:normalize=0,alimiter=limit=0.95[a]',
     '-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{DUR:.2f}','-movflags','+faststart',OUT]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for f in range(int(DUR*FPS)): p.stdin.write(quadro(f/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; print(OUT,f'{DUR:.1f}s')
for s in ('.txt','.mp3','.palavras.json','.json','.wav'):
    if os.path.exists(TMP+s): os.remove(TMP+s)

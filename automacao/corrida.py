"""Gráfico de barras animado (Reel 1080x1920) a partir da base do Galo Metrics.
Uso: python3 corrida.py <id_do_tema> <saida.mp4>   (rodar na raiz do repositório galo-metrics)
Os temas ficam em automacao/temas.json."""
import re
import json, sys, os, math, subprocess
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); A=R+'/automacao'
T={t['id']:t for t in json.load(open(A+'/temas.json'))}[sys.argv[1]]; OUT=sys.argv[2]
d=json.load(open(R+'/data/galo.json')); ESC=json.load(open(R+'/data/esc.json'))
for j in d['jogos']:
    x=ESC.get(str(j['id']))
    j['escalacao_galo'],j['gols']=(x[0],x[2]) if x else ({},[])
J=sorted([j for j in d['jogos'] if j.get('resultado')],key=lambda j:(j['data'],j['id']))
f=T.get('filtro',{})
def ok(j):
    if f.get('grupos') and j['grupo'] not in f['grupos']: return False
    if f.get('estadio') and f['estadio']!=(j.get('estadio') or ''): return False
    if f.get('desde') and j['temporada']<f['desde']: return False
    if f.get('ate') and j['temporada']>f['ate']: return False
    if f.get('sem_classico') and j['adversario_id']=='cruzeiro mg': return False
    return True
J=[j for j in J if ok(j)]
isg=lambda g:g.get('lado')=='galo' and 'contra' not in (g.get('tipo') or '') and g.get('jogador')!='Não identificado'
def conta(j):
    m=T['metrica']; c={}
    if m=='gols':
        for g in j['gols']:
            if isg(g): c[g['jogador']]=c.get(g['jogador'],0)+1
    elif m=='jogos':
        e=j.get('escalacao_galo') or {}
        for n in e.get('titulares',[]): c[n]=1
        for s in e.get('substituicoes',[]):
            if s.get('entrou'): c[s['entrou']]=1
    elif m=='vitorias_tecnico':
        if j['resultado']=='V' and j.get('tecnico_galo'): c[j['tecnico_galo']]=1
    return c
cum={}; KS=[]; LB=[]
modo=T.get('modo','jogo')
if modo=='jogo':
    for n,j in enumerate(J,1):
        for k,v in conta(j).items(): cum[k]=cum.get(k,0)+v
        KS.append(dict(cum)); LB.append((j['temporada'],n))
else:
    anos=sorted(set(j['temporada'] for j in J)); n=0
    for y in anos:
        for j in J:
            if j['temporada']==y:
                n+=1
                for k,v in conta(j).items(): cum[k]=cum.get(k,0)+v
        KS.append(dict(cum)); LB.append((y,n))
NK=len(KS); DUR=T.get('dur') or max(25,min(90,NK/(20 if modo=='jogo' else 1.6)))
F=A+'/fonts/'
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',sz); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',sz)
W,H,FPS=1080,1920,30
OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); TINTA=(23,23,20); LINHA=(52,50,46)
TOP=10; INTRO=1.2; OUTRO=4.0
fK=cour(30); fT=arch(108); fN=arch(36,800,80); fV=arch(46); fY=arch(170); fYl=cour(28); fU=cour(28); fS=cour(24)
def esp(dr,xy,t,fo,fill,sp=0):
    x,y=xy
    for ch in t: dr.text((x,y),ch,font=fo,fill=fill); x+=dr.textlength(ch,font=fo)+sp
    return x
def larg(dr,t,fo,sp=0): return sum(dr.textlength(ch,font=fo) for ch in t)+sp*max(0,len(t)-1)
base=Image.new('RGB',(W,H),PRETO); dd=ImageDraw.Draw(base)
esp(dd,(60,150),T['kicker'].upper(),fK,OURO,4)
y=200; tsz=108
while tsz>70 and max(larg(dd,l.upper(),arch(tsz)) for l in T['titulo'])>W-60-300: tsz-=4
fT=arch(tsz)
for l in T['titulo']: dd.text((60,y),l.upper(),font=fT,fill=PAPEL); y+=int(tsz*0.95)
y=max(y,460); X0=60; Y0=y+70; ROW=94; XMAX=W-60-150
dd.line([60,Y0-30,W-60,Y0-30],fill=LINHA,width=2)
FOOTY=Y0+TOP*ROW+20; dd.line([60,FOOTY,W-60,FOOTY],fill=LINHA,width=2)
u='GALOMETRICS.COM.BR'; wu=larg(dd,u,fU,3)+32; dd.rectangle([60,FOOTY+24,60+wu,FOOTY+72],fill=OURO); esp(dd,(76,FOOTY+33),u,fU,TINTA,3)
esp(dd,(60,FOOTY+200),T['rodape'],fS,CINZA,2)
CRD=R+'/escudos/galo/'; CR=[]
for fn in sorted(os.listdir(CRD)):
    m=fn[:-5].split('-')
    if len(m)!=2: continue
    im=Image.open(CRD+fn).convert('RGBA'); hh=290; ww=int(im.width*hh/im.height)
    if ww>250: ww=250; hh=int(im.height*ww/im.width)
    CR.append((int(m[0]),int(m[1]),im.resize((ww,hh),Image.LANCZOS)))
def crest(a):
    for x,y_,im in CR:
        if x<=a<y_: return im
    return CR[-1][2]
CX=W-50-125; CY=295
KEYS=[{}]+KS
def val(t):
    if t>=NK: return {k:float(x) for k,x in KS[-1].items()}, LB[-1]
    i=int(t); fr=t-i; a=KEYS[i]; b=KEYS[i+1]
    e=fr if modo=='jogo' else 0.5-0.5*math.cos(math.pi*fr)
    return {k:a.get(k,0)+(b.get(k,0)-a.get(k,0))*e for k in set(a)|set(b)}, LB[i]
pos={}; st={'esc':None,'cur':None,'prev':None,'fade':1}
ROT=T.get('rotulo','TEMPORADA'); UNI=T.get('contador','JOGO')
def frame(t):
    v,lab=val(t)
    rk=sorted([x for x in v.items() if x[1]>0.05],key=lambda x:(-x[1],x[0]))[:TOP+1]
    mx=max(3,rk[0][1]) if rk else 3; st['esc']=mx if st['esc'] is None else st['esc']+(mx-st['esc'])*0.25; esc=st['esc']
    im=base.copy(); dr=ImageDraw.Draw(im)
    alvo={k:i for i,(k,_) in enumerate(rk)}
    for k in list(pos):
        if k not in alvo: pos.pop(k)
    for k,i in alvo.items(): pos[k]=pos.get(k,TOP+0.5)+(i-pos.get(k,TOP+0.5))*0.2
    for k,_ in sorted(rk,key=lambda x:-pos[x[0]]):
        p=pos[k]
        if p>TOP-0.4: continue
        yy=Y0+p*ROW; x=v[k]; w=max(8,(XMAX-X0)*x/esc); lid=(k==rk[0][0])
        dr.text((X0,yy-2),re.sub(r" \(\d{4}\)$","",k).upper(),font=fN,fill=OURO if lid else PAPEL)
        dr.rectangle([X0,yy+44,X0+w,yy+80],fill=OURO if lid else PAPEL)
        dr.text((X0+w+14,yy+36),str(int(round(x))),font=fV,fill=OURO if lid else PAPEL)
    c=crest(lab[0])
    if c is not st['cur']: st['prev'],st['cur'],st['fade']=st['cur'],c,0
    st['fade']=min(1,st['fade']+1/8)
    def pc(ci,al):
        mk=ci.getchannel('A')
        if al<1: mk=mk.point(lambda q:int(q*al))
        im.paste(ci,(CX-ci.width//2,CY-ci.height//2),mk)
    if st['prev'] is not None and st['fade']<1: pc(st['prev'],1-st['fade'])
    pc(st['cur'],st['fade'])
    ys=str(lab[0]); yw=larg(dr,ys,fY); dr.text((W-60-yw,FOOTY+8),ys,font=fY,fill=OURO)
    esp(dr,(W-60-yw-larg(dr,ROT,fYl,3)-24,FOOTY+40),ROT,fYl,CINZA,3)
    if T.get('placares'):  # placar de cada jogo no rodapé e frase final (campo "final")
        g=J[min(int(t),NK-1)]
        if t>=NK and T.get('final'): esp(dr,(60,FOOTY+122),T['final'].upper(),arch(54),OURO)
        else:
            nm=T.get('nomes',{}).get(g['adversario_id'],g['adversario'])
            esp(dr,(60,FOOTY+96),'/'.join(g['data'].split('-')[:0:-1]),fS,CINZA,2)
            esp(dr,(60,FOOTY+128),f"GALO {g['gp']} X {g['gc']} {nm.upper()}",arch(48),PAPEL)
    jt=f'{UNI} {lab[1]:,}'.replace(',','.'); esp(dr,(W-60-yw-larg(dr,jt,fYl,3)-24,FOOTY+80),jt,fYl,PAPEL,3)
    return im
if __name__=='__main__':
    if len(sys.argv)>3 and sys.argv[3]=='stills':
        for t in [NK*0.3,NK*0.7,NK]:
            for _ in range(60): im=frame(t)
            im.save(OUT.replace('.mp4',f'_{int(t)}.png'))
        print(NK,DUR); sys.exit()
    N_in=int(INTRO*FPS); N=int(DUR*FPS); N_out=int(OUTRO*FPS); tmp=OUT+'.v.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for i in range(N_in): p.stdin.write(frame(0).tobytes())
    for i in range(N): p.stdin.write(frame(NK*i/N).tobytes())
    for i in range(N_out): p.stdin.write(frame(NK).tobytes())
    p.stdin.close(); assert p.wait()==0
    D=(N_in+N+N_out)/FPS; aud=A+'/audio/hino-base.mp3'
    r=subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp,'-i',aud,'-filter_complex',f'[1:a]atrim=0:{D},afade=t=in:d=0.3,afade=t=out:st={D-3}:d=3[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT+'.tmp.mp4'])
    assert r.returncode==0; os.remove(tmp); os.replace(OUT+'.tmp.mp4',OUT)
    top=sorted(KS[-1].items(),key=lambda x:-x[1])[:5]
    print(json.dumps({'arquivo':OUT,'duracao':D,'jogos':LB[-1][1],'top5':top},ensure_ascii=False))

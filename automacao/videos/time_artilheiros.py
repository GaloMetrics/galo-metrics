"""Vídeo vertical 'time dos artilheiros' (campo com jogadores entrando no tempo da narração).
Uso: python3 automacao/videos/time_artilheiros.py spec.json saida.mp4 [audio_narracao]"""
import json, sys, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F=R+'/automacao/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]; AUD=sys.argv[3] if len(sys.argv)>3 else None
W,H,FPS=1080,1920,30; DUR=S['duracao']
OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(14,14,13); LINHA=(58,56,52)
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',int(sz)); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',int(sz))
FX0,FY0,FX1,FY1=70,360,W-70,1640
def campo():
    im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
    for i in range(10):
        y0=FY0+i*(FY1-FY0)/10; d.rectangle([FX0,y0,FX1,y0+(FY1-FY0)/10],fill=(22,22,20) if i%2 else (18,18,17))
    d.rectangle([FX0,FY0,FX1,FY1],outline=LINHA,width=4); my=(FY0+FY1)/2
    d.line([FX0,my,FX1,my],fill=LINHA,width=4); d.ellipse([W/2-120,my-120,W/2+120,my+120],outline=LINHA,width=4)
    for y,s in [(FY0,1),(FY1,-1)]:
        d.rectangle([W/2-260,min(y,y+s*230),W/2+260,max(y,y+s*230)],outline=LINHA,width=4)
        d.rectangle([W/2-120,min(y,y+s*90),W/2+120,max(y,y+s*90)],outline=LINHA,width=4)
    return im
BASE=campo()
esc=Image.open(R+'/escudos/galo/'+sorted(f for f in os.listdir(R+'/escudos/galo') if f.endswith('-2026.webp') or f.startswith('2006'))[-1]).convert('RGBA')
esc=esc.resize((int(esc.width*110/esc.height),110),Image.LANCZOS)
def ease(t): t=max(0,min(1,t)); return 1-(1-t)**3
def cnt(v,t): return int(round(v*ease(t)))
def larg(d,t,fo): return d.textlength(t,font=fo)
def card(d,cx,cy,p,a,tloc):
    s=0.6+0.4*ease(a/0.35) if a<0.35 else 1.0
    r=int(46*s); cor=OURO if p.get('destaque') else PAPEL
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=OURO if p.get('destaque') else (40,39,35),outline=OURO,width=4)
    g=str(cnt(p['gols'],tloc/0.9)); fo=arch(40*s)
    d.text((cx-larg(d,g,fo)/2,cy-26*s),g,font=fo,fill=PRETO if p.get('destaque') else OURO)
    fn=arch(34*s,850,70); nm=p['nome'].upper(); w=larg(d,nm,fn)
    d.rounded_rectangle([cx-w/2-12,cy+r+8,cx+w/2+12,cy+r+52],radius=8,fill=PRETO)
    d.text((cx-w/2,cy+r+10),nm,font=fn,fill=cor)
    fa=cour(20); an=p['anos']; d.text((cx-larg(d,an,fa)/2,cy+r+54),an,font=fa,fill=CINZA)
tmp=OUT+'.tmp.mp4'
cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']
if AUD: cmd+=['-i',AUD,'-map','0:v','-map','1:a','-c:a','aac','-b:a','192k','-shortest']
cmd+=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',tmp]
pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
T0=S['jogadores'][0]['t']
for f in range(int(DUR*FPS)):
    t=f/FPS; im=BASE.copy(); d=ImageDraw.Draw(im)
    # cabeçalho
    im.paste(esc,(W-70-esc.width,90),esc)
    d.text((70,100),'GALO METRICS',font=cour(28),fill=OURO)
    if t<T0-0.3 or True:
        pass
    # título grande no começo, depois vira faixa pequena
    if t<T0:
        a=ease(t/0.6); y=640
        ov=Image.new('RGBA',(W,H),(0,0,0,int(200*a))); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        for i,l in enumerate(S['titulo']):
            fo=arch(92); lw=larg(d,l.upper(),fo); d.text(((W-lw)/2,y+i*104),l.upper(),font=fo,fill=OURO if i==3 else PAPEL)
    else:
        d.text((70,150),'O TIME DOS ARTILHEIROS',font=arch(62),fill=PAPEL)
        d.text((70,226),'O maior goleador de cada posição',font=arch(36,500,90),fill=CINZA)
    for p in S['jogadores']:
        if t>=p['t']: card(d,FX0+p['x']*(FX1-FX0),FY0+p['y']*(FY1-FY0),p,t-p['t'],t-p['t'])
    bk=S['banco']
    if bk['t']<=t<S['fora']['t']:
        a=ease((t-bk['t'])/0.4); ov=Image.new('RGBA',(W,H),(0,0,0,int(246*a))); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        fo=arch(110); tx='O BANCO'; d.text(((W-larg(d,tx,fo))/2,420),tx,font=fo,fill=OURO)
        y=600
        for lab,itens,tt in bk['linhas']:
            if t>=tt:
                aa=ease((t-tt)/0.35); dx=int((1-aa)*60)
                d.text((90+dx,y),lab.upper(),font=cour(28),fill=OURO); yy=y+42
                for i,(nm,gl) in enumerate(itens):
                    fn=arch(46,850,70); d.text((90+dx,yy),nm.upper(),font=fn,fill=PAPEL)
                    fg=arch(40,600,80); gtx=gl if not gl.isdigit() else gl+' gols'; d.text((W-90-larg(d,gtx,fg)+dx,yy+4),gtx,font=fg,fill=CINZA)
                    yy+=56
                d.line([90,yy+8,W-90,yy+8],fill=LINHA,width=2)
            y+=42+56*len(itens)+30
        if bk.get('nota') and t>=bk['linhas'][-1][2]+0.8:
            fo=arch(30,500,90); words=bk['nota'].split(); l=''; yy=y+10
            for w_ in words:
                if larg(d,(l+' '+w_).strip(),fo)>W-180: d.text((90,yy),l,font=fo,fill=OURO); yy+=40; l=w_
                else: l=(l+' '+w_).strip()
            d.text((90,yy),l,font=fo,fill=OURO)
    fo_=S['fora']
    if fo_['t']<=t<S['total']['t']:
        a=ease((t-fo_['t'])/0.4); ov=Image.new('RGBA',(W,H),(0,0,0,int(215*a))); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        for i,l in enumerate(fo_['texto']):
            fo=arch(80 if i==0 else 64); d.text(((W-larg(d,l.upper(),fo))/2,780+i*110),l.upper(),font=fo,fill=PAPEL if i==0 else OURO)
    tot=S['total']
    if tot['t']<=t<S['cta']['t']:
        a=ease((t-tot['t'])/0.4); ov=Image.new('RGBA',(W,H),(0,0,0,int(215*a))); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        v=f"{cnt(tot['valor'],(t-tot['t'])/1.6):,}".replace(',','.'); fo=arch(260); d.text(((W-larg(d,v,fo))/2,700),v,font=fo,fill=OURO)
        fo2=arch(56,700,80); tx=tot['texto'].upper(); d.text(((W-larg(d,tx,fo2))/2,1000),tx,font=fo2,fill=PAPEL)
    c=S['cta']
    if t>=c['t']:
        a=ease((t-c['t'])/0.4); ov=Image.new('RGBA',(W,H),(0,0,0,int(225*a))); im.paste(Image.new('RGB',(W,H),PRETO),(0,0),ov); d=ImageDraw.Draw(im)
        for i,l in enumerate(c['texto']):
            fo=arch(96); d.text(((W-larg(d,l.upper(),fo))/2,760+i*110),l.upper(),font=fo,fill=PAPEL if i==0 else OURO)
        fo=cour(30); u='GALOMETRICS.COM.BR'; d.text(((W-larg(d,u,fo))/2,1080),u,font=fo,fill=CINZA)
    d.text((70,H-90),S['rodape'][:70],font=cour(18),fill=(90,88,84))
    pr.stdin.write(im.tobytes())
pr.stdin.close(); pr.wait(); os.replace(tmp,OUT); print(OUT)

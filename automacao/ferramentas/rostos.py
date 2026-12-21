"""Rosto de jogador em PNG padronizado (pedido do dono em 21/12/2026).
Uso: python3 rostos.py <fotos ou pasta> <pasta de saída>
Saída: <nome>.png, 800x800 transparente: fundo removido, rosto achado e posto sempre
no mesmo lugar e no mesmo tamanho (olhos na mesma altura), com ombros embaixo.
Também <nome>-circulo.png (avatar redondo com fundo Galo Metrics) para cards e Reels.
Foto com mais de um rosto ou sem rosto achado vai para a lista REVISAR."""
import sys, os, re, unicodedata
import numpy as np, cv2
from PIL import Image, ImageDraw
from rembg import remove, new_session
S=new_session('isnet-general-use'); W=800; FACE=300; CY=330
DET=cv2.CascadeClassifier(os.path.join(os.path.dirname(os.path.abspath(__file__)),'modelos','haarcascade_frontalface_default.xml'))
def slug(f):
    b=os.path.splitext(os.path.basename(f))[0]
    b=''.join(c for c in unicodedata.normalize('NFD',b.lower()) if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]+','-',b).strip('-')
def rosto(p):
    im=Image.open(p).convert('RGB'); s=max(im.size)
    if s<800: im=im.resize((round(im.width*800/s),round(im.height*800/s)),Image.LANCZOS)
    g=cv2.equalizeHist(cv2.cvtColor(np.array(im),cv2.COLOR_RGB2GRAY))
    F=DET.detectMultiScale(g,1.08,6,minSize=(max(40,im.width//12),)*2)
    if len(F)==0: F=DET.detectMultiScale(g,1.05,3,minSize=(max(30,im.width//16),)*2)   # foto antiga: busca mais solta
    if len(F)==0: return None,'sem rosto'
    F=sorted(F,key=lambda r:-r[2]*r[3]); x,y,w,h=F[0]
    aviso='mais de um rosto, usei o maior' if len(F)>1 and F[1][2]>0.6*w else ''
    cut=remove(im,session=S,post_process_mask=True)
    A=np.array(cut)[:,:,3]; n,lab=cv2.connectedComponents((A>24).astype(np.uint8),connectivity=8)
    k=lab[min(lab.shape[0]-1,y+h//2),x+w//2]
    if k: c4=np.array(cut); c4[:,:,3]=np.where(lab==k,A,0); cut=Image.fromarray(c4)   # só a pessoa do rosto
    r=FACE/h; c=cut.resize((round(cut.width*r),round(cut.height*r)),Image.LANCZOS)
    o=Image.new('RGBA',(W,W),(0,0,0,0)); o.paste(c,(round(W/2-(x+w/2)*r),round(CY-(y+h/2)*r)),c)
    return o,aviso
def circulo(o):
    bg=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(bg); d.ellipse((0,0,W-1,W-1),fill=(233,181,47,255)); d.ellipse((14,14,W-15,W-15),fill=(21,19,15,255))
    m=Image.new('L',(W,W),0); ImageDraw.Draw(m).ellipse((14,14,W-15,W-15),fill=255)
    a=Image.new('RGBA',(W,W),(0,0,0,0)); a.paste(o,(0,0),Image.fromarray(np.minimum(np.array(o.getchannel('A')),np.array(m))))
    bg.alpha_composite(a); return bg
if __name__=='__main__':
    ent=sys.argv[1:-1]; out=sys.argv[-1]; os.makedirs(out,exist_ok=True); fs=[]
    for e in ent: fs+= [os.path.join(e,f) for f in sorted(os.listdir(e))] if os.path.isdir(e) else [e]
    rev=[]
    for f in fs:
        if not f.lower().endswith(('.jpg','.jpeg','.png','.webp')): continue
        o,av=rosto(f); n=slug(f)
        if o is None: rev.append((n,av)); continue
        o.save(f'{out}/{n}.png'); circulo(o).save(f'{out}/{n}-circulo.png')
        if av: rev.append((n,av))
        print('ok',n,av)
    for n,a in rev: print('REVISAR',n,a)

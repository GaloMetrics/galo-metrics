"""Padroniza fotos de camisas do Galo (pedido do dono em 21/12/2026).
Uso: python3 camisas.py <pasta ou arquivos de entrada> <pasta de saída> [--mockup]
Saída: <ano>-<tipo>.png, 1080x1080 transparente, camisa recortada, centralizada,
mesma escala (cabe numa caixa de 860x860) e base alinhada. Com --mockup gera também
<ano>-<tipo>-mockup.png sobre o fundo padrão (preto Galo Metrics com sombra).
Revisar sempre o painel conferencia.png: foto de tecido ou de jogador não vira camisa."""
import sys, os, re, unicodedata
import numpy as np, cv2
from PIL import Image, ImageFilter
from rembg import remove, new_session
S=new_session('isnet-general-use'); W=1080; BOX=860
def nome(f):
    b=os.path.splitext(os.path.basename(f))[0]
    r=os.fsencode(b)
    try: b=r.decode('utf8')
    except UnicodeDecodeError: b=r.decode('cp437')   # zip do Windows
    b=re.sub(r'Atl.{1,2}tico Mineiro|Camisa','',b).strip()
    m=re.search(r'(18|19|20)\d\d',b); ano=m.group(0) if m else 'sem-ano'
    t=(b[:m.start()]+' '+b[m.end():]) if m else b
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn')
    t=re.sub(r'[^a-z0-9]+','-',t).strip('-') or 'casa'
    return f'{ano}-{t}'
def recorta(p):
    im=Image.open(p).convert('RGB'); s=max(im.size)
    if s<900: im=im.resize((round(im.width*900/s),round(im.height*900/s)),Image.LANCZOS)
    a=np.array(remove(im,session=S,post_process_mask=True))[:,:,3]
    a=np.where(a>24,a,0).astype(np.uint8)
    a=fundo_liso(np.array(im),a)
    n,lab,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8),8)   # só a maior peça (tira cabide, etiqueta solta)
    if n>1:
        k=1+int(np.argmax(st[1:,4])); keep=[i for i in range(1,n) if st[i,4]>=st[k,4]*0.08]
        a=np.where(np.isin(lab,keep),a,0).astype(np.uint8)
    rgba=np.dstack([np.array(im),a]); y,x=np.nonzero(a)
    if len(x)==0: return None,0
    c=Image.fromarray(rgba[y.min():y.max()+1,x.min():x.max()+1])
    return c,(a>0).mean()
def fundo_liso(rgb,a):
    """Fundo claro e liso (foto de loja): o recorte por IA come listras brancas. Aqui o fundo é achado
    pelo preenchimento a partir das bordas; tudo o que ele não alcança é camisa, inclusive listra branca."""
    h,w=a.shape; q=max(3,min(h,w)//60); rgb=rgb.copy(); rgb[:q]=rgb[q]; rgb[-q:]=rgb[-q-1]; rgb[:,:q]=rgb[:,q:q+1]; rgb[:,-q:]=rgb[:,-q-1:-q]   # ignora moldura fina
    bd=np.concatenate([rgb[0],rgb[-1],rgb[:,0],rgb[:,-1]]).astype(int)
    if ((bd.min(1)>232)&(np.ptp(bd,1)<12)).mean()<0.6: return a   # fundo não é claro e liso em 60% da borda: fica o recorte da IA
    g=cv2.GaussianBlur(rgb,(3,3),0); m=np.zeros((h+2,w+2),np.uint8)
    for y in range(0,h,max(1,h//40)):
        for x in (0,w-1):
            if not m[y+1,x+1] and g[y,x].min()>232: cv2.floodFill(g,m,(x,y),0,(2,2,2),(2,2,2),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    for x in range(0,w,max(1,w//40)):
        for y in (0,h-1):
            if not m[y+1,x+1] and g[y,x].min()>232: cv2.floodFill(g,m,(x,y),0,(2,2,2),(2,2,2),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    fg=(m[1:-1,1:-1]==0).astype(np.uint8)
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    if (a>0).mean()>0.9: a=np.where(cv2.dilate(fg,np.ones((9,9),np.uint8))>0,a,0)   # a IA devolveu o fundo inteiro: só vale perto da camisa
    u=np.maximum(a,fg*255).astype(np.uint8); y,xx=np.nonzero(u)
    if len(xx):   # listra branca aberta até a barra: fecha na horizontal (largura de uma listra) e tapa os buracos
        k=max(5,int((xx.max()-xx.min())*0.11)); b=(u>0).astype(np.uint8)
        b=cv2.copyMakeBorder(b,k,k,k,k,cv2.BORDER_CONSTANT,value=0)   # margem: o fechamento não pode colar a camisa na borda
        b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((1,k),np.uint8))
        f=b.copy(); mm=np.zeros((b.shape[0]+2,b.shape[1]+2),np.uint8); cv2.floodFill(f,mm,(0,0),1,0,0,4|cv2.FLOODFILL_FIXED_RANGE); b=(b|(1-f))[k:-k,k:-k]
        u=np.maximum(u,b*255).astype(np.uint8)
    return u
def padroniza(c):
    r=min(BOX/c.width,BOX/c.height); c=c.resize((round(c.width*r),round(c.height*r)),Image.LANCZOS)
    o=Image.new('RGBA',(W,W),(0,0,0,0)); o.paste(c,((W-c.width)//2,W-90-c.height),c); return o
def mockup(o):
    bg=Image.new('RGBA',(W,W),(21,19,15,255))
    g=np.zeros((W,W),np.uint8); cv2.ellipse(g,(W//2,W//2),(520,520),0,0,360,46,-1); g=cv2.GaussianBlur(g,(0,0),120)
    bg=Image.alpha_composite(bg,Image.fromarray(np.dstack([np.full((W,W,3),(233,181,47),np.uint8),g])))
    sh=Image.new('RGBA',(W,W),(0,0,0,0)); sh.putalpha(o.getchannel('A').point(lambda v:int(v*0.55)).filter(ImageFilter.GaussianBlur(18)))
    bg.alpha_composite(sh,(0,14)); bg.alpha_composite(o); return bg.convert('RGB')
if __name__=='__main__':
    args=[a for a in sys.argv[1:] if not a.startswith('--')]; out=args[-1]; ent=args[:-1]; os.makedirs(out,exist_ok=True)
    fs=[]
    for e in ent: fs+= [os.path.join(e,f) for f in sorted(os.listdir(e))] if os.path.isdir(e) else [e]
    usados={}; R=[]
    for f in fs:
        if not f.lower().endswith(('.jpg','.jpeg','.png','.webp')): continue
        n=nome(f); usados[n]=usados.get(n,0)+1; n=n if usados[n]==1 else f'{n}-{usados[n]}'
        c,ocup=recorta(f)
        if c is None: print('SEM RECORTE',f); continue
        o=padroniza(c); o.save(f'{out}/{n}.png',optimize=False)
        if '--mockup' in sys.argv: mockup(o).save(f'{out}/{n}-mockup.jpg',quality=92)
        R.append((n,ocup)); print(n, f'{ocup:.2f}')

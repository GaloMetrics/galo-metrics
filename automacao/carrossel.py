"""Carrossel de feed (várias imagens 1080x1350) no padrão Galo Metrics.
Uso: python3 automacao/carrossel.py <spec.json> <pasta_saida>   (rodar na raiz do repositório)
spec = {"kicker": "...", "escudo": ano, "rodape": "fonte curta", "slides": [ ... ]}
Tipos de slide:
  capa:     {"tipo":"capa","titulo":["linha","linha"],"sub":"frase curta","destaque":"1968"}
  texto:    {"tipo":"texto","titulo":["..."],"destaque":"3 x 2","texto":"parágrafo curto"}
  numeros:  {"tipo":"numeros","titulo":["..."],"numeros":[["186","jogos"],...],"texto":"opcional"}
  ranking:  {"tipo":"ranking","titulo":["..."],"linhas":[["Nome","valor","detalhe"],...]}
  jogo:     {"tipo":"jogo","titulo":["..."],"data":"19/12/1968","placar":["Galo","3","2","Iugoslávia"],
             "local":"Mineirão · 37.592 pessoas","gols":["Vaguinho 32'",...],"texto":"opcional"}
  escalacao:{"tipo":"escalacao","titulo":["..."],"nomes":["Mussula",...],"tecnico":"Yustrich"}
  cta:      {"tipo":"cta","titulo":["Qual cidade","você quer ver aqui?"],"texto":"Comenta aí..."}"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=R+'/automacao/fonts/'
S=json.load(open(sys.argv[1])); OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
def arch(sz,w=900,wd=62):
    x=ImageFont.truetype(F+'archivo.ttf',int(sz)); x.set_variation_by_axes([w,wd]); return x
def cour(sz): return ImageFont.truetype(F+'courier.ttf',int(sz))
W,H=1080,1350; OURO=(229,181,47); PAPEL=(244,241,234); CINZA=(142,140,134); PRETO=(18,18,17); TINTA=(23,23,20); LINHA=(52,50,46)
CRD=R+'/escudos/galo/'
def escudo(ano,hh):
    esc=None
    for fn in sorted(os.listdir(CRD)):
        m=fn[:-5].split('-')
        if len(m)==2 and int(m[0])<=ano<int(m[1]): esc=fn
    cr=Image.open(CRD+(esc or '2006-2026.webp')).convert('RGBA'); ww=int(cr.width*hh/cr.height)
    return cr.resize((ww,hh),Image.LANCZOS)

import io, re, math
def carrega(path):
    path=path if path.startswith('/') else R+'/'+path
    if path.endswith('.svg'):
        import cairosvg; return Image.open(io.BytesIO(cairosvg.svg2png(url=path,output_width=1400))).convert('RGB')
    return Image.open(path).convert('RGBA' if path.endswith(('.png','.webp')) else 'RGB')
def cobre(img,w,h):
    r=max(w/img.width,h/img.height); img=img.resize((int(img.width*r)+1,int(img.height*r)+1),Image.LANCZOS)
    x=(img.width-w)//2; y=(img.height-h)//2; return img.crop((x,y,x+w,y+h))
def crest(nome,hh):
    f=R+'/escudos/'+nome+('' if nome.endswith('.webp') else '.webp')
    if not os.path.exists(f): return None
    cr=Image.open(f).convert('RGBA'); ww=int(cr.width*hh/cr.height)
    if ww>hh*1.3: ww=int(hh*1.3); hh=int(cr.height*ww/cr.width)
    return cr.resize((ww,hh),Image.LANCZOS)
GEO=None
def mapa_br(w,h,uf=None,cidade=None,origem='Belo Horizonte, MG',pontos=None,zoom=None):
    import cairocffi as cairo
    global GEO
    if GEO is None: GEO=json.load(open(R+'/data/galo.json'))['geo']
    br=GEO['br']; sc=min(w/br['w'],h/br['h']); ox=(w-br['w']*sc)/2; oy=(h-br['h']*sc)/2
    if zoom:
        xs=[float(a) for a in re.findall(r'(-?[\d.]+),',br['uf'][zoom])]; ys=[float(b) for b in re.findall(r',(-?[\d.]+)',br['uf'][zoom])]
        x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); pad=12; sc=min(w/(x1-x0+2*pad),h/(y1-y0+2*pad))
        ox=(w-(x1-x0)*sc)/2-x0*sc; oy=(h-(y1-y0)*sc)/2-y0*sc
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(surf)
    def path(dd):
        for cmd,xs,ys in re.findall(r'([MLZ])\s*(?:(-?[\d.]+),(-?[\d.]+))?',dd):
            if cmd=='Z': c.close_path()
            elif cmd=='M': c.move_to(ox+float(xs)*sc,oy+float(ys)*sc)
            else: c.line_to(ox+float(xs)*sc,oy+float(ys)*sc)
    for k,dd in br['uf'].items():
        path(dd)
        if k==uf: c.set_source_rgba(229/255,181/255,47/255,.28)
        else: c.set_source_rgb(36/255,35/255,31/255)
        c.fill_preserve(); c.set_source_rgb(.30,.29,.27); c.set_line_width(1.2 if not zoom else 2); c.stroke()
    P=lambda nm:(ox+GEO['cidades'][nm]['bx']*sc,oy+GEO['cidades'][nm]['by']*sc)
    if pontos:
        for nm,n in pontos.items():
            if nm in GEO['cidades'] and 'bx' in GEO['cidades'][nm]:
                x,y=P(nm); c.arc(x,y,min(28,max(3 if zoom else 2.5,math.sqrt(n)*(1.4 if zoom else 0.6))),0,6.3); c.set_source_rgba(244/255,241/255,234/255,.28); c.fill()
    if cidade and origem:
        (x0,y0),(x1,y1)=P(origem),P(cidade); c.set_dash([6,6]); c.set_line_width(3); c.set_source_rgb(229/255,181/255,47/255)
        c.move_to(x0,y0); c.line_to(x1,y1); c.stroke(); c.set_dash([])
        c.arc(x0,y0,9,0,6.3); c.set_source_rgb(244/255,241/255,234/255); c.fill()
    if cidade:
        x1,y1=P(cidade); c.arc(x1,y1,22,0,6.3); c.set_source_rgba(229/255,181/255,47/255,.3); c.fill(); c.arc(x1,y1,11,0,6.3); c.set_source_rgb(229/255,181/255,47/255); c.fill()
    buf=io.BytesIO(); surf.write_to_png(buf); buf.seek(0); return Image.open(buf).convert('RGBA'), (P(cidade) if cidade else None), (P(origem) if cidade and origem else None)

N=len(S['slides'])
for idx,sl in enumerate(S['slides']):
    im=Image.new('RGB',(W,H),PRETO); d=ImageDraw.Draw(im)
    def esp(xy,t,fo,fill,sp=0):
        x,y=xy
        for ch in t: d.text((x,y),ch,font=fo,fill=fill); x+=d.textlength(ch,font=fo)+sp
        return x
    def larg(t,fo,sp=0): return sum(d.textlength(ch,font=fo) for ch in t)+sp*max(0,len(t)-1)
    def quebra(t,fo,w):
        ls=[]; l=''
        for p in t.split():
            if larg((l+' '+p).strip(),fo)<=w: l=(l+' '+p).strip()
            else: ls.append(l); l=p
        return ls+[l] if l else ls
    def paragrafo(t,y,sz=44,cor=PAPEL,w=W-120):
        fo=arch(sz,500,90)
        for l in quebra(t,fo,w): d.text((60,y),l,font=fo,fill=cor); y+=int(sz*1.28)
        return y
    t=sl['tipo']; ano=sl.get('escudo',S.get('escudo',9999)); FIM=H-150
    if sl.get('fundo'):
        bg=cobre(carrega(sl['fundo']).convert('RGB'),W,H)
        from PIL import ImageEnhance
        bg=ImageEnhance.Brightness(bg).enhance(0.55); grad=Image.linear_gradient('L').resize((W,H)); bg=Image.composite(Image.new('RGB',(W,H),PRETO),bg,grad.point(lambda v:min(255,int(v*1.25))))
        im.paste(bg,(0,0)); d=ImageDraw.Draw(im)
    if t=='capa' and sl.get('foto'):
        src=carrega(sl['foto']).convert('RGB')
        fh=int(H*0.56)
        if sl.get('foto_largura'): fh=min(int(H*0.6),int(W*src.height/src.width))
        ph=cobre(src,W,fh).filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
        if sl.get('pb',True): ph=ph.convert('L').convert('RGB')
        im.paste(ph,(0,0)); grad=Image.linear_gradient('L').resize((W,fh)).point(lambda v:max(0,int((v-110)*1.75)))
        im.paste(Image.new('RGB',(W,fh),PRETO),(0,0),grad); d=ImageDraw.Draw(im)
        y=fh-40; esp((60,y),S['kicker'].upper(),cour(28),OURO,4); y+=60
        tsz=170
        while max(larg(l.upper(),arch(tsz)) for l in sl['titulo'])>W-120 or (fh+20+len(sl['titulo'])*tsz*0.92>H-200): tsz-=4
        for l in sl['titulo']: d.text((60,y),l.upper(),font=arch(tsz),fill=PAPEL); y+=int(tsz*0.92)
        y+=20
        if sl.get('sub'): y=paragrafo(sl['sub'],y,40,CINZA)
        esp((W-60-larg('ARRASTE >>',cour(26),3),H-170),'ARRASTE >>',cour(26),OURO,3)
    elif t=='capa' or t=='cta':
        cr=escudo(ano,300 if t=='capa' else 260); im.paste(cr,((W-cr.width)//2 if t=='cta' else W-60-cr.width,80 if t=='capa' else 110),cr)
        y=430 if t=='capa' else 420
        if t=='capa': esp((60,96),S['kicker'].upper(),cour(28),OURO,4)
        if sl.get('destaque') and not sl.get('destaque_depois'):
            fd=arch(260)
            while larg(sl['destaque'],fd)>W-120: fd=arch(fd.size-10)
            d.text((60,y-30),sl['destaque'],font=fd,fill=OURO); y+=fd.size-10
        tsz=110
        while max(larg(l.upper(),arch(tsz)) for l in sl['titulo'])>W-120: tsz-=4
        for l in sl['titulo']:
            x=60 if t=='capa' else (W-larg(l.upper(),arch(tsz)))//2
            d.text((x,y),l.upper(),font=arch(tsz),fill=PAPEL); y+=int(tsz*0.95)
        if sl.get('destaque') and sl.get('destaque_depois'):
            fd=arch(240)
            while larg(sl['destaque'].upper(),fd)>W-120: fd=arch(fd.size-8)
            d.text((60,y-10),sl['destaque'].upper(),font=fd,fill=OURO); y+=int(fd.size*0.95)
        y+=24
        if sl.get('sub'): y=paragrafo(sl['sub'],y+10,44,CINZA)
        if t=='cta' and sl.get('texto'):
            fo=arch(48,500,90)
            for l in quebra(sl['texto'],fo,W-160): d.text(((W-larg(l,fo))//2,y),l,font=fo,fill=CINZA); y+=62
        if t=='capa': esp((60,FIM-10),'ARRASTA PARA O LADO >>',cour(26),OURO,3)
    else:
        esp((60,64),S['kicker'].upper(),cour(24),OURO,4)
        cr=escudo(ano,120); im.paste(cr,(W-60-cr.width,52),cr)
        tsz=88
        while max(larg(l.upper(),arch(tsz)) for l in sl['titulo'])>W-60-60-cr.width-30: tsz-=4
        y=104
        for l in sl['titulo']: d.text((60,y),l.upper(),font=arch(tsz),fill=PAPEL); y+=int(tsz*0.95)
        y=max(y,190)+22; d.line([60,y,W-60,y],fill=LINHA,width=2); y+=34
        if sl.get('imagem') and t in ('texto','numeros'):
            ih=sl.get('imagem_altura',520); img=carrega(sl['imagem'])
            if sl.get('imagem_pb'): img=img.convert('L').convert('RGBA' if img.mode=='RGBA' else 'RGB')
            if sl.get('imagem_inteira'):
                r=min((W-120)/img.width,ih/img.height); img=img.resize((int(img.width*r),int(img.height*r)),Image.LANCZOS)
                im.paste(img,((W-img.width)//2,y),img if img.mode=='RGBA' else None)
            else:
                img=cobre(img.convert('RGB'),W-120,ih); im.paste(img,(60,y))
            y+=ih+12
            if sl.get('legenda'): esp((60,y),sl['legenda'].upper(),cour(20),CINZA,2); y+=40
            y+=16
        if t=='texto':
            if sl.get('destaque'):
                fd=arch(200)
                while larg(sl['destaque'],fd)>W-120: fd=arch(fd.size-10)
                d.text((60,y-10),sl['destaque'],font=fd,fill=OURO); y+=fd.size+20
            paragrafo(sl['texto'],y,sl.get('tamanho',54 if not sl.get('imagem') else 42))
        elif t=='numeros':
            Nn=sl['numeros']; cols=2 if len(Nn)>1 else 1; cw=(W-120)/cols; ch=190
            for i,(v,r) in enumerate(Nn):
                cx=60+(i%cols)*cw; cy=y+(i//cols)*(ch+14); bg=PAPEL if (i%cols+i//cols)%2==0 else CINZA; fg=TINTA if bg==PAPEL else (255,255,255)
                if i==0 and sl.get('ouro_primeiro'): bg=OURO; fg=TINTA
                d.rectangle([cx,cy,cx+cw-14,cy+ch],fill=bg); fv=arch(120)
                while larg(str(v),fv)>cw-60: fv=arch(fv.size-6)
                d.text((cx+22,cy+14),str(v),font=fv,fill=fg); esp((cx+24,cy+ch-42),r.upper(),cour(22),fg,2)
            y+=((len(Nn)+cols-1)//cols)*(ch+14)+24
            if sl.get('texto'): paragrafo(sl['texto'],y,46)
        elif t=='ranking':
            L=sl['linhas']; row=min(96,(FIM-y)//len(L))
            for i,x in enumerate(L):
                yy=y+i*row; cor=OURO if i==0 else PAPEL
                d.text((60,yy+6),f'{i+1:02d}',font=arch(42),fill=OURO if i==0 else CINZA)
                d.text((140,yy+2),x[0].upper(),font=arch(44,800,80),fill=cor)
                if len(x)>2 and x[2]: d.text((140+larg(x[0].upper(),arch(44,800,80))+18,yy+22),x[2],font=cour(20),fill=CINZA)
                vw=larg(str(x[1]),arch(60)); d.text((W-60-vw,yy-4),str(x[1]),font=arch(60),fill=cor)
                d.line([60,yy+row-8,W-60,yy+row-8],fill=LINHA,width=1)
            if sl.get('texto'): paragrafo(sl['texto'],y+len(L)*row+20,36,CINZA)
        elif t=='jogo':
            esp((60,y),sl['data'].upper(),cour(30),CINZA,3); y+=60
            a,ga,gb,b=sl['placar']; fn=arch(70); fs=arch(200)
            if sl.get('escudos'):
                for k,nm in enumerate(sl['escudos']):
                    cr=escudo(int(nm),120) if str(nm).isdigit() else crest(nm,120)
                    if cr: im.paste(cr,(60 if k==0 else W-60-cr.width,y-10),cr)
                y+=70
            d.text((60,y+60),a.upper(),font=fn,fill=OURO); bw=larg(b.upper(),fn); 
            sc=f'{ga} x {gb}'; d.text(((W-larg(sc,fs))//2,y+180),sc,font=fs,fill=PAPEL)
            d.text((W-60-bw,y+60),b.upper(),font=fn,fill=PAPEL); y+=420
            esp((60,y),sl['local'].upper(),cour(24),CINZA,2); y+=56
            for gl in sl.get('gols',[]): d.text((60,y),gl.lstrip('★ '),font=arch(44,700,80),fill=OURO if gl.startswith('★') else PAPEL); y+=58
            if sl.get('texto'): paragrafo(sl['texto'],y+20,42,CINZA)
        elif t=='mapa':
            mh=sl.get('altura',640); mp,pc,po=mapa_br(W-120,mh,sl.get('uf'),sl.get('cidade'),sl.get('origem','Belo Horizonte, MG'),sl.get('pontos'),sl.get('zoom'))
            im.paste(mp,(60,y),mp)
            if pc and sl.get('rotulo'):
                fo=arch(40); lx=60+pc[0]+30; lx=min(lx,W-60-larg(sl['rotulo'].upper(),fo)); d.text((lx,y+pc[1]-24),sl['rotulo'].upper(),font=fo,fill=OURO)
            if po and sl.get('rotulo_origem'):
                fo2=arch(36); tx_=sl['rotulo_origem'].upper(); d.text(((60+po[0]-24-larg(tx_,fo2)) if sl.get('origem_esquerda') else (60+po[0]+16),y+po[1]-(22 if sl.get('origem_esquerda') else 46)),tx_,font=fo2,fill=PAPEL)
            y+=mh+20
            if sl.get('texto'): paragrafo(sl['texto'],y,40)
        elif t=='escudos':
            L=sl['itens']; row=min(150,(FIM-y)//len(L))
            for i,(esc_,nm,a,b) in enumerate(L):
                yy=y+i*row; cr=crest(esc_,row-36)
                if cr: im.paste(cr,(60+(row-36-cr.width)//2,yy+4),cr)
                d.text((60+row,yy+2),nm.upper(),font=arch(46,800,80),fill=PAPEL); esp((60+row,yy+60),b.upper(),cour(24),CINZA,2)
                vw=larg(a,arch(58)); d.text((W-60-vw,yy+4),a,font=arch(58),fill=OURO)
                d.line([60,yy+row-12,W-60,yy+row-12],fill=LINHA,width=1)
        elif t=='estadios':
            L=sl['itens']; row=min(230,(FIM-y)//len(L))
            for i,it in enumerate(L):
                yy=y+i*row; cx,cy=86,yy+34
                d.ellipse([cx-22,cy-22,cx+22,cy+22],fill=OURO); d.polygon([(cx-17,cy+12),(cx+17,cy+12),(cx,cy+46)],fill=OURO); d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=PRETO)
                fo=arch(50,800,80); nm=it['nome'].upper()
                while larg(nm,fo)>W-60-140-170: fo=arch(fo.size-3,800,80)
                d.text((140,yy),nm,font=fo,fill=PAPEL)
                yl=yy+64
                for ln in [it.get('endereco',''),it.get('detalhe','')]:
                    if ln:
                        for l2 in quebra(ln,arch(32,500,90),W-140-200): d.text((140,yl),l2,font=arch(32,500,90),fill=CINZA); yl+=40
                v=str(it['jogos']); vw=larg(v,arch(80)); d.text((W-60-vw,yy-6),v,font=arch(80),fill=OURO); esp((W-60-larg('JOGOS',cour(20),2),yy+86),'JOGOS',cour(20),CINZA,2)
                d.line([60,yy+row-16,W-60,yy+row-16],fill=LINHA,width=1)
            if sl.get('texto'): paragrafo(sl['texto'],y+len(L)*row+10,38,CINZA)
        elif t=='escalacao':
            n=sl['nomes']; col=(W-120)//2
            for i,nm in enumerate(n):
                cx=60+(i%2)*col; cy=y+(i//2)*92
                num=sl.get('numeros_camisa'); ox=70 if num else 0
                if num: d.text((cx,cy),str(num[i]),font=arch(36),fill=CINZA)
                fo=arch(44,800,80)
                while larg(nm.upper(),fo)>col-10-ox: fo=arch(fo.size-2,800,80)
                d.text((cx+ox,cy-2),nm.upper(),font=fo,fill=OURO if nm in sl.get('destaques',[]) else PAPEL)
            yy=y+((len(n)+1)//2)*92+20
            if sl.get('tecnico'): esp((60,yy),'TÉCNICO',cour(24),CINZA,3); d.text((60,yy+36),sl['tecnico'].upper(),font=arch(52),fill=OURO); yy+=110
            if sl.get('nota'): paragrafo(sl['nota'],yy,36,CINZA)
    d.line([60,H-120,W-60,H-120],fill=LINHA,width=2)
    u='GALOMETRICS.COM.BR'; wu=larg(u,cour(26),3)+30; d.rectangle([W-60-wu,H-100,W-60,H-56],fill=OURO); esp((W-60-wu+15,H-92),u,cour(26),TINTA,3)
    rod=sl.get('rodape',S.get('rodape','')); pg=f'{idx+1}/{N}'
    tx=pg+('  ·  '+rod if rod else '')
    while larg(tx,cour(20),1)>W-120-wu-30: tx=tx[:-2]
    esp((60,H-90),tx,cour(20),CINZA,1)
    im.save(f'{OUT}/{idx+1:02d}.png')
print(OUT, N)

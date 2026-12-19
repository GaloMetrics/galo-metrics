import base64, json, sys
sys.path.insert(0,'.'); from logo import svg as logo_svg
R='/home/claude/galo-metrics/'
b64=lambda p,m: f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=json.load(open('eleven_words.json'))
out=[]
for i,w in enumerate(W):
    if w['text'].lower().startswith('galometrics'):
        out.append({'t':w['start'],'d':W[-1]['end']-w['start'],'p':'GALOMETRICS.COM.BR'}); break
    out.append({'t':w['start'],'d':round(w['end']-w['start'],3),'p':w['text']})
s=open('template.html').read()
rep={'__WORDS__':json.dumps(out,ensure_ascii=False),'__NARR_URL__':b64('narracao-eleven.mp3','audio/mpeg'),
 '__HINO__':b64('../hino46.mp3','audio/mpeg'),'__ESC__':b64(R+'escudos/galo/1960-1970.webp','image/webp'),
 '__FONT__':b64('/tmp/fnt/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2','font/woff2'),
 '__LOGO_SVG__':json.dumps(logo_svg(largura=330))}
for k,v in rep.items(): s=s.replace(k,v)
dst=sys.argv[1] if len(sys.argv)>1 else 'galo-iugoslavia-1968-ep1.html'
open(dst,'w').write(s); print(dst,len(s)//1024,'KB')

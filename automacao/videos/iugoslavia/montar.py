"""Monta galo-iugoslavia-1968-animacao.html (arquivo único) a partir de template.html."""
import base64, json, sys
R='/home/claude/galo-metrics/'
b64=lambda p,m: f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
W=json.load(open('narracao.palavras.json'))
out=[]; i=0
while i<len(W):
    w=W[i]
    if w['p'].lower()=='galometrics':
        last=W[-1]; out.append({'t':w['t'],'d':last['t']+last['d']-w['t'],'p':'GALOMETRICS.COM.BR'}); break
    out.append({'t':round(w['t'],3),'d':round(w['d'],3),'p':w['p'].replace('Em 1968','EM 1968')}); i+=1
s=open('template.html').read()
s=s.replace('__WORDS__',json.dumps(out,ensure_ascii=False))
s=s.replace('__NARR__',b64('narracao.mp3','audio/mpeg')).replace('__HINO__',b64('hino46.mp3','audio/mpeg'))
s=s.replace('__ESC__',b64(R+'escudos/galo/1960-1970.webp','image/webp')).replace('__LOGO__',b64(R+'escudos/logo-gm-branco.webp','image/webp'))
dst=sys.argv[1] if len(sys.argv)>1 else 'galo-iugoslavia-1968-animacao.html'
open(dst,'w').write(s); print(dst, len(s)//1024,'KB')

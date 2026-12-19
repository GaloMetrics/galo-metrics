import base64, json, sys
R='/home/claude/galo-metrics/'
b64=lambda p,m: f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
spec=json.load(open(sys.argv[1])); s=open('template.html').read()
for k,v in {'__SPEC__':json.dumps(spec,ensure_ascii=False),'__FONT__':b64('/tmp/fnt/node_modules/@fontsource/oswald/files/oswald-latin-700-normal.woff2','font/woff2'),
  '__ESC__':b64(R+'escudos/galo/2006-2026.webp','image/webp'),'__HINO__':b64(R+'automacao/videos/iugoslavia/hino46.mp3','audio/mpeg')}.items(): s=s.replace(k,v)
open(sys.argv[2],'w').write(s); print(sys.argv[2])

"""Narração com edge-tts (vozes neurais pt-BR). Uso: python3 automacao/videos/narrar.py texto.txt saida.mp3 [voz] [velocidade]
Gera também saida.srt com o tempo de cada palavra (para legenda). Neste ambiente usa o certificado do proxy."""
import sys, os, asyncio, ssl, json
CA='/root/.ccr/ca-bundle.crt'
if os.path.exists(CA):
    import certifi; certifi.where=lambda: CA
    _orig=ssl.create_default_context
    def _ctx(*a,**k):
        c=_orig(*a,**k); c.load_verify_locations(CA); return c
    ssl.create_default_context=_ctx
import edge_tts
txt=open(sys.argv[1]).read().strip(); out=sys.argv[2]
voz=sys.argv[3] if len(sys.argv)>3 else 'pt-BR-AntonioNeural'; vel=sys.argv[4] if len(sys.argv)>4 else '+12%'
async def main():
    com=edge_tts.Communicate(txt,voz,rate=vel,boundary='WordBoundary'); pal=[]
    with open(out,'wb') as f:
        async for ch in com.stream():
            if ch['type']=='audio': f.write(ch['data'])
            elif ch['type']=='WordBoundary': pal.append({'t':ch['offset']/1e7,'d':ch['duration']/1e7,'p':ch['text']})
    json.dump(pal,open(out.rsplit('.',1)[0]+'.palavras.json','w'),ensure_ascii=False)
asyncio.run(main()); print(out)

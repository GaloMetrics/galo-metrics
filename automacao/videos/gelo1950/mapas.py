"""Gera mapas.js com os mapas reais do dossiê (assets/gelo-mapa-voo.svg e gelo-mapa-europa.svg), sem pontos, nomes de cidade e rota,
recoloridos para a série (voo em papel/sépia, Europa escura). Uso: python3 mapas.py"""
import re,os,json
os.chdir(os.path.dirname(os.path.abspath(__file__))); R='../../../assets/'
def limpa(f,cores):
    s=open(R+f).read(); s=s[s.index('>')+1:s.rindex('</svg>')]
    s=re.sub(r'<circle[^>]*/>','',s)
    s=re.sub(r'<text[^>]*fill="#(f4f1ea|171714)"[^>]*>[^<]*</text>','',s)
    s=re.sub(r'<path[^>]*fill="none" stroke="#f4f1ea"[^>]*/>','',s)
    for a,b in cores.items(): s=s.replace(a,b)
    return s.replace('`','')
voo=limpa('gelo-mapa-voo.svg',{'fill="#171714"':'fill="#efe2bd"','fill="#24231f"':'fill="#d9c08a"','stroke="#3e3c37"':'stroke="#8f6339"','fill="#4a4128"':'fill="#c9a24a"','stroke="#c9a54a"':'stroke="#6d4a2a"','stroke="#3a3834"':'stroke="#cdb98a"','fill="#c9a54a"':'fill="#6d4a2a"'})
eur=limpa('gelo-mapa-europa.svg',{})
open('mapas.js','w').write('const MAPA_VOO=`'+voo+'`;\nconst MAPA_EUR=`'+eur+'`;\n'); print(len(voo)//1024,len(eur)//1024,'KB')

"""Junta as duas metades do render com hino (0.14) e efeitos (0.18): sai a base sem voz.
Uso: python3 base.py parteA.mp4 parteB.mp4 saida.mp4"""
import sys,subprocess,os,tempfile
d=os.path.dirname(os.path.abspath(__file__)); R=d+'/../../..'; a,b,o=sys.argv[1:4]; DUR=61.6
tmp=tempfile.mkdtemp(); lst=tmp+'/l.txt'; open(lst,'w').write(f"file '{a}'\nfile '{b}'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',tmp+'/v.mp4'],check=True)
subprocess.run(['python3',d+'/../sfx.py',d+'/sfx.json',tmp+'/s.wav',str(DUR)],check=True,stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg','-v','error','-y','-i',tmp+'/v.mp4','-i',R+'/automacao/audio/hino-base.mp3','-i',tmp+'/s.wav','-filter_complex',
 f'[1:a]volume=0.14,atrim=0:{DUR},afade=t=out:st={DUR-2}:d=2[h];[2:a]volume=0.18[s];[h][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[x]',
 '-map','0:v','-map','[x]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',o],check=True)
print(o)

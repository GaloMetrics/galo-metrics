"""render.py html saida.mp4 ini fim [fps]  |  render.py html pasta --still t1,t2"""
import sys,subprocess,os
from playwright.sync_api import sync_playwright
h,o=sys.argv[1:3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920})
    g.on('pageerror',lambda e:print('ERRO',e)); g.goto('file://'+h); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    shot=lambda t:(g.evaluate(f'renderAt({t})'),g.screenshot(type='jpeg',quality=92))[1]
    if sys.argv[3]=='--still':
        for t in map(float,sys.argv[4].split(',')):
            for k in range(16): g.evaluate(f'renderAt({max(0,t-.8+k*.05)})')
            open(f'{o}/{t:05.2f}.jpg','wb').write(shot(t))
    else:
        i,f=int(sys.argv[3]),int(sys.argv[4])
        for k in range(max(0,i-30),i): g.evaluate(f'renderAt({k/30})')
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        for k in range(i,f): ff.stdin.write(shot(k/30))
        ff.stdin.close(); ff.wait()

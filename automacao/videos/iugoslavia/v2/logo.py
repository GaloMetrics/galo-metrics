"""Logo Galo Metrics em vetor (redesenho limpo do logo-gm: estrela, GM e o f), sem desfoque nem torto."""
import math
def estrela(cx,cy,R,r):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=R if i%2==0 else r
        pts.append(f"{cx+rr*math.cos(a):.2f},{cy+rr*math.sin(a):.2f}")
    return "M"+" L".join(pts)+"Z"
G="M0 39 H23.6 V64 H15 V47.8 H8.7 V106.6 H15 V90.6 H11.8 V83 H23.6 V115.3 H0Z"
M="M28.3 39 H39.7 L44.3 61.6 L48.9 39 H60.3 V115.3 H52 V67 L48 83 H40.6 L36.6 67 V115.3 H28.3Z"
F="M66.2 115.3 H71.4 V100.3 H75.6 V96.2 H71.4 V94.6 Q71.4 93 73.2 93 H76.6 V89 H72.6 Q66.2 89 66.2 95.4 V96.2 H63.6 V100.3 H66.2Z"
def svg(cor='#fbf6ea',estrela_cor='#e5b52f',largura=300):
    s=estrela(30.15,18.2,17.2,7.0)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -1 82 118" width="{largura}" role="img" aria-label="Galo Metrics">'
            f'<path d="{s}" fill="{estrela_cor}"/><path d="{G}" fill="{cor}"/><path d="{M}" fill="{cor}"/><path d="{F}" fill="{cor}"/></svg>')
if __name__=='__main__':
    open('/home/claude/galo-metrics/escudos/logo-gm-vetor-claro.svg','w').write(svg())
    open('/home/claude/galo-metrics/escudos/logo-gm-vetor-escuro.svg','w').write(svg('#171512','#e5b52f'))
    print('ok')

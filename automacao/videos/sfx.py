"""Efeitos sonoros leves sintetizados (sem baixar nada): whoosh, pop, tick, impacto, carimbo, brilho.
Uso: python3 automacao/videos/sfx.py eventos.json saida.wav duracao
eventos = [[tempo, "tipo", volume], ...]"""
import json, sys, numpy as np, wave
SR=44100
def env(n,a=0.005,r=0.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-t/max(r,1e-4)); return e
def noise(n): return np.random.default_rng(7).standard_normal(n)
def lp(x,a):  # passa-baixa simples
    y=np.zeros_like(x); s=0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def whoosh(d=0.45):
    n=int(SR*d); x=noise(n); t=np.arange(n)/n
    # filtro que abre e fecha: mistura de passa-baixa com cortes diferentes
    y=lp(x,0.02)*(1-t)+lp(x,0.12)*t; e=np.sin(np.pi*t)**2; return y*e*3
def pop(d=0.12,f=900):
    n=int(SR*d); t=np.arange(n)/SR; fr=f*np.exp(-t*18); ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*env(n,0.002,0.035)
def tick():
    n=int(SR*0.03); return noise(n)*env(n,0.0005,0.004)*0.6
def impacto(d=0.9):
    n=int(SR*d); t=np.arange(n)/SR; fr=110*np.exp(-t*4)+40; ph=2*np.pi*np.cumsum(fr)/SR
    return (np.sin(ph)*env(n,0.003,0.28)+lp(noise(n),0.05)*env(n,0.001,0.06)*2)
def carimbo():
    n=int(SR*0.25); t=np.arange(n)/SR; return (lp(noise(n),0.08)*3+np.sin(2*np.pi*70*t))*env(n,0.001,0.05)
def brilho():
    n=int(SR*1.2); t=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f*t)*(0.6**i) for i,f in enumerate([1318.5,1975.5,2637]))
    return s*env(n,0.004,0.35)*0.5
GEN={'whoosh':whoosh,'pop':pop,'pop_grave':lambda:pop(0.16,520),'tick':tick,'impacto':impacto,'carimbo':carimbo,'brilho':brilho}
ev=json.load(open(sys.argv[1])); dur=float(sys.argv[3]); out=np.zeros(int(SR*dur)+SR)
cache={}
for t,tipo,vol in ev:
    if tipo not in cache: cache[tipo]=GEN[tipo]()
    s=cache[tipo]; i=int(t*SR); out[i:i+len(s)]+=s[:len(out)-i]*vol
out=out/ max(1e-9,np.abs(out).max())*0.9
pcm=(np.clip(out,-1,1)*32767).astype('<i2')
w=wave.open(sys.argv[2],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close(); print(sys.argv[2])

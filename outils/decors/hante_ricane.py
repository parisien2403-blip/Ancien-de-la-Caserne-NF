# (10.647) Le rire malsain de la Dame quand elle glisse vers sa chambre, à la toute fin. Deux vrais rires de femme (CC0, freesound 118487 « FemaleLaughing » de morningfrost et 72695 « laugh5_woman » de sagetyrtle, par ESC-50), mono 44,1 kHz : r1.wav, r3.wav ; ralentis, dédoublés, portés par un écho de caverne ; sort ricane.wav
import numpy as np, wave
sr=44100; r=np.random.default_rng(5)
def lit(f): w=wave.open(f); return np.frombuffer(w.readframes(-1),'<i2').astype(float)/32768
def filt(x,a,b): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr)+1e-3; return np.fft.irfft(X/np.sqrt(1+(a/f)**6)/np.sqrt(1+(f/b)**4),len(x))
def conv(x,h): N=len(x)+len(h); return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)
def prise(x,d,f,v0,v1,trem=.0):   # un morceau rejoué plus lentement, qui traîne de v0 à v1
    s=x[int(d*sr):int(f*sr)].copy(); u=int(.012*sr); s[:u]*=np.linspace(0,1,u); s[-5*u:]*=np.linspace(1,0,5*u); n=int(len(s)/((v0+v1)/2)); t=np.arange(n)/n; v=(v0+(v1-v0)*t)*(1+trem*np.sin(2*np.pi*4.6*np.arange(n)/sr)); p=np.cumsum(v); p=p[p<len(s)-1]
    y=np.interp(p,np.arange(len(s)),s); return y/np.abs(y).max()
A,B=[filt(lit(f),170,6000) for f in ('r1.wav','r3.wav')]
T=9.0; dry=np.zeros(int(T*sr))
def pose(y,t,k): i=int(t*sr); m=min(len(y),len(dry)-i); dry[i:i+m]+=y[:m]*k
for de,k in ((1.,1.),(.955,.38)):   # deux voix presque pareilles dans la même gorge
    e=0 if de==1 else .021
    pose(prise(B,3.05,3.95,.84*de,.76*de),.20+e,.42*k); pose(prise(B,.38,2.25,.82*de,.70*de,.02),1.45+e,.80*k)
    pose(prise(A,.88,2.56,.80*de,.64*de,.03),4.05+e,1.*k); pose(prise(A,.88,2.56,.66*de,.48*de,.05),6.35+e,.86*k)
g=prise(A,.88,2.56,.40,.31); pose(filt(g,90,900),5.9,.34)   # et une troisième, tout en bas
n=int(3.6*sr); t=np.arange(n)/sr; O=[]
for c in (0,1):
    b=sum(filt(r.normal(0,1,n),60,fc)*np.exp(-t/d)*q for fc,d,q in ((800,1.0,1.6),(2200,.68,1.),(5000,.28,.6))); b*=np.clip(t/.05,0,1); b/=np.sqrt((b**2).sum()); h=b*.24
    for k,(q,a) in enumerate(((.37,.46),(.74,.33),(1.13,.23),(1.6,.15),(2.1,.09))): i=int((q+(.017 if (k+c)%2 else 0))*sr); m=int(.05*sr); e=filt(r.normal(0,1,m),60,3200/(1+k*.5))*np.exp(-np.arange(m)/sr/.010); h[i:i+m]+=a*e/np.sqrt((e**2).sum())
    L=len(dry)+n; w=conv(dry,h)[:L]; av=conv(dry[::-1],b)[:L][::-1]   # l'écho qui arrive AVANT le rire
    av=np.r_[av[n:],np.zeros(n)]; O.append(np.r_[dry,np.zeros(n)]*.90+w*.62+av*.07)
o=np.stack(O,1)[:int(11.9*sr)]; o/=np.abs(o).max()/.89; z=int(1.6*sr); o[-z:]*=np.linspace(1,0,z)[:,None]**1.4
w=wave.open('ricane.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((o*32767).astype('<i2').tobytes())

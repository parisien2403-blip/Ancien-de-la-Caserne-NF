# (10.646) Le bruit d'écriture des mots de sang : de vrais froissements de papier (paper_01..04, 100-CC0-SFX, CC0), convertis en p1..p4.wav mono 44,1 kHz dans le dossier courant, coupés fin et rejoués au rythme d'une main qui écrit ; sort e1..e3.wav, à passer en mp3
import numpy as np, wave
SR=44100
def lit(f): w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
def bande(x,a,b,p=1.6):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)+1e-3; return np.fft.irfft(F/(1+(a/f)**(2*p))/(1+(f/b)**(2*p)),len(x))
P=[lit(f'p{i}.wav') for i in (1,2,3,4)]
def grain(g,n):   # la matière : du vrai papier froissé, coupé fin, étalé, puis égalisé pour ne garder que son grain
    o=np.zeros(n+4000); k=0
    while k<n:
        p=P[g.integers(4)]; m=2200; 
        for _ in range(20):
            i=g.integers(0,len(p)-m); s=p[i:i+m]; r=np.sqrt((s*s).mean())
            if r>.004: break
        o[k:k+m]+=s/(r+1e-4)*np.hanning(m); k+=m//4
    return o[:n]
def ecrit(seed,T=4.2):
    g=np.random.default_rng(seed); n=int(T*SR); v=np.zeros(n); choc=np.zeros(n); t=.03; milieu=T*.5; fait=0
    while t<T-.25:
        nb=g.integers(3,8)   # un mot ou un bout de mot : la plume ne quitte pas le papier
        i=int(t*SR); m=int(.012*SR); choc[i:i+m]+=g.normal(size=m)*np.exp(-np.arange(m)/(.0025*SR))*g.uniform(.5,1)
        for _ in range(nb):
            d=g.uniform(.055,.15); a=g.uniform(.45,1); q=int(d*SR); i=int(t*SR)
            if i+q>=n: break
            u=np.linspace(0,1,q); v[i:i+q]=np.maximum(v[i:i+q],a*np.sin(np.pi*u**g.uniform(.7,1.3))**.75*(1+.12*np.sin(u*q/SR*2*np.pi*g.uniform(30,60)))); t+=d*g.uniform(.86,1.0)
        t+=g.uniform(.05,.15)
        if not fait and t>milieu: t+=.28; fait=1   # à la ligne
    gr=grain(g,n)*.55+g.normal(size=n)*.45; bas,haut=bande(gr,700,2600),bande(gr,2400,8200)
    tr=np.convolve(g.normal(size=n),np.hanning(90)/45,'same'); tr/=tr.std()   # le papier accroche
    x=(bas*v**.8*1.0+haut*v**1.7*1.25)*(1+.35*np.clip(tr,-1.5,2))+bande(choc,250,2200)*2.2+bande(gr,160,520)*v*.5
    r=np.zeros(n)
    for d,k in ((.011,.22),(.019,.16),(.031,.11),(.047,.07)): q=int(d*SR); r[q:]+=x[:-q]*k   # la pièce, tout près
    x=x+bande(r,200,3500); x[-2000:]*=np.linspace(1,0,2000); return x/np.abs(x).max()*.80
for s in (1,2,3):
    x=ecrit(40+s); w=wave.open(f'e{s}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()

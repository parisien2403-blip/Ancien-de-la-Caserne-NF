# (10.647) Le coup de téléphone : on décroche, la voix du garçon (fournie par la famille), le dernier mot qui fond comme une bande qui brûle, puis la ligne coupée. Attend v.wav (la voix) et b1..b6.wav (100-CC0-SFX, CC0), mono 44,1 kHz ; sort allo.wav
import numpy as np, wave
SR=44100; g=np.random.default_rng(11)
def lit(f): w=wave.open(f); return np.frombuffer(w.readframes(-1),'<i2').astype(float)/32768
def bande(x,a,b,p=2.):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)+1e-3; return np.fft.irfft(F/np.sqrt(1+(a/f)**(4*p))/np.sqrt(1+(f/b)**(4*p)),len(x))
nrm=lambda x:x/(np.abs(x).max()+1e-9)
def etire(x,k,N=2048):   # étirer sans changer la hauteur
    H=N//4; w=np.hanning(N); x=np.r_[np.zeros(N//2),x,np.zeros(N)]; X=np.array([np.fft.rfft(w*x[i:i+N]) for i in range(0,len(x)-N,H)]); T=np.arange(0,len(X)-1,1/k); ph=np.angle(X[0]); om=2*np.pi*H*np.arange(N//2+1)/N; o=np.zeros(int(len(T)*H+N))
    for j,t in enumerate(T):
        i=int(t); u=t-i; m=(1-u)*abs(X[i])+u*abs(X[i+1]); o[j*H:j*H+N]+=w*np.fft.irfft(m*np.exp(1j*ph)); d=np.angle(X[i+1])-np.angle(X[i])-om; ph=ph+om+(d+np.pi)%(2*np.pi)-np.pi
    return o/1.5
def bobine(x,v):   # rejouer à la vitesse v(t)
    p=np.cumsum(v); p=p[p<len(x)-2]; i=p.astype(int); u=p-i; return x[i]*(1-u)+x[i+1]*u
V=lit('v.wav'); V=nrm(V)
c=int(1.345*SR); a,moi=V[int(.05*SR):c],V[c-300:int(1.64*SR)]
T=10.4; n=int(T*SR); out=np.zeros(n)
def pose(x,t,k=1.): i=int(t*SR); m=min(len(x),n-i); out[i:i+m]+=x[:m]*k
sat=lambda x,d: np.tanh(x*d)/np.tanh(d)
def bocal(x):   # la pastille de l'écouteur : bande étroite, trois résonances creuses, et l'écho minuscule de la coque collée à l'oreille
    x=bande(x,380,3100,3.); F=np.fft.rfft(np.r_[x,np.zeros(4000)]); f=np.fft.rfftfreq(len(x)+4000,1/SR)+1e-3; k=.42+sum(a/(1+((f-c)/l)**2) for c,l,a in ((700,130,1.1),(1500,220,1.2),(2500,260,1.2)))
    y=np.fft.irfft(F*k,len(x)+4000)[:len(x)]; r=y.copy()
    for d,q in ((.00115,-.50),(.0023,.38),(.0036,-.26),(.0052,.17)): m=int(d*SR); r[m:]+=y[:-m]*q
    return nrm(r)
# le combiné quitte ses crochets, le fil qui racle, il touche l'oreille
b1,b2,b3,b4,b5,b6=[nrm(lit(f'b{i}.wav')) for i in range(1,7)]
pose(bande(b2,350,6000),.02,.55); pose(bande(b3,150,2500),.05,.30); pose(bande(b1,400,5000),.16,.35); fr=g.normal(size=int(.7*SR)); pose(bande(fr,500,3000)*np.hanning(len(fr))**2*np.abs(np.interp(np.arange(len(fr)),np.arange(0,len(fr),1500),g.uniform(0,1,len(fr)//1500+1))),.25,.10); pose(bande(b3,90,700),.98,.28)
# la ligne : le souffle, le ronflement du secteur, de petits crachements
deb,fin=1.0,6.05
L=int((fin-deb)*SR); t=np.arange(L)/SR; so=bande(g.normal(size=L),320,3300)*.020+.010*np.sin(2*np.pi*100*t)+.006*np.sin(2*np.pi*150*t+.4)+.004*np.sin(2*np.pi*400*t); cr=np.zeros(L)
for _ in range(34): i=g.integers(0,L-400); cr[i:i+300]+=g.normal(size=300)*np.exp(-np.arange(300)/30)*g.uniform(.03,.16)
so+=bande(cr,500,3400); so*=np.minimum(1,t/.05)
pose(so,deb)
# la voix, par le fil
voix=nrm(sat(nrm(bande(a,330,3300)*(1-.33)/np.abs(bande(a,330,3300)).max()+bocal(a)*.33),1.8))
dv=2.05; pose(voix*.80,dv)
# « moi » : la bande ralentit, pleure, colle, grille
z=int(.125*SR); f=int(.02*SR); m1,m2=nrm(moi)[:z+f],etire(moi[z-1000:],7.); m2=nrm(m2[2500:]); u=np.linspace(0,1,f); m=np.r_[m1[:z],m1[z:z+f]*(1-u)+m2[:f]*u*.8,m2[f:]*.8]; q=int(4*SR); tt=np.arange(q)/SR; vit=np.interp(tt,[0,.18,.7,1.4,2.1,4],[1,1,.72,.47,.27,.12])*(1+.05*np.sin(2*np.pi*5.3*tt)*np.minimum(1,tt*2)+.09*np.sin(2*np.pi*1.7*tt+1)*np.minimum(1,tt)); m=bobine(m,vit); m=m[:int(2.55*SR)]; k=np.arange(len(m))/len(m); 
env=1.*np.ones(len(m)); tr=np.repeat(g.uniform(size=len(m)//900+1),900)[:len(m)]; env*=np.where(tr<.42*np.clip(k-.35,0,1)*1.5,.12,1.); env=np.convolve(env,np.ones(160)/160,'same')
d=1.5+14*k**1.4; m=np.tanh(m*d)*(.80); pas=(1+18*np.clip(k-.3,0,1)).astype(int); idx=(np.arange(len(m))//pas)*pas; m=(m*(1-k)+m[idx]*k)*env; m=bocal(m)*.62+bande(m,260,2900)*.30
feu=np.resize(b5,len(m)); m+=bande(feu,900,5200)*.42*k**1.2; gr=g.normal(size=len(m))*(g.uniform(size=len(m))<.004*k)*3.; m+=bande(gr,700,4200)*1.1*k; m*=np.minimum(1,np.arange(len(m))/250); q=int(.03*SR); m[-q:]*=np.linspace(1,0,q)
tm=dv+len(a)/SR-.004; pose(m*np.interp(k,[0,.15,1],[.80,.62,.50]),tm); fm=tm+len(m)/SR; print('moi',round(tm,2),round(fm,2))
# coupé net, le déclic du central, puis occupé : 440 Hz
i=int(fm*SR); out[i:int(fin*SR)+10]=0; pose(bande(b1,400,3000),fm+.01,.40); pose(bande(b4,400,3000)[:9000],fm+.10,.22)
j=int((fm+.35)*SR); t1=fm+.75; e=int(9.55*SR); out[j:e]+=bande(g.normal(size=e-j),320,3300)*.008
for r in range(4):
    dd=int(.62*SR); u=np.arange(dd)/SR; s=np.sin(2*np.pi*440*u)+.16*np.sin(2*np.pi*880*u)+.07*np.sin(2*np.pi*1320*u); s*=np.minimum(1,u/.006)*np.minimum(1,(dd/SR-u)/.008); 
    if t1+r*1.02<9.4: pose(s,t1+r*1.02,.26)
out[e:]*=0; pose(bande(b2,300,5000),9.86,.45); pose(bande(b3,120,2200),9.88,.42)   # on raccroche
print('tonalités',round(t1,2)); out=out/np.abs(out).max()*.89
w=wave.open('allo.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close()

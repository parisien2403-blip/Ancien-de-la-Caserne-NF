# (10.649) les mains de la Dame sur le carreau. paume1-2 : deux paumes mouillées qui claquent sur la vitre (chair : pas mouillés de 100-CC0-SFX-2, CC0), le verre sonne sourd et tremble dans son mastic (verre : même recueil). crisse : la peau humide qui colle, lâche, recolle en glissant vers le bas
import numpy as np, wave
sr=44100; r=np.random.default_rng(4)
def lit(f): w=wave.open(f); return np.frombuffer(w.readframes(-1),'<i2').astype(float)/32768
def filt(x,a,b,n=4): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr)+1e-3; return np.fft.irfft(X/np.sqrt(1+(a/f)**(2*n))/np.sqrt(1+(f/b)**n),len(x))
def conv(x,h): N=len(x)+len(h); return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)[:len(x)]
def res(x,v): p=np.arange(0,len(x)-1,v); return np.interp(p,np.arange(len(x)),x)
def nrm(x): return x/np.abs(x).max()
def modes(L,n,d): t=np.arange(n)/sr; return sum(a*np.sin(2*np.pi*f*t+r.uniform(0,6))*np.exp(-t/(d*q)) for f,a,q in L)
PANE=[(74,1.,1.),(121,.9,.9),(187,.75,.75),(263,.5,.6),(352,.38,.5),(498,.26,.42),(701,.16,.32),(1040,.09,.24),(1530,.05,.18)]
piece=np.exp(-np.arange(int(.5*sr))/sr/.13)*r.normal(0,1,int(.5*sr)); piece=filt(piece,140,2600); piece/=np.sqrt((piece**2).sum())
wet=[lit(f'sfx100v2_footstep_wet_0{i}.wav') for i in (1,2,3)]; ver=[lit(f'sfx100v2_glass_0{i}.wav') for i in (1,4,6)]
def main(k,v,fo):   # une paume : le choc de la chair, puis le carreau
    n=int(.9*sr); o=np.zeros(n); c=res(nrm(wet[k]),v); c=c[max(0,np.abs(c).argmax()-300):][:int(.16*sr)]; c=c*np.linspace(1,0,len(c))**1.2; o[:len(c)]+=filt(c,120,3400)*1.1
    b=np.zeros(n); m=int(.007*sr); b[:m]=np.hanning(m)*r.normal(1,.5,m); o+=nrm(conv(b,modes([(f*fo,a,q) for f,a,q in PANE],n,.085)))*.95
    for i in range(5): j=int((.018+.021*i+r.uniform(0,.006))*sr); g=res(nrm(ver[i%3]),.62+.1*r.random())[:int(.05*sr)]; o[j:j+len(g)]+=filt(g*np.linspace(1,0,len(g))**2,900,5200)*.10*.62**i   # il tremble dans son cadre
    return o
def ecrit(nom,O):
    O=np.stack(O,1); O/=np.abs(O).max()/.9; O=np.tanh(O*1.35)/np.tanh(1.35)*.93; z=int(.12*sr); O[-z:]*=np.linspace(1,0,z)[:,None]; w=wave.open(nom,'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((O*32767).astype('<i2').tobytes())
for q,(k1,k2,d) in enumerate(((0,2,.085),(1,0,.13))):
    n=int(1.25*sr); a,b=np.zeros(n),np.zeros(n); m=main(k1,.80,1.); a[:len(m)]+=m; m=main(k2,.72,.93); j=int(d*sr); e=min(len(m),n-j); b[j:j+e]+=m[:e]; h=conv(a+b,piece)*.28; ecrit(f'paume{q+1}.wav',[a*.95+b*.55+h,a*.55+b*.95+h])
# le crissement : la peau accroche (la note monte), lâche (elle casse), et repart ; deux mains qui ne vont pas ensemble
def peau(T,f0,f1,graine):
    g=np.random.default_rng(graine); n=int(T*sr); t=np.arange(n)/sr; u=t/T; cuts=np.sort(np.r_[0,g.uniform(.10,.92,5),1]); f=np.zeros(n); A=np.zeros(n)
    for i in range(6):
        s=(u>=cuts[i])&(u<cuts[i+1]); v=(u[s]-cuts[i])/(cuts[i+1]-cuts[i]+1e-9); b=f0+(f1-f0)*cuts[i]; k=g.uniform(.86,1.16); f[s]=b*k*(1-.10*np.exp(-v*9)+.13*v**2); A[s]=np.clip(v*14,0,1)*np.clip((1-v)*9,0,1)*g.uniform(.45,1)*(.35 if g.random()<.2 else 1)
    j=np.cumsum(g.normal(0,1,n)); j=filt(j-j.mean(),3,60,2); f*=1+.022*j/np.abs(j).max(); ph=2*np.pi*np.cumsum(f)/sr; y=sum(np.sin(ph*h+g.uniform(0,6))/h**(.95 if h%2 else 1.35) for h in range(1,13))
    rug=1-.55*np.clip(np.sin(2*np.pi*np.cumsum(27+16*np.sin(u*9+graine))/sr),0,1)**2; so=filt(g.normal(0,1,n),700,4200); so/=np.abs(so).max(); y=(y/3*A*rug+so*.42*np.sqrt(A)*rug); return y*np.clip(u*12,0,1)*np.clip((1-u)*6,0,1)
n=int(1.75*sr); a,b=np.zeros(n),np.zeros(n); p=peau(1.25,760,540,11); a[:len(p)]+=p; p=peau(1.15,610,455,23); j=int(.10*sr); b[j:j+len(p)]+=p*.85
R=modes([(f*2.1,a_,q) for f,a_,q in PANE]+[(1210,.3,.3),(1890,.22,.25),(2730,.14,.2)],int(.4*sr),.03); a,b=[nrm(x*.55/np.abs(x).max()+conv(x,R)/np.abs(conv(x,R)).max()*.75) for x in (a,b)]; a,b=filt(a,190,3300),filt(b,190,3000); h=conv(a+b,piece)*.30; O=[a*.9+b*.4+h,a*.4+b*.9+h]; e=np.sqrt(np.convolve(O[0]**2+O[1]**2,np.ones(2205)/2205,'same'))+.05; ecrit('crisse.wav',[x/e**.55 for x in O])   # resserré : il doit passer par-dessus l'orage

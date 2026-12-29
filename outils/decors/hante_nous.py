# (10.648) « Tu voudrais rester avec nous ? » : la voix fournie par la famille (v.wav, mono 44,1 kHz), dite par les DEUX garçons à la fois, à la toute fin, quand ils nous regardent. Deux gorges différentes, un souffle d'écart, chacun de son côté ; puis la pièce répond. Sort nous.wav
import numpy as np, wave, subprocess
sr=44100; r=np.random.default_rng(8)
def lit(f): w=wave.open(f); return np.frombuffer(w.readframes(-1),'<i2').astype(float)/32768
def voix(ton,lent,nom): subprocess.run(['ffmpeg','-v','error','-y','-i','v.wav','-af',f'asetrate={int(sr*ton)},aresample={sr},atempo={lent/ton:.4f}',nom],check=True); return lit(nom)
def filt(x,a,b): X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/sr)+1e-3; return np.fft.irfft(X/np.sqrt(1+(a/f)**6)/np.sqrt(1+(f/b)**4),len(x))
def conv(x,h): N=len(x)+len(h); return np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h,N),N)
def niv(x): e=np.sqrt(np.convolve(x**2,np.ones(6615)/6615,'same'))+.012; y=x*(.12/e)**.45; return y/np.abs(y).max()
A=niv(filt(voix(1.05,.93,'a.wav'),130,9000)); B=niv(filt(voix(.88,.93,'b.wav'),90,7000))   # le garçon ; l'enfant pâle, plus grave
T=int(4.2*sr); a=np.zeros(T); b=np.zeros(T); a[:len(A)]+=A; d=int(.028*sr); b[d:d+len(B)]+=B
n=int(2.4*sr); t=np.arange(n)/sr; O=[]
for c,(ga,gb) in enumerate(((.95,.42),(.42,.95))):   # l'un à gauche, l'autre à droite
    h=sum(filt(r.normal(0,1,n),120,fc)*np.exp(-t/q)*k for fc,q,k in ((900,.55,1.3),(2600,.36,1.),(6000,.16,.6))); h*=np.clip(t/.03,0,1); h/=np.sqrt((h**2).sum()); m=a+b; O.append(a*ga+b*gb+conv(m,h)[:T]*.09)
o=np.stack(O,1); o/=np.abs(o).max()/.92; o=np.tanh(o*1.5)/np.tanh(1.5)*.92; z=int(1.*sr); o[-z:]*=np.linspace(1,0,z)[:,None]
w=wave.open('nous.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((o*32767).astype('<i2').tobytes()); print(len(A)/sr,len(B)/sr)

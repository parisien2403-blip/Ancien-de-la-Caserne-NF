# (10.649) les boutons de l'appartement hanté : un lambeau de papier peint arraché, jauni, taché, avec une empreinte de doigt en sang séché. Neuf morceaux (border-image) : les bords déchirés restent nets quelle que soit la longueur du texte
import numpy as np, sys
from PIL import Image, ImageFilter
W,H=720,220; r=np.random.default_rng(7)
def bruit(w,h,c,o=4,g=r):
    a=np.zeros((h,w)); k=1.
    for i in range(o):
        n=max(2,int(c*2**i)); m=max(2,int(n*h/w)+2); b=Image.fromarray((g.random((m,n))*255).astype('uint8')).resize((w,h),Image.BICUBIC); a+=np.asarray(b)/255.*k; k*=.5
    return a/(2-2*.5**o)
Y,X=np.mgrid[0:H,0:W].astype(float)
def bord(n,g,a1,a2): x=np.arange(n); p=[0,n]; s=np.zeros(n)
def ligne(n,amp,pas): k=np.interp(np.arange(n),np.linspace(0,n,n//pas+2),r.normal(0,1,n//pas+2)); f=np.interp(np.arange(n),np.linspace(0,n,n//5+2),r.normal(0,1,n//5+2)); return k*amp+f*amp*.35
hau,bas=20+ligne(W,3.2,34),H-22-ligne(W,3.6,28); gau,dro=26+ligne(H,6,22),W-26-ligne(H,8,18)
d=np.minimum.reduce([Y-hau[None],bas[None]-Y,X-gau[:,None],dro[:,None]-X])+ (bruit(W,H,90,2)-.5)*5
al=np.clip(d/1.6,0,1); fibre=np.clip(1-d/(4+9*bruit(W,H,24,2)),0,1)**.7   # la tranche déchirée : la pâte claire du papier
b1,b2,b3=bruit(W,H,5),bruit(W,H,40,3),bruit(W,H,200,2)
C=np.array([196,170,120.])[None,None]*(.80+.30*b1+.12*(b2-.5)+.10*(b3-.5))[...,None]
def medaillon(cx,cy,R):   # le motif du couloir, passé
    q,a=np.hypot(X-cx,Y-cy),np.arctan2(Y-cy,X-cx); e=1.5; f=np.clip((R*.44*(1+.13*np.cos(a*18))-q)/e,0,1); g=np.clip((R*.07-abs(q-R*(.86+.05*np.cos(a*11))))/e,0,1)*(.4+.6*(np.sin(a*30)>-.3)); return np.clip(f*(.55+.45*b3)+g*.8,0,1)
M=np.zeros((H,W))
for i in range(-1,9):
    for j in range(-1,3): M=np.maximum(M,medaillon(i*104+(j%2)*52+18,j*92+18,41))
C=C*(1-(M*(.20+.16*b2))[...,None]*np.array([.75,.95,1.1]))
t=np.clip((b1-.56)*7,0,1)*(.35+.65*b2); C*=1-t[...,None]*np.array([.22,.36,.5])           # l'humidité
for y0 in (H*.52,): C*=(1-.20*np.exp(-((Y-y0-3*np.sin(X/80))/1.6)**2)+.10*np.exp(-((Y-y0-4-3*np.sin(X/80))/2.)**2))[...,None]   # le pli
v=np.clip(1-d/46,0,1)**2; C*=1-.42*v[...,None]*np.array([.8,.95,1.1])                         # les bords brunis
C=C*(1-fibre[...,None])+np.array([222,206,170.])*(.82+.25*b3)[...,None]*fibre[...,None]
# l'empreinte du doigt, en sang séché
cx,cy,an=78,118,.35; u=(X-cx)*np.cos(an)+(Y-cy)*np.sin(an); w=-(X-cx)*np.sin(an)+(Y-cy)*np.cos(an); e=np.hypot(u/25,w/34); cr=np.hypot(u*1.05,(w+7)*.82)+3.2*(bruit(W,H,14,2)-.5)*4
st=np.clip(.5+1.1*np.sin(cr*1.42),0,1); s=np.clip((1-e)*5,0,1)*(.25+.75*st)*(.35+.9*b2)
for i in range(16):
    a,q=r.uniform(0,6.28),r.uniform(30,64); px,py,R=cx+q*np.cos(a),cy+q*np.sin(a)*.8,r.uniform(.8,3.2); s=np.maximum(s,np.clip(R-np.hypot(X-px,Y-py),0,1)*.9)
g=cx+9+2*np.sin(Y/13); s=np.maximum(s,np.clip(1.9-abs(X-g),0,1)*((Y>cy+20)&(Y<bas[None]-10))*.8); s=np.clip(s,0,1)[...,None]*.93
C=C*(1-s)+np.array([92,10,8.])*(.7+.5*b2)[...,None]*s
im=np.dstack([np.clip(C,0,255),al*255]).astype('uint8'); Image.fromarray(im,'RGBA').save('papier.png'); Image.fromarray(im,'RGBA').save(sys.argv[1] if len(sys.argv)>1 else 'papier.webp',quality=84,method=6)

#!/usr/bin/env python3
"""Le sang de l'appartement C (public/bande.js) : flaque, goutte écrasée, traînée frottée, doigts, coulée, gouttes sur l'objectif.
Tout est calculé : une épaisseur de liquide, d'où viennent la couleur (mince = rouge et transparent, épais = presque noir), le bord qui sèche plus sombre et le relief (…_n). python3 outils/decors/bande_sang.py"""
import numpy as np,os
from PIL import Image
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as EDT,zoom
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','public','images','hante'); R=np.random.default_rng(1979)
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bruit(h,w,s,wrap=False):
    n=G(R.normal(size=(h,w)),s,mode='wrap' if wrap else 'reflect'); return n/n.std()
def fbm(h,w,s,o=4,wrap=False): return sum(bruit(h,w,s/2**i,wrap)*.55**i for i in range(o))/1.8
def pose(a,x,y,rx,ry,t,v=1.):
    """une goutte (ellipse) ajoutée au masque a, sans marches d'escalier"""
    h,w=a.shape; m=int(max(rx,ry)*1.3+3); x0,x1,y0,y1=max(0,int(x)-m),min(w,int(x)+m),max(0,int(y)-m),min(h,int(y)+m)
    if x1<=x0 or y1<=y0: return
    Y,X=np.mgrid[y0:y1,x0:x1]; c,s=np.cos(t),np.sin(t); u=(X-x)*c+(Y-y)*s; k=-(X-x)*s+(Y-y)*c; d=(1-np.hypot(u/rx,k/ry))*min(rx,ry); a[y0:y1,x0:x1]=np.maximum(a[y0:y1,x0:x1],np.clip(d+.5,0,1)*v)
def peindre(m,bord=9,mince=None,sec=.0,grain=None):
    """masque -> couleur + relief. bord : sur combien de pixels le liquide s'arrondit"""
    d=EDT(m>.5); e=1-np.exp(-d/bord); e=G(e,1.1)*m
    if mince is not None: e=e*mince
    t=np.clip(e,0,1)[...,None]; cl=np.array([138,10,8.]),np.array([84,3,5.]),np.array([40,1,3.]); c=np.where(t<.5,cl[0]+(cl[1]-cl[0])*t*2,cl[1]+(cl[2]-cl[1])*(t*2-1))
    rim=np.exp(-((d-1.6)/1.5)**2)*(m>.5); c=c*(1-.50*rim[...,None])
    if grain is not None: c=c*(1+.16*grain[...,None])
    a=m*np.clip(.70+.32*e+.25*rim,0,1); return np.dstack([np.clip(c,0,255),a*255]).astype('uint8'),e
def relief(e,f=5.):
    e=G(e,.8); gy,gx=np.gradient(e); n=np.dstack([-gx*f,gy*f,np.ones_like(e)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype('uint8')
def garde(nom,c,n=None,q=86):
    # la couleur déborde sous le transparent : pas de liseré clair
    rgb=c[...,:3].astype(float); a=c[...,3:]/255.; w=G(a[...,0],6)+1e-3; bl=np.dstack([G(rgb[...,i]*a[...,0],6)/w for i in range(3)]); c=c.copy(); c[...,:3]=np.clip(rgb*a+bl*(1-a),0,255)
    Image.fromarray(c,'RGBA').save(f'{D}/{nom}.webp',quality=q,alpha_quality=92,method=6,exact=True)
    if n is not None: Image.fromarray(n).save(f'{D}/{nom}_n.webp',quality=82,method=6)
def deform(m,a1,s1,a2=0,s2=1):
    from scipy.ndimage import map_coordinates as MC; h,w=m.shape; Y,X=np.mgrid[:h,:w].astype(float); dx=bruit(h,w,s1)*a1; dy=bruit(h,w,s1)*a1
    if a2: dx+=bruit(h,w,s2)*a2; dy+=bruit(h,w,s2)*a2
    return MC(m,[Y+dy,X+dx],order=1,mode='constant')
def giclure(m,cx,cy,r0,r1,n,tmin=1.,tmax=6.):
    """des gouttes parties du centre : rondes près, allongées loin, la queue vers l'extérieur"""
    for g in R.uniform(0,6.283,max(3,n//14)):                      # par rayons : une giclure n'est jamais régulière
        for _ in range(int(R.integers(5,20))):
            a=g+R.normal()*.10; k=R.random()**1.4; d=r0+(r1-r0)*k; r=(tmin+(tmax-tmin)*R.random()**3)*(1-.45*k); al=1+R.random()*2.6*k; x,y=cx+np.cos(a)*d,cy+np.sin(a)*d; pose(m,x,y,r*al,r,a)
            if al>2 and R.random()<.6: pose(m,x+np.cos(a)*r*al*1.5,y+np.sin(a)*r*al*1.5,r*al*.8,r*.28,a)
def flaque():
    N=768; Y,X=np.mgrid[:N,:N]; m=np.zeros((N,N))
    for _ in range(26): a=R.uniform(0,6.283); d=R.random()**.7*120; pose(m,N/2+np.cos(a)*d*1.15,N/2+np.sin(a)*d*.9,R.uniform(45,95),R.uniform(40,80),R.uniform(0,3))
    m=S(.40,.60,G(deform(m,24,46,5,14),11)); m0=m.copy(); giclure(m,N/2,N/2,185,365,190,1.6,9); giclure(m,N/2,N/2,170,270,110,2,15); m=S(.3,.7,G(m,1.1)); c,e=peindre(m,15,grain=fbm(N,N,30)*.5); garde('sang_flaque',c[::2,::2] if False else np.array(Image.fromarray(c,'RGBA').resize((512,512),3)),np.array(Image.fromarray(relief(e,9)).resize((512,512),3)))
def tache():
    """une goutte tombée : ronde, dentelée, quelques perles autour"""
    N=256; m=np.zeros((N,N)); Y,X=np.mgrid[:N,:N]; t=np.arctan2(Y-N/2,X-N/2); r=np.hypot(X-N/2,Y-N/2); f=62+4*np.sin(t*3+1)+5*np.maximum(0,np.sin(t*17+2*np.sin(t*2)))**3+4*np.maximum(0,np.sin(t*11+1))**4; m=np.clip(f-r+.5,0,1); giclure(m,N/2,N/2,76,116,60,1,5); m=S(.3,.7,G(m,.8)); c,e=peindre(m,9); garde('sang_tache',np.array(Image.fromarray(c,'RGBA').resize((128,128),3)))
def trainee():
    W,H=1024,256; y=np.linspace(-1,1,H)[:,None]; st=G(R.normal(size=(H,W)),(1.0,70),mode='wrap'); st/=st.std(); st2=G(R.normal(size=(H,W)),(3.2,150),mode='wrap'); st2/=st2.std(); lo=G(R.normal(size=(H,W)),(26,60),mode='wrap'); lo/=lo.std()
    env=np.exp(-(np.abs(y)/.60)**3.2); d=env*1.55-.62+st*.17+st2*.26*env+lo*.20*env                       # le corps a frotté : plein au milieu, effiloché sur les bords
    for c0 in(-.80,.83):
        for k in range(4):                                                                              # les doigts, de chaque côté
            yy=c0+(k-1.5)*.055+.03*np.sin(np.linspace(0,6.283*2,W)+c0*3)[None]; tr=np.roll(S(-.35,.35,G(R.normal(size=W),55,mode='wrap')*16),int(R.integers(W)))[None]; d=np.maximum(d,(1-np.abs(y-yy)/.017)*.5*tr+st*.10-.02)
    m=S(.0,.30,d)
    for _ in range(80): pose(m,R.uniform(10,W-10),H/2+R.normal()*62,R.uniform(1,5),R.uniform(1,3.4),0)
    ep=np.clip(.18+.55*S(.2,1.0,d)+.18*lo+.12*st2,0,1)*m; t=ep[...,None]; c=np.array([112,11,8.])*(1-t)+np.array([34,1,3.])*t; c*=(1+.10*st[...,None].clip(-2,2)); a=m*np.clip(.50+.55*S(.05,.75,d)+.06*st,0,1); garde('sang_trainee',np.dstack([np.clip(c,0,255),np.clip(a,0,1)*255]).astype('uint8'),relief(G(ep,1.2),4))
def doigts():
    W,H=640,320; m=np.zeros((H,W)); X=np.arange(W)[None]; Y=np.arange(H)[:,None]; st=G(R.normal(size=(H,W)),(1.2,46)); st/=st.std()
    p=np.zeros((H,W)); pose(p,82,176,46,56,.1); pose(p,60,220,26,38,.5); p=deform(p,5,16); d=p*.62+st*.16*p
    for i,(y0,l,r) in enumerate([(70,400,15),(116,470,17),(163,440,16),(207,330,13)]):                     # la paume, puis quatre doigts qui glissent
        yc=y0+(X-120)*(.05+.012*i)+4*np.sin(X/60.+i); k=(X-112)/l; f=np.clip(1-k,0,1)*(k>0); d=np.maximum(d,(1-np.abs(Y-yc)/(r*(1-.35*np.clip(k,0,1))))*1.1*f**.55+st*.24*(f>0)*(np.abs(Y-yc)<r*1.05)-.12*(1-f)); pose(d,112,y0,20,r*1.05,0,.95)
    m=S(.02,.32,d)
    for x,y0 in((98,196),(128,120),(190,170),(300,226)):
        L=R.uniform(40,90); 
        for s in np.linspace(0,1,60): pose(m,x+1.5*np.sin(s*5),y0+s*L,2.1-.7*s,2.4,0)
        pose(m,x+1.5*np.sin(5),y0+L,3.4,4.6,0)
    c,e=peindre(m,7,np.clip(.35+.65*S(.1,.9,d),0,1),grain=st.clip(-2,2)); garde('sang_doigts',c,relief(e,5))
def coulee():
    W,H=384,768; m=np.zeros((H,W)); 
    for _ in range(20): pose(m,W/2+R.normal()*62,118+R.normal()*24,R.uniform(16,42),R.uniform(14,34),R.uniform(0,3))
    m=S(.40,.60,G(deform(m,12,20,3,7),5)); giclure(m,W/2,125,52,186,200,1.4,9)
    for _ in range(30):                                                                                  # chaque filet descend, s'amincit, et finit par une perle
        x=W/2+R.normal()*74; col=np.nonzero(m[:230,int(np.clip(x,0,W-1))]>.5)[0]; y=col.max()-4 if len(col) else 0; L=R.uniform(.12,1)**1.3*(H-210); r=R.uniform(1.6,4.6); ph=R.uniform(0,6); 
        if not 12<x<W-12 or not y: continue
        for s in np.linspace(0,1,int(L/2)+4): pose(m,x+2.2*np.sin(s*6+ph)*s,y+s*L,r*(1-.45*s),r*1.3,0)
        pose(m,x+2.2*np.sin(6+ph),y+L,r*1.15,r*1.9,0)
    m=S(.3,.7,G(m,.9)); c,e=peindre(m,7); garde('sang_coulee',np.array(Image.fromarray(c,'RGBA').resize((256,512),3)),np.array(Image.fromarray(relief(e,7)).resize((256,512),3)))
def verre():
    """sur l'objectif : huit éclaboussures un peu floues, claires au milieu (la lumière passe), sombres au bord"""
    n=256; A=np.zeros((n*2,n*4,4),'uint8')
    for i in range(8):
        N=512; m=np.zeros((N,N)); q=R.uniform(.55,1)
        for _ in range(7): a=R.uniform(0,6.283); d=R.random()*50*q; pose(m,N/2+np.cos(a)*d,N/2+np.sin(a)*d,R.uniform(30,66)*q,R.uniform(26,56)*q,a)
        m=S(.40,.60,G(deform(m,14,30,3,9),7)); giclure(m,N/2,N/2,95*q,235,120,2,13); m=S(.25,.75,G(m,2.2)); d=EDT(m>.5); e=np.exp(-d/13.); f=np.clip(d/60,0,1); hl=G(((np.roll(np.roll(d,9,0),9,1)>d+6)&(d>7)).astype(float),3)
        c=np.array([84,2,4.])*(1-e[...,None]*.72)+np.array([64,6,5.])*f[...,None]*.5; c+=np.array([120,70,66.])*hl[...,None]*.16; a=G(m,1.6)*np.clip(.66+.30*e-.10*f,0,1); A[(i//4)*n:(i//4+1)*n,(i%4)*n:(i%4+1)*n]=np.array(Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype('uint8'),'RGBA').resize((n,n),3))
    garde('sang_verre',A,q=84)
for f in(flaque,tache,trainee,doigts,coulee,verre): f()
print({f:os.path.getsize(D+'/'+f) for f in sorted(os.listdir(D)) if f.startswith('sang_')})

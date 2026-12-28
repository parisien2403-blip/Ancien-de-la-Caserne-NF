# tout réuni, allégé : -> dame.npz (ce que lit hantee.py)
import bpy,numpy as np,json,sys; sys.path.insert(0,'/home/user/ancien-de-la-caserne-nf/outils/decors'); from glaise import reduire; from mathutils.kdtree import KDTree; from mathutils.bvhtree import BVHTree; from mathutils import Vector
Z=np.load('parts.npz'); R=np.load('robe.npz'); I=json.load(open('os.json')); OS=I['OS']; IO={n:i for i,n in enumerate(OS)}; O={}
def deux(w): i=np.argsort(-w,1)[:,:2]; a=np.take_along_axis(w,i,1); return np.c_[i[:,0]+32*i[:,1],np.round(a[:,1]/np.maximum(1e-9,a.sum(1)),4)]
def met(n,V,T,w): O[n+'_V']=V.astype('f4'); O[n+'_T']=T.astype('i4'); O[n+'_U']=(deux(w) if w.shape[1]>2 else w).astype('f4'); print(n,len(V),len(T))
V,T,W=Z['corps_V'],Z['corps_T'],Z['corps_W']; c=V[T].mean(1); wm=lambda *n:W[:,[IO[x] for x in n]].sum(1)[T].mean(1)
def region(n,k,nf,nl):
    for s,q in (('',nf),('_l',nl)):
        t=T[k]; u=np.unique(t); r=np.full(len(V),-1); r[u]=np.arange(len(u)); P,F=reduire(V[u],r[t],q*2); kd=KDTree(len(u)); [kd.insert(V[i],int(i)) for i in u]; kd.balance(); ix=[kd.find(p)[1] for p in P]; met(n+s,P,F,W[ix])
tet=(c[:,2]>1.30)&(np.abs(c[:,0])<.20)&(wm('bras0','bras1')<.55); region('tete',tet,64000,9000)
for b in '01': region('main'+b,(wm('main'+b,'doigts'+b,'phal'+b,'pouce'+b)>.02)|((wm('avant'+b)>.5)&(c[:,2]<1.02)),15000,2600)
region('jambes',(c[:,2]<.80)&(wm('main0','main1','avant0','avant1','doigts0','doigts1','phal0','phal1','pouce0','pouce1')<.01),13000,3000)
for n in ('yeux','dents_h','dents_b','langue','cils'): met(n,Z[n+'_V'],Z[n+'_T'],Z[n+'_W'])
rV,rF,rW=R['V'],R['F'],R['W'].copy(); 
T2=np.concatenate([rF[:,[0,1,2]],rF[:,[0,2,3]]]); z=rV[:,2]; k=np.clip((.88-z)/.45,0,1); k=k*k*(3-2*k)*np.clip(np.abs(rV[:,0])/.12,0,1)*.62; br=rW[:,[IO[x] for x in('bras0','bras1','avant0','avant1')]].sum(1); rW[:,IO['buste']]+=rW[:,IO['bassin']]; rW[:,IO['bassin']]=0; h=np.clip((z-.90)/.20,0,1); h=h*h*(3-2*h); m=rW[:,IO['buste']].copy(); rW[:,IO['buste']]=m*h; rW[:,IO['bassin']]=m*(1-h)   # la jupe tombe des hanches, même quand elle se penche
j=(z<.88)&(br<.2); rW[j]=0; rW[j,IO['bassin']]=1-k[j]; s=rV[:,0]>0; rW[j&s,IO['cuisse1']]=k[j&s]; rW[j&~s,IO['cuisse0']]=k[j&~s]; co=R['D']
for s,q in (('',70000),('_l',9000)):
    P,F=reduire(rV,T2,q*2); kd=KDTree(len(rV)); [kd.insert(p,i) for i,p in enumerate(rV)]; kd.balance(); ix=np.array([kd.find(p)[1] for p in P]); met('robe'+s,P,F,rW[ix]); O['robe'+s+'_K']=np.c_[co[ix],br[ix]].astype('f4')
for s in ('','-l'):
    H=np.load(f'cheveux{s}.npz'); l=s.replace('-','_'); u=np.unique(H['cT']); r=np.full(len(H['cV']),-1); r[u]=np.arange(len(u)); hw=lambda P:np.c_[np.full(len(P),IO['tete']+32*IO['plume']),(lambda q:q*q*(3-2*q))(np.clip((1.655-P[:,2])/.17,0,1))]
    met('meches'+l,H['V'],H['F'],hw(H['V'])); O['meches'+l+'_K']=H['K'].astype('f4'); met('calotte'+l,H['cV'][u],r[H['cT']],hw(H['cV'][u])*[1,0])
# les sourcils : des poils couchés sur la peau
bv=BVHTree.FromPolygons(V.tolist(),T.tolist()); rg=np.random.default_rng(3); P=[];F=[]
def face(x,z,e=.0004): h,n,i,d=bv.ray_cast(Vector((x,-.4,z)),Vector((0,1,0))); return np.array(h)+np.array(n)*e
for q in (1,-1):
    for k in range(120):
        t=rg.random(); x=.0135+.037*t; zc=1.6695+.0085*np.sin(np.pi*min(1,t*.85+.10))-.004*t*t; z=zc+rg.uniform(-1,1)*.0030*(1-.55*t); l=rg.uniform(.005,.0085); a=.9*(1-t)**2-.25*t; Q=[face(q*(x+l*s*np.cos(a)),z+l*s*np.sin(a)) for s in (0,.5,1)]; b=len(P)
        for i,p in enumerate(Q): w=[.00030,.00024,.00005][i]; P+=[p+np.array([0,0,w]),p-np.array([0,0,w]),p+np.array([0,-w,0])]
        for i in(0,1): 
            for m in range(3): y=(m+1)%3; F+=[(b+3*i+m,b+3*i+y,b+3*i+3+y),(b+3*i+m,b+3*i+3+y,b+3*i+3+m)]
P=np.array(P); met('sourcils',P,np.array(F),np.c_[np.full(len(P),IO['tete']),np.zeros(len(P))])
np.savez_compressed('dame.npz',**O,os=json.dumps(I)); import os; print(os.path.getsize('dame.npz')/1e6,'Mo')

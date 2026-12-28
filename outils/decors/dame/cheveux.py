# les cheveux trempés : des mèches qui coulent sur le crâne, le visage, les épaules, et se collent en pointes ; -> cheveux.npz
import bpy, numpy as np,json,time,sys; from mathutils.bvhtree import BVHTree; from mathutils import Vector
t0=time.time(); LEG='leger' in sys.argv; Z=np.load('parts.npz'); R=np.load('robe.npz'); rg=np.random.default_rng(7); sm=lambda u:(lambda q:q*q*(3-2*q))(np.clip(u,0,1))
P,T=Z['corps_V'],Z['corps_T']; T=T[P[T].mean(1)[:,2]>1.38]; u=np.unique(T); r=np.full(len(P),-1); r[u]=np.arange(len(u)); P=P[u]; T=r[T]
# la peau extérieure seule (pas l'intérieur de la bouche, du nez, des yeux)
N=np.zeros_like(P); n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); [np.add.at(N,T[:,i],n) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
RV,RF=R['V'],R['F']; a=RV[RF].mean(1); k=a[:,2]>.85; RT=np.concatenate([RF[k][:,[0,1,2]],RF[k][:,[0,2,3]]])
Vt=np.concatenate([P,RV]); Tt=np.concatenate([T,RT+len(P)]); bv=BVHTree.FromPolygons(Vt.tolist(),Tt.tolist()); C=np.array([0,-.045,1.67])
def hors(p,e):
    h,n,i,d=bv.find_nearest(Vector(p)); h=np.array(h); n=np.array(n); s=(p-h)@n
    if s<0 and d>.05: s=-d
    return (p+n*(e-s),n,True) if s<e else (p,n,False)
ang=lambda p:np.arctan2(p[...,0],-(p[...,1]-C[1]))
hl=lambda a:np.interp(np.abs(a),[0,.45,.85,1.2,1.5,1.9,2.4,np.pi],[1.738,1.735,1.722,1.690,1.668,1.640,1.605,1.590])
A=ang(P); ok=(P[:,2]>hl(A)+.0015*np.sin(A*31))&(N@np.array([0,0,1.])>-.55)&(np.linalg.norm(P-C,axis=1)<.16); S_=np.nonzero(ok)[0]; print('cuir chevelu',len(S_))
# racines bien réparties
nL=70 if LEG else 190; rac=[]; d2=np.full(len(S_),9.); i=0
for _ in range(nL): rac.append(S_[i]); d2=np.minimum(d2,((P[S_]-P[S_[i]])**2).sum(1)); i=int(d2.argmax())
xp=.010; pas=.013
def couler(p0,n0,l,f,e,seed):   # f : le peignage, vers l'avant (1) ou l'arrière (0)
    q=np.random.default_rng(seed); p=p0.copy(); c=1 if p[0]>xp else -1; c=c*(.22 if f==2 else 1); d=np.array([c*1.1,(-.9 if f else .35),.15]); O=[p0-n0*.002]; D=0.; w=q.normal(size=3)*[.10,.08,0]*(2.2 if f==2 else 1); ph=q.uniform(0,6)
    while D<l:
        t=D/l; g=np.array([c*max(0,.9-D*9),(-.75*max(0,1-D*8) if f else .55*max(0,1-D*9)),-1.])+w*(.4+.6*t)+np.array([np.sin(D*28+ph),np.cos(D*23+ph),0])*.05
        h,n,i,ds=bv.find_nearest(Vector(p)); n=np.array(n)
        if ds<.012: g=g-n*min(0,g@n)*.0-n*(g@n if g@n<0 else g@n*.75)
        d=d*.55+.45*g/np.linalg.norm(g); d/=np.linalg.norm(d); p=p+d*pas; p,n,t_=hors(p,e); O.append(p); D+=pas
    return np.array(O)
V=[];F=[];K=[];Nn=[];nv=0; nr=(3 if LEG else 4); G_=[];tr=0
for j,s in enumerate(rac):
    p,n=P[s],N[s]; a=A[s]; face=(p[0]<xp+.004 and abs(a)<1.15 and rg.random()<.80) or (abs(a)<.35 and rg.random()<.25); l=rg.uniform(.50,.78)*(1 if abs(a)>.8 else .85)
    if face and p[0]>xp: l*=.6
    if abs(a)<.62 and p[1]<-.095 and p[0]>xp-.01 and tr<(3 if LEG else 6) and rg.random()<.6: face=2; l=rg.uniform(.22,.40); tr+=1
    G_.append((couler(p,n,l,int(face),.0035,j),n,a,int(face)))
for j,(g,n,a,face) in enumerate(G_):
    m=len(g); t=np.linspace(0,1,m); rmax=.0045 if face==2 else .0105 if not LEG else .012
    for b in range(nr):
        o=rg.normal(size=3)*[1,1,.6]*rmax*.62; o-=n*(o@n); f=(1-sm(t/.75)*.86)[:,None]; e=.0022+.0045*b/nr+rg.uniform(0,.001); fin=int(m*rg.uniform(.62,1)); Q=[]; Nq=[]
        for i in range(fin): q,nn,c=hors(g[i]+o*f[i]+rg.normal(size=3)*.0004,e if i else .0005); Q.append(q); Nq.append(nn)
        Q=np.array(Q); Nq=np.array(Nq)
        for _ in range(2): Q[1:-1]=Q[1:-1]*.5+.25*(Q[:-2]+Q[2:]); Nq[1:-1]=Nq[1:-1]*.4+.3*(Nq[:-2]+Nq[2:])
        Tg=np.gradient(Q,axis=0); Tg/=np.linalg.norm(Tg,axis=1)[:,None]+1e-9; B=np.cross(Tg,Nq); B/=np.linalg.norm(B,axis=1)[:,None]+1e-9; No=np.cross(B,Tg); tt=np.linspace(0,1,len(Q)); w=rg.uniform(.0030,.0056)*(1 if not LEG else 1.9)*(.26 if face==2 else 1)*np.interp(tt,[0,.08,.55,.9,1],[.55,1,.85,.42,.06])
        for i in range(len(Q)):
            for x in (-1,0,1): V.append(Q[i]+B[i]*x*w[i]+No[i]*w[i]*.38*(1-x*x)); Nn.append(No[i]*1.+B[i]*x*.8); K.append((tt[i],j,b))
            if i:
                for x in (0,1): a0=nv+3*(i-1)+x; F+= [(a0,a0+1,a0+4),(a0,a0+4,a0+3)]
        nv+=3*len(Q)
# les fils isolés, collés au front, aux joues
for j in range(40 if LEG else 170):
    s=rac[rg.integers(len(rac))]; p=P[s]+rg.normal(size=3)*.006; a=A[s]; f=rg.random()<.55 and abs(a)<1.2; Q=couler(p,N[s],rg.uniform(.10,.45),f,.0012,1000+j)
    for _ in range(2): Q[1:-1]=Q[1:-1]*.5+.25*(Q[:-2]+Q[2:])
    Tg=np.gradient(Q,axis=0); Tg/=np.linalg.norm(Tg,axis=1)[:,None]+1e-9; B=np.cross(Tg,N[s]+1e-3); B/=np.linalg.norm(B,axis=1)[:,None]+1e-9; C2=np.cross(B,Tg); w=.00042*np.linspace(1,.4,len(Q))
    for i in range(len(Q)):
        for v in ((1,0),(-.5,.87),(-.5,-.87)): V.append(Q[i]+(B[i]*v[0]+C2[i]*v[1])*w[i]); K.append((i/len(Q),-1,0))
        if i:
            for x in range(3): y=(x+1)%3; a0=nv+3*(i-1); F+=[(a0+x,a0+y,a0+3+y),(a0+x,a0+3+y,a0+3+x)]
    nv+=3*len(Q)
cap=ok[T].all(1); np.savez('cheveux'+('-l' if LEG else '')+'.npz',V=np.array(V),F=np.array(F),K=np.array(K),cV=P+N*.0016,cT=T[cap]); print(len(V),len(F),'calotte',cap.sum(),round(time.time()-t0,1),'s')

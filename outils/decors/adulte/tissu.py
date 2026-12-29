# les habits d'un enfant, taillés debout (d'après la forme « collant » de MakeHuman, gonflée et lissée), puis calculés comme un vrai tissu ; -> tissu.npz
from qui import *; HB=HAB
import bpy,numpy as np,re,time,sys; t0=time.time()
Z=np.load('corps.npz',allow_pickle=True); D=np.load('debout.npz'); V,F,G,W=Z['V'],Z['F'],Z['G'],Z['W']; nm=[str(x) for x in Z['noms']]; Vd=D['V']; Vp=np.load('droit.npz')['V']; JD=dict(zip([str(x) for x in D['Jn']],D['J'])); JA=dict(zip([str(x) for x in Z['Jn']],Z['J']))
w=lambda r:W[:,[i for i,n in enumerate(nm) if re.match(r,n)]].sum(1); ft=w('foot|toe'); br=w('upperarm|lowerarm|wrist|finger|metac'); av=w('lowerarm|wrist|finger|metac'); ja=w('upperleg|lowerleg|foot|toe')
T=F[G=='helper-tights']; c=Vd[T].mean(1); hz=JD['upperleg01.L'][2]; nz=JD['neck01'][2]; print('collant',len(T),'hanche',hz,'cou',nz,'bas',c[:,2].min(),'haut',c[:,2].max())
an=JD['foot.L'][2]
def noyau(n):   # normales
    pass
def piece(nom,k,gon,lis,sub):
    f=T[k]; u=np.unique(f); r=np.full(len(V),-1); r[u]=np.arange(len(u)); f=r[f]; P,Q=Vp[u].copy(),Vd[u].copy()
    ed=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,3]],f[:,[3,0]]]),1); ed=ed[ed[:,0]!=ed[:,1]]; ue,ct=np.unique(ed,axis=0,return_counts=True); be=ue[ct==1]; n=len(P); c1=np.bincount(be.ravel(),minlength=n); j=c1>0   # les ourlets : des bords bien nets
    for _ in range(16):
        for A in (P,Q): M=np.stack([np.bincount(be[:,0],A[be[:,1],a],minlength=n)+np.bincount(be[:,1],A[be[:,0],a],minlength=n) for a in range(3)],1); A[j]=A[j]*.4+.6*M[j]/c1[j][:,None]
    if nom=='veste':   # l'ourlet du bas : bien droit
        bb=j&(Q[:,2]<Q[:,2].min()+.10)&(np.abs(Q[:,0])<.20)
        for A in (P,Q): A[bb,2]=A[bb,2].mean()
    m=bpy.data.meshes.new(nom); m.from_pydata(P.tolist(),[],[list(dict.fromkeys(q)) for q in f.tolist()]); o=bpy.data.objects.new(nom,m)
    a=o.data.attributes.new('d','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',Q.ravel()); 
    for n,x in (('br',br),('av',av),('ja',ja)): b=o.data.attributes.new(n,'FLOAT','POINT'); b.data.foreach_set('value',x[u].astype('f4'))
    bpy.context.scene.collection.objects.link(o); s=o.modifiers.new('s','SUBSURF'); s.levels=sub; e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    P=np.array([v.co[:] for v in e.vertices]); q=[list(p.vertices) for p in e.polygons]; Q=np.zeros(len(P)*3); e.attributes['d'].data.foreach_get('vector',Q); Q=Q.reshape(-1,3); X={}
    for n in ('br','av','ja'): x=np.zeros(len(P)); e.attributes[n].data.foreach_get('value',x); X[n]=x
    bpy.data.objects.remove(o); q=np.array([z if len(z)==4 else z+[z[0]] for z in q]); E=np.unique(np.sort(np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]),1),axis=0); E=E[E[:,0]!=E[:,1]]
    ed=np.sort(np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]),1); ue,ct=np.unique(ed,axis=0,return_counts=True); be=ue[ct==1]; bo=np.zeros(len(P),bool); bo[be.ravel()]=True
    def lisse(A,n,k=.6):
        for _ in range(n): M=np.zeros_like(A); c=np.zeros(len(A)); np.add.at(M,E[:,0],A[E[:,1]]); np.add.at(M,E[:,1],A[E[:,0]]); np.add.at(c,E.ravel(),1); B=A*(1-k)+k*M/np.maximum(1,c)[:,None]; M=np.zeros_like(A); c=np.zeros(len(A)); np.add.at(M,be[:,0],A[be[:,1]]); np.add.at(M,be[:,1],A[be[:,0]]); np.add.at(c,be.ravel(),1); j=c>0; B[j]=A[j]*(1-k)+k*M[j]/c[j][:,None]; A=B
        return A
    def nor(A): N=np.zeros_like(A); t=np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]); n=np.cross(A[t[:,1]]-A[t[:,0]],A[t[:,2]]-A[t[:,0]]); [np.add.at(N,t[:,i],n) for i in range(3)]; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
    g=gon(Q,X)[:,None]; Q2=lisse(Q+nor(Q)*g,lis); Q2+=nor(Q2)*g*.35; P1=lisse(P,3*sub); P2=P1+nor(P1)*g*1.1
    return P2,Q2,q,X,be,bo
from mathutils.bvhtree import BVHTree; from mathutils import Vector
def ourlet(Q,be,ok,l):   # les bas de manche et de jambe tiennent en place : le tissu en trop se plisse au-dessus
    from scipy.spatial import cKDTree
    b=np.unique(be); b=b[ok(Q[b])]; d=cKDTree(Q[b]).query(Q)[0]; return np.clip(1.5-d/l,0,1)
cote=V[:,0]; cd=Vd[:,0]
fb=F[G=='body']; fb=fb[(w('neck02|neck03|head|jaw|eye|oris|orbi')[fb].mean(1)<.8)]
def regle(k):   # un morceau du corps : son arbre, ses normales lissées
    f=fb[k]; u=np.unique(f); r=np.full(len(V),-1); r[u]=np.arange(len(u)); return BVHTree.FromPolygons(V[u].tolist(),[list(dict.fromkeys(z)) for z in r[f].tolist()])
mb,mj=br[fb].mean(1),ja[fb].mean(1); x=cd[fb].mean(1); TR=regle((mb<.55)&(mj<.55)); AR=[regle((mb>.25)&(x<0)),regle((mb>.25)&(x>0))]; UN=[regle((mj<.55)&((mb<.05)|(x<0))),regle((mj<.55)&((mb<.05)|(x>0)))]; UJ=[regle((mb<.3)&((mj<.3)|(x<0))),regle((mb<.3)&((mj<.3)|(x>0)))]; JB=[regle((mj>.25)&(x<0)),regle((mj>.25)&(x>0))]
def pousse(A,ix,arbre,e,prof=9.):   # dehors ! (prof : au-delà, on laisse : c'est l'autre côté d'un membre)
    for i in ix:
        h,n,k,d=arbre.find_nearest(Vector(A[i])); 
        if h is None: continue
        s=(A[i][0]-h.x)*n.x+(A[i][1]-h.y)*n.y+(A[i][2]-h.z)*n.z; s=d if s>=0 else -d
        if s<e and s>-prof: A[i]=np.array(h)+np.array(n)*e if s<0 else A[i]+np.array(n)*(e-s)
FL=.012 if 'vite' in sys.argv else .030; GR,NI=.00040,26
def BR(P,_r=np.random.default_rng(4)):
    O=np.zeros_like(P)
    for k in range(26): d=_r.normal(size=3); d/=np.linalg.norm(d); f=_r.uniform(60,230); a=_r.normal(size=3)*.0011*np.sqrt(90/f); O+=np.sin(P@d*f+_r.uniform(0,6))[:,None]*a
    return O
def calcul(nom,P,Q,q,fixe,groupes,nf,agr,flex,autres=()):
    E=np.unique(np.sort(np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]],q[:,[0,2]],q[:,[1,3]]]),1),axis=0); E=E[E[:,0]!=E[:,1]]; dg=np.zeros(len(E)); L=np.linalg.norm(Q[E[:,0]]-Q[E[:,1]],axis=1)*agr(E); E4=np.unique(np.sort(np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]),1),axis=0); E4=E4[E4[:,0]!=E4[:,1]]
    n=len(P); P=P+BR(P)*(1-fixe)[:,None]; cnt=np.bincount(E.ravel(),minlength=n)[:,None]; c4=np.bincount(E4.ravel(),minlength=n)[:,None]; som=lambda I,X:np.stack([np.bincount(I,X[:,a],minlength=n) for a in range(3)],1); A=P.copy(); A0=A.copy(); lib=(1-fixe)[:,None]
    for f in range(nf):
        v=(A-A0)*.90; v=np.clip(v,-.004,.004); A0=A.copy(); A=A+(v+np.array([0,0,-GR])*min(1,f/8))*lib
        for it in range(NI):
            d=A[E[:,1]]-A[E[:,0]]; l=np.linalg.norm(d,axis=1)+1e-9; r=(l-L)/l; r=np.where(r>0,r,np.maximum(r,-3)*.8); d=d*(r*.5)[:,None]; A+=1.55*(som(E[:,0],d)-som(E[:,1],d))/cnt*lib
            M=(som(E4[:,0],A[E4[:,1]])+som(E4[:,1],A[E4[:,0]]))/c4-A; M2=(som(E4[:,0],M[E4[:,1]])+som(E4[:,1],M[E4[:,0]]))/c4-M; A-=flex*M2*lib
        if f%2==0 or f>nf-4:
            for ix,ar,e,p in groupes: pousse(A,ix,ar,e,p)
            for ix,ar,e,p in autres: pousse(A,ix,ar,e,p)
        A[:,2]=np.maximum(A[:,2],.004); A=A*lib+P*(1-lib)
        f%15 or print(nom,f,round(time.time()-t0),flush=True)
    return A
arbre_=lambda A,q:BVHTree.FromPolygons(A.tolist(),[list(dict.fromkeys(z)) for z in q.tolist()])
sub=1 if 'vite' in sys.argv else 2; nf=46 if sub==1 else 60; O={}; I_=np.nonzero
kp=(c[:,2]<hz+max(.055,.080-HB['bas']))&(ft[T].mean(1)<.30)&(br[T].mean(1)<.2); P,Q,q,X,be,bo=piece('pantalon',kp,lambda Q,X:HB['pg']+.004*np.clip((hz-.05-Q[:,2])/.25,0,1),4*sub*sub,sub)
fx=np.maximum(np.clip((Q[:,2]-hz-.015)/.02,0,1),ourlet(Q,be,lambda p:p[:,2]<hz-.2,.008)); g=Q[:,0]<0; h=Q[:,2]>hz-.10; lj=lambda E:np.where(Q[E].mean(1)[:,2]<hz-.08,1.00+.07*np.abs(Q[E[:,0]][:,2]-Q[E[:,1]][:,2])/(np.linalg.norm(Q[E[:,0]]-Q[E[:,1]],axis=1)+1e-9),1.01)
R=np.load('brut_p.npy') if 'suite' in sys.argv else calcul('pantalon',P,Q,q,fx,[(I_((X['ja']<.8)&g)[0],UJ[0],.005,.03),(I_((X['ja']<.8)&~g)[0],UJ[1],.005,.03),(I_((X['ja']>=.8)&g)[0],JB[0],.005,.05),(I_((X['ja']>=.8)&~g)[0],JB[1],.005,.05)],nf,lj,FL,[(I_(g&~h)[0],JB[1],.004,.012),(I_(~g&~h)[0],JB[0],.004,.012)]); np.save('brut_p.npy',R); O.update(p_V=R,p_Q=Q,p_F=q,p_B=be); PA=arbre_(R,q); print('pantalon',len(R),R.min(0).round(3),R.max(0).round(3))
zb=hz-HB['bas']; kv=(c[:,2]>zb)&(c[:,2]<nz+.004)&~((ja[T].mean(1)>.80)&(c[:,2]<hz-.05)); P,Q,q,X,be,bo=piece('veste',kv,lambda Q,X:.007+HB['g']*(1-X['br'])*np.clip((nz-.03-Q[:,2])/.12,.15,1)-X['br']*.0035*np.clip((np.abs(Q[:,0])-np.abs(Q[:,0]).max()+.035)/.02,0,1)+HB['m']*X['br']*np.clip((np.abs(Q[:,0]).max()-.028-np.abs(Q[:,0]))/.05,0,1),5*sub*sub,sub)
fx=np.clip((Q[:,2]-(nz-.030))/.02,0,1)*(np.abs(Q[:,0])<.075); fx=np.maximum(fx,ourlet(Q,be,lambda p:np.abs(p[:,0])>.20,.008)); m=X['br']>.35; g=Q[:,0]<0; to=X['br']<.75; zq=Q[:,2]; dc=np.abs(Q[:,0]); bx=dc[X['br']>.5].max()
def lj(E):   # le bord-côte serre, le reste a de l'ampleur et blouse au-dessus
    z=zq[E].mean(1); r=X['br'][E].mean(1); x=dc[E].mean(1); s=np.clip((z-(zb+.030))/.012,0,1); dv=np.abs(Q[E[:,0]][:,2]-Q[E[:,1]][:,2])/(np.linalg.norm(Q[E[:,0]]-Q[E[:,1]],axis=1)+1e-9); u=(.97+(HB['am']-.97)*s+(0 if 'ferme' in sys.argv else .05)*dv*s)*(1-r)+r*np.where(x>bx-.026,.90,HB['am2']+.12*dv); return u
FERME='ferme' in sys.argv; FL=.10 if FERME else FL; GR=.00022 if FERME else GR
R=np.load('brut.npy') if 'suite' in sys.argv else calcul('veste',P,Q,q,fx,[(I_(X['br']<.04)[0],TR,.006,.04),(I_((X['br']>=.04)&(X['br']<.8)&g)[0],UN[0],.006,.03),(I_((X['br']>=.04)&(X['br']<.8)&~g)[0],UN[1],.006,.03),(I_((X['br']>=.8)&g)[0],AR[0],.005,.04),(I_((X['br']>=.8)&~g)[0],AR[1],.005,.04)],nf,lj,FL,[(I_(~m&(Q[:,2]<hz+.10))[0],PA,.006,.09)]); 
np.save('brut.npy',R)
if FERME: tombeok=1
def tombe(R,sg):   # un tissu épais ne moule pas : devant et derrière, il va droit d'une épaule à l'autre et tombe à plomb
    c0=np.median(R[X['br']<.1][:,1]); zn=nz+np.median((R[:,2]-zq)[X['br']<.1]); ok=(X['br']<.45)&(zq<nz-.03); k=ok&((R[:,1]-c0)*sg>0); xg=np.linspace(-.17,.17,69); zg=np.arange(R[ok][:,2].min(),zn-.03,.005); H=np.full((len(zg),len(xg)),-1.); ix=np.clip(np.round((R[k][:,0]+.17)/.005).astype(int),0,68); iz=np.clip(np.round((R[k][:,2]-zg[0])/.005).astype(int),0,len(zg)-1); np.maximum.at(H,(iz,ix),(R[k][:,1]-c0)*sg)
    for a in range(len(zg)):   # l'enveloppe en travers
        v=np.nonzero(H[a]>-.5)[0]
        if len(v)<3: continue
        h=[]
        for j in v:
            while len(h)>1 and (H[a][h[-1]]-H[a][h[-2]])*(j-h[-2])<=(H[a][j]-H[a][h[-2]])*(h[-1]-h[-2]): h.pop()
            h.append(j)
        H[a,v[0]:v[-1]+1]=np.interp(np.arange(v[0],v[-1]+1),h,H[a][h])
    for a in range(len(zg)-2,-1,-1): H[a]=np.where((H[a]>-.5)&(H[a+1]>-.5),np.maximum(H[a],H[a+1]-(.0006 if sg>0 else .0010)),H[a])   # l'aplomb
    for _ in range(8): J_=H.copy(); J_[1:-1]=np.where((H[:-2]>-.5)&(H[2:]>-.5),(H[:-2]+2*H[1:-1]+H[2:])/4,H[1:-1]); H=J_
    fx_=np.clip((R[:,0]+.17)/.005,0,67.99); fz=np.clip((R[:,2]-zg[0])/.005,0,len(zg)-1.01); i_,j_=fz.astype(int),fx_.astype(int); u,v=fz-i_,fx_-j_; q4=np.stack([H[i_,j_],H[i_,j_+1],H[i_+1,j_],H[i_+1,j_+1]]); y=q4[0]*(1-u)*(1-v)+q4[1]*(1-u)*v+q4[2]*u*(1-v)+q4[3]*u*v; bon=q4.min(0)>-.5
    d=np.where(k&bon,np.maximum(0,y-(R[:,1]-c0)*sg),0)*np.clip((.45-X['br'])/.3,0,1)*np.clip((nz-.03-zq)/.05,0,1); R[:,1]+=sg*d*.88

if FERME: tombe(R,1); tombe(R,-1)
bb=np.unique(be); bb=bb[(zq[bb]<zb+.10)&(dc[bb]<.22)]; from scipy.spatial import cKDTree as KD_   # l'ourlet du bas : à l'horizontale, à peine ondulé
an_=np.arctan2(R[bb][:,0],-R[bb][:,1]); de=np.median(R[bb][:,2])+.0025*np.sin(an_*3+1)-R[bb][:,2]; d_,i_=KD_(R[bb]).query(R,k=3); w_=1/(d_+1e-4); #R[:,2]+=(de[i_]*w_).sum(1)/w_.sum(1)*np.clip(1-d_[:,0]/.07,0,1)*(X['br']<.45)
mk=np.clip((.115-dc)/.03,0,1)*np.clip((nz-.045-zq)/.03,0,1)*np.clip((zq-zb-.03)/.05,0,1)*(X['br']<.3)   # le devant du pull : un tissu épais, tout droit
E_=np.unique(np.sort(np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]),1),axis=0); E_=E_[E_[:,0]!=E_[:,1]]; cn=np.maximum(1,np.bincount(E_.ravel(),minlength=len(R)))
for _ in range(0): R[:,1]+=mk*((np.bincount(E_[:,0],R[E_[:,1],1],minlength=len(R))+np.bincount(E_[:,1],R[E_[:,0],1],minlength=len(R)))/cn-R[:,1])*.9
O.update(v_V=R,v_Q=Q,v_F=q,v_B=be,v_br=X['br'],v_av=X['av']); print('veste',len(R),R.min(0).round(3),R.max(0).round(3))
np.savez('ferme.npz' if FERME else 'tissu.npz',hz=hz,nz=nz,**O); print('fini',round(time.time()-t0,1))

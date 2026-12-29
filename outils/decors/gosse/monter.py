# tout réuni, allégé : -> gosse.npz (ce que lit ../gosse.py) ; seuls la tête et le cou, les mains et les pieds : sous le pyjama il n'y a rien
import bpy,numpy as np,json,sys,os; sys.path.insert(0,'/home/user/ancien-de-la-caserne-nf/outils/decors'); from glaise import reduire; from scipy.spatial import cKDTree; from mathutils.bvhtree import BVHTree; from mathutils import Vector
Z=np.load('parts.npz'); R=np.load('tissu.npz'); I=json.load(open('os.json')); OS=I['OS']; IO={n:i for i,n in enumerate(OS)}; O={}; RP=np.load('repere.npz'); RH,tH=RP['R'],RP['t']
def deux(w): i=np.argsort(-w,1)[:,:2]; a=np.take_along_axis(w,i,1); return np.c_[i[:,0]+32*i[:,1],np.round(a[:,1]/np.maximum(1e-9,a.sum(1)),4)]
def met(n,V,T,w): O[n+'_V']=V.astype('f4'); O[n+'_T']=T.astype('i4'); O[n+'_U']=(deux(w) if w.shape[1]>2 else w).astype('f4'); print(n,len(V),len(T))
seul=lambda n,k:np.tile([IO[k],0],(n,1))
V,T,W=Z['corps_V'],Z['corps_T'],Z['corps_W']; c=V[T].mean(1); wm=lambda *n:W[:,[IO[x] for x in n]].sum(1)[T].mean(1); J={k:np.array(v) for k,v in I['os'].items()}
def nor(V,t): N=np.zeros_like(V); n=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]]); [np.add.at(N,t[:,i],n) for i in range(3)]; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
NV=nor(V,T)
def region(n,k,nf,nl):
    for s,q in (('',nf),('_l',nl)): t=T[k]; u=np.unique(t); r=np.full(len(V),-1); r[u]=np.arange(len(u)); P,F=reduire(V[u],r[t],q*2); kn=.006; met(n+s,P,F,W[u][cKDTree(np.c_[V[u],NV[u]*kn]).query(np.c_[P,nor(P,np.asarray(F))*kn])[1]])   # (la normale compte : les deux lèvres se touchent)
region('tete',wm('tete','machoire','paup0','paup1','cou','plume','cape')>.06,60000,9000)
for b in '01': region('main'+b,(wm('main'+b,'doigts'+b,'phal'+b,'pouce'+b)>.02)|((wm('avant'+b)>.5)&(np.linalg.norm(c-J['main'+b],axis=1)<.052)),13000,2400)
for b in '01': region('pied'+b,(wm('pied'+b)>.02)|((wm('tibia'+b)>.5)&(np.linalg.norm(c-J['pied'+b],axis=1)<.058)),9000,1700)
for n in ('yeux','dents_h','dents_b','langue'): met(n,Z[n+'_V'],Z[n+'_T'],Z[n+'_W'])
# le fond de la gorge : un disque sombre, pour ne rien voir à travers la bouche
A=np.linspace(0,2*np.pi,16,endpoint=False); fd=np.concatenate([[[0,.004,-.056]],np.c_[.021*np.cos(A),0*A+.002,-.056+.019*np.sin(A)]])@RH.T+tH; k=len(O['langue_V']); O['langue_V']=np.concatenate([O['langue_V'],fd]).astype('f4'); O['langue_T']=np.concatenate([O['langue_T'],[(k,k+1+i,k+1+(i+1)%16) for i in range(16)]]).astype('i4'); O['langue_U']=np.concatenate([O['langue_U'],seul(17,'tete')]).astype('f4')
# le pyjama : les poids sont pris sur le corps, dans la pose du patron
C_=np.load('corps.npz',allow_pickle=True); Vd=np.load('debout.npz'); jd=dict(zip([str(x) for x in Vd['Jn']],Vd['J'])); Vd=Vd['V']; Wg=np.load('wg.npy').copy(); b_=np.unique(C_['F'][C_['G']=='body'])
for s in '01':
    for a in ('main','doigts','phal','pouce'): Wg[:,IO['avant'+s]]+=Wg[:,IO[a+s]]; Wg[:,IO[a+s]]=0
for a in ('cou','tete','machoire','cape','plume'): Wg[:,IO['buste']]+=Wg[:,IO[a]]; Wg[:,IO[a]]=0
def poids(Q,q,n):
    d,i=cKDTree(Vd[b_]).query(Q,k=4); w=1/(d+1e-4); w/=w.sum(1)[:,None]; X=(Wg[b_][i]*w[:,:,None]).sum(1); E=np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]); E=E[E[:,0]!=E[:,1]]; m=len(Q); c1=np.bincount(E.ravel(),minlength=m)[:,None]
    for _ in range(n): M=np.stack([np.bincount(E[:,0],X[E[:,1],a],minlength=m)+np.bincount(E[:,1],X[E[:,0],a],minlength=m) for a in range(len(OS))],1); X=X*.5+.5*M/c1
    return X
hz,nz=float(R['hz']),float(R['nz']); tri=lambda q:(lambda t:t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])])(np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]))
def long(Q,A,B,ref):   # le long d'un membre : le tour (en mètres, plié en deux : les rayures se rejoignent dans le dos), la longueur
    a=B-A; l=np.linalg.norm(a); a=a/l; v=(Q-A)@a; x=Q-A-v[:,None]*a; f=np.array(ref,float); f-=a*(f@a); f/=np.linalg.norm(f); g=np.cross(a,f); return np.abs(np.arctan2(x@g,x@f)),v
def patron(Q,be,w,haut):   # u, v, la pièce, la distance à l'ourlet
    b=np.unique(be); d=np.minimum(cKDTree(Q[b]).query(Q)[0],.2); s=Q[:,0]>0; U=np.zeros((len(Q),7)); U[:,3]=d; U[:,6]=-.05
    if haut:
        br=w[:,[IO[x] for x in('bras0','bras1','avant0','avant1')]].sum(1)>.5; U[:,0]=np.abs(np.arctan2(Q[:,0],-(Q[:,1]-Q[~br][:,1].mean())))*.098; U[:,1]=Q[:,2]-hz
        for q,k in (('L',s),('R',~s)): a,v=long(Q[k],jd['upperarm01.'+q],jd['wrist.'+q],(0,-1,0)); A=jd['upperarm01.'+q]; ax_=jd['wrist.'+q]-A; ax_/=np.linalg.norm(ax_); r_=np.linalg.norm(Q[k]-A-v[:,None]*ax_,axis=1); U[k,4]=a*.046; U[k,5]=v; U[k,6]=np.clip(np.minimum(v-.010,.072-r_),-.05,.05)
    else:
        for q,k in (('L',s),('R',~s)): a,v=long(Q[k],jd['upperleg01.'+q],jd['foot.'+q],(0,-1,0)); U[k,:4]=np.c_[a*np.interp(v,[0,.4],[.075,.055]),v,np.full(k.sum(),2.),d[k]]
    return U
PU=[];PV=[]
for n,k in (('veste','v'),('pantalon','p')):
    P,Q,q=R[k+'_V'].copy(),R[k+'_Q'],R[k+'_F']; t=tri(q); E=np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]); E=E[E[:,0]!=E[:,1]]; m=len(P); c1=np.bincount(E.ravel(),minlength=m)[:,None]
    for w_ in (.55,-.50)*3: P+=w_*((np.stack([np.bincount(E[:,0],P[E[:,1],a],minlength=m)+np.bincount(E[:,1],P[E[:,0],a],minlength=m) for a in range(3)],1))/c1-P)
    if k=='v': w=poids(Q,q,10); h=np.clip((Q[:,2]-hz+.01)/.075,0,1); h=h*h*(3-2*h); br=w[:,[IO[x] for x in('bras0','bras1','avant0','avant1')]].sum(1); w[:,IO['buste']]+=w[:,IO['bassin']]+w[:,IO['cuisse0']]+w[:,IO['cuisse1']]; w[:,[IO['bassin'],IO['cuisse0'],IO['cuisse1']]]=0; x=w[:,IO['buste']].copy(); w[:,IO['buste']]=x*h; w[:,IO['bassin']]=x*(1-h); vV,vT,vQ=P,t,Q
    else: w=np.zeros((m,len(OS))); w[:,IO['bassin']]=1
    U=patron(Q,R[k+'_B'],w,k=='v'); met(n,P,t,w); PV.append(P); PU.append(U); a_=np.linalg.norm(np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]]),axis=1).sum()/2; P2,F2=reduire(P,t,(11000 if k=='v' else 8000)*2); met(n+'_l',P2,F2,w[cKDTree(P).query(P2)[1]])
# le col : une bande rabattue autour du cou, ouverte devant, deux pointes
N=nor(vV,vT); be=R['v_B']; b=np.unique(be); b=b[vQ[b][:,2]>nz-.06]; b=b[np.abs(vQ[b][:,0])<.09]; L=vV[b]; cc=L.mean(0); ax=J['tete']-J['cou']; ax/=np.linalg.norm(ax); ax=ax*.8+np.array([0,0,.2]); ax/=np.linalg.norm(ax); fx=np.array([1.,0,0]); fy=np.cross(ax,fx); an=np.arctan2((L-cc)@fx,-((L-cc)@fy)); o=np.argsort(an); an=an[o]; L=L[o]; print('encolure',len(L),cc.round(3))
bv=BVHTree.FromPolygons(vV.tolist(),vT.tolist()); th=np.r_[np.linspace(.05,.5,22),np.linspace(.5,2*np.pi-.5,110)[1:-1],np.linspace(2*np.pi-.5,2*np.pi-.05,22)]; ag=(th+np.pi)%(2*np.pi)-np.pi
from numpy import interp as it; f=lambda a:np.stack([np.interp(a,np.r_[an-2*np.pi,an,an+2*np.pi],np.r_[L[:,i],L[:,i],L[:,i]]) for i in range(3)],1); B=f(ag)
for _ in range(14): B[1:-1]=B[1:-1]*.4+.3*(B[:-2]+B[2:])
rad=B-cc; rad-=np.outer(rad@ax,ax); rad/=np.linalg.norm(rad,axis=1)[:,None]; prof=np.array([(-.001,-.010),(-.0035,.002),(-.0035,.011),(.000,.0165),(.0055,.0170),(.011,.0125),(.0165,.005),(.022,-.003),(.0275,-.011),(.033,-.019)]); larg=1+.42*np.exp(-(np.minimum(th,2*np.pi-th)/.42)**2); G_=[]; tg=np.gradient(B,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]
for i in range(len(B)):
    li=[]
    for j,(r_,h_) in enumerate(prof):
        k=larg[i] if j>4 else 1; p=B[i]+rad[i]*(r_*(1+(k-1)*.6))+ax*(.0170+(h_-.0170)*k if j>4 else h_); s=np.sign(th[i]-np.pi); p=p+tg[i]*s*(-.010)*max(0,j-4)/5*np.exp(-(np.minimum(th[i],2*np.pi-th[i])/.30)**2)*0
        if j>4:
            h,n,_,d=bv.find_nearest(Vector(p)); h,n=np.array(h),np.array(n); e=(p-h)@n; m_=.0042; p=p+n*(max(0,m_-e)) if e<m_ else p-n*(e-m_)*min(1,(j-4)/4)*.85
        li.append(p)
    G_.append(li)
G_=np.array(G_); 
for _ in range(2): G_[1:-1,5:]=G_[1:-1,5:]*.5+.25*(G_[:-2,5:]+G_[2:,5:])
nn,mm=G_.shape[:2]; gV=G_.reshape(-1,3); ix=lambda i,j:i*mm+j; gT=np.array([t for i in range(nn-1) for j in range(mm-1) for t in ((ix(i,j),ix(i+1,j),ix(i+1,j+1)),(ix(i,j),ix(i+1,j+1),ix(i,j+1)))]); no=nor(gV,gT); 
if (no.reshape(nn,mm,3)[:,2]*rad).sum()>0: gT=gT[:,::-1]; no=-no   # la face visible est celle du dessus
g2=gV-no*.0018; T2=np.concatenate([gT,gT[:,::-1]+len(gV)]); bo=[ix(i,mm-1) for i in range(nn)]; bo=[ix(0,j) for j in range(mm)]+bo[1:]+[ix(nn-1,j) for j in range(mm-1)][::-1]; T2=np.concatenate([T2,[t for a,b_2 in zip(bo[:-1],bo[1:]) for t in ((a,b_2,b_2+len(gV)),(a,b_2+len(gV),a+len(gV)),(a,b_2+len(gV),b_2),(a,a+len(gV),b_2+len(gV)))]]); cV=np.concatenate([gV,g2]); met('col',cV,T2,seul(len(cV),'buste'))
lo=np.r_[0,np.cumsum(np.linalg.norm(np.diff(B,axis=0),axis=1))]; u_=np.repeat(lo,mm); v_=np.tile(np.r_[0,np.cumsum(np.linalg.norm(np.diff(prof,axis=0),axis=1))],nn); dd=np.minimum(np.minimum(u_,lo[-1]-u_),(v_.max()-v_)); PV.append(cV); PU.append(np.tile(np.c_[u_,v_,np.full(len(u_),3.),dd,0*dd,0*dd,0*dd-.05],(2,1)))
# les boutons : cinq, sur la patte
bV=[];bT=[]
fr=np.nonzero((vQ[:,1]<vQ[:,1].mean())&(np.abs(vQ[:,0])<.05))[0]; kd=cKDTree(vQ[fr][:,[0,2]])
for z in np.linspace(nz-.060,hz+.015,5):
    i=fr[kd.query([0,z],k=3)[1]]; p=vV[i].mean(0); n=N[i].mean(0); n/=np.linalg.norm(n); x=np.cross([0,0,1.],n); x/=np.linalg.norm(x); y=np.cross(n,x); m=20; b=len(bV); pr=[(.0062,0),(.0062,.0012),(.0055,.0021),(.0046,.0021),(.0038,.0014)]
    for r_,h_ in pr:
        for a in np.linspace(0,2*np.pi,m,endpoint=False): bV.append(p+x*r_*np.cos(a)+y*r_*np.sin(a)+n*(h_+.0004))
    bV.append(p+n*.0018); 
    for j in range(len(pr)-1):
        for a in range(m): q=(a+1)%m; bT+=[(b+j*m+a,b+j*m+q,b+j*m+m+q),(b+j*m+a,b+j*m+m+q,b+j*m+m+a)]
    for a in range(m): bT.append((b+4*m+a,b+4*m+(a+1)%m,len(bV)-1))
bV=np.array(bV); met('boutons',bV,np.array(bT),seul(len(bV),'buste'))
np.savez('patron.npz',V=np.concatenate(PV),U=np.concatenate(PU))
for s in ('','-l'): H=np.load(f'calotte{s}.npz'); u=np.unique(H['T']); r=np.full(len(H['V']),-1); r[u]=np.arange(len(u)); met('calotte'+s.replace('-','_'),H['V'][u],r[H['T']],seul(len(u),'tete'))
# les sourcils (l'intérieur relevé : la tristesse) et les cils : des poils
PL=(V-tH)@RH; bt=BVHTree.FromPolygons(PL.tolist(),T.tolist()); rg=np.random.default_rng(3); P=[];F=[]
def face(x,z,e=.0003): h,n,i,d=bt.ray_cast(Vector((x,-.2,z)),Vector((0,1,0))); return np.array(h)+np.array(n)*e
def poil(Q,ws):
    b=len(P)
    for p,w in zip(Q,ws): P.extend([p+np.array([0,0,w]),p-np.array([0,0,w]),p+np.array([0,-w,0])])
    for i in range(len(Q)-1):
        for m in range(3): y=(m+1)%3; F.extend([(b+3*i+m,b+3*i+y,b+3*i+3+y),(b+3*i+m,b+3*i+3+y,b+3*i+3+m)])
for q in (1,-1):
    for k in range(135):
        t=rg.random(); x=.0125+.031*t; zc=.0225-.0052*t+.0018*np.sin(np.pi*t)-.0040*t**3; z=zc+rg.uniform(-1,1)*.0023*(1-.6*t); l=rg.uniform(.0040,.0066); a=1.0*(1-t)**2-.30*t; poil([face(q*(x+l*s*np.cos(a)),z+l*s*np.sin(a)) for s in (0,.5,1)],(.00016,.00013,.00003))
# les cils : on lit la bande de MakeHuman (du bord de la paupière vers la pointe), on y plante de vrais poils
cV,cT=(Z['cils_V']-tH)@RH,Z['cils_T']; par=np.arange(len(cV))
for _ in range(60):
    for a,b2 in ((0,1),(1,2),(2,0)): m=np.minimum(par[cT[:,a]],par[cT[:,b2]]); np.minimum.at(par,cT[:,a],m); np.minimum.at(par,cT[:,b2],m)
bandes={}
for i,k in enumerate(par): bandes.setdefault(int(k),[]).append(i)
dp=np.array([bt.find_nearest(Vector(p))[3] for p in cV]); print('bandes',len(bandes))
for haut in (1,0):
    for q in (1,-1):
        ii=np.array([i for i in range(len(cV)) if cV[i,0]*q>0 and (cV[i,2]>-.0010*0+(-.002)) == bool(haut)]); 
        ba=ii[dp[ii]<np.quantile(dp[ii],.30)]; ti=ii[dp[ii]>np.quantile(dp[ii],.75)]
        for k in range(78 if haut else 40): b0=cV[ba[rg.integers(len(ba))]]; j=ti[np.argmin(((cV[ti]-b0)[:,[0,2]]**2).sum(1)+rg.random(len(ti))*1e-6)]; d=cV[j]-b0; l=np.linalg.norm(d); d=d/l*min(l,.0058 if haut else .0030)*rg.uniform(.6,1); c=np.array([0,0,.0011 if haut else -.0005]); poil([b0,b0+d*.5-c*.5,b0+d+c*.3],(.00012,.00010,.00002))
P=np.array(P)@RH.T+tH; met('sourcils',P,np.array(F),seul(len(P),'tete'))
os.makedirs('/home/user/ancien-de-la-caserne-nf/outils/decors/gosse',exist_ok=True); np.savez_compressed('gosse.npz',**O,os=json.dumps(I),R=RH,t=tH); print(os.path.getsize('gosse.npz')/1e6,'Mo')

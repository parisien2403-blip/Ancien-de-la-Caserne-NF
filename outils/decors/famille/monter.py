# tout réuni, allégé : -> fini.npz (ce que lit ../famille.py) ; seules la tête et les mains sont gardées : sous les habits il n'y a rien
from qui import *; HB=HAB; NOMB=N
import bpy,numpy as np,json,sys,os; sys.path.insert(0,'/home/user/ancien-de-la-caserne-nf/outils/decors'); from glaise import reduire; from scipy.spatial import cKDTree; from mathutils.bvhtree import BVHTree; from mathutils import Vector
Z=np.load('parts.npz'); R=np.load('tissu.npz'); I=json.load(open('os.json')); OS=I['OS']; IO={n:i for i,n in enumerate(OS)}; O={}; RP=np.load('repere.npz'); RH,RB,tH=RP['R'],RP['B'],RP['t']; kT=float(RP['k'])
def deux(w): i=np.argsort(-w,1)[:,:2]; a=np.take_along_axis(w,i,1); return np.c_[i[:,0]+32*i[:,1],np.round(a[:,1]/np.maximum(1e-9,a.sum(1)),4)]
def met(n,V,T,w): O[n+'_V']=V.astype('f4'); O[n+'_T']=T.astype('i4'); O[n+'_U']=(deux(w) if w.shape[1]>2 else w).astype('f4'); print(n,len(V),len(T))
seul=lambda n,k:np.tile([IO[k],0],(n,1))
V,T,W=Z['corps_V'],Z['corps_T'],Z['corps_W']; c=V[T].mean(1); wm=lambda *n:W[:,[IO[x] for x in n]].sum(1)[T].mean(1); J={k:np.array(v) for k,v in I['os'].items()}
def nor(V,t): N=np.zeros_like(V); n=np.cross(V[t[:,1]]-V[t[:,0]],V[t[:,2]]-V[t[:,0]]); [np.add.at(N,t[:,i],n) for i in range(3)]; return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
NV=nor(V,T)
def dense(U): W=np.zeros((len(U),32)); i=np.arange(len(U)); o=U[:,0].astype(int); np.add.at(W,(i,o%32),1-U[:,1]); np.add.at(W,(i,o//32),U[:,1]); return W
def suivre(V,T,W,P,F,kn=.030,lam=.030):   # (10.658) à quel point d'origine tient chaque point de la version légère : le plus proche, du même côté de l'étoffe, et d'accord avec ses voisins (la manche posée contre l'ourlet ne s'y accroche plus)
    F=np.asarray(F); d,c=cKDTree(np.c_[V,nor(V,T)*kn]).query(np.c_[P,nor(P,F)*kn],k=40); E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]]); n=np.maximum(1,np.bincount(E[:,0],minlength=len(P)))[:,None]; X=W[c[:,0]]; j=c[:,0]; C_=W[c]
    for _ in range(40):
        M=np.stack([np.bincount(E[:,0],X[E[:,1],a],minlength=len(P)) for a in range(W.shape[1])],1)/n; b=(d+lam*np.abs(C_-M[:,None]).sum(2)).argmin(1); j2=c[np.arange(len(P)),b]
        if (j2==j).all(): break
        j=j2; X=W[j]
    return j
def region(n,k,nf,nl):
    for s,q in (('',nf),('_l',nl)): t=T[k]; u=np.unique(t); r=np.full(len(V),-1); r[u]=np.arange(len(u)); P,F=reduire(V[u],r[t],q*2); kn=.006; met(n+s,P,F,W[u][cKDTree(np.c_[V[u],NV[u]*kn]).query(np.c_[P,nor(P,np.asarray(F))*kn])[1]])   # (la normale compte : les deux lèvres se touchent)
region('tete',wm('tete','machoire','paup0','paup1','cou','plume','cape')>.06,60000,9000)
for b in '01': region('main'+b,(wm('main'+b,'doigts'+b,'phal'+b,'pouce'+b)>.02)|((wm('avant'+b)>.5)&(np.linalg.norm(c-J['main'+b],axis=1)<.052))|((wm('avant'+b,'bras'+b)>.5)&((c-J['bras'+b])@(J['avant'+b]-J['bras'+b])>(HB['court']-.30)*((J['avant'+b]-J['bras'+b])**2).sum()) if HB.get('court') else False),13000,3000 if HB.get('court') else 2400)
for n in ('yeux','dents_h','dents_b','langue'): met(n,Z[n+'_V'],Z[n+'_T'],Z[n+'_W'])
# le fond de la gorge : un disque sombre, pour ne rien voir à travers la bouche
A=np.linspace(0,2*np.pi,16,endpoint=False); fd=np.concatenate([[[0,.004,-.056]],np.c_[.021*np.cos(A),0*A+.002,-.056+.019*np.sin(A)]])@RB.T+tH; k=len(O['langue_V']); O['langue_V']=np.concatenate([O['langue_V'],fd]).astype('f4'); O['langue_T']=np.concatenate([O['langue_T'],[(k,k+1+i,k+1+(i+1)%16) for i in range(16)]]).astype('i4'); O['langue_U']=np.concatenate([O['langue_U'],seul(17,'tete')]).astype('f4')
for s in ('','_l'): O['tete'+s+'_L']=Z['corps_L'][cKDTree(V).query(O['tete'+s+'_V'])[1]].astype('f4')
# le pyjama : les poids sont pris sur le corps, dans la pose du patron
C_=np.load('corps.npz',allow_pickle=True); Vd=np.load('debout.npz'); jd=dict(zip([str(x) for x in Vd['Jn']],Vd['J'])); Vd=Vd['V']; Wg=np.load('wg.npy').copy(); b_=np.unique(C_['F'][C_['G']=='body'])
for s in '01':
    for a in ('main','doigts','phal','pouce'): Wg[:,IO['avant'+s]]+=Wg[:,IO[a+s]]; Wg[:,IO[a+s]]=0
for a in ('cou','tete','machoire','cape','plume'): Wg[:,IO['buste']]+=Wg[:,IO[a]]; Wg[:,IO[a]]=0
def poids(Q,q,n):
    d,i=cKDTree(Vd[b_]).query(Q,k=4); w=1/(d+1e-4); w/=w.sum(1)[:,None]; X=(Wg[b_][i]*w[:,:,None]).sum(1); E=np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]); E=E[E[:,0]!=E[:,1]]; m=len(Q); c1=np.bincount(E.ravel(),minlength=m)[:,None]
    for _ in range(n): M=np.stack([np.bincount(E[:,0],X[E[:,1],a],minlength=m)+np.bincount(E[:,1],X[E[:,0],a],minlength=m) for a in range(len(OS))],1); X=X*.5+.5*M/c1
    return X
hz,nz=float(R['hz']),float(R['nz']); from qui import HAB as HB_; zu=max(hz+.05,hz-HB_['bas']+.055); tri=lambda q:(lambda t:t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])])(np.concatenate([q[:,[0,1,2]],q[:,[0,2,3]]]))
def long(Q,A,B,ref):   # le long d'un membre : le tour (en mètres, plié en deux : les rayures se rejoignent dans le dos), la longueur
    a=B-A; l=np.linalg.norm(a); a=a/l; v=(Q-A)@a; x=Q-A-v[:,None]*a; f=np.array(ref,float); f-=a*(f@a); f/=np.linalg.norm(f); g=np.cross(a,f); return np.abs(np.arctan2(x@g,x@f)),v
def patron(Q,be,w,haut):
    b=np.unique(be); 
    if haut: b=b[Q[b][:,2]<nz-.06]
    d=np.minimum(cKDTree(Q[b]).query(Q)[0],1.); s=Q[:,0]>0; U=np.zeros((len(Q),8)); U[:,:3]=Q; U[:,3]=d; U[:,7]=-.05
    for q,k,sg in (('L',s,1),('R',~s,-1)):
        A,Bj=(jd['upperarm01.'+q],jd['wrist.'+q]) if haut else (jd['upperleg01.'+q],jd['foot.'+q]); ax_=Bj-A; ax_/=np.linalg.norm(ax_); X_=Q[k]-A; v=X_@ax_; f=np.array([0,-1.,0]); f-=ax_*(f@ax_); f/=np.linalg.norm(f); g_=np.cross(ax_,f)*sg; r_=np.linalg.norm(X_-v[:,None]*ax_,axis=1); U[k,4]=X_@g_; U[k,5]=X_@f; U[k,6]=v; U[k,7]=np.clip(np.minimum(v-.010,.085-r_+.14*np.clip((w[k][:,[IO[x] for x in ('bras0','bras1','avant0','avant1')]].sum(1)-.55)/.35,0,1)),-.05,.05) if haut else .05*sg
    return U
PU=[];PV=[]
for n,k in (('veste','v'),('pantalon','p')):
    P,Q,q=R[k+'_V'].copy(),R[k+'_Q'],R[k+'_F']; t=tri(q); E=np.concatenate([q[:,[0,1]],q[:,[1,2]],q[:,[2,3]],q[:,[3,0]]]); E=E[E[:,0]!=E[:,1]]; m=len(P); c1=np.bincount(E.ravel(),minlength=m)[:,None]
    for w_ in (.55,-.50)*3: P+=w_*((np.stack([np.bincount(E[:,0],P[E[:,1],a],minlength=m)+np.bincount(E[:,1],P[E[:,0],a],minlength=m) for a in range(3)],1))/c1-P)
    if k=='v': w=poids(Q,q,10); h=np.clip((Q[:,2]-hz+.01)/.075,0,1); h=h*h*(3-2*h); br=w[:,[IO[x] for x in('bras0','bras1','avant0','avant1')]].sum(1); w[:,IO['buste']]+=w[:,IO['bassin']]+w[:,IO['cuisse0']]+w[:,IO['cuisse1']]; w[:,[IO['bassin'],IO['cuisse0'],IO['cuisse1']]]=0; x=w[:,IO['buste']].copy(); w[:,IO['buste']]=x*h; w[:,IO['bassin']]=x*(1-h); cq=np.clip((hz+.045-Q[:,2])/.075,0,1)*.62*(Q[:,1]<np.median(Q[:,1])+.05); dq=np.clip(.5+Q[:,0]/.05,0,1); by=w[:,IO['bassin']].copy(); w[:,IO['bassin']]=by*(1-cq); w[:,IO['cuisse1']]=by*cq*dq; w[:,IO['cuisse0']]=by*cq*(1-dq); vV,vT,vQ=P,t,Q
    else:
        w=poids(Q,q,10); 
        for s in '01': w[:,IO['tibia'+s]]+=w[:,IO['pied'+s]]; w[:,IO['pied'+s]]=0
        x=w[:,IO['buste']]; w[:,IO['bassin']]+=x; w[:,IO['buste']]=0; zo=np.median(vV[np.unique(R['v_B'])][vQ[np.unique(R['v_B'])][:,2]<zu][:,2]); t=t[P[t][:,:,2].min(1)<zo+(.045 if hz-HB_["bas"]<hz else .018)]   # le haut du pantalon, sous le pull : inutile
    U=patron(Q,R[k+'_B'],w,k=='v'); O[n+'_P']=U.astype('f4'); met(n,P,t,w); PV.append(P); PU.append(U); a_=np.linalg.norm(np.cross(P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]]),axis=1).sum()/2; P2,F2=reduire(P,t,(11000 if k=='v' else 8000)*2); ii=suivre(P,t,w,P2,F2); met(n+'_l',P2,F2,w[ii]); O[n+'_l_P']=U[ii].astype('f4')
# le col : une bande rabattue autour du cou, ouverte devant, deux pointes
N=nor(vV,vT); be=R['v_B']; b=np.unique(be); b=b[vQ[b][:,2]>nz-.06]; b=b[np.abs(vQ[b][:,0])<.10]; L=vV[b]; cc=L.mean(0); ax=J['tete']-J['cou']; ax/=np.linalg.norm(ax); ax=ax*.8+np.array([0,0,.2]); ax/=np.linalg.norm(ax); fx=np.array([1.,0,0]); fy=np.cross(ax,fx); an=np.arctan2((L-cc)@fx,-((L-cc)@fy)); o=np.argsort(an); an=an[o]; L=L[o]; print('encolure',len(L),cc.round(3))
bv=BVHTree.FromPolygons(vV.tolist(),vT.tolist()); OUV=dict(chemise=.03,v=.42).get(HB['col'],0); th=np.r_[np.linspace(OUV,.75,22),np.linspace(.75,2*np.pi-.75,110)[1:-1],np.linspace(2*np.pi-.75,2*np.pi-OUV,22)]; ag=(th+np.pi)%(2*np.pi)-np.pi
f=lambda a:np.stack([np.interp(a,np.r_[an-2*np.pi,an,an+2*np.pi],np.r_[L[:,i],L[:,i],L[:,i]]) for i in range(3)],1); B=f(ag)
def lb(B,n,ferme):
    for _ in range(n):
        if ferme: B=B*.4+.3*(np.roll(B,1,0)+np.roll(B,-1,0))
        else: B[1:-1]=B[1:-1]*.4+.3*(B[:-2]+B[2:])
    return B
def coque(nom,G_,ep,code,ferme=False,tour=None):   # une étoffe épaisse : la grille, son envers, ses bords
    nn,mm=G_.shape[:2]; gV=G_.reshape(-1,3); ix=lambda i,j:(i%nn)*mm+j; gT=np.array([t for i in range(nn-(0 if ferme else 1)) for j in range(mm-1) for t in ((ix(i,j),ix(i+1,j),ix(i+1,j+1)),(ix(i,j),ix(i+1,j+1),ix(i,j+1)))]); no=nor(gV,gT)
    if (no*tour).sum()<0: gT=gT[:,::-1]; no=-no
    g2=gV-no*ep; T2=np.concatenate([gT,gT[:,::-1]+len(gV)]); bs=[[ix(i,mm-1) for i in range(nn+(1 if ferme else 0))],[ix(i,0) for i in range(nn+(1 if ferme else 0))]]
    if not ferme: bs+=[[ix(0,j) for j in range(mm)],[ix(nn-1,j) for j in range(mm)]]
    for bo in bs: T2=np.concatenate([T2,[t for a,b_2 in zip(bo[:-1],bo[1:]) for t in ((a,b_2,b_2+len(gV)),(a,b_2+len(gV),a+len(gV)))]])
    cV=np.concatenate([gV,g2]); lo=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G_[:,mm//2],axis=0),axis=1))]; hi=np.r_[0,np.cumsum(np.linalg.norm(np.diff(G_.mean(0),axis=0),axis=1))]; u_=np.repeat(lo,mm); v_=np.tile(hi,nn); dd=np.minimum(hi.max()-v_,9 if ferme else np.minimum(u_,lo[-1]-u_)); U=np.zeros((len(gV),8)); U[:,0]=u_; U[:,2]=v_; U[:,3]=np.clip(dd,0,1); U[:,7]=code; met(nom,cV,T2,seul(len(cV),'buste')); O[nom+'_P']=np.tile(U,(2,1)).astype('f4'); return cV
def anneau(B,prof,colle,larg=None,ferme=False,depl=None):   # un profil (écart, hauteur) promené autour du cou, posé sur l'étoffe à partir du rang « colle »
    rad=B-B.mean(0); rad-=np.outer(rad@ax,ax); rad/=np.linalg.norm(rad,axis=1)[:,None]; G_=[]
    for i in range(len(B)):
        li=[]
        for j,(r_,h_) in enumerate(prof):
            k=larg[i] if larg is not None and j>4 else 1; hh=prof[4][1] if larg is not None else 0; p=B[i]+rad[i]*(r_*(1+(k-1)*.75))+ax*(hh+(h_-hh)*k if j>4 else h_)
            if depl is not None: p=p+depl(i,j)
            if j>=colle:
                h,n,_,d=bv.find_nearest(Vector(p)); h,n=np.array(h),np.array(n); e=(p-h)@n; m_=.0045 if larg is None else .0080; t=min(1,(j-colle+1)/4)
                if e<m_: p=p+n*(m_-e)
                elif larg is not None: p=p-n*(e-m_)*t*.85
            li.append(p)
        G_.append(li)
    return np.array(G_),rad
sty=HB['col']
if sty in('chemise','v'):   # le grand col à pointes des années 80, rabattu sur le pull ; (le pied de col touche le cou)
    B=lb(B,14,False); B=B+(cc-B)*.10; prof=[(-.004,-.006),(-.006,.004),(-.006,.012),(-.003,.0165),(.002,.0175),(.009,.0135),(.016,.006),(.023,-.002),(.030,-.010),(.034,-.016),(.038,-.022)]; dm=np.minimum(th,2*np.pi-th); larg=1+(.80 if sty=='chemise' else .70)*np.clip(1-(dm-OUV)/.75,0,1)**1.3; tg=np.gradient(B,axis=0); tg/=np.linalg.norm(tg,axis=1)[:,None]; G_,rad=anneau(B,prof,5,larg,depl=lambda i,j:tg[i]*(1 if th[i]<np.pi else -1)*.044*max(0,(j-4)/6)*np.clip(1-(dm[i]-OUV)/.75,0,1))
    for _ in range(3): G_[1:-1,5:]=G_[1:-1,5:]*.5+.25*(G_[:-2,5:]+G_[2:,5:])
    coque('col',G_,.0016,.6,tour=np.repeat(rad,len(prof),0)+ax*.8)
if sty in('v','chemise','capuche'):   # la chemise sous le pull : le devant et le tour du cou, un rien en dessous ; ouverte en petit V sur la gorge
    c_=vQ[vT].mean(1); k=(c_[:,2]>nz-dict(chemise=.075,capuche=.10).get(sty,.150))&(np.abs(c_[:,0])<.075)&(c_[:,1]<vQ[:,1].mean()+.02); t_=vT[k]; u=np.unique(t_); r=np.full(len(vV),-1); r[u]=np.arange(len(u)); X_=vV[u]-N[u]*.0042; U=np.zeros((len(u),8)); U[:,:3]=vQ[u]; U[:,3]=.5; U[:,7]=.8; met('chemise',X_,r[t_],seul(len(u),'buste')); O['chemise_P']=U.astype('f4')
if sty in('chemise','v','capuche'):   # la bordure côtelée de l'encolure
    pass
def lisere(nom,prof,code,des=0.,ferme=True,n=140):
    a=np.linspace(0,2*np.pi,n,endpoint=False); a=(a+np.pi)%(2*np.pi)-np.pi; b_=lb(f(a),20,True); G_,rad=anneau(b_,prof,99,ferme=True); return G_,rad,b_
if 0:
    G_,rad,_=lisere('bord',[(.0055,-.0145),(.0075,-.010),(.0062,-.0045),(.002,-.001),(-.003,-.002)],.7); coque('bord',G_,.0018,.7,True,tour=np.repeat(rad,5,0))
if sty=='roule':   # le col roulé : il monte sous le menton et se rabat
    pr=[(.004,-.010),(.002,.000),(-.004,.010),(-.007,.022),(-.007,.034),(-.004,.0395),(.001,.0400),(.0055,.0360),(.0075,.028),(.0085,.018),(.0095,.008),(.0098,.000),(.0080,-.005),(.0050,-.0055)]; G_,rad,b_=lisere('roule',pr,.7)
    Pt=cKDTree(V); an_=np.linspace(0,2*np.pi,len(b_),endpoint=False)
    for j in range(2,len(pr)): G_[:,j]+=rad*(.0012*np.sin(an_*5+j*.3)+.0008*np.sin(an_*11+1))[:,None]+ax*(.0016*np.sin(an_*3+1))[:,None]
    coque('roule',G_,.0022,.7,True,tour=np.repeat(rad,len(pr),0))
if sty=='tee' and HB.get('court'):   # le vrai col de tee-shirt : une côte plate, collée au tissu
    G_,rad,b_=lisere('bord',[(.0048,-.0135),(.0056,-.0100),(.0052,-.0040),(.0030,.0002),(-.0010,.0008),(-.0035,-.0010)],.7); coque('bord',G_,.0012,.7,True,tour=np.repeat(rad,6,0))
elif sty=='tee':   # l'encolure ronde d'un tee-shirt
    G_,rad,b_=lisere('bord',[(.0035,-.012),(.0062,-.0085),(.0068,-.002),(.0050,.0045),(.0010,.0068),(-.0030,.0050),(-.0045,-.001)],.7); coque('bord',G_,.0016,.7,True,tour=np.repeat(rad,7,0))
if sty=='capuche':   # la capuche : le bord croisé devant, le sac rabattu dans le dos
    a=np.linspace(-np.pi,np.pi,181); s_=np.sign(a); k=np.abs(a)/np.pi; B=lb(f(a),14,True); pr=[(.004,-.012),(.0065,-.002),(.0060,.010),(.0025,.0185),(-.003,.0190),(-.005,.012),(-.005,.002)]; dos=np.exp(-((np.abs(a)-np.pi)/1.15)**2); dev=np.exp(-np.abs(a/.60)**1.7)
    def dp(i,j): return np.array([0,.012*dos[i],0])*(j>0)+ax*(.006*dos[i]*(j in(2,3,4)) -.052*dev[i])+np.array([0,-.004,0])*dev[i]
    G_,rad=anneau(B,pr,99,depl=dp); coque('tourcap',G_,.0022,.65,tour=np.repeat(rad,len(pr),0))
    sac=[]   # le sac : une poche molle, large en haut, en pointe arrondie en bas, plissée
    for i,t in enumerate(np.linspace(0,1,23)):
        li=[]
        for u in np.linspace(-1,1,41): 
            x=u*(.058*(1-.42*t**2.2)); z=J['cou'][2]+.004-.125*t+.010*u*u*(1-t); p=np.array([x,.30,z]); h,n,_,d=bv.ray_cast(Vector(p),Vector((0,-1,0))); y=(np.array(h)[1] if h is not None else .05); go=(np.sin(np.pi*min(1,t*1.08+.04))**.55)*(1-abs(u)**3.0)*.040+.004; li.append([x,y+go+.0022*np.sin(t*15+u*3)*(1-abs(u)),z+.004*np.sin(u*9)*t])
        sac.append(li)
    coque('sac',np.array(sac),.003,.65,tour=np.tile([0,1.,.2],(23*41,1)))

# les chaussures : des baskets de 1990 (tige, bout, semelle, lacets)
def nappeg(L,ferme):
    G_=np.array(L); nn,mm=G_.shape[:2]; ix=lambda i,j:i*mm+(j%mm); return G_.reshape(-1,3),np.array([t for i in range(nn-1) for j in range(mm if ferme else mm-1) for t in ((ix(i,j),ix(i+1,j),ix(i+1,j+1)),(ix(i,j),ix(i+1,j+1),ix(i,j+1)))])
SO=.016; LP=.172
def tube(C,r,m=6):
    C=np.array(C,float); T_=np.gradient(C,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; up=np.array([.1,.2,1.]); A_=np.cross(T_,up); A_/=np.linalg.norm(A_,axis=1)[:,None]; B_=np.cross(A_,T_); a=np.linspace(0,2*np.pi,m,endpoint=False); return nappeg([[C[i]+r*(A_[i]*np.cos(x)+B_[i]*np.sin(x)) for x in a] for i in range(len(C))],True)
for s,q in (('0',-1),('1',1)):
    A=np.array(I['os']['pied'+s]); dv=np.array([q*.13,-1,0]); dv/=np.linalg.norm(dv); la=np.array([-dv[1],dv[0],0])*1.; o_=np.array([A[0],A[1],0]); pos=lambda y,x,z:o_+dv*y+la*x+np.array([0,0,z])
    y0,y1=-.043,-.043+LP; tt=np.r_[np.linspace(0,.12,7),np.linspace(.12,.88,24)[1:],np.linspace(.88,1,10)[1:]]
    lw=lambda t:np.interp(t,[0,.03,.08,.2,.42,.62,.75,.86,.94,.98,1],[.004,.017,.0245,.0285,.0275,.0325,.0350,.0325,.0235,.0135,.003]); cx=lambda t:q*(-.006*np.sin(np.clip((t-.3)/.7,0,1)*np.pi)); hh=lambda t:np.interp(t,[0,.05,.15,.30,.42,.55,.68,.80,.92,1],[.044,.060,.066,.068,.063,.052,.042,.036,.030,.016])
    G1=[]
    for t in tt:
        w,h_=lw(t),hh(t); r=[]
        for a in np.linspace(0,2*np.pi,30,endpoint=False): c_,s_=np.cos(a),np.sin(a); n_=2.6 if s_<0 else 2.1; x=np.sign(c_)*abs(c_)**(2/n_)*w; z=np.sign(s_)*abs(s_)**(2/n_)*h_/2+h_/2; r.append(pos(y0+t*LP,cx(t)+x*(1-.10*(z/h_)),z+.002+.004*max(0,t-.75)))
        G1.append(r)
    gV,gT=nappeg(G1,True); ns=nor(gV,gT); 
    if (ns@np.array([0,0,1.])*(gV[:,2]>.04)).sum()<0: gT=gT[:,::-1]
    tz=np.repeat(tt,30); vb=tz>.80; k=gV[gT].mean(1)[:,2]; toe=tz[gT].mean(1)
    met('tige'+s,gV,gT,seul(len(gV),'pied'+s)); U=np.zeros((len(gV),8)); U[:,0]=tz; U[:,2]=gV[:,2]; U[:,3]=.5; U[:,7]=.9; O['tige'+s+'_P']=U.astype('f4')
    G2=[]
    for z,e in ((-SO,-.004),(-SO+.002,.0015),(-SO+.006,.0035),(.004,.0040),(.0085,.0036),(.0095,.0012)):
        t2=np.linspace(0,1,34); L_=[pos(y0+t*LP+(-.0035 if t<.02 else .0035 if t>.98 else 0),cx(t)+lw(t)+e,z+.004*max(0,t-.75)) for t in t2]+[pos(y0+t*LP+(-.0035 if t<.02 else .0035 if t>.98 else 0),cx(t)-lw(t)-e,z+.004*max(0,t-.75)) for t in t2[::-1]]; G2.append(L_)
    sV,sT=nappeg(G2,True); n0=len(sV); bas_=[i for i in range(68)]; sV=np.r_[sV,[sV[:68].mean(0)]]; sT=np.r_[sT,[(i,(i+1)%68,n0) for i in range(68)]]; met('semelle'+s,sV,sT,seul(len(sV),'pied'+s))
    bs=BVHTree.FromPolygons(gV.tolist(),gT.tolist()); LV=[];LT=[]; su=lambda y,x,e:(lambda r:np.array(r[0])+[0,0,e] if r[0] is not None else pos(y,x,.05))(bs.ray_cast(Vector(pos(y,x,.2)),Vector((0,0,-1))))
    for k_ in range(5):
        y=y0+LP*(.40+.075*k_); w=.0125+.001*k_
        for g_ in (1,-1): C=[su(y+(.011*j_/8 if g_>0 else .011*(1-j_/8)),-w+2*w*j_/8,.0012+.0012*(g_>0)) for j_ in range(9)]; a_,b_1=tube(C,.0019); LT.append(b_1+sum(map(len,LV))); LV.append(a_)
    LV=np.concatenate(LV); met('lacets'+s,LV,np.concatenate(LT),seul(len(LV),'pied'+s))

if NOMB=='fille4':
    PL=(V-tH)@RH; bt=BVHTree.FromPolygons(PL.tolist(),T.tolist()); ec=abs((np.array(I['os']['oeil1'])-tH)@RH)[0]; GV=[];GT=[]
    def fil(C,r,n):
        a_,b_1=tube(C,r,8); GT.append((b_1+sum(map(len,GV)),n)); GV.append(a_)
    yn=min(bt.ray_cast(Vector((x,-.3,z)),Vector((0,1,0)))[0][1] for x in (0,.012,.026,.04) for z in (.012,.0)); yv=yn+.0125; fy=lambda x:yv+.0+.30*max(0,abs(x)-.022)**1.15*2.0
    for q in (1,-1):
        a=np.linspace(0,2*np.pi,49); se=lambda v,p:np.sign(v)*np.abs(v)**p; C=[(q*ec*1.03+.0205*se(np.cos(x),.70),fy(q*ec*1.03+.0205*se(np.cos(x),.70)),-.0025+.0150*se(np.sin(x),.80)+.0030*np.cos(x)*np.clip(np.sin(x),0,1)) for x in a]; fil(C,.00068,'monture'); xe=ec*1.03+.0205; fil([(q*xe,fy(xe),.004),(q*(xe+.006),fy(xe)+.003,.0050),(q*(xe+.009),fy(xe)+.012,.0050),(q*.0735,.035,.003),(q*.0765,.062,.000),(q*.076,.074,-.008),(q*.074,.080,-.018)],.0013,'branche')
    fil([(-ec*1.03+.0205,fy(.006),.002),(-.002,fy(0)-.0015,.0060),(.002,fy(0)-.0015,.0060),(ec*1.03-.0205,fy(.006),.002)],.0007,'monture'); fil([(-ec*1.03+.016,fy(.012),.0105),(0,fy(0)-.001,.0120),(ec*1.03-.016,fy(.012),.0105)],.0006,'monture')
    GV=np.concatenate(GV); mq=(np.abs(GV[:,0])<.052); av_=0
    for p in GV[mq][::3]:
        h=bt.ray_cast(Vector((p[0],-.3,p[2])),Vector((0,1,0)))[0]
        if h is not None: av_=max(av_,p[1]+.0032-h[1])
    print('lunettes avancees de',av_); GV[:,1]-=av_*np.clip((.045-GV[:,1])/.05,0,1); GV=GV@RB.T+tH
    for n in ('monture','branche'): t_=np.concatenate([b for b,m in GT if m==n]); u=np.unique(t_); r=np.full(len(GV),-1); r[u]=np.arange(len(u)); met(n,GV[u],r[t_],seul(len(u),'tete'))
# les sourcils et les cils : des poils
PL=(V-tH)@RH; bt=BVHTree.FromPolygons(PL.tolist(),T.tolist()); rg=np.random.default_rng(3); P=[];F=[]
def face(x,z,e=.0003): h,n,i,d=bt.ray_cast(Vector((x,-.2,z)),Vector((0,1,0))); return np.array(h)+np.array(n)*e
def poil(Q,ws):
    b=len(P)
    for p,w in zip(Q,ws): P.extend([p+np.array([0,0,w]),p-np.array([0,0,w]),p+np.array([0,-w,0])])
    for i in range(len(Q)-1):
        for m in range(3): y=(m+1)%3; F.extend([(b+3*i+m,b+3*i+y,b+3*i+3+y),(b+3*i+m,b+3*i+3+y,b+3*i+3+m)])
SO_=dict(copain1=(.0150,.0180,.0140,.0021,190,.00015),copain2=(.0145,.0175,.0140,.0026,250,.00017),copain3=(.0130,.0170,.0140,.0025,320,.00018),copain4=(.0155,.0185,.0135,.0020,160,.00015),garcon1=(.0160,.0180,.0135,.0021,140,.00014),garcon2=(.0112,.0152,.0140,.0025,300,.00018),garcon3=(.0118,.0156,.0138,.0022,210,.00016),fille4=(.0165,.0195,.0150,.0020,170,.00015))[NOMB]   # hauteur au nez, au milieu, à la tempe ; épaisseur ; nombre de poils
for q in (1,-1):
    for k in range(SO_[4]):
        t=rg.random()**.9; x=.0105+.0325*t; zc=np.interp(t,[0,.60,1],SO_[:3]); z=zc+rg.uniform(-1,1)*SO_[3]*(1.05-.75*t); l=rg.uniform(.0042,.0070); a=(.60 if NOMB in('garcon2','garcon3') else 1.05)*(1-t)**2-.30*t+.10; poil([face(q*(x+l*s*np.cos(a)),z+l*s*np.sin(a)) for s in (0,.5,1)],(SO_[5],SO_[5]*.85,.00003))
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
P=np.array(P)@RB.T+tH; met('sourcils',P,np.array(F),seul(len(P),'tete'))
for s in ('','-l'): H=np.load(f'calotte{s}.npz'); u=np.unique(H['T']); r=np.full(len(H['V']),-1); r[u]=np.arange(len(u)); met('calotte'+s.replace('-','_'),H['V'][u],r[H['T']],seul(len(u),'tete'))
# les bras ramenés le long du corps, puis tout à l'échelle du jeu, posé sur les semelles
AN=np.arctan(ECART); lb_=I['os']
# l'hiver et la chasse : la doudoune matelassée, le bonnet et son pompon, l'écharpe ; le col et le ceinturon de la combinaison
Uv=O['veste_P'].astype(float); E=np.concatenate([vT[:,[0,1]],vT[:,[1,2]],vT[:,[2,0]]]); c1=np.maximum(1,np.bincount(E.ravel(),minlength=len(vV)))[:,None]; V1=vV.copy()
for _ in range(30): V1+=.5*(np.stack([np.bincount(E[:,0],V1[E[:,1],a],minlength=len(V1))+np.bincount(E[:,1],V1[E[:,0],a],minlength=len(V1)) for a in range(3)],1)/c1-V1)
sL=lambda u:(lambda q:q*q*(3-2*q))(np.clip(u,0,1)); mc=sL(Uv[:,7]/.010+.5); on=lambda x,p:np.abs(np.sin(np.pi*x/p))**.62; pf=(1-mc)*on(Uv[:,2]-Uv[:,2].min(),.050)+mc*on(Uv[:,6],.044); pf*=.25+.75*sL(np.abs(Uv[:,7])/.016); bo_=sL((Uv[:,3]-.004)/.014); bh=np.unique(R['v_B']); hb=vQ[:,2]>nz-.03
Vb=V1.copy(); N1=nor(V1,vT); V1=V1+N1*(.0035+.0125*pf*np.where(hb,.3,bo_))[:,None]; met('doudoune',V1,vT,O['veste_U']); O['doudoune_P']=O['veste_P']; P2,F2=reduire(V1,vT,22000); ii=suivre(V1,vT,dense(O['veste_U']),P2,F2); met('doudoune_l',P2,F2,O['veste_U'][ii]); O['doudoune_l_P']=O['veste_P'][ii]
bv=BVHTree.FromPolygons(V1.tolist(),vT.tolist())
pr=[(.004,-.030),(.018,-.032),(.029,-.020),(.031,-.002),(.026,.014),(.014,.022),(.002,.016),(-.002,.004)]; G_,rad,b_=lisere('echarpe',pr,.7); a_=np.linspace(0,2*np.pi,len(b_),endpoint=False)
for j in range(len(pr)): G_[:,j]+=rad*(.0032*np.sin(a_*3+j*.9)+.0016*np.sin(a_*8+j))[:,None]+ax*(.0040*np.sin(a_*2+1+j*.2)-.010*np.cos(a_))[:,None]
coque('echarpe',G_,.0022,.7,True,tour=np.repeat(rad,len(pr),0))
G_=[]   # le pan qui pend devant
for u in np.linspace(-1,1,11):
    li=[]
    for t in np.linspace(0,1,30):
        x=.030+.004*np.sin(t*5)+u*.024*(1-.35*np.exp(-t*9)); z=B[0][2]-.004-.170*t; h,n,_,d=bv.ray_cast(Vector((x,-.4,z)),Vector((0,1,0))); y=np.array(h)[1] if h is not None else -.08; li.append((x,y-.006-.012*np.exp(-t*7)-.0014*np.sin(u*5+t*8),z))
    G_.append(li)
coque('pan',np.array(G_),.0022,.7,tour=np.tile([0,-1.,0],(11*30,1)))
CT=np.array([0,.062,.02]); zr=lambda a:.034+(-.012-.034)*sL((np.abs(a)-.5)/.75)+(-.040+.012)*sL((np.abs(a)-1.75)/.9); nA,nE=96,34; aa=np.linspace(-np.pi,np.pi,nA,endpoint=False); RR=np.zeros((nA,nE)); DI=np.zeros((nA,nE,3))
for i,a in enumerate(aa):
    e0=np.arctan2(zr(a)-CT[2],.088)
    for j in range(nE): e=e0+(np.pi/2-e0)*j/(nE-1); d=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]); DI[i,j]=d; h=bt.ray_cast(Vector(CT+d*.30),Vector(-d))[0]; RR[i,j]=np.linalg.norm(np.array(h)-CT) if h is not None else .09
RR=np.minimum(RR,.118); RM=RR.copy()
for _ in range(5): RM=np.maximum(RM,(np.roll(RM,1,0)+np.roll(RM,-1,0))/2)
for _ in range(16): RM=(np.roll(RM,1,0)+np.roll(RM,-1,0)+2*RM)/4; RM[:,1:-1]=(RM[:,:-2]+RM[:,2:]+2*RM[:,1:-1])/4
RM[:,-1]=RM[:,-1].mean(); tj=np.linspace(0,1,nE); ep=.0115+.010*sL((tj-.35)/.6)+.0010*np.sin(tj*26); X_=lambda Q:Q@RB.T+tH; dr=lambda G_:np.concatenate([(DI[:,:1]*[1,1,.0]).repeat(G_.shape[1],1).reshape(-1,3)])
def tete_(n): O[n+'_U']=seul(len(O[n+'_V']),'tete').astype('f4')
G_=X_((CT+DI*(np.maximum(RM,RR)+ep)[:,:,None]).reshape(-1,3)).reshape(nA,nE,3); coque('bonnet',G_[:,:-1],.0020,.7,True,tour=(DI[:,:-1]).reshape(-1,3)); tete_('bonnet')
k_=[0,2,4,6,7,8]; r0=np.maximum(RM,RR); G_=np.stack([CT+DI[:,k]*(r0[:,k]+.0115+e)[:,None]+[0,0,dz] for k,e,dz in ((0,.000,-.004),(0,.0050,-.006),(1,.0085,0),(3,.0095,0),(5,.0090,0),(7,.0070,0),(8,.0010,0))],1); G_=X_(G_.reshape(-1,3)).reshape(nA,7,3); coque('revers',G_,.0016,.7,True,tour=DI[:,:7].reshape(-1,3)); tete_('revers')
ico=bpy.data.meshes.new('i'); import bmesh; b_m=bmesh.new(); bmesh.ops.create_icosphere(b_m,subdivisions=4,radius=1.); b_m.to_mesh(ico); q_=np.array([v.co[:] for v in ico.vertices]); t_=np.array([list(p.vertices) for p in ico.polygons]); r1=np.random.default_rng(5); so=CT+[0,.004,RM[0,-1]+.036]
rq=1+.16*r1.random(len(q_))*(r1.random(len(q_))>.4)-.05; X1=X_(so+q_*.0265*rq[:,None]); met('pompon',X1,t_,seul(len(X1),'tete')); U=np.zeros((len(X1),8)); U[:,:3]=q_*.05; U[:,3]=.5; U[:,7]=.82; O['pompon_P']=U.astype('f4')
# le blouson (bomber) : le nylon qui blouse au-dessus des bords-côtes, les plis mous, le petit col en tricot
r2_=np.random.default_rng(8); pl_=np.zeros(len(Vb))
for _ in range(34): d_=r2_.normal(size=3)*[1,1,.55]; d_/=np.linalg.norm(d_); fq=r2_.uniform(35,150); pl_+=np.sin(Vb@d_*fq+r2_.uniform(0,6))*.0009*np.sqrt(60/fq)
do=Uv[:,3]; bl=sL((do-.027)/.024); so_=np.exp(-((do-.050)/.022)**2); ga_=np.where(hb,.35,1.); Nb=nor(Vb,vT); Vb=Vb+Nb*(.0022+(.0075*bl+.0095*so_*(do<.3)+pl_*bl*(.6+.9*so_))*ga_)[:,None]; Vb[:,2]-=.0050*so_*(Uv[:,7]<0)
def bord_net(W,k,band,H=2,fo=.055):   # l'ourlet et les poignets : un bord régulier, sans dents
    c=W[k].mean(0); n=np.linalg.svd(W[k]-c)[2]; pr=lambda P:((P-c)@n[0],(P-c)@n[1],(P-c)@n[2]); u,v,h=pr(W[k]); a=np.arctan2(v,u); F=lambda a:np.stack([np.ones_like(a)]+[f(j*a) for j in range(1,H+1) for f in (np.cos,np.sin)],1)
    ch=np.linalg.lstsq(F(a),h,rcond=None)[0]; cr=np.linalg.lstsq(F(a),np.hypot(u,v),rcond=None)[0]; o=np.argsort(a); aa=np.r_[a[o]-2*np.pi,a[o],a[o]+2*np.pi]; eh=np.tile((F(a)@ch-h)[o],3); er=np.tile((F(a)@cr-np.hypot(u,v))[o],3); from scipy.ndimage import uniform_filter1d as uf
    u,v,h=pr(W[band]); a=np.arctan2(v,u); q=1-sL(do[band]/fo); l=np.hypot(u,v)+1e-9; W=W.copy(); dr=np.interp(a,aa,uf(er,3))*q; dh=np.interp(a,aa,uf(eh,3))*q; W[band]+=(u/l*dr)[:,None]*n[0]+(v/l*dr)[:,None]*n[1]+dh[:,None]*n[2]; return W
for _t in (Uv[:,7]<0,(Uv[:,7]>=0)&(vQ[:,0]>0),(Uv[:,7]>=0)&(vQ[:,0]<=0)):
    _k=np.array([i for i in bh if _t[i] and vQ[i,2]<nz-.06]); _b=np.nonzero(_t&(do<.055))[0]; Vb=bord_net(Vb,_k,_b) if len(_k)>8 else Vb; print('bord',len(_k),len(_b))
def ecarter(W,ep=.0065):   # l'ourlet passe toujours par-dessus le jean
    bp_=BVHTree.FromPolygons(O['pantalon_V'].tolist(),O['pantalon_T'].tolist()); W=W.copy(); k=np.nonzero((Uv[:,7]<0)&(W[:,2]<Vb[:,2].min()*0+W[Uv[:,7]<0][:,2].min()+.085))[0]; d=np.zeros(len(W))
    ct=W[k][:,:2].mean(0)
    for i in k:
        u=np.array([*(W[i,:2]-ct),0]); l=np.linalg.norm(u)+1e-9; u/=l; h=bp_.ray_cast(Vector([ct[0]+u[0]*.4,ct[1]+u[1]*.4,W[i,2]]),Vector(-u))
        if h[0] is not None: m=np.linalg.norm(np.array(h[0])[:2]-ct); d[i]=max(0,m+ep-l)
    E_=np.concatenate([vT[:,[0,1]],vT[:,[1,2]],vT[:,[2,0]]]); 
    for _ in range(16): M=np.zeros(len(W)); c_n=np.zeros(len(W)); np.add.at(M,E_[:,0],d[E_[:,1]]); np.add.at(c_n,E_[:,0],1); d=np.maximum(d,1.06*M/np.maximum(c_n,1)*(Uv[:,7]<0)*np.clip((W[Uv[:,7]<0][:,2].min()+.13-W[:,2])/.05,0,1)) if _<8 else np.where(Uv[:,7]<0,np.maximum(d*.35+.65*M/np.maximum(c_n,1),d*.9),d)
    q=np.c_[W[:,:2]-ct,0*W[:,0]]; return W+q/(np.linalg.norm(q,axis=1)[:,None]+1e-9)*d[:,None]
if NOMB[:4]=='copa':
    V_=ecarter(O['veste_V'],.005).astype('f4'); dv_=V_-O['veste_V']; ii=cKDTree(O['veste_V']).query(O['veste_l_V'])[1]; O['veste_l_V']=(O['veste_l_V']+dv_[ii]).astype('f4'); O['veste_V']=V_
Vb=ecarter(Vb); vT0=vT
# il se porte ouvert, sur un tee-shirt blanc : les deux pans s'écartent, et l'on voit le tee-shirt et la doublure orange
HP_=dict(garcon1=.43,garcon2=.43,garcon3=.43,fille4=.44).get(NOMB,.487); xq=Uv[:,0]; zq=Uv[:,2]-(hz-HB_['bas']); yq=Uv[:,1]-float(np.median(R['v_Q'][np.abs(R['v_Q'][:,0])<.05][:,1]))
# près du cou, le buste penche : « devant » se compte à partir du milieu de chaque tranche, sinon l'encolure du dos passait pour le devant et se trouait
tz=(Uv[:,7]<0)&(np.abs(xq)<.05); z_c=np.linspace(HP_-.20,HP_+.02,23); m_c=np.array([(lambda a:(a.min()+a.max())/2 if len(a)>4 else np.nan)(yq[tz&(np.abs(zq-z)<.014)]) for z in z_c]); g_c=~np.isnan(m_c); cor_=np.interp(zq,z_c[g_c],m_c[g_c])*sL((zq-(HP_-.17))/.07); print('milieu du col',np.round(m_c,3)); yq=yq-cor_; Pb_=O['veste_P'].copy(); Pb_[:,1]-=cor_.astype(Pb_.dtype); dv=(Uv[:,7]<0)&(yq<-.012)
wo=.026+.022*sL((HP_-.05-zq)/.13)   # la même largeur est écrite dans sculpte.js (OUVR)
N0=nor(V1*0+vV,vT); Vt=ecarter(Vb*0+(vV+c1*0)-N0*.001,.004); kt=np.zeros(len(vV),bool); kt[(Uv[:,7]<0)&(yq<-.006-.030*sL((zq-(HP_-.13))/.06))&(np.abs(xq)<.105-.040*sL((zq-(HP_-.13))/.06))]=1
tt=vT[kt[vT].all(1)]; u_=np.unique(tt); rr_=np.full(len(vV),-1); rr_[u_]=np.arange(len(u_)); Xt=Vt[u_]-N0[u_]*.004; met('teeb',Xt,rr_[tt],O['veste_U'][u_]); Pt=Pb_[u_].copy(); Pt[:,3]=.5; Pt[:,7]=.40; O['teeb_P']=Pt
tb=np.where(dv,1-sL((np.abs(xq)-wo)/.060),0); hd_=.45+.55*sL((zq-.02)/.08); Vb=Vb+np.c_[np.sign(xq)*.010*tb*hd_,-.014*tb*hd_,0*tb]
# le bord de chaque pan tombe droit : les plis de la toile s'effacent le long de la fermeture
for q_ in (-1,1):
    be=np.where(dv&(xq*q_>0)&(np.abs(np.abs(xq)-wo)<.016))[0]; R_=np.c_[Vb[be,0]-xq[be],Vb[be,1]]; ou_=np.where(dv&(xq*q_>0)&(np.abs(xq)<wo+.045))[0]; zz=np.linspace(zq[be].min(),zq[be].max(),70)
    lis=np.stack([(R_*w_[:,None]).sum(0)/w_.sum() for w_ in (np.exp(-((zq[be]-z_)/.030)**2) for z_ in zz)]); k_=1-sL((np.abs(xq[ou_])-wo[ou_]-.006)/.038)
    Vb[ou_,0]+=(xq[ou_]+np.interp(zq[ou_],zz,lis[:,0])-Vb[ou_,0])*k_; Vb[ou_,1]+=(np.interp(zq[ou_],zz,lis[:,1])+(np.abs(xq[ou_])-wo[ou_])*.18-Vb[ou_,1])*k_*.8
vT=vT[~((dv[vT].all(1))&(np.abs(xq[vT])<(wo-.0035)[vT]).all(1)&(np.sign(xq[vT]).sum(1)**2<10))]
met('bomber',Vb,vT,O['veste_U']); O['bomber_P']=Pb_; P2,F2=reduire(Vb,vT,22000); ii=suivre(Vb,vT,dense(O['veste_U']),P2,F2); met('bomber_l',P2,F2,O['veste_U'][ii]); O['bomber_l_P']=Pb_[ii]
pr=[(.0062,-.027),(.0104,-.009),(.0098,.005),(.0082,.017),(.0045,.0240),(-.0005,.0225),(-.003,.012),(-.004,-.002)]; bv=BVHTree.FromPolygons(Vb.tolist(),vT.tolist()); G_,rad,b_=lisere('colb',pr,.7); vT=vT0; coque('colb',G_,.0020,.65,True,tour=np.repeat(rad,len(pr),0)); c_=O['colb_V'][O['colb_T']].mean(1); O['colb_T']=O['colb_T'][~((np.abs(c_[:,0])<.030)&(c_[:,1]<O['colb_V'][:,1].mean()))]
pr=[(.004,-.012),(.0075,-.002),(.0060,.010),(.0045,.024),(.0005,.030),(-.003,.026),(-.004,.012)]; bv=BVHTree.FromPolygons(vV.tolist(),vT.tolist()); G_,rad,b_=lisere('colc',pr,.7); coque('colc',G_,.0020,.65,True,tour=np.repeat(rad,len(pr),0))
bz=np.median(vV[bh][vQ[bh][:,2]<zu][:,2]); k=(np.abs(vV[:,2]-bz-.022)<.030)&(Uv[:,7]<0); c_=vV[k][:,:2].mean(0); an2=np.arctan2(vV[k][:,0]-c_[0],-(vV[k][:,1]-c_[1])); r2=np.linalg.norm(vV[k][:,:2]-c_,axis=1); a_=np.linspace(-np.pi,np.pi,100,endpoint=False); rr=np.array([r2[np.abs((an2-a+np.pi)%(2*np.pi)-np.pi)<.10].max() for a in a_])
for _ in range(6): rr=(np.roll(rr,1)+np.roll(rr,-1)+2*rr)/4
Pp_=O['pantalon_V'].astype(float); kp=np.abs(Pp_[:,2]-bz-.020)<.024; ap=np.arctan2(Pp_[kp][:,0]-c_[0],-(Pp_[kp][:,1]-c_[1])); rp_=np.linalg.norm(Pp_[kp][:,:2]-c_,axis=1); rp=np.array([rp_[np.abs((ap-a+np.pi)%(2*np.pi)-np.pi)<.14].max() for a in a_])
for _ in range(6): rp=(np.roll(rp,1)+np.roll(rp,-1)+2*rp)/4
rr=np.minimum(rr,rp+.0075); Vc=vV.copy(); av_=np.arctan2(Vc[:,0]-c_[0],-(Vc[:,1]-c_[1])); rv=np.linalg.norm(Vc[:,:2]-c_,axis=1); li_=np.interp(av_,np.r_[a_,np.pi],np.r_[rr,rr[0]])+1.1*np.maximum(0,Vc[:,2]-bz-.042); kk=(Uv[:,7]<0)&(rv>li_)&(Vc[:,2]<bz+.12); Vc[kk,:2]=c_+(Vc[kk,:2]-c_)*(li_/rv)[kk][:,None]
met('combi',Vc,vT,O['veste_U']); O['combi_P']=O['veste_P']; P2,F2=reduire(Vc,vT,22000); ii=suivre(Vc,vT,dense(O['veste_U']),P2,F2); met('combi_l',P2,F2,O['veste_U'][ii]); O['combi_l_P']=O['veste_P'][ii]
G_=np.stack([np.stack([c_[0]+(rr+e)*np.sin(a_),c_[1]-(rr+e)*np.cos(a_),np.full(100,bz+z)],1) for e,z in ((-.004,.043),(.0040,.042),(.0052,.036),(.0052,.006),(.0040,.000),(-.004,-.001))],1); coque('ceinture',G_,.0015,.7,True,tour=np.repeat(np.stack([np.sin(a_),-np.cos(a_),0*a_],1),6,0)); O['ceinture_U']=seul(len(O['ceinture_V']),'bassin').astype('f4')
def rabat(P,w):
    P=P.astype(float).copy()
    for s,q in (('0',-1),('1',1)):
        p=np.array(lb_['bras'+s]); a=q*AN*w[s]; X=P-p; P=np.stack([X[:,0]*np.cos(a)+X[:,2]*np.sin(a),X[:,1],X[:,2]*np.cos(a)-X[:,0]*np.sin(a)],1)+p
    return P
def poidsbras(U):
    w={}
    for s in '01':
        l=[IO[a+s] for a in('bras','avant','main','doigts','phal','pouce')]; o1=U[:,0].astype(int)%32; o2=U[:,0].astype(int)//32; f_=U[:,1]; w[s]=np.isin(o1,l)*(1-f_)+np.isin(o2,l)*f_
    return w
for k in [k[:-2] for k in O if k.endswith('_V')]:
    P=rabat(O[k+'_V'],poidsbras(O[k+'_U'])); O[k+'_V']=((P+[0,0,SO])*ECHF).astype('f4')
L2={}
for k,v in I['os'].items():
    v=np.array(v)[None]; s=k[-1]; w={x:np.ones(1)*(1. if (x==s and k[:-1] in('avant','main','doigts','phal','pouce')) else 0.) for x in '01'}; L2[k]=((rabat(v,w)[0]+[0,0,SO])*ECHF).round(5).tolist()
I['os']=L2; print('avant bras',L2['bras1'],L2['avant1'],L2['main1'])
np.savez_compressed('fini.npz',**O,os=json.dumps(I),k=kT,t=(tH+[0,0,SO])*ECHF); print(os.path.getsize('fini.npz')/1e6,'Mo')

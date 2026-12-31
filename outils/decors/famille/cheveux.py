# les cheveux d'un enfant, mèche par mèche : l'implantation, la raie, la ligne de coupe et le volume de chacun -> calotte(-l).npz et public/decors/perso/<nom>-cheveux(-l).bin (même format que hantee-cheveux)
from qui import *
import bpy,numpy as np,sys,os; from mathutils.bvhtree import BVHTree; from mathutils import Vector
LEG='leger' in sys.argv; Z=np.load('parts.npz'); D=np.load('debout.npz'); J=dict(zip([str(x) for x in D['Jn']],D['J'])); C_=np.load('corps.npz',allow_pickle=True); e0=(J['eye.L']+J['eye.R'])/2
rp=np.load('repere.npz'); RH,RB,tH=rp['R'],rp['B'],rp['t']
sm=lambda u:(lambda q:q*q*(3-2*q))(np.clip(u,0,1)); rg=np.random.default_rng(11)
P=(Z['corps_V']-tH)@RH; T=Z['corps_T']; k=(np.linalg.norm(P[T].mean(1)-[0,.06,0],axis=1)<.21)&(P[T].mean(1)[:,2]>-.13); T=T[k]; u=np.unique(T); r=np.full(len(P),-1); r[u]=np.arange(len(u)); P=P[u]; T=r[T]
N=np.zeros_like(P); n=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]); [np.add.at(N,T[:,i],n) for i in range(3)]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-12
CT=np.array([0,.062,.02]); ang=lambda p:np.arctan2(p[...,0],-(p[...,1]-CT[1])); a_=np.abs(np.arctan2(P[:,0],-(P[:,1]-CT[1]))); mo=(a_>1.02)&(a_<1.95)&(P[:,2]<.026)&(P[:,2]>-.060); Pp=P.copy(); E_=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); c_=np.bincount(E_.ravel(),minlength=len(P))[:,None]
for _ in range(500): M_=np.stack([np.bincount(E_[:,0],Pp[E_[:,1],k],minlength=len(P))+np.bincount(E_[:,1],Pp[E_[:,0],k],minlength=len(P)) for k in range(3)],1)/np.maximum(1,c_); Pp[mo]=M_[mo]   # l'oreille aplatie : les cheveux passent devant, sans faire la pagode
q_=P[:,2]>-.02
for _ in range(25): M_=np.stack([np.bincount(E_[:,0],Pp[E_[:,1],k],minlength=len(P))+np.bincount(E_[:,1],Pp[E_[:,0],k],minlength=len(P)) for k in range(3)],1)/np.maximum(1,c_); Pp[q_&(ang(P)*0+a_>.2)]=M_[q_&(a_>.2)]
Pp=np.where(mo[:,None],Pp*.90+P*.10,Pp); bv=BVHTree.FromPolygons(Pp.tolist(),T.tolist())
ang=lambda p:np.arctan2(p[...,0],-(p[...,1]-CT[1]))   # 0 : le front ; pi : la nuque
pts=lambda a,X,Y:np.interp(np.abs(a),X,Y)
H_=[0,.5,.9,1.15,1.35,1.6,1.9,2.4,np.pi]
sg=lambda a,A:np.interp(a,*zip(*A))   # une ligne qui peut différer à droite et à gauche (a<0 : la droite de l'enfant)
STY=dict(
 garcon1=dict(rac=[.066,.063,.050,.020,.000,.004,-.018,-.050,-.058],coupe=[(-3.15,-.050),(-2.1,-.036),(-1.75,-.014),(-1.35,-.004),(-1.1,.000),(-.85,.0130),(-.5,.0165),(0,.0185),(.5,.0165),(.85,.0130),(1.1,.000),(1.35,-.004),(1.75,-.014),(2.1,-.036),(3.15,-.050)],EP=[.008,.105,.095],vol=.60,L=(.13,.19),am=.10,fou=.016,blow=.10),
 copain1=dict(rac=[.066,.063,.052,.022,.000,.004,-.018,-.050,-.058],coupe=[(-3.15,-.046),(-2.1,-.030),(-1.75,-.006),(-1.35,.004),(-1.1,.012),(-.85,.034),(-.5,.0400),(0,.0420),(.4,.0385),(.85,.031),(1.1,.012),(1.35,.004),(1.75,-.006),(2.1,-.030),(3.15,-.046)],EP=[.012,.100,.098],vol=.52,L=(.055,.10),am=.16,fou=.040,blow=.32),
 copain2=dict(rac=[.064,.061,.050,.022,.000,.004,-.018,-.052,-.062],coupe=[(-3.15,-.066),(-2.1,-.054),(-1.75,-.034),(-1.35,-.022),(-1.1,-.004),(-.85,.020),(-.5,.0300),(-.15,.0330),(.2,.0350),(.5,.0310),(.85,.020),(1.1,-.004),(1.35,-.022),(1.75,-.034),(2.1,-.054),(3.15,-.066)],EP=[.012,.080,.102],vol=1.55,pinc=.25,L=(.09,.15),am=.80,fou=.10,blow=.40,onde=(3.8,.058)),
 copain3=dict(rac=[.057,.055,.047,.021,-.008,.000,-.018,-.048,-.055],coupe=[(-3.15,-9),(3.15,-9)],EP=[.000,.095,.100],vol=.6,L=(.011,.017),am=0,fou=0,blow=0,crepu=1),
 copain4=dict(rac=[.067,.064,.052,.022,.000,.004,-.018,-.050,-.060],coupe=[(-3.15,-.060),(-2.1,-.040),(-1.75,-.020),(-1.4,-.016),(-1.1,.004),(-.85,.016),(-.5,.0250),(-.1,.0300),(.25,.0420),(.55,.050),(.85,.034),(1.1,.008),(1.4,-.016),(1.75,-.020),(2.1,-.040),(3.15,-.060)],EP=[.028,.095,.096],vol=.78,L=(.045,.085),am=.42,fou=.11,blow=.55),
 garcon2=dict(rac=[.070,.066,.052,.022,.000,.004,-.018,-.052,-.062],coupe=[(-3.15,-.066),(-2.1,-.040),(-1.75,-.012),(-1.45,-.012),(-1.22,-.026),(-1.02,.002),(-.82,.020),(-.5,.0325),(0,.0335),(.35,.0375),(.52,.054),(.75,.046),(.95,.028),(1.08,.008),(1.22,-.026),(1.45,-.012),(1.75,-.012),(2.1,-.040),(3.15,-.066)],EP=[.030,.095,.095],vol=0.85,L=(.12,.18),am=.10,fou=.016,blow=0,raie=.036),
 garcon3=dict(rac=[.064,.061,.050,.020,.000,.004,-.018,-.052,-.062],coupe=[(-3.15,-.060),(-2.1,-.048),(-1.6,-.034),(-1.2,-.024),(-.95,-.008),(-.7,.0060),(-.36,.0125),(-.25,.022),(-.19,.022),(-.09,.0110),(.3,.0095),(.65,.0085),(.9,-.002),(1.15,-.012),(1.6,-.030),(2.1,-.048),(3.15,-.060)],EP=[-.004,.092,.100],vol=.95,pinc=.80,L=(.15,.21),am=.10,fou=.016,blow=0,fente=-.0165,ec=.15),
 fille4=dict(rac=[.067,.063,.052,.024,.004,.004,-.018,-.052,-.062],coupe=[(-3.15,-.104),(-2.1,-.100),(-1.5,-.092),(-1.05,-.088),(-.86,-.040),(-.74,.010),(-.45,.0170),(-.2,.0180),(.2,.0150),(.6,.0140),(.78,.000),(.9,-.050),(1.08,-.090),(1.5,-.096),(2.1,-.102),(3.15,-.104)],EP=[.000,.075,.108],vol=0.72,L=(.20,.28),am=.10,fou=.016,blow=.12,long=1,fente=-.030,ec=.12))[NOM_]
racine=lambda a:pts(a,H_,STY['rac'])   # l'implantation
coupe=lambda a:sg(a,STY['coupe'])      # où s'arrêtent les pointes
AA=ang(P); ext=np.linalg.norm(P-CT,axis=1); KZ=min(1.,P[:,2].max()/.118); KZ=1. if KZ>.92 else KZ; ra_=racine(AA); ok=(P[:,2]>np.where(ra_>0,ra_*(.35+.65*KZ),ra_)+.0012*np.sin(AA*37))&(ext>(.040 if STY.get('crepu') or KZ!=1 else .07))&(~(mo&(np.linalg.norm(P-Pp,axis=1)>.0025)) if STY.get('crepu') else True)&((N*(P-CT)).sum(1)>.03)
cap=ok[T].all(1); np.savez('calotte'+('-l' if LEG else '')+'.npz',V=(P+N*.0010)@RB.T+tH,T=T[cap])
E1,E2=P[T[cap][:,1]]-P[T[cap][:,0]],P[T[cap][:,2]]-P[T[cap][:,0]]; ar=np.linalg.norm(np.cross(E1,E2),axis=1); nL=(5200 if LEG else 15000) if STY.get('crepu') else 2400 if LEG else 7500; fi=rg.choice(len(ar),nL*3,p=ar/ar.sum()); ba=rg.dirichlet([1,1,1],nL*3); R0=(Pp[T[cap][fi]]*ba[:,:,None]).sum(1)
# racines bien réparties : on écarte les trop proches
o=[]; G={}; d0=(.0042 if LEG else .0023)*(.62 if STY.get('crepu') else 1)
for i,p in enumerate(R0):
    k=tuple((p/d0).astype(int)); 
    if k in G and rg.random()<.85: continue
    G[k]=1; o.append(i)
    if len(o)>=nL: break
R0=R0[o]; print('racines',len(R0))
EP=np.array(STY['EP']); phi=rg.uniform(0,6.28,(12,)); fr=rg.normal(size=(12,3)); fr*=(rg.uniform(28,75,12)/np.linalg.norm(fr,axis=1))[:,None]; di=rg.normal(size=(12,3))
bruit=lambda p:(np.sin(fr@p+phi)[:,None]*di).sum(0)*.12   # les mèches : une direction commune par touffe
pas=.0075; Vp=[];Vn=[];Vt=[];Vu=[]
def lame(Q,Nq,w,r_,b_):
    n=len(Q); w=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w); Tg=np.gradient(Q,axis=0); Tg/=np.linalg.norm(Tg,axis=1)[:,None]+1e-9; B=np.cross(Tg,Nq); B/=np.linalg.norm(B,axis=1)[:,None]+1e-9; No=np.cross(B,Tg)
    for i in range(n):
        for x in (-1,1): Vp.append(Q[i]+B[i]*x*w[i]-No[i]*w[i]*.18); q=No[i]+B[i]*x*.6; Vn.append(q/np.linalg.norm(q)); Vt.append(Tg[i]); Vu.append((x*127,round(255*i/(n-1)),r_,b_))
for j,p0 in enumerate(R0):
    c=rg.random()**1.4; c=c if rg.random()>.05 else 1.08; e=(.0016+.0095*c)*STY['vol']; h_,n_,i_,_=bv.find_nearest(Vector(p0)); n=np.array(n_); d=p0-EP; d=d-n*(d@n); dE=np.linalg.norm(d); d/=dE+1e-6; cr_=dE<.034 and rg.random()<.62-dE*9   # l'épi : des mèches passent par-dessus, on ne voit pas le crâne
    if cr_: vs=np.cross(n,d); d=-d*rg.uniform(.6,1)+vs*rg.uniform(.2,1.0); d/=np.linalg.norm(d)
    am=bruit(p0); am=am-n*(am@n); fou=rg.normal(size=3)*(STY['fou'] if c<1 else .06)
    if STY.get('crepu'):   # les cheveux crépus, courts : de petits ressorts serrés, dressés
        t_=np.linspace(0,1,8 if LEG else 13); u_=np.cross(n,[.3,.2,1.]); u_/=np.linalg.norm(u_); v_=np.cross(n,u_); h0=rg.uniform(*STY['L'])*(.55+.45*sm((p0[2]+.045)/.07)); a0=rg.uniform(0,6.28); to=rg.uniform(1.3,2.2)*6.28; r_=rg.uniform(.0016,.0030); pe=(u_*rg.normal()+v_*rg.normal())*.0022
        Q=np.array([p0+n*(h0*t-.0004)+pe*t*2+(u_*np.cos(a0+to*t)+v_*np.sin(a0+to*t))*r_*min(1,t*2.5) for t in t_]); lame(Q,np.repeat(n[None],len(Q),0)+(Q-p0)/h0*.4,rg.uniform(.0011,.0018)*(1.9 if LEG else 1)*np.array([.8,1,1,.9,.6]),rg.integers(1,250),int(60+190*rg.random())); continue
    on_=STY.get('onde'); ph_=float(np.sin(fr[0]*1.1@p0+1)*2.2+np.sin(fr[1]*.8@p0)*2.2+rg.normal()*.35)
    L=rg.uniform(*STY['L'])*(1 if c<=1 else .9); xr=STY.get('raie'); ga=0 if xr is None else (-1 if p0[0]<xr-.012*np.clip((p0[1]-.07)/.05,0,1)*3 else 1); p=p0+n*.0006; Q=[p]; Nq=[n]; l=0; ec=rg.normal()*.0022
    while l<L:
        a=float(ang(p)); g=np.array([0,0,-1.]); g=g-n*(g@n); w_=.20; X=np.zeros(3)
        if ga: # la raie : tout part de côté, la grande mèche passe en travers du front
            hau=sm((p[2]-.045)/.03); X=np.array([ga*1.0,-.30 if (ga<0 and p[1]<.03) else .05,0])*hau*(.75 if ga<0 else .5); w_=.20+.10*(1-hau)
        elif abs(a)<1.0 and STY.get('fente') is not None: X=np.array([np.sign(p[0]-STY['fente'])*STY.get('ec',.30)*np.exp(-((p[0]-STY['fente'])/.012)**2),0,0])
        else: X=np.array([STY['blow']*np.exp(-(a/.7)**2),0,0])
        X=X-n*(X@n); lg=STY.get('long') and abs(a)>.72 and p[2]<-.012
        if lg:   # sous l'oreille : les cheveux longs tombent tout seuls, un rien vers le cou
            r_=np.array([p[0],p[1]-CT[1],0]); r_/=np.linalg.norm(r_)+1e-9; ci=sm((-.030-p[2])/.045); d=d*.70+.30*(np.array([0,0,-1.])-r_*(.10+.50*ci)+fou*.25+am*.15); d/=np.linalg.norm(d); p=p+d*pas; l+=pas; n=n*.8+.2*r_; n/=np.linalg.norm(n); h_,n_,i_,_=bv.find_nearest(Vector(p)); s=(p-np.array(h_))@np.array(n_)
            if s<.006+.5*e and p[2]>-.075: p=p+np.array(n_)*(.006+.5*e-s)*.5
        else:
            d=d*.70+w_*g+.30*am*STY['am']+fou*.12+X*.30; d-=n*(d@n)*.9; d=d if not on_ else d+np.cross(n,d)*on_[0]*np.sin(l/on_[1]*6.283+ph_)*min(1,l/.03)*.55; d/=np.linalg.norm(d); p=p+d*pas; l+=pas
            h_,n_,i_,_=bv.find_nearest(Vector(p)); hh=np.array(h_); n2=np.array(n_); n=n*.45+.55*n2; n/=np.linalg.norm(n); s=(p-hh)@n2; ee=e*sm(l/(.007 if cr_ else .016))+.0006+.0035*sm((l-.02)/.05)*c; ee*=1-STY.get('pinc',.72)*(1-sm((p[2]-coupe(ang(p)))/.045))*sm((l-.03)/.03); p=p+n2*(ee-s)*(.8 if s<ee else .20)
        if p[2]<coupe(ang(p))+ec: break
        Q.append(p); Nq.append(n)
    if len(Q)<4: 
        if len(Q)<3: continue
    Q=np.array(Q); Nq=np.array(Nq)
    for _ in range(1 if (on_ or [0])[0]>1 else 2): Q[1:-1]=Q[1:-1]*.5+.25*(Q[:-2]+Q[2:])
    nq_=(9 if LEG else 14) if (on_ or [0])[0]>1 else (6 if LEG else 10)
    if len(Q)>nq_: k=np.unique(np.linspace(0,len(Q)-1,nq_).round().astype(int)); Q=Q[k]; Nq=Nq[k]
    lame(Q,Nq,rg.uniform(.0013,.0023)*(1.7 if LEG else 1)*np.array([.7,1,1,.8,.42]),rg.integers(1,250),int(20+205*min(1,c)))
Vp=np.array(Vp)@RB.T+tH; Vn=np.array(Vn); Vt=np.array(Vt); g3=lambda v:np.stack([v[:,0],v[:,2],-v[:,1]],1); q=lambda v:np.clip(np.round(g3(v)*127),-127,127).astype('i1')
SORT=NOM_+os.environ.get('VAR',''); Vp=(Vp+[0,0,.016])*ECHF; f='/tmp/claude-0/s/405723431151/scratchpad/fam/'+SORT+'-cheveux'+('-l' if LEG else '')+'.bin'; import gzip; open(f,'wb').write(gzip.compress(np.uint32([len(Vp)]).tobytes()+np.round(g3(Vp)*16000).astype('<i2').tobytes()+q(Vn).tobytes()+q(Vt).tobytes()+np.array(Vu).astype('i2').astype('u1').tobytes(),9,mtime=0)); print(len(Vp),os.path.getsize(f)//1000,'Ko')
if not LEG: np.savez('meches.npz',V=Vp/ECHF-[0,0,.016],S=np.array(Vu))

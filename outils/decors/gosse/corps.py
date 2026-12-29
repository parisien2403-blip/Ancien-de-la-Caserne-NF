# Le petit garçon de l'appartement hanté, assis en tailleur (jamais montré sans son pyjama : seuls la tête, les mains et les pieds sont gardés) : l'anatomie libre de droits (CC0) de MakeHuman, déformée ; bras ramenés le long du corps. -> corps.npz
import numpy as np, json, glob, os, sys
D='/home/user/makehumancommunity/makehuman/makehuman/data/'
V=[];F=[];G=[];g=''
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f '): F.append([int(q.split('/')[0])-1 for q in l.split()[1:]]); G.append(g)
V=np.array(V); G=np.array(G); V0=V.copy()
def T(n,k):
    f=D+'targets/'+n+'.target'; 
    for l in open(f):
        if l.startswith('#') or not l.strip(): continue
        a=l.split(); V[int(a[0])]+=k*np.array([float(x) for x in a[1:4]])
def T2(n,k): T(n.replace('*','l'),k); T(n.replace('*','r'),k)
for a,k in (('child',.74),('baby',.26)):
    T(f'macrodetails/caucasian-male-{a}',k); T(f'macrodetails/universal-male-{a}-averagemuscle-averageweight',k*.4); T(f'macrodetails/universal-male-{a}-averagemuscle-minweight',k*.6)
U='expression/units/caucasian/'
VIS={U+'eyebrows-left-inner-up':1.05,U+'eyebrows-right-inner-up':1.05,U+'mouth-depression':.16,'mouth/mouth-angles-down':.42,U+'eye-left-closure':.10,U+'eye-right-closure':.10,'eyes/*-eye-bag-incr':.12,'eyes/*-eye-corner2-down':.40,'eyes/*-eye-scale-incr':.55,'eyes/*-eye-height2-incr':.35,'cheek/*-cheek-volume-incr':.10,'head/head-age-decr':.8,'head/head-round':.25,'nose/nose-scale-vert-decr':.25,'nose/nose-point-up':.35,'nose/nose-hump-decr':.4,'nose/nose-width2-decr':.2,'chin/chin-width-decr':.15,'mouth/mouth-lowerlip-volume-incr':.35,'mouth/mouth-upperlip-volume-incr':.2,'mouth/mouth-scale-horiz-decr':.30,'neck/neck-scale-horiz-decr':.25,'asym/asym-mouth-1-l':.12,'asym/asym-eye-4-r':.12}
for n,k in VIS.items(): T2(n,k) if '*' in n else T(n,k)
sk=json.load(open(D+'rigs/default.mhskel')); W=json.load(open(D+'rigs/default_weights.mhw'))['weights']
Js=lambda V:{k:V[i].mean(0) for k,i in sk['joints'].items()}
J=Js(V); b=sk['bones']; tete=lambda n:J[b[n]['head']]; 
def par(n):
    P=[]; 
    while n: P.append(n); n=b[n]['parent']
    return P
# bras le long du corps : épaule, coude, poignet
def rot(a,c):
    a=a/np.linalg.norm(a); c=c/np.linalg.norm(c); v=np.cross(a,c); s=np.linalg.norm(v); k=a@c
    if s<1e-9: return np.eye(3)
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K*((1-k)/s**2)
TW=0 if 'droit' in sys.argv else 1
M={n:np.eye(4) for n in b}
def tourner(n,Rm,deg=1.):
    p=(M[n]@np.r_[tete(n),1])[:3]; A=np.eye(4); A[:3,:3]=Rm; A[:3,3]=p-Rm@p
    for m in b:
        if n in par(m): M[m]=A@M[m]
pt=lambda n,q:(M[n]@np.r_[q,1])[:3]
def axe(ang,ax):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(ang)*K+(1-np.cos(ang))*K@K
import os; FL_=dict(zip('123',eval(os.environ.get('DO','(.16,.34,.26)'))))
U_=lambda v:np.array(v,float)/np.linalg.norm(v)
def rep(a,h): a=U_(a); h=np.array(h,float); h=U_(h-a*(h@a)); return np.stack([a,h,np.cross(a,h)],1)
def genou(A,B,l1,l2,pole):   # deux segments : où va l'articulation du milieu
    d=B-A; D=min(np.linalg.norm(d),(l1+l2)*.999); u=U_(d); x=(l1*l1-l2*l2+D*D)/(2*D); y=np.sqrt(max(0,l1*l1-x*x)); p=np.array(pole,float); p=U_(p-u*(p@u)); return A+u*x+p*y
for n,a in (('root',-.16),('spine04',.16),('spine03',.16),('spine02',.13),('spine01',.12),('neck01',-.10),('neck02',-.12),('head',-.16)): tourner(n,axe(a,(1,0,0)))
hx=(pt('upperleg01.L',tete('upperleg01.L'))+pt('upperleg01.R',tete('upperleg01.R')))/2; ly=np.linalg.norm(tete('lowerleg01.L')-tete('upperleg01.L')); print('cuisse',ly)
for s,q in (('L',1),('R',-1)):
    h,k,f=tete('upperleg01.'+s),tete('lowerleg01.'+s),tete('foot.'+s); H=pt('upperleg01.'+s,h); l1,l2=np.linalg.norm(k-h),np.linalg.norm(f-k)
    A=hx+np.array([-q*ly*.24,-ly*.10,ly*(.80 if q>0 else .60)]); K=genou(H,A,l1,l2,(q*1.,.30,.25)); K[1]=max(K[1],H[1]-.15*ly)
    e=np.array([1.,0,0]); R1=rep(K-H,np.cross(K-H,A-K))@rep(k-h,e).T; tourner('upperleg01.'+s,R1); K2=pt('lowerleg01.'+s,k); R2=rep(A-K2,np.cross(K-H,A-K))@rep(f-k,e).T; tourner('lowerleg01.'+s,R2@M['lowerleg01.'+s][:3,:3].T)
    tourner('foot.'+s,axe(.45,np.cross(K-H,A-K)))
for s,q in (('L',1),('R',-1)):
    tourner('clavicle.'+s,axe(-q*.10,(0,0,1))); tourner('clavicle.'+s,axe(-q*.10,(0,1,0)))
    e,c,w=tete('upperarm01.'+s),tete('lowerarm01.'+s),tete('wrist.'+s); E=pt('upperarm01.'+s,e); l1,l2=np.linalg.norm(c-e),np.linalg.norm(w-c)
    A=hx+np.array([q*ly*.34,ly*(.36 if q>0 else .33),ly*(.62 if q>0 else .58)]); K=genou(E,A,l1,l2,(q*.75,-.35,-.8)); tourner('upperarm01.'+s,rot(pt('upperarm01.'+s,c)-E,K-E)); K=pt('lowerarm01.'+s,c); W_=pt('lowerarm01.'+s,w); tourner('lowerarm01.'+s,rot(W_-K,A-K))
    m=pt('wrist.'+s,tete('finger3-1.'+s)); W_=pt('wrist.'+s,w); print(s,'coude',K.round(2),'poignet',W_.round(2),A.round(2)); tourner('wrist.'+s,rot(m-W_,np.array([-q*.75,-.42,.55])))
    i=pt('wrist.'+s,tete('finger2-1.'+s)); p=pt('wrist.'+s,tete('finger5-1.'+s)); m=pt('wrist.'+s,tete('finger3-1.'+s)); u=U_(m-W_); d=(i-p); d=U_(d-u*(d@u)); v=np.array([0,0,1.]) if 0 else np.array([q*.55,.25,.8]); v=U_(v-u*(v@u)); an=np.arctan2(np.cross(d,v)@u,d@v); print('paume',np.degrees(an))
    for n,k in (('lowerarm02.'+s,.6),('wrist.'+s,.4)): tourner(n,axe(an*k*TW,u))
    for f in '2345':
        for g in '123': 
            b0=pt(f'finger{f}-{g}.'+s,tete(f'finger{f}-{g}.'+s)); i=pt('wrist.'+s,tete('finger2-1.'+s)); p=pt('wrist.'+s,tete('finger5-1.'+s)); tourner(f'finger{f}-{g}.'+s,axe(-q*(FL_[g]),U_(i-p)))
WM=np.zeros((len(V),4,4)); Wt=np.zeros(len(V)); noms=list(W); Wd=np.zeros((len(V),len(noms)),'f4')
for i,n in enumerate(noms):
    a=np.array(W[n]); ix=a[:,0].astype(int); Wd[ix,i]=a[:,1]; WM[ix]+=a[:,1][:,None,None]*M[n]; Wt[ix]+=a[:,1]
z=Wt<1e-6; WM[z]=np.eye(4); Wt[z]=1; WM/=Wt[:,None,None]
jo=np.unique(np.concatenate([v for v in sk['joints'].values()])); 
P=np.einsum('nij,nj->ni',WM,np.c_[V,np.ones(len(V))])[:,:3]
JP={n:pt(n,tete(n)) for n in b}; JQ={n:pt(n,J[b[n]['tail']]) for n in b}
cv=lambda p:np.stack([p[...,0],-p[...,2],p[...,1]],-1)*.1
C=cv(P); body=np.isin(G,['body']); sol=C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].min(); C[:,2]-=sol; ECH=.66/(C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].max()); C*=ECH
JP={k:(cv(v)-[0,0,sol])*ECH for k,v in JP.items()}; JQ={k:(cv(v)-[0,0,sol])*ECH for k,v in JQ.items()}
print('taille',C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].max()); print(sorted(set(G))[:60][:3], [k for k in sorted(set(G)) if not k.startswith('joint')])
for k in ('upperarm01.L','lowerarm01.L','wrist.L','finger3-1.L','upperleg01.L','lowerleg01.L','foot.L','neck01','head','jaw','eye.L','spine05','spine01','root'): print(k,JP[k].round(3))
if not TW: np.savez('droit.npz',V=C); sys.exit()
np.savez('debout.npz',V=cv(V)*ECH,Jn=np.array(list(b)),J=np.array([cv(tete(n))*ECH for n in b]))
np.savez('corps.npz',V=C,F=np.array([f if len(f)==4 else f+[f[0]] for f in F]),G=G,W=Wd,noms=np.array(noms),J=np.array([JP[n] for n in b]),JQ=np.array([JQ[n] for n in b]),Jn=np.array(list(b)))

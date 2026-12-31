# Le corps d'un des quatre enfants, debout, les bras le long du corps (jamais montré sans ses habits : seuls la tête et les mains sont gardées) : l'anatomie libre de droits (CC0) de MakeHuman, déformée. -> corps.npz (posé), debout.npz (la pose de MakeHuman), droit.npz
from qui import *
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
for a,k in (('child',P['enf']),('baby',1-P['enf'])):
    X=P['sexe']; af=P.get('afr',0); T(f'macrodetails/caucasian-{X}-{a}',k*(1-af)); af and T(f'macrodetails/african-{X}-{a}',k*af); po=P['poids']; T(f'macrodetails/universal-{X}-{a}-averagemuscle-averageweight',k*(po if po<=1 else 2-po)); T(f'macrodetails/universal-{X}-{a}-averagemuscle-'+('minweight' if po<=1 else 'maxweight'),k*abs(1-po))
VIS=P['vis']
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
BAS=np.array([0,-1.,0])
for s,q in (('L',1),('R',-1)):
    h,k,f=tete('upperleg01.'+s),tete('lowerleg01.'+s),tete('foot.'+s); tourner('upperleg01.'+s,rot(k-h,BAS+[q*.012,0,0])); K=pt('lowerleg01.'+s,k); tourner('lowerleg01.'+s,rot(pt('lowerleg01.'+s,f)-K,BAS)); t_=pt('foot.'+s,J[b['foot.'+s]['tail']])-pt('foot.'+s,f); tourner('foot.'+s,axe(-np.arctan2(t_[0],t_[2])*.6,(0,1,0)))
    e,c,w=tete('upperarm01.'+s),tete('lowerarm01.'+s),tete('wrist.'+s); tourner('clavicle.'+s,axe(-q*.12,(0,0,1))); E=pt('upperarm01.'+s,e); tourner('upperarm01.'+s,rot(pt('upperarm01.'+s,c)-E,BAS+[q*ECART,0,0])); K=pt('lowerarm01.'+s,c); tourner('lowerarm01.'+s,rot(pt('lowerarm01.'+s,w)-K,BAS+[q*(ECART-.02),0,.03]))
    W_=pt('wrist.'+s,w); m=pt('wrist.'+s,tete('finger3-1.'+s)); tourner('wrist.'+s,rot(m-W_,BAS+[q*(ECART-.07),0,.06])); m=pt('wrist.'+s,tete('finger3-1.'+s)); u=U_(m-W_); i=pt('wrist.'+s,tete('finger2-1.'+s)); p=pt('wrist.'+s,tete('finger5-1.'+s)); d=i-p; d=U_(d-u*(d@u)); v=U_(np.array([-q*.25,0,1.])); v=U_(v-u*(v@u)); an=np.arctan2(np.cross(d,v)@u,d@v); print(s,'paume',np.degrees(an))
    for n,k in (('upperarm02.'+s,.15),('lowerarm01.'+s,.15),('lowerarm02.'+s,.4),('wrist.'+s,.3)): tourner(n,axe(an*k*TW,u))
    for f in '2345':
        for g in '123':
            i=pt('wrist.'+s,tete('finger2-1.'+s)); p=pt('wrist.'+s,tete('finger5-1.'+s)); tourner(f'finger{f}-{g}.'+s,axe(-q*(FL_[g])*(.8+.12*int(f)),U_(i-p)))
from qui import TETE
for n_,k_ in (('neck01',.35),('head',1.)):   # la tête grandie autour de sa charnière
    k_=1+(TETE-1)*k_ if n_=='neck01' else TETE/(1+(TETE-1)*.35); p=(M[n_]@np.r_[tete(n_),1])[:3]; A=np.eye(4)*k_; A[3,3]=1; A[:3,3]=p*(1-k_)
    for m in b:
        if n_ in par(m): M[m]=A@M[m]
WM=np.zeros((len(V),4,4)); Wt=np.zeros(len(V)); noms=list(W); Wd=np.zeros((len(V),len(noms)),'f4')
for i,n in enumerate(noms):
    a=np.array(W[n]); ix=a[:,0].astype(int); Wd[ix,i]=a[:,1]; WM[ix]+=a[:,1][:,None,None]*M[n]; Wt[ix]+=a[:,1]
z=Wt<1e-6; WM[z]=np.eye(4); Wt[z]=1; WM/=Wt[:,None,None]
jo=np.unique(np.concatenate([v for v in sk['joints'].values()])); 
P=np.einsum('nij,nj->ni',WM,np.c_[V,np.ones(len(V))])[:,:3]
JP={n:pt(n,tete(n)) for n in b}; JQ={n:pt(n,J[b[n]['tail']]) for n in b}
cv=lambda p:np.stack([p[...,0],-p[...,2],p[...,1]],-1)*.1
C=cv(P); body=np.isin(G,['body']); sol=C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].min(); C[:,2]-=sol; ECH=HAUT/(C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].max()); C*=ECH
JP={k:(cv(v)-[0,0,sol])*ECH for k,v in JP.items()}; JQ={k:(cv(v)-[0,0,sol])*ECH for k,v in JQ.items()}
print('taille',C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].max()); print(sorted(set(G))[:60][:3], [k for k in sorted(set(G)) if not k.startswith('joint')])
for k in ('upperarm01.L','lowerarm01.L','wrist.L','finger3-1.L','upperleg01.L','lowerleg01.L','foot.L','neck01','head','jaw','eye.L','spine05','spine01','root'): print(k,JP[k].round(3))
if not TW: np.savez('droit.npz',V=C); sys.exit()
np.savez('debout.npz',V=cv(V)*ECH,Jn=np.array(list(b)),J=np.array([cv(tete(n))*ECH for n in b]))
np.savez('corps.npz',V=C,F=np.array([f if len(f)==4 else f+[f[0]] for f in F]),G=G,W=Wd,noms=np.array(noms),J=np.array([JP[n] for n in b]),JQ=np.array([JQ[n] for n in b]),Jn=np.array(list(b)))

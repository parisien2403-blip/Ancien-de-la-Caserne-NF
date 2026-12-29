# Le corps de la Dame : l'anatomie libre de droits (CC0) de MakeHuman, déformée ; bras ramenés le long du corps. -> corps.npz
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
o,y=.62,.38
for a,k in (('young',y),('old',o)):
    T(f'macrodetails/caucasian-female-{a}',k); T(f'macrodetails/universal-female-{a}-minmuscle-minweight',k); T(f'macrodetails/height/female-{a}-minmuscle-minweight-maxheight',k*.42)
def T2(n,k): T(n.replace('*','l'),k); T(n.replace('*','r'),k)
R=json.load(open(sys.argv[1])) if len(sys.argv)>1 else {}
VIS={'cheek/*-cheek-bones-incr':.75,'cheek/*-cheek-volume-decr':.9,'cheek/*-cheek-inner-decr':.6,'head/head-fat-decr':.8,'head/head-oval':.5,'chin/chin-width-decr':.45,'chin/chin-height-incr':.25,'chin/chin-bones-incr':.3,'eyes/*-eye-scale-incr':.30,'eyes/*-eye-push2-in':.35,'eyes/*-eye-push1-in':.35,'eyes/*-eye-bag-incr':.55,'eyes/*-eye-height2-incr':.42,'nose/nose-scale-horiz-decr':.35,'nose/nose-hump-incr':.18,'nose/nose-volume-decr':.3,'mouth/mouth-scale-horiz-incr':.35,'mouth/mouth-upperlip-volume-decr':.45,'mouth/mouth-lowerlip-volume-decr':.35,'mouth/mouth-angles-down':.35,'forehead/forehead-temple-decr':.7,'neck/neck-scale-horiz-decr':.45,'neck/neck-scale-vert-incr':.35,'armslegs/*-hand-fingers-length-incr':.55,'armslegs/*-hand-fingers-diameter-decr':.5,'armslegs/*-hand-scale-incr':.15,'armslegs/*-lowerarm-fat-decr':.5,'armslegs/*-upperarm-fat-decr':.5}
VIS.update(R)
VIS['cheek/*-cheek-volume-decr']=.45; VIS['cheek/*-cheek-inner-decr']=.35; VIS['eyes/*-eye-height2-incr']=.45; U='expression/units/caucasian/'; VIS.update({U+'eye-left-opened-up':.75,U+'eye-right-opened-up':.95,U+'eyebrows-left-inner-up':.55,U+'eyebrows-right-inner-up':.75,U+'mouth-open':.16,U+'mouth-depression':.30,U+'neck-platysma':.45,U+'nose-left-elevation':.15,'mouth/mouth-laugh-lines-in':.7,'asym/asym-mouth-1-l':.35,'asym/asym-eye-4-r':.35,'asym/asym-jaw-1-l':.25,'asym/asym-nose-1-r':.3,'asym/asym-cheek-1-l':.3})
VIS.update({'cheek/*-cheek-volume-decr':.72,'cheek/*-cheek-inner-decr':.75,'cheek/*-cheek-bones-incr':.95,'forehead/forehead-temple-decr':.8,'eyes/*-eye-push1-in':.60,'eyes/*-eye-push2-in':.60,'eyes/*-eye-scale-incr':.42,'eyes/*-eye-bag-incr':.85,'eyes/*-eye-bag-height-incr':.5,'chin/chin-jaw-drop-incr':.55,'head/head-age-incr':.35,U+'mouth-open':.42,U+'mouth-depression':.45,U+'mouth-retraction':.25,'mouth/mouth-upperlip-volume-decr':.6,'mouth/mouth-lowerlip-volume-decr':.5,'asym/asym-jaw-1-l':.6,'asym/asym-mouth-1-l':.55,'nose/nose-point-width-decr':.5,U+'neck-platysma':.8})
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
M={n:np.eye(4) for n in b}
def tourner(n,Rm,deg=1.):
    p=(M[n]@np.r_[tete(n),1])[:3]; A=np.eye(4); A[:3,:3]=Rm; A[:3,3]=p-Rm@p
    for m in b:
        if n in par(m): M[m]=A@M[m]
pt=lambda n,q:(M[n]@np.r_[q,1])[:3]
def axe(ang,ax):
    ax=np.array(ax,float); ax/=np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+np.sin(ang)*K+(1-np.cos(ang))*K@K
for s,q in (('L',1),('R',-1)):
    e=tete('upperarm01.'+s); c=tete('lowerarm01.'+s); w=tete('wrist.'+s)
    Rr=rot(c-e,np.array([q*.06,-1,0])); 
    # la clavicule prend un peu du mouvement
    tourner('clavicle.'+s,axe(-q*.13,(0,0,1)))
    e=pt('upperarm01.'+s,tete('upperarm01.'+s)); c=pt('upperarm01.'+s,tete('lowerarm01.'+s)); tourner('upperarm01.'+s,rot(c-e,np.array([q*.05,-1,0.])))
    c=pt('lowerarm01.'+s,tete('lowerarm01.'+s)); w=pt('lowerarm01.'+s,tete('wrist.'+s)); tourner('lowerarm01.'+s,rot(w-c,np.array([q*.02,-1,0.02])))
    w=pt('wrist.'+s,tete('wrist.'+s)); m=pt('wrist.'+s,tete('finger3-1.'+s)); tourner('wrist.'+s,rot(m-w,np.array([0,-1,0.04])))
    # la paume vers la cuisse
    i=pt('wrist.'+s,tete('finger2-1.'+s)); p=pt('wrist.'+s,tete('finger5-1.'+s)); d=i-p; an=np.arctan2(d[0],d[2]); print(s,'paume',np.degrees(an)); 
    for n,k in (('lowerarm02.'+s,.6),('wrist.'+s,.4)): tourner(n,axe(-an*k,(0,1,0)))
for s,q in (('L',1),('R',-1)):
    h=tete('upperleg01.'+s); f=pt('upperleg01.'+s,tete('foot.'+s)); tourner('upperleg01.'+s,rot(f-h,np.array([-q*.020,-1,(f-h)[2]/abs((f-h)[1])*.6])))
    f=pt('foot.'+s,tete('foot.'+s)); 
WM=np.zeros((len(V),4,4)); Wt=np.zeros(len(V)); noms=list(W); Wd=np.zeros((len(V),len(noms)),'f4')
for i,n in enumerate(noms):
    a=np.array(W[n]); ix=a[:,0].astype(int); Wd[ix,i]=a[:,1]; WM[ix]+=a[:,1][:,None,None]*M[n]; Wt[ix]+=a[:,1]
z=Wt<1e-6; WM[z]=np.eye(4); Wt[z]=1; WM/=Wt[:,None,None]
jo=np.unique(np.concatenate([v for v in sk['joints'].values()])); 
P=np.einsum('nij,nj->ni',WM,np.c_[V,np.ones(len(V))])[:,:3]
JP={n:pt(n,tete(n)) for n in b}; JQ={n:pt(n,J[b[n]['tail']]) for n in b}
cv=lambda p:np.stack([p[...,0],-p[...,2],p[...,1]],-1)*.1
C=cv(P); body=np.isin(G,['body']); sol=C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].min(); C[:,2]-=sol; ECH=1.76/1.93; C*=ECH
JP={k:(cv(v)-[0,0,sol])*ECH for k,v in JP.items()}; JQ={k:(cv(v)-[0,0,sol])*ECH for k,v in JQ.items()}
print('taille',C[np.unique([i for f,k in zip(F,body) if k for i in f])][:,2].max()); print(sorted(set(G))[:60][:3], [k for k in sorted(set(G)) if not k.startswith('joint')])
for k in ('upperarm01.L','lowerarm01.L','wrist.L','finger3-1.L','upperleg01.L','lowerleg01.L','foot.L','neck01','head','jaw','eye.L','spine05','spine01','root'): print(k,JP[k].round(3))
np.savez('corps.npz',V=C,F=np.array([f if len(f)==4 else f+[f[0]] for f in F]),G=G,W=Wd,noms=np.array(noms),J=np.array([JP[n] for n in b]),JQ=np.array([JQ[n] for n in b]),Jn=np.array(list(b)))

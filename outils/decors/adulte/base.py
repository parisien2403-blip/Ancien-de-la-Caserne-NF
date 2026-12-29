# L'anatomie de tous les grands personnages : la tête, le cou et les mains de MakeHuman (CC0), et les réglages du visage dont se sert adulte.py. -> ../adulte.npz
#   python base.py      (le corps n'est ni gardé ni montré : seulement la tête et les mains)
import numpy as np, json, os, re
D='/home/user/makehumancommunity/makehuman/makehuman/data/'; ICI=os.path.dirname(os.path.abspath(__file__))
V=[];F=[];G=[];g=''
for l in open(D+'3dobjs/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g=l.split()[1]
    elif l.startswith('f '): F.append([int(q.split('/')[0])-1 for q in l.split()[1:]]); G.append(g)
V=np.array(V); G=np.array(G); F=np.array([f if len(f)==4 else f+[f[0]] for f in F])
def T(n):
    A=np.zeros_like(V)
    for l in open(D+'targets/'+n+'.target'):
        if l.startswith('#') or not l.strip(): continue
        a=l.split(); A[int(a[0])]+=[float(x) for x in a[1:4]]
    return A
def T2(n): return T(n.replace('*','l'))+T(n.replace('*','r')) if '*' in n else T(n)
sk=json.load(open(D+'rigs/default.mhskel')); W=json.load(open(D+'rigs/default_weights.mhw'))['weights']; b=sk['bones']; noms=list(W)
Wd=np.zeros((len(V),len(noms)),'f4')
for i,n in enumerate(noms): a=np.array(W[n]); Wd[a[:,0].astype(int),i]=a[:,1]
J=lambda V,n:V[sk['joints'][b[n]['head']]].mean(0)
R={}
MAC={}
for s in ('male','female'):
    for a in ('young','old'):
        for e in ('caucasian','african','asian'): MAC[f'{s}-{a}-{e}']=T(f'macrodetails/{e}-{s}-{a}')
        for k in ('minweight','averageweight','maxweight'): MAC[f'{s}-{a}-{k}']=T(f'macrodetails/universal-{s}-{a}-averagemuscle-{k}')
# ---- la tête : tout ce qui est au-dessus de la base du cou
P=V+MAC['male-young-caucasian']+MAC['male-young-averageweight']; hc=np.array([n in ('head','neck01','neck02','neck03','jaw') or n.startswith(('oris','levator','orbic','oculi','temporalis','risorius','special','tongue','eye')) for n in noms]); wt=Wd[:,hc].sum(1)
y0=J(P,'neck01')[1]; fb=G=='body'; ok=fb&((P[F][:,:,1].min(1)>y0-.42)&(np.abs(P[F][:,:,0]).max(1)<1.05)); print('faces de tête',ok.sum())
grs={'tete':ok,'yeux':np.isin(G,['helper-l-eye','helper-r-eye']),'dents_h':G=='helper-upper-teeth','dents_b':G=='helper-lower-teeth','langue':G=='helper-tongue','cils':np.array([k.startswith(('helper-l-eyelashes','helper-r-eyelashes')) for k in G])}
allv=np.unique(F[np.any(list(grs.values()),0)]); jl={n:sk['joints'][b[n]['head']] for n in ('head','jaw','neck01')}; allv=np.unique(np.concatenate([allv]+list(jl.values()))); r=np.full(len(V),-1); r[allv]=np.arange(len(allv))
R['V']=V[allv].astype('f4'); R['jn']=np.array(json.dumps({k:r[v].tolist() for k,v in jl.items()}))
for k,m in grs.items(): R['F_'+k]=r[F[m]].astype('i4')
# les poids : la mâchoire, les paupières du haut
Q=P; ex=(P[np.unique(F[grs['yeux']])]); 
mach=np.zeros(len(V)); my=P[np.unique(F[grs['dents_h']])][:,1].min()
for i,n in enumerate(noms):
    if n=='jaw' or n.startswith('tongue'): mach+=Wd[:,i]
    elif n.startswith('oris'):
        w=Wd[:,i]; c=(P[:,1]*w)[fb.nonzero()[0].size and np.unique(F[fb])].sum()/max(1e-9,w[np.unique(F[fb])].sum()); print(n,round(c-my,3)); 
        if c<my+.02: mach+=w
R['mach']=mach[allv].astype('f4'); R['paup']=np.stack([sum((Wd[:,i] for i,n in enumerate(noms) if n==f'orbicularis03.{s}'),np.zeros(len(V))) for s in 'RL'],1)[allv].astype('f4')
def cible(n): A=np.linalg.norm(T(n),axis=1); return A/max(1e-9,np.percentile(A[A>0],80))
R['levre']=np.clip(np.maximum(cible('mouth/mouth-upperlip-volume-incr'),cible('mouth/mouth-lowerlip-volume-incr')),0,1)[allv].astype('f4')
for k,A in MAC.items(): R['M:'+k]=A[allv].astype('f2')
VIS='''head/head-age-decr head/head-age-incr head/head-angle-in head/head-angle-out head/head-diamond head/head-fat-decr head/head-fat-incr head/head-invertedtriangular head/head-oval head/head-rectangular head/head-round head/head-square head/head-triangular head/head-scale-horiz-decr head/head-scale-horiz-incr head/head-scale-vert-decr head/head-scale-vert-incr head/head-scale-depth-incr
nose/nose-base-down nose/nose-base-up nose/nose-curve-concave nose/nose-curve-convex nose/nose-flaring-decr nose/nose-flaring-incr nose/nose-greek-incr nose/nose-hump-decr nose/nose-hump-incr nose/nose-nostrils-width-decr nose/nose-nostrils-width-incr nose/nose-point-down nose/nose-point-up nose/nose-point-width-decr nose/nose-point-width-incr nose/nose-scale-depth-decr nose/nose-scale-depth-incr nose/nose-scale-horiz-decr nose/nose-scale-horiz-incr nose/nose-scale-vert-decr nose/nose-scale-vert-incr nose/nose-volume-decr nose/nose-volume-incr nose/nose-width1-incr nose/nose-width1-decr nose/nose-width2-incr nose/nose-width2-decr nose/nose-width3-incr nose/nose-width3-decr
chin/chin-bones-decr chin/chin-bones-incr chin/chin-cleft-incr chin/chin-height-decr chin/chin-height-incr chin/chin-jaw-drop-incr chin/chin-prominent-decr chin/chin-prominent-incr chin/chin-prognathism-incr chin/chin-triangle chin/chin-width-decr chin/chin-width-incr
mouth/mouth-angles-up mouth/mouth-angles-down mouth/mouth-cupidsbow-incr mouth/mouth-dimples-in mouth/mouth-laugh-lines-in mouth/mouth-laugh-lines-out mouth/mouth-lowerlip-volume-decr mouth/mouth-lowerlip-volume-incr mouth/mouth-lowerlip-height-incr mouth/mouth-upperlip-volume-decr mouth/mouth-upperlip-volume-incr mouth/mouth-upperlip-height-incr mouth/mouth-scale-horiz-decr mouth/mouth-scale-horiz-incr mouth/mouth-trans-down mouth/mouth-trans-up mouth/mouth-philtrum-volume-incr
eyes/*-eye-bag-incr eyes/*-eye-bag-decr eyes/*-eye-corner1-down eyes/*-eye-corner1-up eyes/*-eye-corner2-down eyes/*-eye-corner2-up eyes/*-eye-eyefold-angle-down eyes/*-eye-eyefold-convex eyes/*-eye-eyefold-concave eyes/*-eye-eyefold-down eyes/*-eye-eyefold-up eyes/*-eye-height2-decr eyes/*-eye-height2-incr eyes/*-eye-scale-decr eyes/*-eye-scale-incr eyes/*-eye-trans-in eyes/*-eye-trans-out
cheek/*-cheek-bones-decr cheek/*-cheek-bones-incr cheek/*-cheek-inner-decr cheek/*-cheek-inner-incr cheek/*-cheek-volume-decr cheek/*-cheek-volume-incr cheek/*-cheek-trans-down
forehead/forehead-nubian-incr forehead/forehead-scale-vert-incr forehead/forehead-scale-vert-decr forehead/forehead-temple-decr forehead/forehead-temple-incr forehead/forehead-trans-backward forehead/forehead-trans-forward
ears/*-ear-scale-incr ears/*-ear-scale-decr ears/*-ear-wing-incr ears/*-ear-lobe-incr ears/*-ear-wing-decr
neck/neck-double-incr neck/neck-scale-horiz-incr neck/neck-scale-horiz-decr neck/neck-scale-depth-incr neck/neck-scale-depth-decr neck/neck-scale-vert-incr
eyebrows/eyebrows-angle-down eyebrows/eyebrows-angle-up eyebrows/eyebrows-trans-down eyebrows/eyebrows-trans-up eyebrows/eyebrows-trans-forward'''.split()
U='expression/units/caucasian/'; ex=[U+f[:-7] for f in sorted(os.listdir(D+'targets/'+U)) if f.endswith('.target')]; print(' '.join(x.split('/')[-1] for x in ex))
VIS+=ex
for n in VIS: R['v:'+n.split('/')[-1]]=T2(n)[allv].astype('f2')
np.savez_compressed(ICI+'/../adulte.npz',**R); print(len(allv),os.path.getsize(ICI+'/../adulte.npz')//1024,'Ko')

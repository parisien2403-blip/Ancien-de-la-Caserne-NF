# La garde-robe : le torse, la manche et le pantalon plissés par le calcul de tissu (tissu.py), ramenés au squelette du jeu, puis changés en volumes. -> ../habits.npz
#   python patrons.py <dossier des calculs>      (homme|femme)/(ferme/ferme.npz, souple/tissu.npz, corps.npz)
import bpy, numpy as np, sys, os
from mathutils.bvhtree import BVHTree
sm=lambda u:(lambda q:q*q*(3-2*q))(np.clip(u,0,1))
def fermer(V,F):   # les trous bouchés : chaque bord rejoint son centre
    V=np.array(V); T=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]); T=T[(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])]; E=np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); k={}
    for a,b in E.tolist(): k[(a,b)]=k.get((a,b),0)+1
    be=[e for e in k if (e[1],e[0]) not in k]; pa={}
    def rac(x):
        while pa.setdefault(x,x)!=x: pa[x]=pa[pa[x]]; x=pa[x]
        return x
    for a,b in be: pa[rac(a)]=rac(b)
    gr={}
    for e in be: gr.setdefault(rac(e[0]),[]).append(e)
    P=[V]; N=[T]; n=len(V)
    for es in gr.values(): P.append(V[[e[0] for e in es]].mean(0)[None]); N.append(np.array([[b,a,n] for a,b in es])); n+=1
    return np.concatenate(P),np.concatenate(N)
def volume(V,T,mn,mx,pas,bande=.026):
    n=np.ceil((np.array(mx)-mn)/pas).astype(int)+1; ax=[mn[i]+np.arange(n[i])*pas for i in range(3)]; D=np.full(n,bande,'f4'); b=BVHTree.FromPolygons(V.tolist(),T.tolist()); I=np.zeros(n,bool)
    for i,x in enumerate(ax[0]):
        for j,z in enumerate(ax[2]):
            y=mn[1]-.05; h=[]
            while len(h)<12:
                p,_,_,_=b.ray_cast((x+1.3e-5,y,z+1.7e-5),(0,1,0))
                if p is None: break
                h.append(p[1]); y=p[1]+2e-5
            for a in range(0,len(h)-1,2): I[i,(ax[1]>h[a])&(ax[1]<h[a+1]),j]=True
    from scipy.ndimage import distance_transform_edt as dt
    pr=np.where(I,dt(I),dt(~I))*pas; k=np.argwhere(pr<bande)
    for i,j,l in k:
        q=b.find_nearest((ax[0][i],ax[1][j],ax[2][l]),bande+.01)
        if q[3] is not None: D[i,j,l]=min(bande,q[3])
    D[I]*=-1; return D.astype('f2')
def sous(F,k): f=F[k]; u=np.unique(f); r=np.full(F.max()+1,-1); r[u]=np.arange(len(u)); return u,r[f]
B=sys.argv[1]; O={}
Q=sys.argv[2] if len(sys.argv)>2 else None
for q in ([Q] if Q else ('homme','femme')):
    Z=np.load(f'{B}/{q}/corps.npz',allow_pickle=True); J=dict(zip(map(str,Z['Jn']),Z['J'])); A=C=np.load(f'{B}/{q}/souple/tissu.npz'); H,K,L=J['upperleg01.L'],J['lowerleg01.L'],J['foot.L']; S_,E_,W_=J['upperarm01.L'],J['lowerarm01.L'],J['wrist.L']; nk=J['neck01']
    # le torse
    V=A['v_V'].copy(); u,f=sous(A['v_F'],A['v_br'][A['v_F']].mean(1)<.55); V=V[u]; zz=np.interp(V[:,2],[H[2]-.10,H[2],S_[2],nk[2]],[.77,.86,1.350,1.452]); zz=np.where(V[:,2]>nk[2],1.452+(V[:,2]-nk[2]),zz)
    ym=np.interp(zz,[.80,1.0,1.2,1.4],[np.median([V[np.abs(zz-z)<.02][:,1].min(),V[np.abs(zz-z)<.02][:,1].max()]) for z in (.82,1.0,1.2,1.38)]); V=np.stack([V[:,0]*(1.0 if q=='homme' else .97),.006+(V[:,1]-ym)*.82,zz],1); P,T=fermer(V,f); O[q[0]+'_torse']=volume(P,T,np.array([-.29,-.20,.76]),[.29,.21,1.50],.0050); print(q,'torse',P.min(0).round(3),P.max(0).round(3),flush=True)
    # la manche gauche, dépliée le long d'un bras droit
    V=C['v_V']; k=(C['v_br'][C['v_F']].mean(1)>.30)&(V[C['v_F']][:,:,0].mean(1)>0); u,f=sous(C['v_F'],k); V=V[u]; l1,l2=np.linalg.norm(E_-S_),np.linalg.norm(W_-E_); d1,d2=(E_-S_)/l1,(W_-E_)/l2; t=(V-S_)@d1; w=sm((t-l1+.05)/.10)
    def rot(d):
        a=d; c=np.array([0,0,-1.]); v=np.cross(a,c); s=np.linalg.norm(v); k=a@c; M=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+M+M@M*((1-k)/s**2)
    a=(V-S_)@rot(d1).T; a[:,2]*=.305/l1; b=(V-E_)@rot(d2).T; b[:,2]=b[:,2]*.245/l2-.305; V=a*(1-w[:,None])+b*w[:,None]; V[:,2]+=1.350; ce=V[(V[:,2]<1.25)]; V[:,:2]*=.92; V[:,1]-=np.interp(V[:,2],[.85,1.05,1.25],[np.median([V[np.abs(V[:,2]-z)<.02][:,1].min(),V[np.abs(V[:,2]-z)<.02][:,1].max()]) for z in (.87,1.05,1.25)])*.8; V[:,0]-=np.interp(V[:,2],[.85,1.05,1.20],[np.median([V[np.abs(V[:,2]-z)<.02][:,0].min(),V[np.abs(V[:,2]-z)<.02][:,0].max()]) for z in (.87,1.05,1.20)]); P,T=fermer(V,f); O[q[0]+'_manche']=volume(P,T,np.array([-.13,-.11,.76]),[.11,.11,1.46],.0042); print(q,'manche',P.min(0).round(3),P.max(0).round(3),flush=True)
    # l'avant-bras et la main gauches (l'anatomie de MakeHuman), le long du même bras droit
    nm=[str(x) for x in Z['noms']]; import re; br=Z['W'][:,[i for i,n in enumerate(nm) if re.match('upperarm|lowerarm|wrist|finger|metac',n)]].sum(1); VB,FB=Z['V'],Z['F'][Z['G']=='body']; k=(br[FB].min(1)>.98)&(VB[FB][:,:,0].mean(1)>0); t=(VB-S_)@d1; k&=t[FB].min(1)>.10; u,f=sous(FB,k); V=VB[u]; t=(V-S_)@d1; w=sm((t-l1+.03)/.06); a=(V-S_)@rot(d1).T; a[:,2]*=.305/l1; b=(V-E_)@rot(d2).T; av=b[:,2]>-l2; b[:,2]=np.where(av,b[:,2]*.245/l2,-.245+(b[:,2]+l2)*.96)-.305; V=a*(1-w[:,None])+b*w[:,None]; V[:,2]+=1.350; O[q[0]+'_bras_V']=V.astype('f4'); O[q[0]+'_bras_F']=f.astype('i4'); print(q,'bras',len(V),V.min(0).round(3),V.max(0).round(3))
    # le pantalon
    V=C['p_V'].copy(); z=np.interp(V[:,2],[0,L[2],K[2],H[2],H[2]+.14],[.0,.075,.445,.860,1.0]); s=np.sign(V[:,0]); k=sm((.90-z)/.22); xl=s*(.080+(np.abs(V[:,0])-H[0])*.86); V=np.stack([V[:,0]*.83*(1-k)+xl*k,.004+(V[:,1]-(H[1]*.5+K[1]*.5))*.86-.02*(1-k),z],1); P,T=fermer(V,C['p_F']); O[q[0]+'_jambes']=volume(P,T,np.array([-.23,-.20,-.01]),[.23,.20,1.06],.0052); print(q,'jambes',P.min(0).round(3),P.max(0).round(3),flush=True)
# les plis : pour chaque direction et chaque hauteur, ce que le tissu dépasse ou creuse par rapport à sa forme lissée
from scipy.ndimage import gaussian_filter1d as gf
def plis(D,mn,pas,axe,z0,z1,sz=.030,sa=.42,R=.27):   # axe(z) -> (x,y) ; rend h[z,angle] (z : 4 mm, 96 directions)
    from scipy.ndimage import map_coordinates as mc
    zs=np.arange(z0,z1,.004); th=np.arange(96)*2*np.pi/96; r=np.arange(.012,R,.0015); H=np.zeros((len(zs),96))
    for i,z in enumerate(zs):
        x,y=axe(z); P=np.stack([(x+np.outer(np.cos(th),r)-mn[0])/pas,(y+np.outer(np.sin(th),r)-mn[1])/pas,np.full((96,len(r)),(z-mn[2])/pas)]); d=mc(D.astype('f4'),P,order=1,mode='nearest'); 
        for j in range(96): w=np.nonzero((d[j][:-1]<0)&(d[j][1:]>=0))[0]; H[i,j]=r[w[0]]+.0015*d[j][w[0]]/(d[j][w[0]]-d[j][w[0]+1]) if len(w) else np.nan
    H=np.where(np.isnan(H),np.nanmedian(H,1,keepdims=True),H); B_=gf(gf(H,sz/.004,0,mode='nearest'),sa/(2*np.pi/96),1,mode='wrap'); return np.clip(gf(gf(H-B_,.8,0),.8,1,mode='wrap'),-.016,.016).astype('f2')
for q in [Q[0]]:
    O2={k:v for k,v in O.items() if '_bras_' in k}; b=q+'_'
    O2[b+'p_torse']=plis(O[b+'torse'],(-.29,-.20,.76),.0050,lambda z:(0,.006),.80,1.44); O2[b+'p_manche']=plis(O[b+'manche'],(-.13,-.11,.76),.0042,lambda z:(0,.002),.79,1.33,.034,.7,.10); O2[b+'p_jambe']=plis(O[b+'jambes'],(-.23,-.20,-.01),.0052,lambda z:(.080,.002),.03,.92,.045,.7,.13)
    for k in O2: 
        if '_p_' in k: print(k,O2[k].shape,np.percentile(O2[k],[2,50,98]).round(4))
np.savez_compressed(f'{B}/hab_{Q}.npz',**O2)

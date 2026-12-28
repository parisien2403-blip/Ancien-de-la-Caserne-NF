# la chemise de nuit : un volume autour du corps, puis un vrai calcul de tissu (gravité, collisions) ; -> robe.npz (bras le long du corps)
import sys,time,json; sys.path.insert(0,'/home/user/ancien-de-la-caserne-nf/outils/decors')
import bpy,numpy as np; from glaise import Glaise; from mathutils.bvhtree import BVHTree; from mathutils import Vector
t0=time.time(); Z=np.load('corps.npz',allow_pickle=True); V,F,G=Z['V'],Z['F'],Z['G']; I=json.load(open('os.json')); L={k:np.array(v) for k,v in I['os'].items()}; OS=I['OS']; IO={n:i for i,n in enumerate(OS)}
import re; src=open('parts.py').read(); exec(src[src.index('def vers'):src.index('Wg=np')]); W=Z['W']; Wg=np.zeros((len(V),len(OS)))
for i,n in enumerate(Z['noms']): Wg[:,IO[vers(str(n))]]+=W[:,i]
AN=np.radians(38)
def ecarter(P,w,s=1):   # les bras s'ouvrent (s=1) ou reviennent (s=-1) ; w : poids du bras 0 et du bras 1
    O=P.copy(); 
    for q,b in ((-1,0),(1,1)):
        c=L[f'bras{b}']; a=-q*AN*s; R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); O+=w[:,b][:,None]*(((P-c)@R.T+c)-P)
    return O
wb=np.stack([Wg[:,[IO[f'{n}{b}'] for n in('bras','avant','main','doigts','pouce','phal')]].sum(1) for b in(0,1)],1)
fb=F[G=='body']; u=np.unique(fb); r=np.full(len(V),-1); r[u]=np.arange(len(u)); B=ecarter(V[u],wb[u]); fb=r[fb]; WB=Wg[u]; wbb=wb[u]
# les tranches du corps -> le volume
tz=np.linspace(.86,1.44,30); cw=wbb.sum(1)<.4
def tr(z): k=cw&(np.abs(B[:,2]-z)<.012)&(np.abs(B[:,0])<.19); q=B[k]; return np.abs(q[:,0]).max(),q[:,1].min(),q[:,1].max()
T=np.array([tr(z) for z in tz]); PAS=.0095 if 'fin' in sys.argv else .012
g=Glaise((-.62,-.42,.10),(.62,.42,1.56),PAS); X,Y,Zz=np.meshgrid(*g.ax,indexing='ij',sparse=True)
ze=np.r_[.12,.45,.80,tz]; it=lambda c:np.interp(Zz,ze,c); e=.022
rx=it(np.r_[.34,.285,.225,np.where(tz<1.30,np.maximum(T[:,0],.150),np.maximum(T[:,0],.125))+e+.012*(tz<1.25)]); y0=it(np.r_[-.29,-.245,-.190,np.where(tz<1.28,np.minimum(T[:,1],-.135),T[:,1])-e]); y1=it(np.r_[.30,.255,.185,np.where(tz<1.30,np.maximum(T[:,2],.085),T[:,2])+e]); cy,ry=(y0+y1)/2,(y1-y0)/2
k=np.sqrt((X/rx)**2+((Y-cy)/ry)**2); D=(k-1)*np.minimum(rx,ry); D=np.maximum(D,Zz-1.445); D=np.maximum(D,.13-Zz)
def cone(a,b,ra,rb):
    a,b=np.array(a),np.array(b); q=b-a; l=q@q; t=np.clip(((X-a[0])*q[0]+(Y-a[1])*q[1]+(Zz-a[2])*q[2])/l,0,1); return np.sqrt((X-a[0]-q[0]*t)**2+(Y-a[1]-q[1]*t)**2+(Zz-a[2]-q[2]*t)**2)-(ra+(rb-ra)*t)
def un(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
PT={}
for b,q in ((0,-1),(1,1)):
    P=np.array([L[f'bras{b}'],L[f'avant{b}'],L[f'main{b}']]); w=np.zeros((3,2)); w[:,b]=1; P=ecarter(P,w); PT[b]=P; D=un(D,cone(P[0]+[-q*.03,0,.01],P[1],.074,.080),.05); d=P[2]-P[1]; D=un(D,cone(P[1],P[1]+d*1.22,.080,.066),.02)
k2=un(D,cone((-.10,-.018,1.405),(.10,-.018,1.405),.055,.055),.05); D=k2
g.D=np.broadcast_to(D,g.D.shape).astype('f4').copy(); g.D[0]=g.D[-1]=1; g.D[:,0]=g.D[:,-1]=1; g.D[:,:,0]=g.D[:,:,-1]=1
C,Q=g.peau(3); m=C[Q].mean(1); garde=(m[:,2]>.155)
nk=np.sqrt((m[:,0]/.082)**2+((m[:,1]+.028)/.088)**2)<1; garde&=~(nk&(m[:,2]>1.36))
for b in(0,1): d=PT[b][2]-PT[b][1]; l=np.linalg.norm(d); t=((m-PT[b][1])@d)/l**2; garde&=~((t>.94)&(np.linalg.norm(m-PT[b][2],axis=1)<.16))
Q=Q[garde]; u2=np.unique(Q); r=np.full(len(C),-1); r[u2]=np.arange(len(u2)); C,Q=C[u2],r[Q]; 
ed=np.sort(np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]),1); ue,ct=np.unique(ed,axis=0,return_counts=True); be=ue[ct==1]   # les bords, adoucis
for _ in range(14):
    M=np.zeros_like(C); c=np.zeros(len(C)); np.add.at(M,be[:,0],C[be[:,1]]); np.add.at(M,be[:,1],C[be[:,0]]); np.add.at(c,be.ravel(),1); k=c==2; k&=C[:,2]>.30; C[k]=C[k]*.4+.6*M[k]/c[k][:,None]
print('tissu',len(C),len(Q),round(time.time()-t0,1),flush=True)
# la manche et le buste, séparés d'après le patron (et non d'après le corps le plus proche)
X,Y,Zz=C.T; rx=it(np.r_[.34,.285,.225,np.where(tz<1.30,np.maximum(T[:,0],.150),np.maximum(T[:,0],.125))+.022]); ry_=it(np.r_[.29,.25,.19,(T[:,2]-T[:,1])/2+.02]); cy_=it(np.r_[0,0,0,(T[:,2]+T[:,1])/2]); dT=(np.sqrt((X/rx)**2+((Y-cy_)/ry_)**2)-1)*np.minimum(rx,ry_); MA=np.zeros((len(C),4))
for b,q in ((0,-1),(1,1)):
    P=PT[b]; d1,d2=cone(P[0],P[1],.074,.080),cone(P[1],P[1]+(P[2]-P[1])*1.22,.080,.066); t=np.clip((np.minimum(d1,d2)*-1+dT)/.05+.35,0,1)*(X*q>.10); t=t*t*(3-2*t); u=(P[2]-P[0])/np.linalg.norm(P[2]-P[0]); c=np.clip(((C-P[1])@u)/.10+.5,0,1); c=c*c*(3-2*c); MA[:,b]=t*(1-c); MA[:,2+b]=t*c
# le calcul
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def ob(n,V,F): m=bpy.data.meshes.new(n); m.from_pydata(V.tolist(),[],[list(dict.fromkeys(f)) for f in F.tolist()]); m.update(); o=bpy.data.objects.new(n,m); sc.collection.objects.link(o); return o
bo=ob('corps',B,fb); bo.modifiers.new('c','COLLISION'); bo.collision.thickness_outer=.004; bo.collision.cloth_friction=12
co=ob('robe',C,Q); md=co.modifiers.new('t','CLOTH'); s=md.settings; s.quality=7; s.mass=.35; s.tension_stiffness=18; s.compression_stiffness=18; s.shear_stiffness=6; s.bending_stiffness=.06; s.air_damping=2.; s.tension_damping=8; s.shrink_min=.02
pg=co.vertex_groups.new(name='pin'); nk2=np.sqrt((C[:,0]/.082)**2+((C[:,1]+.028)/.088)**2)
for i in np.nonzero((C[:,2]>1.36)&(nk2<1.30))[0]: pg.add([int(i)],1.,'REPLACE')
s.vertex_group_mass='pin'; s.pin_stiffness=1.
md.collision_settings.distance_min=.004; md.collision_settings.collision_quality=3; md.collision_settings.use_self_collision=False; md.collision_settings.self_distance_min=.004
nf=int(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1].isdigit() else 45; sc.frame_start=1; sc.frame_end=nf; md.point_cache.frame_end=nf
for f in range(1,nf+1): sc.frame_set(f); f%10 or print(f,round(time.time()-t0),flush=True)
e=co.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; P=np.array([v.co[:] for v in e.vertices]); print('calcul',round(time.time()-t0,1),'s bas',P[:,2].min(),'haut',P[:,2].max(),flush=True)
# le tissu mouillé colle ; les poids pris au corps, adoucis le long du tissu
bv=BVHTree.FromPolygons(B.tolist(),[list(dict.fromkeys(f)) for f in fb.tolist()]); E=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]])
def liss(a,n):
    for _ in range(n): M=np.zeros_like(a); c=np.zeros(len(a)); np.add.at(M,E[:,0],a[E[:,1]]); np.add.at(M,E[:,1],a[E[:,0]]); np.add.at(c,E.ravel(),1); a=a*.4+.6*M/c.reshape(-1,*[1]*(a.ndim-1))
    return a
w=np.zeros((len(P),len(OS))); dist=np.zeros(len(P)); prox=np.zeros((len(P),3)); nor=np.zeros((len(P),3))
for i,p in enumerate(P):
    h,n,k,d=bv.find_nearest(Vector(p)); f=fb[k]; w[i]=WB[f].mean(0); dist[i]=d; prox[i]=h; nor[i]=n
col=lambda *n:[IO[x] for x in n]; 
for b in('0','1'): w[:,IO['avant'+b]]+=w[:,col('main'+b,'doigts'+b,'pouce'+b,'phal'+b)].sum(1); w[:,col('main'+b,'doigts'+b,'pouce'+b,'phal'+b)]=0; w[:,IO['bassin']]+=w[:,col('cuisse'+b,'tibia'+b,'pied'+b)].sum(1); w[:,col('cuisse'+b,'tibia'+b,'pied'+b)]=0
w[:,IO['buste']]+=w[:,IO['cou']]+w[:,IO['tete']]; w[:,IO['cou']]=w[:,IO['tete']]=0; w[:,col('bras0','bras1','avant0','avant1')]=0; w/=np.maximum(w.sum(1),1e-6)[:,None]; w[w.sum(1)<.5]=np.eye(len(OS))[IO['buste']]; w*=1-MA.sum(1)[:,None]; w[:,col('bras0','bras1','avant0','avant1')]=MA; w=liss(w,8 if PAS<.01 else 5); w/=w.sum(1)[:,None]
br=w[:,col('bras0','avant0')].sum(1),w[:,col('bras1','avant1')].sum(1); np.savez('robe_a.npz',V=P,F=Q,W=w,D=dist,X=prox,N=nor); H=ecarter(P,np.stack(br,1),-1); np.savez('robe.npz',V=H,F=Q,W=w,D=dist,B=ecarter(B,wbb,-1)); print('fini',round(time.time()-t0,1))

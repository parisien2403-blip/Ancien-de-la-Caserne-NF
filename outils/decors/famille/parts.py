# corps.npz -> parts.npz : la tête, les mains, les jambes, subdivisées ; les os du jeu et leurs poids
import bpy,numpy as np,re,sys,json
Z=np.load('corps.npz',allow_pickle=True); V,F,G,W,nm=Z['V'],Z['F'],Z['G'],Z['W'],list(Z['noms'])
OS=['bassin','buste','tete','machoire','bras0','avant0','bras1','avant1','cuisse0','tibia0','cuisse1','tibia1','oeil0','oeil1','paup0','paup1','plume','cape','cou','main0','main1','doigts0','doigts1','pouce0','pouce1','pied0','pied1','phal0','phal1']; IO={n:i for i,n in enumerate(OS)}
_b=np.unique(F[G=='body']); _J=dict(zip([str(x) for x in Z['Jn']],Z['J'])); _e=(_J['eye.L']+_J['eye.R'])/2; from qui import EC0; _k=abs(_J['eye.L'][0])/EC0; np.savez('repere.npz',R=np.eye(3)/_k,B=np.eye(3)*_k,t=_e,k=_k); print('repere echelle',_k)
_r=np.load('repere.npz'); _P=(V-_r['t'])@_r['R']; MACH={'jaw'}|{n for i,n in enumerate(map(str,nm)) if n.startswith('oris') and (_P[_b,2]*W[_b,i]).sum()/max(1e-9,W[_b,i].sum())<-.0600}; print('avec la mâchoire',sorted(MACH))
def vers(n):
    s='1' if n.endswith('.L') else '0'; b=n[:-2] if n[-2:] in ('.L','.R') else n
    if b in('root','pelvis','spine05'): return 'bassin'
    if b.startswith('spine') or b in('breast','clavicle','shoulder01'): return 'buste'
    if b in('neck01','neck02'): return 'cou'
    if b.startswith('upperarm'): return 'bras'+s
    if b.startswith('lowerarm'): return 'avant'+s
    if b=='wrist' or b.startswith('metacarpal'): return 'main'+s
    if b=='finger1-1': return 'main'+s
    if b.startswith('finger1'): return 'pouce'+s
    m=re.match(r'finger\d-(\d)',b)
    if m: return ('doigts' if m[1]=='1' else 'phal')+s
    if b.startswith('upperleg'): return 'cuisse'+s
    if b.startswith('lowerleg'): return 'tibia'+s
    if b=='foot' or b.startswith('toe'): return 'pied'+s
    if n in MACH or b.startswith('tongue'): return 'machoire'
    if b=='orbicularis03': return 'paup'+s
    if b=='eye': return 'oeil'+s
    return 'tete'
Wg=np.zeros((len(V),len(OS)))
for i,n in enumerate(nm): Wg[:,IO[vers(n)]]+=W[:,i]
def sub(grs,niv):
    f=F[np.isin(G,grs)]; u=np.unique(f); r=np.full(len(V),-1); r[u]=np.arange(len(u)); f=r[f]
    m=bpy.data.meshes.new('m'); m.from_pydata(V[u].tolist(),[],[list(dict.fromkeys(q)) for q in f.tolist()]); o=bpy.data.objects.new('m',m); bpy.context.scene.collection.objects.link(o)
    for j,n in enumerate(OS):
        w=Wg[u,j]; g=o.vertex_groups.new(name=n)
        for i in np.nonzero(w>1e-4)[0]: g.add([int(i)],float(w[i]),'REPLACE')
    b_=o.data.attributes.new('lev','FLOAT','POINT'); b_.data.foreach_set('value',LEV[u].astype('f4')); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=niv
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; e.calc_loop_triangles()
    P=np.array([v.co[:] for v in e.vertices]); T=np.array([t.vertices[:] for t in e.loop_triangles]); w=np.zeros((len(P),len(OS)))
    for i,v in enumerate(e.vertices):
        for g in v.groups: w[i,g.group]=g.weight
    global LV_; LV_=np.zeros(len(P)); e.attributes['lev'].data.foreach_get('value',LV_); bpy.data.objects.remove(o); return P,T,w
np.save('wg.npy',Wg)
def cible(n):
    A=np.zeros(len(V))
    for l in open('/home/user/makehumancommunity/makehuman/makehuman/data/targets/'+n+'.target'):
        if l.startswith('#') or not l.strip(): continue
        a=l.split(); A[int(a[0])]=np.linalg.norm([float(x) for x in a[1:4]])
    return A/max(1e-9,np.percentile(A[A>0],80))
LEV=np.clip(np.maximum(cible('mouth/mouth-upperlip-volume-incr'),cible('mouth/mouth-lowerlip-volume-incr')),0,1); print('levres',(LEV>.3).sum())
R={}
for n,g,k in (('corps',['body'],2),('yeux',['helper-l-eye','helper-r-eye'],1),('dents_h',['helper-upper-teeth'],1),('dents_b',['helper-lower-teeth'],1),('langue',['helper-tongue'],1),('cils',['helper-l-eyelashes-1','helper-l-eyelashes-2','helper-r-eyelashes-1','helper-r-eyelashes-2'],1)):
    P,T,w=sub(g,k); w/=np.maximum(1e-9,w.sum(1))[:,None]
    if n=='dents_h': w[:]=0; w[:,IO['tete']]=1
    if n in('dents_b','langue'): w[:]=0; w[:,IO['machoire']]=1
    if n=='yeux': w[:]=0; w[P[:,0]>0,IO['oeil1']]=1; w[P[:,0]<0,IO['oeil0']]=1
    R[n+'_V'],R[n+'_T'],R[n+'_W']=P,T,w; R[n+'_L']=LV_; print(n,len(P),len(T))
np.savez('parts.npz',**R)
Jn=list(Z['Jn']); J=Z['J']; j=lambda n:J[Jn.index(n)]; L={}
eg=lambda s:V[np.unique(F[G==f'helper-{s}-eye'])]; 
def cen(P): A=np.c_[2*P,np.ones(len(P))]; x=np.linalg.lstsq(A,(P**2).sum(1),rcond=None)[0]; return x[:3],float(np.sqrt(x[3]+x[:3]@x[:3]))
c1,r1=cen(eg('l')); c0,r0=cen(eg('r')); print('oeil',c1,r1)
for s,q in ((1,'L'),(0,'R')):
    c=c1 if s else c0
    L.update({f'bras{s}':j('upperarm01.'+q),f'avant{s}':j('lowerarm01.'+q),f'main{s}':j('wrist.'+q),f'doigts{s}':(j('finger2-1.'+q)+j('finger3-1.'+q)*2+j('finger4-1.'+q))/4,f'phal{s}':(j('finger2-2.'+q)+j('finger3-2.'+q)*2+j('finger4-2.'+q))/4,f'pouce{s}':j('finger1-2.'+q),f'cuisse{s}':j('upperleg01.'+q),f'tibia{s}':j('lowerleg01.'+q),f'pied{s}':j('foot.'+q),f'oeil{s}':c,f'paup{s}':c})
hd=j('head'); L.update(bassin=(j('upperleg01.L')+j('upperleg01.R'))/2,buste=j('spine05')+[0,0,.03],cou=j('neck01'),tete=j('head')+[0,.02,-.02],machoire=j('jaw')); L['plume']=hd+[0,.03,.02]; L['cape']=j('spine01'); 
json.dump(dict(os={k:[round(float(x),5) for x in v] for k,v in L.items()},r_oeil=r1,OS=OS),open('os.json','w')); print({k:np.round(v,3).tolist() for k,v in L.items()})

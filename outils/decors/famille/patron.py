# à lancer après gens.py, par enfant : la place de chaque point sur le patron (x, y, z depuis l'ourlet, distance à l'ourlet | manche ou jambe : x, y, longueur, emmanchure ou pièce) -> public/decors/perso/<nom>-patron(-l).bin
import gzip,json,struct,numpy as np,sys,os; from scipy.spatial import cKDTree
N=os.environ['Q']; D=sys.argv[1]; TE=sys.argv[2] if len(sys.argv)>2 else ''; H=np.load('fini.npz'); R=np.load('tissu.npz'); from qui import HAB; zb=float(R['hz'])-HAB['bas']; yc=float(np.median(R['v_Q'][np.abs(R['v_Q'][:,0])<.05][:,1])); print('zb',zb,'haut',float(R['nz'])-zb)
for s,l in (('','' ),('-l','_l')):
    P=[];U=[]
    for k in dict(h=('doudoune'+l,'pantalon'+l,'echarpe','pan','bonnet','revers','pompon','tige0','tige1'),b=('bomber'+l,'teeb','pantalon'+l,'colb','tige0','tige1'),c=('combi'+l,'pantalon'+l,'colc','ceinture','tige0','tige1')).get(TE,('veste'+l,'pantalon'+l,'col','chemise','bord','roule','tourcap','sac','tige0','tige1')):
        if k+'_P' not in H: continue
        u=H[k+'_P'].astype(float).copy(); 
        if k[:4] in('vest','chem','doud','comb','bomb','teeb'): u[:,2]-=zb; u[:,1]-=yc
        P.append(H[k+'_V']); U.append(u)
    P=np.concatenate(P); U=np.concatenate(U); K=cKDTree(P)
    b=gzip.open(D+'/'+N+TE+s+'.bin').read(); n=struct.unpack('<I',b[:4])[0]; J=json.loads(b[4:4+n]); o=J['objets']['corps']; k=o['n']; p=np.frombuffer(b,'<u2',k*4,4+n+o['pos']).reshape(-1,4)[:,:3]/65535*o['pe']+o['p0']; lp=np.frombuffer(b,'u1',k*4,4+n+o['lampe']).reshape(-1,4)[:,3]; g=np.array([m[3] for m in J['perso']['matiere']])[lp]
    q=np.stack([p[:,0],-p[:,2],p[:,1]],1); X=np.zeros((k,8)); c=(g==3)|(g==4); d,i=K.query(q[c]); X[c]=U[i]; print(N,s,k,c.sum(),'ecart',d.max()); open(D+'/'+N+TE+'-patron'+s+'.bin','wb').write(gzip.compress(np.round(np.clip(X/1.2,-1,1)*32767).astype('<i2').tobytes(),9,mtime=0))
    if not J['perso'].get('adouci'):   # les ombres cuites entre le bras et le corps, adoucies sur le tissu (le bras bouge, l'ombre resterait)
        a=np.frombuffer(b,'u1',k*4,4+n+o['lampe']).reshape(-1,4).copy(); 
        for m in np.unique(lp[c]):
            j=c&(lp==m); z=a[j,:3].astype(float); h=np.percentile(z,92,axis=0); r=np.clip((z/np.maximum(h,1)).mean(1),.02,1); a[j,:3]=np.clip(h*(r**.40)[:,None],0,255)
        J['perso']['adouci']=1; e=json.dumps(J,separators=(',',':')).encode(); e+=b' '*((-len(e))%4 if n%4==0 else 0); q0=4+n; B2=bytearray(b[q0:]); B2[o['lampe']:o['lampe']+k*4]=a.tobytes(); open(D+'/'+N+TE+s+'.bin','wb').write(gzip.compress(struct.pack('<I',len(e))+e+bytes(B2),9,mtime=0))

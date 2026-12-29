# à lancer après gens.py : la place de chaque point sur le patron (u, v, la pièce, la distance à l'ourlet) -> public/decors/perso/gosse-patron(-l).bin
import gzip,json,struct,numpy as np,sys; from scipy.spatial import cKDTree
D='/home/user/ancien-de-la-caserne-nf/public/decors/perso/'; H=np.load('patron.npz'); K=cKDTree(H['V'])
for s in ('','-l'):
    b=gzip.open(D+'gosse'+s+'.bin').read(); n=struct.unpack('<I',b[:4])[0]; J=json.loads(b[4:4+n]); print(list(J['objets'])); o=J['objets']['corps']; k=o['n']; p=np.frombuffer(b,'<u2',k*4,4+n+o['pos']).reshape(-1,4)[:,:3]/65535*o['pe']+o['p0']; lp=np.frombuffer(b,'u1',k*4,4+n+o['lampe']).reshape(-1,4)[:,3]; g=np.array([m[3] for m in J['perso']['matiere']])[lp]
    q=np.stack([p[:,0],-p[:,2],p[:,1]],1); U=np.zeros((k,8)); c=(g==3)|(g==4); d,i=K.query(q[c]); U[c,:7]=H['U'][i]; print(s,k,c.sum(),'ecart',d.max(),d.mean()); open(D+'gosse-patron'+s+'.bin','wb').write(gzip.compress(np.round(np.clip(U*[30000,30000,1000,30000,30000,30000,600000,1],-32767,32767)).astype('<i2').tobytes(),9,mtime=0))

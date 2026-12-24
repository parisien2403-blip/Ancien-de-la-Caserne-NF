# rassemble les cinq vues carrées en une vue enveloppante (180° de tour, -80° à +80°), vue de la porte
import numpy as np; from PIL import Image
import sys; OUT=sys.argv[1]; W,H=1536,1364
az=(np.arange(W)+.5)/W*np.pi-np.pi/2; el=np.radians(80)-(np.arange(H)+.5)/H*np.radians(160); A,E=np.meshgrid(az,el)
f=np.cos(E)*np.cos(A); r=np.cos(E)*np.sin(A); u=np.sin(E)   # devant, à droite, en haut
for k in ('0j','0n','1j','1n'):
    for side,sg in ((0,-1),(1,1)):
        im=[np.asarray(Image.open(f'ds/c{k}_{side*5+i}.jpg').convert('RGB'),float) for i in range(5)]
        # vue -z (i=1) : à droite quand on regarde vers +x (sg=-1) c'est +z ; vers -x (sg=1) c'est -z
        R,L=(im[2],im[1]) if sg<0 else (im[1],im[2])
        O=np.zeros((H,W,3)); D=np.zeros((H,W))-1
        for img,(a,b,c) in ((im[0],(f,r,u)),(R,(r,-f,u)),(L,(-r,f,u)),(im[3],(u,r,-f)),(im[4],(-u,r,f))):
            with np.errstate(all='ignore'): x=b/a; y=c/a
            m=(a>1e-6)&(np.abs(x)<=1.0)&(np.abs(y)<=1.0)&(D<a); px=np.clip((x+1)/2*1024-.5,0,1022.99); py=np.clip((1-y)/2*1024-.5,0,1022.99)
            px=np.nan_to_num(px); py=np.nan_to_num(py); i,j=py.astype(int),px.astype(int); s,t=(py-i)[...,None],(px-j)[...,None]; v=(img[i,j]*(1-s)+img[i+1,j]*s)*(1-t)+(img[i,j+1]*(1-s)+img[i+1,j+1]*s)*t; O[m]=v[m]; D[m]=a[m]
        Image.fromarray(O.clip(0,255).astype('u1')).save(f"{OUT}/cour-{'gd'[side]}{k[1]}{'h' if k[0]=='1' else ''}.webp",quality=80,method=6)

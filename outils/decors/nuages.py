# Les nuages du voyage en ballon : six cumulus modelés dans un volume de gouttelettes, éclairés de six côtés (droite, gauche, haut, bas, devant, derrière) ;
# le jeu recompose ensuite la lumière du soleil, de la lune et de la ville pour n'importe quelle heure.     python nuages.py <dossier des matières>
import numpy as np, sys, os
from PIL import Image
from multiprocessing import Pool
N = 240
def bruit(g, f, n=N):   # un bruit de valeurs, lissé, en trois dimensions
    a = g.random((f+3,)*3).astype('f4'); t = np.linspace(0, f, n, endpoint=False); i = t.astype(int); u = (t-i).astype('f4'); u = u*u*(3-2*u)
    for ax in range(3): s = [1, 1, 1]; s[ax] = n; w = u.reshape(s); a = np.take(a, i, ax)*(1-w)+np.take(a, i+1, ax)*w
    return a
def cellules(g, f, n=N):   # des bulles serrées (Worley), ce qui fait les choux-fleurs
    P = np.stack(np.meshgrid(*[np.arange(f+2)]*3, indexing='ij'), -1).reshape(-1, 3)-1+g.random(((f+2)**3, 3)); D = np.full((n,)*3, 9., 'f4'); h = f/n; t = (np.arange(n)+.5)*h
    for p in P:
        lo = np.maximum(0, ((p-1.05)/h).astype(int)); hi = np.minimum(n, ((p+1.05)/h).astype(int)+1)
        if (hi <= lo).any(): continue
        s = tuple(slice(a, b) for a, b in zip(lo, hi)); d = (t[s[0]]-p[0])[:, None, None]**2+(t[s[1]]-p[1])[None, :, None]**2+(t[s[2]]-p[2])[None, None]**2; D[s] = np.minimum(D[s], d)
    return 1-np.clip(np.sqrt(D), 0, 1)
def nuage(k):
    g = np.random.default_rng(40+k); x = np.linspace(-.80, .80, N, dtype='f4'); X, Y, Z = np.meshgrid(x, x+.02, x, indexing='ij', sparse=True); R = np.full((N,)*3, -9., 'f4'); haut = (1., .62, .9, .45, .7, .5)[k]; nb = (15, 13, 17, 12, 14, 11)[k]   # Y vers le haut
    for i in range(nb):   # les gros bouillons, posés sur une base plate
        a = g.uniform(-1, 1); px = a*.62; h = haut*(1-abs(a)**1.6)*g.uniform(.25, 1.); r = g.uniform(.17, .30)*(1.1-.35*abs(a)); py = -.48+h*.95*(1-r); pz = g.uniform(-.30, .30)*(1-abs(a)*.6); R = np.maximum(R, 1-np.sqrt((X-px)**2+((Y-py)*1.12)**2+(Z-pz)**2)/r)
    f1, f2, f3 = cellules(g, 6), cellules(g, 13), cellules(g, 27); b = bruit(g, 5)*.6+bruit(g, 11)*.4; b3 = bruit(g, 40)
    d = R+(f1-.45)*.95+(f2-.45)*.52+(f3-.45)*.26+(b-.5)*.70; d -= np.clip((-.50-Y+.10*(b-.5))/.10, 0, 1)*2.2; d = np.clip(d*2.6+(b3-.5)*.5, 0, 1); bo = np.clip((1-np.maximum(np.maximum(abs(X), abs(Y)), abs(Z))/.80)/.10, 0, 1); d *= bo
    dl = 1.6/N; dens = d*17; tau = {}
    for nom, ax, inv in (('d', 0, 1), ('g', 0, 0), ('h', 1, 1), ('b', 1, 0), ('a', 2, 1), ('r', 2, 0)):   # l'épaisseur traversée jusqu'à la lumière, le long de chaque axe
        q = np.flip(dens, ax) if inv else dens; c = np.cumsum(q, ax, dtype='f4')*dl; tau[nom] = np.flip(c, ax) if inv else c
    pou = 1-np.exp(-dens*dl*2.4); v = np.flip(pou, 2); T = np.cumprod(1-v, 2, dtype='f4'); T = np.concatenate([np.ones((N, N, 1), 'f4'), T[:, :, :-1]], 2); w = v*T; al = w.sum(2); out = {}
    for nom, t in tau.items(): e = .62*np.exp(-t*1.55)+.30*np.exp(-t*.42)+.08*np.exp(-t*.12); poudre = 1-.35*np.exp(-dens*.35); out[nom] = (w*np.flip(e*poudre, 2)).sum(2)/np.maximum(al, 1e-3)
    return k, out, al
if __name__ == '__main__':
    T, H = 512, 342; A = np.zeros((H*2, T*3, 4)); B = np.zeros((H*2, T*3, 3))
    with Pool(3) as p:
        for k, o, al in p.imap_unordered(nuage, range(6)):
            f = lambda a: np.array(Image.fromarray(np.flipud(a.T).astype('f4')).resize((T, T), 3))[118:118+H]; s = (slice(k//3*H, k//3*H+H), slice(k % 3*T, k % 3*T+T))
            al2 = np.clip(f(al), 0, 1); vide = al2 < .02
            for M, i, n in ((A, 0, 'd'), (A, 1, 'h'), (A, 2, 'r'), (B, 0, 'g'), (B, 1, 'b'), (B, 2, 'a')): c = np.clip(f(o[n]), 0, 1); c[vide] = c[~vide].mean(); M[s+(i,)] = np.sqrt(c)
            A[s+(3,)] = al2
    q = lambda a: (np.clip(a, 0, 1)*255+.5).astype('u1')
    Image.fromarray(q(A)).save(sys.argv[1]+'/nuagesa.webp', quality=86, method=6, exact=True); Image.fromarray(q(B)).save(sys.argv[1]+'/nuagesb.webp', quality=86, method=6)
    im = np.ones((H*2, T*3, 3))*np.array([.35, .45, .70]); a = A[..., 3:]; c = (A[..., :1]**2*.9+A[..., 1:2]**2*.3)*np.array([1.25, .85, .50])+(A[..., 1:2]**2)*np.array([.30, .36, .55])+B[..., 1:2]**2*np.array([.25, .15, .2]); Image.fromarray(q((im*(1-a)+c*a)**.8)).save(sys.argv[1]+'/../essai_nuages.jpg') if len(sys.argv) > 2 else None

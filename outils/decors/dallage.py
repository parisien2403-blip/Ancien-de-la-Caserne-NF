# Le dallage de Notre-Dame, peint par calcul : grands carreaux de marbre noir et de pierre blanche posés en losange, veinés, usés (2,4 m, se répète)
import numpy as np, sys; from PIL import Image
R = np.random.default_rng(5); N = 1024; Y, X = np.mgrid[0:N, 0:N]/N
def bruit(f, o=5):
    O = np.zeros((N, N)); a = 1; s = 0
    for k in range(o):
        n = f*2**k
        if n > N: break
        G = R.random((n, n)); y, x = Y*n, X*n; i, j = y.astype(int), x.astype(int); u, v = y-i, x-j; u, v = u*u*(3-2*u), v*v*(3-2*v); O += a*((G[i, j]*(1-u)+G[(i+1) % n, j]*u)*(1-v)+(G[i, (j+1) % n]*(1-u)+G[(i+1) % n, (j+1) % n]*u)*v); s += a; a *= .55
    return O/s
n = 4; a, b = (X+Y)*n, (X-Y)*n; i, j = np.floor(a).astype(int), np.floor(b).astype(int); fa, fb = a-i, b-j; noir = (i+j) % 2 == 1; idd = ((i % 8)*8+(j % 8)); t = R.random(64)[idd]; t2 = R.random(64)[idd]
g, v1, v2 = bruit(6), bruit(4), bruit(9); ve = np.exp(-np.abs(v1+.25*(v2-.5)-.35-.3*t)*70); ve2 = np.exp(-np.abs(v2-.55+.2*t2)*90)
bl = np.array([226, 217, 199.])*(.86+.16*t[..., None]+.14*(g[..., None]-.5))-(ve*26+ve2*16)[..., None]*np.array([1, 1.05, 1.15]); no = np.array([46, 45, 47.])*(.8+.5*t2[..., None]+.7*(g[..., None]-.5))+(ve*60+ve2*34)[..., None]
C = np.where(noir[..., None], no, bl); d = np.minimum.reduce([fa, 1-fa, fb, 1-fb]); C *= (1-.55*np.exp(-(d/.012)**2))[..., None]; C *= (1-.10*np.exp(-d/.05))[..., None]; C = C*(.93+.14*bruit(3, 3))[..., None]
Image.fromarray(np.clip(C, 0, 255).astype('u1')).save(sys.argv[1]+'/dallage.webp', quality=88, method=6); Image.fromarray(np.full((8, 8, 3), (128, 128, 255), 'u1')).save(sys.argv[1]+'/dallage_n.webp')

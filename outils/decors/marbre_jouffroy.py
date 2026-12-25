# Le sol du passage Jouffroy (refait en 1987) : des carreaux de marbre posés en losange, blancs veinés, gris et noirs
#   python marbre_jouffroy.py <dossier des matières>     1024 px = 1,8 m, sans couture
import sys, numpy as np
from PIL import Image
R = np.random.default_rng(4); N = 1024; Y, X = np.mgrid[0:N, 0:N]/N
def bruit(f, o=6):
    O = np.zeros((N, N)); a = 1; s = 0
    for k in range(o):
        n = f*2**k; g = R.random((n, n)); y = np.arange(N)*n/N; y0 = y.astype(int); t = y-y0; t = t*t*(3-2*t); y1 = (y0+1) % n; A = g[y0]*(1-t[:, None])+g[y1]*t[:, None]; O += a*(A[:, y0]*(1-t)+A[:, y1]*t); s += a; a *= .55
    return O/s
n = 6; u = (X+Y)*n/1.; v = (X-Y)*n/1.; i, j = np.floor(u).astype(int), np.floor(v).astype(int); fu, fv = u-i, v-j   # des losanges de 21 cm
b1, b2, b3 = bruit(4), bruit(7), bruit(3); t = (i*7+j*13) % 11/11.; ve = np.exp(-np.abs(np.sin((X*3+Y*5+b1*5+t*4)*np.pi))*14); ve2 = np.exp(-np.abs(np.sin((X*7-Y*4+b2*7+t*7)*np.pi))*22)
k = (i % 2)*2+(j % 2); C = np.zeros((N, N, 3)); bl = np.array([226, 222, 212])*(.93+.10*b3[..., None])-(ve*.30+ve2*.16)[..., None]*np.array([120, 116, 108])*.8; no = np.array([44, 44, 48])*(.8+.5*b2[..., None])+(ve*.5+ve2*.35)[..., None]*np.array([110, 108, 104])*.8; gr = np.array([150, 148, 144])*(.86+.24*b1[..., None])-(ve*.25)[..., None]*70+(ve2*.3)[..., None]*50
C = np.where((k == 0)[..., None], no, np.where((k == 3)[..., None], gr, bl)); C *= (.95+.09*t)[..., None]; e = np.minimum(np.minimum(fu, 1-fu), np.minimum(fv, 1-fv)); C *= np.clip(e/.02, .55, 1)[..., None]
Image.fromarray(np.clip(C, 0, 255).astype('u1')).save(sys.argv[1]+'/marbre_d.webp', quality=88); h = np.clip(e/.03, 0, 1); gx, gy = np.roll(h, 1, 1)-np.roll(h, -1, 1), np.roll(h, 1, 0)-np.roll(h, -1, 0); M = np.stack([gx*.5, -gy*.5, np.ones_like(h)], 2); M /= np.linalg.norm(M, axis=2)[..., None]; Image.fromarray(((M+1)*127.5).astype('u1')).save(sys.argv[1]+'/marbre_d_n.webp', quality=88)

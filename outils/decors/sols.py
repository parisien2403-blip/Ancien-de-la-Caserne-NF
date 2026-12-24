# Les sols de Paris, peints par calcul (aucune photo) : le pavé de granit (2,4 m), les dalles du parvis (4,8 m), l'asphalte des trottoirs (3 m) ; couleur et relief
#   python sols.py <dossier>
import numpy as np, sys
from PIL import Image
D = sys.argv[1]; R = np.random.default_rng(11); N = 1024
def bruit(fy, fx, oct=5, p=.55):
    O = np.zeros((N, N)); a = 1; s = 0
    for o in range(oct):
        ny, nx = int(fy*2**o), int(fx*2**o)
        if max(ny, nx) > N: break
        G = R.random((ny, nx)); y = np.arange(N)*ny/N; x = np.arange(N)*nx/N; y0, x0 = y.astype(int), x.astype(int); f = lambda t: t*t*(3-2*t); ty, tx = f(y-y0)[:, None], f(x-x0)[None]; y1, x1 = (y0+1) % ny, (x0+1) % nx
        O += a*((G[y0][:, x0]*(1-ty)+G[y1][:, x0]*ty)*(1-tx)+(G[y0][:, x1]*(1-ty)+G[y1][:, x1]*ty)*tx); s += a; a *= p
    return O/s
def sauve(A, n, q): Image.fromarray(np.clip(A, 0, 255).astype('u1')).save(f'{D}/{n}.webp', quality=q, method=6)
def normale(H, k, n, q=90): gx = (np.roll(H, -1, 1)-np.roll(H, 1, 1))*k; gy = (np.roll(H, -1, 0)-np.roll(H, 1, 0))*k; V = np.stack([-gx, gy, np.ones_like(H)], -1); V /= np.linalg.norm(V, axis=2, keepdims=True); sauve(V*127.5+127.5, n+'_n', q)
def pierres(T, rang, lmin, lmax, jx=.0, jy=.0, coin=.22):   # des rangs de pierres de longueurs inégales : pour chaque pixel, sa pierre et sa distance au joint
    Y, X = np.mgrid[0:N, 0:N]*T/N; wx = (bruit(9, 9, 3)-.5)*jx; wy = (bruit(9, 9, 3)-.5)*jy; n = round(T/rang); Yg = (Y+wy) % T; r = np.minimum((Yg/rang).astype(int), n-1); fy = Yg-r*rang; I = np.zeros((N, N), int); E = np.zeros((N, N)); U = np.zeros((N, N)); V_ = np.zeros((N, N)); off = 0
    for k in range(n):
        L = []
        while sum(L) < T-lmin*.6: L.append(R.uniform(lmin, lmax))
        L = np.array(L)*T/sum(L); C = np.concatenate([[0], np.cumsum(L)]); m = r == k; x = (X+wx+k*.377*lmax)[m] % T; j = np.clip(np.searchsorted(C, x, 'right')-1, 0, len(L)-1); dx = np.minimum(x-C[j], C[j+1]-x); dy = np.minimum(fy[m], rang-fy[m]); I[m] = off+j; e = min(lmin, rang)*coin; q = np.maximum(e-dx, 0)**2+np.maximum(e-dy, 0)**2; E[m] = np.where((dx < e) | (dy < e), e-np.sqrt(q), np.minimum(dx, dy)); E[m] = np.minimum(E[m], np.minimum(dx, dy)); U[m] = (x-C[j])/L[j]-.5; V_[m] = fy[m]/rang-.5; off += len(L)
    return I, E, U, V_, off
hx = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
g1, g2, g3 = bruit(4, 4, 6), bruit(60, 60, 4), bruit(220, 220, 2)
# --- le pavé : granit gris, bleuté, rosé, usé par les roues ; joints de sable
I, E, U, V_, n = pierres(2.4, .15, .17, .25, .030, .022); P = np.array([hx(c) for c in ('#8f8b84', '#7f7d79', '#9a948a', '#87807a', '#7a7975', '#98897f', '#a29c92')])[R.integers(0, 7, n)]*R.uniform(.86, 1.10, (n, 1)); a = np.clip((E-.006)/.018, 0, 1); a = a*a*(3-2*a)
C = P[I]*(.80+.26*g2+.20*(g3-.5)+.12*g1)[..., None]; J = hx('#5d5447')*(.7+.6*g2)[..., None]; C = J*(1-a[..., None])+C*a[..., None]; C *= (.86+.14*np.clip(E/.05, 0, 1))[..., None]; sauve(C*.98, 'pave', 84)
H = a*(1-.55*(U**2+V_**2)*1.6)*.9+.10*(g2-.5)*a+.05*(g3-.5)+(U*(R.random(n)-.5)[I]+V_*(R.random(n)-.5)[I])*.28*a; normale(H, 3.4, 'pave')
# --- les dalles : pierre calcaire et granit clair, grands rangs, traces d'usure, petits éclats
I, E, U, V_, n = pierres(4.8, .60, .70, 1.25, .006, .006, .035); P = np.array([hx(c) for c in ('#cdc4b1', '#c2b9a6', '#d6cebc', '#bdb5a6', '#c9bfa9')])[R.integers(0, 5, n)]*R.uniform(.92, 1.05, (n, 1)); a = np.clip((E-.004)/.007, 0, 1)
t = np.clip((bruit(7, 7, 5)-.52)*4, 0, 1); C = P[I]*(.88+.16*g1+.12*(g2-.5)+.10*(g3-.5))[..., None]; C = C*(1-.13*t[..., None]); C = hx('#7c7263')*(1-a[..., None])+C*a[..., None]; sauve(C, 'dalle', 84); normale(a*.8+.10*g2+.05*g3+(U*(R.random(n)-.5)[I]+V_*(R.random(n)-.5)[I])*.10*a, 2.2, 'dalle')
# --- l'asphalte : grain fin, gravillons clairs, reprises, taches
gr = R.random((N, N)); gr = (gr+np.roll(gr, 1, 0)+np.roll(gr, 1, 1)+np.roll(gr, (1, 1), (0, 1)))/4; pt = gr > .80; C = hx('#8c8a86')[None, None]*(.86+.16*g1+.18*(g2-.5)+.16*(gr-.5))[..., None]; C = C*(1-.16*np.clip((bruit(3, 3, 4)-.56)*5, 0, 1))[..., None]; C[pt] = C[pt]*.6+hx('#c9c4ba')*.4; sauve(C, 'bitume', 82); normale(gr*.7+.4*g2, 1.5, 'bitume', 60)

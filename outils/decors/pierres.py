# Les pierres de Paris, peintes par calcul (aucune photo) : la taille lisse et le bossage piqué ; couleur et relief
import numpy as np, sys
from PIL import Image, ImageFilter
sys.argv = [sys.argv[0], '/tmp/x_tex', *sys.argv[1:]]; D = sys.argv[2]; R = np.random.default_rng(5); N = 1024
def bruit(h, w, fy, fx, oct=5, p=.55):
    O = np.zeros((h, w)); a = 1; s = 0
    for o in range(oct):
        ny, nx = int(fy*2**o), int(fx*2**o)
        if ny > h or nx > w: break
        G = R.random((ny, nx)); y = np.arange(h)*ny/h; x = np.arange(w)*nx/w; y0, x0 = y.astype(int), x.astype(int); f = lambda t: t*t*(3-2*t); ty, tx = f(y-y0)[:, None], f(x-x0)[None]; y1, x1 = (y0+1) % ny, (x0+1) % nx
        O += a*((G[y0][:, x0]*(1-ty)+G[y1][:, x0]*ty)*(1-tx)+(G[y0][:, x1]*(1-ty)+G[y1][:, x1]*ty)*tx); s += a; a *= p
    return O/s
def flou(A, r): return np.real(np.fft.ifft2(np.fft.fft2(A)*np.exp(-2*(np.pi*r)**2*(np.fft.fftfreq(N)[:, None]**2+np.fft.fftfreq(N)[None]**2))))
def sauve(A, n, q): Image.fromarray(np.clip(A, 0, 255).astype('u1')).save(f'{D}/{n}.webp', quality=q, method=6)
def normale(H, k, n): gx = (np.roll(H, -1, 1)-np.roll(H, 1, 1))*k; gy = (np.roll(H, -1, 0)-np.roll(H, 1, 0))*k; V = np.stack([-gx, gy, np.ones_like(H)], -1); V /= np.linalg.norm(V, axis=2, keepdims=True); sauve(V*127.5+127.5, n+'_n', 90)
teinte = lambda g, a, b: (np.array(a)*(1-g[..., None])+np.array(b)*g[..., None])
# --- la pierre lisse : grain fin, coquilles, coulures pâles
g1, g2, g3 = bruit(N, N, 5, 5, 6), bruit(N, N, 90, 90, 3), bruit(N, N, 3, 14, 5); H = .5*bruit(N, N, 60, 60, 4); tr = np.zeros((N, N))
for _ in range(420): y, x = R.integers(N, size=2); tr[y, x] = R.uniform(.4, 1)
tr = np.clip(flou(tr, 1.6)*14, 0, 1); H -= tr*.5
C = teinte(np.clip((g1-.3)*2, 0, 1), (214, 208, 196), (250, 246, 236))*(.93+.12*g2)[..., None]*(1-.10*np.clip((g3-.52)*4, 0, 1))[..., None]*(1-.28*tr)[..., None]; sauve(C, 'taille', 82); normale(H, 1.0, 'taille')
# --- le bossage piqué : la surface éclatée au marteau, ses trous allongés
P = np.zeros((N, N)); Y, X = np.mgrid[-26:27, -26:27]
for _ in range(1050):
    y, x = R.integers(N, size=2); a = R.normal(.15, .5); l, w = R.uniform(8, 19), R.uniform(3.5, 7.5); u = X*np.cos(a)+Y*np.sin(a); v = -X*np.sin(a)+Y*np.cos(a); t = R.uniform(.45, 1)*np.clip(1.25-(u/l)**2-(v/w)**2, 0, 1)**.7; iy, ix = (y+Y) % N, (x+X) % N; P[iy, ix] = np.maximum(P[iy, ix], t)
rg = bruit(N, N, 22, 22, 5); H = flou(rg*1.5-P*1.15, 1.2); H = (H-H.min())/(H.max()-H.min()); g1 = bruit(N, N, 4, 4, 6)
C = teinte(np.clip((g1-.3)*2, 0, 1), (206, 199, 186), (248, 243, 232))*(.60+.44*np.clip(H*1.35, 0, 1))[..., None]*(.94+.10*bruit(N, N, 120, 120, 2))[..., None]; sauve(C, 'piquee', 82); normale(H, 7, 'piquee')

# --- l'appareil : les assises de pierre de taille, leurs joints, les coulures noires de la ville (1 carreau = 4 m : dix assises)
As = np.zeros((N, N)); To = np.zeros((N, N)); nb = 10; ys = np.round(np.linspace(0, N, nb+1)).astype(int); Yg, Xg = np.mgrid[0:N, 0:N]; Dj = np.full((N, N), 99.)
for j in range(nb):
    a, b = ys[j], ys[j+1]; xs = [int(R.integers(0, 90))]
    while xs[-1] < N+xs[0]-150: xs.append(xs[-1]+int(R.integers(110, 215)))
    xs = xs[:-1] if N+xs[0]-xs[-1] < 90 else xs; xs.append(N+xs[0])
    for x0, x1 in zip(xs, xs[1:]):
        X_ = np.arange(x0, x1); d = np.minimum(np.minimum(X_-x0, x1-1-X_)[None], np.minimum(np.arange(a, b)-a, b-1-np.arange(a, b))[:, None]); Dj[a:b, X_ % N] = d; To[a:b, X_ % N] = R.normal(0, 1); As[a:b, X_ % N] = R.normal(0, .5)
jt = np.clip(1-Dj/2.6, 0, 1); ar = np.clip(Dj/9, 0, 1)**.5; g1, g2, g3 = bruit(N, N, 4, 4, 6), bruit(N, N, 70, 70, 3), bruit(N, N, 2, 26, 5); H = ar*1.6+.35*bruit(N, N, 50, 50, 4)+As*.2-tr*.4
C = teinte(np.clip((g1-.3)*2, 0, 1), (205, 196, 180), (246, 240, 227))*(1+.045*To)[..., None]*(.92+.14*g2)[..., None]*(1-.36*np.clip((g3-.50)*4, 0, 1)*np.clip(g1*1.5, 0, 1))[..., None]*(1-.42*jt)[..., None]*(1-.22*tr)[..., None]; sauve(C, 'assise', 80); normale(H, 1.5, 'assise')

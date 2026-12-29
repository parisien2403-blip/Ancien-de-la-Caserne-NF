# Les sols de l'appartement hanté, dits par la famille : le petit carrelage crème semé de bleu et de rouge (entrée, couloir, cuisine, toilettes, salle à manger) ; le lino marron foncé, faux parquet (les autres pièces). Usés, sales.
#   python hante_sols.py <dossier matieres>
import sys, math, numpy as np; from PIL import Image
OUT = sys.argv[1]; N = 1024; Y, X = np.mgrid[0:N, 0:N]/N; L = lambda t: (lambda q: q*q*(3-2*q))(np.clip(t, 0, 1)); g3 = lambda v: v[..., None]
def bruit(fx, fy, g): F = np.fft.fft2(g.normal(size=(N, N))); u = np.abs(np.fft.fftfreq(N)*N); q = np.real(np.fft.ifft2(F*np.exp(-(u[None]/fx)**2-(u[:, None]/fy)**2))); q -= q.mean(); return q/q.std()
def sortir(nom, c, h, rl): Image.fromarray((np.clip(c, 0, 1)*255).astype('u1')).save(f'{OUT}/{nom}.webp', quality=86); gx = (np.roll(h, 1, 1)-np.roll(h, -1, 1))*rl; gy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*rl; n = np.stack([gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(f'{OUT}/{nom}_n.webp', quality=88)
def carrelage():   # seize carreaux de côté
    g = np.random.default_rng(14); K = 16; i, j = (X*K).astype(int), (Y*K).astype(int); u, v = X*K-i, Y*K-j; T = np.zeros((K, K), int); q = [(a, b) for a in range(K) for b in range(K)]; g.shuffle(q); n = 0
    for a, b in q:   # quelques bleus clairs, bleu nuit, rouges ; parfois deux côte à côte
        if n >= 27: break
        if g.random() < .78 and any(T[(a+x) % K, (b+y) % K] for x in (-1, 0, 1) for y in (-1, 0, 1)): continue
        T[a, b] = (1, 2, 1, 2, 3)[n % 5]; n += 1
    P = np.array(((.86, .79, .62), (.33, .53, .69), (.19, .27, .44), (.58, .16, .13))); t = T[j, i]; te = g.normal(0, 1, (K, K))[j, i]; c = P[t]*(1+.035*te+.035*bruit(26, 26, g)+.020*bruit(110, 110, g))[..., None]; c[..., 2] *= 1-.03*np.clip(te, -1, 1)
    e = np.minimum(np.minimum(u, 1-u), np.minimum(v, 1-v))+.006*bruit(60, 60, g); jo = L((.050-e)/.022); bo = L((.105-e)/.06); c = c*(1-.16*bo[..., None])
    ec = L((bruit(15, 15, g)-2.0)/.25)*L((.22-e)/.1); fe = np.zeros((N, N))   # éclats des coins, carreaux fendus
    for a, b in ((3, 5), (11, 9), (7, 14), (14, 2), (1, 11)): m = (i == a) & (j == b); s = (u-.5)*math.cos(a)+(v-.5)*math.sin(a)+.05*bruit(9, 9, g)*.5; fe = np.maximum(fe, m*np.clip(1-np.abs(s)*48, 0, 1))
    c = c*(1-np.clip(ec*.75+fe*.8, 0, 1)[..., None]*np.array((.55, .62, .70))); c = c*(1-jo[..., None])+np.array((.43, .33, .21))*(1+.10*bruit(80, 80, g))[..., None]*jo[..., None]
    cr = L((bruit(4, 4, g)-.2)/1.5)*.36+L((bruit(16, 16, g)-1.2)/.9)*.24; c = c*(1-cr[..., None]*np.array((.62, .74, .92))); ra = np.clip(bruit(3, 160, g)-2.4, 0, 1)*.14; c = c*(1-ra[..., None]); sortir('h79ctc', c, (1-jo)*.9-.25*bo-.35*ec-.5*fe+.012*bruit(90, 90, g), 1.5)
def lino():   # des lames imprimées, le dessin trop régulier du faux bois, le brillant parti là où l'on marche
    g = np.random.default_rng(79); K = 8; j = (Y*K).astype(int); v = Y*K-j; dec = np.array((0, .42, .17, .63, .30, .81, .09, .55))[j]; xx = (X*2+dec) % 2; i = xx.astype(int); u = xx-i; id_ = j*2+i; te = g.normal(0, 1, 16)[id_]; ph = g.integers(0, N, 16)[id_]
    a = bruit(3, 70, g); b = bruit(7, 190, g); w = bruit(2, 6, g); r = (np.arange(N)[:, None]+ph) % N; s = (np.arange(N)[None]+ph*3) % N; a, b, w = a[r, s], b[r, s], w[r, s]; ve = .5+.5*np.sin((v*5+w*.9+te)*2*math.pi); f = .5+.13*a+.10*b+.20*(ve**2-.4)+.075*te
    c = np.array((.285, .152, .084))*(.52+.96*np.clip(f, 0, 1.4))[..., None]; e = np.minimum(np.minimum(v, 1-v)*.125, np.minimum(u, 1-u)*.5); jo = L((.0028-e)/.0016); c = c*(1-.72*jo[..., None]); us = L((bruit(3, 3, g)-.3)/1.3); c = c*(1-.30*us[..., None])+np.array((.120, .098, .075))*(us*.52)[..., None]
    ra = np.clip(bruit(200, 5, g)-2.3, 0, 1)+np.clip(bruit(6, 200, g)-2.5, 0, 1); c = c+np.array((.10, .085, .065))*(ra*.7)[..., None]; ta = L((bruit(7, 7, g)-1.5)/.5); c = c*(1-.45*ta[..., None]); br = L((bruit(11, 11, g)-2.45)/.12); c = c*(1-br[..., None])+np.array((.045, .030, .022))*br[..., None]; sortir('h79lno', c, .06*f-.55*jo-.10*ra-.4*br+.02*bruit(5, 5, g), 1.2)
carrelage(); lino()

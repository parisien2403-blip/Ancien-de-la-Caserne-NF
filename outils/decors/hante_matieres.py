# Les matières des meubles de l'appartement hanté : le velours côtelé, la laine, le satin, les bois, l'émail, le chrome ; carreaux qui se répètent, couleur claire (la teinte vient du meuble)
#   python hante_matieres.py <dossier matieres>
import sys, math, numpy as np; from PIL import Image, ImageFilter
OUT = sys.argv[1]; N = 512; R = np.random.default_rng(7); Y, X = np.mgrid[0:N, 0:N]/N; T = 2*math.pi
def bruit(n, fx, fy, g=R, p=1.):   # un bruit qui boucle ; fx, fy : les fréquences les plus hautes (étiré si différentes)
    F = np.fft.fft2(g.normal(size=(N, N))); u, v = np.abs(np.fft.fftfreq(N)*N), np.abs(np.fft.fftfreq(N)*N); w = np.exp(-(u[None]/fx)**2-(v[:, None]/fy)**2); q = np.real(np.fft.ifft2(F*w)); q -= q.mean(); return q/q.std()*p
def sortir(nom, c, h, rl):   # c : la couleur (N, N, 3) ; h : le relief
    Image.fromarray((np.clip(c, 0, 1)*255).astype('u1')).save(f'{OUT}/{nom}.webp', quality=88); gx = (np.roll(h, 1, 1)-np.roll(h, -1, 1))*rl; gy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*rl; n = np.stack([gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(f'{OUT}/{nom}_n.webp', quality=90)
g3 = lambda v, t=(1, 1, 1): np.stack([v*t[0], v*t[1], v*t[2]], -1)
def velours(): b = bruit(0, 5, 5); q = np.abs(np.sin(T/2*X*22)); h = q**.6*.9+bruit(0, 90, 60)*.05; sortir('h79vel', g3(.50+.36*q**.8+.05*b+bruit(0, 120, 40)*.03), h, 3.2)
def laine(): a = np.sin(T*X*44)*np.sin(T*Y*44); q = (np.sin(T*(X*22+Y*22)) > 0)*1.; h = np.where(q > 0, np.abs(np.sin(T*X*44)), np.abs(np.sin(T*Y*44)))+bruit(0, 150, 150)*.10; sortir('h79tis', g3(.66+.18*h+.05*bruit(0, 6, 6)+bruit(0, 200, 200)*.04), h, 2.0)
def satin(): h = bruit(0, 9, 5)*.25+np.sin(T*(X*60+Y*4))*.05; sortir('h79sat', g3(.84+.05*bruit(0, 5, 5)+.03*np.sin(T*X*64)), h, 5.)
def bois(nom, n, cont, noeuds=0, ronce=0):   # le fil court le long de X ; les veines en flammes
    w = bruit(0, 1.8, 4)*.034+bruit(0, 5, 14)*.010; a = Y+w*(1+ronce); d = np.zeros((N, N))
    for k in range(noeuds):
        x0, y0 = R.random(2); dx = (X-x0+.5) % 1-.5; dy = (Y-y0+.5) % 1-.5; r = np.hypot(dx*.55, dy); a = a+.055*np.sign(dy)*np.exp(-(r/.055)**2); d = np.maximum(d, np.exp(-(r/.013)**2))
    v = .5+.5*np.sin(T*a*n); v2 = .5+.5*np.sin(T*(a*n*3+.3)); f = bruit(0, 6, 190); g = np.clip(bruit(0, 14, 230)-1.35, 0, 1); q = .80+cont*(.55*(v**2.2-.4)+.20*(v2-.5)+.14*f)-.30*g-.55*d+.05*bruit(0, 3, 3)
    sortir(nom, np.stack([q, q*(.99-.05*(1-v)), q*(.98-.09*(1-v))], -1), -.35*g+.12*f*.5+.10*v, 2.2)
def email(): h = bruit(0, 26, 26)*.012; e = np.clip(bruit(0, 40, 40)-3.0, 0, 1); sortir('h79ema', g3(.95+.012*bruit(0, 4, 4)-.5*e, (1, .985, .95)), h, 6.)
def laque(): sortir('h79laq', g3(.92+.03*bruit(0, 4, 4)+.012*bruit(0, 60, 60)), bruit(0, 60, 24)*.05, 3.)
def chrome(): r = np.clip(bruit(0, 30, 30)-2.3, 0, 1); sortir('h79chr', np.stack([.93-.35*r, .93-.55*r, .95-.75*r], -1), bruit(0, 10, 10)*.03+r*.5, 3.)
velours(); laine(); satin(); bois('h79tek', 11, .17); bois('h79pin', 9, .15, 4); bois('h79noy', 8, .26, 2, .9); email(); laque(); chrome()

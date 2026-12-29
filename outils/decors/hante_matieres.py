# Les matières des meubles de l'appartement hanté : le velours côtelé, la laine, le satin, les bois, l'émail, le chrome ; carreaux qui se répètent, couleur claire (la teinte vient du meuble)
#   python hante_matieres.py <dossier matieres>
import sys, math, numpy as np; from PIL import Image, ImageFilter
OUT = sys.argv[1]; N = 512; R = np.random.default_rng(7); Y, X = np.mgrid[0:N, 0:N]/N; T = 2*math.pi
def bruit(n, fx, fy, g=R, p=1.):   # un bruit qui boucle ; fx, fy : les fréquences les plus hautes (étiré si différentes)
    F = np.fft.fft2(g.normal(size=(N, N))); u, v = np.abs(np.fft.fftfreq(N)*N), np.abs(np.fft.fftfreq(N)*N); w = np.exp(-(u[None]/fx)**2-(v[:, None]/fy)**2); q = np.real(np.fft.ifft2(F*w)); q -= q.mean(); return q/q.std()*p
def sortir(nom, c, h, rl):   # c : la couleur (N, N, 3) ; h : le relief
    Image.fromarray((np.clip(c, 0, 1)*255).astype('u1')).save(f'{OUT}/{nom}.webp', quality=88); gx = (np.roll(h, 1, 1)-np.roll(h, -1, 1))*rl; gy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*rl; n = np.stack([gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(f'{OUT}/{nom}_n.webp', quality=90)
g3 = lambda v, t=(1, 1, 1): np.stack([v*t[0], v*t[1], v*t[2]], -1)
def velours(): b = bruit(0, 5, 5); q = np.abs(np.sin(T/2*X*22)); h = q**.6*.9+bruit(0, 90, 60)*.05; sortir('h79vel', g3(.52+.36*q**.8+.008*b+bruit(0, 120, 40)*.025), h, 2.6)
def laine(): a = np.sin(T*X*44)*np.sin(T*Y*44); q = (np.sin(T*(X*22+Y*22)) > 0)*1.; h = np.where(q > 0, np.abs(np.sin(T*X*44)), np.abs(np.sin(T*Y*44)))+bruit(0, 150, 150)*.10; sortir('h79tis', g3(.66+.18*h+.006*bruit(0, 6, 6)+bruit(0, 200, 200)*.035), h, 1.7)
def satin(): h = bruit(0, 7, 5)*.10+bruit(0, 150, 9)*.012; sortir('h79sat', g3(.88+.012*bruit(0, 5, 5)+.018*bruit(0, 200, 12)), h, 3.)
def bois(nom, n, cont, noeuds=0, ronce=0):   # le fil court le long de X ; les veines en flammes
    w = bruit(0, 1.8, 4)*.034+bruit(0, 5, 14)*.010; a = Y+w*(1+ronce); d = np.zeros((N, N))
    for k in range(noeuds):
        x0, y0 = R.random(2); dx = (X-x0+.5) % 1-.5; dy = (Y-y0+.5) % 1-.5; r = np.hypot(dx*.55, dy); a = a+.055*np.sign(dy)*np.exp(-(r/.055)**2); d = np.maximum(d, np.exp(-(r/.013)**2))
    v = .5+.5*np.sin(T*a*n); v2 = .5+.5*np.sin(T*(a*n*3+.3)); f = bruit(0, 6, 190); g = np.clip(bruit(0, 14, 230)-1.35, 0, 1); q = .80+cont*(.55*(v**2.2-.4)+.20*(v2-.5)+.14*f)-.30*g-.55*d+.05*bruit(0, 3, 3)
    sortir(nom, np.stack([q, q*(.99-.05*(1-v)), q*(.98-.09*(1-v))], -1), -.35*g+.12*f*.35+.05*v, 1.1)
def email(): h = bruit(0, 26, 26)*.012; e = np.clip(bruit(0, 40, 40)-3.0, 0, 1); sortir('h79ema', g3(.95+.012*bruit(0, 4, 4)-.5*e, (1, .985, .95)), h, 6.)
def laque(): sortir('h79laq', g3(.93+.010*bruit(0, 4, 4)+.006*bruit(0, 60, 60)), bruit(0, 12, 8)*.05, .8)
def chrome(): r = np.clip(bruit(0, 30, 30)-2.3, 0, 1); sortir('h79chr', np.stack([.93-.35*r, .93-.55*r, .95-.75*r], -1), bruit(0, 10, 10)*.03+r*.5, 3.)
velours(); laine(); satin(); bois('h79tek', 11, .17); bois('h79pin', 9, .15, 4); bois('h79noy', 8, .26, 2, .9); email(); laque(); chrome()
def lin():   # l'étoffe des rideaux, des draps : une trame fine, ses fils plus gros par endroits
    a = np.abs(np.sin(T/2*X*128))**.7; b = np.abs(np.sin(T/2*Y*128))**.7; q = np.sin(T*X*64)*np.sin(T*Y*64) > 0; f = bruit(0, 5, 160)*.5+bruit(0, 160, 5)*.5; h = np.where(q, a, b)+.25*f; sortir('h79lin', g3(.80+.10*np.where(q, a, b)+.030*f), h, 1.0)
def miroir():   # la glace, le verre : lisse ; quelques piqûres
    p = np.clip(bruit(0, 34, 34)-3.1, 0, 1); sortir('h79mir', g3(.96-.5*p+.008*bruit(0, 3, 3)), np.zeros((N, N)), 1.)
lin(); miroir()
def gravier():   # le bas des murs de l'escalier : des cailloux noirs et gris pris dans le ciment, serrés, luisants
    g = np.random.default_rng(79); n = 46; P = (np.stack(np.meshgrid(np.arange(n), np.arange(n)), -1).reshape(-1, 2)+g.uniform(.10, .90, (n*n, 2)))/n; m = len(P); el = g.uniform(.72, 1., m); an = g.uniform(0, math.pi, m); ta = g.uniform(.80, 1.18, m)
    d1 = np.full((N, N), 9.); d2 = d1.copy(); q = np.zeros((N, N), int); w = bruit(0, 40, 40)*.0010; X1, Y1 = X+w, Y+bruit(0, 40, 40)*.0010
    for k in range(m):
        dx = (X1-P[k, 0]+.5) % 1-.5; dy = (Y1-P[k, 1]+.5) % 1-.5; c, s = math.cos(an[k]), math.sin(an[k]); d = np.hypot((dx*c+dy*s)*el[k], (dy*c-dx*s)/el[k])*n/ta[k]; pr = d < d1; d2 = np.where(pr, d1, np.minimum(d2, d)); q = np.where(pr, k, q); d1 = np.where(pr, d, d1)
    b = np.clip((d2-d1-.05)/.34, 0, 1)*np.clip((.74-d1)/.16, 0, 1); b = b*b*(3-2*b); r = np.clip(1-(d1/.72)**2, 0, 1)**.5; h = b*(.35+.65*r); T_ = np.array([(.10, .10, .105), (.15, .15, .155), (.21, .21, .21), (.30, .30, .295), (.41, .405, .39), (.55, .54, .515), (.25, .235, .21)]); C = (T_[g.choice(7, m, p=(.22, .20, .17, .15, .12, .07, .07))]*g.uniform(.86, 1.14, (m, 1)))[q]
    C = C*(1+.10*bruit(0, 90, 90)+.05*bruit(0, 14, 14))[..., None]; ci = g3(.30+.035*bruit(0, 120, 120), (1, .97, .90)); o = np.clip(b*2.2, 0, 1)[..., None]; sortir('h79gra', ci*(1-o)+C*o, h+bruit(0, 130, 130)*.015, 3.4)
gravier()
def cuir():   # le cuir noir du canapé : le grain fin en petites cellules, les plis d'usage, un peu patiné
    g = np.random.default_rng(12); n = 40; P = (np.stack(np.meshgrid(np.arange(n), np.arange(n)), -1).reshape(-1, 2)+g.uniform(.12, .88, (n*n, 2)))/n; d1 = np.full((N, N), 9.); d2 = d1.copy(); w = bruit(0, 60, 60, g)*.0016; X1, Y1 = X+w, Y+bruit(0, 60, 60, g)*.0016
    for k in range(len(P)): dx = (X1-P[k, 0]+.5) % 1-.5; dy = (Y1-P[k, 1]+.5) % 1-.5; d = np.hypot(dx, dy)*n; d2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d)
    b = np.clip((d2-d1)/.30, 0, 1)**.7; q = np.abs(bruit(0, 9, 5, g)); p = np.clip(1-q*9, 0, 1); us = np.clip(bruit(0, 6, 6, g)*.5, 0, 1); sortir('h79cuir', g3(.80+.10*b-.16*p+.10*us+.02*bruit(0, 160, 160, g), (1, .985, .96)), b*.30-p*.40, 1.1)
cuir()
def cuir_pourri():   # le même cuir, quarante ans plus tard : craquelé jusqu'à la toile, moisi, taché ; ici les vraies teintes (le meuble est blanc)
    g = np.random.default_rng(31); L = lambda t: (lambda q: q*q*(3-2*q))(np.clip(t, 0, 1))
    def cel(n, s, w):   # la distance au bord des cellules
        q = np.random.default_rng(s); P = (np.stack(np.meshgrid(np.arange(n), np.arange(n)), -1).reshape(-1, 2)+q.uniform(.08, .92, (n*n, 2)))/n; d1 = np.full((N, N), 9.); d2 = d1.copy(); X1, Y1 = X+bruit(0, 18, 18, q)*w, Y+bruit(0, 18, 18, q)*w
        for p in P: dx = (X1-p[0]+.5) % 1-.5; dy = (Y1-p[1]+.5) % 1-.5; d = np.hypot(dx, dy)*n; d2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d)
        return d2-d1
    gr = np.clip(cel(44, 1, .0016)/.30, 0, 1)**.7; us = L((bruit(0, 4, 4, g)-.15)/1.1); k1 = 1-L(cel(13, 2, .006)/(.03+.16*us)); k2 = 1-L(cel(30, 3, .003)/(.02+.20*us)); cr = np.clip(k1*L(us*1.6)+k2*L(us*1.5-.35), 0, 1)
    ec = L((bruit(0, 14, 14, g)*.45+us*2.2-2.15)/.35); nu = np.clip(cr*.85+ec, 0, 1)   # les écailles tombées : on voit la croûte fauve
    c = g3(.135+.045*gr+.05*us+.012*bruit(0, 120, 120, g), (1, .88, .76)); f = g3(.40+.07*bruit(0, 60, 60, g)-.12*k2, (1, .74, .50)); c = c*(1-nu[..., None])+f*nu[..., None]
    t = L((bruit(0, 3, 3, g)-.7)/.5); b = L(1-np.abs(t-.45)/.22)*.55; c = c*(1-.35*t[..., None])+np.array((.20, .13, .07))*(b*.55)[..., None]   # les auréoles
    m = bruit(0, 5, 5, g); s = bruit(0, 46, 46, g); mo = L((m-.55)/.9)*L((s+.55)/.9); po = L((m-.1)/.8)*L((s-1.35)/.4); mo = np.clip(mo*.80+po*.7, 0, .88)[..., None]; v = L((bruit(0, 9, 9, g)+.3)/1.2)[..., None]; q = (.36+.09*bruit(0, 90, 90, g))[..., None]*(np.array((.80, .92, .70))*(1-v)+np.array((1.12, 1.12, 1.0))*v); c = c*(1-mo)+q*mo
    sortir('h79cup', c, gr*.28-nu*.55+mo[..., 0]*.45+.10*s*mo[..., 0], 1.3)
cuir_pourri()
def tricot_raye():   # le pull du poupon : des mailles, quatre bandes (écru, rose, écru, bleu), sali
    g = np.random.default_rng(5); q = np.floor(((1-Y)*4) % 4).astype(int); C = np.array(((.86, .83, .76), (.80, .56, .57), (.86, .83, .76), (.55, .65, .74)))[q]; u = (X*14) % 1; v = (Y*24+np.abs(u-.5)*1.1) % 1; h = np.clip(1-(np.minimum(np.abs(u-.27), np.abs(u-.73))/.24)**2, 0, 1)*(.55+.45*np.sin(v*math.pi)); sa = np.clip(bruit(0, 4, 4, g)-.4, 0, 1)*.22; sortir('h79pul', C*(.70+.32*h)[..., None]*(1-sa[..., None]*np.array((.6, .9, 1.2))), h, 1.6)
tricot_raye()
def peluche_sale():   # la peluche orange : le poil couché en mèches, la crasse, l'usure jusqu'à la trame
    g = np.random.default_rng(17); L = lambda t: (lambda q: q*q*(3-2*q))(np.clip(t, 0, 1)); w = bruit(0, 6, 6, g)*.010; u = ((Y+w)*N).astype(int) % N; v = ((X+bruit(0, 5, 5, g)*.012)*N).astype(int) % N; p = bruit(0, 150, 26, g)[u, v]; q = bruit(0, 44, 12, g)[u, v]; f = .5+.20*p+.20*q
    c = np.array((.86, .40, .13))*(.62+.42*np.clip(f, 0, 1.3))[..., None]; cr = L((bruit(0, 5, 5, g)-.35)/1.6); c = c*(1-.60*cr[..., None]*np.array((.86, .92, .80)))+np.array((.045, .038, .026))*cr[..., None]; s2 = L((bruit(0, 13, 13, g)-1.25)/.6); c = c*(1-.34*s2[..., None]); us = L((bruit(0, 7, 7, g)-1.45)/.5)*(1-cr)*.8; tr = .5+.5*np.sin(T*X*110)*np.sin(T*Y*110); c = c*(1-us[..., None])+(np.array((.58, .43, .26))*(.7+.4*tr)[..., None])*us[..., None]
    sortir('h79plu', c, f*.9*(1-.8*us)-.3*s2, 1.5)
peluche_sale()
def mousse_():   # la vieille mousse des sièges : jaunie, pleine de petits trous, qui s'effrite
    g = np.random.default_rng(23); L = lambda t: (lambda q: q*q*(3-2*q))(np.clip(t, 0, 1)); a = bruit(0, 90, 90, g); b = bruit(0, 34, 34, g); d = bruit(0, 6, 6, g); tr = L((a-.9)/.7)*.6+L((b-1.2)/.5)*.8; h = .5+.18*b+.10*a-.5*np.clip(tr, 0, 1); sortir('h79mou', g3(.84+.05*a-.42*np.clip(tr, 0, 1)-.10*np.clip(d, 0, 2), (1, .97, .90)), h, 2.2)
mousse_()

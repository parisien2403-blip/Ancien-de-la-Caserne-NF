# Le grand récif et les fonds du voyage du Nautilus : quatre massifs couverts de coraux (corne de cerf, tables, cerveaux, gorgones, coraux mous, éponges, anémones, choux, bénitiers), des rochers, les algues géantes, une étoile, un oursin, un coquillage ; et le sable et la roche des fonds, peints
#   python recif.py <dossier du décor> <échantillons> <dossier des matières> [leger|compte|peau]     k : 0 roche, 1 corail dur, 2 corail mou, 3 éponge, 4 anémone, 5 gorgone, 6 algue, 7 bénitier (nacré), 8 petite bête ; J.r = l'ombre, J.g = la souplesse, J.b = la phase ; L.r = le bout clair
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from PIL import Image
MAT_ = sys.argv[3]; LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; rg = np.random.default_rng(12); X_ = {}   # X_[objet] : par pièce (début, fin des sommets) -> souplesse, phase, bout
def m_(n, c, k): mat(n, c, rough=.8, tex='rochemer' if k == 0 else None); MAT[n]['k'] = k
for i, c in enumerate(('#a89c86', '#8d7f74', '#8e6f7c', '#b27f94', '#7f8a62', '#6d6a5c')): m_('ro%d' % i, c, 0)
COU = dict(cerf=['#a884e8', '#5aa0e8', '#e8b85a', '#e88aa8'], table=['#c8a878', '#7ab8a0', '#b88ac8'], cerv=['#b8c060', '#d89a6a', '#7fb89a', '#c08ab0'], gorg=['#a02ad0', '#e02a3a', '#f0b020', '#e85a18'], mou=['#ff2a80', '#d02aff', '#ff5a30', '#ff8ac8'], tube=['#ffb020', '#4a80ff', '#ff5a70', '#b050f0'], anem=['#c8f0a0', '#ff9ad8', '#90e8ff'], chou=['#c89a70', '#88a0d0', '#a8c070'], tonn=['#a0584a', '#8a5a78'], beni=['#2a60e0', '#18b0a0', '#8a3ad0'])
KK = dict(cerf=1, table=1, cerv=1, gorg=5, mou=2, tube=3, anem=4, chou=1, tonn=3, beni=7)
for n, L_ in COU.items(): [m_('%s%d' % (n, i), c, KK[n]) for i, c in enumerate(L_)]
for n, c, k in (('tronc', '#f0d8dc', 2), ('coque', '#d8d2c0', 0), ('algue0', '#7a8a2a', 6), ('algue1', '#96a03a', 6), ('algue2', '#5a7030', 6), ('bulle', '#b8b04a', 6), ('etoile', '#e86a28', 8), ('etoile2', '#ffd08a', 8), ('oursin', '#2a1838', 8), ('coqu', '#f0d8bc', 7), ('coqu2', '#c8845a', 8)): m_(n, c, k)
def peau():
    g = np.random.default_rng(3); n = 1024
    def tu(f, ex=1.):   # un bruit qui se raccorde
        a = g.random((f, f)); a = np.pad(a, 3, mode='wrap'); k = n//f; b = np.array(Image.fromarray(a.astype('f4')).resize(((f+6)*k, (f+6)*k), 3))[3*k:3*k+n, 3*k:3*k+n]; return b if b.shape == (n, n) else np.array(Image.fromarray(b.astype('f4')).resize((n, n), 3))
    fb = lambda f: .5*tu(f)+.27*tu(f*2)+.15*tu(f*4)+.08*tu(min(512, f*8)); hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-k[..., None])+b*k[..., None]
    def sortir(nom, C, H, f): gx, gy = np.roll(H, 1, 1)-np.roll(H, -1, 1), np.roll(H, 1, 0)-np.roll(H, -1, 0); M = np.stack([gx*f, -gy*f, np.ones_like(H)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray((np.clip(C, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(f'{MAT_}/{nom}.webp', quality=86, method=6); Image.fromarray(((M*.5+.5)*255+.5).astype('u1')).save(f'{MAT_}/{nom}_n.webp', quality=84, method=6)
    y, x = np.mgrid[0:n, 0:n]/n; w = fb(4); w2 = fb(8); ph = (y*13+1.5*(w-.5)*2+.7*(w2-.5)*2)*1.; r = ph % 1; ri = np.where(r < .68, r/.68, (1-r)/.32); ri = ri*ri*(3-2*ri); ri *= .55+.45*np.clip((tu(8)-.3)*2, 0, 1)   # les rides du sable, dissymétriques
    gr = g.random((n, n)); gr = (gr+np.roll(gr, 1, 0)+np.roll(gr, 1, 1))/3; f3 = fb(32); C = np.ones((n, n, 3))*hx('#cdbd98'); C = mx(C, hx('#a08e6c'), (1-ri)*.55); C = mx(C, hx('#e6dcc0'), ri**3*.5); C = mx(C, hx('#8d8574'), np.clip((f3-.55)*3, 0, .5)); C *= (.80+.40*gr)[..., None]; H = ri*5.5+gr*.9+f3*1.5
    def pose(N, c0, r0, r1, forme):
        for _ in range(N):
            cx, cy, R = g.random()*n, g.random()*n, r0+(r1-r0)*g.random()**2.2; k = int(R*1.5+2); iy, ix = np.mgrid[-k:k+1, -k:k+1]; a = g.random()*6.28; u, v = ix*cos(a)+iy*sin(a), -ix*sin(a)+iy*cos(a); d, h = forme(u/R, v/R); q = np.clip((1-d)*R*.9, 0, 1); Y, X = (iy+int(cy)) % n, (ix+int(cx)) % n; co = hx(c0[g.integers(len(c0))])*(.8+.4*g.random()); om = np.clip(1.25-np.hypot(u/R+.25*cos(a)-.2, v/R-.3), 0, 1)*.0; C[Y, X] = mx(C[Y, X], co*(.62+.5*h[..., None]), q); H[Y, X] = H[Y, X]*(1-q)+q*(H[int(cy), int(cx)]+h*R*.42+1.)
    gal = lambda u, v: ((lambda d: (d, np.clip(1-d*d, 0, 1)**.5))(np.hypot(u, v*1.35))); coq = lambda u, v: ((lambda d, t: (d, np.clip(1-d*d, 0, 1)**.5*(.72+.28*np.cos(t*15))))(np.hypot(u*1.05, v+.25*np.abs(u)), np.arctan2(u, v+1.1)))
    pose(1500, ['#8c8272', '#b9ab90', '#6e675c', '#d8ccb4', '#a4907c'], 1.5, 5, gal); pose(120, ['#8a8070', '#5f5a52', '#a89a86'], 5, 13, gal); pose(170, ['#f2e6d2', '#e8b8a0', '#d8c8e0', '#f0d8a8'], 4, 13, coq); sortir('sable', C, H, .55)
    w = fb(4); f, f2, f3 = fb(8), fb(24), fb(64); H = 9*np.abs(w-.5)*2+7*f+4*f2+2.2*f3; C = np.ones((n, n, 3))*.62; C *= (.62+.75*f2)[..., None]*(.80+.4*f3)[..., None]; q = np.clip((fb(6)-.54)*9, 0, 1); C = mx(C, np.array([.80, .42, .55]), q*.42); q = np.clip((fb(6)-.56)*9, 0, 1); C = mx(C, np.array([.42, .55, .24]), q*.42)
    for _ in range(900): cx, cy, R = g.random()*n, g.random()*n, 2+9*g.random()**3; k = int(R*1.6+2); iy, ix = np.mgrid[-k:k+1, -k:k+1]; d = np.hypot(ix, iy)/R; q = np.clip((1-d)*2, 0, 1); Y, X = (iy+int(cy)) % n, (ix+int(cx)) % n; C[Y, X] *= (1-.62*q)[..., None]; H[Y, X] -= q*R*.55; b = np.exp(-((d-1.12)/.16)**2); C[Y, X] *= (1+.25*b)[..., None]
    for _ in range(420): cx, cy, R = g.random()*n, g.random()*n, 3+7*g.random()**2; k = int(R*1.5+2); iy, ix = np.mgrid[-k:k+1, -k:k+1]; d = np.hypot(ix, iy)/R; t = np.arctan2(iy, ix); h = np.clip(1-d*d, 0, 1)**.5*(.7+.3*np.cos(t*10)); q = np.clip((1-d)*3, 0, 1)*.8; Y, X = (iy+int(cy)) % n, (ix+int(cx)) % n; C[Y, X] = mx(C[Y, X], np.array([.86, .80, .70])*(.5+.6*h[..., None]), q); H[Y, X] += h*R*.5
    sortir('rochemer', C/ .80, H, .30)
if 'peau' in sys.argv: peau(); sys.exit()
# chaque pièce ajoute ses sommets avec ses poids : on double G.add
_addR = G.add; W0 = [None]
def add2(V, F, m, *a, **k):
    V = np.asarray(V, float); w = W0[0]; X_.setdefault(G.cur, []).append((V.copy(), None if w is None else np.array([w(p) for p in V]))); return _addR(V, F, m, *a, **k)
G.add = add2
class poids:   # with poids(f) : f(p) -> (souplesse, phase, bout)
    def __init__(s, f): s.f = f
    def __enter__(s): s.o = W0[0]; W0[0] = s.f
    def __exit__(s, *a): W0[0] = s.o
no = lambda v: v/(np.linalg.norm(v)+1e-9)
def base(n): n = no(A_(*n)); u = no(np.cross(n, (0, 1., 0) if abs(n[1]) < .8 else (1., 0, 0))); return u, np.cross(n, u), n
def cerf(o, n, s, m):   # la corne de cerf : des branches aux petites loges, le bout pâle
    u, v, n = base(n); o = A_(*o); ph = rg.random()
    def br(p, d, l, r, k):
        q = [p]; dd = d
        for i in range(3): dd = no(dd+.22*rg.normal(size=3)+.14*n); q.append(q[-1]+dd*l/3)
        with poids(lambda x: (0, ph, float(np.clip(np.linalg.norm(x-p)/l, 0, 1)) if k == 0 else 0)): tube([tuple(a) for a in q], [r, r*.9, r*.8, r*(.45 if k == 0 else .72)], m, N_(6, 4)); boule(*q[-1], r*(.5 if k == 0 else .74), m, (1, 1, 1), N_(6, 4), 3)
        if not LEG:
            for j in range(4): t = rg.random()*2.9; i = int(t); c = q[i]+(q[i+1]-q[i])*(t-i); e = no(np.cross(dd, rg.normal(size=3))+.5*dd); tube([tuple(c+e*r*.7), tuple(c+e*r*1.55)], [r*.36, r*.12], m, 3)
        if k > 0: [br(q[-1] if j < 2 else q[2], no(dd+.75*rg.normal(size=3)+.2*n), l*.80, r*.76, k-1) for j in range(2 if k > 1 or LEG else 3)]
    for i in range(N_(5, 3)): a = i*2.4; br(o, no(n+.75*(u*cos(a)+v*sin(a))), .40*s, .062*s, 2)
def table_(o, n, s, m):   # la table : un pied, un grand plateau hérissé de doigts
    o = A_(*o); u, v, n = base(A_(*n)*.35+A_(0, 0, 1)); h = .55*s; tube([tuple(o-n*.1), tuple(o+n*h*.6), tuple(o+n*h)], [.15*s, .10*s, .22*s], m, N_(9, 6)); f = lambda a: 1+.10*sin(a*3+o[0])+.06*sin(a*7+o[1])
    A = np.linspace(0, 2*pi, N_(37, 15)); P = [[tuple(o+n*(h+(.02+.07*r*r-t)*s)+(u*cos(a)+v*sin(a))*r*s*f(a)) for a in A] for r, t in ((.05, .10), (.5, .055), (.93, .035), (1, .0), (.95, -.03), (.5, -.03), (.02, -.03))]; nappe(P, m, vers='dehors', L=9)
    for i in range(N_(84, 34)):
        r = (rg.random())**.5*.97; a = i*2.39996; c = o+n*(h+.05*s+.07*r*r*s)+(u*cos(a)+v*sin(a))*r*s*f(a); d = no(n+.8*r*(u*cos(a)+v*sin(a))+.15*rg.normal(size=3)); l = (.07+.05*rg.random())*s
        with poids(lambda x: (0, 0, float(np.clip(np.linalg.norm(x-c)/l, 0, 1)))): tube([tuple(c), tuple(c+d*l*.6), tuple(c+d*l)], [.022*s, .019*s, .006*s], m, N_(4, 3))
def cerveau(o, n, s, m):   # le cerveau : des crêtes en méandres
    u, v, n = base(n); o = A_(*o); g1, g2 = N_(60, 22), N_(26, 11); s0 = rg.random()*20; P, H = [], []
    A, B = np.meshgrid(np.linspace(0, 2*pi, g1), np.linspace(.01, pi*.56, g2)); X = np.c_[(np.sin(B)*np.cos(A)).ravel(), (np.sin(B)*np.sin(A)).ravel(), np.cos(B).ravel()]; q = bruit(X*2.6+s0+30)*.65+bruit(X*5.4+s0+40)*.35; h = np.abs(np.sin(q*34))**.7; r = 1+.055*h+.07*(bruit(X*1.4+s0+50)-.5)
    V = [tuple(o+(u*x[0]+v*x[1]+n*x[2]*.72)*s*.62*k) for x, k in zip(X, r)]; ha = dict(zip([tuple(np.round(p, 5)) for p in V], h))
    with poids(lambda x: (0, 0, .8*ha.get(tuple(np.round(x, 5)), .5))): nappe(np.array(V).reshape(g2, g1, 3), m, vers='dehors', L=9)
def gorgone(o, n, s, m):   # l'éventail de mer : un réseau de branches dans un plan, qui se balance
    o = A_(*o); a = rg.random()*pi; u = A_(cos(a), sin(a), 0); w = no(A_(*n)*.4+A_(0, 0, 1)); q = np.cross(u, w); ph = rg.random(); H = 1.55*s
    def br(p, an, l, r, k):
        d = u*sin(an)+w*cos(an); e = p+d*l+q*.03*s*rg.normal()
        with poids(lambda x: (float(np.clip((x-o) @ w/H, 0, 1))**1.6*.9, ph, float(np.clip(1-k/6, 0, 1))*.8)): tube([tuple(p), tuple((p+e)/2+u*.02*s*rg.normal()), tuple(e)], [r, r*.9, r*.8], m, 3 if k < 3 else N_(5, 3))
        if k <= 0: return
        for j in ((-1, 1) if rg.random() < .93 else (-1, 0, 1)): br(e, an*.93+j*(.30+.22*rg.random()), l*(.80+.13*rg.random()), max(r*.76, .006*s), k-1)
    for a0 in (-.35, .0, .40): br(o, a0, .32*s, .040*s, N_(5, 4))
def mou(o, n, s, m):   # le corail mou : un tronc de porcelaine, des bouquets de polypes
    o = A_(*o); u, v, n = base(A_(*n)*.6+A_(0, 0, .7)); ph = rg.random(); H = 1.2*s; so = lambda x, t=0: (float(np.clip((x-o) @ n/H, 0, 1))**1.4*.7, ph, t)
    def bouquet(c, r):
        for i in range(N_(15, 9)):
            d = no(rg.normal(size=3)+.5*n); p = c+d*r*(.65+.4*rg.random())
            with poids(lambda x: so(x, .5+.5*float(np.clip((x-c) @ d/r, 0, 1)))): boule(*p, r*(.25+.14*rg.random()), m, (1, 1, 1), N_(5, 4), 3)
    with poids(so): tube([tuple(o-n*.05), tuple(o+n*.4*s), tuple(o+n*.85*s)], [.15*s, .11*s, .06*s], 'tronc', N_(9, 5)); bouquet(o+n*.92*s, .15*s)
    for i in range(N_(9, 6)):
        t = .28+.55*(i/8); a = i*2.4; e = no(n*.55+u*cos(a)+v*sin(a)); p = o+n*t*s; l = (.42-.25*t)*s*(.8+.4*rg.random()); q = p+e*l
        with poids(so): tube([tuple(p), tuple((p+q)/2+n*.03*s), tuple(q)], [.055*s, .042*s, .030*s], 'tronc', N_(6, 4))
        bouquet(q, .135*s); bouquet(p+e*l*.55+n*.08*s, .09*s)
def tubes_(o, n, s, m):   # les éponges en tuyaux d'orgue
    o = A_(*o); u, v, n = base(A_(*n)*.5+A_(0, 0, .8)); ph = rg.random()
    for i in range(N_(7, 5)):
        a = i*2.4; e = no(n+.32*(u*cos(a)+v*sin(a))*(i > 0)); l = (1.25-.11*i)*s*(.8+.4*rg.random()); r = (.105+.03*rg.random())*s; uu, vv, _ = base(e); p0 = o+(u*cos(a)+v*sin(a))*.13*s*(i > 0); A = np.linspace(0, 2*pi, N_(17, 8)); T = [(0, .75), (.3, .95), (.7, 1.02), (.96, 1.12), (1, 1.05), (.97, .84), (.75, .72), (.55, .5)]
        P = [[tuple(p0+e*l*t+(uu*cos(b)+vv*sin(b))*r*q*(1+.05*sin(b*5+t*9))+u*.04*s*sin(t*4+i)) for b in A] for t, q in T]
        with poids(lambda x: (.12*float(np.clip((x-o) @ n/s, 0, 1)), ph, float(np.clip(((x-p0) @ e/l-.7)*3, 0, .9)))): nappe(P, m, double=True, L=9)
def anemone(o, n, s, m):   # l'anémone : cent tentacules au bout renflé
    u, v, n = base(n); o = A_(*o); r0 = .34*s; nappe([[tuple(o+n*h*s+(u*cos(a)+v*sin(a))*r*s) for a in np.linspace(0, 2*pi, N_(19, 9))] for h, r in ((-.05, .28), (.10, .27), (.20, .36), (.215, .30), (.20, .02))], 'tronc', vers='dehors', L=9)
    for i in range(N_(84, 34)):
        a = i*2.39996; r = (i/N_(84, 34))**.5; c = o+n*.20*s+(u*cos(a)+v*sin(a))*r*r0; d = no(n*(1.15-.75*r)+(u*cos(a)+v*sin(a))*r*1.1+.12*rg.normal(size=3)); l = (.36+.14*rg.random())*s; Q = [c, c+d*l*.4, c+d*l*.75+n*.03*s, c+d*l+n*.08*s]; ph = rg.random()*.3+(.5+.5*sin(a))*.4
        with poids(lambda x: ((float(np.clip(np.linalg.norm(x-c)/l, 0, 1.1)))**1.3*.8, ph, float(np.clip(np.linalg.norm(x-c)/l, 0, 1))**2)): tube([tuple(q) for q in Q], [.026*s, .022*s, .020*s, .016*s], m, N_(4, 3)); boule(*Q[-1], .033*s, m, (1, 1, 1), N_(6, 4), N_(4, 3))
def chou(o, n, s, m):   # le corail chou : des feuilles minces qui s'enroulent
    u, v, n = base(A_(*n)*.6+A_(0, 0, .8)); o = A_(*o)
    for k in range(N_(6, 4)):
        A = np.linspace(-1.5, 1.5, N_(23, 10))+k*2.1; R = np.linspace(0, 1, N_(8, 4)); l = (.40+.11*k)*s; f = lambda a, r: tuple(o+(u*cos(a)+v*sin(a))*(.06*s+l*r*(1+.10*sin(a*9+k)*r))+n*(.08*s+(.50-.05*k)*s*r**1.4*(1+.12*sin(a*7+k*2))))
        with poids(lambda x: (0, 0, float(np.clip((np.linalg.norm(x-o)/(l*1.35)-.72)*3.4, 0, 1)))): nappe([[f(a, r) for a in A] for r in R], m, double=True, L=9)
def tonneau(o, n, s, m):   # l'éponge barrique, côtelée
    u, v, n = base(A_(*n)*.3+A_(0, 0, .9)); o = A_(*o); A = np.linspace(0, 2*pi, N_(57, 20))
    with poids(lambda x: (0, 0, float(np.clip(((x-o) @ n/s-.75)*3, 0, .7)))): nappe([[tuple(o+n*h*s+(u*cos(a)+v*sin(a))*r*s*(1+.075*sin(a*14)*(1 if j < 4 else .2)+.05*sin(a*3))) for a in A] for j, (h, r) in enumerate(((-.1, .34), (.3, .50), (.7, .56), (1.0, .47), (1.05, .42), (.95, .36), (.5, .30), (.35, .02)))], m, vers='dehors', L=9)
def benitier(o, n, s, m):   # le bénitier géant : la coquille en vagues, le manteau bleu
    u, v, n = base(A_(*n)*.5+A_(0, 0, .8)); o = A_(*o); T = np.linspace(-1, 1, N_(41, 17)); on = lambda t: .10*np.abs(np.sin(t*7.2))
    for sd in S2:
        nappe([[tuple(o+u*t*.55*s*(.35+.65*r)*(1-.1*r)+v*sd*(.03+(.26+on(t))*r**.8*(1-t*t)**.4)*s+n*(.46*r**1.5-.05+.10*(1-t*t)*r)*s) for t in T] for r in np.linspace(.02, 1, N_(9, 5))], 'coque', double=True, L=9)
        with poids(lambda x: (.10, .3, .3)): nappe([[tuple(o+u*t*.55*s*.96+v*sd*(.02+(.29+on(t))*r*(1-t*t)**.4)*s+n*(.40+.10*(1-t*t)+.05*sin(r*3)+.018*sin(t*40+r*6))*s) for t in T] for r in np.linspace(0, 1.02, N_(6, 4))], m, double=True, L=9)
FAB = dict(cerf=cerf, table=table_, cerv=cerveau, gorg=gorgone, mou=mou, tube=tubes_, anem=anemone, chou=chou, tonn=tonneau, beni=benitier)
S2 = (1, -1)
def massif(nom, seed, L_):   # la roche creusée de surplombs, puis la vie qui la recouvre
    global rg; rg = np.random.default_rng(seed); G.objet(nom); g = Glaise((-5.2, -4.6, -1.2), (5.2, 4.6, 4.6), N_(.115, .20)); BO = [(0, 0, .3, 3.6, 3.0, 1.9)]
    for i in range(9): a = i*2.4+seed; r = 1.2+1.9*rg.random(); BO.append((r*cos(a), r*sin(a), .2+1.6*rg.random()*(1-r/4.5), .8+.9*rg.random(), .8+.9*rg.random(), .7+1.1*rg.random()))
    for b in BO: g.ell(b[:3], b[3:], .5)
    for i in range(7): a = rg.random()*6.28; g.ell((3.0*cos(a), 2.6*sin(a), .4+1.5*rg.random()), (.7, .7, .35), .3, True)   # les creux
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij'); Q = np.c_[X.ravel(), Y.ravel(), Z.ravel()]; q = np.abs(g.D.ravel()) < .5; d = g.D.ravel(); d[q] += (.42*(bruit(Q[q]*.95+seed+20)-.5)+.24*(bruit(Q[q]*2.3+30)-.5)+.11*(bruit(Q[q]*5.+40)-.5)).astype('f4'); g.D = d.reshape(g.D.shape)
    V, F = g.peau(1); V, F = reduire(V, F, N_(8200, 3200)); k = V[:, 2] > -.75; F = F[k[F].any(1)]; n = np.zeros_like(V); fn = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); [np.add.at(n, F[:, i], fn) for i in range(3)]; n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-9
    c = V[F].mean(1); t = bruit(c*.9+seed+60)*.6+bruit(c*2.6+70)*.4; t2 = bruit(c*1.1+seed+90)*.6+bruit(c*3.+95)*.4; K = np.where(t > .60, 3, np.where(t < .36, 4, np.where(t2 > .60, 2, np.where(t2 < .40, 1, 0)))); K[c[:, 2] < .1] = 5
    for j in range(6):
        if (K == j).any(): G.add(V, F[K == j], 'ro%d' % j, L=2.2)
    haut = [i for i in range(len(V)) if V[i, 2] > .15 and n[i, 2] > -.25]; pris = []
    for i, (sp, s, zone) in enumerate(L_):   # zone : 0 partout, 1 en haut, 2 sur les flancs
        for _ in range(400):
            j = haut[rg.integers(len(haut))]; p, q = V[j], n[j]
            if (zone == 1 and (q[2] < .7 or p[2] < 1.2)) or (zone == 2 and (q[2] > .72 or q[2] < .05)): continue
            if all(np.linalg.norm(p-a) > (s+b)*.46 for a, b in pris): break
        pris.append((p, s)); FAB[sp](p-q*.06*s, q, s, '%s%d' % (sp, rg.integers(len(COU[sp]))))
Z = lambda T: [(a, b, c) for a, b, c in (q.split(':') for q in T.split()) for b, c in ((float(b), int(c)),)]
massif('massif0', 3, Z('table:1.7:1 cerf:1.5:1 cerv:1.6:0 gorg:1.5:2 gorg:1.1:2 mou:1.2:2 mou:.9:2 tube:1.0:0 anem:1.2:1 chou:1.2:0 cerf:1.0:0 cerv:.9:0 mou:.7:2 anem:.8:0 chou:.8:0 cerv:.7:0'))
massif('massif1', 5, Z('gorg:1.9:1 cerf:1.7:1 tonn:1.2:0 mou:1.3:2 mou:1.0:2 cerv:1.3:0 table:1.2:1 tube:1.3:1 beni:1.0:1 anem:1.0:0 chou:1.1:0 gorg:1.0:2 cerf:.9:0 mou:.8:0 cerv:.8:0 tube:.7:0'))
massif('massif2', 9, Z('cerf:2.0:1 table:1.5:1 table:1.0:0 cerv:1.8:0 mou:1.1:2 gorg:1.4:2 anem:1.3:1 beni:1.1:0 chou:1.4:0 tube:1.1:0 mou:.9:2 cerf:1.1:0 cerv:.9:0 anem:.9:0 gorg:1.0:0'))
massif('massif3', 14, Z('tonn:1.5:1 gorg:1.8:1 gorg:1.4:2 mou:1.4:2 mou:1.1:2 cerv:1.4:0 cerf:1.3:1 chou:1.3:0 tube:1.4:0 anem:1.1:1 table:1.1:0 cerv:.8:0 mou:.8:0 beni:.8:0'))
rg = np.random.default_rng(2)
for i in range(3):   # les rochers
    objet('roc%d' % i); g = Glaise((-1.5, -1.5, -1.1), (1.5, 1.5, 1.4), .06); g.ell((0, 0, 0), (1, .8, .62), .1); g.ell((.4-.3*i, .3, .2), (.6, .55, .5), .3); g.ell((-.5, -.2*i, .1), (.55, .6, .45), .3); X, Y, Z_ = np.meshgrid(*g.ax, indexing='ij'); Q = np.c_[X.ravel(), Y.ravel(), Z_.ravel()]; g.D = (g.D.ravel()+(.30*(bruit(Q*1.6+i*9+20)-.5)+.14*(bruit(Q*4.+30)-.5)+.06*(bruit(Q*9.+40)-.5)).astype('f4')).reshape(g.D.shape); V, F = g.peau(1); V, F = reduire(V, F, N_(1500, 320)); G.add(V, F, 'ro%d' % (0, 1, 5)[i], L=1.2)
objet('algue')   # le kelp : 14 m, un pied souple, de longues lames gaufrées, chacune son flotteur
sw = lambda x: (float(np.clip(x[2]/14, 0, 1))**1.2, 0., 0.); tg = lambda z: A_(.16*np.sin(z*.55), .13*np.sin(z*.43+1), z)
with poids(sw):
    for q in (0, 1): tube([tuple(tg(z)+(A_(.09*np.sin(z*1.3), .09*np.cos(z*1.3), 0) if q else 0)) for z in np.linspace(0, 13.8-2*q, N_(32, 12))], [.045]*N_(32, 12), 'algue2', N_(5, 3))
for i in range(N_(46, 20)):
    z0 = .9+12.9*(i+.5)/N_(46, 20); a = i*2.4; e = A_(cos(a), sin(a), 0); t_ = np.cross(e, (0, 0, 1)); p = tg(z0); l = 1.7+.9*rg.random(); w = .25+.09*rg.random(); k0 = float(np.clip(z0/14, 0, 1))**1.2; ph = rg.random(); R = np.linspace(0, 1, N_(12, 5)); W_ = np.linspace(-1, 1, N_(5, 3))
    with poids(lambda x: (k0+.10*float(np.linalg.norm(x-p)), 0, 0)): boule(*(p+e*.10+A_(0, 0, .03)), .055, 'bulle', (1, 1, 1.5), N_(7, 4), N_(5, 3))
    with poids(lambda x: (k0+.16*float(np.linalg.norm(x-p)/l), ph*.0, float(np.clip(np.linalg.norm(x-p)/l, 0, 1))*.7)): nappe([[tuple(p+e*(.12+l*r*.86)+A_(0, 0, .10+.42*l*sin(r*2.0)-.25*l*r*r)+t_*q*w*sin(pi*min(1, r*.93+.07))**.6+A_(0, 0, .035*abs(q)*sin(r*30+q*2+i))) for q in W_] for r in R], 'algue%d' % (i % 2), double=True, L=9)
objet('etoile')
for k in range(5):
    a = k*2*pi/5; e, t_ = A_(cos(a), sin(a), 0), A_(-sin(a), cos(a), 0); R = np.linspace(0, 1, N_(12, 6)); nappe([[tuple(e*r*.30+t_*q*.075*(1-r)**.8+A_(0, 0, .055*(1-r*.7)*(1-q*q)**.5)) for q in np.linspace(-1, 1, N_(9, 5))] for r in R], 'etoile', vers=(0, 0, 1), L=9)
    for r in np.linspace(.05, .92, N_(11, 4)): [boule(*(e*r*.30+t_*q*.05*(1-r)**.8+A_(0, 0, .056*(1-r*.7)*(1-.4*q*q))), .0085*(1.2-r*.6), 'etoile2', (1, 1, 1), 5, 3) for q in (-1, 0, 1)]
objet('oursin'); boule(0, 0, .09, .11, 'oursin', (1, 1, .8), N_(14, 8), N_(9, 5))
for i in range(N_(120, 40)): zz = 1-1.6*(i+.5)/N_(120, 40); a = i*2.39996; q = (1-zz*zz)**.5; d = A_(q*cos(a), q*sin(a), zz*.9+.05); tube([tuple(A_(0, 0, .09)+d*.09), tuple(A_(0, 0, .09)+d*(.27+.10*rg.random()))], [.008, .0015], 'oursin', 3)
objet('coquille'); T = np.linspace(0, 1, N_(70, 26)); A = np.linspace(0, 2*pi, N_(13, 7))   # une spire
nappe([[(lambda th, R, r: tuple(A_((R+r*cos(b))*cos(th), (R+r*cos(b))*sin(th), .05+.34*t+r*sin(b)-.02)))(t*7.2*pi, .115*(1-t)**1.1, .075*(1-t)**1.1*(1+.10*sin(t*160))+.002) for b in A] for t in T], 'coqu', vers='dehors', L=9)
if __name__ == '__main__':
    from mathutils.kdtree import KDTree
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv:
        NM = list(MAT); [print(n, sorted({NM[k] if not isinstance(k, str) else k: int((D0[n]['M'] == k).sum()) for k in np.unique(D0[n]['M'])}.items(), key=lambda q: -q[1])[:9]) for n in NOMS[:4]]; sys.exit()
    PO = {}
    for n in NOMS:
        P = np.concatenate([p for p, w in X_[n]]); W = np.concatenate([np.zeros((len(p), 3)) if w is None else np.array(w, float) for p, w in X_[n]]); k = KDTree(len(P)); [k.insert(p, i) for i, p in enumerate(P)]; k.balance(); PO[n] = W[[k.find(v)[1] for v in D0[n]['V']]]
    for n in NOMS:
        if n in ('algue', 'etoile', 'oursin', 'coquille'): z = D0[n]['V'][:, 2]; D0[n]['J'] = np.ones((len(z), 3)) if n == 'algue' else np.repeat(np.clip(.35+z*5, 0, 1)[:, None], 3, 1); D0[n]['L'] = np.zeros((len(z), 3)); continue
        scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.12).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
    for n in NOMS: D = D0[n]; J = D['J'][:, 0]; D['J'] = np.c_[J, PO[n][:, 0], PO[n][:, 1]]; D['L'] = np.c_[PO[n][:, 2], J*0, J*0]
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/recif{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

# Les bords de Seine : le pont de pierre d'après le Pont-Neuf (mascarons, demi-lunes, bancs), les murs de quai, le parapet, la bordure du bas-port, l'escalier, l'amarrage ; deux finesses
#   python quais.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'eau, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
PI_ = dict(tex='taille', ech=1.6)
for n, c, k in (('m0', '#d8cdb6', PI_), ('m1', '#cbbfa6', PI_), ('m2', '#e0d6c1', PI_), ('m3', '#beb299', PI_), ('joint', '#8d826d', {}), ('vase', '#97927a', PI_), ('vase2', '#716f58', PI_), ('granit', '#a9a59b', PI_), ('granit2', '#98958d', PI_), ('voute', '#cfc3aa', dict(tex='assise', ech=P)), ('fer', '#2b2a28', {}), ('rouil', '#74492c', {}), ('lierre', '#3f6a2c', {}), ('lierre2', '#5b8438', {}), ('marche', '#cfc6b2', PI_)): mat(n, c, **k)
N = lambda n: n+('_l' if LOIN else '')
F_ = lambda a, b: a if not LOIN and not MOB else b
tb = lambda P_, r, m, k=6: tube(P_, r, m, k if not LOIN else 3, L=9)
def bxl(x0, x1, y0, y1, z0, z1, m, b=.02): (G.add([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [np.array([[0, 4, 5, 1], [4, 6, 7, 5], [2, 0, 1, 3], [1, 5, 7, 3], [0, 2, 6, 4], [2, 3, 7, 6]])], m, L=9, ang=20, dehors=True) if LOIN else _bx(x0, x1, y0, y1, z0, z1, m, b))
def bloc_(x0, x1, z0, z1, m, s=.045, b=.030, dy=lambda z: 0):   # un bloc à bossage : la face, ses quatre biseaux
    V = [(x0, -dy(z0), z0), (x1, -dy(z0), z0), (x1, -dy(z1), z1), (x0, -dy(z1), z1), (x0+b, -s-dy(z0), z0+b), (x1-b, -s-dy(z0), z0+b), (x1-b, -s-dy(z1), z1-b), (x0+b, -s-dy(z1), z1-b)]; G.add(V, [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], m, L=9, ang=25)
# ---------- les mascarons : cinq visages de satyres, de vieillards et de faunes, différents, comme au Pont-Neuf
TETES = {}
def tete(k):
    k %= 5; cle = (k, MOB)
    if cle in TETES: return TETES[cle]
    from glaise import Glaise, reduire
    g = Glaise((-1.25, -1.35, -1.75), (1.25, .35, 1.45), .046 if not MOB else .07); E, M = g.ell, g.meche
    E((0, 0, .10), (.66, .62, .84), .1); E((0, -.30, -.42), (.46, .36, .40), .14); M([(0, -.62, .30), (0, -.78, .06), (0, -.90, -.10)], [.10, .12, .15], .06); E((0, -.62, .52), (.42, .16, .18), .12); [E((s*.12, -.80, -.12), (.09, .10, .07), .05) for s in S2]
    bouche = (k in (0, 3, 4)); 
    if bouche: E((0, -.68, -.42), (.22, .20, .13 if k != 4 else .17), .05, True); M([(-.26, -.60, -.38), (0, -.72, -.27), (.26, -.60, -.38)], [.05, .075, .05], .04); M([(-.20, -.58, -.50), (0, -.68, -.60), (.20, -.58, -.50)], [.05, .08, .05], .04)
    else: M([(-.24, -.62, -.40), (0, -.70, -.35), (.24, -.62, -.40)], [.045, .07, .045], .04); M([(-.20, -.60, -.50), (0, -.69, -.50), (.20, -.60, -.50)], [.045, .075, .045], .04)
    for s in S2:
        E((s*.27, -.60, .20), (.17, .13, .10), .06, True); E((s*.27, -.54, .19), (.115, .10, .085), .02); M([(s*.08, -.70, .32+.05*(k == 1)), (s*.28, -.72, .42), (s*.52, -.50, .30-.08*(k == 2))], [.075, .10, .06], .05); E((s*.40, -.48, -.10), (.20, .20, .17), .10); E((s*.68, -.04, .08), (.09, .16, .22), .05)
        if k in (0, 3): M([(s*.34, -.26, .82), (s*.55, -.42, 1.06), (s*.86, -.36, 1.10), (s*1.00, -.18, .86)], [.17, .15, .11, .05], .05)   # les cornes
        if k in (0, 1, 3): [M([(s*(.08+.15*q), -.52+.10*q, -.62+.06*q), (s*(.12+.20*q), -.58+.12*q, -.98+.10*q), (s*(.04+.24*q), -.44+.10*q, -1.38+.20*q)], [.12, .13, .04], .05) for q in range(4)]; M([(s*.05, -.76, -.28), (s*.24, -.70, -.38), (s*.42, -.52, -.62)], [.07, .08, .04], .04)
        for q in range(6):   # les cheveux, ou les feuilles
            a = .10+q*.36
            if k in (2, 4): M([(s*.55*math.sin(a), -.34+.05*q, .62*math.cos(a)+.26), (s*.84*math.sin(a+.06), -.44+.08*q, .92*math.cos(a)+.24), (s*1.10*math.sin(a+.10), -.24+.05*q, 1.12*math.cos(a)+.22)], [.15, .18, .05], .035, plat=(1, .55))
            else: M([(s*.50*math.sin(a), -.38+.05*q, .62*math.cos(a)+.26), (s*.78*math.sin(a+.20), -.36+.07*q, .80*math.cos(a)+.20), (s*.90*math.sin(a+.44), -.16+.04*q, .82*math.cos(a+.1)+.06)], [.13, .15, .05], .05)
    TETES[cle] = reduire(*g.peau(2), 1100 if not MOB else 340); return TETES[cle]
def mascaron(x, y, z, r, k):
    if LOIN: boule(x, y-r*.35, z, r*.85, 'm2', (1, .9, 1.25), 6, 4); return
    V, F = tete(k)
    with G.at(x, y, z, sc=r): G.add(V, [F], 'm2', L=99, ang=70)
# ---------- le pont
ARCS = [(12.7, 4.3, -5.0, 3.6), (0, 7, -5.2, 4.3), (-12.7, 4.3, -5.0, 3.6)]; BAS = [(20.28, 2.28, -2.7, 1.15), (-20.28, 2.28, -2.7, 1.15)]; ZT = -.62; FD = -7.0
def demi(cx, prof, m, a0=0, a1=pi, n=None, cy=0):   # un demi-tour, côté eau
    T = np.linspace(a0, a1, n or F_(17, 11) if not LOIN else 7); nappe([[(cx+r*math.cos(t), cy-r*math.sin(t), z) for t in T] for r, z in prof], m, vers='dehors', L=1.2)
def pont():
    G.objet(N('pont')); PF = 9.02; uvn = lambda A: np.array(A, float).reshape(-1, 2)
    for i, (c, r, s0, rv) in enumerate(ARCS+BAS):
        T = np.linspace(0, pi, F_(25, 17) if not LOIN else 11); bas = FD if i < 3 else -5.45; ARC = [(c+r*math.cos(t), s0+rv*math.sin(t)) for t in T]
        nappe([[(x, 0, z+(ZT-z)*q) for x, z in ARC] for q in np.linspace(0, 1, 4 if not LOIN else 2)], 'voute', vers=(0, -1, 0), L=9)
        C_ = [(c+r, bas), (c+r, (bas+s0)/2)]+ARC+[(c-r, (bas+s0)/2), (c-r, bas)]; l = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(C_, C_[1:])])]; Y = np.linspace(0, PF, F_(9, 6) if not LOIN else 2); nappe([[(x, y, z) for x, z in C_] for y in Y], 'voute', uv=uvn([[(y, e) for e in l] for y in Y]), L=9)   # la voûte
        nv = (27 if i == 1 else 17) if i < 3 else 11; ep = .82 if i < 3 else .55   # les claveaux
        if LOIN: nv = 9
        for k in range(nv):
            a, b = pi*k/nv, pi*(k+1)/nv; clef = k == nv//2; e_ = ep*(1.28 if clef else (1.0 if k % 2 else .80)); s = .20 if clef else .075; d = .012*pi/r
            f = lambda t, h: (lambda n_: (c+r*math.cos(t)+n_[0]*h, s0+rv*math.sin(t)+n_[1]*h))((lambda u, v: (u/math.hypot(u, v), v/math.hypot(u, v)))(math.cos(t)/r, math.sin(t)/rv)); Q = [f(a+d, -.01), f(b-d, -.01), f(b-d, e_), f(a+d, e_)]; bi = .03; cx, cz = np.mean(Q, 0); q2 = [(x+(cx-x)*bi*2, z+(cz-z)*bi*2) for x, z in Q]
            G.add([(x, 0, z) for x, z in Q]+[(x, -s+.02, z) for x, z in Q]+[(x, -s, z) for x, z in q2], [np.array([[8, 9, 10, 11]]+[[p, (p+1) % 4, 4+(p+1) % 4, 4+p] for p in range(4)]+[[4+p, 4+(p+1) % 4, 8+(p+1) % 4, 8+p] for p in range(4)])], ('m0', 'm2', 'm1')[k % 3], L=9, ang=25, dehors=True)
            if clef and i < 3: mascaron(c, -s-.06, s0+rv+.30, .36 if i != 1 else .42, i+3)
        if i < 3 and not LOIN: [bxl(*sorted((c+e*(r+.02), c+e*(r-.16 if False else r+.55))), -.12, 0, s0-.16, s0+.02, 'm2') for e in S2]   # l'imposte
    for a, b, z in ((7, 8.4, FD), (-8.4, -7, FD), (17, 18, FD), (-18, -17, FD), (22.56, 25.6, -5.45), (-25.6, -22.56, -5.45)): nappe([[(x, 0, q) for x in (a, b)] for q in np.linspace(z, ZT, 5 if not LOIN else 2)], 'voute', vers=(0, -1, 0), L=9)
    for s in S2: nappe([[(s*18, y, z) for y in (0, PF)] for z in (FD, -5.4)], 'vase', L=9)
    # la corniche et ses consoles, un mascaron sur chacune
    bande(-25.6, 25.6, [(0, -.66), (.05, -.64), (.05, -.58), (.10, -.54), (.12, -.40), (.34, -.26), (.36, -.12), (.44, -.10), (.46, -.02), (.42, .02), (0, .02)] if not LOIN else [(0, -.66), (.12, -.4), (.4, -.2), (.46, 0), (0, .02)], 'm2')
    X = [x for x in np.arange(-24.8, 24.9, 1.55) if min(abs(x-7.7), abs(x+7.7)) > 2.1]
    for i, x in enumerate(X):
        if LOIN: bxl(x-.13, x+.13, -.32, 0, -1.02, -.30, 'm1'); continue
        T = np.linspace(0, 1, F_(8, 5)); S = [(.36*(1-t)**.8+.06+.03*math.sin(t*6), -.30-.62*t) for t in T]
        nappe([[(x+q*.15, -a, z) for q in (-1, -.5, .5, 1)] for a, z in S], 'm1', vers=(0, -1, -.2), L=9)
        for s in S2: G.add([(x+s*.15, .0, -.30)]+[(x+s*.15, -a, z) for a, z in S]+[(x+s*.15, 0, -.92)], [np.arange(len(S)+2)[None] if s < 0 else np.arange(len(S)+2)[::-1][None]], 'm1', L=9)
        mascaron(x, -.20, -.80, .235, i*3+i//5)
    # les demi-lunes, montées sur les avant-becs : la pile, l'encorbellement, le parapet arrondi, le banc
    for c in (7.7, -7.7):
        demi(c, [(1.12, FD), (1.12, -5.85), (1.02, -5.70), (.92, -5.66), (.90, -3.1), (.98, -3.04), (1.0, -2.92), (.94, -2.84), (.98, -2.45), (1.16, -2.05), (1.24, -1.98), (1.24, -1.80), (1.44, -1.30), (1.52, -1.24), (1.52, -1.06), (1.72, -.66), (1.80, -.54), (1.80, -.36), (1.92, -.16), (1.95, -.04), (1.88, .02), (1.72, .02)] if not LOIN else [(1.1, FD), (.95, -5.6), (.95, -2.6), (1.72, -.6), (1.92, -.1), (1.72, .02)], 'm0')
        LOIN or [demi(c, [(.905+.0, z), (.945, z+.02), (.945, z+.50), (.905, z+.53)], ('m1', 'm2', 'm3')[j % 3]) for j, z in enumerate(np.arange(-5.6, -3.2, .58))]
        LOIN or [mascaron(c+1.50*math.cos(a), -1.50*math.sin(a), -.92, .22, int(a*7)) for a in ()]
        demi(c, [(1.72, .02), (1.72, .90), (1.80, .92), (1.82, 1.00), (1.74, 1.06), (1.36, 1.06), (1.30, 1.00), (1.32, .92), (1.38, .90), (1.38, .46), (.98, .46), (.96, .42), (1.0, .38), (1.02, .06)] if not LOIN else [(1.72, .02), (1.72, .92), (1.80, 1.06), (1.32, 1.06), (1.38, .46), (.98, .46), (1.0, .06)], 'm0'); G.add([(c+1.4*math.cos(t), -1.4*math.sin(t), .055) for t in np.linspace(0, pi, 13)]+[(c-1.4, .45, .055), (c+1.4, .45, .055)], [np.arange(15)[None]], 'granit', L=9)
        for a in (pi/2,): bxl(c-.26, c+.26, -1.86, -1.26, 1.02, 1.20, 'm2')
        for s in S2: bxl(*sorted((c+s*1.38, c+s*1.78)), -.10, .42, .0, 1.12, 'm2', .03)
    # le parapet plein, ses dalles de couronnement
    for a, b in ((-25.6, -9.45), (-5.95, 5.95), (9.45, 25.6)):
        n = max(1, round((b-a)/1.9)) if not LOIN else 1; p = (b-a)/n
        nappe([[(x, y, z) for x in (a, b)] for y, z in ((-.02, .02), (-.02, .92))], 'm0', vers=(0, -1, 0), L=2); nappe([[(x, .38, z) for x in (a, b)] for z in (.02, .92)], 'm0', vers=(0, 1, 0), L=2)
        for i in range(n):
            x0, x1 = a+i*p+.008, a+(i+1)*p-.008; m = ('m0', 'm2', 'm1')[(i*2+int(a)) % 3]
            if not LOIN: bloc_(x0, x1, .10, .90, m, .025, .02, dy=lambda z: .02)
            Pf = [(-.08, .92), (-.10, .96), (-.09, 1.02), (.0, 1.08), (.18, 1.10), (.36, 1.08), (.45, 1.02), (.46, .96), (.44, .92)] if not LOIN else [(-.1, .92), (-.08, 1.05), (.44, 1.05), (.46, .92)]; nappe([[(x, y, z) for x in (x0, x1)] for y, z in Pf], m, vers=(0, 0, 1), L=9); [G.add([(x, y, z) for y, z in Pf], [np.arange(len(Pf))[None]], 'joint', L=9) for x in (x0, x1)]
    [bxl(s*25.3-.36, s*25.3+.36, -.14, .50, 0, 1.30, 'm2', .04) for s in S2]
    if not LOIN: [(tb([(x+.16*math.cos(t), -.10, -4.6+.16*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .025, 'fer'), boule(x, -.06, -4.42, .07, 'fer', (1, .8, 1), 7, 5)) for x in (7.7+1.9*0, ) if False]
# ---------- les murs de quai : 4 m × 5,4 m ; trois variantes
def lierre(cx, z0, h, w, n, q):
    for i in range(n):
        t = q.random(); x = cx+q.normal()*w*(.35+.65*t); z = z0-h*t**.8; a = q.uniform(-.8, .8); feuille((x, -.08-q.random()*.06, z), (math.sin(a), -.35, -math.cos(a)*.8), q.uniform(.12, .22), q.uniform(.10, .17), 'lierre' if i % 3 else 'lierre2')
def murs():
    for v in range(3):
        G.objet(N(f'q_mur{v}')); q = np.random.default_rng(40+v); H = 5.0; dy = lambda z: .14*(1-z/5.4)
        nappe([[(x, -dy(z), z) for x in (-2, 2)] for z in (-1.0, 0, 5.1)], 'joint' if not LOIN else 'voute', vers=(0, -1, 0), L=9)
        if not LOIN:
            Z = np.r_[0, .66, 1.26, 1.82, 2.36, 2.88, 3.38, 3.86, 4.32, 4.70]
            for j, (z0, z1) in enumerate(zip(Z, Z[1:])):
                X_ = [-2.0]+([-1.0, 0.0, 1.0] if j % 2 else [-1.5, -.5, .5, 1.5])+[2.0]
                for i, (x0, x1) in enumerate(zip(X_, X_[1:])): bloc_(x0+.008, x1-.008, z0+.008, z1-.008, 'vase' if j == 0 and q.random() < .6 else ('m0', 'm1', 'm2', 'm3', 'm0')[q.integers(0, 5)], .05 if j else .09, .035, dy)
        bande(-2, 2, [(.02, 4.70), (.14, 4.74), (.22, 4.84), (.24, 4.95), (.21, 5.06), (.10, 5.13), (.10, 5.18), (.16, 5.20), (.16, 5.40), (-1.0, 5.41)] if not LOIN else [(.02, 4.7), (.24, 4.95), (.10, 5.15), (.16, 5.40), (-1.0, 5.41)], 'm2', bouts=False)
        if LOIN: v == 2 and (lierre(-.3, 5.15, 2.6, .55, 34, q), lierre(.7, 5.2, 1.4, .30, 14, q)); continue   # (de vraies feuilles, même de loin : deux boules faisaient deux losanges verts)
        if v == 1:   # la gargouille d'évacuation, sa coulure, l'anneau
            bxl(-.24, .24, -.50, -.05, 1.90, 2.22, 'granit', .03); bx(-.13, .13, -.52, -.45, 2.06, 2.20, 'joint'); [nappe([[(x0+.02*math.sin(z*5+x0*30)+u*w*(.35+.65*math.sin(pi*min(1, (1.90-z)/(1.90-zb)*.92+.06))), -.058-dy(z)-.008*(u == 0), z) for u in (-1, 0, 1)] for z in np.linspace(zb, 1.90, F_(9, 4))], m_, vers=(0, -1, 0), L=9) for x0, w, zb, m_ in ((-.02, .075, .30, 'vase'), (-.10, .035, .92, 'm3'), (.075, .042, .62, 'm3'), (.135, .020, 1.20, 'vase'), (-.155, .016, 1.36, 'vase'), (.03, .026, .44, 'vase2'))]   # (des coulures inégales, plaquées à la pierre)
            boule(1.2, -.20, 1.42, .075, 'fer', (1, .8, 1), 8, 5); tb([(1.2+.17*math.cos(t), -.25, 1.26+.17*math.sin(t)) for t in np.linspace(0, 2*pi, 15)], .026, 'rouil', 6)
        if v == 2: lierre(-.3, 5.15, 2.6, .55, F_(150, 60), q); lierre(.7, 5.2, 1.4, .30, F_(60, 26), q)
        for k in range(F_(10, 4)): x = q.uniform(-1.9, 1.9); feuille((x, -.17, .02), (q.uniform(-.6, .6), -.5, 1.2), q.uniform(.10, .22), .035, 'lierre2')
    G.objet(N('q_par'))   # le parapet et sa tablette
    [nappe([[(x, s*.27, z) for x in (-2, 2)] for z in (0, .96)], 'm0', vers=(0, s, 0), L=2) for s in S2]
    for i in range(3 if not LOIN else 1):
        w = 4/(3 if not LOIN else 1); x0, x1 = -2+i*w+.007, -2+(i+1)*w-.007; m = ('m2', 'm0', 'm1')[i]
        if not LOIN:
            for s in S2:
                with G.at(0, 0, 0, rz=0 if s < 0 else pi): bloc_(x0, x1, .09, .93, m, .025, .02, dy=lambda z: .27)
        Pf = [(-.36, .96), (-.40, 1.0), (-.39, 1.07), (-.28, 1.12), (.28, 1.12), (.39, 1.07), (.40, 1.0), (.36, .96)] if not LOIN else [(-.4, .96), (-.38, 1.10), (.38, 1.10), (.4, .96)]; nappe([[(x, y, z) for x in (x0, x1)] for y, z in Pf], m, vers=(0, 0, 1), L=9); LOIN or [G.add([(x, y, z) for y, z in Pf], [np.arange(len(Pf))[None]], 'joint', L=9) for x in (x0, x1)]
    G.objet(N('q_bord'))   # la bordure du bas-port, dans l'eau : la margelle de granit, les blocs moussus
    nappe([[(x, -.24, z) for x in (-2, 2)] for z in (-1.6, .0)], 'vase2', vers=(0, -1, 0), L=9); n = 3 if not LOIN else 1
    for i in range(n):
        x0, x1 = -2+i*4/n+.008, -2+(i+1)*4/n-.008; m = ('granit', 'granit2', 'granit')[i]
        Pf = [(-.24, -.34), (-.31, -.32), (-.33, .02), (-.27, .09), (-.18, .11), (.26, .11), (.32, .08), (.32, -.05)] if not LOIN else [(-.24, -.34), (-.33, .02), (-.2, .11), (.32, .09), (.32, -.05)]; nappe([[(x, y, z) for x in (x0, x1)] for y, z in Pf], m, vers=(0, -1, 1), L=9); LOIN or [G.add([(x, y, z) for y, z in Pf], [np.arange(len(Pf))[None]], 'joint', L=9) for x in (x0, x1)]
        LOIN or [bloc_(x0+(.6 if j else 0) if i == 0 else x0, x1, z0, z0+.42, ('vase', 'vase2')[(i+j) % 2], .04, .03, dy=lambda z: .24) for j, z0 in enumerate((-1.24, -.80))]
    G.objet(N('q_echelle'));   # l'échelle de fer scellée dans la margelle
    for s in S2: lisr([(s*.21, -.42, -1.6), (s*.21, -.42, .10), (s*.21, -.36, .75), (s*.21, .10, .82), (s*.21, .30, .55), (s*.21, .32, .10)], .024, 'fer', 6 if not LOIN else 3, 4 if not LOIN else 1)
    LOIN or [tb([(-.21, -.42, z), (.21, -.42, z)], .016, 'rouil', 5) for z in np.arange(-1.5, .1, .28)]
    G.objet(N('q_bolard')); lathe(0, 0, .02, [(.25, 0), (.25, .04), (.16, .08), (.125, .16), (.12, .42), (.15, .48), (.20, .51), (.21, .57), (.17, .63), (0, .66)] if not LOIN else [(.2, 0), (.13, .1), (.13, .45), (.2, .52), (0, .66)], 'fer', F_(16, 10) if not LOIN else 6, L=9)
    if not LOIN: tb([(.15*math.cos(t)*(1+.02*t/6), .15*math.sin(t), .22+.040*t/6.28) for t in np.linspace(0, 6.28*3, F_(40, 24))], .024, 'rouil' if False else 'marche', 5)
    G.objet(N('q_lant')); lisr([(0, 0, .30), (0, -.16, .42), (0, -.30, .34)], .018, 'fer', 6 if not LOIN else 3, 4 if not LOIN else 1); lathe(0, -.30, -.10, [(.02, -.06), (.05, 0), (.10, .02)], 'fer', 6, L=9); lathe(0, -.30, .22, [(.15, 0), (.16, .02), (.06, .10), (.03, .14), (0, .17)], 'fer', 6, L=9); LOIN or ([tb([(.09*math.cos(a), -.30+.09*math.sin(a), -.08), (.14*math.cos(a), -.30+.14*math.sin(a), .22)], .008, 'fer', 4) for a in np.arange(6)*pi/3], bx(-.07, .07, -.03, .02, .16, .44, 'fer'))
    G.objet(N('lum_quai')); lathe(0, -.30, -.08, [(.085, 0), (.13, .30)], 'lampe', 6, L=9)
# ---------- l'escalier, le long du mur : 16 m, 26 marches ; en bas à x = 0
def escalier():
    G.objet(N('q_escalier')); n = 26; D, h = 16/n, 5.4/n; Lm = 9
    for j in range(1, n):
        x0, x1, z = j*D, (j+1)*D, j*h
        if LOIN: nappe([[(x0, y, z-h) for y in (-.02, 2.4)], [(x0, y, z) for y in (-.02, 2.4)], [(x1, y, z) for y in (-.02, 2.4)]], 'marche', vers=(-.5, 0, 1), L=9); continue
        nz = [(x0+.02, z-h), (x0+.02, z-.07), (x0-.03, z-.055), (x0-.035, z-.02), (x0-.015, z), (x1+.03, z)]; nappe([[(x, y-.0+.0, zz-(.018*math.exp(-((y-1.35)/.45)**2) if k >= 3 else 0)) for y in np.linspace(-.02, 2.4, F_(8, 5))] for k, (x, zz) in enumerate(nz)], ('marche', 'm0', 'marche', 'm2')[j % 4], vers=(-.5, 0, 1), L=9)
    nappe([[(x, 2.38, z) for x in np.linspace(0, 16.2, 9)] for z in np.linspace(0, 5.4, 6 if not LOIN else 2)], 'voute', vers=(0, -1, 0), L=9)
    li = lambda x: x/16*5.4
    # le flanc côté eau : les assises, puis le garde-corps rampant et sa tablette
    X_ = np.linspace(0, 16, 25 if not LOIN else 5); nappe([[(x, -.02, z*min(5.4, li(x)+h)) for x in X_] for z in np.linspace(0, 1, 5 if not LOIN else 2)], 'voute', vers=(0, -1, 0), L=9)
    a, b = 3.0, 16.0; pt = lambda x, dz: li(x)+dz; m = 7 if not LOIN else 1
    for y, s in ((-.06, -1), (.36, 1)): nappe([[(x, y, pt(x, dz)) for x in np.linspace(a, b, 9 if not LOIN else 2)] for dz in (-.30, .92)], 'm0', vers=(0, s, 0), L=9)
    for i in range(m):
        x0, x1 = a+(b-a)*i/m+.01, a+(b-a)*(i+1)/m-.01; Pf = [(-.14, .92), (-.17, .97), (-.15, 1.03), (-.04, 1.08), (.34, 1.08), (.45, 1.03), (.47, .97), (.44, .92)]; nappe([[(x, y, pt(x, dz)) for x in (x0, x1)] for y, dz in Pf], ('m2', 'm0', 'm1')[i % 3], vers=(0, 0, 1), L=9); [G.add([(x, y, pt(x, dz)) for y, dz in Pf], [np.arange(8)[None]], 'joint', L=9) for x in (x0, x1)]
        LOIN or G.add([(x0, -.06, pt(x0, .10)), (x1, -.06, pt(x1, .10)), (x1, -.06, pt(x1, .88)), (x0, -.06, pt(x0, .88)), (x0+.04, -.09, pt(x0+.04, .14)), (x1-.04, -.09, pt(x1-.04, .14)), (x1-.04, -.09, pt(x1-.04, .84)), (x0+.04, -.09, pt(x0+.04, .84))], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], ('m1', 'm2', 'm0')[i % 3], L=9, ang=25)
    for x, z0, z1 in ((2.75, 0, 2.25), (16.2, 0, 6.62)): bxl(x-.32, x+.32, -.16, .48, z0, z1, 'm1', .03); bxl(x-.40, x+.40, -.24, .56, z1, z1+.14, 'm2', .04); boule(x, .16, z1+.40, .27, 'm2', nu=14 if not LOIN else 7, nv=9 if not LOIN else 4); lathe(x, .16, z1+.12, [(.22, 0), (.14, .05), (.14, .10)], 'm2', 12 if not LOIN else 6, L=9)
    LOIN or [(tb([(x, 2.30, li(x)+.95), (x, 2.38, li(x)+.90)], .018, 'fer')) for x in np.arange(1.5, 15.9, 2.0)]; tb([(1.0, 2.30, li(1.0)+.95), (15.8, 2.30, li(15.8)+.95)], .026, 'fer', 6)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; pont(); murs(); escalier()
tout(False); tout(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/quais.pkl'; plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3)))
    if MOB:
        A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith('lum') else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith('lum'): plat(n); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); g = 60; z = -6.4 if n == 'pont' else -1. if n in ('q_bord', 'q_echelle') else -.01
            q = [((-g, -g, z), (g, -g, z), (g, 0 if n != 'pont' else 9, z), (-g, 0 if n != 'pont' else 9, z))]
            if n == 'pont': q += [((-30, .4, .02), (30, .4, .02), (30, 9.05, .02), (-30, 9.05, .02)), ((-30, 9.05, .02), (30, 9.05, .02), (30, 9.06, .02), (-30, 9.06, .02))]
            if n in ('q_par', 'q_bolard'): q = [((-g, -g, z), (g, -g, z), (g, g, z), (-g, g, z))]
            for p in q: me = bpy.data.meshes.new('fond'); me.from_pydata(p, [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.03).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/quais{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

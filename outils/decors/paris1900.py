# Paris en 1900, vu du ciel (le ballon rouge et la calèche de la place des Vosges) : les îlots de pierre et leurs toits de zinc et d'ardoise, les cheminées, les arbres des boulevards, les ponts ;
# la colonne de Juillet et son génie, Notre-Dame, le Panthéon, la tour Eiffel, le Sacré-Cœur dans ses échafaudages, la Grande Roue de l'Exposition
#   python paris1900.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, la façade vers -y, le sol à 0
import os; _S = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vosges.py'); exec(compile(open(_S).read(), _S, 'exec'))
for n, c in (('w0', '#e9dcc0'), ('w1', '#dccba8'), ('w2', '#f1e7d2'), ('w3', '#d3c3a6'), ('w4', '#e4d3b4'), ('co', '#f4ead6'), ('zn', '#8f9aa6'), ('zn2', '#a4aeb8'), ('zn3', '#7b8793'), ('ar', '#59636f'), ('ar2', '#4b5561'), ('tu', '#a9603f'), ('tu2', '#b9744c'), ('br', '#a56a4c'), ('br2', '#8f5a42'), ('pc', '#c9683c'), ('s0', '#6e2a24'), ('s1', '#2b4a3a'), ('s2', '#2c3f5c'), ('s3', '#7a5a2c'), ('s4', '#3a3634'), ('fr', '#2a2a2c'), ('vo', '#c9ccc4'), ('bz', '#5c7a68'), ('bz2', '#49645a'), ('orr', '#f0bd46'), ('pi', '#e6dabf'), ('pi2', '#d8c9a8'), ('pi3', '#f2e8d2'), ('pb', '#8a96a0'), ('pb2', '#74808a'), ('ef', '#b5763c'), ('ef2', '#9c6231'), ('ef3', '#cc8c4c'), ('bl', '#f7f2e6'), ('bl2', '#ebe3d2'), ('ech5', '#a5794c'), ('he', '#7c8f55'), ('he2', '#8fa062'), ('fe5', '#54803c'), ('fe6', '#3f6b30'), ('fe7', '#6d9548'), ('tr5', '#5a4632'), ('eau', '#3a5560')): mat(n, c)
cos, sin = math.cos, math.sin
_ajout = G.add; LMAX = 14.   # vu de loin : les longues arêtes ne sont presque pas recoupées
def _leger(V, F, m, uv=None, L=None, ang=42, dehors=False): return _ajout(V, F, m, uv, LMAX, ang, dehors)
G.add = _leger
def q4(P, m): G.add(P, [np.array([[0, 1, 2, 3]])], m, L=9, ang=5)
def bo(x0, x1, y0, y1, z0, z1, m, haut=None): G.add([(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], m, L=9, ang=5); q4([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], haut or m)
VIT = {}
def fen(k, P): VIT.setdefault(k, []).append(P)
def maison(k, R, x0, x1, H, d, g_, dr):   # une maison de la rangée : sa façade à y = 0 face à -y, d de profondeur ; g_, dr : mitoyenne ou non
    m = 'w%d' % R.integers(5); w = x1-x0; nE = max(3, round((H-3.9)/3.0)); hE = (H-3.9)/nE; sh = 's%d' % R.integers(5); zn = R.random() < .62; b1, b2 = (('zn', 'zn2') if R.random() < .5 else ('zn3', 'zn')) if zn else ('ar', 'zn2') if R.random() < .75 else ('tu', 'tu2')
    bo(x0, x1, 0, d, 0, H, m); bo(x0+.05, x1-.05, -.16, 0, .0, 3.35, sh); bo(x0, x1, -.45, .05, H-.35, H, 'co'); LOIN or bo(x0, x1, -.22, .02, 3.35, 3.75, 'co')
    n = max(2, round(w/2.7)); p = w/n
    for i in range(n):
        xc = x0+p*(i+.5); fen(k+'ab'[int(R.random() < .5)], [(xc-p*.36, -.18, .55), (xc+p*.36, -.18, .55), (xc+p*.36, -.18, 2.85), (xc-p*.36, -.18, 2.85)])
        for e in range(nE): z = 3.95+e*hE; fen(k+'ab'[int(R.random() < .4)], [(xc-.52, -.03, z+.35), (xc+.52, -.03, z+.35), (xc+.52, -.03, z+hE-.45), (xc-.52, -.03, z+hE-.45)]); LOIN or bo(xc-.70, xc+.70, -.12, 0, z+hE-.42, z+hE-.26, 'co')
    for e in () if LOIN else (1, nE-1): z = 3.95+e*hE; bo(x0+.1, x1-.1, -.62, 0, z-.08, z+.04, 'co'); q4([(x0+.1, -.60, z+.04), (x1-.1, -.60, z+.04), (x1-.1, -.60, z+.95), (x0+.1, -.60, z+.95)], 'fr') if e == 1 or nE > 4 else None
    hb = R.uniform(2.5, 3.4); z0 = H; z1 = H+hb; zt = z1+R.uniform(.7, 1.4); a, b = .15, d-.15; r = 1.25   # le brisis, le terrasson
    q4([(x0, a, z0), (x1, a, z0), (x1, a+r, z1), (x0, a+r, z1)], b1); q4([(x1, b, z0), (x0, b, z0), (x0, b-r, z1), (x1, b-r, z1)], b1); q4([(x0, a+r, z1), (x1, a+r, z1), (x1, d/2, zt), (x0, d/2, zt)], b2); q4([(x1, b-r, z1), (x0, b-r, z1), (x0, d/2, zt), (x1, d/2, zt)], b2)
    for x in (x0, x1): G.add([(x, a, z0), (x, b, z0), (x, b-r, z1), (x, d/2, zt), (x, a+r, z1)], [np.array([[0, 1, 2, 3, 4]] if x == x1 else [[4, 3, 2, 1, 0]])], m, L=9, ang=5)
    for i in range(n):
        if LOIN or (i+int(H*3)) % 2 and n > 3: continue
        xc = x0+p*(i+.5); bo(xc-.62, xc+.62, a+.10, a+r+.3, z0+.25, z0+2.05, 'co', b2); fen(k+'ab'[int(R.random() < .5)], [(xc-.42, a+.08, z0+.5), (xc+.42, a+.08, z0+.5), (xc+.42, a+.08, z0+1.8), (xc-.42, a+.08, z0+1.8)])
    zc = zt+R.uniform(.9, 1.9); y = d*R.uniform(.28, .36); br = 'br' if R.random() < .6 else 'w3'; l = R.uniform(2.2, 3.6)   # la souche contre le mitoyen, ses mitrons
    for yy in ((y, d-y) if w > 10 else (y,)):
        bo(x1-.62, x1-.05, yy-l/2, yy+l/2, z1-.6, zc, br); np_ = int(l/.42)
        for j in range(0 if LOIN else np_): u = yy-l/2+.25+j*(l-.5)/max(1, np_-1); bo(x1-.44, x1-.22, u-.11, u+.11, zc, zc+R.uniform(.35, .75), 'pc')
def ilot(k, W, D, seed, nom='ilot'):   # l'îlot : quatre rangées de maisons autour d'une cour, un arbre ou un atelier au milieu
    R = np.random.default_rng(seed); G.objet(nom+'%d' % k); K_ = 'i%d' % k; e = 11.5
    for s, (L_, off) in enumerate(((W, D/2), (D-2*e, W/2), (W, D/2), (D-2*e, W/2))):
        x = -L_/2; H0 = 18.5
        with G.at(0, 0, 0, rz=s*pi/2):
            T_ = []
            while x < L_/2-.1:
                w = R.uniform(8.5, 15.5); w = L_/2-x if L_/2-x-w < 7 else w; T_.append((x, x+w)); x += w
            for a, b in T_:
                n0 = {q: len(v) for q, v in VIT.items()}
                with G.at(0, -off, 0): maison(K_, R, a, b, H0+R.choice([-3.0, 0, 0, 0, 3.0])+R.uniform(-.5, .5), e, 0, 0)
                for q, v in VIT.items():   # les vitres suivent la façade
                    for i in range(n0.get(q, 0), len(v)): v[i] = [(X*cos(s*pi/2)-(Y-off)*sin(s*pi/2), X*sin(s*pi/2)+(Y-off)*cos(s*pi/2), Z) for X, Y, Z in v[i]]
    q4([(-W/2+e, -D/2+e, .05), (W/2-e, -D/2+e, .05), (W/2-e, D/2-e, .05), (-W/2+e, D/2-e, .05)], 'pi2')
    if k % 2: bo(-W*.16, W*.10, -3.2, 3.2, 0, 6.5, 'w1', 'vo'); bo(-W*.14, W*.08, -2.2, 2.2, 6.5, 7.3, 'vo')
    else: arbre_(-4, 0, 1.1, R); arbre_(6, 1, .9, R)
def arbre_(x, y, s, R):
    tube([(x, y, 0), (x, y, 4*s)], .16*s, 'tr5', 5, L=9); n = 70; P = R.normal(0, 1, (n, 3)); P /= np.linalg.norm(P, axis=1)[:, None]; Q = P*(1.6+.5*R.random((n, 1)))*s*(1.15, 1.15, 1.35); nuee(Q+(x, y, 6.2*s), P+(0, 0, .4), 1.15*s, ('fe5', 'fe6', 'fe7', 'fe5'), 5, .8)
def vitres():
    for k, v in VIT.items(): G.objet('verre_'+k); G.add([p for P in v for p in P], [np.arange(len(v)*4).reshape(-1, 4)], 'co', L=9, ang=5)
def colonne():   # la colonne de Juillet : le soubassement rond, le piédestal, le fût de bronze à colliers, la lanterne, le génie doré
    G.objet('colonne'); lathe(0, 0, 0, [(12, 0), (12, .5), (11, .5), (11, 3.2), (11.4, 3.4), (11.4, 3.9), (0, 3.9)], 'pi', 40, L=9); lz(-5, 5, -5, 5, 3.9, 9.6, 'pi3', .2); lz(-5.5, 5.5, -5.5, 5.5, 9.6, 10.3, 'pi', .2); lz(-2.9, 2.9, -2.9, 2.9, 10.3, 13.2, 'bz', .15)
    lathe(0, 0, 13.2, [(2.7, 0), (2.7, .5), (2.1, .9), (2.0, 9), (1.9, 28), (2.0, 28.4), (2.9, 30.2), (3.0, 31.2), (2.9, 31.2), (0, 31.2)], 'bz', 28, L=9, can=0); [lathe(0, 0, 13.2+z, [(2.06, -.35), (2.28, -.2), (2.28, .2), (2.06, .35)], 'bz2', 28, L=9, ferme=False) for z in (6.2, 12.4, 18.6, 24.6)]
    for i in range(20): a = i*2*pi/20; tube([(2.05*cos(a), 2.05*sin(a), 14.2), (1.93*cos(a), 1.93*sin(a), 41)], .10, 'bz2', 4, L=9); tube([(2.85*cos(a), 2.85*sin(a), 44.4), (2.85*cos(a), 2.85*sin(a), 45.5)], .05, 'fr', 4, L=9)
    tube([(2.85*cos(a), 2.85*sin(a), 45.5) for a in np.linspace(0, 2*pi, 31)], .07, 'fr', 5, L=9); lathe(0, 0, 44.4, [(1.3, 0), (1.3, 2.4), (1.5, 2.6), (.9, 3.7), (0, 3.9)], 'bz', 18, L=9); boule(0, 0, 48.6, .62, 'orr', nu=16, nv=10)
    J = [(0, 0, 49.1), (.10, -.10, 50.0), (0, .05, 50.9), (0, 0, 51.4)]; lisr(J, [.10, .17, .24, .30], 'orr', 8, 5); lisr([(0, 0, 51.3), (0, -.05, 52.0), (0, -.10, 52.6), (0, -.10, 52.9)], [.30, .33, .36, .13], 'orr', 10, 5); boule(0, -.14, 53.15, .23, 'orr', nu=12, nv=8); lisr([(0, .1, 51.3), (-.12, .55, 50.7), (-.05, 1.05, 50.5)], [.24, .17, .06], 'orr', 7, 4)
    lisr([(.34, -.1, 52.7), (.75, -.45, 53.0), (1.0, -.75, 53.6)], [.12, .09, .06], 'orr', 7, 4); boule(1.02, -.78, 53.9, .16, 'orr', (.8, .8, 1.5), 8, 6); lisr([(-.34, -.1, 52.7), (-.8, -.3, 52.3), (-1.1, -.55, 52.2)], [.12, .09, .06], 'orr', 7, 4)
    for s in S2: [feuille((s*.16, .22, 52.6), (s*(.55+.18*j), .55, .95-.32*j), 1.9-.16*j, .42, 'orr', 0, -.15) for j in range(5)]
def notredame_():   # la façade vers -y ; longue de 128 m
    G.objet('nd'); W = 20.5
    for s in S2:
        c = s*13.2; lz(c-7.2, c+7.2, 0, 14.4, 0, 44, 'pi', .3)
        for x in (c-6.6, c+6.6): [lz(x-.9, x+.9, y-.9, y+.9, 0, 66, 'pi3', .15) for y in (.3, 14.1)]
        lz(c-5.6, c+5.6, 1.2, 13.2, 44, 66, 'pi2', .1)
        for r in range(4):
            with G.at(c, 7.2, 0, rz=r*pi/2):
                for x in (-2.7, 2.7): lz(x-1.35, x+1.35, -6.1, -5.8, 46, 61, 'ar2', .02); tube([(x+1.35*cos(t), -6.02, 61+2.3*sin(t)) for t in np.linspace(0, pi, 9)], .32, 'pi3', 5, L=9); q4([(x-1.35, -6.06, 61), (x+1.35, -6.06, 61), (x+.7, -6.06, 62.6), (x-.7, -6.06, 62.6)], 'ar2'); [tube([(x+u, -6.12, 46), (x+u, -6.12, 61)], .16, 'pi3', 5, L=9) for u in (-1.35, -.45, .45, 1.35)]
        bo(c-7.6, c+7.6, -.4, 14.8, 66, 67.4, 'pi3', 'pb'); [lathe(c+u*7.0, 7.2+v*7.0, 67.4, [(.5, 0), (.35, 1.2), (0, 3.0)], 'pi3', 6, L=9) for u in S2 for v in S2]
        for i in range(3): x = c; tube([(x+(3.2-.55*i)*cos(t), -.15+.35*i, 8+(4.4-.7*i)*sin(t)) for t in np.linspace(0, pi, 13)], .30, 'pi3', 5, L=9)
        lz(c-2.6, c+2.6, -.02, .5, 0, 8, 'br2', .02)
    lz(-6.2, 6.2, 1.0, 14.4, 0, 44, 'pi2', .1); lz(-3.3, 3.3, .9, 1.2, 0, 10, 'br2', .02); [tube([((4.4-.6*i)*cos(t), .2+.35*i, 9.5+(5.4-.7*i)*sin(t)) for t in np.linspace(0, pi, 15)], .34, 'pi3', 5, L=9) for i in range(3)]
    bo(-20.6, 20.6, -.5, .6, 15.8, 16.4, 'pi3'); [lisr([(x, -.45, 16.4), (x, -.5, 18.6), (x, -.45, 19.9)], [.36, .42, .16], 'pi3', 6, 3) for x in np.linspace(-19.5, 19.5, 28)]; bo(-20.6, 20.6, -.5, .6, 20.4, 21.1, 'pi3')   # la galerie des Rois
    [tube([(4.9*cos(t), .7, 28+4.9*sin(t)) for t in np.linspace(0, 2*pi, 33)], .42, 'pi3', 6, L=9), G.add([(4.7*cos(t), .85, 28+4.7*sin(t)) for t in np.arange(24)*pi/12], [np.arange(24)[None]], 'ar2', L=9, ang=5)]; [tube([(.9*cos(t), .7, 28+.9*sin(t)), (4.7*cos(t), .7, 28+4.7*sin(t))], .11, 'pi3', 4, L=9) for t in np.arange(24)*pi/12]
    bo(-20.6, 20.6, -.3, .6, 36.2, 36.8, 'pi3'); [tube([(x, -.1, 36.8), (x, -.1, 43)], .20, 'pi3', 5, L=9) for x in np.linspace(-19.8, 19.8, 34)]; bo(-20.8, 20.8, -.6, 14.6, 43.2, 44.4, 'pi3', 'pb')
    def nef(x0, x1, y0, y1, zb, zf, m='pb'): q4([(x1, y0, zb), (x1, y1, zb), (0 if x0 == -x1 else (x0+x1)/2, y1, zf), ((x0+x1)/2, y0, zf)], m); q4([(x0, y1, zb), (x0, y0, zb), ((x0+x1)/2, y0, zf), ((x0+x1)/2, y1, zf)], m)
    bo(-7, 7, 14, 108, 0, 33, 'pi'); nef(-7.3, 7.3, 14, 110, 33, 43.5); bo(-20, 20, 14, 104, 0, 10, 'pi2', 'pb'); bo(-14, 14, 14, 106, 10, 17, 'pi2', 'pb'); bo(-24, 24, 58, 72, 0, 33, 'pi')   # la nef, les bas-côtés, le transept
    q4([(-24, 57.7, 33), (24, 57.7, 33), (24, 65, 43.5), (-24, 65, 43.5)], 'pb'); q4([(24, 72.3, 33), (-24, 72.3, 33), (-24, 65, 43.5), (24, 65, 43.5)], 'pb'); [G.add([(s*24, 57.7, 33), (s*24, 72.3, 33), (s*24, 65, 44.5)], [np.array([[0, 1, 2]] if s > 0 else [[2, 1, 0]])], 'pi3', L=9, ang=5) for s in S2]; [(tube([(s*24.15, 65+4.4*cos(t), 24+4.4*sin(t)) for t in np.linspace(0, 2*pi, 25)], .35, 'pi3', 5, L=9), G.add([(s*24.1, 65+4.3*cos(t), 24+4.3*sin(t)) for t in np.arange(16)*pi/8], [np.arange(16)[None]], 'ar2', L=9, ang=5)) for s in S2]
    for y in list(np.arange(19, 57, 5.6))+list(np.arange(77, 106, 5.6)):   # les arcs-boutants, les fenêtres hautes
        for s in S2: lz(min(s*18.6, s*21.4), max(s*18.6, s*21.4), y-.6, y+.6, 0, 24, 'pi3', .1); lathe(s*20, y, 24, [(.8, 0), (.5, 1.5), (0, 4.5)], 'pi3', 5, L=9); lisr([(s*20, y, 20), (s*13.5, y, 26.5), (s*7, y, 29.5)], .55, 'pi3', 5, 5); lz(min(s*6.9, s*7.1), max(s*6.9, s*7.1), y+1.6, y+4.0, 19, 30, 'ar2', .02); lz(min(s*19.9, s*20.1), max(s*19.9, s*20.1), y+1.4, y+4.2, 2.5, 8.6, 'ar2', .02)
    A = np.linspace(-pi/2, pi/2, 9)
    for r, z0, z1, zf in ((20, 0, 10, 11), (14, 10, 17, 18.5), (7, 17, 33, 43.5)): P = [(r*sin(a), 104+r*cos(a)) for a in A]; [(q4([(*P[i+1], z0), (*P[i], z0), (*P[i], z1), (*P[i+1], z1)], 'pi'), G.add([(*P[i+1], z1), (*P[i], z1), (0, 104, zf)], [np.array([[0, 1, 2]])], 'pb', L=9, ang=5)) for i in range(8)]
    for a in A[1:-1]: s_, c_ = sin(a), cos(a); lisr([(21.5*s_, 104+21.5*c_, 0), (21.5*s_, 104+21.5*c_, 21)], .7, 'pi3', 5, 1); lisr([(21.5*s_, 104+21.5*c_, 19), (14*s_, 104+14*c_, 26), (7*s_, 104+7*c_, 29.5)], .5, 'pi3', 5, 5)
    lathe(0, 65, 42, [(3.4, 0), (2.9, 4), (3.1, 4.4), (2.3, 9), (2.5, 9.4), (1.5, 13), (0, 46)], 'pb2', 8, L=9); [lathe(2.9*cos(a), 65+2.9*sin(a), 46, [(.5, 0), (.3, 2), (0, 6)], 'pb2', 5, L=9) for a in np.arange(8)*pi/4]; tube([(0, 65, 87), (0, 65, 91)], .12, 'orr', 5, L=9); tube([(-1, 65, 89.6), (1, 65, 89.6)], .12, 'orr', 5, L=9)
def pantheon():
    G.objet('panth'); [bo(x0, x1, y0, y1, 0, 27, 'pi', 'pb') for x0, x1, y0, y1 in ((-16, 16, -42, 52), (-42, 42, -14, 18))]; [bo(x0-.6, x1+.6, y0-.6, y1+.6, 24.5, 26, 'pi3', 'pb') for x0, x1, y0, y1 in ((-16, 16, -42, 52), (-42, 42, -14, 18))]
    [lathe(x, -50, 1.5, [(1.15, 0), (1.0, .6), (.95, 17), (1.3, 18.6), (1.3, 19.2), (0, 19.2)], 'pi3', 14, L=9) for x in np.linspace(-15.5, 15.5, 6)]; [lathe(x, -45.5, 1.5, [(1., 0), (.95, 19.2)], 'pi3', 10, L=9) for x in np.linspace(-15.5, 15.5, 6)]; [bo(-18-.5*i, 18+.5*i, -53-.6*i, -42, 0, 1.5-.3*i, 'pi2') for i in range(5)]
    bo(-17.5, 17.5, -52, -42, 20.7, 24, 'pi3'); G.add([(-18, -52.4, 24), (18, -52.4, 24), (0, -52.4, 30.5)], [np.array([[0, 1, 2]])], 'pi', L=9, ang=5); q4([(18.4, -52.8, 23.9), (18.4, -40, 23.9), (0, -40, 31), (0, -52.8, 31)], 'pb'); q4([(-18.4, -40, 23.9), (-18.4, -52.8, 23.9), (0, -52.8, 31), (0, -40, 31)], 'pb'); [lisr([(x, -52.5, 24.4), (x*.97, -52.6, 24.4+5*(1-abs(x)/17))], [.6, .3], 'pi3', 5, 1) for x in np.linspace(-13, 13, 11)]
    lathe(0, 2, 27, [(17.5, 0), (17.5, 5), (18.2, 5.3), (18.2, 6), (12, 6), (12, 19), (18, 19.2), (18, 20.6), (12.6, 20.8), (12.6, 26), (13.2, 26.3), (13.2, 27)], 'pi', 48, L=9, ferme=False)
    [lathe(16.2*cos(a), 2+16.2*sin(a), 33, [(.75, 0), (.65, 12.2), (.95, 13)], 'pi3', 9, L=9) for a in np.arange(32)*pi/16]; [lz(-.9, .9, -12.75, -12.3, 48.2, 52, 'ar2', .02) for a in np.arange(16)*pi/8 if [0]] if 0 else None
    for i in range(16):
        with G.at(0, 2, 0, rz=i*pi/8): lz(-1.0, 1.0, -12.75, -12.4, 48.2, 52.2, 'ar2', .03); lz(-1.2, 1.2, -12.1, -11.9, 34, 43, 'ar2', .03)
    dome = [(13.0*cos(t), 13.5*sin(t)) for t in np.linspace(0, 1.38, 14)]; lathe(0, 2, 54, dome, 'pb', 48, L=9, ferme=False); [tube([(1.01*r*cos(a), 2+1.01*r*sin(a), 54+z) for r, z in dome], .22, 'pb2', 4, L=9) for a in np.arange(16)*pi/8+.19]
    lathe(0, 2, 67, [(3.4, 0), (3.4, .8), (2.3, .9), (2.2, 5.6), (2.8, 6), (2.6, 6.5), (1.9, 8.2), (.4, 9.4), (.3, 11), (0, 11)], 'pi3', 20, L=9)
def treillis(P, Q, n, m, e, x=True):   # une poutre en croix entre deux arêtes P et Q (listes de points)
    for i in range(len(P)-1):
        a, b, c, d = map(np.array, (P[i], Q[i], Q[i+1], P[i+1])); tube([a, b], e, m, 4, L=9)
        for k in range(n): u, v = k/n, (k+1)/n; p0, p1, q0, q1 = a+(d-a)*u, a+(d-a)*v, b+(c-b)*u, b+(c-b)*v; tube([p0, q1], e*.8, m, 3, L=9); tube([q0, p1], e*.8, m, 3, L=9); tube([p1, q1], e*.7, m, 3, L=9)
def eiffel(nom='eiffel', d=1):   # la tour, dans son brun-rouge de 1900 ; 312 m ; d : la finesse du treillis
    G.objet(nom); pr = [(62.5, 0), (51.5, 20), (42.0, 40), (35.2, 57.6)]; pr2 = [(33.4, 62), (26.5, 82), (21.0, 101), (17.8, 115.7)]; pr3 = [(16.6, 120), (12.6, 145), (9.6, 172), (7.4, 200), (5.6, 230), (4.2, 258), (3.2, 276)]
    lar = {0: 25, 20: 22.5, 40: 19.5, 57.6: 16.5, 62: 15.5, 82: 13, 101: 11, 115.7: 9.8}
    for r in range(4):
        with G.at(0, 0, 0, rz=r*pi/2):
            for A in (pr, pr2):   # le pilier d'angle : ses quatre arêtes, ses faces en treillis
                E = [[(-x+(lar[z] if i in (1, 2) else 0), -x+(lar[z] if i in (2, 3) else 0), z) for x, z in A] for i in range(4)]
                for i in range(4): tube(E[i], .95 if A is pr else .75, 'ef', 5, L=9); treillis(E[i], E[(i+1) % 4], 2*d, 'ef2' if i in (1, 2) else 'ef3', .34)
            t = np.linspace(0, pi, 25); a1 = [(37.0*cos(u), -48.5+8*sin(u), 6+33.5*sin(u)) for u in t]; a2 = [(41*cos(u), -49.0+9*sin(u), 6+38.5*sin(u)) for u in t]; tube(a1, .7, 'ef3', 5, L=9); tube(a2, .7, 'ef3', 5, L=9); [tube([a1[i], a2[i]], .26, 'ef3', 4, L=9) for i in range(25)]; [tube([a1[i], a2[i+1]], .2, 'ef3', 3, L=9) for i in range(24)]   # la grande arche
            [bo(-R_, R_, -R_, -R_+e_, z0, z1, m, 'ef2') for R_, e_, z0, z1, m in ((36.5, 5, 57.6, 60.2, 'ef3'), (38, 1.2, 60.2, 61.2, 'ef'), (18.6, 4, 115.7, 118.2, 'ef3'), (19.8, 1.0, 118.2, 119.2, 'ef'))]; [tube([(x, -37.6, 61.2), (x, -37.6, 64)], .16, 'ef3', 4, L=9) for x in np.linspace(-36, 36, 25)]; bo(-38, 38, -38, -36.6, 64, 64.5, 'ef3'); [tube([(x, -36.6, 57.6), (x, -38, 60)], .2, 'ef2', 3, L=9) for x in np.linspace(-35, 35, 30)]
            treillis([(-x, -x, z) for x, z in pr3], [(x, -x, z) for x, z in pr3], 2*d, 'ef3', .30); tube([(-x, -x, z) for x, z in pr3], .55, 'ef', 5, L=9)
    bo(-36, 36, -36, 36, 57.6, 58.2, 'ef2'); bo(-18, 18, -18, 18, 115.7, 116.3, 'ef2'); [bo(-22, 22, s*28-5, s*28+5, 61, 67.5, 'ef3', 'ef2') for s in S2]; lz(-6.4, 6.4, -6.4, 6.4, 276, 279.5, 'ef', .4); lz(-5, 5, -5, 5, 279.5, 283, 'ef3', .3); [tube([(4.4*cos(a), 4.4*sin(a), 283), (3.2*cos(a), 3.2*sin(a), 290), (0, 0, 295)], .3, 'ef3', 5, L=9) for a in np.arange(8)*pi/4]; lathe(0, 0, 283, [(2.4, 0), (2.4, 6), (1.6, 8.5), (1.3, 13), (.7, 14), (0, 17)], 'ef', 12, L=9); tube([(0, 0, 298), (0, 0, 312)], .16, 'fr', 5, L=9)
    for u in S2: [lz(u*50-14, u*50+14, v*50-14, v*50+14, 0, 3.4, 'pi', .4) for v in S2]
def sacre():   # la butte, ses maisons et ses moulins ; la basilique blanche, le campanile pas encore bâti, dans ses échafaudages
    G.objet('butte'); R = np.random.default_rng(5); h_ = lambda x, y: 92*math.exp(-((x/210)**2+(y/165)**2)**1.15)
    N_a, N_r = 40, 14; nappe([[(r*330*cos(a), r*270*sin(a), h_(r*330*cos(a), r*270*sin(a))-2.0) for a in np.linspace(0, 2*pi, N_a+1)] for r in np.linspace(.02, 1, N_r)], 'he', vers=(0, 0, 1))
    for i in range(330):
        a = i*2.4; r = 58+190*math.sqrt(i/330); x, y = r*1.15*cos(a), r*.92*sin(a)
        if abs(x) < 34 and y < 30: continue
        w, d, h = R.uniform(9, 17), R.uniform(8, 11), R.uniform(8, 15); z = h_(x, y)-3
        with G.at(x, y, z, rz=R.uniform(-.3, .3)+(a if i % 3 else 0)): bo(-w/2, w/2, -d/2, d/2, 0, h+3, 'w%d' % R.integers(5)); t = ('zn', 'tu', 'ar', 'zn2')[R.integers(4)]; q4([(-w/2, -d/2-.3, h+3), (w/2, -d/2-.3, h+3), (w/2, 0, h+6.5), (-w/2, 0, h+6.5)], t); q4([(w/2, d/2+.3, h+3), (-w/2, d/2+.3, h+3), (-w/2, 0, h+6.5), (w/2, 0, h+6.5)], t); [G.add([(s*w/2, -d/2, h+3), (s*w/2, d/2, h+3), (s*w/2, 0, h+6.4)], [np.array([[0, 1, 2]] if s > 0 else [[2, 1, 0]])], 'w1', L=9, ang=5) for s in S2]; bo(w/2-1.4, w/2-.5, -1.4, 1.4, h+4, h+8, 'br'); [q4([(u-.5, -d/2-.03, v), (u+.5, -d/2-.03, v), (u+.5, -d/2-.03, v+1.6), (u-.5, -d/2-.03, v+1.6)], 'ar2') for u in np.arange(-w/2+1.6, w/2-1, 2.6) for v in np.arange(4.5, h+1, 3)]
    for i in range(150): a = i*2.4+1; r = 45+215*math.sqrt(i/150); x, y = r*cos(a), r*.8*sin(a); arbre_(x, y, .01, R) if 0 else [boule(x+R.normal(0, 1.5), y+R.normal(0, 1.5), h_(x, y)+4+R.random()*2, 2.6, ('fe5', 'fe6', 'fe7')[j], nu=7, nv=5) for j in range(3)]
    for x, y in ((-120, 20), (-150, 45)):   # les moulins
        z = h_(x, y)
        with G.at(x, y, z): lathe(0, 0, 0, [(4, 0), (3.2, 9), (3.4, 9.2), (0, 12.5)], 'ech5', 10, L=9); [(tube([(0, -4, 8.5), (9*cos(q), -4, 8.5+9*sin(q))], .18, 'tr5', 4, L=9), q4([(1.5*cos(q)-.0, -4.1, 8.5+1.5*sin(q)), (9*cos(q), -4.1, 8.5+9*sin(q)), (9*cos(q)-1.6*sin(q), -4.1, 8.5+9*sin(q)+1.6*cos(q)), (1.5*cos(q)-1.6*sin(q), -4.1, 8.5+1.5*sin(q)+1.6*cos(q))], 'bl2')) for q in np.arange(4)*pi/2+.5]
    with G.at(0, 0, 88):
        for i in range(8): bo(-30+i*1.5, 30-i*1.5, -62+i*3.2, -30, -12+i*1.5, -10.5+i*1.5, 'bl2')
        bo(-17, 17, -26, 34, 0, 22, 'bl', 'bl2'); bo(-26, 26, -10, 16, 0, 20, 'bl', 'bl2'); [lathe(x, -29, 0, [(1, 0), (.9, 11)], 'bl', 8, L=9) for x in (-11, -4, 4, 11)]; [lz(x-2.4, x+2.4, -26.3, -25.9, 0, 10, 'ar2', .03) for x in (-7.5, 0, 7.5)]; bo(-14, 14, -31, -26, 11, 14, 'bl', 'bl2')
        do = lambda R_, H: [(R_*(1-t**2.2)**.62, H*t) for t in np.linspace(0, .985, 13)]
        lathe(0, 4, 22, [(10.5, 0), (10.5, 3), (9, 3.2), (9, 14), (10, 14.4), (10, 15.5)], 'bl', 28, L=9, ferme=False); lathe(0, 4, 37.5, do(9.8, 21), 'bl', 28, L=9, ferme=False); lathe(0, 4, 57, [(1.9, 0), (1.9, 4.5), (2.2, 4.8), (1.2, 8), (0, 10)], 'bl', 12, L=9); [lz(-.1, .1, 0, .1, 0, .1, 'bl') for _ in range(0)]
        for i in range(16):
            with G.at(0, 4, 0, rz=i*pi/8): lz(-.75, .75, -9.15, -8.9, 26.5, 34.5, 'ar2', .03); lathe(1.75, -9.8, 25, [(.45, 0), (.42, 11)], 'bl', 7, L=9)
        for u in S2:
            for v in S2: lathe(u*13, 4+v*13, 20, [(4.4, 0), (4.4, 7), (4.8, 7.4)], 'bl', 16, L=9, ferme=False); lathe(u*13, 4+v*13, 27.4, do(4.6, 9.5), 'bl', 16, L=9, ferme=False); lathe(u*13, 4+v*13, 36.6, [(.8, 0), (.8, 2), (0, 4)], 'bl', 8, L=9); [lz(u*13+3.6*cos(t)*1.23-.4, u*13+3.6*cos(t)*1.23+.4, 4+v*13+3.6*sin(t)*1.23-.4, 4+v*13+3.6*sin(t)*1.23+.4, 21.5, 26, 'ar2', .02) for t in np.arange(8)*pi/4]
        for z in np.arange(22, 66, 4.0):   # les échafaudages de bois
            r = 12.5 if z < 44 else 12.5-(z-44)*.42; [tube([(r*cos(a), 4+r*sin(a), z), (r*cos(a+pi/8), 4+r*sin(a+pi/8), z)], .13, 'ech5', 3, L=9) for a in np.arange(16)*pi/8]; r2 = 12.5 if z+4 < 44 else 12.5-(z+4-44)*.42; [tube([(r*cos(a), 4+r*sin(a), z), (r2*cos(a), 4+r2*sin(a), z+4)], .16, 'ech5', 4, L=9) for a in np.arange(16)*pi/8]; [tube([(r*cos(a), 4+r*sin(a), z), (r2*cos(a+pi/8), 4+r2*sin(a+pi/8), z+4)], .09, 'ech5', 3, L=9) for a in np.arange(16)*pi/8]
        lz(-5, 5, 36, 46, 0, 26, 'bl2', .2); [tube([(x, y, 0), (x, y, 40)], .2, 'ech5', 4, L=9) for x in (-7, 0, 7) for y in (34, 48)]; [tube([(-7, y, z), (7, y, z)], .14, 'ech5', 3, L=9) for y in (34, 48) for z in range(4, 41, 4)]; tube([(0, 41, 40), (0, 41, 50), (0, 28, 54)], .3, 'ech5', 5, L=9)
def roue_g():   # la Grande Roue de l'Exposition : cent mètres, ses quarante voitures (axe y)
    G.objet('groue'); Z = 54; R_ = 46
    for y in (-4, 4):
        tube([(R_*cos(t), y, Z+R_*sin(t)) for t in np.linspace(0, 2*pi, 81)], .55, 'bl2', 5, L=9); tube([((R_-5)*cos(t), y, Z+(R_-5)*sin(t)) for t in np.linspace(0, 2*pi, 81)], .35, 'bl2', 4, L=9)
        for i in range(40): t = i*pi/20; tube([(0, y*.6, Z), (R_*cos(t), y, Z+R_*sin(t))], .10, 'fr', 3, L=9); tube([((R_-5)*cos(t), y, Z+(R_-5)*sin(t)), (R_*cos(t+pi/40), y, Z+R_*sin(t+pi/40))], .18, 'bl2', 3, L=9)
    for i in range(40): t = i*pi/20; tube([(R_*cos(t), -4, Z+R_*sin(t)), (R_*cos(t), 4, Z+R_*sin(t))], .25, 'bl2', 4, L=9); x, z = (R_-1)*cos(t), Z+(R_-1)*sin(t)-2.6; bo(x-1.5, x+1.5, -3, 3, z-1.4, z+1.2, ('s0', 'orr', 's1', 'bl')[i % 4], 'bl2')
    for s in S2:
        for y in (-9, 9): treillis([(s*(20-20*u), y*(1-.35*u), Z*u) for u in np.linspace(0, 1, 9)], [(s*(26-23*u), y*(1-.35*u), Z*u) for u in np.linspace(0, 1, 9)], 1, 'ef3', .3); tube([(s*20, y, 0), (0, y*.65, Z)], .45, 'ef', 5, L=9); tube([(s*26, y, 0), (s*3, y*.65, Z)], .45, 'ef', 5, L=9)
    tube([(0, -7, Z), (0, 7, Z)], 1.6, 'fr', 12, L=9)
def pont():   # un pont de pierre de 84 m (axe x) : quatre arches, les becs, le parapet, les becs de gaz
    G.objet('pont'); n = 4; L_ = 21; w = 7
    for y, s in ((-w, -1), (w, 1)):
        for i in range(n):
            xc = -42+L_*(i+.5); r = 8.6; T = np.linspace(0, pi, 13); A = [(xc+r*cos(t), y, 1+6.2*sin(t)) for t in T]; B = [(xc+r*1.22*cos(t), y, 9.2) for t in T]; B[0] = (xc+L_/2, y, 9.2); B[-1] = (xc-L_/2, y, 9.2); [q4([A[j], A[j+1], B[j+1], B[j]][::-s], 'pi') for j in range(12)]; tube([(a[0], y+s*.1, a[2]) for a in A], .35, 'pi3', 4, L=9); bo(xc+r-.02, xc+L_/2, y-.05, y+.05, 0, 9, 'pi') ; bo(xc-L_/2, xc-r+.02, y-.05, y+.05, 0, 9, 'pi')
        bo(-42, 42, y-.35, y+.35, 9.0, 10.4, 'pi3'); [tube([(x, y, 10.4), (x, y, 14.2)], .12, 'fr', 4, L=9) for x in range(-36, 37, 12)]; [boule(x, y, 14.6, .5, 'bl', nu=7, nv=5) for x in range(-36, 37, 12)]
    for i in range(n): xc = -42+L_*(i+.5); T = np.linspace(0, pi, 13); nappe([[(xc+8.6*cos(t), y, 1+6.2*sin(t)) for t in T] for y in (-w, w)], 'pi2', double=True)
    for i in range(n+1): x = -42+L_*i; [lathe(x, y, -1, [(2.0, 0), (2.0, 6.5), (0, 8.4)], 'pi3', 8, L=9) for y in (-w, w)]
    q4([(-42, -w, 9.3), (42, -w, 9.3), (42, w, 9.3), (-42, w, 9.3)], 'pi2')
def peniche():
    G.objet('penich'); P = lambda y, e: 2.6*(1-abs(y/19)**5)*e; Y = np.linspace(-19, 19, 17); nappe([[(P(y, u*.98)*s, y, z) for y in Y] for u, z, s in ((.7, 0, -1), (1, 1.6, -1), (.92, 1.6, -1), (.92, 1.6, 1), (1, 1.6, 1), (.7, 0, 1))], 'tr5', double=True); bo(-2, 2, -13, 8, 1.4, 2.3, 'ech5'); bo(-1.6, 1.6, 10, 15, 1.4, 3.7, 'bl', 's0'); bo(-1.9, 1.9, 9.7, 15.3, 3.7, 3.9, 's1')
def tout_():
    global LOIN
    TA = ((66, 46), (54, 54), (78, 44), (58, 40)); [ilot(k, W, D, 30+k) for k, (W, D) in enumerate(TA)]
    v0 = {k: list(v) for k, v in VIT.items()}; LOIN = True; [ilot(k, W, D, 30+k, 'iloin') for k, (W, D) in enumerate(TA)]; LOIN = False; VIT.clear(); VIT.update(v0)   # les mêmes, sans leurs moulures : de loin
    vitres(); G.objet('arbre'); arbre_(0, 0, 1., np.random.default_rng(3)); colonne(); notredame_(); pantheon(); eiffel(); sacre(); roue_g(); pont(); peniche()
if __name__ == '__main__' and 'paris1900' in sys.argv[0]:
    VIT.clear(); tout = preparer(tout_); tout(False); [G.objs.pop(n) for n in list(G.objs) if not G.objs[n]]; U_ = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in U_]
    finition('paris', sols={}, vu=[n for n in G.objs if n.startswith('verre')], voisins={}, r_l=6., clair=.12)

# Les caves des escaliers F, G et H de la caserne, reliées sous les immeubles : un couloir pas large, en L avec ses décrochements à angle droit, la terre battue, les murs de briques sales, les portes de planches pourries
#   numérotées à la peinture rouge, les ampoules nues, et derrière les portes abandonnées des petites pièces pleines de vieilleries ; d'après les souvenirs du propriétaire du jeu
#   python caves_fgh.py <dossier> [échantillons] [leger|compte]     Repère : x vers l'est, y vers le nord, z en haut ; la grille est de 70 cm. b_ca : tout ce qui est fixe
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
V3 = lambda q: np.asarray(q, float)
C, TM, HC = .70, .10, 2.18; RG = np.random.default_rng(11)
for n, c, t in (('kb1', '#74402f', 'taille'), ('kb2', '#84503b', 'taille'), ('kb3', '#5e3428', 'taille'), ('kb4', '#94614a', 'taille'), ('kb5', '#4a2d25', 'taille'), ('kjt', '#6e6455', 'taille'), ('ktr', '#2b211b', None), ('kp1', '#978b74', 'taille'), ('kp2', '#978b74', 'taille'), ('kp3', '#978b74', 'taille'), ('kp4', '#978b74', 'taille'), ('kpb', '#5c5648', None),
    ('kt1', '#574433', 'taille'), ('kt2', '#574433', 'taille'), ('kt3', '#574433', 'taille'), ('kt4', '#574433', 'taille'), ('kca', '#75695a', None), ('kc2', '#8c8170', None), ('kpl', '#7d7463', 'taille'), ('kp0', '#978b74', 'taille'), ('kbo', '#5a4430', 'bois'), ('kb6', '#4a3727', 'bois'), ('kb7', '#6c5239', 'bois'), ('kb8', '#3a2b20', 'bois'), ('kbg', '#544b40', 'bois'),
    ('kro', '#a3170f', None), ('kr2', '#7d130d', None), ('kfe', '#3b3431', None), ('kru', '#6d3a20', None), ('kr3', '#8a4c28', None), ('kfo', '#4d4b49', None), ('kcu', '#7a4a30', None), ('kci', '#151413', None), ('kdo', '#c9b98e', None), ('kla', '#8f7437', None),
    ('kc1', '#a67c4d', 'taille'), ('kk2', '#8d683f', 'taille'), ('kk3', '#6f5232', 'taille'), ('kad', '#c0a878', None), ('kma', '#a99c86', 'taille'), ('kms', '#7f6a4e', 'taille'), ('kmr', '#5b6c86', None), ('kar', '#59351f', 'bois'), ('ka2', '#452818', 'bois'), ('kmi', '#707a7c', None), ('kve', '#40543c', None), ('kv2', '#5d6a60', None), ('kpp', '#b9ab88', None), ('ktx', '#6b2a2a', 'taille'), ('kch', '#141210', None), ('kbl', '#33506b', None), ('kem', '#bdb6a2', None), ('klu', '#ffe2a8', None),
    ('nro', '#c0281e', None), ('nja', '#e6b832', None), ('nbl', '#2f559f', None), ('nvt', '#2f8048', None), ('nog', '#e58427', None), ('nrs', '#eaa3b0', None), ('nbc', '#f0e9d6', None), ('nma', '#7c4c26', None), ('ngr', '#8e1326', None), ('nlm', '#a9c7ae', None), ('nal', '#a3a7aa', None), ('nac', '#b98d34', None), ('nfe', '#5a5654', None), ('npe', '#c58f6b', None), ('nbo', '#26272c', None)): mat(n, c, refl=.1, rough=.95, tex=t, ech=1.3)
# ------------------------------------------------------------------ le plan (en carreaux de 70 cm)
COUL = [(0, -7, 2, 13), (0, 11, 6, 13), (4, 11, 6, 26), (4, 24, 22, 26), (20, 20, 22, 26), (20, 20, 42, 22), (6, 16, 10, 18), (12, 26, 14, 30)]
ESC = [('F', (2, -2, 7, 0), (1, 0)), ('G', (-1, 24, 4, 26), (-1, 0)), ('H', (35, 15, 37, 20), (0, -1))]   # six marches de béton à chaque fois ; F et H arrivent par le côté : le couloir continue après, avec encore des portes
HE = 3.30   # le plafond au-dessus des marches
# les pièces : le rectangle, la porte (sens du mur, sa place, le milieu), son état : c fermée au cadenas, o entrouverte, g grande ouverte, a arrachée ; ce qu'il y a dedans
PIECES = [((-4, 1, 0, 4), ('x', 0, 2.5), 'g', ('matelas', 'carton', 0)), ((-4, 5, 0, 8), ('x', 0, 6.5), 'g', ('bache', 'planche', 1)), ((-4, 9, 0, 12), ('x', 0, 10.5), 'g', ('planche', 'rideau', 2)),
    ((2, 1, 5, 4), ('x', 2, 2.5), 'c', ()), ((2, 5, 5, 8), ('x', 2, 6.5), 'g', ('carton', 'tonneau', 3)), ((1, 14, 4, 17), ('x', 4, 15.5), 'g', ('tonneau', 'malle', 0)),
    ((1, 18, 4, 21), ('x', 4, 19.5), 'a', ('rideau', 'armoire', 1)), ((6, 12, 9, 15), ('x', 6, 13.5), 'c', ()), ((6, 19, 9, 22), ('x', 6, 20.5), 'g', ('armoire', 'bache', 2)),
    ((10, 15, 13, 18), ('x', 10, 17), 'g', ('malle', 'matelas', 3)), ((10, 21, 13, 24), ('y', 24, 11.5), 'g', ('matelas', 'bache', 0)), ((14, 21, 17, 24), ('y', 24, 15.5), 'g', ('bache', 'matelas', 1)),
    ((5, 26, 8, 29), ('y', 26, 6.5), 'g', ('planche', 'carton', 2)), ((9, 26, 12, 29), ('y', 26, 10.5), 'n', ()), ((15, 26, 18, 29), ('y', 26, 16.5), 'g', ('carton', 'planche', 3)),
    ((19, 26, 22, 29), ('y', 26, 20.5), 'c', ()), ((12, 30, 15, 33), ('y', 30, 13), 'a', ('tonneau', 'rideau', 0)), ((22, 23, 25, 26), ('x', 22, 24.5), 'g', ('rideau', 'tonneau', 1)),
    ((23, 17, 26, 20), ('y', 20, 24.5), 'c', ()), ((27, 17, 30, 20), ('y', 20, 28.5), 'g', ('armoire', 'malle', 2)), ((31, 17, 34, 20), ('y', 20, 32.5), 'g', ('malle', 'armoire', 3)),
    ((27, 22, 30, 25), ('y', 22, 28.5), 'g', ('matelas', 'malle', 0)), ((31, 22, 34, 25), ('y', 22, 32.5), 'g', ('bache', 'armoire', 1)), ((-4, -6, 0, -3), ('x', 0, -4.5), 'g', ('planche', 'bache', 2)),
    ((2, -6, 5, -3), ('x', 2, -4.5), 'c', ()), ((-1, -10, 2, -7), ('y', -7, 1), 'g', ('carton', 'matelas', 3)), ((38, 17, 41, 20), ('y', 20, 39.5), 'g', ('tonneau', 'carton', 0)),
    ((38, 22, 41, 25), ('y', 22, 39.5), 'g', ('rideau', 'planche', 1)), ((42, 20, 45, 23), ('x', 42, 21), 'g', ('armoire', 'rideau', 2))]   # ce qu'il y a dedans : la cachette du fond à gauche, celle de droite, le fatras
LP, HP = .86, 1.92   # la porte
LUM = [(1, 1.2, 1), (1, 7.5, 1), (1, 12, .55), (5, 13.2, 1), (5, 20.5, 1), (5.2, 25, .5), (11.5, 25, 1), (17.5, 25, .8), (21, 23, 1), (26.5, 21, 1), (33, 21, 1), (8.6, 17, .7), (13, 28.6, .8), (1, -4.6, .7), (39.6, 21, .7)]   # les ampoules du couloir
BRUIT = [(RG.uniform(-1, 1, 3)*k, RG.uniform(0, 7), 1/k**.8) for k in (.9, 1.7, 2.6, 4.1, 6.5, 9, 13) for _ in range(4)]
def nz(x, y, z, k=1.): return sum(a*np.sin((x*f[0]+y*f[1]+z*f[2])*k*2+p) for f, p, a in BRUIT)/3.1
Q = {}
def q4(p, m): Q.setdefault(m, []).append(p)
def vider(): [G.add(np.array(P).reshape(-1, 3), [np.arange(4*len(P)).reshape(-1, 4)], m, L=9) for m, P in Q.items() if P]; Q.clear()
BQ = ('kb1', 'kb2', 'kb3', 'kb1', 'kb4', 'kb2', 'kb5')
def paroi(p, d, l, h, trous=(), sale=.5, s0=0):   # un pan de mur : la pièce est à droite de d ; briques posées une à une, cassées ou manquantes, et le vieil enduit qui tombe par plaques ; trous : [(a, b, haut)]
    p, d = V3(p), V3(d); n = V3((d[1], -d[0], 0.)); D = V3((d[0], d[1], 0.)); O = V3((p[0], p[1], 0.)); P = lambda u, z, e=0.: O+D*u+n*e+V3((0, 0, z)); lb, hb = (.225, .073); R = RG
    dans = lambda a, b, z0, z1: any(b > t0+.001 and a < t1-.001 and z0 < t2-.001 for t0, t1, t2 in trous)
    X = sorted({0, l, *[t for q in trous for t in q[:2]]}); Z = sorted({0, h, *[q[2] for q in trous]})
    for a, b in zip(X, X[1:]):
        for c, e in zip(Z, Z[1:]): dans(a, b, c, e) or q4([P(a, c, -.012), P(b, c, -.012), P(b, e, -.012), P(a, e, -.012)], 'kjt')
    J = {}; pas = .10 if not MOB else .16; nu, nh = max(2, int(round(l/pas))), int(round(h/pas)); du, dh = l/nu, h/nh
    def som(i, j):
        if (i, j) not in J: u, z = i*du, j*dh; bord = i in (0, nu) or j in (0, nh); w = P(u, z); J[i, j] = P(u+0, z, .011+.007*nz(*w, 2.4)+(0 if bord else R.uniform(-.0015, .0015)))
        return J[i, j]
    U_ = np.arange(nu)*du+du/2; pl = np.zeros((nu, nh), bool); plein = pl.copy()   # pl : là où il peut rester de l'enduit (le bord exact, déchiqueté, est dessiné par le jeu : voir L) ; plein : là où il cache tout
    for i in range(nu):
        for j in range(nh): u, z = (i+.5)*du, (j+.5)*dh; w = P(u, z); pl[i, j] = masque(*w, h, sale) > -.42 and not dans(u-du/2, u+du/2, z-dh/2, z+dh/2); plein[i, j] = pl[i, j] and masque(*w, h, sale) > .42
    F = {}
    for i in range(nu):
        for j in range(nh):
            if not pl[i, j]: continue
            F.setdefault('kp1' if sale == .52 else 'kp2' if sale < .3 else 'kp3', []).append((i, j))
    for m, L_ in F.items():
        ix = {}; V = []; f = []
        for i, j in L_:
            q = []
            for k in ((i, j), (i+1, j), (i+1, j+1), (i, j+1)):
                if k not in ix: ix[k] = len(V); V.append(som(*k))
                q.append(ix[k])
            f.append(q)
        G.add(V, [np.array(f)], m, L=9, ang=50)
    nr = int(round(h/hb)); hb = h/nr
    for j in range(nr):
        u = -(lb/2 if j % 2 else 0); z0, z1 = j*hb+.005, (j+1)*hb-.005
        while u < l:
            a, b = max(0, u+.005), min(l, u+lb-.005); u += lb
            if b-a < .03: continue
            ia, ib, jj = min(nu-1, int(a/du)), min(nu-1, int(b/du)), min(nh-1, int((z0+z1)/2/dh)); jk = max(0, int(z0/dh)); jl = min(nh-1, int(z1/dh))
            if plein[ia:ib+1, jk:jl+1].all(): continue
            for t0, t1, t2 in trous:
                if z0 < t2 and b > t0 and a < t1: a, b = (a, t0) if a < t0 else (t1, b) if b > t1 else (0, 0)
            if b-a < .03: continue
            r = R.random(); m = BQ[int(R.random()*7)]
            if r < .045: q4([P(a, z0, -.010), P(b, z0, -.010), P(b, z1, -.010), P(a, z1, -.010)], 'ktr'); continue   # une brique tombée
            e = R.uniform(-.008, .006); k = [e+R.uniform(-.003, .003) for _ in range(4)]; j4 = lambda: R.uniform(-.003, .003); c = [[a, z0], [b, z0], [b, z1], [a, z1]]
            if r < .16: i = int(R.random()*4); c[i] = [c[i][0]+(1 if i in (0, 3) else -1)*R.uniform(.03, .08)*min(1, (b-a)/.2), c[i][1]+(1 if i < 2 else -1)*R.uniform(0, .02)]   # écornée
            c = [P(x+j4(), y+j4(), g) for (x, y), g in zip(c, k)]; q4(c, m)
            if not MOB: q4([c[3], c[2], c[2]-n*.018, c[3]-n*.018], m); q4([c[1]-n*.018+0, c[1], c[2], c[2]-n*.018][::-1] if 0 else [c[1], c[1]-n*.018, c[2]-n*.018, c[2]], m); q4([c[0]-n*.018, c[1]-n*.018, c[1], c[0]], m)
    for t0, t1, t2 in trous: [q4([P(a, 0, 0), P(a, 0, -2*TM), P(a, t2, -2*TM), P(a, t2, 0)][::s], 'kb3') for a, s in ((t0, 1), (t1, -1))]; q4([P(t0, t2, 0), P(t0, t2, -2*TM), P(t1, t2, -2*TM), P(t1, t2, 0)][::1], 'kb8')
def masque(x, y, z, h, sale): return nz(x, y, z, .75)+.35*nz(x, y, z, 2.6)-.55*np.maximum(0, 1-z/.55)+.25*(z/h)-.62+sale*1.25   # au-dessus de 0 : l'enduit tient encore
def contour(cases):   # les murs d'une zone : [(départ, direction, longueur, angle au départ, angle à l'arrivée)], la zone à droite
    S = set(cases); E = {}
    for x, y in S:
        for dx, dy, a, b in ((0, 1, (x, y+1), (x+1, y+1)), (1, 0, (x+1, y+1), (x+1, y)), (0, -1, (x+1, y), (x, y)), (-1, 0, (x, y), (x, y+1))):
            if (x+dx, y+dy) not in S: E[(a, (b[0]-a[0], b[1]-a[1]))] = b
    R_ = []
    while E:
        (a, d) = next(iter(E))
        while ((a[0]-d[0], a[1]-d[1]), d) in E: a = (a[0]-d[0], a[1]-d[1])
        k = 0; b = a
        while (b, d) in E: E.pop((b, d)); b = (b[0]+d[0], b[1]+d[1]); k += 1
        n = (d[1], -d[0]); cel = lambda p, s: (int(math.floor(p[0]+.5*d[0]*s[0]+.5*n[0]*s[1])), int(math.floor(p[1]+.5*d[1]*s[0]+.5*n[1]*s[1])))
        f = lambda p, s: 1 if cel(p, (s, 1)) not in S else -1   # 1 : le coin rentre ; -1 : le coin sort
        R_.append((a, d, k, f(a, -1), f(b, 1)))
    return R_
cas = lambda r: [(x, y) for x in range(r[0], r[2]) for y in range(r[1], r[3])]
def murs_zone(S, portes, h=HC, sale=.5, sauf=()):
    for a, d, k, i0, i1 in contour(S):
        n = (d[1], -d[0]); m = (a[0]+d[0]*k/2, a[1]+d[1]*k/2)
        if any(abs(m[0]-q[0])+abs(m[1]-q[1]) < .1 for q in sauf): continue
        o = (a[0]*C+n[0]*TM+d[0]*TM*i0, a[1]*C+n[1]*TM+d[1]*TM*i0); l = k*C-TM*(i0+i1); T = []
        for ax, c, v in portes:
            if (ax == 'x') == (d[0] == 0) and abs((a[0] if ax == 'x' else a[1])-c) < .01:
                w = (v*C-o[1])*d[1] if ax == 'x' else (v*C-o[0])*d[0]
                if 0 < w < l: T.append((w-LP/2, w+LP/2, HP))
        for x, y in sauf:   # l'arrivée d'un escalier au milieu d'un long mur
            if abs((a[0]-x) if d[0] == 0 else (a[1]-y)) < .01:
                w = (y*C-o[1])*d[1] if d[0] == 0 else (x*C-o[0])*d[0]
                if 0 < w < l: T.append((max(0, w-C+TM), min(l, w+C-TM), h))
        paroi((*o, 0), (*d, 0), l, h, T, sale)
def zsol(x, y): return .018*nz(x, y, 0, 1.3)+.008*nz(x, y, 3, 4)
def sols(S, terre=1, plaf=True, h=HC):   # la terre battue, bosselée, plus claire au milieu où l'on marche ; le plafond sale
    n = F3(5, 3, 2); M_ = {}; X = {}
    for cx, cy in S:
        vo = [(cx+dx, cy+dy) in S for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))]
        for i in range(n):
            for j in range(n):
                x, y = (cx+(i+.5)/n)*C, (cy+(j+.5)/n)*C; bord = min([9]+[(q if not v else 9) for v, q in zip(vo, ((i+.5)/n, 1-(i+.5)/n, (j+.5)/n, 1-(j+.5)/n))]); v = nz(x, y, 1, 1.5)+.5*nz(x, y, 2, 5)-(.6 if bord < .4 else -.25)
                M_.setdefault('kt3' if v > .55 else 'kt1' if v > -.1 else 'kt2' if v > -.75 else 'kt4', []).append((cx*n+i, cy*n+j))
    for m, L_ in M_.items():
        ix = {}; V = []; f = []
        for i, j in L_:
            q = []
            for k in ((i, j), (i+1, j), (i+1, j+1), (i, j+1)):
                if k not in ix: ix[k] = len(V); V.append((k[0]*C/n, k[1]*C/n, zsol(k[0]*C/n, k[1]*C/n)))
                q.append(ix[k])
            f.append(q)
        G.add(V, [np.array(f)], m, L=9, ang=60)
    if not plaf: return
    n = F3(4, 3, 1); M_ = {}
    for cx, cy in S:
        for i in range(n):
            for j in range(n): M_.setdefault('kp0', []).append((cx*n+i, cy*n+j))
    for m, L_ in M_.items():
        ix = {}; V = []; f = []
        for i, j in L_:
            q = []
            for k in ((i, j), (i, j+1), (i+1, j+1), (i+1, j)):
                if k not in ix: ix[k] = len(V); V.append((k[0]*C/n, k[1]*C/n, h+.012*nz(k[0]*C/n, k[1]*C/n, 5, 2)))
                q.append(ix[k])
            f.append(q)
        G.add(V, [np.array(f)], m, L=9, ang=60)
    for cx, cy in S:   # des gravats, des éclats de brique le long des murs
        if MOB or LOIN: continue
        for _ in range(3):
            x, y = (cx+RG.random())*C, (cy+RG.random())*C; r = RG.uniform(.006, .020); bx(x-r, x+r*1.3, y-r, y+r, zsol(x, y)-.004, zsol(x, y)+r*1.1, ('kt3', 'kb1', 'kt4', 'kpb', 'kb4')[int(RG.random()*5)], r*.4, 9)
# ------------------------------------------------------------------ les portes de planches, leur numéro à la peinture rouge
CH = {'0': [[(.5, 1), (.12, .82), (.08, .4), (.35, .02), (.75, .08), (.92, .5), (.8, .88), (.5, 1)]], '1': [[(.2, .74), (.55, 1), (.52, .5), (.55, 0)]], '2': [[(.12, .76), (.38, 1), (.78, .92), (.84, .66), (.5, .36), (.08, .04), (.5, .06), (.92, .02)]], '3': [[(.14, .92), (.55, 1), (.84, .80), (.42, .54), (.88, .34), (.62, .02), (.1, .1)]],
    '4': [[(.62, 1), (.10, .36), (.92, .34)], [(.68, .60), (.66, 0)]], '5': [[(.86, .98), (.24, .96), (.18, .56), (.62, .60), (.88, .34), (.58, .02), (.1, .08)]], '6': [[(.78, .96), (.34, .74), (.12, .3), (.42, .01), (.84, .20), (.66, .50), (.18, .36)]], '7': [[(.08, .96), (.90, .98), (.50, .44), (.36, 0)]], '8': [[(.52, .54), (.18, .76), (.5, 1), (.82, .78), (.5, .52), (.12, .24), (.5, 0), (.88, .24), (.52, .54)]], '9': [[(.84, .70), (.40, .54), (.16, .80), (.54, 1), (.86, .78), (.80, .34), (.52, 0)]],
    'F': [[(.18, 0), (.2, 1), (.88, .98)], [(.2, .54), (.72, .56)]], 'G': [[(.86, .84), (.5, 1), (.12, .7), (.12, .25), (.5, 0), (.86, .14), (.86, .44), (.54, .44)]], 'H': [[(.16, 0), (.18, 1)], [(.84, 0), (.82, 1)], [(.18, .52), (.82, .54)]], '>': [[(0, .5), (1, .5)], [(.66, .82), (1, .5), (.66, .18)]], '<': [[(1, .5), (0, .5)], [(.34, .82), (0, .5), (.34, .18)]], ' ': []}
def pinceau(t, u, z, h, P, larg=.026, e=.004):   # à la brosse : le trait irrégulier, deux ou trois coulures ; P(u, z, e) -> le point du mur
    w = h*.56; u -= (w+h*.12)*len(t)/2-h*.06
    for ch in t:
        for tr in CH[ch]:
            o = courbe([(u+a*w+RG.uniform(-.006, .006), z+b*h+RG.uniform(-.006, .006), 0) for a, b in tr], 5); k = len(o); d = np.gradient(o, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]+1e-9; la = larg*(1-.35*np.linspace(0, 1, k)**2)*RG.uniform(.82, 1.15, k)/2; N_ = np.c_[-d[:, 1], d[:, 0]]; g = [P(*(o[i, :2]+N_[i]*la[i]), e) for i in range(k)]; dr = [P(*(o[i, :2]-N_[i]*la[i]), e) for i in range(k)]; nappe([dr, g], 'kro', L=9, double=True)
            if not MOB and RG.random() < .75: i = int(RG.random()*k); l = RG.uniform(.04, .14); a, b = o[i, 0], o[i, 1]; nappe([[P(a-.0035, b, e), P(a+.0035, b, e)], [P(a-.0025, b-l*.8, e), P(a+.0025, b-l*.8, e)], [P(a-.0045, b-l, e), P(a+.0045, b-l, e)]], 'kr2', L=9, double=True)
        u += w+h*.12
def porte(ax, c, v, etat, num, vers):   # vers : +1/-1, le côté du couloir ; le battant pivote vers le couloir... non : vers la pièce
    o = (c*C, v*C) if ax == 'x' else (v*C, c*C); rz = {('x', 1): pi/2, ('x', -1): -pi/2, ('y', -1): 0, ('y', 1): pi}[ax, vers]   # repère : -y vers le couloir, x le long du mur
    with G.at(*o, 0, rz=rz):
        w = LP/2
        for s in S2: bx(*sorted((s*w, s*(w-.055))), -.115, -.02, 0, HP, 'kb8', .006, 9)   # le dormant
        bx(-w, w, -.115, -.02, HP-.07, HP, 'kb8', .006, 9)
        if etat == 'n': return   # (la cave NAVARRE : son battant s'ouvre vraiment, c'est une pièce à part, voir h_pnav)
        if etat == 'a': planches(num, w, .42, abime=1, couche=1); return
        a = dict(c=0, o=RG.uniform(.35, .6), g=RG.uniform(1.35, 1.75))[etat]; pi_ = -w+.06
        with G.at(pi_, -.045, 0, rz=a): planches(num, w, 0, etat != 'c', cad=etat == 'c')
def planches(num, w, x0, abime=0, couche=0, cad=0):
    L_ = LP-.125; n = 6; pas = L_/n; H_ = HP-.10
    st = G.at(0.02, .62, .06, rx=1.40, rz=.35) if couche else G.at(0, 0, 0)
    with st:
        if couche: G.st.append((np.eye(3), V3((-L_/2, 0, 0))))
        for i in range(n):
            a, b = i*pas+RG.uniform(.003, .009), (i+1)*pas-RG.uniform(.003, .009); z0 = .035+RG.uniform(0, .05)+(RG.uniform(0, .16) if RG.random() < .35 else 0); z1 = H_-RG.uniform(0, .03); y = RG.uniform(-.004, .004); m = ('kbo', 'kb6', 'kb7', 'kbg', 'kbo')[int(RG.random()*5)]
            if abime and RG.random() < .16: z0 = RG.uniform(.5, .9)   # une planche cassée
            if abime and RG.random() < .06: continue
            k = 4; bas = [z0+RG.uniform(-.02, .035) for _ in range(k)]; V = []; xs = np.linspace(a, b, k)
            for y_ in (y-.011, y+.011): V += [(x, y_, z) for x, z in zip(xs, bas)]+[(x, y_, z1) for x in xs]
            f = [[i_, i_+1, k+i_+1, k+i_] for i_ in range(k-1)]; f2 = [[2*k+q for q in g][::-1] for g in f]; c = [[0, k, 3*k, 2*k], [k-1, 3*k-1, 4*k-1, 2*k-1], [k, 2*k-1, 4*k-1, 3*k]]+[[i_, 2*k+i_, 2*k+i_+1, i_+1] for i_ in range(k-1)]; G.add(V, [np.array(f+f2+c)], m, L=9, ang=25)
            LOIN or MOB or [boule((a+b)/2+RG.uniform(-.02, .02), y-.012, z, .005, 'kru', (1, .5, 1), 6, 4) for z in (.32, 1.02, 1.62) if z > z0]
        for z in (.32, 1.62): bx(.01, L_-.01, .012, .036, z-.05, z+.05, 'kb6', .005, 9)   # les traverses, l'écharpe
        l = math.hypot(L_-.10, 1.18); a = math.atan2(1.18, L_-.10)
        with G.at(.05, .024, .38, ry=-a): bx(0, l, -.012, .012, -.045, .045, 'kb8', .005, 9)
        for z in (.32, 1.62): bx(-.05, L_*.60, -.018, -.012, z-.018, z+.018, 'kru', .002, 9); boule(-.045, -.015, z, .02, 'kfe', (1, 1, 1.3), 8, 6); LOIN or [boule(u, -.019, z, .006, 'kfe', (1, .6, 1), 6, 4) for u in (.06, .2, .36)]
        bx(L_-.16, L_+.05, -.022, -.013, .98, 1.02, 'kfe', .002, 9); bx(L_-.05, L_-.035, -.045, -.013, .985, 1.015, 'kru', .002, 9)
        if cad: bx(L_-.068, L_-.017, -.062, -.036, .90, .95, 'kla', .006, 9); tube([(L_-.058, -.049, .945), (L_-.058, -.049, .985), (L_-.042, -.049, 1.002), (L_-.027, -.049, .985), (L_-.027, -.049, .945)], .0045, 'kfo', 6, L=9)
        pinceau(num, L_/2, 1.14, .30, lambda u, z, e: (u, -.0165-e, z))
        if couche: G.st.pop()
# ------------------------------------------------------------------ le long du plafond : les tuyaux, le fil, les ampoules
def tuyaux():
    z = HC-.13; r = .034
    A = [(0, -.1), (0, 11), (0, 12.99)]; ligne = lambda P, r, m, e, z: lisr([(x*C+ex*e, y*C+ey*e, z) for x, y, ex, ey in P], r, m, F3(10, 7, 5), 1)
    ligne([(0, -7, 1, 0), (0, 13, 1, -1), (4, 13, 1, -1), (4, 26, 1, -1), (22, 26, -1, -1), (22, 22, -1, -1), (42, 22, 0, -1)], r, 'kfo', .16, z); ligne([(0, -7, 1, 0), (0, 13, 1, -1), (4, 13, 1, -1), (4, 26, 1, -1), (22, 26, -1, -1), (22, 22, -1, -1), (42, 22, 0, -1)], .018, 'kcu', .235, z+.02); ligne([(2, -7, -1, 0), (2, 11, -1, 1), (6, 11, -1, 1), (6, 24, -1, 1)], .055, 'kfe', .19, HC-.17)
    if LOIN or MOB: return
    for x, y, ex, ey, h in [(0, k, 1, 0, 1) for k in range(-6, 13, 2)]+[(4, k, 1, 0, 1) for k in range(14, 25, 2)]+[(k, 26, 0, -1, 0) for k in range(6, 21, 2)]+[(k, 22, 0, -1, 0) for k in range(23, 42, 2)]:   # les colliers rouillés
        X, Y = x*C+ex*.16, y*C+ey*.16; tube([(X+r*1.15*math.cos(t)*ex, Y+r*1.15*math.cos(t)*ey, z+r*1.15*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .006, 'kru', 5, L=9); bx(X-.006, X+.006, Y-.006, Y+.006, z+r, HC+.01, 'kru', .002, 9)
def ampoule(x, y, z=1.93, fil=None):   # la douille de laiton au bout de son fil ; le verre brille : dans lum_ca
    tube([(x, y, HC+.01), (x+.006, y, z+.10), (x, y, z+.055)], .0035, 'kci', 5, L=9); lathe(x, y, z+.012, [(.014, 0), (.017, .004), (.017, .034), (.010, .048), (.005, .052)], 'kla', F3(12, 8, 6), L=9); lathe(x, y, HC-.012, [(.030, .02), (.030, .006), (.020, 0), (0, 0)], 'kem', F3(12, 8, 6), L=9)
def verre_a(x, y, z=1.93): lathe(x, y, z-.062, [(0, 0), (.014, .003), (.026, .014), (.030, .030), (.026, .046), (.015, .064), (.012, .074)], 'klu', 14, L=9)
def fils():
    P = [(1.75, -7), (1.75, 11.2), (5.75, 11.2), (5.75, 24.2), (20.2, 24.2), (20.2, 20.2), (42, 20.2)]; lisr([(x*C-.06, y*C, HC-.045-.02*abs(math.sin(i*2.1))) for i, (x, y) in enumerate(P)], .005, 'kci', 5, 1)
# ------------------------------------------------------------------ les vieilleries (dans le repère de la pièce : x, y de -.8 à .8, le mur du fond vers +y, l'entrée vers -y)
def carton(x, y, z, w, d, h, a=0, ouvert=0, m='kc1'):
    with G.at(x, y, z, rz=a):
        bx(-w/2, w/2, -d/2, d/2, 0, h, m, .006, 9); LOIN or bx(-.028, .028, -d/2-.0015, d/2+.0015, h-.10, h+.0012, 'kad', .001, 9)
        if ouvert: [G.add([(-w/2, s*d/2, h), (w/2, s*d/2, h), (w/2-.01, s*(d/2+.10), h+.13), (-w/2+.01, s*(d/2+.10), h+.13)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kk2', L=9) for s in S2]; [G.add([(s*w/2, -d/2, h), (s*w/2, d/2, h), (s*(w/2+.13), d/2-.01, h+.05), (s*(w/2+.13), -d/2+.01, h+.05)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kk3', L=9) for s in S2]; bx(-w/2+.01, w/2-.01, -d/2+.01, d/2-.01, h-.001, h+.002, 'ktr', .001, 9)
        else: LOIN or bx(-w/2+.004, w/2-.004, -.002, .002, h, h+.002, 'kk3', .0005, 9)
def bocal(x, y, z, r, h, m): lathe(x, y, z, [(r*.9, 0), (r, .01), (r, h*.78), (r*.72, h*.9), (r*.72, h)], m, F3(10, 7, 5), L=9); lathe(x, y, z+h, [(r*.8, 0), (r*.8, .014), (0, .016)], 'kru', F3(10, 7, 5), L=9)
def pile(k):   # le fatras, le long du mur de droite, près de l'entrée ; les cachettes, elles, bougent : ce sont des pièces à part (voir CACHE)
    e = lambda a: RG.uniform(-a, a); F = k[2]
    if F == 0: carton(.74, -.62, 0, .36, .34, .30, e(.1), 1); [bx(.62+e(.01), .86+e(.01), -.32, -.06, .001+i*.022, .021+i*.022, ('kpp', 'kk2', 'ktx', 'kpp')[i % 4], .002, 9) for i in range(8)]
    if F == 1:
        with G.at(.76, -.55, 0, rz=-1.2): bx(-.19, .19, -.10, .10, .0, .26, 'kar', .02, 9); bx(-.165, .02, -.105, -.098, .04, .22, 'kad', .004, 9); [boule(.09, -.105, z, .022, 'kem', (1, .5, 1), 10, 6) for z in (.08, .17)]   # le vieux poste de radio
        lathe(.76, -.14, 0, [(.10, 0), (.12, .26), (.127, .26), (.108, 0)], 'kmi', 16, L=9)
    if F == 2:
        bx(.62, .90, -.62, -.28, 0, .26, 'kb7', .01, 9); [lathe(.67+i*.09, -.56+j*.11, .06, [(.034, 0), (.034, .17), (.013, .22), (.013, .29), (0, .29)], ('kve', 'kci')[(i+j) % 2], 9, L=9) for i in range(3) for j in range(3)]; [lisr([(.91, -.15+i*.07, 0), (.93, -.15+i*.07, 1.0)], .006, 'kru', 6, 1) for i in range(4)]; lisr([(.91, -.17, .02), (.93, -.17, 1.02), (.93, .08, 1.02), (.91, .08, .02)], .012, 'kru', 7, 1)
    if F == 3:
        for i in range(F3(60, 34, 16)): x, y = .92-abs(e(.24)), -.45+e(.26); q = RG.uniform(.025, .05); h = max(0, .20-abs(y+.45)*.5-(.92-x)*.5); bx(x-q, x+q, y-q, y+q, h-q, h+q, 'kch', q*.4, 9)
        with G.at(.90, -.10, 0, rx=.0): lisr([(-.02, 0, .28), (.03, .0, 1.2)], .015, 'kbo', 8, 1); bx(-.12, .06, -.03, .02, .02, .30, 'kfe', .01, 9)
# ------------------------------------------------------------------ les cachettes : chaque morceau dans son repère (0 au sol, l'entrée vers -y ; l'axe qui tourne est à l'origine), sculptées côte à côte, tous les 3 m
def h_matelas():
    V = [[(u*.44+.012*math.sin(v*5), -.07+.012*math.sin(u*9)*math.sin(v*11)-.02*math.cos(u*1.5), v*1.62+.02*(1-u*u)-.01) for u in np.linspace(-1, 1, F3(23, 15, 9))] for v in np.linspace(0, 1, F3(24, 14, 8))]; W_ = [[(q[0], q[1]+.15, q[2]) for q in r] for r in V]; nappe(V, 'kma', vers=(0, -1, 0), L=9); nappe(W_, 'kma', vers=(0, 1, 0), L=9)
    [nappe([[V[i][j], W_[i][j]], [V[i+1][j], W_[i+1][j]]], 'kms', L=9, double=True) for i in range(len(V)-1) for j in (0, -1)]; [nappe([V[i], W_[i]], 'kms', L=9, double=True) for i in (0, -1)]
    [nappe([[(q[0]+o, q[1]+d, q[2]) for o in (-.010, .010)] for r in Z for q in (r[j],)], 'kmr', L=9, double=True) for Z, d in ((V, -.003), (W_, .003)) for j in range(1, len(V[0])-1, 2)]
    [boule(u*.30, -.075, .28+v*.36, .012, 'kms', (1, .5, 1), 8, 5) for u in (-1, 0, 1) for v in range(4)]
def h_carton():   # un grand carton de déménagement, retourné : on est dessous ; une fente pour regarder
    w, d, h = .40, .36, .84; fe = [(-.13, .13, .54, .62)]
    q = lambda a, b, c, e, y: G.add([(a, y, c), (b, y, c), (b, y, e), (a, y, e)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kc1', L=9)
    q(-w, w, .0, .54, -d); q(-w, w, .62, h, -d); q(-w, -.13, .54, .62, -d); q(.13, w, .54, .62, -d); q(-w, w, 0, h, d); [G.add([(s*w, -d, 0), (s*w, d, 0), (s*w, d, h), (s*w, -d, h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kk2', L=9) for s in S2]; G.add([(-w, -d, h), (w, -d, h), (w, d, h), (-w, d, h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kk2', L=9)
    bx(-w, w, -.032, .032, h, h+.002, 'kad', .0005, 9); bx(-.032, .032, -d-.003, -d-.001, .64, h, 'kad', .0005, 9); [bx(a, a+.20, -d-.003, -d-.001, z, z+.018, 'kk3', .0005, 9) for a, z in ((-.34, .30), (-.34, .26), (-.34, .22))]; bx(.12, .30, -d-.003, -d-.001, .16, .36, 'kk3', .0005, 9)
    [G.add([(s*w, -d, 0), (s*w, d, 0), (s*(w+.10), d-.03, .015), (s*(w+.10), -d+.03, .015)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kk3', L=9) for s in S2]
def h_armoire():   # creuse : le fond, les côtés, le vantail de gauche
    bx(-.41, .41, .22, .25, .06, 1.70, 'ka2', .004, 9); [bx(s*.41-.02, s*.41+.02, -.24, .25, .06, 1.70, 'kar', .008, 9) for s in S2]; bx(-.41, .41, -.24, .25, .06, .11, 'ka2', .006, 9); bx(-.45, .45, -.29, .27, 1.68, 1.76, 'ka2', .015, 9); bx(-.44, .44, -.28, .26, 0, .08, 'ka2', .012, 9)
    bx(-.395, -.02, -.245, -.222, .12, 1.67, 'kar', .008, 9); bx(-.34, -.08, -.252, -.244, .30, 1.52, 'kmi', .004, 9); [bx(a, b, -.256, -.246, c, d, 'ka2', .003, 9) for a, b, c, d in ((-.36, -.34, .28, 1.54), (-.08, -.06, .28, 1.54), (-.36, -.06, .28, .30), (-.36, -.06, 1.52, 1.54))]; boule(-.05, -.262, .90, .016, 'kla', (1, 1, 1), 10, 7)
def h_vantail(): bx(-.40, 0, -.012, .012, .12, 1.67, 'kar', .008, 9); [bx(-.34, -.06, s*.020-.004, s*.020+.004, a, b, 'ka2', .004, 9) for a, b in ((.22, .82), (.96, 1.56)) for s in S2]; [boule(-.36, s*.028, .90, .016, 'kla', (1, 1, 1), 10, 7) for s in S2]
def h_bache():   # une vieille bâche jetée sur un tas
    f = lambda x, y: .86*min(1, max(0, (1-abs(x/.47)**5))*max(0, (1-abs(y/.42)**5)))**.55; n = F3(34, 20, 11); V = []
    for i in range(n+1):
        r = []
        for j in range(n+1): x, y = -.47+.94*i/n, -.42+.84*j/n; z = f(x, y); b = 1-z/.86; r.append((x*(1+.05*b*math.sin(y*23)), y*(1+.06*b*math.sin(x*21+1)), max(0, z*(.90+.10*math.sin(x*7+1)*math.cos(y*6))+.018*math.sin(x*17+y*9)*(1-b))))
        V.append(r)
    nappe(V, 'kbl', vers=(0, 0, 1), L=9, double=True); lisr([(-.45, -.30, .10), (-.30, -.42, .32), (.05, -.45, .40), (.32, -.42, .30), (.46, -.28, .08)], .008, 'kad', 6, 1)
def h_tonneau():
    n = F3(20, 14, 9); R_ = lambda z: .315+.045*math.sin(pi*z/.90)
    for i in range(n):
        a, b = 2*pi*i/n+.008, 2*pi*(i+1)/n-.008; Z = np.linspace(0, .90, F3(9, 6, 4)); [nappe([[((R_(z)+o)*math.cos(t), (R_(z)+o)*math.sin(t), z) for t in np.linspace(a, b, 3)] for z in Z], ('kbo', 'kb6', 'kb7')[i % 3], vers=(math.cos((a+b)/2)*s, math.sin((a+b)/2)*s, 0), L=9) for o, s in ((0, 1), (-.022, -1))]
        G.add([(rr*math.cos(t), rr*math.sin(t), .90) for rr, t in ((R_(.9)-.022, a), (R_(.9), a), (R_(.9), b), (R_(.9)-.022, b))], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kb7', L=9)
    for z in (.06, .27, .62, .83): nappe([[((R_(z+h)+.008)*math.cos(t), (R_(z+h)+.008)*math.sin(t), z+h) for t in np.linspace(0, 2*pi, F3(37, 25, 15))] for h in (0, .035)], 'kru', L=9, double=True)
def h_couvercle(): lathe(0, 0, 0, [(0, 0), (.315, 0), (.325, .008), (.325, .022), (.315, .030), (0, .030)], 'kb6', F3(36, 24, 14), L=9); bx(-.03, .03, -.29, .29, .030, .050, 'kbo', .004, 9); [bx(a-.001, a+.001, -.29, .29, .0295, .0315, 'ktr', .0002, 9) for a in (-.2, -.1, .1, .2)]
def h_malle():
    for a, b, c, d in ((-.44, .44, -.27, -.25), (-.44, .44, .25, .27), (-.44, -.42, -.27, .27), (.42, .44, -.27, .27), (-.44, .44, -.27, .27)): bx(a, b, c, d, 0, .50 if d-c < .1 or b-a < .1 else .03, 'kve', .006, 9)
    [bx(a, a+.035, -.276, .276, .0, .10, 'kb7', .004, 9) for a in (-.32, .285)]; [bx(a, a+.035, s*.273-.004, s*.273+.004, 0, .49, 'kb7', .003, 9) for a in (-.32, .285) for s in S2]; bx(-.05, .05, -.282, -.270, .36, .48, 'kla', .004, 9); [bx(s*.445-.012, s*.445+.012, -.08, .08, .28, .32, 'kru', .008, 9) for s in S2]
def h_couvmalle():   # l'axe : l'arête du fond
    X = lambda t: [(x, -.27+.275*math.cos(t), .02+.13*math.sin(t)) for x in np.linspace(-.45, .45, 5)]; nappe([X(t) for t in np.linspace(0, pi, F3(13, 9, 6))], 'kve', vers=(0, 0, 1), L=9, double=True); [bx(-.45, .45, a, b, -.0, .03, 'kb7', .004, 9) for a, b in ((-.55, -.535), (-.005, .01))]
    [nappe([[(x, -.27+.281*math.cos(t), .02+.136*math.sin(t)) for x in (a, a+.035)] for t in np.linspace(0, pi, 9)], 'kb7', vers=(0, 0, 1), L=9, double=True) for a in (-.32, .285)]; [G.add([(s*.45, -.27+.275*math.cos(t), .02+.13*math.sin(t)) for t in np.linspace(0, pi, 9)], [np.array([list(range(9)), list(range(8, -1, -1))])], 'kve', L=9) for s in S2]
def h_planche():
    with G.at(-.40, 0, 0): G.st.append((np.diag([.80/(LP-.125), 1, .86]), V3((0, 0, 0)))); planches('', LP/2, 0, 1); G.st.pop()
def h_rideau():   # l'étagère : en haut les bocaux, en bas un vieux rideau
    [bx(x-.018, x+.018, y-.018, y+.018, 0, 1.70, 'kbo', .004, 9) for x in (-.42, .42) for y in (-.20, .22)]; [bx(-.44, .44, -.22, .24, z, z+.022, 'kb6', .004, 9) for z in (.92, 1.30, 1.66)]
    for i in range(F3(16, 10, 6)):
        x, z = -.36+(i % 8)*.10, (.942, 1.322)[i//8 % 2]; q = (i*7) % 5; y = -.08+((i*3) % 4)*.06
        bocal(x, y, z, .040, .15, ('kv2', 'kve', 'kem')[i % 3]) if q < 3 else lathe(x, y, z, [(.036, 0), (.036, .17), (.014, .22), (.014, .29)], 'kve', 10, L=9)
    carton(-.10, .02, 1.682, .40, .28, .22, .1, 0, 'kk2'); lisr([(-.42, -.235, .89), (.42, -.235, .89)], .007, 'kru', 6, 1)
def h_tissu(): nappe([[(x, .022*math.sin(x*44)*(.5+.5*(1-z/.9))+.006*math.sin(x*97), z) for x in np.linspace(0, .84, F3(60, 34, 16))] for z in np.linspace(.03, .885, F3(8, 5, 3))], 'ktx', vers=(0, -1, 0), L=9, double=True)
# ------------------------------------------------------------------ (10.656) la cave NAVARRE : le battant, le gros cadenas, la clé cachée sous la porte, la main qui la cherche, et le garde-manger
def lathe_t(p, d, prof, m, _=0): d = np.array(d, float); d /= np.linalg.norm(d); a = np.cross(d, (1, 0, 0) if abs(d[0]) < .9 else (0, 1, 0)); a /= np.linalg.norm(a); b = np.cross(d, a); k = F3(20, 12, 8); nappe([[tuple(np.array(p)+d*h+r*(math.cos(t)*a+math.sin(t)*b)) for t in np.linspace(0, 2*pi, k+1)] for r, h in prof], m, L=9)
def h_pnav(): planches('30', LP/2, 0, 0)   # l'axe : les gonds
def h_gcad():   # le gros cadenas de laiton, l'anse à part ; le trou de la serrure vers -y
    lz_ = lambda a, b, c, d, e, f, m, k=.006: bx(a, b, c, d, e, f, m, k, 9)
    lz_(-.047, .047, -.020, .020, -.100, 0, 'nac', .010); [lz_(-.050, .050, -.0225, .0225, z, z+.008, 'kla', .003) for z in (-.095, -.013)]; [boule(s*.036, -.021, z, .0045, 'kla', (1, .6, 1), 8, 5) for s in S2 for z in (-.078, -.026)]
    lathe_t((0, -.020, -.052), (0, -1, 0), [(.018, 0), (.018, .003), (.014, .005), (0, .005)], 'kla', F3(20, 14, 9)); boule(0, -.0245, -.048, .0052, 'kci', (1, .4, 1), 9, 6); bx(-.0022, .0022, -.0262, -.0235, -.064, -.050, 'kci', .0005, 9)
def h_ganse(): tube([(-.028, 0, -.03), (-.028, 0, .034)]+[(-.028*math.cos(t), 0, .034+.030*math.sin(t)) for t in np.linspace(.25, pi-.25, 9)]+[(.028, 0, .034), (.028, 0, .002)], .0078, 'nal', F3(12, 8, 6), L=9)
def h_gcle():   # la clé de fer : la pointe à l'origine, l'anneau vers -y
    lathe_t((0, 0, 0), (0, -1, 0), [(0, 0), (.0040, .001), (.0046, .006), (.0040, .010), (.0040, .062), (.0066, .065), (.0066, .070), (.0045, .073), (.0040, .080)], 'nfe', F3(12, 8, 6)); tube([(.017*math.sin(t), -.097+.017*math.cos(t), 0) for t in np.linspace(0, 2*pi, F3(25, 17, 11))], .0036, 'nfe', F3(9, 7, 5), L=9)
    [bx(-.0016, .0016, -b, -a, -.019, -.003, 'nfe', .0006, 9) for a, b in ((.004, .009), (.013, .018))]; bx(-.0016, .0016, -.018, -.004, -.010, -.003, 'nfe', .0005, 9); lisr([(.015, -.106, 0), (.030, -.120, -.002), (.034, -.150, -.003), (.020, -.170, -.003)], .0016, 'nro', 5, 3); lisr([(.015, -.106, 0), (.022, -.128, -.002), (.014, -.158, -.003)], .0016, 'nro', 5, 3)
def h_gmain():   # la main à plat, paume vers le sol, les doigts vers +y ; la manche du bomber
    X = np.linspace(-pi, pi, F3(21, 15, 11)); nappe([[(u*w*math.sin(t)+dx, y, h*(1+math.cos(t))*.5+z0) for t in X] for y, w, h, dx, z0, u in ((-.010, .024, .040, 0, .012, 1), (.010, .028, .036, 0, .008, 1), (.035, .036, .032, 0, .004, 1), (.060, .041, .029, 0, .002, 1), (.080, .040, .026, 0, .002, 1), (.094, .036, .020, 0, .003, 1), (.098, .020, .010, 0, .006, 1))], 'npe', L=9)
    for x, l, a in ((-.029, .052, -.10), (-.010, .064, -.03), (.010, .060, .03), (.029, .046, .12)): P = [(x, .078, .014), (x+a*l*.45, .078+l*.5, .020), (x+a*l, .078+l, .012)]; lisr(P, .0092, 'npe', F3(10, 8, 6), 4); boule(*P[-1], .0090, 'npe', (1, 1, .9), 10, 7); boule(P[-1][0], P[-1][1]+.002, .0195, .0058, 'nrs', (1, 1.2, .35), 8, 5)
    lisr([(.032, .020, .016), (.052, .045, .018), (.056, .072, .012)], .0105, 'npe', F3(10, 8, 6), 4); boule(.056, .073, .012, .0102, 'npe', (1, 1.1, .9), 10, 7)
    n = F3(26, 16, 10); nappe([[((r+.004*math.sin(y*90+t*2))*math.sin(t), y, .034+(y < -.05)*.012+(r*.80+.004*math.sin(y*70+t*3))*math.cos(t)) for t in np.linspace(pi, -pi, n)] for y, r in ((-.012, .034), (-.014, .038), (-.050, .038), (-.056, .050), (-.10, .060), (-.18, .060), (-.28, .064), (-.42, .068), (-.62, .072))], 'nbo', L=9)
def bout(x, y, z, m, e, c='nro', k=1.):   # une bouteille : le verre et ce qu'il y a dedans, l'étiquette, la capsule
    lathe(x, y, z, [(.030*k, 0), (.036*k, .006), (.037*k, .16*k), (.034*k, .185*k), (.016*k, .225*k), (.0135*k, .275*k), (.0155*k, .278*k), (.0155*k, .288*k), (0, .288*k)], m, F3(18, 10, 6), L=9); lathe(x, y, z+.055*k, [(.0372*k, 0), (.0378*k, .001), (.0378*k, .080*k), (.0372*k, .081*k)], e, F3(18, 10, 6), L=9); lathe(x, y, z+.284*k, [(.016*k, 0), (.017*k, .004), (.015*k, .014), (0, .015)], c, F3(14, 9, 6), L=9)
def boite(x, y, z, r, h, e): lathe(x, y, z, [(r*.97, 0), (r, .004), (r, h-.004), (r*.97, h), (r*.90, h-.003), (0, h-.003)], 'nal', F3(18, 11, 7), L=9); lathe(x, y, z+.010, [(r*1.004, 0), (r*1.012, .001), (r*1.012, h-.021), (r*1.004, h-.02)], e, F3(18, 11, 7), L=9)
def paquet(x, y, z, w, d, h, m, b='nbc', a=0):   # un paquet de gâteaux : le papier plié aux deux bouts, la bande
    with G.at(x, y, z, rz=a): bx(-w/2, w/2, -d/2, d/2, 0, h, m, .008, 9); bx(-w/2-.001, w/2+.001, -d/2-.0015, d/2+.0015, h*.30, h*.72, b, .004, 9); LOIN or [G.add([(s*w/2, -d*.42, h*.12), (s*w/2, d*.42, h*.12), (s*(w/2+.014), d*.36, h*.5), (s*(w/2+.014), -d*.36, h*.5)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], m, L=9) for s in S2]
def h_limo(): bout(0, 0, 0, 'nlm', 'nbc', 'nbl')
def h_oran(): bout(0, 0, 0, 'nog', 'nja', 'nog')
def h_gren(): bout(0, 0, 0, 'ngr', 'nbc', 'nro')
def h_beur(): paquet(0, 0, 0, .20, .062, .070, 'nja', 'nbc')
def h_gauf(): paquet(0, 0, 0, .19, .070, .095, 'nrs', 'nbc')
def h_made(): nappe([[(r*1.25*math.cos(t)*(1+.05*math.sin(t*5+z*60)), r*.62*math.sin(t), z) for t in np.linspace(0, 2*pi, F3(25, 15, 9))] for r, z in ((.050, 0), (.066, .012), (.070, .06), (.064, .115), (.040, .140), (.016, .150), (.030, .172), (.040, .182))], 'nma', L=9, double=True); bx(-.050, .050, -.0465, -.040, .034, .094, 'nbc', .004, 9); lisr([(.020*math.cos(t), .014*math.sin(t), .150) for t in np.linspace(0, 2*pi, 10)], .004, 'nro', 5, 1)
def h_garde():   # dans le repère de la pièce : la grande étagère du fond, celle de droite, et tout ce que maman a rangé
    e = lambda a: RG.uniform(-a, a); Z = (.10, .48, .86, 1.24, 1.60); A, B = .60, .93
    [bx(x-.022, x+.022, y-.022, y+.022, 0, 1.86, 'kbo', .004, 9) for x in (-.90, 0, .90) for y in (A+.03, B-.02)]; [bx(-.93, .93, A, B, z-.024, z, 'kb7', .004, 9) for z in Z]; [bx(-.93, .93, A-.008, A, z-.030, z+.004, 'kbo', .002, 9) for z in Z]
    [bx(x-.020, x+.020, y-.020, y+.020, 0, 1.86, 'kbo', .004, 9) for x in (.69, .90) for y in (-.60, .50)]; [bx(.66, .93, -.64, .58, z-.024, z, 'kb7', .004, 9) for z in Z]
    CO = ('nro', 'nja', 'nvt', 'nbl', 'nog')
    for q, (m, l) in enumerate((('nlm', 'nbl'), ('nog', 'nja'), ('ncl' if 0 else 'nma', 'nro'))):   # en bas : trois casiers de bois et leurs douze bouteilles
        x = -.60+q*.60; [bx(x-.25, x+.25, *y, z, z+.045, 'kb7', .003, 9) for y in ((A+.02, A+.034), (B-.03, B-.016)) for z in (.10, .165, .23)]; [bx(*sorted((x+s*.25, x+s*.236)), A+.02, B-.016, .10, .29, 'kb7', .003, 9) for s in S2]; [bout(x-.18+i*.12, A+.085+j*.085, .104, m, 'nbc', l, .92) for i in range(4) for j in range(3 if not LOIN else 1)]
    for i in range(F3(14, 14, 9)):   # les conserves et les confitures
        x = -.84+i*.125*(14/F3(14, 14, 9)); 
        if abs(x) < .05: continue
        if i % 7 < 4: [boite(x, A+.11+j*.11, .48+k*.115, .046, .11, CO[(i+j) % 5]) for j in (0, 1) for k in (0, 1)]
        else: [(lathe(x, A+.10+j*.11, .48, [(.036, 0), (.042, .006), (.042, .085), (.036, .095)], ('ngr', 'nog')[(i+j) % 2], F3(16, 10, 7), L=9), lathe(x, A+.10+j*.11, .573, [(.040, 0), (.041, .003), (.041, .016), (0, .018)], ('nro', 'nbc')[i % 2], F3(16, 10, 7), L=9)) for j in (0, 1)]
    for i in range(14):   # les boissons, au fond ; le devant est à portée de main
        x = -.84+i*.13; abs(x) < .05 or bout(x+e(.008), B-.085, .86, *(('nlm', 'nbc', 'nbl'), ('nog', 'nja', 'nog'), ('ngr', 'nbc', 'nro'), ('nma', 'nro', 'nro'))[(i//2) % 4], k=1.05)
    x = -.80   # les gâteaux
    for i in range(8):
        w = .19; m = ('nja', 'nrs', 'nbl', 'nvt', 'nro', 'nja', 'nrs', 'nog')[i]
        for k in range(3): paquet(x+e(.006), B-.075, 1.24+k*.078, w, .07, .074, m, 'nbc', e(.05))
        x += .222
    for q, (x, r, h, m) in enumerate(((-.74, .085, .16, 'nbl'), (-.52, .075, .12, 'nro'), (-.30, .09, .19, 'nja'))): boite(x, .77, 1.60, r, h, m)   # les boîtes en fer, un carton, le sucre
    carton(.30, .77, 1.60, .36, .26, .20, .08); [bx(.62+i*.075, .688+i*.075, .70, .82, 1.60, 1.76, 'nbc', .006, 9) for i in range(4)]
    for z, t in ((.10, 0), (.48, 1), (.86, 2), (1.24, 3), (1.60, 1)):   # à droite
        for i in range(8):
            y = -.55+i*.145
            if t == 0: bout(.80, y, z, 'nma', 'nro', 'nro', 1.12); bout(.88, y+.05, z, 'nma', 'nro', 'nro', 1.12)
            if t == 1: [boite(.80, y, z+k*.10, .052, .095, CO[(i+k+int(z*3)) % 5]) for k in ((0, 1) if z < 1.5 else (0,))]
            if t == 2: bout(.79+.05*(i % 2), y, z, *(('nog', 'nja', 'nog'), ('nlm', 'nbc', 'nbl'))[i % 2])
            if t == 3 and i % 2 == 0: [paquet(.80, y+.05, z+k*.072, .20, .16, .068, ('nro', 'nbl', 'nvt', 'nja')[(i//2+k) % 4], 'nbc', pi/2+e(.06)) for k in range(4)]
    nappe([[((.20+.03*math.sin(t*3))*k*math.cos(t)-.70, (.17+.02*math.sin(t*4+1))*k*math.sin(t)+.34, z) for t in np.linspace(0, 2*pi, F3(29, 18, 11))] for k, z in ((.80, 0), (1, .05), (1.02, .22), (.86, .36), (.60, .43), (.72, .47))], 'kc1', L=9, double=True); [boule(-.70+e(.09), .34+e(.08), .40+e(.02), .036, 'npe', (1.2, 1, .9), 9, 6) for _ in range(9)]   # le sac de pommes de terre
    tube([(-.60, .42, 2.08), (.40, .42, 2.08)], .008, 'kru', 7, L=9)
    for i, x in enumerate((-.46, -.32, -.18)): lisr([(x, .42, 2.08), (x, .42, 1.96)], .003, 'kad', 5, 1); lathe(x, .42, 1.70+.02*i, [(0, 0), (.018, .004), (.027, .03), (.029, .12), (.027, .21), (.016, .245), (0, .25)], 'ngr' if i == 1 else 'nma', F3(14, 9, 6), L=9); [lathe(x, .42, 1.75+.02*i+k*.055, [(.0285, 0), (.0305, .003), (.0285, .006)], 'nbc', F3(14, 9, 6), L=9) for k in range(3)]   # les saucissons
CACHE = ['matelas', 'carton', 'armoire', 'vantail', 'bache', 'tonneau', 'couvercle', 'malle', 'couvmalle', 'planche', 'rideau', 'tissu', 'pnav', 'gcad', 'ganse', 'gcle', 'gmain', 'garde', 'limo', 'oran', 'gren', 'beur', 'gauf', 'made']
def dedans():
    for i, (r, (ax, c, v), etat, k) in enumerate(PIECES):
        cx, cy = (r[0]+r[2])/2*C, (r[1]+r[3])/2*C; vers = 1 if (ax == 'x' and c == r[2]) or (ax == 'y' and c == r[3]) else -1; rz = {('x', 1): pi/2, ('x', -1): -pi/2, ('y', -1): 0, ('y', 1): pi}[ax, vers]
        if k:
            with G.at(cx, cy, 0, rz=rz): pile(k)
        porte(ax, c, v, etat, NUMS[i], vers)
NUMS = [str(n) for n in (14, 12, 9, 15, 13, 21, 23, 20, 24, 25, 31, 33, 28, 30, 34, 36, 32, 38, 41, 43, 45, 42, 44, 7, 5, 3, 47, 48, 50)]
def escaliers():
    for nom, r, d in ESC:
        S = cas(r); a = {(0, -1): ((r[0]+r[2])/2, r[3]), (-1, 0): (r[2], (r[1]+r[3])/2), (1, 0): (r[0], (r[1]+r[3])/2)}[d]
        murs_zone(S, [], HE, .75, [a]); n = 6; hm = 1.05/n
        with G.at(a[0]*C, a[1]*C, 0, rz=math.atan2(d[1], d[0])):
            for i in range(n):   # les marches de béton
                x, z = .12+i*.28, (i+1)*hm; X = np.linspace(-C+TM, C-TM, F3(11, 7, 4)); u = [.009*math.exp(-(t/.28)**2) for t in X]; nappe([[(x, t, z-hm) for t in X], [(x-.02, t, z-.03-w) for t, w in zip(X, u)], [(x-.025, t, z-.008-w) for t, w in zip(X, u)], [(x-.012, t, z-w) for t, w in zip(X, u)], [(x+.29, t, z-w*.6) for t, w in zip(X, u)]], 'kpl', vers=(-1, 0, 1), L=9, ang=40) if 0 else nappe([[(x, t, z-hm) for t in X], [(x-.02, t, z-.03-w) for t, w in zip(X, u)], [(x-.025, t, z-.008-w) for t, w in zip(X, u)], [(x-.012, t, z-w) for t, w in zip(X, u)], [(x+.29, t, z-w*.6) for t, w in zip(X, u)]], 'kpl', vers=(-1, 0, 1), L=9)
            G.add([(.12+n*.28, -C+TM, n*hm), (5*C, -C+TM, n*hm), (5*C, C-TM, n*hm), (.12+n*.28, C-TM, n*hm)], [np.array([[0, 1, 2, 3]])], 'kpl', L=9)
            G.add([(0, -C, HC), (0, C, HC), (0, C, HE), (0, -C, HE)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'kp0', L=9); G.add([(0, -C, HE), (5*C, -C, HE), (5*C, C, HE), (0, C, HE)], [np.array([[3, 2, 1, 0], [0, 1, 2, 3]])], 'kp0', L=9)
            tube([(.1, C-TM-.06, 1.0), (1.75, C-TM-.06, 2.0), (3.2, C-TM-.06, 2.0)], .020, 'kbo', 8, L=9)   # la main courante
        ax, c, v, w = {(1, 0): ('x', r[2], a[1], -1), (-1, 0): ('x', r[0], a[1], 1), (0, -1): ('y', r[1], a[0], 1)}[d]   # en haut, la porte qui donne dans la cage d'escalier
        with G.at(0, 0, 1.05): porte(ax, c, v, 'c', nom, w)
    # la lettre de l'escalier et sa flèche, à la brosse, sur le mur
    pinceau('F', 0, 1.25, .34, lambda u, z, e: (TM+.022, -1.6*C+u, z), .034); pinceau('H', 0, 1.25, .34, lambda u, z, e: (36.2*C-u, 22*C-TM-.022, z), .034); pinceau('< F', 0, 1.35, .22, lambda u, z, e: (6*C-TM-.022, 12*C-u, z), .028) if 0 else pinceau('G >', 0, 1.42, .22, lambda u, z, e: (1.0*C+u, 13*C-TM-.022, z), .028); pinceau('< G', 0, 1.42, .22, lambda u, z, e: (5*C+u, 26*C-TM-.022, z), .028); pinceau('H >', 0, 1.42, .22, lambda u, z, e: (8.5*C+u, 26*C-TM-.022, z), .028)
def tout(loin):
    global LOIN, RG
    LOIN = loin; RG = np.random.default_rng(23); sculpt.FIN = 1.; G.objet('b_ca'); S = sorted({q for r in COUL for q in cas(r)}); P = [p[1] for p in PIECES]
    murs_zone(S, P, HC, .52, [(2, -1), (4, 25), (36, 20)]); sols(S)
    for r, p, e, k in PIECES:   # (derrière un cadenas, on ne voit rien : pas de pièce)
        if e != 'c': murs_zone(cas(r), [p], HC, .10); sols(cas(r))
    vider(); escaliers(); vider(); dedans(); tuyaux(); G.objet('b_h')
    for i, n in enumerate(CACHE):
        with G.at(i*3., 0, 0): globals()['h_'+n]()
    vider(); G.objet('b_ca'); fils(); [ampoule(x*C, y*C) for x, y, _ in LUM]; G.objet('lum_ca'); [verre_a(x*C, y*C) for x, y, _ in LUM]
if __name__ == '__main__':
    t1 = time.time(); tout(False); _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in ('b_ca', 'b_h', 'lum_ca')}; bois = np.array([q['tex'] == 'bois' for q in MAT.values()])
    def fil(D): k = bois[D['M']]; D['U'][k] = D['U'][k][:, ::-1]   # le fil du bois, dans le sens de la matière « veine »
    def bord(D):   # l'enduit : sa marge, sommet par sommet, dans L
        L_ = np.zeros((len(D['V']), 3)); im = {n: i for i, n in enumerate(MAT)}
        for n, h, q in (('kp1', HC, .52), ('kp2', HC, .10), ('kp3', HE, .75)):
            if n in im: k = D['M'] == im[n]; L_[k] = np.clip(masque(*D['V'][k].T, h, q)*.5+.5, 0, 1)[:, None]
        D['L'] = L_
    [fil(D) for D in D0.values()]; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t1), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/caves_fgh.pkl'
    if MOB: [copier(D0[q], pickle.load(open(TMP, 'rb'))[q]) for q in ('b_ca', 'b_h')]; bord(D0['b_ca']); D0['b_h']['L'] = np.zeros((len(D0['b_h']['V']), 3))
    else:
        scene(); fond((1, 1, 1), 0); o, D = poser('b_ca'); fil(D); [lampe((x*C, y*C, 1.80), 80*k, (1, 1, 1), .05) for x, y, k in LUM]
        for r, (ax, c, v), e, k in PIECES:   # derrière les portes, il ne reste que ce qui passe du couloir, et un peu de jour gris d'un soupirail
            e == 'n' and lampe(((r[0]+r[2])/2*C, (r[1]+r[3])/2*C-.1, 1.80), 75, (1, 1, 1), .05); e in 'oga' and lampe(((r[0]+r[2])/2*C, (r[1]+r[3])/2*C, 1.35), 30, (1, 1, 1), .22)
        for nom, r, d in ESC: lampe(((r[0]+r[2])/2*C+d[0]*.9, (r[1]+r[3])/2*C+d[1]*.9, 2.75), 60, (1, 1, 1), .25)
        c_ = bpy.context.scene.cycles; c_.max_bounces = 5; c_.diffuse_bounces = 4; c = cuire(o, SPP); print('cuit', round(time.time()-t1), 's', flush=True); c = remplir(D, c); J = lisse(D, c, r=.05).mean(1, keepdims=True); print(np.percentile(J, [2, 25, 50, 75, 98]).round(4)); J = 2.5*(1-np.exp(-J*.55))+.012; D['J'] = np.repeat(J, 3, 1); bord(D); D0['b_ca'] = D
        scene(); fond((1, 1, 1), .9); o, D = poser('b_h'); fil(D); bpy.ops.mesh.primitive_plane_add(size=80, location=(15, 0, -.002)); c = cuire(o, SPP); c = remplir(D, c); J = lisse(D, c, r=.03).mean(1, keepdims=True); print('cachettes', np.percentile(J, [2, 25, 50, 75, 98]).round(3)); J = J/np.percentile(J, 90); D['J'] = np.repeat(np.clip(J, .03, 1.2), 3, 1); D['L'] = np.zeros((len(D['V']), 3)); D0['b_h'] = D
        pickle.dump(D0, open(TMP, 'wb'))
    def part(D, k):   # les triangles choisis, et leurs sommets
        T = D['T'][k]; u, inv = np.unique(T, return_inverse=True); return {a: (inv.reshape(-1, 3) if a == 'T' else b[u] if hasattr(b, '__len__') and len(b) == len(D['V']) else b) for a, b in D.items()}
    D = D0.pop('b_ca'); c = D['V'][D['T']].mean(1)/C; Z = np.zeros(len(c), int)-1; ZN = []   # une zone par pièce, par escalier, par bout de couloir : le jeu ne dessine que ce qu'on peut voir
    for n, q in [(f'p{i}', p[0]) for i, p in enumerate(PIECES) if p[2] != 'c']+[(f'e{i}', e[1]) for i, e in enumerate(ESC)]: k = (Z < 0) & (c[:, 0] > q[0]) & (c[:, 0] < q[2]) & (c[:, 1] > q[1]) & (c[:, 1] < q[3]); Z[k] = len(ZN); ZN.append(n)
    CO = [(-1, -8, 3, -1), (-1, -1, 3, 6), (-1, 6, 3, 13.2), (3, 10, 7, 14), (3, 13, 11, 19), (3, 19, 7, 27), (7, 23, 15, 31), (15, 23, 23, 27), (19, 19, 23, 23), (23, 19, 31, 23), (31, 19, 43, 23)]
    for i, q in enumerate(CO): k = (Z < 0) & (c[:, 0] > q[0]) & (c[:, 0] <= q[2]) & (c[:, 1] > q[1]) & (c[:, 1] <= q[3]); Z[k] = len(ZN); ZN.append(f'c{i}')
    Z[Z < 0] = len(ZN)-1; D0.update({n: part(D, Z == i) for i, n in enumerate(ZN) if (Z == i).any()}); H = D0.pop('b_h'); c = H['V'][H['T']].mean(1); D0.update({'h_'+n: part(H, np.round(c[:, 0]/3) == i) for i, n in enumerate(CACHE)})
    for i, n in enumerate(CACHE): D0['h_'+n]['V'] = D0['h_'+n]['V']-V3((i*3., 0, 0))
    print({n: len(d['T']) for n, d in D0.items()})
    D0['lum_ca'].update(J=np.full((len(D0['lum_ca']['V']), 3), 1.), L=np.zeros((len(D0['lum_ca']['V']), 3))); [q.update(tex='veine') for q in MAT.values() if q['tex'] == 'bois']; os.makedirs(OUT, exist_ok=True); f = f"{OUT}/caves_fgh{'-l' if MOB else ''}.bin"; ecrire(f, D0, {'dedans': 1}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t1), 's')

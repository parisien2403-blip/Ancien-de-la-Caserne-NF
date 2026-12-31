# Sous la caserne (10.655) : les caves de l'escalier O, tout en carré, aux murs presque noirs ; la porte de fer, la rambarde et le vide de 1,80 m ; puis les galeries de pierre
#   jusqu'à la gare du Nord : la fourche aux petites lampes, la salle basse aux piliers, la porte aux losanges, l'ossuaire et l'escalier de sortie ; d'après les souvenirs et les images du propriétaire du jeu
#   python dessous.py <dossier> [échantillons] [leger|compte]     Repère : x vers l'est, y vers le nord, z en haut (mètres) ; la cave garde la grille de 70 cm
import os; ICI0 = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI0+'/caves_fgh.py').read().split("def tout(loin)")[0])
from scipy.spatial import cKDTree
for n, c, t in (('gwa', '#a08a68', None), ('gfl', '#8a7450', None), ('gce', '#8f7c5e', None), ('gst', '#a8926e', None), ('gs2', '#97825f', None), ('gno', '#191715', None), ('gbl', '#cfc6b0', None), ('gos', '#b89a66', None), ('go2', '#a5854f', None), ('go3', '#8c6d3e', None), ('gtr', '#1c140c', None), ('gfe', '#4a3026', None), ('gf2', '#63402c', None), ('gco', '#a98c58', None), ('gal', '#9a9ea2', None), ('gro', '#8e1f1a', None), ('gvb', '#27503a', None), ('gmb', '#6b4a22', None), ('gpa', '#c4bda8', None), ('gjn', '#c9a23a', None), ('gbx', '#2f4f86', None), ('gra', '#4a4038', None), ('grq', '#a57a70', None), ('gci', '#e6dcc0', None), ('glm', '#ffdf9e', None)): mat(n, c, refl=.1, tex=t) if t else mat(n, c, refl=.1)
# ------------------------------------------------------------------ la cave O : un couloir en carré
COUL = [(0, 0, 16, 2), (0, 14, 16, 16), (0, 0, 2, 16), (14, 0, 16, 16), (11, 16, 13, 20)]; ESC = []
PIECES = [((3, 2, 6, 5), ('y', 2, 4.5), 'g', ('matelas', 'carton', 0)), ((7, 2, 10, 5), ('y', 2, 8.5), 'c', ()), ((11, 2, 14, 5), ('y', 2, 12.5), 'a', ('planche', 'armoire', 2)), ((2, 6, 5, 9), ('x', 2, 7.5), 'g', ('tonneau', 'bache', 1)), ((2, 10, 5, 13), ('x', 2, 11.5), 'c', ()),
    ((6, 11, 9, 14), ('y', 14, 7.5), 'g', ('rideau', 'malle', 3)), ((10, 11, 13, 14), ('y', 14, 11.5), 'c', ()), ((11, 6, 14, 9), ('x', 14, 7.5), 'g', ('carton', 'matelas', 0)), ((-3, 3, 0, 6), ('x', 0, 4.5), 'c', ()), ((-3, 9, 0, 12), ('x', 0, 10.5), 'g', ('armoire', 'planche', 1)),
    ((0, -3, 3, 0), ('y', 0, 1.5), 'c', ()), ((8, -3, 11, 0), ('y', 0, 9.5), 'c', ()), ((16, 3, 19, 6), ('x', 16, 4.5), 'g', ('bache', 'tonneau', 2)), ((16, 9, 19, 12), ('x', 16, 10.5), 'c', ()), ((3, 16, 6, 19), ('y', 16, 4.5), 'c', ())]
NUMS = ['4', '6', '8', '2', '1', '11', '13', '9', '3', '5', 'O', '7', '10', '12', '14']; CH['O'] = CH['0']
LUM = [(1.0, 1.0, .9), (8.2, 1, .8), (15, 2.6, .7), (15, 9, .8), (15, 15, .45), (5.4, 15, .8), (1, 12.6, .55), (1, 6.4, .8)]   # les ampoules : peu, et rien du côté de la porte de fer
def cave():
    S = sorted({q for r in COUL for q in cas(r)}); P = [p[1] for p in PIECES]+[('y', 20, 12)]; murs_zone(S, P, HC, .30); sols(S)
    for r, p, e, k in PIECES:
        if e != 'c': murs_zone(cas(r), [p], HC, .05); sols(cas(r))
    vider()
    for i, (r, (ax, c, v), etat, k) in enumerate(PIECES):
        cx, cy = (r[0]+r[2])/2*C, (r[1]+r[3])/2*C; vers = 1 if (ax == 'x' and c == r[2]) or (ax == 'y' and c == r[3]) else -1; rz = {('x', 1): pi/2, ('x', -1): -pi/2, ('y', -1): 0, ('y', 1): pi}[ax, vers]
        if k:
            with G.at(cx, cy, 0, rz=rz):
                pile(k)
                for j, q in enumerate(k[:2]):
                    with G.at((-1, 1)[j]*.475, .95-dict(matelas=.62, planche=.58, carton=.42, armoire=.27, bache=.46, tonneau=.42, malle=.32, rideau=.28)[q], 0):
                        globals()['h_'+q](); q == 'armoire' and globals()['h_vantail']() if 0 else None
        porte(ax, c, v, etat, NUMS[i], vers)
    z = HC-.13; Lz = lambda P, r, m, e, z: lisr([(x*C+ex*e, y*C+ey*e, z) for x, y, ex, ey in P], r, m, F3(10, 7, 5), 1)
    Lz([(0, 0, 1, 1), (16, 0, -1, 1), (16, 16, -1, -1), (0, 16, 1, -1), (0, 0, 1, 1)], .034, 'kfo', .16, z); Lz([(0, 0, 1, 1), (16, 0, -1, 1), (16, 16, -1, -1), (0, 16, 1, -1), (0, 0, 1, 1)], .055, 'kfe', .27, HC-.17); Lz([(11, 16, 1, -1), (11, 20, 1, 0)], .034, 'kfo', .16, z)
    lisr([(x*C, y*C, HC-.05) for x, y in ((1, 1), (15, 1), (15, 15), (1, 15), (1, 1))], .005, 'kci', 5, 1); [ampoule(x*C, y*C) for x, y, _ in LUM]
    pinceau('O', 0, 1.25, .40, lambda u, z, e: (3.2*C+u, TM+.022, z), .036)
    for x, y in ((3.4, .35), (12.2, 15.6), (.4, 9.0), (15.6, 6.4)): dechets(x*C, y*C, 0, 4)
# ------------------------------------------------------------------ les galeries : l'union de pièces et de couloirs, en plan
Z0 = -1.80; YL = 15.55
RECTS = [(7.93, 13.93, 8.87, 15.2), (6.6, 14.12, 10.2, 19.0), (1.5, 39.5, 16., 49.), (8.20, 53.0, 9.30, 54.6), (11.15, 108., 12.85, 114.4)]
CAPS = [((8.4, 18), (8.2, 22), .95), ((8.2, 22), (8.7, 27.2), .95), ((8.7, 27.2), (6.2, 30.2), .92), ((6.2, 30.2), (4.6, 34), .90), ((4.6, 34), (4.7, 40.2), .95), ((8.7, 27.2), (11.3, 30.2), .92), ((11.3, 30.2), (13.2, 34), .90), ((13.2, 34), (13., 40.2), .95), ((13.2, 34.), (16.2, 35.0), .85),
    ((8.75, 48.4), (8.75, 53.2), .92), ((8.75, 54.4), (8.75, 63.5), 1.20), ((8.75, 63.5), (12., 69.), 1.20), ((12., 69.), (12., 69.01), 2.5), ((12., 69.), (12., 78.), 1.20), ((12., 78.), (12., 82.8), .90), ((12., 104.6), (12., 108.6), .90)]   # entre les deux : la grande grotte (repaire.py)
PIL = [(x, y) for x in (4.6, 8.75, 12.9) for y in (42.6, 46.)]; RP = .43
LG = [(6.95, 18.7, 1.2), (9.3, 21.3, .8), (7.55, 24.2, .8), (9.5, 26.2, .8), (8.75, 29.4, 1.), (5.95, 28.9, .7), (4.05, 32.8, .8), (5.4, 35.6, .8), (3.95, 38.2, .8), (12.3, 29.6, .7), (12.35, 33.2, .8), (13.9, 36.6, .8), (12.3, 39., .7), (16.5, 35.3, .8),
    (2.0, 40.1, 1.1), (15.5, 40.1, 1.), (2.0, 48.4, 1.), (15.5, 48.4, 1.1), (8.75, 42.0, 1.1), (8.75, 46.7, 1.1), (4.6, 44.9, .8), (12.9, 43.7, .8), (7.98, 50.8, .8), (8.05, 52.9, 1.1), (9.45, 52.9, 1.1),
    (7.75, 55.6, 1.), (9.75, 58.2, 1.), (7.75, 60.8, 1.), (9.6, 63.2, 1.), (9.6, 67.0, 1.), (13.9, 67.6, 1.1), (10.1, 70.4, 1.1), (13., 72.9, 1.), (11., 75.6, 1.), (12.75, 77.6, .9), (11.25, 80.6, .8), (12.75, 107.6, 1.), (11.4, 105.5, 1.1)]   # les petites lampes, posées par terre
LH = [(12., 113.7, 2.75, .42), (8.4, 15.0, 2.1, .5)]   # la sortie, le palier
def sdf(x, y):
    d = np.full(np.shape(x), -9.)
    for a, b, c, e in RECTS: d = np.maximum(d, np.minimum(np.minimum(x-a, c-x), np.minimum(y-b, e-y)))
    for (ax, ay), (bx_, by), r in CAPS: ux, uy = bx_-ax, by-ay; t = np.clip(((x-ax)*ux+(y-ay)*uy)/(ux*ux+uy*uy), 0, 1); d = np.maximum(d, r-np.hypot(x-ax-ux*t, y-ay-uy*t))
    return d+.05*nz(x, y, 7, .5)*np.clip((y-19)/2, 0, 1)*(1-((y > 52.2) & (y < 55)))*(y < 107.5)
marche = lambda y: np.clip(np.floor((y-108.6)/.29)+1, 0, 15)*.18
def zc(x, y, d):
    s = np.clip(d/.75, 0, 1); s = s*s*(3-2*s); h = Z0+1.92+.34*s+.03*nz(x, y, 4, 1.1); h = np.where((y > 39.7) & (y < 48.8) & (x > 1.6) & (x < 15.9), Z0+2.26+.10*np.minimum(1, s)+.03*nz(x, y, 4, 1.1), h); h = np.where((y > 54.7) & (y < 78), Z0+2.10+.45*s+.03*nz(x, y, 4, 1.1), h)
    h = np.where((np.hypot(x-12, y-69) < 2.7), Z0+2.2+.8*np.clip((2.6-np.hypot(x-12, y-69))/2, 0, 1), h); h = np.where(y < 19.05, 2.30+.15*s, h); h = np.where(y < 14.10, 1.93, h); return np.where(y > 108, Z0+2.25+np.clip((y-108.3)/.29*.18, 0, 2.7)+.05*s, h)
WS = [[], []]; YG = (82.35, 105.25)   # les galeries s'ouvrent là sur la grotte
def galeries():
    p = F3(.14, .235, .4); xs = np.arange(1., 17.6, p); ys = np.arange(13.7, 114.8, p); X, Y = np.meshgrid(xs, ys, indexing='ij'); K = sdf((X[:-1, :-1]+X[1:, 1:])/2, (Y[:-1, :-1]+Y[1:, 1:])/2) > 0; ym = (Y[:-1, :-1]+Y[1:, 1:])/2; K &= ~((ym > YG[0]) & (ym < YG[1])); no = np.zeros_like(X, int); I, J = np.nonzero(K); F = np.stack([np.stack([I+a, J+b], 1) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))], 1)
    idx = np.full(X.shape, -1); u = np.unique(F.reshape(-1, 2), axis=0); idx[u[:, 0], u[:, 1]] = np.arange(len(u)); P = np.stack([X[u[:, 0], u[:, 1]], Y[u[:, 0], u[:, 1]]], 1); Q_ = idx[F[..., 0], F[..., 1]]
    E = np.concatenate([Q_[:, [i, (i+1) % 4]] for i in range(4)]); cle = {(a, b) for a, b in E.tolist()}; B = [(a, b) for a, b in E.tolist() if (b, a) not in cle]; bo = np.unique(np.array(B)); e = .004
    for _ in range(6): q = P[bo]; d = sdf(q[:, 0], q[:, 1]); g = np.stack([sdf(q[:, 0]+e, q[:, 1])-sdf(q[:, 0]-e, q[:, 1]), sdf(q[:, 0], q[:, 1]+e)-sdf(q[:, 0], q[:, 1]-e)], 1)/(2*e); g /= np.maximum(np.linalg.norm(g, axis=1), .4)[:, None]; P[bo] = q-np.clip(d, -p, p)[:, None]*g*.8*((q[:, 1] < YG[0]-.45) | (q[:, 1] > YG[1]+.45))[:, None]+np.c_[np.where((q[:, 1] > YG[0]-.45) & (q[:, 1] < YG[1]+.45), np.sign(q[:, 0]-12)*(.9-np.abs(q[:, 0]-12))*(np.abs(q[:, 0]-12) > .74), 0), 0*d]
    D = sdf(P[:, 0], P[:, 1]); D[bo] = 0; zf = Z0+.022*nz(P[:, 0], P[:, 1], 0, 1.2)+.010*nz(P[:, 0], P[:, 1], 3, 4)-.5*(P[:, 1] > 108.7); G.add(np.c_[P, zf], [Q_], 'gfl', L=9, ang=60); G.add(np.c_[P, zc(P[:, 0], P[:, 1], D)], [Q_[:, ::-1]], 'gce', L=9, ang=60)
    su = {}; [su.setdefault(a, []).append(b) for a, b in B]; nr = F3(14, 8, 4); V = []; f = []; vu = set()
    for a, b in B:   # les murs : on suit le bord, on garde la longueur parcourue pour l'appareil de pierre
        if (a, b) in vu: continue
        L_ = [a]; c = a; n = b
        while n is not None and (c, n) not in vu: vu.add((c, n)); L_.append(n); c, n = n, next((q for q in su.get(n, []) if (n, q) not in vu), None)
        q = P[L_]; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; t = zc(q[:, 0], q[:, 1], np.zeros(len(q))); t0 = np.gradient(q, axis=0); t0 /= np.linalg.norm(t0, axis=1)[:, None]+1e-9; no_ = np.c_[t0[:, 1], -t0[:, 0]]; k0 = len(V)
        for r in range(nr+1):
            z = (Z0-.08)+(t-Z0+.08)*r/nr; w = .014*nz(q[:, 0], q[:, 1], z, 2.2)*np.sin(pi*r/nr)
            for i in range(len(q)): V.append((*(q[i]+no_[i]*w[i]), z[i])); WS[0].append(V[-1]); WS[1].append((s[i], z[i]-Z0))
        m = len(q); f += [(k0+r*m+i, k0+(r+1)*m+i, k0+(r+1)*m+i+1, k0+r*m+i+1) for r in range(nr) for i in range(m-1) if not (YG[0]-.2 < (q[i, 1]+q[i+1, 1])/2 < YG[1]+.2 and abs(q[i, 0]+q[i+1, 0]-24) < 1.76) and not (q[i, 1]+q[i+1, 1] < 28.7 and max(abs(q[i, 0]-8.4), abs(q[i+1, 0]-8.4)) < .80)]   # (10.658 : derrière la porte de fer, pas de mur)
    G.add(np.array(V), [np.array(f)], 'gwa', L=9, ang=60)
def bloc(x0, x1, y0, y1, z0, z1, m='gst', b=.012): bx(x0, x1, y0, y1, z0, z1, m, b, 9)
def canette(x, y, z, m, a=0, plat=0):
    with G.at(x, y, z+(.033 if a else 0), rx=a, rz=RG.uniform(0, 6)): lathe(0, 0, 0, [(0, .002), (.024, 0), (.032, .008), (.032*(1-.25*plat), .055), (.032, .107), (.026, .118), (.024, .115), (0, .114)], m, F3(12, 8, 6), L=9)
def bouteille(x, y, z, m, a=0):
    with G.at(x, y, z+(.036 if a else 0), rx=a, rz=RG.uniform(0, 6)): lathe(0, 0, 0, [(0, .003), (.034, 0), (.036, .01), (.036, .17), (.015, .23), (.013, .28), (.016, .284), (.016, .292), (.011, .292)], m, F3(12, 8, 6), L=9)
def papier(x, y, z, m, t=.2, c=.02):
    n = F3(5, 3, 2); a = RG.uniform(0, 6); H = RG.uniform(0, c, (n, n)); nappe([[(x+(u*math.cos(a)-v*math.sin(a))*t, y+(u*math.sin(a)+v*math.cos(a))*t*.72, z+.006+H[i, j]) for j, v in enumerate(np.linspace(-.5, .5, n))] for i, u in enumerate(np.linspace(-.5, .5, n))], m, vers=(0, 0, 1), L=9, double=True)
def boulep(x, y, z, r, m): g_ = [[(x+r*math.sin(p)*math.cos(t)*RG.uniform(.8, 1.1), y+r*math.sin(p)*math.sin(t)*RG.uniform(.8, 1.1), z+r*.85+r*.85*math.cos(p)) for t in np.linspace(0, 2*pi, 7)] for p in np.linspace(.15, 3, 5)]; [q.__setitem__(-1, q[0]) for q in g_]; nappe(g_, m, L=9, double=True)
def dechets(x, y, z, n):
    for _ in range(n):
        a, b = x+RG.uniform(-.34, .34), y+RG.uniform(-.34, .34); t = RG.random(); zz = z+(zsol(a, b) if z == 0 else .02*float(nz(a, b, 0, 1.2)))
        if t < .28: canette(a, b, zz, ('gro', 'gal', 'gbx', 'gjn')[int(RG.random()*4)], 0 if RG.random() < .3 else pi/2, RG.random() < .4)
        elif t < .48: bouteille(a, b, zz, ('gvb', 'gmb')[int(RG.random()*2)], 0 if RG.random() < .35 else pi/2)
        elif t < .72: papier(a, b, zz, ('gpa', 'gpa', 'kk2')[int(RG.random()*3)], RG.uniform(.14, .34))
        else: boulep(a, b, zz, RG.uniform(.02, .045), ('gpa', 'gjn', 'gro')[int(RG.random()*3)])
        for _ in range(F3(3, 1, 0)): c, d = a+RG.uniform(-.2, .2), b+RG.uniform(-.2, .2); lisr([(c, d, zz+.005), (c+RG.uniform(-.02, .02), d+RG.uniform(-.02, .02), zz+.005)], .0038, 'gci', 5, 1)   # les mégots
def gravats(x, y, n, r=.35):
    for _ in range(n if not MOB else n//3): a, b, k = x+RG.normal()*r, y+RG.normal()*r, RG.uniform(.015, .07); d = sdf(np.array(a), np.array(b)); d > .05 and boule(a, b, Z0+k*.3, k, ('gst', 'gs2')[int(RG.random()*2)], (1, RG.uniform(.6, 1), .7), 6, 4)
def lampe_sol(x, y): lathe(x, y, Z0+.005, [(.045, -.02), (.045, .02), (.020, .035), (.018, .055)], 'gfe', F3(10, 7, 5), L=9)
def meubles():
    # le palier de pierre, la rambarde de fer rouillé
    bloc(6.55, 10.25, 14.05, YL, Z0-.05, -.012, 'gst', .015); [bloc(6.62+i*.60, 7.21+i*.60, YL-.33, YL+.035, -.10, .004, ('gst', 'gs2')[i % 2]) for i in range(6)]; [bloc(6.62+i*.60, 7.21+i*.60, 14.10+j*.375, 14.468+j*.375, -.10, 0, ('gs2', 'gst', 'gs2')[(i+j) % 3], .008) for i in range(6) for j in range(3)]
    for x in np.linspace(6.68, 10.12, 5): tube([(x, YL-.07, -.02), (x, YL-.07, 1.06)], .021, 'gfe', F3(9, 6, 5), L=9); lathe(x, YL-.07, .004, [(.055, 0), (.055, .008), (.03, .016)], 'gf2', F3(10, 6, 5), L=9)
    for z in (.36, .70, 1.06): tube([(6.62, YL-.07, z), (10.18, YL-.07, z)], .017 if z < 1 else .024, 'gfe' if z < 1 else 'gf2', F3(9, 6, 5), L=9)
    # la porte de fer : son bâti
    for s in S2: bx(*sorted((8.4+s*.43, 8.4+s*.505)), 13.84, 14.16, 0, 1.99, 'gfe', .006, 9)
    bx(7.9, 8.9, 13.84, 14.16, 1.92, 2.02, 'gfe', .006, 9)
    for s in S2: bx(*sorted((8.4+s*.47, 8.4+s*.95)), 14.02, 14.10, -.05, 2.25, 'gst', .004, 9)   # (10.658 : plus de jour de chaque côté du cadre)
    bx(7.5, 9.3, 14.02, 14.10, 1.97, 2.25, 'gst', .004, 9)
    for s in S2: bx(*sorted((8.4+s*.50, 8.4+s*.64)), 13.80, 13.875, 0, 2.26, 'gfe', .005, 9)   # la cornière, contre la brique
    bx(7.76, 9.04, 13.80, 13.875, 2.02, 2.26, 'gfe', .005, 9)
    # la salle basse : ses piliers en gros blocs, le tombeau-banc
    for i, (x, y) in enumerate(PIL):
        z = Z0-.04; j = 0
        while z < Z0+2.3: h = RG.uniform(.30, .44); r = RP+(.07 if z < Z0 or z+h > Z0+2.15 else RG.uniform(-.012, .012)); bloc(x-r, x+r, y-r, y+r, z, min(Z0+2.42, z+h-.006), ('gst', 'gs2')[(i+j) % 2], .02); z += h; j += 1
    bloc(7.75, 9.75, 43.95, 44.65, Z0-.02, Z0+.14, 'gs2', .02); bloc(7.88, 9.62, 44.04, 44.56, Z0+.14, Z0+.50, 'gst', .015); bloc(7.72, 9.78, 43.92, 44.68, Z0+.50, Z0+.62, 'gst', .025); [bloc(8.0+i*.54, 8.44+i*.54, 44.02, 44.05, Z0+.20, Z0+.44, 'gs2', .008) for i in range(3)]
    for x0, x1, y0, y1 in ((1.62, 2.02, 41.5, 43.4), (15.48, 15.88, 44.5, 46.6)): bloc(x0, x1, y0, y1, Z0+.36, Z0+.46, 'gst', .02); [bloc(x0+.03, x1-.05, y, y+.22, Z0-.02, Z0+.36, 'gs2', .015) for y in (y0+.15, y1-.37)]
    # la porte de l'ossuaire : les montants, les losanges noirs et blancs, le linteau
    for s in S2:
        a, b = sorted((8.75+s*.46, 8.75+s*.92)); z = Z0-.03; j = 0
        while z < Z0+1.85: h = .335; bloc(a, b, 52.92, 53.32, z, z+h-.005, ('gst', 'gs2')[j % 2], .012); z += h; j += 1
        cx = 8.75+s*.69; G.add([(cx-.17, 52.913, Z0+.16), (cx+.17, 52.913, Z0+.16), (cx+.17, 52.913, Z0+1.72), (cx-.17, 52.913, Z0+1.72)], [np.array([[0, 1, 2, 3]])], 'gno', L=9)
        for k in range(3): z = Z0+.42+k*.52; [G.add([(cx-w, 52.910-e, z), (cx, 52.910-e, z-h_), (cx+w, 52.910-e, z), (cx, 52.910-e, z+h_)], [np.array([[0, 1, 2, 3]])], m, L=9) for w, h_, m, e in ((.155, .245, 'gbl', 0), (.075, .118, 'gno', .002))]
        for zz in (.16, 1.72): bx(cx-.19, cx+.19, 52.895, 52.93, Z0+zz-.02, Z0+zz+.02, 'gbl', .003, 9)
    bloc(7.8, 9.7, 52.88, 53.36, Z0+1.86, Z0+2.32, 'gst', .015); bloc(7.76, 9.74, 52.84, 53.0, Z0+2.24, Z0+2.33, 'gs2', .012)
    # l'ossuaire : le pilier rond de la rotonde a son socle ; les cordons de pierre au-dessus des murs d'os (les os eux-mêmes sont posés par le jeu)
    lathe(12, 69, Z0-.02, [(.74, 0), (.74, .14), (.66, .18), (.60, .20)], 'gst', F3(28, 16, 10), L=9); lathe(12, 69, Z0+1.72, [(.60, 0), (.70, .05), (.70, .14), (.80, .20), (.80, .26), (.60, 1.3)], 'gst', F3(28, 16, 10), L=9)
    # l'escalier de sortie, la porte de service
    for k in range(15): bloc(11.10, 12.90, 108.6+k*.29-.02, 114.5 if k == 14 else 108.6+(k+1)*.29+.12, Z0+k*.18-(.05 if k else .1), Z0+(k+1)*.18, ('gst', 'gs2')[k % 2], .014)
    for s in S2: tube([(12+s*.78, 108.4, Z0+.95), (12+s*.78, 113.0, Z0+3.75), (12+s*.78, 114.2, Z0+3.75)], .018, 'gf2', F3(9, 6, 5), L=9)
    # (10.656) en bas, la porte de la grotte : ses montants de pierre et son linteau ; en haut, sous le trottoir, l'échelle de fer et le cadre de la trappe
    for a, b in ((10.95, 11.42), (12.58, 13.05)): bloc(a, b, 105.95, 106.38, Z0-.02, Z0+1.02, 'gst', .014); bloc(a+.02, b-.02, 105.97, 106.36, Z0+1.02, Z0+2.02, 'gs2', .014)
    bloc(10.95, 13.05, 105.93, 106.40, Z0+2.02, Z0+2.62, 'gst', .016)
    zz = Z0+2.7
    for s in S2: tube([(12+s*.24, 114.20, zz-.01), (12+s*.24, 114.20, zz+2.2)], .021, 'gf2', F3(10, 7, 5), L=9); [tube([(12+s*.24, 114.20, z), (12+s*.24, 114.42, z)], .012, 'gfe', 6, L=9) for z in (zz+.35, zz+1.8)]
    for k in range(7): tube([(11.76, 114.20, zz+.27+k*.29), (12.24, 114.20, zz+.27+k*.29)], .014, 'gal', F3(9, 6, 5), L=9)
    for a, b, c, d in ((11.38, 11.45, 112.98, 114.16), (12.55, 12.62, 112.98, 114.16), (11.38, 12.62, 112.98, 113.05), (11.38, 12.62, 114.09, 114.16)): bx(a, b, c, d, zz+2.10, zz+2.32, 'gfe', .006, 9)
    # le coin des squatteurs : un matelas, une caisse, des bougies
    with G.at(16.0, 35.15, Z0+.01, rz=.32): bx(-.95, .5, -.33, .33, .0, .13, 'kma', .04, 9); bx(-.92, -.55, -.24, .24, .13, .20, 'kms', .035, 9); nappe([[(x, .30-.62*v+.03*math.sin(x*9), .137+.02*math.sin(x*14+v*7)) for v in np.linspace(0, 1, F3(9, 6, 3))] for x in np.linspace(-.35, .52, F3(14, 8, 4))], 'kbl', vers=(0, 0, 1), L=9, double=True)
    carton(15.05, 34.35, Z0, .40, .30, .28, .3); [lathe(15.0+i*.09, 34.32+.05*(i % 2), Z0+.28, [(.018, 0), (.017, .05+.02*i), (.004, .056+.02*i), (.002, .07+.02*i)], 'gci', 8, L=9) for i in range(3)]
    for x, y, n in ((9.6, 17.6, 5), (7.0, 16.2, 4), (7.7, 21.2, 3), (9.3, 24.6, 4), (8.2, 28.9, 0), (5.2, 31.4, 4), (4.2, 36.4, 4), (12.0, 31.2, 5), (13.8, 34.9, 6), (12.6, 37.6, 4), (15.4, 34.7, 7), (2.4, 41.2, 5), (15.2, 47.9, 5), (9.6, 43.5, 4), (6.4, 48.4, 4), (11.3, 40.2, 4), (9.3, 51.6, 3), (12.5, 79.5, 5), (12.4, 106.6, 4)): dechets(x, y, Z0, n)
    for x, y, n in ((9.9, 18.6, 26), (8.75, 29.3, 30), (4.0, 33.4, 18), (13.9, 37.5, 22), (1.9, 47.5, 34), (15.6, 41.6, 26), (11.6, 80.9, 16), (7.9, 25.2, 14)): gravats(x, y, n)
    for x, y, a in ((9.75, 16.9, .2), (3.9, 37.3, 1.4), (14.9, 46.9, .5)):   # de vieilles planches
        with G.at(x, y, Z0+.02, rz=a): [bx(-.7+RG.uniform(-.1, .1), .7, -.09+i*.13, .03+i*.13, i*.012, .024+i*.012, ('kb6', 'kbo', 'kbg')[i], .004, 9) for i in range(3)]
    [lampe_sol(x, y) for x, y, _ in LG]
# ------------------------------------------------------------------ les pièces à part
def crane(e=1., m='gos'):   # un vieux crâne, sans mâchoire, usé par le temps ; le regard vers -y
    C_ = 'os_cr'
    if C_ not in CP:
        g = Glaise((-.09, -.115, -.09), (.09, .115, .10), F3(.0042, .006, .006)); g.ell((0, .018, .022), (.071, .088, .068), .01); g.ell((0, -.050, .004), (.056, .040, .050), .02); g.ell((0, -.066, -.042), (.036, .028, .030), .016); [g.ell((s*.050, -.052, -.022), (.018, .022, .012), .010) for s in S2]
        [g.ell((s*.029, -.092, -.002), (.0185, .030, .0165), .006, True) for s in S2]; g.cone((0, -.110, -.024), (0, -.080, -.030), .0105, .0085, .004, True); CP[C_] = g.peau(1)
    V, F = CP[C_]; cle = ('cr', MOB)
    if cle not in CP: CP[cle] = reduire(V, F, 420 if not MOB else 120)
    V, F = CP[cle]; G.add(V*e, F, m, L=9, ang=80)
def panneau_os():   # un mètre de mur d'os : les têtes de fémur bien rangées, deux rangs de crânes
    R = np.random.default_rng(5); W, H = 1.0, 1.46; G.add([(-W/2, .055, 0), (W/2, .055, 0), (W/2, .055, H), (-W/2, .055, H)], [np.array([[0, 1, 2, 3]])], 'gtr', L=9); pz = F3(.052, .062, .1); rang = [(.55, 6), (1.16, 6)]; z = pz/2; k = 0
    while z < H:
        if any(abs(z-r) < .072 for r, _ in rang): z += pz*.3; continue
        n = int(W/pz)
        for i in range(n):
            x = -W/2+(i+.5+(.5 if k % 2 else 0))*W/n; x -= W*(x > W/2-.01); m = ('gos', 'gos', 'go2', 'go2', 'go3')[int(R.random()*5)]; y = R.uniform(-.014, .018); r = pz*.54; a = R.uniform(0, 3.14); dz = R.uniform(-.005, .005)
            if MOB: q = [(x+r*math.cos(t), y+.030, z+dz+r*math.sin(t)) for t in np.linspace(0, 2*pi, 6)[:-1]]+[(x, y-.012, z+dz)]; G.add(q, [np.array([[j, (j+1) % 5, 5] for j in range(5)])], m, L=9, ang=80)
            else:   # deux condyles, comme au genou
                for s in S2: cx, cz = x+s*r*.36*math.cos(a), z+dz+s*r*.36*math.sin(a); N_ = 6; q = [(cx+r*.72*math.cos(t), y+.034, cz+r*.72*math.sin(t)) for t in np.arange(N_)*2*pi/N_]+[(cx+r*.50*math.cos(t), y+.004, cz+r*.50*math.sin(t)) for t in np.arange(N_)*2*pi/N_]+[(cx, y-.010, cz)]; G.add(q, [np.array([[j, (j+1) % N_, N_+(j+1) % N_, N_+j] for j in range(N_)]), np.array([[N_+j, N_+(j+1) % N_, 2*N_] for j in range(N_)])], m, L=9, ang=85)
        z += pz*.90; k += 1
    for r, n in rang:
        for i in range(n):
            with G.at(-W/2+(i+.5)*W/n+R.uniform(-.006, .006), .045+R.uniform(-.008, .008), r+.006, rz=R.uniform(-.16, .16), ry=R.uniform(-.10, .10)): crane(1.02, ('gos', 'go2', 'gos')[i % 3])
    for i in range(7):   # sur le dessus, quelques-uns posés
        with G.at(-W/2+(i+.5)*W/7+R.uniform(-.03, .03), .09+R.uniform(-.02, .05), H+.058, rz=R.uniform(-.5, .5), rx=R.uniform(-.1, .1)): R.random() < .62 and crane(1., ('gos', 'go2')[i % 2])
def porte_fer():   # le battant : il pivote en x = 0, vers +x ; rivets, barres, volant de fermeture
    bx(0, .85, -.022, .022, .012, 1.91, 'gf2', .004, 9)
    for z in (.10, .95, 1.80): bx(.015, .835, -.034, .034, z-.045, z+.045, 'gfe', .004, 9); [boule(x, s*.036, z, .011, 'gf2', (1, .6, 1), F3(8, 6, 5), F3(5, 4, 3)) for x in np.linspace(.06, .79, 9) for s in S2]
    for x in (.05, .80): bx(x-.035, x+.035, -.030, .030, .05, 1.87, 'gfe', .004, 9)
    for s in S2: tube([(.72+.055*math.cos(t), s*.085, 1.12+.055*math.sin(t)) for t in np.linspace(0, 2*pi, 15)], .010, 'gal', 7, L=9); tube([(.72, s*.02, 1.12), (.72, s*.085, 1.12)], .012, 'gfe', 7, L=9); [tube([(.72, s*.085, 1.12), (.72+.055*math.cos(t), s*.085, 1.12+.055*math.sin(t))], .006, 'gal', 5, L=9) for t in (.5, 2.6, 4.7)]
    for z in (.3, 1.6): tube([(0, -.03, z-.06), (0, -.03, z+.06)], .016, 'gfe', 8, L=9)
def porte_grotte():   # (10.656) le battant de la grotte : de vieilles planches, trois pentures, un anneau ; il pivote en x = 0, vers +x
    for i in range(7): bx(i*.163+.004, i*.163+.159, -.026+RG.uniform(-.004, .004), .026, .02+RG.uniform(0, .015), 1.99-RG.uniform(0, .012), ('kb6', 'kbo', 'kbg')[i % 3], .006, 9)
    for z in (.28, 1.02, 1.74):
        bx(.0, 1.02, -.036, .036, z-.032, z+.032, 'gf2', .004, 9); [boule(x, s*.037, z, .013, 'gfe', (1, .6, 1), F3(8, 6, 5), F3(5, 4, 3)) for x in np.linspace(.07, .95, 6) for s in S2]
        tube([(0, 0, z-.07), (0, 0, z+.07)], .022, 'gfe', 9, L=9)
    for s in S2: tube([(1.03+.055*math.sin(t), s*.055, 1.16+.055*math.cos(t)) for t in np.linspace(0, 2*pi, 17)], .009, 'gal', 7, L=9); bx(.98, 1.08, s*.030-.006, s*.030+.006, 1.17, 1.29, 'gf2', .003, 9)
def trappe():   # (10.656) un vantail de la trappe, vu d'en dessous : la tôle, les cornières, l'écharpe ; il pivote en x = 0
    bx(.0, .545, .0, 1.03, .0, .012, 'gf2', .002, 9)
    for a, b, c, d in ((.0, .035, 0, 1.03), (.51, .545, 0, 1.03), (.0, .545, 0, .035), (.0, .545, .995, 1.03), (.0, .545, .50, .53)): bx(a, b, c, d, -.045, .0, 'gfe', .003, 9)
    tube([(.03, .05, -.02), (.52, .49, -.02)], .012, 'gfe', 7, L=9); tube([(.46, .50, -.03), (.46, .50, -.12), (.46, .60, -.12), (.46, .60, -.03)], .010, 'gal', 7, L=9)
def corde():   # le nœud autour de la lisse, la corde qui pend, le tas au pied ; origine : en haut, sur la rambarde
    r = .0125
    for i in range(4): tube([(-.03+i*.021, .034*math.cos(t), .034*math.sin(t)) for t in np.linspace(0, 2*pi, F3(13, 9, 6))], r, 'gco', F3(7, 5, 4), L=9)
    P = [(.01, -.034, -.01), (.01, .04, -.08), (.012, .135, -.30)]+[(.012+.010*math.sin(i*1.3), .15+.006*math.cos(i), -.30-i*.24) for i in range(1, 11)]; lisr(P, r, 'gco', F3(8, 6, 4), F3(4, 2, 1))
    for i in range(5): z = -.62-i*.42; boule(.012+.010*math.sin((z+.3)/-.24*1.3), .152, z, .027, 'gco', (1, 1, 1.1), F3(10, 7, 5), F3(7, 5, 4))   # les nœuds, pour les pieds
    lisr([(.18*math.cos(t)*(1-.02*t), .22+.15*math.sin(t)*(1-.02*t), -2.82+.004*t) for t in np.linspace(0, 14, F3(48, 26, 14))], r, 'gco', F3(7, 5, 4), 1)
def rat():
    g = Glaise((-.05, -.13, -.002), (.05, .12, .09), .0035); g.ell((0, .045, .036), (.034, .055, .034), .01); g.ell((0, -.010, .036), (.028, .045, .028), .012); g.ell((0, -.062, .040), (.021, .036, .020), .012); g.cone((0, -.080, .036), (0, -.116, .029), .014, .0065, .008); [g.ell((s*.030, .050, .018), (.010, .024, .014), .008) for s in S2]
    V, F = reduire(*g.peau(2), F3(900, 420, 300)); G.add(V, F, 'gra', L=9, ang=80)
    for s in S2: boule(s*.018, -.052, .062, .0125, 'grq', (1, .35, 1), F3(9, 7, 5), F3(6, 5, 4)); boule(s*.0135, -.084, .046, .0036, 'gno', (1, 1, 1), 7, 5)
    boule(0, -.118, .029, .0045, 'grq', (1, 1, 1), 6, 4)
def ratq(): lisr([(0, 0, .0), (.006, .05, -.012), (-.006, .11, -.022), (.004, .17, -.026), (0, .215, -.024)], [.0072, .0058, .0044, .003, .0015], 'grq', F3(7, 5, 4), F3(4, 3, 2))
def ratp(): lisr([(0, .002, .0), (0, -.003, -.012), (0, .002, -.022)], [.0065, .0045, .003], 'gra', 6, 2); lisr([(0, .004, -.0225), (0, -.013, -.0235)], [.0036, .0022], 'grq', 5, 1)
APART = dict(h_os=panneau_os, h_crane=lambda: crane(), h_fer=porte_fer, h_corde=corde, h_porteg=porte_grotte, h_trappe=trappe, h_rat=rat, h_ratq=ratq, h_ratp=ratp)
if __name__ == '__main__':
    t1 = time.time(); sculpt.FIN = 1.; LOIN = False; RG = np.random.default_rng(23); G.objet('b_c'); cave(); RG = np.random.default_rng(31); G.objet('b_g'); galeries(); meubles(); vider(); G.objet('lum_c'); [verre_a(x*C, y*C) for x, y, _ in LUM]; [boule(x, y, Z0+.075, .021, 'glm', (1, 1, 1.15), F3(9, 6, 5), F3(7, 5, 4)) for x, y, _ in LG]
    for n, f in APART.items(): G.objet(n); f()
    vider(); _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]; NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t1), 's', flush=True)
    bois = np.array([q['tex'] == 'bois' for q in MAT.values()]); im = {n: i for i, n in enumerate(MAT)}; tr = cKDTree(np.array(WS[0])); SU = np.array(WS[1])
    def fil(D): k = bois[D['M']]; D['U'][k] = D['U'][k][:, ::-1]
    def marque(n, D):   # L : dans la cave, la marge de l'enduit ; dans les galeries, la nature de la surface (mur 1, sol .64, plafond .36, pierre de taille .16)
        L_ = np.zeros((len(D['V']), 3))
        if n == 'b_c':
            for m, q in (('kp1', .30), ('kp2', .05), ('kp3', .30)):
                if m in im: k = D['M'] == im[m]; L_[k] = np.clip(masque(*D['V'][k].T, HC, .30 if m != 'kp2' else .05)*.5+.5, 0, 1)[:, None]
        if n == 'b_g':
            for m, q in (('gwa', 1.), ('gfl', .64), ('gce', .36), ('gst', .16), ('gs2', .16)): L_[D['M'] == im[m]] = q
            k = D['M'] == im['gwa']; D['U'][k] = SU[tr.query(D['V'][k])[1]]
        D['L'] = L_
    [fil(D) for D in D0.values()]
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/dessous.pkl'
    if MOB: A_ = pickle.load(open(TMP, 'rb')); [d.setdefault('L', np.zeros((len(d['V']), 3))) for d in A_.values()]; [copier(D0[q], A_[q]) for q in NOMS if q != 'lum_c']
    else:
        for n in ('b_c', 'b_g'):
            scene(); fond((1, 1, 1), 0); o, D = poser(n); D0[n]['U'] = D['U'] if 0 else D0[n]['U']
            if n == 'b_c': [lampe((x*C, y*C, 1.80), 70*k, (1, 1, 1), .05) for x, y, k in LUM]; [e != 'c' and lampe(((r[0]+r[2])/2*C, (r[1]+r[3])/2*C, 1.35), 16, (1, 1, 1), .22) for r, _, e, k in PIECES]
            else: [lampe((x, y, Z0+.20), 26*k, (1, 1, 1), .06) for x, y, k in LG]; [lampe((x, y, z), 40*k, (1, 1, 1), .12) for x, y, z, k in LH]
            c_ = bpy.context.scene.cycles; c_.max_bounces = 6; c_.diffuse_bounces = 5; c = cuire(o, SPP); print(n, 'cuit', round(time.time()-t1), 's', flush=True); c = remplir(D, c); J = lisse(D, c, r=.06).mean(1, keepdims=True); print(np.percentile(J, [2, 25, 50, 75, 98]).round(4)); J = 2.5*(1-np.exp(-J*(.55 if n == 'b_c' else .8)))+.010; D['J'] = np.repeat(J, 3, 1); D['U'] = D0[n]['U'] if len(D0[n]['U']) == len(D['V']) else D['U']; D0[n] = D
        for n in APART:
            scene(); fond((1, 1, 1), 1.); o, D = poser(n); c = cuire(o, SPP); c = remplir(D, c); J = lisse(D, c, r=.01).mean(1, keepdims=True); J = J/np.percentile(J, 92); D['J'] = np.repeat(np.clip(J, .04, 1.1), 3, 1); D0[n] = D
        pickle.dump(D0, open(TMP, 'wb'))
    [marque(n, D) for n, D in D0.items()]; D0['lum_c']['J'] = np.full((len(D0['lum_c']['V']), 3), 1.)
    def part(D, k): T = D['T'][k]; u, inv = np.unique(T, return_inverse=True); return {a: (inv.reshape(-1, 3) if a == 'T' else b[u] if hasattr(b, '__len__') and len(b) == len(D['V']) else b) for a, b in D.items()}
    D = D0.pop('b_g'); y = D['V'][D['T']][:, :, 1].mean(1); CU = [0, 19., 28.5, 39.4, 49.2, 53.1, 64., 71.5, 78.5, 95, 130]; D0.update({f'g{i}': part(D, (y >= a) & (y < b)) for i, (a, b) in enumerate(zip(CU, CU[1:]))}); D = D0.pop('b_c'); c = D['V'][D['T']].mean(1)/C; k = (c[:, 0] > 8)*1+(c[:, 1] > 8)*2; D0.update({f'c{i}': part(D, k == i) for i in range(4)})
    print({n: len(d['T']) for n, d in D0.items()}); [q.update(tex='veine') for q in MAT.values() if q['tex'] == 'bois']; os.makedirs(OUT, exist_ok=True); f = f"{OUT}/dessous{'-l' if MOB else ''}.bin"; ecrire(f, D0, {'dedans': 1}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t1), 's')

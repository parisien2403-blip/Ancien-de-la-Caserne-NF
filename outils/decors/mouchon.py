# (10.610) « Chez Mouchon », la friterie en face de la caserne, rue du Faubourg-Poissonnière : la façade de briques aux joints clairs, le fronton blanc et ses lettres, les trois stores bleus, les boiseries jaunes, le perron ; d'après la photo d'un snack du Nord donnée par le joueur, remis en 1990 (tout est redessiné)
#   python mouchon.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade (10,68 m), -y devant (la rue), z en haut. p_mo (la façade), i_mo (la salle vue de la rue), lum_mo (ce qui brille)
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/pizzahut.py').read().split("\n# ---- la façade")[0])
def couleurs_mo():
    for n, c, k in (('mb1', '#7a3428', {}), ('mb2', '#8f4232', {}), ('mb3', '#66291f', {}), ('mb4', '#9c4c3a', {}), ('mjt', '#cfc2ab', {}), ('mgr', '#8b9094', dict(tex='taille', ech=2)), ('mbl', '#eee9dc', dict(tex='platre', ech=2)), ('mb0', '#fbf8ee', {}), ('mst', '#1f7fae', dict(refl=.1, rough=.5)), ('ms2', '#186a94', {}), ('mja', '#eda21c', dict(refl=.15, rough=.4)), ('mj2', '#c98410', {}), ('mbn', '#5a2a2c', {}), ('mte', '#1f7c8c', {}), ('mor', '#f6b93c', {}), ('mfe', '#1b1c20', dict(refl=.25, rough=.35)), ('mpb', '#8296b4', dict(refl=.2, rough=.4)), ('mpr', '#a02a22', {}), ('mpi', '#b3a994', dict(tex='taille', ech=2)),
        ('mta', '#e9bb52', dict(refl=.18, rough=.3)), ('mt2', '#cf9c38', {}), ('mcb', '#4aa3d0', dict(refl=.25, rough=.35)), ('mbo', '#d99a55', dict(refl=.15, rough=.4)), ('ma1', '#c8432c', {}), ('ma2', '#24589c', {}), ('ma3', '#e07a2a', {}), ('mju', '#f2b51c', dict(tex='platre', ech=2)), ('mgw', '#9a9896', dict(tex='platre', ech=2)), ('mpl', '#6a4830', dict(refl=.1, rough=.5)), ('mbu', '#1468b8', dict(refl=.2, rough=.35))): mat(n, c, tex=k.pop('tex', None), **k)
couleurs_mo()
HF, ZP, ZS, ZL = 4.10, .55, 1.05, 3.02; FEN = [(-4.60, -1.70), (1.70, 4.60)]; POR = (-.66, .66); SE = .30
def trous(z0, z1): return ([f for f in FEN] if z1 > ZS and z0 < ZL else [])+([POR] if z1 > 0 and z0 < ZL else [])
def brique_f(a, b, y, z0, z1, seed=5):   # l'appareil de briques, à joints clairs, percé des trois baies ; les pierres grises en harpe
    for u0, u1, v0, v1 in ((a, b, ZL, z1), (a, -4.6, z0, ZL), (-1.7, -.66, z0, ZL), (.66, 1.7, z0, ZL), (4.6, b, z0, ZL), (-4.6, -1.7, z0, ZS), (1.7, 4.6, z0, ZS)): quad_(u0, u1, y, v0, v1, 'mjt' if not LOIN else 'mb2')
    if LOIN: return
    l, h = (.232, .078) if not MOB else (.464, .156); R = np.random.default_rng(seed); n = int(round((z1-z0)/h)); h = (z1-z0)/n
    for j in range(n):
        za, zb = z0+j*h, z0+(j+1)*h; T = trous(za+.02, zb-.02); S = []; u = a
        for p, q in sorted(T): S.append((u, p)); u = q
        S.append((u, b))
        for p, q in S:
            u = a-(l/2 if j % 2 else 0); court = j % 2 == 0
            while u < q:
                w = l; u0, u1 = max(p, u+.006), min(q, u+w-.006); u1-u0 > .025 and quad_(u0, u1, y-.004-.004*R.random(), za+.006, zb-.006, ('mb1', 'mb2', 'mb3', 'mb1', 'mb4')[int(R.random()*5)]); u += w
def store(cx, w, t):   # le store en capote : le dessus en pente, les joues, le lambrequin et ses lettres
    z0, z1, d = 2.72, 3.36, .86; a, b = cx-w/2, cx+w/2; y = -.03
    nappe([[(x, y, z1) for x in np.linspace(a+.20, b-.20, 9)], [(x, y-d, z0+.26) for x in np.linspace(a, b, 9)]], 'mst', vers=(0, -.5, 1), L=9); nappe([[(x, y, z1-.01) for x in np.linspace(a+.20, b-.20, 3)], [(x, y-d, z0+.25) for x in np.linspace(a, b, 3)]], 'ms2', vers=(0, .5, -1), L=9); quad_(a, b, y-d, z0, z0+.265, 'mst'); G.add([(a, y-d+.004, z0), (b, y-d+.004, z0), (b, y-d+.004, z0+.26), (a, y-d+.004, z0+.26)], [np.array([[3, 2, 1, 0]])], 'ms2', L=9)
    for s, x, X in ((-1, a, a+.20), (1, b, b-.20)): p = [(x, y-d, z0), (x, y-d, z0+.26), (X, y, z1), (X, y, z0+.10)]; G.add(p, [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'ms2', L=9)
    LOIN or [lettres(q, cx+u, y-d-.003, z0+.075, .125, .002, 'mor', SAN) for q, u in t]
def facade_mo():
    A, B = -5.34, 5.34; bt(A, B, -.09, .30, 0, ZP, 'mbl', .012); bt(A, B, -.05, .30, ZP, ZP+.17, 'mgr', .006); LOIN or [bt(x-.004, x+.004, -.054, -.04, ZP, ZP+.17, 'mjt') for x in np.linspace(A+.9, B-.9, 9)]
    brique_f(A, B, -.02, ZP+.17, HF)
    for p, q in FEN+[POR]:   # les pierres grises des jambages, les tableaux
        for x, s in ((p, -1), (q, 1)):
            for z in (1.12, 2.02) if p != POR[0] else (.78, 2.02): bt(*sorted((x, x+s*.40)), -.035, .20, z, z+.34, 'mgr', .008)
        z0 = ZS if p != POR[0] else SE; ebras('x', .001, .24, p, q, z0, ZL, 'mb1', z0 > .5) if 0 else [bt(*sorted((x, x-s*.001)), -.02, .24, z0, ZL, 'mb2') for x, s in ((p, -1), (q, 1))]; bt(p, q, -.02, .24, ZL, ZL+.01, 'mb3')
    for p, q in FEN:   # la vitrine : le cadre jaune, le petit bois, l'appui blanc
        for a, b, c, d in ((p, p+.09, ZS, ZL), (q-.09, q, ZS, ZL), (p+.09, q-.09, ZS, ZS+.12), (p+.09, q-.09, ZL-.09, ZL)): bt(a, b, .04, .13, c, d, 'mja')
        bt(p-.14, q+.14, -.20, .05, ZS-.13, ZS, 'mb0', .015); bt(p-.10, q+.10, -.12, 0, ZS-.17, ZS-.13, 'mbl', .006)
    p, q = POR   # la porte vitrée, son imposte noire
    for a, b, c, d in ((p, p+.10, SE, ZL), (q-.10, q, SE, ZL), (p+.10, q-.10, 2.36, 2.48), (p+.10, q-.10, ZL-.07, ZL)): bt(a, b, .04, .14, c, d, 'mja')
    for a, b, c, d in ((p+.11, p+.20, SE+.02, 2.35), (q-.20, q-.11, SE+.02, 2.35), (p+.20, q-.20, SE+.02, SE+.17), (p+.20, q-.20, 2.24, 2.35)): bt(a, b, .06, .12, c, d, 'mj2')
    quad_(p+.10, q-.10, .09, 2.48, ZL-.07, 'qn3'); LOIN or (lettres('OUVERT', 0, .087, 2.62, .075, .001, 'mb0', SAN), lettres('11 H - MINUIT', 0, .087, 2.52, .075, .001, 'mor', SAN))
    LOIN or [tube([(.40, .06, 1.05), (.40, -.02, 1.09), (.40, -.02, 1.45), (.40, .06, 1.49)], .014, 'mfe', 6, L=9)]
    bt(-1.10, 1.10, -.86, .02, 0, .10, 'mpi', .02); bt(-1.12, 1.12, -.90, .0, .10, .15, 'mgr', .012); bt(-.80, .80, -.48, .04, .15, .25, 'mpi', .015); bt(-.82, .82, -.52, .10, .25, SE, 'mgr', .012); bt(p, q, 0, .30, .2, SE, 'mgr')
    for s in S2: lisr([(s*.84, -.03, 1.52), (s*.86, -.16, 1.50), (s*.86, -.20, 1.36), (s*.88, -.24, .98), (s*.96, -.50, .78), (s*1.02, -.72, .74), (s*1.03, -.74, .16)], .019, 'mfe', F3(8, 5, 4), F3(5, 3, 2))   # les mains courantes du perron
    # le fronton blanc
    with G.at(0, 0, -.165): fronton_mo()
    x = 5.20; lathe(x, -.10, .10, [(.045, 0), (.045, 3.95)], 'mpb', F3(10, 7, 5), L=9); lathe(x, -.10, 0, [(.052, 0), (.052, 1.35)], 'mpr', F3(10, 7, 5), L=9); [bt(x-.06, x+.06, -.155, 0, z, z+.04, 'mfe') for z in (1.35, 2.5, 3.7)]
    store(-3.15, 3.35, (('PAINS BAGNATS', -.80), ('AMÉRICAINS', .93))); store(0, 1.62, (('MERGUEZ', 0),)); store(3.15, 3.35, (('PAINS PIZZAS', -.88), ('HAMBURGERS', .86)))
def fronton_mo():
    bt(-4.75, 4.75, -.13, 0, 3.60, 4.20, 'mb0', .012); [bt(a, b, -.16, -.12, c, d, 'mbl', .008) for a, b, c, d in ((-4.75, 4.75, 3.60, 3.67), (-4.75, 4.75, 4.14, 4.20), (-4.75, -4.68, 3.67, 4.14), (4.68, 4.75, 3.67, 4.14), (-2.22, -2.18, 3.67, 4.14), (2.18, 2.22, 3.67, 4.14))]
    bande(-5.0, 5.0, [(.0, 4.17), (.16, 4.18), (.22, 4.205), (.28, 4.22), (.28, 4.25), (0, 4.26)], 'mbl'); [bt(*sorted((s*4.78, s*5.0)), -.16, 0, 3.98, 4.18, 'mbl', .02) for s in S2]
    for x in (-4.5, -2.2, 2.2, 4.5): tube([(x, -.26, 4.20), (x, -.42, 4.25), (x, -.56, 4.18)], .011, 'mfe', 5, L=9); lathe(x, -.58, 4.03, [(.10, 0), (.085, .06), (.03, .13), (.015, .16)], 'mfe', F3(12, 8, 6), L=9)
def enseigne_mo():
    lettres('FRITERIE', -3.46, -.13, 3.60, .31, .05, 'mbn', SAN, .92); lettres('CHEZ MOUCHON', 0, -.13, 3.59, .33, .06, 'mte', SAN, 1.); lettres('SANDWICHERIE', 3.47, -.13, 3.63, .222, .05, 'mbn', SAN, .99)
    [boule(x, -.58, 3.86, .045, 'qlu', nu=8, nv=5) for x in (-4.5, -2.2, 2.2, 4.5)]; LOIN or (quad_(-.20, .20, .056, 1.30, 1.44, 'mor'), lettres('OUVERT', 0, .053, 1.345, .062, .001, 'qn3', SAN))
def chaise_m(x, y, a, k=0):   # la chaise du snack : le tube bleu ciel, l'assise ronde de couleur, le dossier de bois courbé ; assis, on regarde vers -y local
    with G.at(x, y, 0, rz=a):
        lathe(0, 0, .425, [(.17, 0), (.195, .008), (.195, .032), (.17, .046), (0, .048)], ('ma1', 'ma2', 'ma3')[k % 3], F3(18, 11, 7), L=9); LOIN or lathe(0, 0, .408, [(.18, 0), (.18, .018)], 'mcb', F3(14, 9, 6), L=9)
        for s in S2:
            tube([(s*.13, -.13, .42), (s*.185, -.19, 0)], .013, 'mcb', F3(7, 5, 3), L=9); tube([(s*.19, .22, 0), (s*.165, .165, .43), (s*.165, .215, .80)], .013, 'mcb', F3(7, 5, 3), L=9)
        LOIN or [tube([(-.165, .175+q*.012, .52+q*.09), (.165, .175+q*.012, .52+q*.09)], .009, 'mcb', 5, L=9) for q in range(3)]
        P = [(.24*math.sin(t)*1., .245-.055*(1-math.cos(t))*2.2, .815) for t in np.linspace(-1.15, 1.15, F3(9, 6, 4))]; [nappe([[(p[0]*e, p[1]+o, .815+z) for p in P] for e, o, z in ((1, -.016, -.022), (1, -.016, .022), (1.04, .016, .022), (1.04, .016, -.022), (1, -.016, -.022))], 'mbo', vers=None, L=9, double=True)]
def table_m(x, y, w, d, k=0, net=0):   # le plateau jaune moucheté au chant de bois, le piètement bleu-gris ; w long : deux tables accolées
    n = 2 if w > 1 else 1; l = w/n
    for i in range(n):
        c = x-w/2+l*(i+.5); bx(c-l/2+.003, c+l/2-.003, y-d/2, y+d/2, .728, .760, 'mt2', .008, .7); bx(c-l/2+.012, c+l/2-.012, y-d/2+.010, y+d/2-.010, .758, .764, 'mta', .002, .7)
        for s in S2: tube([(c+s*(l*.30), y-d*.36, .02), (c+s*(l*.30), y+d*.36, .02)], .018, 'mcb', F3(6, 5, 3), L=9); bx(c+s*l*.30-.02, c+s*l*.30+.02, y-.03, y+.03, .02, .73, 'mcb', .008, 9)
    if LOIN or net: return
    y += 0 if n > 1 else .285; bx(x-.05, x+.05, y-.045, y+.045, .764, .86, 'mfe', .006, 9); bx(x-.043, x+.043, y-.038, y+.038, .85, .875, 'fbl' if 'fbl' in MAT else 'qbl', .003, 9); [lathe(x+q*.078, y+.01*q, .764, [(.024, 0), (.026, .10), (.012, .135), (.006, .17), (0, .172)], m, F3(10, 7, 5), L=9) for q, m in ((-1, 'qro'), (1, 'qja'))]
def salle_mo():   # vue de la rue : le devant de la salle, le comptoir au fond
    D = 3.6; z = SE; G.add([(-5.2, .24, z), (5.2, .24, z), (5.2, D, z), (-5.2, D, z)], [np.array([[0, 1, 2, 3]])], 'mpl', L=9); quad_(-5.2, 5.2, D, z, 3.30, 'mju'); nappe([[(x, y, 3.30) for x in (-5.2, 5.2)] for y in (.24, D)], 'qna', vers=(0, 0, -1), L=9)
    for s in S2: nappe([[(s*5.2, y, q) for y in (.24, D)] for q in (z, 3.30)], 'mgw' if s < 0 else 'mju', vers=(-s, 0, 0), L=9)
    with G.at(0, 0, z):
        bt(-3.6, 3.6, 2.7, 3.2, 0, 1.0, 'mbu'); bt(-3.65, 3.65, 2.62, 3.2, 1.0, 1.05, 'qme'); bt(-4.2, 4.2, 3.0, D, 1.70, 2.12, 'qme'); [quad_(-4.1+i*1.64, -2.52+i*1.64, 2.99, 2.14, 2.68, ('qbu', 'ma2')[i % 2]) for i in range(5)]; [quad_(-3.9+i*.80, -3.55+i*.80, 2.995, 1.74, 2.08, ('mor', 'qro', 'mcb')[i % 3]) for i in range(10)]
        for i, x in enumerate((-3.6, 3.2)): table_m(x, 1.35, 1.34, .72, i); [chaise_m(x+u*.33, 1.35+q*.62, 0 if q > 0 else pi, i+int(u)) for q in S2 for u in S2]
def feux_mo(): [boule(x, y, 2.45, .07, 'qlu', nu=8, nv=5) for x in (-3.6, -1.2, 1.2, 3.4) for y in (1.4,)]; [bt(-4.0+i*1.64, -2.62+i*1.64, 2.985, 2.99, SE+2.56, SE+2.60, 'qlu') for i in range(5)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    G.objet(N('p_mo')); facade_mo(); enseigne_mo(); G.objet(N('i_mo')); salle_mo(); G.objet(N('lum_mo')); feux_mo()
if __name__ == '__main__':
    tout(False); tout(True)
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    finition('mouchon', sols={}, vu=('i_mo', 'lum_mo'), r_l=.06, clair=.0)

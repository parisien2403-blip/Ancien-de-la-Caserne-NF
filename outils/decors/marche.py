# (10.552) Le marché de la rue Cadet, d'après photos : le grand étal de légumes sous sa toile verte, la rôtissoire et ses poulets, le banc du rôtisseur
#   python marche.py <dossier> [échantillons] [leger|compte|apercu]     Repère : l'étal centré, le client vers -y, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cadet.py').read().split("\ndef tout(loin)")[0])
for n, c, k in (('toi', '#1e6a4c', {}), ('toi2', '#17523b', {}), ('ray', '#f3f0e4', {}), ('inox', '#b9bec0', dict(metal=1, rough=.28)), ('inx2', '#7c8285', dict(metal=1, rough=.4)), ('ptl', '#b8672a', dict(rough=.35)), ('ptl2', '#8a4418', dict(rough=.4)), ('brai', '#ff8a3a', {}), ('rtr', '#a32222', {}), ('auba', '#4a2350', dict(rough=.3)), ('coug', '#4f7a34', dict(rough=.5)), ('pdt', '#b99a62', {}), ('poiv', '#c22a1e', dict(rough=.3)), ('ail', '#efe8d8', {}), ('bana', '#e8c43a', {}), ('cfr', '#e9e6d2', {}), ('ceps', '#7b5a3a', {})): mat(n, c, **k)
LE = 4.4
def etal():   # quatre mètres quarante : la jupe rayée vert et blanc, trois gradins de cagettes, la balance, les ardoises, la toile sur ses potences
    a, b = -LE/2, LE/2; n = 22
    for i in range(n): x = a+LE*i/n; nappe([[(x+LE/n*t, -.60-.012*math.sin(t*pi), z) for t in np.linspace(0, 1, F3(4, 3, 2))] for z in (.04, .74)], 'toi' if i % 2 else 'ray', vers=(0, -1, 0), L=9)
    for s in S2: nappe([[(s*LE/2, y, z) for y in (-.60, .50)] for z in (.04, .74)], 'toi', vers=(s, 0, 0), L=9)
    bt_(a, b, -.60, .50, .70, .74, 'boisf')
    T = [[('tomat', .044), ('coug', .034, (2.6, .9, .9)), ('caro', .028, (.8, 2.6, .8)), ('citr', .036), ('auba', .045, (1, 1.9, .9)), ('poiv', .046), ('pomr', .042), ('oran', .044)], [('pdt', .038), ('chou', .085, (1, 1, .7)), (('sala', 'salc'), .085, (1, 1, .7)), ('poiv', .044), ('ail', .030), ('pomv', .042), ('bana', .036, (2.6, .9, .9)), ('cfr', .085, (1, 1, .75))], [('pomv', .042), ('oran', .046), ('ceps', .034), ('tomat', .038), (('sala', 'salc'), .085, (1, 1, .7)), ('citr', .036), ('pdt', .040), ('pomr', .042)]]
    for r in range(3):
        y0, y1, z0, z1 = -.58+.36*r, -.24+.36*r, .74+.17*r, .87+.17*r
        if r: bt_(a+.03, b-.03, y0-.01, y1+.02, .74, z0, 'boisf')
        for k in range(8):
            w = (LE-.10)/8; x = a+.05+w*(k+.5); q = T[r][k]; m, rr, sc = q if len(q) == 3 else (q[0], q[1], (1, 1, 1)); cagette(x, w-.03, y0, y1, z0, z1); tas(x, w-.07, y0+.03, y1-.03, z0, z1, m, rr, sc)
            if not LOIN and (k+r) % 2 == 0: ardoise(x, y0-.015, z1+.03)
    for s in S2: tube([(s*(LE/2-.06), .52, 0), (s*(LE/2-.06), .52, 2.75)], .024, 'toi2', 6, L=9); tube([(s*(LE/2-.06), .52, 2.72), (s*(LE/2-.06), -1.05, 2.30)], .02, 'toi2', 6, L=9); tube([(s*(LE/2-.06), .50, 2.05), (s*(LE/2-.06), -.30, 2.50)], .016, 'toi2', 5, L=9)
    tube([(a+.06, -1.05, 2.30), (b-.06, -1.05, 2.30)], .02, 'toi2', 6, L=9); tube([(a+.06, .52, 2.72), (b-.06, .52, 2.72)], .02, 'toi2', 6, L=9)
    X = np.linspace(a-.05, b+.05, F3(13, 7, 3)); P = lambda t, dz: [[(x, .56-1.66*q, 2.76-.44*q-.05*math.sin(q*pi)*(1 if dz else 1)+dz) for x in X] for q in np.linspace(0, 1, F3(6, 4, 2))]; nappe(P(0, .01), 'toi', vers=(0, 0, 1), L=9); nappe(P(0, -.01), 'toi2', vers=(0, 0, -1), L=9)
    F = np.linspace(a-.05, b+.05, F3(89, 45, 12)); [nappe([[(x, -1.10-s*.004, 2.33-(0 if t == 0 else .17+.05*abs(math.sin((x-a)*pi/.4)))) for x in F] for t in (0, 1)], 'toi', vers=(0, -s, 0), L=9) for s in S2]
    if LOIN: return
    for x in (-1.5, 0, 1.5): tube([(x, .1, 2.60), (x, .1, 2.36)], .006, 'pneu_' if 'pneu_' in MAT else 'noir_', 4, L=9)
    for i, x in enumerate(np.linspace(a+.35, b-.35, 9)): bt_(x-.13, x+.13, -.86, -.85, 1.98, 2.20, 'craie' if i % 2 else 'ardo', .002); bt_(x-.08, x+.08, -.866, -.86, 2.05, 2.08, 'ardo' if i % 2 else 'craie', 0); bt_(x-.08, x+.02, -.866, -.86, 2.11, 2.14, 'ardo' if i % 2 else 'craie', 0); tube([(x, -.855, 2.20), (x, -.855, 2.37)], .003, 'noir_', 3, L=9)
    # la balance pendue, les sacs de papier, les cageots empilés au bout
    tube([(2.02, -.2, 2.52), (2.02, -.2, 2.0)], .008, 'inx2', 5, L=9); disque_y(2.02, -.2, 1.90, [(.13, 0), (.13, .05), (0, .055)], 'blanc_', 20); lathe(2.02, -.2, 1.42, [(0, 0), (.16, .02), (.20, .08), (.19, .08), (0, .035)], 'inox', 18, L=9); [tube([(2.02+q*.17, -.2, 1.49), (2.02, -.2, 1.80)], .004, 'inx2', 3, L=9) for q in S2]
    for k in range(5): bt_(LE/2+.08, LE/2+.62, -.35, .05, .02+.17*k, .16+.17*k, 'toi' if k % 2 else 'boisc')
    tas(LE/2+.35, .44, -.32, .02, .86, .87, 'caro', .028, (.8, 2.6, .8))
def ampoules():
    for x in (-1.5, 0, 1.5): lathe(x, .1, 2.22, [(0, 0), (.045, .03), (.05, .07), (.02, .13), (0, .14)], 'ampo', F3(10, 7, 5), L=9)
def poulet(x, y, z, k, a):   # à la broche : le corps doré, les cuisses, les ailes
    c, s = math.cos(a), math.sin(a); boule(x, y, z, .088*k, 'ptl', (1.25, 1, 1), F3(12, 8, 5), F3(8, 6, 4))
    if LOIN: return
    for q in S2: boule(x+.07*k, y+c*.075*k*q, z+s*.075*k*q, .042*k, 'ptl2', (1.4, 1, 1), 7, 5); tube([(x+.10*k, y+c*.08*k*q, z+s*.08*k*q), (x+.15*k, y+c*.055*k*q, z+s*.055*k*q)], [.022*k, .012*k], 'ail', 5, L=9); boule(x-.03*k, y+c*.09*k*q, z+s*.09*k*q, .030*k, 'ptl2', (1.3, 1, 1), 6, 4)
def rotissoire():   # la vitrine d'inox à six broches, sur son piètement, le bac à jus et ses pommes de terre ; la planche du rôtisseur à côté
    w = .72; bt_(-w, w, -.02, .46, 0, .55, 'rtr'); bt_(-w-.02, w+.02, -.06, .48, .55, .62, 'inox'); [bt_(s*w-.03, s*w+.03, -.04, .46, .62, 2.02, 'inox') for s in S2]; bt_(-w, w, .42, .46, .62, 2.02, 'inx2'); bt_(-w-.05, w+.05, -.10, .50, 2.02, 2.16, 'rtr'); bt_(-w-.06, w+.06, -.12, .50, 2.16, 2.20, 'inox')
    bt_(-w+.04, w-.04, -.02, .36, .64, .72, 'inx2'); tas(0, 1.3, .0, .34, .70, .71, 'pdt', .036)
    for r in range(6):
        z = .90+.185*r; y = .14 if r % 2 else .20; tube([(-w, y, z), (w, y, z)], .009, 'inx2', 5, L=9); [poulet(-.50+.25*i, y, z, .98, r*1.1+i*.5) for i in range(5)]
    LOIN or [bt_(-w+.03, w-.03, -.045, -.035, z, z+.02, 'inox', 0) for z in (.70, 1.33, 1.98)]
    bt_(.95, 2.05, -.12, .42, .84, .90, 'boisc'); [bt_(x-.03, x+.03, y-.03, y+.03, 0, .84, 'boisf') for x in (1.0, 2.0) for y in (-.06, .36)]; bt_(.97, 2.03, -.125, -.11, .10, .82, 'rtr', .004); [poulet(1.12+.24*k, .05, .98, 1, .3) for k in range(3)]; LOIN or [bt_(1.75, 1.98, -.05, .22, .90, .91+.018*k, 'blanc_', 0) for k in range(4)]; LOIN or [ardoise(1.12+.3*k, -.14, .93) for k in range(3)]
def braise(): [tube([(-.66, .39, z), (.66, .39, z)], .022, 'brai', F3(7, 5, 4), L=9) for z in np.arange(.86, 1.95, .185)]; bt_(-.68, .68, .36, .37, .74, 2.0, 'brai')
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for n, f in (('ma_leg', etal), ('ma_rot', rotissoire), ('lum_mal', ampoules), ('lum_rfb', braise)): G.objet(N(n)); f()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('marche', sols={}, vu=('lum_mal', 'lum_rfb'), r_l=.05, clair=.12)

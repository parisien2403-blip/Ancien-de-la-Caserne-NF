# (10.604) La boulangerie de 1990, où l'on entre : la vitrine à gâteaux, le mur des baguettes, les pains sur leurs étagères de laiton, les bocaux de bonbons, le plafond de verre peint, le fournil par la porte du fond
#   python boulangerie.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte sur la rue à y = 0, le mur des pains à y = 5,6
import os; _d = os.path.dirname(os.path.abspath(__file__)); _t = open(_d+'/tabac.py').read(); exec(_t.split("\ndef murs_t():")[0]); exec(_t[_t.index("\ndef dehors():"):_t.index("\ndef tabac():")])
bt = lambda a, b, c, d, e, f, m, r=.001: bx(a, b, c, d, e, f, m, r or .001, 9)
exec(open(_d+'/pains.py').read())
W, P, H_ = 3.4, 5.6, 3.4; ITA = 'LiberationSerif-BoldItalic.ttf'
for n, c, k in (('bcm', '#e7d9b8', {}), ('bcr2', '#9a3a30', {}), ('bcn', '#5d6e74', {}), ('bmv', '#f2e4c4', dict(tex='platre', ech=2)), ('bfa', '#f4ecd8', dict(refl=.15, rough=.3)), ('bgr', '#7c1f2b', dict(refl=.15, rough=.35)), ('bci', '#a9cfe0', {}), ('bnu', '#f6f4ee', {}), ('bma', '#efe9df', dict(refl=.25, rough=.25)), ('bve', '#c4d6d6', dict(refl=.3, rough=.15)), ('bbk', '#33262a', {}), ('bfo', '#c9b08a', {}), ('bbr', '#8a4a32', {}), ('bfx', '#ff9a3a', {}), ('bk1', '#e0344a', dict(refl=.2, rough=.3)), ('bk2', '#f7c52e', dict(refl=.2, rough=.3)), ('bk3', '#4aa84e', dict(refl=.2, rough=.3)), ('bk4', '#f08ab0', dict(refl=.2, rough=.3)), ('bk5', '#6a3fa0', dict(refl=.2, rough=.3)), ('bk6', '#f47a1e', dict(refl=.2, rough=.3)), ('bk7', '#fbf6ea', {}), ('bk8', '#3a1c12', dict(refl=.2, rough=.3)), ('bbl2', '#3f6fb4', {}), ('bal', '#c9ced0', dict(refl=.4, rough=.3))): mat(n, c, **k)
BK = ('bk1', 'bk2', 'bk3', 'bk4', 'bk5', 'bk6', 'bk7', 'bk8')
def q4(p, m): G.add(p, [np.arange(len(p))[None]], m, L=9)
def epi(x, z, h, a=0., y=-.012, m='pdo', n=9):   # un épi de blé en relief, sur un panneau
    c, s = math.cos(a), math.sin(a); f = lambda u, v: (x+u*c+v*s, y, z-u*s+v*c); tube([f(0, 0), f(.01, h*.5), f(0, h)], .006, m, 4, L=9)
    for i in range(n if not LOIN else 3):
        for q in S2: p = f(q*.020, h*(.55+.45*i/n)); boule(*p, .016, m, (.8, .5, 1.6), 5, 4)
def decor_c(x, z0, w, h):   # le panneau de céramique : le cadre d'or, la gerbe liée, les bleuets et les coquelicots
    bx(x-w/2, x+w/2, -.02, 0, z0, z0+h, 'bfa', .006, 9); [bx(*q, 'lai', .004, 9) for q in ((x-w/2, x+w/2, -.034, 0, z0, z0+.03), (x-w/2, x+w/2, -.034, 0, z0+h-.03, z0+h), (x-w/2, x-w/2+.03, -.034, 0, z0, z0+h), (x+w/2-.03, x+w/2, -.034, 0, z0, z0+h))]
    c = z0+h*.30; [epi(x+a*.10, c-.02*abs(a), h*(.56-.05*abs(a)), a*.26, -.03) for a in (-2, -1, 0, 1, 2)]; LOIN or [tube([(x+a*.05, -.03, c), (x+a*.12, -.03, z0+h*.09)], .006, 'pdo', 4, L=9) for a in (-2, -1, 0, 1, 2)]; bx(x-.09, x+.09, -.045, -.02, c-.03, c+.03, 'bk1', .008, 9)
    for i in range(F3(8, 6, 3)):
        a = i*2.4; u, v = x+w*.33*math.cos(a), z0+h*(.42+.27*math.sin(a)); m = ('bbl2', 'bk1')[i % 2]; [boule(u+.022*math.cos(t), -.026, v+.022*math.sin(t), .016, m, (1, .35, 1), 6, 4) for t in np.arange(0, 6.2, 1.26)]; boule(u, -.032, v, .010, 'bk2' if i % 2 == 0 else 'ntb', (1, .5, 1), 6, 4)
def murs_b():
    n = F3(20, 14, 7); X = np.linspace(-W, W, n+1); Y = np.linspace(0, P, F3(17, 12, 6)+1)
    for i in range(n):
        for j in range(len(Y)-1): q4([(X[i], Y[j], 0), (X[i+1], Y[j], 0), (X[i+1], Y[j+1], 0), (X[i], Y[j+1], 0)], ('bcm', 'bcr2')[(i+j) % 2])
        if not LOIN and not MOB:
            for j in range(len(Y)-1): x, y, r = (X[i]+X[i+1])/2, (Y[j]+Y[j+1])/2, .050; q4([(x+r*math.cos(t*pi/2), y+r*math.sin(t*pi/2), .002) for t in range(4)], ('bcn', 'bcm')[(i+j) % 2])
    for d, c, s, a, b, tr in (('y', -W, 1, 0, P, ()), ('y', W, -1, 0, P, ()), ('x', P, -1, -W, W, [(1.95, 2.95, 0, 2.25)]), ('x', 0, 1, -W, W, [(-3.1, -1.0, .62, 2.9), (-.72, .72, 0, 2.9), (1.0, 3.1, .62, 2.9)])):
        mur_l(d, c, s, a, b, tr, H_, 'bmv', lam=False)
        U = [a]+[v for q in tr if q[2] < 1.2 for v in q[:2]]+[b]
        for i in range(0, len(U), 2):   # le soubassement de carreaux de faïence, son filet bordeaux
            if U[i+1]-U[i] < .05: continue
            face_m(d, c+s*.012, s, U[i], U[i+1], 0, 1.16, 'fai'); boite_m(d, c, s, U[i], U[i+1], 0, .030, 1.16, 1.215, 'bgr', .008); boite_m(d, c, s, U[i], U[i+1], 0, .024, 1.03, 1.055, 'bgr', .004); boite_m(d, c, s, U[i], U[i+1], 0, .022, 0, .12, 'bgr', .006)
        [face_m(d, c+s*.012, s, q[0], q[1], 0, q[2], 'fai') for q in tr if q[2] > .1]
    corniche_p(-W, W, 0, P, H_-.01, .62)
    # le plafond de verre peint : le ciel, ses nuages, la guirlande d'épis, trois cadres dorés
    nappe([[(x, y, H_-.01) for x in np.linspace(-W, W, 9)] for y in np.linspace(0, P, 9)], 'bmv', vers=(0, 0, -1), L=9)
    for k, (x0, x1) in enumerate(((-2.85, -1.05), (-.9, .9), (1.05, 2.85))):
        y0, y1 = .75, 4.7; nappe([[(x, y, H_-.05) for x in np.linspace(x0, x1, 7)] for y in np.linspace(y0, y1, 11)], 'bci', vers=(0, 0, -1), L=9)
        for a, b, c, d in ((x0-.05, x1+.05, y0-.05, y0+.03), (x0-.05, x1+.05, y1-.03, y1+.05), (x0-.05, x0+.03, y0, y1), (x1-.03, x1+.05, y0, y1)): bx(a, b, c, d, H_-.10, H_-.01, 'lai', .012, 9)
        R = np.random.default_rng(k+3)
        for _ in range(F3(7, 6, 2)):
            u, v = x0+.3+(x1-x0-.6)*R.random(), y0+.4+(y1-y0-.8)*R.random(); [boule(u+q*.13, v+.05*(-1)**i, H_-.05, .10+.05*(q == 0), 'bnu', (1.3, .8, .10), 9, 5) for i, q in enumerate((-1, 0, 1))]
        if not LOIN:
            for y in np.arange(y0+.18, y1-.12, .22):
                for x, s in ((x0+.12, 1), (x1-.12, -1)): [boule(x+s*.02*q, y+.05*q, H_-.055, .020, ('pdo', 'bk3')[q % 2], (.8, 1.8, .4), 5, 3) for q in range(3)]
    # la devanture : la porte à deux battants, les vitrines, leur étalage vu de dos
    for a, b, z0 in ((-3.1, -1.0, .62), (1.0, 3.1, .62), (-.72, .72, 0)):
        for q in ((a, a+.06, z0, 2.9), (b-.06, b, z0, 2.9), (a, b, 2.84, 2.9), (a, b, 2.28, 2.34)): bx(q[0], q[1], -.10, 0, q[2], q[3], 'bbk', .006, 9)
        ebras('x', -.12, .02, a, b, z0, 2.9, 'bfa', z0 > 0); encadr('x', 0, 1, a, b, z0, 2.9, .06, .010, 'bgr')
    for s in S2:
        bx(*sorted((s*.02, s*.66)), -.09, -.03, .02, .30, 'bbk', .006, 9); [bx(*sorted((s*q, s*(q+.06))), -.09, -.03, .30, 2.28, 'bbk', .004, 9) for q in (.02, .60)]; tube([(s*.10, -.02, 1.0), (s*.10, .04, 1.0), (s*.10, .04, 1.35), (s*.10, -.02, 1.35)], .012, 'lai', 6, L=9)
        x0, x1 = sorted((s*1.05, s*3.05)); bx(x0, x1, .02, .46, .56, .60, 'bma', .006, 9); bx(x0+.02, x1-.02, .04, .44, 0, .56, 'bgr', .006, 9)
        [gerbe(x0+.25+i*.75, .22, .60, F3(11, 8, 5), .66, .12, i+3) if i != 1 else (miche(x0+1.0, .18, .60, .15, 1), miche(x0+1.0, .30, .72, .13, 0)) for i in range(3)]
    bx(-.55, .55, .12, .75, .001, .014, 'ntb', .004, 9); LOIN or lettres('BONJOUR', 0, 1.43, 3.0, .001, .001, 'blt', SAN) if 0 else None
def cloche(): lathe(.45, .10, 2.52, [(.05, 0), (.045, .02), (.03, .05), (.012, .065), (0, .066)], 'lai', F3(14, 9, 6), L=9); boule(.45, .10, 2.52, .010, 'lai', nu=6, nv=4); tube([(.45, .10, 2.585), (.45, .06, 2.66), (.45, 0, 2.66)], .006, 'lai', 5, L=9)
def comptoir():   # la vitrine à gâteaux : le socle bordeaux et or, la glace bombée, trois étages, le marbre ; à droite la caisse
    a, b, y0, y1 = -3.0, 1.75, 3.0, 3.75
    bx(a, b, y0+.06, y1, 0, .10, 'bbk', .006, 9); bx(a, b, y0, y1, .10, .50, 'bgr', .012, 9); n = 6; w = (b-a)/n
    for i in range(n): cx = a+(i+.5)*w; [bx(*q, 'lai', .003, 9) for q in ((cx-w*.42, cx+w*.42, y0-.010, y0, .16, .172), (cx-w*.42, cx+w*.42, y0-.010, y0, .428, .44), (cx-w*.42, cx-w*.42+.012, y0-.010, y0, .16, .44), (cx+w*.42-.012, cx+w*.42, y0-.010, y0, .16, .44))]; epi(cx-.05, .20, .19, -.35, y0-.008, 'pdo', 6); epi(cx+.05, .20, .19, .35, y0-.008, 'pdo', 6)
    bx(a-.02, b+.02, y0-.03, y1+.02, .50, .54, 'bma', .010, 9); bx(a, b, y1-.05, y1, .54, 1.10, 'bfa', .004, 9)
    for z, d in ((.80, .22), ): bx(a+.03, b-.03, y0+d, y1-.06, z-.010, z, 'bve', .002, 9); bx(a+.03, b-.03, y0+d-.006, y0+d+.004, z-.014, z+.004, 'lai', .001, 9)
    bx(a-.03, b+.03, y0+.22, y1+.06, 1.10, 1.14, 'bma', .012, 9)
    for x in np.linspace(a+.01, b-.01, 5): tube([(x, y0-.01, .54), (x, y0-.012, .82), (x, y0+.05, 1.0), (x, y0+.22, 1.10)], .012, 'lai', 5, L=9)
    tube([(a, y0-.012, .55), (b, y0-.012, .55)], .010, 'lai', 5, L=9); tube([(a, y0+.21, 1.11), (b, y0+.21, 1.11)], .014, 'lai', 6, L=9)
    # étage du bas : les gâteaux ronds, les tartes ; étage du haut : les viennoiseries, les petits gâteaux
    R = [('g', 0), ('t', 0), ('g', 1), ('t', 1), ('g', 2), ('t', 3), ('g', 3), ('t', 2), ('t', 5), ('g', 0), ('t', 4), ('t', 0), ('g', 2), ('t', 1)]; n = len(R); w = (b-a-.1)/n
    for i, (k, q) in enumerate(R):
        x = a+.05+(i+.5)*w; lathe(x, y0+.30, .54, [(.05, 0), (.05, .03), (.15, .036), (.15, .042), (0, .042)], 'bnu', F3(20, 12, 7), L=9); gateau(x, y0+.30, .582, .118, q) if k == 'g' else tarte(x, y0+.30, .582, .132, q); prix_p(x, y0+.09, .542, '')
    T = [('croissant', 3), ('painchoc', 3), ('croissant', 3), ('tartin', 2), ('eclair', 3), ('eclairc', 3), ('relig', 2), ('mille', 3), ('tart0', 2), ('tart1', 2), ('tart5', 2), ('mille', 3), ('relig', 2), ('macaron', 3)]
    for i, (k, c) in enumerate(T):
        x = a+.05+(i+.5)*w; y2 = y0+.46; bx(x-w*.46, x+w*.46, y0+.25, y1-.08, .80, .808, 'bal' if i % 2 else 'bnu', .002, 9); prix_p(x, y0+.235, .803, '')
        for j in range(3):
            y = y0+.32+j*.115; z = .808
            if k == 'croissant': [croissant(x+q*.075, y, z+(0 if j else 0), .15*q) for q in S2]; j < 2 and croissant(x, y+.05, z+.034, .3)
            elif k == 'painchoc': [painchoc(x+q*.075, y, z) for q in S2]; j < 2 and painchoc(x, y+.05, z+.036)
            elif k == 'tartin': [miche(x+q*.07, y, z, .045, 0, 'pd1') for q in S2]
            elif k == 'eclair': [eclair_p(x+q*.075, y, z, 'pch', 0) for q in S2]
            elif k == 'eclairc': [eclair_p(x+q*.075, y, z, 'pos', 0) for q in S2]
            elif k == 'relig': [religieuse(x+q*.075, y, z, ('pch', 'pos')[(j+(q > 0)) % 2]) for q in (-1, 0, 1)]
            elif k == 'mille': [millefeuille(x+q*.08, y, z) for q in (-1, 0, 1)] if j != 1 else None
            elif k == 'macaron': [(boule(x+q*.055, y, z+.010, .026, m_, (1, 1, .42), F3(9, 6, 5), F3(5, 4, 3)), boule(x+q*.055, y, z+.026, .026, m_, (1, 1, .42), F3(9, 6, 5), F3(5, 4, 3))) for q, m_ in ((-2, 'pro'), (-1, 'pve'), (0, 'pch'), (1, 'pci'), (2, 'pos'))]
            else: [tarte(x+q*.082, y, z, .040, int(k[4])) for q in (-1, 0, 1)]
    # dessus : la caisse, le panier de chouquettes, les sucettes, le papier de soie
    caisse(1.25, y1-.22, 1.14); panier(.55, y1-.16, 1.14, .15, .12, .08); LOIN or [boule(.55+.10*math.cos(t)*q, y1-.16+.08*math.sin(t)*q, 1.20+.02*(1-q), .024, 'pd1', nu=7, nv=5) for q in (.3, .75, 1.1) for t in np.arange(0, 6.2, 1.1/q)]
    lathe(-.05, y1-.15, 1.14, [(.07, 0), (.075, .11), (.068, .11), (.06, .01), (0, .01)], 'bk7', F3(16, 10, 7), L=9)
    for i in range(F3(14, 10, 5)): t = i*2.4; r = .02+.045*math.sqrt(i/14); x, y = -.05+r*math.cos(t), y1-.15+r*math.sin(t); e = (x*1+.6*r*math.cos(t), y+.6*r*math.sin(t), 1.36+.02*(i % 3)); tube([(x, y, 1.16), e], .003, 'bk7', 4, L=9); boule(e[0], e[1], e[2]+.012, .020, BK[i % 6], nu=8, nv=6)
    [bx(-1.2+q*.004, -.75+q*.004, y1-.32, y1-.02, 1.14+q*.006, 1.146+q*.006, ('bnu', 'bk7')[q % 2], .001, 9) for q in range(6)]; bx(-2.2, -1.75, y1-.28, y1-.06, 1.14, 1.24, 'bgr', .008, 9); LOIN or lettres('SACHETS', -1.975, y1-.283, 1.175, .035, .002, 'jtb', SAN)
    with G.at(2.35, 0, 0): bx(-.55, -.02, y1-.10, y1-.02, 0, 1.0, 'bgr', .01, 9) if 0 else None   # le passage de la boulangère reste ouvert
def mur_pains():   # derrière le comptoir : les baguettes debout, les pains, l'enseigne
    with G.at(-.65, P-.03, 0):
        w = 2.45; bx(-w, w, -.40, 0, 0, .78, 'bgr', .010, 9); [cadre_b(-w+k*w/3+.04, -w+(k+1)*w/3-.04, .08, .72, -.40, -1) for k in range(6)]; bx(-w-.03, w+.03, -.44, 0, .78, .82, 'bma', .010, 9); bx(-w, w, -.012, 0, .82, 2.42, 'bbr', .002, 9)
        for i in range(5):   # les cinq casiers de laiton et leurs baguettes debout
            a, b = -w+i*2*w/5+.03, -w+(i+1)*2*w/5-.03; [tube([(a, -.36, z), (b, -.36, z)], .009, 'lai', 5, L=9) for z in (.98, 1.20)]; [tube([(x, -.36, .82), (x, -.36, 1.22), (x, -.02, 1.22)], .009, 'lai', 5, L=9) for x in (a, b)]; n = F3(8, 6, 4); k = (0, 1, 0, 2, 0)[i]
            for j in range(3 if not LOIN else 1):
                for q in range(n): x = a+.05+(q+.5)*(b-a-.10)/n; baguette((x, -.30+j*.11, .83), (x+.012*math.sin(q*3+j), -.24+j*.10, (1.50, 1.42, 1.36)[k]+.035*math.sin(q*5+j*2+i)), (.030, .037, .026)[k], ('pd1', 'pd2', 'pd3')[(q+j+i) % 3] if k == 0 else ('pd2', 'pd1')[k-1])
            LOIN or (bx((a+b)/2-.14, (a+b)/2+.14, -.385, -.372, 1.04, 1.15, 'bnu', .002, 9), lettres(('Baguette  3,20', 'Pain  4,80', 'Baguette  3,20', 'Ficelle  2,40', 'Bâtard  4,00')[i], (a+b)/2, -.387, 1.075, .030, .001, 'ntb', SAN))
        for z in (1.72, 2.12):   # les étagères : les boules, les couronnes, les tresses
            bx(-w, w, -.34, 0, z-.022, z, 'bma', .003, 9); [lisr([(x, -.01, z-.20), (x, -.12, z-.17), (x, -.22, z-.10), (x, -.30, z-.025)], .011, 'lai', 6, 4) for x in np.linspace(-w+.05, w-.05, 6)]
            for i in range(13): x = -w+.2+i*(2*w-.4)/12; miche(x, -.18, z, (.155, .14, .15, .13)[(i+int(z*10)) % 4], (0, 1, 2, 3)[(i+int(z*10)) % 4], ('pd2', 'pd1')[i % 2])
        bx(-w-.04, w+.04, -.30, 0, 2.46, 2.86, 'bgr', .012, 9); [bx(-w-.05, w+.05, -.315, 0, z, z+.025, 'lai', .005, 9) for z in (2.46, 2.835)]; lettres('PAINS  ·  VIENNOISERIE  ·  PÂTISSERIE', 0, -.305, 2.58, .17, .012, 'jtb', SER, 1.05)
    # la porte du fournil : le four, sa bouche rougeoyante, le chariot, les sacs de farine
    encadr('x', P, -1, 1.95, 2.95, 0, 2.25, .08, .02, 'bgr'); D = P+2.6
    nappe([[(x, y, 0) for x in (1.2, 3.9)] for y in (P, D)], 'bfo', vers=(0, 0, 1), L=9); nappe([[(x, y, 2.6) for x in (1.2, 3.9)] for y in (P, D)], 'bmv', vers=(0, 0, -1), L=9); nappe([[(x, D, z) for x in (1.2, 3.9)] for z in (0, 2.6)], 'fai', vers=(0, -1, 0), L=9); [nappe([[(x, y, z) for y in (P, D)] for z in (0, 2.6)], 'fai', vers=(v, 0, 0), L=9) for x, v in ((1.2, 1), (3.9, -1))]
    [bx(*q, P, P+.14, z0, z1, 'bfa', .002, 9) for q, z0, z1 in (((1.90, 1.95), 0, 2.25), ((2.95, 3.0), 0, 2.25), ((1.95, 2.95), 2.25, 2.30))]
    with G.at(2.45, D-.02, 0): bx(-.95, .95, -.50, 0, 0, 2.1, 'bal', .02, 9); [(bx(-.80, .80, -.53, -.49, z, z+.30, 'bbk', .008, 9), bx(-.70, .70, -.536, -.52, z+.07, z+.23, 'bfx', .003, 9), tube([(-.6, -.57, z+.04), (.6, -.57, z+.04)], .012, 'in3', 6, L=9)) for z in (.55, .98, 1.41)]; LOIN or [baguette((-.55+i*.17, -.545, .98+.10), (-.55+i*.17+.12, -.545, .98+.11), .022, 'pd2', 0) for i in range(7)]
    bx(1.25, 1.75, P+.5, P+1.1, 0, .55, 'bnu', .06, 9); bx(1.28, 1.72, P+.55, P+1.05, .55, .95, 'bk7', .06, 9)
def confiserie():   # à droite : les bocaux, les bacs à bonbons ; à gauche : les boîtes de gâteaux secs, les boissons fraîches
    with G.at(W-.03, 1.95, 0, rz=-pi/2):
        w = 1.0; bx(-w, w, -.46, 0, 0, .62, 'bgr', .010, 9); [cadre_b(-w+k*w/2+.03, -w+(k+1)*w/2-.03, .06, .56, -.46, -1) for k in range(4)]
        for r in range(2):   # les bacs en pente : fraises, crocodiles, réglisse, boules, rouleaux
            for c in range(5):
                x = -w+.2+c*.4; y, z = -.36+r*.22, .64+r*.12; bx(x-.18, x+.18, y-.10, y+.10, z-.02, z, 'bma', .002, 9); [bx(*q, z, z+.055, 'bve', .002, 9) for q in ((x-.18, x+.18, y-.10, y-.094), (x-.18, x-.174, y-.10, y+.10), (x+.174, x+.18, y-.10, y+.10))]; m = BK[(c*3+r*5) % 8]; R = np.random.default_rng(c+r*7)
                boule(x, y, z+.004, .155, m, (1, .52, .20), F3(12, 8, 6), F3(6, 4, 3)); LOIN or [boule(x+(R.random()-.5)*.30, y+(R.random()-.5)*.15, z+.026+.018*R.random(), .017, m if q % 3 else BK[(c+r+q) % 8], ((1, 1, 1), (1.5, .7, .6), (.8, .8, 1.3))[(c+r) % 3], 6, 4) for q in range(F3(26, 13, 0))]
        bx(-w, w, -.012, 0, .62, 2.35, 'bbr', .002, 9); bx(-w-.03, w+.03, -.16, 0, 2.35, 2.66, 'bgr', .010, 9); lettres('BONBONS', 0, -.165, 2.43, .15, .010, 'jtb', SER, 1.2)
        for j, z in enumerate((1.18, 1.56, 1.94)):
            bx(-w, w, -.22, 0, z-.02, z, 'bma', .003, 9)
            for i in range(7):
                x = -w+.15+i*.285; m = BK[(i*3+j*2) % 8]; lathe(x, -.115, z, [(.075, 0), (.090, .02), (.090, .165), (.070, .195), (.070, .205), (.0, .205)], 'bve', F3(14, 9, 6), L=9) if LOIN else (lathe(x, -.115, z, [(.080, .004), (.084, .02), (.084, .140), (0, .148)], m, F3(14, 9, 6), L=9), [boule(x+.080*math.cos(t+k*.35), -.115+.080*math.sin(t+k*.35), z+.03+k*.034, .018, m if (k+int(t*3)) % 4 else BK[(i+j) % 8], nu=6, nv=4) for k in range(4) for t in np.arange(-2.9, .1, .42)] if not MOB else None); lathe(x, -.115, z+.150, [(.088, 0), (.088, .02), (.068, .040), (.074, .046), (.074, .070), (.02, .085), (.016, .10), (0, .10)], 'lai' if j % 2 else 'bk1', F3(14, 9, 6), L=9)
    with G.at(-W+.03, 1.95, 0, rz=pi/2):
        bx(-1.0, .22, -.36, 0, 0, .62, 'bgr', .010, 9); [cadre_b(-1.0+k*.61+.03, -1.0+(k+1)*.61-.03, .06, .56, -.36, -1) for k in range(2)]; bx(-1.03, .25, -.39, 0, .62, .66, 'bma', .010, 9); bx(-1.0, .22, -.012, 0, .66, 2.35, 'bbr', .002, 9); bx(-1.03, .25, -.16, 0, 2.35, 2.66, 'bgr', .010, 9); lettres('CHOCOLATS', -.39, -.165, 2.45, .115, .010, 'jtb', SER, 1.05)
        for j, z in enumerate((.66, 1.10, 1.50, 1.90)):
            j and bx(-1.0, .22, -.26, 0, z-.02, z, 'bma', .003, 9)
            for i in range(4):
                x = -.84+i*.30; c = ('bk1', 'bk7', 'bbl2', 'bgr', 'bk2')[(i+j*2) % 5]; h = .10+.05*((i+j) % 3)
                if (i+j) % 3 == 2: [boule(x+(q-1)*.075, -.13, z+.05, .042, ('bk8', 'pos', 'bnu')[q], (.8, .8, 1.25), F3(10, 7, 5), F3(8, 5, 4)) for q in range(3)]
                else: bx(x-.125, x+.125, -.20, -.04, z, z+h, c, .008, 9); LOIN or (bx(x-.127, x+.127, -.135, -.105, z, z+h+.002, 'lai', .001, 9), bx(x-.015, x+.015, -.203, -.04, z, z+h+.002, 'lai', .001, 9), [boule(x+s*.03, -.12, z+h+.012, .024, 'lai', (1.2, .6, .5), 7, 4) for s in S2])
        # l'armoire réfrigérée : les canettes, les petites bouteilles
        bx(.36, 1.0, -.52, 0, 0, 1.95, 'bnu', .02, 9); bx(.41, .95, -.525, -.51, .32, 1.70, 'bbk', .004, 9); bx(.36, 1.0, -.535, -.50, 1.74, 1.93, 'bk1', .01, 9); LOIN or lettres('BOISSONS FRAÎCHES', .68, -.538, 1.80, .048, .003, 'blt', SAN)
        for j in range(4):
            z = .36+j*.33; bx(.42, .94, -.55, -.50, z-.012, z, 'bal', .001, 9)
            for i in range(6): x = .465+i*.086; c = BK[(i//2+j*3) % 8]; lathe(x, -.545, z, [(.030, 0), (.033, .008), (.033, .108), (.028, .118), (0, .118)] if j < 3 else [(.030, 0), (.033, .01), (.033, .12), (.013, .18), (.013, .21), (0, .21)], c, F3(10, 7, 5), L=9); LOIN or lathe(x, -.545, z, [(.0335, .04), (.0335, .075)], 'bk7' if c != 'bk7' else 'bk1', F3(10, 7, 5), L=9, ferme=False)
        tube([(.44, -.56, .8), (.44, -.60, .84), (.44, -.60, 1.2), (.44, -.56, 1.24)], .012, 'in3', 6, L=9)
def divers_b():
    [suspension('b_boS', x, y, H_-.05, .55, .16) for x, y in ((-1.95, 1.5), (1.95, 1.5), (-1.6, 3.9), (.6, 3.9))]
    with G.at(0, P-.03, 0): decor_c(0, 0, 0, 0) if 0 else None
    for x, s in ((-W+.02, 1), (W-.02, -1)):
        with G.at(x, 4.65, 0, rz=s*pi/2): decor_c(0, 1.34, .85, 1.45)
        with G.at(x, .47, 0, rz=s*pi/2): decor_c(0, 1.42, .55, 1.20)
    with G.at(2.45, P-.03, 0): lathe_y0(0, -.0, 2.72, [(.19, 0), (.19, .04), (.17, .05), (.16, .035), (0, .036)], 'lai'); lathe_y0(0, -.037, 2.72, [(.158, 0), (0, .001)], 'blt'); [bx(.13*math.sin(a)-.005, .13*math.sin(a)+.005, -.043, -.038, 2.72+.13*math.cos(a)-.012, 2.72+.13*math.cos(a)+.012, 'ntb', .001, 9) for a in np.arange(12)*pi/6]; tube([(0, -.045, 2.72), (.06, -.045, 2.77)], .006, 'ntb', 4, L=9); tube([(0, -.046, 2.72), (-.02, -.046, 2.83)], .004, 'ntb', 4, L=9)
    # l'ardoise du jour, sur son chevalet
    with G.at(-2.55, .95, 0, rz=.55):
        for s in S2: tube([(s*.24, -.02, 0), (s*.20, .06, 1.25)], .014, 'noy', 5, L=9)
        G.add([(-.23, -.018, .35), (.23, -.018, .35), (.20, .030, 1.18), (-.20, .030, 1.18)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'ecv', L=9); LOIN or [lettres(t, 0, -.022+.0578*(z-.35), z, h, .001, c, ITA) for t, z, h, c in (('Le goûter', 1.03, .06, 'jtb'), ('1 croissant', .90, .042, 'blt'), ('+ 1 boisson', .81, .042, 'blt'), ('9 F', .66, .08, 'jtb'), ('Merci !', .50, .045, 'blt'))]
def boulangerie(): G.objet(N('b_boS')); murs_b(); cloche(); comptoir(); mur_pains(); confiserie(); divers_b(); G.objet(N('v_boR')); dehors()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; boulangerie()
SANS_FOND = True
tout(False); [G.objs.__setitem__(n, G.objs.pop(n)) for n in list(G.objs)]
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('boulangerie', sols={n: None for n in G.objs}, vu=('v_boR',), r_l=.05, clair=.14)

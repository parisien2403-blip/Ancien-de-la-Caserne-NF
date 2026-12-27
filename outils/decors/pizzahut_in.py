# (10.595) La salle du Pizza Hut des Grands Boulevards, 1990 : la véranda au bout, les nappes blanches, les chaises de bistrot noires, les grosses suspensions de métal, le four et ses plaques derrière le comptoir (inventée, d'après des photos du lieu)
#   python pizzahut_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0, le mur des menus à y = 12,7
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime_in.py').read().split("\nMENU = (")[0])
_q = open(_d+'/pizzahut.py').read(); exec(_q[_q.index("for n, c, k in (('qno'"):_q.rindex("# ---- la façade")]); exec(_q[_q.index("def cadre("):_q.index("def enseignes_p(")])
for n, c, k in (('ske', '#1f1f23', dict(refl=.14, rough=.45)), ('sk2', '#8f151e', {}), ('jau2', '#c79a4a', dict(refl=.4, rough=.3)), ('tbl', '#2b2b2f', dict(refl=.14, rough=.45)), ('par1', '#a06a40', dict(refl=.12, rough=.42)), ('par2', '#8a5832', dict(refl=.12, rough=.42)), ('par3', '#b37b4c', dict(refl=.12, rough=.42)), ('mbq', '#9c4a34', {}), ('mb2', '#8a3f2c', {}), ('mb3', '#ad5840', {}), ('mjt', '#c9b49a', {}), ('mur', '#f0e4cc', dict(tex='platre', ech=2)), ('pft', '#f7f3ea', dict(tex='platre', ech=2)), ('qme', '#8b9298', dict(refl=.6, rough=.22)), ('vfo', '#ff9a3c', {}), ('vfr', '#e6f2f6', {}), ('vsg', '#e02a34', {}), ('vqb', '#fffaf0', {}), ('vqf', '#f4cf6c', {})): mat(n, c, **k)
H_ = 4.6; TY = (2.0, 4.4, 6.8)
def sols_p():   # le parquet à larges lames, le plafond blanc, les poutres noires
    l = .20 if not LOIN else .8; R = np.random.default_rng(3)
    for i in range(int(2*W/l)):
        x = -W+i*l; y = -R.random()*2
        while y < YM: d = 1.6+R.random()*1.4 if not LOIN else 6; a, b = max(0, y), min(YM, y+d); m = ('par1', 'par2', 'par1', 'par3')[int(R.random()*4)]; n = max(1, round((b-a)/F3(.5, .8, 6))); [carreau(x, x+l, a+(b-a)*q/n, a+(b-a)*(q+1)/n, 0, m) for q in range(n) if b > a]; y += d
        LOIN or G.add([(x-.003, 0, .0008), (x+.003, 0, .0008), (x+.003, YM, .0008), (x-.003, YM, .0008)], [np.array([[0, 1, 2, 3]])], 'qb2', L=9)
    for i in range(16):
        for j in range(3): carreau(-W+i, -W+i+1, YM+j, min(P, YM+j+1), 0, 'cr1')
    nappe([[(x, y, H_) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, P, 17)], 'pft', vers=(0, 0, -1), L=9)
    for y in (3.2, 5.6, 8.0, 10.4): bx(-W, W, y-.10, y+.10, H_-.24, H_, 'qno', .02, .7)
    for s in S2: bx(*sorted((s*4.0-.08, s*4.0+.08)), 0, YM, H_-.16, H_, 'qno', .015, .7)
def briques(d, c, s, a, b, z0, z1):   # la brique du mur du bas, posée à joints croisés
    face_m(d, c, s, a, b, z0, z1, 'mjt', 0, .6)
    if LOIN: face_m(d, c, s, a, b, z0, z1, 'mbq', .01, 1.2); return
    l, h = (.235, .078) if not MOB else (.47, .156); R = np.random.default_rng(11); n = int(round((z1-z0)/h))
    for j in range(n):
        u = a-(l/2 if j % 2 else 0)
        while u < b: u0, u1 = max(a, u+.006), min(b, u+l-.006); u1-u0 > .03 and face_m(d, c, s, u0, u1, z0+j*(z1-z0)/n+.005, z0+(j+1)*(z1-z0)/n-.005, ('mbq', 'mb2', 'mb3', 'mbq')[int(R.random()*4)], .012, 9); u += l
def murs_p():
    for s in S2:
        face_m('y', s*W, -s, 0, P, 1.06, H_, 'mur'); briques('y', s*W, -s, 0, YM, .12, 1.0); boite_m('y', s*W, -s, 0, YM, 0, .035, 0, .12, 'qno', .004, 1.); boite_m('y', s*W, -s, 0, YM, 0, .06, 1.0, 1.07, 'qno', .008, 1.); boite_m('y', s*W, -s, 0, YM, 0, .04, 3.55, 3.62, 'qno', .006, 1.)
        with G.at(s*W, 0, 0, rz=-s*pi/2):
            X = lambda y: -y if s > 0 else y
            for i, y in enumerate(TY): x = X(y); bx(x-.66, x+.66, -.05, 0, 1.42, 3.06, 'qno', .015, .9); affiche(x, 1.48, 1.20, 1.52, -.056, i+(3 if s > 0 else 0)) if 0 else affiche(x, 1.47, 1.22, 1.54, -.056, i+(3 if s > 0 else 0))
            for y in (3.2, 5.6): x = X(y); lathe(x, -.13, 2.10, [(.02, 0), (.10, .02), (.13, .15), (.12, .16)], 'qme', F3(16, 10, 6), L=9); bx(x-.025, x+.025, -.13, 0, 2.12, 2.16, 'qn3', .004, 9)
    B = [(-7.75, -3.7), (-3.5, -1.15), (1.15, 3.5), (3.7, 7.75)]; mur_l('x', 0, 1, -W, W, [(a, b, .46, 4.05) for a, b in B]+[(-.98, .98, 0, 3.4)], H_, 'mur', False)
    for a, b in B+[(-.98, .98)]:   # les grandes baies aux cadres noirs
        z0, z1 = (.46, 4.05) if b-a > 2.2 else (0, 3.4); n = max(2, round((b-a)/1.2)) if z0 else 2; ebras('x', -.16, .02, a, b, z0, z1, 'pfd', z0 > 0); V = np.linspace(a, b, n+1); [bx(max(a, x-.035), min(b, x+.035), -.12, -.03, z0, z1, 'qn3', .006, 9) for x in V]; [bx(a, b, -.12, -.03, z, z+.07, 'qn3', .006, 9) for z in ((z0, 2.85, z1-.07) if z0 else (2.42, z1-.07))]
        if z0: bx(a-.05, b+.05, 0, .24, z0-.05, z0, 'qno', .012, 9)
    [bx(*sorted((s*.12, s*.16)), -.02, .05, .85, 1.35, 'qme', .01, 9) for s in S2]; bx(-.85, .85, .25, 1.15, .001, .016, 'no1', .004, 9)
def fourneau():   # le mur des menus percé du passe, le four à étages, les plaques, le plan de travail
    mur_l('x', YM, -1, -W, W, [(-3.1, 3.1, 1.12, 2.16)], H_, 'mur', False); face_m('x', YM, -1, -5.5, -3.1, 0, 2.2, 'fai2', .01); face_m('x', YM, -1, 3.1, 5.5, 0, 2.2, 'fai2', .01); face_m('x', YM, -1, -3.1, 3.1, 0, 1.12, 'inx', .012); bx(-3.2, 3.2, YM-.42, YM+.25, 1.08, 1.13, 'inx', .010, .8); ebras('x', YM, YM+.20, -3.1, 3.1, 1.12, 2.16, 'inx'); [bx(*sorted((s*5.6, s*W)), YM-.03, YM, 0, .12, 'qno', .004, 9) for s in S2]
    for i, x in enumerate(np.linspace(-2.7, 2.7, F3(8, 8, 4))): pizza_h(x, YM-.20, 1.13, .17, i+1)
    bx(-3.1, 3.1, YM-.10, YM+.02, 2.10, 2.17, 'inx', .008, .8); [lathe(x, YM-.06, 1.90, [(.10, 0), (.09, .05), (.03, .13), (.012, .22)], 'qor', F3(14, 9, 6), L=9) for x in (-2.0, -.7, .7, 2.0)]
    nappe([[(x, P, z) for x in np.linspace(-W, W, 17)] for z in np.linspace(0, H_, 7)], 'fai2', vers=(0, -1, 0), L=9); bx(-6, 6, P-.80, P-.05, 0, .92, 'inx', .012, .8)
    for j, x in enumerate((-1.45, 1.45)):   # les deux fours : trois bouches rougeoyantes chacun
        bx(x-1.15, x+1.15, P-1.15, P-.05, .30, 2.62, 'inx', .03, .8); bx(x-1.2, x+1.2, P-1.2, P-.05, 2.62, 2.74, 'qme', .02, .8); [bx(x-1.0, x+1.0, P-1.17, P-1.14, z, z+.46, 'qn3', .01, 9) for z in (.62, 1.22, 1.82)]; [bx(x-.95, x+.95, P-1.30, P-1.16, z-.03, z, 'qme', .006, 9) for z in (.62, 1.22, 1.82)]; [pizza_h(x-.55+q*.55, P-1.24+.06, z, .16, q+j*3+int(z*5)) for z in (.62, 1.22, 1.82) for q in range(3) if (q+j+int(z*3)) % 2 and not LOIN]
        [boule(x+1.06, P-1.17, z+.12+q*.12, .025, 'qro' if q else 'qme', nu=7, nv=5) for z in (.62, 1.22, 1.82) for q in range(2)] if not LOIN else 0
    for s in S2: bx(*sorted((s*3.1, s*5.6)), P-.80, P-.1, .92, .96, 'inx', .006, 9); [pizza_h(s*(3.6+q*.55), P-.45, .96, .20, q+4) for q in range(3)]; [bx(*sorted((s*3.2, s*5.5)), P-.32, P-.06, z, z+.03, 'inx', .004, 9) for z in (1.55, 2.0)]; LOIN or [lathe(s*(3.4+q*.30), P-.2, 1.58, [(.09, 0), (.10, .16), (.10, .20), (0, .20)], ('qsa', 'qvt', 'qfr', 'qmb')[q % 4], 10, L=9) for q in range(7)]; [bx(s*(3.5+q*.5)-.17, s*(3.5+q*.5)+.17, P-.30, P-.08, 2.03, 2.03+.05*(3+q % 3), 'qcr', .004, 9) for q in range(4)]
    for x0, x1 in ((-5.45, -3.15), (3.15, 5.45)): bx(x0, x1, YM-.62, YM, 0, .90, 'inx', .012, .7); bx(x0, x1, YM-.64, YM, .90, .94, 'inx', .008, .7)
    with G.at(-4.7, YM, 0):   # la fontaine à boissons
        bx(-.62, .62, -.50, 0, .94, 1.80, 'chr', .02, 9); bx(-.58, .58, -.52, -.48, 1.42, 1.76, 'no1', .006, 9); [(bx(-.50+q*.25-.09, -.50+q*.25+.09, -.532, -.515, 1.50, 1.70, ('qro', 'or1', 'qja', 've1', 'qeb')[q], .004, 9), bx(-.50+q*.25-.025, -.50+q*.25+.025, -.55, -.48, 1.32, 1.42, 'no1', .006, 9)) for q in range(5)]; bx(-.58, .58, -.60, -.48, .94, .98, 'no2', .004, 9); [gob3(-.50+q*.25, -.54, .98) for q in (0, 2, 3)]
    with G.at(-3.5, YM, 0): [bx(-.17, .17, -.52, -.18, .94+k*.055, .99+k*.055, ('qcr', 'qro')[k % 4 == 3], .004, 9) for k in range(F3(14, 10, 4))]   # les boîtes à emporter
    with G.at(3.55, YM, 0): [lathe(-.22+q*.15, -.30-.13*(q % 2), .94, [(.036, 0), (.036, .17), (.014, .23), (.014, .30), (0, .30)], ('qvi', 'qbu', 'qvi', 'qbu')[q], F3(12, 8, 6), L=9) for q in range(4)]; [verre(-.2+q*.12, -.52, .94) for q in range(4)]
    with G.at(4.75, YM, 0): bx(-.45, .45, -.42, 0, .94, 1.40, 'inx', .02, 9); [lathe(-.22+q*.44, -.30, 1.40, [(.075, 0), (.095, .05), (.095, .14), (.05, .19), (.055, .20), (0, .20)], 'glc', F3(16, 10, 7), L=9) for q in (0, 1)]; [bx(-.36+q*.13, -.27+q*.13, -.43, -.41, 1.22, 1.30, ('qro', 'no1', 've1')[q % 3], .003, 9) for q in range(6)]; [lathe(-.30+q*.12, -.52, .94, [(.030, 0), (.040, .05), (.040, .08), (0, .07)], 'fbl', F3(10, 7, 5), L=9) for q in range(5)]
    bx(-5.35, 5.35, YM-.34, YM-.02, 2.30, 3.52, 'qn3', .015, .8); bx(-5.42, 5.42, YM-.37, YM-.02, 3.52, 3.60, 'qor', .010, .8); bx(-5.42, 5.42, YM-.37, YM-.02, 2.23, 2.30, 'qor', .010, .8)
    disque(-1.45, 4.08, .40, YM-.05, .06)
    for x, t in ((-6.7, 'PRIVÉ'), (6.75, 'TOILETTES')):
        with G.at(x, YM, 0): bx(-.50, .50, -.05, 0, 0, 2.12, 'qno', .01, 9); bx(-.43, .43, -.065, -.045, .02, 2.06, 'qr2', .008, 9); [cadre(-.32, .32, *q, -.065) for q in ((.2, .95), (1.08, 1.9))]; boule(.36, -.10, 1.02, .03, 'qor', nu=9, nv=6); bx(-.42, .42, -.05, -.02, 2.22, 2.44, 'qno', .006, 9); lettres(t, 0, -.052, 2.285, .095, .002, 'qbl', SAN)
def frigo():   # la vitrine réfrigérée des boissons, à droite
    with G.at(W-.02, 9.1, 0, rz=-pi/2):
        bx(-.52, .52, -.72, 0, .06, 2.10, 'qn3', .02, .8); bx(-.54, .54, -.76, 0, 2.10, 2.42, 'qro', .02, .8); quad_(-.45, .45, -.10, .2, 2.0, 'qbl') if 0 else None; lettres('BOISSONS FRAÎCHES', 0, -.764, 2.215, .085, .002, 'qbl', SAN)
        [bx(-.46, .46, -.745, -.725, a, b, 'qme', .006, 9) for a, b in ((.12, .17), (1.98, 2.03))]; [bx(*sorted((s*.46, s*.42)), -.745, -.725, .12, 2.03, 'qme', .006, 9) for s in S2]; bx(.36, .40, -.80, -.745, .85, 1.35, 'qme', .01, 9)
        for j in range(5):
            z = .22+j*.355; bx(-.42, .42, -.738, -.722, z-.02, z, 'qme', .003, 9)
            for q in range(F3(9, 7, 4)): x = -.37+q*.74/(F3(9, 7, 4)-1); lathe(x, -.765+.02, z, [(.030, 0), (.031, .15), (.013, .21), (.013, .25), (0, .25)], ('qro', 'qvt', 'or1', 'qeb', 'qja')[(j+q//3) % 5], F3(9, 7, 5), L=9)
def poubelle_p():   # (10.610) le meuble à plateaux noir et bois : la trappe « MERCI », les plateaux empilés, à droite du comptoir, après le frigo
    with G.at(W-.02, 10.75, 0, rz=-pi/2):
        bx(-.50, .50, -.60, 0, .05, 1.14, 'qno', .02, .8); bx(-.54, .54, -.64, 0, 1.14, 1.20, 'qbo', .014, .8); bx(-.42, .42, -.625, -.59, .70, 1.04, 'qme', .012, 9); bx(-.36, .36, -.636, -.615, .75, .99, 'qr2', .010, 9); lettres('MERCI', 0, -.640, .825, .10, .002, 'qbl', SAN); bx(-.42, .42, -.612, -.595, .12, .60, 'qbo', .010, 9); disque(0, .36, .17, -.614); bx(-.42, .42, -.628, -.600, .655, .675, 'qme', .004, 9)
        [bx(-.44, .02, -.52, -.16, 1.20+k*.022, 1.218+k*.022, ('qr2', 'qno')[k % 2], .006, 9) for k in range(F3(12, 9, 5))]; bx(-.30, .30, -.03, 0, 1.62, 1.90, 'qno', .01, 9); lettres('POUBELLE', 0, -.032, 1.725, .068, .002, 'qor', SAN)
def buffet():   # le buffet à salades, à gauche : le bac de glace, les saladiers, la vitre bombée
    with G.at(-W+.02, 9.1, 0, rz=pi/2):
        bx(-.78, .78, -.82, 0, 0, .80, 'qno', .02, .8); [cadre(-.70+q*.48, -.28+q*.48, .14, .68, -.82) for q in range(3)]; bx(-.82, .82, -.86, 0, .80, .86, 'qme', .012, .8); bx(-.74, .74, -.78, -.06, .855, .875, 'qve', .002, 9)
        for i in range(4):
            for j in range(2): x, y = -.54+i*.36, -.58+j*.32; lathe(x, y, .865, [(.09, 0), (.145, .07), (.14, .072), (.08, .02)], 'qbl', F3(16, 10, 7), L=9); boule(x, y, .915, .12, ('qvt', 'qsa', 'qcr', 'qja', 'qb3', 'or1', 'qbl', 'qmb')[i*2+j], (1, 1, .34), F3(12, 8, 6), F3(6, 5, 4)); LOIN or [boule(x+.07*math.cos(k*2.4), y+.07*math.sin(k*2.4), .945, .020, ('qb3', 'qro', 'qvt', 'qcr')[(i+j+k) % 4], nu=6, nv=4) for k in range(5)]
        [tube([(s*.74, -.40, .86), (s*.74, -.40, 1.42)], .014, 'qme', 6, L=9) for s in S2]; tube([(-.78, -.40, 1.42), (.78, -.40, 1.42)], .016, 'qme', 6, L=9); bx(-.80, .80, -.50, -.30, 1.42, 1.46, 'qme', .01, 9); lettres('SALADES À VOLONTÉ', 0, -.505, 1.428, .028, .001, 'qn3', SAN) if 0 else None; bx(-.42, .42, -.03, 0, 1.75, 2.05, 'qno', .01, 9); lettres('LE BUFFET', 0, -.032, 1.91, .085, .002, 'qor', SAN); lettres('salades à volonté', 0, -.032, 1.80, .06, .002, 'qbl', SAN)
SUSP = [(s*5.6, y) for s in S2 for y in TY]+[(s*2.5, y) for s in S2 for y in TY]
def meubles_p():
    k = 0
    for s in S2:
        for y in TY:
            table_n(s*5.6, y, 1.34, .80, k); [chaise_x(s*5.6+u*.33, y+q*.70, 0 if q > 0 else pi) for q in S2 for u in S2]; [couverts(s*5.6+u*.31, y+q*.20, 0 if q > 0 else pi) for q in S2 for u in S2]
            table_n(s*2.5, y, .80, .74, k+1); [chaise_x(s*2.5+q*.66, y, -q*pi/2) for q in S2]; [couverts(s*2.5+q*.19, y, -q*pi/2) for q in S2]; k += 1
    [lampe_p(x, y, 1.98, H_, .29) for x, y in SUSP]; frigo(); buffet(); poubelle_p()
    for x in (-7.4, 7.4): R = np.random.default_rng(int(x*3+60)); plante(x, .45, 0, .26, R, 1.25)
    with G.at(0, YM, 0): lathe_y0(4.55, 0, 4.08, [(.25, 0), (.25, .05), (.225, .06), (.22, .04), (0, .042)], 'qno'); lathe_y0(4.55, -.045, 4.08, [(.215, 0), (0, .001)], 'fbl'); [bx(4.55+.18*math.sin(a)-.008, 4.55+.18*math.sin(a)+.008, -.050, -.046, 4.08+.18*math.cos(a)-.018, 4.08+.18*math.cos(a)+.018, 'no1', .001, 9) for a in AF(12)*pi/6]; tube([(4.55, -.052, 4.08), (4.46, -.052, 4.12)], .009, 'no1', 5, L=9); tube([(4.55, -.053, 4.08), (4.58, -.053, 4.24)], .006, 'no1', 5, L=9)
MENU = (('LES PIZZAS', (('Cheese Lovers', '34,00'), ('Pepperoni Lovers', '36,00'), ('Bacon Lovers', '37,00'), ('Veggie Lovers', '35,00'), ('Bacon Margherita', '37,00'), ('grande : le double', ''))),
    ('LES SUPRÊMES', (('Suprême', '39,00'), ('Hawaïenne', '39,00'), ('Délice italien', '38,00'), ('Poulet Suprême', '39,00'), ('Bacon Cheeseburger', '40,00'), ('Meat Lovers', '42,00'))),
    ('CROÛTE FOURRÉE', (('Cheese Lovers', '44,00'), ('Pepperoni Lovers', '46,00'), ('Suprême', '49,00'), ("Pain à l'ail", '14,00'), ('Spaghettis bolognaise', '32,00'), ('Buffet à salades', '24,00'))),
    ('BOISSONS & DESSERTS', (('Coca-Cola, orangeade', '11,00'), ('Eau minérale', '10,00'), ('Café', '9,00'), ('Coupe glacée chocolat', '22,00'), ('Coupe glacée fraise', '22,00'), ('sur place ou à emporter', ''))))
def lumieres_p():
    y = YM-.345
    for i, (t, L_) in enumerate(MENU):
        x = -3.98+i*2.653; quad_(x-1.27, x+1.27, y, 2.35, 3.48, 'vqb'); quad_(x-1.27, x+1.27, y-.003, 3.27, 3.48, 'vsg'); lettres(t, x, y-.006, 3.325, .10, .001, 'vqb', SAN); q = y-.006
        (pizza_v(x-.86, 2.96, .33, q, (1, 4, 0)[i]), pizza_v(x-.86, 2.58, .27, q, (9, 5, 7)[i])) if i < 3 else (gobelet(x-1.0, 2.96, .22, q), glace(x-.66, 2.94, .30, q), glace(x-.84, 2.54, .26, q))
        if LOIN: continue
        for j, (n, p) in enumerate(L_):
            z = 3.10-j*.133; g_ = 1.27 if any(c in 'gjpqyç,' for c in n) else 1.; o = len(n)*.0285*.5; lettres(n, x-.40+min(o, .66), y-.005, z-(.007 if g_ > 1 else 0), (.054 if n[0].isupper() else .046)*g_, .0008, 'vno' if p else 'vsg', SAN, 1. if len(n) < 21 else .92); p and lettres(p, x+1.10, y-.005, z, .064, .0008, 'vsg', SAN)
    lettres('Pizza Hut', .55, YM-.06, 3.90, .46, .03, 'vsg', ITA)
    [quad_(x-.93, x+.93, P-1.175, z+.05, z+.42, 'vfo') for x in (-1.45, 1.45) for z in (.62, 1.22, 1.82)]; [boule(x, YM-.06, 1.91, .05, 'vam', nu=8, nv=5) for x in (-2.0, -.7, .7, 2.0)]
    [boule(x, y_, 2.06, .07, 'vam', nu=F3(12, 8, 5), nv=F3(8, 5, 3)) for x, y_ in SUSP]; [bx(x-.5, x+.5, 13.6, 13.9, H_-.05, H_-.01, 'vbl', .006, 9) for x in (-3, 0, 3)]; [boule(s*W-s*.13, y_, 2.20, .05, 'vam', nu=8, nv=5) for s in S2 for y_ in (3.2, 5.6)]
    [lathe(x, y_, H_-.05, [(.10, 0), (.10, .045)], 'qme', F3(14, 9, 6), L=9) or nappe([[(x+r*math.cos(t), y_+r*math.sin(t), H_-.045) for t in np.linspace(0, 2*pi, 11)] for r in (.09, .001)], 'vam', vers=(0, 0, -1), L=9) for x in (-6, -2, 2, 6) for y_ in (1.0, 9.3)]
def resto(): G.objet(N('b_phS')); sols_p(); murs_p(); comptoir_f(); fourneau(); meubles_p(); G.objet(N('v_phL')); lumieres_p()
LAMPES['b_phS'] = [(x, y, 1.90, .75) for x, y in SUSP]+[(x, y, H_-.4, .8) for x in (-6, -2, 2, 6) for y in (1.0, 9.3)]+[(x, 13.7, 4.2, .9) for x in (-3, 0, 3)]+[(x, YM-1.0, 3.0, .7) for x in (-4, -1.3, 1.3, 4)]
if __name__ == '__main__':
    LOIN = False; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if MOB else 1.; resto()
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    SANS_FOND = True; finition('pizzahut_in', sols={n: None for n in G.objs}, vu=('v_phL',), r_l=.05, clair=.16)

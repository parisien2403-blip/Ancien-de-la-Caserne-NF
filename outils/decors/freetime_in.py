# (10.578) La salle du Free Time, 1990 (inventée, dans l'esprit de la façade et de l'affiche du menu) : le comptoir et ses quatre caisses, les menus lumineux, la cuisine, les banquettes, les tables rondes ; dehors, la gare du Nord
#   python freetime_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0, le mur des menus à y = 12,7
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/tabac.py').read().split("\nW, P, H_ = ")[0])
_f = open(_d+'/memphis_f.py').read(); exec(_f[_f.index("def pave("):_f.index("def persienne(")])
def bt(x0, x1, y0, y1, z0, z1, m, b=0): brut(x0, x1, y0, y1, z0, z1, m); G.add([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], [np.array([[1, 0, 3, 2]])], m, L=9)
W, P, H_, YM = 8., 15.4, 4.6, 12.7; SAN = 'LiberationSans-Bold.ttf'; SER = 'LiberationSerif-Bold.ttf'
_q = open(_d+'/freetime.py').read(); exec(_q[_q.index("for n, c, k in (("):_q.index("; ZT, ZB")]); exec(_q[_q.index("def plat_("):_q.index("def treillis(")]); exec(_q[_q.index("def burger("):_q.index("# ---- la façade")])
for n, c, k in (('cr1', '#f3ead4', dict(refl=.12, rough=.4)), ('cr2', '#c9774c', dict(refl=.12, rough=.4)), ('mrf', '#f6ecd2', dict(tex='platre', ech=2)), ('pfd', '#fbf8ef', dict(tex='platre', ech=2)), ('fai2', '#ffffff', dict(tex='faience', ech=1.2)), ('ske', '#c8202e', dict(refl=.12, rough=.45)), ('sk2', '#a01722', dict(refl=.12, rough=.5)), ('tbl', '#f6f1e4', dict(refl=.2, rough=.3)), ('chr', '#cdd2d6', dict(refl=.6, rough=.15)), ('inx', '#c4cacd', dict(tex='inox', ech=1.4)), ('no1', '#1c1c1f', {}), ('no2', '#34343a', {}), ('bou', '#8a5a34', {}), ('jau2', '#f4c430', {}), ('bl1', '#2a63b8', {}), ('ve1', '#2f8a4a', {}), ('or1', '#ee7d22', {}), ('ros2', '#ee7fa4', {}), ('glc', '#dfeef4', dict(refl=.4, rough=.1)), ('ter', '#5a3b26', {}), ('ptc', '#b5603a', {}),
    ('vbl', '#fff8e6', {}), ('vro', '#e02a34', {}), ('vja', '#ffd23c', {}), ('vno', '#2a1a14', {}), ('vam', '#ffe0a0', {}), ('rtr', '#b9b4aa', {}), ('rch', '#77787c', {}), ('rpi', '#d9ccb0', {}), ('rp2', '#efe5cd', {}), ('rp3', '#a89a80', {}), ('rvi', '#5c7288', {}), ('rtz', '#6e7a84', {}), ('rci', '#bcd3e6', {}), ('rcl', '#e6eef2', {}), ('rve', '#4c7a3a', {})): mat(n, c, **k)
AF = np.arange
def carreau(x0, x1, y0, y1, z, m): G.add([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [np.array([[0, 1, 2, 3]])], m, L=9)
def sols():   # le damier crème et terre cuite, le plafond et ses pavés lumineux
    p = .5 if not LOIN else 1.
    for i in range(int(2*W/p)):
        for j in range(int(P/p)+1): x, y = -W+i*p, j*p; bord = x < -W+.4 or x > W-.9 or y < .4; carreau(x, x+p, y, min(P, y+p), 0, 'cr2' if (i+j) % 2 == 0 and not bord or bord and (i+j) % 2 else 'cr1')
    nappe([[(x, y, H_) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, P, 17)], 'pfd', vers=(0, 0, -1), L=9)
    for y in (3.6, 7.4, 11.2): bx(-W, W, y-.16, y+.16, H_-.30, H_, 'pfd', .02, .7); [bx(-W, W, *sorted((y+s*.165, y+s*.185)), H_-.30, H_-.24, 'ske', .002, 9) for s in S2]
def bandeau(d, c, s, a, b, z=3.42):   # le bandeau rouge aux filets jaunes, ses petits logos
    boite_m(d, c, s, a, b, 0, .05, z, z+.40, 'ske', .004, 1.); [boite_m(d, c, s, a, b, 0, .065, q, q+.035, 'jau2', .004, 1.) for q in (z-.03, z+.395)]
def soubass(d, c, s, a, b):   # la faïence blanche, le listel rouge, la plinthe
    face_m(d, c, s, a, b, 0, 1.0, 'fai2', .012, .6); boite_m(d, c, s, a, b, 0, .03, 0, .11, 'no2', .004, 1.); boite_m(d, c, s, a, b, 0, .035, 1.0, 1.07, 'ske', .006, 1.)
def murs_i():
    for s in S2:   # les longs côtés : l'enduit, la faïence, le bandeau, les affiches, les appliques
        face_m('y', s*W, -s, 0, P, 1.0, H_, 'mrf'); soubass('y', s*W, -s, 0, YM); bandeau('y', s*W, -s, 0, YM)
        with G.at(s*W, 0, 0, rz=-s*pi/2):   # vu de face : x local = s * -y…
            for i, y in enumerate((1.5, 3.5, 5.5, 7.5, 9.5)): logo(-s*y if s > 0 else y, 3.62, .92, .27, -.056)
            for i, y in enumerate((2.5, 4.5, 6.5)):
                x = -s*y if s > 0 else y; bx(x-.50, x+.50, -.035, 0, 1.55, 3.05, 'chr', .012, 9); affiche(x, 1.60, .90, 1.40, -.040, (i+(3 if s > 0 else 0)) % 6)
            for y in (3.5, 5.5): x = -s*y if s > 0 else y; lathe(x, -.12, 2.35, [(.02, 0), (.11, .03), (.13, .16), (.12, .17)], 'ske', F3(14, 9, 6), L=9); bx(x-.03, x+.03, -.12, 0, 2.38, 2.42, 'chr', .004, 9)
    # la façade vue du dedans : la porte, quatre baies, leurs montants bruns
    B = [(-7.45, -4.35), (-4.1, -1.25), (1.25, 4.1), (4.35, 7.45)]; mur_l('x', 0, 1, -W, W, [(a, b, .42, 4.15) for a, b in B]+[(-.98, .98, 0, 3.2)], H_, 'mrf', False)
    for a, b in B+[(-.98, .98)]:
        z0, z1 = (.42, 4.15) if b-a > 2.2 else (0, 3.2); n = 3 if z0 else 2; ebras('x', -.16, .02, a, b, z0, z1, 'pfd', z0 > 0); X = np.linspace(a, b, n+1); [bx(max(a, x-.04), min(b, x+.04), -.12, -.03, z0, z1, 'fbr', .006, 9) for x in X]; [bx(a, b, -.12, -.03, z, z+.08, 'fbr', .006, 9) for z in ((z0, 2.95, z1-.08) if z0 else (2.42, z1-.08))]
        if z0: bx(a-.06, b+.06, .0, .30, z0-.06, z0, 'tbl', .012, 9); R = np.random.default_rng(int(a*10+99)); [plante(a+.35+q*(b-a-.7)/2, .16, z0, .18+.05*(q % 2), R, .5) for q in ((0, 2) if not MOB else (1,))]
    [bx(*sorted((s*.12, s*.17)), -.02, .05, .85, 1.35, 'chr', .01, 9) for s in S2]; bx(-.85, .85, .25, 1.15, .001, .016, 'no1', .004, 9); [bx(-.80, .80, .30+k*.10, .33+k*.10, .014, .020, 'no2', .001, 9) for k in range(8)]
    with G.at(0, 0, 0, rz=pi): logo(0, 3.75, 2.1, .62, -.03, ep=.03)
    for a, b in ((-7.6, -1.2), (1.2, 7.6)): bandeau('x', 0, 1, a, b, 4.18) if 0 else None
def plante(x, y, z, r, R, h=.7):   # le pot de terre et ses longues feuilles
    lathe(x, y, z, [(r*.62, 0), (r*.95, r*1.25), (r*1.05, r*1.28), (r*1.05, r*1.5), (r*.9, r*1.5), (r*.85, r*1.36), (0, r*1.36)], 'ptc', F3(14, 9, 6), L=9); feuilles(x, y, z+r*1.35, r*.7, h, F3(20, 11, 5), R)
def feuilles(x, y, z, r, h, n, R):
    for k in range(n):
        a = R.random()*6.283; l = h*(.55+.6*R.random()); w = .035*F3(1, 1.3, 1.9)*(.8+.5*R.random()); b = .25+.75*R.random(); u = np.array([math.cos(a), math.sin(a)]); v = np.array([-u[1], u[0]]); T = [0, .35, .7, 1]; p0 = np.array([x, y])+u*r*R.random()
        C = [(p0+u*l*b*t**1.4*.8, z+l*(t-.42*b*t*t)) for t in T]; q = [0.3, 1., .85, .04]; V = [(*(c+v*w*g*s), zz) for (c, zz), g in zip(C, q) for s in (-1, 1)]; m = ('ive_', 'iv2', 'fli', 'rve')[k % 4]
        for i in range(3): G.add([V[2*i], V[2*i+1], V[2*i+3], V[2*i+2]], [np.array([[0, 1, 2, 3]])], m, L=9); G.add([V[2*i], V[2*i+1], V[2*i+3], V[2*i+2]], [np.array([[3, 2, 1, 0]])], m, L=9)
def chaise_f(x, y, a):   # la chaise des années 90 : la coque de plastique rouge, le piètement de tube chromé
    with G.at(x, y, 0, rz=a):   # assis, on regarde vers -y local
        U = np.linspace(-1, 1, F3(7, 5, 3)); pr = [(-.215, .435), (-.20, .452), (-.10, .450), (.08, .440), (.17, .452), (.205, .50), (.225, .62), (.25, .78), (.262, .87), (.258, .885)]
        w = lambda i: (.205 if i < 5 else .205-.012*(i-5)); S_ = [[(u*w(i), yy-(.018*u*u if i > 5 else 0)*2, zz+(.020*u*u if i < 6 else 0)) for u in U] for i, (yy, zz) in enumerate(pr)]; nappe(S_, 'ske', vers=(0, -1, .7), L=9); nappe([[(a_, b_+.016, c_-.014) for a_, b_, c_ in r] for r in S_], 'sk2', vers=(0, 1, -.7), L=9)
        for s in S2: tube([(s*.185, -.21, .008), (s*.165, -.16, .425), (s*.165, .15, .425), (s*.185, .235, .008)], .0115, 'chr', F3(7, 5, 4), L=9); LOIN or [boule(s*.185, q, .012, .016, 'no1', nu=6, nv=4) for q in (-.21, .235)]
        LOIN or [tube([(-.166, q, .42), (.166, q, .42)], .009, 'chr', 5, L=9) for q in (-.14, .13)]
def table_r(x, y, k=0):   # la table ronde, son chant rouge, le pied de fonte, ce qui reste dessus
    lathe(x, y, 0, [(.27, 0), (.26, .02), (.07, .05), (.035, .09), (.035, .69), (.10, .715)], 'no2', F3(20, 12, 8), L=9); lathe(x, y, .715, [(.40, 0), (.42, .004), (.42, .032)], 'ske', F3(28, 18, 10), L=9); lathe(x, y, .747, [(.42, 0), (.41, .004), (0, .004)], 'tbl', F3(28, 18, 10), L=9); dessus(x, y, .751, k)
def dessus(x, y, z, k):
    lathe(x+.02, y+.24, z, [(.045, 0), (.05, .018), (.042, .018), (.036, .006), (0, .006)], ('jau2', 'ske', 'no1')[k % 3], F3(12, 8, 6), L=9)   # le cendrier
    if not LOIN: bx(x+.12, x+.20, y+.16, y+.24, z, z+.11, 'chr', .01, 9); bx(x+.128, x+.192, y+.155, y+.162, z+.02, z+.09, 'tbl', .001, 9)   # les serviettes
def box(s, y):   # le box : deux banquettes rouges à dossier capitonné, la table entre elles
    x0, x1 = sorted((s*(W-.05), s*(W-1.5))); k = int(y*2)
    for q in S2:
        yy = y+q*.92; a, b = sorted((yy-q*.06, yy-q*.50)); bx(x0, x1, a+.03, b-.03, .06, .34, 'bou', .01, .8); bx(x0, x1, a, b, .34, .47, 'ske', .045, .5)
        a, b = sorted((yy-q*.10, yy+q*.03)); bx(x0, x1, a, b, .40, 1.08, 'ske', .04, .5); n = 5; [bx(x0+(i+.04)*(x1-x0)/n, x0+(i+.96)*(x1-x0)/n, *sorted((yy-q*.10, yy-q*.145)), .56, 1.0, 'sk2' if i % 2 else 'ske', .02, 9) for i in range(n)]; bx(x0, x1, *sorted((yy-q*.11, yy+q*.03)), 1.08, 1.13, 'bou', .012, .8)
        X = -s*0+ (x0 if s > 0 else x1); bx(X-.03, X+.03, *sorted((yy-q*.50, yy+q*.03)), .06, 1.0 if 0 else .62, 'bou', .012, 9)
    a, b = sorted((s*(W-.02), s*(W-1.38))); bx(a, b, y-.33, y+.33, .72, .755, 'ske', .010, .7); bx(a+.012, b-.012, y-.318, y+.318, .755, .762, 'tbl', .003, .7); lathe(s*(W-.75), y, 0, [(.24, 0), (.22, .03), (.05, .06), (.04, .72)], 'no2', F3(16, 10, 7), L=9); dessus(s*(W-.25)-.1, y-.15, .762, k)
def jardin(x0, x1, y, seed):   # la jardinière qui sépare les tables de la file
    bx(x0, x1, y-.17, y+.17, 0, .86, 'bou', .012, .7); bx(x0-.02, x1+.02, y-.19, y+.19, .86, .92, 'ske', .012, .8); bx(x0+.04, x1-.04, y-.14, y+.14, .90, .925, 'ter', .002, 9); R = np.random.default_rng(seed); n = int((x1-x0)/.24)
    for i in range(n): feuilles(x0+(i+.5)*(x1-x0)/n, y, .92, .06, .55+.18*(i % 2), F3(15, 8, 4), R)
    if not LOIN: [bx(a+.05, a+.55, y-.176, y-.168, .30, .56, 'sk2', .001, 9) for a in AF(x0+.15, x1-.5, .8)]; [logo(a+.30, .43, .42, .16, y-.180) for a in AF(x0+.15, x1-.5, .8)]
def poubelle(s, y):   # le meuble à plateaux : « MERCI », la trappe, la pile
    with G.at(s*(W-.02), y, 0, rz=-s*pi/2):
        bx(-.48, .48, -.58, 0, .05, 1.16, 'tbl', .012, 9); bx(-.50, .50, -.60, 0, 1.16, 1.21, 'ske', .012, 9); [bx(*sorted((q*.03, q*.43)), -.592, -.575, .70, 1.0, 'chr', .012, 9) for q in S2]; [bx(*sorted((q*.07, q*.39)), -.598, -.588, .74, .96, 'ske', .010, 9) for q in S2]; [lettres('MERCI', q*.23, -.600, .83, .055, .001, 'fbl', SAN) for q in S2]; bx(-.44, .44, -.59, -.575, .10, .60, 'cr1', .008, 9); logo(0, .36, .56, .20, -.594)
        [bx(-.42, .02, -.50, -.18, 1.21+k*.022, 1.228+k*.022, ('ske', 'sk2')[k % 2], .006, 9) for k in range(F3(12, 9, 5))]; plante(.28, -.28, 1.21, .11, np.random.default_rng(int(y*7)), .45)
def caisse_f(x, y, z):   # la caisse de 1990 : le clavier à touches de couleur, l'afficheur vert, le ticket
    bx(x-.24, x+.24, y-.18, y+.24, z, z+.13, 'cr1', .012, 9); bx(x-.22, x+.22, y-.19, y-.175, z+.025, z+.105, 'tbl', .004, 9); G.add([(x-.24, y+.22, z+.13), (x+.24, y+.22, z+.13), (x+.24, y-.10, z+.26), (x-.24, y-.10, z+.26)], [np.array([[1, 0, 3, 2]])], 'no2', L=9); bx(x-.24, x+.24, y-.16, y-.09, z+.13, z+.265, 'cr1', .008, 9)
    if not LOIN: [bx(x-.20+c*.052, x-.158+c*.052, y+.17-r*.05, y+.205-r*.05, z+.15+r*.020, z+.166+r*.020, ('tbl', 'jau2', 'ske', 'bl1', 've1', 'tbl')[(c*2+r*3) % 6], .003, 9) for c in range(8) for r in range(5 if not MOB else 3)]
    bx(x-.02, x+.02, y-.13, y-.10, z+.26, z+.36, 'chr', .003, 9); bx(x-.15, x+.15, y-.17, y-.07, z+.36, z+.47, 'no1', .008, 9); [lettres('0,00', x, *q) for q in ((y-.172, z+.392, .045, .001, 've1', SAN),)]; bx(x+.13, x+.20, y-.08, y-.02, z+.26, z+.33, 'fbl', .001, 9)
def comptoir_f():
    a, b, y0, y1 = -5.6, 5.6, 10.3, 10.98
    bx(a, b, y0+.06, y1, 0, 1.02, 'tbl', .006, .7); bx(a, b, y0+.05, y1, 0, .12, 'no2', .004, 9); bx(a-.05, b+.05, y0, y1+.04, 1.02, 1.075, 'inx', .012, .6); [bx(a, b, y0+.035, y0+.06, z, z+h, m, .004, .9) for z, h, m in ((.90, .12, 'ske'), (.865, .03, 'jau2'), (.14, .10, 'ske'), (.245, .025, 'jau2'))]
    [logo(x, .565, 1.35, .42, y0+.055, ep=.0) for x in (-4.55, -2.6, 0, 2.6, 4.55)]; tube([(a, y0-.10, .16), (b, y0-.10, .16)], .022, 'chr', 7, L=9); [tube([(x, y0-.10, .16), (x, y0+.06, .16)], .014, 'chr', 5, L=9) for x in np.linspace(a+.2, b-.2, 8)]
    for i, x in enumerate((-3.9, -1.3, 1.3, 3.9)):
        caisse_f(x, 10.72, 1.075); bx(x+.42, x+.86, 10.36, 10.68, 1.075, 1.093, 'sk2', .008, 9); bx(x+.44, x+.84, 10.38, 10.66, 1.088, 1.0945, 'fbl', .001, 9)
        if not LOIN: [lathe(x-.55+q*.11, 10.80, 1.075, [(.030, 0), (.038, .11*k), (0, .11*k)], 'fbl', F3(10, 7, 5), L=9) for q, k in enumerate((2, 3, 1.6))]; [bx(x-.62+q*.09, x-.55+q*.09, 10.48, 10.53, 1.075, 1.13, ('jau2', 'ske', 'or1')[q], .004, 9) for q in range(3)]
    for s in S2: bx(*sorted((s*5.6, s*5.5)), 10.98, YM, 0, 1.02, 'tbl', .006, .8); bx(*sorted((s*5.64, s*5.46)), 10.98, YM, 1.02, 1.07, 'ske', .010, .8)
    # les barrières chromées de la file
    for x in (-2.6, 0, 2.6): [(lathe(x, y, 0, [(.13, 0), (.12, .02), (.022, .03), (.022, .95)], 'chr', F3(14, 9, 6), L=9), boule(x, y, .97, .038, 'ske', nu=9, nv=6)) for y in (8.95, 9.85)]; [tube([(x, 8.95, z), (x, 9.85, z)], .016, 'chr', 6, L=9) for z in (.50, .90)]
def cuisine_f():   # le mur des menus percé du passe ; derrière, l'inox, les hottes, les friteuses, les plaques
    mur_l('x', YM, -1, -W, W, [(-3.1, 3.1, 1.12, 2.12)], H_, 'mrf', False); face_m('x', YM, -1, -5.5, -3.1, 0, 2.2, 'fai2', .01); face_m('x', YM, -1, 3.1, 5.5, 0, 2.2, 'fai2', .01); face_m('x', YM, -1, -3.1, 3.1, 0, 1.12, 'inx', .012); bx(-3.2, 3.2, YM-.30, YM+.25, 1.08, 1.13, 'inx', .010, .8); ebras('x', YM, YM+.20, -3.1, 3.1, 1.12, 2.12, 'inx'); bandeau('x', YM, -1, -W, W, 3.70) if 0 else None
    # la rampe des hamburgers : la tôle penchée, les couloirs, les boîtes et les papiers
    n = 9
    for j, (z0, y0) in enumerate(((1.15, YM-.28), (1.62, YM-.20))):
        nappe([[(x, y0+t*.55, z0+t*.20) for x in np.linspace(-2.9, 2.9, 7)] for t in (0, 1)], 'inx', vers=(0, -.3, 1), L=9); bx(-2.9, 2.9, y0-.015, y0, z0-.01, z0+.05, 'inx', .003, 9)
        for i in range(n+1): x = -2.9+i*5.8/n; G.add([(x, y0, z0), (x, y0+.55, z0+.20), (x, y0+.55, z0+.29), (x, y0, z0+.09)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'chr', L=9)
        for i in range(n):
            x = -2.9+(i+.5)*5.8/n; k = (i*3+j*5) % 7
            for q in range((k % 4) if not LOIN else 1):
                t = .10+q*.24; yy, zz = y0+t*.55, z0+t*.20; m = ('ske', 'jau2', 'fbl', 've1', 'or1')[(i+j*2) % 5]
                if (i+j) % 2: bx(x-.09, x+.09, yy-.055, yy+.055, zz, zz+.075, m, .012, 9); bx(x-.092, x+.092, yy-.057, yy+.057, zz+.034, zz+.040, 'tbl', .001, 9)
                else: boule(x, yy, zz+.040, .062, m, (1.9, .85, .68), 10, 6)
    bx(-3.1, 3.1, YM-.26, YM+.10, 2.02, 2.10, 'inx', .010, .8)
    # la cuisine
    nappe([[(x, P, z) for x in np.linspace(-W, W, 17)] for z in np.linspace(0, H_, 7)], 'fai2', vers=(0, -1, 0), L=9); bx(-6, 6, P-.85, P-.05, 0, .92, 'inx', .012, .8); bx(-5, 5, P-1.1, P, 2.15, 2.75, 'inx', .02, .8); [bx(x-.45, x+.45, P-1.12, P-1.09, 2.22, 2.40, 'no2', .004, 9) for x in AF(-4, 4.1, 1.33)]
    for x in (-3.2, -1.8): bx(x-.6, x+.6, P-.80, P-.10, .92, .98, 'no2', .008, 9); [boule(x-.45+q*.18, P-.55+r*.2, .99, .055, 'ist', (1, 1, .3), 8, 4) for q in range(6) for r in range(2 if not LOIN else 1)]
    for x in (.6, 1.4, 2.2): bx(x-.33, x+.33, P-.80, P-.10, .92, 1.06, 'inx', .012, 9); bx(x-.26, x+.26, P-.72, P-.20, 1.05, 1.064, 'ifr', .002, 9); bx(x-.24, x+.24, P-.95, P-.45, 1.06, 1.18, 'chr', .01, 9); tube([(x, P-.95, 1.17), (x, P-1.20, 1.24)], .014, 'no1', 6, L=9)
    [bx(x-.28, x+.28, P-.45, P-.10, .92, 1.5, 'inx', .012, 9) for x in (3.6, 4.4)]; [bx(-5.6+k*.42, -5.24+k*.42, P-.6, P-.2, .92, 1.10+.06*(k % 2), ('ipn', 'ipd')[k % 2], .03, 9) for k in range(3)]
    # de part et d'autre du passe : boissons, milk-shakes, glaces, café
    for x0, x1 in ((-5.45, -3.15), (3.15, 5.45)): bx(x0, x1, YM-.62, YM, 0, .90, 'inx', .012, .7); bx(x0, x1, YM-.64, YM, .90, .94, 'inx', .008, .7)
    with G.at(-4.7, YM, 0):   # la fontaine à boissons
        bx(-.62, .62, -.50, 0, .94, 1.80, 'chr', .02, 9); bx(-.58, .58, -.52, -.48, 1.42, 1.76, 'no1', .006, 9); [(bx(-.50+q*.25-.09, -.50+q*.25+.09, -.532, -.515, 1.50, 1.70, ('ske', 'or1', 'jau2', 've1', 'ist')[q], .004, 9), bx(-.50+q*.25-.025, -.50+q*.25+.025, -.55, -.48, 1.32, 1.42, 'no1', .006, 9)) for q in range(5)]; bx(-.58, .58, -.60, -.48, .94, .98, 'no2', .004, 9); [gob3(-.50+q*.25, -.54, .98) for q in (0, 2, 3)]
    with G.at(-3.55, YM, 0): bx(-.30, .30, -.45, 0, .94, 1.72, 'ros2', .03, 9); [bx(-.15+q*.30-.03, -.15+q*.30+.03, -.52, -.42, 1.35, 1.45, 'chr', .008, 9) for q in S2 if 0]; [bx(q-.03, q+.03, -.52, -.43, 1.34, 1.46, 'chr', .008, 9) for q in (-.14, .14)]; lettres('MILK-SHAKE', 0, -.456, 1.58, .07, .001, 'fbl', SAN); [gob3(q, -.50, .94) for q in (-.14, .14)]
    with G.at(3.6, YM, 0): bx(-.32, .32, -.48, 0, .94, 1.78, 'fbl', .03, 9); lettres('SUNDAE', 0, -.486, 1.62, .085, .001, 'ske', SAN); [(bx(q-.035, q+.035, -.55, -.46, 1.36, 1.48, 'chr', .01, 9)) for q in (-.13, .13)]; [lathe(-.20+q*.20, -.40, 1.78, [(.05, 0), (.075, .16), (0, .16)], ('ske', 'imd', 'ist')[q], F3(12, 8, 6), L=9) for q in range(3)]
    with G.at(4.75, YM, 0): bx(-.45, .45, -.42, 0, .94, 1.40, 'inx', .02, 9); [lathe(-.22+q*.44, -.30, 1.40, [(.075, 0), (.095, .05), (.095, .14), (.05, .19), (.055, .20), (0, .20)], 'glc', F3(16, 10, 7), L=9) for q in (0, 1)]; [bx(-.36+q*.13, -.27+q*.13, -.43, -.41, 1.22, 1.30, ('ske', 'no1', 've1')[q % 3], .003, 9) for q in range(6)]; [lathe(-.30+q*.12, -.52, .94, [(.030, 0), (.040, .05), (.040, .08), (0, .07)], 'fbl', F3(10, 7, 5), L=9) for q in range(5)]
    # le caisson des menus, les portes
    bx(-5.35, 5.35, YM-.34, YM-.02, 2.30, 3.52, 'fbr', .015, .8); bx(-5.42, 5.42, YM-.37, YM-.02, 3.52, 3.60, 'ske', .010, .8); bx(-5.42, 5.42, YM-.37, YM-.02, 2.23, 2.30, 'ske', .010, .8)
    with G.at(0, YM-.05, 0): logo(0, 4.07, 2.7, .82, -.05, ep=.05, mot=0)
    for x, t in ((-6.7, 'PRIVÉ'), (6.75, 'TOILETTES')):
        with G.at(x, YM, 0): bx(-.50, .50, -.05, 0, 0, 2.12, 'fbr', .01, 9); bx(-.43, .43, -.065, -.045, .02, 2.06, 'ske', .008, 9); bx(-.30, .30, -.072, -.06, 1.15, 1.85, 'sk2', .008, 9); boule(.35, -.10, 1.02, .03, 'chr', nu=9, nv=6); bx(-.42, .42, -.05, -.02, 2.22, 2.44, 'fbl', .006, 9); lettres(t, 0, -.052, 2.285, .095, .002, 'ske', SAN)
    soubass('x', YM, -1, -W, -7.25); soubass('x', YM, -1, -6.15, -5.65); soubass('x', YM, -1, 5.65, 6.2); soubass('x', YM, -1, 7.3, W)
def gob3(x, y, z, m='iro_'): lathe(x, y, z, [(.030, 0), (.034, .035)], 'fbl', F3(12, 8, 6), L=9); lathe(x, y, z+.035, [(.034, 0), (.039, .055)], m, F3(12, 8, 6), L=9); lathe(x, y, z+.09, [(.039, 0), (.042, .03), (.045, .03), (.045, .038), (0, .038)], 'fbl', F3(12, 8, 6), L=9); LOIN or tube([(x+.01, y, z+.12), (x+.025, y+.01, z+.21)], .004, 'ske', 5, L=9)
SUSP = [(s*(W-.85), y) for s in S2 for y in (2.5, 4.5, 6.5)]+[(s*3.35, y) for s in S2 for y in (2.7, 5.3)]
def lampes_f():   # les abat-jour rouges au bout de leur fil
    for x, y in SUSP: z = 1.92; tube([(x, y, z+.30), (x, y, H_)], .007, 'no1', 5, L=9); lathe(x, y, z, [(.23, 0), (.225, .05), (.16, .17), (.05, .27), (.03, .33)], 'ske', F3(24, 14, 8), L=9); nappe([[(x+r*math.cos(t), y+r*math.sin(t), z+h) for t in np.linspace(0, 2*pi, F3(25, 15, 9))] for r, h in ((.228, .002), (.155, .165), (.04, .26))], 'fbl', vers=(0, 0, -1), L=9)
def divers_f():
    [box(s, y) for s in S2 for y in (2.5, 4.5, 6.5)]
    for i, (x, y) in enumerate(((-3.35, 2.7), (-3.35, 5.3), (3.35, 2.7), (3.35, 5.3))): table_r(x, y, i); [chaise_f(x+q*.66, y+.02*q, -q*pi/2+(.10 if i % 2 else -.07)) for q in S2]
    jardin(-5.6, -1.9, 7.85, 5); jardin(1.9, 5.6, 7.85, 9); poubelle(-1, 9.1); poubelle(1, 9.1)
    # la chaise haute des petits, les ballons, le téléviseur accroché, l'horloge
    with G.at(-5.0, 9.75, 0):
        [boule(.16*math.cos(k*2.1)*(1+k*.12), .16*math.sin(k*2.1)*(1+k*.12), 2.35+.17*(k % 4), .125, ('ske', 'jau2', 'bl1', 've1', 'or1', 'fbl')[k % 6], (1, 1, 1.18), F3(14, 9, 6), F3(9, 6, 4)) for k in range(7)]; [tube([(.16*math.cos(k*2.1)*(1+k*.12), .16*math.sin(k*2.1)*(1+k*.12), 2.21+.17*(k % 4)), (0, 0, .28)], .0025, 'fbl', 3, L=9) for k in range(7)]; bx(-.16, .16, -.16, .16, 0, .28, 'bl1', .02, 9)
    with G.at(6.9, .75, 0, rz=-pi*.80): bx(-.42, .42, .0, .55, 2.72, 3.40, 'no1', .03, 9); bx(-.36, .36, -.02, .02, 2.78, 3.34, 'no2', .01, 9); [tube([(q*.3, .28, 3.40), (q*.3, .28, H_)], .016, 'chr', 6, L=9) for q in S2]; bx(-.45, .45, -.04, .58, 2.68, 2.72, 'chr', .008, 9)
    with G.at(0, YM, 0): lathe_y0(4.6, -.0, 4.05, [(.25, 0), (.25, .05), (.225, .06), (.22, .04), (0, .042)], 'ske'); lathe_y0(4.6, -.045, 4.05, [(.215, 0), (0, .001)], 'fbl'); [bx(4.6+.18*math.sin(a)-.008, 4.6+.18*math.sin(a)+.008, -.050, -.046, 4.05+.18*math.cos(a)-.018, 4.05+.18*math.cos(a)+.018, 'no1', .001, 9) for a in AF(12)*pi/6]; tube([(4.6, -.052, 4.05), (4.6-.09, -.052, 4.09)], .009, 'no1', 5, L=9); tube([(4.6, -.053, 4.05), (4.6+.03, -.053, 4.21)], .006, 'no1', 5, L=9)
    with G.at(W, 0, 0, rz=-pi/2):   # le règlement, le téléphone à pièces
        x = -11.4; bx(x-.17, x+.17, -.16, 0, 1.15, 1.68, 'gaz' if 'gaz' in MAT else 'no2', .02, 9); [bx(x-.02+c*.045-.016, x-.02+c*.045+.016, -.170, -.158, 1.28+r*.05, 1.315+r*.05, 'chr', .002, 9) for c in range(3) for r in range(4)]; tube([(x-.115, -.19, 1.28), (x-.115, -.21, 1.42), (x-.115, -.19, 1.56)], [.024, .014, .024], 'no1', 8, L=9); lisr([(x-.115, -.19, 1.27), (x-.10, -.20, 1.0), (x+.02, -.16, .97), (x+.10, -.10, 1.15)], .006, 'chr', 5, 7); lettres('TÉLÉPHONE', x, -.03, 1.82, .07, .002, 'ske', SAN)
MENU = (('LES LONGBURGERS', (('Longburger', '17,50'), ('Longburgercheese', '19,00'), ('Perfect rôti', '18,00'), ('Perfect jambon', '18,00'), ('Perfect poulet', '18,00'), ('Perfect poisson', '17,00'))),
    ('LES HAMBURGERS', (('Big Freetime', '21,00'), ('Hamburger maxi', '15,00'), ('Cheeseburger maxi', '16,50'), ('Cheeseburger & jambon', '14,00'), ('MENU FREETIME', '33,00'), ('burger, frites, boisson', ''))),
    ('FRITES & SALADES', (('Frites, portion mini', '6,00'), ('Frites, portion normale', '9,00'), ('Salade française', '19,00'), ('Salade japonaise', '21,00'), ('Salade californienne', '21,00'), ('Délices pomme, abricot', '8,00'))),
    ('BOISSONS & DESSERTS', (('Cola, orange, jus', '7,00'), ('Bière', '10,00'), ('Milkshake', '11,00'), ('Café, chocolat', '5,00'), ('Super Sundae', '12,00'), ('pêche, fraise, chocolat', ''))))
def lumieres():   # ce qui brille : les menus, les pavés du plafond, les ampoules, l'enseigne
    y = YM-.345
    for i, (t, L_) in enumerate(MENU):
        x = -3.98+i*2.653; quad_(x-1.27, x+1.27, y, 2.35, 3.48, 'vbl'); quad_(x-1.27, x+1.27, y-.003, 3.27, 3.48, 'vro'); lettres(t, x, y-.006, 3.325, .10, .001, 'vbl', SAN); k = i % 4; q = y-.006; c = 2.98
        burger(x-.80, c+.02, .74, q, 1, 0) if k == 0 else burger(x-.82, c, .62, q, 0, 0) if k == 1 else (frites(x-1.0, c, .30, q), gobelet(x-.62, c, .22, q)) if k == 2 else (glace(x-1.0, c-.02, .32, q), gobelet(x-.62, c, .24, q))
        burger(x-.80, 2.58, .66, q, 1, 1+i % 2) if k < 2 else (burger(x-.80, 2.58, .56, q, 1, 2) if k == 2 else frites(x-.80, 2.58, .30, q))
        if LOIN: continue
        for j, (n, p) in enumerate(L_):
            z = 3.10-j*.133; m = 'vno' if p else 'vro'; o = len(n)*.0305*.5; lettres(n, x-.33+min(o, .62), y-.005, z, .062 if n[0].isupper() else .05, .0008, 'vro' if n.isupper() else m, SAN, 1. if len(n) < 21 else .85); p and lettres(p, x+1.10, y-.005, z, .064, .0008, 'vro', SAN)
    for x in (-5.3, 0, 5.3):
        for y_ in (1.8, 5.5, 9.4): bx(x-.62, x+.62, y_-.32, y_+.32, H_-.035, H_-.006, 'vam', .006, 9)
    [bx(x-.5, x+.5, 13.6, 13.9, H_-.05, H_-.01, 'vbl', .006, 9) for x in (-3, 0, 3)]; [boule(x, y_, 1.99, .055, 'vbl', nu=F3(10, 7, 5), nv=F3(7, 5, 3)) for x, y_ in SUSP]
    lettres('free time', 0, YM-.115, 3.93, .32, .02, 'vbl', FAT, .92)
    with G.at(0, 0, 0): [boule(s*W-s*.12, y_, 2.44, .05, 'vam', nu=8, nv=5) for s in S2 for y_ in (3.5, 5.5)]
def dehors_f():   # par les vitres : le trottoir, la rue de Dunkerque, la gare du Nord et ses statues
    carreau(-60, 60, -4, -.16, -.03, 'rtr'); carreau(-60, 60, -20, -4, -.16, 'rch'); carreau(-60, 60, -38, -20, -.03, 'rtr'); [carreau(x-.25, x+.25, -19, -16, -.155, 'rcl') for x in AF(-6, 6.1, 1.)]
    nappe([[(x, -75, z) for x in np.linspace(-110, 110, 5)] for z in (-.2, 20)], 'rcl', vers=(0, 1, 0), L=99); nappe([[(x, -75, z) for x in np.linspace(-110, 110, 5)] for z in (20, 75)], 'rci', vers=(0, 1, 0), L=99)
    with G.at(0, -38, 0, rz=pi):   # la façade : le pavillon central, sa grande baie en éventail, les deux ailes, les pilastres jumelés
        b = lambda *q: bt(*q); arc = lambda cx, r, z0, y, m, n=17: plat_([(cx-r, 0 if z0 is None else 0)]+[(cx+r*math.cos(t), z0+r*math.sin(t)) for t in np.linspace(pi, 0, n)]+[(cx+r, 0)], y, m)
        b(-46, 46, 0, 4, 0, 11.5, 'rpi'); b(-46.4, 46.4, -.5, 4, 11.5, 12.6, 'rp2'); b(-12, 12, -1.6, 4, 0, 19, 'rpi'); G.add([(-13, -2.0, 19), (13, -2.0, 19), (0, -2.0, 26)], [np.array([[0, 1, 2]])], 'rp2', L=99); G.add([(-10.5, -2.06, 19.6), (10.5, -2.06, 19.6), (0, -2.06, 25)], [np.array([[0, 1, 2]])], 'rpi', L=99); b(-13, 13, -2.1, 4, 18.4, 19.2, 'rp2'); arc(0, 7.2, 8.8, -1.66, 'rp2', 25); arc(0, 6.4, 8.8, -1.70, 'rvi', 25)
        [G.add([(6.4*math.cos(t)*k+w*math.sin(t), -1.74, 8.8+6.4*math.sin(t)*k-w*math.cos(t)) for k, w in ((.12, -.12), (1, -.12), (1, .12), (.12, .12))], [np.array([[0, 1, 2, 3]])], 'rp2', L=99) for t in np.linspace(.25, pi-.25, 9)]; [quad_(x-.14, x+.14, -1.74, 0, 8.8, 'rp2') for x in np.linspace(-6.4, 6.4, 9)]; quad_(-6.4, 6.4, -1.75, 8.5, 9.1, 'rp2'); ovale(0, 21.7, 1.7, 1.7, -2.12, 'rp3', n=(25, 17, 11)); ovale(0, 21.7, 1.4, 1.4, -2.16, 'rcl', n=(25, 17, 11)); quad_(-.08, .08, -2.2, 21.7, 22.8, 'no1'); quad_(-.7, .05, -2.2, 21.62, 21.78, 'no1')
        for s in S2:
            for x in (9.2, 11.): b(*sorted((s*x-.45, s*x+.45)), -2.0, -1.6, 0, 18, 'rp2')
            for x in (17, 24, 31, 38.5): arc(s*x, 2.5, 6.6, -.06, 'rp2'); arc(s*x, 2.1, 6.6, -.10, 'rvi'); [quad_(s*x+q-.07, s*x+q+.07, -.13, 0, 8.6-abs(q)*.5, 'rp2') for q in (-.8, .8)]; quad_(s*x-2.1, s*x+2.1, -.13, 6.4, 6.7, 'rp2')
            for x in (13.6, 20.5, 27.5, 34.8, 42.5): b(s*x-.5, s*x+.5, -.6, 0, 0, 11.5, 'rp2'); statue_l(s*x, -.2, 12.6, 1.)
            statue_l(s*12, -1.4, 19.2, 1.1)
        statue_l(0, -1.6, 26, 1.35); lettres('NORD', 0, -1.95, 17.2, .85, .05, 'rp3', SER, 1.2) if 0 else None; lettres('CHEMIN DE FER DU NORD', 0, -2.12, 18.55, .5, .02, 'rp3', SER, 1.2) if not LOIN else None
    for x in (-13, -5.2, 6.5, 15): tube([(x, -4.6, -.1), (x, -4.6, 5.2)], [.10, .05], 'rve', 6, L=9); boule(x, -4.6, 5.45, .30, 'vam', nu=9, nv=6)
    for x, c in ((-10, 'bl1'), (-4.4, 'fbl'), (8.6, 'ske')):   # quelques voitures garées
        bx(x-2.0, x+2.0, -6.9, -5.2, .28, .82, c, .12, 9); bx(x-1.1, x+1.25, -6.75, -5.35, .80, 1.36, c, .16, 9); bx(x-1.0, x+1.15, -5.36, -5.32, .88, 1.28, 'rvi', .05, 9); [lathe_y0(x+q*1.25, -5.18, .30, [(.30, 0), (.30, .06), (.16, .07), (0, .06)], 'no1') for q in S2]; [lathe_y0(x+q*1.25, -5.18, .30, [(.30, 0), (.30, -.02), (0, -.02)], 'no1') for q in S2]
def statue_l(x, y, z, k): lathe(x, y, z, [(.55*k, 0), (.5*k, .3*k), (.42*k, 1.2*k), (.5*k, 1.9*k), (.34*k, 2.4*k), (.12*k, 2.6*k), (.22*k, 2.85*k), (.15*k, 3.1*k), (0, 3.15*k)], 'rp2', F3(10, 7, 5), L=9)
def resto(): G.objet(N('b_ftS')); sols(); murs_i(); comptoir_f(); cuisine_f(); lampes_f(); divers_f(); G.objet(N('v_ftL')); lumieres(); G.objet(N('v_ftR')); dehors_f()
LAMPES['b_ftS'] = [(x, y, 1.80, .55) for x, y in SUSP]+[(x, y, 4.3, 1.) for x in (-5.3, 0, 5.3) for y in (1.8, 5.5, 9.4)]+[(x, YM-1.0, 3.0, .7) for x in (-4, -1.3, 1.3, 4)]+[(x, 13.7, 4.2, .9) for x in (-3, 0, 3)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; resto()
SANS_FOND = True
tout(False); [G.objs.__setitem__(n, G.objs.pop(n)) for n in list(G.objs)]
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('freetime_in', sols={n: None for n in G.objs}, vu=('v_ftL', 'v_ftR'), r_l=.05, clair=.16)

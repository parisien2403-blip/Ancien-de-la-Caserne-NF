# Le Corbier, l'intérieur de la galerie marchande : murs lambrissés, plafonds de pin, tomettes, fresque de marqueterie, ascenseur, façade du Yéti, 1550, meubles
#   python corbier_galerie.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut ; « i_g_ » : les morceaux visibles de tous les côtés
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_bout.py').read().split('\ndef passerelle():')[0])
_s = open(_d+'/corbier_bout.py').read(); exec(_s[_s.index('def affiche('):_s.index('\ndef cinema():')])
for n, c, k in (('miel', '#c08a4e', dict(tex='bardage', ech=1.2)), ('mieb', '#d3a468', dict(tex='bardage', ech=1.2)), ('noy', '#6a3c20', dict(tex='bardage', ech=1.4)), ('noyf', '#472612', dict(tex='bardage', ech=1.4)), ('blg', '#8a9395', {}), ('blgf', '#7f888b', {}), ('crep', '#efe6d4', dict(tex='taille', ech=.7)), ('tom', '#a06a50', dict(tex='taille', ech=.8)), ('tom2', '#8c5a44', dict(tex='taille', ech=.8)), ('tom3', '#b07c60', dict(tex='taille', ech=.8)), ('joi', '#5a4338', {}), ('ard1', '#3e4a5a', dict(tex='taille', ech=.8)), ('ard2', '#4a5668', dict(tex='taille', ech=.8)), ('cab', '#e6dcc6', {}), ('mqc', '#9fc0cf', {}), ('mqs', '#e8eef0', {}), ('mqg', '#8b9aa6', {}), ('mqf', '#5f7180', {}), ('mqv', '#6d8a48', {}), ('mqt', '#3f5c36', {}), ('mqo', '#e0a24c', {}), ('moqu', '#5b6670', {}), ('moqr', '#a83a2c', {}), ('chat_', '#a8774a', {}), ('chatf', '#7a4f2c', {})): mat(n, c, **k)
S_ = lambda *a: sorted(a)
def L0(*p): LAMPES[G.cur] = list(p) or [(0, -1.4, 2.7, 1.1, .4)]
def plat(P, y, e, m):   # un aplat découpé dans le plan du mur (sens trigonométrique vu de devant)
    n = len(P); G.add([(x, y-e, z) for x, z in P]+[(x, y, z) for x, z in P], [np.array([list(range(n))]), np.array([[j, j+n, (j+1) % n+n, (j+1) % n] for j in range(n)])], m, L=9 if m.startswith(('mq', 'fl', 'bl', 'suie', 'crem', 'rouge')) else .8, ang=20)
def murs():
    w = 1.
    G.objet(N('i_gmur'))   # 2 m : la plinthe, le lambris de pin, la cimaise, le crépi peigné, la corniche
    lames(-w, w, -.035, 0, .10, .98, 'miel', 4 if LOIN else 14, .006, 3); lz(-w, w, -.055, 0, 0, .13, 'noy', .008, L=1.4); lz(-w, w, -.075, 0, .98, 1.05, 'noy', .012, L=1.4); lz(-w, w, -.05, 0, .90, .98, 'noy', .006, L=1.4)
    g = np.random.default_rng(8); nx, nz = F_(26, 3), F_(22, 3); nappe([[(x, -.012-(0 if LOIN or i in (0, nx-1) else g.uniform(0, .010)), z) for i, x in enumerate(np.linspace(-w, w, nx))] for z in np.linspace(1.05, 3.0, nz)], 'crep', vers=(0, -1, 0), L=.7)
    lz(-w, w, -.08, 0, 2.90, 3.0, 'noy', .012, L=1.4); L0()
    G.objet(N('i_gbar')); lames(-w, w, -.035, 0, .10, 3.0, 'noy', 4 if LOIN else 13, .008, 5); lz(-w, w, -.06, 0, 0, .13, 'noyf', .008, L=1.4); lz(-w, w, -.07, 0, 2.88, 3.0, 'noyf', .012, L=1.4); [lz(x-.05, x+.05, -.075, 0, .1, 2.9, 'noyf', .012, L=1.4) for x in (-w+.05,)]; L0()
    G.objet(N('i_gble')); n = 5 if LOIN else 18
    for i in range(n): z = .1+i*2.8/n; h = 2.8/n; G.add([(-w, -.045, z), (w, -.045, z), (w, -.016, z+h), (-w, -.016, z+h), (-w, 0, z), (w, 0, z)], [np.array([[0, 1, 2, 3], [4, 5, 1, 0]])], 'blg' if i % 3 else 'blgf', L=1.8, ang=20)
    lz(-w, w, -.06, 0, 0, .12, 'noyf', .008, L=1.4); lz(-w, w, -.07, 0, 2.88, 3.0, 'noyf', .012, L=1.4); L0()
    G.objet(N('i_g_lin')); lz(-.5, .5, -.05, .19, 0, 1, 'noy', .01, L=1.4); lz(-.5, .5, -.07, .21, 0, .22, 'noyf', .01, L=1.4); L0((0, -1.2, .2, .8, .4))   # le linteau (1 x 1)
    G.objet(N('i_g_jam')); lz(-.10, .10, -.10, .10, 0, 3.0, 'noyf', .02, L=1.4); L0((0, -1.2, 2.4, .8, .4), (0, 1.2, 2.4, .8, .4))   # le montant d'angle
def dessus():
    w = 1.2
    for nom, a, b, c in (('i_g_pla', 'mieb', 'miel', 'noy'), ('i_g_pls', 'noy', 'noyf', 'noyf')):   # 2,4 m de plafond (la sous-face à zéro)
        G.objet(N(nom)); n = 4 if LOIN else 16; [lz(-w, w, -w+i*2*w/n+.004, -w+(i+1)*2*w/n-.004, .10, .12, a if i % 4 else b, .006, L=1.2) for i in range(n)]
        lz(-w, w, -w, w, .125, .14, c, 0, L=9); [lz(x-.07, x+.07, -w, w, -.02, .12, c, .015, L=1.4) for x in (-.6, .6)]; LAMPES[G.cur] = [(0, 0, -1.6, 1.6, .6)]
    G.objet(N('i_g_lum')); [lz(*q, *r, -.14, .02, 'noy', .012, L=1.4) for q, r in (((-.68, .68), (-.30, -.25)), ((-.68, .68), (.25, .30)), ((-.68, -.63), (-.25, .25)), ((.63, .68), (-.25, .25)))]; lz(-.63, .63, -.25, .25, -.11, -.09, 'lampe_', .01, L=9); LOIN or [lz(x-.012, x+.012, -.25, .25, -.125, -.10, 'noy', .004, L=9) for x in (-.21, .21)]; LAMPES[G.cur] = [(0, 0, -1.2, 1.8, .4)]
    for nom, T_, cab in (('i_g_sol', ('tom', 'tom2', 'tom', 'tom3'), 'crem_'), ('i_g_sob', ('ard1', 'ard2', 'ard1', 'ard2'), 'cab')):   # 2,4 m de carreaux
        G.objet(N(nom)); n = 6; d = 2*w/n; g = np.random.default_rng(3); nappe([[(x, y, .056) for x in (-w, w)] for y in (-w, w)], 'joi' if nom[-1] == 'l' else 'gris1', vers=(0, 0, 1), L=9)
        for i in range(n):
            for j in range(n):
                x, y = -w+(i+.5)*d, -w+(j+.5)*d; m = T_[int(g.integers(4))]; r = d/2-.005; c = .055; Q = [(-r+c, -r), (r-c, -r), (r, -r+c), (r, r-c), (r-c, r), (-r+c, r), (-r, r-c), (-r, -r+c)]; e = 0 if LOIN else .005; k = 8
                if LOIN: G.add([(x+u, y+v, .064) for u, v in Q], [np.array([list(range(k))])], m, L=.8, ang=20)
                else: G.add([(x+u*(1-e/r), y+v*(1-e/r), .066) for u, v in Q]+[(x+u, y+v, .057) for u, v in Q], [np.array([list(range(k))]), np.array([[q, q+k, (q+1) % k+k, (q+1) % k] for q in range(k)])], m, L=.8, ang=30)
                if not LOIN: u, v = x+d/2, y+d/2; s = .048; (abs(u) < w-.01 and abs(v) < w-.01) and G.add([(u-s, v, .066), (u, v-s, .066), (u+s, v, .066), (u, v+s, .066)], [np.array([[0, 1, 2, 3]])], cab, L=9, ang=20)
        LAMPES[G.cur] = [(0, 0, 2.6, 1.6, .5)]
    G.objet(N('i_g_par')); n = 4 if LOIN else 12; g = np.random.default_rng(2)   # 2,4 m de parquet
    for i in range(n): y0, y1 = -w+i*2*w/n, -w+(i+1)*2*w/n; x = -w; b = g.uniform(.4, 1.5); [lz(p+.002, q-.002, y0+.002, y1-.002, .05, .066, m, 0 if LOIN else .003, L=1.2) for p, q, m in ((-w, -w+b, 'noy'), (-w+b, w, 'noyf' if i % 3 == 0 else 'noy'))]
    LAMPES[G.cur] = [(0, 0, 2.6, 1.6, .5)]
def passdedans():   # 3,2 m de passerelle, vue du dedans (le plancher à 0,5 ; les parois à ±1,5)
    w = 1.6; G.objet(N('i_g_pas'))
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):   # la paroi du fond (y = +1,5), qui regarde -y
            lames(-w, w, 1.47, 1.50, .60, 1.30, 'miel', 4 if LOIN else 22, .006, 3); lames(-w, w, 1.47, 1.50, 2.22, 2.62, 'miel', 4 if LOIN else 22, .006, 5); [lames(*q, 1.47, 1.50, 1.30, 2.22, 'miel', 2 if LOIN else 6, .006, 6) for q in ((-w, -.72), (.72, w))]
            lz(-w, w, 1.44, 1.5, .5, .64, 'noy', .01, L=1.4); lz(-.80, .80, 1.38, 1.5, 1.24, 1.31, 'noy', .012, L=1.4); lz(-.80, .80, 1.43, 1.5, 2.20, 2.28, 'noy', .012, L=1.4); [lz(s*.76-.04, s*.76+.04, 1.43, 1.5, 1.3, 2.2, 'noy', .01, L=1.4) for s in S2]
            tube([(-w, 1.36, 1.46-.02), (w, 1.36, 1.46-.02)], .024, 'noy', F_(8, 5), L=9) if False else None
            lz(-w-.07, -w+.07, 1.38, 1.5, .5, 2.70, 'noy', .015, L=1.4)
            n = 3 if LOIN else 12
            for i in range(n): a, b = i/n, (i+1)/n; f = lambda t: (1.52*(1-t), 2.60+.98*t); (y0, z0), (y1, z1) = f(a), f(b); G.add([(-w, y0, z0), (w, y0, z0), (w, y1+.004, z1-.003), (-w, y1+.004, z1-.003)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'mieb' if i % 4 else 'miel', L=1.2, ang=20)
            poutre((-w, 1.50, 2.56), (-w, 0, 3.52), .16, .16, .12, 'noy', (1, 0, 0), L=1.4)
    lz(-w-.06, -w+.06, -1.5, 1.5, 2.60, 2.76, 'noy', .015, L=1.4); lz(-w-.05, -w+.05, -.05, .05, 2.76, 3.5, 'noy', .01, L=1.4); lz(-w, w, -.08, .08, 3.44, 3.58, 'noyf', .015, L=1.4)
    n = 5 if LOIN else 20; [lz(-w, w, -1.46+i*2.92/n+.002, -1.46+(i+1)*2.92/n-.002, .49, .512, 'noy' if i % 3 else 'noyf', .003, L=1.4) for i in range(n)]; lz(-w, w, -.45, .45, .512, .522, 'moqr', .003, L=9); [lz(-w, w, *S_(s*.40, s*.37), .522, .526, 'crem_', 0, L=9) for s in S2]
    lathe(-w, 0, 2.30, [(.02, .30), (.10, .22), (.14, .02), (.12, 0)], 'noyf', F_(12, 6), L=9, ferme=False); lathe(-w, 0, 2.29, [(0, 0), (.115, .01), (.115, .14)], 'lampe_', F_(12, 6), L=9); LAMPES[G.cur] = [(-1.6, 0, 2.2, 1.0, .3), (0, 0, 2.3, .9, .3), (1.6, 0, 2.2, 1.0, .3)]
    G.objet(N('p_gvit'))   # les vitres et leurs rideaux, éclairés par le jour
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):
            nappe([[(x, 1.485, z) for x in (-.74, .74)] for z in (1.3, 2.22)], 'mqs', vers=(0, -1, 0), L=9)
            for s in S2: nappe([[(s*(.74-(.42-.18*(2.2-z))*t), 1.45-.018*math.sin(t*22), z) for t in np.linspace(0, 1, F_(16, 4))] for z in np.linspace(2.2, 1.32, F_(4, 2))], 'rideau', vers=(0, -1, 0), L=9)
            lz(-.02, .02, 1.45, 1.49, 1.3, 2.2, 'noy', .004, L=9); lz(-.74, .74, 1.45, 1.49, 1.86, 1.90, 'noy', .004, L=9)
def fenetres():   # le couloir des grandes fenêtres, la travée de 2,2 m : le soubassement, la balustrade, le poteau, le linteau
    G.objet(N('i_gfet')); w = 1.1
    lames(-w, w, -.03, .05, .08, .55, 'miel', 4 if LOIN else 15, .006, 3); lz(-w, w, -.06, .06, 0, .12, 'noy', .01, L=1.4); lz(-w, w, -.12, .07, .55, .62, 'noy', .015, L=1.4); lz(-w-.08, -w+.08, -.08, .08, 0, 2.9, 'noy', .02, L=1.4); lz(-w, w, -.08, .08, 2.5, 2.9, 'noy', .015, L=1.4); lz(-w, w, -.03, .03, 1.98, 2.03, 'noy', .008, L=1.4)
    for s in S2: poutre((-w+s*.05, -.02, 2.05), (-w+s*.45, -.02, 2.52), .10, .10, .08, 'noy', (0, 1, 0), L=1.4)
    lathe(.2, -.0, .62, [(.10, 0), (.13, .16), (.12, .17), (0, .16)], 'tom', F_(12, 6), L=9); g = np.random.default_rng(5); [feuil(.2+g.uniform(-.1, .1), g.uniform(-.1, .1), .80+g.uniform(0, .1), .10, g, 3) for _ in range(5 if LOIN else 16)]; [fleur(.2+g.uniform(-.13, .13), g.uniform(-.13, .13), .90+g.uniform(0, .08), .05, 'fl8', g) for _ in range(4 if LOIN else 12)]; L0()
    G.objet(N('i_gbal')); decoupe(-w, w, -.02, .08, .86, 'miel', .014, .18, .6); lz(-w, w, -.08, .04, .94, 1.03, 'noy', .02, L=1.4); lz(-w, w, -.05, .01, .14, .20, 'noy', .01, L=1.4); lz(-w-.06, -w+.06, -.08, .04, 0, 1.10, 'noy', .015, L=1.4); lathe(-w, -.02, 1.10, [(.07, 0), (.05, .04), (.075, .09), (0, .15)], 'noy', F_(10, 6), L=9); L0()
    G.objet(N('verre_gfet')); lz(-w+.08, w-.08, .02, .03, .62, 2.5, 'toi_', 0, L=9)
def fresque():   # la montagne en marqueterie, 6,8 x 2,2 m
    G.objet(N('i_gfre')); W, H = 3.3, 1.0; lz(-W-.12, W+.12, -.05, 0, .42, 2.68, 'noyf', .02, L=1.4); profil([(-W, .55), (W, .55), (W, 2.55), (-W, 2.55)], [(-.12, .03), (-.12, .10), (-.05, .13), (.01, .06)], 'noy', L=1.4); Y = -.05; z0 = .55
    plat([(-W, z0), (W, z0), (W, 2.55), (-W, 2.55)], Y, .004, 'mqc'); boule(1.9, Y, 2.18, .17, 'mqo', (1, .15, 1), 24, 8)
    if not LOIN: [plat([(1.9+.23*math.cos(a-.05), 2.18+.23*math.sin(a-.05)), (1.9+.38*math.cos(a), 2.18+.38*math.sin(a)), (1.9+.23*math.cos(a+.05), 2.18+.23*math.sin(a+.05))], Y-.003, .008, 'mqo') for a in np.linspace(0, 2*pi, 17)[:-1]]
    def massif(P, m, e, neige=None):
        for i in range(len(P)-1):   # une facette par versant
            (x0, h0), (x1, h1) = P[i], P[i+1]; plat([(x0, z0), (x1, z0), (x1, z0+h1), (x0, z0+h0)], Y, e, m if i % 2 else ('mqg' if m == 'mqf' else 'mqf' if m == 'mqg' else m))
        if neige:
            for i in range(1, len(P)-1):
                x, h = P[i]
                if h < P[i-1][1] or h < P[i+1][1]: continue
                d = .34*h; f = lambda s: P[i+s]; k = lambda s, q: (x+(f(s)[0]-x)*q, z0+h+(f(s)[1]-h)*q); plat([k(-1, .34), (x-.04, z0+h-d*.62), (x+.02, z0+h-d*.3), (x+.10, z0+h-d*.7), k(1, .38), (x, z0+h)], Y-e, .006, 'mqs')
    massif([(-W, .7), (-2.6, 1.25), (-2.0, .8), (-1.3, 1.62), (-.5, .75), (.3, 1.35), (.9, .85), (1.5, 1.2), (2.3, .7), (2.9, 1.0), (W, .8)], 'mqg', .010, True); massif([(-W, .45), (-2.2, .75), (-1.0, .4), (.1, .72), (1.4, .42), (2.5, .78), (W, .5)], 'mqf', .022, True)
    plat([(-W, z0), (W, z0), (W, z0+.30), (2.0, z0+.22), (.8, z0+.36), (-.6, z0+.24), (-2.0, z0+.40), (-W, z0+.28)], Y, .036, 'mqv'); g = np.random.default_rng(9)
    for i in range(14 if LOIN else 46):
        x = g.uniform(-W+.1, W-.1); h = g.uniform(.20, .46); z = z0+g.uniform(.0, .22); [plat([(x-h*(.28-.07*q), z+h*q*.27), (x+h*(.28-.07*q), z+h*q*.27), (x, z+h*(q*.27+.42))], Y-.036, .012+q*.003, 'mqt' if i % 3 else 'verf') for q in range(3)]
    for x, k in ((-1.5, 1.), (.5, .8)):   # les chalets
        lz(x-.2*k, x+.2*k, Y-.075, Y, z0+.12, z0+.12+.22*k, 'miel', .004, L=.6); plat([(x-.28*k, z0+.10+.22*k), (x+.28*k, z0+.10+.22*k), (x, z0+.12+.44*k)], Y-.05, .034, 'noyf'); [lz(x+s*.09*k-.03, x+s*.09*k+.03, Y-.082, Y-.07, z0+.20, z0+.27, 'flam', 0, L=9) for s in S2]
    tube([(2.95, Y-.045, z0+.25), (1.2, Y-.045, z0+1.05)], .006, 'suie', 4, L=9); [(tube([(u, Y-.045, z0+.25+(2.95-u)*.457), (u, Y-.045, z0+.13+(2.95-u)*.457)], .005, 'suie', 4, L=9), lz(u-.07, u+.07, Y-.06, Y-.035, z0+.05+(2.95-u)*.457, z0+.14+(2.95-u)*.457, 'rouge_', .004, L=9)) for u in np.linspace(2.7, 1.4, 5)]
    lettres('LE CORBIER  1550 m', 0, -.12, .60, .10, .012, 'crem_', SB) if False else None; L0((-2, -1.6, 2.5, 1.0, .4), (2, -1.6, 2.5, 1.0, .4))
def affiches():   # les affiches peintes de la station, encadrées
    for i in range(4):
        G.objet(N(f'i_gaf{i}')); lz(-.46, .46, -.035, 0, 1.12, 2.32, 'noyf', .012, L=1.4); lz(-.41, .41, -.045, -.02, 1.17, 2.27, 'crem_', .003, L=9)
        k = i+4; u0, u1, v0, v1 = (k % 4)/4, (k % 4+1)/4, 1-(k//4+1)/3, 1-(k//4)/3; G.add([(-.37, -.047, 1.21), (.37, -.047, 1.21), (.37, -.047, 2.23), (-.37, -.047, 2.23)], [np.array([[0, 1, 2, 3]])], 'pl_aff', uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)]); L0()
    G.objet(N('i_gski'))   # les vieux skis de bois croisés, la luge, les raquettes
    lz(-1.1, 1.1, -.03, 0, 1.12, 2.42, 'noyf', .015, L=1.4)
    for s in S2:
        with G.at(0, -.05-.02*s, 1.75):
            c, n_ = math.cos(s*.55), math.sin(s*.55); P = [(t*n_+u*c, -t*c+u*n_*1.) for t, u in ()]; pts = [(q*math.cos(s*.5), -.02-(.10*max(0, q-.75)/.25 if q > .75 else 0), q*math.sin(s*.5)*s*s) for q in np.linspace(-.95, .95, 14)]
            for A, B in zip(pts, pts[1:]): poutre(A, B, .075, .075, .016, 'miel' if s > 0 else 'mieb', (-math.sin(s*.5), 0, math.cos(s*.5)), L=1.2)
            lz(-.03+s*.10, .09+s*.10, -.06, -.03, -.05+s*.02, .05+s*.02, 'noyf', .01, L=9)
    for s in S2:   # les raquettes
        P = [(s*.80+.15*math.cos(a), -.06, 1.80+.30*math.sin(a)) for a in np.linspace(0, 2*pi, F_(26, 12))]; tube(P, .014, 'miel', 5, L=9); LOIN or ([tube([(s*.80-.15*math.sqrt(max(0, 1-q*q)), -.055, 1.80+.30*q), (s*.80+.15*math.sqrt(max(0, 1-q*q)), -.055, 1.80+.30*q)], .004, 'corde', 3, L=9) for q in np.linspace(-.85, .85, 9)], [tube([(s*.80+.15*q, -.055, 1.80-.30*math.sqrt(1-q*q)), (s*.80+.15*q, -.055, 1.80+.30*math.sqrt(1-q*q))], .004, 'corde', 3, L=9) for q in (-.6, -.2, .2, .6)])
    lathe(0, -.10, 1.18, [(.13, 0), (.10, .03), (.075, .12), (.04, .16), (.0, .17)], 'or_', F_(18, 9), L=9); lz(-.05, .05, -.12, -.03, 1.33, 1.38, 'noy', .01, L=9); L0()
def ascenseur():   # 2 m : le cadre d'inox, les deux portes à hublot, la cabine éclairée, l'afficheur, les boutons
    G.objet(N('i_gasc'))
    [lz(*S_(s*.80, s*1.0), -.10, .06, 0, 2.6, 'noyf', .015, L=1.4) for s in S2]; lz(-.8, .8, -.10, .06, 2.16, 2.6, 'noyf', .015, L=1.4); profil([(-.78, 0), (.78, 0), (.78, 2.14), (-.78, 2.14)], [(0, .06), (0, .13), (.05, .13), (.05, .06)], 'ac', L=9)
    for s in S2:
        a, b = S_(s*.01, s*.76); [lz(*q, -.04, 0, *r, 'ac', .006, L=9) for q, r in (((a, b), (.02, .95)), ((a, b), (1.95, 2.12)), ((a, a+.14), (.95, 1.95)), ((b-.14, b), (.95, 1.95)))]; LOIN or [lz(a+.03, b-.03, -.044, -.03, z, z+.012, 'grt', .002, L=9) for z in np.arange(.12, .9, .09)]; profil([(a+.14, .95), (b-.14, .95), (b-.14, 1.95), (a+.14, 1.95)], [(0, .04), (0, .055), (.02, .055), (.025, .04)], 'dorc', L=9)
    nappe([[(x, 1.4, z) for x in (-.9, .9)] for z in (0, 2.3)], 'mieb', vers=(0, -1, 0), L=1.2); [nappe([[(s*.9, y, z) for y in (.02, 1.4)] for z in (0, 2.3)], 'miel', vers=(-s, 0, 0), L=1.2) for s in S2]; nappe([[(x, y, .03) for x in (-.9, .9)] for y in (0, 1.4)], 'moqr', vers=(0, 0, 1), L=9); lz(-.9, .9, .02, 1.4, 2.25, 2.3, 'lampe_', 0, L=9); lz(-.55, .55, 1.37, 1.4, 1.0, 1.95, 'mqs', .02, L=9); tube([(-.8, 1.32, .92), (.8, 1.32, .92)], .02, 'dorc', 7, L=9)
    lz(-.24, .24, -.13, -.09, 2.28, 2.46, 'suie', .01, L=9); LOIN or lettres('0', -.08, -.13, 2.315, .10, .006, 'flam', SB); plat([(.04, 2.33), (.14, 2.33), (.09, 2.42)], -.13, .006, 'flam')
    lz(.86, .96, -.12, -.09, 1.02, 1.28, 'ac', .008, L=9); [(lathe_y if 'lathe_y' in globals() else None) and lathe_y(.91, z, -.12, [(0, .012), (.026, .010), (.03, 0)], 'dorc', 12) for z in (1.08, 1.21)] if False else [boule(.91, -.12, z, .026, 'dorc', (1, .4, 1), 12, 6) for z in (1.09, 1.21)]
    LAMPES[G.cur] = [(0, .7, 2.0, 1.1, .2), (0, -1.2, 2.3, .9, .4)]
def yeti():   # la façade du Yéti côté galerie : 5,6 m (l'embrasure de la porte, le comptoir à crêpes, l'enseigne)
    G.objet(N('i_gyet')); w = 2.8
    lames(-w, -1.35, -.05, 0, 0, 2.45, 'noy', 2 if LOIN else 9, .008, 5); lz(-1.42, -1.30, -.10, .05, 0, 2.45, 'noyf', .015, L=1.4); lz(-.22, -.10, -.10, .05, 0, 2.45, 'noyf', .015, L=1.4)
    lames(-1.30, -.22, -.03, 0, .02, 2.2, 'miel', 2 if LOIN else 8, .006, 9); lz(-1.30, -.22, -.05, 0, 2.2, 2.45, 'noyf', .012, L=1.4); lz(-1.16, -.36, -.05, -.02, 1.15, 2.05, 'noyf', .01, L=1.4); [lz(-.76+a*.19-.17, -.76+a*.19+.17, -.055, -.045, 1.60+b*.21-.18, 1.60+b*.21+.18, 'lampe_', .003, L=9) for a in S2 for b in S2]; tube([(-.34, -.03, .95), (-.34, -.10, .97), (-.34, -.10, 1.2), (-.34, -.03, 1.22)], .014, 'fonte', 6, L=9); lettres('OUVERT', -.76, -.066, 1.58, .085, .01, 'rouge_', SB)
    lz(-1.02, -.50, -.066, -.05, 1.55, 1.70, 'crem_', .004, L=9); lames(-.10, w, -.05, 0, 0, .92, 'noy', 4 if LOIN else 18, .008, 5); lz(-.16, w, -.42, .05, .92, .99, 'miel', .02, L=1.2); lz(w-.12, w, -.10, .05, .9, 2.45, 'noyf', .015, L=1.4); lz(-.10, w, -.10, .0, 2.33, 2.45, 'noyf', .012, L=1.4)
    # la cuisine derrière le comptoir
    nappe([[(x, .10, z) for x in (-.10, w)] for z in (.9, 2.45)], 'mieb', vers=(0, -1, 0), L=1.2); [nappe([[(x, y, z) for y in (0, .10)] for z in (.9, 2.45)], 'miel', vers=(v, 0, 0), L=1.2) for x, v in ((-.10, 1), (w, -1))]; nappe([[(x, y, 2.40) for x in (-.1, w)] for y in (0, .10)], 'mieb', vers=(0, 0, -1), L=1.2); lz(-.1, w, -.3, .10, .85, .92, 'miel', 0, L=1.2)
    g = np.random.default_rng(6)
    for z in (1.45, 1.85): lz(0, w-.1, -.10, .10, z, z+.03, 'noyf', .005, L=9); [lathe(.12+i*.17, .0, z+.03, [(.04, 0), (.05, .03), (.045, .13), (.03, .17), (0, .17)] if i % 3 else [(.06, 0), (.07, .08), (.06, .08)], ('rouge_', 'dorc', 'crem_', 'verp', 'mqo')[int(g.integers(5))], F_(9, 5), L=9) for i in range(15)]
    for x in (.45, 1.15): lathe(x, -.19, .99, [(.20, 0), (.21, .05), (.19, .06), (0, .055)], 'fonte', F_(24, 10), L=9); lathe(x, -.19, 1.045, [(.165, 0), (.16, .008), (0, .010)], 'mqo', F_(20, 9), L=9)
    [lathe(1.75+i*.30, -.20, .99, [(.11, 0), (.13, .018), (.11, .012), (0, .012)], 'crem_', F_(18, 8), L=9) for i in range(3)]; [plat([(1.75+i*.30-.08, 1.01), (1.75+i*.30+.08, 1.01), (1.75+i*.30, 1.075)], -.17, .06, 'mqo') for i in range(3)]; [lathe(x, -.30, .99, [(.03, 0), (.035, .10), (.02, .14), (.01, .18)], m, 8, L=9) for x, m in ((-.0, 'rouge_'), (.10, 'mqo'))]
    # l'enseigne : le grand cartouche rouge, les lettres enneigées
    lz(-w, w, -.08, 0, 2.45, 3.3, 'noyf', .02, L=1.4); lz(-1.9, 1.9, -.13, -.05, 2.50, 3.26, 'rouge_', .04, L=9); profil([(-1.88, 2.52), (1.88, 2.52), (1.88, 3.24), (-1.88, 3.24)], [(0, .12), (0, .15), (.03, .15), (.04, .12)], 'dorc', L=9); lettres('LE YÉTI', -.62, -.13, 2.68, .42, .05, 'blanc_', SB); lettres('crêpes', 1.18, -.13, 2.93, .19, .025, 'crem_', SEI); lettres('pizzeria', 1.18, -.13, 2.64, .19, .025, 'crem_', SEI)
    LAMPES[G.cur] = [(1.3, -.6, 2.2, .9, .2), (-1.5, -1.4, 2.4, .9, .4), (1.3, -1.4, 2.4, .9, .4)]
def meubles():
    g = np.random.default_rng(11)
    G.objet(N('i_g_pre'))   # le tourniquet à cartes postales : quatre faces de cartes, une à une
    lathe(0, 0, .06, [(.34, 0), (.34, .03), (.06, .06), (.03, .10)], 'fonte', F_(20, 8), L=9); tube([(0, 0, .1), (0, 0, 2.02)], .025, 'fonte', 7, L=9); lz(-.27, .27, -.27, .27, 2.0, 2.17, 'rouge_', .02, L=9)
    for f in range(4):
        with G.at(0, 0, 0, rz=f*pi/2):
            LOIN or lettres('CARTES 2 F', 0, -.27, 2.055, .062, .004, 'crem_', SB)
            for r in range(3 if LOIN else 7):
                h = .72 if LOIN else .235; z = .32+r*h; lz(-.25, .25, -.26, -.235, z, z+.018, 'fonte', 0, L=9)
                for c in range(3):
                    x = -.165+c*.165; ci = ('mqc', 'mqo', 'mqs', 'mqc', 'bleup')[int(g.integers(5))]; H = h-.06; lz(x-.075, x+.075, -.245, -.235, z+.02, z+.02+H, 'blanc_', 0, L=9); lz(x-.068, x+.068, -.2475, -.24, z+.027, z+.013+H, ci, 0, L=9)
                    if not LOIN: k = int(g.integers(3)); plat([(x-.068, z+.027), (x+.068, z+.027), (x+.068, z+.07), (x+.02, z+.027+H*.62), (x-.03, z+.07)], -.2476, .002, 'mqf' if k else 'mqs'); plat([(x-.068, z+.027), (x+.068, z+.027), (x+.068, z+.055), (x-.068, z+.065)], -.2496, .001, 'mqt' if k else 'rouge_')
    [boule(s*.26, t*.26, .035, .035, 'suie', nu=7, nv=5) for s in S2 for t in S2]; L0((0, -1.4, 2.5, .7, .4), (0, 1.4, 2.5, .7, .4))
    G.objet(N('i_g_pil'))   # le pilier habillé de bois
    for r in range(4):
        with G.at(0, 0, 0, rz=r*pi/2): lames(-.20, .20, -.215, -.18, .16, 2.84, 'miel', 1 if LOIN else 4, .006, 3); lz(-.235, -.185, -.235, -.185, .1, 2.9, 'noy', .012, L=1.4)
    lz(-.27, .27, -.27, .27, 0, .18, 'noyf', .015, L=1.4); lz(-.25, .25, -.25, .25, 1.0, 1.06, 'noyf', .01, L=1.4); lz(-.28, .28, -.28, .28, 2.80, 3.0, 'noyf', .02, L=1.4); L0((0, -1.4, 2.5, .7, .4), (0, 1.4, 2.5, .7, .4))
    G.objet(N('i_g_ard'))   # l'ardoise sur son chevalet
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):
            q = .24; f = lambda y, z: (y-(q*(1-z/1.12)), z); B = lambda x0, x1, z0, z1, e, m: G.add([(x, -q*(1-z/1.12)-.03-e*k, z) for k in (0, 1) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], m, L=9, ang=20)
            B(-.34, .34, 0, 1.12, .02, 'noy'); B(-.29, .29, .14, 1.06, .024, 'suie')
            for i in range(0 if LOIN else 6):
                z = .93-i*.135; l = (.20, .22, .17, .21, .15, .19)[i]; B(-.25, -.25+l*(1.6 if i == 0 else 1), z, z+(.05 if i == 0 else .028), .027, 'crem_' if i else 'jfl'); i and B(.15, .25, z, z+.028, .027, 'jfl')
    L0((0, -1.4, 2.5, .7, .4), (0, 1.4, 2.5, .7, .4))
    G.objet(N('i_gser')); porte(0, .95, 2.08, 0, 0, 'miel', True); lz(-.10, .10, -.085, -.06, 1.42 if False else .98, 1.10, 'dorc', .005, L=9); L0()   # la porte de service
    G.objet(N('i_gria'))   # l'armoire à incendie : la porte vitrée, la hache, l'extincteur
    lz(-.42, .42, -.24, 0, 1.0, 1.95, 'rouge_', .03, L=9); lz(-.34, .34, -.245, -.10, 1.08, 1.70, 'suie', .01, L=9); lettres('R.I.A.', 0, -.24, 1.76, .10, .01, 'blanc_', SB); lathe(-.12, -.25, 1.12, [(.075, 0), (.08, .02), (.08, .34), (.05, .40), (.02, .42), (.02, .47)], 'rouge_', F_(12, 7), L=9); tube([(-.12, -.25, 1.58), (-.02, -.28, 1.55), (.0, -.28, 1.30)], .012, 'suie', 5, L=9); tube([(.18, -.26, 1.12), (.18, -.26, 1.62)], .013, 'miel', 6, L=9); plat([(.10, 1.48), (.19, 1.52), (.19, 1.60), (.10, 1.66)], -.25, .02, 'ac'); lathe_ring = [(.0, 0)]; L0()
    G.objet(N('i_glog'))   # le logo de la station : les deux arcs de bois, le nom
    for R, a, b, m in ((.55, .3, 5.6, 'rouge_'), (.42, 2., 7.4, 'mqf')): tube([(R*math.cos(t), -.03, 1.7-R*math.sin(t)) for t in np.linspace(a, b, F_(40, 14))], .028, m, F_(7, 4), L=9)
    lettres('LE CORBIER', 0, -.005, 1.665, .072, .03, 'noyf', SB); L0()
    G.objet(N('i_gsor')); lz(-.34, .34, -.05, 0, 0, .22, 'verp', .015, L=9); lettres('SORTIE', .06, -.05, .065, .10, .008, 'blanc_', SB); LOIN or (boule(-.23, -.05, .165, .018, 'blanc_', (1, .4, 1), 8, 5), [poutre((*p, ), (*q, ), .02, .02, .008, 'blanc_', (0, 0, 1) if abs(p[0]-q[0]) > abs(p[2]-q[2]) else (1, 0, 0)) for p, q in (((-.235, -.052, .145), (-.245, -.052, .09)), ((-.245, -.052, .09), (-.21, -.052, .04)), ((-.245, -.052, .09), (-.28, -.052, .045)), ((-.235, -.052, .135), (-.195, -.052, .115)))]); L0((0, -.8, .4, .6, .3))
    G.objet(N('i_g_sus'))   # le panneau suspendu de la galerie basse
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r): lz(-.95, .95, -.04, 0, 0, .34, 'verf', .02, L=9); profil([(-.92, .03), (.92, .03), (.92, .31), (-.92, .31)], [(0, .04), (0, .052), (.02, .052), (.025, .04)], 'dorc', L=9); lettres('GALERIE BASSE', 0 if LOIN else -.12, -.04, .105, .13, .012, 'crem_', SB); plat([(.72, .10), (.78, .10), (.78, .18), (.83, .18), (.75, .26), (.67, .18), (.72, .18)], -.04, .012, 'jfl')
    [tube([(s*.7, 0, .32), (s*.7, 0, .72)], .008, 'fonte', 5, L=9) for s in S2]; L0((0, -1, .8, .7, .3), (0, 1, .8, .7, .3))
    G.objet(N('i_gplc'))   # le placard de pin à deux portes
    lz(-.8, .8, -.5, 0, 0, 2.2, 'miel', .015, L=1.2); lz(-.84, .84, -.54, 0, 2.2, 2.28, 'noy', .015, L=1.4); lz(-.82, .82, -.52, 0, 0, .10, 'noy', .01, L=1.4)
    for s in S2:
        a, b = S_(s*.01, s*.76); lz(a, b, -.525, -.49, .14, 2.14, 'mieb', .01, L=1.2)
        for z0, z1 in ((.24, 1.0), (1.10, 2.04)): profil([(a+.10, z0), (b-.10, z0), (b-.10, z1), (a+.10, z1)], [(0, .525), (0, .545), (.03, .545), (.05, .525)], 'noy', L=1.4)
        boule(s*.07, -.535, 1.05, .022, 'dorc', nu=8, nv=6)
    L0()
    G.objet(N('i_gbou'))   # le mur de pains de La Panetière (3 m) : les étagères, les baguettes, les miches
    lames(-1.5, 1.5, -.03, 0, .3, 2.6, 'mieb', 4 if LOIN else 18, .006, 5); lz(-1.5, 1.5, -.45, 0, 0, .9, 'noy', .02, L=1.4); lz(-1.53, 1.53, -.48, 0, .9, .95, 'miel', .01, L=1.2)
    for z in (1.30, 1.72, 2.12): lz(-1.5, 1.5, -.36, 0, z-.03, z, 'noy', .008, L=1.4); lz(-1.5, 1.5, -.37, -.34, z, z+.05, 'miel', .006, L=1.2)
    for z in (.95, 1.30, 1.72): [boule(-1.35+i*.225+g.uniform(-.02, .02), -.18+g.uniform(-.03, .03), z+.06, .095, ('mqo', 'banb', 'miel')[int(g.integers(3))], (1., 1.05, .72), F_(10, 6), F_(6, 4)) for i in range(13)]
    [tube([(-1.35+i*.10, -.30, 2.12+.03), (-1.35+i*.10+g.uniform(-.02, .02), -.05, 2.12+.42)], .032, 'mqo' if i % 3 else 'miel', F_(7, 4), L=9) for i in range(28)]; L0()
    G.objet(N('i_gopt'))   # l'opticien : le présentoir de lunettes, le miroir (1,4 m)
    lz(-.68, .68, -.35, 0, 0, .8, 'blanc_', .02, L=9); lz(-.70, .70, -.37, 0, .8, .84, 'noy', .01, L=1.4); lz(-.66, .66, -.05, 0, .9, 2.35, 'crem_', .01, L=9)
    for i in range(6):
        z = 1.0+i*.21; lz(-.62, .30, -.13, -.05, z-.02, z-.008, 'ac', .002, L=9)
        for j in range(5): x = -.52+j*.18; m = ('suie', 'noyf', 'rouge_', 'dorc', 'bleup')[int(g.integers(5))]; [LOIN or tube([(x+s*.036+.028*math.cos(t), -.12, z+.035+.024*math.sin(t)) for t in np.linspace(0, 2*pi, 11)], .0055, m, 4, L=9) for s in S2]; LOIN or tube([(x-.010, -.12, z+.04), (x+.010, -.12, z+.04)], .005, m, 4, L=9)
    lz(.38, .62, -.08, -.05, 1.15, 2.0, 'mqs', .01, L=9); profil([(.38, 1.15), (.62, 1.15), (.62, 2.0), (.38, 2.0)], [(-.02, .05), (-.02, .10), (.01, .10), (.015, .08)], 'dorc', L=9); L0()
    G.objet(N('i_g155'))   # la façade ardoise du 1550 : trois fenêtres rouges, la porte (10 m : -5 à 5)
    lames(-5, 5, -.04, 0, .10, 2.7, 'ard1', 14 if LOIN else 60, .008, 5); lz(-5, 5, -.07, 0, 0, .14, 'noyf', .01, L=1.4)
    for x in (-3.6, -1.4, .8):
        lz(x-.52, x+.52, -.05, -.03, 1.12, 1.98, 'lampe_', 0, L=9); [lz(*q, -.12, 0, *r, 'rouge_', .015, L=9) for q, r in (((x-.62, x-.50), (1.02, 2.08)), ((x+.50, x+.62), (1.02, 2.08)), ((x-.5, x+.5), (1.02, 1.13)), ((x-.5, x+.5), (1.97, 2.08)), ((x-.025, x+.025), (1.1, 2.0)))]
        for s in S2: nappe([[(x+s*(.49-.20*t), -.065-.012*math.sin(t*18), z) for t in np.linspace(0, 1, F_(12, 3))] for z in (1.13, 1.97)], 'moqr', vers=(0, -1, 0), L=9)
        LOIN or [lathe(x-.28+i*.14, -.09, 1.13, [(.02, 0), (.022, .10), (.008, .15), (.008, .19)], ('verf', 'dorc', 'rouge_')[i % 3], 7, L=9) for i in range(5)]
    with G.at(2.8, 0, 0): porte(0, .95, 2.08, -.04, 0, 'noy', True)
    lz(-4.75, -3.55 if False else -3.75, -.09, -.03, 2.20, 2.58, 'suie', .02, L=9); lettres('1550', -4.25, -.09, 2.28, .22, .03, 'brs', SB); L0((-3.5, -1.3, 2.5, .9, .4), (0, -1.3, 2.5, .9, .4), (3.5, -1.3, 2.5, .9, .4))
    G.objet(N('i_glou'))   # le grand panneau du loueur de skis (3 m), au bout du couloir des fenêtres
    lz(-1.5, 1.5, -.05, 0, 1.18, 2.72, 'noyf', .02, L=1.4); lz(-1.42, 1.42, -.065, -.03, 1.26, 2.64, 'crem_', .006, L=9); lz(-1.42, 1.42, -.075, -.05, 1.26, 1.58, 'rouge_', .006, L=9)
    lettres('RÉSERVEZ TÔT', 0, -.065, 2.34, .19, .015, 'rouge_', SB); lettres('Skis · Luges · Raquettes', 0, -.065, 2.08, .13, .012, 'noyf', SEI); lettres('LOCATION À LA JOURNÉE', 0, -.065, 1.80, .115, .012, 'bleup', SB); lettres('VOUS PAYEZ MOINS CHER', 0, -.075, 1.36, .125, .012, 'crem_', SB); L0()
    G.objet(N('i_garc')); lz(-2.7, 2.7, -.08, 0, 0, .56, 'nuitc', .03, L=9); profil([(-2.67, .03), (2.67, .03), (2.67, .53), (-2.67, .53)], [(0, .08), (0, .10), (.02, .10), (.03, .08)], 'dorc', L=9); lettres("SALLE D'ARCADE", 0, -.08, .13, .29, .05, 'rose_', SB); [boule(s*2.4, -.09, .28, .09, m, (1, .5, 1), 14, 8) for s, m in ((-1, 'jfl'), (1, 'vfan'))]; plat([(-2.4, .28), (-2.28, .22), (-2.28, .34)], -.125, .012, 'nuitc'); [boule(2.4+s*.035, -.135, .30, .017, 'suie', nu=6, nv=4) for s in S2]; L0((0, -1, .9, .9, .3))
    G.objet(N('i_gvue')); fen(0, .90, 1.7, 1.35, -.02, None, True, 'lampe_'); L0()   # la fenêtre de la salle d'arcade
    G.objet(N('i_g_cha'))   # le chat qui dort en rond sur son coussin
    lathe(0, 0, .06, [(.30, 0), (.36, .04), (.34, .09), (0, .08)], 'moqr', F_(24, 10), L=9); P = [(.17*math.cos(t), .15*math.sin(t), .20+.015*math.sin(t*2)) for t in np.linspace(.3, 4.3, F_(16, 7))]; [boule(*p, .085+.035*math.sin(pi*i/(len(P)-1)), 'chat_' if i % 4 else 'chatf', (1, 1, .82), F_(12, 7), F_(8, 5)) for i, p in enumerate(P)]
    boule(.15, -.02, .235, .072, 'chat_', (1.1, .95, .85), F_(14, 8), F_(9, 5)); boule(.21, -.045, .215, .032, 'crem_', (1, 1, .7), 9, 6); boule(.238, -.055, .222, .008, 'rose_', nu=6, nv=4); [lathe(.13, -.02+s*.045, .275, [(.028, 0), (0, .05)], 'chatf', 6, L=9) for s in S2]; tube([(-.04, -.17, .17), (.05, -.20, .16), (.15, -.17, .16), (.22, -.10, .16)], .026, 'chatf', F_(8, 5), L=9); L0((0, -.8, 1.6, .7, .4), (0, .8, 1.6, .7, .4))
    G.objet(N('i_g_dou'))   # la porte battante (1 m, la charnière à x = 0)
    for r in (0, pi):
        with G.at(.5 if r == 0 else .5, 0, 0, rz=r):
            [lz(*q, -.03, 0, *z, 'miel', .008, L=1.2) for q, z in (((-.49, .49), (.02, .30)), ((-.49, .49), (.92, 1.08)), ((-.49, .49), (1.95, 2.08)), ((-.49, -.36), (.3, 1.95)), ((.36, .49), (.3, 1.95)))]; lames(-.36, .36, -.018, 0, .30, .92, 'noy', 1 if LOIN else 5, .005, 5); profil([(-.36, 1.08), (.36, 1.08), (.36, 1.95), (-.36, 1.95)], [(-.02, .02), (-.02, .042), (.015, .042), (.02, .02)], 'noy', L=1.4); tube([(-.32, -.03, 1.0), (-.32, -.09, 1.0), (.32, -.09, 1.0), (.32, -.03, 1.0)], .014, 'dorc', 6, L=9); lz(-.44, .44, -.036, -.02, .06, .24, 'dorc', .004, L=9)
    L0((0, -1.2, 2.3, .8, .4), (0, 1.2, 2.3, .8, .4))
    G.objet(N('verre_g_dou')); lz(.14, .86, -.004, .004, 1.08, 1.95, 'toi_', 0, L=9)
    G.objet(N('i_g_esc'))   # l'escalier qui descend au sous-sol : il descend vers +y ; 2,7 m de large
    for k in range(12): lz(-1.28, 1.28, .04+k*.24, .30+k*.24, -.30-k*.2, -k*.2-.02 if k else .0, 'noy', .015, L=1.4); lz(-1.28, 1.28, .03+k*.24, .07+k*.24, -.05-k*.2, -k*.2-.015, 'dorc', .004, L=9)
    for s in S2: nappe([[(s*1.3, y, z) for y in (0, 3.2)] for z in (-2.7, 2.6)], 'crep', vers=(-s, 0, 0), L=.7); poutre((s*1.27, .1, .0), (s*1.27, 3.0, -2.42), .30, .30, .04, 'noyf', (0, 0, 1), L=1.4); tube([(s*1.20, -.05, .92), (s*1.20, .1, .92), (s*1.20, 3.0, -1.5)], .026, 'noy', F_(8, 5), L=9); [tube([(s*1.28, y, .92-(y-.1)*.834), (s*1.20, y, .92-(y-.1)*.834)], .012, 'dorc', 5, L=9) for y in (.4, 1.4, 2.4)]
    nappe([[(x, 3.2, z) for x in (-1.3, 1.3)] for z in (-2.7, 2.6)], 'crep', vers=(0, -1, 0), L=.7); nappe([[(x, y, 2.6) for x in (-1.3, 1.3)] for y in (0, 3.2)], 'mieb', vers=(0, 0, -1), L=1.2); nappe([[(x, y, -2.45) for x in (-1.3, 1.3)] for y in (2.6, 3.2)], 'tom', vers=(0, 0, 1), L=.8)
    lz(-.6, .6, 3.14, 3.2, -1.2, .2, 'noyf', .015, L=1.4); plat([(-.52, -1.1), (.52, -1.1), (.52, .1), (-.52, .1)], 3.14, .008, 'mqc'); plat([(-.52, -1.1), (.52, -1.1), (.52, -.7), (.1, -.05), (-.25, -.6)], 3.13, .01, 'mqf'); plat([(-.52, -1.1), (.52, -1.1), (.52, -.85), (-.52, -.7)], 3.12, .01, 'mqt'); LAMPES[G.cur] = [(0, 1.6, 1.8, 1.4, .3), (0, 2.4, -.6, .8, .3)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; murs(); dessus(); passdedans(); fenetres(); fresque(); affiches(); ascenseur(); yeti(); meubles()
tout(False); tout(True)
_u = {q for o in G.objs.values() for p in o for q in p if isinstance(q, str)}; [MAT.pop(k) for k in list(MAT) if k not in _u and len(_u) > 20]
VU = [n for n in G.objs if n.startswith(('verre', 'p_gvit', 'i_g_lin'))]
finition('galerie', sols={n: None for n in G.objs}, vu=VU, r_l=.05, clair=.16)

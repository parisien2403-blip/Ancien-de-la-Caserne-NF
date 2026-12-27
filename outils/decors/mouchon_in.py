# (10.610) La salle de « Chez Mouchon », 1990 : le mur gris aux deux fenêtres, le mur jaune et son pilier bleu, le panier de basket, le parquet usé, les longues tables jaunes et les chaises de tube bleu, le comptoir, la hotte d'inox et les friteuses (d'après les photos d'un snack du Nord). La fresque, les cartes et les affiches sont des images dessinées pour le jeu (mouchon_dessins.py, mouchon_cartes.py), posées par restos.js.
#   python mouchon_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0, le mur du comptoir à y = 12,7
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/pizzahut_in.py').read().split("\nMENU = (")[0])
_q = open(_d+'/mouchon.py').read(); exec(_q[_q.index("def couleurs_mo("):_q.index("HF, ZP, ZS, ZL")]); exec(_q[_q.index("def chaise_m("):_q.index("def salle_mo(")])
W, H_ = 6., 4.1; TY = (2.0, 4.4, 6.8); XT, XP = 4.5, 1.75
for n, c, k in (('ske', '#1468b8', dict(refl=.14, rough=.4)), ('sk2', '#a02a22', {}), ('jau2', '#f2b51c', {}), ('tbl', '#f4f0e4', dict(refl=.15, rough=.4)), ('par1', '#6b4a33', dict(refl=.10, rough=.5)), ('par2', '#58402e', dict(refl=.10, rough=.5)), ('par3', '#7d5a40', dict(refl=.10, rough=.5)), ('mtr', '#2c2019', {}), ('mdl', '#eeeae0', dict(tex='platre', ech=2)), ('mdt', '#cfcabd', {}), ('mfi', '#e8a92c', dict(refl=.3, rough=.25)), ('mfr', '#eebc4a', {}), ('mhu', '#c98a22', dict(refl=.4, rough=.15)), ('mci', '#cfe4f2', {}), ('mfa', '#8a5a48', {}), ('vfe', '#f4f8fa', {}), ('voq', '#ffe2a0', {}), ('vro2', '#ffb0b8', {})): mat(n, c, **k)
def sols_m():   # les lames usées, la dalle de plafond perforée
    l = .13 if not LOIN and not MOB else .5; R = np.random.default_rng(3)
    for i in range(int(round(2*W/l))):
        x = -W+i*l; y = -R.random()*2
        while y < YM:
            d = 1.4+R.random()*1.6; a, b = max(0, y), min(YM, y+d); m = ('par1', 'par2', 'par1', 'par3')[int(R.random()*4)]; n = max(1, round((b-a)/F3(.5, .9, 6)))
            if b > a: [carreau(x+.002, x+l-.002, a+(b-a)*q/n, a+(b-a)*(q+1)/n, 0, m) for q in range(n)]; LOIN or carreau(x, x+l, b-.003, b, .0006, 'mtr')
            y += d
    G.add([(-W, 0, -.002), (W, 0, -.002), (W, YM, -.002), (-W, YM, -.002)], [np.array([[0, 1, 2, 3]])], 'mtr', L=9)
    for i in range(12):
        for j in range(3): carreau(-W+i, -W+i+1, YM+j, min(P, YM+j+1), 0, 'cr1')
    nappe([[(x, y, H_) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, YM, 17)], 'mdl', vers=(0, 0, -1), L=9); nappe([[(x, y, H_) for x in np.linspace(-W, W, 9)] for y in np.linspace(YM, P, 5)], 'mju', vers=(0, 0, -1), L=9)
    if LOIN: return
    for i in range(int(2*W/.6)+1): x = -W+i*.6; bx(x-.004, x+.004, 0, YM, H_-.003, H_, 'mdt', 0, 9)
    for j in range(int(YM/.6)+1): bx(-W, W, j*.6-.004, j*.6+.004, H_-.003, H_, 'mdt', 0, 9)
    if not MOB:
        for i in range(20):
            for j in range(21): [G.add([(x-.012, y-.012, H_-.0015), (x+.012, y-.012, H_-.0015), (x+.012, y+.012, H_-.0015), (x-.012, y+.012, H_-.0015)], [np.array([[3, 2, 1, 0]])], 'mdt', L=9) for q in range(9) for x, y in ((-W+i*.6+.10+.2*(q % 3), j*.6+.10+.2*(q//3)),)]
def fenetre_m(y0, y1):   # la fenêtre blanche à petits bois, sa grille de fer dehors, une façade de brique en face
    z0, z1 = 1.10, 3.05; d = .30; X = W
    for a, b, c, e in ((y0, y1, z0-.05, z0), (y0, y1, z1, z1+.05)): bx(X, X+d, a, b, c, e, 'mb0', 0, 9)
    for q in (y0, y1): bx(X, X+d, q-.03, q+.03, z0, z1, 'mb0', 0, 9)
    G.add([(X+d+.9, y0-1.2, z0-1), (X+d+.9, y1+1.2, z0-1), (X+d+.9, y1+1.2, z1+1), (X+d+.9, y0-1.2, z1+1)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'vfe', L=9)
    m = (y0+y1)/2
    for a, b, c, e in ((y0, y0+.07, z0, z1), (y1-.07, y1, z0, z1), (m-.05, m+.05, z0, z1), (y0, y1, z0, z0+.08), (y0, y1, z1-.07, z1), (y0, y1, 2.35, 2.40)): bx(X+.12, X+.18, a, b, c, e, 'mb0', .005, 9)
    for a, b, c, e in ((y0-.09, y0, z0-.09, z1+.09), (y1, y1+.09, z0-.09, z1+.09), (y0, y1, z1, z1+.09)): bx(X-.03, X, a, b, c, e, 'mb0', .006, 9)
    bx(X-.10, X+.02, y0-.12, y1+.12, z0-.05, z0, 'mb0', .01, 9)
    for q in np.linspace(y0+.12, y1-.12, F3(8, 6, 4)): tube([(X+d+.05, q, z0), (X+d+.05, q, z0+.62)], .010, 'mfe', 5, L=9); LOIN or tube([(X+d+.05, q-.05, z0+.34), (X+d+.05, q, z0+.44), (X+d+.05, q+.05, z0+.34), (X+d+.05, q, z0+.24), (X+d+.05, q-.05, z0+.34)], .007, 'mfe', 4, L=9)
    [tube([(X+d+.05, y0, z), (X+d+.05, y1, z)], .012, 'mfe', 5, L=9) for z in (z0+.12, z0+.62)]
def murs_m():
    face_m('y', -W, 1, 0, P, 0, H_, 'mdl'); boite_m('y', -W, 1, 0, YM, 0, .04, 0, .14, 'mbu', .006, 1.); boite_m('y', -W, 1, .15, 9.95, 0, .035, .72, .80, 'mbo', .008, 1.)   # à gauche : le mur de la fresque et sa cimaise
    FE = ((1.35, 2.65), (3.75, 5.05)); mur_l('y', W, -1, 0, 6.15, [(a, b, 1.10, 3.05) for a, b in FE], H_, 'mgw', False); face_m('y', W, -1, 6.15, P, 0, H_, 'mju'); boite_m('y', W, -1, 0, YM, 0, .04, 0, .14, 'mfe', .006, 1.); boite_m('y', W, -1, 0, 6.15, 0, .03, .88, .94, 'mb0', .006, 1.); [fenetre_m(*f) for f in FE]
    bx(W-.34, W, 6.15, 6.75, 0, H_, 'mbu', .012, .7); bx(W-.36, W, 6.12, 6.78, 0, .14, 'mfe', .006, 9)
    with G.at(W, 0, 0, rz=-pi/2):   # le panier de basket, les cadres noirs des affiches
        bx(-8.45, -7.35, -.05, 0, 2.62, 3.42, 'mb0', .02, 9); [bx(a, b, -.054, -.048, c, e, 'mpr', 0, 9) for a, b, c, e in ((-8.42, -7.38, 2.65, 2.68), (-8.42, -7.38, 3.36, 3.39), (-8.42, -8.39, 2.65, 3.39), (-7.41, -7.38, 2.65, 3.39), (-8.12, -7.68, 2.80, 2.825), (-8.12, -7.68, 3.12, 3.145), (-8.12, -8.095, 2.80, 3.14), (-7.705, -7.68, 2.80, 3.14))]
        T = np.linspace(0, 2*pi, F3(20, 13, 9)); tube([(-7.9+.225*math.cos(t), -.32+.225*math.sin(t), 2.76) for t in T], .014, 'ma3', 6, L=9); bx(-7.96, -7.84, -.11, -.04, 2.70, 2.79, 'ma3', .006, 9)
        for q in range(F3(12, 9, 6)): t = q*2*pi/F3(12, 9, 6); u = t+pi/F3(12, 9, 6); LOIN or [tube([(-7.9+.225*math.cos(a), -.32+.225*math.sin(a), 2.75), (-7.9+.17*math.cos(b), -.32+.17*math.sin(b), 2.55), (-7.9+.13*math.cos(a), -.32+.13*math.sin(a), 2.36)], .004, 'mb0', 4, L=9) for a, b in ((t, u),)]
        for x, z, w, h in ((-3.2, 1.55, .72, 1.0), (-.70, 1.55, .72, 1.0), (-5.62, 1.55, .72, 1.0), (-7.12, 1.15, .72, 1.0)): bx(x-w/2-.03, x+w/2+.03, -.028, 0, z-.03, z+h+.03, 'mfe', .008, 9)
    B = [(-4.60, -1.70), (1.70, 4.60)]; mur_l('x', 0, 1, -W, W, [(a, b, .75, 2.72) for a, b in B]+[(-.72, .72, 0, 2.72)], H_, 'mju', False)   # la façade vue du dedans
    for a, b in B+[(-.72, .72)]:
        z0, z1 = (.75, 2.72) if b-a > 2 else (0, 2.72); ebras('x', -.20, .02, a, b, z0, z1, 'mb0', z0 > 0); V = (a, b); [bx(*sorted((x, x+s*.09)), -.13, -.04, z0, z1, 'mja', .006, 9) for x, s in ((a, 1), (b, -1))]; [bx(a+.09, b-.09, -.13, -.04, z, z+h, 'mja', 0, 9) for z, h in (((z0, .11), (z1-.09, .09)) if z0 else ((2.06, .12), (z1-.07, .07)))]
        if z0: bx(a-.05, b+.05, 0, .26, z0-.05, z0, 'mb0', .012, 9); R = np.random.default_rng(int(a*10+99)); MOB or plante(b-.30 if a < 0 else a+.30, .14, z0, .12, R, .42)
    bx(.36, .40, -.02, .05, .80, 1.25, 'mfe', .01, 9); bx(-.80, .80, .22, 1.10, .001, .016, 'mfe', .004, 9); boite_m('x', 0, 1, -W, -.75, 0, .035, 0, .14, 'mfe', .006, 1.); boite_m('x', 0, 1, .75, W, 0, .035, 0, .14, 'mfe', .006, 1.)
def comptoir_m():   # le comptoir bleu, sa tablette d'inox, la vitrine froide, les bocaux, les deux caisses
    a, b, y0, y1 = -5.6, 5.6, 10.3, 10.98; bx(a, b, y0+.06, y1, 0, 1.02, 'mbu', .006, .7); bx(a, b, y0+.05, y1, 0, .12, 'mfe', .004, 9); bx(a-.05, b+.05, y0, y1+.04, 1.02, 1.075, 'inx', .012, .6); bx(a, b, y0+.035, y0+.06, .84, .90, 'mja', .004, .9); [bx(x-.62, x+.62, y0+.045, y0+.062, .20, .76, 'ske', .01, 9) for x in np.linspace(-4.7, 4.7, 7)]; tube([(a, y0-.10, .16), (b, y0-.10, .16)], .022, 'chr', 7, L=9); [tube([(x, y0-.10, .16), (x, y0+.06, .16)], .014, 'chr', 5, L=9) for x in np.linspace(a+.2, b-.2, 8)]
    for x in (-1.3, 1.3): caisse_f(x, 10.72, 1.075); bx(x+.42, x+.86, 10.36, 10.68, 1.075, 1.093, 'mfe', .008, 9)
    for s in S2: bx(*sorted((s*5.6, s*5.5)), 10.98, YM, 0, 1.02, 'mbu', .006, .8); bx(*sorted((s*5.64, s*5.46)), 10.98, YM, 1.02, 1.07, 'inx', .010, .8)
    # à gauche, la vitrine froide : les viandes, les fricadelles, les saucisses, les brochettes sur leurs plats
    for k, x0 in enumerate((-5.35, 3.05)):
        x1 = x0+2.3; bx(x0, x1, 10.40, 10.92, 1.075, 1.13, 'inx', .008, 9); bx(x0, x1, 10.80, 10.92, 1.13, 1.52, 'inx', .008, 9); bx(x0, x1, 10.46, 10.92, 1.52, 1.545, 'chr', .006, 9); [bx(x-.012, x+.012, 10.40, 10.42, 1.13, 1.50, 'chr', .003, 9) for x in (x0+.01, (x0+x1)/2, x1-.01)]
        for j in range(4):
            cx = x0+.30+j*.565; bx(cx-.24, cx+.24, 10.45, 10.78, 1.13, 1.15, 'tbl', .008, 9); LOIN or [bx(cx-.21+q*.105, cx-.15+q*.105, 10.42, 10.45, 1.15, 1.17, 'qve', .004, 9) for q in range(4)]
            m = ((('mfa', 'sk2', 'ma1', 'bou'), ('qvt', 'or1', 'qja', 'mfa'))[k])[j]; n = F3(8, 5, 3)
            for q in range(n): x = cx-.19+q*.38/(n-1); (tube([(x, 10.48, 1.175), (x, 10.62, 1.180), (x, 10.76, 1.175)], .019, m, F3(7, 5, 4), L=9) if (j+k) % 2 == 0 else boule(x, 10.55+.12*(q % 2), 1.185, .042, m, (1, 1, .6), F3(10, 7, 5), F3(6, 5, 4)))
    for q, m in enumerate(('qro', 'qja', 'tbl', 'ma1', 'mhu')): x = -.62+q*.16; lathe(x, 10.86, 1.075, [(.038, 0), (.040, .15), (.018, .20), (.008, .26), (0, .262)], m, F3(12, 8, 6), L=9)   # les sauces
    LOIN or [lathe(2.35+q*.13, 10.84, 1.075, [(.045, 0), (.05, .02), (.05, .13), (.052, .14), (.052, .16), (0, .162)], ('glc', 'mhu')[q % 2], 12, L=9) for q in range(3)]; bx(-2.75, -2.05, 10.42, 10.88, 1.075, 1.075+.022*F3(9, 7, 4), 'mfe', .006, 9)   # la pile de plateaux noirs
    for x in (-2.6, 0, 2.6): [(lathe(x, y, 0, [(.13, 0), (.12, .02), (.022, .03), (.022, .95)], 'chr', F3(14, 9, 6), L=9), boule(x, y, .97, .038, 'mja', nu=9, nv=6)) for y in (8.95, 9.85)]; [tube([(x, 8.95, z), (x, 9.85, z)], .016, 'mbu', 6, L=9) for z in (.50, .90)]
def cuisine_m():   # derrière : le plafond jaune, les friteuses, la plaque, la hotte à fentes
    face_m('x', P, -1, -W, W, 0, H_, 'mju'); bx(-W, W, YM-.02, YM+.02, 3.72, H_, 'mju', 0, .8); y = P-.05
    bx(-5.6, 5.6, y-.95, y, 0, .90, 'inx', .012, .7); bx(-5.6, 5.6, y-.97, y, .90, .94, 'inx', .008, .7); face_m('x', y+.02, -1, -5.6, 5.6, .94, 2.15, 'fai2', .01)
    for x in (-2.6, -1.3, 0):   # trois friteuses doubles
        bx(x-.55, x+.55, y-.90, y-.08, .94, 1.10, 'inx', .015, 9); bx(x-.55, x+.55, y-.16, y-.04, 1.10, 1.46, 'inx', .012, 9)
        for s in S2:
            c = x+s*.265; bx(c-.22, c+.22, y-.82, y-.24, 1.085, 1.104, 'mhu', .004, 9); [bx(*q, 1.10, 1.125, 'chr', .004, 9) for q in ((c-.24, c-.22, y-.84, y-.22), (c+.22, c+.24, y-.84, y-.22), (c-.24, c+.24, y-.84, y-.82), (c-.24, c+.24, y-.24, y-.22))]
            R = np.random.default_rng(int(x*10+s*3+70)); bx(c-.18, c+.18, y-.78, y-.30, 1.10, 1.13, 'mfr', .01, 9); LOIN or [tube([(c-.15+.30*R.random(), y-.74+.40*R.random(), 1.13+.05*R.random()), (c-.15+.30*R.random(), y-.74+.40*R.random(), 1.14+.06*R.random())], .011, 'mfr', 4, L=9) for q in range(F3(26, 14, 0))]
            tube([(c, y-.80, 1.15), (c, y-1.02, 1.24), (c, y-1.12, 1.24)], .013, 'chr', 5, L=9); tube([(c, y-1.05, 1.24), (c, y-1.14, 1.24)], .020, 'mfe', 6, L=9); boule(c, y-.90, 1.02, .022, 'qro', nu=7, nv=5)
    bx(.85, 2.55, y-.90, y-.10, .94, 1.08, 'inx', .015, 9); bx(.92, 2.48, y-.84, y-.18, 1.08, 1.095, 'mfe', .006, 9); [boule(1.08+(q % 5)*.29, y-.66+.32*(q//5), 1.115, .085, 'mfa', (1, 1, .28), F3(12, 8, 6), F3(6, 5, 4)) for q in range(10)]
    bx(3.0, 4.3, y-.85, y-.15, .94, 1.32, 'inx', .02, 9); [lathe(3.32+q*.65, y-.5, 1.32, [(.24, 0), (.25, .02), (.25, .24), (.235, .25), (.23, .20), (0, .20)], 'inx', F3(18, 11, 7), L=9) for q in (0, 1)]; [boule(3.32, y-.5, 1.50, .20, 'mfa', (1, 1, .22), F3(12, 8, 6), 5), boule(3.97, y-.5, 1.50, .20, 'qro', (1, 1, .22), F3(12, 8, 6), 5)]   # la carbonnade, la sauce
    bx(4.6, 5.5, y-.6, y-.1, .94, 1.0, 'mbo', .01, 9); [blob_pain(4.75+q*.17, y-.36) for q in range(F3(4, 4, 2))]
    # la hotte
    nappe([[(x, y-1.15, 2.15) for x in np.linspace(-4.9, 4.9, 9)], [(x, y-1.15, 2.62) for x in np.linspace(-4.9, 4.9, 9)]], 'inx', vers=(0, -1, 0), L=9); nappe([[(x, y-1.15, 2.62) for x in np.linspace(-4.9, 4.9, 9)], [(x, y-.45, 3.45) for x in np.linspace(-4.9, 4.9, 9)]], 'inx', vers=(0, -.8, .4), L=9); bx(-4.9, 4.9, y-1.18, y, 2.10, 2.15, 'chr', .01, 9); [G.add([(s*4.9, y-1.15, 2.15), (s*4.9, y, 2.15), (s*4.9, y, 3.45), (s*4.9, y-.45, 3.45), (s*4.9, y-1.15, 2.62)], [np.array([[0, 1, 2, 3, 4]]), np.array([[4, 3, 2, 1, 0]])], 'inx', L=9) for s in S2]
    LOIN or [bx(-4.6+i*.62, -4.12+i*.62, y-1.162, y-1.145, z, z+.028, 'mfe', .004, 9) for i in range(15) for z in (2.26, 2.35, 2.44, 2.53)]
    # le portique des cartes, au-dessus du comptoir de travail ; les grosses suspensions côtelées
    bx(-5.45, 5.45, YM-.12, YM, 2.70, 3.72, 'mfe', .012, .8); bx(-5.45, 5.45, YM-.10, YM, 2.24, 2.68, 'mb0', .012, .8); [tube([(x, YM-.05, 3.72), (x, YM-.05, H_)], .018, 'chr', 6, L=9) for x in (-5.3, -1.8, 1.8, 5.3)]
    for x in (-3.4, 0, 3.4):
        r = .20; k = F3(28, 14, 8); tube([(x, 10.62, 3.72), (x, 10.62, H_)], .010, 'mfe', 5, L=9); [lathe(x, 10.62, 3.36+q*.055, [(r-.012, 0), (r, .014), (r, .040), (r-.012, .054)], 'tbl', k, L=9) for q in range(6)]; lathe(x, 10.62, 3.69, [(r-.012, 0), (.06, .10), (.03, .14)], 'chr', k, L=9)
def blob_pain(x, y): tube([(x, y-.18, 1.05), (x, y-.10, 1.055), (x, y+.12, 1.055), (x, y+.20, 1.05)], .05, 'mbo', F3(8, 6, 4), L=9)
def frigo_m():   # le distributeur de boîtes vert, sur son tabouret, contre la fresque
    with G.at(-W+.02, 9.2, 0, rz=pi/2):
        [tube([(s*.34, -.12-q*.42, .55), (s*.40, -.08-q*.50, 0)], .018, 'mfe', 6, L=9) for s in S2 for q in (0, 1)]; bx(-.40, .40, -.60, -.05, .52, .56, 'mfe', .008, 9); bx(-.42, .42, -.64, -.03, .56, 1.72, 've1', .05, 9); bx(-.44, .44, -.66, -.01, 1.72, 1.92, 'qro', .03, 9); lettres('BOISSONS', 0, -.665, 1.775, .10, .002, 'qbl', SAN); bx(-.34, .34, -.655, -.63, .92, 1.62, 'mfe', .01, 9)
        for j in range(3):
            for q in range(4): lathe(-.25+q*.167, -.655, .96+j*.22, [(.050, 0), (.056, .01), (.056, .15), (.048, .165), (0, .166)], ('qro', 'or1', 'qeb', 'qja')[(j+q) % 4], F3(11, 8, 5), L=9)
        bx(-.30, .30, -.665, -.63, .66, .82, 'mfe', .01, 9); bx(.30, .37, -.66, -.64, 1.05, 1.35, 'chr', .004, 9)
def poubelle_m(rz, x, y):   # le meuble à plateaux : bois blond, trappe « MERCI », la pile
    with G.at(x, y, 0, rz=rz):
        bx(-.50, .50, -.58, 0, .06, 1.12, 'mbo', .02, .8); bx(-.48, .48, -.56, -.02, 0, .06, 'mfe', .004, 9); bx(-.54, .54, -.62, 0, 1.12, 1.18, 'mbu', .014, .8); bx(-.38, .38, -.60, -.57, .68, 1.02, 'mfe', .012, 9); bx(-.34, .34, -.612, -.595, .72, .98, 'mja', .010, 9); lettres('MERCI', 0, -.615, .80, .11, .002, 'qn3', SAN); bx(-.40, .40, -.592, -.575, .14, .58, 'mta', .010, 9); lettres('POUBELLE', 0, -.595, .32, .085, .002, 'mbn', SAN)
        [bx(-.24, .20, -.48, -.14, 1.18+k*.022, 1.198+k*.022, 'mfe', .006, 9) for k in range(F3(10, 8, 4))]
def suspension(x, y):   # la petite lampe de verre blanc et rose
    tube([(x, y, 2.72), (x, y, H_)], .008, 'chr', 5, L=9); lathe(x, y, 2.62, [(.035, .0), (.035, .11), (.012, .13)], 'mb0', F3(12, 8, 6), L=9)
SUSP = [(s*XT, y) for s in S2 for y in TY]+[(s*XP, y) for s in S2 for y in TY]
def meubles_m():
    k = 0
    for s in S2:
        for y in TY:
            table_m(s*XT, y, 1.34, .72, k); [chaise_m(s*XT+u*.33, y+q*.68, 0 if q > 0 else pi, k+int(u*q)) for q in S2 for u in S2]
            table_m(s*XP, y, .72, .72, k+1); [chaise_m(s*XP+q*.66, y, -q*pi/2, k+int(q)+1) for q in S2]; k += 1
    [suspension(x, y) for x, y in SUSP]; frigo_m(); poubelle_m(-pi/2, W-.02, 9.25)
    for x in (-5.55, 5.55): R = np.random.default_rng(int(x*3+60)); plante(x, .42, 0, .22, R, 1.1)
def lumieres_m():
    for x, y in SUSP: lathe(x, y, 2.44, [(.055, 0), (.10, .015), (.125, .07), (.10, .14), (.045, .19)], ('vam', 'vro2')[(x*y > 9)*1], F3(16, 10, 6), L=9)
    [lathe(x, 10.62, 3.365, [(.18, 0), (.001, .002)], 'voq', F3(18, 10, 6), L=9) for x in (-3.4, 0, 3.4)]; [boule(x, 10.62, 3.36, .09, 'vam', nu=F3(12, 8, 5), nv=F3(8, 5, 3)) for x in (-3.4, 0, 3.4)]
    [bx(x-.6, x+.6, 13.6, 13.85, H_-.05, H_-.01, 'vbl', .006, 9) for x in (-3, 0, 3)]; [bx(x-.55, x+.55, y-.09, y+.09, H_-.045, H_-.004, 'vbl', .006, 9) for x in (-3.1, 3.1) for y in (3.2, 5.6, 8.7)]
def resto(): G.objet(N('b_moS')); sols_m(); murs_m(); comptoir_m(); cuisine_m(); meubles_m(); G.objet(N('v_moL')); lumieres_m()
LAMPES.clear(); LAMPES['b_moS'] = [(x, y, 2.35, .6) for x, y in SUSP]+[(x, y, H_-.3, .9) for x in (-3.1, 3.1) for y in (3.2, 5.6, 8.7)]+[(x, 13.7, 3.8, .9) for x in (-3, 0, 3)]+[(x, 10.4, 3.1, .7) for x in (-3.4, 0, 3.4)]+[(W+.5, y, 2.1, .7) for y in (2.0, 4.4)]
if __name__ == '__main__':
    LOIN = False; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if MOB else 1.; resto()
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    SANS_FOND = True; finition('mouchon_in', sols={n: None for n in G.objs}, vu=('v_moL',), r_l=.05, clair=.16)

# (10.604) Le carrefour devant le métro Poissonnière. La boulangerie du 107, à l'angle (b_c le pan coupé et sa porte, b_f côté Faubourg, b_b côté Bellefond), et Les Volcans, 105 rue du Faubourg-Poissonnière : le café-brasserie-tabac devant le métro Poissonnière, d'après une photo (tout est redessiné) — la boiserie brune, le bandeau noir aux lettres d'or, la grande baie du premier étage, le store marron ; et la table nappée de la terrasse
#   python volcans.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade (8,16 m), -y devant (la rue), z en haut. p_vo la façade, i_vo la salle derrière les vitres, lum_vo ce qui brille, t_vo la table et sa nappe
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime.py').read().split("# ---- la façade")[0])
for n, c, k in (('vb1', '#592813', dict(refl=.22, rough=.42)), ('vb2', '#54260f', dict(refl=.22, rough=.42)), ('vb3', '#6c3519', dict(refl=.22, rough=.42)), ('vno', '#141213', dict(refl=.3, rough=.3)), ('vn2', '#262223', dict(refl=.25, rough=.35)), ('vor', '#d9ab46', dict(refl=.5, rough=.3)), ('vo2', '#8d6a22', {}), ('vst', '#4a2316', {}), ('vs2', '#47200f', {}), ('vbl', '#f4efe4', {}), ('vcr', '#e6d3a6', {}), ('vrg', '#b3222a', {}), ('vr2', '#7a151c', {}), ('vve', '#1f5b3b', {}), ('var', '#272c2a', {}), ('vzi', '#b9b2a6', dict(refl=.5, rough=.3)), ('vba', '#d7862a', {}), ('vbv', '#2f6b3a', {}), ('vbb', '#5a2a12', {}), ('vlu', '#ffdf9c', {}), ('vlr', '#ff4a34', {}), ('vlv', '#58e08a', {}), ('vna', '#f7f4ec', {}), ('vpi', '#1b1b1d', dict(refl=.2, rough=.5)), ('vre', '#26313a', dict(refl=.6, rough=.08)), ('vr3', '#35444f', dict(refl=.6, rough=.08)), ('vfe', '#3f6a2c', {}), ('vf2', '#5c8a3a', {})): mat(n, c, **k)
SER = 'LiberationSerif-Bold.ttf'; SAN = 'LiberationSans-Bold.ttf'; ITA = 'LiberationSerif-BoldItalic.ttf'; A, B = -4.08, 4.08
def panneau_b(x0, x1, z0, z1, y=-.06, m='vb1', c='vb3'):   # un panneau de boiserie : le bâti, la table, sa moulure
    bt(x0, x1, y, 0, z0, z1, m, .008)
    if LOIN or x1-x0 < .2: return
    a = .085; profil([(x0+a, z0+a), (x1-a, z0+a), (x1-a, z1-a), (x0+a, z1-a)], [(0, -y), (.012, -y+.022), (.030, -y+.022), (.045, -y+.004)], c, L=9); bt(x0+a+.07, x1-a-.07, y-.012, y, z0+a+.07, z1-a-.07, 'vb2', .006)
def blason(x, z, t1, t2, m):   # la plaque de bière : l'écu, son bord doré, deux mots
    P = lambda k: [(x+k*u, z+k*v) for u, v in ((-.23, .26), (-.12, .30), (0, .33), (.12, .30), (.23, .26), (.24, -.02), (.17, -.20), (0, -.32), (-.17, -.20), (-.24, -.02))][::-1]
    for k, y, c in ((1.10, -.085, 'vor'), (1., -.095, m)): p = P(k); G.add([(a, y, b) for a, b in p]+[(a, -.05, b) for a, b in p], [np.array([list(range(10))[::-1]]), np.array([[j, j+10, (j+1) % 10+10, (j+1) % 10] for j in range(10)])], c, L=9)
    if LOIN: return
    lettres(t1, x, -.098, z+.09, .075, .002, 'vbl', SAN); lettres(t2, x, -.098, z-.04, .055, .002, 'vor', ITA); boule(x, -.098, z-.17, .045, 'vba', (.8, .3, 1.1), 10, 7); boule(x, -.100, z-.115, .042, 'vbl', (.9, .3, .5), 9, 6)
def facade_v():
    # le soubassement de pierre et la boiserie, les piles du rez-de-chaussée
    for a, b in ((A, -3.62), (3.62, B)): bt(a, b, -.08, .30, 0, .34, 'vn2', .012); panneau_b(a, b, .34, 2.95); panneau_b(a, b, 2.95, 3.55, -.05)
    for a, b in ((-3.62, -.95), (.95, 3.62)):   # les deux devantures vitrées : l'allège, les montants noirs, la traverse et l'imposte
        bt(a, b, -.05, .16, 0, .16, 'vn2', .008); n = 3; [panneau_b(a+(b-a)*i/n, a+(b-a)*(i+1)/n, .16, .72, -.03, 'vno', 'vn2') for i in range(n)]; bt(a, b, -.07, .16, .72, .78, 'vno', .008)
        for i in range(n+1): x = a+(b-a)*i/n; bt(max(a, x-.035), min(b, x+.035), -.05, .08, .78, 2.95, 'vno', .006)
        bt(a, b, -.05, .08, 2.32, 2.39, 'vno', .006); bt(a, b, -.05, .10, 2.90, 3.0, 'vno', .006)
    for s in S2:   # la porte, grande ouverte : les battants vitrés repliés contre les tableaux
        bt(*sorted((s*.95, s*.84)), -.06, .16, 0, 2.95, 'vno', .008); x = s*.80
        for z0, z1 in ((.02, .34), (2.18, 2.30)): bt(*sorted((x, x+s*.045)), .10, .84, z0, z1, 'vno', .004)
        for y0, y1 in ((.10, .18), (.76, .84)): bt(*sorted((x, x+s*.045)), y0, y1, .02, 2.30, 'vno', .004)
        LOIN or tube([(x-s*.03, .66, 1.0), (x-s*.05, .66, 1.05), (x-s*.05, .66, 1.45), (x-s*.03, .66, 1.5)], .012, 'vor', 6, L=9)
    bt(-.84, .84, -.05, .10, 2.32, 2.42, 'vno', .006); bt(-.84, .84, -.05, .10, 2.90, 3.0, 'vno', .006); LOIN or lettres('105', 0, -.052, 2.55, .22, .004, 'vor', SER)
    bt(-.90, .90, -.16, .16, 0, .03, 'vzi', .006)
    bt(-3.62, 3.62, -.06, .10, 3.0, 3.55, 'vb2', .006)
    # le bandeau noir du rez-de-chaussée
    bt(A, B, -.12, .30, 3.55, 4.12, 'vno', .012); [bande(A, B, p, 'vb1') for p in ([(0, 4.10), (.16, 4.13), (.22, 4.17), (.26, 4.23), (.26, 4.27), (0, 4.31)],)]
    for z in (3.62, 4.03): bt(A+.08, B-.08, -.126, -.12, z, z+.018, 'vor', 0)
    lettres('CAFÉ  –  BRASSERIE', .35, -.13, 3.71, .235, .018, 'vor', SER); LOIN or [bt(x-.006, x+.006, -.126, -.12, 3.64, 4.03, 'vor', 0) for x in (-2.55, 2.95)]
    lettres('PMU', -3.25, -.13, 3.71, .235, .018, 'vor', SAN); lettres('TABAC', 3.50, -.13, 3.74, .17, .016, 'vor', SER)
    # le premier étage : la grande baie, les panneaux de bois, les plaques
    for a, b in ((A, -3.70), (3.70, B)): panneau_b(a, b, 4.31, 6.28, -.09)
    for a, b in ((-3.70, -2.42), (2.42, 3.70)): panneau_b(a, b, 4.31, 6.28, -.05)
    blason(-3.06, 5.42, 'BIÈRE', "d'Alsace", 'vr2'); blason(3.06, 5.42, 'BIÈRE', 'Pression', 'vve')
    bt(-2.42, 2.42, -.10, .10, 4.31, 4.46, 'vno', .01); bt(-2.42, 2.42, -.10, .10, 6.14, 6.28, 'vno', .01)
    for x in np.linspace(-2.42, 2.42, 5): bt(max(-2.42, x-.045), min(2.42, x+.045), -.09, .08, 4.46, 6.14, 'vno', .008)
    bt(-2.42, 2.42, -.07, .06, 5.02, 5.09, 'vno', .006)
    LOIN or [tube([(x0, -.20, 4.62), (x0, -.20, 4.36)], .012, 'vno', 5, L=9) for x0 in np.linspace(-2.3, 2.3, 12)]; tube([(-2.4, -.20, 4.62), (2.4, -.20, 4.62)], .016, 'vno', 6, L=9)
    # le grand bandeau : LES VOLCANS en lettres d'or
    bt(A, B, -.20, .30, 6.28, 7.14, 'vno', .014); bande(A, B, [(.18, 7.12), (.24, 7.16), (.28, 7.22), (.38, 7.28), (.38, 7.36), (0, 7.42)], 'vb1'); [bt(A+.07, B-.07, -.207, -.20, z, z+.022, 'vor', 0) for z in (6.33, 7.06)]
    lettres('LES  VOLCANS', 0, -.21, 6.42, .44, .05, 'vor', SER, 1.12)
    # le store marron, ses bras, son lambrequin
    n = F3(13, 7, 3); zs, zb, ys, yb = 3.50, 2.80, -.13, -1.45; X = np.linspace(-3.75, 3.75, F3(31, 16, 2)); f = lambda t: (ys+(yb-ys)*t, zs+(zb-zs)*t-.05*math.sin(pi*t))
    nappe([[(x, *f(t)) for x in X] for t in np.linspace(0, 1, n)], 'vst', double=True, L=9); w = lambda x: .035*abs(math.sin(x*pi/.375)); nappe([[(x, yb-.004*j, zb-(.27+w(x) if j else 0)) for x in (X if not MOB else X)] for j in (0, 1)], 'vs2', double=True, L=9)
    lettres('LES  VOLCANS', 0, yb-.012, zb-.19, .135, .003, 'vbl', SAN, 1.3); tube([(-3.75, yb, zb), (3.75, yb, zb)], .022, 'vno', 6, L=9)
    for s in S2: nappe([[(s*3.75, ys, zs), (s*3.75, *f(.5)), (s*3.75, yb, zb)], [(s*3.75, ys, zs-.7), (s*3.75, -.8, 2.75), (s*3.75, yb, zb-.02)]], 'vst', double=True, L=9) if 0 else tube([(s*3.70, -.10, 2.72), (s*3.70, -.75, 2.86), (s*3.70, yb, zb)], .016, 'vno', 6, L=9)
    # les ardoises, le menu, la carotte
    for x, t in ((-3.17, 'Plats du jour'), (3.17, 'Formule midi')):
        bt(x-.36, x+.36, -.12, -.075, 1.02, 2.12, 'vb3', .008); bt(x-.31, x+.31, -.126, -.12, 1.07, 2.07, 'var', 0)
        if not LOIN: lettres(t, x, -.129, 1.93, .072, .001, 'vcr', ITA); [lettres(q, x, -.129, 1.78-i*.118, .046, .001, 'vbl' if i % 3 else 'vcr', ITA) for i, q in enumerate(('Œuf mayonnaise  14 F', 'Poulet frites  46 F', 'Steak frites  52 F', 'Quiche salade  29 F', 'Tarte maison  22 F', 'Le menu  65 F'))]
    for s in S2:   # la carotte rouge du tabac, en drapeau
        x = 3.86; P = [(-1.02, 0), (-.80, .34), (-.56, 0), (-.80, -.34)]; G.add([(x+s*.05, y, 5.0+z) for y, z in P], [np.array([[0, 1, 2, 3]] if s < 0 else [[3, 2, 1, 0]])], 'vrg', L=9)
        with G.at(x, -.79, 0, rz=s*pi/2): lettres('TABAC', 0, -.052, 4.95, .10, .003, 'vbl', SAN)
    G.add([(3.86+s*.05, y, 5.0+z) for s in (-1, 1) for y, z in ((-1.02, 0), (-.80, .34), (-.56, 0), (-.80, -.34))], [np.array([[j, (j+1) % 4, (j+1) % 4+4, j+4] for j in range(4)]), np.array([[j+4, (j+1) % 4+4, (j+1) % 4, j] for j in range(4)])], 'vr2', L=9); tube([(3.86, -.05, 5.0), (3.86, -.58, 5.0)], .016, 'vno', 5, L=9)
    if not LOIN:   # les jardinières de la corniche
        R = np.random.default_rng(4)
        for x in np.linspace(-3.6, 3.6, F3(64, 34, 8)): z = 7.40+.12*R.random(); boule(x, -.16+.06*R.normal(), z, .085+.05*R.random(), ('vfe', 'vf2')[int(R.random()*2)], (1.1, .8, .9), 6, 4)
def salle_v():   # derrière les vitres : le carrelage noir et blanc, le zinc, les bouteilles, les banquettes ; à l'étage, le reflet du ciel et des lampes
    D = 3.28; X = np.linspace(-3.6, 3.6, F3(19, 13, 7)); Y = np.linspace(.0, D, F3(10, 7, 4))
    for i in range(len(X)-1):
        for j in range(len(Y)-1): G.add([(X[i], Y[j], .02), (X[i+1], Y[j], .02), (X[i+1], Y[j+1], .02), (X[i], Y[j+1], .02)], [np.array([[0, 1, 2, 3]])], ('vna', 'vpi')[(i+j) % 2], L=9)
    quad_(-3.6, 3.6, D, .02, 3.0, 'vcr'); quad_(-3.6, 3.6, D-.01, .02, 1.0, 'vb1'); nappe([[(x, y, 3.0) for x in (-3.6, 3.6)] for y in (.1, D)], 'vcr', vers=(0, 0, -1), L=9)
    for s in S2: nappe([[(s*3.6, y, z) for y in (.1, D)] for z in (.02, 3.0)], 'vcr', vers=(-s, 0, 0), L=9)
    bt(-3.0, .2, 1.75, 2.25, .02, 1.05, 'vb1', .01); bt(-3.05, .25, 1.70, 2.30, 1.05, 1.11, 'vzi', .012); [bt(-3.0+i*.64+.05, -3.0+(i+1)*.64-.05, 1.735, 1.75, .2, .92, 'vb3', .006) for i in range(5)]
    for z in (1.45, 1.85, 2.25):
        bt(-3.0, .2, D-.22, D-.02, z-.025, z, 'vb2', .004)
        for i in range(F3(26, 17, 8)): x = -2.9+i*3.0/F3(26, 17, 8); h = .24+.05*((i*7) % 3); lathe(x, D-.13, z, [(.036, 0), (.038, h*.6), (.013, h*.78), (.013, h), (0, h)], ('vbv', 'vba', 'vbb', 'vrg', 'vve')[(i*3+int(z*9)) % 5], F3(9, 7, 5), L=9)
    bt(-2.6, -2.05, 1.80, 2.2, 1.11, 1.52, 'vzi', .03); [lathe(-1.7+i*.12, 1.95, 1.11, [(.03, 0), (.035, .10), (0, .10)], 'vna', F3(9, 7, 5), L=9) for i in range(6)]
    for x in (1.6, 2.9):   # les banquettes et leurs tables
        bt(x-.52, x+.52, 2.55, 3.05, .02, .46, 'vr2', .03); bt(x-.52, x+.52, 2.98, 3.14, .46, 1.0, 'vr2', .03); bt(x-.36, x+.36, 1.75, 2.35, .72, .76, 'vna', .01); bt(x-.03, x+.03, 2.0, 2.06, .02, .72, 'vno', .004)
    for a in range(4): x0 = -2.42+a*1.21; quad_(x0, x0+1.21, .02, 5.05, 6.2, 'vr3'); quad_(x0, x0+1.21, .02, 4.4, 5.05, 'vre')
    if not LOIN: plat_([(-2.4, 5.1), (-1.5, 5.1), (-1.5, 5.75), (-1.9, 5.95), (-2.4, 5.8)], .012, 'vre'); plat_([(1.2, 5.1), (2.4, 5.1), (2.4, 5.9), (1.6, 5.7), (1.2, 5.5)], .012, 'vre')
def feux_v():
    for x in (-2.4, -1.2, 0, 1.2, 2.4): boule(x, 1.4, 2.62, .11, 'vlu', nu=F3(12, 8, 5), nv=F3(8, 5, 3))
    for x in (-1.8, -.6, .6, 1.8): boule(x, -.005, 5.62, .055, 'vlu', (1, .1, 1), F3(10, 7, 5), F3(6, 4, 3))
    tube([(3.86, -.79+.24*math.cos(t), 5.0+.36*math.sin(t)) for t in np.linspace(0, 2*pi, 5)], .010, 'vlr', 4, L=9)
def table_v():   # la petite table carrée, sa nappe blanche à plis, le set noir en losange, les couverts
    a = .33; z = .730; n = F3(33, 17, 9); T = np.linspace(0, 1, n)[:-1]
    def bord(t, k, ze, amp): u = (t*4) % 4; i = int(u); v = u-i; c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; p, q = c[i], c[(i+1) % 4]; x, y = p[0]+(q[0]-p[0])*v, p[1]+(q[1]-p[1])*v; r = 1+amp*math.sin(t*2*pi*F3(16, 8, 4)); return (x*a*k*r, y*a*k*r, ze-(.10*(1-abs(2*v-1))**0 if 0 else 0)-(.075*(abs(2*v-1)**3) if ze < .6 else 0))
    T = list(T)+[0.]; nappe([[bord(t, k, ze, am) for t in T] for k, ze, am in ((1., z, 0), (1.03, z-.02, 0), (1.05, z-.12, .02), (1.09, z-.26, .045))], 'vna', double=True, L=9); G.add([(-a, -a, z), (a, -a, z), (a, a, z), (-a, a, z)], [np.array([[0, 1, 2, 3]])], 'vna', L=9)
    tube([(0, 0, .02), (0, 0, .70)], .028, 'vpi', 8, L=9); lathe(0, 0, 0, [(.21, 0), (.20, .03), (.05, .06), (0, .06)], 'vpi', F3(14, 9, 6), L=9)
exec(open(_d+'/pains.py').read())
for n, c, k in (('bro', '#c32634', {}), ('bru', '#94182a', {}), ('brs', '#d92a4c', dict(refl=.2, rough=.4)), ('bbl', '#fff8ee', {}), ('bno', '#1a1a1c', dict(refl=.3, rough=.35)), ('bfe', '#e9e2d2', {}), ('bmu', '#f0dcae', {}), ('bbo', '#8a5a30', {}), ('bda', '#d9c9a4', {}), ('bdb', '#8d3a30', {})): mat(n, c, **k)
def pierre(x0, x1, z0, z1, h=.40):   # les assises de pierre à joints creux
    n = max(1, round((z1-z0)/h)); e = (z1-z0)/n; bt(x0, x1, -.02, .30, z0, z1, 'fs2', 0); [bt(x0, x1, -.06, 0, z0+i*e+(.010 if i else 0), z0+(i+1)*e, 'fst', .012 if not MOB else 0) for i in range(n)] if not LOIN else bt(x0, x1, -.06, 0, z0, z1, 'fst', 0)
def store_b(x, w, txt, zt=3.24, av=.92):
    X = np.linspace(x-w/2, x+w/2, F3(15, 9, 2)); f = lambda t: (-.08-(av-.08)*t, zt-.52*t-.03*math.sin(pi*t)); nappe([[(q, *f(t)) for q in X] for t in np.linspace(0, 1, F3(8, 5, 2))], 'bro', double=True, L=9); c = lambda q: .035*abs(math.cos((q-x)*pi/.30)); nappe([[(q, -av-.004*j, zt-.52-(.22+c(q) if j else 0)) for q in np.linspace(x-w/2, x+w/2, F3(31, 19, 3))] for j in (0, 1)], 'bru', double=True, L=9)
    for s in S2: nappe([[(x+s*w/2, -.08, zt), (x+s*w/2, -av, zt-.52)], [(x+s*w/2, -.08, zt-.60), (x+s*w/2, -av, zt-.60)]], 'bru', double=True, L=9)
    tube([(x-w/2, -av, zt-.52), (x+w/2, -av, zt-.52)], .018, 'bno', 5, L=9); LOIN or lettres(txt, x, -av-.012, zt-.68, min(.088, 1.45*w/len(txt)), .002, 'bbl', ITA)
def enseigne_b(x, s=1):   # l'enseigne ronde en drapeau : le rond rouge, l'épi et la baguette
    y = -.62; [G.add([(x+q*.045, y+.32*math.cos(t), 3.62+.32*math.sin(t)) for t in np.linspace(0, 2*pi, F3(29, 19, 11))[:-1]], [np.arange(F3(28, 18, 10))[None] if q > 0 else np.arange(F3(28, 18, 10))[::-1][None]], 'brs', L=9) for q in S2]; nappe([[(x+q*.045, y+.32*math.cos(t), 3.62+.32*math.sin(t)) for t in np.linspace(0, 2*pi, F3(29, 19, 11))] for q in S2], 'bru', double=True, L=9); tube([(x, -.02, 3.62), (x, -.32, 3.62)], .016, 'bno', 5, L=9)
    if LOIN: return
    for q in S2:
        baguette((x+q*.055, y-.15, 3.50), (x+q*.055, y+.13, 3.70), .030, 'pfa', 0); [boule(x+q*.05, y+.10-.035*i+.02*(-1)**i, 3.52+.036*i, .017, 'pfa', (.5, .8, 1.5), 6, 4) for i in range(7)]
        with G.at(x, y, 0, rz=q*pi/2): lettres('PAIN', 0, -.049, 3.38, .075, .002, 'bbl', SAN)
def vitrine_b(x0, x1, z0=.62, z1=2.86):   # l'ouverture : le tableau de pierre, le cadre noir, l'allège de carreaux crème et bordeaux, l'étalage
    bt(x0, x1, .02, .24, 0, z0-.05, 'bdb', 0); LOIN or [bt(x0+(i+.04)*(x1-x0)/6, x0+(i+.96)*(x1-x0)/6, .010, .02, .10+j*.21, .29+j*.21, 'bda' if (i+j) % 2 else 'bfe', .003) for i in range(6) for j in range(2)]; bt(x0-.02, x1+.02, -.10, .26, z0-.06, z0, 'fs2', .012)
    for a, b, c, d in ((x0, x0+.055, z0, z1), (x1-.055, x1, z0, z1), (x0, x1, z0, z0+.055), (x0, x1, z1-.055, z1), (x0, x1, 2.34, 2.39)): bt(a, b, .10, .17, c, d, 'bno', .005)
def etal_b(x0, x1, z0=.62, seed=0):   # derrière la vitre : la boutique, les gradins, les pains et les gâteaux
    quad_(x0-.05, x1+.05, 1.30, z0, 2.86, 'bmu'); nappe([[(x, y, 2.86) for x in (x0-.05, x1+.05)] for y in (.2, 1.3)], 'bfe', vers=(0, 0, -1), L=9); [nappe([[(x, y, z) for y in (.2, 1.3)] for z in (z0, 2.86)], 'bmu', vers=(v, 0, 0), L=9) for x, v in ((x0-.05, 1), (x1+.05, -1))]
    w = x1-x0; bt(x0, x1, .20, .62, z0, z0+.06, 'bbo', 0); bt(x0, x1, .62, 1.28, z0, z0+.30, 'bbo', 0); n = max(2, int(w/.24))
    for i in range(n):
        x = x0+.12+(i+.5)*(w-.24)/n; k = (i+seed) % 6
        if k == 0: tarte(x, .40, z0+.06, .098, 0)
        elif k == 1: [croissant(x+q*.03, .30+j*.10, z0+.06, .3*q) for j in range(3) for q in S2]
        elif k == 2: gateau(x, .40, z0+.06, .095, 0)
        elif k == 3: tarte(x, .40, z0+.06, .098, 1)
        elif k == 4: [religieuse(x+q*.045, .30+j*.10, z0+.06, 'pch' if j % 2 else 'pdo') for j in range(3) for q in S2]
        else: tarte(x, .40, z0+.06, .098, 3)
        prix_p(x, .215, z0+.06, '')
    m = max(2, int(w/.44)); [(gerbe(x0+.2+(i+.5)*(w-.4)/m, .95, z0+.30, F3(13, 9, 5), .74, .13, seed+i) if (i+seed) % 2 == 0 else [miche(x0+.2+(i+.5)*(w-.4)/m, .84, z0+.30, .15, (i+seed) % 4), miche(x0+.2+(i+.5)*(w-.4)/m+.02, 1.10, z0+.42, .15, 0)]) for i in range(m)]
    bt(x0, x1, 1.10, 1.28, 1.92, 1.95, 'bbo', 0); [miche(x0+.16+i*.30, 1.17, 1.95, .115, i % 4) for i in range(int((w-.2)/.30))]
def rideau_f(x0, x1, z1=2.86):   # la porte de service noire, l'épi blanc peint dessus
    bt(x0, x1, .06, .12, 0, z1, 'bno', .004); LOIN or [bt(x0+.05, x1-.05, .05, .06, .1+i*.12, .19+i*.12, 'vn2', .003) for i in range(22)]; c = (x0+x1)/2; ovale(c, 1.75, .26, .34, .035, 'bbl'); ovale(c, 1.75, .24, .32, .033, 'bno')
    LOIN or [ovale(c+q*(.045+.0*i), 1.60+.055*i, .034, .020, .030, 'bbl') for i in range(6) for q in S2]; LOIN or (bt(c-.006, c+.006, .028, .032, 1.48, 1.94, 'bbl', 0), lettres('fournil', c, .034, 1.22, .10, .002, 'bbl', ITA))
def mur_b(W_, trous, txt, xt, c='brs'):   # la pierre, percée ; la corniche ; les lettres rouges
    a = -W_/2; X = [a]+[v for q in trous for v in q[:2]]+[-a]
    for i in range(0, len(X), 2):
        if X[i+1]-X[i] > .02: bt(X[i], X[i+1], -.10, .30, 0, .44, 'fs2', .012); pierre(X[i], X[i+1], .44, 2.90)
    pierre(a, -a, 2.90, 4.06, .39); bande(a, -a, [(.02, 4.02), (.10, 4.06), (.12, 4.12), (.24, 4.22), (.26, 4.32), (.26, 4.38), (0, 4.42)], 'fst')
    for q in trous: [bt(*sorted((x, x+.001)), .0, .30, 0, 2.90, 'fst', 0) for x in q[:2]]; bt(q[0], q[1], -.02, .30, 2.86, 2.90, 'fst', 0)
    lettres(txt, xt, -.075, 3.46, .27 if W_ > 3 else .20, .025, c, SER)
CB = (('b_c', 2.95, [(-.78, .78, 'p')]), ('b_f', 8.58, [(-3.75, -1.55, 'v'), (-.75, 1.45, 'v'), (2.3, 3.6, 'v')]), ('b_b', 3.96, [(-1.62, -.62, 'f'), (.15, 1.55, 'v')]))   # (b_f : le pan coupé est à sa gauche ; b_b : à sa droite)
def boulange(n, W_, trous):
    G.objet(N('p_'+n)); mur_b(W_, trous, {'b_c': 'BOULANGERIE', 'b_f': 'PÂTISSERIE  ·  CONFISERIE', 'b_b': 'PÂTISSERIE'}[n], {'b_c': 0, 'b_f': -1.15, 'b_b': .55}[n])
    for i, (a, b, k) in enumerate(trous):
        if k == 'v': vitrine_b(a, b); store_b((a+b)/2, b-a+.24, ('Tradition et Qualité', 'depuis 1986', 'Pains spéciaux')[i % 3 if n == 'b_f' else 0])
        elif k == 'f': rideau_f(a, b)
        else:   # la porte, grande ouverte entre deux petites glaces
            store_b(0, 2.05, 'Tradition et Qualité depuis 1986', av=1.05); bt(a, b, -.10, .30, 0, .03, 'fs2', .006); [bt(*sorted((s*.78, s*.70)), .10, .18, 0, 2.86, 'bno', .005) for s in S2]; bt(a, b, .10, .18, 2.30, 2.38, 'bno', .005); bt(a, b, .10, .18, 2.80, 2.86, 'bno', 0); LOIN or lettres('107', 0, .097, 2.50, .17, .003, 'pdo', SER)
            for s in S2: [bt(*sorted((s*.70, s*.655)), y0, y1, z0, z1, 'bno', .003) for y0, y1, z0, z1 in ((.18, .26, .02, 2.28), (.80, .88, .02, 2.28), (.18, .88, .02, .30), (.18, .88, 2.18, 2.28))]; LOIN or tube([(s*.63, .70, 1.0), (s*.61, .70, 1.05), (s*.61, .70, 1.35), (s*.63, .70, 1.4)], .012, 'pdo', 6, L=9)
    if n != 'b_c': enseigne_b({'b_f': -4.05, 'b_b': 1.78}[n])
    G.objet(N('i_'+n))
    for i, (a, b, k) in enumerate(trous):
        if k == 'v': etal_b(a+.05, b-.05, seed=i*3+(0 if n == 'b_f' else 2))
        elif k == 'p':
            D = 3.2; quad_(-1.4, 1.4, D, 0, 3.0, 'bmu'); [nappe([[(s*1.4, y, z) for y in (.3, D)] for z in (0, 3.0)], 'bmu', vers=(-s, 0, 0), L=9) for s in S2]; nappe([[(x, y, 2.95) for x in (-1.4, 1.4)] for y in (.2, D)], 'bfe', vers=(0, 0, -1), L=9); [G.add([(-1.4+q*.35, y, .012), (-1.05+q*.35, y, .012), (-1.05+q*.35, y+.36, .012), (-1.4+q*.35, y+.36, .012)], [np.array([[0, 1, 2, 3]])], ('bda', 'bdb')[(q+j) % 2], L=9) for q in range(8) for j, y in enumerate(np.arange(.18, 3.1, .36))]
            bt(-1.1, 1.1, 1.7, 2.2, 0, .95, 'bbo', .01); bt(-1.15, 1.15, 1.65, 2.25, .95, 1.0, 'bfe', .008); [tarte(-.85+i*.34, 1.92, 1.0, .10, (0, 1, 3, 5, 2, 4)[i]) for i in range(6)]
            for z in (1.35, 1.80, 2.25): bt(-1.3, 1.3, D-.34, D-.02, z-.03, z, 'bbo', 0); [miche(-1.1+i*.32, D-.18, z, .125, (i+int(z*3)) % 4) for i in range(8)] if z > 1.5 else [baguette((-1.15+i*.095, D-.2, z), (-1.13+i*.095, D-.10, z+.42), .026, ('pd1', 'pd2')[i % 2]) for i in range(F3(24, 17, 9))]
    G.objet(N('lum_'+n))
    for a, b, k in trous:
        if k != 'f': [boule(a+(b-a)*t, .75 if k == 'v' else 1.4, 2.72, .06, 'vlu', nu=F3(10, 7, 5), nv=F3(6, 5, 3)) for t in ((.25, .75) if b-a > 1.3 else (.5,))]
def cote_v():   # le côté des Volcans, rue de Bellefond : la pierre, la baie de bois qui tourne le coin, la porte de service
    W_ = 7.94; G.objet(N('p_vb')); mur_b(W_, [(-3.45, -.85), (1.55, 2.5)], 'BAR  ·  TABAC', -2.15, 'vb2'); a, b = -3.45, -.85
    [panneau_b(a+(b-a)*i/2, a+(b-a)*(i+1)/2, 0, .72, .02, 'vb1', 'vb3') if 0 else bt(a+(b-a)*i/2+.02, a+(b-a)*(i+1)/2-.02, .02, .12, .10, .66, 'vb2', .01) for i in range(2)]; bt(a, b, .04, .16, 0, .74, 'vb1', .004); bt(a-.03, b+.03, -.09, .16, .74, .80, 'vb3', .01)
    for i in range(3): x = a+(b-a)*i/2; bt(max(a, x-.04), min(b, x+.04), .02, .14, .80, 2.86, 'vb1', .006)
    bt(a, b, .02, .14, 2.80, 2.86, 'vb1', .004); bt(a, b, .02, .14, 2.30, 2.37, 'vb1', .004); quad_(a, b, .20, .80, 2.86, 'vr3')
    n = F3(60, 32, 9); X = np.linspace(a+.05, b-.05, n); nappe([[(x, .15+.018*math.sin(i*1.3), z+(.03*abs(math.sin(i*.65)) if z < 1 else 0)) for i, x in enumerate(X)] for z in (1.52, 1.2, .90)], 'vna', double=True, L=9); tube([(a, .13, 1.54), (b, .13, 1.54)], .012, 'vor', 6, L=9)
    bt(1.55, 2.5, .06, .12, 0, 2.86, 'vb2', .004); [bt(1.63, 2.42, .045, .06, z0, z1, 'vb1', .012) for z0, z1 in ((.15, 1.0), (1.12, 2.1), (2.25, 2.75))]; boule(1.68, .03, 1.06, .028, 'vor', nu=8, nv=6)
    LOIN or [bt(q, q+.02, -.03, -.01, .25, .65, 'vno', 0) for q in ()]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    G.objet(N('p_vo')); facade_v(); G.objet(N('i_vo')); salle_v(); G.objet(N('lum_vo')); feux_v(); G.objet(N('t_vo')); table_v(); [boulange(*q) for q in CB]; cote_v()
if __name__ == '__main__':
    tout(False); tout(True)
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    finition('volcans', sols={}, vu=('i_vo', 'lum_vo', 'i_b_c', 'i_b_f', 'i_b_b', 'lum_b_c', 'lum_b_f', 'lum_b_b'), r_l=.06, clair=.0)

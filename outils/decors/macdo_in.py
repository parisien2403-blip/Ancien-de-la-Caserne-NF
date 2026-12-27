# (10.594) La salle du McDonald's des Grands Boulevards, 1990 : le comptoir et ses caisses sous le grand vide, l'escalier, l'étage en mezzanine et ses fenêtres sur le Rex (inventée, dans l'esprit de l'époque)
#   python macdo_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0, le mur des menus à y = 12,7 ; l'étage à 3,6 m, de y = 0 à 8,4
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime_in.py').read().split("\nMENU = (")[0].replace("logo(0, 4.07, 2.7, .82, -.05, ep=.05, mot=0)", "pass"))
_q = open(_d+'/macdo.py').read(); exec(_q[_q.index("for n, c, k in (('mpi'"):_q.rindex("# ---- la façade")])
HE, YE, HT = 3.6, 8.4, 7.0; EX0, EX1, EY0, EY1 = -7.95, -6.40, 6.0, 11.6; NM_ = 20; H_ = HT
for n, c, k in (('sbr', '#8a4f36', dict(refl=.1, rough=.5)), ('sb2', '#a5684a', dict(refl=.1, rough=.5)), ('sbe', '#e9d9b8', dict(refl=.12, rough=.45)), ('boi', '#9a6338', dict(refl=.1, rough=.5)), ('bo2', '#7a4a28', {}), ('mqt', '#b23a30', {}), ('lai2', '#d8a83e', dict(refl=.5, rough=.25)), ('van', '#fff3cf', {}), ('vmj', '#ffc51c', {}), ('vmr', '#d8242f', {})): mat(n, c, **k)
def soubass(d, c, s, a, b):   # le lambris de bois, ses joints, la cimaise jaune
    face_m(d, c, s, a, b, 0, 1.0, 'boi', .012, .6); boite_m(d, c, s, a, b, 0, .03, 0, .11, 'bo2', .004, 1.); boite_m(d, c, s, a, b, 0, .035, 1.0, 1.06, 'jau2', .006, 1.)
    n = 0 if LOIN else int((b-a)/(.32 if not MOB else .64)); [boite_m(d, c, s, a+(i+.5)*(b-a)/n-.006, a+(i+.5)*(b-a)/n+.006, 0, .014, .12, .99, 'bo2', .001, 9) for i in range(n)]
def bandeau(d, c, s, a, b, z=2.72): boite_m(d, c, s, a, b, 0, .05, z, z+.30, 'ske', .004, 1.); [boite_m(d, c, s, a, b, 0, .065, q, q+.03, 'jau2', .004, 1.) for q in (z-.025, z+.295)]
def dalles(x0, x1, y0, y1, z, a, b, p=.5):
    p = p if not LOIN else p*2; nx, ny = round((x1-x0)/p), round((y1-y0)/p)
    for i in range(nx):
        for j in range(ny): u, v = x0+i*(x1-x0)/nx, y0+j*(y1-y0)/ny; carreau(u, u+(x1-x0)/nx, v, v+(y1-y0)/ny, z, a if (i+j) % 2 else b)
def sols_m():
    dalles(-W, W, 0, YM, 0, 'sbr', 'sb2'); dalles(-W, W, YM, P, 0, 'cr1', 'cr1', 1.); nappe([[(x, y, HT) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, YM, 17)], 'pfd', vers=(0, 0, -1), L=9); nappe([[(x, y, 4.) for x in np.linspace(-W, W, 9)] for y in np.linspace(YM, P, 4)], 'pfd', vers=(0, 0, -1), L=9)
    for y in (2.1, 5.2, 8.4, 11.2): bx(-W, W, y-.14, y+.14, HT-.28, HT, 'pfd', .02, .7)
def murs_m():
    for s in S2:
        face_m('y', s*W, -s, 0, P, 1.0, HT, 'mrf'); soubass('y', s*W, -s, 0, YM); bandeau('y', s*W, -s, 0, YM if s > 0 else 5.6)
        with G.at(s*W, 0, 0, rz=-s*pi/2):
            X = lambda y: -s*y if s > 0 else y
            for i, y in enumerate((1.5, 3.5, 5.5, 7.5, 9.5) if s > 0 else (1.5, 3.5)): logo(X(y), 2.87, .40, .24, -.056)
            for i, y in enumerate((2.5, 4.5, 6.5) if s > 0 else (2.5, 4.4)): x = X(y); bx(x-.45, x+.45, -.035, 0, 1.36, 2.62, 'bo2', .012, 9); affiche(x, 1.40, .82, 1.18, -.040, (i+(3 if s > 0 else 0)) % 6)
            for i, y in enumerate((10.2, 11.6) if s > 0 else (9.6, 11.4)): x = X(y); bx(x-.62, x+.62, -.035, 0, 3.9, 5.75, 'bo2', .012, 9); affiche(x, 3.95, 1.14, 1.75, -.040, (i*3+(1 if s > 0 else 4)) % 6)
    B = [(-7.45, -4.35), (-4.1, -1.25), (1.25, 4.1), (4.35, 7.45)]; D_ = (-.98, .98); mur_l('x', 0, 1, -W, W, [(a, b, .42, 3.0) for a, b in B]+[(*D_, 0, 3.0)], HE, 'mrf', False)
    with G.at(0, 0, HE):   # les fenêtres de l'étage
        E = [(-7.45, -4.55), (-4.25, -1.35), (-1.05, 1.05), (1.35, 4.25), (4.55, 7.45)]; mur_l('x', 0, 1, -W, W, [(a, b, .74, 2.86) for a, b in E], HT-HE, 'mrf', False)
        for a, b in E: ebras('x', -.16, .02, a, b, .74, 2.86, 'pfd', True); X = np.linspace(a, b, 4 if b-a > 2.5 else 3); [bx(max(a, x-.04), min(b, x+.04), -.12, -.03, .74, 2.86, 'mfe', .006, 9) for x in X]; [bx(a, b, -.12, -.03, z, z+.08, 'mfe', .006, 9) for z in (.74, 2.30, 2.78)]
        soubass('x', 0, 1, -W, W) if 0 else bx(-W, W, 0, .025, 0, .72, 'boi', .004, .6)
    for a, b in B+[D_]:
        z0, z1 = (.42, 3.0) if b-a > 2.2 else (0, 3.0); n = 3 if z0 else 2; ebras('x', -.16, .02, a, b, z0, z1, 'pfd', z0 > 0); X = np.linspace(a, b, n+1); [bx(max(a, x-.04), min(b, x+.04), -.12, -.03, z0, z1, 'mfe', .006, 9) for x in X]; [bx(a, b, -.12, -.03, z, z+.08, 'mfe', .006, 9) for z in ((z0, 2.45, z1-.08) if z0 else (2.42, z1-.08))]
        if z0: bx(a-.06, b+.06, .0, .30, z0-.06, z0, 'boi', .012, 9); R = np.random.default_rng(int(a*10+99)); [plante(a+.35+q*(b-a-.7)/2, .16, z0, .17+.04*(q % 2), R, .45) for q in ((0, 2) if not MOB else (1,))]
    [bx(*sorted((s*.12, s*.17)), -.02, .05, .85, 1.35, 'chr', .01, 9) for s in S2]; bx(-.85, .85, .25, 1.15, .001, .016, 'no1', .004, 9)
def garde_m(p, q, z, h=1.0):   # le garde-corps : lisse de laiton, panneaux rouges et jaunes entre les poteaux
    p, q = np.array(p, float), np.array(q, float); l = np.linalg.norm(q-p); n = max(1, round(l/1.15)); f = lambda t: tuple(p+(q-p)*t)
    tube([(*f(0), z+h), (*f(1), z+h)], .032, 'lai2', F3(9, 6, 4), L=9); tube([(*f(0), z+.12), (*f(1), z+.12)], .016, 'lai2', F3(6, 5, 3), L=9); tube([(*f(0), z+h-.16), (*f(1), z+h-.16)], .016, 'lai2', F3(6, 5, 3), L=9)
    for i in range(n+1): x, y = f(i/n); tube([(x, y, z), (x, y, z+h)], .022, 'lai2', F3(8, 6, 4), L=9); LOIN or boule(x, y, z+h+.03, .042, 'lai2', nu=9, nv=6)
    for i in range(n):
        for k in range(F3(7, 7, 0)): x, y = f((i+(k+1)/8)/n); tube([(x, y, z+.12), (x, y, z+h-.16)], .008, 'ske' if k % 2 else 'lai2', F3(5, 4, 3), L=9)
def escalier():   # vingt marches le long du mur de gauche : on monte en revenant vers le boulevard
    g, h = (EY1-EY0)/NM_, HE/NM_
    for i in range(NM_):
        y1 = EY1-i*g; z = (i+1)*h; bx(EX0, EX1, y1-g, y1, z-h, z-.03, 'sbe', .004, .8); bx(EX0, EX1, y1-g, y1+.025, z-.03, z, 'mqt', .008, .8); LOIN or bx(EX0, EX1, y1+.018, y1+.028, z-.028, z-.004, 'lai2', .002, 9)
    ln = lambda x, m, s: G.add([(x, EY1+.03, 0), (x, EY1+.03, .02), (x, EY0, HE), (x, EY0, HE-.42), (x, EY1-.62, 0)], [np.array([[0, 1, 2, 3, 4]] if s > 0 else [[4, 3, 2, 1, 0]])], m, L=9)
    ln(EX1+.03, 'ske', -1); ln(EX1+.032, 'ske', 1) if 0 else None; ln(EX0, 'ske', 1); G.add([(EX0, EY1-.62, 0), (EX1+.03, EY1-.62, 0), (EX1+.03, EY0, HE-.42), (EX0, EY0, HE-.42)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'pfd', L=9); ln(EX1+.031, 'ske', 1)
    for x in (EX1+.0, EX0+.07):   # les deux mains courantes, les poteaux
        P_ = lambda t, e: (x, EY1-(EY1-EY0)*t, HE*t+e); tube([P_(0, .92), P_(1, .92)], .030, 'lai2', F3(9, 6, 4), L=9)
        if x > EX1-.1: [tube([P_(t, .0), P_(t, .92)], .018 if i % 3 == 0 else .008, 'lai2' if i % 3 == 0 else 'ske', F3(7, 5, 4), L=9) for i, t in enumerate(np.linspace(0, 1, F3(25, 25, 7)))]; boule(*P_(0, .97), .055, 'lai2', nu=10, nv=7)
        else: [tube([P_(t, .92), (EX0, P_(t, 0)[1], P_(t, .84)[2])], .012, 'lai2', 5, L=9) for t in np.linspace(.05, .95, 5)]
    with G.at(EX1+.9, EY1+.72, 0): lathe(0, 0, 0, [(.18, 0), (.17, .02), (.022, .03), (.022, 1.45)], 'lai2', F3(14, 9, 6), L=9); bx(-.30, .30, -.03, .03, 1.35, 1.72, 'ske', .02, 9); [(lettres('SALLE', 0, q, 1.57, .085, .002, 'fbl', SAN), lettres("À L'ÉTAGE", 0, q, 1.42, .075, .002, 'jau2', SAN)) for q in (-.032,)]
def dalle_e():   # le plancher de l'étage, son nez, son plafond en dessous
    for x0, x1, y0, y1 in ((-W, W, 0, EY0), (EX1, W, EY0, YE)): dalles(x0, x1, y0, y1, HE, 'sbe', 'cr2' if 0 else 'cr1', .5); nappe([[(x, y, HE-.30) for x in np.linspace(x0, x1, 13)] for y in np.linspace(y0, y1, 7)], 'pfd', vers=(0, 0, -1), L=9)
    bx(EX1, W, YE-.02, YE+.06, HE-.36, HE+.03, 'ske', .008, .7); [bx(EX1, W, YE+.05, YE+.072, z, z+.03, 'jau2', .002, 9) for z in (HE-.33, HE-.03)]; bx(EX1-.03, EX1+.03, EY0, YE, HE-.34, HE+.02, 'ske', .006, .8); bx(EX0, EX1, EY0-.05, EY0+.01, HE-.30, HE-.002, 'ske', .006, .8)
    with G.at(0, YE+.075, 0, rz=pi): [logo(x, HE-.165, .36, .24, 0) for x in AF(-7, 6, 2.0)]
    garde_m((EX1+.05, YE-.06), (W-.03, YE-.06), HE); garde_m((EX1+.05, EY0), (EX1+.05, YE-.06), HE)
def tabouret_h(x, y): lathe(x, y, 0, [(.21, 0), (.20, .02), (.03, .04), (.03, .66)], 'chr', F3(16, 10, 6), L=9); lathe(x, y, .66, [(.10, 0), (.185, .02), (.19, .07), (.16, .10), (0, .105)], 'ske', F3(18, 11, 7), L=9); LOIN or nappe([[(x+r*math.cos(a), y+r*math.sin(a), .26) for a in np.linspace(0, 2*pi, 15)] for r in (.135, .155)], 'chr', vers=(0, 0, 1), L=9)
TBH = [-6.6, -5.4, -3.4, -2.2, 2.2, 3.4, 5.4, 6.6]
def etage():
    dalle_e()
    with G.at(0, 0, HE):
        [box(1, y) for y in (2.7, 4.7, 6.7)]; box(-1, 2.9)
        for i, (x, y) in enumerate(TE): table_r(x, y, i+1); [chaise_f(x+q*.66, y+.02*q, -q*pi/2+(.10 if i % 2 else -.07)) for q in S2]
        for a, b in ((-7.4, -1.5), (1.5, 7.4)): bx(a, b, .06, .50, 1.00, 1.04, 'boi', .012, .7); bx(a, b, .49, .51, .985, 1.055, 'ske', .006, .9); [bx(x-.03, x+.03, .10, .44, 0, 1.0, 'bo2', .006, 9) for x in np.linspace(a+.1, b-.1, 3)]
        [tabouret_h(x, .92) for x in TBH]; jardin(-4.9, -.9, 7.75, 21); jardin(2.2, 5.4, 7.75, 23)
        for s in S2:
            with G.at(s*W, 0, 0, rz=-s*pi/2):
                X = lambda y: -s*y if s > 0 else y
                for i, y in enumerate((1.5, 3.7, 5.7) if s > 0 else (1.5, 3.7)): x = X(y); bx(x-.55, x+.55, -.035, 0, 1.25, 2.55, 'bo2', .012, 9); affiche(x, 1.29, 1.0, 1.22, -.040, (i*2+(1 if s > 0 else 0)) % 6)
            soubass('y', s*W, -s, 0, YE if s > 0 else EY0)
        with G.at(0, .0, 0): [bx(*sorted((s*1.35, s*1.05)), .0, .03, .9, 2.6, 'ske', .01, 9) for s in S2] if 0 else None
TB_ = [(-3.35, 2.7), (-3.35, 5.3), (3.35, 2.7), (3.35, 5.3)]; TE = [(-3.4, 3.1), (-3.4, 5.7), (0, 3.1), (0, 5.7), (3.4, 3.1), (3.4, 5.7)]
SUSP = [(W-.85, y, 1.92, HE-.3) for y in (2.5, 4.5, 6.5)]+[(-W+.85, y, 1.92, HE-.3) for y in (2.5, 4.5)]+[(x, y, 1.92, HE-.3) for x, y in TB_]+[(W-.85, y, HE+1.92, HT) for y in (2.7, 4.7, 6.7)]+[(-W+.85, 2.9, HE+1.92, HT)]+[(x, y, HE+1.95, HT) for x, y in TE]
GLO = [(x, 9.7, 4.7) for x in (-4.6, -1.55, 1.55, 4.6)]   # les grosses boules blanches du vide
def lampes_m():
    for x, y, z, h in SUSP: tube([(x, y, z+.30), (x, y, h)], .007, 'no1', 5, L=9); lathe(x, y, z, [(.23, 0), (.225, .05), (.16, .17), (.05, .27), (.03, .33)], 'jau2', F3(24, 14, 8), L=9); nappe([[(x+r*math.cos(t), y+r*math.sin(t), z+q) for t in np.linspace(0, 2*pi, F3(25, 15, 9))] for r, q in ((.228, .002), (.155, .165), (.04, .26))], 'fbl', vers=(0, 0, -1), L=9)
    for x, y, z in GLO: tube([(x, y, z+.34), (x, y, HT)], .010, 'lai2', 6, L=9); lathe(x, y, z+.30, [(.13, 0), (.10, .05), (.02, .09)], 'lai2', F3(14, 9, 6), L=9)
def divers_m():
    [box(1, y) for y in (2.5, 4.5, 6.5)]; [box(-1, y) for y in (2.5, 4.5)]
    for i, (x, y) in enumerate(TB_): table_r(x, y, i); [chaise_f(x+q*.66, y+.02*q, -q*pi/2+(.10 if i % 2 else -.07)) for q in S2]
    jardin(-5.6, -1.9, 7.85, 5); jardin(1.9, 5.6, 7.85, 9); poubelle(1, 9.1); 
    for x in (-5.9, 5.9): bx(x-.17, x+.17, YE-.42, YE-.08, 0, HE-.3, 'mrf', .02, .8); bx(x-.19, x+.19, YE-.44, YE-.06, 0, 1.0, 'boi', .01, .9)   # les deux piliers qui portent l'étage
    with G.at(4.95, 9.75, 0):   # les ballons
        [boule(.16*math.cos(k*2.1)*(1+k*.12), .16*math.sin(k*2.1)*(1+k*.12), 2.0+.17*(k % 4), .125, ('ske', 'jau2')[k % 2], (1, 1, 1.18), F3(14, 9, 6), F3(9, 6, 4)) for k in range(7)]; [tube([(.16*math.cos(k*2.1)*(1+k*.12), .16*math.sin(k*2.1)*(1+k*.12), 1.86+.17*(k % 4)), (0, 0, .28)], .0025, 'fbl', 3, L=9) for k in range(7)]; bx(-.16, .16, -.16, .16, 0, .28, 'ske', .02, 9)
MENU = (('LES MENUS', (('Menu Big Mac', '32,00'), ('Menu Royal Cheese', '33,00'), ('Menu Filet-O-Fish', '30,00'), ('Menu McNuggets', '32,00'), ('Happy Meal', '21,00'), ('avec frites et boisson', ''))),
    ('LES SANDWICHS', (('Big Mac', '18,00'), ('Royal Cheese', '19,00'), ('Cheeseburger', '10,50'), ('Hamburger', '9,00'), ('Filet-O-Fish', '16,50'), ('McChicken', '17,50'))),
    ('POULET & FRITES', (('6 Chicken McNuggets', '18,50'), ('9 Chicken McNuggets', '26,00'), ('Petite frite', '7,00'), ('Grande frite', '10,50'), ('Salade du chef', '20,00'), ('sauces au choix', ''))),
    ('BOISSONS & DESSERTS', (('Coca-Cola, Sprite, Fanta', '7,50'), ('Milkshake', '11,00'), ('Café, thé, chocolat', '5,50'), ('Sundae', '10,00'), ('Chausson aux pommes', '7,00'), ('caramel, fraise, chocolat', ''))))
def nuggets(cx, cz, w, y): plat_([(cx-w*.5, cz-w*.28), (cx+w*.5, cz-w*.28), (cx+w*.58, cz+w*.02), (cx-w*.58, cz+w*.02)], y, 'mro'); [ovale(cx+w*u, cz+w*v, w*.17, w*.12, y-.001-.0005*i, 'ifr' if i % 2 else 'ipn', n=(9, 7, 5)) for i, (u, v) in enumerate(((-.34, .08), (-.02, .10), (.32, .08), (-.18, .22), (.16, .23)))]
def lumieres():
    y = YM-.345
    for i, (t, L_) in enumerate(MENU):
        x = -3.98+i*2.653; quad_(x-1.27, x+1.27, y, 2.35, 3.48, 'vbl'); quad_(x-1.27, x+1.27, y-.003, 3.27, 3.48, 'vmr'); lettres(t, x, y-.006, 3.325, .10, .001, 'vmj', SAN); q = y-.006; c = 2.98
        (burger(x-.94, c+.02, .46, q, 0, 0), frites(x-.60, c-.02, .24, q-.004)) if i == 0 else burger(x-.82, c, .62, q, 0, 0) if i == 1 else nuggets(x-.82, c-.06, .56, q) if i == 2 else (glace(x-1.0, c-.02, .32, q), gobelet(x-.62, c, .24, q))
        (burger(x-.94, 2.58, .46, q, 0, 1), gobelet(x-.60, 2.58, .20, q-.004)) if i == 0 else burger(x-.82, 2.58, .56, q, 0, 2) if i == 1 else frites(x-.82, 2.58, .32, q) if i == 2 else glace(x-.82, 2.56, .30, q)
        if LOIN: continue
        for j, (n, p) in enumerate(L_):
            z = 3.10-j*.133; g_ = 1.27 if any(c in 'gjpqyç,' for c in n) else 1.; o = len(n)*.0285*.5; lettres(n, x-.40+min(o, .66), y-.005, z-(.007 if g_ > 1 else 0), (.054 if n[0].isupper() else .046)*g_, .0008, 'vno' if p else 'vmr', SAN, 1. if len(n) < 21 else .92); p and lettres(p, x+1.10, y-.005, z, .064, .0008, 'vmr', SAN)
    arches(0, 4.35, 1.75, YM-.06, 'vmj', ep=.10); lettres("McDonald's", 0, YM-.10, 3.83, .30, .03, 'vbl', SAN, .93)
    for x in (-5.3, 0, 5.3): [bx(x-.62, x+.62, y_-.32, y_+.32, HE-.335, HE-.302, 'vam', .006, 9) for y_ in (1.6, 6.4)]; [bx(x-.62, x+.62, y_-.32, y_+.32, HT-.035, HT-.006, 'vam', .006, 9) for y_ in (3.6, 6.8, 9.9)]
    [bx(x-.5, x+.5, 13.6, 13.9, 3.95, 3.99, 'vbl', .006, 9) for x in (-3, 0, 3)]; [boule(x, y_, z+.07, .055, 'vbl', nu=F3(10, 7, 5), nv=F3(7, 5, 3)) for x, y_, z, h in SUSP]; [boule(x, y_, z, .33, 'van', nu=F3(20, 13, 8), nv=F3(13, 9, 6)) for x, y_, z in GLO]
def resto(): G.objet(N('b_mcS')); sols_m(); murs_m(); escalier(); comptoir_f(); cuisine_f(); lampes_m(); divers_m(); G.objet(N('b_mcE')); etage(); G.objet(N('v_mcL')); lumieres()
LAMPES['b_mcS'] = LAMPES['b_mcE'] = [(x, y, z-.10, .5) for x, y, z, h in SUSP]+[(x, y, z-.45, 1.1) for x, y, z in GLO]+[(x, y, HE-.45, .8) for x in (-5.3, 0, 5.3) for y in (1.6, 6.4)]+[(x, y, HT-.3, .8) for x in (-5.3, 0, 5.3) for y in (3.6, 6.8)]+[(x, YM-1.0, 3.0, .7) for x in (-4, -1.3, 1.3, 4)]+[(x, 13.7, 3.8, .9) for x in (-3, 0, 3)]
if __name__ == '__main__':
    tout(False) if 0 else None
    LOIN = False; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if MOB else 1.; resto()
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    SANS_FOND = True; finition('macdo_in', sols={n: None for n in G.objs}, vu=('v_mcL',), r_l=.05, clair=.16)

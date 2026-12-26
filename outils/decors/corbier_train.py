# Le Corbier, le petit train blanc et bleu : la locomotive au nez rond et sa grille, les voitures vitrées, leurs roues, et l'arrêt au bord du pré
#   python corbier_train.py <dossier> [échantillons] [leger|compte]     Repère : l'avant vers +x, z en haut, le sol à 0 ; chaque véhicule autour de son milieu
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_pre.py').read().split('\nR0 = 7.5')[0])
for n, c in dict(tbc='#f3f2ec', tbl='#1f4fb0', tbf='#163a84', tbk='#2f66cc', tch='#b9bfc4', tgr='#7c8186', tnr='#17181a', tpn='#232427', tcu='#cf9f3c', trg='#c02a24', tor='#e88a24', tsi='#2a4f9a', tsf='#1c3568', tbo='#a9713f', tbf2='#7c4c28', tpl='#ece8dc', tso='#5b5e60', flam='#ffe2a8').items(): mat(n, c)
SG = (1, -1)
def lx(x, y, z, prof, m, seg, sens=1, ferme=True):   # un tournage couché dans le sens de la marche
    with G.at(x, y, z, ry=sens*pi/2): lathe(0, 0, 0, prof, m, seg, L=9, ferme=ferme)
def ly(x, y, z, prof, m, seg, s=1, ferme=True):   # un tournage couché en travers (vers le côté s)
    with G.at(x, y, z, rx=-s*pi/2): lathe(0, 0, 0, prof, m, seg, L=9, ferme=ferme)
def aile(xr, x0, x1, zt=.80, r=.41, y=.88):   # le bas de caisse percé d'un passage de roue, son garde-boue, son liseré
    A = np.linspace(0, pi, F_(19, 9)); C = [(xr+r*math.cos(a), .32+r*math.sin(a)) for a in A]
    for s in SG:
        H = [(c[0], zt) for c in C]
        nappe([[(u, s*y, h) for u, h in C], [(u, s*y, h) for u, h in H]], 'tbl', double=True, L=9)
        for a, b in ((xr+r, x1), (x0, xr-r)): b > a+.01 and lz(a, b, *sorted((s*(y-.03), s*y)), .34, zt, 'tbl', 0, L=9)
        nappe([[(u, s*q, h) for u, h in C] for q in (y+.035, y-.27)], 'tbf', double=True, L=9); tube([(u, s*(y+.03), h) for u, h in C], .014, 'tch', F_(6, 4), L=9)
def roue():
    G.objet(N('roue')); s = 1
    ly(0, -.11, 0, [(.0, 0), (.20, 0), (.235, .012), (.30, .010), (.318, .03), (.322, .07), (.322, .15), (.318, .19), (.30, .21), (.235, .208)], 'tpn', F_(36, 16), ferme=False)
    ly(0, -.11, 0, [(.235, .208), (.225, .214), (.212, .20), (.205, .165), (.09, .185), (.085, .215), (.055, .235), (0, .24)], 'tbc', F_(30, 14), ferme=False)
    if not LOIN:
        ly(0, -.11, 0, [(.200, .172), (.194, .178), (.186, .176)], 'tbl', 30, ferme=False); [ly(.135*math.cos(a), -.11, .135*math.sin(a), [(.016, .17), (.016, .195), (.008, .20), (0, .2)], 'tch', 7) for a in np.arange(6)*pi/3]
        for i in range(30):
            with G.at(0, 0, 0, ry=i*2*pi/30): [lz(-.012, .012, *q, .318, .328, 'tnr', 0, L=9) for q in ((-.085, -.02), (.01, .075))]
def toit(L_, w, z, h, b=.02):   # le toit bombé, blanc, sa rive bleue, sa gouttière
    n = F_(17, 7); Y = np.linspace(-w, w, n); f = lambda y: z+h*(1-abs(y/w)**2.6); X = [-L_, -L_+.03, L_-.03, L_]
    nappe([[(x, y*(.985 if abs(x) == L_ else 1), f(y)-(.03 if abs(x) == L_ else 0)) for y in Y] for x in X], 'tbc', vers=(0, 0, 1), L=9); nappe([[(x, y, z-.05+.4*(f(y)-z)) for y in Y] for x in (-L_, L_)], 'tpl', vers=(0, 0, -1), L=9)
    for s in SG: G.add([(s*L_, y, f(y)-.03) for y in Y]+[(s*L_, y, z-.05+.4*(f(y)-z)) for y in Y], [np.array([[i, i+1, i+1+n, i+n] if s > 0 else [i+1, i, i+n, i+1+n] for i in range(n-1)])], 'tbl', L=9); lz(-L_, L_, *sorted((s*(w-.012), s*(w+.014))), z-.065, z+.012, 'tbl', .008, L=9)
    LOIN or [tube([(x, y, f(y)+.004) for y in Y], .009, 'tpl', 5, L=9) for x in np.linspace(-L_+.25, L_-.25, max(3, int(L_*4)))]
def ecriteau(l, z):   # le panneau du toit, lisible des deux côtés, en lettres découpées
    lz(-l/2, l/2, -.028, .028, z, z+.34, 'tbc', .012, L=9)
    for a, b, c, d in ((-l/2-.02, l/2+.02, z-.02, z+.018), (-l/2-.02, l/2+.02, z+.322, z+.36), (-l/2-.02, -l/2+.018, z, z+.34), (l/2-.018, l/2+.02, z, z+.34)): lz(a, b, -.036, .036, c, d, 'tbl', .006, L=9)
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r): lettres('Le Corbier · Les Sybelles', 0, -.029, z+.105, min(.15, l*.075), .008, 'tbl', SB)
    [lz(x-.02, x+.02, -.03, .03, z-.14, z, 'tgr', .004, L=9) for x in (-l*.36, l*.36)]
def loco():
    G.objet(N('loco'))
    lz(-1.55, 1.42, -.64, .64, .32, .80, 'tbf', .02, L=9); aile(-1.10, -1.60, -.30); aile(.90, -.30, 1.45); lz(-1.62, 1.47, -.90, .90, .795, .835, 'tbl', .014, L=9); lz(-1.60, 1.46, -.86, .86, .835, .842, 'tso', 0, L=9)
    # le nez : la grande virole blanche, ses cercles bleus, la grille ronde
    lx(0, 0, 1.25, [(.60, 0), (.62, .02), (.62, 1.36), (.612, 1.42), (.59, 1.47), (.555, 1.50), (.53, 1.505)], 'tbc', F_(48, 20), ferme=False)
    for u in (.05, .52, 1.30): lx(u, 0, 1.25, [(.618, -.026), (.632, -.02), (.632, .02), (.618, .026)], 'tbl', F_(48, 20), ferme=False)
    lx(1.40, 0, 1.25, [(.602, .06), (.606, .085), (.585, .108), (.545, .112), (.52, .098), (.515, .06)], 'tbl', F_(48, 20), ferme=False); lx(1.44, 0, 1.25, [(.53, 0), (0, .001)], 'tnr', F_(40, 18), ferme=False)
    for r in ((.45, .38, .31, .24, .17) if not LOIN else (.42, .26)): lx(1.475, 0, 1.25, [(r+.013, 0), (r+.010, .016), (r-.010, .016), (r-.013, 0)], 'tch', F_(40, 16), ferme=False)
    for a in np.arange(F_(8, 4))*2*pi/F_(8, 4): tube([(1.485, .09*math.cos(a), 1.25+.09*math.sin(a)), (1.485, .52*math.cos(a), 1.25+.52*math.sin(a))], .009, 'tch', 5, L=9)
    lx(1.45, 0, 1.25, [(.125, 0), (.12, .045), (.085, .062), (0, .068)], 'tbl', F_(24, 10), ferme=False); lx(1.45, 0, 1.25, [(.07, .066), (.06, .080), (0, .084)], 'tcu', F_(18, 8), ferme=False)
    lz(.02, 1.36, -.50, .50, .80, 1.0, 'tbl', .02, L=9)
    for s in SG:
        if not LOIN:   # les ouïes, les attaches du capot, la main courante
            for k in range(7):
                a = math.radians(8); y = .62*math.cos(a)
                lz(.70+k*.07, .745+k*.07, *sorted((s*(y-.02), s*(y+.012))), 1.16, 1.44, 'tpl', .004, L=9); lz(.745+k*.07, .757+k*.07, *sorted((s*(y-.02), s*(y+.004))), 1.17, 1.43, 'tnr', 0, L=9)
            [lz(u-.018, u+.018, *sorted((s*.60, s*.635)), 1.03, 1.12, 'tch', .004, L=9) for u in (.30, 1.10)]; tube([(.08, s*.50, 1.66), (.12, s*.53, 1.70), (1.18, s*.53, 1.70), (1.22, s*.50, 1.66)], .014, 'tch', 8, L=9)
        # les phares, leurs pattes, les clignotants
        tube([(1.42, s*.62, .83), (1.46, s*.66, .95)], .022, 'tch', F_(8, 4), L=9); lx(1.33, s*.67, 1.00, [(0, 0), (.05, .01), (.10, .06), (.125, .13), (.13, .19), (.118, .205), (.112, .195)], 'tch', F_(24, 10), ferme=False)
        boule(1.47, s*.80, .74, .04, 'tor', (.8, 1, 1), F_(10, 6), F_(6, 4)); lz(1.44, 1.47, *sorted((s*.75, s*.85)), .69, .79, 'tch', .006, L=9)
        lx(1.30, s*.22, 1.80, [(0, 0), (.01, 0)], 'tch', 6)
    # le pare-chocs, la plaque, la cloche
    tube([(1.30, -.90, .48), (1.52, -.84, .48), (1.60, -.60, .48), (1.62, 0, .48), (1.60, .60, .48), (1.52, .84, .48), (1.30, .90, .48)], .058, 'tbl', F_(12, 6), L=9); [lz(1.40, 1.60, s*.42-.03, s*.42+.03, .42, .54, 'tch', .006, L=9) for s in SG]
    with G.at(1.685, 0, .42, rz=pi/2): lz(-.26, .26, -.008, .008, 0, .13, 'tbc', .004, L=9); LOIN or lettres('1550 SY 73', 0, -.009, .035, .062, .003, 'tnr', SB)
    tube([(.86, 0, 1.86), (.86, 0, 1.92)], .02, 'tcu', F_(8, 5), L=9); [tube([(.86, s*.11, 1.86), (.86, s*.115, 2.02), (.86, s*.08, 2.09), (.86, 0, 2.11)], .012, 'tcu', F_(8, 4), L=9) for s in SG]; lathe(.86, 0, 1.90, [(.085, 0), (.088, .012), (.070, .04), (.058, .09), (.045, .125), (.015, .14), (.012, .19), (0, .20)], 'tcu', F_(20, 9), L=9, ferme=False); boule(.86, 0, 1.895, .02, 'tnr', nu=8, nv=5)
    # la cabine : le soubassement, le filet bleu, les montants ronds, le toit et son panneau
    for s in SG:
        lz(-1.60, .02, *sorted((s*.80, s*.86)), .84, 1.22, 'tbc', .012, L=9); lz(-1.61, .03, *sorted((s*.85, s*.872)), 1.165, 1.235, 'tbl', .008, L=9); lz(-1.60, .02, *sorted((s*.855, s*.866)), .86, .90, 'tbk', .003, L=9)
        for u in (-1.55, -.78, -.03): tube([(u, s*.83, 1.2), (u, s*.82, 2.40)], .036, 'tbc', F_(10, 5), L=9)
        lz(-1.58, .01, *sorted((s*.79, s*.85)), 2.28, 2.40, 'tbc', .01, L=9)
        if not LOIN:
            [lz(a, a+.006, *sorted((s*.858, s*.863)), .90, 1.17, 'tgr', 0, L=9) for a in (-.76, -.06)]; tube([(-.14, s*.87, 1.08), (-.14, s*.90, 1.08), (-.26, s*.90, 1.08), (-.26, s*.87, 1.08)], .010, 'tch', 6, L=9); lz(-.70, -.12, *sorted((s*.88, s*1.02)), .42, .45, 'tgr', .006, L=9); [tube([(q, s*.86, .60), (q, s*.98, .44)], .012, 'tgr', 5, L=9) for q in (-.66, -.16)]
            tube([(.0, s*.84, 1.62), (.10, s*1.02, 1.66), (.10, s*1.02, 1.74)], .010, 'tch', 6, L=9); lz(.08, .11, *sorted((s*.95, s*1.09)), 1.66, 1.90, 'tnr', .012, L=9); lz(.076, .081, *sorted((s*.962, s*1.078)), 1.675, 1.885, 'tch', 0, L=9)
    for u in (-1.60, -.02): lz(u-.03, u+.03, -.82, .82, .84, 1.25 if u < -1 else 1.30, 'tbc', .012, L=9); lz(u-.03, u+.03, -.80, .80, 2.28, 2.40, 'tbc', .01, L=9)
    if not LOIN: [(tube([(.02, s*.10, 1.40), (.03, s*.42, 1.88)], .007, 'tnr', 5, L=9), tube([(.032, s*.30, 1.58), (.036, s*.50, 1.98)], .010, 'tnr', 5, L=9)) for s in SG]
    with G.at(-.78, 0, 0): toit(1.02, 1.0, 2.40, .15)
    with G.at(-.70, 0, 0): ecriteau(1.8, 2.66)
    lathe(-1.60, .70, 2.44, [(.06, 0), (.06, .04), (.045, .05)], 'tnr', F_(14, 7), L=9); boule(-1.92+.28, 0, .52, .07, 'tnr', nu=F_(10, 6), nv=F_(6, 4)); tube([(-1.55, 0, .50), (-1.75, 0, .50)], .035, 'tnr', F_(8, 5), L=9)
    G.objet(N('i_loco'))   # la place du conducteur
    lz(-1.56, -.05, -.79, .79, .842, .86, 'tso', 0, L=9); lz(-.34, -.06, -.76, .76, .86, 1.24, 'tpn', .03, L=9); lz(-.42, -.06, -.50, .50, 1.20, 1.34, 'tnr', .03, L=9)
    lz(-1.40, -.98, -.38, .38, .86, 1.18, 'tsf', .02, L=9); lz(-1.42, -.94, -.42, .42, 1.18, 1.30, 'tsi', .045, L=9)
    with G.at(-1.42, 0, 1.28, ry=-.13): lz(-.10, 0, -.42, .42, 0, .56, 'tsi', .045, L=9)
    tube([(-.36, 0, 1.20), (-.60, 0, 1.40)], .022, 'tnr', F_(8, 5), L=9)
    with G.at(-.61, 0, 1.41, ry=-.88): anneau([(.19, 0), (.205, .014), (.19, .028), (.175, .014), (.19, 0)], 'tnr', F_(28, 12)); [lz(-.18, .18, -.012, .012, .008, .02, 'tgr', .003, L=9)]; lathe(0, 0, 0, [(.045, 0), (.04, .03), (0, .034)], 'tbl', 14, L=9)
    if not LOIN: [lx(-.428, y, 1.275, [(.05, 0), (.048, .012), (.040, .012), (.038, .006), (0, .006)], 'tch', 14, -1, ferme=False) for y in (-.22, 0, .22)]; [boule(-.43, y, 1.222, .010, m, nu=6, nv=4) for y, m in ((-.38, 'trg'), (-.34, 'tor'), (.34, 'verp'), (.38, 'tbk'))]; tube([(-.55, -.34, .86), (-.62, -.34, 1.16)], .010, 'tch', 6, L=9); boule(-.62, -.34, 1.18, .028, 'tnr', nu=8, nv=5)
    G.objet(N('verre_loco')); nappe([[(-.01, y, z) for y in (-.79, .79)] for z in (1.30, 2.29)], 'toi_', vers=(1, 0, 0), L=9); [nappe([[(x, s*.83, z) for x in q] for z in (1.24, 2.29)], 'toi_', vers=(0, s, 0), L=9) for s in SG for q in ((-1.52, -.81), (-.75, -.06))]; nappe([[(-1.60, y, z) for y in (-.79, .79)] for z in (1.25, 2.29)], 'toi_', vers=(-1, 0, 0), L=9)
    G.objet(N('l_phare')); [lx(1.45, s*.67, 1.00, [(.114, .07), (.09, .085), (.05, .094), (0, .097)], 'flam', F_(20, 9), ferme=False) for s in SG]
    G.objet(N('l_giro')); lathe(-1.60, .70, 2.49, [(.045, 0), (.047, .07), (.036, .11), (0, .13)], 'trg', F_(14, 7), L=9, ferme=False)
def voiture():
    G.objet(N('voit')); w = 1.80
    lz(-1.76, 1.76, -.60, .60, .34, .74, 'tbf', .02, L=9); [aile(x, a, b, .76) for x, a, b in ((-1.3, -1.8, 0), (1.3, 0, 1.8))]; lz(-1.82, 1.82, -.90, .90, .755, .80, 'tbl', .014, L=9)
    for s in SG:
        for i in range(3):   # trois portillons blancs, un par banquette : le panneau bombé, la moulure, la poignée, la charnière
            a, b = -w+i*1.2+.02, -w+(i+1)*1.2-.02; lz(a, b, *sorted((s*.82, s*.885)), .80, 1.29, 'tbc', .022, L=9); lz(a, b, *sorted((s*.878, s*.900)), 1.135, 1.225, 'tbl', .008, L=9)
            if LOIN: continue
            for q in ((a+.10, b-.10, .87, .882), (a+.10, b-.10, 1.068, 1.08), (a+.10, a+.112, .87, 1.08), (b-.112, b-.10, .87, 1.08)): lz(q[0], q[1], *sorted((s*.882, s*.892)), q[2], q[3], 'tbk', .003, L=9)
            tube([(a+.08, s*.895, 1.255), (a+.08, s*.925, 1.255), (a+.20, s*.925, 1.255), (a+.20, s*.895, 1.255)], .009, 'tch', 6, L=9); [lathe(b-.02, s*.892, h, [(.014, 0), (.014, .06)], 'tch', 8, L=9) for h in (.90, 1.04)]; tube([(a+.02, s*.86, 1.30), (b-.02, s*.86, 1.30)], .018, 'tch', 7, L=9)
        for i in range(4): u = -w+i*1.2+(.03 if i == 0 else -.03 if i == 3 else 0); tube([(u, s*.855, .8), (u, s*.85, 2.28)], .034, 'tbc', F_(10, 5), L=9)
        lz(-w, w, *sorted((s*.82, s*.875)), 2.18, 2.28, 'tbc', .01, L=9); lz(-1.7, 1.7, *sorted((s*.88, s*1.0)), .40, .43, 'tgr', .006, L=9); LOIN or [tube([(q, s*.80, .56), (q, s*.97, .42)], .012, 'tgr', 5, L=9) for q in (-.55, .55)]
    for u in (-w, w): lz(u-.025, u+.025, -.85, .85, .80, 1.42, 'tbc', .012, L=9); lz(u-.028, u+.028, -.86, .86, 1.135, 1.225, 'tbl', .008, L=9); lz(u-.02, u+.02, -.85, .85, 2.16, 2.28, 'tbc', .01, L=9)
    for s in SG: lx(-1.825, s*.66, 1.02, [(.05, 0), (.05, .02), (.04, .024)], 'tch', F_(14, 7), -1); lz(-1.84, -1.82, s*.40-.05, s*.40+.05, .97, 1.07, 'trg', .006, L=9)
    toit(1.92, .99, 2.28, .20); ecriteau(3.2, 2.60)
    tube([(-1.76, 0, .50), (-2.02, 0, .50)], .035, 'tnr', F_(8, 5), L=9); tube([(1.76, 0, .50), (1.96, 0, .50)], .03, 'tnr', F_(8, 5), L=9); LOIN or [tube([(1.80, s*.22, .56), (1.92, s*.24, .47), (2.02, s*.22, .56)], .010, 'tch', 5, L=9) for s in SG]
    G.objet(N('i_voit'))   # dedans : le plancher, trois banquettes capitonnées bleues à dossier de bois, le plafond, la main courante
    lz(-1.78, 1.78, -.82, .82, .80, .815, 'tso', 0, L=9); LOIN or [lz(-1.76, 1.76, y-.006, y+.006, .815, .821, 'tgr', 0, L=9) for y in np.arange(-.75, .8, .15)]
    if not LOIN:   # le plafond de lattes vernies et ses arceaux blancs
        g_ = lambda y: 2.225+.4*.20*(1-abs(y/.99)**2.6)
        for i in range(11): y = -.80+i*.16; lz(-1.78, 1.78, y-.074, y+.074, g_(y)-.012, g_(y)-.004, 'tbo', .003, L=9)
        [tube([(x, y, g_(y)-.016) for y in np.linspace(-.86, .86, 11)], .016, 'tbc', 6, L=9) for x in (-1.75, -.6, .6, 1.75)]; [tube([(-1.76, s*.70, 2.17), (1.76, s*.70, 2.17)], .012, 'tch', 6, L=9) for s in SG]
    for c in (-1.2, 0., 1.2):
        lz(c-.36, c+.06, -.78, .78, .82, 1.16, 'tbf2', .012, L=9); n = 1 if LOIN else 6
        for i in range(n): a = -.79+i*1.58/n; lz(c-.38, c+.10, a+.004, a+1.58/n-.004, 1.16, 1.26, 'tsi', .035 if not LOIN else 0, L=9)
        with G.at(c-.36, 0, 1.23, ry=-.17):
            lz(-.075, -.035, -.80, .80, 0, .60, 'tbo', .012, L=9)
            for i in range(n): a = -.77+i*1.54/n; lz(-.045, .03, a+.004, a+1.54/n-.004, .06, .52, 'tsi', .03 if not LOIN else 0, L=9)
            tube([(-.055, -.70, .60), (-.055, -.66, .67), (-.055, .66, .67), (-.055, .70, .60)], .014, 'tch', F_(8, 4), L=9)
    G.objet(N('verre_voit')); [nappe([[(x, s*.852, z) for x in (-w+i*1.2+.05, -w+(i+1)*1.2-.05)] for z in (1.31, 2.19)], 'toi_', vers=(0, s, 0), L=9) for s in SG for i in range(3)]; [nappe([[(s*w, y, z) for y in (-.82, .82)] for z in (1.42, 2.17)], 'toi_', vers=(s, 0, 0), L=9) for s in SG]
    G.objet(N('l_voit')); [boule(-1.75+i*3.5/n, s*.965, 2.195-.022*math.sin(pi*((i*4/n) % 1)), .021, 'flam', (1, 1, 1.3), F_(8, 4), F_(6, 3)) for n in (F_(16, 8),) for s in SG for i in range(n+1)]; [lz(a-.22, a+.22, -.05, .05, 2.222, 2.236, 'flam', .004, L=9) for a in (-1.2, 0, 1.2)]
    G.objet(N('l_rouge')); [lx(-1.848, s*.66, 1.02, [(.038, 0), (.03, .012), (0, .016)], 'trg', F_(12, 6), -1, ferme=False) for s in SG]
def arret():   # l'arrêt : le poteau, le panneau au petit train en relief, l'heure de départ
    G.objet(N('arret')); lathe(0, 0, 0, [(.20, 0), (.19, .05), (.07, .09), (.055, .12), (.050, 2.72), (.06, 2.74), (.05, 2.78), (0, 2.81)], 'tch', F_(18, 9), L=9, ferme=False)
    lz(-.56, .56, -.075, -.045, 1.92, 2.66, 'tbc', .016, L=9); lz(-.56, .56, .045, .075, 1.92, 2.66, 'tbc', .016, L=9); [lz(*q, 'tbl', .010, L=9) for q in ((-.59, .59, -.09, .09, 2.64, 2.69), (-.59, .59, -.09, .09, 1.89, 1.94), (-.59, -.545, -.09, .09, 1.92, 2.66), (.545, .59, -.09, .09, 1.92, 2.66))]
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):
            lz(-.545, .545, -.079, -.074, 1.94, 2.13, 'tbl', 0, L=9); lettres('PETIT TRAIN', 0, -.080, 1.99, .105, .006, 'tbc', SB); LOIN or lettres('Le Corbier · Les Sybelles', 0, -.076, 2.165, .052, .004, 'tbl', SB)
            y = lambda e: (-.075-e, -.070)   # le train, en découpe
            lz(.10, .42, *y(.012), 2.34, 2.40, 'tbl', .004, L=9); lz(.14, .27, *y(.014), 2.40, 2.55, 'tbl', .006, L=9); lz(.165, .245, *y(.018), 2.45, 2.52, 'tbc', .003, L=9); lz(.27, .41, *y(.016), 2.39, 2.49, 'tbk', .02, L=9); lz(.115, .29, *y(.018), 2.55, 2.57, 'tbl', .004, L=9)
            for c in (-.05, -.32): lz(c-.12, c+.12, *y(.012), 2.34, 2.43, 'tbl', .004, L=9); lz(c-.125, c+.125, *y(.014), 2.54, 2.56, 'tbl', .004, L=9); [lz(c+q-.006, c+q+.006, *y(.010), 2.43, 2.54, 'tbl', 0, L=9) for q in (-.11, 0, .11)]
            for u in (.16, .36, .02, -.12, -.25, -.39): ly(u, -.070, 2.335, [(.030, 0), (.030, .020), (.014, .022), (0, .022)], 'tnr', F_(14, 7), -1, ferme=False)
            lz(-.30, .30, -.068, -.050, 1.22, 1.72, 'tbl', .010, L=9); lz(-.27, .27, -.074, -.066, 1.25, 1.69, 'tbc', .004, L=9); LOIN or (lettres('DÉPARTS', 0, -.075, 1.60, .055, .003, 'tbl', SB), lettres('PARIS', 0, -.075, 1.50, .05, .003, 'tnr', SB), lettres('toutes les heures', 0, -.075, 1.42, .036, .003, 'tnr', SB), lettres('de 9 h à 23 h', 0, -.075, 1.33, .036, .003, 'tnr', SB))
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; roue(); loco(); voiture(); arret()
tout(False); tout(True)
_u = {q for o in G.objs.values() for p in o for q in p if isinstance(q, str)}; [MAT.pop(k) for k in list(MAT) if k not in _u and len(_u) > 9]
VU = [n for n in G.objs if n.startswith(('verre', 'l_', 'roue'))]
finition('train', sols={n: (None if n.startswith(('verre', 'l_', 'roue')) else 0.) for n in G.objs}, vu=VU, r_l=.05, clair=.14)

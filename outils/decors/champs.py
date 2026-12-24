# Les Champs-Élysées vers 1990 : le hall du cinéma, la parfumerie, le disquaire, le salon de l'automobile, la mode ; la marquise à ampoules ; les candélabres de Hittorff, les colonnes rostrales, l'entrée de pierre du métro, la grille d'arbre
#   python champs.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y vers l'intérieur (0 = le nu de la façade), z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
_h = open(ICI+'/haussmann.py').read(); WB = P/2-.235; exec(next(l for l in _h.split('\n') if l.startswith('WB')) if any(l.startswith('WB') for l in _h.split('\n')) else ''); exec(_h[_h.index("def boite("):_h.index("def rayon(")])
for n, c, k in (('moq', '#7c1a22', {}), ('moq2', '#5e1118', {}), ('marbre', '#ddd6c6', dict(tex='taille', ech=1.1)), ('marbren', '#2a2624', {}), ('peche', '#efc9a8', {}), ('glace', '#a9bcc2', {}), ('chrome', '#c9cdd0', {}), ('gris', '#8a8d90', {}), ('auto', '#a51320', {}), ('auto2', '#1f3e7a', {}), ('pneu', '#1b1b1c', {}), ('phare', '#f4f1e4', {}), ('peau', '#e8dccb', {}), ('soie', '#1c2340', {}), ('soie2', '#b98b3c', {}), ('soie3', '#7b2238', {}), ('candela', '#2c3a30', {}), ('candor', '#c49a45', {}), ('pmet', '#dcd2bc', PI_), ('pmets', '#efe7d5', PI_), ('fontn', '#2b2f2c', {}), ('jaune', '#e0b52c', {})): mat(n, c, **k)
w = WB
def mannequin(x, y, z, rz, m, robe=1):   # le mannequin de vitrine, sans visage
    with G.at(x, y, z, rz=rz):
        lathe(0, 0, 0, [(.15, 0), (.15, .012), (.02, .02), (.015, .5)], 'chrome', F_(14, 8), L=9); pr = [(.20, .42), (.19, .70), (.165, .90), (.118, 1.06), (.150, 1.24), (.155, 1.34), (.10, 1.42), (.042, 1.45)] if robe else [(.13, .72), (.165, .88), (.125, 1.04), (.17, 1.26), (.175, 1.36), (.10, 1.43), (.05, 1.45)]
        n = F3(26, 14, 7); nappe([[(r*1.12*math.cos(a)*(1+(.05*math.sin(a*9)*max(0, 1-(h-.4)*2.2) if robe else 0)), r*.74*math.sin(a), h) for a in np.linspace(0, 2*pi, n+1)] for r, h in pr], m, vers=(0, 0, 0) if False else (0, -.001, .001)); lathe(0, 0, 1.44, [(.045, 0), (.040, .07), (.062, .13), (.078, .20), (.070, .27), (.03, .32), (0, .325)], 'peau', F3(14, 9, 6), L=9)
        for s in S2: lisr([(s*.17, 0, 1.36), (s*.24, .0, 1.14), (s*.20, -.10, .94), (s*.12, -.16, .92)], [.05, .042, .030, .026], m if not robe else 'peau', F_(8, 5), F_(4, 2)); robe or tube([(s*.075, 0, .86), (s*.085, .0, .46), (s*.09, 0, .03)], [.085, .068, .055], m, F_(9, 6), L=9)
def flacon(x, y, z, k, h=.10):
    m = ('ambre', 'glace', 'peche', 'l1', 'l4')[k % 5]; k % 2 and bx(x-h*.30, x+h*.30, y-h*.16, y+h*.16, z, z+h*.70, m, .006, L=9) or lathe(x, y, z, [(h*.26, 0), (h*.34, h*.20), (h*.26, h*.55), (h*.10, h*.68)], m, F_(9, 6), L=9); bx(x-h*.09, x+h*.09, y-h*.09, y+h*.09, z+h*.68, z+h, 'or' if k % 3 else 'marbren', .004, L=9)
def interieurs():
    G.objet(N('b_cine')); boite('moq', 'moq2', 'marbren')   # le hall du cinéma : la caisse de verre et de cuivre, les portes capitonnées, les cadres de photos, le plafond d'ampoules
    if not LOIN: [nappe([[(-w+(i+.5+a)*2*w/7, .05+(j+.5+b)*3.15/9, .104) for a in (-.22, .22)] for b in (-.22, .22)], 'or', vers=(0, 0, 1), L=9) for i in range(7) for j in range(9) if (i+j) % 2]
    for s in S2:
        bx(*sorted((s*w, s*(w-.05))), .2, 3.2, .1, 1.05, 'marbren', .01); bx(*sorted((s*w, s*(w-.08))), .2, 3.2, 1.05, 1.10, 'laiton', .01)
        for y in (.75, 1.55, 2.35):
            with G.at(s*(w-.02), y, 1.85, rz=-s*pi/2): profil([(-.30, -.44), (.30, -.44), (.30, .44), (-.30, .44)], [(0, 0), (0, .04), (.025, .055), (.05, .02)], 'laiton', L=9); [nappe([[(a+u, -.008, b+v) for u in (-.115, .115)] for v in (-.085, .085)], f'l{(i*3+int(y*4)+(s > 0)*5) % 10}', vers=(0, -1, 0), L=9) for i, (a, b) in enumerate((a, b) for b in (.27, .06, -.15, -.33) for a in (-.13, .13))]
    for s in S2:   # les deux portes capitonnées de la salle
        bx(*sorted((s*.03, s*.62)), 3.08, 3.17, .1, 2.3, 'rouge', .02); LOIN or [boule(s*(.12+.10*i+(j % 2)*.05), 3.075, .32+j*.13, .014, 'laiton', nu=5, nv=3) for i in range(5) for j in range(14)]; LOIN or tube([(s*.09, 3.07, .95), (s*.09, 3.01, 1.0), (s*.09, 3.01, 1.45), (s*.09, 3.07, 1.5)], .016, 'laiton', 6, L=9); G.objet(G.cur) if False else None
    bx(-.66, .66, 3.05, 3.2, 2.3, 2.5, 'laiton', .02); bx(-.60, .60, 3.02, 3.06, 2.62, 2.86, 'lampe', .01)
    bx(-.42, .42, 1.55, 2.15, .1, 1.05, 'marbren', .03); bx(-.46, .46, 1.51, 2.19, 1.05, 1.10, 'laiton', .015); [tube([(x, y, 1.1), (x, y, 2.15)], .018, 'laiton', F_(7, 4), L=9) for x in (-.40, .40) for y in (1.57, 2.13)]; bx(-.48, .48, 1.49, 2.21, 2.13, 2.36, 'rouge', .03); bx(-.44, .44, 1.47, 1.495, 2.17, 2.32, 'lampe', .005); LOIN or [bx(-.30+.2*i, -.18+.2*i, 1.62, 1.66, 1.10, 1.17, ('creme', 'l1', 'l3', 'rouge')[i], .004, L=9) for i in range(4)]
    for s in S2: lathe(s*.55, .85, .1, [(.12, 0), (.12, .02), (.02, .04), (.018, .92), (.035, .94), (.035, .98), (0, 1.0)], 'laiton', F_(12, 7), L=9)
    LOIN or lisr([(-.55, .85, .98), (-.25, .85, .80), (0, .85, .76), (.25, .85, .80), (.55, .85, .98)], .022, 'rouge', 7, 3); [boule(x, y, 3.38, .035, 'lampe', nu=F_(7, 5), nv=F_(5, 3)) for x in np.linspace(-w+.15, w-.15, F3(7, 5, 3)) for y in np.linspace(.3, 2.9, F3(9, 6, 3))]; LAMPES[G.cur] = [(0, 1., 3.0), (0, 2.4, 2.9)]
    G.objet(N('b_parfum')); boite('marbre', 'peche')   # la parfumerie : les vitrines rondes à filets d'or, les flacons, le comptoir de marbre, le lustre
    for s in S2: [bx(*sorted((s*w, s*(w-.24))), y0, y0+.70, z-.012, z, 'glace', .003, L=9) for y0 in (.75, 1.6, 2.4) for z in (1.0, 1.35, 1.70, 2.05)]; bx(*sorted((s*w, s*(w-.26))), .7, 3.15, .1, .85, 'marbre', .02); [bx(*sorted((s*w, s*(w-.05))), y, y+.03, .85, 2.6, 'or', .008) for y in (.70, 1.52, 2.35, 3.12)]; bx(*sorted((s*w, s*(w-.28))), .7, 3.15, 2.4, 2.56, 'or', .03)
    if not LOIN: k = 0; [flacon(s*(w-.13), y0+.09+.105*i, z, int(R_.integers(20)), .12+.03*(i % 3)) for s in S2 for y0 in (.75, 1.6, 2.4) for z in (1.0, 1.35, 1.70, 2.05) for i in range(F_(6, 4))]
    lathe(0, 1.85, .1, [(.50, 0), (.50, .08), (.40, .12), (.38, .80), (.46, .86), (.46, .92), (0, .92)], 'marbre', F3(26, 14, 8), L=9); LOIN or [flacon(.33*math.cos(a), 1.85+.33*math.sin(a), 1.02, i, .13) for i, a in enumerate(np.arange(9)*2*pi/9)]; LOIN or lathe(0, 1.85, 1.02, [(.06, 0), (.02, .04), (.02, .14), (.11, .20), (.13, .30), (.09, .26)], 'or', 12, L=9); LOIN or [boule(.07*math.cos(a), 1.85+.07*math.sin(a), 1.36+.04*(i % 2), .055, ('gera2', 'blanc')[i % 2], nu=7, nv=5) for i, a in enumerate(np.arange(7)*.9)]
    for i, (x, h) in enumerate(((-.70, .62), (-.24, .86), (.24, .86), (.70, .62))): bx(x-.17, x+.17, .22, .52, .1, h, 'marbre', .015); LOIN or [flacon(x-.09+.09*j, .33+.05*(j % 2), h, i+j*2, .20-.05*(j % 2)) for j in range(3)]
    profil([(-.52, 1.15), (.52, 1.15), (.52, 2.55), (-.52, 2.55)], [(0, -3.19), (0, -3.14), (.04, -3.12), (.09, -3.16)], 'or', L=9); nappe([[(x, 3.185, z) for x in (-.45, .45)] for z in (1.22, 2.48)], 'miroir', vers=(0, -1, 0))
    tube([(0, 1.4, 2.7), (0, 1.4, 3.42)], .012, 'laiton', 5, L=9); LOIN or [(lisr([(0, 1.4, 2.72), (.17*math.cos(a), 1.4+.17*math.sin(a), 2.62), (.26*math.cos(a), 1.4+.26*math.sin(a), 2.74)], .010, 'or', 5, 3), boule(.26*math.cos(a), 1.4+.26*math.sin(a), 2.80, .035, 'lampe', (1, 1, 1.5), 7, 5), [boule((.10+.07*q)*math.cos(a), 1.4+(.10+.07*q)*math.sin(a), 2.60-.05*(2-q), .018, 'glace', (1, 1, 1.4), 5, 4) for q in range(3)]) for a in np.arange(8)*pi/4]; LAMPES[G.cur] = [(0, 1.0, 2.6), (0, 2.2, 2.5)]
    G.objet(N('b_disque')); boite('carreau2', 'marbren', 'marbren')   # le disquaire : les bacs de vinyles et de compacts, les pochettes au mur, les bornes d'écoute, le néon
    for s in S2:
        for j, z in enumerate(np.arange(1.25, 2.9, .36)): [nappe([[(s*(w-.02), y+a, z+b) for a in (-.155, .155)] for b in (0, .31)], f'l{(i*3+j*2+(s > 0)*4) % 10}', vers=(-s, 0, 0), L=9) for i, y in enumerate(np.arange(.55, 3.0, .36))]; LOIN or [boule(s*(w-.03), y, z+.17, .07, f'l{(i*7+j+3) % 10}', (.08, 1, 1), 9, 5) for i, y in enumerate(np.arange(.55, 3.0, .36))]
    for x in (-.52, .52):
        for y0 in (.75, 1.95):
            bx(x-.36, x+.36, y0, y0+.95, .1, .72, 'rouge', .02); bx(x-.38, x+.38, y0-.02, y0+.97, .72, .92, 'noir', .01)
            for r in range(3): n = F3(17, 9, 1); [G.add([(x-.33+.23*r+a, y0+.05+i*.86/n+b, .80+c) for a, b, c in ((0, 0, 0), (.20, 0, 0), (.20, .05, .24), (0, .05, .24))], [np.array([[0, 1, 2, 3]])], f'l{int(R_.integers(10))}', L=9) for i in range(n)]
    bx(-.55, .55, 3.0, 3.16, 1.2, 2.0, 'noir', .02); [(bx(x-.13, x+.13, 2.94, 3.02, 1.42, 1.80, 'gris', .02), lathe_y(x, 2.95, 1.61, .09), LOIN or lisr([(x-.10, 2.92, 1.35), (x-.12, 2.86, 1.18), (x, 2.84, 1.10), (x+.12, 2.86, 1.18), (x+.10, 2.92, 1.35)], .012, 'noir', 5, 3)) for x in (-.32, .32)]
    for z, m in ((2.55, 'gera'), (2.68, 'jaune'), (2.42, 'l1')): tube([(x, 3.12, z+.10*math.sin(x*4)) for x in np.linspace(-w+.05, w-.05, F_(17, 5))], .022, 'lampe' if m == 'jaune' else m, F_(6, 4), L=9)
    if not LOIN: [(lathe_y(x, .42, .62+.0*i, .16, 'pneu'), bx(x-.17, x+.17, .46, .47, .45, .79, f'l{i*2}', .002, L=9)) for i, x in enumerate((-.68, -.23, .23, .68))]
    bx(-w, w, .28, .62, .1, .42, 'noir', .01); LAMPES[G.cur] = [(0, 1.2, 2.9), (0, 2.5, 2.6)]
    for k in (0, 1):   # le salon de l'automobile : la voiture sur son plateau tournant (l'avant, puis l'arrière : deux travées)
        G.objet(N('b_auto'+('2' if k else ''))); boite('marbre', 'gris', 'blanc'); lathe(0, 1.6, .1, [(1.04, 0), (1.04, .42), (1.02, .45), (0, .45)], 'chrome', F3(40, 24, 12), L=9)
        with G.at(0, 2.62, .55, rz=pi/2 if k == 0 else -pi/2): voiture(k)
        [bx(x-.02, x+.02, 3.1, 3.18, .1, 3.3, 'chrome', .005) for x in (-w+.1, w-.1)]; bx(-w+.25, w-.25, 3.12, 3.17, 2.2, 3.0, 'auto2' if k else 'jaune', .01); LOIN or [bx(-.5, .5-.2*i, 3.10, 3.12, 2.8-.16*i, 2.86-.16*i, 'blanc', .002, L=9) for i in range(4)]
        [bx(x-.05, x+.05, .3, 3.0, 3.37, 3.41, 'lampe', .005) for x in (-.5, .5)]; LAMPES[G.cur] = [(0, .8, 3.0), (0, 2.4, 3.0)]
    G.objet(N('b_mode')); boite('marbre', 'creme')   # la mode : trois mannequins, le paravent laqué, les portants
    [mannequin(x, y, .30, a, m, r) for x, y, a, m, r in ((-.55, .62, .25, 'soie', 1), (0, .85, 0, 'soie3', 1), (.56, .62, -.3, 'gris', 0))]; bx(-w, w, .15, 1.15, .1, .30, 'marbre', .02)
    for i in range(6): a = -w+.06+i*(2*w-.12)/6; b = a+(2*w-.12)/6; nappe([[(a, 1.55+.14*(i % 2), z), (b, 1.55+.14*((i+1) % 2), z)] for z in (.3, 2.3)], 'soie2' if i % 2 else 'marbren', vers=(0, -1, 0)); LOIN or tube([(a, 1.55+.14*(i % 2), .3), (a, 1.55+.14*(i % 2), 2.33)], .012, 'or', 5, L=9)
    LOIN or [(bx(x-.10, x+.10, .30, .44, .30, .46, m, .02, L=9), lisr([(x-.06, .37, .46), (x-.04, .37, .56), (x+.04, .37, .56), (x+.06, .37, .46)], .008, 'or', 5, 3)) for x, m in ((-.28, 'soie3'), (.28, 'chenef'))]
    globe(-.45, .8, 3.0, .08); globe(.45, .8, 3.0, .08)
def lathe_y(x, y, z, r, m='noir'):
    with G.at(x, y, z, rx=pi/2): lathe(0, 0, 0, [(r, -.01), (r, .02), (r*.86, .03), (r*.35, .026), (r*.32, .034), (0, .034)], m, F3(20, 12, 7), L=9)
def voiture(k):   # une berline ronde des années 90, de profil ; k=0 : l'avant à droite de la travée… (l'origine au milieu de la voiture)
    s = -1 if k == 0 else 1; L_ = np.linspace(0, 1.98, F3(30, 16, 8)); H_ = lambda x: float(np.interp(x, [0, .55, .95, 1.25, 1.75, 1.95, 1.98], [1.36, 1.34, 1.08, .86, .74, .55, .36] if k == 0 else [1.36, 1.33, 1.16, 1.0, .92, .62, .36])); W_ = lambda x: .80-.20*max(0, x-1.3)**2; m = 'auto'
    A_ = np.linspace(0, pi, F3(17, 11, 6)); nappe([[(s*x, W_(x)*(abs(math.cos(a))**.55)*(1 if math.cos(a) < 0 else -1)*(1-.16*max(0, math.sin(a)-.55)*min(1, max(0, 1.2-x)*2)), .24+(H_(x)-.24)*(math.sin(a)**.62 if a not in (0, pi) else 0)) for a in A_] for x in L_], m, vers=(0, 0, 1), L=9)
    nappe([[(s*1.98, W_(1.98)*q, z) for q in (-1, 1)] for z in (.24, .40)], m, vers=(s, 0, 0), L=9)
    V_ = [(.06, .92), (.92, .92), (.55, 1.27), (.06, 1.29)] if k == 0 else [(.06, .92), (1.02, .92), (.62, 1.25), (.06, 1.29)]
    for q in S2: G.add([(s*x, q*(W_(x)*(1-.12*(z-.9)*2)+.006), z) for x, z in V_], [np.arange(4)[None] if q*s < 0 else np.arange(4)[::-1][None]], 'noir', L=9)
    c = [(1.0, 1.06, .62), (1.0, 1.06, -.62), (.60, 1.325, -.52), (.60, 1.325, .52)] if k == 0 else [(.98, 1.17, .60), (.98, 1.17, -.60), (.62, 1.34, -.50), (.62, 1.34, .50)]; G.add([(s*x, y, z+.012) for x, z, y in c], [np.arange(4)[None]], 'glace', L=9)
    for q in S2:
        with G.at(s*1.30, q*.74, .30, rx=pi/2): lathe(0, 0, -.09, [(.30, 0), (.31, .03), (.31, .15), (.30, .18), (.19, .185), (.18, .16), (.06, .17), (0, .18)][::1], 'pneu', F3(24, 14, 8), L=9); LOIN or [lathe(0, 0, d, [(.185, 0), (.17, .012), (.05, .018), (0, .018)], 'chrome', 14, L=9) for d in (.092,)]
        boule(s*1.88, q*.50, .60 if k == 0 else .72, .10, 'phare' if k == 0 else 'rouge', (.5, 1.3, .7), F_(9, 5), F_(6, 3))
    LOIN or [bx(*sorted((s*1.93, s*2.0)), -.36, .36, z, z+.018, 'noir', .003, L=9) for z in (.49, .525, .56)]; bx(*sorted((s*1.86, s*2.03)), -.70, .70, .34, .46, 'gris', .04); LOIN or bx(*sorted((s*1.95, s*2.04)), -.24, .24, .37, .45, 'jaune' if k else 'blanc', .004, L=9)
def marquise():   # la marquise du cinéma : la rive à ampoules, le bandeau lumineux où l'on compose les titres, le dessous éclairé (une travée ; se place au-dessus de la devanture)
    G.objet(N('m_marq')); bx(-P/2, P/2, -2.2, .05, 3.55, 4.15, 'marbren', .03); bx(-P/2, P/2, -2.27, -2.17, 3.50, 3.58, 'laiton', .02); bx(-P/2, P/2, -2.27, -2.17, 4.12, 4.20, 'laiton', .02); LOIN or [bx(-P/2+.02, P/2-.02, -2.24, -2.215, z-.006, z+.006, 'gris', .002, L=9) for z in (3.72, 3.98)]
    G.objet(N('lum_marq')); bx(-P/2+.03, P/2-.03, -2.215, -2.195, 3.62, 4.08, 'phare', .004); n = F3(13, 13, 5); [boule(-P/2+(i+.5)*P/n, -2.28, z, .034, 'lampe', nu=F_(7, 5), nv=F_(5, 3)) for i in range(n) for z in (3.54, 4.16)]; [boule(x, y, 3.545, .045, 'lampe', (1, 1, .6), F_(7, 5), F_(4, 3)) for x in np.linspace(-P/2+.22, P/2-.22, F3(6, 5, 3)) for y in np.linspace(-1.95, -.25, F3(5, 4, 2))]
    for s in S2:
        G.objet(N('m_marqg' if s < 0 else 'm_marqd')); x = s*P/2; bx(*sorted((x, x+s*.10)), -2.27, .05, 3.50, 4.20, 'marbren', .02); bx(*sorted((x, x+s*.13)), -2.30, .05, 3.50, 3.57, 'laiton', .02); bx(*sorted((x, x+s*.13)), -2.30, .05, 4.13, 4.20, 'laiton', .02)
def lanterne(x, y, z, r, h, lum=False, m='candela', d='candor'):   # la lanterne ronde de Hittorff : la cage à montants, le globe, la couronne
    if lum: lathe(x, y, z+.02, [(r*.60, 0), (r*.96, h*.42), (r*.90, h*.62), (0, h*.64)], 'lampe', F3(16, 10, 6), L=9); return
    lathe(x, y, z-h*.12, [(.03, 0), (r*.5, h*.05), (r*.66, h*.12), (r*.58, h*.14)], d, F3(14, 9, 6), L=9); LOIN or [tube([(x+r*.63*math.cos(a), y+r*.63*math.sin(a), z), (x+r*1.0*math.cos(a), y+r*1.0*math.sin(a), z+h*.42), (x+r*.93*math.cos(a), y+r*.93*math.sin(a), z+h*.64)], .010, m, 4, L=9) for a in np.arange(8)*pi/4]
    lathe(x, y, z+h*.62, [(r*1.05, 0), (r*1.08, h*.04), (r*.80, h*.12), (r*.62, h*.24), (r*.30, h*.30), (r*.24, h*.36), (r*.10, h*.40), (r*.13, h*.45), (0, h*.50)], m, F3(16, 10, 6), L=9); LOIN or [boule(x+r*1.02*math.cos(a), y+r*1.02*math.sin(a), z+h*.71, r*.13, d, (1, 1, 1.6), 5, 4) for a in np.arange(8)*pi/4+.39]
def cannele(x, y, z0, z1, r0, r1, m, n=12):   # un fût cannelé
    if LOIN or MOB: lathe(x, y, z0, [(r0, 0), (r1, z1-z0)], m, 8 if LOIN else 12, L=9); return
    A_ = np.linspace(0, 2*pi, n*4+1); nappe([[(x+(r0+(r1-r0)*t)*(1-.10*abs(math.sin(a*n/2))**.6)*math.cos(a), y+(r0+(r1-r0)*t)*(1-.10*abs(math.sin(a*n/2))**.6)*math.sin(a), z0+(z1-z0)*t) for a in A_] for t in (0, .5, 1)], m, vers=(0, 0, .0001) if False else None, L=9) if False else [nappe([[(x+(r0+(r1-r0)*t)*(1-.10*abs(math.sin(a*n/2))**.6)*math.cos(a), y+(r0+(r1-r0)*t)*(1-.10*abs(math.sin(a*n/2))**.6)*math.sin(a), z0+(z1-z0)*t) for a in A_[q*n:(q+1)*n+1]] for t in (0, 1)], m, vers=(math.cos(A_[q*n+n//2]), math.sin(A_[q*n+n//2]), 0), L=9) for q in range(4)]
def feuilles_(x, y, z, r, h, n, m):   # une couronne de feuilles autour d'un fût
    if LOIN: return
    for a in np.arange(n)*2*pi/n:
        c, s = math.cos(a), math.sin(a); lisr([(x+r*c, y+r*s, z), (x+r*1.25*c, y+r*1.25*s, z+h*.6), (x+r*1.65*c, y+r*1.65*s, z+h)], [h*.10, h*.16, h*.04], m, F_(5, 4), 2)
def candelabres():
    # le candélabre des Champs-Élysées (Hittorff) : le socle, le fût cannelé ceint de feuilles, la lanterne ronde
    G.objet(N('m_hitt')); lathe(0, 0, 0, [(.36, 0), (.36, .10), (.30, .16), (.28, .52), (.33, .58), (.33, .64), (.22, .70), (.20, .92), (.25, .98), (.17, 1.06)], 'candela', F3(20, 12, 7), L=9); cannele(0, 0, 1.06, 3.45, .115, .075, 'candela'); feuilles_(0, 0, 1.02, .12, .34, 8, 'candor'); lathe(0, 0, 2.05, [(.105, 0), (.125, .03), (.125, .07), (.10, .10)], 'candor', F3(14, 9, 5), L=9); feuilles_(0, 0, 3.22, .078, .24, 8, 'candor'); lathe(0, 0, 3.42, [(.08, 0), (.13, .05), (.13, .09), (.05, .14), (.06, .30)], 'candela', F3(14, 9, 6), L=9); LOIN or [tube([(s*.08, 0, 3.36), (s*.42, 0, 3.36)], .018, 'candela', 6, L=9) for s in S2]; LOIN or [boule(s*.44, 0, 3.36, .035, 'candor', nu=7, nv=5) for s in S2]; LOIN or [palmette(.30*math.cos(a), .30*math.sin(a), .24, .22, 'candor', rz=a+pi/2) for a in np.arange(4)*pi/2]; lanterne(0, 0, 3.74, .27, .86)
    G.objet(N('lum_hitt')); lanterne(0, 0, 3.74, .27, .86, True)
    # la colonne rostrale de la Concorde : le socle de bronze, la colonne cannelée, la proue de navire, les deux lanternes, la boule
    G.objet(N('m_rostre')); [tour(RECT(.52, .52), [(.10, 0), (.10, .16), (.02, .24), (0, .28), (0, 1.02), (.05, 1.06), (.12, 1.16), (.12, 1.24), (-.08, 1.30)], 'candela', L=9)]; G.add([(x, y, 1.30) for x, y in RECT(.45, .45)], [np.arange(4)[None]], 'candela', L=9)
    for q in range(4):
        with G.at(0, 0, 0, rz=q*pi/2): profil([(-.36, .38), (.36, .38), (.36, .92), (-.36, .92)], [(0, .52), (0, .55), (.04, .55), (.07, .52)], 'candor', L=9); LOIN or [volute(s*.13, -.54, .64, .11, s, 'candor', .06, 'xz') for s in S2]; LOIN or acanthe(0, -.53, .44, .40, .26, 'candor')
    lathe(0, 0, 1.28, [(.40, 0), (.42, .06), (.34, .12), (.36, .18), (.29, .24)], 'candor', F3(24, 14, 8), L=9); cannele(0, 0, 1.52, 5.9, .285, .235, 'candela', 16); feuilles_(0, 0, 1.52, .29, .55, 12, 'candor'); feuilles_(0, 0, 5.80, .24, .42, 10, 'candor'); lathe(0, 0, 5.9, [(.25, 0), (.27, .08), (.26, .36), (.42, .46), (.42, .56), (.30, .60), (.30, .80), (.36, .84), (.10, .92), (.14, 1.05), (.20, 1.18), (.14, 1.32), (0, 1.40)], 'candela', F3(24, 14, 8), L=9); LOIN or lathe(0, 0, 3.05, [(.275, 0), (.30, .03), (.30, .09), (.268, .12)], 'candor', 20, L=9)
    for s in S2:   # la proue (la nef de Paris) et le bras de la lanterne
        with G.at(0, 0, 3.75, rz=pi/2*(1-s)):
            U = np.linspace(0, 1, F3(9, 6, 3)); [nappe([[(.20+.62*u, q*(.17*(1-u)**.6)*(1-.35*v)+q*.004, .30-.42*v*(1-.45*u)+.16*u*u) for u in U] for v in np.linspace(0, 1, F3(6, 4, 2))], 'candor', vers=(0, q, 0), L=9) for q in S2]; LOIN or [lisr([(.16, q*.19, .26-.10*i), (.5, q*(.13-.02*i), .27-.08*i), (.80, q*.02, .42-.07*i)], .014, 'candela', 5, 3) for q in S2 for i in range(3)]; lisr([(.72, 0, .34), (.88, 0, .52), (.80, 0, .70), (.70, 0, .62)], [.05, .04, .03, .012], 'candor', F_(6, 4), F_(4, 1))
        lisr([(s*.24, 0, 5.05), (s*.55, 0, 4.92), (s*.86, 0, 5.02), (s*.92, 0, 5.22)], [.045, .035, .035, .045], 'candela', F_(7, 4), F_(5, 1)); LOIN or volute(s*.45, 0, 5.12, .12, s, 'candor', .05, 'xz'); lanterne(s*.92, 0, 5.30, .24, .78)
    G.objet(N('lum_rostre')); [lanterne(s*.92, 0, 5.30, .24, .78, True) for s in S2]
def metro_pierre():   # l'entrée de pierre des Champs (Cassien-Bernard) : la balustrade à balustres, les dés moulurés ; le candélabre Dervaux à globe ; même emprise que l'ancienne (x ±1,35, y -1,5 … 2,4)
    G.objet(N('m_metroc')); X, Y0, Y1 = 1.52, -1.35, 2.52
    def bal(ax, ay, bx_, by):
        l = math.hypot(bx_-ax, by-ay); a = math.atan2(by-ay, bx_-ax)
        with G.at(ax, ay, 0, rz=a):
            bx(0, l, -.15, .15, 0, .20, 'pmet', .015, L=.8); bx(0, l, -.12, .12, .20, .27, 'pmets', .025, L=.8); bx(0, l, -.15, .15, .84, .90, 'pmets', .02, L=.8); bx(0, l, -.18, .18, .90, 1.02, 'pmets', .035, L=.8); n = max(1, round(l/.23)); LOIN and bx(0, l, -.05, .05, .27, .84, 'pmet', 0)
            LOIN or [lathe((i+.5)*l/n, 0, .27, [(.07, 0), (.07, .04), (.045, .07), (.078, .17), (.080, .23), (.040, .36), (.036, .42), (.055, .46), (.055, .49), (.07, .50), (.07, .57)], 'pmets', F_(12, 7), L=9) for i in range(n)]
    def de(x, y, h=1.10, r=.24): bx(x-r, x+r, y-r, y+r, 0, .26, 'pmet', .02, L=.8); bx(x-r+.03, x+r-.03, y-r+.03, y+r-.03, .26, h-.18, 'pmets', .012, L=.8); bx(x-r-.02, x+r+.02, y-r-.02, y+r+.02, h-.18, h-.10, 'pmets', .03, L=.8); bx(x-r-.05, x+r+.05, y-r-.05, y+r+.05, h-.10, h, 'pmets', .03, L=.8)
    for s in S2: de(s*X, Y0); de(s*X, .6); de(s*X, Y1); bal(s*X, Y0+.24, s*X, .36); bal(s*X, .84, s*X, Y1-.24); LOIN or [profil([(s*X-.13, .36), (s*X+.13, .36), (s*X+.13, .80), (s*X-.13, .80)], [(0, -Y0+.21), (0, -Y0+.235), (.03, -Y0+.235), (.045, -Y0+.21)], 'pmets', L=9)]
    bal(-X+.24, Y1, X-.24, Y1); LOIN or [bx(s*1.30-.02, s*1.30+.02, Y0, Y1, .80, .84, 'laiton', .012, L=9) for s in S2]
    x, y = -X, Y1; lathe(x, y, 1.10, [(.17, 0), (.17, .06), (.10, .12), (.075, .22), (.065, 1.2), (.085, 1.24), (.060, 1.30), (.055, 2.15), (.09, 2.22), (.04, 2.30), (.12, 2.42)], 'fontn', F3(14, 9, 6), L=9); bx(x-.62, x+.62, y-.035, y+.035, 2.62, 2.98, 'fontn', .02, L=9); lathe(x, y, 3.70, [(.10, 0), (.10, .05), (.03, .08), (.02, .16), (0, .18)], 'fontn', F_(10, 6), L=9)
    G.objet(N('lum_metroc')); boule(x, y, 3.54, .19, 'lampe', nu=F3(16, 10, 7), nv=F3(10, 7, 4)); [bx(x-.58, x+.58, y+q*.036-.003, y+q*.036+.003, 2.66, 2.94, 'phare', .001, L=9) for q in S2]
def grille():   # la grille de fonte au pied des arbres
    G.objet(N('m_grille')); n = F3(32, 20, 8)
    if LOIN: lathe(0, 0, 0, [(.95, 0), (.95, .02), (.32, .02)], 'fontn', 10, L=9); return
    lathe(0, 0, 0, [(.98, 0), (.98, .022), (.90, .022), (.90, .004)], 'fontn', 32, L=9); lathe(0, 0, 0, [(.38, .004), (.38, .022), (.32, .022), (.32, 0)], 'fontn', 24, L=9); lathe(0, 0, 0, [(.66, .004), (.66, .022), (.62, .022), (.62, .004)], 'fontn', 28, L=9); [bx_a(a) for a in np.arange(n)*2*pi/n]
def bx_a(a):
    with G.at(0, 0, 0, rz=a): bx(.36, .92, -.014, .014, .002, .020, 'fontn', .002, L=9)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; interieurs(); marquise(); candelabres(); metro_pierre(); grille()
tout(False); tout(True)
if __name__ == '__main__': finition('champs', vu=('lum_hitt', 'lum_rostre', 'lum_metroc', 'lum_marq'), sols=dict(m_marq=None, m_marqg=None, m_marqd=None, **{k: None for k in ('b_cine', 'b_parfum', 'b_disque', 'b_auto', 'b_auto2', 'b_mode')}), r_l=.07, rebond=1)

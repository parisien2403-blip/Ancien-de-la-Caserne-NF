# La DeLorean qu'on conduit et qui vole : la caisse de delorean.py, le nez plus droit, et tout le reste refait d'après les vues données —
#   les deux grandes tuyères, le petit réacteur blanc, l'arceau d'argent, les gaines rouges, et l'habitacle complet (les trois dates, le clavier, le convecteur, le pupitre du plafond)
#   python dmc.py <dossier> [échantillons] [leger|compte|apercu]     Repère : +x vers l'avant, +y à gauche, z en haut, 0 au sol
import os; _J = os.path.dirname(os.path.abspath(__file__)); _D = open(_J+'/delorean.py').read(); _D = _D[:_D.index("\ntout(False); tout(True)")]
def _r(a, b, n=1):
    global _D
    assert _D.count(a) >= 1 and (n is None or _D.count(a) == n), (a, _D.count(a)); _D = _D.replace(a, b)
_r("(.895, .905, .895, .880, .860, .815, .745, .675, .615)", "(.895, .905, .895, .880, .860, .818, .760, .706, .660)")
_r("nz(((0, .592), (.006, .580), (-.012, .566)), 'di', .845); nz(((-.030, .566), (-.034, .455))", "nz(((0, .636), (.006, .622), (-.012, .606)), 'di', .845); nz(((-.030, .606), (-.034, .455))")
_r("s*(y0+a*u), .511+b*v)", "s*(y0+a*u), .529+b*v)"); _r(".462, .560, 'dn', .003); tour_([(X0+.008, s*(y0+a*.089), .511+b*.043)", ".462, .598, 'dn', .003); tour_([(X0+.008, s*(y0+a*.089), .529+b*.058)")
_r("for z in (.47, .555)], 'dn'", "for z in (.47, .595)], 'dn'"); _r("np.linspace(.466, .552, F_(8, 5))", "np.linspace(.468, .592, F_(11, 6))"); _r(".513+(b-.5)*.034), (fx(0)-.004, -(-.052+i*.040+u*.026), .513+(v-.5)*.034)", ".530+(b-.5)*.034), (fx(0)-.004, -(-.052+i*.040+u*.026), .530+(v-.5)*.034)")
_r("s*(y0+u*.085), .511+v*.039)", "s*(y0+u*.085), .529+v*.054)")
_a = _D.index("    LOIN or [cable(P, r, m) for P, r, m in (([(fx(.8)+.06, .70"); _b = _D.index("    # l'arrière : le petit coffre"); _D = _D[:_a]+"    tour_avant(fx)\n"+_D[_b:]
_a = _D.index("    LOIN or cable([(-2.13, -.80, .37)"); _b = _D.index("nappe([[(x, y, .20) for y in (-.72, .72)]", _a); _D = _D[:_a]+"    "+_D[_b:]
_a = _D.index("        X = np.linspace(-1.90, PORT[1], F3(18, 11, 7)); m_ ="); _b = _D.index("        joint([(PORT[1]-.004"); _D = _D[:_a]+"        custode(s)\n"+_D[_b:]
_a = _D.index("    # l'habitacle : le plancher"); _b = _D.index("def ecrit_(mot"); _HAB = _D[_a:_b]; _D = _D[:_a]+"    machine()\n    cabine()\n"+_D[_b:]
_HAB = '\n'.join(l for l in _HAB.split('\n') if not any(l.strip().startswith(q) for q in ("nappe([[(x+.03*(1-abs(y))", "if not LOIN: [rond(.602", "with G.at(.53, .43", "lisr([(.36, .0, .54)", "# les boîtiers des dates", "boite(.62, .73, -.155", "machine()"))).replace("(x, y, .262) for y", "(x, y, .262) for y").replace("s*.43; S_", "s*.42; S_")
_a = _D.index("        # les conduites qui passent sur la porte"); _b = _D.index("def roue(nom"); _D = _D[:_a]+"        porte_dedans(s, x0, x1)\n"+_D[_b:]
_a = _D.index("    G.objet(N('dl_dates'))"); _b = _D.index("def vitres()"); _D = _D[:_a]+"    voyants()\n"+_D[_b:]
_D = _D.replace("'dcuir', '#232326'", "'dcuir', '#3a3c40'").replace("'dcui2', '#35363a'", "'dcui2', '#4d4f54'")
exec(_D); import textwrap; _HAB = textwrap.dedent(_HAB); _LET['S'] = ((1, .85, .75, 1), (.75, 1, .2, 1), (.2, 1, 0, .8), (0, .8, .2, .55), (.2, .55, .8, .45), (.8, .45, 1, .2), (1, .2, .8, 0), (.8, 0, .25, 0), (.25, 0, 0, .15))
for n, c, r, m in (('dsv', '#ccd0d4', .30, .85), ('dkm', '#5d6064', .40, .5), ('dgr', '#6d8a5c', .35, .1), ('dbg', '#8ba2b6', .45, .1), ('drg', '#a8361f', .5, 0), ('cno', '#17181a', .55, 0), ('cbl', '#ebe8de', .4, 0), ('cam', '#ffc27a', .3, 0), ('ctr', '#b9c6c9', .1, .2), ('ctx', '#8a8d92', .6, .1), ('lbl', '#3f7dff', .3, 0), ('lbc', '#cfe6ff', .3, 0), ('lve', '#28e06a', .3, 0), ('lro', '#ff2a20', .3, 0), ('lam', '#ffb23a', .3, 0)): mat(n, c, rough=r, metal=m)
F0_ = lambda s: (lambda x, z, e=.014: (x, s*(FL(x, z)+e), z))
def collier(P, r, m='cno', l=.012):   # un collier autour d'un tuyau, au milieu d'un tronçon (A, B)
    A, B = A_(P[0], float), A_(P[1], float); d = (B-A)/np.linalg.norm(B-A); c = (A+B)/2; cyl(c-d*l, c+d*l, r, m, F3(10, 7, 4), False)
def gaine_(P, r, m, cols=True):   # une gaine souple, ses colliers noirs
    cable(P, r, m, 8)
    if cols and not LOIN:
        Q = courbe(P, 6); n = len(Q); [collier((Q[i], Q[i+1]), r*1.45, 'cno', .007) for i in range(3, n-2, max(4, n//9))]
def gaufre(P, r, m, k=6):   # une gaine annelée brillante
    Q = courbe(P, F3(k*4, k*2, 4)); Q = A_(Q); q = np.arange(len(Q)); tube(Q, r+r*.16*(q % 2), m, F3(14, 9, 5), L=9)
def bossage(x, y, z, rx, m='dc', r=.007): boule(x, y, z, r, m, (1, 1, 1), 6, 4)
# ------------------------------------------------------------------ dehors
def custode(s):   # le montant arrière, ouvert sur la mécanique
    m_ = lambda x, t, e=0: (x, s*(YG+(YR(x)-YG)*t+e), ZT(x)+.012+(ZL(x)-ZT(x)-.012)*t+e*.5); P = lambda xs, ts, m='di', e=0: nappe([[m_(x, t, e) for x in xs] for t in ts], m, vers=(0, s, .5), L=.25)
    X = np.linspace(-1.90, PORT[1], F3(18, 11, 7)); P(X, (0, .07, .13)); P(X, (.87, .94, 1)); P(np.linspace(-1.90, -1.40, 6), np.linspace(.13, .87, 4)); P(np.linspace(-.52, PORT[1], 3), np.linspace(.13, .87, 4))
    C = [(-.52, .13), (-.52, .87), (-1.0, .87), (-1.40, .87), (-1.40, .13), (-1.0, .13), (-.52, .13)]; lisr([m_(*c, .003) for c in C], .008, 'dn', F3(6, 5, 4), 1)
    nappe([[(x, s*y, z) for x in (-1.45, -.95, -.46)] for y, z in ((.785, .885), (.50, .885), (.50, 1.05))], 'dcad', vers=(0, s, 1), L=.2, double=True)
    if s > 0:   # à gauche : trois condensateurs rouges, leurs tubes, les ailettes
        for i in range(3):
            x = -.63-i*.105; y = .655; cyl((x, y, .925), (x, y, 1.0), .032, 'dred' if 'dred' in MAT else 'dr', F3(16, 10, 6)); cyl((x, y, 1.0), (x, y, 1.022), .021, 'cno', F3(12, 8, 5)); cyl((x, y, .905), (x, y, .925), .024, 'dc', F3(12, 8, 5)); LOIN or lisr([(x-.030, y+.030, .93), (x-.028, y+.055, .905), (x+.028, y+.055, .905), (x+.030, y+.030, .93)], .008, 'ctr', 6, 4)
        for i in range(F3(8, 5, 0)): x = -.95-i*.05; boite(x-.008, x+.008, .60, .725-i*.004, .89, .965-i*.006, 'dsv', .002)
        cyl((-.93, .69, .925), (-1.36, .69, .905), .014, 'dsv')
    else:   # à droite : les deux bouteilles vertes, leur nez d'argent
        for y, z, a, b in ((.665, .925, -.66, -1.06), (.625, .985, -.60, -.96)):
            cyl((a, -y, z), (b, -y, z-.01), .033, 'dgr', F3(18, 11, 6)); cyl((b, -y, z-.01), (b-.10, -y, z-.015), .027, 'dsv', F3(16, 10, 6)); cyl((b-.10, -y, z-.015), (b-.16, -y, z-.018), .016, 'cno'); LOIN or [collier(((q-.012, -y, z-.003), (q+.012, -y, z-.003)), .036, 'cno', .006) for q in (a-.09, a-.30)]
        LOIN or [boite(-1.32, -1.22, -.72, -.62, .89, .95, 'dsv', .006), cyl((-.60, -.66, 1.0), (-.60, -.66, 1.04), .020, 'dr'), lisr([(-1.02, -.70, .97), (-1.10, -.70, 1.0), (-1.25, -.69, .97), (-1.36, -.66, .94)], .007, 'do', 5, 4)]
def tour_avant(fx):   # la ceinture de tubes autour du pare-chocs, ses brides, les deux boîtiers bleu-gris
    for z, r in ((.462, .011), (.352, .011)):
        P = [(fx(y)+.060, y*.90, z) for y in np.linspace(-.98, .98, F3(15, 9, 5))]; P = [(1.86, -.905, z), *P, (1.86, .905, z)]; cable(P, r, 'dsv', 3)
    for y in (-.62, -.31, 0, .31, .62): LOIN or boite(fx(y/.9)+.045, fx(y/.9)+.078, y-.012, y+.012, .335, .478, 'cno', .003)
    for s in S2:
        boite(1.74, 1.88, s*.875, s*.945, .415, .535, 'dbg', .012); LOIN or [boite(1.765, 1.855, s*.945, s*.952, .435, .515, 'dsv', .002), *[vis(x, s*.954, z, .006) for x in (1.775, 1.845) for z in (.445, .505)]]
def machine():
    zp = lambda x: ZL(x)-.060
    nappe([[(x, y*(YR(x)-.01), zp(x)-.012) for y in np.linspace(-1, 1, 7)] for x in np.linspace(-1.90, -.50, 9)], 'dcad', vers=(0, 0, 1), L=.15); nappe([[(-.50, y*.56, z) for y in (-1, 1)] for z in (zp(-.5)-.012, RZ(-.5, 0))], 'dcad', vers=(-1, 0, 0), L=9)
    for s in S2: nappe([[(x, s*(YR(x)-.004), zp(x)-.012+(ZL(x)-zp(x)+.012)*t) for x in np.linspace(-1.90, -.50, 7)] for t in (0, 1)], 'di', vers=(0, -s, 0), L=.2); lisr([(x, s*YR(x), ZL(x)) for x in (-1.90, -1.2, -.50)], .008, 'di', 6, 2)
    # deux persiennes derrière la vitre ; la lunette
    for i in range(3): x = -.545-i*.075; nappe([[(x+a, y*.535, ZL(x)+b) for y in (-1, 0, 1)] for a, b in ((.036, -.034), (.032, -.008), (-.036, .004), (-.040, -.004), (.026, -.040))], 'dn', L=9, double=True)
    # l'arceau d'argent : deux tubes qui passent sur le toit, descendent sur les flancs, filent au-dessus de la roue et replongent derrière elle
    xa = -.80
    for d in (-.034, .034):
        for s in S2:
            f = F0_(s); e = .030; P = [(xa+d, 0, RZ(xa, 0)+.050), (xa+d, s*.34, RZ(xa, .3)+.044), (xa+d, s*.545, ZL(xa)+.022), (xa+d, s*(YR(xa)+.045), ZL(xa)-.045), (xa+d-.01, s*(YG+.012), .955), f(xa+d-.03, .875, e), f(xa-.10+d*.6, .800-d*.6, e), f(xa-.24, .752-d, e), f(-1.42, .748-d, e), f(-1.62+d*.4, .715-d*.8, e), f(-1.745-d*.6, .60-d*.3, e), f(-1.80-d, .45, e+.03), f(-1.84-d, .30, .062), f(-1.86-d, .235, .055)]
            lisr(P, .021, 'dsv', F3(10, 7, 4), F3(4, 3, 2))
    for s in S2:
        f = F0_(s); B = lambda x, z, a, b, m='cno', e=.052: boite(x-a, x+a, s*(FL(x, z)+.006), s*(FL(x, z)+e), z-b, z+b, m, .004)
        for x, z, a, b in ((-1.02, .750, .012, .062), (-1.36, .748, .012, .062)): B(x, z, a, b)
        LOIN or [boite(xa-.066, xa+.066, s*y-.012, s*y+.012, RZ(xa, abs(y))+.012, RZ(xa, abs(y))+.076, 'cno', .003) for y in (.24, .47)]
        boite(-1.93, -1.77, s*(FL(-1.85, .35)+.004), s*(FL(-1.85, .35)+.075), .345, .375, 'cno', .004); boite(-1.95, -1.75, s*(FL(-1.85, .24)-.02), s*(FL(-1.85, .24)+.080), .200, .238, 'dsv', .006)
        # la gaine rouge : du boîtier avant, par-dessus l'aile, derrière la roue, le long du bas de caisse dans son fourreau, et jusqu'à l'arceau
        gaine_([(1.75, s*.915, .515), f(1.66, .585), f(1.50, .690), f(1.24, .722), f(.98, .690), f(.845, .600), f(.780, .470), f(.700, .330, .016), f(.560, .262, .022), f(.40, .256, .022)], .0125, 'drg'); cable([(1.75, s*.915, .49), f(1.64, .56, .012), f(1.49, .663, .012), f(1.24, .697, .012), f(1.00, .667, .012), f(.868, .585, .012), f(.80, .455, .012), f(.70, .31, .03), f(.5, .252, .04)], .006, 'dsv')
        cyl(f(.42, .256, .024), f(-.46, .256, .024), .019, 'dsv', F3(12, 8, 5)); LOIN or [collier((f(x+.01, .256, .024), f(x-.01, .256, .024)), .024, 'cno', .010) for x in (.36, .0, -.40)]
        gaine_([f(-.44, .256, .024), f(-.56, .270, .020), f(-.655, .355), f(-.715, .50), f(-.765, .64), f(-.83, .735, .020), f(-.92, .752, .03)], .0125, 'drg')
        # derrière la roue, sous le pare-chocs : le boîtier, la gaine
        boite(-2.17, -2.05, s*.50, s*.72, .205, .285, 'dbg', .010); LOIN or [vis(-2.172, s*y, z, .007) for y in (.52, .70) for z in (.222, .268)]
    LOIN or gaine_([(-2.12, -.50, .245), (-2.155, -.30, .262), (-2.16, 0, .235), (-2.155, .30, .262), (-2.12, .50, .245)], .011, 'drg')
    # sur le toit : le boîtier central et son disque, les deux boîtiers bleus
    z = RZ(xa, 0)+.03; boite(xa-.075, xa+.075, -.075, .075, z, z+.075, 'dsv', .010); lathe(xa, 0, z+.074, [(.030, 0), (.030, .020), (.066, .026), (.070, .034), (.066, .044), (0, .046)], 'dsv', F3(26, 16, 9), L=9)
    for s in S2: boite(xa-.055, xa+.055, s*.105, s*.185, z, z+.055, 'dbg', .008); LOIN or [lathe(xa, s*.145, z+.054, [(.026, 0), (.028, .008), (.018, .012), (0, .012)], 'ctr', 14, L=9), *[vis(xa+a, s*(.145+b), z+.056, .005) for a in (-.045, .045) for b in (-.03, .03)]]
    # le réacteur : le plateau octogonal d'alu, la couronne à ailettes, et au milieu le petit appareil blanc
    x0 = -1.50; z0 = ZL(x0)-.030
    with G.at(x0, 0, z0):
        with G.at(0, 0, 0, rz=pi/8): lathe(0, 0, 0, [(.285, -.03), (.285, .020), (.268, .034), (.190, .036)], 'dal', 8, L=9)
        LOIN or [vis(.245*math.cos(a), .245*math.sin(a), .034, .009) for a in np.arange(8)*pi/4]; lathe(0, 0, .034, [(.205, 0), (.208, .014), (.196, .024), (.180, .026)], 'dsv', F3(36, 22, 12), L=9)
        lathe(0, 0, .03, [(.176, 0), (.176, .034), (.120, .050), (.092, .052)], 'cno', F3(36, 22, 12), L=9); n = F3(40, 22, 12)
        for a in np.arange(n)*2*pi/n: lisr([(q*math.cos(a), q*math.sin(a), h) for q, h in ((.182, .040), (.180, .072), (.105, .092))], .0048, 'dkm', 4, 1)
        # l'appareil : le bol noir cannelé, le corps blanc à épaules, le col, le bouchon et sa pastille
        lathe(0, 0, .075, [(.100, 0), (.102, .012), (.094, .020), (.094, .070), (.104, .076), (.104, .088), (.080, .094)], 'cno', F3(32, 20, 11), L=9); LOIN or [lisr([(.0975*math.cos(a), .0975*math.sin(a), .098), (.0975*math.cos(a), .0975*math.sin(a), .144)], .0052, 'cno', 4, 1) for a in np.arange(F_(28, 16))*2*pi/F_(28, 16)]
        lathe(0, 0, .160, [(.074, 0), (.080, .006), (.080, .030), (.066, .052), (.064, .060)], 'cbl', F3(30, 18, 10), L=9); boite(-.052, .052, -.052, .052, .215, .345, 'cbl', .022); boite(-.040, .040, -.044, .044, .338, .356, 'cbl', .010)
        for q in (1, -1):
            with G.at(q*.0525, 0, .300, ry=q*pi/2): lathe(0, 0, 0, [(.030, -.004), (.030, .003), (.024, .004), (.023, .0025), (0, .0025)], 'cno', F3(20, 12, 7), L=9); LOIN or lathe(0, 0, .0026, [(.015, 0), (.011, .001), (0, .001)], 'dsv', 14, L=9)
        for q in S2: boite(-.018, .018, *((.052, .060) if q > 0 else (-.060, -.052)), .228, .330, 'dr', .003)
        LOIN or [ecrit_('FUSION', lambda u, v, e=0: (-.0535, -u, .245+v), .016, 'cno', .0014), ecrit_('MR', lambda u, v, e=0: (-.0535, -u, .266+v), .014, 'cno', .0013)]
        lisr([(-.10, -.04, .115), (-.128, -.04, .13), (-.128, .04, .13), (-.10, .04, .115)], .008, 'dc', 6, 3)
    for s in S2:
        # les grosses conduites d'argent, leurs raccords bleus ; les petites
        for y0, y1, r in ((.085, .115, .030), (.165, .205, .024)):
            P = [(-1.30, s*y0, z0+.060), (-1.22, s*(y0+.01), z0+.115), (-1.08, s*y1, ZL(-1.08)+.045), (-.93, s*y1, ZL(-.93)+.030)]; lisr(P, r, 'dsv', F3(12, 8, 5), F3(6, 4, 2)); cyl((-1.10, s*y1, ZL(-1.10)+.049), (-1.055, s*y1, ZL(-1.055)+.043), r*1.32, 'dbl' if y0 < .1 else 'dbg', F3(14, 9, 5)); cyl((-.955, s*y1, ZL(-.955)+.032), (-.925, s*y1, ZL(-.925)+.030), r*1.25, 'cno', F3(14, 9, 5))
        lisr([(-1.36, s*.205, z0+.05), (-1.33, s*.29, z0+.10), (-1.44, s*.36, z0+.11), (-1.60, s*.39, z0+.055)], .030, 'dsv', F3(12, 8, 5), F3(6, 4, 2)); cyl((-1.585, s*.388, z0+.060), (-1.63, s*.392, z0+.042), .041, 'cno', F3(14, 9, 5))
        # entre les conduites et le bord : un coffret noir, un bloc d'alu à ailettes, des fils
        boite(-1.10, -.93, s*.285, s*.50, ZL(-1.0)-.05, ZL(-1.0)+.040, 'dkm', .008); boite(-1.33, -1.15, s*.40, s*.535, ZL(-1.24)-.05, ZL(-1.24)+.035, 'dal', .008)
        if not LOIN:
            [boite(-1.33+i*.03, -1.32+i*.03, s*.405, s*.530, ZL(-1.24)+.035, ZL(-1.24)+.060, 'dal', .001) for i in range(7)]; [boule(-1.075+i*.045, s*(.32+j*.05), ZL(-1.0)+.043, .010, ('dr', 'dja', 'dbc', 'dve')[(i+j) % 4], (1, 1, .8), 7, 4) for i in range(4) for j in range(3)]
            for k, (m, a, b) in enumerate((('drg', .30, .235), ('drg', .34, .255), ('do', .39, .275), ('dja', .43, .285), ('dbl', .47, .30))): cable([(-1.10, s*a, ZL(-1.0)+.01), (-1.17, s*(a+.02), ZL(-1.1)+.055+.008*k), (-1.27, s*(b+.06), ZL(-1.2)+.050+.006*k), (-1.36, s*b, z0+.035)], .0065, m, 5)
            gaine_([(-.93, s*.36, ZL(-.93)-.01), (-.90, s*.45, ZL(-.9)+.035), (-.96, s*.54, ZL(-.96)+.045), (-1.12, s*.57, ZL(-1.12)+.03), (-1.34, s*.575, ZL(-1.34)+.02)], .0105, 'drg')
        # la tuyère : une caisse d'acier sombre qui s'ouvre vers l'arrière, huit cases profondes
        c, w = s*.405, .148; A = ((-1.62, .925), (-1.62, 1.035), (-1.985, 1.205), (-2.135, .895)); V = lambda t, v: ((A[0][0]*(1-v)+A[1][0]*v)*(1-t)+(A[3][0]*(1-v)+A[2][0]*v)*t, (A[0][1]*(1-v)+A[1][1]*v)*(1-t)+(A[3][1]*(1-v)+A[2][1]*v)*t)
        T = np.linspace(0, 1, F3(9, 6, 4)); pt = lambda t, u, v, k=1.: (V(t, .5+(v-.5)*k)[0], c+u*w*k, V(t, .5+(v-.5)*k)[1])
        for q in S2: nappe([[pt(t, q, v) for t in T] for v in (0, .5, 1)], 'dkm', vers=(0, q, 0), L=.2)
        nappe([[pt(t, u, 1) for t in T] for u in (-1, 0, 1)], 'dkm', vers=(.4, 0, 1), L=.2); nappe([[pt(t, u, 0) for t in T] for u in (-1, 0, 1)], 'dkm', vers=(0, 0, -1), L=.2); nappe([[pt(0, u, v) for u in (-1, 1)] for v in (0, 1)], 'dkm', vers=(1, 0, 0), L=9); nappe([[pt(.42, u, v, .97) for u in (-1, 1)] for v in (0, 1)], 'dcad', vers=(-1, 0, 0), L=9)
        for q in S2: nappe([[pt(t, q, v, .955) for t in (.42, 1)] for v in (0, 1)], 'cno', vers=(0, -q, 0), L=9)
        for v in (0, 1): nappe([[pt(t, u, v, .955) for t in (.42, 1)] for u in (-1, 1)], 'cno', vers=(0, 0, 1-2*v), L=9)
        tour_([pt(1, u, v, .985) for u, v in ((-1, 0), (1, 0), (1, 1), (-1, 1))], .010, 'dkm', 6)
        for v in (.25, .5, .75): nappe([[tuple(A_(pt(t, u, v))+(0, 0, d)) for t, d in ((.42, -.004), (1, -.0055), (1.012, 0), (1, .0055), (.42, .004))] for u in (-.96, .96)], 'dkm', L=9, double=True)
        nappe([[tuple(A_(pt(t, 0, v, .97))+(0, d, 0)) for t, d in ((.42, -.004), (1, -.0055), (1.012, 0), (1, .0055), (.42, .004))] for v in (0, 1)], 'dkm', L=9, double=True)
        LOIN or [lisr([pt(t, -1, 0, 1.01), pt(t, -1, 1, 1.01), pt(t, 1, 1, 1.01), pt(t, 1, 0, 1.01)], .0055, 'dkm', 4, 1) for t in (.06, .36, .68)]; LOIN or [bossage(*pt(t, q*1.012, v), 0, 'dsv', .0055) for t in (.12, .30, .42, .62, .74, .94) for v in (.12, .88) for q in S2]
        LOIN or cable([(-1.60, c+s*.06, 1.03), (-1.52, c+s*.09, 1.075), (-1.42, c+s*.08, 1.05), (-1.33, c+s*.06, 1.02)], .010, 'drg')
    # derrière l'appareil : la bobine noire, le tuyau de cuivre, les barres entre les tuyères
    cyl((-1.90, -.205, .955), (-1.90, .205, .955), .040, 'cno', F3(16, 10, 6)); LOIN or [collier(((-1.90, y-.01, .955), (-1.90, y+.01, .955)), .048, 'dkm', .006) for y in np.linspace(-.18, .18, 13)]
    lisr([(-1.86, -.245, 1.02), (-1.88, 0, 1.035), (-1.86, .245, 1.02)], .012, 'dsv', F3(9, 6, 4), 4); LOIN or [cable([(-1.72, y, 1.0), (-1.80, y*1.3, 1.05), (-1.90, y*1.5, 1.0)], .007, m) for y, m in ((-.10, 'dcu'), (-.05, 'drg'), (.05, 'dbl'), (.10, 'dcu'))]
def porte_dedans(s, x0, x1):   # l'accoudoir, le vide-poche, l'ouïe d'aération, le tirant
    f = [(x0+.02, s*.80), (x1-.05, s*.80)]; nappe([[(x, s*y, z) for x in np.linspace(x0+.03, x1-.10, 6)] for y, z in ((.80, .475), (.725, .490), (.715, .525), (.735, .548), (.80, .552))], 'dcuir', vers=(0, -s, .5), L=.25)
    boite(.28, .62, s*.775, s*.800, .600, .668, 'cno', .008); LOIN or [nappe([[(.30+i*.026+a, s*.774, z) for a in (0, .012)] for z in (.606, .662)], 'dcad', L=9, double=True) for i in range(12)]; LOIN or [boite(-.02+i*.055, .02+i*.055, s*.728, s*.75, .546, .556, 'cno', .003) for i in range(3)]
# ------------------------------------------------------------------ dedans
VOL = (.515, .42, .735)   # le moyeu du volant
def faisceau(P, n=6, r=.0042, e=.010, cols=('drg', 'dja', 'dbl', 'cbl', 'dr', 'do', 'dve')):   # une botte de fils serrée par des colliers blancs
    Q = A_(courbe(P, F3(6, 4, 2))); k = np.linspace(0, len(Q)-1, max(3, len(Q)//2)).astype(int); Q = Q[k]
    for i in range(n): a = i*2*pi/n; o = A_([(e*math.cos(a+j*.35), e*math.sin(a+j*.35)*.7, e*math.sin(a+j*.35)*.7) for j in range(len(Q))]); tube(Q+o, r, cols[i % len(cols)], F3(6, 5, 3), L=9)
    LOIN or [collier((Q[j], Q[j+1]), e+r*1.6, 'cbl', .004) for j in range(1, len(Q)-1, 3)]
def cabine():
    G.objet(N('dl_cab')); exec(_HAB, globals())
    # la planche : le dessus grené, le bourrelet, la face, le bas ; la casquette des cadrans
    ys = np.linspace(-1, 1, F3(17, 11, 7)); q = lambda pr, m, a=-.80, b=.80: nappe([[(x, a+(b-a)*(u+1)/2, z) for u in ys] for x, z in pr], m, vers=(-1, 0, .6), L=.2)
    q(((1.00, .862), (.86, .852), (.72, .838), (.665, .822), (.645, .795), (.655, .765), (.690, .752)), 'ctx' if False else 'dcuir'); q(((.690, .752), (.655, .735), (.640, .700), (.650, .650), (.690, .610), (.74, .55), (.78, .42)), 'dcui2', -.80, -.135); q(((.690, .752), (.70, .64), (.76, .50)), 'dcuir', .135, .80)
    LOIN or lisr([(.648, y, .744) for y in (-.79, -.45, -.14)], .004, 'cno', 4, 2)
    y0, y1 = VOL[1]-.225, VOL[1]+.225; S_ = [(y0, .690), (y0+.004, .84), (y0+.03, .876), (y0+.09, .888), ((y0+y1)/2, .892), (y1-.09, .888), (y1-.03, .876), (y1-.004, .84), (y1, .690)]; C = A_([(y, z) for y, z in courbe([(y, z, 0) for y, z in S_], F3(4, 3, 1))[:, :2]])
    nappe([[(x, (y-VOL[1])*k+VOL[1], .69+(z-.69)*k) for y, z in C] for x, k in ((.84, .84), (.72, .97), (.60, 1), (.572, .995), (.566, .97), (.575, .935), (.612, .925))], 'dcuir', vers=(0, 0, 1), L=.2); boite(.604, .64, y0+.01, y1-.01, .695, .878, 'cno', .002)
    boite(.575, .62, y0+.012, y1-.012, .688, .708, 'dcuir', .006); lisr([(.62, VOL[1], .70), (.50, VOL[1], .725)], .032, 'cno', F3(10, 7, 4), 1); [lisr([(.575, VOL[1]+s*.04, .715), (.560, VOL[1]+s*.13, .735), (.553, VOL[1]+s*.175, .742)], .008, 'cno', 6, 2) for s in S2]
    # la grosse gaine brillante : de la portière, par-dessus les cadrans, jusqu'à son manchon
    gaufre([(.60, .775, .48), (.585, .745, .62), (.600, .700, .80), (.650, .640, .905), (.700, .520, .925), (.715, .370, .922)], .027, 'dsv', 7); cyl((.715, .372, .922), (.718, .235, .918), .029, 'dkm', F3(18, 11, 6)); cyl((.718, .235, .918), (.719, .195, .917), .033, 'cno', F3(18, 11, 6)); cyl((.719, .195, .917), (.719, .186, .917), .022, 'dsv', F3(14, 9, 5))
    # la colonne du milieu : les trois boîtiers des dates (leurs écrans sont posés par le jeu), le coffret noir, le boîtier d'alu
    with G.at(.590, 0, .848, ry=.30):
        for i in range(3): boite(0, .12, -.137, .137, -.066*(i+1)+.004, -.066*i, 'dal', .004); LOIN or [vis(-.001, s*.131, -.066*i-j, .0032) for s in S2 for j in (.007, .055)]
    boite(.625, .735, -.080, .085, .848, .905, 'cno', .005); boite(.630, .725, -.055, .070, .905, .920, 'dal', .003); boite(.645, .70, -.140, -.090, .850, .893, 'dal', .004); LOIN or rond(.6445, -.115, .871, -1, [(.013, 0), (.013, .004), (.009, .005), (.008, .001), (0, .001)], 'dc', 14); LOIN or [rond(.6245, y, .876, -1, [(.008, 0), (.008, .006), (0, .007)], 'dc', 10) for y in (-.068, .073)]
    # en dessous : le pavé de touches, les trois molettes
    boite(.52, .70, -.150, .150, .485, .640, 'cno', .010)
    with G.at(.545, 0, .640, ry=.18):
        boite(-.018, .02, .006, .136, -.138, .004, 'dal', .004); LOIN or [vis(-.019, y, z, .003) for y in (.013, .129) for z in (-.131, -.003)]; boite(-.021, -.016, .018, .098, -.126, -.036, 'cno', .002)
        if not LOIN: [(boite(-.028, -.018, .088-j*.024-.019, .088-j*.024, -.042-i*.0205-.0165, -.042-i*.0205, 'cbl', .002), G.at) for i in range(4) for j in range(3)]
        for y, z, r in ((-.075, -.030, .030), (-.108, -.092, .021), (-.045, -.092, .021)): rond(-.006, y, z, -1, [(r, 0), (r, .010), (r*.93, .013), (r*.6, .014), (r*.55, .030), (0, .031)], 'cno', 22); LOIN or [lisr([(-.0185, y+r*1.12*math.cos(a), z+r*1.12*math.sin(a)), (-.0185, y+r*1.28*math.cos(a), z+r*1.28*math.sin(a))], .0012, 'cbl', 3, 1) for a in np.linspace(-.6, pi+.6, 11)]; lisr([(-.038, y, z), (-.030, y+r*.55*.8, z+r*.55*.7)], .0018, 'cbl', 4, 1)
    # la console, le levier et son soufflet, le tableau à diodes, la poignée du temps
    boite(-.50, .56, -.128, .128, .485, .515, 'dcuir', .014); boite(.36, .50, -.095, .095, .512, .522, 'cno', .004); boite(.40, .47, -.075, -.005, .521, .530, 'dal', .003)
    n = F3(24, 14, 8); lathe(.27, 0, .512, [(.062, 0), (.058, .012), (.046, .020), (.050, .030), (.036, .040), (.038, .050), (.022, .062), (.016, .078)], 'dcuir', n, L=9); lisr([(.27, 0, .58), (.262, 0, .655)], .0085, 'dsv', F3(10, 7, 4), 1); boule(.260, 0, .682, .027, 'cno', (1, 1, 1.05), F3(18, 11, 7), F3(12, 8, 5)); LOIN or lathe(.260, 0, .707, [(.012, 0), (.010, .002), (0, .0025)], 'cbl', 12, L=9)
    boite(.09, .16, -.085, -.035, .512, .560, 'dal', .005); lisr([(.125, -.06, .555), (.122, -.06, .625)], .006, 'dc', 7, 1); lisr([(.122, -.090, .630), (.122, -.030, .630)], .010, 'dc', F3(10, 7, 4), 1)
    # du côté du passager : le coffret d'instruments, son cadran, ses fils ; les bottes de fils
    boite(.625, .74, -.655, -.285, .838, .945, 'dal', .006); LOIN or [vis(.624, y, z, .004) for y in (-.645, -.295) for z in (.848, .935)]
    if not LOIN:
        boite(.612, .63, -.385, -.305, .855, .935, 'cno', .004); nappe([[(.6115, y, z) for y in (-.378, -.312)] for z in (.882, .930)], 'cam', vers=(-1, 0, 0), L=9); [lisr([(.6110, -.345-.026*math.cos(a), .885+.030*math.sin(a)), (.6110, -.345-.031*math.cos(a), .885+.036*math.sin(a))], .0008, 'cno', 3, 1) for a in np.linspace(.35, pi-.35, 9)]; lisr([(.6108, -.345, .884), (.6108, -.362, .914)], .0010, 'dr', 3, 1)
        [rond(.624, y, z, -1, [(.013, 0), (.013, .012), (.010, .015), (0, .015)], 'cno', 16) for y, z in ((-.455, .915), (-.455, .868), (-.420, .868))]; cable([(.608, -.455, .915), (.575, -.478, .905), (.575, -.482, .875), (.608, -.455, .868)], .0035, 'dr', 6); cable([(.608, -.420, .868), (.585, -.435, .885), (.608, -.455, .915)], .0030, 'dbl', 5)
        boite(.605, .63, -.632, -.500, .850, .937, 'cno', .005); nappe([[(.6042, y, z) for y in (-.622, -.535)] for z in (.878, .930)], 'cbl', vers=(-1, 0, 0), L=9); [lisr([(.6038, -.622+i*.0145, .879), (.6038, -.622+i*.0145, .929)], .0005, 'dr', 3, 1) for i in range(7)]; [lisr([(.6038, -.621, .885+i*.010), (.6038, -.536, .885+i*.010)], .0005, 'dr', 3, 1) for i in range(5)]; [rond(.605, -.615+i*.022, .863, -1, [(.006, 0), (.006, .008), (0, .009)], 'dsv', 9) for i in range(5)]
    faisceau([(.735, .12, .880), (.70, .165, .876), (.66, .170, .846), (.620, .158, .80), (.600, .156, .70), (.575, .160, .58), (.56, .165, .44)], 6); faisceau([(.70, -.135, .885), (.62, -.160, .868), (.585, -.166, .78), (.575, -.168, .66), (.555, -.170, .52), (.44, -.155, .44), (.20, -.150, .40)], 7, e=.012); faisceau([(.72, -.09, .88), (.71, -.18, .862), (.70, -.24, .866), (.70, -.290, .888)], 5, e=.007); faisceau([(.69, -.655, .89), (.645, -.700, .87), (.620, -.715, .77), (.615, -.712, .66), (.625, -.68, .54), (.68, -.62, .44)], 6)
    faisceau([(.52, .02, .538), (.42, -.10, .545), (.30, -.118, .540), (.10, -.118, .530), (-.30, -.118, .526)], 5, e=.007)
    # le plafond : le pupitre d'alu entre les portes, ses interrupteurs (la lumière est à part), les pare-soleil, le rétroviseur
    zt = lambda x: RZ(x, 0)-.030; nappe([[(x, y, zt(x)+d) for x in np.linspace(-.44, .15, 7)] for y, d in ((-.262, .010), (-.150, .004), (-.135, -.016), (-.050, -.020), (.050, -.020), (.135, -.016), (.150, .004), (.262, .010))], 'dal', vers=(0, 0, -1), L=.2)
    for s in S2:
        LOIN or [boite(-.40+i*.072-.028, -.40+i*.072+.028, s*.074, s*.122, zt(0)-.028, zt(0)-.012, 'cno', .003) for i in range(8)]; LOIN or [vis(x, s*.128, zt(x)-.019, .004) for x in (-.43, -.15, .14)]
        nappe([[(x, s*(.145+u*.375), z-.012*abs(2*u-1)**6) for u in np.linspace(0, 1, 7)] for x, z in ((.146, 1.090), (.156, 1.077), (.192, 1.064), (.204, 1.064), (.206, 1.070), (.17, 1.085))], 'dcui2', vers=(-1, 0, -1), L=.2, double=True)
        lisr([tuple(A_(PB(t, s*.965))+(-.030, -s*.018, -.012)) for t in (0, .33, .66, 1)], (.030, .026, .024, .028), 'dcui2', F3(9, 6, 4), 2)
    boite(.235, .27, -.055, .055, 1.052, 1.082, 'cno', .005); lisr([(.27, 0, 1.055), (.262, 0, 1.030)], .007, 'cno', 6, 1); M_ = [(y, z) for y, z in ((-.112, -.020), (-.108, .018), (-.095, .026), (.095, .026), (.108, .018), (.112, -.020), (.100, -.030), (-.100, -.030), (-.112, -.020))]
    nappe([[(x, y*k, 1.010+z*k) for y, z in M_] for x, k in ((.285, .3), (.280, .85), (.262, 1), (.250, 1), (.247, .95))], 'cno', vers=(1, 0, 0), L=9, double=True); nappe([[(.2475, y*k, 1.010+z*k) for y, z in M_] for k in (.95, .02)], 'dv', vers=(-1, 0, 0), L=9)
    volant()
def volant():   # l'origine au moyeu, l'axe vers le conducteur (-x)
    G.objet(N('dl_volant')); R = .180; a = np.linspace(0, 2*pi, F3(48, 28, 14)); tube([(0, R*math.cos(t), R*math.sin(t)) for t in a], .0155, 'cno', F3(12, 8, 5), L=9)
    LOIN or [collier(((-.0001, R*math.cos(t-.01), R*math.sin(t-.01)), (0, R*math.cos(t+.01), R*math.sin(t+.01))), .0166, 'dcuir', .0015) for t in np.arange(12)*pi/6+.26]
    for t, w0, w1 in ((-.10, .050, .030), (pi+.10, .050, .030), (-pi/2, .046, .030)):
        d = A_((0, math.cos(t), math.sin(t))); p = A_((0, -math.sin(t), math.cos(t))); nappe([[tuple(d*r+p*w*u+A_((x-h*(1-u*u), 0, 0))) for u in (-1, -.8, 0, .8, 1)] for r, w, x, h in ((.035, w0, .012, .016), (.10, (w0+w1)/2, .006, .010), (.172, w1, .0, .010))], 'cno', vers=(-1, 0, 0), L=9, double=True)
    P = [(-.088, .030), (-.080, .046), (.080, .046), (.088, .030), (.060, -.052), (.045, -.064), (-.045, -.064), (-.060, -.052), (-.088, .030)]; nappe([[(x, y*k, z*k-.002) for y, z in P] for x, k in ((.02, .98), (-.012, 1), (-.022, .95), (-.026, .85), (-.027, .02))], 'dcuir', vers=(-1, 0, 0), L=9, double=True)
    if not LOIN:
        for i, L_ in enumerate((((0, 0, 0, 1), (0, 1, .7, 1), (.7, 1, 1, .5), (1, .5, .7, 0), (.7, 0, 0, 0)), ((0, 0, 0, 1), (0, 1, .5, .5), (.5, .5, 1, 1), (1, 1, 1, 0)), ((1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)))):
            for a_, b_, u, v in L_: lisr([(-.0275, .034-i*.024-a_*.017, .012+(b_-.5)*.016), (-.0275, .034-i*.024-u*.017, .012+(v-.5)*.016)], .0016, 'dsv', 4, 1)
        [rond(-.0265, y, .012, -1, [(.0085, 0), (.0085, .003), (.006, .005), (0, .0055)], m, 12) for y, m in ((.058, 'dve'), (-.040-.018, 'dr'))]
def voyants():   # ce qui brille : les interrupteurs du plafond, les diodes, le convecteur dans le rétroviseur
    G.objet(N('dl_voy')); zt = lambda x: RZ(x, 0)-.030
    if LOIN: boule(.60, .10, .84, .004, 'lam', (1, 1, 1), 4, 3); return
    for s in S2:
        for i in range(8): m = ('lro', 'lam', 'lve', 'lbl', 'lro', 'lve', 'lro', 'lbl')[(i*(1 if s > 0 else 3)+(0 if s > 0 else 2)) % 8]; x = -.40+i*.072; boite(x-.021, x+.021, s*.080, s*.116, zt(0)-.035, zt(0)-.026, m, .003)
    with G.at(.545, 0, .640, ry=.18): [boule(-.020, .122-i*.016, -.018, .0042, 'lam' if i in (0, 5) else 'lve' if i % 2 else 'lro', (1, 1, 1), 7, 5) for i in range(6)]; [boule(-.020, .122, -.045-i*.024, .0045, m, (1, 1, 1), 7, 5) for i, m in enumerate(('lro', 'lro', 'lve', 'lam'))]
    [boite(.41+i*.018, .418+i*.018, -.065+j*.018, -.055+j*.018, .529, .534, 'lve' if (i+j) % 3 else 'lro', .001) for i in range(3) for j in range(3)]; boule(.622, -.420, .915, .0085, 'lam', (.7, 1, 1), 10, 7); [boite(.621, .626, y, y+.012, z, z+.012, 'lro', .001) for y in (.020, .040) for z in (.862, .882)]; [boite(.2325, .236, y, y+.012, 1.062, 1.070, 'lro', .001) for y in (-.03, .015)]
    o = A_((.2465, -.004, 1.006))   # le Y du convecteur, reflété
    for b in (pi/4, 3*pi/4, -pi/2): d = A_((0, math.cos(b), math.sin(b))); lisr([tuple(o+d*.004), tuple(o+d*.0195)], .0021, 'lbc', 6, 1)
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; caisse(); [(porte(s), porte(s, True)) for s in S2]; roue('dl_roue_av', RAV, .195); roue('dl_roue_ar', RAR, .235); lumieres(); vitres()
tout(False); tout(True)
_ec = ecrire
def ecrire(f, objs, extra):
    K = A_([(q['metal'], 1-q['rough']) for q in MAT.values()], float)
    for D in objs.values(): D['U'] = K[D['M']]
    _ec(f, objs, extra)
if __name__ == '__main__': finition('dmc', sols={n: None for n in G.objs if 'corps' not in n}, r_l=.04, clair=.16)

# Le boulevard Montmartre, devant le passage : l'entrée du passage Jouffroy (et ce qu'on en voit par l'arc), le Hard Rock Café et sa salle, le kiosque à journaux
#   python boulevard.py <dossier> [échantillons] [leger|compte]     chaque pièce : la façade à y = 0, face à -y, le trottoir à 0
import os; __file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jouffroy.py'); exec(compile(open(__file__).read(), __file__, 'exec'))
def piece(n, f, lampes=None):
    G.objet(N(n))
    if lampes is not None: LAMPES[G.cur] = []
    f()
# ------------------------------------------------------------------ l'entrée du passage
def arche(m, R=1.72, zs=2.45, w=4.5, zt=4.36):   # le mur percé de l'arc
    T = np.linspace(0, pi, F3(25, 15, 9)); [pan(*sorted((s*R, s*w)), 0, zt, -.28, m, .8) for s in S2]; nappe([[(R*math.cos(t), -.28, zs+R*math.sin(t)) for t in T], [(R*math.cos(t), -.28, zt) for t in T]], m, vers=(0, -1, 0), L=9); nappe([[(R*math.cos(t), y, zs+R*math.sin(t)) for t in T] for y in (-.28, .5)], 'cr2', vers=(0, 0, -1), L=9); [flanc(s*R, -.28, .5, 0, zs, 'cr2', -s) for s in S2]
    nappe([[((R+a)*math.cos(t), -.28-e, zs+(R+a)*math.sin(t)) for t in T] for a, e in ((0, 0), (0, .05), (.05, .08), (.10, .06), (.16, .09), (.20, .07), (.20, 0))], 'cr2', vers=(0, -1, 0), L=9); lz(-.17, .17, -.46, -.26, zs+R-.06, zs+R+.40, 'cr2', .02); LOIN or acanthe(0, -.46, zs+R+.02, .34, .26, 'cr2')
def candelabre(x, y):
    lz(x-.24, x+.24, y-.24, y+.24, 0, .16, 'vfn', .02); tour_x(x, y, .16, [(.22, 0), (.22, .10), (.17, .18), (.19, .30), (.15, .72), (.20, .80), (.20, .86), (.10, .95), (.085, 1.5), (.11, 1.54), (.11, 1.60), (.075, 1.66), (.06, 3.2), (.10, 3.26), (.12, 3.32), (.05, 3.40), (.05, 3.55), (.15, 3.66)], 'vfn', F3(18, 11, 7)); LOIN or [lz(x+.155*math.cos(a)-.012, x+.155*math.cos(a)+.012, y+.155*math.sin(a)-.012, y+.155*math.sin(a)+.012, .50, .86, 'fe2', .004) for a in np.arange(8)*pi/4]; LOIN or [acanthe(x+.13*math.sin(a), y-.13*math.cos(a), .98, .30, .12, 'fe2') for a in (0, 1.57, -1.57, 3.14)]
    lisr([(x-.34, y, 3.02), (x, y, 3.06), (x+.34, y, 3.02)], .018, 'vfn', 6, 2); [boule(x+s*.36, y, 3.02, .035, 'vfn', nu=7, nv=5) for s in S2]; z = 3.80
    for q in range(6): a, b = q*pi/3, (q+1)*pi/3; p = lambda r, t: (x+r*math.cos(t), y+r*math.sin(t)); tube([(*p(.14, a), z), (*p(.21, a), z+.55)], .012, 'vfn', 4, L=9); G.add([(*p(r, t), h) for r, h in ((.22, z+.55), (.07, z+.76)) for t in (a, b)], [np.array([[0, 1, 3, 2]])], 'vfn', L=9)
    tour_x(x, y, z+.76, [(.07, 0), (.08, .05), (.03, .10), (.035, .15), (0, .24)], 'vfn', F3(12, 8, 6))
def entree():
    arche('cr2'); pan(-4.5, 4.5, 4.36, 7.5, -.28, 'cr2', .9); [flanc(s*4.5, -.28, .1, 0, 7.5, 'cr2', s) for s in S2]
    for x in (-3.95, -2.42, 2.42, 3.95):   # les pilastres jumelés : la base, le panneau, le chapiteau
        lz(x-.30, x+.30, -.48, -.26, 0, 6.05, 'crm', .02); lz(x-.36, x+.36, -.54, -.26, 0, .42, 'mbl', .02); lz(x-.34, x+.34, -.52, -.26, .42, .52, 'cr2', .02); lz(x-.36, x+.36, -.56, -.26, 5.98, 6.14, 'cr2', .02)
        with G.at(0, -.48, 0): [profil([(x-.20, a), (x+.20, a), (x+.20, b), (x-.20, b)], [(0, 0), (0, .02), (.025, .03), (.05, .003)], 'cr2', L=9) for a, b in ((.72, 2.6), (2.85, 5.1))]; LOIN or acanthe(x, 0, 5.36, .56, .56, 'cr2'); LOIN or [volute(x+s*.20, -.05, 5.86, .11, s=s, e=.06, plan='xz', m='cr2') for s in S2]
    lz(-4.4, 4.4, -.50, -.2, 6.22, 7.02, 'ano', .02); cadre(-4.2, 4.2, 6.32, 6.92, 'or1', -.50, .015, .03); lettres('PASSAGE  JOUFFROY', 0, -.50, 6.42, .42, .05, 'or1', 'LiberationSerif-Bold.ttf', 1.2, 9)
    with G.at(0, -.28, 0): bande(-4.5, 4.5, [(0, 6.08), (.24, 6.10), (.30, 6.16), (.30, 6.22), (0, 6.24)], 'cr2'); bande(-4.5, 4.5, [(0, 7.02), (.26, 7.04), (.30, 7.12), (.46, 7.20), (.50, 7.30), (.50, 7.40), (0, 7.46)], 'cr2'); LOIN or [bt(u-.05, u+.05, -.40, -.24, 7.05, 7.17, 'cr2') for u in pas(-4.4, 4.4, .22)]
    # au-dessus de l'arc : le cartouche daté, les palmes
    boule(0, -.29, 5.25, .27, 'cr2', (1.25, .30, 1), F3(26, 15, 9), F3(13, 9, 5)); LOIN or [volute(s*.40, -.32, 5.25+t*.20, .12, s=s*1., e=.06, plan='xz', m='cr2') for s in S2 for t in S2]; lettres('1845', 0, -.40, 5.16, .19, .03, 'or2', 'LiberationSerif-Bold.ttf', 1, 9); LOIN or [(lisr([(s*.40, -.31, 5.05), (s*.8, -.32, 4.93), (s*1.25, -.32, 5.06), (s*1.62, -.31, 5.42)], [.03, .026, .02, .010], 'cr2', 9, 5), [feuille((s*(.50+.105*q), -.33, 4.985+.0035*(q-3)**2), (s*(.75+.02*q), -.18, t*(.9-.05*q)+.25), .30-.012*q, .20-.008*q, 'cr2') for q in range(11) for t in S2], [boule(s*(.55+.21*q), -.36, 5.0+.014*(q-1.5)**2, .028, 'cr2', nu=7, nv=5) for q in range(5)]) for s in S2]
    # l'enseigne verticale de l'hôtel, les affiches du musée, les grilles rabattues
    lz(2.95, 3.42, -.62, -.50, 1.55, 5.75, 'no', .012); cadre(3.00, 3.37, 1.60, 5.70, 'or1', -.62, .01, .02); [lettres(c, 3.185, -.62, 5.42-.262*k-(.14 if k > 4 else 0), .20, .015, 'or3', SB, 1, 9) for k, c in enumerate('HÔTELRONCERAY')]
    [tableau('aff', q, x, 1.62, .34, .51, 'or2', -.51) for q, x in ((11, -3.95), (4, 3.95))]
    for s in S2:
        x = s*1.60; [lz(x-.012, x+.012, .55, 1.95, z, z+.05, 'fer', .004) for z in (.12, 1.1, 2.3)]; [(tube([(x, y, .05), (x, y, 2.45)], .011, 'fer', F3(6, 5, 4), L=9), LOIN or tour_x(x, y, 2.45, [(.018, 0), (.022, .04), (0, .13)], 'or2', 6)) for y in np.arange(.60, 1.95, .13)]; LOIN or [tube([(x, y+.055*math.cos(t), .85+.12*math.sin(t)) for t in np.linspace(0, 2*pi, 9)], .007, 'fer', 4, L=9) for y in np.arange(.665, 1.9, .26)]
        candelabre(s*3.7, -2.1)
def entree_lueurs(): [lathe(s*3.7, -2.1, 3.82, [(.115, 0), (.19, .52)], 'lampe', 6, L=9, ferme=False) for s in S2]; [boule(s*1.05, .7, 3.35, .15, 'lampe', nu=F3(14, 9, 7), nv=F3(9, 6, 5)) for s in S2]
def vue_():   # ce qu'on voit par l'arc : le vrai passage, en version légère, jusqu'à l'hôtel
    global LOIN, JLOIN; l0, LOIN = LOIN, True
    with G.at(0, .5, 0):
        plat(-1.68, 1.68, 0, 72, .006, 'sm', p=6); [plat(*sorted((s*1.68, s*2.12)), 0, 72, .004, 'mbl', p=8) for s in S2]; [pan(*sorted((s*2.02, s*4.4)), 0, 4.3, .02, 'crm', 9, vers=(0, 1, 0)) for s in S2]
        plat(-2.1, 2.1, 0, 12.6, 4.2, 'plf', -1); [flanc(s*2.02, 0, 12.6, 3.55, 4.25, 'crm', -s) for s in S2]; [lz(-2.05, 2.05, y-.13, y+.13, 3.95, 4.2, 'cr2', .02) for y in (.13, 2.3, 4.6, 6.87, 9.2, 12.4)]
        if l0: [flanc(s*2.0, a, b, 0, HB, k['m'], -s, 9) for lst, s in ((OUEST, -1), (EST, 1)) for a, b, k in lst]
        else: boutiques_j(OUEST[:7], 1, -2, 0, HB); boutiques_j(EST[:6], -1, 2, 0, HB); [flanc(s*2.0, a, 70, 0, HB, m, -s, 9) for s, a, m in ((-1, 49.5, 'vt'), (1, 36.6, 'acr'))]
        for s in S2:
            with au_mur(s, s*-2, YP, 70): entresol(63, HB, ZV)
        verriere_(YP, 70); pan(-2.1, 2.1, 4.2, 4.3, YP, 'crm', 9)
        with G.at(0, 70, 0): pan(-2, 2, 0, ZV+2.7, 0, 'crm', 9); lz(-2, 2, -.1, 0, 0, 3.7, 'ac', .01); [lz(*sorted((s*.6, s*1.8)), -.13, -.1, .9, 2.9, 'papc', .003) for s in S2]; lz(-.45, .45, -.13, -.1, .02, 2.4, 'papc', .003); lz(-1.9, 1.9, -.2, -.1, 3.0, 3.6, 'no', .01); lettres('HÔTEL CHOPIN', 0, -.2, 3.16, .30, .02, 'or1', 'LiberationSerif-Bold.ttf', 1.15, 9)
    LAMPES[G.cur] += [(0, y, 8., 2.6, 1.) for y in np.arange(9, 70, 6)]+[(0, .9, 3.2, .9, .5), (0, 5, 3.3, .7, .4)]; LOIN = l0
# ------------------------------------------------------------------ le Hard Rock Café
def guitare(x, z, h, k, y=0., pen=0.):   # la guitare électrique : le corps, le manche, la tête, les micros, les cordes
    c = ('rou', 'bla', 'no', 'bln', 'jau', 'cu3', 'org')[k % 7]; n = F3(30, 18, 11); T = np.linspace(0, 2*pi, n+1)[:-1]
    with G.at(x, y, z, ry=pen, sc=h):
        r = lambda t: .165*(1+.16*math.cos(2*t)+(.22 if k % 2 else .10)*max(0, math.cos(t*1.0-pi/2))**3*abs(math.cos(t))*3); P = [(r(t)*math.cos(t), .22+r(t)*1.18*math.sin(t)) for t in T]; [G.add([(a, -e, b) for a, b in P], [np.arange(n)[None]], m, L=9, dehors=False) for e, m in ((.055, c),)]; nappe([[(P[i % n][0], -e, P[i % n][1]) for i in range(n+1)] for e in (0, .055)], c, vers='dehors', L=9)
        lz(-.022, .022, -.075, -.045, .30, .86, 'cui', .004); lz(-.032, .032, -.070, -.045, .86, .99, c, .006); lz(-.09, .10, -.062, -.054, .12, .30, 'ivo' if c != 'bla' else 'no', .003)
        if LOIN: return
        [lz(-.04, .04, -.075, -.055, q, q+.025, 'no2', .003) for q in (.16, .23)]; lz(-.045, .045, -.075, -.055, .085, .105, 'arg', .003); [tube([(-.012+.008*q, -.079, .10), (-.012+.008*q, -.079, .92)], .0015, 'arg', 3, L=9) for q in range(4)]; [boule(s*.040, -.06, .885+.035*q, .010, 'arg', nu=5, nv=3) for s in S2 for q in range(3)]; [boule(.07+.03*q, -.065, .13-.02*q, .011, 'no', nu=6, nv=3) for q in range(2)]
def disque_or(x, z, w, y=0., m='or1'): pan(x-w/2, x+w/2, z-w*.62, z+w*.62, y-.008, 'no', 9); cadre(x-w/2, x+w/2, z-w*.62, z+w*.62, 'or2', y-.006, .02, .025); lathe_y0(x, y-.010, z+w*.10, [(w*.40, 0), (w*.40, .012), (w*.38, .016), (w*.15, .012), (w*.14, .016), (0, .014)], m); LOIN or (lathe_y0(x, y-.022, z+w*.10, [(w*.13, 0), (w*.13, .006), (0, .006)], 'rou'), pan(x-w*.22, x+w*.22, z-w*.52, z-w*.40, y-.011, 'or3', 9))
def v_rock(i, a, b, z):   # dans la vitrine : la guitare sur son pied, les disques, le blouson
    guitare((a+b)/2+(.2 if i % 2 else -.2), z+.10, 1.05, i*2+1, .42, .10); lz((a+b)/2-.5, (a+b)/2+.5, .20, .60, z, z+.09, 'tps', .01); x = a+.28 if i % 2 else b-.28; lathe_y0(x, .36, z+.17, [(.16, 0), (.16, .01), (0, .012)], 'no'); lathe_y0(x, .345, z+.17, [(.055, 0), (.055, .004), (0, .004)], ('rou', 'jau', 'cie')[i % 3])
def logo(x, y, z, r):   # le disque jaune, l'anneau rouge, les lettres
    lathe_y0(x, y, z, [(r, 0), (r, .08), (r*.96, .11), (0, .11)], 'jau'); lathe_y0(x, y-.10, z, [(r*.99, 0), (r*.99, .05), (r*.90, .05), (r*.90, 0)], 'rou'); lettres('Hard Rock', x, y-.11, z-r*.06, r*.46, .06, 'rou', SI, 1.02, 9); lettres('CAFE', x, y-.11, z-r*.62, r*.36, .06, 'rou', 'LiberationSerif-Bold.ttf', 1.05, 9)
def hrc():
    H = 4.35; E = -.30
    for x0 in (-9., 2.6):
        with G.at(x0, E, 0): devanture(6.4, H, m='ac', m2='ac2', lt='lai', n=3, porte_=9, soc='mbn', vit=v_rock, salle=False, hb=.55)
    # l'entrée : quatre portes de laiton, l'imposte, les deux bornes
    [lz(x-.10, x+.10, E-.10, .1, 0, 3.6, 'lai', .015) for x in (-2.5, 0, 2.5)]; lz(-2.6, 2.6, E-.10, .1, 3.0, 3.16, 'lai', .015); lz(-2.6, 2.6, E-.10, .1, 3.55, H, 'ac', .015); [porte(a, a+1.2, 3.0, 'lai', 'or1', .5, E) for a in (-2.4, -1.2, 0., 1.2)]; plat(-2.6, 2.6, E, .3, .012, 'mbn')
    # le grand store rouge, son lambrequin et ses lettres
    X = np.linspace(-9.1, 9.1, F3(29, 15, 8)); yy = lambda t: E-.12-1.55*t; zz = lambda t: H+.02-.62*t; nappe([[(x, yy(t), zz(t)+.02*math.cos(x*4)*t*(1-t)) for x in X] for t in (0, .5, 1)], 'tps', vers=(0, -1, 1), L=9); nappe([[(x, yy(1)-.005, zz(1)-q*(.40+.035*math.cos(x*11))) for x in np.linspace(-9.1, 9.1, F3(150, 74, 30))] for q in (0, 1)], 'tps', vers=(0, -1, 0), L=9); [G.add([(s*9.1, E-.12, H), (s*9.1, yy(1), zz(1)), (s*9.1, yy(1), zz(1)-.4), (s*9.1, E-.12, zz(1)-.4)], [np.arange(4)[None]], 'tps', L=9) for s in S2]
    [lettres(t, x, yy(1)-.006, zz(1)-.29, .20, .012, 'cr2', SI, 1.1, 9) for t, x in (('Hard Rock Cafe', -6.0), ('PARIS', 0.), ('Hard Rock Cafe', 6.0))]; LOIN or [lisr([(x, E, 3.5), (x, yy(.95), zz(.95)-.03)], .014, 'fer', 5, 1) for x in (-9., -4.5, -2.6, 2.6, 4.5, 9.)]
    # l'entresol : les croisées rouges sur leurs panneaux de bois
    lz(-9.05, 9.05, E, .06, H, 7.5, 'ac3', .01); n = 7; P = 18/n
    for i in range(n):
        a, b = -9+i*P+.20, -9+(i+1)*P-.20
        lz(a, b, E-.05, E, 5.3, 7.1, 'vf2', .004) ; [lz(u, u+.09, E-.10, E, 5.24, 7.16, 'ac4', .012) for u in (a-.04, (a+b)/2-.045, b-.05)]; [lz(a-.04, b+.04, E-.10, E, z, z+.09, 'ac4', .012) for z in (5.24, 6.55, 7.07)]
        with G.at(0, E, 0): profil([(a, 4.52), (b, 4.52), (b, 5.10), (a, 5.10)], [(0, 0), (0, .03), (.03, .045), (.07, .004)], 'ac', L=9)
        lz(a-.17, a-.05, E-.08, E, 4.4, 7.2, 'ac2', .01)
    with G.at(0, E, 0): bande(-9.1, 9.1, [(0, 7.18), (.08, 7.20), (.12, 7.30), (.26, 7.38), (.30, 7.50), (0, 7.54)], 'ac2'); LOIN or [bt(u-.05, u+.05, -.20, -.06, 7.22, 7.33, 'ac') for u in pas(-9, 9, .24)]
    logo(0, E-.05, 5.95, 1.05)
    with G.at(8.15, E-.95, 6.2, rz=0): [tube([(0, .95, z), (0, -.55, z)], .025, 'fer', 6, L=9) for z in (.72,)]
    for s in S2:
        with G.at(8.15+s*.0, E-.95, 6.15, rz=s*pi/2): logo(0, -.02, 0, .62)
    # sur le trottoir : le tapis, les potelets de laiton et leurs cordons, la malle de tournée, les oliviers
    lz(-1.1, 1.1, -3.5, E, 0, .018, 'tps', .004)
    for s in S2:
        for y in (-.9, -2., -3.1): tour_x(s*1.3, y, 0, [(.15, 0), (.14, .02), (.03, .04), (.024, .06), (.024, .88), (.05, .92), (0, .98)], 'lai', F3(12, 8, 6))
        for y in (-1.45, -2.55): lisr([(s*1.3, y+.55, .86), (s*1.3, y+.25, .68), (s*1.3, y-.25, .68), (s*1.3, y-.55, .86)], .022, 'tps', F3(7, 5, 4), 4)
        x, y = s*2.25, -3.2; lz(x-.32, x+.32, y-.32, y+.32, .04, .62, 'ac', .015); LOIN or [bt(x-.34, x+.34, y-.34, y-.32, z, z+.05, 'lai') for z in (.10, .50)]; lisr([(x, y, .6), (x+.04, y, 1.1), (x-.02, y+.02, 1.7)], [.05, .04, .03], 'cu2', 7, 4); R2 = np.random.default_rng(int(x*9+40))
        for q in range(F3(420, 180, 60)): d = R2.normal(0, 1, 3); d /= np.linalg.norm(d); p = np.array([x, y, 2.1])+d*.52*R2.uniform(.6, 1); feuille(p, d+R2.normal(0, .5, 3), .11 if not LOIN else .22, .035 if not LOIN else .09, ('gs2', 'gs', 'papv')[q % 3])
    lz(-2.42, -1.47, -1.3, -.7, .06, 1.02, 'no2', .015); LOIN or ([lz(-2.44, -1.45, -1.32, -.68, z, z+.03, 'arg', .004) for z in (.06, .52, .99)], [lz(x, x+.03, -1.32, -.68, .06, 1.02, 'arg', .004) for x in (-2.44, -1.48)], [boule(sx*.47-1.945, -1.32+.64*(sy > 0), z, .035, 'arg', nu=7, nv=5) for sx in S2 for sy in S2 for z in (.08, 1.0)]); lettres('Hard Rock', -1.945, -1.302, .60, .16, .006, 'bla', SI, 1, 9); lettres('CAFE', -1.945, -1.302, .36, .10, .006, 'bla', 'LiberationSerif-Bold.ttf', 1, 9)
def hrc_salle():   # la salle : le bar au fond, les banquettes rouges, les guitares et les disques d'or au mur
    W, D, H = 8.9, 8., 4.3; plat(-W, W, -.2, D, .01, 'par', p=1.); plat(-W, W, -.2, D, H, 'plf', -1, p=1.2); [lz(-W, W, y-.10, y+.10, H-.25, H, 'ac', .012) for y in (1.2, 3.4, 5.6, 7.6)]
    def mur(a, b): pan(a, b, 1.2, H, 0, 'papr', 1.); lz(a, b, -.04, .02, 0, 1.15, 'ac', .008); lz(a, b, -.08, .02, 1.13, 1.22, 'ac2', .01); [profil([(x-.36, .22), (x+.36, .22), (x+.36, 1.0), (x-.36, 1.0)], [(0, .04), (0, .055), (.03, .065), (.06, .045)], 'ac2', L=9) for x in pas(a, b, .95)] if not LOIN else 0
    with G.at(0, D, 0):
        mur(-W, W); pan(-5, 5, 1.2, 3.5, -.02, 'mir', 1.); cadre(-5, 5, 1.2, 3.5, 'or1', -.02, .06, .10); etageres(-4.9, 4.9, -.02, (1.45, 1.90, 2.35), lambda a, b, y, z, r: [bouteille(x, y, z, rj(.24, .33), ('bts', 'btb', 'btc', 'jau', 'bdx')[int(rj(0, 5))], ('cre', 'rou', 'bla')[int(rj(0, 3))]) for x in pas(a, b, .14)], 'ac3', .17); logo(0, -.05, 3.35, .55)
        lz(-5.4, 5.4, -1.75, -1.15, 0, 1.05, 'ac', .02); lz(-5.5, 5.5, -1.85, -1.10, 1.05, 1.12, 'ac3', .02); [profil([(x-.36, .18), (x+.36, .18), (x+.36, .9), (x-.36, .9)], [(0, 1.75), (0, 1.765), (.03, 1.775), (.06, 1.752)], 'ac2', L=9) for x in pas(-5.4, 5.4, .95)]; tube([(-5.4, -1.92, .2), (5.4, -1.92, .2)], .025, 'lai', 7, L=9)
        for x in pas(-5.2, 5.2, .85): tour_x(x, -2.25, .72, [(.17, 0), (.19, .03), (.17, .08), (0, .09)], 'tps', F3(14, 9, 6)); tour_x(x, -2.25, 0, [(.18, 0), (.03, .05), (.025, .72)], 'arg', F3(12, 8, 6))
        [guitare(x, 1.75, 1.25, j, -.02, (-.2, .2)[j % 2]) for j, x in enumerate((-8.2, -7.2, -6.0, 6.0, 7.2, 8.2))]; [disque_or(x, 3.35, .5, -.02) for x in (-7.7, -6.5, 6.5, 7.7)]
    for s in S2:
        with G.at(s*W, 0, 0, rz=-s*pi/2):
            a, b = sorted((-s*-.2*1, -s*D)) if s > 0 else (-.2, D); a, b = (-D, .2) if s > 0 else (-.2, D); mur(a, b); c = np.linspace(a+1., b-1., 6); [(guitare(x, 1.95, 1.25, j+3, -.02, (-.15, .15)[j % 2]) if j % 2 else disque_or(x, 2.6, .62, -.02, ('or1', 'arg')[(j//2) % 2])) for j, x in enumerate(c)]
        for k, y in enumerate((1.5, 3.4, 5.3)):   # les box : deux banquettes capitonnées, la table, la lampe
            x = s*7.7
            for t in S2: Y = y+t*.72; lz(x-.85, x+.85, Y-.20, Y+.20, .05, .46, 'tps', .05); lz(x-.85, x+.85, Y+t*.14-.09, Y+t*.14+.09, .4, 1.16, 'tps', .05); lz(x-.88, x+.88, Y+t*.16-.05, Y+t*.16+.05, 1.12, 1.20, 'ac', .02); LOIN or [boule(x-.7+.2*q, Y+t*.045, .62+.16*r+.0, .014, 'vl2', nu=5, nv=3) for q in range(8) for r in range(3)]
            lz(x-.80, x+.80, y-.34, y+.34, .72, .76, 'ac3', .012); tour_x(x, y, 0, [(.26, 0), (.05, .05), (.04, .72)], 'fer', F3(12, 8, 6)); [tour_x(x+q*.4, y+q*.16, .76, [(.10, 0), (.13, .015), (.12, .02), (0, .01)], 'bla', F3(16, 10, 7)) for q in S2]; bouteille(x+.05, y+.05, .76, .20, 'rou', 'bla'); LOIN or [tour_x(x+q*.18, y-q*.12, .76, [(.035, 0), (.045, .13), (.042, .13), (.03, .01)], 'cho', 10) for q in S2]
            tube([(x, y, 2.35), (x, y, H)], .008, 'fer', 4, L=9); lathe(x, y, 2.1, [(.26, 0), (.22, .06), (.08, .24), (.03, .28)], 'ac4', F3(18, 11, 7), L=9, ferme=False); globe(x, y, 2.16, .07); LAMPES[G.cur].append((x, y, 1.9, .5, .15))
    for x, y in ((-3.6, 1.7), (3.6, 1.7), (-3.6, 3.9), (3.6, 3.9)): guer(x, y, 0, .42, .74, 'ac3', 'fer'); [chaise_b(x+.70*math.cos(a), y+.70*math.sin(a), 0, a-pi/2, 'ac', 'tps') for a in (0, pi/2, pi, 3*pi/2)]; tour_x(x, y, .74, [(.03, 0), (.035, .06), (0, .07)], 'rou', 9)
    LAMPES[G.cur] += [(x, y, 3.7, .8, .3) for x in (-4, 0, 4) for y in (2.2, 5.)]
def hrc_lueurs(): [boule(x, y, 2.16, .072, 'lampe', nu=9, nv=6) for x in (-7.7, 7.7) for y in (1.5, 3.4, 5.3)]; [lathe(x, y, 4.0, [(.12, 0), (.16, .10), (.05, .28)], 'lampe', F3(12, 8, 6), L=9) for x in (-4, 0, 4) for y in (2.3, 4.5)]
# ------------------------------------------------------------------ le kiosque à journaux
KW, KD, KH = 1.55, 1.02, 2.62
def kiosque():   # ouvert du côté -y
    m, m2 = 'vfn', 'vt2'; lz(-KW-.08, KW+.08, -KD-.08, KD+.08, 0, .12, 'mbn', .015); [lz(sx*KW-.09, sx*KW+.09, sy*KD-.09, sy*KD+.09, .1, KH, m, .015) for sx in S2 for sy in S2]
    with G.at(0, KD, 0, rz=pi):   # le dos : trois affiches dans leurs cadres
        lz(-KW, KW, -.03, .04, .1, KH, m, .01); [(tableau('aff', q, x, 1.62, .72, 1.08, 'or2', -.035), profil([(x-.38, .24), (x+.38, .24), (x+.38, .88), (x-.38, .88)], [(0, .03), (0, .05), (.03, .06), (.06, .034)], m2, L=9)) for q, x in ((13, -1.0), (2, 0.), (14, 1.0))]
    for s in S2:
        with G.at(s*KW, 0, 0, rz=s*pi/2): lz(-KD, KD, -.03, .04, .1, KH, m, .01); [tableau('aff', q, x, 1.36, .60, .90, 'or2', -.035) for q, x in ((11 if s > 0 else 8, -.42), (10 if s > 0 else 15, .42))]; lz(-.80, .80, -.09, -.02, 2.06, 2.38, m2, .01); cadre(-.76, .76, 2.10, 2.34, 'or1', -.09, .008, .014); lettres('PRESSE', 0, -.09, 2.14, .16, .012, 'or1', 'LiberationSerif-Bold.ttf', 1.2, 9); LOIN or [profil([(x-.32, .22), (x+.32, .22), (x+.32, .72), (x-.32, .72)], [(0, .03), (0, .05), (.03, .06), (.06, .034)], m2, L=9) for x in (-.42, .42)]
    # la corniche, la crête de fonte, la coupole à écailles, l'épi
    z = KH; P = [(-KW, -KD), (KW, -KD), (KW, KD), (-KW, KD)]; U = P+[P[0]]
    for (sx0, sy0), (sx1, sy1) in zip(U, U[1:]):
        L = math.hypot(sx1-sx0, sy1-sy0)
        with G.at(sx0, sy0, 0, rz=math.atan2(sy1-sy0, sx1-sx0)):
            bande(-.10, L+.10, [(0, z-.10), (.06, z-.08), (.08, z), (.16, z+.05), (.20, z+.12), (.20, z+.18), (0, z+.20)], m); k = max(3, int((L+.2)/.26))
            for x in pas(-.1, L+.1, .26): LOIN or (feuille((x, -.12, z+.18), (0, -.15, 1), .30, .15, m), [lisr([(x, -.12, z+.20), (x+s*.07, -.12, z+.30), (x+s*.10, -.12, z+.24)], .012, m, 5, 2) for s in S2], boule(x, -.13, z+.25, .022, 'or2', nu=6, nv=4)); LOIN and lz(x-.09, x+.09, -.13, -.11, z+.18, z+.42, m, .004)
    plat(-KW, KW, -KD, KD, z+.19, m); n = F3(28, 18, 10); lathe(0, 0, z+.18, [(1.02, 0), (1.02, .10), (.96, .14), (.90, .34), (.72, .62), (.42, .84), (.16, .94), (.14, 1.02), (.18, 1.06), (.08, 1.14)], m2, n, L=9)
    if not LOIN: [lathe(0, 0, z+.18+h, [(r, 0), (r+.02, .015), (r, .03)], m, n, L=9, ferme=False) for r, h in ((.955, .16), (.905, .33), (.80, .51), (.64, .69), (.43, .83))]; [lisr([(1.0*math.cos(a), 1.0*math.sin(a), z+.30), (.915*math.cos(a), .915*math.sin(a), z+.52), (.735*math.cos(a), .735*math.sin(a), z+.80), (.43*math.cos(a), .43*math.sin(a), z+1.02), (.17*math.cos(a), .17*math.sin(a), z+1.12)], .016, m, 5, 3) for a in np.arange(8)*pi/4]
    tour_x(0, 0, z+1.30, [(.08, 0), (.05, .05), (.09, .12), (.03, .20), (.04, .26), (0, .60)], 'or2', F3(12, 8, 6))
    # le store vert et sa toile ; les présentoirs du trottoir
    X = np.linspace(-KW-.1, KW+.1, F3(15, 15, 5)); [nappe([[(a, y, zz) for a in (X[q], X[q+1])] for y, zz in ((-KD-.02, KH-.14), (-KD-.95, KH-.55), (-KD-.97, KH-.75))], ('tpv', 'cre')[q % 2], vers=(0, -1, .6), L=9) for q in range(len(X)-1)]; [lisr([(x, -KD, 1.75), (x, -KD-.93, KH-.57)], .012, 'fer', 5, 1) for x in (-KW, KW)]
    [tourniquet(x, -KD-1.1, 0, 1.6) for x in (-1., 0., 1.)]
def papier(P, a, b, w, h, vers): nappe(P, 'prs', uv=[[((a+1+(w-2)*u)/1024, 1-(b+h-1-(h-2)*v)/1024) for u in (0, 1)] for v in (0, 1)], vers=vers, L=9)   # une couverture, une une (planche presse)
def kiosque_in():   # le comptoir, les journaux en piles, les magazines sur leurs gradins, la lampe
    plat(-KW, KW, -KD, KD, .13, 'par'); plat(-KW, KW, -KD, KD, KH-.12, 'plf', -1); [flanc(s*(KW-.05), -KD, KD, .1, KH-.1, 'cui', -s) for s in S2]; pan(-KW, KW, .1, KH, KD-.05, 'cui')
    lz(-KW+.08, KW-.08, -KD+.05, -KD+.50, .12, .84, 'vt', .01); lz(-KW+.04, KW-.04, -KD-.05, -KD+.54, .84, .89, 'ac2', .01)
    for j, x in enumerate(pas(-KW+.1, KW-.1, .33)): h = .04+.025*(j*7 % 5); lz(x-.145, x+.145, -KD+.01, -KD+.25, .89, .89+h, 'bla', .002); LOIN or [lz(x-.147+.004*(q % 2), x+.147-.004*(q % 3), -KD+.008, -KD+.25, .89+q*.012, .896+q*.012, ('bla', 'gr')[q % 2], .001) for q in range(int(h/.012))]; papier([[(x-.145+.29*u, -KD+.01+.24*v, .893+h) for u in (0, 1)] for v in (0, 1)], j % 4*256, 528, 256, 212, (0, 0, 1)); papier([[(x-.12+.21*u, -KD+.29+.19*v, .895+.004*(j % 3)) for u in (0, 1)] for v in (0, 1)], (j*5+2) % 8*128, (j % 3)*176, 128, 176, (0, 0, 1))
    for r in range(5):
        y, z = KD-.42+.07*r, 1.0+.29*r; lz(-KW+.1, KW-.1, y, y+.03, z-.02, z+.03, 'ac2', .004); lz(-KW+.1, KW-.1, y+.02, KD-.05, z-.03, z-.015, 'cui', .002)
        for j, x in enumerate(pas(-KW+.1, KW-.1, .215)): k = (j*5+r*7+(j//5)) % 24; papier([[(x-.097+.194*u, y+.02+.05*v, z+.267*v) for u in (0, 1)] for v in (0, 1)], k % 8*128, k//8*176, 128, 176, (0, -1, 0))
    [image('aff', q, x-.14, x+.14, 1.95, 2.37, -KD+.02) for q, x in ((9, -1.3), (12, 1.3))]; LAMPES[G.cur] += [(x, -.45, 2.25, .5, .15) for x in (-.7, .7)]
def kiosque_lueurs(): [lathe(x, -.35, KH-.22, [(.09, 0), (.10, .05), (.05, .10)], 'lampe', F3(12, 8, 6), L=9) for x in (-.7, .7)]
# ------------------------------------------------------------------ le panneau de sens interdit
def panneau(): tube([(0, 0, 0), (0, 0, 2.95)], .035, 'arf', F3(10, 7, 5), L=9); lathe_y0(0, -.05, 2.65, [(.33, 0), (.33, .02), (0, .022)], 'rou'); lathe_y0(0, -.048, 2.65, [(.35, 0), (.35, .024), (.325, .024)], 'bla'); lz(-.25, .25, -.082, -.070, 2.59, 2.71, 'bla', .003); lathe_y0(0, -.0, 2.65, [(.34, 0), (.34, .05), (0, .05)], 'arf'); [lz(-.05, .05, -.05, .04, z, z+.05, 'arf', .005) for z in (2.45, 2.80)]
def boul():
    piece('p_ent', entree); piece('i_ent', entree_lueurs); piece('b_inE', vue_, 1); piece('p_hrc', hrc); piece('i_hrc', hrc_lueurs); piece('b_inS', hrc_salle, 1); piece('p_kio', kiosque); piece('i_kio', kiosque_lueurs); piece('b_inP', kiosque_in, 1); piece('p_pan', panneau)
mat('prs', '#ffffff', tex='presse', ech=1.)
for n, c in (('vfn', '#1e3a2c'), ('ano', '#3a3c42')): mat(n, c, tex='peint', ech=1.3)
globe_ = globe
def globe(x, y, z, r): None if G.cur.startswith('b_in') else globe_(x, y, z, r)   # (les globes sont à part : ils s'allument)
def dans(nom, f):   # (vitres : aucune ; la verrière et les lampes : à part, elles s'allument)
    if nom == 'v_gl': return
    o = G.cur; G.objet('i_cie'+('_l' if o.endswith('_l') else '')); f(); G.cur = o
def finir_b():
    tout = preparer(boul); tout(False); s1 = dict(G.objs); tout(True)
    [G.objs.pop(n) for n in list(G.objs) if not G.objs[n]]; U_ = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in U_]; print(len(MAT), 'matières'); finition('boulevard', sols={n: None for n in G.objs}, vu=('i_ent', 'i_hrc', 'i_kio', 'i_cie'), r_l=.05, clair=.14, doux=.92)
if __name__ == '__main__' and os.path.basename(sys.argv[0]) == 'boulevard.py': finir_b()

# Sous la terrasse : la salle de judo (tatamis, faux plafond, fenêtres hautes, kamiza, bureau et chaîne hi-fi, coupes, bancs, balance), le vestibule, les toilettes, la cabane et ses marches
#   python dojo.py <dossier> [échantillons] [leger|compte]     Repère : x du jeu, y = -(z du jeu + 94,56), le sol de la salle à 0 (jeu : -0,68)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/mess.py').read().split("\ndef lambris(")[0])
for d in ('encadr(', 'ebras(', 'cadre_b(', 'horloge_k('): _lire('mess.py', d, '\ndef ')
for n, c, k in (('cre', '#ece0bf', dict(tex='platre', ech=2)), ('brn', '#a9835a', dict(tex='platre', ech=2)), ('brl', '#5b3a22', {}), ('tav', '#3f8558', dict(tex='tatami', ech=1)), ('tav2', '#35734c', dict(tex='tatami', ech=1)), ('tar', '#b5302f', dict(tex='tatami', ech=1)), ('tab', '#44689a', dict(tex='tatami', ech=1)), ('jnt', '#1d2a22', {}), ('che', '#a8713f', {}), ('che2', '#8a5a2f', {}), ('che3', '#bd8750', {}), ('foc', '#4a2c18', {}), ('vdo', '#e3ebea', {}), ('lqn', '#1b1512', {}), ('pap2', '#f3ecd9', dict(tex='platre', ech=2)), ('enc', '#14110f', {}), ('sce', '#c02a20', {}), ('orr', '#d9ac3c', dict(tex='inox', ech=1.4)), ('agt', '#d8dcdf', dict(tex='inox', ech=1.4)), ('brz', '#b87a45', dict(tex='inox', ech=1.4)), ('alu', '#c8ccd0', dict(tex='inox', ech=1.4)), ('cot', '#f1eee4', {}), ('cot2', '#dcd8ca', {}), ('jau', '#ecc62a', {}), ('org', '#e2802a', {}), ('vrt', '#2f8a45', {}), ('blu', '#2c56a8', {}), ('mar', '#5e3420', {}), ('lcd', '#7ef0a0', {}), ('ecn', '#14201a', {}), ('mre', '#c9d6da', {}), ('tbl', '#24503a', {}), ('gma', '#5b6064', {}), ('jnc', '#c9a86a', {}), ('gris', '#8d9093', {}), ('gom', '#2a2c30', {})): mat(n, c, **k)
H = 3.85; X0, X1, YA, YB, XT = -11.98, 9.07, -5.68, 5.68, 2.87; FTJ = '/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
B4 = dict(jau='jau')
def kanji(t, x, y, z, h, e, m, gras=.022):   # l'idéogramme à l'encre, un peu épaissi ; le pied à y, la face à y-e
    c = bpy.data.curves.new('k', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FTJ); c.align_x = 'CENTER'; c.size = 1; c.extrude = .5; c.offset = gras; c.resolution_u = 1 if (LOIN or MOB) else 2; o = bpy.data.objects.new('k', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = o.to_mesh()
    V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; w = (V[:, 0].min()+V[:, 0].max())/2; V = np.c_[(V[:, 0]-w)*h+x, y-(V[:, 2]+.5)*e, V[:, 1]*h+z]; by = {}; [by.setdefault(len(q), []).append(q) for q in F]; G.add(V, [np.array(v) for v in by.values()], m, L=9, ang=30); o.to_mesh_clear(); bpy.data.objects.remove(o)
def plinthe(d, c, s, a, b, z=0, h=.13): boite_m(d, c, s, a, b, 0, .022, z, z+h, 'che2', .008, 1.2); boite_m(d, c, s, a, b, 0, .034, z, z+.03, 'che2', .010, 1.2)
def mur_d(d, c, s, a, b, trous=(), z0=0, h=H, bas=0, pl=True):   # l'enduit crème ; bas : la hauteur du soubassement laqué brun, son filet
    cs = [a]+[q for t in sorted(trous) for q in t[:2]]+[b]
    def pan(u0, u1, za, zb):
        zb-za > .01 and u1-u0 > .01 and (face_m(d, c, s, u0, u1, za, zb, 'cre') if za >= z0+bas or not bas else (face_m(d, c, s, u0, u1, za, min(zb, z0+bas), 'brn'), zb > z0+bas and face_m(d, c, s, u0, u1, z0+bas, zb, 'cre')))
    for u0, u1 in zip(cs[::2], cs[1::2]): pan(u0, u1, z0, h); u1-u0 > .03 and (pl and plinthe(d, c, s, u0, u1, z0), bas and boite_m(d, c, s, u0, u1, 0, .006, z0+bas-.014, z0+bas+.014, 'brl', .002, 1.2))
    for u0, u1, za, zb in trous: pan(u0, u1, z0, za); pan(u0, u1, zb, h)
def plafonnier_r(n, x, y, z): lathe(x, y, z-.075, [(.17, .012), (.215, .02), (.235, .045), (.24, .075)], 'alu', F3(28, 16, 9), L=9); lathe(x, y, z-.115, [(0, 0), (.08, .004), (.15, .020), (.195, .045), (.205, .06)], 'lampe', F3(26, 15, 9), L=9); LAMPES[n] = LAMPES.get(n, [])+[(x, y, z-.42)]
FX = [-12+21.07*q for q in (.2, .45, .7)]
def fenetre_j():   # la fenêtre haute, coulissante : le dormant de chêne, les deux vantaux, le rail, la tirette de laiton, l'appui
    lz(-.68, .68, -.004, .0, 2.02, 2.88, 'vdo', .001); [lz(*q, -.075, 0, *z, 'che', .008) for q, z in (((-.76, -.68), (1.94, 2.96)), ((.68, .76), (1.94, 2.96)), ((-.76, .76), (2.88, 2.96)), ((-.76, .76), (1.94, 2.02)))]; lz(-.82, .82, -.12, 0, 1.905, 1.945, 'che2', .012); lz(-.80, .80, -.095, 0, 2.955, 2.985, 'che2', .010)
    for s, y in ((-1, -.045), (1, -.022)):
        a, b = sorted((s*.67, -s*.03)); [lz(*q, y-.022, y, *z, 'che3', .004) for q, z in (((a, a+.05), (2.03, 2.87)), ((b-.05, b), (2.03, 2.87)), ((a, b), (2.03, 2.085)), ((a, b), (2.815, 2.87)), ((a, b), (2.44, 2.462)))]
    lz(.0, .022, -.080, -.065, 2.38, 2.50, 'lai', .004); lathe_t((-.62, -.068, 2.45), (0, -1, 0), [(.016, 0), (.016, .006), (0, .008)], 'lai')
def grille_a(z): lz(-.23, .23, -.018, 0, z-.15, z+.15, 'alu', .006); LOIN or [nappe([[(u, y_, z-.125+k*.036+q) for u in (-.2, .2)] for y_, q in ((-.018, 0), (-.030, .004), (-.018, .018))], 'gris', vers=(0, -1, 0), L=9) for k in range(8)]; [boule(a*.215, -.020, z+b*.135, .006, 'acn', nu=6, nv=4) for a in S2 for b in S2]
def porte_p(w=.92, h=2.0, z=0, m='che', poi=1):   # une porte à deux panneaux dans son encadrement
    [lz(*q, -.05, 0, *zz, 'foc', .010) for q, zz in (((-w/2-.10, -w/2), (z, z+h+.09)), ((w/2, w/2+.10), (z, z+h+.09)), ((-w/2-.10, w/2+.10), (z+h, z+h+.09)))]; lz(-w/2-.13, w/2+.13, -.065, 0, z+h+.09, z+h+.12, 'foc', .010); vantail(w, h, z, m, poi)
def vantail(w, h, z, m, poi=1, y=0):
    lz(-w/2, w/2, y-.030, y, z+.005, z+h, m, .004)
    for za, zb in ((z+.16, z+h*.43), (z+h*.50, z+h-.13)): lz(-w/2+.11, w/2-.11, y-.034, y-.02, za, zb, 'che2', .008); lz(-w/2+.15, w/2-.15, y-.042, y-.02, za+.04, zb-.04, m, .012)
    u = poi*(w/2-.075); lz(u-.02, u+.02, y-.036, y-.03, z+.93, z+1.13, 'lai', .003); tube([(u, y-.032, z+1.07), (u, y-.075, z+1.07), (u-poi*.02, y-.082, z+1.07), (u-poi*.11, y-.080, z+1.065)], .009, 'lai', 7, L=9); lathe_t((u, y-.036, z+.98), (0, -1, 0), [(.009, 0), (.009, .003), (0, .003)], 'noi')
def plaque_b(t, z, l, h=.20, k=.062): lz(-l/2, l/2, -.016, 0, z-h/2, z+h/2, 'ema', .008); [lz(-l/2+.016, l/2-.016, -.0185, -.012, *sorted((z+s*(h/2-.016), z+s*(h/2-.024))), 'bla', .001) for s in S2]; [lz(*sorted((s*(l/2-.016), s*(l/2-.024))), -.0185, -.012, z-h/2+.016, z+h/2-.016, 'bla', .001) for s in S2]; lettres(t, 0, -.016, z-k/2, k, .003, 'bla', 'LiberationSans-Bold.ttf', 1.08)
def rouleau(t, x, z0, z1, w, m='pap2'):   # le kakemono : la soie, le papier, les deux baguettes, le cordon, les idéogrammes, le sceau
    lz(x-w/2, x+w/2, -.012, -.004, z0, z1, 'mar', .002); lz(x-w/2+.05, x+w/2-.05, -.016, -.010, z0+.16, z1-.16, m, .001); [tube([(x-w/2-.045, -.022, z), (x+w/2+.045, -.022, z)], .017, 'lqn', 9, L=9) for z in (z0, z1)]; [lathe_t((x+s*(w/2+.045), -.022, z), (s, 0, 0), [(.021, 0), (.021, .02), (0, .024)], 'lai') for s in S2 for z in (z0, z1)]; tube([(x-w*.3, -.022, z1+.01), (x, -.012, z1+.17), (x+w*.3, -.022, z1+.01)], .004, 'sce', 5, L=9)
    n = len(t); p = (z1-z0-.42)/n; k = min(p*.86, w*.60); [kanji(q, x, -.0165, z1-.20-p*(i+1)+(p-k)/2+k*.10, k, .003, 'enc') for i, q in enumerate(t)]; lz(x-w*.30, x-w*.30+.045, -.018, -.016, z0+.19, z0+.235, 'sce', .001)
def tringle(d, c, a, b): P = lambda u, e, z: (u, c+e, z) if d == 'x' else (c+e, u, z); nappe([[P(u, e, z) for u in np.linspace(a, b, max(2, int((b-a)/1.6)))] for e, z in ((-.012, H-.048), (-.012, H-.062), (.012, H-.062), (.012, H-.048))], 'alu', vers=(0, 0, -1), L=9)
def tapis(a, b, c, d, m): k = lambda e, z: [(x, y, z) for x, y in ((a+e, c+e), (b-e, c+e), (b-e, d-e), (a+e, d-e), (a+e, c+e))]; nappe([k(0, 0), k(0, .027), k(.007, .034)], m, L=9); nappe([[(x, y, .034) for x in np.linspace(a+.007, b-.007, 4)] for y in np.linspace(c+.007, d-.007, 3)], m, vers=(0, 0, 1), L=9)
def salle():
    n = 'b_ssJ'; G.objet(N(n)); o = (.85, 2.45, 0, 2.5)
    # les murs, leurs pilastres, la corniche, le faux plafond quadrillé
    mur_d('x', YB, -1, X0, X1); mur_d('x', YA, 1, X0, X1); mur_d('y', X0, 1, YA, YB); mur_d('y', X1, -1, YA, YB, [o])
    for x in (-10.05+.95, -5.15, .12, 5.0 if 0 else 4.25):
        for y, s in ((YB, -1), (YA, 1)): boite_m('x', y, s, x-.16, x+.16, 0, .07, 0, H-.10, 'cre', .012, .6); boite_m('x', y, s, x-.19, x+.19, 0, .10, 0, .16, 'che2', .010, 1); boite_m('x', y, s, x-.20, x+.20, 0, .11, H-.26, H-.18, 'cre', .014); boite_m('x', y, s, x-.23, x+.23, 0, .14, H-.18, H-.05, 'cre', .014)
    nx, ny = 35, 19; mi = lambda a, b, n: np.r_[a, a+(b-a)*(np.arange(n)+.5)/n, b]; nappe([[(x, y, H-.045) for x in mi(X0, X1, nx)] for y in mi(YA, YB, ny)], 'plb', vers=(0, 0, -1), L=9); [tringle('y', X0+(X1-X0)*i/nx, YA, YB) for i in range(1, nx)]; [tringle('x', YA+(YB-YA)*j/ny, X0, X1) for j in range(1, ny)]
    for d, c, s, a, b in (('x', YB, -1, X0, X1), ('x', YA, 1, X0, X1), ('y', X0, 1, YA, YB), ('y', X1, -1, YA, YB)): boite_m(d, c, s, a, b, 0, .06, H-.12, H-.04, 'plb', .02, 1); boite_m(d, c, s, a, b, 0, .03, H-.17, H-.11, 'plb', .012, 1)
    [plafonnier_r(n, X0+(i*6+3)*(X1-X0)/nx+(X1-X0)/nx*.0-.0+(X1-X0)/nx*-.5+.30, YA+(j*6+3.5)*(YB-YA)/ny, H-.05) for i in range(6) for j in range(3)]
    # les tatamis : cent tapis moins quatre, chacun d'une couleur ; la bordure de chêne
    NX, NY = 8, 12; w, l = (XT-X0)/NX, (YB-YA)/NY
    for i in range(NX):
        for j in range(NY):
            d = min(min(i-1, NX-1-i)*2, min(j, NY-1-j)); m = 'tab' if i == 0 else 'tav2' if d < 1.2 else 'tar' if d < 2.8 else 'tav'; x = XT-(i+.5)*w; y = YB-(j+.5)*l; tapis(x-w/2+.003, x+w/2-.003, y-l/2+.003, y+l/2-.003, m)
    nappe([[(x, y, .012) for x in (X0, XT)] for y in (YA, YB)], 'jnt', vers=(0, 0, 1), L=9); bx(XT, XT+.07, YA, YB, 0, .040, 'che', .012, 1)
    nappe([[(x, y, .004) for x in np.linspace(XT+.05, X1+.18, 14)] for y in np.linspace(YA, YB, 22)], 'gre', vers=(0, 0, 1), L=9)
    # les fenêtres hautes, les grilles, les deux portes condamnées en haut de leurs marches
    for y, rz in ((YB, 0), (YA, pi)):
        for x in FX:
            with G.at(x, y, 0, rz=rz): fenetre_j()
        for k in range(8):
            with G.at(-12+(k+.5)*21.07/8, y, 0, rz=rz): grille_a(H-.42) if abs(-12+(k+.5)*21.07/8-0) > -1 else None
        with G.at(-9.9 if rz else -9.9, y, 0, rz=rz): porte_p(z=.5); [lz(-.55, .55, -q, 0, .0 if k else .0, z, 'che2', .010) for k, (q, z) in enumerate(((.42, .25), (.21, .50)))]
    # le mur d'honneur : l'autel, le grand cadre « judo », les deux rouleaux, le drapeau roulé
    with G.at(X0, 0, 0, rz=PI2):
        lz(-1.04, 1.04, -.030, 0, 2.00, 2.95, 'lqn', .008); [lz(*q, -.055, 0, *z, 'lqn', .014) for q, z in (((-1.10, -1.0), (1.94, 3.01)), ((1.0, 1.10), (1.94, 3.01)), ((-1.10, 1.10), (2.91, 3.01)), ((-1.10, 1.10), (1.94, 2.04)))]; lz(-.985, .985, -.034, -.02, 2.055, 2.895, 'pap2', .001); [lz(*q, -.038, -.03, *z, 'orr', .002) for q, z in (((-1.0, -.985), (2.04, 2.91)), ((.985, 1.0), (2.04, 2.91)), ((-1.0, 1.0), (2.895, 2.91)), ((-1.0, 1.0), (2.04, 2.055)))]
        kanji('柔', -.44, -.035, 2.185, .68, .004, 'enc', .03); kanji('道', .44, -.035, 2.185, .68, .004, 'enc', .03); lz(-.94, -.86, -.0365, -.034, 2.10, 2.18, 'sce', .001)
        rouleau('精力善用', -2.15, 1.25, 3.05, .52); rouleau('自他共栄', 2.15, 1.25, 3.05, .52)
        lz(-.80, .80, -.30, 0, 1.26, 1.30, 'che', .010); [lz(s*.62-.02, s*.62+.02, -.24, 0, 1.08, 1.26, 'che2', .008) for s in S2]   # la tablette : le pin nain, les deux lanternes
        bx(-.16, .16, -.23, -.09, 1.30, 1.355, 'lqn', .010, 9); lisr([(0, -.16, 1.35), (.03, -.16, 1.43), (-.03, -.16, 1.50), (.04, -.16, 1.57)], [.018, .014, .010, .006], 'mar', 7, 4); R = np.random.default_rng(3); [boule(a, -.16, b, r, 'vrt', (1.5, 1, .55), 9, 6) for a, b, r in ((-.09, 1.50, .05), (.09, 1.545, .055), (.03, 1.61, .05), (.12, 1.47, .035))]
        for s in S2: x = s*.52; bx(x-.055, x+.055, -.215, -.105, 1.30, 1.32, 'lqn', .004, 9); [bx(x+a*.045-.005, x+a*.045+.005, -.16+b*.045-.005, -.16+b*.045+.005, 1.32, 1.50, 'lqn', .001, 9) for a in S2 for b in S2]; bx(x-.040, x+.040, -.20, -.12, 1.325, 1.495, 'pap2', .002, 9); bx(x-.062, x+.062, -.222, -.098, 1.50, 1.515, 'lqn', .004, 9); [bx(x-.042, x+.042, -.202, -.118, z, z+.004, 'lqn', .001, 9) for z in (1.38, 1.44)]
    # les ceintures, de la blanche à la noire, sur leur râtelier ; l'horloge ; le tableau des horaires ; les fanions
    with G.at(5.9, YA, 0, rz=pi):
        lz(-.62, .62, -.028, 0, 1.86, 2.76, 'che', .010); lz(-.58, .58, -.032, -.02, 1.90, 2.60, 'che3', .004); lettres('CEINTURES', 0, -.028, 2.645, .065, .004, 'foc', 'LiberationSans-Bold.ttf', 1.15)
        for i, m in enumerate(('cot', 'jau', 'org', 'vrt', 'blu', 'mar', 'enc')): x = -.48+i*.16; tube([(x, -.03, 2.53), (x, -.085, 2.535)], .010, 'lai', 7, L=9); boule(x, -.088, 2.535, .015, 'lai', nu=8, nv=5); [lisr_plat([(x+s*.012, -.060, 2.548), (x+s*.024, -.066, 2.40), (x+s*.030, -.058, 2.18), (x+s*(.026+.01*((i+q) % 2)), -.050, 1.96+.03*((i*3+q) % 4))], .021, m) for q, s in enumerate(S2)]; bx(x-.028, x+.028, -.084, -.040, 2.39, 2.43, m, .010, 9)
    with G.at(6.3, YB, 0): horloge_k(0, 2.72)
    with G.at(X1, -.55, 0, rz=-PI2): lz(-.62, .62, -.026, 0, 1.36, 2.30, 'foc', .012); lz(-.57, .57, -.030, -.02, 1.41, 2.25, 'tbl', .002); lettres('JUDO', 0, -.030, 2.07, .115, .004, 'cot', 'LiberationSans-Bold.ttf', 1.2); [lettres(t, 0, -.030, z, k, .003, 'cot', 'LiberationSans-Regular.ttf', 1.04) for t, z, k in (('ENFANTS : mercredi, 14 h', 1.915, .055), ('CADETS : mercredi, 16 h', 1.795, .055), ('ADULTES : mardi et jeudi, 20 h', 1.675, .055), ('On salue en montant sur le tatami.', 1.49, .045))]; lz(-.40, .40, -.032, -.028, 2.035, 2.043, 'cot', .001)
    encadr('y', X1, -1, .85, 2.45, 0, 2.5, .10, .02, 'foc'); ebras('y', X1, 9.23, .85, 2.45, 0, 2.5, 'foc')
def lisr_plat(P, w, m, e=.004):   # un ruban souple qui pend
    P = np.array(P, float); t = np.linspace(0, len(P)-1, F3(9, 6, 4)); Q = np.array([[np.interp(a, range(len(P)), P[:, k]) for k in range(3)] for a in t]); nappe([[(x+u*w, y+.003*math.cos(u*3), z) for x, y, z in Q] for u in (-1, 0, 1)], m, double=True, L=9)
def judogi(x, z, m, k):   # la veste de judo pendue à sa patère, la ceinture autour
    A = np.linspace(-1, 1, F3(17, 11, 7)); T = [(0, .05), (.06, .13), (.16, .20), (.40, .185), (.70, .20), (.86, .215)]; nappe([[(x+a*w, -.075-.05*(1-a*a)-.012*math.sin(a*11+k)*min(1, t*2), z-t) for a in A] for t, w in T], m, vers=(0, -1, 0), double=True, L=9)
    for s in S2: nappe([[(x+s*(.13+.085*t+.05*q), -.075-.03*math.sin(pi*q), z-.10-.50*t) for q in np.linspace(0, 1, 6)] for t in np.linspace(0, 1, 6)], 'cot2', double=True, L=9); lisr_plat([(x+s*.035, -.118, z-.01), (x+s*.02, -.132, z-.25), (x-s*.03, -.135, z-.55), (x-s*.04, -.13, z-.84)], .020, 'cot2')
    c = ('jau', 'org', 'vrt', 'blu', 'cot', 'mar')[k % 6]; nappe([[(x+a*.195, -.082-.056*(1-a*a), z-.52-q*.045) for a in A] for q in (0, 1)], c, vers=(0, -1, 0), double=True, L=9); bx(x-.03, x+.03, -.158, -.13, z-.57, z-.515, c, .010, 9); [lisr_plat([(x+s*.02, -.146, z-.55), (x+s*.05, -.148, z-.66), (x+s*.045, -.142, z-.80)], .019, c) for s in S2]
def pateres(l, n, z=1.72): lz(-l/2, l/2, -.022, 0, z-.05, z+.05, 'che2', .008); [(lathe_t((u, -.02, z), (0, -1, 0), [(.022, 0), (.020, .006), (.008, .012), (.008, .055), (.016, .062), (.017, .072), (0, .078)], 'lai'), lisr([(u, -.03, z-.02), (u, -.055, z-.055), (u, -.085, z-.04), (u, -.088, z-.018)], .006, 'lai', 6, 4)) for u in np.linspace(-l/2+.12, l/2-.12, n)]
def banc(l):   # le banc de gymnase : trois lattes, les pieds en équerre, la traverse
    [bx(-l/2, l/2, -.18+k*.125, -.07+k*.125, .425, .455, 'che3' if k != 1 else 'che', .008, 1.2) for k in range(3)]; n = max(2, round(l/1.3)+1)
    for u in np.linspace(-l/2+.18, l/2-.18, n): bx(u-.03, u+.03, -.16, -.11, 0, .425, 'che2', .008, 9); bx(u-.03, u+.03, .11, .16, 0, .425, 'che2', .008, 9); bx(u-.028, u+.028, -.17, .17, .37, .425, 'che2', .008, 9); bx(u-.02, u+.02, -.12, .12, .12, .165, 'che2', .006, 9)
    bx(-l/2+.18, l/2-.18, -.02, .02, .125, .16, 'che2', .006, 1.2)
def zori(x, y, a, m='jnc'):   # les sandales de paille, alignées au bord du tapis
    with G.at(x, y, .006, rz=a):
        for s in S2: A = np.linspace(0, 2*pi, F3(17, 11, 7)); V = [(s*.062+.042*math.cos(t)*(1+.12*math.sin(t)), .125*math.sin(t)) for t in A]; nappe([[(p, q, z) for p, q in V] for z in (0, .018)], 'gom', double=True, L=9); G.add([(p, q, .018) for p, q in V[:-1]], [np.array([list(range(len(V)-1))])], m, L=9); [lisr([(s*.062, .055, .018), (s*.062+w*.022, .035, .040), (s*.062+w*.040, -.02, .022)], .005, 'sce' if m == 'jnc' else 'enc', 5, 3) for w in S2]
def sac(x, y, a, m, m2):   # le sac de sport
    with G.at(x, y, 0, rz=a): A = np.linspace(0, 2*pi, F3(17, 11, 8)); P = [(-.27, .02), (-.265, .125), (-.24, .145), (0, .155), (.24, .145), (.265, .125), (.27, .02)]; nappe([[(u, r*math.cos(t), .135+r*.86*math.sin(t)) for t in A] for u, r in P], m, L=9); [tube([(u, .160*math.cos(t), .135+.138*math.sin(t)) for t in A], .010, m2, 5, L=9) for u in (-.13, .13)]; [lisr([(-.13, s*.06, .265), (-.09, s*.085, .37), (.09, s*.085, .37), (.13, s*.06, .265)], .010, m2, 6, 4) for s in S2]; bx(-.20, .20, -.006, .006, .268, .278, 'alu', .002, 9)
def coupe_j(x, y, z, h, m, an):   # la coupe : le socle de marbre noir et sa plaque, le pied tourné, la vasque godronnée, les anses en volute, le judoka
    bx(x-.065, x+.065, y-.065, y+.065, z, z+.055, 'lqn', .006, 9); lz_ = (x-.045, x+.045, y-.069, y-.064); bx(*lz_, z+.012, z+.045, 'orr', .001, 9); lettres(an, x, y-.0688, z+.020, .017, .0012, 'enc', 'LiberationSans-Bold.ttf'); k = h
    lathe(x, y, z+.055, [(.048, 0), (.050, .008), (.030, .020), (.012, .045*k/.3), (.017, .075*k/.3), (.011, .10*k/.3), (.022, .13*k/.3), (.055*k/.32, .16*k/.3), (.082*k/.32, .22*k/.3), (.086*k/.32, .28*k/.3), (.094*k/.32, .30*k/.3), (.080*k/.32, .285*k/.3), (0, .20*k/.3)], m, F3(26, 15, 9), L=9)
    [lisr([(x+s*.07*k/.32, y, z+.055+.18*k/.3), (x+s*.125*k/.32, y, z+.055+.19*k/.3), (x+s*.135*k/.32, y, z+.055+.26*k/.3), (x+s*.105*k/.32, y, z+.055+.30*k/.3), (x+s*.09*k/.32, y, z+.055+.27*k/.3)], .006, m, 6, 5) for s in S2]; [lisr_plat([(x+s*.012, y-.06, z+.075+.12*k/.3), (x+s*.020, y-.072, z+.06+.06*k/.3), (x+s*.028, y-.070, z+.07)], .010, c) for s, c in ((-1, 'blu'), (1, 'sce'))]
def appareil(w, h, d, z, m='alu'): lz(-w/2, w/2, -d/2, d/2, z, z+h, 'gom', .004); lz(-w/2-.002, w/2+.002, -d/2-.010, -d/2+.002, z+.003, z+h-.003, m, .004)
def bouton(u, z, r, d=.15, m='alu', e=.018): lathe_t((u, -d-.010, z), (0, -1, 0), [(r, 0), (r*.96, e), (r*.8, e+.002), (0, e+.002)], m); LOIN or lz(u-.0012, u+.0012, -d-.0135-e, -d-.010-e, z+r*.3, z+r*.9, 'gom', .0003)
def hifi():   # l'ampli à vu-mètres, le tuner, la double cassette, la platine sous son capot, les deux enceintes, le casque
    f = -.160; appareil(.44, .10, .30, 0); [lz(-.20+k*.095, -.115+k*.095, f-.002, f+.004, .035, .085, 'jau', .002) for k in (0, 1)]; [lz(-.197+k*.095, -.118+k*.095, f-.003, f, .035, .043, 'gom', .0005) for k in (0, 1)]; [tube([(-.1575+k*.095, f-.004, .040), (-.175+k*.095, f-.004, .078)], .0012, 'sce', 4, L=9) for k in (0, 1)]; bouton(.155, .055, .032); [bouton(u, .030, .009, e=.010) for u in (.01, .045, .08)]; [lz(u-.006, u+.006, f-.010, f, .066, .080, 'gom', .002) for u in (.01, .035, .06, .085)]; boule(-.205, f-.003, .018, .004, 'sce', nu=6, nv=4)
    appareil(.44, .08, .30, .10); lz(-.20, .06, f-.002, f+.004, .125, .165, 'ecn', .002); lettres('FM 104.3', -.10, f-.002, .136, .018, .0008, 'lcd', 'LiberationMono-Bold.ttf'); [lz(-.19+i*.024, -.175+i*.024+.004, f-.003, f, .168, .1705, 'lcd', .0002) for i in range(4)]; bouton(.17, .14, .022); [lz(.075+i*.016, .087+i*.016, f-.007, f, .130, .150, 'gom', .002) for i in range(4)]
    appareil(.44, .115, .30, .18)
    for s in S2: x = s*.105; lz(x-.085, x+.085, f-.004, f+.004, .200, .268, 'gom', .003); lz(x-.052, x+.052, f-.006, f, .212, .256, 'cot', .002); lz(x-.040, x+.040, f-.0070, f-.004, .240, .252, 'org' if s < 0 else 'blu', .0005); [lathe_t((x+q*.020, f-.006, .228), (0, -1, 0), [(.008, 0), (.008, .0015), (.004, .002), (0, .002)], 'gom') for q in S2]; [lz(x-.07+i*.024, x-.052+i*.024, f-.010, f, .185, .195, 'alu', .002) for i in range(6)]
    lz(-.22, .22, -.17, .17, .30, .37, 'gom', .006); lz(-.218, .218, -.168, .168, .37, .378, 'alu', .003); lathe(-.04, .0, .378, [(.150, 0), (.150, .012), (.146, .014), (0, .014)], 'gris', F3(36, 20, 11), L=9); lathe(-.04, .0, .392, [(.146, 0), (.146, .003), (.052, .003)], 'enc', F3(36, 20, 11), L=9); lathe(-.04, .0, .3945, [(.050, 0), (.050, .001), (0, .001)], 'sce', F3(20, 12, 8), L=9); LOIN or [lathe(-.04, 0, .3955, [(r, 0), (r+.001, .0004), (r+.002, 0)], 'gris', 30, L=9) for r in (.07, .09, .11, .13)]; lathe(-.04, 0, .395, [(.004, 0), (.004, .012), (0, .013)], 'alu', 8, L=9); lathe(.17, .11, .378, [(.028, 0), (.028, .02), (.016, .024), (.016, .04), (0, .042)], 'alu', F3(16, 10, 7), L=9); tube([(.17, .14, .418), (.17, .09, .418), (.165, -.03, .414), (.085, -.075, .404)], .005, 'alu', 6, L=9); lz(.066, .092, -.090, -.066, .398, .408, 'gom', .003)
    lz(-.22, .22, .150, .168, .378, .62, 'pav_', .004)   # le capot fumé, relevé
    for s in S2: x = s*.40; lz(x-.13, x+.13, -.13, .13, 0, .44, 'foc', .008); lz(x-.118, x+.118, -.142, -.12, .012, .428, 'gom', .006); [lathe_t((x, -.142, z), (0, -1, 0), [(r, 0), (r*.98, .004), (r*.86, .004), (r*.55, -.012), (r*.3, -.014), (r*.28, -.006), (0, -.002)], 'gris') for z, r in ((.13, .088), (.29, .050), (.38, .024))]
def balance():   # la bascule de pesée : le plateau, la colonne, le fléau et ses curseurs
    bx(-.20, .20, -.28, .22, .03, .11, 'cot2', .012, 9); bx(-.17, .17, -.25, .12, .108, .114, 'gom', .003, 9); [bx(-.15, .15, -.23+i*.035, -.222+i*.035, .114, .117, 'gris', .001, 9) for i in range(10)]; [lathe(a*.16, b, 0, [(.03, 0), (.03, .02), (.015, .03)], 'gom', 10, L=9) for a in S2 for b in (-.23, .17)]; bx(-.045, .045, .13, .19, .11, 1.38, 'cot2', .010, 9); bx(-.26, .26, .125, .195, 1.34, 1.41, 'cot2', .010, 9); [bx(-.24, .24, .108, .120, z, z+.022, 'alu', .002, 9) for z in (1.44, 1.49)]; [bx(-.24+i*.024, -.238+i*.024, .1055, .109, z+.004, z+.018, 'enc', .0002, 9) for z in (1.44, 1.49) for i in range(20) if not LOIN]; [bx(u-.018, u+.018, .100, .128, z-.012, z+.034, 'lai', .004, 9) for u, z in ((-.06, 1.49), (.11, 1.44))]; [bx(s*.22-.008, s*.22+.008, .125, .15, 1.40, 1.52, 'alu', .002, 9) for s in S2]; tube([(.0, .165, 1.41), (.0, .165, 2.02)], .010, 'alu', 6, L=9); bx(-.004, .20, .150, .180, 1.72, 1.735, 'alu', .002, 9)
def meubles_j():
    n = 'b_ssK'; G.objet(N(n)); LAMPES[n] = [(x, y, 3.3) for x in (4.1, 7.6) for y in (-3.4, .2, 3.7)]
    with G.at(6.3, YB-.40, 0):   # le bureau : le plateau, les tiroirs ; le sous-main, le registre, le téléphone, la lampe, les cassettes
        lz(-.77, .77, -.385, .375, .72, .757, 'che', .008); lz(-.72, .72, -.34, .34, .64, .72, 'che2', .006); [lz(*sorted((s*.67, s*.72)), y, y+.05, 0, .66, 'che2', .008) for s in S2 for y in (-.34, .28)]; lz(.24, .69, -.335, .30, .14, .66, 'che2', .006)
        for z in (.16, .33, .49): lz(.265, .665, -.350, -.33, z, z+.145, 'che', .008); lisr([(.41, -.352, z+.075), (.42, -.375, z+.070), (.51, -.375, z+.070), (.52, -.352, z+.075)], .006, 'lai', 6, 4)
        lz(-.66, .16, .10, .30, .757, .7575, 'che', .0001)
        with G.at(-.20, .07, .757): hifi()
        lz(.42, .64, -.30, -.02, .757, .775, 'sce', .004); lz(.425, .636, -.296, -.024, .761, .771, 'cot', .001); [lz(.36+i*.0, .36+.018, .02+i*.0, .13, .757+i*.0, .82, 'gom', .002) for i in range(1)]; [lz(.46+q*.02, .57+q*.02, .06, .13, .757+q*.017, .773+q*.017, c, .003) for q, c in enumerate(('blu', 'cot', 'org', 'jau'))]; tube([(.50, -.20, .780), (.60, -.09, .780)], .004, 'blu', 6, L=9); lathe(.68, -.26, .757, [(.032, 0), (.034, .08), (.030, .08), (0, .01)], 'gris', 12, L=9); [tube([(.68+a*.01, -.26+b*.01, .77), (.68+a*.03, -.26+b*.025, .89)], .0035, c, 5, L=9) for a, b, c in ((1, 0, 'sce'), (-1, 1, 'jau'), (0, -1, 'gom'))]
    with G.at(6.15, YB-1.17, 0, rz=-.25+pi): chaise_e()
    with G.at(7.9, YA, 0, rz=pi):   # l'étagère aux coupes
        lz(-.82, .82, -.30, 0, 1.61, 1.645, 'che', .010); lz(-.84, .84, -.31, -.29, 1.60, 1.655, 'che2', .008); [(lz(s*.66-.018, s*.66+.018, -.24, 0, 1.55, 1.61, 'che2', .006), lz(s*.66-.018, s*.66+.018, -.030, 0, 1.34, 1.60, 'che2', .006), lisr([(s*.66, -.02, 1.36), (s*.66, -.05, 1.48), (s*.66, -.22, 1.56)], .012, 'che2', 7, 5)) for s in S2]
        [coupe_j(u, -.15, 1.645, h, m, a) for u, h, m, a in ((-.5, .32, 'agt', '1987'), (0, .42, 'orr', '1989'), (.5, .28, 'brz', '1991'))]
        for i, (c, d) in enumerate((('blu', 'cot'), ('sce', 'jau'), ('vrt', 'cot'), ('org', 'blu'), ('jau', 'sce'))): u = -.72+i*.36; G.add([(u-.12, -.010, 2.62), (u+.12, -.010, 2.62), (u, -.010, 2.24)], [np.array([[0, 1, 2]])], c, L=9); G.add([(u-.055, -.013, 2.56), (u+.055, -.013, 2.56), (u, -.013, 2.38)], [np.array([[0, 1, 2]])], d, L=9); lisr([(u-.18, -.012, 2.625), (u, -.014, 2.615), (u+.18, -.012, 2.625)], .005, 'cot2', 5, 3)
    with G.at(8.87, -3.5, 0, rz=PI2): banc(3.8)
    with G.at(8.87, 4.1, 0, rz=PI2): banc(2.6)
    with G.at(4.82, -5.49, 0): banc(3.1)
    for y, l, k, js in ((-3.5, 3.4, 9, (0, 1, 3, 4, 7)), (4.1, 2.4, 7, (1, 2, 5))):
        with G.at(X1, y, 0, rz=-PI2): pateres(l, k); U = np.linspace(-l/2+.12, l/2-.12, k); [judogi(U[j], 1.70, 'cot', j+(k == 7)) for j in js]
    R = np.random.default_rng(4); [zori(XT+.32+R.uniform(-.01, .01), y+R.uniform(-.02, .02), PI2+R.uniform(-.07, .07), 'jnc' if i % 3 else 'gris') for i, y in enumerate(np.arange(-1.9, 2.2, .46))]
    sac(8.80, -2.3, PI2+.1, 'blu', 'cot'); sac(8.45, 3.3, 1.2, 'sce', 'gom'); sac(4.3, -5.05, .15, 'vrt', 'jau')
    with G.at(3.55, YB-.30, 0): balance()
    with G.at(4.55, YB, 0): lz(-.19, .19, -.13, 0, 1.45, 1.93, 'bla', .012); lz(-.175, .175, -.142, -.12, 1.465, 1.915, 'bla', .006); [lz(*q, -.146, -.138, *z, 'vrt', .001) for q, z in (((-.022, .022), (1.62, 1.78)), ((-.08, .08), (1.678, 1.722)))]; lathe_t((.15, -.142, 1.69), (0, -1, 0), [(.010, 0), (.010, .010), (0, .012)], 'lai')   # la pharmacie
    extincteur(8.2, YB, 0)
def chaise_e():   # la chaise d'écolier : tube de fer et hêtre
    [lisr([(s*.18, .20, .86), (s*.18, .17, .46), (s*.18, .19, .0)], .012, 'gma', 7, 4) for s in S2]; [lisr([(s*.18, .15, .44), (s*.18, -.15, .44), (s*.185, -.19, .40), (s*.19, -.21, .0)], .012, 'gma', 7, 4) for s in S2]; tube([(-.18, -.17, .25), (.18, -.17, .25)], .009, 'gma', 6, L=9); nappe([[(u*.20, v, .462-.012*math.cos(u*1.4)-(.012 if v < -.17 else 0)) for u in np.linspace(-1, 1, 7)] for v in (-.20, -.17, 0, .19)], 'che3', vers=(0, 0, 1), double=True, L=9); bx(-.20, .20, -.195, .19, .440, .452, 'che2', .006, 9); nappe([[(u*.20, .205+.022*(1-u*u), z) for u in np.linspace(-1, 1, 7)] for z in (.66, .84)], 'che3', double=True, L=9); bx(-.20, .20, .188, .20, .66, .84, 'che2', .006, 9)
# ---------- le vestibule, les toilettes, la cabane ----------
def vestibule():
    n = 'b_ssV'; G.objet(N(n)); a, b, yt, ym = 9.23, 11.98, YB, -.5; P0, P1 = 10.175, 10.975; ZH = .68; YS = 7.48; XA, XB, YF, ZP = 9.17, 12.03, 10.29, 4.40
    mur_d('y', a, 1, ym+.06, yt, [(.85, 2.45, 0, 2.5)], bas=1.2); mur_d('y', b, -1, ym+.06, yt, bas=1.2); mur_d('x', ym+.06, 1, a, b, [(P0, P1, 0, 2.1)], bas=1.2); nappe([[(x, y, H-.02) for x in np.linspace(a, b, 6)] for y in np.linspace(YA, yt+.02, 20)], 'plb', vers=(0, 0, -1), L=9)
    face_m('x', yt, -1, a, b, 2.6, H, 'cre'); encadr('x', yt, -1, a+.02, b-.02, 0, 2.6, .07, .01, 'foc'); ebras('x', yt, 6.02, XA, XB, 0, 2.6, 'foc'); encadr('y', a, 1, .85, 2.45, 0, 2.5, .10, .02, 'foc')
    nappe([[(x, y, .005) for x in np.linspace(a-.02, b+.05, 7)] for y in np.linspace(YA, 6.60, 24)], 'gre', vers=(0, 0, 1), L=9)
    with G.at((P0+P1)/2, ym+.06, 0, rz=pi): encadr('x', 0, -1, -.40, .40, 0, 2.1, .08, .02, 'foc'); plaque_b('TOILETTES', 2.42, .62)
    ebras('x', ym+.07, ym-.07, P0, P1, 0, 2.1, 'foc')
    with G.at(P0+.02, ym-.05, 0, rz=-PI2-.08): 
        with G.at(.39, 0, 0): vantail(.76, 2.06, .01, 'che'); lz(-.38, .38, .0, .012, .015, 2.07, 'che', .003)
    with G.at(a, 1.65, 0, rz=PI2): plaque_b('DOJO', 2.86, .62, .24, .09)
    with G.at(b, 2.2, 0, rz=-PI2): pateres(1.9, 6, 1.66); lisr_plat([(-.55, -.09, 1.64), (-.56, -.10, 1.3), (-.54, -.09, 1.0)], .05, 'sce'); lz(-.42, .42, -.03, 0, 1.92, 2.52, 'foc', .010); lz(-.38, .38, -.034, -.02, 1.96, 2.48, 'jnc', .001); [(lz(u-l/2, u+l/2, -.037, -.034, z, z+h, m, .0008), [lz(u-l/2+.015, u+l/2-.015-.02*(q % 3), -.0374, -.037, z+h-.03-q*.018, z+h-.024-q*.018, 'enc', .0001) for q in range(1, int(h/.02)-1)], boule(u, -.040, z+h-.012, .006, 'sce', nu=6, nv=4)) for u, z, l, h, m in ((-.24, 2.12, .18, .28, 'cot'), (.0, 2.06, .21, .30, 'jau'), (.24, 2.16, .16, .24, 'cot'), (.23, 1.99, .2, .13, 'cot2'))]
    radiateur(b-.01, 4.2, -PI2, 14); inter(a, 2.75, PI2); extincteur(b, .35, -PI2); suspend(n, 10.6, 2.9, H-.02); suspend(n, 10.6, -2.6, H-.02)
    # les toilettes : la faïence, deux cabines, les cuvettes à chasse haute, le lavabo et son miroir
    hf = 1.65
    for d, c, s, u, v, t in (('x', YA, 1, a, b, ()), ('y', a, 1, YA, ym-.06, ()), ('y', b, -1, YA, ym-.06, ()), ('x', ym-.06, -1, a, b, ((P0, P1, 0, 2.1),))):
        cs = [u]+[q for z in t for q in z[:2]]+[v]
        for p, q in zip(cs[::2], cs[1::2]): face_m(d, c, s, p, q, 0, hf, 'fai'); face_m(d, c, s, p, q, hf, H, 'cre'); boite_m(d, c, s, p, q, 0, .014, hf, hf+.04, 'ema', .005, 1.2)
        for p, q, _, z in t: face_m(d, c, s, p, q, z, H, 'cre')
    with G.at((P0+P1)/2, ym-.06, 0): encadr('x', 0, -1, -.40, .40, 0, 2.1, .08, .02, 'foc')
    xm, yf = 10.575, -4.24; bx(xm-.02, xm+.02, YA, yf, .15, 2.02, 'che3', .004, .8)
    for x0, x1 in ((a, xm-.02), (xm+.02, b)):
        c = (x0+x1)/2; [bx(u, v, yf-.02, yf+.02, .15, 2.02, 'che3', .004, .8) for u, v in ((x0, c-.36), (c+.36, x1))]; bx(x0, x1, yf-.025, yf+.025, 2.02, 2.07, 'che2', .006, 1)
        cuvette(c, YA)
    [bx(u-.02, u+.02, yf-.02, yf+.02, 0, .16, 'alu', .003, 9) for u in (a+.10, xm, b-.10)]
    for x, s in ((a, 1), (b, -1)): bx(*sorted((x+s*.02, x+s*.05)), yf+.02, yf+.72, .15, 2.02, 'che', .006, .8); bx(*sorted((x+s*.05, x+s*.056)), yf+.10, yf+.64, .28, 1.90, 'che3', .006, .8); lathe_t((x+s*.056, yf+.66, 1.08), (s, 0, 0), [(.02, 0), (.02, .02), (.008, .03), (.018, .045), (0, .055)], 'lai')
    with G.at(b, -2.2, 0, rz=-PI2):
        P = [(.10, .60), (.17, .70), (.25, .80), (.27, .84), (.255, .845), (.20, .78), (.08, .73), (0, .725)]; A = np.linspace(0, pi, F3(19, 12, 7)); nappe([[(r*1.1*math.cos(t), -.05-r*1.35*math.sin(t), z) for t in A] for r, z in P], 'por', L=9); lz(-.30, .30, -.08, 0, .70, .87, 'por', .015); bx(-.05, .05, -.24, -.04, 0, .66, 'por', .03, 9); tube([(0, -.05, .87), (0, -.05, .98), (0, -.10, 1.01), (0, -.16, .97)], .011, 'alu', 8, L=9); [lathe(s*.12, -.045, .87, [(.012, 0), (.012, .03), (.028, .035), (.026, .055), (0, .06)], 'alu', 10, L=9) for s in S2]; bx(-.26, -.17, -.075, -.015, .872, .895, 'vrt', .012, 9)
        lz(-.27, .27, -.022, 0, 1.18, 1.84, 'che2', .008); lz(-.24, .24, -.026, -.02, 1.21, 1.81, 'mre', .001); lz(.42, .68, -.12, 0, 1.22, 1.56, 'bla', .015); lz(.45, .65, -.10, -.02, 1.02, 1.24, 'cot', .004)
    # la cabane : les murs, le plafond, le palier, les marches et leurs nez, les mains courantes
    m1 = [(7.78, 8.78, ZH, 2.88)]; m2 = [(7.48, 9.08, ZH, 3.08)]
    for c, s, t in ((XA, 1, m1), (XB, -1, m2)):
        u0, u1 = t[0][:2]; face_m('y', c, s, 6.02, YS, 0, ZP, 'cre'); mur_d('y', c, s, YS, YF, t, ZH, ZP, 1.2)
        U = [(6.02, 0), (6.58, 0), (YS, ZH), (YS, ZH)]; nappe([[(c+s*.003, y, z+q) for y, z in ((6.02, 0), (6.58, .06), (7.0, .36), (YS, ZH))] for q in (0, .6, 1.2)], 'brn', vers=(s, 0, 0), L=9); nappe([[(c+s*.007, y, z+q) for y, z in ((6.02, 0), (6.58, .06), (7.0, .36), (YS, ZH))] for q in (1.186, 1.214)], 'brl', vers=(s, 0, 0), L=9)
        lisr([(c+s*.02, 6.35, .92), (c+s*.075, 6.40, .92), (c+s*.075, 6.60, .98), (c+s*.075, YS-.05, 1.60), (c+s*.075, YS+.0, 1.61), (c+s*.02, YS+.04, 1.61)], .020, 'che2', 9, 5); [tube([(c, y, z-.05), (c+s*.055, y, z-.05), (c+s*.075, y, z-.015)], .008, 'gma', 6, L=9) for y, z in ((6.75, 1.09), (7.2, 1.41))]
    mur_d('x', YF, -1, XA, XB, (), ZH, ZP, 1.2); face_m('x', 6.02, 1, XA, XB, 2.6, ZP, 'cre'); nappe([[(x, y, ZP) for x in np.linspace(XA, XB, 7)] for y in np.linspace(6.0, YF, 9)], 'plb', vers=(0, 0, -1), L=9); [boite_m(d, c, s, u, v, 0, .07, ZP-.08, ZP, 'plb', .02, 1) for d, c, s, u, v in (('x', YF, -1, XA, XB), ('x', 6.02, 1, XA, XB), ('y', XA, 1, 6.02, YF), ('y', XB, -1, 6.02, YF))]
    nappe([[(x, y, ZH+.006) for x in np.linspace(XA-.30, XB+.31, 8)] for y in (YS, 7.78, 8.28, 8.78, 9.08)], 'gre', vers=(0, 0, 1), L=9); nappe([[(x, y, ZH+.006) for x in np.linspace(XA, XB, 7)] for y in (9.08, 9.7, YF)], 'gre', vers=(0, 0, 1), L=9)
    for k in range(4): y = YS-k*.30; z = ZH-k*.17; face_m('x', y, -1, XA, XB, z-.17, z, 'gre'); bx(XA, XB, y-.025, y+.05, z-.03, z+.010, 'che2', .008, 1); k and nappe([[(x, q, z+.004) for x in np.linspace(XA, XB, 7)] for q in (y, y+.30)], 'gre', vers=(0, 0, 1), L=9)
    encadr('y', XA, 1, *m1[0], .09, .02, 'foc'); ebras('y', XA, 8.89, *m1[0], 'foc'); encadr('y', XB, -1, *m2[0], .09, .02, 'foc'); ebras('y', XB, 12.31, *m2[0], 'foc')
    with G.at(10.6, YF, 0): porte_p(1.0, 2.08, ZH, 'che'); plaque_b('SALLE DE MUSCULATION', ZH+2.42, 1.12, .20, .058)
    bx(7.98, 8.87, 8.775, 8.825, ZH+.01, ZH+2.11, 'che', .006, .6); [bx(8.09, 8.76, *sorted((8.80+s*.02, 8.80+s*.034)), ZH+p, ZH+q, 'che2', .010, 9) for s in S2 for p, q in ((.16, .90), (1.05, 1.98))]; [lathe_t((8.05, 8.80+s*.025, ZH+1.05), (0, s, 0), [(.022, 0), (.022, .008), (.010, .014), (.010, .035), (.024, .045), (.022, .06), (0, .065)], 'lai') for s in S2]
    bx(11.05, 11.75, 7.90, 8.66, ZH+.006, ZH+.026, 'jnc', .008, 9); LOIN or [bx(11.07, 11.73, 7.93+q*.055, 7.955+q*.055, ZH+.024, ZH+.034, 'che2', .003, 9) for q in range(13)]; suspend(n, 10.6, 8.1, ZP, .55); LAMPES[n] += [(10.6, 6.6, 2.4)]; inter(XB, 9.45, -PI2, ZH+1.12) if 0 else None
    with G.at(9.55, 9.95, ZH): lathe(0, 0, 0, [(.13, 0), (.135, .02), (.135, .55), (.145, .56), (.145, .58), (.125, .57), (.12, .03), (0, .03)], 'gma', F3(20, 12, 8), L=9); [tube([(a*.3, b*.3, .05), (a, b, h)], .010, 'gom', 6, L=9) or boule(a, b, h+.02, .02, c, nu=8, nv=5) for a, b, h, c in ((.09, .02, .88, 'che3'), (-.08, .05, .84, 'gom'))]   # le porte-parapluies
def suspend(n, x, y, z, l=.75): lathe(x, y, z-.03, [(.05, 0), (.06, .01), (.06, .03)], 'lai', F3(16, 10, 7), L=9); tube([(x, y, z-.03), (x, y, z-l+.14)], .007, 'lai', 6, L=9); lathe(x, y, z-l+.08, [(.07, 0), (.07, .04), (.02, .07)], 'lai', F3(16, 10, 7), L=9); A = np.linspace(0, 1, F3(12, 8, 6)); lathe(x, y, z-l-.06, [(.16*math.sin(pi*.86*q), -.16*math.cos(pi*.86*q)) for q in A], 'lampe', F3(26, 15, 9), L=9); LAMPES[n] = LAMPES.get(n, [])+[(x, y, z-l-.45)]
def cuvette(x, yw):   # la cuvette de porcelaine, l'abattant de bois, la chasse haute et sa chaînette
    y = yw+.40; A = np.linspace(0, 2*pi, F3(25, 15, 9)); R = [(.12, .14, 0), (.115, .135, .04), (.095, .11, .16), (.14, .17, .28), (.18, .235, .37), (.19, .245, .395), (.165, .215, .395), (.13, .17, .28), (.05, .06, .20)]; nappe([[(x+a*math.cos(t), y+b*math.sin(t), z) for t in A] for a, b, z in R], 'por', L=9); nappe([[(x+.05*math.cos(t), y+.06*math.sin(t), .21) for t in A], [(x, y, .21) for t in A]], 'mre', vers=(0, 0, 1), L=9)
    nappe([[(x+a*math.cos(t), y+b*math.sin(t), z) for t in A] for a, b, z in ((.195, .25, .40), (.195, .25, .42), (.18, .235, .428), (.125, .17, .425), (.125, .17, .40))], 'che', L=9); nappe([[(x+.19*r*math.cos(t), yw+.13+.012*r, .66+.235*r*math.sin(t)) for t in A] for r in (0, .9, 1)], 'che', double=True, L=9)
    bx(x-.21, x+.21, yw, yw+.17, 1.98, 2.24, 'por', .02, 9); bx(x-.22, x+.22, yw, yw+.18, 2.24, 2.265, 'por', .008, 9); tube([(x, yw+.09, 1.99), (x, yw+.07, 1.90), (x, yw+.06, .55), (x, yw+.10, .40), (x, yw+.20, .36)], .017, 'alu', 8, L=9); tube([(x+.17, yw+.10, 2.0), (x+.18, yw+.11, 1.35)], .003, 'lai', 4, L=9); lathe(x+.18, yw+.11, 1.24, [(0, 0), (.014, .01), (.016, .06), (.008, .10), (0, .11)], 'por', 10, L=9)
    lz_ = x+.36; tube([(lz_, yw+.30, .75), (lz_, yw+.42, .75)], .006, 'alu', 5, L=9); lathe_t((lz_, yw+.31, .75), (0, 1, 0), [(.05, 0), (.05, .10), (.018, .10)], 'cot'); lathe(x-.33, yw+.14, 0, [(.05, 0), (.055, .02), (.05, .16), (.03, .17), (.008, .18), (.008, .38), (0, .385)], 'por', 12, L=9)
def dojo(): salle(); meubles_j(); vestibule()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; dojo()
mat('pav_', '#3a332c')
SANS_FOND = True
vus = set(); ajoute_ = G.add
def note(V, F, m, *a, **k): vus.add(m); return ajoute_(V, F, m, *a, **k)
G.add = note; tout(True); G.objs.clear(); LAMPES.clear(); tout(False); G.add = ajoute_
for m_ in [m for m in MAT if m not in vus]: del MAT[m_]
if __name__ == '__main__': finition('dojo', sols={n: None for n in G.objs}, r_l=.05, clair=.16)

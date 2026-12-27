# (10.586) Rue de Chabrol, d'après les photos de la rue : l'école (n° 41 : deux portes de chêne sous fronton, deux hautes fenêtres à grille, les refends) et le magasin de jouets d'à côté (vert et lilas), la longue barrière noire du trottoir
#   python chabrol.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; une travée d'école fait 3,15 m, le magasin 6,40 m
import os; _s = open(os.path.dirname(os.path.abspath(__file__))+'/commerces.py').read(); exec(_s[:_s.index("\nMETIERS = (")])
for n, c, k in (('e_p1', '#dcc79d', dict(tex='taille', ech=1.4)), ('e_p2', '#cfb98d', dict(tex='taille', ech=1.4)), ('e_p3', '#e6d5b0', dict(tex='taille', ech=1.4)), ('e_ch', '#a8692f', {}), ('e_ch2', '#8a5122', {}), ('e_zn', '#8d8f8c', {}), ('e_em', '#17458c', {}), ('e_br', '#1c1d20', {}), ('e_cl', '#efe6d0', {}), ('j_vt', '#7cc24a', {}), ('j_vt2', '#68ab3b', {}), ('j_li', '#b7a3bd', {}), ('j_li2', '#8d7799', {}), ('j_bu', '#2b4f9e', {}), ('j_ja', '#eadb3c', {}), ('j_gr', '#6d665f', {}), ('j_fd', '#3a2f36', {}), ('j_ci', '#e8dda6', {}), ('j_so', '#eda53a', {}), ('j_et', '#5f9fb4', {}), ('j_he', '#5b9a35', {}), ('j_tr', '#9a5c2e', {})): mat(n, c, **k)
Q = 3.15/2; H = 4.4
def pan(a, z0, z1, m='e_p1', refends=False):   # une travée de mur, sa baie [demi-largeur a, de z0 à z1] ; à refends : les assises creusées
    for x0, x1, b, t in ((-Q, -a, 0, H), (a, Q, 0, H), (-a, a, z1, H), (-a, a, 0, z0)):
        if x1-x0 < .01 or t-b < .01: continue
        cube(x0, x1, -.06, 0, b, t, 'e_p2' if refends else m)
        if refends and t > 1.25:
            n = round((min(t, 3.9)-max(b, 1.25))/.265); q0, q1 = max(b, 1.25), min(t, 3.9)
            if n > 0: [lz(x0, x1, -.10, -.05, q0+(q1-q0)*i/n+.012, q0+(q1-q0)*(i+1)/n-.012, m, .012, L=2) for i in range(n)]
    for s in S2: nappe([[(s*a, y, z) for y in (-.09, .30)] for z in (z0, z1)], 'e_p2', vers=(-s, 0, 0), L=2)
    nappe([[(x, y, z1) for y in (-.09, .30)] for x in (-a, a)], 'e_p2', vers=(0, 0, -1), L=2)
def ecole3():
    for nom, txt in (('e3_mat', 'ÉCOLE MATERNELLE'), ('e3_ele', 'ÉCOLE ÉLÉMENTAIRE')):
        G.objet(N(nom)); a, zt = .66, 2.62; pan(a, 0, zt); lz(-Q, Q, -.10, -.05, 0, .42, 'e_p2', .015, L=2)
        [lz(*sorted((s*(Q-.20), s*Q)), -.12, -.05, .42, 4.0, 'e_p1', .015, L=2) for s in S2]   # les deux lésènes du pavillon
        for s in S2:   # le chambranle : ses deux bandeaux, son socle, ses crossettes, ses volutes
            lz(*sorted((s*a, s*(a+.13))), -.15, -.05, .40, zt+.12, 'e_p3', .015, L=2); lz(*sorted((s*(a+.13), s*(a+.27))), -.20, -.05, .40, zt+.24, 'e_p1', .02, L=2); lz(*sorted((s*(a-.01), s*(a+.31))), -.23, -.05, 0, .40, 'e_p2', .02, L=2)
            lz(*sorted((s*(a+.20), s*(a+.36))), -.19, -.05, zt-.10, zt+.24, 'e_p1', .015, L=2); LOIN or tube([(s*(a+.30+.055*math.cos(t)*(1-t/14)), -.205, zt+.06+.075*math.sin(t)*(1-t/14)) for t in np.linspace(0, 10, 22)], .013, 'e_p3', 5, L=9)
        lz(-a-.13, a+.13, -.15, -.05, zt, zt+.12, 'e_p3', .015, L=2); lz(-a-.27, a+.27, -.20, -.05, zt+.12, zt+.24, 'e_p1', .02, L=2); lz(-a-.40, a+.40, -.16, -.05, zt+.24, zt+.66, 'e_p1', .015, L=2)
        lz(-1.01, 1.01, -.185, -.155, zt+.30, zt+.60, 'e_em', .008); [cube(*q, -.19, -.185, *r, 'c_bl') for q, r in (((-.985, .985), (zt+.575, zt+.585)), ((-.985, .985), (zt+.315, zt+.325)))]; lettres(txt, 0, -.187, zt+.385, .125, .003, 'c_bl', SAN)
        z = zt+.66; lz(-1.16, 1.16, -.42, -.05, z, z+.08, 'e_p3', .02, L=2); lz(-1.24, 1.24, -.50, -.05, z+.08, z+.15, 'e_p1', .02, L=2); z += .15   # le fronton triangulaire, son tympan creux, son zinc
        G.add([(-1.12, -.30, z), (1.12, -.30, z), (0, -.30, z+.52)], [np.array([[0, 1, 2]])], 'e_p2', L=2)
        for s in S2:
            for (d, y, e, m) in ((0, .50, .10, 'e_p1'), (-.10, .40, .07, 'e_p3')): u = (s*(1.24+d*1.5), z+.02); v = (0, z+.62+d); V = [(u[0], u[1]), (v[0], v[1]), (v[0], v[1]-e*1.15), (u[0]-s*e*2.0, u[1])]; k = np.array([[0, 1, 2, 3]] if s < 0 else [[3, 2, 1, 0]]); G.add([(x, -y, h) for x, h in V]+[(x, -.05, h) for x, h in V], [k[:, ::-1], np.array([[3, 2, 6, 7], [2, 3, 7, 6]])], m, L=2)
            nappe([[(s*1.27, y, z+.03), (0, y, z+.65)] for y in (-.53, -.05)], 'e_zn', double=True, L=2)
        for s in S2:   # les deux vantaux de chêne : la petite lucarne grillée, les longues lames, la plinthe, la poignée
            x0, x1 = sorted((s*.008, s*a)); xm = (x0+x1)/2; lz(x0, x1, .12, .17, .03, zt, 'e_ch', .008); lz(xm-.17, xm+.17, .10, .13, zt-.52, zt-.18, 'e_ch2', .012); cube(xm-.12, xm+.12, .098, .10, zt-.47, zt-.23, 'c_nr'); LOIN or [tube([(xm+q, .092, zt-.47), (xm+q, .092, zt-.23)], .007, 'e_br', 4, L=9) for q in (-.07, 0, .07)]
            [lz(xm-.255+i*.128, xm-.255+(i+1)*.128-.012, .105, .13, .44, zt-.62, 'e_ch' if i % 2 else 'e_ch2', .006) for i in range(4)]; lz(x0+.03, x1-.03, .10, .13, .07, .36, 'e_ch2', .012)
        lz(.03, .075, .06, .11, 1.0, 1.32, 'c_lai', .01); cube(-a, a, .20, .21, 0, zt, 'c_nr'); lz(-a-.05, a+.05, -.26, .30, 0, .07, 'e_p2', .015, L=2)
    G.objet(N('e3_fen')); a, z0, z1 = .46, 1.30, 3.62; pan(a, z0, z1, refends=True)
    lz(-Q, Q, -.17, -.05, 1.06, 1.16, 'e_p3', .02, L=2); lz(-Q, Q, -.13, -.05, 1.16, 1.25, 'e_p1', .015, L=2); lz(-Q, Q, -.10, -.05, 0, .30, 'e_p2', .015, L=2); lz(-Q, Q, -.12, -.05, 3.92, 4.02, 'e_p3', .02, L=2)
    lz(-a-.10, a+.10, -.13, -.05, z1, z1+.20, 'e_p3', .015, L=2); lz(-.10, .10, -.18, -.05, z1-.02, z1+.24, 'e_p1', .02, L=2)
    lz(-.27, .27, -.075, -.05, .45, .80, 'e_br', .006); LOIN or [lz(-.25, .25, -.085, -.07, .48+i*.06, .505+i*.06, 'c_gr', .003) for i in range(5)]   # le soupirail
    [tube([(x, -.04, z0+.02), (x, -.04, z1-.12)], .012, 'e_br', F_(6, 4), L=9) for x in np.linspace(-a+.06, a-.06, 7)]; [lz(-a, a, -.055, -.025, z, z+.03, 'e_br', .004) for z in (z0+.10, 2.45, z1-.28)]; LOIN or [lathe(x, -.04, z1-.13, [(.012, 0), (.024, .03), (0, .11)], 'e_br', 6, L=9) for x in np.linspace(-a+.06, a-.06, 7)]
    [lz(*q, .12, .17, *r, 'c_bl', .006) for q, r in (((-a, -a+.06), (z0, z1)), ((a-.06, a), (z0, z1)), ((-.03, .03), (z0, z1)), ((-a, a), (z0, z0+.07)), ((-a, a), (z1-.07, z1)), ((-a, a), (2.85, 2.90)))]; cube(-a, a, .20, .205, z0, z1, 'e_cl')
    for i, (x, z, m) in enumerate(((-.24, 1.45, 'c_jn'), (.24, 1.48, 'c_bc'), (-.23, 1.95, 'c_rs'), (.24, 2.0, 'c_or2'))): plan(x-.12, x+.12, .196, z, z+.32, m); plan(x-.05, x+.05, .194, z+.06, z+.17, 'c_rg' if i % 2 else 'c_bu'); disq(x+.05, .194, z+.24, .03, 'c_jn' if i else 'c_or2', 10)
    G.objet(N('e3_tab')); lz(-.30, .30, -.09, 0, 0, .78, 'c_ac', .012); plan(-.26, .26, -.092, .05, .73, 'c_bl'); LOIN or ([plan(x-.10, x+.10, -.094, z, z+.27, m) for x, z, m in ((-.13, .10, 'c_bc'), (.13, .10, 'c_jn'), (-.13, .42, 'c_cr'), (.13, .42, 'c_rs'))])
    G.objet(N('e3_plq')); lz(-.24, .24, -.03, 0, 0, .40, 'c_nr', .008); LOIN or [plan(-.17+.03*(i % 2), .17-.03*(i % 2), -.032, .08+i*.06, .095+i*.06, 'c_lai') for i in range(5)]
    G.objet(N('e3_bar')); [lz(s*.98-.03, s*.98+.03, -.03, .03, 0, 1.02, 'e_br', .006) for s in S2]; [lz(-.98, .98, -.02, .02, z, z+.04, 'e_br', .004) for z in (.12, .95)]
    [tube([(-.95, 0, z0), (.95, 0, z1)], .015, 'e_br', F_(6, 4), L=9) for z0, z1 in ((.15, .95), (.95, .15))]; LOIN or ([tube([(x, .004, .15), (x, .004, .95)], .0035, 'e_br', 3, L=9) for x in np.linspace(-.90, .90, 16)], [tube([(-.95, .004, z), (.95, .004, z)], .0035, 'e_br', 3, L=9) for z in np.linspace(.25, .85, 6)])
# ------------------------------------------------------------------ le magasin de jouets
def jouet(x, y, z, h, k):   # un jouet posé là (h : sa hauteur)
    m, m2 = co(k), co(k*3+2); t = k % 7
    if t == 0: ours(x, y, z, h, ('c_cr', 'c_bge', 'c_cui', 'c_rs')[(k//7) % 4])
    elif t == 1: boule(x, y, z+h*.42, h*.42, m, nu=F_(12, 7), nv=F_(8, 5)); lz(x-h*.43, x+h*.43, y-.012, y+.012, z+h*.38, z+h*.46, m2, .004)
    elif t == 2: lz(x-h*.40, x+h*.40, y-.06, y+.06, z, z+h*.95, m, .008); plan(x-h*.30, x+h*.30, y-.063, z+h*.38, z+h*.82, m2); disq(x, y-.066, z+h*.60, h*.15, 'c_jn' if m2 != 'c_jn' else 'c_bl', 10)
    elif t == 3: lz(x-h*.5, x+h*.5, y-.05, y+.05, z+h*.14, z+h*.42, m, .02); lz(x-h*.24, x+h*.26, y-.045, y+.045, z+h*.42, z+h*.68, 'c_bl', .02); [disq(x+s*h*.28, y-.056, z+h*.15, h*.14, 'c_nr', 10) for s in S2]   # l'auto
    elif t == 4: lz(x-h*.22, x+h*.22, y-.05, y+.05, z+h*.26, z+h*.66, m, .012); lz(x-h*.16, x+h*.16, y-.05, y+.05, z+h*.70, z+h*.95, 'c_ac', .012); [lz(x+s*h*.12-h*.07, x+s*h*.12+h*.07, y-.05, y+.05, z, z+h*.25, m2, .01) for s in S2]; [disq(x+s*h*.07, y-.054, z+h*.85, h*.035, 'c_rg', 8) for s in S2]; [lz(*sorted((x+s*h*.24, x+s*h*.34)), y-.03, y+.03, z+h*.30, z+h*.62, 'c_ac', .01) for s in S2]   # le robot
    elif t == 5: lathe(x, y, z, [(h*.20, 0), (h*.22, h*.35), (h*.16, h*.70), (0, h)], m, F_(12, 7), L=9); [lz(x+s*h*.24-.012, x+s*h*.24+.012, y-.03, y+.03, z, z+h*.30, m2, .004) for s in S2]; disq(x, y-h*.21, z+h*.48, h*.08, 'c_bc', 10)   # la fusée
    else: [cube(x-h*.22+.02*(i % 2), x+h*.22+.02*(i % 2), y-.07, y+.05, z+i*h*.32, z+(i+1)*h*.32-.004, co(k+i*2)) for i in range(3)]   # les cubes
def vitrine(x0, x1, z0, z1, Z, k0):   # une vitrine bourrée de jouets, ses tablettes blanches, ses deux tubes au néon
    cube(x0, x1, .78, .79, z0, z1, 'j_fd'); [nappe([[(x, y, z) for y in (-.06, .78)] for z in (z0, z1)], 'j_li2', double=True, L=9) for x in (x0, x1)]; cube(x0, x1, -.02, .78, z0-.02, z0, 'c_bl2'); k = k0
    for j, z in enumerate([z0]+list(Z)):
        zh = (list(Z)+[z1])[j]-z-.05
        if j: lz(x0, x1, .16, .76, z-.02, z, 'c_bl', .004)
        x = x0+.10
        while x < x1-.08: h = min(zh*.93, .22+.13*U(0, 1)); jouet(x, .30+(.05 if k % 2 else 0), z, h, k); (not LOIN) and jouet(x+.07, .58, z, min(zh*.95, h*1.2), k*5+3); x += h*.62+.09; k += 1
    if not LOIN: [(tube([(x, -.0, z1-.55), (x, -.0, z1-.10)], .004, 'c_ac', 3, L=9)) for x in (x0+.35,)]
    for x in (x0+.05, x1-.05): tube([(x, .02, z0+.75), (x, .02, z1-.12)], .020, 'lampe', F_(7, 4), L=9); LAMPES.setdefault(G.cur, []).append((x, -.1, (z0+z1)/2))
    lz(x0, x1, -.05, -.0, z1-.07, z1, 'j_li', .006); lz(x0, x1, -.05, 0, z0-.05, z0+.03, 'j_li', .006)
def magasin():
    G.objet(N('jo_fac')); W = 3.2; Z1 = 3.16; global g_; g_ = np.random.default_rng(12)
    A, B, C, D = (-2.62, -1.30), (-.42, 1.45), (1.60, 2.42), 0   # les deux vitrines, la porte
    for x0, x1, m in ((-W, -2.70, 'j_vt'), (-1.22, -.50, 'j_vt'), (2.52, 3.12, 'j_bu')): lz(x0, x1, -.08, .06, .10, Z1, m, .01); lz(x0-.0, x1, -.10, .06, 0, .12, 'j_li2', .01)
    for x in (-W+.04, -2.66, -1.26, -.92, -.46, 1.52, 2.47, 3.16): lz(x-.045, x+.045, -.13, .06, 0, Z1, 'j_li', .012)
    for x0, x1 in ((-3.06, -2.80), (-1.16, -1.0), (-.84, -.56)): lz(x0, x1, -.095, -.07, .55, Z1-.15, 'j_vt2', .012); lz(x0, x1, -.095, -.07, .18, .45, 'j_vt2', .012)
    for i in range(5):   # le poteau bleu : des petites bêtes jaunes, peintes au pochoir
        z = .55+i*.52; disq(2.82, -.084, z+.14, .13, 'j_ja', 14); disq(2.82, -.086, z+.36, .085, 'j_ja', 12)
        for s in S2: disq(2.82+s*.075, -.086, z+.445, .035, 'j_ja', 8); LOIN or disq(2.82+s*.03, -.089, z+.375, .013, 'j_bu', 6)
    vitrine(*A, .10, Z1-.02, (.72, 1.16, 1.58, 2.0, 2.45), 3); vitrine(*B, .62, Z1-.02, (1.05, 1.45, 1.85, 2.25, 2.66), 11); lz(B[0], B[1], -.09, .02, .05, .56, 'j_vt', .01); lz(B[0]+.08, B[1]-.08, -.105, -.08, .14, .47, 'j_vt2', .012)
    x0, x1 = C; cube(x0, x1, .95, .96, 0, Z1, 'c_nr'); [nappe([[(x, y, z) for y in (-.06, .95)] for z in (0, Z1)], 'j_vt2', double=True, L=9) for x in C]; lz(x0, x1, -.08, .0, 2.62, 2.72, 'j_li', .01); plan(x0+.05, x1-.05, -.01, 2.74, Z1-.08, 'c_eau'); lz(x0-.02, x1+.02, -.12, .95, 0, .05, 'c_pi2', .01)
    with G.at(x1-.03, .0, 0, rz=-1.35): lz(-.76, 0, 0, .045, .06, 2.60, 'j_li', .008); lz(-.66, -.10, -.01, .02, .90, 2.45, 'c_eau', .004); lz(-.66, -.10, -.012, .02, .18, .76, 'j_vt', .01)
    [jouet(x0+.18+.22*(i % 3), .80, .06+.62*(i//3), .34, 20+i) for i in range(9)]   # au fond du couloir, encore des jouets
    lz(-W, W, -.34, .06, Z1, Z1+.20, 'j_gr', .03); lz(-W, W, -.36, -.30, Z1+.02, Z1+.05, 'c_ac', .004)   # le coffre du store
    lz(-W, W, -.16, .06, Z1+.20, 4.02, 'j_ci', .01); [lz(*sorted((s*(W-.10), s*W)), -.22, .06, Z1+.20, 4.02, 'j_li2', .02) for s in S2]; lz(-W-.02, W+.02, -.24, .06, 4.02, 4.10, 'j_li2', .015); lz(-W-.05, W+.05, -.32, .06, 4.10, 4.20, 'j_li2', .02); lz(-W, W, -.05, .06, 4.2, 4.4, 'j_gr', .01)
    # la fresque peinte du bandeau : un pré, deux arbres, le soleil couchant, l'étang ; des oursons qui jouent (dessins à moi)
    z0, z1 = Z1+.24, 3.98; y = -.165; L_ = W-.12; P2 = lambda x0, x1, a, b, m, e=0.: plan(x0, x1, y-e, a, b, m)
    P2(-L_, L_, z0, z1, 'j_ci'); P2(-2.55, -1.55, z0+.06, z1-.03, 'j_so', .001); P2(.75, L_, z0, z0+.30, 'j_et', .001)
    for i in range(F_(26, 13)): xx = -L_+.16+i*(3.9/F_(26, 13)); disq(xx, y-.002, z0+.12, .075, 'j_he' if i % 2 else 'j_vt', 10)
    P2(-L_, .75, z0, z0+.12, 'j_he', .003)
    for xx in (-1.20, .42): P2(xx-.05, xx+.05, z0+.05, z1-.12, 'j_tr', .004); [disq(xx+dx, y-.005, z1-.16+dz, r, 'j_he', 12) for dx, dz, r in ((-.17, -.03, .12), (.17, -.02, .12), (0, .03, .12))]
    tube([(.42, y-.01, z1-.14), (1.2, y-.01, z1-.22), (2.0, y-.01, z1-.12), (2.9, y-.01, z1-.2)], .010, 'j_tr', 4, L=9)
    for k, xx in enumerate((-2.75, -2.05, -1.72, -.72, -.22, .12, .85, 1.45, 2.05, 2.70)):
        m = ('j_ja', 'c_bge', 'c_rs', 'c_cr', 'j_ja')[k % 5]; q = z0+.17+.10*(k % 3); c = co(k*2+1)
        disq(xx, y-.006, q, .095, c, 14); disq(xx+.02, y-.008, q+.14, .075, m, 14); [disq(xx+.02+s*.06, y-.0075, q+.205, .030, m, 8) for s in S2]; [disq(xx+.02+s*.028, y-.010, q+.155, .010, 'c_nr', 6) for s in S2]; LOIN or disq(xx+.02, y-.010, q+.120, .024, 'c_bl', 8)
        for s in S2: LOIN or tube([(xx+s*.07, y-.009, q+.03), (xx+s*.15, y-.009, q+.10*(1 if (k+s) % 2 else -.4))], .016, m, 5, L=9); LOIN or tube([(xx+s*.04, y-.009, q-.07), (xx+s*.09, y-.009, q-.14)], .018, m, 5, L=9)
        if k > 6: lathe(xx, y-.012, q-.19, [(.16, 0), (.19, .05)], co(k), F_(12, 8), sy=.05, L=9) if False else P2(xx-.18, xx+.18, q-.17, q-.10, co(k), .011)
    boule(1.86, y-.02, z1-.16, .035, 'c_or2', nu=8, nv=5)
    G.objet(N('jo_banc')); [lz(-.95, .95, y-.055, y+.055, .43, .47, 'e_br', .008) for y in (-.16, -.03, .10)]; [lz(-.95, .95, .20, .235, z, z+.11, 'e_br', .008) for z in (.60, .76)]
    for s in S2: [tube(P_, .018, 'c_ac', F_(6, 4), L=9) for P_ in ([(s*.80, -.20, 0), (s*.80, -.17, .43)], [(s*.80, .26, 0), (s*.80, .17, .43), (s*.80, .23, .88)])]
def tout(loin):
    global LOIN; LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; ecole3(); magasin()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('chabrol', sols={n: None for n in G.objs}, vu=(), r_l=.05, clair=.18)

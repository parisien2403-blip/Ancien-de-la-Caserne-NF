# (10.583) L'intérieur du marché couvert Saint-Quentin : les cadres des étals et leurs stores rayés, la poissonnerie, les olives, le bar, les colonnes de fonte, la charpente vue de dessous, la fontaine Wallace
#   python halle_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : l'étal centré, le client vers -y, z en haut ; mq_plaf : comme hl_toit (x = est, y = nord, autour de (192, 190))
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/halle.py').read().split('\ndef tout(')[0])
for n, c, k in (('q_bo', '#d9cbae', {}), ('q_bo2', '#c4b490', {}), ('q_gl', '#eef4f7', dict(rough=.4)), ('q_ino', '#b9bec0', dict(metal=1, rough=.28)), ('q_arg', '#a9b8c4', dict(rough=.25)), ('q_dos', '#4a6478', dict(rough=.3)), ('q_sau', '#e08a5c', dict(rough=.35)), ('q_rou', '#c9443a', dict(rough=.35)), ('q_moul', '#22242c', dict(rough=.3)), ('q_ci', '#f0d23c', {}), ('q_ol1', '#6f7a2c', dict(rough=.3)), ('q_ol2', '#2a2024', dict(rough=.25)), ('q_ol3', '#9a5a34', dict(rough=.35)), ('q_epi1', '#d8901e', {}), ('q_epi2', '#a8321e', {}), ('q_epi3', '#7a5a2c', {}), ('q_ter', '#b0603a', {}), ('q_zin', '#c3c8ca', dict(metal=1, rough=.3)), ('q_vt', '#1d4a38', dict(rough=.4)), ('q_vt2', '#2b6049', dict(rough=.4)), ('q_mur', '#efe9da', {})):
    try: mat(n, c, **k)
    except Exception: mat(n, c)
W, DP = 1.35, 3.36
def cadre_():   # le cadre de l'étal : les deux montants cannelés, le fronton (l'enseigne se peint dans le jeu), la corniche, le plancher du dessus et les joues
    G.objet(N('mq_cad'))
    for s in S2:
        lz(s*W-.09, s*W+.09, -.10, .08, 0, .42, 'q_vt', .015); lz(s*W-.07, s*W+.07, -.08, .06, .42, 2.86, 'q_vt2', .01); lz(s*W-.095, s*W+.095, -.11, .08, 2.78, 2.92, 'q_vt', .01)
        LOIN or [lz(s*W+u-.012, s*W+u+.012, -.092, -.07, .55, 2.66, 'q_vt', 0) for u in (-.035, 0, .035)]
    lz(-W-.02, W+.02, -.09, .06, 2.92, 3.44, 'q_vt', .01); lz(-W+.06, W-.06, -.11, -.08, 2.99, 3.37, 'q_vt2', .008); lz(-W-.06, W+.06, -.17, .08, 3.44, 3.54, 'q_vt', .02); LOIN or [boule(x, -.12, 3.49, .028, 'c_lai', nu=6, nv=4) for x in np.linspace(-W+.1, W-.1, 13)]
    G.add([(-W, 0, 3.52), (W, 0, 3.52), (W, DP, 3.52), (-W, DP, 3.52)], [np.array([[0, 1, 2, 3]])], 'q_bo2', L=9)
    for s in S2: G.add([(s*W, 0, 0), (s*W, DP, 0), (s*W, DP, 3.52), (s*W, 0, 3.52)], [np.array([[0, 1, 2, 3][::s]])], 'q_bo', L=9)
    G.add([(-W, DP, 0), (W, DP, 0), (W, DP, 3.52), (-W, DP, 3.52)], [np.array([[3, 2, 1, 0]])], 'q_bo', L=9)
def store(i, a):   # le store rayé et son lambrequin
    G.objet(N(f'mq_st{i}')); n = 14
    for k in range(n):
        x0, x1 = -W+2*W*k/n, -W+2*W*(k+1)/n; m = a if k % 2 else 'c_bl'; V = [(x0, -.12, 2.90), (x1, -.12, 2.90), (x1, -.92, 2.56), (x0, -.92, 2.56)]; G.add(V, [np.array([[3, 2, 1, 0]])], m, L=9); G.add([(x, y, z-.012) for x, y, z in V], [np.array([[0, 1, 2, 3]])], m, L=9)
        F = np.linspace(x0, x1, F_(5, 2)); [nappe([[(x, -.925-s*.003, 2.56-(0 if t == 0 else .13+.05*math.sin((x-x0)/(x1-x0)*pi))) for x in F] for t in (0, 1)], m, vers=(0, -s, 0), L=9) for s in S2]
    for s in S2: tube([(s*(W-.04), -.92, 2.56), (s*(W-.04), -.06, 2.42)], .014, 'c_nr', 4, L=9)
def fond_(m='q_mur'):   # le fond carrelé, le sol, la planche du vendeur
    plan(-W+.02, W-.02, DP-.04, 0, 3.5, m); G.add([(-W, 0, .01), (W, 0, .01), (W, DP, .01), (-W, DP, .01)], [np.array([[0, 1, 2, 3]])], 'carreau2', L=9); G.add([(-W, 0, 3.5), (W, 0, 3.5), (W, DP, 3.5), (-W, DP, 3.5)], [np.array([[3, 2, 1, 0]])], 'q_mur', L=9)
    for s in S2: G.add([(s*(W-.02), 0, 0), (s*(W-.02), DP, 0), (s*(W-.02), DP, 3.5), (s*(W-.02), 0, 3.5)], [np.array([[0, 1, 2, 3][::-s]])], m, L=9)
    LOIN or [plan(-W+.02, W-.02, DP-.045, z-.004, z+.004, 'c_bl2') for z in np.arange(.3, 2.2, .15)] and [plan(x-.003, x+.003, DP-.045, 0, 2.2, 'c_bl2') for x in np.arange(-W+.1, W, .15)]; cube(-W+.02, W-.02, DP-.06, DP-.04, 2.2, 2.26, 'c_buf')
def poisson(x, y, z, l, a, m1, m2):   # le corps fuselé, le dos sombre, la queue, l'œil
    with G.at(x, y, z, rz=a):
        boule(0, 0, l*.10, l*.5, m1, (1, .30, .22), F_(12, 7), F_(7, 4)); boule(-.01*l, .02*l, l*.135, l*.46, m2, (1, .22, .16), F_(10, 6), F_(6, 4))
        G.add([(l*.42, 0, l*.10), (l*.62, l*.12, l*.10), (l*.56, 0, l*.105), (l*.62, -l*.12, l*.10)], [np.array([[0, 3, 2, 1]])], m2, L=9); LOIN or [boule(-l*.40, s*l*.075, l*.15, l*.022, 'c_bl', nu=5, nv=4) for s in S2]
def poissonnerie():
    G.objet(N('mq_pois')); r = np.random.default_rng(12); fond_(); lz(-W+.10, W-.10, .02, 1.05, 0, .60, 'c_buf', .01); [lz(-W+.10+k*.30, -W+.24+k*.30, .012, .02, .08, .52, 'c_bc', .003) for k in range(8)]
    V = [(-W+.10, .02, .62), (W-.10, .02, .62), (W-.10, 1.10, .98), (-W+.10, 1.10, .98)]; G.add(V, [np.array([[0, 1, 2, 3]])], 'q_gl', L=9); lz(-W+.08, W-.08, -.02, .03, .56, .70, 'q_ino', .005); lz(-W+.08, W-.08, 1.08, 1.13, .56, 1.04, 'q_ino', .005); Z = lambda y: .63+.36*(y-.02)/1.08
    LOIN or [boule(x, y, Z(y), .035, 'q_gl', (1, 1, .6), 5, 3) for x, y in zip(r.uniform(-1.2, 1.2, 110), r.uniform(.08, 1.05, 110))]
    for k in range(5): poisson(-.95+.02*k, .22+.16*k, Z(.22+.16*k)-.02, .42, .06*(k % 2), 'q_arg', 'q_dos')
    for k in range(6): poisson(-.36+.02*(k % 2), .16+.15*k, Z(.16+.15*k)-.02, .34, .1, 'q_rou', 'q_rou')
    for k in range(7): poisson(.12+.01*k, .14+.13*k, Z(.14+.13*k)-.02, .24, -.08, 'q_arg', 'q_dos')
    for k in range(3): lz(.42, .74, .16+.30*k, .36+.30*k, Z(.26+.30*k)-.05, Z(.26+.30*k)+.06, 'q_sau', .04)   # les pavés de saumon
    lz(.86, 1.18, .12, .52, .66, .80, 'c_chf', .01); [boule(.90+.05*(k % 6), .17+.07*(k//6), .82, .034, 'q_moul', (1, .6, .5), 6, 4) for k in range(F_(30, 12))]; lz(.86, 1.18, .60, 1.0, .84, .96, 'c_ch', .01); [boule(.92+.08*(k % 4), .66+.10*(k//4), .98, .045, 'q_bo2', (1, .8, .4), 7, 4) for k in range(16)]
    [(lambda x, y: (boule(x, y, Z(y)+.05, .035, 'q_ci', (1.2, 1, 1), 8, 5), boule(x+.09, y, Z(y)+.04, .04, 'c_vt', (1, 1, .4), 6, 4)))(x, y) for x, y in ((-.66, .10), (.02, .08), (.34, .12), (-.66, .95))]
    for i, (x, t) in enumerate(((-.95, 'BAR 78 F'), (-.36, 'ROUGET 64 F'), (.14, 'SARDINE 19 F'), (.58, 'SAUMON 89 F'), (1.02, 'MOULES 12 F'))): etiq(x, .0, .98 if False else .72, t, 'c_bl', 'c_buf', .036)
    comptoir(-W+.12, W-.5, 1.9, 2.4, .92, 'q_ino', 'q_ino'); balance(.1, 2.1, .96); caisse(-.7, 2.12, .96); [tube([(x, DP-.10, 2.62), (x, DP-.16, 2.55)], .006, 'c_chr', 4, L=9) for x in (-.8, -.4, 0, .4)]; [lz(x-.13, x+.13, DP-.13, DP-.10, 1.75, 2.55, 'c_bl', .02) for x in (-.8, -.4)]
    with G.at(.75, DP-.12, 2.62): boule(0, 0, 0, .34, 'c_bu', (1, .12, .34), 14, 8); G.add([(.30, 0, 0), (.50, 0, .14), (.44, 0, 0), (.50, 0, -.14)], [np.array([[0, 3, 2, 1]])], 'c_bu', L=9); boule(-.24, -.04, .03, .02, 'c_bl', nu=6, nv=4)
    globe(-.6, .8, 2.75); globe(.6, .8, 2.75)
def olives():
    G.objet(N('mq_oliv')); r = np.random.default_rng(21); fond_('creme')
    for k in range(3): lz(-W+.08, W-.08, .02+.40*k, .46+.40*k, 0 if k == 0 else .3, .58+.17*k, 'c_ch', .012)
    T = ('q_ol1', 'q_ol2', 'q_ol3', 'q_ol1', 'q_epi1', 'q_epi2', 'q_ol2', 'q_epi3', 'q_ol3', 'q_epi1', 'q_ol1', 'q_epi2', 'c_fr', 'q_ol2', 'q_epi3')
    for k in range(3):
        for i in range(5):
            x, y, z = -1.0+.5*i, .24+.40*k, .58+.17*k; m = T[(i+k*5) % 15]; ep = m.startswith('q_epi'); lathe(x, y, z, [(.12, 0), (.19, .10), (.20, .13), (.185, .13), (0, .10)], 'q_ter' if (i+k) % 2 else 'c_bl', F_(16, 8), L=9)
            if ep: lathe(x, y, z+.10, [(.18, 0), (.10, .11), (.03, .19), (0, .20)], m, F_(14, 7), L=9)
            else: [boule(x+q*math.cos(a), y+q*math.sin(a), z+.135+.02*(.18-q)/.18, .024, m, (1.2, 1, 1), F_(6, 4), F_(4, 3)) for a, q in zip(r.uniform(0, 6.3, F_(46, 14)), .165*np.sqrt(r.uniform(0, 1, F_(46, 14))))]
            etiq(x, y-.215, z+.0, ('38 F', '42 F', '35 F', '49 F', '18 F')[(i+k) % 5], h=.03); LOIN or tube([(x+.10, y+.02, z+.14), (x+.20, y+.10, z+.30)], .009, 'c_ch', 4, L=9)
    [cube(-W+.05, W-.05, DP-.34, DP-.05, z-.03, z, 'c_ch') for z in (1.1, 1.5, 1.9, 2.3)]; boites((1.1, 1.5, 1.9, 2.3), DP-.30, -W+.08, W-.08, .30, (.08, .16), ('c_vt', 'c_jn', 'c_or2', 'c_rg', 'c_bge', 'c_vb'))
    for i in range(7): x = -1.1+.36*i; tube([(x, .3, 2.75), (x, .3, 2.62)], .004, 'c_bge', 3, L=9); [boule(x+.03*math.cos(j*2.1), .3+.03*math.sin(j*2.1), 2.60-.06*j, .038, ('c_bl', 'q_epi2')[i % 2], nu=6, nv=4) for j in range(F_(8, 4))]   # l'ail et le piment en tresses
    comptoir(-W+.12, W-.5, 1.9, 2.35, .92, 'c_ch'); balance(0, 2.1, .96); globe(0, .8, 2.75)
def bar():   # la buvette : le zinc, les tabourets, le percolateur, les bouteilles, l'ardoise (six mètres)
    G.objet(N('mq_bar')); L_ = 3.0; lz(-L_, L_, .0, .55, .12, 1.04, 'c_chf', .015); lz(-L_, L_, .06, .5, 0, .12, 'c_nr', 0); lz(-L_-.05, L_+.05, -.08, .62, 1.04, 1.10, 'q_zin', .02); LOIN or [lz(x-.24, x+.24, -.02, .0, .28, .92, 'c_ch', .012) for x in np.arange(-L_+.35, L_, .60)]; tube([(-L_+.1, -.16, .22), (L_-.1, -.16, .22)], .022, 'c_lai', 7, L=9)
    for x in np.arange(-L_+.6, L_, .82): lathe(x, -.55, 0, [(.17, 0), (.17, .025), (.03, .05), (.025, .68), (.15, .70), (.165, .74), (.14, .775), (0, .78)], 'c_rgf', F_(14, 7), L=9)
    lz(-L_, L_, 1.75, 2.0, 0, 2.95, 'c_chf', .01); lz(-L_-.06, L_+.06, 1.62, 2.0, 2.95, 3.12, 'c_ch', .02); [cube(-L_+.05, L_-.05, 1.50, 1.75, z-.03, z, 'c_ch') for z in (1.35, 1.75, 2.15)]; plan(-.9, .9, 1.745, 1.36, 2.8, 'c_bc'); r = np.random.default_rng(3)
    for z in (1.35, 1.75, 2.15):
        for x in np.arange(-L_+.14, L_-.1, F_(.14, .28)): h = r.uniform(.24, .33); lathe(x, 1.62, z, [(.036, 0), (.038, h*.55), (.014, h*.75), (.014, h), (0, h)], ('c_vb', 'c_vb2', 'c_rgf', 'c_fr2', 'c_or2', 'c_bl')[int(r.integers(6))], F_(8, 5), L=9)
    lz(-1.7, -.75, .10, .50, 1.10, 1.52, 'q_zin', .04); lz(-1.74, -.71, .08, .52, 1.52, 1.60, 'c_rg', .02); [(tube([(x, .10, 1.32), (x, -.02, 1.26)], .025, 'c_nr', 6, L=9), lathe(x, .03, 1.10, [(.04, 0), (.045, .05), (.04, .05), (0, .02)], 'c_bl', 8, L=9)) for x in (-1.5, -1.22, -.95)]
    for x in (.4, .55, .72, 1.6, 1.8): lathe(x, .2, 1.10, [(.028, 0), (.03, .02), (.036, .11), (.033, .11), (.02, .03)], 'c_ver' if 'c_ver' in MAT else 'c_bc', 8, L=9)
    for x, m in ((1.1, 'c_vtf'), (1.24, 'c_rg')): lathe(x, .3, 1.10, [(.03, 0), (.03, .26), (.05, .28), (.05, .40), (.02, .44), (0, .44)], m, 8, L=9)
    for x in (-2, 0, 2): globe(x, .3, 2.45)
def colonne_():   # la colonne de fonte, sept mètres, son chapiteau et ses quatre consoles
    G.objet(N('mq_col')); lz(-.17, .17, -.17, .17, 0, .30, 'h_fe', .02); lathe(0, 0, 0, [(.15, .30), (.15, .38), (.10, .46), (.092, 1.4), (.12, 1.44), (.12, 1.52), (.088, 1.6), (.08, 5.3), (.12, 5.36), (.12, 5.44), (.09, 5.5), (.17, 5.9), (.19, 5.96), (.19, 6.05), (.07, 6.1), (.07, 7.0)], 'h_fe', F_(12, 7), L=9)
    for k in range(4): a = k*pi/2; c, s = math.cos(a), math.sin(a); tube([(c*.09, s*.09, 5.55), (c*.18, s*.18, 6.2), (c*.62, s*.62, 6.72), (c*1.35, s*1.35, 6.95)], .032, 'h_fe', 5, L=9); LOIN or tube([(c*(.46+.13*math.cos(t)), s*(.46+.13*math.cos(t)), 6.72+.13*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .016, 'h_fe', 4, L=9)
def lampe_():
    G.objet(N('mq_lam')); tube([(0, 0, 0), (0, 0, 2.6)], .010, 'h_fe', 4, L=9); lathe(0, 0, -.30, [(.33, 0), (.12, .20), (.05, .28), (0, .30)], 'h_vt', F_(18, 9), L=9); lathe(0, 0, -.31, [(0, .19), (.12, .19), (.32, 0)], 'c_bl', F_(18, 9), L=9)
    G.objet(N('lum_mq')); boule(0, 0, -.24, .10, 'lampe', nu=F_(10, 6), nv=F_(7, 4))
def pignon(k):   # le bout d'un îlot (6,74 m) : le soubassement de faïence verte, les carreaux blancs, l'ardoise, les cageots empilés, la bascule
    G.objet(N(f'mq_pg{k}')); r = np.random.default_rng(40+k); a = 3.36
    lz(-a, a, -.05, .0, 0, .16, 'q_vt', .006); lz(-a, a, -.045, .0, 1.16, 1.24, 'q_vt', .01); lz(-a, a, -.09, .02, 3.38, 3.54, 'q_vt', .015)
    for x in (-a+.06, -1.13, 1.13, a-.06): lz(x-.07, x+.07, -.07, .0, 0, 3.4, 'q_vt2', .012)
    for i in range(3):
        x0, x1 = (-a+.13, -1.06, 1.20)[i], (-1.20, 1.06, a-.13)[i]; plan(x0, x1, -.02, .16, 1.16, 'c_vb2' if 'c_vb2' in MAT else 'q_vt2'); plan(x0, x1, -.018, 1.24, 3.38, 'q_mur')
        if not LOIN: [plan(x0, x1, -.022, z-.004, z+.004, 'c_bl2') for z in np.arange(1.40, 3.3, .16)]; [plan(x-.004, x+.004, -.022, 1.24, 3.38, 'c_bl2') for x in np.arange(x0+.1, x1, .16)]; [plan(x0, x1, -.024, z-.004, z+.004, 'q_vt') for z in np.arange(.32, 1.1, .16)]
    if k == 0:   # l'ardoise des arrivages, les cageots pleins
        cube(-.86, .86, -.07, -.03, 1.62, 2.86, 'c_ch'); plan(-.80, .80, -.072, 1.68, 2.80, 'c_nr'); lettres('ARRIVAGE DU JOUR', 0, -.073, 2.56, .11, .002, 'c_bl', SER); [(lettres(q, -.72+len(q)*.028, -.073, 2.34-.17*i, .075, .002, 'c_bl', SER), lettres(w, .55, -.073, 2.34-.17*i, .075, .002, 'c_jn', SER)) for i, (q, w) in enumerate((('CLÉMENTINES', '12 F'), ('ENDIVES', '9 F'), ('POMMES', '8 F 50'), ('POIREAUX', '7 F')))]
    else:   # l'horloge et la plaque des allées
        roue(0, -.03, 2.42, [(.40, -.06), (.42, .0), (.40, .05), (.36, .055)], 'q_vt', 28); disq(0, -.088, 2.42, .355, 'c_bl', 28); [(lambda t_: tube([(.29*math.sin(t_), -.092, 2.42+.29*math.cos(t_)), (.33*math.sin(t_), -.092, 2.42+.33*math.cos(t_))], .010, 'c_nr', 4, L=9))(q*pi/6) for q in range(12)]; tube([(0, -.10, 2.42), (.13, -.10, 2.55)], .013, 'c_nr', 5, L=9); tube([(0, -.10, 2.42), (-.02, -.10, 2.70)], .009, 'c_nr', 5, L=9)
        cube(-.8, .8, -.05, -.03, 1.56, 1.80, 'c_buf'); lettres('ALLÉE DE LA FONTAINE', 0, -.052, 1.63, .09, .002, 'c_bl', SAN)
    for s in S2:   # les cageots
        for q in range(2):
            n = int(r.integers(3, 6)); x = s*(1.55+q*.78)
            for j in range(n):
                z = .02+.17*j; dx = float(r.uniform(-.03, .03)); y0, y1 = -.62, -.12; [cube(x-.32+dx, x+.32+dx, y, y+.015, z+u, z+u+.045, 'c_ch' if (j+q) % 2 else 'q_bo') for y in (y0, y1) for u in (.02, .09)]; [cube(x+e*.32+dx-.008, x+e*.32+dx+.008, y0, y1, z+.02, z+.135, 'c_ch' if (j+q) % 2 else 'q_bo') for e in S2]; cube(x-.31+dx, x+.31+dx, y0+.01, y1, z+.01, z+.03, 'q_bo2')
                if j == n-1: m = ('c_rg', 'c_or2', 'c_vt', 'c_jn', 'c_vio')[int(r.integers(5))]; [boule(x+dx-.24+.095*a_, y0+.07+.095*b_, z+.10+(.02 if (a_+b_) % 2 else 0), .052, m, nu=F_(7, 5), nv=F_(5, 3)) for a_ in range(6) for b_ in range(5)]
def fontaine():   # la fontaine Wallace : le socle octogonal, les quatre cariatides drapées, le dôme à écailles et ses dauphins, la vasque
    G.objet(N('mq_wal')); m = 'q_vt'; m2 = 'q_vt2'
    lathe(0, 0, 0, [(.62, 0), (.62, .10), (.54, .14)], 'h_ta', 8, L=9); lathe(0, 0, .14, [(.46, 0), (.46, .12), (.38, .18), (.35, .24), (.35, .74), (.40, .80), (.43, .86), (.43, .92), (0, .92)], m, 8, L=9)
    for k in range(4): a = k*pi/2+pi/4; LOIN or boule(.36*math.cos(a), .36*math.sin(a), .64, .07, m2, (1, 1, 1.3), 8, 6)
    lathe(0, 0, 1.06, [(.20, 0), (.27, .05), (.28, .08), (.25, .08), (0, .04)], m2, F_(20, 10), L=9)
    for k in range(4):
        a = k*pi/2; x, y = .30*math.cos(a), .30*math.sin(a)
        with G.at(x, y, 1.06, rz=a):
            lathe(0, 0, 0, [(.085, 0), (.085, .04), (.070, .06), (.078, .20), (.070, .42), (.076, .52), (.058, .64), (.072, .74), (.066, .82), (.030, .88), (.026, .92)], m, F_(12, 7), L=9); boule(0, 0, .97, .052, m, (1, .9, 1.15), 9, 7); boule(-.02, 0, 1.0, .050, m2, (1, 1, .9), 8, 6); lathe(0, 0, 1.02, [(.05, 0), (.085, .05), (.085, .10), (0, .10)], m, 8, L=9)
            for s in S2: tube([(.0, s*.066, .80), (.045, s*.085, .66), (.075, s*.03, .58)], .018, m, 5, L=9); boule(.045, s*.028, .72, .024, m, nu=6, nv=5)
            LOIN or [tube([(.068*math.cos(t), .068*math.sin(t), .06), (.062*math.cos(t+.1), .062*math.sin(t+.1), .30), (.055*math.cos(t+.35), .055*math.sin(t+.35), .56)], .008, m2, 4, L=9) for t in np.linspace(-1.9, 1.9, 9)]
    lathe(0, 0, 2.18, [(.40, 0), (.46, .03), (.46, .10), (.42, .13), (.40, .20), (.36, .32), (.27, .46), (.15, .56), (.09, .60), (.09, .66), (.05, .70), (.05, .76), (.02, .80), (.012, 1.0), (0, 1.02)], m, F_(24, 10), L=9)
    if not LOIN:
        for j in range(5): R = (.405, .375, .33, .27, .19)[j]; z = (2.40, 2.48, 2.56, 2.63, 2.69)[j]; [boule(R*math.cos(t), R*math.sin(t), z, .042, m2, (1, 1, .7), 5, 4) for t in np.arange(0, 2*pi, 2*pi/(22-3*j))+j*.15]
        for k in range(4): a = k*pi/2+pi/4; c, s = math.cos(a), math.sin(a); tube([(.40*c, .40*s, 2.34), (.45*c, .45*s, 2.42), (.38*c, .38*s, 2.55), (.24*c, .24*s, 2.72), (.12*c, .12*s, 2.80)], [.045, .05, .042, .028, .012], m2, 6, L=9)
    tube([(0, 0, 2.18), (0, 0, 1.12)], .006, 'c_bc', 5, L=9)
_t = open(ICI+'/halle.py').read(); _t = _t[_t.index('\ndef toit()')+1:]; _t = _t[:_t.index("    for i in range(n):\n        a, t, nn, L = E[i]\n        for d0, d1, m in")]
_t = _t.replace('def toit()', 'def plafond()').replace("'hl_toit'", "'mq_plaf'").replace('if s > 0 else', 'if s < 0 else')
_t += '''    for i in range(n):
        a, t, nn, L = E[i]; g = L > 30; u0, u1 = L*.24, L*.80
        face(i, -.1, 4.75, 'q_bo', -.16); face(i, 7.85, 12.2, 'q_bo', -.16); face(i, 12.2, 13.25, 'q_bo2', -.16)
        for a0, a1 in (((-90, u0), (u1, 190)) if g else ((-90, 190),)): face(i, 4.75, 6.3, 'q_bo', -.16, a0, a1); face(i, 6.3, 7.85, 'q_bo', -.16, a0, a1)
        for d in (1.6, 3.2, 4.7, 7.8, 9.4, 11.0, 12.6): face(i, d-.06, d+.06, 'h_fe2', -.24)
        for u in np.arange(2.7, L, 2.7): [face(i, d0, d1, 'h_fe', -.30, u-.05, u+.05) for d0, d1 in ((0, 6.3), (6.3, 12.2), (12.2, 13.2))]
        for d in (0, 6.3): face(i, d, d+.16, 'h_fe', -.34)
        if L > 30:   # les fers de la verrière
            for u in np.arange(u0, u1+.1, 1.35 if not LOIN else 2.7): [face(i, d0, d1, 'h_fe', -.20, u-.025, u+.025) for d0, d1 in ((4.75, 6.3), (6.3, 7.85))]
            for d in (5.5, 7.05): face(i, d, d+.05, 'h_fe', -.20, u0, u1)
        for d in (15.2, 17.2): face(i, d, d+.07, 'h_fe', -.20)
        for u in np.arange(1.35, L, 1.35 if not LOIN else 2.7): face(i, 13.3, 30, 'h_fe', -.20, u-.03, u+.03)
        if not LOIN and L > 14:
            for u in np.arange(5.4, L-2, 5.4):   # les fermes en éventail, contre le mur
                p = lambda d, z: tuple(a+t*u+nn*d)+(z,)
                tube([p(.15, 4.6), p(.5, 5.9), p(1.6, 7.0), p(3.4, 7.9), p(6.3, 9.7)], .05, 'h_fe', 5, L=9); tube([p(.1, 6.4), p(3.4, 7.9)], .03, 'h_fe', 4, L=9)
'''
_c = _t[:_t.index("    for i in range(n):\n        a, t, nn, L = E[i]; g = L > 30")].replace("def plafond()", "def ciel()").replace("'mq_plaf'", "'mq_cie'")+'''    for i in range(n):
        a, t, nn, L = E[i]
        if L > 30: [face(i, d0, d1, 'q_gl', -.10, L*.24, L*.80) for d0, d1 in ((4.75, 6.3), (6.3, 7.85))]
        face(i, 13.25, 60, 'q_gl', -.10)
'''
exec(_t); exec(_c)
def tout(loin):
    global LOIN; LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; cadre_(); store(0, 'c_rg'); store(1, 'c_vt'); store(2, 'c_bu'); store(3, 'c_or2'); poissonnerie(); olives(); bar(); colonne_(); lampe_(); fontaine(); pignon(0); pignon(1); plafond(); ciel()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U] if 'MAT' in globals() else None
if __name__ == '__main__': finition('halle_in', sols={n: None for n in G.objs}, vu=('lum_mq',), r_l=.05, clair=.30)

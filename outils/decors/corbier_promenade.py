# Le Corbier, la promenade : les grandes tours de bois (une travée de loggia), les bâtiments orange à deux étages, et tout le mobilier (lampadaires, bacs, bancs, tables, parasols...)
#   python corbier_promenade.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier.py').read().split('\n# ------------------------------------------------------------------ les balcons')[0])
for n, c, k in (('vlam', '#7f9e8d', {}), ('vlamf', '#56705f', {}), ('potr', '#c23a2c', {}), ('potrf', '#8e2519', {}), ('terreau', '#33241a', {}), ('banb', '#8a5a36', dict(tex='bardage', ech=1.2)), ('banbf', '#5c3820', {}), ('fonte', '#2b2f31', {}), ('ppv', '#24664a', {}), ('bet2', '#a9a69d', dict(tex='taille', ech=1.4)), ('rouge_', '#c81f26', {}), ('blanc_', '#f4f2ea', {}), ('tis', '#b5aea4', {}), ('tisf', '#98918a', {}), ('gbleu', '#2580c8', {}), ('nrm', '#1b1c1f', {}), ('or_', '#dba53a', {}), ('volr_', '#6b655d', {}), ('vitn', '#4a5a66', {}), ('jaunp', '#e6bb22', {}), ('grbac', '#3a4048', {})):
    try: mat(n, c, **k)
    except Exception: mat(n, c)
pavé = None
# ------------------------------------------------------------------ une travée de tour : 2,7 × 3 m, la loggia creusée de 0,9 m (y : 0 au nu de la façade, 0,9 au fond)
def tours():
    w, h, d = 1.35, 3.0, .9
    G.objet(N('tf'))   # le bois, à teinter
    if LOIN: lz(-w, -w+.13, 0, d, 0, h, 'bd', 0, L=9); lz(-w, w, -.03, .05, -.12, .98, 'bd', 0, L=9)
    else:
        for i in range(6): lz(-w+.002*(i % 2), -w+.13, i*d/6+.003, (i+1)*d/6-.003, 0, h, 'bd', .004, L=9)
        lames(-w+.13, w, -.03, .03, .02, .98, 'bd', 12, .006, 4); lames(-w+.13, w, -.04, .05, -.14, .02, 'bd', 5, .006, 5)
    G.objet(N('tfo')); lz(-w, w, -.05, d, -.22, -.12, 'cr_', 0 if LOIN else .008, L=3)
    if LOIN: lz(-w+.13, w, d-.02, d, .02, h-.22, 'melf', 0, L=9)
    else:
        lz(-w+.13, w, -.06, .06, .98, 1.05, 'melf', .012, L=9); nappe([[(x, y, h-.225) for x in (-w+.13, w)] for y in (0, d)], 'crem_', vers=(0, 0, -1), L=9); lz(-w+.13, w, d-.03, d, .02, .32, 'melf', .006, L=9); lz(-w+.13, w, d-.05, d+.02, 2.45, h-.22, 'mel', .006, L=9)
        [lz(x-.04, x+.04, d-.06, d+.02, .3, 2.46, 'mel', .008, L=9) for x in (-w+.17, -.42, .44, w-.05)]; lz(-w-.02, -w+.15, -.09, .03, -.30, -.02, 'beto', .015, L=9)
    def vitre(m1, m2, m3, lampe):   # le fond vitré : les rideaux, le carreau sombre entre eux
        y = d+.015-.03; Z0, Z1 = .3, 2.46; a, b = -w+.17, w-.05
        nappe([[(x, y+.02, z) for x in (a, b)] for z in (Z0, Z1)], m2, vers=(0, -1, 0), L=9); k = 3 if LOIN else 22
        for x0, x1, m in ((a, a+.62, m1), (b-.62, b, m1), (a+.62, b-.62, m3)):
            if m: nappe([[(x0+(x1-x0)*t, y-.012*(1+math.sin(t*26))/2, z) for t in np.linspace(0, 1, k)] for z in (Z1, Z0)], m, vers=(0, -1, 0), L=9)
    for i, q in enumerate((('voile', 'cr_', None), ('fl8', 'pin', None), ('ecru', 'crem_', 'voile'), ('fl6', 'cr_', None))): G.objet(N(f'b_tf{i}')); vitre(*q, True); LAMPES[G.cur] = [(0, -.6, 2.0, .35, .3)]
    for i, q in enumerate((('voile', 'nr', None), ('ecru', 'vitn', 'ecru'), ('fl8', 'nr', None))): G.objet(N(f'tfx{i}')); vitre(*q, False)
    G.objet(N('m_tcoin')); lz(0, .95, 0, .95, -.14, h-.14, 'bd', .012, L=3)   # le coin plein
    G.objet(N('m_tcoino')); lz(-.03, .98, -.03, .98, -.22, -.13, 'cr_', .006, L=9); LOIN or [(lz(-.012, .0, x, x+.02, 0, h-.2, 'melf', 0, L=9), lz(x, x+.02, -.012, 0, 0, h-.2, 'melf', 0, L=9)) for x in np.arange(.13, .9, .16)]
    G.objet(N('tacr')); lames(-w, w, -.12, .1, 0, 1.5, 'bd', 2 if LOIN else 14, .006, 8)   # l'acrotère
    G.objet(N('tacro')); lz(-w, w, -.16, .3, 1.5, 1.58, 'zinc_', .01, L=9); lz(-w, w, -.14, .1, -.1, .02, 'melf', .01, L=9)
# ------------------------------------------------------------------ les bâtiments orange : une travée de 3,5 m, tous les étages d'un coup (y : -z du jeu)
def bas():
    w = 1.75; ang = lambda x, y, z0, z1, q, m: lz(x-q, x+q, y-q, y+q, z0, z1, m, .012, L=1.4)
    for nom, pub in (('dx', False), ('dxb', True)):
        G.objet(N(nom))
        if not pub: lames(-w, w, -2.38, -2.30, 3.48, 4.62, 'bd', 3 if LOIN else 18, .008, 3); lames(-w, w, .26, .34, 5.42, 6.50, 'bd', 3 if LOIN else 18, .008, 6)
        else:
            lames(-w, w, .14, .24, 3.55, 4.50, 'bd', 3 if LOIN else 18, .008, 3); n = 8
            for i in range(n):   # la balustrade découpée : chaque planche a son cœur et ses flancs creusés
                x = -w+(i+.5)*2*w/n; s_ = [(0, .19), (.25, .19), (.38, .13), (.52, .19), (.70, .19), (.80, .12), (.95, .12)]
                P = [(x+q, 4.50+z) for z, q in s_]+[(x-q, 4.50+z) for z, q in s_[::-1]]
                if LOIN: lz(x-.17, x+.17, .22, .27, 4.5, 5.42, 'bd', 0, L=9)
                else: m = len(P); G.add([(a, .22, b) for a, b in P]+[(a, .27, b) for a, b in P], [np.array([list(range(m))]), np.array([list(range(m, 2*m))[::-1]]), np.array([[i_, i_+m, (i_+1) % m+m, (i_+1) % m] for i_ in range(m)])], 'bd', L=9, ang=20)
        lames(-w, w, .10, .20, 8.24, 9.14, 'bd', 3 if LOIN else 18, .008, 9); ang(-w+.13, .30, 6.62 if not pub else 5.4, 8.25, .12, 'bd')
        G.objet(N(nom+'o'))
        lz(-w, w, .05, 2.45, 9.14, 9.22, 'zinc_', .01, L=3); lz(-w, w, .20, 1.6, 8.20, 8.26, 'pinf', 0, L=1.4); tube([(-w+.13, .36, 7.35), (-w+.13, 1.2, 8.15)], .055, 'melf', 4, L=9)
        if not pub:
            ang(-w, -2.2, 0, 3.2, .11, 'blanc_'); lz(-w-.17, -w+.17, -2.37, -2.03, 0, .22, 'bet2', .02, L=9); lz(-w-.15, -w+.15, -2.35, -2.05, 3.05, 3.2, 'blanc_', .02, L=9)
            lz(-w, w, -2.42, 1.6, 3.2, 3.48, 'blanc_', .012, L=.9); LOIN or [lz(-w, w, y-.02, y+.02, 3.185, 3.2, 'gris1', 0, L=9) for y in (-1.6, -.8, 0, .8)]
            lz(-w, w, -2.42, -2.26, 4.62, 4.70, 'melf', .012, L=9); lz(-w, w, .22, .38, 6.50, 6.57, 'melf', .01, L=9); lz(-w, w, .18, 1.6, 6.36, 6.46, 'blanc_', .008, L=1.4); lz(-w, w, .18, 1.6, 5.32, 5.42, 'blanc_', .008, L=1.4)
            for a, b in ((-w+.25, -.1), (.1, w-.25)):   # les volets roulants du premier : baissés, à demi
                profil([(a, 3.6), (b, 3.6), (b, 5.25), (a, 5.25)], [(0, -1.60), (0, -1.50), (.06, -1.50), (.06, -1.60)], 'melf', L=9) if False else [lz(*q, 1.46, 1.60, *r, 'melf', .01, L=9) for q, r in (((a, a+.07), (3.55, 5.25)), ((b-.07, b), (3.55, 5.25)), ((a, b), (5.05, 5.25)), ((a, b), (3.5, 3.6)))]
                z = 3.62 if a < 0 else 4.25; n = 3 if LOIN else int((5.05-z)/.075); [lz(a+.07, b-.07, 1.50+.004*(i % 2), 1.55, z+i*(5.05-z)/n, z+(i+1)*(5.05-z)/n-.008, 'volr_', .003, L=9) for i in range(n)]
                if a > 0: nappe([[(x, 1.575, q) for x in (a, b)] for q in (3.6, 4.3)], 'vitn', vers=(0, -1, 0), L=9)
            Z0, Z1 = 6.5, 8.2
        else: lz(-w, w, .16, 1.6, 4.42, 4.52, 'blanc_', .008, L=1.4); lz(-w, w, .19, .30, 5.42, 5.50, 'melf', .015, L=9); Z0, Z1 = 5.0, 8.2
        for x in (-w+.05, -.6, .6, w-.05): lz(x-.05, x+.05, 1.44, 1.60, Z0, Z1, 'mel', .01, L=1.4)
        lz(-w, w, 1.44, 1.60, Z0, Z0+.2, 'mel', .01, L=9); lz(-w, w, 1.44, 1.60, Z1-.14, Z1, 'mel', .01, L=9); pub and lz(-w, w, 1.46, 1.60, 7.1, 7.2, 'mel', .01, L=9)
        for i, (m1, m2) in enumerate((('voile', 'cr_'), ('fl8', 'pin'))):
            G.objet(N(f'b_{nom}{i}')); nappe([[(x, 1.585, z) for x in (-w, w)] for z in (Z0+.15, Z1-.1)], m2, vers=(0, -1, 0), L=9); LAMPES[G.cur] = [(0, .9, Z1-.6, .5, .3)]
            for a, b in ((-w+.1, -w+.6), (-.55, -.2), (.2, .55), (w-.6, w-.1)): k = 3 if LOIN else 16; nappe([[(a+(b-a)*t, 1.565-.012*math.sin(t*22), z) for t in np.linspace(0, 1, k)] for z in (Z1-.1, Z0+.15)], m1, vers=(0, -1, 0), L=9)
        G.objet(N('verre_'+nom)); pub or lz(-w, w, .28, .29, 6.60, 7.45, 'toi_', 0, L=9)
# ------------------------------------------------------------------ le mobilier
def fleur(x, y, z, r, m, g, nb=5):   # une tête de géranium : ses florettes
    if LOIN: boule(x, y, z, r, m, (1, 1, .75), 6, 4); return
    for i in range(nb): a = i*2.4; q = r*.6*math.sqrt(i/nb); boule(x+q*math.cos(a), y+q*math.sin(a), z+r*.25*(1-i/nb), r*.42, m, (1, 1, .7), 6, 4)
def feuil(x, y, z, r, g, n=3, m='verta'):
    for i in range(1 if LOIN else n): a = g.uniform(0, 6.3); q = g.uniform(.3, 1)*r; c, s = math.cos(a), math.sin(a); G.add([(x+q*c-r*.4*s, y+q*s+r*.4*c, z+.01), (x+q*c+r*.5*c, y+q*s+r*.5*s, z-.015), (x+q*c+r*.4*s, y+q*s-r*.4*c, z+.01), (x+q*c-r*.5*c, y+q*s-r*.5*s, z+.02)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], ('verta', 'vrt')[i % 2], L=9)
def mobilier():
    g = np.random.default_rng(7)
    G.objet(N('p_lamp')); lathe(0, 0, 0, [(.24, 0), (.24, .06), (.19, .10), (.17, .34), (.13, .42), (.10, .46), (.10, .56), (.085, .60), (.075, 2.0), (.085, 2.02), (.085, 2.08), (.065, 2.12), (.055, 4.10), (.07, 4.13), (.07, 4.2), (.035, 4.28), (.05, 4.36), (.0, 4.44)], 'vlam', F_(14, 8), L=9)
    LOIN or [tube([(.12*math.cos(a), .12*math.sin(a), .10), (.105*math.cos(a), .105*math.sin(a), .44)], .012, 'vlamf', 4, L=9) for a in np.arange(0, 6.2, pi/4)]
    for s in S2:   # la crosse, sa volute, la lanterne à quatre pans
        lisr([(0, 0, 4.0), (s*.10, 0, 4.42), (s*.45, 0, 4.72), (s*.85, 0, 4.66), (s*1.0, 0, 4.46)], .034, 'vlam', F_(8, 5), F_(7, 3)); LOIN or lisr([(s*.06, 0, 3.75), (s*.30, 0, 3.95), (s*.42, 0, 4.25), (s*.30, 0, 4.36), (s*.22, 0, 4.25)], .018, 'vlam', 6, 5)
        x = s*1.0; lathe(x, 0, 4.24, [(.30, 0), (.27, .03), (.13, .15), (.06, .17), (.05, .24)], 'vlam', 4, L=9); lathe(x, 0, 3.66, [(.0, -.05), (.05, -.03), (.12, .0), (.12, .03)], 'vlam', 4, L=9)
        for a in np.arange(pi/2*0, 6.2, pi/2): c, q = math.cos(a), math.sin(a); tube([(x+.115*c, .115*q, 3.69), (x+.245*c, .245*q, 4.25)], .014, 'vlam', 4, L=9)
    # la corbeille de géraniums, à mi-hauteur
    lathe(0, 0, 2.12, [(.10, 0), (.34, .10), (.36, .17), (.30, .17)], 'fonte', F_(14, 7), L=9)
    for i in range(12 if LOIN else 30): a, r = g.uniform(0, 6.3), .36*math.sqrt(g.uniform(.1, 1)); r = max(r, .11); x, y, z = r*math.cos(a), r*math.sin(a), 2.32+.10*g.uniform(0, 1)+(.36-r)*.3; feuil(x, y, z-.03, .08, g); fleur(x, y, z+.03, .065, ('fl1', 'fl8', 'fl1')[i % 3], g)
    LOIN or [lisr([(.33*math.cos(a), .33*math.sin(a), 2.30), (.42*math.cos(a), .42*math.sin(a), 2.22), (.44*math.cos(a), .44*math.sin(a), 2.02)], [.02, .016, .006], 'vrt', 4, 3) for a in np.arange(0, 6.2, .7)]
    G.objet(N('lum_lamp')); [lathe(s*1.0, 0, 3.69, [(.10, 0), (.225, .54), (0, .55)], 'lampe_', 4, L=9) for s in S2]
    G.objet(N('p_bac')); lathe(0, 0, 0, [(.46, 0), (.50, .03), (.50, .08), (.47, .10), (.60, .58), (.68, .60), (.72, .64), (.72, .74), (.68, .78), (.63, .78), (.60, .70), (0, .70)], 'potr', F_(28, 12), L=9); lathe(0, 0, .70, [(.60, 0), (.3, .03), (0, .04)], 'terreau', F_(14, 8), L=9); LOIN or lathe(0, 0, 0, [(.555, .40), (.585, .43), (.565, .46)], 'potrf', 28, L=9)
    for i in range(6 if LOIN else 22): a = i*.60; r = .46+.06*math.sin(i*3); feuil(r*math.cos(a), r*math.sin(a), .80, .10, g); fleur(r*math.cos(a), r*math.sin(a), .83+.04*(i % 3), .06, ('fl1', 'blanc_', 'fl8')[i % 3], g)
    G.objet(N('p_banc'))   # le banc de la station : les lattes arrondies, les pieds de bois tenus par des boulons
    for i in range(4): lz(-.85, .85, -.44+i*.112, -.44+i*.112+.095, .43+.006*abs(i-1.5), .475+.006*abs(i-1.5), 'banb', .014, L=.6)
    for i in range(3): y = .03+.035*i; z = .60+i*.125; G.add([(-.85, y, z), (.85, y, z), (.85, y+.028, z+.105), (-.85, y+.028, z+.105), (-.85, y+.035, z-.008), (.85, y+.035, z-.008), (.85, y+.063, z+.097), (-.85, y+.063, z+.097)], [np.array([[0, 1, 2, 3], [5, 4, 7, 6], [3, 2, 6, 7], [1, 0, 4, 5], [1, 5, 6, 2], [4, 0, 3, 7]])], 'banb', L=.6, ang=20, dehors=True)
    for s in S2: x = s*.66; lz(x-.05, x+.05, -.42, -.33, 0, .43, 'banbf', .012, L=9); lz(x-.05, x+.05, -.44, .06, .35, .43, 'banbf', .012, L=9); tube([(x, -.02, 0), (x, .02, .43), (x, .15, .98)], .045, 'banbf', 4, L=9); LOIN or [boule(x, -.39+i*.112, .482, .011, 'ac', (1, 1, .5), 6, 4) for i in range(4)]
    G.objet(N('p_jard'))   # la jardinière de rondins refendus et ses géraniums
    for i in range(3): [tube([(-.95, y, .09+i*.155), (.95, y, .09+i*.155)], .08, ('banb', 'banbf', 'banb')[i], F_(8, 5), L=.6) for y in (-.30, .30)]; [tube([(x, -.30, .09+i*.155), (x, .30, .09+i*.155)], .078, 'banbf', F_(8, 5), L=.6) for x in (-.92, .92)]
    lz(-.92, .92, -.3, .3, .02, .44, 'terreau', .02, L=9)
    for i in range(18 if LOIN else 60): x, y = g.uniform(-.85, .85), g.uniform(-.25, .25); z = .52+g.uniform(0, .18)*(1-abs(y)*2); feuil(x, y, z-.05, .10, g, 3); fleur(x, y, z+.02, .07, ('fl1', 'blanc_', 'fl1', 'fl8')[i % 4], g)
    G.objet(N('p_pp'))   # la table de ping-pong en béton
    lz(-1.37, 1.37, -.76, .76, .70, .765, 'ppv', .02, L=1); lz(-1.33, 1.33, -.72, .72, .64, .70, 'bet2', .01, L=1); [lz(*q, .765, .768, 'blanc_', 0, L=9) for q in ((-1.37, 1.37, -.755, -.735), (-1.37, 1.37, .735, .755), (-1.365, -1.345, -.755, .755), (1.345, 1.365, -.755, .755), (-1.36, 1.36, -.0015, .0015))]
    for s in S2: x = s*.88; G.add([(x-.14, -.48, 0), (x+.14, -.48, 0), (x+.14, .48, 0), (x-.14, .48, 0), (x-.10, -.62, .64), (x+.10, -.62, .64), (x+.10, .62, .64), (x-.10, .62, .64)], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'bet2', L=1, ang=20, dehors=True)
    lz(-.012, .012, -.90, .90, .765, .915, 'ac', .003, L=9) if LOIN else [tube([(0, -.9, z), (0, .9, z)], .006, 'ac', 4, L=9) for z in (.78, .912)]; LOIN or [tube([(0, y, .77), (0, y, .912)], .0028, 'ac', 3, L=9) for y in np.arange(-.88, .9, .05)]; [tube([(0, s*.9, .66), (0, s*.9, .93)], .016, 'fonte', 6, L=9) for s in S2]
    G.objet(N('p_kios')); lz(-.06, .06, -.06, .06, 0, 2.55, 'banbf', .014, L=9); [tube([(.55*c, .55*s, .02), (.05*c, .05*s, .62)], .035, 'banbf', 5, L=9) for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1))]; lz(-.55, .55, -.09, .09, 1.68, 2.38, 'banb', .012, L=.6); profil([(-.56, 1.67), (.56, 1.67), (.56, 2.39), (-.56, 2.39)], [(0, .09), (0, .13), (.05, .13), (.06, .09)], 'banbf', L=9)
    for i in range(4): a = -.47+i*.235; plan(a+.01, a+.225, 1.76, 2.06+.0, -.098, 'pl_aff', ((i % 4)/4+.003, (i % 4+1)/4-.003, 1-2*682/2048+.003, 1-682/2048-.003)); LOIN or boule(a+.117, -.10, 2.05, .010, ('fl8', 'fl3', 'fl7', 'fl6')[i], nu=6, nv=4)
    for s in S2: G.add([(-.72, s*.42, 2.44), (.72, s*.42, 2.44), (.72, 0, 2.78), (-.72, 0, 2.78), (-.72, s*.42, 2.40), (.72, s*.42, 2.40), (.72, 0, 2.74), (-.72, 0, 2.74)], [np.array([[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [0, 3, 7, 4], [1, 2, 6, 5]])], 'banbf', L=9, ang=20, dehors=True); LOIN or [lz(-.72+i*.16, -.72+i*.16+.15, *sorted((s*(.44-r*.11), s*(.33-r*.11))), 2.45+r*.088, 2.475+r*.088, 'banb', .004, L=9) for i in range(9) for r in range(4)]
    G.objet(N('p_pann')); [lz(s*.62-.06, s*.62+.06, -.06, .06, 0, 2.1, 'banbf', .014, L=9) or lathe(s*.62, 0, 2.1, [(.08, 0), (.08, .02), (0, .08)], 'banbf', 4, L=9) for s in S2]; lz(-.60, .60, -.04, .04, .50, 2.0, 'mel', .01, L=.6); profil([(-.57, .52), (.57, .52), (.57, 1.98), (-.57, 1.98)], [(0, .04), (0, .065), (.03, .065), (.04, .04)], 'melc', L=9)
    lettres('SKISET', 0, -.045, 1.68, .20, .014, 'blanc_', 'LiberationSans-Bold.ttf'); lettres('LOCATION', 0, -.045, .64, .085, .010, 'blanc_', 'LiberationSans-Bold.ttf'); lz(-.38, .10, -.062, -.04, 1.06, 1.24, 'blanc_', .008, L=9); G.add([(.10, -.062, .92), (.40, -.062, 1.15), (.10, -.062, 1.38), (.10, -.04, .92), (.40, -.04, 1.15), (.10, -.04, 1.38)], [np.array([[0, 1, 2]]), np.array([[3, 4, 1, 0], [4, 5, 2, 1], [5, 3, 0, 2]])], 'blanc_', L=9, ang=20)
    G.objet(N('p_poub')); tube([(0, .16, 0), (0, .16, 1.12)], .028, 'fonte', 7, L=9); lathe(0, 0, .42, [(.15, 0), (.17, .02), (.20, .52), (.215, .53), (.215, .56), (.19, .56), (.17, .06), (0, .05)], 'fl5', F_(20, 9), L=9); LOIN or (lathe(0, 0, 1.08, [(.23, 0), (.20, .05), (0, .10)], 'fonte', 18, L=9), lz(-.03, .03, .10, .20, .60, .66, 'ac', .004, L=9), lz(-.03, .03, .10, .20, .88, .94, 'ac', .004, L=9))
    G.objet(N('p_piq')); [lz(-.95, .95, -.36+i*.146, -.36+i*.146+.132, .72, .765, 'banb', .012, L=.6) for i in range(5)]; [lz(-.95, .95, s*.68-.14+i*.145, s*.68-.14+i*.145+.13, .43, .47, 'banb', .012, L=.6) for s in S2 for i in range(2)]
    for x in (-.68, .68): [tube([(x, s*.62, .02), (x, s*.22, .72)], .045, 'banbf', 4, L=9) for s in S2]; lz(x-.04, x+.04, -.80, .80, .36, .43, 'banbf', .01, L=9); lz(x-.04, x+.04, -.34, .34, .65, .72, 'banbf', .01, L=9)
    G.objet(N('p_rond')); [tube([(-1.7, 0, z), (1.7, 0, z)], .075, 'banb', F_(9, 6), L=.6) for z in (.46, .82)]; [tube([(x, s*.32, 0), (x, -s*.10, 1.0)], .065, 'banbf', F_(8, 5), L=9) for x in (-1.35, 1.35) for s in S2]; LOIN or [lathe(0, 0, 0, [(.0, 0)], 'pin', 4) for _ in ()]
    # la chaise de terrasse (à teinter), la table ronde, le parasol carré (à teinter), le parasol fermé, le canapé, la table basse, le bac gris
    G.objet(N('p_chx')); [tube([(s*.20, y, 0), (s*.185, y*.92, .44)], .015, 'blc', 6, L=9) for s in S2 for y in (-.19, .19)]; lathe(0, 0, .43, [(.225, 0), (.235, .012), (.225, .03), (.12, .024), (0, .022)], 'blc', F_(16, 8), L=9)
    lisr([(-.195, .18, .44), (-.21, .245, .72), (-.14, .285, .90), (0, .295, .935), (.14, .285, .90), (.21, .245, .72), (.195, .18, .44)], .015, 'blc', F_(6, 4), F_(5, 3)); [lisr([(x, .19, .45), (x*1.05, .25, .70), (x*.9, .288, .905-abs(x)*.25)], .010, 'blc', 4, 3) for x in ((0,) if LOIN else (-.12, -.06, 0, .06, .12))]
    G.objet(N('p_tbl')); lathe(0, 0, 0, [(.24, 0), (.22, .03), (.05, .06), (.03, .10), (.03, .70), (.10, .72)], 'fonte', F_(14, 8), L=9); lz(-.39, .39, -.39, .39, .72, .755, 'blanc_', .012, L=9); LOIN or (lathe(.12, .08, .755, [(.05, 0), (.055, .02), (.045, .02), (.04, .008), (0, .008)], 'fl7', 12, L=9), lz(-.16, -.05, -.06, .06, .755, .80, 'ac', .01, L=9), lathe(-.12, .18, .755, [(.02, 0), (.022, .14)], 'miroir', 8, L=9))
    G.objet(N('p_para'))   # 3,4 m : la toile à teinter, ses quatre pans creusés, le lambrequin
    R = 1.7; n = 2 if LOIN else 8
    for k in range(4):
        with G.at(0, 0, 0, rz=k*pi/2): nappe([[(R*t*u, -R*t, 3.30-.48*t-.06*math.sin(t*pi)*(1-u*u)) for u in np.linspace(-1, 1, n+1)] for t in np.linspace(.03, 1, n)], 'blc', vers=(0, 0, 1), L=9); nappe([[(R*t*u, -R*t, 3.285-.48*t-.06*math.sin(t*pi)*(1-u*u)) for u in np.linspace(-1, 1, n+1)] for t in np.linspace(.03, 1, n)], 'blc', vers=(0, 0, -1), L=9); nappe([[(R*u, -R-.004, z-(.02*abs(math.sin(u*9)) if z < 2.7 else 0)) for u in np.linspace(-1, 1, 2 if LOIN else 25)] for z in (2.82, 2.60)], 'blc', vers=(0, -1, 0), L=9)
    G.objet(N('p_parao')); tube([(0, 0, 0), (0, 0, 3.34)], .032, 'nrm', F_(10, 6), L=9); lathe(0, 0, 3.32, [(.05, 0), (.05, .03), (.02, .06), (0, .12)], 'laiton', 10, L=9); lz(-.32, .32, -.32, .32, 0, .09, 'bet2', .02, L=9)
    LOIN or [tube([(0, 0, 2.55), (.85*c, .85*s, 2.98), ], .010, 'nrm', 4, L=9) for c, s in ((1, 1), (-1, 1), (1, -1), (-1, -1))]; LOIN or [tube([(0, 0, 3.25), (1.68*c, 1.68*s, 2.79)], .012, 'nrm', 4, L=9) for c, s in ((1, 1), (-1, 1), (1, -1), (-1, -1))]
    G.objet(N('p_kroo')); LOIN and lz(0, .01, 0, .01, 2.7, 2.71, 'rouge_', 0, L=9)
    for k in range(4):
        with G.at(0, 0, 0, rz=k*pi/2): LOIN or lettres('Kronenbourg', 0, -R-.008, 2.655, .115, .003, 'blanc_', 'LiberationSerif-BoldItalic.ttf')
    G.objet(N('p_ferm')); T_ = np.linspace(0, 2*pi, F_(49, 13)); nappe([[(r*(1+.16*pl*math.cos(t*8))*math.cos(t), r*(1+.16*pl*math.cos(t*8))*math.sin(t), z) for t in T_] for r, z, pl in ((.03, 3.0, 0), (.09, 2.75, .6), (.13, 2.2, 1), (.10, 1.86, .5), (.17, 1.45, 1), (.22, .98, 1))], 'blc', vers='dehors', L=9)
    G.objet(N('p_fermo')); tube([(0, 0, 0), (0, 0, 3.08)], .03, 'nrm', F_(9, 5), L=9); boule(0, 0, 3.1, .045, 'laiton', nu=9, nv=6); lathe(0, 0, 1.84, [(.115, 0), (.12, .02), (.115, .04)], 'blanc_', 14, L=9); lz(-.28, .28, -.28, .28, 0, .08, 'bet2', .02, L=9)
    G.objet(N('p_cana')); lz(-.39, .39, -.36, .36, .06, .20, 'nrm', .015, L=9); lz(-.38, .38, -.37, .24, .20, .38, 'tis', .05, L=.6); lz(-.38, .38, .16, .36, .34, .80, 'tis', .06, L=.6); LOIN or (lz(-.24, .10, .02, .16, .40, .70, 'fl8', .05, L=9), [tube([(-.375, y, .20), (.375, y, .20)], .008, 'tisf', 4, L=9) for y in (-.37,)])
    G.objet(N('p_bass')); [lz(-.36, .36, -.36+i*.12, -.36+i*.12+.108, .40, .43, 'nrm', .006, L=9) for i in range(6)]; [lz(x-.022, x+.022, y-.022, y+.022, 0, .40, 'nrm', .004, L=9) for x in (-.32, .32) for y in (-.32, .32)]; LOIN or ([lathe(x, y, .43, [(.025, 0), (.032, .14)], m, 9, L=9) for x, y, m in ((-.1, .05, 'or_'), (.12, -.08, 'or_'))], [lathe(x, y, .56, [(.033, 0), (.028, .025), (0, .03)], 'blanc_', 9, L=9) for x, y in ((-.1, .05), (.12, -.08))])
    G.objet(N('p_bacg')); lathe(0, 0, 0, [(1, 0)], 'grbac', 4) if False else lz(-1, 1, -.45, .45, .04, .68, 'grbac', .025, L=9); profil([(-1.02, .60), (1.02, .60), (1.02, .72), (-1.02, .72)], [(0, .45), (0, .48), (.02, .48), (.02, .45)], 'grbac', L=9); lz(-.95, .95, -.40, .40, .60, .70, 'terreau', .01, L=9)
    for i in range(22 if LOIN else 70): x, y = g.uniform(-.9, .9), g.uniform(-.36, .36); z = .76+g.uniform(0, .22)*(1-abs(y)*1.6); feuil(x, y, z-.05, .11, g, 3); fleur(x, y, z+.02, .072, ('blanc_', 'fl1', 'fl3', 'blanc_')[i % 4], g)
    G.objet(N('p_fle')); tube([(0, 0, 0), (0, 0, 2.7)], .05, 'banb', F_(9, 6), L=9); lathe(0, 0, 2.7, [(.055, 0), (0, .05)], 'banbf', 9, L=9)
    for z, s, t in ((2.36, 1, "L'OUILLON  2 h"), (2.10, -1, 'LE CHALMIEU'), (1.84, 1, 'ST-JEAN  3 h 30')): G.add([(s*q, y, z+v) for y in (-.075, -.05) for q, v in ((-.12, -.09), (.62, -.09), (.76, 0), (.62, .09), (-.12, .09))], [np.array([[0, 1, 2, 3, 4], [9, 8, 7, 6, 5]]), np.array([[i, i+5, (i+1) % 5+5, (i+1) % 5] for i in range(5)])], 'jaunp', L=9, ang=20, dehors=True); LOIN or lettres(t, s*.25, -.077, z-.035, .065, .002, 'nrm', 'LiberationSans-Bold.ttf')
    # le petit manège : le bassin (à part) et le bateau-chien (à teinter), la tête devant (-y)
    G.objet(N('p_bass0')); n = F_(48, 18); lathe(0, 0, 0, [(1.42, 0), (1.44, .04), (1.38, .08), (1.38, .32), (1.43, .35), (1.43, .40), (1.33, .42), (1.31, .36), (1.31, .12), (.64, .12), (.64, .38), (.58, .42), (.52, .42), (.50, .34), (.50, .10), (0, .10)], 'gbleu', n, L=9); lathe(0, 0, 0, [(1.37, .17), (1.41, .19), (1.41, .23), (1.37, .25)], 'blanc_', n, L=9)
    lathe(0, 0, .10, [(.22, 0), (.10, .10), (.07, .55), (.05, .95)], 'blanc_', 12, L=9); boule(0, 0, 1.12, .12, 'fl8', nu=14, nv=9); LOIN or [lisr([(0, 0, .95), (.25*c, .25*s, .80), (.42*c, .42*s, .48)], .014, 'ac', 5, 4) for c, s in [(math.cos(a), math.sin(a)) for a in np.arange(0, 6.2, pi/3)]]
    G.objet(N('m_chien')); T2 = np.linspace(0, 2*pi, F_(25, 11)); C = [(-.02, .10, .17), (.06, .20, .32), (.17, .235, .36), (.20, .22, .345), (.15, .18, .30), (.10, .15, .26)]; nappe([[(a*math.sin(t), -b*math.cos(t)*(1.06 if math.cos(t) > 0 else .95), z) for t in T2] for z, a, b in C], 'blc', vers=None or 'dehors', L=9); nappe([[(.15*u*math.sin(t), -.26*u*math.cos(t), .10) for t in T2] for u in (.02, 1)], 'nrm', vers=(0, 0, 1), L=9)
    boule(0, -.33, .36, .135, 'blc', (1, .95, .95), F_(16, 8), F_(11, 6)); boule(0, -.44, .32, .075, 'blc', (1.1, .9, .75), F_(12, 7), F_(8, 5)); boule(0, -.505, .345, .026, 'nrm', nu=8, nv=6); lz(-.13, .13, .10, .20, .10, .36, 'blc', .05, L=9)
    for s in S2: boule(s*.055, -.435, .42, .030, 'blanc_', nu=9, nv=6); boule(s*.056, -.460, .424, .014, 'nrm', nu=7, nv=5); boule(s*.145, -.31, .36, .06, 'nrm', (.42, .8, 1.7), 9, 7)
    lisr([(-.05, -.50, .30), (0, -.515, .285), (.05, -.50, .30)], .006, 'nrm', 4, 4); tube([(0, .20, .22), (0, .33, .40)], .025, 'blc', 6, L=9); lisr([(-.075, -.10, .30), (0, -.12, .36), (.075, -.10, .30)], .012, 'ac', 5, 6)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; tours(); bas(); mobilier()
tout(False); tout(True)
VU = [n for n in G.objs if n.startswith(('verre', 'lum_', 'p_kroo'))]
finition('promenade', sols={n: (0. if n.startswith(('p_', 'm_chien')) else None) for n in G.objs}, vu=VU, r_l=.05, clair=.12)

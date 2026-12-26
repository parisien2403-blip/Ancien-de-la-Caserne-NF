# Le Corbier, la piscine et son parc de loisirs : la margelle et ses goulottes, les murets et leurs vitres, les plots, les transats, les drapeaux, et tous les jeux gonflables du toit
#   python corbier_piscine.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_promenade.py').read().split('\n# ------------------------------------------------------------------ une travée de tour')[0])
for n, c, k in (('gr', '#e2342c', {}), ('gj', '#f6c21a', {}), ('go', '#f08a1c', {}), ('gv', '#3cab48', {}), ('gb', '#2468cc', {}), ('gvi', '#7a3fb0', {}), ('gir', '#f3a62a', {}), ('girt', '#b9521c', {}), ('plo', '#eef1f0', {}), ('margp', '#b9b4a8', dict(tex='taille', ech=1.1)), ('enduit', '#ece6da', dict(tex='taille', ech=2.2)), ('rose_', '#f07aa6', {}), ('bfl', '#1c3f9e', {}), ('vfl', '#1c8a42', {}), ('jfl', '#f4cf2a', {}), ('filt', '#23272a', {}), ('bardo', '#5a4a40', {})):
    mat(n, c, **k)
cs = lambda a: (math.cos(a), math.sin(a))
def boudin(P, r, m, nu=None, sub=None): lisr(P, r, m, nu or F_(14, 7), sub or F_(5, 2))
def bassin():
    G.objet(N('p_goul'))   # un mètre de bord : la grille blanche de la goulotte, puis la margelle de pierre arrondie (l'eau est devant, -y)
    lz(-.5, .5, .0, .06, -.14, .07, 'blanc_', .01, L=9); lz(-.5, .5, .06, .30, -.02, .03, 'nrm', 0, L=9); lz(-.5, .5, .29, .32, -.02, .08, 'blanc_', .004, L=9)
    LOIN and lz(-.5, .5, .06, .29, .03, .066, 'plo', 0, L=9); LOIN or [lz(-.5+i*.05+.007, -.5+(i+1)*.05-.007, .055, .295, .045, .070, 'plo', .004, L=9) for i in range(20)]
    for i in range(2): lz(-.5+i*.5+.004, i*.5-.004, .32, .92, -.05, .10, 'margp', 0 if LOIN else .025, L=1.1)
    lz(-.5, .5, -.012, .0, -.16, .04, 'gbleu', 0, L=9)
    G.objet(N('p_gcoin')); lz(.0, .92, .0, .92, -.05, .10, 'margp', .025, L=1.1); lz(-.01, .32, -.01, .32, -.05, .072, 'plo', .004, L=9); LOIN or [lz(.02, .30, .02+i*.05, .02+i*.05+.030, .072, .080, 'blanc_', .003, L=9) for i in range(6)]
    G.objet(N('p_ligne'))   # un mètre de ligne d'eau : les flotteurs rouges et blancs, sur leur câble
    n = 3 if LOIN else 9; tube([(-.5, 0, .02), (.5, 0, .02)], .008, 'ac', 4, L=9)
    for i in range(n): x = -.5+(i+.5)/n; lisr([(x-.42/n, 0, .02), (x-.30/n, 0, .02), (x+.30/n, 0, .02), (x+.42/n, 0, .02)], [.02, .062, .062, .02], 'gr' if i % 3 == 0 else 'blanc_', F_(10, 5), 1)
    G.objet(N('p_plot')); G.add([(-.27, -.34, 0), (.27, -.34, 0), (.27, .28, 0), (-.27, .28, 0), (-.27, -.40, .50), (.27, -.40, .50), (.27, .26, .62), (-.27, .26, .62)], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]])], 'blanc_', L=9, ang=20, dehors=True)
    G.add([(-.25, -.39, .508), (.25, -.39, .508), (.25, .24, .625), (-.25, .24, .625)], [np.array([[0, 1, 2, 3]])], 'gbleu', L=9); LOIN or [tube([(s*.24, -.38, .40), (s*.24, -.46, .40)], .012, 'ac', 5, L=9) for s in S2]; LOIN or tube([(-.24, -.46, .40), (.24, -.46, .40)], .014, 'ac', 6, L=9)
    LOIN or lz(-.27, .27, .28, .50, .20, .25, 'plo', .012, L=9)
    G.objet(N('p_ech'))   # l'échelle : les deux crosses d'inox, ses marches dans l'eau
    for s in S2: boudin([(s*.24, .62, .08), (s*.24, .60, .62), (s*.24, .38, .86), (s*.24, .08, .80), (s*.24, -.08, .52), (s*.24, -.10, .0), (s*.24, -.10, -.35)], .021, 'ac', F_(9, 5)); lathe(s*.24, .62, .09, [(.055, 0), (.05, .02), (.022, .03)], 'ac', 10, L=9)
    [lz(-.23, .23, -.15, -.06, z, z+.03, 'plo', .008, L=9) for z in (-.02, -.26)]
    G.objet(N('p_bache')); lathe_y0(0, 0, 0, [(.0, -2.3), (.05, -2.3), (.05, -2.2), (.36, -2.2), (.40, -2.17), (.42, 0), (.40, 2.17), (.36, 2.2), (.05, 2.2), (.05, 2.3), (0, 2.3)], 'gbleu')
    if not LOIN: [lathe_y0(0, 0, 0, [(.412, y), (.424, y+.02), (.412, y+.04)], 'plo') for y in np.arange(-2.05, 2.1, .41)]
    for s in S2: [tube([(sx*.30, s*2.28, -.45), (0, s*2.28, .02)], .025, 'ac', 6, L=9) for sx in S2]; tube([(-.34, s*2.28, -.44), (.34, s*2.28, -.44)], .022, 'ac', 6, L=9)
    LOIN or (lathe(0, -2.36, 0, [(0, 0)], 'ac', 4) if False else boudin([(.16*c, -2.38, .16*s_) for c, s_ in map(cs, np.linspace(0, 2*pi, 13))], .014, 'fonte', 6, 2))
    G.objet(N('p_tunn'))   # le sas de plexiglas, par où l'on entre dans l'eau l'hiver (x : vers l'eau)
    A = np.linspace(0, pi, F_(17, 8))
    for x in (-1.5, 0, 1.5, 3.0, 4.5): boudin([(x, 1.42*c, 1.42*s_) for c, s_ in map(cs, A)], .035, 'vlam', F_(8, 4), 1)
    [tube([(-1.5, 1.42*c, 1.42*s_), (4.5, 1.42*c, 1.42*s_)], .018, 'vlam', 5, L=9) for c, s_ in map(cs, (0, pi/4, pi/2, 3*pi/4, pi))]
    G.objet(N('verre_tunn')); nappe([[(x, 1.42*c, 1.42*s_) for c, s_ in map(cs, A)] for x in (-1.5, 4.5)], 'toi_', vers='dehors', L=9)
    G.objet(N('p_pat'))   # la pataugeoire ronde : la margelle de mosaïque, le petit jet
    lathe(0, 0, 0, [(2.45, 0), (2.42, .14), (2.34, .18), (2.06, .18), (2.0, .14), (2.0, .02)], 'margp', F_(40, 24), L=1.1, ferme=False); lathe(0, 0, 0, [(2.20, .182), (2.12, .188), (2.04, .182)], 'gbleu', F_(40, 24), L=9, ferme=False)
    lathe(0, 0, 0, [(.34, .02), (.30, .24), (.14, .30), (.09, .55), (.26, .62), (.28, .66), (0, .68)], 'blanc_', F_(20, 10), L=9)
def bords():
    w = 1.2
    G.objet(N('p_muret')); lz(-w, w, -.15, .15, 0, .76, 'enduit', .01, L=2.2); lz(-w, w, -.23, .23, .76, .85, 'margp', .02, L=1.1); LOIN or lz(-w, w, -.215, .215, .745, .76, 'bet2', 0, L=9)
    lz(-w-.035, -w+.035, -.035, .035, .85, 2.86, 'ac', .006, L=9); lz(-w-.08, -w+.08, -.08, .08, .85, .865, 'ac', .004, L=9); lz(-w, w, -.022, .022, 2.82, 2.86, 'ac', .008, L=9); lz(-w, w, -.018, .018, .93, .96, 'ac', .005, L=9)
    LOIN or [lz(-w+.03, -w+.075, -.02, .02, z, z+.06, 'fonte', .004, L=9) for z in (1.3, 2.4)]
    G.objet(N('verre_mur')); lz(-w+.05, w-.02, -.006, .006, .97, 2.81, 'toi_', 0, L=9)
    G.objet(N('p_paroi')); lz(-w, w, 0, .30, -4.3, 0, 'beto', 0, L=1.4)   # la paroi de béton coffré : les joints, les trous de banche, la barbacane
    if not LOIN: [lz(-w, w, -.010, .0, z, z+.02, 'bet2', .003, L=9) for z in (-1.2, -2.4)]; [boule(x, -.004, z, .028, 'gris1', (1, .3, 1), 8, 5) for x in (-.6, .6) for z in (-.6, -1.8, -3.0)]; lathe_y0(0, 0, -3.1, [(.04, -.08), (.055, -.08), (.055, .02)], 'gris1')
    G.objet(N('p_clot')); [tube([(x, 0, 0), (x, 0, 1.12)], .022, 'ac', 7, L=9) for x in (-1.0,)]; tube([(-1, 0, 1.12), (1, 0, 1.12)], .024, 'ac', 7, L=9); lathe(-1.0, 0, 0, [(.06, 0), (.055, .015), (.022, .02)], 'ac', 10, L=9)
    G.objet(N('verre_clot')); lz(-.95, .97, -.005, .005, .10, 1.06, 'toi_', 0, L=9)
    G.objet(N('p_plq')); lames(-w, w, -.05, .05, -3.7, .02, 'banb', 4 if LOIN else 14, .008, 6)
    G.objet(N('p_bal'))   # deux mètres de balustrade de chalet, ses planches découpées
    lz(-1.0, -.89, -.055, .055, 0, 1.12, 'banbf', .012, L=9); lathe(-.945, 0, 1.12, [(.075, 0), (.075, .02), (0, .08)], 'banbf', 4, L=9); lz(-1, 1, -.05, .05, .98, 1.05, 'banb', .014, L=.6); lz(-1, 1, -.035, .035, .10, .17, 'banbf', .01, L=.6); lz(-1, 1, -.035, .035, .82, .88, 'banbf', .01, L=.6)
    for i in range(6 if LOIN else 11):
        k = 6 if LOIN else 11; x = -.80+i*1.72/(k-1); s_ = [(.14, .066), (.32, .066), (.42, .030), (.50, .066), (.58, .030), (.68, .066), (.90, .066)]; P = [(x+q, z) for z, q in s_]+[(x-q, z) for z, q in s_[::-1]]; m = len(P)
        if LOIN: lz(x-.1, x+.1, -.012, .012, .14, .9, 'banb', 0, L=9)
        else: G.add([(a, -.014, b) for a, b in P]+[(a, .014, b) for a, b in P], [np.array([list(range(m))]), np.array([list(range(m, 2*m))[::-1]]), np.array([[j, j+m, (j+1) % m+m, (j+1) % m] for j in range(m)])], 'banb', L=.6, ang=20)
def plage():
    G.objet(N('p_trans')); [tube([(s*.30, .92, .30), (s*.30, -.28, .30), (s*.30, -.92, .30)], .018, 'blanc_', 6, L=9) for s in S2]; [tube([(s*.30, y, .30), (s*.30, y*1.03, 0)], .018, 'blanc_', 6, L=9) for s in S2 for y in (.80, -.80)]
    [tube([(s*.30, .22, .30), (s*.30, .92, .74)], .018, 'blanc_', 6, L=9) for s in S2]; LOIN or [tube([(s*.29, .72, .61), (s*.29, .80, .31)], .012, 'blanc_', 5, L=9) for s in S2]; tube([(-.30, .92, .74), (.30, .92, .74)], .018, 'blanc_', 6, L=9); tube([(-.30, -.92, .30), (.30, -.92, .30)], .018, 'blanc_', 6, L=9)
    G.objet(N('p_mata'))   # son matelas, à teinter : quatre boudins plats, le dossier relevé, le petit coussin
    for a, b, za, zb in ((-.90, -.54, .33, .33), (-.53, -.17, .33, .33), (-.16, .20, .33, .33), (.22, .55, .335, .54), (.56, .90, .55, .765)): M = 3 if LOIN else 6; nappe([[(x, a+(b-a)*t, za+(zb-za)*t+.055*(1-abs(2*t-1)**4)*(1-abs(x/.285)**6)) for x in np.linspace(-.285, .285, 3 if LOIN else 9)] for t in np.linspace(0, 1, M+1)], 'blc', vers=(0, 0, 1), L=9)
    boudin([(-.20, .80, .77), (.20, .80, .77)], .055, 'blc', F_(9, 5), 1)
    G.objet(N('p_chms'))   # la chaise haute du maître-nageur et sa bouée
    for s in S2: tube([(s*.42, -.50, 0), (s*.30, -.26, 1.62)], .035, 'blanc_', 6, L=9); tube([(s*.42, .50, 0), (s*.30, .24, 1.62), (s*.30, .34, 2.30)], .035, 'blanc_', 6, L=9); tube([(s*.30, -.28, 1.88), (s*.30, .28, 1.88)], .028, 'blanc_', 6, L=9); tube([(s*.30, -.26, 1.60), (s*.30, -.28, 1.88)], .02, 'blanc_', 5, L=9)
    lz(-.30, .30, -.28, .26, 1.60, 1.65, 'gbleu', .014, L=9); [lz(-.30, .30, .25+.02*i, .28+.02*i, 1.80+i*.17, 1.93+i*.17, 'gbleu', .008, L=9) for i in range(3)]; [tube([(-.42+.028*i, -.50+.055*i, .32*i+.05), (.42-.028*i, -.50+.055*i, .32*i+.05)], .022, 'blanc_', 5, L=9) for i in range(1, 5)]
    bouee(.0, -.44, .92, .0)
    G.objet(N('p_boue')); lz(-.05, .05, -.05, .05, 0, 1.75, 'blanc_', .012, L=9); lathe(0, 0, 1.75, [(.07, 0), (.07, .02), (0, .06)], 'gbleu', 4, L=9); bouee(0, -.10, 1.25, 0); LOIN or [lisr([(.27*c, -.17, 1.25+.27*s_), (.40*c, -.19, 1.25+.40*s_-.05)], .006, 'plo', 4, 2) for c, s_ in map(cs, (0, pi))]
    G.objet(N('p_douch')); lz(-.40, .40, -.40, .40, 0, .06, 'margp', .02, L=1.1); boudin([(0, .24, 0), (0, .24, 1.95), (0, .16, 2.20), (0, -.02, 2.22)], .026, 'ac', F_(9, 5)); lathe(0, -.04, 2.12, [(.085, 0), (.08, .03), (.02, .09)], 'ac', 14, L=9); LOIN or (lathe_y0(0, .20, 1.05, [(.035, -.03), (.04, .0), (.0, .03)], 'fl8'), lathe(0, 0, .06, [(.09, 0), (.08, .008), (0, .008)], 'ac', 12, L=9))
    G.objet(N('p_abri'))   # l'abri du coin : quatre poteaux, le toit de bardeaux, le banc, les casiers de serviettes
    for sx in S2:
        for y in (-1.3, 1.3): lz(sx*1.7-.06, sx*1.7+.06, y-.06, y+.06, 0, 2.45, 'banbf', .014, L=9)
        LOIN or [tube([(sx*1.7, y*1.3, 1.9), (sx*1.15, y*1.3, 2.42)], .035, 'banbf', 4, L=9) for y in S2]
    [lz(-1.95, 1.95, y-.05, y+.05, 2.40, 2.54, 'banbf', .012, L=9) for y in (-1.3, 1.3)]; toitb(2.1, 1.75, 2.52, .85); lz(-1.55, 1.55, .85, 1.25, .40, .46, 'banb', .012, L=.6); lames(-1.64, 1.64, 1.27, 1.32, .0, 2.4, 'banb', 4 if LOIN else 16, .006, 3)
    [lz(x-.03, x+.03, .88, 1.22, 0, .40, 'banbf', .008, L=9) for x in (-1.4, 0, 1.4)]; LOIN or [lz(x, x+.30, 1.17, 1.26, 1.62-.0, 1.72+.05*(i % 2), ('gr', 'blanc_', 'gbleu', 'gj', 'blanc_', 'gv')[i], .03, L=9) for i, x in enumerate(np.linspace(-1.5, 1.1, 6))]; lz(-1.6, 1.6, .98, 1.27, 1.57, 1.61, 'banb', .008, L=.6)
    G.objet(N('p_mat')); lathe(0, 0, 0, [(.16, 0), (.16, .12), (.075, .16), (.055, 5), (.035, 9.9)], 'ac', F_(12, 6), L=9); boule(0, 0, 9.95, .08, 'laiton', nu=12, nv=8); LOIN or tube([(.07, 0, .9), (.05, 0, 9.7)], .006, 'plo', 3, L=9)
    drap = lambda u, v: (.05+u*1.75, .16*math.sin(u*7.5+v*.8)*u**.6, 8.45+v*1.15-.16*u*u-.05*math.sin(u*6))
    for nom, C in (('fr', ('bfl', 'blanc_', 'fl8')), ('it', ('vfl', 'blanc_', 'fl8')), ('eu', ('bfl',)*3)):
        G.objet(N('p_d'+nom))
        for i, m in enumerate(C):
            for s in S2: nappe([[(lambda q: (q[0], q[1]+s*.003, q[2]))(drap(u, v)) for u in np.linspace(i/3, (i+1)/3, F_(7, 3))] for v in np.linspace(0, 1, F_(5, 3))], m, vers=(0, s, 0), L=9)
        if nom == 'eu':
            for s in S2:
                for a in np.arange(0, 6.2, pi/6): c, q = cs(a); P = drap(.5+.17*c, .5+.27*q); boule(P[0], P[1]+s*.006, P[2], .045, 'jfl', (1, .15, 1), 5, 3)
    G.objet(N('p_fan')); n = 4 if LOIN else 8; fl = lambda t: -.16*(1-(2*t-1)**2)
    tube([(-1+2*t, 0, fl(t)) for t in np.linspace(0, 1, n+1)], .006, 'plo', 4, L=9)
    for i in range(n): t0, t1 = (i+.12)/n, (i+.88)/n; G.add([(-1+2*t0, 0, fl(t0)), (-1+2*t1, 0, fl(t1)), (-1+t0+t1, .02*(i % 3-1), fl((t0+t1)/2)-.30)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], ('gr', 'gj', 'gb', 'gv')[i % 4], L=9)
def bouee(x, y, z, a):
    for i in range(8): A = np.linspace(i*pi/4, (i+1)*pi/4, 3 if LOIN else 6); boudin([(x+.24*c, y, z+.24*s_) for c, s_ in map(cs, A)], .062, 'gr' if i % 2 else 'blanc_', F_(10, 6), 1)
def toitb(a, b, z, h):   # deux pans de bardeaux (faîte le long de x)
    for s in S2:
        if LOIN: G.add([(-a, s*b, z), (a, s*b, z), (a, 0, z+h), (-a, 0, z+h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'bardo', L=9); continue
        r = max(4, int(math.hypot(b, h)/.20)); g = np.random.default_rng(3)
        for j in range(r):
            t0, t1 = j/r, (j+1.15)/r; k = max(3, int(2*a/.21))
            for i in range(k):
                x0 = -a+(i+(j % 2)*.5-.25)*2*a/k; x0, x1 = max(-a, x0+.006), min(a, x0+2*a/k-.006); d = g.uniform(0, .012)
                if x1 > x0: y0, z0, y1, z1 = s*b*(1-t0), z+h*t0+.035+d, s*b*(1-min(1, t1)), z+h*min(1, t1)+.012; G.add([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), (x0, y0, z0-.028), (x1, y0, z0-.028)], [np.array([[0, 1, 2, 3], [4, 5, 1, 0]] if s < 0 else [[3, 2, 1, 0], [0, 1, 5, 4]])], ('bardo', 'melf', 'bardo')[int(g.integers(3))], L=9)
        G.add([(-a, s*b, z), (a, s*b, z), (a, 0, z+h), (-a, 0, z+h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'banbf', L=9)
    boudin([(-a, 0, z+h+.02), (a, 0, z+h+.02)], .05, 'melf', 8, 1)
def jeux():
    global F_; F0 = F_; F_ = (lambda a, b: a if not LOIN else max(b, int(a*.62))) if not MOB else F0   # (les gonflables sont grands : de loin aussi, ils restent ronds)
    g = np.random.default_rng(9)
    G.objet(N('p_gir'))   # la grande girafe gonflable : les boudins de vinyle, les taches cousues, la crinière, les cils
    C0, R0 = np.array((0, 0, 3.0)), np.array((1.95, 1.08, 1.12)); boule(*C0, 1, 'gir', tuple(R0), F_(32, 14), F_(20, 9))
    for x, y in ((-1.15, -.62), (1.05, -.62), (-1.15, .62), (1.05, .62)): lisr([(x*.92, y*.9, 2.7), (x, y, 1.6), (x*1.04, y*1.06, .9), (x*1.04, y*1.06, .34)], [.50, .42, .36, .36], 'gir', F_(16, 8), F_(5, 2)); lathe(x*1.04, y*1.06, 0, [(.46, 0), (.50, .10), (.48, .30), (.36, .38)], 'girt', F_(18, 9), L=9)
    COU = [(1.15, 0, 3.55), (1.62, 0, 4.5), (1.98, 0, 5.7), (2.22, 0, 6.9), (2.36, 0, 7.55)]; RC = [.82, .62, .50, .44, .46]; lisr(COU, RC, 'gir', F_(20, 9), F_(6, 3))
    boule(2.62, 0, 7.78, .58, 'gir', (1.05, .88, .88), F_(22, 10), F_(14, 7)); boule(3.18, 0, 7.58, .44, 'gir', (1.25, .92, .80), F_(20, 9), F_(12, 6)); boule(3.48, 0, 7.52, .30, 'girt', (.9, 1.15, .85), F_(16, 8), F_(10, 5))
    for s in S2:
        lisr([(2.40, s*.24, 8.2), (2.34, s*.28, 8.62)], [.10, .08], 'gir', F_(9, 5), 2); boule(2.33, s*.29, 8.74, .17, 'girt', nu=F_(12, 7), nv=F_(8, 5)); lisr([(2.32, s*.44, 7.98), (2.18, s*.78, 8.10), (2.10, s*1.02, 8.0)], [.10, .17, .03], 'gir', F_(10, 5), F_(4, 2))
        boule(2.92, s*.43, 8.02, .16, 'blanc_', nu=F_(12, 7), nv=F_(8, 5)); boule(3.0, s*.52, 8.03, .085, 'nrm', nu=8, nv=6); LOIN or [tube([(2.92+.13*math.cos(a), s*.50, 8.12+.05*math.sin(a)), (2.94+.24*math.cos(a), s*.62, 8.20+.10*math.sin(a))], .014, 'nrm', 4, L=9) for a in (.3, .9, 1.5, 2.1)]; boule(3.66, s*.13, 7.60, .035, 'nrm', nu=7, nv=5)
    LOIN or lisr([(3.40, -.36, 7.42), (3.68, -.16, 7.36), (3.72, 0, 7.35), (3.68, .16, 7.36), (3.40, .36, 7.42)], .018, 'nrm', 5, 4)
    n = 7 if LOIN else 13; [boule(.62+1.42*t, 0, 4.15+3.7*t, .20, 'girt', (.75, .55, 1), F_(10, 6), F_(7, 4)) for t in np.linspace(0, 1, n)]
    lisr([(-1.85, 0, 3.4), (-2.30, 0, 3.1), (-2.40, 0, 2.3)], [.10, .08, .07], 'gir', F_(8, 5), F_(4, 2)); boule(-2.41, 0, 2.1, .20, 'girt', (.8, .8, 1.3), F_(10, 6), 7)
    P = []   # les taches : réparties sur le corps, puis en spirale sur le cou
    for i in range(400):
        u = g.normal(size=3); u /= np.linalg.norm(u); q = C0+u*R0
        if u[2] < -.72 or (q[0] > .55 and u[2] > .45) or any(np.linalg.norm(q-p) < .62 for p in P): continue
        P.append(q); boule(*(C0+u*R0*.95), 1, 'girt', (.29, .19, .20) if abs(u[1]) < .55 else (.30, .085, .27), F_(12, 6), F_(8, 4))
    for i in range(11): t = .10+i*.08; a = i*2.4; k = min(3, int(t*4)); f = t*4-k; c = np.array(COU[k])*(1-f)+np.array(COU[k+1])*f; r = RC[k]*(1-f)+RC[k+1]*f; boule(c[0]+r*.93*math.cos(a)*.95, r*.93*math.sin(a), c[2]-r*.3*math.cos(a), .155, 'girt', (1, 1, 1.25), F_(10, 6), F_(7, 4))
    G.objet(N('p_arche'))   # l'entrée : deux troncs, la planche gravée
    for s in S2: lathe(s*2.5, 0, 0, [(.17, 0), (.15, .4), (.135, 3.5), (.0, 3.62)], 'banb', F_(12, 6), L=.6); LOIN or [lathe(s*2.5, 0, z, [(.155, 0), (.165, .03), (.155, .06)], 'fonte', 12, L=9) for z in (.35, 2.55)]; tube([(s*2.5, 0, 2.2), (s*1.85, 0, 2.75)], .055, 'banbf', 6, L=9)
    [lz(-2.75, 2.75, -.05+.004*i, .04, 2.74+i*.24, 2.74+(i+1)*.24-.008, 'banb', .012, L=.6) for i in range(3)]; lettres('PARC DE LOISIRS', 0, -.055, 2.98, .34, .03, 'jfl', 'LiberationSans-Bold.ttf'); LOIN or lettres('Bienvenue', 0, -.055, 2.80, .13, .02, 'blanc_', 'LiberationSerif-BoldItalic.ttf'); LOIN or [boule(s*2.55, -.055, z, .018, 'ac', nu=7, nv=5) for s in S2 for z in (2.86, 3.34)]
    G.objet(N('p_mais'))   # la maisonnette : les planches à teinter
    for s in S2: lames(-.70, .70, s*.70-.03, s*.70+.03, .06, 1.30, 'blc', 3 if LOIN else 9, .008, 5) if s > 0 else [lames(a, b, -.73, -.67, z0, z1, 'blc', 1 if LOIN else k, .008, 5) for a, b, z0, z1, k in ((-.70, -.42, .06, 1.30, 2), (.02, .70, .06, .58, 4), (.02, .16, .58, 1.06, 1), (.58, .70, .58, 1.06, 1), (-.42, .70, 1.06, 1.30, 7))]
    for s in S2:
        with G.at(s*.70, 0, 0, rz=pi/2): lames(-.67, .67, -.03, .03, .06, 1.30, 'blc', 3 if LOIN else 8, .008, 6)
        G.add([(-.72, s*.71, 1.30), (.72, s*.71, 1.30), (0, s*.71, 1.86)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'blc', L=9)
    G.objet(N('p_maiso')); lz(-.78, .78, -.78, .78, 0, .06, 'banbf', .01, L=9)
    with G.at(0, 0, 0, rz=pi/2): toitb(.92, .95, 1.22, .74)
    profil([(-.42, .06), (.02, .06), (.02, 1.06), (-.42, 1.06)], [(0, .72), (0, .77), (.05, .77), (.05, .72)], 'blanc_', L=9); profil([(.16, .58), (.58, .58), (.58, 1.06), (.16, 1.06)], [(0, .72), (0, .77), (.045, .77), (.045, .72)], 'blanc_', L=9); lz(.35, .39, -.76, -.72, .60, 1.04, 'blanc_', .004, L=9); lz(-.66, .66, -.66, .66, .06, .08, 'banb', 0, L=9)
    LOIN or [(lz(.14, .60, -.88, -.74, .46, .57, 'banbf', .01, L=9), [boule(.19+i*.062, -.81, .60+.03*(i % 2), .045, ('fl8', 'jfl', 'fl1')[i % 3], nu=7, nv=5) for i in range(7)])]; LOIN or [boule(s*.035, -.735, 1.56, .055, 'gr', (1, .35, 1), 9, 6) for s in S2]+[G.add([(-.085, -.735, 1.545), (0, -.735, 1.43), (.085, -.735, 1.545)], [np.array([[0, 1, 2]])], 'gr', L=9)]
    G.objet(N('p_tobo'))   # le petit toboggan : l'échelle, la rampe rose qui se couche au bout
    PR = [(0, .55, 1.45), (0, .15, 1.42), (0, -.55, .92), (0, -1.25, .42), (0, -1.75, .22), (0, -2.05, .20)]; T_ = np.linspace(0, len(PR)-1, F_(17, 7)); q = lambda t: [np.interp(t, range(len(PR)), [p[k] for p in PR]) for k in (1, 2)]
    nappe([[(x, q(t)[0], q(t)[1]+(.0 if abs(x) < .24 else .16)) for x in (-.31, -.29, -.23, 0, .23, .29, .31)] for t in T_], 'rose_', vers=(0, 0, 1), L=9); nappe([[(x, q(t)[0], q(t)[1]-.02+(.0 if abs(x) < .24 else .16)) for x in (-.32, -.27, .27, .32)] for t in T_], 'rose_', vers=(0, 0, -1), L=9)
    for s in S2: tube([(s*.27, .55, 1.40), (s*.32, 1.05, 0)], .028, 'gb', 7, L=9); tube([(s*.27, .10, 1.36), (s*.30, .0, 0)], .028, 'gb', 7, L=9); boudin([(s*.29, .62, 1.30), (s*.30, .62, 1.95), (s*.30, .35, 2.05), (s*.30, .05, 1.85), (s*.30, -.05, 1.52)], .022, 'gb', 7, 4)
    [tube([(-.27-.012*(5-i), .55+.09*(5-i), .25*i+.12), (.27+.012*(5-i), .55+.09*(5-i), .25*i+.12)], .020, 'gj', 6, L=9) for i in range(5)]
    G.objet(N('p_arcen'))   # l'arc-en-ciel gonflable : cinq boudins, le soleil qui rit, le matelas
    for r, m in ((3.2, 'gr'), (2.76, 'go'), (2.32, 'gj'), (1.88, 'gv'), (1.44, 'gb')): boudin([(r*c, 0, .45+r*s_*1.02) for c, s_ in map(cs, np.linspace(0, pi, F_(25, 11)))], .245, m, F_(14, 7), 1)
    [boudin([(-3.35, y, .27), (3.35, y, .27)], .27, m, F_(14, 7), F_(3, 1)) for y, m in ((-2.0, 'gb'), (-1.5, 'gj'), (-1.0, 'gb'), (-.5, 'gj'), (0, 'gb'), (.5, 'gj'))]; [boudin([(s*3.45, -2.2, .34), (s*3.45, .75, .34)], .34, 'gr', F_(14, 7), 1) for s in S2]; [boule(s*3.45, y, .34, .36, 'gj', nu=F_(12, 7), nv=F_(8, 5)) for s in S2 for y in (-2.2, .75)]
    boule(0, 0, 4.85, .95, 'gj', (1, .42, 1), F_(28, 12), F_(16, 8))
    for i in range(12): c, s_ = cs(i*pi/6); lisr([(1.0*c, 0, 4.85+1.0*s_), (1.26*c, 0, 4.85+1.26*s_), (1.55*c, 0, 4.85+1.55*s_)], [.20, .15, .02], 'go', F_(10, 5), 2)
    for s in S2: boule(s*.30, -.37, 5.05, .11, 'nrm', (.8, .5, 1.2), F_(10, 6), 7); boule(s*.52, -.31, 4.70, .13, 'go', (1, .4, 1), F_(10, 6), 7); LOIN or boule(s*.30-.02, -.425, 5.10, .03, 'blanc_', nu=6, nv=4)
    boudin([(.42*c, -.40+.03*abs(c), 4.72+.32*s_) for c, s_ in map(cs, np.linspace(pi+.25, 2*pi-.25, 9))], .035, 'gr', 7, 1)
    G.objet(N('p_tobg'))   # le grand toboggan gonflable vert et jaune : les pistes en boudins, les flancs, les deux tours
    Z = lambda y: .55+2.35*max(0, min(1, (y+2.6)/3.6))**1.15
    Y = np.linspace(-2.6, 1.0, F_(17, 7))
    for i, x in enumerate(np.linspace(-1.0, 1.0, 6)): boudin([(x, y, Z(y)-.18) for y in Y], .215, ('gj', 'gv')[i % 2], F_(12, 6), 1)
    for s in S2:
        boudin([(s*1.42, y, Z(y)+.22) for y in Y], .30, 'gv', F_(14, 7), 1); boudin([(s*1.42, y, Z(y)-.28) for y in Y], .30, 'gj', F_(14, 7), 1); nappe([[(s*1.55, y, z*(Z(y)-.2)) for y in Y] for z in (0, 1)], 'gb', vers=(s, 0, 0), L=9)
        lathe(s*1.42, 1.45, 0, [(.42, 0), (.46, .15), (.40, .3), (.44, 1.2), (.40, 2.2), (.44, 3.2), (.40, 4.1), (.34, 4.2)], 'gv', F_(20, 9), L=9); boule(s*1.42, 1.45, 4.5, .44, 'gj', nu=F_(18, 9), nv=F_(12, 6)); boudin([(s*1.42, -2.75, .3), (s*1.42, -3.7, .3)], .32, 'gr', F_(14, 7), 1); boule(s*1.42, -3.7, .3, .34, 'gj', nu=F_(12, 7), nv=8)
    boudin([(-1.35, 1.5, 4.0), (0, 1.5, 4.35), (1.35, 1.5, 4.0)], .30, 'gr', F_(14, 7), F_(6, 3)); [boudin([(-1.1, 1.1+i*.28, 2.72-i*.02), (1.1, 1.1+i*.28, 2.72-i*.02)], .16, 'gb', F_(10, 5), 1) for i in range(3)]; nappe([[(x, 1.85, z) for x in (-1.5, 1.5)] for z in (0, 2.8)], 'gb', vers=(0, 1, 0), L=9); [boudin([(-1.05, 1.98, .35+i*.42), (1.05, 1.98, .35+i*.42)], .13, ('gj', 'gr')[i % 2], F_(9, 5), 1) for i in range(6)]
    [boudin([(-1.15, -2.95-.42*i, .20), (1.15, -2.95-.42*i, .20)], .22, ('gb', 'gj')[i % 2], F_(12, 6), 1) for i in range(3)]
    G.objet(N('p_tramp'))   # le carré des trampolines : quatre toiles, les bourrelets, les perches, le filet
    a, b, h = 2.8, 2.3, .72
    for sx in S2:
        for sy in S2: x0, x1 = sorted((sx*.22, sx*(a-.22))); y0, y1 = sorted((sy*.22, sy*(b-.22))); n = 2 if LOIN else 7; nappe([[(x0+(x1-x0)*u, y0+(y1-y0)*v, h-.02-.09*math.sin(u*pi)*math.sin(v*pi)) for u in np.linspace(0, 1, n)] for v in np.linspace(0, 1, n)], 'nrm', vers=(0, 0, 1), L=9)
    for y in (-b, 0, b): lz(-a-.1, a+.1, y-.22 if y else -.22, y+.22, h-.03, h+.06, 'gb' if y else 'gr', .04, L=9)
    for x in (-a, 0, a): lz(x-.22, x+.22, -b-.1, b+.1, h-.035, h+.055, 'gb' if x else 'gr', .04, L=9)
    [tube([(x, y, 0), (x, y, h-.03)], .04, 'ac', 7, L=9) for x in (-a, 0, a) for y in (-b, 0, b)]; LOIN or [tube([(x, s*b, .08), (x+a, s*b, .08)], .028, 'ac', 6, L=9) for x in (-a, 0) for s in S2]
    for x in (-a-.12, 0, a+.12):
        for y in ((-b-.12, b+.12) if x == 0 else (-b-.12, 0, b+.12)): tube([(x, y, 0), (x, y, 3.0)], .045, 'gj', F_(9, 5), L=9); boule(x, y, 3.04, .07, 'gr', nu=8, nv=6)
    A = a+.12; B = b+.12; [tube([(-A, s*B, z), (A, s*B, z)], .012, 'filt', 4, L=9) for s in S2 for z in (h+.1, 2.92)]; [tube([(s*A, -B, z), (s*A, B, z)], .012, 'filt', 4, L=9) for s in S2 for z in (h+.1, 2.92)]
    if not LOIN:
        st = .20; Z_ = np.arange(h+.1, 2.92, st)
        for s in S2: [tube([(-A, s*B, z), (A, s*B, z)], .0045, 'filt', 3, L=9) for z in Z_[1:]]; [tube([(s*A, -B, z), (s*A, B, z)], .0045, 'filt', 3, L=9) for z in Z_[1:]]; [tube([(x, s*B, h+.1), (x, s*B, 2.92)], .0045, 'filt', 3, L=9) for x in np.arange(-A+st, A, st)]; [tube([(s*A, y, h+.1), (s*A, y, 2.92)], .0045, 'filt', 3, L=9) for y in np.arange(-B+st, B, st)]
    [lz(-.45, .45, -B-.65+.28*i, -B-.37+.28*i, .24*i, .24*i+.24, 'banb', .012, L=.6) for i in range(2)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; bassin(); bords(); plage(); f0 = F_; sculpt.FIN = .5 if MOB else 1.; jeux(); globals()['F_'] = f0
tout(False); tout(True)
VU = [n for n in G.objs if n.startswith(('verre', 'p_ligne', 'p_d', 'p_fan')) and not n.startswith('p_douch')]
finition('piscine', sols={n: (0. if n.startswith(('p_trans', 'p_plot', 'p_chms', 'p_boue', 'p_douch', 'p_abri', 'p_gir', 'p_arche', 'p_mais', 'p_tob', 'p_arcen', 'p_tramp', 'p_pat', 'p_bal', 'p_muret')) and 'maiso' not in n else None) for n in G.objs}, vu=VU, r_l=.05, clair=.14)

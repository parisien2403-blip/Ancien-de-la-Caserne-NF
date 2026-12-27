# (10.585) La rue des Messageries, d'après les photos de la rue : l'arche « GARDE REPUBLICAINE » (trois boudins de brique, pieds de pierre blanche, linteau à lettres en relief) et sa grille à médaillons ;
#   l'hôtel aux briques peintes en blanc et aux carreaux bleus, la porte ronde et les œils-de-bœuf du n° 18, l'enseigne « INDIEN », la borne noire
#   python messageries.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; _s = open(os.path.dirname(os.path.abspath(__file__))+'/hauteville.py').read(); exec(_s[:_s.index("\ndef hauteville():")])
for n, c, k in (('gri', '#3a4047', {}), ('gri2', '#2a2f35', {}), ('noird', '#0d0e10', {}), ('jt', '#6b5a50', {}), ('lep', '#a3967c', {}), ('bdn1', '#b4603f', {}), ('bdn2', '#c26d49', {}), ('bdn3', '#a65639', {}), ('bpe', '#f3f1ea', {}), ('bpe2', '#e7e4db', {}), ('cbl', '#5b8fb4', {}), ('cbl2', '#8db4cb', {}), ('gbo', '#8a8f93', {}), ('gbo2', '#6c7276', {}), ('vit', '#c9d6d8', {}), ('rid', '#efe9da', {}), ('enr', '#a81f22', {}), ('enb', '#fbf6e8', {}), ('nrp', '#1a1c1f', {}), ('lai', '#c29a45', {}), ('bcp', '#f7f6f1', {}), ('ble', '#1f4a94', {})): mat(n, c, **k)
BD = ('bdn1', 'bdn2', 'bdn3'); P = 2.625/2
def cube(x0, x1, y0, y1, z0, z1, m): G.add([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x0, y1, z0), (x1, y1, z0)], [np.array([[0, 1, 2, 3], [3, 2, 5, 4], [1, 7, 5, 2], [6, 0, 3, 4]])], m, L=9)
def plan(x0, x1, y, z0, z1, m): G.add([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [np.array([[0, 1, 2, 3]])], m, L=9)
# ------------------------------------------------------------------ l'arche
R, HS, WP, HP, Z0 = 1.76, 2.95, 7.96, 7.35, .86
def rouleaux():
    for (a, b, sail, plat) in ((.0, .17, .02, 0), (.19, .40, .11, 0), (.42, .66, .07, 0), (.67, 1.0, .015, 1)):   # deux boudins, puis les briques debout, à plat
        rm = R+(a+b)/2; S_ = [(a, 0)]+([(a+.01, sail), (b-.01, sail)] if plat else [(a+(b-a)*(1-math.cos(t))/2, sail*.4+sail*.9*math.sin(t)) for t in np.linspace(.25, pi-.25, F3(6, 4, 3))])+[(b, 0)]
        def bout(q0, q1, m, K):   # un bout du boudin, le long de l'arche (q : longueur depuis le pied droit)
            Lp = HS-Z0; Q = []
            for q in np.linspace(q0, q1, K):
                L_ = pi*rm
                if q < Lp: Q.append([(R+e, -s, Z0+q) for e, s in S_])
                elif q > Lp+L_: Q.append([(-(R+e), -s, HS-(q-Lp-L_)) for e, s in S_])
                else: t = (q-Lp)/rm; Q.append([((R+e)*math.cos(t), -s, HS+(R+e)*math.sin(t)) for e, s in S_])
            nappe(Q, m, vers=(0, -1, 0), L=9)
        T = 2*(HS-Z0)+pi*rm
        if LOIN: bout(0, T, 'bdn1', 26); continue
        nappe([[(x*(R+e) if 0 else (R+e)*c, -.004, z0+(R+e)*s) for e in (a, b)] for c, s, z0 in [(1, 0, Z0)]+[(math.cos(t), math.sin(t), HS) for t in np.linspace(0, pi, 25)]+[(-1, 0, Z0)]], 'jt', vers=(0, -1, 0), L=9)
        n = round(T/.079); d = T/n; [bout(i*d+.005, (i+1)*d-.005, BD[int(NR.integers(3))], 2) for i in range(n)]
def linteau():
    z0, z1 = 5.72, 7.10; lz(-3.25, 3.25, -.24, 0, z0, z1, 'pb', .025, L=.8)
    for s in S2:
        lz(*sorted((s*1.95, s*3.25)), -.238, 0, z0-.20, z0+.03, 'pb', .015, L=.8)
        for x in (2.28, 2.80):   # les corbeaux : des rouleaux de brique, par deux
            for j in range(4): X = s*x-.19+j*.095; tube([(X+.006, -.10, z0-.30), (X+.089, -.10, z0-.30)], .115, BD[j % 3], F_(12, 7), L=9)
            lz(s*x-.20, s*x+.20, -.10, 0, z0-.41, z0-.19, 'bdn3', .01)
        [lz(*sorted((s*1.32, s*2.20)), -.275, -.20, z0+z, z0+z+.055, 'lep', .008) for z in (.80, 1.06)]; lz(*sorted((s*3.25, s*WP/2)), -.10, 0, 6.55, 7.02, 'pb', .02, L=.8)
    bande(-3.55, 3.55, [(.24, z1-.06), (.30, z1), (.46, z1+.05), (.52, z1+.09), (.52, z1+.17), (.10, z1+.25), (0, z1+.25)], 'pb2')
    lettres('GARDE', 0, -.225, z0+.76, .40, .075, 'lep', 'LiberationSans-Bold.ttf', ec=1.35); lettres('REPUBLICAINE', 0, -.225, z0+.18, .43, .075, 'lep', 'LiberationSans-Bold.ttf', ec=1.30)
def arche_():
    G.objet(N('ms_pan')); mur_arc(-WP/2, WP/2, 0, HP, 0, R, HS, 'briq', .42, 0); rouleaux(); linteau()
    for s in S2:   # le pied de pierre blanche, qui suit les boudins
        lz(*sorted((s*(R+1.0), s*WP/2)), -.05, 0, 0, Z0-.06, 'pb', .02, L=.8); lz(*sorted((s*(R+1.02), s*(WP/2-.01))), -.03, 0, Z0-.08, Z0-.005, 'pb2', .02, L=.8)
        for a, b, y in ((0, .18, .06), (.18, .41, .14), (.41, .67, .11), (.67, 1.0, .05)): lz(*sorted((s*(R+a), s*(R+b))), -y, .02 if a else .42, 0, Z0, 'pb', .03, L=.8)
    lathe(R+.25, -.34, 0, [(.13, 0), (.12, .06), (.05, .24), (.06, .27), (.045, .31), (0, .33)], 'nrp', F_(12, 7), L=9)   # le chasse-roue
    lz(-3.55, -2.95, -.03, 0, 1.55, 2.0, 'bcp', .004); LOIN or [lettres(t, -3.25, -.03, z, h, .004, 'nr', 'LiberationSans-Bold.ttf') for t, z, h in (('TERRAIN MILITAIRE', 1.83, .038), ('DÉFENSE D\'ENTRER', 1.70, .038))]
    with G.at(R+1.22, -.05, 1.75, rx=pi/2): [lathe(0, 0, z, [(0, 0), (r, 0), (r, .012), (0, .012)], m, F_(24, 12), L=9) for r, z, m in ((.20, 0, 'rg'), (.155, .013, 'ble'))]
    [G.add([(R+1.22+a*c-b*q, -.082, 1.75+a*q+b*c) for a, b in ((-.15, -.018), (.15, -.018), (.15, .018), (-.15, .018))], [np.array([[0, 1, 2, 3]])], 'rg', L=9) for c, q in ((.707, .707), (.707, -.707))]
def grille():
    G.objet(N('ms_gri')); y = .26; W = R-.02; nappe([[(x, .60, z) for x, z in ((R*math.cos(t), HS+R*math.sin(t)), (R*math.cos(t), 0))] for t in np.linspace(0, pi, 17)], 'noird', vers=(0, -1, 0), L=9)
    ha = lambda x: HS+math.sqrt(max(0, (R-.01)**2-x*x)); ZB, ZG, ZT = .50, 1.98, 2.78
    for s in S2:
        B = lambda a, b, y0, y1, z0, z1, m, e=.006: lz(*sorted((s*a, s*b)), y0, y1, z0, z1, m, e)
        B(.03, W, y, y+.05, .03, .46, 'gri'); [B(a, b, y-.022, y, .09, .40, 'gri2') or B(a+.05, b-.05, y-.035, y-.02, .14, .35, 'gri') for a, b in ((.10, .56), (.66, 1.12), (1.22, 1.66))]
        n = 15; [B(.03+(W-.03)*i/n, .03+(W-.03)*(i+1)/n-.012, y+.004*(i % 2), y+.05, ZB, ZG+.045*math.sin(pi*((i % 3)+.5)/3), 'gri' if i % 2 else 'gri2', .008) for i in range(n)]
        [B(.02, W, y-.05, y+.02, z, z+.045, 'gri', .008) for z in (.46, .60, .72)]; cube(*sorted((s*.02, s*W)), y+.045, y+.05, ZB, ZG, 'noird')
        for x in (.30, .90, 1.42):   # les motifs de méandre, au bas des tôles
            for k in (1, -1): B(x-.10*k-.012, x-.10*k+.012, y-.03, y, .80, .98, 'gri', .003); B(*sorted((x-.10*k, x)), y-.03, y, .955 if k > 0 else .80, .98 if k > 0 else .825, 'gri', .003)
        cx, cz = s*W/2, 1.46   # le médaillon : un octogone allongé, son double filet, l'écu et la grenade
        for g, r in ((1., .026), (.80, .014)): O = [(cx+u*.235*g, y-.03, cz+v*.40*g) for u, v in ((-.5, 1), (.5, 1), (1, .55), (1, -.55), (.5, -1), (-.5, -1), (-1, -.55), (-1, .55), (-.5, 1))]; tube(O, r, 'gri', F_(7, 4), L=9); LOIN or [boule(*q, r*1.5, 'gri', nu=8, nv=6) for q in O[:-1]]
        G.add([(cx+u*.12, y-.035, cz-.03+v*.16) for u, v in ((-1, .8), (1, .8), (1, -.1), (.6, -.7), (0, -1), (-.6, -.7), (-1, -.1))], [np.arange(7)[::-1][None]], 'gri', L=9); boule(cx, y-.05, cz-.04, .055, 'gri2', (1, .6, 1), 12, 8); LOIN or [tube([(cx+q*.3, y-.05, cz), (cx+q, y-.05, cz+.10), (cx+q*1.6, y-.04, cz+.19)], .012, 'gri2', 5, L=9) for q in (-.05, 0, .05)]
        LOIN or [tube([(cx+q*.05*k, y-.035, cz-.20-.03*k), (cx+q*(.05*k+.05), y-.035, cz-.15-.03*k)], .010, 'gri', 5, L=9) for q in S2 for k in range(3)]
        m = F_(16, 9); X = [.04+(W-.06)*i/m for i in range(m+1)]
        for i, x in enumerate(X): h = min(3.12+(.06 if i % 2 else 0), ha(x)-.05); tube([(s*x, y+.02, ZG-.02), (s*x, y+.02, h)], .011, 'gri', F_(6, 4), L=9); LOIN or lathe(s*x, y+.02, h-.01, [(.011, 0), (.022, .02), (0, .10)], 'gri', 6, L=9)
        [B(.02, W, y-.005, y+.045, z, z+.035, 'gri', .006) for z in (2.10, 2.24, 2.52, 2.68, ZT)]
        for x in (W*.5,): a, h = .30, .135; tube([(s*(x-a), y-.01, 2.40), (s*x, y-.01, 2.40+h), (s*(x+a), y-.01, 2.40), (s*x, y-.01, 2.40-h), (s*(x-a), y-.01, 2.40)], .014, 'gri', 6, L=9)
        [B(x-.075, x+.075, y-.02, y+.03, 2.31, 2.47, 'gri2', .01) for x in (.30, W-.24)]
        B(.0, .055, y-.03, y+.06, .02, 3.20, 'gri', .01); B(W-.05, W, y-.02, y+.06, .02, 3.0, 'gri', .01)
        for x, z, k in ((.45, 2.80, 1.), (W-.42, 2.80, 1.)): lathe(s*x, y, z, [(.02, 0), (.022, .10), (.055, .14), (.03, .24), (0, .42)], 'gri', F_(8, 5), L=9)
    lathe(0, y-.01, 3.16, [(.03, 0), (.045, .04), (.03, .08), (.075, .16), (.04, .32), (0, .56)], 'gri', F_(10, 6), L=9)
    zi = 3.55; w = math.sqrt(R*R-(zi-HS)**2)-.02; lz(-w, w, y, y+.06, zi, zi+.05, 'gri', .008); m = F_(26, 13)   # le tympan fixe
    for i in range(1, m): x = -w+2*w*i/m; tube([(x, y+.03, zi-.10), (x, y+.03, ha(x)-.01)], .011, 'gri', F_(6, 4), L=9)
    lz(-.24, .24, y-.05, y+.04, zi-.10, zi+.30, 'gri2', .012); lz(-.17, .17, y-.065, y-.05, zi+.14, zi+.20, 'gri', .004)
# ------------------------------------------------------------------ l'hôtel aux briques blanches
def briques(trous, z0=1.02, z1=4.4):
    ok = lambda a, b, c, d: all(b <= t[0]+.001 or a >= t[1]-.001 or d <= t[2]+.001 or c >= t[3]-.001 for t in trous)
    xs = sorted({-P, P}|{t[i] for t in trous for i in (0, 1)}); zs = sorted({0., z0, z1}|{t[i] for t in trous for i in (2, 3)})
    [plan(a, b, -.06, c, d, 'bpe2') for a, b in zip(xs, xs[1:]) for c, d in zip(zs, zs[1:]) if ok(a, b, c, d)]
    for t in trous: nappe([[(x, y, z) for x, z in ((t[0], t[2]), (t[0], t[3]), (t[1], t[3]), (t[1], t[2]))] for y in (-.06, .25)], 'gbo2', double=True, L=9)
    if LOIN:
        [plan(-P+(i+.1)*P/3, -P+(i+.9)*P/3, -.064, .14+j*.22, .32+j*.22, ('cbl', 'bpe', 'cbl2')[(i+j) % 3]) for i in range(6) for j in range(4) if ok(-P+i*P/3, -P+(i+1)*P/3, .1+j*.22, .3+j*.22)]; return
    h = .1125; n = round((z1-z0)/h); l = 2*P/7
    for r in range(n):   # le grand appareil de briques, peint
        for i in range(-1, 8):
            a, b = -P+(i+(r % 2)*.5)*l+.006, -P+(i+1+(r % 2)*.5)*l-.006; a, b = max(a, -P), min(b, P); c, d = z0+r*h+.005, z0+(r+1)*h-.005
            if b-a < .02: continue
            for t in trous:   # les briques coupées au bord des baies
                if d > t[2] and c < t[3]:
                    if a < t[0] < b: b = t[0]
                    elif a < t[1] < b: a = t[1]
            if b-a > .02 and ok(a, b, c, d): G.add([(a, -.062, c), (b, -.062, c), (b, -.062, d), (a, -.062, d), (a+.008, -.074, c+.008), (b-.008, -.074, c+.008), (b-.008, -.074, d-.008), (a+.008, -.074, d-.008)], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'bpe', L=9)
    h = .09
    for r in range(10):   # le soubassement de carreaux bleus et blancs, en décrochements
        for i in range(-1, 11):
            l = 2*P/10; a, b = max(-P, -P+(i+(r % 2)*.5)*l+.004), min(P, -P+(i+1+(r % 2)*.5)*l-.004); c, d = .11+r*h+.003, .11+(r+1)*h-.003
            if b-a > .02 and ok(a, b, c, d): G.add([(a, -.075, c), (b, -.075, c), (b, -.075, d), (a, -.075, d)], [np.array([[0, 1, 2, 3]])], ('cbl', 'bpe', 'bpe', 'cbl2', 'bpe')[(i*2+r*3+(r//2)) % 5], L=9)
def hotel():
    G.objet(N('ms_hf')); a, z0, z1 = 1.10, 1.32, 3.20; briques([(-a, a, z0, z1)]); lz(-P, P, -.10, -.05, 0, .10, 'gbo2', .008)
    for s in S2: lz(*sorted((s*(a-.03), s*(a+.12))), -.16, -.04, z0-.06, z1+.08, 'gbo', .015)
    lz(-a-.16, a+.16, -.24, -.04, z0-.14, z0-.03, 'gbo', .02); lz(-a-.16, a+.16, -.20, -.04, z1+.06, z1+.20, 'gbo', .015); lz(-a-.22, a+.22, -.27, -.04, z1+.20, z1+.27, 'gbo', .015); lz(-a-.05, a+.05, -.09, -.05, 1.04, z0-.14, 'gbo2', .01)
    [lz(x-.018, x+.018, -.02, .04, z0, z1, 'gbo', .004) for x in np.linspace(-a, a, 9)]; [lz(-a, a, -.02, .04, z-.018, z+.018, 'gbo', .004) for z in np.linspace(z0, z1, 6)]; plan(-a, a, .03, z0, z1, 'vit') if 0 else None
    nappe([[(x, .16+.02*math.sin(x*26), z) for x in np.linspace(-a, a, F_(41, 13))] for z in (z0, z0+1.0)], 'rid', double=True, L=9); plan(-a, a, .24, z0, z1, 'boulb') if 'boulb' in MAT else plan(-a, a, .24, z0, z1, 'pec')
    G.objet(N('ms_hp')); a, z1 = .62, 2.62; briques([(-a-.02, a+.02, 0, z1)]); [lz(*sorted((s*(a+.02), s*P)), -.10, -.05, 0, .10, 'gbo2', .008) for s in S2]
    for s in S2: lz(*sorted((s*a, s*(a+.22))), -.20, -.04, 0, z1+.10, 'gbo', .02); lz(*sorted((s*(a+.05), s*(a+.17))), -.215, -.19, .35, z1-.10, 'gbo2', .01); lz(*sorted((s*(a-.02), s*(a+.25))), -.24, -.04, 0, .26, 'gbo', .02)
    C = lambda x, k: z1+.10+.20*k+.17*max(0, math.cos(x/(a+.34)*pi/2))**.7   # le fronton en chapeau de gendarme
    X_ = np.linspace(-a-.34, a+.34, F_(25, 11)); nappe([[(x, -y_, C(x, k) if k is not None else z1+.02) for x in X_] for y_, k in ((.04, None), (.22, None), (.22, 0), (.30, .25), (.30, .55), (.42, .85), (.42, 1.1), (.04, 1.2))], 'gbo', vers=(0, -1, .2), L=9); lisr([(-a-.30, -.44, C(-a-.30, .95)), (-.3, -.44, C(-.3, .95)), (0, -.44, C(0, .95)), (.3, -.44, C(.3, .95)), (a+.30, -.44, C(a+.30, .95))], .022, 'gbo', 6, 4)
    cube(-a, a, .55, .56, 0, z1, 'noird'); nappe([[(x, y, z) for x, z in ((-a, 0), (-a, z1), (a, z1), (a, 0))] for y in (-.04, .55)], 'gbo2', double=True, L=9); lz(-a, a, -.16, .55, 0, .05, 'pef', .01)
    with G.at(a-.01, .06, 0, rz=-1.25): lz(-1.16, 0, 0, .05, .05, 2.5, 'nrp', .01); lz(-1.0, -.16, -.012, 0, .95, 2.32, 'vit', .006); lz(-1.0, -.16, -.012, 0, .2, .8, 'gri2', .01)
    lz(-1.28, -1.02, -.16, -.06, 1.42, 1.80, 'nrp', .01)
    G.objet(N('ms_hl')); lettres('HÔTEL LAFAYETTE', 0, -.10, 3.70, .34, .05, 'nrp', 'LiberationSans-Bold.ttf', ec=1.12)
# ------------------------------------------------------------------ le n° 18 : la porte ronde, les œils-de-bœuf
def n18():
    G.objet(N('ms_18')); r, hs = .66, 1.75; mur_arc(-P, P, 0, 4.4, 0, r, hs, 'chx2', .40, 0); archivolte(0, r, hs, 0, [(-.01, 0), (0, .10), (.05, .15), (.13, .16), (.17, .10), (.19, .05), (.23, .05), (.24, 0)], 'chx')
    A = [(r*math.cos(t), hs+r*math.sin(t)) for t in np.linspace(0, pi, 17)]; G.add([(r, .34, 0)]+[(x, .34, z) for x, z in A]+[(-r, .34, 0)], [np.arange(19)[None]], 'nrp', L=9)
    for s in S2: [lz(*sorted((s*.06, s*.56)), .30, .345, a, b, 'gri2', .02) for a, b in ((.16, .80), (.92, 1.72))]; lz(*sorted((s*.12, s*.50)), .285, .31, .24, .72, 'nrp', .015); LOIN or [boule(s*x, .29, z, .018, 'gri', nu=6, nv=5) for x in (.10, .52) for z in np.linspace(1.0, 1.66, 5)]
    lz(-.02, .02, .30, .345, 0, hs+r-.03, 'gri2', .006); boule(.09, .25, .98, .035, 'lai', nu=10, nv=8); lz(-r-.12, r+.12, -.20, .36, 0, .09, 'pef', .02); lz(-1.24, -1.02, -.03, 0, 2.05, 2.27, 'ble', .004); LOIN or lettres('18', -1.13, -.03, 2.10, .11, .004, 'bcp', 'LiberationSans-Bold.ttf')
    G.objet(N('ms_oe')); a, b, cz = .34, .52, 2.35; n = F_(32, 16); T = np.linspace(0, 2*pi, n+1); O = lambda k, y: [((a+k)*math.cos(t), y, cz+(b+k)*math.sin(t)) for t in T]
    def bord(t): c, q = math.cos(t), math.sin(t); k = min(P/abs(c) if abs(c) > 1e-6 else 1e9, (4.4-cz)/q if q > 1e-6 else 1e9, cz/-q if q < -1e-6 else 1e9); return (k*c, 0, cz+k*q)
    T_ = sorted(set([round(t, 6) for t in T]+[round(math.atan2(z-cz, x) % (2*pi), 6) for x in (-P, P) for z in (0, 4.4)])); nappe([[(a*math.cos(t), 0, cz+b*math.sin(t)) for t in T_], [bord(t) for t in T_]], 'chx2', vers=(0, -1, 0), L=9)
    nappe([O(k, -y) for k, y in ((-.01, -.24), (-.01, .06), (.03, .12), (.10, .13), (.14, .08), (.16, .04), (.20, .04), (.21, 0))], 'chx', vers=(0, -1, 0), L=9); G.add(O(0, .20)[:-1], [np.arange(n)[None]], 'vit', L=9); [lz(*q, .15, .19, *w, 'bcp', .004) for q, w in (((-.02, .02), (cz-b, cz+b)), ((-a, a), (cz-.02, cz+.02)))]
    [tube([(x, .02, cz-b*math.sqrt(1-(x/a)**2)), (x, .02, cz+b*math.sqrt(1-(x/a)**2))], .010, 'nrp', 5, L=9) for x in (-.2, -.07, .07, .2)]
def divers():
    G.objet(N('ms_ind')); w, h = .74, 3.5; lz(-.07, .07, -.18-w, -.18, 0, h, 'nrp', .015); [lz(-.02, .02, -.2, 0, z, z+.04, 'nrp', .004) for z in (.4, h-.4)]
    for s in S2:
        with G.at(s*.072, -.18-w/2, 0, rz=s*pi/2):
            plan(-w/2+.03, w/2-.03, -.004, .03, h-.03, 'enr'); [lettres(c, 0, -.004, h-.62-i*.50, .36, .006, 'enb', 'LiberationSans-Bold.ttf') for i, c in enumerate('INDIEN')]
    G.objet(N('ms_pot')); lathe(0, 0, 0, [(.075, 0), (.075, .03), (.045, .06), (.040, .80), (.052, .82), (.052, .86), (.040, .88), (.045, .93), (.025, .975), (0, .985)], 'nrp', F_(12, 7), L=9)
def messageries(): arche_(); grille(); hotel(); n18(); divers()
def tout(loin):
    global LOIN, R_, NR, _R
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; messageries()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('messageries', sols={n: None for n in G.objs}, vu=(), r_l=.05, clair=.18)

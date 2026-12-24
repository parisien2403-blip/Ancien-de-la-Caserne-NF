# Le mobilier de la voirie, Paris 1990 : l'abribus, son poteau, les feux tricolores et piétons, le cordon du restaurant, le cadre de la pancarte du Nautilus ; deux finesses
#   python rue.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
for n, c in (('bronze', '#3d352c'), ('bronze2', '#2e2821'), ('alu', '#a9aeb0'), ('vfeu', '#27362d'), ('noirf', '#17181a'), ('laitonv', '#d2a446'), ('laiton2', '#a87a2c'), ('velours', '#8e1622'), ('velours2', '#6d1019'), ('plaque', '#efe9da'), ('eteint', '#2a1212'), ('ora', '#c9782a'), ('caisse', '#9a7040'), ('caisse2', '#7d5730'), ('verreb', '#23402a'), ('paille', '#c99c56'), ('cire', '#f2e7cc'), ('fontn', '#23262a')): mat(n, c)
N = lambda n: n+('_l' if LOIN else '')
F_ = lambda a, b: a if not LOIN and not MOB else b
def B(x0, x1, y0, y1, z0, z1, m, b=.008): (G.add([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [np.array([[0, 4, 5, 1], [4, 6, 7, 5], [2, 0, 1, 3], [1, 5, 7, 3], [0, 2, 6, 4], [2, 3, 7, 6]])], m, L=9, ang=20, dehors=True) if LOIN or MOB else bx(x0, x1, y0, y1, z0, z1, m, b))
pl = lambda pts, m: G.add([tuple(p) for p in pts], [np.arange(len(pts))[None]], m, L=9)
nn = lambda a, b=6, c=4: a if not LOIN and not MOB else b if not LOIN else c
def abri():   # l'abribus : l'avant est vers -y (le trottoir côté chaussée) ; 3,8 m de long
    G.objet(N('abribus')); X = 1.82; ya, yb = -.62, .58
    for x in (-X+.05, 1.62):
        for y in (yb-.04, -.40): B(x-.035, x+.035, y-.045, y+.045, 0, 2.34, 'bronze', .014); LOIN or (B(x-.075, x+.075, y-.085, y+.085, 0, .035, 'bronze2', .006), [boule(x+a*.052, y+b*.062, .04, .010, 'alu', (1, 1, .6), 6, 3) for a in S2 for b in S2])
    P = [(ya-.16, 2.36), (ya-.18, 2.42), (ya-.12, 2.50), (-.35, 2.565), (0, 2.585), (.35, 2.565), (yb+.10, 2.50), (yb+.16, 2.42), (yb+.14, 2.36)]   # le toit bombé, son bandeau, la gouttière
    nappe([[(x, y, z) for y, z in P] for x in np.linspace(-X-.12, X+.12, nn(9, 4, 2))], 'bronze', L=9, vers=(0, 0, 1)); [pl([(s*(X+.12), y, z) for y, z in (P if s > 0 else P[::-1])], 'bronze2') for s in S2]; nappe([[(x, y, 2.355) for x in (-X-.12, X+.12)] for y in (ya-.16, yb+.14)], 'plaque', vers=(0, 0, -1)); [B(x-.02, x+.02, ya-.10, yb+.10, 2.32, 2.36, 'bronze2') for x in (-X+.05, -.7, .45, 1.62)]
    LOIN or [lisr([(x, ya-.10, 2.52), (x, 0, 2.60), (x, yb+.06, 2.52)], .010, 'bronze2', 4, 5) for x in np.linspace(-X+.1, X-.1, 7)]
    for x0, x1 in ((-X+.085, -.32), (-.28, 1.585)): [B(x0, x1, yb-.055, yb-.025, z-.022, z+.022, 'bronze', .006) for z in (.24, 2.12)]; [B(x-.02, x+.02, yb-.055, yb-.025, .22, 2.14, 'bronze', .006) for x in (x0+.02, x1-.02)]
    [B(-X+.035, -X+.065, y0-.02, y1+.02, z-.022, z+.022, 'bronze', .006) for y0, y1 in ((-.34, yb-.10),) for z in (.24, 2.12)]
    # la banquette de tôle perforée, sur ses deux potences ; le plan dans son cadre ; la poubelle
    T = [(.10, .40), (.04, .445), (.12, .465), (.32, .455), (.42, .47), (.46, .52)]; nappe([[(x, y, z) for y, z in T] for x in (-1.45, .95)], 'alu', L=9, vers=(0, 0, 1)); nappe([[(x, y, z-.018) for y, z in T] for x in (-1.45, .95)], 'alu', L=9, vers=(0, 0, -1)); B(-1.45, .95, .07, .11, .385, .41, 'alu')
    LOIN or MOB or [cer for x in np.arange(-1.38, .92, .075) for y in (.17, .235, .30) for cer in [pl([(x+.014*math.cos(t), y, .468-.05*abs(y-.12)+.0015) for t in np.arange(6)*pi/3], 'bronze2')]]
    for x in (-1.1, .6): lisr([(x, .50, .06), (x, .42, .30), (x, .24, .43)], .024, 'bronze', nn(7, 5, 3), 3 if not LOIN else 1)
    z0, z1 = 1.02, 1.98; [B(-1.12+a, -1.12+b, .475, .515, c, d, 'bronze', .006) for a, b, c, d in ((-.03, 1.27, z0-.035, z0), (-.03, 1.27, z1, z1+.035), (-.035, 0, z0-.035, z1+.035), (1.24, 1.275, z0-.035, z1+.035))]; B(-1.12, .12, .50, .515, z0, z1, 'plaque')
    # le caisson lumineux de l'affiche, au bout
    x = 1.62; xx = (1.655, 1.815); [B(*xx, a, b, c, d, 'bronze', .016) for a, b, c, d in ((-.70, .60, .30, .42), (-.70, .60, 2.13, 2.26), (-.70, -.60, .30, 2.26), (.50, .60, .30, 2.26))]; B(1.69, 1.78, -.62, .52, .40, 2.15, 'plaque'); [B(1.70, 1.77, y-.05, y+.05, 0, .32, 'bronze2') for y in (-.52, .42)]
    # l'horloge ronde, pendue au bandeau
    with G.at(.0, -.44, 2.14, rx=pi/2): [lathe(0, 0, s*.0, [(.0, -.05), (.17, -.05), (.195, -.035), (.195, .035), (.17, .05), (0, .05)], 'bronze', nn(28, 16, 10), L=9) for s in (1,)]
    B(-.02, .02, -.46, -.42, 2.32, 2.36, 'bronze')
    G.objet(N('verre_abri')); [nappe([[(x, yb-.04, z) for x in (a, b)] for z in (.26, 2.10)], 'miroir', vers=(0, -1, 0), L=9) for a, b in ((-X+.12, -.35), (-.25, 1.55))]; nappe([[(-X+.05, y, z) for y in (-.34, yb-.10)] for z in (.26, 2.10)], 'miroir', vers=(-1, 0, 0), L=9)
    G.objet(N('arret')); lathe(0, 0, 0, [(.10, 0), (.10, .02), (.055, .05), (.045, .10), (.036, .14), (.036, 2.86), (.05, 2.88), (.05, 2.92), (0, 2.96)], 'bronze', nn(14, 8, 5), L=9)   # le poteau d'arrêt : la tête ronde, les deux numéros, la fiche horaire
    with G.at(0, 0, 2.62, rx=pi/2): lathe(0, 0, 0, [(0, -.022), (.27, -.022), (.285, -.012), (.285, .012), (.27, .022), (0, .022)], 'bronze', nn(30, 18, 10), L=9)
    B(-.27, .27, -.018, .018, 1.99, 2.29, 'bronze', .008); B(-.16, .16, -.055, -.02, 1.02, 1.60, 'bronze', .008); LOIN or (B(-.135, .135, -.060, -.054, 1.05, 1.57, 'plaque'), [B(-.12, .02+.02*(i % 3), -.063, -.059, 1.10+i*.045, 1.112+i*.045, 'noirf') for i in range(9)])
def feux():   # l'avant (la lumière) est vers -y
    def mat_(h): lathe(0, 0, 0, [(.15, 0), (.15, .05), (.12, .08), (.11, .42), (.125, .46), (.085, .52), (.062, .58), (.052, h-.05), (.07, h-.03), (.07, h), (.03, h+.05), (0, h+.06)] if not LOIN else [(.12, 0), (.11, .45), (.055, .55), (.055, h), (0, h+.05)], 'vfeu', nn(16, 10, 5), L=9); LOIN or (B(-.05, .05, -.125, -.10, .16, .36, 'vfeu'), [tube([(.112*math.cos(a), .112*math.sin(a), .10), (.106*math.cos(a), .106*math.sin(a), .42)], .010, 'vfeu', 5, L=9) for a in np.arange(8)*pi/4+pi/8])
    def visiere(z, r, y):   # la casquette de tôle, en demi-tuyau
        T = np.linspace(-.35, pi+.35, nn(15, 9, 5)); [nappe([[(q*math.cos(t), y-d*(.45+.55*max(0, math.sin(t))), z+q*math.sin(t)) for t in T] for d in (0, .16)], 'noirf', L=9) for q in (r, r-.006)]
    G.objet(N('feu_car')); mat_(3.12); y = -.17
    for z in (2.46, 2.75, 3.04): B(-.155, .155, -.235, -.075, z-.142, z+.142, 'noirf', .022); LOIN or tube([(.118*math.cos(t), -.238, z+.118*math.sin(t)) for t in np.linspace(0, 2*pi, nn(25, 13))], .010, 'noirf', 5, L=9); visiere(z, .122, -.236)
    B(-.10, .10, -.10, .0, 2.30, 2.34, 'vfeu'); B(-.10, .10, -.10, .0, 3.14, 3.18, 'vfeu'); B(-.21, .21, -.078, -.066, 2.26, 3.24, 'noirf', .02)
    for z, r in ((1.52, .045), (1.72, .045)): LOIN or None
    G.objet(N('feu_pi')); mat_(2.34)
    G.objet(N('feu_pi_t')); B(-.135, .135, -.205, -.055, -.27, .27, 'noirf', .02); B(-.05, .05, -.06, .0, -.20, .20, 'vfeu')
    for z in (.12, -.12):
        for s in S2: B(*sorted((s*.112, s*.124)), -.27, -.20, z-.105, z+.105, 'noirf', .003)
        B(-.124, .124, -.29, -.20, z+.100, z+.112, 'noirf', .003)
def cordon():
    G.objet(N('potelet')); n = nn(28, 16, 8); lathe(0, 0, 0, [(.175, 0), (.18, .012), (.172, .03), (.11, .05), (.05, .075), (.032, .10), (.026, .13), (.026, .52), (.034, .54), (.034, .57), (.026, .59), (.026, .84), (.040, .86), (.046, .90), (.036, .93), (.028, .945), (.050, .975), (.062, 1.01), (.050, 1.05), (.02, 1.075), (0, 1.09)] if not LOIN else [(.175, 0), (.05, .06), (.028, .12), (.028, .9), (.06, 1.0), (0, 1.09)], 'laitonv', n, L=9)
    LOIN or [tube([(0, s*.040, .885), (0, s*.085, .90), (0, s*.095, .87), (0, s*.075, .85)], .008, 'laitonv', 6, L=9) for s in S2]
    G.objet(N('corde')); C = lambda t: (0, -1.22+2.44*t, .86-.30*math.sin(pi*t)**1.0); n = nn(60, 30, 7)   # la torsade de velours entre deux potelets (axe y)
    if LOIN: tube([C(t) for t in np.linspace(0, 1, n)], .028, 'velours', 4, L=9)
    else: [tube([(.016*math.cos(t*44+a), C(t)[1], C(t)[2]+.016*math.sin(t*44+a)) for t in np.linspace(.02, .98, n*2)], .019, m, nn(7, 5), L=9) for a, m in ((0, 'velours'), (2.09, 'velours2'), (4.19, 'velours'))]
    for t in (0, 1): p = C(t); q = C(abs(t-.035)); tube([p, q], [.022, .034], 'laitonv', nn(10, 6, 4), L=9)
def nautilus():   # le cadre de fonte et d'or de la pancarte : les cordages, les hippocampes, la coquille ; le panneau peint fait 1,30 x 1,95, centré à 1,62 du sol
    G.objet(N('n_cadre')); w, h, c = .65, .975, 1.62; g, d = 'laitonv', 'laiton2'
    B(-w-.07, w+.07, -.01, .05, c-h-.07, c+h+.07, 'bronze2', .01)
    with G.at(0, 0, c): profil([(-w, -h), (w, -h), (w, h), (-w, h)], [(0, .036), (-.004, .056), (.016, .066), (.030, .050), (.036, .072), (.066, .072), (.076, .040), (.080, -.01)] if not LOIN else [(0, .036), (.03, .07), (.08, 0)], g, L=.8)
    if not LOIN:
        for x0, z0, x1, z1 in ((-w-.052, c-h-.05, -w-.052, c+h+.05), (w+.052, c-h-.05, w+.052, c+h+.05), (-w-.05, c-h-.052, w+.05, c-h-.052), (-w-.05, c+h+.052, w+.05, c+h+.052)):   # le cordage torsadé tout autour
            L_ = math.hypot(x1-x0, z1-z0); n = int(L_/.012) if not MOB else int(L_/.03); u = ((x1-x0)/L_, (z1-z0)/L_); [tube([(x0+u[0]*L_*t+(1-u[0])*.012*math.cos(t*L_*70+a), -.078-.012*math.sin(t*L_*70+a), z0+u[1]*L_*t+(1-u[1])*.012*math.cos(t*L_*70+a)) for t in np.linspace(0, 1, n)], .012, m, 5, L=9) for a, m in ((0, g), (pi, d))]
        for s in S2:
            for q in S2: boule(s*(w+.05), -.085, c+q*(h+.05), .062, d, (1, .5, 1), 12, 8); [feuille((s*(w+.05)+.02*math.cos(a), -.105, c+q*(h+.05)+.02*math.sin(a)), (math.cos(a), -.10, math.sin(a)), .085, .045, g) for a in np.arange(8)*pi/4]
    for s in S2:   # les montants : deux colonnes de fonte, un hippocampe d'or qui s'enroule en haut
        lathe(s*.86, .02, 0, [(.13, 0), (.13, .05), (.10, .08), (.085, .22), (.10, .26), (.06, .32), (.046, .40), (.040, 1.55), (.055, 1.58), (.055, 1.62), (.040, 1.65), (.034, 2.62), (.06, 2.66), (.07, 2.70), (.05, 2.74), (.085, 2.80), (.088, 2.86), (.05, 2.93), (0, 2.95)] if not LOIN else [(.12, 0), (.045, .35), (.035, 2.65), (.08, 2.82), (0, 2.95)], 'bronze2', nn(16, 9, 5), L=9); LOIN or [lathe(s*.86, .02, z, [(.05, 0), (.062, .012), (.05, .024)], g, 14, L=9) for z in (.40, 1.59, 2.66)]
        LOIN or [tube([(s*.86+.050*math.cos(t*3.2), .02+.050*math.sin(t*3.2), .45+t*.105) for t in np.linspace(0, 10, nn(90, 40))], .008, d, 5, L=9)]
        [B(*sorted((s*(w+.05), s*.83)), .0, .04, z-.02, z+.02, 'bronze2') for z in (c-.7, c+.7)]
        if not LOIN: H_ = [(w-.06, c+h+.10), (w-.17, c+h+.10), (w-.20, c+h+.19), (w-.11, c+h+.22), (w-.10, c+h+.31), (w-.19, c+h+.37), (w-.29, c+h+.34), (w-.34, c+h+.27)]; lisr([(s*x, -.04, z) for x, z in H_], [.010, .020, .030, .040, .046, .040, .030, .014], g, 9, 4); [feuille((s*(w-.10+.02*i), -.05, c+h+.24+.03*i), (s*.8, -.05, .6), .07, .035, d) for i in range(4)]; boule(s*(w-.24), -.075, c+h+.355, .010, 'noirf', nu=6, nv=4)
    z = c+h+.08; R = .24   # la grande coquille Saint-Jacques, sa perle
    if LOIN: pl([(R*1.05*math.cos(t), -.05, z+R*1.2*math.sin(t)) for t in np.linspace(0, pi, 8)], g)
    else:
        T = np.linspace(.12, pi-.12, nn(61, 31)); nappe([[(r*R*math.cos(t)*(1+.03*math.cos(t*18)), -.045-.05*math.sin(r*pi*.6)-.012*math.cos(t*18)*r, z+r*R*1.25*math.sin(t)*(1+.03*math.cos(t*18))) for t in T] for r in (.08, .3, .55, .8, .95, 1.03)], g, vers=(0, -1, 0), L=9); [volute(s*.11, -.06, z+.03, .055, s, d, .06, 'xz') for s in S2]; boule(0, -.12, z+.06, .042, 'plaque', nu=14, nv=9)
        lisr([(0, .0, z+R*1.2), (0, -.10, z+R*1.35), (0, -.30, z+R*1.18), (0, -.36, z+.10)], .013, 'bronze2', 7, 4); lathe(0, -.36, z+.02, [(.085, -.0), (.075, .05), (.03, .09), (.02, .11), (0, .12)], g, 16, L=9)
    G.objet(N('lum_naut')); boule(0, -.36, z+.0, .055, 'lampe', nu=12 if not LOIN else 6, nv=8 if not LOIN else 4)
def diner():   # la table du dîner aux chandelles : le pied de fonte, deux cageots retournés, la fiasque empaillée et ses coulures de cire, les deux mâts de guinguette
    G.objet(N('table_diner')); f = 'fontn'; lathe(0, 0, 0, [(.0, .10), (.045, .10), (.05, .14), (.034, .18), (.03, .26), (.046, .30), (.046, .33), (.03, .36), (.028, .54), (.05, .58), (.10, .60), (.10, .62), (0, .62)], f, nn(16, 8, 6), L=9)
    for a in np.arange(3)*2*pi/3+.5:   # trois pieds griffus, leur volute
        d = np.array([math.cos(a), math.sin(a), 0]); lisr([tuple(d*r+(0, 0, z)) for r, z in ((.03, .16), (.12, .15), (.19, .06), (.25, .025))], [.022, .02, .018, .022], f, nn(7, 5, 3), 4 if not LOIN else 1); LOIN or boule(d[0]*.255, d[1]*.255, .024, .028, f, (1, 1, .8), 8, 5)
    for s in S2:   # les cageots : quatre montants, les lattes disjointes, les clous
        with G.at(s*.82, 0, 0, rz=s*.10):
            if LOIN: B(-.21, .21, -.21, .21, 0, .22, 'caisse'); continue
            [B(a*.185-.02, a*.185+.02, b*.185-.02, b*.185+.02, 0, .205, 'caisse2', .003) for a in S2 for b in S2]
            for k, z in enumerate((.012, .082, .152)): [B(-.21, .21, *sorted((b*.205, b*.217)), z, z+.056, ('caisse', 'caisse2')[(k+(b > 0)) % 2], .003) for b in S2]; [B(*sorted((a*.205, a*.217)), -.205, .205, z, z+.056, ('caisse2', 'caisse')[(k+(a > 0)) % 2], .003) for a in S2]
            [B(-.215, .215, -.215+i*.0875, -.215+i*.0875+.079, .205, .22, ('caisse', 'caisse2', 'caisse')[i % 3], .003) for i in range(5)]
            MOB or [boule(a*.185, b*.219, z+.028+e, .005, 'alu', (1, .5, 1), 5, 3) for a in S2 for b in S2 for z in (.012, .082, .152) for e in (-.012, .012)]
    x, y, z = -.2, .2, .652; lathe(x, y, z, [(.0, 0), (.05, 0), (.062, .03), (.066, .06), (.058, .10), (.035, .135), (.019, .16), (.017, .195), (.021, .20), (.021, .21), (.014, .212)], 'verreb', nn(18, 10, 6), L=9); lathe(x, y, z, [(.052, -.001), (.065, .03), (.0695, .06), (.061, .098)], 'paille', nn(18, 10, 6), L=9); lathe(x, y, z+.205, [(.015, 0), (.0165, .02), (.0155, .10), (.012, .112), (0, .108)], 'cire', nn(12, 8, 5), L=9)
    if not LOIN and not MOB:
        [tube([(x+(.0705-abs(h-.055)*.12)*math.cos(t), y+(.0705-abs(h-.055)*.12)*math.sin(t), z+h) for t in np.linspace(0, 2*pi, 17)], .0032, 'paille', 4, L=9) for h in np.arange(.012, .10, .012)]; tube([(x+.066, y, z+.09), (x+.085, y, z+.13), (x+.055, y, z+.155), (x+.022, y, z+.15)], .004, 'paille', 5, L=9)
        q = np.random.default_rng(4)
        for t in np.arange(7)*.9: L_ = q.uniform(.03, .11); c, s_ = math.cos(t), math.sin(t); r = lambda h: .0235 if h > .16 else .0235+(.16-h)*.62; H = np.linspace(.21, .21-L_, 5); lisr([(x+r(h)*c, y+r(h)*s_, z+h) for h in H], [.004, .005, .0045, .005, .0075], 'cire', 5, 3)
    for s in S2:   # les mâts de guinguette : le socle lesté, le fût, la boule, le crochet
        lathe(s*1.3, .75, 0, [(.17, 0), (.17, .03), (.15, .05), (.06, .07), (.045, .12), (.028, .16), (.026, 1.0), (.034, 1.02), (.034, 1.06), (.024, 1.08), (.020, 2.44), (.032, 2.46), (.032, 2.49), (.018, 2.51)], 'vfeu', nn(12, 8, 5), L=9); boule(s*1.3, .75, 2.54, .036, 'laitonv', (1, 1, 1.15), nn(12, 8, 5), nn(8, 6, 4)); LOIN or lisr([(s*1.3, .75, 2.36), (s*1.24, .75, 2.33), (s*1.21, .75, 2.39), (s*1.245, .75, 2.42)], .007, 'laitonv', 5, 3)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; abri(); feux(); cordon(); nautilus(); diner()
tout(False); tout(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/rue.pkl'; plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3)))
    if MOB: A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith(('verre', 'lum')) else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith(('verre', 'lum')): plat(n); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); z = -.01 if n in ('abribus', 'arret', 'feu_car', 'feu_pi', 'potelet', 'n_cadre', 'table_diner') else -9; me = bpy.data.meshes.new('fond'); me.from_pydata([(-9, -9, z), (9, -9, z), (9, 9, z), (-9, 9, z)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.02).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/rue{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

# Les petits métiers du parvis : la roulotte des marionnettes, l'orgue de Barbarie, l'étal de la fleuriste, le chevalet d'affiche ; deux finesses
#   python foire.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
for n, c in (('kr', '#8e1f24'), ('kr2', '#6d161b'), ('kv', '#2f5f4b'), ('kv2', '#234738'), ('kp', '#5c2f72'), ('kb', '#2c4f86'), ('ko', '#d6a03a'), ('ko2', '#a87424'), ('b0', '#7a4f2c'), ('b1', '#68411f'), ('b2', '#8b5d36'), ('b3', '#4a2c16'), ('fe', '#2b2a2a'), ('zn', '#9da5a8'), ('zn2', '#858e92'), ('creme2', '#efe2c0'), ('peau', '#e0ac84'), ('noirc', '#241d1a'), ('cuivre', '#b9713f'), ('dent', '#f6efe0'), ('chaud', '#f3c777'),
             ('t0', '#6b2f7c'), ('t1', '#2f7a42'), ('t2', '#a5222a'), ('t3', '#d2ae38'), ('t4', '#c2603c'), ('t5', '#3a62a0'),
             ('f0', '#c4183a'), ('f0b', '#e0486a'), ('f1', '#f0bd22'), ('f1b', '#f8dc62'), ('f2', '#eb9dbd'), ('f2b', '#f9cfdf'), ('f3', '#8257bd'), ('f3b', '#a985d6'), ('f4', '#f7f2e6'), ('f4b', '#e9dcae'), ('f5', '#ec6a2c'), ('f5b', '#f7a052'), ('tige', '#4a7a34'), ('tige2', '#64963f'), ('tige3', '#37602b'), ('papk', '#d9c39a')): mat(n, c)
N = lambda n: n+('_l' if LOIN else '')
F_ = lambda a, b: a if not LOIN and not MOB else b
def B(x0, x1, y0, y1, z0, z1, m, b=.008): (G.add([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [np.array([[0, 4, 5, 1], [4, 6, 7, 5], [2, 0, 1, 3], [1, 5, 7, 3], [0, 2, 6, 4], [2, 3, 7, 6]])], m, L=9, ang=20, dehors=True) if LOIN or MOB else bx(x0, x1, y0, y1, z0, z1, m, b))
pl = lambda pts, m: G.add([tuple(p) for p in pts], [np.arange(len(pts))[None]], m, L=9)
cer = lambda cx, y, cz, r, m, n=14, e=1.: pl([(cx+r*math.cos(t), y, cz+r*e*math.sin(t)) for t in np.arange(n)*2*pi/n], m)
def volute(x, y, z, s, r, m='ko', e=.012):   # une crosse : la tige qui monte, puis la spirale qui s'enroule sur sa perle
    n = F_(15, 9) if not LOIN else 5; T = np.linspace(0, 1, n); c = (x+s*r*.80, z+r*.05); P = [(x, y, z-r*.25), (x+s*r*.10, y-.004, z+r*.22)]+[(c[0]-s*r*.52*(1-.72*t)*math.cos(t*8.2+.5), y-.006, c[1]+r*.52*(1-.72*t)*math.sin(t*8.2+.5)) for t in T]
    tube(P, [e*.45, e*.9]+[e*(1.1-.55*t) for t in T], m, 6 if not LOIN and not MOB else 4 if not LOIN else 3, L=9); LOIN or boule(c[0], y-.008, c[1], e*1.25, m, nu=7, nv=5)
def roue(x, y, r, s, m='kr', nr=12, l=.035):   # la roue : le cercle de fer, la jante, les rais tournés, le moyeu doré
    with G.at(x, y, r, rz=pi/2):
        n = F_(40, 22) if not LOIN else 12; T = np.linspace(0, 2*pi, n+1); an = lambda q, d, mm: nappe([[(a*math.cos(t), b, a*math.sin(t)) for t in T] for a, b in q], mm, L=9)
        an([(r, -l), (r, l)], 0, 'fe'); an([(r-.012, -l-.004), (r+.001, -l)], 0, 'fe'); an([(r-.012, l+.004), (r+.001, l)], 0, 'fe'); [an([(r-.012, q*(l+.002)), (r-.03, q*(l+.010)), (r-.075, q*(l+.010)), (r-.09, q*l*.6)], 0, m) for q in S2]; an([(r-.09, -l*.6), (r-.09, l*.6)], 0, m)
        for k in range(nr):
            a = k*2*pi/nr; c, d = math.cos(a), math.sin(a); lisr([(.07*c, 0, .07*d), (r*.35*c, 0, r*.35*d), (r*.7*c, 0, r*.7*d), ((r-.085)*c, 0, (r-.085)*d)], [.026, .022, .015, .021], m, F_(7, 5) if not LOIN else 3, F_(3, 2) if not LOIN else 1)
            if not LOIN: boule(r*.55*c, 0, r*.55*d, .024, 'ko', nu=7, nv=5)
        for q in S2:
            with G.at(0, 0, 0, rx=pi/2 if q > 0 else -pi/2): lathe(0, 0, 0, [(.098, 0), (.098, .05), (.085, .07), (.085, .095), (.064, .10), (.060, .13), (.045, .145), (0, .15)], 'ko' if q == s else m, F_(16, 9) if not LOIN else 6, L=9)
def bonhomme(x, y, z, h, k):   # les personnages peints en bas-relief : le fou, le ménestrel, le roi
    u = h/60; P = lambda pts, m, e=.004: pl([(x+a*u, y-e, z+b*u) for a, b in pts], m); e = .004
    A, C = (('kv', 'kr'), ('kb', 'kr2'), ('kr', 'ko'))[k]
    P([(-8, 0), (-1, 0), (-1, 24), (-8, 24)], C if k != 2 else 'b3'); P([(1, 0), (8, 0), (8, 24), (1, 24)], A if k == 0 else 'b3' if k == 2 else C); P([(-11, 0), (-1, 0), (-1, 3), (-8, 4)], 'noirc', .007); P([(1, 0), (11, 0), (8, 4), (1, 3)], 'noirc', .007)
    if k == 2: P([(-13, 8), (13, 8), (9, 42), (-9, 42)], 'kr', .006); P([(-13, 8), (13, 8), (12.6, 12), (-12.6, 12)], 'dent', .009); P([(-3, 12), (3, 12), (3, 42), (-3, 42)], 'dent', .008)
    else: P([(-10, 20), (0, 18), (0, 42), (-8, 42)], A, .006); P([(0, 18), (10, 20), (8, 42), (0, 42)], C if k == 0 else A, .006); P([(-9.5, 24), (9.5, 24), (9.5, 27), (-9.5, 27)], 'ko', .009)
    for s, b in ((-1, (-19, 47) if k == 0 else (-17, 28)), (1, (19, 34) if k != 2 else (18, 38))): P([(s*7, 41), (s*8, 36), (b[0]*1. if s < 0 else b[0], b[1]-2), (b[0], b[1]+2)][::s], A if (s < 0) == (k == 0) or k else C, .008); cer(x+b[0]*u, y-.011, z+b[1]*u, 2.6*u, 'peau', 8)
    cer(x, y-.010, z+48*u, 7.5*u, 'peau', 14); [cer(x+s*2.6*u, y-.013, z+49*u, 1.0*u, 'noirc', 6) for s in S2]; P([(-3, 45), (0, 43.5), (3, 45), (0, 44.4)], 'kr2', .013)
    if k == 0: P([(-7.5, 51), (0, 57), (-10, 63), (-17, 58), (-11, 58)], 'kr', .013); P([(7.5, 51), (17, 58), (11, 58), (10, 63), (0, 57)][::1], 'kv', .014); P([(-7.5, 51), (7.5, 51), (0, 58)], 'kr', .015); [cer(x+s*17*u, y-.017, z+57.5*u, 1.8*u, 'ko', 8) for s in S2]
    elif k == 1: P([(-9, 52), (9, 52), (7, 57), (-7, 58)], 'kr', .013); P([(6, 56), (16, 66), (13, 58), (8, 53)], 'dent', .015); cer(x+3*u, y-.014, z+30*u, 7*u, 'b2', 14, .8); P([(8, 32), (22, 42), (21, 44), (7, 35)], 'b1', .015); cer(x+3*u, y-.017, z+30*u, 2*u, 'noirc', 8)
    else: P([(-7, 53), (7, 53), (9, 63), (4.5, 57), (0, 65), (-4.5, 57), (-9, 63)], 'ko', .013); P([(-5, 46), (5, 46), (3, 37), (0, 35), (-3, 37)], 'dent', .014); P([(17, 14), (19, 14), (19, 56), (17, 56)], 'ko', .012); cer(x+18*u, y-.015, z+58*u, 3*u, 'ko', 8)
LW, LL, Y0, HB = 1.0, 1.7, .95, 1.45; YR = Y0+HB+.55; ZF = -.8
def cote(L0, L1, z0, z1, larg=.125, mm=('b0', 'b1', 'b2')):   # un bardage de planches à rainures, au nu y = 0
    n = max(1, round((L1-L0)/larg)); p = (L1-L0)/n
    for i in range(n): a = L0+i*p; nappe([[(a+e, y, z) for e, y in ((0, .006), (.008, -.004), (p-.008, -.004), (p, .006))] for z in (z0, z1)], mm[(i*5+i//3) % len(mm)], vers=(0, -1, 0), L=9)
def roulotte():
    G.objet(N('roulotte')); pe = ('kv', 'kr2', 'kv2', 'kp', 'b1', 'kv')
    for s in S2:   # les deux flancs
        with G.at(s*LW, 0, 0, rz=s*pi/2):
            x0, x1 = -LL if s > 0 else ZF, -ZF if s < 0 else LL    # (local x : vers +x)
            x0, x1 = (ZF, LL) if s > 0 else (-LL, -ZF)
            x0, x1 = min(x0, x1), max(x0, x1); cote(-LL, LL, Y0+.55, Y0+HB, .12, pe); cote(-LL, LL, Y0, Y0+.55, .5, ('b3',))
            for i in range(3):   # les trois tableaux encadrés
                c = -LL+.58+i*1.12; w, h = .49, .20; z = Y0+.275; nappe([[(c+a*w, -.012, z+b*h) for a in S2] for b in S2], 'creme2', vers=(0, -1, 0), L=9)
                if not LOIN:
                    [pl([(c+a, -.014, z-h), (c+a+.12, -.014, z-h), (c+a+.12, -.014, z-h+q), (c+a+.06, -.014, z-h+q+.05), (c+a, -.014, z-h+q)], ('t5', 'zn')[j % 2]) for j, (a, q) in enumerate(((-.45, .17), (-.31, .22), (.18, .20), (.32, .15)))]; pl([(c-w, -.0155, z-h), (c+w, -.0155, z-h), (c+w, -.0155, z-h+.035), (c-w, -.0155, z-h+.05)], 'tige2')
                    bonhomme(c, -.016, z-h+.02, .33, (i+(s > 0)) % 3)
                    profil([(c-w, z-h), (c+w, z-h), (c+w, z+h), (c-w, z+h)], [(0, .012), (-.004, .034), (.018, .040), (.034, .026), (.042, .008)], 'ko', L=9); [boule(c+a*(w+.015), -.036, z+b*(h+.015), .026, 'ko', (1, .7, 1), 8, 5) for a in S2 for b in S2]
                else: bonhomme(c, -.016, z-h+.02, .33, (i+(s > 0)) % 3) if False else B(c-w-.03, c+w+.03, -.03, -.012, z+h, z+h+.03, 'ko')
            B(-LL-.02, LL+.02, -.045, .0, Y0+.54, Y0+.59, 'ko2'); B(-LL-.02, LL+.02, -.05, 0, Y0-.03, Y0+.03, 'kr'); B(-LL-.02, LL+.02, -.04, 0, Y0+HB-.31, Y0+HB-.285, 'ko'); LOIN or [boule(e, -.05, Y0+.565, .012, 'ko', nu=6, nv=4) for e in np.arange(-LL+.06, LL, .10 if not MOB else .25)]
            q = -s; 
            for zc in (-.95, .15):   # les fenêtres : le châssis, la dentelle, les volets à lames, la jardinière
                c = s*(-zc) if False else -s*-zc if False else (s*zc*-1); z = Y0+.86; w, h = .225, .245
                if LOIN: B(c-w-.03, c+w+.03, -.03, 0, z+h, z+h+.03, 'ko'); [B(c+a*(w+.14)-.11, c+a*(w+.14)+.11, -.05, -.01, z-h, z+h, 'kv') for a in S2]; continue
                [B(c+a*(w+.018)-.018, c+a*(w+.018)+.018, -.040, 0, z-h-.03, z+h+.03, 'ko') for a in S2]; [B(c-w-.03, c+w+.03, -.040, 0, z+b*(h+.015)-.015, z+b*(h+.015)+.015, 'ko') for b in S2]; B(c-.009, c+.009, -.028, 0, z-h, z+h, 'dent'); B(c-w, c+w, -.028, 0, z+.06, z+.078, 'dent')
                pl([(c-w-.05, -.045, z+h+.03), (c+w+.05, -.045, z+h+.03), (c+.12, -.045, z+h+.075), (c, -.045, z+h+.10), (c-.12, -.045, z+h+.075)], 'kr'); [volute(c+a*.02, -.05, z+h+.05, a, .075, 'ko', .008) for a in S2]
                for a in S2:   # la dentelle de chaque côté, froncée
                    T = np.linspace(0, 1, F_(13, 7)); nappe([[(c+a*(w-(.03+.13*t)*(1 if b < .5 else .75+.5*b)), -.010-.006*math.sin(t*18), z-h+2*h*(1-b)) for t in T] for b in np.linspace(0, 1, 5)], 'dent', vers=(0, -1, 0), L=9)
                    with G.at(c+a*(w+.04), -.035, z, rz=-a*.42):   # le volet
                        X = lambda u: a*u; bx(*sorted((X(0), X(.03))), -.018, .006, -h, h, 'kv', .003); bx(*sorted((X(.20), X(.23))), -.018, .006, -h, h, 'kv', .003); [bx(*sorted((X(0), X(.23))), -.018, .006, e-.018, e+.018, 'kv', .003) for e in (-h+.018, 0, h-.018)]
                        for e in np.arange(-h+.06, h-.04, .034 if not MOB else .07):
                            if abs(e) > .025: pl([(X(.03), -.013, e), (X(.20), -.013, e), (X(.20), .003, e+.026), (X(.03), .003, e+.026)][::a], 'kv2')
                        [B(*sorted((X(-.01), X(.09))), -.024, -.018, e-.008, e+.008, 'fe') for e in (-h+.05, h-.05)]
                bx(c-w-.05, c+w+.05, -.15, -.03, z-h-.115, z-h-.03, 'kr', .008); bx(c-w-.06, c+w+.06, -.16, -.03, z-h-.045, z-h-.025, 'ko', .004); geran(c, -.09, z-h-.03, w+.03)
            for e in np.linspace(-LL+.2, LL-.2, 6):   # les consoles tournées sous l'avant-toit
                lisr([(e, -.01, Y0+HB-.20), (e, -.06, Y0+HB-.13), (e, -.11, Y0+HB-.02)], [.016, .026, .020], 'kv', 6 if not LOIN else 3, 3 if not LOIN else 1); LOIN or boule(e, -.075, Y0+HB-.165, .022, 'ko', nu=7, nv=5)
    for x, y in [(a*LW, b) for a in S2 for b in (LL, ZF)]: lathe(x, y, Y0, [(.055, 0), (.055, .56), (.065, .58), (.065, .63), (.045, .66), (.036, .80), (.050, .95), (.036, 1.10), (.045, 1.24), (.062, 1.27), (.062, 1.32), (.05, 1.34), (.05, HB)] if not LOIN else [(.055, 0), (.055, HB)], 'kv', F_(12, 7) if not LOIN else 4, L=9); LOIN or [lathe(x, y, Y0+z, [(.066, 0), (.072, .012), (.066, .024)], 'ko', F_(12, 7), L=9) for z in (.59, .94, 1.28)]
    # le châssis, les ressorts, les essieux, le timon
    [B(s*.62-.05, s*.62+.05, -LL, LL, Y0-.17, Y0-.04, 'b3') for s in S2]; [B(-LW, LW, y-.04, y+.04, Y0-.07, Y0-.02, 'b3') for y in np.linspace(-LL+.05, LL-.05, 5)]; nappe([[(x, y, Y0) for x in (-LW, LW)] for y in (-LL, LL)], 'b3', vers=(0, 0, -1), L=9)
    for y, r in ((LL-.65, .62), (-LL+.6, .5)):
        tube([(-LW-.10, y, r), (LW+.10, y, r)], .032, 'fe', 8 if not LOIN else 4, L=9)
        for s in S2:
            roue(s*(LW+.13), y, r, s)
            for k in range(3 if not LOIN else 1): lisr([(s*.78, y-.34+.05*k, Y0-.10-.0*k), (s*.78, y, r+.055+.022*k), (s*.78, y+.34-.05*k, Y0-.10)], .013, 'fe', 5 if not LOIN else 3, 5 if not LOIN else 1)
    lisr([(0, -LL+.4, .50), (0, -LL-.6, .34), (0, -LL-1.75, .07)], [.055, .048, .035], 'b1', F_(9, 6) if not LOIN else 4, 3 if not LOIN else 1); LOIN or (tube([(0, -LL-1.74+.05*math.cos(t), .12+.05*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .012, 'fe', 6, L=9), [lathe(0, -LL-.6-q*.5, .34-q*.115, [(.056, -.02), (.056, .02)], 'fe', 8, L=9) for q in (0, 1)])
    # le petit théâtre
    B(-LW, LW, -LL-.0, ZF, Y0-.0, Y0+.05, 'b3'); nappe([[(x, -LL-.004, z) for x in (-LW, LW)] for z in (Y0, Y0+.40)], 'kr2', vers=(0, -1, 0), L=9); [nappe([[(s*(LW-.01), y, z) for y in (-LL, ZF)] for z in (Y0, Y0+HB)], 'b1', vers=(-s, 0, 0), L=9) for s in S2]; nappe([[(x, ZF, z) for x in (-LW, LW)] for z in (Y0, Y0+HB)], 'b3', vers=(0, -1, 0), L=9)
    for i in range(3):
        c = (i-1)*.62; z = Y0+.20; w, h = .26, .145; nappe([[(c+a*w, -LL-.012, z+b*h) for a in S2] for b in S2], 'creme2', vers=(0, -1, 0), L=9); bonhomme(c, -LL-.014, z-h+.012, .235, (i+1) % 3)
        LOIN or profil([(c-w, z-h), (c+w, z-h), (c+w, z+h), (c-w, z+h)], [(0, .012-0), (-.003, .030), (.014, .034), (.026, .022), (.032, .006)], 'ko', L=9) if False else None
        if not LOIN:
            with G.at(0, -LL, 0): profil([(c-w, z-h), (c+w, z-h), (c+w, z+h), (c-w, z+h)], [(0, .012), (-.003, .030), (.014, .034), (.026, .022), (.032, .006)], 'ko', L=9)
    B(-LW-.08, LW+.08, -LL-.15, -LL+.08, Y0+.40, Y0+.455, 'b2', .014); B(-LW-.09, LW+.09, -LL-.165, -LL-.145, Y0+.41, Y0+.445, 'ko'); LOIN or [lisr([(e, -LL-.005, Y0+.26), (e, -LL-.05, Y0+.32), (e, -LL-.12, Y0+.40)], [.012, .022, .018], 'ko', 6, 3) for e in (-.93, -.31, .31, .93)]
    for s in S2:   # les colonnes torses dorées, les montants peints
        B(*sorted((s*.80, s*LW)), -LL-.02, -LL+.06, Y0+.45, Y0+HB, 'kv'); c = s*.90; y = -LL-.055
        lathe(c, y, Y0+.455, [(.062, 0), (.062, .05), (.05, .06), (.042, .09)] if not LOIN else [(.05, 0), (.05, .9)], 'ko', F_(12, 7) if not LOIN else 4, L=9)
        if not LOIN: [tube([(c+.020*math.cos(t+e), y+.020*math.sin(t+e), Y0+.54+.72*t/(6*pi)) for t in np.linspace(0, 6*pi, F_(48, 26))], .024, m, F_(6, 5), L=9) for e, m in ((0, 'ko'), (pi, 'kr'))]; lathe(c, y, Y0+1.25, [(.042, 0), (.050, .03), (.066, .09), (.075, .10), (.075, .14)], 'ko', F_(12, 7), L=9); [feuille((c+.04*math.cos(a), y+.04*math.sin(a), Y0+1.26), (.5*math.cos(a), .5*math.sin(a), 1), .10, .05, 'ko') for a in np.arange(7)*2*pi/7]
    B(-LW-.04, LW+.04, -LL-.10, -LL+.04, Y0+1.39, Y0+1.45, 'ko2'); nappe([[(x, -LL-.03, z) for x in (-LW, LW)] for z in (Y0+1.28, Y0+1.40)], 'kr2', vers=(0, -1, 0), L=9)
    if not LOIN:   # la frange violette, ses glands
        n = F_(26, 13); [lisr([(-.74+i*1.48/(n-1), -LL-.01, Y0+1.31), (-.74+i*1.48/(n-1), -LL-.014, Y0+1.24), (-.74+i*1.48/(n-1), -LL-.012, Y0+1.20)], [.022, .024, .012], 'kp', 6, 2) for i in range(n)]
        for i in range(5): c = -.60+i*.30; T = np.linspace(0, pi, 9); nappe([[(c-.15*math.cos(t), -LL-.045-.004*j, Y0+1.31-(.02+.055*j)*math.sin(t)) for t in T] for j in range(3)], 'kp', L=9); boule(c+.15, -LL-.05, Y0+1.27, .018, 'ko', (1, 1, 1.6), 7, 5)
    for z0, y, s in ((0, -LL-.005, -1), (0, LL+.005, 1)):   # les pignons
        P = [(-LW-.08, Y0+HB), (LW+.08, Y0+HB), (0, YR)]; pl([(a, y, b) for a, b in (P if s < 0 else P[::-1])], 'kv' if s < 0 else 'b1'); [lisr([(q*(LW+.10), y+s*.02, Y0+HB+.0), (q*.5, y+s*.02, (Y0+HB+YR)/2+.0), (0, y+s*.02, YR)], .022, 'ko', 5 if not LOIN else 3, 2 if not LOIN else 1) for q in S2]
    if not LOIN:   # la couronne, les volutes, les deux masques du théâtre
        z = Y0+HB+.15; y = -LL-.02; [volute(q*(.22+.21*j), y, z-.04-.05*j, q, .13-.02*j, 'ko', .014) for q in S2 for j in range(3)]; [pl([(a, y-.01, z+b) for a, b in P_], 'ko') for P_ in ([(-.13, -.05), (.13, -.05), (.145, .02), (-.145, .02)], [(-.145, .02), (-.05, .02), (-.17, .10)], [(-.07, .02), (.07, .02), (0, .15)], [(.05, .02), (.145, .02), (.17, .10)])]; [boule(a, y-.02, z+b, .020, m, nu=8, nv=5) for a, b, m in ((-.17, .115, 'kr'), (0, .165, 'kr'), (.17, .115, 'kr'), (0, -.01, 'kb'))]
        for q in S2:
            c = q*.56; zz = Y0+HB+.105; boule(c, y-.005, zz, .075, 'dent', (.85, .45, 1.1), F_(16, 9), F_(10, 6)); [boule(c+a*.028, y-.034, zz+.018, .014, 'noirc', (1.2, .4, .8), 8, 5) for a in S2]; lisr([(c-.032, y-.032, zz-.030-q*.010), (c, y-.038, zz-.030+q*.012), (c+.032, y-.032, zz-.030-q*.010)][:: 1], .009, 'kr', 6, 4)
    # le toit de toiles rapiécées : chaque pièce cousue, un peu gonflée
    q = np.random.default_rng(5); nx, ny = F_(5, 4) if not LOIN else 1, F_(13, 9) if not LOIN else 5
    for s in S2:
        for i in range(nx):
            for j in range(ny):
                f = lambda u, v: (s*(LW+.20)*u, -LL-.20+(2*LL+.40)*v, YR+.05-(YR-Y0-HB+.11)*u+.012*math.sin(u*pi*nx)*abs(math.sin(v*pi*ny))+(.02*math.sin(v*9)*u)); a, b, c, d = i/nx, (i+1)/nx, j/ny, (j+1)/ny; e = 2 if LOIN else 4; m = ('t0', 't1', 't2', 't1', 't0', 't2', 't0', 't1', 't2', 't3', 't4')[q.integers(0, 11)]
                nappe([[f(a+(b-a)*t, c+(d-c)*w) for t in np.linspace(0, 1, e)] for w in np.linspace(0, 1, e)], m, vers=(s*.4, 0, 1), L=9)
                if not LOIN and not MOB: lisr([(p[0], p[1], p[2]+.004) for p in (f(a, c), f((a+b)/2, c), f(b, c))], .005, 'dent', 4, 2)
        n = F_(18, 12) if not LOIN else 6; zE = Y0+HB-.06+.0; xE = s*(LW+.20)
        for i in range(n):   # le lambrequin et ses grelots
            a = -LL-.20+i*(2*LL+.4)/n; w = (2*LL+.4)/n; T = np.linspace(0, pi, F_(8, 5) if not LOIN else 4); pl([(xE+s*.004, a, zE), (xE+s*.004, a+w, zE)]+[(xE+s*(.012), a+w/2+w/2*math.cos(t), zE-.12-.10*math.sin(t)) for t in T], ('t0', 't1', 't2')[i % 3]); LOIN or (boule(xE+s*.012, a+w/2, zE-.245, .024, 'ko', nu=8, nv=6))
        lisr([(xE, -LL-.21, zE+.005), (xE, LL+.21, zE+.005)], .012, 'ko', 5 if not LOIN else 3, 1)
    n = F_(12, 8) if not LOIN else 5
    for i in range(n): a = -LW-.2+i*(2*LW+.4)/n; w = (2*LW+.4)/n; zz = lambda x: YR+.05-(YR-Y0-HB+.11)*abs(x)/(LW+.2); T = np.linspace(0, pi, F_(8, 5) if not LOIN else 4); pl([(a+w, -LL-.215, zz(a+w)), (a, -LL-.215, zz(a))]+[(a+w/2-w/2*math.cos(t), -LL-.22, zz(a+w/2-w/2*math.cos(t))-.07-.05*math.sin(t)) for t in T], ('t2', 't1', 't0')[i % 3])
    tube([(0, -LL-.25, YR+.06), (0, LL+.25, YR+.06)], .035, 'kv', 7 if not LOIN else 4, L=9); [lathe(0, s*(LL+.25), YR+.03, [(.05, 0), (.06, .03), (.03, .06), (.05, .10), (.055, .13), (.03, .17), (.012, .24), (0, .28)], 'ko', F_(10, 7) if not LOIN else 5, L=9) for s in (1,)]
    lathe(-.5, LL-.55, YR-.32, [(.075, 0), (.06, .04), (.056, .60), (.075, .62), (.075, .65), (.05, .66), (.05, .70), (.13, .72), (.02, .82), (0, .84)], 'fe', F_(14, 8) if not LOIN else 6, L=9)
    # l'arrière : la porte à deux vantaux, les pentures, le marchepied, les fanions
    with G.at(0, LL, 0, rz=pi):
        cote(-LW, LW, Y0, Y0+HB, .13); B(-.42, .42, -.03, 0, Y0+.02, Y0+1.36, 'ko2'); B(-.37, .37, -.045, 0, Y0+.04, Y0+.68, 'kr2'); B(-.37, .37, -.045, 0, Y0+.70, Y0+1.32, 'kr2')
        if not LOIN:
            for z in (Y0+.36, Y0+1.01): profil([(-.27, z-.20), (.27, z-.20), (.27, z+.20), (-.27, z+.20)], [(0, .046), (.006, .062), (.022, .062), (.034, .046)], 'ko', L=9) if True else None
            [feuille((.09*math.cos(a), -.052, Y0+.36+.09*math.sin(a)), (math.cos(a), -.1, math.sin(a)), .11, .06, 'ko') for a in np.arange(6)*pi/3]; [(lisr([(-.36, -.052, z), (-.10, -.054, z), (.02, -.052, z+.03)], [.014, .011, .004], 'fe', 5, 3)) for z in (Y0+.13, Y0+.60, Y0+.79, Y0+1.24)]; tube([(.29+.035*math.cos(t), -.07, Y0+.60+.035*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .008, 'ko', 5, L=9)
            for i in range(9): c = -.8+i*.2; z = Y0+HB+.02-.10*math.sin(i/8*pi); pl([(c-.07, -.05, z), (c+.07, -.05, z), (c, -.055, z-.17)][::1], ('t2', 't1', 't5', 't3')[i % 4])
            lisr([(-.9, -.05, Y0+HB+.04), (0, -.05, Y0+HB-.075), (.9, -.05, Y0+HB+.04)], .005, 'dent', 4, 6)
        for k in range(3): B(-.36, .36, -.31-k*.24, -.05-k*.24, Y0-.27-k*.27, Y0-.225-k*.27, 'b2')
        [lisr([(s*.37, -.04, Y0-.04), (s*.37, -.84, .02)], .024, 'b3', 5 if not LOIN else 3, 1) for s in S2]
    # le tonneau, la malle
    x, y = LW+.5, LL-.15; lathe(x, y, 0, [(.235, 0), (.27, .16), (.285, .36), (.27, .56), (.235, .72), (.215, .72), (.215, .69), (0, .69)], 'b0', F_(20, 12) if not LOIN else 8, L=9); [lathe(x, y, z, [(r, -.018), (r+.006, 0), (r-.001, .018)], 'fe', F_(20, 12) if not LOIN else 8, L=9) for z, r in ((.08, .256), (.22, .281), (.50, .281), (.64, .256))]
    with G.at(-LW-.55, LL-.55, 0, rz=.3):
        B(-.36, .36, -.22, .22, .02, .34, 'b1', .012); T = np.linspace(0, pi, F_(11, 7) if not LOIN else 5); nappe([[(x_, -.225*math.cos(t), .35+.14*math.sin(t)) for t in T] for x_ in (-.365, .365)], 'b0', L=9, vers=(0, 0, 1)); [pl([(s*.365, -.225*math.cos(t), .35+.14*math.sin(t)) for t in (T if s > 0 else T[::-1])], 'b0') for s in S2]
        for x_ in (-.25, .25): nappe([[(x_+e, -.232*math.cos(t), .35+.148*math.sin(t)) for t in T] for e in (-.025, .025)], 'fe', L=9, vers=(0, 0, 1)); B(x_-.025, x_+.025, -.23, .23, .0, .35, 'fe')
        B(-.05, .05, -.245, -.22, .27, .39, 'ko'); LOIN or [boule(a, -.232, z, .010, 'ko', nu=6, nv=4) for a in (-.25, .25) for z in (.06, .15, .24, .33)]
    for s in S2:   # la potence et la cage des deux lanternes
        x, y = s*(LW+.02), -LL-.27; lisr([(x, -LL+.02, Y0+1.30), (x, -LL-.10, Y0+1.41), (x, y, Y0+1.40), (x, y, Y0+1.36)], .012, 'fe', 6 if not LOIN else 3, 4 if not LOIN else 1); LOIN or lisr([(x, -LL, Y0+1.18), (x, -LL-.09, Y0+1.24), (x, -LL-.12, Y0+1.36)], .008, 'fe', 5, 4)
        lathe(x, y, Y0+1.23, [(.10, 0), (.105, .012), (.05, .07), (.03, .09), (.035, .10), (0, .13)], 'fe', 6, L=9); lathe(x, y, Y0+1.02, [(.0, -.05), (.03, -.02), (.075, 0), (.08, .02)], 'fe', 6, L=9); LOIN or [tube([(x+.07*math.cos(a), y+.07*math.sin(a), Y0+1.03), (x+.092*math.cos(a), y+.092*math.sin(a), Y0+1.24)], .006, 'fe', 4, L=9) for a in np.arange(6)*pi/3]
    # le cartouche de l'enseigne, sur le faîte
    y = -LL-.12; z = YR+.24; B(-.67, .67, y-.0, y+.02, z-.18, z+.18, 'kr2'); LOIN or [[volute(s*.52, y-.02, z+b*.20, s, .12*b, 'ko', .012) for b in S2] for s in S2]; [(lathe(s*.68, y, z-.19, [(.03, 0), (.05, .03), (.03, .07), (.04, .19), (.03, .31), (.05, .35), (.03, .39), (.045, .43), (0, .48)], 'ko', F_(10, 7) if not LOIN else 4, L=9)) for s in S2]; [B(s*.4-.015, s*.4+.015, y, y+.03, YR-.05, z-.16, 'fe') for s in S2]
    G.objet(N('i_fenetres')); [[nappe([[(s*(LW+.008), e+a*.225, Y0+.86+b*.245) for a in S2] for b in S2], 'chaud', vers=(s, 0, 0), L=9) for e in (.95, -.15)] for s in S2]
    G.objet(N('i_lanternes')); [lathe(s*(LW+.02), -LL-.27, Y0+1.05, [(.052, 0), (.072, .17)], 'lampe', 6, L=9) for s in S2]
    G.objet(N('rideau')); T = np.linspace(0, 1, F_(40, 20) if not LOIN else 9); nappe([[(t*.78, -.028*math.sin(t*30+.4*math.sin(v*5))*(.6+.6*v), .5-1.0*v-.012*math.cos(t*30)*(v > .99)) for t in T] for v in np.linspace(0, 1, 6 if not LOIN else 2)], 'kr', vers=(0, -1, 0), L=9); LOIN or [nappe([[(t*.78, -.034-.028*math.sin(t*30+.4*math.sin(v*5))*(.6+.6*v), .5-v) for t in T] for v in (a, a+.03)], 'ko', vers=(0, -1, 0), L=9) for a in (.90, .95)]
    G.objet(N('volet'))
    for s in S2:
        with G.at(s*.39, 0, 0): cote(-.385, .385, -.45, .45, .11, ('kv', 'kv2')); nappe([[(x, .03, z) for x in (-.385, .385)] for z in (-.45, .45)], 'b3', vers=(0, 1, 0), L=9); [B(-.385, .385, -.022, -.004, z-.028, z+.028, 'kr') for z in (-.34, .34)]; LOIN or ([lisr([(s*.37, -.028, z), (0, -.03, z), (-s*.12, -.028, z+.05), (-s*.18, -.028, z+.01)], [.016, .012, .010, .006], 'fe', 5, 4) for z in (-.34, .34)], cer(0, -.012, 0, .13, 'ko', 20), cer(0, -.016, 0, .115, 'kr2', 20), [pl([(0, -.020, 0), (.10*math.cos(a-.3)*.5, -.020, .10*math.sin(a-.3)*.5), (.10*math.cos(a), -.020, .10*math.sin(a)), (.10*math.cos(a+.3)*.5, -.020, .10*math.sin(a+.3)*.5)], 'ko') for a in np.arange(8)*pi/4])
def geran(c, y, z, w):   # la jardinière de géraniums
    q = np.random.default_rng(int(abs(c)*100)+3); n = F_(26, 12)
    for i in range(n): x = c+q.uniform(-w, w); a = q.uniform(0, 6.28); feuille((x, y+q.uniform(-.03, .03), z), (math.cos(a)*.7, math.sin(a)*.7-.3, .6), q.uniform(.05, .08), .05, ('tige', 'tige2', 'tige3')[i % 3])
    for i in range(F_(8, 5)): x = c+q.uniform(-w, w)*.9; yy = y+q.uniform(-.05, .02); h = z+q.uniform(.05, .11); [boule(x+q.uniform(-.018, .018), yy+q.uniform(-.018, .018), h+q.uniform(-.012, .012), .014, ('f0', 'f0b', 'f0')[j % 3], nu=6, nv=4) for j in range(F_(6, 3))]
# ---------- l'orgue de Barbarie : le buffet sculpté, ses tuyaux, sa voiture à bras
def orgue():
    G.objet(N('orgue')); X, Yb, z0, z1 = .55, .30, .77, 1.50; m = 'kr2'
    B(-X, X, -Yb, Yb, z0, z1, m); B(-X-.05, X+.05, -Yb-.05, Yb+.05, z0-.05, z0+.02, 'b2', .012); B(-X-.035, X+.035, -Yb-.035, Yb+.035, z0+.02, z0+.05, 'ko', .008)
    pf = [(-X-.0, z1), (X, z1), (X, z1+.10), (.34, z1+.13), (.30, z1+.32), (.16, z1+.42), (0, z1+.46), (-.16, z1+.42), (-.30, z1+.32), (-.34, z1+.13), (-X, z1+.10)]   # le fronton chantourné
    yf = -Yb-.03; n = len(pf); H_ = pf[2:]; [nappe([[(a, yf+e, z1*(1-q)+b*q) for a, b in H_] for q in (0, 1)], mm, vers=(0, -1 if e == 0 else 1, 0), L=9) for e, mm in ((0, m), (.05, 'b1'))]; [pl([(pf[i][0], yf, pf[i][1]), (pf[i][0], yf+.05, pf[i][1]), (pf[(i+1) % n][0], yf+.05, pf[(i+1) % n][1]), (pf[(i+1) % n][0], yf, pf[(i+1) % n][1])], 'ko') for i in range(n)]
    P3 = pf[2:]; tube([(a, yf-.006, b) for a, b in P3], .014, 'ko', 6 if not LOIN else 3, L=9); B(-X-.02, X+.02, yf-.02, Yb+.02, z1-.02, z1+.02, 'ko')
    # les trois baies de tuyaux, au centre en mitre
    B(-.47, .47, -Yb-.012, -Yb, z0+.30, z1-.04, 'noirc')
    for i in range(15 if not LOIN else 7):
        k = 15 if not LOIN else 7; t = (i/(k-1)-.5)*2; x = t*.43; h = .40-.17*abs(t)+.04*math.cos(t*9); r = .024 if not LOIN else .05; lathe(x, -Yb-.036, z0+.30, [(.006, 0), (r, .05), (r, h), (r-.004, h+.001), (r-.004, h-.03)], 'ko' if i % 2 == 0 else 'cuivre', F_(12, 7) if not LOIN else 4, L=9); LOIN or (B(x-.012, x+.012, -Yb-.062, -Yb-.052, z0+.352, z0+.362, 'noirc'), B(x-.015, x+.015, -Yb-.066, -Yb-.05, z0+.366, z0+.374, 'dent'))
    # le bas : le médaillon peint, la guirlande ; les côtés
    c = z0+.175
    for s, a in ((0, 0), (1, pi/2), (-1, -pi/2), (2, pi)):
        w = X if s in (0, 2) else Yb; d = Yb if s in (0, 2) else X
        with G.at(0, 0, 0, rz=a):
            y = -d; 
            if s == 0:
                pl([(.20*math.cos(t), y-.012, c+.105*math.sin(t)) for t in np.linspace(0, 2*pi, 25)[:-1]], 'creme2'); LOIN or [pl(q_, mm) for q_, mm in (([(-.18, y-.014, c-.04), (.18, y-.014, c-.04), (.13, y-.014, c-.085), (-.13, y-.014, c-.085)][::-1][::-1], 't5'), ([(-.012, y-.016, c+.03), (-.04, y-.016, c-.045), (.04, y-.016, c-.045), (.012, y-.016, c+.03)], 'cuivre'), ([(-.010, y-.017, c+.03), (.010, y-.017, c+.03), (0, y-.017, c+.09)], 'cuivre'))]
                tube([(.205*math.cos(t), y-.014, c+.110*math.sin(t)) for t in np.linspace(0, 2*pi, 33 if not LOIN else 11)], .012, 'ko', 6 if not LOIN else 3, L=9); LOIN or [[volute(q*.24, y-.012, c+b*.02, q, .10*b, 'ko', .011) for b in S2] for q in S2]; LOIN or [boule(q*.42, y-.012, c, .030, 'kb', (1, .5, 1), 9, 6) for q in S2]
            else:
                LOIN or (profil([(-w+.07, z0+.10), (w-.07, z0+.10), (w-.07, z1-.08), (-w+.07, z1-.08)], [(0, d+.002), (.006, d+.018), (.020, d+.018), (.030, d+.002)], 'ko', L=9), [feuille((.10*math.cos(q), y-.01, (z0+z1)/2+.10*math.sin(q)), (math.cos(q), -.12, math.sin(q)), .12, .07, 'ko') for q in np.arange(8)*pi/4], boule(0, y-.012, (z0+z1)/2, .045, 'kb', (1, .5, 1), 10, 6))
    for s in S2:   # les cariatides : pilastres à volutes
        lathe(s*.505, -Yb-.03, z0+.05, [(.04, 0), (.04, .03), (.026, .05), (.034, .16), (.020, .32), (.030, .46), (.042, .52), (.042, .60)] if not LOIN else [(.035, 0), (.035, .6)], 'ko', F_(10, 7) if not LOIN else 4, L=9); LOIN or (volute(s*.40, yf-.012, z1+.05, -s, .11, 'ko', .012), volute(s*.18, yf-.012, z1+.16, -s, .10, 'ko', .012), feuille((s*.02, yf-.01, z1+.28), (s*.5, -.1, 1), .15, .07, 'ko'), lathe(s*.55, yf+.02, z1+.10, [(.03, 0), (.04, .03), (.02, .06), (.035, .10), (0, .16)], 'ko', 9, L=9))
    LOIN or (boule(0, yf-.015, z1+.25, .055, 'dent', (.85, .5, 1.05), 14, 9), [boule(s*.020, yf-.040, z1+.262, .009, 'noirc', (1.2, .5, .8), 7, 4) for s in S2], lisr([(-.022, yf-.036, z1+.232), (0, yf-.042, z1+.222), (.022, yf-.036, z1+.232)], .006, 'kr', 5, 3), [feuille((0, yf-.01, z1+.27), (math.cos(a), -.05, math.sin(a)), .13, .05, 'ko') for a in np.arange(9)*2*pi/9])
    # la voiture à bras
    [B(s*.40-.03, s*.40+.03, -Yb-.02, Yb+.55, z0-.12, z0-.05, 'b1', .01) for s in S2]; tube([(-.40, Yb+.53, z0-.085), (.40, Yb+.53, z0-.085)], .022, 'b2', 8 if not LOIN else 4, L=9); tube([(-.62, .02, .40), (.62, .02, .40)], .022, 'fe', 7 if not LOIN else 4, L=9); [roue(s*.62, .02, .40, s, 'kv', 10, .024) for s in S2]
    for s in S2: lisr([(s*.40, -.26, z0-.10), (s*.40, .02, .43), (s*.40, .30, z0-.10)], .014, 'fe', 6 if not LOIN else 3, 5 if not LOIN else 1); lisr([(s*.36, -Yb+.02, z0-.08), (s*.38, -Yb-.02, .35), (s*.40, -Yb-.05, .0)], [.026, .020, .016], 'b1', 7 if not LOIN else 4, 2 if not LOIN else 1)
    lathe(.32, -.0, z1+.02, [(.10, 0), (.10, .012), (.085, .012), (.08, .10), (.10, .115)], 'zn', F_(14, 8) if not LOIN else 6, L=9)   # la sébile
    G.objet(N('manivelle'));   # (elle tourne autour de x)
    with G.at(0, 0, 0, rz=pi/2, rx=0): pass
    tube([(-.06, 0, 0), (.035, 0, 0)], .016, 'ko', 8 if not LOIN else 4, L=9); lisr([(.03, 0, 0), (.04, .02, .12), (.03, 0, .24)], [.020, .014, .018], 'ko', 7 if not LOIN else 4, 4 if not LOIN else 1); lisr([(.03, 0, .24), (.08, 0, .24), (.15, 0, .24)], [.014, .028, .022], 'b0', F_(9, 6) if not LOIN else 4, 3 if not LOIN else 1)
def chevalet():   # le chevalet de l'affiche ; le panneau penche de .18
    G.objet(N('chevalet')); f = lambda x, y, z: (x, y+(z-1.0)*.18, z)
    for s in S2: lisr([(s*.30, -.0-.18, 0), f(s*.27, -.02, 1.0), f(s*.20, -.02, 1.62)], .020, 'b1', 6 if not LOIN else 4, 1)
    lisr([(0, .52, 0), f(0, .02, 1.55)], .018, 'b1', 5 if not LOIN else 4, 1); w, h = .30, .445
    with G.at(0, 0, 1.0, rx=-.18): B(-w-.02, w+.02, -.035, -.012, -h-.02, h+.02, 'b3'); LOIN or profil([(-w, -h), (w, -h), (w, h), (-w, h)], [(0, .035), (-.004, .058), (.012, .066), (.028, .054), (.034, .034)], 'ko', L=9); B(-.36, .36, -.11, -.02, -h-.075, -h-.04, 'b2'); LOIN or [volute(s*.03, -.045, h+.05, s, .13, 'ko', .011) for s in S2]
# ---------- la fleuriste : l'étal de bois en gradins, les seaux de zinc, les fleurs une à une
def pet(p, d, l, w, m):   # un pétale : deux facettes en creux
    p = np.array(p, float); d = np.array(d, float); d /= np.linalg.norm(d); c = np.cross(d, [0, 0, 1.]); c = c/np.linalg.norm(c) if np.linalg.norm(c) > .05 else np.array([1., 0, 0]); G.add([tuple(p), tuple(p+d*l*.62+c*w*.55), tuple(p+d*l), tuple(p+d*l*.62-c*w*.55)], [np.array([[0, 1, 2], [0, 2, 3]])], m, L=99, ang=80)
def fleur(p, d, k, q, r=1.):
    p = np.array(p, float); d = np.array(d, float); d /= np.linalg.norm(d); a = np.cross(d, [.3, .9, .1]); a /= np.linalg.norm(a); b = np.cross(d, a); A, C = (f'f{k}', f'f{k}b'); at = lambda t, s, h: p+a*s*math.cos(t)+b*s*math.sin(t)+d*h
    if LOIN: boule(*p, .055*r, A, nu=5, nv=3); return
    if k == 3:   # la lavande : l'épi
        for j in range(F_(6, 4)): [boule(*at(t+j*.6, .011*r*(1.2-j*.12), -.05+.024*j), .0105*r, A if j % 2 else C, nu=4, nv=2) for t in np.arange(3)*2.09]
    elif k == 4:   # la marguerite
        for t in np.arange(F_(11, 7))*2*pi/F_(11, 7): o = at(t, .010, 0); pet(tuple(o), tuple(a*math.cos(t)+b*math.sin(t)+d*.25), .042*r, .017*r, A)
        boule(*(p+d*.004), .013*r, 'f1', nu=6, nv=3)
    elif k == 1:   # la tulipe
        for t in np.arange(6)*pi/3: e = t % 2.09 > 1; pet(tuple(at(t, .008, -.02)), tuple(d+(a*math.cos(t)+b*math.sin(t))*(.42 if e else .30)), .070*r, .042*r, A if e else C)
        boule(*(p+d*.012), .021*r, A, (1, 1, 1.2), 7, 5)
    else:   # la rose, la pivoine, le dahlia : des couronnes de pétales
        boule(*(p+d*.006), .017*r, A, nu=6, nv=3)
        for j, (n, s, o, l) in enumerate(((5, .008, .25, .034), (7, .014, .75, .040), (8, .016, 1.6, .044))[:F_(3, 2)]): [pet(tuple(at(t+j*.5, s, .004-j*.007)), tuple(d+(a*math.cos(t+j*.5)+b*math.sin(t+j*.5))*o), l*r, .036*r, C if (j == 2) == (k != 0) else A) for t in np.arange(n)*2*pi/n]
def seau(x, y, z, k, g):
    q = np.random.default_rng(g*7+k); n = F_(20, 12) if not LOIN else 7; lathe(x, y, z, [(.135, 0), (.14, .012), (.152, .10), (.158, .105), (.156, .115), (.172, .22), (.178, .225), (.176, .235), (.192, .31), (.200, .318), (.196, .328), (.182, .326), (.150, .20), (0, .20)] if not LOIN else [(.135, 0), (.195, .32), (0, .30)], ('zn', 'zn2')[g % 2], n, L=9)
    LOIN or [(boule(x+s*.196, y, z+.27, .018, 'zn2', nu=7, nv=5)) for s in S2]; LOIN or tube([(x+.196*math.cos(t), y-.06*math.sin(t)-.05*math.sin(t), z+.27-.10*math.sin(t)) for t in np.linspace(0, pi, 13)], .006, 'fe', 4, L=9)
    nf = (18 if k != 3 else 34) if not LOIN else 7; nf = nf if LOIN or not MOB else nf//2
    for i in range(nf):
        t = i*2.4+q.uniform(-.2, .2); u = math.sqrt((i+.5)/nf); h = (.62 if k != 3 else .60)-.17*u*u+q.uniform(-.03, .03); p = (x+.215*u*math.cos(t), y+.215*u*math.sin(t), z+h); d = (.75*u*math.cos(t), .75*u*math.sin(t)-.12, 1)
        LOIN or tube([(x+.10*u*math.cos(t), y+.10*u*math.sin(t), z+.24), p], .0055, 'tige', 3, L=9) if i % 2 == 0 else None; fleur(p, d, k, q, q.uniform(1.0, 1.3)*(1.25 if k in (0, 2, 5) else 1.15))
    for i in range(F_(20, 9) if not LOIN else 5): t = q.uniform(0, 6.28); u = q.uniform(.5, 1); feuille((x+.13*u*math.cos(t), y+.13*u*math.sin(t), z+.30+q.uniform(0, .12)), (math.cos(t)*.75, math.sin(t)*.75, q.uniform(.4, 1.1)), q.uniform(.13, .20)*(1.3 if LOIN else 1), .032 if k in (1, 3) else .060, ('tige', 'tige2', 'tige3')[i % 3])
def etal():
    G.objet(N('etal')); [B(-1.32+0, 1.32, -.50+i*.168, -.50+i*.168+.158, .70, .74, ('b0', 'b1', 'b2')[i % 3], .006) for i in range(6 if not LOIN else 1)]; LOIN and B(-1.32, 1.32, -.5, .5, .70, .74, 'b0')
    for x in (-1.2, 1.2):
        [B(x-.035, x+.035, y-.035, y+.035, 0, .70, 'b1') for y in (-.42, .42)]; B(x-.025, x+.025, -.42, .42, .22, .28, 'b1')
        LOIN or lisr([(x, -.40, .27), (x, .40, .67)], .018, 'b1', 4, 1)
    B(-1.2, 1.2, .39, .43, .58, .68, 'b1'); B(-1.2, 1.2, -.43, -.40, .56, .69, 'kv')
    LOIN or [pl([(-1.3+i*.2, -.505, .70), (-1.3+i*.2+.2, -.505, .70)]+[(-1.3+i*.2+.1+.1*math.cos(t), -.508, .56-.07*math.sin(t)) for t in np.linspace(0, pi, 7)], ('kv', 'dent')[i % 2]) for i in range(13)]
    g = 0
    for x, y, z, k in [(-1.0+i*.5, .15, .74, i) for i in range(5)]+[(-.75+i*.5, -.25, .74, (i+3) % 6) for i in range(4)]+[(-1.6+i*.64, -.95, 0, (i+1) % 6) for i in range(6)]: seau(x, y, z, k, g); g += 1
    if not LOIN:   # le papier d'emballage, la ficelle, les ardoises de prix
        with G.at(1.12, -.28, .80, rz=pi/2): tube([(0, -.16, 0), (0, .16, 0)], .055, 'papk', F_(14, 8), L=9)
        lathe(1.12, .10, .74, [(.05, 0), (.06, .03), (.05, .09), (0, .10)], 'papk', 10, L=9)
        for i in range(6): x = -1.6+i*.64; B(x-.06, x+.06, -1.170, -1.160, .16, .25, 'noirc'); B(x-.066, x+.066, -1.164, -1.152, .153, .257, 'b2'); B(x-.035, x+.005, -1.174, -1.169, .195, .203, 'dent'); B(x+.012, x+.032, -1.174, -1.169, .18, .22, 'dent')
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; roulotte(); orgue(); chevalet(); etal()
tout(False); tout(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/foire.pkl'; plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3)))
    if MOB: A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith('i_') else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith('i_'): plat(n); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); z = -.01 if n in ('roulotte', 'orgue', 'etal', 'chevalet') else -9; me = bpy.data.meshes.new('fond'); me.from_pydata([(-9, -9, z), (9, -9, z), (9, 9, z), (-9, 9, z)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.02).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/foire{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

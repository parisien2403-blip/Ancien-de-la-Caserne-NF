# Le mobilier des rues de Paris : bancs, réverbères, fontaine, bouquinistes, colonne Morris, entrée de métro de Guimard ; deux finesses (près / loin « _l »)
#   python mobilier.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers le passant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
for n, c in (('vert', '#234a37'), ('vertf', '#17352a'), ('latte', '#2f5a3e'), ('guim', '#3f6b52'), ('guimf', '#2c5040'), ('orchidee', '#f2a24a'), ('rouille', '#8a3f22'), ('dedans', '#8f2f24'), ('papier', '#efe6cf'), ('encre', '#2a2420'), ('ciel', '#a9c6d8'), ('couchant', '#eab27a'), ('nuit', '#25305a'), ('eau', '#5d8794'), ('faience', '#eef0ea'), ('bleu', '#1f4a8c'), ('mousse', '#8b8f6a')): mat(n, c)
mat('pierre', '#e4dac6', tex='taille', ech=1.4)
N = lambda n: n+('_l' if LOIN else '')
F_ = lambda a, b: a if not LOIN and not MOB else b
pl = lambda pts, m: G.add([tuple(p) for p in pts], [np.arange(len(pts))[None]], m, L=9)
def cerc(cx, y, cz, r, m, n=14, a0=0, a1=2*pi): pl([(cx+r*math.cos(t), y, cz+r*math.sin(t)) for t in np.linspace(a0, a1, n)[:None if a1-a0 < 6 else -1]], m)
def vue(x, y, z, w, h, k):   # une petite estampe découpée, face au passant : dix sujets parisiens
    c = lambda a, b, d, e, m, s=.004: pl([(x+a*w, y-s, z+b*h), (x+d*w, y-s, z+b*h), (x+d*w, y-s, z+e*h), (x+a*w, y-s, z+e*h)], m); k %= 10
    c(-.5, 0, .5, 1, 'papier', 0)
    if LOIN: c(-.4, .1, .4, .9, ('couchant', 'ciel', 'nuit', 'l0', 'l3')[k % 5], .006); return
    ciel = ('couchant', 'ciel', 'nuit', 'l3', 'ciel', 'papier', 'couchant', 'l0', 'ciel', 'nuit')[k]; c(-.42, .10, .42, .92, ciel); q = lambda P, m, s=.010: pl([(x+a*w, y-s, z+b*h) for a, b in P], m); o = ('encre', 'bleu', 'l3', 'encre', 'verdure', 'rouille', 'l4', 'papier', 'l6', 'or')[k]
    if k in (0, 3, 9): [q([(s*.02 if s > 0 else -.26, .16) if s < 0 else (.12, .16), (.26, .16) if s > 0 else (-.12, .16), (s*.05, .50) if s > 0 else (-.05+.06, .50), (s*.005, .50) if s > 0 else (-.09, .50)], o) for s in S2]; q([(-.09, .50), (.09, .50), (.012, .86), (-.012, .86)], o); c(-.17, .30, .17, .335, o, .013); c(-.10, .49, .10, .52, o, .013)   # la tour
    elif k in (1, 6): [c(s*.17-.09, .20, s*.17+.09, .74, o, .010) for s in S2]; c(-.2, .20, .2, .52, o, .010); cerc(x, y-.014, z+.45*h, .055*w, 'papier', 12); [c(a-.03, .20, a+.03, .31, 'papier', .014) for a in (-.17, 0, .17)]; [c(s*.17-.02, .56, s*.17+.02, .70, 'papier', .014) for s in S2]   # la cathédrale
    elif k in (2, 8): c(-.42, .10, .42, .38, 'eau', .007); c(-.42, .44, .42, .52, o, .010); [cerc(x+a*w, y-.012, z+.38*h, .10*w, o, 9, 0, pi) for a in (-.28, 0, .28)]; [cerc(x+a*w, y-.015, z+.36*h, .065*w, 'eau', 9, 0, pi) for a in (-.28, 0, .28)]; cerc(x+.22*w, y-.012, z+.76*h, .06*w, 'creme', 12)   # le pont
    elif k == 4: q([(-.10, .16), (.10, .16), (.07, .56), (-.07, .56)], 'rouille'); q([(-.08, .56), (.08, .56), (0, .66)], 'encre'); [q([(math.cos(a)*.03, .56+math.sin(a)*.03), (math.cos(a)*.30, .56+math.sin(a)*.24), (math.cos(a+.22)*.30, .56+math.sin(a+.22)*.24)], 'creme', .014) for a in np.arange(4)*pi/2+.5]; c(-.42, .10, .42, .18, 'verdure', .013)   # le moulin
    elif k == 5: q([(-.22, .20), (.22, .20), (.22, .46), (-.22, .46)], o); cerc(x, y-.012, z+.46*h, .15*w, o, 12, 0, pi); q([(-.03, .62), (.03, .62), (0, .78)], o, .013); [cerc(x+s*.19*w, y-.013, z+.46*h, .06*w, o, 9, 0, pi) for s in S2]   # le dôme
    else: [c(a, .16, a+.13, e, ('l1', 'l4', 'creme', 'l6')[i], .010) for i, (a, e) in enumerate(((-.38, .70), (-.22, .60), (.08, .66), (.24, .76)))]; q([(-.09, .10), (.08, .10), (.02, .52), (-.03, .52)], 'creme', .012)   # la ruelle
    c(-.30, .035, .30, .06, 'encre', .005)
# ---------- les bancs ----------
def bancs():
    G.objet(N('m_banc')); Y = .25   # le banc double de Davioud, dos à dos ; le siège du passant est à y = 0
    for x in (-.86, .86):
        if LOIN: [bx(x-.02, x+.02, Y+s*.34-.02, Y+s*.34+.02, 0, .42, 'fonte') for s in S2]; bx(x-.02, x+.02, Y-.02, Y+.02, 0, .95, 'fonte'); continue
        for s in S2: lisr([(x, Y+s*.36, 0), (x, Y+s*.31, .10), (x, Y+s*.27, .22), (x, Y+s*.36, .37)], [.032, .020, .020, .026], 'fonte', 6, 3); lisr([(x, Y+s*.02, .34), (x, Y+s*.24, .39), (x, Y+s*.46, .41)], [.024, .02, .014], 'fonte', 5, 3); volute(x, Y+s*.17, .23, .085, e=.028, m='fonte', sens=s); boule(x, Y+s*.36, .012, .042, 'fonte', (1, 1, .5), 7, 4)
        lisr([(x, Y, .0), (x, Y, .45), (x, Y, .93)], [.034, .024, .020], 'fonte', 6, 3); boule(x, Y, .965, .034, 'fonte', nu=8, nv=5); boule(x, Y, .52, .030, 'fonte', (1, 1, .6), 8, 4)
        with G.at(x, Y-.028, .67): profil([(-.05, -.06), (.05, -.06), (.05, .06), (-.05, .06)], [(0, 0), (.006, .010), (.05, .012)], 'fonte', L=9)
    for s in S2: [bx(-1.0, 1.0, *sorted((Y+s*(.075+.105*i), Y+s*(.165+.105*i))), .418+.005*abs(i-1.5), .448+.005*abs(i-1.5), 'latte', .010, L=.9) for i in range(4)]; [bx(-1.0, 1.0, *sorted((Y+s*.024, Y+s*.050)), z, z+.095, 'latte', .008, L=.9) for z in (.57, .74)]
    G.objet(N('m_bancg'))   # le banc « gondole » des squares : les lattes qui s'enroulent, les pieds de fonte à volutes
    C = [(-.27, .40), (-.20, .445), (-.08, .445), (.04, .425), (.14, .415), (.21, .46), (.25, .56), (.285, .68), (.32, .80), (.375, .885), (.43, .90)]; O = courbe([(0, a, b) for a, b in C], 4)
    L_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(O, axis=0), axis=1))]); n = 14 if not LOIN else 4
    for i in range(n):
        a, b = [np.array([np.interp(L_[-1]*(i+e)/n, L_, O[:, q]) for q in (1, 2)]) for e in (.10, .90)]; t = (b-a)/np.linalg.norm(b-a); nn = np.array([-t[1], t[0]])*.011
        G.add([(x, *(p+s*nn)) for x in (-.92, .92) for p, s in ((a, 1), (b, 1), (b, -1), (a, -1))], [np.array([[0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0], [0, 1, 2, 3], [7, 6, 5, 4]])], 'latte', L=.9, dehors=True)
    for x in (-.80, .80) if not LOIN else ():
        lisr([(x, a, b-.024) for a, b in C], .016, 'fonte', 5, 3); lisr([(x, -.30, 0), (x, -.24, .16), (x, -.17, .28), (x, -.24, .40)], [.028, .019, .019, .016], 'fonte', 6, 3); lisr([(x, .36, 0), (x, .28, .14), (x, .17, .26), (x, .20, .42)], [.028, .019, .019, .016], 'fonte', 6, 3); lisr([(x, -.17, .24), (x, 0, .17), (x, .17, .24)], .013, 'fonte', 5, 3); volute(x, .0, .31, .09, e=.028, m='fonte'); [boule(x, y, .012, .040, 'fonte', (1, 1, .5), 7, 4) for y in (-.30, .36)]
    G.objet(N('m_corbeille')); n = F_(20, 10)
    if LOIN: lathe(0, 0, .16, [(.20, 0), (.25, .56)], 'fonte', 8, L=9)
    else: [tube([(.20*math.cos(a), .20*math.sin(a), .16), (.215*math.cos(a), .215*math.sin(a), .45), (.27*math.cos(a), .27*math.sin(a), .74)], .008, 'fonte', 4, L=9) for a in np.arange(n)*2*pi/n]; [tube([(r*math.cos(t), r*math.sin(t), z) for t in np.linspace(0, 2*pi, 21)], .012, 'fonte', 5, L=9) for r, z in ((.20, .16), (.215, .45), (.27, .74))]
    lathe(0, 0, 0, [(.15, 0), (.13, .03), (.04, .06), (.03, .16)], 'fonte', 9, L=9); lathe(0, 0, .16, [(.19, 0), (.19, .012), (0, .012)], 'fonte', 12, L=9)
# ---------- les réverbères ----------
def lanterne(x, y, z, r, h):   # la cage de fonte à six pans et son chapeau ; le verre est à part
    if LOIN: lathe(x, y, z+h, [(r*1.15, 0), (r*.4, r*.8), (0, r*1.1)], 'fonte', 6, L=9); lathe(x, y, z-.08, [(.03, 0), (r*.72, .08)], 'fonte', 6, L=9); return
    A = np.arange(6)*pi/3; [tube([(x+r*.70*math.cos(a), y+r*.70*math.sin(a), z), (x+r*1.04*math.cos(a), y+r*1.04*math.sin(a), z+h)], .011, 'fonte', 4, L=9) for a in A]
    lathe(x, y, z-.10, [(.028, 0), (.05, .03), (r*.45, .055), (r*.76, .09), (r*.76, .115)], 'fonte', 12, L=9); lathe(x, y, z+h-.01, [(r*1.05, 0), (r*1.22, .015), (r*1.22, .04), (r*1.02, .065), (r*.62, r*.62), (r*.56, r*.75), (r*.64, r*.80), (r*.60, r*.95), (r*.28, r*1.25), (r*.10, r*1.35)], 'fonte', 12, L=9); boule(x, y, z+h+r*1.42, r*.17, 'fonte', (1, 1, 1.3), 7, 5)
    [feuille((x+r*1.18*math.cos(a), y+r*1.18*math.sin(a), z+h+.03), (.25*math.cos(a), .25*math.sin(a), 1), .075, .045, 'fonte') for a in A]
def fut(H, r=.075):   # le fût cannelé, sa base à feuilles d'acanthe, sa bague
    lathe(0, 0, 0, [(.21, 0), (.21, .07), (.185, .10), (.175, .14), (.165, .40), (.185, .45), (.185, .49), (.13, .56), (.11, .68), (.125, .74), (.125, .78), (r, .84), (r*.78, H*.72), (r*1.35, H*.735), (r*1.35, H*.755), (r*.72, H*.78), (r*.60, H*.95), (r*1.1, H*.97), (r*1.1, H*.985), (r*.5, H)] if not LOIN else [(.21, 0), (.17, .45), (.10, .75), (r, .9), (r*.6, H)], 'fonte', F_(14, 8) if not LOIN else 6, L=9)
    if LOIN: return
    for a in np.arange(8)*pi/4: c, s = math.cos(a), math.sin(a); tube([(r*.98*c, r*.98*s, .90), (r*.80*c, r*.80*s, H*.70)], .010, 'fonte', 4, L=9); feuille((.115*c, .115*s, .55), (.30*c, .30*s, 1), .26, .09, 'fonte'); feuille((r*.72*c, r*.72*s, H*.755), (.35*c, .35*s, 1), .16, .05, 'fonte')
    for a in np.arange(4)*pi/2: c, s = math.cos(a), math.sin(a); boule(.172*c, .172*s, .27, .045, 'fonte', (1, 1, 1.5), 7, 5)
def reverberes():
    G.objet(N('m_reverbere')); fut(4.12); lanterne(0, 0, 4.20, .19, .46); LOIN or lisr([(-.30, 0, 3.86), (0, 0, 3.90), (.30, 0, 3.86)], .014, 'fonte', 5, 3); LOIN or [boule(s*.31, 0, 3.86, .024, 'fonte', nu=7, nv=5) for s in S2]
    G.objet(N('lum_reverbere')); lathe(0, 0, 4.21, [(.13, 0), (.185, .44)], 'lampe', 6, L=9)
    G.objet(N('m_double')); fut(4.05, .085); [lanterne(s*.62, 0, 3.80, .18, .42) for s in S2]; boule(0, 0, 4.30, .07, 'fonte', (1, 1, 1.6), 8, 6); lathe(0, 0, 4.02, [(.06, 0), (.085, .06), (.05, .12), (.07, .2)], 'fonte', 9, L=9)
    for s in S2: lisr([(0, 0, 3.55), (s*.22, 0, 3.42), (s*.46, 0, 3.44), (s*.62, 0, 3.72)], [.030, .024, .020, .024], 'fonte', 6 if not LOIN else 4, 4 if not LOIN else 1); LOIN or (volute(s*.27, 0, 3.68, .15, s=s, e=.028, m='fonte', plan='xz'), feuille((s*.30, 0, 3.43), (s*.8, 0, -.5), .16, .06, 'fonte'))
    G.objet(N('lum_double')); [lathe(s*.62, 0, 3.81, [(.123, 0), (.175, .40)], 'lampe', 6, L=9) for s in S2]
# ---------- les caisses de Versailles, les buis, l'ardoise du menu, la potence ----------
def verdures():
    def caisse(a, h):
        for s in S2: [bx(*sorted((s*a, s*(a-.09))), *sorted((t*a, t*(a-.09))), 0, h+.05, 'latte', .010, L=.9) for t in S2]; [boule(s*(a-.045), t*(a-.045), h+.10, .055, 'latte', nu=9, nv=6) for t in S2] if not LOIN else 0
        for q in range(4):
            with G.at(0, 0, 0, rz=q*pi/2): bx(-a+.05, a-.05, -a+.02, -a+.06, .08, h, 'latte', .006, L=.9); bx(-a+.04, a-.04, -a+.0, -a+.06, h-.06, h+.02, 'latte', .010, L=.9); bx(-a+.04, a-.04, -a+.0, -a+.06, .06, .13, 'latte', .010, L=.9); LOIN or profil([(-a+.16, .20), (a-.16, .20), (a-.16, h-.12), (-a+.16, h-.12)], [(0, a-.02), (.008, a+.006), (.024, a+.006), (.034, a-.02)], 'latte', L=.9)
        nappe([[(x, y, h-.04) for x in (-a+.06, a-.06)] for y in (-a+.06, a-.06)], 'terre', vers=(0, 0, 1))
    G.objet(N('m_caisseg')); caisse(.62, .62); G.objet(N('m_buis')); caisse(.27, .46); R = np.random.default_rng(3)
    if LOIN: lathe(0, 0, .46, [(.05, 0), (.30, .18), (.26, .45), (.05, 1.05)], 'feuille2', 7, L=9); return
    tube([(0, 0, .40), (0, 0, .70)], .022, 'chenef', 6, L=9); lathe(0, 0, .52, [(.02, 0), (.26, .10), (.27, .22), (.17, .55), (.02, .98)], 'verdure', 9, L=9)
    for i in range(F_(620, 260)):
        t = R.random()**1.4; a = R.uniform(0, 6.3); r = np.interp(t, [0, .10, .22, .6, 1], [.18, .30, .31, .19, .02])*R.uniform(.92, 1.06); p = np.array([r*math.cos(a), r*math.sin(a), .52+t]); d = np.array([math.cos(a), math.sin(a), .5])+R.normal(0, .5, 3); d /= np.linalg.norm(d); u = np.cross(d, R.normal(0, 1, 3)); u /= np.linalg.norm(u); v = np.cross(d, u); e = F_(.034, .052); G.add([p-u*e*.6, p-v*e, p+u*e*.6, p+v*e], [np.array([[0, 1, 2, 3]])], ('feuille', 'feuille2', 'feuille2')[i % 3], L=9)
def divers():
    G.objet(N('m_ardoise'))   # l'ardoise des plats du jour, sur ses pieds de bois tourné
    with G.at(0, 0, 0, rx=-.14): bx(-.36, .36, -.02, .02, .22, 1.28, 'encre', .004, L=9); [bx(*sorted((s*.33, s*.39)), -.035, .035, 0, 1.30, 'chene', .010, L=9) for s in S2]; [bx(-.39, .39, -.035, .035, a, a+.06, 'chene', .010, L=9) for a in (.20, 1.26)]; LOIN or profil([(-.24, 1.32), (.24, 1.32), (.16, 1.42), (0, 1.47), (-.16, 1.42)], [(0, -.02), (.0, .03), (.02, .035), (.10, .03)], 'chene', L=9)
    with G.at(0, .30, 0, rx=.14): [bx(*sorted((s*.33, s*.38)), -.02, .02, 0, 1.22, 'chene', .008, L=9) for s in S2]
    G.objet(N('m_potence'))   # la potence de fer forgé : le bras, la grande volute, l'ovale de tôle (peint dans le jeu)
    bx(-.02, .02, -1.30, 0, .30, .34, 'fonte', .006, L=9); bx(-.05, .05, -.03, .02, -.42, .48, 'fonte', .010, L=9); lisr([(0, 0, -.36), (0, -.34, -.22), (0, -.55, .08), (0, -.62, .30)], .014, 'fonte', 5, 4)
    if not LOIN: volute(0, -.24, .12, .16, e=.022, m='fonte'); volute(0, -1.32, .40, .09, e=.026, m='fonte'); boule(0, 0, .52, .05, 'fonte', nu=8, nv=6); [tube([(0, y, .31), (0, y, .13)], .007, 'fonte', 4, L=9) for y in (-.72, -1.14)]
    A = np.linspace(0, 2*pi, 25 if not LOIN else 11); tube([(0, -.93+.46*math.cos(t), -.17+.31*math.sin(t)) for t in A], .020, 'or', 5, L=9)
    G.objet(N('m_carotte'))   # la carotte rouge des bureaux de tabac
    G.add([(x, y, z) for x in (-.09, .09) for y, z in ((-.52, -.62), (-.30, 0), (-.52, .62), (-.74, 0))], [np.array([[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'rouge', L=9, dehors=True); [bx(-.02, .02, -.44, 0, z-.02, z+.02, 'fonte', .004, L=9) for z in (-.28, .28)]; LOIN or [tube([(s*.095, -.52, -.60), (s*.095, -.31, 0), (s*.095, -.52, .60), (s*.095, -.73, 0), (s*.095, -.52, -.60)], .012, 'creme', 4, L=9) for s in S2]
# ---------- les bouquinistes ----------
def livre_plat(x, y, z, k, rx=-.35, w=.15, h=.215):   # un livre présenté de face : la couverture, le titre, la vignette
    with G.at(x, y, z, rx=rx):
        bx(-w/2, w/2, 0, .024, 0, h, f'l{k % 10}', .003, L=9); c = ('creme', 'or', 'papier', 'encre')[k % 4] if k % 10 != 5 else 'rouge'
        if LOIN: return
        pl([(a*w, -.002, b*h) for a, b in ((-.38, .74), (.38, .74), (.38, .90), (-.38, .90))], c); k % 3 and pl([(a*w, -.002, b*h) for a, b in ((-.22, .64), (.22, .64), (.22, .68), (-.22, .68))], c)
        if k % 3 == 0: cerc(0, -.002, h*.36, w*.26, c, 11)
        elif k % 3 == 1: pl([(a*w, -.002, b*h) for a, b in ((-.34, .10), (.34, .10), (.34, .54), (-.34, .54))], ('ciel', 'couchant', 'papier')[k % 3]); pl([(a*w, -.004, b*h) for a, b in ((-.20, .10), (.20, .10), (.02, .46))], 'encre')
        else: [pl([(a*w, -.002, b*h) for a, b in ((-.30, .16+.12*q), (.30, .16+.12*q), (.30, .20+.12*q), (-.30, .20+.12*q))], c) for q in range(3)]
def dos(Y, H, k):   # (10.437) le dos des boîtes, vu du fleuve : les planches, les pentures, les cornières rivetées, le crochet qui tient au parapet
    if LOIN: [bx(-1.0, 1.0, .388, .397, Y+z, Y+z+.03, 'vertf', .002, L=.9) for z in (.0, H-.04)]; return
    e = np.r_[np.arange(0, H, .165), H]; [bx(-.985, .985, .386, .400, a+Y+.004, b+Y-.004, ('vert', 'vert', 'vertf')[(i*2+k) % 3], .005, L=.9) for i, (a, b) in enumerate(zip(e, e[1:])) if b-a > .04]
    for x in (-.985, -.34, .34, .985): bx(x-.022, x+.022, .396, .411, Y+.01, Y+H-.01, 'vertf', .004, L=.9); MOB or [boule(x, .412, Y+z, .010, 'fonte', nu=5, nv=3) for z in np.arange(.08, H-.04, .165)]
    for x in (-.66, .66): bx(x-.03, x+.03, .400, .414, Y+H-.34, Y+H-.02, 'fonte', .004, L=.9); tube([(x-.05, .418, Y+H-.02), (x+.05, .418, Y+H-.02)], .014, 'fonte', 6, L=9); bx(x-.028, x+.028, .39, .47, Y-.02, Y, 'fonte', .003, L=.9); bx(x-.028, x+.028, .455, .47, Y-.20, Y, 'fonte', .003, L=.9)
def boite_b(k):
    global R_
    R_ = np.random.default_rng(40+k); Y = 1.12; G.objet(N(f'm_boite{k}')); m, i_ = 'vert', ('dedans', 'mousse', 'papier')[k]
    bx(-1.0, 1.0, -.39, .39, Y, Y+.05, 'vertf', .008, L=.9); bx(-1.0, 1.0, -.39, -.365, Y, Y+.50, m, .006, L=.9); bx(-1.0, 1.0, .365, .39, Y, Y+1.62, m, .006, L=.9); [bx(*sorted((s*1.0, s*.975)), -.39, .39, Y, Y+.60, m, .006, L=.9) for s in S2]; nappe([[(x, .362, z) for x in (-.97, .97)] for z in (Y+.4, Y+1.6)], i_, vers=(0, -1, 0))
    if not LOIN:   # la tôle nervurée, les cornières rivetées, les cadenas
        [bx(-1.01, 1.01, -.402, -.385, Y+z, Y+z+.035, 'vertf', .005, L=.9) for z in (.0, .465)]; [bx(x-.018, x+.018, -.402, -.385, Y+.03, Y+.47, 'vertf', .005, L=.9) for x in (-.985, -.34, .34, .985)]; [boule(x, -.404, Y+z, .010, 'laiton', nu=5, nv=3) for x in (-.985, -.34, .34, .985) for z in (.06, .16, .26, .36, .44)]; bx(-.05, .05, -.43, -.40, Y+.40, Y+.49, 'laiton', .010, L=9)
    dos(Y, 1.62, k); q = lambda t: (.39-1.12*t, Y+1.62+.12*t); a, b = q(0), q(1); G.add([(x, y, z+e) for x in (-1.03, 1.03) for y, z in (a, b) for e in (0, .035)], [np.array([[0, 1, 5, 4], [2, 6, 7, 3], [0, 4, 6, 2], [1, 3, 7, 5], [0, 2, 3, 1], [4, 5, 7, 6]])], m, L=.9, dehors=True); nappe([[(x, *(np.array(q(t))-(0, .004))) for x in (-.99, .99)] for t in (.03, .97)], i_, vers=(0, 0, -1))   # l'abattant levé en auvent
    if not LOIN: nappe([[(x, b[0]-.004, b[1]+.03-(.13 if e else 0)-(.035*abs(math.sin(x*3.05*pi)) if e else 0)) for x in np.linspace(-1.03, 1.03, 37 if not MOB else 19)] for e in (0, 1)], ('vertf', 'rouge', 'vertf')[k], vers=(0, -1, 0), L=9)
    [tube([(s*.96, -.36, Y+.50), (s*.96, b[0]+.10, b[1]-.01)], .010, 'fonte', 5, L=9) for s in S2]; bx(-.97, .97, -.34, .34, Y+.30, Y+.33, 'chene', .004, L=.9)
    for y, z in ((.19, .52), (.0, .43), (-.18, .34)): bx(-.965, .965, y-.02, y+.16, Y+z-.03, Y+z, 'chene', .004, L=.9); rayon(-.95, .95, y, Y+z, .225 if not LOIN else .23, prof=.14)
    bx(-1.0, 1.0, -.84, -.40, Y+.46, Y+.485, 'chene', .006, L=.9); [tube([(s*.88, -.80, Y+.46), (s*.88, -.41, Y+.14)], .011, 'fonte', 5, L=9) for s in S2]; bx(-1.0, 1.0, -.855, -.835, Y+.46, Y+.52, 'chenef', .005, L=.9)
    X = np.arange(-.90, .95, .182) if not LOIN else np.arange(-.86, .95, .40)
    for i, x in enumerate(X): [livre_plat(x+R_.normal(0, .006), y, Y+.487+z, int(R_.integers(40)), w=.15 if not LOIN else .3) for y, z in (((-.80, 0), (-.60, .02)) if not LOIN else ((-.72, 0),)) if R_.random() < .94]
    H = [(-.70, .44), (-.23, .44), (.24, .44), (.71, .44)]
    for i, (x, w) in enumerate(H): vue(x, .345, Y+.95, .40, .54, k*4+i); z = b[1]-.62; vue(x, b[0]+.05, z, .36, .50, k*3+i*3+1) if (i+k) % 4 != 3 else 0; LOIN or (i+k) % 4 == 3 or [bx(x+s*.12-.012, x+s*.12+.012, b[0]+.036, b[0]+.056, z+.48, z+.53, 'chene', .003, L=9) for s in S2]
    for i in range(4): x = -.72+i*.48; vue(x, -.415, Y-.36+.02, .38, .52 if (i+k) % 2 else .50, i*3+k+2) if (i+k) % 5 != 4 else 0
def bouquins():
    [boite_b(k) for k in range(3)]; Y = 1.12
    G.objet(N('m_boitef')); bx(-1.0, 1.0, -.39, .39, Y, Y+.52, 'vert', .008, L=.9); dos(Y, .49, 1)   # la boîte fermée : le couvercle en dos d'âne, les cornières, les cadenas
    U = np.linspace(-1, 1, 7 if not LOIN else 4); nappe([[(x, u*.41, Y+.52+.13*(1-u*u)) for x in (-1.02, 1.02)] for u in U], 'vert', vers=(0, 0, 1)); [pl([(s*1.02, u*.41*s, Y+.52+.13*(1-u*u)) for u in U], 'vert') for s in S2]; bx(-1.02, 1.02, -.42, .42, Y+.49, Y+.525, 'vertf', .008, L=.9)
    if not LOIN: [bx(x-.018, x+.018, -.402, -.385, Y+.02, Y+.50, 'vertf', .005, L=.9) for x in (-.985, -.34, .34, .985)]; [boule(x, -.404, Y+z, .010, 'laiton', nu=5, nv=3) for x in (-.985, -.34, .34, .985) for z in (.08, .20, .32, .44)]; [(bx(x-.035, x+.035, -.45, -.41, Y+.36, Y+.43, 'laiton', .010, L=9), tube([(x-.02, -.43, Y+.43), (x-.02, -.43, Y+.47), (x+.02, -.43, Y+.47), (x+.02, -.43, Y+.43)], .007, 'etain', 5, L=9), bx(x-.02, x+.02, -.425, -.405, Y+.44, Y+.56, 'fonte', .004, L=9)) for x in (-.66, .66)]; tube([(-1.04, -.22, Y+.25), (-1.04, .22, Y+.25)], .012, 'fonte', 5, L=9)
    G.objet(N('m_tourniquet')); tube([(0, 0, .08), (0, 0, 1.86)], .018, 'etain', 6, L=9); lathe(0, 0, 0, [(.26, 0), (.25, .03), (.05, .07), (.03, .12)], 'fonte', 12 if not LOIN else 6, L=9); boule(0, 0, 1.90, .035, 'laiton', nu=8, nv=6)
    for j, z in enumerate(np.arange(.42, 1.75, .19 if not LOIN else .40)):
        for q in range(6 if not LOIN else 4):
            with G.at(0, 0, 0, rz=q*2*pi/(6 if not LOIN else 4)+.2*j): vue(0, -.185, z, .135 if not LOIN else .25, .165 if not LOIN else .34, j*3+q); LOIN or (j % 2 == 0 and tube([(-.07, -.19, z), (.07, -.19, z)], .004, 'etain', 3, L=9))
    G.objet(N('m_chevalet')); [tube([(s*.30, -.16, 0), (s*.05, .06, 1.72)], .020, 'chene', 6, L=9) for s in S2]; tube([(0, .52, 0), (0, .06, 1.66)], .018, 'chene', 6, L=9); bx(-.36, .36, -.12, -.03, .70, .735, 'chene', .006, L=9)
    with G.at(0, -.075, .735, rx=-.12): LOIN or profil([(-.33, 0), (.33, 0), (.33, .86), (-.33, .86)], [(0, 0), (0, .03), (.02, .045), (.05, .02), (.055, .0)], 'or', L=9); vue(0, -.004, .04, .57, .78, 2)
# ---------- la fontaine de la petite place ----------
def tete_lion(x, y, z, r):   # le mascaron de lion, la gueule ouverte par où sort l'eau
    from glaise import Glaise, reduire
    g = Glaise((-1.3, -1.3, -1.3), (1.3, .4, 1.3), .042 if not MOB else .06); E, M = g.ell, g.meche; E((0, 0, .05), (.70, .45, .72), .1); E((0, -.62, -.16), (.30, .34, .22), .12); E((0, -.50, .16), (.15, .40, .13), .10); E((0, -.92, -.02), (.16, .08, .08), .05); E((0, -.55, -.52), (.24, .26, .10), .08); E((0, -.74, -.38), (.20, .30, .075), .04, True)
    for s in S2:
        E((s*.30, -.46, .16), (.12, .12, .075), .06, True); E((s*.30, -.40, .15), (.085, .08, .06), .02); M([(s*.08, -.60, .30), (s*.28, -.58, .36), (s*.50, -.40, .24)], [.07, .08, .05], .06); E((s*.20, -.80, -.20), (.15, .16, .13), .08); E((s*.58, -.12, .62), (.17, .10, .19), .08); E((s*.58, -.22, .62), (.09, .08, .11), .04, True)
        for q in range(8): a = .12+q*.38; M([(s*.52*math.sin(a), -.30+.02*q, .60*math.cos(a)+.02), (s*.86*math.sin(a+.05), -.26+.02*q, .90*math.cos(a+.05)), (s*1.14*math.sin(a+.16), -.06, 1.12*math.cos(a+.16))], [.13, .15, .04], .05)
        for q in range(3): M([(s*(.05+.16*q), -.50+.08*q, -.60), (s*(.06+.18*q), -.42+.08*q, -.95), (s*(.02+.20*q), -.20, -1.20+.05*q)], [.09, .11, .03], .05)
    V, F = reduire(*g.peau(2), 2600 if not MOB else 700)
    with G.at(x, y, z, sc=r): G.add(V, [F], 'pierre', L=99, ang=70)
def fontaine():
    G.objet(N('m_fontaine'))
    if LOIN:
        with G.at(0, 0, 0, rz=pi/8): lathe(0, 0, 0, [(3.6, 0), (3.6, .16), (3.3, .16), (3.3, .32), (3.0, .34), (3.0, .84), (3.14, .90), (3.10, 1.0), (2.86, 1.0), (2.86, .42)], 'pierre', 8, L=9)
    if LOIN: lathe(0, 0, .42, [(1.0, 0), (.9, .5), (.52, .95), (.38, 1.5), (.52, 1.9), (1.1, 2.1), (1.68, 2.35), (1.66, 2.46), (.8, 2.3), (.18, 2.5), (.2, 3.15), (.55, 3.35), (.87, 3.5), (.86, 3.6), (.2, 3.5), (.1, 3.75), (.2, 4.0), (.0, 4.4)], 'pierre', 14, L=9); return
    oc = lambda r: [(r*math.cos(a), r*math.sin(a)) for a in np.arange(8)*pi/4+pi/8]; sg = F_(48, 28)
    for q in range(8): a0, a1 = q*pi/4+pi/8, q*pi/4+3*pi/8; nappe([[((3.0+e/math.cos(pi/8))*math.cos(a), (3.0+e/math.cos(pi/8))*math.sin(a), z) for a in (a0, a1)] for e, z in [(.66, 0), (.66, .13), (.62, .16), (.34, .16), (.34, .29), (.30, .32), (.06, .32), (.06, .40), (.02, .44), (-.02, .46), (-.02, .78), (.03, .81), (.12, .85), (.15, .90), (.15, .96), (.10, 1.00), (-.12, 1.00), (-.14, .96), (-.14, .30)]], 'pierre', L=.5)
    G.add([(r*.96, q*.96, .42) for r, q in oc(3.0)], [np.arange(8)[None]], 'mousse', L=.8)
    ap = 3.0*math.cos(pi/8)
    for q in range(8):   # les panneaux du bassin : la moulure, la guirlande de fruits et ses rubans
        with G.at(0, 0, 0, rz=q*pi/4): 
            with G.at(0, -ap+.02, .62): profil([(-.92, -.13), (.92, -.13), (.92, .13), (-.92, .13)], [(0, 0), (.008, .026), (.028, .026), (.040, .002), (.06, -.004)], 'pierre', L=.6); T = np.linspace(-1, 1, F_(17, 9)); [boule(.62*t, -.028, .075-.12*(1-t*t), .034+.012*math.cos(t*20), 'pierre', nu=7, nv=5) for t in T]; [(boule(s*.66, -.02, .08, .045, 'pierre', nu=8, nv=5), lisr([(s*.66, -.022, .06), (s*.72, -.03, -.02), (s*.69, -.02, -.10)], [.018, .014, .008], 'pierre', 5, 3)) for s in S2]
    lathe(0, 0, .42, [(1.02, 0), (1.02, .40), (.96, .46), (.90, .50), (.80, .56), (.74, .64), (.74, .70)], 'pierre', sg, L=.5)
    lathe(0, 0, 1.12, [(.74, 0), (.70, .05), (.58, .10), (.52, .20), (.50, .28), (.54, .34), (.50, .40), (.42, .52), (.36, .78), (.40, .98), (.50, 1.10), (.52, 1.16)], 'pierre', sg, L=.4)   # le balustre
    for a in np.arange(F_(16, 10))*2*pi/F_(16, 10): c, s = math.cos(a), math.sin(a); feuille((.49*c, .49*s, 1.50), (.10*c, .10*s, 1), .42, .16, 'pierre'); feuille((.40*c, .40*s, 2.06), (.62*c, .62*s, .8), .30, .15, 'pierre')
    n = F_(24, 14)
    def vasque(z, R, r0, h):   # la coupe à godrons, son bord d'oves, son creux
        lathe(0, 0, z, [(r0, 0), (r0*1.25, h*.06), (R*.62, h*.32), (R*.88, h*.66), (R*.95, h*.80), (R*1.02, h*.84), (R*1.05, h*.92), (R*1.03, h), (R*.94, h), (R*.90, h*.90), (R*.5, h*.62), (0, h*.55)], 'pierre', sg, L=.4)
        for a in np.arange(n)*2*pi/n: c, s = math.cos(a), math.sin(a); lisr([(r0*1.2*c, r0*1.2*s, z+h*.06), (R*.64*c, R*.64*s, z+h*.33), (R*.90*c, R*.90*s, z+h*.68)], [R*.03, R*.075, R*.10], 'pierre', 6, 3)
        for a in (np.arange(n*2)+.5)*pi/n: boule(R*1.04*math.cos(a), R*1.04*math.sin(a), z+h*.92, R*.034, 'pierre', (1, 1, 1.2), 6, 4)
    vasque(2.26, 1.62, .50, .62); lathe(0, 0, 2.60, [(.34, 0), (.34, .14), (.24, .20), (.17, .36), (.15, .60), (.20, .84), (.26, .96), (.26, 1.04)], 'pierre', sg//2, L=.4); [feuille((.17*math.cos(a), .17*math.sin(a), 3.28), (.35*math.cos(a), .35*math.sin(a), 1), .26, .10, 'pierre') for a in np.arange(8)*pi/4]
    vasque(3.60, .84, .24, .42); lathe(0, 0, 3.82, [(.16, 0), (.16, .16), (.09, .24), (.08, .36), (.15, .44), (.16, .50)], 'pierre', 16, L=9)
    for j in range(9):   # la pomme de pin, écaille par écaille
        t = j/8; r = .19*math.sin(pi*(.18+.74*t))**.8; [feuille((r*.86*math.cos(a), r*.86*math.sin(a), 4.30+.44*t), (.9*math.cos(a)*(1-t), .9*math.sin(a)*(1-t), .9), .10, .085, 'pierre') for a in np.arange(9)*2*pi/9+(j % 2)*pi/9]
    lathe(0, 0, 4.30, [(.13, 0), (.17, .12), (.15, .30), (.03, .50)], 'pierre', 12, L=9)
    for q in range(4):   # quatre lions qui crachent l'eau ; entre eux, quatre dauphins la tête en bas
        with G.at(0, 0, 0, rz=q*pi/2+pi/4): tete_lion(0, -1.02, 1.20, .27)
        with G.at(0, 0, 0, rz=q*pi/2): lisr([(0, -.92, 1.12), (0, -.98, 1.30), (0, -.80, 1.52), (.04, -.58, 1.72), (.0, -.56, 1.98), (0, -.74, 2.16)], [.15, .17, .13, .10, .065, .03], 'pierre', 10, 5); boule(0, -1.06, 1.08, .13, 'pierre', (.8, 1.3, .7), 10, 7); [feuille((0, -.72, 2.12), (s*.8, -.5, .45), .24, .13, 'pierre') for s in S2]; [feuille((s*.13, -.95, 1.30), (s*.9, -.1, .4), .22, .11, 'pierre') for s in S2]; [boule(s*.10, -1.08, 1.17, .030, 'pierre', nu=7, nv=5) for s in S2]; feuille((0, -.98, 1.45), (0, -.6, 1), .18, .10, 'pierre')
# ---------- la colonne Morris ----------
def morris():
    G.objet(N('m_morris')); n = F_(32, 18) if not LOIN else 12; lathe(0, 0, 0, [(1.02, 0), (1.02, .12), (.96, .16), (.96, .40), (1.0, .44), (.98, .50), (.88, .56), (.86, .60)] if not LOIN else [(1.02, 0), (.96, .4), (.86, .6)], 'vert', n, L=9)
    lathe(0, 0, 3.14, [(.86, 0), (.92, .04), (.92, .10), (.89, .14), (.89, .46), (.94, .50), (1.02, .56), (1.10, .64), (1.24, .70), (1.27, .74), (1.27, .80), (1.16, .84)] if not LOIN else [(.86, 0), (.89, .46), (1.27, .74), (1.16, .84)], 'vert', n, L=9)
    dm = lambda t: (1.12*math.cos(t*pi/2*.92)**.75*(1-.10*math.sin(pi*t))+.04, 3.98+1.02*math.sin(t*pi/2*.92)**1.15); lathe(0, 0, 0, [dm(t) for t in np.linspace(0, 1, 9 if not LOIN else 4)], 'vertf', n, L=9); lathe(0, 0, 4.96, [(.24, 0), (.24, .06), (.16, .12), (.12, .22), (.20, .32), (.20, .40), (.10, .50), (.05, .62), (.08, .70), (.03, .78), (.01, 1.0)], 'vert', 12 if not LOIN else 6, L=9)
    if LOIN: return
    k = F_(26, 16)
    for j in range(F_(9, 5)):   # les écailles du dôme
        nj = F_(9, 5); (r0, z0), (r1, z1) = dm(j/nj), dm(min(1, (j+1.25)/nj))
        for i in range(k): a = (i+.5*(j % 2))*2*pi/k; h = pi/k*.96; G.add([((r+e)*math.cos(a+q*h), (r+e)*math.sin(a+q*h), z) for q, r, z, e in ((0, r0, z0-.03, .045), (.7, r0, z0+.015, .035), (1, (r0+r1)/2, (z0+z1)/2, .015), (.8, r1, z1, .004), (-.8, r1, z1, .004), (-1, (r0+r1)/2, (z0+z1)/2, .015), (-.7, r0, z0+.015, .035))], [np.arange(7)[None]], ('vert', 'vertf')[(i+j) % 2], L=9)
    for i in range(12):   # la dentelle de fonte sous l'auvent, les feuilles d'acanthe, les perles d'or
        a = i*pi/6; c, s = math.cos(a), math.sin(a); feuille((.92*c, .92*s, 3.62), (.75*c, .75*s, .6), .30, .16, 'vert'); feuille((1.0*c, 1.0*s, .44), (.12*c, .12*s, -1), .22, .16, 'vertf'); boule(1.27*c, 1.27*s, 3.91, .035, 'or', nu=7, nv=5)
    for i in range(F_(48, 24)): a = (i+.5)*2*pi/F_(48, 24); feuille((1.25*math.cos(a), 1.25*math.sin(a), 3.86), (0, 0, -1), .13, .12, 'vert')
    for z in (.70, 3.10): lathe(0, 0, z-.02, [(.86, 0), (.885, .015), (.885, .035), (.86, .05)], 'or', n, L=9)
# ---------- l'entrée de métro d'Hector Guimard : la balustrade à écussons, les deux candélabres en tige de muguet ----------
def ecusson(x, z, m='guim'):   # l'écusson de fonte moulée, aux lignes de plante
    P = [(-.02, .40), (-.20, .37), (-.27, .22), (-.24, .02), (-.29, -.18), (-.17, -.36), (0, -.42), (.17, -.36), (.29, -.18), (.24, .02), (.27, .22), (.20, .37), (.02, .40)]
    with G.at(x, 0, z):
        if LOIN: profil(P, [(0, 0), (.02, .03), (.08, .015)], m, L=9); return
        profil([tuple(q) for q in courbe([(a, 0, b) for a, b in P]+[(P[0][0], 0, P[0][1])], 2)[:-1][:, [0, 2]]], [(0, -.02), (0, .016), (.016, .034), (.036, .034), (.055, .014), (.11, .012)], m, L=9); [lisr([(s*.03, -.02, .34), (s*.13, -.045, .20), (s*.05, -.055, .02), (s*.15, -.045, -.14), (s*.04, -.03, -.33)], [.016, .024, .034, .024, .012], m, 6, 4) for s in S2]; boule(0, -.045, .03, .055, m, (.8, .6, 1.5), 9, 6); boule(0, -.035, -.24, .04, m, (1, .6, 1.2), 8, 5)
def metro():
    X0, X1, ZA, ZB = -1.75, 1.75, -2.4, 2.6; G.objet(N('m_metro')) ; mur_ = lambda x0, x1, y0, y1, z0, z1, m='taille', b=.02: bx(x0, x1, y0, y1, z0, z1, m, b, L=.8)
    for i in range(12): z = -i*.17; y = -(ZA+.2+i*.42); mur_(-1.55, 1.55, y-.21, y+.21, z-.17, z, 'socle', .012); LOIN or bx(-1.5, 1.5, y+.13, y+.19, z-.002, z+.006, 'laiton', .002, L=9)
    mur_(-1.7, 1.7, -ZB-.2, -ZB+1.0, -2.15, -2.04, 'socle'); mur_(X0, X1, -ZB-.36, -ZB+.02, -2.2, -.02, 'faience', .01)
    for s in S2:   # les murs de faïence biseautée, la frise bleue, la main courante de laiton
        nappe([[(s*1.555, y, z) for y in (-ZA, -ZB)] for z in (-2.15, 0)], 'faience', vers=(-s, 0, 0), L=.8)
        if not LOIN:
            ny, nz = F_(22, 12), F_(11, 7); [[G.add([(s*(1.555-e), -ZA+(-5.0)*(j+.5*(i % 2)*0+.5+a*.47)/ny, -2.10+2.02*(i+.5+b*.45)/nz) for a, b, e in ((-1, -1, .001), (1, -1, .001), (1, 1, .001), (-1, 1, .001), (-.82, -.72, .014), (.82, -.72, .014), (.82, .72, .014), (-.82, .72, .014))], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]][::1])], 'bleu' if i == nz-3 else 'faience', L=9, ang=20) for j in range(ny)] for i in range(nz)]
            tube([(s*1.47, -ZA-.1, .78), (s*1.47, -ZB+.6, -1.05)], .024, 'laiton', 7, L=9); [tube([(s*1.555, -ZA-.1-4.3*t, .78-1.83*t-.06), (s*1.47, -ZA-.1-4.3*t, .78-1.83*t)], .010, 'laiton', 4, L=9) for t in np.linspace(.28, .98, 5)]
        mur_(*sorted((s*1.56, s*1.94)), -ZB-.18, -ZA, 0, .40); mur_(*sorted((s*1.52, s*1.98)), -ZB-.22, -ZA+.04, .40, .50, b=.03); mur_(*sorted((s*1.53, s*1.97)), -ZB-.21, -ZA+.03, -.02, .10)
    mur_(-1.94, 1.94, -ZB-.19, -ZB+.19, 0, .40); mur_(-1.98, 1.98, -ZB-.23, -ZB+.23, .40, .50, b=.03)
    def grille(l, n):   # une travée de balustrade : les écussons, les arceaux, la lisse qui ondule
        pas = l/n; lisr([(i*pas/2, 0, 1.53+.022*math.cos(i*pi)) for i in range(2*n+1)], .030, 'guim', 6 if not LOIN else 4, 3 if not LOIN else 1); bx(0, l, -.018, .018, .58, .615, 'guim', .006, L=9)
        for i in range(n):
            x = (i+.5)*pas; ecusson(x, 1.06); 
            if LOIN: continue
            with G.at(x, 0, 0, rz=pi): ecusson(0, 1.06)
            for s in S2: lisr([(x+s*pas*.5, 0, .60), (x+s*(pas*.5-.02), 0, 1.0), (x+s*(pas*.5-.10), 0, 1.36), (x+s*.16, 0, 1.47), (x, 0, 1.44)], [.020, .017, .014, .014, .012], 'guim', 6, 4); lisr([(x+s*(pas*.5-.02), 0, .82), (x+s*(pas*.5-.13), 0, .74), (x+s*(pas*.5-.20), 0, .86)], [.016, .013, .016], 'guim', 5, 3)
    L_ = ZB-ZA-.35
    for s in S2:
        with G.at(s*X1, -ZA-.35, 0, rz=-pi/2): grille(L_, 6)
    with G.at(X0, -ZB, 0): grille(X1-X0, 4)
    for x, y in ((X0, -ZB), (X1, -ZB)): lisr([(x, y, .5), (x, y, 1.0), (x, y, 1.62)], [.075, .045, .055], 'guim', 8 if not LOIN else 5, 3); boule(x, y, 1.70, .075, 'guim', (1, 1, 1.4), 9, 6)
    for s in S2:   # la tige végétale, son bourgeon, l'œil de verre orangé
        x, y = s*X1, -ZA; T = [(x, y, .0), (x, y, .55), (x-s*.03, y, 1.5), (x+s*.02, y, 2.7), (x+s*.03, y, 3.55), (x-s*.05, y+.02, 4.10), (x-s*.26, y+.04, 4.42), (x-s*.50, y+.05, 4.38)]
        lisr(T, [.20, .135, .085, .075, .085, .10, .11, .06], 'guim', F_(12, 8) if not LOIN else 5, 5 if not LOIN else 1)
        if LOIN: continue
        for a in np.arange(5)*2*pi/5+.3: c, d = math.cos(a), math.sin(a); lisr([(x+.19*c, y+.19*d, .02), (x+.15*c, y+.15*d, .5), (x+.10*c, y+.10*d, 1.1), (x+.082*c, y+.082*d, 1.9)], [.045, .036, .024, .006], 'guim', 6, 4)
        for a, h in ((.6, 3.30), (2.7, 3.42), (4.6, 3.36)): c, d = math.cos(a), math.sin(a); lisr([(x+.07*c, y+.07*d, h), (x+.20*c, y+.20*d, h+.22), (x+.15*c, y+.15*d, h+.44), (x+.24*c, y+.24*d, h+.56)], [.030, .034, .024, .008], 'guim', 6, 4)
        [feuille((x-s*.30, y+.04, 4.44), (-s*(.9), e, -.15), .40, .15, 'guimf') for e in (-.42, 0, .42)]
        lisr([(x, y, 2.86), (x-s*.35, y, 3.02), (x-s*.70, y, 2.98)], [.040, .026, .016], 'guim', 6, 4)
    # l'arche qui tient l'enseigne d'émail
    lisr([(X0, -ZA, 3.55), (-1.1, -ZA, 3.72), (0, -ZA, 3.80), (1.1, -ZA, 3.72), (X1, -ZA, 3.55)], .032, 'guim', 7 if not LOIN else 4, 4 if not LOIN else 1); lisr([(X0, -ZA, 2.90), (-1.1, -ZA, 2.84), (0, -ZA, 2.82), (1.1, -ZA, 2.84), (X1, -ZA, 2.90)], .032, 'guim', 7 if not LOIN else 4, 4 if not LOIN else 1); LOIN or [boule(a, -ZA, 3.80-abs(a)*.07, .06, 'guim', (1, .8, 1.3), 8, 6) for a in (-.9, 0, .9)]
    G.objet(N('lum_metro')); [boule(s*(X1-.44), -ZA+.045, 4.29, .135, 'orchidee', (.9, .9, 1.35), 14 if not LOIN else 7, 10 if not LOIN else 5) for s in S2]; [boule(-1.1+i*.55, -ZB+.12, -.45, .10, 'lampe', nu=10 if not LOIN else 6, nv=7 if not LOIN else 4) for i in range(5)]
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; bancs(); reverberes(); verdures(); divers(); bouquins(); fontaine(); morris(); metro()
tout(False); tout(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/mobilier.pkl'; plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3)))
    if MOB:
        A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith('lum') else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith('lum'): plat(n); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); q = [((-9, -9, -.01), (9, -9, -.01), (9, 9, -.01), (-9, 9, -.01))]
            if n == 'm_metro': q = [((s*1.95, -9, -.01), (s*9, -9, -.01), (s*9, 9, -.01), (s*1.95, 9, -.01)) for s in S2]
            if n.startswith('m_boite'): q += [((-9, -.20, 0), (9, -.20, 0), (9, -.20, 1.12), (-9, -.20, 1.12))]
            if n in ('m_potence', 'm_carotte'): q = [((-9, .02, -9), (9, .02, -9), (9, .02, 9), (-9, .02, 9))]
            for p in q: me = bpy.data.meshes.new('fond'); me.from_pydata(p, [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.03).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/mobilier{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

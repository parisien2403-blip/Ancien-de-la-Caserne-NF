# La voûte d'entrée de la caserne : les murs de pierre à pilastres, le plafond à caissons, les grands battants, le poste de police, le garde de 1887 en bronze
#   python voute.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x en travers, y la profondeur (0 = la rue, 14 = la cour), z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c in dict(enduit='#efe4cc', enduit2='#e6d8bb', vertp='#24382f', rougei='#a51d1f', blanci='#f2efe6', bronze='#7a5a30', bronze2='#9c7842', marbre='#6d2f28', bleu='#1d3f73', pot2='#d8d2c6', buis='#3c6a30', buis2='#2f5626', buis3='#558042').items(): mat(n, c)
PL, HT, LV = 2.388, 4.375, 14.; PILD, PILG = (3.35, 7.45, 9.12, 11.12, 13.72), (3.35, 5.05, 7.45, 9.12, 11.12, 13.72)
def cote(s): return G.at(s*PL, 0, 0, rz=-s*pi/2)   # le mur : x local = la profondeur (à droite : à l'envers), -y vers le passage
def X(s, d): return -d if s > 0 else d
def cadre(x0, x1, z0, z1, m='taille', e=.045):   # un panneau mouluré
    LOIN and e or profil([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(0, 0), (0, e*.5), (.03, e), (.055, e*.8), (.075, e*.25), (.09, 0)], m, L=9)
def paroi(s):
    with cote(s):
        PI = PILD if s > 0 else PILG; a, b = sorted((X(s, 2.75), X(s, LV))); por = X(s, 6.2); w, h = .66, 2.72
        q = lambda x0, x1, z0, z1, m: x1 > x0+.01 and nappe([[(x, 0, z) for x in np.linspace(x0, x1, max(2, round((x1-x0)/.5)+1))] for z in np.linspace(z0, z1, max(2, round((z1-z0)/.6)+1))], m, vers=(0, -1, 0), L=.6)
        for x0, x1, z0 in ((a, por-w, .14), (por+w, b, .14), (por-w, por+w, h)): q(x0, x1, z0, HT, 'enduit')
        q(*sorted((X(s, 0), X(s, 2.75))), 0, HT, 'taille')
        # le soubassement : des dalles de pierre à joints creux, sa cimaise
        for x0, x1 in ((a, por-w-.17), (por+w+.17, b)):
            n = max(1, round((x1-x0)/.9)); [bx(x0+(x1-x0)*i/n+.004, x0+(x1-x0)*(i+1)/n-.004, -.05, 0, z0+.004, z1-.004, 'taille', .010, L=.5) for i in range(n) for z0, z1 in ((.14, .40), (.40, 1.02))]
            with G.at(0, 0, 0): bande(x0, x1, [(.05, 1.02), (.085, 1.04), (.10, 1.075), (.10, 1.10), (.05, 1.14), (0, 1.15)], 'taille', False)
        # les pilastres : la base, le fût à table creuse, le chapiteau à palmette
        for d in PI:
            c = X(s, d); r = .19; bx(c-r-.05, c+r+.05, -.17, 0, .14, .40, 'taille', .015, L=.5); bande(c-r-.04, c+r+.04, [(.16, .40), (.17, .44), (.15, .48), (.13, .50), (.145, .53), (.12, .57)], 'taille'); bx(c-r, c+r, -.105, 0, .55, 3.72, 'taille', .010, L=.5)
            with G.at(0, -.105, 0): cadre(c-r+.05, c+r-.05, .72, 3.52, 'taille', .022)
            bande(c-r-.02, c+r+.02, [(.12, 3.70), (.14, 3.72), (.14, 3.76), (.115, 3.78)], 'taille'); LOIN or palmette(c, -.115, 3.79, .20, 'taille'); LOIN or [volute(c+t*(r-.035), -.13, 3.93, .052, t, 'taille', .05, 'xz') for t in S2]; bande(c-r-.06, c+r+.06, [(.13, 4.00), (.18, 4.02), (.19, 4.07), (.13, 4.08)], 'taille')
        # les panneaux d'enduit entre les pilastres
        B = sorted(X(s, d) for d in PI)
        for c0, c1 in zip(B, B[1:]):
            x0, x1 = c0+.33, c1-.33
            if c0 < por < c1:
                for u, v in ((x0, por-w-.32), (por+w+.32, x1)): v-u > .22 and cadre(u, v, 1.32, 3.62)
                cadre(por-w-.15, por+w+.15, 3.32, 3.84, e=.03) if s > 0 else None
            elif x1-x0 > .3 and not (s > 0 and c0 < X(s, 10.2) < c1): cadre(x0, x1, 1.32, 3.62)
        # la corniche, ses denticules
        bande(a, b, [(.0, 4.05), (.05, 4.08), (.06, 4.14), (.10, 4.17), (.10, 4.24), (.17, 4.29), (.20, 4.34), (.20, 4.39)], 'taille'); LOIN or [bx(x-.03, x+.03, -.135, -.05, 4.18, 4.245, 'taille', .004, L=9) for x in np.arange(a+.06, b, .115)]
        porte(por, w, h, s); battant(X(s, 1.45), s)
        if s > 0: garde(X(s, 10.2)); garde(X(s, 4.75), .8); incendie(X(s, 11.62) if False else X(s, 12.4))
        else:
            tableau(X(s, 10.12)); numero(X(s, 12.45), 2.3)
        for d in (8.28, 12.42 if s < 0 else 8.28): applique_(X(s, d), 2.75)
def porte(c, w, h, s):   # la porte à deux vantaux de chêne : tables moulurées, petits carreaux, imposte ; l'encadrement de pierre
    y = -.06; [nappe([[(c+t*w, yy, z) for yy in (-.12, 0)] for z in (.14, h)], 'taille', vers=(-t, 0, 0), L=9) for t in S2]; nappe([[(x, yy, h) for yy in (-.12, 0)] for x in (c-w, c+w)], 'taille', vers=(0, 0, -1), L=9); nappe([[(x, -.004, z) for x in (c-w, c+w)] for z in (.14, h)], 'noir', vers=(0, -1, 0), L=9)
    profil([(c+w, .14), (c+w, h), (c-w, h), (c-w, .14)], [(0, 0), (0, .12), (.035, .145), (.06, .125), (.12, .12), (.145, .15), (.17, .15), (.17, 0)], 'taille', ferme=False, L=.6)
    bande(c-w-.20, c+w+.20, [(.09, h+.17), (.10, h+.27), (.15, h+.31), (.21, h+.35), (.23, h+.40), (.23, h+.43), (0, h+.47)]); [console(c+t*(w+.09), h+.32, .30, .13, .11) for t in S2]
    bx(c-w, c+w, y-.02, y+.05, 2.24, 2.31, 'chene', .010, L=9); [bx(c+w*(-1+2*i/6)-.013, c+w*(-1+2*i/6)+.013, y, y+.03, 2.31, h, 'chene', .004, L=9) for i in range(7)]; bx(c-w, c+w, y-.01, y+.04, h-.05, h, 'chene', .006, L=9)
    for t in S2:
        x0, x1 = sorted((c+t*.008, c+t*(w-.01))); L_ = x1-x0; e = .085
        for u0, u1 in ((x0, x0+e), (x1-e, x1)): bx(u0, u1, y, y+.05, .15, 2.24, 'chene', .008, L=9)
        for z0, z1 in ((.15, .40), (1.02, 1.16), (2.13, 2.24)): bx(x0+e, x1-e, y, y+.05, z0, z1, 'chene', .008, L=9)
        bx(x0+e, x1-e, y+.02, y+.05, .40, 1.02, 'chenef', .004, L=9)
        with G.at(0, y+.02, 0): cadre(x0+e+.01, x1-e-.01, .42, 1.00, 'chene', .030)
        xm = (x0+x1)/2; bx(xm-.011, xm+.011, y+.01, y+.04, 1.16, 2.13, 'chene', .003, L=9); [bx(x0+e, x1-e, y+.01, y+.04, z-.011, z+.011, 'chene', .003, L=9) for z in (1.48, 1.81)]
        nappe([[(x0+e+(L_-2*e)*u, y+.043+.006*math.sin(u*30), z) for u in np.linspace(0, 1, F3(17, 9, 3))] for z in (1.16, 2.13)], 'voile', vers=(0, -1, 0), L=9)
        bx(x0+.03, x1-.03, y-.006, y, .17, .36, 'laiton', .002, L=9); LOIN or [boule(xx, y-.006, z, .007, 'laiton', nu=5, nv=3) for xx in (x0+.05, x1-.05) for z in (.19, .34)]
    bx(c+.03, c+.075, y-.012, y, 1.06, 1.34, 'laiton', .003, L=9); lisr([(c+.052, y-.01, 1.24), (c+.052, y-.06, 1.24), (c+.10, y-.065, 1.24), (c+.16, y-.06, 1.235)], [.010, .010, .011, .008], 'laiton', F3(8, 5, 3), 3)
    if s < 0:   # l'enseigne de police : la lanterne bleue sur sa console
        with G.at(0, -.02, 0): bx(c-.60, c+.60, -.022, .02, 3.34, 3.62, 'fonte', .008, L=9)
def battant(c, s):   # le grand battant de la porte cochère, rabattu contre le mur
    y = -.12; w = 1.30; b = 4.16; bx(c-w, c+w, y, -.01, .03, b, 'vertp', .012, L=9)
    with G.at(0, y, 0):
        for z0, z1 in ((.22, 1.25), (1.42, 2.72), (2.90, 4.0)):
            for t in S2:
                x0, x1 = sorted((c+t*.07, c+t*(w-.10))); profil([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(0, 0), (0, .03), (.025, .05), (.05, .03), (.065, .0)], 'vertp', L=9)
                if not LOIN: profil([(x0+.13, z0+.13), (x1-.13, z0+.13), (x1-.13, z1-.13), (x0+.13, z1-.13)], [(0, 0), (.03, .025), (.05, .025)], 'vertp', L=9); xm, zm = (x0+x1)/2, (z0+z1)/2; rosace(xm, zm, .15, -.02, 'fonte'); tube([(xm+.19*math.cos(q), -.02, zm+.19*math.sin(q)) for q in np.linspace(0, 2*pi, 21)], .016, 'fonte', 5, L=9)
        for z in (.12, 1.335, 2.81, 4.09): LOIN or [lathe_n(c-w+.08+(2*w-.16)*i/13, z, .024) for i in range(14)]
        bx(c-w, c+w, -.012, 0, .03, .16, 'laiton', .004, L=9)
        for z in (.9, 3.4): bx(c-w+.02, c+w*.45, -.03, 0, z-.035, z+.035, 'fonte', .006, L=9)
    t = 1 if s < 0 else -1; bx(c-t*(w-.10)-.05, c-t*(w-.10)+.05, y-.03, y, 1.75, 2.25, 'laiton', .006, L=9); lisr([(c-t*(w-.10), y-.03, 1.85), (c-t*(w-.10), y-.09, 1.90), (c-t*(w-.10), y-.09, 2.10), (c-t*(w-.10), y-.03, 2.15)], .014, 'laiton', F3(8, 5, 3), 4)
    # le chasse-roue de fonte
    with G.at(X(s, .32), -.16, 0): lathe(0, 0, 0, [(.17, 0), (.17, .07), (.13, .12), (.105, .32), (.12, .36), (.115, .42), (.07, .50), (0, .53)], 'fonte', F3(16, 9, 5), L=9)
def lathe_n(x, z, r): G.add([(x, -.020, z)]+[(x+r*math.cos(a), 0, z+r*math.sin(a)) for a in np.arange(4)*pi/2+pi/4], [np.array([[0, 2, 1], [0, 3, 2], [0, 4, 3], [0, 1, 4]])], 'fonte', L=9, ang=10)
def garde87(g):   # le garde républicain de 1887 au port de l'arme : le shako à plumet, l'habit à revers, les aiguillettes, la culotte, les bottes, le sabre
    f = Fig(g); homme(f, dict(b=(0, 0, .98), t=(0, -.01, 1.38), h=(0, -.03, 1.70), gd=(.10, -.03, .52), pd=(.12, .0, .07), gg=(-.10, -.05, .52), pg=(-.13, -.02, .07), cd=(.27, .03, 1.18), md=(.25, -.12, .96), cg=(-.28, .02, 1.17), mg=(-.27, -.13, 1.12)), casque=0, barbe=0, cheveux=0)
    f.C((0, .0, 1.80), (0, .01, 1.99), .112, .100, .010); f.C((0, .01, 1.985), (0, .01, 2.0), .108, .108, .006); f.C((-.07, -.105, 1.785), (.07, -.105, 1.785), .020, k=.012); f.M([(0, -.10, 2.0), (0, -.10, 2.10), (.01, -.09, 2.20)], [.030, .045, .022], .01, 4); f.E((0, -.112, 1.90), (.045, .022, .055), .008); f.M([(-.10, -.05, 1.80), (-.06, -.13, 1.70), (0, -.14, 1.64), (.06, -.13, 1.70), (.10, -.05, 1.80)], .009, .005, 3)
    f.C((0, 0, 1.40), (0, .0, 1.02), .165, .135, .05, plat=(1, .72)); f.C((0, .01, 1.0), (0, .03, .74), .150, .185, .03, plat=(1, .70)); [f.M([(s*.05, -.135, 1.50), (s*.12, -.15, 1.36), (s*.06, -.135, 1.12)], [.022, .034, .016], .010, 4) for s in S2]
    for i in range(6): [f.E((s*.045, -.150, 1.48-.065*i), (.013, .013, .013), .003) for s in S2]
    for s in S2: f.E((s*.205, -.01, 1.52), (.075, .070, .022), .008); [f.C((s*(.19+.012*i), -.055+.02*i, 1.505), (s*(.215+.012*i), -.07+.022*i, 1.42), .010, .008, .004) for i in range(5)]
    f.M([(.18, -.09, 1.50), (.10, -.17, 1.38), (.02, -.155, 1.46)], .011, .005, 4); f.M([(.18, -.09, 1.50), (.09, -.18, 1.32), (.0, -.155, 1.43)], .011, .005, 4); f.C((-.17, -.03, 1.06), (.17, -.03, 1.06), .034, k=.01); f.E((0, -.135, 1.06), (.04, .02, .035), .006); f.M([(-.17, -.08, 1.48), (0, -.155, 1.28), (.16, -.09, 1.08)], .024, .006, 4)
    for s, p, q in ((1, (.12, .0, .07), (.10, -.03, .52)), (-1, (-.13, -.02, .07), (-.10, -.05, .52))): f.C(p, q, .056, .074, .012); f.C((q[0], q[1], q[2]-.02), (q[0], q[1], q[2]+.05), .082, .084, .010); f.C((p[0], p[1]-.02, .035), (p[0]+s*.03, p[1]-.20, .03), .048, .036, .014)
    lame(f, (-.27, -.15, 1.17), (-.24, -.10, 2.02), .017); f.M([(-.27, -.15, 1.06), (-.20, -.19, 1.10), (-.24, -.17, 1.18)], .010, .004, 3); f.C((.24, .03, 1.0), (.33, .10, .18), .024, .018, .008); g.ell(np.array((0, 0, -.0)), np.array((.34, .26, .045)), .01, False, np.eye(3))
def garde(c, k=1.):   # la plaque : l'encadrement de marbre rouge, la niche, la figure de bronze, le cartel
    w, z0, z1 = .50*k, .30, 2.62; z0 = 1.18-.86*k; z1 = z0+2.36*k; prof = .02
    bx(c-w-.02, c+w+.02, -.075, 0, z0, z1, 'enduit2', .004, L=9)
    with G.at(0, -.075, 0):
        profil([(c-w, z0+.02), (c+w, z0+.02), (c+w, z1), (c-w, z1)], [(-.0, 0), (.0, .05), (.03, .075), (.05, .05), (.08, .045), (.10, .07), (.12, .06), (.13, 0)][::1], 'marbre', L=9); nappe([[(x, -.004, z) for x in np.linspace(c-w, c+w, 5)] for z in np.linspace(z0, z1, 9)], 'bronze', vers=(0, -1, 0), L=9)
        bx(c-w+.02, c+w-.02, -.10, 0, z0+.02, z0+.15, 'bronze', .010, L=9); LOIN or [volute(c+t*(w-.08), -.03, z1-.10, .07, t, 'bronze2', .04, 'xz') for t in S2]; LOIN or [lisr([(c+t*(w-.07), -.02, z0+.4), (c+t*(w-.10), -.03, z0+1.0*k), (c+t*(w-.06), -.02, z1-.2)], .012, 'bronze2', 5, 6) for t in S2]
        LOIN or [G.add([(c+t*(w-.08)+.05*math.cos(a+b), -.03+(0 if b else -.01), z0+.45+i*.12+.05*math.sin(a+b)*1.0+(.05 if b == 0 else 0)) for b in (0, 2.1, 4.2)], [np.array([[0, 1, 2]]), np.array([[0, 2, 1]])], 'bronze2', L=9) for t in S2 for i in range(int(12*k)) for a in (.6+(i % 2)*1.4,)]
    statue('garde87', ((-.52, -.36, -.06), (.52, .32, 2.32)), .0135, 11000, garde87, 'bronze', 1700, c, -.10, z0+.15, .90*k, ec=.80)
def incendie(c):   # l'armoire d'incendie émaillée rouge : la vitre, la lance roulée
    z0, z1, w = .62, 1.52, .30; [bx(*q, 'rougei', .010, L=9) for q in ((c-w, c-w+.05, -.24, 0, z0, z1), (c+w-.05, c+w, -.24, 0, z0, z1), (c-w, c+w, -.24, 0, z0, z0+.05), (c-w, c+w, -.24, 0, z1-.05, z1))]; nappe([[(x, -.02, z) for x in (c-w, c+w)] for z in (z0, z1)], 'rougei', vers=(0, -1, 0), L=9)
    for r in F3((.07, .10, .13, .16, .19), (.09, .14, .19), (.16,)): tube([(c+r*math.cos(a), -.12, 1.08+r*math.sin(a)) for a in np.linspace(0, 2*pi, F3(25, 15, 9))], .020, 'creme', F3(7, 5, 3), L=9)
    lisr([(c+.19, -.12, 1.06), (c+.20, -.14, .84), (c+.05, -.14, .74), (c-.12, -.14, .80)], [.02, .02, .02, .016], 'creme', 6, 5); lisr([(c-.12, -.14, .80), (c-.20, -.14, .84)], [.022, .013], 'laiton', 8, 2); boule(c+w-.075, -.245, 1.07, .016, 'laiton', nu=7, nv=5); lathe(c-.16, -.12, 1.30, [(.03, 0), (.045, .02), (.045, .05), (.02, .07)], 'laiton', 10, L=9)
    bande(c-w-.02, c+w+.02, [(.24, z1), (.27, z1+.02), (.27, z1+.05), (0, z1+.09)], 'rougei')
def tableau(c):   # le tableau de service sous vitre : le chêne, le feutre vert, les notes épinglées
    w, z0, z1 = .62, 1.42, 2.62; bx(c-w, c+w, -.05, 0, z0, z1, 'vertp', .004, L=9)
    with G.at(0, -.05, 0): profil([(c-w, z0), (c+w, z0), (c+w, z1), (c-w, z1)], [(-.0, 0), (0, .05), (.03, .07), (.06, .05), (.075, 0)], 'chene', L=9); bande(c-w-.09, c+w+.09, [(.05, z1+.07), (.09, z1+.11), (.10, z1+.15), (0, z1+.17)], 'chene')
    R = np.random.default_rng(4)
    for i in range(4):
        for j in range(3):
            x, z, l, h, a = c-w+.19+i*.285+R.uniform(-.02, .02), z0+.22+j*.38+R.uniform(-.02, .02), R.uniform(.085, .115), R.uniform(.12, .155), R.uniform(-.06, .06); q = lambda u, v, y=-.056: (x+u*math.cos(a)-v*math.sin(a), y, z+u*math.sin(a)+v*math.cos(a)); G.add([q(-l, -h), q(l, -h), q(l, h), q(-l, h)], [np.array([[0, 1, 2, 3]])], ('blanci', 'creme', 'blanci', 'voile')[(i+j) % 4], L=9)
            if LOIN: continue
            G.add([q(-l*.7, h*.62, -.058), q(l*.7, h*.62, -.058), q(l*.7, h*.80, -.058), q(-l*.7, h*.80, -.058)], [np.array([[0, 1, 2, 3]])], 'rougei' if (i*j) % 3 == 1 else 'bleu', L=9)
            for k in range(5): v = h*(.40-.26*k); e = l*(.8 if k < 4 else .3); G.add([q(-l*.8, v, -.058), q(e, v, -.058), q(e, v+.010, -.058), q(-l*.8, v+.010, -.058)], [np.array([[0, 1, 2, 3]])], 'noir', L=9)
            p = q(0, h*.92); boule(p[0], -.062, p[2], .010, ('laiton', 'rougei')[i % 2], nu=6, nv=4)
def numero(c, z): 
    with G.at(c, -.02, z, rx=pi/2): lathe(0, 0, 0, [(.27, 0), (.27, .02), (.25, .035), (.245, .02)], 'laiton', F3(28, 16, 9), L=9)
def applique_(c, z):   # le bras de fonte et sa lanterne à quatre pans
    lathe_y(c, z, .085); lisr([(c, 0, z), (c, -.14, z-.05), (c, -.27, z+.02), (c, -.29, z+.14)], [.017, .014, .013, .014], 'fonte', F3(8, 5, 3), F3(6, 4, 2)); LOIN or volute(c, -.12, z+.06, .05, 1, 'fonte', .014, 'yz')
    lanterne(c, -.29, z+.14, .42)
def lathe_y(c, z, r):
    with G.at(c, 0, z, rx=pi/2): lathe(0, 0, 0, [(r, 0), (r, .012), (r*.6, .03), (r*.3, .05), (0, .055)], 'fonte', F3(14, 8, 5), L=9)
def lanterne(x, y, z, h):   # la cage : les montants, le toit de cuivre noirci, la boule ; le verre et la lampe sont à part
    a, b = h*.20, h*.34; [tube([(x+s*a, y+t*a, z), (x+s*b, y+t*b, z+h*.68)], h*.018, 'fonte', 5, L=9) for s in S2 for t in S2]
    for k, zz in ((a, z), (b, z+h*.68)): [bx(x-k-.008, x+k+.008, y+t*k-.008, y+t*k+.008, zz-.008, zz+.008, 'fonte', .002, L=9) for t in S2]; [bx(x+t*k-.008, x+t*k+.008, y-k, y+k, zz-.008, zz+.008, 'fonte', .002, L=9) for t in S2]
    with G.at(x, y, z+h*.68, rz=pi/4): lathe(0, 0, 0, [(b*1.62, 0), (b*1.5, h*.03), (b*.6, h*.16), (b*.42, h*.17), (b*.42, h*.22), (b*.1, h*.30), (0, h*.31)], 'fonte', 4, L=9)
    boule(x, y, z+h*1.0, h*.035, 'fonte', nu=7, nv=5); lathe(x, y, z-.02, [(a*1.2, 0), (a*1.35, .015), (0, .02)], 'fonte', F3(10, 6, 4), L=9); LUM.append((x, y, z+h*.32))
LUM = []
def plafond():   # les poutres de pierre d'un pilastre à l'autre, les caissons à rosace
    D = (2.9,)+PILD; nappe([[(x, y, HT) for x in np.linspace(-PL, PL, 7)] for y in np.linspace(0, LV, 15)], 'enduit', vers=(0, 0, -1), L=.6)
    for d in PILD: bx(-PL, PL, d-.19, d+.19, 4.14, HT, 'taille', .02, L=.5); [bx(-PL, PL, d+t*.19-.03, d+t*.19+.03, 4.27, HT, 'taille', .01, L=9) for t in S2]
    for a, b in zip(D, D[1:]):
        n = max(1, round((b-a)/1.35)); 
        for i in range(3):
            for j in range(n):
                x0, x1 = -1.98+i*1.32+.10, -1.98+(i+1)*1.32-.10; h = (b-a-.44)/n; y0, y1 = a+.22+j*h+.07, a+.22+(j+1)*h-.07
                if y1-y0 < .25: continue
                with G.at(0, 0, HT, rx=pi/2): profil([(x0, -y1), (x1, -y1), (x1, -y0), (x0, -y0)], [(0, 0), (0, .05), (.03, .075), (.06, .05), (.09, .02), (.10, 0)], 'taille', L=9, n=(0, -1, 0)); LOIN or (rosace((x0+x1)/2, -(y0+y1)/2, .17, -.01, 'taille') if (i+j) % 2 == 0 or n < 2 else None)
def sols():
    for s in S2:   # les trottoirs de granit, leur bordure bouchardée ; les bacs de buis taillés en boule
        with G.at(0, 0, 0):
            n = 12; Y = np.linspace(2.62, 13.85, n+1)
            for i in range(n): bx(*sorted((s*1.66, s*2.4)), Y[i]+.004, Y[i+1]-.004, 0, .14, 'taille', .012, L=.5); bx(*sorted((s*1.50, s*1.654)), Y[i]+.004+.3*(i % 2)*0, Y[i+1]-.004, 0, .15, 'socle', .022, L=.5)
            for y in (13.85,): nappe([[(x, y, z) for x in sorted((s*1.5, s*2.4))] for z in (0, .14)], 'socle', vers=(0, 1, 0), L=.5)
        with G.at(s*1.98, 13.25, .14):
            lathe(0, 0, 0, [(.20, 0), (.22, .03), (.20, .06), (.23, .12), (.30, .38), (.31, .42), (.345, .44), (.345, .50), (.31, .52), (.28, .50), (.27, .44)], 'pot2', F3(22, 13, 7), L=9); boule(0, 0, .46, .27, 'terre', (1, 1, .12), 10, 5); tube([(0, 0, .4), (0, 0, .72)], .028, 'chenef', 6, L=9); boule(0, 0, .98, .30, 'buis2', nu=F3(14, 10, 8), nv=F3(10, 7, 5)); R = np.random.default_rng(3)
            for i in range(F3(1500, 420, 70)): d = R.normal(size=3); d /= np.linalg.norm(d); sculpt.feuille(np.array([0, 0, .98])+d*.30*R.uniform(.96, 1.10), d+R.normal(size=3)*.6, F3(.045, .08, .17), F3(.028, .05, .10), ('buis', 'buis2', 'buis3')[int(R.integers(3))])
    # la barrière : le fût de fonte rouge, le contrepoids, la lisse levée
    x, y = 1.50, 3.2; bx(x-.17, x+.17, y-.17, y+.17, 0, .10, 'socle', .012, L=9); bx(x-.13, x+.13, y-.13, y+.13, .10, .92, 'rougei', .025, L=9); bx(x-.155, x+.155, y-.155, y+.155, .92, .98, 'rougei', .012, L=9); boule(x, y, 1.0, .10, 'rougei', (1, 1, .5), 12, 6); LOIN or [bx(x-.075, x+.075, y+t*.133-.004, y+t*.133+.004, .25, .75, 'fonte', .002, L=9) for t in S2]
    tube([(x, y-.16, 1.02), (x, y+.16, 1.02)], .05, 'fonte', 10, L=9); Z = np.linspace(1.02, 3.95, 10); [bx(x-.045, x+.045, y-.035, y+.035, a, b, ('blanci', 'rougei')[i % 2], .006, L=9) for i, (a, b) in enumerate(zip(Z, Z[1:]))]; bx(x-.10, x+.10, y-.09, y+.09, .60, .62, 'fonte', .004, L=9); boule(x, y, 3.97, .05, 'laiton', nu=8, nv=6)
def voute():
    global LUM
    LUM = []; G.objet(N('voute')); paroi(-1); paroi(1); plafond(); sols()
    for d in (5.4, 10.2): tube([(0, d, HT), (0, d, 4.16)], .012, 'fonte', 6, L=9); lathe(0, d, HT-.03, [(.02, 0), (.10, .01), (.12, .03)], 'fonte', 12, L=9); lanterne(0, d, 3.62, .55)
    G.objet(N('verre_v'))
    for x, y, z in LUM[-2:]: [nappe([[(x+(s*q if t else u*q), y+(u*q if t else s*q), zz) for u in S2] for q, zz in ((.105, z-.17), (.18, z+.19))], 'miroir', vers=((s, 0, 0) if t else (0, s, 0)), L=9) for s in S2 for t in (0, 1)]
    G.objet(N('lum_v')); 
    for x, y, z in LUM[-2:]: boule(x, y, z, .075, 'creme', (1, 1, 1.3), F3(12, 8, 6), F3(9, 6, 4))
    for s, d in ((-1, 8.28), (-1, 12.42), (1, 8.28)):
        with cote(s): boule(X(s, d), -.29, 3.03, .052, 'creme', (1, 1, 1.4), F3(10, 7, 5), F3(8, 5, 4))
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(5); sculpt.FIN = .5 if (loin or MOB) else 1.; voute()
tout(False)
if __name__ == '__main__': finition('voute', sols={}, vu=('verre_v', 'lum_v'), r_l=.06, clair=.30)

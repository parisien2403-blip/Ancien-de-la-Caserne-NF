# (suite d'epave.py) Les pièces posées en plusieurs exemplaires ; origine au pied, y en haut
def hublot():   # tourné vers +z : la bague, sa charnière, son écrou, le sourcil, la glace
    n = 22; anneau((0, 0, .02), (1, 0, 0), (0, 1, 0), .205, .042, 'bro', n, 7); anneau((0, 0, .045), (1, 0, 0), (0, 1, 0), .165, .018, 'lai', n, 5); disque((0, 0, .012), (1, 0, 0), (0, 1, 0), .17, 'ver', n); anneau((0, 0, .03), (1, 0, 0), (0, 1, 0), .275, .02, 'fer', 14, 5, .5, pi-.5); [cyl((.205*cos(t), .205*sin(t), .03), (.205*cos(t), .205*sin(t), .075), .016, 'bro', 6) for t in np.arange(8)/8*TAU]; B('bro', -.26, -.2, -.05, .05, .0, .07, .01)
def ancre():   # l'ancre à pattes articulées, trois mètres ; l'écubier derrière (centre de l'écubier en y = .6)
    A = np.linspace(0, TAU, N_(27, 13)); NA([[(r*cos(a)*1.0, .6+r*sin(a)*.92, z) for a in A] for r, z in ((.42, -.55), (.46, -.1), (.55, .02), (.70, .04), (.76, -.06), (.74, -.22))], 'fer'); disque((0, .6, -.5), (1, 0, 0), (0, 1, 0), .46, 'noi')
    B('fer', -.17, .17, -2.35, .45, -.12, .2, .06, .5); B('fer', -.24, .24, -.1, .1, -.16, .24, .05); anneau((0, .55, .06), (0, 0, 1), (0, 1, 0), .2, .06, 'fer', 16, 7)
    B('fer', -.95, .95, -2.72, -2.2, -.2, .3, .1, .5); cyl((-1., -2.42, .05), (1., -2.42, .05), .2, 'fer', 12)
    for s in S2:
        P = [(s*.62, -2.5, .05), (s*.80, -1.9, .10), (s*.96, -1.25, .16), (s*1.02, -.72, .20)]; W = (.36, .34, .25, .04)
        for z in (-.09, .09): NA([[(x+e*w, y, zz+z*(1.2 if w > .1 else .3)) for e in (-1, -.4, .4, 1)] for (x, y, zz), w in zip(P, W)], 'fer', double=True)
        for e in S2: NA([[(x+e*w, y, zz+z*(1.2 if w > .1 else .3)) for z in (-.09, .09)] for (x, y, zz), w in zip(P, W)], 'fer', double=True)
    for k in range(4):   # la chaîne qui entre dans l'écubier
        with AT(0, .75+k*.05, -.02-k*.13, rx=pi/2*.9, ry=0): maillon1(.20, .045, k % 2)
def maillon1(R, r, q=0):   # un maillon à étai
    u, v = ((1, 0, 0), (0, 0, 1)) if q else ((0, 1, 0), (0, 0, 1)); A = np.linspace(0, TAU, N_(17, 9)); f = lambda t: A_(*u)*R*.62*cos(t)+A_(*v)*R*sin(t)*1.0; TU([tuple(f(t)) for t in A], r, 'fer', 6); cyl(tuple(f(0)), tuple(f(pi)), r*.7, 'fer', 6)
def chaine():   # un mètre de chaîne à terre, vers +x : six maillons croisés
    for k in range(6):
        with AT((k-2.5)*.17, .07, 0, ry=pi/2): maillon1(.125, .035, 1) if k % 2 else maillon1(.125, .035, 0)
def cabestan():   # le cabestan : ses flasques, son bronze, sa couronne de barres
    TO(0, 0, 0, [(.62, 0), (.64, .06), (.6, .12), (.52, .13), (.5, .17), (.40, .26), (.345, .42), (.36, .56), (.47, .66), (.5, .68), (.5, .80), (.46, .83), (.42, .84), (.40, .9), (.2, .94), (0, .95)], 'fer', 28)
    for a in np.arange(8)/8*TAU: NA([[((r+e)*cos(a+w), y, (r+e)*sin(a+w)) for r, y in ((.46, .18), (.37, .30), (.33, .43), (.35, .56), (.45, .65))] for e, w in ((.0, -.10), (.055, -.07), (.055, .07), (0, .10))], 'fer')
    for a in np.arange(10)/10*TAU+.1: [G.add(gj([(.503*cos(a+u*.07), .74+v*.045, .503*sin(a+u*.07)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]), [np.array([[0, 1, 2, 3]])], 'noi', L=9)]
    TO(0, .94, 0, [(.18, 0), (.17, .03), (.05, .05), (0, .055)], 'bro', 18)
def guindeau():   # la poupée à barbotin du guindeau, son frein
    TO(0, 0, 0, [(.72, 0), (.72, .08), (.66, .11), (.6, .3), (.5, .34), (.44, .4), (.44, .52), (.5, .58), (.62, .62), (.62, .72), (.5, .78), (.3, .82), (.28, .9), (0, .92)], 'fer', 28); [B('fer', .44*cos(a)-.05, .44*cos(a)+.05, .36, .58, .44*sin(a)-.05, .44*sin(a)+.05, .02) for a in np.arange(7)/7*TAU]; anneau((0, .2, 0), (1, 0, 0), (0, 0, 1), .69, .035, 'fer', 26); LI([(.7, .2, 0), (.95, .25, .1), (1., .7, .1)], .035, 'fer'); anneau((1., .72, .1), (1, 0, 0), (0, 0, 1), .16, .02, 'bro', 16, 5)
def bitte():
    B('fer', -.78, .78, 0, .1, -.34, .34, .03); [boule(x, -z, .1, .03, 'fer', nu=6, nv=4) for x in (-.68, 0, .68) for z in (-.26, .26)]
    for s in S2: TO(s*.42, .08, 0, [(.3, 0), (.27, .05), (.225, .1), (.215, .4), (.22, .6), (.29, .67), (.3, .72), (.27, .77), (.1, .8), (0, .8)], 'fer', 20)
def grue():   # la grue électrique du pont : le socle, la chaise, le tambour, la flèche en caisson ajouré (vers +z)
    TO(0, 0, 0, [(.52, 0), (.52, .08), (.42, .12), (.36, .3), (.34, 1.7), (.42, 1.85), (.62, 1.92), (.62, 2.02), (0, 2.03)], 'fer', 22); [B('fer', .44*cos(a)-.03, .44*cos(a)+.03, .06, .13, .44*sin(a)-.03, .44*sin(a)+.03, .01) for a in np.arange(8)/8*TAU]
    for s in S2: NA([[(s*.42, 2, -.62), (s*.42, 2, .6)], [(s*.42, 2.85, -.55), (s*.42, 2.7, .45)], [(s*.36, 2.85, -.55), (s*.36, 2.7, .45)], [(s*.36, 2, -.62), (s*.36, 2, .6)]], 'rou', double=True)
    cyl((-.36, 2.42, -.1), (.36, 2.42, -.1), .24, 'fer', 16); [anneau((x, 2.42, -.1), (0, 0, 1), (0, 1, 0), .30, .025, 'fer', 18, 5) for x in (-.3, .3)]; [anneau((x, 2.42, -.1), (0, 0, 1), (0, 1, 0), .245, .012, 'fen', 14, 4) for x in np.linspace(-.24, .24, N_(9, 4))]; B('rou', -.34, .34, 2.02, 2.3, -.9, -.45, .04); anneau((.5, 2.42, -.1), (0, 0, 1), (0, 1, 0), .2, .016, 'bro', 16, 5)
    a, b = A_(0, 2.5, .4), A_(0, 4.5, 4.7); d = b-a; e = lambda t, x, y: tuple(a+d*t+A_(x*(1-.55*t), y*(1-.5*t), -y*.45*(1-.5*t)))
    for x in (-.2, .2):
        for y in (-.17, .17): TU([e(0, x, y), e(.5, x, y), e(1, x, y)], .035, 'fer', 5)
        for k in range(9): t = k/9; cyl(e(t, x, -.17), e(t+1/9, x, .17), .016, 'fer', 4); cyl(e(t, x, .17), e(t+1/9, x, -.17), .016, 'fer', 4)
    for k in range(10): cyl(e(k/9, -.2, .17), e(k/9, .2, .17), .016, 'fer', 4); cyl(e(k/9, -.2, -.17), e(k/9, .2, -.17), .016, 'fer', 4)
    anneau((0, 4.5, 4.75), (0, 0, 1), (0, 1, 0), .17, .04, 'fer', 14, 6); LI([(0, 2.7, -.1), (0, 3.8, 2.4), (0, 4.68, 4.75), (0, 4.3, 4.93), (.02, 3.2, 4.95)], .014, 'fen', 5); TO(.02, 2.86, 4.95, [(.0, 0), (.1, .06), (.12, .2), (.05, .34), (0, .36)], 'fer', 10); LI([(.02, 2.9, 4.95), (.02, 2.72, 5.05), (.02, 2.62, 4.95), (.02, 2.72, 4.86)], .025, 'fer', 6)
def bossoir():   # le bossoir Welin : la crémaillère, le quadrant denté, le bras courbé (vers +z, au-dessus de l'eau)
    B('fer', -.36, .36, 0, .12, -.65, .75, .03); [B('fer', x-.03, x+.03, .1, .42, -.6, .7, .01) for x in (-.24, .24)]; [B('fer', -.2, .2, .14, .2, z, z+.035, .004, 9) for z in np.arange(-.55, .68, .1)]
    A = np.linspace(pi*.98, pi*1.72, N_(12, 6)); c = (0, .95, -.05); NA([[(x, c[1]+r*sin(a), c[2]+r*cos(a)) for a in A] for x, r in ((-.13, .5), (-.13, .74), (.13, .74), (.13, .5))], 'fer', double=True); [LI([(x, .95+.6*sin(a), -.05+.6*cos(a)), (x*.8, 1.0, -.03)], .06, 'fer', 6) for x in (-.1, .1) for a in (A[1], A[-2])]
    P = [(0, .7, -.05), (0, 1.5, -.12), (0, 2.2, -.05), (0, 2.75, .35), (0, 2.88, .85), (0, 2.68, 1.25), (0, 2.45, 1.36)]; O = [tuple(q) for q in np.array([(p[0], -p[1], p[2]) for p in courbe(gj(P), N_(6, 3))])]; O = [(x, z, -y) if False else (x, z, y) for x, y, z in O]
    TU(O, [.11-.05*t for t in np.linspace(0, 1, len(O))], 'fer', 8); boule(0, -1.36, 2.42, .09, 'fer', nu=10, nv=7); anneau((0, 2.24, 1.36), (1, 0, 0), (0, 1, 0), .1, .025, 'fer', 14, 5); LI([(0, 2.2, 1.36), (.02, 1.6, 1.4), (.0, .9, 1.34)], .02, 'fen', 5); cyl((-.45, .62, -.35), (.4, .62, -.35), .03, 'fer', 6); LI([(-.45, .62, -.35), (-.47, .8, -.35), (-.62, .82, -.35)], .025, 'bro', 6)
def manche():   # la manche à air, son pavillon mangé
    TO(0, 0, 0, [(.42, 0), (.42, .06), (.3, .1), (.27, .3), (.27, 1.1)], 'rou', 18); C = [(0, 1.1, 0), (0, 1.35, .03), (0, 1.58, .18), (0, 1.68, .42)]; n = N_(20, 10); R = (.27, .30, .38, .52); T = ((0, 1, 0), (0, .95, .3), (0, .6, .8), (0, .2, 1))
    NA([[tuple(A_(*c)+r*(A_(1, 0, 0)*cos(a)+np.cross(A_(*t)/np.linalg.norm(t), (1, 0, 0))*sin(a))) for a in np.linspace(0, TAU, n+1)] for c, r, t in zip(C, R, T)], 'pei', double=True); c, r = A_(0, 1.68, .42), .52; TU([tuple(c+r*(A_(1, 0, 0)*cos(a)+A_(0, 1, -.2)*sin(a))) for a in np.linspace(.4, 5.6, n)], .03, 'fer', 5)
def treuil():   # le treuil de charge
    B('fer', -1, 1, 0, .14, -.75, .75, .04); [NA([[(x+q, .14, -.6), (x+q, .14, .6)], [(x+q, 1.05, -.25), (x+q, 1.05, .25)]], 'fer', double=True) for x in (-.62, .56) for q in (0, .06)]; cyl((-.6, .8, 0), (.6, .8, 0), .22, 'fer', 16); [anneau((x, .8, 0), (0, 0, 1), (0, 1, 0), .4, .05, 'fer', 22, 6) for x in (-.52, .48)]; [anneau((x, .8, 0), (0, 0, 1), (0, 1, 0), .235, .02, 'fen', 16, 4) for x in np.linspace(-.44, .4, N_(16, 6))]
    for s in S2: lathe_x(s*.62, .8, 0, [(.1, 0), (.24, .08), (.2, .2), (.2, .36), (.28, .48), (.2, .52), (0, .53)], s)
    [cyl((x, .32, -.72), (x, .32, .2), .16, 'fer', 12) for x in (-.8, .8)]
def lathe_x(x, y, z, prof, s, m='fer', seg=16): A = np.linspace(0, TAU, N_(seg, 9)+1); NA([[(x+s*h, y+r*cos(a), z+r*sin(a)) for a in A] for r, h in prof], m, double=True)
def nid():   # le nid-de-pie : la cuve de tôle, ouverte (axe y)
    A = np.linspace(0, TAU, N_(26, 13)); NA([[(r*cos(a), y, r*sin(a)) for a in A] for r, y in ((.5, -.62), (.78, -.6), (.8, .55), (.84, .6), (.80, .62), (.76, .56), (.74, -.55), (0.4, -.57))], 'rou', double=True); [anneau((0, y, 0), (1, 0, 0), (0, 0, 1), .82, .03, 'fer', 24, 5) for y in (-.4, .3)]; [B('fer', .8*cos(a)-.025, .8*cos(a)+.025, -.6, .6, .8*sin(a)-.025, .8*sin(a)+.025, .008) for a in np.arange(7)/7*TAU]; LI([(.6, .6, .5), (.62, .9, .55), (.5, 1.05, .45)], .03, 'fer')
def telemoteur():   # la colonne de bronze du télémoteur, seule debout sur la passerelle
    TO(0, 0, 0, [(.42, 0), (.42, .05), (.37, .07), (.36, .12), (.27, .16), (.22, .26), (.185, .5), (.17, .8), (.18, 1.0), (.25, 1.07), (.27, 1.13), (.24, 1.18), (.2, 1.2)], 'bro', 26); [boule(.37*cos(a), .37*sin(a), .08, .028, 'lai', nu=7, nv=4) for a in np.arange(10)/10*TAU]
    B('bro', -.17, .17, 1.18, 1.62, -.2, .2, .05); lathe_x(-.17, 1.42, 0, [(.13, 0), (.13, .05), (.085, .07), (.08, .2), (.11, .22), (.11, .26), (.05, .28), (0, .28)], -1, 'lai'); [LI([(-.40, 1.42, 0), (-.41, 1.42+.09*cos(a), .09*sin(a)), (-.41, 1.42+.15*cos(a), .15*sin(a))], [.025, .02, .012], 'bro', 6) for a in np.arange(6)/6*TAU]
    TO(0, 1.6, 0, [(.13, 0), (.14, .04), (.14, .08), (.11, .1), (0, .11)], 'lai', 18); anneau((0, 1.40, .205), (1, 0, 0), (0, 1, 0), .1, .014, 'lai', 18, 5); disque((0, 1.40, .204), (1, 0, 0), (0, 1, 0), .095, 'por', 18); [LI([(s*.12, 1.2, -.12), (s*.2, .8, -.2), (s*.22, .1, -.24)], .02, 'fen', 5) for s in S2]
def baignoire():   # la baignoire du commandant, remplie de vase ; ses tuyaux, sa robinetterie
    A = np.linspace(0, TAU, N_(33, 17)); f = lambda sx, sz, y, e=.55: [(sx*np.sign(cos(a))*abs(cos(a))**e, y, sz*np.sign(sin(a))*abs(sin(a))**e) for a in A]
    NA([f(.55, .2, 0), f(.72, .28, .08), f(.80, .33, .4), f(.83, .35, .58), f(.90, .41, .60), f(.90, .41, .64), f(.83, .35, .65), f(.78, .31, .56), f(.72, .28, .38)], 'por', double=True); NA([f(.74, .29, .40), [(x*.5, .46+.05*sin(x*9), z*.5) for x, y, z in f(.74, .29, 0)], [(0, .47, 0)]*len(A)], 'vas')
    for z in (-.15, .15): LI([(-.95, 0, z), (-.95, .5, z), (-.95, .95, z), (-.88, 1.0, z)], .028, 'bro', 7); anneau((-.95, .8, z*1.45), (1, 0, 0), (0, 1, 0), .055, .012, 'lai', 12, 5)
    LI([(-.95, .95, -.15), (-.95, 1.3, -.1), (-.95, 1.85, 0), (-.8, 1.95, 0), (-.62, 1.86, 0)], .02, 'bro', 6); TO(-.62, 1.8, 0, [(.0, .07), (.03, .06), (.1, .0), (0, 0)], 'bro', 14); anneau((-.3, .3, 0), (1, 0, 0), (0, 0, 1), .5, .01, 'fen', 12, 4) if False else None
def lit():   # le lit de fer et de cuivre, le sommier affaissé (tête vers -z)
    w, l = .48, 1.0
    for z, h in ((-l, 1.2), (l, .88)):
        for x in (-w, w): TO(x, 0, z, [(.035, 0), (.02, .06), (.032, .1), (.03, h-.1), (.045, h-.06), (.05, h), (.03, h+.05), (.045, h+.09), (0, h+.13)], 'fer', 10)
        LI([(-w, h-.02, z), (-w*.5, h+.1, z), (0, h+.14, z), (w*.5, h+.1, z), (w, h-.02, z)], .022, 'lai', 7); cyl((-w, .52, z), (w, .52, z), .02, 'fer', 6); cyl((-w, h-.2, z), (w, h-.2, z), .016, 'lai', 6); [cyl((x, .52, z), (x, h-.2, z), .010, 'fer', 5) for x in np.linspace(-w, w, 9)[1:-1]]; [volute((s*.17, h-.05, z), (s, 0, 0), (0, 1, 0), .11, 1.4, .01, 'lai', 1, 16) for s in S2]
    for x in (-w, w): B('fer', x-.012, x+.012, .38, .45, -l, l, .006, .5)
    f = lambda x, z: (x, .42-.17*(1-(x/w)**2)*(1-(z/l)**2)-.04*b1(x*6, 1, z*5), z); [TU([f(x, z) for z in np.linspace(-l, l, N_(9, 5))], .006, 'fen', 4) for x in np.linspace(-w, w, N_(11, 6))]; [TU([f(x, z) for x in np.linspace(-w, w, N_(7, 4))], .006, 'fen', 4) for z in np.linspace(-l, l, N_(19, 9))]
    NA([[(a+rnd(-.02, .02), f(a, b)[1]+.03+.05*b1(a*9, 2, b*9), b) for a in np.linspace(-.4, .3, N_(8, 4))] for b in np.linspace(-.8, -.1, N_(8, 4))], 'vas', double=True)
def lavabo():   # la toilette d'acajou, sa cuvette de faïence, le cadre du miroir
    B('boi', -.36, .36, 0, .74, -.24, .24, .02); [B('bos', x0, x0+.3, .1, .62, .235, .25, .008) for x0 in (-.33, .03)]; B('por', -.4, .4, .74, .79, -.27, .27, .015); TO(0, .79, .02, [(.24, .0), (.25, .015), (.23, .02), (.2, -.0), (.12, -.09), (0, -.1)], 'por', 24); [LI([(s*.1, .79, -.18), (s*.1, .9, -.18), (s*.07, .93, -.09)], .013, 'lai', 6) for s in S2]
    [B('boi', a, b, c, d, -.26, -.22, .012) for a, b, c, d in ((-.34, .34, .98, 1.04), (-.34, .34, 1.62, 1.68), (-.34, -.28, .98, 1.68), (.28, .34, .98, 1.68))]; B('ver', -.28, .05, 1.04, 1.4, -.25, -.245, .002); [volute((s*.14, 1.7, -.24), (s, 0, 0), (0, 1, 0), .1, 1.3, .014, 'boi', 1, 14) for s in S2]
def lustre():   # le lustre suspendu : la couronne de bronze, les tulipes de verre, les pampilles ; accroché en y = 0
    cyl((0, 0, 0), (0, -.42, 0), .012, 'bro', 6); TO(0, -.06, 0, [(.02, -.02), (.1, .0), (.12, .04), (0, .06)], 'bro', 16); anneau((0, -.52, 0), (1, 0, 0), (0, 0, 1), .42, .022, 'bro', 32, 6); anneau((0, -.46, 0), (1, 0, 0), (0, 0, 1), .40, .012, 'dor', 32, 5); TO(0, -.72, 0, [(0, 0), (.05, .02), (.09, .09), (.05, .16), (.03, .24), (.06, .3), (.02, .34)], 'bro', 14)
    for a in np.arange(8)/8*TAU:
        c, s = cos(a), sin(a); LI([(.03*c, -.44, .03*s), (.16*c, -.38, .16*s), (.3*c, -.44, .3*s), (.42*c, -.5, .42*s)], .011, 'bro', 5); TO(.46*c, -.66, .46*s, [(.03, .16), (.045, .12), (.06, .06), (.075, .0), (.07, .0), (.05, .07), (.03, .12)], 'por', 12); [boule(.42*cos(a+q), -.42*sin(a+q), -.57-.035*k, .014, 'por', (1, 1, 1.5), 6, 4) for q in (.2, .4, .6) for k in range(3 if q == .4 else 2)]
def tablep():   # la table ronde du salon : le pied de fonte à griffes, le plateau gonflé
    TO(0, 0, 0, [(.07, .04), (.06, .1), (.045, .2), (.07, .3), (.04, .42), (.04, .56), (.1, .66), (.16, .7), (0, .7)], 'fer', 14); [LI([(0, .16, 0), (.16*cos(a), .14, .16*sin(a)), (.27*cos(a), .04, .27*sin(a)), (.32*cos(a), .02, .32*sin(a))], [.05, .04, .03, .035], 'fer', 6) for a in np.arange(4)/4*TAU+.4]
    n = N_(30, 14); NA([[(r*cos(a), y+.012*sin(a*3+1)*r/.4, r*sin(a)) for a in np.linspace(0, TAU, n+1)] for r, y in ((.1, .7), (.38, .7), (.42, .715), (.43, .74), (.41, .765), (.36, .77), (0, .775))], 'boi')
def fauteuil():   # la carcasse d'un fauteuil sculpté : le velours a disparu
    for s in S2: LI([(s*.3, 0, .28), (s*.32, .12, .3), (s*.29, .3, .27), (s*.3, .42, .26)], [.03, .024, .036, .04], 'boi', 7); LI([(s*.27, 0, -.3), (s*.26, .4, -.24), (s*.27, .75, -.28), (s*.24, 1.0, -.34)], [.028, .036, .03, .026], 'boi', 7); LI([(s*.27, .64, -.27), (s*.33, .68, -.05), (s*.35, .64, .16), (s*.33, .56, .24), (s*.3, .42, .26)], [.024, .028, .036, .028, .026], 'boi', 7)
    LI([(-.24, 1.0, -.34), (-.13, 1.09, -.36), (0, 1.13, -.37), (.13, 1.09, -.36), (.24, 1.0, -.34)], [.028, .032, .045, .032, .028], 'boi', 7); [volute((s*.02, 1.09, -.345), (s, 0, 0), (0, 1, 0), .09, 1.3, .014, 'boi', 1, 14) for s in S2]
    for a, b in (((-.3, .42, .26), (.3, .42, .26)), ((-.26, .42, -.24), (.26, .42, -.24)), ((-.3, .42, .26), (-.26, .42, -.24)), ((.3, .42, .26), (.26, .42, -.24)), ((-.26, .56, -.26), (.26, .56, -.26))): cyl(a, b, .032, 'boi', 7)
    [LI([(x, .42, .24), (x*.98, .36, 0), (x*.9, .42, -.22)], .008, 'fen', 4) for x in (-.18, -.06, .06, .18)]
def assiette(): TO(0, 0, 0, [(.06, .0), (.065, .004), (.09, .010), (.128, .022), (.126, .025), (.088, .014), (.06, .008), (0, .007)], 'por', 22); anneau((0, .0225, 0), (1, 0, 0), (0, 0, 1), .115, .0022, 'dor', 22, 4)
def tasse(): TO(0, 0, 0, [(.045, 0), (.075, .012), (.072, .014), (.035, .006), (0, .006)], 'por', 18); TO(0, .008, 0, [(.02, 0), (.024, .006), (.036, .03), (.044, .062), (.041, .062), (.032, .03), (0, .008)], 'por', 18); LI([(.038, .058, 0), (.062, .058, 0), (.062, .034, 0), (.036, .028, 0)], .004, 'por', 5)
def bouteille(): TO(0, 0, 0, [(.036, 0), (.041, .006), (.041, .17), (.036, .2), (.016, .235), (.014, .29), (.018, .293), (.018, .307), (.012, .31)], 'vbo', 16)
def carafe(): TO(0, 0, 0, [(.04, 0), (.06, .01), (.075, .06), (.06, .12), (.025, .17), (.022, .22), (.035, .24), (.032, .24), (.018, .22)], 'por', 18); TO(0, .235, 0, [(.014, 0), (.03, .02), (.026, .05), (0, .065)], 'por', 10)
def couverts(): LI([(-.03, .004, -.1), (-.03, .006, .02), (-.03, .01, .05), (-.03, .005, .1)], [.004, .0025, .006, .008], 'lai', 5); LI([(.02, .004, -.1), (.022, .006, .03), (.02, .004, .1)], [.005, .003, .007], 'lai', 5)
def malle():   # la malle-cabine : le cuir, les lattes, les cornières, la serrure, la poignée
    w, h, d = .5, .52, .28; B('cui', -w, w, 0, h, -d, d, .03); [B('boi', -w-.012, w+.012, y, y+.045, s*d, s*(d+.018), .008) for s in S2 for y in (.06, .24, .42)]; [B('boi', x, x+.05, h, h+.018, -d-.01, d+.01, .008) for x in (-.36, -.03, .31)]; B('fer', -w-.01, w+.01, .335, .355, -d-.012, d+.022, .004)
    for sx in S2:
        for sz in S2: [B('lai', min(sx*(w-.07), sx*(w+.016)), max(sx*(w-.07), sx*(w+.016)), y, y+.07, min(sz*(d-.07), sz*(d+.022)), max(sz*(d-.07), sz*(d+.022)), .01) for y in (-.005, h-.055)]
        LI([(sx*(w+.01), .3, -.09), (sx*(w+.06), .27, -.05), (sx*(w+.06), .27, .05), (sx*(w+.01), .3, .09)], .014, 'cui', 6)
    B('lai', -.05, .05, .27, .42, d+.01, d+.03, .008); anneau((0, .3, d+.035), (1, 0, 0), (0, 1, 0), .02, .005, 'lai', 10, 4)
def valise():
    w, h, d = .33, .2, .22; B('cui', -w, w, 0, h, -d, d, .04); [B('bos', x, x+.035, -.003, h+.008, -d-.008, d+.008, .008) for x in (-.2, .165)]; [B('lai', x-.02, x+.055, .1, .14, d+.004, d+.016, .004) for x in (-.2, .165)]; LI([(-.08, .12, d+.01), (-.06, .13, d+.06), (.06, .13, d+.06), (.08, .12, d+.01)], .012, 'cui', 6); [boule(sx*(w-.02), -sz*(d-.02), y, .035, 'lai', nu=7, nv=5) for sx in S2 for sz in S2 for y in (.02, h-.02)]
def caisse():   # la caisse de bois éventrée : une demi-hauteur unité
    for s in S2:
        for k in range(5): y = .02+k*.19; rg.random() < .86 and B('bos', -.5, .5-(.0 if rg.random() < .8 else .35), y, y+.17, s*.46, s*.5, .008); rg.random() < .86 and B('bos', s*.46, s*.5, y, y+.17, -.46, .46-(0 if rg.random() < .8 else .3), .008)
        for t in S2: B('boi', s*.42, s*.53, 0, .98, t*.42, t*.53, .012)
    for k in range(5): z = -.46+k*.19; rg.random() < .6 and B('bos', -.5, .5, .96, 1., z, z+.16, .008)
    B('noi', -.45, .45, .02, .1, -.45, .45); dune(0, .1, 0, .42, .4, .42); [TU([(-.52, y, -.52), (-.52, y, .52), (.52, y, .52), (.52, y, -.52), (-.52, y, -.52)], .008, 'fen', 4) for y in (.3, .7)]
def chaudiere():   # une chaudière cylindrique, l'axe le long de y (couchée par le jeu) : viroles, rivets, foyers ondulés, boîte à fumée, trou d'homme
    R, H = 2.4, 2.8; n = N_(46, 22); A = np.linspace(0, TAU, n+1)
    NA([[(r*cos(a), y, r*sin(a)) for a in A] for y, r in ((-H, R-.12), (-H+.05, R), (-.95, R), (-.93, R+.03), (.93, R+.03), (.95, R), (H-.05, R), (H, R-.12))], 'rou')
    for y in (-H+.16, -1.1, -.8, .8, 1.1, H-.16):
        for a in np.arange(N_(52, 0))/52*TAU: boule((R+.02)*cos(a), -(R+.02)*sin(a), y, .04, 'fer', nu=5, nv=3)
    for a0 in (.4, 2.0): NA([[((R+e)*cos(a), y, (R+e)*sin(a)) for y in (-H+.1, H-.1)] for e, a in ((.0, a0-.09), (.04, a0-.085), (.04, a0+.085), (0, a0+.09))], 'fer')
    for s in S2:
        y = s*H; NA([[(r*cos(a), y+s*z, r*sin(a)) for a in A] for r, z in ((R-.12, 0), (R-.3, .03), (0, .06))], 'rou', double=True)
        for x, z, r in ((0, .95, .62), (-1.25, .45, .55), (1.25, .45, .55)):   # les foyers
            m = N_(24, 12); NA([[(x+q*cos(a), y+s*h, z+q*sin(a)) for a in np.linspace(0, TAU, m+1)] for q, h in ((r+.09, .02), (r+.09, .1), (r, .1), (r-.02, -.1), (r-.07, -.25), (r-.02, -.4), (r-.07, -.6))], 'fer', double=True); disque((x, y-s*.3, z), (1, 0, 0), (0, 0, 1), r, 'noi'); [B('fer', x-r*.8, x+r*.8, y-.05 if s > 0 else y-.02, y+.02 if s > 0 else y+.05, z+.12+k*.0, z+.16, .01) for k in (0,)]
            if rg.random() < .6: NA([[(x-r*.75, y+s*(.1+.0), z-r*.6), (x-r*.75-.1, y+s*.9, z-r*.6)], [(x-r*.75, y+s*.1, z+r*.6), (x-r*.75-.1, y+s*.85, z+r*.6)]], 'fer', double=True)
        anneau((0, y+s*.06, -1.2), (1, 0, 0), (0, 0, 1), .33, .05, 'fer', 20, 6); disque((0, y+s*.065, -1.2), (1, 0, 0), (0, 0, 1), .32, 'noi')
        for i in range(-5, 6):
            for j in range(3): boule(i*.26, .55+j*.3, y+s*.05, .045, 'fer', nu=6, nv=4) if abs(i) > 1 or j > 1 else None   # (les tirants)
    for y, a in ((-1.7, 1.6), (.4, 1.75), (1.9, 1.5)): cyl(((R-.05)*cos(a+pi), y, (R-.05)*sin(a+pi)), ((R+.42)*cos(a+pi), y, (R+.42)*sin(a+pi)), .16, 'fer', 12); anneau(((R+.4)*cos(a+pi), y, (R+.4)*sin(a+pi)), (0, 1, 0), (1, 0, 0), .2, .04, 'fer', 14, 5)
def charbon(): g = Glaise((-.3, -.3, -.25), (.3, .3, .25), .06); g.ell((0, 0, 0), (.2, .16, .13), .01); g.ell((.06, .05, .03), (.13, .12, .12), .01); V, F = g.peau(0); V, F = reduire(V, F, 60); V = V+.03*(np.array([bruit(V*11+30), bruit(V*11+50), bruit(V*11+70)]).T-.5); G.add(V, [F], 'cha', L=9, ang=12)
def applique():   # le hublot-lampe du couloir, sa cage (accroché au plafond, y = 0)
    TO(0, 0, 0, [(.13, 0), (.14, -.03), (.12, -.05), (.1, -.05)][::-1], 'bro', 16); boule(0, 0, -.05, .09, 'por', (1, 1, 1.25), 14, 9); [TU([(.095*sin(t)*cos(a), -.05-.125*cos(t) if True else 0, .095*sin(t)*sin(a)) for t in np.linspace(pi/2, 0, 6)], .006, 'bro', 4) for a in np.arange(6)/6*TAU]; anneau((0, -.11, 0), (1, 0, 0), (0, 0, 1), .088, .006, 'bro', 16, 4)
def colonne():   # la colonne du salon : du chêne sculpté, le fût cannelé, le chapiteau à volutes (2,6 m)
    B('boi', -.27, .27, 0, .42, -.27, .27, .03); [B('bos', a, b, .08, .34, c, d, .01) for a, b, c, d in ((-.2, .2, .262, .285), (-.2, .2, -.285, -.262), (.262, .285, -.2, .2), (-.285, -.262, -.2, .2))]; B('boi', -.3, .3, .42, .48, -.3, .3, .015)
    n = N_(48, 20); NA([[((r-.016*(k and abs(sin(a*6))**.5))*cos(a), y, (r-.016*(k and abs(sin(a*6))**.5))*sin(a)) for a in np.linspace(0, TAU, n+1)] for r, y, k in ((.25, .48, 0), (.25, .53, 0), (.215, .57, 0), (.205, .62, 0), (.2, .66, 1), (.2, 1.3, 1), (.18, 2.02, 1), (.18, 2.06, 0), (.21, 2.09, 0), (.21, 2.13, 0), (.17, 2.16, 0), (.2, 2.3, 0), (.3, 2.42, 0))], 'boi')
    [LI([(.17*cos(a), 2.14, .17*sin(a)), (.23*cos(a), 2.22, .23*sin(a)), (.26*cos(a), 2.33, .26*sin(a)), (.33*cos(a), 2.35, .33*sin(a)), (.34*cos(a), 2.29, .34*sin(a))], [.05, .055, .045, .03, .012], 'dor' if k % 2 else 'boi', 6) for k, a in enumerate(np.arange(8)/8*TAU)]; B('boi', -.34, .34, 2.42, 2.5, -.34, .34, .02); B('boi', -.3, .3, 2.5, 2.6, -.3, .3, .02)
def vitrail():   # la fenêtre de plomb, vers +z (1,25 sur 2,25, le centre à l'origine) : des carreaux bleutés, la guirlande, le médaillon, des manques
    w, h = .625, 1.125
    for a, b, c, d in ((-w, w, -h, -h+.07), (-w, w, h-.07, h), (-w, -w+.07, -h, h), (w-.07, w, -h, h), (-.02, .02, -h, h), (-w, w, .42, .47)): B('boi', a, b, c, d, -.03, .04, .01)
    nx, ny = 10, 18; X = np.linspace(-w+.07, w-.07, nx+1); Y = np.linspace(-h+.07, h-.07, ny+1)
    for i in range(nx):
        for j in range(ny):
            x, y = (X[i]+X[i+1])/2, (Y[j]+Y[j+1])/2; ov = math.hypot((abs(x)-.29)/.2, (y+.32)/.42); bo = i in (0, 4, 5, 9) or j in (0, 11, 12, 17)
            if rg.random() < .13: continue
            c = 'v3' if ov < .33 else 'v1' if ov < .62 else 'v2' if ov < .92 else ('v2' if (i+j) % 2 else 'v1') if bo and (j in (0, 17) or i in (0, 9)) else ('v5' if (i+j) % 3 == 0 else 'v0') if bo else ('v0' if rg.random() < .7 else 'v4'); z = rnd(-.006, .006); a = rnd(-.004, .004)
            G.add(gj([(X[i], Y[j], z), (X[i+1], Y[j], z+a), (X[i+1], Y[j+1], z), (X[i], Y[j+1], z-a)]), [np.array([[0, 1, 2, 3]])], c, L=9)
    [B('fer', x-.006, x+.006, -h, h, -.004, .012, .001, 9) for x in X]; [B('fer', -w, w, y-.006, y+.006, -.004, .012, .001, 9) for y in Y]; [TU([(s*.29+.185*cos(t), -.32+.39*sin(t), .012) for t in np.linspace(0, TAU, N_(26, 12))], .009, 'fer', 4) for s in S2]
def banc():   # un banc de pont : les jambages de fonte à volutes, deux lattes qui restent
    for x in (-.75, .75): LI([(x, 0, .28), (x, .22, .22), (x, .42, .3), (x, .44, 0), (x, .42, -.22), (x, .7, -.32), (x, .92, -.4)], .025, 'fer', 6); LI([(x, 0, -.3), (x, .2, -.2), (x, .42, -.2)], .025, 'fer', 6); volute((x, .24, .05), (0, 0, 1), (0, 1, 0), .13, 1.5, .014, 'fer', 1, 18); volute((x, .62, .12), (0, 0, 1), (0, -1, 0), .11, 1.4, .014, 'fer', 1, 16)
    [B('bos', -.8, x1, .445, .47, z, z+.07, .008) for z, x1 in ((.2, .8), (.02, .3), (-.16, .8))]; B('bos', -.8, .8, .8, .87, -.40, -.375, .008)
def rusticle(i):   # la rouille vivante : une racine en cloques, un faisceau de coulées soudées, leurs pointes ; accrochée en y = 0, un mètre de long
    r = np.random.default_rng(60+i); g = Glaise((-.24, -.24, -1.06), (.24, .24, .10), .017 if not LEG else .026); n = 5+i % 4
    for k in range(5): a = r.random()*TAU; q = .09*r.random(); g.ell((q*cos(a), q*sin(a), -.03-.05*r.random()), (.05+.05*r.random(), .05+.05*r.random(), .045+.03*r.random()), .03)
    for k in range(n):
        a = r.random()*TAU; q = .11*r.random()**.6*(k > 0); L = .98 if k == 0 else .25+.55*r.random(); x, y = q*cos(a), q*sin(a); dx, dy = (r.random(2)-.5)*.12; ra = (.055 if k == 0 else .026+.024*r.random()); P = [(x+dx*t*t+.012*sin(t*9+k), y+dy*t*t+.012*cos(t*8+k*2), -.02-L*t) for t in np.linspace(0, 1, 9)]; R = [max(.006, ra*(1-t)**.75*(1+.30*sin(t*21+k*1.7))) for t in np.linspace(0, 1, 9)]
        for p, q_, r0, r1 in zip(P, P[1:], R, R[1:]): g.cone(p, q_, r0, r1, .012)
        if k < 3:
            for t in (.3, .5, .66): j = int(t*8); g.ell(tuple(A_(*P[j])+A_(.02*cos(k+j), .02*sin(k+j), 0)), (R[j]*1.05, R[j]*1.05, R[j]*1.5), .014)
    V, F = g.peau(1); V, F = reduire(V, F, N_(620, 150)); G.add(V, [F], 'rus', uv=np.c_[(np.arctan2(V[:, 1], V[:, 0])/TAU)*.5, V[:, 2]], L=99, ang=70)
def tapis():   # des coulées plates le long d'une tôle, vers +z : un rideau de rusticles (1,6 m de large)
    for k in range(N_(15, 9)):
        x = -.75+1.5*k/(N_(15, 9)-1)+rnd(-.05, .05); L = rnd(.25, 1.15); r0 = rnd(.02, .05); P = [(x+.02*sin(t*7+k), -L*t, .02+.03*sin(t*3+k)*(1-t)) for t in np.linspace(0, 1, N_(9, 5))]; TU(P, [max(.004, r0*(1-t)**.7*(1+.35*sin(t*19+k))) for t in np.linspace(0, 1, N_(9, 5))], 'rus', 6)
def chaussure(): pass
PIECES = [('hublot', hublot), ('ancre', ancre), ('chaine', chaine), ('cabestan', cabestan), ('guindeau', guindeau), ('bitte', bitte), ('grue', grue), ('bossoir', bossoir), ('manche', manche), ('treuil', treuil), ('nid', nid), ('telemoteur', telemoteur), ('baignoire', baignoire), ('lit', lit), ('lavabo', lavabo), ('lustre', lustre), ('table', tablep), ('fauteuil', fauteuil), ('assiette', assiette), ('tasse', tasse), ('bouteille', bouteille), ('carafe', carafe), ('couverts', couverts), ('malle', malle), ('valise', valise), ('caisse', caisse), ('chaudiere', chaudiere), ('charbon', charbon), ('applique', applique), ('colonne', colonne), ('vitrail', vitrail), ('banc', banc), ('tapis', tapis)]+[('rust%d' % i, (lambda i: lambda: rusticle(i))(i)) for i in range(7)]

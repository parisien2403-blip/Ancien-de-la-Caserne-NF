# La DeLorean du professeur : la caisse en inox brossé, ses deux portes papillon, l'habitacle, les roues, et toute la machine à voyager dans le temps
#   python delorean.py <dossier> [échantillons] [leger|compte]     Repère : +x vers l'avant, +y à gauche, z en haut, 0 au sol ; longueur 4.3
import os; _I = os.path.dirname(os.path.abspath(__file__)); _E = open(_I+'/ecto.py').read(); exec(_E[:_E.index("# ------------------------------------------------------------------ la caisse")])
for n, c, r, m in (('di', '#c3c6c9', .32, .95), ('dn', '#17181a', .62, 0), ('dg', '#5b5e62', .48, .15), ('dc', '#dfe3e8', .14, 1.), ('dv', '#10161b', .05, .1), ('dj', '#1a1a1c', .88, 0), ('dcu', '#c26a2c', .35, .75), ('do', '#e0701c', .55, 0), ('dr', '#b01a1c', .35, 0), ('dbl', '#2c4a9c', .5, 0), ('dja', '#d8b428', .5, 0), ('dal', '#a9adb2', .42, .7), ('dbc', '#eceae2', .35, 0), ('dcuir', '#232326', .55, 0), ('dcui2', '#35363a', .55, 0), ('dtap', '#2b2c30', .9, 0), ('dcad', '#0c0d0f', .5, 0), ('dfa', '#c4ced8', .1, .3), ('dfr', '#d3151a', .16, 0), ('dfo', '#ef8a1c', .18, 0), ('dfw', '#f0eee6', .16, 0), ('dplq', '#efeadd', .4, 0), ('dplb', '#22409a', .5, 0), ('dve', '#3bd06a', .3, 0), ('dro', '#ff3a22', .3, 0), ('dam', '#ffb02e', .3, 0), ('dfl', '#fff2c8', .3, 0)): mat(n, c, rough=r, metal=m)
AV, AR_, RAV, RAR = 1.215, -1.205, .305, .335   # les essieux, les rayons
_C = {'A': '01110100011000111111100011000110001', 'B': 0}
W_ = lambda x: I_(x, (-2.10, -2.02, -1.8, -1.2, 0, .9, 1.5, 1.85, 2.02, 2.10), (.865, .925, .962, .985, .985, .975, .955, .915, .865, .80))
ZT = lambda x: I_(x, (-2.10, -1.4, -.6, .3, .80, 1.2, 1.6, 1.9, 2.10), (.895, .905, .895, .880, .860, .815, .745, .675, .615))
def arche(x, z):
    for c, r, R in ((AV, RAV, .372), (AR_, RAR, .402)):
        if abs(x-c) < R: z = max(z, r+R*math.sqrt(max(0, 1-((x-c)/R)**2)))
    return z
ZB = lambda x: arche(x, float(I_(x, (-2.10, -1.65, -1.55, 1.50, 1.62, 2.10), (.36, .30, .215, .205, .27, .30))))
def FL(x, z):   # le flanc : une arête à mi-hauteur, tout rentre au-dessus et au-dessous
    return W_(x)-I_(z, (.20, .32, .46, .555, .585, .72, .84, .90), (.055, .030, .010, 0, .002, .016, .034, .050))
def XS(a, b, n):   # des points serrés au bord des arches
    X = [*np.linspace(a, b, n)]; q = F3(22, 13, 8)
    for c, R in ((AV, .372), (AR_, .402)): X += [c+R*math.cos(t) for t in np.linspace(0, pi, q)]+[c-R-.002, c+R+.002]
    X = np.unique(np.round([x for x in X if min(a, b) <= x <= max(a, b)], 4)); return X[np.r_[True, np.diff(X) > .0015]]
def flanc(x0, x1, s, n, nz=None, e=0, zb=None): panneau_(XS(x0, x1, n), zb or ZB, ZT, 'di', s, nz or F3(15, 9, 5), e)
def panneau_(X, za, zt, m, s, nz, e=0): nappe([[(x, s*(FL(x, za(x)+(zt(x)-za(x))*t)+e), za(x)+(zt(x)-za(x))*t) for x in X] for t in np.linspace(0, 1, nz)], m, vers=(0, s, 0), L=.25)
def joint(P, r=.0032, m='dcad'): LOIN or lisr(P, r, m, 4, 2)   # un jeu entre deux tôles
PORT = (.735, -.435)   # les bords de la porte
YG = .795   # le pied des vitres
YR = lambda x: I_(x, (-1.90, -.45, .16), (.655, .575, .560)); ZL = lambda x: I_(x, (-1.90, -.75, -.45, -.10, .22), (.925, 1.072, 1.108, 1.126, 1.120))   # l'arête du toit, qui descend jusqu'au coffre
RZ = lambda x, y: ZL(x)+.016*(1-(y/YR(x))**2)
PB = lambda t, a, d=0: ((1-t)*(1.005-.155*abs(a)**2.4)+t*(.235-.060*abs(a)**2.4)+d*.5, a*((1-t)*YG+t*.560), (1-t)*(ZT(.9)+.012+.012*(1-a*a))+t*(1.120+.012*(1-a*a))+d)
def cable(P, r, m, k=None): lisr(P, r, m, F3(8, 6, 3), k or F3(7, 4, 2))
def gaine(P, r, m):   # une gaine annelée
    Q = courbe(P, F3(12, 6, 3)); k = np.arange(len(Q)); tube(Q, r+r*.13*(k % 2), m, F3(12, 8, 5), L=9)
def boite(x0, x1, y0, y1, z0, z1, m, b=.006): bx(x0, x1, *sorted((y0, y1)), z0, z1, m, 0 if LOIN else b, L=.3)
def vis(x, y, z, r=.006, m='dc'): LOIN or MOB or boule(x, y, z, r, m, (1, 1, .5), 6, 3)
def cyl(P, Q, r, m, n=None, bout=True):   # un cylindre d'un point à l'autre
    P, Q = A_(P, float), A_(Q, float); lisr([P, Q], r, m, n or F3(16, 10, 6), 1)
    if bout and not LOIN:
        d = (Q-P)/np.linalg.norm(Q-P)*r*.25; lisr([P-d, P], r*.86, m, n or F3(16, 10, 6), 1); lisr([Q, Q+d], r*.86, m, n or F3(16, 10, 6), 1)
GLY = {'A': 'xXx/x-x', }
SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abfgcd', 'O': 'abcdef', 'C': 'afed', 'T': 'fedg', 'N': 'abcef', 'V': 'cdefb', 'J': 'bcde', 'A': 'abcefg', 'P': 'abefg', 'R': 'eg', 'U': 'bcdef', 'L': 'fed', 'D': 'bcdeg'}
def chiffres(mot, f, h, m, r):   # un afficheur à sept bâtons : f(u, v) -> point
    S7 = {'a': ((0, 1), (1, 1)), 'b': ((1, 1), (1, .5)), 'c': ((1, .5), (1, 0)), 'd': ((0, 0), (1, 0)), 'e': ((0, .5), (0, 0)), 'f': ((0, 1), (0, .5)), 'g': ((0, .5), (1, .5))}; p = h*.78
    for i, c in enumerate(mot):
        for k in SEG.get(c, ''): (a, b), (u, v) = S7[k]; lisr([f((i-len(mot)/2)*p+.12*h+a*h*.42, (b-.5)*h), f((i-len(mot)/2)*p+.12*h+u*h*.42, (v-.5)*h)], r, m, 4, 1)
# ------------------------------------------------------------------ la caisse
def caisse():
    G.objet(N('dl_corps')); Y = np.linspace(-1, 1, F3(33, 19, 11))
    for s in S2:
        flanc(-2.07, PORT[1], s, F3(34, 18, 10)); flanc(PORT[0], 2.06, s, F3(30, 16, 9))
        nappe([[(x, s*(FL(x, z)-.004), z) for x in np.linspace(PORT[1], PORT[0], 8)] for z in (.205, .24, .285)], 'dg', vers=(0, s, 0), L=.25); nappe([[(x, s*y, .287) for x in np.linspace(PORT[1], PORT[0], 8)] for y in (.72, FL(0, .285)-.004)], 'dn', vers=(0, 0, 1), L=.25)
        for x, k in ((PORT[1], 1), (PORT[0], -1)): nappe([[(x, s*y, z) for y in (.70, .80, FL(x, z)-.002)] for z in np.linspace(.285, ZT(x), 7)], 'dn', vers=(k, 0, 0), L=.25)
        # la baguette de caoutchouc, sur l'arête ; le bas de caisse gris
        for a, b in ((PORT[0], AV-.37), (AV+.375, 2.03), (PORT[1], AR_+.405), (AR_-.41, -2.04)): X = np.linspace(a, b, 6); nappe([[(x, s*(FL(x, .57)+d), .57+z) for x in X] for z, d in ((-.021, -.004), (-.017, .010), (.017, .010), (.021, -.004))], 'dn', vers=(0, s, 0), L=9)
        nappe([[(x, s*(FL(x, z)+.004), z) for x in np.linspace(-.80, .835, 9)] for z in (.206, .245, .290)], 'dg', vers=(0, s, 0), L=9)
        for c, r, R in ((AV, RAV, .372), (AR_, RAR, .402)):   # l'arche : son bord noir roulé, la garde-boue
            T = [t for t in np.linspace(-.28, pi+.28, F3(30, 18, 10)) if r+R*math.sin(t) > .205]; nappe([[(c+(R+a)*math.cos(t), s*(FL(c+R*math.cos(t), r+R*math.sin(t))+e), r+(R+a)*math.sin(t)) for t in T] for a, e in ((.018, .001), (.014, .009), (0, .010), (-.006, -.004), (-.004, -.05))], 'dn', vers=(0, s, 0), L=9)
            nappe([[(c+R*math.cos(t), s*y, r+R*math.sin(t)) for t in T] for y in (FL(c, .5)-.02, .62)], 'dcad', L=9, double=True); nappe([[(c+R*k*math.cos(t), s*.62, r+R*k*math.sin(t)) for t in T] for k in (1, .02)], 'dcad', L=9, double=True)
        # l'épaule, le montant arrière plein, la petite vitre de custode
        X = np.linspace(-2.05, PORT[1], F3(16, 10, 6)); nappe([[(x, s*(FL(x, ZT(x))+(YG-FL(x, ZT(x)))*t), ZT(x)+.012*math.sin(t*pi/2)) for x in X] for t in (0, .3, .7, 1)], 'di', vers=(0, 0, 1), L=.25)
        X = np.linspace(-1.90, PORT[1], F3(18, 11, 7)); m_ = lambda x, t: (x, s*(YG+(YR(x)-YG)*t), ZT(x)+.012+(ZL(x)-ZT(x)-.012)*t); nappe([[m_(x, t) for x in X] for t in np.linspace(0, 1, 5)], 'di', vers=(0, s, .5), L=.25)
        q = lambda x, t, e=.004: tuple(A_(m_(x, t))+(0, s*e, e*.6)); C = [(-.485, .16), (-.485, .90), (-.72, .88), (-1.03, .20)]; nappe([[q(a+(b-a)*k, t) for k in np.linspace(0, 1, 5)] for a, b, t in ((-1.03, -.485, .16), (-.86, -.485, .54), (-.70, -.485, .90))], 'dv', vers=(0, s, .4), L=9); lisr([q(*c) for c in (*C, C[0])], .008, 'dn', 5, 1)
        LOIN or [lisr([q(-1.12-i*.05, .22), q(-1.10-i*.05, .62-.05*i)], .006, 'dcad', 4, 1) for i in range(5)]   # les ouïes du montant
        joint([(PORT[1]-.004, s*(FL(PORT[1], z)+.001), z) for z in (.30, .5, .7, .885)]); joint([(PORT[0]+.004, s*(FL(PORT[0], z)+.001), z) for z in (.30, .5, .7, .86)])
        LOIN or [lisr([(x, s*(FL(x, .47)+.001), .47+a) for x, a in P], .0024, 'dcad', 4, 1) for P in (((-.62, -.06), (-.62, .06), (-.76, .06), (-.76, -.06), (-.62, -.06)),)]   # la trappe
        boite(1.70, 1.80, s*(FL(1.75, .47)-.01), s*(FL(1.75, .47)+.010), .455, .495, 'dfo'); boite(-1.86, -1.74, s*(FL(-1.8, .47)-.01), s*(FL(-1.8, .47)+.010), .455, .495, 'dfr')
    # le capot : deux longues arêtes, le nez qui plonge ; sa découpe
    lis = lambda t: max(0, min(1, t))**2*(3-2*max(0, min(1, t))); H = lambda x, y: ZT(x)+.022*(1-abs(y)**2.4)+.013*lis((.70-abs(y))/.055)*I_(x, (.8, 1.0, 1.9, 2.06), (0, 1, 1, .3)); xb = lambda y: 1.005-.155*min(1, abs(y)*FL(.85, .85)/YG)**2.4 if abs(y)*.95 < YG else .85-(abs(y)*.95-YG)*.75
    nappe([[(xb(y)+(2.06-xb(y))*t, y*FL(xb(y)+(2.06-xb(y))*t, ZT(xb(y)+(2.06-xb(y))*t)), H(xb(y)+(2.06-xb(y))*t, y)) for y in np.unique(np.r_[Y, -.70, -.645, .645, .70])] for t in np.linspace(0, 1, F3(20, 12, 7))], 'di', vers=(0, 0, 1), L=.25)
    P_ = lambda x, y: (x, y*FL(x, ZT(x)), H(x, y)+.001); joint([P_(1.02, -.76), P_(1.5, -.755), P_(1.98, -.74)]); joint([P_(1.02, .76), P_(1.5, .755), P_(1.98, .74)]); joint([P_(1.98, y) for y in (-.74, -.35, 0, .35, .74)]); joint([P_(1.045-.05*abs(y), y) for y in (-.76, -.4, 0, .4, .76)])
    if not LOIN:
        [lisr([P_(1.075-.03*abs(y), y), P_(1.125-.03*abs(y), y)], .004, 'dcad', 4, 1) for y in np.linspace(-.36, .36, F_(25, 13))]   # la grille d'aération au pied du pare-brise
        for s in S2: lisr([(1.03, s*.10-.12, .895), (.93, s*.10-.02, .910), (.72, s*.10+.33, .952)], .007, 'dn', 5, 3); lisr([(.80, s*.10+.05, .945), (.70, s*.10+.36, .960)], .005, 'dcad', 4, 1); boule(1.03, s*.10-.12, .895, .016, 'dn', (1, 1, .7), 8, 5)
    # l'avant : le nez, le bandeau noir des phares, la calandre, le pare-chocs gris, la jupe
    fx = lambda y: 2.10-.16*abs(y)**5; nz = lambda prof, m, w=.86, n=None: nappe([[(fx(y)+d, y*w*(1 if w > .8 else 1), z) for y in np.linspace(-1, 1, n or F3(29, 17, 9))] for d, z in prof], m, vers=(1, 0, 0), L=9)
    nappe([[(2.06+(fx(y)-2.06)*t, y*(FL(2.06, .62)*(1-t)+.845*t), H(2.06, y)-(.016+.012*t)*t) for y in Y] for t in (0, .5, 1)], 'di', vers=(.3, 0, 1), L=9); nz(((0, .592), (.006, .580), (-.012, .566)), 'di', .845); nz(((-.030, .566), (-.034, .455)), 'dcad', .84)
    for s in S2:
        for y0 in (.475, .690):   # les phares carrés, dans leur coque : le chrome, la parabole, le verre strié
            X0 = fx(y0/.845)-.020; R = lambda x, a, b, m, k=0: nappe([[(x+k*i, s*(y0+a*u), .511+b*v) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for i in (0, 1)], m, vers=(1, 0, 0), L=9)
            boite(X0-.02, X0+.006, s*(y0-.098), s*(y0+.098), .462, .560, 'dn', .003); tour_([(X0+.008, s*(y0+a*.089), .511+b*.043) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .0055, 'dc', 5)
        nappe([[(fx(y)-.026, s*(.20+(y-0)*0+w), z) for y, w in ((.30, .035), (.42, .155))] for z in (.47, .555)], 'dn', L=9, double=True)
    LOIN or [nz(((-.030, z), (-.012, z+.003), (-.030, z+.007)), 'dg', .36, 9) for z in np.linspace(.466, .552, F_(8, 5))]
    with G.at(0, 0, 0): LOIN or [lisr([(fx(0)-.004, -(-.052+i*.040+a*.026), .513+(b-.5)*.034), (fx(0)-.004, -(-.052+i*.040+u*.026), .513+(v-.5)*.034)], .0042, 'dc', 5, 1) for i, L_ in enumerate((((0, 0, 0, 1), (0, 1, .7, 1), (.7, 1, 1, .5), (1, .5, .7, 0), (.7, 0, 0, 0)), ((0, 0, 0, 1), (0, 1, .5, .5), (.5, .5, 1, 1), (1, 1, 1, 0)), ((1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)))) for a, b, u, v in L_]
    PC = lambda k, Yf, w, m: nappe([[(k*(abs(Yf(y))+d), y*(w+d*.5), z) for y in np.linspace(-1, 1, F3(29, 17, 9))] for d, z in ((-.03, .455), (.030, .450), (.048, .435), (.050, .400), (.050, .365), (.042, .345), (-.03, .335))], m, vers=(k, 0, 0), L=9)
    PC(1, fx, .865, 'dg'); nz(((.046, .412), (.058, .409), (.058, .388), (.046, .385)), 'dn', .885); nz(((.030, .338), (.012, .30), (.020, .215), (.046, .185), (.040, .178), (-.10, .178)), 'dn', .85)
    for s in S2:
        boite(fx(.8)+.036, fx(.8)+.060, s*.60, s*.78, .352, .380, 'dfo', .004); nappe([[(x, s*I_(x, (AV+.40, 1.80, 1.97), (FL(AV+.4, z)+.012, FL(1.8, z)+.012, .885)), z) for x in np.linspace(AV+.40, 1.97, 7)] for z in (.262, .275, .445, .455)], 'dg', vers=(0, s, 0), L=9); nappe([[(x, s*(I_(x, (AV+.385, 1.955), (.90, .852))+e), z) for x in np.linspace(AV+.385, 1.965, 6)] for z, e in ((.30, 0), (.215, .006), (.185, .020), (.178, .010), (.178, -.08))], 'dn', vers=(0, s, 0), L=9); nappe([[(x, s*(.79+e), z) for x in np.linspace(-2.05, AR_-.43, 5)] for z, e in ((.335, .10), (.345, .125), (.455, .125), (.465, .10))], 'dg', vers=(0, s, 0), L=9)
        LOIN or [lisr([(fx(.45)+.026, s*y, .20), (fx(.45)+.020, s*y, .30)], .004, 'dcad', 4, 1) for y in np.linspace(.28, .62, 9)]
    LOIN or [cable(P, r, m) for P, r, m in (([(fx(.8)+.06, .70, .43), (2.17, .35, .345), (2.17, 0, .36), (2.17, -.35, .34), (fx(.8)+.06, -.72, .42)], .0075, 'do'), ([(fx(.8)+.05, .74, .45), (2.165, .4, .465), (2.165, .05, .452), (2.165, -.4, .467), (fx(.8)+.05, -.74, .45)], .006, 'dbl'))]; [boite(2.135, 2.165, y-.02, y+.02, .33, .372, 'dal', .004) for y in (-.35, .0, .35)]
    # l'arrière : le petit coffre, la face noire, la plaque, le pare-chocs, les échappements
    bx_ = lambda y: 2.10-.10*abs(y)**6; nappe([[(x if abs(x) < 2.0 else -bx_(y), y*(YG if x > -1.95 else FL(x, .9)), ZT(x)+.013*(1 if x > -1.95 else .5)+.010*(1-y*y)) for y in Y] for x in (-1.86, -1.90, -1.95, -2.02, -2.07)], 'di', vers=(0, 0, 1), L=.25)
    PA = lambda pr, m, w: nappe([[(-bx_(y)-d, y*w, z) for y in np.linspace(-1, 1, F3(29, 17, 9))] for d, z in pr], m, vers=(-1, 0, 0), L=9); PA(((0, .905), (.012, .895), (.010, .872), (-.004, .866)), 'di', .905); PA(((-.012, .868), (-.016, .455)), 'dn', .90); PC(-1, bx_, .905, 'dg'); PA(((.046, .412), (.058, .409), (.058, .388), (.046, .385)), 'dn', .925); PA(((-.02, .34), (-.05, .20)), 'dn', .84)
    xa = lambda y: -bx_(y/.90)
    for s in S2:   # les feux : leur coque en grille, huit cases
        c0, c1 = .265, .865; nappe([[(xa(y)-.022, s*y, z) for y in np.linspace(c0, c1, 21)] for z in (.600, .800)], 'dcad', vers=(-1, 0, 0), L=9)
        for z in (.600, .700, .800): nappe([[(xa(y)-d, s*y, z+a) for y in np.linspace(c0, c1, F3(21, 13, 7))] for d, a in ((.010, .008), (.040, .008), (.040, -.008), (.010, -.008))], 'dn', vers=(-1, 0, 0), L=9)
        for y in np.linspace(c0, c1, 5): boite(xa(y)-.038, xa(y)-.01, s*(y-.006), s*(y+.006), .600, .800, 'dn', 0)
        for z in (.835, .575): LOIN or PA(((-.010, z+.004), (.002, z), (-.010, z-.004)), 'dg', .88)
    boite(-2.112, -2.09, -.185, .185, .600, .795, 'dg', .004); boite(-2.118, -2.108, -.165, .165, .612, .783, 'dplq', .003)
    if not LOIN:
        tour_([(-2.1185, -.158, .619), (-2.1185, .158, .619), (-2.1185, .158, .776), (-2.1185, -.158, .776)], .0022, 'dplb', 4); f = lambda u, v, e=0: (-2.119-e*.1, -u, .690+v); globals()['ecrit_'](('OUTATIME'), f, .058, 'dplb', .0044, .62); ecrit_('CALIFORNIA', lambda u, v, e=0: (-2.119, -u, .757+v), .018, 'dr', .0017); [vis(-2.120, s*.135, z, .005, 'dal') for s in S2 for z in (.757, .632)]
        ecrit_('DELOREAN', lambda u, v, e=0: (-2.158, -u, .433+v), .026, 'dal', .0022)
    for s in S2:   # les sorties d'échappement
        with G.at(-2.10, s*.47, .285, ry=-pi/2): lathe(0, 0, -.10, [(.036, 0), (.040, .02), (.040, .155), (.036, .165), (.031, .160), (.030, .04)], 'dc', F3(20, 12, 7), L=9)
    LOIN or cable([(-2.13, -.80, .37), (-2.175, -.45, .335), (-2.175, 0, .35), (-2.175, .45, .335), (-2.13, .80, .37)], .0075, 'do'); nappe([[(x, y, .20) for y in (-.72, .72)] for x in (-2.05, 2.08)], 'dcad', vers=(0, 0, -1), L=9)
    # le pare-brise : son joint, ses montants ; le bandeau du toit, le dos en T entre les portes
    for a, b in ((0, 0), (1, 1)): lisr([PB(a, k, .003) for k in np.linspace(-1, 1, F3(15, 9, 5))], .011, 'dn', 6, 2)
    for s in S2: lisr([PB(t, s) for t in (0, .5, 1)], .017, 'dn', 7, 3); nappe([[tuple(A_(PB(t, s))+(0, s*e, d)) for t in np.linspace(0, 1, 5)] for e, d in ((-.030, .012), (.004, .014), (.020, -.004))], 'di', vers=(0, s, 1), L=9)
    nappe([[(x, y*YR(x), RZ(x, y*YR(x))) for y in np.linspace(-1, 1, F3(19, 11, 7))] for x in (.165, .19, .222)], 'di', vers=(0, 0, 1), L=.25); nappe([[(x, y*.268, RZ(x, y*.268)) for y in np.linspace(-1, 1, 7)] for x in np.linspace(-.445, .17, 7)], 'di', vers=(0, 0, 1), L=.25)
    nappe([[(x, y*YR(x), RZ(x, y*YR(x))) for y in np.linspace(-1, 1, F3(19, 11, 7))] for x in (-.435, -.47, -.50)], 'di', vers=(0, 0, 1), L=.25); [joint([(x, s*.272, RZ(x, .272)+.001) for x in (.165, -.15, -.435)], .0045) for s in S2]
    # l'habitacle : le plancher, le tunnel, les sièges, le tableau de bord, le volant
    nappe([[(x, y, .262) for y in np.linspace(-.80, .80, 5)] for x in np.linspace(-.52, 1.0, 6)], 'dtap', vers=(0, 0, 1), L=.25); nappe([[(-.50-.02*(z > 1), y, z) for y in np.linspace(-.80, .80, 5)] for z in (.26, .6, .92, 1.10)], 'dtap', vers=(1, 0, 0), L=.25); nappe([[(x, y*.55, RZ(x, y*.5)-.022) for y in (-.48, .48)] for x in (-.5, .2)], 'dcui2', vers=(0, 0, -1), L=.25)
    boite(-.50, .74, -.135, .135, .26, .50, 'dcuir', .02); boite(-.50, .30, -.115, .115, .50, .545, 'dcui2', .015)
    for s in S2:
        A = s*.43; S_ = [(.42, .33), (.45, .43), (.40, .475), (.20, .455), (.02, .430), (-.07, .47), (-.14, .62), (-.235, .86), (-.265, .935), (-.30, .94), (-.34, .90), (-.24, .60), (-.17, .33)]
        nappe([[(x, A+u*(.235-.03*(z > .8)), z+(.045*abs(u)**3 if x > -.05 else 0)+0) if x > -.05 else (x+.05*abs(u)**3, A+u*(.235-.05*(z > .75)), z) for u in np.linspace(-1, 1, F3(13, 9, 5))] for x, z in S_], 'dcuir', vers=(0, 0, 1), L=.25, double=False)
        LOIN or [lisr([(x+.004, A+u*.13, z+.006) for x, z in S_[1:9]], .005, 'dcui2', 4, 2) for u in (-1, 1)]; LOIN or [lisr([(x, A-.12, z), (x+.003, A, z+.002), (x, A+.12, z)], .004, 'dcui2', 4, 1) for x, z in ((.34, .478), (.24, .468), (.14, .455), (-.098, .54), (-.135, .63), (-.170, .71), (-.205, .79))]
        boite(-.345, -.26, A-.12, A+.12, .925, 1.04, 'dcuir', .02)
    nappe([[(x+.03*(1-abs(y))**2*0, y*.80, z) for y in np.linspace(-1, 1, 11)] for x, z in ((.92, .50), (.70, .56), (.66, .63), (.655, .74), (.68, .80), (.74, .835), (.86, .862), (.98, .868))], 'dcuir', vers=(-1, 0, .5), L=.25); boite(.60, .72, .22, .64, .74, .845, 'dcuir', .02)
    if not LOIN: [rond(.602, .43+d, .795, -1, [(.038, .0), (.040, .006), (.034, .008)], 'dc', 18) for d in (-.10, .10)]; [rond(.602, .43+d, .795, -1, [(.034, .004), (0, .004)], 'dcad', 14) for d in (-.10, .10)]; [lisr([(.596, .43+d, .795), (.596, .43+d+.018, .812)], .0025, 'dro', 4, 1) for d in (-.10, .10)]; [boite(.640, .664, y-.06, y+.06, .655, .715, 'dcad', .004) for y in (0, -.45)]; [boite(.52, .58, y-.008, y+.008, .505, .53, 'dal', .002) for y in np.linspace(-.08, .08, 5)]
    with G.at(.53, .43, .70, ry=-1.20): a = np.linspace(0, 2*pi, F3(32, 18, 10)); tube([(.180*math.cos(q), .180*math.sin(q), 0) for q in a], .0135, 'dcuir', F3(8, 6, 4), L=9); lathe(0, 0, -.03, [(.055, 0), (.058, .02), (.045, .038), (0, .042)], 'dcui2', F3(16, 10, 6), L=9); [lisr([(0, 0, 0), (.175*math.cos(q), .175*math.sin(q), 0)], .013, 'dcui2', 6, 1) for q in (pi/2, -pi/2, pi)]; lisr([(0, 0, 0), (0, 0, -.22)], .028, 'dcuir', 7, 1)
    lisr([(.36, .0, .54), (.35, .0, .66)], .008, 'dc', 6, 1); boule(.35, 0, .675, .022, 'dcad', (1, 1, 1.1), 10, 7)
    # les boîtiers des dates et de la vitesse, le levier du temps (ce qui brille est à part)
    boite(.62, .73, -.155, .155, .848, .985, 'dal', .006); boite(.645, .73, .50, .64, .87, .945, 'dcad', .006); boite(.26, .40, -.105, -.045, .545, .60, 'dal', .004); lisr([(.33, -.075, .60), (.30, -.075, .70)], .007, 'dc', 6, 1); boule(.30, -.075, .71, .018, 'dr', (1, 1, 1), 9, 6)
    boite(-.505, -.445, -.115, .115, .69, .97, 'dal', .008); boite(-.450, -.437, -.088, .088, .725, .935, 'dcad', .004)   # le boîtier du convecteur temporel, entre les sièges
    if not LOIN: [cable([(-.47, s*.10, z), (-.46, s*.20, z+.05), (-.47, s*.27, .55), (-.49, s*.34, .32)], .006, m) for s in S2 for z, m in ((.74, 'dja'), (.80, 'dr'), (.88, 'dbl'))]; [vis(-.443, s*.103, z) for s in S2 for z in (.705, .955)]
    machine()
def ecrit_(mot, f, h, m, r, l=.92): LET = globals()['_LET']; p = h*l; [lisr([f(-p*len(mot)/2+p*(i+.10)+a*p*.72, (b-.5)*h), f(-p*len(mot)/2+p*(i+.10)+u*p*.72, (v-.5)*h)], r, m, 4, 1) for i, c in enumerate(mot) for a, b, u, v in LET[c]]
_LET = {'O': ((.2, 0, 0, .25), (0, .25, 0, .75), (0, .75, .2, 1), (.2, 1, .8, 1), (.8, 1, 1, .75), (1, .75, 1, .25), (1, .25, .8, 0), (.8, 0, .2, 0)), 'U': ((0, 1, 0, .2), (0, .2, .2, 0), (.2, 0, .8, 0), (.8, 0, 1, .2), (1, .2, 1, 1)), 'T': ((0, 1, 1, 1), (.5, 1, .5, 0)), 'A': ((0, 0, .5, 1), (.5, 1, 1, 0), (.2, .36, .8, .36)), 'I': ((.5, 0, .5, 1),), 'M': ((0, 0, 0, 1), (0, 1, .5, .4), (.5, .4, 1, 1), (1, 1, 1, 0)), 'E': ((1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0), (0, .5, .8, .5)), 'C': ((1, .85, .75, 1), (.75, 1, .25, 1), (.25, 1, 0, .75), (0, .75, 0, .25), (0, .25, .25, 0), (.25, 0, .75, 0), (.75, 0, 1, .15)), 'L': ((0, 1, 0, 0), (0, 0, 1, 0)), 'F': ((1, 1, 0, 1), (0, 1, 0, 0), (0, .5, .8, .5)), 'R': ((0, 0, 0, 1), (0, 1, .8, 1), (.8, 1, 1, .75), (1, .75, .8, .5), (.8, .5, 0, .5), (.5, .5, 1, 0)), 'N': ((0, 0, 0, 1), (0, 1, 1, 0), (1, 0, 1, 1)), 'D': ((0, 0, 0, 1), (0, 1, .7, 1), (.7, 1, 1, .7), (1, .7, 1, .3), (1, .3, .7, 0), (.7, 0, 0, 0))}
# ------------------------------------------------------------------ la machine à voyager dans le temps
def machine():
    zp = lambda x: ZL(x)-.045   # le plateau, un peu sous l'arête du toit
    nappe([[(x, y*(YR(x)-.01), zp(x)-.012) for y in np.linspace(-1, 1, 7)] for x in np.linspace(-1.90, -.50, 9)], 'dcad', vers=(0, 0, 1), L=.15); nappe([[(-.50, y*.56, z) for y in (-1, 1)] for z in (zp(-.5)-.012, RZ(-.5, 0))], 'dcad', vers=(-1, 0, 0), L=9)
    for s in S2: nappe([[(x, s*(YR(x)-.004), z) for x in np.linspace(-1.90, -.50, 7) for z in [zp(x)-.012+(ZL(x)-zp(x)+.012)*t]] for t in (0, 1)], 'di', vers=(0, -s, 0), L=.2); lisr([(x, s*YR(x), ZL(x)) for x in (-1.90, -1.2, -.50)], .008, 'di', 6, 2)
    for i in range(4): x = -.565-i*.082; nappe([[(x+a, y*.535, ZL(x)+b) for y in (-1, 0, 1)] for a, b in ((.040, -.034), (.036, -.008), (-.040, .004), (-.044, -.004), (.030, -.040))], 'dn', L=9, double=True)   # les persiennes qui restent
    # au-dessus : le châssis d'alu, deux longerons, les traverses
    for s in S2: poutre_((-.90, s*.40, zp(-.90)+.035), (-1.78, s*.40, zp(-1.78)+.05), .035, 'dal'); poutre_((-.90, s*.565, ZL(-.9)+.016), (-1.92, s*.63, .955), .030, 'dal')
    for x in (-.92, -1.30, -1.70): poutre_((x, -.56, ZL(x)+.012), (x, .56, ZL(x)+.012), .026, 'dal')
    # le réacteur : l'embase hexagonale, la cuve à ailettes, la couronne de chrome, les six bougies
    x0 = -1.36; z0 = ZL(x0)-.035
    with G.at(x0, 0, z0, ry=-.13):
        lathe(0, 0, 0, [(.245, 0), (.245, .030), (.225, .042)], 'dal', 6, L=9); lathe(0, 0, .03, [(.200, 0), (.205, .02), (.205, .085), (.190, .10), (.150, .108)], 'dn', F3(36, 22, 12), L=9)
        [bx(-.004, .004, .150, .222, .045, .125, 'dg', .001, L=9) if False else lisr([(.200*math.cos(a), .200*math.sin(a), .050), (.216*math.cos(a), .216*math.sin(a), .060), (.216*math.cos(a), .216*math.sin(a), .118), (.165*math.cos(a), .165*math.sin(a), .140)], .0045, 'dal', 4, 1) for a in np.arange(F3(36, 20, 10))*2*pi/F3(36, 20, 10)]
        a = np.linspace(0, 2*pi, F3(37, 22, 12)); tube([(.165*math.cos(q), .165*math.sin(q), .146) for q in a], .013, 'dc', F3(8, 6, 4), L=9); lathe(0, 0, .11, [(.150, 0), (.120, .03), (.080, .036), (.078, .080), (.070, .092), (.048, .095), (.046, .070), (0, .068)], 'dal', F3(28, 16, 9), L=9)
        for k in range(6): q = k*pi/3+.3; c, d = math.cos(q), math.sin(q); cyl((.112*c, .112*d, .135), (.112*c, .112*d, .185), .013, 'dbc', F3(10, 7, 4)); LOIN or cable([(.112*c, .112*d, .19), (.16*c, .16*d, .235), (.235*c, .235*d, .19), (.27*c, .27*d, .04)], .006, ('dr', 'dbl', 'dja')[k % 3], 6)
    for s in S2:
        # les bobines de cuivre, trois par côté, entre leurs joues ; leurs fils
        for k in range(3):
            x = -.985-k*.135; z = ZL(x)+.062; cyl((x, s*.265, z), (x, s*.525, z), .036, 'dn'); n = F3(15, 9, 4)
            [LOIN or tube([(x+.041*math.cos(q), s*(.290+i*.210/(n-1)), z+.041*math.sin(q)) for q in np.linspace(0, 2*pi, F_(13, 9))], .0075, 'dcu', 5, L=9) for i in range(n)]
            LOIN and lisr([(x, s*.285, z), (x, s*.505, z)], .046, 'dcu', 7, 1)
            for y in (.270, .515): cyl((x, s*(y-.007), z), (x, s*(y+.007), z), .054, 'dr', F3(18, 11, 6), False); LOIN or lathe_y(x, s*(y+(.008 if y > .4 else -.008)), z, .054, s if y > .4 else -s, 'dr')
            LOIN or cable([(x, s*.53, z), (x-.01, s*.575, z+.035), (x-.05, s*.605, z-.01), (x-.06, s*.61, ZL(x)-.02)], .0055, ('dja', 'do', 'dbl')[k])
        # les boîtes noires, leurs boutons et leurs voyants, les grosses gaines
        boite(-1.70, -1.50, s*.255, s*.52, ZL(-1.6)-.02, ZL(-1.6)+.10, 'dal', .008); boite(-1.685, -1.515, s*.275, s*.50, ZL(-1.6)+.10, ZL(-1.6)+.108, 'dcad', .003)
        if not LOIN: [boule(-1.655+i*.036, s*(.30+j*.045), ZL(-1.6)+.112, .010, ('dr', 'dja', 'dve', 'dbc')[(i+j) % 4], (1, 1, .7), 7, 4) for i in range(4) for j in range(4)]; [vis(x, s*y, ZL(-1.6)+.104) for x in (-1.692, -1.508) for y in (.263, .512)]
        gaine([(-.90, s*.30, ZL(-.9)+.02), (-.98, s*.215, ZL(-.98)+.075), (-1.12, s*.19, ZL(-1.1)+.10), (-1.24, s*.17, ZL(-1.2)+.09)], .026, 'dal'); gaine([(-1.45, s*.17, ZL(-1.45)+.10), (-1.60, s*.13, ZL(-1.6)+.13), (-1.74, s*.24, ZL(-1.74)+.16), (-1.80, s*.36, 1.10)], .034, 'dg')
        # le grand évent : une tuyère carrée qui s'évase, ses nervures, ses lames, l'intérieur noir
        c = s*.455; P = lambda t, k=1.: (A_((-1.66, c, .985))*(1-t)+A_((-2.10, c, 1.290))*t, (.105+.095*t**1.4)*k, (.085+.105*t**1.4)*k); ax = A_((-.822, 0, .570)); up = A_((.570, 0, .822))
        def anneau(t, k=1., d=0): o, w, h = P(t, k); o = o+ax*d; r = .22; return [tuple(o+A_((0, 1, 0))*u*w+up*v*h) for u, v in ((-1, -1+r), (-1, 1-r), (-1+r, 1), (1-r, 1), (1, 1-r), (1, -1+r), (1-r, -1), (-1+r, -1), (-1, -1+r))]
        nappe([anneau(t) for t in np.linspace(0, 1, F3(9, 6, 4))]+[anneau(1, 1.05), anneau(1, 1.05, .025), anneau(1, .90, .025), anneau(.80, .84), anneau(.30, .8)], 'dn', L=.2, double=True); nappe([anneau(.34, .80), anneau(.34, .02)], 'dcad', L=9, double=True); nappe([anneau(0, 1), anneau(0, .02)], 'dn', L=9, double=True)
        LOIN or [lisr(anneau(t, 1.03), .0085, 'dal', 5, 1) for t in np.linspace(.12, .88, F_(6, 4))]
        for v in np.linspace(-.72, .72, F3(7, 5, 3)): o, w, h = P(.97, .90); nappe([[tuple(o+A_((0, 1, 0))*u*w+up*(v*h+q)+ax*e) for u in (-1, 1)] for q, e in ((-.010, -.050), (.004, .012), (.010, .006), (-.003, -.052))], 'dal', L=9, double=True)
        LOIN or [nappe([[tuple(P(.97, .9)[0]+A_((0, 1, 0))*(u*P(.97, .9)[1]+b)+up*v*P(.97, .9)[2]+ax*(.004)) for v in (-.95, .95)] for b in (-.004, .004)], 'dal', L=9, double=True) for u in (-.34, .34)]
        cyl((-1.76, c, .93), (-1.90, c, 1.06), .040, 'dal'); boite(-1.86, -1.66, c-.10, c+.10, .925, .985, 'dg', .01); [cable([(-1.72, c+s*.10, .98), (-1.80, c+s*.165, 1.04), (-1.92, c+s*.185, 1.0), (-1.98, c+s*.17, .92)], .009, m) for m in ('do',)]
        # le cadre d'argent, qui monte du bas de caisse, borde la custode et file sur le coffre ; les conduites du flanc
        F0 = lambda x, z, e=.02: (x, s*(FL(x, z)+e), z)
        for x in (-.60, -.505): poutre__([F0(x, .30), F0(x-.02, .58, .026), F0(x-.05, .87, .02), (x-.07, s*(YG+.03), .93), (x-.11, s*(YR(x)+.085), ZL(x)-.02), (x-.13, s*(YR(x)+.02), ZL(x)+.022)], .017, 'dal')
        poutre__([F0(-1.90, .47), F0(-1.92, .72, .024), F0(-1.93, .885, .012), (-1.92, s*.80, .935), (-1.92, s*.64, .955)], .017, 'dal'); poutre__([F0(-.64, .79, .024), F0(-1.2, .80, .024), F0(-1.92, .795, .024)], .015, 'dal')
        LOIN or [boite(x-.03, x+.03, s*(FL(x, .8)+.012), s*(FL(x, .8)+.050), .770, .828, 'dcad', .005) for x in (-.90, -1.55)]; LOIN or [vis(x, s*(FL(x, .8)+.050), .80, .009) for x in (-.90, -1.55)]
        for z, m, r in ((.690, 'do', .010), (.715, 'dbl', .008), (.664, 'dal', .012)):
            cable([F0(AV-.40, z-.02, .010), F0(AV-.36, z+.02, .016), F0(AV-.1, z+.055, .016), F0(AV+.2, z+.030, .014), F0(AV+.42, z-.075, .012), F0(1.80, .555 if m == 'do' else .54, .012), F0(1.98, .50, .004)] if z != .690 or True else [], r, m)
        [LOIN or boite(x-.018, x+.018, s*(FL(x, zz)+.004), s*(FL(x, zz)+.036), zz-.040, zz+.045, 'dal', .004) for x, zz in ((AV-.26, .735), (AV+.10, .745))]
        [cable([F0(-.63, z, .012), F0(-.75, z+.01, .016), F0(-.86, z+.06, .014), F0(-1.0, .752, .012)], r, m) for z, m, r in ((.60, 'do', .010), (.64, 'dbl', .008))]
        LOIN or cable([(-.80, s*.55, ZL(-.8)-.01), (-.78, s*.62, ZL(-.8)+.02), (-.80, s*.74, .98), (-.82, s*.84, .915)], .009, 'do')
        poutre__([(x, s*(FL(x, .25)+.014), .262) for x in (-.80, 0, .82)], .014, 'dal')
    # le petit réacteur ménager, blanc, planté entre les deux évents
    with G.at(-1.80, 0, .945, ry=-.10):
        n = F3(28, 16, 9); lathe(0, 0, 0, [(.120, 0), (.120, .030), (.092, .045)], 'dal', n, L=9); lathe(0, 0, .03, [(.088, 0), (.092, .02), (.092, .125), (.080, .150), (.060, .158)], 'dbc', n, L=9); lathe(0, 0, .185, [(.062, 0), (.068, .008), (.068, .050), (.058, .066), (.026, .074), (0, .075)], 'dn', n, L=9); lathe(0, 0, .070, [(.0935, 0), (.0965, .004), (.0965, .022), (.0935, .026)], 'dn', n, L=9)
        cyl((.0, -.075, .235), (0, .075, .235), .010, 'dc'); LOIN or [boule(-.0925*math.cos(a), .0925*math.sin(a), .125, .007, m, (1, 1, 1), 7, 4) for a, m in ((-.4, 'dr'), (-.13, 'dja'), (.13, 'dve'), (.4, 'dr'))]
        for s in S2: cyl((-.02, s*.115, .02), (-.02, s*.115, .15), .022, 'dbc'); LOIN or cable([(-.02, s*.115, .16), (0, s*.13, .20), (.10, s*.12, .17), (.20, s*.10, .05)], .008, 'do')
    # la boîte du toit, ses antennes
    boite(-.13, .05, -.15, .15, 1.150, 1.205, 'dal', .008); LOIN or [boite(-.11+i*.034, -.095+i*.034, -.152, .152, 1.198, 1.212, 'dn', .001) for i in range(5)]; cable([(-.13, .06, 1.17), (-.28, .05, 1.165), (-.44, .10, 1.15), (-.60, .22, ZL(-.6)+.01), (-.92, .30, ZL(-.92)+.03)], .010, 'dn')
def lathe_y(x, y, z, r, s, m):
    with G.at(x, y, z, rx=-s*pi/2): lathe(0, 0, 0, [(r, -.004), (r*.9, .003), (r*.3, .004), (r*.28, .012), (0, .012)], m, F_(18, 11), L=9)
def poutre_(A, B, w, m): poutre__([A, B], w/2, m)
def poutre__(P, w, m):   # un tube carré, posé sur un chemin
    P = [A_(p, float) for p in P]; R = []; ref = A_((1., 0, 0)) if abs((P[-1]-P[0])[0]) < .5*np.linalg.norm(P[-1]-P[0]) else A_((0, 0, 1.))
    for i, p in enumerate(P):
        d = P[min(i+1, len(P)-1)]-P[max(i-1, 0)]; d /= np.linalg.norm(d); u = np.cross(d, ref); u /= np.linalg.norm(u); v = np.cross(d, u); b = .72; R.append([tuple(p+(u*a+v*c)*w) for a, c in ((1, b), (b, 1), (-b, 1), (-1, b), (-1, -b), (-b, -1), (b, -1), (1, -b), (1, b))])
    o = lambda r, k: [tuple(A_(q)*k+A_(np.mean(r[:-1], 0))*(1-k)) for q in r]; nappe([o(R[0], .02), *R, o(R[-1], .02)], m, L=9, double=False)
# ------------------------------------------------------------------ une porte papillon : l'origine sur sa charnière, au toit ; s : 1 à gauche
PIV = (.272, 1.130)
def porte(s, verre=False):
    x1, x0 = PORT[0]-.004, PORT[1]+.004; bord = lambda z: I_(z, (.86, 1.12), (.83, .160))   # le montant du pare-brise
    cote = lambda x, t, e=0: (x, s*(YG+(YR(x)-YG)*t+e), .885+(ZL(x)-.885)*t)
    with G.at(0, -s*PIV[0], -PIV[1]):
        if verre:
            G.objet(N('dl_vitre_'+('g' if s > 0 else 'd'))); nappe([[cote(x0+.055+(bord(.885+(ZL(0)-.885)*t)-.055-x0-.055)*k, t) for k in np.linspace(0, 1, F3(9, 6, 4))] for t in np.linspace(.07, .90, F3(5, 4, 3))], 'dv', vers=(0, s, .4), L=9); return
        G.objet(N('dl_porte_'+('g' if s > 0 else 'd'))); zb = lambda x: .292; flanc(x0, x1, s, F3(13, 8, 5), zb=zb)
        nappe([[(x, s*(FL(x, .57)+d), .57+z) for x in np.linspace(x0, x1, 6)] for z, d in ((-.021, -.004), (-.017, .010), (.017, .010), (.021, -.004))], 'dn', vers=(0, s, 0), L=9)
        nappe([[(x, s*(FL(x, ZT(x))+(YG-FL(x, ZT(x)))*t), ZT(x)+.012*math.sin(t*pi/2)) for x in np.linspace(x0, x1+.03, 9)] for t in (0, .3, .7, 1)], 'di', vers=(0, 0, 1), L=.25)
        # le cadre de la vitre, la petite vitre qui descend, le morceau de toit
        c = lambda k, t, e=.002: cote(x0+.02+(bord(.885+(ZL(0)-.885)*t)-.03-x0-.02)*k, t, e); R_ = [c(0, .02), c(0, .5), c(0, .97), c(.5, .97), c(1, .97), c(1, .5), c(1, .02), c(.5, .02), c(0, .02)]; lisr(R_, .017, 'dn', F3(7, 5, 4), 1); lisr([c(.10, .05, .004), c(.10, .50, .004), c(.84, .50, .004), c(.72, .05, .004)] if False else [c(.08, .46, .004), c(.55, .46, .004), c(.70, .40, .004), c(.76, .05, .004)], .007, 'dn', 5, 1)
        nappe([[(x0+(.158-x0)*k, s*(.276+(YR(0)-.276)*t), RZ(x0+(.158-x0)*k, .276+(YR(0)-.276)*t)) for k in np.linspace(0, 1, 7)] for t in np.linspace(0, 1, 6)], 'di', vers=(0, 0, 1), L=.25); nappe([[(x0+(.158-x0)*k, s*(.276+(YR(0)-.276)*t), RZ(0, .276+(YR(0)-.276)*t)-.024) for k in (0, 1)] for t in (0, .5, 1)], 'dcui2', vers=(0, 0, -1), L=.25); nappe([[(x0+(.158-x0)*k, s*(.556+d), ZL(0)-.004-e) for k in (0, 1)] for d, e in ((0, 0), (.022, .014), (.018, .034))], 'di', vers=(0, s, .4), L=9)
        # l'intérieur de la porte : la garniture, l'accoudoir, la sangle ; les tranches
        nappe([[(x, s*y, z) for x in np.linspace(x0, x1, 7)] for z, y in ((.292, .84), (.42, .845), (.50, .80), (.555, .79), (.60, .845), (.86, .80))], 'dcuir', vers=(0, -s, 0), L=.25)
        for x, d in ((x0, -1), (x1, 1)): nappe([[(x, s*(yi+(FL(x, z)-yi)*t), z) for t in (0, 1)] for z, yi in ((.292, .84), (.42, .845), (.50, .80), (.60, .845), (.86, .80))], 'dn', vers=(d, 0, 0), L=.25)
        nappe([[(x, s*y, .293) for x in (x0, x1)] for y in (.84, FL(0, .293))], 'dn', vers=(0, 0, -1), L=9); nappe([[(x, s*y, ZT(0)+.004) for x in (x0, x1)] for y in (.78, YG+.02)], 'dn', vers=(0, 0, 1), L=9)
        LOIN or [lisr([(-.10, s*.80, .60), (-.12, s*.775, .50), (-.08, s*.80, .40)], .010, 'dcui2', 5, 3), boite(.20, .34, s*.788, s*.80, .52, .548, 'dc', .003)]; LOIN or [lisr([(x, s*.842, .62+.0*x), (x, s*.808, .84)], .004, 'dcui2', 4, 1) for x in np.linspace(-.36, .66, 9)]
        # la poignée en creux, la serrure, le rétroviseur
        zz = .735; f = FL(-.27, zz); boite(-.355, -.185, s*(f-.03), s*(f+.0025), zz-.024, zz+.024, 'dcad', .004); boite(-.345, -.195, s*(f-.012), s*(f+.006), zz-.002, zz+.018, 'dn', .003); LOIN or cyl((-.40, s*(f-.01), zz), (-.40, s*(f+.004), zz), .011, 'dc')
        lisr([(.585, s*.80, .905), (.60, s*.90, .955)], .014, 'dn', 7, 2); nappe([[(.60+a, s*(.985+u*.095*k), .975+v*.058*k) for u, v in ((-1, -.7), (-.8, -1), (.8, -1), (1, -.6), (.95, .7), (.75, 1), (-.8, 1), (-1, .8), (-1, -.7))] for a, k in ((.075, .02), (.072, .55), (.045, .9), (0, 1), (-.045, 1), (-.050, .94))], 'dn', L=9, double=False, vers=(1, 0, 0)); nappe([[(.552, s*(.985+u*.095*k), .975+v*.058*k) for u, v in ((-1, -.7), (-.8, -1), (.8, -1), (1, -.6), (.95, .7), (.75, 1), (-.8, 1), (-1, .8), (-1, -.7))] for k in (.93, .02)], 'dc', L=9, vers=(-1, 0, 0))
        # les conduites qui passent sur la porte
        [cable([(x1, s*(FL(x1, z)+.012), z), (.3, s*(FL(.3, z)+.014), z-.012), (-.1, s*(FL(-.1, z)+.014), z+.004), (x0, s*(FL(x0, z)+.012), z)], r, m) for z, m, r in ((.452, 'do', .010), (.428, 'dbl', .008), (.480, 'dal', .010))]; [LOIN or boite(x-.016, x+.016, s*(FL(x, .45)+.002), s*(FL(x, .45)+.032), .408, .500, 'dal', .004) for x in (-.28, .16, .58)]
def roue(nom, R, l):   # l'axe : y ; le dehors vers -y
    G.objet(N(nom)); J = R-.105; e = l/2
    with G.at(0, 0, 0, rx=pi/2):
        n = F3(48, 28, 16); lathe(0, 0, 0, [(J+.01, -e+.01), (R-.035, -e), (R-.010, -e+.016), (R, -e+.040), (R, e-.040), (R-.010, e-.016), (R-.035, e), (J+.022, e-.003), (J+.006, e-.012), (J, e-.030)], 'dj', n, L=9, ferme=False)
        if not LOIN:
            for z in (-.045, 0, .045): tube([((R+.0005)*math.cos(a), (R+.0005)*math.sin(a), z) for a in np.linspace(0, 2*pi, n+1)], .0045, 'dcad', 4, L=9)
            for k in range(F_(44, 22)): a = k*2*pi/F_(44, 22); [lisr([((R-.004)*math.cos(a+d), (R-.004)*math.sin(a+d), z0), ((R-.004)*math.cos(a+d+.03), (R-.004)*math.sin(a+d+.03), z1)], .006, 'dj', 4, 1) for d, z0, z1 in ((0, .055, e-.02), (.04, -.055, -e+.02))]
        lathe(0, 0, 0, [(J+.006, e-.016), (J+.004, e-.002), (J-.012, e-.004), (J-.022, e-.026), (J-.026, e-.060)], 'dal', n, L=9, ferme=False); lathe(0, 0, 0, [(J-.026, e-.060), (.07, e-.052), (0, e-.050)], 'dcad', n, L=9, ferme=False)
        nb = F3(24, 18, 12)
        for k in range(nb):   # la jante en turbine : des pales vrillées
            a = k*2*pi/nb; q = lambda r, d, z: (r*math.cos(a+d), r*math.sin(a+d), z); nappe([[q(r, .55*(r-.07)/.13+w*u*pi/nb, e-.014-.006*(r < .1)-.016*(u+1)-z*.028) for u in (-1, -.3, .4, 1)] for r, w, z in ((.066, .95, 0), (.10, .66, 0), (.15, .56, 0), (J-.040, .60, 0), (J-.020, .92, .25))], 'dal', L=9, vers=(0, 0, 1))
        lathe(0, 0, e-.040, [(.074, 0), (.076, .024), (.066, .032), (.036, .034), (.034, .046), (.028, .050), (0, .051)], 'dal', F3(26, 16, 9), L=9); LOIN or [boule(.052*math.cos(a), .052*math.sin(a), e-.006, .009, 'dc', (1, 1, .8), 7, 4) for a in np.arange(4)*pi/2+.4]
def lumieres():   # à part, parce qu'elles brillent : phares, feux, voyants
    fx = lambda y: 2.10-.16*abs(y)**5; xa = lambda y: -(2.10-.10*abs(y/.90)**6)
    G.objet(N('dl_phares'))
    for s in S2:
        for y0 in (.475, .690): X0 = fx(y0/.845)-.012; nappe([[(X0+.006*(1-v*v)*(1-u*u)+(.0016 if (i % 2) and not LOIN else 0), s*(y0+u*.085), .511+v*.039) for i, u in enumerate(np.linspace(-1, 1, F3(17, 9, 3)))] for v in np.linspace(-1, 1, F3(7, 5, 3))], 'dfa', vers=(1, 0, 0), L=9)
    G.objet(N('dl_feux'))
    for s in S2:
        for i in range(4):
            y0, y1 = .271+i*.150, .409+i*.150
            for j, (z0, z1) in enumerate(((.608, .692), (.708, .792))): m = 'dfw' if i == 1 and j == 0 else 'dfo' if i == 3 else 'dfr'; nappe([[(xa(y)-.026-(.004 if (k+l) % 2 and not LOIN else 0), s*y, z) for l, y in enumerate(np.linspace(y0, y1, F3(9, 6, 2)))] for k, z in enumerate(np.linspace(z0, z1, F3(6, 4, 2)))], m, vers=(-1, 0, 0), L=9)
    # le convecteur : un Y de tubes de lumière ; les trois dates, la vitesse ; les voyants
    G.objet(N('dl_flux')); o = A_((-.430, 0, .825))
    for a in (pi/2+2.1, pi/2-2.1, -pi/2): b = {-pi/2: -pi/2}.get(a, a+pi/1 if False else (pi/4 if a < 1.5 else 3*pi/4)); d = A_((0, math.cos(b), math.sin(b))); lisr([o+d*.012, o+d*.078], .0085, 'dfl', F3(8, 6, 4), 1); boule(*(o+d*.084), .013, 'dfl', (1, 1, 1), 8, 6)
    boule(*o, .015, 'dfl', (1, 1, 1), 10, 7)
    G.objet(N('dl_dates')); f = lambda z: lambda u, v: (.6165, -u, z+v)
    for z, m, t in ((.962, 'dro', 'OCT 26 1985 01 21'), (.918, 'dve', 'NOV 05 1955 06 00'), (.874, 'dam', 'OCT 26 1985 01 20')):
        if LOIN: boite(.612, .619, -.13, .13, z-.010, z+.010, m, 0)
        else: chiffres(t, f(z), .021, m, .0016)
    LOIN or chiffres('88', lambda u, v: (.642, .57-u, .908+v), .045, 'dro', .0032)
    if LOIN: boite(.638, .644, .54, .60, .89, .925, 'dro', 0)
    boule(-.04, .09, 1.222, .024, 'dfr', (1, 1, .9), F3(12, 8, 5), F3(8, 5, 3)); boule(-.04, -.09, 1.222, .024, 'dfl', (1, 1, .9), F3(12, 8, 5), F3(8, 5, 3))
def vitres(): G.objet(N('dl_vitres')); nappe([[PB(t, a) for a in np.linspace(-1, 1, F3(25, 15, 9))] for t in np.linspace(.01, .99, 6)], 'dv', vers=(1, 0, .4), L=9)
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; caisse(); [(porte(s), porte(s, True)) for s in S2]; roue('dl_roue_av', RAV, .195); roue('dl_roue_ar', RAR, .235); lumieres(); vitres()
tout(False); tout(True)
_ec = ecrire
def ecrire(f, objs, extra):   # u = métal, v = poli (delorean.js en fait l'inox brossé et les reflets)
    K = A_([(q['metal'], 1-q['rough']) for q in MAT.values()], float)
    for D in objs.values(): D['U'] = K[D['M']]
    _ec(f, objs, extra)
if __name__ == '__main__': finition('delorean', sols={n: None for n in G.objs if 'corps' not in n}, r_l=.05, clair=.16)

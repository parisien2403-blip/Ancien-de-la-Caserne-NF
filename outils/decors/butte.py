# La butte devant le Sacré-Cœur, le square Willette en 1990 : le grand mur de soutènement à trois niches et leurs fontaines, la balustrade, les escaliers, les ifs taillés, les bordures de buis, les réverbères
#   python butte.py <dossier> [échantillons] [leger|compte]     Repère : celui de la basilique (x à droite, -y vers Paris, z en haut) ; la pente descend de 0,42 par mètre à partir de y = -35
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *
import gothique
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/butte.pkl'
for n, c, t, e in (('mur', '#ece5d6', 'assise', 4.), ('mur2', '#ddd4c2', 'assise', 4.), ('taille', '#f2ecdf', 'taille', 1.6), ('sculpte', '#f1ebde', 'taille', 1.6), ('marche', '#d9d0be', 'taille', 1.6), ('marche2', '#cfc5b2', 'taille', 1.6), ('nez', '#e8dfcd', 'taille', 1.6), ('rocaille', '#b9ad97', 'taille', 1.6), ('mousse', '#6d7a4c', 'taille', 1.6), ('eau', '#5f8d8a', None, 1.), ('fonte', '#23342b', None, 1.), ('if1', '#2f5227', None, 1.), ('if2', '#47703a', None, 1.), ('if3', '#1f3a1b', None, 1.), ('ecorce', '#4b3a2b', None, 1.)): mat(n, c, **(dict(tex=t, ech=e) if t else {}))
Lf = lambda a, b: b if LEGER else a
S2 = (-1, 1); P1 = lambda cx, hs, hw: Og(cx, hs, hw, 0.); D = .42; ZS = lambda y: -(-y-35)*D; LZ1 = 35+(28/1.15)/D; LZP, LZE = LZ1-14, LZ1-9; YB = -28/1.15; ZT = ZS(-50); ZP = ZS(-LZP)
def balustre(x, y, z, h=.62):   # la poire de pierre, sa base carrée, son tailloir
    bx(x-.105, x+.105, y-.105, y+.105, z, z+.07, 'taille', .01, L=9); bx(x-.105, x+.105, y-.105, y+.105, z+h-.06, z+h, 'taille', .01, L=9)
    lathe(x, y, z+.07, [(.075, 0), (.090, .02), (.055, .05), (.060, .08), (.105, .19), (.098, .27), (.052, .40), (.048, .44), (.075, .455), (.06, .475), (.07, .49)][::Lf(1, 2)], 'taille', Lf(10, 5), L=9)
def balustrade(P, Q, z, n):   # d'un point à l'autre : le socle, les balustres, la main courante moulurée
    P, Q = np.array(P, float), np.array(Q, float); l = np.linalg.norm(Q-P); a = math.atan2(Q[1]-P[1], Q[0]-P[0])
    with G.at(P[0], P[1], z, rz=a):
        bx(0, l, -.20, .20, 0, .14, 'taille', .02, L=2); nappe([[(x, y, h) for x in np.linspace(0, l, max(2, int(l/2)))] for y, h in ((-.13, .76), (-.25, .80), (-.27, .85), (-.25, .92), (-.16, .95), (.16, .95), (.25, .92), (.27, .85), (.25, .80), (.13, .76))], 'taille', vers=(0, 0, 1)); [nappe([[(x, y, h) for y in (-.24, .24)] for h in (.76, .94)], 'taille', vers=(q, 0, 0)) for x, q in ((0, -1), (l, 1))]
        for i in range(n): balustre((i+.5)*l/n, 0, .14)
def de(x, y, z, w=.72, boule_=0):   # le dé de pierre entre deux travées
    w /= 2; bx(x-w, x+w, y-w, y+w, z, z+.20, 'taille', .03, L=2); bx(x-w+.05, x+w-.05, y-w+.05, y+w-.05, z+.20, z+.86, 'taille', .02, L=2); bx(x-w-.03, x+w+.03, y-w-.03, y+w+.03, z+.86, z+1.02, 'taille', .04, L=2)
    LEGER or [bx(x-w+.14, x+w-.14, *sorted((y+s*(w-.05), y+s*(w-.02))), z+.30, z+.76, 'sculpte', .02, L=9) for s in S2]
    if boule_: lathe(x, y, z+1.02, [(.22, 0), (.24, .04), (.13, .09), (.11, .14), (.20, .20)], 'taille', Lf(14, 7), L=9); boule(x, y, z+1.45, .27, 'sculpte', nu=Lf(18, 8), nv=Lf(12, 5))
def vase(x, y, z, k=1.):   # le vase Médicis, ses godrons et ses anses, garni de feuillage
    with G.at(x, y, z, sc=k):
        lathe(0, 0, 0, [(.30, 0), (.30, .08), (.16, .13), (.12, .22), (.17, .28), (.34, .40), (.38, .52), (.33, .60), (.36, .84), (.48, .96), (.50, 1.0), (.42, 1.0), (.36, .92)], 'sculpte', Lf(22, 9), L=9)
        if not LEGER: [lisr([(.17*math.cos(a), .17*math.sin(a), .29), (.33*math.cos(a), .33*math.sin(a), .39), (.385*math.cos(a), .385*math.sin(a), .51)], [.03, .05, .02], 'sculpte', 6, 3) for a in np.arange(14)*pi/7]; [lisr([(s*.36, 0, .62), (s*.52, 0, .66), (s*.50, 0, .80), (s*.38, 0, .80)], .028, 'sculpte', 6, 4) for s in S2]
        r = np.random.default_rng(int(x*7+999)); [feuille((r.normal(0, .15), r.normal(0, .15), .92), (r.normal(0, .7), r.normal(0, .7), 1), r.uniform(.3, .55), .13, ('if2', 'mousse')[i % 2], 0, .1) for i in range(Lf(46, 14))]
def lion(x, y, z, r):   # le mufle de lion qui crache l'eau
    boule(x, y, z, r, 'sculpte', (1, .7, 1.05), Lf(16, 8), Lf(12, 6)); boule(x, y-r*.62, z-r*.25, r*.50, 'sculpte', (1, .8, .8), Lf(12, 6), Lf(8, 5)); boule(x, y-r*.95, z-r*.08, r*.18, 'sculpte', (1.3, .7, .8), 8, 5)
    for s in S2: boule(x+s*r*.36, y-r*.62, z+r*.22, r*.14, 'ombre', nu=7, nv=5); lisr([(x+s*r*.12, y-r*.78, z+r*.32), (x+s*r*.36, y-r*.76, z+r*.46), (x+s*r*.62, y-r*.45, z+r*.30)], [r*.12, r*.15, r*.06], 'sculpte', 6, 3); boule(x+s*r*.75, y-r*.12, z+r*.72, r*.24, 'sculpte', (1, .6, 1), 8, 6)
    if not LEGER:
        for i in range(17): a = i/17*2*pi+.18; c, d = math.cos(a), math.sin(a); lisr([(x+r*.75*c, y-r*.25, z+r*.75*d), (x+r*1.15*c, y-r*.22, z+r*1.15*d-.02), (x+r*1.42*math.cos(a+.18), y+.02, z+r*1.42*math.sin(a+.18)-.05)], [r*.20, r*.19, r*.03], 'sculpte', 6, 3)
def marches(x0, x1, y0, z0, y1, z1, n, blocs):   # n marches ; chaque dalle a son nez arrondi et sa propre usure
    r = np.random.default_rng(int(abs(x0*31+y0))); ru, ri = (y1-y0)/n, (z1-z0)/n
    for i in range(n):
        y, z = y0+i*ru, z0+(i+1)*ri; X = np.r_[x0, np.sort(x0+(np.arange(1, blocs)+(i % 2)*.5-.25+r.uniform(-.08, .08, blocs-1))*(x1-x0)/blocs), x1] if blocs > 1 else [x0, x1]
        for a, b in zip(X, X[1:]):
            e = r.uniform(0, .008); m = ('marche', 'marche2', 'marche')[r.integers(3)]; g = .006 if not LEGER else 0; a, b = a+g, b-g; nappe([[(q, y+ru+h, z-ri+k-e) for q in (a, b)] for h, k in ((0, .0),)]+[[(q, yy, zz-e) for q in (a, b)] for yy, zz in ((y, z-ri*0), (y+ru*1.0-.03 if ru > 0 else y+ru+.03, z), (y+ru, z-.02), (y+ru, z-.05), (y+ru-(.025 if ru > 0 else -.025), z-.06), (y+ru-(.025 if ru > 0 else -.025), z+ri-.01))][0:], m) if 0 else (nappe([[(q, yy, zz-e) for q in (a, b)] for yy, zz in ((y+.02, z), (y+ru*.5, z-.004), (y+ru+.03, z), (y+ru+.005, z-.018), (y+ru+.005, z-.05))], m, vers=(0, -.2, 1)), nappe([[(q, y+ru+.03, zz-e) for q in (a, b)] for zz in (z-.05, z+ri-.02)], 'marche2', vers=(0, -1, 0)))
# ================================================================== la terrasse : le mur à trois niches, ses fontaines, son balcon
G.objet('terrasse'); Y = -50.; H = -ZT; W = 13.6; NI = [P1(c, ZT+3.35, 2.05) for c in (-8.4, 0, 8.4)]
bx(-W-.25, W+.25, Y-.35, Y+.1, ZT-.6, ZT+.75, 'mur2', .06, L=2.4); perce(-W, W, ZT+.6, -.75, Y, [(o, .62, ZT+.6) for o in NI])
for o in NI:
    bande(o, [(.62, Y), (.62, Y-.10), (.0, Y-.10), (0, Y+1.55)], 'mur', Lf(18, 9), ZT+.6)
    for i in range(Lf(15, 9)):   # les claveaux en bossage, un long, un court, la clef pendante
        n_ = Lf(15, 9); t = pi*(i+.5)/n_; l = 1.05 if i % 2 == 0 else .74; e = .20 if i != n_//2 else .34
        with G.at(o.cx, Y, o.hs, ry=pi/2-t): q = 2.05*math.tan(pi/n_/2); G.add([(x, y, z) for y in (-e, 0) for x, z in ((-q*.97, 2.07), (q*.97, 2.07), (q*.97*(2.05+l)/2.05, 2.05+l), (-q*.97*(2.05+l)/2.05, 2.05+l))], [np.array([[0, 1, 2, 3], [1, 5, 6, 2], [0, 4, 5, 1], [3, 2, 6, 7], [4, 0, 3, 7]])], 'taille', L=9, ang=20, dehors=True)
    for s in S2:   # les piédroits, assise par assise
        for j in range(5): l = 1.05 if j % 2 else .74; z = ZT+.75+j*.55; bx(*sorted((o.cx+s*2.06, o.cx+s*(2.05+l))), Y-.18, Y+.02, z+.02, z+.53, 'taille', .05, L=2)
    # le fond : la rocaille, la conque, le mufle, la vasque et sa nappe d'eau
    plein(o, Y+1.55, 'mur2', ZT+.6, 0, 9, 6); cx = o.cx
    for i in range(Lf(13, 7)): a = pi*(i+.5)/Lf(13, 7); lisr([(cx, Y+1.45, o.hs-.10), (cx+.95*math.cos(a), Y+1.18, o.hs-.10+.95*math.sin(a)), (cx+1.72*math.cos(a), Y+1.42, o.hs-.10+1.72*math.sin(a))], [.05, .17, .15], 'sculpte', 7, 4)
    bx(cx-1.6, cx+1.6, Y+1.25, Y+1.56, o.hs-.36, o.hs-.12, 'taille', .05, L=2); lion(cx, Y+1.32, o.hs-.95, .34); r = np.random.default_rng(int(cx*3+50))
    for i in range(Lf(90, 26)): x = cx+r.uniform(-1.95, 1.95); z = ZT+.9+r.uniform(0, 1.5)*(1-.4*(abs(x-cx) < .5)); boule(x, Y+1.5, z, r.uniform(.12, .30), ('rocaille', 'rocaille', 'mousse')[r.integers(3)], (1, r.uniform(.6, 1.1), r.uniform(.6, .95)), 7, 5)
    lathe(cx, Y+1.05, ZT+1.05, [(.10, 0), (.20, .05), (.55, .16), (.80, .30), (.86, .40), (.80, .42), (.74, .36), (.0, .34)], 'sculpte', Lf(26, 12), L=9); LEGER or [lisr([(cx+.25*math.cos(a), Y+1.05+.25*math.sin(a), ZT+1.08), (cx+.62*math.cos(a), Y+1.05+.62*math.sin(a), ZT+1.20), (cx+.86*math.cos(a), Y+1.05+.86*math.sin(a), ZT+1.42)], [.04, .07, .03], 'sculpte', 6, 3) for a in np.arange(18)*pi/9]
    tube([(cx, Y+.98, o.hs-1.05), (cx, Y+.80, o.hs-1.25), (cx, Y+.72, ZT+1.42)], [.035, .045, .07], 'eau', 7, L=9)
    # le bassin en demi-lune, devant
    T = np.linspace(-pi, 0, Lf(26, 12)); q = lambda R, z, k=1.: [(cx+R*math.cos(t), Y-.15+R*.78*math.sin(t), z) for t in T]
    nappe([q(2.75, ZT-.6), q(2.75, ZT+.18), q(2.82, ZT+.22), q(2.84, ZT+.36), q(2.76, ZT+.44), q(2.40, ZT+.44), q(2.34, ZT+.38), q(2.34, ZT)], 'taille', vers=(0, -1, .2)); nappe([q(2.36, ZT+.27), q(.02, ZT+.27)], 'eau', vers=(0, 0, 1)); nappe([[(cx+x, y, ZT+.62) for x in (-2.05, 2.05)] for y in (Y-.35, Y+1.55)], 'eau', vers=(0, 0, 1)); nappe([[(cx+x, Y-.37, ZT+h) for x in np.linspace(-.7, .7, 5)] for h in (.62, .27)], 'eau', vers=(0, -1, 0))
for x in (-12.75, -4.2, 4.2, 12.75):   # les contreforts à bossages, leurs cartouches
    for j in range(8): z = ZT+.75+j*.585; bx(x-.70, x+.70, Y-.42, Y, z+.02, z+.565, 'taille', .06, L=2)
    LEGER or (cercle(.38, Y-.46, .06, n=24, x=x, z=-1.55), [feuille((x+.05*math.cos(a), Y-.46, -1.55+.05*math.sin(a)), (math.cos(a), -.25, math.sin(a)), .30, .13, 'sculpte') for a in np.arange(8)*pi/4], [lisr([(x+s*.35, Y-.46, -1.35), (x+s*.52, Y-.48, -1.9), (x+s*.25, Y-.47, -2.45)], [.03, .07, .02], 'sculpte', 6, 4) for s in S2])
nappe([[(x, Y-s, z) for x in np.linspace(-W-.3, W+.3, 9)] for s, z in ((0, -1.0), (.30, -.92), (.42, -.70), (.48, -.55), (.72, -.45), (.76, -.22), (.72, -.10), (.60, 0), (-.3, .0))], 'taille', vers=(0, -1, .1)); LEGER or [bx(x-.10, x+.10, Y-.66, Y-.2, -.86, -.56, 'taille', .03, L=9) for x in np.arange(-13.4, 13.5, .62)]
for a, b, n in ((-13.0, -4.6, 24), (-3.8, 3.8, 22), (4.6, 13.0, 24)): balustrade((a, Y-.20), (b, Y-.20), 0, n)
for x in (-13.35, -4.2, 4.2, 13.35): de(x, Y-.20, 0, .80, abs(x) < 9); abs(x) > 9 and vase(x, Y-.20, 1.02, 1.1)
for s in S2:   # les côtés, au-dessus des escaliers
    nappe([[(s*W, y, z) for z in np.linspace(-9, 0, 5)] for y in np.linspace(-50, -35, 7)], 'mur', vers=(s, 0, 0)); balustrade((s*13.35, -49.8), (s*13.35, -35.6), 0, 40); de(s*13.35, -35.2, 0, .8, 1); nappe([[(s*(W+e), y, z) for y in (-50.3, -35)] for e, z in ((0, -.5), (.18, -.42), (.26, -.14), (.2, 0), (-.3, 0))], 'taille', vers=(s, 0, .1))
# ================================================================== un des deux grands escaliers (x de -2,45 à 2,45) : ses marches, ses paliers, ses rampes, ses murets
G.objet('escalier'); n = Lf(110, 55); marches(-2.45, 2.45, -35, 0, -LZP, ZP, n, Lf(3, 1))
for s in S2:
    A_, B_ = -35.0, -LZP; q = lambda y: ZS(y); X = s*2.62
    nappe([[(X+e, y, q(y)+h) for y in np.linspace(A_, B_, Lf(24, 8))] for e, h in ((-.17, -.8), (-.17, .20), (-.24, .24), (-.25, .36), (-.18, .42), (.18, .42), (.25, .36), (.24, .24), (.17, .20), (.17, -.8))], 'taille', vers=(0, .3, 1))   # le muret rampant et son chaperon
    for y in np.linspace(A_-.25, B_+.25, 6): bx(X-.30, X+.30, y-.30, y+.30, q(y)-.8, q(y)+.72, 'taille', .04, L=2); bx(X-.36, X+.36, y-.36, y+.36, q(y)+.72, q(y)+.84, 'taille', .03, L=2); LEGER or boule(X, y, q(y)+.98, .17, 'sculpte', nu=12, nv=8)
for x in (-.03,):   # la rampe de fer du milieu
    Yp = np.linspace(-35.6, -LZP+.5, Lf(28, 12)); [tube([(x, y, ZS(y)-.05), (x, y, ZS(y)+.86)], .022, 'fonte', 6, L=9) for y in Yp]; [tube([(x, y, ZS(y)+h) for y in np.r_[-35.3, Yp, -LZP+.2]], r_, 'fonte', Lf(8, 4), L=9) for h, r_ in ((.88, .030), (.48, .016))]
    LEGER or [boule(x, y, ZS(y)+.92, .045, 'fonte', nu=8, nv=6) for y in Yp]
# ================================================================== le grand escalier du bas, sur toute la largeur, entre ses deux murs
G.objet('bas'); marches(-18.45, 18.45, -LZE, ZP, -LZ1, YB, Lf(30, 15), Lf(9, 1))
bx(-18.45, 18.45, -LZE-.01, -LZP, ZP-1.2, ZP-.02, 'marche', .01, L=2)
for s in S2:
    X = s*18.8; nappe([[(X+e, y, z+h) for y, z in ((-LZP+.1, ZP), (-LZE, ZP), (-LZ1, YB))] for e, h in ((-.36, -6.5), (-.36, .42), (-.46, .47), (-.47, .62), (-.36, .70), (.36, .70), (.47, .62), (.46, .47), (.36, .42), (.36, -6.5))], 'mur', vers=(0, 0, 1))
    for y, z in ((-LZP+.1, ZP), (-LZE, ZP), (-LZ1-.35, YB)): bx(X-.62, X+.62, y-.62, y+.62, z-1.5, z+1.15, 'mur2', .05, L=2); bx(X-.74, X+.74, y-.74, y+.74, z+1.15, z+1.38, 'taille', .06, L=2); vase(X, y, z+1.38, 1.15)
for x in (-9.2, 0, 9.2):
    q = lambda y: ZP+(YB-ZP)*(-y-LZE)/9; Yp = np.linspace(-LZE-.2, -LZ1+.2, Lf(8, 5)); [tube([(x, y, q(y)-.1), (x, y, q(y)+.88)], .024, 'fonte', 6, L=9) for y in Yp]; [tube([(x, y, q(y)+h) for y in Yp], r_, 'fonte', Lf(8, 4), L=9) for h, r_ in ((.90, .032), (.48, .016))]
# ================================================================== l'if taillé en cône : des centaines de rameaux, son pied
G.objet('if'); r = np.random.default_rng(4); lathe(0, 0, .16, [(.30, 0), (.60, .10), (.62, .30), (.40, 1.05), (.16, 1.75), (.0, 2.05)], 'if3', 12, L=9); tube([(0, 0, -.3), (0, 0, .3)], .07, 'ecorce', 7)
for i in range(Lf(620, 90)):
    t = r.uniform(0, 1)**1.25; z = .20+t*1.95; a = r.uniform(0, 2*pi); R = .66*(1-t)**.9+.02; k = Lf(1., 2.2); feuille((R*.86*math.cos(a), R*.86*math.sin(a), z), (math.cos(a), math.sin(a), r.uniform(.5, 1.6)), r.uniform(.13, .23)*k, .055*k, ('if1', 'if2', 'if1', 'if3')[r.integers(4)], 0, .08)
# ================================================================== un mètre de bordure de buis, et l'arceau de fonte des pelouses
G.objet('buis'); r = np.random.default_rng(8); bx(-.5, .5, -.15, .15, 0, .30, 'if3', .05, L=9); [feuille((r.uniform(-.5, .5), r.uniform(-.17, .17), r.uniform(.05, .32)), (r.normal(0, .5), r.normal(0, .8), 1), r.uniform(.06, .12)*Lf(1, 2), .04*Lf(1, 2), ('if1', 'if2', 'if2')[r.integers(3)], 0, .1) for i in range(Lf(190, 40))]
G.objet('arceau'); [tube([(x0+.30-.30*math.cos(t), 0, .02+.36*math.sin(t)) for t in np.linspace(0, pi, Lf(11, 6))], .013, 'fonte', Lf(6, 4), L=9) for x0 in (-.6, -.3, 0)]
NOMS = ['terrasse', 'escalier', 'bas', 'if', 'buis', 'arceau']
if __name__ == '__main__': finir(NOMS, OUT, 'butte', SPP, TMP, t0, {'escalier': 2, 'if': 30, 'buis': 60, 'arceau': 60}, sol={'terrasse': ZT, 'escalier': -60, 'bas': YB, 'if': 0, 'buis': 0, 'arceau': 0})

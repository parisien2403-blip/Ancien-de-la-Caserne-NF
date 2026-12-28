# (10.614) La découvrable beige de la gendarmerie, qu'on conduit : une petite caisse de plastique nervuré, ouverte, pare-brise rabattable à cadre noir ; planche de bord beige, radio, gyrophare bleu.
#   python buggy.py <dossier> [échantillons] [leger|compte]     Repère : +x vers l'avant, +y à gauche, z en haut, 0 au sol
import os; _J = os.path.dirname(os.path.abspath(__file__)); _E = open(_J+'/ecto.py').read(); exec(_E[:_E.index("# ------------------------------------------------------------------ les lignes de la voiture")])
exec(_E[_E.index("def ecrit("):_E.index("def plaqueimm(")]); exec(_E[_E.index("def tour_("):_E.index("XP = ")]); from mathutils import Vector
_Q = open(_J+'/delorean.py').read().split('\n'); exec('\n'.join(l for l in _Q if l.startswith(('def cable(', 'def boite('))))
_i = next(i for i, l in enumerate(_Q) if l.startswith('def cyl(')); _k = _i+1
while _Q[_k].startswith(' '): _k += 1
exec('\n'.join(_Q[_i:_k])); vis = lambda x, y, z, r=.004, m='ec': LOIN or MOB or boule(x, y, z, r, m, (1, 1, 1), 6, 3)
for n, c, r, m in (('mb', '#c9b98a', .42, 0), ('mb2', '#b8a87a', .55, 0), ('mbl', '#f3f1e8', .4, 0), ('mno', '#15161a', .5, 0), ('mgo', '#1b1c1f', .85, 0), ('msi', '#33343a', .55, 0), ('msj', '#26272b', .7, 0), ('mja', '#d9dad8', .35, .1), ('mal', '#9aa0a6', .35, .7), ('mgr', '#7d8288', .5, .2), ('mor', '#e07a14', .2, 0), ('mrg', '#c8161a', .2, 0), ('mbf', '#1c2a63', .5, 0), ('mdo', '#d8b04a', .3, .7), ('mpa', '#f4f1e6', .9, 0), ('mpl', '#0d0e10', .4, 0), ('mve', '#a9c4a0', .4, 0), ('mle', '#ffc46a', .3, 0), ('mrd', '#ff2a20', .3, 0)): mat(n, c, rough=r, metal=m)
AV, AR, RR, RA = 1.165, -1.225, .293, .365; NEZ, CUL = 1.80, -1.72
for k_, v_ in {'D': ((0, 0, 0, 1), (0, 1, .5, 1), (.5, 1, .85, .7), (.85, .7, .85, .3), (.85, .3, .5, 0), (.5, 0, 0, 0)), 'G': ((.85, .85, .42, 1), (.42, 1, 0, .6), (0, .6, 0, .35), (0, .35, .42, 0), (.42, 0, .85, .15), (.85, .15, .85, .48), (.85, .48, .5, .48)), 'E': ((0, 0, 0, 1), (0, 1, .8, 1), (0, .5, .65, .5), (0, 0, .8, 0)), 'N': ((0, 0, 0, 1), (0, 1, .85, 0), (.85, 0, .85, 1)), 'A': ((0, 0, .42, 1), (.42, 1, .85, 0), (.17, .38, .68, .38)), 'R': ((0, 0, 0, 1), (0, 1, .6, 1), (.6, 1, .8, .8), (.8, .8, .6, .52), (.6, .52, 0, .5), (.45, .5, .85, 0)), 'M': ((0, 0, 0, 1), (0, 1, .42, .4), (.42, .4, .85, 1), (.85, 1, .85, 0)), 'I': ((.42, 0, .42, 1),), '9': ((.8, .55, .1, .55), (.1, .55, .1, 1), (.1, 1, .8, 1), (.8, 1, .8, 0), (.8, 0, .1, 0)), '0': ((.05, 0, .05, 1), (.05, 1, .8, 1), (.8, 1, .8, 0), (.8, 0, .05, 0)), 'Y': ((0, 1, .42, .5), (.85, 1, .42, .5), (.42, .5, .42, 0)), 'H': ((0, 0, 0, 1), (.85, 0, .85, 1), (0, .5, .85, .5))}.items(): TRAITS.setdefault(k_, v_)
def dm(x):   # la demi-largeur
    return float(I_(x, (CUL, -1.6, -.9, .7, 1.25, 1.60, 1.76, 1.80), (.742, .760, .765, .765, .752, .722, .690, .672)))
ZH = lambda x: float(I_(x, (CUL, -1.2, -.35, .0, .55, .74, 1.0, 1.45, 1.68, 1.80), (.905, .895, .872, .862, .860, .905, .885, .840, .800, .745)))   # le haut du flanc
def ZB(x):
    z = float(I_(x, (CUL, -1.62, -.86, -.80, .70, .80, 1.60, 1.80), (.425, .400, .385, .300, .300, .330, .380, .350)))
    for c in (AV, AR):
        if abs(x-c) < RA: z = max(z, RR+.02+RA*math.sqrt(max(0, 1-((x-c)/RA)**2)))
    return z
def ner(x, z):   # les nervures couchées de la tôle plastique, entre les ailes
    k = float(I_(x, (-1.70, -1.62, .60, .72), (0, 1, 1, 0)))*float(I_(z, (.36, .40, .795, .815), (0, 1, 1, 0))); t = (z-.38)/.052 % 1; return .0085*k*(1 if .16 < t < .66 else 0)
def FL(x, z):
    a = 0
    for c in (AV, AR): d = math.hypot(x-c, z-RR-.02)-RA; a += .020*math.exp(-(max(0, d)/.045)**2) if z > RR-.05 else 0
    return dm(x)-.030*max(0, (.45-z)/.15)**1.5-.012*max(0, (z-.80)/.1)+ner(x, z)+a
def flanc(s):
    X = [*np.linspace(CUL+.03, NEZ-.02, F3(56, 30, 14))]
    for c in (AV, AR): X += [c+RA*math.cos(t) for t in np.linspace(0, pi, F3(28, 16, 8))]+[c-RA-.004, c+RA+.004]
    X = np.unique(np.round(X, 4)); zz = np.array([.38+.052*(i+t) for i in range(8) for t in (.145, .175, .645, .675)]) if not (LOIN or MOB) else np.linspace(.38, .8, 6)
    nappe([[(x, s*FL(x, z), z) for x in X for z in [ZB(x)+(ZH(x)-ZB(x))*t if j < 0 else max(ZB(x), min(ZH(x), j))]] for t, j in [(0, -1)]+[(0, z) for z in zz]+[(1, -1)]], 'mb', vers=(0, s, 0), L=.25)
    for c in (AV, AR): lisr([(c+(RA+.004)*math.cos(t), s*(FL(c+RA*math.cos(t), RR+.02+RA*math.sin(t))+.004), RR+.02+(RA+.004)*math.sin(t)) for t in np.linspace(-.05, pi+.05, F3(18, 11, 7))], .014, 'mb', F3(8, 6, 4), 2)   # le bord de l'aile
    for c in (AV, AR): nappe([[(c+RA*math.cos(t), s*y, RR+.02+RA*math.sin(t)) for t in np.linspace(0, pi, F3(18, 11, 7))] for y in (.745, .44)], 'mno', vers=(0, 0, -1), L=.3, double=True); nappe([[(c+RA*k*math.cos(t), s*.45, RR+.02+RA*k*math.sin(t)) for t in np.linspace(0, pi, 10)] for k in (1, .02)], 'mno', vers=(0, s, 0), L=9)
    nappe([[(x, s*(FL(x, z)+.003), z) for x in np.linspace(CUL+.05, .74, F3(30, 18, 9))] for z in ((.803, .815, .83) if not LOIN else (.80, .83))], 'mbf', vers=(0, s, 0), L=.25)
    # la porte : son contour, sa charnière noire, sa poignée ; les pattes de la capote
    f = lambda x, z, e=.003: (x, s*(FL(x, z)-ner(x, z)*.0+e), z)
    if not LOIN:
        lisr([f(.60, .858), f(.585, .80), f(.50, .62), f(.36, .43), f(.30, .405), f(-.10, .405), f(-.17, .43), f(-.30, .66), f(-.35, .80), f(-.36, .868)], .0045, 'mno', 4, 3); boite(.36, .66, *sorted((s*(FL(.5, .56)-.004), s*(FL(.5, .56)+.022))), .545, .575, 'mno', .006); [vis(x, s*(FL(.5, .56)+.024), .56, .006) for x in (.40, .45, .60, .64)]
        boite(-.29, -.17, *sorted((s*(FL(-.2, .77)), s*(FL(-.2, .77)+.024))), .755, .782, 'mal', .009); lisr([f(-.24, .768, .02), f(-.24, .768, .036), f(-.13, .764, .036)], .007, 'mal', 6, 2)
        [boite(x-.018, x+.018, *sorted((s*FL(x, .845), s*(FL(x, .845)+.012))), .832, .850, 'mal', .003) for x in (-.48, -.80, -1.12, -1.44)]; lisr([f(.93, .80, .006), f(.99, .835, .012), f(1.05, .855, .006)], .006, 'mno', 5, 3)
        ecrit('GENDARMERIE', lambda u, v, e=0: (-.70-s*u, s*(FL(-.7, .62)+.0035+e*.3), .625+v), .092, 'mbl', .0098)
    if s: lisr([(x, s*(dm(x)-.010), ZH(x)+.004) for x in np.linspace(CUL+.02, .66, F3(12, 8, 5))], .017, 'mb', F3(8, 6, 4), 1)
def corps():
    G.objet(N('bu_corps')); [flanc(s) for s in S2]
    # le capot : bombé, son plateau central relevé, ses trois plis ; il descend vers le nez
    def H(x, v): a = abs(v); return ZH(x)+.052*(1-ss_(.60, .74, a))*I_(x, (.7, 1.0, 1.7, 1.8), (.7, 1, .8, .3))+.012*(1-a*a)-(.05*max(0, a-.93)/.07)+(.009*max(0, 1-abs(a-.32)/.03)+.009*max(0, 1-a/.03))*I_(x, (.8, 1.0, 1.6, 1.72), (0, 1, 1, 0))
    X = np.linspace(.70, NEZ, F3(22, 13, 7)); V = np.unique([*np.linspace(-1, 1, F3(41, 23, 11)), *[s*q for s in S2 for q in (.29, .32, .35, .60, .67, .74, .93)], 0, .03, -.03]); nappe([[(x-.045*v*v*ss_(1.6, 1.8, x), v*(FL(x, ZH(x))-.002), H(x, v)) for v in V] for x in X], 'mb', vers=(0, 0, 1), L=.25); nappe([[(x, v*(FL(x, ZH(x))-.002), H(x, v)+.0025) for v in np.linspace(-.29, .29, F3(13, 9, 5))] for x in np.linspace(.76, 1.70, F3(18, 11, 6))], 'mbf', vers=(0, 0, 1), L=.25)
    LOIN or [boite(1.60, 1.70, s*.40-.013, s*.40+.013, H(1.65, .55)-.012, H(1.65, .55)+.010, 'mal', .004) for s in S2]
    # la face : un nez plat, sa calandre à sept fentes debout, les phares ronds dans leur cuvette, les clignotants, le pare-chocs moulé
    Y = np.linspace(-1, 1, F3(19, 11, 7)); xf = lambda v, z: NEZ-.045*v*v+.03*max(0, (.42-z)/.1)*0; nappe([[(xf(v, z)+dx, v*(dm(NEZ)+.028*(z < .45)), z+(H(NEZ, v)-ZH(NEZ))*(z > .74)) for v in Y] for z, dx in ((ZH(NEZ), 0), (.715, .008), (.47, .008), (.455, .035), (.355, .040), (.335, .0), (.33, -.12))], 'mb', vers=(1, 0, 0), L=.3)
    boite(1.765, 1.822, -.335, .335, .505, .700, 'mb2', .012); boite(1.80, 1.8245, -.315, .315, .520, .686, 'mno', .003); [boite(1.795, 1.832, y-.0165, y+.0165, .518, .688, 'mb', .005) for y in np.linspace(-.315, .315, 8)]; LOIN or lathe(0, 0, 0, [(0, 0)], 'mno', 4) if False else None
    for s in S2:
        y = s*.500; rond(1.765, y, .600, 1, [(.118, .02), (.122, .045), (.112, .052), (.104, .040)], 'mb2', 30); rond(1.775, y, .600, 1, [(.104, .02), (.106, .046), (.098, .050)], 'ec', 30); rond(1.790, y, .600, 1, [(.098, .030), (.075, .044), (.04, .050), (0, .052)], 'mbl', 26); LOIN or [lisr([(1.838-.10*q*q*4*.5, y+q, .600+z) for z in (-.055, .055)], .0012, 'mal', 3, 1) for q in np.linspace(-.06, .06, 7)]
        boite(1.78, 1.822, s*.50-.075, s*.50+.075, .412, .450, 'mor', .007); [LOIN or vis(1.842, s*q, .395, .005) for q in (.30, .62)]
    boite(1.80, 1.848, -.215, .215, .348, .438, 'mpl', .004); LOIN or ecrit('GN 1990', lambda u, v, e=0: (1.849+e*.2, u, .393+v), .052, 'mbl', .0052)
    # derrière : le panneau, son hayon, les feux, la plaque
    nappe([[(CUL+.03*(abs(v) > .97)+dx, v*(dm(CUL)+.012), z) for v in Y] for z, dx in ((.905, 0), (.80, 0), (.44, 0), (.425, -.035), (.34, -.035), (.33, .10))], 'mb', vers=(-1, 0, 0), L=.3); LOIN or lisr([(CUL-.003, y, z) for y, z in ((-.60, .895), (-.60, .50), (.60, .50), (.60, .895))], .0045, 'mno', 4, 1)
    for s in S2:
        for y, z, r, m in ((.665, .70, .038, 'mrg'), (.565, .70, .038, 'mor'), (.625, .605, .026, 'mrg')): rond(CUL+.004, s*y, z, -1, [(r*1.2, 0), (r*1.2, .008), (r*1.02, .010), (r, .020), (r*.6, .032), (0, .036)], m, 18)
        LOIN or (boite(CUL-.012, CUL, *sorted((s*.38, s*.50)), .840, .858, 'mno', .003), boite(CUL-.012, CUL, *sorted((s*.40, s*.47)), .50, .54, 'mal', .003), ecrit('GENDARMERIE', lambda u, v, e=0: (CUL-.004-e, -s*.0+(s*.355)-u, .655+v), .042, 'mbl', .0044))
    boite(CUL-.014, CUL, -.125, .125, .565, .775, 'mpl', .004); LOIN or (ecrit('GN', lambda u, v, e=0: (CUL-.0155, -u, .720+v), .066, 'mbl', .0062), ecrit('1990', lambda u, v, e=0: (CUL-.0155, -u, .622+v), .066, 'mbl', .0062)); boite(CUL-.025, CUL-.01, -.06, .06, .50, .52, 'mno', .004)
    # dessous : le châssis, le pot, les bras
    boite(-1.55, 1.55, -.40, .40, .235, .345, 'mno', .02); LOIN or (lisr([(.75, -.52, .27), (.0, -.56, .245), (-.55, -.58, .24), (-.86, -.66, .245)], .030, 'mgr', 8, 3), [lisr([(c, -.62, RR), (c, .62, RR)], .030, 'mno', 7, 1) for c in (AV, AR)]); [lisr([(.72, s*.70, .285), (-.80, s*.70, .285)], .020, 'mno', 6, 1) for s in S2]
    # le cadre du pare-brise, ses essuie-glaces, les rétroviseurs, le gyrophare
    PBa, PBh = (.715, .925), (.560, 1.375); e = lambda t, s, w=.625: (PBa[0]+(PBh[0]-PBa[0])*t, s*w, PBa[1]+(PBh[1]-PBa[1])*t)
    for r_, k in ((.019, .0),): [lisr([e(0, s), e(1, s)], r_, 'mno', F3(8, 6, 4), 1) for s in S2]; lisr([e(0, -1), e(0, 1)], .024, 'mno', F3(8, 6, 4), 1); lisr([e(1, -1), e(1, 1)], .022, 'mno', F3(8, 6, 4), 1)
    for s in S2:
        boite(.68, .76, *sorted((s*.60, s*.66)), .885, .955, 'mno', .008); LOIN or [vis(.665, s*.63, z, .007) for z in (.905, .935)]; [LOIN or boule(*e(t, s, .625), .021, 'mal', (1, .9, 1), 8, 6) for t in (.93,)]
        lisr([(.70, s*.70, .905), (.72, s*.80, .945), (.70, s*.865, .985)], .008, 'ec', F3(7, 5, 4), 3); m = [(s*.885+.075*q*abs(math.cos(t))**.6*np.sign(math.cos(t)), 1.02+.048*q*abs(math.sin(t))**.6*np.sign(math.sin(t))) for q in (1,) for t in np.linspace(0, 2*pi, F3(25, 15, 9))]; nappe([[(x, s*.885+(y-s*.885)*k, 1.02+(z-1.02)*k) for y, z in m] for x, k in ((.745, .02), (.742, .6), (.728, .92), (.706, 1), (.697, .97))], 'ec', vers=(1, 0, 0), L=9, double=True); nappe([[(.698, s*.885+(y-s*.885)*k, 1.02+(z-1.02)*k) for y, z in m] for k in (.97, .02)], 'mja', vers=(-1, 0, 0), L=9)
    if not LOIN:
        for y in (.36, -.12): a = A_(e(.03, 1, y))+(.03, 0, 0); b = A_(e(.30, 1, y-.30))+(.022, 0, 0); lisr([a, b], .0055, 'mal', 5, 1); q = b-a; lisr([a+q*.35+(.0, 0, -.004), b+q*.06+(0, 0, .002)], .0060, 'mno', 4, 1); boule(*a, .016, 'mno', (1, 1, 1), 8, 6)
    lisr([(.585, 0, 1.352), (.565, 0, 1.300)], .008, 'mno', 6, 1); m = [(.108*abs(math.cos(t))**.5*np.sign(math.cos(t)), .034*abs(math.sin(t))**.5*np.sign(math.sin(t))) for t in np.linspace(0, 2*pi, F3(25, 15, 9))]; nappe([[(x, y*k, 1.272+z*k) for y, z in m] for x, k in ((.580, .05), (.575, .8), (.560, 1), (.548, 1), (.545, .94))], 'mno', vers=(1, 0, 0), L=9, double=True); nappe([[(.5455, y*k, 1.272+z*k) for y, z in m] for k in (.94, .02)], 'mja', vers=(-1, 0, 0), L=9)
    lathe(.80, .52, .900, [(.062, 0), (.062, .030), (.050, .040), (.050, .070), (.058, .072), (.058, .080)], 'mno', F3(22, 14, 8), L=9)
    interieur()
ss_ = lambda a, b, x: (lambda t: t*t*(3-2*t))(max(0, min(1, (x-a)/(b-a))))
def gyro(): G.objet(N('bu_bleu')); lathe(.80, .52, .978, [(.056, 0), (.056, .075), (.050, .098), (.032, .114), (0, .118)], 'ebl', F3(24, 14, 8), L=9)
def vitre():
    G.objet(N('bu_vitres')); nappe([[(.715-.155*t, y, .925+.45*t) for y in (-.615, .615)] for t in (.02, .98)], 'ev', vers=(1, 0, .3), L=9)
def siege(y):
    c = [(.27, .455), (.24, .492), (.05, .500), (-.12, .478), (-.20, .470)]; q = lambda P, w, m: nappe([[(x, y+v*w, z-.020*abs(v)**5+(0 if LOIN or MOB else .0065*abs(math.sin(k*2.6)))) for v in np.linspace(-1, 1, 9)] for k, (x, z) in enumerate(courbe([(x, 0, z) for x, z in P], F_(7, 3))[:, ::2])], m, vers=(.3, 0, 1), L=.2)
    q(c, .225, 'msi'); boite(-.20, .27, y-.222, y+.222, .400, .474, 'msj', .025); d = [(-.150, .480), (-.200, .60), (-.250, .74), (-.290, .860), (-.300, .885), (-.325, .880)]; q(d, .215, 'msi'); nappe([[(x-.045, y+v*.212, z-.01) for v in np.linspace(-1, 1, 5)] for x, z in d], 'msj', vers=(-1, 0, 0), L=.3); [nappe([[(x-a*.045, y+s*.213, z-.008) for x, z in d] for a in (0, 1)], 'msj', vers=(0, s, 0), L=.3) for s in S2]
    LOIN or [lisr([(x, y+s*.19, .40), (x, y+s*.19, .345)], .012, 'mal', 6, 1) for x in (-.15, .22) for s in S2]
def interieur():
    # le bac : le plancher nervuré, les parois, les passages de roue, la plage arrière
    def fd(x): return float(I_(x, (-1.68, -.95, -.90, .62, .80), (.470, .470, .350, .350, .42)))
    X = np.linspace(-1.68, .80, F3(34, 18, 9)); Yy = np.linspace(-.70, .70, F3(85, 25, 9)); nappe([[(x, y, fd(x)+(0 if LOIN or MOB else .006*(1 if (y/.05) % 1 < .5 else 0)*(abs(y) < .60))) for y in Yy] for x in X], 'mb2', vers=(0, 0, 1), L=.2)
    for s in S2:
        nappe([[(x, s*(dm(x)-.035), z) for x in X] for z in (.345, .60, .865)], 'mb2', vers=(0, -s, 0), L=.2); nappe([[(x, s*y, ZH(x)+.010) for x in np.linspace(CUL+.02, .68, 9)] for y in (.722, .752)], 'mb', vers=(0, 0, 1), L=.3)
        nappe([[(x, s*y, z) for x in np.linspace(-1.69, -.84, 5)] for y, z in ((.735, .765), (.50, .765), (.488, .750), (.485, .46))], 'mb', vers=(0, -s, 1), L=.3); nappe([[(x, s*y, z) for y in (.735, .485)] for x, z in ((-.84, .765), (-.835, .46))], 'mb', vers=(1, 0, 0), L=.3)
        LOIN or [lisr([(-1.62, s*y, .768), (-.90, s*y, .768)], .006, 'mb', 4, 1) for y in (.54, .59, .64, .69)]
        LOIN or (boite(.02, .52, *sorted((s*.722, s*.735)), .50, .74, 'mb', .02), boite(.08, .46, *sorted((s*.715, s*.728)), .55, .69, 'mno', .015))   # le vide-poche de la porte
    nappe([[(CUL+.035, y, z) for y in (-.72, .72)] for z in (.46, .90)], 'mb2', vers=(1, 0, 0), L=.3); lisr([(CUL+.018, -.74, .912), (CUL+.018, .74, .912)], .017, 'mb', F3(8, 6, 4), 1)
    [siege(y) for y in (.32, -.32)]; boite(-.86, -.48, -.60, .60, .455, .570, 'msi', .035); nappe([[(x, y, z) for y in np.linspace(-.60, .60, 9)] for x, z in ((-.80, .56), (-.86, .70), (-.905, .845), (-.925, .855), (-.94, .84), (-.90, .56))], 'msi', vers=(1, 0, .3), L=.2, double=True); LOIN or [lisr([(-.49, y, .573), (-.80, y, .573), (-.865, y, .72), (-.90, y, .845)], .0035, 'msj', 4, 3) for y in np.linspace(-.5, .5, 9)]
    # la roue de secours, couchée derrière ; la jerrycane
    lathe(-1.30, .10, .478, [(.20, .0), (.285, .012), (.290, .06), (.285, .110), (.20, .122), (.185, .11)], 'mgo', F3(34, 20, 12), L=9); lathe(-1.30, .10, .490, [(.188, .095), (.17, .07), (.09, .075), (.07, .095), (0, .098)], 'mja', F3(28, 18, 10), L=9); LOIN or (boite(-1.58, -1.40, -.46, -.34, .478, .80, 'mbf', .02), lisr([(-1.55, -.40, .80), (-1.53, -.40, .84), (-1.45, -.40, .84), (-1.43, -.40, .80)], .009, 'mbf', 5, 2))
    # la planche de bord : un bac beige ; son rebord, la face, le creux du milieu ; la casquette et ses cadrans (l'écran est posé par le jeu)
    ys = np.linspace(-.72, .72, F3(25, 15, 9)); q = lambda pr, m='mb', a=0, b=1: nappe([[(x, a+(y if not a and b == 1 else y/.72*b), z) for y in ys] for x, z in pr], m, vers=(-1, 0, .6), L=.2); q(((.80, .905), (.70, .915), (.650, .912), (.628, .900), (.622, .882), (.632, .866), (.655, .858), (.668, .835), (.672, .745), (.655, .728), (.625, .722), (.612, .708), (.618, .690), (.650, .682), (.78, .66)))
    nappe([[(x, y, z) for y in np.linspace(-.70, .70, 9)] for x, z in ((.78, .665), (.80, .42))], 'mb2', vers=(-1, 0, 0), L=.3)
    y0, y1 = .155, .485; C = [(y0-.02, .705), (y0-.012, .84), (y0+.03, .888), (.32, .898), (y1-.03, .888), (y1+.012, .84), (y1+.02, .705), (.32, .698), (y0-.02, .705)]; nappe([[(x, .32+(y-.32)*k, .80+(z-.80)*k) for y, z in C] for x, k in ((.70, 1.06), (.612, 1.02), (.592, .98), (.588, .93), (.600, .89))], 'mb', vers=(-1, 0, 0), L=.2, double=True); boite(.601, .64, y0, y1, .708, .884, 'mno', .004)
    for y in (.60, -.60): rond(.655, y, .800, -1, [(.046, -.02), (.047, .010), (.040, .012), (.036, .004), (0, .002)], 'mno', 22); LOIN or [lisr([(.648, y-.03, z), (.648, y+.03, z)], .003, 'mgr', 4, 1) for z in (.786, .800, .814)]
    # la radio et son fil en tire-bouchon, la plaque, le levier au tableau, le contact, l'interrupteur du gyrophare
    boite(.560, .68, -.475, -.275, .795, .872, 'mno', .008); boite(.556, .562, -.375, -.300, .835, .862, 'mve', .002); boite(.557, .562, -.465, -.420, .806, .862, 'msj', .002); LOIN or ([rond(.560, y, .812, -1, [(.006, 0), (.006, .006), (0, .007)], 'mgr', 9) for y in np.linspace(-.405, -.300, 6)], rond(.560, -.396, .848, -1, [(.013, 0), (.012, .012), (0, .013)], 'mgr', 14), [lisr([(.5555, -.458+i*.007, .810), (.5555, -.458+i*.007, .858)], .0012, 'mgr', 3, 1) for i in range(6)])
    if not (LOIN or MOB):
        A = courbe([(.558, -.290, .808), (.545, -.265, .70), (.540, -.285, .56), (.545, -.37, .515), (.545, -.455, .56), (.548, -.475, .70), (.556, -.470, .800)], 8); n = len(A); u = np.linspace(0, n-1, 330); P = np.stack([np.interp(u, np.arange(n), A[:, i]) for i in range(3)], 1); t = u/(n-1)*2*pi*42; tube(P+np.stack([np.cos(t)*.011, np.sin(t)*.011, np.sin(t)*.003], 1), .0035, 'mno', 4, L=9)
    boite(.607, .616, -.665, -.455, .694, .724, 'mno', .003); LOIN or (tour_([(.6065, y, z) for y, z in ((-.66, .697), (-.46, .697), (-.46, .721), (-.66, .721))], .0012, 'mbl', 3), ecrit('GENDARMERIE', lambda u, v, e=0: (.6062, -.56-u, .709+v), .0150, 'mbl', .0014))
    lisr([(.70, .045, .660), (.60, .045, .655), (.525, .040, .672), (.50, .038, .705)], (.012, .010, .008, .008), 'ec', F3(8, 6, 4), 4); boule(.497, .038, .722, .024, 'mno', (1, 1, 1), F3(16, 10, 7), F3(11, 8, 5)); boite(.60, .66, .01, .08, .636, .690, 'mb2', .006)
    LOIN or (rond(.612, .118, .705, -1, [(.013, 0), (.013, .006), (.007, .008), (0, .008)], 'ec', 14), lisr([(.604, .118, .705), (.590, .118, .703)], .005, 'mgr', 5, 1), lisr([(.592, .118, .692), (.592, .118, .650)], .0016, 'mgr', 4, 1), boite(.588, .596, .110, .126, .635, .655, 'mbf', .003), boite(.606, .612, -.085, -.025, .702, .714, 'mbf', .001), rond(.612, -.055, .692, -1, [(.009, 0), (.009, .005), (.005, .006)], 'ec', 12), lisr([(.606, -.055, .692), (.588, -.055, .687)], .0055, 'mbf', 6, 1))
    # le képi et le carnet, posés sur le siège de droite ; les pédales, le frein à main
    with G.at(-.02, -.36, .512, rz=.4, ry=-.02):
        n = F3(34, 20, 12); lathe(0, 0, 0, [(.092, 0), (.093, .02), (.093, .085), (.090, .092), (.086, .094)], 'mno', n, L=9); lathe(0, 0, .090, [(.088, 0), (.080, .010), (.05, .012), (0, .010)], 'mbf', n, L=9); [LOIN or lathe(0, 0, z, [(.0935, 0), (.0955, .003), (.0955, .009), (.0935, .012)], 'mdo', n, L=9) for z in (.004, .072)]; nappe([[(.088*k*math.cos(t)+(k-1)*.05, .088*k*math.sin(t), .010-(k-1)*.045) for t in np.linspace(-1.25, 1.25, 15)] for k in (.98, 1.2, 1.42)], 'mpl', vers=(0, 0, 1), L=9, double=True); LOIN or (boule(.096, 0, .046, .011, 'mdo', (.4, 1, 1), 8, 6), [lisr([(.096, 0, .05), (.096, s*.008, .066)], .0025, 'mdo', 4, 1) for s in (-1, 0, 1)])
    with G.at(.12, -.20, .512, rz=-.35): boite(-.095, .095, -.068, .068, 0, .006, 'mbf', .003); boite(-.088, .070, -.060, .060, .006, .013, 'mpa', .001); boite(.060, .090, -.030, .030, .008, .018, 'mal', .003); LOIN or MOB or [boite(.035-i*.013, .0362-i*.013, -.048, .048-(i % 3)*.016, .0131, .0135, 'mno', 0) for i in range(8)]
    LOIN or ([(lisr([(.74, y, .56), (.68, y, .47), (.655, y, .43)], .007, 'mno', 5, 2), boite(.63, .665, y-.028, y+.028, .395, .455, 'mno', .005)) for y in (.42, .31, .22)], lisr([(.16, .02, .36), (.06, .02, .46), (-.02, .02, .49)], .011, 'mno', 7, 2)); lisr([(.66, .32, .73), (.47, .32, .845)], .024, 'mno', F3(10, 7, 4), 1); LOIN or [lisr([(.52, .32, .815), (.50, .32+s*.13, .83)], .007, 'mno', 6, 1) for s in S2]
VOL = (.42, .32, .875)
def volant():   # l'origine au moyeu, l'axe vers le conducteur (-x)
    G.objet(N('bu_volant')); R = .190; a = np.linspace(0, 2*pi, F3(48, 28, 14)); tube([(0, R*math.cos(t), R*math.sin(t)) for t in a], .0125, 'mno', F3(12, 8, 5), L=9); [lisr([(.012, 0, 0), (.006, R*.55*math.cos(t), R*.55*math.sin(t)), (0, R*math.cos(t), R*math.sin(t))], (.020, .015, .011), 'mno', F3(8, 6, 4), 3) for t in (-.35, pi+.35, -pi/2)]; boite(-.020, .02, -.055, .055, -.040, .030, 'msj', .012); LOIN or (boule(-.021, 0, -.004, .013, 'mal', (.3, 1, 1), 12, 8))
def roue():   # l'axe : y ; le dehors vers -y
    G.objet(N('bu_roue'))
    with G.at(0, 0, 0, rx=pi/2):
        n = F3(40, 24, 14); lathe(0, 0, 0, [(.19, -.075), (.262, -.078), (.285, -.060), (.293, -.030), (.293, .030), (.286, .060), (.268, .076), (.215, .078), (.200, .070)], 'mgo', n, L=9, ferme=False); lathe(0, 0, 0, [(.200, .070), (.196, .076), (.186, .074), (.182, .050), (.160, .044), (.145, .060), (.105, .064), (.085, .050), (.060, .054), (.052, .070), (.030, .078), (0, .078)], 'mja', n, L=9); lathe(0, 0, 0, [(0, -.07), (.19, -.075)], 'mno', n, L=9)
        LOIN or ([boule(.168*math.cos(a), .168*math.sin(a), .046, .014, 'mno', (1, 1, .25), 8, 5) for a in np.arange(12)*pi/6], [boule(.096*math.cos(a), .096*math.sin(a), .060, .0085, 'mal', (1, 1, 1), 7, 5) for a in np.arange(3)*2*pi/3])
        LOIN or MOB or [bx(-.0045, .0045, .2915, .2955, -.052+j*.036, -.022+j*.036, 'mno', 0, L=9) if False else lisr([(.294*math.cos(a), .294*math.sin(a), -.05), (.294*math.cos(a+.05), .294*math.sin(a+.05), 0), (.294*math.cos(a), .294*math.sin(a), .05)], .0028, 'mno', 3, 1) for a in np.arange(46)*2*pi/46 for j in (0,)]
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; corps(); gyro(); vitre(); volant(); roue()
tout(False); tout(True)
_ec = ecrire
def ecrire(f, objs, extra):
    K = A_([(q['metal'], 1-q['rough']) for q in MAT.values()], float)
    for D in objs.values(): D['U'] = K[D['M']]
    _ec(f, objs, extra)
if __name__ == '__main__': finition('buggy', sols={n: None for n in G.objs if 'corps' not in n}, r_l=.04, clair=.16)

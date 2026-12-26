# L'Ecto-1 : l'ambulance Cadillac de 1959, blanche et rouge — la caisse, les quatre portières (chacune sur sa charnière), la roue, le toit et tout son attirail, les feux
#   python ecto.py <dossier> [échantillons] [leger|compte]     Repère : +x vers l'avant, z en haut, 0 au sol ; -y : le flanc droit ; longueur 6.2
import os; _I = os.path.dirname(os.path.abspath(__file__)); exec(open(_I+'/commun.py').read()); from mathutils.geometry import tessellate_polygon
for n, c, r, m in (('eb', '#f1f0ea', .22, 0), ('er', '#b8141a', .20, 0), ('ec', '#d4d8dd', .16, .9), ('en', '#141518', .55, 0), ('ev', '#0b0f14', .06, .2), ('eg', '#54585e', .5, .3), ('ej', '#1d1e22', .85, 0), ('efb', '#efe9d8', .55, 0), ('ecuir', '#5c1418', .5, 0), ('ecui2', '#7c2024', .5, 0), ('etis', '#2a2c30', .85, 0), ('eph', '#f4f6f8', .10, .1), ('eor', '#d99a12', .4, 0), ('ebl', '#2350c8', .15, 0), ('erg', '#d81a16', .15, 0), ('ejn', '#e8bf1c', .35, 0), ('evt', '#7fb05e', .4, 0), ('ehu', '#1f4a78', .7, 0), ('eno', '#08080a', .6, 0), ('eamb', '#e8861a', .2, 0)): mat(n, c, rough=r, metal=m)
S2 = (-1, 1); I_ = np.interp; A_ = np.array
_TR = open(_I+'/gens.py').read(); exec(_TR[_TR.index("TRAITS = "):_TR.index("def _brode(")])
# ------------------------------------------------------------------ les lignes de la voiture
W_ = lambda x: I_(x, (-3.10, -2.7, -1.8, 0, 1.6, 2.5, 2.85, 3.02, 3.10), (.985, .995, 1., 1., .995, .985, .965, .93, .89))
ZT = lambda x: I_(x, (-3.05, -2.2, -1.75, -1.35, -1.09, 0, 1.2, 1.5, 2.2, 2.75, 2.95, 3.06), (1.168, 1.146, 1.095, 1.025, .998, .986, .985, .992, .965, .930, .895, .845))   # la ligne de caisse, les ailerons
ZR = lambda x: I_(x, (-3.05, -2.4, -1.7, -1.09, 0, .88), (.775, .855, .925, .950, .958, .968))   # le bas du rouge
def ZB(x):
    z = float(I_(x, (-3.05, -2.3, -2.16, -2.12, -1.22, -1.18, -1.05, 1.60, 1.70, 2.9, 3.1), (.385, .355, .345, .345, .335, .235, .220, .220, .30, .50, .50)))
    if abs(x-2.21) < .50: z = max(z, .33+.315*math.sqrt(max(0, 1-((x-2.21)/.50)**2)))
    return z
def FL(x, z):   # le flanc : à quelle distance du milieu
    f = I_(z, (.20, .30, .45, .62, .76, .80, .90, .985, 1.17), (.925, .965, .992, 1., .998, .985, .965, .950, .950)); return W_(x)*(f+(.040*I_(x, (-3.05, -2.2, -1.2), (1, .8, 0))*I_(z, (.92, 1.17), (0, 1))))
def panneau(x0, x1, za, zb, m, s, nx, nz, e=0): X = np.linspace(x0, x1, nx); nappe([[(x, s*(FL(x, z)+e), z) for x in X for z in [za(x)+(zb(x)-za(x))*t]] for t in np.linspace(0, 1, nz)], m, vers=(0, s, 0), L=.3)
def plaque(P, m, f, L=9):   # un contour plein posé sur une surface f(u, v) -> point
    T = tessellate_polygon([[Vector((u, v, 0)) for u, v in P]]); V = A_([f(u, v) for u, v in P]); T = A_(T); n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]).sum(0); d = A_(f(0, 0, 1))-A_(f(0, 0)); G.add(V, [T if n@d > 0 else T[:, ::-1]], m, L=L, ang=180)
from mathutils import Vector
def fermer(P, k=6): Q = courbe([P[-1], *P, P[0], P[1]], k); k = max(1, round(k*sculpt.FIN)); return Q[k:-k]
def ovale(cx, cy, a, b, n=20, t=0): return [(cx+a*math.cos(q)*math.cos(t)-b*math.sin(q)*math.sin(t), cy+a*math.cos(q)*math.sin(t)+b*math.sin(q)*math.cos(t)) for q in np.linspace(0, 2*pi, max(8, int(n*sculpt.FIN**.5)), endpoint=False)]
def embleme(f0, r):   # le fantôme barré : à moi, dessiné en contours pleins ; r : le rayon du rond
    if LOIN: f = lambda u, v, e=0: f0(u*r, v*r, .004+e*.01)
    else: f = lambda u, v, e=0: f0(u*r, v*r, .004+e*.01)
    n = F3(44, 26, 14); A = np.linspace(0, 2*pi, n+1); V = lambda e: lambda u, v, d=0: f0(u*r, v*r, e+d*.01)
    nappe([[V(.004)(q*math.cos(a), q*math.sin(a)) for a in A] for q in (1., .79)], 'er', vers=A_(f0(0, 0, 1))-A_(f0(0, 0, 0)), L=9)
    corps = [(-.30, -.60), (-.42, -.30), (-.40, .05), (-.62, .02), (-.92, .16), (-1.10, .10), (-1.16, .24), (-1.02, .30), (-1.10, .42), (-.94, .42), (-.86, .52), (-.76, .38), (-.50, .34), (-.36, .52), (-.34, .84), (-.16, 1.10), (.10, 1.10), (.26, .86), (.28, .56), (.42, .36), (.70, .30), (.82, .44), (.94, .38), (.88, .28), (1.02, .24), (.92, .12), (.72, .06), (.46, .06), (.42, -.24), (.34, -.52), (.16, -.68), (-.10, -.70)]
    c = A_(fermer(corps, 3)); g = c.mean(0); plaque([tuple(g+(p-g)*1.0+(p-g)/np.linalg.norm(p-g)*.045) for p in c], 'eno', V(.0065)); plaque([tuple(p) for p in c], 'eph', V(.009))
    [plaque(ovale(*q), 'eno', V(.0115)) for q in ((-.15, .82, .050, .085), (.08, .82, .050, .085), (-.03, .58, .10, .055))]
    d = .10; a = -pi/4; D = A_((math.cos(a), math.sin(a))); Q = A_((-D[1], D[0])); plaque([tuple(D*x+Q*y) for x, y in ((-.86, -d), (.86, -d), (.86, d), (-.86, d))], 'er', V(.0135))
def ecrit(mot, f, h, m, r=.0045): p = h*1.02; [lisr([f(-p*len(mot)/2+p*(i+.12)+a*h*.72, (q-.5)*h, .004) for a, q in ((u, v), (u2, v2))], r, m, 4, 1) for i, c in enumerate(mot) if c != ' ' and c != '-' for u, v, u2, v2 in TRAITS[c]]; [lisr([f(-p*len(mot)/2+p*(i+.25)+a, 0, .004) for a in (0, h*.4)], r, m, 4, 1) for i, c in enumerate(mot) if c == '-']
TRAITS.setdefault('C', ((.85, .85, .42, 1), (.42, 1, 0, .5), (0, .5, .42, 0), (.42, 0, .85, .15))); TRAITS.setdefault('T', ((0, 1, .85, 1), (.42, 1, .42, 0))); TRAITS['1'] = ((.15, .75, .45, 1), (.45, 1, .45, 0), (.15, 0, .75, 0))
def plaqueimm(x, s):   # la plaque jaune
    f = lambda u, v, e=0: (x+s*(.012+e), s*u, .435+v); bx(min(x, x+s*.012), max(x, x+s*.012), -.165, .165, .350, .520, 'eor', .004, L=9); LOIN or ecrit('ECTO-1', f, .046, 'eno', .0042); tour_([(x+s*.012, -.165, .350), (x+s*.012, .165, .350), (x+s*.012, .165, .520), (x+s*.012, -.165, .520)], .008, 'ec')
def tour_(P, r, m, n=6): [lisr([P[i], P[(i+1) % len(P)]], r, m, F3(n, 5, 4), 1) for i in range(len(P))]
def rond(x, y, z, s, prof, m, seg=26):   # un tour dont l'axe est la longueur de la voiture
    with G.at(x, y, z, ry=s*pi/2): lathe(0, 0, 0, prof, m, F3(seg, 16, 9), L=9)
XP = (1.20, -.01, -1.09)   # les bords des portières
# ------------------------------------------------------------------ la caisse
def caisse():
    G.objet(N('ec_corps')); nx = F3(46, 24, 12)
    for s in S2:
        panneau(-3.03, XP[2], ZB, ZR, 'eb', s, nx, F3(9, 6, 4)); panneau(-3.03, XP[2], ZR, ZT, 'er', s, nx, F3(5, 4, 3)); X = np.r_[np.linspace(XP[0], 1.70, F3(8, 5, 3)), np.linspace(1.712, 2.708, F3(26, 16, 9)), np.linspace(2.72, 3.03, F3(8, 5, 3))]
        nappe([[(x, s*FL(x, ZB(x)+(ZT(x)-ZB(x))*t), ZB(x)+(ZT(x)-ZB(x))*t) for x in X] for t in np.linspace(0, 1, F3(11, 8, 5))], 'eb', vers=(0, s, 0), L=.3)
        # l'intérieur de l'aileron, qui redescend en creux vers le hayon ; son dos
        X = np.linspace(-3.03, XP[2], nx); U = ((0, 0), (.018, .012), (.045, -.004), (.10, -.10), (.155, -.17), (.20, -.195))
        nappe([[(x, s*(FL(x, ZT(x))-u*I_(x, (-3.03, -1.09), (1, .45))), ZT(x)+v*I_(x, (-3.03, -2.2, -1.09), (1, .85, .08))) for x in X] for u, v in U], 'er', vers=(0, 0, 1), L=.3)
        Z = np.linspace(.385, 1.168, 14); nappe([[(-3.03-.02*math.sin(pi*t), s*(.79+(FL(-3.03, z)-.79)*t) if z < .98 else s*(FL(-3.03, z)-.20*(1.168-z)/.188*(1-t)), z) for t in np.linspace(0, 1, 5)] for z in Z], 'er', vers=(-1, 0, 0), L=.3)
        for y, x0 in ((1.012, -2.25), (.885, -2.72)):   # les obus et leurs feux rouges
            with G.at(x0, s*y, .985, ry=-pi/2): q = -x0; lathe(0, 0, 0, [(.004, 0), (.020, (2.92-q)*.35), (.036, (2.92-q)*.7), (.050, 2.90-q), (.052, 2.98-q)], 'ec', F3(18, 11, 7), L=9); lathe(0, 0, 2.98-q, [(.048, 0), (.046, .06), (.034, .115), (.012, .150), (0, .152)], 'erg', F3(16, 10, 7), L=9); LOIN or lathe(0, 0, 2.985-q, [(.052, 0), (.056, .008), (.052, .018)], 'ec', F3(16, 10, 7), L=9, ferme=False)
        rond(-3.00, s*.885, .600, -1, [(.150, -.05), (.152, .03), (.140, .055), (.122, .060)], 'ec'); rond(-3.00, s*.885, .600, -1, [(.121, .045), (.075, .062)], 'erg'); rond(-3.00, s*.885, .600, -1, [(.074, .050), (.070, .078), (.035, .088), (0, .090)], 'eph'); LOIN or [lisr([(-3.06, s*.885+.076*math.cos(a), .600+.076*math.sin(a)), (-3.062, s*.885+.120*math.cos(a), .600+.120*math.sin(a))], .004, 'ec', 4, 1) for a in np.arange(4)*pi/2+pi/4]
        nappe([[(x, s*FL(x, z)*.996, z) for x in np.linspace(-3.06, -2.72, 6)] for z in (.345, .375, .43, .47)], 'ec', vers=(0, s, 0), L=9)
        lisr([(x, s*(FL(x, .235)+.004), ZB(x)+.012) for x in (-2.12, -1.6, -1.22)], .006, 'ec', 5, 3)
        LOIN or lisr([(x, s*(FL(x, z)+.001), z) for x, z in ((-2.18, .36), (-2.18, .49), (-2.14, .515), (-1.24, .515), (-1.18, .49), (-1.16, .24))], .0028, 'eg', 4, 2)
        # le passage de roue, la garde-boue intérieure
        nappe([[(2.21+.50*math.cos(a), s*y, .33+.315*math.sin(a)) for a in np.linspace(0, pi, F3(18, 12, 8))] for y in (.975, .62)], 'en', L=9, double=True); nappe([[(2.21+.5*math.cos(a), s*.62, .2+(.13+.315*math.sin(a))*t) for a in np.linspace(0, pi, 8)] for t in (0, 1)], 'en', L=9, double=True)
        bx(-2.6, 2.6, *sorted((s*.60, s*.66)), .22, .28, 'en', .01, L=9)
        # les bas de caisse et les montants
        nappe([[(x, s*y, z) for x in np.linspace(XP[2], XP[0], 6)] for y, z in ((.905, .195), (.93, .205), (.925, .245), (.84, .250))], 'eb', vers=(0, s, .5), L=.3)
        for x in (XP[1],): nappe([[(x+d, s*(FL(x, z)-.045 if z < .99 else I_(z, (.99, 1.50), (.905, .795))-.02), z) for d in (-.035, .035)] for z in np.linspace(.24, 1.50, 9)], 'eb', vers=(0, s, 0), L=.3)
        for x in (XP[0], XP[2]): k = 1 if x > 0 else -1; nappe([[(x+k*.002, s*y, z) for y in (FL(x, z), .80)] for z in np.linspace(ZB(x), .985, 7)], 'eb', vers=(-k, 0, 0), L=.3)
    # le capot, l'auvent : bombé au milieu, deux nervures, le nez qui plonge
    Y = np.linspace(-1, 1, F3(29, 17, 11)); H = lambda x, y: ZT(x)+(1-abs(y)**2.2)*.035*I_(x, (1.1, 1.6, 2.6, 3.05), (.0, .5, 1, .4))-.030*math.exp(-((abs(y)-.76)/.07)**2)*I_(x, (1.3, 1.7), (0, 1))
    XH = np.linspace(1.02, 3.03, F3(26, 15, 8)); nappe([[(x, y*FL(x, ZT(x)), H(x, y)) for y in Y] for x in XH], 'eb', vers=(0, 0, 1), L=.3)
    nappe([[(3.03+dx-.10*abs(y)**4*(dx > 0 or 1)*.35, y*FL(3.03, .85), H(3.03, y)+dz) for y in Y] for dx, dz in ((0, 0), (.035, -.012), (.055, -.045), (.050, -.085))], 'eb', vers=(1, 0, .3), L=.3)
    LOIN or [lisr([(x, s*.76*FL(x, ZT(x)), H(x, .76)+.004) for x in (1.5, 2.2, 3.02)], .005, 'ec', 5, 3) for s in S2]; lisr([(3.088, -.16, .842), (3.092, 0, .815), (3.088, .16, .842)], .009, 'ec', 6, 4); boule(3.09, 0, .848, .03, 'erg', (.3, 1.3, .8), 10, 6)
    # la calandre : deux étages de petits carrés chromés
    nappe([[(3.00, y, z) for y in (-.95, .95)] for z in (.46, .80)], 'eno', vers=(1, 0, 0), L=9)
    for z0, z1, w in ((.605, .775, .60), (.485, .570, .72)):
        n = F3(30, 18, 10); [bx(3.010, 3.050, y-.0035, y+.0035, z0, z1, 'ec', .001, L=9) for y in np.linspace(-w, w, n)]; [bx(3.012, 3.056, -w, w, z-.0035, z+.0035, 'ec', .001, L=9) for z in np.linspace(z0, z1, F3(6, 4, 3) if z0 > .6 else 4 if not LOIN else 2)]
        LOIN or MOB or [boule(3.056, y, z, .0085, 'ec', (1, 1, 1), 5, 3) for y in np.linspace(-w, w, n)[1:-1:2] for z in np.linspace(z0, z1, 6 if z0 > .6 else 4)[1:-1]]
    nappe([[(3.045+d, y, z) for y in np.linspace(-.95, .95, 13)] for z, d in ((.570, 0), (.578, .030), (.598, .034), (.606, 0))], 'ec', vers=(1, 0, 0), L=9)
    for s in S2:
        y0 = s*.78; pts = fermer([(y0-.165, .700), (y0-.12, .795), (y0, .800), (y0+.12, .795), (y0+.165, .700), (y0+.12, .608), (y0, .603), (y0-.12, .608)], 4); nappe([[(x, y0+(y-y0)*k, .70+(z-.70)*k) for y, z in pts] for x, k in ((3.00, 1), (3.062, 1), (3.070, .97), (3.045, .90), (3.03, .5))], 'ec', ferme=True, L=9, vers=(1, 0, 0))
        for d in (-.078, .078):   # les phares doubles, les antibrouillards
            rond(3.035, y0+d, .700, 1, [(.074, -.01), (.077, .030), (.070, .038), (.064, .030)], 'ec'); rond(3.035, y0+d, .700, 1, [(.063, .018), (.052, .036), (.028, .046), (0, .049)], 'eph')
        for d in (-.082, .082): rond(2.98, s*.80+d, .425, 1, [(.080, -.10), (.086, .06), (.078, .115), (.064, .120)], 'ec'); rond(2.98, s*.80+d, .425, 1, [(.063, .095), (.040, .114), (0, .118)], 'eph')
    nappe([[(I_(abs(y), (0, .7, .97), (3.10, 3.075, 2.99))+d, y, z) for y in np.linspace(-.97, .97, F3(25, 15, 9))] for z, d in ((.335, -.05), (.345, 0), (.385, .025), (.44, .020), (.475, -.02), (.480, -.08))], 'ec', vers=(1, 0, 0), L=9)
    for s in S2: nappe([[(x, s*(FL(x, .5)*.985+d), z) for x in (2.68, 2.85, 3.0)] for z, d in ((.335, -.02), (.36, .012), (.44, .012), (.478, -.02))], 'ec', vers=(0, s, 0), L=9)
    plaqueimm(3.128, 1); nappe([[(2.72, y, z) for y in (-.9, .9)] for z in (.2, .5)], 'en', vers=(1, 0, 0), L=9)
    # l'arrière : le hayon blanc, sa vitre, ses ouïes, le pare-chocs
    XA = lambda z: I_(z, (.40, .75, 1.0, 1.17, 1.51, 1.56), (-2.965, -2.945, -2.86, -2.735, -2.500, -2.46)); YA = lambda z: I_(z, (.4, 1.0, 1.52), (.80, .80, .745))
    nappe([[(XA(z)-.05*(1-(y)**2), y*YA(z), z) for y in np.linspace(-1, 1, F3(17, 11, 7))] for z in np.r_[np.linspace(.40, 1.0, 6), np.linspace(1.06, 1.55, 6)]], 'eb', vers=(-1, 0, 0), L=.3)
    AR = lambda e: lambda u, v, d=0: (XA(v)-.05*(1-(u/YA(v))**2)-e-d*.1, u, v)
    vit = lambda k, m, e: nappe([[AR(e)(u*I_(z, (1.06, 1.46), (.50, .455))*k, 1.26+(z-1.26)*k) for u in np.linspace(-1, 1, F3(11, 7, 5))] for z in np.linspace(1.065, 1.455, 5)], m, vers=(-1, 0, 0), L=9); vit(1.07, 'ec', .004); vit(1, 'ev', .010)
    if not LOIN:
        [lisr([AR(.002)(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t) for t in np.linspace(0, 1, 9)], .003, 'eg', 4, 1) for a, b in (((-.60, .50), (-.60, 1.0)), ((-.60, 1.0), (-.55, 1.50)), ((-.55, 1.50), (.55, 1.50)), ((.55, 1.50), (.60, 1.0)), ((.60, 1.0), (.60, .50)), ((.60, .50), (-.60, .50)))]; [bx(*sorted((AR(.004)(.36, z)[0], AR(.016)(.36, z)[0])), -.42, -.30, z, z+.012, 'eb', .003, L=9) for z in np.linspace(.60, .90, 11)]; lisr([AR(.03)(u, .955) for u in (.36, .44, .52)], .010, 'ec', 6, 3); lisr([AR(.03)(.50, z) for z in (.955, .93)], .012, 'ec', 6, 1)
        with G.at(-2.965, .70, .70, ry=-pi/2): lathe(0, 0, 0, [(.036, 0), (.036, .010), (.022, .020), (0, .022)], 'ec', 16, L=9)
    embleme(lambda u, v, e=0: AR(e)(-(u-.02), .755+v), .165); embleme(lambda u, v, e=0: (I_(.68, (0, 1), (0, 0))+3.0, 0, 0), .001) if False else 0
    nappe([[(I_(abs(y), (0, .8), (-3.07, -3.03))+d, y, z) for y in np.linspace(-.84, .84, 11)] for z, d in ((.31, .05), (.33, -.01), (.40, -.03), (.465, -.01), (.475, .06))], 'ec', vers=(-1, 0, 0), L=9); plaqueimm(-3.10, -1); nappe([[(-2.98, y, z) for y in (-.95, .95)] for z in (.22, .40)], 'en', vers=(-1, 0, 0), L=9)
    # le pare-brise panoramique, ses montants
    PB = lambda t, a: ((1-t)*(1.52-.50*abs(a)**2.6)+t*(.98-.27*abs(a)**2.6), a*((1-t)*.915+t*.765), (1-t)*(1.005-.015*abs(a))+t*1.512)
    nappe([[PB(t, a) for a in np.linspace(-1, 1, F3(27, 15, 9))] for t in np.linspace(0, 1, 6)], 'ev', vers=(1, 0, .4), L=9); lisr([PB(0, a) for a in np.linspace(-1, 1, 9)], .012, 'ec', 6, 3); lisr([PB(1, a) for a in np.linspace(-1, 1, 9)], .012, 'ec', 6, 3)
    for s in S2: lisr([PB(t, s) for t in (0, .5, 1)], .017, 'ec', 7, 3); LOIN or lisr([PB(.02, s*.35), PB(.30, s*.10), PB(.55, s*.02+.12)], .006, 'en', 5, 3)
    # le toit : une coque, la gouttière chromée
    TX = np.linspace(-2.50, .99, F3(25, 15, 8)); TY = np.linspace(-1, 1, F3(19, 11, 7)); LT = lambda x: I_(x, (-2.5, -2.2, -1.2, .5, .99), (.755, .795, .815, .800, .765)); nappe([[(x, y*LT(x), 1.505+.105*(1-abs(y)**3.2)**.7*(1-abs((x+.75)/1.76)**7)**.8) for y in TY] for x in TX], 'eb', vers=(0, 0, 1), L=.3)
    for s in S2: lisr([(x, s*(LT(x)+.012), 1.500) for x in (.99, .5, -1.2, -2.2, -2.5)], .013, 'ec', 6, 4)
    lisr([(-2.5, y, 1.500) for y in (-.755, 0, .755)], .013, 'eb', 6, 2)
    # les vitres arrière du flanc, l'encadrement
    YG = lambda z, x=0: I_(z, (.99, 1.50), (.905, I_(x, (-2.5, -2.2, -1.2), (.755, .795, .812))))
    for s in S2:
        q = lambda x, z, e=0: (x, s*(YG(z, x)+e), z); bas = lambda x: I_(x, (-2.7, -1.1), (1.02, 1.0))
        nappe([[q(x, bas(x)+(1.495-bas(x))*t) for x in np.linspace(XP[2], -2.50-.0, 9)] for t in np.linspace(0, 1, 4)], 'ev', vers=(0, s, 0), L=9); nappe([[(I_(t, (0, 1), (-2.50, I_(z, (1.0, 1.5), (-2.86, -2.50)))), s*I_(t, (0, 1), (YG(z, -2.5), YA(z))), z) for t in np.linspace(0, 1, 4)] for z in np.linspace(1.0, 1.495, 5)], 'ev', vers=(-.5, s, 0), L=9)
        for xb, xh in ((XP[2]-.02, XP[2]-.02), (-2.18, -2.13), (-2.50, -2.48)): lisr([q(xb, 1.0, .004), q((xb+xh)/2, 1.25, .004), q(xh, 1.497, .004)], .018, 'ec', 6, 2)
        lisr([q(XP[2], 1.01, .010), q(-1.8, 1.02, .010), q(-2.5, 1.03, .008)], .010, 'ec', 5, 3); nappe([[(XA(z)-.005, s*(YA(z)+d), z) for d in (-.03, .015)] for z in np.linspace(1.0, 1.5, 5)], 'eb', vers=(-1, s, 0), L=9)
    # dedans : le plancher, les sièges de cuir, la planche de bord, le volant
    nappe([[(x, y, .255) for y in (-.88, .88)] for x in (-1.12, 1.45)], 'etis', vers=(0, 0, 1), L=.4); nappe([[(x, y, 1.49) for y in (-.76, .76)] for x in (-1.12, .95)], 'efb', vers=(0, 0, -1), L=.4); nappe([[(-1.10, y, z) for y in (-.88, .88)] for z in (.25, 1.5)], 'etis', vers=(1, 0, 0), L=.4)
    for x in (.18, -.93):
        nappe([[(x+a, y, z) for y in np.linspace(-.80, .80, F3(15, 9, 5))] for a, z in ((.60, .30), (.62, .50), (.56, .575), (.30, .57), (.12, .54), (.06, .60), (.02, .90), (-.03, .985), (-.10, .97), (-.12, .30))], 'ecuir', vers=(0, 0, 1), L=.4)
        LOIN or [lisr([(x+a, y, z+.004) for a, z in ((.60, .52), (.52, .580), (.30, .574), (.13, .546), (.075, .60), (.03, .90))], .008, 'ecui2', 5, 2) for y in np.linspace(-.7, .7, F_(9, 5))]
    nappe([[(x, y, z) for y in np.linspace(-.88, .88, 9)] for x, z in ((1.08, .62), (1.02, .70), (1.03, .90), (1.10, .945), (1.30, .950))], 'ecuir', vers=(-1, 0, .4), L=.4)
    with G.at(.88, .40, .84, ry=-1.05):
        a = np.linspace(0, 2*pi, F3(28, 16, 10)); tube([(.20*math.cos(q), .20*math.sin(q), 0) for q in a], .012, 'en', F3(7, 5, 4), L=9); [lisr([(0, 0, -.02), (.19*math.cos(q), .19*math.sin(q), 0)], .009, 'ec', 5, 1) for q in (0, 2.4, 3.9)]; lisr([(0, 0, 0), (0, 0, -.32)], .025, 'en', 6, 1)
    # l'échelle (à droite), les gros tuyaux bleus (à gauche), l'antenne, la canne chromée
    for x in (-1.46, -1.18): lisr([(x, -.80, 1.60), (x, -.885, 1.50), (x, -.965, 1.02), (x, -1.03, .58)], .013, 'en', F3(7, 5, 4), 3)
    [lisr([(-1.46, y, z), (-1.18, y, z)], .010, 'en', 5, 1) for y, z in ((-.895, 1.45), (-.925, 1.30), (-.955, 1.13), (-.985, .95), (-1.012, .77), (-1.03, .58))]
    for x in (-1.42, -1.30):
        P = courbe([(x, .52, 1.70), (x, .74, 1.68), (x, .875, 1.52), (x+.02, .955, 1.10), (x+.03, 1.035, .78), (x+.03, 1.040, .62)], F3(12, 7, 3)); k = np.arange(len(P)); tube(P, .044+.004*(k % 2), 'ehu', F3(12, 8, 5), L=9); boule(*P[-1], .048, 'eno', (1, 1, .7), 10, 6)
    lisr([(-1.32, .97, 1.08), (-1.45, .97, 1.08)], .016, 'eph', 6, 1); lisr([(-1.92, 1.02, .70), (-1.80, .93, 1.25), (-1.60, .86, 1.95)], [.006, .004, .002], 'ec', 5, 3); boule(-1.92, 1.03, .69, .024, 'en', (1, 1, 1), 8, 6)
    # les rétroviseurs, l'ange du capot
    for s in S2: lisr([(1.03, s*.93, 1.0), (1.06, s*.985, 1.08)], .009, 'ec', 6, 2); boule(1.06, s*.99, 1.115, .062, 'ec', (.45, 1, .8), 12, 7)
# ------------------------------------------------------------------ une portière : k 0 devant, 1 derrière ; s : le côté ; l'origine sur sa charnière (devant, en bas)
def porte(k, s):
    G.objet(N('ec_porte'+('d' if s < 0 else 'g')+str(k))); x1, x0 = XP[k]-.006, XP[k+1]+.006; yh = .955; YG = lambda z: I_(z, (.99, 1.50), (.905, .805)); zb = lambda x: .222; n = F3(12, 7, 4)
    with G.at(-XP[k], -s*yh, 0):
        xr = .88 if k == 0 else x1; panneau(x0, x1, zb, ZR, 'eb', s, n, F3(9, 6, 4)); panneau(x0, xr, ZR, ZT, 'er', s, n, 3)
        if k == 0: panneau(xr, x1, ZR, ZT, 'eb', s, 4, 3)
        lisr([(x, s*(FL(x, .985)+.002), .990) for x in (x0, (x0+x1)/2, x1)], .009, 'ec', 6, 2)
        nappe([[(x, s*(.885 if z < .95 else .905), z) for x in np.linspace(x0, x1, 5)] for z in (.225, .5, .75, .99)], 'ecuir', vers=(0, -s, 0), L=.4); nappe([[(x, s*y, .990) for x in (x0, x1)] for y in (.885, FL(0, .985))], 'ec', vers=(0, 0, 1), L=9); LOIN or [lisr([(x0+.12, s*.875, z), (x1-.15, s*.875, z)], .010, m, 6, 1) for z, m in ((.62, 'ec'), (.80, 'ecui2'))]
        for x, d in ((x0, -1), (x1, 1)): nappe([[(x, s*y, z) for y in (.885, FL(x, z))] for z in np.linspace(.225, .985, 6)], 'eb', vers=(d, 0, 0), L=.4)
        nappe([[(x, s*y, .224) for x in (x0, x1)] for y in (.885, FL(0, .224))], 'eb', vers=(0, 0, -1), L=9)
        xa, xb, xh = x0+.045, (.86 if k == 0 else x1-.045), (.70 if k == 0 else x1-.045); q = lambda x, z, e=0: (x, s*(YG(z)+e), z); nappe([[q(xa+(I_(z, (.99, 1.49), (xb, xh))-xa)*t, z) for t in np.linspace(0, 1, 5)] for z in np.linspace(.99, 1.485, 4)], 'ev', L=9, double=False, vers=(0, s, 0)); nappe([[q(xa+(I_(z, (.99, 1.49), (xb, xh))-xa)*t, z, -.012) for t in (0, 1)] for z in (.99, 1.485)], 'ev', L=9, vers=(0, -s, 0))
        lisr([q(xa-.02, .995), q(xa-.02, 1.25), q(xa-.02, 1.488)], .021, 'ec', F3(7, 5, 4), 2); lisr([q(xb+.015, .995), q((xb+xh)/2+.015, 1.25), q(xh+.012, 1.488)], .021, 'ec', F3(7, 5, 4), 2); lisr([q(xa-.02, 1.488), q(xh+.012, 1.488)], .016, 'ec', F3(7, 5, 4), 1)
        if k == 0 and not LOIN: lisr([q(.60, .995, .003), q(.585, 1.486, .003)], .007, 'ec', 5, 1)
        # la poignée, sa serrure
        lisr([(x0+.09+a, s*(FL(x0, .87)+e), .87) for a, e in ((0, .004), (.012, .024), (.10, .026), (.13, .006))], .009, 'ec', F3(7, 5, 4), 3)
        with G.at(x0+.10, s*FL(x0, .82), .815, rx=-s*pi/2): lathe(0, 0, 0, [(.015, 0), (.014, .006), (0, .008)], 'ec', F3(12, 8, 6), L=9)
        if k == 0: embleme(lambda u, v, e=0: (.60-s*u*-1 if False else .60+(u if s < 0 else -u), s*(FL(.6, .61+v)+e), .61+v), .205)
def roue():   # l'axe : y ; le dehors vers -y
    G.objet(N('ec_roue'))
    with G.at(0, 0, 0, rx=pi/2):
        n = F3(40, 24, 14); lathe(0, 0, 0, [(.21, -.10), (.300, -.105), (.332, -.085), (.342, -.05), (.342, .05), (.334, .080), (.318, .100), (.284, .108)], 'ej', n, L=9, ferme=False); lathe(0, 0, 0, [(.284, .108), (.272, .1095), (.236, .106), (.222, .098)], 'efb', n, L=9, ferme=False); lathe(0, 0, 0, [(.222, .098), (.200, .085), (.196, .070), (.186, .074), (.165, .092), (.110, .094), (.092, .084), (.082, .098), (.060, .122), (.030, .134), (0, .136)], 'ec', n, L=9); lathe(0, 0, 0, [(0, -.09), (.21, -.10)], 'en', n, L=9)
        LOIN or [bx(.112+0*a, .170, -.0035, .0035, .090, .099, 'eg', .001, L=9) if False else lisr([(.112*math.cos(a), .112*math.sin(a), .096), (.166*math.cos(a), .166*math.sin(a), .095)], .0045, 'eg', 4, 1) for a in np.arange(F_(28, 14))*2*pi/F_(28, 14)]
def toit():   # la galerie et tout son fourbi
    G.objet(N('ec_toit')); Z = 1.615; R = np.random.default_rng(5); B = lambda *a, b=.012: bx(*a, b if not LOIN else 0, L=.4); n = F3(20, 12, 8)
    def cyl(x0, x1, y, z, r, m, bout=.55):
        with G.at(x0, y, z, ry=pi/2): l = x1-x0; lathe(0, 0, 0, [(0, -r*bout*.5), (r*.6, -r*bout*.4), (r*.95, 0), (r, r*.2), (r, l-r*.2), (r*.95, l), (r*.6, l+r*bout*.4), (0, l+r*bout*.5)], m, n, L=.4)
    for y in (-.62, .62): lisr([(-2.05, y, Z+.09), (.55, y, Z+.09)], .017, 'ec', F3(8, 6, 4), 1); [lisr([(x, y, Z-.05), (x, y, Z+.09)], .014, 'ec', F3(6, 5, 4), 1) for x in (-2.0, -1.2, -.35, .5)]
    [lisr([(x, -.62, Z+.09), (x, .62, Z+.09)], .013, 'ec', F3(6, 5, 4), 1) for x in np.linspace(-2.05, .55, F3(9, 7, 4))]; z = Z+.105
    B(-.10, .42, -.52, -.06, z, z+.24, 'eph'); B(-.08, .40, -.50, -.08, z+.24, z+.262, 'eg'); B(-.72, -.24, -.30, .16, z, z+.30, 'eph'); B(-1.25, -.86, -.52, -.16, z, z+.19, 'eg'); B(-1.30, -.95, .12, .46, z, z+.22, 'eph'); B(.10, .40, .06, .50, z, z+.17, 'eg')
    if not LOIN:
        for i in range(6): bx(-.05+i*.075, -.01+i*.075, -.525, -.518, z+.05, z+.19, 'en', .002, L=9)
        for i in range(5): bx(-.725, -.718, -.24+i*.075, -.20+i*.075, z+.06, z+.25, 'eg', .002, L=9)
        for x, y, zz, m in ((.20, -.527, z+.215, 'erg'), (.26, -.527, z+.215, 'ejn'), (-.48, -.303, z+.24, 'erg'), (-.40, -.303, z+.24, 'evt'), (-1.10, .463, z+.16, 'erg')): boule(x, y, zz, .013, m, (1, .6, 1), 7, 5)
        for a, b in (((.0, -.06, z+.20), (-.24, .05, z+.22)), ((-.72, -.1, z+.12), (-.86, -.3, z+.12)), ((-.72, .1, z+.2), (-.95, .3, z+.15)), ((.1, .3, z+.1), (-.24, .12, z+.08))): m = (A_(a)+A_(b))/2-(0, 0, .09); [lisr([A_(a)+(0, d, 0), m+(0, d*2, d), A_(b)+(0, d, 0)], .011, c, 6, 5) for d, c in ((-.03, 'en'), (.0, 'erg'), (.03, 'ejn'))]
    for y in (.30, .47): cyl(-.80, -.12, y, z+.115, .085, 'ejn'); [LOIN or tube([(x, y+.088*math.cos(a), z+.115+.088*math.sin(a)) for a in np.linspace(0, 2*pi, 17)], .006, 'eg', 5, L=9) for x in (-.66, -.28)]; boule(-.05, y, z+.115, .025, 'ec', (1.4, 1, 1), 8, 5)
    cyl(-2.0, -1.30, -.38, z+.12, .115, 'evt'); [LOIN or tube([(x, -.38+.118*math.cos(a), z+.12+.118*math.sin(a)) for a in np.linspace(0, 2*pi, 17)], .008, 'ec', 5, L=9) for x in (-1.85, -1.45)]
    cyl(-1.95, -1.42, .28, z+.09, .075, 'erg'); lisr([(-.55, -.08, z+.36), (.25, -.08, z+.40)], .034, 'erg', F3(12, 8, 6), 1); lisr([(.25, -.08, z+.40), (.34, -.08, z+.405)], .042, 'ec', F3(12, 8, 6), 1); lisr([(-.45, -.08, z+.28), (-.45, -.08, z+.36)], .018, 'eg', 6, 1)   # le long tube rouge
    # le radar : une parabole sur son mât ; la sirène en cloche ; la balise
    lisr([(-1.62, 0, z), (-1.62, 0, z+.34)], .018, 'ec', 7, 1)
    with G.at(-1.62, 0, z+.42, ry=.9): lathe(0, 0, 0, [(0, -.02), (.06, -.012), (.13, .025), (.18, .075), (.186, .078), (.176, .076), (.12, .034), (.05, .002), (0, -.004)], 'eph', F3(26, 16, 10), L=9); lisr([(0, 0, 0), (0, 0, .13)], .007, 'ec', 5, 1); boule(0, 0, .135, .017, 'erg', (1, 1, 1), 8, 5)
    with G.at(.60, .40, z+.08, ry=pi/2): lathe(0, 0, 0, [(0, -.16), (.05, -.15), (.062, -.05), (.052, 0), (.070, .06), (.115, .13), (.120, .135), (.108, .125), (.05, .05), (0, .04)], 'ec', F3(24, 14, 9), L=9)
    B(.44, .80, -.72, .72, 1.585, 1.625, 'ec', b=.008)   # le socle de la rampe
    for s in S2: B(-2.36, -2.16, s*.56-.10, s*.56+.10, 1.55, 1.60, 'ec', b=.008)
def feux():   # à part, pour qu'ils clignotent : la rampe bleue de l'avant, les deux bleus de l'arrière ; les rouges
    def tete(x, y, z, r, h, m): lathe(x, y, z, [(r, 0), (r*1.02, h*.25), (r*.94, h*.62), (r*.62, h*.92), (0, h)], m, F3(18, 12, 8), L=9)
    G.objet(N('ec_bleu')); [bx(.50, .74, *sorted((s*.22, s*.70)), 1.625, 1.765, 'ebl', .03 if not LOIN else 0, L=9) for s in S2]; [tete(-2.26, s*.56, 1.60, .085, .17, 'ebl') for s in S2]
    G.objet(N('ec_rouge')); tete(.62, 0, 1.625, .10, .19, 'erg'); lathe(-1.10, -.02, 1.72, [(.055, 0), (.055, .13), (.03, .16), (0, .165)], 'erg', F3(14, 10, 7), L=9)
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; caisse(); [porte(k, s) for s in S2 for k in (0, 1)]; roue(); toit(); feux()
tout(False); tout(True)
# la matière voyage dans les « uv » (rien n'a de texture ici) : u = métal, v = poli — le jeu en fait des chromes et une laque qui reflètent (ectos.js)
_ec = ecrire
def ecrire(f, objs, extra):
    K = A_([(q['metal'], 1-q['rough']) for q in MAT.values()], float)
    for D in objs.values(): D['U'] = K[D['M']]
    _ec(f, objs, extra)
if __name__ == '__main__': finition('ecto', sols={n: None for n in G.objs if 'corps' not in n}, r_l=.05, clair=.16)

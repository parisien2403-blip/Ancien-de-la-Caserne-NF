# Les voitures du Paris de 1990 : chaque modèle a ses cotes ; la tôle (blanche, teintée par le jeu), le reste (« …o »), les vitres, la roue à part
#   python autos.py <dossier> [échantillons] [leger|compte|vue]     Repère : +x vers l'avant, +y à gauche, z en haut, 0 au sol
import os; _I = os.path.dirname(os.path.abspath(__file__)); _E = open(_I+'/ecto.py').read(); exec(_E[:_E.index("# ------------------------------------------------------------------ les lignes")])
exec(_E[_E.index("from mathutils import Vector"):_E.index("def embleme(")]); exec(_E[_E.index("def ecrit("):_E.index("def plaqueimm(")]); exec(_E[_E.index("def tour_("):_E.index("XP = ")])
from types import SimpleNamespace as NS
_B = dict(a=(0, 1, .8, 1), b=(.8, 1, .8, .5), c=(.8, .5, .8, 0), d=(0, 0, .8, 0), e=(0, .5, 0, 0), f=(0, 1, 0, .5), g=(0, .5, .8, .5))   # les chiffres et les lettres des plaques
for k_, v_ in {'0': 'abcdef', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abfgcd', 'L': 'fed', 'P': 'abefg', 'S': 'afgcd', 'E': 'afged', 'I': '', 'U': 'bcdef', 'O': 'abcdef', 'F': 'afeg', 'G': 'afedc', 'D': 'abcdef', 'R': 'abefg', 'H': 'fbecg'}.items(): TRAITS.setdefault(k_, tuple(_B[q] for q in v_)+({'I': ((.4, 0, .4, 1),), 'R': ((.35, .5, .8, 0),)}.get(k_, ())))
TRAITS['Z'] = ((0, 1, .8, 1), (.8, 1, 0, 0), (0, 0, .8, 0)); TRAITS['B'] = TRAITS['8']; TRAITS['K'] = ((0, 0, 0, 1), (0, .45, .8, 1), (.25, .6, .8, 0)); TRAITS['X'] = ((0, 0, .8, 1), (0, 1, .8, 0)); TRAITS['A'] = ((0, 0, .4, 1), (.4, 1, .8, 0), (.16, .38, .64, .38)); TRAITS['N'] = ((0, 0, 0, 1), (0, 1, .8, 0), (.8, 0, .8, 1))
for n, c, r, m in (('car', '#ffffff', .28, 0), ('apl', '#2e3034', .6, 0), ('agr', '#6a6e73', .55, 0), ('ano', '#121316', .7, 0), ('ajt', '#0c0d0f', .8, 0), ('ach', '#dfe3e7', .15, .95), ('aal', '#b4b8bc', .4, .6), ('avi', '#10181c', .05, .1), ('apn', '#1b1b1d', .9, 0), ('aph', '#f3f5f3', .12, .1), ('apb', '#fbfaf2', .4, 0), ('aor', '#e87a14', .3, 0), ('afr', '#b4141a', .25, 0), ('ajn', '#f0b414', .5, 0), ('asi', '#5a5f68', .9, 0), ('asb', '#7a6a58', .9, 0), ('ata', '#26272a', .7, 0), ('ato', '#cfcabf', .9, 0), ('ata2', '#f4f1e6', .4, 0), ('abd', '#1a2f6a', .4, 0), ('neo', '#ffffff', .4, 0), ('acp', '#1a1a1e', .95, 0), ('arg', '#a01418', .85, 0)): mat(n, c, .25, r, m)
_addA = G.add; A = None
def _tri(V, F, m, *a, **k): s = G; s.cur = N('m_'+A.nom+'n') if m == 'neo' else N(('verre_' if m == 'avi' else 'm_')+A.nom+('' if m in ('car', 'avi') else 'o' if not getattr(A, 'plus', 0) else 'x')) if not getattr(A, 'roue', 0) else N('m_'+A.nom+(A.roue if isinstance(A.roue, str) else 'r')); s.objs.setdefault(s.cur, []); _addA(V, F, m, *a, **k)
G.add = _tri
def ip(P, d=.05):   # une ligne adoucie
    X, Y = zip(*sorted(P)); return lambda x: sum(float(I_(x+k*d, X, Y)) for k in (-1, -.5, 0, .5, 1))/5
LS = lambda a, b, n: np.linspace(a, b, max(2, n)); M_ = lambda a, b, t: a+(b-a)*t
def B(x0, x1, y0, y1, z0, z1, m, b=.006): bx(*sorted((x0, x1)), *sorted((y0, y1)), z0, z1, m, 0 if LOIN or MOB else b, L=.4)
def trait(P, r=.0030, m='ajt', k=3): LOIN or lisr(P, r, m, 4, k)
def boucle(P, r, m, n=6): LOIN and r < .012 or lisr([*P, P[0]], r, m, F3(n, 4, 3), 1)
def auto(nom, q):
    global A; A = a = NS(nom=nom, **q); W, ZT, ZRc, Yr, SEC = ip(a.W, .04), ip(a.ZT, .03), ip(a.ZR, .05), ip(a.YR, .05), ip(a.SEC, .012); ES = ((a.AV, a.R), (a.AR, a.R)); RA = a.RA; dc = getattr(a, 'decap', 0)   # dc : la décapotable
    def FL(x, z):
        f = 0
        for c, r in ES: d = math.hypot(x-c, (z-r))-RA; f += a.aile*math.exp(-(max(0, d)/.055)**2) if z > r-.12 else 0
        return W(x)-SEC(z)+f
    def ZB(x):
        z = a.bas(x)
        for c, r in ES:
            if abs(x-c) < RA: z = max(z, r+RA*math.sqrt(max(0, 1-((x-c)/RA)**2)))
        return z
    co = lambda v, p: 1-math.sqrt(max(0, 1-min(1, abs(v))**p)); NX = lambda v: a.XF-a.bn*v*v-a.dn*co(v, a.pn); RX = lambda v: a.XR+a.br*v*v+a.dr*co(v, a.pr); xf, xr = NX(1), RX(1)
    def XS(p, q_, n):
        X = [*LS(p, q_, n)]
        for c, r in ES: X += [c+RA*math.cos(t) for t in LS(0, pi, F3(24, 14, 8))]+[c-RA-.004, c+RA+.004, c-RA-.05, c+RA+.05]
        X = np.unique(np.round([x for x in X if p <= x <= q_], 4)); return X[np.r_[True, np.diff(X) > .002]]
    H = lambda x, v: ZT(x)+a.bombe*(1-abs(v)**2.6)*float(I_(x, (xr, a.XR+.3, a.XF-.5, xf), (.2, 1, 1, .15)))+a.nerv(x, v)
    Yb = lambda x: FL(x, ZT(x))-.018
    ZR = lambda x, v: ZRc(x)-a.toit*abs(v)**3
    fl = lambda t: .012*math.sin(pi*t)
    GL = lambda x, t, e=0: (x, M_(Yb(x), Yr(x), t)+fl(t)+e, M_(ZT(x)+.012, ZR(x, 1), t)+e*.4)
    xA = lambda t: M_(a.w0-a.dw0, a.w1-a.dw1, t); xC = lambda t: M_(a.l0+a.dl0, a.l1+a.dl1, t)
    def PB(t, v, e=0): x0, x1 = a.w0-a.dw0*abs(v)**2.4, a.w1-a.dw1*abs(v)**2.4; return (M_(x0, x1, t)+e*.7+a.gp*math.sin(pi*t)*(1-v*v), v*M_(Yb(a.w0-a.dw0), Yr(a.w1-a.dw1), t)+v*fl(t), M_(H(x0, v*.97) if abs(v) < 1 else ZT(x0)+.012, ZR(x1, v), t)+e*.7)
    def PL(t, v, e=0): x0, x1 = a.l0+a.dl0*abs(v)**2.4, a.l1+a.dl1*abs(v)**2.4; return (M_(x0, x1, t)-e*.8-a.gp*.6*math.sin(pi*t)*(1-v*v), v*M_(Yb(a.l0+a.dl0), Yr(a.l1+a.dl1), t)+v*fl(t), M_(H(x0, v*.97) if abs(v) < 1 else ZT(x0)+.012, ZR(x1, v), t)+e*.6)
    a.__dict__.update(FL=FL, NX=NX, RX=RX, H=H, GL=GL, PB=PB, PL=PL, xf=xf, xr=xr, fZT=ZT, fYb=Yb, fZR=ZR, fYr=Yr)
    _v = F3((0, .12, .25, .38, .5, .62, .72, .80, .86, .905, .94, .965, .984, .996, 1), (0, .2, .42, .62, .78, .88, .95, .985, 1), (0, .4, .75, .93, 1)); V = np.array([-q for q in _v[:0:-1]]+[*_v]); a.V = V; T5 = LS(0, 1, F3(6, 4, 3))
    # --- les flancs, l'épaule, les passages de roue, le bas de caisse
    for s in S2:
        X = XS(xr, xf, F3(46, 26, 12)); nappe([[(x, s*FL(x, ZB(x)+(ZT(x)-ZB(x))*t), ZB(x)+(ZT(x)-ZB(x))*t) for x in X] for t in LS(0, 1, F3(15, 9, 5))], 'car', vers=(0, s, 0), L=.3)
        X = LS(a.l0+a.dl0, a.w0-a.dw0, F3(26, 14, 7)); nappe([[(x, s*M_(FL(x, ZT(x)), Yb(x), t), ZT(x)+.012*math.sin(t*pi/2)) for x in X] for t in (0, .35, .7, 1)], 'car', vers=(0, 0, 1), L=.3)
        for c, r in ES:
            if c in a.libre: continue
            t0 = math.asin(max(-1, min(1, (a.bas(c)-r)/RA))); TT = LS(t0, pi-t0, F3(28, 16, 9)); P = lambda t, k=1, y=None: (c+RA*k*math.cos(t), s*(y if y else FL(c+RA*math.cos(t), r+RA*math.sin(t))), r+RA*k*math.sin(t))
            nappe([[P(t) for t in TT], [P(t, .955, FL(c, r+RA)-.004) for t in TT], [P(t, .955, a.voie-.16) for t in TT]], 'ajt', L=9, double=True); nappe([[P(t, k, a.voie-.16) for t in TT] for k in (.955, .02)], 'ajt', L=9, double=True)
            if a.arche: nappe([[(c+(RA+d)*math.cos(t), s*(FL(c+RA*math.cos(t), r+RA*math.sin(t))+e), r+(RA+d)*math.sin(t)) for t in TT] for d, e in ((.030, .000), (.026, .010), (.004, .012), (-.012, .004), (-.012, -.03))], a.arche, vers=(0, s, 0), L=9)
        X = LS(a.AR+RA+.06, a.AV-RA-.06, 9); nappe([[(x, s*(FL(x, a.bas(x))+d), a.bas(x)+z) for x in X] for d, z in ((.001, .055), (.006, .045), (.004, .0), (-.05, -.02))], a.basm, vers=(0, s, 0), L=9)
        # --- le pavillon : montants et vitres latérales
        t0, t1 = a.vt; e = [xC, *[f for w in reversed(a.vitres) for f in ((lambda w: lambda t: M_(w[2], w[3], (t-t0)/(t1-t0)))(w), (lambda w: lambda t: M_(w[0], w[1], (t-t0)/(t1-t0)))(w))], xA]; g = lambda x, t, d=0: tuple(A_(GL(x, t, d))*(1, s, 1))
        for q0, q1 in () if dc else ((0, t0), (t1, 1)): nappe([[g(M_(xC(t), xA(t), u), t) for u in LS(0, 1, F3(24, 14, 8))] for t in LS(q0, q1, 3)], 'car', vers=(0, s, .2), L=.3)
        for i in () if dc else range(0, len(e), 2): nappe([[g(M_(e[i](t), e[i+1](t), u), t) for u in LS(0, 1, F3(5, 3, 2))] for t in LS(t0, t1, F3(8, 5, 3))], a.mont if 0 < i < len(e)-2 else 'car', vers=(0, s, .2), L=.3)
        for w in () if dc else a.vitres:
            f = lambda u, t, d=0: g(M_(M_(w[2], w[3], t), M_(w[0], w[1], t), u), M_(t0, t1, t), d); nappe([[f(u, t, -.006) for u in LS(0, 1, 7)] for t in T5], 'avi', vers=(0, s, .2), L=9)
            C = [f(u, t, .001) for u, t in [(u, 0) for u in LS(.04, .96, 6)]+[(1, t) for t in LS(.05, .95, 5)]+[(u, 1) for u in LS(.96, .04, 6)]+[(0, t) for t in LS(.95, .05, 5)]]; boucle(C, a.joint, a.jointm); boucle([tuple(A_(p)+(0, s*.004, 0)) for p in C], .0045, a.lis) if a.lis else 0
        # --- la gouttière du toit
        LOIN or dc or a.gout == 'car' or lisr([g(x, 1, .002) for x in LS(xC(1)+.02, xA(1)-.02, 9)], .0065, a.gout, 5, 2)
    # --- pare-brise, lunette : l'encadrement de tôle, le joint, la vitre
    for f, (v0, u0, u1), sx in ((PB, a.pb, 1), (PL, a.pl, -1))[:1 if dc else 2]:
        for s in S2: nappe([[f(t, s*v) for v in LS(v0, 1, 4)] for t in LS(0, 1, F3(10, 6, 4))], 'car', vers=(sx, 0, .6), L=.3)
        for q0, q1 in ((0, u0), (u1, 1)): nappe([[f(t, v) for v in LS(-v0, v0, F3(23, 13, 7))] for t in LS(q0, q1, 3)], 'car', vers=(sx, 0, .6), L=.3)
        nappe([[f(t, v, -.006) for v in LS(-v0, v0, F3(21, 11, 6))] for t in LS(u0, u1, F3(7, 5, 3))], 'avi', vers=(sx, 0, .6), L=9)
        C = [f(u0, v, .001) for v in LS(-v0+.02, v0-.02, 13)]+[f(t, v0, .001) for t in LS(u0+.05, u1-.05, 5)]+[f(u1, v, .001) for v in LS(v0-.02, -v0+.02, 13)]+[f(t, -v0, .001) for t in LS(u1-.05, u0+.05, 5)]; boucle(C, a.joint+.002, a.jointm); boucle([tuple(A_(p)+(sx*.004, 0, .004)) for p in C], .005, a.lis) if a.lis else 0
    # --- le toit, le capot, la malle
    X1 = lambda v: a.w1-a.dw1*abs(v)**2.4; X0 = lambda v: a.l1+a.dl1*abs(v)**2.4; tt = lambda u, v, e=0: (M_(X0(v), X1(v), u), v*Yr(M_(X0(v), X1(v), u)), ZR(M_(X0(v), X1(v), u), v)+e); a.TT = tt; dc or nappe([[tt(u, v) for v in V] for u in LS(0, 1, F3(17, 10, 6))], 'car', vers=(0, 0, 1), L=.3)
    cap = lambda u, v, e=0: (lambda x: (x, v*FL(x, ZT(x)), H(x, v)+e))(M_(a.w0-a.dw0*abs(v)**2.4, NX(v), u)); mal = lambda u, v, e=0: (lambda x: (x, v*FL(x, ZT(x)), H(x, v)+e))(M_(a.l0+a.dl0*abs(v)**2.4, RX(v), u)); a.cap, a.mal, a.tt_ = cap, mal, tt
    VV = np.unique(np.r_[V, a.vn]); nappe([[cap(u, v) for v in VV] for u in LS(0, 1, F3(20, 12, 7))], 'car', vers=(0, 0, 1), L=.3); nappe([[mal(u, v) for v in V] for u in LS(0, 1, F3(14, 8, 4))], 'car', vers=(0, 0, 1), L=.3)
    # --- la face avant, la face arrière (leurs profils)
    PA = ip(a.PAV, .008); PR = ip(a.PAR, .008); a.FA = lambda y, z, e=0: (NX(y/FL(xf, z))+PA(z)*(1-abs(y/FL(xf, z))**8)+e, y, z); a.FR = lambda y, z, e=0: (RX(y/FL(xr, z))-PR(z)*(1-abs(y/FL(xr, z))**8)-e, y, z)
    for f, x, sx, zz in ((a.FA, xf, 1, a.zav), (a.FR, xr, -1, a.zar)):
        VX = NX if sx > 0 else RX; ztop = lambda v: H(VX(v), v)
        nappe([[f(v*FL(x, z), z) if i < len(zz)-1 else (VX(v), v*FL(x, ZT(x)), ztop(v)) for v in V] for i, z in enumerate(zz)], 'car', vers=(sx, 0, 0), L=.3)
    # --- le dessous, l'habitacle
    nappe([[(x, y, a.bas(0)-.01) for y in (-a.voie+.16, a.voie-.16)] for x in (a.XR+.12, a.XF-.12)], 'ajt', vers=(0, 0, -1), L=9); nappe([[(x, y, a.bas(0)-.012) for y in (-W(0)+.08, W(0)-.08)] for x in (a.AR+RA, a.AV-RA)], 'ajt', vers=(0, 0, -1), L=9)
    dedans(a); 
    for s in S2:
        # poignées, joints de porte, rétroviseurs, baguettes
        for (x0, x1, lig) in a.portes:   # lig : la coupe de tôle, du bas à la ceinture
            trait([(x, s*(FL(x, z)+.0012), z) for x, z in lig], k=5)
        for x in a.poi: B(x-.055, x+.055, s*(FL(x, a.zp)-.004), s*(FL(x, a.zp)+.016), a.zp-.011, a.zp+.011, a.poim); LOIN or B(x-.065, x+.065, s*(FL(x, a.zp)-.004), s*(FL(x, a.zp)+.003), a.zp-.024, a.zp+.020, 'ajt', .003)
        if a.bag:
            z, h, m = a.bag; X = XS(a.xr+.18, a.xf-.14, 24); ok = lambda x: all(abs(x-c) > RA*math.sqrt(max(0, 1-((z-r-.02)/RA)**2))+.02 for c, r in ES); S = [x for x in X if ok(x)]; k = [i for i in range(1, len(S)) if S[i]-S[i-1] > .35]; 
            for i, j in zip([0, *k], [*k, len(S)]): Q = S[i:j]; len(Q) > 1 and nappe([[(x, s*(FL(x, z)+d), z+u) for x in Q] for u, d in ((-h, 0), (-h*.8, .012), (h*.8, .012), (h, 0))], m, vers=(0, s, 0), L=9)
        x, t = a.retro; P = A_(GL(x, t))*(1, s, 1); B(P[0]-.02, P[0]+.05, P[1], P[1]+s*.07, P[2]+.005, P[2]+.035, a.retrom); 
        with G.at(P[0]+.02, P[1]+s*.135, P[2]+.055, rz=s*.18): B(-.032, .045, -.085, .085, -.055, .055, a.retrom, .022); nappe([[(-.034, y, z) for y in (-.074, .074)] for z in (-.044, .044)], 'aal', vers=(-1, 0, 0), L=9)
    # essuie-glaces, antenne
    if not LOIN:
        for y0, y1 in ((-.02, .50), (-.56, -.06)): p = [PB(.02, y0/.7, .012), PB(.10, M_(y0, y1, .5)/.72, .014), PB(.16, y1/.74, .012)]; lisr(p, .0055, 'ano', 5, 3)
        if not dc: lisr([tt(.93, a.ant), tuple(A_(tt(.93, a.ant))+(-.30, 0, .32))], [.004, .0015], 'ano', 4, 1), boule(*tt(.93, a.ant), .014, 'ano', (1.3, 1, .7), 8, 5)
    a.det(a)
def bande(f, y0, y1, z0, z1, m, e=.003, n=9, k=3, bis=0, vers=(1, 0, 0)):   # une pièce posée sur une face ; bis : le haut décalé
    nappe([[f(M_(y0+bis*t, y1+bis*t, u), M_(z0, z1, t), e) for u in LS(0, 1, n if not LOIN else 3)] for t in LS(0, 1, k)], m, vers=vers, L=9)
def cadre(f, y0, y1, z0, z1, r, m, e=.004, n=6): Q = [(y, z0) for y in LS(y0, y1, n)]+[(y1, z) for z in LS(z0, z1, 4)[1:]]+[(y, z1) for y in LS(y1, y0, n)[1:]]+[(y0, z) for z in LS(z1, z0, 4)[1:-1]]; boucle([f(y, z, e) for y, z in Q], r, m)
def pare_choc(a, sx, prof, m, xb):   # le bouclier : il fait le tour et revient le long du flanc jusqu'à l'arche
    f = a.NX if sx > 0 else a.RX; x = a.xf if sx > 0 else a.xr; w = lambda z: a.FL(x, z); V = a.V
    P = lambda d, z: [(xb, -(a.FL(xb, z)+d*.35), z), (M_(xb, x, .5), -(a.FL(M_(xb, x, .5), z)+d*.42), z)]+[(f(v)+sx*d*(1-.55*abs(v)**10), v*(w(z)+d*.42), z) for v in V]+[(M_(xb, x, .5), a.FL(M_(xb, x, .5), z)+d*.42, z), (xb, a.FL(xb, z)+d*.35, z)]
    nappe([P(d, z) for d, z in prof], m, vers=(sx, 0, 0), L=9)
def immat(f, z, m, mot, sx, w=.26, h=.055):   # la plaque
    x = f(0, z)[0]; nappe([[(x+sx*.012, y, q) for y in (-w, w)] for q in (z-h, z+h)], m, vers=(sx, 0, 0), L=9); boucle([(x+sx*.011, -w, z-h), (x+sx*.011, w, z-h), (x+sx*.011, w, z+h), (x+sx*.011, -w, z+h)], .005, 'ano', 4); LOIN or ecrit(mot, lambda u, v, e=0: (x+sx*(.0135), sx*u, z+v), h*.84, 'ano', .0046)
def dedans(a):
    zf = a.bas(0)+.05; xa = a.w0-a.dw0; W = 1; wd = lambda x: min(a.FL(0, .6)-.10, a.FL(x, .6)-.05)
    nappe([[(x, y*wd(x), zf) for y in (-W, W)] for x in LS(a.l0+.1, xa+.25, 6)], 'ata', vers=(0, 0, 1), L=9)
    for s in S2: nappe([[(x, s*(a.fYb(x)-.03-.05*(1-t)), M_(zf, a.fZT(x)+.004, t)) for x in LS(a.l0+a.dl0, xa, 9)] for t in (0, .6, 1)], a.sieg, vers=(0, -s, 0), L=9)
    nappe([[(M_(xa+.30, xa+.08, t), y*wd(xa+.30), M_(zf, a.fZT(xa+.1)-.05, t)) for y in (-W, W)] for t in (0, 1)], 'ata', vers=(-1, 0, 0), L=9)
    zd = a.fZT(xa); nappe([[(min(x, a.w0-a.dw0*abs(v)**2.4-.035), v*(a.fYb(xa)-.04), z) for v in LS(-1, 1, 13)] for x, z in ((xa-.12, zd-.22), (xa-.22, zd-.10), (xa-.20, zd-.01), (xa-.10, zd+.025), (xa+.05, zd+.006), (a.w0-.02, zd-.02))], 'ata', vers=(0, 0, 1), L=9)
    if not LOIN:
        with G.at(xa-.36, .36, zd-.05, ry=-1.12): tube([(.185*math.cos(q), .185*math.sin(q), 0) for q in LS(0, 2*pi, F3(28, 16, 10))], .012, 'ano', F3(7, 5, 4), L=9); [lisr([(0, 0, -.02), (.18*math.cos(q), .18*math.sin(q), 0)], .013, 'ano', 5, 1) for q in (pi/2, -pi/2, pi)]
        B(xa-.23, xa-.10, .20, .54, zd+.0, zd+.055, 'ata', .02); lisr([a.PB(.86, 0, -.04), a.PB(.80, 0, -.07)], .006, 'ano', 5, 1); q = a.PB(.80, 0, -.10); B(q[0]-.015, q[0]+.015, -.11, .11, q[2]-.03, q[2]+.03, 'ano', .012)
    h = a.assise; prof = [(.26, 0), (.27, .10), (.22, .15), (.02, .115), (-.10, .14), (-.17, .32), (-.27, .60), (-.30, .66), (-.34, .66), (-.32, .50), (-.24, .14), (-.20, 0)]
    for x, L_ in ((a.siege, ((.36, .235), (-.36, .235))), (a.banq, ((0, .52 if getattr(a, 'decap', 0) else .60),)))[:1 if a.banq is None else 2]:
        for y, w in L_:
            nappe([[(x+px+(.035*abs(u)**4 if pz > .2 else 0), y+u*w*(1-.12*max(0, (pz-.4)/.26)), h+pz+(.03*abs(u)**4 if px > -.05 and pz > .08 else 0)) for u in LS(-1, 1, F3(11, 7, 4))] for px, pz in prof], a.sieg, vers=(0, 0, 1), L=9)
            if not LOIN:
                for yy in ((y,) if w < .3 else (-.34, .34)): B(x-.36, x-.29, yy-.13, yy+.13, h+.68, h+.82, a.sieg, .03); [lisr([(x-.325, yy+d, h+.62), (x-.325, yy+d, h+.70)], .006, 'ach', 5, 1) for d in (-.05, .05)]
                if w < .3: [trait([(x+px+.006, y+d, h+pz+.004) for px, pz in prof[2:7]], .004, 'ata') for d in (-.10, .10)]
    if a.plage: x0, x1 = a.plage; nappe([[(x, v*(a.fYb(x)-.05), a.fZT(x)-.02) for v in (-1, 0, 1)] for x in (x0, x1)], 'ata', vers=(0, 0, 1), L=9)
    if not getattr(a, 'decap', 0): nappe([[tuple(A_(a.TT(u, v*.96))-(0, 0, .03)) for v in LS(-1, 1, 7)] for u in LS(.03, .97, 5)], 'ato', vers=(0, 0, -1), L=9)
def roue(nom, R, l, J, enj):   # l'axe : y ; le dehors vers -y ; enj(J, e, n) : l'enjoliveur
    global A; A = NS(nom=nom, roue=1); e = l/2; n = F3(40, 26, 14)
    with G.at(0, 0, 0, rx=pi/2):
        lathe(0, 0, 0, [(J+.004, -e+.01), (R-.03, -e), (R-.008, -e+.014), (R, -e+.034), (R, e-.034), (R-.008, e-.014), (R-.03, e), (M_(J, R, .5), e+.002), (J+.012, e-.004), (J, e-.016)], 'apn', n, L=9, ferme=False)
        if not LOIN:
            for z in (-.032, 0, .032): tube([((R+.0004)*math.cos(q), (R+.0004)*math.sin(q), z) for q in LS(0, 2*pi, n+1)], .004, 'ajt', 4, L=9)
            for k in range(F_(40, 0)): q = k*2*pi/40; [lisr([((R-.003)*math.cos(q+d), (R-.003)*math.sin(q+d), z0), ((R-.003)*math.cos(q+d+.03), (R-.003)*math.sin(q+d+.03), z1)], .005, 'ajt', 4, 1) for d, z0, z1 in ((0, .04, e-.012), (.07, -.04, -e+.012))]
        lathe(0, 0, 0, [(J+.004, e-.012), (J+.002, e-.001), (J-.010, e-.003), (J-.016, e-.020)], 'aal', n, L=9, ferme=False); lathe(0, 0, -e+.02, [(J, 0), (0, .001)], 'ajt', n, L=9, ferme=False); enj(J, e, n)
def enj_trous(J, e, n):   # un enjoliveur plein, à fentes
    lathe(0, 0, e, [(J-.012, -.020), (J-.020, -.010), (J*.86, -.004), (J*.62, .004), (J*.40, .006), (J*.34, .014), (J*.18, .016), (0, .016)], 'aal', n, L=9, ferme=False); K = 12
    for k in range(0 if LOIN else K): q = k*2*pi/K; nappe([[(r*math.cos(q+d*w), r*math.sin(q+d*w), z) for d in (-1, 0, 1)] for r, w, z in ((J*.84, .13, -.0005+e), (J*.75, .15, .0025+e), (J*.66, .15, .0055+e))], 'ajt', L=9, vers=(0, 0, 1))
def enj_chrome(J, e, n):   # la jante de tôle, son petit chapeau chromé
    lathe(0, 0, e, [(J-.014, -.020), (J-.030, -.050), (J*.72, -.055), (J*.60, -.030), (J*.44, -.026)], 'aal', n, L=9, ferme=False); lathe(0, 0, e, [(J*.52, -.028), (J*.52, -.012), (J*.44, .004), (J*.20, .012), (0, .014)], 'ach', n, L=9, ferme=False)
    for k in range(0 if LOIN else 10): q = k*2*pi/10; nappe([[(r*math.cos(q+d*.12), r*math.sin(q+d*.12), z) for d in (-1, 0, 1)] for r, z in ((J*.82, e-.049), (J*.72, e-.052))], 'ajt', L=9, vers=(0, 0, 1))
# ------------------------------------------------------------------ la petite citadine à cinq portes
def det_205(a):
    f, r = a.FA, a.FR
    bande(f, -.70, .70, .535, .672, 'ajt', .002, 21); [LOIN or bande(f, -.40, .40, z, z+.016, 'apl', .012, 13, 2) for z in (.560, .592, .624, .656)]
    for s in S2:
        q = sorted((s*.415, s*.655)); bande(f, *q, .540, .668, 'aph', .012, 7, 4); cadre(f, *q, .540, .668, .007, 'apl', .012); LOIN or [trait([f(s*y, z, .0135) for z in (.548, .604, .660)], .0016, 'aal') for y in np.arange(.440, .645, .024)]
        q = [s*.665, s*.725]; bande(f, *sorted(q), .543, .665, 'aor', .010, 4); nappe([[(x, s*(a.FL(x, z)+.004), z) for x in LS(a.xf-.10, a.xf-.002, 4)] for z in (.545, .605, .663)], 'aor', vers=(0, s, 0), L=9)
        # l'arrière : les feux en bloc, leurs trois couleurs
        y0, y1 = .455, .690; [bande(r, *sorted((s*y0, s*y1)), z0, z1, m, .010, 6, 2, vers=(-1, 0, 0)) for z0, z1, m in ((.625, .700, 'afr'), (.704, .735, 'aph'), (.739, .835, 'afr'))]; bande(r, *sorted((s*y1, s*.735)), .625, .835, 'aor', .008, 3, 2, vers=(-1, 0, 0)); cadre(r, *sorted((s*y0, s*.735)), .620, .840, .007, 'apl', .010)
    bande(r, -.445, .445, .625, .835, 'apl', .004, 15, 2, vers=(-1, 0, 0)); [LOIN or bande(r, -.445, .445, z, z+.010, 'ano', .010, 13, 2, vers=(-1, 0, 0)) for z in np.linspace(.640, .820, 8)]
    immat(lambda y, z, e=0: r(y, z, .008), .705, 'ajn', '2846 KL 75', -1); immat(lambda y, z, e=0: (f(0, .42)[0]+.066, 0, z), .415, 'apb', '2846 KL 75', 1)
    C = [(-.05, .505), (0, .510), (.045, .500), (.052, .470), (.052, .400), (.044, .372), (.030, .360)]; pare_choc(a, 1, C+[(.028, .30), (.01, .235), (-.06, .215)], 'apl', a.AV+a.RA+.015); pare_choc(a, -1, [(-.05, .575), (0, .580), (.045, .570), (.055, .54), (.055, .42), (.040, .35), (.016, .28), (-.06, .262)], 'apl', a.AR-a.RA-.015)
    LOIN or [pare_choc(a, k, [(.052, z-.006), (.0565, z), (.052, z+.006)], 'ajt', x) for k, z, x in ((1, .455, a.AV+a.RA+.02), (-1, .525, a.AR-a.RA-.02))]
    trait([a.cap(.045, v, .001) for v in LS(-.93, .93, 13)]); [trait([a.cap(u, s*.93, .001) for u in (.045, .35, .7, .97)]) for s in S2]; LOIN or [bx(*sorted((a.cap(.10+.012*k, v)[0]-.004, a.cap(.10+.012*k, v)[0]+.004)), -.30, -.05, a.cap(.11, -.2)[2]+.0005, a.cap(.10, -.2)[2]+.0035, 'ajt', 0, L=9) for k in range(4) for v in (-.2,)]
    P = [r(y, z, .001) for y, z in ((-.60, .86), (-.60, .845), (-.35, .842), (0, .842), (.35, .842), (.60, .845), (.60, .86))]; trait(P)
    LOIN or lisr([a.PL(.10, -.05, .012), a.PL(.18, .2, .014), a.PL(.20, .55, .012)], .005, 'ano', 5, 3)
    s = -1; LOIN or trait([(x, s*(a.FL(x, z)+.0005), z) for x, z in ((-1.33, .70), (-1.33, .82), (-1.47, .82), (-1.47, .70), (-1.33, .70))], .0026, k=1)
    LOIN or lathe(0, 0, 0, [(0, 0)]*2, 'ano', 6) if False else 0
    with G.at(a.XR+.25, -.42, .235, ry=-pi/2): lathe(0, 0, 0, [(.018, 0), (.020, .02), (.020, .24), (.016, .24), (.015, .05)], 'aal', F3(12, 8, 5), L=9)
Q205 = dict(R=.283, RA=.335, AV=1.175, AR=-1.245, voie=.70, aile=.016, XF=1.83, bn=.050, dn=.115, pn=9., XR=-1.83, br=.030, dr=.10, pr=10.,
    W=[(-1.83, .742), (-1.5, .770), (-1., .781), (0, .783), (.9, .780), (1.4, .768), (1.72, .738), (1.83, .72)], SEC=[(.18, .045), (.30, .020), (.45, .004), (.56, .0), (.68, .004), (.80, .020), (.90, .042)], bas=lambda x: float(I_(x, (-1.8, -1.5, 1.45, 1.75), (.30, .225, .215, .27))), basm='apl', arche=None,
    ZT=[(-1.83, .885), (-1.55, .912), (-1.0, .902), (0, .878), (.70, .862), (1.0, .845), (1.4, .790), (1.70, .725), (1.83, .690)], ZR=[(-1.45, 1.300), (-1.15, 1.352), (-.6, 1.374), (0, 1.378), (.25, 1.355), (.5, 1.30)], YR=[(-1.4, .545), (-.6, .575), (.3, .560), (.5, .54)], libre=(), toit=.050, bombe=.028, nerv=lambda x, v: 0, vn=[],
    w0=.985, w1=.235, dw0=.22, dw1=.09, l0=-1.73, l1=-1.36, dl0=.10, dl1=.05, gp=.018, vt=(.07, .885), vitres=[(.66, .175, -.165, -.20), (-.235, -.265, -.985, -.955), (-1.055, -1.02, -1.48, -1.285)], mont='ano', joint=.0075, jointm='ano', lis=None, gout='ano', pb=(.925, .05, .945), pl=(.86, .10, .93),
    PAV=[(.20, -.02), (.5, .0), (.60, .012), (.69, 0)], PAR=[(.25, 0), (.6, .0), (.88, -.01)], zav=[.22, .40, .52, .60, .66, .69], zar=[.29, .45, .60, .72, .82, .885], sieg='asi', assise=.30, siege=.05, banq=-.78, plage=(-1.66, -1.12),
    portes=[(0, 0, [(.83, .24), (.835, .45), (.80, .70), (.765, .868)]), (0, 0, [(-.20, .24), (-.205, .5), (-.20, .885)]), (0, 0, [(-.885, .56), (-.93, .70), (-1.02, .80), (-1.03, .905)]), (0, 0, [(.83, .24), (.3, .236), (-.2, .236), (-.80, .245)])], poi=(-.08, -.86), poim='ano', zp=.775, bag=(.475, .026, 'apl'), retro=(.60, .10), retrom='ano', ant=.0, det=det_205)
# ------------------------------------------------------------------ (10.602) la décapotable (la 205 en cabriolet, 1986) : pare-brise, arceau, capote repliée
def det_cab(a):
    det_205(a); xa = a.w0-a.dw0; xc = a.l0+a.dl0
    for s in S2:   # le dessus des portes, la garniture
        X = LS(xc-.05, xa+.02, 11); nappe([[(x, s*(a.fYb(x)+d), a.fZT(x)+h) for x in X] for d, h in ((.002, .010), (-.02, .018), (-.05, .014), (-.075, -.02))], 'ata', vers=(0, 0, 1), L=9)
        LOIN or lisr([(x, s*(a.fYb(x)+.004), a.fZT(x)+.014) for x in X], .006, 'ano', 5, 1)
        LOIN or trait([(x, s*(a.FL(x, .50)+.016), .478) for x in LS(-.80, .75, 7)], .0045, 'afr')
    # l'arceau
    P = lambda k: [(-.40, -.60, .90), (-.39, -.59, 1.10), (-.37, -.53, 1.27), (-.36, -.40, 1.325), (-.36, 0, 1.335), (-.36, .40, 1.325), (-.37, .53, 1.27), (-.39, .59, 1.10), (-.40, .60, .90)]
    lisr(P(0), .034, 'car', F3(12, 8, 6), F3(6, 4, 2)); lisr([(x+.002, y*.985, z-.012) for x, y, z in P(0)], .030, 'ano', 8, 3)
    # la capote repliée : des plis de toile noire, la housse et ses pressions
    Z = a.fZT(-1.3); pl = [(-1.62, .012), (-1.60, .06), (-1.54, .095), (-1.49, .075), (-1.44, .115), (-1.38, .090), (-1.33, .130), (-1.27, .100), (-1.21, .125), (-1.15, .085), (-1.11, .03), (-1.10, -.06)]
    nappe([[(x+.10*abs(v)**3*(1 if x < -1.4 else -.15), v*.665, Z+h*(1-.55*abs(v)**4)) for v in LS(-1, 1, F3(21, 11, 6))] for x, h in pl], 'acp', vers=(0, 0, 1), L=9, double=True)
    if not LOIN:
        for x, h in pl[2:10:2]: lisr([(x+.10*abs(v)**3*(1 if x < -1.4 else -.15), v*.655, Z+h*(1-.55*abs(v)**4)+.004) for v in LS(-.97, .97, 15)], .008, 'acp', 5, 1)
        for v in LS(-.85, .85, 7): boule(-1.605+.10*abs(v)**3, v*.665, Z+.06*(1-.55*abs(v)**4)+.004, .008, 'ach', (1, 1, .7), 8, 5)
Q205C = dict(Q205, decap=1, poi=(-.30,), portes=[(0, 0, [(.83, .24), (.835, .45), (.80, .70), (.765, .868)]), (0, 0, [(-.43, .24), (-.435, .5), (-.43, .893)]), (0, 0, [(.83, .24), (.3, .236), (-.43, .238)])], plage=None, sieg='arg', banq=-.86, det=det_cab)
def enj_alu(J, e, n):   # la jante en alliage à cinq branches
    lathe(0, 0, e, [(J-.010, -.018), (J-.022, -.030), (J-.030, -.075), (J-.030, -.10)], 'aal', n, L=9, ferme=False); lathe(0, 0, e, [(J-.03, -.10), (0, -.10)], 'ajt', n, L=9, ferme=False); lathe(0, 0, e, [(J*.30, -.040), (J*.28, -.014), (J*.12, -.008), (0, -.006)], 'aal', F3(20, 12, 8), L=9, ferme=False)
    for k in range(5):
        q = k*2*pi/5; W_ = lambda r: .15 if r > J*.7 else .19 if r > J*.45 else .30; nappe([[(r*math.cos(q+d*W_(r)), r*math.sin(q+d*W_(r)), e+z-.016*abs(d)) for d in (-1, -.5, 0, .5, 1)] for r, z in ((J-.014, -.022), (J*.80, -.024), (J*.55, -.020), (J*.24, -.014))], 'aal', L=9, vers=(0, 0, 1)); LOIN or boule(J*.20*math.cos(q+.63), J*.20*math.sin(q+.63), e-.010, .010, 'ach', (1, 1, .8), 6, 4)
# ------------------------------------------------------------------ (10.602) la voiture de course des années 80 : basse, en coin, l'aileron, les numéros, les néons sous la caisse
def det_cou(a):
    f, r = a.FA, a.FR; X = a.AV+a.RA+.03
    # le nez : la lame, la grille basse, les phares fins, les antibrouillards jaunes
    pare_choc(a, 1, [(-.05, .235), (.02, .230), (.075, .205), (.115, .165), (.118, .145), (.05, .130), (-.05, .128)], 'apl', X); bande(f, -.44, .44, .265, .365, 'ajt', .004, 17); LOIN or [bande(f, -.44, .44, z, z+.006, 'apl', .010, 15, 2) for z in (.285, .305, .325, .345)]
    for s in S2:
        q = sorted((s*.50, s*.84)); bande(f, *q, .395, .455, 'aph', .008, 9, 3); cadre(f, *q, .390, .460, .006, 'ano', .010); q = sorted((s*.52, s*.74)); bande(f, *q, .280, .350, 'ajn', .010, 6, 3); cadre(f, *q, .276, .354, .006, 'ano', .010)
        for k in range(0 if LOIN else 6): x = 1.62-.055*k; nappe([[(x+d, s*v*a.FL(x, a.fZT(x)), a.H(x, s*v)+h) for v in (.62, .72, .82)] for d, h in ((0, .002), (-.030, .016), (-.034, .002))], 'ajt', L=9, vers=(1, 0, .5))
        # la prise d'air du flanc, la jupe, la sortie d'échappement
        P = lambda x, z, e=0: (x, s*(a.FL(x, z)+e), z); nappe([[P(x+(z-.5)*.25, z, .003) for x in (-.62, -.70, -.78, -.84)] for z in LS(.42, .64, 5)], 'ajt', L=9, vers=(0, s, 0)); boucle([P(-.62+(.42-.5)*.25, .42, .004), P(-.84-.02, .42, .004), P(-.84+.035, .64, .004), P(-.62+.035, .64, .004)], .008, 'car', 6); LOIN or [lisr([P(-.62+(z-.5)*.25, z, .010), P(-.84+(z-.5)*.25, z, .004)], .005, 'apl', 5, 1) for z in (.475, .53, .585)]
        nappe([[(x, s*(a.FL(x, .2)+d), z) for x in LS(a.AR+a.RA+.05, a.AV-a.RA-.05, 8)] for d, z in ((0, .235), (.045, .195), (.055, .135), (-.03, .125))], 'apl', L=9, vers=(0, s, 0))
        # le rond blanc et le numéro, les bandes du flanc
        cx, cz, R = .12, .505, .165; T = LS(0, 2*pi, F3(28, 16, 10)); nappe([[P(cx+R*k*math.cos(t), cz+R*k*math.sin(t), .0035) for t in T] for k in (0, .5, 1)], 'abn' if 'abn' in MAT else 'apb', L=9, vers=(0, s, 0)); LOIN or ecrit('7', lambda u, v, e=0: P(cx-s*u, cz-.075+v, .006), .15, 'ano', .013)
        for z0, z1 in ((.575, .600), (.612, .622)): nappe([[P(x, z, .0028) for x in LS(.33, a.AV-a.RA-.06, 5)] for z in (z0, z1)], 'apb', L=9, vers=(0, s, 0))
        # les feux ronds jumelés
        for y in (.50, .68): x = r(s*y, .60)[0]; nappe([[(x-.012, s*y+k*.062*math.cos(t), .60+k*.062*math.sin(t)) for t in T] for k in (0, 1)], 'afr', L=9, vers=(-1, 0, 0)); boucle([(x-.013, s*y+.064*math.cos(t), .60+.064*math.sin(t)) for t in T[:-1]], .007, 'ano', 6)
        with G.at(a.XR+.16, s*.24, .235, ry=-pi/2): lathe(0, 0, 0, [(.040, 0), (.044, .03), (.044, .25), (.036, .25), (.034, .04)], 'ach', F3(18, 12, 6), L=9)
        # les ouïes de la lunette, les pieds et les joues de l'aileron
        B(-1.90, -1.74, s*.44, s*.465, .84, 1.12, 'ano', .006); nappe([[(x, s*.875, z) for x in (x0, x1)] for x0, x1, z in ((-2.16, -1.78, 1.02), (-2.18, -1.70, 1.12), (-2.20, -1.74, 1.24))], 'car', L=9, double=True)
    for k in range(0 if LOIN else 6): t = .12+k*.135; nappe([[tuple(A_(a.PL(t+d, v, e))) for v in LS(-.80, .80, 11)] for d, e in ((0, .004), (.06, .045), (.066, .004))], 'ano', L=9, vers=(-1, 0, 1))
    bande(r, -.80, .80, .515, .690, 'ajt', .004, 21, 2, vers=(-1, 0, 0)); bande(r, -.60, .60, .27, .42, 'apl', .010, 15, 2, vers=(-1, 0, 0)); [LOIN or B(a.XR-.06, a.XR+.14, y-.006, y+.006, .20, .40, 'ano', .003) for y in (-.52, -.36, -.12, 0, .12, .36, .52)]
    immat(lambda y, z, e=0: r(y, z, .012), .475, 'ajn', '777 GT 75', -1, .24, .040)
    # l'aileron : un vrai profil, le second plan
    for x0, z0, c, w in ((-1.72, 1.115, .34, .87), (-2.06, 1.205, .13, .87)): p = [(0, 0), (.10, .032), (.35, .040), (.70, .018), (1, .030), (.70, -.004), (.35, -.012), (.08, -.014), (0, 0)]; nappe([[(x0-c*u, y, z0+h*c/.34) for y in LS(-w, w, 9)] for u, h in p], 'car', L=9, double=True)
    # les bandes blanches du nez à la queue, le rond du capot, le bouchon, les attaches
    for F_e, n in ((a.cap, 13), (a.tt_, 9), (a.mal, 9)):
        for v0, v1 in ((.13, .30), (-.30, -.13)): nappe([[F_e(u, v, .0035) for v in LS(v0, v1, 4)] for u in LS(.015, .985, n)], 'apb', L=9, vers=(0, 0, 1))
    for v in (-.62, .62): x, y, z = a.cap(.80, v, .004); lathe(x, y, z, [(.022, 0), (.022, .006), (0, .007)], 'ach', 12, L=9)
    q = a.mal(.30, .62, .003); lathe(*q, [(.055, 0), (.055, .008), (.046, .012), (0, .013)], 'ach', F3(18, 12, 8), L=9)
    trait([a.cap(.60, v, .001) for v in LS(-.92, .92, 13)])
    # l'arceau dans l'habitacle
    lisr([(-.42, -.58, .35), (-.42, -.55, .80), (-.42, -.44, a.fZR(-.42, .5)-.07), (-.42, .44, a.fZR(-.42, .5)-.07), (-.42, .55, .80), (-.42, .58, .35)], .022, 'apb', F3(9, 6, 4), 3); LOIN or lisr([(-.42, .50, .40), (-.42, -.42, a.fZR(-.42, .5)-.09)], .018, 'apb', 7, 1)
    # les néons : quatre tubes sous la caisse, un liseré dans la calandre
    for s in S2: lisr([(a.AR+a.RA+.06, s*(a.FL(0, .2)-.03), .118), (a.AV-a.RA-.06, s*(a.FL(0, .2)-.03), .118)], .013, 'neo', F3(8, 5, 4), 2)
    lisr([(a.XF-.10, y, .122) for y in LS(-.66, .66, 5)], .013, 'neo', F3(8, 5, 4), 1); lisr([(a.XR+.06, y, .150) for y in LS(-.66, .66, 5)], .013, 'neo', F3(8, 5, 4), 1); lisr([f(y, .378, .010) for y in LS(-.46, .46, 9)], .006, 'neo', 5, 1)
QCOU = dict(R=.315, RA=.355, AV=1.30, AR=-1.28, voie=.80, aile=.034, XF=2.14, bn=.16, dn=.20, pn=6., XR=-2.08, br=.03, dr=.09, pr=10.,
    W=[(-2.08, .885), (-1.6, .920), (-1.1, .915), (-.4, .885), (.4, .880), (1.0, .900), (1.5, .905), (1.9, .870), (2.14, .82)], SEC=[(.12, .055), (.24, .020), (.40, .003), (.52, .0), (.62, .008), (.74, .040), (.86, .075)], bas=lambda x: float(I_(x, (-2.05, -1.7, 1.75, 2.1), (.22, .145, .135, .16))), basm='apl', arche='car',
    ZT=[(-2.08, .800), (-1.8, .820), (-1.3, .815), (-.8, .775), (0, .745), (.6, .735), (1.0, .735), (1.3, .715), (1.6, .650), (1.9, .555), (2.14, .470)], ZR=[(-.95, 1.02), (-.6, 1.105), (-.25, 1.135), (.0, 1.13), (.2, 1.09)], YR=[(-.9, .50), (-.4, .535), (.0, .525), (.3, .50)], libre=(), toit=.045, bombe=.022, nerv=lambda x, v: .020*math.exp(-((abs(v)-.78)/.14)**2)*float(I_(x, (.7, 1.2, 1.6, 2.0), (0, 1, 1, 0))), vn=[-.92, -.70, .70, .92],
    w0=1.00, w1=-.02, dw0=.24, dw1=.09, l0=-1.50, l1=-.78, dl0=.10, dl1=.05, gp=.014, vt=(.07, .87), vitres=[(.60, -.13, -.58, -.56)], mont='car', joint=.0075, jointm='ano', lis=None, gout='car', pb=(.93, .05, .94), pl=(.86, .05, .95),
    PAV=[(.12, -.03), (.25, .015), (.38, .010), (.47, 0)], PAR=[(.2, 0), (.5, .010), (.80, -.01)], zav=[.14, .24, .33, .40, .44, .47], zar=[.20, .32, .46, .60, .72, .80], sieg='arg', assise=.165, siege=-.02, banq=None, plage=(-1.42, -.62),
    portes=[(0, 0, [(.80, .16), (.80, .40), (.74, .60), (.70, .735)]), (0, 0, [(-.52, .16), (-.53, .42), (-.56, .765)]), (0, 0, [(.80, .16), (.1, .158), (-.52, .16)])], poi=(-.40,), poim='ano', zp=.68, bag=None, retro=(.66, .12), retrom='car', ant=.0, det=det_cou)
# ------------------------------------------------------------------ la grande berline, en taxi
def det_505(a):
    f, r = a.FA, a.FR
    bande(f, -.76, .76, .555, .715, 'ajt', .001, 21); [LOIN or bande(f, -.47, .47, z, z+.009, 'apl', .016, 15, 2) for z in np.linspace(.572, .700, 8)]; cadre(f, -.475, .475, .562, .712, .007, 'ach', .014, 14); LOIN or [trait([f(y, z, .018) for z in (.60, .67)], .006, 'ach') for y in (-.02, .02)]
    for s in S2:
        q = sorted((s*.490, s*.755)); bande(f, *q, .568, .706, 'aph', .012, 7, 4); cadre(f, *q, .566, .708, .008, 'ach', .012); LOIN or [trait([f(s*y, z, .0135) for z in (.575, .637, .70)], .0016, 'aal') for y in np.arange(.515, .745, .026)]
        nappe([[(x, s*(a.FL(x, z)+.004), z) for x in LS(a.xf-.13, a.xf-.002, 4)] for z in (.575, .637, .70)], 'aor', vers=(0, s, 0), L=9)
        for y0, y1, m in ((.40, .50, 'aph'), (.504, .66, 'afr'), (.664, .775, 'aor')): bande(r, *sorted((s*y0, s*y1)), .665, .835, m, .010, 5, 2, vers=(-1, 0, 0))
        cadre(r, *sorted((s*.395, s*.780)), .660, .840, .007, 'ach', .010); LOIN or [trait([r(s*y, z, .0115) for y in (.42, .6, .76)], .002, 'ajt') for z in np.linspace(.685, .815, 6)]
        trait([a.mal(u, s*.80, .001) for u in (.03, .5, .97)])
    immat(lambda y, z, e=0: r(y, z, .006), .745, 'ajn', '613 TX 75', -1); immat(lambda y, z, e=0: (f(0, .44)[0]+.090, 0, z), .435, 'apb', '613 TX 75', 1)
    pare_choc(a, 1, [(-.05, .525), (.02, .530), (.062, .520), (.070, .49), (.070, .41), (.060, .385), (.03, .375), (.02, .30), (0, .25), (-.06, .23)], 'apl', a.AV+a.RA+.02); pare_choc(a, -1, [(-.05, .585), (.02, .590), (.065, .580), (.074, .55), (.074, .45), (.060, .42), (.02, .37), (-.06, .345)], 'apl', a.AR-a.RA-.02)
    [pare_choc(a, k, [(.070, z-.010), (.078, z-.006), (.078, z+.006), (.070, z+.010)], 'ach', x) for k, z, x in ((1, .475, a.AV+a.RA+.03), (-1, .530, a.AR-a.RA-.03))]
    trait([a.cap(.03, v, .001) for v in LS(-.92, .92, 13)]); [trait([a.cap(u, s*.92, .001) for u in (.03, .35, .7, .97)]) for s in S2]; trait([a.mal(.03, v, .001) for v in LS(-.80, .80, 11)])
    with G.at(a.XR+.2, .5, .26, ry=-pi/2): lathe(0, 0, 0, [(.020, 0), (.023, .02), (.023, .23), (.018, .23), (.017, .05)], 'aal', F3(12, 8, 5), L=9)
    # le lumineux « TAXI PARISIEN », ses trois petits globes, le compteur
    z = a.fZR(-.10, 0); B(-.20, .0, -.28, .28, z-.004, z+.018, 'ano'); nappe([[(-.10+s*.075*k, y, z+h) for y in (-.25, .25)] for s in (1,) for k, h in ((1, .018), (.93, .13), (.7, .155), (-.7, .155), (-.93, .13), (-1, .018))], 'ata2', vers='dehors', L=9); [nappe([[(-.10+k*.073, y, z+h) for k in (-1, 1)] for h in (.018, .15)], 'ata2', vers=(0, y, 0), L=9) for y in (-.25, .25)]
    if not LOIN:
        for sx in S2: x = lambda v, sx=sx: -.10+sx*(.0755-.0045*v/.11); ecrit('TAXI', lambda u, v, e=0: (x(v+.06)+sx*.002, sx*u, z+.088+v), .062, 'ano', .0062); ecrit('PARISIEN', lambda u, v, e=0: (x(v)+sx*.003, sx*u, z+.036+v), .020, 'afr', .0022)
        [boule(-.10, y, z+.168, .017, m, (1, 1, .9), 10, 6) for y, m in ((-.10, 'aph'), (0, 'aor'), (.10, 'abd'))]; xa = a.w0-a.dw0; B(xa-.20, xa-.08, -.08, .08, a.fZT(xa)+.02, a.fZT(xa)+.085, 'ano', .008); nappe([[(xa-.202, y, a.fZT(xa)+q) for y in (-.065, .065)] for q in (.035, .072)], 'afr', vers=(-1, 0, 0), L=9)
Q505 = dict(R=.312, RA=.365, AV=1.355, AR=-1.385, voie=.76, aile=.012, XF=2.29, bn=.045, dn=.11, pn=12., XR=-2.29, br=.030, dr=.10, pr=12.,
    W=[(-2.29, .815), (-1.8, .850), (-1., .865), (0, .868), (1., .864), (1.8, .850), (2.16, .826), (2.29, .815)], SEC=[(.18, .055), (.30, .025), (.45, .006), (.58, .0), (.70, .003), (.82, .018), (.95, .042)], bas=lambda x: float(I_(x, (-2.2, -1.8, 1.8, 2.2), (.36, .245, .225, .28))), basm='apl', arche=None,
    ZT=[(-2.29, .875), (-2.1, .905), (-1.5, .932), (-.9, .930), (0, .915), (.8, .900), (1.2, .875), (1.8, .815), (2.15, .765), (2.29, .735)], ZR=[(-1.2, 1.33), (-.95, 1.40), (-.5, 1.436), (0, 1.446), (.25, 1.425), (.5, 1.37)], YR=[(-1.2, .575), (-.5, .615), (.3, .600), (.5, .58)], libre=(), toit=.050, bombe=.024, nerv=lambda x, v: .010*math.exp(-((abs(v)-.60)/.05)**2)*float(I_(x, (1.0, 1.25, 2.2, 2.29), (0, 1, 1, 0))), vn=[-.70, -.64, -.60, -.56, -.50, .50, .56, .60, .64, .70],
    w0=1.10, w1=.33, dw0=.20, dw1=.09, l0=-1.56, l1=-1.02, dl0=.17, dl1=.08, gp=.016, vt=(.06, .885), vitres=[(.80, .275, -.145, -.185), (-.225, -.262, -.935, -.80), (-.985, -.845, -1.22, -.93)], mont='car', joint=.0075, jointm='ano', lis='ach', gout='ach', pb=(.925, .04, .945), pl=(.90, .06, .93),
    PAV=[(.20, -.03), (.5, .0), (.64, .012), (.73, .0)], PAR=[(.25, 0), (.6, .005), (.87, 0)], zav=[.24, .42, .54, .62, .69, .735], zar=[.38, .50, .62, .74, .84, .875], sieg='asb', assise=.33, siege=.12, banq=-.76, plage=(-1.50, -1.02),
    portes=[(0, 0, [(.93, .25), (.935, .5), (.90, .75), (.875, .895)]), (0, 0, [(-.185, .25), (-.19, .5), (-.185, .915)]), (0, 0, [(-1.0, .60), (-1.06, .74), (-1.12, .84), (-1.12, .928)]), (0, 0, [(.93, .25), (.3, .246), (-.2, .246), (-.93, .255)])], poi=(-.06, -.95), poim='ach', zp=.80, bag=(.545, .022, 'apl'), retro=(.74, .10), retrom='ano', ant=.55, det=det_505)
# ------------------------------------------------------------------ la deux-chevaux : la coque étroite, les ailes rapportées, les gros yeux, la capote
def aile(c, r, s, y0, y1, R, ts, m='car', plein=0, dx=0):   # une aile bombée autour de la roue ; ts : l'angle de l'avant et celui de l'arrière
    n = F3(26, 15, 9); U = LS(0, 1, F3(11, 7, 5))
    def P(t, u): q = math.sin(max(0, min(1, (u-.35)/.65))*pi/2); k = R*(1-.16*(1-math.cos(q*1.45))/(1-math.cos(1.45))) ; w = M_(y0, y1, min(1, u/.35*.55) if u < .35 else .55+.45*q); return (c+dx*u+k*math.cos(t), s*w, r+k*math.sin(t))
    G_ = [[P(t, u) for u in U] for t in LS(ts[0], ts[1], n)]; nappe(G_, m, vers='dehors', L=.3); nappe([[(x, y-s*.004, z-.006) for x, y, z in q] for q in G_], 'ajt', L=9); lisr([q[-1] for q in G_], .008, m, 5, 1)
    if plein: nappe([[tuple(A_(P(t, 1))*(1, 1, k)+(0, 0, (1-k)*(r+.0))) for t in LS(ts[0], ts[1], n)] for k in (1, .55)], m, vers=(0, s, 0), L=9)
def det_2cv(a):
    f, r = a.FA, a.FR
    for s in S2:
        aile(a.AV, a.R, s, .30, .735, .385, (.10, pi-.02), dx=-.0); aile(a.AR, a.R, s, .60, .745, .385, (.02, pi-.25))
        nappe([[(x, s*y, .33-.02*(y > .6)) for y in (.36, .70)] for x in (a.AV-.38, .70)], 'car', vers=(0, 0, 1), L=9)   # le marchepied qui rejoint l'aile
        # les phares ronds sur leur tige
        x0, y0, z0 = 1.50, s*.475, .845; rond(x0, y0, z0, 1, [(.012, -.145), (.050, -.130), (.084, -.075), (.098, 0), (.104, .012), (.100, .024)], 'car', 26); rond(x0, y0, z0, 1, [(.104, .010), (.107, .020), (.099, .030)], 'ach', 26); rond(x0, y0, z0, 1, [(.098, .022), (.070, .040), (.035, .049), (0, .052)], 'aph', 24)
        lisr([(x0-.05, y0, z0-.09), (x0-.06, y0-s*.03, z0-.16), (x0-.07, y0-s*.16, z0-.18)], .013, 'ano', 6, 3)
        with G.at(1.36, s*.640, .665, ry=pi/2): lathe(0, 0, 0, [(.02, -.02), (.036, 0), (.036, .03), (.024, .046), (0, .05)], 'aor', F3(14, 9, 6), L=9)
        rond(-1.70, s*.56, .60, -1, [(.05, -.06), (.052, .055), (.044, .068), (0, .072)], 'afr', 18); rond(-1.70, s*.56, .715, -1, [(.03, -.06), (.032, .055), (0, .064)], 'aor', 14)
        # la pliure de la vitre avant, qui se rabat ; les charnières
        LOIN or trait([tuple(A_(a.GL(x, t, .004))*(1, s, 1)) for x, t in ((.565, .45), (.3, .455), (-.06, .46))], .006, 'aal')
    trait([a.cap(.015, v, .001) for v in LS(-.9, .9, 9)]); 
    if not LOIN:
        for s in S2:   # les nervures du capot et les ouïes
            for v in (.18, .42, .66): lisr([a.cap(u, s*v, .003) for u in (.06, .3, .6, .9)], .006, 'car', 5, 4)
            [B(x-.004, x+.004, s*(a.FL(x, .72)-.004), s*(a.FL(x, .72)+.008), .66, .80, 'car', 0) for x in np.linspace(.92, 1.22, 9)]
    [bande(f, -.235+.02*k, .235-.02*k, z, z+.014, 'ach' if k in (0, 5) else 'aal', .028, 13, 2) for k, z in enumerate(np.linspace(.50, .70, 6))]; bande(f, -.25, .25, .485, .735, 'ajt', .016, 13, 4); cadre(f, -.25, .25, .485, .735, .009, 'aal', .020); LOIN or [lisr([f(-.07, z, .036), f(0, z+.06, .038), f(.07, z, .036)], .006, 'ach', 5, 1) for z in (.56, .61)]
    # les pare-chocs à tube, la plaque
    for k, x, z, w in ((1, 1.79, .40, .66), (-1, -1.90, .42, .66)):
        nappe([[(x+k*(d-.10*abs(v)**4), v*w, z+q) for v in LS(-1, 1, F3(21, 13, 7))] for q, d in ((-.045, -.02), (-.035, .008), (0, .018), (.035, .008), (.045, -.02))], 'aal', vers=(k, 0, 0), L=9); [B(x-k*.22, x, s*.28-.02, s*.28+.02, z-.02, z+.02, 'ano') for s in S2]; LOIN or [lisr([(x+k*.02, s*.34, z-.08), (x+k*.035, s*.34, z), (x+k*.02, s*.34, z+.12)], .014, 'aal', 6, 3) for s in S2]
    immat(lambda y, z, e=0: (1.80, 0, z), .485 if 0 else .40, 'apb', '7391 GZ 75', 1); immat(lambda y, z, e=0: r(y, z, .004), .62, 'ajn', '7391 GZ 75', -1); LOIN or lisr([r(-.07, .74, .012), r(-.07, .74, .03), r(.07, .74, .03), r(.07, .74, .012)], .007, 'ach', 5, 1)
    # la capote de toile : ses bourrelets
    nappe([[a.TT(u, v, .010*(1-abs(v)**8)) for v in LS(-.93, .93, F3(21, 13, 7))] for u in LS(.03, .955, F3(15, 9, 5))], 'atc', vers=(0, 0, 1), L=9); LOIN or [lisr([a.TT(u, v, .014) for v in LS(-.93, .93, 11)], .006, 'atc', 5, 2) for u in LS(.05, .95, 7)]; [lisr([a.TT(u, s*.935, .008) for u in LS(.03, .955, 9)], .010, 'atc', 5, 2) for s in S2]
mat('atc', '#2b2a28', .25, .92); mat('abn', '#f2f3f0', .25, .5); mat('agy', '#1c4fd0', .25, .12, .1)
Q2CV = dict(R=.310, RA=.345, AV=1.17, AR=-1.23, voie=.70, aile=0, XF=1.60, bn=.04, dn=.12, pn=3., XR=-1.80, br=.05, dr=.16, pr=5., libre=(1.17,),
    W=[(-1.80, .60), (-1.5, .675), (-1., .715), (0, .725), (.55, .715), (.75, .66), (.95, .50), (1.2, .40), (1.5, .32), (1.60, .30)], SEC=[(.18, .06), (.30, .03), (.45, .010), (.62, .0), (.80, .006), (.95, .022), (1.05, .04)], bas=lambda x: float(I_(x, (-1.8, -1.55, .8, .9, 1.6), (.46, .36, .30, .34, .44))), basm='car', arche=None,
    ZT=[(-1.80, .80), (-1.68, .92), (-1.55, 1.0), (-1., .995), (0, .985), (.6, .985), (.72, .985), (1.0, .955), (1.35, .86), (1.55, .755), (1.60, .72)], ZR=[(-1.40, 1.29), (-1.15, 1.435), (-.8, 1.535), (-.3, 1.590), (.1, 1.597), (.45, 1.565), (.6, 1.53)], YR=[(-1.4, .50), (-.9, .555), (0, .575), (.5, .565)], toit=.075, bombe=.055, nerv=lambda x, v: 0, vn=[],
    w0=.72, w1=.50, dw0=.06, dw1=.03, l0=-1.56, l1=-1.27, dl0=.05, dl1=.04, gp=.0, vt=(.08, .86), vitres=[(.575, .435, -.105, -.115), (-.185, -.195, -.855, -.80), (-.925, -.87, -1.33, -1.10)], mont='car', joint=.0075, jointm='ano', lis=None, gout='car', pb=(.93, .10, .90), pl=(.62, .20, .86),
    PAV=[(.40, -.04), (.55, .0), (.72, .0)], PAR=[(.40, -.02), (.6, .02), (.8, .0)], zav=[.42, .50, .60, .68, .72], zar=[.45, .55, .66, .76, .80], sieg='asb', assise=.36, siege=-.05, banq=-.88, plage=None,
    portes=[(0, 0, [(.68, .32), (.70, .6), (.655, .985)]), (0, 0, [(-.145, .32), (-.15, .6), (-.145, .985)]), (0, 0, [(-.88, .52), (-.90, .7), (-.89, .995)]), (0, 0, [(.68, .32), (0, .315), (-.80, .325)])], poi=(-.05, -.78), poim='aal', zp=.86, bag=None, retro=(.55, .30), retrom='aal', ant=.0, det=det_2cv)
# ------------------------------------------------------------------ la R5 : ses boucliers gris, son hayon bien droit
def det_r5(a):
    f, r = a.FA, a.FR
    bande(f, -.60, .60, .535, .665, 'ajt', .001, 21); [LOIN or bande(f, -.36, .36, z, z+.012, 'apl', .010, 13, 2) for z in (.560, .590, .620)]
    for s in S2:
        q = sorted((s*.375, s*.600)); bande(f, *q, .530, .672, 'aph', .012, 7, 4); cadre(f, *q, .530, .672, .010, 'apl', .012); LOIN or [trait([f(s*y, z, .0135) for z in (.540, .60, .662)], .0016, 'aal') for y in np.arange(.395, .595, .024)]
        bande(r, *sorted((s*.475, s*.655)), .560, .700, 'afr', .010, 5, 2, vers=(-1, 0, 0)); bande(r, *sorted((s*.475, s*.655)), .704, .770, 'aor', .010, 5, 2, vers=(-1, 0, 0)); bande(r, *sorted((s*.475, s*.55)), .605, .645, 'aph', .012, 3, 2, vers=(-1, 0, 0)); cadre(r, *sorted((s*.47, s*.66)), .555, .775, .007, 'apl', .010)
        bande(lambda y, z, e=0: (f(y, z)[0]+.052+e, y, z), *sorted((s*.44, s*.60)), .395, .435, 'aor', .004, 4, 2)
    immat(lambda y, z, e=0: r(y, z, .006), .635, 'ajn', '508 BRL 75', -1); immat(lambda y, z, e=0: (f(0, .42)[0]+.070, 0, z), .345, 'apb', '508 BRL 75', 1, .24)
    pare_choc(a, 1, [(-.05, .505), (.01, .510), (.050, .495), (.058, .46), (.058, .30), (.045, .265), (0, .235), (-.06, .225)], 'agr', a.AV+a.RA+.012); pare_choc(a, -1, [(-.05, .535), (.01, .540), (.050, .525), (.058, .49), (.058, .33), (.045, .30), (0, .27), (-.06, .255)], 'agr', a.AR-a.RA-.012)
    trait([a.cap(.035, v, .001) for v in LS(-.93, .93, 13)]); [trait([a.cap(u, s*.90, .001) for u in (.035, .35, .7, .97)]) for s in S2]; trait([r(y, z, .001) for y, z in ((-.62, .53), (-.655, .80), (-.60, .835), (0, .84), (.60, .835), (.655, .80), (.62, .53))])
    LOIN or lisr([a.PL(.10, 0, .012), a.PL(.18, .2, .014), a.PL(.22, .5, .012)], .005, 'ano', 5, 3)
QR5 = dict(R=.272, RA=.325, AV=1.205, AR=-1.215, voie=.67, aile=.014, XF=1.755, bn=.05, dn=.12, pn=8., XR=-1.755, br=.025, dr=.10, pr=9., libre=(),
    W=[(-1.755, .715), (-1.4, .745), (-1., .757), (0, .760), (.9, .755), (1.4, .742), (1.66, .715), (1.755, .70)], SEC=[(.18, .045), (.30, .018), (.45, .003), (.56, .0), (.68, .004), (.80, .020), (.90, .042)], bas=lambda x: float(I_(x, (-1.7, -1.45, 1.45, 1.7), (.29, .22, .21, .25))), basm='agr', arche=None,
    ZT=[(-1.755, .855), (-1.6, .885), (-1., .890), (0, .872), (.7, .860), (1.0, .845), (1.4, .785), (1.65, .715), (1.755, .68)], ZR=[(-1.45, 1.30), (-1.1, 1.355), (-.6, 1.390), (0, 1.398), (.25, 1.375), (.5, 1.32)], YR=[(-1.45, .52), (-.6, .555), (.3, .545), (.5, .53)], toit=.055, bombe=.030, nerv=lambda x, v: -.012*math.exp(-((abs(v)-.0)/.45)**6)*float(I_(x, (1.0, 1.2, 1.6, 1.7), (0, 1, 1, 0))), vn=[-.5, -.42, .42, .5],
    w0=.93, w1=.27, dw0=.19, dw1=.08, l0=-1.68, l1=-1.42, dl0=.06, dl1=.04, gp=.016, vt=(.07, .885), vitres=[(.65, .20, -.43, -.44), (-.52, -.515, -1.50, -1.36)], mont='car', joint=.0075, jointm='ano', lis=None, gout='ano', pb=(.925, .05, .945), pl=(.90, .08, .93),
    PAV=[(.20, -.02), (.5, .0), (.60, .010), (.68, 0)], PAR=[(.25, 0), (.6, .008), (.85, 0)], zav=[.22, .40, .52, .60, .65, .68], zar=[.28, .45, .58, .70, .80, .855], sieg='asb', assise=.30, siege=.02, banq=-.80, plage=(-1.62, -1.15),
    portes=[(0, 0, [(.80, .235), (.805, .45), (.77, .70), (.745, .862)]), (0, 0, [(-.475, .235), (-.485, .5), (-.475, .885)]), (0, 0, [(.80, .235), (.3, .231), (-.475, .235)])], poi=(-.36,), poim='ano', zp=.775, bag=(.455, .045, 'agr'), retro=(.60, .10), retrom='ano', ant=.0, det=det_r5)
# ------------------------------------------------------------------ la camionnette de livraison
def det_van(a):
    f, r = a.FA, a.FR
    bande(f, -.78, .78, .66, .86, 'apl', .003, 21); [LOIN or bande(f, -.46, .46, z, z+.014, 'ano', .010, 13, 2) for z in np.linspace(.685, .825, 5)]
    for s in S2:
        q = sorted((s*.50, s*.755)); bande(f, *q, .675, .845, 'aph', .012, 7, 4); cadre(f, *q, .675, .845, .009, 'ano', .012); LOIN or [trait([f(s*y, z, .0135) for z in (.685, .76, .835)], .0016, 'aal') for y in np.arange(.525, .75, .028)]
        bande(f, *sorted((s*.62, s*.80)), .585, .635, 'aor', .006, 5, 2); [bande(r, *sorted((s*.80, s*.885)), z0, z1, m, .010, 3, 2, vers=(-1, 0, 0)) for z0, z1, m in ((.66, .80, 'afr'), (.803, .86, 'aph'), (.863, .96, 'aor'))]
        for z in (.70, 1.25, 1.70): B(a.XR-.012, a.XR+.03, s*.865-.02, s*.865+.02, z-.05, z+.05, 'ano')
    immat(lambda y, z, e=0: (a.XR-.004, 0, z), .60, 'ajn', '4170 NP 75', -1); immat(lambda y, z, e=0: (f(0, .44)[0]+.076, 0, z), .44, 'apb', '4170 NP 75', 1)
    pare_choc(a, 1, [(-.05, .565), (.02, .570), (.055, .555), (.062, .52), (.062, .36), (.045, .32), (0, .29), (-.06, .28)], 'apl', a.AV+a.RA+.02); pare_choc(a, -1, [(-.05, .520), (.05, .525), (.070, .505), (.070, .40), (.05, .375), (-.06, .37)], 'apl', a.XR+.25)
    trait([r(0, z, .002) for z in (.53, .8, .99)], .004); trait([a.PL(t, 0, .003) for t in LS(0, 1, 5)], .006); B(a.XR-.05, a.XR+.01, .06, .12, .86, .98, 'ano', .006); trait([a.cap(.05, v, .001) for v in LS(-.92, .92, 13)])
    # le rail et la coupe de la porte coulissante (à droite) ; le bandeau
    s = -1; trait([(x, s*(a.FL(x, .80)+.003), .82) for x in LS(-.35, -1.95, 9)], .010, 'ano'); trait([tuple(A_(a.GL(-.38, t, .002))*(1, s, 1)) for t in LS(0, .93, 6)], .004)
MURV = 1.0
QVAN = dict(R=.325, RA=.385, AV=1.42, AR=-1.38, voie=.80, aile=.010, XF=2.17, bn=.06, dn=.14, pn=8., XR=-2.17, br=.010, dr=.055, pr=16., libre=(),
    W=[(-2.17, .905), (-1.6, .915), (0, .92), (1.2, .918), (1.7, .905), (2.05, .875), (2.17, .85)], SEC=[(.18, .06), (.35, .02), (.50, .003), (.70, .0), (.90, .004), (1.05, .012)], bas=lambda x: float(I_(x, (-2.1, -1.9, 1.8, 2.1), (.38, .30, .29, .33))), basm='apl', arche='apl',
    ZT=[(-2.17, 1.0), (0, 1.0), (1.2, 1.0), (1.62, .985), (1.95, .915), (2.17, .865)], ZR=[(-2.2, 1.955), (-1.8, 1.975), (0, 1.985), (.75, 1.96), (1.05, 1.90)], YR=[(-2.2, .82), (0, .835), (.8, .80), (1.05, .775)], toit=.055, bombe=.035, nerv=lambda x, v: 0, vn=[],
    w0=1.70, w1=.93, dw0=.20, dw1=.08, l0=-2.150, l1=-2.115, dl0=.050, dl1=.045, gp=.02, vt=(.05, .80), vitres=[(1.36, .80, .47, .47)], mont='car', joint=.0085, jointm='ano', lis=None, gout='car', pb=(.92, .05, .93), pl=(.86, .16, .72),
    PAV=[(.28, -.03), (.55, .0), (.75, .014), (.865, 0)], PAR=[(.3, 0), (1.0, 0)], zav=[.30, .46, .60, .72, .81, .865], zar=[.38, .55, .72, .88, 1.0], sieg='asi', assise=.52, siege=.74, banq=.30, plage=None,
    portes=[(0, 0, [(1.02, .62), (1.13, .82), (1.40, .92), (1.44, .99)]), (0, 0, [(.40, .32), (.395, .6), (.40, 1.0)]), (0, 0, [(.40, .32), (.8, .318), (1.0, .32)])], poi=(.52,), poim='ano', zp=.90, bag=(.60, .035, 'apl'), retro=(1.28, .10), retrom='ano', ant=.6, det=det_van)
# ------------------------------------------------------------------ la 4L : la calandre large, les phares ronds, le hayon droit
def det_r4(a):
    f, r = a.FA, a.FR
    bande(f, -.60, .60, .585, .80, 'apl', .006, 21, 4); cadre(f, -.60, .60, .585, .80, .010, 'aal', .012, 14); [LOIN or bande(f, -.36, .36, z, z+.012, 'aal', .012, 13, 2) for z in np.linspace(.615, .76, 6)]
    for s in S2:
        p = f(s*.475, .692, .0); rond(p[0]+.004, s*.475, .692, 1, [(.098, -.02), (.100, .010), (.092, .022)], 'ach', 26); rond(p[0]+.004, s*.475, .692, 1, [(.092, .012), (.066, .030), (.033, .039), (0, .042)], 'aph', 24)
        rond(f(s*.56, .50)[0], s*.58, .50, 1, [(.036, -.02), (.036, .018), (0, .026)], 'aor', 14)
        for z, h, m in ((.70, .045, 'aor'), (.60, .055, 'afr')): rond(r(s*.60, z)[0]+.004, s*.625, z, -1, [(h, -.02), (h, .018), (h*.7, .028), (0, .032)], m, 16)
        [trait([(x, s*(a.FL(x, z)+.0012), z) for x, z in L_], k=1) for L_ in ([(.72, .74), (.86, .74)], [(.72, .77), (.86, .77)], [(.72, .80), (.86, .80)])]
        LOIN or trait([tuple(A_(a.GL(x, t, .004))*(1, s, 1)) for x, t in ((.02, .08), (.02, .5), (.02, .88))], .006, 'aal')
    immat(lambda y, z, e=0: r(y, z, .006), .62, 'ajn', '327 DHV 75', -1); immat(lambda y, z, e=0: (f(0, .40)[0]+.068, 0, z), .40, 'apb', '327 DHV 75', 1)
    for k, xb in ((1, a.AV+a.RA+.05), (-1, a.AR-a.RA-.05)): z = .40 if k > 0 else .44; pare_choc(a, k, [(0, z+.062), (.040, z+.058), (.056, z+.03), (.060, z), (.056, z-.03), (.040, z-.058), (0, z-.062)], 'aal', xb); LOIN or [B((a.XF if k > 0 else a.XR)+k*.045, (a.XF if k > 0 else a.XR)+k*.085, s*.36-.02, s*.36+.02, z-.09, z+.10, 'ano', .008) for s in S2]
    trait([a.cap(.03, v, .001) for v in LS(-.93, .93, 13)]); [trait([a.cap(u, s*.84, .001) for u in (.03, .35, .7, .97)]) for s in S2]
    trait([r(y, z, .001) for y, z in ((-.62, .52), (-.655, .80), (-.655, .98))]); trait([r(y, z, .001) for y, z in ((.62, .52), (.655, .80), (.655, .98))]); trait([r(y, .52, .001) for y in LS(-.62, .62, 9)]); B(a.XR-.035, a.XR, -.06, .06, .86, .885, 'aal')
QR4 = dict(R=.300, RA=.345, AV=1.17, AR=-1.24, voie=.67, aile=.016, XF=1.78, bn=.045, dn=.11, pn=6., XR=-1.80, br=.02, dr=.08, pr=9., libre=(),
    W=[(-1.80, .69), (-1.4, .725), (-1., .738), (0, .742), (.8, .735), (1.3, .71), (1.65, .68), (1.78, .665)], SEC=[(.18, .06), (.30, .025), (.45, .006), (.60, .0), (.75, .004), (.90, .018), (1.02, .038)], bas=lambda x: float(I_(x, (-1.75, -1.5, 1.4, 1.7), (.34, .27, .26, .34))), basm='car', arche=None,
    ZT=[(-1.80, .985), (-1.4, 1.0), (0, .995), (.7, .985), (1.0, .955), (1.5, .905), (1.70, .865), (1.78, .835)], ZR=[(-1.6, 1.44), (-1.3, 1.515), (-.6, 1.545), (0, 1.545), (.3, 1.52), (.5, 1.48)], YR=[(-1.6, .555), (-.6, .585), (.3, .572), (.5, .56)], toit=.055, bombe=.030, nerv=lambda x, v: .008*math.exp(-((abs(v)-.30)/.03)**2)*float(I_(x, (.95, 1.05, 1.6, 1.7), (0, 1, 1, 0))), vn=[-.33, -.30, -.27, .27, .30, .33],
    w0=.84, w1=.40, dw0=.12, dw1=.05, l0=-1.755, l1=-1.60, dl0=.03, dl1=.03, gp=.008, vt=(.08, .86), vitres=[(.64, .375, -.225, -.235), (-.305, -.31, -.985, -.96), (-1.055, -1.03, -1.55, -1.475)], mont='car', joint=.0085, jointm='ano', lis=None, gout='car', pb=(.925, .08, .91), pl=(.86, .14, .86),
    PAV=[(.30, -.03), (.5, .0), (.80, .006), (.835, 0)], PAR=[(.3, 0), (.6, .008), (.98, 0)], zav=[.34, .46, .56, .66, .76, .835], zar=[.35, .48, .60, .74, .88, .985], sieg='asi', assise=.36, siege=.0, banq=-.85, plage=None,
    portes=[(0, 0, [(.70, .27), (.705, .5), (.70, .8), (.69, .985)]), (0, 0, [(-.27, .27), (-.275, .5), (-.27, .995)]), (0, 0, [(-.90, .55), (-.97, .75), (-1.02, .88), (-1.02, 1.0)]), (0, 0, [(.70, .27), (0, .266), (-.80, .276)])], poi=(-.14, -.90), poim='aal', zp=.87, bag=None, retro=(.60, .10), retrom='aal', ant=.0, det=det_r4)
# ------------------------------------------------------------------ la gendarmerie : les lettres blanches, le gyrophare bleu (une pièce de plus, « …x »)
def gend(nom, q):
    global A; auto(nom, q) if 0 else None; a = A; a.plus = 1; v = nom == 'avan'
    def flanc(mot, x0, z0, h, ep, s): ecrit(mot, lambda u, w, e=0: (x0-s*u, s*(a.FL(x0-s*u, z0+w)+.007), z0+w), h, 'abn', ep)
    for s in S2:
        if v: ecrit('GENDARMERIE', lambda u, w, e=0: tuple(A_(a.GL(-.85-s*u, .42+w/.96, .015))*(1, s, 1)), .22, 'abn', .013)
        else: flanc('GENDARMERIE', -.13 if 0 else -.27, .665, .105, .008, s)
    if v: f = lambda u, w, e=0: (lambda x: (x, u, a.H(x, u/.8)+.005))(1.98-(w*-1 if 0 else -w)*-1); ecrit('GENDARMERIE', lambda u, w, e=0: (lambda x: (x, u, float(a.H(x, u/.85))+.005))(1.84-w), .085, 'abn', .007)
    else: ecrit('GENDARMERIE', lambda u, w, e=0: (lambda x: (x, u, float(a.H(x, u/.7))+.006))(1.30-w), .10, 'abn', .007)
    x = .55 if v else .02; z = float(a.fZR(x, 0))-.004; lathe(x, 0, z, [(.075, 0), (.078, .018), (.066, .026)], 'ano', F3(20, 12, 8), L=9); lathe(x, 0, z, [(.064, .024), (.062, .10), (.048, .135), (.02, .148), (0, .150)], 'agy', F3(22, 14, 8), L=9)
    a.plus = 0
SPEC = dict(acar='car_caisse', aben='benne_corps', amot='moto_corps', amob='mob_corps', avel='velo_corps')
MODELES = dict(avel=(dict(AV=.52, AR=-.50, voie=1, R=.325), .325, 0, 0, None), amot=(dict(AV=.75, AR=-.73, voie=1, R=.33), .33, 0, 0, None), amob=(dict(AV=.56, AR=-.54, voie=1, R=.3), .3, 0, 0, None), aben=(dict(AV=3.20, AR=-2.05, voie=1.14, R=.5), .5, .28, 0, None), acar=(dict(AV=2.95, AR=-2.62, voie=1.19, R=.5), .5, .28, 0, None), ar4=(QR4, .300, .140, .185, enj_chrome), a2cv=(Q2CV, .310, .130, .195, enj_chrome), ar5=(QR5, .272, .160, .165, enj_trous), avan=(QVAN, .325, .190, .190, enj_chrome), a205=(Q205, .283, .165, .170, enj_trous), acab=(Q205C, .283, .165, .175, enj_alu), acou=(QCOU, .315, .240, .205, enj_alu), a505=(Q505, .312, .185, .185, enj_chrome))
# ------------------------------------------------------------------ le car de la gendarmerie, bâti avec les outils de l'autobus
mat('cav', '#142c56', .25, .4); mat('cbac', '#2c5a34', .25, .6)
_S = open(_I+'/bus.py').read(); _S = _S[:_S.index("def caisse():")]+_S[_S.index("def roue():"):_S.index("def porte(nom")]
for a_, b_ in (("'vert'", "'car'"), ("'vertf'", "'cav'"), ("'creme'", "'abn'"), ("N('roue')", "'x'")): _S = _S.replace(a_, b_)
BUS = dict(__file__=_I+'/bus.py', __name__='bus'); exec(_S, BUS); BUS.update(G=G, ecrit=ecrit); [exec(open(_I+'/'+f_+'.py').read(), BUS) for f_ in ('car_gend', 'benne', 'motos')]
def car(n='acar', f='car_caisse'):
    global A; BUS.update(LOIN=LOIN, FIN_=not LOIN and not MOB); ecrit.__globals__['LOIN'] = LOIN; A = NS(nom=n); BUS[f](); A = NS(nom=n, roue=1); f in ('moto_corps', 'mob_corps', 'velo_corps') or BUS['roue'](); f == 'velo_corps' and (BUS['velo_roue'](), A.__dict__.update(roue='p'), BUS['velo_pedalier']()); G.objs.pop('x', 0); G.objs.pop('x_l', 0); A = None
def tout(loin):
    global LOIN; LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.
    for n, (q, R, l, J, e) in MODELES.items():
        if n in SPEC: (not SEUL or n in SEUL) and car(n, SPEC[n]); continue
        if not SEUL or n in SEUL: auto(n, q); n in ('ar4', 'avan') and gend(n, q); roue(n, R, l, J, e)
SEUL = [q for q in os.environ.get('AUTO', '').split(',') if q]
def vue(chemin, noms, teintes, cam, cible, fov, res=(1300, 800)):   # un vrai petit studio : laque, chrome, vitres claires
    import mathutils; scene(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value = (.70, .80, .95, 1); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .75; sc = bpy.context.scene; ms = {}
    def mt(k, t):
        if (k, t) in ms: return ms[k, t]
        M = sculpt.MAT[k]; b = bpy.data.materials.new('x'); b.use_nodes = True; p = b.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*(sculpt.lin(t) if k == 'car' else M['c']), 1); p.inputs['Roughness'].default_value = M['rough']; p.inputs['Metallic'].default_value = M['metal']
        if k == 'avi': p.inputs['Alpha'].default_value = .30
        ms[k, t] = b; return b
    def met(n, t, T): V, N_, U, Mi, F = sculpt._maillage(n); me = bpy.data.meshes.new(n); me.from_pydata(V.tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); me.normals_split_custom_set_from_vertices(N_.tolist()); L = list(sculpt.MAT); mi = Mi[F[:, 0]]; vu = sorted(set(mi.tolist())); [me.materials.append(mt(L[q], t)) for q in vu]; me.polygons.foreach_set('material_index', np.array([vu.index(q) for q in mi.tolist()], 'i4')); o = bpy.data.objects.new(n, me); o.matrix_world = T; sc.collection.objects.link(o)
    for i, (n, t) in enumerate(zip(noms, teintes)):
        q = MODELES[n][0]; T = mathutils.Matrix.Translation((0, -2.4*i, 0)); [met(p+n+z, t, T) if N(p+n+z) in G.objs or p+n+z in G.objs else None for p, z in (('m_', ''), ('m_', 'o'), ('m_', 'n'), ('verre_', ''), *((('m_', 'x'),) if t == '#1d3f78' and n in ('ar4', 'avan') else ()))]
        for x in (q['AV'], q['AR']) if n not in ('amot', 'amob', 'avel') else ():
            for s in S2: met('m_'+n+'r', t, T @ mathutils.Matrix.Translation((x, s*(q['voie']-MODELES[n][2]/2+.04), q['R'])) @ mathutils.Matrix.Rotation(pi if s > 0 else 0, 4, 'Z'))
        n == 'avel' and ([met('m_avelr', t, T @ mathutils.Matrix.Translation((x, 0, .325))) for x in (.52, -.50)], met('m_avelp', t, T @ mathutils.Matrix.Translation((-.06, 0, .275))))
    bpy.ops.mesh.primitive_plane_add(size=60); b = bpy.data.materials.new('sol'); b.use_nodes = True; b.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.17, .17, .18, 1); bpy.context.object.data.materials.append(b)
    s = bpy.data.lights.new('s', 'SUN'); s.energy = 3; s.angle = .05; so = bpy.data.objects.new('s', s); so.rotation_euler = (.75, .35, .5); sc.collection.objects.link(so); c = bpy.data.cameras.new('c'); c.angle = math.radians(fov); co = bpy.data.objects.new('c', c); co.location = cam; co.rotation_euler = (mathutils.Vector(cible)-mathutils.Vector(cam)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(co); sc.camera = co
    sc.render.resolution_x, sc.render.resolution_y = res; sc.cycles.samples = 20; sc.cycles.max_bounces = 5; sc.cycles.use_denoising = False; sc.render.image_settings.file_format = 'JPEG'; sc.render.filepath = chemin; bpy.ops.render.render(write_still=True)
if 'vue' in sys.argv: tout(False); print({n: sum(len(t[1]) for t in G.objs[n]) for n in G.objs}); vue(os.environ['IMG'], os.environ['AUTO'].split(','), os.environ['TEINTE'].split(','), *eval(os.environ['CAM'])); sys.exit()
tout(False); tout(True)
_ec = ecrire
def ecrire(f, objs, extra):   # u = métal, v = poli
    K = A_([(q['metal'], 1-q['rough']) for q in MAT.values()], float); [K.__setitem__((list(MAT).index(k), 0), v) for k, v in (('aph', .30), ('afr', .36), ('ata2', .42), ('agy', .42))]   # .30, .36, .42 : ce qui s'allume le soir
    for D in objs.values(): D['U'] = K[D['M']]
    _ec(f, objs, extra)
if __name__ == '__main__': finition('autos', sols={n: None for n in G.objs if n.replace('_l', '').endswith('r') or n.startswith('m_avelp') or n.startswith('m_acoun') or n.startswith('verre')}, r_l=.05, clair=.16)

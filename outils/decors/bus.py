# L'autobus parisien de 1990 : le Renault SC10 vert et crème — caisse, vitres, portes, roues, et tout l'intérieur vu à travers les vitres
#   python bus.py <dossier> [échantillons] [leger|compte|apercu]     L'avant est vers +x, le trottoir (les portes) vers -y ; dans Q : (x, côté droit positif, hauteur)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c in dict(vert='#1f6a45', vertf='#174f34', creme='#f1e8cb', alu='#b9bcb8', chrome='#d2d5d2', gomme='#1d1c1b', noir='#141414', chassis='#23231f', jante='#a9aca6', jantef='#6d706b', rouge='#b8231e', orange='#e06a1c', phare='#fbf1d6', plaque='#f4f2e8', formica='#e3d6b4', formica2='#cdbd95', plafond='#fbf7ea', lino='#77766c', lino2='#5c5b53', skai='#1f5a43', skai2='#2c6f55', skaib='#6d3f24', inox='#c9ccc9', gris='#8b8d88', bord='#3a3a37', rideau='#6a6f58', bois='#7a5434', blanc='#f3f1e8', jaune='#ecc02c', bleu='#2c5a94').items(): mat(n, c)
W, X0, X1, HB, HC, HT = 1.25, -5.2, 5.2, .33, 1.36, 2.90; RAV, RAR = 2.95, -2.62
Q = lambda x, s, h: (x, -s, h); S_ = lambda *q: F3(*q)
T_ = lambda L, r, m, s=8, k=0: (lisr([Q(*q) for q in L], r, m, F3(s, max(5, s-3), 4), F3(k, max(2, k//2), 2)) if k else tube([Q(*q) for q in L], r, m, F3(s, max(5, s-3), 4), L=9))
B = lambda x0, x1, s0, s1, h0, h1, m, b=.008: bx(min(x0, x1), max(x0, x1), -max(s0, s1), -min(s0, s1), h0, h1, m, 0 if LOIN else b, L=9)
_eh, _ew = [.33, .45, .62, 1.36, 2.42, 2.54, 2.64, 2.72, 2.79, 2.84, 2.875, 2.90], [.05, .012, 0, 0, .045, .060, .095, .15, .24, .38, .62, 1.0]
ew = lambda h: np.interp(h, _eh, _ew); ex_ = lambda h: np.interp(h, _eh, [.05, .02, 0, 0, .0, .004, .015, .035, .065, .10, .135, .16])
flanc = lambda sg: lambda u, h, d=0: Q(u, sg*(W-ew(h)-d), h)
def bout(sg):   # la face avant (sg 1) ou arrière (-1) : v va de -1 (gauche) à 1 (droite), les coins sont arrondis
    n = 4.4 if sg > 0 else 6.; nez = (lambda h: 5.56-ex_(h)-.15*max(0, h-1.25)/1.3) if sg > 0 else (lambda h: 5.50-ex_(h)-.07*max(0, h-1.4)/1.2)
    return lambda v, h, d=0: Q(sg*(5.2+(nez(h)-d-5.2)*max(0, 1-abs(v)**n)**(1/n)), v*(W-ew(h)-d), h)
VB = np.array([-1, -.995, -.98, -.95, -.90, -.82, -.70, -.45, -.2, 0, .2, .45, .70, .82, .90, .95, .98, .995, 1])
def coul(h, sg=None): return 'vert' if h < HC else 'creme'
def tour_(u0, u1, h0, h1, r, k=6):   # un rectangle aux coins ronds
    k = F3(k, 4, 2); O = []
    for cu, ch, a0 in ((u1-r[0], h0+r[1], -pi/2), (u1-r[0], h1-r[1], 0), (u0+r[0], h1-r[1], pi/2), (u0+r[0], h0+r[1], pi)): O += [(cu+r[0]*math.cos(a0+t), ch+r[1]*math.sin(a0+t)) for t in np.linspace(0, pi/2, k)]
    return O
def fin_(O, pas):   # on redécoupe les longs côtés, pour suivre le galbe
    R = []
    for a, b in zip(O, O[1:]+O[:1]): n = max(1, int(max(abs(b[0]-a[0])/pas[0], abs(b[1]-a[1])/pas[1]))); R += [(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n) for i in range(n)]
    return R
def peau_(f, U, H, trous, col, d=0, sens=1):   # la tôle : une grille, percée des baies ; les coins des baies sont remplis en rond
    U = np.unique(np.round(np.r_[U, [q for t in trous for q in t[:2]]], 5)); H = np.unique(np.round(np.r_[H, [q for t in trous for q in t[2:4]]], 5)); U = U[(U >= U.min())]; V = [f(u, h, d) for h in H for u in U]; nu = len(U); F = {}
    for j in range(len(H)-1):
        for i in range(nu-1):
            u, h = (U[i]+U[i+1])/2, (H[j]+H[j+1])/2
            if any(a < u < b and c < h < e for a, b, c, e, *_ in trous): continue
            q = [j*nu+i, j*nu+i+1, (j+1)*nu+i+1, (j+1)*nu+i]; F.setdefault(col(h), []).append(q if sens > 0 else q[::-1])
    for m, q in F.items(): G.add(V, [np.array(q)], m, L=9)
    for a, b, c, e, r, *_ in trous:
        if r is None or LOIN: continue
        O = tour_(a, b, c, e, r); k = len(O)//4
        for (u, h), P_ in zip(((b, c), (b, e), (a, e), (a, c)), (O[:k], O[k:2*k], O[2*k:3*k], O[3*k:])): p = [f(u, h, d)]+[f(*q, d) for q in P_]; t = [[0, i+1, i+2] for i in range(len(P_)-1)]; G.add(p, [np.array(t if sens < 0 else [q[::-1] for q in t])], col((h+(e if h == c else c)*.05)/1.05), L=9)
def baie(f, t, pas, ep=.07, coulisse=False, m='gomme'):   # le joint de caoutchouc, le tableau, la vitre (à part), le cadre coulissant
    a, b, c, e, r = t[:5]; O = fin_(tour_(a, b, c, e, r) if not LOIN else [(b, c), (b, e), (a, e), (a, c)], pas); j = lambda d: [f(*q, d) for q in O]; J = j(-.004); LOIN or tube(J+J[:2], .015, m, F3(6, 5, 4), L=9); nappe([j(-.002), j(ep)], m if LOIN else 'bord', ferme=True, double=True, L=9)
    nu = max(1, int((b-a)/pas[0])); nh = max(1, int((e-c)/pas[1])); VERRE.append([[f(a+(b-a)*i/nu, c+(e-c)*k/nh, .018) for i in range(nu+1)] for k in range(nh+1)])
    if coulisse and not LOIN:
        h = c+(e-c)*.66; w = (b-a); T = lambda A, r_, m_: tube([f(u, h_, .022) for u, h_ in A], r_, m_, 5, L=9); T([(a+.01, h), (b-.01, h)], .013, 'alu'); T([(a+w*.5, h), (a+w*.5, e-.01)], .012, 'alu'); T([(a+.03, h+.02), (a+.03, e-.03)], .008, 'alu'); T([(b-.03, h+.02), (b-.03, e-.03)], .008, 'alu'); T([(a+.02, e-.018), (b-.02, e-.018)], .008, 'alu'); [T([(a+w*k, h+.10), (a+w*k, h+.17)], .009, 'chrome') for k in (.46, .54)]
RF = (.07, .07); VD = [(2.70, 3.86, 1.46, 2.40, RF), (1.46, 2.60, 1.46, 2.40, RF), (.50, 1.36, 1.46, 2.40, RF), (-2.27, -1.13, 1.46, 2.40, RF), (-3.51, -2.37, 1.46, 2.40, RF), (-4.98, -3.61, 1.46, 2.40, RF)]
VG = [(4.12, 5.08, 1.26, 2.36, RF), (2.70, 3.98, 1.46, 2.40, RF), (1.46, 2.60, 1.46, 2.40, RF), (.22, 1.36, 1.46, 2.40, RF), (-1.02, .12, 1.46, 2.40, RF), (-2.27, -1.12, 1.46, 2.40, RF), (-3.51, -2.37, 1.46, 2.40, RF), (-4.98, -3.61, 1.46, 2.40, RF)]
PORTES = [(-.92, .38), (4.02, 5.06)]; HP0, HP1 = .36, 2.42
def arche(sg, x):   # le passage de roue, sa lèvre, son logement
    f = flanc(sg); r = .60; A = np.linspace(0, pi, F3(25, 15, 9)); C = [(x+r*math.cos(a), .50+r*math.sin(a)) for a in A]; O = [(x+.66*math.cos(a) if abs(math.cos(a)) < 1 else x+.66*math.cos(a), 1.16) for a in A]; O = [(x-(-.66 if c[0] >= x else .66) if abs(c[0]-x) > .598 else c[0], 1.16) for c in C]
    nappe([[f(*q) for q in C], [f(q[0], 1.16) for q in C]], 'vert', vers=(0, -sg, 0), L=9)
    for s in S2: nappe([[f(x+s*.60, h) for h in (HB, .5, .8, 1.16)], [f(x+s*.66, h) for h in (HB, .5, .8, 1.16)]], 'vert', vers=(0, -sg, 0), L=9)
    P_ = [(x+r, HB)]+C+[(x-r, HB)]; tube([f(*q, -.006) for q in P_], .016, 'vertf', F3(7, 5, 4), L=9); nappe([[f(*q, .005) for q in P_], [Q(q[0], sg*.72, q[1]) for q in P_]], 'noir', double=True, L=9); G.add([Q(q[0], sg*.72, q[1]) for q in P_], [np.arange(len(P_))[None]], 'noir', L=9); G.add([Q(q[0], sg*.72, q[1]) for q in P_][::-1], [np.arange(len(P_))[None]], 'noir', L=9)
def caisse():
    global VERRE
    VERRE = []; G.objet(N('caisse')); H = [HB, .45, .62, 1.0, 1.16, HC, 1.9, 2.42, 2.48, 2.54, 2.60, 2.64, 2.68, 2.72, 2.76, 2.79, 2.82, 2.84, 2.86, 2.875, 2.89, 2.90]; H = H if not LOIN else [HB, .62, 1.16, HC, 2.42, 2.60, 2.72, 2.82, 2.90]
    for sg, V in ((1, VD), (-1, VG)):
        P_ = [(a, b, HP0, HP1, (.05, .05)) for a, b in PORTES] if sg > 0 else []; A = [(x-.66, x+.66, HB-.01, 1.16, None) for x in (RAV, RAR)]; f = flanc(sg)
        peau_(f, np.linspace(X0, X1, F3(24, 12, 5)), H, V+P_+A, coul, sens=sg); [arche(sg, x) for x in (RAV, RAR)]; [baie(f, t, (.6, .45), coulisse=t[0] < 4) for t in V]
        for a, b in PORTES if sg > 0 else []: O = [(b, HP0), (b, HP1), (a, HP1), (a, HP0)]; nappe([[f(*q, d) for q in O] for d in (0, .10)], 'alu', double=True, L=9); tube([f(*q, -.004) for q in O], .013, 'gomme', F3(6, 5, 4), L=9)
        # les joncs d'aluminium, les joints de tôle, les rivets, les trappes
        X = [X0]; E = sorted([(x-.66, x+.66) for x in (RAV, RAR)]+(PORTES if sg > 0 else []))
        def jonc(h, r, m, coupe): a = X0; [tube([f(a, h, -r*.3), f(u, h, -r*.3)], r, m, F3(6, 5, 4), L=9) if u > a+.02 else None for a, u in zip([X0]+[b for _, b in coupe], [a for a, _ in coupe]+[X1])]
        jonc(HC, .014, 'alu', PORTES if sg > 0 else []); jonc(.62, .012, 'alu', E); jonc(HB+.01, .014, 'noir', E); jonc(2.475, .014, 'alu', [])
        if not LOIN:
            for x in (-4.4, -3.45, -1.62, -.98, .62, 1.5, 2.1, 3.8) if sg > 0 else (-4.6, -3.45, -1.7, -.6, .5, 1.5, 2.1, 3.9): T_([(x, sg*(W+.001-ew(h)), h) for h in (HB+.02, .62, 1.0, HC-.01)], .0035, 'vertf', 4)
            for x in np.arange(-5.1, 5.15, .16): (not any(a-.02 < x < b+.02 for a, b in (PORTES if sg > 0 else []))) and (FIN_ and boule(*f(x, HC-.035, -.001), .006, 'vertf', nu=5, nv=3))
            for x0, x1, h0, h1 in ((-1.55, -1.05, .66, 1.10), (.7, 1.42, .66, 1.16)) if sg > 0 else ((-1.6, -.7, .66, 1.16), (-.5, .4, .66, 1.16), (.6, 1.4, .66, 1.16)): O = fin_(tour_(x0, x1, h0, h1, (.03, .03), 4), (9, 9)); J = [f(*q, -.002) for q in O]; tube(J+J[:2], .0045, 'vertf', 4, L=9); [B((x0+x1)/2-.05, (x0+x1)/2+.05, sg*W, sg*(W+.012), h, h+.025, 'chrome', .004) for h in (h1-.08,)]
            O = [(sg*x_) for x_ in (0,)]; [T_([(-4.98+.0*i, sg*(W+.004), .68+.045*i), (-3.55, sg*(W+.004), .68+.045*i)], .010, 'vertf', 4) for i in range(11)]   # les ouïes du moteur
        B(3.98 if sg < 0 else 3.90, 3.98+(.05 if sg < 0 else .0), sg*W, sg*(W+.012), 1.16, 1.20, 'orange', .004); B(-1.02, -.97, sg*W, sg*(W+.012), .86, .90, 'orange', .004)   # les répétiteurs
        LOIN or [T_([(X0+.02, sg*(W-ew(2.56)+.012), 2.56), (X1-.02, sg*(W-ew(2.56)+.012), 2.56)], .011, 'creme', 5)]
    # ------- la face
    f = bout(1); PB = [(.018, .955, 1.30, 2.30, (.06, .10)), (-.955, -.018, 1.30, 2.30, (.06, .10))]; GI = (-.80, .80, 2.40, 2.70, (.03, .03)); peau_(f, VB, H, PB+[GI], coul, sens=-1); [baie(f, t, (.12, .3)) for t in PB]
    O = fin_(tour_(*GI[:4], GI[4]), (.2, 9)); J = [f(*q, -.004) for q in O]; tube(J+J[:2], .012, 'gomme', F3(6, 5, 4), L=9); B(5.10, 5.28, -.98, .98, 2.38, 2.70, 'noir', 0); nappe([[f(*q, 0) for q in O], [(5.27, *f(*q, 0)[1:]) for q in O]], 'noir', ferme=True, double=True, L=9)
    V_ = lambda h, r, m, v0=-.999, v1=.999: tube([f(v, h, -r*.3) for v in VB if v0 <= v <= v1], r, m, F3(7, 5, 4), L=9); V_(HC-.10, .014, 'alu')
    prof = [(0, .30), (-.075, .32), (-.095, .38), (-.095, .50), (-.075, .56), (0, .575)]; nappe([[f(v, h, d) for v in VB] for d, h in prof], 'alu', vers=(1, 0, 0), L=9); V_(.44, .016, 'gomme'); LOIN or [V_(h, .006, 'gris') for h in (.40, .48)]
    for s in S2:   # les phares jumelés dans leur cuvette, les clignotants, les antibrouillards
        O = [f(v*s, h, -.006) for v, h in fin_(tour_(.50, .885, .70, .90, (.05, .06)), (.08, 9))]; tube(O+O[:2], .012, 'chrome', F3(7, 5, 4), L=9)
        for v in (.60, .775):
            c = f(v*s, .80, -.004)
            with G.at(c[0]-.03, c[1], c[2], ry=pi/2): lathe(0, 0, 0, [(.092, 0), (.094, .030), (.084, .038), (.078, .030)], 'chrome', S_(24, 14, 8), L=9, ferme=False)
        B(5.40, 5.60 if 0 else 5.475, s*.98, s*1.125, 1.02, 1.09, 'orange', .012); LOIN or B(5.585, 5.665, s*.50, s*.66, .33, .40, 'phare', .015)
    # la calandre étroite, le losange, le numéro, la plaque, les essuie-glaces, les poignées, le rétroviseur à bras
    LOIN or [tube([f(v, h, -.004) for v in np.linspace(-.40, .40, 7)], .008, 'vertf', 5, L=9) for h in np.linspace(.66, .94, 9)]
    lo = lambda k, d: [(5.565+d, -k*.055*a, 1.085+k*.075*b) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0))]; L1, L2 = lo(1, .012), lo(.55, .012); G.add(L1+L2+lo(1, -.02), [np.array([[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]), np.array([[i, 8+i, 8+(i+1) % 4, (i+1) % 4] for i in range(4)])], 'chrome', L=9); G.add((L1+L2)[::-1]+[], [np.array([[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)])], 'chrome', L=9)
    for s in S2:
        T_([(5.60, s*.52, 1.265), (5.585, s*.14, 1.62), (5.575, s*.10, 1.70)], .008, 'noir', 5, 2); T_([(5.590, s*.13, 1.36), (5.555, s*.105, 1.98)], .009, 'gomme', 5); boule(5.575, -s*.52, 1.262, .026, 'noir', nu=8, nv=5)
        T_([(5.36, s*1.02, 2.42), (5.62, s*1.22, 2.46), (5.70, s*1.36, 2.36), (5.70, s*1.36, 1.90)], .013, 'noir', 7, 4)
        with G.at(*Q(5.71, s*1.36, 2.08), rz=s*.35): bx(-.035, .035, -.10, .10, -.21, .21, 'noir', .03 if not LOIN else 0, L=9); bx(-.040, -.034, -.082, .082, -.185, .185, 'chrome', 0, L=9)
        LOIN or T_([(5.545, s*.36, 1.18), (5.60, s*.36, 1.18), (5.60, s*.62, 1.18), (5.52, s*.62, 1.18)], .010, 'chrome', 6, 2)
    # ------- l'arrière
    f = bout(-1); LU = (-.80, .80, 1.62, 2.34, (.07, .08)); G2 = (-.27, .27, 2.42, 2.64, (.02, .02)); peau_(f, VB, H, [LU, G2], coul, sens=1); baie(f, LU, (.2, .4)); B(-5.38, -5.20, -.36, .36, 2.40, 2.66, 'noir', 0); O = fin_(tour_(*G2[:4], G2[4]), (.2, 9)); J = [f(*q, -.004) for q in O]; tube(J+J[:2], .010, 'gomme', F3(6, 5, 4), L=9)
    V_ = lambda h, r, m: tube([f(v, h, -r*.3) for v in VB if abs(v) < .9999], r, m, F3(7, 5, 4), L=9); V_(HC, .014, 'alu'); nappe([[f(v, h, d) for v in VB] for d, h in prof], 'alu', vers=(-1, 0, 0), L=9); V_(.44, .016, 'gomme')
    if not LOIN: [tube([f(v, h, -.004) for v in np.linspace(-.66, .66, 7)], .011, 'vertf', 5, L=9) for h in np.linspace(.64, 1.02, 10)]; O = fin_(tour_(-.72, .72, .60, 1.26, (.03, .04)), (.2, 9)); J = [f(*q, -.003) for q in O]; tube(J+J[:2], .007, 'vertf', 5, L=9); [B(-5.53, -5.50, v-.05, v+.05, 1.20, 1.23, 'chrome', .006) for v in (-.5, .5)]
    for s in S2:
        for h, m in ((.72, 'rouge'), (.90, 'orange'), (1.08, 'rouge')):
            c = f(s*.86, h, -.002)
            with G.at(c[0]+.015, c[1], c[2], ry=-pi/2): lathe(0, 0, 0, [(.070, 0), (.072, .030), (.060, .036)], 'chrome', S_(20, 12, 7), L=9, ferme=False); lathe(0, 0, 0, [(.060, .032), (.040, .046), (0, .050)], m, S_(20, 12, 7), L=9)
    T_([(-5.2, -.80, .34), (-5.60, -.80, .31)], .045, 'chassis', 10); LOIN or T_([(-5.35, 1.05, 1.55), (-5.55, 1.06, 1.55), (-5.55, 1.06, 2.2), (-5.35, 1.05, 2.2)], .010, 'chrome', 6, 2)
    # le toit : la calotte, les deux trappes d'aération, les nervures, l'antenne
    U = np.linspace(-1, 1, F3(9, 5, 3)); nappe([[Q(x, (W-1.0)*u, 2.90+.012*(1-u*u)) for u in U] for x in np.linspace(-5.26, 5.215, 5)], 'creme', vers=(0, 0, 1), L=9)
    for x in (-3.0, 0.1, 3.0): B(x-.42, x+.42, -.36, .36, 2.895, 2.945, 'creme', .02); B(x-.36, x+.36, -.30, .30, 2.94, 2.965, 'alu', .012)
    LOIN or [T_([(x, s, 2.902-.02*0+.0*s) for s in np.linspace(-.42, .42, 3)], .008, 'creme', 4) for x in (-4.4, -1.9, -1.0, 1.2, 2.0, 4.2)]; T_([(4.5, .4, 2.88), (4.35, .4, 3.25)], .006, 'noir', 5)
    # le dessous
    for a, b, s in ((-5.25, RAR-.6, 1.17), (RAR-.6, RAR+.6, .72), (RAR+.6, RAV-.6, 1.17), (RAV-.6, RAV+.6, .72), (RAV+.6, 5.25, 1.17)): B(a, b, -s, s, .34, .50, 'chassis', 0)
    [T_([(x, -1.0, .50), (x, 1.0, .50)], .06, 'chassis', 8) for x in (RAV, RAR)]
    G.objet(N('verre_bus')); [nappe(q, 'blanc', double=True, L=9) for q in VERRE]
def roue():   # le pneu, la jante, ses dix écrous, le moyeu — l'axe suivant le côté droit
    G.objet(N('roue')); s = S_(36, 22, 12); r = .50; e = .14
    with G.at(0, 0, 0, rx=pi/2):
        lathe(0, 0, 0, [(.285, -e*.8), (.31, -e), (.43, -e*1.04), (.485, -e*.82), (r, -e*.55), (r, e*.55), (.485, e*.82), (.43, e*1.04), (.31, e), (.285, e*.8)], 'gomme', s, L=9, ferme=False); LOIN or [lathe(0, 0, 0, [(r+.001, q-.006), (r-.012, q), (r+.001, q+.006)], 'noir', s, L=9, ferme=False) for q in (-.05, 0, .05)]
        lathe(0, 0, 0, [(.292, e*.82), (.296, e*.98), (.280, e*1.0), (.262, e*.70), (.235, e*.55), (.150, e*.62), (.128, e*.95), (.115, e*1.12), (.060, e*1.18), (0, e*1.2)], 'jante', s, L=9); lathe(0, 0, 0, [(0, -e*.5), (.29, -e*.5)], 'jantef', s, L=9)
    LOIN or [T_([(.165*math.cos(a), e*.6, .165*math.sin(a)), (.165*math.cos(a), e*.82, .165*math.sin(a))], .013, 'chrome', 6) for a in np.arange(10)*2*pi/10]; LOIN or [boule(*Q(.236*math.cos(a), e*.555, .236*math.sin(a)), .020, 'noir', (1, .2, 1), 8, 4) for a in np.arange(8)*2*pi/8+.2]
    LOIN or [T_([((.40+q*.055)*math.cos(a), e*1.045, (.40+q*.055)*math.sin(a)) for a in np.linspace(q*2, q*2+.7, 7)], .0035, 'bord', 4) for q in (0, 1)]
def porte(nom, l):   # un battant : la charnière en x = 0, il s'étend vers +x ; le côté droit regarde la rue
    G.objet(N(nom)); h0, h1 = HP0+.015, HP1-.015; e = .018; g = lambda h: -float(ew(h)); f = lambda u, h, d=0: Q(u, -float(ew(h))-d, h)
    for sens, d in ((1, 0), (-1, .035)): peau_(f, [0, l], [h0, .62, 1.0, HC, 2.0, h1], [(.055, l-.055, .98, h1-.07, (.05, .05)), (.055, l-.055, .46, .90, (.04, .04))], lambda h: 'vert' if h < HC-.0 else 'creme', d=d, sens=sens)
    for a, b, c, d_ in ((.055, l-.055, .98, h1-.07), (.055, l-.055, .46, .90)):
        O = fin_(tour_(a, b, c, d_, (.045, .045)), (9, .3)); J = [f(*q, -.003) for q in O]; tube(J+J[:2], .010, 'gomme', F3(6, 5, 4), L=9); nappe([[f(*q, d) for q in O] for d in (0, .035)], 'bord', ferme=True, double=True, L=9)
    for u in (0, l): nappe([[f(u, h, d) for h in (h0, HC, h1)] for d in (0, .035)], 'gomme', double=True, L=9)
    T_([(l-.002, .004-.0, h0), (l-.002, -float(ew(h1)), h1)], .016, 'gomme', 6); T_([(.10, -.045, 1.02), (.10, -.10, 1.05), (.10, -.12, 1.5), (.10, -.10, 1.72), (.10, -.06, 1.75)], .013, 'inox', 7, 3); LOIN or B(l*.5-.05, l*.5+.05, .0, .010, .92, .96, 'chrome', .004)
    G.objet(N('verre_'+nom)); [nappe([[f(u, h, .016) for u in (.05, l-.05)] for h in np.linspace(a, b, 3)], 'blanc', double=True, L=9) for a, b in ((.975, h1-.065), (.455, .905))]
SOL = .66
SIEGES = []
def siege(x, s, h=SOL, dos=1, m='skai', w=.42):   # un siège de skaï : l'assise et le dossier galbés, le tube, la poignée
    if m == 'skai': SIEGES.append((round(x, 2), round(s, 2)))
    if LOIN: B(x-.20, x+.20, s-w/2, s+w/2, h+.36, h+.44, m); B(x-dos*.24, x-dos*.18, s-w/2, s+w/2, h+.44, h+.94, m); return
    c = lambda t: .012*math.cos(t*pi); A = np.linspace(-1, 1, F3(9, 6, 3)); prof = [(-.20, .37), (-.205, .42), (-.17, .445), (0, .435), (.14, .452), (.20, .43), (.205, .39), (.18, .365)]; nappe([[Q(x+dos*a, s+w/2*u*(1-.0*a), h+b+.012*u**4) for u in A] for a, b in prof], m, double=True, L=9)
    prof = [(-.155, .46), (-.165, .52), (-.190, .70), (-.215, .88), (-.235, .945), (-.262, .950), (-.268, .92), (-.245, .70), (-.215, .46)]; nappe([[Q(x+dos*(a+.022*u*u), s+w/2*u*(1-.10*max(0, b-.8)/.15), h+b-.02*u**4*(b > .85)) for u in A] for a, b in prof], m, double=True, L=9)
    for q in S2:
        t = s+q*w/2; O = [Q(x+dos*a, t, h+b) for a, b in ((-.20, .37), (-.205, .42), (-.17, .445), (0, .435), (.14, .452), (.20, .43), (.205, .39), (.18, .365))]; G.add(O, [np.arange(8)[None]], m, L=9); G.add(O[::-1], [np.arange(8)[None]], m, L=9)
    FIN_ and [T_([(x+dos*(-.172-.05*t), s+q*w*.17, h+.50+.4*t) for t in (0, .5, 1)], .004, 'skai2', 4) for q in S2]
    T_([(x-dos*.20, s-w/2-.004, h+.40), (x-dos*.275, s-w/2-.004, h+.93), (x-dos*.285, s-w*.40, h+.985), (x-dos*.285, s+w*.40, h+.985), (x-dos*.275, s+w/2+.004, h+.93), (x-dos*.20, s+w/2+.004, h+.40)], .011, 'inox', 7, 3)
def interieur():
    G.objet(N('i_bus')); SIEGES.clear(); Hi = [SOL, 1.0, 1.2, 1.44, 1.9, 2.42]
    B(X0, 3.95, -1.18, 1.18, SOL-.04, SOL, 'lino', 0); B(3.95, 5.34, -1.18, .30, SOL-.04, SOL, 'lino', 0); B(3.95, 5.30, .30, 1.20, .36, .38, 'lino2', 0); B(3.95, 5.12, .30, .62, .38, .52, 'lino2', .004); B(-.94, .40, .82, 1.20, .36, .38, 'lino2', 0)
    B(-.94, .40, .82, .99, .38, .52, 'lino2', .004); B(3.93, 3.97, .30, 1.20, .38, SOL, 'formica2', 0); [B(x-.02, x+.02, .82, 1.20, .38, SOL, 'formica2', 0) for x in (-.96, .42)]
    LOIN or [B(*q, SOL-.004, SOL+.006, 'alu', .002) for q in ((3.95, 5.10, .285, .315), (-.94, .40, .805, .835), (3.945, 3.975, .30, 1.18))]; LOIN or [B(a, b, c, c+.02, .515, .525, 'alu', .002) for a, b, c in ((3.95, 5.12, .60), (-.94, .40, .97))]
    LOIN or [B(-4.0, 3.9, s, s+.012, SOL, SOL+.003, 'lino2', 0) for s in np.linspace(-.24, .24, 9)]
    for sg, V in ((1, VD), (-1, VG)):   # les parois de formica, la frise crème, percées des mêmes baies
        f = flanc(sg); P_ = [(a, b, SOL-.01, HP1, (.02, .02)) for a, b in PORTES] if sg > 0 else []; peau_(f, np.linspace(X0, X1, F3(14, 8, 4)), Hi, [(a, b, c, min(e, 2.419), r) for a, b, c, e, r in V]+P_, lambda h: 'formica2' if h < 1.0 else 'formica' if h < 1.45 else 'plafond', d=.07, sens=-sg)
        LOIN or [T_([(a+.02, sg*(W-.085-ew(h)), h), (b-.02, sg*(W-.085-ew(h)), h)], r, m, 5) for a, b in ([(-5.1, -.96), (.42, 3.96)] if sg > 0 else [(-5.1, 3.98)]) for h, r, m in ((1.425, .010, 'alu'), (1.0, .007, 'alu'))]
        # la corniche lumineuse : le bandeau des plans de ligne et des affichettes, la rampe des tubes
        K = [(1.135, 2.42), (1.12, 2.46), (.99, 2.62), (.93, 2.665), (.90, 2.67)]; nappe([[Q(x, sg*a, b) for x in np.linspace(-5.18, 4.9, 5)] for a, b in K], 'plafond', double=True, L=9); LOIN or [T_([(-5.1, sg*a, b), (4.9, sg*a, b)], .008, 'alu', 5) for a, b in ((1.118, 2.462), (.985, 2.622))]
        B(-4.9, 4.4, sg*.70, sg*.86, 2.635, 2.67, 'alu', .008)
        for x in (RAV, RAR):   # le coffre de roue
            A = np.linspace(0, pi, F3(13, 8, 5)); nappe([[Q(x+.62*math.cos(a), sg*s, SOL+.44*math.sin(a)**.6) for a in A] for s in (1.18, .68)], 'lino2', double=True, L=9); G.add([Q(x+.62*math.cos(a), sg*.68, SOL+.44*math.sin(a)**.6) for a in A], [np.arange(len(A))[None]], 'lino2', L=9); G.add([Q(x+.62*math.cos(a), sg*.68, SOL+.44*math.sin(a)**.6) for a in A][::-1], [np.arange(len(A))[None]], 'lino2', L=9); LOIN or T_([(x+.62*math.cos(a), sg*.68, SOL+.44*math.sin(a)**.6) for a in A], .008, 'alu', 5)
    U = np.linspace(-.92, .92, 7); nappe([[Q(x, u, 2.665+.075*(1-(u/.92)**2)) for u in U] for x in np.linspace(-5.18, 5.12, 5)], 'plafond', vers=(0, 0, -1), L=9); LOIN or [T_([(x, u, 2.662+.075*(1-(u/.92)**2)) for u in U], .007, 'alu', 4) for x in (-4.0, -1.5, 1.5, 4.0)]
    for x in (-3.0, 0.1, 3.0): B(x-.34, x+.34, -.28, .28, 2.715, 2.73, 'alu', .01); B(x-.29, x+.29, -.23, .23, 2.705, 2.72, 'plafond', .008); T_([(x-.10, 0, 2.71), (x-.06, 0, 2.665), (x+.06, 0, 2.665), (x+.10, 0, 2.71)], .010, 'rouge', 6, 2)
    # le fond : la paroi, la banquette surélevée
    f = bout(-1); peau_(f, VB, Hi+[2.6], [(-.80, .80, 1.62, 2.34, (.07, .08))], lambda h: 'formica' if h < 1.6 else 'plafond', d=.07, sens=-1); B(-5.3, -4.02, -1.17, 1.17, SOL, SOL+.16, 'lino', .01); LOIN or B(-4.035, -4.01, -1.17, 1.17, SOL+.15, SOL+.168, 'jaune', .003); [siege(-4.86, s, SOL+.16) for s in (-.90, -.45, 0, .45, .90)]; B(-5.2, -4.72, -1.12, 1.12, SOL+.16, SOL+.52, 'formica2', .01)
    # les sièges, par deux ; leurs pieds
    R = [(-3.98+.25, 1), (-3.02, 1), (-2.22, 1), (-1.42, 1)]
    for sg, L in ((-1, (-3.72, -2.92, -2.12, -1.32, -.52, .28, 1.08, 1.88, 2.68, 3.42)), (1, (-3.72, -2.92, -2.12, -1.34, 1.08, 1.88, 2.68, 3.42))):
        for x in L: h = SOL+(.12 if abs(x-RAR) < .95 or abs(x-RAV) < .75 else 0); [siege(x, sg*s, h) for s in (.93, .49)]; (T_([(x+.02, sg*.42, SOL), (x+.02, sg*.42, h+.37)], .020, 'inox', 8), LOIN or B(x-.09, x+.13, sg*.37, sg*.47, SOL, SOL+.012, 'inox', .003), LOIN or T_([(x-.12, sg*.40, h+.375), (x-.12, sg*1.14, h+.375)], .014, 'inox', 6)); h > SOL+.1 and B(x-.30, x+.30, sg*.68, sg*1.17, SOL, SOL+.12, 'lino2', .01)
    # les barres : mâts, mains courantes, poignées de cuir
    v = lambda x, s, h0=SOL, h1=2.70: (T_([(x, s, h0), (x, s, h1)], .017, 'inox', 9), LOIN or [lathe(x, -s, h, [(.040, 0), (.040, .010), (.022, .022)] if h < 2 else [(.022, -.022), (.040, -.010), (.040, 0)], 'inox', 12, L=9) for h in (h0, h1)])
    for x, s in ((-3.40, .26), (-1.70, -.26), (-1.02, .74), (.46, .74), (.70, -.26), (2.28, .26), (3.80, .30), (3.80, -.24), (-.28, .30)): v(x, s)
    for sg in S2: T_([(-3.9, sg*.40, 2.695), (-3.87, sg*.40, 2.55), (-3.76, sg*.40, 2.50), (3.52, sg*.40, 2.50), (3.64, sg*.40, 2.55), (3.68, sg*.40, 2.695)], .016, 'inox', 9, 4); LOIN or [T_([(x, sg*.40, 2.50), (x, sg*.40, 2.69)], .010, 'inox', 6) for x in (-2.2, -.6, 1.0, 2.4)]
    LOIN or [(T_([(x, sg*.40, 2.51), (x, sg*.40, 2.35)], .009, 'skaib', 5), T_([(x+.055*math.cos(a), sg*.40, 2.295+.055*math.sin(a)) for a in np.linspace(pi/2, pi/2+2*pi, 13)], .010, 'blanc', 6)) for sg in S2 for x in (-3.3, -2.5, -1.0, -.2, .2, 1.4, 2.0)]
    for x0, x1 in ((-1.02, -1.02), (.46, .46)): T_([(x0, .74, 1.55), (x0, 1.13, 1.55)], .015, 'inox', 8); T_([(x0, .74, 1.0), (x0, 1.13, 1.0)], .015, 'inox', 8); B(x0-.012, x0+.012, .76, 1.14, 1.02, 1.53, 'formica', .004)
    for x, s in ((-1.70, -.26), (.46, .74), (2.28, .26), (-3.40, .26), (3.80, .30)): B(x+.012, x+.05, s-.035, s+.035, 1.50, 1.62, 'gris', .01); LOIN or boule(*Q(x+.052, s, 1.56), .018, 'rouge', (.5, 1, 1), 9, 5)   # les boutons « arrêt demandé »
    # l'oblitérateur orange, le caisson « arrêt demandé », les marteaux, l'extincteur, la corbeille
    B(3.72, 3.88, .24, .38, 1.34, 1.66, 'orange', .02); B(3.88, 3.905, .26, .36, 1.40, 1.44, 'noir', .003); LOIN or [boule(*Q(3.885, q, 1.58), .012, m, nu=7, nv=4) for q, m in ((.285, 'rouge'), (.335, 'vert'))]; B(3.96, 4.05, -.32, .32, 2.50, 2.64, 'noir', .01)
    LOIN or [(B(x-.05, x+.05, sg*1.105, sg*1.13, 2.425, 2.46, 'rouge', .005), T_([(x-.07, sg*1.10, 2.445), (x+.07, sg*1.10, 2.445)], .008, 'rouge', 5)) for sg in S2 for x in (-2.32, 1.41)]; T_([(3.62, 1.08, SOL+.02), (3.62, 1.08, SOL+.40)], .055, 'rouge', 12); T_([(3.62, 1.08, SOL+.40), (3.62, 1.08, SOL+.47)], .022, 'noir', 8); B(3.70, 3.90, .92, 1.14, SOL, SOL+.40, 'gris', .02)
    # ------- le poste du machiniste
    B(3.92, 3.95, -1.17, -.28, SOL, 1.62, 'formica', .006); B(3.915, 3.955, -1.17, -.28, 1.60, 1.63, 'alu', .006); T_([(3.935, -.28, SOL), (3.935, -.28, 2.40), (3.935, -.40, 2.46), (3.935, -1.10, 2.46)], .015, 'inox', 8, 4); nappe([[Q(3.935+.022*math.sin(i*1.9), -.62-.045*i, h) for i in range(12)] for h in (1.66, 2.44)], 'rideau', double=True, L=9)
    siege(4.28, -.72, SOL+.16, 1, 'skaib', .50); T_([(4.28, -.72, SOL), (4.28, -.72, SOL+.52)], .05, 'noir', 10); B(4.02, 4.54, -.98, -.46, SOL, SOL+.06, 'noir', .01)
    f = bout(1); peau_(f, VB, [.40, .8, 1.29], [], lambda h: 'bord', d=.07, sens=1); nappe([[Q(5.02+.40*max(0, 1-abs(v)**4.4)**.23, v*1.14, 1.29) for v in VB[1:-1]], [Q(4.98-.0*v, v*1.14, 1.24) for v in VB[1:-1]]], 'bord', double=True, L=9); B(4.96, 5.30, -1.14, -.28, 1.02, 1.25, 'bord', .03)
    with G.at(*Q(4.93, -.72, 1.21), ry=-.62):
        bx(-.03, .02, -.27, .27, -.10, .10, 'noir', .02, L=9); LOIN or [(tube([(-.035, y+r*math.sin(a), r*math.cos(a)) for a in np.linspace(0, 2*pi, 17)], .005, 'chrome', 5, L=9), G.add([(-.034, y+r*math.sin(a), r*math.cos(a)) for a in np.linspace(0, 2*pi, 17)[:-1]], [np.arange(16)[None]], 'plaque', L=9), G.add([(-.034, y+r*math.sin(a), r*math.cos(a)) for a in np.linspace(0, 2*pi, 17)[:-1]][::-1], [np.arange(16)[None]], 'plaque', L=9), tube([(-.038, y, 0), (-.038, y+r*.6, r*.4)], .003, 'rouge', 4, L=9)) for y, r in ((-.16, .062), (0, .078), (.16, .062))]
    c = np.array([4.74, -.72, 1.45]); al = .42; R_v = .255; ro = lambda a, r=R_v, d=0: (c[0]+r*math.cos(a)*math.cos(al)-d*math.sin(al), c[1]+r*math.sin(a), c[2]+r*math.cos(a)*math.sin(al)+d*math.cos(al)); T_([ro(a) for a in np.linspace(0, 2*pi, F3(33, 18, 11))], .014, 'noir', 8); [T_([ro(a), ro(a, .04, -.04)], .010, 'noir', 6) for a in (pi, pi/3, -pi/3)]; T_([ro(0, 0, -.03), (4.98, -.72, .80)], .035, 'noir', 9); LOIN or boule(*Q(*ro(0, 0, -.02)), .045, 'noir', nu=10, nv=6)
    [T_([(5.10, s, .70), (5.02, s, .78)], .03, 'noir', 6) for s in (-.90, -.70, -.52)]; T_([(4.62, -.42, SOL), (4.60, -.42, 1.02)], .010, 'chrome', 6); boule(*Q(4.60, -.42, 1.04), .028, 'noir', nu=9, nv=6)
    B(4.42, 4.92, -.40, -.27, 1.06, 1.30, 'gris', .02); LOIN or [B(4.46+.11*i, 4.55+.11*i, -.38, -.30, 1.30, 1.315, m, .004) for i, m in enumerate(('jaune', 'blanc', 'bleu', 'jaune'))]; B(4.40, 4.94, -.285, -.265, SOL, 1.10, 'formica', .006)   # la caisse aux carnets de tickets
    with G.at(*Q(5.12, .02, 2.28), rz=-.5): bx(-.02, .02, -.16, .16, -.075, .075, 'noir', .02 if not LOIN else 0, L=9); bx(-.024, -.019, -.145, .145, -.06, .06, 'chrome', 0, L=9)
    T_([(5.12, .02, 2.36), (5.10, .02, 2.62)], .010, 'noir', 6); T_([(5.18, -1.02, 2.26), (5.18, -.2, 2.26)], .018, 'rideau', 8)   # le rétroviseur intérieur, le pare-soleil
def lumieres():   # ce qui s'allume, à part : phares, feux rouges, tubes du plafond
    f = bout(1); G.objet(N('l_avant'))
    for s in S2:
        for v in (.60, .775):
            c = f(v*s, .80, -.004)
            with G.at(c[0]-.005, c[1], c[2], ry=pi/2): lathe(0, 0, 0, [(.080, 0), (.060, .016), (0, .024)], 'phare', S_(20, 12, 7), L=9)
    G.objet(N('l_tubes')); [T_([(x, sg*.78, 2.628), (x+1.15, sg*.78, 2.628)], .020, 'blanc', 8) for sg in S2 for x in (-4.75, -3.45, -2.15, -.85, .45, 1.75, 3.05)]
def tout(loin):
    global LOIN, FIN_, R_
    LOIN = loin; R_ = np.random.default_rng(10); sculpt.FIN = .5 if (loin or MOB) else 1.; FIN_ = not loin and not MOB; caisse(); roue(); porte('porte_a', .515); porte('porte_b', .645); interieur(); lumieres()
tout(False); SG = list(SIEGES); tout(True)
if __name__ == '__main__': print('sièges', [q for q in SG]); finition('sc10', sols={n+l: None for n in ('roue', 'porte_a', 'porte_b', 'i_bus', 'l_avant', 'l_tubes') for l in ('', '_l')}, vu=('verre_bus', 'verre_porte_a', 'verre_porte_b', 'l_avant', 'l_tubes'), r_l=.05, clair=.24, sol0=0)

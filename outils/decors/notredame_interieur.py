# L'intérieur de Notre-Dame en 1990 : la travée, les voûtes sexpartites, la croisée, les bras du transept, l'abside et son déambulatoire, le revers de la façade
#   python notredame_interieur.py <dossier> [échantillons] [leger|compte]     x : l'écart à l'axe ; y : la distance depuis la façade ; z : la hauteur
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *; import dedans
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time()
mat('dallage', '#ffffff', tex='dallage', ech=2.4); mat('nef', '#e9e2d3', tex='assise', ech=4.); mat('nef2', '#ded6c4', tex='assise', ech=4.); mat('nervure', '#efe8da', tex='taille', ech=1.6); mat('voutain', '#dfd6c3', tex='assise', ech=2.6); mat('feuil', '#efe7d6', tex='taille', ech=1.6); mat('chene', '#5a3a22', tex='taille', ech=1.6); mat('chenef', '#3e2614', tex='taille', ech=1.6); mat('dore', '#c9a04a'); mat('nuit', '#1a1712')
T = 6.2; ZS, ZC, ZA = 22., 32.4, 31.; U = 6.55   # naissance, clef, sommet des arcs ; le nu du mur de la nef
vers_nef = lambda u, y=T: G.at(u, y, 0, rz=-pi/2)   # on travaille face au mur : x va de 0 à T
def pr(v): w = abs(2*v-1); return .93*(1-w**2.2)**.55+.07*(1-w)
def voutain(A, B, C, zs, za, zc, m='voutain', n=None):   # une voile de voûte entre deux branches d'ogives, de l'arc du mur (A-B) à la clef C
    n = n or Lf(11, 7); k = Lf(8, 5); A, B, C = [np.array(q, float) for q in (A, B, C)]; O = []; W = []; lg = np.linalg.norm(B-A); pf = np.linalg.norm((A+B)/2-C)
    for s in np.sin(np.linspace(0, 1, k+1)*pi/2*.999)**1.25:
        d = zs+(zc-zs)*math.sqrt(max(0, 1-(1-s)**2)); r = za+(zc-za)*s; P, Q = A+(C-A)*s, B+(C-B)*s; O.append([(*(P+(Q-P)*v), d+(r-d)*pr(v)) for v in np.linspace(0, 1, n+1)]); W.append([((v-.5)*lg*(1-s*.9), s*pf*1.3) for v in np.linspace(0, 1, n+1)])
    c = (A+B)/2-C; nappe(O, m, uv=W, vers=(-c[0]*.02, -c[1]*.02, -1), L=2.4)
def ogive(A, C, zs, zc, r=.15): n = Lf(12, 7); P = [(*(np.array(A)+(np.array(C)-np.array(A))*s), zs+(zc-zs)*math.sqrt(max(0, 1-(1-s)**2))) for s in 1-np.cos(np.linspace(0, 1, n+1)*pi/2)]; tube([(x, y, z-.02) for x, y, z in P], r, 'nervure', 7); LEGER or tube([(x, y, z-r*.95) for x, y, z in P], r*.5, 'nervure', 5)
def doubleau(A, B, zs, za, r=.22): V = (1-np.cos(np.linspace(0, 1, Lf(23, 13))*pi))/2; A, B = np.array(A, float), np.array(B, float); P = [(*(A+(B-A)*v), zs+(za-zs)*pr(v)) for v in V]; tube([(x, y, z-.03) for x, y, z in P], r, 'nervure', 7); LEGER or tube([(x, y, z-r*1.05) for x, y, z in P], r*.42, 'nervure', 5)
def clef(x, y, z, r=.42):   # la clef de voûte, sa couronne de feuilles
    lathe(x, y, z-r*.75, [(0, 0), (r*.45, .02), (r*.55, r*.18), (r*.9, r*.3), (r, r*.55), (r*.8, r*.9)], 'nervure', 14); [boule(x+r*.72*math.cos(a), y+r*.72*math.sin(a), z-r*.62, r*.2, 'feuil', nu=6, nv=4) for a in np.arange(8)*pi/4]; boule(x, y, z-r*.8, r*.24, 'dore', nu=7, nv=5)
def croix_ogives(P, zs, za, zc, r=.12, clefs=.3, cotes=(0, 1, 2, 3)):   # une croisée d'ogives sur un quadrilatère
    C = np.mean(np.array(P, float), 0); [voutain(P[i], P[(i+1) % 4], C, zs, za, zc) for i in cotes]; [ogive(q, C, zs, zc, r) for q in P]; clef(*C, zc, clefs)
def pile(x, y, r, h=7.6, fuseau=0, m='nef'):   # la pile ronde : socle à huit pans, tore, tambours, le chapiteau à deux rangs de crochets et son tailloir
    lathe(x, y, 0, [(r*1.5, 0), (r*1.5, .28), (r*1.42, .34), (r*1.42, .40)], 'taille', 8); lathe(x, y, .40, [(r*1.36, 0), (r*1.40, .07), (r*1.30, .16), (r*1.12, .20), (r*1.10, .26), (r*1.17, .32), (r*1.12, .40), (r, .45)], 'taille', 26)
    hc = h-1.45; nappe([[(x+r*math.cos(a), y+r*math.sin(a), z) for a in np.linspace(0, 2*pi, Lf(25, 15))] for z in np.linspace(.8, hc, Lf(8, 5))], m, uv=[[(a*r, z) for a in np.linspace(0, 2*pi, Lf(25, 15))] for z in np.linspace(.8, hc, Lf(8, 5))], vers='dehors', L=1.6)
    lathe(x, y, hc, [(r*1.02, -.02), (r*1.12, .03), (r*1.12, .10), (r*1.0, .13), (r*1.0, .5), (r*1.12, .85), (r*1.38, 1.05), (r*1.42, 1.08)], 'feuil', 22)
    for k, (zz, e, n, off) in enumerate(((.42, .34, Lf(12, 8), 0), (.86, .42, Lf(12, 8), 1))):
        for i in range(n):
            a = (i+off*.5)*2*pi/n; d = (math.cos(a), math.sin(a), 0); w = (-d[1], d[0]); R0 = r*(1.0+.10*k); p = lambda q, h, t=0: (x+d[0]*q+w[0]*t, y+d[1]*q+w[1]*t, hc+h)
            if LEGER: boule(*p(R0+.13, zz), e*.36, 'feuil', nu=5, nv=3); continue
            nappe([[p(R0+.015+c*.03, zz-e*1.0, -e*.10), p(R0+.045, zz-e*1.0), p(R0+.015, zz-e*1.0, e*.10)], [p(R0+.03, zz-e*.45, -e*.36), p(R0+.09, zz-e*.45), p(R0+.03, zz-e*.45, e*.36)], [p(R0+.12, zz, -e*.30), p(R0+.17, zz+.03), p(R0+.12, zz, e*.30)], [p(R0+.21, zz+.04, -e*.16), p(R0+.24, zz+.06), p(R0+.21, zz+.04, e*.16)]] if (c := 0) == 0 else 0, 'feuil', vers=d, L=.5)
            boule(*p(R0+.23, zz-.02), e*.23, 'feuil', nu=6, nv=4); [boule(*p(R0+.12, zz-e*.32, s*e*.36), e*.12, 'feuil', nu=5, nv=3) for s in (-1, 1)]
    t = r*1.52; bx(x-t, x+t, y-t, y+t, h-.36, h-.16, 'taille', .05, L=2); bx(x-t*1.06, x+t*1.06, y-t*1.06, y+t*1.06, h-.16, h, 'taille', .04, L=2)
def faisceau(u, y, z0, z1, n=3, e=.23, r=.115, dx=-1):   # les colonnettes qui montent d'un jet jusqu'à la voûte, baguées, chapiteau feuillu
    for i in range(n):
        q = (i-(n-1)/2)*e; X = u+dx*(.10 if n > 1 and i != (n-1)/2 else .20); lathe(X, y+q, z0, [(r*1.7, 0), (r*1.7, .1), (r*1.2, .2), (r, .28), (r, z1-z0-.75), (r*1.25, z1-z0-.70), (r*1.0, z1-z0-.62), (r*1.25, z1-z0-.35), (r*2.0, z1-z0-.12), (r*2.1, z1-z0)], 'nervure', 9, L=3)
        if not LEGER: [boule(X+r*1.7*math.cos(a), y+q+r*1.7*math.sin(a), z1-.26, r*.55, 'feuil', nu=5, nv=4) for a in np.arange(5)*pi/4+pi/2]; [lathe(X, y+q, z, [(r, 0), (r*1.4, .04), (r*1.4, .12), (r, .16)], 'nervure', 9) for z in (12.0, 18.2) if z0+1 < z < z1-1]
    bx(u-.36 if dx < 0 else u-.05, u+.05 if dx < 0 else u+.36, y-e*n/2-.12, y+e*n/2+.12, z1-.02, z1+.16, 'taille', .04)
def cordon(l0, l1, z, e=.16): nappe([[(x, -s, z+h) for x in np.linspace(l0, l1, 3)] for s, h in ((0, -.10), (e*.5, -.06), (e, .02), (e, .12), (0, .20))], 'taille', vers=(0, -1, 0), L=3)
def triplet(cx, hw, zb, hs, prof=.8, n=3):   # la tribune : un grand arc, trois arcs plus petits sur de fines colonnettes, l'oculus
    O = Og(cx, hs, hw, .55); bande(O, [(.26, 0), (.20, .08), (.06, .12), (0, .2), (0, prof)], 'taille', 12, zb); tore(O, .16, .02, .06, 'nervure', 12, zb, 6); w = hw/n; hb = hs-.35; Y = .34
    L_ = [Og(cx+(2*i-n+1)*w, hb-(0 if i*2 != n-1 else -.35), w-.09, .3) for i in range(n)]; X = np.linspace(-1, 1, Lf(41, 21))*(hw-.001)
    def bas(x): o = next((l for l in L_ if abs(cx+x-l.cx) <= l.hw), None); return min(o.haut(cx+x) if o else hb, O.haut(cx+x))
    nappe([[(cx+x, Y, bas(x)+(O.haut(cx+x)-bas(x))*k) for x in X] for k in (0, .5, 1)], 'nef2', vers=(0, -1, 0), L=9); nappe([[(cx+x, Y+q, bas(x)) for x in X] for q in (0, .26)], 'taille', vers=(0, 0, -1), L=9); [tore(l, 0, Y-.02, .055, 'nervure', 8, None, 5) for l in L_]
    for i in range(n-1): x = cx+(2*i-n+2)*w; col(x, Y+.12, zb, hb, .095, 'nervure', 9)
    for s in (-1, 1): col(cx+s*(hw-.08), Y+.10, zb, hb, .08, 'nervure', 8)
    return O
# ================================================================== la travée (6,2 m) : la moitié sud, retournée pour le nord
G.objet('baie'); NV = 'verre_b'; pile(7., 0, .66)
with vers_nef(U):
    A = Og(T/2, 7.6, 2.42, 1.0); O3 = Og(T/2, 14.7, 2.35, .55); FH = Og(T/2, 27.3, 1.95, 1.15); perce(0, T, 7.6, 11.8, 0, [(A, .42, 7.6)], 'nef'); perce(0, T, 11.8, 18.2, 0, [(O3, .26, 12.3)], 'nef'); perce(0, T, 18.2, 31.2, 0, [(FH, .3, 21.6)], 'nef')
    bande(A, [(.42, 0), (.40, .08), (.26, .14), (.24, .22), (.10, .26), (0, .32), (0, .62), (.24, .68), (.26, .80), (.42, .86)], 'taille', 14, 7.6); [tore(A, o, y, r, 'nervure', 14, 7.62, 7) for o, y, r in ((.33, .02, .085), (.15, .17, .075), (.02, .47, .10))]
    cordon(0, T, 11.75); cordon(0, T, 18.1); triplet(T/2, 2.35, 12.3, 14.7); balustrade(.8, T-.8, .52, 12.2, .8, .42, 'nervure')
    fenetre(T/2, 21.6, 27.3, 1.95, 1.15, NV, prof=.62); LEGER or [boule(x, -.10, 11.72, .07, 'feuil', nu=5, nv=4) for x in np.arange(.8, T-.6, .42)]
faisceau(U, 0, 7.6, ZS)
with G.at(7.42, 0, 0, rz=pi/2): perce(0, T, 7.6, 11.4, 0, [(A, .42, 7.6)], 'nef')   # (l'autre face de la grande arcade)
# la tribune : le sol, la voûte basse, le mur du fond et sa fenêtre
nappe([[(u, y, 12.25) for y in (0, T)] for u in (6.6, 11.3)], 'nef2', vers=(0, 0, 1), L=3); nappe([[(u, y, z) for y in (0, T)] for u, z in ((7.2, 18.0), (9, 18.3), (11.3, 17.4))], 'nef2', vers=(0, 0, -1), L=3); [nappe([[(u, y, z) for u in (7.2, 11.3)] for z in (12.25, 18.3)], 'nef2', vers=(0, s, 0), L=3) for y, s in ((.02, 1), (T-.02, -1))]
with vers_nef(11.3): o = Og(T/2, 16.2, 1.25, .5); perce(0, T, 12.2, 18.2, 0, [(o, 0, 14.0)], 'nef2'); vitre(o, 14.0, .12, NV, 2)
# les deux bas-côtés : la seconde file de piles, les croisées d'ogives, la chapelle
pile(11.4, 0, .48)
Q = lambda a, b: [(a, 0), (b, 0), (b, T), (a, T)]
croix_ogives(Q(7.2, 11.4), 7.55, 10.9, 11.2, .10, .26); croix_ogives(Q(11.4, 15.0), 7.55, 10.9, 11.1, .10, .24); doubleau((7.2, 0), (11.4, 0), 7.55, 10.9, .17); doubleau((11.4, 0), (15.0, 0), 7.55, 10.9, .17); doubleau((11.4, 0), (11.4, T), 7.55, 10.9, .17)
with vers_nef(15.0):
    C_ = Og(T/2, 6.9, 2.5, .8); perce(0, T, 0, 11.2, 0, [(C_, .3, 0)], 'nef'); bande(C_, [(.3, 0), (.26, .08), (.10, .12), (0, .2), (0, 1.35)], 'nef2', 12, 0); [tore(C_, o, y, .07, 'nervure', 12, .3, 6) for o, y in ((.24, .02), (.08, .17))]
    F1 = Og(T/2, 6.9, 1.7, 1.1); perce(.55, T-.55, 0, 10.4, 1.35, [(F1, .3, 3.6)], 'nef2'); fenetre(T/2, 3.6, 6.9, 1.7, 1.1, NV, y=1.35, prof=.42, k=1)
    for i in range(5): o = Og(T/2+(i-2)*.94, 1.75, .38, .12); tore(o, 0, 1.31, .045, 'nervure', 6, .5, 5); LEGER or col(T/2+(i-2.5)*.94, 1.29, .45, 1.75, .05, 'nervure', 6)
    bx(.7, T-.7, 1.18, 1.4, .2, .45, 'taille', .04, L=2); bx(.7, T-.7, 1.18, 1.4, 2.5, 2.72, 'taille', .05, L=2)
col(14.9, 0, 0, 7.55, .15, 'nervure', 9); bx(14.6, 15.2, -.42, .42, 7.5, 7.68, 'taille', .04)
G.objet('sol_b'); nappe([[(u, y, 0) for y in np.linspace(0, T, 8)] for u in np.linspace(0, 16.4, 21)], 'dallage', vers=(0, 0, 1), L=1.3)
# ================================================================== les voûtes : sexpartites, sur deux travées ; et la travée droite de l'abside
G.objet('voute'); C = (0, T)
voutain((-U, 0), (U, 0), C, ZS, ZA+.6, ZC); voutain((-U, 2*T), (U, 2*T), C, ZS, ZA+.6, ZC)
for s in (-1, 1): voutain((s*U, 0), (s*U, T), C, ZS, ZA, ZC); voutain((s*U, T), (s*U, 2*T), C, ZS, ZA, ZC); [ogive((s*U, y), C, ZS, ZC, .16) for y in (0, T, 2*T)]; [doubleau((s*(U+.02), y), (s*(U+.02), y+T), ZS, ZA-.05, .12) for y in (0, T)]
doubleau((-U, 0), (U, 0), ZS, ZA+.6, .30); clef(0, T, ZC, .55)
G.objet('voute1'); croix_ogives([(-U, 0), (U, 0), (U, T), (-U, T)], ZS, ZA+.3, ZC, .16, .5); doubleau((-U, 0), (U, 0), ZS, ZA+.3, .30)
# ================================================================== la croisée du transept (15,6 m) : quatre grandes piles en faisceau, la voûte peinte d'étoiles
LT = 15.6; G.objet('croisee')
croix_ogives([(-U, 0), (U, 0), (U, LT), (-U, LT)], ZS, ZC-.2, ZC+.7, .22, .8); [doubleau((-U, y), (U, y), ZS, ZC-.2, .34) for y in (0, LT)]; [doubleau((s*U, 0), (s*U, LT), ZS, ZC-.2, .34) for s in (-1, 1)]
for sx in (-1, 1):
    for y in (0, LT):
        with G.at(sx*7.05, y, 0):
            lathe(0, 0, 0, [(1.35, 0), (1.35, .35), (1.24, .45), (1.24, .7), (1.08, .8), (.92, .9), (.92, ZS-.2)], 'nef', 16, L=2.4)
            for i in range(12): a = i*pi/6; r = .17 if i % 3 == 0 else .12; X, Y_ = .93*math.cos(a), .93*math.sin(a); lathe(X, Y_, .5, [(r*1.7, 0), (r*1.7, .2), (r*1.15, .3), (r, .4), (r, ZS-1.3), (r*1.25, ZS-1.22), (r*1.05, ZS-1.1), (r*2., ZS-.65), (r*2., ZS-.5)], 'nervure', 8, L=4); [boule(X+r*1.6*math.cos(b), Y_+r*1.6*math.sin(b), ZS-.42, r*.5, 'feuil', nu=5, nv=4) for b in a+np.linspace(-1.2, 1.2, 4)] if not LEGER else 0
            [lathe(0, 0, z, [(.95, 0), (1.12, .06), (1.12, .2), (.95, .28)], 'nervure', 16) for z in (7.4, 12., 18.2)]; bx(-1.15, 1.15, -1.15, 1.15, ZS-.02, ZS+.2, 'taille', .3, L=3)
G.objet('sol_c'); nappe([[(u, y, 0) for y in np.linspace(0, LT, 14)] for u in np.linspace(0, 15.7, 15)], 'dallage', vers=(0, 0, 1), L=1.6)
# ================================================================== un bras du transept : la grande rose de 13 m, la claire-voie, les portes, les murs de côté
G.objet('bras'); NC = 'verre_r'; XE = 15.6; croix_ogives([(U+.4, 0), (XE, 0), (XE, LT), (U+.4, LT)], ZS, ZC-.4, ZC+.3, .17, .5)
with vers_nef(XE, LT):
    M = LT/2; ZR, RR = 22.4, 5.75; t = np.linspace(0, 2*pi, Lf(57, 37)); K = [(np.clip(1.5*math.cos(a), -1, 1)*M, np.clip(1.5*math.sin(a), -1, 1)) for a in t]
    nappe([[(M+(RR*1.03*math.cos(a))*(1-k)+x*k, 0, (ZR+RR*1.03*math.sin(a))*(1-k)+(ZR+(z*(33.-ZR) if z > 0 else z*(ZR-16.45)))*k) for a, (x, z) in zip(t, K)] for k in (0, .5, 1)], 'nef', vers=(0, -1, 0)); nappe([[(M+R*math.cos(a), y, ZR+R*math.sin(a)) for a in t] for R, y in ((6.02, 0), (5.95, .08), (5.8, .10), (5.72, .34), (5.62, .5))], 'taille')
    with G.at(M, 0, 0): rosace(ZR, 5.6, .42, NC, 'nervure')
    if not LEGER: [boule(M+5.9*math.cos(a), -.04, ZR+5.9*math.sin(a), .10, 'feuil', nu=5, nv=4) for a in np.arange(0, 2*pi, 2*pi/48)]
    w = LT/9; L9 = [Og(w*(i+.5), 15.35, w/2-.14, .35) for i in range(9)]; perce(0, LT, 11.9, 16.45, 0, [(l, .08, 12.4) for l in L9], 'nef')
    for i, l in enumerate(L9): bande(l, [(.08, 0), (0, .10), (0, .4)], 'taille', 7, 12.4); tore(l, .05, .0, .045, 'nervure', 7, 12.4, 5); vitre(l, 12.4, .34, NC, i); pose(f'roi{i % 4}', l.cx, .22, 12.6, 1.9, 'statue') if 0 else 0
    cordon(0, LT, 11.8, .22); cordon(0, LT, 16.35, .18); P1 = [Og(M+s*2.0, 3.6, 1.3, .4) for s in (-1, 1)]; perce(0, LT, 0, 11.9, 0, [(p, .3, 0) for p in P1], 'nef')
    for p in P1:   # les deux portes de chêne ferrées, sous leur gâble
        bande(p, [(.3, 0), (.24, .1), (.08, .16), (0, .24), (0, .5)], 'taille', 9, 0); tore(p, .2, 0, .06, 'nervure', 9, .2, 6); plein(p, .45, 'chene', .02)
        [bx(p.cx+x-.022, p.cx+x+.022, .40, .46, .05, 4.2, 'chenef', .006, L=2) for x in np.arange(-1.1, 1.2, .367)]; [tube([(p.cx+s*1.22, .39, z), (p.cx+s*.3, .38, z), (p.cx+s*.16, .38, z+.14)], .03, 'fer', 5) for z in (.7, 2.0, 3.2) for s in (-1, 1)]
    for x in np.arange(.75, LT, 1.28):   # l'arcature aveugle et ses statues, au-dessus des portes
        o = Og(x, 9.6, .5, .2); tore(o, 0, -.02, .07, 'nervure', 7, 6.9, 5); plein(o, .03, 'abri', 6.9); console(x, .0, 7.15, .26, 'nervure'); pose(('apotre0', 'apotre1', 'apotre2', 'apotre3', 'apotre4')[int(x/1.28) % 5] if not LEGER else 'p_ap', x, -.10, 7.15, 2.0, 'statue')
for y, rz, sg in ((0, pi, 1), (LT, 0, -1)):   # les deux murs de côté : les arcs des bas-côtés, la tribune, une fenêtre haute
    with G.at(11.3, y+sg*.02, 0, rz=rz):
        B = [Og(q, 7.4, 1.55, .7) for q in (-2.15, 2.15)]; perce(-4.3, 4.3, 0, 11.8, 0, [(b, .3, 0) for b in B], 'nef'); TR = [Og(q, 14.7, 1.65, .5) for q in (-2.15, 2.15)]; perce(-4.3, 4.3, 11.8, 18.2, 0, [(b, .26, 12.3) for b in TR], 'nef'); FF = Og(0, 26., 1.9, 1.1); perce(-4.3, 4.3, 18.2, 33., 0, [(FF, .3, 21.2)], 'nef')
        for b in B: bande(b, [(.3, 0), (.26, .08), (.1, .12), (0, .2), (0, .8)], 'taille', 11, 0); tore(b, .22, .0, .07, 'nervure', 11, .3, 6)
        for q in (-2.15, 2.15): triplet(q, 1.65, 12.3, 14.7, .7, 2); nappe([[(q+x, .75, z) for x in (-1.8, 1.8)] for z in (12, 17.6)], 'nuit', vers=(0, -1, 0), L=4)
        fenetre(0, 21.2, 26., 1.9, 1.1, NC, prof=.5); cordon(-4.3, 4.3, 11.75); cordon(-4.3, 4.3, 18.1); [col(q, -.12, 0, ZS, .14, 'nervure', 8) for q in (-4.0, 0, 4.0)]
# ================================================================== l'abside (y = 0 : la corde du rond-point) : cinq pans, les piles, la tribune, les fenêtres hautes, le déambulatoire
G.objet('abside'); NA = 'verre_h'; a5 = pi/5; Pn = lambda R, a: (R*math.cos(a), R*math.sin(a)); ch = 2*U*math.sin(a5/2); ap = U*math.cos(a5/2)
for k in range(5):
    am = (k+.5)*a5; voutain(Pn(U, k*a5), Pn(U, (k+1)*a5), (0, 0), ZS, ZA, ZC, n=Lf(9, 6)); doubleau(Pn(U, k*a5), Pn(U, (k+1)*a5), ZS, ZA-.05, .12)
    with G.at(*Pn(ap, am), 0, rz=am-pi/2):
        h = ch/2; A = Og(0, 7.6, 1.42, .5); O3 = Og(0, 14.7, 1.45, .45); F = Og(0, 27.6, 1.25, .8); perce(-h, h, 7.6, 11.8, 0, [(A, .3, 7.6)], 'nef'); perce(-h, h, 11.8, 18.2, 0, [(O3, .26, 12.3)], 'nef'); perce(-h, h, 18.2, 31.4, 0, [(F, .3, 21.0)], 'nef')
        bande(A, [(.3, 0), (.26, .08), (.1, .14), (0, .22), (0, .7), (.3, .8)], 'taille', 12, 7.6); [tore(A, o, y, .07, 'nervure', 12, 7.62, 6) for o, y in ((.24, .02), (.06, .2))]; perce(-h*1.1, h*1.1, 7.6, 11.4, .8, [(A, .3, 7.6)], 'nef')
        cordon(-h, h, 11.75); cordon(-h, h, 18.1); triplet(0, 1.45, 12.3, 14.7, .7, 2); nappe([[(x, 1.6, z) for x in (-2.4, 2.4)] for z in (12, 18)], 'nef2', vers=(0, -1, 0), L=3); o = Og(0, 15.6, .6, .3); vitre(o, 13.6, 1.5, NA, k); fenetre(0, 21., 27.6, 1.25, .8, NA, prof=.5, k=k)
    croix_ogives([Pn(U+.5, k*a5), Pn(U+.5, (k+1)*a5), Pn(15.2, (k+1)*a5), Pn(15.2, k*a5)], 7.55, 10.9, 11.3, .10, .26)
    for j in (0, 1):
        aj = (k+.25+.5*j)*a5; R = 15.3*math.cos(a5/4); hh = 15.3*math.sin(a5/4)
        with G.at(*Pn(R, aj), 0, rz=aj-pi/2): f = Og(0, 6.9, 1.5, 1.); perce(-hh, hh, 0, 11.4, 0, [(f, .3, 3.2)], 'nef2'); fenetre(0, 3.2, 6.9, 1.5, 1., NA, prof=.5, k=j); [tore(Og((i-1.5)*1.05, 1.7, .42, .12), 0, -.03, .045, 'nervure', 6, .5, 5) for i in range(4)]; cordon(-hh, hh, 2.6)
for k in range(6):
    X, Y = Pn(7., k*a5)
    if 0 < k < 5: pile(X, Y, .5)
    with G.at(0, 0, 0, rz=k*a5): ogive((U, 0), (0, 0), ZS, ZC, .16); faisceau(U, 0, 7.6, ZS, 1 if 0 < k < 5 else 3, r=.13)
clef(0, 0, ZC, .55); [pile(s*7., 0, .66) for s in (-1, 1)]; [pile(s*11.4, 0, .48) for s in (-1, 1)]
G.objet('sol_a'); nappe([[(r*math.cos(a), r*math.sin(a), 0) for a in np.linspace(0, pi, 25)] for r in np.linspace(.01, 15.3, 14)], 'dallage', vers=(0, 0, 1), L=1.6)
# ================================================================== le revers de la façade : la porte, la tribune d'orgue sur sa voûte, la rose
G.objet('revers'); Y0, Y1 = 2.15, 12.6; NO = 'verre_o'
with G.at(0, Y0, 0, rz=pi):
    D = Og(0, 6.6, 2.9, 1.0); perce(-6.8, 6.8, 0, 13., 0, [(D, .3, 0)], 'nef'); bande(D, [(.3, 0), (.24, .1), (.06, .16), (0, .24), (0, .3)], 'taille', 12, 0); tore(D, .2, .0, .08, 'nervure', 12, .3, 6)
    ZR, RR = 25.75, 5.75; t = np.linspace(0, 2*pi, Lf(57, 37)); K = [(np.clip(1.5*math.cos(a), -1, 1)*6.8, np.clip(1.5*math.sin(a), -1, 1)) for a in t]; nappe([[((RR*1.03*math.cos(a))*(1-k)+x*k, 0, (ZR+RR*1.03*math.sin(a))*(1-k)+(ZR+(z*(33.2-ZR) if z > 0 else z*(ZR-13)))*k) for a, (x, z) in zip(t, K)] for k in (0, .5, 1)], 'nef', vers=(0, -1, 0)); nappe([[(R*math.cos(a), y, ZR+R*math.sin(a)) for a in t] for R, y in ((6.02, 0), (5.95, .08), (5.8, .10), (5.72, .3), (5.62, .45))], 'taille'); rosace(ZR, 5.6, .36, NO, 'nervure')
PB4 = lambda a: [(-a, Y0), (a, Y0), (a, Y1), (-a, Y1)]; croix_ogives(PB4(6.7), 8.6, 12.4, 12.7, .16, .4); doubleau((-6.7, Y1), (6.7, Y1), 8.6, 12.4, .30); croix_ogives(PB4(U), ZS, ZA+.6, ZC, .16, .5)
for s in (-1, 1):
    with G.at(s*6.78, (Y0+Y1)/2, 0, rz=-s*pi/2):
        l = (Y1-Y0)/2; mur(-l, l, 0, 33, 0, 'nef'); cordon(-l, l, 8.5); cordon(-l, l, 12.9); cordon(-l, l, 18.1)
        for i in range(6): o = Og(-l+.95+i*(2*l-1.9)/5, 5.4, .72, .3); tore(o, 0, -.04, .06, 'nervure', 8, 1.1, 6); plein(o, -.01, 'nef2', 1.1); col(o.cx-.86, -.06, 1.05, 5.4, .06, 'nervure', 7)
        bx(-l, l, -.34, .05, 0, .52, 'taille', .05, L=2); [tore(Og(q, 16, 1.3, .4), 0, -.03, .08, 'nervure', 9, 13.2, 6) for q in (-3.2, 0, 3.2)]
        for q in (-l+.05, l-.05): col(q, -.10, .2, 8.6, .16, 'nervure', 9)
nappe([[(x, Y1+e, z) for x in np.linspace(-6.75, 6.75, 9)] for e, z in ((-.30, 12.5), (-.02, 12.62), (.10, 12.8), (.10, 13.0), (.22, 13.1), (.22, 13.3), (-.4, 13.3))], 'taille'); nappe([[(x, y, 13.3) for x in (-6.75, 6.75)] for y in (Y0, Y1)], 'chene', vers=(0, 0, 1), L=3)
with G.at(0, Y1, 0): nappe([[(x, .05, 12.62+(0 if k else -(12.62-(8.6+3.8*pr((x+6.7)/13.4))))) for x in np.linspace(-6.69, 6.69, Lf(25, 15))] for k in (0, 1)], 'nef', vers=(0, 1, 0)); balustrade(-6.6, 6.6, .02, 13.3, 1.0, .46, 'nervure')
G.objet('sol_o'); nappe([[(u, y, 0) for y in np.linspace(.4, Y1, 10)] for u in np.linspace(-6.8, 6.8, 13)], 'dallage', vers=(0, 0, 1), L=1.6)
NOMS = ['baie', 'voute', 'voute1', 'croisee', 'bras', 'abside', 'revers', 'sol_b', 'sol_c', 'sol_a', 'sol_o', 'verre_b', 'verre_r', 'verre_h', 'verre_o']
if __name__ == '__main__': dedans.finir(NOMS, OUT, 'interieur', SPP, t0)

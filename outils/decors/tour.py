# Dans la tour sud de Notre-Dame : l'escalier à vis (un tour, qu'on empile), le beffroi de chêne, les abat-sons, le bourdon Emmanuel, son mouton, son battant
#   python tour.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, y vers le fond, z en haut ; la lumière est cuite : le jour des meurtrières (J), les lampes grillagées (L)
import sys, os, time, pickle; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gothique; from gothique import *; from gothique import _maillage; import sculpt
from math import sin, cos, sqrt
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 48; t0 = time.time(); gothique.LM = Lf(.30, .8)
for n, c, k in (('marche', '#d6ccb8', dict(tex='taille', ech=1.3)), ('mure', '#d9cfbb', dict(tex='assise', ech=4.)), ('noyau', '#e0d7c4', dict(tex='taille', ech=1.1)), ('murb', '#d2c8b4', dict(tex='assise', ech=4.)), ('chene', '#8a6440', dict(tex='veine', ech=.9)), ('chene2', '#6f4e30', dict(tex='veine', ech=.8)), ('plancher', '#7d6146', dict(tex='veine', ech=.8)), ('ferr', '#3a3431', {}), ('corde', '#b99a68', {}), ('bronze', '#7d6a3c', {}), ('bronze2', '#a08848', {}), ('plombb', '#8b939b', dict(tex='taille', ech=1.2)), ('jour', '#fff2d8', dict(emit=1.)), ('ampoule', '#ffd9a0', dict(emit=1.)), ('verdi', '#4d5b48', dict(tex='taille', ech=1.))): mat(n, c, **k)
RN = np.random.default_rng(12); S2 = (-1, 1); H = 3.6; NM = 20; dA = 2*pi/NM; hM = H/NM; RM = 1.08; RI = .15
def poutre(a, b, w, h, m='chene', up=(0, 0, 1), ch=.018, n=None):   # une pièce de charpente : le fil du bois suit la longueur, les arêtes abattues, à peine irrégulière
    a, b = np.array(a, float), np.array(b, float); d = b-a; l = np.linalg.norm(d); d /= l; u = np.cross(up, d); u = np.array((1., 0, 0)) if np.linalg.norm(u) < 1e-3 else u/np.linalg.norm(u); v = np.cross(d, u); n = n or max(1, round(l/Lf(.55, 1.4)))
    C = [(-w/2+ch, -h/2), (w/2-ch, -h/2), (w/2, -h/2+ch), (w/2, h/2-ch), (w/2-ch, h/2), (-w/2+ch, h/2), (-w/2, h/2-ch), (-w/2, -h/2+ch)]; o = RN.random()*7; P = []; U = []; per = np.r_[0, np.cumsum([math.dist(C[i], C[(i+1) % 8]) for i in range(8)])]
    J = 1+.018*RN.normal(size=(n+1, 1))*(0 if LEGER else 1)
    for k in range(n+1): P.append([a+d*l*k/n+(u*C[i % 8][0]+v*C[i % 8][1])*J[k, 0] for i in range(9)]); U.append([(o+per[i], l*k/n+o*3) for i in range(9)])
    nappe(P, m, U, L=9)
    for k, s in ((0, -1), (n, 1)): q = [P[k][i] for i in range(8)]; G.add(q, [np.arange(8)[None] if s > 0 else np.arange(8)[::-1][None]], m, [(o+C[i][0], C[i][1]) for i in range(8)], L=9)
def cheville(p, d, r=.022): d = np.array(d, float); tube([np.array(p)-d*.02, np.array(p)+d*.035], r, 'chene2', 7)
def frette(c, d, w, h, e=.09, ep=.014, up=(0, 0, 1)):   # la bride de fer autour d'une poutre, ses boulons
    d = np.array(d, float); d /= np.linalg.norm(d); u = np.cross(up, d); u /= np.linalg.norm(u); v = np.cross(d, u); c = np.array(c, float); K = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for r0 in (0,): P = [[c+d*q*e/2+(u*a*(w/2+x)+v*b*(h/2+x)) for a, b in K] for q, x in ((-1, 0), (-1, ep), (1, ep), (1, 0))]; nappe(P, 'ferr', ferme=True, vers='dehors')
    if not LEGER:
        for s in S2: [boule(*(c+u*s*(w/2+ep)+v*q*h*.3), .022, 'ferr', nu=7, nv=5) for q in S2]
# ================================================================== l'escalier à vis : un tour complet, une meurtrière, une lampe
G.objet('vis'); nr, na = Lf(13, 6), Lf(5, 2); aL = pi*.5; aB = pi*1.45
Rr = RI+(RM-RI)*np.linspace(0, 1, nr)
for k in range(NM):
    a0 = k*dA; z = k*hM; us = .016+.010*RN.random(); cx = .66+.05*RN.normal()
    f = lambda r, t: (r*cos(a0+t*dA*1.03), r*sin(a0+t*dA*1.03), z-us*math.exp(-((r-cx)/.21)**2)*(1.25-.75*t)-.004*(t < .02))
    nappe([[f(r, t) for r in Rr] for t in (0, .035, .2, .5, 1)[:None if not LEGER else None]], 'marche', [[(r, a0*r+t*dA*r) for r in Rr] for t in (0, .035, .2, .5, 1)], vers=(0, 0, 1), L=9)
    nz = [(-.0, 0), (-.018, -.012), (-.018, -.034), (0, -.052), (.0, -.12), (0, -hM-.03)]   # le nez arrondi, la contremarche
    nappe([[((lambda p: (p[0]+sin(a0)*(-dy), p[1]-cos(a0)*(-dy), p[2]+dz))(f(r, 0))) for r in Rr] for dy, dz in nz], 'marche', [[(r+k*.37, dz) for r in Rr] for dy, dz in nz], vers=(sin(a0), -cos(a0), .0), L=9)
nappe([[(r*cos(a), r*sin(a), a/dA*hM-.235) for r in Rr[::2] if True] for a in np.linspace(0, 2*pi, Lf(61, 25))], 'marche', [[(r, a*.7) for r in Rr[::2]] for a in np.linspace(0, 2*pi, Lf(61, 25))], vers=(0, 0, -1), L=9)
P = []   # le noyau : un tambour par marche, son joint, la main courante creusée dans la pierre
for k in range(NM): P += [(RI-.007, k*hM+.001), (RI, k*hM+.009), (RI, (k+1)*hM-.009), (RI-.007, (k+1)*hM-.001)]
lathe(0, 0, 0, P, 'noyau', Lf(26, 12), ferme=False, L=9)
WL, ZL0, ZL1 = .30, 1.62, 2.86; aw = WL/RM; A_ = np.unique(np.r_[np.linspace(0, 2*pi, Lf(65, 29)), aL-aw, aL+aw].round(6)); A_ = np.array([a for a in A_ if not (aL-aw+1e-4 < a < aL+aw-1e-4)]+[aL]); A_.sort(); Z_ = np.unique(np.r_[np.linspace(0, H, Lf(25, 10)), ZL0, ZL1].round(6))
for i in range(len(A_)-1):
    a, b = A_[i], A_[i+1]; dedans_ = aL-aw-1e-4 <= a and b <= aL+aw+1e-4
    for zs in ([Z_[Z_ <= ZL0+1e-5], Z_[Z_ >= ZL1-1e-5]] if dedans_ else [Z_]): nappe([[(RM*cos(q), RM*sin(q), z) for q in (a, b)] for z in zs], 'mure', [[(q/(2*pi)*8, z) for q in (a, b)] for z in zs], vers=(-cos((a+b)/2), -sin((a+b)/2), 0), L=9)
with G.at(0, 0, 0):   # l'ébrasement de la meurtrière
    yi = RM*cos(aw); e0 = [(-WL*.985, yi, ZL0), (WL*.985, yi, ZL0), (WL*.985, yi, ZL1), (-WL*.985, yi, ZL1)]; e1 = [(-.09, 1.95, ZL0+.34), (.09, 1.95, ZL0+.34), (.09, 1.95, ZL1-.08), (-.09, 1.95, ZL1-.08)]
    for i in range(4): j = (i+1) % 4; g = lambda t, s: tuple((np.array(e0[i])*(1-s)+np.array(e0[j])*s)*(1-t)+(np.array(e1[i])*(1-s)+np.array(e1[j])*s)*t); q = np.mean([e0[i], e0[j]], 0); nappe([[g(t, s) for s in np.linspace(0, 1, 5)] for t in np.linspace(0, 1, 7)], 'noyau', [[(s*1.2, t) for s in np.linspace(0, 1, 5)] for t in np.linspace(0, 1, 7)], vers=(-q[0], 0, 2.24-q[2]), L=9)
    nappe([[(x, RM*sqrt(max(0, 1-(x/RM)**2))-.001, ZL0) for x in np.linspace(-WL, WL, 7)], [(x, yi, ZL0) for x in np.linspace(-WL, WL, 7)]], 'noyau', vers=(0, 0, 1)); nappe([[(x, RM*sqrt(max(0, 1-(x/RM)**2)), ZL1) for x in np.linspace(-WL, WL, 7)], [(x, yi, ZL1) for x in np.linspace(-WL, WL, 7)]], 'noyau', vers=(0, 0, -1))
    [tube([(x, 1.80, ZL0+.25), (x, 1.80, ZL1)], .011, 'ferr', 6) for x in (0,)]
Rc = 1.0; hel = lambda a, r=Rc, dz=.92: (r*cos(a), r*sin(a), a/dA*hM+dz); K = [2*pi*i/6 for i in range(7)]   # la corde, d'anneau en anneau
for a, b in zip(K, K[1:]):
    X = [hel(a+(b-a)*t, Rc-.02, .92-.055*sin(pi*t)) for t in np.linspace(0, 1, Lf(15, 7))]; tube(X, .017, 'corde', Lf(9, 5))
    if not LEGER: [tube([np.array(hel(a+(b-a)*t, Rc-.02, .92-.055*sin(pi*t)))+.0125*np.array((cos(a)*cos(t*95+f), sin(a)*cos(t*95+f), sin(t*95+f))) for t in np.linspace(0, 1, 90)], .0085, 'corde', 4) for f in (0, 2.1, 4.2)]
    c = np.array(hel(a)); e = np.array((cos(a), sin(a), 0)); tube([c+e*.085, c+e*.02], .012, 'ferr', 6); tt = np.array((-sin(a), cos(a), 0)); tube([c-e*.02+(e*cos(t)+np.array((0, 0, 1))*sin(t))*.034 for t in np.linspace(0, 2*pi, 13)], .0075, 'ferr', 6); lathe(*(c+e*.078+(0, 0, 0)), [(0, -.001), (.0, .001)], 'ferr', 6) if 0 else None
zB = aB/dA*hM+1.78; cB = np.array((cos(aB), sin(aB), 0))   # le hublot grillagé
with G.at(*(cB*(RM-.005))[:2], zB, rz=aB-pi/2):   # y vers le mur
    with G.at(0, 0, 0, rx=pi/2): lathe(0, 0, 0, [(.0, -.01), (.115, -.01), (.115, .022), (.100, .034), (.084, .036)], 'ferr', Lf(26, 12), ferme=False)
    for a in np.arange(3)*pi/3+pi/6: tube([(.095*cos(a)*q, -.034-.080*sqrt(max(0, 1-q*q)), .095*sin(a)*q) for q in np.linspace(-1, 1, 11)], .0048, 'ferr', 5)
    tube([(.066*cos(a), -.034-.058, .066*sin(a)) for a in np.linspace(0, 2*pi, 21)], .0042, 'ferr', 5); tube([(0, -.012, .10), (0, -.012, .5), (0, -.006, 1.2)], .008, 'ferr', 6)
    with dans('verre_vis'): boule(0, -.030, 0, .078, 'ampoule', (1, .80, 1), 16, 9)
with dans('verre_vis'): nappe([[(-.10, 1.94, z), (.10, 1.94, z)] for z in (ZL0+.32, ZL1-.06)], 'jour', vers=(0, -1, 0))
# ================================================================== le beffroi
gothique.LM = Lf(.62, 1.6); G.objet('beffroi'); W = 5.6; ZH = 14.2; OG = [Og(q*2.45, 8.3, 1.25, 1.1) for q in S2]
for q in range(4):
    with G.at(0, 0, 0, rz=q*pi/2), G.at(0, W, 0):
        perce(-W, W, 0, ZH, 0, [(o, .28, 2.3) for o in OG], 'murb')
        for o in OG:
            bande(o, [(.28, 0), (.24, .10), (.12, .14), (.10, .42), (0, .50), (0, 1.35)], 'taille', 12, 2.3); [tore(o, d, y, r, 'taille', 12, 2.35, 6) for d, y, r in ((.28, -.02, .075), (.11, .18, .055))]
            nappe([[(o.cx-1.6, -e, z), (o.cx+1.6, -e, z)] for e, z in ((0, 1.98), (.14, 2.08), (.14, 2.2), (0, 2.3), (-1.35, 2.42))], 'taille')
            for k in range(Lf(15, 9)):   # les abat-sons : des volets de chêne couverts de plomb, qui rabattent la voix des cloches vers la ville
                z = 2.75+k*(7.3/Lf(15, 9)); hw = 1.24 if z < o.hs else max(.05, 1.25*sqrt(max(0, 1-((z-o.hs)/(o.som()-o.hs))**1.6)))
                if hw > .2: bx_ = [(o.cx-hw, .62, z), (o.cx+hw, .62, z)]; nappe([[(o.cx-hw, .55, z+.30), (o.cx+hw, .55, z+.30)], [(o.cx-hw, 1.15, z-.16), (o.cx+hw, 1.15, z-.16)]], 'plombb', L=.7, vers=(0, .6, 1)); nappe([[(o.cx-hw, .55, z+.27), (o.cx+hw, .55, z+.27)], [(o.cx-hw, 1.15, z-.19), (o.cx+hw, 1.15, z-.19)]], 'chene2', [[(0, k), (0, k+2*hw)], [(.75, k), (.75, k+2*hw)]], L=.7, vers=(0, -.6, -1)); poutre((o.cx-hw, .545, z+.285), (o.cx+hw, .545, z+.285), .035, .05, 'chene2')
            for x in (-.62, 0, .62): poutre((o.cx+x, .50, 2.3), (o.cx+x, .50, o.haut(o.cx+x)-.02), .09, .09, 'chene2', up=(0, 1, 0))
            with dans('verre_bef'): nappe([[(o.cx-1.3, 1.32, 2.4), (o.cx+1.3, 1.32, 2.4)], [(o.cx-1.3, 1.32, 11.), (o.cx+1.3, 1.32, 11.)]], 'jour', L=9, vers=(0, -1, 0))
        col(0, -.10, 0, 12.2, .17, 'taille', Lf(10, 6)); [col(s*(W-.16), -.16, 0, 12.2, .21, 'taille', Lf(10, 6)) for s in S2]
        nappe([[(-W, -e, z), (W, -e, z)] for e, z in ((0, 12.2), (.10, 12.26), (.18, 12.4), (.18, 12.52), (0, 12.6))], 'taille', L=.5)
        for x in np.linspace(-W+.9, W-.9, 6): console(x, 0, 13.55, .20, 'taille')
for i in range(Lf(30, 15)): p = 2*W/Lf(30, 15); x = -W+i*p; e = .010*RN.random(); poutre((x+p/2, -W, -.04-e), (x+p/2, W, -.04-e), p-.012, .08, 'plancher', ch=.008, n=Lf(12, 5))   # le plancher, ses clous
if not LEGER: [boule(-W+(i+.5)*2*W/30+q*.10, y, .0-.0, .011, 'ferr', (1, 1, .35), 6, 4) for i in range(30) for y in (-4.4, -2.2, 0, 2.2, 4.4) for q in S2]
for y in np.linspace(-W+.7, W-.7, 7): poutre((-W, y, 13.85), (W, y, 13.85), .30, .34, 'chene')   # le plafond : solives et planches
for i in range(Lf(22, 11)): p = 2*W/Lf(22, 11); x = -W+i*p; poutre((x+p/2, -W, 14.06), (x+p/2, W, 14.06), p-.01, .07, 'plancher', ch=.008, n=Lf(10, 4))
# — la charpente qui porte le bourdon, sans toucher les murs : poteaux, croix de Saint-André, sommiers, liens courbes, brides de fer —
ZA = 6.5; B = 2.9; C = 2.35
for sx in S2:
    for sy in S2:
        poutre((sx*(B+.30), sy*(C+.45), 0), (sx*B, sy*C, ZA-.25), .42, .42, 'chene', up=(0, 1, 0)); bx(sx*(B+.30)-.34, sx*(B+.30)+.34, sy*(C+.45)-.34, sy*(C+.45)+.34, 0, .16, 'taille', .03); frette((sx*(B+.16), sy*(C+.24), 2.9), (-sx*.30, -sy*.45, 6.2), .42, .42, .10, up=(0, 1, 0)); frette((sx*(B+.02), sy*(C+.04), 5.9), (-sx*.30, -sy*.45, 6.2), .42, .42, .10, up=(0, 1, 0))
        poutre((sx*(B+.14), sy*(C-.10), 4.3), (sx*(B+.0), sy*(C-1.35), ZA-.42), .22, .24, 'chene2'); poutre((sx*(B-.10), sy*(C+.12), 4.5), (sx*(B-1.2), sy*(C+.02), ZA+.2), .20, .22, 'chene2')
    poutre((sx*(B+.02), -C-.75, ZA-.14), (sx*(B+.02), C+.75, ZA-.14), .46, .44, 'chene'); poutre((sx*(B+.28), -C-.7, .26), (sx*(B+.28), C+.7, .26), .34, .32, 'chene')
    for s in S2: poutre((sx*(B+.24+.03*s), -s*(C+.25), .55), (sx*(B+.05+.03*s), s*(C-.05), ZA-.55), .20, .26, 'chene2', up=(1, 0, 0))
    [frette((sx*(B+.02), y, ZA-.14), (0, 1, 0), .46, .44, .10) for y in (-1.5, 1.5)]
    bx(sx*(B+.02)-.16, sx*(B+.02)+.16, -.30, .30, ZA+.08, ZA+.16, 'ferr', .02)   # le palier où tourne l'axe
    with G.at(sx*(B+.02), 0, ZA+.27, ry=pi/2): lathe(0, 0, -.13, [(.075, 0), (.19, 0), (.20, .02), (.20, .24), (.19, .26), (.075, .26)], 'bronze2', Lf(24, 12))
    for q in S2: lathe(sx*(B+.02), q*.24, ZA+.16, [(.035, 0), (.035, .05), (.0, .06)], 'ferr', 6)
for sy in S2:
    poutre((-B-.7, sy*C, ZA+.30), (B+.7, sy*C, ZA+.30), .36, .38, 'chene'); poutre((-B-.6, sy*(C+.42), .26), (B+.6, sy*(C+.42), .26), .32, .30, 'chene')
    for s in S2: poutre((-s*(B+.1), sy*(C+.36+.03*s), .7), (s*(B-.15), sy*(C+.10+.03*s), ZA-.2), .20, .26, 'chene2', up=(0, 1, 0))
    [cheville((sx*B, sy*(C+.24), ZA-.9+k*.18), (0, sy, 0)) for sx in S2 for k in range(3)]
for a, b in (((-4.6, -4.7, 0), (-4.6, 4.2, 5.6)),):   # l'échelle de meunier vers les autres cloches
    for e in (-.42, .42): poutre((a[0]+e, a[1], a[2]), (b[0]+e, b[1], b[2]), .07, .22, 'chene2')
    for k in range(1, 22): t = k/22; y, z = a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t; poutre((a[0]-.40, y, z), (a[0]+.40, y, z), .20, .04, 'plancher', ch=.006, n=1)
    lisr([(a[0]+.5, a[1]+.3, .9), (a[0]+.5, 0, 3.75), (b[0]+.5, b[1]-.3, 6.3)], .03, 'chene2', 8, 6); [poutre((a[0]+.5, a[1]+.3+k*2.05, .1+k*1.29), (a[0]+.5, a[1]+.3+k*2.05, 1.0+k*1.29), .05, .05, 'chene2', up=(0, 1, 0)) for k in range(5)]
bx(3.75, 4.75, 1.4, 2.3, 0, .55, 'verdi', .03); lathe(4.1, 1.85, .55, [(.0, 0), (.24, 0), (.24, .5), (.20, .56), (0, .56)], 'verdi', Lf(22, 12))   # le moteur électrique, sa chaîne vers la roue
[tube([(3.62+.0, 1.75+q*.17, .75), (3.40, q*.95+.0, ZA+.27)], .018, 'ferr', 6) for q in S2]; tube([(3.9, 1.85, .82), (3.55, 1.85, .82)], .05, 'ferr', 10)
with G.at(3.62, 1.75, .78, ry=pi/2): lathe(0, 0, -.03, [(.05, 0), (.19, 0), (.19, .06), (.05, .06)], 'ferr', Lf(20, 12))
for x, y in ((-3.9, 4.6), (4.6, -4.4)):   # deux lampes pendues, sous leur abat-jour d'émail
    tube([(x, y, 13.7), (x, y, 8.1)], .010, 'ferr', 5); lathe(x, y, 7.9, [(.05, .22), (.07, .16), (.30, .02), (.31, 0), (.29, .015), (.05, .14)], 'verdi', Lf(24, 12), ferme=False)
    with dans('verre_bef'): boule(x, y, 7.95, .075, 'ampoule', nu=12, nv=8)
for k in range(Lf(7, 3)):   # des cordes lovées, un seau, une burette d'huile : la vie du sonneur
    pass
for k in range(5): tube([(3.4+(.34+.012*sin(5*a))*cos(a), -4.3+(.34+.012*sin(5*a))*sin(a), .03+k*.045) for a in np.linspace(0, 2*pi, Lf(33, 17))], .022, 'corde', 6)
lathe(2.5, -4.7, 0, [(.13, 0), (.17, .30), (.175, .31), (.165, .31), (.125, .02), (0, .02)], 'plombb', Lf(22, 12), ferme=False); tube([(2.5+.17*cos(a), -4.7, .31+.17*sin(a)) for a in np.linspace(0, pi, 13)], .006, 'ferr', 5)
# ================================================================== Emmanuel : le mouton, la couronne, la robe et ses ornements (l'axe est à l'origine)
gothique.LM = Lf(.30, .8); G.objet('or_cloche'); zC = -.62; R0 = 1.31; HC = 2.18
PR = [(1.00, 0), (1.005, .030), (.985, .085), (.940, .150), (.880, .235), (.815, .33), (.760, .43), (.712, .55), (.672, .68), (.640, .82), (.612, .95), (.590, .99), (.545, 1.015), (.42, 1.035), (.20, 1.050), (0, 1.052)]; rz = lambda v: np.interp(v, [q for _, q in PR[:12]], [r for r, _ in PR[:12]])*R0; zc = lambda v: zC-HC+v*HC
Rp = [(rz(v), zc(v)) for v in np.linspace(0, .99, Lf(44, 18))]+[(r*R0, zc(v)) for r, v in PR[12:]]; lathe(0, 0, 0, Rp, 'bronze', Lf(96, 40), L=9, ferme=False)
lathe(0, 0, 0, [(R0*1.0, zc(0)), (R0*.90, zc(.005)), (R0*.845, zc(.10)), (R0*.76, zc(.28)), (R0*.64, zc(.52)), (R0*.55, zc(.80)), (R0*.46, zc(.93)), (0, zc(.965))], 'bronze', Lf(64, 28), L=9, ferme=False)
filet = lambda v, r, m='bronze2': tube([(rz(v)*cos(a), rz(v)*sin(a), zc(v)) for a in np.linspace(0, 2*pi, Lf(97, 41))], r, m, Lf(7, 4))
for v, r in ((.045, .014), (.115, .022), (.135, .012), (.155, .012), (.30, .012), (.32, .020), (.34, .012), (.70, .010), (.715, .016), (.73, .010), (.84, .010), (.855, .014), (.955, .020), (.975, .012)): filet(v, r)
def surc(a, v, e=.0): r = rz(v)+e; return (r*sin(a), -r*cos(a), zc(v))
def lys(a, v, s, m='bronze2'):
    f = lambda x, z, e: surc(a+x*s/rz(v), v+z*s/HC, e)
    lisr([f(0, -.5, .004), f(0, -.05, .012), f(0, .35, .010), f(0, .62, .002)], [.10*s, .13*s, .15*s, .01*s], m, 6, 3); [lisr([f(q*.05, -.12, .006), f(q*.22, .22, .010), f(q*.44, .26, .008), f(q*.50, .02, .004)], [.07*s, .11*s, .09*s, .03*s], m, 6, 3) for q in S2]; lisr([f(-.24, -.14, .010), f(.24, -.14, .010)], .05*s, m, 5, 1); [lisr([f(q*.05, -.18, .006), f(q*.26, -.42, .004)], [.06*s, .03*s], m, 5, 2) for q in S2]
[lys(a, .785, .16) for a in np.arange(Lf(28, 14))*2*pi/Lf(28, 14)]; [boule(*surc(a, .905, .004), .020, 'bronze2', nu=8, nv=5) for a in np.arange(Lf(54, 26))*2*pi/Lf(54, 26)]
for a in np.arange(Lf(40, 20))*2*pi/Lf(40, 20):   # la frise de feuillage au bas de la robe
    w = 2*pi/Lf(40, 20); lisr([surc(a+w*t, .225+.028*sin(2*pi*t), .006) for t in np.linspace(0, 1, 9)], .011, 'bronze2', 5, 1); [boule(*surc(a+w*(.25+.5*q), .225+(-.012 if q == 0 else .012), .006), .026, 'bronze2', (1, 1, .8), 7, 5) for q in (0, 1)]
def ecrit(t, v, h, a0=0, tour=False):   # les lettres fondues avec la cloche
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.size = 1; c.extrude = .0; c.resolution_u = 2; c.space_character = 1.12; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); me = o.to_mesh(); me.calc_loop_triangles(); X = np.array([q.co[:] for q in me.vertices]); T = np.array([q.vertices[:] for q in me.loop_triangles]); x0, x1 = X[:, 0].min(), X[:, 0].max(); k = 2*pi/(x1-x0+1.2) if tour else h/rz(v)
    f = lambda e: np.array([surc(a0+(x-(x0+x1)/2)*k, v+(y-.35)*h/HC, e) for x, y, _ in X]); n = len(X); E = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); u, c_ = np.unique(E, axis=0, return_counts=True); b = u[c_ == 1]; G.add(np.concatenate([f(.016), f(-.004)]), [T, np.concatenate([np.c_[b, b[:, ::-1]+n]])], 'bronze2', L=9); o.to_mesh_clear()
ecrit('EMMANVEL  *  LVDOVICA  *  THERESIA  *  PARISIIS  *', .665, .105, tour=True); ecrit('EMMANVEL', .425, .17)
with G.at(0, 0, 0):   # la croix rayonnante au milieu de la robe, une fleur de lis de chaque côté
    lisr([surc(0, .51, .012), surc(0, .625, .012)], .022, 'bronze2', 7, 2); lisr([surc(-.085, .592, .012), surc(.085, .592, .012)], .022, 'bronze2', 7, 2); [lys(q*.34, .55, .30) for q in S2]; [lys(pi+q*.34, .52, .30) for q in S2]
for k in range(6):   # la couronne : six anses à mascaron
    a = k*pi/3+pi/6; d = np.array((cos(a), sin(a), 0)); lisr([d*.44+(0, 0, zC+.06), d*.54+(0, 0, zC+.24), d*.42+(0, 0, zC+.42), d*.18+(0, 0, zC+.46)], [.085, .075, .075, .085], 'bronze', Lf(12, 7), 6); boule(*(d*.60+(0, 0, zC+.25)), .055, 'bronze2', (1, 1, 1.25), 9, 6)
lathe(0, 0, zC, [(.24, .06), (.20, .2), (.20, .5)], 'bronze', Lf(20, 10), ferme=False)
G.objet('mouton')
poutre((-1.95, 0, .18), (1.95, 0, .18), .60, .62, 'chene'); poutre((-1.55, 0, .62), (1.55, 0, .62), .54, .28, 'chene'); poutre((-1.05, 0, .86), (1.05, 0, .86), .46, .22, 'chene')
for x in (-1.75, -1.2, 1.2, 1.75): frette((x, 0, .18), (1, 0, 0), .60, .62, .11, .02)
for x in (-.75, -.36, .36, .75):   # les brides qui tiennent les anses, leurs écrous au-dessus
    for q in S2: tube([(x, q*.33, zC+.40), (x, q*.33, 1.05)], .026, 'ferr', 8); lathe(x, q*.33, 1.0, [(.055, 0), (.055, .06), (.03, .07), (.03, .13), (0, .13)], 'ferr', 6)
    bx(x-.06, x+.06, -.40, .40, .97, 1.0, 'ferr', .008); bx(x-.05, x+.05, -.37, .37, zC+.35, zC+.40, 'ferr', .008)
for q in S2:
    with G.at(q*1.95, 0, 0, ry=pi/2): lathe(0, 0, -.05 if q > 0 else -1.12, [(.075, 0), (.075, 1.17)], 'ferr', Lf(18, 10))
    [bx(q*1.35-.5, q*1.35+.5, s*.31-.012, s*.31+.012, -.05, .06, 'ferr', .006) for s in S2]
with G.at(3.40, 0, 0, ry=pi/2):   # la grande roue
    tube([(1.0*cos(a), 1.0*sin(a), 0) for a in np.linspace(0, 2*pi, Lf(49, 25))], .035, 'ferr', 8); lathe(0, 0, -.07, [(.10, 0), (.14, 0), (.14, .14), (.10, .14)], 'ferr', 16); [tube([(.12*cos(a), .12*sin(a), 0), (1.0*cos(a), 1.0*sin(a), 0)], .022, 'ferr', 7) for a in np.arange(8)*pi/4]
G.objet('or_battant')   # le battant : cinq cents kilos, son cuir, sa poire
lisr([(0, 0, 0), (0, 0, -.7), (0, 0, -1.25), (0, 0, -1.62)], [.055, .060, .085, .10], 'ferr', Lf(14, 8), 5); boule(0, 0, -1.70, .20, 'ferr', (1, 1, 1.15), Lf(20, 10), Lf(14, 7)); lisr([(0, 0, -1.85), (0, 0, -2.05), (0, 0, -2.12)], [.09, .07, .05], 'ferr', 10, 3); tube([(.09*cos(a), 0, .02+.09*sin(a)) for a in np.linspace(0, 2*pi, 17)], .035, 'corde', 7)
# ================================================================== la lumière
NOMS = ['vis', 'beffroi', 'or_cloche', 'mouton', 'or_battant', 'verre_vis', 'verre_bef']
if __name__ == '__main__':
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/tour.pkl'
    if LEGER:
        A = pickle.load(open(TMP, 'rb')); [D0[n].update(J=np.full((len(D0[n]['V']), 3), .6), L=np.zeros((len(D0[n]['V']), 3))) if n.startswith('verre') else copier(D0[n], A[n]) for n in NOMS]
    else:
        ref = {}
        def monter(quoi):
            scene(); bpy.context.scene.cycles.max_bounces = 6; ME = {}
            for n in quoi: o, D = poser(n); D0[n] = D; ref[n] = o
        def pas(noms, cle, r):
            for n in noms: D = D0[n]; c = remplir(D, cuire(ref[n], SPP)); D[cle] = lisse(D, c, r=r); print(n, cle, np.percentile(D[cle].mean(1), [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        monter(['vis']); col_ = bpy.context.scene.collection
        for k in S2: o = bpy.data.objects.new('v', ref['vis'].data); o.location = (0, 0, k*H); col_.objects.link(o)
        fond((.8, .88, 1.), .02); X = [surface((0, 2.3, ZL0+.9+k*H), (0, 0, ZL0+.1+k*H), .30, 1.0, 520, (1., .90, .74)) for k in (-1, 0, 1)]; X = [o for o in bpy.data.objects if o.type == 'LIGHT']; pas(['vis'], 'J', .07)
        for o in X: o.hide_render = True
        fond((1., .7, .45), .006); [lampe((*(cB*.84)[:2], zB+k*H), 60, (1., .68, .36), .07) for k in (-1, 0, 1)]; pas(['vis'], 'L', .07)
        monter(['beffroi', 'or_cloche', 'mouton', 'or_battant'])
        for n in ('or_cloche', 'mouton'): ref[n].location = (0, 0, ZA+.27)
        ref['or_battant'].location = (0, 0, ZA+.27+zc(.93)); fond((.8, .88, 1.), .025)
        for q in range(4):
            for o in OG: a = q*pi/2; R_z = lambda x, y: (x*cos(a)-y*sin(a), x*sin(a)+y*cos(a)); P0 = R_z(o.cx, W+1.45); P1 = R_z(o.cx*.8, 0); surface((*P0, 7.2), (*P1, 2.2), 2.5, 8.5, 1500 if q in (1, 2) else 700, (1., .88, .70) if q in (1, 2) else (.74, .85, 1.))
        X = [o for o in bpy.data.objects if o.type == 'LIGHT']; bas = ['beffroi', 'mouton', 'or_cloche', 'or_battant']; pas(bas, 'J', .10)
        for o in X: o.hide_render = True
        fond((1., .7, .45), .006); [lampe((x, y, z), E_, (1., .70, .38), .12) for x, y, z, E_ in ((-3.9, 4.6, 7.8, 900), (4.6, -4.4, 7.8, 900), (0, 0, .7, 260))]; pas(bas, 'L', .10)
        for n in NOMS:
            if n.startswith('verre'): D0[n].update(J=np.full((len(D0[n]['V']), 3), .6), L=np.zeros((len(D0[n]['V']), 3)))
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/tour{'-l' if LEGER else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

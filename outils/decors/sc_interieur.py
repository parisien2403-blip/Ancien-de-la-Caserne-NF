# L'intérieur du Sacré-Cœur en 1990 : la nef courte, la grande coupole sur ses pendentifs, les bras, le chœur et sa mosaïque, le déambulatoire, l'orgue, l'autel
#   python sc_interieur.py <dossier> [échantillons] [leger|compte]     le repère de sacrecoeur.py ; la moitié droite (x > 0) est retournée pour faire l'autre
import sys, os, time, pickle, re; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); from gothique import *; from gothique import _maillage; import sculpt, statues
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/sc_interieur.pkl'; _q = open(ICI+'/sacrecoeur.py').read(); Lf = lambda a, b: b if LEGER else a; S2 = (-1, 1)
for n, c, t, e in (('nef', '#f0eadc', 'calcaire', 3.), ('nef2', '#e6dfd0', 'calcaire', 3.), ('taille', '#f2ecdf', None, 1.6), ('sculpte', '#f6f0e4', None, 1.6), ('voutain', '#ece5d6', 'calcaire', 2.4), ('statue', '#efe9dc', None, 1.6), ('vitr', '#ffffff', 'vitrail', 1.), ('chene', '#7a5232', 'taille', 1.6), ('chenef', '#5c3a20', 'taille', 1.6), ('mosa', '#ffffff', 'mosaique', 1.), ('dallage', '#ffffff', 'dallage2', 2.4)): mat(n, c, tex=t, ech=e)
for n, c in (('dore', '#d0a548'), ('dor2', '#8f6a26'), ('marbre', '#ece8e0'), ('marbr', '#8f3f36'), ('marbv', '#4d6b58'), ('marbn', '#33333a'), ('etain', '#b9bdc0'), ('etain2', '#90959a'), ('cire', '#f4ecd6'), ('flamme', '#fff0b8'), ('velours', '#8a1f26'), ('lin', '#f6f3ea'), ('noir', '#121110'), ('abri', '#4a463f'), ('fer', '#26241f'), ('bronze', '#5d4a31'), ('argent', '#d8dcde'), ('bleu', '#2d4f96')): mat(n, c)
A7, ZN, RA = 7.6, 14., 7.6; YF, Y1, Y2, YA = -13.5, .4, 15.6, 28.; XE = 19.5
P1 = lambda cx, hs, hw: Og(cx, hs, hw, 0.)
exec(_q[_q.index("def billettes("):_q.index("def fen(")]); 
def face(x, y, a): return G.at(x, y, 0, rz=a)   # on regarde le mur : a = 0 vers le fond, pi/2 : le mur est à droite… 
def arc(o, y=0., zb=0., ep=.9, k=1):   # une arcade : l'intrados, deux boudins, les colonnettes, les billettes
    bande(o, [(.42, y), (.40, y-.08), (.26, y-.10), (.24, y+.08), (.08, y+.10), (.06, y+.22), (0, y+.24), (0, y+ep)], 'taille', 14, zb); tore(o, .33, y-.05, .07, 'sculpte', 14, None, 6); tore(o, .15, y+.12, .06, 'sculpte', 14, None, 6)
    if k: [colo(o.cx+s*(o.hw+.15), y+.10, zb, o.hs, .13) for s in S2]; LEGER or billettes(o, .50, y-.02, .10, .30)
def arete(x0, x1, y0, y1, zs, h, m='voutain', n=None):   # la voûte d'arêtes romane : deux berceaux qui se croisent
    n = n or Lf(15, 9); c = lambda v, a, b: h*math.sqrt(max(0, 1-((2*v-a-b)/(b-a))**2)); U = (1-np.cos(np.linspace(0, pi, n)))/2; nappe([[(x0+(x1-x0)*u, y0+(y1-y0)*v, zs+max(c(x0+(x1-x0)*u, x0, x1), c(y0+(y1-y0)*v, y0, y1))) for u in U] for v in U], m, vers=(0, 0, -1), L=2.)
    for p, q in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))): tube([(p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u, zs+h*math.sqrt(max(0, 1-(2*u-1)**2))-.03) for u in U], .10, 'sculpte', 6)
    boule((x0+x1)/2, (y0+y1)/2, zs+h-.05, .30, 'sculpte', (1, 1, .5), 12, 6); boule((x0+x1)/2, (y0+y1)/2, zs+h-.18, .13, 'dore', nu=8, nv=5)
def vitre(o, zb, y, nom, k=0):   # une feuille de verre peint : huit saints dans la planche (outils/decors/vitrail.py)
    with dans(nom): n = 13; X = np.linspace(-1, 1, n)*o.hw*.999; top = o.haut(o.cx); h = top-zb; u0 = (k % 8)/8; ext = min(.994, h/(2*o.hw)/4*1.03); vh = .997 if ext > .8 else .86+.10*min(1, max(0, (ext-.4)/.4)); nappe([[(o.cx+x, y, zb+(o.haut(o.cx+x)-zb)*q) for x in X] for q in np.linspace(0, 1, 9)], 'vitr', uv=[[(u0+(.5+.485*x/o.hw)/8, vh-ext+ext*(o.haut(o.cx+x)-zb)*q/h) for x in X] for q in np.linspace(0, 1, 9)], vers=(0, -1, 0), L=9)
def vitrail(cx, zb, hs, hw, nom, y=0., k=0):   # la baie romane, ses colonnettes, son vitrail à médaillons
    o = P1(cx, hs, hw); bande(o, [(.34, y), (.30, y-.06), (.18, y-.06), (.16, y+.14), (0, y+.18), (0, y+.55)], 'taille', 12, zb); tore(o, .24, y-.05, .06, 'sculpte', 12, zb, 6); [colo(cx+s*(hw+.06), y+.10, zb, hs, .09) for s in S2]; vitre(o, zb, y+.42, nom, k); nappe([[(x, y+e, z) for x in (cx-hw-.4, cx+hw+.4)] for e, z in ((0, zb-.30), (-.14, zb-.2), (-.14, zb-.08), (.5, zb+.02))], 'taille', vers=(0, -1, .5)); return o
def cierge(x, y, z, h=.5, r=.03): lathe(x, y, z, [(r, 0), (r, h)], 'cire', 7, L=9)
def chand(x, y, z, h=1.0): lathe(x, y, z, [(.17, 0), (.17, .04), (.07, .12), (.04, .22), (.075, h*.4), (.035, h*.5), (.035, h*.9), (.10, h*.95), (.11, h)], 'dore', 10, L=9); cierge(x, y, z+h, .55); LEGER or boule(x, y, z+h+.60, .035, 'flamme', (1, 1, 1.7), 6, 5)
def cordon(x0, x1, z, y=0., e=.22): nappe([[(x, y-s*e, z+h) for x in np.linspace(x0, x1, max(2, int((x1-x0)/1.5)))] for s, h in ((0, -.30), (.5, -.22), (.55, -.10), (1, 0), (1, .12), (0, .16))], 'taille', vers=(0, -1, 0)); LEGER or [bx(x, x+.13, y-e*.62, y, z-.26, z-.10, 'sculpte', .02, L=9) for x in np.arange(x0+.1, x1-.1, .34)]
def cote(y0, y1, sg, n=2, hw=2.35):   # le mur de la nef (ou du chœur), face à l'axe : les arcades, la tribune, la corniche
    c, l = (y0+y1)/2, (y1-y0)/2
    with face(A7, c, -pi/2):
        X = [(i-(n-1)/2)*2*l/n for i in range(n)]; B = [P1(q, 5.6, hw) for q in X]; perce(-l, l, 0, 9.2, 0, [(b, .42, 0) for b in B], 'nef'); [arc(b, 0, 0, 1.1) for b in B]; cordon(-l, l, 9.3); cordon(-l, l, ZN-.12, e=.34)
        T = [P1(q+p*1.12, 11.4, .88) for q in X for p in S2]; perce(-l, l, 9.2, ZN, 0, [(b, .14, 9.8) for b in T], 'nef'); nappe([[(x, .95, z) for x in (-l, l)] for z in (9.3, ZN)], 'nef2', vers=(0, -1, 0), L=3); nappe([[(x, y, 9.8) for x in (-l, l)] for y in (.0, .95)], 'taille', vers=(0, 0, 1))
        for b in T: bande(b, [(.14, 0), (.10, -.04), (0, .04), (0, .35)], 'taille', 9, 9.8); [colo(b.cx+s*(b.hw+.06), .06, 9.8, 11.4, .085) for s in S2]
        grille_(-l, l, .12, 9.8, .9)
        with G.at(0, 1.1, 0, rz=pi): perce(-l, l, 0, 9.4, 0, [(b, .3, 0) for b in B], 'nef2'); [tore(b, .15, -.02, .08, 'sculpte', 12, 0, 6) for b in B]
        for q in [x for a, b in zip(X, X[1:]) for x in ((a+b)/2,)]+[-l+.25, l-.25]: colo(q, -.16, 0, ZN-.35, .20)
def grille_(x0, x1, y, z, h): n = max(2, int((x1-x0)/.42)); bx(x0, x1, y-.05, y+.05, z+h-.10, z+h, 'taille', .02, L=9); [lathe(x, y, z, [(.05, 0), (.03, .1), (.055, h*.45), (.03, h*.8), (.05, h-.1)], 'taille', 6, L=9) for x in np.linspace(x0+.15, x1-.15, n if not LEGER else n//2)]
def berceau(y0, y1, n):   # le berceau de la nef (la moitié), ses doubleaux
    T = np.linspace(0, pi/2, Lf(13, 8)); nappe([[(A7*math.cos(t), y, ZN+A7*math.sin(t)) for t in T] for y in np.linspace(y0, y1, max(3, int((y1-y0)/1.2)))], 'voutain', uv=[[(y, A7*t) for t in T] for y in np.linspace(y0, y1, max(3, int((y1-y0)/1.2)))], vers=(-1, 0, -1), L=2)
    for y in np.linspace(y0, y1, n+1): [tube([((A7-e)*math.cos(t), y+q, ZN+(A7-e)*math.sin(t)) for t in np.linspace(0, pi/2, Lf(15, 9))], r, 'sculpte', 7) for e, q, r in ((.0, 0, .30), (.26, -.16, .09), (.26, .16, .09))]; colo(A7-.16, y, 0, ZN, .22)
# ================================================================== la nef et le chœur (moitié droite)
G.objet('nef_'); cote(YF, Y1, 1); berceau(YF, Y1, 2)
G.objet('choeur_'); cote(Y2, YA, 1, 2, 2.1); berceau(Y2, YA, 2)
# ================================================================== les bas-côtés : la voûte d'arêtes, les vitraux du dehors, l'autel de chapelle
G.objet('bas_')
for (y0, y1, n0) in ((YF, Y1, 0), (Y2, YA, 1)):
    ym = (y0+y1)/2; [arete(8.7, XE, a, b, 6.6, 3.4) for a, b in ((y0, ym), (ym, y1))]; [bx(8.7, XE, y-.22, y+.22, 9.75, 10.1, 'taille', .04, L=2) for y in (ym,)]
    with face(XE, ym, -pi/2):
        l = (y1-y0)/2; O_ = [P1(q, 6.6, 1.15) for q in (-l/2, l/2)]; perce(-l, l, 0, 10.2, 0, [(o, .34, 3.3) for o in O_], 'nef2'); [vitrail(o.cx, 3.3, 6.6, 1.15, 'verre_c', 0, i+n0*2) for i, o in enumerate(O_)]; cordon(-l, l, 2.75); [colo(q, -.12, 0, 6.7, .2) for q in (-l+.2, 0, l-.2)]
        for q in (-l/2, l/2):   # l'autel de la chapelle : le tombeau de marbre, le retable bas, la croix
            bx(q-1.2, q+1.2, -1.25, -.25, 0, .16, 'marbre', .02, L=9); bx(q-1.0, q+1.0, -1.05, -.30, .16, 1.05, 'marbr' if q < 0 else 'marbv', .03, L=9); bx(q-1.1, q+1.1, -1.12, -.22, 1.05, 1.17, 'marbre', .02, L=9); [lathe(q+p*.85, -1.02, .18, [(.07, 0), (.05, .06), (.05, .75), (.08, .85)], 'dore', 9, L=9) for p in S2]; bx(q-.9, q+.9, -.42, -.22, 1.17, 1.62, 'marbre', .02, L=9); bx(q-.03, q+.03, -.40, -.34, 1.62, 2.45, 'dore', .008, L=9); bx(q-.22, q+.22, -.40, -.34, 2.12, 2.18, 'dore', .008, L=9); [cierge(q+p*x, -.36, 1.62, .34) for p in S2 for x in (.35, .65)]
with face(14.1, YF, pi): perce(-5.4, 5.4, 0, 10.2, 0, [(P1(1.6, 3.4, 1.0), .3, 0)], 'nef2'); o = P1(1.6, 3.4, 1.0); bande(o, [(.30, 0), (.24, -.06), (.08, .1), (0, .16), (0, .4)], 'taille', 9, 0); plein(o, .32, 'chene', .02)
with face((13.+XE)/2, YA, 0): perce(-3.3, 3.3, 0, 10.2, 0, [], 'nef2')
# ================================================================== la croisée : la pile, les grands arcs, les pendentifs, le bras et sa verrière
G.objet('pile_')
for y, a in ((Y1, pi), (Y2, 0)):   # les flancs de la pile, tournés vers le bras
    with face(9.55, y, a): mur(-1.95, 1.95, 0, ZN, 0, 'nef'); [colo(q, -.14, 0, ZN-.3, .22) for q in (-1.5, 1.5)]; cordon(-1.95, 1.95, 9.3); cordon(-1.95, 1.95, ZN-.12, e=.34); LEGER or (console(0, -.05, 3.2, .5, 'sculpte'), pose('apotre1' if a else 'apotre3', 0, -.42, 3.2, 3.3, 'statue'), dais(0, -.42, 7.0, .55))
    with face(15.5, y, a): b = P1(0, 5.6, 2.6); perce(-4.0, 4.0, 0, 9.2, 0, [(b, .42, 0)], 'nef'); arc(b, 0, 0, 1.0); perce(-4., 4., 9.2, ZN, 0, [(P1(q, 11.4, .8), .14, 9.8) for q in (-2.2, 0, 2.2)], 'nef'); cordon(-4., 4., 9.3); cordon(-4., 4., ZN-.12, e=.34); nappe([[(x, .9, z) for x in (-4, 4)] for z in (9.3, ZN)], 'nef2', vers=(0, -1, 0), L=3); [(bande(P1(q, 11.4, .8), [(.14, 0), (.1, -.04), (0, .04), (0, .35)], 'taille', 9, 9.8), [colo(q+s*.86, .06, 9.8, 11.4, .085) for s in S2]) for q in (-2.2, 0, 2.2)]
T_ = np.linspace(0, pi, Lf(25, 15)); YC, B7 = 8., 7.6   # le berceau du bras
nappe([[(x, YC-B7*math.cos(t), ZN+B7*math.sin(t)) for t in T_] for x in np.linspace(A7, XE, 9)], 'voutain', uv=[[(x, B7*t) for t in T_] for x in np.linspace(A7, XE, 9)], vers=(0, 0, -1), L=2)
for x in (11.5, XE-.1): [tube([(x+q, YC-(B7-e)*math.cos(t), ZN+(B7-e)*math.sin(t)) for t in T_], r, 'sculpte', 7) for e, q, r in ((0, 0, .28), (.24, -.15, .09), (.24, .15, .09))]
tube([(A7, YC-(B7-.02)*math.cos(t), ZN+(B7-.02)*math.sin(t)) for t in T_], .22, 'sculpte', 7)
for y in (Y1, Y2): tube([((A7-.02)*math.cos(t), y, ZN+(A7-.02)*math.sin(t)) for t in np.linspace(0, pi/2, Lf(15, 9))], .22, 'sculpte', 7)
for sy in S2:   # le pendentif : la sphère qui passe du carré au cercle
    R2 = A7*math.sqrt(2); O = []
    for a in np.linspace(0, pi/2, Lf(15, 9)):
        zb = math.sqrt(max(0, R2*R2-(A7/max(math.cos(a), math.sin(a)))**2)); l = []
        for k in np.linspace(0, 1, Lf(9, 6)): z = zb+(A7-zb)*k; r = math.sqrt(max(0, R2*R2-z*z)); l.append((r*math.cos(a), YC+sy*r*math.sin(a), ZN+z))
        O.append(l)
    nappe(O, 'voutain', vers=(-1, -sy, -.5), L=2); q = A7*.80; LEGER or [pose('ange2', q-.02, YC+sy*q-.0, 18.2, 3.0, 'statue', rz=(-3*pi/4 if sy > 0 else -pi/4)+0)]
with face(XE, YC, -pi/2):   # le mur du bras : la verrière à trois baies, la rosace, les fenêtres basses
    TT = [P1(-2.9, 15.6, 1.1), P1(0, 16.6, 1.25), P1(2.9, 15.6, 1.1)]; W_ = 7.6
    perce(-W_, W_, 9.2, ZN, 0, [(P1(q, 13.99, 1.35), 0, 11.2) for q in ()], 'nef2'); L_ = lambda x: ZN+math.sqrt(max(0, W_*W_-x*x))
    X = sorted(set(np.linspace(-W_, W_, 31).round(4)) | {round(o.cx+s*o.hw, 4) for o in TT for s in S2})
    for a, b in zip(X, X[1:]):
        o = next((o for o in TT if o.cx-o.hw-1e-3 <= (a+b)/2 <= o.cx+o.hw+1e-3), None); lo = [(o.haut(x) if o else ZN) for x in (a, b)]; hi = [max(l, L_(x)) for l, x in zip(lo, (a, b))]; nappe([[(a, 0, lo[0]+(hi[0]-lo[0])*k), (b, 0, lo[1]+(hi[1]-lo[1])*k)] for k in np.linspace(0, 1, 4)], 'nef2', vers=(0, -1, 0))
    [vitrail(o.cx, ZN+.35, o.hs, o.hw, 'verre_c', 0, i) for i, o in enumerate(TT)]; mur(-W_, W_, 0, 9.2, 0, 'nef2'); cordon(-W_, W_, 9.3); cordon(-W_, W_, ZN-.12, e=.34); [vitre(P1(q, 5.8, 1.0), 2.9, -.02, 'verre_c', 3+i) for i, q in enumerate((-4.6, 4.6))]; [tore(P1(q, 5.8, 1.0), .08, -.06, .12, 'sculpte', 12, 2.9, 7) for q in (-4.6, 4.6)]
    # le grand autel du bras : le retable à colonnes, la statue sous son arc
    bx(-2.6, 2.6, -2.6, 0, 0, .18, 'marbre', .03, L=2); bx(-2.1, 2.1, -2.1, 0, .18, .36, 'marbre', .03, L=2); bx(-1.5, 1.5, -1.5, -.6, .36, 1.35, 'marbv', .03, L=2); bx(-1.65, 1.65, -1.6, -.5, 1.35, 1.48, 'marbre', .02, L=2); bx(-2., 2., -.55, 0, .36, 2.3, 'marbre', .03, L=2); o = P1(0, 5.4, 1.15); arc(o, -.35, 2.3, .3, 0); plein(o, -.06, 'bleu', 2.3); [colo(s*1.55, -.42, 2.3, 5.4, .16) for s in S2]; pose('vierge', 0, -.42, 2.35, 3.3, 'argent')
    nappe([[(s*x, -.5, z) for s, x in ((-1, 2.1), (1, 2.1))] for z in (6.95, 7.2)], 'taille', vers=(0, -1, 0)); [tube([(s*2.1, -.45, 7.0), (0, -.45, 8.7)], .13, 'taille', 7) for s in S2]
# ================================================================== le tambour et la coupole (moitié)
G.objet('coupole_'); a_ = np.linspace(-pi/2, pi/2, Lf(41, 25)); cyl_ = lambda P, m, L=2.5: nappe([[(r*math.cos(a), YC+r*math.sin(a), z) for a in a_] for r, z in P], m, uv=[[(r*a, z) for a in a_] for r, z in P], vers=(-1, 0, 0), L=L)
ZC = ZN+A7; cyl_([(A7+.05, ZC-.05), (A7-.10, ZC+.1), (A7-.12, ZC+.35), (A7-.42, ZC+.55), (A7-.42, ZC+.8), (A7+.7, ZC+.82)], 'taille'); cyl_([(8.3, ZC+.8), (8.3, 25), (8.3, 28.4)], 'nef2'); cyl_([(7.55, 27.9), (7.4, 28.1), (7.3, 28.4), (7.3, 28.7), (7.6, 28.75), (7.6, 30.5), (7.6, 33.6), (7.45, 33.7), (7.3, 34.0), (7.3, 34.25), (7.6, 34.3)], 'nef'); cyl_([(7.6, 41.5), (7.45, 41.7), (7.2, 42.0), (7.2, 42.3), (7.6, 42.4)], 'taille')
cyl_([(7.35, 27.96), (8.45, 27.97)], 'taille'); cyl_([(7.25, 28.42), (8.45, 28.43)], 'taille')
n = 16
for i in range(n//2):
    a = -pi/2+(i+.5)*2*pi/n; w = A7*math.tan(pi/n)*1.0
    with G.at(A7*math.cos(a), YC+A7*math.sin(a), 0, rz=a-pi/2):
        for q in S2: b = P1(q*w/2, 26.3, w/2-.16); bande(b, [(.1, 0), (0, .06), (0, .5)], 'taille', 7, ZC+.8); perce(q*w/2-w/2, q*w/2+w/2, 26.0, 27.95, 0, [(b, .1, 26.0)], 'nef'); colo(q*w/2-w/2 if q > 0 else -w, .06, ZC+.8, 26.4, .13)   # la galerie à colonnettes
        b = P1(0, 31.6, w*.72); tore(b, 0, -.02, .10, 'sculpte', 10, 29.2, 6); plein(b, .02, 'mosf' if 0 else 'nef2', 29.2); LEGER or pose('apotre%d' % (i % 5), 0, -.25, 29.35, 3.1, 'statue'); console(0, -.1, 29.35, .4)
        F = P1(0, 39.2, .85); perce(-w, w, 34.25, 41.6, 0, [(F, .34, 35.6)], 'nef'); vitrail(0, 35.6, 39.2, .85, 'verre_d', 0, i)
        grille_(-w, w, .03, ZC+.8, .85)
    a = -pi/2+i*2*pi/n; colo((A7-.05)*math.cos(a), YC+(A7-.05)*math.sin(a), 34.3, 41.6, .20)
def cp(t): return (7.6*math.cos(t), 42.4+8.6*math.sin(t))
Tt = np.linspace(0, pi/2-.16, Lf(15, 9)); nappe([[(cp(t)[0]*math.cos(a), YC+cp(t)[0]*math.sin(a), cp(t)[1]) for a in a_] for t in Tt], 'voutain', uv=[[(a*7.6*math.cos(t), t*8.6) for a in a_] for t in Tt], vers=(-1, 0, -1), L=2)
for i in range(n//2+1): a = -pi/2+i*2*pi/n; tube([(cp(t)[0]*.985*math.cos(a), YC+cp(t)[0]*.985*math.sin(a), cp(t)[1]-.05) for t in Tt], .14, 'sculpte', 6)
r, z = cp(Tt[-1]); cyl_([(r+.1, z), (r, z-.15), (r-.18, z), (r-.18, z+1.6), (.02, z+1.9)], 'taille'); 
# ================================================================== l'abside (moitié) : la colonnade, la frise, le déambulatoire et ses chapelles
G.objet('abside_'); n = 4; K = pi/2/n
for i in range(n):
    a = (i+.5)*K; w = RA*math.tan(K/2)
    with G.at(RA*math.cos(a), YA+RA*math.sin(a), 0, rz=a-pi/2): b = P1(0, 6.4, w-.32); perce(-w, w, 5.9, 9.3, 0, [(b, .22, 5.9)], 'nef'); bande(b, [(.22, 0), (.18, -.05), (.05, .05), (0, .08), (0, .8)], 'taille', 10, 6.4); LEGER or billettes(b, .27, -.0, .09, .24); cordon(-w, w, 9.3); perce(-w, w, 9.3, 11.4, 0, [(P1(q*w/2, 10.4, w/2-.14), .0, 9.6) for q in S2], 'nef'); [plein(P1(q*w/2, 10.4, w/2-.14), .25, 'nef2', 9.6) for q in S2]; [colo(q*w-(.0 if q else 0), .02, 9.6, 10.45, .08) for q in (-1, 0, 1)]
    with G.at(8.45*math.cos(a), YA+8.45*math.sin(a), 0, rz=a+pi/2): perce(-w*1.13, w*1.13, 5.9, 9.4, 0, [(P1(0, 6.4, w-.32), .1, 5.9)], 'nef2')
for i in range(n+1): a = i*K; lathe(8.02*math.cos(a), YA+8.02*math.sin(a), 0, [(.72, 0), (.72, .30), (.62, .36), (.66, .46), (.56, .56), (.44, .66)], 'taille', 18); lathe(8.02*math.cos(a), YA+8.02*math.sin(a), .66, [(.44, 0), (.42, 2.2), (.39, 4.2)], ('marbr', 'marbv')[i % 2], 18, L=9); chapiteau(8.02*math.cos(a), YA+8.02*math.sin(a), 4.86, .39, 1.05)
aq = np.linspace(0, pi/2, Lf(21, 13)); nappe([[(r*math.cos(a), YA+r*math.sin(a), zz) for a in aq] for r, zz in ((RA+.02, 11.35), (RA-.22, 11.45), (RA-.26, 11.62), (RA-.05, 11.70))], 'dore', vers=(-1, -1, 0), L=9)
Rm = 13.0; cr_ = np.linspace(0, pi, Lf(11, 7)); nappe([[((10.7-2.25*math.cos(t))*math.cos(a), YA+(10.7-2.25*math.cos(t))*math.sin(a), 7.4+2.1*math.sin(t)) for t in cr_] for a in aq], 'voutain', vers=(0, 0, -1), L=2)
for i in range(4):
    a = (i+.5)*pi/7 if i < 3 else pi/2; w = Rm*math.tan(pi/14); 
    with G.at(Rm*math.cos(a), YA+Rm*math.sin(a), 0, rz=a-pi/2):
        x1 = w if i < 3 else .001; b = P1(0, 4.6, 2.1); perce(-w, x1, 0, 9.6, 0, [(b, .42, 0)], 'nef2') if i < 3 else perce(-w, 0, 0, 9.6, 0, [(b, .42, 0)], 'nef2'); (arc(b, 0, 0, .5) if i < 3 else (bande(b, [(.42, 0), (.40, -.08), (.24, -.10), (.08, .1), (0, .22), (0, .5)], 'taille', 14, 0)))
        t = np.linspace(-pi/2-1.35, -pi/2+1.35, Lf(13, 9))+pi; C = [(2.25*math.cos(q), .5+2.25*math.sin(q)-(-.0)) for q in t]; C = [(2.15*math.sin(q), .45+2.3*math.cos(q)) for q in np.linspace(-pi/2, pi/2, Lf(13, 9))]
        nappe([[(x, y, z) for x, y in C] for z in np.linspace(0, 4.6, 4)], 'nef2', vers=(0, -1, 0), L=2); nappe([[(x*math.cos(e), .45+(y-.45)*math.cos(e), 4.6+2.1*math.sin(e)) for x, y in C] for e in np.linspace(0, pi/2, 6)], 'voutain', vers=(0, -1, -.5), L=2)
        for q in (-.85, 0, .85): yy_ = .45+2.3*math.sqrt(max(0, 1-(q/2.15)**2))-.12; o = P1(q, 3.9, .32); vitre(o, 2.2, yy_, 'verre_c', int(q*2+3)); tore(o, .04, yy_-.04, .07, 'sculpte', 8, 2.2, 6)
        bx(-.95, .95, .95, 1.6, 0, 1.0, ('marbr', 'marbv', 'marbn', 'marbr')[i], .03, L=9); bx(-1.05, 1.05, .88, 1.66, 1.0, 1.12, 'marbre', .02, L=9); LEGER or pose(('vierge', 'apotre2', 'ange2', 'christ_c')[i] if i < 3 else 'vierge', 0, 1.35, 1.12, 1.9, 'statue')
        i < 3 and colo(w, -.10, 0, 7.4, .2)
# ================================================================== le revers de la façade : la grande porte, la tribune et l'orgue
G.objet('revers')
with face(0, YF, pi):
    D = P1(0, 5.2, 2.0); perce(-A7, A7, 0, 9.2, 0, [(D, .42, 0)], 'nef2'); arc(D, 0, 0, .5); plein(D, .42, 'chene', 5.75)
    X = np.linspace(-A7, A7, 33); TT = [P1(-3.0, 17.0, 1.1), P1(0, 18.0, 1.25), P1(3.0, 17.0, 1.1)]; X = sorted(set(X.round(4)) | {round(o.cx+s*o.hw, 4) for o in TT for s in S2}); L_ = lambda x: ZN+math.sqrt(max(0, A7*A7-x*x))
    for a, b in zip(X, X[1:]): nappe([[(x, 0, z) for x in (a, b)] for z in np.linspace(9.2, ZN, 4)], 'nef2', vers=(0, -1, 0)); o = next((o for o in TT if o.cx-o.hw-1e-3 <= (a+b)/2 <= o.cx+o.hw+1e-3), None); lo = [(o.haut(x) if o else ZN) for x in (a, b)]; hi = [max(l, L_(x)) for l, x in zip(lo, (a, b))]; nappe([[(a, 0, lo[0]+(hi[0]-lo[0])*k), (b, 0, lo[1]+(hi[1]-lo[1])*k)] for k in np.linspace(0, 1, 4)], 'nef2', vers=(0, -1, 0)); o and nappe([[(a, 0, ZN), (b, 0, ZN)], [(a, 0, 15.2), (b, 0, 15.2)]], 'nef2', vers=(0, -1, 0))
    [vitrail(o.cx, 15.2, o.hs, o.hw, 'verre_o', 0, 2+i) for i, o in enumerate(TT)]
    # la tribune de pierre sur ses arcs, puis le buffet de chêne
    B = [P1(q, 4.9, 1.95) for q in (-4.9, 0, 4.9)]
    with G.at(0, -4.3, 0): perce(-A7, A7, 0, 8.3, 0, [(b, .42, 0) for b in B], 'nef'); [arc(b, 0, 0, .7) for b in B]; cordon(-A7, A7, 8.3, e=.3); grille_(-A7, A7, -.05, 8.45, 1.0)
    nappe([[(x, y, 8.45) for x in (-A7, A7)] for y in (-4.4, 0)], 'chene', vers=(0, 0, 1), L=2); nappe([[(x, y, 7.6) for x in (-A7, A7)] for y in (-4.0, 0)], 'voutain', vers=(0, 0, -1), L=2)
    y0 = -2.6
    def tuyau(x, y, z, h, r): lathe(x, y, z, [(r*.25, 0), (r*.95, .55), (r, .62), (r, h-.08), (r*1.08, h-.05), (r*1.02, h), (r*.8, h-.02)], 'etain', 10 if not LEGER else 6, L=9); LEGER or (bx(x-r*.55, x+r*.55, y-r*1.06, y-r*.6, z+.62, z+.72, 'noir', .004, L=9), tube([(x-r*.55, y-r*.98, z+.72), (x, y-r*1.08, z+.95), (x+r*.55, y-r*.98, z+.72)], .012, 'etain2', 4, L=9))
    bx(-6.2, 6.2, y0, -.6, 8.45, 10.6, 'chene', .05, L=2); [bx(x-.50, x+.50, y0-.05, y0, 8.75, 10.25, 'chenef', .03, L=9) for x in np.linspace(-5.5, 5.5, 10)]; bx(-6.4, 6.4, y0-.2, -.5, 10.6, 10.85, 'chene', .05, L=2)
    for x, r, hh in ((-5.3, .85, 3.0), (-2.75, .75, 2.2), (0, .0, 0), (2.75, .75, 2.2), (5.3, .85, 3.0)):   # les tourelles et leurs dômes, la fenêtre libre au milieu
        if not r: continue
        m = 7; [tuyau(x+r*math.cos(t), y0+.1-r*.9*math.sin(t), 11.0, hh-.35*abs(math.cos(t)), .125) for t in np.linspace(.12, pi-.12, m)]; lathe(x, y0+.1, 10.35, [(.2, 0), (r+.18, .45), (r+.18, .65)], 'chene', 18, L=9); lathe(x, y0+.1, 11.0+hh, [(r+.15, 0), (r+.24, .1), (r+.24, .25), (r*.8, .6), (r*.35, 1.0), (.08, 1.25), (.05, 1.6)], 'chene', 18, L=9); boule(x, y0+.1, 12.7+hh, .13, 'dore', nu=9, nv=6); [tube([(x+(r+.14)*q, y0+.05, 11), (x+(r+.14)*q, y0+.05, 11+hh)], .06, 'chenef', 7, L=9) for q in S2]
    for x0, x1, h0, h1 in ((-4.35, -3.6, 2.4, 2.0), (-1.9, 1.9, 1.3, 1.3), (3.6, 4.35, 2.0, 2.4)): m = max(4, int((x1-x0)/.17)); [tuyau(x0+(x1-x0)*(i+.5)/m, y0+.05, 11.0, h0+(h1-h0)*i/m+(.35*abs(i/m-.5)*2 if x1 > 1 and x0 < -1 else 0), .072) for i in range(m)]; bx(x0-.05, x1+.05, y0+.15, y0+.3, 11, 11+max(h0, h1)+.4, 'chenef', .02, L=9)
# ================================================================== la conque et sa mosaïque
G.objet('mosaique'); n, m = Lf(49, 31), Lf(27, 17); O, U = [], []
for e in np.linspace(0, pi/2, m):
    l, u = [], []
    for a in np.linspace(0, pi, n):
        X, Yy, Z = math.cos(e)*math.cos(a), math.cos(e)*math.sin(a), math.sin(e); th = math.acos(min(1, max(-1, Yy)))/(pi/2); ph = math.atan2(Z, X); l.append((RA*X, YA+RA*Yy, ZN+RA*Z)); u.append((.5+.5*.985*th*math.cos(ph), .2+.8*.985*th*math.sin(ph)+.001))
    O.append(l); U.append(u)
nappe(O, 'mosa', uv=U, vers=(0, -1, -.2), L=1.2); a2 = np.linspace(0, pi, n); nappe([[(RA*math.cos(a), YA+RA*math.sin(a), z) for a in a2] for z in np.linspace(11.70, ZN, 4)], 'mosa', uv=[[(.5+.5*math.cos(a) if 0 else 1-a/pi, .002+.196*k) for a in a2] for k in np.linspace(0, 1, 4)], vers=(0, -1, 0), L=1.2)
tube([(RA*math.cos(t), YA-.05, ZN+RA*math.sin(t)) for t in np.linspace(0, pi, 41)], .24, 'dore', 8); tube([((RA-.3)*math.cos(t), YA-.12, ZN+(RA-.3)*math.sin(t)) for t in np.linspace(0, pi, 41)], .07, 'sculpte', 6)
# ================================================================== le sol : le dallage, le grand médaillon de marbre sous la coupole, les marches du chœur
G.objet('sol'); q_ = lambda x0, x1, y0, y1, z, m='dallage': nappe([[(x, y, z) for x in np.linspace(x0, x1, max(2, int((x1-x0)/1.6)))] for y in np.linspace(y0, y1, max(2, int((y1-y0)/1.6)))], m, vers=(0, 0, 1), L=1.8)
q_(-XE-.2, XE+.2, YF-.6, YA+.3, 0); nappe([[(r*math.cos(a), YA+r*math.sin(a), 0) for a in np.linspace(0, pi, 33)] for r in np.linspace(7.4, 15.6, 7)], 'dallage', vers=(0, 0, 1), L=1.8)
for r0, r1, m_ in ((0, .9, 'dore'), (.9, 1.1, 'marbn'), (1.1, 2.6, 'marbre'), (2.6, 2.8, 'marbn'), (2.8, 3.5, 'marbr'), (3.5, 3.7, 'dore'), (3.7, 4.6, 'marbre'), (4.6, 4.85, 'marbn')): nappe([[(max(r, .01)*math.cos(a), YC+max(r, .01)*math.sin(a), .012) for a in np.linspace(0, 2*pi, 49)] for r in (r0, r1)], m_, vers=(0, 0, 1), L=9)
for i in range(16): a = i*pi/8; G.add([(2.5*math.cos(a), YC+2.5*math.sin(a), .018), (1.2*math.cos(a+pi/16), YC+1.2*math.sin(a+pi/16), .018), (.9*math.cos(a), YC+.9*math.sin(a), .018), (1.2*math.cos(a-pi/16), YC+1.2*math.sin(a-pi/16), .018)], [np.array([[0, 1, 2, 3]])], ('marbv', 'marbr')[i % 2], L=9, dehors=False)
for i in range(3): z = .16*(i+1); bx(-A7+.35, A7-.35, 17.2+i*.38, YA+1., z-.16, z, 'marbre', .025, L=2)
nappe([[(5.8*r*math.cos(a), YA+.9+5.4*r*math.sin(a), .48) for a in np.linspace(0, pi, 25)] for r in (.02, .5, 1)], 'marbre', vers=(0, 0, 1), L=2); nappe([[(5.8*math.cos(a), YA+.9+5.4*math.sin(a), z) for a in np.linspace(0, pi, 25)] for z in (0, .48)], 'marbre', vers=(0, 1, 0), L=2)
# ================================================================== le mobilier : le maître-autel, l'ostensoir, la table de communion, les lustres, les cierges
G.objet('meubles')
YM = 26.2; [bx(-3.4+i*.5, 3.4-i*.5, YM-2.0+i*.4, YM+1.5, .48+.16*i, .64+.16*i, 'marbre', .02, L=2) for i in range(3)]; z = .96; bx(-1.9, 1.9, YM-.6, YM+.5, z, z+.95, 'marbre', .03, L=2); bx(-2.05, 2.05, YM-.72, YM+.6, z+.95, z+1.08, 'marbre', .02, L=2); [bx(q-.42, q+.42, YM-.63, YM-.58, z+.16, z+.80, 'dore', .01, L=9) for q in (-1.25, 0, 1.25)]; LEGER or [pose('p_ange', q, YM-.64, z+.18, .60, 'dor2') for q in (-1.25, 0, 1.25)]; bx(-2.07, 2.07, YM-.74, YM+.62, z+1.08, z+1.095, 'lin', .004, L=9); nappe([[(x, YM-.745, z_) for x in np.linspace(-2.07, 2.07, 24)] for z_ in (z+1.09, z+.86)], 'lin', vers=(0, -1, 0), L=9)
bx(-1.8, 1.8, YM+.3, YM+.75, z+1.08, z+1.55, 'marbre', .02, L=2); [chand(q, YM+.52, z+1.55, .9) for q in (-1.6, -1.15, -.7, .7, 1.15, 1.6)]
zo = z+1.55; lathe(0, YM+.5, zo, [(.42, 0), (.42, .12), (.30, .2), (.30, .75), (.36, .82)], 'marbr', 12, L=9); lathe(0, YM+.5, zo+.82, [(.24, 0), (.22, .06), (.07, .16), (.05, .4), (.10, .5), (.045, .6), (.045, .9)], 'dore', 12, L=9)   # l'ostensoir et ses rayons
with G.at(0, YM+.5, zo+2.12): t = np.linspace(0, 2*pi, 25); [nappe([[(r*math.cos(a), y, r*math.sin(a)) for a in t] for r, y in ((.01, y_), (.26, y_))], 'cire' if abs(y_) > .05 else 'dore', vers=(0, y_, 0), L=9) for y_ in (-.055, .055)]; tube([(.27*math.cos(a), 0, .27*math.sin(a)) for a in t], .05, 'dore', 8, L=9); [tube([(.3*math.cos(a), 0, .3*math.sin(a)), ((.78 if i % 2 else .58)*math.cos(a), 0, (.78 if i % 2 else .58)*math.sin(a))], [.035, .006], 'dore', 5, L=9) for i in range(32) for a in (i*pi/16,)]; bx(-.025, .025, -.02, .02, .78, 1.1, 'dore', .006, L=9); bx(-.11, .11, -.02, .02, .94, .98, 'dore', .006, L=9)
for s in S2:
    pose('ange2', s*3.0, YM+.3, .48, 2.5, 'dore', rz=-s*.5); [chand(s*x, y, .48, 1.5) for x, y in ((3.6, 23.2), (4.3, 24.6))]
    for i in range(9): x = s*(1.35+i*.66); lathe(x, 17.0, 0, [(.10, 0), (.10, .08), (.05, .14), (.08, .42), (.05, .68), (.10, .76)], ('marbre', 'marbr')[i % 2], 9, L=9)   # la table de communion
    bx(*sorted((s*1.1, s*7.0)), 16.82, 17.18, .76, .88, 'marbre', .02, L=2); bx(*sorted((s*1.1, s*7.0)), 16.85, 17.15, 0, .06, 'marbre', .02, L=2)
    for k, (y, st) in enumerate(((-9.9, 0), (18.9, 1))):   # les stalles du chœur, les confessionnaux
        if st:
            for i in range(6): y_ = 19.4+i*1.0; bx(*sorted((s*5.5, s*6.9)), y_, y_+.06, .48, 1.75, 'chene', .02, L=9); bx(*sorted((s*6.0, s*6.8)), y_+.06, y_+1.0, .88, .95, 'chenef', .015, L=9); bx(*sorted((s*6.82, s*6.92)), y_, y_+1.0, .48, 2.7, 'chene', .02, L=9); LEGER or [tube([(s*6.80, y_+.5+.36*math.cos(t), 1.9+.5*math.sin(t)) for t in np.linspace(0, pi, 11)], .03, 'chenef', 5, L=9)]
    lathe(s*4.9, -8.3, 0, [(.36, 0), (.36, .1), (.16, .22), (.13, .7), (.42, .88), (.46, 1.02), (.40, 1.02), (.32, .92), (.02, .9)], 'marbre', 14, L=9)   # les bénitiers
def lustre(x, y, z, R, haut, n):   # la couronne de lumière : le cercle de bronze ajouré, les chaînes, les bougies
    c, s_ = math.cos, math.sin; t = np.linspace(0, 2*pi, 33); [tube([(x+R*c(a), y+R*s_(a), z+h) for a in t], r, 'dore', 6, L=9) for h, r in ((0, .035), (.26, .03))]; tube([(x+R*.55*c(a), y+R*.55*s_(a), z+.75) for a in t], .026, 'dore', 6, L=9); m = n*2
    for i in range(m):
        a = i*2*pi/m; p, q = (x+R*c(a), y+R*s_(a)), (x+R*c(a+2*pi/m), y+R*s_(a+2*pi/m)); LEGER or tube([(*p, z), (*q, z+.26)], .012, 'dore', 4, L=9); LEGER or tube([(*q, z), (*p, z+.26)], .012, 'dore', 4, L=9)
        if i % 2 == 0: lathe(*p, z+.26, [(.07, 0), (.09, .04), (.03, .05)], 'dore', 7, L=9); cierge(*p, z+.30, .26, .024); boule(*p, z+.60, .035, 'flamme', (1, 1, 1.6), 6, 4); tube([(*p, z+.26), (x+R*.55*c(a), y+R*.55*s_(a), z+.75), (x, y, z+1.6)], .010, 'dor2', 4, L=9)
    tube([(x, y, z+1.6), (x, y, haut)], .018, 'fer', 5, L=9)
[lustre(s*4.4, y, 5.6, .85, 15.2, 8) for s in S2 for y in (-7., 1.6, 14.6)]; lustre(0, 21.2, 8.6, 1.5, 21.4, 12)
for s in S2:   # les herses de cierges devant les autels des bras et de la nef
    for x, y in ((15.6, 6.2), (15.6, 9.8), (9.6, 15.0)):
        for k in range(3): z_ = .85+.14*k; bx(*sorted((s*(x-.7), s*(x+.7))), y-.12+.18*k, y+.05+.18*k, z_, z_+.03, 'fer', .006, L=9); [(cierge(s*(x-.62+i*.124), y-.035+.18*k, z_+.03, .10+.05*((i*5+k) % 3), .013), LEGER or boule(s*(x-.62+i*.124), y-.035+.18*k, z_+.16+.05*((i*5+k) % 3), .014, 'flamme', (1, 1, 1.7), 5, 4)) for i in range(11 if not LEGER else 5)]
        [tube([(s*(x+q*.6), y+.15, 0), (s*(x+q*.6), y+.15, 1.1)], .025, 'fer', 6, L=9) for q in S2]; bx(*sorted((s*(x-.75), s*(x+.75))), y-.2, y+.5, 0, .05, 'fer', .01, L=9)
G.objet('banc')   # un banc de chêne, son agenouilloir ; le dossier vers l'entrée
bx(-1.55, 1.55, -.02, .40, .42, .46, 'chene', .012, L=9); [bx(-1.55, 1.55, -.09, -.05, .60+i*.17, .72+i*.17, 'chene', .010, L=9) for i in range(2)]; bx(-1.6, 1.6, -.13, .0, .95, 1.0, 'chenef', .015, L=9); [bx(q-.035, q+.035, -.10, .40, 0, .44 if abs(q) < 1 else .62, 'chenef', .012, L=9) for q in (-1.5, 0, 1.5)]; [bx(q-.035, q+.035, -.12, -.02, .4, .96, 'chenef', .012, L=9) for q in (-1.5, 0, 1.5)]; bx(-1.5, 1.5, -.42, -.24, .16, .20, 'velours', .015, L=9); [bx(q-.03, q+.03, -.40, -.08, .06, .16, 'chenef', .01, L=9) for q in (-1.35, 1.35)]
NOMS = ['nef_', 'choeur_', 'bas_', 'pile_', 'coupole_', 'abside_', 'revers', 'mosaique', 'sol', 'meubles', 'banc', 'verre_c', 'verre_d', 'verre_o']; MIR = [n for n in NOMS if n.endswith('_') or n in ('verre_c', 'verre_d')]
# les vitraux du revers sont déjà des deux côtés : on ne retourne que ceux de droite
def finir():
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, 'en tout', sum(len(d['T'])*(2 if n in MIR else 1) for n, d in D0.items()), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    nom = 'sc_interieur'; vu = lambda d: d.update(J=np.full((len(d['V']), 3), .6), L=np.zeros((len(d['V']), 3)))
    if LEGER:
        A = pickle.load(open(TMP, 'rb')); nom += '-l'; [vu(D0[n]) if n.startswith('verre') else copier(D0[n], A[n]) for n in NOMS]
    else:
        scene(); bpy.context.scene.cycles.max_bounces = 5; col_ = bpy.context.scene.collection; ref = {}
        em = bpy.data.materials.new('verre'); em.use_nodes = True; N, K = em.node_tree.nodes, em.node_tree.links; at = N.new('ShaderNodeAttribute'); at.attribute_name = 'teinte'; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = .7; K.new(at.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (.95, .92, .86, 1); E = N.new('ShaderNodeEmission'); K.new(mx.outputs[2], E.inputs[0]); K.new(E.outputs[0], N['Material Output'].inputs[0])
        for n in NOMS:
            o, D = poser(n); me = o.data; D0[n] = D; bpy.data.objects.remove(o)
            if n.startswith('verre'): me.materials.clear(); me.materials.append(em)
            for s in (1, -1) if n in MIR else (1,): o = bpy.data.objects.new(n, me); o.scale = (s, 1, 1); col_.objects.link(o); s > 0 and ref.__setitem__(n, o)
        P = [lampe((x*s, y, z), e, (1., .76, .48), r) for x, y, z, e, r in ((4.4, -7, 5.9, 330, .4), (4.4, 1.6, 5.9, 330, .4), (4.4, 14.6, 5.9, 330, .4), (6.2, 22, 10.2, 620, .5), (6.6, -6, 14.4, 620, .5), (6.4, 25.6, 13., 900, .5), (14, -7, 6., 300, .4), (14, 21, 6., 260, .4), (15, 8, 11., 700, .5), (6.6, 6, 23., 1100, .5), (6.9, 10, 34.6, 900, .5), (10.6*math.cos(.5), YA+10.6*math.sin(.5), 6.2, 170, .3), (10.6*math.cos(1.2), YA+10.6*math.sin(1.2), 6.2, 170, .3)) for s in S2]+[lampe(p, e, (1., .76, .48), .5) for p, e in (((0, 21.2, 9.1), 500), ((0, -11.4, 6), 160), ((0, 23.5, 6.5), 420))]
        SEUL = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if SEUL else {}
        for phase, cle in ((0, 'J'), (1, 'L')):
            E.inputs[1].default_value = 0 if phase else 20.; fond((.75, .85, 1.) if not phase else (1., .7, .45), .03 if not phase else .008)
            for q in P: q.hide_render = not phase
            for n in NOMS:
                D = D0[n]
                if n.startswith('verre'): D[cle] = np.full((len(D['V']), 3), .6); continue
                if SEUL and n not in SEUL: D[cle] = VX[n][cle]; continue
                if n == 'banc': ref[n].location = (3.2, 0, 0)
                c = remplir(D, cuire(ref[n], SPP)); D[cle] = lisse(D, c, r=.35 if n not in ('meubles', 'banc') else .08); print(n, cle, np.percentile(D[cle].mean(1), [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        cs = np.array([m['c'] for m in MAT.values()])
        for n in NOMS: D0[n]['C'] = cs[D0[n]['M']]
        pickle.dump(D0, open(TMP, 'wb'))
    ecrire(f'{OUT}/{nom}.bin', D0, dict(dedans=1)); print(nom, os.path.getsize(f'{OUT}/{nom}.bin')//1024, 'Ko', round(time.time()-t0), 's')
if __name__ == '__main__': finir()

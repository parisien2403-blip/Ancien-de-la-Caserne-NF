# Notre-Dame de Paris, la façade occidentale en 1990 (la flèche est debout, la pierre est encore noircie) : sculptée d'après la vraie, étage par étage
#   python notredame.py <dossier> [échantillons] [leger|compte]     Repère : x le long de la façade, -y vers le parvis (0 = le nu du mur), z en haut
import sys, os, pickle, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sculpt; from sculpt import *; from sculpt import _maillage
import statues; from statues import modele, pose
LEGER = 'leger' in sys.argv; sculpt.FIN = .5 if LEGER else 1.; OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/notredame.pkl'
mat('x', '#ffffff'); mat('mur', '#ebe9e4', tex='assise', ech=4.); mat('mur2', '#dcd9d2', tex='assise', ech=4.); mat('taille', '#eeebe4', tex='taille', ech=1.6); mat('sculpte', '#f0ede6', tex='taille', ech=1.6); mat('statue', '#e6e3db', tex='taille', ech=1.6); mat('abri', '#aaa499', tex='taille', ech=1.6); mat('ombre', '#3c3a36', tex='taille', ech=1.6)
mat('chimere', '#c2beb4', tex='taille', ech=1.6); mat('bois', '#5b3620', tex='taille', ech=1.6); mat('fer', '#17171a', tex='taille', ech=1.6); mat('plomb', '#6d7680', tex='taille', ech=1.6); mat('noir', '#101010')
for i, c in enumerate(('#101c4c', '#4c1018', '#6a4a16', '#123c2a', '#30124a', '#1e3a66', '#582812', '#7a7054')): mat(f'v{i}', c)
LM = 2.6 if LEGER else .95; _add = G.add
def _a(V, F, m, uv=None, L=None, ang=42, dehors=False): _add(V, F, m, uv, max(L or 0, LM)*sculpt.FIN if (L or 0) < 9 else L, ang, dehors)
if 'compte' in sys.argv:   # (qui pèse combien)
    QUI = {}; _b = _a
    def _a(V, F, m, uv=None, L=None, ang=42, dehors=False):
        _b(V, F, m, uv, L, ang, dehors); f = sys._getframe(1); n = []
        while f and len(n) < 3: n.append(f.f_code.co_name if f.f_code.co_name != '<module>' else f'l{f.f_lineno}'); f = f.f_back
        k = f'{G.cur} '+'<'.join(n); QUI[k] = QUI.get(k, 0)+len(G.objs[G.cur][-1][1])
G.add = _a
statues.atelier()
F0 = sculpt.FIN
for n, f in (('p_roi', statues.assis(1)), ('p_ange', statues.ange(0)), ('p_priant', statues.genoux), ('p_ap', statues.apotre(3))): modele(n, f, .014, 230, 46, 1)
for n, f in (('stryge_', statues.stryge), ('oiseau_', statues.oiseau), ('lion_', statues.lion), ('cornu_', statues.cornu), ('gargouille_', statues.gargouille)): modele(n, f, .012, 1500 if n[0] != 'g' else 700, 260 if n[0] != 'g' else 140, 1)
R_ = np.random.default_rng(4)
# ------------------------------------------------------------------ le vocabulaire gothique
class Og:   # un arc brisé : axe cx, naissance hs, demi-ouverture hw, centres reculés de c
    def __init__(s, cx, hs, hw, c): s.cx, s.hs, s.hw, s.c = cx, hs, hw, c
    def pts(s, off=0, n=12, zb=None):
        n = max(4, int(n*F0**.7)); R = s.hw+off+s.c; tm = math.acos(s.c/R); D = [(-s.c+R*math.cos(t), s.hs+R*math.sin(t)) for t in np.linspace(0, tm, n+1)]; D = ([(s.hw+off, zb)] if zb is not None else [])+D; return np.array([(s.cx+x, z) for x, z in D]+[(s.cx-x, z) for x, z in D[-2::-1]])
    def som(s, off=0): R = s.hw+off+s.c; return s.hs+math.sqrt(R*R-s.c**2)
    def haut(s, x, off=0): R = s.hw+off+s.c; d = abs(x-s.cx)+s.c; return s.hs+math.sqrt(max(0, R*R-d*d))
def bande(o, prof, m, n=12, zb=None): nappe([[(x, y, z) for x, z in o.pts(off, n, zb)] for off, y in prof], m)
def tore(o, off, y, r, m, n=12, zb=None, seg=6): tube([(x, y, z) for x, z in o.pts(off, n, zb)], r, m, seg)
def plein(o, y, m, z0, off=0, n=10, rang=8):   # l'arc plein
    X = np.linspace(-1, 1, max(9, int(17*F0)))*(o.hw+off)*.9999; nappe([[(o.cx+x, y, z0+(max(z0+.001, o.haut(o.cx+x, off))-z0)*k/rang) for x in X] for k in range(rang+1)], m, vers=(0, -1, 0))
def mur(x0, x1, z0, z1, y, m='mur', n=(0, -1, 0)): nx, nz = max(1, round((x1-x0)/1.4)), max(1, round((z1-z0)/1.4)); nappe([[(x, y, z) for x in np.linspace(x0, x1, nx+1)] for z in np.linspace(z0, z1, nz+1)], m, vers=n)
def perce(x0, x1, z0, z1, y, arcs, m='mur'):   # un mur percé d'arcs : [(arc, écart, pied)]
    X = set(np.linspace(x0, x1, max(2, round((x1-x0)/1.1)+1)))
    for o, off, zb in arcs: X = {x for x in X if not o.cx-o.hw-off-.05 < x < o.cx+o.hw+off+.05} | set((o.cx+np.linspace(-1, 1, max(9, int(21*F0)))*(o.hw+off)).round(5))
    X = sorted({x for x in X if x0+.004 < x < x1-.004} | {x0, x1})
    for a, b in zip(X, X[1:]):
        h = lambda x: next(((o.haut(x, off), zb) for o, off, zb in arcs if o.cx-o.hw-off-1e-4 <= (a+b)/2 <= o.cx+o.hw+off+1e-4), (None, None)); (ha, zb), (hb, _) = h(a), h(b); nz = max(2, round((z1-z0)/1.6))
        if ha is None: nappe([[(a, y, z), (b, y, z)] for z in np.linspace(z0, z1, nz+1)], m, vers=(0, -1, 0))
        else:
            if zb > z0+.01: nappe([[(a, y, z), (b, y, z)] for z in np.linspace(z0, zb, max(2, round((zb-z0)/1.6)+1))], m, vers=(0, -1, 0))
            nappe([[(a, y, ha+(z1-ha)*k/nz), (b, y, hb+(z1-hb)*k/nz)] for k in range(nz+1)], m, vers=(0, -1, 0))
def col(x, y, z0, z1, r, m='taille', seg=8, chap=1):
    h = z1-z0; k = min(r*3.4, h*.16); P = [(r*1.75, 0), (r*1.75, r*.5), (r*1.35, r*.9), (r*1.45, r*1.3), (r, r*1.7), (r, h-k), (r*1.2, h-k*.92), (r*1.12, h-k*.75), (r*1.75, h-k*.22), (r*1.95, h-k*.18), (r*1.95, h)] if not LEGER else [(r*1.7, 0), (r, r*1.6), (r, h-k), (r*1.9, h-k*.2), (r*1.9, h)]
    lathe(x, y, z0, P, m, seg, L=3.2 if LEGER else 2.4)
    if chap and not LEGER: [boule(x+r*1.75*math.cos(a), y+r*1.75*math.sin(a), z1-k*.42, r*.42, m, (1, 1, 1.2), 5, 3) for a in np.arange(pi/4-pi, pi/4, pi/2)]
def crochet(x, y, z, d, e, m='sculpte'):   # la feuille recourbée qui grimpe le long des arêtes
    d = np.asarray(d, float); p = np.array([x, y, z]); tube([p, p+d*e*.7+[0, 0, e*.35], p+d*e*1.05+[0, 0, e*.85]], [e*.26, e*.24, e*.10], m, 5 if e > .2 else 4); boule(*(p+d*e*.95+[0, 0, e*.66]), e*.50, m, (1, 1, .72), 6 if not LEGER else 5, 4 if not LEGER else 3); LEGER or e < .19 or boule(*(p+d*e*1.30+[0, 0, e*.38]), e*.27, m, nu=5, nv=3)
def balustrade(x0, x1, y, z, h=1.05, pas=.46, m='taille'):
    n = max(1, round((x1-x0)/pas/(1.7 if LEGER else 1))); X = np.linspace(x0, x1, n+1); bx(x0, x1, y-.11, y+.11, z, z+.13, m, .02, L=4); bx(x0, x1, y-.13, y+.13, z+h-.15, z+h, m, .035, L=4)
    for i, x in enumerate(X): lathe(x, y, z+.12, [(.062, 0), (.04, .06), (.04, h-.52), (.066, h-.44), (.05, h-.40)], m, 6)
    for a, b in zip(X, X[1:]): o = Og((a+b)/2, z+h-.40, (b-a)/2, .06); tore(o, 0, y, .038, m, 4, None, 5)
def dais(x, y, z, r, m='sculpte', rz=0):   # le petit dais d'architecture au-dessus d'une statue
    with G.at(x, y, z, rz=rz):
        lathe(0, 0, 0, [(r*.75, 0), (r, .03), (r, r*.42), (r*.82, r*.5), (r*.5, r*.62), (r*.42, r*1.15), (0, r*1.7)], m, 8)
        for a in np.linspace(-pi, 0, 5): X, Y_ = r*.96*math.cos(a), r*.96*math.sin(a); lathe(X, Y_, r*.12, [(r*.17, 0), (r*.17, r*.42), (0, r*.95)], m, 5); boule(X, Y_, -.0, r*.12, m, nu=5, nv=3)
def console(x, y, z, r, m='sculpte', rz=0):
    with G.at(x, y, z, rz=rz): lathe(0, 0, 0, [(r*.25, -r*1.5), (r*.55, -r*1.1), (r*.8, -r*.35), (r*1.05, -r*.25), (r*1.05, 0)], m, 8); boule(0, -r*.62, -r*.85, r*.42, m, (1, 1, 1.05), 9, 6); [boule(q*r*.5, -r*.35, -r*.75, r*.24, m, nu=6, nv=4) for q in (-1, 1)]
def bandeau(coins, z, prof, m='taille'): corniche(coins, [(s, z+h) for s, h in prof], m, L=1.2)
PB = [(0, 0), (.10, .02), (.16, .10), (.12, .16), (.30, .30), (.36, .32), (.36, .44), (0, .56)]
CT = [-19.05, -6.9, 6.9, 19.05]   # les quatre contreforts
def feuilles(x0, x1, y, z, e=.20, pas=.36): [crochet(x, y, z, (0, -1, 0), e) for x in np.arange(x0+pas/2, x1, pas*(1 if not LEGER else 1.6))]
# ================================================================== 1. les trois portails (0 à 14,2 m)
G.objet('bas'); W0, W1, HP = .32, 2.05, 14.2
PORT = [dict(c=-12.98, hw=2.5, hs=5.2, k=1.8, n=5, q='vierge'), dict(c=0, hw=3.0, hs=5.5, k=2.1, n=6, q='juge'), dict(c=12.98, hw=2.5, hs=5.2, k=1.8, n=5, q='anne')]
def porte(x0, x1, z1, y, m='bois'):   # un vantail : les planches, les pentures de fer forgé
    n = 6; X = np.linspace(x0, x1, n+1); [bx(a+.008, b-.008, y, y+.12, .03, z1, m, .014, L=8) for a, b in zip(X, X[1:])]; w = x1-x0
    for z in (.75, 2.35, 3.95):
        if z > z1-.4: continue
        bx(x0+.03, x1-.05, y-.03, y, z-.055, z+.055, 'fer', .012); [boule(x, y-.03, z, .026, 'fer', nu=6, nv=3) for x in np.linspace(x0+.12, x1-.12, 6)]
        for s in (-1, 1):
            for i, u in enumerate((.18, .42, .66)):
                for e in (-1, 1) if not LEGER else (1,):
                    P = [(x0+w*u, y-.018, z), (x0+w*(u+.05), y-.02, z+s*.22), (x0+w*(u+.05)+e*.14, y-.02, z+s*.44), (x0+w*(u+.05)+e*.27, y-.02, z+s*.36), (x0+w*(u+.05)+e*.20, y-.02, z+s*.24), (x0+w*(u+.05)+e*.14, y-.02, z+s*.31)]; lisr(P, [.022, .019, .016, .013, .010, .016], 'fer', 4, 2)
                    if not LEGER: lisr([P[2], (P[2][0]-e*.09, y-.02, z+s*.56), (P[2][0]-e*.17, y-.02, z+s*.50)], [.014, .011, .016], 'fer', 4, 2)
    for z in (1.55, 3.15): boule((x0+x1)/2, y-.03, z, .05, 'fer', (1, .5, 1), 8, 4)
def portail(P):
    c, hw, hs, n, q = P['c'], P['hw'], P['hs'], P['n'], P['q']; o = Og(c, hs, hw, P['k']); t = (5.72-hw)/n if q == 'juge' else (4.95-hw)/n; d = (W1-W0)/n; HW = hw+n*t; al = math.atan2(W1-W0, HW-hw); f = lambda u, s: (c+s*(hw+u*(HW-hw)), -(W0+u*(W1-W0)))
    pr = []
    for k in range(n): a, w = k*t, W0+k*d; pr += [(a, -w), (a+t*.78, -w), (a+t*.9, -w-.12*d), (a+t, -w-.3*d), (a+t, -w-d)]
    bande(o, pr, 'abri', 12, 1.85)
    for k in range(n+1): tore(o, k*t-.02, -(W0+k*d)+.03, .075 if k < n else .10, 'sculpte', 12, 1.9, 7)
    tore(o, HW-hw+.17, -W1-.02, .085, 'sculpte', 12, hs-.2, 7)
    pts = o.pts(HW-hw+.32, 40); [crochet(x, -W1, z, ((x-c)*.10, -.75, .1), .17) for x, z in pts[1:-1:2 if not LEGER else 4]]   # la guirlande de feuilles autour de l'arc
    mod = {'juge': ('p_ange', 'p_ange', 'p_priant', 'p_ap', 'p_ap', 'p_roi'), 'vierge': ('p_ange', 'p_roi', 'p_ap', 'p_roi', 'p_priant'), 'anne': ('p_ange', 'p_roi', 'p_ap', 'p_priant', 'p_roi')}[q]
    for k in range(n):   # les voussures : les anges, les saints, les rois, chacun sous son petit dais
        R = hw+(k+.46)*t+o.c; tm = math.acos(o.c/R); h = .66; m = int((R*tm-.25)/(h*1.12))
        for i in range(m):
            th = tm*(i+.18)/m; x, z = -o.c+R*math.cos(th), hs+R*math.sin(th)
            for s in (-1, 1): pose(mod[k], c+s*x, -(W0+k*d)-.115, z, h, 'statue', ry=-s*(th+.5*h/R)); th2 = th+h/R*1.0; x2, z2 = -o.c+R*math.cos(th2), hs+R*math.sin(th2); boule(c+s*x2, -(W0+k*d)-.13, z2+.0, .15, 'sculpte', (1.05, .9, .45), 7, 4)
    ns = 6 if q == 'juge' else 4
    for s in (-1, 1):   # les ébrasements : le soubassement et ses reliefs, les grandes statues, leurs dais
        a, b = f(0, s), f(1, s); nappe([[(a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u-e, z) for u in np.linspace(0, 1, ns+1)] for z, e in ((0, .30), (.34, .30), (.40, .20), (1.74, .20), (1.80, .30), (1.95, .30), (2.0, .12), (2.0, 0))], 'taille', vers=(-s, -1, 0))
        for i in range(ns):
            x, y = f((i+.5)/ns, s); lg = math.hypot(HW-hw, W1-W0)/ns
            with G.at(x, y, 0, rz=-s*al):
                for z0, z1 in ((.50, 1.06), (1.12, 1.68)): profil([(-lg*.42, z0), (lg*.42, z0), (lg*.42, z1), (-lg*.42, z1)], [(0, .195), (0, .245), (.03, .25), (.05, .20)], 'taille')
                pose(('p_roi', 'p_ap', 'p_priant')[i % 3], 0, -.23, 1.15, .50, 'statue'); [pose(('p_priant', 'p_ap')[(i+j) % 2], (j-.5)*lg*.42, -.22, .53, .46, 'statue', rz=(.5-j)*.9) for j in (0, 1)]
                console(0, -.30, 2.42, .19); dais(0, -.30, 4.62, .30)
                nm = f'apotre{i % 5}' if q == 'juge' else ({'vierge': {-1: ('ange2', 'denis', 'ange2', 'roi1'), 1: ('apotre2', 'apotre4', 'vierge', 'roi4')}, 'anne': {-1: ('apotre0', 'roi2', 'roi5', 'roi6'), 1: ('apotre1', 'roi3', 'roi0', 'roi4')}}[q][s][i])
                pose(nm, 0, -.30, 2.42, 2.12, 'statue')
    # le tympan : ses deux linteaux, sa grande scène
    plein(o, -.12, 'abri', hs, .02); z1, z2 = hs+(1.02 if q == 'juge' else .92), hs+(2.0 if q == 'juge' else 1.76)
    for z in (hs, z1, z2): w = o.haut(c, 0); X = hw if z == hs else -o.c+math.sqrt((hw+o.c)**2-(z-hs)**2); bx(c-X, c+X, -.40 if z == hs else -.34, -.08, z-.13 if z == hs else z-.06, z+.03 if z == hs else z+.05, 'sculpte', .025)
    X1 = -o.c+math.sqrt((hw+o.c)**2-(z1-hs)**2)
    if q == 'juge':
        [pose('ressus', x, -.26, hs+.05, .70+.06*(i % 3), 'statue', rz=(-.3, .3, 0)[i % 3]) for i, x in enumerate(np.linspace(-2.35, 2.35, 10))]; [pose('ange', s*2.68, -.27, hs+.04, .82, 'statue', rz=-s*.5) for s in (-1, 1)]
        pose('ange2', -.12, -.28, z1+.05, .88, 'statue', rz=.2); pose('diable', .62, -.28, z1+.05, .84, 'statue', rz=-.5); tube([(-.05, -.42, z1+.55), (.25, -.42, z1+.78), (.55, -.42, z1+.60)], .02, 'sculpte', 5); [lathe(x, -.42, z1+.30, [(.0, 0), (.09, .05), (.10, .08), (0, .06)], 'sculpte', 8) for x in (0, .5)]
        [pose(('p_ap', 'p_roi', 'priant')[i % 3], -x, -.26, z1+.05, .80, 'statue', rz=.15) for i, x in enumerate((.75, 1.15, 1.55, 1.95, 2.35))]; [pose(('p_ap', 'p_priant', 'diable')[i % 3], x, -.26, z1+.05, .80, 'statue', rz=.6) for i, x in enumerate((1.1, 1.5, 1.95, 2.35))]
        pose('juge', 0, -.36, z2+.06, 1.95, 'statue'); [pose('ange2', s*.98, -.28, z2+.06, 1.5, 'statue', rz=-s*.3) for s in (-1, 1)]; pose('mere', -1.78, -.26, z2+.06, .95, 'statue', rz=.6); pose('priant', 1.78, -.26, z2+.06, 1.05, 'statue', rz=-.7)
    elif q == 'vierge':
        [pose(('p_ap', 'roi_assis')[i > 2], x, -.26, hs+.05, .80, 'statue') for i, x in enumerate(np.linspace(-1.95, 1.95, 6)+c)]; bx(c-1.1, c+1.1, -.42, -.12, z1+.06, z1+.34, 'sculpte', .03)
        with G.at(c-.75, -.30, z1+.40, ry=pi/2, rx=0): pose('p_ap', 0, 0, 0, 1.45, 'statue', rz=pi/2)
        [pose(f'apotre{i % 5}', x, -.22, z1+.06, .80, 'statue', rz=-(x-c)*.3) for i, x in enumerate(np.linspace(-1.75, 1.75, 8)+c)]
        pose('juge', c+.42, -.32, z2+.05, 1.25, 'statue', rz=-.5); pose('mere', c-.48, -.32, z2+.05, 1.22, 'statue', rz=.55); [pose('priant', c+s*1.32, -.26, z2+.05, .85, 'statue', rz=-s*.9) for s in (-1, 1)]; pose('ange2', c, -.24, z2+1.20, .62, 'statue')
        o2 = [(c-HW-.1, 10.7), (c, 14.0), (c+HW+.1, 10.7)]; [nappe([[(x0+(x1-x0)*u, -W1-e, z0_+(z1_-z0_)*u+h) for u in np.linspace(0, 1, 9)] for e, h in ((0, -.16), (.14, -.10), (.20, .04), (.10, .14), (0, .16))], 'taille') for (x0, z0_), (x1, z1_) in zip(o2, o2[1:])]; [crochet(c+s*(HW+.1)*(1-u), -W1-.10, 10.8+3.3*u, (s*.6, -.35, .3), .24) for s in (-1, 1) for u in np.linspace(.04, .92, 9)]   # le gâble du portail de la Vierge
    else:
        [pose(('p_ap', 'p_priant', 'p_roi', 'p_ange')[i % 4], x, -.26, hs+.05, .78, 'statue', rz=(i % 3-1)*.4) for i, x in enumerate(np.linspace(-2.15, 2.15, 11)+c)]; [pose(('p_ange', 'p_ap', 'p_roi', 'p_priant', 'p_ap')[i % 5], x, -.26, z1+.05, .74, 'statue', rz=(i % 3-1)*.4) for i, x in enumerate(np.linspace(-1.9, 1.9, 10)+c)]
        pose('mere', c, -.36, z2+.05, 1.62, 'statue'); dais(c, -.36, z2+1.66, .34); [pose('ange2', c+s*.78, -.28, z2+.05, 1.15, 'statue', rz=-s*.4) for s in (-1, 1)]; pose('priant', c-1.42, -.26, z2+.05, .85, 'statue', rz=.8); pose('p_roi', c+1.42, -.26, z2+.05, .85, 'statue', rz=-.5)
    # le trumeau et sa statue, les vantaux
    bx(c-.30, c+.30, -.22, .35, 0, hs-.1, 'taille', .04); bx(c-.42, c+.42, -.62, .1, 0, 1.75, 'taille', .05); [profil([(c-.34, a), (c+.34, a), (c+.34, b), (c-.34, b)], [(0, .62), (0, .67), (.04, .67), (.06, .63)], 'taille') for a, b in ((.25, .9), (1.0, 1.62))]; [pose('p_ap', c+x, -.66, z, .52, 'statue') for z in (.31, 1.05) for x in (-.14, .16)]
    console(c, -.42, 2.05, .30); pose({'juge': 'christ', 'vierge': 'vierge', 'anne': 'roi5'}[q], c, -.42, 2.05, 2.35, 'statue'); dais(c, -.42, 4.50, .36)
    for s in (-1, 1):
        nappe([[(c+s*hw, y, z) for y in (-W0-.02, .3, 1.2, 2.2)] for z in (0, 1.8, hs*.7, hs)], 'taille', vers=(-s, 0, 0))
        if q == 'juge':
            with G.at(s*hw, .30, 0, rz=-s*(pi/2-.22) if s < 0 else pi/2-.22+pi): porte(.02, 2.5, hs-.2, 0) if s < 0 else porte(-2.5, -.02, hs-.2, -.12)
        else: porte(*sorted((c+s*.30, c+s*(hw-.02))), hs-.12, .12)
    if q == 'juge': nappe([[(x, y, hs-.02) for x in (-hw, 0, hw)] for y in (-.1, 1, 2.2)], 'abri', vers=(0, 0, -1))
    return o, HW-hw
OG = [portail(P) for P in PORT]
for (o, off), (a, b) in zip(OG, ((-18.1, -7.85), (-5.95, 5.95), (7.85, 18.1))): perce(a, b, 0, HP, -W1, [(o, off, 0)])
# ------------------------------------------------------------------ les contreforts, leurs grandes statues (Étienne, l'Église, la Synagogue, Denis)
ETG = [(0, HP, 2.62), (HP, 18.75, 2.62), (18.75, 32.6, 1.75), (32.6, 42.6, 1.35)]
for u, nm in zip(CT, ('apotre4', 'vierge', 'roi5', 'denis')):
    for z0, z1, w in ETG:
        if z0 == HP: continue
        nappe([[(u+x, y, z) for x, y in ((-.95, .6), (-.95, -w), (-.32, -w), (.32, -w), (.95, -w), (.95, .6))] for z in np.linspace(z0, z1, max(3, round((z1-z0)/1.3)))], 'mur', vers='dehors')
    [bx(u-1.05-e, u+1.05+e, -2.72-e, .3, a, b, 'taille', .05) for a, b, e in ((0, .55, .06), (.55, .72, 0))]
    o = Og(u, 8.75, .62, .35); nappe([[(x, -2.60+.42*(abs(x-u)/.62)**4, z) for x in np.linspace(u-.62, u+.62, 7)] for z in (6.3, 7.5, 8.9)], 'abri', vers=(0, -1, 0)); [col(u+s*.70, -2.72, 6.35, 8.85, .07) for s in (-1, 1)]; tore(o, .06, -2.72, .075, 'sculpte', 8); [nappe([[(u+s*(1.02-1.02*t), -2.66-e, 9.55+1.15*t+h) for t in (0, .5, 1)] for e, h in ((0, -.1), (.14, 0), (0, .1))], 'taille') for s in (-1, 1)]; [crochet(u+s*(1.02-1.02*t), -2.76, 9.6+1.15*t, (s*.6, -.3, .3), .17) for s in (-1, 1) for t in (.12, .38, .64, .88)]
    bx(u-.72, u+.72, -3.05, -2.55, 6.08, 6.32, 'taille', .06); console(u, -2.86, 6.1, .30); pose(nm, u, -2.86, 6.32, 2.35, 'statue'); dais(u, -2.86, 8.78, .42)
def suit(e, w, x=19.98):   # une ligne qui suit les contreforts : ressaut w devant, nu e entre
    O = [(-20.02, .3), (-20.02, -w)]
    for i, u in enumerate(CT): O += ([] if i == 0 else [(u-.95, -e), (u-.95, -w)])+([] if i == 3 else [(u+.95, -w), (u+.95, -e)])
    return O+[(20.02, -w), (20.02, .3)]
def frise(e, w, z, prof, m='taille'):
    C = suit(e, w); P = np.array(C, float); n = len(P)
    for h0 in [0]:
        O = []
        for i in range(n):
            a, b, c_ = P[max(i-1, 0)], P[i], P[min(i+1, n-1)]; d0 = b-a if i else c_-b; d1 = c_-b if i < n-1 else d0; d0 = d0/np.linalg.norm(d0); d1 = d1/np.linalg.norm(d1); n0, n1 = np.array([d0[1], -d0[0]]), np.array([d1[1], -d1[0]]); q = (n0+n1)/max(.4, 1+n0@n1); O.append([(*(b+q*s), z+h) for s, h in prof])
        nappe(np.array(O).transpose(1, 0, 2), m)
frise(W1, 2.62, HP-.12, [(0, 0), (.12, .03), (.14, .14), (.26, .20), (.42, .40), (.48, .44), (.48, .60), (-2.6, .62)]); feuilles(-19.9, 19.9, -2.75, HP+.02, .22, .42)
# ================================================================== 2. la galerie des vingt-huit rois (14,7 à 18,8 m)
mur(-19.98, 19.98, HP+.4, 18.7, -1.05, 'abri'); X = []
for a, b in ((-18.1, -7.85), (-5.95, 5.95), (7.85, 18.1)): X += [(x, (b-a)/8, 0) for x in a+(np.arange(8)+.5)*(b-a)/8]
X += [(u, 1.9, 1) for u in CT]; X.sort(); w = 2.30
for i, (u, l, k) in enumerate(X):
    y = w+(.30 if k else 0); bx(u-.42, u+.42, -y-.22, -y+.5, HP+.48, HP+.72, 'taille', .04); pose(f'roi{(i*3) % 7}', u, -y+.14, HP+.72, 2.72, 'statue', rz=((i*5) % 7-3)*.05); hl = l/2-.02 if not k else .72; o = Og(u, 17.72, hl-.06, .10)
    [col(u+s*(l/2 if not k else .84), -y-.05, HP+.5, 17.75, .085) for s in ((-1, 1) if k or not i or X[i-1][2] else (1,))]; tore(o, 0, -y-.05, .085, 'sculpte', 7); tri = [(u+hl*.62*math.sin(t)*(1+.0*t), -y+.02, 17.70+.16+.34*abs(math.cos(t*1.5))**.6*(1 if abs(t) < 1.05 else .35)) for t in np.linspace(-1.5, 1.5, 15)]; tube(tri, .05, 'sculpte', 5); [lathe(u+s*(l/2 if not k else .84), -y-.10, 18.02, [(.16, 0), (.16, .30), (.10, .34), (0, .62)], 'sculpte', 6) for s in (-1, 1)]
    perce(u-(l/2 if not k else .95), u+(l/2 if not k else .95), 17.72, 18.62, -y, [(o, 0, 17.72)], 'taille')
frise(w, 2.60, 18.52, [(-1.2, 0), (.06, 0), (.10, .10), (.30, .22), (.34, .24), (.34, .36), (-2.8, .38)]); feuilles(-19.9, 19.9, -2.68, 18.58, .18, .42)
for a, b in ((-18.05, -7.9), (-5.9, 5.9), (7.9, 18.05)): balustrade(a, b, -2.42, 18.9)
for u in CT: balustrade(u-.9, u+.9, -2.72, 18.9); [bx(u+s*.95-.12, u+s*.95+.12, -2.85, -2.30, 18.88, 20.05, 'taille', .03) for s in (-1, 1)]
# ================================================================== 3. l'étage de la rose (18,8 à 32,6 m)
YR, ZR = 0., 25.75; pose('vierge', 0, -1.75, 19.95, 3.1, 'statue'); [pose('ange', s*1.75, -1.65, 19.95, 2.6, 'statue', rz=-s*.35) for s in (-1, 1)]; [bx(x-.55, x+.55, -2.15, -1.2, 18.88, 19.95, 'taille', .05) for x in (-12.98, -1.75, 0, 1.75, 12.98)]; pose('adam', -12.98, -1.6, 19.95, 2.7, 'statue'); pose('eve', 12.98, -1.6, 19.95, 2.7, 'statue')
def cercle(R, y, r, m='sculpte', n=64, seg=7, x=0, z=ZR): n = int(n*F0**.6); tube([(x+R*math.cos(t), y, z+R*math.sin(t)) for t in np.linspace(0, 2*pi, n+1)], r, m, seg)
def couronne(P, m, n=72): n = int(n*F0**.6); nappe([[(R*math.cos(t), y, ZR+R*math.sin(t)) for t in np.linspace(0, 2*pi, n+1)] for R, y in P], m)
# le mur autour de la rose : un carré percé d'un cercle, sous le grand arc
T = np.linspace(0, 2*pi, 65); ca = [(5.95*np.clip(1.5*math.cos(t), -1, 1), np.clip(1.5*math.sin(t), -1, 1)) for t in T]; nappe([[((5.62*math.cos(t))*(1-k)+x*k, -.0, (ZR+5.62*math.sin(t))*(1-k)+(ZR+(z*(32.6-ZR) if z > 0 else z*(ZR-18.8)))*k) for t, (x, z) in zip(T, ca)] for k in (0, .33, .66, 1)], 'mur', vers=(0, -1, 0))
couronne([(5.62, 0), (5.62, -.30), (5.45, -.42), (5.25, -.36), (5.22, -.10), (5.08, -.02), (4.98, .10), (4.96, .42), (4.80, .50)], 'sculpte'); cercle(5.40, -.42, .10); cercle(5.05, -.03, .09); cercle(4.84, .34, .09)
[crochet(5.75*math.cos(t), -.12, ZR+5.75*math.sin(t), (math.cos(t)*.45, -.8, math.sin(t)*.45-.2), .20) for t in np.linspace(0, 2*pi, 57 if not LEGER else 29)[:-1]]
def rayon(a, r0, r1, y, e, ch=1): p = lambda r: (r*math.cos(a), y, ZR+r*math.sin(a)); tube([p(r0), p(r0+.10), p(r0+.14), p(r1-.18), p(r1-.12), p(r1)], [e*1.7, e*1.6, e, e, e*1.3, e*1.8], 'sculpte', 7)
cercle(.62, .30, .10, n=32); cercle(.44, .34, .05, n=24); [cercle(.15, .34, .035, x=.29*math.cos(a), z=ZR+.29*math.sin(a), n=14, seg=5) for a in np.arange(6)*pi/3]
for i in range(12):   # douze pétales au cœur, vingt-quatre autour
    a = i*pi/6; rayon(a, .70, 2.02, .30, .062); P = [(2.02+.40*math.sin(pi*v)**.7, a+pi/6*v) for v in np.linspace(0, 1, 9)]; tube([(r*math.cos(t), .30, ZR+r*math.sin(t)) for r, t in P], .062, 'sculpte', 6); cercle(.155, .32, .04, x=2.42*math.cos(a), z=ZR+2.42*math.sin(a), n=16, seg=5)
cercle(2.66, .30, .10)
for i in range(24):
    a = i*pi/12+pi/24; rayon(a, 2.74, 4.12, .30, .058); P = [(4.12+.33*math.sin(pi*v)**.7, a+pi/12*v) for v in np.linspace(0, 1, 9)]; tube([(r*math.cos(t), .30, ZR+r*math.sin(t)) for r, t in P], .058, 'sculpte', 6); cercle(.15, .32, .038, x=4.55*math.cos(a), z=ZR+4.55*math.sin(a), n=16, seg=5)
    [boule(3.98*math.cos(a+s*.06), .30, ZR+3.98*math.sin(a+s*.06), .05, 'sculpte', nu=6, nv=4) for s in (-1, 1)] if not LEGER else 0
nappe([[(x, -.62*(1 if j else 0), 31.35+j*.0) for x in (-5.95, 0, 5.95)] for j in (0, 1)], 'taille', vers=(0, 0, 1)); [col(s*5.72, -.35, 18.95, 27.2, .13) for s in (-1, 1)]; o = Og(0, 27.2, 5.6, .9)
tube([(x, -.35, z) for x, z in [(5.72*math.cos(t), 27.2+4.35*math.sin(t)) for t in np.linspace(0, pi, 33)]], .14, 'sculpte', 7); bx(-5.95, 5.95, -.62, 0, 31.7, 31.95, 'taille', .05)
for s0 in (-1, 1):   # les baies géminées des côtés
    c = s0*12.98; O = Og(c, 25.2, 3.6, 1.3); L_ = [Og(c+s*1.72, 24.6, 1.30, .75) for s in (-1, 1)]
    perce(c-5.13, c+5.13, 18.8, 32.6, 0, [(O, 0, 19.6)]); perce(c-3.6, c+3.6, 19.6, O.som()+.02, .42, [(l, 0, 20.1) for l in L_], 'mur2') ; bande(O, [(0, 0), (.0, .10), (-.14, .14), (-.18, .28), (-.02, .42)], 'taille', 14, 19.6)
    for off, y, r in ((.02, -.10, .12), (.26, -.12, .10), (-.16, .16, .09)): tore(O, off, y, r, 'sculpte', 14, 25.0, 7)
    [col(c+s*(3.6+q), y, 19.0, 25.1, r) for s in (-1, 1) for q, y, r in ((.02, -.10, .11), (.26, -.12, .09), (-.16, .16, .08))]; [crochet(x, -.1, z, ((x-c)*.12, -.7, .2), .20) for x, z in O.pts(.46, 26)[1:-1:2]]
    for l in L_: plein(l, .78, 'ombre', 20.1); bande(l, [(0, .42), (-.08, .5), (-.10, .78)], 'taille', 10, 20.1); tore(l, .05, .36, .075, 'sculpte', 10, 20.1); [bx(l.cx-1.2, l.cx+1.2, .52, .80, z, z+.07, 'plomb', .01) for z in np.arange(20.4, 26.2, .42 if not LEGER else .84)]
    col(c, .26, 19.7, 24.7, .13); cercle(.88, .34, .10, x=c, z=27.55, n=36); cercle(.70, .38, .06, x=c, z=27.55, n=30); [cercle(.24, .38, .045, x=c+.40*math.cos(a), z=27.55+.40*math.sin(a), n=16, seg=5) for a in np.arange(6)*pi/3]
    [bx(c+s*4.6-.35, c+s*4.6+.35, -.28, 0, 19.6, 19.8, 'taille', .04) for s in (-1, 1)]
frise(0, 1.75, 32.05, [(0, 0), (.10, .03), (.14, .12), (.34, .30), (.42, .34), (.42, .50), (-1.7, .54)]); feuilles(-19.9, 19.9, -.18, 32.15, .20, .42)
# ================================================================== 4. la grande galerie à claire-voie (32,6 à 42,6 m)
G.objet('haut')
mur(-5.95, 5.95, 32.6, 41.2, 1.35, 'ombre'); [mur(a, b, 32.6, 42.0, .95, 'mur2') for a, b in ((-18.1, -7.85), (7.85, 18.1))]
for a, b in ((-18.1, -7.85), (-5.95, 5.95), (7.85, 18.1)):
    n = 7 if a > -6.5 and a < 0 else 6; P = np.linspace(a+.12, b-.12, n+1); l = P[1]-P[0]
    for x in P: col(x, -.62, 32.75, 38.9, .13, seg=9); col(x, .30, 32.75, 38.9, .10, seg=7) if not LEGER else 0
    for p, q in zip(P, P[1:]):
        m_ = (p+q)/2; col(m_, -.62, 32.75, 38.0, .085); O = Og(m_, 38.9, l/2-.02, .55); tore(O, 0, -.62, .11, 'sculpte', 9); tore(O, -.14, -.50, .06, 'sculpte', 8)
        for s in (-1, 1): o = Og(m_+s*l/4, 38.0, l/4-.05, .16); tore(o, 0, -.60, .07, 'sculpte', 6)
        cercle(.23, -.60, .055, x=m_, z=39.12, n=20, seg=6); [boule(m_+.15*math.cos(t), -.60, 39.12+.15*math.sin(t), .05, 'sculpte', nu=6, nv=4) for t in (pi/2, pi/2+2.1, pi/2-2.1)]; perce(p, q, 38.9, 41.3, -.52, [(O, 0, 38.9)], 'taille'); [boule((p+q)/2+s*l*.42, -.60, 40.35, .16, 'sculpte', (1, .5, 1), 8, 5) for s in (-1, 1)]
    bx(a, b, -.9, .5, 32.55, 32.76, 'taille', .04)
nappe([[(x, y, 42.45) for x in np.linspace(-19.98, 19.98, 9)] for y in (-.7, 1.5)], 'taille', vers=(0, 0, 1)); mur(-5.95, 5.95, 41.2, 42.45, .2, 'mur2', (0, 1, 0))
frise(.5, 1.35, 41.25, [(0, 0), (.08, .02), (.12, .22), (.34, .52), (.52, .74), (.58, .78), (.58, 1.10), (-1.7, 1.14)]); feuilles(-19.9, 19.9, -.78, 41.55, .30, .46); 
for a, b in ((-18.0, -7.95), (-5.9, 5.9), (7.95, 18.0)): balustrade(a, b, -.92, 42.4, 1.15, .5)
for u in CT: balustrade(u-.95, u+.95, -1.72, 42.4, 1.15, .5); [bx(u+s*.98-.17, u+s*.98+.17, -1.92, -.75, 42.38, 43.62, 'taille', .04) for s in (-1, 1)]
CH = ('stryge', 'oiseau', 'lion', 'cornu')
for i, u in enumerate(CT):   # les chimères de Viollet-le-Duc, aux angles de la galerie
    for s in (-1, 1): pose(CH[(2*i+(s > 0)) % 4], u+s*.80, -1.62, 43.62, 1.62, 'chimere', rz=s*.55)
    pose('gargouille', u, -1.95, 41.9, 1.75, 'chimere', rx=.16)
for i, u in enumerate((-15.6, -10.3, 10.3, 15.6)): pose(CH[(i*3+1) % 4], u, -.90, 43.60, 1.45, 'chimere', rz=(-.2, .3, -.3, .2)[i])
[pose('gargouille', u, -1.0, 41.9, 1.45, 'chimere', rx=.16) for u in (-13, -3, 3, 13)]
# ================================================================== 5. une tour (42,6 à 63,4 m), ses quatre faces : elle sert deux fois
G.objet('tour'); H = 6.55
for f in range(4):
    with G.at(0, 0, 0, rz=f*pi/2):
        B = [Og(s*2.62, 55.2, 1.28, 1.15) for s in (-1, 1)]; perce(-H, H, 42.4, 62.3, -H, [(b, .78, 44.3) for b in B])
        for b in B:
            bande(b, [(.78, -H), (.60, -H+.08), (.58, -H+.28), (.40, -H+.34), (.38, -H+.52), (.20, -H+.58), (.18, -H+.76), (0, -H+.82), (0, -H+1.4)], 'taille', 12, 44.3); plein(b, -H+1.45, 'noir', 44.3, 0)
            for off, y, r in ((.80, -.06, .10), (.58, .10, .085), (.38, .34, .08), (.18, .58, .07)): tore(b, off, -H+y, r, 'sculpte', 12, 55.1); [col(b.cx+s*(b.hw+off), -H+y, 44.35, 55.2, r*.92, seg=7) for s in (-1, 1)]
            for z in np.arange(44.9, 58.6, .78 if not LEGER else 1.56):   # les abat-sons de bois et de plomb
                h = 1.24 if z < 55.4 else max(0, math.sqrt(max(0, (1.28+1.15)**2-(z+.35-55.2)**2))-1.15)-.04
                if h > .15: nappe([[(b.cx+x, -H+.80+y, z+k) for x in (-h, h)] for y, k in ((0, 0), (.62, .52), (.62, .58), (0, .07), (0, 0))], 'plomb')
            col(b.cx, -H+.62, 44.35, 55.4, .10) if not LEGER else 0
            for s in (-1, 1): [crochet(b.cx+s*(b.hw+.48), -H+.12, z, (s*.0, -1, .1), .19) for z in np.arange(45.2, 55, .62 if not LEGER else 1.3)]
            [crochet(x, -H-.05, z, ((x-b.cx)*.25, -.7, .25), .23) for x, z in b.pts(1.0, 18)[1:-1:2]]; tore(b, 1.0, -H-.02, .08, 'sculpte', 12, None)
        nappe([[(x, -H-e, z) for x in (-H, 0, H)] for e, z in ((0, 44.0), (.22, 44.1), (.22, 44.28), (0, 44.42))], 'taille'); [boule(s*2.62+q*1.9, -H-.04, 59.6, .2, 'sculpte', (1, .5, 1), 9, 5) for s in (-1, 1) for q in (-1, 1)]
        for s in (-1, 1):   # les contreforts d'angle, leurs crochets
            nappe([[(s*(H-1.30), -H, z), (s*(H-1.30), -H-.62, z), (s*(H+.0), -H-.62, z), (s*(H+.62), -H-.62, z)] for z in np.linspace(42.4, 60.6, 13)], 'mur', vers=(0, -1, 0)); [crochet(s*(H-1.30), -H-.62, z, (-s*.6, -.6, .1), .22) for z in np.arange(44.4, 60.2, .75 if not LEGER else 1.5)]; [col(s*(H-.34), -H-.68, z, z+4.9, .10) for z in (44.6, 50.0, 55.4)] if not LEGER else 0
            bx(*sorted((s*(H-1.45), s*(H+.70))), -H-.74, -H+.1, 60.5, 60.75, 'taille', .04); o = Og(s*(H-.35), 60.2, .5, .3)
        C = [(-H-.62, -H-.62), (H+.62, -H-.62)]; nappe([[(x*(1+0*e), -H-.62-e, z) for x in np.linspace(-H-.62-e, H+.62+e, 5)] for e, z in ((-.62, 60.9), (-.55, 61.0), (-.50, 61.25), (-.1, 61.9), (.22, 62.35), (.30, 62.4), (.30, 62.9), (.0, 63.0), (-.9, 63.38))], 'taille'); [crochet(x, -H-.42, 61.55, (0, -.9, .1), .34) for x in np.arange(-6.6, 6.8, .56 if not LEGER else 1.1)]; [crochet(x, -H-.30, 61.05, (0, -.9, .1), .22) for x in np.arange(-6.3, 6.5, .56)] if not LEGER else 0
        balustrade(-6.35, 6.35, -H-.32, 63.3, 1.15, .5); pose('gargouille_', -6.9, -H-.75, 61.9, 1.9, 'chimere', rz=-pi/4*0+.0, rx=.15); pose('gargouille_', 2.3, -H-.6, 61.9, 1.5, 'chimere', rx=.15)
        bx(-7.25, -6.5, -7.25, -6.5, 62.9, 64.55, 'taille', .05); pose(CH[f]+'_', -6.86, -6.86, 64.55, 1.5, 'chimere', rz=-pi/4); pose(CH[(f+2) % 4]+'_', 0, -H-.34, 64.45, 1.35, 'chimere')
nappe([[(x, y, 63.34) for x in np.linspace(-H-.3, H+.3, 8)] for y in np.linspace(-H-.3, H+.3, 8)], 'plomb', vers=(0, 0, 1))
# ================================================================== 6. le flanc (0 à 42,6 m), côté sud ; retourné pour le nord : x = 19,98 (le nu), y de 0 à 13,1
G.objet('flanc')
with G.at(19.98, 0, 0, rz=pi/2):   # (x local : la profondeur ; -y local : vers le dehors)
    w1 = Og(6.6, 27.0, 1.5, 1.2); w2 = Og(6.6, 9.4, 1.25, 1.0); perce(-.3, 13.2, 0, 14.2, 0, [(w2, .3, 5.4)]); mur(-.3, 13.2, 14.2, 18.8, .0, 'mur'); perce(-.3, 13.2, 18.8, 32.6, 0, [(w1, .4, 20.4)]); mur(-.3, 13.2, 32.6, 42.4, .35, 'mur2')
    for o, off, zb in ((w1, .4, 20.4), (w2, .3, 5.4)): bande(o, [(off, 0), (off*.5, .12), (off*.45, .30), (0, .38), (0, .75)], 'taille', 12, zb); plein(o, .72, 'ombre', zb); tore(o, off, -.04, .10, 'sculpte', 12, zb); tore(o, off*.45, .20, .08, 'sculpte', 12, zb); col(o.cx, .55, zb, o.hs, .09); [crochet(x, -.05, z, ((x-o.cx)*.2, -.7, .25), .22) for x, z in o.pts(off+.25, 16)[1:-1:2]]; [bx(o.cx-o.hw, o.cx+o.hw, .55, .70, z, z+.05, 'fer', .01) for z in np.arange(zb+.6, o.hs, .9)]
    for a, b in ((-1.2, 1.2), (11.2, 13.25)):
        for z0, z1, w in ((0, 14.2, 1.7), (14.2, 32.6, 1.3), (32.6, 42.4, 1.0)): nappe([[(x, y, z) for x, y in ((a, .4), (a, -w), ((a+b)/2, -w), (b, -w), (b, .4))] for z in np.linspace(z0, z1, max(3, round((z1-z0)/1.5)))], 'mur', vers='dehors'); nappe([[(a-.05, -w-.02, z1), (b+.05, -w-.02, z1)], [(a-.05, -w+.45, z1+.55), (b+.05, -w+.45, z1+.55)]], 'taille', vers=(0, -1, 1))
        pose('gargouille_', (a+b)/2, -1.3, 32.0, 1.7, 'chimere', rx=.16); pose('gargouille_', (a+b)/2, -1.1, 41.7, 1.7, 'chimere', rx=.16)
    for z, w in ((13.9, .3), (18.4, .3), (32.05, .35)): nappe([[(x, -e, z+h) for x in np.linspace(1.2, 11.2, 6)] for e, h in ((0, 0), (.1, .04), (.14, .14), (w, .32), (w+.06, .5), (0, .6))], 'taille'); [crochet(x, -.12, z+.08, (0, -1, 0), .2) for x in np.arange(1.5, 11.1, .45 if not LEGER else .9)]
    P = np.linspace(1.3, 11.1, 7)
    for x in P: col(x, -.12, 32.75, 38.9, .12)
    for p, q in zip(P, P[1:]): o = Og((p+q)/2, 38.9, (q-p)/2-.02, .5); tore(o, 0, -.12, .10, 'sculpte', 8); perce(p, q, 38.9, 41.4, 0, [(o, 0, 38.9)], 'taille')
    nappe([[(x, -e, 41.25+h) for x in np.linspace(-.9, 13.3, 8)] for e, h in ((0, 0), (.12, .22), (.4, .55), (.95, .76), (1.0, 1.1), (-1.4, 1.14))], 'taille'); [crochet(x, -.35, 41.55, (0, -1, 0), .3) for x in np.arange(1.4, 11.2, .5 if not LEGER else 1.)]; balustrade(-.8, 13.2, -.75, 42.4, 1.15, .5); [pose(CH[i]+'_', x, -.75, 43.58, 1.5, 'chimere', rz=r) for i, (x, r) in enumerate(((3.2, .2), (9.8, -.2)))]
nappe([[(x, 13.15, z) for x in np.linspace(6.4, 19.98, 8)] for z in np.linspace(14, 42.4, 16)], 'mur', vers=(0, 1, 0)); nappe([[(6.45, y, z) for y in np.linspace(.4, 13.15, 7)] for z in np.linspace(31, 42.4, 8)], 'mur', vers=(-1, 0, 0)); nappe([[(x, y, 42.4) for x in np.linspace(6.4, 19.98, 6)] for y in (0, 6, 13.15)], 'taille', vers=(0, 0, 1))
# ================================================================== 7. les vitraux de la façade : chaque morceau de verre a sa couleur, serti de plomb
G.objet('verre'); C_ = lambda i, j, k=0: f'v{int((math.sin(i*12.99+j*78.2+k*3.7)*43758.5) % 8)}'
def secteur(r0, r1, a0, a1, m, y=.46): g = .010; nappe([[(r*math.cos(a), y, ZR+r*math.sin(a)) for a in np.linspace(a0+g/max(r, .2), a1-g/max(r, .2), 3)] for r in (r0+g, r1-g)], m, vers=(0, -1, 0))
for i in range(12):   # les médaillons du cœur et leurs fonds
    a = i*pi/6; q = pi/6
    for r0, r1, n, c in ((.70, .98, 2, 'v0 v5'), (.98, 1.10, 1, 'v2'), (1.10, 1.66, 3, 'v1 v0 v1'), (1.66, 1.78, 1, 'v2'), (1.78, 2.10, 2, 'v5 v0'), (2.10, 2.62, 4, 'v0 v1 v1 v0')): c = c.split(); [secteur(r0, r1, a+q*j/n, a+q*(j+1)/n, c[(j+(i%2 if n > 1 else 0)) % len(c)]) for j in range(n)]
for i in range(24):   # les vingt-quatre pétales : un médaillon rouge ou bleu, son filet d'or, les écoinçons
    a = i*pi/12+pi/24; q = pi/12; A, B = ('v1', 'v0') if i % 2 else ('v5', 'v1')
    for r0, r1, n, c in ((2.74, 2.98, 2, (B, 'v0')), (2.98, 3.06, 1, ('v2',)), (3.06, 3.52, 3, (A, 'v7' if i % 4 == 0 else 'v3', A)), (3.52, 3.60, 1, ('v2',)), (3.60, 4.10, 3, ('v0', B, 'v0')), (4.10, 4.20, 1, ('v3',)), (4.20, 4.85, 4, ('v0', A, 'v4', 'v0'))): [secteur(r0, r1, a+q*j/n, a+q*(j+1)/n, c[j % len(c)]) for j in range(n)]
for i in range(12): secteur(.02, .60, i*pi/6, (i+1)*pi/6, ('v2', 'v0', 'v1')[i % 3])
couronne([(4.95, .47), (.01, .47)], 'noir', 40)
for s0 in (-1, 1): nappe([[(s0*12.98+r*math.cos(t), .50, 27.55+r*math.sin(t)) for t in np.linspace(0, 2*pi, 25)] for r in (.86, .45, .01)], 'v0', vers=(0, -1, 0))
# ================================================================== l'ombre douce du ciel
NOMS = ['bas', 'haut', 'tour', 'flanc', 'verre']
D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: (len(d['V']), len(d['T'])) for n, d in D0.items()}, 'total', sum(len(d['T']) for d in D0.values()), 'avec les reprises', sum(len(d['T'])*(2 if n in ('tour', 'flanc') else 1) for n, d in D0.items()), round(time.time()-t0), 's', flush=True)
if 'compte' in sys.argv:
    for k, v in sorted(QUI.items(), key=lambda q: -q[1])[:26]: print(k, v)
    sys.exit()
if LEGER:
    A = pickle.load(open(TMP, 'rb')); nom = 'facade-l'; RES = D0
    for n in NOMS: copier(D0[n], A[n]) if n != 'verre' else D0[n].update(J=np.full((len(D0[n]['V']), 3), .6), L=np.zeros((len(D0[n]['V']), 3)))
else:
    RES = {}; nom = 'facade'
    for n in NOMS:
        if n == 'verre': RES[n] = D0[n]; D0[n].update(J=np.full((len(D0[n]['V']), 3), .6), L=np.zeros((len(D0[n]['V']), 3))); continue
        scene(); fond((1, 1, 1), 1.); o, D = poser(n); me = bpy.data.meshes.new('sol'); me.from_pydata([(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [], [(0, 1, 2, 3)]); sol = bpy.data.objects.new('sol', me); bpy.context.scene.collection.objects.link(sol); bpy.context.scene.cycles.max_bounces = 2; bpy.context.scene.cycles.diffuse_bounces = 1
        c = cuire(o, SPP); D['J'] = remplir(D, c); D['J'] = np.repeat(np.clip(lisse(D, D['J'], r=.12).mean(1, keepdims=True), 0, 1.2), 3, 1); D['L'] = D['J']*0; RES[n] = D; print(n, 'lumière', np.percentile(D['J'], [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
    pickle.dump(RES, open(TMP, 'wb'))
os.makedirs(OUT, exist_ok=True); ecrire(f'{OUT}/{nom}.bin', RES, {}); print(nom, os.path.getsize(f'{OUT}/{nom}.bin')//1024, 'Ko', round(time.time()-t0), 's')

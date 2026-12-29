# Les personnages, resculptés un à un : une seule peau par personnage, des os (bassin, buste, tête, mâchoire, yeux, paupières, bras, jambes, plume, cape) et leurs poids
#   python personnages.py <dossier> <nom> [échantillons] [leger|compte]     Mètres ; x à droite, -y vers l'avant, z en haut ; debout, les bras le long du corps
#   Clopin (10.472), le roi des Truands, sert de modèle aux autres : mêmes os, même visage à modeler, mêmes étoffes.
import os, sys, time, pickle; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from math import sin, cos, pi
import sculpt; from sculpt import *; from sculpt import _maillage; from glaise import Glaise, reduire
OUT = sys.argv[1]; NOM = sys.argv[2]; SPP = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 48; FOU = 'foule' in sys.argv; LEG = FOU or 'leger' in sys.argv; t0 = time.time(); S2 = (-1, 1); A_ = np.array
if LEG: sculpt.FIN = .32 if FOU else .55
F_ = lambda a, b: (max(4, int(b*.6)) if FOU and isinstance(b, int) and b > 4 else b) if LEG else a; sm = lambda u: (lambda q: q*q*(3-2*q))(np.clip(u, 0, 1)); R_ = np.random.default_rng(5)
OS = ['bassin', 'buste', 'tete', 'machoire', 'bras0', 'avant0', 'bras1', 'avant1', 'cuisse0', 'tibia0', 'cuisse1', 'tibia1', 'oeil0', 'oeil1', 'paup0', 'paup1', 'plume', 'cape']; IO = {n: i for i, n in enumerate(OS)}
from math import sin, cos, pi
TAG = {}
@contextmanager
def os_(b, f=None, teinte=None):   # les morceaux posés ici suivent l'os b ; f(V) -> (os2, poids de l'os2)
    cur = G.cur; L = G.objs[cur]; k = len(L); yield
    for i in range(k, len(L)): TAG.setdefault((cur, i), (b, f, teinte))   # (un os_ dans un os_ : le plus proche l'emporte)
def pt(p):   # un point local -> le monde (la pile de repères)
    p = np.asarray(p, float)
    for M, t in reversed(G.st): p = p@M.T+t
    return p
def loc(V, M, t): return (V-t)@M/(np.linalg.norm(M[:, 0])**2)
def peau(g, m, nf, lis=2, trie=None):   # tendre, alléger, colorer (trie(centres) -> indice de couleur)
    V, F = g.peau(lis); V, F = reduire(V, F, nf)
    if trie is None: G.add(V, F, m, L=9, ang=80); return
    k = trie(V[F].mean(1))
    for i, n in enumerate(m):
        if (k == i).any(): G.add(V, F[k == i], n, L=9, ang=80)
def surf(g, x, z, e=0., arr=False):   # le point de la peau vu de face en (x, z), décollé de e
    i = (A_([x, z])-g.mn[[0, 2]])/g.pas; a, b = int(i[0]), int(i[1]); fx, fz = i-[a, b]; c = (g.D[a, :, b]*(1-fx)+g.D[a+1, :, b]*fx)*(1-fz)+(g.D[a, :, b+1]*(1-fx)+g.D[a+1, :, b+1]*fx)*fz; c = c-e
    r = range(len(c)-1, 0, -1) if arr else range(len(c)-1)
    for j in r:
        k = j-1 if arr else j+1
        if c[j] >= 0 > c[k]: return A_([x, g.mn[1]+g.pas*(j+(k-j)*c[j]/(c[j]-c[k])), z])
    return A_([x, 0, z])
def galon(g, P, r, m, e=.001, seg=6, k=4): lisr([surf(g, x, z, e) for x, z in P], r, m, seg, k)   # un cordon qui court sur la peau
def grelot(p, r=.014, m='or'): x, y, z = p; boule(x, y, z, r, m, nu=F_(14, 9), nv=F_(10, 6)); tube([(x+r*1.01*cos(a), y+r*1.01*sin(a), z) for a in np.linspace(0, 2*pi, F_(18, 10))], r*.10, 'or2', 5); boule(x, y-r*.55, z-r*.62, r*.30, 'noir', nu=7, nv=5)
def tresse(P, r, m, n=None):   # un galon tressé : deux brins qui s'enroulent
    P = courbe(P, 6); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; u = np.cross(T, [0, 0, 1.]); u /= np.linalg.norm(u, axis=1)[:, None]+1e-9; w = np.cross(T, u); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    for q in S2: a = l/(r*3.2)+q*pi/2; tube(P+(u*np.cos(a)[:, None]+w*np.sin(a)[:, None])*r*.62, r*.72, m, 5)
# les matières : couleur, rugosité, éclat, étoffe (0 lisse, 1 tissée)
for n, c, ro, me, et in (('peau', '#a9693f', .62, 0, 0), ('levre', '#7e332c', .45, 0, 0), ('gencive', '#5a1a1c', .4, 0, 0), ('bouche', '#200a0a', .6, 0, 0), ('dent', '#f3ead6', .28, 0, 0), ('dentor', '#e0a62e', .25, .4, 0), ('blanc', '#f4efe4', .22, 0, 0), ('iris0', '#3a1c0a', .2, 0, 0), ('iris1', '#8a4c14', .2, 0, 0), ('iris2', '#d08a2c', .2, 0, 0), ('pup', '#080505', .12, 0, 0), ('clair', '#ffffff', .1, 0, 0),
    ('cheveu', '#1c1210', .58, 0, 0), ('cheveu2', '#33211a', .58, 0, 0), ('masque', '#14603a', .5, 0, 1), ('or', '#d9a035', .34, .35, 0), ('or2', '#a8701c', .4, .35, 0), ('noir', '#120d0c', .6, 0, 0), ('bord', '#7d1526', .8, 0, 1), ('bord2', '#5d0e1c', .8, 0, 1), ('vert', '#1d6b3c', .78, 0, 1), ('vert2', '#12492a', .8, 0, 1), ('ocre', '#d08a24', .7, 0, 1), ('ecru', '#efe4cb', .75, 0, 1), ('nuit', '#2a1c44', .85, 0, 1), ('nuit2', '#d6912c', .7, 0, 1),
    ('pc0', '#2c5fa0', .8, 0, 1), ('pc1', '#b8382a', .8, 0, 1), ('pc2', '#d9b24a', .8, 0, 1), ('pc3', '#3d7f58', .8, 0, 1), ('pc4', '#8b4b86', .8, 0, 1), ('cuir', '#5a3018', .55, 0, 0), ('cuir2', '#3a1d0e', .55, 0, 0), ('plume0', '#e2a02c', .7, 0, 0), ('plume1', '#f3cf74', .7, 0, 0), ('plume2', '#b8431f', .7, 0, 0), ('rubis', '#c0142c', .12, .1, 0), ('fil', '#f1e6c8', .7, 0, 0)): mat(n, c, rough=ro, metal=me); MAT[n]['et'] = et
def oeil(q, c, r, ir='iris'):   # le globe, peint en cercles ; la paupière du haut (qui se ferme), celle du bas
    b = 0 if q < 0 else 1; n = F_(28, 16)
    with os_('oeil%d' % b):
        for a0, a1, m, e in ((0, .22, 'pup', .0), (.22, .30, ir+'2', 0), (.30, .40, ir+'1', 0), (.40, .47, ir+'0', 0), (.47, pi, 'blanc', 0)): nappe([[(c[0]+r*sin(a)*cos(t), c[1]-r*cos(a), c[2]+r*sin(a)*sin(t)) for t in np.linspace(0, 2*pi, n+1)] for a in np.linspace(a0, a1, 3 if a1 < 1 else F_(12, 7))], m, vers='dehors')
    with os_('tete'): boule(c[0]-.0052, c[1]-r*.965, c[2]+.0066, .0030, 'clair', (1, .5, 1), 8, 6); boule(c[0]+.0048, c[1]-r*.985, c[2]-.0050, .0014, 'clair', (1, .5, 1), 6, 5)
def paupieres(q, c, r, ouv, m='peau', cil='noir', kR=1.075, bas=True, lg=1.):
    b = 0 if q < 0 else 1; R = r*kR; n = F_(22, 12)
    f = lambda t, a, R=R: (c[0]+R*cos(t)*cos(a), c[1]-R*sin(t)*cos(a), c[2]+R*sin(a))   # t le long de l'œil, a la hauteur
    with os_('paup%d' % b):
        h = lambda t: ouv*(.55+.45*sin(t))+.10*q*cos(t)*-1; nappe([[f(t, h(t)+(1.45-h(t))*v) for t in np.linspace(.05, pi-.05, n)] for v in np.linspace(0, 1, F_(8, 5))], m, vers='dehors'); lisr([f(t, h(t), R*1.01) for t in np.linspace(.12, pi-.12, 9)], [.0010, .0021, .0014], cil, 6, 3)
        for k in range(F_(9, 0)): t = .35+k*.30; p = A_(f(t, h(t), R)); d = A_(f(t, h(t)+.55, R*(1+.42*lg)))-p; lisr([p, p+d*.55+A_([0, -.001, 0]), p+d*.8+A_([0, 0, .003])], [.0007, .0006, .0002], cil, 4, 2)
    if not bas: return
    with os_('tete'): g = lambda t: -.62*(.6+.4*sin(t)); nappe([[f(t, -1.45+(g(t)+1.45)*v) for t in np.linspace(.05, pi-.05, n)] for v in np.linspace(0, 1, F_(6, 4))], m, vers='dehors')
# ===================================================================================== Clopin
def clopin():
    TM, TT = np.eye(3)*1.10, A_([0, -.012, 1.578]); tl = lambda V: loc(V, TM, TT)
    G.objet('tete')
    with G.at(0, -.012, 1.578, sc=1.10):
        g = Glaise((-.112, -.150, -.160), (.112, .125, .150), .0021 if not LEG else .0030)
        g.ell((0, .014, .030), (.080, .096, .098), .01); g.ell((0, -.020, -.045), (.060, .068, .075), .035)
        for q in S2:
            g.cone((q*.052, -.002, -.060), (q*.010, -.066, -.112), .0145, .0140, .030); g.ell((q*.0485, -.060, -.017), (.024, .019, .015), .018); g.ell((q*.0400, -.073, -.043), (.0165, .0140, .0165), .014)
            g.meche([(q*.010, -.090, .032), (q*.030, -.093, .040), (q*.056, -.074, .030)], [.0065, .0085, .0050], .014)
        g.ell((0, -.074, -.116), (.021, .018, .017), .018); g.ell((0, -.090, -.119), (.0050, .006, .006), .006, True)
        for q in S2: g.ell((q*.0345, -.092, .008), (.0220, .0175, .0180), .012, True)
        g.cone((0, -.084, .028), (0, -.112, -.020), .0078, .0088, .014); g.ell((0, -.1075, .004), (.0072, .0115, .0150), .009); g.ell((0, -.1190, -.0275), (.0098, .0110, .0098), .008); g.ell((0, -.112, -.036), (.0050, .009, .0050), .005)
        for q in S2: g.ell((q*.0142, -.102, -.030), (.0070, .0115, .0082), .006); g.ell((q*.0068, -.110, -.0388), (.0036, .0060, .0036), .003, True); g.meche([(q*.0205, -.099, -.027), (q*.0330, -.090, -.042), (q*.0430, -.076, -.066)], [.0020, .0030, .0012], .006, 6, True)
        g.ell((0, -.074, -.066), (.038, .021, .026), .020)
        zm = lambda x: -.0665+.0165*(abs(x)/.033)**2; ym = lambda x: -.0965+10.*x*x   # le grand sourire
        g.ell((0, -.066, -.066), (.030, .026, .0125), .004, True); g.meche([(x, ym(x)-.004, zm(x)) for x in np.linspace(-.032, .032, 9)], [.0010, .0052, .0068, .0052, .0010], .004, 6, True); g.meche([(x, ym(x)+.008, zm(x)) for x in np.linspace(-.029, .029, 7)], [.002, .0062, .0074, .0062, .002], .003, 5, True)
        for q in S2: g.ell((q*.0365, ym(.033)+.003, zm(.033)+.001), (.0022, .004, .0034), .006, True)
        for q in S2: g.ell((q*.082, .010, -.008), (.0085, .0190, .0270), .008); g.ell((q*.0885, .004, -.004), (.0050, .0120, .0180), .004, True); g.ell((q*.083, .000, -.032), (.0055, .0085, .0090), .005)
        # les poids : la mâchoire et la lèvre du bas s'ouvrent
        def wm(V): p = tl(V); x = np.abs(p[:, 0]); return IO['machoire'], sm((-.0665+.0165*(np.minimum(x, .033)/.033)**2-p[:, 2])/.007+.35)*sm((-p[:, 1]-.012)/.045)*(1-sm((x-.040)/.028))
        def ts(V):   # la peau peinte : les joues, le nez et les oreilles plus chauds, le creux des yeux et la barbe plus sombres
            p = tl(V); T = np.ones((len(p), 3)); gs = lambda c, r: np.exp(-(((p-c)/r)**2).sum(1))[:, None]; ch = gs((.046, -.075, -.034), .022)+gs((-.046, -.075, -.034), .022)+.8*gs((0, -.12, -.028), .014)+.6*gs((.087, 0, -.02), .02)+.6*gs((-.087, 0, -.02), .02); T = T*(1+ch*(A_([1.22, .80, .74])-1)); b = np.exp(-((p[:, 2]+.098)/.030)**2)*sm((-p[:, 1]-.01)/.05); T *= (1-.30*b)[:, None]*A_([1, 1, 1.03]); f = sm((p[:, 2]-.02)/.05)[:, None]; T *= 1+.10*f; T *= (1+.05*np.sin(p[:, 0]*310)*np.sin(p[:, 1]*270+1)*np.sin(p[:, 2]*290))[:, None]; return T
        with os_('tete', wm, ts): peau(g, 'peau', F_(26000, 6500), 2)
        with os_('tete'): nappe([[(x, -.052-.030*(1-(x/.034)**2)*v, -.066+.026*(v-.5)) for x in np.linspace(-.034, .034, 9)] for v in (0, .5, 1)], 'bouche', double=True)
        # les lèvres, les dents (une en or), la langue
        with os_('tete'):
            lisr([(x, ym(x)-.0030-.0016*math.exp(-(x/.012)**2)*(1 if abs(x) > .003 else .4), zm(x)+.0082*(1-(abs(x)/.0355)**2)+.0012) for x in np.linspace(-.0335, .0335, 13)], [.0008, .0026, .0033, .0026, .0008], 'levre', 8, 4)
            for k in range(-5, 6):
                a = k*.196; x = .0262*sin(a); y = -.060-.0275*cos(a); w = .0029 if abs(k) > 1 else .0034; boule(x, y, zm(x)+.0030-(.001 if abs(k) == 2 else 0), .0068, 'dentor' if k == 3 else 'dent', (w/.0068, .42, .95), F_(10, 7), F_(8, 5), .62)
            lisr([(.0278*sin(a), -.060-.0262*cos(a), zm(.0278*sin(a))+.0085) for a in np.linspace(-1.1, 1.1, 9)], .0030, 'gencive', 6, 3)
        with os_('machoire'):
            for k in range(-4, 5): a = k*.20; x = .0245*sin(a); boule(x, -.058-.0255*cos(a), zm(x)-.0082, .0052, 'dent', (.52, .45, .8), F_(9, 6), F_(7, 5), .65)
            boule(0, -.066, -.0775, .0165, 'levre', (1.05, 1.15, .42), F_(14, 9), F_(8, 5))
        with os_('tete', wm): lisr([(x, ym(x)-.0036, zm(x)-.0100*(1-(abs(x)/.0355)**2)-.0010) for x in np.linspace(-.0330, .0330, 13)], [.0007, .0031, .0043, .0031, .0007], 'levre', 8, 4)
        for q in S2: c = (q*.0345, -.0735, .0080); oeil(q, c, .0195); paupieres(q, c, .0195, .30, 'peau')
        # le loup de velours vert, taillé sur le visage même ; son galon d'or, ses arabesques
        a_ = lambda x: np.abs(x)/.086; zt = lambda x: .0445+.0130*np.sin(np.clip(a_(x), 0, 1)*pi)**1.2+.010*np.clip(a_(x)-.55, 0, 1)-.006*np.exp(-(x/.010)**2); zb = lambda x: -.0045-.0215*np.sin(np.clip((a_(x)-.08)/.92, 0, 1)*pi)**.8+.020*np.clip(a_(x)-.6, 0, 1)
        h = Glaise(g.mn, g.mn+(g.n-1)*g.pas, g.pas); X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); ho = np.full(g.D.shape, 9., 'f4')
        for q in S2: u = (X-q*.0366)*cos(q*.20)+(Z-.0078)*sin(q*.20); w = -(X-q*.0366)*sin(q*.20)+(Z-.0078)*cos(q*.20); ho = np.minimum(ho, (np.sqrt((u/.0198)**2+(w/(.0112+.0016*(w > 0)+q*.0*u))**2)-1)*.0112)
        H = np.maximum(np.maximum(g.D-.0052, -(g.D+.0030)), np.maximum(np.maximum(Z-zt(X), zb(X)-Z), Y-.028)); h.D = np.maximum(H, -ho).astype('f4')
        with os_('tete'):
            peau(h, 'masque', F_(9000, 2600), 1); xs = np.linspace(-.080, .080, F_(33, 19)); [tresse([surf(g, x, f(x), .0052) for x in xs], .0017, 'or') for f in (zt, zb)]
            for q in S2:
                E = [(q*.0366+.0208*cos(t)*cos(q*.20)-.0126*sin(t)*sin(q*.20), .0078+.0208*cos(t)*sin(q*.20)+.0126*sin(t)*cos(q*.20)) for t in np.linspace(0, 2*pi, F_(29, 17))]; galon(g, E, .0011, 'or', .0056, 5, 2)
                for (x0, z0, r0, s, t1) in ((.013, .036, .0060, 1, 4.6), (.060, .040, .0055, -1, 4.6), (.067, -.004, .0048, 1, 4.4)): galon(g, [(q*(x0+r0*(1-t/t1*.80)*cos(s*t)), z0+r0*(1-t/t1*.80)*sin(s*t)) for t in np.linspace(0, t1, 9)], [.0011, .0009, .0005], 'or', .0056, 5, 3)
                x, y, z = surf(g, q*.0655, .0225, .006); boule(x, y, z, .0040, 'rubis', (1, .6, 1), 10, 7)
            x, y, z = surf(g, 0, .029, .0065); boule(x, y, z, .0052, 'rubis', (.8, .6, 1.25), 12, 8); tube([(x+.0050*cos(t), y+.001, z+.0074*sin(t)) for t in np.linspace(0, 2*pi, 20)], .0012, 'or', 5)
        # la moustache relevée, la barbiche en pointe : des mèches
        with os_('tete'):
            for q in S2:
                for k in range(F_(16, 8)):
                    t = k/F_(15, 7); K = [(.0025+.0030*t, -.0455-.0050*t), (.0130+.0050*t, -.0478-.0052*t), (.0265+.0040*t, -.0490-.0036*t), (.0385+.0010*t, -.0452-.0006*t)]; P = [surf(g, q*x, z, .0010+.0016*sin(pi*t)) for x, z in K]; e = P[-1]; b = .4+.6*t; lisr(P+[e+A_((q*.0075, .006, .0085*b)), e+A_((q*.0060, .009, .0170*b)), e+A_((-q*.0010, .009, .0190*b))], [.0006, .0015, .0016, .0013, .0008, .0005, .0002], ('cheveu', 'cheveu2')[k % 4 == 1], 5, F_(5, 3))
        with os_('machoire'):
            for k in range(F_(64, 26)):   # des mèches nées sur tout le menton, qui se rejoignent en une pointe recourbée
                x = (R_.random()-.5)*.030; z = -.1010-.0190*R_.random()-abs(x)*.25; p = surf(g, x, z, -.0010); u = R_.random(); lisr([p, p+A_((x*.18, -.0045, -.0080)), A_((x*.55, -.0920-.006*u, -.1360)), A_((x*.30+.0015, -.0930-.007*u, -.1500)), A_((x*.10+.0050, -.1010-.004*u, -.1610-.004*u))], [.0009, .0019, .0019, .0014, .0002], ('cheveu', 'cheveu2')[k % 5 == 1], 5, F_(5, 3))
            for k in range(F_(9, 5)): x = (k-F_(4, 2))*.0015; p = surf(g, x, -.0862, .0002); lisr([p, surf(g, x*1.1, -.0905, .0016), surf(g, x*.7, -.0955, .0010)], [.0005, .0011, .0002], 'cheveu', 5, 3)
        # les cheveux : de longues boucles jusqu'aux épaules
        with os_('tete', lambda V: (IO['buste'], .55*sm((1.50-V[:, 2])/.14))):
            c = Glaise((-.155, -.090, -.235), (.155, .165, .085), .0030 if not LEG else .0044); c.ell((0, .034, .020), (.084, .092, .078), .01)
            for k in range(44):
                a = -.62+(pi+1.24)*(k*17 % 44)/43; av = sin(a) < -.12; x0, y0 = .079*cos(a), .034+.080*sin(a); L_ = (.13 if av else .185)+.040*sin(k*2.3); ph = k*1.9; r0 = .0088+.0030*abs(sin(k*3.1)); P = []
                for j in range(13): t = j/12; w = .0125*t**.45*(1+.5*t); an = t*(13+3*sin(k))+ph; R = 1+(.16+.22*(k % 3))*t+.08*sin(k*1.3); P.append((x0*R+w*cos(an), y0*(1+.14*t)+(.020*t if not av else .004)+w*sin(an), .030-L_*t))
                c.meche(P, [r0, r0*1.25, r0*1.1, r0*.8, .0016], .0032, 4)
            peau(c, 'cheveu', F_(17000, 4200), 1)
        with os_('tete'):   # l'anneau d'or à l'oreille
            for q in S2: tube([(q*.0905+.0*t, -.004+.0150*sin(t), -.0530+.0160*cos(t)) for t in np.linspace(0, 2*pi, F_(26, 14))], .0024, 'or', 7); boule(q*.0905, -.004, -.0700, .0042, 'or2', nu=8, nv=6)
        # le chapeau : le grand bord relevé d'un côté, la calotte molle à fronces, le galon, l'agrafe, les plumes
        with G.at(0, .014, .069, ry=-.13, rx=-.03):
            def bord(a, v): r = .088+.150*v+.018*v*sin(a*2+.6)+.010*v*sin(a*5+1); rel = max(0, cos(a-.35))**2.2; x, y = r*cos(a)*(1-.36*rel*v), r*sin(a)*(1-.10*v*(sin(a) < 0)); return A_((x, y, .012+.150*rel*v**1.35-.030*v*v*(1-rel)+.012*v*sin(a*3+2)))
            n, nv = F_(96, 44), F_(12, 6); B = [[bord(a, v) for a in np.linspace(0, 2*pi, n+1)] for v in np.linspace(0, 1, nv+1)]; e = A_((0, 0, .0045))
            with os_('tete'):
                nappe([[p+e for p in r] for r in B], 'bord', vers=(0, 0, 1)); nappe([[p-e*.3 for p in r] for r in B], 'bord2', vers=(0, 0, -1)); tresse([p+e*.4 for p in B[-1][::F_(3, 2)]]+[B[-1][-1]+e*.4], .0040, 'or')
                k = Glaise((-.135, -.135, -.010), (.145, .135, .150), .0030 if not LEG else .0045); k.ell((0, 0, .015), (.094, .094, .060), .01); k.ell((-.014, .010, .050), (.112, .106, .040), .02); k.ell((-.060, .014, .042), (.062, .074, .040), .02)
                for j in range(20): a = j*2*pi/20; k.meche([(.093*cos(a), .093*sin(a), .010), (.108*cos(a+.05)-.012, .104*sin(a+.05)+.01, .048), (.088*cos(a+.16)-.016, .083*sin(a+.16)+.01, .080), (.030*cos(a+.4)-.016, .030*sin(a+.4)+.01, .089)], [.003, .0065, .0055, .002], .009, 5)
                peau(k, 'bord', F_(9000, 2600), 1); [tresse([((.0985+.012*(z-.012)/.012)*cos(a), (.0985+.012*(z-.012)/.012)*sin(a), z+.002*sin(a*3)) for a in np.linspace(0, 2*pi, F_(40, 24))], .0045, m) for z, m in ((.012, 'or'), (.024, 'or2'))]; nappe([[((.099+.008*(z > .02))*cos(a), (.099+.008*(z > .02))*sin(a), z) for a in np.linspace(0, 2*pi, F_(48, 24))] for z in (.010, .026)], 'vert')
                b = bord(.02, .52)+A_((.002, -.010, .010)); x, y, z = b[0]*.80, -.062, .040; lathe_y((x, y-.034, z), .0190, 'or'); boule(x, y-.0400, z, .0085, 'rubis', (1, .55, 1), 14, 9); [boule(x+.0145*cos(t), y-.0370, z+.0145*sin(t), .0026, 'dent', nu=8, nv=6) for t in np.arange(8)*pi/4]
            def plume(P, larg, ms, n, s0=1):   # la hampe, puis les barbes une à une, qui retombent
                C = courbe(P, 10); N = len(C); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; tube(C, np.linspace(.0022, .0006, N), 'fil', 5)
                for i in range(n):
                    t = (i+.5)/n; j = min(N-2, int(t*(N-1))); p, d = C[j], T[j]; u = np.cross(d, [0, -1, .25]); u /= np.linalg.norm(u); w = np.cross(u, d); l = larg*(sin(pi*min(1, t*.86+.10))**.55)
                    for q in S2: h_ = 1+.18*sin(i*2.1+q); e1 = p+d*l*.45+u*q*l*.62*h_; e2 = p+d*l*.80+u*q*l*h_+w*l*.10+A_((0, 0, -l*.32)); e3 = p+d*l*.92+u*q*l*1.08*h_+w*l*.22+A_((0, 0, -l*.72)); W = d*larg*F_(.105, .26); K = [p, e1, e2, e3]; C2 = courbe(K, F_(4, 3)); f = np.linspace(1, .15, len(C2))[:, None]; nappe([C2-W*f*.5, C2+W*f*.5], ms[(i+(q > 0)) % len(ms)], double=True)
            with os_('tete', lambda V, c=pt((.075, -.070, .045)): (IO['plume'], sm((np.linalg.norm(V-c, axis=1)-.02)/.14))):
                plume([(.078, -.074, .040), (.092, -.040, .115), (.050, .040, .180), (-.050, .120, .190), (-.150, .170, .130)], .052, ('plume0', 'plume1', 'plume0'), F_(92, 26)); plume([(.082, -.070, .040), (.120, -.030, .100), (.125, .050, .140), (.070, .140, .135)], .036, ('plume2', 'plume2', 'plume0'), F_(64, 18))
    # ——————————————————————————————————— le buste : le pourpoint matelassé mi-parti, le lacet, la collerette à grelots, la fraise, la ceinture, la cape rapiécée
    G.objet('buste'); mi = lambda s=1: (lambda C: (C[:, 0]*s > 0).astype(int))
    b = Glaise((-.245, -.180, .800), (.245, .170, 1.460), .0040 if not LEG else .0062); b.ell((0, .004, 1.225), (.166, .108, .170), .01); b.ell((0, -.010, 1.035), (.140, .104, .165), .06); b.cone((-.138, .008, 1.345), (.138, .008, 1.345), .050, .050, .05); b.ell((0, 0, .90), (.150, .112, .10), .05); b.cone((0, .008, 1.36), (0, .004, 1.44), .060, .052, .03)
    X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); U = np.arctan2(X, -Y)*.135; dl = np.minimum(np.abs((U+Z)/.052-np.round((U+Z)/.052)), np.abs((U-Z)/.052-np.round((U-Z)/.052)))*.052*.707; b.D = (b.D+.0062*np.exp(-(dl/.0060)**2)-.0020).astype('f4')
    def wb(V): return IO['bassin'], sm((1.02-V[:, 2])/.16)
    with os_('buste', wb):
        peau(b, ('vert', 'bord'), F_(17000, 4600), 1, mi())
        for i in range(-9, 10):   # un clou d'or à chaque croisement du matelassage
            for j in range(18, 27):
                if (i+j) % 2: continue
                u, z = i*.026, j*.052; z = z+(.026 if i % 2 else 0)
                a = u/.135
                if abs(a) < 1.15 and abs(i) > 1 and .97 < z < 1.33:
                    x = sin(a)*.150; p = surf(b, x, z, .002)
                    if p[1] < -.01: boule(*p, .0040, 'or', (1, .7, 1), 8, 6)
        zs = np.linspace(.965, 1.400, 15); [tresse([surf(b, q*.021, z, .004) for z in zs], .0034, 'or') for q in S2]; nappe([[surf(b, x, z, .0030) for x in np.linspace(-.021, .021, 5)] for z in np.linspace(.955, 1.405, 22)], 'ecru', vers=(0, -1, 0))
        for k in range(9): z = 1.375-k*.047; [lisr([surf(b, q*.019, z, .006), surf(b, 0, z-.016, .011), surf(b, -q*.019, z-.034, .006)], .0024, 'or2', 5, 4) for q in S2]; [boule(*surf(b, q*.021, z, .006), .0046, 'or', nu=8, nv=6) for q in S2]
    with os_('buste', wb):   # les basques, la ceinture, la bourse, les clés
        for k in range(10):
            a0, a1 = k*pi/5+.05, (k+1)*pi/5-.05; f = lambda a, v: ((.150+.040*v+.006*sin(v*3))*sin(a), -(.115+.040*v)*cos(a), .965-.125*v+.020*v*(abs((a-(a0+a1)/2)/(a1-a0)*2)**2)); Q = [[f(a, v) for a in np.linspace(a0, a1, F_(9, 5))] for v in np.linspace(0, 1, F_(6, 4))]; nappe(Q, ('bord', 'vert')[k % 2], double=True, vers='dehors'); lisr([Q[i][0] for i in range(len(Q))]+Q[-1]+[Q[i][-1] for i in range(len(Q)-1, -1, -1)], .0030, 'or', 5, 1)
        nappe([[((.152+.004)*sin(a), -(.117+.004)*cos(a), z) for a in np.linspace(0, 2*pi, F_(48, 24))] for z in (.945, .952, .978, .985)], 'cuir', double=True); [boule(.158*sin(a), -.123*cos(a), .965, .0045, 'or', nu=8, nv=5) for a in np.arange(24)*pi/12]
        tube([(.027*np.sign(cos(t))*abs(cos(t))**.5, -.126, .965+.024*np.sign(sin(t))*abs(sin(t))**.5) for t in np.linspace(0, 2*pi, 33)], .0048, 'or', 7); lisr([(0, -.128, .985), (0, -.130, .965), (0, -.128, .945)], .0032, 'or2', 6, 3)
        s = Glaise((-.175, -.190, .790), (-.060, -.085, .960), .0035); s.ell((-.112, -.132, .860), (.036, .026, .042), .01); s.cone((-.112, -.130, .890), (-.112, -.128, .925), .020, .026, .01); [s.meche([(-.112+.020*cos(t), -.130+.014*sin(t), .915), (-.112+.018*cos(t), -.131+.013*sin(t), .893), (-.112+.036*cos(t), -.132+.026*sin(t), .862)], [.004, .005, .002], .005) for t in np.arange(9)*2*pi/9]; peau(s, 'cuir', F_(1600, 600)); tresse([(-.112+.022*cos(t), -.130+.017*sin(t), .897) for t in np.linspace(0, 2*pi, 14)], .0028, 'or')
        tube([(.118+.020*cos(t), -.118, .915+.020*sin(t)) for t in np.linspace(0, 2*pi, 20)], .0022, 'or2', 5)
        for k, m in enumerate(('or', 'or2', 'or')): x = .108+k*.010; lisr([(x, -.121-k*.002, .897), (x+(k-1)*.010, -.128, .835)], .0024, m, 5, 2); tube([(x-(1-k)*.002+.007*cos(t), -.121-k*.002, .902+.007*sin(t)) for t in np.linspace(0, 2*pi, 12)], .0018, m, 5); [bx(x+(k-1)*.010, x+(k-1)*.010+.011, -.1295, -.1265, z, z+.005, m, .0008) for z in (.838, .848)]
    with os_('buste'):
        def cou(a, v): e = 1-abs((a*12/(2*pi)) % 1-.5)*2; r = .070+(.080+.052*e)*v; return A_((r*1.12*sin(a), .006-r*.86*cos(a), 1.432-.052*v-.062*v*v-.010*e*v))
        for k in range(12):
            As = np.linspace(k*2*pi/12, (k+1)*2*pi/12, F_(9, 7)); Q = [[cou(a, v)+A_((0, 0, .004)) for a in As] for v in np.linspace(0, 1, F_(8, 5))]; nappe(Q, ('bord', 'vert', 'ocre')[k % 3], double=True, vers=(0, 0, 1)); lisr(Q[-1], .0026, 'or', 5, 1); p = cou((k+.5)*2*pi/12, 1.0); grelot((p[0], p[1], p[2]-.008), .0125)
        n = F_(180, 78)   # la fraise godronnée
        for z0, r1 in ((1.458, .108), (1.444, .122)): nappe([[((.056+(r1-.056)*t)*sin(a)*1.04, .000-(.056+(r1-.056)*t)*cos(a), z0+.0115*t*sin(a*22)-.004*t) for a in np.linspace(0, 2*pi, n+1)] for t in (0, .35, .7, 1)], 'ecru', double=True, vers=(0, 0, 1)); tube([(r1*sin(a)*1.04, -r1*cos(a), z0+.0115*sin(a*22)-.004) for a in np.linspace(0, 2*pi, n+1)], .0015, 'or', 4)
        g2 = Glaise((-.075, -.075, 1.400), (.075, .080, 1.520), .005); g2.cone((0, .010, 1.40), (0, .002, 1.52), .050, .047, .01)
    with os_('buste', lambda V: (IO['tete'], sm((V[:, 2]-1.43)/.06))): peau(g2, 'peau', 700, 1)
    def cape(a, v, e=0.): r = 1+.75*v; pl_ = (.010+.026*v)*sin(a*8+.6)*sm(v*3); return A_(((.150*r+pl_+e)*sin(a)*1.02, .035+(.105*r+pl_+e+.04*v)*cos(a), 1.402-.045*(1-cos(a))*(1-v)-.72*v+.016*v*sin(a*4)))
    AS = np.linspace(-1.75, 1.75, F_(73, 37)); VS = np.linspace(0, 1, F_(20, 10))
    with os_('buste', lambda V: (IO['cape'], sm((1.34-V[:, 2])/.55))):
        nappe([[cape(a, v, .004) for a in AS] for v in VS], 'nuit', vers=(0, 1, 0)); nappe([[cape(a, v, -.002) for a in AS] for v in VS], 'nuit2', vers=(0, -1, 0)); tresse([cape(a, 1, .001) for a in AS[::F_(2, 1)]], .0042, 'or'); [lisr([cape(q*1.75, v, .001) for v in VS[::2]], .0040, 'or', 5, 2) for q in S2]
        for k, (a, v, da, dv, m) in enumerate(((-1.15, .30, .24, .10, 'pc0'), (-.55, .55, .22, .11, 'pc1'), (.10, .28, .20, .09, 'pc2'), (.62, .62, .24, .10, 'pc3'), (1.22, .36, .22, .11, 'pc4'), (-1.25, .74, .22, .09, 'pc2'), (.05, .80, .24, .09, 'pc0'), (1.18, .80, .20, .09, 'pc1'), (-.30, .13, .18, .06, 'pc4'), (.70, .16, .18, .06, 'pc1'))):
            c1, s1 = cos(k*.7)*.12, 1; f = lambda u, w, e: cape(a+da*(u+c1*w)*.5*(1.4-.5*v), v+dv*(w-c1*u)*.5, e); nappe([[f(u, w, .0075) for u in np.linspace(-1, 1, F_(10, 6))] for w in np.linspace(-1, 1, F_(8, 5))], m, double=True, vers=(0, 1, 0))
            if not LEG: [lisr([f(u, s*.80, .009), f(u, s*1.0, .012), f(u, s*1.18, .006)], .0013, 'fil', 4, 2) for s in S2 for u in np.linspace(-.85, .85, 7)]; [lisr([f(s*.82, w, .009), f(s*1.0, w, .012), f(s*1.16, w, .006)], .0013, 'fil', 4, 2) for s in S2 for w in np.linspace(-.8, .8, 5)]
        [boule(*(cape(q*1.55, .02, .012)), .0150, 'or', (1, .7, 1), 14, 9) for q in S2]
    # ——————————————————————————————————— les bras : la manche à crevés, l'avant-bras lacé, la manchette
    for q in S2:
        b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_); sx = q*.176; m0, m1 = (('bord', 'vert'), ('vert', 'bord'))[b_]
        def wc(V, b_=b_): return IO['avant%d' % b_], sm((1.075-V[:, 2])/.062)
        with os_('bras%d' % b_):
            np_ = 9; ry_ = lambda v: .006+.071*sin(pi*(v*.80+.035))**.62
            for k in range(np_):
                a0 = k*2*pi/np_
                for w0, w1, m, bo in ((0, .62, m0, .006), (.62, 1, 'ocre', -.004)): nappe([[(sx+q*.006+(ry_(v)+bo*sin(pi*(t-w0)/(w1-w0))*sin(pi*v))*cos(a0+t*2*pi/np_), (ry_(v)+bo*sin(pi*(t-w0)/(w1-w0))*sin(pi*v))*sin(a0+t*2*pi/np_), 1.385-.215*v) for t in np.linspace(w0, w1, F_(6, 3))] for v in np.linspace(0, 1, F_(16, 9))], m, vers='dehors')
                for t in (0, .62): lisr([(sx+q*.006+(ry_(v)+.001)*cos(a0+t*2*pi/np_), (ry_(v)+.001)*sin(a0+t*2*pi/np_), 1.385-.215*v) for v in np.linspace(0, 1, F_(9, 6))], .0017, 'or', 4, 2)
            [tresse([(sx+q*.005+r*cos(a), r*sin(a), z) for a in np.linspace(0, 2*pi, F_(22, 14))], .0036, 'or') for z, r in ((1.170, .052),)]; boule(sx+q*.004, 0, 1.381, .024, m0, (1, 1, .40), 18, 9)
        a = Glaise((sx-.075, -.075, .770), (sx+.075, .075, 1.200), .0034 if not LEG else .005); a.cone((sx, 0, 1.19), (sx, .004, 1.045), .046, .042, .01); a.cone((sx, .004, 1.045), (sx, 0, .800), .044, .0325, .03); Z = a.ax[2][None, None]; TH = np.arctan2(a.ax[1][None, :, None], a.ax[0][:, None, None]-sx); a.D = (a.D+.0032*np.sin(Z*150+2.2*np.sin(TH*2+Z*20))*np.exp(-((Z-1.045)/.060)**2)+.0016*np.sin(Z*95+np.sin(TH+1)*2.)).astype('f4')
        with os_('bras%d' % b_, wc):
            peau(a, m1, F_(5200, 1500), 1); [tresse([surf(a, sx+s*.011, z, .002) for z in np.linspace(.835, 1.13, 9)], .0020, 'or') for s in S2]; [lisr([surf(a, sx-s*.010, z, .003), surf(a, sx, z-.011, .006), surf(a, sx+s*.010, z-.022, .003)], .0015, 'fil', 4, 3) for z in np.arange(.860, 1.02, .024) for s in S2]
        with os_('avant%d' % b_):
            n = F_(96, 44); nappe([[(sx+r*cos(a_2), r*sin(a_2), z+.006*(r > .036)*sin(a_2*13)) for a_2 in np.linspace(0, 2*pi, n+1)] for r, z in ((.033, .815), (.046, .800), (.060, .778))], 'ecru', double=True, vers='dehors'); tube([(sx+.060*cos(t), .060*sin(t), .778+.006*sin(t*13)) for t in np.linspace(0, 2*pi, n+1)], .0014, 'or', 4); tresse([(sx+.0375*cos(t), .0375*sin(t), .822) for t in np.linspace(0, 2*pi, F_(20, 12))], .0038, 'or')
        # la main : ouverte, les doigts un peu pliés ; une bague
        G.objet('main%d' % b_)
        h = Glaise((sx-.065, -.075, .560), (sx+.065, .065, .820), .0024 if not LEG else .0036); h.cone((sx, 0, .815), (sx, -.002, .775), .0205, .0215, .01); h.ell((sx+q*.002, -.004, .738), (.0165, .0385, .0440), .016); h.ell((sx-q*.010, -.026, .752), (.0135, .0165, .0270), .012)
        for k, (y, l, r) in enumerate(((-.0290, .078, .0092), (-.0105, .088, .0095), (.0085, .082, .0092), (.0260, .064, .0080))): p = [A_((sx+q*.002, y*.95, .712)), A_((sx+q*.003-q*.002, y*1.12, .712-l*.42)), A_((sx-q*.007, y*1.16, .712-l*.75)), A_((sx-q*.018, y*1.12, .712-l*.99))]; [h.cone(p[i], p[i+1], r*(1-.09*i), r*(.93-.09*i), .0045) for i in range(3)]; [h.ell(p[i], (r*1.08,)*3, .004) for i in (1, 2)]
        for i, (p0, p1, r0, r1) in enumerate((((sx-q*.006, -.034, .752), (sx-q*.014, -.052, .718), .0125, .0100), ((sx-q*.014, -.052, .718), (sx-q*.018, -.057, .688), .0100, .0078))): h.cone(p0, p1, r0, r1, .008)
        with os_('avant%d' % b_, None, lambda V: 1-.10*sm((.66-V[:, 2])/.03)[:, None]*A_([-.6, .8, 1.])):
            peau(h, 'peau', F_(6000, 1500), 1)
            if q < 0: tube([(sx+q*.002+.0108*cos(t), .0088+.0108*sin(t), .690) for t in np.linspace(0, 2*pi, 18)], .0024, 'or', 6); boule(sx+q*.0145, .0088, .690, .0052, 'rubis', nu=10, nv=7)
    # ——————————————————————————————————— les jambes : les grègues à crevés, les chausses mi-parties, les bottes à revers
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; lx = q*.092; m0, m1 = (('bord', 'vert'), ('vert', 'bord'))[b_]
        with os_('cuisse%d' % b_, lambda V: (IO['bassin'], sm((V[:, 2]-.80)/.10))):
            np_ = 10; ry_ = lambda v: .050+.066*sin(pi*(v*.80+.14))**.8
            for k in range(np_):
                a0 = k*2*pi/np_
                for w0, w1, m, bo in ((0, .62, m1, .007), (.62, 1, 'ocre', -.004)): nappe([[(lx+(ry_(v)+bo*sin(pi*(t-w0)/(w1-w0))*sin(pi*v))*cos(a0+t*2*pi/np_), 1.06*(ry_(v)+bo*sin(pi*(t-w0)/(w1-w0))*sin(pi*v))*sin(a0+t*2*pi/np_), .925-.265*v) for t in np.linspace(w0, w1, F_(6, 3))] for v in np.linspace(0, 1, F_(16, 9))], m, vers='dehors')
                lisr([(lx+(ry_(v)+.001)*cos(a0), 1.06*(ry_(v)+.001)*sin(a0), .925-.265*v) for v in np.linspace(0, 1, F_(9, 6))], .0018, 'or', 4, 2)
            tresse([(lx+.078*cos(a), .080*sin(a), .662) for a in np.linspace(0, 2*pi, F_(24, 14))], .0042, 'or')
        j = Glaise((lx-.095, -.200, .000), (lx+.095, .110, .720), .0044 if not LEG else .0066); j.cone((lx, 0, .71), (lx, -.006, .455), .072, .050, .01); j.ell((lx, -.020, .440), (.042, .040, .050), .03); j.cone((lx, -.004, .43), (lx, .012, .30), .046, .047, .03); j.cone((lx, .012, .30), (lx, .010, .110), .046, .034, .03)
        def wj(V, b_=b_): return IO['tibia%d' % b_], sm((.480-V[:, 2])/.085)
        with os_('cuisse%d' % b_, wj): peau(j, m0, F_(5200, 1500), 1)
        f = Glaise((lx-.085, -.270, -.005), (lx+.085, .110, .400), .0040 if not LEG else .006); f.cone((lx, .012, .345), (lx, .012, .120), .058, .044, .01); f.ell((lx, .030, .055), (.040, .050, .050), .03); f.cone((lx, .010, .075), (lx+q*.012, -.110, .045), .042, .036, .04); f.ell((lx+q*.012, -.110, .040), (.042, .065, .032), .03); f.meche([(lx+q*.012, -.150, .035), (lx+q*.012, -.215, .042), (lx+q*.010, -.245, .080)], [.026, .014, .005], .02)
        ZZ = f.ax[2][None, None]; f.D = np.maximum(f.D+(.0028*np.sin(ZZ*110+1.5*np.sin(f.ax[1][None, :, None]*40))*np.exp(-((ZZ-.12)/.05)**2)), .004-ZZ).astype('f4')
        with os_('tibia%d' % b_):
            peau(f, 'cuir', F_(4200, 1300), 1); n = F_(64, 32); z_ = lambda a: .300-.030*(1-abs((a*8/(2*pi)) % 1-.5)*2)
            nappe([[(lx+r*cos(a), .012+r*sin(a), (.352, .356, .350, z_(a))[i]) for a in np.linspace(0, 2*pi, n+1)] for i, r in enumerate((.058, .064, .070, .082))], 'cuir2', double=True, vers='dehors'); lisr([(lx+.082*cos(a), .012+.082*sin(a), z_(a)) for a in np.linspace(0, 2*pi, n+1)], .0022, 'or', 4, 1)
            bx(lx-.040, lx+.040, .005, .078, -.002, .022, 'cuir2', .006); tresse([(lx+.049*cos(a), .013+.050*sin(a), .125+.010*sin(a)) for a in np.linspace(0, 2*pi, F_(20, 12))], .0038, 'cuir2'); grelot((lx+q*.010, -.250, .094), .0125)
    return dict(os=dict(bassin=(0, 0, .86), buste=(0, 0, .97), tete=(0, .006, 1.475), machoire=tuple(TT+TM@A_((0, -.004, -.034))), bras0=(-.176, 0, 1.350), avant0=(-.176, .002, 1.045), bras1=(.176, 0, 1.350), avant1=(.176, .002, 1.045), cuisse0=(-.092, 0, .86), tibia0=(-.092, 0, .445), cuisse1=(.092, 0, .86), tibia1=(.092, 0, .445),
        oeil0=tuple(TT+TM@A_((-.0345, -.0735, .008))), oeil1=tuple(TT+TM@A_((.0345, -.0735, .008))), paup0=tuple(TT+TM@A_((-.0345, -.0735, .008))), paup1=tuple(TT+TM@A_((.0345, -.0735, .008))), plume=(.085, -.075, 1.70), cape=(0, .12, 1.34)), taille=1.72, main=(0, 0, .74))
def lathe_y(c, r, m):   # une rondelle ouvragée, tournée vers l'avant
    n = F_(28, 16); nappe([[(c[0]+q*cos(a), c[1]-d, c[2]+q*sin(a)) for a in np.linspace(0, 2*pi, n+1)] for q, d in ((r, 0), (r*1.0, .004), (r*.9, .0062), (r*.72, .0045), (.0005, .005))], m, vers=(0, -1, 0))
def fabriquer(faire):
    global t0
    info = faire(); noms = [n for n in G.objs if G.objs[n]]; D0 = {}
    for n in noms:
        D = dict(zip('VNUMT', _maillage(n))); L = G.objs[n]; k = 0; U = np.zeros((len(D['V']), 2)); L_ = np.ones((len(D['V']), 3))
        for i in range(len(L)):
            G.objs['_t'] = [L[i]]; c = len(_maillage('_t')[0]); b, f, te = TAG[(n, i)]; v = D['V'][k:k+c]; r_ = f(v) if f else (IO[b], np.zeros(c)); o1, o2, w = r_ if len(r_) == 3 else (IO[b], *r_); U[k:k+c, 0] = o1+32*o2; U[k:k+c, 1] = np.clip(w, 0, 1); L_[k:k+c] = te(v) if te else 1; k += c
        G.objs.pop('_t'); h = np.asarray(D['U'], float); q = np.maximum(h[:, 0]-1, 0); D['H'] = np.where(h[:, :1] >= 1, np.stack([255*(np.round(q) % 4), 255*np.clip(h[:, 1], 0, 1), np.round(q)//4], 1), 0).round().astype('u1'); D['U'] = U; D['L'] = L_; D0[n] = D
    print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+f'/perso-{NOM}.pkl'
    if LEG and os.path.exists(TMP) and not FOU:
        A = pickle.load(open(TMP, 'rb'))
        for n in noms: t = D0[n]['L']; copier(D0[n], A[n]); D0[n]['L'] = t
    else:
        for n in noms:
            scene(); sculpt.poser; import types; U0 = D0[n]; o, D = sculpt.poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); surface((0, -2.5, 3.2), (0, 0, 1.2), 2.5, 2.5, 60, (1, 1, 1)); c = remplir(D, cuire(o, SPP)); J = np.clip(lisse(D, c, r=.008).mean(1, keepdims=True), .16, 1.3); U0['J'] = np.repeat(J, 3, 1); print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        if not LEG: pickle.dump(D0, open(TMP, 'wb'))
    enf = info.pop('enf', None)
    if enf:   # les proportions d'enfant : chaque hauteur est ramenée à la sienne, les os aussi
        zf = lambda z: np.interp(z, [q[0] for q in enf], [q[1] for q in enf])
        for D in D0.values(): D['V'] = np.asarray(D['V'], float).copy(); D['V'][:, 2] = zf(D['V'][:, 2])
        info['os'] = {k: (q[0], q[1], float(zf(q[2]))) for k, q in info['os'].items()}; info['taille'] = float(zf(info['taille'])); info['cheville'] = float(zf(.445)-zf(.060))
    def fondre(L):
        o = 0; T = []
        for n in L: T.append(D0[n]['T']+o); o += len(D0[n]['V'])
        return {**{k: np.concatenate([D0[n][k] for n in L]) for k in ('VNUMLJH' if info.get('fin') else 'VNUMLJ')}, 'T': np.concatenate(T)}
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/{NOM}{'-f' if FOU else '-l' if LEG else ''}.bin"; ecrire(f, {'corps': fondre([n for n in noms if not n.startswith('main')]), 'mains': fondre([n for n in noms if n.startswith('main')])}, dict(perso=dict(info, noms=OS, matiere=[[m['rough'], m['metal'], m.get('et', 0), m.get('gr', 0)] for m in MAT.values()]))); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')
if __name__ == '__main__': fabriquer(globals()[NOM])

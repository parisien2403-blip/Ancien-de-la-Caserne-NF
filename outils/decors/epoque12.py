# Les souvenirs d'avril 1912 : la salle à manger des premières, le grand escalier et son dôme, la promenade, le pont des embarcations et la plage avant au couchant ; modelés sur les mesures exactes de l'épave et éclairés d'avance
#   python epoque12.py <dossier du décor> <échantillons> <dossier des matières> [leger|compte|peau12] [=pièce …] [joindre]     Repère du jeu, comme epave.py (qui prête ses outils et ses pièces, remises à neuf)
#   k (lu par la lumière du jeu) : 0 mat, 1 bois ciré, 2 velours et linge, 3 or et laiton, 4 fer et bronze, 5 laque, peinture et cuir, 6 ce qui éclaire, 7 porcelaine et verre, 8 sol ciré, 9 pont mouillé de soleil
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/epave.py').read().split("# ------------------------------------------------------------------ peser l'ombre")[0]); from contextlib import contextmanager
for n, c, k, t, e in (('bla', '#ece6d8', 5, None, 1), ('blm', '#f1ecdf', 0, None, 1), ('blo', '#d8cfbc', 0, None, 1), ('che', '#a86a34', 1, 'veine', .8), ('chf', '#7a4520', 1, 'veine', .8), ('acj', '#6a2c18', 1, 'veine', .7), ('tkb', '#a87040', 1, 'veine', .6), ('teck', '#ffffff', 9, 'teck', 4.), ('lin', '#ffffff', 8, 'lino12', 2.), ('nr', '#14130f', 5, None, 1), ('fnr', '#1c1a18', 4, None, 1), ('gri', '#6c6a64', 5, None, 1), ('cha2', '#cf9250', 5, None, 1), ('or2', '#c8942e', 3, None, 1), ('lai2', '#d0a24c', 3, None, 1), ('ver5', '#1d4a34', 5, None, 1), ('nap', '#f6f1e6', 2, None, 1), ('por2', '#f8f4ea', 7, None, 1), ('cri', '#e6f0ee', 7, None, 1), ('arg', '#d8d6cc', 3, None, 1), ('lum', '#ffd79a', 6, None, 1), ('lur', '#ff9c78', 6, None, 1), ('lub', '#fff0d0', 6, None, 1), ('luf', '#ffc070', 6, None, 1), ('vit', '#141c20', 7, None, 1), ('ros1', '#c8506a', 2, None, 1), ('ros2', '#f0c8c0', 2, None, 1), ('feu', '#3c5c2c', 2, None, 1), ('bac', '#e8dfca', 2, None, 1), ('pla1', '#7a2a26', 2, None, 1), ('pla2', '#2c4434', 2, None, 1), ('rgv', '#a8402c', 5, None, 1), ('cor2', '#b89868', 0, None, 1), ('coq12', '#12100f', 5, None, 1), ('cui2', '#6e3a20', 5, None, 1), ('brz2', '#8a6028', 4, None, 1), ('cie', '#ffffff', 6, None, 1), ('viol', '#b5602a', 5, None, 1), ('viol2', '#7c3818', 5, None, 1), ('teckc', '#d8b078', 5, None, 1),
    ('w0', '#ffe2a8', 6, None, 1), ('w1', '#ffcf80', 6, None, 1), ('w2', '#8fb4c8', 6, None, 1), ('w3', '#d8704c', 6, None, 1), ('w4', '#fff0cc', 6, None, 1), ('w5', '#9cb878', 6, None, 1), ('d0', '#f4ead4', 6, None, 1), ('d1', '#dcd6c4', 6, None, 1)): m_(n, c, k, t, e)
PE = {}; _a1 = G.add; G.add = lambda V, F, m, uv=None, L=None, ang=42, dehors=False: _a1(V, F, PE.get(m, m), uv, L, ang, dehors)
@contextmanager
def peint(**k): a = dict(PE); PE.update(k); yield; PE.clear(); PE.update(a)
_B0 = B
def B(m, x0, x1, y0, y1, z0, z1, b=.03, L=None):   # les longues pièces : un profil chanfreiné tiré d'un trait, sans mille éclats
    lo, hi = np.minimum((x0, y0, z0), (x1, y1, z1)).astype(float), np.maximum((x0, y0, z0), (x1, y1, z1)).astype(float); d = hi-lo; a = int(d.argmax()); u, v = [(1, 2), (2, 0), (0, 1)][a]
    if d[a] < 1.3 or d[a] < 5*max(d[u], d[v]) and max(d[u], d[v]) > .5*d[a] or d.min() < 1e-3: return _B0(m, x0, x1, y0, y1, z0, z1, b, L)
    n = max(1, int(round(d[a]/max(N_(.75, 1.7), (L or 0)*N_(1, 2))))); w = max(1, int(max(d[u], d[v])/.9)); b = min(b, min(d[u], d[v])*.3); cu = [lo[u]+b, hi[u]-b]; cv = [lo[v]+b, hi[v]-b]
    A = [(cu[0], lo[v]), (cu[1], lo[v]), (hi[u], cv[0]), (hi[u], cv[1]), (cu[1], hi[v]), (cu[0], hi[v]), (lo[u], cv[1]), (lo[u], cv[0])]; Q = [A[0]]
    for p, q in zip(A, A[1:]+A[:1]): k = max(1, int(math.dist(p, q)/.9)); Q += [(p[0]+(q[0]-p[0])*i/k, p[1]+(q[1]-p[1])*i/k) for i in range(1, k+1)]
    def pt(t, q): o = [0, 0, 0]; o[a], o[u], o[v] = t, q[0], q[1]; return tuple(o)
    NA([[pt(t, q) for q in Q] for t in np.linspace(lo[a], hi[a], n+1)], m, vers='dehors', L=9)
    for t in (lo[a], hi[a]): G.add(gj([pt(t, q) for q in A]), [np.arange(8)[None][:, ::1 if (t == hi[a]) else -1]], m, L=9)
SAIN = dict(boi='che', bos='chf', pnt='lin', rou='che', fer='fnr', dor='or2', noi='nr', bro='lai2', lai='lai2', por='por2', v4='d0', vas='nap', fen='fnr', cui='cui2', ver='vit', pei='bla', pec='bla')
class Neuf:   # rien ne manque, rien n'est cassé
    def random(s, n=None): return .9 if n is None else np.full(n, .9)
def plan(x0, x1, z0, z1, y, m, haut=1, pas=.42):
    nx, nz = max(2, int((x1-x0)/N_(pas, pas*2))+1), max(2, int((z1-z0)/N_(pas, pas*2))+1); NA([[(x, y, z) for x in np.linspace(x0, x1, nx)] for z in np.linspace(z0, z1, nz)], m, vers=(0, 0, haut), L=9)
def pano(x, y, z, w, h, ry, m='bla', r=.05, e=.03, rel=None, m2=None):   # un panneau mouluré tourné vers +z (avant rotation) ; x, y, z : le centre
    with AT(x, y, z, ry=ry):
        NA([[(q*(w/2-r-.004), t*(h/2-r-.004), .003) for q in np.linspace(-1, 1, 2+N_(int(w/.35)+1, 1))] for t in np.linspace(-1, 1, 2+N_(int(h/.35)+1, 1))], m2 if m2 and m2 not in ('or2',) else m, vers=(0, -1, 0), L=9)
        for a, b, c, d in ((-w/2, w/2, -h/2, -h/2+r), (-w/2, w/2, h/2-r, h/2), (-w/2, -w/2+r, -h/2+r, h/2-r), (w/2-r, w/2, -h/2+r, h/2-r)): B(m, a, b, c, d, -.005, e, .01, .8)
        if not LEG: [B(m2 or m, a, b, c, d, -.005, e*.55, .006, .8) for a, b, c, d in ((-w/2+r*1.7, w/2-r*1.7, -h/2+r*1.7, -h/2+r*2.3), (-w/2+r*1.7, w/2-r*1.7, h/2-r*2.3, h/2-r*1.7), (-w/2+r*1.7, -w/2+r*2.3, -h/2+r*1.7, h/2-r*1.7), (w/2-r*2.3, w/2-r*1.7, -h/2+r*1.7, h/2-r*1.7))]
        if rel: rel(m2 or m)
def cuirs(w, h, r=.018):   # les cuirs découpés jacobéens : deux volutes, un losange, des cabochons
    def f(m):
        for s in S2:
            for t in S2: volute((s*w*.23, t*h*.16, .02), (s, 0, 0), (0, t, 0), min(w, h)*.20, 1.25, r, m, 1, 18)
        TU([(0, h*.33, .02), (w*.16, 0, .025), (0, -h*.33, .02), (-w*.16, 0, .025), (0, h*.33, .02)], r*.9, m, 5); boule(0, -.025, 0, r*2.2, m, (1, .6, 1), 10, 6); [boule(0, -.02, q*h*.38, r*1.4, m, (1, .6, 1), 8, 5) for q in S2]
    return f
# ================================================================== la salle à manger des premières classes : blanche, jacobéenne, ses fenêtres de plomb éclairées par derrière
COLS = [(x, z) for x in (85, 94.5, 99, 103.5, 107) for z in (-8, -4.4, 4.4, 8) if not (x > 106 and 4 < z < 8)]
OX = [.2, -.3, .1, 0, -.25, .3, -.1, .25, .3, .15, -.3, .1, .25, -.2, .3, -.15, .1, -.3]; OZ = [-.2, .3, -.3, 0, .35, -.1, .2, -.3, .1, .3, -.35, 0, .3, -.2, .1, .4, -.3, .2]
TABL = [(x, z) for i in range(18) for x, z in [(84+(i % 6)*4.2+OX[i], (-6.2, 0, 6.2)[i//6]+OZ[i])] if not (86 < x < 93 and abs(z) < 3.4) and not (x > 107 and z > 4)]
def CHAISES():
    O = []
    for i, (x, z) in enumerate(TABL):
        V = abs(x-96.6) < .01 and abs(z+6.2) < .01; n = 3 if V else 4
        for k in range(n):
            a = pi/2-(k/3*TAU+.4) if V else k/n*TAU+(i*.7) % 1.2; R = 1.05; cx, cz = x+cos(a)*R, z+sin(a)*R
            if cx > 107.5 and 4 < cz < 7.4 or 86.6 < cx < 93.6 and abs(cz) < 3.5 or any(abs(cx-p) < .55 and abs(cz-q) < .55 for p, q in COLS): continue
            O.append((cx, cz, math.atan2(x-cx, z-cz)))
    return O
def sal():
    Y, H = 8.2, 10.78
    for a, b, c, d in ((82, 108, -11, 11), (108, 112, -11, 4.5), (108, 112, 7, 11), (111, 112, 4.5, 7)): plan(a, b, c, d, Y+.004, 'lin')
    for a, b, c, d in ((82, 87, -11, 11), (92, 112, -11, 11), (87, 92, -11, -3.2), (87, 92, 3.2, 11)): plan(a, b, c, d, H-.02, 'blm', -1)
    with peint(che='bla'):
        for s in S2:   # les longs murs : soubassement, pilastres en gaine, frise
            z0 = s*10.98; ry = pi if s > 0 else 0; ZI = lambda e: z0-s*e
            plan_mur(82, 112, Y, H, z0, -s)
            B('bla', 82, 112, Y, Y+.16, z0, ZI(.07), .015, .6); B('bla', 82, 112, Y+.62, Y+.68, z0, ZI(.06), .012, .6); B('bla', 82, 112, H-.30, H-.25, z0, ZI(.07), .012, .6); B('bla', 82, 112, H-.12, H, z0, ZI(.16), .03, .6); B('bla', 82, 112, H-.17, H-.12, z0, ZI(.10), .02, .6)
            for x in np.arange(83.5, 111, 3): pano(x, Y+.39, z0, 1.9, .40, ry, rel=cuirs(1.5, .5, .013)); [pano(x+q*1.04, 9.7, z0, .34, 1.5, ry, r=.03) for q in S2]
            for x in np.arange(83.3, 111.9, .40): N_(1, 0) and boule(x, -ZI(.05), H-.21, .035, 'bla', (1.5, .7, 1), 7, 4)
            for x in np.arange(82, 112.1, 3):
                xx = min(max(x, 82.2), 111.8); B('bla', xx-.21, xx+.21, Y, Y+.70, z0, ZI(.15), .02, .6); B('bla', xx-.24, xx+.24, Y+.66, Y+.74, z0, ZI(.18), .015)
                with AT(xx, 0, ZI(.0), ry=ry):   # la gaine : étroite en bas, le chapiteau à volutes, le cabochon doré
                    NA([[(-w, y, .0), (-w, y, d), (w, y, d), (w, y, 0)] for y, w, d in ((Y+.74, .11, .09), (Y+1.4, .145, .11), (H-.52, .175, .13))], 'bla', L=.5); B('bla', -.22, .22, H-.52, H-.44, 0, .17, .015); B('bla', -.25, .25, H-.34, H-.25, 0, .19, .015)
                    for q in S2: volute((q*.13, H-.40, .15), (q, 0, 0), (0, -1, 0), .075, 1.3, .016, 'or2', 1, 14)
                    for y in np.arange(Y+.95, H-.65, .30): anneau((0, y, .115), (1, 0, 0), (0, 1, 0), .062, .011, 'bla', 12, 5); boule(0, -.12, y, .022, 'or2' if int(y*10) % 2 else 'bla', (1, .6, 1), 7, 4)
        for x0, s in ((82.03, 1), (111.97, -1)):   # les bouts de la salle : grands panneaux de cuirs découpés, et le buffet
            ry = pi/2 if s > 0 else -pi/2; plan_murT(-11, 11, Y, H, x0, s); B('bla', x0, x0+s*.07, Y, Y+.16, -11, 11, .015, .6); B('bla', x0, x0+s*.06, Y+.62, Y+.68, -11, 11, .012, .6); B('bla', x0, x0+s*.16, H-.12, H, -11, 11, .03, .6); B('bla', x0, x0+s*.07, H-.30, H-.25, -11, 11, .012, .6)
            for z in np.arange(-9.35, 9.5, 2.34): pano(x0, 9.72, z, 1.9, 1.5, ry, r=.06, e=.04, rel=cuirs(1.7, 1.3, .024), m2='bla'); pano(x0, Y+.39, z, 1.9, .40, ry, rel=cuirs(1.5, .5, .013))
        for x, z in COLS:   # les piliers : le dé, la gaine à cuirs découpés, les quatre consoles
            B('bla', x-.30, x+.30, Y, Y+.12, z-.30, z+.30, .02); B('bla', x-.26, x+.26, Y+.12, Y+.72, z-.26, z+.26, .02, .5); B('bla', x-.30, x+.30, Y+.72, Y+.79, z-.30, z+.30, .015)
            NA([[(x+w*a, y, z+w*b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for y, w in ((Y+.79, .15), (Y+1.4, .185), (H-.55, .205))], 'bla', vers='dehors', L=.5); B('bla', x-.25, x+.25, H-.55, H-.47, z-.25, z+.25, .015); B('bla', x-.23, x+.23, H-.47, H-.16, z-.23, z+.23, .015); B('bla', x-.34, x+.34, H-.16, H-.06, z-.34, z+.34, .02); B('bla', x-.42, x+.42, H-.06, H, z-.42, z+.42, .02)
            for a in range(4):
                with AT(x, 0, z, ry=a*pi/2):
                    pano(0, Y+.42, .262, .38, .46, 0, r=.03, e=.02, rel=cuirs(.34, .40, .010)); [anneau((0, y, .185+.012*(y-Y-.8)), (1, 0, 0), (0, 1, 0), .075, .012, 'bla', 12, 5) for y in (Y+1.0, Y+1.34, Y+1.68)]; [boule(0, -.20-.01*(y-Y), y, .026, 'or2', (1, .6, 1), 8, 5) for y in (Y+1.17, Y+1.51)]
                    LI([(0, H-.50, .22), (0, H-.42, .33), (0, H-.24, .36), (0, H-.10, .52)], [.035, .055, .05, .035], 'bla', 7); [volute((q*.13, H-.31, .245), (q, 0, 0), (0, 1, 0), .075, 1.3, .013, 'or2', 1, 14) for q in S2]
        for i in range(10):   # le plafond de staff : octogones et croix en relief, un cabochon à chaque nœud
            for j in range(7):
                x, z = 83.5+3*i, -9.3+3.1*j
                if 85.6 < x < 93.4 and abs(z) < 4.4: continue
                P = [(x+1.02*cos(pi/8+k*pi/4), H-.02, z+1.02*sin(pi/8+k*pi/4)) for k in range(9)]; TU(P, .034, 'blm', 6); N_(1, 0) and TU([(x+(p[0]-x)*.84, p[1], z+(p[2]-z)*.84) for p in P], .016, 'blm', 5)
                for k in range(4): a = k*pi/2; TU([(x+.95*cos(a), H-.02, z+.95*sin(a)), (x+1.5*cos(a), H-.02, z+1.55*sin(a))], .034, 'blm', 6); boule(x+.95*cos(a), -(z+.95*sin(a)), H-.04, .055, 'blm', nu=8, nv=5)
                N_(1, 0) and [volute((x+1.18*cx, H-.02, z+1.18*cz), (cx, 0, 0), (0, 0, cz), .20, 1.3, .015, 'blm', 1, 14) for cx in S2 for cz in S2]
                if (i+j) % 2 == 0: TO(x, H-.13, z, [(.0, .0), (.10, .02), (.17, .07), (.19, .11)], 'lub', 18); anneau((x, H-.03, z), (1, 0, 0), (0, 0, 1), .20, .024, 'or2', 22, 6); LAMPES.append((x, H-.42, z, 10))
                else: TO(x, H-.12, z, [(0, 0), (.05, .02), (.14, .08), (.24, .12)], 'blm', 12)
    for x0, s in ((111.9, -1), (82.1, 1)):   # les deux buffets d'acajou, leur miroir et l'argenterie
        with AT(x0, Y, 0, ry=pi/2*s if s > 0 else -pi/2):
            B('acj', -1.5, 1.5, .08, .92, 0, .52, .03, .5); B('acj', -1.58, 1.58, .92, .98, 0, .58, .02, .5); [pano(q, .5, .52, .82, .66, 0, 'acj', .05, .03, rel=cuirs(.7, .55, .014), m2='or2') for q in (-.96, 0, .96)]; [boule(q, -.56, .5, .03, 'or2') for q in (-.5, .5)]
            B('acj', -1.4, 1.4, .98, 1.08, 0, .10, .02); [B('acj', q-.07, q+.07, 1., 2.05, 0, .14, .02) for q in (-1.33, 1.33)]; B('acj', -1.5, 1.5, 2.05, 2.17, 0, .20, .02); B('cri', -1.26, 1.26, 1.08, 2.05, 0, .03, .01); volute((.3, 2.24, .08), (1, 0, 0), (0, 1, 0), .16, 1.3, .03, 'acj', 1, 16); volute((-.3, 2.24, .08), (-1, 0, 0), (0, 1, 0), .16, 1.3, .03, 'acj', 1, 16)
            for x, k in ((-1.1, 0), (-.6, 1), (0, 2), (.6, 1), (1.1, 0)):
                if k == 0: TO(x, .98, .3, [(.09, 0), (.09, .02), (.03, .04), (.025, .16), (.05, .18), (.02, .2), (.02, .34), (.045, .36), (0, .36)], 'arg', 14); TO(x, 1.34, .3, [(.012, 0), (.012, .16), (0, .17)], 'nap', 8); boule(x, -.3, 1.54, .018, 'luf', (1, 1, 2.0))
                if k == 1: TO(x, .98, .3, [(.13, 0), (.13, .015), (.06, .03), (.15, .10), (.17, .16), (.14, .20), (.05, .24), (.03, .28), (0, .29)], 'arg', 22); anneau((x, 1.10, .3), (1, 0, 0), (0, 1, 0), .20, .010, 'arg', 16, 5, -.5, .5); anneau((x, 1.10, .3), (-1, 0, 0), (0, 1, 0), .20, .010, 'arg', 16, 5, -.5, .5)
                if k == 2: TO(x, .98, .3, [(.14, 0), (.14, .02), (.05, .05), (.04, .16), (.22, .24), (.25, .30), (.22, .29), (0, .25)], 'arg', 24); [boule(x+.12*cos(a)*(q > 0), -.3+.12*sin(a)*(q > 0), 1.28+.06*(q == 0), .055, ('ros1', 'rgv', 'feu')[int(a*2) % 3], nu=9, nv=6) for q, a in [(0, 0)]+[(1, t) for t in np.arange(7)/7*TAU]]
    for a, b, c, d in ((108, 111, 4.45, 4.55), (108, 111, 6.95, 7.05), (107.95, 108.05, 4.5, 7)):   # la balustrade de l'escalier de service
        l = b-a > d-c; B('acj', a, b, Y+.86, Y+.93, c-.02*(1 if l else 0), d+.02*(1 if l else 0), .02); n = int(((b-a) if l else (d-c))/.17); [TO(a+(b-a)*(k+.5)/n if l else (a+b)/2, Y, (c+d)/2 if l else c+(d-c)*(k+.5)/n, [(.03, 0), (.03, .1), (.018, .16), (.038, .34), (.016, .56), (.026, .74), (.026, .87)], 'acj', 7) for k in range(n)]
    for x, z in ((83.1, -10), (83.1, 10), (110.9, -10), (110.9, 10), (94, -10.2), (100, 10.2)): palmier(x, Y, z)
LAMPES = []
def plan_mur(x0, x1, y0, y1, z, s): nx, ny = N_(72, 34), N_(9, 5); NA([[(x, y, z) for x in np.linspace(x0, x1, nx)] for y in np.linspace(y0, y1, ny)], 'blm', vers=(0, -s, 0), L=9)
def plan_murT(z0, z1, y0, y1, x, s): nz, ny = N_(52, 26), N_(9, 5); NA([[(x, y, z) for z in np.linspace(z0, z1, nz)] for y in np.linspace(y0, y1, ny)], 'blm', vers=(s, 0, 0), L=9)
def palmier(x, y, z):   # un kentia dans son cache-pot de cuivre
    TO(x, y, z, [(.16, 0), (.19, .03), (.22, .2), (.24, .36), (.26, .4), (.23, .41), (0, .38)], 'lai2', 18)
    for k in range(N_(11, 7)):
        a = k*2.4; l = .75+.3*((k*37) % 10)/10; h = 1.2+.45*((k*53) % 10)/10; P = [A_(x+l*t*cos(a), y+.38+h*(t*1.7-t*t*.95), z+l*t*sin(a)) for t in np.linspace(0, 1, 9)]; TU([tuple(p) for p in P], [.012*(1-.7*t) for t in np.linspace(0, 1, 9)], 'feu', 4)
        for i in range(3, 9):
            for s in S2: d = A_(-sin(a)*s, -.35, cos(a)*s); q = P[i]; e = A_(cos(a), -.1, sin(a)); m = .30*(1-abs(i-5.5)/7); G.add(gj([tuple(q-e*.02), tuple(q+d*m*.5+e*.10), tuple(q+d*m+e*.16), tuple(q+d*m*.5+e*.04)]), [np.array([[0, 1, 2, 3]])], 'feu', L=9)
def fenetre():   # la fenêtre à deux lancettes, vers +z (1,25 × 1,62, le centre à l'origine) : les plombs en losange, le blason, la bordure
    w, h = .625, .81
    for a, b, c, d in ((-w, w, -h, -h+.07), (-w, w, h-.06, h), (-w, -w+.06, -h, h), (w-.06, w, -h, h), (-.025, .025, -h, h), (-w, w, .40, .435)): B('bla', a, b, c, d, -.02, .06, .012, .6)
    B('bla', -w-.08, w+.08, -h-.07, -h, 0, .11, .015); B('bla', -w-.06, w+.06, h, h+.06, 0, .08, .015); nx, ny = N_(12, 8), N_(18, 11); X = np.linspace(-w+.06, w-.06, nx+1); Y = np.linspace(-h+.07, h-.06, ny+1); r = np.random.default_rng(4)
    for i in range(nx):
        for j in range(ny):
            x, y = (X[i]+X[i+1])/2, (Y[j]+Y[j+1])/2; q = math.hypot((abs(x)-.30)/.17, (y+.16)/.24); bo = i in (0, nx//2-1, nx//2, nx-1) or j in (0, ny-1); c = 'w3' if q < .38 else 'w2' if q < .72 else 'w1' if q < 1.02 else (('w5', 'w1', 'w3')[(i+j) % 3] if bo else 'w0' if r.random() < .6 else 'w4'); z = r.uniform(-.004, .004)
            G.add(gj([(X[i], Y[j], z), (X[i+1], Y[j], z), (X[i+1], Y[j+1], z), (X[i], Y[j+1], z)]), [np.array([[0, 1, 2, 3]])], c, L=9)
    [B('nr', x-.004, x+.004, -h+.05, h-.05, .0, .012, .001, 9) for x in X[1:-1]]; [B('nr', -w+.05, w-.05, y-.004, y+.004, .0, .012, .001, 9) for y in Y[1:-1]]
    if not LEG: [anneau((s*.30, -.16, .01), (.17, 0, 0), (0, .245, 0), 1, .006, 'nr', 24, 4) for s in S2]
def nappe12():   # la table dressée : le linge en plis, quatre couverts, la petite lampe rose, les fleurs
    n = N_(64, 28); A = np.linspace(0, TAU, n+1); pl_ = lambda a, k: 1+k*(.10*sin(a*7+.6)+.055*sin(a*13+2)); NA([[(r*pl_(a, k)*cos(a), y, r*pl_(a, k)*sin(a)) for a in A] for r, y, k in ((.0, .775, 0), (.2, .775, 0), (.40, .775, 0), (.455, .772, .03), (.475, .74, .25), (.49, .62, .55), (.515, .45, .9), (.54, .28, 1.2), (.545, .26, 1.2))], 'nap', double=True, L=.12); TO(0, 0, 0, [(.30, 0), (.28, .04), (.08, .08), (.06, .7)], 'acj', 12)
    TA = .777
    for k in range(4):
        a = k*pi/2+.4
        with AT(.285*cos(a), TA, .285*sin(a), ry=-a+pi/2):
            assiette(); [LI([(x, .004, -.10), (x, .006, .02), (x, .004, .09)], [.005, .003, .007], 'arg', 5) for x in (-.155, .155, .18)]; TO(0, .015, 0, [(.045, 0), (.05, .02), (.03, .08), (.0, .13)], 'nap', 9)
            for x, z, h in ((.11, .15, 1.), (.05, .175, .8)): TO(x, 0, z, [(.030, 0), (.028, .003), (.004, .008), (.004, .07*h), (.024, .09*h), (.030, .125*h), (.027, .16*h), (.026, .16*h), (.0, .095*h)], 'cri', 12)
    TO(0, TA, 0, [(.055, 0), (.055, .01), (.02, .02), (.013, .06), (.02, .1), (.010, .13), (.010, .24)], 'lai2', 16); NA([[(r*cos(a), y, r*sin(a)) for a in np.linspace(0, TAU, N_(25, 13))] for r, y in ((.105, .985), (.085, 1.05), (.045, 1.09))], 'lur', double=True); [anneau((0, y, 0), (1, 0, 0), (0, 0, 1), r, .004, 'or2', 22, 4) for r, y in ((.106, .985), (.046, 1.09))]
    r = np.random.default_rng(3)
    for k in range(N_(9, 5)): a = k*2.4; q = .03+.05*((k*3) % 5)/5; boule(.13*cos(1.3)+q*cos(a), -.13*sin(1.3)+q*sin(a), TA+.10+.03*r.random(), .024, ('ros1', 'ros2', 'nap')[k % 3], nu=8, nv=5)
    TO(.13*cos(1.3), TA, .13*sin(1.3), [(.03, 0), (.035, .02), (.025, .05), (.045, .085)], 'arg', 12); [G.add(gj([(.13*cos(1.3)+.02*cos(a), TA+.08, .13*sin(1.3)+.02*sin(a)), (.13*cos(1.3)+.07*cos(a+.3), TA+.10, .13*sin(1.3)+.07*sin(a+.3)), (.13*cos(1.3)+.10*cos(a), TA+.07, .13*sin(1.3)+.10*sin(a)), (.13*cos(1.3)+.07*cos(a-.3), TA+.09, .13*sin(1.3)+.07*sin(a-.3))]), [np.array([[0, 1, 2, 3]])], 'feu', L=9) for a in np.arange(7)/7*TAU]
def chaise():   # le fauteuil de chêne sculpté, garni de cuir vert clouté (assise vers +z)
    with peint(**SAIN): fauteuil()
    NA([[(x*(.30-.03*(z < 0)), .47+.05*(1-(x*x))*(1-((z-.0)/.27)**2)**.5 if abs(z) < .27 else .45, z) for x in np.linspace(-.95, .95, 7)] for z in (-.27, -.2, -.1, 0, .1, .2, .27)], 'ver5', double=True); B('ver5', -.29, .29, .40, .47, -.25, .27, .03)
    NA([[(x*.225, .62+y*.40, -.285-.10*y+.035*(1-x*x)*(1-(2*y-1)**2)) for x in np.linspace(-1, 1, 7)] for y in np.linspace(0, 1, 6)], 'ver5', double=True); NA([[(x*.225, .62+y*.40, -.31-.10*y) for x in (-1, 0, 1)] for y in (0, 1)], 'chf', double=True)
    if not LEG: [boule(x, -.285, .45, .008, 'or2', nu=5, nv=3) for x in np.linspace(-.27, .27, 13)]; [boule(s*.225, .283+.10*y, .62+y*.40, .007, 'or2', nu=5, nv=3) for s in S2 for y in np.linspace(0, 1, 9)]
# ================================================================== le grand escalier, son dôme
def esc():
    global rg; a = rg; rg = Neuf(); src = open(ICI+'/epave_dedans.py').read(); src = src[src.index('def puits():'):src.index("    # la verrière : ses arcs")]; ns = globals(); exec(src, ns)
    with peint(**{**SAIN, 'pnt': 'tkb'}): ns['puits']()
    rg = a
    for x, x1, y in ((87.05, 88.45, 11.025), (91.15, 91.95, 14.005), (87.05, 88.45, 17.005)): plan(x, x1, -3.15, 3.15, y, 'lin', pas=.3)
    B('che', 86.8, 92.2, 20, 20.62, 3.2, 3.42, .03, .5); B('che', 86.8, 92.2, 20, 20.62, -3.42, -3.2, .03, .5); B('che', 86.8, 87, 17, 20.62, -3.4, 3.4, .03, .6); B('che', 92, 92.2, 17, 20.62, -3.4, 3.4, .03, .6); [B('chf', 87, 92, 17, 20, s*3.24, s*3.4, .02, .6) for s in S2]
    for s in S2: [pano(x, 18.5, s*3.24, 1.0, 2.0, pi if s > 0 else 0, 'che', .06, .05, rel=cuirs(.9, 1.6, .022), m2='chf') for x in (87.75, 89.5, 91.25)]
    for x, s in ((87.0, 1), (92.0, -1)): [pano(x, 18.5, z, 1.7, 2.0, pi/2*s, 'che', .07, .05, rel=cuirs(1.4, 1.6, .026), m2='chf') for z in (-2, 0, 2)]
    with AT(87.03, 12.45, 0, ry=pi/2):   # l'Honneur et la Gloire couronnant le Temps : le cadran, les ailes, la couronne
        disque((0, .28, .075), (1, 0, 0), (0, 1, 0), .255, 'por2', 32); [B('nr', -.005, .005, 0, 0, 0, 0) for _ in ()]
        for k in range(12): a = k*pi/6; TU([(.19*sin(a), .28+.19*cos(a), .08), (.235*sin(a), .28+.235*cos(a), .08)], .007, 'nr', 4)
        TU([(0, .28, .085), (.09, .37, .085)], .009, 'nr', 5); TU([(0, .28, .085), (-.05, .47, .085)], .007, 'nr', 5); boule(0, -.09, .28, .016, 'or2')
        for s in S2:
            for k in range(6): LI([(s*.60, .34, .10), (s*(.72+.03*k), .55-.05*k, .09), (s*(.80+.02*k), .72-.14*k, .06)], [.02, .035, .006], 'che', 5)
        for k in range(16): a = pi*(.1+.8*k/15); feuille((.42*cos(a), -.10, .28+.44*sin(a)), (cos(a+.6), -.2, sin(a+.6)), .13, .055, 'or2')
    for z in (-1.62, 1.62): cherubin(92.61, 9.36, z)
    for z in (-2.4, 2.4): palmier(87.6, 11.02, z*1.12)
    [LAMPES12.append(q) for q in ((89.5, 19.6, 0, 60), (89.5, 16.4, 0, 45), (89.5, 13.3, 0, 45), (90.5, 10.2, 0, 45), (89.8, 18.4, 2, 20), (89.8, 18.4, -2, 20))]
LAMPES12 = []
def cherubin(x, y, z):   # l'enfant de bronze au flambeau
    g = Glaise((-.24, -.24, -.01), (.24, .24, .80), N_(.0085, .013)); C = lambda a, b, r, r2=None: g.cone(a, b, r, r2, .022); E_ = lambda c, r: g.ell(c, r, .02)
    E_((0, 0, .03), (.15, .15, .035)); E_((0, 0, .07), (.11, .11, .04)); C((-.035, 0, .11), (-.045, -.01, .25), .035, .05); C((.05, .04, .12), (.045, -.01, .25), .032, .05); C((-.035, -.035, .10), (-.035, 0, .11), .022); E_((0, 0, .30), (.085, .072, .075)); E_((0, -.012, .38), (.078, .068, .07)); E_((0, 0, .45), (.082, .06, .05)); C((0, 0, .47), (0, 0, .53), .03); E_((0, -.008, .575), (.066, .068, .072)); E_((0, -.07, .565), (.012, .014, .011)); [E_((s*.032, -.055, .555), (.022, .02, .02)) for s in S2]
    for k in range(18): a = k*2.4; q = .05+.02*(k % 2); g.ell((q*cos(a), .012+q*sin(a)*.8, .60+.045*(1-k/18)), (.022, .022, .02), .008)
    C((.075, 0, .455), (.14, -.02, .53), .026, .022); C((.14, -.02, .53), (.13, -.05, .64), .022, .018); C((-.075, 0, .455), (-.13, -.03, .38), .026, .021); C((-.13, -.03, .38), (-.08, -.08, .32), .021, .018); g.cone((.13, -.055, .60), (.13, -.055, .73), .012, .020, .008)
    for s in S2: [g.cone((s*.03, .055, .44), (s*(.15+.02*k), .12+.01*k, .55-.07*k), .024, .008, .01, plat=(1, .5)) for k in range(4)]
    V, F = g.peau(2); V, F = reduire(V, F, N_(5200, 1300))
    with AT(x, y, z, ry=pi/2): G.add(V, [F], 'brz2', L=9, ang=75); TO(.13, .73, .055, [(.0, .13), (.02, .11), (.040, .05), (.03, 0), (0, 0)][::-1], 'luf', 12)
    TO(x, y-.0, z, [(.17, 0), (.17, .012), (0, .013)], 'or2', 16)
def dome():   # le dôme de fer forgé et de verre blanc, le grand lustre de cristal
    n = N_(48, 24); m = N_(9, 6); f = lambda a, t, e=1.: (89.5+2.50*e*cos(a)*cos(t), 20.62+1.18*e*sin(t), 3.20*e*sin(a)*cos(t)); A = np.linspace(0, TAU, n+1); T = np.linspace(0, pi/2*.80, m)
    for i in range(n):
        for j in range(m-1): G.add(gj([f(A[i], T[j]), f(A[i+1], T[j]), f(A[i+1], T[j+1]), f(A[i], T[j+1])]), [np.array([[0, 1, 2, 3]])], 'd0' if (i//2+j) % 2 else 'd1', L=9)
    for i in range(0, n, N_(3, 3)): TU([f(A[i], t, 1.004) for t in np.linspace(0, pi/2*.80, 9)], .026 if i % 6 == 0 else .013, 'fnr', 5)
    for t in T[1:-1:2]: TU([f(a, t, 1.004) for a in A], .014, 'fnr', 5)
    for i in range(0, n, N_(3, 6)):   # les volutes de fer et leurs boutons d'or
        a = (A[i]+A[min(n, i+3)])/2; p = A_(*f(a, .28, .996)); u = A_(*f(a+.05, .28, .996))-p; v = A_(*f(a, .36, .996))-p; u /= np.linalg.norm(u); v /= np.linalg.norm(v); [volute(tuple(p+u*s*.09), tuple(u*s), tuple(v), .10, 1.3, .010, 'fnr', 1, 14) for s in S2]; q = p+v*.16; boule(q[0], -q[2], q[1], .022, 'or2', nu=7, nv=5)
    TU([f(a, 0, 1.02) for a in A], .06, 'or2', 8); TU([f(a, T[-1], 1.0) for a in A], .05, 'or2', 8); NA([[f(a, T[-1]+(pi/2-T[-1])*q) for a in A[::2]] for q in (0, .4, .75, 1)], 'd0', double=True); B('bla', 86.7, 92.3, 20.40, 20.60, 3.18, 3.6, .02); B('bla', 86.7, 92.3, 20.40, 20.60, -3.6, -3.18, .02); B('bla', 86.7, 87.05, 20.4, 20.6, -3.2, 3.2, .02); B('bla', 91.95, 92.3, 20.4, 20.6, -3.2, 3.2, .02)
    for sx in S2:   # les écoinçons
        for sz in S2: NA([[(89.5+sx*(2.45*q+(1-q)*2.5*cos(a)), 20.61, sz*(3.2*min(1, q*1.0)+(1-q)*3.2*sin(a))) if q < 1 else (89.5+sx*2.75, 20.61, sz*3.4) for a in np.linspace(0, pi/2, 9)] for q in (0, 1)], 'bla', double=True)
def cristal():   # le grand lustre : trois couronnes, des guirlandes de pampilles, seize bougies (accroché en y = 0)
    cyl((0, 0, 0), (0, -.35, 0), .014, 'or2', 6); r_ = lambda a, r, y: (r*cos(a), y, r*sin(a))
    for R, y in ((.30, -.30), (.62, -.62), (.40, -.92)): anneau((0, y, 0), (1, 0, 0), (0, 0, 1), R, .018, 'or2', 36, 6); anneau((0, y+.035, 0), (1, 0, 0), (0, 0, 1), R, .008, 'or2', 36, 4)
    for k in range(N_(32, 16)):
        a = k/N_(32, 16)*TAU
        for t in np.linspace(.08, .94, N_(9, 5)): p = r_(a, .30+.32*t, -.30-.32*t-.10*sin(pi*t)); boule(p[0], -p[2], p[1], .017, 'cri', (1, 1, 1.4), 5, 3); p = r_(a, .62-.22*t, -.62-.30*t-.07*sin(pi*t)); boule(p[0], -p[2], p[1], .017, 'cri', (1, 1, 1.4), 5, 3)
        for R, y in ((.62, -.68), (.40, -.98)): p = r_(a, R, y); boule(p[0], -p[2], p[1], .016, 'cri', (1, 1, 2.6), 6, 4)
    for t in np.linspace(0, 1, 7): boule(0, 0, -1.0-.26*t, .045*(1-t*.6), 'cri', (1, 1, 1), 8, 6)
    for k in range(16): a = k/16*TAU; p = r_(a, .62, -.60); TO(p[0], p[1], p[2], [(.03, 0), (.035, .02), (.012, .03), (.012, .10)], 'nap', 8); boule(p[0], -p[2], p[1]+.135, .017, 'luf', (1, 1, 1.9), 7, 5)
def violon():   # la touche vers +z, la table vers +y, le bouton à l'origine ; 59 cm
    W = lambda z: np.interp(z, [0, .012, .05, .10, .145, .18, .215, .26, .31, .345, .356], [.012, .052, .098, .103, .078, .056, .058, .078, .083, .052, .014])
    Z = np.r_[np.linspace(0, .03, 7), np.linspace(.045, .315, 19), np.linspace(.328, .356, 6)]; vo = lambda u, h: h*(1-u*u)**.7
    for h, y, e, m in ((.013, .016, 1, 'viol'), (-.012, -.016, 1, 'viol2')): NA([[(u*W(z), y+vo(u, h)*min(1, 9*min(z, .356-z)+.15), z) for u in np.linspace(-1, 1, N_(13, 7))] for z in Z], m, double=True)
    for s in S2: NA([[(s*(W(z)-.003), y, z) for z in Z] for y in (-.016, .016)], 'viol2', double=True); TU([(s*W(z), .0165, z) for z in Z], .0028, 'viol2', 5); TU([(s*W(z), -.0165, z) for z in Z], .0028, 'viol2', 5); LI([(s*.040, .0285, .150), (s*.034, .0290, .165), (s*.039, .0282, .188), (s*.044, .0270, .212), (s*.038, .0275, .226)], [.0022, .0012, .0012, .0012, .0022], 'nr', 5)
    B('nr', -.0115, .0115, .027, .034, .225, .500, .003); B('viol2', -.012, .012, .008, .028, .345, .505, .005); B('nr', -.017, .017, .026, .035, .02, .125, .004); B('teckc', -.020, .020, .028, .052, .184, .188, .001); volute((0, .012, .565), (0, 0, 1), (0, 1, 0), .020, 1.6, .007, 'viol2', 1, 20); B('viol2', -.010, .010, -.002, .022, .50, .552, .004); boule(-.045, -.05, .034, .026, 'nr', (1.2, 1.3, .35), 12, 7)
    for i in range(4): x = -.0066+.0044*i; TU([(x*1.1, .036, .12), (x*1.7, .0535, .186), (x, .036, .50)], .0007, 'arg', 3)
    for i in range(4): s = S2[i % 2]; TU([(-s*.006, .010, .512+.011*i), (s*.034, .012, .512+.011*i)], [.003, .0035], 'nr', 6); boule(s*.040, -(.512+.011*i), .012, .0075, 'nr', (1, .5, 1), 8, 5)
def archet():   # la hausse à l'origine, la pointe vers +x ; le crin vers -y
    LI([(-.02, .010, 0), (.15, .008, 0), (.36, .002, 0), (.60, .008, 0), (.70, .012, 0)], [.0042, .0042, .0036, .0030, .0028], 'viol2', 6); B('nr', .02, .065, -.012, .008, -.006, .006, .002); B('nr', .694, .716, -.012, .014, -.004, .004, .002); NA([[(x, -.012, z) for z in (-.0045, .0045)] for x in np.linspace(.05, .705, 5)], 'nap', double=True); boule(-.024, 0, .010, .005, 'arg', nu=7, nv=5)
def pupitre():   # le pupitre de laiton et sa partition, face à +z
    cyl((0, .16, 0), (0, 1.06, 0), .011, 'lai2', 8); anneau((0, .62, 0), (1, 0, 0), (0, 0, 1), .017, .006, 'lai2', 12, 5); [LI([(0, .34, 0), (.16*cos(a), .16, .16*sin(a)), (.27*cos(a), .008, .27*sin(a))], .008, 'lai2', 6) for a in np.arange(3)/3*TAU+.5]
    with AT(0, 1.12, 0, rx=-.42):
        [LI(P, .006, 'lai2', 5) for P in ([(-.25, -.13, 0), (0, -.15, 0), (.25, -.13, 0)], [(-.25, -.13, 0), (-.22, .15, 0), (0, .20, 0), (.22, .15, 0), (.25, -.13, 0)])]; [volute((s*.10, .02, .0), (s, 0, 0), (0, 1, 0), .07, 1.4, .005, 'lai2', 1, 16) for s in S2]; B('lai2', -.25, .25, -.15, -.142, -.004, .035, .002)
        for s in S2:
            NA([[(s*.205*u, y, .012+.012*sin(pi*u)) for u in np.linspace(0, 1, 6)] for y in (-.138, .15)], 'nap', double=True)
            for k in range(6): B('nr', min(s*.02, s*.185), max(s*.02, s*.185), .118-.042*k, .1195-.042*k, .0235, .0245, .0003); [boule(s*(.03+.024*i), -.0255, .112-.042*k+.012*((i*7+k*3) % 4-1), .0045, 'nr', (1.2, .5, .9), 6, 4) for i in range(N_(7, 4))]
# ================================================================== la promenade du pont A, au soleil bas (côté z > 0)
def prom():
    X0, X1, ZI, ZO, Y = 60.4, 132.2, 9.62, 12.97, 17.; plan(X0, X1, ZI, ZO, Y+.012, 'teck', pas=.4); plan(X0, X1, ZI, ZO, 19.98, 'blm', -1, pas=.5); T2 = []
    for x0 in np.arange(62, 132, 5): T2 += [(87.4, 91.6, 17, 19.4)] if x0 == 87 else [(x0+1.4, x0+2.8, 17, 19.3), (x0+3.4, x0+4.5, 17.9, 19.2)]
    x = X0
    for a, b, ya, yb in T2+[(X1, X1, 17, 17)]: a > x and plan_mur2(x, a, Y, 20, ZI); b > a and (plan_mur2(a, b, yb, 20, ZI), ya > Y and plan_mur2(a, b, Y, ya, ZI)); x = b
    for x in np.arange(X0+.2, X1, .40):   # le lambris étroit
        if not any(a-.05 < x < b+.05 for a, b, c, d in T2): B('bla', x-.012, x+.012, Y+.2, 19.6, ZI, ZI+.012, .001, .6)
    B('bla', X0, X1, Y, Y+.18, ZI, ZI+.05, .015, .6); B('bla', X0, X1, 19.62, 19.70, ZI, ZI+.06, .015, .6)
    for a, b, ya, yb in T2:
        if b-a > 2:   # l'entrée du grand escalier : les doubles portes vitrées, la lueur du hall
            B('luf', a, b, Y+.3, yb, ZI-.10, ZI-.08, .001, .6); cadreL(a, b, Y+.02, yb, ZI, 1, 'tkb', .14)
            for k in range(4): x0 = a+(b-a)*k/4; pano((x0+x0+(b-a)/4)/2, Y+1.2, ZI-.05, (b-a)/4, 2.36, 0, 'tkb', .11, .06); [B('tkb', x0+.1, x0+(b-a)/4-.1, y, y+.03, ZI-.06, ZI-.0, .006) for y in (Y+.75, Y+1.35, Y+1.9)]; volute((x0+.52, Y+1.62, ZI-.03), (1, 0, 0), (0, 1, 0), .17, 1.4, .012, 'lai2', 1, 16); LI([(x0+(.12 if k % 2 else .93), Y+1.0, ZI+.02), (x0+(.12 if k % 2 else .93), Y+1.1, ZI+.07), (x0+(.12 if k % 2 else .93), Y+1.2, ZI+.02)], .012, 'lai2', 6)
        elif ya <= Y:   # la porte de teck à hublot
            c = (a+b)/2; B('tkb', a+.06, b-.06, Y+.02, yb-.04, ZI-.06, ZI-.02, .01, .6); cadreL(a, b, Y+.02, yb, ZI, 1, 'tkb', .09); [pano(c, y, ZI-.02, 1.05, h, 0, 'tkb', .07, .03) for y, h in ((Y+.55, .75), (Y+1.62, .95))]; disque((c, Y+1.66, ZI+.0), (1, 0, 0), (0, 1, 0), .20, 'luf', 24); anneau((c, Y+1.66, ZI+.01), (1, 0, 0), (0, 1, 0), .215, .026, 'lai2', 26, 7); boule(b-.17, -(ZI+.05), Y+1.05, .032, 'lai2'); B('lai2', b-.21, b-.13, Y+.95, Y+1.16, ZI-.02, ZI+.01, .004)
        else:   # la fenêtre cintrée, les rideaux et la lampe derrière
            c = (a+b)/2; w = (b-a)/2; B('luf', a, b, ya, yb, ZI-.12, ZI-.10, .001, .5); arc = [(a, ya), (a, yb-.30)]+[(c-w*cos(t), yb-.30+.27*sin(t)) for t in np.linspace(.2, pi-.2, 11)]+[(b, yb-.30), (b, ya)]
            NA([[(px, py, ZI+.001) for px, py in arc[1:-1]], [(px, yb+.001, ZI+.001) for px, py in arc[1:-1]]], 'bla', double=True); [TU([(px, py, ZI+z) for px, py in arc], r, m, 6) for r, m, z in ((.040, 'tkb', .02), (.016, 'lai2', -.03))]; B('tkb', a-.08, b+.08, ya-.09, ya, ZI-.05, ZI+.10, .015)
            TU([(c, ya, ZI-.03), (c, yb-.05, ZI-.03)], .016, 'tkb', 5); [TU([(a, y, ZI-.03), (b, y, ZI-.03)], .012, 'tkb', 5) for y in (ya+.45, ya+.85)]; [NA([[(c+s*w*(.42+.58*i/5)-s*.06*(j == 1)*(5-i)/5, yb-(yb-ya)*j/2, ZI-.07+.02*(i % 2)) for i in range(6)] for j in range(3)], 'bac', double=True) for s in S2]
            if int(a) % 2 == 0: boule(c, ZI-(-.0)*0-ZI*2-.0 if False else -(ZI-.085), ya+.5, .10, 'lum', (1, .3, 1), 12, 8)
    for x in np.arange(61.2, 132, 1.6): B('bla', x-.05, x+.05, 19.76, 19.98, ZI, ZO, .012, .5)
    for r, dz, dy in ((.11, .3, .2), (.07, .58, .14), (.05, .78, .1)): TU([(x, 19.80-dy-r*.2, ZI+dz) for x in np.linspace(X0, X1, N_(90, 40))], r, 'bla', 12); [anneau((x, 19.80-dy-r*.2, ZI+dz), (0, 0, 1), (0, 1, 0), r+.012, .018, 'bla', 14, 5) for x in np.arange(61.5, 132, 4.8)]
    z = ZO-.08; B('bla', X0, X1, Y+.04, Y+1.08, z-.07, z+.07, .02, .5); B('tkb', X0, X1, Y+1.08, Y+1.15, z-.17, z+.10, .025, .6); B('bla', X0, X1, Y, Y+.10, z-.12, z-.05, .015, .6); [B('bla', x-.03, x+.03, Y+.1, Y+1.06, z-.10, z-.06, .008, .6) for x in np.arange(61.2, 132, .8)]
    for x in np.arange(60.8, 132, 3.2): B('bla', x-.09, x+.09, Y+1.15, 19.98, z-.09, z+.09, .02, .5); B('bla', x-.13, x+.13, 19.70, 19.80, z-.13, z+.13, .015); B('bla', x-.12, x+.12, Y+1.15, Y+1.24, z-.12, z+.12, .015); [LI([(x+s*.05, 19.35, z), (x+s*.12, 19.62, z), (x+s*.42, 19.76, z)], .03, 'bla', 6) for s in S2]
    for x in np.arange(62.4, 131, 3.2): TO(x, 19.74, 11.3, [(.03, .04), (.11, .02), (.11, 0)][::-1], 'lai2', 14); boule(x, -11.3, 19.70, .10, 'lub', (1, 1, 1.05), 14, 9); LAMPES_P.append((x, 19.45, 11.3, 1.1))
    for xx, s in ((X0, 1), (X1, -1)):   # les écrans des deux bouts, vitrés
        B('bla', xx-.05, xx+.05, Y, Y+1.05, ZI, ZO, .02, .5); B('tkb', xx-.08, xx+.08, Y+1.05, Y+1.11, ZI, ZO, .02); [B('bla', xx-.05, xx+.05, Y+1.1, 19.98, q-.06, q+.06, .015, .5) for q in (ZI+.06, 10.72, 11.85, ZO-.06)]; B('bla', xx-.05, xx+.05, 19.5, 19.98, ZI, ZO, .02, .5)
    for x in np.arange(63.1, 131, 5):   # les transats dépliés le long de la paroi, leurs plaids, un livre, une tasse
        if 85 < x < 93: continue
        for d, pl_ in ((-.55, 'pla1'), (1.45, 'pla2')):
            if any(a-.0 < x+d < b and ya <= 17 for a, b, ya, yb in T2) : continue
            with AT(x+d, Y+.012, ZI+.46, ry=pi/2*0): transat(pl_ if int(x) % 3 else None)
LAMPES_P = []
def plan_mur2(x0, x1, y0, y1, z):
    if x1-x0 < 1e-3 or y1-y0 < 1e-3: return
    nx, ny = max(2, int((x1-x0)/N_(.4, .9))+1), max(2, int((y1-y0)/N_(.4, .8))+1); NA([[(x, y, z) for x in np.linspace(x0, x1, nx)] for y in np.linspace(y0, y1, ny)], 'bla', vers=(0, -1, 0), L=9)
def transat(plaid=None):   # la chaise longue de teck et de canne, le long de x (la tête vers -x), 1,7 m
    w = .27; D = [(-.78, .92), (-.38, .40), (.38, .40), (.82, .26)]
    for s in S2:
        for a, b in zip(D, D[1:]): cyl((a[0], a[1], s*w), (b[0], b[1], s*w), .022, 'tkb', 6)
        cyl((-.30, 0, s*w), (-.46, .60, s*w), .022, 'tkb', 6); cyl((-.52, 0, s*w), (-.30, .42, s*w), .02, 'tkb', 6); cyl((.42, 0, s*w), (.34, .42, s*w), .022, 'tkb', 6); B('tkb', -.42, .20, .60, .63, s*w-.035, s*w+.035, .01); cyl((.12, .40, s*w), (.14, .60, s*w), .018, 'tkb', 6)
    for a, b, n in ((D[0], D[1], 9), (D[1], D[2], 9), (D[2], D[3], 6)):
        for t in np.linspace(.04, .96, N_(n, n//2)): x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t; B('tkb', x-.030, x+.030, y-.006, y+.012, -w, w, .004, 9)
    if plaid: NA([[(x, y+.035+.018*sin(x*23+q*9), q*(w+.05)) if abs(q) < 1 else (x, y-.12-.03*sin(x*17), q*(w+.05)) for q in (-1, -.9, -.4, 0, .4, .9, 1)] for x, y in ((-.25, .41), (-.05, .41), (.2, .41), (.38, .40), (.6, .34), (.84, .27))], plaid, double=True); [NA([[(x, y+.040+.018*sin(x*23+q*9), q*(w+.05)) for q in (-.9, -.4, 0, .4, .9)] for x, y in ((x0, .41), (x0+.035, .41))], 'bac', double=True) for x0 in (-.15, .1, .25)]
    NA([[(-.80+.24*t, .98-.30*t+.05*sin(pi*t)*(1-q*q), q*.20) for q in (-1, -.5, 0, .5, 1)] for t in np.linspace(0, 1, 5)], 'bac', double=True)
# ================================================================== le pont des embarcations, au couchant
Y12 = 20.42; ZB = 13.35
def garde(P, h, m='bla', pas=1.5, r=.035):   # une rambarde de fer, ses boules
    for k in (1, .66, .33): TU([(x, y+h*k, z) for x, y, z in P], r if k == 1 else r*.6, 'tkb' if k == 1 and m == 'tk' else 'bla', 7)
    L = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(P, P[1:])])]
    for s in np.arange(0, L[-1]+.01, pas): p = [np.interp(s, L, [q[i] for q in P]) for i in range(3)]; cyl(tuple(p), (p[0], p[1]+h, p[2]), .024, 'bla', 6); LEG or [boule(p[0], -p[2], p[1]+h*k, .042, 'bla', nu=7, nv=5) for k in (1, .66, .33)]
def rouf(a, b, w, h, fen=1, y=Y12):   # un rouf de tôle blanche : lambris, fenêtres cintrées de teck, portes, toit bordé
    nx = max(2, int((b-a)/N_(.5, 1.2))+1)
    for s in S2:
        z = s*w; NA([[(x, q, z) for x in np.linspace(a, b, nx)] for q in np.linspace(y, y+h, N_(8, 4))], 'bla', vers=(0, -s, 0), L=9); B('bla', a, b, y, y+.16, z, z+s*.05, .015, .6); B('bla', a, b, y+h-.20, y+h-.12, z, z+s*.05, .012, .6); [B('bla', x-.012, x+.012, y+.2, y+h-.2, z, z+s*.012, .001, .8) for x in np.arange(a+.4, b, .8)]
        x = a+1.; k = 0
        while x < b-.7:
            ry = 0 if s > 0 else pi
            with AT(x, y, z, ry=ry):
                if k % 4 == 3: B('tkb', -.42, .42, .10, 2.02, .0, .035, .01, .6); [pano(0, q, .035, .72, e, 0, 'tkb', .06, .02) for q, e in ((.55, .75), (1.5, .85))]; disque((0, 1.55, .045), (1, 0, 0), (0, 1, 0), .15, 'vit', 18); anneau((0, 1.55, .05), (1, 0, 0), (0, 1, 0), .16, .02, 'lai2', 20, 6); boule(.32, -.08, 1.05, .03, 'lai2'); cadreL(-.42, .42, .10, 2.02, 0, 1, 'bla', .06)
                elif fen == 2: B('vit', -.42, .42, .95, 1.95, .0, .02, .002, 9); cadreL(-.42, .42, .95, 1.95, 0, 1, 'tkb', .09); B('tkb', -.42, .42, 1.42, 1.48, .0, .04, .008); B('tkb', -.55, .55, .80, .87, 0, .13, .015); k % 2 == 0 and B('luf', -.40, .40, 1.5, 1.93, .018, .024, .001, 9)
                else:
                    arc = [(-.36, .85), (-.36, 1.55)]+[(-.36*cos(t), 1.55+.34*sin(t)) for t in np.linspace(.25, pi-.25, 9)]+[(.36, 1.55), (.36, .85)]; G.add(gj([(p, q, .012) for p, q in arc]), [np.arange(len(arc))[None]], 'luf' if k % 3 == 1 else 'vit', L=9); TU([(p, q, .02) for p, q in arc]+[(-.36, .85, .02)], .038, 'tkb', 6); B('tkb', -.46, .46, .76, .83, 0, .10, .015); TU([(0, .85, .02), (0, 1.88, .02)], .016, 'tkb', 5); [TU([(-.36, q, .02), (.36, q, .02)], .012, 'tkb', 5) for q in (1.2, 1.55)]
            x += 1.75 if k % 4 != 3 else 1.6; k += 1
    for x in (a, b): NA([[(x, q, z) for z in np.linspace(-w, w, N_(20, 8))] for q in np.linspace(y, y+h, N_(8, 4))], 'bla', vers=(-1 if x == a else 1, 0, 0), L=9)
    B('bla', a-.15, b+.15, y+h, y+h+.12, -w-.18, w+.18, .03, .7); P = [(a+.05, y+h+.12, -w+.05), (a+.05, y+h+.12, w-.05), (b-.05, y+h+.12, w-.05), (b-.05, y+h+.12, -w+.05), (a+.05, y+h+.12, -w+.05)]; garde(P, .95, pas=2.)
def cheminee(fx):   # la cheminée chamois coiffée de noir : ses viroles, ses rivets, ses échelles, ses sifflets, ses haubans
    K = .13; at = lambda h, a=None, q=1.: (fx+K*h+(3.55*q*cos(a) if a is not None else 0), Y12+h, 2.85*q*sin(a) if a is not None else 0); n = N_(48, 22); A = np.linspace(0, TAU, n+1)
    H = list(np.linspace(0, 15.6, N_(16, 7))); NA([[at(h, a) for a in A] for h in H], 'cha2', vers='dehors', L=9); NA([[at(h, a, 1.003) for a in A] for h in (15.6, 17, 18.5, 20)], 'nr', vers='dehors', L=9); NA([[at(h, a, q) for a in A] for h, q in ((20, 1.003), (20.1, 1.02), (20.1, .93), (17, .90))], 'nr', double=True)
    for h in np.arange(1.9, 20, 1.95): TU([at(h, a, 1.006) for a in A], .035, 'cha2' if h < 15.5 else 'nr', 5)
    TU([at(.25, a, 1.03) for a in A], .10, 'bla', 6); TU([at(15.4, a, 1.02) for a in A], .07, 'cha2', 6)
    for s in S2: TU([at(h, pi if s > 0 else 0, 1.09) for h in (0, 8, 19.5)], .17, 'cha2', 10); [cyl(at(h, s*1.2, 1.03), at(h, s*1.36, 1.03), .022, 'nr', 4) for h in np.arange(1, 19.5, N_(.42, 1.2))]; [TU([at(h, a, 1.03) for h in (.5, 10, 19.5)], .02, 'nr', 4) for a in (s*1.2, s*1.36)]
    [TO(at(17.4, pi, 1.12)[0], at(17.4)[1]+q*.0, q, [(.05, 0), (.10, .1), (.12, .5), (.09, .55), (.12, .6), (.1, .95), (0, 1.)], 'lai2', 10) for q in (-.28, 0, .28)]; B('nr', at(17.3, pi, 1.0)[0]-.55, at(17.3, pi, 1.0)[0], at(17.3)[1], at(17.3)[1]+.08, -.6, .6, .02)
    for s in S2:
        for d in (-9, -5, -1.5, 2.5, 6, 9.5): p = at(14.6, s*pi/2+(-d*.05), 1.0); TU([p, (fx+d, Y12+.7, s*(ZB-.35))], .024, 'nr', 5); TO(fx+d, Y12+.25, s*(ZB-.35), [(.04, 0), (.05, .1), (.03, .5)], 'gri', 6)
def canot(num=0):   # le canot à clins, dix mètres ramenés à huit et demi : bordages, liston, bancs, bâche, ligne de vie (le long de x)
    L, H = 4.25, 1.15; n, m = N_(33, 15), N_(9, 6); w = lambda t: 1.18*max(0, 1-abs(t)**2.6)**.72; q_ = lambda t: .30*abs(t)**3
    f = lambda t, u: (L*t*(.955+.045*u), H*u+q_(t)*(.4+.6*u)-.06*(1-abs(t))**2*0, w(t)*(sin(min(1, u*1.15+.02)*pi/2)**.62))
    for s in S2:
        for j in range(m-1):   # chaque bordage recouvre le suivant
            u0, u1 = j/(m-1), (j+1)/(m-1); NA([[(lambda p: (p[0], p[1], s*(p[2]+e)))(f(t, u)) for t in np.linspace(-1, 1, n)] for u, e in ((u0, .022), (u1, .012), (u1, 0))], 'bla', vers=(0, -s, 0), L=9)
        TU([(lambda p: (p[0], p[1]+.01, s*(p[2]+.03)))(f(t, 1)) for t in np.linspace(-1, 1, n)], .042, 'tkb', 6); TU([(lambda p: (p[0], p[1]-.0, s*(p[2]+.05)))(f(t, .80)) for t in np.linspace(-1, 1, n)], .022, 'tkb', 5)
        P = []
        for k in range(8):
            a, b = -.84+.21*k, -.84+.21*(k+1); P += [(lambda p, d: (p[0], p[1]-d, s*(p[2]+.075)))(f(a+(b-a)*v, .74), .16*sin(pi*v)) for v in np.linspace(0, .9, 5)]
        TU(P, .013, 'cor2', 4)
    for t in S2: TU([(L*t*(.955+.045*u)+t*.02, H*u+.30*(.4+.6*u), 0) for u in np.linspace(-.05, 1.08, 7)], .05, 'tkb', 6)
    TU([(L*t*.955, q_(t)*.4-.03, 0) for t in np.linspace(-1, 1, 9)], .045, 'tkb', 6)
    NA([[(L*t, H+q_(t)+.10*(1-abs(t))+.16*(1-v*v)*(1-t*t)-.012*(i % 2), v*w(t)*.98) for v in np.linspace(-1, 1, 7)] for i, t in enumerate(np.linspace(-.97, .97, N_(25, 11)))], 'bac', double=True); [TU([(L*t+dx, H+q_(t)+.03+.16*(1-v*v)*(1-t*t)+.10*(1-abs(t)), v*w(t)*1.0) for v in np.linspace(-1, 1, 7)], .010, 'cor2', 4) for t in np.linspace(-.8, .8, 7) for dx in (0,)]
    for d in (-2.3, 2.3): NA([[(d+e, y, z) for z, y in ((-1., -.55), (-.95, .12), (-.5, -.12), (0, -.17), (.5, -.12), (.95, .12), (1., -.55))] for e in (-.12, .12)], 'tkb', double=True); B('tkb', d-.13, d+.13, -.66, -.52, -1.02, 1.02, .02); [B('tkb', d-.10, d+.10, -.95, -.64, q-.10, q+.10, .02) for q in (-.8, .8)]
def banc12():
    with peint(**{**SAIN, 'fer': 'fnr', 'bos': 'tkb'}):
        for x in (-.75, .75): LI([(x, 0, .28), (x, .22, .22), (x, .42, .3), (x, .44, 0), (x, .42, -.22), (x, .7, -.32), (x, .92, -.4)], .025, 'fer', 6); LI([(x, 0, -.3), (x, .2, -.2), (x, .42, -.2)], .025, 'fer', 6); volute((x, .24, .05), (0, 0, 1), (0, 1, 0), .13, 1.5, .014, 'fer', 1, 18)
        [B('bos', -.85, .85, .445, .475, z, z+.075, .008) for z in np.arange(-.2, .28, .095)]; [B('bos', -.85, .85, y, y+.075, -.30-.13*(y-.52)/.4*1.6-.0, -.275-.13*(y-.52)/.4*1.6, .008) for y in np.arange(.55, .92, .1)]
def ventil(x, z, ry, sc=1., y=Y12):   # une manche à air, blanche, la gueule rouge
    with AT(x, y, z, ry=ry, sc=sc):
        with peint(rou='bla', fer='bla'): TO(0, 0, 0, [(.42, 0), (.42, .06), (.3, .1), (.27, .3), (.27, 1.1)], 'bla', 18); n = N_(22, 11); C = [(0, 1.1, 0), (0, 1.35, .03), (0, 1.58, .18), (0, 1.70, .44)]; R = (.27, .31, .42, .56); T = ((0, 1, 0), (0, .95, .3), (0, .6, .8), (0, .2, 1))
        for e, m in ((1, 'bla'), (.955, 'rgv')): NA([[tuple(A_(*c)+r*e*(A_(1, 0, 0)*cos(a)+np.cross(A_(*t)/np.linalg.norm(t), (1, 0, 0))*sin(a))) for a in np.linspace(0, TAU, n+1)] for c, r, t in zip(C, R, T)], m, vers='dehors' if e == 1 else None, double=e != 1)
        c, r = A_(0, 1.70, .44), .56; TU([tuple(c+r*(A_(1, 0, 0)*cos(a)+A_(0, 1, -.2)*sin(a))) for a in np.linspace(0, TAU, n+1)], .028, 'bla', 6); [LI([(s*.27, .75, 0), (s*.36, .75, 0), (s*.36, .95, 0), (s*.27, .95, 0)], .014, 'lai2', 5) for s in S2]
ROUFS = [(62.8, 75.3, 5.7, 3.0, 2), (83, 86.4, 4.6, 2.6, 1), (92.7, 124, 4.6, 2.6, 1), (131, 146, 4.6, 2.6, 1), (155, 163, 4.6, 2.6, 1)]
def pontb():
    x0, x1 = 58, 168; pas = N_(.8, 1.8)
    for a, b, c, d in ((x0, 86.8, -ZB, ZB), (92.2, x1, -ZB, ZB), (86.8, 92.2, -ZB, -3.4), (86.8, 92.2, 3.4, ZB)): plan(a, b, c, d, Y12, 'teck', pas=.55)
    for a, b, w, h, k in ROUFS: rouf(a, b, w, h, k)
    for s in S2: B('bla', x0, x1, Y12-.6, Y12+.12, s*(ZB-.06), s*(ZB+.14), .03, .8); garde([(x, Y12+.1, s*(ZB-.02)) for x in np.linspace(x0, x1, 60)], 1.02, pas=1.6)
    for x in (78.5, 102.5, 126.5, 150.5): cheminee(x)
    for s in S2:
        for i, cx in enumerate((64, 73.5, 110, 119.5, 136, 145.5)):
            with AT(cx, Y12+.95, s*11.5): canot()
            for e in (-4.55, 4.55):
                with AT(cx+e, Y12-.02, s*12.55, ry=0 if s > 0 else pi), peint(fer='bla', fen='cor2', bro='lai2', noi='gri'): bossoir()
                LI([(cx+e, Y12+2.2, s*13.85), (cx+e*.95, Y12+2.35, s*12.6), (cx+e*.9, Y12+2.05, s*11.6)], .02, 'cor2', 5); TO(cx+e*.9, Y12+2.0, s*11.55, [(0, 0), (.08, .05), (.09, .16), (0, .22)], 'tkb', 8)
        for x in (80.2, 97.9, 100.5, 105, 114.5, 118, 134.5, 140, 158):
            with AT(x, Y12, s*(4.6+.62), ry=0 if s > 0 else pi): banc12()
        for x, z, r in ((80.7, 6.4, -1.4), (91.3, 7.6, -1.2), (98.2, 7.2, -1.7), (126, 6.1, -1.5), (141, 7., -1.5), (128.8, 3.4, -1.6), (60.8, 4.2, -1.57)): ventil(x, s*z, r, 1.1)
        with AT(77.2, Y12, 0):   # la barrière des officiers
            B('tkb', -.05, .05, 1.0, 1.08, min(s*5.8, s*13.1), max(s*5.8, s*13.1), .015); [TO(0, 0, s*z, [(.05, 0), (.05, .04), (.03, .06), (.03, 1.0)], 'bla', 8) for z in (6, 9.5, 13)]; cyl((0, .5, s*5.8), (0, .5, s*13.1), .02, 'bla', 5)
            with AT(.06, .72, s*8.2, ry=pi/2): B('tkb', -.42, .42, -.26, .26, -.02, .02, .01); B('bac', -.37, .37, -.21, .21, -.03, .03, .004); [B('nr', -w, w, y-.012, y+.012, -.035, .035, .001) for y, w in ((.13, .20), (.03, .30), (-.05, .26), (-.13, .29))]
        for x, z in ((101, 8.7), (108, 8.4), (122.6, 9.)):   # les verrières des salons
            B('tkb', x-.9, x+.9, Y12, Y12+.45, s*z-.6, s*z+.6, .02); [NA([[(x-.9, Y12+.45, s*z+q*.62), (x+.9, Y12+.45, s*z+q*.62)], [(x-.9, Y12+.85, s*z), (x+.9, Y12+.85, s*z)]], 'luf', double=True) for q in S2]; [TU([(x+d, Y12+.45, s*z+q*.62), (x+d, Y12+.86, s*z)], .022, 'tkb', 5) for d in np.linspace(-.88, .88, 6) for q in S2]; cyl((x-.95, Y12+.87, s*z), (x+.95, Y12+.87, s*z), .03, 'lai2', 6)
        for x in (100, 114, 130):
            with AT(x, Y12, s*12.1, sc=.8), peint(fer='nr'): bitte()
        for x in (87.2, 121.8): [TU([(x+q*.4, Y12, s*13.0), (x+q*.4, Y12+1.9, s*12.2)], .02, 'bla', 5) for q in ()]
    [boue(x, Y12+3.4, s*4.75, s) for x in (95.5, 104.5, 121) for s in S2]
    B('bla', 57.9, 58.1, Y12-3, Y12+1.1, -ZB, ZB, .03, .8); B('tkb', 57.85, 58.15, Y12+1.1, Y12+1.18, -ZB, ZB, .02); [B('bla', a, b, Y12, Y12+2.7, s*13.4, s*15.2, .03, .7) for a, b in ((58.4, 60.8),) for s in S2]   # le front de la passerelle, ses ailerons
def boue(x, y, z, s): pass
# ================================================================== la plage avant, au couchant
def proue():
    X = [round(v, 3) for v in np.r_[np.linspace(0, 1, N_(60, 28))**1.25*38, 19.66, 22.84]]; X = sorted(set(X)); nk = N_(22, 10)
    with peint(pnt='teck'): NA([[(x, yPont(x)+.2*(1-q*q), q*max(.05, demi(x, yPont(x))-.04)) for q in np.linspace(-1, 1, 2*nk+1)] for x in X], 'teck', vers=(0, 0, 1), L=9)
    for s in S2:   # la muraille : noire, le liséré, le pavois blanc
        Xh = 38*np.linspace(0, 1, N_(50, 20))**1.35; NA([[(x, yPont(x)-d, s*(demi(x, yPont(x)-d)+.0)) for x in Xh] for d in (9, 6, 3.5, 1.3)], 'coq12', vers=(0, -s, 0), L=9); NA([[(x, yPont(x)-d, s*(demi(x, yPont(x)-d)+.012)) for x in Xh] for d in (1.3, .6, -.06)], 'bla', vers=(0, -s, 0), L=9); TU([(x, yPont(x)-1.32, s*(demi(x, yPont(x)-1.32)+.02)) for x in Xh], .05, 'or2', 6); TU([(x, yPont(x)+.03, s*(demi(x, yPont(x))+.02)) for x in Xh], .07, 'bla', 6)
    E2 = [(x, yPont(x)+.02, demi(x, yPont(x))-.10) for x in np.r_[np.arange(37.7, 1, -.7), .9, .55]]+[(.28, yPont(.28)+.02, 0)]; P = E2+[(x, y, -z) for x, y, z in E2[:-1][::-1]]; garde(P, 1.10, pas=1.4)
    for i in range(len(P)-1):   # la toile tendue à l'étrave
        if P[i][0] < 5.2 and P[i+1][0] < 5.2: a, b = P[i], P[i+1]; NA([[(p[0], p[1]+h, p[2]) for p in (a, b)] for h in (.05, .8)], 'bac', double=True)
    with peint(**{**SAIN, 'fer': 'nr', 'rou': 'nr', 'noi': 'gri', 'bro': 'lai2'}):
        yp = yPont; th = math.atan(.122)
        for s in S2:
            for x, z, f, r in ((11, 2.1, guindeau, pi if s > 0 else 2.8), (16, 4.8, cabestan, s), (31, 5.6, cabestan, .5)):
                with AT(x, yp(x)+.13, s*z, ry=r): f()
            for x in np.arange(5.6, 10.3, .96):
                with AT(x, yp(x)+.22, s*(2.1+(11-x)*.122), ry=s*th, rz=.06): chaine()
            TO(5.0, yp(5)+.14, s*2.85, [(.34, 0), (.36, .04), (.30, .16), (.22, .18), (.2, .08), (0, .06)], 'fer', 18)
            for x in (6.5, 18, 29.5):
                with AT(x, yp(x)+.04, s*(demi(x, yp(x))-1.2), ry=math.atan(-(demi(x+.1, yp(x))-demi(x-.1, yp(x)))/.2*s)): bitte()
        with AT(12.6, yp(12.6)+.17, 0, sc=.95): cabestan()
        ns = globals(); ns['grue1912'] = 1
        for s, r in ((1, -.6), (-1, .9+pi)):
            with AT(33, yp(33)+.1, s*3.6, ry=r), peint(fer='bla', rou='bla', fen='gri', bro='lai2'): grue()
    y = yPont(4.6)   # l'ancre centrale dans son puits, la grue qui la sert
    B('nr', 2.4, 6.9, y+.05, y+.14, -1.5, 1.5, .02); [B('gri', x, x+.05, y+.13, y+.17, -1.45, 1.45, .008) for x in np.arange(2.6, 6.8, .24)]; [B('bla', 2.3, 7, y, y+.42, s*1.5, s*1.62, .02, .6) for s in S2]; B('bla', 6.9, 7.02, y, y+.42, -1.6, 1.6, .02)
    with AT(3.0, y+.42, .05, ry=0, rz=pi/2, sc=.86), peint(fer='nr', noi='nr'): ancre2()
    with peint(fer='bla'): TO(8.35, yPont(8.35)+.1, 0, [(.55, 0), (.55, .08), (.36, .14), (.30, .4), (.27, 1.5), (.33, 1.55), (.33, 1.75), (.26, 1.8), (.2, 2.9), (0, 3.)], 'bla', 24); LI([(8.35, 1.7+yPont(8.35), 0), (7.2, 3.3+yPont(8.35), 0), (5.4, 4.0+yPont(8.35), 0), (4.3, 3.9+yPont(8.35), 0)], [.20, .17, .13, .09], 'bla', 10); TU([(8.35, 3.05+yPont(8.35), 0), (4.4, 4.0+yPont(8.35), 0)], .02, 'gri', 5); TU([(4.35, 3.85+yPont(8.35), 0), (4.35, y+.8, 0)], .016, 'gri', 5)
    y = yPont(23)   # l'écoutille bâchée ; le brise-lames
    with peint(rou='bla', fer='bla'): ecoutille(19.5, 23, 2, y-.02)
    NA([[(x, y+.64+.07*(1-((x-21.25)/1.8)**2)*(1-(z/2.1)**2)-(.18 if abs(z) > 2.05 or abs(x-21.25) > 1.8 else 0), z) for x in (19.4, 19.46, 20.2, 21.25, 22.3, 23.04, 23.1)] for z in (-2.14, -2.04, -1.2, 0, 1.2, 2.04, 2.14)], 'bac', double=True); [B('tkb', 19.3, 23.2, y+.66, y+.70, z-.05, z+.05, .01) for z in (-1.3, 0, 1.3)]
    for s in S2:
        A_a, A_b = (24.2, yPont(24.2)+.18, 0), (28.6, yPont(28.6), s*(demi(28.6, 14)-1.5)); n = 12; Q = [tuple(A_(*A_a)*(1-t)+A_(*A_b)*t) for t in np.linspace(0, 1, n)]; NA([[(p[0], p[1], p[2]) for p in Q], [(p[0]-.35, p[1]+.95*(1-.45*t), p[2]) for p, t in zip(Q, np.linspace(0, 1, n))]], 'bla', double=True); TU([(p[0]-.35, p[1]+.95*(1-.45*t), p[2]) for p, t in zip(Q, np.linspace(0, 1, n))], .04, 'bla', 6); [TU([(p[0]-.33, p[1]+.85*(1-.45*t), p[2]), (p[0]+.7, p[1]+.02, p[2])], .03, 'bla', 5) for p, t in list(zip(Q, np.linspace(0, 1, n)))[1::2]]
    for s in S2:
        for x, z in ((14.2, 2.6), (25.2, 5.2), (35.8, 6.6)): ventil(x, s*z, pi*.5*-1, .9, yPont(x)+.05)
    k = .035; pm = lambda h: (35.6+k*h, 14+h, .0)   # le mât de misaine : chamois, son nid-de-pie, sa cloche, ses haubans, le feu blanc
    TU([pm(h) for h in np.linspace(0, 33, N_(24, 10))], [.50-.30*h/33 for h in np.linspace(0, 33, N_(24, 10))], 'cha2', N_(20, 10)); TO(35.6, 14.1, 0, [(.9, 0), (.9, .1), (.62, .14), (.58, .5)], 'cha2', 20); [TU([tuple(A_(*pm(h))+A_((.52-.30*h/33)*cos(a), 0, (.52-.30*h/33)*sin(a))) for a in np.linspace(0, TAU, 17)], .03, 'cha2', 5) for h in np.arange(2.5, 32, 2.6)]
    with AT(pm(13)[0]-.35, 14+13, 0), peint(rou='bla', fer='bla'): nid()
    TO(pm(15)[0]-.62, 14+14.4, 0, [(.0, .20), (.05, .19), (.08, .06), (.12, 0), (.0, .02)][::-1], 'lai2', 14); boule(pm(20)[0]-.5, 0, 14+20, .16, 'lub')
    for s in S2:
        B_ = [(35.6+d, 14.15, s*(demi(35.6+d, 14)-.12)) for d in (.2, 1.0, 1.8, 2.3)]; H_ = [pm(24+.3*i) for i in range(4)]; [TU([a, b], .022, 'nr', 5) for a, b in zip(H_, B_)]
        for t in np.linspace(.03, .86, N_(44, 16)): p, q = [tuple(A_(*b)*(1-t)+A_(*a)*t) for a, b in ((H_[0], B_[0]), (H_[3], B_[3]))]; TU([p, q], .010, 'cor2', 4)
    TU([pm(30), (1.2, yPont(1.2)+.9, 0)], .024, 'nr', 5); TU([(.35, yPont(.3), 0), (.35, yPont(.3)+3.4, 0)], .035, 'bla', 6); boule(.35, 0, yPont(.3)+3.42, .06, 'or2')
    B('bla', 37.85, 38.05, 10.5, yPont(38)+.0, -13.4, 13.4, .02, .8); garde([(37.8, yPont(37.8)+.02, z) for z in np.linspace(-13, 13, 20)], 1.05, pas=1.5)
    for x in (12.8, 26.5): [boule(x+.0, -s*1.2, yPont(x)+.24, .0, 'or2') for s in ()]
def ancre2():   # l'ancre à jas articulé, couchée
    B('fer', -.17, .17, -3.3, .45, -.12, .2, .06, .5); anneau((0, .6, .06), (0, 0, 1), (0, 1, 0), .24, .07, 'fer', 18, 7); B('fer', -.95, .95, -3.6, -3.1, -.2, .3, .1, .5); cyl((-1., -3.35, .05), (1., -3.35, .05), .2, 'fer', 12)
    for s in S2:
        P = [(s*.62, -3.4, .05), (s*.80, -2.8, .10), (s*.96, -2.15, .16), (s*1.02, -1.62, .20)]; W = (.36, .34, .25, .04)
        for z in (-.09, .09): NA([[(x+e*w, y, zz+z*(1.2 if w > .1 else .3)) for e in (-1, -.4, .4, 1)] for (x, y, zz), w in zip(P, W)], 'fer', double=True)
        for e in S2: NA([[(x+e*w, y, zz+z*(1.2 if w > .1 else .3)) for z in (-.09, .09)] for (x, y, zz), w in zip(P, W)], 'fer', double=True)
def peau12():
    g = np.random.default_rng(8); n = 1024
    def tu(f, fy=None): fy = fy or f; a = g.random((fy, f)); a = np.pad(a, 3, mode='wrap'); kx, ky = n//f, n//fy; return np.array(Image.fromarray(a.astype('f4')).resize(((f+6)*kx, (fy+6)*ky), 3))[3*ky:3*ky+n, 3*kx:3*kx+n]
    hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-np.clip(k, 0, 1)[..., None])+b*np.clip(k, 0, 1)[..., None]
    def sortir(nom, C, H, f, q=86): gx, gy = np.roll(H, 1, 1)-np.roll(H, -1, 1), np.roll(H, 1, 0)-np.roll(H, -1, 0); M = np.stack([gx*f, -gy*f, np.ones_like(H)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray((np.clip(C, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(f'{MAT_}/{nom}.webp', quality=q, method=6); Image.fromarray(((M*.5+.5)*255+.5).astype('u1')).save(f'{MAT_}/{nom}_n.webp', quality=82, method=6)
    # le teck frotté : des lames de douze centimètres et demi, le brai noir entre elles, les tampons de bois
    y, x = np.mgrid[0:n, 0:n]; R = 32; h = n//R; r = y//h; dy = y % h; fil = tu(16, 512)*.6+tu(64, 512)*.4; to = g.uniform(.84, 1.14, R)[r]; te = g.random(R)[r]; C = mx(np.ones((n, n, 3))*hx('#c49a68'), hx('#a87846'), te*.7); C = mx(C, hx('#8a5c34'), np.clip((fil-.55)*3, 0, 1)*.55)*to[..., None]; bo = g.integers(0, n, R)[r]; dx = np.minimum((x-bo) % n, (bo-x) % n); jo = np.maximum(np.clip(1.6-np.minimum(dy, h-1-dy)/1.3, 0, 1), np.clip(1.2-dx/1.6, 0, 1)); ta = np.zeros((n, n))
    for q in (128, 384, 640, 896): ta = np.maximum(ta, np.clip(1.3-np.hypot((x-q-(r % 2)*64) % n-8, dy-h/2)/4.5, 0, 1))
    C = mx(C, hx('#7a4e2a'), ta*.6); C = mx(C, hx('#1c130c'), jo*.92); C *= (.92+.16*tu(8))[..., None]; sortir('teck', C, fil*1.2-jo*4+ta*.6, .22)
    # le lino à la persane de la salle à manger : deux mètres de motif, le grand médaillon étoilé, les écoinçons, les rinceaux
    N = 2048; im = Image.new('RGB', (N, N), '#5c1c16'); d = ImageDraw.Draw(im); P2 = lambda cx, cy, r, k, a0=0, r2=None: [(cx+(r if (r2 is None or i % 2 == 0) else r2)*math.cos(a0+i*TAU/k), cy+(r if (r2 is None or i % 2 == 0) else r2)*math.sin(a0+i*TAU/k)) for i in range(k)]
    for i in range(16):
        for j in range(16):
            X_, Y_ = (i+.5)*N/16, (j+.5)*N/16; c = ('#7a2a1e', '#4a1612')[(i+j) % 2]; d.polygon(P2(X_, Y_, 58, 8, .39, 40), fill=c); d.ellipse([X_-10, Y_-10, X_+10, Y_+10], fill='#b8863c')
    def med(cx, cy, s):
        for r, r2, k, c in ((760, 640, 32, '#c99a4a'), (735, 618, 32, '#1f2f4a'), (600, 500, 16, '#c99a4a'), (580, 482, 16, '#7c2418'), (420, 330, 16, '#d8b468'), (404, 316, 16, '#26402f'), (260, 170, 16, '#c99a4a'), (246, 160, 16, '#e6d2a0'), (120, 70, 12, '#7c2418')): d.polygon(P2(cx, cy, r*s, k, 0, r2*s), fill=c)
        for k in range(16):
            a = k*TAU/16+.196
            for r, q, c in ((668, 30, '#d8b468'), (668, 16, '#a03a28'), (530, 24, '#e6d2a0'), (366, 20, '#c99a4a'), (204, 15, '#26402f')): X_, Y_ = cx+r*s*math.cos(a), cy+r*s*math.sin(a); d.polygon(P2(X_, Y_, q*s, 10, a, q*s*.5), fill=c)
        for k in range(96): a = k*TAU/96; R_ = 548-22*math.cos(16*a); X_, Y_ = cx+R_*s*math.cos(a), cy+R_*s*math.sin(a); d.ellipse([X_-6*s, Y_-6*s, X_+6*s, Y_+6*s], fill='#d8b468')
    med(N/2, N/2, 1.0); [med(a, b, .60) for a in (0, N) for b in (0, N)]
    for q in (0, 1):
        for t in np.arange(0, N, 64): [d.polygon(P2(*(p if q else p[::-1]), 22, 4, 0), fill=c) for p, c in (((t+32, 0), '#c99a4a'), ((t+32, N), '#c99a4a'))]
    C = (np.asarray(im.resize((n, n), 3), float)/255)**2.2; C *= (.90+.2*tu(64))[..., None]; b = np.minimum(np.minimum(x % 512, 512-x % 512), np.minimum(y % 512, 512-y % 512)); jo = np.clip(1.5-b/1.2, 0, 1); C = mx(C, hx('#120a08'), jo*.6); sortir('lino12', C, -jo*1.5+tu(256)*.15, .12)
if 'peau12' in sys.argv: peau12(); sys.exit()
OBJ = [('sal', sal, 'epoque'), ('esc', esc, 'epoque'), ('dome', dome, 'epoque'), ('cristal', cristal, 'epoque'), ('fenetre', fenetre, 'epoque'), ('table', nappe12, 'epoque'), ('chaise', chaise, 'epoque'), ('violon', violon, 'epoque'), ('archet', archet, 'epoque'), ('pupitre', pupitre, 'epoque'), ('prom', prom, 'ponts'), ('pont', pontb, 'ponts'), ('proue', proue, 'ponts')]
if __name__ == '__main__':
    PA = [a[1:] for a in sys.argv if a.startswith('=')]; os.makedirs(OUT, exist_ok=True); TMP = lambda n: f"{OUT}/e12-{n}{'-l' if LEG else ''}.pkl"
    if 'joindre' in sys.argv:
        for f in ('epoque', 'ponts'): D0 = {n: pickle.load(open(TMP(n), 'rb')) for n, _, q in OBJ if q == f and os.path.exists(TMP(n))}; c = f"{OUT}/{f}{'-l' if LEG else ''}.bin"; D0 and (ecrire(c, D0, dict(dedans=1)), print(c, os.path.getsize(c)//1024, 'Ko', {n: len(d['T']) for n, d in D0.items()}))
        sys.exit()
    LUMI_ = {i for i, m in enumerate(MAT.values()) if m.get('k') == 6}; CH_ = (1., .74, .46)
    for n, f, _ in OBJ:
        if PA and n not in PA: continue
        rg = np.random.default_rng(sum(map(ord, n))); objet(n); G.objs[n] = []; LD[0] = N_(1.1, 3.) if n in ('sal', 'esc') else N_(1.6, 4.); F0_ = sculpt.FIN; sculpt.FIN = min(F0_, .9) if n in ('sal', 'pont', 'prom') else F0_; print('fin', F0_, sculpt.FIN); f(); sculpt.FIN = F0_; D = dict(zip('VNUMT', _maillage(n))); 'compte' in sys.argv and print(sorted(((c, list(MAT)[i]) for i, c in enumerate(np.bincount(D['M'][D['T'][:, 0]]))), reverse=True)[:7]); print(n, len(D['T']), len(D['V']), round(time.time()-t0), 's', flush=True)
        if 'compte' in sys.argv: continue
        scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 5; c_.diffuse_bounces = 4; li = lambda x, y, z, E, r=.12, c=CH_: lampe((x, -z, y), E, c, r)
        def autres(L):   # les meubles, présents pour leur ombre
            for q, P in L:
                objet(q); G.objs[q] = []; dict(table=nappe12, chaise=chaise)[q](); v, dv = poser(q)
                for i, (x, y, z, ry) in enumerate(P): w = v if i == 0 else bpy.data.objects.new(q, v.data); w.location = (x, -z, y); w.rotation_euler = (0, 0, ry); i and bpy.context.scene.collection.objects.link(w)
        SOL = A_(-1, .24, .42)   # vers le soleil (repère du jeu) : devant la proue, à peine sur tribord
        def soleil(E, c=(1., .60, .30)):
            from mathutils import Vector
            l = bpy.data.lights.new('so', 'SUN'); l.energy = E; l.color = c; l.angle = .02; q = bpy.data.objects.new('so', l); q.rotation_euler = Vector((-SOL[0], SOL[2], -SOL[1])).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(q)
        if n == 'sal':
            fond((1., .80, .58), .10); [li(x, y, z, E*2.0, .16) for x, y, z, E in LAMPES]; autres([('table', [(x, 8.2, z, 0) for x, z in TABL]), ('chaise', [(x, 8.2, z, r) for x, z, r in CHAISES()])]); [li(x, 9.35, z, 2.2, .08, (1., .62, .42)) for x, z in TABL]; [surface((x, -s*10.8, 9.6), (x, 0, 8.8), 1.1, 1.4, 9, (1., .84, .58)) for x in np.arange(83.5, 111, 3) for s in S2]
        elif n == 'esc': fond((1., .86, .68), .10); [li(x, y, z, E*1.5, .3) for x, y, z, E in LAMPES12]; surface((89.5, 0, 21.4), (89.5, 0, 10), 4, 5.5, 330, (1., .95, .84)); [li(92.7, 10.35, z, 9, .06, (1., .66, .34)) for z in (-1.62, 1.62)]; li(97, 10, 0, 40, .5)
        elif n in ('prom', 'pont', 'proue'): fond((.62, .66, .92), .62); soleil(4.2); n == 'prom' and [li(*q, .1) for q in LAMPES_P]
        else: fond((1., .82, .62), .55 if n != 'dome' else .8); surface((-.6, -1.4, 2.6), (0, 0, .4), 1.6, 1.6, 40, CH_) if n != 'dome' else 0; n == 'table' and li(0, .94, 0, .5, .05, (1., .55, .38)); n == 'fenetre' and surface((0, -2.4, .8), (0, 0, 0), 1.6, 1.6, 60, CH_)
        c = cuire(o, SPP); L = remplir(D, lisse(D, c, r=.06 if n in ('violon', 'archet', 'pupitre', 'table', 'chaise', 'cristal', 'fenetre') else .16)); k = np.isin(D['M'], list(LUMI_)); L[k] = 1.; D['L'] = L; D['J'] = L*0; print(n, np.percentile(L[~k].mean(1), [2, 25, 50, 75, 98]).round(2), round(time.time()-t0), 's', flush=True); pickle.dump(D, open(TMP(n), 'wb'))

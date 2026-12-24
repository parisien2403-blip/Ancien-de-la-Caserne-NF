# Les bateaux de la Seine, vers 1990 : bateau-mouche, bateau à verrière, péniche Freycinet, remorqueur, canot d'acajou, vedette, péniche habitée, bateau-restaurant ; deux finesses (près / loin « _l »)
#   python bateaux.py <dossier> [échantillons] [leger|compte]     Repère : l'avant vers +x, la rive droite du bateau vers -y, z = 0 à la ligne de flottaison
#   chaque bateau : « nom » (la coque, le pont), « nom_i » (l'intérieur et les feux, éclairés le soir), « nom_v » (les vitres)
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
for n, c in (('coqueb', '#eef0ee'), ('coquen', '#1c1f22'), ('coquem', '#1c2f55'), ('coqueg', '#27433a'), ('carene', '#6a231d'), ('carenen', '#17191b'), ('orange', '#e2601f'), ('orangef', '#b84714'), ('bleus', '#28508a'), ('bleuf', '#1c3a68'), ('pontg', '#8e938f'), ('pontb', '#a8835a'), ('pontf', '#86643f'), ('acajou', '#7c331a'), ('acajouf', '#5a2210'), ('vernis', '#a3602c'), ('chrome', '#cfd4d8'), ('acier', '#8b9196'), ('rouille', '#7d4326'), ('sable', '#d8b878'), ('sablef', '#bf9c5e'), ('caout', '#202122'), ('corde', '#c9b283'), ('nappe', '#f6f3ea'), ('cuirc', '#efe3c8'), ('rougev', '#b3261f'), ('bleuv', '#24408c'), ('blancv', '#f3f3f0'), ('jaune', '#e3b53a'), ('toile', '#e9e2cd'), ('feuv', '#2fae5a'), ('feur', '#e0342a'), ('flamme', '#ffd98a'), ('laine', '#c94f3a'), ('email2', '#e8ecec'), ('grisb', '#59636c'), ('voilure', '#f4efe0'), ('verrev', '#cfe0e4')): mat(n, c)
N = lambda n: n+('_l' if LOIN else '')
F_ = lambda a, b: a if not LOIN and not MOB else b
def bx(x0, x1, y0, y1, z0, z1, m, b=.008, L=None):
    if LOIN: G.add([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [np.array([[0, 4, 5, 1], [4, 6, 7, 5], [2, 0, 1, 3], [1, 5, 7, 3], [0, 2, 6, 4], [2, 3, 7, 6]])], m, L=L or 9, ang=20, dehors=True)
    else: _bx(x0, x1, y0, y1, z0, z1, m, b, L)
def bxs(x0, x1, y0, y1, z0, z1, m, b=.008, L=None): [bx(x0, x1, *sorted((s*y0, s*y1)), z0, z1, m, b, L) for s in S2]
def plan(pts, m, vers=None): G.add([tuple(p) for p in pts], [np.arange(len(pts))[None]], m, L=9)
tb = lambda P, r, m, k=5: tube(P, r, m, k if not LOIN else 3, L=9)
# ------------------------------------------------------------------ la coque
class Coque:
    """coque : le tracé du pont (f), la tonture (zd), l'étrave élancée (rake), le dévers (fl) ; bandes = [(hauteur 0..1 basse, haute, matière)]"""
    def __init__(s, L, B, zd, bandes, ub=.42, pb=(1.9, .75), us=-.62, ps=(2.6, .55), rake=1.1, rakes=.35, fl=.42, zb=-.55, bord=.16, m_int=None, liston='caout', n=26):
        s.L, s.B, s.zd, s.ub, s.pb, s.us, s.ps, s.rake, s.rakes, s.fl, s.zb = L, B, zd, ub, pb, us, ps, rake, rakes, fl, zb
        n = n if not LOIN else 12; U = np.unique(np.r_[np.linspace(-1, us, F_(8, 5) if not LOIN else 4), np.linspace(us, ub, max(3, n//3)), 1-(1-ub)*np.linspace(1, 0, F_(13, 8) if not LOIN else 6)**1.5]); s.U = U
        for sg in S2:
            for a, b, m in bandes:
                T = np.linspace(a, b, max(2, int((b-a)*F_(7, 4))+1) if not LOIN else 2); nappe([[s.p(u, t, sg) for u in U] for t in T], m, vers=(0, sg, 0), L=1.1)
            if m_int:   # le pavois, vu du pont
                nappe([[s.p(u, 1, sg) for u in U], [s.p(u, 1, sg, .07) for u in U]], bandes[-1][2], vers=(0, 0, 1), L=9); nappe([[s.p(u, 1, sg, .07) for u in U], [s.p(u, 1, sg, .07, -bord) for u in U]], m_int, vers=(0, -sg, 0), L=9)
            if liston and not LOIN: tb([s.p(u, .80, sg, -.02) for u in U], .045, liston, 6)
        s.bord = bord
    def f(s, u):
        u = min(1., max(-1., u))
        if u > s.ub: return max(0, 1-((u-s.ub)/(1-s.ub))**s.pb[0])**s.pb[1]
        if u < s.us: return .55+.45*max(0, 1-((s.us-u)/(1+s.us))**s.ps[0])**s.ps[1] if s.ps[1] < 9 else 1
        return 1
    def p(s, u, t, sg, ins=0, dz=0):
        u = min(1., max(-1., u)); k = max(0, (u-s.ub)/(1-s.ub)); q = max(0, (s.us-u)/(1+s.us)); y = max(0., s.B/2*s.f(u)*(1-(1-t)**1.6*(s.fl*(.18+.82*k+.4*q)))-ins); zt = s.zd(u); x = u*s.L/2-s.rake*(1-t)*k**1.5+s.rakes*(1-t)*q-ins*k*1.2+ins*q*.6
        return (x, sg*y, s.zb+(zt-s.zb)*t+dz)
    def tableau(s, m, t0=0):   # l'arrière, fermé
        T = np.linspace(t0, 1, 5 if not LOIN else 2); nappe([[s.p(-1, t, e) for e in (-1, 1)] for t in T], m, vers=(-1, 0, 0), L=9)
    def pont(s, m, z=None, lames=None):
        dz = -s.bord; nappe([[(lambda q: (q[0], q[1], q[2] if z is None else z))(s.p(u, 1, sg, .06, dz)) for u in s.U] for sg in S2], m, vers=(0, 0, 1), L=2.2)
        if lames and not LOIN and not MOB:   # les joints du bordé de pont
            for y in np.arange(-s.B/2+.25, s.B/2-.2, lames): U = [u for u in s.U if s.B/2*s.f(u)-.12 > abs(y)]; len(U) > 1 and nappe([[(s.p(u, 1, 1, 0, dz)[0], y+e, s.zd(u)-s.bord+.004) for u in U] for e in (-.007, .007)], 'pontf', vers=(0, 0, 1), L=9)
    def rive(s, u, sg=1, ins=.05, dz=0): return s.p(u, 1, sg, ins, dz)
# ------------------------------------------------------------------ l'accastillage
def bouee(x, y, z, sg=1, r=.27, ax='y'):
    if LOIN: lathe_y(x, y, z, r, 'orange'); return
    n = 16; P = [(x+r*math.cos(t), y, z+r*math.sin(t)) if ax == 'y' else (x, y+r*math.cos(t), z+r*math.sin(t)) for t in np.linspace(0, 2*pi, n+1)]; tb(P, .062, 'orange', 7)
    for a in range(4): q = a*4+2; tb(P[q-1:q+1], .066, 'blancv', 7)
def lathe_y(x, y, z, r, m): G.add([(x+r*math.cos(t), y, z+r*math.sin(t)) for t in np.arange(8)*pi/4]+[(x, y, z)], [np.array([[i, (i+1) % 8, 8] for i in range(8)])], m, L=9)
def drapeau(x, y, z, h=1.3, sg=-1, w=.72):   # le pavillon français, qui flotte vers l'arrière
    tb([(x, y, z), (x+sg*.10, y, z+h)], .016, 'chrome' if not LOIN else 'coqueb'); boule(x+sg*.10, y, z+h+.02, .03, 'or', nu=7, nv=5)
    for k, m in enumerate(('bleuv', 'blancv', 'rougev')):
        T = np.linspace(k/3, (k+1)/3, 5 if not LOIN else 2); nappe([[(x+sg*(.10+t*w), y+.06*math.sin(t*7)*t**.5, z+h-.04-e*w*.64-.07*t) for t in T] for e in (0, .5, 1)], m, L=9)
def bitte(x, y, z, r=.055): [lathe(x+d, y, z, [(r*1.6, 0), (r, .03), (r, .19), (r*1.5, .22), (r*1.35, .26), (0, .27)], 'acier', 9 if not LOIN else 6, L=9) for d in (-.13, .13)]; LOIN or bx(x-.26, x+.26, y-.10, y+.10, z, z+.02, 'acier', .006)
def rouleau(x, y, z, r=.24):   # un cordage lové
    if LOIN: return
    tb([(x+(r-.012*(a/6.28))*math.cos(a), y+(r-.012*(a/6.28))*math.sin(a), z+.03+.045*(a//6.283)*.9) for a in np.linspace(0, 6.283*3.9, F_(48, 28))], .026, 'corde', 5)
def pneu(x, y, z, sg, r=.30):   # un vieux pneu en défense, pendu à sa corde
    if LOIN: return
    tb([(x+r*math.cos(t), y+sg*.08, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, F_(17, 11))], .095, 'caout', F_(8, 6)); tb([(x, y+sg*.08, z+r), (x, y-sg*.02, z+r+.45)], .012, 'corde', 4)
def ballon(x, y, z, sg): LOIN or (boule(x, y+sg*.12, z, .13, 'blancv', (1, 1, 2.0), 8, 7), tb([(x, y+sg*.12, z+.25), (x, y, z+.55)], .010, 'corde', 4))
def ancre(x, y, z, sc=1.):
    if LOIN: return
    with G.at(x, y, z, sc=sc): tb([(0, 0, 0), (0, 0, .62)], .028, 'coquen', 6); tb([(-.20, 0, .50), (.20, 0, .50)], .020, 'coquen', 5); tb([(.07*math.cos(t), 0, .68+.07*math.sin(t)) for t in np.linspace(0, 2*pi, 11)], .015, 'coquen', 5); lisr([(-.27, 0, .22), (-.20, 0, .04), (0, 0, -.03), (.20, 0, .04), (.27, 0, .22)], [.012, .030, .036, .030, .012], 'coquen', 6, 4)
def garde(P, h=.95, m='coqueb', pas=1.1, n=2, r=.018):   # un garde-corps le long d'une ligne
    P = [np.array(p, float) for p in P]; L_ = np.r_[0, np.cumsum([np.linalg.norm(b-a) for a, b in zip(P, P[1:])])]; at = lambda l: np.array([np.interp(l, L_, [p[k] for p in P]) for k in range(3)])
    for i in range(1, n+1): z = h*i/n; tb([p+(0, 0, z) for p in P], r if i == n else r*.6, m, 6)
    k = max(1, round(L_[-1]/(pas if not LOIN else pas*2))); [tb([at(L_[-1]*i/k), at(L_[-1]*i/k)+(0, 0, h)], r*.8, m, 5) for i in range(k+1)]
def plante(x, y, z, k=0, r=.16):   # un pot de fleurs
    lathe(x, y, z, [(r*.55, 0), (r*.8, r*1.3), (r*.92, r*1.3), (r*.92, r*1.55), (0, r*1.45)], 'pot', 9 if not LOIN else 6, L=9); q = np.random.default_rng(int(abs(x*97+y*31+k*7)))
    if LOIN: boule(x, y, z+r*2.4, r*1.2, 'feuille', nu=6, nv=4); return
    for i in range(F_(11, 7)): a = q.uniform(0, 6.28); feuille((x, y, z+r*1.4), (math.cos(a)*.9, math.sin(a)*.9, q.uniform(.7, 2.2)), r*q.uniform(1.4, 2.2), r*.75, 'feuille' if i % 3 else 'feuille2')
    for i in range(7): a = q.uniform(0, 6.28); e = q.uniform(.2, 1.15)*r; boule(x+e*math.cos(a), y+e*math.sin(a), z+r*q.uniform(2.1, 3.3), r*.24, ('gera', 'jaune', 'gera2', 'blancv')[k % 4], nu=6, nv=4)
def velo(x, y, z, sg=1, m='coqueg'):
    if LOIN: return
    for d in (-.52, .52): tb([(x+d+.32*math.cos(t), y, z+.34+.32*math.sin(t)) for t in np.linspace(0, 2*pi, F_(21, 13))], .016, 'caout', 5); [tb([(x+d-.31*math.cos(a), y, z+.34-.31*math.sin(a)), (x+d+.31*math.cos(a), y, z+.34+.31*math.sin(a))], .003, 'chrome', 3) for a in np.arange(5)*pi/5]
    A, B_, C, D, E = (x-.52, y, z+.34), (x-.08, y, z+.32), (x-.20, y, z+.80), (x+.38, y, z+.82), (x+.52, y, z+.34)
    for p, q in ((A, B_), (A, C), (B_, C), (C, D), (B_, D), (D, E)): tb([p, q], .015, m, 5)
    tb([D, (x+.36, y, z+.98)], .012, 'chrome', 5); lisr([(x+.22, y-.24, z+.97), (x+.36, y-.12, z+1.0), (x+.36, y+.12, z+1.0), (x+.22, y+.24, z+.97)], .011, 'chrome', 5, 4); boule(x-.21, y, z+.86, .10, 'caout', (1.2, .7, .4), 8, 5); lathe(x-.08, y, z+.30, [(.02, 0), (.02, .04)], 'chrome', 8, L=9)
def barre(x, y, z, r=.28, m='vernis'):   # la roue du gouvernail
    if LOIN: return
    tb([(x, y+r*math.cos(t), z+r*math.sin(t)) for t in np.linspace(0, 2*pi, 17)], .018, m, 6); [tb([(x, y, z), (x, y+1.28*r*math.cos(a), z+1.28*r*math.sin(a))], .011, m, 5) for a in np.arange(8)*pi/4]; boule(x, y, z, .04, 'laiton', nu=8, nv=5)
def feux(x, y, z, sg): boule(x, y, z, .055, 'feuv' if sg < 0 else 'feur', nu=7, nv=5)   # tribord vert (-y), bâbord rouge
def cabine(x0, x1, w, z0, z1, m, baies, mv='chrome', zv=(.45, .88), toit='coqueb', deb=.14, av=.0, inter='creme'):
    """une cabine : l'allège, les montants, le bandeau, le toit bombé ; baies = [(face, a, b)] : 'c' côtés (en x), 'v' avant, 'r' arrière (en y) ; av : l'avant incliné"""
    h = z1-z0; za, zb = z0+h*zv[0], z0+h*zv[1]
    def pan(P, D, vers, ouv):   # un pan de mur percé
        P, D = np.array(P, float), np.array(D, float); l = np.linalg.norm(D); D /= l; e = lambda a, z: tuple(P+D*a*(1-av*(z-z0)/h/l if vers[1] else 1)+np.array([-av*(z-z0)/h if vers[0] > 0 else 0, 0, z])); q = lambda a, b, c, d, mm=m: nappe([[e(a, c), e(b, c)], [e(a, d), e(b, d)]], mm, vers=vers, L=1.2)
        a = 0
        if not ouv: q(0, l, z0, z1); return
        q(0, l, z0, za); q(0, l, zb, z1)
        for o0, o1 in ouv+[(l, l)]: o0 > a+1e-3 and q(a, o0, za, zb); a = o1
        for o0, o1 in ouv:
            if not LOIN: R = [e(o0, za), e(o1, za), e(o1, zb), e(o0, zb)]; nn = np.array(vers)*.012; tb([tuple(np.array(r)+nn) for r in R+[R[0]]], .022, mv, 5)
            VIT.append([e(o0, za), e(o1, za), e(o1, zb), e(o0, zb)])
    C = [(a-x0, b-x0) for f_, a, b in baies if f_ == 'c']; V = [(a+w/2, b+w/2) for f_, a, b in baies if f_ == 'v']; R = [(a+w/2, b+w/2) for f_, a, b in baies if f_ == 'r']
    for s in S2: pan((x0, s*w/2, 0), (x1-x0, 0, 0), (0, s, 0), C)
    pan((x1, -w/2, 0), (0, w, 0), (1, 0, 0), V); pan((x0, -w/2, 0), (0, w, 0), (-1, 0, 0), R)
    toitb(x0-deb, x1+deb-av, w+2*deb, z1, .07, .10, toit)
def toitb(x0, x1, w, z, ep=.07, fl=.12, m='coqueb', n=7):   # un toit bombé et sa tranche
    n = n if not LOIN else 3; Y = np.linspace(-1, 1, n); nappe([[(x, y*w/2, z+ep+fl*(1-y*y)) for y in Y] for x in (x0, x1)], m, vers=(0, 0, 1), L=2); nappe([[(x, y*w/2, z) for y in (-1, 1)] for x in (x0, x1)], m, vers=(0, 0, -1), L=2)
    for s in S2: nappe([[(x, s*w/2, zz) for x in (x0, x1)] for zz in (z, z+ep)], m, vers=(0, s, 0), L=2)
    for x, v in ((x0, -1), (x1, 1)): G.add([(x, y*w/2, z+ep+fl*(1-y*y)) for y in Y]+[(x, w/2, z), (x, -w/2, z)], [np.arange(n+2)[None]], m, L=9)
VIT = []
def vitres(nom):   # toutes les vitres mises de côté, en un seul morceau
    G.objet(N('verre_'+nom))
    for p in VIT: plan(p, 'miroir')
    VIT.clear()
def hublot(x, y, z, sg, r=.17):
    if LOIN: return
    tb([(x+r*math.cos(t), y+sg*.015, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, 15)], .026, 'laiton', 6)
def disque(x, y, z, r, m, n=12): G.add([(x+r*math.cos(t), y, z+r*math.sin(t)) for t in np.arange(n)*2*pi/n], [np.arange(n)[None]], m, L=9)
def siege(x, y, z, m, mf, sens=1):   # un siège moulé
    if LOIN: return
    P = [(.20, .40), (.04, .41), (-.12, .39), (-.20, .44), (-.25, .62), (-.29, .80)]; nappe([[(x+sens*a, y+q*.215, z+b+.018*q*q) for q in (-1, 0, 1)] for a, b in P], m, L=9); tb([(x, y, z), (x, y, z+.40)], .022, 'acier', 4)
def rangees(X, Y, z, m, mf):
    for x in X:
        for y0, y1 in Y:
            if LOIN: bx(x-.24, x+.18, y0, y1, z+.32, z+.42, m); bx(x-.30, x-.22, y0, y1, z+.40, z+.80, m); continue
            n = round((y1-y0)/.47); [siege(x, y0+(i+.5)*(y1-y0)/n, z, m, mf) for i in range(n)]
# ------------------------------------------------------------------ les bateaux
def mouche():
    G.objet(N('mouche')); B = 5.; zd = lambda u: 1.12+.42*max(0, (u-.45)/.55)**2+.05*max(0, -u-.7)
    C = Coque(29, B, zd, [(0, .36, 'carene'), (.36, .43, 'carenen'), (.43, .80, 'coqueb'), (.80, .87, 'orange'), (.87, 1, 'coqueb')], m_int='coqueb'); C.tableau('coqueb'); C.pont('pontg'); zp = .96
    X0, X1, w = -12.0, 7.6, B-.62; ZP = 2.72   # le salon vitré ; le pont supérieur
    for s in S2:
        nappe([[(x, s*w/2, z) for x in (X0, X1)] for z in (zp, 1.42)], 'coqueb', vers=(0, s, 0), L=2); nappe([[(x, s*w/2, z) for x in (X0, X1)] for z in (2.50, ZP)], 'coqueb', vers=(0, s, 0), L=2)
        n = 14; pas = (X1-X0)/n
        for i in range(n+1): bx(X0+i*pas-.04, X0+i*pas+.04, *sorted((s*(w/2-.03), s*(w/2+.02))), 1.42, 2.50, 'coqueb', .01)
        for i in range(n): VIT.append([(X0+i*pas, s*w/2, 1.42), (X0+(i+1)*pas, s*w/2, 1.42), (X0+(i+1)*pas, s*w/2, 2.50), (X0+i*pas, s*w/2, 2.50)])
        if not LOIN: tb([(X0, s*(w/2+.025), 1.42), (X1, s*(w/2+.025), 1.42)], .022, 'chrome'); tb([(X0, s*(w/2+.025), 2.50), (X1, s*(w/2+.025), 2.50)], .018, 'chrome')
        # la porte d'embarquement
        LOIN or (bx(-4.62, -3.38, *sorted((s*(w/2-.02), s*(w/2+.05))), zp, 2.56, 'coqueb', .02), bx(-4.48, -4.03, *sorted((s*(w/2+.03), s*(w/2+.065))), 1.10, 2.42, 'miroir', .01), bx(-3.97, -3.52, *sorted((s*(w/2+.03), s*(w/2+.065))), 1.10, 2.42, 'miroir', .01), [tb([(x, s*(w/2+.10), 1.55), (x, s*(w/2+.10), 1.95)], .014, 'laiton') for x in (-4.07, -3.93)])
        [bouee(x, s*(B/2-.12) if False else s*(w/2+.10), 1.72 if False else 1.18, s, .20) for x in (-9.4, -1.0, 5.4)]
    for x, v in ((X0, -1), (X1, 1)): nappe([[(x, y, z) for y in (-w/2, w/2)] for z in (zp, 1.42)], 'coqueb', vers=(v, 0, 0), L=2); nappe([[(x, y, z) for y in (-w/2, w/2)] for z in (2.5, ZP)], 'coqueb', vers=(v, 0, 0), L=2); [bx(x-.04, x+.04, y-.04, y+.04, 1.42, 2.5, 'coqueb') for y in np.linspace(-w/2, w/2, 5)]; VIT.append([(x, -w/2, 1.42), (x, w/2, 1.42), (x, w/2, 2.5), (x, -w/2, 2.5)])
    bx(X0-.25, X1+.35, -w/2-.16, w/2+.16, ZP, ZP+.10, 'coqueb', .03, L=2); bx(X0-.2, X1+.3, -w/2-.10, w/2+.10, ZP+.10, ZP+.115, 'pontg', .004, L=2); z = ZP+.115
    for s in S2: LOIN or tb([(X0-.25, s*(w/2+.17), ZP+.05), (X1+.35, s*(w/2+.17), ZP+.05)], .030, 'orange', 6)
    rangees(np.arange(X0+1.6, X1-.6, .92), ((-2.0, -.42), (.42, 2.0)), z, 'orange', 'orangef')
    y = w/2+.08; garde([(X0+.75, -y, z), (X1+.27, -y, z), (X1+.27, y, z), (X0+.75, y, z)], .88, pas=1.2, n=3)
    garde([(X0-.15, -y, z), (X0-.15, .3, z)], .88, pas=.8, n=3)
    # les projecteurs qui, le soir, éclairent les façades
    for s in S2:
        for x in (-7.5, -2.5, 2.5):
            if LOIN: continue
            for d in (-.24, .24): bx(x+d-.19, x+d+.19, *sorted((s*(w/2+.22), s*(w/2+.40))), 2.36, 2.66, 'grisb', .03)
            tb([(x-.45, s*(w/2+.20), 2.60), (x+.45, s*(w/2+.20), 2.60)], .02, 'acier')
    # l'escalier de la plage arrière
    for i in range(9 if not LOIN else 4): k = 9 if not LOIN else 4; bx(X0-1.75+i*1.6/k, X0-1.75+(i+1)*1.6/k+.04, .55, 1.45, zp+(i+1)*(z-zp)/k-.04, zp+(i+1)*(z-zp)/k, 'acier', .005)
    for q in (.52, 1.48): tb([(X0-1.8, q, zp), (X0-.15, q, z)], .035, 'coqueb'); tb([(X0-1.8, q, zp), (X0-1.8, q, zp+.9), (X0-.15, q, z+.88)], .018, 'coqueb')
    # le poste de pilotage
    cabine(8.35, 10.3, 2.5, zp, 2.72, 'coqueb', [('c', 8.55, 9.2), ('c', 9.3, 9.95), ('v', -1.12, -.40), ('v', -.34, .34), ('v', .40, 1.12), ('r', -.9, .9)], 'grisb', (.48, .90), av=.28)
    LOIN or (tb([(8.7, 0, 2.86), (8.7, 0, 3.75)], .028, 'coqueb'), bx(8.62, 8.78, -.42, .42, 3.45, 3.53, 'coqueb', .02), boule(8.7, 0, 3.8, .05, 'lampe'), [lathe(9.4, e, 2.90, [(.03, 0), (.035, .06), (.09, .12), (.09, .16), (0, .17)], 'laiton', 9, L=9) for e in (-.5, .5)])
    # l'avant et l'arrière
    U = [u for u in C.U if u > .74]; q = .20; garde([C.rive(u, 1, q, -.02) for u in U]+[C.rive(u, -1, q, -.02) for u in U[::-1]], .62, pas=.9, n=2); U = [u for u in C.U if u < -.83][::-1]; garde([C.rive(u, 1, q, -.02) for u in U]+[C.rive(u, -1, q, -.02) for u in U[::-1]], .78, pas=.9, n=2)
    [bitte(x, s*e, zp+dz) for x, e, dz in ((11.2, .95, .10), (-13.1, 1.55, 0)) for s in S2]; rouleau(11.9, .1, zp+.14); rouleau(-12.9, -.7, zp); LOIN or (lathe(11.05, 0, zp+.06, [(.16, 0), (.10, .08), (.10, .26), (.17, .32), (0, .34)], 'acier', 10, L=9))
    [ballon(x, s*B/2, .55, s) for x in (-10.4, -6.2, 0.6, 6.0) for s in S2]; [feux(9.3, s*1.30, 2.60, s) for s in S2]; drapeau(-14.15, 0, 1.1, 1.5, -1, .95)
    G.objet(N('i_mouche')); nappe([[(x, y, zp+.02) for x in (X0+.02, X1-.02)] for y in (-w/2+.03, w/2-.03)], 'pontb', vers=(0, 0, 1), L=2); nappe([[(x, y, ZP-.03) for x in (X0+.02, X1-.02)] for y in (-w/2+.03, w/2-.03)], 'creme', vers=(0, 0, -1), L=2)
    for i, x in enumerate(np.arange(X0+1.2, X1-.7, 1.4)):
        for s in S2:
            bx(x-.33, x+.33, *sorted((s*.62, s*2.05)), zp+.72, zp+.755, 'creme', .008); bxs(x+.44, x+.80, .62, 2.05, zp+.36, zp+.46, 'orangef', .02); bxs(x+.74, x+.84, .62, 2.05, zp+.40, zp+.98, 'orange', .03)
            LOIN or tb([(x, s*1.3, zp), (x, s*1.3, zp+.72)], .03, 'chrome'); boule(x, s*1.3, ZP-.06, .10, 'lampe', (1, 1, .5), 8, 5)
    if not LOIN:
        for s in S2:
            for x in (-7.5, -2.5, 2.5): [disque(x+d, s*(w/2+.405), 2.51, .12, 'lampe') for d in (-.24, .24)]
    barre(9.7, .0, 1.95); bx(9.72, 9.95, -.8, .8, zp, 1.72, 'chene'); siege(9.0, 0, zp, 'orangef', 'orange'); vitres('mouche')
def verriere():
    G.objet(N('verriere')); B = 4.9; zd = lambda u: 1.05+.35*max(0, (u-.4)/.6)**2
    C = Coque(26, B, zd, [(0, .36, 'carenen'), (.36, .74, 'coqueb'), (.74, .90, 'bleus'), (.90, 1, 'coqueb')], rake=1.8, m_int='coqueb'); C.tableau('coqueb'); C.pont('pontb', lames=.16); zp = .89; X0, X1 = -8.2, 7.2; w = B-.5; H = 2.05
    arc = lambda x, a, k=1.: (x, w/2*np.sign(math.cos(a))*abs(math.cos(a))**.55, zp+.42+H*k*max(0, math.sin(a))**.8); A = np.linspace(0, pi, 15 if not LOIN else 7)
    for s in S2: bx(X0, X1, *sorted((s*(w/2-.05), s*(w/2+.05))), zp, zp+.44, 'coqueb', .02, L=2); LOIN or tb([(X0, s*(w/2+.05), zp+.44), (X1, s*(w/2+.05), zp+.44)], .025, 'chrome')
    n = 11; Xs = np.linspace(X0, X1, n+1)
    for x in Xs: tb([arc(x, a) for a in A], .035 if not LOIN else .05, 'coqueb', 6)
    LOIN or [tb([arc(X0, a), arc(X1, a)], .020, 'coqueb', 5) for a in (.62, 1.15, pi-1.15, pi-.62)]
    G.objet(N('verre_verriere')); nappe([[arc(x, a) for a in A] for x in (Xs if not LOIN else (X0, X1))], 'miroir', L=9)
    nez = [[(lambda p: (p[0]+t*3.0*(1-.35*abs(math.cos(a))**3), p[1]*(1-.30*t**2), zp+.42+(p[2]-zp-.42)*(1-t**1.6)))(arc(X1, a)) for a in A] for t in np.linspace(0, 1, 6 if not LOIN else 3)]; nappe(nez, 'miroir', L=9)
    G.objet(N('verriere'))
    for j in (2, 4) if not LOIN else (): tb(nez[j], .026, 'coqueb', 5)
    for i in ((3, 7, 11) if not LOIN else ()): tb([r[i] for r in nez], .028, 'coqueb', 5)
    tb(nez[-1], .045, 'coqueb', 6); nappe([nez[-1], [(x, y, zp) for x, y, z in nez[-1]]], 'coqueb', vers=(1, 0, 0), L=9)
    # le pont arrière, à ciel ouvert
    rangees((-11.0, -10.1, -9.2), ((-1.9, -.4), (.4, 1.9)), zp, 'bleus', 'bleuf'); U = [u for u in C.U if u < -.64][::-1]; garde([C.rive(u, 1, .1, -.03) for u in U]+[C.rive(u, -1, .1, -.03) for u in U[::-1]], .80, pas=.95, n=2); U = [u for u in C.U if u > .80]; garde([C.rive(u, 1, .2, -.03) for u in U]+[C.rive(u, -1, .2, -.03) for u in U[::-1]], .55, pas=.9, n=2)
    [bitte(x, s*e, zp+dz) for x, e, dz in ((10.8, .75, .12), (-12.1, 1.35, 0)) for s in S2]; rouleau(11.3, 0, zp+.16); [bouee(-8.35, y, 1.75, 1, .26, 'x') for y in (-1.5, 1.5)]; [ballon(x, s*B/2, .5, s) for x in (-7, 0, 6) for s in S2]; [feux(8.6, s*(w/2+.06), 1.42, s) for s in S2]; drapeau(-12.75, 0, 1.0, 1.35, -1, .85)
    G.objet(N('i_verriere')); rangees(np.arange(X0+.9, X1-.2, .95), ((-1.95, -.42), (.42, 1.95)), zp, 'bleus', 'bleuf'); bx(7.9, 8.35, -.75, .75, zp, zp+.85, 'creme', .04); barre(7.8, 0, zp+1.0, .20, 'grisb'); siege(7.3, 0, zp, 'cuirc', 'cuirc')
    for x in Xs[::2]: [boule(*(lambda p: (p[0], p[1]*.93, p[2]-.06))(arc(x, a)), .055, 'lampe', nu=7, nv=5) for a in (.75, pi/2, pi-.75)]
    if LOIN: nappe([[(x, y, zp+.03) for x in (X0, X1)] for y in (-w/2, w/2)], 'pontb', vers=(0, 0, 1), L=9)
def freycinet():
    G.objet(N('freycinet')); B = 5.05; zd = lambda u: 1.0+.55*max(0, (u-.70)/.30)**2+.30*max(0, (-u-.62)/.38)**2
    C = Coque(38.5, B, zd, [(0, .42, 'rouille'), (.42, .86, 'coquen'), (.86, 1, 'coqueb')], ub=.80, pb=(2.6, .42), us=-.80, ps=(2.6, .45), rake=.35, rakes=.5, fl=.14, bord=.10, m_int='coqueb', n=30); C.tableau('coquen'); C.pont('acier'); zp = .92
    for s in S2: LOIN or [tb([C.p(u, t, s, -.03) for u in np.linspace(-.9, .86, 14)], .05, 'coquen', 5) for t in (.62, .985)]
    X0, X1, w = -10.6, 14.2, 4.1   # la cale et ses hiloires
    for s in S2:
        bx(X0, X1, *sorted((s*(w/2-.04), s*(w/2+.04))), .85, 1.62, 'grisb', .02, L=2); bx(X0-.05, X1+.05, *sorted((s*(w/2-.07), s*(w/2+.09))), 1.60, 1.68, 'coqueb', .02, L=2)
        LOIN or [bx(x-.03, x+.03, *sorted((s*(w/2+.03), s*(w/2+.13))), .9, 1.60, 'grisb', .01) for x in np.arange(X0+.6, X1, 1.55)]
    for x in (X0, X1): bx(x-.05, x+.05, -w/2, w/2, .85, 1.66, 'grisb', .02, L=2)
    # l'avant : guindeau, ancres, mât de charge rabattu, bittes
    lathe(16.3, 0, 1.0, [(.30, 0), (.30, .05), (.12, .08), (.12, .42), (.24, .47), (.24, .53), (0, .55)], 'coquen', 12 if not LOIN else 6, L=9); [bitte(x, s*1.7, z, .075) for x, z in ((15.6, 1.0), (-11.6, .95), (-17.8, 1.12)) for s in S2]; [ancre(18.15, s*1.55, .55, 1.15) for s in S2]; [rouleau(17.2, s*.7, 1.12, .30) for s in S2]; rouleau(-18.0, .3, 1.15, .30)
    tb([(15.2, 0, 1.0), (15.2, 0, 3.0)], .055, 'coqueb', 7); LOIN or (tb([(15.2, 0, 2.9), (16.9, 0, 1.4)], .010, 'acier', 4), boule(15.2, 0, 3.03, .07, 'lampe')); drapeau(18.55, 0, 1.5, .9, -1, .5)
    # le logement du marinier, ses rideaux, ses fleurs ; la timonerie vernie
    cabine(-17.2, -13.6, 4.0, zp, 2.15, 'coqueb', [('c', -16.8, -16.1), ('c', -15.7, -15.0), ('c', -14.6, -13.9), ('r', -1.4, -.5), ('r', .5, 1.4)], 'coqueg', (.34, .78), toit='grisb', deb=.10)
    cabine(-13.5, -11.2, 2.7, zp, 3.35, 'vernis', [('c', -13.3, -12.5), ('c', -12.35, -11.4), ('v', -1.2, -.45), ('v', -.37, .37), ('v', .45, 1.2), ('r', -.95, -.2), ('r', .2, .95)], 'acajou', (.60, .93), toit='coqueb', deb=.18)
    LOIN or ([nappe([[(x, s*1.36, z) for x in (-13.45, -11.25)] for z in (zz, zz+.03)], 'acajouf', vers=(0, s, 0), L=9) for s in S2 for zz in np.arange(1.15, 2.3, .22)], lathe(-12.3, .8, 3.5, [(.03, 0), (.035, .10), (.10, .22), (0, .22)], 'laiton', 9, L=9), tb([(-13.0, 0, 3.5), (-13.0, 0, 4.15)], .02, 'chrome'))
    lathe(-16.6, -.9, 2.2, [(.09, 0), (.09, .55), (.13, .57), (.13, .66), (0, .74)], 'coquen', 9 if not LOIN else 6, L=9)
    [plante(-14.1-i*.55, s*1.55, 2.24, i, .15) for i in range(5) for s in S2 if (i+s) % 2 or i < 3]; velo(-15.6, .15, 2.30, 1, 'bleuv')
    [pneu(x, s*B/2, .55, s) for x in (-15, -8.5, -1, 6.5, 13) for s in S2]; [bouee(-12.3, s*1.44, 1.75, s, .25) for s in S2]; [feux(-11.6, s*1.42, 3.05, s) for s in S2]; drapeau(-18.75, 0, 1.25, 1.2, -1, .8)
    # la barque de service, retournée sur l'arrière ; la perche, la passerelle
    LOIN or (tb([(-9.5, 2.28, 1.0), (4.0, 2.30, 1.0)], .035, 'vernis'), bx(5.0, 9.0, -2.42, -2.16, .95, 1.0, 'pontb', .01))
    G.objet(N('i_freycinet')); q = np.random.default_rng(3)
    for s in S2:
        for a, b in ((-16.8, -16.1), (-15.7, -15.0), (-14.6, -13.9)): nappe([[(x, s*1.93, z) for x in (a-.05, b+.05)] for z in (1.25, 1.95)], 'ambre', vers=(0, s, 0), L=9); [nappe([[(x+.018*math.sin(x*60), s*1.95, z) for x in np.linspace(*sorted((e, e+d)), 5)] for z in (1.30, 1.90)], 'voile', vers=(0, s, 0), L=9) for e, d in ((a, .25), (b, -.25))]
    barre(-11.75, 0, 2.05, .42); bx(-11.6, -11.3, -.9, .9, zp, 2.15, 'vernis', .02); boule(-12.4, 0, 3.27, .09, 'lampe'); nappe([[(x, y, zp+.03) for x in (-13.4, -11.3)] for y in (-1.3, 1.3)], 'pontb', vers=(0, 0, 1), L=9); vitres('freycinet')
    # la cargaison : le sable de rivière, en tas ; ou les panneaux fermés
    G.objet(N('c_sable')); nx, ny = (44, 11) if not LOIN and not MOB else (24, 7) if not LOIN else (12, 4); h = lambda x, y: 1.15+(.95*max(0, 1-(abs((x-X0) % 6.2-3.1)/3.1)**1.35)*(1-(abs(y)/(w/2))**2*.80)+.05*math.sin(x*3.1+y*2.3)*math.cos(y*4-x)); nappe([[(x, y, h(x, y)) for x in np.linspace(X0+.05, X1-.05, nx)] for y in np.linspace(-w/2+.04, w/2-.04, ny)], 'sable', vers=(0, 0, 1), L=9)
    G.objet(N('c_panneaux')); n = 9; pas = (X1-X0)/n
    for i in range(n):
        a = X0+i*pas; toitb(a+.04, a+pas-.04, w+.26, 1.66, .08, .34, 'grisb' if i % 2 else 'acier'); LOIN or [bx(a+pas*e-.05, a+pas*e+.05, y-.10, y+.10, 2.05 if y == 0 else 1.94, 2.12 if y == 0 else 1.99, 'coquen', .01) for e in (.25, .75) for y in (0,)]
def remorqueur():
    G.objet(N('remorqueur')); B = 4.1; zd = lambda u: .95+1.0*max(0, (u+.1)/1.1)**2+.15*max(0, -u-.5)
    C = Coque(16.5, B, zd, [(0, .34, 'carene'), (.34, .40, 'blancv'), (.40, .90, 'coquen'), (.90, 1, 'rougev')], ub=.1, pb=(2.1, .66), us=-.45, ps=(2., .6), rake=.55, fl=.35, bord=.38, m_int='jaune'); C.tableau('coquen'); C.pont('rouille')
    LOIN or tb([C.p(1, t, 1, -.08) for t in np.linspace(.45, 1.02, 7)], .17, 'corde', 8)   # la grosse défense de cordage, à l'étrave
    cabine(-1.6, 3.9, 2.5, .72, 2.0, 'jaune', [('c', -1.1, -.4), ('c', .1, .8), ('c', 1.3, 2.0)], 'acajou', (.42, .80), toit='rougev', deb=.10); cabine(1.5, 3.6, 2.2, 2.08, 3.75, 'vernis', [('c', 1.7, 2.45), ('c', 2.6, 3.35), ('v', -1.0, -.36), ('v', -.30, .30), ('v', .36, 1.0), ('r', -.8, -.1), ('r', .1, .8)], 'acajou', (.46, .90), toit='coqueb', deb=.20)
    # la cheminée qui se rabat pour passer sous les ponts, ses haubans
    s_ = 16 if not LOIN else 7; lathe(-.55, 0, 2.05, [(.40, 0), (.40, .06), (.33, .10), (.32, .75)], 'coquen', s_, L=9); lathe(-.55, 0, 2.80, [(.325, 0), (.32, .42)], 'rougev', s_, L=9); lathe(-.55, 0, 3.22, [(.32, 0), (.32, .42), (.37, .44), (.37, .50), (.30, .50), (.30, .30)], 'coquen', s_, L=9)
    LOIN or ([tb([(-.55+e*.3, f*.3, 3.6), (-.55+e*1.1, f*1.1, 2.1)], .008, 'acier', 4) for e in S2 for f in S2], lathe(-.05, 0, 2.05, [(.05, 0), (.05, 1.1), (.10, 1.2), (0, 1.25)], 'laiton', 9, L=9))
    # le croc de remorque et ses arceaux, à l'arrière
    for x in (-3.4, -5.2): lisr([(x, -1.95, .75), (x, -1.6, 1.75), (x, 0, 2.0), (x, 1.6, 1.75), (x, 1.95, .75)], .055, 'jaune', 7 if not LOIN else 4, 5 if not LOIN else 2)
    lathe(-2.6, 0, .72, [(.28, 0), (.16, .08), (.16, .60), (.28, .66), (0, .68)], 'coquen', 12 if not LOIN else 6, L=9); LOIN or lisr([(-2.7, 0, 1.1), (-3.1, 0, 1.12), (-3.3, 0, .98), (-3.15, 0, .88)], .045, 'acier', 7, 4); rouleau(-4.4, .6, .74, .42); rouleau(-6.2, -.4, .76, .36); [bitte(x, s*e, z, .07) for x, e, z in ((-6.9, 1.05, .78), (5.4, .8, 1.02)) for s in S2]
    [pneu(x, s*(B/2*C.f(x/8.25)), z, s, .33) for x, z in ((-5.5, .45), (-3.6, .42), (-1.7, .42), (.3, .48), (2.4, .62), (4.4, .85)) for s in S2]; tb([(3.0, 0, 3.9), (3.0, 0, 4.9)], .035, 'coqueb', 6); LOIN or (tb([(3.0, -.45, 4.55), (3.0, .45, 4.55)], .018, 'coqueb'), lathe(3.4, .55, 3.92, [(.05, 0), (.05, .08), (.14, .10), (.14, .30), (0, .30)], 'laiton', 10, L=9)); [bouee(.9, s*1.34, 1.35, s, .25) for s in S2]; [feux(2.6, s*1.24, 3.95, s) for s in S2]; drapeau(-7.9, 0, 1.0, 1.1, -1, .7); ancre(6.6, .75, 1.0, .8)
    G.objet(N('i_remorqueur')); barre(3.05, 0, 3.0, .36); bx(3.15, 3.45, -.8, .8, 2.1, 3.0, 'acajou', .02); [boule(3.0, 0, z, .07, 'lampe', nu=8, nv=5) for z in (4.95, 4.4)]; boule(2.5, 0, 3.66, .08, 'lampe'); bx(-1.4, 3.7, -1.1, 1.1, .80, .84, 'pontb'); [nappe([[(x, s*1.16, z) for x in (a, a+.7)] for z in (1.22, 1.78)], 'ambre', vers=(0, s, 0), L=9) for s in S2 for a in (-1.1, .1, 1.3)]; vitres('remorqueur')
def acajou():
    G.objet(N('acajou')); B = 2.05; zd = lambda u: .62+.16*max(0, u)**2-.10*max(0, -u-.2)
    C = Coque(6.8, B, zd, [(0, .42, 'carene'), (.42, .47, 'blancv'), (.47, .72, 'acajou'), (.72, 1, 'acajou')], ub=-.1, pb=(2.1, .72), us=-.7, ps=(2.4, .8), rake=.8, rakes=-.25, fl=.55, zb=-.30, bord=.0, liston=None, n=24); C.tableau('acajou'); tb([C.p(u, 1, 1, -.01) for u in C.U], .022, 'chrome', 6); tb([C.p(u, 1, -1, -.01) for u in C.U], .022, 'chrome', 6)
    pt_ = lambda u, e: (lambda q: (q[0], q[1]*e, q[2]+.07*(1-e*e)))(C.p(u, 1, 1))   # le pont verni et ses filets clairs, autour du cockpit
    def pont(a, b, e0, e1, m='acajou'): U = np.linspace(a, b, 9 if not LOIN else 4); nappe([[pt_(u, e) for u in U] for e in np.linspace(e0, e1, 7 if not LOIN else 3)], m, vers=(0, 0, 1), L=9)
    pont(.12, .985, -1, 1); pont(-.98, -.52, -1, 1); pont(-.52, .12, -1, -.72); pont(-.52, .12, .72, 1)
    if not LOIN:
        for e in np.linspace(-.85, .85, 11): [tb([(lambda q: (q[0], q[1], q[2]+.003))(pt_(u, e)) for u in np.linspace(a, b, 8)], .006, 'cuirc', 3) for a, b in ((.13, .94), (-.97, -.53))]
    c0, c1 = -.52*3.4, .12*3.4; w = .72*B/2
    for s in S2: nappe([[(x, s*w, z) for x in (c0, c1)] for z in (.10, .64)], 'acajouf', vers=(0, -s, 0), L=9)
    for x, v in ((c0, 1), (c1, -1)): nappe([[(x, y, z) for y in (-w, w)] for z in (.10, .66)], 'acajouf', vers=(v, 0, 0), L=9)
    nappe([[(x, y, .12) for x in (c0, c1)] for y in (-w, w)], 'pontb', vers=(0, 0, 1), L=9)
    for x in (-.95, -1.72): bx(x, x+.52, -.66, .66, .16, .42, 'cuirc', .06); bx(x-.10, x+.08, -.66, .66, .30, .78, 'cuirc', .06); LOIN or [bx(x+.02, x+.50, y-.006, y+.006, .418, .428, 'rougev', .001) for y in np.linspace(-.55, .55, 9)]
    with G.at(.28, 0, .52, ry=.5): barre(0, .32, .18, .17, 'cuirc')
    P = [(.30, -.80, .72), (.55, -.42, .76), (.62, 0, .78), (.55, .42, .76), (.30, .80, .72)]; H = [(a-.18, b*.94, c+.30) for a, b, c in P]; tb(P, .020, 'chrome', 6); tb(H, .014, 'chrome', 6); [tb([P[i], H[i]], .012, 'chrome') for i in (0, 2, 4)]; [VIT.append([P[i], P[i+1], H[i+1], H[i]]) for i in range(4)]
    LOIN or (lathe(2.55, 0, .74, [(.05, 0), (.03, .04), (.05, .10), (0, .12)], 'chrome', 9, L=9), [boule(1.9, s*.35, .80, .07, 'chrome', (1.6, 1, 1), 9, 6) for s in S2], [ballon(x, s*B/2, .28, s) for x in (-1.6, .3) for s in S2]); drapeau(-3.2, 0, .58, .62, -1, .42); vitres('acajou')
def vedette():
    G.objet(N('vedette')); B = 2.7; zd = lambda u: .95+.32*max(0, (u+.1)/1.1)**2
    C = Coque(9, B, zd, [(0, .36, 'carene'), (.36, .42, 'blancv'), (.42, .84, 'coquem'), (.84, 1, 'coqueb')], ub=-.05, pb=(2., .68), us=-.8, ps=(2.4, .8), rake=1.0, rakes=-.15, fl=.5, zb=-.4, bord=.12, m_int='coqueb'); C.tableau('coquem'); C.pont('pontb', lames=.12)
    cabine(-1.9, 1.5, 1.95, .83, 2.25, 'coqueb', [('c', -1.6, -.6), ('c', -.45, .55), ('v', -.85, -.06), ('v', .06, .85), ('r', -.75, .75)], 'chrome', (.46, .88), av=.45); cabine(1.1, 2.7, 1.5, .95, 1.55, 'coqueb', [('c', 1.6, 2.2)], 'chrome', (.35, .8), av=.35, deb=.04)
    bxs(-3.9, -2.2, .72, 1.12, .86, 1.24, 'coqueb', .03); bxs(-3.85, -2.25, .72, 1.12, 1.24, 1.34, 'bleuf', .04); bx(-4.15, -3.9, -1.0, 1.0, .86, 1.24, 'coqueb', .03); bx(-4.15, -3.9, -1.0, 1.0, 1.24, 1.34, 'bleuf', .04)
    U = [u for u in C.U if u > .10]; garde([C.rive(u, 1, .1, -.02) for u in U]+[C.rive(u, -1, .1, -.02) for u in U[::-1]], .48, 'chrome', .8, 2, .014); LOIN or (tb([(-.4, 0, 2.4), (-.55, 0, 3.0)], .02, 'chrome'), boule(-.55, 0, 3.02, .045, 'lampe'), [bitte(x, s*.7, .98, .03) for x in (3.0,) for s in S2]); rouleau(3.35, 0, 1.03, .16); [bouee(-1.2, s*1.03, 1.12, s, .20) for s in S2]; [ballon(x, s*B/2, .5, s) for x in (-2.6, .1) for s in S2]; [feux(.9, s*.98, 2.28, s) for s in S2]; drapeau(-4.35, 0, .95, 1.0, -1, .6)
    G.objet(N('i_vedette')); barre(.75, .35, 1.65, .20, 'grisb'); bx(.85, 1.1, -.85, .85, .9, 1.5, 'vernis', .02); siege(.1, .35, .86, 'cuirc', 'cuirc'); siege(.1, -.35, .86, 'cuirc', 'cuirc'); boule(-.4, 0, 2.2, .07, 'lampe'); vitres('vedette')
def logement():
    G.objet(N('logement')); B = 5.; zd = lambda u: 1.12+.45*max(0, (u-.65)/.35)**2+.22*max(0, (-u-.65)/.35)**2
    C = Coque(27, B, zd, [(0, .34, 'carene'), (.34, .80, 'coquem'), (.80, .88, 'rougev'), (.88, 1, 'coqueb')], ub=.72, pb=(2.4, .5), us=-.72, ps=(2.4, .5), rake=.5, fl=.2, bord=.12, m_int='coqueb'); C.tableau('coquem'); C.pont('pontb', lames=.18); zp = 1.0
    for s in S2: LOIN or [(hublot(x, s*(B/2-.02), .72, s, .16), disque(x, s*(B/2+.004), .72, .15, 'noir')) for x in np.arange(-8, 8.1, 2.0)]
    X0, X1, w = -9.2, 4.6, 3.9; O = [('c', x, x+1.05) for x in np.arange(X0+.6, X1-1.2, 1.72)]; cabine(X0, X1, w, zp, 2.75, 'vernis', O+[('r', -1.5, -.7), ('r', .7, 1.5)], 'coqueb', (.42, .84), toit='coqueg', deb=.16)
    if not LOIN:
        for s in S2: [nappe([[(x, s*(w/2+.006), z) for x in (X0, X1)] for z in (zz, zz+.018)], 'chenef', vers=(0, s, 0), L=9) for zz in (1.18, 1.36, 1.54, 1.70, 2.58)]; [bx(a-.10, b+.10, *sorted((s*(w/2), s*(w/2+.16))), 1.62, 1.68, 'coqueb', .01) for _, a, b in O]
        for s in S2:
            for i, (_, a, b) in enumerate(O):   # les jardinières fleuries aux fenêtres
                if (i+(s > 0)) % 2: continue
                q = np.random.default_rng(i+20); bx(a+.05, b-.05, *sorted((s*(w/2+.02), s*(w/2+.20))), 1.52, 1.66, 'pot', .01)
                for k in range(F_(16, 9)): x = q.uniform(a+.1, b-.1); feuille((x, s*(w/2+.12), 1.64), (q.uniform(-.5, .5), s*q.uniform(.1, .9), q.uniform(.4, 1.2)), .20, .09, 'feuille' if k % 3 else 'feuille2'); boule(x+q.uniform(-.06, .06), s*(w/2+q.uniform(.12, .26)), q.uniform(1.72, 1.86), .035, ('gera', 'gera2')[i % 2], nu=6, nv=4)
    cabine(5.6, 8.0, 2.9, zp+.02, 3.15, 'acajou', [('c', 5.85, 6.7), ('c', 6.85, 7.7), ('v', -1.25, -.45), ('v', -.38, .38), ('v', .45, 1.25), ('r', -1.0, -.15), ('r', .15, 1.0)], 'laiton', (.50, .90), toit='coqueb', deb=.18)
    # sur le toit : le potager en pots, les transats, le parasol, la cheminée du poêle
    zt = 2.90; [plante(X0+.7+i*.72, 1.35, zt, i, .17) for i in range(8)]; [plante(X0+.9+i*1.5, -1.45, zt, i+2, .13) for i in range(3)]; lathe(2.9, -1.0, zt, [(.09, 0), (.09, .70), (.15, .72), (.15, .80), (0, .92)], 'coquen', 9 if not LOIN else 6, L=9)
    if not LOIN:
        for i, x in enumerate((-1.4, .4)):   # les transats de toile rayée
            Y = -.55; S = [(-.62, .30), (-.30, .22), (.10, .26), (.45, .55), (.72, .92)]
            for e in S2: tb([(x-.60, Y+e*.30, zt+.02), (x+.74, Y+e*.30, zt+.95)], .018, 'vernis'); tb([(x+.45, Y+e*.33, zt+.02), (x-.62, Y+e*.33, zt+.33)], .018, 'vernis')
            for k in range(6): y0 = Y-.27+k*.09; nappe([[(x+a, y, zt+b) for a, b in S] for y in (y0, y0+.09)], ('blancv', ('bleus', 'laine')[i])[k % 2], L=9)
        bx(-.85, -.25, -.85, -.35, zt+.36, zt+.39, 'vernis', .008) if False else None
    velo(10.0, 1.2, zp, 1, 'laine'); bx(9.2, 10.6, -1.5, -.9, zp+.42, zp+.48, 'pontb'); LOIN or [bx(x-.03, x+.03, y-.03, y+.03, zp, zp+.42, 'pontb') for x in (9.3, 10.5) for y in (-1.45, -.95)]; [plante(x, s*1.7, zp+.03, i, .2) for i, x in enumerate((8.7, -10.4, -11.2)) for s in S2]
    # le linge qui sèche, à l'arrière
    tb([(-12.4, 0, zp), (-12.4, 0, 3.0)], .03, 'vernis'); LOIN or (tb([(-12.4, 0, 2.95), (-10.9, 0, 2.86), (-9.4, 0, 2.95)], .006, 'corde', 3), [nappe([[(x+t*.42, .03*math.sin(t*5+z*4)*(2.9-z), z) for t in np.linspace(0, 1, 5)] for z in (2.88, 2.6, 2.88-h)], m, L=9) for x, h, m in ((-12.2, .70, 'blancv'), (-11.6, .50, 'laine'), (-11.05, .75, 'bleus'), (-10.45, .55, 'blancv'))])
    [bitte(x, s*1.6, zp+.02, .06) for x in (11.4, -12.6) for s in S2]; rouleau(11.8, 0, zp+.1, .28); [pneu(x, s*B/2, .55, s) for x in (-9, -1, 7) for s in S2]; [bouee(6.8, s*1.54, 1.72, s, .24) for s in S2]; drapeau(-13.2, .8, 1.2, 1.2, -1, .8)
    G.objet(N('i_logement')); nappe([[(x, y, zp+.03) for x in (X0+.05, X1-.05)] for y in (-1.9, 1.9)], 'pontb', vers=(0, 0, 1), L=2); nappe([[(x, y, 2.72) for x in (X0+.05, X1-.05)] for y in (-1.9, 1.9)], 'creme', vers=(0, 0, -1), L=2); bx(X0+.3, X1-.3, -.04, .04, zp, 2.7, 'creme', L=2)
    for i, (_, a, b) in enumerate(O):
        for s in S2: [nappe([[(x+.02*math.sin(x*50), s*1.88, z) for x in np.linspace(*sorted((e, e+d)), 6 if not LOIN else 2)] for z in (1.70, 2.50)], ('voile', 'laine', 'creme')[i % 3], vers=(0, s, 0), L=9) for e, d in ((a-.02, .26), (b+.02, -.26))]
        for s in S2: LOIN or bx(a-.1, b+.1, *sorted((s*.06, s*.30)), 1.55, 1.60, 'chene'), LOIN or [bx(a+k*.075, a+k*.075+.055, *sorted((s*.07, s*.24)), 1.60, 1.60+.16+.03*((k*7) % 4), f'l{(k*3+i) % 10}', .003) for k in range(13)]; boule((a+b)/2, 1.0, 2.60, .10, 'lampe'); boule((a+b)/2, -1.0, 2.60, .10, 'lampe')
    barre(7.35, 0, 2.0, .40); boule(6.6, 0, 3.05, .09, 'lampe'); n = 17   # la guirlande
    P = [(-12.4+i*1.18, -.0 if i < 1 else 0, 3.55-.35*math.sin(i/(n-1)*pi*3)**2) for i in range(n)]; tb(P, .008, 'coquen', 3); [boule(x, y, z-.07, .05, ('lampe', 'flamme')[i % 2], nu=7, nv=5) for i, (x, y, z) in enumerate(P)]; vitres('logement')
def resto():
    G.objet(N('resto')); B = 6.; zd = lambda u: 1.25+.35*max(0, (u-.7)/.3)**2
    C = Coque(33, B, zd, [(0, .34, 'carene'), (.34, .88, 'coquen'), (.88, .94, 'or'), (.94, 1, 'coquen')], ub=.74, pb=(2.4, .5), us=-.74, ps=(2.4, .5), rake=.6, fl=.2, bord=.18, m_int='coquen'); C.tableau('coquen'); C.pont('pontb', lames=.18); zp = 1.07
    X0, X1, w, Z1_ = -13.2, 11.6, 5.1, 3.45; n = 16; pas = (X1-X0)/n
    for s in S2:
        nappe([[(x, s*w/2, z) for x in (X0, X1)] for z in (zp, 1.52)], 'coqueg', vers=(0, s, 0), L=2); nappe([[(x, s*w/2, z) for x in (X0, X1)] for z in (3.12, Z1_)], 'coqueg', vers=(0, s, 0), L=2)
        for i in range(n+1): x = X0+i*pas; bx(x-.06, x+.06, *sorted((s*(w/2-.04), s*(w/2+.05))), zp, Z1_, 'coqueg', .015); LOIN or (lathe(x, s*(w/2+.07), 3.02, [(.03, 0), (.07, .08), (.07, .12), (0, .13)], 'or', 8, L=9))
        for i in range(n):
            a = X0+i*pas+.06; b = a+pas-.12; VIT.append([(a, s*w/2, 1.52), (b, s*w/2, 1.52), (b, s*w/2, 3.12), (a, s*w/2, 3.12)])
            if LOIN: continue
            with G.at((a+b)/2, s*w/2, 0, rz=0 if s < 0 else pi): profil([((b-a)/2-.05, 1.15), ((b-a)/2-.05, 1.47), (-(b-a)/2+.05, 1.47), (-(b-a)/2+.05, 1.15)], [(0, 0), (.0, .02), (.03, .012), (.03, 0)], 'or', L=9)
            tb([((a+b)/2+(b-a)/2*math.cos(t), s*(w/2+.01), 2.72+.38*math.sin(t)) for t in np.linspace(0, pi, 11)], .020, 'or', 5)
    for x, v in ((X0, -1), (X1, 1)): nappe([[(x, y, z) for y in (-w/2, w/2)] for z in (zp, Z1_)], 'coqueg', vers=(v, 0, 0), L=2); bx(*sorted((x, x+v*.05)), -.95, .95, zp, 3.0, 'acajou', .02); LOIN or [bx(*sorted((x+v*.03, x+v*.07)), *sorted((q*.10, q*.85)), 1.75, 2.85, 'ambre', .01) for q in S2]
    toitb(X0-.35, X1+.35, w+.6, Z1_, .10, .55, 'zinc2', 13); LOIN or [tb([(x, y*(w+.6)/2, Z1_+.11+.55*(1-y*y)) for y in np.linspace(-1, 1, 11)], .022, 'zinc', 4) for x in np.linspace(X0, X1, n+1)]; LOIN or [tb([(X0-.35, s*(w/2+.31), Z1_+.05), (X1+.35, s*(w/2+.31), Z1_+.05)], .035, 'or') for s in S2]
    for x in (13.0, -14.6): [(lathe(x, s*1.5, zp, [(.13, 0), (.13, .05), (.05, .10), (.035, 1.5), (.07, 1.55), (.03, 1.62)], 'fonte', 9 if not LOIN else 6, L=9)) for s in S2]
    U = [u for u in C.U if u > .72]; garde([C.rive(u, 1, .2, -.03) for u in U]+[C.rive(u, -1, .2, -.03) for u in U[::-1]], .75, 'laiton', .9, 2); U = [u for u in C.U if u < -.80][::-1]; garde([C.rive(u, 1, .2, -.03) for u in U]+[C.rive(u, -1, .2, -.03) for u in U[::-1]], .75, 'laiton', .9, 2); [bitte(x, s*1.9, zp, .06) for x in (14.2, -15.4) for s in S2]; rouleau(14.6, 0, zp+.1, .3); [plante(x, s*2.0, zp+.03, 3, .26) for x in (12.3, -13.9) for s in S2]; [pneu(x, s*B/2, .55, s) for x in (-11, -4, 4, 11) for s in S2]; drapeau(-16.1, 0, 1.2, 1.4, -1, .9)
    G.objet(N('i_resto')); nappe([[(x, y, zp+.03) for x in (X0+.05, X1-.05)] for y in (-w/2+.05, w/2-.05)], 'pontb', vers=(0, 0, 1), L=2); nappe([[(x, y, Z1_-.03) for x in (X0+.05, X1-.05)] for y in (-w/2+.05, w/2-.05)], 'creme', vers=(0, 0, -1), L=2); [boule(x, s*1.5, zp+1.78, .15, 'lampe', nu=12, nv=8) for x in (13.0, -14.6) for s in S2]
    for i, x in enumerate(np.arange(X0+1.3, X1-.8, 1.9)):
        boule(x, 0, 3.12, .13, 'flamme', (1, 1, .8), 9, 6); LOIN or [(lisr([(x, 0, 3.0), (x+.16*math.cos(a), .16*math.sin(a), 2.92), (x+.30*math.cos(a), .30*math.sin(a), 3.05)], .012, 'or', 5, 4), boule(x+.30*math.cos(a), .30*math.sin(a), 3.10, .035, 'lampe', (1, 1, 1.6), 6, 5)) for a in np.arange(6)*pi/3]
        for s in S2:
            y = s*1.55; z = zp+.03
            if LOIN: bx(x-.42, x+.42, y-.42, y+.42, z+.30, z+.76, 'nappe'); continue
            nappe([[(x+a*q, y+b*q, zz) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for q, zz in ((.44, z+.76), (.46, z+.72), (.49, z+.34))], 'nappe', ferme=True, vers='dehors', L=9); plan([(x-.44, y-.44, z+.76), (x+.44, y-.44, z+.76), (x+.44, y+.44, z+.76), (x-.44, y+.44, z+.76)], 'nappe')
            boule(x, y, z+.86, .025, 'flamme', (1, 1, 1.8), 6, 5); lathe(x, y, z+.76, [(.05, 0), (.012, .02), (.012, .08)], 'or', 7, L=9)
            for e in S2:
                lathe(x+e*.27, y, z+.762, [(.12, 0), (.13, .012), (.09, .008), (0, .008)], 'email2', 12, L=9); lathe(x+e*.20, y+.20, z+.762, [(.03, 0), (.006, .008), (.006, .07), (.032, .10), (.028, .15)], 'verrev', 8, L=9, ferme=False)
                X_ = x+e*.72; bx(X_-.21, X_+.21, y-.21, y+.21, z+.42, z+.48, 'rouge', .02); bx(*sorted((X_+e*.17, X_+e*.22)), y-.20, y+.20, z+.48, z+.95, 'rouge', .02); [tb([(X_+a, y+b, z), (X_+a, y+b, z+.42)], .014, 'acajou', 4) for a in (-.18, .18) for b in (-.18, .18)]
    vitres('resto')
def aquai():   # ce qui est posé sur le bas-port
    G.objet(N('passerelle')); bx(-.62, .62, -1.35, 1.35, .0, .05, 'pontb', .01, L=9); LOIN or [bx(-.60, .60, y, y+.05, .05, .075, 'pontf', .006) for y in np.arange(-1.2, 1.3, .34)]
    for s in S2: tb([(s*.62, y, z) for y, z in ((-1.35, 0), (-1.35, .95), (1.35, .95), (1.35, 0))], .024, 'coqueb', 6); tb([(s*.62, -1.35, .5), (s*.62, 1.35, .5)], .012, 'coqueb'); LOIN or [tb([(s*.62, y, 0), (s*.62, y, .95)], .016, 'coqueb') for y in (-.45, .45)]
    G.objet(N('parasol')); lathe(0, 0, 0, [(.26, 0), (.26, .06), (.05, .09), (.028, .12), (.028, 2.75), (.05, 2.80), (0, 2.88)], 'vernis', 9 if not LOIN else 6, L=9); n = 8; A = [(1.72*math.cos(a), 1.72*math.sin(a)) for a in np.arange(n)*2*pi/n]
    for i in range(n):
        a, b = np.array(A[i]), np.array(A[(i+1) % n]); T = np.linspace(0, 1, 5 if not LOIN else 2); nappe([[(*((a*(1-q)+b*q)*t*(1-.05*math.sin(q*pi)*t)), 2.74-.62*t**1.15-.03*math.sin(q*pi)*t) for q in (0, .5, 1)] for t in T], 'toile', L=9); nappe([[(*((a*(1-q)+b*q)*(1-.05*math.sin(q*pi))), 2.12-.03*math.sin(q*pi)-h*(1+.35*math.sin(q*pi*2)**2)) for q in np.linspace(0, 1, 5 if not LOIN else 2)] for h in (0, .15)], 'voilure', L=9)
        LOIN or tb([(a[0]*.03, a[1]*.03, 2.72), (a[0]*.5, a[1]*.5, 2.74-.62*.5**1.15-.02), (a[0], a[1], 2.11)], .009, 'vernis', 4)
    G.objet(N('anneau')); LOIN or (tb([(.13*math.cos(t), -.05, -.13+.13*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .022, 'coquen', 6), boule(0, -.03, 0, .06, 'coquen', (1, .8, 1), 8, 5))
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; mouche(); verriere(); freycinet(); remorqueur(); acajou(); vedette(); logement(); resto(); aquai()
tout(False); tout(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/bateaux.pkl'; plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3)))
    if MOB:
        A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith('verre') else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith('verre'): plat(n); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); z = -.02 if n not in ('passerelle',) else -.4
            me = bpy.data.meshes.new('fond'); me.from_pydata([(-60, -60, z), (60, -60, z), (60, 60, z), (-60, 60, z)], [], [(0, 1, 2, 3)]); n.startswith('c_') or bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.03).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/bateaux{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

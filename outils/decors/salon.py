# Le salon de la télé (l'appartement) : modelé et éclairé dans Blender. Repère local : X = x+4, Y = 12.15-z, Z = y-0.68 (jeu)
#   python salon.py <dossier de sortie> [qualité 1=essai 4=final]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sculpt; from sculpt import *; from sculpt import _maillage
if 'leger' in sys.argv: sculpt.FIN = .5
LEGER = sculpt.FIN < 1
OUT = sys.argv[1]; Q = float(sys.argv[2]) if len(sys.argv) > 2 else 1; XM, YM, H = 2.9, 2.75, 2.72; ZC = 2.45
mat('platre', '#f1e9d8', .10, .7); mat('boiserie', '#ece2cc', .16, .5); mat('boiserieF', '#d9cbb0', .14, .5); mat('or', '#e8b04a', 1., .28, 1); mat('orP', '#c98f38', 1., .42, 1); mat('laiton', '#d9a63e', 1., .18, 1)
mat('papier', '#ffffff', .05, .8, tex='papier'); mat('sol', '#ffffff', .55, .22, tex='sol'); mat('tapis', '#ffffff', .0, 1, tex='tapis'); mat('frange', '#e6d8b8', .0, 1)
mat('rideau', '#d0693c', .10, .6, tex='tissu', ech=.5); mat('voile', '#fff8ea', .0, 1); mat('velours', '#b0564e', .12, .6, tex='tissu', ech=.34); mat('velours2', '#d29a62', .12, .6, tex='tissu', ech=.22); mat('passepoil', '#d8a24a', .3, .5)
mat('acajou', '#8a4423', .5, .25, tex='bois'); mat('acajouF', '#5e2a15', .5, .25, tex='bois'); mat('cire', '#fff2d2', .1, .6); mat('flamme', '#ffb648', 0, 1, emit=5.); mat('globe', '#ffdca0', 0, 1, emit=2.6); mat('cristal', '#ffffff', 1.4, .02, .6)
mat('cuivre', '#c8764a', 1., .25, 1); mat('terre', '#b0623c', .1, .7); mat('terreau', '#2c1d13', 0, 1); mat('tige', '#5b4a2c', .05, .8); mat('feuilleV', '#3f7a35', .45, .3); mat('feuilleC', '#6fa046', .35, .35); mat('corde', '#d9c8a2', .0, 1); mat('noir', '#0d0b0a', .3, .3)
qd = lambda a, b, c, d, m, uv, L=None: G.add([a, b, c, d], [np.array([[0, 1, 2, 3]])], m, uv, L)
MURS = dict(fond=(0, YM, 0, XM), droit=(XM, 0, -pi/2, YM), gauche=(-XM, 0, pi/2, YM), face=(0, -YM, pi, XM))   # (position, angle, demi-largeur) ; x local vers la droite en regardant le mur
TROUS = dict(fond=[(-2.80, -1.70, 2.20)], droit=[(-2.75, -1.86, 2.16)], gauche=[(-1.37, 1.37, 2.72)], face=[])
# ------------------------------------------------------------------ les plans (éclairés par une image) : sol, plafond, papier peint
PL = []; AT = 1024; PX = .0125
def plan(o, u, v, w, h, m, uv, ax, ay, trous=()):
    """un plan : origine, axes, taille ; sa case dans l'atlas de lumière"""
    o, u, v = (np.array(q, float) for q in (o, u, v)); xs = sorted({0, w, *[t for q in trous for t in q[:2]]})
    for a, b in zip(xs[:-1], xs[1:]):
        z0 = max([0]+[q[2] for q in trous if q[0] <= a+1e-6 and q[1] >= b-1e-6])
        if z0 >= h or b-a < 1e-3: continue
        P = [o+u*a+v*z0, o+u*b+v*z0, o+u*b+v*h, o+u*a+v*h]; C = [(a, z0), (b, z0), (b, h), (a, h)]; PL.append((P, [uv(*c) for c in C], [((ax+c[0]/PX+2)/AT, (ay+c[1]/PX+2)/AT) for c in C], m, np.cross(u, v)))
plan((-XM, -YM, .012), (1, 0, 0), (0, 1, 0), 2*XM, 2*YM, 'sol', lambda a, b: (a/1.44, b/1.44), 4, 4); plan((-XM, YM, H-.012), (1, 0, 0), (0, -1, 0), 2*XM, 2*YM, 'platre', lambda a, b: (0, 0), 480, 4)
for k, (n, (px, py, rz, dl)) in enumerate(MURS.items()):
    r = rot(rz, 'z'); plan(r@np.array([-dl, -.006, .86])+[px, py, 0], r@np.array([1, 0, 0]), (0, 0, 1), 2*dl, ZC+.05-.86, 'papier', lambda a, b: (a/.72, (b+.86)/.96), 4+476*(k % 2), 460+150*(k//2), [(a+dl, b+dl, z-.86) for a, b, z in TROUS[n]])
    plan(r@np.array([-dl, -.014, 0])+[px, py, 0], r@np.array([1, 0, 0]), (0, 0, 1), 2*dl, .87, 'boiserie', lambda a, b: (0, 0), 4+476*(k % 2), 780+80*(k//2), [(a+dl, b+dl, z) for a, b, z in TROUS[n]])
BAIE = [(-XM, -1.3), (-XM, 1.3), (-XM-.9, .65), (-XM-.9, -.65)]; PL.append(([np.array([x, y, .012]) for x, y in BAIE], [((x+XM)/1.44, (y+YM)/1.44) for x, y in BAIE], [((480+(y+1.4)/PX)/AT, (944+(-x-XM)/PX)/AT) for x, y in BAIE], 'sol', np.array([0, 0, 1.])))
# ------------------------------------------------------------------ les boiseries, la corniche, la rosace
G.objet('piece')
PAN = [(0, 0), (0, .012), (.006, .018), (.014, .018), (.02, .012), (.028, .012), (.034, .006), (.044, .004), (.05, 0)]
for n, (px, py, rz, dl) in MURS.items():
    with G.at(px, py, 0, rz):
        xs = [-dl]+[v for t in TROUS[n] for v in t[:2]]+[dl]
        for a, b in zip(xs[::2], xs[1::2]):
            if b-a < .12: continue
            nappe([[(a, -s, z), (b, -s, z)] for s, z in ((0, 0), (.03, 0), (.03, .11), (.026, .125), (.016, .135), (.014, .15))], 'boiserie'); nappe([[(a, -s, z), (b, -s, z)] for s, z in ((.014, .8), (.018, .815), (.03, .825), (.03, .84), (.036, .845), (.036, .862), (.026, .872), (.0, .874))], 'boiserie'); tube([(a, -.032, .817), (b, -.032, .817)], .0045, 'or', 6)
            nb = max(1, round((b-a)/.78)); lp = (b-a)/nb
            for i in range(nb):
                u0, u1 = a+i*lp+.06, a+(i+1)*lp-.06; q = [(u0, .2), (u1, .2), (u1, .75), (u0, .75)]
                with G.at(0, -.014, 0): profil(q, PAN, 'boiserie'); e = .062; w = [(u0+e, .2+e), (u1-e, .2+e), (u1-e, .75-e), (u0+e, .75-e)]; profil(w, [(0, 0), (.003, .004), (.007, .004), (.01, 0)], 'or'); e = .1; w = [(u0+e, .2+e), (u1-e, .2+e), (u1-e, .75-e), (u0+e, .75-e)]; profil(w, [(0, 0), (.02, .008), (.03, .008)], 'boiserie')
COIN = [(-XM, YM), (XM, YM), (XM, -YM), (-XM, -YM)]
NM = {n: int((2*dl-.3)/.225) for n, (_, _, _, dl) in MURS.items()}; ST = [np.sort(np.concatenate([(.15+(2*dl-.3)*np.arange(k+1)/k+e)/(2*dl) for e in (-.03, .03)])) for k, dl in ((NM['fond'], XM), (NM['droit'], YM), (NM['face'], XM), (NM['gauche'], YM))]
corniche(COIN, [(0, ZC-.005), (.012, ZC), (.012, ZC+.02), (.022, ZC+.03), (.03, ZC+.032), (.03, ZC+.04), (.018, ZC+.05), (.018, ZC+.115), (.03, ZC+.125), (.045, ZC+.13), (.045, ZC+.14), (.13, ZC+.142), (.13, ZC+.165), (.14, ZC+.17), (.15, ZC+.19), (.165, ZC+.215), (.19, ZC+.235), (.2, ZC+.24), (.2, H-.012)], 'platre', stations=ST); corniche(COIN, [(.012, ZC-.012), (.018, ZC-.008), (.018, ZC-.002), (.012, ZC+.002)], 'or'); corniche(COIN, [(.21, H-.02), (.23, H-.022), (.235, H-.03), (.25, H-.03), (.255, H-.02), (.28, H-.012)], 'platre')
for n, (px, py, rz, dl) in MURS.items():
    with G.at(px, py, 0, rz):
        k = int((2*dl-.3)/.225); 
        for i in range(k+1):   # les modillons, et une petite rose d'or entre chaque
            x = -dl+.15+(2*dl-.3)*i/k; P = [(-.018, .055), (-.05, .052), (-.085, .07), (-.1, .1), (-.12, .115), (-.12, .142), (-.018, .142)]; m_ = len(P); V = [(x+s*.022, y, ZC+z) for s in (-1, 1) for y, z in P]; c = np.arange(m_); G.add(V, [c[None], (c+m_)[::-1][None], np.stack([c, c+m_, (c+1) % m_+m_, (c+1) % m_], 1)], 'platre', dehors=True)
            if i < k: boule(x+(2*dl-.3)/k/2, -.018, ZC+.083, .017, 'or', (1, .5, 1), 7, 4)
        k = int((2*dl-.4)/.042)
        for i in range(0 if LEGER else k+1): boule(-dl+.2+(2*dl-.4)*i/k, -.155, ZC+.19, .0145, 'platre', nu=5, nv=4)
with G.at(0, 0, H-.012, rx=pi):   # la rosace : acanthes et godrons
    lathe(0, 0, 0, [(.62, 0), (.62, .012), (.6, .024), (.575, .026), (.56, .014), (.5, .012), (.485, .022), (.465, .022), (.45, .012), (.2, .012), (.185, .03), (.16, .036), (.14, .026), (.1, .03), (.085, .05), (.05, .06), (0, .06)], 'platre', 72, ferme=False)
    for i in range(16):
        a = i*pi/8
        with G.at(rz=a):
            U = np.linspace(-1, 1, 7); T_ = np.linspace(0, 1, 9); nappe([[(.2+.25*t, u*.044*math.sin(pi*min(1, t*.85+.12))**.7, .013+.024*math.sin(pi*t**.7)*(1-.45*u*u)+.008*math.cos(u*3*pi)*(t < .9)) for u in U] for t in T_], 'platre', vers=(0, 0, 1)); boule(.53, 0, .014, .016, 'platre', (1, 1, .6), 8, 5); boule(.593, .06, .02, .009, 'or', nu=8, nv=5)
# ------------------------------------------------------------------ les rideaux du bow-window
def rideau(x, z0, z1, l, m, q, y, plis=7, tie=None, uvk=1.):
    U = np.linspace(0, 1, plis*10+1); T_ = np.linspace(0, 1, 34); P = []; UV = []
    for t in T_:
        z = z1-(z1-z0)*t; w = l*(1-.10*t); c = 0
        if tie: g = math.exp(-((z-tie)/.33)**2) if z > tie else math.exp(-((z-tie)/.55)**2); w = l*(1-.58*g); c = l*.30*g
        am = .032*(1-.35*(w < l*.6))*(1+.25*t)
        P.append([(x+q*(l/2-w)/1+q*(w*u) + q*0, y-am*math.sin(u*plis*2*pi+.5*math.sin(3*t+u*9))-.010*math.sin(u*plis*4.3*pi+t*4), z) for u in U]); UV += [(u*l*1.9*uvk, z*uvk) for u in U]
    nappe(P, m, UV, L=.3, vers=(0, -1, 0))
with G.at(-XM, 0, 0, pi/2):
    zt = 2.43; tube([(-1.86, -.13, zt), (1.86, -.13, zt)], .017, 'laiton', 12)
    for q in (-1, 1): boule(q*1.9, -.13, zt, .04, 'laiton'); lathe(q*1.86, -.13, zt, [(0, 0)], 'laiton') if 0 else None; boule(q*1.945, -.13, zt, .017, 'laiton'); lisr([(q*1.6, 0, zt-.05), (q*1.6, -.07, zt-.06), (q*1.6, -.13, zt-.02)], .01, 'laiton')
    for q in (-1, 1):
        rideau(q*1.52, .03, zt-.01, .62, 'rideau', q, -.12, 7, tie=.98)
        xt = q*(1.52+.31-.13); E_ = [(xt+.155*math.cos(a), -.115+.075*math.sin(a), .98+.02*math.sin(a*2)) for a in np.linspace(0, 2*pi, 25)]; tube(E_, .013, 'or', 8); lathe(xt+q*-.1, -.19, .72, [(0, 0), (.026, .0), (.024, .13), (.012, .16), (.018, .19), (.012, .22), (.006, .25)], 'passepoil', 12)
        for i in range(12): a = i*pi/6; tube([(xt-q*.1+.022*math.cos(a), -.19+.022*math.sin(a), .73), (xt-q*.1+.027*math.cos(a), -.19+.027*math.sin(a), .66)], .003, 'passepoil', 4)
    for i in range(4):   # la cantonnière : quatre festons et leur frange d'or
        l = 3.6/4; cx = -1.8+l*(i+.5); U = np.linspace(-1, 1, 33); T_ = np.linspace(0, 1, 13); f = lambda u, t: (cx+u*l/2*1.03, -.16-.045*math.sin(pi*t)*(1-u*u)-.012*math.cos(t*6*pi)*(1-u**4), zt+.03-.10*t-.19*t*(1-u*u)); nappe([[f(u, t) for u in U] for t in T_], 'rideau', [(u*l*.5, t*.42) for t in T_ for u in U], vers=(0, -1, 0))
        bas = [np.array(f(u, 1)) for u in np.linspace(-1, 1, 45)]; tube(bas, .005, 'passepoil', 6); [tube([p, p-[0, 0, .035]], .0032, 'passepoil', 4) for p in bas]
    for q in (-2, -1, 0, 1, 2):
        cx = q*.9; w = .1 if abs(q) < 2 else .13; U = np.linspace(-1, 1, 13); T_ = np.linspace(0, 1, 10); L_ = .33 if abs(q) < 2 else .5; nappe([[(cx+u*w*(.45+.55*t), -.185-.02*math.cos(u*4*pi), zt+.03-L_*t*(1-.22*abs(u))) for u in U] for t in T_], 'rideau', [(u*.12, t*.4) for t in T_ for u in U], vers=(0, -1, 0)); boule(cx, -.19, zt+.02, .026, 'passepoil', (1, .6, 1))
# ------------------------------------------------------------------ le bow-window : trois croisées, leur allège, les radiateurs de fonte
def croisee(w, h, z0):
    e = .06; [bx(s*(w/2-e/2)-e/2, s*(w/2-e/2)+e/2, -.05, .06, z0, z0+h, 'boiserie', .01) for s in (-1, 1)]; bx(-w/2, w/2, -.05, .06, z0+h-e, z0+h, 'boiserie', .01); bx(-w/2, w/2, -.05, .06, z0, z0+e, 'boiserie', .01); bx(-w/2-.02, w/2+.02, -.16, .05, z0-.045, z0+.005, 'boiserie', .014); lisr([(x, -.15, z0-.06) for x in (-w/2, 0, w/2)], .009, 'boiserie')
    bw = (w-2*e)/2; b = .05
    for s in (-1, 1):
        x0, x1 = sorted((0, s*bw)); z1, z2 = z0+e, z0+h-e
        for p, q, a, c in ((x0, x1, z1, z1+.09), (x0, x1, z2-b, z2), (x0, x0+b, z1, z2), (x1-b, x1, z1, z2)): bx(p, q, -.035, .025, a, c, 'boiserie', .012)
        with G.at(0, -.035, 0): profil([(x0+b, z1+.09), (x1-b, z1+.09), (x1-b, z2-b), (x0+b, z2-b)], [(-.014, 0), (-.01, .007), (-.003, .007), (0, 0), (.006, -.012), (.012, -.03)], 'boiserie')
        for k in (1, 2): zz = z1+.09+(z2-b-z1-.09)*k/3; bx(x0+b, x1-b, -.022, .012, zz-.012, zz+.012, 'boiserie', .007)
        for z in (z1+.2, z2-.2): lathe(s*(bw-.004), -.045, z-.03, [(.008, 0), (.008, .06), (.004, .066), (.005, .074), (0, .08)], 'laiton', 10)
    bx(-.022, .022, -.055, -.02, z0+e, z0+h-e, 'boiserie', .012); tube([(0, -.066, z0+.1), (0, -.066, z0+h-.1)], .0065, 'laiton', 8); [boule(0, -.066, z, .011, 'laiton', nu=8, nv=5) for z in (z0+.1, z0+h-.1, z0+h*.27, z0+h*.73)]
    zc = z0+h*.47; lathe(0, -.062, zc-.06, [(.0, 0), (.016, .01), (.02, .06), (.016, .11), (0, .12)], 'laiton', 14); lisr([(0, -.08, zc), (.012, -.1, zc-.01), (.02, -.105, zc-.05), (.018, -.1, zc-.1)], [.008, .008, .009, .006], 'laiton'); boule(.018, -.1, zc-.105, .012, 'laiton')
def radiateur(w, h):
    n = round(w/.062)
    for i in range(n):
        x = -w/2+w*(i+.5)/n
        for y in (-.11, -.045): lisr([(x, y, .05), (x, y, .09), (x, y, h-.07), (x, y, h-.03)], [.026, .019, .019, .026], 'fonte', 10, 3)
        boule(x, -.078, h-.022, .03, 'fonte', (1, 1.9, .75), 10, 6); boule(x, -.078, .06, .028, 'fonte', (1, 1.9, .7), 10, 6); boule(x, -.131, h*.5, .008, 'fonte', (1, .5, 3.2), 6, 5); boule(x, -.131, h*.5+.04, .006, 'fonte', (1, .5, 1.6), 6, 4)
    for s in (-1, 1): lisr([(s*(w/2-.03), -.08, .06), (s*(w/2-.03), -.12, .03), (s*(w/2-.03), -.14, 0)], [.02, .014, .018], 'fonte')
    lathe(w/2+.03, -.08, .05, [(.012, 0), (.012, .03), (.02, .035), (.02, .06), (.008, .065)], 'laiton', 12); tube([(w/2-.02, -.08, .065), (w/2+.03, -.08, .065)], .011, 'laiton', 8); tube([(w/2+.03, -.08, 0), (w/2+.03, -.08, .05)], .01, 'fonte', 8)
mat('fonte', '#ece0c2', .35, .4)
with G.at(-XM, 0, 0, pi/2):
    PB = [(-1.3, .1), (-.65, .9), (.65, .9), (1.3, .1)]
    for (xa, ya), (xb, yb) in zip(PB, PB[1:]):
        lg = math.hypot(xb-xa, yb-ya)
        with G.at((xa+xb)/2, (ya+yb)/2, 0, math.atan2(yb-ya, xb-xa)):
            croisee(lg-.1, 1.95, .5); bx(-lg/2, lg/2, .0, .05, 0, .47, 'boiserieF', .004, .12); radiateur(lg-.3, .40); bx(-lg/2, lg/2, -.02, .05, 2.44, H, 'platre', .004)
    for x, y in PB: lathe(x, y, 0, [(.085, 0), (.085, .1), (.072, .12), (.07, 2.35), (.085, 2.38), (.09, 2.45), (.09, H)], 'boiserie', 20, L=.2)
    V = [(-1.35, 0, 2.56), (1.35, 0, 2.56), (.7, .95, 2.56), (-.7, .95, 2.56)]; nappe([[V[0], V[1]], [V[3], V[2]]], 'platre', vers=(0, 0, -1))
    for s in (-1, 1): nappe([[(s*1.37, -.006, 0), (s*1.29, .1, 0)], [(s*1.37, -.006, H), (s*1.29, .1, H)]], 'boiserie', vers=(-s, -.3, 0)); 
    nappe([[(-1.37, -.004, 2.40), (1.37, -.004, 2.40)], [(-1.37, -.004, 2.5), (1.37, -.004, 2.5)]], 'platre', vers=(0, -1, 0)); nappe([[(-1.37, 0, 2.47), (1.37, 0, 2.47)], [(-1.37, .12, 2.47), (1.37, .12, 2.47)]], 'platre', vers=(0, 0, -1))
# ------------------------------------------------------------------ la porte : chambranle mouluré et son fronton
CHA = [(0, 0), (0, .034), (.012, .04), (.03, .04), (.038, .03), (.06, .026), (.08, .026), (.09, .034), (.105, .03), (.118, .012), (.122, 0)]
with G.at(XM, 0, 0, -pi/2):
    profil([(-2.76, 0), (-2.76, 2.22), (-1.80, 2.22), (-1.80, 0)][::-1], CHA, 'boiserie', ferme=False); bx(-1.93, -1.795, -.05, 0, 0, .2, 'boiserie', .01); bx(-2.75, -1.76, -.05, 0, 2.215, 2.36, 'boiserie', .01); nappe([[(-2.75, -s, z), (-1.74, -s, z)] for s, z in ((.0, 2.34), (.052, 2.345), (.06, 2.36), (.085, 2.375), (.09, 2.39), (.09, 2.405), (0, 2.41))], 'boiserie', vers=(0, -1, 0)); lathe_ = 0
    boule(-2.27, -.055, 2.285, .03, 'or', (1, .5, 1)); [lisr([(-2.27+s*.03, -.055, 2.285), (-2.27+s*.12, -.058, 2.315), (-2.27+s*.22, -.056, 2.275), (-2.27+s*.33, -.055, 2.3), (-2.27+s*.3, -.055, 2.31)], [.008, .010, .008, .006, .004], 'or', 6) for s in (-1, 1)]; bx(-2.75, -2.71, -.03, .2, 0, 2.1, 'boiserie', .004)
# ------------------------------------------------------------------ la niche aux étagères : boiserie, livres reliés, cassettes, bibelots
mat('cuirR', '#7c2620', .3, .45); mat('cuirV', '#2f4f3a', .3, .45); mat('cuirB', '#28406a', .3, .45); mat('cuirF', '#8a5a30', .3, .45); mat('cuirC', '#d8bf8c', .3, .5); mat('porc', '#f0eee6', .7, .12); mat('porcB', '#3c62a0', .7, .12); mat('photo', '#cdb898', .2, .5)
with G.at(-2.25, YM, 0):
    nappe([[(-.45, .29, 0), (.45, .29, 0)], [(-.45, .29, 2.1), (.45, .29, 2.1)]], 'acajouF', vers=(0, -1, 0)); [nappe([[(s*.448, 0, 0), (s*.448, .3, 0)], [(s*.448, 0, 2.1), (s*.448, .3, 2.1)]], 'acajou', vers=(-s, 0, 0)) for s in (-1, 1)]; nappe([[(-.45, 0, 2.098), (.45, 0, 2.098)], [(-.45, .3, 2.098), (.45, .3, 2.098)]], 'acajou', vers=(0, 0, -1)); bx(-.45, .45, .0, .3, 0, .06, 'acajou')
    profil([(-.55, 0), (.55, 0), (.55, 2.2), (-.55, 2.2)], [(0, 0), (0, .04), (.012, .048), (.035, .048), (.045, .034), (.075, .03), (.085, .036), (.1, .02), (.102, 0)], 'boiserie'); profil([(-.505, .045), (.505, .045), (.505, 2.155), (-.505, 2.155)], [(.004, .036), (.01, .046), (.018, .046), (.024, .034)], 'or'); boule(0, -.05, 2.15, .035, 'or', (1.2, .5, 1)); [lisr([(s*.03, -.05, 2.15), (s*.1, -.054, 2.185), (s*.18, -.05, 2.15), (s*.24, -.05, 2.165)], [.009, .011, .007, .004], 'or', 6) for s in (-1, 1)]
    lisr([(0, .0, 2.12), (0, -.09, 2.14), (0, -.12, 2.09)], [.007, .006, .006], 'laiton'); tube([(-.13, -.115, 2.075), (.13, -.115, 2.075)], .017, 'laiton', 12); [boule(s*.13, -.115, 2.075, .018, 'laiton') for s in (-1, 1)]
    ZE = [.06, .5, 1.0, 1.42, 1.84]
    for z in ZE[1:]: bx(-.45, .45, .012, .29, z-.022, z+.012, 'acajou', .008); tube([(-.448, .012, z-.005), (.448, .012, z-.005)], .007, 'laiton', 6)
    for k, z in enumerate(ZE[:4]):
        x = -.435; ht = [.34, .37, .3, .3][k]; fin = [.43, .05, .43, .1][k]
        while x < fin:
            e = NR.uniform(.02, .042); h = ht*NR.uniform(.72, .95); c = ['cuirR', 'cuirV', 'cuirB', 'cuirF', 'cuirC'][int(NR.integers(5))]; zz = z+.013; yy = .06+NR.uniform(0, .025)
            if x+e > .44: break
            nappe([[(x+e/2-e/2*math.cos(a), yy-.012*math.sin(a), z_) for a in np.linspace(0, pi, 6)] for z_ in (zz, zz+h)], c, vers=(0, -1, 0)); bx(x, x+e, yy, .25, zz, zz+h, c, .003); bx(x+.003, x+e-.003, yy+.004, .247, zz+h-.004, zz+h+.001, 'cuirC', .001)
            for f in (.12, .2, .8, .88): lisr([(x+e/2-(e/2+.0015)*math.cos(a), yy-.0135*math.sin(a), zz+h*f) for a in np.linspace(.1, pi-.1, 5)], .0022, 'or', 4, 1)
            x += e+.0015
    lathe(.25, .13, 1.42+.012, [(.03, 0), (.034, .01), (.022, .02), (.055, .08), (.06, .13), (.03, .19), (.022, .21), (.03, .235)], 'porcB', 24, ferme=False); lathe(.25, .13, 1.42+.012, [(.0565, .078), (.061, .1), (.0615, .13)], 'porc', 24, ferme=False)
    lathe(.25, .14, .512, [(.05, 0), (.052, .01), (.02, .025), (.03, .06), (.012, .1), (.02, .12)], 'laiton', 20); boule(.25, .14, .512+.2, .085, 'cuirB', nu=24, nv=16); tube([(.25+.095*math.cos(a), .14, .712+.095*math.sin(a)) for a in np.linspace(-1.9, 1.9, 26)], .005, 'laiton', 6)
    bx(-.42, .42, .06, .24, 1.853, 1.853+.0, 'acajou') if 0 else None
    x = -.42
    while x < .40: e = .029; h = .19; c = ['noir', 'noir', 'cuirR', 'noir', 'cuirB'][int(NR.integers(5))]; bx(x, x+e, .07, .19, 1.853, 1.853+h, c, .002); bx(x+.004, x+e-.004, .068, .071, 1.853+.03, 1.853+.15, ['cuirC', 'porc', 'cuirF'][int(NR.integers(3))], .0005); x += e+.002
# ------------------------------------------------------------------ les appliques, le lustre
LUM = []
def applique(x, z=1.62):
    lathe_ = [(0, 0), (.028, .02), (.042, .08), (.03, .13), (.038, .17), (.02, .2), (0, .23)]
    with G.at(x, -.008, z-.12, sc=1): 
        with G.at(ry=0): lathe(0, 0, 0, lathe_, 'or', 16)
    boule(x, -.045, z-.02, .016, 'or'); boule(x, -.012, z-.14, .014, 'or')
    for q in (-1, 1):
        lisr([(x, -.04, z-.02), (x+q*.05, -.09, z-.085), (x+q*.11, -.12, z-.05), (x+q*.12, -.12, z)], [.009, .008, .007, .007], 'or'); lisr([(x+q*.06, -.09, z-.085), (x+q*.045, -.1, z-.05), (x+q*.065, -.1, z-.04)], [.006, .004, .003], 'or', 6)
        X_ = x+q*.12; lathe(X_, -.12, z, [(.008, 0), (.032, .01), (.034, .018), (.014, .02), (.014, .03)], 'or', 16); lathe(X_, -.12, z+.03, [(.0105, 0), (.0105, .1), (.004, .102)], 'cire', 10); lathe(X_, -.12, z+.135, [(0, 0), (.0085, .014), (.006, .032), (0, .056)], 'flamme', 10)
APP = [('droit', .15), ('droit', 1.75), ('fond', .75), ('fond', 2.1), ('face', -1.75), ('face', 1.75)]
LUM.append((np.array([-2.25, YM-.13, 2.03]), 3.2, .03)); 
for n, x in APP:
    px, py, rz, dl = MURS[n]
    with G.at(px, py, 0, rz): applique(x)
    p = rot(rz, 'z')@np.array([x, -.16, 1.84])+[px, py, 0]; LUM.append((p, 5.5, .035))
ZL = 2.12; R_ = .33
lathe(0, 0, H-.16, [(0, 0), (.03, .01), (.055, .05), (.07, .1), (.075, .148)], 'or', 24); tube([(0, 0, H-.15), (0, 0, ZL+.2)], .008, 'or', 8); lathe(0, 0, ZL-.12, [(0, 0), (.012, .01), (.02, .03), (.01, .045), (.045, .08), (.06, .12), (.03, .16), (.018, .2), (.034, .24), (.03, .27), (.012, .31), (.02, .34), (.008, .37)], 'laiton', 24)
for i in range(6):
    with G.at(rz=i*pi/3+.3):
        lisr([(.03, 0, ZL+.02), (.12, 0, ZL-.075), (.24, 0, ZL-.075), (R_, 0, ZL-.01), (R_, 0, ZL+.02)], [.009, .009, .008, .007, .007], 'laiton', 8); lisr([(.15, 0, ZL-.085), (.19, 0, ZL-.03), (.15, 0, ZL-.01), (.135, 0, ZL-.035)], [.006, .005, .004, .004], 'laiton', 6); lathe(R_, 0, ZL+.02, [(.007, 0), (.04, .012), (.042, .02), (.02, .024)], 'laiton', 16); boule(R_, 0, ZL+.085, .056, 'globe', nu=16, nv=10); LUM.append((rot(i*pi/3+.3, 'z')@np.array([R_, 0, ZL+.085]), 17., .056))
        for k in range(4): boule(R_, 0, ZL-.03-k*.026, .0095-.001*abs(k-2), 'cristal', (1, 1, 1.4), 6, 4)
        O = [(R_*math.cos(a), R_*math.sin(a), ZL+.012-.075*math.sin(a*3)) for a in np.linspace(0, pi/3, 14)]; [boule(*p, .0075, 'cristal', nu=6, nv=4) for p in O[1:-1]]
for k in range(3): r = .05-.014*k; [boule(r*math.cos(a), r*math.sin(a), ZL-.135-k*.03, .009, 'cristal', (1, 1, 1.6), 6, 4) for a in np.arange(8-2*k)*2*pi/(8-2*k)]
boule(0, 0, ZL-.235, .015, 'cristal', (1, 1, 1.5), 8, 6)
# ------------------------------------------------------------------ les meubles (chacun autour de son origine, la face vers -Y)
def capitons(W, z0, z1, y0, m, haut, pas=.17, gal=.05):
    """dossier capitonné : losanges bombés, boutons au creux ; haut(u) : le bord supérieur"""
    nu, nv = int(W/.018), int((z1-z0)/.018); P = []; UV = []; B = []; f = lambda x, z: (lambda a, b: (abs(math.sin(a))*abs(math.sin(b)))**.42)(pi*(x/pas+z/(pas*1.15))/1, pi*(x/pas-z/(pas*1.15))/1)
    for j in range(nv+1):
        r = []; v = j/nv
        for i in range(nu+1): u = i/nu*2-1; x = u*W/2; h = haut(u)-z0; z = z0+h*v; bord = (1-abs(u)**10)*(1-abs(2*v-1)**9); r.append((x, y0-.018-.10*(1-v)*0-bord*(.03+gal*f(x, z))+.07*v, z)); UV.append((x, z))
        P.append(r)
    nappe(P, m, UV, L=.3)
    for a in range(-12, 13):
        for b in range(-2, 9):
            x, z = a*pas/2, b*pas*1.15/2
            if (a+b) % 2 == 0 and abs(x) < W/2-.05:
                u = x/(W/2); h = haut(u)
                if z0+.06 < z < h-.05: v = (z-z0)/(h-z0); boule(x, y0-.018-.034*(1-abs(u)**10)+.07*v, z, .0105, 'passepoil', (1, .6, 1), 8, 5)
def pied_tourne(x, y, h=.17): lathe(x, y, 0, [(.014, 0), (.018, .01), (.015, .03), (.024, .06), (.034, .1), (.036, .12), (.024, .13), (.034, .14), (.036, h)], 'acajou', 18)
def assise(W, places):
    d = .39
    for sx in (-1, 1): pied_tourne(sx*(W/2-.07), -.33); lisr([(sx*(W/2-.07), .33, .18), (sx*(W/2-.06), .345, .09), (sx*(W/2-.05), .375, .0)], [.03, .022, .02], 'acajou')
    # la traverse sculptée : une accolade, sa coquille
    U = np.linspace(-1, 1, 49); g = lambda u: .17-.035*math.exp(-(u*3.2)**2)+.012*math.cos(u*6*pi)*(abs(u) < .9); w = W/2-.03
    for y0, y1 in ((-.385, -.36),): P0 = [(u*w, y0, g(u)) for u in U]; P1 = [(u*w, y0, .25) for u in U]; nappe([P0, P1], 'acajou'); nappe([[(u*w, y1, g(u)) for u in U], P0], 'acajou'); lisr([(u*w, y0-.004, g(u)+.012) for u in U[::4]], .007, 'acajou')
    for i in range(-3, 4): a = i*.36; lisr([(0, -.39, .165), (math.sin(a)*.045, -.402, .165+math.cos(a)*.05)], [.004, .0095], 'acajou', 6, 3)
    [bx(s*(W/2-.03)-.012, s*(W/2-.03)+.012, -.37, .37, .17, .25, 'acajou') for s in (-1, 1)]; bx(-W/2+.03, W/2-.03, -.365, .37, .245, .36, 'velours', .03); tube([(-W/2+.04, -.372, .252), (W/2-.04, -.372, .252)], .005, 'passepoil', 6); [boule(x, -.373, .262, .0055, 'laiton', (1, .6, 1), 6, 4) for x in np.arange(-W/2+.05, W/2-.04, .028)]
    wi = W-.30; lp = wi/places
    for i in range(places):   # les coussins d'assise, bombés, leur passepoil
        cx = -wi/2+lp*(i+.5); a, b = lp/2-.004, .315; U = np.linspace(0, 2*pi, 72, endpoint=False); f = lambda c: np.sign(c)*np.abs(c)**.28; X_, Y_ = f(np.cos(U)), f(np.sin(U)); R0 = []
        for s, z in ((.0, .355), (.9, .355), (.985, .37), (1., .40), (1., .43), (.985, .455), (.94, .478), (.8, .496), (.55, .508), (.25, .513), (.0, .514)): R0.append(np.stack([cx+a*s*X_, -.065+b*s*Y_, np.full(72, z)], 1))
        P = np.array(R0); nappe(P, 'velours', np.stack([P[..., 0], P[..., 1]+P[..., 2]], -1).reshape(-1, 2), ferme=True, L=.05)
        for z in (.385, .452): tube([(cx+(a+.001)*x, -.065+(b+.001)*y, z) for x, y in zip(np.r_[X_, X_[:1]], np.r_[Y_, Y_[:1]])], .0055, 'passepoil', 6)
    haut = lambda u: .90+(.085 if places > 1 else .10)*math.cos(u*pi/2)**.8-.05*abs(u)**6; capitons(W-.2, .44, 1., .22, 'velours', haut)
    U = np.linspace(-1, 1, 41); w = (W-.2)/2; Zh = [haut(u) for u in U]; nappe([[(u*w, .375, .2) for u in U], [(u*w, .375, z-.02) for u, z in zip(U, Zh)]][::-1], 'velours', None); lisr([(-w-.02, .33, .52)]+[(u*(w+.005), .325, haut(u)+.008) for u in np.linspace(-1, 1, 21)]+[(w+.02, .33, .52)], .026, 'acajou', 12, 5); nappe([[(u*w, .27, z-.0) for u, z in zip(U, Zh)], [(u*w, .375, z-.01) for u, z in zip(U, Zh)]], 'velours', None)
    boule(0, .31, haut(0)+.03, .032, 'acajou', (1.5, .7, 1)); [lisr([(0, .305, haut(0)+.03), (s*.06, .303, haut(0)+.052), (s*.13, .303, haut(.13/w)+.03), (s*.17, .303, haut(.17/w)+.042), (s*.155, .303, haut(.15/w)+.055)], [.014, .013, .011, .008, .006], 'acajou', 8) for s in (-1, 1)]
    [bx(s*(W/2-.12)-.045, s*(W/2-.12)+.045, .19, .37, .24, .66, 'velours', .02) for s in (-1, 1)]
    for s in (-1, 1): h = haut(1.); nappe([[(s*(w-.001), .205+.07*(z-.3)/(h-.3), z), (s*(w-.001), .38, z)] for z in np.linspace(.3, h, 6)], 'velours', vers=(s, 0, 0))   # les joues du dossier
    for s in (-1, 1):   # les accoudoirs à crosse
        xa = s*(W/2-.085); bx(xa-.055, xa+.055, -.345, .35, .25, .60, 'velours', .03); r = .078; n = 25; A = np.linspace(-pi*.75, pi*.95, n); Yv = np.linspace(-.355, .34, 16); nappe([[(xa+s*(.012+r*math.cos(a)), y, .625+r*math.sin(a)) for a in (A if s > 0 else A)] for y in (Yv if s > 0 else Yv[::-1])], 'velours', [(y, a*r) for y in Yv for a in A], vers='dehors'); 
        sp = [(xa+s*(.012+(.076-.0085*t)*math.cos(1.2+t*1.15)), -.362, .625+(.076-.0085*t)*math.sin(1.2+t*1.15)) for t in np.linspace(0, 7.2, 40)]; tube(sp, np.linspace(.011, .006, 40), 'acajou', 8); lathe_c = [(xa+s*.012+.07*math.cos(a), -.352, .625+.07*math.sin(a)) for a in np.linspace(0, 2*pi, 28, endpoint=False)]; G.add(lathe_c, [np.arange(28)[None]], 'velours', None)
        lisr([(xa-s*.03, -.362, .55), (xa-s*.05, -.366, .45), (xa+s*.02, -.366, .34), (xa+s*.015, -.366, .24)], [.012, .013, .013, .016], 'acajou'); boule(xa+s*.012, -.368, .625, .013, 'laiton', (1, .6, 1))
def coussin(x, y, z, a, m, rx, rz=0):
    with G.at(x, y, z, rz=rz, rx=rx):
        U = np.linspace(-1, 1, 21); f = lambda u, v: (1-abs(u)**2.6)**.55*(1-abs(v)**2.6)**.55; c = lambda u, v: 1-.10*(1-u*u)*abs(v)**3 if 0 else 1
        for s in (-1, 1): P = [[(u*a*(1-.09*(1-v*v)), s*.07*f(u, v), v*a*(1-.09*(1-u*u))) for u in U] for v in U]; nappe(P if s < 0 else [r[::-1] for r in P], m, [(u*a+.1, v*a) for v in U for u in (U if s < 0 else U[::-1])], L=.3)
        B = [(u*a, 0, -a*(1-.09*(1-u*u))) for u in U]+[(a*(1-.09*(1-u*u)), 0, u*a) for u in U]+[(-u*a, 0, a*(1-.09*(1-u*u))) for u in U]+[(-a*(1-.09*(1-u*u)), 0, -u*a) for u in U]; tube(B, .006, 'passepoil', 6); [boule(sx*a, 0, sz*a, .016, 'passepoil', nu=8, nv=5) for sx in (-1, 1) for sz in (-1, 1)]
G.objet('canape'); assise(2.0, 2); coussin(-.56, .02, .69, .185, 'velours2', -.32, .12); coussin(.54, .03, .68, .175, 'velours2', -.36, -.16)
G.objet('fauteuil'); assise(.95, 1)
G.objet('tapis'); nu = 21; X_ = np.linspace(-1, 1, nu); Y_ = np.linspace(-1.5, 1.5, 31); nappe([[(x, y, .013+.012*(1-max(abs(x), abs(y)/1.5)**24)) for x in X_] for y in Y_], 'tapis', [((x+1)/2, (y+1.5)/3) for y in Y_ for x in X_])
for s in (-1, 1):
    for x in np.arange(-.985, .99, .021): dx = NR.normal(0, .006); lisr([(x, s*1.495, .02), (x+dx*.5, s*1.53, .017), (x+dx, s*(1.565+NR.normal(0, .005)), .0145)], [.0045, .004, .0025], 'frange', 4, 2)
G.objet('plante'); H_ = 1.62   # le caoutchouc, dans son cache-pot de cuivre martelé
lathe(0, 0, 0, [(.13, 0), (.15, .01), (.145, .03), (.175, .1), (.2, .2), (.205, .3), (.19, .35), (.2, .365), (.212, .375), (.205, .385), (.19, .38), (.185, .34)], 'cuivre', 40, ferme=False); lathe(0, 0, .345, [(.188, 0), (0, .012)], 'terreau', 24, ferme=False)
for s in (-1, 1): tube([(s*(.2+.035*math.sin(a)), .045*math.cos(a), .27) for a in np.linspace(0, pi, 14)], .008, 'laiton', 8); boule(s*.2, .045, .27, .014, 'laiton'); boule(s*.2, -.045, .27, .014, 'laiton')
for b, (tx, ty, h) in enumerate(((0, 0, 1.62), (.12, .05, 1.28), (-.10, .08, 1.12), (.02, -.12, .98))):
    P = courbe([(tx*.2, ty*.2, .34), (tx*.5, ty*.5, .34+(h-.34)*.5), (tx, ty, h)], 8); tube(P, np.linspace(.012, .005, len(P)), 'tige', 7)
    n = int((h-.45)/.052)
    for i in range(n): t = .16+.84*(i+1)/n; p = P[min(len(P)-1, int(t*(len(P)-1)))]; a = i*2.4+b*1.1; e = .95-.55*t*(i > n-4)+.25*(1-t); d = np.array([math.cos(a)*math.cos(1.1-e*.9), math.sin(a)*math.cos(1.1-e*.9), math.sin(1.1-e*.9)+.1]); l = NR.uniform(.17, .25)*(1.05-.35*t); q = p+d*.045; tube([p, q], .0035, 'tige', 5); feuille(q, d, l, l*.5, 'feuilleC' if i > n-3 else 'feuilleV', NR.uniform(-.25, .25))
G.objet('suspendue')   # le pothos dans son macramé (l'origine est au plafond)
boule(0, 0, -.02, .02, 'laiton')
for k in range(4):
    a = k*pi/2; e = np.array([math.cos(a), math.sin(a), 0]); P = [np.array([0, 0, -.04]), e*.05+[0, 0, -.45], e*.135+[0, 0, -.83], e*.142+[0, 0, -.93], e*.11+[0, 0, -1.02], np.array([0, 0, -1.07])]; C = courbe(P, 8)
    for w in (0, pi): tube([c+.0045*np.array([math.cos(i*.9+w), math.sin(i*.9+w), 0]) for i, c in enumerate(C)], .0042, 'corde', 5)
    [boule(*(e*q+[0, 0, z]), .012, 'corde', nu=8, nv=5) for q, z in ((.06, -.5), (.095, -.66), (.136, -.86))]
for k in range(14): a = k*pi/7; tube([(.01*math.cos(a), .01*math.sin(a), -1.06), (.022*math.cos(a), .022*math.sin(a), -1.2)], .003, 'corde', 4)
lathe(0, 0, -1.06, [(.085, 0), (.095, .005), (.125, .14), (.13, .145), (.138, .15), (.138, .18), (.128, .182), (.12, .165)], 'terre', 28, ferme=False); lathe(0, 0, -.895, [(.12, 0), (0, .01)], 'terreau', 16, ferme=False)
for i in range(15):
    a = i*2.4; L_ = NR.uniform(.25, .72) if i > 3 else .12; r = .135; P = courbe([(.05*math.cos(a), .05*math.sin(a), -.89), (r*math.cos(a), r*math.sin(a), -.85), ((r+.05)*math.cos(a), (r+.05)*math.sin(a), -.95), ((r+.045)*math.cos(a+.15), (r+.045)*math.sin(a+.15), -.92-L_)], 8); tube(P, .0028, 'feuilleC', 5)
    for j in range(3, len(P), 2 if L_ > .3 else 2): b = a+(1 if j % 4 < 2 else -1)*NR.uniform(.4, 1.); l = NR.uniform(.06, .095); feuille(P[j], (math.cos(b), math.sin(b), .1), l, l*.8, 'feuilleC' if (i+j) % 3 == 0 else 'feuilleV', NR.uniform(-.4, .4), .08)
G.objet('horloge')   # l'horloge de parquet : même gabarit, la porte ouverte sur le balancier du jeu
AC = 'acajou'; mp = [(0, 0), (.006, .012), (.018, .016), (.026, .008), (.034, .006), (.04, 0)]
bx(-.28, .28, -.18, .18, .05, .29, AC, .008); bx(-.3, .3, -.2, .18, 0, .055, 'acajouF', .012); corniche([(-.28, .18), (.28, .18), (.28, -.18), (-.28, -.18)][::-1], [(-.035, .36), (-.03, .335), (-.012, .32), (0, .31), (.012, .305), (.012, .29), (0, .285)][::-1], AC)
with G.at(0, -.18, 0): profil([(-.22, .09), (.22, .09), (.22, .25), (-.22, .25)], mp, AC)
bx(-.24, .24, .13, .15, .3, 1.55, 'acajouF'); [bx(s*.22-.02, s*.22+.02, -.15, .15, .3, 1.55, AC) for s in (-1, 1)]; bx(-.24, .24, -.15, .15, .29, .40, AC); bx(-.24, .24, -.15, .15, 1.45, 1.56, AC); [bx(s*.175-.025, s*.175+.025, -.15, -.12, .4, 1.45, AC) for s in (-1, 1)]
with G.at(0, -.15, 0): profil([(-.15, .4), (.15, .4), (.15, 1.45), (-.15, 1.45)], [(-.012, 0), (-.008, .01), (0, .012), (.008, .006), (.012, 0)], 'laiton')
for s in (-1, 1):
    lathe(s*.232, -.165, .40, [(.026, 0), (.026, .02), (.018, .03), (.021, .05), (.016, .5), (.021, 1.0), (.018, 1.02), (.026, 1.03), (.026, 1.05)], AC, 18); [lathe(s*.232, -.165, z, [(.022, 0), (.025, .006), (.022, .012)], 'laiton', 16) for z in (.43, 1.41)]
corniche([(-.24, .15), (.24, .15), (.24, -.15), (-.24, -.15)][::-1], [(0, 1.5), (.01, 1.515), (.014, 1.53), (.03, 1.55), (.045, 1.56), (.05, 1.575), (.0, 1.58)], AC); bx(-.29, .29, -.14, .18, 1.57, 2.05, AC, .006)
ar = lambda w, z0, z1, n=20: [(-w, z0), (w, z0)]+[(w*math.cos(a), z1+w*.32*math.sin(a)) for a in np.linspace(0, pi, n)]
with G.at(0, -.14, 0):
    profil([(-.235, 1.6), (.235, 1.6), (.235, 2.01), (-.235, 2.01)], [(-.05, 0), (-.05, .03), (-.04, .04), (0, .04), (.008, .03), (.012, .0)], AC); q = np.linspace(0, 2*pi, 49); tube([(.187*math.cos(a), -.045, 1.8+.187*math.sin(a)) for a in q], .012, 'laiton', 10); lathe_r = [(.2*math.cos(a), -.04, 1.8+.2*math.sin(a)) for a in q[:-1]]
    for sx in (-1, 1):
        for sz in (-1, 1): X_, Z_ = sx*.185, 1.8+sz*.165; [lisr([(X_, -.044, Z_), (X_-sx*.022*math.cos(a), -.05, Z_-sz*.022*math.sin(a)), (X_-sx*.04*math.cos(a+.4), -.046, Z_-sz*.04*math.sin(a+.4))], [.004, .006, .002], 'laiton', 6, 4) for a in (0, .5, 1., 1.5)]
for s in (-1, 1): lathe(s*.262, -.175, 1.6, [(.02, 0), (.02, .02), (.013, .03), (.012, .2), (.013, .36), (.02, .37), (.02, .39)], AC, 14); boule(s*.262, -.17, 2.2, .03, 'laiton'); lathe(s*.262, -.17, 2.13, [(.016, 0), (.022, .01), (.008, .03), (.012, .045)], 'laiton', 14); lathe(s*.262, -.17, 2.225, [(.008, 0), (.004, .03), (0, .045)], 'laiton', 8)
corniche([(-.29, .18), (.29, .18), (.29, -.14), (-.29, -.14)][::-1], [(0, 2.02), (.008, 2.035), (.015, 2.045), (.028, 2.06), (.034, 2.075), (.034, 2.085), (0, 2.09)], AC)
P = ar(.27, 2.08, 2.12); V = [(x, y, z) for y in (-.15, .17) for x, z in P]; n = len(P); c = np.arange(n); G.add(V, [c[None], (c+n)[::-1][None], np.stack([c, c+n, (c+1) % n+n, (c+1) % n], 1)], AC, dehors=True); lisr([(x, -.16, z) for x, z in P[2:]], .014, AC, 8, 2); boule(0, -.165, 2.155, .03, 'laiton', (1, .5, 1)); [lisr([(s*.03, -.165, 2.15), (s*.08, -.168, 2.175), (s*.14, -.165, 2.145), (s*.17, -.163, 2.155)], [.008, .009, .006, .003], 'laiton', 6) for s in (-1, 1)]; lathe(0, 0, 2.2, [(.03, 0), (.03, .015), (.012, .03), (.028, .06), (.02, .09), (.006, .1), (0, .14)], 'laiton', 16)
G.objet('desserte')   # la desserte roulante et la télé, dans un beau coffret d'acajou (l'écran reste celui du jeu)
W_, D_, H_t = 1.05, .6, .64
for z in (.17, H_t-.0125):
    bx(-W_/2, W_/2, -D_/2, D_/2, z-.014, z+.0125, 'acajou', .008); corniche([(-W_/2, D_/2), (W_/2, D_/2), (W_/2, -D_/2), (-W_/2, -D_/2)][::-1], [(-.001, z-.012), (.005, z-.01), (.007, z-.003), (.005, z+.004), (-.001, z+.006)], 'laiton')
for sx in (-1, 1):
    for sy in (-1, 1):
        x, y = sx*(W_/2-.045), sy*(D_/2-.045); lathe(x, y, .06, [(.012, 0), (.018, .01), (.022, .03), (.014, .05), (.02, .07), (.022, .1)], 'acajou', 16); lathe(x, y, .185, [(.022, 0), (.024, .015), (.014, .03), (.02, .06), (.024, .12), (.021, .2), (.013, .30), (.018, .32), (.013, .34), (.022, .37), (.022, .42)], 'acajou', 18); tube([(x-.011, y, .027), (x+.011, y, .027)], .026, 'noir', 14); lathe(x, y, .045, [(.016, 0), (.016, .018)], 'laiton', 12); boule(x, y, .185+.045, .0165, 'laiton', (1, 1, .35), 12, 5)
K = 1.45; zb = H_t; TW, TH = .507, .79; xe, ze = -.07*K, zb+.28*K; ew, eh = .23*K, .1725*K   # (l'écran du jeu : au même endroit)
[lathe(sx*.42, sy*.13-.02, zb, [(.02, 0), (.026, .012), (.016, .03)], 'laiton', 14) for sx in (-1, 1) for sy in (-1, 1)]
bx(-TW, TW, -.175, .16, zb+.028, zb+.05, 'acajou', .01); bx(-TW, TW, -.175, .16, zb+TH-.03, zb+TH, 'acajou', .012); [bx(s*(TW-.0125)-.0125, s*(TW-.0125)+.0125, -.175, .16, zb+.045, zb+TH-.025, 'acajou', .008) for s in (-1, 1)]; bx(-TW+.02, TW-.02, .10, .14, zb+.05, zb+TH-.03, 'acajouF')
nappe([[(sx*(TW-.04)*(1-.38*t), .14+.30*t, zb+.07+(TH-.13)*(v*(1-.35*t)+.12*t)) for sx, v in ((-1, 0), (1, 0), (1, 1), (-1, 1))] for t in (0, .75, 1)], 'noir', ferme=True, vers='dehors'); bx(-(TW-.04)*.62, (TW-.04)*.62, .43, .442, zb+.15, zb+.56, 'noir', .004)
with G.at(0, -.175, 0):
    profil([(-TW+.004, zb+.032), (TW-.004, zb+.032), (TW-.004, zb+TH-.004), (-TW+.004, zb+TH-.004)], [(0, 0), (.004, .012), (.016, .012), (.022, .002), (.026, -.01)], 'laiton'); a, b, c, d = xe-ew-.03, xe+ew+.03, ze-eh-.03, ze+eh+.03
    for p in ((-TW+.02, TW-.02, zb+.045, c), (-TW+.02, TW-.02, d, zb+TH-.02), (-TW+.02, a, c, d), (b, TW-.02, c, d)): bx(p[0], p[1], .006, .03, p[2], p[3], 'acajou', .001)
    profil([(a, c), (b, c), (b, d), (a, d)], [(-.004, -.006), (0, .012), (.01, .014), (.018, .004), (.034, -.012), (.05, -.02)], 'noir'); profil([(a-.006, c-.006), (b+.006, c-.006), (b+.006, d+.006), (a-.006, d+.006)], [(0, -.006), (.002, .004), (.006, .004), (.008, 0)], 'laiton')
    xp0, xp1 = b+.022, TW-.034; bx(xp0, xp1, -.004, .02, c+.0, d, 'noir', .004); profil([(xp0, c), (xp1, c), (xp1, d), (xp0, d)], [(-.002, -.004), (0, .008), (.005, .008), (.008, .002)], 'laiton'); xm = (xp0+xp1)/2
    for z in (d-.085, d-.20):   # les deux gros boutons, crantés
        with G.at(xm, -.004, z, rx=pi/2): lathe(0, 0, 0, [(.047, 0), (.047, .004), (.036, .006)], 'laiton', 28); lathe(0, 0, .004, [(.032, 0), (.031, .022), (.026, .027), (0, .028)], 'noir', 18); lathe(0, 0, .03, [(.014, 0), (.012, .004), (0, .005)], 'laiton', 14)
        for q in range(12): an = q*pi/6; boule(xm+.041*math.cos(an), -.011, z+.041*math.sin(an), .0025, 'porc', nu=5, nv=3)
    for i in range(3): bx(xm-.045+i*.034, xm-.045+i*.034+.022, -.012, 0, d-.295, d-.28, 'porc', .003)
    bx(xp0+.012, xp1-.012, -.006, 0, c+.02, d-.33, 'cuirF', .002); [tube([(xp0+.014, -.009, z), (xp1-.014, -.009, z)], .0028, 'laiton', 5) for z in np.arange(c+.03, d-.335, .014)]
boule(0, .0, zb+TH, .05, 'noir', (1.3, 1, .5), 18, 8)
for s in (-1, 1): tube([(s*.01, 0, zb+TH+.015), (s*.25, .03, zb+TH+.46)], np.array([.0035, .002]), 'laiton', 6); boule(s*.25, .03, zb+TH+.46, .006, 'laiton', nu=6, nv=4)
nappe([[(x, y, zb+TH+.004+.0*x) for x in np.linspace(-.24, .24, 13)] for y in (-.15, .13)], 'dentelle', vers=(0, 0, 1)); [lisr([(x, -.15, zb+TH+.004), (x, -.186, zb+TH-.0), (x, -.188, zb+TH-.03-.02*abs(math.sin((x+.24)*pi/.08)))], .0028, 'dentelle', 4, 3) for x in np.arange(-.24, .241, .010)]
mat('dentelle', '#f6efdd', 0, 1)
# ================================================================== la cuisson
import time, pickle; t0 = time.time()
if LEGER:   # la version téléphone : mêmes formes, moins de facettes, la lumière reprise de la version fine
    RES, extra = pickle.load(open('/tmp/salon.pkl', 'rb')); O = {}
    for n in list(G.objs): D = dict(zip('VNUMT', _maillage(n))); copier(D, RES[n]); O[n] = D
    ecrire(f'{OUT}/salon-l.bin', O, extra); print('léger', os.path.getsize(f'{OUT}/salon-l.bin')//1024, 'Ko', sum(len(D['V']) for D in O.values()), 'sommets', sum(len(D['T']) for D in O.values()), 'triangles', round(time.time()-t0)); sys.exit()
if 'compte' in sys.argv: [print(n, len(D['V']), len(D['T']), {m: int((D['M'] == i).sum()) for i, m in enumerate(MAT) if (D['M'] == i).any()}) for n in list(G.objs) for D in [dict(zip('VNUMT', _maillage(n)))]]; sys.exit()
RES = {}; CH = (1., .80, .57)
scene(); o, D = poser('piece')
def plans():
    me = bpy.data.meshes.new('plans'); V = np.array([p for q in PL for p in q[0]]); me.from_pydata(V.tolist(), [], [list(range(i*4, i*4+4)) for i in range(len(PL))]); u = me.uv_layers.new(name='l'); u.data.foreach_set('uv', np.array([c for q in PL for c in q[2]], 'f4').ravel()); t = me.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT')
    moy = dict(sol=(.34, .15, .055), platre=MAT['platre']['c'], papier=(.55, .46, .35), boiserie=MAT['boiserie']['c']); t.data.foreach_set('color', np.array([(*moy[q[3]], 1) for q in PL for _ in range(4)], 'f4').ravel()); m = bpy.data.materials.new('plans'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'teinte'; L.new(a.outputs['Color'], N['Principled BSDF'].inputs['Base Color']); N['Principled BSDF'].inputs['Specular IOR Level'].default_value = .2; N['Principled BSDF'].inputs['Roughness'].default_value = .35
    im = bpy.data.images.new('lum', AT, AT, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; ti = N.new('ShaderNodeTexImage'); ti.image = im; N.active = ti; me.materials.append(m); p = bpy.data.objects.new('plans', me); bpy.context.scene.collection.objects.link(p); return p, im
pl, im = plans()
# (les murs percés laissent passer la lumière : un caisson derrière, le couloir et le bow-window sont repris par des panneaux)
def caisse():
    me = bpy.data.meshes.new('c'); e = .12; a, b, c = XM+e, YM+e, H+.05; V = [(x, y, z) for z in (-.05, c) for x, y in ((-a-1.5, -b), (a, -b), (a, b+.3), (-a-1.5, b+.3))]; me.from_pydata(V, [], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)]); o = bpy.data.objects.new('c', me); bpy.context.scene.collection.objects.link(o); return o
caisse()
LAMPES = [lampe(p, E, CH, r) for p, E, r in LUM]; CIEL = [surface((-XM-1.02, 0, 1.5), (0, 0, .7), 1.3, 1.8, 0, (.90, .95, 1.)), surface((-XM-.62, 1.08, 1.5), (0, -1.6, .6), .95, 1.8, 0, (.90, .95, 1.)), surface((-XM-.62, -1.08, 1.5), (0, 1.6, .6), .95, 1.8, 0, (.90, .95, 1.))]
def image(spp):
    cuire(pl, spp, True); A = np.empty(AT*AT*4, 'f4'); im.pixels.foreach_get(A); return A.reshape(AT, AT, 4)[..., :3].copy()
def doux(A, n):   # on lisse le grain sans baver sur les bords des cases ; les points cachés sous une moulure reprennent leurs voisins
    def fl(X, r_):
        for ax in (0, 1): c = np.cumsum(np.pad(X.astype('f8'), [(r_+1, r_) if q == ax else (0, 0) for q in range(3)]), axis=ax); n_ = X.shape[ax]; X = (np.take(c, np.arange(n_)+2*r_+1, ax)-np.take(c, np.arange(n_), ax))/(2*r_+1)
        return X
    lu = A.mean(-1, keepdims=True); m = (lu > 1e-5).astype('f8')
    for _ in range(2): g = fl(lu*m, 8)/np.maximum(fl(m, 8), 1e-4); m = m*(lu > g*.62)   # ce qui est bien plus sombre que son entourage est caché sous une moulure
    q = 1-m; m = m*(np.roll(q, 1, 0)+np.roll(q, -1, 0)+np.roll(q, 1, 1)+np.roll(q, -1, 1) < 3); B = A*m; w = m.copy()
    for r_ in (1, 1, 2, 2, 3, 4, 6): f = fl(w, r_); B = np.where(w > 0, B, fl(B, r_)/np.maximum(f, 1e-4)*(f > 1e-3)); w = np.maximum(w, (f > 1e-3)*1.)
    m = w
    for _ in range(n): k = [(0, 1), (0, -1), (1, 0), (-1, 0), (0, 0), (0, 0)]; t = np.minimum(B, 3*fl(B*m, 2)/np.maximum(fl(m, 2), 1e-4)); s = sum(np.roll(t*m, q, (0, 1)) for q in k); w = sum(np.roll(m, q, (0, 1)) for q in k); B = np.where(m > 0, s/np.maximum(w, 1e-6), B)
    return B
def regle(l, c):
    for q, (p, E, r) in zip(LAMPES, LUM): q.data.energy = E*l
    for q in CIEL: q.data.energy = 48*c
from PIL import Image
for nom, l, c in (('L', 1, 0), ('J', 0, 1)):
    regle(l, c); D[nom] = lisse(D, remplir(D, cuire(o, int(96*Q)))); A = doux(image(int(64*Q)), 7); Image.fromarray(enc(A)[::-1]).save(f'{OUT}/lum_{nom}.webp', quality=92, method=6); print(nom, 'moy', A[A.sum(-1) > 0].mean(0), D[nom].mean(0), round(time.time()-t0), flush=True)
RES['piece'] = D
# le reflet de la pièce : un panorama, pris du milieu
regle(1, .12); sc = bpy.context.scene; cam = bpy.data.cameras.new('c'); cam.type = 'PANO'; cam.panorama_type = 'EQUIRECTANGULAR'; oc = bpy.data.objects.new('c', cam); oc.location = (0, 0, 1.3); oc.rotation_euler = (pi/2, 0, 0); sc.collection.objects.link(oc); sc.camera = oc; sc.render.resolution_x, sc.render.resolution_y = 1024, 512; sc.cycles.samples = int(64*Q); sc.cycles.use_denoising = True; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.filepath = '/tmp/env_salon.exr'
mb = bpy.data.materials.new('gl'); mb.use_nodes = True
for p, E, r in LUM:   # (les flammes et les globes, visibles dans les reflets)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=max(r, .04), location=p, segments=16, ring_count=8); s = bpy.context.object; s.data.materials.append(mb); s.visible_shadow = s.visible_diffuse = False
mb.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, .72, .4, 1); mb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9
bpy.ops.render.render(write_still=True); e = bpy.data.images.load('/tmp/env_salon.exr'); A = np.empty(1024*512*4, 'f4'); e.pixels.foreach_get(A); Image.fromarray(enc(A.reshape(512, 1024, 4)[..., :3])[::-1]).save(f'{OUT}/reflet.webp', quality=88, method=6); print('reflet', round(time.time()-t0), flush=True)
# les meubles : une lumière douce et chaude, posés sur un sol (l'ombre qu'ils y font est gardée à part)
OMB = {}
for nom in ('canape', 'fauteuil', 'tapis', 'plante', 'suspendue', 'horloge', 'desserte'):
    scene(); o, D = poser(nom); fond((1., .80, .58), .28); v = D['V']
    surface((0, -.9, 2.7), (0, 0, .4), 1.6, 1.6, 34, CH); surface((-1.6, -1.6, 2.3), (0, 0, .5), .8, .8, 11, CH); surface((1.8, -.8, 2.2), (0, 0, .5), .6, .6, 7, CH)
    if nom != 'suspendue':
        bpy.ops.mesh.primitive_plane_add(size=1); s = bpy.context.object; s.scale = (6, 6, 1); s.location = (0, 0, -.001); bpy.ops.object.transform_apply(location=False, scale=True); me = s.data; m = bpy.data.materials.new('s'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.3, .15, .07, 1); me.materials.append(m)
    D['L'] = lisse(D, remplir(D, cuire(o, int(96*Q))), r=.02)
    if nom not in ('suspendue', 'tapis'):   # l'ombre au sol : une carte, 40 cm de marge
        mn, mx = v[:, :2].min(0)-.4, v[:, :2].max(0)+.4; n = 128; me = bpy.data.meshes.new('om'); X_, Y_ = np.meshgrid(np.linspace(mn[0], mx[0], n), np.linspace(mn[1], mx[1], n)); P = np.c_[X_.ravel(), Y_.ravel(), np.full(n*n, .004)]; j, i = np.mgrid[0:n-1, 0:n-1]; me.from_pydata(P.tolist(), [], np.stack([j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i], -1).reshape(-1, 4).tolist()); me.color_attributes.new('cuit', 'FLOAT_COLOR', 'POINT'); me.materials.append(bpy.data.materials['cuit']); p = bpy.data.objects.new('om', me); bpy.context.scene.collection.objects.link(p)
        a = cuire(p, int(64*Q)).mean(1); o.hide_render = True; b = cuire(p, int(24*Q)).mean(1); k = (.30+.70*np.clip(a/np.maximum(b, 1e-5), 0, 1)**.7).reshape(n, n); bd = np.minimum(1, 6*np.minimum.reduce([np.linspace(0, 1, n), np.linspace(1, 0, n)])); k = 1-(1-k)*bd[None]*bd[:, None]; o.hide_render = False; p.hide_render = True
        from PIL import ImageFilter; Image.fromarray((k**.4545*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.2)).save(f'{OUT}/ombre_{nom}.webp', quality=85); OMB[nom] = [float(mn[0]), float(mx[0]), float(mn[1]), float(mx[1])]
    fond((.80, .90, 1.), .55); [setattr(q.data, 'energy', 0) for q in bpy.context.scene.objects if q.type == 'LIGHT']; D['J'] = lisse(D, remplir(D, cuire(o, int(48*Q))), r=.02); RES[nom] = D; print(nom, len(v), len(D['T']), 'L', D['L'].mean(0), 'J', D['J'].mean(0), round(time.time()-t0), flush=True)
extra = dict(atlas=AT, ombres=OMB, lumieres=[[float(p[0]), float(p[2]), float(-p[1]), r] for p, E, r in LUM], plans=[dict(p=[[float(v[0]), float(v[2]), float(-v[1])] for v in q[0]], uv=[[float(a) for a in c] for c in q[1]], l=[[float(a) for a in c] for c in q[2]], m=q[3], n=[float(q[4][0]), float(q[4][2]), float(-q[4][1])]) for q in PL])
ecrire(f'{OUT}/salon.bin', RES, extra); pickle.dump((RES, extra), open('/tmp/salon.pkl', 'wb')); print('fini', os.path.getsize(f'{OUT}/salon.bin')//1024, 'Ko', {n: len(D['V']) for n, D in RES.items()}, sum(len(D['T']) for D in RES.values()), 'triangles', round(time.time()-t0))

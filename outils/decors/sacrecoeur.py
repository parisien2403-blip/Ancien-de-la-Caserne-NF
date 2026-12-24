# Le Sacré-Cœur de Montmartre en 1990, d'après le vrai : la basilique romano-byzantine de Paul Abadie, en pierre blanche de Château-Landon
#   python sacrecoeur.py <dossier> [échantillons] [leger|compte]     Repère : x à droite quand on la regarde, -y vers les escaliers (le porche est à y = -20), z en haut ; le grand dôme est à l'aplomb de (0, 8)
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *
import gothique, sculpt
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/sacrecoeur.pkl'
for n, c, t, e in (('mur', '#f4f1e9', 'assise', 4.), ('mur2', '#e9e5db', 'assise', 4.), ('taille', '#f6f3ec', 'taille', 1.6), ('sculpte', '#f8f5ee', 'taille', 1.6), ('statue', '#f3efe6', 'taille', 1.6), ('ecaille', '#efebe1', 'taille', 1.6), ('ecaille2', '#e4dfd3', 'taille', 1.6), ('dalleT', '#dcd7ca', 'taille', 1.6), ('bronze', '#4d4231', 'taille', 1.6), ('bronze2', '#6f6146', 'taille', 1.6), ('cloche', '#5a4a30', 'taille', 1.6), ('or', '#c79b3b', 'taille', 1.6)): mat(n, c, tex=t, ech=e)
for i, c in enumerate(('#232a36', '#2c2830', '#302d28', '#262e2c', '#2a2834', '#252d38', '#302a28', '#2d2d2c')): mat(f'v{i}', c)
Lf = lambda a, b: b if LEGER else a
S2 = (-1, 1); A = np.array
P1 = lambda cx, hs, hw: Og(cx, hs, hw, 0.)   # le plein cintre
def autour(R, n, a0=0., a1=2*pi, x=0, y=0):   # n facettes autour d'un axe : chaque plan regarde dehors
    for i in range(n): a = a0+(a1-a0)*(i+.5)/n; yield i, a, G.at(x+R*math.cos(a), y+R*math.sin(a), 0, rz=a+pi/2)
def modillons(x0, x1, y, z, pas=.8, h=.42, s=.42, m='taille'):   # les consoles sous la corniche, taillées en quart de rond
    if LEGER: return
    n = max(1, round((x1-x0)/pas))
    for x in x0+(np.arange(n)+.5)*(x1-x0)/n: nappe([[(x+q, y-s*k, z-h*(1-t)) for q in (-.13, .13)] for k, t in ((0, 0), (.45, .12), (.85, .5), (1, 1))], m, vers=(0, -1, -.3)); [nappe([[(x+q, y, z-h), (x+q, y-s*.45, z-h*.88)], [(x+q, y, z), (x+q, y-s, z)]], m, vers=(q, 0, 0)) for q in (-.13, .13)]
def corn(x0, x1, y, z, e=.6, arc=True, m='taille'):   # la corniche : la bande d'arcatures lombardes, les modillons, la doucine
    r = 0 if LEGER else 1; nappe([[(x, y-s, z+h) for x in np.linspace(x0-0*e, x1+0*e, max(2, int((x1-x0)/3)))] for s, h in ((0, 0), (e*.72, .02), (e*.78, .16), (e*.92, .24), (e, .42), (e, .52), (0, .60))], m, vers=(0, -1, .1)); modillons(x0, x1, y, z, s=e*.7)
    for q, X in ((-1, x0), (1, x1)): nappe([[(X, y, z), (X, y-e*.72, z+.02)], [(X, y, z+.60), (X, y-e, z+.50)]], m, vers=(q, 0, 0))
    if arc and r:
        n = max(1, round((x1-x0)/1.05)); w = (x1-x0)/n; T = np.linspace(0, pi, 6); r_ = w*.36
        for i in range(n):
            cx = x0+(i+.5)*w; ar = [(cx+r_*math.cos(t), z-1.12+r_*math.sin(t)) for t in T]
            nappe([[(x, y-.13, zz) for x, zz in [(cx+w/2, z-1.12)]+ar+[(cx-w/2, z-1.12)]], [(x, y-.13, z-.42) for x in np.linspace(cx+w/2, cx-w/2, 8)]], m, vers=(0, -1, 0)); nappe([[(x, y-.13, zz) for x, zz in ar], [(x, y, zz) for x, zz in ar]], m, vers=(0, 0, -1))
        for i in range(n+1): x = x0+i*w; lathe(x, y-.10, z-1.42, [(.02, 0), (.13, .16), (.16, .30)], m, 6)
        bx(x0, x1, y-.17, y, z-.44, z-.32, m, .02, L=3)
def billettes(o, off, y, e=.17, pas=.36, m='sculpte'):   # le cordon de billettes qui suit l'arc
    if LEGER: return
    R = o.hw+off; n = max(3, round(pi*R/pas))
    for t in (np.arange(n)+.5)*pi/n:
        with G.at(o.cx+R*math.cos(t), y, o.hs+R*math.sin(t), ry=-t): bx(-e/2, e/2, -e*.8, .02, -e*.52, e*.52, m, .02, L=9)
def chapiteau(x, y, z, r, h, m='sculpte'):   # la corbeille à deux rangs de feuilles, le tailloir
    lathe(x, y, z, [(r*1.18, 0), (r*1.02, h*.08), (r*1.08, h*.3), (r*1.55, h*.72), (r*1.62, h*.78)], m, 8); bx(x-r*1.85, x+r*1.85, y-r*1.85, y+r*1.85, z+h*.78, z+h, m, .02, L=9)
    if not LEGER and r > .15 and sculpt.FIN > .7: [feuille((x+r*1.02*math.cos(a), y+r*1.02*math.sin(a), z+h*k), (math.cos(a)*.35, math.sin(a)*.35, 1), h*.52, r*1.0, m, 0, .1) for k, d in ((.06, 0), (.30, pi/6)) for a in np.arange(6)*pi/3+d-pi/2 if math.sin(a) < .3]
def colo(x, y, z0, z1, r, m='taille', seg=9):   # une colonnette romane : sa base, son fût, son chapiteau
    h = min(r*4.2, (z1-z0)*.24); lathe(x, y, z0, [(r*1.7, 0), (r*1.7, r*.5), (r*1.35, r*.95), (r*1.42, r*1.25), (r, r*1.6), (r, z1-z0-h)], m, seg, L=3.); chapiteau(x, y, z1-h, r, h)
def fen(cx, zb, hs, hw, y=0, prof=.75, col_=1, k=0, grand=0):   # une baie romane : l'ébrasement à ressauts, ses colonnettes, les billettes, l'appui, le vitrail
    o = P1(cx, hs, hw); e = min(.42, hw*.34); bande(o, [(e*1.5, y), (e*1.5, y-.10), (e*.95, y-.12), (e*.9, y+.02), (e*.9, y+prof*.38), (e*.45, y+prof*.40), (e*.42, y+prof*.72), (0, y+prof*.76), (0, y+prof)], 'taille', 9, zb); tore(o, e*.62, y+prof*.30, e*.20, 'sculpte', 9, None, 6)
    billettes(o, e*1.75, y, .15 if not grand else .22, .34 if not grand else .5)
    if col_: [colo(cx+s*(hw+e*.62), y+prof*.30, zb+.02, hs+.02, e*.26 if not grand else e*.3, seg=7) for s in S2]
    bx(cx-hw-e*1.7, cx+hw+e*1.7, y-.20, y+prof, zb-.30, zb, 'taille', .04, L=3)
    with dans('verre_'+G.cur): plein(o, y+prof*.98, f'v{k % 8}', zb, 0, 7, 6)
    if not LEGER:   # la barlotière de pierre et de plomb
        [bx(cx-hw, cx+hw, y+prof*.90, y+prof*.96, z-.035, z+.035, 'ombre', .01, L=9) for z in np.arange(zb+.8, hs+hw*.4, .95)]; hw > .7 and bx(cx-.035, cx+.035, y+prof*.90, y+prof*.96, zb, hs+hw, 'ombre', .01, L=9)
    return (o, e*.9, zb)
def pil(x, y, z0, z1, w=.9, s=.45, m='mur2'):   # le pilastre d'angle, sa base et son chapiteau plat
    bx(x-w/2, x+w/2, y-s, y+.1, z0, z1, m, .04, L=9); bx(x-w/2-.10, x+w/2+.10, y-s-.10, y+.1, z0, z0+.55, 'taille', .06, L=3); bx(x-w/2-.10, x+w/2+.10, y-s-.10, y+.1, z1-.40, z1, 'taille', .06, L=3)
def oeuf(R, H, top=.16, n=24):   # le profil des dômes : un œuf, légèrement renflé au départ
    T = np.linspace(0, 1, n+1); r = np.maximum(R*top, R*(1+.055*np.sin(pi*T*.9))*np.power(np.maximum(0, 1-T**2.35), .56)); return A([(a, t*H) for a, t in zip(r, T)])
def dome(x, y, z, R, H, rangs, tour, top=.16, cotes=8):   # les écailles de pierre, rang après rang, les côtes, les bagues
    Q = oeuf(R, H, top, Lf(26, 12)); lathe(x, y, z, [tuple(q) for q in Q], 'ecaille2', Lf(max(18, tour), 14 if R < 6 else 26), L=9)
    l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; at = lambda s: (np.interp(s, l, Q[:, 0]), np.interp(s, l, Q[:, 1]))
    if not LEGER:
        S = np.linspace(0, l[-1]*.965, rangs+1); V, F = [], []; ep = min(.16, R*.030)
        for j in range(rangs):
            s0, s1 = S[j], S[j+1]; d = s1-s0; n = tour if at(s0)[0] > R*.55 else tour//2
            for k in range(n):
                a = (k+.5*(j % 2))*2*pi/n; w = pi/n*1.03; b = len(V)
                for u, q, e in ((-1, 1.12, .15), (1, 1.12, .15), (1, .42, .85), (.62, .10, 1.), (0, -.04, 1.1), (-.62, .10, 1.), (-1, .42, .85), (1, .42, 0), (.62, .10, 0), (0, -.04, 0), (-.62, .10, 0), (-1, .42, 0)):
                    r_, h_ = at(max(0, s0+d*q)); r_ += ep*e+.01; V.append((x+r_*math.cos(a+u*w), y+r_*math.sin(a+u*w), z+h_))
                F += [[b+i for i in (0, 6, 2, 1)], [b+i for i in (6, 5, 3, 2)], [b+i for i in (5, 4, 3, 3)]]+[[b+p, b+q, b+q+5, b+p+5] for p, q in ((2, 3), (3, 4), (4, 5), (5, 6))]
        V = A(V); F = A(F); c = A([x, y, z+H*.3]); q = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); d = V[F].mean(1)-c; f = (q*d).sum(1) < 0; F[f] = F[f][:, ::-1]
        G.add(V, [F], 'ecaille', L=9, ang=25)
    for k in range(cotes): a = (k+.5)*2*pi/cotes; t = max(.05, R*.020); tube([(x+(r+.03)*math.cos(a), y+(r+.03)*math.sin(a), z+h) for r, h in Q[:-2:Lf(2, 3)]], [t]*len(Q[:-2:Lf(2, 3)]), 'taille', 6, L=9)
    for f in ((.0, .33, .64) if R > 5 else (.0, .5)):
        r, h = at(l[-1]*f); e = R*.028; lathe(x, y, z+h, [(r-.05, -e), (r+e*1.6, -e*.6), (r+e*2.0, e*.3), (r+e*1.2, e*1.1), (r-.05, e*1.2)], 'taille', Lf(28, 14), L=9, ferme=False)
        if not LEGER and R > 5 and f: [boule(x+(r+e*2.)*math.cos(a), y+(r+e*2.)*math.sin(a), z+h+e*.2, .15, 'sculpte', nu=6, nv=4) for a in np.arange(32)*pi/16]
def croix(x, y, z, h, m='taille'):   # la croix pattée sur sa boule
    boule(x, y, z+h*.10, h*.12, m, nu=10, nv=7); lathe(x, y, z+h*.18, [(h*.06, 0), (h*.035, h*.10)], m, 7); e = h*.035
    bx(x-e, x+e, y-e, y+e, z+h*.24, z+h, m, .02, L=9); bx(x-h*.25, x+h*.25, y-e, y+e, z+h*.64, z+h*.64+2*e, m, .02, L=9); LEGER or [boule(x+a*h, y, z+b*h, h*.05, m, nu=7, nv=5) for a, b in ((-.26, .675), (.26, .675), (0, 1.02))]
def lanternon(x, y, z, r, h, n, m='taille'):   # la lanterne à colonnettes, ses petits arcs, son calottin d'écailles
    lathe(x, y, z, [(r*1.30, 0), (r*1.30, h*.05), (r*1.12, h*.08), (r*1.12, h*.13), (r*.55, h*.14), (r*.55, h*.60)], m, 14, L=9, ferme=False)
    with dans('verre_'+G.cur): lathe(x, y, z+h*.15, [(r*.6, 0), (r*.6, h*.42)], 'ombre', 10, ferme=False)
    R = r*.95
    for i, a, g_ in autour(R, n, 0, 2*pi, x, y):
        w = 2*R*math.tan(pi/n)
        with g_: o = P1(0, z+h*.47, w*.36); tore(o, 0, 0, w*.09, 'sculpte', 5, None, 5); nappe([[(q, 0, zz) for q, zz in o.pts(0, 5)], [(q, 0, z+h*.62) for q in np.linspace(o.hw, -o.hw, len(o.pts(0, 5)))]], m, vers=(0, -1, 0))
        b = a+pi/n; colo(x+R*1.02*math.cos(b), y+R*1.02*math.sin(b), z+h*.13, z+h*.49, r*.085, seg=6)
    lathe(x, y, z+h*.58, [(r*.9, 0), (r*1.02, .02), (r*1.05, h*.03), (r*1.22, h*.05), (r*1.22, h*.075), (r*1.0, h*.09)], m, 16, L=9, ferme=False); dome(x, y, z+h*.665, r*1.02, h*.34, 7, 14, .1, 0 if LEGER else 8)
def tambour(x, y, z, R, h, n, k0=0):   # le tambour : ses baies entre des colonnes engagées, la corniche à modillons
    lathe(x, y, z, [(R*1.12, 0), (R*1.12, h*.03), (R*1.05, h*.07), (R*1.05, h*.10)], 'taille', Lf(n*2, n), L=4, ferme=False); w = 2*R*math.tan(pi/n); hw = w*.27
    for i, a, g_ in autour(R, n, 0, 2*pi, x, y):
        with g_:
            f = fen(0, z+h*.17, z+h*.60, hw, 0, .55*min(1, R/5), 1 if R > 5 or not LEGER else 0, i+k0, R > 5); perce(-w/2, w/2, z+h*.08, z+h, 0, [f], 'mur2'); h_ = z+h; e = R*.055
            corn(-w/2, w/2, 0, h_-.62*min(1, R/5+.2), max(.3, e), R > 5)
        b = a+pi/n; r_ = R/math.cos(pi/n); c = w*.085; colo(x+r_*math.cos(b), y+r_*math.sin(b), z+h*.08, z+h*.86, c, seg=8)
def assise(x0, x1, y, z, m='taille', e=.35): nappe([[(x, y-s, z+h) for x in (x0, x1)] for s, h in ((0, .35), (e*.4, .30), (e, .05), (e, -.12), (e*.5, -.28), (0, -.34))], m, vers=(0, -1, 0))   # un cordon mouluré
def pinacle(x, y, z, r, h):   # le clocheton : quatre arcs, un cône d'écailles, sa boule
    lathe(x, y, z, [(r*1.2, 0), (r*1.2, h*.05), (r, h*.08), (r, h*.42), (r*1.25, h*.46), (r*1.25, h*.51), (r*1.0, h*.53), (r*.62, h*.76), (r*.12, h*.94)], 'taille', 10, L=9); boule(x, y, z+h*.97, r*.22, 'sculpte', nu=7, nv=5)
    LEGER or [tube([(x+r*1.0*math.cos(a+d), y+r*1.0*math.sin(a+d), z+h*q) for d, q in ((-.3, .1), (-.3, .3), (-.15, .37), (0, .39), (.15, .37), (.3, .3), (.3, .1))], r*.07, 'sculpte', 4) for a in np.arange(4)*pi/2]
def pan(a, b, c, d, n=6):   # un toit de dalles de pierre, à ressauts, rang sur rang (a-b : l'égout, c-d : le faîte)
    a, b, c, d = map(A, (a, b, c, d)); N_ = np.cross(b-a, c-a).astype(float); N_ /= np.linalg.norm(N_); N_ *= 1 if N_[2] > 0 else -1; P = []
    for i in range(Lf(n, 1)): t0_, t1 = i/Lf(n, 1), (i+1)/Lf(n, 1); P += [[a+(c-a)*t+N_*e, b+(d-b)*t+N_*e] for t, e in ((t0_, .16), (t1, .04))]
    nappe(P, 'dalleT', vers=tuple(N_), L=3.2)
def grille_arcs(x0, x1, y, z, h, n, m='taille'):   # le parapet ajouré : une file de petits arcs
    bx(x0, x1, y-.16, y+.16, z, z+.16, m, .02, L=3); bx(x0, x1, y-.20, y+.20, z+h-.18, z+h, m, .04, L=3); n = max(1, n if not LEGER else n//2); w = (x1-x0)/n
    for i in range(n+1): lathe(x0+i*w, y, z+.14, [(.085, 0), (.06, .08), (.06, h*.45), (.10, h*.52)], m, 6)
    for i in range(n): o = P1(x0+(i+.5)*w, z+h-.22-w*.36, w*.36); nappe([[(q, y-.07, zz) for q, zz in o.pts(0, 5)], [(q, y-.07, z+h-.16) for q in np.linspace(o.cx+w/2, o.cx-w/2, len(o.pts(0, 5)))]], m, vers=(0, -1, 0)); LEGER or nappe([[(q, y+e, zz) for q, zz in o.pts(0, 5)] for e in (-.07, .07)], m); nappe([[(q, y+.07, zz) for q, zz in o.pts(0, 5)], [(q, y+.07, z+h-.16) for q in np.linspace(o.cx+w/2, o.cx-w/2, len(o.pts(0, 5)))]], m, vers=(0, 1, 0))
def triplet(cx, y, z0, hs, R, k=0):   # la grande baie des bras : sous un arc profond, trois fenêtres hautes et leur oculus
    O = P1(cx, hs, R); bande(O, [(.95, y), (.95, y-.16), (.62, y-.18), (.60, y+.05), (.40, y+.07), (.38, y+.42), (.05, y+.45), (0, y+.95)], 'taille', 16, z0); tore(O, .50, y+.0, .13, 'sculpte', 16, None, 7); tore(O, .22, y+.38, .13, 'sculpte', 16, None, 7); billettes(O, .82, y-.14, .24, .52)
    for s in S2: colo(cx+s*(R+.50), y+.0, z0, hs, .17); colo(cx+s*(R+.22), y+.38, z0, hs, .15)
    with G.at(0, y+.95, 0): F_ = [fen(cx, z0+.5, hs+R*.10, R*.235, 0, .5, 1, k), *[fen(cx+s*R*.62, z0+.5, hs-R*.42, R*.20, 0, .5, 1, k+1+(s > 0)) for s in S2]]; w = F_[0][0].hw+F_[0][1]; [perce(*sorted((cx+s*w, cx+s*R)), z0-.1, hs, 0, [F_[1+(s > 0)]], 'mur2') for s in S2]; nappe([[(cx+x, 0, z) for x in (-w, w)] for z in (z0-.1, z0+.5)], 'mur2', vers=(0, -1, 0))
    with G.at(0, y+.95, 0):   # le haut du mur, sous l'arc, autour de la fenêtre du milieu
        w = F_[0][0].hw+F_[0][1]
        for s in S2: X = np.linspace(w, R, 9); nappe([[(cx+s*x, 0, hs+t*(math.sqrt(max(0, R*R-x*x))+.12)) for x in X] for t in np.linspace(0, 1, 5)], 'mur2', vers=(0, -1, 0))
        X = np.linspace(-w, w, 11); nappe([[(cx+x, 0, F_[0][0].haut(cx+x, F_[0][1])+t*(math.sqrt(R*R-x*x)+.12+hs-F_[0][0].haut(cx+x, F_[0][1]))) for x in X] for t in (0, .5, 1)], 'mur2', vers=(0, -1, 0))
        for s in S2:
            if not LEGER: cercle(R*.15, -.05, .06, n=22, x=cx+s*R*.56, z=hs+R*.32); cercle(R*.07, -.05, .04, n=14, x=cx+s*R*.56, z=hs+R*.32)
    return (O, .60, z0)
def pignon(W, zb, zt, y, trou=None):   # le mur du pignon, triangulaire ; les rampants moulurés et leurs modillons
    n = Lf(22, 10); X = np.linspace(-W, W, n+1); H = lambda x: zb+(zt-zb)*(1-abs(x)/W)
    if trou: o, off, z0 = trou; q = o.hw+off; X = np.unique(np.r_[X[np.abs(X-o.cx) > q+.05], o.cx+np.linspace(-q, q, 13), 0].round(5))
    for a, b in zip(X, X[1:]):
        if trou and abs((a+b)/2-o.cx) < q: nappe([[(a, y, zb), (b, y, zb)], [(a, y, z0), (b, y, z0)]], 'mur', vers=(0, -1, 0)); nappe([[(x, y, min(H(x), o.haut(x, off))+t*max(0, H(x)-o.haut(x, off))) for x in (a, b)] for t in (0, .5, 1)], 'mur', vers=(0, -1, 0))
        else: nappe([[(x, y, zb+t*(H(x)-zb)) for x in (a, b)] for t in np.linspace(0, 1, 5)], 'mur', vers=(0, -1, 0))
    d = A([-W, 0, zt-zb]); d = d/np.linalg.norm(d)
    for s in S2:
        nappe([[(s*(W+.5)*(1-t), y-e, zb-.18+(zt-zb+.6)*t+h) for t in np.linspace(0, 1, 7)] for e, h in ((0, -.62), (.42, -.26), (.48, -.08), (.62, .02), (.62, .30), (.3, .42), (-.5, .42))], 'taille', vers=(0, -1, .2)); nappe([[(s*(W+.5)*(1-t), y+.5, zb-.18+(zt-zb+.6)*t+h) for t in np.linspace(0, 1, 5)] for h in (-.7, .42)], 'taille', vers=(0, 1, 0))
        for t in np.linspace(.05, .93, Lf(15, 0)):
            with G.at(s*W*(1-t), y, zb+(zt-zb)*t-.12, ry=s*math.atan2(zt-zb, W)): bx(-.13, .13, -.36, 0, -.34, 0, 'taille', .05, L=9)
# ================================================================== le Christ de la niche, qui bénit et montre son cœur
def christ_sc():
    statues.corps(ph=.4, plis=12, manteau=1); statues.tete(barbe=1, aur=1); statues.bras(1, (.150, 0, .60), (.030, -.135, .665)); statues.bras(-1, (.172, -.05, .66), (.150, -.150, .855)); boule(.012, -.128, .69, .017, 'x', (1, .6, 1.1), 8, 6)
modele('christ_sc', christ_sc, .009, 5200, 700, 1)
# ================================================================== le porche : trois arches profondes, les portes de bronze, la terrasse
G.objet('porche'); XP, YP, YF = 12.7, -20., -14.; AR = [P1(c, 8.3, 2.7) for c in (-7.4, 0, 7.4)]
perce(-XP, XP, 0, 13.9, YP, [(o, .85, 0) for o in AR])
for o in AR:
    bande(o, [(1.12, YP), (1.12, YP-.20), (.86, YP-.22), (.84, YP+.06), (.60, YP+.10), (.58, YP+.46), (.32, YP+.50), (.30, YP+.86), (0, YP+.90)], 'taille', 18, 1.25); bande(o, [(0, YP+.90), (0, -18.2), (0, -17), (0, -15.6), (0, YF)], 'mur2', 18, 0)
    for off, y in ((.72, YP+.02), (.45, YP+.40), (.16, YP+.80)): tore(o, off, y, .125, 'sculpte', 18, None, 7); [colo(o.cx+s*(o.hw+off), y, 1.25, o.hs, .145) for s in S2]
    billettes(o, .99, YP-.18, .26, .55); LEGER or [boule(o.cx+2.7*math.cos(t), YP+.95, 8.3+2.7*math.sin(t), .11, 'sculpte', nu=6, nv=4) for t in np.linspace(.1, pi-.1, 22)]
    for s in S2: nappe([[(o.cx+s*(o.hw+x), YP-e, z) for z in (0, 1.0, 1.15, 1.25)] for x, e in ((-.02, -1.0), (-.02, .25), (1.18, .25))], 'taille', vers=(-s*.3, -1, 0)); nappe([[(o.cx+s*(o.hw+x), y, 1.25) for x in (-.02, 1.18)] for y in (YP-.25, YP+1.)], 'taille', vers=(0, 0, 1))
    # le fond : la porte de bronze à deux vantaux et ses bas-reliefs, le linteau, le tympan sculpté
    y = YF-.02; mur(o.cx-2.75, o.cx+2.75, 0 if o.cx else 6.2, 11.1, YF+.25, 'mur2'); bx(o.cx-2.45, o.cx-2.05, YF-.30, YF+.3, 0, 6.6, 'taille', .05, L=2); bx(o.cx+2.05, o.cx+2.45, YF-.30, YF+.3, 0, 6.6, 'taille', .05, L=2); bx(o.cx-2.6, o.cx+2.6, YF-.38, YF+.3, 6.2, 7.1, 'sculpte', .07, L=1.5)
    LEGER or [(cercle(.24, YF-.40, .05, n=16, x=o.cx+x, z=6.65), boule(o.cx+x, YF-.38, 6.65, .10, 'sculpte', (1, .5, 1), 7, 5)) for x in np.linspace(-2.1, 2.1, 7)]
    for s in S2:
        a, b = sorted((o.cx+s*.02, o.cx+s*2.05))
        if not o.cx: G.st.append((sculpt.rot(s*pi/2*.96, 'z'), np.array([s*2.05, YF-.02, .5])-sculpt.rot(s*pi/2*.96, 'z')@np.array([s*2.05, YF-.02, 0.])))   # (celle du milieu est grande ouverte)
        bx(a, b, YF-.12, YF+.1, .05, 6.2, 'bronze', .02, L=3)
        for j in range(4):
            z0_, z1_ = .28+j*1.48, .28+j*1.48+1.32; profil([(a+.16, z0_), (b-.16, z0_), (b-.16, z1_), (a+.16, z1_)], [(-.05, 0), (-.05, .05), (0, .09), (.05, .05), (.08, .01)], 'bronze2') if 0 else [bx(*q, YF-.20, YF-.10, *r, 'bronze2', .02, L=9) for q, r in (((a+.10, b-.10), (z0_, z0_+.09)), ((a+.10, b-.10), (z1_-.09, z1_)), ((a+.10, a+.19), (z0_, z1_)), ((b-.19, b-.10), (z0_, z1_)))]
            LEGER or [pose('p_ap' if (i+j) % 2 else 'p_ange', (a+b)/2+(i-1)*.44, YF-.12, z0_+.12, .92+.10*(i == 1), 'bronze2') for i in range(3)]
        LEGER or cercle(.16, YF-.26, .028, 'or', 16, 6, o.cx+s*.30, 2.9); boule(o.cx+s*.30, YF-.22, 3.08, .07, 'or', nu=8, nv=5)
        if not o.cx: G.st.pop()
    T_ = P1(o.cx, 8.3, 2.7); tore(P1(o.cx, 8.3, 2.35), 0, YF+.05, .16, 'sculpte', 14, 7.1, 7)
    LEGER or [pose(n, o.cx+x, YF+.05, 7.12, h, 'statue') for n, x, h in (('christ_sc', 0, 2.9), ('p_ange', -.95, 2.0), ('p_ange', .95, 2.0), ('p_priant', -1.65, 1.35), ('p_priant', 1.65, 1.35))]
for c in (-3.7, 3.7):   # entre les arches : le pilastre, sa rosace, sa statue de saint
    bx(c-.42, c+.42, YP-.30, YP, 0, 11.4, 'mur2', .05, L=2.4); bx(c-.55, c+.55, YP-.42, YP, 11.2, 11.6, 'taille', .06, L=3); bx(c-.55, c+.55, YP-.42, YP, 0, 1.25, 'taille', .06, L=3)
for s in S2:   # les piles d'angle, qui portent les cavaliers
    for x in (11.45, 12.45): bx(*sorted((s*(x-.22), s*(x+.22))), YP-.28, YP, 0, 12.6, 'mur2', .05, L=2.4)
    bx(*sorted((s*11.1, s*12.8)), YP-.42, YP, 0, 1.25, 'taille', .06, L=3)
    with G.at(s*XP, (YP+YF+1.5)/2, 0, rz=s*pi/2): f = fen(0, 2.2, 8.2, 1.05, 0, .7, 1, 2); perce(-3.8, 3.8, 0, 13.9, 0, [f]); corn(-3.75, 3.75, 0, 13.4, .7); grille_arcs(-3.7, 3.6, .28, 14.0, 1.25, 7)
if not LEGER:
    for c in (-10.95, -3.7, 3.7, 10.95): cercle(.62, YP-.10, .10, n=26, x=c, z=12.25); cercle(.30, YP-.10, .06, n=18, x=c, z=12.25); [feuille((c+.12*math.cos(a), YP-.12, 12.25+.12*math.sin(a)), (math.cos(a), -.25, math.sin(a)), .48, .22, 'sculpte') for a in np.arange(8)*pi/4]
corn(-XP-.05, XP+.05, YP, 13.4, .75); nappe([[(x, y, 14.0) for x in np.linspace(-XP, XP, 9)] for y in (YP, YF)], 'dalleT', vers=(0, 0, 1)); grille_arcs(-9.1, 9.1, YP+.22, 14.0, 1.25, 17)
for s in S2: bx(*sorted((s*9.1, s*12.95)), YP-.15, -15.6, 14.0, 15.35, 'taille', .08, L=1.5); bx(*sorted((s*8.95, s*13.1)), YP-.30, -15.45, 15.35, 15.72, 'taille', .10, L=1.5); assise(*sorted((s*9.1, s*12.95)), YP-.15, 14.35)
for i in range(3): bx(-XP-.5-i*.42, XP+.5+i*.42, YP-.9-i*.42, YP+.1, -.0, .50-i*.165, 'dalleT', .03, L=2.5) if i else None
nappe([[(x, y, .02) for x in np.linspace(-XP, XP, 12)] for y in np.linspace(YP-.3, YF, 6)], 'dalleT', vers=(0, 0, 1))
# ================================================================== la façade : le grand pignon et sa baie, la niche du Christ, les deux tourelles, les ailes
G.objet('facade'); t_ = triplet(0, YF, 16.2, 21.4, 3.7, 1); perce(-9, 9, 13.9, 26.4, YF, [t_]); corn(-9, 9, YF, 25.9, .75)
for s in S2:
    for x in (5.7, 7.9): colo(s*x, YF-.12, 16.0, 24.4, .30)
    f = None; o = P1(s*6.8, 22.0, .72); tore(o, .0, YF-.05, .10, 'sculpte', 10, 16.6, 6); nappe([[(x, YF-.06, z) for x, z in o.pts(-.16, 9, 16.8)], [(x, YF-.10, z) for x, z in o.pts(-.05, 9, 16.8)]], 'taille'); LEGER or pose('apotre1' if s > 0 else 'apotre3', s*6.8, YF-.12, 17.2, 3.4, 'statue'); LEGER or console(s*6.8, YF-.15, 17.2, .42)
assise(-9, 9, YF, 15.7); ni = P1(0, 31.6, 1.5); pignon(9, 26.5, 37.2, YF, (ni, .35, 27.9))
bande(ni, [(.55, YF), (.55, YF-.22), (.36, YF-.24), (.34, YF+.12), (0, YF+.16), (0, YF+1.3)], 'taille', 14, 27.9); plein(ni, YF+1.3, 'abri', 27.9, 0, 9, 5); billettes(ni, .45, YF-.2, .20, .42); bx(-2.4, 2.4, YF-.75, YF+1.3, 27.45, 27.9, 'taille', .08, L=1.5)
for s in S2: colo(s*1.95, YF-.42, 27.9, 31.7, .20); [console(s*x, YF-.35, 27.45, .30) for x in (.9, 1.9)]
nappe([[(-2.6, YF-.72, 32.3), (0, YF-.72, 34.9), (2.6, YF-.72, 32.3)], [(-2.6, YF+.1, 32.3), (0, YF+.1, 34.9), (2.6, YF+.1, 32.3)]], 'dalleT', vers=(0, 0, 1)); [tube([(s*2.65, YF-.70, 32.25), (0, YF-.70, 34.95)], .17, 'taille', 6) for s in S2]; bx(-2.5, 2.5, YF-.72, YF, 31.75, 32.05, 'taille', .05, L=2)
nappe([[(x, YF-.55, 32.05+(z if z else 0)) for x in (-1.5*(1-z/2.6), 1.5*(1-z/2.6))] for z in (1.35, 2.5)], 'taille', vers=(0, -1, 0)); pose('christ_sc', 0, YF+.30, 28.25, 4.55, 'statue'); lathe(0, YF+.30, 27.9, [(.95, 0), (.95, .12), (.75, .20), (.75, .36)], 'taille', 12); croix(0, YF-.2, 37.4, 2.6)
if not LEGER:
    for s in S2: cercle(.85, YF-.06, .13, n=30, x=s*4.6, z=29.2); cercle(.45, YF-.06, .07, n=20, x=s*4.6, z=29.2); [boule(s*4.6+.65*math.cos(a), YF-.05, 29.2+.65*math.sin(a), .10, 'sculpte', nu=6, nv=4) for a in np.arange(10)*pi/5]
for s in S2: pan((s*9.3, YF-.4, 26.6), (s*9.3, -3.9, 26.6), (0, YF-.4, 37.3), (0, -3.9, 37.3)); nappe([[(s*9, y, z) for y in (YF, -11, -7)] for z in (17, 21.5, 26.5)], 'mur', vers=(s, 0, 0))
for s in S2:   # les tourelles rondes, leur lanterne d'arcs, leur cône d'écailles
    x, y = s*10.05, YF+.9; lathe(x, y, 13.9, [(1.55, 0), (1.55, .8), (1.35, 1.0), (1.35, 6.5), (1.5, 6.6), (1.5, 6.9), (1.32, 7.0), (1.32, 13.0), (1.55, 13.2), (1.6, 13.6), (1.2, 13.8)], 'mur2', Lf(18, 10), L=2.5, ferme=False)
    for i, a, g_ in autour(1.22, 8, 0, 2*pi, x, y):
        with g_: o = P1(0, 30.6, .36); tore(o, 0, 0, .07, 'sculpte', 6, None, 5); nappe([[(q, 0, zz) for q, zz in o.pts(0, 5)], [(q, 0, 31.7) for q in np.linspace(.5, -.5, len(o.pts(0, 5)))]], 'taille', vers=(0, -1, 0))
        b = a+pi/8; colo(x+1.32*math.cos(b), y+1.32*math.sin(b), 27.6, 30.7, .10, seg=6)
    lathe(x, y, 27.6, [(.7, 0), (.7, 4)], 'abri', 8, L=9); lathe(x, y, 31.0, [(1.12, 0), (1.12, .8)], 'taille', 12, L=9); lathe(x, y, 31.55, [(1.3, 0), (1.62, .1), (1.7, .4), (1.5, .55)], 'taille', 16, L=9, ferme=False); dome(x, y, 32.0, 1.42, 4.6, 9, 14, .08, 0); croix(x, y, 36.5, 1.5)
for s in S2:   # les ailes de la façade : la grande arcade, les fenêtres jumelles sous leur oculus
    X0, X1 = 9.0, 20.5; c = 16.3; Y = -12.5
    with G.at(0, 0, 0):
        o = P1(s*c, 11.0, 2.7); bande(o, [(.62, Y), (.62, Y-.16), (.40, Y-.18), (.38, Y+.10), (0, Y+.14), (0, Y+.55)], 'taille', 14, 2.6); tore(o, .2, Y+.05, .13, 'sculpte', 14, None, 7); [colo(s*c+q*2.9, Y+.05, 2.6, 11.0, .17) for q in S2]; billettes(o, .5, Y-.15, .2, .42)
        F_ = [fen(s*c+q*1.28, 3.4, 9.2, .82, Y+.55, .5, 1, 3+(q > 0)) for q in S2]; perce(s*c-2.7, s*c+2.7, 2.6, 11.0, Y+.55, F_, 'mur2'); plein(P1(s*c, 11.0, 2.7), Y+.55, 'mur2', 10.99, 0, 10, 4); cercle(.82, Y+.45, .15, n=26, x=s*c, z=11.75)
        with dans('verre_'+G.cur): nappe([[(s*c+r*math.cos(t), Y+.50, 11.75+r*math.sin(t)) for t in np.linspace(0, 2*pi, Lf(20, 10))] for r in (.02, .74)], 'v5', vers=(0, -1, 0))
        LEGER or [tube([(s*c, Y+.45, 11.75), (s*c+.76*math.cos(a), Y+.45, 11.75+.76*math.sin(a))], .045, 'sculpte', 5) for a in np.arange(8)*pi/4]
        bx(s*c-3.3, s*c+3.3, Y-.25, Y+.55, 2.2, 2.6, 'taille', .06, L=2); a, b = sorted((s*X0, s*X1)); perce(a, b, 0, 17.4, Y, [(o, .38, 2.6)]); corn(a, b, Y, 16.8, .7); assise(a, b, Y, 1.5, e=.3); grille_arcs(a, b, Y+.25, 17.4, 1.2, 11); pil(s*20.0, Y, 0, 15.3); pil(s*12.75, Y, 0, 15.3)
    pan((s*20.4, -12.3, 17.5), (s*20.4, 28, 17.5), (s*9, -12.3, 19.2), (s*9, 28, 19.2), 4); [nappe([[(s*20.45, y, 17.2), (s*8.9, y, 17.2)], [(s*20.45, y, 17.62), (s*8.9, y, 19.34)]], 'taille', vers=(0, v, 0)) for y, v in ((-12.25, -1), (28.05, 1))]
def recul(k, l):   # ce qu'on ne voit que de loin : moins de facettes
    sculpt.FIN = k if not LEGER else .36; gothique.F0 = k if not LEGER else .36; gothique.LM = l if not LEGER else 7.
recul(.85, 1.6)
# ================================================================== une travée des côtés (répétée douze fois) : la baie, ses colonnes, le contrefort
G.objet('travee'); W = 6.75
with G.at(0, 0, 0, rz=pi/2):
    f = fen(0, 3.6, 10.6, 1.5, 0, .95, 1, 0, 1); perce(-W/2, W/2, 0, 17.4, 0, [f]); corn(-W/2, W/2, 0, 16.8, .7); assise(-W/2, W/2, 0, 1.5, e=.3); grille_arcs(-W/2, W/2, .25, 17.4, 1.2, 6); pil(-W/2, 0, 0, 15.3, 1.3, .8); o = P1(-W/2, 13.6, .0001)
    LEGER or [cercle(.42, -.05, .08, n=20, x=q, z=13.6) for q in (-1.7, 1.7)]
# ================================================================== un bras du transept (répété deux fois)
G.objet('bras')
with G.at(17, 8, 0, rz=pi/2):
    t_ = triplet(0, 0, 19.0, 22.2, 3.0, 4); perce(-5.6, 5.6, 17.2, 26.6, 0, [t_]); pignon(5.6, 26.6, 34.2, 0); corn(-5.6, 5.6, 0, 26.1, .6); croix(0, .2, 34.5, 2.2); [colo(s*4.6, -.05, 19, 25, .26) for s in S2]; LEGER or (cercle(.8, -.05, .13, n=28, x=0, z=29.6), cercle(.4, -.05, .07, n=18, x=0, z=29.6), [tube([(0, -.05, 29.6), (.8*math.cos(a), -.05, 29.6+.8*math.sin(a))], .05, 'sculpte', 5) for a in np.arange(8)*pi/4])
    for s in S2: pan((s*5.9, -.4, 26.7), (s*5.9, 6, 26.7), (0, -.4, 34.3), (0, 6, 34.3)); nappe([[(s*5.6, y, z) for y in (0, 6)] for z in (17.2, 26.6)], 'mur', vers=(s, 0, 0))
# ================================================================== la tour carrée d'un petit dôme (répétée quatre fois)
recul(.6, 3.2); G.objet('petit'); H_ = 4.15
for i in range(4):
    with G.at(0, 0, 0, rz=i*pi/2):
        with G.at(0, -H_, 0): F_ = [fen(s*1.15, 28.6, 33.2, .70, 0, .6, 1, i+(s > 0)) for s in S2]; perce(-H_, H_, 17.2, 37.6, 0, F_); [pil(s*(H_-.42), 0, 17.2, 35.9, .85, .3) for s in S2]; assise(-H_, H_, 0, 27.2, e=.4); corn(-H_-.3, H_+.3, 0, 37.0, .6); LEGER or cercle(.42, -.04, .08, n=18, x=0, z=34.9)
    pinacle(3.75*S2[i % 2], 3.75*S2[i//2], 37.6, .52, 3.6)
nappe([[(x, y, 37.62) for x in (-4.6, 4.6)] for y in (-4.6, 4.6)], 'dalleT', vers=(0, 0, 1)); tambour(0, 0, 37.6, 3.35, 6.0, 8); dome(0, 0, 43.6, 3.55, 8.4, 15, 28, .2, 8); lanternon(0, 0, 51.7, .92, 4.0, 6); croix(0, 0, 55.4, 2.4)
# ================================================================== le grand dôme : la base carrée, le tambour, la galerie, l'œuf d'écailles, la lanterne
G.objet('grand')
with G.at(0, 8, 0):
    for i in range(4):
        with G.at(0, 0, 0, rz=i*pi/2): mur(-11.4, 11.4, 19, 36.2, -11.4); corn(-11.6, 11.6, -11.4, 35.6, .7); grille_arcs(-11.3, 11.3, -11.2, 36.2, 1.1, 18); pinacle(-11, -11, 36.2, .85, 5.0)
    nappe([[(x, y, 36.22) for x in (-11.4, 11.4)] for y in (-11.4, 11.4)], 'dalleT', vers=(0, 0, 1)); lathe(0, 0, 36.2, [(11.2, 0), (10.6, 1.0), (10.6, 1.5), (10.2, 1.7)], 'taille', Lf(32, 18), L=3, ferme=False)
    tambour(0, 0, 37.4, 9.75, 13.2, 16); lathe(0, 0, 50.6, [(10.5, 0), (10.5, .15), (9.2, .18)], 'dalleT', Lf(32, 16), L=9, ferme=False)
    n = 32
    for i, a, g_ in autour(9.45, n):   # la galerie d'où l'on voit tout Paris
        w = 2*9.45*math.tan(pi/n)
        with g_: o = P1(0, 53.2, w*.36); perce(-w/2, w/2, 53.2, 54.3, 0, [(o, 0, 53.2)], 'taille'); LEGER or tore(o, 0, -.02, .07, 'sculpte', 6, None, 5); bande(o, [(0, 0), (0, .5)], 'taille', 5); corn(-w/2, w/2, 0, 54.2, .55, False)
        b = a+pi/n; colo(9.52*math.cos(b), 9.52*math.sin(b), 50.7, 53.25, .15, seg=7); LEGER or i % 2 or None
    lathe(0, 0, 50.7, [(8.6, 0), (8.6, 4)], 'abri', Lf(32, 16), L=3, ferme=False); lathe(0, 0, 54.75, [(10.0, 0), (9.9, .25), (9.7, .9), (9.6, 1.0)], 'taille', Lf(40, 20), L=9, ferme=False)
    dome(0, 0, 55.7, 9.7, 21.2, 30, 64, .21, 16); lathe(0, 0, 76.2, [(2.2, 0), (2.9, .3), (2.9, .7), (2.5, .8)], 'taille', 20, ferme=False); lanternon(0, 0, 76.9, 2.15, 9.6, 10); croix(0, 0, 85.9, 5.2)
# ================================================================== le chevet : l'abside, sa couronne de chapelles
recul(.75, 2.); G.objet('chapelle')
def chapelle(R=3.7):
    n = 7
    for i, a, g_ in autour(R, n, -pi/2-1.95, -pi/2+1.95):
        w = 2*R*math.tan(3.9/n/2)
        with g_: f = [fen(0, 3.6, 8.8, .62, 0, .5, 1, i)] if i in (1, 3, 5) else []; perce(-w/2, w/2, 0, 14.2, 0, f); corn(-w/2, w/2, 0, 13.6, .5); assise(-w/2, w/2, 0, 1.5, e=.3)
        b = a+3.9/n/2; colo((R+.06)*math.cos(b), (R+.06)*math.sin(b), 1.6, 12.2, .20, seg=8)
    dome(0, 0, 14.2, R*.98, 4.4, 9, 26, .1, 0); croix(0, 0, 18.4, 1.6)
chapelle()
G.objet('chevet'); n = 14; R = 13.6
with G.at(0, 28, 0):
    for i, a, g_ in autour(R, n, 0, pi):
        w = 2*R*math.tan(pi/n/2)
        with g_: f = fen(0, 18.6, 22.6, .85, 0, .7, 1, i); perce(-w/2, w/2, 0, 26.4, 0, [f]); corn(-w/2, w/2, 0, 25.8, .65); assise(-w/2, w/2, 0, 17.4, e=.3)
        b = a+pi/n/2; colo((R+.05)*math.cos(b), (R+.05)*math.sin(b), 17.7, 24.4, .24, seg=8)
    Q = [(R+.4, 26.5), (R*.82, 29.2), (R*.5, 31.6), (.1, 33.2)]; nappe([[(r*math.cos(a), r*math.sin(a), z) for a in np.linspace(0, pi, Lf(21, 11))] for r, z in Q], 'dalleT', vers=(0, .3, 1)); [tube([(r*math.cos(a), r*math.sin(a), z+.05) for r, z in Q], .12, 'taille', 5) for a in np.linspace(0, pi, Lf(15, 8))]
    for s in S2: nappe([[(s*R, y, z) for y in (-9, -4, 0)] for z in (17.4, 22, 26.4)], 'mur', vers=(s, 0, 0)); pan((s*R, -8.7, 26.5), (s*R, 0, 26.5), (0, -8.7, 33.2), (0, 0, 33.2), 5); nappe([[(x, 0, z) for x in np.linspace(s*R, s*20.5, 5)] for z in np.linspace(0, 17.4, 9)], 'mur', vers=(0, 1, 0)); nappe([[(x, .02, z) for x in (s*R, s*20.5)] for z in (17.4, 18.6)], 'taille', vers=(0, 1, 0))
# ================================================================== le campanile, haut comme le dôme : la Savoyarde dans sa chambre
recul(.6, 3.2); G.objet('campanile'); H_ = 5.5
with G.at(0, 48, 0):
    for i in range(4):
        with G.at(0, 0, 0, rz=i*pi/2):
            with G.at(0, -H_, 0):
                F_ = [fen(0, 6, 11, .8, 0, .7, 1, i)]; perce(-H_, H_, 0, 15.8, 0, F_); corn(-H_, H_, 0, 15.2, .6); assise(-H_, H_, 0, 1.5, e=.35)
                F2 = [(P1(q*2.75, 31.6, .95), .30, 18) for q in (-1, 0, 1)]; [(bande(o, [(.42, 0), (.42, -.12), (.30, -.12), (.30, .1), (0, .14), (0, .5)], 'taille', 9, zb), plein(o, .5, 'mur2', zb, 0, 7, 8)) for o, _, zb in F2]; perce(-H_, H_, 15.8, 36.0, 0, F2); corn(-H_, H_, 0, 35.4, .65); [colo(q*1.375, -.02, 18, 31.7, .20) for q in S2]
                F3 = [(P1(q*2.45, 47.6, 1.35), .45, 38.4) for q in S2]
                for o, off, zb in F3: bande(o, [(.72, 0), (.72, -.16), (.47, -.18), (.45, .10), (.24, .14), (.22, .5), (0, .55), (0, 1.0)], 'taille', 12, zb); tore(o, .34, .05, .12, 'sculpte', 12, None, 7); billettes(o, .6, -.14, .2, .42); [(colo(o.cx+q*(o.hw+.34), .05, zb, 47.6, .15), colo(o.cx+q*(o.hw+.10), .55, zb, 47.6, .12)) for q in S2]; grille_arcs(o.cx-1.35, o.cx+1.35, .7, zb, 1.2, 4); [bx(o.cx-1.35, o.cx+1.35, .6, .9, z, z+.10, 'mur2', .02, L=9) for z in ()]
                perce(-H_, H_, 36.0, 54.0, 0, F3); corn(-H_-.2, H_+.2, 0, 53.4, .8); [pil(q*(H_-.5), 0, 0, 52.0, 1.1, .4) for q in S2]
        pinacle(5.0*S2[i % 2], 5.0*S2[i//2], 54.0, .75, 5.2)
    nappe([[(x, y, 38.3) for x in (-5.4, 5.4)] for y in (-5.4, 5.4)], 'dalleT', vers=(0, 0, 1)); nappe([[(x, y, 54.02) for x in (-6, 6)] for y in (-6, 6)], 'dalleT', vers=(0, 0, 1)); nappe([[(x, y, 52.6) for x in (-5.4, 5.4)] for y in (-5.4, 5.4)], 'abri', vers=(0, 0, -1))
    lathe(0, 0, 42.6, [(1.75, 0), (1.72, .15), (1.42, .8), (1.15, 1.7), (1.02, 2.5), (.86, 2.9), (.3, 3.15), (.22, 3.6)], 'cloche', 24, ferme=False); lathe(0, 0, 42.2, [(.18, 0), (.24, .25), (.07, .5), (.07, 2.6)], 'fer', 8); [bx(-5, 5, q-.18, q+.18, 46.1, 46.5, 'bois', .03, L=9) for q in (-.5, .5)]; [bx(q-.2, q+.2, -5, 5, 45.7, 46.1, 'bois', .03, L=9) for q in (-3.6, 3.6)]
    tambour(0, 0, 54.0, 4.6, 8.4, 10); dome(0, 0, 62.4, 4.85, 12.0, 20, 36, .2, 10); lanternon(0, 0, 74.2, 1.2, 5.4, 8); croix(0, 0, 79.2, 3.4)
NOMS = ['porche', 'facade', 'travee', 'bras', 'petit', 'grand', 'chapelle', 'chevet', 'campanile']; NOMS += ['verre_'+n for n in NOMS if 'verre_'+n in G.objs]
if __name__ == '__main__': finir(NOMS, OUT, 'sacrecoeur', SPP, TMP, t0, {'travee': 12, 'bras': 2, 'petit': 4, 'chapelle': 7, 'verre_travee': 12, 'verre_bras': 2, 'verre_petit': 4, 'verre_chapelle': 7})

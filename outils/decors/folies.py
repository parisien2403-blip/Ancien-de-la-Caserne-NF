# Les Folies Bergère, 32 rue Richer : la façade Art déco de 1926-1929, le grand bas-relief doré (la danseuse aux voiles, composition originale), la marquise d'or, le hall
#   python folies.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; 24,1 m de large
import os, sys; exec(open(os.path.dirname(os.path.abspath(__file__))+'/gare_nord.py').read().split("\nPLACES = []")[0])
for n, c, k in (('blc', '#d9cfba', {}), ('blc2', '#e2d9c6', {}), ('gvt', '#85897c', {}), ('gvt2', '#6d7266', {}), ('neor', '#ff4a38', {}), ('bla_', '#e9e6de', {}), ('dore', '#d8a53a', dict(refl=.6, rough=.35)), ('dore2', '#b9842a', dict(refl=.6, rough=.35)), ('trav', '#b9a083', {}), ('gran', '#4a474a', {}), ('rgl', '#8e1620', dict(refl=.5, rough=.3)), ('rgv', '#a3202a', {}), ('noi', '#17120f', {}), ('vit_', '#2c3a40', dict(refl=.6, rough=.2)), ('crme', '#f3e2bd', {}), ('tapi', '#7a1220', {}), ('lum', '#fff0c8', {}), ('zin', '#8f979b', {}), ('boi', '#4a2614', {})): mat(n, c, **k)
HT = 17.6
bt = lambda a, b, c, d, e, f, m, r=.012: lz(*sorted((a, b)), c, d, e, f, m, r, L=9)
# ------------------------------------------------------------------ le bas-relief : une carte de hauteurs, modelée forme après forme
def smin(a, b, k): h = np.clip(.5+.5*(a-b)/k, 0, 1); return a*h+b*(1-h)+k*h*(1-h)   # un maximum doux
class Relief:
    def __init__(s, w, h, n): s.q = q = max(4, round(700/n)); s.X, s.Z = np.meshgrid(np.linspace(0, w, (n-1)*q+1), np.linspace(0, h, (max(2, round(n*h/w))-1)*q+1)); s.H = np.zeros_like(s.X)
    def fin(s, k=.55):   # on adoucit, puis on ne garde qu'un point sur q
        t = np.arange(-2*s.q, 2*s.q+1); g = np.exp(-.5*(t/(k*s.q))**2); g /= g.sum(); H = np.pad(s.H, 2*s.q, 'edge'); H = np.apply_along_axis(np.convolve, 0, H, g, 'valid'); H = np.apply_along_axis(np.convolve, 1, H, g, 'valid'); s.H, s.X, s.Z = (a[::s.q, ::s.q] for a in (H, s.X, s.Z)); return s
    def pose(s, masque, haut, bord=.012): t = np.clip(masque/bord+.5, 0, 1); s.H = s.H*(1-t)+haut*t   # masque : distance signée (positive dedans)
    def eventail(s, x, z, r, pas, h0, h1, rai=0, a0=0):   # un disque en gradins (les nuages, les plumes)
        d = np.hypot(s.X-x, s.Z-z); q = (r-d)/pas; f = np.floor(q); u = q-f; g = h0+(h1-h0)*np.clip((f+np.clip(u*5, 0, 1))*pas/r, 0, 1)
        if rai: g = g+.012*np.sign(np.sin(np.arctan2(s.Z-z, s.X-x)*rai))
        s.pose(r-d, g, .02)
    def membre(s, P, R, base, k=1., kf=.02):   # un membre : un fuseau rond qui suit les points
        P = np.asarray(P, float); best = np.full_like(s.X, -9.)
        for (a, b), (r0, r1) in zip(zip(P, P[1:]), zip(R, R[1:])):
            d = b-a; t = np.clip(((s.X-a[0])*d[0]+(s.Z-a[1])*d[1])/(d@d), 0, 1); r = r0+(r1-r0)*t; e = np.hypot(s.X-a[0]-t*d[0], s.Z-a[1]-t*d[1]); best = np.maximum(best, np.where(e < r, np.sqrt(np.maximum(r*r-e*e, 0)), r-e))
        s.H = np.where(best > -.02, np.maximum(s.H, np.where(best > 0, base+k*best, s.H)), s.H)
    def courbe(s, P, R, base, k=1.): Q = lisse_p([(*p, r) for p, r in zip(P, R)], 6); s.membre([q[:2] for q in Q], [max(.01, q[2]) for q in Q], base, k)
    def voile(s, P, L0, L1, base, n, am=.022, bombe=.03):   # un ruban plissé dans le sens de la longueur
        P = np.asarray(lisse_p(P), float); dm = np.full_like(s.X, 9.); sg = np.zeros_like(s.X); la = np.ones_like(s.X); K = len(P)-1
        for i, (a, b) in enumerate(zip(P, P[1:])):
            d = b-a; l = np.hypot(*d); t = np.clip(((s.X-a[0])*d[0]+(s.Z-a[1])*d[1])/(l*l), 0, 1); e = np.hypot(s.X-a[0]-t*d[0], s.Z-a[1]-t*d[1]); c = (d[0]*(s.Z-a[1])-d[1]*(s.X-a[0]))/l; m = e < dm; dm = np.where(m, e, dm); sg = np.where(m, np.sign(c)*e, sg); u = (i+t)/K; la = np.where(m, (L0+(L1-L0)*u)*np.sin(pi*np.clip(u*.90+.06, 0, 1))**.6, la)
        q = sg/np.maximum(la, 1e-3); s.pose(la-dm, base+bombe*(1-np.clip(q, -1, 1)**2)+am*np.abs(np.cos(q*n*pi/2)), .015)
def lisse_p(P, n=9):
    P = np.asarray(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); O = []
    for i in range(1, len(Q)-2):
        a, b, c, d = Q[i-1:i+3]
        for t in np.linspace(0, 1, n, endpoint=False): O.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    return O+[P[-1]]
def danseuse(n):
    r = Relief(5.6, 5.6, n); X, Z = r.X, r.Z; an = np.arctan2(Z-4.9, X-4.7); r.H = .02+.035*np.abs(np.sin(an*15))   # les rayons d'un projecteur, en haut à droite
    r.eventail(4.75, 4.95, .55, .11, .05, .13)
    for i, (x, h) in enumerate(((3.55, 1.7), (3.95, 2.3), (4.35, 1.5), (4.75, 2.6), (5.15, 1.9), (5.5, 1.2))): r.pose(np.minimum(.19-np.abs(X-x), h-Z), .07+.02*(i % 2)+.012*np.sign(np.sin(Z*22)), .012)   # les toits de Paris en gradins
    for x, z, q in ((.2, 1.9, .95), (1.2, 1.55, .85), (5.3, .4, 1.15), (2.5, 1.0, .80), (.5, .75, 1.05), (3.9, .1, .85), (1.75, .15, .95)): r.eventail(x, z, q, .13, .05, .20)   # les nuages
    r.voile([(1.05, 5.15), (.35, 4.3), (.45, 3.1), (1.35, 2.35), (2.45, 2.55), (3.0, 3.05)], .16, .62, .12, 9); r.voile([(4.55, 4.35), (5.2, 3.75), (5.0, 2.9), (4.3, 2.5), (3.4, 2.75)], .10, .40, .12, 7)   # les deux grands voiles
    # la danseuse : la grande enjambée, le buste rejeté, les bras ouverts
    r.membre([(2.95, 2.95), (2.45, 1.95), (1.62, 1.18), (1.30, .86)], [.30, .23, .12, .05], .16, .72); r.membre([(3.0, 2.95), (4.02, 3.30), (4.42, 2.28), (4.62, 1.92)], [.31, .22, .12, .045], .20, .78)
    # la robe : une corolle plissée
    a = np.arctan2(Z-3.35, X-2.82); d = np.hypot(X-2.82, Z-3.35); R = 1.22+.09*np.cos(a*9); D = np.minimum(R-d, np.minimum(a+2.62, .10-a)*np.maximum(d, .15)); r.pose(D, .27+.10*np.sin(np.clip(d/1.25, 0, 1)*2.4)+.034*np.abs(np.sin(a*13)), .03)
    r.membre([(4.02, 3.30), (4.42, 2.28), (4.62, 1.92)], [.20, .12, .045], .24, .8)
    r.membre([(2.80, 3.20), (2.66, 3.62), (2.42, 4.05), (2.36, 4.22)], [.29, .225, .29, .25], .24, .62); r.membre([(2.12, 4.24), (2.66, 4.26)], [.13, .13], .27, .8); r.membre([(2.36, 4.2), (2.30, 4.55)], [.12, .10], .28, .8)
    r.voile([(2.10, 4.15), (2.40, 3.72), (2.82, 3.28)], .07, .10, .40, 3, .012, .02)   # l'écharpe du corsage
    r.courbe([(2.10, 4.26), (1.42, 4.50), (1.05, 5.12), (.98, 5.32)], [.125, .10, .065, .035], .26, .85); r.courbe([(2.68, 4.28), (3.50, 4.02), (4.40, 4.36), (4.62, 4.42)], [.125, .10, .06, .03], .26, .85)
    r.membre([(2.27, 4.72), (2.32, 4.84)], [.21, .235], .27, .75)   # la tête, de profil
    c = np.hypot(X-2.17, Z-4.93); r.pose(np.minimum(.30-c, 2.325+.85*np.clip(Z-5.03, 0, .2)-X), .40+.10*np.sqrt(np.clip(1-(c/.32)**2, 0, 1))+.016*np.sin((Z-4.9)*62+np.sin((X-2.1)*14)*1.6), .03); r.eventail(2.24, 4.74, .085, .03, .44, .52); r.membre([(2.41, 4.90), (2.43, 4.72), (2.42, 4.59)], [.165, .135, .070], .30, .8); r.membre([(2.545, 4.88), (2.625, 4.745)], [.022, .034], .32, .9); r.membre([(2.53, 4.675), (2.565, 4.665)], [.022, .018], .34, .9); r.membre([(2.53, 4.635), (2.555, 4.63)], [.020, .016], .34, .9)
    for d, q in (((2.42, 4.93), (2.54, 4.955)), .010), (((2.43, 4.855), (2.52, 4.865)), .016): r.membre(d, [q, q], .435, 1.)
    for i, a in enumerate(np.linspace(1.35, 3.3, 7)): x, z = 2.16+.30*math.cos(a), 4.92+.30*math.sin(a); r.membre([(x, z), (x+.42*math.cos(a+.15), z+.36*math.sin(a+.15)), (x+.56*math.cos(a+.5), z+.46*math.sin(a+.5))], [.035, .085, .03], .22, .8)   # les plumes de la coiffe
    return r.fin()
def masque_(n, rire):   # les panneaux des niches : un masque de théâtre, ses rubans
    r = Relief(1., 3.3, n); X, Z = r.X, r.Z; r.H = .02+.018*np.abs(np.sin(X*34)); s = 1 if rire else -1
    for x, z, q in ((.1, .35, .55), (.95, .2, .5), (.5, .0, .42), (.0, 1.0, .35), (1., .95, .32)): r.eventail(x, z, q, .09, .03, .11)
    r.voile([(.15, 2.5), (.30, 1.9), (.70, 1.5), (.45, 1.0)], .10, .10, .06, 5, .014); r.voile([(.88, 2.6), (.75, 1.95), (.25, 1.6), (.60, 1.2)], .09, .09, .07, 5, .014)
    e = np.hypot((X-.5)/.30, (Z-2.30)/.42); r.pose((1-e)*.3, .08+.20*np.sqrt(np.clip(1-e**2, 0, 1)), .02)
    for q in S2: d = np.hypot((X-.5-q*.12)/.075, (Z-2.38-.02*s)/.042); r.H -= .07*np.clip((1-d)*3, 0, 1); r.membre([(.5+q*.04, 2.47), (.5+q*.13, 2.51+.02*s), (.5+q*.21, 2.46-.02*s)], [.012, .016, .01], .24, .9)
    r.membre([(.5, 2.46), (.5, 2.27)], [.02, .042], .255, .8); u = (X-.5)/.14; d = np.abs(Z-2.11-s*.055*(u*u-.4))/.032; r.H -= .08*np.clip((1-d)*2, 0, 1)*np.clip((1-np.abs(u))*4, 0, 1)
    for i in range(7): a = pi*(i+.5)/7; r.membre([(.5+.29*math.cos(a), 2.42+.33*math.sin(a)), (.5+.40*math.cos(a), 2.44+.52*math.sin(a))], [.05, .035], .07, .8)
    return r.fin()
def poser_r(r, x, y, z, arc=None):
    H = r.H; nappe([[(x+a, y-h, z+b) for a, b, h in zip(*l)] for l in zip(r.X, r.Z, H)], 'dore', vers=(0, -1, 0), L=9)
# ------------------------------------------------------------------ les lettres Art déco
_a = lambda x, z, r, a, b, n=12, rz=None: [(x+r*math.cos(math.radians(t)), z+(rz or r)*math.sin(math.radians(t))) for t in np.linspace(a, b, n)]
ALPHA = {'F': (.52, [[(0, 0), (0, 1)], [(0, 1), (.52, 1)], [(0, .36), (.44, .36)]]), 'O': (1., [_a(.5, .5, .5, 0, 360, 25)]), 'L': (.50, [[(0, 1), (0, 0)], [(0, 0), (.50, 0)]]), 'I': (.0, [[(0, 0), (0, 1)]]), 'E': (.52, [[(0, 0), (0, 1)], [(0, 1), (.52, 1)], [(0, .36), (.44, .36)], [(0, 0), (.52, 0)]]),
    'S': (1.02, [lisse_p([(1.02, 1), (.84, 1), (.70, .90), (.52, .52), (.34, .10), (.20, 0), (0, 0)], 6)]), 'B': (.56, [[(0, 0), (0, 1)], [(0, 1), (.26, 1)]+_a(.26, .77, .23, 90, -90, 9)+[(0, .54)], [(0, .54), (.29, .54)]+_a(.29, .27, .27, 90, -90, 10)+[(0, 0)]]), 'R': (.58, [[(0, 0), (0, 1)], [(0, 1), (.28, 1)]+_a(.28, .72, .28, 90, -90, 10)+[(0, .44)], [(.24, .44), (.58, 0)]]), 'G': (.98, [_a(.5, .5, .5, 48, 360, 24)+[(.58, .5)]]), ' ': (.75, [])}
A2 = {**ALPHA, 'S': (.54, [_a(.27, .755, .245, 35, 270, 12)+_a(.27, .255, .255, 90, -145, 12)[1:]]), 'O': (.72, [_a(.36, .5, .36, 0, 360, 21, .5)]), 'G': (.70, [_a(.36, .5, .36, 50, 360, 20, .5)+[(.42, .5)]]), 'C': (.62, [_a(.36, .5, .36, 50, 310, 16, .5)]), 'P': (.56, [[(0, 0), (0, 1)], [(0, 1), (.28, 1)]+_a(.28, .74, .26, 90, -90, 9)+[(0, .48)]]), 'U': (.60, [[(0, 1), (0, .3)]+_a(.30, .30, .30, 180, 360, 11)+[(.60, 1)]]), 'M': (.72, [[(0, 0), (0, 1), (.36, .35), (.72, 1), (.72, 0)]]), 'H': (.58, [[(0, 0), (0, 1)], [(.58, 0), (.58, 1)], [(0, .5), (.58, .5)]]), 'A': (.66, [[(0, 0), (.33, 1), (.66, 0)], [(.12, .36), (.54, .36)]]), 'D': (.62, [[(0, 0), (0, 1), (.22, 1)]+_a(.22, .5, .40, 90, -90, 11, .5)+[(0, 0)]]), 'N': (.60, [[(0, 0), (0, 1), (.60, 0), (.60, 1)]]), '-': (.30, [[(0, .48), (.30, .48)]]), ' ': (.42, [])}
def mot(t, x, y, z, h, e, ep, fe, AL=None, esp=.33, larg=None):   # fe(polyligne) ; centré en x
    AL = AL or ALPHA; w = sum(AL[c][0]+esp for c in t)-esp; h_ = larg/w if larg else h; u = x-w*h_/2
    for c in t: l, tr = AL[c]; [fe([(u+a*h_, y, z+b*h) for a, b in p], e, ep-.004*i) for i, p in enumerate(tr)]; u += (l+esp)*h_
def plat_l(P, e, ep, m='dore', m2='dore2'):   # un trait plat, taillé dans l'épaisseur
    P = np.array([(a, c) for a, _, c in P]); y = YL; d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1)*e/2
    if np.allclose(P[0], P[-1]): n[0] = n[-1] = (n[0]+n[-1])/2
    else: P[0] -= d[0]*e/2; P[-1] += d[-1]*e/2
    A, B = P+n, P-n; nappe([[(a, y-ep, c) for a, c in A], [(a, y-ep, c) for a, c in B]], m, vers=(0, -1, 0), L=9)
    for Q, s in ((A, 1), (B, -1)): nappe([[(a, y-ep, c) for a, c in Q], [(a, y, c) for a, c in Q]], m2, vers=(s*n[0][0], 0, s*n[0][1]) if len(P) == 2 else 'dehors', L=9)
# ------------------------------------------------------------------ la façade
def cannele(x0, x1, z0, z1, y, n, m='blc', c=.06):   # une surface à cannelures concaves
    if LOIN: pan_(x0, x1, z0, z1, y, m); return
    k = F3(6, 4, 2); w = (x1-x0)/n; X = [(x0+(i+j/k)*w, y+c*math.sin(pi*j/k)) for i in range(n) for j in range(k)]+[(x1, y)]; nappe([[(x, q, z) for x, q in X] for z in (z0, z1)], m, vers=(0, -1, 0), L=9)
def pan_(x0, x1, z0, z1, y, m='blc'): nappe([[(x, y, z) for x in (x0, x1)] for z in (z0, z1)], m, vers=(0, -1, 0), L=1.6)
def fenetre(x, w, z0, z1, y):   # une fenêtre à ferronnerie dorée
    pan_(x-w, x+w, z0, z1, y, 'vit_'); [bt(x+q*w-.035, x+q*w+.035, y-.05, y, z0, z1, 'dore2', 0) for q in (-.96, .96)]; [bt(x+q*w-.018, x+q*w+.018, y-.06, y, z0, z1, 'dore', 0) for q in ((-.28, 0, .28) if not LOIN else (0,))]; [bt(x-w, x+w, y-.045, y, z0+(z1-z0)*t-.02, z0+(z1-z0)*t+.02, 'dore2', 0) for t in (.02, .33, .67, .98)]
def facette(P, z0, z1, ms):   # une moulure verticale : ses faces (x, y), une couleur par face
    for (a, b), m in zip(zip(P, P[1:]), ms): nappe([[(x, y, z) for x, y in (a, b)] for z in (z0, z1)], m, vers=(-(b[1]-a[1])*np.sign(b[0]-a[0]+1e-9), -1, 0) if abs(b[0]-a[0]) > .01 else (-np.sign(a[0]), 0, 0), L=1.6)
def facade():
    global YL
    W = 12.05; ZP = 14.25; XP = 7.25   # le grand portail en creux
    for s in S2:   # les ailes : la niche en gradins, son panneau doré, sa fenêtre
        c = s*9.5; x0, x1 = sorted((s*XP, s*W)); mur_arc(x0, x1, 4.2, HT-1.1, c, 1.16, 8.45, 'blc', .10, 4.2, (25, 13, 7))
        for k in range(1, 5): R = 1.16-.16*k; y = .10*k; A = arcade(c, R+.16, 8.45, F3(25, 13, 7), 4.2); B = arcade(c, R, 8.45, F3(25, 13, 7), 4.2); m = 'gvt' if k % 2 else 'blc2'; nappe([[(x, y, z) for x, z in A], [(x, y, z) for x, z in B]], m, vers=(0, -1, 0), L=9); nappe([[(x, y, z) for x, z in B], [(x, y+.10, z) for x, z in B]], m, vers=(0, -.01, -1), L=9)
        R = .52; r = masque_(F3(58, 32, 14), s < 0); X, Z = r.X-.5, r.Z; hs = 8.45-5.95; Z = Z*(hs+R)/3.3; w = np.where(Z > hs, np.sqrt(np.maximum(R*R-np.maximum(Z-hs, 0)**2, .0004)), R); nappe(np.stack([c+X*2*w, .50-r.H, 5.95+Z], 2), 'dore', vers=(0, -1, 0), L=9)
        bt(c-R, c+R, .30, .54, 5.80, 5.97, 'dore2'); fenetre(c, R-.01, 4.3, 5.80, .46)
        for x in (c-1.62, c+1.62):   # les petites consoles d'éclairage
            tube([(x-.36, -.10, 4.98), (x-.14, -.16, 5.08), (x+.14, -.16, 5.08), (x+.36, -.10, 4.98)], .03, 'gvt2', F3(6, 5, 4), L=9); bt(x-.13, x+.13, -.13, .02, 4.58, 4.70, 'gvt2')
        P = [(XP, 0), (XP-.02, .30), (6.95, .46), (6.60, .24), (6.20, .20), (5.85, .30), (5.55, .50), (5.15, .50)]; facette([(s*a, b) for a, b in P], 4.2, ZP, ('gvt2', 'gvt', 'blc2', 'blc2', 'gvt', 'gvt', 'blc2'))
        nappe([[(s*W, e, z) for e in (0, 9)] for z in (4.2, HT-.9)], 'blc', vers=(s, 0, 0), L=3)
    pan_(-XP, XP, ZP, HT-1.1, 0); nappe([[(x, y, ZP) for x in np.linspace(-XP, XP, 9)] for y in (0, .75)], 'gvt2', vers=(0, 0, -1), L=9)
    F = ((5.15, ZP, .50), (4.55, 13.72, .58), (3.95, 13.28, .66), (3.40, 12.82, .74), (2.80, 12.24, .86)); C = ('gvt', 'blc2', 'gvt', 'blc2')
    for (a, h, y), (b, k, y2), m in zip(F, F[1:], C):
        [pan_(*sorted((s*a, s*b)), 6.6, h, y, m) for s in S2]; pan_(-b, b, k, h, y, m); [nappe([[(s*b, e, z) for e in (y, y2)] for z in (6.6, k)], 'gvt2', vers=(-s, 0, 0), L=9) for s in S2]; nappe([[(x, e, k) for x in (-b, b)] for e in (y, y2)], 'gvt2', vers=(0, 0, -1), L=9)
    r = danseuse(F3(236, 132, 58)); poser_r(r, -2.8, .86, 6.64)
    for a, z0, z1, y, m in ((4.95, 5.72, 5.86, .06, 'gvt'), (5.05, 5.86, 6.02, -.02, 'gvt'), (5.0, 6.02, 6.26, .02, 'blc2'), (4.3, 6.26, 6.44, .10, 'blc2'), (3.6, 6.44, 6.64, .18, 'blc2')): bt(-a, a, y, .92, z0, z1, m, .015)
    pan_(-5.15, 5.15, 5.7, 6.62, .52)
    LOIN or [bt(-4.98, 4.98, .0, .1, 5.74+.04*i, 5.76+.04*i, 'gvt2', 0) for i in range(3)]
    for s in S2: cannele(*sorted((s*2.15, s*5.15)), 4.2, 5.74, .34, 10, 'gvt'); nappe([[(s*2.15, e, z) for e in (.34, .84)] for z in (4.2, 5.74)], 'gvt', vers=(-s, 0, 0), L=9)
    [fenetre(x, .49, 4.25, 5.72, .74) for x in (-1.6, 0, 1.6)]; [lathe(s*.80, .56, 4.2, [(.36, 0), (.36, 1.52)], 'gvt', F3(40, 20, 8), can=0 if LOIN else 14, L=9) for s in S2]
    YL = 0; mot('FOLIES BERGERE', 0, 0, 14.90, 1.02, .13, .13, plat_l, larg=13.0)
    bande(-W, W, [(0, HT-1.12), (.12, HT-1.08), (.12, HT-.94), (.24, HT-.88), (.24, HT-.70), (.36, HT-.64), (.36, HT-.44), (.50, HT-.36), (.54, HT-.10), (.50, HT), (-.4, HT)], 'gvt2'); nappe([[(x, y, HT-.35) for x in (-W, W)] for y in (.3, 9)], 'zin', vers=(0, 0, 1), L=4); nappe([[(x, .42, z) for x in (-W, W)] for z in (HT-.4, HT)], 'blc', vers=(0, 1, 0), L=4)
    # sur le toit, à droite, les grandes lettres de fer et leur charpente ; l'enseigne verticale
    YL = -.02; mot('FOLIES BERGERE', 5.6, 0, HT+.35, 1.55, .17, .14, lambda P, e, ep: plat_l(P, e, ep, 'bla_', 'gvt2'), A2, larg=12.2); [bt(-.6, 12.0, .10, .15, HT+z, HT+z+.05, 'noi', 0) for z in (.55, 1.65)]; [tube([(x, .12, HT), (x, .12, HT+1.95)], .025, 'noi', 4, L=9) for x in np.linspace(-.4, 11.8, F3(12, 8, 5))]; LOIN or [tube([(x, .12, HT+1.7), (x, 1.5, HT-.3)], .02, 'noi', 4, L=9) for x in np.linspace(-.4, 11.8, 12)]
    x = XP+.42; bt(x-.09, x+.09, -1.10, -.22, 6.9, 15.0, 'bla_', .02); [bt(x-.03, x+.03, -.3, 0, z, z+.06, 'noi', 0) for z in (7.3, 9.8, 12.3, 14.6)]; [bt(x-.11, x+.11, a, a+.03, 6.9, 15.0, 'gvt2', 0) for a in (-1.12, -.23)]
    # la rambarde de fer des néons, sur la marquise
    [bt(-5.1, 5.1, -.98, -.95, z, z+.025, 'noi', 0) for z in (4.40, 5.06)]; LOIN or [bt(q-.012, q+.012, -.98, -.95, 4.26, 5.08, 'noi', 0) for q in np.linspace(-5.1, 5.1, 25)]
    # la marquise d'or
    z0, z1, D = 3.72, 4.26, -2.05; plat_ = lambda y0, y1, z, m, v: nappe([[(x, y, z) for x in np.linspace(-W+.1, W-.1, 7)] for y in (y0, y1)], m, vers=(0, 0, v), L=9); plat_(D, .3, z0, 'crme', -1); plat_(D, 0, z1, 'zin', 1); n = F3(150, 90, 40); k = F3(5, 3, 2); U = np.linspace(-W+.1, W-.1, n*k+1); nappe([[(x, D-.05-.045*abs(math.sin(pi*i/k)), z) for i, x in enumerate(U)] for z in (z0+.06, z1-.10)], 'dore', vers=(0, -1, 0), L=9)
    bt(-W+.06, W-.06, D-.14, D+.1, z1-.10, z1+.02, 'dore2'); bt(-W+.06, W-.06, D-.10, D+.1, z0-.02, z0+.07, 'dore2'); [cannele_c(s, W-.1, D, z0, z1) for s in S2]
    bt(-7.4, 7.4, -1.50, -1.38, 3.26, z0, 'noi', .01); [console(x) for x in (-11.4, -8.0, 8.0, 11.4)]
    # le rez-de-chaussée : les piliers de travertin, les portes battantes à hublot, les vitrines d'affiches
    PX = [-11.8, -10.05, -8.2, -6.35, -4.5, -2.65, -.9, .9, 2.65, 4.5, 6.35, 8.2, 10.05, 11.8]
    for x in PX: bt(x-.19, x+.19, -.24, .34, .34, 3.4, 'trav', .02); bt(x-.21, x+.21, -.26, .34, 0, .36, 'gran', .012); LOIN or bt(x-.20, x+.20, -.25, .34, 1.86, 1.875, 'gran', 0)
    bt(-W, W, -.20, .5, 3.32, 4.24, 'crme', .01); bt(-W, W, -.24, -.1, 3.30, 3.42, 'dore2', .01); [bt(*sorted((s*W, s*11.8)), -.1, .4, 0, 3.4, 'blc', 0) for s in S2]
    for i, (a, b) in enumerate(zip(PX, PX[1:])):
        a, b = a+.19, b-.19; c = (a+b)/2
        if i in (0, 2, 10, 12): pan_(a, b, 0, 3.32, .16, 'rgv'); bt(a, b, .06, .3, 0, .5, 'gran'); [bt(*q, 'dore', .01) for q in ((a+.04, a+.12, .02, .2, .62, 3.06), (b-.12, b-.04, .02, .2, .62, 3.06), (a+.04, b-.04, .02, .2, .58, .68), (a+.04, b-.04, .02, .2, 3.0, 3.10))]; continue
        if i in (1, 11):   # le rideau de fer rouge
            nappe([[(x, .14+.022*(q % 2), 3.32*q/F3(74, 38, 8)) for x in (a, b)] for q in range(F3(75, 39, 9))], 'rgv', vers=(0, -1, 0), L=9); continue
        bt(a, b, .08, .22, 2.72, 2.84, 'rgl', .01); bt(a, b, .08, .22, 3.24, 3.34, 'rgl', .01); LOIN or bt(c-.03, c+.03, .1, .2, 2.8, 3.3, 'rgl', 0)
        for s in S2: x0, x1 = sorted((c+s*.012, c+s*((b-a)/2-.01))); battant(x0, x1, .10)
def battant(x0, x1, y):   # un battant laqué rouge : la grande vitre, la vitre basse à fers dorés, la barre de poussée
    f = .115; H = 2.70; c = (x0+x1)/2
    for a, b, z0, z1 in ((x0, x0+f, .02, H), (x1-f, x1, .02, H), (x0+f, x1-f, .02, .40), (x0+f, x1-f, 1.12, 1.34), (x0+f, x1-f, H-.14, H)): bt(a, b, y, y+.05, z0, z1, 'rgl', 0 if LOIN else .008)
    bt(x0+f, x1-f, y+.03, y+.035, .40, 1.12, 'vit_', 0); bt(x0+.04, x1-.04, y-.075, y-.035, 1.20, 1.25, 'dore', .012)
    if LOIN: return
    [bt(q, r, y-.06, y+.01, 1.16, 1.29, 'dore2', .008) for q, r in ((x0+.03, x0+.08), (x1-.08, x1-.03))]; bt(x0+f+.02, x1-f-.02, y-.012, y, .08, .32, 'dore2', .004)
    for z0, z1 in ((.40, 1.12), (1.34, H-.14)): [bt(q-.010, q+.010, y-.008, y+.02, z0, z1, 'dore', 0) for q in (x0+f+.01, x1-f-.01)]; [bt(x0+f, x1-f, y-.008, y+.02, z-.010, z+.010, 'dore', 0) for z in (z0+.01, z1-.01)]
    [bt(q-.008, q+.008, y-.008, y+.03, .40, 1.12, 'dore', 0) for q in (x0+f+.09, x1-f-.09)]; [tube([(c+s_*.07+.05*math.sin(t*9+s_), y+.012, .44+t*.64) for t in np.linspace(0, 1, 12)], .009, 'dore2', 4, L=9) for s_ in S2]
def cannele_c(s, x, D, z0, z1): nappe([[(s*(x+.02+.035*abs(math.sin(pi*i/2))), y, z) for i, y in enumerate(np.linspace(D, 0, 27))] for z in (z0+.06, z1-.10)], 'dore', vers=(s, 0, 0), L=9); bt(s*(x-.1), s*(x+.10), D-.1, 0, z1-.10, z1+.02, 'dore2'); bt(s*(x-.1), s*(x+.06), D-.1, 0, z0-.02, z0+.07, 'dore2')
def console(x): [bt(x-.16, x+.16, -1.5+.32*i, .0, 3.62-.10*i, 3.73-.10*i, 'crme', .01) for i in range(4)]
def rouges():   # les néons rouges de 1990
    T = lambda r: (lambda P, e, ep: tube(P, r, 'neor', F3(6, 5, 4), L=9)); mot('FOLIES BERGERE', 0, -.10, 6.08, .50, 0, 0, T(.034), A2, larg=4.9); mot('LE PLUS CELEBRE MUSIC-HALL DU MONDE', 0, -1.02, 4.50, .46, 0, 0, T(.030), A2, larg=9.9); mot('FOLIES BERGERE', 5.6, -.20, HT+.35, 1.55, 0, 0, T(.035), A2, larg=12.2)
    t = [c for c in 'FOLIES BERGERE']; x = 7.67
    for s in S2:
        with G.at(x+s*.115, -.66, 0, rz=s*pi/2): [mot(c, 0, 0, 14.25-i*.545, .40, 0, 0, T(.022), A2) for i, c in enumerate(t) if c != ' ']
def neons():   # la nuit : les tubes dans les lettres, les ampoules de la marquise
    global YL
    n = F3(80, 48, 0); [boule(x, -2.17, 4.31, .055, 'lum', nu=6, nv=4) for x in np.linspace(-11.8, 11.8, n)]
    for y in (-1.75, -.7): [lathe(x, y, 3.66, [(0, 0), (.10, .01), (.13, .06)], 'lum', F3(10, 8, 5), L=9) for x in np.linspace(-11, 11, F3(17, 13, 9))]
    LOIN and bt(-11.9, 11.9, -2.2, -2.16, 4.28, 4.34, 'lum', 0)
def hall():   # derrière les hublots et les impostes : le hall rouge et or
    D = 3.2; nappe([[(x, D, z) for x in (-11.8, 11.8)] for z in (0, 3.32)], 'rgv', vers=(0, -1, 0), L=9); nappe([[(x, y, .01) for x in (-11.8, 11.8)] for y in (.2, D)], 'tapi', vers=(0, 0, 1), L=9); nappe([[(x, y, 3.32) for x in (-11.8, 11.8)] for y in (.2, D)], 'crme', vers=(0, 0, -1), L=9)
    for x in np.arange(-9, 9.1, 3.0): lathe(x, D-.35, 0, [(.24, 0), (.24, .2), (.16, .28), (.15, 2.8), (.26, 3.1), (.30, 3.32)], 'dore', F3(14, 8, 6), L=9); LOIN or (bt(x+.6, x+2.4, D-.06, D, .9, 2.7, 'crme', .02), bt(x+.7, x+2.3, D-.08, D-.05, 1., 2.6, 'dore2', .01), lathe(x+1.5, 1.7, 2.55, [(0, 0), (.22, .10), (.34, .30), (.10, .42), (.02, .76)], 'lum', 10, L=9))
def tout(loin):
    global LOIN, NR
    LOIN = loin; NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for n, f in (('p_fol', facade), ('lum_fol', neons), ('lum_rfol', rouges), ('i_fol', hall)): G.objet(N(n)); f()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('folies', sols={}, vu=('i_fol', 'lum_fol', 'lum_rfol'), r_l=.04, clair=.0)

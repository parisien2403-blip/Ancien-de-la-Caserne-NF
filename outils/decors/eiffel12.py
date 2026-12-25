# La tour Eiffel le matin du 4 février 1912, sculptée à sa vraie taille (312 m) : les quatre piliers et leurs caissons, les poutres en treillis, la grande arche et sa dentelle,
# le premier étage de 1889 (la frise des savants, la galerie d'arcades, les restaurants), le deuxième, le fût, le campanile, le drapeau et les antennes de la télégraphie sans fil
#   python eiffel12.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y vers le Champ-de-Mars, z en haut ; mètres
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c in dict(ef='#8f6638', ef2='#7a5530', ef3='#a67a45', efs='#5e4226', or_='#d9a441', bois='#8a6a48', bois2='#775a3c', bois3='#9a7a55', ver='#8fa3ab', zin='#8e979c', pie='#d8cbb0', pie2='#c4b596', noir='#26221e', bleu='#23408e', blanc='#f1ece0', rouge='#c1242c', laiton='#c49a45', acaj='#5a2c18', cuir='#3c2417', ecorce='#5b4b40', toileb='#cfc3a4').items(): mat(n, c)
pi = math.pi
def barres(P, Q, r, m, seg=3):   # des centaines de cornières d'un seul coup : des prismes de p à q
    P, Q = np.asarray(P, float).reshape(-1, 3), np.asarray(Q, float).reshape(-1, 3); n = len(P)
    if not n: return
    d = Q-P; l = np.linalg.norm(d, axis=1); k = l > 1e-4; P, Q, d = P[k], Q[k], d[k]/l[k][:, None]; n = len(P); r = np.broadcast_to(np.asarray(r, float), (len(k),))[k][:, None]
    up = np.where(np.abs(d[:, 2:3]) < .9, [[0, 0, 1.]], [[1., 0, 0]]); u = np.cross(d, up); u /= np.linalg.norm(u, axis=1)[:, None]; w = np.cross(d, u); a = np.arange(seg)*2*pi/seg+.3
    R = np.cos(a)[None, :, None]*u[:, None]+np.sin(a)[None, :, None]*w[:, None]; V = np.concatenate([P[:, None]+R*r[:, None], Q[:, None]+R*r[:, None]], 1).reshape(-1, 3); i = np.arange(seg); j = (i+1) % seg
    F = np.stack([i, j, j+seg, i+seg], 1)[None]+(np.arange(n)*2*seg)[:, None, None]; G.add(V, [F.reshape(-1, 4)], m, L=60, ang=170 if seg < 5 else 60)
def caisson(p, q, e, m, f=None):   # une poutre pleine carrée, ses semelles qui débordent
    p, q = np.array(p, float), np.array(q, float); d = q-p; d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (0, 1, 0)); u /= np.linalg.norm(u); w = np.cross(d, u)
    if f is not None: u = np.array(f, float); u -= d*(u@d); u /= np.linalg.norm(u); w = np.cross(d, u)
    C = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; V = [o+u*e*a+w*e*b for o in (p, q) for a, b in C]; G.add(V, [np.array([[i, (i+1) % 4, (i+1) % 4+4, i+4] for i in range(4)]+[[3, 2, 1, 0], [4, 5, 6, 7]])], m, L=9, ang=20, dehors=True)
    if not LOIN and not MOB: barres([p+u*e*1.02*a+w*e*1.02*b for a, b in C], [q+u*e*1.02*a+w*e*1.02*b for a, b in C], e*.16, 'ef3')
def poutre(A, B, larg, ep, n, m, ax, r=.075):   # une poutre en treillis de A à B : quatre cornières et leurs croisillons ; ax : la direction de sa largeur
    A, B, ax = np.array(A, float), np.array(B, float), np.array(ax, float); d = B-A; L = np.linalg.norm(d); d /= L; ax -= d*(ax@d); ax /= np.linalg.norm(ax); no = np.cross(d, ax); w, e = ax*larg/2, no*ep/2
    if LOIN: barres([A+w, A-w], [B+w, B-w], max(r*1.5, larg*.10), m); return
    barres([A+w+e, A-w+e, A+w-e, A-w-e], [B+w+e, B-w+e, B+w-e, B-w-e], r, m); n = max(2, int(n*(.5 if MOB else 1))); T = np.linspace(0, L, n+1)[:, None]*d+A; P, Q = [], []
    for f in ((1, -1) if not MOB else (1,)):
        P += list(T[:-1]+w+e*f)+list(T[:-1]-w+e*f); Q += list(T[1:]-w+e*f)+list(T[1:]+w+e*f)
    barres(P, Q, r*.55, m)
PR = [(0, 62.4), (57.6, 33.0), (64, 31.4), (80, 26.8), (97, 22.4), (115.7, 18.6), (122, 17.4), (140, 14.2), (160, 11.5), (180, 9.5), (200, 8.0), (225, 6.7), (250, 5.7), (276, 5.0)]
W = lambda z: float(np.interp(z, *zip(*PR)))
LA = lambda z: float(np.interp(z, (0, 57.6, 64, 115.7, 122, 160, 190, 276), (25, 15, 14.4, 10.6, 10.2, 9.3, W(190)-.05, 5)))
def panneau(a, b, c, d, n, m, no, sec=True, r=.075, l=.95, haut=True):   # un panneau de pilier : a, b en bas, c, d en haut ; la croix de Saint-André en poutres, le montant du haut, les raidisseurs
    a, b, c, d, no = [np.array(q, float) for q in (a, b, c, d, no)]; h = np.linalg.norm(c-b); ph = lambda p, q: np.cross(q-p, no)
    poutre(a, c, l, .7, n, m, ph(a, c), r); poutre(b, d, l, .7, n, m, ph(b, d), r); haut and poutre(d, c, l*1.1, .7, int(n*.7), m, ph(d, c), r)
    if sec and not LOIN: o = (a+b+c+d)/4; M_ = [(a+b)/2, (b+c)/2, (c+d)/2, (d+a)/2]; [poutre(M_[i], M_[(i+1) % 4], l*.45, .3, int(n*.55), 'ef2', ph(M_[i], M_[(i+1) % 4]), r*.7) for i in range(4)] if not MOB else barres(M_, M_[1:]+M_[:1], r, 'ef2')
def fut_(Z, m, n=9, socle=False, e=.42, l=.95):   # le quart d'une tour : un pilier (dans l'angle -x, -y), ses quatre arêtes et ses faces
    ar = lambda k, z: np.array([-W(z)+(LA(z) if k in (1, 2) else 0), -W(z)+(LA(z) if k in (2, 3) else 0), z]); NO = [(0, -1, .4), (1, 0, 0), (0, 1, 0), (-1, 0, .4)]
    for k in range(4): [caisson(ar(k, z0), ar(k, z1), e*(1 if z0 < 60 else .8), m[0], (1, 0, 0)) for z0, z1 in zip(Z, Z[1:])]
    for z0, z1 in zip(Z, Z[1:]):
        for k in range(4): panneau(ar(k, z0), ar((k+1) % 4, z0), ar((k+1) % 4, z1), ar(k, z1), n, m[1] if k in (0, 3) else m[2], NO[k], l=l)
        if not LOIN: q = [ar(k, z1) for k in range(4)]; barres([q[0], q[1]], [q[2], q[3]], .16, 'ef2')
def pilier():
    G.objet(N('pilier')); Z = [3.6, 15.5, 27.5, 38.5, 48.8, 57.4]; fut_(Z, ('ef', 'ef3', 'ef2'), 13)
    for k in range(4):   # les quatre massifs de pierre, leurs sabots de fonte
        x, y = -62.4+(25 if k in (1, 2) else 0), -62.4+(25 if k in (2, 3) else 0); dx, dy = 1.8, 1.8
        for s, z0, z1, m in ((4.3, 0, .7, 'pie2'), (3.8, .7, 2.9, 'pie'), (4.05, 2.9, 3.35, 'pie2')): bx(x+dx-s, x+dx+s, y+dy-s, y+dy+s, z0, z1, m, .10, L=9)
        lathe(x+dx, y+dy, 3.3, [(1.5, 0), (1.5, .25), (1.1, .45), (.95, .9)], 'efs', F3(20, 12, 8), L=9)
    if LOIN: return
    bas = lambda z, u, v: np.array([-W(z)+LA(z)*u, -W(z)+LA(z)*v, z]);   # la voie inclinée de l'ascenseur, et l'escalier qui zigzague
    for u in (.40, .60): caisson(bas(3.6, u, .5), bas(57, u, .5), .16, 'efs'); caisson(bas(3.6, u, .66), bas(57, u, .66), .10, 'efs')
    T = np.linspace(3.6, 57, F_(90, 40)); barres([bas(z, .40, .5) for z in T], [bas(z, .60, .5) for z in T], .07, 'efs'); n = 24
    for i in range(n): z0, z1 = 3.6+53.4*i/n, 3.6+53.4*(i+1)/n; a, b = bas(z0, .28 if i % 2 else .72, .24), bas(z1, .72 if i % 2 else .28, .24); [barres([a+(0, s, h)], [b+(0, s, h)], r, 'efs') for s in (-.5, .5) for h, r in ((0, .07), (1.0, .035))]; k = F_(22, 8); q = np.linspace(0, 1, k)[:, None]*(b-a)+a; barres(q-(0, .5, 0), q+(0, .5, 0), .05, 'bois2')
def pilier2():
    G.objet(N('pilier2')); fut_([62.5, 76, 89.5, 102.5, 115.5], ('ef', 'ef3', 'ef2'), 11, e=.36, l=.8)
    if not LOIN:
        bas = lambda z, u: np.array([-W(z)+LA(z)*u, -W(z)+LA(z)*.5, z]); [caisson(bas(60, u), bas(115.4, u), .13, 'efs') for u in (.38, .62)]; T = np.linspace(60, 115, F_(70, 30)); barres([bas(z, .38) for z in T], [bas(z, .62) for z in T], .06, 'efs')
def arche():   # une face, entre les piliers : la grande arche et sa résille, la poutre qui la surmonte, les consoles, la frise des savants
    G.objet(N('arche')); yf = lambda z: -W(z)+.35; R1, R2, C = 37.2, 41.4, 8.6; xi = lambda z: W(z)-LA(z); n = F3(84, 56, 32); T = np.linspace(0, pi, n+1)
    A = lambda R, t, e=0: np.array([R*math.cos(t), yf(C+R*math.sin(t))+e, C+R*math.sin(t)]); dans = lambda t: abs(R1*math.cos(t)) < xi(C+R1*math.sin(t))+3.2; TT = [t for t in T if dans(t)]
    for e in (0, 1.1) if not LOIN else (0,):
        for R, r in ((R1, .30), (R2, .30)): barres([A(R, a, e) for a in TT[:-1]], [A(R, b, e) for b in TT[1:]], r, 'ef', 4)
        barres([A(R1+.75, a, e) for a in TT[:-1]], [A(R1+.75, b, e) for b in TT[1:]], .10, 'ef3'); barres([A(R2-.75, a, e) for a in TT[:-1]], [A(R2-.75, b, e) for b in TT[1:]], .10, 'ef3'); barres([A(R1, a, e) for a in TT], [A(R2, a, e) for a in TT], .11, 'ef3')
        if not LOIN: barres([A(R1+.75, a, e) for a in TT[:-1]]+[A(R2-.75, a, e) for a in TT[:-1]], [A(R2-.75, b, e) for b in TT[1:]]+[A(R1+.75, b, e) for b in TT[1:]], .07, 'ef2')
    if not LOIN:
        barres([A(R, a) for R in (R1, R2) for a in TT], [A(R, a, 1.1) for R in (R1, R2) for a in TT], .07, 'ef2')
        for a, b in zip(TT[:-1], TT[1:]):   # un cercle dans chaque caisson
            t = (a+b)/2; c = A((R1+R2)/2, t, -.05); ux = np.array([math.cos(t), 0, math.sin(t)]); uz = np.array([-math.sin(t), 0, math.cos(t)]); q = [c+(ux*math.cos(s)+uz*math.sin(s))*.52 for s in np.linspace(0, 2*pi, F_(13, 8))]; barres(q[:-1], q[1:], .07, 'ef3')
    z0, z1 = 50.4, 54.4; X = xi(z0)+1.0; nb = F3(16, 12, 8); xs = np.linspace(-X, X, nb+1)   # la grande poutre du premier étage
    for y_ in (0, 3.2) if not LOIN else (0,):
        yy = lambda z: yf(z)+y_
        for z, r in ((z0, .30), (z1, .30)): caisson((-X, yy(z), z), (X, yy(z), z), r, 'ef')
        for a, b in zip(xs, xs[1:]): poutre((a, yy(z0), z0), (b, yy(z1), z1), .55, .4, 6, 'ef3', (1, 0, -1), .06); poutre((b, yy(z0), z0), (a, yy(z1), z1), .55, .4, 6, 'ef3', (1, 0, 1), .06)
        barres([(x, yy(z0), z0) for x in xs], [(x, yy(z1), z1) for x in xs], .16, 'ef2')
    t0 = [t for t in TT[::F3(2, 2, 2)]]; q = [A(R2, t) for t in t0]; q = [p for p in q if abs(p[0]) < X-1 and p[2] < z0-.8]; barres(q, [(p[0], yf(z0), z0) for p in q], .10, 'ef3')   # les tympans : des montants, et leur résille
    if not LOIN: barres([(p[0], *p[1:]) for p in q[:-1]]+[(p[0], yf(z0), z0) for p in q[:-1]], [(b[0], yf(z0), z0) for b in q[1:]]+[tuple(b) for b in q[1:]], .06, 'ef2')
def corps1():   # une face du premier étage, vue de près : la frise, les consoles, le balcon, les arcades de 1889, le plancher
    G.objet(N('etage1')); H = 35.35; Y = -H; zP = 58.1; n = 18
    bx(-34.3, 34.3, -34.0, -33.2, 54.4, 56.6, 'ef', .05, L=9); [bx(-34.5, 34.5, -34.15, -33.9, a, b, 'ef3', .03, L=9) for a, b in ((54.4, 54.62), (56.4, 56.62))]   # la frise : dix-huit cartouches (les noms sont peints dans le jeu)
    for i in range(n+1): x = -34.2+68.4*i/n; LOIN or bx(x-.13, x+.13, -34.14, -33.9, 54.6, 56.4, 'ef3', .03, L=9)
    bx(-H, H, Y, -14, 57.55, 57.8, 'ef2', .03, L=9); bx(-H-.12, H+.12, Y-.12, Y+.25, 57.5, 58.02, 'ef3', .05, L=9); LOIN or bx(-H-.2, H+.2, Y-.2, Y+.1, 57.92, 58.04, 'ef', .03, L=9)
    nc = F3(54, 36, 18)
    for i in range(nc+1):   # les consoles
        x = -34.2+68.4*i/nc
        if LOIN: barres([(x, -33.9, 56.5)], [(x, Y+.1, 57.5)], .12, 'ef3'); continue
        q = [(x, -33.95+(Y+.15+33.95)*(1-math.cos(t)), 56.3+1.2*math.sin(t)) for t in np.linspace(0, pi/2, 5)]; barres(q[:-1], q[1:], .07, 'ef3', 4); barres([(x, -33.95, 57.4), (x, -33.95, 56.3)], [(x, Y+.15, 57.4), (x, -33.95, 57.4)], .06, 'ef3'); boule(x, Y+.3, 57.25, .10, 'ef', (1, 1, 1), 6, 4)
    if LOIN: bx(-H, H, Y, -16, 57.8, 58.08, 'bois', 0, L=9)
    else:
        nl = F_(110, 40); ys = np.linspace(Y+.1, -28.0, nl+1); m_ = ('bois', 'bois2', 'bois3', 'bois')   # le plancher, latte par latte
        for i in range(nl):
            for a, b in ((-H+.1, -17.6), (-17.6, 0.), (0., 17.6), (17.6, H-.1)): bx(a+.012, b-.012, ys[i]+.004, ys[i+1]-.004, 57.8, 58.1, m_[int(R_.integers(4))], .006 if not MOB else 0, L=9)
        bx(-H, H, -28.0, -14, 57.8, 58.1, 'bois2', .01, L=9)
    na = 14; pas = 2*H/na   # les arcades : quatorze baies ; les colonnettes de fonte, l'arc et ses rosaces, l'entablement, les vases
    for i in range(na+1):
        x = -H+pas*i; x = max(-H+.18, min(H-.18, x))
        if LOIN: barres([(x, Y+.22, 58.1)], [(x, Y+.22, 63.6)], .15, 'ef3', 4); continue
        lathe(x, Y+.22, 58.04, [(.24, 0), (.24, .5), (.19, .56), (.13, .64), (.12, 1.2), (.15, 1.24), (.115, 1.3), (.10, 3.3), (.17, 3.42), (.21, 3.55), (.21, 3.65)], 'ef3', F_(14, 8), L=9); bx(x-.13, x+.13, Y+.09, Y+.35, 61.6, 63.4, 'ef', .03, L=9)
        lathe(x, Y+.22, 64.12, [(.12, 0), (.10, .10), (.20, .28), (.22, .42), (.10, .55), (.05, .62), (.07, .72), (0, .82)], 'or_', F_(12, 7), L=9)
    for i in range(na):
        a = -H+pas*i+.14; b = a+pas-.28; xc = (a+b)/2; r = (b-a)/2; zs = 60.95; k = F3(18, 11, 7); T = np.linspace(0, pi, k)
        arc = lambda R, y=Y+.22: [(xc+R*math.cos(t), y, zs+R*.90*math.sin(t)) for t in T]
        o = arc(r); barres(o[:-1], o[1:], .075 if not LOIN else .12, 'ef', 4)
        if LOIN: continue
        p = arc(r-.26); barres(p[:-1], p[1:], .035, 'ef3'); barres(o, p, .022, 'ef3')
        for s in S2:   # l'écoinçon : une rosace et ses rinceaux
            cx, cz = xc+s*r*.80, zs+r*.90*.93; q = [(cx+.24*math.cos(t), Y+.22, cz+.24*math.sin(t)) for t in np.linspace(0, 2*pi, F_(13, 8))]; barres(q[:-1], q[1:], .032, 'or_'); boule(cx, Y+.20, cz, .08, 'or_', (1, .6, 1), 7, 5); MOB or barres([(cx+.08*math.cos(t), Y+.22, cz+.08*math.sin(t)) for t in np.arange(6)*pi/3], [(cx+.24*math.cos(t), Y+.22, cz+.24*math.sin(t)) for t in np.arange(6)*pi/3], .016, 'ef3')
        for s in S2: t = 2.2 if s > 0 else .94; lathe(xc, Y+.22, zs+r*.90-.62, [(.02, 0), (.10, .05), (.13, .20), (.05, .33), (.03, .36)], 'blanc', F_(10, 6), L=9) if s > 0 else 0   # le globe de l'éclairage
    [bx(-H, H, Y+.22-e, Y+.22+e, a, b, m, .025, L=9) for e, a, b, m in ((.13, 63.38, 63.62, 'ef'), (.20, 63.62, 63.74, 'ef3'), (.14, 63.74, 64.0, 'ef2'), (.26, 64.0, 64.12, 'ef3'))]
    if not LOIN: nd = F_(140, 60); barres([(x, Y+.06, 63.76) for x in np.linspace(-H+.2, H-.2, nd)], [(x, Y+.06, 63.98) for x in np.linspace(-H+.2, H-.2, nd)], .05, 'or_', 4)
    # la marquise de verre et de fer, derrière les arcades
    if not LOIN: barres([(x, Y+.3, 63.6) for x in np.linspace(-H+.3, H-.3, F_(57, 29))], [(x, Y+3.4, 64.7) for x in np.linspace(-H+.3, H-.3, F_(57, 29))], .035, 'ef2', 4); [barres([(-H+3.5, Y+y_, z)], [(H-3.5, Y+y_, z)], .05, 'ef2', 4) for y_, z in ((1.3, 63.95), (2.4, 64.34), (3.4, 64.7))]; xs = np.linspace(-H+3.6, H-3.6, 15); barres([(x, Y+3.4, 58.1) for x in xs], [(x, Y+3.4, 64.7) for x in xs], .07, 'ef3', 5)
    # le garde-corps : la lisse, les barreaux, les cercles
    zb, zh = 58.16, 59.16; caisson((-H, Y+.22, zh), (H, Y+.22, zh), .045, 'ef3'); caisson((-H, Y+.22, zb), (H, Y+.22, zb), .03, 'ef3'); LOIN or caisson((-H, Y+.22, zh-.20), (H, Y+.22, zh-.20), .022, 'ef3')
    nb = F3(560, 280, 60); xs = np.linspace(-H+.1, H-.1, nb); barres([(x, Y+.22, zb) for x in xs], [(x, Y+.22, zh-(.2 if not LOIN else 0)) for x in xs], .013 if not LOIN else .035, 'ef')
    if not LOIN and not MOB:
        for x in np.linspace(-H+.35, H-.35, 282): q = [(x+.085*math.cos(t), Y+.22, zh-.10+.085*math.sin(t)) for t in np.linspace(0, 2*pi, 9)]; barres(q[:-1], q[1:], .010, 'ef3')
def pavillon():   # l'un des quatre restaurants de fer et de bois découpé, entre les piliers
    G.objet(N('pavillon')); X, y0, y1, z0, z1 = 16.2, -29.2, -17.5, 58.1, 64.6
    bx(-X, X, y0+.25, y1, z0, z1, 'acaj', .03, L=9); n = F3(11, 11, 6); p = 2*X/n
    for i in range(n+1): x = -X+p*i; bx(x-.16, x+.16, y0, y0+.35, z0, z1, 'ef3', .03, L=9)
    for i in range(n):
        a, b = -X+p*i+.2, -X+p*(i+1)-.2; bx(a, b, y0+.15, y0+.28, z0, z0+.95, 'acaj', .03, L=9); LOIN or bx(a+.2, b-.2, y0+.10, y0+.2, z0+.18, z0+.78, 'bois2', .03, L=9)
        bx(a, b, y0+.18, y0+.24, z0+1.0, z0+3.5, 'ver', 0, L=9); LOIN or [bx(q-.03, q+.03, y0+.10, y0+.22, z0+.95, z0+4.9, 'ef3', .008, L=9) for q in (a+(b-a)/3, a+(b-a)*2/3)]; bx(a, b, y0+.08, y0+.25, z0+3.45, z0+3.65, 'ef3', .02, L=9)
        T = np.linspace(0, pi, F3(13, 9, 5)); c = (a+b)/2; r = (b-a)/2; nappe([[(c+r*math.cos(t), y0+.2, z0+3.65) for t in T], [(c+r*math.cos(t), y0+.2, z0+3.65+1.15*math.sin(t)) for t in T]], 'ver', vers=(0, -1, 0), L=9); q = [(c+r*math.cos(t), y0+.12, z0+3.65+1.15*math.sin(t)) for t in T]; barres(q[:-1], q[1:], .06, 'or_', 4)
    [bx(-X-e, X+e, y0-e, y1+.2, a, b, m, .04, L=9) for e, a, b, m in ((.2, z1-.5, z1-.2, 'ef3'), (.5, z1-.2, z1+.05, 'ef'))]
    if not LOIN: k = F_(72, 36); [G.add([(x-.2, y0-.5, z1-.2), (x+.2, y0-.5, z1-.2), (x+.12, y0-.5, z1-.52), (x, y0-.5, z1-.66), (x-.12, y0-.5, z1-.52)], [np.arange(5)[None]], 'or_', L=9) for x in np.linspace(-X-.3, X+.3, k)]   # le lambrequin de bois découpé
    nappe([[(s*(X+.5-t*4.2), y0-.5+t*4.4, z1+2.6*math.sin(t*pi/2)) for s in (-1, 1)] for t in np.linspace(0, 1, 6)], 'zin', vers=(0, -1, 1), L=9); nappe([[(s*(X+.5-t*4.2), y1+.2-t*4.0, z1+2.6*math.sin(t*pi/2)) for s in (-1, 1)] for t in np.linspace(0, 1, 6)], 'zin', vers=(0, 1, 1), L=9)
    for s in S2: nappe([[(s*(X+.5-t*4.2), y, z1+2.6*math.sin(t*pi/2)) for y in (y0-.5+t*4.4, y1+.2-t*4.0)] for t in np.linspace(0, 1, 6)], 'zin', vers=(s, 0, 1), L=9)
    bx(-X+3.7, X-3.7, y0+3.9, y1-3.8, z1+2.5, z1+2.75, 'zin', .05, L=9); bx(-3.4, 3.4, y0+3.6, y1-3.6, z1+2.6, z1+4.2, 'ver', .05, L=9); nappe([[(x, y0+3.4+t*2.5, z1+4.2+1.2*math.sin(t*pi/2)) for x in (-3.6, 3.6)] for t in np.linspace(0, 1, 5)]+[[(x, y1-5.9+t*2.5, z1+4.2+1.2*math.cos(t*pi/2)) for x in (-3.6, 3.6)] for t in np.linspace(0, 1, 5)], 'zin', vers=(0, 0, 1), L=9); tube([(0, y0+5.9, z1+5.4), (0, y0+5.9, z1+9)], .05, 'efs', 5, L=9)
def etage2():
    G.objet(N('etage2')); H = 20.5; Y = -H
    bx(-19.4, 19.4, -19.4, -18.4, 113.2, 115.3, 'ef', .05, L=9); bx(-H, H, Y, -6, 115.6, 116.0, 'ef2', .03, L=9); bx(-H-.1, H+.1, Y-.1, Y+.3, 115.5, 116.2, 'ef3', .04, L=9); nc = F3(30, 20, 10)
    for i in range(nc+1): x = -19.2+38.4*i/nc; barres([(x, -19.3, 114.0)], [(x, Y+.1, 115.5)], .09, 'ef3', 4)
    for z, r in ((117.35, .05), (116.3, .035), (116.9, .025)): caisson((-H, Y+.2, z), (H, Y+.2, z), r, 'ef3')
    nb = F3(160, 80, 24); xs = np.linspace(-H+.1, H-.1, nb); barres([(x, Y+.2, 116.1) for x in xs], [(x, Y+.2, 117.35) for x in xs], .018 if not LOIN else .04, 'ef')
    if not LOIN: xs = np.linspace(-H+.3, H-.3, 9); barres([(x, Y+.3, 116) for x in xs], [(x, Y+.3, 119.6) for x in xs], .09, 'ef3', 5)
    nappe([[(x, Y+.0, 119.6) for x in (-H, H)], [(x, Y+4.4, 120.7) for x in (-H+4.4, H-4.4)]], 'zin', double=True, L=9); bx(-9, 9, -14.6, -8, 116, 121.2, 'acaj', .04, L=9); bx(-9.4, 9.4, -15, -7.8, 121.2, 121.5, 'zin', .04, L=9); LOIN or [bx(x-.7, x+.7, -14.7, -14.55, 116.9, 120.2, 'ver', .02, L=9) for x in np.linspace(-7.8, 7.8, 9)]
def fut():
    G.objet(N('fut')); Z = [122, 131, 140, 149.5, 159, 168.5, 178, 187.5]; fut_([115.8]+Z, ('ef', 'ef3', 'ef2'), 8, e=.30, l=.62)
    for z0, z1 in zip(Z, Z[1:]):   # entre les piliers qui se rapprochent
        g = W(z1)-LA(z1)
        if g > .5: y = lambda z: -W(z)+.2; poutre((-g, y(z1), z1), (g, y(z1), z1), .7, .5, max(3, int(g*2)), 'ef3', (0, 0, 1), .06)
    Z = np.linspace(187.5, 276, F3(16, 12, 9))
    for z0, z1 in zip(Z, Z[1:]): a, b = W(z0), W(z1); caisson((-a, -a, z0), (-b, -b, z1), .26, 'ef', (1, 0, 0)); panneau((-a, -a, z0), (a, -a, z0), (b, -b, z1), (-b, -b, z1), 9, 'ef3', (0, -1, .05), l=.5, r=.055); LOIN or barres([(0, -a, z0)], [(0, -b, z1)], .13, 'ef2')
    LOIN or [barres([(-1.4, -1.4, z0)], [(-1.4, -1.4, z1)], .10, 'efs', 4) for z0, z1 in zip(Z, Z[1:])]
def sommet():
    G.objet(N('sommet')); b = lambda h, z0, z1, m, e=.05: bx(-h, h, -h, h, z0, z1, m, e, L=9)
    for i in range(5): b(5.2+i*.8, 272.5+i*.75, 273.3+i*.75, ('ef', 'ef3')[i % 2])
    b(9.3, 276.1, 276.6, 'ef3'); b(8.4, 276.6, 280.0, 'acaj'); [bx(s*8.5-(.07), s*8.5+.07, -8.0, 8.0, 277.6, 279.4, 'ver', .02, L=9) for s in S2]; [bx(-8.0, 8.0, s*8.5-.07, s*8.5+.07, 277.6, 279.4, 'ver', .02, L=9) for s in S2]; n = F3(9, 7, 4)
    for s in S2: [bx(x-.09, x+.09, s*8.6-.06, s*8.6+.06, 276.6, 280, 'ef3', .01, L=9) for x in np.linspace(-8.4, 8.4, n)]; [bx(s*8.6-.06, s*8.6+.06, x-.09, x+.09, 276.6, 280, 'ef3', .01, L=9) for x in np.linspace(-8.4, 8.4, n)]
    b(9.4, 280, 280.35, 'ef'); b(6.0, 280.35, 283.2, 'ef2'); b(6.4, 283.2, 283.5, 'ef3'); xs = np.linspace(-9.2, 9.2, F3(36, 20, 8))
    for s in S2: barres([(x, s*9.2, 280.35) for x in xs]+[(s*9.2, x, 280.35) for x in xs], [(x, s*9.2, 281.5) for x in xs]+[(s*9.2, x, 281.5) for x in xs], .03 if not LOIN else .06, 'ef3'); barres([(-9.2, s*9.2, 281.5), (s*9.2, -9.2, 281.5)], [(9.2, s*9.2, 281.5), (s*9.2, 9.2, 281.5)], .06, 'ef3', 4)
    for a in np.arange(4)*pi/2+pi/4:   # les quatre arceaux du campanile
        q = [((6.6*math.cos(t)**.8+1.0)*math.cos(a), (6.6*math.cos(t)**.8+1.0)*math.sin(a), 283.5+9.4*math.sin(t)) for t in np.linspace(0, pi/2-.05, F3(12, 8, 5))]; barres(q[:-1], q[1:], .28, 'ef', 4); p = [(x*.80, y*.80, z-.6) for x, y, z in q]; barres(p[:-1], p[1:], .16, 'ef3', 4); LOIN or barres(q, p, .08, 'ef3')
    lathe(0, 0, 283.5, [(2.4, 0), (2.4, .4), (2.0, .6), (2.0, 4.6), (2.3, 4.9), (2.3, 5.2)], 'ef2', F3(20, 12, 8), L=9); lathe(0, 0, 292.6, [(2.3, 0), (2.5, .3), (2.5, .6), (1.6, .7), (1.6, 3.4), (1.9, 3.6), (1.5, 4.6), (.7, 5.3), (.5, 6.0)], 'ef3', F3(20, 12, 8), L=9); lathe(0, 0, 293.4, [(1.68, 0), (1.68, 2.5)], 'or_', F3(20, 12, 8), L=9)
    lathe(0, 0, 298.4, [(.5, 0), (.36, .4), (.28, 1.2), (.14, 6), (.09, 13.6)], 'efs', 8, L=9); boule(0, 0, 312.1, .22, 'or_', (1, 1, 1), 10, 7)
    LOIN or barres([(0, 0, 297.5)]*4, [(1.5*math.cos(a), 1.5*math.sin(a), 294) for a in np.arange(4)*pi/2], .05, 'efs')
def objets():   # près de Franz : la table et le tabouret, la caméra des actualités et son trépied, la longue-vue
    G.objet(N('table')); [bx(-.70, .70, -.45+i*.18, -.45+i*.18+.172, .755, .80, ('bois', 'bois3', 'bois2')[i % 3], .006, L=9) for i in range(5)]; bx(-.64, .64, -.39, .39, .66, .752, 'bois2', .01, L=9); s4 = [(a, b) for a in S2 for b in S2]
    for a, b in s4: lathe(a*.60, b*.35, 0, [(.030, 0), (.038, .05), (.028, .10), (.042, .30), (.030, .34), (.045, .55), (.045, .66)], 'bois2', F3(12, 7, 5), L=9)
    LOIN or [barres([(s*.60, -.35, .16)], [(s*.60, .35, .16)], .018, 'bois2', 5) for s in S2]; LOIN or barres([(-.6, 0, .16)], [(.6, 0, .16)], .018, 'bois2', 5)
    with G.at(0, 0, .80): lathe(0, 0, .44, [(.20, 0), (.215, .015), (.215, .045), (.19, .06), (0, .062)], 'acaj', F3(22, 12, 8), L=9); [barres([(.12*math.cos(a), .12*math.sin(a), .44)], [(.20*math.cos(a), .20*math.sin(a), 0)], .017, 'acaj', 6) for a in np.arange(4)*pi/2+pi/4]; LOIN or [barres([(.165*math.cos(a), .165*math.sin(a), .18)], [(.165*math.cos(a+pi/2), .165*math.sin(a+pi/2), .18)], .010, 'acaj', 5) for a in np.arange(4)*pi/2+pi/4]
    G.objet(N('camera'))   # une caméra de bois verni à manivelle, tournée vers -y
    for a in (.5, 2.6, 4.71): q = lambda z: (math.cos(a)*(.10+(1.18-z)*.42), math.sin(a)*(.10+(1.18-z)*.42), z); [barres([np.array(q(1.18))+(math.sin(a)*s*.03, -math.cos(a)*s*.03, 0)], [np.array(q(.02))+(0, 0, 0)], .013, 'bois3', 5) for s in S2]; lathe(*q(0), [(.004, 0), (.016, .05)], 'laiton', 6, L=9)
    lathe(0, 0, 1.17, [(.13, 0), (.13, .03), (.05, .05), (.05, .09), (.10, .10), (.10, .12)], 'laiton', F3(20, 12, 7), L=9); bx(-.085, .085, -.17, .17, 1.29, 1.60, 'acaj', .008, L=9); LOIN or [bx(-.088, .088, a, b, c, d, 'laiton', .002, L=9) for a, b, c, d in ((-.172, -.155, 1.288, 1.602), (.155, .172, 1.288, 1.602))]
    with G.at(0, -.17, 1.46, rx=pi/2): lathe(0, 0, 0, [(.045, 0), (.045, .03), (.034, .035), (.034, .09), (.040, .095), (.040, .115), (.026, .115), (.024, .10)], 'laiton', F3(20, 12, 7), L=9)
    with G.at(.088, .04, 1.42, ry=pi/2): lathe(0, 0, 0, [(.03, 0), (.03, .012), (.010, .014), (.010, .05)], 'laiton', F3(14, 9, 6), L=9)
    bx(-.05, -.02, -.12, .12, 1.60, 1.66, 'laiton', .004, L=9); LOIN or barres([(0, -.08, 1.60), (0, .08, 1.60)], [(0, -.05, 1.66), (0, .05, 1.66)], .006, 'cuir', 5)
    G.objet(N('manivelle')); barres([(0, 0, 0), (0, 0, .11)], [(0, 0, .11), (.05, 0, .11)], .006, 'laiton', 6); lathe(.055, 0, .11, [(.014, -.02), (.016, 0), (.014, .02)], 'bois3', 8, L=9) if not LOIN else 0
    G.objet(N('longuevue'))   # trois tubes de laiton, la gaine de cuir ; l'œil en 0, l'objectif vers -y
    with G.at(0, 0, 0, rx=pi/2):
        s = F3(30, 18, 10); lathe(0, 0, 0, [(.010, .004), (.021, 0), (.023, .008), (.017, .022), (.0145, .03), (.0145, .16)], 'laiton', s, L=9); lathe(0, 0, .155, [(.0185, 0), (.0185, .012), (.0172, .014), (.0172, .15)], 'laiton', s, L=9); lathe(0, 0, .30, [(.0225, 0), (.0225, .012), (.021, .016), (.0205, .02)], 'laiton', s, L=9); lathe(0, 0, .32, [(.0215, 0), (.0235, .22)], 'cuir', s, L=9); lathe(0, 0, .54, [(.0245, 0), (.0265, .01), (.0265, .055), (.0245, .06), (.0225, .058)], 'laiton', s, L=9, ferme=False); lathe(0, 0, .585, [(0, 0), (.0225, 0)], 'ver', s, L=9, ferme=False)
        LOIN or [lathe(0, 0, .33+i*.021, [(.0222, 0), (.0236, .003), (.0236, .006), (.0222, .009)], 'cuir', s, L=9, ferme=False) for i in range(10)]
def trocadero():   # l'ancien palais du Trocadéro (1878), sur sa colline, en face : la rotonde, les deux tours, les ailes en arc, la cascade ; centré, tourné vers -y ; 10 m plus haut que la Seine
    G.objet(N('troca')); s = F3(48, 32, 20); z0 = 0
    lathe(0, 0, z0, [(31, 0), (31, 3), (30, 3.4), (30, 17), (31, 17.6), (31, 19), (29, 19.2), (28.4, 27), (29.4, 27.6), (29.4, 28.6), (28, 29)], 'pie', s, L=12); lathe(0, 0, z0+29, [(28, 0), (26.5, 5), (21, 10), (13, 13.5), (6, 15), (5, 15.2), (5, 18), (5.6, 18.3), (0, 21.5)], 'zin', s, L=12)
    na = 18
    for i in range(na):   # les deux rangs d'arcades de la rotonde
        a = -pi*.98+pi*.96*(i+.5)/na
        with G.at(30.0*math.cos(a), 30.0*math.sin(a), z0, rz=a+pi/2):
            for w, h0, h1 in ((1.6, 4.4, 13.0), (1.1, 20.0, 25.4)): y = -.12 if h0 < 9 else 1.35; q = arcade(0, w, h1-w, F3(9, 7, 5), h0); G.add([(x, y, z) for x, z in q], [np.arange(len(q))[None]], 'noir', L=30); LOIN or barres([(x, y-.1, z) for x, z in q[:-1]], [(x, y-.1, z) for x, z in q[1:]], .22, 'pie2', 4)
            LOIN or lathe(2.55, -.4, 3.4, [(.55, 0), (.48, .6), (.42, 12), (.62, 12.6), (.62, 13.2)], 'pie2', 8, L=20)
    for u in S2:   # les deux tours de 82 mètres
        x = u*36; bx(x-4.6, x+4.6, -1, 8.2, 0, 62, 'pie', .1, L=20)
        for z in (19, 30, 41, 52, 61.5): bx(x-5.1, x+5.1, -1.5, 8.7, z, z+.9, 'pie2', .1, L=20)
        for z, h in ((21, 7), (32, 7), (43, 7), (53.6, 6.6)):
            for dx in (-1.7, 1.7): q = arcade(x+dx, .95, z+h-.95, 6, z); G.add([(a, -1.08, b) for a, b in q], [np.arange(len(q))[None]], 'noir', L=30); [G.add([(x+w*4.68, 3.6+(a-x), b) for a, b in q][::int(w)], [np.arange(len(q))[None]], 'noir', L=30) for w in S2]
        bx(x-5.6, x+5.6, -2, 9.2, 62.4, 63.6, 'pie', .1, L=20); [bx(x+a*4.4-.5, x+a*4.4+.5, 3.6+b*4.4-.5, 3.6+b*4.4+.5, 63.6, 69.5, 'pie', .05, L=20) for a in S2 for b in S2]; bx(x-5.4, x+5.4, -1.8, 9.0, 69.5, 70.6, 'pie2', .1, L=20); lathe(x, 3.6, 70.6, [(4.8, 0), (4.6, 1.6), (3.9, 3.4), (2.6, 5.2), (1.2, 6.4), (.9, 8.4), (0, 10.5)], 'or_', F3(16, 12, 8), L=20)
    R = 118; cy = -84; n = F3(30, 24, 14)   # les ailes : deux longs portiques courbes, vers le jardin
    for u in S2:
        T = [math.radians(18.5+i*60/n) for i in range(n+1)]; P = lambda t, r, z: (u*r*math.sin(t), cy+r*math.cos(t), z)
        for (r0, z0_), (r1, z1_), m in (((R-7, 0), (R-7, 1.6), 'pie2'), ((R-7, 1.6), (R-6.4, 1.6), 'pie'), ((R-6.4, 11.4), (R-7.2, 11.6), 'pie2'), ((R-7.2, 11.6), (R-7.2, 13.2), 'pie'), ((R-7.2, 13.2), (R+1, 16.4), 'zin'), ((R+1, 16.4), (R+8, 13.2), 'zin'), ((R+8, 13.2), (R+8, 0), 'pie'), ((R-1.4, 1.6), (R-1.4, 11.6), 'pie2'), ((R-6.4, 1.6), (R-1.4, 1.6), 'pie')): v = P(T[n//2], r0, 0); d = (0, 0, 1) if abs(z1_-z0_) < .3 else np.array([v[0], v[1]-cy, 0])*(1 if r0 > R+2 and m == 'pie' else -1)/R+np.array([0, 0, 1.5 if m == 'zin' else 0]); nappe([[P(t, r0, z0_) for t in T], [P(t, r1, z1_) for t in T]], m, vers=d, L=30)
        for t in T: lathe(*P(t, R-6.6, 1.6)[:2], 1.6, [(.75, 0), (.55, .5), (.50, 8.6), (.85, 9.2), (.85, 9.9)], 'pie', F3(10, 7, 5), L=20)
        for a in (T[0], T[-1]):
            with G.at(*P(a, R, 0), rz=-u*a): bx(-8.5, 8.5, -9.5, 9.5, 0, 18, 'pie', .1, L=20); bx(-9, 9, -10, 10, 18, 19, 'pie2', .1, L=20); lz_ = [(-9, -10), (9, -10), (9, 10), (-9, 10)]; [G.add([(*lz_[i], 19), (*lz_[(i+1) % 4], 19), (0, 0, 27)], [np.array([[0, 1, 2]])], 'zin', L=40) for i in range(4)]; [(lambda q: G.add([(x, -9.58, z) for x, z in q], [np.arange(len(q))[None]], 'noir', L=30))(arcade(x0, 1.3, 11, 7, 3)) for x0 in (-5, 0, 5)]
    for i in range(8): z = -i*1.35; y = -34-i*8.5; bx(-9-i*.5, 9+i*.5, y-8.6, y, z-6, z, 'pie', .08, L=20); LOIN or nappe([[(x, y-8.62, z-t) for x in (-6, 6)] for t in (0, 1.3)], 'blanc', vers=(0, -1, 0), L=20); bx(-6, 6, y-8.3, y-.3, z, z+.06, 'ver', 0, L=20); [bx(s*(9.6+i*.5)-.7, s*(9.6+i*.5)+.7, y-8.6, y, z-6, z+.9, 'pie2', .06, L=20) for s in S2]   # la cascade
def pont12():   # le pont d'Iéna : cinq arches, ses quatre groupes de cavaliers ; axe y, 155 m, 14 m de large ; le tablier à z = 0
    G.objet(N('pont')); n = 5; L_ = 31.; w = 7.; r = 14
    for y in S2:
        for i in range(n):
            xc = -77.5+L_*(i+.5); T = np.linspace(0, pi, F3(17, 11, 7)); A = [(y*w, xc+r*math.cos(t), -8.6+5.6*math.sin(t)) for t in T]; B = [(y*w, xc+r*1.107*math.cos(t), -.6) for t in T]; nappe([A, B], 'pie', vers=(y, 0, 0), L=9); LOIN or barres(A[:-1], A[1:], .28, 'pie2', 4)
            bx(min(y*w, y*w*.98), max(y*w, y*w*.98), xc+r, xc+L_-r, -12, -.6, 'pie', 0, L=20); LOIN or lathe(y*w*1.0, xc+L_/2, -4.4, [(1.5, 0), (1.5, .3), (1.0, .8), (.6, 1.8), (0, 2.2)], 'pie2', 8, L=9)
        bx(y*w-.3, y*w+.3, -78, 78, -.7, .95, 'pie2', .05, L=20); bx(y*w-.4, y*w+.4, -78, 78, .9, 1.1, 'pie', .04, L=20)
        for v in S2: bx(y*8.4-2, y*8.4+2, v*80-2.6, v*80+2.6, -8, 5.2, 'pie', .1, L=20); bx(y*8.4-2.3, y*8.4+2.3, v*80-2.9, v*80+2.9, 5.2, 5.8, 'pie2', .06, L=20); [lisr([(y*8.4+a*.55, v*80+b*1.0, 5.8), (y*8.4+a*.4, v*80+b*.95, 7.2), (y*8.4, v*80+b*.7, 8.0)], [.18, .22, .35], 'pie2', 6, 3) for a in S2 for b in S2]; boule(y*8.4, v*80, 8.2, .78, 'pie2', (.85, 1.75, .85), 12, 8); lisr([(y*8.4, v*80-1.0, 8.5), (y*8.4, v*80-1.6, 9.5), (y*8.4, v*80-2.2, 9.5)], [.5, .34, .2], 'pie2', 7, 3); lisr([(y*8.4+y*1.1, v*80-.6, 5.8), (y*8.4+y*1.1, v*80-.6, 7.6), (y*8.4+y*1.05, v*80-.6, 8.4)], [.28, .36, .2], 'pie2', 7, 3); boule(y*8.4+y*1.05, v*80-.6, 8.75, .24, 'pie2', nu=8, nv=6)
    for i in range(n): xc = -77.5+L_*(i+.5); T = np.linspace(0, pi, F3(17, 11, 7)); nappe([[(x, xc+r*math.cos(t), -8.6+5.6*math.sin(t)) for t in T] for x in (-w, w)], 'pie2', vers=(0, 0, -1), L=30)
    bx(-w, w, -78, 78, -.7, 0, 'pie2', .02, L=30); LOIN or [lathe(s*6.4, y, 0, [(.18, 0), (.10, .4), (.07, 3.4), (.16, 3.5), (.20, 4.1), (.05, 4.3)], 'efs', 7, L=9) for s in S2 for y in np.linspace(-65, 65, 7)]
def roue():   # la Grande Roue de l'avenue de Suffren (1900) : cent mètres ; le quarantième de la jante, ses rayons et sa voiture ; ses béquilles ; axe y, le moyeu en 0
    G.objet(N('r_part')); a = pi/40; R1, R2 = 46.5, 41.5; p = lambda R, t, y: (R*math.sin(t), y, R*math.cos(t))
    for y in (-4.2, 4.2): barres([p(R1, -a, y), p(R2, -a, y)], [p(R1, a, y), p(R2, a, y)], (.30, .20), 'blanc', 4); barres([p(R2, -a, y), p(R2, a, y), p(R2, 0, y)], [p(R1, 0, y), p(R1, 0, y), p(R1, 0, y)], .12, 'blanc'); barres([(0, y*.75, 0)], [p(R2, 0, y)], .07, 'efs')
    barres([p(R1, 0, -4.2), p(R2, 0, -4.2), p(R2, 0, -4.2), p(R1, 0, -4.2)], [p(R1, 0, 4.2), p(R2, 0, 4.2), p(R1, 0, 4.2), p(R2, 0, 4.2)], (.24, .18, .08, .08), 'blanc')
    G.objet(N('r_cab')); bx(-2.1, 2.1, -3.6, 3.6, -3.4, -.9, 'acaj', .06, L=9); bx(-2.13, 2.13, -3.3, 3.3, -2.5, -1.3, 'ver', .02, L=9); bx(-1.8, 1.8, -3.63, 3.63, -2.5, -1.3, 'ver', .02, L=9); [bx(s*2.1-.06, s*2.1+.06, y-.08, y+.08, -3.4, -.9, 'or_', .01, L=9) for s in S2 for y in np.linspace(-3.5, 3.5, F3(7, 5, 3))]; bx(-2.3, 2.3, -3.8, 3.8, -.95, -.72, 'blanc', .05, L=9); nappe([[(2.3*math.cos(t), y, -.72+.55*math.sin(t)) for t in np.linspace(0, pi, 7)] for y in (-3.8, 3.8)], 'rouge', vers=(0, 0, 1), L=9); barres([(0, -3.6, -.3), (0, 3.6, -.3)], [(0, -4.2, .1), (0, 4.2, .1)], .10, 'efs', 4)
    G.objet(N('r_pied')); H = 54.
    for y in S2:
        for s in S2:
            A, B = np.array([s*26., y*11, -H]), np.array([s*1.2, y*6.2, 0]); q = lambda u, d, e: A+(B-A)*u+np.array([s*d*(1-u*.75), 0, 0])+np.array([0, y*e*(1-u*.6), 0]); n = F3(16, 12, 7); U = np.linspace(0, 1, n+1)
            for d, e in ((-3.2, 0), (3.2, 0), (-3.2, -3), (3.2, -3)) if not LOIN else ((-3.2, 0), (3.2, 0)): caisson(q(0, d, e), q(1, d, e), .28, 'ef')
            for e in (0, -3) if not LOIN else (0,): barres([q(u, -3.2, e) for u in U[:-1]]+[q(u, 3.2, e) for u in U[:-1]]+[q(u, -3.2, e) for u in U], [q(u, 3.2, e) for u in U[1:]]+[q(u, -3.2, e) for u in U[1:]]+[q(u, 3.2, e) for u in U], .13, 'ef3')
            LOIN or barres([q(u, d, 0) for d in (-3.2, 3.2) for u in U[:-1]], [q(u, d, -3) for d in (-3.2, 3.2) for u in U[1:]], .10, 'ef2'); bx(s*26-5, s*26+5, y*9.5-3.4, y*9.5+3.4, -H-.6, -H+1.4, 'pie', .1, L=9)
    with G.at(0, 0, 0, rx=pi/2): lathe(0, 0, -7.4, [(1.0, 0), (1.0, 2.2), (2.6, 2.4), (2.6, 3.0), (.95, 3.2), (.95, 11.6), (2.6, 11.8), (2.6, 12.4), (1.0, 12.6), (1.0, 14.8)], 'efs', F3(20, 12, 8), L=20)
    bx(-34, 34, -15, 15, -H-.2, -H+5, 'pie', .1, L=20); bx(-34.6, 34.6, -15.6, 15.6, -H+5, -H+5.6, 'pie2', .1, L=20); LOIN or [(lambda q: G.add([(x, s*15.1, z) for x, z in q][::-1 if s > 0 else 1], [np.arange(len(q))[None]], 'noir', L=30))(arcade(x0, 1.5, -H+2.8, 7, -H+.2)) for x0 in np.linspace(-29, 29, 11) for s in S2]
def ecole():   # l'École militaire, au bout du Champ-de-Mars ; tournée vers -y
    G.objet(N('ecole')); bx(-105, 105, 0, 16, 0, 13.5, 'pie', .1, L=30); bx(-105.6, 105.6, -.6, 16.6, 13.5, 14.5, 'pie2', .1, L=30); toit_(-105, 105, 0, 16, 14.5, 6, 'zin'); bx(-20, 20, -6, 22, 0, 17.5, 'pie', .1, L=30); bx(-20.8, 20.8, -6.8, 22.8, 17.5, 19, 'pie2', .1, L=30)
    [lathe(x, -7.2, 1, [(1.05, 0), (.92, .8), (.80, 14.2), (1.15, 15.2), (1.15, 16.4)], 'pie', F3(14, 9, 6), L=30) for x in np.linspace(-15, 15, 8) if abs(x) > 1]; bx(-17, 17, -8.6, -6, 17.4, 19.2, 'pie2', .08, L=30); G.add([(-17, -8.6, 19.2), (17, -8.6, 19.2), (0, -8.6, 24.5)], [np.array([[0, 1, 2]])], 'pie', L=40); [G.add([(s*17, -8.6, 19.2), (0, -8.6, 24.5), (0, 0, 24.5), (s*17, 0, 19.2)][::int(s)], [np.array([[0, 1, 2, 3]])], 'zin', L=40) for s in S2]
    P4 = [(1-t**2.4)**.8 for t in np.linspace(0, .9, 8)]; nappe([[(a*15*k, 8+b*13*k, 19+15*i/7) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for i, k in enumerate(P4)], 'zin', vers='dehors', L=30); bx(-4.5, 4.5, 4, 12, 33.6, 36.5, 'pie', .1, L=30); lathe(0, 8, 36.5, [(3, 0), (2.4, 2), (1, 3.4), (.4, 6), (0, 8)], 'zin', 10, L=30)
    for x in np.linspace(-101, 101, F3(41, 31, 21)):
        if abs(x) > 21: [bx(x-.95, x+.95, -.06, 0, a, b, 'noir', 0, L=30) for a, b in ((1.4, 4.9), (7.2, 11.6))]
    [bx(x-1, x+1, -6.08, -6, a, b, 'noir', 0, L=30) for x in np.linspace(-14, 14, 7)+0 for a, b in ((2, 7), (9.4, 14.8))]
def toit_(x0, x1, y0, y1, z, h, m): e = (y1-y0)/2; V = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), (x0+e, (y0+y1)/2, z+h), (x1-e, (y0+y1)/2, z+h)]; G.add(V, [np.array([[0, 1, 5, 4], [2, 3, 4, 5]]), np.array([[1, 2, 5], [3, 0, 4]])], m, L=40)
def arbres():   # deux ormes nus de février, une charpente de branches qui s'affine jusqu'aux ramilles
    for v in (1, 2):
        G.objet(N('arbre%d' % v)); R = np.random.default_rng(40+v); P, Q, r_ = [], [], []; prof = F3(5, 4, 3)
        def pousse(p, d, l, r, k):
            q = p+d*l; P.append(p); Q.append(q); r_.append(r)
            if k == 0: return
            for i in range(3 if k > 1 or not LOIN else 2):
                a = R.uniform(0, 2*pi); u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); w = np.cross(d, u); e = R.uniform(.35, .85) if i else R.uniform(.05, .25); n = d+(u*math.cos(a)+w*math.sin(a))*e+np.array([0, 0, .10]); n /= np.linalg.norm(n); pousse(p+d*l*(1 if i == 0 else R.uniform(.55, 1)), n, l*R.uniform(.62, .80), r*(.66 if i == 0 else .50), k-1)
        pousse(np.zeros(3), np.array([.02, .01, 1.]), 3.6, .24, prof); r_ = np.maximum(np.array(r_), .022 if not LOIN else .05); barres(P, Q, r_, 'ecorce', 3 if LOIN else 4)
        LOIN or lathe(0, 0, -.1, [(.42, 0), (.30, .25), (.25, .7)], 'ecorce', 7, L=9)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(12); sculpt.FIN = .5 if (loin or MOB) else 1.
    [globals()[q]() for q in os.environ.get('PIECES', 'pilier,pilier2,arche,corps1,pavillon,etage2,fut,sommet,objets,trocadero,pont12,roue,ecole,arbres').split(',')]
tout(False); tout(True)
if __name__ == '__main__':
    vx = lambda *n: [_maillage(q)[i] for q in n for i in (0, 4)]
    finition('tour', sols=dict(objets=0, longuevue=None, manivelle=None, r_part=None, r_cab=None, r_pied=None, sommet=None, fut=None, pilier2=None, etage2=None, pont=None, troca=None, etage1=None, pavillon=None, arche=None), r_l=.12, clair=.20, sol0=0)

# (10.559) Le marché couvert Saint-Quentin (1866), au coin du boulevard de Magenta et de la rue de Chabrol : la halle de fonte, de verre et de brique ;
#   les travées, le porche, la charpente et les étals du dedans, le toit de zinc et ses verrières (d'après photos et vue du ciel)
#   python halle.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; hl_toit : x = est, y = nord, autour de (192, 190)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commerces.py').read().split('\ndef pharmacie(')[0])
S2 = (-1, 1); B = 2.7   # demi-travée
for n, c, k in (('h_fe', '#22332e', {}), ('h_fe2', '#2d443c', {}), ('h_me', '#8d7358', dict(tex='vincent', ech=1.2)), ('h_me2', '#a58a6a', dict(tex='vincent', ech=1.2)), ('h_ta', '#e2d8c4', dict(tex='taille', ech=1.4)), ('h_b1', '#e0c4a0', {}), ('h_b2', '#c98a68', {}), ('h_b3', '#a85a40', {}), ('h_zn', '#8f9ba3', {}), ('h_zn2', '#78848c', {}), ('h_vr', '#a9c4cf', {}), ('h_vr2', '#8fb0be', {}), ('h_vt', '#12633f', {}), ('h_sol', '#b9a58a', {}), ('h_boi', '#b98a55', {}), ('h_fd', '#8a8f84', {}), ('h_fd2', '#7d8a88', {})):
    try: mat(n, c, **k)
    except Exception: mat(n, c)
def arc(x0, x1, z0, f, n): # l'arc surbaissé
    c = (x0+x1)/2; h = (x1-x0)/2; R = (h*h+f*f)/(2*f); a = math.asin(h/R); return [(c+R*math.sin(t), z0+f-R+R*math.cos(t)) for t in np.linspace(-a, a, n)]
def bande(P, y0, y1, e, m):   # un fer courbe : la face, le dessous et le dessus
    n = len(P); V = [(x, y, z+dz) for dz in (0, e) for y in (y0, y1) for x, z in P]; q = lambda a, b: [[a+i, a+i+1, b+i+1, b+i] for i in range(n-1)]
    G.add(V, [np.array(q(0, 2*n)), np.array([r[::-1] for r in q(0, n)]), np.array(q(2*n, 3*n))], m, L=9)
def colonne(x):
    lz(x-.20, x+.20, -.20, .20, 0, .34, 'h_fe', .02); lathe(x, 0, 0, [(.17, .34), (.17, .42), (.125, .50), (.115, 1.9), (.15, 1.95), (.15, 2.05), (.11, 2.12), (.10, 4.75), (.14, 4.80), (.14, 4.88), (.11, 4.94), (.17, 5.18), (.20, 5.22), (.20, 5.32)], 'h_fe', F_(12, 7), L=9); lz(x-.13, x+.13, -.13, .13, 5.32, 6.55, 'h_fe', .01)
    if not LOIN: tube([(x, -.12, 5.35), (x, -.20, 5.85), (x, -.42, 6.35), (x, -.62, 6.60)], .035, 'h_fe', 6, L=9); tube([(x, -.13, 6.45), (x, -.60, 6.55)], .03, 'h_fe', 5, L=9); lathe(x, 0, 0, [(.118, 1.0), (.135, 1.03), (.118, 1.06)], 'h_fe2', 10, L=9)
def corniche():
    lz(-B, B, -.10, .10, 6.38, 6.72, 'h_fe', .01); lz(-B, B, -.52, -.08, 6.72, 6.80, 'h_fe', .01); lz(-B, B, -.66, -.50, 6.70, 6.94, 'h_fe2', .02)
    if not LOIN: [lz(x-.05, x+.05, -.30, -.10, 6.58, 6.72, 'h_fe2', .0) for x in np.arange(-B+.27, B, .54)]; [disq(x, -.105, 6.55, .07, 'h_fe2', 10) for x in np.arange(-B+.27, B, .54)]
def baie():   # la grande baie vitrée : les petits fers, l'arc, l'écoinçon ajouré
    P = arc(-B+.13, B-.13, 5.02, 1.02, F_(19, 9)); bande(P, -.07, .05, .13, 'h_fe')
    zt = lambda x: np.interp(x, [p[0] for p in P], [p[1] for p in P])
    for i in range(1, 12):
        x = -B+i*2*B/12; e = .030 if i % 4 == 0 else .016; plan(x-e, x+e, -.02, 2.15, zt(x), 'h_fe'); LOIN or [G.add([(x+s*e, -.02, 2.15), (x+s*e, .03, 2.15), (x+s*e, .03, zt(x)), (x+s*e, -.02, zt(x))], [np.array([[0, 1, 2, 3][::s]])], 'h_fe', L=9) for s in S2]
        plan(x-.014, x+.014, -.02, zt(x)+.13, 6.38, 'h_fe')
    [plan(-B+.1, B-.1, -.025, z-.022, z+.022, 'h_fe') for z in (3.2, 4.25, 5.28)]
    if not LOIN: [bande(arc(s*2.12-.30, s*2.12+.30, 5.92, .28, 9), -.04, .02, .03, 'h_fe') or tube([(s*2.12+.21*math.cos(t), -.03, 5.98+.21*math.sin(t)) for t in np.linspace(0, 2*pi, 17)], .022, 'h_fe', 5, L=9) for s in S2]
def soubassement():
    r = np.random.default_rng(3); z = 0
    for j, h in enumerate((.22, .20, .20)):   # la meulière, à joints clairs
        lz(-B, B, -.13, .1, z, z+h, 'h_ta', 0) if LOIN else None; x = -B
        while x < B-.01 and not LOIN:
            w = min(r.uniform(.22, .52), B-x); w = B-x if B-x-w < .18 else w; lz(x+.012, x+w-.012, -.16-r.uniform(0, .03), .1, z+.010, z+h-.010, 'h_me' if r.random() < .6 else 'h_me2', .012); x += w
        z += h
    lz(-B, B, -.125, .1, 0, .62, 'h_me2' if LOIN else 'h_ta', 0); lz(-B, B, -.20, .12, .62, .71, 'h_ta', .015)
    nx, nz = 24, 14; dx, dz = 2*B/nx, 1.0/nz; plan(-B, B, -.092, .71, 1.71, 'h_ta'); jo = 0 if LOIN else .006   # la brique en losanges
    for k in range(nz):
        o = (k % 2)*.5*dx; av = None
        for i in range(-1, nx):
            a, b = max(-B, -B+i*dx+o), min(B, -B+(i+1)*dx+o)
            if b-a < .02: continue
            u = ((a+b)/2+B)/(2*B)*3 % 1; v = abs((k+.5)/nz*2-1); d = abs(u*2-1)+v; m = 'h_b2' if d < .30 else 'h_b1' if d < .62 else 'h_b3' if d < .86 else 'h_b1' if d < 1.12 else 'h_b2'
            if not LOIN: plan(a+jo, b-jo, -.10, .71+k*dz+jo, .71+(k+1)*dz-jo, m); continue
            if av and av[2] == m: av[1] = b; continue   # de loin : les briques d'une même couleur ne font qu'une
            if av: plan(av[0], av[1], -.10, .71+k*dz, .71+(k+1)*dz, av[2])
            av = [a, b, m]
        if av: plan(av[0], av[1], -.10, .71+k*dz, .71+(k+1)*dz, av[2])
    lz(-B, B, -.13, .05, 1.71, 1.79, 'h_fe', .005); lz(-B, B, -.13, .05, 2.08, 2.17, 'h_fe', .005); plan(-B, B, -.02, 1.79, 2.08, 'h_fe2')
    if not LOIN:
        for i in range(18): x = -B+(i+.5)*2*B/18; [G.add([(x-s*.15, -.07, 1.79), (x-s*.15+.028, -.07, 1.79), (x+s*.15+.028, -.07, 2.08), (x+s*.15, -.07, 2.08)], [np.array([[0, 1, 2, 3]])], 'h_fe', L=9) for s in S2]
def travee(): G.objet(N('hl_tr')); colonne(-B); soubassement(); baie(); corniche()
def pilier(): G.objet(N('hl_pi')); colonne(0)
def porche():
    G.objet(N('hl_po')); colonne(-B); baie(); corniche(); w = 1.85
    for s in S2: lz(s*2.28-.40, s*2.28+.40, -.13, .1, 0, 2.05, 'h_ta', .01); lz(s*2.28-.40, s*2.28+.40, -.16, .1, 0, .5, 'h_me', .02); colonne(s*w) if False else lz(s*w-.09, s*w+.09, -.16, .16, 0, 2.95, 'h_fe', .015)
    [lz(s*2.28-.32, s*2.28+.32, -.15, -.13, .7, 1.9, 'h_b2', .005) for s in S2]
    lz(-B+.1, B-.1, -.42, -.10, 2.42, 3.06, 'h_vt', .02); [plan(-B+.12, B-.12, -.425, z, z+.03, 'c_bl') for z in (2.48, 2.97)]; lettres('MARCHÉ SAINT-QUENTIN', 0, -.425, 2.63, .24, .003, 'c_bl', SER)
    [lz(-w, w, -.12, .12, 2.17, 2.42, 'h_fe', .01)]
    if not LOIN:   # la grille repliée de chaque côté, les deux drapeaux
        for s in S2: [tube([(s*(w-.10-i*.055), .10+(i % 2)*.07, .05), (s*(w-.10-i*.055), .10+(i % 2)*.07, 2.15)], .012, 'h_fe', 5, L=9) for i in range(6)]
    for s in S2:
        tube([(s*.10, -.40, 3.05), (s*.62, -1.05, 4.35)], .016, 'h_boi', 5, L=9)
        for q, m in enumerate(('c_bu', 'c_bl', 'c_rg')): nappe([[(s*(.36+.26*t)+s*(q+f)*.17, -.725-.325*t-.04*math.sin((q+f)*2.2), 3.70+.65*t-(q+f)*.16) for t in (0, .5, 1)] for f in np.linspace(0, 1, F_(4, 2))], m, double=True, L=9)
def dedans(por, v=0):   # ce qu'on voit à travers les vitres : les colonnettes, les fermes en éventail, les lampes, les enseignes des étals ; par le porche, les étals eux-mêmes
    G.objet(N('i_hlp' if por else 'i_hl'+('' if not v else str(v+1)))); Y = 5.2; plan(-B, B, Y, 0, 6.5, 'h_fd'); [plan(x-.02, x+.02, Y-.02, 3.0, 6.5, 'h_fe2') for x in np.arange(-B+.45, B, .9)]; plan(-B, B, Y-.03, 3.0, 3.12, 'h_fe2'); plan(-B, B, Y-.03, 5.0, 5.1, 'h_fe2')
    G.add([(-B, .15, .02), (B, .15, .02), (B, Y, .02), (-B, Y, .02)], [np.array([[0, 1, 2, 3]])], 'h_sol', L=9); G.add([(-B, .1, 6.6), (B, .1, 6.6), (B, Y, 7.6), (-B, Y, 7.6)], [np.array([[3, 2, 1, 0]])], 'h_fd2', L=9)
    for x in (-B, 0) if not LOIN else (-B,):
        tube([(x, .15, 6.35), (x, Y, 7.35)], .05, 'h_fe', 5, L=9); tube([(x, 2.6, 0), (x, 2.6, 6.9)], .06, 'h_fe', 7, L=9); [tube([(x, 2.6, 5.2), (x, 2.6+s*.5, 6.2), (x, 2.6+s*1.5, 6.85+s*.2)], .03, 'h_fe', 5, L=9) for s in S2]
    r = np.random.default_rng(8 if por else 4)
    for x in (-1.55, 1.55): tube([(x, 1.3, 7.0), (x, 1.3, 3.85)], .010, 'h_fe', 4, L=9); lathe(x, 1.3, 0, [(.30, 3.62), (.10, 3.80), (.04, 3.90)], 'h_vt', 12, L=9); boule(x, 1.3, 3.62, .12, 'lampe', nu=10, nv=7); LAMPES.setdefault(G.cur, []).append((x, 1.3, 3.3))
    noms = (('PRIMEURS', 'c_vt', 'c_bl'), ('FROMAGES', 'c_jn', 'c_bl')) if por else ((('VOLAILLES', 'c_rg', 'c_bl'), ('FLEURS', 'c_vtf', 'c_bl')), (('POISSONS', 'c_bu', 'c_bl'), ('TRIPERIE', 'c_vi3', 'c_bl')), (('CRÉMERIE', 'c_bge', 'c_bl'), ('OLIVES', 'c_vb2', 'c_bl')))[v]
    for i, (t, a, b) in enumerate(noms):   # deux étals, leur store rayé, leur fronton peint
        c = (-1.36, 1.36)[i]; w = 1.12; n = 8
        for k in range(n): x0, x1 = c-w+k*2*w/n, c-w+(k+1)*2*w/n; G.add([(x0, 2.5, 2.42), (x1, 2.5, 2.42), (x1, 3.4, 2.92), (x0, 3.4, 2.92)], [np.array([[0, 1, 2, 3]])], a if k % 2 else b, L=9); plan(x0, x1, 2.5, 2.25, 2.42, a if k % 2 else b)
        lz(c-w, c+w, 3.38, 3.44, 2.92, 3.38, 'h_fe2' if a == 'c_jn' else a, .01); lettres(t, c, 3.38, 3.04, .22, .004, 'c_bl', SER); [tube([(c+s*w, 2.55, 0), (c+s*w, 2.55, 2.45)], .025, 'h_fe', 5, L=9) for s in S2]
        if not por: continue
        lz(c-w, c+w, 2.62, 3.3, 0, .72, 'h_boi', .01); plan(c-w, c+w, 4.0, .7, 2.9, 'c_chf')
        for j in range(3):
            for q in range(4):
                x = c-w+(q+.5)*2*w/4; y = 2.72+j*.24; z = .74+j*.17; col = (('c_rg', 'c_or2', 'c_vt', 'c_jn'), ('c_vb2', 'c_rgf', 'c_or2', 'c_vio'), ('c_jn', 'c_rg', 'c_vb2', 'c_or2'))[j][q] if i == 0 else ('c_fr', 'c_fr2', 'c_fr3', 'c_fr')[(q+j) % 4]
                lz(x-.25, x+.25, y-.11, y+.12, z, z+.07, 'h_boi' if i == 0 else 'c_bl', .0)
                if i == 0: [boule(x+u, y+v, z+.10+(.03 if abs(u) < .1 else 0), .052, col, nu=F_(7, 5), nv=F_(5, 3)) for u in np.linspace(-.19, .19, F_(5, 3)) for v in (-.05, .05)]
                else: lathe(x-.1, y, z, [(.001, .17), (.105, .17), (.11, .15), (.11, .08), (.001, .08)], col, 10, L=9); lz(x+.03, x+.21, y-.08, y+.08, z+.08, z+.18, 'c_fr2' if q % 2 else 'c_fr', .01)
A5 = [(163.1, 202.2), (211.5, 234.0), (218.2, 223.6), (208.0, 159.0), (195.5, 151.3)]
def toit():   # le toit de zinc : chaque côté a son versant (la croupe tombe juste, le polygone est convexe), sa verrière au faîte ; au milieu, le pavillon de verre
    G.objet(N('hl_toit')); P = [np.array((x-192, -(z-190))) for x, z in A5]; n = 5; E = []
    for i in range(n):
        a, b = P[i], P[(i+1) % n]; t = (b-a)/np.linalg.norm(b-a); nn = np.array((-t[1], t[0])); c_ = sum(P)/n
        if nn@(c_-a) < 0: nn = -nn
        E.append((a, t, nn, np.linalg.norm(b-a)))
    D = lambda i, p: E[i][2]@(p-E[i][0])
    def coupe(Q, f):   # garde le côté f >= 0
        R = []
        for k in range(len(Q)):
            p, q = Q[k], Q[(k+1) % len(Q)]; u, v = f(p), f(q)
            if u >= 0: R.append(p)
            if (u >= 0) != (v >= 0): R.append(p+(q-p)*u/(u-v))
        return R
    H = lambda d: float(np.interp(d, (-.62, 6.3, 12.2, 13), (6.92, 10.3, 8.2, 8.2)))
    def face(i, d0, d1, m, dz=0, u0=None, u1=None):
        a, t, nn, L = E[i]; Q = [a+t*u+nn*d for u, d in ((-90, d0), (L+90, d0), (L+90, d1), (-90, d1))]
        for j in range(n):
            if j != i: Q = coupe(Q, lambda p: D(j, p)-D(i, p)) if Q else Q
        if u0 is not None: Q = coupe(coupe(Q, lambda p: t@(p-a)-u0), lambda p: u1-t@(p-a))
        if len(Q) < 3: return None
        V = [(p[0], p[1], H(D(i, p))+dz) for p in Q]; s = sum(Q[k][0]*Q[(k+1) % len(Q)][1]-Q[(k+1) % len(Q)][0]*Q[k][1] for k in range(len(Q))); F = list(range(len(Q)))
        G.add(V, [np.array([[F[0], F[k], F[k+1]] if s > 0 else [F[0], F[k+1], F[k]]]) for k in range(1, len(Q)-1)], m, L=9); return Q
    for i in range(n):
        a, t, nn, L = E[i]
        for d0, d1, m in ((-.62, 6.3, 'h_zn'), (6.3, 12.2, 'h_zn2'), (12.2, 40, 'h_zn2')): face(i, d0, d1, m)
        for d0, d1 in ((-.62, 6.3), (6.3, 12.2)):   # les joints debout du zinc
            for u in np.arange(.6, L, 2.4 if LOIN else 1.2): face(i, d0, d1, 'h_zn2' if d0 < 0 else 'h_zn', .045, u-.045, u+.045)
        if L > 30:   # la verrière du faîte, relevée d'un mètre
            u0, u1 = L*.24, L*.80; w = 1.5; pt = lambda u, d, z: tuple((a+t*u+nn*d))+(z,); h0, h1, h2 = 9.5, 10.75, 11.35
            qd = lambda A_, m: [G.add(A_, [np.array([[0, 1, 2, 3]])], m, L=9), G.add(A_, [np.array([[3, 2, 1, 0]])], m, L=9)]
            for s in S2: qd([pt(u0, 6.3+s*w, h0), pt(u1, 6.3+s*w, h0), pt(u1, 6.3+s*w, h1), pt(u0, 6.3+s*w, h1)], 'h_zn'); qd([pt(u0, 6.3+s*(w+.15), h1-.05), pt(u1, 6.3+s*(w+.15), h1-.05), pt(u1, 6.3, h2), pt(u0, 6.3, h2)], 'h_vr'); [tube([pt(u, 6.3+s*(w+.15), h1-.03), pt(u, 6.3, h2+.02)], .035, 'h_fe', 4, L=9) for u in np.arange(u0, u1+.1, 2.4 if LOIN else 1.2)]
            for u in (u0, u1): G.add([pt(u, 6.3-w, h0), pt(u, 6.3+w, h0), pt(u, 6.3+w, h1), pt(u, 6.3, h2), pt(u, 6.3-w, h1)], [np.array([[0, 1, 2, 3, 4]]), np.array([[4, 3, 2, 1, 0]])], 'h_vr2', L=9)
            tube([pt(u0-.1, 6.3, h2), pt(u1+.1, 6.3, h2)], .06, 'h_zn2', 6, L=9)
    Q = [P[0]*0+q for q in P]; big = [np.array(p) for p in ((-60., -60.), (60., -60.), (60., 60.), (-60., 60.))]
    for j in range(n): big = coupe(big, lambda p: D(j, p)-13.2)
    if len(big) >= 3:   # le pavillon du milieu
        c = sum(big)/len(big); m = len(big); k_ = .86; z0, z1, z2 = 8.2, 10.0, 13.2
        for k in range(m):
            p, q = big[k], big[(k+1) % m]; p2, q2 = c+(p-c)*k_, c+(q-c)*k_
            for A_, mt in (([(*p, z0), (*q, z0), (*q, z1), (*p, z1)], 'h_vr2'), ([(*(c+(p-c)*1.08), z1-.05), (*(c+(q-c)*1.08), z1-.05), (*c, z2), (*c, z2)], 'h_vr')):
                F = [[0, 1, 2, 3]] if A_[2] != A_[3] else [[0, 1, 2]]; G.add(A_, [np.array(F), np.array([f[::-1] for f in F])], mt, L=9)
            l = np.linalg.norm(q-p); tube([(*p, z1), (*q, z1)], .07, 'h_fe', 5, L=9); tube([(*(c+(p-c)*1.08), z1), (*c, z2)], .06, 'h_fe', 5, L=9)
            for f in np.linspace(0, 1, max(2, int(l/(2.4 if LOIN else 1.1)))+1)[1:-1]: r = p+(q-p)*f; tube([(*r, z0), (*r, z1)], .03, 'h_fe', 4, L=9); tube([(*(c+(r-c)*1.08), z1), (*(c+(r-c)*.05), z2-.14)], .028, 'h_fe', 4, L=9)
        lathe(c[0], c[1], z2-.1, [(.25, 0), (.25, .2), (.10, .35), (.06, 1.1), (.001, 1.3)], 'h_fe', 9, L=9)
    a, b = P[4], P[0]; G.add([(*a, 0), (*b, 0), (*b, 7.), (*a, 7.)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'h_ta', L=9)
def tout(loin):
    global LOIN; LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; travee(); pilier(); porche(); dedans(False); dedans(False, 1); dedans(False, 2); dedans(True); toit()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U] if 'MAT' in globals() else None
if __name__ == '__main__': finition('halle', sols={n: None for n in G.objs}, vu=(), r_l=.05, clair=.18)

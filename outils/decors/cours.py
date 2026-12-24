# Les objets des cours de derrière : les hauts murs mitoyens de moellons, le local électrique, l'ancienne déchetterie, les armoires techniques, la tour E et son coq, le porche à l'horloge octogonale
#   python cours.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y vers l'intérieur, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/murs.py').read().split('\ndef tout(')[0])
for n, c in dict(moe1='#8d8069', moe2='#a39478', moe3='#776b59', moe4='#b3a68c', moe5='#94806a', mort='#6b604f', vieb='#94523c', vieb2='#7f4433', crem='#e8dfc8', crem2='#d8cdb2', vertf='#2f4638', acier='#7b838a', acier2='#6b7379', jaune='#eec02c', brunp='#6a4026', brunp2='#573219', roug='#b8382e', dor='#c9a04a').items(): mat(n, c, **(dict(tex='taille', ech=1.4) if n[:3] in ('moe', 'mor') or n[:4] == 'crem' else {}))
def moellons():   # trois morceaux de 2,94 m : des rangs de moellons irréguliers, des arases de brique, le mortier en creux
    S = 2.94
    for q in range(3):
        G.objet(N(f'mi_{q}')); g = np.random.default_rng(40+q); gz = np.random.default_rng(9); nappe([[(x, 0, z) for x in (-S/2, S/2)] for z in (0, S)], 'mort', vers=(0, -1, 0), L=1.5); z = 0; rang = 0
        while z < S-.02:
            br = rang in (3, 8); h = .07 if br else gz.uniform(.17, .31); reps = 2 if br else 1
            for _ in range(reps):
                h2 = min(h, S-z); 
                if S-z-h2 < .06: h2 = S-z
                x = -S/2
                while x < S/2-.01:
                    w = .235 if br else g.uniform(.20, .52); w = S/2-x if S/2-x-w < .12 else w; e = .014; y = -(.018 if br else g.uniform(.03, .07)); m = ('vieb', 'vieb2')[int(g.integers(2))] if br else ('moe1', 'moe2', 'moe3', 'moe4', 'moe5')[int(g.integers(5))]; j = lambda: 0 if br else g.uniform(-.012, .012); a, b, c, d = x+e*.6, x+w-e*.6, z+e*.6, z+h2-e*.6; k = min(.035, h2*.22)
                    F = [(a+k+j(), c+j()*.5), (b-k+j(), c), (b, c+k), (b+j()*.3, d-k), (b-k+j(), d), (a+k+j(), d+j()*.5), (a, d-k), (a, c+k)]; C = ((a+b)/2, (c+d)/2); I = [(C[0]+(u-C[0])*(1-1.5*k/(w)), C[1]+(v-C[1])*(1-1.5*k/h2)) for u, v in F]; n = 8
                    if LOIN: G.add([(u, y*.6, v) for u, v in F], [np.arange(8)[None]], m, L=9)
                    else: G.add([(u, 0, v) for u, v in F]+[(u, y, v) for u, v in I], [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]), np.arange(n, 2*n)[None]], m, L=9, ang=34)
                    x += w
                z += h2
            rang += 1
    G.objet(N('mi_ch')); lz(-S/2, S/2, -.12, .5, 0, .10, 'crem2', .02, L=.8); nappe([[(x, y, z) for x in (-S/2, S/2)] for y, z in ((-.10, .10), (.45, .22))], 'tuil3', vers=(0, 0, 1), L=9)   # le chaperon
def eclair(x, z, s, y):   # le triangle à l'éclair
    G.add([(x-s, y, z-s*.8), (x+s, y, z-s*.8), (x, y, z+s*.9)], [np.array([[0, 1, 2]])], 'noir', L=9); G.add([(x-s*.8, y-.002, z-s*.68), (x+s*.8, y-.002, z-s*.68), (x, y-.002, z+s*.68)], [np.array([[0, 1, 2]])], 'jaune', L=9)
    G.add([(x+s*.10, y-.004, z+s*.42), (x-s*.20, y-.004, z-s*.08), (x+s*.0, y-.004, z-s*.08), (x-s*.10, y-.004, z-s*.56), (x+s*.22, y-.004, z+s*.06), (x+s*.02, y-.004, z+s*.06)], [np.array([[0, 1, 2]]), np.array([[3, 4, 5]]), np.array([[0, 2, 5]]), np.array([[2, 3, 5]])], 'noir', L=9)
def grille_v(x0, x1, z0, z1, y, m='crem2'):   # une grille d'aération à lames
    lz(x0-.04, x1+.04, y-.03, y, z0-.04, z1+.04, m, .008); nappe([[(x, y-.032, z) for x in (x0, x1)] for z in (z0, z1)], 'noir', vers=(0, -1, 0), L=9); n = F3(7, 6, 4)
    for i in range(n): z = z0+(z1-z0)*(i+.2)/n; G.add([(x0, y-.055, z), (x1, y-.055, z), (x1, y-.034, z+(z1-z0)/n*.7), (x0, y-.034, z+(z1-z0)/n*.7)], [np.array([[0, 1, 2, 3]])], 'acier2', L=9)
def local_elec():   # 6 m de long, 2,60 m de fond, 3 m de haut ; la façade en y = 0
    G.objet(N('m_lele')); w, d, H = 3.0, 2.6, 3.0; lz(-w, w, 0, d, 0, H, 'crem', .01, L=.6); lz(-w-.05, w+.05, -.05, d+.05, 0, .42, 'socle', .02, L=.7)
    for s in S2: [lz(*sorted((s*(w+.02), s*(w-(.42 if i % 2 else .26)))), -.035, .3, .42+i*.32+.004, .42+(i+1)*.32-.004, PB(), .014, L=.7) for i in range(8)]
    for r, (a, b) in ((0, (-w, w)),): bande(a-.12, b+.12, [(.03, H-.10), (.08, H-.05), (.18, H+.02), (.20, H+.10), (.06, H+.15)], 'pb'); 
    with G.at(w, d/2, 0, rz=pi/2): bande(-d/2-.12, d/2+.12, [(.03, H-.10), (.08, H-.05), (.18, H+.02), (.20, H+.10), (.06, H+.15)], 'pb')
    with G.at(-w, d/2, 0, rz=-pi/2): bande(-d/2-.12, d/2+.12, [(.03, H-.10), (.08, H-.05), (.18, H+.02), (.20, H+.10), (.06, H+.15)], 'pb')
    T = ('tuil', 'tuil2', 'tuil3', 'tuil'); n = F3(9, 7, 1); k = F3(28, 20, 1)   # le toit à quatre pans, tuile par tuile
    P0 = [(-w-.24, -.24), (w+.24, -.24), (w+.24, d+.24), (-w-.24, d+.24)]; R0, R1 = (-w+1.1, d/2), (w-1.1, d/2); zb, zt = H+.12, H+1.05
    for i in range(4):
        a, b = P0[i], P0[(i+1) % 4]; c, e = ((R1, R0), (R1, R1), (R0, R1), (R0, R0))[i]; at = lambda u, t: ((a[0]*(1-t)+e[0]*t)*(1-u)+(b[0]*(1-t)+c[0]*t)*u, (a[1]*(1-t)+e[1]*t)*(1-u)+(b[1]*(1-t)+c[1]*t)*u, zb+(zt-zb)*t); G.add([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], [np.array([[0, 1, 2, 3]])], 'tuil3', L=9)
        if LOIN: continue
        for r in range(n):
            m = max(3, int(k*(math.dist(a, b)/6.5)*(1-.6*r/n)))
            for q in range(m): p = [at(q/m+.004, r/n), at((q+1)/m-.004, r/n), at((q+1)/m-.004, min(1, (r+1.2)/n)), at(q/m+.004, min(1, (r+1.2)/n))]; p = [(x, y, z+(.035 if g < 2 else .012)) for g, (x, y, z) in enumerate(p)]; G.add(p, [np.array([[0, 1, 2, 3]])], T[int(R_.integers(4))], L=9)
    tube([(*R0, zt+.03), (*R1, zt+.03)], .07, 'tuil', F3(8, 6, 4), L=9)
    lz(-.70, .70, -.07, .0, 0, 2.36, 'pb', .015, L=.7); lz(-.56, .56, -.085, -.05, .04, 2.22, 'vertf', .008); [lz(x-.012, x+.012, -.092, -.08, .06, 2.20, 'noir', .002) for x in (0,)]   # la porte de fer à deux tôles rivetées
    for z0, z1 in ((.16, .46), (1.72, 2.06)): [grille_v(s*.29-.18, s*.29+.18, z0, z1, -.085, 'vertf') for s in S2]
    LOIN or [boule(x, -.088, z, .012, 'vertf', (1, .5, 1), 6, 4) for x in (-.53, -.05, .05, .53) for z in np.linspace(.12, 2.12, 9)]; lisr([(.10, -.08, 1.02), (.10, -.14, 1.04), (.10, -.14, 1.18), (.10, -.08, 1.20)], [.012]*4, 'acier', 6, 5); lz(.05, .15, -.095, -.08, .98, 1.24, 'acier', .003)
    lz(-.24, .24, -.10, -.07, 2.42, 2.86, 'jaune', .004); eclair(0, 2.66, .15, -.102); [lz(-.18, .18, -.104, -.10, z, z+.022, 'noir', .001) for z in (2.47, )]; [grille_v(x-.34, x+.34, 1.95, 2.40, 0) for x in (-1.9, 1.9)]
    lz(1.0, 1.16, -.14, 0, 2.55, 2.63, 'fonte', .01); tube([(1.08, -.13, 2.58), (1.08, -.22, 2.54), (1.08, -.24, 2.44)], .02, 'fonte', 7, L=9); lathe(1.08, -.24, 2.34, [(.10, 0), (.09, .04), (.03, .11), (0, .12)], 'fonte', F3(12, 8, 5), L=9)
def dechetterie():   # 12 m de long, 2,80 m de haut : l'enduit crème, quatre portes de bois brun ; la troisième est à part
    G.objet(N('m_dech')); L_, H, w, h = 6.0, 2.8, .80, 2.15; X = (-4.5, -1.5, 1.5, 4.5); E = [-L_]+[v for x in X for v in (x-w, x+w)]+[L_]
    [nappe([[(x, 0, z) for x in (E[i], E[i+1])] for z in (.40, H)], 'crem', vers=(0, -1, 0), L=.6) for i in range(0, 10, 2)]; [nappe([[(x, 0, z) for x in (c-w, c+w)] for z in (h, H)], 'crem', vers=(0, -1, 0), L=.6) for c in X]; [lz(E[i], E[i+1], -.05, .1, 0, .42, 'socle', .015, L=.7) for i in range(0, 10, 2)]
    for s in S2: nappe([[(s*L_, y, z) for y in (0, 2.4)] for z in (0, H)], 'crem', vers=(s, 0, 0), L=.6)
    bande(-L_-.14, L_+.14, [(0, H-.16), (.05, H-.12), (.05, H-.02), (.14, H+.04), (.17, H+.12), (.17, H+.18), (0, H+.22)], 'pb'); nappe([[(x, y, z) for x in (-L_-.14, L_+.14)] for y, z in ((-.18, H+.19), (2.4, H+.30))], 'zinc', vers=(0, 0, 1), L=2); LOIN or [tube([(x, -.18, H+.21), (x, 2.4, H+.32)], .02, 'zinc2', 4, L=9) for x in np.arange(-L_, L_+.1, .75)]
    tube([(-L_-.1, -.24, H+.14), (L_+.1, -.24, H+.12)], .055, 'zinc2', F3(8, 6, 4), L=1.5); [tube([(s*(L_-.12), -.24, H+.10), (s*(L_-.12), -.10, H-.18), (s*(L_-.12), -.10, .05)], .042, 'zinc2', F3(8, 6, 4), L=1.5) for s in S2]
    for i, c in enumerate(X):
        with G.at(c, 0, 0):
            profil([(w+.13, 0), (w+.13, h+.13), (-w-.13, h+.13), (-w-.13, 0)], [(0, 0), (0, .05), (.03, .065), (.10, .065), (.13, 0)], 'pb', ferme=False, L=.6); tableau2(w, 0, h, .22)
            if i == 2: continue
            nappe([[(x, .21, z) for x in (-w, w)] for z in (0, h)], 'noir', vers=(0, -1, 0), L=9); [vantail(*sorted((s*.005, s*w)), h, .12) for s in S2]; tube([(.07, .10, 1.0), (.07, .05, 1.02), (.07, .05, 1.16), (.07, .10, 1.18)], .010, 'acier', 6, L=9)
    LOIN or [grille_v(x-.22, x+.22, 2.30, 2.50, 0) for x in (-3, 0, 3)]
    G.objet(N('m_vdec')); [vantail(*sorted((s*.005, s*w)), h, -.03) for s in S2]; lz(-.22, .22, -.052, -.028, 1.02, 1.08, 'acier', .004)   # la porte au cadenas (à part : elle s'ouvre)
def tableau2(w, a, b, p): [nappe([[(s*w, y, z) for y in (0, p)] for z in (a, b)], 'pb', vers=(-s, 0, 0), L=.7) for s in S2]; nappe([[(x, y, b) for y in (0, p)] for x in (-w, w)], 'pb', vers=(0, 0, -1), L=.7)
def vantail(x0, x1, h, y):   # un vantail de planches, ses traverses, ses pentures
    n = F3(5, 4, 1); [lz(x0+(x1-x0)*i/n+.003, x0+(x1-x0)*(i+1)/n-.003, y, y+.045, .02, h-.01, ('brunp', 'brunp2')[i % 2] if not LOIN else 'brunp', .005) for i in range(n)]; [lz(x0+.02, x1-.02, y-.022, y+.01, z, z+.12, 'brunp', .006) for z in (.22, 1.02, h-.32)]; c = x1 if x1 > .1 else x0; s = 1 if c > 0 else -1
    LOIN or [(lz(*sorted((c-s*.02, c-s*.52)), y-.034, y-.02, z+.04, z+.08, 'fonte', .003), boule(c-s*.52, y-.028, z+.06, .03, 'fonte', (1, .4, 1), 8, 5)) for z in (.22, h-.32)]
def technique():   # l'armoire technique de béton, 4 m : deux doubles portes de tôle à ouïes
    G.objet(N('m_tech')); lz(-2, 2, 0, 1.2, 0, 2.6, 'crem2', .02, L=.6); lz(-2.08, 2.08, -.08, 1.25, 2.6, 2.74, 'pb2', .025, L=.7); lz(-2.03, 2.03, -.03, 1.2, 0, .10, 'socle', .012)
    for c in (-.95, .95):
        lz(c-.88, c+.88, -.02, .02, .10, 2.24, 'acier2', .006)
        for s in S2:
            a, b = sorted((c+s*.012, c+s*.83)); lz(a, b, -.05, -.015, .14, 2.19, 'acier', .008); [grille_v(a+.10, b-.10, z, z+.42, -.05, 'acier') for z in (.32, 1.55)]; LOIN or [lz(c+s*.83-.02, c+s*.83+.02, -.07, -.045, z, z+.12, 'acier2', .004) for z in (.3, 1.1, 1.9)]
            tube([(c+s*.08, -.05, 1.06), (c+s*.08, -.10, 1.08), (c+s*.08, -.10, 1.24), (c+s*.08, -.05, 1.26)], .011, 'noir', 6, L=9)
    lz(-.17, .17, -.075, -.045, 1.55, 1.90, 'jaune', .003) if False else (lz(-.15, .15, -.03, -.0, 1.52, 1.84, 'jaune', .003), eclair(0, 1.70, .11, -.033))
RT = 2.8
def cyl(r, z0, z1, m, h=None, nu=None, t0=-pi/2, t1=pi/2):   # un pan de la demi-tour (l'axe à l'origine, la façade vers -y)
    n = nu or F3(28, 18, 10); K_ = max(1, round((z1-z0)/1.5)); T_ = np.linspace(t0, t1, n+1); V = [(r*math.sin(t), -r*math.cos(t), z0+(z1-z0)*j/K_) for j in range(K_+1) for t in T_]; U = [(r*t/.98, (z0+(z1-z0)*j/K_)/.98) for j in range(K_+1) for t in T_]
    G.add(V, [np.array([[j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i] for j in range(K_) for i in range(n)])], m, uv=U, L=9, ang=60)
def anneau(pts, m='pb'):   # une moulure qui fait le tour
    for (a, b), (c, d) in zip(pts, pts[1:]):
        n = F3(28, 18, 10); T_ = np.linspace(-pi/2, pi/2, n+1); V = [((RT+q)*math.sin(t), -(RT+q)*math.cos(t), z) for q, z in ((a, b), (c, d)) for t in T_]; G.add(V, [np.array([[i, i+1, n+2+i, n+1+i] for i in range(n)])], m, L=9, ang=60)
def fen_tour(z):
    w, a, b = .40, z+.70, z+2.25; y = -RT*math.cos(math.asin((w+.13)/RT))
    with G.at(0, y, 0): lz(-w-.02, w+.02, -.10, .1, a-.02, b+.02, 'noir', .002); encadre2(w, a, b); croisee(w, a, b, (.36, .68), -.115, 'blanc'); nappe([[(s*(w*(1-.7*u)), -.103, zz) for u in (0, 1)] for zz in (a, b) for s in (1,)], 'voile', vers=(0, -1, 0), L=9)
def encadre2(w, a, b): profil([(w, a), (w+.13, a) if False else (w, b), (-w, b), (-w, a)][0:4], [(0, 0), (0, .15), (-.03, .17), (-.10, .16), (-.13, .12), (-.13, 0)], 'pb', ferme=False, L=.6) if False else ([lz(*sorted((s*w, s*(w+.13))), -.16, .1, a, b+.13, 'pb', .02) for s in S2], lz(-w-.13, w+.13, -.165, .1, b, b+.15, 'pb', .02), bande(-w-.2, w+.2, [(.10, a-.13), (.20, a-.08), (.22, a-.03), (.22, a+.01), (.06, a+.03)], 'pb'))
def tour():
    G.objet(N('m_toe')); cyl(RT, 0, E_, 'briq'); fen_tour(0)
    G.objet(N('m_tob')); H = 6.86; cyl(RT, .9, H, 'briq'); cyl(RT+.07, 0, .86, 'pb2'); anneau([(.07, .86), (.05, .92), (.0, .95)]); anneau([(0, H-.50), (.05, H-.46), (.05, H-.22), (.11, H-.17), (.15, H-.10), (.15, H-.03), (0, H+.02)]); w, h = .56, 2.30; y = -RT*math.cos(math.asin((w+.24)/RT))   # la porte E, dans son avant-corps de pierre
    with G.at(0, y, 0):
        lz(-w-.24, w+.24, -.16, .3, 0, h+.24, 'pb', .02, L=.6); nappe([[(x, -.162, z) for x in (-w, w)] for z in (.02, h)], 'noir', vers=(0, -1, 0), L=9); bande(-w-.36, w+.36, [(.16, h+.24), (.24, h+.30), (.32, h+.36), (.34, h+.42), (.34, h+.47), (.05, h+.52)], 'pb')
        [panneaux(*sorted((s*.006, s*w)), (.07, .78, 1.05, 1.92), -.19, 'chene') for s in S2]; lz(-w, w, -.20, -.15, 1.97, 2.04, 'chene', .006); nappe([[(x, -.168, z) for x in (-w, w)] for z in (2.04, h)], 'miroir', vers=(0, -1, 0), L=9); [boule(s*.07, -.23, 1.02, .03, 'laiton', nu=10, nv=6) for s in S2]
    G.objet(N('m_toc')); anneau([(0, -.35), (.06, -.30), (.06, -.05), (.14, .02), (.30, .08), (.32, .20), (.42, .28), (.44, .40), (.10, .46)])
    if not LOIN:
        for t in np.linspace(-pi/2+.06, pi/2-.06, F3(26, 26, 1)):
            with G.at((RT+.0)*math.sin(t), -(RT+.0)*math.cos(t), 0, rz=t): lz(-.06, .06, -.27, 0, -.07, .06, 'pb', .01)
    P = [(2.98, .44), (3.0, .62), (2.86, 1.25), (2.5, 1.95), (1.92, 2.55), (1.15, 2.98), (.45, 3.2), (.22, 3.32), (.17, 3.7), (.24, 3.78), (.10, 3.92), (.05, 5.0)]; n = F3(24, 16, 8)   # la coupole de zinc à côtes, la flèche
    for (r0, z0), (r1, z1) in zip(P, P[1:]):
        T_ = np.linspace(-pi/2, pi/2 if r0 > .5 else 3*pi/2, n+1); G.add([(r*math.sin(t), -r*math.cos(t), z) for r, z in ((r0, z0), (r1, z1)) for t in T_], [np.array([[i, i+1, n+2+i, n+1+i] for i in range(n)])], 'zinc', L=9, ang=50)
    LOIN or [tube([((r+.02)*math.sin(t), -(r+.02)*math.cos(t), z) for r, z in P[1:8]], .03, 'zinc2', 5, L=9) for t in np.linspace(-pi/2+.02, pi/2-.02, 13)]; nappe([[(x, .0, z) for x in (-r, r)] for r, z in P[:8]], 'zinc2', vers=(0, 1, 0), L=9)
    boule(0, 0, 4.25, .13, 'dor', nu=F3(14, 10, 6), nv=F3(9, 6, 4)); [tube([(-.42*a, -.42*b, 4.62), (.42*a, .42*b, 4.62)], .014, 'fonte', 5, L=9) for a, b in ((1, 0), (0, 1))]; LOIN or [boule(s*.42*a, s*.42*b, 4.62, .028, 'dor', nu=7, nv=5) for a, b in ((1, 0), (0, 1)) for s in S2]
    C = [(-.34, .30), (-.44, .52), (-.40, .60), (-.28, .50), (-.20, .34), (-.02, .24), (.10, .30), (.16, .46), (.15, .56), (.20, .64), (.24, .60), (.27, .55), (.35, .52), (.27, .49), (.26, .40), (.24, .22), (.14, .08), (.03, .02), (-.12, .04), (-.24, .14)]   # le coq
    for s in S2: G.add([(x, s*.018, 5.0+z) for x, z in C], [np.arange(len(C))[::-s][None]], 'dor', L=9)
    LOIN or [boule(.19+i*.03, 0, 5.63+.02*(i % 2), .025, 'roug', nu=6, nv=4) for i in range(3)]; tube([(0, 0, 4.95), (0, 0, 5.06)], .014, 'fonte', 5, L=9)
def porche():   # le porche de l'horloge : l'arcade, sa voûte de brique, le bandeau, le pavillon de l'horloge octogonale, les balustres
    W, r, hs, H = 8.30, 2.3, 3.3, 6.7; G.objet(N('m_hoa')); mur_arc(-W/2, W/2, 0, H, 0, r, hs, 'briq', .30, 0); [lz(p, q, -.07, 0, 0, 1.16, 'pb2', .02, L=.6) for p, q in ((-W/2, -r-.02), (r+.02, W/2))]; [bande(p, q, [(.07, 1.16), (.06, 1.21), (0, 1.25)], 'pb', False) for p, q in ((-W/2, -r-.02), (r+.02, W/2))]; n = 21
    for i in range(n):
        t0, t1 = pi*i/n+.003, pi*(i+1)/n-.003; c = i == n//2; st = i % 3 == 0 or c; r1 = r+(.80 if c else .56 if st else .48); y = -.20 if c else -.09 if st else -.05; K_ = F3(3, 2, 2); T_ = np.linspace(t0, t1, K_); A_ = [(r*math.cos(t), hs+r*math.sin(t)) for t in T_]+[(r1*math.cos(t), hs+r1*math.sin(t)) for t in T_][::-1]; m = len(A_); G.add([(x, y, z) for x, z in A_]+[(x, .02, z) for x, z in A_], [np.arange(m)[None], np.array([[j, j+m, (j+1) % m+m, (j+1) % m] for j in range(m)])], PB() if st else 'briqc', L=1, ang=20)
    for s in S2: [lz(*sorted((s*r, s*(r+(.50 if i % 2 else .36)))), -.09, .02, 1.25+i*.405+.004, 1.25+(i+1)*.405-.004, PB(), .016, L=.7) for i in range(5)]; lz(*sorted((s*(r-.03), s*(r+.60))), -.15, .02, hs-.10, hs+.06, 'pb', .025, L=.7)
    boule(0, -.26, hs+r+.30, .12, 'pb3', (1, .6, 1), F3(12, 8, 6), F3(8, 6, 4)); LOIN or [lisr([(0, -.26, hs+r+.38), (x*.5, -.27, hs+r+.50), (x, -.26, hs+r+.54+.12*math.cos(x*9))], [.04, .035, .006], 'pb3', 5, 4) for x in (-.15, -.075, 0, .075, .15)]
    LOIN or [(cadre_(s*3.42-.42, s*3.42+.42, 1.9, 5.9, -.0, .05)) for s in S2]
    G.objet(N('m_hov')); Pf = 8.0; n = F3(20, 14, 8); Y_ = np.linspace(.02, Pf, F3(9, 7, 3)); C = [(-r, 0, 0)]+[(-r*math.cos(t), hs+r*math.sin(t), hs+r*t) for t in np.linspace(0, pi, n)]+[(r, 0, hs*2+pi*r)]   # la voûte en berceau, ses arcs doubleaux de pierre
    V = [(x, y, z) for x, z, _ in C for y in Y_]; U = [(y/.98, u/.98) for _, _, u in C for y in Y_]; k = len(Y_); G.add(V, [np.array([[i*k+j, (i+1)*k+j, (i+1)*k+j+1, i*k+j+1] for i in range(len(C)-1) for j in range(k-1)])], 'briq', uv=U, L=.9, ang=50)
    for y in (.6, 4.0, 7.3): 
        for i in range(n-1): t0, t1 = pi*i/(n-1), pi*(i+1)/(n-1); q = [(-(r-e)*math.cos(t), yy, hs+(r-e)*math.sin(t)) for e, yy in ((0, y-.22), (.10, y-.20), (.10, y+.20), (0, y+.22)) for t in (t0, t1)]; G.add(q, [np.array([[2*j, 2*j+1, 2*j+3, 2*j+2] for j in range(3)])], 'pb', L=9, ang=30)
        [lz(*sorted((s*r, s*(r-.10))), y-.22, y+.22, 0, hs, 'pb', .02, L=.8) for s in S2]
    [lz(*sorted((s*r, s*(r-.06))), .02, Pf, 0, .75, 'pb2', .015, L=.8) for s in S2]
    G.objet(N('m_hob')); bande(-W/2-.05, W/2+.05, [(.0, 6.62), (.06, 6.66), (.06, 7.14), (.12, 7.20), (.12, 7.28), (.30, 7.36), (.34, 7.46), (.42, 7.54), (.42, 7.66), (.0, 7.70)], 'pb', True); nappe([[(x, y, 7.69) for x in (-W/2, W/2)] for y in (-.42, 1.5)], 'pb2', vers=(0, 0, 1), L=1)   # le bandeau à triglyphes
    LOIN or [lz(x-.055, x+.055, -.24, -.06, 7.20, 7.34, 'pb', .008) for x in np.linspace(-W/2+.12, W/2-.12, 32)]; LOIN or [rosace(x, 6.90, .15, -.062, 'pb3', 8) for x in np.linspace(-W/2+.6, W/2-.6, 8)]
    w, h = 1.26, 2.50; zb = 7.70; c = zb+1.24   # le pavillon de l'horloge
    lz(-w, w, -.34, 1.5, zb, zb+h, 'pb', .02, L=.6); [lz(*sorted((s*(w+.05), s*(w-.20))), -.42, -.30, zb, zb+h, 'pb3', .02, L=.7) for s in S2]; bande(-w-.12, w+.12, [(.34, zb), (.46, zb+.02), (.46, zb+.12), (.38, zb+.18)], 'pb'); bande(-w-.22, w+.22, [(.34, zb+h-.14), (.44, zb+h-.08), (.54, zb+h), (.60, zb+h+.10), (.34, zb+h+.14)], 'pb')
    V = [(-w-.20, zb+h+.12), (w+.20, zb+h+.12), (w-.35, zb+h+.62), (-w+.35, zb+h+.62)]; G.add([(x, -.55, z) for x, z in V]+[(x, 1.5, z) for x, z in V], [np.array([[0, 1, 2, 3]]), np.array([[1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'ardo', L=.8, ang=20); tube([(-w+.35, -.55, zb+h+.63), (w-.35, -.55, zb+h+.63)], .05, 'zinc2', 6, L=9); [volute(s*(w+.24), -.38, zb+.42, .24, s, 'pb', .08, 'xz') for s in S2]; [volute(s*(w+.16), -.38, zb+.86, .13, s, 'pb', .06, 'xz') for s in S2]
    oct_ = lambda R, y: [(R*math.cos(pi/8+i*pi/4), y, c+R*math.sin(pi/8+i*pi/4)) for i in range(8)]   # le cadran octogonal
    def cour_(R0, y0, R1, y1, m): G.add(oct_(R0, y0)+oct_(R1, y1), [np.array([[i, (i+1) % 8, 8+(i+1) % 8, 8+i] for i in range(8)])], m, L=9, ang=12)
    cour_(1.12, -.34, 1.12, -.42, 'roug'); cour_(1.12, -.42, 1.04, -.45, 'roug'); cour_(1.04, -.45, .99, -.42, 'dor'); cour_(.99, -.42, .94, -.415, 'roug'); G.add(oct_(.94, -.415), [np.arange(8)[None]], 'dor', L=9); cour_(.66, -.418, .66, -.436, 'roug'); cour_(.66, -.436, .60, -.436, 'roug'); G.add(oct_(.605, -.434), [np.arange(8)[None]], 'blanc', L=9)
    for i in range(12):
        a = pi/2-i*pi/6; ro = .79; d = ('XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')[i]; W_ = dict(I=.045, V=.10, X=.10); u = -sum(W_[q] for q in d)/2
        for q in d:
            for x0, x1 in dict(I=((.022, .022),), V=((.012, .05), (.088, .05)), X=((.012, .088), (.088, .012)))[q]: tube([((ro+z)*math.cos(a)+x*math.sin(a), -.428, c+(ro+z)*math.sin(a)-x*math.cos(a)) for x, z in ((u+x0, .095), (u+x1, -.095))], .013, 'noir', F3(5, 4, 3), L=9)
            u += W_[q]
    for i in range(16): a = i*pi/8; R1 = .24 if i % 2 == 0 else .15; G.add([(0, -.446, c), (.08*math.cos(a-.2), -.438, c+.08*math.sin(a-.2)), (R1*math.cos(a), -.438, c+R1*math.sin(a)), (.08*math.cos(a+.2), -.438, c+.08*math.sin(a+.2))], [np.array([[0, 1, 2, 3]])], 'dor', L=9)
    for s in S2:   # les deux balcons à gros balustres
        a, b = w+.42, 2.70; lz(*sorted((s*a, s*b)), -.38, -.04, zb, zb+.13, 'pb', .015); lz(*sorted((s*(a-.04), s*(b+.04))), -.40, -.02, zb+.92, zb+1.07, 'pb', .02); lz(*sorted((s*(b-.28), s*b)), -.36, -.06, zb+.13, zb+.92, 'pb', .015); [lathe(s*x, -.21, zb+.13, [(.10, 0), (.10, .06), (.05, .11), (.115, .32), (.12, .42), (.055, .60), (.05, .66), (.09, .72), (.10, .79)] if not LOIN else [(.09, 0), (.11, .38), (.07, .79)], 'pb', F3(11, 8, 5), L=9) for x in np.linspace(a+.13, b-.42, 3)]
def portail():   # les aiguilles de l'horloge ; le portail de fer au bout de la voûte : deux battants à barreaux, le bas de tôle à tables, l'imposte à rayons et son losange
    for nm, l, e in (('m_ohh', .36, .038), ('m_ohm', .54, .026)): G.objet(N(nm)); G.add([(-e, -.060, -.13), (e, -.060, -.13), (e*.5, -.062, l*.72), (e*1.5, -.062, l*.76), (0, -.064, l), (-e*1.5, -.062, l*.76), (-e*.5, -.062, l*.72)], [np.arange(7)[None]], 'noir', L=9); boule(0, -.062, 0, .05, 'dor', (1, .4, 1), 10, 6)
    G.objet(N('m_hog')); R, h = 2.3, 3.3; [lz(x-.05, x+.05, -.05, .05, 0, h, 'fonte', .012) for x in (-R+.05, R-.05)]; [lz(*sorted((s*.004, s*.075)), -.05, .05, 0, h, 'fonte', .012) for s in S2]; [lz(*sorted((s*.004, s*R)), -.035, .035, z-.035, z+.035, 'fonte', .01) for z in (.08, 1.22, 2.30, h-.04) for s in S2]
    for s in S2:
        a, b = sorted((s*.06, s*(R-.10))); lz(a, b, -.012, .012, .10, 1.20, 'vertf', .002)
        for u, v in ((a+.09, (a+b)/2-.05), ((a+b)/2+.05, b-.09)): 
            for f in S2: [lz(p, q, *sorted((f*.012, f*.032)), z0, z1, 'fonte', .004) for p, q, z0, z1 in ((u, v, .22, .26), (u, v, 1.04, 1.08), (u, u+.04, .22, 1.08), (v-.04, v, .22, 1.08))]; boule((u+v)/2, f*.02, .65, .10, 'dor', (1, .25, 1), F3(12, 8, 5), F3(6, 5, 3))
        n = 14
        for i in range(1, n):
            x = a+(b-a)*i/n; tube([(x, 0, 1.2), (x, 0, h-.05)], .016, 'fonte', F3(6, 4, 3), L=9); LOIN or (i % 2 and lathe(x, 0, 2.30, [(.016, -.09), (.034, -.05), (.034, .05), (.016, .09)], 'dor', 6, L=9)); LOIN or [volute(x+f*.055, 0, 1.40, .05, f, 'fonte', .012, 'xz') for f in S2 if i % 2 == 0]
        tube([(s*.10, -.05, 1.52), (s*.10, -.10, 1.54), (s*.10, -.10, 1.72), (s*.10, -.05, 1.74)], .012, 'dor', 6, L=9)
    T_ = np.linspace(0, pi, F3(32, 20, 10)); [tube([(r*math.cos(t), 0, h+r*math.sin(t)) for t in T_], e, 'fonte', F3(6, 5, 4), L=9) for r, e in ((R-.04, .05), (1.55, .022), (.55, .03))]
    [tube([(.55*math.cos(t), 0, h+.55*math.sin(t)), ((R-.05)*math.cos(t), 0, h+(R-.05)*math.sin(t))], .018, 'fonte', F3(6, 4, 3), L=9) for t in np.linspace(0, pi, 17)[1:-1]]; LOIN or [(boule(1.55*math.cos(t), 0, h+1.55*math.sin(t), .04, 'dor', nu=8, nv=5), lisr([(1.62*math.cos(t+d), 0, h+1.62*math.sin(t+d)), (1.95*math.cos(t+d*.4), 0, h+1.95*math.sin(t+d*.4)), (2.18*math.cos(t+d*1.2), 0, h+2.18*math.sin(t+d*1.2))], .012, 'fonte', 5, 4)) for t in np.linspace(0, pi, 17)[1:-1] for d in (.07,)]
    P = [(0, .50), (.40, .92), (0, 1.36), (-.40, .92), (0, .50)]; tube([(x, -.03, h+z) for x, z in P], .028, 'dor', 6, L=9)
def cours(): portail(); moellons(); local_elec(); dechetterie(); technique(); tour(); porche()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(82); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'cours').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'cours'), sols={n: None for n in G.objs}, vu=('m_vdec', 'm_ohh', 'm_ohm', 'm_hog'), r_l=.05, clair=.18)

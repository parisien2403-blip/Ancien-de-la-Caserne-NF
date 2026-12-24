# Sous l'immeuble du fond : la fosse des lavoirs (murs de brique à arcades, portes à hublot, escalier et sa goulotte), l'entrée, la salle de ping-pong, le stand de tir à dix mètres
#   python soussol.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y = -(z du jeu + 80) dans les salles, -(z + 86,28) dans la fosse, z en haut, le sol à 0
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/hauteville.py').read().split('\n# ------------------------------------------------------------------ Saint-Vincent-de-Paul')[0])
_lire('hauteville.py', 'lathe_y0(', '\ndef ')
for n, c, k in (('mvb', '#7d9f80', {}), ('mvh', '#dfe7cf', dict(tex='enduit', ech=3)), ('mvl', '#35543f', {}), ('sbe', '#a7aaa4', dict(tex='enduit', ech=3)), ('sbl', '#6f7f86', dict(tex='enduit', ech=3)), ('joi', '#5c5f5b', {}), ('pfd', '#ece9df', dict(tex='enduit', ech=3)), ('bla', '#f4f3ec', {}), ('blj', '#f2ead0', {}), ('ca1', '#d9cdb0', {}), ('ca2', '#7c3b2c', {}), ('tuv', '#c9c3b0', {}), ('tur', '#a8382c', {}), ('tuc', '#b0703c', {}), ('aci', '#8b9196', {}), ('acn', '#2b2e33', {}), ('noi', '#17181a', {}), ('bo1', '#a8713f', {}), ('bo2', '#7b4c28', {}), ('bo3', '#c4935c', {}), ('feu', '#2f6a48', {}), ('table', '#1f5077', {}), ('roue', '#c3202a', {}), ('lai', '#c9a24a', {}), ('fib', '#c9b68c', {}), ('sab', '#c7b083', {}), ('gom', '#33363a', {}), ('vel', '#3f6b4f', {}), ('vel2', '#2f523c', {}), ('ema', '#1d3f8a', {}), ('briq', '#ffffff', dict(tex='brique', ech=.98)), ('briqc', '#f3d9cf', dict(tex='brique', ech=.98)), ('bet', '#c6c0b4', dict(tex='taille', ech=1.4)), ('pav', '#c9c1b4', dict(tex='pave', ech=2.4)), ('vit', '#24303a', {}), ('rep', '#f3eed8', {})): mat(n, c, **k)
H, E = 3.0, .16
def rot(a): return G.at(0, 0, 0, rz=a)
# ---------- les murs des salles : le soubassement laqué, le filet foncé, l'enduit clair, la plinthe à gorge ; d = 'x' (le mur court en x, à y = c) ou 'y' ; s : le côté où l'on est
def mur_s(d, c, a, b, s, trous=(), haut='mvh'):
    def pose(u0, u1, e0, e1, z0, z1, m, bz=.004, L=.55):
        v0, v1 = sorted((c+s*e0, c+s*e1)); bx(*((u0, u1, v0, v1) if d == 'x' else (v0, v1, u0, u1)), z0, z1, m, bz, L)
    cs = [a]+[q for t in sorted(trous) for q in t]+[b]
    for u0, u1 in zip(cs[::2], cs[1::2]):
        if u1-u0 < .02: continue
        pose(u0, u1, -.03, .012, 0, 1.32, 'mvb'); pose(u0, u1, -.03, .010, 1.36, H, haut); pose(u0, u1, 0, .020, 1.31, 1.37, 'mvl', .004, 2); pose(u0, u1, 0, .030, 0, .13, 'mvl', .012, 2)
    for u0, u1 in trous:
        pose(u0-.02, u1+.02, -.03, .010, 2.3, H, haut)
        for q, w in ((u0, -1), (u1, 1)): pose(*sorted((q, q+w*.10)), -.04, .040, 0, 2.40, 'bo3', .012, 2); pose(*sorted((q+w*.02, q+w*.08)), .04, .052, .05, 2.36, 'bo1', .006, 2)
        pose(u0-.10, u1+.10, -.04, .040, 2.30, 2.40, 'bo3', .012, 2); pose(u0-.13, u1+.13, -.02, .060, 2.40, 2.44, 'bo1', .010, 2)
def tableau_p(d, c, u0, u1):   # l'épaisseur du passage entre deux salles : les joues, le dessus, le seuil
    e = E/2+.01
    for q in (u0, u1): bx(*((q-.012, q+.012, c-e, c+e) if d == 'x' else (c-e, c+e, q-.012, q+.012)), 0, 2.30, 'bo3', .003, 2)
    bx(*((u0, u1, c-e, c+e) if d == 'x' else (c-e, c+e, u0, u1)), 2.285, 2.31, 'bo3', .003, 2); bx(*((u0, u1, c-e, c+e) if d == 'x' else (c-e, c+e, u0, u1)), 0, .016, 'aci', .004, 2)
def plafond(x0, x1, y0, y1, poutres):
    nappe([[(x, y, H-.02) for x in np.linspace(x0, x1, max(2, int((x1-x0)/.6)))] for y in np.linspace(y0, y1, max(2, int((y1-y0)/.6)))], 'pfd', vers=(0, 0, -1), L=.6)
    for x in poutres: bx(x-.11, x+.11, y0, y1, H-.24, H-.01, 'pfd', .012, .6)
def sol(x0, x1, y0, y1, m, pas=2.4):
    nappe([[(x, y, .012) for x in np.linspace(x0, x1, max(2, int((x1-x0)/.5)))] for y in np.linspace(y0, y1, max(2, int((y1-y0)/.5)))], m, vers=(0, 0, 1), L=.6)
    for x in np.arange(x0+pas, x1-.4, pas): bx(x-.004, x+.004, y0, y1, .008, .0135, 'joi', .001, 9)
    for y in np.arange(y0+pas, y1-.4, pas): bx(x0, x1, y-.004, y+.004, .008, .0135, 'joi', .001, 9)
def neon(n, x, y, l=1.32):   # la réglette et ses deux tubes, le réflecteur, les douilles ; elle court en y
    bx(x-.10, x+.10, y-l/2, y+l/2, H-.30, H-.25, 'bla', .010, 9); [tube([(x+s*.045, y-l/2+.05, H-.325), (x+s*.045, y+l/2-.05, H-.325)], .015, 'lampe', F3(10, 7, 5), L=9) for s in S2]; [bx(x-.075, x+.075, *sorted((y+s*l/2-s*.05, y+s*l/2-s*.015)), H-.35, H-.30, 'bla', .004, 9) for s in S2]
    nappe([[(x-.17, y+q*l/2, H-.335), (x-.10, y+q*l/2, H-.262), (x+.10, y+q*l/2, H-.262), (x+.17, y+q*l/2, H-.335)] for q in S2], 'bla', vers=(0, 0, 1), L=9); [tube([(x, y+s*l*.32, H-.25), (x, y+s*l*.32, H)], .006, 'acn', 5, L=9) for s in S2]; LAMPES[n] = LAMPES.get(n, [])+[(x, y, H-.62)]
def tuyau(P, r, m='tuv', col=1.2):   # un tuyau et ses colliers
    lisr_ = tube(P, r, m, F3(12, 8, 5), L=.8); LOIN or [lathe_ax(np.array(P[i])+(np.array(P[i+1])-P[i])*t, np.array(P[i+1])-P[i], r+.012, .03, 'acn') for i in range(len(P)-1) for t in np.linspace(.12, .88, max(1, int(np.linalg.norm(np.array(P[i+1])-P[i])/col)))]
def lathe_ax(p, d, r, l, m): d = np.array(d, float); d /= np.linalg.norm(d); tube([tuple(p-d*l/2), tuple(p+d*l/2)], r, m, F3(12, 8, 5), L=9)
def radiateur(x, y, rz, n=12):   # le radiateur de fonte à colonnes
    with G.at(x, y, 0, rz=rz):
        for i in range(n):
            u = (i-(n-1)/2)*.062
            for v in (.05, .10, .15): tube([(u, -v, .14), (u, -v, .74)], .019, 'tuv', F3(7, 5, 4), L=9)
            bx(u-.027, u+.027, -.18, -.02, .72, .79, 'tuv', .020, 9); bx(u-.027, u+.027, -.18, -.02, .10, .16, 'tuv', .020, 9)
        for s in S2: bx(*sorted((s*(n*.031-.05), s*(n*.031-.02))), -.13, -.07, 0, .12, 'tuv', .008, 9)
        tube([(n*.031, -.10, .13), (n*.031+.12, -.10, .13), (n*.031+.12, -.10, H-.02)], .013, 'tuv', 7, L=.8); tube([(n*.031, -.10, .13), (n*.031+.045, -.10, .13)], .022, 'lai', 8, L=9); lathe(n*.031+.045, -.10, .13, [(.012, 0), (.012, .04), (.026, .045), (.026, .07), (0, .075)], 'acn', 10, L=9)
def extincteur(x, y, rz):
    with G.at(x, y, .95, rz=rz):
        lathe(0, -.11, 0, [(.060, 0), (.078, .012), (.080, .42), (.066, .49), (.030, .525), (.026, .56)], 'roue', F3(18, 11, 7), L=9); bx(-.02, .02, -.135, -.085, .555, .60, 'acn', .006, 9); lz(-.012, .012, -.24, -.10, .60, .612, 'acn', .003); lz(-.012, .012, -.23, -.11, .632, .644, 'acn', .003); tube([(.02, -.11, .57), (.10, -.12, .50), (.105, -.12, .22), (.10, -.12, .12)], .010, 'noi', 6, L=9); lathe(.10, -.12, .04, [(.020, 0), (.010, .09)], 'noi', 8, L=9); lz(-.055, .055, -.192, -.188, .15, .33, 'rep', .002); bx(-.05, .05, -.03, 0, .20, .26, 'acn', .004, 9)
def inter(x, y, rz, z=1.12):
    with G.at(x, y, z, rz=rz): lathe_y0(0, 0, 0, [(.042, 0), (.044, .012), (.036, .024), (0, .026)], 'bla'); tube([(0, -.024, 0), (0, -.045, .012)], .006, 'bla', 6, L=9); tube([(0, -.010, .04), (0, -.010, H-z)], .008, 'bla', 6, L=2)
def plaque_e(t, d, c, u, z, s, l=1.10, h=.24):   # la plaque d'émail bleu : le listel, les lettres en relief, les quatre vis
    with G.at(*((u, c) if d == 'x' else (c, u)), 0, rz=({-1: 0, 1: pi} if d == 'x' else {1: pi/2, -1: -pi/2})[s]): bx(-l/2, l/2, -.026, -.010, z-h/2, z+h/2, 'ema', .006, 9); cadre_e(l/2-.022, h/2-.022, z); lettres(t, 0, -.026, z-.045, .092, .004, 'bla', 'LiberationSans-Bold.ttf', 1.06); [boule(a*(l/2-.012), -.026, z+b*(h/2-.012), .006, 'aci', nu=6, nv=4) for a in S2 for b in S2]
def cadre_e(w, h, z): [lz(-w, w, -.0295, -.024, *sorted((z+s*h, z+s*(h-.008))), 'bla', .001) for s in S2]; [lz(*sorted((s*w, s*(w-.008))), -.0295, -.024, z-h, z+h, 'bla', .001) for s in S2]
def grille_v(d, c, u, z, s):
    with G.at(*((u, c) if d == 'x' else (c, u)), 0, rz=({-1: 0, 1: pi} if d == 'x' else {1: pi/2, -1: -pi/2})[s]): lz(-.20, .20, -.020, 0, z-.13, z+.13, 'aci', .006); LOIN or [bx(-.17, .17, -.030, -.012, z-.10+k*.033, z-.088+k*.033, 'aci', .003, 9) for k in range(7)]
# ---------- l'entrée ----------
def entree():
    n = 'b_ssE'; G.objet(N(n)); x0, x1, y0, y1 = .6+E/2, 5-E/2, -.4+E/2, 3.95-E/2; p = .20
    nx, ny = int((x1-x0)/p)+1, int((y1-y0)/p)+1
    for m in (0, 1):   # les carreaux de ciment, crème et brique, posés en damier dans leur bordure
        V, F = [], []
        for i in range(nx):
            for j in range(ny):
                a, b, c, d = x0+i*p, min(x1, x0+(i+1)*p), y0+j*p, min(y1, y0+(j+1)*p); bo = i in (0, nx-1) or j in (0, ny-1)
                if ((i+j) % 2 if not bo else 1) != m or b-a < .01 or d-c < .01: continue
                k = len(V); V += [(a+.002, c+.002, .012), (b-.002, c+.002, .012), (b-.002, d-.002, .012), (a+.002, d-.002, .012)]; F.append((k, k+1, k+2, k+3))
        G.add(V, [np.array(F)], 'ca2' if m else 'ca1', L=9)
    nappe([[(x, y, .009) for x in (x0, x1)] for y in (y0, y1)], 'joi', vers=(0, 0, 1), L=9); nappe([[(x, y, .012) for x in (1.85, 3.15)] for y in (y1, 4.2)], 'bet', vers=(0, 0, 1), L=9)
    mur_s('x', y1, x0, x1, -1, [(1.85, 3.15)]); mur_s('x', y0, x0, x1, 1); mur_s('y', x0, y0, y1, 1, [(.25, 1.55)]); mur_s('y', x1, y0, y1, -1, [(1.25, 2.55)]); tableau_p('x', 3.95, 1.85, 3.15); plafond(x0, x1, y0, y1, (2.80,)); neon(n, 1.75, 1.8); neon(n, 3.85, 1.8)
    plaque_e('STAND DE TIR', 'y', x0, .90, 2.62, 1); plaque_e('PING-PONG', 'y', x1, 1.90, 2.62, -1); radiateur(3.95, y0+.02, pi, 14); extincteur(1.35, y0, pi); inter(3.38, y1, 0); inter(x0, 1.80, pi/2); inter(x1, 1.02, -pi/2); grille_v('x', y0, 2.6, 2.66, 1)
    tuyau([(x0, y0+.22, 2.62), (x1, y0+.22, 2.62)], .055); tuyau([(x0, y0+.10, 2.72), (x1, y0+.10, 2.72)], .022, 'tuc'); tuyau([(x0+.12, y0+.12, 0), (x0+.12, y0+.12, H)], .045, 'tur')
    for i in range(6): x = 1.72+i*.17; lathe_y0(x, y0+.02, 1.72, [(.016, 0), (.012, .05), (.022, .075), (0, .085)], 'lai') if 0 else None
    with G.at(2.45, y0, 1.62, rz=pi): bx(-.50, .50, -.03, 0, -.06, .06, 'bo1', .010, 9); [(tube([(x, -.03, .01), (x, -.10, .0), (x, -.115, .045)], .008, 'lai', 6, L=9), boule(x, -.115, .05, .013, 'lai', nu=7, nv=5)) for x in np.linspace(-.42, .42, 6)]   # la patère
# ---------- la salle de ping-pong ----------
def pingpong():
    n = 'b_ssP'; G.objet(N(n)); x0, x1, y0, y1 = 5+E/2, 11.2-E/2, -3.5+E/2, 3.95-E/2; cx, cy = 8.1, .2
    sol(x0, x1, y0, y1, 'sbl', 3.0); mur_s('x', y1, x0, x1, -1); mur_s('x', y0, x0, x1, 1); mur_s('y', x0, y0, y1, 1, [(1.25, 2.55)]); mur_s('y', x1, y0, y1, -1); tableau_p('y', 5, 1.25, 2.55); plafond(x0, x1, y0, y1, (8.1,))
    for x in (6.6, 9.6):
        for y in (-1.9, 0.2, 2.3): neon(n, x, y)
    for s in S2: lz(cx-1.75, cx+1.75, *sorted((cy+s*3.0, cy+s*2.95)), .0135, .0155, 'bla', .001); lz(*sorted((cx+s*1.75, cx+s*1.70)), cy-3.0, cy+3.0, .0135, .0155, 'bla', .001)   # l'aire de jeu, tracée au sol
    radiateur(x1-.02, 2.35, -pi/2, 14); radiateur(x1-.02, -2.5, -pi/2, 14); extincteur(5.6, y1, 0); inter(x0, 2.82, pi/2); grille_v('x', y1, 8.1, 2.66, -1); grille_v('y', x1, .2, 2.66, -1)
    tuyau([(x1-.16, y0, 2.64), (x1-.16, y1, 2.64)], .055); tuyau([(x1-.05, y0, 2.76), (x1-.05, y1, 2.76)], .022, 'tuc'); tuyau([(x0+.12, y0+.12, 0), (x0+.12, y0+.12, H)], .045, 'tur')
    # le banc de bois contre le mur du fond de la fosse, la marque aux feuillets, le casier de balles
    with G.at(8.6, y1-.02, 0): [bx(-1.0, 1.0, -.30+k*.095, -.30+k*.095+.085, .42, .455, ('bo1', 'bo3', 'bo1')[k], .008, 9) for k in range(3)]; [(lz(*sorted((s*.86, s*.80)), -.28, -.03, 0, .42, 'acn', .008), lz(*sorted((s*.86, s*.80)), -.30, -.01, 0, .03, 'acn', .008)) for s in S2]; lz(-.80, .80, -.17, -.14, .16, .20, 'bo2', .006)
    # la table : plateau à chant d'aluminium, lignes blanches, filet à mailles et ses potences, piètement à roulettes
    TL, TW, TH = 2.74, 1.525, .76
    with G.at(cx, cy, 0):
        for s in S2:
            a, b = sorted((s*.004, s*TL/2)); bx(-TW/2, TW/2, a, b, TH-.022, TH, 'table', .003, .5); [bx(*q, TH-.045, TH-.002, 'aci', .003, 9) for q in ((-TW/2-.004, -TW/2+.012, a, b), (TW/2-.012, TW/2+.004, a, b), (-TW/2, TW/2, *sorted((s*TL/2-s*.012, s*TL/2+s*.004))))]
            [bx(*q, TH-.001, TH+.0015, 'bla', .0004, 9) for q in ((-TW/2+.004, -TW/2+.024, a, b), (TW/2-.024, TW/2-.004, a, b), (-TW/2, TW/2, *sorted((s*(TL/2-.024), s*(TL/2-.004)))), (-.0015, .0015, a, b))]
            for x in (-.56, .56):
                for y in (s*.38, s*1.12): tube([(x, y, .085), (x, y, TH-.05)], .020, 'acn', F3(9, 6, 4), L=9); lathe_ax((x, y, .042), (1, 0, 0), .042, .028, 'gom'); bx(x-.020, x+.020, y-.012, y+.012, .04, .095, 'acn', .003, 9)
                tube([(x, s*.38, .30), (x, s*1.12, .30)], .014, 'acn', 6, L=9); tube([(x, s*.38, .62), (x, s*.75, .32)], .010, 'aci', 5, L=9)
            for y in (s*.38, s*1.12): tube([(-.56, y, TH-.07), (.56, y, TH-.07)], .016, 'acn', 6, L=9)
        w = TW/2+.1525; [tube([(s*w, 0, TH-.07), (s*w, 0, TH+.155)], .009, 'acn', 7, L=9) for s in S2]; [bx(*sorted((s*(TW/2-.03), s*w)), -.016, .016, TH-.075, TH-.055, 'acn', .004, 9) for s in S2]
        lz(-w, w, -.006, .006, TH+.140, TH+.1535, 'bla', .002); lz(-w, w, -.002, .002, TH+.010, TH+.014, 'noi', .0005)
        nx, nz = F3(96, 40, 14), F3(8, 5, 3); [bx(x-.0008, x+.0008, -.0008, .0008, TH+.012, TH+.142, 'noi', .0001, 9) for x in np.linspace(-w, w, nx)]; [bx(-w, w, -.0008, .0008, z-.0008, z+.0008, 'noi', .0001, 9) for z in np.linspace(TH+.022, TH+.135, nz)]
        for x, y, a, m in ((-.35, .55, .6, 'roue'), (.4, -.9, 2.4, 'noi')):   # les deux raquettes, posées à plat
            with G.at(x, y, TH+.0025, rz=a): [nappe_d(.078, .086, z0, z1, q) for z0, z1, q in ((0, .003, 'noi'), (.003, .009, 'bo3'), (.009, .012, m))]; bx(.066, .176, -.014, .014, -.001, .020, 'bo1', .007, 9); bx(.060, .085, -.030, .030, .0025, .0095, 'bo3', .003, 9)
        boule(.15, .2, TH+.0215, .019, 'bla', nu=F3(14, 9, 6), nv=F3(9, 6, 4))
def nappe_d(rx, ry, z0, z1, m): k = F3(28, 16, 9); A = np.arange(k)*2*pi/k; V = [(rx*math.cos(a), ry*math.sin(a), z) for z in (z0, z1) for a in A]; G.add(V, [np.array([list(range(k, 2*k))]), np.array([[i, (i+1) % k, k+(i+1) % k, k+i] for i in range(k)])], m, L=9, ang=40)
# ---------- le stand de tir ----------
PO = [2.2, .1, -2.0]; XT = -1.45
def carabine(k):   # la carabine à air comprimé, le canon vers -x
    A = F3(12, 8, 5)
    def fus(P, m, L=9): nappe([[(x, y+ry*math.cos(a), z+rz*math.sin(a)) for x, y, z, ry, rz in P] for a in np.linspace(0, 2*pi, A+1)], m, L=L)
    fus([(.46, 0, -.012, .001, .001), (.459, 0, -.012, .018, .058), (.44, 0, -.010, .021, .062), (.30, 0, .004, .021, .048), (.17, 0, .012, .019, .030), (.10, 0, .006, .017, .030), (.04, 0, .010, .021, .030), (-.05, 0, .012, .022, .026), (-.24, 0, .012, .020, .022), (-.36, 0, .014, .016, .017), (-.375, 0, .014, .001, .001)], 'bo2')
    fus([(.10, 0, .000, .015, .020), (.125, 0, -.040, .015, .022), (.140, 0, -.070, .016, .020), (.142, 0, -.080, .001, .001)], 'bo2'); bx(.455, .468, -.017, .017, -.068, .044, 'gom', .005, 9)
    fus([(.06, 0, .038, .001, .001), (.059, 0, .038, .015, .015), (-.20, 0, .038, .015, .015), (-.205, 0, .038, .009, .009), (-.74, 0, .038, .0085, .0085), (-.742, 0, .038, .004, .004)], 'acn'); fus([(-.70, 0, .038, .0125, .0125), (-.735, 0, .038, .0125, .0125)], 'acn'); lz(-.722, -.712, -.002, .002, .046, .066, 'acn', .001)
    lisr([(.075, 0, -.018), (.062, 0, -.046), (.020, 0, -.050), (-.005, 0, -.018)], .003, 'acn', 6, 4); lisr([(.040, 0, -.016), (.034, 0, -.030), (.040, 0, -.042)], .0025, 'aci', 5, 4); tube([(.02, .014, .042), (.02, .046, .036)], .004, 'aci', 6, L=9); boule(.02, .050, .035, .008, 'aci', nu=8, nv=5)
    fus([(.075, 0, .086, .001, .001), (.074, 0, .086, .017, .017), (.02, 0, .086, .016, .016), (.005, 0, .086, .0115, .0115), (-.12, 0, .086, .0115, .0115), (-.14, 0, .086, .017, .017), (-.185, 0, .086, .018, .018), (-.186, 0, .086, .001, .001)], 'noi'); [bx(x-.010, x+.010, -.013, .013, .050, .092, 'acn', .004, 9) for x in (-.02, -.095)]; lathe(-.058, 0, .097, [(.009, 0), (.009, .010), (0, .011)], 'acn', 9, L=9)
def stand():
    n = 'b_ssT'; G.objet(N(n)); x0, x1, y0, y1 = -14.2+E/2, .6-E/2, -3.8+E/2, 3.95-E/2; ya, yb = y0+.02, y1-.02
    sol(x0, x1, y0, y1, 'sbe', 2.4); mur_s('x', y1, x0, x1, -1); mur_s('x', y0, x0, x1, 1); mur_s('y', x1, y0, y1, -1, [(.25, 1.55)]); mur_s('y', x0, y0, y1, 1); tableau_p('y', .6, .25, 1.55); plafond(x0, x1, y0, y1, (-3.4, -6.7, -10.2))
    for x in (-12.3, -9.25, -5.8, -1.0):
        for y in (-1.85, 2.0): neon(n, x, y)
    # le long des couloirs : les panneaux de fibre qui étouffent le bruit, leurs tasseaux ; les distances peintes
    for y, s in ((y1, -1), (y0, 1)):
        for k in range(8):
            a = -13.3+k*1.40
            with G.at(a+.66, y, 0, rz=0 if s < 0 else pi):
                bx(-.64, .64, -.05, 0, 1.46, 2.60, 'fib', .010, .7); [lz(*sorted((q*.655, q*.625)), -.065, 0, 1.43, 2.63, 'bo1', .005) for q in S2]; [lz(-.655, .655, -.065, 0, z, z+.03, 'bo1', .005) for z in (1.43, 2.60)]
                if not (LOIN or MOB): V = [(x+dx, -.0508, z+dz) for x in np.linspace(-.57, .57, 13) for z in np.linspace(1.54, 2.52, 11) for dx, dz in ((-.009, 0), (0, -.009), (.009, 0), (0, .009))]; G.add(V, [np.arange(len(V)).reshape(-1, 4)], 'noi', L=9)
        for d, x in (('5 M', XT-5), ('10 M', XT-10)):
            with G.at(x, y, 0, rz=0 if s < 0 else pi): lettres(d, 0, -.013, .72, .24, .004, 'rep', 'LiberationSans-Bold.ttf', 1.05); lz(-.30, .30, -.016, -.010, .62, .645, 'rep', .001)
    for y in (PO[0]-1.05, PO[1]-1.05): lz(x0+1.1, XT-.35, y-.025, y+.025, .0135, .0155, 'blj', .001)
    for d in (5, 10): lz(XT-d-.02, XT-d+.02, ya, yb, .0135, .0155, 'roue', .001)
    # la tablette : le plateau en lames, son chant, le tablier à panneaux, les tapis verts
    w = .098
    for k in range(6): bx(XT-.30+k*w, XT-.30+(k+1)*w-.003, ya, yb, 1.045, 1.08, ('bo1', 'bo3', 'bo1', 'bo1', 'bo3', 'bo1')[k], .004, .8)
    lz(XT+.29, XT+.315, ya, yb, 1.02, 1.085, 'bo2', .010, .8); lz(XT-.325, XT-.30, ya, yb, 1.02, 1.10, 'bo2', .010, .8); lz(XT+.20, XT+.235, ya, yb, 0, 1.045, 'bo2', .004, .8); lz(XT+.235, XT+.26, ya, yb, 0, .14, 'acn', .006, .8)
    for k in range(6):
        c = ya+(yb-ya)*(k+.5)/6; [lz(XT+.235, XT+.250, c-.54, c+.54, z, z+.05, 'bo1', .006) for z in (.20, .92)]; [lz(XT+.235, XT+.250, *sorted((c+s*.54, c+s*.49)), .20, .97, 'bo1', .006) for s in S2]; lz(XT+.235, XT+.243, c-.44, c+.44, .30, .88, 'bo3', .006)
    for k, y in enumerate(PO):
        bx(XT-.24, XT+.24, y-.55, y+.55, 1.08, 1.088, 'feu', .004, 9)
        with G.at(XT+.02, y+(-.04, 0, .04)[k], 1.158, rz=.05*(1-k)): carabine(k)
        for u, h in ((-.24, .062), (.16, .050)):   # les deux berceaux de bois qui portent l'arme
            bx(XT+u-.018, XT+u+.018, y-.05, y+.05, 1.088, 1.088+h-.012, 'bo1', .005, 9); [lz(XT+u-.018, XT+u+.018, *sorted((y+s*.030, y+s*.046)), 1.10, 1.088+h+.018, 'bo1', .004) for s in S2]
        lathe(XT+.12, y-.34, 1.088, [(.036, 0), (.038, .004), (.038, .020), (.030, .024), (0, .024)], 'lai', F3(20, 12, 7), L=9)   # la boîte de plombs ouverte, et son couvercle
        lathe(XT+.02, y-.40, 1.088, [(.039, 0), (.039, .007), (.030, .010), (0, .010)], 'lai', F3(20, 12, 7), L=9); LOIN or [boule(XT+.12+.026*math.cos(q*2.4)*(q/9)**.5, y-.34+.026*math.sin(q*2.4)*(q/9)**.5, 1.113, .0035, 'aci', nu=5, nv=3) for q in range(10)]
        with G.at(XT+.262, y, .60, rz=pi/2): nappe_y(0, 0, .105, .012, 'bla'); lettres(str(k+1), 0, -.013, -.062, .125, .003, 'ema', 'LiberationSans-Bold.ttf')   # le numéro du poste
        # le rappel de la cible : le rail au plafond, les deux câbles, la poulie et sa manivelle au poste
        for s in S2: tube([(XT-.10, y+s*.10, 2.42), (x0+.62, y+s*.10, 2.42)], .0035, 'aci', 4, L=3)
        for x in (XT-.10, x0+.62): lathe_ax((x, y, 2.42), (0, 0, 1), .10, .022, 'acn'); lathe_ax((x, y, 2.42), (0, 0, 1), .108, .005, 'aci'); tube([(x, y, 2.42), (x, y, H-.02)], .012, 'acn', 6, L=9); lz(x-.06, x+.06, y-.06, y+.06, H-.05, H-.02, 'acn', .006)
        xc = x0+.62; bx(xc-.05, xc+.05, y-.40, y+.40, 2.30, 2.335, 'aci', .006, 9); [tube([(xc, y+s*.10, 2.42), (xc, y+s*.10, 2.33)], .006, 'acn', 5, L=9) for s in S2]; [tube([(xc, y+s*.34, 2.31), (xc, y+s*.34, 2.02)], .007, 'aci', 6, L=9) for s in S2]
        bx(xc-.022, xc-.004, y-.41, y+.41, .95, 2.05, 'bo3', .006, 9); [lz(xc-.030, xc+.006, *sorted((y+s*.42, y+s*.375)), .93, 2.07, 'bo2', .005) for s in S2]; [lz(xc-.030, xc+.006, y-.42, y+.42, z, z+.045, 'bo2', .005) for z in (.93, 2.025)]; [bx(xc-.002, xc+.016, y+s*.22-.022, y+s*.22+.022, 2.005, 2.05, 'aci', .004, 9) for s in S2]
    for y in ((PO[0]+PO[1])/2, (PO[1]+PO[2])/2):   # les cloisons entre les postes : le cadre, la vitre armée en haut, le crochet et le casque
        for x in (XT-.34, XT+.56): lz(x-.022, x+.022, y-.028, y+.028, 1.08, 2.16, 'bo2', .006)
        for z in (1.08, 1.60, 2.12): lz(XT-.34, XT+.56, y-.024, y+.024, z, z+.045, 'bo2', .006)
        lz(XT-.32, XT+.54, y-.010, y+.010, 1.12, 1.61, 'mvb', .003); lz(XT-.32, XT+.54, y-.004, y+.004, 1.64, 2.125, 'miroir', .001); LOIN or ([tube([(XT-.32+u*.86, y, 1.645), (XT-.32+u*.86, y, 2.12)], .0012, 'aci', 3, L=9) for u in np.linspace(.05, .95, 18)], [tube([(XT-.32, y, z), (XT+.54, y, z)], .0012, 'aci', 3, L=9) for z in np.linspace(1.68, 2.09, 9)])
        tube([(XT+.58, y, 1.50), (XT+.63, y, 1.49), (XT+.64, y, 1.515)], .005, 'lai', 6, L=9); tube([(XT+.625, y+.078*math.cos(a), 1.42+.085*math.sin(a)) for a in np.linspace(-.2, pi+.2, F3(16, 10, 6))], .007, 'acn', 6, L=9); [lathe_ax((XT+.625, y+s*.076, 1.385), (0, 1, 0), .036, .034, 'roue') for s in S2]; [lathe_ax((XT+.625, y+s*.057, 1.385), (0, 1, 0), .034, .012, 'gom') for s in S2]
    # au plafond, les chicanes qui arrêtent les balles perdues ; au fond, les tôles inclinées, le bac de sable, les traverses de bois
    for x in (-4.9, -8.3): bx(x-.05, x+.05, ya, yb, H-.52, H-.02, 'bo2', .006, .8); [lz(x+.05, x+.058, y-.02, y+.02, H-.50, H-.04, 'aci', .002) for y in np.linspace(ya+.3, yb-.3, 9)]
    P_ = [(x0+.05, 2.86), (x0+.05, 2.55), (x0+.42, .52), (x0+.42, .34)]; nappe([[(x, y, z) for y in np.linspace(ya, yb, 14)] for x, z in P_], 'acn', vers=(1, 0, .2), L=.8)
    for k in range(5): y = ya+(yb-ya)*k/4; [tube([(a[0]+.012, y+q, a[1]), (b[0]+.012, y+q, b[1])], .014, 'aci', 5, L=9) for a, b in zip(P_[1:2], P_[2:3]) for q in (0,)]; LOIN or [boule(x0+.05+.37*t+.014, y+.07, 2.55-2.03*t, .012, 'aci', nu=6, nv=4) for t in np.linspace(.04, .96, 9)]
    for k in range(3): bx(x0+.86, x0+.98, ya, yb, k*.115, k*.115+.108, ('bo2', 'bo1', 'bo2')[k], .010, .8)
    R = np.random.default_rng(4); xs, ys = np.linspace(x0+.36, x0+.87, 6), np.linspace(ya, yb, F3(60, 34, 12)); nappe([[(x, y, .22+.05*math.sin(y*3.1+x*4)+.02*R.normal()+.08*(1-i/5)) for y in ys] for i, x in enumerate(xs)], 'sab', vers=(0, 0, 1), L=9)
    radiateur(x1-.02, -2.4, -pi/2, 14); extincteur(x1, 2.0, -pi/2); inter(x1, 1.82, -pi/2); tuyau([(x0+.5, y0+.09, 2.80), (x1, y0+.09, 2.80)], .040); tuyau([(x0+.5, y1-.09, 2.80), (x1, y1-.09, 2.80)], .022, 'tuc'); grille_v('x', y1, -.6, 2.62, -1)
def nappe_y(x, z, r, e, m): lathe_y0(x, 0, z, [(r, 0), (r, e), (0, e)], m)
# ---------- la fosse ----------
def arc_b(cx, w, hs, prof=.10):   # l'arcade aveugle : l'archivolte de brique claire et sa clé de pierre
    n = F3(17, 11, 7); A = np.linspace(0, pi, n+1); f = w/2
    for a, b in zip(A[:-1], A[1:]): V = [(cx+r*math.cos(t), y, hs+(r*math.sin(t))*.45) for r in (f, f+.24) for t in (a+.006, b-.006) for y in (-prof-.02, .0)]; G.add(V, [np.array([[4, 6, 2, 0], [3, 7, 5, 1], [2, 3, 1, 0], [5, 7, 6, 4], [1, 5, 4, 0], [6, 7, 3, 2]])], 'briqc', L=9, ang=30)
    k = hs+(f+.12)*.45; bx(cx-.10, cx+.10, -prof-.06, 0, k-.17, k+.18, 'ps', .015, 9)
def fosse_mur(HT, C, portes):   # tout un côté, vu de -y : les centres des arcades ; portes : {centre: genre}
    X = 14.8; w, hs, D = 2.55, 2.60, .10
    nappe([[(x, .0, z) for x in np.linspace(-X, X, 60)] for z in np.linspace(0, HT, 9)], 'briq', vers=(0, -1, 0), L=.8) if 0 not in [1 for c in portes if portes[c] == 'entree'] and not any(v == 'entree' for v in portes.values()) else [nappe([[(x, .0, z) for x in np.linspace(a, b, max(2, int((b-a)/.6)))] for z in np.linspace(z0, HT, 9)], 'briq', vers=(0, -1, 0), L=.8) for a, b, z0 in [(-X, q-.65, 0) for q in portes if portes[q] == 'entree']+[(q-.65, q+.65, 2.35) for q in portes if portes[q] == 'entree']+[(q+.65, X, 0) for q in portes if portes[q] == 'entree']]
    P = sorted(C); bords = [-X]+[(a+b)/2 for a, b in zip(P[:-1], P[1:])]+[X]
    for i, x in enumerate(bords): l = .42; a, b = max(-X, x-l), min(X, x+l); bx(a, b, -D, 0, .42, HT-.24, 'briq', .010, .6); bx(a-.03, b+.03, -D-.04, 0, 2.56, 2.70, 'ps', .015, 9)
    for c, (a, b) in zip(P, zip(bords[:-1], bords[1:])):
        W = b-a-.84; hw = W/2; m = (a+b)/2; N_ = F3(18, 10, 6); T = np.linspace(-1, 1, N_+1); yq = lambda t: 2.70+hw*.45*math.sqrt(max(0, 1-t*t))
        nappe([[(m+t*hw, -D, yq(t)+(HT-.24-yq(t))*v) for t in T] for v in np.linspace(0, 1, 4)], 'briq', vers=(0, -1, 0), L=.8); nappe([[(m+t*hw, y, yq(t)) for t in T] for y in (-D, 0)], 'briqc', vers=(0, 0, -1), L=.8); arc_b(m, W, 2.70, D)
    E_ = [(q-.72, q+.72) for q in portes]; cs = [-X]+[v for t in sorted(E_) for v in t]+[X]
    for a, b in zip(cs[::2], cs[1::2]): bx(a, b, -D-.05, 0, 0, .42, 'pec', .02, .9); bx(a, b, -D-.07, 0, .42, .47, 'ps', .015, .9)
    bx(-X, X, -D-.10, .02, HT-.24, HT-.16, 'ps', .015, .9); bx(-X, X, -D-.06, .02, HT-.16, HT, 'pec', .015, .9); LOIN or [bx(x-.04, x+.04, -D-.085, -D, HT-.31, HT-.24, 'ps', .008, 9) for x in np.arange(-X+.2, X, .24)]
    for c, g in portes.items():
        with G.at(c, 0, 0):
            for s in S2: bx(*sorted((s*.65, s*.80)), -.17, .06, 0, 2.35, 'pec', .015, .9); bx(*sorted((s*.63, s*.83)), -.19, 0, 0, .30, 'ps', .015, 9)
            bx(-.86, .86, -.19, .06, 2.35, 2.55, 'pec', .02, .9); bx(-.90, .90, -.23, 0, 2.55, 2.61, 'ps', .015, 9)
            if g == 'lavoir': porte_lavoir()
            if g == 'dojo': porte_dojo()
            if g == 'entree': plaque_f('SOUS-SOL')
            bx(-.65, .65, -.24, 0, 0, .035, 'bet', .010, 9)
def plaque_f(t, l=1.0, h=.22, z=2.76): lz(-l/2, l/2, -.030, .0, z-h/2, z+h/2, 'ema', .006); cadre_f(l/2-.022, h/2-.022, z); lettres(t, 0, -.030, z-.042, .086, .004, 'bla', 'LiberationSans-Bold.ttf', 1.06)
def cadre_f(w, h, z): [lz(-w, w, -.0335, -.028, *sorted((z+s*h, z+s*(h-.008))), 'bla', .001) for s in S2]; [lz(*sorted((s*w, s*(w-.008))), -.0335, -.028, z-h, z+h, 'bla', .001) for s in S2]
def porte_lavoir():   # la porte de tôle verte : ses rivets, le hublot à boulons, la grille d'aération, la poignée, les paumelles
    bx(-.62, .62, -.07, -.02, .04, 2.33, 'vel', .008, .7); [lz(-.60, .60, -.085, -.07, z, z+.07, 'vel2', .004) for z in (.06, 1.02, 2.24)]; [lz(*sorted((s*.60, s*.54)), -.085, -.07, .06, 2.31, 'vel2', .004) for s in S2]; lathe_y0(0, -.07, 1.62, [(.235, 0), (.235, .030), (.215, .042), (.180, .042), (.172, .020), (.172, 0)], 'aci'); lathe_y0(0, -.068, 1.62, [(.172, 0), (.172, .006), (0, .014)], 'vit')
    LOIN or [boule(.205*math.cos(a), -.112, 1.62+.205*math.sin(a), .012, 'aci', nu=6, nv=4) for a in np.arange(8)*pi/4]; LOIN or [boule(s*.57, -.086, z, .010, 'vel', nu=6, nv=4) for s in S2 for z in np.linspace(.12, 2.26, 14)]
    lz(-.24, .24, -.082, -.07, .28, .72, 'vel2', .004); [bx(-.21, .21, -.100, -.078, .32+k*.062, .345+k*.062, 'vel', .006, 9) for k in range(6)]; lz(.40, .48, -.090, -.07, 1.02, 1.24, 'aci', .005); tube([(.44, -.085, 1.17), (.44, -.135, 1.17), (.34, -.135, 1.17)], .010, 'aci', 7, L=9); lathe_y0(.44, -.09, 1.07, [(.010, 0), (.010, .003), (0, .003)], 'noi'); [tube([(-.60, -.09, z), (-.60, -.09, z+.14)], .016, 'aci', 8, L=9) for z in (.25, 1.15, 1.95)]; plaque_f('LAVOIR')
def porte_dojo():   # la porte de bois de la salle du tatami, à deux panneaux, en haut de ses deux marches
    for k in range(2): bx(-.80, .80, -.62+k*.30, -.02, k*.17, (k+1)*.17, 'bet', .015, .7)
    bx(-.63, .63, -.06, -.01, .34, 2.34, 'bo2', .006, .7); [lz(*sorted((s*.62, s*.50)), -.08, -.05, .36, 2.33, 'bo1', .006) for s in S2]; [lz(-.62, .62, -.08, -.05, z, z+h, 'bo1', .006) for z, h in ((.36, .20), (1.24, .16), (2.19, .14))]
    for a, b in ((.56, 1.24), (1.40, 2.19)): [cadre_d(.50-k*.03, a+k*.03, b-k*.03, .075-k*.008) for k in (0, 1)]; bx(-.38, .38, -.074, -.05, a+.12, b-.12, 'bo1', .018, 9)
    lz(-.60, -.53, -.092, -.08, 1.10, 1.34, 'lai', .004); tube([(-.565, -.085, 1.25), (-.565, -.135, 1.25), (-.46, -.135, 1.25)], .010, 'lai', 7, L=9); plaque_f('DOJO  —  TATAMI', 1.2, .24, 2.78)
def cadre_d(w, a, b, y): [lz(-w, w, -y, -.05, *sorted((z, z+s*.03)), 'bo2', .005) for z, s in ((a, 1), (b, -1))]; [lz(*sorted((s*w, s*(w-.03))), -y, -.05, a, b, 'bo2', .005) for s in S2]
def garde(P, HR=1.0, pas=.125):   # un garde-corps de fer : main courante, lisse basse, barreaux, poteaux à boule ; P : les pieds successifs
    for a, b in zip(P[:-1], P[1:]):
        a, b = np.array(a, float), np.array(b, float); l = np.linalg.norm((b-a)[:2]); up = np.array([0, 0, 1.]); tube([tuple(a+up*HR), tuple(b+up*HR)], .024, 'fonte', F3(10, 7, 4), L=9); tube([tuple(a+up*(HR-.12)), tuple(b+up*(HR-.12))], .010, 'fonte', 5, L=9); tube([tuple(a+up*.11), tuple(b+up*.11)], .012, 'fonte', 5, L=9); n = max(1, int(l/(pas if not LOIN else pas*2)))
        for k in range(1, n): p = a+(b-a)*k/n; tube([tuple(p+up*.11), tuple(p+up*(HR-.12))], .008, 'fonte', F3(6, 4, 3), L=9); LOIN or MOB or (k % 4 == 2 and boule(*(p+up*(HR*.55)), .018, 'fonte', nu=7, nv=5))
        for q in np.linspace(0, 1, max(2, int(l/2)+1)): p = a+(b-a)*q; tube([tuple(p), tuple(p+up*(HR+.02))], .020, 'fonte', F3(8, 6, 4), L=9); lathe(*p, [(.045, 0), (.045, .012), (.024, .03)], 'fonte', F3(9, 6, 4), L=9)
    for p in P: boule(p[0], p[1], p[2]+HR+.045, .036, 'fonte', nu=F3(11, 8, 5), nv=F3(7, 5, 4))
def fosse():
    HF, D, X = 4.9, 2.28, 14.8
    G.objet(N('m_fom'))
    with G.at(0, -D+.12, 0, rz=pi): C = [-2.5+3.7*k for k in range(-3, 5)]; fosse_mur(HF-.03, C, {-2.5: 'entree', 1.2: 'lavoir', 4.9: 'lavoir', 8.6: 'lavoir'})
    G.objet(N('m_fot'))
    with G.at(0, D-.02, 0): fosse_mur(4.22, [-10.7+3.55*k for k in range(-1, 8) if -14.8 < -10.7+3.55*k-1 and -10.7+3.55*k+1 < 14.8], {-10.7: 'dojo'})
    G.objet(N('m_fob'))
    for s in S2:   # les deux bouts
        with G.at(s*(X+.02), 0, 0, rz=-s*pi/2 if s > 0 else pi/2): nappe([[(x, 0, z) for x in np.linspace(-D, D, 9)] for z in np.linspace(0, HF-.02, 9)], 'briq', vers=(0, -1, 0), L=.8); bx(-D, D, -.08, 0, 0, .42, 'pec', .02, .9); bx(-D, D, -.12, .02, HF-.20, HF-.02, 'ps', .015, .9); [lz(*sorted((q*D, q*(D-.36))), -.07, 0, .42, HF-.20, 'briq', .01, .7) for q in S2]
    for s in S2: bx(*sorted((s*12.3, s*X)), D-.02, D+.08, 4.22, HF-.02, 'briq', .01, .7)
    # au milieu du pavé, la rigole de pierre et ses grilles de fonte ; au pied des murs, la descente d'eau
    for x in np.arange(-14.2, 6.4, 1.2): bx(x-.597, x+.597, .30, .62, .004, .030, 'pec', .012, 9)
    for x in (-11.0, -3.2, 4.4): bx(x-.26, x+.26, .20, .72, .02, .038, 'fonte', .006, 9); LOIN or [bx(x-.20, x+.20, .26+k*.055, .285+k*.055, .037, .041, 'noi', .001, 9) for k in range(8)]
    for x, y, q in ((-13.55, D-.18, 4.1), (6.1, D-.18, 4.1), (-6.45, -D+.30, 4.8)): tube([(x, y, .30), (x, y, q)], .048, 'aci', F3(12, 8, 5), L=1); [lathe(x, y, z, [(.05, 0), (.062, .006), (.062, .05), (.05, .056)], 'aci', F3(12, 8, 5), L=9) for z in (.9, 2.2, 3.5)]; tube([(x, y, .32), (x, y-.03 if y > 0 else y+.03, .14), (x, y-.14 if y > 0 else y+.14, .07)], .050, 'fonte', F3(12, 8, 5), L=9)
    # l'escalier étroit : vingt-huit marches au nez arrondi, les limons, la goulotte des vélos ; les garde-corps
    G.objet(N('m_foe')); NS, hs, ps, SW = 28, HF/28, 7.84/28, 1.8
    for k in range(NS): xa = X-k*ps; zt = HF-(k+1)*hs; bx(xa-ps-.03, xa, -SW/2+.02, SW/2-.02, max(0, zt-.17), zt, 'bet', .012, .7); bx(xa-ps-.036, xa-ps+.03, -SW/2+.02, SW/2-.02, zt-.002, zt+.004, 'acn', .002, 9)
    for s in S2: y = s*(SW/2+.05); V = [(X, 0, HF), (X-7.84-.10, 0, .10), (X-7.84-.10, 0, 0), (X-7.84+.42, 0, 0), (X, 0, HF-.42)]; G.add([(a, y+q*.07, c) for q in (-1, 1) for a, _, c in V], [np.array([[0, 1, 2, 3, 4]]), np.array([[9, 8, 7, 6, 5]]), np.array([[i, (i+1) % 5, 5+(i+1) % 5, 5+i] for i in range(5)])], 'pec', L=.8, ang=30)
    u = (HF/7.84); [tube([(X-.02, -SW/2+.16+e, HF+.05), (X-7.84, -SW/2+.16+e, .06)], .012, 'aci', 5, L=9) for e in (0, .16)]; G.add([(X-.02, -SW/2+.16, HF+.035), (X-7.84, -SW/2+.16, .045), (X-7.84, -SW/2+.32, .045), (X-.02, -SW/2+.32, HF+.035)], [np.array([[0, 1, 2, 3]])], 'aci', L=9)
    for s in S2: y = s*(SW/2+.05); garde([(X-.04, s*(D-.04), HF), (X-.04, y, HF), (X-7.84, y, .08)])
    garde([(-X+.04, -D, HF), (-X+.04, D, HF)]); [garde([(s*12.36, D+.03, HF), (s*(X-.02), D+.03, HF)]) for s in S2]
def soussol(): entree(); pingpong(); stand(); fosse()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; soussol()
tout(False)
if __name__ == '__main__': finition('soussol', sols={n: None for n in G.objs}, r_l=.05, clair=.18)

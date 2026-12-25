# La place des Vosges vers 1900 (d'après la vraie place, 1612) : les pavillons de brique et de pierre, les arcades voûtées et leurs boutiques, les toits d'ardoise à lucarnes, le pavillon du Roi, le square
#   python vosges.py <dossier> [échantillons] [leger|compte]     Repère d'un morceau : x à droite, la façade à y = 0 face à -y, le sol à 0 ; une travée = 4 m ; la galerie de y = .6 à y = 4
import os; __file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jouffroy.py'); exec(compile(open(__file__).read(), __file__, 'exec'))
_lire('haussmann.py', 'fer(', 'def gardecorps'); _lire('haussmann.py', 'console(', 'def fer('); SR = 'LiberationSerif-Bold.ttf'
for n, c, k in (('bv', '#fff0e4', dict(tex='brique', ech=1.)), ('bvs', '#d9c4b8', dict(tex='brique', ech=1.)), ('pv', '#f3e8d2', dict(tex='taille', ech=2.)), ('pv2', '#e7d9be', dict(tex='taille', ech=2.)), ('pv3', '#fbf2e0', dict(tex='taille', ech=2.)), ('soc', '#b9b1a2', dict(tex='taille', ech=2.)), ('pav', '#e9dec8', dict(tex='assise', ech=2.)),
    ('ard', '#ffffff', dict(tex='ardoise', ech=1.5)), ('plo', '#8b949d', {}), ('plo2', '#6e7780', {}), ('fonte', '#17191a', {}), ('taille', '#f3e8d2', dict(tex='taille', ech=2.)), ('sculpte', '#fbf2e0', dict(tex='taille', ech=2.)), ('pot', '#c0693f', {}), ('pot2', '#a5552f', {}), ('noirv', '#20262e', {}), ('voil', '#e9e4d8', {}), ('blc', '#f2eee4', {}), ('rid', '#8c2f2c', {}), ('rid2', '#3f5c4a', {}), ('teinte', '#ffffff', {}),
    ('fv', '#1d3a2c', {}), ('pt1', '#8a4a28', dict(tex='veine', ech=1.1)), ('pt2', '#a35d34', dict(tex='veine', ech=1.1)), ('pt3', '#3c7a58', dict(tex='peint', ech=1.3)), ('pt4', '#4a8d68', dict(tex='peint', ech=1.3)), ('dore', '#dcae4a', {}), ('ec', '#5d4a38', {}), ('ec2', '#48392b', {}), ('t1', '#5f8f35', {}), ('t2', '#4b7a2b', {}), ('t3', '#78a544', {}), ('t4', '#38601f', {}), ('t5', '#8fb556', {}), ('tf', '#23401a', {}), ('i1', '#2f5230', {}), ('i2', '#3d6539', {}), ('i3', '#25432a', {}), ('pfo', '#ddd4c2', dict(tex='taille', ech=1.6)), ('pfo2', '#c8bda8', dict(tex='taille', ech=1.6)), ('bbr', '#75492b', {}), ('bbr2', '#5e3820', {}),
    ('pai1', '#c98a42', {}), ('pai2', '#a9682a', {}), ('pai3', '#e0b06a', {}), ('far', '#f3e6cb', {}), ('fro1', '#f0d98c', {}), ('fro2', '#f5efdf', {}), ('fro3', '#d9a94a', {}), ('zin', '#bcc3c8', {}), ('via1', '#a8322f', {}), ('via2', '#c86558', {}), ('via3', '#eec9b8', {}), ('fais', '#e9e4da', dict(tex='faience', ech=.6)), ('osr', '#c79a5e', {}), ('osr2', '#a27539', {}), ('cha', '#232324', {}), ('ver1', '#2f5a35', {}), ('ver2', '#5b2230', {}), ('emb', '#1c3f8e', {}), ('emv', '#2c6a44', {})): mat(n, c, **k)
W2, HA = 2., 5.45   # la demi-travée ; le haut des arcades
RA, ZS = 1.5, 3.10
def dans(nom, f):   # les vitres et les globes sont les mêmes d'une boutique à l'autre : dessinés une seule fois
    if nom not in GLACES: return
    o = G.cur; G.objet(N(GLACES[nom])); f(); G.cur = o
GLACES = {}
def pc(n): G.objet(N(n))
def coin_b(P, m, b=.012): G.add(P, [np.array([[0, 1, 2, 3], [4, 7, 6, 5], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], m, L=9, ang=20, dehors=True)
def voussoirs(cx, zs, r, n, l0, l1, y0, y1, m='pv3', m2='pv', jeu=.012):   # l'arc clavé : des claveaux longs et courts, un joint entre chaque
    for i in range(n):
        a, b = pi*i/n+jeu/r, pi*(i+1)/n-jeu/r; l = l0 if i % 2 else l1; c = i == n//2; q = 1 if LOIN else 2; A = np.linspace(a, b, q+1); e = .05 if c else 0
        for u, v in zip(A, A[1:]): coin_b([(cx+R*math.cos(t), y, zs+R*math.sin(t)) for y in (y0-(.025 if i % 2 else .045)-e, y1) for t, R in ((u, r), (v, r), (v, r+l+e*2), (u, r+l+e*2))], m if i % 2 else m2)
def intrados(cx, zs, r, y0, y1, m='pv2', z0=0): T = np.linspace(0, pi, F3(19, 13, 8)); nappe([[(cx+r*math.cos(t), y, zs+r*math.sin(t)) for t in T] for y in (y0, y1)], m, vers=(0, 0, -1), L=9)
def tympan_b(x0, x1, z1, cx, zs, r, m, y=0., v=-1):   # le mur percé de l'arc, au-dessus des impostes
    T = np.linspace(0, pi, F3(21, 13, 9)); P = [(cx+r*math.cos(t), y, zs+r*math.sin(t)) for t in T]
    def bord(t): c, s = math.cos(t), math.sin(t); k = min((x1-cx)/c if c > 1e-6 else (cx-x0)/-c if c < -1e-6 else 9e9, (z1-zs)/s if s > 1e-6 else 9e9); return (cx+k*c, y, zs+k*s)
    Tt = sorted(set(T.tolist()+[math.atan2(z1-zs, x1-cx), pi-math.atan2(z1-zs, cx-x0)])); nappe([[(cx+r*math.cos(t), y, zs+r*math.sin(t)) for t in Tt], [bord(t) for t in Tt]], m, vers=(0, v, 0), L=9)
def pile_(x0, x1, z1, y0=0., y1=.6, e=.44):   # la pile en bossage : une assise sur deux déborde
    if LOIN: lz(x0, x1, y0-.02, y1, 0, z1, 'pv'); return
    lz(x0-.02, x1+.02, y0-.07, y1+.03, 0, .34, 'soc', .025); n = round((z1-.34)/e); e = (z1-.34)/n
    for i in range(n): z = .34+i*e; d = .035 if i % 2 else .0; lz(x0-(0), x1, y0-.012-d, y1, z+.006, z+e-.006, 'pv3' if i % 2 else 'pv', .014)
def bandeau_v(z, prof, m='pv', x0=-W2, x1=W2): bande(x0, x1, [(s, z+h) for s, h in prof], m)
PRA = [(0, 0), (.05, .02), (.07, .06), (.04, .09), (.045, .22), (.10, .27), (.16, .31), (.20, .40), (.20, .46), (.0, .50)]
def arcade():
    pc('arc'); [pile_(*sorted((s*RA, s*W2)), ZS) for s in S2]
    for s in S2:   # l'imposte
        a, b = sorted((s*(RA-.06), s*W2)); lz(a, b, -.09, .62, ZS-.10, ZS+.02, 'pv3', .02); LOIN or lz(a+.02*(s > 0), b-.02*(s < 0), -.06, .6, ZS-.17, ZS-.10, 'pv2', .015)
    tympan_b(-W2, W2, 4.96, 0, ZS, RA+.02, 'bv'); voussoirs(0, ZS+.02, RA, 15 if not LOIN else 7, .30, .46, 0, .02); intrados(0, ZS, RA, 0, .6); tympan_b(-W2, W2, 4.96, 0, ZS, RA, 'pv2', .6, 1)
    if not LOIN: console(0, ZS+RA+.42, .52, .15, .24)
    bandeau_v(4.95, PRA)
def voute():   # la voûte d'arêtes en brique, ses arcs de pierre ; la lanterne à part
    pc('vou'); nx, ny = F3(25, 15, 9), F3(21, 13, 7); X = np.linspace(-2, 2, nx); Y_ = np.linspace(.6, 4, ny); zc = 1.62
    f = lambda x, y: ZS+.05+max(zc*math.sqrt(max(0, 1-(x/2.)**2)), zc*math.sqrt(max(0, 1-((y-2.3)/1.7)**2)))
    nappe([[(x, y, f(x, y)) for x in X] for y in Y_], 'bv', vers=(0, 0, -1), L=9)
    for s in S2:   # les arcs doubleaux (une moitié à chaque bout) ; les arêtes
        T = np.linspace(0, pi, F3(17, 11, 7)); c = lambda t, e: (2.3+(1.7-e)*math.cos(t), ZS+.05+(zc-e)*math.sin(t)); q = [(s*2., *c(t, .13)) for t in T]; w = [(s*1.78, *c(t, .13)) for t in T]; h = [(s*1.78, *c(t, -.02)) for t in T]; nappe([q, w], 'pv', vers=(0, 0, -1), L=9); nappe([w, h], 'pv', vers=(-s, 0, 0), L=9)
        for u in S2: P = [(s*2*(1-t), 2.3+u*1.7*(1-t), f(s*2*(1-t)*.999, 2.3+u*1.7*(1-t)*.999)-.01) for t in np.linspace(0.02, 1, F3(11, 8, 5))]; LOIN or tube(P, .055, 'pv2', F3(7, 5, 4), L=9)
    LOIN or (lathe(0, 2.3, ZS+zc-.05, [(0, 0), (.10, .01), (.16, .06), (.20, .10)], 'pv3', 14, L=9), [boule(.13*math.cos(a), 2.3+.13*math.sin(a), ZS+zc-.0, .035, 'pv3', nu=7, nv=4) for a in np.arange(8)*pi/4])
def lanterne_():
    pc('m_lan'); z = 3.62; tube([(0, 0, ZS+1.6), (0, 0, z+.62)], .011, 'fonte', 5, L=9); LOIN or [tube([(.035*math.cos(t)*(k % 2), .035*math.cos(t)*(1-k % 2), z+.70+.075*k+.045*math.sin(t)) for t in np.linspace(0, 2*pi, 9)], .007, 'fonte', 4, L=9) for k in range(12)]
    A = lambda r, i: (r*math.cos(i*pi/3), r*math.sin(i*pi/3)); lathe(0, 0, z+.46, [(.235, 0), (.25, .02), (.16, .10), (.08, .13), (.075, .17), (.03, .20), (0, .24)], 'fonte', 6 if LOIN else 12, L=9); lathe(0, 0, z-.05, [(0, 0), (.05, .01), (.11, .04), (.15, .05)], 'fonte', 6 if LOIN else 12, L=9); LOIN or lisr([(0, 0, z-.05), (0, 0, z-.13)], [.03, .006], 'fonte', 6, 2)
    for i in range(6): tube([(*A(.145, i), z), (*A(.225, i), z+.46)], .011, 'fonte', 4, L=9); LOIN or (tube([(*A(.187, i), z+.24), (*A(.187, i+1), z+.24)], .006, 'fonte', 4, L=9), volute(*A(.25, i), z+.50, .03, m='fonte', plan='xz', e=.05))
    pc('lum_lan'); lathe(0, 0, z+.02, [(.12, 0), (.195, .42)], 'lampe', 6, L=9, ferme=False)
def dos():   # le mur du fond : les pilastres, l'arc de pierre, le tympan au-dessus de la devanture
    pc('dos_'); [pile_(*sorted((s*1.72, s*2.)), ZS, 3.90, 4.1) for s in S2]; tympan_b(-2, 2, 4.9, 0, ZS+.05, 1.66, 'pav', 4.0); T = np.linspace(0, pi, F3(21, 13, 9)); nappe([[(1.67*math.cos(t), y, ZS+.05+1.62*math.sin(t)) for t in T] for y in (3.94, 4.0)], 'pv', vers=(0, 0, -1), L=9)
    nappe([[(1.7*math.cos(t)*k, 3.985, ZS+.02+1.6*math.sin(t)*k) for t in T] for k in (0.02, .5, 1)], 'pav', vers=(0, -1, 0), L=9)
    if not LOIN: tube([(1.66*math.cos(t), 3.95, ZS+.05+1.60*math.sin(t)) for t in T], .05, 'pv3', 6, L=9); boule(0, 3.95, 4.18, .20, 'pv3', (1.2, .3, 1), 16, 9); [lisr([(s*.22, 3.95, 4.16), (s*.52, 3.94, 4.30), (s*.80, 3.95, 4.05), (s*1.02, 3.95, 4.12)], [.035, .045, .03, .008], 'pv3', 6, 4) for s in S2]; [feuille((s*(.35+.18*q), 3.95, 4.20-.02*q), (s*.3, -.25, .6-.5*(q % 2)*2), .20, .09, 'pv3') for s in S2 for q in range(4)]
# ------------------------------------------------------------------ l'étage : la brique, les chaînes de pierre, les hautes croisées
def croisee_v(w, z0, z1, y=.22, imp=.62, rg=5, rid=0):   # w : demi-largeur ; deux vantaux à petits bois, l'imposte, les rideaux derrière
    pan(-w, w, z0, z1, y+.30, 'noirv', 9)
    if LOIN: [lz(a, b, y-.02, y+.04, z0, z1, 'blc') for a, b in ((-w, -w+.07), (-.05, .05), (w-.07, w))]; [lz(-w, w, y-.01, y+.03, z, z+.05, 'blc') for z in np.linspace(z0, z1-.05, 5)]; return
    zi = z1-imp; [lz(a, b, y-.03, y+.05, z0, z1, 'blc', .010) for a, b in ((-w, -w+.055), (w-.055, w))]; lz(-w, w, y-.05, y+.05, zi-.05, zi+.05, 'blc', .014); lz(-w, w, y-.03, y+.05, z1-.055, z1, 'blc', .010); lz(-w, w, y-.06, y+.05, z0, z0+.10, 'blc', .014); lz(-.052, .052, y-.045, y+.05, z0, zi, 'blc', .014); lisr([(0, y-.05, z0+.3), (0, y-.065, (z0+zi)/2), (0, y-.05, zi-.3)], .009, 'dore', 5, 2); boule(0, y-.075, (z0+zi)/2, .022, 'dore', nu=7, nv=5)
    for s in S2:
        for q in (1, 2): x = s*(.05+(w-.10)*q/2); q < 2 and lz(x-.012, x+.012, y-.015, y+.03, z0, z1, 'blc', .004)
        for k in range(1, rg): z = z0+.10+(zi-z0-.10)*k/rg; lz(*sorted((s*.05, s*(w-.05))), y-.015, y+.03, z-.012, z+.012, 'blc', .004)
        X = np.linspace(.0, w*.46, 9); nappe([[(s*(w-.03-x*(1-.45*math.sin(pi*min(1, (z-z0)/(z1-z0)*1.25)))), y+.13+.022*math.sin(x*70), z) for x in X] for z in np.linspace(z0+.05, z1-.03, 6)], 'voil', vers=(0, -1, 0), L=9)   # (le rideau, retenu par son embrasse)
def baie_v(w, z0, z1, li=.30, lc=.44, cle=1):   # l'encadrement de pierre harpé : une pierre longue, une courte
    n = max(4, round((z1-z0+.1)/.37)); e = (z1-z0+.1)/n
    for s in S2:
        for i in range(n): l = lc if i % 2 == 0 else li; z = z0-.1+i*e; lz(*sorted((s*w, s*(w+l))), -.055, .02, z+(0 if LOIN else .005), z+e-(0 if LOIN else .005), 'pv3' if i % 2 else 'pv', .012)
        flanc(s*w, -.05, .24, z0-.1, z1, 'pv2', -s, 9)
    plat(-w, w, -.05, .24, z1, 'pv2', -1, 9); plat(-w-.05, w+.05, -.05, .24, z0, 'pv2', 1, 9)
    if LOIN: lz(-w-.44, w+.44, -.06, .02, z1, z1+.36, 'pv'); lz(-w-.46, w+.46, -.17, .02, z0-.14, z0, 'pv'); return
    for k in range(5): c = k == 2; a, b = -w-.44+(2*w+.88)*k/5, -w-.44+(2*w+.88)*(k+1)/5; d = .03*(k-2); G.add([(x, y, z) for y in (-.065-.035*c, .02) for x, z in ((a+d*.6+.004, z1), (b+(k-1)*.03*.6-.004, z1), (b+(k-1)*.03*2-.004, z1+.36+.06*c), (a+d*2+.004, z1+.36+.06*c))], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'pv3' if k % 2 == 0 else 'pv', L=9, ang=20, dehors=True)
    with G.at(0, 0, 0): bande(-w-.46, w+.46, [(0, z0-.24), (.06, z0-.23), (.09, z0-.16), (.15, z0-.12), (.17, z0-.05), (.17, z0-.01), (0, z0)], 'pv3')
def mur_b(x0, x1, z0, z1, baies, m='bv'):   # la brique autour des baies (centrées sur x = 0)
    z = z0
    for w, a, b in baies: pan(x0, x1, z, a, 0, m, 2.); [pan(*sorted((s*w, x1 if s > 0 else x0)), a, b, 0, m, 2.) for s in S2]; z = b
    pan(x0, x1, z, z1, 0, m, 2.)
def allege(w, z0, z1): LOIN or (lz(-w, w, -.045, .02, z0, z1, 'pv', .012), profil([(-w+.10, z0+.09), (w-.10, z0+.09), (w-.10, z1-.09), (-w+.10, z1-.09)], [(0, .045), (0, .062), (.03, .070), (.05, .046)], 'pv3', L=9)); LOIN and lz(-w, w, -.045, .02, z0, z1, 'pv')
def etage():
    pc('et'); w = .68; a, b, c, d = 6.05, 9.25, 10.45, 12.75; mur_b(-W2, W2, HA, 14., [(w, a, b), (w, c, d)]); baie_v(w, a, b); baie_v(w, c, d); allege(w+.30, b+.44, c-.26); [lz(*sorted((s*(w+.0), s*(w+.36))), -.04, .02, b+.36, c-.1, 'pv', .012) for s in S2]
    bandeau_v(9.86, [(0, 0), (.04, .01), (.06, .05), (.05, .09), (.09, .13), (.09, .17), (0, .19)], 'pv3')
    croisee_v(w, a, b); croisee_v(w, c, d, imp=.0001 if 0 else .5, rg=4)
    y = -.40; LOIN or bande(-w-.24, w+.24, [(0, a-.16), (.34, a-.12), (.44, a-.08), (.46, a-.03), (.46, a), (0, a+.01)], 'pv3'); fer(-w-.20, w+.20, y, a+.02, a+.98, .24); [lz(x-.012, x+.012, y, 0, z, z+.024, 'fonte', .004) for x in (-w-.20, w+.20) for z in ((a+.06, a+.93) if not LOIN else (a+.93,))]; LOIN or [console(s*(w+.02), a-.14, .30, .36, .15) for s in S2]
    corniche_v()
    pc('verre_f'); pan(-w, w, a, b, .235, 'mir', 9); pan(-w, w, c, d, .235, 'mir', 9)
def corniche_v(z=13.18, L=W2):
    bande(-L, L, [(0, z), (.05, z+.02), (.07, z+.07), (.04, z+.10), (.05, z+.34), (.12, z+.38), (.14, z+.43), (.38, z+.52), (.44, z+.58), (.46, z+.70), (.50, z+.76), (.50, z+.84), (0, z+.86)] if not LOIN else [(0, z), (.05, z+.34), (.44, z+.55), (.50, z+.84), (0, z+.86)], 'pv3')
    if LOIN: return
    for x in pas(-L, L, .42): lz(x-.085, x+.085, -.37, -.03, z+.40, z+.53, 'pv', .014); lisr([(x, -.35, z+.42), (x, -.22, z+.36), (x, -.08, z+.24)], [.03, .045, .02], 'pv3', 6, 3)
    [bt(x-.05, x+.05, -.09, -.03, z+.13, z+.29, 'pv') for x in pas(-L, L, .21)]
def chaine_():   # la chaîne d'angle entre deux pavillons, la descente de plomb et sa cuvette
    pc('m_chn'); n = 22; e = (13.18-HA)/n
    for i in range(n): l = .62 if i % 2 else .42; lz(-l, l, -.075, .02, HA+i*e+.006, HA+(i+1)*e-.006, 'pv3' if i % 2 else 'pv', .018)
    tube([(0, -.14, .2), (0, -.14, 13.1)], .055, 'plo2', F3(10, 7, 5), L=9)
    if not LOIN: [lathe(0, -.14, z, [(.062, 0), (.078, .02), (.078, .06), (.062, .08)], 'plo', 10, L=9) for z in np.arange(1.6, 13, 1.9)]; bx(-.20, .20, -.30, -.02, 12.72, 13.05, 'plo', .03); boule(0, -.31, 12.88, .09, 'plo', (1, .5, 1), 10, 7); [lisr([(s*.05, -.32, 12.9), (s*.13, -.31, 12.98), (s*.15, -.31, 12.84)], .014, 'plo', 5, 3) for s in S2]
# ------------------------------------------------------------------ les toits
def toit_(nom, W_, D, H, ins, z=14., dep=.42):   # la croupe d'ardoise, ses arêtes et son faîtage de plomb ; la façade à y = 0
    pc(nom); x, y0, y1, ym = W_/2, -dep, D+dep, D/2; P = dict(a=(-x, y0, z), b=(x, y0, z), c=(x, y1, z), d=(-x, y1, z), e=(-x+ins, ym, z+H), f=(x-ins, ym, z+H))
    def plan_(q, u, s):   # la pente : l'uv suit la pierre
        V = np.array([P[k] for k in q], float); u = np.array(u, float); n = np.cross(V[1]-V[0], V[-1]-V[0]); n /= np.linalg.norm(n); n = -n if n[2] < 0 else n; v = np.cross(n, u); v = -v if v[2] < 0 else v; f = [0, 1, 2, 3][:len(q)]; F_n = np.cross(V[1]-V[0], V[2]-V[0]); G.add(V, [np.array([f if F_n@n > 0 else f[::-1]])], 'ard', uv=np.c_[V@u, (V-V[0])@v], L=9 if LOIN else 1.6)
    plan_('abfe', (1, 0, 0), 1); plan_('cdef', (1, 0, 0), 1); plan_('dae', (0, 1, 0), 1); plan_('bcf', (0, 1, 0), 1); r = F3(8, 6, 4)
    [tube([P[p], P[q]], .10, 'plo', r, L=9) for p, q in ('ae', 'be', 'bf', 'cf', 'de') if (p, q) != ('b', 'e')]; tube([P['e'], P['f']], .14, 'plo', r, L=9); lz(-x, x, y0-.10, y0+.12, z-.03, z+.13, 'plo2', .03)
    for p in 'ef': X = P[p]; lathe(X[0], X[1], X[2]+.02, [(.20, 0), (.16, .12), (.07, .25), (.13, .42), (.15, .55), (.06, .70), (.035, 1.0), (.07, 1.1), (.02, 1.25), (0, 1.75)], 'plo', F3(12, 8, 5), L=9)
def lucarne(x, z=14.15, w=.52, h=1.75, rond=0, y=.05, prof=2.6):   # la grande lucarne de pierre à fronton ; rond : cintré
    with G.at(x, y, z):
        [lz(*sorted((s*w, s*(w+.30))), 0, .5, 0, h, 'pv', .02) for s in S2]; lz(-w-.42, w+.42, -.10, .4, -.16, 0, 'pv3', .02); lz(-w-.30, w+.30, 0, .5, h, h+.34, 'pv', .015); plat(-w, w, 0, .3, h, 'pv2', -1); [flanc(s*w, 0, .3, 0, h, 'pv2', -s, 9) for s in S2]
        bande(-w-.36, w+.36, [(0, h+.32), (.07, h+.34), (.14, h+.42), (.17, h+.50), (0, h+.52)], 'pv3'); zf = h+.52; L_ = w+.40
        if rond: T = np.linspace(0, pi, F3(15, 10, 7)); Q = [(L_*math.cos(t), zf+.52*math.sin(t)) for t in T]
        else: Q = [(L_, zf), (0, zf+.62), (-L_, zf)]
        G.add([(a, -.02, b) for a, b in Q], [np.arange(len(Q))[::-1][None]], 'pv', L=9); C = np.array(Q); nappe([[(a*k, -s, zf+(b-zf)*k) for a, b in Q] for k, s in ((.86, .02), (.90, .10), (.97, .16), (1.03, .17), (1.03, -.05), (1.0, -.5))], 'pv3', vers=(0, 0, 1), L=9)
        LOIN or (boule(0, -.03, zf+.22, .13, 'pv3', (1.1, .4, 1), 12, 7), [lisr([(s*.12, -.03, zf+.18), (s*.30, -.04, zf+.24), (s*.50, -.03, zf+.10)], [.03, .035, .01], 'pv3', 6, 3) for s in S2], [volute(s*(w+.40), -.02+.05, .22, .17, s=s, plan='xz', e=.07, m='pv3') for s in S2], [lisr([(s*(w+.52), .03, .16), (s*(w+.42), .03, .62), (s*(w+.31), .03, 1.1)], [.07, .05, .03], 'pv3', 6, 3) for s in S2], tour_x(0, .1, zf+(.52 if rond else .62), [(.10, 0), (.10, .06), (.05, .10), (.12, .22), (.12, .30), (0, .42)], 'pv3', 10))
        with G.at(0, -.05, 0): croisee_v(w, 0, h, .16, .45, 3)
        # les joues et la couverture d'ardoise
        for s in S2: G.add([(s*(w+.28), .5, 0), (s*(w+.28), .5, h+.4), (s*(w+.28), prof*.78, h+.4)], [np.array([[0, 1, 2] if s < 0 else [0, 2, 1]])], 'ard', L=9); nappe([[(s*(L_), yy, zf+.0) for yy in (-.05, prof)], [(0, yy, zf+.62) for yy in (-.05, prof+.55)]], 'ard', vers=(s*.5, 0, 1), L=9)
        LOIN or tube([(0, -.05, zf+.64), (0, prof+.5, zf+.64)], .05, 'plo', 6, L=9)
def oeil(x, z=15.55, r=.42, y=1.15):   # l'œil-de-bœuf
    with G.at(x, y, z):
        lathe_y0(0, 0, 0, [(r*1.75, -.6), (r*1.75, .0), (r*1.70, .07), (r*1.35, .09), (r*1.28, .05), (r*1.12, .07), (r*1.02, .03), (r, -.05)], 'pv3'); lathe_y0(0, .10, 0, [(r, 0), (0, .002)], 'noirv'); [lz(-r, r, .02, .05, -.016, .016, 'blc', .004), lz(-.016, .016, .02, .05, -r, r, 'blc', .004)]
        T = np.linspace(-.35, pi+.35, F3(15, 10, 7)); nappe([[(k*r*1.85*math.cos(t), yy, k*r*1.85*math.sin(t)) for t in T] for yy, k in ((-.10, 1), (.7, 1), (2.0, .98))], 'plo', vers=(0, 0, 1), L=9)
        LOIN or (boule(0, -.10, r*1.7, .11, 'pv3', (1, .6, 1.2), 9, 6), [volute(s*r*1.7, -.05, -r*.95, .17, s=s, plan='xz', e=.07, m='pv3') for s in S2])
def toits():
    toit_('toit', 16.3, 14, 8.6, 4.2); [lucarne(s*2., rond=0) for s in S2]; [oeil(s*5.6) for s in S2]; pc('verre_luc'); [pan(s*2-.52, s*2+.52, 14.15, 15.9, .17, 'mir', 9) for s in S2]
    toit_('toitc', 14.4, 14, 8.6, 7.1); lucarne(0, rond=1)
    toit_('toitr', 16.4, 14, 11.5, 4.6, 18.35); [lucarne(x, 18.5, .62, 2.1, rond=1) for x in (-4.6, 0, 4.6)]; pc('verre_lucr'); [pan(x-.62, x+.62, 18.5, 20.6, .17, 'mir', 9) for x in (-4.6, 0, 4.6)]
    pc('chem_'); z0, z1 = 14., 24.6; w, d = .62, 1.5   # la souche de brique à chaînes de pierre, au milieu du toit (x = 0, y = 0)
    lz(-w, w, -d, d, z0, z1-.7, 'bv', .01); [lz(-w-.04, w+.04, -d-.04, d+.04, z, z+.16, 'pv', .02) for z in (17.4, 20.6)]; [lz(sx*w-.10, sx*w+.10, sy*d-.10, sy*d+.10, z, z+.30, 'pv3', .015) for sx in S2 for sy in S2 for z in (() if LOIN else np.arange(17.7, 23.6, .6))]
    [lz(-w-a, w+a, -d-a, d+a, z1-.7+b, z1-.7+c, 'pv3', .02) for a, b, c in ((.05, 0, .12), (.13, .12, .26), (.20, .26, .38), (.08, .38, .52))]
    for k, y in enumerate(np.linspace(-1.05, 1.05, 4)): lathe(0, y, z1-.2, [(.15, 0), (.13, .08), (.12, .5+.1*(k % 2)), (.16, .54+.1*(k % 2)), (.15, .62+.1*(k % 2)), (.10, .62+.1*(k % 2))], ('pot', 'pot2')[k % 2], F3(11, 8, 6), L=9)
# ------------------------------------------------------------------ le pavillon du Roi (et de la Reine)
def pilastre(x, z0, z1, l=.34, n=5):   # cannelé, à chapiteau
    lz(x-l-.06, x+l+.06, -.26, .02, z0, z0+.24, 'pv3', .02); lz(x-l-.02, x+l+.02, -.22, .02, z0+.24, z0+.34, 'pv', .02); lz(x-l, x+l, -.18, .02, z0+.34, z1-.62, 'pv', .015); LOIN or [tube([(x-l+(q+.5)*2*l/n, -.185, z0+.50), (x-l+(q+.5)*2*l/n, -.185, z1-.76)], .030, 'pv3', 6, L=9) for q in range(n)]
    lz(x-l-.03, x+l+.03, -.21, .02, z1-.62, z1-.55, 'pv3', .015); lz(x-l*.94, x+l*.94, -.17, .02, z1-.55, z1-.12, 'pv', .01); lz(x-l-.12, x+l+.12, -.30, .02, z1-.12, z1, 'pv3', .02); LOIN or ([acanthe(x+q*l*.66, -.17, z1-.54, .34, .30, 'pv3') for q in (-1, 0, 1)], [volute(x+s*l*.92, -.24, z1-.21, .10, s=s, plan='xz', e=.07, m='pv3') for s in S2])
def lys(x, y, z, h, m='pv3'):
    boule(x, y, z+h*.62, h*.12, m, (1, .6, 2.6), 9, 7); [lisr([(x+s*h*.05, y, z+h*.30), (x+s*h*.16, y, z+h*.62), (x+s*h*.36, y, z+h*.70), (x+s*h*.38, y, z+h*.48)], [h*.05, h*.075, h*.06, h*.02], m, 6, 4) for s in S2]; lz(x-h*.24, x+h*.24, y-h*.07, y+h*.07, z+h*.27, z+h*.36, m, .008); lisr([(x, y, z+h*.28), (x, y, z)], [h*.08, h*.02], m, 6, 2)
def royal():
    pc('roi_'); Z1 = 6.05; RC, RS = 2.55, 1.15; xs = 5.75
    for a, b in ((-8, -xs-RS), (-xs+RS, -RC), (RC, xs-RS), (xs+RS, 8)): pile_(a, b, 2.95, 0, .6, .44)
    for cx, r, a, b, zz in ((0, RC, -3.6, 3.6, 2.95), (-xs, RS, -8, -3.6, 2.95), (xs, RS, 3.6, 8, 2.95)): tympan_b(a, b, 5.72, cx, zz, r+.02, 'pv'); voussoirs(cx, zz+.02, r, (21 if cx == 0 else 13) if not LOIN else 7, .30, .44, 0, .02); intrados(cx, zz, r, 0, .6); tympan_b(a, b, 5.72, cx, zz, r, 'pv2', .6, 1); [lz(*sorted((cx+s*(r-.05), cx+s*(r+.45))), -.09, .62, 2.85, 2.97, 'pv3', .02) for s in S2]
    [pilastre(x, .05, 5.70, .30) for x in (-7.62, -3.55, 3.55, 7.62)]; bande(-8, 8, [(s*1.3+(.16 if h > 0 else 0), 5.68+h) for s, h in PRA], 'pv3'); LOIN or (console(0, 5.72, .62, .24, .34), [lys(x, -.23, 5.80, .30, 'pv3') for x in (-7.62, -3.55, 3.55, 7.62)])
    X = (-5.4, 0, 5.4); w = .95; B = ((6.75, 10.2), (11.55, 14.1), (15.2, 16.75)); z = 6.15
    for (a, b), ww in zip(B, (w, w, .7)):   # trois rangs de baies
        pan(-8, 8, z, a, 0, 'bv', 2.); E_ = [-8]+[q for x in X for q in (x-ww, x+ww)]+[8]; [pan(E_[i], E_[i+1], a, b, 0, 'bv', 2.) for i in range(0, 8, 2)]; z = b
        for x in X:
            with G.at(x, 0, 0): baie_v(ww, a, b); croisee_v(ww, a, b, .22, .6 if ww > .8 else .3, 5 if ww > .8 else 3)
    pan(-8, 8, z, 18.35, 0, 'bv', 2.)
    for x in X:   # le premier étage noble : le fronton, le balcon
        with G.at(x, 0, 0):
            r = x == 0; T = [(1.55, 10.62), (0, 11.25), (-1.55, 10.62)] if r else [(1.5*math.cos(t), 10.62+.58*math.sin(t)) for t in np.linspace(0, pi, F3(17, 11, 7))]; bande(-1.6, 1.6, [(0, 10.50), (.10, 10.52), (.20, 10.60), (.24, 10.66), (0, 10.68)], 'pv3'); G.add([(a, -.05, b) for a, b in T], [np.arange(len(T))[::-1][None]], 'pv', L=9); nappe([[(a*k, -s, 10.62+(b-10.62)*k) for a, b in T] for k, s in ((.84, .05), (.90, .16), (1.0, .24), (1.05, .24), (1.05, 0))], 'pv3', vers=(0, 0, 1), L=9)
            LOIN or [acanthe(s*1.2, -.05, 10.1, .40, .22, 'pv3') for s in S2]; LOIN or lys(0, -.10, 10.70, .40 if r else .34)
            bande(-1.4, 1.4, [(0, 6.50), (.45, 6.54), (.58, 6.60), (.60, 6.70), (0, 6.72)], 'pv3'); fer(-1.35, 1.35, -.52, 6.72, 7.70, .27); [lz(q-.012, q+.012, -.52, 0, zz, zz+.024, 'fonte', .004) for q in (-1.35, 1.35) for zz in (6.78, 7.66)]; LOIN or [console(q, 6.52, .42, .50, .18) for q in (-1.1, 1.1)]
    [pilastre(x, 6.2, 14.55, .36) for x in (-7.5, -2.75, 2.75, 7.5)]; bande(-8, 8, [(0, 14.55), (.24, 14.57), (.26, 14.72), (.20, 14.76), (.22, 14.98), (.40, 15.04), (.44, 15.12), (0, 15.14)], 'pv3')
    [lz(*sorted((x-.36, x+.36)), -.10, .02, 15.14, 17.5, 'pv', .02) for x in (-7.5, -2.75, 2.75, 7.5)]
    with G.at(0, 0, 4.32): corniche_v(13.18, 8.)
    if not LOIN:   # le médaillon : le profil du bon roi Henri, la couronne, les palmes
        with G.at(0, -.05, 12.0-1.05): pass
        for x in (-2.75, 2.75): [lys(x, -.13, 15.6, .9)]
        for s in S2: lathe_y0(s*4.08, -.02, 12.9, [(.46, 0), (.46, .06), (.40, .10), (.34, .05), (0, .07)], 'pv3'); lettres('H' if s < 0 else 'M', s*4.08, -.08, 12.68, .42, .05, 'pv3', SR, 1, 9); tour_x(s*4.08, -.05, 13.34, [(.22, 0), (.24, .05), (.24, .10), (.20, .13)], 'pv3', 14); [boule(s*4.08+.2*math.cos(t), -.05-.2*math.sin(t), 13.54, .035, 'pv3', nu=6, nv=4) for t in np.linspace(0, pi, 6)]; [lisr([(s*4.08+u*.10, -.05, 12.36), (s*4.08+u*.5, -.05, 12.55), (s*4.08+u*.62, -.05, 13.0)], [.03, .03, .008], 'pv3', 6, 4) for u in S2]; [feuille((s*4.08+u*(.30+.09*q), -.06, 12.42+.13*q), (u*.6, -.2, .7*(1 if q % 2 else .1)), .22, .08, 'pv3') for u in S2 for q in range(4)]
    pc('verre_r'); [[pan(x-ww, x+ww, a, b, .235, 'mir', 9) for x in X] for (a, b), ww in zip(B, (w, w, .7))]
def passage():   # sous le pavillon : la grande porte de chêne ouverte, la voûte à caissons
    pc('pas_'); D = 14.; pan(-8, 8, 0, 5.7, 4., 'pav', 1.2) if 0 else [pan(*sorted((s*2.6, s*8)), 0, 5.7, 4., 'pav', 1.2) for s in S2]; tympan_b(-2.6, 2.6, 5.7, 0, 2.9, 2.55, 'pav', 4.); voussoirs(0, 2.92, 2.55, 17 if not LOIN else 7, .30, .42, 4., 4.02); [pile_(*sorted((s*2.55, s*3.1)), 2.9, 3.96, 4.1) for s in S2]
    T = np.linspace(0, pi, F3(19, 13, 9)); nappe([[(2.5*math.cos(t), y, 2.9+2.5*math.sin(t)) for t in T] for y in np.linspace(4, 13.4, F3(9, 6, 3))], 'pv2', vers=(0, 0, -1), L=9); [flanc(s*2.5, 4, 13.4, 0, 2.95, 'pav', -s, 1.2) for s in S2]; plat(-8, 8, .6, 4.1, 5.45, 'pv2', -1, 1.2)
    LOIN or [nappe([[(q*math.cos(t), y, 2.9+q*math.sin(t)) for t in T] for y, q in ((yy-.16, 2.5), (yy-.16, 2.40), (yy+.16, 2.40), (yy+.16, 2.5))], 'pv3', vers=(0, 0, -1), L=9) for yy in (5.6, 8.2, 10.8)]
    [nappe([[(s*x, 13.4-(.10 if x > 1.28 else .06), z) for x in (0.02, 1.25, 2.5)] for z in (0, 3, 5.4)], 'ac3', vers=(0, -1, 0), L=9) for s in S2]
    if not LOIN: [[lz(*sorted((s*a, s*b)), 13.22, 13.36, z0, z1, 'ac', .03) for a, b in ((.15, 1.15), (1.35, 2.3))] for s in S2 for z0, z1 in ((.3, 1.2), (1.4, 2.7), (2.9, 3.9))]; [boule(s*.12, 13.2, 1.3, .05, 'lai', nu=9, nv=6) for s in S2]
def angle():   # le coin de la place : la galerie tourne ; l'origine est l'arête des deux façades, la galerie vers +x, +y
    pc('m_ang'); f = lambda x, y: ZS+.05+1.62*max(math.sqrt(max(0, 1-((x-2)/2)**2)), math.sqrt(max(0, 1-((y-2)/2)**2))); n = F3(19, 13, 7); nappe([[(x, y, f(x, y)) for x in np.linspace(0, 4, n)] for y in np.linspace(0, 4, n)], 'bv', vers=(0, 0, -1), L=9)
    pan(0, 4, 0, 4.9, 4., 'pav', 1.); flanc(4., 0, 4, 0, 4.9, 'pav', -1, 1.); [lz(a, a+.36, a2, a2+.36, 0, ZS, 'pv', .02) for a, a2 in ((3.64, 3.64),)]
    lz(-.34, .5, -.34, .5, 0, .34, 'soc', .025); lz(-.28, .48, -.28, .48, .34, ZS+.1, 'pv', .02); lz(-.34, .5, -.34, .5, ZS-.1, ZS+.1, 'pv3', .02); lz(-.10, .48, -.10, .48, ZS, HA, 'pv', .01)
    with G.at(2, 4, 0):   # une fontaine murale, sa vasque et son mascaron
        lz(-.75, .75, -.14, 0, 0, 2.5, 'pv', .02); lathe_y0(0, -.14, 1.75, [(.52, 0), (.52, .06), (.44, .09), (.40, .03), (0, .02)], 'pv3'); boule(0, -.17, 1.72, .17, 'pv3', (1, .7, 1.2), 14, 9); LOIN or ([boule(s*.06, -.29, 1.78, .03, 'pv2', nu=7, nv=5) for s in S2], [lisr([(s*.10, -.22, 1.86), (s*.26, -.2, 1.96), (s*.30, -.18, 1.72), (s*.20, -.19, 1.52)], [.05, .07, .06, .02], 'pv3', 6, 4) for s in S2], lisr([(0, -.28, 1.64), (0, -.42, 1.62)], .022, 'lai', 7, 2)); lathe(0, -.30, .45, [(.12, -.45), (.12, .0), (.30, .12), (.50, .30), (.52, .36), (.46, .36), (.40, .30), (0, .26)], 'pfo', F3(22, 14, 8), L=9); bande(-.85, .85, [(.14, 2.48), (.22, 2.52), (.26, 2.62), (0, 2.66)], 'pv3')
# ------------------------------------------------------------------ les boutiques de 1900 ; la devanture à y = 0, de x = -1.7 à 1.7
LB, HB2 = 3.4, 3.55
def baguette(x, y, z, l, r=.035, m='pai1', rz=0, rx=0):
    with G.at(x, y, z, rz=rz, rx=rx): boule(0, 0, 0, r, m, (l/r/2, 1, .8), F3(12, 8, 6), F3(7, 5, 4)); LOIN or [lisr([(-l*.32+q*l*.16, -r*.5, r*.62), (-l*.25+q*l*.16, r*.4, r*.62)], [.003, .007], 'pai3', 4, 1) for q in range(5)]
def miche(x, y, z, r, m='pai2'): boule(x, y, z+r*.42, r, m, (1, 1, .52), F3(16, 10, 7), F3(8, 6, 4)); LOIN or [tube([(x-r*.55, y+q*r*.3, z+r*.80), (x, y+q*r*.3, z+r*.93), (x+r*.55, y+q*r*.3, z+r*.80)], .008, 'far', 4, L=9) for q in (-1, 0, 1)]
def v_pain(i, a, b, z):
    [miche(x, .20, z, .125, ('pai2', 'pai1')[j % 2]) for j, x in enumerate(pas(a+.03, b-.03, .27))]; [baguette(x, .40, z+.05+.055*(j % 2), .30, .05, ('pai1', 'pai3')[j % 2], .2*(j % 3-1)) for j, x in enumerate(pas(a+.1, b-.1, .16))]
    etageres(a+.02, b-.02, .65, (z+.42, z+.82), lambda p, q, y, zz, r: [(tube([(x+.06*math.cos(t), y+.05*math.sin(t), zz+.03) for t in np.linspace(.4, 5.9, F3(11, 8, 5))], .024, 'pai1', F3(7, 5, 4), L=9) if r else miche(x, y, zz, .09, 'pai3')) for x in pas(p, q, .19)], 'mbl', .24)
    [baguette(x, .58, z+1.32, .66, .036, ('pai1', 'pai2')[j % 2], rx=0, rz=0) if 0 else tube([(x, .56, z+1.0), (x+.02, .60, z+1.62)], [.03, .03], ('pai1', 'pai2', 'pai3')[j % 3], F3(7, 5, 4), L=9) for j, x in enumerate(pas(a+.05, b-.05, .10))]
def f_pain(L, y, h): etageres(.25, L-.25, y, (.9, 1.35, 1.8, 2.25), lambda a, b, yy, z, r: [(miche(x, yy, z, .13, ('pai1', 'pai2', 'pai3')[int(rj(0, 3))]) if r % 2 else baguette(x, yy, z+.05, .30, .045, 'pai1', 1.5)) for x in pas(a, b, .28)], 'ac2', .34); comptoir(.5, L-.5, y-.85, 'mbl', 'or2')
def pot_lait(x, y, z, h): tour_x(x, y, z, [(h*.24, 0), (h*.25, h*.62), (h*.13, h*.78), (h*.13, h*.90), (h*.17, h*.92), (h*.17, h), (0, h*1.02)], 'zin', F3(14, 9, 6)); LOIN or [tube([(x+s*h*.24, y, z+h*.42), (x+s*h*.31, y, z+h*.5), (x+s*h*.24, y, z+h*.6)], .008, 'zin', 4, L=9) for s in S2]
def fromage(x, y, z, k, r=.11):
    m = ('fro1', 'fro2', 'fro3')[k % 3]; hh = (.09, .05, .16)[k % 3]; lathe(x, y, z, [(r, 0), (r*1.03, hh*.5), (r, hh), (0, hh)], m, F3(16, 10, 7), L=9)
def v_creme(i, a, b, z):
    lz(a+.02, b-.02, .10, .42, z, z+.10, 'mbl', .01); [fromage(x, .26, z+.10, j+i) for j, x in enumerate(pas(a+.04, b-.04, .25))]; [pot_lait(x, .54, z, .42) for x in pas(a+.05, b-.05, .30)]
    etageres(a+.02, b-.02, .65, (z+.62, z+1.02), lambda p, q, y, zz, r: [(fromage(x, y, zz, j+r, .085) if (j+r) % 3 else (boule(x, y, zz+.075, .085, 'fro1', (1, .9, .9), F3(12, 8, 6), F3(7, 5, 4)))) for j, x in enumerate(pas(p, q, .20))], 'mbl', .24)
    tour_x((a+b)/2, .50, z+1.02, [(.10, 0), (.13, .12), (.13, .14)], 'fais', F3(16, 10, 7)); [boule((a+b)/2+rj(-.09, .09), .50+rj(-.09, .09), z+1.18+rj(0, .05), .030, 'pai3', (1, 1, 1.25), F3(8, 6, 5), F3(5, 4, 3)) for q in range(F3(16, 9, 4))]
def f_creme(L, y, h): pan(.05, L-.05, 0, h, y-.005, 'fais', 1.); etageres(.3, L-.3, y, (1.0, 1.45, 1.9), lambda a, b, yy, z, r: [(fromage(x, yy, z, int(rj(0, 9)), .13) if r else pot_lait(x, yy, z, .34)) for x in pas(a, b, .32)], 'mbl', .32); comptoir(.5, L-.5, y-.85, 'mbl', 'or2')
def tonneau(x, y, z, r, h, couche=0):
    P = [(r*.80, 0), (r*.95, h*.25), (r, h*.5), (r*.95, h*.75), (r*.80, h), (r*.74, h), (r*.74, h*.97), (0, h*.97)]
    with G.at(x, y, z, rx=pi/2 if couche else 0): lathe(0, 0, 0, P, 'bbr', F3(18, 11, 7), L=9); LOIN or [lathe(0, 0, h*q, [(r*k+.006, 0), (r*k+.010, h*.02), (r*k+.006, h*.04)], 'fer', F3(18, 11, 7), L=9, ferme=False) for q, k in ((.08, .855), (.27, .965), (.69, .965), (.88, .855))]
def v_vins(i, a, b, z):
    x = (a+b)/2; tonneau(x, .62, z+.30, .26, .46, 1); [bouteille(q, .16, z, .32, ('ver1', 'ver2')[j % 2]) for j, q in enumerate(pas(a+.03, b-.03, .12))]; etageres(a+.02, b-.02, .64, (z+.78, z+1.18), lambda p, q, y, zz, r: [bouteille(u, y, zz, .30, ('ver1', 'ver2', 'ver1', 'org')[(j+r) % 4]) for j, u in enumerate(pas(p, q, .115))], 'ac3', .20)
    if i: [boule(a+.12+rj(0, .2), .30+rj(-.05, .1), z+.04+rj(0, .1), .05, 'cha', (1.2, 1, .8), 6, 4) for q in range(F3(14, 8, 4))]
def f_vins(L, y, h): etageres(.2, L-.2, y, (1.15, 1.55, 1.95, 2.35), lambda a, b, yy, z, r: [bouteille(x, yy, z, .31, ('ver1', 'ver2', 'org', 'ver1')[int(rj(0, 4))]) for x in pas(a, b, .125 if PLEIN() else .22)], 'ac3', .22); [tonneau(x, y-.02, .42, .34, .60, 1) for x in pas(.2, L-.2, .78)]; comptoir(.4, L*.6, y-.95, 'etn' if 'etn' in MAT else 'zin', 'ac2')
def grappe(x, y, z, k, m='ver2'): R_g = np.random.default_rng(k); [boule(x+q[0]*.075*(1-t*.8), y+q[1]*.06*(1-t*.8), z-t*.24, .026, m, nu=F3(8, 6, 4), nv=F3(5, 4, 3)) for t, q in ((R_g.random(), R_g.normal(0, .6, 2)) for _ in range(F3(26, 14, 6)))]
def v_meuble(i, a, b, z):   # l'ébéniste : la commode marquetée, le fauteuil, les pieds tournés, les gouges
    x = (a+b)/2
    if i % 2 == 0:
        bx(a+.12, b-.12, .22, .60, z+.12, z+.72, 'ac', .02); bx(a+.08, b-.08, .18, .62, z+.72, z+.76, 'mbg', .012); [lisr([(q, .24, z+.14), (q+s*.03, .20, z+.06), (q, .22, z)], [.03, .022, .014], 'ac3', 6, 3) for q, s in ((a+.15, -1), (b-.15, 1))]
        for k in range(3): zz = z+.16+.19*k; lz(a+.15, b-.15, .205, .22, zz, zz+.16, ('chn', 'ch2')[k % 2], .006); LOIN or [volute(q, .195, zz+.08, .03, s=s, plan='xz', e=.06, m='or1') for q in (x-.2, x+.2) for s in S2]
        pendule(x, .42, z+.76, .34, i)
    else: fauteuil_v(x, .42, 0); 
    LOIN or [tour_x(q, .14, z, [(.02, 0), (.03, .03), (.018, .08), (.03, .16), (.022, .28), (.032, .34), (.032, .42), (0, .42)], ('ac', 'chn', 'ac3')[j % 3], 10) for j, q in enumerate(pas(a+.04, b-.04, .30))]; etageres(a+.02, b-.02, .65, (z+1.28,), lambda p, q, y, zz, r: [tour_x(u, y, zz, [(.05, 0), (.06, .02), (.03, .07), (.055, .15), (.03, .24), (0, .27)], ('chn', 'ac', 'ac3')[j % 3], F3(12, 8, 6)) for j, u in enumerate(pas(p, q, .18))], 'ac3', .2)
def f_meuble(L, y, h): [(lz(x-.30, x+.30, y-.36, y, 0, 2.1, 'ac', .02), profil([(x-.24, .3), (x+.24, .3), (x+.24, 1.9), (x-.24, 1.9)], [(0, .36), (0, .38), (.03, .39), (.06, .365)], 'ac2', L=9) if 0 else lz(x-.24, x+.24, y-.375, y-.36, .3, 1.9, 'ac2', .012)) for x in pas(.2, L-.2, .95)]; comptoir(.6, L-.6, y-1.0, 'chn', 'ch2')
def v_livres(i, a, b, z):
    [livre_p(x, .20, z, j+i*4, .15, .22) for j, x in enumerate(pas(a+.02, b-.02, .19))]; etageres(a+.02, b-.02, .66, (z+.40, z+.76, z+1.12, z+1.46), lambda p, q, y, zz, r: livres(p, q, y-.07, zz, .24+.03*(r % 2), .17), 'ac3', .22)
def v_viande(i, a, b, z):
    lz(a+.02, b-.02, .08, .62, z, z+.05, 'mbl', .008); [boule(x, .24, z+.12, .11, ('via1', 'via2')[j % 2], (1, .7, .62), F3(14, 9, 6), F3(8, 6, 4)) for j, x in enumerate(pas(a+.04, b-.04, .24))]; [lisr([(x-.09, .48, z+.07), (x, .44, z+.11), (x+.09, .48, z+.07)], [.02, .032, .02], 'via2', F3(8, 6, 4), 4) for x in pas(a+.04, b-.04, .13)]
    tube([(a, .46, z+1.62), (b, .46, z+1.62)], .012, 'arg', 6, L=9)
    for j, x in enumerate(pas(a+.05, b-.05, .24)): lisr([(x, .46, z+1.62), (x, .43, z+1.54), (x, .46, z+1.48)], .006, 'arg', 4, 2); (lisr([(x, .46, z+1.50), (x+.01, .46, z+1.25), (x-.01, .46, z+.98), (x, .46, z+.80)], [.025, .085, .10, .03], ('via3', 'via1')[(j+i) % 2], F3(11, 8, 5), 4) if (j+i) % 3 else [boule(x+.0, .46, z+1.42-.10*q, .038, 'via2', (1, 1, 1.5), F3(8, 6, 4), F3(6, 5, 3)) for q in range(5)])
def f_viande(L, y, h): pan(.05, L-.05, 0, h, y-.005, 'fais', 1.); tube([(.2, y-.25, 2.35), (L-.2, y-.25, 2.35)], .018, 'arg', 6, L=9); [(lisr([(x, y-.25, 2.35), (x, y-.25, 2.2)], .008, 'arg', 4, 1), lisr([(x, y-.25, 2.24), (x+.02, y-.27, 1.9), (x-.02, y-.25, 1.45), (x, y-.25, 1.15)], [.04, .14, .17, .05], ('via3', 'via1', 'via2')[j % 3], F3(12, 8, 5), 4)) for j, x in enumerate(pas(.2, L-.2, .46))]; comptoir(.4, L-.4, y-.85, 'mbl', 'acr')
def v_reliure(i, a, b, z):   # le relieur : la presse à vis, les peaux roulées, les reliures dorées
    x = (a+b)/2; [lz(x+s*.22-.03, x+s*.22+.03, .34, .50, z, z+.62, 'ac3', .012) for s in S2]; lz(x-.28, x+.28, .32, .52, z, z+.07, 'ac3', .012); lz(x-.28, x+.28, .34, .50, z+.56, z+.66, 'ac3', .012); lz(x-.18, x+.18, .33, .51, z+.24, z+.29, 'ac', .01); tube([(x, .42, z+.28), (x, .42, z+.84)], .022, 'fer', F3(9, 6, 5), L=9); tube([(x-.16, .42, z+.82), (x+.16, .42, z+.82)], .014, 'lai', 6, L=9); [boule(x+s*.17, .42, z+.82, .024, 'lai', nu=7, nv=5) for s in S2]; [lz(x-.12, x+.12, .34, .50, z+.07+.042*q, z+.108+.042*q, ('bdx', 'vt2', 'cui', 'bl2')[q], .006) for q in range(4)]
    [livre_p(q, .17, z, j*3+i, .15, .22) for j, q in enumerate(pas(a+.02, b-.02, .22))]; [tube([(a+.04, .58, z+1.0+.09*q), (b-.04, .60, z+1.0+.09*q)], .036, ('cui', 'bdx', 'vt2', 'cu2', 'bl2', 'or2')[(q+i) % 6], F3(9, 6, 5), L=9) for q in range(6)]
def pendant(k):   # l'enseigne d'or au bout de sa potence : l'emblème du métier ; perpendiculaire au mur, sur le côté droit de la travée
    x = 1.48; z = 3.55; tube([(x, .0, z), (x, -1.12, z)], .016, 'fonte', 6, L=9); LOIN or (lisr([(x, -.02, z-.62), (x, -.30, z-.50), (x, -.52, z-.20), (x, -.62, z-.02)], .013, 'fonte', 5, 5), tube([(x, -.22+q[0], z-.22+q[1]) for q in ((.12*(1-.7*t/12)*math.cos(t*.9), .12*(1-.7*t/12)*math.sin(t*.9)) for t in range(13))], .009, 'fonte', 4, L=9), boule(x, -1.14, z, .032, 'dore', nu=8, nv=6)); y = -.80; [tube([(x, y+s*.12, z), (x, y+s*.10, z-.16)], .005, 'fonte', 4, L=9) for s in S2]; z -= .18; m = 'dore'; e = lambda *P, r=.02, k=4: lisr([(x, y+a, z+b) for a, b in P], r, m, F3(8, 6, 4), k)
    if k == 'pain': e((-.10, -.32), (-.16, -.12), (0, -.10), (.05, -.24), (-.10, -.36), r=.030); e((.10, -.32), (.16, -.12), (0, -.10), (-.05, -.24), (.10, -.36), r=.030)
    elif k == 'creme': pot_lait(x, y, z-.42, .42)
    elif k == 'vins': grappe(x, y, z-.06, 5, 'dore'); e((0, 0), (.02, -.06), r=.012); [feuille((x, y, z-.05), (0, s, -.1), .15, .12, m) for s in S2]
    elif k == 'cafe': tour_x(x, y, z-.34, [(.05, 0), (.10, .03), (.115, .16), (.12, .17)], m, F3(16, 10, 6)); lathe(x, y, z-.36, [(.06, 0), (.17, .025)], m, F3(16, 10, 6), L=9); e((.11, -.20), (.18, -.22), (.16, -.30), (.10, -.30), r=.013)
    elif k == 'ebene': [lz(x-.03, x+.03, y-.16, y-.12, z-.42, z-.02, m), lz(x-.03, x+.03, y-.16, y+.14, z-.24, z-.20, m), lz(x-.03, x+.03, y+.10, y+.14, z-.42, z-.22, m), lz(x-.025, x+.025, y-.17, y-.11, z-.06, z-.0, m)]
    elif k in ('livres', 'relie'): lz(x-.045, x+.045, y-.14, y+.14, z-.40, z, 'bdx' if k == 'relie' else 'vt', .012); lz(x-.038, x+.038, y-.12, y+.15, z-.38, z-.02, 'ivo', .004); [lz(x+s*.046-.002, x+s*.046+.002, y-.10, y+.10, z-.36+.0, z-.04, m, .002) for s in S2]
    elif k == 'ruban': [e((0, -.12), (s*.16, .0), (s*.20, -.14), (0, -.13), r=.026) for s in S2]; [e((0, -.13), (s*.05, -.26), (s*.12, -.40), r=.022) for s in S2]; boule(x, y, z-.12, .04, m, nu=9, nv=6)
    elif k == 'horl':
        with G.at(x, y, z-.24, rz=pi/2): [lathe_y0(0, s*.05 if s < 0 else .05, 0, [(.19, 0), (.19, .02), (.165, .03), (.16, .0)], m) for s in S2]; lathe_y0(0, .04, 0, [(.16, 0), (.16, .082), (0, .083)], 'ivo'); [lz(a, b, -.05, -.044, c, d, 'no') for a, b, c, d in ((-.006, .006, 0, .12), (0, .08, -.006, .006))]; [bt(.135*math.cos(t)-.005, .135*math.cos(t)+.005, -.049, -.044, .135*math.sin(t)-.012, .135*math.sin(t)+.012, 'no') for t in np.arange(12)*pi/6]
        tour_x(x, y, z-.05, [(.05, 0), (.05, .03), (0, .05)], m, 8)
    elif k == 'broc': vase(x, y, z-.46, .46, 0); 
    elif k == 'epice': [lathe(x, y, z-.42, [(.10, 0), (.105, .06), (.012, .42)], 'fro2', F3(14, 9, 6), L=9), lathe(x, y, z-.42, [(.107, .0), (.109, .10), (.09, .11)], 'emb', F3(14, 9, 6), L=9, ferme=False)]
    elif k == 'chap': tour_x(x, y, z-.34, [(.21, .02), (.20, 0), (.12, .015), (.115, .05), (.125, .27), (.12, .28), (0, .285)], 'no', F3(20, 12, 7)); tour_x(x, y, z-.322, [(.121, 0), (.124, .05)], 'acr', F3(20, 12, 7))
    elif k == 'viande': boule(x, y, z-.22, .11, m, (.8, 1, 1.35), F3(14, 9, 6), F3(9, 6, 4)); boule(x, y, z-.36, .075, m, (.9, 1, .8), 10, 6); [(e((s*.09, -.13), (s*.20, -.10), (s*.22, .02), r=[.028, .022, .004]), boule(x, y+s*.13, z-.17, .045, m, (.4, 1.2, .7), 8, 5)) for s in S2]
def livre_p(x, y, z, k, w=.15, h=.22, *_):   # le livre relié, debout : le cuir, les nerfs, le cadre et le fleuron dorés
    c = ('bdx', 'vt2', 'cui', 'bl2', 'cu2', 'bd2')[k % 6]
    with G.at(x, y, z, 0, -.16): lz(-w/2, w/2, 0, .035, 0, h, c, .004); LOIN or (cadre(-w/2+.012, w/2-.012, .014, h-.014, 'or1', 0, .003, .005), lathe_y0(0, 0, h*.52, [(.026, .001), (.022, -.003), (.010, -.004), (0, -.006)], 'or1'), lz(-w*.26, w*.26, -.003, .001, h*.76, h*.80, 'or1', .001), lz(-w/2+.004, w/2-.002, .006, .029, h-.003, h+.002, 'fro2', .001))
MURS = dict(cafe='papc', relie='papv', ruban='papb', horl='papv', broc='papr', livres='papv', chap='papb', ebene='papr', vins='boi_', epice='papc')
def boutique(k, nom, m, m2, vit, fond, sol='par', lt='or1', mur='crm', soc=None, hl=.24, seuil=1):
    hl = min(.24, 2.55/(len(nom)*.86)); mur = MURS.get(k, mur) if MURS.get(k) != 'boi_' else 'ch2'
    pc('b_'+k); LAMPES['b_'+k] = []
    with G.at(-LB/2, 0, 0): devanture(LB, HB2, nom, m, m2, lt, 3, seuil, soc, mur, vit, fond, sol, 1.9, SR, .55, hl)
    pc('m_e'+k); pendant(k)
BOUTIQUES = (('pain', 'BOULANGERIE', 'bdx', 'bd2', v_pain, f_pain, 'mbl'), ('creme', 'CRÈMERIE', 'ble', 'bl2', v_creme, f_creme, 'mbl'), ('vins', 'VINS · CHARBONS', 'no', 'acr', v_vins, f_vins), ('cafe', 'CAFÉ DES VOSGES', 'vt', 'vt2', v_cafe, f_cafe), ('ebene', 'ÉBÉNISTE', 'ac3', 'ac', v_meuble, f_meuble), ('relie', 'RELIURE · DORURE', 'bd2', 'bdx', v_reliure, f_albums), ('ruban', 'PASSEMENTERIE', 'bl2', 'ble', v_laine, f_laine),
    ('horl', 'HORLOGERIE', 'no2', 'no', v_horl, f_horl), ('broc', 'ANTIQUITÉS', 'ac2', 'ac3', v_antiq, f_antiq), ('livres', 'LIBRAIRIE ANCIENNE', 'vt2', 'vt', v_livres, f_albums), ('epice', 'ÉPICERIE', 'ac', 'ac2', v_conf, f_conf), ('chap', 'CHAPELLERIE', 'no', 'no2', v_chap, f_chap), ('viande', 'BOUCHERIE', 'acr', 'ac4', v_viande, f_viande, 'mbl'))
def porte_c(k, plaque=None, nom=None, m='pt1', m2='pt2'):   # la porte cochère sous la galerie : le chêne à panneaux, le cintre vitré, la plaque de cuivre
    pc('dp_'+k); w = 1.12; zt = 2.75; [pile_(*sorted((s*w, s*1.7)), 3.5, -.02, .14) for s in S2]; pan(-1.7, 1.7, zt+.30, 3.55, .0, 'pav', 1.); T = np.linspace(0, pi, F3(15, 11, 7)); lz(-w-.1, w+.1, -.10, .14, zt, zt+.16, 'pv3', .02); lz(-w, w, .0, .14, zt+.16, 3.5, 'noirv')
    [tube([(0, -.02, zt+.17), (w*.95*math.cos(t), -.02, zt+.17+.68*math.sin(t))], .012, 'fonte', 5, L=9) for t in np.linspace(.0, pi, F3(9, 7, 5))]; tube([(w*.95*math.cos(t), -.02, zt+.17+.68*math.sin(t)) for t in T], .022, 'dore' if not LOIN else 'fonte', 5, L=9); tube([(w*.5*math.cos(t), -.02, zt+.17+.36*math.sin(t)) for t in T], .010, 'fonte', 5, L=9)
    for s in S2:
        lz(*sorted((s*.008, s*w)), .03, .12, 0, zt, m, .01)
        for z0, z1 in ((.16, .85), (1.0, 1.55), (1.7, zt-.12)): lz(*sorted((s*.14, s*(w-.12))), .0, .04, z0, z1, m2, .022); LOIN or lz(*sorted((s*.24, s*(w-.22))), -.018, .01, z0+.10, z1-.10, m, .02)
        LOIN or (lathe_y0(s*.09, .03, 1.28, [(.045, 0), (.045, .01), (.02, .02), (.02, .04), (.04, .055), (.035, .085), (0, .09)], 'lai'), boule(s*(w*.55), -.02, zt-.42, .07, m2, (1, .5, 1.2), 9, 6))
    lz(-w-.05, w+.05, -.30, .1, 0, .10, 'soc', .02)
    if not LOIN: tube([(w*.55+.05*math.cos(t), -.055, 1.62+.05*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .010, 'lai', 6, L=9)
    if plaque: lz(-1.62, -1.20, -.055, -.03, 1.45, 1.80, 'lai', .008); LOIN or [lettres(t, -1.41, -.055, 1.70-.085*q, .042, .004, 'no', SR, 1, 9) for q, t in enumerate(plaque)]
    if nom: lz(-1.5, 1.5, -.05, .0, 3.52, 3.80, 'no', .01); LOIN or cadre(-1.47, 1.47, 3.545, 3.775, 'or1', -.05, .012, .02); lettres(nom, 0, -.05, 3.585, .15, .012, 'or1', SR, 1.05, 9)
def panonceau():   # les panonceaux dorés du notaire
    for s in S2:
        with G.at(s*1.45, -.10, 2.4): lathe_y0(0, 0, 0, [(.20, -.03), (.20, .02), (.17, .04), (.16, .015), (0, .02)], 'dore'); lettres('RF', 0, -.022, -.06, .13, .012, 'or2', SR, 1, 9)
def boutiques_v():
    global GLACES
    for i, b in enumerate(BOUTIQUES):
        GLACES = {'v_gl': 'verre_dev', 'v_glo': 'lum_dev'} if i == 0 else {}; k, nom, m, m2, v, f, *r = b; boutique(k, nom, m, m2, v, f, *r)
    GLACES = {}; porte_c('not', ('ÉTUDE', 'NOTAIRE', '1er étage'), 'NOTAIRE'); panonceau(); porte_c('med', ('DOCTEUR', 'MÉDECIN', '2e étage'), None, 'fv', 'vt2'); porte_c('aca', ('ACADÉMIE', "D'ARCHI-", 'TECTURE'), "ACADÉMIE D'ARCHITECTURE")
    porte_c('hugo', None, None, 'pt1', 'pt2'); lz(-.95, .95, -.06, .0, 3.52, 3.98, 'emb', .01); LOIN or (cadre(-.92, .92, 3.55, 3.95, 'bla', -.06, .008, .018), lettres('MAISON DE', 0, -.06, 3.80, .085, .006, 'bla', SR, 1.1, 9), lettres('VICTOR HUGO', 0, -.06, 3.61, .135, .006, 'bla', SR, 1.05, 9))
    lz(1.22, 1.62, -.05, -.02, 2.2, 2.52, 'emb', .008); LOIN or (cadre(1.235, 1.605, 2.215, 2.505, 'emv', -.05, .006, .016), lettres('6', 1.42, -.05, 2.26, .19, .006, 'bla', SR, 1, 9))
    pc('m_pla'); lz(-.95, .95, -.05, .0, 0, .95, 'mbl', .015); LOIN or (cadre(-.90, .90, .05, .90, 'pfo2', -.05, .01, .02), [lettres(t, 0, -.05, z, h, .006, 'no', SR, 1, 9) for t, z, h in (('VICTOR HUGO', .62, .15), ('A HABITÉ CETTE MAISON', .42, .08), ('DE 1832 À 1848', .22, .09))], [boule(sx*.86, -.055, .475+sz*.40, .02, 'lai', nu=7, nv=5) for sx in S2 for sz in S2])
# ------------------------------------------------------------------ le square
def nuee(P, D, e, ms, seed, larg=.55, plie=.30):   # une nuée de feuilles d'un seul bloc : P les points, D vers où elles regardent
    R = np.random.default_rng(seed); n = len(P); D = D+R.normal(0, .42, (n, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; u = np.cross(D, R.normal(0, 1, (n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(D, u); k = (e*R.uniform(.7, 1.3, n))[:, None]; c = R.integers(0, len(ms), n)
    for j, m in enumerate(ms):
        q = c == j; p, uu, vv, dd, kk = P[q], u[q]*larg, v[q], D[q], k[q]; i = np.arange(q.sum())*4; q.any() and G.add(np.stack([p-vv*kk, p+uu*kk+dd*kk*plie, p+vv*kk*1.1, p-uu*kk+dd*kk*plie], 1).reshape(-1, 3), [np.stack([i, i+1, i+2, i+3], 1)], m, L=9, ang=10)
def surf_boite(R, n, x, y, z0, z1, bouts=0):   # des points sur la peau d'une boîte
    f = np.array([4*x*(z1-z0), 4*x*(z1-z0), 4*y*(z1-z0)*bouts*2, 4*x*y*1.3, 4*x*y*.6]); q = R.choice(5, n, p=f/f.sum()); a, b = R.uniform(-1, 1, n), R.uniform(0, 1, n); P = np.empty((n, 3)); D = np.empty((n, 3)); B = R.normal(0, .06, n)
    for k, (p, d) in enumerate(((lambda a, b: np.c_[a*x, 0*a-y, z0+b*(z1-z0)], (0, -1, .25)), (lambda a, b: np.c_[a*x, 0*a+y, z0+b*(z1-z0)], (0, 1, .25)), (lambda a, b: np.c_[0*a+x, a*y, z0+b*(z1-z0)], (1, 0, .2)), (lambda a, b: np.c_[a*x, (b*2-1)*y, 0*a+z1], (0, 0, 1)), (lambda a, b: np.c_[a*x, (b*2-1)*y, 0*a+z0], (0, 0, -1)))): w = q == k; P[w] = p(a[w], b[w]); D[w] = d
    if bouts: w = np.flatnonzero(q == 2)[::2]; P[w, 0] *= -1; D[w, 0] *= -1
    bo = .16*np.sin(P[:, 0]*pi*1.5)*np.sin(P[:, 2]*2.1+P[:, 1]); return P+D*(B+bo)[:, None], D
def tronc(x, y, h, r, seed, m='ec'):
    R = np.random.default_rng(seed); n = F3(12, 8, 5); Z = np.linspace(0, h, F3(9, 6, 3)); nappe([[(x+(r*(1+.7*math.exp(-z*5)-.18*z/h)*(1+.07*math.sin(5*a+z*2)+.05*math.sin(9*a-z*3)))*math.cos(a)+.05*math.sin(z*1.3+seed), y+(r*(1+.7*math.exp(-z*5)-.18*z/h)*(1+.07*math.sin(5*a+z*2)))*math.sin(a), z) for a in np.arange(n)*2*pi/n] for z in Z], m, ferme=True, vers='d', L=9)
    LOIN or [lisr([(x+.05*math.sin(h*1.3+seed), y, h-.1), (x+math.cos(a)*.45, y+math.sin(a)*.4, h+.55), (x+math.cos(a)*.95, y+math.sin(a)*.8, h+1.3)], [r*.6, r*.4, r*.2], m, 7, 3) for a in np.arange(5)*1.257+R.random()*2]
def tilleul():   # quatre mètres du rideau de tilleuls taillés : deux troncs, le mur de feuilles ; le dessus et les flancs feuille à feuille
    for v in range(3):   # (le troisième : les deux bouts habillés de feuilles, pour les allées)
        pc(f'm_til{v}'); R = np.random.default_rng(40+v); tronc(-1+.1*v, -.62, 3.1, .15, 1+v*3); tronc(1-.12*v, .66, 3.1, .16, 2+v*3, 'ec2'); bx(-2.02, 2.02, -1.35, 1.35, 3.10, 6.95, 'tf', .12, 1.2 if not LOIN else 9)
        if LOIN: P, D = surf_boite(R, 420+140*(v == 2), 2, 1.55, 2.98, 7.15, v == 2); nuee(P, D, .30, ('t1', 't2', 't3', 't4'), 3+v, .75)
        else: P, D = surf_boite(R, F3(3600, 1500, 0)*(4 if v == 2 else 3)//3, 2, 1.55, 2.98, 7.15, v == 2); nuee(P, D, .115 if not MOB else .17, ('t1', 't2', 't3', 't4', 't5', 't2'), 3+v, .62)
def ifs():
    pc('m_if'); H, r = 3.1, .82; R = np.random.default_rng(8); lathe(0, 0, 0, [(r*.75, .05), (r*.8, .3), (r*.42, H*.55), (.05, H*.93), (0, H*.95)], 'i3', F3(18, 11, 7), L=9); n = F3(2400, 1000, 260); t = 1-np.sqrt(R.random(n)); a = R.uniform(0, 2*pi, n); q = r*(1-t)*(1+.05*np.sin(a*3+t*9)); P = np.c_[q*np.cos(a), q*np.sin(a), .12+t*(H-.1)]; nuee(P, np.c_[np.cos(a), np.sin(a), .35+0*a], .055 if not LOIN and not MOB else .085 if not LOIN else .15, ('i1', 'i2', 'i1', 'i3'), 5, .38)
    lathe(0, 0, 0, [(.14, 0), (.10, .3)], 'ec', 8, L=9)
def banc_v():   # le banc de 1900 : les lattes de bois, les trois pieds de fonte à volutes
    pc('m_banc'); L_ = 1.9; [lz(-L_/2, L_/2, y-.032, y+.032, .425, .455, 'bbr', .010) for y in np.linspace(-.20, .20, 5)]
    for q in range(4): z = .56+.11*q; y = .25+.035*q; lz(-L_/2, L_/2, y-.014, y+.014, z-.036, z+.036, 'bbr' if q % 2 else 'bbr2', .008)
    for x in (-.78, 0, .78): lisr([(x, -.27, 0), (x, -.22, .16), (x, -.24, .36), (x, -.20, .41), (x, .18, .41), (x, .25, .5), (x, .37, .95)], [.028, .02, .022, .022, .022, .02, .016], 'fonte', F3(7, 5, 4), 3); lisr([(x, .30, 0), (x, .20, .18), (x, .20, .40)], [.028, .02, .02], 'fonte', F3(7, 5, 4), 3); LOIN or (volute(x, -.12, .27, .09, m='fonte', e=.04), volute(x, .10, .27, .09, m='fonte', e=.04, sens=1), tube([(x, -.20, .10), (x, .22, .10)], .012, 'fonte', 5, L=9))
    LOIN or [(lisr([(x, .22, .62), (x, .0, .68), (x, -.20, .64), (x, -.23, .55), (x, -.17, .52)], .014, 'fonte', 6, 4)) for x in (-.93, .93)]
def bec():   # le bec de gaz : le fût à feuilles, l'échelle, la lanterne à quatre pans et sa couronne
    pc('m_bec'); n = F3(20, 12, 7); lathe(0, 0, 0, [(.27, 0), (.27, .10), (.22, .14), (.22, .20), (.18, .26), (.17, .60), (.19, .64), (.19, .70), (.12, .80), (.10, 1.0), (.115, 1.04), (.10, 1.08), (.075, 1.3), (.062, 3.05), (.09, 3.09), (.09, 3.14), (.06, 3.20), (.05, 3.38), (.085, 3.46), (.10, 3.60), (0, 3.62)], 'fv', n, L=9)
    LOIN or ([tube([(.115*math.cos(a), .115*math.sin(a), .85), (.072*math.cos(a), .072*math.sin(a), 1.5), (.064*math.cos(a), .064*math.sin(a), 2.9)], [.012, .010, .008], 'fv', 4, L=9) for a in np.arange(10)*pi/5], [acanthe(0, 0, 0, 0, 0)] if 0 else [])
    if not LOIN:
        for q in range(4):
            with G.at(rz=q*pi/2): acanthe(0, -.155, .28, .34, .20, 'fv'); lisr([(0, -.06, 3.18), (0, -.20, 3.24), (0, -.22, 3.40), (0, -.10, 3.46)], [.014, .016, .012, .008], 'fv', 6, 4)
    [tube([(s*.05, 0, 3.0), (s*.42, 0, 3.0)], .014, 'fv', 6, L=9) for s in S2]; [boule(s*.43, 0, 3.0, .025, 'fv', nu=7, nv=5) for s in S2]
    z = 3.66; c = lambda r, i: (r*math.cos(i*pi/2+pi/4), r*math.sin(i*pi/2+pi/4)); lathe(0, 0, z-.03, [(.06, 0), (.15, .02), (.15, .05)], 'fv', F3(12, 8, 6), L=9)
    for i in range(4): tube([(*c(.16, i), z), (*c(.30, i), z+.52)], .013, 'fv', 5, L=9); tube([(*c(.30, i), z+.52), (*c(.30, i+1), z+.52)], .016, 'fv', 5, L=9); G.add([(*c(.33, i), z+.53), (*c(.33, i+1), z+.53), (*c(.12, i+1), z+.74), (*c(.12, i), z+.74)], [np.array([[0, 1, 2, 3]])], 'fv', L=9, dehors=False); LOIN or (boule(*c(.34, i), z+.57, .025, 'dore', (1, 1, 1.6), 7, 5), tube([(*c(.16, i), z+.02), (*c(.16, i+1), z+.02)], .012, 'fv', 5, L=9))
    lathe(0, 0, z+.72, [(.13, 0), (.14, .05), (.09, .09), (.10, .15), (.05, .19), (.02, .28), (0, .34)], 'fv', F3(12, 8, 6), L=9); tube([(0, 0, z), (0, 0, z+.20)], .012, 'lai', 5, L=9)
    pc('verre_bec'); [G.add([(*c(.155, i), z+.01), (*c(.155, i+1), z+.01), (*c(.295, i+1), z+.51), (*c(.295, i), z+.51)], [np.array([[0, 1, 2, 3]])], 'mir', L=9) for i in range(4)]
def grille_v():   # deux mètres de la grille du square : les barreaux, les lances dorées, la lisse à cercles ; un montant tous les deux mètres
    pc('grille'); lz(-1, 1, -.10, .10, 0, .22, 'pv2', .02); [lz(-1, 1, -.022, .022, z, z+.045, 'fonte', .006) for z in (.34, .56, 1.72, 1.94)]; n = 12
    for i in range(n):
        x = -1+(i+.5)*2/n; r = F3(6, 4, 3); tube([(x, 0, .22), (x, 0, 2.14)], .013, 'fonte', r, L=9)
        if not LOIN: lathe(x, 0, 2.12, [(.020, 0), (.030, .03), (.016, .06), (.034, .12), (.018, .20), (0, .28)], 'dore', 6, L=9); tube([(x+1/n+.05*math.cos(t), 0, 1.855+.05*math.sin(t)) for t in np.linspace(0, 2*pi, 10)], .008, 'fonte', 4, L=9); i % 2 == 0 and [lisr([(x+1/n+s*.0, 0, .40), (x+1/n+s*.055, 0, .47), (x+1/n, 0, .54)], .007, 'fonte', 4, 3) for s in S2]
        else: G.add([(x-.03, 0, 2.2), (x+.03, 0, 2.2), (x, 0, 2.4)], [np.array([[0, 1, 2]])], 'dore', L=9)
    lz(.97, 1.03, -.035, .035, 0, 2.3, 'fonte', .008); lathe(1., 0, 2.3, [(.05, 0), (.06, .03), (.03, .07), (.065, .14), (.03, .24), (0, .34)], 'dore', F3(9, 6, 4), L=9)
    if not LOIN: lisr([(1, .03, 1.7), (1, .30, 1.1), (1, .42, .25)], .016, 'fonte', 5, 4)
def porte_g():   # un pilier de la porte du square et son vantail ouvert
    pc('m_pil'); bx(-.24, .24, -.24, .24, 0, .34, 'pv2', .03); bx(-.19, .19, -.19, .19, .34, 2.75, 'pv', .02); LOIN or [bx(-.21, .21, -.21, .21, z, z+.08, 'pv3', .015) for z in (.9, 1.6, 2.3)]; bx(-.27, .27, -.27, .27, 2.75, 2.92, 'pv3', .03); lathe(0, 0, 2.92, [(.16, 0), (.10, .06), (.12, .12), (.22, .26), (.24, .36), (.17, .42), (.10, .46), (.05, .58), (.08, .66), (0, .78)], 'pv3', F3(18, 11, 7), L=9)
    if not LOIN: [lisr([(.22*math.cos(a), .22*math.sin(a), 3.24), (.28*math.cos(a+.3), .28*math.sin(a+.3), 3.16), (.23*math.cos(a+.7), .23*math.sin(a+.7), 3.24)], .018, 'pv3', 5, 3) for a in np.arange(8)*pi/4]
def arceau_():   # un mètre de bordure de pelouse : trois arceaux entrelacés
    pc('arceau'); [tube([(x+.21*math.cos(t), 0, max(0, .10+.24*math.sin(t))) if 0 < t < pi else (x+.21*math.cos(t), 0, 0) for t in np.linspace(0, pi, F3(11, 8, 6))], .009, 'fonte', F3(5, 4, 3), L=9) for x in ((-.375, -.125, .125, .375) if not LOIN else (-.25, .25))]
def fontaine():   # d'après les quatre fontaines de Cortot (1825) : le bassin rond, le pied sculpté, la grande vasque aux seize lions, la petite, le jet
    pc('m_font'); n = F3(64, 36, 20); m = 'pfo'; ann = lambda P, z, mm=m: lathe(0, 0, z, P, mm, n, L=9, ferme=False)
    ann([(4.62, 0), (4.62, .10), (4.50, .12), (4.50, .16), (4.40, .20), (4.34, .44), (4.44, .50), (4.50, .58), (4.46, .68), (4.30, .72), (4.02, .72), (3.94, .68), (3.92, .30), (3.6, .22), (0, .20)], 0)
    r = F3(40, 24, 12); z = .2; lathe(0, 0, z, [(1.05, 0), (1.05, .34), (.98, .40), (.80, .44), (.78, .52)], m, 8, L=9); lathe(0, 0, .72, [(.72, 0), (.74, .06), (.60, .12), (.50, .24), (.46, .70), (.52, .92), (.62, 1.02), (.62, 1.10), (.50, 1.16)], 'pfo', r, L=9)
    lathe(0, 0, 1.86, [(.42, 0), (.70, .08), (1.20, .24), (1.52, .42), (1.62, .50), (1.68, .56), (1.66, .62), (1.58, .64), (1.50, .58), (1.0, .42), (.3, .38)], m, F3(56, 32, 16), L=9); lathe(0, 0, 2.2, [(.34, 0), (.36, .10), (.24, .18), (.18, .32), (.17, .62), (.23, .74), (.30, .80), (.22, .86)], m, r, L=9)
    lathe(0, 0, 3.02, [(.18, 0), (.44, .10), (.74, .28), (.86, .40), (.90, .46), (.88, .52), (.80, .52), (.5, .40), (.1, .36)], m, F3(40, 24, 12), L=9); lathe(0, 0, 3.4, [(.16, 0), (.18, .08), (.09, .14), (.08, .32), (.16, .44), (.17, .52), (.10, .58), (.05, .66), (.04, .74)], m, F3(20, 12, 7), L=9)
    if LOIN: return
    for i in range(16):   # les têtes de lion au bord de la grande vasque
        with G.at(0, 0, 2.38, rz=i*pi/8): y = -1.63; boule(0, y, 0, .095, 'pfo2', (1.05, .75, 1.15), 10, 7); boule(0, y-.085, -.025, .048, 'pfo2', (1.1, 1, .8), 8, 5); [boule(s*.035, y-.07, .03, .013, 'pfo', nu=6, nv=4) for s in S2]; [boule(s*.075, y-.01, .085, .024, 'pfo2', nu=6, nv=4) for s in S2]; [lisr([(s*.05, y-.02, .10), (s*.13, y+.0, .02), (s*.10, y-.01, -.11)], [.03, .036, .01], m, 5, 3) for s in S2]
    for i in range(24):   # les godrons sous la vasque
        with G.at(0, 0, 1.86, rz=i*pi/12): lisr([(0, -.60, .02), (0, -1.05, .15), (0, -1.42, .33), (0, -1.55, .44)], [.03, .065, .08, .03], m, 6, 3)
    for i in range(16):
        with G.at(0, 0, 3.02, rz=i*pi/8): lisr([(0, -.34, .04), (0, -.62, .18), (0, -.80, .33)], [.02, .05, .02], m, 6, 3)
    for i in range(8):   # le pied : les feuilles d'eau, les dauphins aux angles
        with G.at(0, 0, 0, rz=i*pi/4+pi/8): acanthe(0, -.50, .86, .62, .36, m); acanthe(0, -.50, 1.66, .24, .34, m); LOIN or lys(0, -.98, .28, .26, 'pfo2')
    for i in range(4):
        with G.at(0, 0, 0, rz=i*pi/2+pi/4): lisr([(0, -1.05, .95), (0, -.92, 1.10), (0, -.72, 1.02), (0, -.62, 1.30), (0, -.70, 1.62), (0, -.60, 1.78)], [.10, .14, .13, .10, .06, .02], 'pfo2', 9, 5); boule(0, -1.10, .92, .13, 'pfo2', (.9, 1.2, .9), 11, 8); [boule(s*.075, -1.14, 1.0, .026, m, nu=6, nv=4) for s in S2]; lisr([(-.10, -1.20, .86), (0, -1.27, .84), (.10, -1.20, .86)], .022, m, 5, 3); [feuille((s*.03, -.62, 1.74), (s*.8, -.3, .6), .24, .12, 'pfo2') for s in S2]; [feuille((s*.10, -.88, 1.08), (s*.9, .2, .2), .20, .10, 'pfo2') for s in S2]
def massif():   # un mètre de fleurs : géraniums, sauges, pâquerettes, au pied de la statue
    pc('m_mas'); R = np.random.default_rng(12); n = F3(620, 280, 60); P = np.c_[R.uniform(-.5, .5, n), R.uniform(-.32, .32, n), .05+R.random(n)*.26]; nuee(P, np.c_[P[:, :2]*1.2, .8+0*P[:, 0]], .055 if not LOIN else .13, ('t2', 't4', 'i2', 't1'), 6, .6); q = F3(46, 26, 10); [([boule(x+R.normal(0, .02), y+R.normal(0, .02), z+R.normal(0, .015), .022 if not LOIN else .05, c, nu=F3(6, 5, 4), nv=F3(4, 3, 3)) for _ in range(F3(5, 3, 1))]) for x, y, z, c in zip(R.uniform(-.48, .48, q), R.uniform(-.28, .28, q), R.uniform(.28, .40, q), R.choice(['via1', 'ros', 'bla', 'org', 'acr', 'mau'], q))]
def etal():   # l'étal du libraire, sous les arcades : la table, les livres, l'enseigne « Livres anciens »
    pc('m_etal'); [lathe(sx*.98, sy*.32, 0, [(.045, 0), (.05, .06), (.03, .12), (.045, .40), (.032, .62), (.05, .70)], 'ac3', F3(10, 7, 5), L=9) for sx in S2 for sy in S2]; lz(-1.1, 1.1, -.42, .42, .70, .76, 'ac', .014); lz(-1.04, 1.04, -.38, .38, .60, .70, 'ac3', .01); LOIN or profil([(-.9, .61), (.9, .61), (.9, .69), (-.9, .69)], [(0, .38), (0, .395), (.015, .40), (.03, .385)], 'ac2', L=9)
    R = np.random.default_rng(4); ms = [f'l{i}' for i in range(10)]
    for q in range(F3(9, 9, 5)):
        x = -.92+q*.23; h = .76
        if q == 4: continue   # (la place des Misérables, au milieu)
        for k in range(R.integers(2, 6)): e = R.uniform(.03, .055); a = R.normal(0, .12); m = ms[R.integers(10)]
        for k in range(2+q % 4):
            e = R.uniform(.03, .055); m = ms[R.integers(10)]
            with G.at(x, .16, h, rz=R.normal(0, .14)): lz(-.095, .095, -.135, .135, 0, e, m, .004); lz(-.088, .100, -.128, .128, .005, e-.005, 'ivo', .002)
            h += e
        with G.at(x, -.20, .76, rz=R.normal(0, .1), rx=-.0): m = ms[(q*3+1) % 10]; lz(-.09, .09, -.13, .13, 0, .035, m, .004); lz(-.083, .095, -.123, .123, .004, .031, 'ivo', .002); LOIN or (cadre(-.07, .07, -.10, .10, 'or1', 0, .001, .006) if 0 else [bt(-.05, .05, -.06+w, -.052+w, .035, .037, 'or1') for w in (0, .04, .12)])
    [tube([(s*1.06, .36, .76), (s*1.06, .36, 2.36)], .022, 'ac3', F3(8, 6, 4), L=9) for s in S2]; lz(-1.12, 1.12, .33, .39, 2.02, 2.40, 'vt', .014); cadre(-1.08, 1.08, 2.06, 2.36, 'or1', .33, .012, .02); lettres('LIVRES ANCIENS', 0, .33, 2.13, .16, .012, 'or1', SR, 1.05, 9)
def place(): arcade(); voute(); lanterne_(); dos(); etage(); chaine_(); toits(); royal(); passage(); angle(); boutiques_v(); tilleul(); ifs(); banc_v(); bec(); grille_v(); porte_g(); arceau_(); fontaine(); massif(); etal()
def mur_f(y, z0=0, z1=6, x=6): return ([(-x, y, z0), (x, y, z0), (x, y, z1), (-x, y, z1)], [(0, 1, 2, 3)])
def dalle_f(y0, y1, z, x=6): return ([(-x, y0, z), (x, y0, z), (x, y1, z), (-x, y1, z)], [(0, 1, 2, 3)])
if __name__ == '__main__' and os.path.basename(sys.argv[0]) == 'vosges.py':
    tout = preparer(place); tout(False); tout(True); [G.objs.pop(n) for n in list(G.objs) if not G.objs[n]]; U_ = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in U_]; print(len(MAT), 'matières')
    H_ = ('et', 'm_chn', 'toit', 'toitr', 'toitc', 'chem_'); VU_ = [n for n in G.objs if n.startswith(('verre', 'lum'))]; gal = [mur_f(4.05), dalle_f(.6, 4, 4.9), mur_f(.3, 4.7, 9)]
    ech = [([(a, .7, 0), (a, 4, 0), (a, 4, 6), (a, .7, 6)], [(0, 1, 2, 3)]) for a in ()]
    V_ = {'arc': gal[:2], 'vou': [mur_f(4.05), mur_f(.3, 4.72, 9)], 'dos_': [dalle_f(0, 4, 4.92), mur_f(.3, 4.7, 9)], 'm_lan': [([(-6, -2, 4.9), (6, -2, 4.9), (6, 2, 4.9), (-6, 2, 4.9)], [(0, 1, 2, 3)])], 'et': [mur_f(.6, 0, 14)], 'm_chn': [mur_f(.03, 0, 14)], 'roi_': [mur_f(4.05, 0, 6, 9), dalle_f(.6, 4, 5.6, 9), mur_f(.7, 5.6, 18.3, 9)], 'pas_': [mur_f(.3, 5.5, 9, 9)]}
    V_.update({n: [dalle_f(-4, 0, 4.9), mur_f(-3.7, 4.7, 9), mur_f(.16)] for n in G.objs if n.startswith('dp_')}); V_['m_pla'] = [mur_f(.01, -3, 3)]
    finition('vosges', sols={n: None for n in H_+('m_lan', 'm_pla')}, vu=VU_, voisins=V_, r_l=.05, clair=.10)

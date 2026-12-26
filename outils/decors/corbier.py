# La grande résidence du Corbier et ses boutiques : les balcons en caissons de mélèze, le bandeau de planches, les consoles de béton, les vitrines et tout ce qu'il y a dedans
#   python corbier.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/hauteville.py').read().split('\n# ---')[0])
BD = dict(tex='bardage', ech=1.7)
for n, c, k in (('bd', '#e9e2d8', BD), ('bdf', '#7a5138', BD), ('bds', '#4b2f20', BD), ('mel', '#6b4028', {}), ('melf', '#3d2417', {}), ('melc', '#a5713f', {}), ('pin', '#d6b07a', {}), ('pinf', '#b98a54', {}), ('beto', '#d9d5ca', dict(tex='taille', ech=1.4)), ('zinc_', '#8f969b', {}), ('tole', '#6d7378', {}), ('nr', '#17181a', {}), ('ac', '#c6cbd0', {}), ('blc', '#f4f2ec', {}), ('ecru', '#e4dac4', {}), ('cr_', '#f0e6d0', {}), ('platb', '#c9a27a', dict(tex='platelage', ech=1.96)), ('lampe_', '#fff2d2', {}), ('pl_ens', '#ffffff', dict(tex='corbierens', ech=1.)), ('pl_aff', '#ffffff', dict(tex='corbieraff', ech=1.)), ('toi_', '#ffffff', {}),
    ('fl1', '#e8317a', {}), ('fl2', '#17a6b8', {}), ('fl3', '#f2c21c', {}), ('fl4', '#6a3aa8', {}), ('fl5', '#ef6a1c', {}), ('fl6', '#2c9a4a', {}), ('fl7', '#1f4fa8', {}), ('fl8', '#c8242c', {}), ('fl9', '#22242c', {}), ('peau', '#e2b896', {}), ('peauc', '#d9d2c6', {}),
    ('fro', '#e6bd62', {}), ('froc', '#b57f3c', {}), ('froi', '#f3e2ac', {}), ('sau', '#7a2f25', {}), ('sauf', '#d8cbbb', {}), ('miel', '#d8901e', {}), ('vrt', '#2f5a34', {}), ('confi', '#8c1f3a', {}), ('choc', '#4a2616', {}), ('crem_', '#f6e8c8', {}), ('myrt', '#2e2a5c', {}), ('frai', '#c9253a', {}), ('pate', '#d79a50', {}), ('patec', '#eac07c', {}), ('gris1', '#8d9196', {}), ('verta', '#2a7a44', {}), ('fou', '#8a5e3c', {}), ('fouc', '#c79a6a', {}), ('nei', '#eef3f8', {})): mat(n, c, **k)
def lathe_y0(x, y, z, prof, m):
    with G.at(x, y, z, rx=pi/2): lathe(0, 0, 0, prof, m, F_(36, 18), L=9)
FL = [f'fl{i}' for i in range(1, 10)]; BAY, HE = 2.7, 2.8
def boite_(x0, x1, y0, y1, z0, z1, m, b=.006): lz(x0, x1, y0, y1, z0, z1, m, b, L=9)
def plan(x0, x1, z0, z1, y, m, uv, vers=(0, -1, 0)): u0, u1, v0, v1 = uv; G.add([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [np.array([[0, 1, 2, 3]])], m, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)], L=9)
def lames(x0, x1, y0, y1, z0, z1, m, n, jeu=.006, seed=3):   # des lames de bois debout, chacune un peu en retrait de sa voisine
    g = np.random.default_rng(seed); w = (x1-x0)/n
    for i in range(n): e = 0 if LOIN else g.uniform(0, .007); lz(x0+i*w+jeu/2, x0+(i+1)*w-jeu/2, y0+e, y1, z0+(0 if LOIN else g.uniform(0, .004)), z1, m, .004, L=9)
# ------------------------------------------------------------------ les balcons
def caisson(nom, prof):
    G.objet(N(nom)); w = BAY/2; p = prof
    for s in S2:   # les joues : des planches debout dans l'épaisseur, l'extérieur et l'intérieur
        if LOIN: lz(*sorted((s*w, s*(w-.12))), -p, 0, 0, HE, 'bd', .01, L=3); continue
        n = 8 if p < 1.3 else 10
        for i in range(n): a, b = -p+i*p/n, -p+(i+1)*p/n; lz(*sorted((s*(w-.002*(i % 3)), s*(w-.115+.002*(i % 2)))), a+.003, b-.003, .012, HE-.01, 'bd', .004, L=3)
    lames(-w+.02, w-.02, -p-.012, -p+.05, HE-.24, HE-.01, 'bd', 3 if LOIN else 14)   # la frise du haut
    lames(-w+.02, w-.02, -p-.012, -p+.05, -.04, .20, 'bd', 3 if LOIN else 14, seed=9)   # la rive du plancher
    G.objet(N(nom+'o'))
    lz(-w+.12, w-.12, -p+.05, .02, .0, .10, 'melf', .006, L=1.4)
    if not LOIN: [lz(-w+.13, w-.13, -p+.06+i*(p-.06)/7, -p+.06+(i+1)*(p-.06)/7-.012, .10, .125, 'mel', .004, L=1.4) for i in range(7)]   # le platelage du balcon
    lz(-w+.12, w-.12, -p+.05, .02, HE-.14, HE-.10, 'melf', 0, L=1.4)
    if not LOIN: [lz(-w+.12, w-.12, -p+.06+i*(p-.06)/6, -p+.06+(i+1)*(p-.06)/6-.02, HE-.165, HE-.14, 'mel', .003, L=1.4) for i in range(6)]   # le plafond à lames
    for s in S2:   # les montants, leurs boulons, la console de béton en Z sous le caisson
        x = s*(w-.16); lz(x-.05, x+.05, -p-.03, -p+.07, -.02, HE-.02, 'melf', .012, L=1.4)
        LOIN or [boule(x, -p-.032, z, .017, 'ac', (1, .5, 1), 8, 4) for z in (.12, 1.02, HE-.14)]
        xc = s*(w-.17); F = [(-p-.02, -.44), (-p-.02, .06), (-p+.62, .06), (-p+.62, -.10), (-p+.20, -.14), (-p+.13, -.44)]; V = [(xc-.15, y, z) for y, z in F]+[(xc+.15, y, z) for y, z in F]; n = len(F)
        G.add(V, [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]), np.array([list(range(n))[::-1]]), np.array([list(range(n, 2*n))])], 'beto', L=9, ang=20, dehors=True); lz(xc-.10, xc+.10, -p+.10, -p+.34, -.30, -.10, 'beto', .02, L=9)
    lz(-w+.13, w-.13, -p-.012, -p+.05, 1.03, 1.10, 'melf', .015, L=1.4); lz(-w+.13, w-.13, -p+.005, -p+.035, .24, .29, 'melf', .006, L=1.4)   # la main courante, la lisse basse
    LOIN or [lz(x-.018, x+.018, -p+.005, -p+.03, .28, 1.04, 'ac', .004, L=9) for x in (-.42, .42)]
    # la porte-fenêtre : le bâti, trois vantaux, les poignées, le rail, le store banne replié
    H = 2.42; lz(-w+.12, w-.12, -.01, .10, .10, .18, 'melf', .006, L=1.4); lz(-w+.12, w-.12, -.01, .10, H, HE-.10, 'bdf', .006, L=1.4)
    for x in (-w+.16, -.40, .40, w-.16): lz(x-.045, x+.045, -.02, .07, .18, H, 'mel', .010, L=1.4)
    for a, b in ((-w+.2, -.445), (-.355, .355), (.445, w-.2)): lz(a, b, -.005, .06, .18, .30, 'mel', .008, L=9); lz(a, b, -.005, .06, H-.10, H, 'mel', .008, L=9)
    LOIN or [(lz(x-.012, x+.012, -.055, -.02, 1.10, 1.24, 'ac', .005, L=9)) for x in (-.33, .33)]
    LOIN or (lathe(0, -.03, 2.55, [(.055, -.0), (.075, .03), (.06, .08)], 'lampe_', 10, L=9), lz(-.05, .05, -.05, 0, 2.60, 2.68, 'nr', .01, L=9))   # l'applique
    G.objet(N('verre_'+nom)); [lz(a, b, .02, .028, .30, H-.10, 'toi_', 0, L=9) for a, b in ((-w+.2, -.445), (-.355, .355), (.445, w-.2))]
    G.objet(N('verre_g'+nom)); lz(-w+.21, w-.21, -p+.012, -p+.022, .30, 1.03, 'toi_', 0, L=9)
def fenetre_dedans():   # derrière la vitre : quatre petits studios, et deux fois les rideaux tirés
    w, H, D = BAY/2-.13, 2.42, 2.2
    def rid(x0, x1, y, m, k=9, z0=.20, z1=H-.03, a=.035): n = 5 if LOIN else k*4; nappe([[(x0+(x1-x0)*t, y+a*math.sin(t*k*2*pi)*(.7+.3*(z == z0)), z) for t in np.linspace(0, 1, n)] for z in (z1, (z0+z1)/2, z0)], m, vers=(0, -1, 0), L=9)
    def piece(m, sol='pinf'):
        nappe([[(x, y, .13) for x in (-w, w)] for y in (.08, D)], sol, vers=(0, 0, 1), L=.6); nappe([[(x, y, H+.05) for x in (-w, w)] for y in (.08, D)], 'blc', vers=(0, 0, -1), L=.6); nappe([[(x, D, z) for x in (-w, w)] for z in (.13, H+.05)], m, vers=(0, -1, 0), L=.4); [nappe([[(s*w, y, z) for y in (.08, D)] for z in (.13, H+.05)], m, vers=(-s, 0, 0), L=.5) for s in S2]
    def tableau(x, z, a, b, i): plan(x-a/2, x+a/2, z, z+b, D-.02, 'pl_aff', ((i % 4)/4+.002, (i % 4+1)/4-.002, 1-(i//4+1)/3, 1-(i//4)/3)); LOIN or profil([(x-a/2, z), (x+a/2, z), (x+a/2, z+b), (x-a/2, z+b)], [(0, D-.0-0), (0, D-.03-0)], 'melf', L=9) if False else None
    def lampe(x, y, z): lathe(x, y, z, [(.16, 0), (.09, .20)], 'lampe_', 12, L=9, ferme=False); LAMPES[G.cur] = LAMPES.get(G.cur, [])+[(x, y-.2, z+.1, .22), (0, .6, 2.0, .12)]
    for k in range(4):
        G.objet(N(f'b_ri{k}')); piece(('pin', 'cr_', 'pin', 'ecru')[k])
        if k == 0: rid(-w+.02, -w+.42, .10, 'fl8', 3); rid(w-.42, w-.02, .10, 'fl8', 3); lampe(.65, 1.7, 1.35); boite_(-.95, .35, 1.35, 2.1, .13, .52, 'fl7', .05); boite_(-.95, .35, 1.95, 2.15, .5, .95, 'fl7', .05); [boite_(x, x+.34, 1.72, 1.92, .5, .82, m, .06) for x, m in ((-.9, 'fl3'), (-.05, 'fl8'))]; boite_(.42, .90, 1.5, 1.95, .13, .62, 'pinf', .02); lathe(.65, 1.7, .62, [(.10, 0), (.03, .04), (.03, .74)], 'laiton', 8, L=9); tableau(-.3, 1.25, .46, .62, 0)
        if k == 1: rid(-w+.02, -.30, .10, 'voile', 6, a=.02); rid(.30, w-.02, .10, 'voile', 6, a=.02); lampe(-.0, 1.2, 1.9); tube([(0, 1.2, 2.1), (0, 1.2, H)], .01, 'nr', 4, L=9); lathe(0, 1.25, .13, [(.22, 0), (.04, .05), (.04, .68), (.5, .70), (.5, .74), (0, .745)], 'pinf', 18, L=9); [lathe(x, y, .875, [(.07, 0), (.075, .02), (0, .008)], 'blc', 10, L=9) for x, y in ((-.25, 1.15), (.25, 1.2))]; bouteille(.05, 1.3, .875, 3); boite_(-.95, -.55, 1.75, 2.15, .13, 1.75, 'pin', .02); tableau(.55, 1.2, .5, .66, 6)
        if k == 2: rid(-w+.02, -w+.38, .10, 'fl6', 3); rid(w-.38, w-.02, .10, 'fl6', 3); lampe(-.75, 1.9, 1.15); [(boite_(-.2, .95, 1.3, 2.12, z, z+.08, 'pinf', .01), boite_(-.17, .92, 1.33, 2.1, z+.08, z+.24, m, .05), boite_(.55, .9, 1.4, 2.0, z+.24, z+.34, 'blc', .04)) for z, m in ((.40, 'fl8'), (1.42, 'fl7'))]; [boite_(x, x+.07, 1.3, 1.37, .13, 2.0, 'pinf', .01) for x in (-.22, .92)]; [boite_(-.22, -.18, 1.45, 1.8, z, z+.04, 'pinf', .005) for z in (.7, .95, 1.2)]; [tube([(x, 1.42, .13), (x, 1.42, 1.55)], .02, 'pinf', 5, L=9) for x in (-.5, -.28)]
        if k == 3: rid(-w+.02, -.05, .10, 'ecru', 5); lampe(.2, 1.9, 1.5); boite_(-.1, .98, 1.75, 2.15, .13, 1.0, 'pinf', .02); boite_(.1, .62, 1.72, 2.05, 1.0, 1.38, 'nr', .03); plan(.14, .50, 1.05, 1.33, 1.712, 'fl2', (0, 1, 0, 1)); [boule(.25+i*.2, 1.9, 1.42, .05, ('fl8', 'fl3')[i % 2], nu=7, nv=5) for i in range(2)]; tableau(-.55, 1.2, .5, .66, 8)
    for k, m in enumerate(('voile', 'fl8', 'ecru')):
        G.objet(N(f'rx{k}')); rid(-w+.01, -.01, .10, m, 7); rid(.01, w-.01, .11, m, 7); nappe([[(x, .30, z) for x in (-w, w)] for z in (.13, H)], 'nr', vers=(0, -1, 0), L=9)
def balcon_vie():   # ce qui traîne sur un balcon de vacances
    def ski(x, y, m, m2, h=1.86, a=.10):   # un ski debout contre le mur : la spatule, la semelle, la fixation
        with G.at(x, y, .125, rx=-a): P = [(0, 0), (.004, .5), (.004, 1.1), (0, 1.62), (-.03, 1.76), (-.10, h)]; w_ = (.034, .030, .031, .036, .030, .006); nappe([[(s*q, u-.008, z) for s in S2] for (u, z), q in zip(P, w_)], m, vers=(0, -1, 0), L=9); nappe([[(s*q, u+.006, z) for s in S2] for (u, z), q in zip(P, w_)], m2, vers=(0, 1, 0), L=9); boite_(-.028, .028, -.07, -.006, .72, .84, 'fl9', .01); boite_(-.028, .028, -.06, -.006, 1.04, 1.14, m2, .01)
    G.objet(N('bv_ski')); [ski(-1.02+i*.10, -.12, ('fl1', 'fl2', 'fl3', 'fl4')[i//2], ('fl9', 'fl3')[i % 2]) for i in range(4)]; [tube([(-.60+i*.05, -.22, .13), (-.62+i*.05, -.06, 1.32)], .009, 'fl8', 5, L=9) for i in range(2)]; [boite_(x-.05, x+.05, -.62, -.34, .125, .20, m, .02) or boite_(x-.05, x+.05, -.44, -.33, .18, .46, m, .03) for x, m in ((-.95, 'fl5'), (-.81, 'fl5'))]
    G.objet(N('bv_table')); lathe(.55, -.55, .125, [(.18, 0), (.03, .04), (.03, .66), (.30, .68), (.30, .705), (0, .71)], 'blc', 16, L=9); [(boite_(x-.20, x+.20, -.75, -.35, .52, .56, 'blc', .02), [boite_(x+a, x+a+.03, y, y+.03, .125, .54, 'blc', .006) for a in (-.19, .16) for y in (-.74, -.38)], [boite_(x+s*.20-.012, x+s*.20+.012, -.75+i*.075, -.70+i*.075, .60, 1.0, 'blc', .006) for i in range(6)]) for x, s in ((.02, -1), (1.02, 1))]; bouteille(.5, -.5, .835, 2); LOIN or [lathe(.62+i*.1, -.62+i*.12, .835, [(.028, 0), (.034, .09)], 'miroir', 8, L=9) for i in range(2)]
    G.objet(N('bv_geran')); g = np.random.default_rng(4)
    for x in (-.62, .10, .78):
        boite_(x-.30, x+.30, -1.24, -1.05, 1.02, 1.17, 'mel', .015)
        for i in range(9 if LOIN else 34): u, v = g.uniform(-.30, .30), g.uniform(-.10, .10); z = 1.20+g.uniform(0, .17); boule(x+u, -1.15+v, z, g.uniform(.045, .07), ('fl8', 'fl1', 'verta', 'vrt', 'fl8')[i % 5], (1, 1, .7), 6, 4)
        LOIN or [lisr([(x+u, -1.24, 1.16), (x+u+.02, -1.31, 1.10), (x+u+.03, -1.32, .96)], [.014, .010, .004], 'vrt', 4, 3) for u in np.linspace(-.27, .25, 6)]
    G.objet(N('bv_linge')); tube([(-1.0, -.6, 1.75), (1.0, -.6, 1.75)], .006, 'ac', 4, L=9)
    for x, m, m2 in ((-.72, 'fl1', 'fl2'), (-.12, 'fl4', 'fl3'), (.52, 'fl7', 'fl8')): combi(x, -.6, 1.78, m, m2, .62)
    G.objet(N('bv_luge')); [boite_(x-.02, x+.02, -.62, -.10, .30, .34, 'pin', .01) for x in (-.9, -.74, -.58)]; [lisr([(x, -.05, .14), (x, -.55, .14), (x, -.74, .22), (x, -.70, .34)], .016, 'fl8', 5, 4) for x in (-.96, -.52)]; [tube([(x, y, .14), (x, y, .32)], .012, 'pin', 4, L=9) for x in (-.96, -.52) for y in (-.12, -.5)]
def combi(x, y, z, m, m2, h=1.5, cintre=True):   # une combinaison de ski sur son cintre : les épaules bouffantes, les bandes, les jambes (h : la hauteur)
    k = h/1.5; f = 8 if LOIN else 16; T_ = np.linspace(0, 2*pi, f+1)
    def tronc(P, m): nappe([[(x+cx+a*math.cos(t), y+b*math.sin(t), z-q) for t in T_] for cx, q, a, b in P], m, vers='dehors', L=9)
    tronc([(0, .06*k, .07*k, .05*k), (0, .10*k, .21*k, .08*k), (0, .20*k, .24*k, .10*k), (0, .34*k, .22*k, .10*k)], m2); tronc([(0, .34*k, .225*k, .102*k), (0, .52*k, .19*k, .09*k), (0, .70*k, .21*k, .10*k), (0, .80*k, .21*k, .10*k)], m)
    for s in S2: tronc([(s*.105*k, .78*k, .105*k, .095*k), (s*.11*k, 1.1*k, .085*k, .08*k), (s*.115*k, 1.44*k, .075*k, .075*k)], m); tronc([(s*.20*k, .12*k, .07*k, .07*k), (s*.265*k, .30*k, .062*k, .07*k), (s*.285*k, .52*k, .05*k, .06*k), (s*.285*k, .66*k, .035*k, .045*k)], m2 if s > 0 else m)
    if cintre and not LOIN: tube([(x, y, z-.06*k), (x, y, z), (x+.02, y, z+.03), (x, y, z+.05)], .004, 'ac', 4, L=9)
def dessus():   # le bandeau, sa sous-face, les jambes de force, le toit, les cheminées
    G.objet(N('band')); w = BAY/2; lames(-w, w, -1.48, -1.38, 0, 2.2, 'bd', 4 if LOIN else 16, .005, 5)
    G.objet(N('bando')); lz(-w, w, -1.38, -.60, .02, .10, 'melf', 0, L=1.4)
    if not LOIN: [lz(-w, w, -1.36+i*.11, -1.36+i*.11+.10, -.005, .02, 'mel', .003, L=1.4) for i in range(7)]
    lz(-w, w, -1.54, .2, 2.2, 2.26, 'zinc_', .01, L=1.4); lz(-w, w, -1.56, -1.53, 2.12, 2.24, 'zinc_', .01, L=1.4); lz(-w, w, -1.50, -1.36, 1.02, 1.10, 'mel', .01, L=1.4)
    G.objet(N('sof')); lz(-w, w, -1.12, 1.9, .03, .06, 'mel', 0, L=1.4)   # le plafond de planches au-dessus des vitrines
    [lz(-w, w, -1.12+i*.151, -1.12+i*.151+.143, -.005+.003*(i % 2), .03, ('pinf', 'melc', 'pinf')[i % 3], .004, L=1.4) for i in range(20)] if not LOIN else lz(-w, w, -1.12, 1.9, 0, .03, 'pinf', 0, L=3)
    G.objet(N('jamb')); lisr_ = None; tube([(0, -.02, -1.35), (0, -1.36, -.02)], .085, 'melf', 4, L=9); lz(-.10, .10, -.10, .02, -1.50, -1.22, 'melf', .02, L=9); lz(-.10, .10, -1.42, -1.22, -.12, .0, 'melf', .02, L=9); LOIN or [boule(0, -.11, z, .02, 'ac', nu=7, nv=4) for z in (-1.42, -1.30)]
    G.objet(N('toit')); lz(-w, w, -1.4, 12.8, -.02, .06, 'tole', 0, L=3); [lz(x-.025, x+.025, -1.4, 12.8, .06, .11, 'tole', .008 if not LOIN else 0, L=9) for x in (np.arange(-w+.225, w, .45) if not LOIN else (-.9, 0, .9))]; lz(-w, w, -1.05, -1.0, .06, .28, 'zinc_', .01, L=3)
    G.objet(N('chem')); lz(-.45, .45, -.35, .35, 0, 1.3, 'beto', .02); lz(-.52, .52, -.42, .42, 1.3, 1.40, 'zinc_', .02); [lathe(x, 0, 1.40, [(.11, 0), (.11, .35), (.17, .37), (.17, .44), (0, .52)], 'zinc_', 12, L=9) for x in (-.22, .22)]
    G.objet(N('antenne')); tube([(0, 0, 0), (0, 0, 2.2)], .02, 'ac', 5, L=9); tube([(-.6, 0, 2.0), (.6, 0, 2.0)], .012, 'ac', 4, L=9); [tube([(x, -.3+.02*i, 2.0), (x, .3-.02*i, 2.0)], .007, 'ac', 4, L=9) for i, x in enumerate(np.linspace(-.55, .55, 8))]
def pignons():   # les bouts de la maison et le dos : les planches, les petites fenêtres à volets
    H = 11.8
    G.objet(N('pig')); lames(-3.05, 3.05, -.06, .06, 0, H, 'bd', 6 if LOIN else 36, .006, 11)
    G.objet(N('pigo')); [lz(-3.05, 3.05, -.10, .02, z, z+.14, 'melf', .01, L=2) for z in (3.36, 6.16, 8.96)]
    G.objet(N('ret')); lames(-.5, .5, -.05, .05, 0, H, 'bd', 2 if LOIN else 6, .006, 12)
    G.objet(N('dos')); w = BAY/2
    for a, b, z0, z1 in ((-w, -.55, 0, HE), (.55, w, 0, HE), (-.55, .55, 0, .95), (-.55, .55, 2.15, HE)): lames(a, b, -.05, .04, z0, z1, 'bd', 1 if LOIN else max(3, int((b-a)/.17)), .006, 13)
    G.objet(N('doso')); profil([(.55, .95), (.55, 2.15), (-.55, 2.15), (-.55, .95)], [(0, 0), (0, .08), (.08, .08), (.08, 0)], 'melf', ferme=True, L=9); lz(-.03, .03, -.02, .02, .95, 2.15, 'mel', .006, L=9); lz(-.55, .55, -.02, .02, 1.5, 1.55, 'mel', .006, L=9); nappe([[(x, .14, z) for x in (-.55, .55)] for z in (.95, 2.15)], 'voile', vers=(0, -1, 0), L=9); lz(-w, w, -.08, .03, -.04, .08, 'melf', .01, L=1.4)
    for s in S2: lames(*sorted((s*.60, s*1.12)), -.10, -.055, .93, 2.17, 'fl8', 1 if LOIN else 4, .006, 14); LOIN or [lz(*sorted((s*.62, s*1.10)), -.125, -.10, z, z+.07, 'fl8', .006, L=9) for z in (1.08, 1.94)]
    G.objet(N('verre_dos')); lz(-.55, .55, .0, .008, .95, 2.15, 'toi_', 0, L=9)
# ------------------------------------------------------------------ le rez-de-chaussée
def rez_():
    G.objet(N('mont')); lz(-.12, .12, -.14, .10, 0, 3.42, 'melf', .015, L=1.4); lz(-.15, .15, -.17, .10, 0, .22, 'mel', .02, L=9); lz(-.15, .15, -.18, .10, 2.52, 2.66, 'mel', .02, L=9)
    if not LOIN: G.add([(0, -.175, .98), (.055, -.150, 1.10), (0, -.175, 1.22), (-.055, -.150, 1.10)], [np.array([[0, 1, 2, 3]])], 'melc', L=9); [boule(0, -.145, z, .014, 'laiton', nu=7, nv=4) for z in (.5, 1.75, 2.3)]
    # le bandeau des fenêtres hautes (1,35 m)
    G.objet(N('imp')); w = .675; [lz(-w, w, -.12, .08, a, b, 'melf', .012, L=9) for a, b in ((2.54, 2.63), (3.32, 3.42))]; [lz(x-.035, x+.035, -.09, .06, 2.62, 3.33, 'melf', .010, L=9) for x in (-w+.035, 0, w-.035)]; nappe([[(x, .05, z) for x in (-w, w)] for z in (2.62, 3.33)], 'ecru', vers=(0, -1, 0), L=9)
    G.objet(N('verre_imp')); lz(-w, w, -.02, -.012, 2.63, 3.32, 'toi_', 0, L=9)
    # les soubassements (1,2 m) : le panneau à losange de bois, le panneau peint
    G.objet(N('sou_b')); w = .6; lz(-w, w, -.03, .05, 0, .56, 'mel', .008, L=9); profil([(-w+.05, .07), (w-.05, .07), (w-.05, .49), (-w+.05, .49)], [(0, .03), (0, .065), (.03, .060), (.045, .03)], 'melf', L=9)
    for x in ((0,) if LOIN else (-.28, 0, .28)): G.add([(x+.125, -.032, .28), (x, -.032, .455), (x-.125, -.032, .28), (x, -.032, .105), (x, -.075, .28)], [np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])], 'melc', L=9, ang=12, dehors=True)
    G.objet(N('sou_p')); lz(-w, w, -.03, .05, 0, .56, 'blc', .008, L=9); LOIN or [lz(x-.22, x+.22, -.045, -.03, .10, .46, 'blc', .012, L=9) for x in (-.29, .29)]
    # la vitrine (1,2 m) : l'appui, les montants, la traverse ; sa vitre
    G.objet(N('vit')); lz(-w, w, -.14, .06, .54, .60, 'melf', .012, L=9); [lz(*sorted((s*w, s*(w-.035))), -.06, .05, .60, 2.56, 'melf', .008, L=1.4) for s in S2]; lz(-w, w, -.06, .05, 2.08, 2.15, 'melf', .008, L=9); LOIN or [lz(-w+.035, w-.035, -.045, -.03, z, z+.02, 'mel', .004, L=9) for z in (.61, 2.05, 2.16)]
    G.objet(N('verre_v')); lz(-w+.03, w-.03, -.012, -.004, .60, 2.55, 'toi_', 0, L=9)
    # la porte (0,95 m) : le bâti, le bas à losange, la vitre, la poignée de laiton, l'imposte, la pancarte « ouvert »
    G.objet(N('por')); w = .475; [lz(*sorted((s*w, s*(w-.07))), -.09, .07, 0, 2.56, 'melf', .012, L=1.4) for s in S2]; lz(-w, w, -.09, .07, 2.14, 2.22, 'melf', .01, L=9); lz(-w, w, -.14, .10, 0, .035, 'ac', .01, L=9)
    a = w-.075; [lz(*sorted((s*a, s*(a-.085))), -.045, .02, .04, 2.13, 'mel', .010, L=1.4) for s in S2]; lz(-a, a, -.045, .02, .04, .78, 'mel', .010, L=9); lz(-a, a, -.045, .02, 2.03, 2.13, 'mel', .010, L=9); G.add([(.20, -.047, .42), (0, -.047, .66), (-.20, -.047, .42), (0, -.047, .18), (0, -.085, .42)], [np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])], 'melc', L=9, ang=12, dehors=True)
    tube([(a-.045, -.05, .92), (a-.045, -.11, .95), (a-.045, -.11, 1.32), (a-.045, -.05, 1.35)], .013, 'laiton', 7, L=9); LOIN or (lz(-.16, .16, -.052, -.046, 1.50, 1.68, 'blc', .003, L=9), lettres('OUVERT', 0, -.052, 1.565, .045, .004, 'verta', 'LiberationSans-Bold.ttf'), lz(-.25, .10, -.07, -.045, 2.045, 2.10, 'ac', .01, L=9))
    G.objet(N('verre_p')); lz(-a+.08, a-.08, -.016, -.008, .78, 2.03, 'toi_', 0, L=9); lz(-w+.07, w-.07, -.016, -.008, 2.22, 2.55, 'toi_', 0, L=9)
    # les panneaux de fermeture (1,2 m) : le treillis de bois, les planches de sapin
    G.objet(N('tre')); w = .6; nappe([[(x, .01, z) for x in (-w, w)] for z in (.6, 2.55)], 'nr', vers=(0, -1, 0), L=9)
    for s in S2:
        for q in (np.arange(-2.2, 1.0, .19) if not LOIN else np.arange(-2.2, 1.0, .6)):
            # une latte oblique : x = q + t, z = .6 + t (ou l'inverse), rognée au cadre
            t0, t1 = max(0, -w-q), min(1.95, w-q)
            if t1-t0 > .06: A, B = (s*(q+t0), .6+t0), (s*(q+t1), .6+t1); y = -.035 if s > 0 else -.02; tube([(A[0], y, A[1]), (B[0], y, B[1])], .016, 'melc', 4, L=9)
    profil([(-w, .6), (w, .6), (w, 2.55), (-w, 2.55)], [(0, 0), (0, .07), (-.05, .07), (-.05, 0)], 'melf', L=9)
    G.objet(N('pla')); [lz(-w, w, -.03-.004*(i % 3), .01, .6+i*.15, .6+(i+1)*.15-.006, ('pin', 'pinf', 'pin', 'patec')[i % 4], .005, L=9) for i in range(13)] if not LOIN else lz(-w, w, -.03, .01, .6, 2.55, 'pin', 0, L=9); LOIN or [boule(x, -.036, .675+i*.15, .008, 'gris1', nu=5, nv=3) for i in range(13) for x in (-w+.05, w-.05)]
    # le store banne (1 m) : la toile qui se creuse entre ses bras, le lambrequin à festons ; la toile blanche (à teinter), une bande sur deux
    G.objet(N('sto')); n = 4 if LOIN else 12; X = np.linspace(-.5, .5, n+1); f = lambda x, t: (x, -.05-.86*t, .34-.36*t-.035*math.sin(pi*t)*(1+.3*math.cos(x*4*pi)))
    for i in range(0, 4):
        if i % 2 == 0: a, b = -.5+i*.25, -.5+(i+1)*.25; nappe([[f(x, t) for x in np.linspace(a, b, 2 if LOIN else 4)] for t in np.linspace(0, 1, 3 if LOIN else 6)], 'blc', vers=(0, -.4, 1), L=9); fest(a, b, 'blc')
    G.objet(N('stoo'))
    for i in range(1, 4, 2): a, b = -.5+i*.25, -.5+(i+1)*.25; nappe([[f(x, t) for x in np.linspace(a, b, 2 if LOIN else 4)] for t in np.linspace(0, 1, 3 if LOIN else 6)], 'cr_', vers=(0, -.4, 1), L=9); fest(a, b, 'cr_')
    tube([(-.5, -.91, -.02), (.5, -.91, -.02)], .016, 'ac', 6, L=9); lz(-.5, .5, -.09, .0, .32, .42, 'ac', .02, L=9); LOIN or tube([(.46, -.05, .10), (.46, -.50, -.02), (.46, -.90, -.02)], .012, 'ac', 5, L=9)
def fest(a, b, m):   # deux festons du lambrequin
    k = 3 if LOIN else 9
    for i in range(2): u0, u1 = a+(b-a)*i/2, a+(b-a)*(i+1)/2; nappe([[(u0+(u1-u0)*t, -.915-.006*math.sin(t*pi), z) for t in np.linspace(0, 1, k)] for z in (-.02,)]+[[(u0+(u1-u0)*t, -.925-.01*math.sin(t*pi), -.16-.055*math.sqrt(max(0, 1-(2*t-1)**2))) for t in np.linspace(0, 1, k)]], m, vers=(0, -1, 0), L=9)
ENS = dict(roches=(0, 0, 1), sherpa=(1, 0, .5), gal=(1, .5, 1), skiset=(2, 0, .5), vet=(2, .5, 1), locskis=(3, 0, .5), quasar=(3, .5, 1), inter1=(4, 0, .5), inter2=(4, .5, 1), pharma=(5, 0, 1), patis=(6, 0, 1), jack=(7, 0, .5), refuge=(7, .5, 1), pico=(8, 0, 1), sport=(9, 0, .5), caisse=(9, .5, 1), esf=(10, 0, 1), souv=(11, 0, .5), tabac=(11, .5, 1), yeti=(12, 0, 1), piscine=(13, 0, .5), from_=(13, .5, 1), wagon=(14, 0, .5), igloo=(14, .5, 1), office=(15, 0, 1))
def enseignes():   # chaque enseigne : 1 m de large (à étirer) × .5 (un demi-rang : 4 m × .5 ; un rang : 8 × .5) ; son caisson de bois, ses deux cols de cygne à part
    for n, (r, a, b) in ENS.items():
        G.objet(N('b_e_'+n)); plan(-.5, .5, -.25, .25, -.102, 'pl_ens', (a+.002, b-.002, 1-(r+1)/16+.001, 1-r/16-.001))
    G.objet(N('ecad')); lz(-.5, .5, -.10, 0, -.27, .27, 'melf', .004, L=9); lz(-.5, .5, -.13, -.02, .25, .29, 'mel', .008, L=9); lz(-.5, .5, -.13, -.02, -.29, -.25, 'mel', .008, L=9)
    G.objet(N('ebou')); [lz(-.03, .03, -.135, 0, -.30, .30, 'mel', .008, L=9)]
    G.objet(N('ecol')); lisr([(0, 0, .30), (0, -.10, .46), (0, -.34, .50), (0, -.46, .40)], .014, 'nr', 6, 5); lathe(0, -.47, .28, [(.10, 0), (.085, .07), (.03, .12)], 'nr', 12, L=9, ferme=False)
    G.objet(N('lum_col')); boule(0, -.47, .30, .045, 'lampe_', nu=8, nv=6)
    for i in range(12): G.objet(N(f'b_a{i}')); plan(-.5, .5, 0, 1.332, -.012, 'pl_aff', ((i % 4)/4+.002, (i % 4+1)/4-.002, 1-(i//4+1)*682/2048+.002, 1-(i//4)*682/2048-.002))
    G.objet(N('acad')); profil([(-.5, 0), (.5, 0), (.5, 1.332), (-.5, 1.332)], [(0, 0), (0, .02), (.03, .025), (.04, 0)], 'melf', L=9)
    G.objet(N('lum_croix')); [lz(*q, 'verta', .02, L=9) for q in ((-.36, .36, -.06, .06, -.12, .12), (-.12, .12, -.061, .061, -.36, .36))]
    G.objet(N('potence')); tube([(0, .4, .5), (0, -.02, .5)], .02, 'nr', 5, L=9); lisr([(0, .4, .15), (0, .2, .2), (0, .05, .5)], .012, 'nr', 5, 5); tube([(0, 0, .5), (0, 0, .36)], .012, 'nr', 5, L=9)
# ------------------------------------------------------------------ ce qu'il y a dans les boutiques (fond à y = 0, devant vers -y, 1,3 m de large)
def meuble(x0, x1, z1, etg, m='pinf', p=.36, f='pin'): lz(x0, x1, -.02, .02, 0, z1, f, .004, L=.5); [lz(*sorted((s, s-.03 if s > 0 else s+.03)), -p, 0, 0, z1, m, .008, L=.7) for s in (x0, x1)]; [lz(x0, x1, -p, 0, z-.03, z, m, .006, L=.5) for z in etg]; lz(x0-.02, x1+.02, -p-.03, .02, z1, z1+.06, m, .015, L=.7)
def eclaire(*P): LAMPES[G.cur] = [(0, -1.6, 2.2, 1.3, .3)]+list(P)
def pot(x, y, z, r, h, m, c='fl8'): lathe(x, y, z, [(r, 0), (r*1.02, h*.75), (r*.85, h*.86)], m, 8, L=9); lathe(x, y, z+h*.84, [(r*.92, 0), (r*.92, h*.16)], c, 8, L=9)
def marchandises():
    g = np.random.default_rng(12); W_ = .65
    G.objet(N('b_skis')); eclaire(); lames(-W_, W_, -.03, .02, 0, 2.2, 'pinf', 3 if LOIN else 8, .006); [lz(-W_, W_, -.12, 0, z, z+.05, 'mel', .01, L=.7) for z in (.18, 1.55)]
    for i in range(6 if not LOIN else 4):
        x = -W_+.12+i*(1.06/(5 if not LOIN else 3)); m, m2 = FL[(i*2) % 8], FL[(i*3+2) % 9]; h = 1.78+.12*((i*5) % 3)
        for s in S2: P = [(-.10, .02), (-.075, .6), (-.075, 1.1), (-.08, h-.22), (-.10, h-.08), (-.17, h)]; Wq = (.036, .031, .032, .037, .033, .006); xx = x+s*.042; nappe([[(xx+q*a, y, z) for a in S2] for (y, z), q in zip(P, Wq)], m, vers=(0, -1, 0), L=9); nappe([[(xx+q*a*.55, y-.003, z) for a in S2] for (y, z), q in zip(P[2:5], Wq[2:5])], m2, vers=(0, -1, 0), L=9); LOIN or (boite_(xx-.03, xx+.03, -.16, -.075, .76, .88, 'fl9', .012), boite_(xx-.03, xx+.03, -.15, -.075, 1.06, 1.15, m2, .012))
    [tube([(x, -.17, 0), (x, -.13, 1.25)], .009, FL[i*3 % 8], 5, L=9) for i, x in enumerate((-.60, .60))]
    G.objet(N('b_boot')); eclaire(); meuble(-W_, W_, 2.05, (.12, .60, 1.08, 1.56), p=.40)
    for j, z in enumerate((.12, .60, 1.08, 1.56)):
        for i in range(4):
            x = -.48+i*.32; m, m2 = FL[(i+j*3) % 8], FL[(i*2+j+4) % 9]
            for s in ((-1, 1) if not LOIN else (0,)): u = x+s*.065; boite_(u-.05, u+.05, -.34, -.06, z, z+.09, m, .025); boite_(u-.05, u+.05, -.20, -.07, z+.06, z+.33, m, .03); boite_(u-.054, u+.054, -.215, -.18, z+.13, z+.17, m2, .008); LOIN or boite_(u-.054, u+.054, -.215, -.18, z+.23, z+.27, m2, .008); boite_(u-.04, u+.04, -.18, -.09, z+.31, z+.35, 'fl9', .015)
    G.objet(N('b_hab')); eclaire(); lames(-W_, W_, -.03, .02, 0, 2.2, 'cr_', 1, 0); tube([(-W_, -.30, 1.92), (W_, -.30, 1.92)], .018, 'ac', 8, L=9); [tube([(x, -.30, 1.92), (x, 0, 1.98)], .015, 'ac', 6, L=9) for x in (-.6, .6)]
    for i in range(6 if not LOIN else 4):
        x = -.52+i*(1.04/(5 if not LOIN else 3))
        with G.at(x, -.30, 0, rz=1.15): combi(0, 0, 1.92, FL[(i*3) % 8], FL[(i*5+3) % 8], 1.42)
    G.objet(N('m_man')); lathe(0, 0, 0, [(.24, 0), (.24, .03), (.03, .05), (.03, .12)], 'ac', 18, L=9); combi(0, 0, 1.66, 'fl2', 'fl1', 1.50, False); lathe(0, 0, 1.56, [(.05, 0), (.048, .08)], 'peauc', 10, L=9); boule(0, -.01, 1.75, .105, 'peauc', (.82, .95, 1.18), 14, 10); lathe(0, 0, 1.76, [(.103, 0), (.112, .03), (.112, .06), (.10, .08), (.075, .13), (.02, .165)], 'fl3', 16, L=9); boule(0, 0, 1.945, .035, 'fl1', nu=8, nv=6); lisr([(-.085, -.055, 1.765), (0, -.108, 1.765), (.085, -.055, 1.765)], .024, 'fl9', 6, 5); [boite_(*sorted((s*.03, s*.17)), -.22, .06, .10, .20, 'fl3', .03) for s in S2]; [boule(s*.285, -.02, .98, .05, 'fl9', (1, 1, 1.4), 8, 6) for s in S2]
    G.objet(N('b_epi')); eclaire(); Z = (.12, .56, 1.0, 1.44); meuble(-W_, W_, 1.95, Z, 'blc', .38, 'blc')
    for j, z in enumerate(Z):
        u = -W_+.06
        while u < W_-.09:
            k = int(g.integers(5)); m, m2 = FL[int(g.integers(9))], ('blc', 'fl3', 'cr_')[int(g.integers(3))]; n = int(g.integers(2, 4))
            for _ in range(n if not LOIN else 1):
                l = (.10, .085, .15, .08, .12)[k]*(1 if not LOIN else n)
                if u+l > W_-.05: break
                if k == 0: pot(u+l/2, -.27, z, .042, .15, m, m2)
                elif k == 1: lathe(u+l/2, -.27, z, [(.036, 0), (.036, .11)], m, 9, L=9); LOIN or lathe(u+l/2, -.27, z+.11, [(.036, 0), (.036, .11)], m, 9, L=9)
                elif k == 2: boite_(u+.005, u+l-.005, -.33, -.10, z, z+.26, m, .006); LOIN or boite_(u+.02, u+l-.02, -.334, -.33, z+.12, z+.21, m2, .001)
                elif k == 3: bouteille(u+l/2, -.27, z, j+k)
                else: boule(u+l/2, -.25, z+.08, .075, m, (.72, .8, 1.1), 8, 6)
                u += l
            u += .02
    G.objet(N('b_from')); eclaire(); meuble(-W_, W_, 2.1, (1.0, 1.42), 'melc', .32, 'mel'); lz(-W_, W_, -.62, 0, 0, .86, 'mel', .015, L=.6); lz(-W_-.02, W_+.02, -.66, 0, .86, .90, 'blc', .01, L=.6)
    for x, r, h, m in ((-.40, .20, .12, 'froc'), (.05, .17, .10, 'fro'), (.44, .14, .09, 'froi')): lathe(x, -.38, .90, [(r, 0), (r*1.03, h*.5), (r, h), (0, h)], m, 20, L=9); LOIN or lathe(x, -.38, .90+h, [(r*.72, 0), (r*.72, .06), (0, .06)], m, 18, L=9)
    LOIN or G.add([(-.40, -.38, 1.02), (-.60, -.48, 1.02), (-.48, -.565, 1.02), (-.40, -.38, 1.085), (-.60, -.48, 1.085), (-.48, -.565, 1.085)], [np.array([[0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]), np.array([[3, 4, 5]])], 'froi', L=9, dehors=True); [lathe(-.55+i*.12, -.55, .90, [(.05, 0), (.052, .02), (.05, .035), (0, .035)], 'crem_', 12, L=9) for i in range(8 if not LOIN else 0)]
    [pot(-.56+i*.125, -.18, 1.0, .046, .16, ('miel', 'confi', 'miel', 'myrt')[i % 4], ('fl8', 'cr_')[i % 2]) for i in range(10 if not LOIN else 6)]; [bouteille(-.55+i*.14, -.18, 1.42, (2, 3, 0)[i % 3]) for i in range(8 if not LOIN else 5)]
    for i in range(9 if not LOIN else 5): x = -.54+i*(1.08/(8 if not LOIN else 4)); h = .26+.05*(i % 3); tube([(x, -.36, 2.10), (x, -.36, 1.99)], .003, 'cr_', 3, L=9); lathe(x, -.36, 1.99-h, [(.008, 0), (.030, .03), (.033, h*.5), (.028, h-.03), (.006, h)], ('sau', 'sauf')[i % 2], 8, L=9)
    G.objet(N('b_pha')); eclaire(); meuble(-W_, W_, 2.15, (.86, 1.22, 1.56, 1.88), 'blc', .30, 'blc')
    for a in range(4):
        for b in range(4): boite_(-W_+.05+a*.30, -W_+.33+a*.30, -.325, -.30, .06+b*.20, .24+b*.20, 'cr_', .008); LOIN or boule(-W_+.19+a*.30, -.335, .15+b*.20, .013, 'laiton', nu=6, nv=4)
    for j, z in enumerate((.86, 1.22, 1.56)):
        u = -W_+.05
        while u < W_-.12:
            k = int(g.integers(3)); m = ('blc', 'fl2', 'verta', 'fl7', 'cr_', 'fl8')[int(g.integers(6))]
            if k == 0: l = .09; pot(u+l/2, -.17, z, .038, .14, ('cr_', 'myrt', 'vrt')[j], 'laiton')
            elif k == 1: l = .13; boite_(u+.004, u+l-.004, -.24, -.08, z, z+.09, m, .004); boite_(u+.012, u+l-.012, -.24, -.08, z+.092, z+.17, ('blc', 'fl2')[j % 2], .004)
            else: l = .07; boite_(u+.004, u+l-.004, -.24, -.10, z, z+.20, m, .004)
            u += l+.012
    G.objet(N('b_gat')); eclaire((0, -.5, 1.5, .6, .2)); lz(-W_, W_, -.62, 0, 0, .42, 'choc', .015, L=.6); LOIN or [lz(-W_+.05+i*.42, -W_+.41+i*.42, -.635, -.62, .06, .36, 'melc', .012, L=9) for i in range(3)]; [lz(-W_, W_, -a, -.02, z-.018, z, 'miroir' if z > .5 else 'blc', .004, L=.6) for z, a in ((.44, .60), (.80, .46), (1.12, .34))]; nappe([[(x, -.01, z) for x in (-W_, W_)] for z in (.44, 2.0)], 'cr_', vers=(0, -1, 0), L=.5)
    [tube([(x, -a, .44), (x, -a, z)], .009, 'laiton', 6, L=9) for x in (-W_+.03, W_-.03) for a, z in ((.33, 1.12), (.45, .80))]
    def tarte(x, y, z, r, k): lathe(x, y, z, [(r*.86, 0), (r, .035), (r*.94, .038), (r*.90, .022), (0, .022)], 'pate', 18, L=9); LOIN or [boule(x+r*.78*q*math.cos(a), y+r*.78*q*math.sin(a), z+.034, .020, ('myrt', 'frai')[k], (1, 1, .8), 6, 4) for q in (.3, .65, 1) for a in np.arange(0, 6.2, .75/q if q > .3 else 1.6)]
    tarte(-.44, -.36, .44, .15, 0); tarte(-.08, -.38, .44, .15, 1); lathe(.34, -.36, .44, [(.13, 0), (.155, .06), (.12, .13), (.05, .17), (0, .17)], 'patec', 18, L=9)   # (le gâteau de Savoie)
    [boule(-.52+i*.13, -.26, .83, .05, 'pate', (1, .5, .55), 8, 5) or boite_(-.565+i*.13, -.475+i*.13, -.28, -.24, .85, .865, 'choc', .006) for i in range(8 if not LOIN else 4)]; [boule(-.52+i*.11, -.18, 1.15, .042, 'patec', nu=8, nv=5) or boule(-.52+i*.11, -.18, 1.19, .026, 'choc', nu=7, nv=4) for i in range(10 if not LOIN else 5)]
    lathe(0, -.18, 1.62, [(.24, 0), (.30, .10), (.27, .10), (.22, .02), (0, .02)], 'fouc', 18, L=9); [lisr([(-.14+i*.07, -.24, 1.70), (-.11+i*.07, -.18, 1.77), (-.14+i*.07, -.10, 1.71)], [.012, .036, .012], 'pate', 6, 4) for i in range(5)]; lz(-W_, W_, -.34, 0, 1.59, 1.62, 'melc', .006, L=.6)
    G.objet(N('b_souv')); eclaire(); meuble(-W_, .16, 1.95, (.12, .58, 1.04, 1.50), 'pinf', .34, 'pin')
    def marmotte(x, y, z, k=1.): boule(x, y, z+.09*k, .085*k, 'fou', (.9, .85, 1.1), 10, 7); boule(x, y-.03*k, z+.09*k, .062*k, 'fouc', (.8, .85, 1.0), 9, 6); boule(x, y-.01*k, z+.215*k, .058*k, 'fou', (1, 1, .95), 10, 7); boule(x, y-.055*k, z+.20*k, .026*k, 'fouc', nu=7, nv=5); boule(x, y-.082*k, z+.21*k, .010*k, 'nr', nu=5, nv=4); [(boule(x+s*.045*k, y, z+.262*k, .018*k, 'fou', nu=6, nv=4), boule(x+s*.024*k, y-.055*k, z+.235*k, .008*k, 'nr', nu=5, nv=3), boule(x+s*.06*k, y-.05*k, z+.11*k, .024*k, 'fou', (1, 1, 1.5), 6, 4), boule(x+s*.045*k, y-.05*k, z+.02*k, .032*k, 'fou', (1, 1.5, .7), 6, 4)) for s in S2] if not LOIN else None
    [marmotte(-.50+i*.19, -.18, .12, 1.15) for i in range(4 if not LOIN else 3)]
    for i in range(4 if not LOIN else 3): x = -.50+i*.19; lathe(x, -.17, .58, [(.075, 0), (.060, .05), (.045, .11), (.020, .135)], ('laiton', 'froc')[i % 2], 12, L=9); lisr([(x-.04, -.17, .71), (x-.05, -.17, .84), (x+.05, -.17, .84), (x+.04, -.17, .71)], .012, 'fl8', 5, 4)   # (les sonnailles)
    for i in range(4 if not LOIN else 3): x = -.50+i*.19; lathe(x, -.17, 1.04, [(.055, 0), (.050, .035), (.03, .04)], 'mel', 12, L=9); boule(x, -.17, 1.115, .058, 'toi_', nu=12, nv=8)
    [(lathe(-.50+i*.15, -.17, 1.50, [(.042, 0), (.045, .10), (.040, .10), (.036, .01)], FL[i*2 % 8], 10, L=9), LOIN or lisr([(-.46+i*.15, -.17, 1.58), (-.425+i*.15, -.17, 1.56), (-.46+i*.15, -.17, 1.525)], .007, FL[i*2 % 8], 5, 4)) for i in range(5 if not LOIN else 3)]
    lathe(.42, -.30, 0, [(.18, 0), (.18, .03), (.02, .06), (.02, 1.85)], 'ac', 12, L=9)   # le tourniquet de cartes postales
    for a in range(4):
        with G.at(.42, -.30, 0, rz=a*pi/2+.3):
            for r in range(5):
                for c in range(2): i = (a*3+r*2+c) % 12; x, z = -.105+c*.105, .62+r*.23; G.add([(x+.004, -.135, z), (x+.100, -.135, z), (x+.100, -.115, z+.135), (x+.004, -.115, z+.135)], [np.array([[0, 1, 2, 3]])], 'pl_aff', uv=[((i % 4+u)/4, 1-(i//4+1-v)*682/2048) for u, v in ((.02, .02), (.98, .02), (.98, .98), (.02, .98))], L=9)
            LOIN or [tube([(-.11, -.14, z), (.11, -.14, z)], .004, 'ac', 4, L=9) for z in np.arange(.61, 1.7, .23)]
    G.objet(N('b_com')); eclaire(); lz(-W_, W_, -.55, 0, 0, .98, 'mel', .015, L=.5); lz(-W_-.04, W_+.04, -.60, .03, .98, 1.03, 'melc', .012, L=.6); [profil([(-.60+i*.41, .10), (-.22+i*.41, .10), (-.22+i*.41, .88), (-.60+i*.41, .88)], [(0, .55), (0, .575), (.03, .575), (.045, .55)], 'melf', L=9) for i in range(3)]
    boite_(-.12, .30, -.42, -.05, 1.03, 1.18, 'cr_', .02); G.add([(-.10, -.40, 1.18), (.28, -.40, 1.18), (.28, -.20, 1.34), (-.10, -.20, 1.34), (.28, -.07, 1.34), (-.10, -.07, 1.34), (.28, -.07, 1.18), (-.10, -.07, 1.18)], [np.array([[0, 1, 2, 3], [3, 2, 4, 5], [5, 4, 6, 7]]), np.array([[1, 6, 4, 2], [0, 3, 5, 7]])], 'gris1', L=9, ang=20)
    LOIN or [boite_(-.06+a*.055, -.02+a*.055, -.375+b*.045, -.345+b*.045, 1.20+b*.036, 1.225+b*.036, ('blc', 'fl8')[a == 4], .006) for a in range(5) for b in range(4)]; boite_(-.48, -.22, -.40, -.12, 1.03, 1.035, 'blc', .001); lathe(-.52, -.44, 1.03, [(.045, 0), (.042, .02), (.02, .038), (0, .045)], 'laiton', 12, L=9); lathe(.50, -.25, 1.03, [(.06, 0), (.07, .16)], 'fl7', 12, L=9); [lathe(.50+.03*math.cos(a), -.25+.03*math.sin(a), 1.10, [(.004, 0), (.004, .20), (.028, .21), (.0, .25)], FL[i], 7, L=9) for i, a in enumerate(np.arange(0, 6, 1.3))]
    G.objet(N('b_cir')); eclaire(); [lz(-W_+i*.13, -W_+(i+1)*.13, -.55, 0, 0, .98, ('fl8', 'cr_')[i % 2], .006, L=.5) for i in range(10)]; lz(-W_-.04, W_+.04, -.62, .03, .98, 1.03, 'fl3', .012, L=.6)
    [boule(-W_+.065+i*.13, -.58, .92, .045, ('fl3', 'fl7')[i % 2], nu=8, nv=6) for i in range(10)]; lathe(-.38, -.30, 1.03, [(.20, 0), (.20, .05), (.17, .06), (.17, .09), (0, .09)], 'nr', 20, L=9); lathe(-.38, -.30, 1.12, [(.165, 0), (.165, .006), (0, .006)], 'patec', 20, L=9)   # (la crêpière)
    boite_(.08, .52, -.45, -.08, 1.03, 1.15, 'fl8', .02); [tube([(x, y, 1.15), (x, y, 1.65)], .012, 'laiton', 6, L=9) for x in (.10, .50) for y in (-.43, -.10)]; boite_(.06, .54, -.47, -.06, 1.65, 1.72, 'fl8', .02); [boule(.12+g.uniform(0, .36), -.40+g.uniform(0, .27), 1.17+g.uniform(0, .17), .026, ('crem_', 'fro')[i % 5 == 0], nu=5, nv=4) for i in range(70 if not LOIN else 8)]   # (la machine à pop-corn)
    [(tube([(x, -.50, 1.03), (x, -.50, 1.28)], .006, 'cr_', 4, L=9), lathe_y0(x, -.49, 1.33, [(.06, 0), (.06, .015), (0, .02)], FL[i])) for i, x in enumerate((-.10, -.02, .06))]; [boule(-.56+i*.36, -.12, 2.05+.05*(i % 2), .16, m, (1, .9, 1.05), 12, 9) for i, m in enumerate(('fl1', 'fl2', 'fl1', 'fl2'))]
    # la table du restaurant : la nappe à carreaux, les deux chaises savoyardes au cœur découpé, la bougie, l'appareil à raclette
    G.objet(N('m_tab')); lathe(0, 0, 0, [(.22, 0), (.20, .04), (.045, .07), (.045, .70)], 'melf', 12, L=9); lz(-.36, .36, -.36, .36, .70, .735, 'mel', .01, L=9); n = 1 if LOIN else 8; [nappe([[(-.38+(i+a)*.76/n, -.38+(j+b)*.76/n, .738) for a in (0, 1)] for b in (0, 1)], ('fl8', 'cr_')[(i+j) % 2], vers=(0, 0, 1), L=9) for i in range(n) for j in range(n)]
    for rz in range(4):
        with G.at(0, 0, 0, rz=rz*pi/2): nappe([[(x, -.38-(.006 if i % 2 else -.004), .738) for i, x in enumerate(np.linspace(-.38, .38, 9))], [(x, -.392-(.012 if i % 2 else -.006), .52) for i, x in enumerate(np.linspace(-.38, .38, 9))]], 'fl8', vers=(0, -1, 0), L=9)
    LOIN or ([lathe(x, y, .74, [(.10, 0), (.105, .012), (.06, .004), (0, .004)], 'blc', 14, L=9) for x, y in ((0, -.22), (0, .22))], [lathe(x, y, .74, [(.026, 0), (.005, .008), (.005, .06), (.030, .09), (.027, .14)], 'miroir', 9, L=9, ferme=False) for x, y in ((.15, -.17), (-.15, .17))], lathe(.02, 0, .74, [(.035, 0), (.035, .07)], 'fl8', 9, L=9), boule(.02, 0, .82, .012, 'lampe_', (1, 1, 1.8), 6, 5))
    G.objet(N('m_chs')); [tube([(s*.17, y, 0), (s*.15, y*.85, .44)], .018, 'melc', 6, L=9) for s in S2 for y in (-.17, .17)]; lz(-.20, .20, -.20, .20, .44, .475, 'melc', .015, L=9)
    nappe([[(s*w_, .185+.05*(z-.47)/.5, z) for s in (-1, -.33, .33, 1)] for z, w_ in ((.47, .13), (.60, .16), (.80, .19), (.92, .16), (.98, .07))], 'melc', vers=(0, -1, 0), L=9); nappe([[(s*w_, .21+.05*(z-.47)/.5, z) for s in (-1, -.33, .33, 1)] for z, w_ in ((.47, .13), (.60, .16), (.80, .19), (.92, .16), (.98, .07))], 'melc', vers=(0, 1, 0), L=9)
    LOIN or [G.add([(0, .214+q*.02, .70), (.045, .219+q*.02, .755), (.035, .222+q*.02, .79), (.012, .222+q*.02, .79), (0, .220+q*.02, .772), (-.012, .222+q*.02, .79), (-.035, .222+q*.02, .79), (-.045, .219+q*.02, .755)], [np.arange(8)[None][:, ::(1 if q == 0 else -1)]], 'choc', L=9) for q in (-.45, 1.0)]
    G.objet(N('lum_neon')); lz(-.6, .6, -.05, .05, -.05, -.02, 'lampe_', .01, L=9); G.objet(N('m_neon')); lz(-.62, .62, -.09, .09, -.022, 0, 'blc', .008, L=9)
    G.objet(N('m_lustre')); tube([(0, 0, 0), (0, 0, -.45)], .008, 'nr', 4, L=9); lathe(0, 0, -.62, [(.20, 0), (.12, .12), (.04, .18)], 'fl8', 16, L=9, ferme=False); G.objet(N('lum_lustre')); boule(0, 0, -.60, .055, 'lampe_', nu=9, nv=6)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'balcons,dessus,pignons,rez_,enseignes,marchandises').split(',')]
def balcons(): caisson('ca', 1.15); caisson('cb', 1.50); fenetre_dedans(); balcon_vie()
tout(False); tout(True)
VU = [n for n in G.objs if n.startswith(('verre', 'b_e_', 'lum_')) or (n.startswith('b_a') and n[3:4].isdigit())]
if __name__ == '__main__': finition(os.environ.get('NOM', 'residence'), sols={n: (0. if n.startswith(('b_', 'm_man', 'm_tab', 'm_chs')) else None) for n in G.objs}, vu=VU, r_l=.05, clair=.12)

# La façade de la caserne de la Nouvelle-France sur la rue du Faubourg-Poissonnière, travée par travée (3,40 m) ; la grille à fers de lance, la haie
#   python caserne.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y vers l'intérieur (0 = le nu du mur), z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
[mat(n, c, tex='piquee', ech=1.) for n, c in dict(piquee='#efe9dd', piquee2='#e4ddcf', piquee3='#f6f1e6').items()]; mat('joint', '#a89c86', tex='taille', ech=1.2)
for n, c in dict( ferv='#20262a', vertb='#2c4438', laitue='#3f6a30', laitue2='#345a2a', laitue3='#55803e', laitue4='#264620', rosef='#e8dfe6', eau='#6c7b84').items(): mat(n, c)
PC, HA = 3.4, .4636; NR = np.random.default_rng(82); TM = lambda: ('piquee', 'piquee', 'piquee2', 'piquee3')[int(NR.integers(4))]
def bloc(x0, x1, z0, z1, y0=-.10, m=None):   # une pierre à bossage : le joint creux, l'arête abattue, le ventre légèrement bombé et taillé à la pointe
    m = m or TM()
    if x1-x0 < .05: return
    if LOIN: nappe([[(x, y0, z) for x in (x0+.012, x1-.012)] for z in (z0+.012, z1-.012)], m, vers=(0, -1, 0), L=9); return
    j = .012; b = .028; nx, nz = max(2, round((x1-x0)/F3(.11, .3, 1))), max(2, round((z1-z0)/F3(.10, .25, 1))); X = np.linspace(x0+j+b, x1-j-b, nx); Z = np.linspace(z0+j+b, z1-j-b, nz)
    f = lambda i, k: y0-(.0 if i in (0, nx-1) or k in (0, nz-1) else NR.uniform(.004, .026)); Q = [[(x, f(i, k), z) for i, x in enumerate(X)] for k, z in enumerate(Z)]; e = y0+b
    Q = [[(x0+j, e, z0+j)]+[(x, e, z0+j) for x in X]+[(x1-j, e, z0+j)]]+[[(x0+j, e, z)]+q+[(x1-j, e, z)] for z, q in zip(Z, Q)]+[[(x0+j, e, z1-j)]+[(x, e, z1-j) for x in X]+[(x1-j, e, z1-j)]]
    nappe(Q, m, vers=(0, -1, 0), L=9); [nappe([[(x, y, z) for y in (e, .0)] for z in (z0+j, z1-j)], m, vers=(s, 0, 0), L=9) for x, s in ((x0+j, -1), (x1-j, 1))]; [nappe([[(x, y, z) for x in (x0+j, x1-j)] for y in (e, 0)], m, vers=(0, 0, s), L=9) for z, s in ((z0+j, -1), (z1-j, 1))]
def assises(x0, x1, z0, n, trou=None, dec=0):   # des assises de pierres qui se croisent, en laissant la baie
    for i in range(n):
        a, b = z0+i*HA, z0+(i+1)*HA
        for u, v in ([(x0, x1)] if not trou or b <= trou[2]+.01 or a >= trou[3]-.01 else [(x0, trou[0]), (trou[1], x1)]):
            l = v-u; k = max(1, round(l/1.0)); C = [u+l*q/k for q in range(k+1)]
            if (i+dec) % 2 and k > 1: C = [u]+[u+l*(q+.5)/k for q in range(k)]+[v]
            elif (i+dec) % 2 and l > .7: C = [u, u+l*.58, v]
            [bloc(p, q, a, b) for p, q in zip(C, C[1:])]
def trouer(x0, x1, z0, z1, w, a, b, m, prof=.36):
    q = lambda p, r, c, d: r > p+.001 and d > c+.001 and nappe([[(x, 0, z) for x in (p, r)] for z in (c, d)], m, vers=(0, -1, 0), L=1.2); q(x0, -w, z0, z1); q(w, x1, z0, z1); q(-w, w, z0, a); q(-w, w, b, z1)
    [nappe([[(s*w, y, z) for y in (-.09 if m == 'joint' else 0, prof)] for z in (a, b)], 'taille', vers=(-s, 0, 0), L=1) for s in S2]; [nappe([[(x, y, z) for y in (0, prof)] for x in (-w, w)], 'taille', vers=(0, 0, s), L=1) for z, s in ((a, 1), (b, -1))]
def socle(x0, x1): bx(x0, x1, -.17, .0, 0, .62, 'socle', .03, L=.9); bande(x0, x1, [(.17, .62), (.15, .66), (.10, .70), (0, .70)], 'taille', False)
def lancette(x, y, z0, z1, r, m='fonte', n=6): tube([(x, y, z0), (x, y, z1)], r, m, F3(n, 5, 3), L=9)
def fer_lance(x, y, z, h=.19, m='fonte'):   # le fer de lance forgé : le bouton, la bague, la feuille à quatre arêtes
    if LOIN: lathe(x, y, z, [(.034, 0), (0, h)], m, 4, L=9); return
    lathe(x, y, z-.035, [(.017, 0), (.030, .008), (.030, .022), (.017, .030)], m, F_(8, 5), L=9); V = [(x, y, z), (x+.036, y, z+h*.34), (x, y-.013, z+h*.34), (x-.036, y, z+h*.34), (x, y+.013, z+h*.34), (x, y, z+h)]; G.add(V, [np.array([[0, 2, 1], [0, 3, 2], [0, 4, 3], [0, 1, 4], [5, 1, 2], [5, 2, 3], [5, 3, 4], [5, 4, 1]])], m, L=9, ang=10)
def rdc():
    zh = 6.02; w, a, b = .75, 1.16, 4.62; NA = 11; z0 = .92-.0
    G.objet(N('cr_rdc')); trouer(-PC/2, PC/2, 0, zh, w, a, b, 'joint'); socle(-PC/2, PC/2); assises(-PC/2, PC/2, .92, NA, (-w-.0, w+.0, a, b-.0)); [bloc(x0, x1, .70, .92) for x0, x1 in ((-PC/2, -.6), (-.6, .6), (.6, PC/2))]
    # la plate-bande : cinq claveaux, la clé pendante
    for i in range(5):
        u = lambda t, z: (-w-.10+(2*w+.2)*t)*(1+.20*(z-b)); t0, t1 = i/5+.006, (i+1)/5-.006; h = .60 if i == 2 else .5; y = -.17 if i == 2 else -.135; z_ = b-(.06 if i == 2 else 0)
        V = [(u(t0, z_), y, z_), (u(t1, z_), y, z_), (u(t1, b+h), y, b+h), (u(t0, b+h), y, b+h)]; G.add(V+[(p, 0, r) for p, _, r in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'taille', L=1, ang=20)
    bande(-w-.22, w+.22, [(.10, a-.22), (.17, a-.17), (.21, a-.10), (.21, a-.03), (.17, a+.0), (0, a+.02)])
    # la croisée haute de bois vert, l'imposte, le voilage ; devant, la grille de caserne
    m = 'vertb'; y = .24; nappe([[(x, y+.12, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); [nappe([[(s*(.10+(w-.1)*u), y+.08+.018*math.sin(u*17), z) for u in np.linspace(0, 1, F3(13, 7, 2))][::s] for z in (a, 3.4)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
    [bx(*sorted((s*w, s*(w-.085))), y-.02, y+.05, a, b, m, .01, L=9) for s in S2]; bx(-.055, .055, y-.03, y+.05, a, b-.95, m, .012, L=9); [bx(-w, w, y-.02, y+.05, z, z+h, m, .01, L=9) for z, h in ((a, .16), (b-1.02, .12), (b-.08, .08))]; [bx(-w, w, y-.005, y+.03, z-.014, z+.014, m, .004, L=9) for z in ((1.95, 2.72) if not LOIN else ())]; LOIN or [bx(x-.014, x+.014, y-.005, y+.03, b-.95, b, m, .004, L=9) for x in (-.25, .25)]
    X = np.linspace(-w+.055, w-.055, 10 if not LOIN else 7)
    for x in X: lancette(x, -.03, a+.03, b-.02, .0115 if not LOIN else .015)
    for z in (a+.16, a+1.18, a+2.2, b-.18): bx(-w, w, -.046, -.014, z-.014, z+.014, 'fonte', .003, L=9); LOIN or [boule(x, -.03, z, .021, 'fonte', nu=6, nv=4) for x in X]
    G.objet(N('verre_r')); nappe([[(x, y+.02, z) for x in (-w+.07, w-.07)] for z in (a+.12, b-.06)], 'miroir', vers=(0, -1, 0), L=9)
    for nm, l in (('cr_rdp', 1.10), ('cr_rdb', 2.5)):
        G.objet(N(nm)); nappe([[(x, 0, z) for x in (-l/2, l/2)] for z in (0, zh)], 'joint', vers=(0, -1, 0), L=1.2); socle(-l/2, l/2); bloc(-l/2, l/2, .70, .92); assises(-l/2, l/2, .92, NA, dec=1)
    G.objet(N('cr_ban')); bande(-PC/2, PC/2, [(.10, -.02), (.12, .02), (.12, .10), (.17, .13), (.24, .19), (.25, .25), (.25, .30), (.21, .34), (0, .36)], 'taille', False)
def etage():
    H = 3.0; w, a, b = .65, .65, 2.55
    for nm in ('cr_et', 'cr_etn'):   # l'étage courant ; le premier étage, plus orné
        nb = nm == 'cr_etn'; G.objet(N(nm)); trouer(-PC/2, PC/2, 0, H, w, a, b, 'mur', .32); l = .17
        pts = [(w+l, a), (w+l, b+l), (-w-l, b+l), (-w-l, a)]; profil(pts, [(0, 0), (0, .07)]+([(l, .07), (l, 0)] if LOIN else [(.03, .082), (.05, .06), (l*.62, .055), (l*.72, .03), (l, .02), (l, -.02)]), 'taille', ferme=False, L=.6)
        bande(-w-.26, w+.26, [(.03, a-.20), (.11, a-.15), (.16, a-.08), (.16, a-.01), (0, a+.01)]); [bx(s*(w+.08)-.07, s*(w+.08)+.07, -.10, 0, a-.38, a-.18, 'taille', .02, L=9) for s in S2]
        if nb:
            bande(-w-.32, w+.32, [(.05, b+.17), (.06, b+.23), (.14, b+.27), (.21, b+.31), (.22, b+.36), (0, b+.40)]); [console(s*(w+.12), b+.18, .34, .17, .12) for s in S2]
        else:
            V = [(-.10, b-.03), (.10, b-.03), (.15, b+.28), (-.15, b+.28)]; G.add([(x, -.12, z) for x, z in V]+[(x, 0, z) for x, z in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'taille', L=1, ang=20)
        # l'appui de fer : les barreaux, les cercles de la frise
        y = -.11; X = np.linspace(-w-.02, w+.02, 11 if not LOIN else 6); [bx(-w-.05, w+.05, y-.015, y+.015, z, z+e, 'fonte', .004, L=9) for z, e in ((a+.10, .022), (a+.60, .022), (a+.76, .035))]
        for x in X: lancette(x, y, a+.05, a+.76, .0085 if not LOIN else .013)
        if not LOIN: [tube([((X[i]+X[i+1])/2+.052*math.cos(t), y, a+.69+.052*math.sin(t)) for t in np.linspace(0, 2*pi, F_(12, 7))], .006, 'fonte', 4, L=9) for i in range(10)]; [bx(*sorted((s*(w+.05), s*(w+.035))), y, .02, z, z+.02, 'fonte', .003, L=9) for s in S2 for z in (a+.77, a+.11)]
        # la croisée, les petits bois
        y = .17; m = 'blanc'; [bx(*sorted((s*w, s*(w-.075))), y-.01, y+.05, a, b, m, .008, L=9) for s in S2]; bx(-.045, .045, y-.02, y+.05, a, b, m, .010, L=9); [bx(-w, w, y-.01, y+.05, z, z+h, m, .008, L=9) for z, h in ((a, .13), (b-.06, .06))]; [bx(-w, w, y, y+.03, z-.012, z+.012, m, .004, L=9) for z in ((a+.68, a+1.28) if not LOIN else (a+.95,))]; LOIN or tube([(0, y-.028, a+.12), (0, y-.028, b-.1)], .007, 'laiton', 5, L=9)
    for nm, k in (('cr_ri0', 0), ('cr_ri1', 1), ('cr_ri2', 2)):   # derrière la vitre : les voilages retenus, le brise-bise, le store de toile
        G.objet(N(nm)); y = .30; nappe([[(x, y+.10, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); U = np.linspace(0, 1, F3(15, 9, 3))
        if k == 0: [nappe([[(s*(w-(w-.03)*u*np.interp(t, [0, .28, .40, 1], [.60, .34, .46, 1.])), y+.022*math.sin(u*19), a+(b-a)*t) for u in U][::-s] for t in (0, .14, .28, .40, .7, 1)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
        if k == 1: nappe([[(-w+2*w*u, y+.02*math.sin(u*40), z) for u in np.linspace(0, 1, F3(27, 14, 3))] for z in (a, a+1.05)], 'voile', vers=(0, -1, 0), L=9); tube([(-w, y-.03, a+1.06), (w, y-.03, a+1.06)], .008, 'laiton', 5, L=9)
        if k == 2: nappe([[(x, y, z) for x in (-w, w)] for z in (a+1.15, b)], 'creme', vers=(0, -1, 0), L=9); bx(-w+.02, w-.02, y-.01, y+.01, a+1.13, a+1.16, 'chene', .003, L=9); boule(0, y-.02, a+1.02, .02, 'chene', nu=6, nv=5); G.add([], [], 'noir') if False else None
    G.objet(N('verre_f')); nappe([[(x, .20, z) for x in (-w+.06, w-.06)] for z in (a+.1, b-.05)], 'miroir', vers=(0, -1, 0), L=9)
    for nm, l in (('cr_etb', 2.5), ('cr_etm', PC)):
        G.objet(N(nm)); nappe([[(x, 0, z) for x in np.linspace(-l/2, l/2, 3)] for z in (0, 1.5, H)], 'mur', vers=(0, -1, 0), L=1.2)
        if l < 3: [bx(-l/2 if i % 2 else -l/2+.0, -l/2+(.95 if i % 2 else .62), -.05, 0, i*.5+.012, (i+1)*.5-.012, 'taille', .014, L=.8) for i in range(6)]
    G.objet(N('cr_filet')); bande(-PC/2, PC/2, [(0, -.09), (.05, -.06), (.07, -.01), (.07, .05), (0, .07)], 'taille', False)
    G.objet(N('cr_corn')); bande(-PC/2, PC/2, [(0, -.30), (.05, -.26), (.05, -.05), (.10, .0), (.10, .22), (.16, .27)] if not LOIN else [(0, -.3), (.05, -.26), (.10, .22)], 'taille', False); bande(-PC/2, PC/2, [(.16, .27), (.42, .30), (.42, .40), (.47, .44), (.55, .52), (.58, .60), (.58, .65), (.10, .70)], 'taille', False)
    for i in range(12): x = -PC/2+PC/12*(i+.5); bx(x-.075, x+.075, -.36, -.08, .12, .27, 'taille', .012 if not LOIN else 0, L=9)
def toits():
    G.objet(N('cr_toit')); D_, HB = 1.35, 3.0; y = lambda z: D_*z/HB   # le brisis de zinc, ses tasseaux, la lucarne de pierre
    nappe([[(x, y(z), z) for x in (-PC/2, PC/2)] for z in (0, HB)], 'zinc', vers=(0, -1, .4), L=9); [tube([(x, y(z)-.02, z) for z in (.05, HB-.02)], .024, 'zinc2', 5 if not LOIN else 3, L=9) for x in np.arange(-PC/2+.0, PC/2+.01, PC/6) if abs(x) > .72]
    bande(-PC/2, PC/2, [(.12, .0), (.14, .10), (.06, .16), (0, .16)], 'zinc2', False); lz = lambda x0, x1, y0, y1, z0, z1, m, b=.01: bx(x0, x1, y0, y1, z0, z1, m, b, L=9)
    with G.at(0, D_, HB): tube([(-PC/2, 0, 0), (PC/2, 0, 0)], .07, 'zinc2', 8 if not LOIN else 4, L=9)
    w, a, b = .42, .62, 1.95; f = .02
    [lz(*sorted((s*w, s*(w+.17))), f, 1.1, .16, 2.12, 'taille', .015) for s in S2]; lz(-w-.17, w+.17, f, 1.1, 2.12, 2.26, 'taille'); lz(-w, w, f, .5, .16, a, 'taille'); bande(-w-.23, w+.23, [(0, a-.10), (.08, a-.06), (.08, a), (0, a+.01)])
    with G.at(0, f, 0): bande(-w-.30, w+.30, [(.03, 2.24), (.10, 2.29), (.13, 2.36), (0, 2.38)])
    V = [(-w-.30, f-.10, 2.37), (w+.30, f-.10, 2.37), (0, f-.10, 2.86)]; G.add(V+[(x, 1.3, z) for x, _, z in V], [np.array([[0, 1, 2]]), np.array([[0, 2, 5, 3], [2, 1, 4, 5]])], 'zinc', L=9, ang=10); LOIN or tube([(-w-.31, f-.11, 2.38), (0, f-.11, 2.88), (w+.31, f-.11, 2.38)], .025, 'taille', 5, L=9); LOIN or lathe(0, f-.05, 2.86, [(.03, 0), (.05, .04), (.03, .10), (.012, .30), (0, .34)], 'zinc2', 8, L=9)
    [lz(*sorted((s*w, s*(w-.07))), .16, .21, a, 2.12, 'blanc', .006) for s in S2]; lz(-.035, .035, .15, .21, a, 2.12, 'blanc', .006); [lz(-w, w, .16, .21, z, z+.05, 'blanc', .004) for z in (a, 1.3, 2.07)]; nappe([[(x, .30, z) for x in (-w, w)] for z in (a, 2.12)], 'noir', vers=(0, -1, 0), L=9); [nappe([[(x, .26, z) for x in sorted((s*.14, s*w))] for z in (a, 2.12)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
    G.objet(N('verre_l')); nappe([[(x, .18, z) for x in (-w+.06, w-.06)] for z in (a+.04, 2.08)], 'miroir', vers=(0, -1, 0), L=9)
    G.objet(N('cr_toitb')); nappe([[(x, y(z), z) for x in (-1.25, 1.25)] for z in (0, HB)], 'zinc', vers=(0, -1, .4), L=9); [tube([(x, y(z)-.02, z) for z in (.05, HB-.02)], .024, 'zinc2', 5 if not LOIN else 3, L=9) for x in (-1.25, -.7, -.15, .4, .95)]; bande(-1.25, 1.25, [(.12, .0), (.14, .10), (.06, .16), (0, .16)], 'zinc2', False)
def grilles():
    L_, B0, H = 2.6, .45, 2.3   # un panneau de grille sur son muret ; la grille haute de l'entrée ; les piliers à anneaux ; le vantail
    G.objet(N('m_griv')); bx(-L_/2, L_/2, -.22, .22, 0, B0-.10, 'taille', .02, L=.9); [bx(-L_/2+i*L_/2+.004, -L_/2+(i+1)*L_/2-.004, -.27, .27, B0-.10, B0, 'taille', .022, L=.9) for i in range(2)]
    def pan(l, b0, h, n, poteau=True):
        X = np.linspace(-l/2, l/2, n+1)[:-1]+l/n/2
        for x in X: lancette(x, 0, b0+.02, b0+h, .0135 if not LOIN else .017, 'fonte'); fer_lance(x, 0, b0+h, .19 if not LOIN else .16)
        for z in (b0+.13, b0+h-.42, b0+h-.24): bx(-l/2, l/2, -.022, .022, z-.017, z+.017, 'fonte', .004, L=9)
        if not LOIN:
            for i in range(n-1): x = (X[i]+X[i+1])/2; tube([(x+.055*math.cos(t), 0, b0+h-.33+.055*math.sin(t)) for t in np.linspace(0, 2*pi, F_(12, 7))], .0075, 'fonte', 4, L=9)
            for i in range(n): lathe(X[i], 0, b0+.62, [(.0135, 0), (.024, .015), (.024, .04), (.0135, .055)], 'fonte', F_(7, 5), L=9)
        if poteau: bx(-l/2-.04, -l/2+.04, -.04, .04, b0-.02, b0+h+.10, 'fonte', .006, L=9); fer_lance(-l/2, 0, b0+h+.13, .26); LOIN or [bx(-l/2-.055, -l/2+.055, -.055, .055, z, z+.03, 'fonte', .005, L=9) for z in (b0, b0+h-.45, b0+h+.08)]
    pan(L_, B0, H, 19); G.objet(N('m_grih')); bx(-1.3, 1.3, -.09, .09, 0, .12, 'taille', .015, L=.9); pan(L_, .12, 2.7, 19)
    G.objet(N('m_grip')); lathe(0, 0, 0, [(.20, 0), (.20, .22), (.15, .28), (.11, .34)], 'fonte', F3(16, 9, 5), L=9); [lancette(x, y, .3, 2.75, .026) for x in (-.075, .075) for y in (-.075, .075)]; [bx(-.115, .115, -.115, .115, z, z+.05, 'fonte', .008, L=9) for z in (.62, 1.5, 2.4, 2.72)]; boule(0, 0, 2.90, .10, 'fonte', nu=F_(12, 7), nv=F_(8, 5))
    for r, e in ((.34, .050), (.20, .024)): tube([(r*math.cos(t), 0, 3.32+r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(29, 17, 9))], e, 'fonte', F3(9, 6, 4), L=9)
    LOIN or [tube([(.20*math.cos(t), 0, 3.32+.20*math.sin(t)), (.31*math.cos(t), 0, 3.32+.31*math.sin(t))], .012, 'fonte', 5, L=9) for t in np.arange(8)*pi/4]; boule(0, 0, 3.32, .055, 'fonte', nu=8, nv=6)
    G.objet(N('m_grvt')); l = 1.88   # le vantail du portail des véhicules : le bas tôlé, le haut à barreaux, la barre de renfort
    [bx(x-.03, x+.03, -.03, .03, .06, 2.45, 'fonte', .006, L=9) for x in (-l/2, l/2)]; [bx(-l/2, l/2, -.026, .026, z, z+.05, 'fonte', .005, L=9) for z in (.08, .95, 1.10, 2.10)]; bx(-l/2, l/2, -.008, .008, .10, .95, 'ferv', .002, L=9); LOIN or [profil([(x-.36, .2), (x+.36, .2), (x+.36, .86), (x-.36, .86)], [(0, .008), (.0, .024), (.03, .024), (.05, .008)], 'fonte', L=9) for x in (-.44, .44)]
    for x in np.linspace(-l/2+.12, l/2-.12, 13): lancette(x, 0, 1.1, 2.48, .0135 if not LOIN else .017); fer_lance(x, 0, 2.48)
    LOIN or [tube([(x+.05*math.cos(t), 0, 1.05+.05*math.sin(t)) for t in np.linspace(0, 2*pi, F_(11, 7))], .007, 'fonte', 4, L=9) for x in np.linspace(-l/2+.12, l/2-.12, 13)]
    G.objet(N('m_mat')); lathe(0, 0, 0, [(.24, 0), (.24, .10), (.15, .16), (.12, .30), (.075, .36), (.07, 5.), (.045, 10.35), (.06, 10.38), (.06, 10.42)], 'blanc', F3(14, 9, 5), L=9); boule(0, 0, 10.52, .11, 'or', nu=F3(14, 9, 5), nv=F3(10, 6, 3)); lisr([(.07, 0, 1.2), (.09, -.01, 5), (.06, 0, 10.2)], .006, 'voile', 3, F3(6, 3, 1)); LOIN or [bx(.05, .10, -.012, .012, z, z+.02, 'laiton', .003, L=9) for z in (1.1, 1.3)]
    G.objet(N('m_inter')); bx(-.09, .09, -.07, .07, 0, 1.5, 'zinc', .015, L=9); bx(-.11, .11, -.085, .085, 1.16, 1.52, 'zinc2', .015, L=9); LOIN or [bx(-.07, .07, -.092, -.08, 1.40, 1.48, 'noir', .002, L=9), [tube([(x, -.086, 1.30+.0), (x, -.09, 1.36)], .004, 'noir', 4, L=9) for x in np.linspace(-.05, .05, 6)], lathe_yb(0, -.085, 1.23)]
    G.objet(N('m_potl')); lathe(0, 0, 0, [(.10, 0), (.10, .03), (.075, .05), (.062, .10), (.055, .14), (.050, .74), (.060, .76), (.060, .80), (.040, .83), (.034, .86)], 'fonte', F3(16, 10, 6), L=9); boule(0, 0, .925, .078, 'fonte', nu=F3(14, 9, 6), nv=F3(10, 6, 4)); LOIN or [lathe(0, 0, z, [(.052, 0), (.066, .01), (.066, .025), (.052, .035)], 'fonte', F_(16, 10), L=9) for z in (.22, .66)]
def lathe_yb(x, y, z): tube([(x, y, z), (x, y-.02, z)], .022, 'laiton', 10, L=9)
def feuille(p, d, u, l, m):   # une feuille pliée le long de sa nervure
    d, u = np.asarray(d, float), np.asarray(u, float); d /= np.linalg.norm(d); s = np.cross(d, u); s /= np.linalg.norm(s)+1e-9; n = np.cross(s, d); p = np.asarray(p, float); V = [p, p+d*l*.5+s*l*.27+n*l*.05, p+d*l, p+d*l*.5-s*l*.27+n*l*.05, p+d*l*.5-n*l*.03]; G.add(V, [np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [4, 1, 0], [4, 2, 1], [4, 3, 2], [4, 0, 3]])], m, L=99, ang=180)
def haies():
    for k in range(3):   # un massif de laurier : le cœur sombre, les branches, les feuilles vernissées une à une
        G.objet(N(f'm_haie{k}')); R = np.random.default_rng(40+k); C = [(R.uniform(-.55, .55), R.uniform(-.18, .18), R.uniform(.42, .80), R.uniform(.34, .50)) for _ in range(6)]
        for x, y, z, r in C: boule(x, y, z, r*.72, 'laitue4', (1.05, .8, .95), F3(9, 7, 6), F3(7, 5, 4))
        LOIN or [tube([(x*.4, y*.3, 0), (x*.8, y*.7, z*.6), (x, y, z)], [.024, .015, .01], 'chenef', 4, L=9) for x, y, z, r in C[:4]]
        for i in range(F3(1900, 620, 120)):
            x, y, z, r = C[i % 6]; d = R.normal(size=3); d[2] = abs(d[2])*.9-.25; d /= np.linalg.norm(d); p = np.array([x, y, z])+d*r*np.array([1.05, .8, .95])*R.uniform(.86, 1.06)
            if p[2] < .04: continue
            feuille(p, d+R.normal(size=3)*.55, R.normal(size=3)+[0, 0, 1], R.uniform(.085, .14)*F3(1, 1.5, 2.9), ('laitue', 'laitue2', 'laitue3', 'laitue')[int(R.integers(4))])
        if not LOIN: [[feuille((x, -.42, z), (math.cos(t), -.4, math.sin(t)), (0, -1, 0), .05, 'rosef') for t in np.arange(5)*2*pi/5] for x, z in R.uniform((-.7, .4), (.7, 1.1), (F_(5, 2), 2))]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(82); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'rdc,etage,toits,grilles,haies').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'caserne'), sols={n: None for n in ('cr_et', 'cr_etn', 'cr_etb', 'cr_etm', 'cr_corn', 'cr_filet', 'cr_ban', 'cr_toit', 'cr_toitb', 'cr_ri0', 'cr_ri1', 'cr_ri2')}, vu=('verre_r', 'verre_f', 'verre_l'), r_l=.05, clair=.18)

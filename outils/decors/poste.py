# La gendarmerie de Saint-Tropez, années 60 : la pièce (tomettes, soubassement vert, quatre bureaux, armoires vitrées, carte du littoral en relief), le portemanteau, et la rue au soleil par la fenêtre à barreaux
#   python poste.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu, le sol à 0
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/soussol.py').read().split("\n# ---------- l'entrée")[0])
_lire('soussol.py', 'nappe_d(', '\n'); _lire('soussol.py', 'nappe_y(', '\n')
for n, c, k in (('to1', '#a4512f', {}), ('to2', '#8f4026', {}), ('to3', '#b5653c', {}), ('sbj', '#6e4a38', {}), ('fe1', '#4f789e', {}), ('fe2', '#3d6183', {}), ('bak', '#141416', {}), ('ivo', '#e6dcc0', {}), ('pap', '#f1ebd8', {}), ('pa2', '#e9d99a', {}), ('pa3', '#dbe5ee', {}), ('ecr', '#4a4a48', {}), ('kep', '#1b2747', {}), ('kro', '#8e1b28', {}), ('rou', '#c12531', {}), ('ble', '#24418e', {}), ('cui', '#6b3f22', {}), ('vlp', '#2b5a40', {}), ('lie', '#b98f5d', {}), ('por', '#f2f1ea', {}), ('mer', '#7fa9c4', {}), ('ter', '#dccb9c', {}), ('col', '#a9b27e', {}), ('rot', '#b4533a', {}), ('arc1', '#7a3b2a', {}), ('arc2', '#3f5a45', {}), ('arc3', '#2e4468', {}), ('eti', '#f3ecd2', {}), ('cord', '#c7a878', {}),
    ('fa1', '#edbd6c', dict(tex='enduit', ech=3)), ('fa2', '#e6a28c', dict(tex='enduit', ech=3)), ('fa3', '#f3d68d', dict(tex='enduit', ech=3)), ('fa4', '#dd9670', dict(tex='enduit', ech=3)), ('fa5', '#f1cfae', dict(tex='enduit', ech=3)), ('clo', '#e9b04c', dict(tex='enduit', ech=3)), ('vo1', '#3f8560', {}), ('vo2', '#3a76a4', {}), ('vo3', '#7f9c8a', {}), ('gen', '#d98a5c', {}), ('tu1', '#c9693f', {}), ('tu2', '#b5562f', {}), ('tu3', '#d98556', {}), ('chx', '#f4ead6', dict(tex='enduit', ech=3)), ('nui', '#2c3138', {}), ('rue', '#d9d0c0', dict(tex='bitume', ech=3)), ('dal', '#d8cdb6', dict(tex='dalle', ech=3)), ('plt', '#b3a78c', {}), ('pl2', '#8f8468', {}), ('fe_', '#5f9440', {}), ('fg_', '#7cae4d', {}), ('fh_', '#477a35', {}), ('bou', '#c62f7d', {}), ('col2', '#7f9a5e', {})): mat(n, c, **k)
H = 3.3; X0, X1, Y0, Y1 = -4.0, 4.0, -3.5, 3.5; FY, FZ, FW, FH = -1.35, 1.62, 1.15, 1.30; NP = 'b_po'
def cad(w, h, z, y0, y1, m, e=.04): [lz(-w, w, y0, y1, *sorted((z+s*h, z+s*(h-e))), m, .005) for s in S2]; [lz(*sorted((s*w, s*(w-e))), y0, y1, z-h+e, z+h-e, m, .005) for s in S2]   # un cadre, contre un mur (vu de -y)
def mur_a(rz, x, y): return G.at(x, y, 0, rz=rz)   # au mur du fond : 0 ; à droite : -pi/2 ; à la porte : pi ; à gauche : pi/2
def tomettes():
    r = .085; dx, dy = r*math.sqrt(3), r*1.5; V = {m: ([], []) for m in ('to1', 'to2', 'to3')}; R = np.random.default_rng(3); nappe([[(x, y, .004) for x in (X0, X1)] for y in (Y0, Y1)], 'sbj', vers=(0, 0, 1), L=9)
    for j in range(int(7/dy)+2):
        for i in range(int(8/dx)+2):
            cx, cy = X0+i*dx+(j % 2)*dx/2, Y0+j*dy; m = ('to1', 'to1', 'to2', 'to3')[R.integers(4)]; W, F = V[m]; k = len(W); z = .010+R.random()*.002; W += [(min(X1, max(X0, cx+(r-.004)*math.sin(a))), min(Y1, max(Y0, cy+(r-.004)*math.cos(a))), z) for a in np.arange(6)*pi/3]; F.append([k+5-q for q in range(6)])
    for m, (W, F) in V.items(): G.add(W, [np.array(F)], m, L=9)
def globe_p(x, y):   # le globe d'opaline au bout de sa tige de laiton
    lathe(x, y, H-.05, [(.07, .05), (.07, .03), (.03, 0), (.012, -.01)], 'lai', F3(18, 11, 7), L=9); tube([(x, y, H-.05), (x, y, H-.52)], .010, 'lai', 7, L=9); lathe(x, y, H-.58, [(.05, 0), (.065, .03), (.05, .07), (.015, .09)], 'lai', F3(18, 11, 7), L=9); lathe(x, y, H-.86, [(0, 0), (.08, .012), (.135, .06), (.155, .13), (.135, .20), (.085, .25), (.05, .29)], 'lampe', F3(40, 22, 12), L=9); LAMPES[NP] = LAMPES.get(NP, [])+[(x, y, H-1.0)]
def chaise(x, y, rz):   # la chaise de bistrot en bois courbé, son assise cannée
    with G.at(x, y, 0, rz=rz):
        k = F3(26, 16, 10); A = np.arange(k+1)*2*pi/k; tube([(.205*math.cos(a), .205*math.sin(a), .455) for a in A], .017, 'cui', F3(8, 6, 4), L=9); nappe_d(.196, .196, .448, .458, 'bo3'); tube([(.150*math.cos(a), .150*math.sin(a), .27) for a in A], .009, 'cui', 5, L=9)
        LOIN or [tube([(-.19*math.cos(t), .19*math.sin(t), .4595), (.19*math.cos(t), .19*math.sin(t), .4595)], .0016, 'bo1', 3, L=9) for t in np.linspace(-1.2, 1.2, 9)]
        for sx in S2: tube([(sx*.145, -.145, .45), (sx*.165, -.170, .22), (sx*.185, -.195, 0)], .015, 'cui', 6, L=9); lisr([(sx*.205, .245, 0), (sx*.175, .185, .24), (sx*.165, .165, .46), (sx*.185, .205, .74), (sx*.130, .235, .93), (0, .245, .985)], .014, 'cui', 6, 5)
        lisr([(-.105, .175, .46), (-.115, .205, .70), (-.06, .225, .84), (0, .228, .865), (.06, .225, .84), (.115, .205, .70), (.105, .175, .46)], .010, 'cui', 6, 5)
def telephone(x, y, z, rz, m='bak'):   # le téléphone à cadran
    with G.at(x, y, z, rz=rz):
        nappe([[(w*cx, d*cy+e, h) for cx, cy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for w, d, h, e in ((.105, .10, 0, 0), (.105, .10, .02, 0), (.085, .075, .07, .015), (.055, .045, .10, .03), (0, 0, .10, .03))], m, L=9); lathe_t((0, -.056, .056), (0, -.80, .60), [(.052, 0), (.052, .006), (.030, .010), (0, .012)], 'ivo'); LOIN or [boule(.040*math.cos(a), -.062-.018*math.sin(a)*.0-.0+.024*math.sin(a), .064+.032*math.sin(a), .0055, 'bak', nu=6, nv=4) for a in np.arange(10)*2*pi/12+.4]
        lisr([(-.105, .03, .128), (-.05, .03, .146), (.05, .03, .146), (.105, .03, .128)], .013, m, F3(9, 6, 4), 5); [lathe(s*.105, .03, .092, [(.022, 0), (.030, .008), (.026, .030), (.014, .040)], m, F3(12, 8, 5), L=9) for s in S2]; [lz(*sorted((s*.045, s*.058)), .015, .045, .09, .132, m, .004) for s in S2]; lisr([(-.105, .05, .10), (-.15, .10, .03), (-.12, .16, .008), (-.02, .20, .006)], .004, m, 5, 5)
def lathe_t(p, d, prof, m): d = np.array(d, float); d /= np.linalg.norm(d); a = np.cross(d, (1, 0, 0) if abs(d[0]) < .9 else (0, 1, 0)); a /= np.linalg.norm(a); b = np.cross(d, a); k = F3(20, 12, 8); nappe([[tuple(np.array(p)+d*h+r*(math.cos(t)*a+math.sin(t)*b)) for t in np.linspace(0, 2*pi, k+1)] for r, h in prof], m, L=9)
def machine(x, y, z, rz):   # la machine à écrire : ses touches, sa corbeille, le chariot, la feuille engagée
    with G.at(x, y, z, rz=rz):
        nappe([[(w*cx, d0+(d1-d0)*cy, h+(hz*cy)) for cx, cy in ((-1, 0), (1, 0), (1, 1), (-1, 1), (-1, 0))] for w, d0, d1, h, hz in ((.165, -.17, .15, 0, 0), (.168, -.17, .15, .03, .0), (.160, -.16, .15, .045, .06), (.140, -.03, .14, .10, .02), (0, .05, .05, .12, 0))], 'ecr', L=9)
        for r in range(4):
            for c in range(10 if not LOIN else 0): px, py, pz = -.118+c*.026+r*.006, -.145+r*.030, .055+r*.013; tube([(px, py, pz-.02), (px, py, pz)], .0085, 'ivo' if (r+c) % 11 else 'rou', F3(8, 6, 4), L=9)
        bx(-.08, .08, -.168, -.155, .046, .056, 'acn', .004, 9); lathe_ax((0, .085, .145), (1, 0, 0), .021, .33, 'noi'); [lathe_ax((s*.178, .085, .145), (1, 0, 0), .020, .022, 'acn') for s in S2]; bx(-.17, .17, .10, .135, .115, .150, 'acn', .008, 9); tube([(-.17, .07, .15), (-.215, .03, .175)], .005, 'aci', 5, L=9); [lathe(s*.06, .03, .118, [(.030, 0), (.030, .012), (0, .014)], 'acn', F3(14, 9, 6), L=9) for s in S2]
        nappe([[(sx*.105, .085+.022*math.cos(t)+u, .145+.022*math.sin(t)+v) for sx in S2] for t, u, v in ((-.6, 0, 0), (.3, 0, 0), (1.2, 0, 0), (1.5, .015, .10), (1.5, .045, .19))], 'pap', double=True, L=9); LOIN or [bx(-.08, .08-.03*(k % 3), .0995+.0025*k, .1005+.0025*k, .180+k*.013, .1815+k*.013, 'ecr', .0003, 9) for k in range(6)]
def lampe_b(x, y, z, rz):   # la lampe de bureau à col courbé, l'abat-jour vert
    with G.at(x, y, z, rz=rz): lathe(0, 0, 0, [(.085, 0), (.085, .010), (.060, .022), (.014, .034)], 'lai', F3(20, 12, 8), L=9); lisr([(0, 0, .03), (0, .01, .22), (0, -.03, .36), (0, -.13, .385)], .009, 'lai', 6, 6); lathe_t((0, -.13, .39), (0, -.35, -1), [(.022, -.03), (.035, 0), (.075, .05), (.095, .09), (.090, .088), (.070, .05), (0, .02)], 'vlp'); boule(0, -.155, .325, .026, 'lampe', nu=10, nv=7); LAMPES[NP].append((x, y, z+.18)) if 0 else None
def bureau(x, y, rz, *o):   # le bureau ministre : deux caissons à tiroirs, panneaux moulurés, sous-main de cuir ; local : l'assise du côté -y
    with G.at(x, y, 0, rz=rz):
        [bx(-.80+k*.40, -.40+k*.40-.0015, -.40, .40, .750, .785, 'bo1' if k % 2 else 'bo3', .005, .5) for k in range(4)]; [lz(-.815, .815, *sorted((s*.40, s*.418)), .742, .787, 'bo2', .008) for s in S2]; [lz(*sorted((s*.80, s*.818)), -.40, .40, .742, .787, 'bo2', .008) for s in S2]
        for s in S2:
            a, b = sorted((s*.77, s*.36)); bx(a, b, -.36, .36, .05, .742, 'bo1', .006, .5); bx(a-.012, b+.012, -.372, .372, 0, .07, 'bo2', .010, 9); c = (a+b)/2
            for k, (z, h) in enumerate(((.10, .22), (.34, .13), (.49, .11), (.62, .10))): bx(a+.025, b-.025, -.378, -.36, z, z+h, 'bo3', .006, 9); bx(a+.045, b-.045, -.384, -.37, z+.02, z+h-.02, 'bo1', .006, 9); lisr([(c-.05, -.386, z+h*.55), (c-.045, -.405, z+h*.5), (c, -.410, z+h*.42), (c+.045, -.405, z+h*.5), (c+.05, -.386, z+h*.55)], .0045, 'lai', 5, 4); lathe_y0(c, -.386, z+h*.8, [(.008, 0), (.008, .003), (0, .003)], 'lai') if k == 3 else None
            lz(*sorted((s*.77, s*.785)), -.28, .28, .16, .66, 'bo3', .010); bx(a+.05, b-.05, .358, .376, .15, .67, 'bo3', .010, 9)
        bx(-.36, .36, -.355, -.335, .63, .742, 'bo1', .005, 9); lisr([(-.05, -.357, .70), (-.045, -.378, .69), (0, -.382, .68), (.045, -.378, .69), (.05, -.357, .70)], .0045, 'lai', 5, 4); bx(-.36, .36, .30, .33, .10, .742, 'bo3', .005, 9); bx(-.30, .30, -.35, .02, .787, .791, 'vlp', .003, 9); [bx(*q, .788, .7945, 'cui', .003, 9) for q in ((-.31, -.24, -.355, .025), (.24, .31, -.355, .025))]
        Z = .787
        if 'machine' in o: machine(-.02, -.10, Z+.006, 0)
        if 'tel' in o: telephone(.60, .10, Z, -.35)
        if 'teli' in o: telephone(.60, .10, Z, -.35, 'ivo')
        if 'lampe' in o: lampe_b(-.62, .22, Z, .5)
        if 'papiers' in o:
            for k in range(4):
                with G.at((-.54, -.52, -.08, .06)[k], (.0, .02, -.18, -.16)[k], Z+(.006, .014, .007, .009)[k], rz=(-.12, .10, .06, -.18)[k]): bx(-.105, .105, -.148, .148, 0, .006, ('pa3', 'pap', 'pap', 'pa2')[k], .001, 9); LOIN or [bx(-.08, .08-.05*(q % 4 == 3), .10-q*.022, .103-q*.022, .006, .0066, 'ecr', .0001, 9) for q in range(10)]
            tube([(.12, -.06, Z+.018), (.24, -.12, Z+.018)], .0045, 'bak', 6, L=9)
        if 'cachets' in o:   # le tourniquet à tampons, l'encrier
            lathe(.42, .24, Z, [(.05, 0), (.05, .008), (.008, .014), (.008, .13), (.012, .14), (0, .15)], 'lai', F3(14, 9, 6), L=9); [(tube([(.42+.045*math.cos(a), .24+.045*math.sin(a), Z+.05), (.42+.045*math.cos(a), .24+.045*math.sin(a), Z+.115)], .009, 'bo2', 6, L=9), bx(.42+.045*math.cos(a)-.014, .42+.045*math.cos(a)+.014, .24+.045*math.sin(a)-.014, .24+.045*math.sin(a)+.014, Z+.035, Z+.055, 'bo1', .003, 9)) for a in np.arange(6)*pi/3]; lz(.12, .30, .20, .30, Z, Z+.016, 'bo2', .005); [lathe(.165+k*.09, .25, Z+.014, [(.026, 0), (.028, .03), (.016, .036), (.016, .042)], ('ble', 'rou')[k], F3(12, 8, 5), L=9) for k in (0, 1)]
def armoire(x, y, k):   # l'armoire de tôle bleue à deux portes vitrées, ses tablettes garnies
    with mur_a(pi/2, x, y):
        W, D, T = .50, .52, 2.02
        for q in ((-W, -W+.02, -D, 0, 0, T), (W-.02, W, -D, 0, 0, T), (-W, W, -.02, 0, 0, T), (-W, W, -D, 0, T-.03, T), (-W, W, -D, 0, .06, .12)): bx(*q, 'fe1', .004, .6)
        bx(-W+.02, W-.02, -D+.03, 0, 0, .07, 'noi', .004, 9); bx(-W-.012, W+.012, -D-.012, 0, T, T+.03, 'fe2', .008, 9)
        for z in (.58, 1.03, 1.48): bx(-W+.02, W-.02, -D+.05, -.02, z, z+.018, 'fe2', .003, .6)
        for s in S2:
            a, b = sorted((s*.004, s*(W-.004))); bx(a, b, -D-.022, -D-.002, .10, .56, 'fe1', .005, 9); [bx(a+.10, b-.10, -D-.028, -D-.02, .20+q*.035, .212+q*.035, 'fe2', .002, 9) for q in range(6)]
            for q in ((a, a+.05, .56, T-.03), (b-.05, b, .56, T-.03), (a, b, .56, .60), (a, b, T-.08, T-.03), (a, b, 1.28, 1.31)): bx(q[0], q[1], -D-.022, -D-.002, q[2], q[3], 'fe1', .004, 9)
            tube([(s*.03, -D-.02, 1.08), (s*.03, -D-.05, 1.08), (s*.03, -D-.05, .98)], .006, 'aci', 6, L=9); [tube([(s*(W-.004), -D-.022, z), (s*(W-.004), -D-.022, z+.07)], .007, 'aci', 6, L=9) for z in (.25, 1.0, 1.75)]
        R = np.random.default_rng(k)
        for i, z in enumerate((.598, 1.048, 1.498)):
            t = (i+k) % 4
            if t == 0: archives(-W+.05, W-.08, z, .30, -.10-.24, R)
            if t == 1: [kepi(xk, -.26, z) for xk in (-.28, 0, .28)]
            if t == 2: [(tube([(xk+.09*math.cos(a), -.26+.09*math.sin(a), z+.02+q*.022) for a in np.linspace(0, 2*pi, F3(18, 12, 7))], .011, 'cord', 5, L=9)) for xk in (-.28,) for q in range(4)]; [(lathe(xk, -.24, z, [(.05, 0), (.05, .16), (.058, .17), (.058, .21), (0, .215)], 'ecr', F3(16, 10, 6), L=9), lathe_y0(xk, -.29, z+.10, [(.034, 0), (.034, .010), (0, .014)], 'ivo')) for xk in (0, .13)]; [tube([(.34+.032*math.cos(a)+e, -.28, z+.036+.032*math.sin(a)) for a in np.linspace(0, 2*pi, 14)], .005, 'aci', 5, L=9) for e in (-.04, .045)]
            if t == 3: [bx(-W+.08+q*.0, .10, -.40, -.12, z+q*.035, z+q*.035+.032, ('pap', 'pa2', 'pa3', 'arc1')[q % 4], .003, 9) for q in range(6)]; boite_a(.30, z)
def boite_a(x, z): bx(x-.13, x+.13, -.38, -.12, z, z+.20, 'ble', .008, 9); bx(x-.135, x+.135, -.385, -.115, z+.17, z+.21, 'fe2', .006, 9); bx(x-.035, x+.035, -.386, -.378, z+.07, z+.095, 'por', .001, 9); bx(x-.0125, x+.0125, -.386, -.378, z+.048, z+.117, 'por', .001, 9)
def archives(a, b, z, h, y, R):   # les classeurs de toile, leurs étiquettes, leurs œillets
    x = a
    while x < b-.05: w = R.uniform(.052, .085); hh = h*R.uniform(.88, 1.0); bx(x, x+w-.003, y, y+.25, z, z+hh, ('arc1', 'arc2', 'arc3', 'arc1', 'noi')[R.integers(5)], .006, 9); bx(x+.010, x+w-.013, y-.003, y+.001, z+hh*.52, z+hh*.84, 'eti', .001, 9); LOIN or (lathe_y0(x+w/2, y, z+hh*.22, [(.012, 0), (.012, .003), (.007, .003)], 'aci'), [bx(x+.016, x+w-.020, y-.0036, y-.002, z+hh*(.60+q*.06), z+hh*(.61+q*.06), 'ecr', .0001, 9) for q in range(3)]); x += w
def kepi(x, y, z, rz=0):   # le képi : turban, bandeau, galon, jugulaire, grenade, visière vernie
    with G.at(x, y, z, rz=rz):
        k = F3(24, 14, 9); A = np.linspace(0, 2*pi, k+1); nappe([[(r*math.cos(a), r*1.12*math.sin(a)+d, h) for a in A] for r, h, d in ((.090, 0, 0), (.091, .045, 0), (.088, .046, 0), (.084, .098, .008), (.080, .104, .008), (.074, .098, .008), (0, .096, .008))], 'kep', L=9); tube([(.0915*math.cos(a), .1025*math.sin(a), .046) for a in A], .0028, 'lai', 4, L=9); tube([(.083*math.cos(a), .093*math.sin(a)+.008, .102) for a in A], .0026, 'lai', 4, L=9)
        T = np.linspace(pi*1.12, pi*1.88, F3(14, 9, 6)); nappe([[((.090+e)*math.cos(a), (.1005+e*1.1)*math.sin(a), .006-f) for a in T] for e, f in ((0, 0), (.022, .012), (.045, .030))], 'bak', double=True, L=9); lisr([(-.090, -.030, .014), (0, -.106, .012), (.090, -.030, .014)], .004, 'lai', 5, 6); boule(0, -.099, .070, .010, 'lai', (1, .6, 1), 8, 6); [lisr([(0, -.099, .078), (q*.007, -.100, .088), (q*.010, -.098, .094)], .002, 'lai', 4, 3) for q in (-1, 0, 1)]
def piece():
    G.objet(N(NP)); tomettes()
    mur_s('x', Y1, X0, X1, -1); mur_s('x', Y0, X0, X1, 1); mur_s('y', X0, Y0, Y1, 1)
    # le mur de la fenêtre : le soubassement passe dessous, l'enduit s'ouvre, l'embrasure s'évase
    a, b, z0, z1 = FY-FW/2, FY+FW/2, FZ-FH/2, FZ+FH/2
    for u0, u1 in ((Y0, a), (b, Y1)): bx(X1-.010, X1+.03, u0, u1, 1.36, H, 'mvh', .004, .55); bx(X1-.012, X1+.03, u0, u1, 0, 1.32, 'mvb', .004, .55); bx(X1-.020, X1, u0, u1, 1.31, 1.37, 'mvl', .004, 2)
    bx(X1-.012, X1+.03, a, b, 0, z0, 'mvb', .004, .55); bx(X1-.010, X1+.03, a, b, z1, H, 'mvh', .004, .55); bx(X1-.030, X1, Y0, Y1, 0, .13, 'mvl', .012, 2)
    for q in ((X1, X1+.35, a-.04, a, z0, z1), (X1, X1+.35, b, b+.04, z0, z1), (X1, X1+.35, a, b, z1, z1+.04)): bx(*q, 'mvh', .004, .5)
    bx(X1-.10, X1+.35, a-.12, b+.12, z0-.05, z0, 'por', .014, 9); [bx(X1-.035, X1, *sorted((e, e+s*.09)), z0, z1+.09, 'bo1', .010, 9) for e, s in ((a, -1), (b, 1))]; bx(X1-.035, X1, a-.09, b+.09, z1, z1+.09, 'bo1', .010, 9)
    # les deux battants à petits bois, ouverts vers l'intérieur ? non : fermés, l'espagnolette au milieu
    for s in S2:
        u0, u1 = sorted((FY+s*.004, FY+s*FW/2)); xx = X1+.10
        for q in ((u0, u0+.045, z0, z1), (u1-.045, u1, z0, z1), (u0, u1, z0, z0+.06), (u0, u1, z1-.05, z1), (u0, u1, z0+FH*.36, z0+FH*.36+.025), (u0, u1, z0+FH*.68, z0+FH*.68+.025)): bx(xx, xx+.045, *q, 'bo1', .006, 9)
    tube([(X1+.095, FY, z0+.05), (X1+.095, FY, z1-.05)], .007, 'aci', 6, L=9); tube([(X1+.095, FY, FZ), (X1+.06, FY+.01, FZ), (X1+.055, FY+.09, FZ-.03)], .008, 'aci', 6, L=9); LAMPES[NP] = LAMPES.get(NP, [])+[(X1-.35, FY, FZ)]
    for u in np.linspace(a+.09, b-.09, 6): tube([(X1+.28, u, z0-.02), (X1+.28, u, z1+.03)], .011, 'fonte', 7, L=9); LOIN or boule(X1+.28, u, FZ, .020, 'fonte', nu=8, nv=5)
    for z in (z0+.22, z1-.22): bx(X1+.268, X1+.292, a, b, z-.012, z+.012, 'fonte', .002, 9)
    # plafond : la rosace des deux globes, la corniche à doucine
    nappe([[(x, y, H-.005) for x in np.linspace(X0, X1, 12)] for y in np.linspace(Y0, Y1, 11)], 'pfd', vers=(0, 0, -1), L=.7); P = [(0, -.17), (.018, -.165), (.022, -.13), (.055, -.10), (.075, -.05), (.12, -.032), (.125, 0)]
    for rz, x, y, l in ((0, 0, Y1, 4), (pi, 0, Y0, 4), (pi/2, X0, 0, 3.5), (-pi/2, X1, 0, 3.5)):
        with mur_a(rz, x, y): nappe([[(u, -e, H+h) for u in np.linspace(-l, l, 10)] for e, h in P], 'pfd', vers=(0, -1, -.4), L=9)
    for x in (-1.9, 1.9): lathe(x, 0, H-.055, [(.06, .012), (.07, .010), (.14, .012), (.20, .032), (.24, .020), (.29, .030), (.30, .05)], 'pfd', F3(30, 18, 10), L=9); globe_p(x, 0)
    # la porte de la cour, à carreaux de verre cathédrale
    with mur_a(pi, -2.5, Y0):
        for s in S2: bx(*sorted((s*.52, s*.64)), -.045, 0, 0, 2.42, 'bo1', .012, 9); bx(*sorted((s*.55, s*.61)), -.058, -.04, .16, 2.38, 'bo3', .008, 9); bx(*sorted((s*.51, s*.65)), -.06, 0, 0, .16, 'bo2', .010, 9)
        bx(-.64, .64, -.045, 0, 2.32, 2.42, 'bo1', .012, 9); bx(-.68, .68, -.075, 0, 2.42, 2.46, 'bo2', .012, 9); [bx(*sorted((s*.52, s*.40)), -.032, -.004, .02, 2.32, 'bo2', .005, 9) for s in S2]; [bx(-.52, .52, -.032, -.004, z, z+h, 'bo2', .005, 9) for z, h in ((.02, .20), (.98, .14), (2.20, .12))]; bx(-.40, .40, -.014, -.004, .22, .98, 'bo2', .004, 9); bx(-.33, .33, -.026, -.010, .29, .91, 'bo1', .016, 9)
        for x in (-.135, .135): bx(x-.012, x+.012, -.030, -.006, 1.12, 2.20, 'bo2', .004, 9)
        for z in (1.47, 1.83): bx(-.40, .40, -.030, -.006, z-.012, z+.012, 'bo2', .004, 9)
        R = np.random.default_rng(8); n = F3(34, 18, 8); nappe([[(x, -.012-.003*R.random(), z) for x in np.linspace(-.40, .40, n)] for z in np.linspace(1.12, 2.20, n)], 'pa3', vers=(0, -1, 0), L=9); lz(.42, .49, -.040, -.03, .98, 1.22, 'lai', .004); tube([(.455, -.036, 1.13), (.455, -.085, 1.13), (.345, -.085, 1.125)], .010, 'lai', 7, L=9); lathe_y0(.455, -.040, 1.03, [(.009, 0), (.009, .003), (0, .003)], 'noi'); [tube([(-.525, -.045, z), (-.525, -.045, z+.10)], .010, 'lai', 7, L=9) for z in (.25, 1.15, 2.0)]; bx(-.60, .60, -.30, -.02, .010, .022, 'cord', .004, 9)
        plaque_m('SORTIE', 0, 2.62, .52, .15, 'por', 'rou')
        with G.at(-1.05, 0, 0): lz(-.24, .24, -.022, 0, 1.42, 1.84, 'bo1', .008); [(tube([(-.17+c*.085, -.022, 1.76-r*.12), (-.17+c*.085, -.045, 1.755-r*.12), (-.17+c*.085, -.047, 1.77-r*.12)], .003, 'lai', 5, L=9), (r+c) % 3 and cle(-.17+c*.085, -.046, 1.75-r*.12)) for r in range(3) for c in range(5)]   # le tableau des clés
    # au mur du fond : la plaque, la cocarde et ses drapeaux, l'étagère d'archives ; la carte du littoral ; l'horloge
    with mur_a(0, 2.2, Y1):
        plaque_m('GENDARMERIE NATIONALE', 0, 2.62, 1.90, .30, 'ema', 'bla', .088); [drapeau_m(s) for s in S2] if 0 else None
        for z in (1.50, 1.92): bx(-1.02, 1.02, -.32, 0, z, z+.03, 'bo1', .006, .6); [profil_c(s*.86, z) for s in S2]
        R = np.random.default_rng(12); archives(-1.0, 1.0, 1.53, .33, -.29, R); archives(-1.0, .30, 1.95, .33, -.29, R); boite_a(.62, 1.95); kepi(.88, -.16, 1.95, .4)
    with mur_a(0, -1.6, Y1): carte()
    with mur_a(0, .55, Y1): lathe_y0(0, 0, 2.35, [(.205, 0), (.205, .045), (.190, .062), (.170, .062)], 'bo2'); lathe_y0(0, 0, 2.35, [(.171, .058), (.170, .064), (0, .064)], 'ivo'); [lz(-.004*(3 if k % 3 == 0 else 1), .004*(3 if k % 3 == 0 else 1), 0, .001, 0, 0, 'noi') if 0 else bat(k) for k in range(12)]
    # à gauche : trois armoires, le lavabo, sa glace, la serviette
    for k in range(3): armoire(X0, 2.2-k*1.05, k)
    with mur_a(pi/2, X0, -1.6): lavabo()
    # à droite : le tableau de service, la défense d'afficher, le radiateur sous la fenêtre
    with mur_a(-pi/2, X1-.014, .5): tableau_l()
    with mur_a(-pi/2, X1, 2.35): plaque_m("DÉFENSE D'AFFICHER", 0, 2.10, .80, .30, 'por', 'ble', .052, 'LOI DU 29 JUILLET 1881')
    radiateur(X1-.015, FY, -pi/2, 14); inter(-1.75, Y0, pi); extincteur(-3.35, Y0, pi)
    # les bureaux et leurs chaises, aux mêmes places
    bureau(-1.5, .3, pi, 'machine', 'tel', 'lampe'); bureau(1.5, .3, pi, 'papiers', 'teli', 'cachets'); bureau(2.2, 2.8, 0, 'papiers', 'lampe'); bureau(.3, -2.15, 0, 'machine', 'cachets')
    chaise(-1.5, 1.05, 0); chaise(1.5, 1.05, 0); chaise(2.2, 2.05, pi+.2); chaise(.3, -2.9, pi)
    for x, y in ((-2.48, .50), (.95+.35, -2.42)): corbeille(x, y)
def cle(x, y, z): tube([(x+.010*math.cos(a), y, z-.012+.010*math.sin(a)) for a in np.linspace(0, 2*pi, 9)], .0022, 'aci', 4, L=9); tube([(x, y, z-.022), (x, y, z-.060)], .0024, 'aci', 4, L=9); bx(x, x+.010, y-.001, y+.001, z-.060, z-.048, 'aci', .0005, 9); lz(x+.006, x+.024, y-.004, y-.002, z-.044, z-.018, 'rou', .001)
def bat(k): a = k*pi/6; r = .142; tube([(r*math.sin(a), -.065, 2.35+r*math.cos(a)), ((r-(.030 if k % 3 == 0 else .016))*math.sin(a), -.065, 2.35+(r-(.030 if k % 3 == 0 else .016))*math.cos(a))], .0045 if k % 3 == 0 else .0025, 'noi', 4, L=9)
def profil_c(x, z): G.add([(x+s*.014, y, zz) for s in S2 for y, zz in ((0, z), (-.26, z), (-.25, z-.03), (-.10, z-.07), (-.04, z-.16), (0, z-.20))], [np.array([[0, 1, 2, 3, 4, 5]]), np.array([[11, 10, 9, 8, 7, 6]]), np.array([[i, 6+i, 6+(i+1) % 6, (i+1) % 6] for i in range(6)])], 'bo2', L=9, ang=30)
def plaque_m(t, x, z, l, h, fd, enc, corps=None, t2=None):   # une plaque d'émail bombée, son listel, ses vis
    c = corps or h*.46; nappe([[(x+u*l/2, -.018-.010*math.cos(u*pi/2)*math.cos(v*pi/2), z+v*h/2) for u in np.linspace(-1, 1, 12)] for v in np.linspace(-1, 1, 6)], fd, vers=(0, -1, 0), L=9); [lz(x-l/2, x+l/2, -.024, 0, *sorted((z+s*h/2, z+s*(h/2-.012))), enc, .003) for s in S2]; [lz(*sorted((x+s*l/2, x+s*(l/2-.012))), -.024, 0, z-h/2, z+h/2, enc, .003) for s in S2]
    lettres(t, x, -.028, z-c*.37+(h*.12 if t2 else 0), c, .003, enc, 'LiberationSans-Bold.ttf', 1.02); t2 and lettres(t2, x, -.028, z-h*.30, c*.72, .003, enc, 'LiberationSans-Bold.ttf', 1.02); [boule(x+a*(l/2-.028), -.022, z+b*(h/2-.028), .006, 'aci', nu=6, nv=4) for a in S2 for b in S2]
def carte():   # le golfe de Saint-Tropez en relief : la mer, la presqu'île, les collines, les routes, les villes
    W, HH, zc = .86, .60, 1.93; cad(W, HH, zc, -.040, 0, 'bo2', .05); cad(W-.05, HH-.05, zc, -.030, 0, 'lai', .010); lz(-W+.05, W-.05, -.012, 0, zc-HH+.05, zc+HH-.05, 'mer', .001, .12)
    C = [(-.80, .54), (.80, .54), (.80, .36), (.66, .31), (.60, .25), (.50, .27), (.43, .20), (.31, .17), (.20, .10), (.12, .11), (.02, .02), (-.08, .04), (-.17, -.03), (-.12, -.09), (.02, -.08), (.13, -.05), (.17, -.10), (.27, -.09), (.31, -.17), (.26, -.24), (.29, -.33), (.22, -.40), (.12, -.38), (.02, -.44), (-.08, -.38), (-.20, -.41), (-.30, -.34), (-.42, -.38), (-.55, -.31), (-.66, -.36), (-.80, -.32)]
    n = len(C); G.add([(x, y, zc+z) for y in (-.020, -.010) for x, z in C], [np.array([list(range(n))[::-1]]), np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)])], 'ter', L=9, ang=30); tube([(x, -.020, zc+z) for x, z in C[2:]], .003, 'bo2', 4, L=9)
    R = np.random.default_rng(6)
    for x, z in ((-.62, .34), (-.45, .42), (-.30, .30), (-.52, .18), (-.12, .40), (.08, .33), (.28, .42), (.46, .43), (-.64, .02), (-.42, -.04), (-.50, -.18), (-.02, -.22), (.10, -.27), (.16, -.19), (-.16, -.26), (-.33, -.20)): boule(x, -.018, zc+z, R.uniform(.045, .085), 'col', (1.2, .16, .85), 10, 6)
    [lisr([(x, -.024, zc+z) for x, z in P], .0028, 'rou', 4, 4) for P in ([(-.80, -.20), (-.62, -.12), (-.30, .06), (-.18, .0), (-.08, -.12), (.06, -.13), (.14, -.12)], [(-.30, .06), (-.10, .10), (.08, .17), (.36, .24), (.60, .33), (.80, .42)], [(-.30, .06), (-.40, .24), (-.60, .50)])]
    for t, x, z, q in (('SAINT-TROPEZ', .33, -.05, .030), ('Ramatuelle', .04, -.31, .024), ('Gassin', -.20, -.16, .022), ('Cogolin', -.44, .08, .022), ('Sainte-Maxime', .20, .22, .024), ('Grimaud', -.36, .17, .022), ('Fréjus', .62, .39, .024), ('Le Lavandou', -.62, -.26, .022)): boule(x-(.0 if t[0] == 'S' else 0), -.026, zc+z-.012, .0065, 'rou', nu=6, nv=4); lettres(t, x, -.026, zc+z+.004, q, .002, 'noi', 'LiberationSerif-BoldItalic.ttf', 1.0)
    lettres('MER MÉDITERRANÉE', .52, -.014, zc-.44, .030, .002, 'ble', 'LiberationSerif-Italic.ttf', 1.3); lettres('LITTORAL VAROIS', -.42, -.026, zc+.485, .038, .002, 'noi', 'LiberationSerif-Bold.ttf', 1.1); [G.add([(.68, -.016, zc-.22), (.68+.075*r*math.sin(a), -.016, zc-.22+.075*r*math.cos(a)), (.68+.016*math.sin(a+.8), -.016, zc-.22+.016*math.cos(a+.8))], [np.array([[0, 2, 1]])], 'ble' if k % 2 else 'rou', L=9) for k in range(8) for a, r in ((k*pi/4, 1 if k % 2 == 0 else .6),)]
def lavabo():
    k = F3(26, 16, 10); T = np.linspace(-pi/2, pi/2, k); O = lambda r, z, d=0: [(r*.95*math.sin(t), -.02-(r*.86*math.cos(t)) if abs(t) < pi/2-.001 else -.02, z) for t in T]; nappe([O(.14, .60), O(.22, .68), (O(.27, .78)), O(.285, .86), O(.27, .875), O(.235, .868), O(.19, .77), O(.06, .74)], 'por', L=9); nappe([O(.06, .74), [(0, -.12, .74)]*k], 'por', vers=(0, 0, 1), L=9); lathe(0, -.12, .741, [(.020, 0), (.020, .004), (.012, .004)], 'aci', 10, L=9)
    bx(-.27, .27, -.035, 0, .80, 1.0, 'por', .012, 9); [lisr([(s*.07, -.035, .95), (s*.07, -.075, .955), (s*.045, -.125, .935), (s*.045, -.13, .91)], .009, 'aci', 7, 5) for s in S2]; [(lathe(s*.07, -.062, .965, [(.012, 0), (.012, .018), (.020, .022), (.020, .032), (0, .036)], 'aci', 10, L=9), boule(s*.07, -.062, 1.003, .006, ('ble', 'rou')[s > 0], nu=6, nv=4)) for s in S2]; tube([(0, -.10, .60), (0, -.10, .48), (0, -.10, .40), (0, -.02, .38)], .018, 'aci', 8, L=9); [tube([(s*.07, -.03, .80), (s*.07, -.03, 0)], .008, 'tuc', 6, L=9) for s in S2]
    bx(-.42, .42, -.034, 0, .86, 1.62, 'por', .002, .12); LOIN or ([bx(-.42, .42, -.0352, -.033, .86+q*.108, .863+q*.108, 'joi', .0005, 9) for q in range(1, 7)], [bx(-.42+q*.105, -.417+q*.105, -.0352, -.033, .86, 1.62, 'joi', .0005, 9) for q in range(1, 8)]); lathe(.19, -.10, .876, [(.03, 0), (.034, .010), (.022, .020), (0, .021)], 'pa2', 10, L=9)
    cad(.24, .31, 2.0, -.030, 0, 'bo2', .035); nappe([[(x, -.012, z) for x in (-.205, .205)] for z in (1.725, 2.275)], 'miroir', vers=(0, -1, 0), L=9)
    tube([(-.98, -.07, 1.55), (-.52, -.07, 1.55)], .010, 'lai', 8, L=9); [tube([(x, 0, 1.55), (x, -.07, 1.55)], .008, 'lai', 6, L=9) for x in (-.98, -.52)]
    n = F3(26, 14, 7); [nappe([[(x, -.07+s*(.012+.006*math.sin(x*60)*(1.57-z)), z) for x in np.linspace(-.93, -.57, n)] for z in (1.562, 1.50, 1.36, 1.20, 1.04+(.05 if s > 0 else 0))], 'por', double=True, L=9) for s in S2]; [nappe([[(x, -.0845-.006*math.sin(x*60)*(1.57-z), z) for x in np.linspace(-.93, -.57, n)] for z in (zz, zz+.022)], 'rou', double=True, L=9) for zz in (1.10, 1.14)]
def tableau_l():   # le tableau de liège : les ordres de service punaisés
    cad(.76, .51, 1.66, -.030, 0, 'bo2', .05); lz(-.72, .72, -.0145, 0, 1.19, 2.13, 'lie', .001, .12); R = np.random.default_rng(11); P = [(-.52, 1.90, .20, .27), (-.24, 1.92, .22, .20), (.06, 1.88, .20, .28), (.34, 1.93, .24, .18), (.57, 1.86, .16, .24), (-.50, 1.53, .24, .20), (-.20, 1.52, .19, .27), (.12, 1.50, .24, .22), (.42, 1.54, .21, .28)]
    for i, (x, z, w, h) in enumerate(P):
        a = R.uniform(-.06, .06); q = lambda u, v, e: (x+u*math.cos(a)-v*math.sin(a), -e, z+u*math.sin(a)+v*math.cos(a)); nappe([[q(u*w/2, v*h/2, .015+.012*max(0, -v)*(i % 3 == 0)) for u in (-1, 1)] for v in (-1, -.5, 0, .5, 1)], ('pap', 'pa2', 'pa3')[i % 3], double=True, L=9); boule(*q(0, h/2-.014, .022), .007, 'rou', nu=7, nv=5)
        if LOIN: continue
        for k in range(int((h-.07)/.021)): v = h/2-.045-k*.021; l = w*.40*(1 if (k+1) % 4 else .55); b = [q(-w*.40, v, .0168+.012*max(0, -v/h*2)*(i % 3 == 0)), q(-w*.40+2*l, v, .0168+.012*max(0, -v/h*2)*(i % 3 == 0)), q(-w*.40+2*l, v+.0045, .0168+.012*max(0, -v/h*2)*(i % 3 == 0)), q(-w*.40, v+.0045, .0168+.012*max(0, -v/h*2)*(i % 3 == 0))]; G.add(b, [np.array([[0, 1, 2, 3]])], 'ecr', L=9)
def corbeille(x, y): k = F3(18, 12, 7); [tube([(x+.115*math.cos(a), y+.115*math.sin(a), 0), (x+.155*math.cos(a+d), y+.155*math.sin(a+d), .34)], .0035, 'cord', 4, L=9) for a in np.arange(k)*2*pi/k for d in (.35, -.35)]; [tube([(x+r*math.cos(a), y+r*math.sin(a), z) for a in np.linspace(0, 2*pi, k+1)], .008, 'cui', 5, L=9) for r, z in ((.115, .01), (.136, .18), (.155, .34))]; nappe_c(x, y); [boule(x+.05*math.cos(q*2.2), y+.05*math.sin(q*2.2), .10+q*.045, .048, 'pap', (1, .9, .8), 6, 4) for q in range(4)]
def nappe_c(x, y): lathe(x, y, .012, [(.112, 0), (0, .001)], 'cui', 12, L=9)
def patere():   # le portemanteau perroquet (il est à part), trois képis, une cape
    G.objet(N('m_poP')); lathe(0, 0, 0, [(.045, .02), (.030, .10), (.024, .30), (.030, .55), (.022, .60), (.022, 1.60), (.030, 1.66), (.018, 1.80), (.030, 1.86), (0, 1.90)], 'cui', F3(14, 9, 6), L=9); [lisr([(.02*math.cos(a), .02*math.sin(a), .22), (.10*math.cos(a), .10*math.sin(a), .18), (.24*math.cos(a), .24*math.sin(a), .02), (.28*math.cos(a), .28*math.sin(a), .012)], .015, 'cui', 7, 6) for a in np.arange(4)*pi/2+.4]
    for k in range(6): a = k*pi/3; c, s = math.cos(a), math.sin(a); lisr([(.02*c, .02*s, 1.62), (.12*c, .12*s, 1.60), (.20*c, .20*s, 1.70), (.17*c, .17*s, 1.80), (.13*c, .13*s, 1.76)], .010, 'cui', 6, 6); lisr([(.02*c, .02*s, 1.50), (.10*c, .10*s, 1.44), (.15*c, .15*s, 1.50)], .008, 'cui', 6, 5)
    for k, a in enumerate((0, 2*pi/3, 4*pi/3)): kepi(.17*math.cos(a), .17*math.sin(a), 1.80, a+pi/2)
    k = F3(40, 22, 11); nappe([[((r+.022*math.sin(t*9)*min(1, (1.5-z)*2))*math.cos(t)*.8+.10, (r+.022*math.sin(t*9)*min(1, (1.5-z)*2))*math.sin(t)-.02, z) for t in np.linspace(-1.9, 1.9, k)] for r, z in ((.03, 1.50), (.07, 1.42), (.13, 1.28), (.16, 1.0), (.19, .72))], 'kep', double=True, L=9)
# ---------- la rue de Saint-Tropez, au soleil (origine : la face extérieure du mur) ----------
def volet(x, y0, y1, z0, z1, m):   # un volet persienné rabattu contre la façade (la façade regarde -x)
    e = .035; [bx(x-e, x, *q, m, .004, 9) for q in ((y0, y0+.05, z0, z1), (y1-.05, y1, z0, z1), (y0, y1, z0, z0+.07), (y0, y1, z1-.06, z1), (y0, y1, (z0+z1)/2-.03, (z0+z1)/2+.03))]; bx(x-.010, x, y0, y1, z0, z1, m, .001, 9); LOIN or [bx(x-.028, x-.006, y0+.045, y1-.045, z, z+.030, m, .003, 9) for z in np.arange(z0+.09, z1-.09, .062) if abs(z-(z0+z1)/2) > .04]
def maison(y0, w, h, m, v, k):
    x, D = 8.0, 4.5; y1 = y0+w; ne = max(2, round(h/2.9)); he = (h-.3)/ne; nb = max(2, round(w/2.1)); R = np.random.default_rng(k)
    nappe([[(x, y, z) for y in np.linspace(y0, y1, 8)] for z in np.linspace(0, h, 9)], m, vers=(-1, 0, 0), L=1); [nappe([[(xx, yy, z) for xx in (x, x+D)] for z in np.linspace(0, h, 5)], m, vers=(0, s, 0), L=2) for yy, s in ((y0, -1), (y1, 1))]; bx(x-.03, x, y0, y1, 0, .55, 'chx', .01, 1)
    for e in range(ne):
        for i in range(nb):
            c = y0+(i+.5)*w/nb; z0 = e*he+(.95 if e == 0 else .55); z1 = min((e+1)*he-.25, z0+1.55); q = .42
            if e == 0 and i == (k % nb):   # la porte : arc de pierre, planches cloutées
                bx(x-.04, x+.02, c-.52, c+.52, 0, 2.25, 'bo2', .01, 9); [bx(x-.055, x-.03, c-.50+j*.20, c-.31+j*.20, .02, 2.22, ('vo1', 'vo2', 'bo2')[k % 3], .006, 9) for j in range(5)]; [bx(x-.10, x+.02, *sorted((c+s*.50, c+s*.68)), 0, 2.30, 'chx', .015, 9) for s in S2]; bx(x-.12, x+.02, c-.72, c+.72, 2.25, 2.46, 'chx', .02, 9); boule(x-.075, c+.30, 1.05, .035, 'lai', nu=8, nv=6); bx(x-.35, x, c-.60, c+.60, 0, .14, 'chx', .02, 9); continue
            bx(x-.012, x+.02, c-q, c+q, z0, z1, 'nui', .001, 9); [bx(x-.05, x+.01, *sorted((c+s*q, c+s*(q+.10))), z0, z1, 'chx', .010, 9) for s in S2]; bx(x-.05, x+.01, c-q-.10, c+q+.10, z1, z1+.12, 'chx', .010, 9); bx(x-.10, x+.01, c-q-.14, c+q+.14, z0-.08, z0, 'chx', .012, 9); [bx(x-.030, x-.008, *t, 'por', .003, 9) for t in ((c-.02, c+.02, z0, z1), (c-q, c+q, z0+(z1-z0)*.36, z0+(z1-z0)*.36+.03), (c-q, c+q, z0+(z1-z0)*.70, z0+(z1-z0)*.70+.03))]
            if R.random() < .22: [volet(x-.045, *sorted((c, c+s*q)), z0, z1, v) for s in S2]   # (l'heure de la sieste)
            else: [volet(x-.01, *sorted((c+s*(q+.11), c+s*(2*q+.09))), z0, z1, v) for s in S2]
            if e and R.random() < .45 and not LOIN: bx(x-.30, x-.08, c-.36, c+.36, z0-.02, z0+.14, 'gen', .02, 9); buisson(x-.20, c, z0+.24, .36, ('bou', 'fh_', 'rot')[R.integers(3)], R, 60 if FIN_() else 26)
    for j in range(3): [tuile_g(x-.10-j*.11, y, h-.30+j*.115, 'gen') for y in np.arange(y0+.06+(j % 2)*.09, y1, .18)]; bx(x-.12-j*.11, x+.02, y0, y1, h-.265+j*.115, h-.235+j*.115, 'chx', .006, 9)   # la génoise à trois rangs
    n = int(w/.21)+1; zr = lambda xx: h+.06+(xx-x+.45)*.34
    for j in range(n): y = y0+(j+.5)*w/n; m2 = ('tu1', 'tu2', 'tu3')[R.integers(3)]; P = [[(xx, y+.085*math.cos(a), zr(xx)+.062*math.sin(a)+.014*q) for a in np.linspace(0, pi, F3(6, 4, 3))] for q, xx in ((0, x-.46), (1, x+.35), (0, x+.36), (1, x+1.2), (0, x+1.21), (1, x+2.3))]; nappe(P, m2, vers=(0, 0, 1), L=9)
    nappe([[(xx, y, zr(xx)-.01) for y in (y0, y1)] for xx in (x-.44, x+2.3)], 'tu2', vers=(0, 0, 1), L=9); nappe([[(xx, y, zr(x+2.3)-(xx-x-2.3)*.34) for y in (y0, y1)] for xx in (x+2.3, x+4.6)], 'tu1', vers=(0, 0, 1), L=9); c = y0+w*.3; bx(x+1.3, x+1.8, c, c+.6, h+.3, h+1.7, 'chx', .02, 1); [tube([(x+1.55, c+.15+q*.3, h+1.7), (x+1.55, c+.15+q*.3, h+1.95)], .09, 'gen', 8, L=9) for q in (0, 1)]
def FIN_(): return not (LOIN or MOB)
def tuile_g(x, y, z, m): nappe([[(xx, y+.075*math.cos(a), z+.075*math.sin(a)) for a in np.linspace(0, pi, F3(6, 4, 3))] for xx in (x-.10, x+.08)], m, vers=(0, 0, 1), double=True, L=9)
def buisson(x, y, z, r, m, R, n, e=(.7, 1, .7)):   # des feuilles, une à une
    U = R.normal(size=(n, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U *= (R.random(n)**.4)[:, None]*r*np.array(e); V, F = [], []
    for u in U: a, b = R.normal(size=3), R.normal(size=3); a /= np.linalg.norm(a); b = np.cross(a, b); b /= np.linalg.norm(b); s = r*.15; k = len(V); p = np.array((x, y, z))+u; V += [tuple(p-a*s), tuple(p+b*s*.5), tuple(p+a*s), tuple(p-b*s*.5)]; F.append((k, k+1, k+2, k+3))
    G.add(V, [np.array(F)], m, L=9)
def rue_st():
    G.objet(N('m_poX')); [nappe([[(x, y, z) for x in np.linspace(a, b, 5)] for y in np.linspace(-24, 24, 41)], m, vers=(0, 0, 1), L=1.6) for a, b, z, m in ((0, 2.1, .13, 'dal'), (2.3, 6.4, .0, 'rue'), (6.6, 8.1, .13, 'dal'))]; [bx(a, a+.2, y, y+1.17, -.02, .14, 'chx', .02, 9) for a in (2.1, 6.4) for y in np.arange(-24, 24, 1.2)]
    y = -23.0; k = 0
    while y < 22: w = (4.6, 5.8, 5.0, 6.6)[k % 4]; maison(y, w, (7.2, 9.6, 6.6, 8.8, 10.4)[k % 5], ('fa1', 'fa2', 'fa3', 'fa4', 'fa5')[k % 5], ('vo1', 'vo2', 'vo3')[k % 3], k); y += w; k += 1
    # le platane du trottoir : l'écorce en plaques, les branches, le feuillage
    R = np.random.default_rng(2); tx, ty = 1.35, 1.9; tube([(tx, ty, 0), (tx+.02, ty, 1.2), (tx-.03, ty+.03, 2.6), (tx+.05, ty, 3.9)], [.26, .20, .18, .17], 'plt', F3(14, 9, 6), L=.5); LOIN or [boule(tx+.185*math.cos(a), ty+.185*math.sin(a), z, .055, 'pl2', (.5, .5, 1.5), 6, 4) for a, z in zip(R.uniform(0, 6.3, 26), R.uniform(.3, 3.6, 26))]
    B = [(1.5, .7, 5.6), (-.2, 1.9, 5.5), (.4, -1.7, 5.7), (1.9, -1.1, 5.9), (.2, .3, 6.4), (2.2, 1.7, 5.9)]
    for dx, dy, z in B: lisr([(tx+.03, ty, 3.7), (tx+dx*.35, ty+dy*.35, 4.5), (tx+dx, ty+dy, z)], [.10, .07, .03], 'plt', 6, 5); [buisson(tx+dx*q+R.normal()*.3, ty+dy*q+R.normal()*.3, z+.1+q*.3, 1.15, ('fe_', 'fg_', 'fh_')[t], R, 420 if FIN_() else 150, (1, 1, .72)) for t, q in enumerate((.7, 1.0, 1.15))]
    # le réverbère, le banc, les pots de laurier, la bougainvillée ; au-dessus des toits, le clocher ocre et la colline
    ly = -3.3; lathe(1.85, ly, .13, [(.13, 0), (.13, .10), (.07, .20), (.055, .9), (.07, .95), (.040, 1.02), (.032, 3.3), (.06, 3.36), (.03, 3.42)], 'fonte', F3(14, 9, 6), L=9); [lz(*q, 3.55, 4.0, 'fonte', .003) for q in ((1.70, 1.72, ly-.15, ly-.13), (1.98, 2.0, ly-.15, ly-.13), (1.70, 1.72, ly+.13, ly+.15), (1.98, 2.0, ly+.13, ly+.15))]; lathe(1.85, ly, 3.98, [(.22, 0), (.10, .14), (.03, .18), (.02, .26), (0, .28)], 'fonte', 4, L=9); lathe(1.85, ly, 3.50, [(.05, 0), (.15, .05)], 'fonte', 4, L=9); boule(1.85, ly, 3.76, .09, 'por', nu=8, nv=6)
    for y in (-6.4, -.9, 5.6): lathe(7.55, y, .13, [(.17, 0), (.24, .30), (.27, .34), (.27, .40), (.20, .40)], 'gen', F3(16, 10, 6), L=9); tube([(7.55, y, .5), (7.55, y, 1.2)], .03, 'pl2', 5, L=9); buisson(7.55, y, 1.55, .55, 'fh_', R, 260 if FIN_() else 90, (1, 1, 1.1)); buisson(7.55, y, 1.65, .55, 'rot' if y < 0 else 'por', R, 60, (1, 1, 1))
    for y, z in ((-8.2, 1.2), (-8.0, 2.3), (-7.6, 3.3), (-6.9, 3.9), (-6.1, 4.1), (8.9, 1.6), (9.2, 2.7), (9.9, 3.6)): buisson(7.9, y, z, .62, 'bou', R, 200 if FIN_() else 70, (.35, 1, 1)); buisson(7.95, y, z, .6, 'fh_', R, 90 if FIN_() else 40, (.3, 1, 1))
    cx, cy = 21, -5.2; bx(cx-1.6, cx+1.6, cy-1.6, cy+1.6, 0, 16.5, 'clo', .03, 2); [bx(cx+a*1.62-.22, cx+a*1.62+.22, cy+b*1.62-.22, cy+b*1.62+.22, 0, 16.5, 'fa4', .03, 2) for a in S2 for b in S2]; [bx(cx-1.95, cx+1.95, cy-1.95, cy+1.95, z, z+.28, 'chx', .06, 9) for z in (9.6, 13.0, 16.5)]; bx(cx-1.68, cx-1.58, cy-.55, cy+.55, 13.7, 15.8, 'nui', .01, 9); [bx(cx-1.75, cx-1.6, *sorted((cy+s*.55, cy+s*.80)), 13.5, 16.0, 'chx', .02, 9) for s in S2]; lathe_t((cx-1.6, cy, 11.4), (-1, 0, 0), [(.85, 0), (.85, .10), (.74, .10), (.72, .06), (0, .06)], 'chx'); [tube([(cx-1.68, cy, 11.4), (cx-1.68, cy+l*math.sin(a), 11.4+l*math.cos(a))], .035, 'noi', 4, L=9) for a, l in ((-.25, .42), (3.1, .62))]
    lathe(cx, cy, 16.7, [(1.35, 0), (1.35, 1.6), (1.55, 1.7), (1.55, 1.9), (1.2, 2.3), (.7, 2.9), (.3, 3.3), (.1, 3.5)], 'clo', 8, L=9); [tube([(cx+.5*math.cos(a), cy+.5*math.sin(a), 19.7), (cx+.62*math.cos(a), cy+.62*math.sin(a), 20.8), (cx, cy, 21.8)], .035, 'fonte', 5, L=9) for a in np.arange(8)*pi/4]; boule(cx, cy, 20.7, .32, 'lai', (1, 1, 1.1), 10, 7); tube([(cx, cy, 21.7), (cx, cy, 23.4)], .04, 'fonte', 5, L=9); bx(cx-.03, cx+.03, cy-.5, cy+.5, 22.6, 22.7, 'fonte', .005, 9)
    n = 26; nappe([[(48+14*math.sin(j/5*pi/2), -60+q*120/n, 11*math.cos((1-j/5)*pi/2)*(.55+.45*math.sin(q*.45+1)*math.sin(q*.21))) for q in range(n+1)] for j in range(6)], 'col2', vers=(-1, 0, 1), L=9)
def poste(): piece(); patere(); rue_st()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; poste()
tout(False)
if __name__ == '__main__': finition('poste', sols={n: None for n in G.objs}, r_l=.04, clair=.12)

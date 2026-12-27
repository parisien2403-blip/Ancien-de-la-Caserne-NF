# (10.597) L'intérieur du Moulin Rouge en 1990 : le hall aux murs rouges et son grand lustre, les portes noires cloutées, le bar et le salon aux affiches, la grande salle en gradins, ses tables aux lampes rouges, ses colonnes, l'arc de scène et le grand escalier ; d'après des photos, rien n'est copié
#   python moulin_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0, la salle de y = 10,4 à 27,5 (trois paliers : 0, -0,5, -1), la scène de 27,5 à 36 (à +0,1). b_inH (le hall, le salon), b_inS (la salle), v_moL (les lampes), v_moR (les abat-jour rouges)
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime_in.py').read().split("\nMENU = (")[0])
_q = open(_d+'/moulin.py').read(); exec(_q[_q.index("for n, c, k in (('mrg'"):_q.index("# ---- la façade") if "# ---- la façade" in _q else _q.index("\ndef bas():")])
for n, c, k in (('ihr', '#a51a22', {}), ('ihs', '#7d1018', {}), ('ihp', '#1c4148', {}), ('iht', '#a8141c', {}), ('ihk', '#7a0c14', {}), ('iho', '#dcab45', dict(refl=.6, rough=.3)), ('ihq', '#a87a2c', dict(refl=.5, rough=.35)), ('ihn', '#17130f', dict(refl=.3, rough=.35)), ('ihc', '#6a3c24', dict(refl=.15, rough=.45)), ('ihd', '#4a2716', {}), ('ihv', '#b3121c', {}), ('ihw', '#fbf6ea', {}), ('imq', '#2c1a3c', dict(refl=.35, rough=.3)), ('ihx', '#e9e0cc', {}), ('ihb', '#efe2c4', {}), ('ihg', '#dfe6e8', dict(refl=.6, rough=.12)), ('ihz', '#c9ced2', dict(refl=.7, rough=.18)), ('ihe', '#3f6a34', {}), ('ihm', '#8c5a2c', dict(refl=.2, rough=.4)), ('ihj', '#d9c49a', {}), ('ihu', '#241a2c', {}), ('ihl', '#bf8a52', dict(refl=.22, rough=.3)), ('ihf', '#5a0a10', {})): mat(n, c, **k)
for n, c in dict(vam='#ffe2a6', vbl='#fff6e0', vcr='#fdf3df', vro='#ff3a30', vja='#ffcf5a').items(): mat(n, c)
HX, HY, HZ = 5.5, 10., 5.2; SX, S0, S1, SF, SZ = 14., 10.4, 27.5, 36., 7.4; AFF = []   # les affiches, peintes dans le jeu : [x, y, z du centre, cap, largeur, hauteur]
NIV = lambda y: 0. if y < 15 else -.5 if y < 20 else -1.
def feuille(p, d, l, w, m, creux=.12):   # une feuille d'or : la nervure creuse, la pointe
    p, d = np.array(p, float), np.array(d, float); d /= np.linalg.norm(d); s = np.cross(d, (0, 0, 1.)); s /= np.linalg.norm(s)+1e-9; f = np.cross(s, d); nappe([[tuple(p+d*l*v+s*w*u*math.sin(pi*min(1, .12+v*.88))**.8+f*creux*w*(1-u*u)+f*.25*l*v*v*(creux > .1)) for u in (-1, 0, 1)] for v in np.linspace(0, .98, F3(6, 4, 3))], m, double=True, L=9)
def sur(n): G.objet(N(n))
def sol_(x0, x1, y0, y1, z, m, n=9): nappe([[(x, y, z) for x in np.linspace(x0, x1, n)] for y in np.linspace(y0, y1, n)], m, vers=(0, 0, 1), L=9)
def plaf(x0, x1, y0, y1, z, m, n=9): nappe([[(x, y, z) for x in np.linspace(x0, x1, n)] for y in np.linspace(y0, y1, n)], m, vers=(0, 0, -1), L=9)
def cadre_or(cx, z0, w, h, m='iho', e=.05, y=0):   # un cadre doré à double filet, contre un mur (repère du mur : -y devant)
    for a, b, c, d in ((cx-w/2-e, cx+w/2+e, z0-e, z0), (cx-w/2-e, cx+w/2+e, z0+h, z0+h+e), (cx-w/2-e, cx-w/2, z0, z0+h), (cx+w/2, cx+w/2+e, z0, z0+h)): bx(a, b, y-.045, y, c, d, m, .012, 9)
def affiche_(X, Y, rz, cx, z0, w, h):   # le cadre ; l'image est peinte dans le jeu
    with G.at(X, Y, 0, rz=rz): cadre_or(cx, z0, w, h); quad_(cx-w/2, cx+w/2, -.010, z0, z0+h, 'ihj')
    c, s = math.cos(rz), math.sin(rz); AFF.append([round(float(q), 3) for q in (X+cx*c+.016*s, Y+cx*s-.016*c, z0+h/2, rz, w, h)])
def applique(X, Y, rz, cx, z):   # l'applique : la platine dorée, trois tulipes
    with G.at(X, Y, 0, rz=rz):
        boule(cx, -.02, z, .055, 'iho', (1, .5, 1.6), F3(12, 8, 6), F3(8, 6, 4))
        for q in (-1, 0, 1): x = cx+q*.14; lisr([(cx, -.05, z), (cx+q*.09, -.13, z-.06), (x, -.15, z+.02)], .010, 'iho', F3(6, 5, 3), F3(5, 3, 2)); c = G.cur; sur('v_moL'); lathe(x, -.15, z+.03, [(.012, 0), (.045, .02), (.052, .07), (.036, .115), (.044, .13)], 'vam', F3(12, 8, 6), L=9); G.objet(c)
def panneaux(X, Y, rz, a, b, z0, z1, m='ihs', n=None):   # les moulures dorées sur le velours
    n = n or max(1, round((b-a)/1.5))
    with G.at(X, Y, 0, rz=rz):
        for i in range(n): x0 = a+(b-a)*i/n+.12; x1 = a+(b-a)*(i+1)/n-.12; cadre_or((x0+x1)/2, z0, x1-x0, z1-z0, 'ihq', .022)
def soub(X, Y, rz, a, b, h=1.0):   # le soubassement de bois sombre, sa cimaise dorée
    with G.at(X, Y, 0, rz=rz): bx(a, b, -.03, 0, 0, h, 'ihc', .004, .8); bx(a, b, -.06, 0, h, h+.07, 'iho', .015, 9); bx(a, b, -.045, 0, 0, .14, 'ihd', .008, 9); [cadre_or((x0+x1)/2, .26, x1-x0-.2, h-.40, 'ihd', .02, -.028) for x0, x1 in [(a+(b-a)*i/max(1, round((b-a)/1.1)), a+(b-a)*(i+1)/max(1, round((b-a)/1.1))) for i in range(max(1, round((b-a)/1.1)))]] if not LOIN else 0
def frise_or(X, Y, rz, a, b, z, h=.30):   # la corniche : trois bandes, les ampoules
    with G.at(X, Y, 0, rz=rz): bx(a, b, -.16, 0, z-.10, z, 'iho', .02, 9); bx(a, b, -.10, 0, z-h, z-.10, 'ihs', .02, 9); bx(a, b, -.13, 0, z-h-.05, z-h, 'iho', .015, 9); n = max(2, round((b-a)/F3(.32, .5, .9))); c = G.cur; sur('v_moL'); [boule(a+(i+.5)*(b-a)/n, -.115, z-h/2-.05, .026, 'vam', nu=F3(8, 6, 4), nv=F3(6, 4, 3)) for i in range(n)]; G.objet(c)
def porte_n(cx, w, h, y=0, titre=True):   # les portes noires : les clous dorés, les hublots, le fronton aux cœurs
    for q in S2:
        a, b = sorted((cx+q*.012, cx+q*w/2)); bx(a, b, y-.07, y, .01, h, 'ihn', .012, 9); m = (a+b)/2; [cadre_or(m, z0, b-a-.30, zh, 'iho', .018, y-.068) for z0, zh in ((.22, .62), (1.72, h-1.95))]
        lathe_y0(m, y-.07, 1.28, .20) if 0 else [tube([(m+R*math.cos(t), y-.078, 1.28+R*math.sin(t)) for t in np.linspace(0, 2*pi, F3(25, 15, 9))], r, 'iho', F3(5, 4, 3), L=9) for R, r in ((.20, .016), (.15, .008))]; bx(cx+q*.06-.012, cx+q*.06+.012, y-.12, y-.10, .95, 1.62, 'iho', .008, 9)
        LOIN or [boule(xx, y-.072, zz, .011, 'iho', (1, .6, 1), 6, 4) for xx in (a+.06, b-.06) for zz in np.arange(.10, h, .14)]
    for q in S2: x = cx+q*(w/2+.10); bx(x-.10, x+.10, y-.13, y+.02, 0, h+.06, 'ihn', .015, 9); LOIN or [boule(x, y-.135, zz, .016, 'iho', (1, .6, 1), 6, 4) for zz in np.arange(.12, h, .20)]; lathe(x, y-.06, h+.06, [(.09, 0), (.11, .03), (.05, .07), (.10, .16), (.05, .26), (0, .30)], 'iho', F3(12, 8, 6), L=9)
    bx(cx-w/2-.2, cx+w/2+.2, y-.13, y+.02, h, h+.10, 'iho', .02, 9)
    if titre:   # le fronton arrondi, le nom, les cœurs
        W2 = w/2+.10; A = np.linspace(0, pi, F3(33, 19, 9)); P = [(cx+W2*math.cos(t), h+.10+.72*math.sin(t)**.8) for t in A]; plat_([(x, z) for x, z in P[::-1]], y-.07, 'ihn'); tube([(x, y-.08, z) for x, z in P], .035, 'iho', F3(7, 5, 4), L=9)
        lettres('BAL DU', cx, y-.075, h+.50, .13, .012, 'iho', SER, 1.1); lettres('MOULIN ROUGE', cx, y-.075, h+.20, .20, .016, 'iho', SER, 1.0)
        for x, z in ((cx-W2*.60, h+.45), (cx+W2*.60, h+.45), (cx, h+.70)): H = [(x+.0055*16*math.sin(t)**3, z+.0055*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0, 2*pi, F3(25, 15, 11))[:-1]]; plat_(H[::-1], y-.09, 'ihv')
def potelet(x, y, z=0): lathe(x, y, z, [(.15, 0), (.15, .02), (.05, .05), (.022, .09), (.022, .86), (.036, .88), (.036, .93), (.018, .95), (.045, .99), (.045, 1.02), (0, 1.055)], 'iho', F3(16, 10, 6), L=9)
def corde(p, q, z=.90): lisr([(p[0], p[1], z), ((p[0]*.75+q[0]*.25), p[1]*.75+q[1]*.25, z-.17), ((p[0]+q[0])/2, (p[1]+q[1])/2, z-.24), ((p[0]*.25+q[0]*.75), p[1]*.25+q[1]*.75, z-.17), (q[0], q[1], z)], .022, 'ihv', F3(7, 5, 4), F3(4, 3, 2))
def lustre(x, y, z, R=1.5):   # le grand lustre : cinq étages de cristal, des guirlandes de perles, la lumière dedans
    tube([(x, y, z+.2), (x, y, HZ)], .02, 'iho', 6, L=9); lathe(x, y, HZ-.10, [(0, 0), (.16, .02), (.30, .10)], 'iho', F3(20, 12, 8), L=9)
    for k, (r, h) in enumerate(((.42, .20), (1.0, -.15), (1.0*R/1.5+.35, -.55), (1.0, -.92), (.58, -1.22))):
        tube([(x+r*math.cos(t), y+r*math.sin(t), z+h) for t in np.linspace(0, 2*pi, F3(49, 25, 13))], .026, 'iho', F3(6, 5, 3), L=9); n = F3(int(26*r)+10, int(12*r)+6, int(5*r)+4)
        sur('v_moL')
        for i in range(n):
            t = 2*pi*i/n+k; X, Y = x+r*math.cos(t), y+r*math.sin(t); lathe(X, Y, z+h-.30, [(0, 0), (.020, .035), (.014, .10), (.024, .17), (.010, .24), (.014, .29)], 'vcr' if i % 3 else 'vam', F3(6, 5, 4), L=9)
            if not LOIN and i % 2 == 0: lathe(X, Y, z+h+.02, [(.016, 0), (.016, .06), (.022, .08), (.010, .13), (0, .15)], 'vja', 6, L=9)
        sur('b_inH')
    for i in range(F3(16, 10, 6)): t = 2*pi*i/F3(16, 10, 6); lisr([(x+.10*math.cos(t), y+.10*math.sin(t), z+.55), (x+.42*math.cos(t), y+.42*math.sin(t), z+.18), (x+1.0*math.cos(t), y+1.0*math.sin(t), z-.13), (x+1.34*math.cos(t), y+1.34*math.sin(t), z-.53)], .010, 'ihg', F3(5, 4, 3), F3(5, 3, 2))
    sur('v_moL'); boule(x, y, z-1.48, .16, 'vcr', nu=F3(16, 10, 6), nv=F3(10, 7, 4)); boule(x, y, z-.45, .34, 'vbl', (1, 1, 1.3), F3(16, 10, 6), F3(10, 7, 4)); sur('b_inH')
def chaise_v(x, y, a, z=0):   # la chaise de la salle : le velours rouge, le bois sombre ; assis, on regarde vers +y local
    with G.at(x, y, z, rz=a):
        for s in S2: bx(s*.19-.016, s*.19+.016, .17, .20, 0, .43, 'ihd', .004, 9); bx(s*.19-.016, s*.19+.016, -.21, -.18, 0, .92, 'ihd', .004, 9)
        bx(-.215, .215, -.21, .21, .40, .44, 'ihd', .008, 9); LOIN and bx(-.205, .205, -.20, .20, .44, .50, 'ihv', 0, 9); LOIN or bx(-.205, .205, -.20, .20, .44, .50, 'ihv', .022, 9); bx(-.17, .17, -.222, -.175, .60, .90, 'ihv', .018 if not LOIN else 0, 9); bx(-.21, .21, -.215, -.175, .90, .95, 'ihd', .012, 9)
def bistrot(x, y, a, z=0):   # la chaise ronde du salon : l'assise et le dossier de velours rouge, les pieds de bois courbé
    with G.at(x, y, z, rz=a):
        lathe(0, 0, .42, [(.19, 0), (.20, .03), (.195, .07), (.12, .095), (0, .10)], 'ihv', F3(18, 11, 7), L=9); tube([(.205*math.cos(t), .205*math.sin(t), .43) for t in np.linspace(0, 2*pi, F3(21, 13, 8))], .014, 'ihm', F3(6, 4, 3), L=9)
        for s in S2: lisr([(s*.13, .14, .42), (s*.18, .19, 0)], .013, 'ihm', F3(6, 4, 3), 2); lisr([(s*.19, -.23, 0), (s*.16, -.17, .43), (s*.17, -.22, .72), (s*.10, -.245, .93), (0, -.25, .96)], .013, 'ihm', F3(6, 4, 3), F3(5, 3, 2))
        nappe([[(.13*u, -.232-.012*(1-u*u), .60+.28*v) for u in np.linspace(-1, 1, F3(7, 5, 3))] for v in np.linspace(0, 1, 3)], 'ihv', double=True, L=9)
def table_n(x, y, z=0, r=.42, seau=False, lampe_=True, k=0):   # la table nappée de blanc jusqu'au sol, la lampe à l'abat-jour rouge, les coupes, le seau à champagne
    n = F3(36, 20, 10); f = lambda t, h: (r+(1-h)*(.05+.035*math.cos(t*8+k)))
    nappe([[(x+f(t, h)*math.cos(t), y+f(t, h)*math.sin(t), z+.04+.70*h) for t in np.linspace(0, 2*pi, n+1)] for h in (0, .35, .7, 1)], 'ihx', vers='dehors' if False else None, double=True, L=9); lathe(x, y, z+.735, [(r+.004, 0), (r-.01, .010), (0, .010)], 'ihw', n, L=9); zt = z+.746
    if lampe_:
        lathe(x, y, zt, [(.055, 0), (.055, .012), (.014, .03), (.010, .10), (.018, .12), (.010, .14), (.010, .20)], 'iho', F3(12, 8, 6), L=9); c = G.cur; sur('v_moR'); lathe(x, y, zt+.17, [(.098, 0), (.060, .115)], 'vro', F3(16, 10, 7), L=9); sur('v_moL'); boule(x, y, zt+.19, .022, 'vam', nu=6, nv=4) if not LOIN else 0; G.objet(c)
    for i in range(F3(3, 2, 1)): t = k+i*2.1; X, Y = x+(r-.13)*math.cos(t), y+(r-.13)*math.sin(t); lathe(X, Y, zt, [(.028, 0), (.028, .003), (.0035, .008), (.0035, .10), (.022, .12), (.026, .19), (.024, .19)], 'ihg', F3(9, 7, 5), L=9); LOIN or lathe(X, Y, zt+.115, [(.0, 0), (.019, .012), (.0225, .05), (0, .05)], 'vja', 7, L=9)
    if seau:   # le seau d'argent, la bouteille au col doré
        X, Y = x+.17*math.cos(k+4.2), y+.17*math.sin(k+4.2); lathe(X, Y, zt, [(.07, 0), (.08, .02), (.095, .19), (.102, .195), (.098, .20), (.088, .18)], 'ihz', F3(16, 10, 7), L=9); lathe(X+.01, Y, zt+.09, [(.043, 0), (.043, .13), (.016, .22), (.016, .29), (.02, .295), (.018, .33), (0, .33)], 'ihe', F3(10, 7, 5), L=9); lathe(X+.01, Y, zt+.33, [(.0195, -.075), (.0205, 0), (.012, .035), (0, .036)], 'iho', F3(10, 7, 5), L=9)
def colonne(x, y, z0, z1, r=.24):   # la colonne rouge torsadée d'or, sa base, son chapiteau à feuilles
    lathe(x, y, z0, [(r*1.7, 0), (r*1.7, .16), (r*1.45, .20), (r*1.5, .27), (r*1.15, .34)], 'ihn', F3(24, 14, 8), L=9); lathe(x, y, z0+.34, [(r, 0), (r*.94, z1-z0-1.05)], 'ihr', F3(24, 14, 8), L=9)
    for k in range(3): tube([(x+(r*.975)*math.cos(t*4.4+k*2*pi/3), y+(r*.975)*math.sin(t*4.4+k*2*pi/3), z0+.36+(z1-z0-1.10)*t) for t in np.linspace(0, 1, F3(41, 23, 13))], .020, 'iho', F3(5, 4, 3), L=9)
    lathe(x, y, z1-.72, [(r, 0), (r*1.2, .04), (r*1.05, .09), (r*1.15, .30), (r*1.75, .56), (r*1.9, .60), (r*1.9, .72)], 'iho', F3(24, 14, 8), L=9); LOIN or [feuille((x+r*1.05*math.cos(t), y+r*1.05*math.sin(t), z1-.62), (math.cos(t)*.55, math.sin(t)*.55, 1), .36, .10, 'ihq', creux=.2) for t in np.linspace(0, 2*pi, 9)[:-1]]
def bouteilles(x0, x1, y, z, n, k=0):
    for i in range(n): x = x0+(i+.5)*(x1-x0)/n; h = .24+.05*((i*7+k) % 3); m = ('ihe', 'ihc', 'ihg', 'iho', 'ihv')[(i*3+k) % 5]; lathe(x, y, z, [(.036, 0), (.036, h*.62), (.013, h*.80), (.013, h), (0, h)], m, F3(8, 6, 4), L=9)
def hall():
    sur('b_inH'); sol_(-HX, HX, 0, HY, 0, 'iht', 13); plaf(-HX, HX, 0, HY, HZ, 'ihp', 9)
    if not LOIN: [quad_h(x, y) for x in np.arange(-HX+.5, HX, 1.) for y in np.arange(.5, HY, 1.)]
    for x0, x1, y0, y1 in ((-HX, HX, -.25, 0),): bt(x0, -1.05, y0, y1, 0, HZ, 'ihr'); bt(1.05, x1, y0, y1, 0, HZ, 'ihr'); bt(-1.05, 1.05, y0, y1, 2.55, HZ, 'ihr')
    bt(HX, HX+.2, 0, HY, 0, HZ, 'ihr'); bt(-HX-.2, -HX, 0, 3.4, 0, HZ, 'ihr'); bt(-HX-.2, -HX, 7.6, HY, 0, HZ, 'ihr'); bt(-HX-.2, -HX, 3.4, 7.6, 3.1, HZ, 'ihr')
    bt(-HX, -1.35, HY, S0, 0, HZ, 'ihr'); bt(1.35, HX, HY, S0, 0, HZ, 'ihr'); bt(-1.35, 1.35, HY, S0, 2.75, HZ, 'ihr')
    # les portes de la rue (vues du dedans), celles de la salle, ouvertes sous leur fronton
    with G.at(0, 0, 0, rz=pi): porte_n(0, 2.1, 2.5, -.0, False)
    for q in S2: x = q*1.45; bx(x-.10, x+.10, HY-.13, HY+.02, 0, 2.81, 'ihn', .015, 9); LOIN or [boule(x, HY-.135, zz, .016, 'iho', (1, .6, 1), 6, 4) for zz in np.arange(.12, 2.75, .20)]; lathe(x, HY-.06, 2.81, [(.09, 0), (.11, .03), (.05, .07), (.10, .16), (.05, .26), (0, .30)], 'iho', F3(12, 8, 6), L=9); a, b = sorted((q*1.33, q*1.27)); bx(a, b, HY+.42, HY+1.38, .01, 2.72, 'ihn', .01, 9); cd = [(.55, .3, .75), (1.5, .3, .9)]
    y = HY; h = 2.72; bx(-1.55, 1.55, y-.13, y+.02, h, h+.10, 'iho', .02, 9); A = np.linspace(0, pi, F3(33, 19, 9)); P = [(1.45*math.cos(t), h+.10+.86*math.sin(t)**.8) for t in A]; plat_(P[::-1], y-.07, 'ihn'); tube([(x, y-.08, z) for x, z in P], .035, 'iho', F3(7, 5, 4), L=9); lettres('BAL DU', 0, y-.075, h+.60, .15, .012, 'iho', SER, 1.1); lettres('MOULIN ROUGE', 0, y-.075, h+.24, .24, .016, 'iho', SER, 1.0)
    LOIN or [boule(1.36*math.cos(t), y-.085, h+.12+.78*math.sin(t)**.8, .015, 'iho', (1, .6, 1), 6, 4) for t in np.linspace(.06, pi-.06, 27)]
    for x, z in ((-1.02, h+.40), (1.02, h+.40)): H = [(x+.0065*16*math.sin(t)**3, z+.0065*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0, 2*pi, F3(25, 15, 11))[:-1]]; plat_(H[::-1], y-.09, 'ihv')
    # les murs : soubassements, panneaux, cadres, appliques, corniche
    M = [(-HX, 0, -pi/2, None), ]
    for X, Y, rz, a, b in ((HX, 0, -pi/2, -HY, 0), (-HX, 0, pi/2, 0, 3.4), (-HX, 0, pi/2, 7.6, HY), (0, HY, 0, -HX, -1.6), (0, HY, 0, 1.6, HX), (0, 0, pi, -HX, -1.3), (0, 0, pi, 1.3, HX)): soub(X, Y, rz, a, b); panneaux(X, Y, rz, a, b, 1.35, 4.15); frise_or(X, Y, rz, a, b, HZ, .34)
    frise_or(-HX, 0, pi/2, 3.4, 7.6, HZ, .34); [applique(0, HY, 0, q*3.6, 2.35) for q in S2]; [applique(HX, 0, -pi/2, -q, 2.9) for q in (1.1, 8.9)]; [applique(0, 0, pi, q*3.4, 2.35) for q in S2]
    [affiche_(0, HY, 0, q*2.45, 1.45, .95, 1.42) for q in S2]; [affiche_(0, HY, 0, q*4.65, 1.45, .95, 1.42) for q in S2]; affiche_(-HX, 0, pi/2, 1.7, 1.45, 1.15, 1.70); affiche_(-HX, 0, pi/2, 8.8, 1.45, 1.15, 1.70)
    # l'arche du salon : ses pilastres, le rideau relevé
    for y_ in (3.4, 7.6): bx(-HX-.24, -HX+.10, y_-.13, y_+.13, 0, 3.2, 'iho', .02, 9)
    bx(-HX-.24, -HX+.12, 3.2, 7.8, 3.1, 3.26, 'iho', .02, 9)
    with G.at(-HX, 0, 0, rz=pi/2): lettres('LE  SALON', 5.5, -.12, 3.40, .20, .012, 'iho', SER, 1.1)
    # le plafond peint : l'ovale, ses feuilles d'or, le lustre
    for r, w in ((1., .05), (.90, .02)): tube([(3.9*r*math.cos(t), 5.0+4.2*r*math.sin(t), HZ-.02) for t in np.linspace(0, 2*pi, F3(65, 33, 17))], w, 'iho', F3(6, 4, 3), L=9)
    if not LOIN: [feuille((3.3*math.cos(t)*k, 5+3.6*math.sin(t)*k, HZ-.03), (math.cos(t+q*.7), math.sin(t+q*.7), .0), .55, .13, 'ihq', creux=.05) for t in np.linspace(0, 2*pi, F3(17, 9, 5))[:-1] for k in (1., .72) for q in S2]
    lustre(0, 4.6, 4.1)
    # le tapis et ses potelets, la banque du vestiaire à droite
    for q in S2: P = [(q*1.15, y) for y in (6.4, 7.9, 9.3)]; [potelet(*p) for p in P]; [corde(P[i], P[i+1]) for i in (0, 1)]
    with G.at(HX-1.25, 4.6, 0, rz=-pi/2):   # la banque capitonnée : BILLETS · VESTIAIRE
        bx(-1.9, 1.9, 0, .62, 0, 1.02, 'ihc', .02, .8); bx(-1.98, 1.98, -.10, .68, 1.02, 1.09, 'ihn', .02, 9); bx(-1.9, 1.9, -.02, 0, .0, .12, 'ihn', .004, 9); n = F3(9, 9, 5)
        for i in range(n): a = -1.86+3.72*i/n; bx(a+.01, a+3.72/n-.01, -.06, 0, .16, .96, 'ihc', .045 if not LOIN else 0, 9); LOIN or [boule(a+3.72/n/2, -.066, z, .016, 'iho', (1, .6, 1), 6, 4) for z in (.38, .72)]
        bx(.7, 1.15, .1, .5, 1.09, 1.36, 'ihn', .02, 9); bx(-1.4, -.9, .12, .45, 1.09, 1.12, 'ihw', .003, 9); lathe(-.2, .3, 1.09, [(.10, 0), (.12, .10), (.08, .26), (.11, .34)], 'iho', F3(14, 9, 6), L=9); LOIN or [boule(-.2+.12*math.cos(i*2.4)*(.4+.6*(i % 3)/2), .3+.12*math.sin(i*2.4)*(.4+.6*(i % 3)/2), 1.50+.05*(i % 4), .05, ('ihv', 'ihw')[i % 2], nu=8, nv=6) for i in range(12)]
    with G.at(HX, 4.6, 0, rz=-pi/2): cadre_or(0, 1.55, 2.9, .95, 'iho', .06); quad_(-1.45, 1.45, -.01, 1.55, 2.50, 'ihn'); lettres('RÉSERVATIONS · VESTIAIRE', 0, -.03, 2.66, .15, .01, 'iho', SER, 1.05); tube([(-1.4, -.18, 2.30), (1.4, -.18, 2.30)], .014, 'iho', 6, L=9); [(bx(x-.02, x+.02, -.34, -.02, 1.70+.0, 2.24, ('ihu', 'ihc', 'ihn', 'ihj', 'ihs')[i % 5], .02, 9)) for i, x in enumerate(np.arange(-1.3, 1.35, F3(.11, .16, .3)))]
def quad_h(x, y): G.add([(x, y-.15, .0025), (x+.15, y, .0025), (x, y+.15, .0025), (x-.15, y, .0025)], [np.array([[0, 1, 2, 3]])], 'ihk', L=9); G.add([(x, y-.05, .004), (x+.05, y, .004), (x, y+.05, .004), (x-.05, y, .004)], [np.array([[0, 1, 2, 3]])], 'iho', L=9)
SA0 = -13.5   # le fond du salon
def salon():   # le salon du bar : les affiches de toutes les époques, le comptoir, les tables nappées
    x0, x1, y0, y1, h = SA0, -HX-.2, 1.2, 9.6, 3.7; sol_(x0, x1, y0, y1, 0, 'ihl', 5); plaf(x0, x1, y0, y1, h, 'ihb', 5); LOIN or [bx(x, x+.012, y0, y1, 0, .002, 'ihc', 0, 9) for x in np.arange(x0, x1, .22)]
    bt(x0-.2, x0, y0, y1, 0, h, 'ihr'); bt(x0-.2, x1, y0-.2, y0, 0, h, 'ihr'); bt(x0-.2, x1, y1, y1+.2, 0, h, 'ihr')
    for X, Y, rz, a, b in ((x0, 0, pi/2, y0, y1), (0, y1, 0, x0, x1), (0, y0, pi, -x1, -x0), (x1, 0, -pi/2, -3.4, -y0), (x1, 0, -pi/2, -y1, -7.6)): soub(X, Y, rz, a, b, .85); frise_or(X, Y, rz, a, b, h, .24)
    with G.at(x0, 5.4, 0, rz=pi/2):   # le comptoir, au fond ; derrière, le grand miroir et les bouteilles
        L_ = 2.6; bx(-L_, L_, -1.62, -1.10, 0, 1.05, 'ihc', .02, .8); bx(-L_-.06, L_+.06, -1.72, -1.02, 1.05, 1.11, 'ihn', .02, 9); [cadre_or(-L_+(i+.5)*2*L_/6, .2, 2*L_/6-.16, .66, 'iho', .018, -1.618) for i in range(6)]; tube([(-L_, -1.80, .22), (L_, -1.80, .22)], .022, 'iho', F3(7, 5, 4), L=9)
        bx(-L_, L_, -.42, 0, 0, .95, 'ihc', .01, .8); bx(-L_, L_, -.44, 0, .95, .99, 'ihn', .008, 9); cadre_or(0, 1.10, 4.8, 1.75, 'iho', .09); quad_(-2.4, 2.4, -.012, 1.10, 2.85, 'ihz')
        for z in (1.35, 1.85): bx(-2.3, 2.3, -.24, -.02, z, z+.03, 'ihn', .006, 9); bouteilles(-2.25, 2.25, -.13, z+.03, F3(26, 18, 8), int(z*10))
        for q in S2: lathe(q*1.9, -1.4, 1.11, [(.05, 0), (.05, .02), (.016, .04), (.016, .42), (.04, .46), (.016, .50), (.016, .56)], 'iho', F3(10, 7, 5), L=9); c = G.cur; sur('v_moR'); lathe(q*1.9, -1.4, 1.60, [(.16, 0), (.10, .20)], 'vro', F3(18, 11, 7), L=9); G.objet(c)
        lathe(.2, -1.38, 1.11, [(.10, 0), (.12, .02), (.15, .22), (.165, .23)], 'ihz', F3(16, 10, 7), L=9); [lathe(.2+.05*q, -1.38, 1.22, [(.04, 0), (.04, .16), (.015, .24), (.015, .32), (0, .32)], 'ihe', F3(8, 6, 5), L=9) for q in S2]
        for i in range(4): x = -1.8+1.2*i; lathe(x, -2.15, 0, [(.19, 0), (.19, .02), (.03, .05), (.03, .70)], 'iho', F3(14, 9, 6), L=9); lathe(x, -2.15, .70, [(.17, 0), (.18, .03), (.17, .08), (0, .10)], 'ihv', F3(16, 10, 6), L=9)
    for i, (x, y) in enumerate(((-7.0, 2.6), (-9.3, 2.5), (-7.0, 8.5), (-9.4, 8.6), (-8.5, 5.5))): table_n(x, y, 0, .40, seau=i % 2 == 0, lampe_=i % 2 == 1, k=i*1.3); [bistrot(x+.62*math.cos(t), y+.62*math.sin(t), t+pi/2, 0) for t in (i*.4, i*.4+pi)]
    for i, y in enumerate((2.35, 8.45)): affiche_(x0, 0, pi/2, y, 1.25, 1.05, 1.55)
    for x in (-6.6, -8.3, -10.0, -11.7): affiche_(0, y1, 0, x, 1.15, 1.0, 1.50); affiche_(0, y0, pi, -x, 1.15, 1.0, 1.50)
    for x, y in ((-7.6, 3.6), (-7.6, 7.3)):   # les ventilateurs du plafond et leurs globes
        tube([(x, y, 3.05), (x, y, h)], .018, 'iho', 6, L=9); lathe(x, y, 3.0, [(.05, 0), (.10, .03), (.10, .12), (.03, .16)], 'iho', F3(14, 9, 6), L=9); [nappe([[(x+math.cos(t+w*.10/r)*r, y+math.sin(t+w*.10/r)*r, 3.07+.02*w) for w in (-1, 1)] for r in (.14, .35, .72)], 'ihm', double=True, L=9) for t in np.linspace(.3, 2*pi+.3, 5)[:-1]]; c = G.cur; sur('v_moL'); boule(x, y, 2.92, .11, 'vbl', nu=F3(14, 9, 6), nv=F3(9, 6, 4)); G.objet(c)
TABLES = [(x, 12.9) for x in (-11.2, -7.5, -3.9, 3.9, 7.5, 11.2)]+[(x, 17.6) for x in (-12., -9.6, -6.1, -2.9, 2.9, 6.1, 9.6, 12.)]+[(x, 22.0) for x in (-11.7, -8.6, -5.5, -2.5, 2.5, 5.5, 8.6, 11.7)]+[(x, 25.0) for x in (-7.0, -4.2, -1.5, 1.5, 4.2, 7.0)]
def salle():
    sur('b_inS'); Q = 14.1; Q2 = 19.1; CX = 1.25
    for y0, y1, z in ((S0-.4, 15., 0), (15., 20., -.5), (20., S1+.2, -1.)): sol_(-SX, SX, y0, y1, z, 'iht', 9)
    for y, z in ((15., 0.), (20., -.5)):   # les gradins : la contremarche, le garde-corps de laiton, les trois marches de l'allée
        for q in S2: a, b = sorted((q*CX, q*SX)); bx(a, b, y-.06, y+.02, z-.52, z+.02, 'ihn', .01, 9); bx(a, b, y-.07, y+.03, z-.02, z+.03, 'iho', .01, 9); tube([(q*CX, y-.03, z+.62), (q*SX, y-.03, z+.62)], .022, 'iho', F3(7, 5, 4), L=9); [tube([(x*q, y-.03, z), (x*q, y-.03, z+.62)], .015, 'iho', F3(6, 4, 3), L=9) for x in np.linspace(CX, SX, F3(12, 9, 6))]; LOIN or nappe([[(q*(CX+(SX-CX)*u), y-.03+.02*math.sin(u*150), z+.05+.52*v) for u in np.linspace(0, 1, F3(121, 61, 9))] for v in (0, 1)], 'ihs', double=True, L=9)
        for k in range(1, 3): bx(-CX, CX, y+.02, y+.30*k, z-.5, z-k*.5/3, 'iht', .01, 9); bx(-CX, CX, y+.30*k-.03, y+.30*k+.01, z-k*.5/3-.02, z-k*.5/3+.006, 'iho', .004, 9)
    for s in S2:   # les longs murs : velours, fresques encadrées, appliques, tentures
        bt(*sorted((s*SX, s*(SX+.2))), S0, S1, -1.02, SZ, 'ihr'); rz = -s*pi/2
        for y0, y1, z in ((S0, 15, 0), (15, 20, -.5), (20, S1, -1.)):
            a, b = sorted((-s*y0, -s*y1)); 
            with G.at(0, 0, z): soub(s*SX, 0, rz, a, b, 1.1)
        frise_or(s*SX, 0, rz, *sorted((-s*S0, -s*S1)), SZ-.2, .44); [affiche_(s*SX, 0, rz, -s*y, z, 1.9, 2.75) for y, z in ((12.8, 1.8), (17.5, 1.4), (23.0, 1.0))]; [applique(s*SX, 0, rz, -s*y, z) for y, z in ((11.3, 2.7), (14.4, 2.7), (15.9, 2.3), (19.2, 2.3), (21.0, 1.9), (25.0, 1.9))]
        for y in (15.35, 20.35): colonne(s*8.2, y, NIV(y), SZ-.1)
        for y in (14.9, 19.9, 26.6): nappe([[(s*(SX-.06-.10*abs(math.sin(u*9+v))-.10*(1-v)*0), y-.42+.84*u*(1-.55*math.sin(pi*min(1, v*1.0))**3*.8)+.42*.55*.8*math.sin(pi*v)**3*0, -1.+(SZ+.6)*v) for u in np.linspace(0, 1, F3(25, 13, 7))] for v in np.linspace(0, 1, F3(11, 7, 4))], 'ihv', double=True, L=9)
    bt(-SX, -1.35, S0-.4+.05, S0, 0, SZ, 'ihr'); bt(1.35, SX, S0-.4+.05, S0, 0, SZ, 'ihr'); bt(-1.35, 1.35, S0-.4+.05, S0, 2.75, SZ, 'ihr'); [soub(0, S0, pi, *sorted((q*1.5, q*SX))) for q in S2]; [panneaux(0, S0, pi, *sorted((q*1.7, q*SX)), 1.4, 4.6, n=5) for q in S2]; frise_or(0, S0, pi, -SX, SX, SZ-.2, .44)
    with G.at(0, S0, 0, rz=pi): cadre_or(0, 3.3, 5.0, 1.6, 'iho', .10); quad_(-2.5, 2.5, -.02, 3.3, 4.9, 'ihs'); lettres('MOULIN ROUGE', 0, -.03, 3.95, .52, .04, 'iho', SER, 1.0); lettres('PARIS  1889', 0, -.03, 3.52, .20, .02, 'iho', SER, 1.2); [bx(q*1.42-.09, q*1.42+.09, -.12, 0, 0, 2.85, 'ihn', .015, 9) for q in S2]; bx(-1.55, 1.55, -.12, 0, 2.75, 2.88, 'iho', .02, 9)
    # le plafond : le grand vélum rouge tendu en éventail, l'anneau d'or, les guirlandes d'ampoules
    n, nr = F3(97, 49, 25), F3(7, 5, 3); C = (0., 19.0); f = lambda t, u: (C[0]+15.*u*math.cos(t), C[1]+9.4*u*math.sin(t)); V_ = lambda t, u: SZ+.75*(1-u)**1.4-.32*math.sin(pi*u)-.10*u*abs(math.sin(t*16)); cl = lambda p: (max(-SX, min(SX, p[0])), max(S0, min(S1+.1, p[1])))
    nappe([[(*cl(f(t, u*1.45)), V_(t, min(1, u*1.1))) for t in np.linspace(0, 2*pi, n)] for u in np.linspace(.07, 1, nr)], 'ihs', double=True, L=9); lathe(0, 19., SZ+.35, [(0, 0), (.5, -.02), (.95, .06), (1.15, .16), (1.2, .42)], 'iho', F3(36, 20, 10), L=9); plaf(-SX, SX, S0, S1, SZ+1.2, 'ihf', 3)
    sur('v_moL')
    for i in range(F3(16, 12, 8)): t = 2*pi*i/F3(16, 12, 8)+.2; [boule(*cl(f(t, u)), V_(t, min(1, u/1.45*1.1))-.10-.10*math.sin(pi*u), .034, 'vja' if (i+k) % 2 else 'vam', nu=F3(7, 5, 4), nv=F3(5, 4, 3)) for k, u in enumerate(np.linspace(.16, .98, F3(15, 10, 6)))]
    sur('b_inS'); [table_(i, x, y) for i, (x, y) in enumerate(TABLES)]
    # l'arc de scène : les pieds-droits, l'arc doré, le petit moulin, les ampoules ; la rampe
    O = 7.4; ZL = 5.9
    for s in S2:
        a, b = sorted((s*O, s*SX)); bt(a, b, S1, S1+.5, -1.02, SZ+.6, 'ihr'); soub_ = (a, b)
        with G.at(0, S1, -1.): soub(0, 0, 0, *(sorted((s*(O+.8), s*SX))), 1.1)
        x = s*(O+.40); bx(x-.40, x+.40, S1-.22, S1+.5, -1., SZ-.2, 'ihs', .02, .9); [bx(x+q*.34-.05, x+q*.34+.05, S1-.29, S1-.10, -.9, SZ-.3, 'iho', .02, 9) for q in S2]; bx(x-.46, x+.46, S1-.30, S1, -1., -.55, 'ihn', .02, 9); affiche_(0, S1, 0, s*11.0, .7, 2.3, 3.3); applique(0, S1, 0, s*9.3, 2.2); applique(0, S1, 0, s*12.7, 2.2)
        with G.at(s*(O+3.5), S1, 0): pass
    bt(-O, O, S1, S1+.5, ZL, SZ+.6, 'ihr'); Z_ = lambda u: ZL-.30+.75*(1-u*u); [tube([(O*u, S1-.16-.05*k, Z_(u)+.22*k) for u in np.linspace(-1.03, 1.03, F3(49, 25, 13))], (.10, .05, .07)[k], 'iho', F3(8, 6, 4), L=9) for k in range(3)]
    nappe([[(O*u, S1-.14, z) for u in np.linspace(-1.03, 1.03, F3(49, 25, 13))] for z in (0,)]*1+[[(O*u, S1-.14, z) for u in np.linspace(-1.03, 1.03, F3(49, 25, 13))] for z in (0,)], 'ihs', double=True, L=9) if False else nappe([[(O*u, S1-.13, (Z_(u)-.02)*(1-v)+(Z_(u)+.46)*v) for u in np.linspace(-1.03, 1.03, F3(49, 25, 13))] for v in (0, 1)], 'ihs', double=True, L=9)
    with G.at(0, S1-.30, Z_(0)+.15):   # l'écusson : le petit moulin rouge sur son soleil d'or
        ovale(0, .45, .95, .72, 0, 'iho', n=(33, 21, 11)); ovale(0, .45, .86, .64, -.02, 'ihf', n=(33, 21, 11)); plat_([(-.20, .02), (.20, .02), (.14, .52), (-.14, .52)], -.05, 'ihv'); plat_([(-.19, .51), (.19, .51), (.10, .72), (0, .77), (-.10, .72)], -.055, 'ihv'); [plat_([(c*r-s_*w, .60+s_*r+c*w) for r, w in ((.06, -.045), (.46, -.045), (.46, .045), (.06, .045))], -.08, 'iho') for c, s_ in [(math.cos(t), math.sin(t)) for t in (.5, .5+pi/2, .5+pi, .5+1.5*pi)]]
    sur('v_moL'); m = F3(58, 40, 20); [boule(O*u, S1-.24, Z_(u)+.23, .040, 'vam' if i % 2 else 'vja', nu=F3(8, 6, 4), nv=F3(6, 4, 3)) for i, u in enumerate(np.linspace(-1, 1, m))]; [boule(s*(O+.40), S1-.235, z, .036, 'vam' if i % 2 else 'vja', nu=F3(8, 6, 4), nv=F3(6, 4, 3)) for s in S2 for i, z in enumerate(np.linspace(-.35, ZL-.1, F3(26, 18, 9)))]; sur('b_inS')
    # la scène : le plancher laqué, le nez doré et ses ampoules, les coulisses rouges, le grand escalier de lumière
    bx(-O-.1, O+.1, S1-.25, S1+.05, -1., .06, 'ihs', .02, 9); bx(-O-.15, O+.15, S1-.33, S1+.1, .04, .12, 'iho', .03, 9); [cadre_or(-O+(i+.5)*2*O/9, -.82, 2*O/9-.25, .62, 'iho', .03, S1-.25) for i in range(9)]
    sol_(-SX, SX, S1+.0, SF, .10, 'ihn', 9); bt(-SX, SX, SF, SF+.2, 0, SZ+.6, 'ihu'); [bt(*sorted((s*SX, s*(SX+.2))), S1, SF, 0, SZ+.6, 'ihu') for s in S2]; plaf(-SX, SX, S1+.5, SF, SZ+.6, 'ihu', 3); bx(-O, O, SF-3.2, SF-3.1, .1, .11, 'iho', 0, 9)
    for s in S2:
        for i, y in enumerate((29.4, 31.4, 33.4)): nappe([[(s*(O+.1-.35*i*0+3.2*u)-s*.0, y+.10*math.sin(u*40+i), .1+(SZ+.4)*v) for u in np.linspace(0, 1, F3(41, 21, 9))] for v in (0, 1)], 'ihv', double=True, L=9)
    nappe([[(x, S1+.62+.05*math.sin(x*7), z) for x in np.linspace(-O-.2, O+.2, F3(121, 61, 21))] for z in (ZL-.75, SZ+.5)], 'ihv', double=True, L=9); tube([(x, S1+.60, ZL-.75) for x in np.linspace(-O-.2, O+.2, 5)], .05, 'iho', 6, L=9)
    for k in range(7):   # sept marches bordées de lumière
        w = 3.6+.0*k; y = 32.6+.38*k; z = .1+.24*(k+1); bx(-w, w, y, SF-.35, .1+.24*k, z, 'imq', .008, 9); bx(-w-.01, w+.01, y-.015, y+.03, z-.022, z+.006, 'iho', .004, 9); sur('v_moL'); bx(-w+.05, w-.05, y-.012, y, z-.075, z-.035, 'vbl', 0, 9); sur('b_inS')
    for s in S2: lisr([(s*3.75, 32.4, .1), (s*3.75, 32.5, 1.05), (s*3.75, 34.9, 2.6), (s*3.75, 35.6, 2.7)], .05, 'iho', F3(8, 6, 4), 4); [tube([(s*3.75, 32.6+.38*k, .1+.24*k), (s*3.75, 32.6+.38*k, 1.05+.235*k)], .022, 'iho', F3(6, 4, 3), L=9) for k in range(7)]
    sur('v_moL'); [boule(x, S1-.30, .145, .030, 'vam', nu=F3(8, 6, 4), nv=F3(6, 4, 3)) for x in np.linspace(-O, O, F3(38, 26, 14))]; sur('b_inS')
def table_(i, x, y):
    z = NIV(y); table_n(x, y, z, .44, seau=i % 3 == 0, k=i*.9); [chaise_v(x+q*.40, y-.66, -q*.16, z) for q in S2]
if __name__ == '__main__':
    LOIN = False; NR = np.random.default_rng(84); sculpt.FIN = .5 if MOB else 1.; hall(); salon(); salle()
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]; import json; open(os.environ.get('TMPDIR', '/tmp')+'/moulin_in.json', 'w').write(json.dumps(dict(aff=AFF, tables=TABLES), separators=(',', ':')))
    LAMPES['b_inH'] = [(0, 4.5, 3.0, 4), (3, 2, 2.6), (-3, 8, 2.6), (-8, 5, 2.8, 3), (-11.6, 3, 2.6, 1.5), (-9, 8, 2.6, 1.5)]; LAMPES['b_inS'] = [(x, y, NIV(y)+3.2, 3.) for x in (-9.5, -3.3, 3.3, 9.5) for y in (13., 18., 23.5)]+[(-3, 30, 4., 4), (3, 30, 4., 4)]
    SANS_FOND = True; finition('moulin_in', sols={n: None for n in G.objs}, vu=('v_moL', 'v_moR'), r_l=.05, clair=.16)

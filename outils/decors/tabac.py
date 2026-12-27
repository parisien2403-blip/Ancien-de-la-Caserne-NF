# (10.554) Le bar-tabac de 1990 : le comptoir de tabac et son mur de cigarettes, le zinc, la presse, le loto, le flipper, la cabine du téléphone, l'arrière-salle ; dehors, la rue derrière la vitrine
#   python tabac.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte sur la rue à y = 0, le fond à y = 13
import os; _d = os.path.dirname(os.path.abspath(__file__)); _s = open(_d+'/mess.py').read().split("\n# ---------- les meubles d'inox")[0]; exec(_s)
_b = _s[_s.index("def bar():"):_s.index("def volute_c")]; _l = _b.split('\n'); _l[1] = "    L_ = 5.2; w = L_/2"
_b = '\n'.join(_l).replace("G.at(c, y, 0, rz=pi)", "G.at(2.3, 4.7, 0, rz=-pi/2)").replace("G.at(-4.9, -11.98, 0, rz=pi)", "G.at(3.98, 4.7, 0, rz=-pi/2)").replace("w = 2.35;", "w = 2.6;").replace("'BAR DU MESS'", "'VINS  ·  BIÈRES  ·  CAFÉ'").replace("range(4): tabouret(-w+.6+(3-k)*(L_-1.2)/3, -.75)", "range(5): tabouret(-w+.5+k*(L_-1.)/4, -.68)"); exec(_b)
_lt = lettres
def lettres(t, x, y, z, h, e, m, f='LiberationSerif-Bold.ttf', ec=1., L=9):   # les petites : peintes, à plat (sans épaisseur)
    if h > .15: _lt(t, x, y, z, h, e, m, f, ec, L); return
    if LOIN and h < .08: return
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FT+f); c.align_x = 'CENTER'; c.size = 1; c.space_character = ec; c.dimensions = '2D'; c.fill_mode = 'FRONT'; c.resolution_u = 2 if h > .06 and not MOB else 1; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; k = h/(V[:, 1].max()-V[:, 1].min()); V = np.c_[V[:, 0]*k+x, np.full(len(V), y-e), (V[:, 1]-V[:, 1].min())*k+z]; by = {}
    for q in F: n_ = np.cross(V[q[1]]-V[q[0]], V[q[2]]-V[q[0]]); by.setdefault(len(q), []).append(q if n_[1] < 0 else q[::-1])
    G.add(V, [np.array(v) for v in by.values()], m, L=L); o.to_mesh_clear(); bpy.data.objects.remove(o)
W, P, H_ = 4., 13., 3.55; SAN, SAB, SER = 'LiberationSans-Bold.ttf', 'LiberationSans-Bold.ttf', 'LiberationSerif-Bold.ttf'
for n, c, k in (('mrj2', '#e9d6a2', dict(tex='platre', ech=2)), ('pla', '#d9c592', dict(tex='platre', ech=2)), ('rtb', '#c3202c', {}), ('jtb', '#f1c21b', {}), ('btb', '#1d4fa0', {}), ('bcz', '#7fb4de', {}), ('vtb', '#1f6b45', {}), ('ntb', '#17171a', {}), ('blt', '#f6f3ea', {}), ('orl', '#ee7a1c', {}), ('ros', '#d9568a', {}), ('grs', '#8f9499', {}), ('vit', '#aebfc4', {}), ('cui2', '#5d1a1c', {}), ('mbr', '#ece6da', dict(tex='marbre_d', ech=1.2)), ('ecv', '#1d2f2a', {}), ('ecb', '#8fb8d8', {}), ('gaz', '#d8d4c6', {}), ('cig1', '#a8713e', {}), ('dent', '#f7f3e8', {}), ('ciel', '#bcd3e6', {}), ('fac', '#e2d3b0', dict(tex='assise', ech=2.4)), ('fac2', '#cdbb94', dict(tex='taille', ech=2)), ('zcg', '#6d7680', {}), ('vfe', '#2c3640', {}), ('bit', '#4c4b4c', dict(tex='bitume', ech=2.4)), ('tro', '#9d978c', dict(tex='bitume', ech=2.4))): mat(n, c, **k)
CL = ('rtb', 'btb', 'blt', 'jtb', 'vtb', 'bcz', 'ntb', 'orl', 'ros', 'gaz')
def murs_t():
    nappe([[(x, y, 0) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, P, 27)], 'gre', vers=(0, 0, 1), L=9); nappe([[(x, y, H_-.01) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, P, 27)], 'pla', vers=(0, 0, -1), L=9)
    mur_l('y', -W, 1, 0, P, h=H_, m='mrj2'); mur_l('y', W, -1, 0, P, h=H_, m='mrj2'); mur_l('x', P, -1, -W, W, [(1.7, 2.6, 0, 2.15)], H_, 'mrj2'); corniche_p(-W, W, 0, P, H_-.01, .7)
    # la cloison ajourée de l'arrière-salle : deux piliers, une arche basse
    for s in S2: bx(*sorted((s*W, s*(W-.32))), 8.1, 8.32, 0, H_, 'mrj2', .01, .7); lambris('x', 8.1, -1, *sorted((s*W, s*(W-.32)))); bx(s*(W-.32)-.05, s*(W-.32)+.05, 8.06, 8.36, 0, 2.95, 'ch4', .012, .9)
    bx(-W, W, 8.1, 8.32, 2.95, H_, 'mrj2', .01, .7); bx(-W+.27, W-.27, 8.06, 8.36, 2.85, 2.97, 'ch4', .012, .9); lettres('TÉLÉPHONE   ·   TOILETTES', 1.35, 8.05, 3.08, .13, .008, 'ch4', SER, 1.1)
    # la façade : la porte à deux battants, les deux vitrines, leurs traverses, l'imposte
    mur_l('x', 0, 1, -W, W, [(-3.7, -.95, .62, 3.0), (-.72, .72, 0, 3.0), (.95, 3.7, .62, 3.0)], H_, 'mrj2')
    for a, b, z0 in ((-3.7, -.95, .62), (.95, 3.7, .62), (-.72, .72, 0)):
        for q in ((a, a+.07, z0, 3.), (b-.07, b, z0, 3.), (a, b, 2.93, 3.), (a, b, 2.28, 2.35), (a, b, z0, z0+(.09 if z0 else .02))): bx(q[0], q[1], -.10, .0, q[2], q[3], 'ch2', .008, 9)
        ebras('x', -.12, .02, a, b, z0, 3., 'ch4', z0 > 0); encadr('x', 0, 1, a, b, z0, 3., .07, .012)
    [bx(x-.03, x+.03, -.09, -.02, .62, 2.93, 'ch2', .006, 9) for x in (-2.33, 2.33)]; bx(-.04, .04, -.10, 0, 0, 2.3, 'ch2', .006, 9)
    for s in S2: bx(*sorted((s*.05, s*.65)), -.09, -.02, .02, .72, 'ch2', .01, 9); cadre_b(*sorted((s*.11, s*.59)), .10, .64, -.02, 1); tube([(s*.10, -.02, 1.0), (s*.10, .05, 1.0), (s*.10, .05, 1.35), (s*.10, -.02, 1.35)], .012, 'lai', 7, L=9)
    # les brise-bise de dentelle sur leur tringle de laiton
    for a, b in ((.95, 2.30), (2.36, 3.7), (-3.7, -2.36)):
        tube([(a+.05, .03, 1.62), (b-.05, .03, 1.62)], .010, 'lai', 6, L=9); X = np.linspace(a+.08, b-.08, F3(46, 24, 12)); nappe([[(x, .03+.018*math.sin(i*1.35), z+(.025*abs(math.sin(i*.7)) if z < .9 else 0)) for i, x in enumerate(X)] for z in (1.60, 1.3, 1.0, .76)], 'dent', double=True, L=9); [boule(x, .03, 1.62, .017, 'lai', nu=6, nv=4) for x in X[::4]]
    # le tapis-brosse, le porte-parapluies, le porte-manteau
    bx(-.6, .6, .18, .85, .001, .014, 'ntb', .004, 9); [bx(-.56+k*.1, -.53+k*.1, .21, .82, .012, .018, 'grs', .001, 9) for k in range(12)]
    lathe(.98, .34, 0, [(.13, 0), (.14, .01), (.13, .55), (.145, .57), (.12, .56), (.11, .02), (0, .02)], 'lai', F3(22, 13, 8), L=9); [(tube([(.98+q*.05, .34+q*.03, .04), (.98+q*.09, .34-q*.04, .80)], [.012, .022], c, 7, L=9), lisr([(.98+q*.09, .34-q*.04, .80), (.98+q*.10, .34-q*.04, .88), (.98+q*.13, .34-q*.04, .89), (.98+q*.14, .34-q*.04, .84)], .010, 'noy', 6, 4)) for q, c in ((-1, 'ntb'), (0, 'btb'), (1, 'cui2'))]
def paquet(x, y, z, k, w=.056, d=.022, h=.088):   # un paquet : le corps, le bandeau, le filet
    c, e = CL[k % 10], ('blt', 'rtb', 'btb', 'ntb', 'jtb', 'blt', 'orl', 'blt', 'btb', 'rtb')[(k*3) % 10]; e = e if e != c else 'blt'; x0, x1, y0 = x-w/2, x+w/2, y-d
    G.add([(x0, y0, z), (x1, y0, z), (x1, y0, z+h), (x0, y0, z+h), (x0, y, z+h), (x1, y, z+h)], [np.array([[0, 1, 2, 3], [3, 2, 5, 4]])], c, L=9)
    if LOIN or MOB and k % 2: return
    q = lambda a, b, u, v, p: G.add([(a, y0-p, z+h*u), (b, y0-p, z+h*u), (b, y0-p, z+h*v), (a, y0-p, z+h*v)], [np.array([[0, 1, 2, 3]])], e, L=9)
    q(x0, x1, (.52, .30, .62)[k % 3], (.72, .55, .80)[k % 3], .0008); k % 2 and q(x-w*.22, x+w*.22, .12, .24, .0008)
def coin_tabac():
    with G.at(-W+.02, 3.55, 0, rz=pi/2):   # le mur de cigarettes, face à la salle
        w = 2.15; bx(-w, w, -.40, 0, 0, .86, 'ch2', .008, .7); bx(-w-.03, w+.03, -.43, 0, .86, .90, 'ch4', .010, .8); nd = 7; dw = 2*w/nd
        for k in range(nd): u = -w+(k+.5)*dw; [(cadre_b(u-dw/2+.02, u+dw/2-.02, z, z+.24, -.40, -1), boule(u, -.435, z+.12, .013, 'lai', nu=8, nv=5)) for z in (.08, .34, .60)]
        bx(-w, w, -.02, 0, .90, 2.55, 'ch3', .002, .7); nx = 4
        for i in range(nx+1): u = -w+i*2*w/nx; bx(u-.022, u+.022, -.17, 0, .90, 2.55, 'ch2', .006, 9)
        Z = np.arange(.98, 2.45, .128)
        for j, z in enumerate(Z):
            bx(-w, w, -.13, 0, z-.012, z, 'ch2', .002, .9); bx(-w, w, -.135, -.128, z-.014, z+.012, 'lai', .001, 9)
            for i in range(nx):
                a, b = -w+i*2*w/nx+.03, -w+(i+1)*2*w/nx-.03; n = int((b-a)/.062)
                for q in range(n): paquet(a+(q+.5)*(b-a)/n, -.04, z, int(abs(math.sin((i*7+j*13+(q//3)*3.7)*12.9898)*4375.5)) % 30, w=.054, d=.07)
        bx(-w-.06, w+.06, -.24, 0, 2.55, 2.98, 'rtb', .012, .8); [bx(-w-.08, w+.08, -.26, 0, a, a+.03, 'lai', .006, .9) for a in (2.55, 2.96)]; lettres('TABACS', -1.2, -.245, 2.66, .22, .014, 'blt', SAN, 1.15); lettres('CIGARES  ·  PIPES  ·  TIMBRES', .95, -.245, 2.715, .092, .008, 'jtb', SAN, 1.0)
        # l'horloge ronde au-dessus
    with G.at(-2.45, 3.55, 0, rz=pi/2):   # le comptoir du tabac : la vitrine, ses briquets et ses pipes
        w = 1.85; bx(-w, w, -.28, .24, .10, .62, 'ch2', .008, .7); bx(-w+.02, w-.02, -.25, .24, 0, .11, 'ch4', .006, .8); n = 5; dw = 2*w/n; [cadre_b(-w+k*dw+.04, -w+(k+1)*dw-.04, .14, .58, -.28, -1) for k in range(n)]
        bx(-w, w, .10, .24, .62, 1.02, 'ch2', .004, .8); bx(-w, w, -.27, .10, .62, .632, 'cui2', .001, 9); bx(-w, w, -.24, .10, .82, .828, 'vit', .001, 9); [bx(x-.012, x+.012, -.29, -.265, .62, 1.0, 'lai', .002, 9) for x in np.linspace(-w+.012, w-.012, 6)]; [bx(-w, w, -.29, -.265, z, z+.018, 'lai', .002, 9) for z in (.62, .985)]; bx(-w-.03, w+.03, -.31, .27, 1.003, 1.045, 'ac2', .012, .8)
        for k in range(26): x = -w+.10+k*.14; m = CL[(k*7) % 10]; [bx(x+q*.028-.009, x+q*.028+.009, -.20, -.185, .632, .70, CL[(k*7+q) % 10], .002, 9) for q in range(3)]; LOIN or [bx(x+q*.028-.009, x+q*.028+.009, -.20, -.185, .70, .714, 'in3', .001, 9) for q in range(3)]
        for k in range(12): x = -w+.2+k*.3; lathe(x, -.10, .83, [(.014, 0), (.019, .012), (.018, .042), (.013, .042), (.011, .01), (0, .01)], ('ma2', 'mar', 'ntb')[k % 3], F3(12, 8, 6), L=9); lisr([(x, -.10, .842), (x+.05, -.10, .852), (x+.10, -.09, .875), (x+.14, -.08, .880)], [.009, .007, .006, .005], ('ma2', 'mar', 'ntb')[k % 3], 6, 4)
        # dessus : la caisse, les télécartes, le loto, les bonbons, le pèse-lettres, le cendrier publicitaire
        caisse(-1.45, .02, 1.045)
        bx(-.98, -.62, -.12, .10, 1.045, 1.36, 'btb', .008, 9); [bx(-.955+c*.115, -.855+c*.115, -.126, -.119, 1.07+r*.085, 1.135+r*.085, CL[(c*3+r*2+1) % 10], .001, 9) for c in range(3) for r in range(3)]; lettres('TÉLÉCARTES', -.80, -.122, 1.325, .028, .002, 'blt', SAN)
        bx(.95, 1.42, -.02, .22, 1.045, 1.20, 'gaz', .015, 9); nappe([[(x, y, z) for x in (1.0, 1.24)] for y, z in ((-.018, 1.10), (-.018, 1.19))], 'ecv', vers=(0, -1, 0), L=9); [bx(1.27+c*.03, 1.292+c*.03, -.03, -.018, 1.08+r*.026, 1.098+r*.026, 'blt', .002, 9) for c in range(4) for r in range(4)]; bx(1.06, 1.3, .06, .16, 1.20, 1.212, 'blt', .002, 9); bx(.95, 1.42, .16, .20, 1.20, 1.44, 'rtb', .008, 9); lettres('LOTO', 1.185, .158, 1.28, .10, .004, 'blt', SAN)
        for k in range(4): x = -.42+k*.17; bx(x-.075, x+.075, -.20, .0, 1.045, 1.12, CL[(k*3+3) % 10], .004, 9); [boule(x-.05+q*.033, -.16+r*.05, 1.125, .015, CL[(k+q+r) % 10], (1, 1, .7), 6, 4) for q in range(4) for r in range(3)]
        lathe(.40, .02, 1.045, [(.075, 0), (.075, .012), (.012, .02), (.012, .10), (.06, .115), (.06, .12), (0, .12)], 'in3', F3(18, 11, 7), L=9); lathe(.72, -.14, 1.045, [(.06, 0), (.075, .028), (.058, .026), (.048, .008), (0, .008)], 'jtb', F3(18, 11, 7), L=9)
    G_carotte()
def G_carotte():   # la carotte, dans la vitrine : on la voit de l'intérieur
    for s in S2:
        x = -1.55; nappe([[(x+a*s*.0+.0+(-.16 if u < 0 else .16)*(1-.0)*abs(1), .16+s*.05, z) for u in S2] for a, z in ((0, 2.2), (0, 2.86))], 'rtb', vers=(0, s, 0), L=9)
    bx(-1.72, -1.38, .10, .22, 2.18, 2.88, 'rtb', .02, 9); lettres('TABAC', -1.55, .095, 2.50, .075, .006, 'blt', SAN)
    with G.at(-1.55, .16, 0, rz=pi): lettres('TABAC', 0, -.065, 2.50, .075, .006, 'blt', SAN)
def presse():   # le mur de la presse : cinq rangs de couvertures, les quotidiens en bas
    with G.at(-W+.03, 6.95, 0, rz=pi/2):
        w = 1.0; bx(-w, w, -.04, 0, .2, 2.3, 'ch4', .004, .8); [bx(*sorted((s*w, s*(w+.04))), -.34, 0, 0, 2.32, 'ch2', .008, 9) for s in S2]; bx(-w-.04, w+.04, -.30, 0, 2.32, 2.58, 'btb', .01, .8); lettres('JOURNAUX  ·  REVUES', 0, -.305, 2.40, .11, .008, 'blt', SAN, 1.0)
        for j in range(5):
            y0, z0 = -.30+j*.055, .42+j*.37; bx(-w, w, y0-.03, y0+.05, z0-.02, z0, 'ch2', .004, 9); bx(-w, w, y0-.035, y0-.028, z0-.02, z0+.05, 'lai', .001, 9)
            for i in range(8):
                x = -w+.125+i*.25; k = (i*5+j*7+3) % 10; a, b = x-.105, x+.105; f = lambda t: (y0+.0+t*.10, z0+t*.29); g_ = lambda u0, u1, t0, t1, m, e: nappe([[(a+(b-a)*u, f(t)[0]-e, f(t)[1]) for u in (u0, u1)] for t in (t0, t1)], m, vers=(0, -1, .3), L=9)
                g_(0, 1, 0, 1, CL[k], 0); g_(.05, .95, .78, .95, 'blt' if k not in (2, 9) else 'rtb', .002)
                if LOIN: continue
                g_(.10, .82, .82, .91, CL[(k+4) % 10] if (k+4) % 10 not in (2, 9) else 'ntb', .003); g_(.12, .88, .12, .70, ('gaz', 'pou', 'bcz', 'grs', 'ros')[(i+j) % 5], .002)
                q = (i*3+j) % 4; yz = lambda t: f(t)
                if q == 0: boule(x, f(.52)[0]-.004, f(.52)[1], .036, 'pou', (1, .12, 1.2), 10, 7); g_(.25, .75, .12, .36, CL[(k+2) % 10], .004)
                elif q == 1: g_(.2, .8, .22, .36, CL[(k+3) % 10], .004); g_(.32, .66, .36, .46, CL[(k+3) % 10], .004); [boule(a+(b-a)*u, f(.2)[0]-.005, f(.2)[1], .014, 'ntb', (1, .3, 1), 8, 5) for u in (.32, .68)]
                elif q == 2: [g_(.16, .16+.6*r, .20+.11*t, .25+.11*t, 'ntb', .004) for t, r in enumerate((1, .7, .9, .5))]
                else: boule(x, f(.42)[0]-.004, f(.42)[1], .045, CL[(k+6) % 10], (1, .1, 1), 12, 8); boule(x, f(.42)[0]-.008, f(.42)[1], .022, 'jtb', (1, .1, 1), 10, 6)
        for i in range(5): x = -.8+i*.4; [bx(x-.16, x+.16, -.46, -.10, .10+q*.012, .110+q*.012, 'gaz' if q % 2 else 'dent', .002, 9) for q in range(9)]; lettres(('LE MATIN', 'LE SOIR', 'LA COURSE', 'LE SPORT', "L'ÉCHO")[i], x, -.462, .150, .03, .001, 'ntb', SER) if not LOIN else None
        bx(-w, w, -.50, -.04, .02, .10, 'ch2', .006, 9)
def flip():   # le flipper : la caisse, la glace inclinée, le fronton lumineux « LUNAPARK »
    with G.at(-3.05, 9.55, 0, rz=pi/2):
        zc = lambda y: .98+(y+.65)/1.3*.14; f = .34
        nappe([[(x, y, zc(y)) for x in (-f, f)] for y in (-.65, 0, .65)], 'ntb', vers=(0, 0, 1), L=9); [nappe([[(s*f, y, z) for y in (-.65, .65)] for z in (.58,)]+[[(s*f, y, zc(y)+.02) for y in (-.65, .65)]], 'rtb', vers=(s, 0, 0), L=9) for s in S2]; bx(-f, f, -.67, -.64, .58, zc(-.65)+.02, 'rtb', .006, 9); bx(-f, f, -.64, .65, .57, .58, 'ntb', .002, 9)
        [nappe([[(s*(f-.012+e), y, zc(y)+h) for y in (-.66, .60)] for e, h in ((-.02, .024), (.02, .024), (.02, -.03))], 'in3', double=True, L=9) for s in S2]; bx(-f-.01, f+.01, -.69, -.655, zc(-.65)-.05, zc(-.65)+.03, 'in3', .010, 9)
        [tube([(a*(f-.03), b*.60, .02), (a*(f-.03), b*.60, .62)], .020, 'in3', 7, L=9) for a in S2 for b in S2]
        pf = lambda u, v, e=.004: (u*f*.9, -.60+v*1.18, zc(-.60+v*1.18)+e)   # le plateau peint
        tr = lambda P_, m, e: G.add([pf(u, v, e) for u, v in P_], [np.arange(len(P_))[None]], m, L=9)
        tr([(-1, 0), (1, 0), (1, 1), (-1, 1)], 'btb', .003); tr([(-.8, .05), (.8, .05), (0, .55)], 'jtb', .005); tr([(-.5, .08), (.5, .08), (0, .42)], 'rtb', .006)
        for u, v, c in ((-.4, .72, 'rtb'), (.4, .72, 'jtb'), (0, .86, 'blt'), (0, .60, 'orl')): x, y, z = pf(u, v); lathe(x, y, z, [(.045, 0), (.045, .012), (.028, .014), (.028, .035), (.050, .038), (.048, .046), (0, .050)], c, F3(18, 11, 7), L=9)
        [tube([pf(s*.42, .16, .02), pf(s*.10, .09, .02)], [.016, .008], 'blt', 7, L=9) for s in S2]; [tube([pf(s*.95, .28, .02), pf(s*.52, .17, .02)], .008, 'blt', 6, L=9) for s in S2]; [boule(*pf(-.85+.12*i, .97-.05*abs(math.sin(i)), .02), .010, CL[i % 5], nu=6, nv=4) for i in range(15)]; boule(*pf(.93, .12, .016), .013, 'in3', nu=9, nv=6)
        bx(-f, f, .46, .70, 1.10, 1.78, 'rtb', .01, 9); bx(-f+.03, f-.03, .452, .462, 1.20, 1.72, 'btb', .002, 9); lettres('LUNAPARK', 0, .450, 1.58, .085, .004, 'jtb', SAN, .95); [bx(-.27+c*.29, -.03+c*.29, .449, .455, 1.24, 1.31, 'ntb', .002, 9) for c in range(2)]; [lettres(t, -.15+c*.29, .448, 1.25, .045, .001, 'orl', SAN) for c, t in enumerate(('48 250', '7 310'))]
        roue = [(.0+.13*math.cos(a), .449, 1.45+.10*math.sin(a)) for a in np.linspace(0, 2*pi, 17)]; tube(roue, .006, 'lampe', 5, L=9); [tube([(0, .449, 1.45), roue[i*2]], .003, 'lampe', 4, L=9) for i in range(8)]; [boule(*roue[i*2], .013, CL[i % 5], nu=7, nv=5) for i in range(8)]
def gueridon(x, y, k=0):   # la table de bistrot, son marbre cerclé de laiton, ce qu'on y a laissé
    lathe(x, y, 0, [(.24, 0), (.24, .012), (.10, .035), (.035, .06), (.032, .66), (.10, .69), (.10, .70)], 'fon', F3(22, 13, 8), L=9); lathe(x, y, .70, [(.30, 0), (.315, .004), (.315, .024), (.30, .028)], 'lai', F3(34, 20, 11), L=9); lathe(x, y, .728, [(.302, 0), (0, .001)], 'mbr', F3(34, 20, 11), L=9)
    if k % 3 == 0: soucoupe(x-.10, y+.10, .729, 1); soucoupe(x+.12, y-.08, .729, 1)
    elif k % 3 == 1: lathe(x-.08, y-.06, .729, [(.030, 0), (.030, .004), (.036, .13), (.034, .13), (0, .10)], 'jau', F3(14, 9, 6), L=9); lathe(x-.08, y-.06, .859, [(.034, -.03), (.035, 0), (0, .012)], 'blt', F3(14, 9, 6), L=9)
    else: verre_s(x+.05, y+.08, .729); verre_s(x-.10, y-.06, .729); bx(x-.05, x+.10, y-.20, y-.09, .729, .733, 'gaz', .001, 9)
    lathe(x+.02, y+.19, .729, [(.05, 0), (.062, .022), (.048, .02), (.04, .006), (0, .006)], ('jtb', 'rtb')[k % 2], F3(16, 10, 6), L=9)
def banquette(x0, x1, y, s=-1):   # la banquette de moleskine, capitonnée, son dossier et sa main courante de laiton
    bx(x0, x1, *sorted((y, y+s*.50)), .0, .34, 'ch2', .01, .8); n = max(1, round((x1-x0)/.6)); w = (x1-x0)/n
    for i in range(n): a = x0+i*w; bx(a+.004, a+w-.004, *sorted((y, y+s*.54)), .34, .47, 'bro', .035, 9); bx(a+.004, a+w-.004, *sorted((y, y+s*.11)), .50, .98, 'bro', .035, 9); LOIN or [boule(a+w*u, y+s*.115, z, .010, 'cui2', nu=6, nv=4) for u in (.25, .5, .75) for z in (.62, .74, .86)]
    bx(x0, x1, *sorted((y, y+s*.09)), .98, 1.04, 'ch4', .01, .9); tube([(x0, y+s*.05, 1.12), (x1, y+s*.05, 1.12)], .012, 'lai', 7, L=1); [tube([(x, y+s*.05, 1.03), (x, y+s*.05, 1.12)], .009, 'lai', 6, L=9) for x in np.linspace(x0+.1, x1-.1, 4)]
def salle_f():   # l'arrière-salle
    banquette(-3.95, 1.45, P-.02); [gueridon(x, P-.98, i) for i, x in enumerate((-3.3, -1.9, -.5, .9))]; [chaise(x+q, P-1.62, pi+q) for x, q in ((-3.3, .1), (-1.9, -.12), (-.5, .05), (.9, -.08))]
    [gueridon(3.25, y, 1+i) for i, y in enumerate((9.3, 11.0))]; [chaise(3.25, y+q*.62, (0 if q > 0 else pi)+.1*q) for y in (9.3, 11.0) for q in S2]
    # les glaces au-dessus de la banquette, leurs cadres ; les réclames peintes
    for a, b in ((-3.7, -2.0), (-1.8, -.1)): bx(a, b, P-.05, P-.02, 1.35, 2.45, 'lai', .012, 9); nappe([[(x, P-.053, z) for x in np.linspace(a+.05, b-.05, 7)] for z in np.linspace(1.40, 2.40, 5)], 'miroir', vers=(0, -1, 0), L=9)
    bx(.25, 1.35, P-.05, P-.02, 1.35, 2.55, 'ch4', .012, 9); bx(.30, 1.30, P-.058, P-.05, 1.40, 2.50, 'vtb', .001, 9); lettres('QUINQUINA', .80, P-.061, 2.30, .12, .003, 'jtb', SER, .9); lettres('DU FAUBOURG', .80, P-.061, 2.17, .07, .003, 'blt', SER, 1.)
    lathe_y0(.80, P-.06, 1.80, [(.26, 0), (.26, .004), (0, .005)], 'orl'); bx(.72, .88, P-.075, P-.06, 1.48, 1.86, 'cui2', .02, 9); bx(.765, .835, P-.075, P-.06, 1.86, 2.04, 'cui2', .015, 9); bx(.725, .875, P-.079, P-.074, 1.58, 1.74, 'blt', .002, 9)
    # la porte des toilettes, la cabine du téléphone
    encadr('x', P, -1, 1.7, 2.6, 0, 2.15); bx(1.7, 2.6, P, P+.04, 0, 2.15, 'ch2', .004, .8); [cadre_b(1.8, 2.5, z0, z1, P, -1) for z0, z1 in ((.12, .95), (1.1, 1.5))]; bx(1.85, 2.45, P-.012, P+.01, 1.58, 2.02, 'dent', .004, 9); lettres('TOILETTES', 2.15, P-.014, 1.76, .06, .002, 'ntb', SAN); boule(1.80, P-.05, 1.03, .026, 'lai', nu=10, nv=7)
    with G.at(3.45, P-.03, 0):
        [bx(*sorted((s*.48, s*.43)), -.82, 0, 0, 2.2, 'ch2', .008, 9) for s in S2]; bx(-.50, .50, -.84, 0, 2.18, 2.42, 'ch2', .010, 9); lettres('TÉLÉPHONE', 0, -.845, 2.25, .085, .005, 'lai', SAN, .9); bx(-.43, .43, -.02, 0, 0, 2.2, 'ch3', .002, 9); bx(-.17, .17, -.16, -.02, 1.15, 1.62, 'grs', .02, 9); bx(-.10, .10, -.166, -.16, 1.50, 1.56, 'ecv', .001, 9)
        [bx(-.03+c*.045-.016, -.03+c*.045+.016, -.170, -.16, 1.25+r*.05, 1.285+r*.05, 'in3', .002, 9) for c in range(3) for r in range(4)]; tube([(-.115, -.19, 1.26), (-.115, -.21, 1.40), (-.115, -.19, 1.54)], [.024, .014, .024], 'ntb', 8, L=9); lisr([(-.115, -.19, 1.25), (-.10, -.20, .98), (.02, -.16, .95), (.10, -.10, 1.15)], .006, 'in3', 5, 7); bx(-.40, .40, -.34, -.02, .92, .95, 'ch4', .006, 9); bx(.18, .38, -.28, -.08, .95, 1.01, 'jtb', .006, 9)
    # la télévision sur sa console
    with G.at(-3.6, 8.75, 0, rz=pi*.80):
        bx(-.34, .34, -.05, .45, 2.12, 2.15, 'ch4', .006, 9); bx(-.33, .33, -.02, .42, 2.15, 2.68, 'ntb', .025, 9); nappe([[(x, -.026-.012*(1-(x/.24)**2), z) for x in np.linspace(-.24, .24, 7)] for z in np.linspace(2.21, 2.62, 5)], 'ecb', vers=(0, -1, 0), L=9); [tube([(0, .1, 2.68), (s*.26, .1, 3.05)], .004, 'in3', 5, L=9) for s in S2]
    flip()
def divers():
    for x, y in ((-1.2, 2.2), (.6, 4.6), (-1.2, 6.9), (-1.6, 10.6), (1.7, 10.6)): suspension('b_taS', x, y, H_, .72, .17)
    # la pendule, l'ardoise du menu, la loi sur l'ivresse, le ventilateur au plafond
    with G.at(0, 8.1, 0): lathe_y0(-1.9, -.0, 3.22, [(.21, 0), (.21, .04), (.19, .05), (.18, .035), (0, .036)], 'lai'); lathe_y0(-1.9, -.037, 3.22, [(.178, 0), (0, .001)], 'blt'); [bx(-1.9+.15*math.sin(a)-.006, -1.9+.15*math.sin(a)+.006, -.043, -.038, 3.22+.15*math.cos(a)-.014, 3.22+.15*math.cos(a)+.014, 'ntb', .001, 9) for a in np.arange(12)*pi/6]; tube([(-1.9, -.045, 3.22), (-1.9-.07, -.045, 3.28)], .007, 'ntb', 5, L=9); tube([(-1.9, -.046, 3.22), (-1.9+.10, -.046, 3.31)], .005, 'ntb', 5, L=9)
    with G.at(W-.03, 9.0, 0, rz=-pi/2):
        bx(-.42, .42, -.03, 0, 1.45, 2.55, 'ch4', .01, 9); bx(-.37, .37, -.036, -.03, 1.50, 2.50, 'ecv', .001, 9); [lettres(t, 0, -.038, 2.36-i*.115, h, .001, c, 'LiberationSerif-Italic.ttf') for i, (t, h, c) in enumerate((('Plat du jour', .085, 'jtb'), ('Œuf mayonnaise   12 F', .055, 'blt'), ('Croque-monsieur   18 F', .055, 'blt'), ('Bavette frites   42 F', .055, 'blt'), ('Petit salé lentilles   45 F', .052, 'blt'), ('Crème caramel   14 F', .055, 'blt'), ('Café   5 F', .06, 'jtb')))] if not LOIN else None
    with G.at(-W+.03, 11.4, 0, rz=pi/2):
        for q, (c, t) in enumerate((('vtb', 'COURSES'), ('btb', 'BELOTE'))): x = -.45+q*.9; bx(x-.36, x+.36, -.03, 0, 1.45, 2.45, 'ch4', .01, 9); bx(x-.32, x+.32, -.036, -.03, 1.49, 2.41, c, .001, 9); lettres(t, x, -.038, 2.24, .095, .002, 'jtb', SAN, .9)
        boule(-.50, -.04, 1.86, .13, 'ma2', (1.35, .06, .7), 14, 8); lisr([(-.38, -.045, 1.92), (-.30, -.045, 2.04), (-.24, -.045, 2.05), (-.18, -.045, 1.99)], [.05, .04, .035, .02], 'ma2', 7, 5); [tube([(-.62+i*.075, -.045, 1.80), (-.66+i*.10, -.045, 1.62+.05*(i % 2))], .012, 'ma2', 5, L=9) for i in range(4)]; boule(-.47, -.05, 1.99, .045, 'rtb', (1, .3, 1.2), 9, 6); boule(-.44, -.05, 2.07, .030, 'jtb', (1, .4, 1), 8, 6)
        for i in range(4):
            a = -.36+i*.24; x, z = .45+.17*math.sin(a), 1.72+.10*math.cos(a)
            G.add([(x+u*math.cos(a)*.07+v*math.sin(a)*.11, -.040-i*.002, z-u*math.sin(a)*.07+v*math.cos(a)*.11) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [np.arange(4)[None]], 'blt', L=9); boule(x, -.043-i*.002, z, .024, 'rtb' if i % 2 else 'ntb', (1, .05, 1.2), 8, 5)
    # les étiquettes du comptoir, le tableau des consommations
    with G.at(W-.03, 7.72, 0, rz=-pi/2): bx(-.20, .20, -.02, 0, 1.4, 2.1, 'blt', .004, 9); [lettres(t, 0, -.022, 1.99-i*.09, .032, .001, 'ntb' if i else 'rtb', SAN) for i, t in enumerate(('CONSOMMATIONS', 'Café  5,00', 'Crème  9,50', 'Demi  11,00', 'Ballon  8,00', 'Pastis  12,00', 'Diabolo  10,00'))] if not LOIN else None
    radiateur(-3.97, 8.95-.0, pi/2, 0) if 0 else None; corbeille(-.95, 8.6) if 0 else None
def dehors():   # la rue derrière la vitrine : le trottoir, la chaussée, la façade d'en face, le ciel
    nappe([[(x, y, -.02) for x in (-12, 12)] for y in (-3.2, 0)], 'tro', vers=(0, 0, 1), L=9); nappe([[(x, y, -.14) for x in (-12, 12)] for y in (-9.4, -3.2)], 'bit', vers=(0, 0, 1), L=9); nappe([[(x, y, -.02) for x in (-12, 12)] for y in (-12, -9.4)], 'tro', vers=(0, 0, 1), L=9); [bx(-12, 12, y-.08, y+.08, -.14, -.01, 'fac2', .01, 9) for y in (-3.28, -9.4)]
    with G.at(0, -12, 0, rz=pi):
        nappe([[(x, 0, z) for x in np.linspace(-12, 12, 13)] for z in np.linspace(-.02, 9, 7)], 'fac', vers=(0, -1, 0), L=9); [bx(-12, 12, -.10, 0, z, z+.18, 'fac2', .02, 9) for z in (3.6, 6.9)]
        for i, x in enumerate(np.arange(-10.5, 11, 3.)):
            c = ('vtb', 'btb', 'cui2', 'ntb')[i % 4]; bx(x-1.25, x+1.25, -.12, 0, 0, 3.1, c, .02, 9); bx(x-1.1, x+1.1, -.13, -.11, .6, 2.35, 'vfe', .004, 9); lettres(('BOULANGERIE', 'PRESSING', 'COIFFEUR', 'PHARMACIE', 'FLEURS', 'LIBRAIRIE', 'CRÉMERIE', 'CHAUSSURES')[i], x, -.125, 2.62, .24, .02, 'jtb', SER, .85)
            for z in (4.0, 7.3): bx(x-.55, x+.55, -.02, .01, z, z+2.1, 'vfe', .002, 9); [bx(*sorted((x+s*.58, x+s*1.12)), -.06, 0, z, z+2.1, 'grs', .006, 9) for s in S2]; bx(x-.75, x+.75, -.30, 0, z-.10, z, 'fac2', .01, 9); LOIN or [tube([(x-.7+k*.1, -.28, z), (x-.7+k*.1, -.28, z+.8)], .010, 'ntb', 4, L=9) for k in range(15)]; tube([(x-.72, -.28, z+.8), (x+.72, -.28, z+.8)], .018, 'ntb', 5, L=9)
def tabac(): G.objet(N('b_taS')); murs_t(); coin_tabac(); bar(); presse(); salle_f(); divers(); G.objet(N('v_taR')); dehors()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; tabac()
SANS_FOND = True
tout(False); [G.objs.__setitem__(n, G.objs.pop(n)) for n in list(G.objs)]
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('tabac', sols={n: None for n in G.objs}, vu=('v_taR',), r_l=.05, clair=.14)

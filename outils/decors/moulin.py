# (10.597) Le Moulin Rouge, 82 boulevard de Clichy, place Blanche, tel qu'en 1990 : le toit-terrasse et sa casquette cannelée, le grand moulin rouge et ses ailes, la marquise ronde, la tourelle « BAL DU », le porche peint, l'immeuble blanc, la billetterie ; tout est sculpté d'après des photos, les affiches sont redessinées dans le jeu
#   python moulin.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade (-15,4 à l'ouest, 18,7 à l'est), -y devant (le boulevard), z en haut. L'axe des ailes : (-4.2, 1.9, 15.7)
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime.py').read().split("# ---- la façade")[0])
for n, c, k in (('mrg', '#a3161c', dict(refl=.18, rough=.5)), ('mr2', '#7c1016', dict(refl=.15, rough=.5)), ('mr3', '#c4242a', dict(refl=.2, rough=.45)), ('mr4', '#4e0a0f', {}), ('mbl', '#f3eee2', {}), ('mb2', '#f1ede3', {}), ('mb3', '#cfc8b8', {}), ('mb4', '#b4ad9c', {}), ('mcr', '#eee4c8', {}), ('mc2', '#b9ab86', {}), ('mc3', '#8a7d5e', {}), ('mno', '#141214', dict(refl=.25, rough=.4)), ('mn2', '#2a2728', {}), ('mgr', '#6f7276', {}), ('mg2', '#8f9296', {}), ('mg3', '#4b4e53', {}), ('mzi', '#5a6068', dict(refl=.3, rough=.45)), ('mz2', '#3b3f46', dict(refl=.25, rough=.5)), ('mvi', '#26323a', dict(refl=.6, rough=.15)), ('mv2', '#3c4a52', dict(refl=.5, rough=.2)), ('mor', '#d9a53a', dict(refl=.6, rough=.3)), ('mo2', '#a87826', dict(refl=.5, rough=.35)), ('mta', '#8f1420', {}), ('mt2', '#b01c28', {}), ('mfe', '#23262a', dict(refl=.3, rough=.5)), ('mri', '#d3c8ae', {}),
    ('nro_', '#ff3a26', {}), ('nr_2', '#ff5a3a', {}), ('nbl_', '#d8ecff', {}), ('nb_2', '#8fc4ff', {}), ('nja_', '#ffd05a', {}), ('nj_2', '#ffb42e', {}), ('nve_', '#d6f23a', {}), ('nta', '#38e0d0', {}), ('nrs', '#ff62a8', {}), ('lam', '#fff0cc', {}),
    ('po1', '#c98a4a', {}), ('po2', '#a8602e', {}), ('po3', '#6f7a3c', {}), ('po4', '#46603a', {}), ('po5', '#d9b77a', {}), ('po6', '#7a3524', {}), ('po7', '#3a5a66', {}), ('po8', '#e8cfa0', {}), ('po9', '#54341f', {})): mat(n, c, tex=k.pop('tex', None), **k)
SAN = 'LiberationSans-Bold.ttf'; SER = 'LiberationSerif-Bold.ttf'; ITA = 'LiberationSerif-BoldItalic.ttf'; AFR = np.arange
MX, MY, MZ = -4.2, 6.7, 15.7; TX, TR = 11.2, 4.06; TOIT = 7.30
def trace(t, h, f=SER, ec=1., res=3):   # le contour des lettres, en boucles de points (x, z), le pied à 0, centré
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FT+f); c.align_x = 'CENTER'; c.space_character = ec; c.fill_mode = 'NONE'; c.dimensions = '2D'; c.resolution_u = res; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:2] for v in me.vertices]); E = [tuple(e.vertices) for e in me.edges]; o.to_mesh_clear(); bpy.data.objects.remove(o); k = h/(V[:, 1].max()-V[:, 1].min()); V = np.c_[V[:, 0]*k, (V[:, 1]-V[:, 1].min())*k]
    su = {}; [(su.setdefault(a, []).append(b), su.setdefault(b, []).append(a)) for a, b in E]; vu = set(); R = []
    for i in su:
        if i in vu: continue
        l = [i]; vu.add(i)
        while True:
            q = [j for j in su[l[-1]] if j not in vu]
            if not q: break
            l.append(q[0]); vu.add(q[0])
        R.append(V[l+[i]])
    return R
def neon_l(t, x, y, z, h, r, m, f=SER, ec=1., sx=1.):   # des lettres au tube de néon
    for P in trace(t, h, f, ec, F3(3, 2, 1)): tube([(x+a*sx, y, z+b) for a, b in P], r, m, F3(5, 4, 3), L=9)
def large(P): return max(p[:, 0].max() for p in P)-min(p[:, 0].min() for p in P)
def lettre(c, l, h, z, y, e, m, x=0):   # une lettre serrée à la largeur l
    k = l/large(trace(c, h, SER, res=1)); add = G.add; G.add = lambda V, F, q, uv=None, **kw: add(np.asarray([(v[0]*k+x, v[1], v[2]) for v in V]), F, q, uv, **kw)
    try: lettres(c, 0, y, z, h, e, m, SER)
    finally: G.add = add
CUR = {'F': (1.75, [[(.1, 1.9), (.5, 2.25), (1.6, 2.2), (2.5, 2.42)], [(1.3, 2.2), (1.0, 1.2), (.7, .2), (.2, -.12), (-.15, .25)], [(.5, 1.15), (1.1, 1.25), (1.7, 1.2)]]), 'o': (1.05, [[(0, .3), (.25, .85), (.6, 1.), (.3, .85), (.15, .4), (.4, 0), (.8, .25), (.85, .75), (.6, 1.), (.85, .85), (1.1, .9)]]), 'r': (1.0, [[(0, .85), (.3, 1.18), (.5, .95), (.78, .95), (.66, .4), (.8, 0), (1.05, .3)]]), 'm': (1.6, [[(0, .3), (.2, 1.), (.2, .02), (.5, .95), (.7, .9), (.65, .02), (.95, .95), (1.18, .9), (1.1, .12), (1.35, .02), (1.62, .35)]]), 'i': (.68, [[(0, .3), (.25, 1.), (.2, .15), (.4, 0), (.7, .35)], [(.30, 1.42), (.36, 1.52)]]), 'd': (1.2, [[(.7, .92), (.35, .98), (.1, .5), (.3, 0), (.65, .25), (.95, 2.15), (.8, .2), (1., 0), (1.22, .35)]]), 'a': (1.12, [[(.75, .9), (.4, 1.), (.1, .55), (.3, 0), (.65, .25), (.8, 1.), (.75, .2), (.92, 0), (1.14, .35)]]), 'b': (1.0, [[(0, .3), (.35, 1.2), (.5, 2.1), (.3, 2.2), (.2, 1.3), (.2, .2), (.5, 0), (.8, .4), (.62, .98), (1.02, .9)]]), 'l': (.72, [[(0, .3), (.35, 1.2), (.5, 2.1), (.3, 2.2), (.2, 1.3), (.25, .1), (.45, 0), (.74, .35)]]), 'e': (.9, [[(0, .3), (.45, .55), (.6, .85), (.4, 1.), (.2, .6), (.3, .1), (.6, 0), (.95, .4)]])}
def plume(t, cx, y, z, larg, r, m, k=5):   # une écriture à la main, d'un seul tube
    L_ = sum(CUR[c][0] for c in t); s = larg/(L_+.6); x = cx-larg/2+.1*s
    for c in t:
        a, T = CUR[c]
        for P in T: lisr([(x+(u+.22*v)*s, y, z+v*s) for u, v in P], r, m, F3(6, 5, 3), F3(k, 3, 2))
        x += a*s
def arc_(z0, z1, r, m, a=1.02, cx=TX, cy=None, n=(33, 19, 9), dedans=False):   # une bande courbe : la marquise bombée ; a : le demi-angle
    cy = TR-2.0 if cy is None else cy; nappe([[(cx+r*math.sin(t), cy-r*math.cos(t), z) for t in np.linspace(-a, a, F3(*n))] for z in (z0, z1)], m, vers=(0, 1 if dedans else -1, 0), L=9)
def secteur(z, r0, r1, m, haut=1, a=1.02, cx=TX, cy=None): cy = TR-2.0 if cy is None else cy; nappe([[(cx+r*math.sin(t), cy-r*math.cos(t), z) for t in np.linspace(-a, a, F3(33, 19, 9))] for r in (r0, r1)], m, vers=(0, 0, haut), L=9)
def anneau_(z, r, e, m, a=1.02, cx=TX, cy=None, seg=(33, 19, 9)): cy = TR-2.0 if cy is None else cy; tube([(cx+r*math.sin(t), cy-r*math.cos(t), z) for t in np.linspace(-a, a, F3(*seg))], e, m, F3(6, 5, 3), L=9)
# ---- le long bâtiment bas : les portes, les affiches, la casquette cannelée, la terrasse
A0, B0 = -15.4, 7.2
def bas():
    for x in np.linspace(A0+.25, B0-.25, 8): bt(x-.22, x+.22, -.10, .5, 0, 2.86, 'mr2', .02); LOIN or bt(x-.26, x+.26, -.14, .1, 0, .25, 'mno', .01)
    X = np.linspace(A0+.25, B0-.25, 8)
    for i, (a, b) in enumerate(zip(X, X[1:])):   # les portes vitrées, en retrait
        a += .22; b -= .22; bt(a, b, .30, .36, 0, .22, 'mno', .01); quad_(a, b, .34, .2, 2.72, 'mvi'); n = 3
        for j in range(n+1): x = a+(b-a)*j/n; bt(max(a, x-.045), min(b, x+.045), .24, .34, .02, 2.72, 'mno', .006)
        bt(a, b, .24, .34, 2.1, 2.18, 'mno', .006); bt(a, b, .24, .34, 2.64, 2.74, 'mno', .006); LOIN or [bt(a+(b-a)*(j+.5)/n-.14, a+(b-a)*(j+.5)/n+.14, .20, .23, 1.0, 1.04, 'mor', .004) for j in range(n)]
    bt(A0, B0, -.16, .5, 2.74, 3.02, 'mr2', .02); nappe([[(x, y, z) for x in (A0+.1, B0-.1)] for y, z in ((-.05, 3.02), (-1.05, 2.62), (-1.05, 2.44))], 'mrg', double=True, L=9)   # le petit store rouge
    LOIN or [nappe([[(x+d, -1.055, 2.62-.18*k-(.05 if k else 0)*(1-abs(d)/.13)) for d in (-.13, 0, .13)] for k in (0, 1)], 'mr2', vers=(0, -1, 0), L=9) for x in AFR(A0+.25, B0-.1, .27)]
    bt(A0, B0, -.06, .5, 2.98, 5.86, 'mr2', .01); [bt(A0+.1, B0-.1, -.14, 0, z, z+.10, 'mrg', .01) for z in (3.04, 5.62)]; [bt(x-.07, x+.07, -.14, 0, 3.04, 5.72, 'mrg', .01) for x in (A0+.17, -8.05, B0-.17)]   # les cadres des deux grandes affiches (elles sont peintes dans le jeu)
    # la casquette : cannelée dessous, qui se retrousse vers la rue
    n = F3(9, 6, 4); PR = [(.0-2.35*t, 5.84+1.02*t**1.7) for t in np.linspace(0, 1, n)]; X = np.linspace(A0, B0, F3(227, 114, 40))
    nappe([[(x, y, z+(.045 if i % 2 else 0)) for i, x in enumerate(X)] for y, z in PR], 'mcr', vers=(0, -.4, -1), L=9); bt(A0-.02, B0+.02, -2.44, -2.30, 6.82, 7.26, 'mb2', .015); bt(A0-.04, B0+.02, -2.48, -2.28, 7.24, 7.34, 'mb3', .01)
    [nappe([[(x, y, z) for y, z in PR], [(x, y, 7.2) for y, z in PR]], 'mb2', double=True, L=9) for x in (A0, B0)]
    nappe([[(x, y, TOIT) for x in (A0, B0)] for y in (-2.4, 13)], 'mgr', vers=(0, 0, 1), L=9)
    # la terrasse : la rambarde, les bacs verts, la guinguette
    for z in (7.62, 7.95, 8.30): tube([(A0+.1, -2.1, z), (B0-.1, -2.1, z)], .018 if z < 8.2 else .028, 'mb2', F3(6, 4, 3), L=9)
    [bt(x-.02, x+.02, -2.12, -2.08, 7.3, 8.30, 'mb2') for x in np.linspace(A0+.1, B0-.1, F3(17, 12, 7))]
    R = np.random.default_rng(3)
    for x in AFR(A0+1, B0-.6, 1.3):   # la haie de la terrasse
        bt(x-.55, x+.55, -1.55, -1.1, 7.3, 7.66, 'mz2', .01)
        for _ in range(F3(30, 14, 6)): u = R.random(3); c = (x-.5+u[0], -1.55+.5*u[1], 7.7+.55*u[2]); r = F3(.12, .17, .24); a = R.random()*6; G.add([(c[0]+r*math.cos(a), c[1], c[2]+r*math.sin(a)*.6), (c[0]-r*math.sin(a), c[1]-.05, c[2]+r*math.cos(a)), (c[0]-r*math.cos(a), c[1], c[2]-r*math.sin(a)*.6), (c[0]+r*math.sin(a), c[1]+.05, c[2]-r*math.cos(a))], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], ('po4', 'po3', 'fl3')[_ % 3], L=9)
    # les lettres sur le bord du toit : leur châssis, le corps blanc
    for z in (7.56, 8.72): bt(-14.2, -1.4, -2.40, -2.36, z, z+.04, 'mg3')
    [bt(x-.02, x+.02, -2.38, -2.34, 7.3, 8.8, 'mg3') for x in AFR(-14.2, -1.3, 1.28)]; LOIN or [tube([(x, -2.36, 8.7), (x, -1.4, 7.3)], .014, 'mg3', 4, L=9) for x in AFR(-14.2, -1.3, 2.56)]
    lettres('MOULIN', -11.0, -2.44, 7.62, 1.06, .10, 'mb2', SAN, 1.05); lettres('ROUGE', -4.4, -2.44, 7.62, 1.06, .10, 'mb2', SAN, 1.05)
    # derrière : le grand corps de la salle
    bt(A0, B0, 13, 27, 0, 9.0, 'mbl', .02); bt(A0-.1, B0+.1, 12.8, 13.3, 8.9, 9.2, 'mb3', .01); nappe([[(x, y, z) for x in (A0, B0)] for y, z in ((13, 9.2), (17, 10.6), (27, 10.6))], 'mzi', vers=(0, 0, 1), L=9)
# ---- le moulin
def moulin():
    k = F3(48, 30, 16)
    with G.at(MX, MY, 0):
        lathe(0, 0, TOIT, [(3.62, 0), (3.62, .30), (3.50, .36), (3.46, .60), (3.30, 2.6), (3.27, 2.70), (3.40, 2.76), (3.42, 2.92), (3.26, 3.0), (3.20, 3.1), (3.12, 4.9), (3.10, 5.4), (3.24, 5.5), (3.30, 5.72), (3.12, 5.82), (3.05, 5.9), (2.98, 7.1), (3.10, 7.2)], 'mrg', k, L=9)
        lathe(0, 0, 14.42, [(3.0, .04), (4.28, -.04), (4.34, .06), (4.30, .14), (3.75, .62), (3.1, 1.35), (2.3, 2.15), (1.4, 2.85), (.5, 3.28), (.12, 3.4), (.10, 3.7), (0, 3.75)], 'mz2', k, L=9)
        LOIN or [tube([(r*math.cos(t), r*math.sin(t), 14.42+z+.02) for r, z in ((4.3, .14), (3.75, .62), (3.1, 1.35), (2.3, 2.15), (1.4, 2.85), (.5, 3.28))], .025, 'mno', 4, L=9) for t in np.linspace(0, 2*pi, 25)[:-1]]
        LOIN or [tube([(4.30*math.cos(t), 4.30*math.sin(t), 14.44) for t in np.linspace(0, 2*pi, k+1)], .05, 'mr3', 5, L=9)]
        for i in range(14):   # les fenêtres en ogive, leurs croisillons
            with G.at(0, 0, 0, rz=2*pi*(i+.5)/14):
                r = 3.17; w = .47; zb, zh = 10.5, 11.55; A = [(w, zb)]+[(w*math.cos(t), zh+w*1.25*math.sin(t)) for t in np.linspace(0, pi, F3(11, 7, 5))]+[(-w, zb)]
                tube([(x, -r-.03, z) for x, z in A]+[(w, -r-.03, zb)], .055, 'mr3', F3(6, 4, 3), L=9)
                bt(-.60, .60, -r-.16, -r+.1, zb-.16, zb-.04, 'mr3', .01); LOIN or [bt(s*.76-.05, s*.76+.05, -r-.07, -r+.2, 10.2, 12.7, 'mr2', .01) for s in (1,)]
                if not LOIN:
                    for q in (-.5, 0, .5, 1.): [lisr([(-w, -r-.045, zb+.5+q-s*.5), (0, -r-.045, zb+.5+q), (w, -r-.045, zb+.5+q+s*.5)], .013, 'mr2', 4, 1) for s in S2 if zb-.05 < zb+.5+q-.5 and zb+q+1. < 12.15]
        for i in range(F3(28, 14, 7)): t = 2*pi*i/F3(28, 14, 7); bt(3.02*math.cos(t)-.09, 3.02*math.cos(t)+.09, 3.02*math.sin(t)-.09, 3.02*math.sin(t)+.09, 14.05, 14.42, 'mr2', .01)   # les corbeaux sous le toit
        lathe_y0(0, -4.2, MZ, [(.55, 0), (.55, .25), (.34, .32), (.34, 2.4), (.6, 2.5)], 'mr2'); boule(0, -2.2, MZ, 1.15, 'mz2', (1.1, 1, 1.1), nu=16, nv=10)   # la lucarne qui porte l'arbre des ailes
        LOIN or [tube([(s*2.2, -3.2, 14.5), (0, -4.0, MZ)], .05, 'mr2', 5, L=9) for s in S2]
def aile(plein):   # les quatre ailes ; plein : le bois et le fer, sinon les tubes de néon et les ampoules
    for q in range(4):
        with G.at(0, 0, 0, ry=q*pi/2):
            r0, r1, w = 1.55, 7.75, .62; n = 7; Z = np.linspace(r0, r1, n+1); y = 0 if plein else -.09; m = 'mrg' if plein else 'nro_'; e = (.055, .038) if plein else (.034, .026)
            if plein: tube([(0, .04, .3), (0, .04, r1-.05)], .075, 'mr2', F3(7, 5, 4), L=9)
            for s in S2: tube([(s*w*.82, y, r0), (s*w, y, r1)], e[0], m, F3(6, 5, 3), L=9)
            for i, z in enumerate(Z): f = .82+.18*i/n; tube([(-w*f, y, z), (w*f, y, z)], e[1], m if plein else 'nja_', F3(5, 4, 3), L=9)
            for i in range(n): f, g = .82+.18*i/n, .82+.18*(i+1)/n; [tube([(-s*w*f, y, Z[i]), (s*w*g, y, Z[i+1])], e[1], m if plein else ('nja_' if s > 0 else 'nj_2'), F3(5, 4, 3), L=9) for s in S2]
            if not plein and not LOIN: [boule(s*w*(.82+.18*i/14), -.10, r0+(r1-r0)*i/14, .062, 'lam', nu=6, nv=4) for s in S2 for i in range(15)]
            if plein: tube([(0, .02, 0), (-w*.82, .02, r0)], .04, 'mr2', 4, L=9); tube([(0, .02, 0), (w*.82, .02, r0)], .04, 'mr2', 4, L=9)
    if plein: lathe_y0(0, 0, 0, [(.62, 0), (.62, .12), (.44, .20), (.44, .30), (.20, .40), (0, .42)], 'mr3'); lathe_y0(0, .5, 0, [(.40, 0), (.40, .5)], 'mr2')
    else: [tube([(r*math.cos(t), -.16-.03*i, r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(29, 17, 9))], .030, ('nro_', 'nja_', 'nro_')[i], F3(6, 5, 3), L=9) for i, r in enumerate((.60, .44, .24))]
# ---- la marquise ronde, la tourelle, le porche
def marquise():
    cy = TR-2.0
    arc_(4.98, 7.22, TR, 'mrg'); n = F3(56, 28, 0); [(lambda t: tube([(TX+(TR+.02)*math.sin(t), cy-(TR+.02)*math.cos(t), 5.1), (TX+(TR+.02)*math.sin(t), cy-(TR+.02)*math.cos(t), 7.1)], .040, 'mr2', 4, L=9))(t) for t in np.linspace(-1, 1, n)] if n else 0
    for z, r, e, m in ((4.98, TR+.10, .10, 'mr3'), (7.22, TR+.12, .13, 'mr3'), (7.40, TR+.02, .07, 'mr2'), (5.14, TR+.06, .04, 'mor')): anneau_(z, r, e, m)
    secteur(7.26, 0, TR+.1, 'mgr'); secteur(4.90, 0, TR+.08, 'mno', -1); arc_(4.62, 4.98, TR-.16, 'mno'); secteur(4.62, 0, TR-.16, 'mn2', -1)
    [(bt(x-.02 if x < TX else x-.6, x+.6 if x < TX else x+.02, -.3, .3, 0, 7.2, 'mr2', .02)) for x in (7.24, 15.16)]
    # les lettres, debout sur l'arrondi
    t = 'MOULIN ROUGE'; w = [1.18, 1.0, .98, .82, .52, 1.0, .46, .98, 1.0, .98, 1.0, .84]; s = 1.86/sum(w); a = -.93
    for c, l in zip(t, w):
        a += l*s/2
        if c != ' ':
            with G.at(TX+(TR+.10)*math.sin(a), cy-(TR+.10)*math.cos(a), 0, rz=a): lettre(c, l*s*TR*.80, 1.58, 5.38, -.04, .16, 'mr3')
        a += l*s/2
    # les pilastres rouges cannelés, de part et d'autre du porche
    for s_ in S2:
        x = TX+s_*3.30; bt(x-.42, x+.42, -1.02, .3, 0, 4.66, 'mr2', .02); bt(x-.48, x+.48, -1.08, .1, 0, .34, 'mno', .02); [tube([(x+d, -1.05, .40), (x+d, -1.05, 4.60)], .055, 'mr3', F3(6, 5, 3), L=9) for d in (-.30, -.10, .10, .30)]
    # la tourelle rouge et blanche
    with G.at(TX, cy-1.95, 0):
        lathe(0, 0, 7.26, [(1.10, 0), (1.14, .12), (1.02, .2), (1.0, .62), (1.16, .72), (1.16, .82), (.70, .86)], 'mr3', F3(28, 18, 10), L=9); lathe(0, 0, 8.08, [(.70, 0), (.70, 2.62)], 'mb2', F3(20, 14, 8), L=9)
        for i in range(8):
            with G.at(0, 0, 0, rz=2*pi*(i+.5)/8): lathe(0, -.98, 8.08, [(.09, 0), (.09, .10), (.055, .16), (.055, 2.4), (.10, 2.5), (.10, 2.6)], 'mr3', F3(8, 6, 4), L=9); LOIN or quad_(-.24, .24, -.66, 8.35, 10.4, 'mrg')
        lathe(0, 0, 10.66, [(1.14, 0), (1.24, .06), (1.24, .20), (1.10, .26)], 'mr3', F3(28, 18, 10), L=9); m = 16
        for i in range(m):   # le toit rayé, son lambrequin
            t0, t1 = 2*pi*i/m, 2*pi*(i+1)/m; c = 'mr3' if i % 2 else 'mb2'; nappe([[(r*math.sin(t), -r*math.cos(t), z) for t in (t0, (t0+t1)/2, t1)] for r, z in ((1.32, 10.86), (1.02, 11.35), (.55, 11.78), (.10, 12.05))], c, vers='dehors', L=9); nappe([[(1.33*math.sin(t), -1.33*math.cos(t), z) for t, z in zip((t0, (t0+t1)/2, t1), zz)] for zz in ((10.88,)*3, (10.66, 10.52, 10.66))], c, vers='dehors', L=9)
        lathe(0, 0, 12.0, [(.12, 0), (.06, .1), (.05, .5), (.12, .56), (.12, .68), (0, .80)], 'mor', 10, L=9)
        for c, x, z, h, f in (('B', -.62, 8.75, 1.50, .92), ('A', .02, 8.75, 1.50, .92), ('L', .66, 8.75, 1.50, .92)): lettre(c, .56, h, z, -1.13, .12, 'mr3', x)
        for c, x in (('D', -.17), ('U', .17)): lettres(c, x, -1.13, 8.24, .40, .08, 'mr3', SER)
def neons_rouges():
    cy = TR-2.0; t = 'MOULIN ROUGE'; w = [1.18, 1.0, .98, .82, .52, 1.0, .46, .98, 1.0, .98, 1.0, .84]; s = 1.86/sum(w); a = -.93
    for c, l in zip(t, w):
        a += l*s/2
        if c != ' ':
            with G.at(TX+(TR+.10)*math.sin(a), cy-(TR+.10)*math.cos(a), 0, rz=a): neon_l(c, 0, -.235, 5.38, 1.58, .026, 'nro_', sx=l*s*TR*.80/large(trace(c, 1.58, SER, res=1)))
        a += l*s/2
    with G.at(TX, cy-1.95, 0): [neon_l(c, x, -1.28, z, h, .024, 'nro_', sx=.56/large(trace(c, h, SER, res=1)) if h > 1 else 1) for c, x, z, h in (('B', -.62, 8.75, 1.50), ('A', .02, 8.75, 1.50), ('L', .66, 8.75, 1.50), ('D', -.17, 8.24, .40), ('U', .17, 8.24, .40))]
    for s_ in S2: x = TX+s_*3.30; [tube([(x+d, -1.12, .45), (x+d, -1.12, 4.55)], .030, 'nro_', F3(6, 5, 3), L=9) for d in (-.20, 0, .20)]
    neon_l('BILLETTERIE', 16.95, -.30, 3.05, .24, .012, 'nr_2', SAN); quad_(-15.2, 7.0, -.2, 2.5, 2.52, 'nro_')
def neons_bleus():
    [anneau_(z, TR-.05, .035, m) for z, m in ((4.70, 'nbl_'), (4.78, 'nb_2'), (4.86, 'nbl_'))]
    lettres('MOULIN', -11.0, -2.55, 7.62, 1.06, .012, 'nbl_', SAN, 1.05); lettres('ROUGE', -4.4, -2.55, 7.62, 1.06, .012, 'nbl_', SAN, 1.05)
    bt(A0+.2, B0-.2, -.30, -.22, 5.74, 5.80, 'nbl_')
def lumieres():   # les fenêtres du moulin, les néons du porche, les spots
    with G.at(MX, MY, 0):
        for i in range(14):
            with G.at(0, 0, 0, rz=2*pi*(i+.5)/14): w = .46; plat_([(w, 10.5)]+[(w*math.cos(t), 11.55+w*1.25*math.sin(t)) for t in np.linspace(0, pi, F3(11, 7, 5))]+[(-w, 10.5)], -3.185, 'nja_')
    plume('Formidable', TX, -.55, 3.30, 4.7, .030, 'nve_'); neon_l('LE PLUS CELEBRE FRENCH CANCAN DU MONDE', TX, 6.72, 3.12, .125, .009, 'nta', SAN); neon_l('LES ATTRACTIONS INTERNATIONALES', TX, 6.72, 3.42, .125, .009, 'nrs', SAN); neon_l('LES DORISS GIRLS', TX, 6.72, 2.78, .20, .011, 'nta', SAN)
    [lathe(TX+x, y, 4.50, [(0, 0), (.10, .01), (.12, .06)], 'lam', F3(10, 7, 4), L=9) for x in (-1.8, 0, 1.8) for y in (.6, 2.2, 3.8, 5.4)]
    [bt(x-.13, x+.13, -2.0, -1.88, 6.35, 6.45, 'lam') for x in AFR(-14.6, 7, 1.8)]
def porche():   # sous la marquise : le sol clair, le tapis rouge, le plafond gris, les murs peints, les portes noires
    a, b, D = TX-2.88, TX+2.88, 6.9; nappe([[(x, y, .012) for x in (a-.1, b+.1)] for y in (-1.2, D)], 'mri', vers=(0, 0, 1), L=9); nappe([[(x, y, .022) for x in (TX-1.35, TX+1.35)] for y in (-1.9, D)], 'mt2', vers=(0, 0, 1), L=9)
    nappe([[(x, y, 4.60) for x in (a, b)] for y in (-1, D)], 'mg3', vers=(0, 0, -1), L=9); [nappe([[(x, y, z) for y in (-.3, D)] for z in (0, 4.6)], 'po5', vers=(s, 0, 0), L=9) for x, s in ((a, 1), (b, -1))]; nappe([[(x, D, z) for x in (a, b)] for z in (0, 4.6)], 'mno', vers=(0, -1, 0), L=9)
    R = np.random.default_rng(12); C = ('po1', 'po2', 'po3', 'po4', 'po6', 'po7', 'po8', 'po9')
    for s in S2:   # les grandes peintures : un bal de guinguette, des silhouettes, des feuillages (inventées)
        x = a+.012 if s < 0 else b-.012; pl = lambda P, m, e=0: G.add([(x-s*e, y, z) for y, z in P], [np.arange(len(P))[None], np.arange(len(P))[::-1][None]], m, L=9)
        pl([(-.3, 1.2), (D, 1.2), (D, 1.32), (-.3, 1.32)], 'mo2', .02); pl([(-.3, 0), (D, 0), (D, 1.2), (-.3, 1.2)], 'mr4', .004)
        for i in range(F3(26, 14, 7)): y, z, r = .1+6.6*R.random(), 1.8+2.6*R.random(), .22+.5*R.random(); pl([(y+r*math.cos(t)*(1+.18*math.sin(5*t+i)), min(4.55, max(1.34, z+r*math.sin(t)*(1+.18*math.cos(4*t))))) for t in np.linspace(0, 2*pi, F3(15, 11, 7))[:-1]], C[int(R.integers(2, 8))], .003+.0004*i)
        if not LOIN:
            for i in range(7):   # les danseuses : la jupe en corolle, le buste, le chignon, la jambe levée
                y = .55+i*.92; h = 1.30+.12*(i % 3); z = 1.42; c = C[(i*3+(s > 0)) % 8]; e = .016+.0015*i
                pl([(y-.34, z+.35*h), (y-.10, z+.95*h), (y+.10, z+.95*h), (y+.36, z+.35*h), (y+.18, z+.27*h), (y, z+.34*h), (y-.18, z+.27*h)], c, e); pl([(y-.08, z+.93*h), (y-.13, z+1.32*h), (y+.13, z+1.32*h), (y+.08, z+.93*h)], ('po6', 'po8')[i % 2], e+.001); pl([(y+.10*math.cos(t), z+1.50*h+.13*math.sin(t)) for t in np.linspace(0, 2*pi, 11)[:-1]], 'po8', e+.002); pl([(y+.02+.10*math.cos(t), z+1.60*h+.09*math.sin(t)) for t in np.linspace(0, 2*pi, 9)[:-1]], 'po9', e+.003)
                pl([(y+.05, z+.36*h), (y+.52, z+.72*h), (y+.60, z+.68*h), (y+.14, z+.27*h)], 'po8', e-.001); pl([(y-.12, z+.32*h), (y-.10, z), (y-.02, z), (y, z+.32*h)], 'po8', e-.001)
        [bt(x-(.0 if s < 0 else .16), x+(.16 if s < 0 else 0), y-.14, y+.14, 0, 4.6, 'mo2', .02) for y in (1.7, 3.9, 6.1)]
    for i in range(4):   # les portes noires et dorées
        x0 = TX-2.4+i*1.2; bt(x0+.04, x0+1.16, D-.10, D-.02, .02, 2.45, 'mn2', .01); bt(x0+.16, x0+1.04, D-.13, D-.09, .35, 2.25, 'mta', .01); LOIN or (bt(x0+.24, x0+.96, D-.15, D-.12, .5, 2.1, 'mv2', .01), bt(x0+(1.0 if i % 2 == 0 else .10), x0+(1.06 if i % 2 == 0 else .16), D-.22, D-.16, .9, 1.5, 'mor', .01))
    bt(TX-2.6, TX+2.6, D-.14, D, 2.5, 2.62, 'mor', .01)
    for x in (TX-1.5, TX+1.5):   # les potelets de laiton, le cordon
        P = [(x, y) for y in (-.6, 1.1, 2.8)]; [lathe(X_, y, 0, [(.16, 0), (.15, .03), (.03, .06), (.025, .92), (.05, .95), (.05, 1.0), (0, 1.04)], 'mor', F3(12, 8, 5), L=9) for X_, y in P]; LOIN or [tube([(x, y0+(y1-y0)*t, .90-.55*t*(1-t)) for t in np.linspace(0, 1, 9)], .022, 'mt2', 5, L=9) for (_, y0), (_, y1) in zip(P, P[1:])]
# ---- l'immeuble blanc au-dessus, la billetterie
def pan(x0, x1, z0, z1, F, m='mbl', y=0, e=.28):   # un mur et ses fenêtres (cx, demi-largeur, bas, haut)
    q = x0
    for cx, w, a, b in F: bt(q, cx-w, y, y+e, z0, z1, m); bt(cx-w, cx+w, y, y+e, z0, a, m); bt(cx-w, cx+w, y, y+e, b, z1, m); q = cx+w; fenetre(cx, w, a, b, y)
    bt(q, x1, y, y+e, z0, z1, m)
def fenetre(cx, w, a, b, y=0):
    quad_(cx-w, cx+w, y+.20, a, b, 'mvi'); [bt(*sorted((cx+s*w, cx+s*(w-.07))), y+.13, y+.2, a, b, 'mb2', .004) for s in S2]; bt(cx-.045, cx+.045, y+.13, y+.2, a, b, 'mb2', .004); [bt(cx-w, cx+w, y+.13, y+.2, z, z+.07, 'mb2', .004) for z in (a, b-.07)]
    if LOIN: return
    [bt(cx-w, cx+w, y+.15, y+.2, a+(b-a)*t, a+(b-a)*t+.035, 'mb2') for t in (.34, .67)]; [nappe([[(cx+s*(w-.07-(.34+.05*math.sin(j*1.9))*w*k-.001), y+.193-.012*(j % 2), z) for j, k in ((j, j/6) for j in range(7))] for z in (a+.08, b-.08)], 'mri', vers=(0, -1, 0), L=9) for s in S2]
    bt(cx-w-.10, cx+w+.10, y-.10, y+.05, a-.14, a-.04, 'mb3', .008); [bt(*sorted((cx+s*w, cx+s*(w+.11))), y-.035, y+.02, a-.04, b+.11, 'mb2', .006) for s in S2]; bt(cx-w-.14, cx+w+.14, y-.07, y+.02, b, b+.13, 'mb2', .006)
def garde(x0, x1, y, z, h=.95):   # un garde-corps de fer à barreaux et volutes
    [bt(x0, x1, y-.018, y+.018, z+q, z+q+.03, 'mfe') for q in (.06, h-.12, h-.03)]; [bt(x-.009, x+.009, y-.009, y+.009, z+.08, z+h, 'mfe') for x in np.linspace(x0, x1, max(2, int((x1-x0)/F3(.12, .17, .4))+1))]; [bt(x-.018, x+.018, y-.018, y+.018, z, z+h, 'mfe') for x in (x0, x1)]
    LOIN or [tube([(x+.05*math.cos(t), y, z+h-.075+.032*math.sin(t)) for t in np.linspace(0, 2*pi, 9)], .007, 'mfe', 3, L=9) for x in AFR(x0+.12, x1-.05, .18)]
def immeuble():
    a, b = 7.2, 15.2; X = (8.75, 11.2, 13.65); W = [(x, .58) for x in X]
    pan(a, b, 4.6, 7.5, []); pan(a, b, 7.5, 10.7, [(x, w, 8.1, 10.2) for x, w in W]); pan(a, b, 10.7, 13.8, [(x, w, 11.2, 13.25) for x, w in W]); pan(a, b, 13.8, 16.9, [(x, w, 14.25, 16.3) for x, w in W]); pan(a, b, 16.9, 20.0, [(x, w, 17.15, 19.4) for x, w in W])
    [garde(x-.62, x+.62, -.10, z) for x in X for z in (8.1, 11.2, 14.25)]
    bande(a-.05, b+.05, [(0, 16.60), (.12, 16.66), (.16, 16.80), (.72, 16.86), (.76, 17.02), (.0, 17.04)], 'mb2'); garde(a+.05, b-.05, -.70, 17.04)   # le balcon filant du cinquième
    bande(a-.05, b+.05, [(0, 19.7), (.10, 19.76), (.22, 19.95), (.42, 20.02), (.44, 20.16), (0, 20.2)], 'mb2')
    for z in (7.5, 10.72, 13.82): bande(a-.02, b+.02, [(0, z-.06), (.08, z), (.10, z+.10), (0, z+.14)], 'mb3')
    pan(a+.3, b-.3, 20.1, 22.9, [(x, .55, 20.6, 22.4) for x in X], y=.9); nappe([[(x, y, 20.16) for x in (a, b)] for y in (-.4, 1.2)], 'mzi', vers=(0, 0, 1), L=9); garde(a+.05, b-.05, -.30, 20.18); bt(a+.2, b-.2, .8, 11, 22.85, 23.1, 'mzi', .02)
    [bt(x, x+.02, .28, 11, 4.6, z, 'mbl') for x, z in ((a, 20.1), (b-.02, 20.1), (a+.3, 22.9), (b-.32, 22.9))]; bt(a, b, 10.9, 11.2, 0, 22.9, 'mbl'); bt(a, b, .28, 11, 20.05, 20.1, 'mzi')
    for x, y in ((a+.55, 5), (a+.55, 8.6), (b-.55, 6)): bt(x-.32, x+.32, y-1.3, y+1.3, 20.1, 23.9, 'mb3', .02); [lathe(x, y+q, 23.9, [(.13, 0), (.11, .45), (.14, .5)], 'po2', F3(9, 6, 4), L=9) for q in (-.9, -.3, .3, .9)]
    bt(a, a+1.0, -.02, .3, 0, 4.7, 'mr2', .01); bt(b-1.0, b, -.02, .3, 0, 4.7, 'mr2', .01); bt(a, b, .02, .3, 4.55, 5., 'mr2')
def billetterie():
    a, b = 15.2, 18.7; m = (a+b)/2; pan(a, b, 3.55, 6.7, [(m-.8, .46, 4.3, 6.1), (m+.8, .46, 4.3, 6.1)]); pan(a, b, 6.7, 9.7, [(m-.8, .46, 7.2, 8.95), (m+.8, .46, 7.2, 8.95)]); [garde(m+s*.8-.5, m+s*.8+.5, -.09, z, .85) for s in S2 for z in (4.3, 7.2)]
    bande(a, b, [(0, 9.55), (.10, 9.6), (.26, 9.75), (.28, 9.9), (0, 9.95)], 'mb2'); bande(a, b, [(0, 6.66), (.08, 6.7), (.1, 6.8), (0, 6.84)], 'mb3'); nappe([[(x, y, z) for x in (a, b)] for y, z in ((-.1, 9.94), (2.6, 11.4), (11, 11.4))], 'mzi', vers=(0, 0, 1), L=9); bt(a, b, .28, .3, 0, 9.9, 'mbl'); bt(b-.02, b, .28, 11, 0, 11.3, 'mbl')
    bt(a+.04, b-.04, -.20, .1, 2.86, 3.55, 'mr3', .02); bt(a+.02, b-.02, -.28, .1, 3.5, 3.62, 'mr2', .01); [bt(x-.15, x+.15, -.14, .1, 0, 2.9, 'mrg', .02) for x in (a+.19, m, b-.19)]; bt(a+.05, b-.05, -.10, .1, 0, .62, 'mrg', .02); LOIN or [bt(x-.50, x+.50, -.13, 0, .10, .52, 'mr2', .015) for x in (m-.80, m+.80)]
    quad_(a+.3, m-.15, .05, .6, 2.85, 'mvi'); quad_(m+.15, b-.3, .05, .02, 2.85, 'mvi'); LOIN or [bt(x-.03, x+.03, -.02, .06, .6, 2.85, 'mrg') for x in (m-.80, m+.80)]; bt(a+.3, b-.3, -.04, .06, 2.2, 2.27, 'mrg'); bt(m+.95, m+.99, -.10, -.05, .9, 1.4, 'mor')
    if not LOIN:
        lettres('BILLETTERIE', m, -.21, 3.07, .24, .02, 'mor', SAN)
        for s in S2:   # les deux petits moulins dorés
            with G.at(m+s*1.48, -.22, 3.16): plat_([(-.05, -.14), (.05, -.14), (.035, .06), (-.035, .06)], 0, 'mor'); plat_([(-.05, .06), (.05, .06), (0, .12)], 0, 'mor'); [plat_([(d*.02+c*.15, e*.02+c_*.15) for d, e, c, c_ in ((-q[1], q[0], 0, 0), (q[1], -q[0], 0, 0), (q[1], -q[0], q[0], q[1]), (-q[1], q[0], q[0], q[1]))], -.012, 'mor') for q in ((.7, .7), (-.7, .7), (-.7, -.7), (.7, -.7))]
        nappe([[(x, y, z) for x in (a+.1, b-.1)] for y, z in ((-.2, 2.86), (-1.1, 2.50), (-1.1, 2.34))], 'mt2', double=True, L=9)
def bac():   # le grand pot rouge (le buisson est ajouté dans le jeu)
    lathe(0, 0, 0, [(.36, 0), (.40, .03), (.54, .62), (.60, .66), (.60, .78), (.52, .78), (.50, .70), (0, .70)], 'mr3', F3(20, 14, 8), L=9)
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.
    for n, f in (('p_mr', lambda: (bas(), moulin(), marquise())), ('p_im', lambda: (immeuble(), billetterie())), ('i_mr', porche), ('lum_mr', lumieres), ('lum_rfm', neons_rouges), ('lum_bm', neons_bleus), ('p_ail', lambda: aile(1)), ('lum_ail', lambda: aile(0)), ('m_bac', bac)): G.objet(N(n)); f()
if __name__ == '__main__':
    tout(False); tout(True)
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    finition('moulin', sols={'p_ail': None}, vu=('i_mr', 'lum_mr', 'lum_rfm', 'lum_bm', 'lum_ail'), r_l=.06, clair=.0)

# (10.635) La statue de plâtre peint, sur la tablette du lit du frère : un Sacré-Cœur de 36 cm, les bras ouverts, la peinture passée et écaillée ; et ses éclats, quand il est tombé. Lu par hante.py
#   VUE=<image> python hante_jesus.py <dossier> 16     une image de contrôle
_SEUL = 'KITS' not in globals()   # (lancé seul : l'image de contrôle)
if _SEUL: import sys, os; ICI = os.path.dirname(os.path.abspath(__file__)); _g = {'__name__': 'x', '__file__': ICI+'/hante.py'}; exec(open(ICI+'/hante.py').read(), _g); globals().update({k: v for k, v in _g.items() if k != '__name__'})
for _n, _c in (('jro', '#e6dcc2'), ('jma', '#8a2c25'), ('jpe', '#dcb595'), ('jch', '#54341f'), ('jor', '#b98f3e'), ('jpl', '#efeade'), ('jco', '#b3201a')): M(_n, _c)
def _tete():
    s = open(ICI+'/crucifix.py').read(); from glaise import Glaise, reduire; d = {'Glaise': Glaise, 'reduire': lambda V, F, n: (V, F), 'LEGER': False, 'math': math, 'np': np, 'pi': pi, 'S2': S2}; exec(s[s.index('def tete_():'):s.index('def couronne_():')], d); V, F = d['tete_'](); V, F = np.array(V, float), np.array(F); return V, F
def _corps(q):
    g = Glaise((-.56, -.42, -.02), (.56, .26, 1.60), .0062); E, C, L = g.ell, g.cone, g.meche; R = np.random.default_rng(5)
    if q == 'robe':
        for z, rx, ry in ((.10, .185, .150), (.35, .165, .135), (.62, .155, .125), (.88, .150, .118), (1.08, .150, .112), (1.26, .165, .115)): E((0, 0, z), (rx, ry, .20), .10)
        E((0, .0, 1.39), (.190, .092, .085), .07); C((0, .010, 1.42), (0, -.004, 1.56), .060, .050, .04)
        for i in range(17):   # les plis de la robe, creusés puis relevés, qui cassent sur les pieds
            a = -2.7+5.4*i/16; w = .02*sin(i*2.3); p = lambda z, rx, ry, k=0: (rx*sin(a+k), -ry*cos(a+k), z); L([p(.94, .148, .116), p(.62, .160, .130, w), p(.32, .176, .146, w*1.6), p(.03, .206, .170, w*2.4)], [.006, .013, .018, .022], .016, 6)
            b = a+.17; p2 = lambda z, rx, ry: (rx*sin(b), -ry*cos(b), z); L([p2(.80, .166, .134), p2(.40, .186, .154), p2(.04, .214, .178)], [.004, .010, .013], .010, 5, True)
        for i in range(9): x = -.10+.025*i; L([(x*1.25, -.088-.01*cos(x*12), 1.40), (x*1.05, -.128, 1.18), (x, -.126, .985)], [.004, .0075, .004], .012, 5)
        [L([(.150*sin(a), -.121*cos(a)-.004, .955+.004*k+.006*sin(a*3)) for a in np.linspace(-pi, pi, 15)], .011, .004, 4) for k in (-3, 0, 3)]; L([(.03, -.135, .95), (.042, -.150, .78), (.036, -.158, .56), (.046, -.168, .44)], [.012, .010, .011, .014], .004, 6); L([(.045, -.132, .95), (.075, -.144, .80), (.072, -.152, .62)], [.010, .009, .013], .004, 6)
        for s in S2:   # les manches larges
            C((s*.175, .0, 1.385), (s*.285, -.040, 1.165), .066, .062, .05); C((s*.285, -.040, 1.165), (s*.375, -.200, 1.120), .058, .066, .03)
            L([(s*.300, -.050, 1.14), (s*.345, -.130, 1.03), (s*.385, -.215, 1.000)], [.040, .036, .018], .035, 6); E((s*.386, -.222, 1.112), (.040, .016, .050), .012, True, rot=rot(s*.5, 'z').tolist())
            for k in range(4): L([(s*(.205+.020*k), -.05+.012*k, 1.33-.03*k), (s*(.27+.012*k), -.080-.01*k, 1.20-.02*k), (s*(.345+.004*k), -.170-.010*k, 1.150-.030*k)], [.005, .009, .005], .011, 5)
        [E((s*.062, -.185, .018), (.036, .068, .024), .012) for s in S2]
    elif q == 'manteau':
        for z, rx, ry in ((.13, .238, .190), (.45, .222, .172), (.80, .206, .152), (1.10, .206, .142), (1.32, .205, .118)): E((0, .035, z), (rx, ry, .24), .10)
        for s in S2:
            C((s*.05, .040, 1.44), (s*.205, .010, 1.39), .070, .074, .05); C((s*.200, .010, 1.38), (s*.300, -.010, 1.18), .078, .076, .05); L([(s*.300, -.01, 1.20), (s*.335, .030, .92), (s*.300, .045, .55), (s*.275, .040, .16)], [.068, .058, .046, .036], .06, 7)
            for k in range(6): L([(s*(.18+.028*k), -.045+.030*k, 1.33-.02*k), (s*(.255+.020*k), -.050+.034*k, 1.00), (s*(.235+.014*k), -.075+.040*k, .55), (s*(.235+.012*k), -.085+.045*k, .10)], [.006, .015, .015, .018], .018, 7)
        for i in range(9): a = -1.2+.3*i; L([(.12*sin(a), .035+.11*cos(a), 1.36), (.215*sin(a), .04+.165*cos(a), .85), (.245*sin(a), .04+.205*cos(a), .08)], [.006, .015, .020], .018, 6)
        # on l'ouvre devant : la robe se voit
        for z in np.linspace(-.05, 1.60, 24): w = .150+.075*max(0, min(1, (.95-z)/.5)) if z < 1.05 else max(.055, .150-.26*(z-1.05)); E((0, -.20, z), (w, .235+.045*(z < .95), .070), .004, True)
        for s in S2: C((s*.33, -.10, 1.09), (s*.44, -.34, 1.04), .092, .105, .006, True)
        E((0, -.02, 1.56), (.085, .085, .09), .004, True)
    else:   # les mains, paumes ouvertes, une plaie rouge peinte au creux
        for s in S2:
            C((s*.360, -.175, 1.125), (s*.400, -.262, 1.098), .025, .021, .01); u = V3((s*.34, -.90, -.20)); u /= np.linalg.norm(u); n = V3((-s*.55, -.30, .78)); n /= np.linalg.norm(n); v = np.cross(u, n); c = V3((s*.412, -.300, 1.090)); [C(c+v*t-u*.022, c+v*t*1.15+u*.022, .0125, .0125, .010) for t in (-.018, 0, .018)]
            for k in range(4): t = (-1.5+k)*.0155; l = (.050, .060, .057, .044)[k]; b = c+v*t*1.1+u*.026; L([b, b+u*l*.55+n*.004, b+u*l*.95+n*.016, b+u*l*1.2+n*.032], [.0092, .0086, .0078, .0060], .004, 4)
            t = 1 if np.dot(v, (s, 0, 0)) < 0 else -1; L([c+v*t*.020-u*.012, c+v*t*.050+u*.012+n*.008, c+v*t*.062+u*.040+n*.014], [.0115, .0095, .0068], .008, 4)
    return g.peau(2)
def jesus():
    from glaise import reduire
    with G.at(0, 0, 0, sc=.205):
        for q, m, n in (('robe', 'jro', fi(16000, 3200)), ('manteau', 'jma', fi(13000, 2600)), ('mains', 'jpe', fi(3400, 900))):
            if 'j_'+q not in CP: CP['j_'+q] = _corps(q)
            V, F = reduire(*CP['j_'+q], n); V[:, 2] += .20; F = [tuple(f) for f in F]; cou = [q == 'robe' and V[list(f)][:, 2].mean() > 1.665+.35*abs(V[list(f)][:, 0].mean())+.10*V[list(f)][:, 1].mean() for f in F]; [G.add(V, [f for f, k in zip(F, cou) if k == e], n_, L=99, ang=80) for e, n_ in ((False, m), (True, 'jpe')) if any(k == e for k in cou)]
        if 'j_t' not in CP: CP['j_t'] = _tete()
        V, F = reduire(*CP['j_t'], fi(17000, 3600)); F = [tuple(f) for f in F]; c = np.array([V[list(f)].mean(0) for f in F]); x, y, z = c.T
        # le visage : le front jusqu'aux cheveux, les joues, le nez ; la barbe et les cheveux sont bruns
        ro = np.hypot(x/.0615, (z-.004)/.066); peau = (y < -.052) & (ro < 1) & ~((z < -.050) & (np.abs(z+.0665) > .0062)) & ~((z < -.050) & (np.abs(x) > .016)) | ((z < -.10) & (y < -.02) & (y > -.075) & (np.abs(x) < .030)); bou = (np.abs(z+.0668) < .0060) & (np.abs(x) < .017) & (y < -.085)
        with G.at(0, -.012, 1.915, rx=.16): [G.add(V, [f for f, k in zip(F, q) if k], m, L=99, ang=80) for q, m in ((peau & ~bou, 'jpe'), (bou, 'ros2'), (~peau & ~bou, 'jch'))]
        with G.at(0, .115, 1.99, rx=.10): anneau(0, 0, 0, .165, .009, 'jor', 'y', fi(44, 24), 6); [lisr([(.155*cos(a), 0, .155*sin(a)), (.12*cos(a), 0, .12*sin(a))], [.007, .003], 'jor', 5, 2) for a in np.arange(12)*pi/6]
        # le cœur : rouge, ses rayons d'or, sa petite flamme
        with G.at(0, -.146, 1.42): [boule(s*.014, 0, .008, .0195, 'jco', (1, .7, 1), 12, 8) for s in S2]; tournage((0, 0, .008), (0, 0, -.036), [(.029, 0), (.022, .4), (.003, 1)], 'jco', 12); lisr([(0, 0, .02), (.004, 0, .040), (0, 0, .060)], [.010, .009, .001], 'jor', 7, 3); [lisr([(.032*cos(a), .004, .032*sin(a)-.003), ((.062+.012*(i % 2))*cos(a), .008, (.062+.012*(i % 2))*sin(a)-.003)], [.0042, .0008], 'jor', 5, 2) for i, a in enumerate(np.arange(14)*pi/7+.1)]
        # l'ourlet doré, le socle octogonal
        lisr([(.222*sin(a), -.186*cos(a), .236+.004*sin(a*9)) for a in np.linspace(-1.15, 1.15, fi(26, 14))], .0075, 'jor', 6, 2); lathe(0, 0, 0, [(.0, 0), (.305, 0), (.310, .02), (.300, .055), (.268, .075), (.262, .130), (.285, .150), (.285, .180), (.265, .200), (0, .200)], 'jor', 8); lathe(0, 0, .076, [(.2705, 0), (.2655, .050)], 'jma', 8, ferme=False)
def jecl():   # les éclats de plâtre au sol, et la poussière blanche autour
    R = np.random.default_rng(8)
    for i in range(fi(46, 30)):
        a, d = R.uniform(0, 2*pi), .02+.34*R.random()**1.4; r = R.uniform(.002, .013)*(1.2-d); p = V3((d*cos(a), d*sin(a), r*.5)); Q = [p+r*V3((cos(t+a)*R.uniform(.6, 1.3), sin(t+a)*R.uniform(.6, 1.3), R.uniform(-.4, .4))) for t in np.arange(5)*2*pi/5]; h = p+V3((0, 0, r*.7)); G.add([*Q, h], [np.array([[k, (k+1) % 5, 5]]) for k in range(5)], ('jpl', 'jpl', 'jro', 'jma')[i % 4], L=9)
if _SEUL:
    G.objet('o_jesus'); jesus(); G.objet('o_jecl')
    with G.at(.45, 0, 0): jecl()
    scene(); fond((.5, .5, .55), .5); [poser(n) for n in ('o_jesus', 'o_jecl')]; surface((-1, -1.4, 1.2), (0, 0, .2), .5, .5, 26, (1, .93, .82)); surface((1.2, -.8, .5), (0, 0, .2), .4, .4, 8, (.75, .85, 1))
    from mathutils import Vector
    sc = bpy.context.scene; sc.cycles.samples = 24; sc.render.resolution_x = sc.render.resolution_y = 620
    for i, (p, q, f) in enumerate((((.15, -1.25, .30), (0, 0, .20), 85), ((.10, -.62, .45), (0, -.02, .385), 120))): ca = bpy.data.cameras.new('c'); ca.lens = f; ca.clip_start = .01; oc = bpy.data.objects.new('c', ca); oc.location = p; oc.rotation_euler = (Vector(q)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(oc); sc.camera = oc; sc.render.filepath = f'{os.environ['VUE']}{i}.png'; bpy.ops.render.render(write_still=True)

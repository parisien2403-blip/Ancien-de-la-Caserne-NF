# Le Kraken de l'Atlantide : le manteau plissé et ses nageoires, la tête aux arcades lourdes, l'entonnoir, la voile entre les bras, le bec ; l'œil, les paupières, une ventouse ; et sa peau, peinte (taches, papilles, anneaux qui luisent)
#   python kraken.py <dossier du décor> <échantillons> <dossier des matières> [leger|peau]     Repère : celui du jeu (les yeux vers -x, la tour vers +x) ; k : 0 peau, 1 nageoire, 2 le dessous pâle, 3 bec, 4 œil ; J.r l'ombre, J.g la souplesse (la nageoire, le bout du manteau), J.b le côté
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from PIL import Image
MAT_ = sys.argv[3]; LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; S2 = (1, -1); TAU = 2*pi; rg = np.random.default_rng(4)
for n, c, k in (('peau', '#ffffff', 0), ('nage', '#ffffff', 1), ('pale', '#ffffff', 2), ('bec', '#1a0d0c', 3), ('oeil', '#ffffff', 4), ('vent', '#ffffff', 2)): mat(n, c, rough=.6, tex='kraken' if k < 3 and n != 'vent' else None, ech=6.); MAT[n]['k'] = k
P = lambda x, y, z: (x, -z, y)   # du jeu à l'atelier
def peau():
    g = np.random.default_rng(3); n = 1024
    def tu(f): a = g.random((f, f)); a = np.pad(a, 3, mode='wrap'); k = n//f; return np.array(Image.fromarray(a.astype('f4')).resize(((f+6)*k, (f+6)*k), 3))[3*k:3*k+n, 3*k:3*k+n]
    fb = lambda f: .5*tu(f)+.27*tu(f*2)+.15*tu(f*4)+.08*tu(min(512, f*8)); hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-k[..., None])+b*k[..., None]
    a, b, c = fb(4), fb(8), fb(32); C = np.ones((n, n, 3))*hx('#6a1a34'); C = mx(C, hx('#3a0c28'), np.clip((a-.42)*3.4, 0, .85)); C = mx(C, hx('#a8443e'), np.clip((b-.53)*4, 0, .7)); H = 5*b+2.5*c; v = np.exp(-np.abs(fb(8)-.5)/.012); C = mx(C, hx('#22061a'), v*.6); H -= v*2.2
    def pose(N, r0, r1, f):
        for _ in range(N):
            cx, cy, R = g.random()*n, g.random()*n, r0+(r1-r0)*g.random()**2.4; k = int(R*1.5+2); iy, ix = np.mgrid[-k:k+1, -k:k+1]; d = np.hypot(ix, iy)/R; f(((iy+int(cy)) % n, (ix+int(cx)) % n), d, R)
    def chro(I, d, R): q = np.clip((1-d)*R*.5, 0, 1); C[I] = mx(C[I], hx(('#d0705a', '#2c0820', '#8c2440', '#e09a78')[g.integers(4)]), q*(.35+.3*g.random()))
    def papi(I, d, R): h = np.clip(1-d*d, 0, 1)**.5; q = np.clip((1-d)*3, 0, 1); H[I] += h*R*.42; C[I] = mx(C[I], hx('#c8685c'), q*h**2*.55); C[I] *= (1-.45*np.exp(-((d-1.08)/.14)**2))[..., None]
    def anne(I, d, R): q = np.exp(-((d-.68)/.15)**2); C[I] = mx(C[I], hx('#18080f'), np.clip((1.12-d)*5, 0, 1)*.7); C[I] = mx(C[I], hx('#38d8f0'), q); H[I] += q*2.2
    pose(3400, 1.5, 5, chro); pose(1500, 3, 13, papi); pose(46, 9, 24, anne); C *= (.72+.56*c)[..., None]
    gx, gy = np.roll(H, 1, 1)-np.roll(H, -1, 1), np.roll(H, 1, 0)-np.roll(H, -1, 0); M = np.stack([gx*.34, -gy*.34, np.ones_like(H)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray((np.clip(C, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(f'{MAT_}/kraken.webp', quality=88, method=6); Image.fromarray(((M*.5+.5)*255+.5).astype('u1')).save(f'{MAT_}/kraken_n.webp', quality=86, method=6)
if 'peau' in sys.argv: peau(); sys.exit()
AX = [(.2, 2.2, .6), (-.4, 6.5, 2.4), (-.9, 11.5, 5.2), (-1.0, 16.5, 8.4), (-.6, 20.4, 11.4), (-.2, 22.6, 13.4)]   # l'axe du manteau : il monte et s'incline de côté, loin de la tour
def axe(t): Q = [np.array(q) for q in AX]; Q = [2*Q[0]-Q[1], *Q, 2*Q[-1]-Q[-2]]; u = min(t, .9999)*(len(AX)-1); i = int(u); f = u-i; a, b, c, d = Q[i:i+4]; return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
RM = lambda t: float(np.interp(t, [0, .12, .3, .5, .7, .86, 1], [3.9, 4.7, 5.7, 5.3, 3.9, 2.2, .5]))
def bete(g):
    c = lambda a, b, r, s=None, k=.3, **w: g.cone(P(*a), P(*b), r, s, k, **w); e = lambda a, r, k=.3, **w: g.ell(P(*a), (r[0], r[2], r[1]), k, **w); me = lambda L, r, k=.12, n=7, **w: g.meche([P(*a) for a in L], r, k, n, **w)
    e((0, 0, 0), (5., 4.1, 5.6), 1.); T = np.linspace(0, 1, 26); [c(axe(a), axe(b), RM(a), RM(b), .8) for a, b in zip(T, T[1:])]
    def sur(t, a, d=0.):   # un point sur le manteau : a, l'angle ; d, la saillie
        p, q = axe(t), axe(min(1, t+.02))-axe(max(0, t-.02)); q /= np.linalg.norm(q); u = np.cross(q, (0, 0, 1.)); u /= np.linalg.norm(u); v = np.cross(q, u); return tuple(p+(u*cos(a)+v*sin(a))*(RM(t)+d))
    for i in range(22): a = TAU*i/22+.1*rg.normal(); me([sur(t, a+.16*sin(t*9+i*2), .12+.12*sin(t*23+i)) for t in np.linspace(.03, .95, 9)], [.10, .34, .46, .50, .44, .30, .10], .10, 5)   # les plis en long
    for i in range(5): t = .05+.035*i; me([sur(t+.012*sin(a*3+i), a, .16) for a in np.linspace(0, TAU, 19)], .42-.04*i, .10, 4)   # le col
    for s in S2:
        e((-3.1, 1.2, s*3.1), (2.0, 2.0, 1.9), .7); e((-3.7, 1.1, s*3.45), (1.75, 1.62, 1.75), .35, creuse=True)   # l'orbite
        for r, d in ((2.05, 0), (2.5, .5)): me([(-3.6-.3*cos(a)+d*.9, 1.1+r*sin(a), s*(3.35+r*.55*cos(a)*-1.+d*.2)) for a in np.linspace(.35, pi-.35, 7)], [.22, .62-.3*d, .72-.3*d, .62-.3*d, .22], .35); me([(-3.7+d, 1.1-r*.85*sin(a), s*(3.4-r*.5*cos(a))) for a in np.linspace(.4, pi-.4, 6)], [.2, .42, .42, .2], .3)
        for i in range(4): me([(-4.6+1.1*i, 3.1+.25*i, s*(1.0+.9*i)), (-4.3+1.2*i, 3.9+.5*i, s*(1.2+1.0*i)), (-3.6+1.3*i, 4.9+.7*i, s*(1.5+1.0*i))], [.62, .44, .05], .2)   # les cornes de peau au-dessus de l'œil
        me([(-1.6, -.6, s*5.1), (-2.4, -2.2, s*5.6), (-4.6, -2.9, s*5.9)], [1.25, .95, .70], .4); me([(-4.0, -2.75, s*5.85), (-5.1, -3.0, s*5.95)], [.42, .50], .1, creuse=True)   # l'entonnoir, qui souffle
    for k in range(10):   # la naissance des bras et la voile tendue entre eux
        a = (k+.5)/8*TAU if k < 8 else pi+(-.25 if k == 8 else .25); o = A_(cos(a), 0, sin(a)); r = 1.35 if k < 8 else .85; me([tuple(o*1.2+A_(0, -1.6, 0)), tuple(o*3.+A_(0, -3.2, 0)), tuple(o*5.4+A_(0, -4.4, 0))], [r*1.25, r*1.15, r*.9], .55)
        if k < 8: b = a+TAU/16; o = A_(cos(b), 0, sin(b)); me([tuple(o*1.5+A_(0, -2.2, 0)), tuple(o*3.4+A_(0, -3.4, 0)), tuple(o*4.7+A_(0, -4.0, 0))], [1.0, .7, .12], .6, plat=None)
    for i in range(170):   # les verrues
        t = rg.random(); a = rg.random()*TAU; r = .10+.30*rg.random()**3; p = A_(*sur(.04+.86*t, a, -.02)); e(p, (r, r, r), .1)
    for i in range(90):
        v = rg.normal(size=3); v /= np.linalg.norm(v); v[1] = abs(v[1])*.8; r = .10+.26*rg.random()**2
        if v[0] > -.2 or abs(v[2]) < .28: e(v*A_(5., 4.1, 5.6), (r, r, r), .1)
bete.sur = None
objet('bete'); g = Glaise((-8.5, -16.5, -6.4), (7.5, 8.5, 25.5), N_(.18, .30)); bete(g); V, F = g.peau(2); V, F = reduire(V, F, N_(52000, 9000)); c_ = V[F].mean(1); n_ = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); n_ /= np.linalg.norm(n_, axis=1)[:, None]+1e-9; q = (c_[:, 2] < -2.6) & (n_[:, 2] < -.25); G.add(V, [F[~q]], 'peau', L=999, ang=80); G.add(V, [F[q]], 'pale', L=999, ang=80)
objet('nage')   # les deux grandes nageoires du manteau, ondulées ; J.g = la distance au manteau
def nageoire(s):
    q = axe(.8)-axe(.5); q /= np.linalg.norm(q); u = np.cross(q, (1., 0, 0)); u /= np.linalg.norm(u); w = A_(1., 0, 0); O = []
    for i in range(N_(34, 16)):
        t = i/(N_(34, 16)-1); T = .36+.62*t; L = 7.4*sin(pi*min(1, t**.72))**.75*(1-.25*t)+.02; p = axe(T); O.append([P(*(p+w*s*(RM(T)*.80+L*r)+q*(1.8*r*r*(1-t*.5))+u*.5*r*sin(t*17+s)*r)) for r in np.linspace(0, 1, N_(11, 6))])
    return O
for s in S2: nappe(nageoire(s), 'nage', double=False, L=999)
objet('bec'); [lisr([P(0+.3*s*0, -4.6, 0), P(.2, -5.9, 0), P(-.9*s, -7.0-.4*(s > 0), 0)], [1.0, .75, .05], 'bec', 10, 6) for s in S2]
objet('oeil'); boule(0, 0, 0, 1.45, 'oeil', nu=N_(40, 22), nv=N_(26, 14))
objet('paup'); A = np.linspace(0, pi, N_(25, 13)); B = np.linspace(0, pi/2, N_(11, 7)); nappe([[P(-1.62*cos(b)*sin(a) if True else 0, 1.62*sin(b)+.0, 1.62*cos(b)*cos(a)) for a in np.linspace(-.6, pi+.6, N_(33, 17))] for b in B], 'peau', vers='dehors', L=999); tube([P(-1.66*sin(a), .02, 1.66*cos(a)) for a in np.linspace(-.6, pi+.6, N_(33, 17))], .15, 'peau', N_(8, 5), 999)
objet('vent')   # la ventouse, tournée vers +z de l'atelier, rayon 1
lathe(0, 0, 0, [(.62, 0), (.72, .14), (1.0, .34), (1.04, .50), (.92, .58), (.70, .48), (.38, .24), (.02, .16)], 'vent', N_(14, 8), 999, ferme=False)
if __name__ == '__main__':
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in G.objs if G.objs[n]}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    for n in D0:
        if n in ('bete', 'nage'):
            scene(); o, D = poser(n); c = bpy.context.scene.cycles; c.max_bounces = 2; c.diffuse_bounces = 1; fond((1, 1, 1), 1.); J = lisse(D, cuire(o, SPP), r=.5).mean(1)
        else: D = D0[n]; J = np.ones(len(D['V']))
        V = D['V']; g_, b_ = V[:, 0]*0, (V[:, 1] < 0)*1.
        if n == 'nage':
            ax = np.array([P(*axe(t)) for t in np.linspace(.3, 1, 60)]); d = np.linalg.norm(V[:, None]-ax[None], axis=2).min(1); g_ = np.clip((d-3.)/8., 0, 1); b_ = (V[:, 0] > ax[:, 0].mean())*1.; J = np.maximum(J, .5)
        if n == 'bete': g_ = np.clip((V[:, 2]-4)/20., 0, 1)
        D['J'] = np.c_[np.clip(J*1.1, 0, 1.1), g_, b_]; D['L'] = D['J']*0; D0[n] = D
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/kraken{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')
    if 'voir' in sys.argv:
        from mathutils import Vector
        for i, (e, t) in enumerate((((-34, -16, 12), (0, 0, 7)), ((-20, 6, 4), (-2, 0, 1)), ((6, -40, 14), (0, 0, 8)), ((-16, 18, -14), (0, 0, -2)))):
            scene(); [poser(n) for n in ('bete', 'nage', 'bec')]; fond((.5, .6, .8), .6); l = bpy.data.lights.new('s', 'SUN'); l.energy = 3; lo = bpy.data.objects.new('s', l); lo.rotation_euler = (Vector((e[0], e[1], 0)).normalized()+Vector((.5, .3, 1.))).to_track_quat('Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(lo); cm = bpy.data.cameras.new('c'); cm.lens = 38; co = bpy.data.objects.new('c', cm); co.location = e; co.rotation_euler = (Vector(t)-Vector(e)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(co); sc = bpy.context.scene; sc.camera = co; sc.render.resolution_x = sc.render.resolution_y = 520; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.view_settings.view_transform = 'Standard'; sc.render.image_settings.file_format = 'JPEG'; sc.render.filepath = f'{OUT}/k_{i}.jpg'; bpy.ops.render.render(write_still=True)

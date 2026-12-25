# L'en-tête commun des ateliers de l'appartement : les matières, les pièces de menuiserie, la cuisson à deux lumières (la lampe, le jour)
# Repère du jeu : x à droite, z vers le bas du plan ; ici y = -z, la hauteur en z. À lire avec exec(open(...).read())
import sys, os, pickle, time; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); import sculpt; from sculpt import *; from sculpt import _maillage
LEGER = 'leger' in sys.argv; sculpt.FIN = .5 if LEGER else 1.; OUT = sys.argv[1]; Q = float(sys.argv[2])/24 if len(sys.argv) > 2 and sys.argv[2].isdigit() else 1.; T0 = time.time(); S2 = (-1, 1); fi = lambda a, b: b if LEGER else a
_src = open(ICI+'/salon.py').read(); exec(_src[_src.index('def croisee('):_src.index("mat('fonte'")]); exec(_src[_src.index('def rideau('):_src.index("with G.at(-XM, 0, 0, pi/2):\n    zt")])
MOY = {}   # la teinte moyenne des matières peintes, pour les rebonds de la lumière
def mt(n, c, refl=.2, rough=.6, metal=0, tex=None, ech=1., emit=0, moy=None): mat(n, c, refl, rough, metal, tex, ech, emit); MOY[n] = lin(moy) if moy else None
B_ = '#ffffff'
mt('platre', '#f3ecdd', .06, .8); mt('plafond', '#f1ebdd', .04, .9); mt('boiserie', '#f1ebdc', .22, .42); mt('boiserieF', '#e2d8c2', .18, .5); mt('or', '#e8b04a', 1., .28, 1); mt('laiton', '#d9a63e', 1., .2, 1); mt('fonte', '#eadfc0', .35, .4)
mt('papC', '#dcd3d6', .06, .7, tex='papC', ech=.48, moy='#a99c86'); mt('papN', B_, .05, .8, tex='papN', ech=.9, moy='#a5d0ee'); mt('papF', B_, .05, .8, tex='papF', ech=.64, moy='#eee4dc'); mt('papK', B_, .08, .7, tex='papK', ech=.48, moy='#ebdfcb'); mt('peint', '#ead9b8', .06, .75, tex='crepi', ech=.6, moy='#dfcfae')
mt('carr', B_, .45, .28, tex='carr', ech=1.6, moy='#c2ad82'); mt('damier', B_, .4, .26, tex='damier', ech=.8, moy='#cdA488'.lower()); mt('parq', '#a8948e', .75, .16, tex='parq', ech=2., moy='#5a2a16'); mt('faience', B_, .7, .1, tex='faience', ech=.6, moy='#f0eee6')
mt('chene', '#a69a8a', .45, .3, tex='chene', ech=.9, moy='#7c4224'); mt('cheneF', '#8c7a6c', .4, .34, tex='chene', ech=.9, moy='#573020'); mt('ronce', B_, .75, .16, tex='ronce', ech=.8, moy='#54200f'); mt('pin', '#ecdfd0', .3, .4, tex='pin', ech=.9, moy='#cfa468'); mt('acajou', '#8a4423', .5, .25, tex='bois'); mt('acajouF', '#5e2a15', .5, .25, tex='bois'); mt('noyer', '#8f5a30', .5, .28, tex='bois'); mt('noyerF', '#5f381c', .5, .3, tex='bois')
mt('chrome', '#dfe4e8', 1.5, .07, .9); mt('acier', '#b9bdc0', 1., .25, .9); mt('email', '#f8f6ef', .9, .08); mt('emailC', '#e9e6dc', .7, .14); mt('fer', '#2a2623', .6, .35, .6); mt('noir', '#141416', .35, .35); mt('caoutchouc', '#3a3b3d', .15, .6); mt('eau', '#b9d2da', 1.2, .03); mt('verre', '#e3edf0', 1.4, .03); mt('glace', '#f2f5f6', 1.9, .02, 1)
mt('ampoule', '#ffb45c', .3, .2, emit=2.6); mt('douille', '#8d8a84', 1., .3, .8); mt('blancL', '#f5f2ea', .05, .9, tex='lin', ech=.25, moy='#dcd9d0'); mt('etiq', B_, .1, .6, tex='etiq', moy='#e0dccf')
def etiq(x0, x1, z0, z1, y, c, plis=0):   # un petit dessin de la planche, posé sur une face (c : x, y, largeur, hauteur en pixels)
    a, b, w, h = c; nappe([[(x0, y, z0), (x1, y, z0)], [(x0, y, z1), (x1, y, z1)]], 'etiq', [(q/1024, 1-r/1024) for r in (b+h, b) for q in (a, a+w)], vers=(0, -1, 0), L=.2)
def etiq_sol(x0, x1, y0, y1, z, c, m='etiq'): a, b, w, h = c; nappe([[(x0, y0, z), (x1, y0, z)], [(x0, y1, z), (x1, y1, z)]], m, [(q/1024, 1-r/1024) for r in (b+h, b) for q in (a, a+w)], vers=(0, 0, 1), L=.2)
def plan_(P, m, vers, uv=None, L=.12): nappe([[P[0], P[1]], [P[3], P[2]]], m, None if uv is None else [uv[0], uv[1], uv[3], uv[2]], vers=vers, L=L)
def anneau(x, y, z, R, r, m, ax='z', n=36, s=8, k=(1, 1), a0=0, a1=2*pi): f = {'z': lambda c, d: (x+c*k[0], y+d*k[1], z), 'y': lambda c, d: (x+c*k[0], y, z+d*k[1]), 'x': lambda c, d: (x, y+c*k[0], z+d*k[1])}[ax]; tube([f(R*math.cos(a), R*math.sin(a)) for a in np.linspace(a0, a1, max(6, int(n*(.6 if LEGER else 1))+1))], r, m, s)
def disque(x, y, z, r, m, ax='y', n=28, k=1.): G.add([dict(y=(x+r*math.cos(a), y, z+k*r*math.sin(a)), z=(x+r*math.cos(a), y+k*r*math.sin(a), z), x=(x, y+r*math.cos(a), z+k*r*math.sin(a)))[ax] for a in np.arange(n)*2*pi/n], [np.arange(n)[None]], m)
def tournage(p, q, prof, m, seg=20):   # un tour dont l'axe va de p à q ; prof : [(rayon, fraction)]
    p, q = np.array(p, float), np.array(q, float); d = q-p; l = np.linalg.norm(d); d /= l; u = np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (1., 0, 0)); u /= np.linalg.norm(u); w = np.cross(d, u); seg = max(6, int(seg*sculpt.FIN**.6)); a = np.arange(seg)*2*pi/seg
    P = [p+d*l*t+r*(np.cos(a)[:, None]*u+np.sin(a)[:, None]*w) for r, t in prof]; nappe(np.array(P), m, ferme=True, vers='dehors'); [G.add(P[i], [np.arange(seg)[None]], m, dehors=False) for i in (0, -1) if prof[i][0] > 1e-3]
def galbe(x0, x1, y0, y1, z0, z1, m, r=.03, e=.32, nu=40, uvk=1., bomb=.0, L=None):   # un coussin, un matelas : boîte molle aux bords ronds
    cx, cy, a, b = (x0+x1)/2, (y0+y1)/2, (x1-x0)/2, (y1-y0)/2; U = np.linspace(0, 2*pi, nu, endpoint=False); f = lambda c: np.sign(c)*np.abs(c)**e; X, Y = f(np.cos(U)), f(np.sin(U)); R = []; h = z1-z0; r = min(r, h*.48, a*.9, b*.9)
    pr = [(a-r+r*math.sin(t), b-r+r*math.sin(t), z0+r-r*math.cos(t)) for t in np.linspace(0, pi/2, fi(5, 3))]+[(a-r+r*math.cos(t), b-r+r*math.cos(t), z1-r+r*math.sin(t)) for t in np.linspace(0, pi/2, fi(5, 3))]
    for A, B, z in pr: R.append(np.stack([cx+A*X, cy+B*Y, np.full(nu, z)], 1))
    for q in np.linspace(.82, 0, fi(6, 3)): R.append(np.stack([cx+(a-r)*q*X, cy+(b-r)*q*Y, np.full(nu, z1+bomb*(1-q*q))], 1))
    P = np.array(R); nappe(P, m, np.stack([P[..., 0]*uvk, (P[..., 1]+P[..., 2])*uvk], -1).reshape(-1, 2) if MAT[m]['tex'] else None, ferme=True, L=L or .2, vers='dehors')
MOUL = [(0, 0), (0, .010), (.006, .016), (.014, .016), (.020, .009), (.030, .006), (.036, 0)]
def panneau(x0, x1, z0, z1, y, m, m2=None, r=0., s=1):   # un panneau à plate-bande dans son cadre mouluré, sur la face y (vers -y si s=1)
    with G.at(0, y, 0) if s > 0 else G.at(x0+x1, y, 0, rz=pi):
        q = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]; profil(q, MOUL, m2 or m, L=.3); e = .055; w = [(x0+e, z0+e), (x1-e, z0+e), (x1-e, z1-e), (x0+e, z1-e)]; profil(w, [(0, 0), (.022, .008), (.026, .008)], m, L=.3); d = e+.026; G.add([(x0+d, -.008, z0+d), (x1-d, -.008, z0+d), (x1-d, -.008, z1-d), (x0+d, -.008, z1-d)], [np.array([[0, 1, 2, 3]])], m, L=.3)
def bequille(x, z, s=1, m='laiton', sens=1, y=0):   # une poignée de porte à béquille, sa plaque et son trou de serrure
    with G.at(x, y, z, rz=0 if s > 0 else pi): bx(-.021, .021, -.006, 0, -.13, .10, m, .003); boule(0, -.006, .10, .021, m, (1, .3, 1), 10, 5); boule(0, -.006, -.13, .021, m, (1, .3, 1), 10, 5); lathe_ = 0; tournage((0, -.004, 0), (0, -.035, 0), [(.015, 0), (.011, .4), (.010, 1)], m, 12); lisr([(0, -.035, 0), (sens*.03, -.045, .003), (sens*.075, -.045, -.002), (sens*.115, -.040, -.012)], [.010, .010, .009, .007], m, 8, 4); boule(sens*.117, -.040, -.013, .009, m, nu=8, nv=5); boule(0, -.008, -.075, .006, 'noir', (1, .3, 1.6), 8, 4)
def vantail(w, h=2.06, m='boiserie', cle=1):   # une porte à deux panneaux, moulurée sur ses deux faces ; les gonds en x=0
    bx(0, w, -.018, .018, .008, h, m, .003, L=.3); a = .095
    for s in S2:
        for z0, z1 in ((.17, .86), (1.02, h-.12)): panneau(a, w-a, z0, z1, -.018*s, m, None, s=s)
        bequille(w-.055, 1.0, s, sens=-1 if s > 0 else 1, y=-.018*s) if cle else 0
    for z in (.25, 1.05, h-.24): lathe(-.004, -.012, z-.045, [(.009, 0), (.009, .09), (.005, .098), (0, .104)], 'laiton', 10)
CHAMB = [(0, 0), (0, .024), (.010, .030), (.022, .030), (.030, .021), (.046, .018), (.060, .018), (.068, .026), (.080, .022), (.088, .008), (.090, 0)]
def chambranle(a0, a1, h, m='boiserie', coiffe=False):   # sur le mur (y=0), autour d'une ouverture
    profil([(a0, 0), (a0, h), (a1, h), (a1, 0)][::-1], [(-e, s) for e, s in CHAMB][::-1], m, ferme=False, L=.4)
    for a, s in ((a0, -1), (a1, 1)): bx(min(a, a+s*.094), max(a, a+s*.094), -.034, 0, 0, .20, m, .005, L=.4)
def ebrasement(a0, a1, h, ep, m='boiserie', z0=0): plan_([(a0, 0, z0), (a0, ep, z0), (a0, ep, h), (a0, 0, h)], m, (1, 0, 0), L=.3); plan_([(a1, 0, z0), (a1, ep, z0), (a1, ep, h), (a1, 0, h)], m, (-1, 0, 0), L=.3); plan_([(a0, 0, h), (a1, 0, h), (a1, ep, h), (a0, ep, h)], m, (0, 0, -1), L=.3)
def radiateur(w, h, y=0):   # un radiateur en fonte, ses colonnes et ses rinceaux ; contre le mur (y=0)
    n = round(w/.062)
    with G.at(0, y, 0):
        for i in range(n):
            x = -w/2+w*(i+.5)/n
            for yy in (-.125, -.06): lisr([(x, yy, .06), (x, yy, .10), (x, yy, h-.07), (x, yy, h-.03)], [.026, .019, .019, .026], 'fonte', 8, 2)
            boule(x, -.093, h-.022, .03, 'fonte', (1, 1.9, .75), 10, 6); boule(x, -.093, .07, .028, 'fonte', (1, 1.9, .7), 8, 5); LEGER or [boule(x, -.146, h*.5+d, r, 'fonte', (1, .5, k), 6, 4) for d, r, k in ((0, .008, 3.2), (.05, .006, 1.6), (-.05, .006, 1.6))]
        for s in S2: lisr([(s*(w/2-.03), -.095, .07), (s*(w/2-.03), -.135, .035), (s*(w/2-.03), -.155, 0)], [.02, .014, .018], 'fonte')
        lathe(w/2+.03, -.095, .06, [(.012, 0), (.012, .03), (.02, .035), (.02, .06), (.008, .065)], 'laiton', 12); tube([(w/2-.02, -.095, .075), (w/2+.03, -.095, .075)], .011, 'laiton', 8); tube([(w/2+.03, -.095, 0), (w/2+.03, -.095, .06)], .010, 'fonte', 8)
# ------------------------------------------------------------------ la cuisson
def rendre_teintes(f):   # le temps d'une pose, les matières peintes prennent leur teinte moyenne
    g = {n: MAT[n]['c'] for n in MAT}
    for n, c in MOY.items():
        if c: MAT[n]['c'] = c
    r = f()
    for n, c in g.items(): MAT[n]['c'] = c
    return r
def normer(c, cible, D, pl=.92, mn=.0):   # la clarté médiane ramenée à la cible ; les points trop vifs s'arrondissent
    m = np.median(c.mean(1)[c.mean(1) > 1e-4]) if (c > 1e-4).any() else 1.; c = np.maximum(c*cible/max(m, 1e-6), mn); l = c.max(1, keepdims=True); k = 2.4; return c*np.where(l > 1, (1+(k-1)*(1-np.exp(-(l-1)/(k-1))))/np.maximum(l, 1e-6), 1)
CH = (1., .80, .57); JO = (.90, .95, 1.)
def ombre(D, zs=0., n=64, marge=.30, nr=48, dist=.9, haut=2.5):   # l'ombre douce d'un meuble sur le sol : part du ciel cachée, par rayons
    from mathutils.bvhtree import BVHTree; from mathutils import Vector
    V = D['V']; B = BVHTree.FromPolygons(V.tolist(), D['T'].tolist()); mn, mx = V[:, :2].min(0)-marge, V[:, :2].max(0)+marge; r = np.random.default_rng(3); i = np.arange(nr)+.5; ph = np.arccos(np.sqrt(1-i/nr*.98)); th = pi*(1+5**.5)*i; W = np.stack([np.sin(ph)*np.cos(th), np.sin(ph)*np.sin(th), np.cos(ph)], 1); W = [Vector(w) for w in W]; O = np.zeros((n, n))
    for j, y in enumerate(np.linspace(mn[1], mx[1], n)):
        for k, x in enumerate(np.linspace(mn[0], mx[0], n)):
            p = Vector((x, y, zs+.003)); s = 0.
            for w in W:
                h = B.ray_cast(p, w, dist)
                if h[0] is not None: s += 1-(h[3]/dist)**2*.8
            O[j, k] = s/nr
    q = np.pad(O, 1, mode='edge'); O = (q[:-2, 1:-1]+q[2:, 1:-1]+q[1:-1, :-2]+q[1:-1, 2:]+4*O)/8; e = np.minimum(np.linspace(0, 1, n), np.linspace(1, 0, n))*n/7; e = np.minimum(1, e); a = 1-(1-np.clip(O, 0, 1)*.86)**1.0; a = a*e[None]*e[:, None]; import base64
    return [float(mn[0]), float(mx[0]), float(mn[1]), float(mx[1]), n, base64.b64encode(((1-a)**.4545*255).astype('u1').tobytes()).decode()]
PLATS = {'papC', 'papN', 'papF', 'papK', 'peint', 'parq', 'carr', 'damier', 'plafond', 'platre'}
def accorder(D, noms, gain, blanc=.40, bas=.035):   # la reprise avant l'écriture : les grands plans lissés dans leur plan, la lampe un peu moins jaune, l'intensité, un fond de lumière
    V, N, M = D['V'], D['N'], D['M']; plat = np.isin(M, [i for i, n in enumerate(noms) if n in PLATS]); ax = np.abs(N).argmax(1); fort = np.abs(N).max(1) > .97; pl = plat & fort; R = np.arange(len(V)); cle = (ax*2+(N[R, ax] > 0))*100000+np.round(V[R, ax]/.025).astype(int)+40000; cle[~pl] = -1; c = .05; g = np.exp(-.5*(np.arange(-5, 6)/2.2)**2); g /= g.sum()
    for q in ('L', 'J'):
        C = D[q].copy()
        for k in np.unique(cle[pl]):
            I = np.nonzero(cle == k)[0]; c = .16 if noms[np.bincount(M[I]).argmax()] == 'plafond' else .05
            if len(I) < 30: continue
            uv = V[I][:, [j for j in range(3) if j != ax[I[0]]]]; o = uv.min(0); f = (uv-o)/c; ij = f.astype(int); n = ij.max(0)+2; S = np.zeros((*n, 4)); np.add.at(S, (ij[:, 0], ij[:, 1]), np.c_[C[I], np.ones(len(I))])
            for a in (0, 1): S = np.apply_along_axis(lambda v: np.convolve(np.pad(v, 5), g, 'valid'), a, S)
            t = f-ij; W = S/np.maximum(S[..., 3:], 1e-6); w = np.stack([(1-t[:, 0])*(1-t[:, 1]), t[:, 0]*(1-t[:, 1]), (1-t[:, 0])*t[:, 1], t.prod(1)], 1); E = [W[ij[:, 0]+a, ij[:, 1]+b] for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))]; w = w*np.stack([e[:, 3] > .5 for e in E], 1); C[I] = sum(e[:, :3]*w[:, i:i+1] for i, e in enumerate(E))/np.maximum(w.sum(1, keepdims=True), 1e-6)
        if q == 'L': l = C.mean(1, keepdims=True); C = C*(1-blanc)+l*np.array([1.06, 1., .94])*blanc; C = np.sqrt((C*gain)**2+(bas*np.array([1., .86, .68]))**2)
        D[q] = C
    return D
def eclaircir(D):   # un sommet noir isolé (caché sous une moulure, sous un drap) reprend la lumière de ses voisins de la même face
    T, N = D['T'], D['N']; A = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); A = np.concatenate([A, A[:, ::-1]]); A = A[(N[A[:, 0]]*N[A[:, 1]]).sum(1) > .85]
    for q in ('L', 'J'):
        C = D[q].astype(float).copy()
        for _ in range(4):
            l = C.mean(1); w = l[A[:, 1]]+1e-4; s_ = np.zeros_like(C); np.add.at(s_, A[:, 0], C[A[:, 1]]*w[:, None]); k = np.zeros(len(C)); np.add.at(k, A[:, 0], w); m = s_/np.maximum(k, 1e-9)[:, None]; b = (k > 0) & (l < .62*m.mean(1)); C[b] = m[b]*.88
        D[q] = C
    return D
def finir_meubles(nom, sans_ombre=(), cibles={}, amb=.45):   # chaque meuble est éclairé seul, sous une lumière douce ; son ombre au sol est gardée à part
    P = os.environ.get('TMPDIR', '/tmp')+f'/{nom}.pkl'; N_ = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in N_}; print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), 'triangles', round(time.time()-T0), 's', flush=True)
    if 'compte' in sys.argv: return
    seul = [q for q in os.environ.get('SEUL', '').split(',') if q]
    if LEGER: R, OMB = pickle.load(open(P, 'rb')); [copier(D0[n], R[n]) for n in N_]
    else:
        R, OMB = pickle.load(open(P, 'rb')) if seul and os.path.exists(P) else ({}, {})
        for n in N_:
            if seul and n in R and n not in seul: D0[n] = R[n]; continue
            scene(); o, D = rendre_teintes(lambda: poser(n)); D['U'] = D0[n]['U']; v = D['V']; mx = v.max(0); mn = v.min(0); hz = max(2.6, mx[2]+.7); fond((1., .82, .62), .5*amb); mural = n in sans_ombre
            surface((0, -1.0, hz), (0, 0, .4), 1.6, 1.6, 34, CH); surface((-1.7, -1.7, hz-.3), (0, 0, .5), .8, .8, 12, CH); surface((1.9, -.9, hz-.4), (0, 0, .5), .6, .6, 8, CH)
            if not mural: bpy.ops.mesh.primitive_plane_add(size=1); s = bpy.context.object; s.scale = (8, 8, 1); s.location = (0, 0, min(0, mn[2])-.001); bpy.ops.object.transform_apply(location=False, scale=True); m = bpy.data.materials.new('s'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.32, .20, .12, 1); s.data.materials.append(m)
            D['L'] = normer(lisse(D, remplir(D, cuire(o, int(96*Q))), r=.02), cibles.get(n, .50), D); fond((.80, .90, 1.), .55); [setattr(q.data, 'energy', 0) for q in bpy.context.scene.objects if q.type == 'LIGHT']; surface((0, -2.4, 1.7), (0, 0, .6), 1.8, 2., 40, JO); D['J'] = normer(lisse(D, remplir(D, cuire(o, int(48*Q))), r=.02), .20, D); D0[n] = D
            if not mural: OMB[n] = ombre(D)
            print(n, len(v), len(D['T']), 'L', D['L'].mean(0).round(2), round(time.time()-T0), flush=True)
        for n in R: D0.setdefault(n, R[n]) if seul else 0
        pickle.dump((D0, OMB), open(P, 'wb'))
    D0 = {n: accorder(eclaircir(dict(D0[n])), list(MAT), .68) for n in D0}
    f = f"{OUT}/{nom}{'-l' if LEGER else ''}.bin"; os.makedirs(OUT, exist_ok=True); ecrire(f, D0, dict(ombres=OMB)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-T0), 's')

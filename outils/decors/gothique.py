# Le vocabulaire gothique de Notre-Dame : pierres, arcs brisés, colonnettes, crochets, balustrades, dais — partagé par la façade et le corps de la cathédrale
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sculpt; from sculpt import *; from sculpt import _maillage
import statues; from statues import modele, pose
LEGER = 'leger' in sys.argv; sculpt.FIN = (.5 if LEGER else 1.)*(.7 if 'corps' in sys.argv[0] else 1)   # (le corps : beaucoup de pièces répétées, plus loin du regard)
mat('x', '#ffffff'); mat('mur', '#ebe9e4', tex='assise', ech=4.); mat('mur2', '#dcd9d2', tex='assise', ech=4.); mat('taille', '#eeebe4', tex='taille', ech=1.6); mat('sculpte', '#f0ede6', tex='taille', ech=1.6); mat('statue', '#e6e3db', tex='taille', ech=1.6); mat('abri', '#aaa499', tex='taille', ech=1.6); mat('ombre', '#3c3a36', tex='taille', ech=1.6)
mat('chimere', '#c2beb4', tex='taille', ech=1.6); mat('bois', '#5b3620', tex='taille', ech=1.6); mat('fer', '#17171a', tex='taille', ech=1.6); mat('plomb', '#6d7680', tex='taille', ech=1.6); mat('noir', '#101010')
for i, c in enumerate(('#101c4c', '#4c1018', '#6a4a16', '#123c2a', '#30124a', '#1e3a66', '#582812', '#7a7054')): mat(f'v{i}', c)
LM = (2.6 if LEGER else .95)*(1.5 if 'corps' in sys.argv[0] else 1); _add = G.add
def _a(V, F, m, uv=None, L=None, ang=42, dehors=False): _add(V, F, m, uv, max(L or 0, LM)*sculpt.FIN if (L or 0) < 9 else L, ang, dehors)
if 'compte' in sys.argv:   # (qui pèse combien)
    QUI = {}; _b = _a
    def _a(V, F, m, uv=None, L=None, ang=42, dehors=False):
        _b(V, F, m, uv, L, ang, dehors); f = sys._getframe(1); n = []
        while f and len(n) < 3: n.append(f.f_code.co_name if f.f_code.co_name != '<module>' else f'l{f.f_lineno}'); f = f.f_back
        k = f'{G.cur} '+'<'.join(n); QUI[k] = QUI.get(k, 0)+len(G.objs[G.cur][-1][1])
G.add = _a
statues.atelier()
F0 = sculpt.FIN
for n, f in (('p_roi', statues.assis(1)), ('p_ange', statues.ange(0)), ('p_priant', statues.genoux), ('p_ap', statues.apotre(3))): modele(n, f, .014, 230, 46, 1)
for n, f in (('stryge_', statues.stryge), ('oiseau_', statues.oiseau), ('lion_', statues.lion), ('cornu_', statues.cornu), ('gargouille_', statues.gargouille)): modele(n, f, .012, 1500 if n[0] != 'g' else 700, 260 if n[0] != 'g' else 140, 1)
R_ = np.random.default_rng(4)
# ------------------------------------------------------------------ le vocabulaire gothique
class Og:   # un arc brisé : axe cx, naissance hs, demi-ouverture hw, centres reculés de c
    def __init__(s, cx, hs, hw, c): s.cx, s.hs, s.hw, s.c = cx, hs, hw, c
    def pts(s, off=0, n=12, zb=None):
        n = max(4, int(n*F0**.7)); R = s.hw+off+s.c; tm = math.acos(s.c/R); D = [(-s.c+R*math.cos(t), s.hs+R*math.sin(t)) for t in np.linspace(0, tm, n+1)]; D = ([(s.hw+off, zb)] if zb is not None else [])+D; return np.array([(s.cx+x, z) for x, z in D]+[(s.cx-x, z) for x, z in D[-2::-1]])
    def som(s, off=0): R = s.hw+off+s.c; return s.hs+math.sqrt(R*R-s.c**2)
    def haut(s, x, off=0): R = s.hw+off+s.c; d = abs(x-s.cx)+s.c; return s.hs+math.sqrt(max(0, R*R-d*d))
def bande(o, prof, m, n=12, zb=None): nappe([[(x, y, z) for x, z in o.pts(off, n, zb)] for off, y in prof], m)
def tore(o, off, y, r, m, n=12, zb=None, seg=6): tube([(x, y, z) for x, z in o.pts(off, n, zb)], r, m, seg)
def plein(o, y, m, z0, off=0, n=10, rang=8):   # l'arc plein
    X = np.linspace(-1, 1, max(9, int(17*F0)))*(o.hw+off)*.9999; nappe([[(o.cx+x, y, z0+(max(z0+.001, o.haut(o.cx+x, off))-z0)*k/rang) for x in X] for k in range(rang+1)], m, vers=(0, -1, 0))
def mur(x0, x1, z0, z1, y, m='mur', n=(0, -1, 0)): nx, nz = max(1, round((x1-x0)/1.4)), max(1, round((z1-z0)/1.4)); nappe([[(x, y, z) for x in np.linspace(x0, x1, nx+1)] for z in np.linspace(z0, z1, nz+1)], m, vers=n)
def perce(x0, x1, z0, z1, y, arcs, m='mur'):   # un mur percé d'arcs : [(arc, écart, pied)]
    X = set(np.linspace(x0, x1, max(2, round((x1-x0)/1.1)+1)))
    for o, off, zb in arcs: X = {x for x in X if not o.cx-o.hw-off-.05 < x < o.cx+o.hw+off+.05} | set((o.cx+np.linspace(-1, 1, max(9, int(21*F0)))*(o.hw+off)).round(5))
    X = sorted({x for x in X if x0+.004 < x < x1-.004} | {x0, x1})
    for a, b in zip(X, X[1:]):
        h = lambda x: next(((o.haut(x, off), zb) for o, off, zb in arcs if o.cx-o.hw-off-1e-4 <= (a+b)/2 <= o.cx+o.hw+off+1e-4), (None, None)); (ha, zb), (hb, _) = h(a), h(b); nz = max(2, round((z1-z0)/1.6))
        if ha is None: nappe([[(a, y, z), (b, y, z)] for z in np.linspace(z0, z1, nz+1)], m, vers=(0, -1, 0))
        else:
            if zb > z0+.01: nappe([[(a, y, z), (b, y, z)] for z in np.linspace(z0, zb, max(2, round((zb-z0)/1.6)+1))], m, vers=(0, -1, 0))
            nappe([[(a, y, ha+(z1-ha)*k/nz), (b, y, hb+(z1-hb)*k/nz)] for k in range(nz+1)], m, vers=(0, -1, 0))
def col(x, y, z0, z1, r, m='taille', seg=8, chap=1):
    h = z1-z0; k = min(r*3.4, h*.16); P = [(r*1.75, 0), (r*1.75, r*.5), (r*1.35, r*.9), (r*1.45, r*1.3), (r, r*1.7), (r, h-k), (r*1.2, h-k*.92), (r*1.12, h-k*.75), (r*1.75, h-k*.22), (r*1.95, h-k*.18), (r*1.95, h)] if not LEGER else [(r*1.7, 0), (r, r*1.6), (r, h-k), (r*1.9, h-k*.2), (r*1.9, h)]
    lathe(x, y, z0, P, m, seg, L=3.2 if LEGER else 2.4)
    if chap and not LEGER: [boule(x+r*1.75*math.cos(a), y+r*1.75*math.sin(a), z1-k*.42, r*.42, m, (1, 1, 1.2), 5, 3) for a in np.arange(pi/4-pi, pi/4, pi/2)]
def crochet(x, y, z, d, e, m='sculpte'):   # la feuille recourbée qui grimpe le long des arêtes
    d = np.asarray(d, float); p = np.array([x, y, z]); tube([p, p+d*e*.7+[0, 0, e*.35], p+d*e*1.05+[0, 0, e*.85]], [e*.26, e*.24, e*.10], m, 5 if e > .2 else 4); boule(*(p+d*e*.95+[0, 0, e*.66]), e*.50, m, (1, 1, .72), 6 if not LEGER else 5, 4 if not LEGER else 3); LEGER or e < .19 or boule(*(p+d*e*1.30+[0, 0, e*.38]), e*.27, m, nu=5, nv=3)
def balustrade(x0, x1, y, z, h=1.05, pas=.46, m='taille'):
    n = max(1, round((x1-x0)/pas/(1.7 if LEGER else 1))); X = np.linspace(x0, x1, n+1); bx(x0, x1, y-.11, y+.11, z, z+.13, m, .02, L=4); bx(x0, x1, y-.13, y+.13, z+h-.15, z+h, m, .035, L=4)
    for i, x in enumerate(X): lathe(x, y, z+.12, [(.062, 0), (.04, .06), (.04, h-.52), (.066, h-.44), (.05, h-.40)], m, 6)
    for a, b in zip(X, X[1:]): o = Og((a+b)/2, z+h-.40, (b-a)/2, .06); tore(o, 0, y, .038, m, 4, None, 5)
def dais(x, y, z, r, m='sculpte', rz=0):   # le petit dais d'architecture au-dessus d'une statue
    with G.at(x, y, z, rz=rz):
        lathe(0, 0, 0, [(r*.75, 0), (r, .03), (r, r*.42), (r*.82, r*.5), (r*.5, r*.62), (r*.42, r*1.15), (0, r*1.7)], m, 8)
        for a in np.linspace(-pi, 0, 5): X, Y_ = r*.96*math.cos(a), r*.96*math.sin(a); lathe(X, Y_, r*.12, [(r*.17, 0), (r*.17, r*.42), (0, r*.95)], m, 5); boule(X, Y_, -.0, r*.12, m, nu=5, nv=3)
def console(x, y, z, r, m='sculpte', rz=0):
    with G.at(x, y, z, rz=rz): lathe(0, 0, 0, [(r*.25, -r*1.5), (r*.55, -r*1.1), (r*.8, -r*.35), (r*1.05, -r*.25), (r*1.05, 0)], m, 8); boule(0, -r*.62, -r*.85, r*.42, m, (1, 1, 1.05), 9, 6); [boule(q*r*.5, -r*.35, -r*.75, r*.24, m, nu=6, nv=4) for q in (-1, 1)]
def bandeau(coins, z, prof, m='taille'): corniche(coins, [(s, z+h) for s, h in prof], m, L=1.2)
PB = [(0, 0), (.10, .02), (.16, .10), (.12, .16), (.30, .30), (.36, .32), (.36, .44), (0, .56)]
CT = [-19.05, -6.9, 6.9, 19.05]   # les quatre contreforts
def feuilles(x0, x1, y, z, e=.20, pas=.36): [crochet(x, y, z, (0, -1, 0), e) for x in np.arange(x0+pas/2, x1, pas*(1 if not LEGER else 1.6))]
def cercle(R, y, r, m='sculpte', n=64, seg=7, x=0, z=0): n = int(n*F0**.6); tube([(x+R*math.cos(t), y, z+R*math.sin(t)) for t in np.linspace(0, 2*pi, n+1)], r, m, seg)
# ------------------------------------------------------------------ les vitraux et leurs fenêtres
Lf = (lambda a, b: b if LEGER else a)
def dans(nom): return type('D', (), {'__enter__': lambda s: (setattr(s, 'c', G.cur), G.objet(nom)), '__exit__': lambda s, *a: setattr(G, 'cur', s.c)})()
def vitre(o, zb, y, nom, k=0):   # le verre d'une lancette : panneaux de couleur sertis, bordure rouge
    with dans(nom):
        plein(o, y+.03, 'noir', zb); H_ = o.som()-.1; w = o.hw-.05; n = max(2, round((o.hs-zb)/Lf(.7, 1.9))); Z = np.linspace(zb+.04, o.hs, n+1)
        for i, (a, b) in enumerate(zip(Z, Z[1:])):
            for x0, x1, c in ((-w, -w*.72, 'v1'), (w*.72, w, 'v1'), (-w*.69, 0, ('v0', 'v5', 'v4')[(i+k) % 3]), (0, w*.69, ('v5', 'v0', 'v0')[(i+k) % 3])): nappe([[(o.cx+x0, y, z), (o.cx+x1-.012, y, z)] for z in (a+.015, b-.015)], c, vers=(0, -1, 0))
            if not LEGER:   # le médaillon : son filet d'or, son fond, la petite scène
                for q, (r1, r0, c) in enumerate(((1, .84, 'v2'), (.80, .34, ('v1', 'v3', 'v1', 'v5')[(i+k) % 4]), (.30, .02, ('v7', 'v2')[(i+k) % 2]))): nappe([[(o.cx+r*w*.52*math.cos(t), y-.004, (a+b)/2+r*min(w*.52, (b-a)*.44)*math.sin(t)) for t in np.linspace(0, 2*pi, 11)] for r in (r1, r0)], c, vers=(0, -1, 0))
        plein(Og(o.cx, o.hs, o.hw-.06, o.c), y, 'v0', o.hs, 0, rang=2)
def rosette(x, z, R, y, nom, n=6):   # le petit cercle à lobes au-dessus des lancettes
    cercle(R, y, R*.13, x=x, z=z, n=Lf(30, 22), seg=6); [cercle(R*.30, y+.02, R*.07, x=x+R*.55*math.cos(a), z=z+R*.55*math.sin(a), n=11, seg=4) for a in np.arange(n)*2*pi/n+pi/2] if not LEGER else 0
    with dans(nom): nappe([[(x+r*math.cos(t), y+.06, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, 13)] for r in (R, R*.5, .01)], 'v1', vers=(0, -1, 0))
def fenetre(cx, zb, hs, hw, c, nom, y=0, prof=.62, k=0, gable=0):   # la grande fenêtre : ébrasement mouluré, deux lancettes, une rosette, le gâble et ses crochets
    o = Og(cx, hs, hw, c); bande(o, [(.30, y), (.26, y+.10), (.12, y+.14), (.10, y+prof*.5), (0, y+prof*.58), (0, y+prof)], 'taille', 10, zb)
    for off, dy, r in ((.30, -.03, .08), (.11, .16, .06)): tore(o, off, y+dy, r, 'sculpte', 10, zb+.05, 6)
    Y = y+prof-.10; R = hw*.42; zr = o.som()-R*1.75; L_ = [Og(cx+s*hw/2, min(hs, zr-R*1.35)-.1, hw/2-.07, .28) for s in (-1, 1)]; plein(o, Y+.06, 'abri', L_[0].hs-.0)
    for i, l in enumerate(L_): tore(l, .02, Y, .055, 'sculpte', 5, zb, 4); vitre(l, zb, Y+.02, nom, k+i)
    col(cx, Y-.02, zb, L_[0].hs, .07, seg=7); rosette(cx, zr, R, Y, nom, 5); nappe([[(cx-hw-.3, y-e, z), (cx+hw+.3, y-e, z)] for e, z in ((0, zb-.32), (.16, zb-.22), (.16, zb-.12), (-prof, zb+.05))], 'taille')
    if gable:
        za = o.som(.3)-.35; zt = o.som()+gable; xb = hw+.75; zs = hs+.15
        for s in (-1, 1): nappe([[(cx+s*xb*(1-t), y-e, zs+(zt-zs)*t+h) for t in np.linspace(0, 1, 5)] for e, h in ((0, -.12), (.13, -.08), (.18, .06), (.08, .13), (-.25, .13))], 'taille', vers=(s*.6, -.6, .6)); [crochet(cx+s*xb*(1-t), y-.06, zs+(zt-zs)*t+.1, (s*.7, -.25, .3), .22) for t in np.linspace(.08, .9, Lf(8, 5))]
        lathe(cx, y-.02, zt+.05, [(.07, 0), (.07, .3), (.17, .38), (.12, .48), (.05, .55), (.05, .75), (.11, .84), (0, 1.0)], 'sculpte', 8); n = 9
        nappe([[(cx+xb*x, y-.0, zz(x)) for x in np.linspace(-1, 1, 2*n+1)] for zz in (lambda x: min(o.haut(cx+xb*x, .3) if abs(xb*x) < hw+.3 else zs, zs+(zt-zs)*(1-abs(x))), lambda x: zs+(zt-zs)*(1-abs(x)))], 'taille', vers=(0, -1, 0)); cercle(.26, y-.03, .05, x=cx, z=zt-1.05, n=16, seg=5)
    return o
def rosace(z0, R, y, nom, m='sculpte'):
    f = R/5.6; P = lambda r, a: (r*f*math.cos(a), y, z0+r*f*math.sin(a)); n1 = Lf(9, 6)
    for r, e in ((5.45, .13), (5.2, .08), (3.0, .10), (.72, .10)): cercle(r*f, y, e*f, z=z0, n=72 if r > 2 else 28)
    for i in range(12): a = i*pi/6; tube([P(.78, a), P(.92, a), P(2.15, a), P(2.3, a)], [.11*f, .065*f, .065*f, .11*f], m, 6); tube([P(2.3+.48*math.sin(pi*v)**.7, a+pi/6*v) for v in np.linspace(0, 1, n1)], .062*f, m, 6); cercle(.18*f, y, .04*f, x=2.74*f*math.cos(a), z=z0+2.74*f*math.sin(a), n=14, seg=5)
    for i in range(24): a = i*pi/12+pi/24; tube([P(3.08, a), P(3.2, a), P(4.45, a), P(4.58, a)], [.10*f, .06*f, .06*f, .10*f], m, 6); tube([P(4.58+.36*math.sin(pi*v)**.7, a+pi/12*v) for v in np.linspace(0, 1, n1)], .058*f, m, 6); cercle(.20*f, y, .04*f, x=4.98*f*math.cos(a+0), z=z0+4.98*f*math.sin(a), n=14, seg=5)
    with dans(nom):
        def sec(r0, r1, a0, a1, c): g = .012; nappe([[(r*f*math.cos(a), y+.10, z0+r*f*math.sin(a)) for a in np.linspace(a0+g/max(r, .3), a1-g/max(r, .3), 3)] for r in (r0+g, r1-g)], c, vers=(0, -1, 0))
        for n, off, L_ in ((12, 0, ((.05, .70, 1, 'v2'), (.78, 1.2, 2, 'v0 v5'), (1.2, 1.32, 1, 'v2'), (1.32, 1.95, 3, 'v1 v0 v1'), (1.95, 2.95, 2, 'v0 v4'))), (24, pi/24, ((3.08, 3.4, 2, 'v0 v1'), (3.4, 3.5, 1, 'v2'), (3.5, 4.1, 3, 'v5 v1 v5'), (4.1, 4.2, 1, 'v2'), (4.2, 4.65, 2, 'v0 v4'), (4.65, 5.4, 3, 'v0 v1 v0')))):
            for i in range(n): a = i*2*pi/n+off; q = 2*pi/n; [[sec(r0, r1, a+q*j/k, a+q*(j+1)/k, c.split()[(j+(i % 2 if k > 1 else 0)) % len(c.split())]) for j in range(k)] for r0, r1, k, c in L_]
        nappe([[(r*math.cos(t), y+.12, z0+r*math.sin(t)) for t in np.linspace(0, 2*pi, 41)] for r in (5.6*f, .01)], 'noir', vers=(0, -1, 0))
def finir(NOMS, OUT, nom, SPP, TMP, t0, fois={}, sol=True, cache=None):
    """compter, puis l'ombre douce du ciel sur chaque morceau, puis le fichier du jeu ; les objets « verre… » n'ont pas d'ombre ; cache : {morceau: fonction qui pose des voisins pour l'ombre}"""
    import pickle, time
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: (len(d['V']), len(d['T'])) for n, d in D0.items()}, 'avec les reprises', sum(len(d['T'])*fois.get(n, 1) for n, d in D0.items()), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv:
        for k, v in sorted(QUI.items(), key=lambda q: -q[1])[:26]: print(k, v)
        sys.exit()
    vu = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .6), L=np.zeros((len(D0[n]['V']), 3)))
    if LEGER:
        A = pickle.load(open(TMP, 'rb')); nom += '-l'
        for n in NOMS: vu(n) if n.startswith('verre') else copier(D0[n], A[n])
    else:
        SEUL = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if SEUL else {}
        for n in NOMS:
            if n.startswith('verre'): vu(n); continue
            if SEUL and n in VX and n not in SEUL: D0[n] = VX[n]; continue
            scene(); fond((1, 1, 1), 1.); o, D = poser(n); zs = sol[n] if isinstance(sol, dict) else 0 if sol else -1.1; ps = [([(-90, -90, zs), (90, -90, zs), (90, 190, zs), (-90, 190, zs)], [(0, 1, 2, 3)])]+((cache or {}).get(n) or [])
            for V, F in ps: me = bpy.data.meshes.new('sol'); me.from_pydata(V, [], F); q = bpy.data.objects.new('sol', me); bpy.context.scene.collection.objects.link(q)
            c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1
            c = cuire(o, SPP); D['J'] = remplir(D, c); D['J'] = np.repeat(np.clip(lisse(D, D['J'], r=.12).mean(1, keepdims=True), 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, 'lumière', np.percentile(D['J'], [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); ecrire(f'{OUT}/{nom}.bin', D0, {}); print(nom, os.path.getsize(f'{OUT}/{nom}.bin')//1024, 'Ko', round(time.time()-t0), 's')

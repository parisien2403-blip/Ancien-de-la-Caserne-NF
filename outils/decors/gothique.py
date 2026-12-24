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
        for n in NOMS:
            if n.startswith('verre'): vu(n); continue
            scene(); fond((1, 1, 1), 1.); o, D = poser(n); ps = [([(-90, -90, 0), (90, -90, 0), (90, 190, 0), (-90, 190, 0)], [(0, 1, 2, 3)])]+((cache or {}).get(n) or [])
            for V, F in ps: me = bpy.data.meshes.new('sol'); me.from_pydata(V, [], F); q = bpy.data.objects.new('sol', me); bpy.context.scene.collection.objects.link(q)
            c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1
            c = cuire(o, SPP); D['J'] = remplir(D, c); D['J'] = np.repeat(np.clip(lisse(D, D['J'], r=.12).mean(1, keepdims=True), 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, 'lumière', np.percentile(D['J'], [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); ecrire(f'{OUT}/{nom}.bin', D0, {}); print(nom, os.path.getsize(f'{OUT}/{nom}.bin')//1024, 'Ko', round(time.time()-t0), 's')

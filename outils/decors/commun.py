# L'en-tête commun des ateliers (Champs-Élysées et suite) : matières, moulures, finition ; à lire avec exec(open(.../commun.py).read())
import os, sys, pickle, time, math, numpy as np; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
import heros; from heros import *; from glaise import Glaise, reduire
PI_ = dict(tex='taille', ech=1.6); N = lambda n: n+('_l' if LOIN else ''); F_ = lambda a, b: a if not LOIN and not MOB else b; F3 = lambda a, b, c: c if LOIN else b if MOB else a
CP = {}; LAMPES = {}
import hashlib, inspect; _HH = open(ICI+'/heros.py').read()+open(ICI+'/glaise.py').read()
def _terre(nom, boite, pas, nf, f, m, nf_t):   # la glaise est longue à modeler : on la garde d'une fois sur l'autre tant que la recette ne change pas
    d = os.environ.get('TMPDIR', '/tmp')+'/terres'; os.makedirs(d, exist_ok=True); c = d+'/'+nom+'_'+hashlib.md5((_HH+inspect.getsource(f)+repr((boite, pas))).encode()).hexdigest()[:12]+'.pkl'
    if os.path.exists(c): CP[nom] = pickle.load(open(c, 'rb')); return
    G.objs['_'] = []; o = G.cur; G.cur = '_'; st, G.st = G.st, []; heros.peau(nom, boite, pas, 200, f, m, 80, CP); G.objs.pop('_'); G.cur, G.st = o, st; pickle.dump(CP[nom], open(c, 'wb'))
def _reduit(nom, i, V, F, k):
    c = os.environ.get('TMPDIR', '/tmp')+f'/terres/r_{nom}_{i}_{k}_'+hashlib.md5(V[::max(1, len(V)//997)].tobytes()).hexdigest()[:10]+'.pkl'
    if os.path.exists(c): return pickle.load(open(c, 'rb'))
    r = reduire(V, F, k); pickle.dump(r, open(c, 'wb')); return r
def statue(nom, boite, pas, nf, f, m, nf_t=900, x=0, y=0, z=0, h=1., rz=0, mir=1, ec=1., ang=62):   # une statue de glaise, posée à sa place ; ec : aplatie (bas-relief)
    if nom not in CP: _terre(nom, boite, pas, nf, f, m, nf_t)
    for i, (V, F) in enumerate(CP[nom]):
        cle = (nom, i, LOIN, MOB, nf)
        if cle not in CP: CP[cle] = _reduit(nom, i, V, F, max(40, int((nf_t if i else nf)*F3(1, .34, .10))))
        V, F = CP[cle]; V = V*[mir*h, ec*h, h]
        with G.at(x, y, z, rz=rz): G.add(V, [F if mir > 0 else F[:, ::-1]], m, L=99, ang=ang)
def arcade(cx, w, hs, n, zb=None): A = [(cx+w*math.cos(t), hs+w*math.sin(t)) for t in np.linspace(0, pi, n)]; return A if zb is None else [(cx+w, zb)]+A+[(cx-w, zb)]
def mur_arc(x0, x1, z0, z1, cx, w, hs, m, prof=.55, zb=None, n=(25, 13, 9), L=1.6):   # un pan de mur percé d'une baie en plein cintre, et son ébrasement
    zb = z0 if zb is None else zb; A = arcade(cx, w, hs, F3(*n)); g = lambda a, b, c, d: b > a+.001 and d > c+.001 and nappe([[(a, 0, z), (b, 0, z)] for z in (c, d)], m, vers=(0, -1, 0), L=L); g(x0, cx-w, z0, z1); g(cx+w, x1, z0, z1); g(cx-w, cx+w, z0, zb)
    nappe([[(x, 0, z) for x, z in A], [(x, 0, z1) for x, z in A]], m, vers=(0, -1, 0), L=L); C = arcade(cx, w, hs, F3(*n), zb)
    if prof:
        for (a, b), (c, d) in zip(C, C[1:]): nappe([[(a, 0, b), (c, 0, d)], [(a, prof, b), (c, prof, d)]], m, vers=(cx-(a+c)/2, 0, hs-(b+d)/2 if (b+d)/2 > hs else 0), L=L)
def archivolte(cx, w, hs, zb, prof, m, n=(29, 15, 9), y=0):   # prof : [(écart, saillie)]
    P_ = arcade(cx, 1., 0, F3(*n)); nappe([[(cx+w+e, y-s, zb) for e, s in prof]]+[[(cx+(w+e)*(x-cx), y-s, hs+(w+e)*z) for e, s in prof] for x, z in P_]+[[(cx-w-e, y-s, zb) for e, s in prof]], m, vers=(0, -1, 0), L=9)
def moulure(x0, x1, prof, m, bouts=True, L=1.6): nappe([[(x, -s, z) for x in np.linspace(x0, x1, max(2, int((x1-x0)/L)+1))] for s, z in prof], m, vers=(0, -1, 0), L=9); bouts and [G.add([(x, 0, prof[0][1])]+[(x, -s, z) for s, z in prof]+[(x, 0, prof[-1][1])], [np.arange(len(prof)+2)[None] if x == x0 else np.arange(len(prof)+2)[::-1][None]], m, L=9) for x in (x0, x1)]
def tour(coins, prof, m, L=2.):   # une moulure qui fait le tour d'un bâtiment (coins dans le sens inverse des aiguilles) ; les angles sortants sont coupés d'onglet
    Q = np.asarray(coins, float); K = len(Q)
    for i in range(K):
        a, b = Q[i], Q[(i+1) % K]; l = np.linalg.norm(b-a); d = (b-a)/l; n = np.array([d[1], -d[0]]); u = np.linspace(0, 1, max(2, int(l/L)+1)); nappe([[(*(a+d*(-s_+(l+2*s_)*x)+n*s_), z) for x in u] for s_, z in prof], m, vers=(n[0], n[1], 0), L=9)
RECT = lambda a, b, cx=0, cy=0: [(cx-a, cy-b), (cx+a, cy-b), (cx+a, cy+b), (cx-a, cy+b)]
def rosace(x, z, r, y, m, n=8):   # la rose des caissons
    boule(x, y-r*.22, z, r*.24, m, (1, .8, 1), F3(7, 5, 4), F3(5, 3, 2)); LOIN or [boule(x+r*.60*math.cos(a), y-r*.10, z+r*.60*math.sin(a), r*.30, m, (1, .55, 1), F3(6, 5, 4), F3(4, 3, 2)) for a in np.arange(n)*2*pi/n]
def palmette(x, y, z, h, m, rz=0):
    with G.at(x, y, z, rz=rz):
        if LOIN: G.add([(-h*.36, 0, 0), (h*.36, 0, 0), (h*.40, 0, h*.55), (0, -.02, h), (-h*.40, 0, h*.55)], [np.arange(5)[None]], m, L=9); return
        for a in np.linspace(-1.25, 1.25, F_(7, 5)): l = h*(1-.30*abs(a)); lisr([(0, 0, h*.10), (l*.45*math.sin(a*.8), -.03*h, h*.12+l*.52*math.cos(a*.8)), (l*.80*math.sin(a), .02*h, h*.12+l*.86*math.cos(a))], [h*.05, h*.075, h*.035], m, 4, 2)
        boule(0, -h*.04, h*.14, h*.13, m, nu=7, nv=5); [volute(s*h*.24, -h*.02, h*.10, h*.12, s, m, .06, 'xz') for s in S2]
def finition(nom, sols={}, vu=(), voisins={}, r_l=.10, rebond=1, sol0=-.005, cible=None, clair=0, doux=0):   # peser, cuire l'ombre du ciel, écrire
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: return
    if 'apercu' in sys.argv: q = [n for n in os.environ['SEUL'].split(',')]; w, z, r0 = eval(os.environ['VUE']); heros.planche(os.environ['IMG'], q, w, 0, eval(os.environ.get('PAS', '0')), res=r0, decal=z, ncol=99, spp=12, col=None); return
    TMP = os.environ.get('TMPDIR', '/tmp')+f'/{nom}.pkl'; plein = lambda D: D.update(J=np.full((len(D['V']), 3), .6), L=np.zeros((len(D['V']), 3)))
    if MOB: A = pickle.load(open(TMP, 'rb')); [plein(D0[n]) if n.replace('_l', '') in vu else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n in vu or n.replace('_l', '') in vu: plein(D0[n]); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            bou = n.startswith('b_'); scene(); fond((1, 1, 1), .25 if bou else 1.); o, D = poser(n); [lampe(q[:3], 60*(q[3] if len(q) > 3 else 1), (1, 1, 1), .16 if len(q) < 5 else q[4]) for q in LAMPES.get(n, [(0, 1.5, 2.5)])] if bou else 0; c_ = bpy.context.scene.cycles; c_.max_bounces = 4 if bou else rebond+1; c_.diffuse_bounces = 3 if bou else rebond; z = sols.get(n, sol0); k = 200 if D['V'][:, :2].max() > 9 else 19
            for V, F in ([([(-k, -k, z), (k, -k, z), (k, k, z), (-k, k, z)], [(0, 1, 2, 3)])] if z is not None else [])+voisins.get(n, [])+([([(-1.1, 3.3, 0), (1.1, 3.3, 0), (1.1, 3.3, 3.6), (-1.1, 3.3, 3.6)], [(0, 1, 2, 3)])] if bou and n[:4] not in ('b_ss', 'b_po', 'b_me', 'b_in') else []): me = bpy.data.meshes.new('v'); me.from_pydata(V, [], F); bpy.context.scene.collection.objects.link(bpy.data.objects.new('v', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=r_l).mean(1, keepdims=True); J = (lambda q: np.clip(q, 0, .9) if not doux else doux*(1-np.exp(-q/doux)))(J*dict(b_parfum=.24, b_mode=.24, b_auto=.24, b_auto2=.24).get(n, .40)/np.median(J)) if bou else clair+(1-clair)*J; D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/{nom}{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

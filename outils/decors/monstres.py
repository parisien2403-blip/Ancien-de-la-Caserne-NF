"""(10.618) La chasse aux fantômes : vingt et une créatures inventées pour le jeu (« Paris hanté »), modelées en volumes fondus, couleurs au sommet.
   python monstres.py <dossier> [nom…]     -> un fichier par créature : en-tête JSON (pièces, os), puis positions, normales, couleurs, indices.
   Repère : x à droite de l'image, y vers le haut, z vers nous ; l'origine au sol. La 4e valeur de la couleur : ce qui luit tout seul."""
import sys, json, struct, os, numpy as np, fast_simplification as fs
from skimage.measure import marching_cubes
from multiprocessing import Pool
pi = np.pi; sin, cos = np.sin, np.cos; A = lambda *v: np.array(v, float); S2 = (-1, 1)
rg = np.random.default_rng(7); TB = rg.random((32, 32, 32))
def bru(P):
    i = np.floor(P).astype(int); f = P-i; f = f*f*(3-2*f); a = lambda x, y, z: TB[(i[..., 0]+x) % 32, (i[..., 1]+y) % 32, (i[..., 2]+z) % 32]; m = lambda u, v, t: u+(v-u)*t
    return m(m(m(a(0,0,0), a(1,0,0), f[..., 0]), m(a(0,1,0), a(1,1,0), f[..., 0]), f[..., 1]), m(m(a(0,0,1), a(1,0,1), f[..., 0]), m(a(0,1,1), a(1,1,1), f[..., 0]), f[..., 1]), f[..., 2])-.5
def R(x=0, y=0, z=0):
    cx, sx, cy, sy, cz, sz = cos(x), sin(x), cos(y), sin(y), cos(z), sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])@np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])@np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
# ——— les volumes : chacun donne (distance, boîte)
def el(c, r, rot=None):
    c, r = A(*c), A(*np.broadcast_to(r, 3))
    def f(P):
        q = P-c; q = q@rot if rot is not None else q; k0 = np.sqrt(((q/r)**2).sum(-1)); return k0*(k0-1)/(np.sqrt(((q/r**2)**2).sum(-1))+1e-9)
    return f, c-r.max(), c+r.max()
def ch(P_, r, n=6):   # un boudin qui suit une courbe
    Q = [A(*p) for p in P_]; Q = [2*Q[0]-Q[1], *Q, 2*Q[-1]-Q[-2]]; O = []; n = n if len(P_) > 2 else 1
    for i in range(1, len(Q)-2):
        a, b, c, d = Q[i-1:i+3]; O += [.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.arange(n)/n]
    O.append(Q[-2]); r = np.interp(np.linspace(0, 1, len(O)), np.linspace(0, 1, len(np.atleast_1d(r)) if np.size(r) > 1 else 2), r if np.size(r) > 1 else [r, r])
    def f(P):
        d = None
        for a, b, ra, rb in zip(O, O[1:], r, r[1:]): u = b-a; t = np.clip((P-a)@u/(u@u+1e-12), 0, 1); e = np.sqrt(((P-a-t[..., None]*u)**2).sum(-1))-(ra+(rb-ra)*t); d = e if d is None else np.minimum(d, e)
        return d
    return f, np.min(O, 0)-max(r), np.max(O, 0)+max(r)
def bo(c, h, r=.01, rot=None):
    c, h = A(*c), A(*h)
    def f(P): q = P-c; q = np.abs(q@rot if rot is not None else q)-h+r; return np.sqrt((np.maximum(q, 0)**2).sum(-1))+np.minimum(q.max(-1), 0)-r
    m = np.linalg.norm(h) if rot is not None else h; return f, c-m, c+m
def cy(c, r0, r1, h, e=.01, rot=None):   # un tronc de cône debout (r0 en bas), h : demi-hauteur
    c = A(*c)
    def f(P): q = P-c; q = q@rot if rot is not None else q; t = np.clip(q[..., 1]/h*.5+.5, 0, 1); a = np.hypot(q[..., 0], q[..., 2])-(r0+(r1-r0)*t)+e; b = np.abs(q[..., 1])-h+e; return np.hypot(np.maximum(a, 0), np.maximum(b, 0))+np.minimum(np.maximum(a, b), 0)-e
    m = np.hypot(max(r0, r1), h) if rot is not None else A(max(r0, r1), h, max(r0, r1)); return f, c-m, c+m
def to(c, r, e, rot=None):   # un anneau couché
    c = A(*c)
    def f(P): q = P-c; q = q@rot if rot is not None else q; return np.hypot(np.hypot(q[..., 0], q[..., 2])-r, q[..., 1])-e
    return f, c-r-e, c+r+e
def uni(k, D):
    d = D[0]
    for e in D[1:]: h = np.maximum(k-np.abs(d-e), 0)/k; d = np.minimum(d, e)-h*h*k*.25
    return d
hx = lambda c: np.array([int(c[i:i+2], 16)/255 for i in (1, 3, 5)])
class Bete:
    def __init__(s, **o): s.o = o; s.P = []; s.F = []; s.g = 'corps'; s.os = {'corps': [0, 0, 0]}; s.E = []; s.X = []
    def os_(s, n, p): s.g = n; s.os[n] = list(map(float, p))
    def peau(s, V, c, k=.05, creux=(), cg='#3a0a18', rel=None, pas=.013, tri=2600, tache=None, lum=0, kc=.012, haut=None):
        """une peau : des volumes fondus d'une même couleur ; creux : ce qu'on y creuse (couleur cg) ; haut : (couleur, y0, y1) un dégradé"""
        lo = np.min([v[1] for v in V], 0)-k-.03; hi = np.max([v[2] for v in V], 0)+k+.03; n = np.ceil((hi-lo)/pas).astype(int)+1
        def f(P):
            d = uni(k, [v[0](P) for v in V])
            if rel is not None: d = d-rel(P)
            for q in creux: e = -q[0](P); h = np.maximum(kc-np.abs(d-e), 0)/kc; d = np.maximum(d, e)+h*h*kc*.25
            return d
        G = np.stack(np.meshgrid(*[lo[i]+np.arange(n[i])*pas for i in range(3)], indexing='ij'), -1).astype('f4'); D = f(G); T, F, _, _ = marching_cubes(D, 0, spacing=(pas,)*3); T = T+lo
        if len(F) > tri: T, F = fs.simplify(T.astype('f4'), F.astype('i4'), 1-tri/len(F)); T = T.astype(float)
        e = 2e-3; N = np.stack([f(T+np.eye(3)[i]*e)-f(T-np.eye(3)[i]*e) for i in range(3)], -1); N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-9; fn = np.cross(T[F[:, 1]]-T[F[:, 0]], T[F[:, 2]]-T[F[:, 0]])
        if (fn*N[F].mean(1)).sum() < 0: F = F[:, ::-1]
        C = np.tile(hx(c), (len(T), 1))
        if haut: t = np.clip((T[:, 1]-haut[1])/(haut[2]-haut[1]), 0, 1)[:, None]; C = C*(1-t)+hx(haut[0])*t
        if tache: q = np.clip((bru(T*tache[1])-tache[2])*9, 0, 1)[:, None]*tache[3]; C = C*(1-q)+hx(tache[0])*q
        for q in creux: d = q[0](T-N*0); w = (d < .006)[:, None]; C = np.where(w, hx(cg), C)
        s.X += [q[0] for q in creux]; s.P.append([s.g, T, N, C, np.full(len(T), float(lum)), F]); s.F.append(f); return f
    def yeux(s, L, blanc='#fff6d8', pup='#120a1c', lum=.8, fente=False, vers=(0, 0)):   # (x, y, z, r) ; vers : où il regarde
        s.E += [A(*e[:3]) for e in L]
        for i, (x, y, z, r) in enumerate(L):
            s._boule((x, y, z), r, blanc, 1 if pup is None else lum)
            if pup is None: continue
            d = A(vers[0]+(-x*.35 if abs(x) < .3 else 0), vers[1], 1); d /= np.linalg.norm(d); s._boule(A(x, y, z)+d*r*.62, (r*.20, r*.50, r*.45) if fente else (r*.50, r*.50, r*.46), pup, 0); s._boule(A(x, y, z)+d*r*.98+A(-r*.20, r*.24, 0), r*.13, '#ffffff', 1)
    def _boule(s, c, r, col, lum, nu=18, nv=12):
        r = A(*np.broadcast_to(r, 3)); u, v = np.meshgrid(np.arange(nu)*2*pi/nu, np.linspace(0, pi, nv), indexing='ij'); D = np.stack([sin(v)*cos(u), cos(v), sin(v)*sin(u)], -1).reshape(-1, 3); F = [[(i*nv+j), ((i+1) % nu)*nv+j, ((i+1) % nu)*nv+j+1, i*nv+j+1] for i in range(nu) for j in range(nv-1)]; F = np.array(F); F = np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]])
        N = D/r; N /= np.linalg.norm(N, axis=1, keepdims=True); s.P.append([s.g, D*r+A(*c), N, np.tile(hx(col), (len(D), 1)), np.full(len(D), float(lum)), F])
    def cone(s, a, b, r, col='#fff4d6', lum=.12, n=9):   # une dent, une griffe, une corne
        a, b = A(*a), A(*b); w = b-a; w /= np.linalg.norm(w); u = np.cross(w, [.3, .2, 1.]); u /= np.linalg.norm(u); v = np.cross(w, u); V = []; N = []
        for t, q in ((0, 1), (.55, .66), (1, .06)): V += [a+(b-a)*t+(u*cos(x)+v*sin(x))*r*q for x in np.arange(n)*2*pi/n]; N += [(u*cos(x)+v*sin(x))*(1 if t < 1 else .4)+(w if t == 1 else 0) for x in np.arange(n)*2*pi/n]
        F = np.array([[i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j] for i in (0, 1) for j in range(n)]); F = np.concatenate([F[:, [0, 1, 2]], F[:, [0, 2, 3]]]); V = np.array(V)
        s.P.append([s.g, V, np.array(N), np.tile(hx(col), (len(V), 1)), np.full(len(V), float(lum)), F])
    def dents(s, c, w, h, z, n, t, bas=False, r=None, col='#fff4d6', arc=1.):   # une rangée de dents le long de la gueule (ellipse w, h autour de c)
        for i in range(n):
            a = pi*(i+.7)/(n+.4); x = c[0]+w*cos(a); y = c[1]+(-1 if bas else 1)*h*sin(a)*arc; zz = z-(abs(cos(a))**2)*.10*w/.16; s.cone((x, y, zz), (x*.96+c[0]*.04, y+(1 if bas else -1)*t*(1 if i % 2 else .72), zz+.004), r or w*.95/n, col)
    def fin(s, chemin, nom):
        def tout(P): return np.min([f(P) for f in s.F], 0)
        rn = np.random.default_rng(11); go = s.g
        for g, nb in [(g, 7 if g == 'corps' else 3) for g in s.os if g in ('corps', 'bg', 'bd', 'tete')]:
            L = [p for p in s.P if p[0] == g]
            if not L: continue
            V = np.concatenate([p[1] for p in L]); N = np.concatenate([p[2] for p in L]); q = (N[:, 1] < -.5) & (V[:, 1] > .32) & (N[:, 2] > -.35); V = V[q]
            for e in s.E: V = V[(np.abs(V[:, 0]-e[0]) > .10) | (V[:, 1] < e[1]-.42) | (V[:, 1] > e[1]+.30)] if len(V) else V
            for f in s.X: V = V[f(V) > .05] if len(V) else V
            if not len(V): continue
            V = V[tout(V-A(0, .11, 0)) > .025]; T = []
            for i in rn.permutation(len(V)):
                if len(T) >= nb: break
                if all(np.linalg.norm(V[i]-A(*t[:3])) > (.13 if g == 'corps' else .09) for t in T): T.append((*(V[i]+A(0, .006, 0)), rn.uniform(.05, .15)))
            if T: s.g = g; coulures(s, T, s.o.get('slime', '#b4ee5a'), .012)
        s.g = go
        H = dict(nom=nom, os=s.os, pieces=[], **s.o); B = bytearray(); T_ = np.concatenate([p[1] for p in s.P]); H['H'] = round(float(T_[:, 1].max()), 3); tri = 0
        for g in s.os:
            L = [p for p in s.P if p[0] == g]
            if not L: continue
            V = np.concatenate([p[1] for p in L]); N = np.concatenate([p[2] for p in L]); C = np.concatenate([p[3] for p in L]); E = np.concatenate([p[4] for p in L]); k = 0; F = []
            for p in L: F.append(p[5]+k); k += len(p[1])
            F = np.concatenate(F); oc = np.ones(len(V))
            for d, w in ((.035, .34), (.09, .30), (.2, .24)): oc -= w*np.clip(1-tout(V+N*d)/d, 0, 1.3)
            C = C*np.maximum(.30+.70*oc, .42)[:, None]*(.86+.14*np.clip(N[:, 1:2]+.4, 0, 1)); V = V-A(*s.os[g]); mn, mx = V.min(0), V.max(0); e = np.maximum(mx-mn, 1e-6)
            while len(B) % 4: B.append(0)
            H['pieces'].append(dict(g=g, o=len(B), n=len(V), i=F.size, p0=mn.round(5).tolist(), pe=e.round(5).tolist())); tri += len(F)
            B += np.c_[(V-mn)/e*65535+.5, np.zeros(len(V))].astype('<u2').tobytes()+np.c_[np.round(N*127), np.zeros(len(V))].astype('i1').tobytes()+(np.c_[C, E].clip(0, 1)*255+.5).astype('u1').tobytes()+F.astype('<u2').ravel().tobytes()
        while len(B) % 4: B.append(0)
        j = json.dumps(H, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); open(f'{chemin}/{nom}.bin', 'wb').write(struct.pack('<I', len(j))+j+B); print(nom, 'triangles', tri, 'H', H['H'], len(B)//1024, 'Ko', flush=True)
def coulures(b, L, c='#b8f05a', r=.016):   # le slime qui goutte : (x, y, z, longueur)
    V = []
    for x, y, z, l in L: V += [el((x, y, z), (r*2.1, r*1.0, r*1.5)), ch([(x, y, z), (x, y-l*.6, z), (x, y-l, z)], [r*.85, r*.42, r*.40], 3), el((x, y-l, z), (r*.80, r*1.2, r*.80))]
    b.peau(V, c, .018, tri=140*len(L), pas=.009, lum=.45)
def bras(b, q, ep, co, ma, r, c, doigt='', nd=4, gr=.035, k=.03, main=.075, **o):   # un bras : épaule, coude, main et ses doigts ; q = -1 ou 1
    b.os_('bg' if q < 0 else 'bd', (q*ep[0], ep[1], ep[2])); X = lambda p: (q*p[0], p[1], p[2]); m = A(*X(ma)); d = m-A(*X(co)); d /= np.linalg.norm(d); u = np.cross(d, [0, 0, 1.]); u /= np.linalg.norm(u)+1e-9
    V = [ch([X(ep), X(co), X(ma)], [r*1.15, r*.85, r*.95]), el(m, main)]; B_ = []
    for i in range(nd): e = (i-(nd-1)/2)/max(1, nd-1)*1.7; w = d*cos(e)+u*sin(e)+A(0, 0, .25); w /= np.linalg.norm(w); p = m+w*(main+gr*2.0); V.append(ch([m+w*main*.4, m+w*(main+gr), p+A(0, -.012, .02)], [gr*.62, gr*.55, gr*.42], 3)); B_.append((p, w))
    b.peau(V, c, k, tri=1100, **o)
    if doigt: [b.cone(p+w*gr*.1, p+w*gr*1.7+A(0, -.012, .018), gr*.40, doigt) for p, w in B_]
    b.g = 'corps'
def queue(cx, y0, y1, r, n=5, z=0.):   # la traîne d'un fantôme : un voile qui finit en pointes
    V = [ch([(cx, y0, z), (cx, (y0+y1)/2, z), (cx, y1+.22, z-.03)], [r, r*1.02, r*.92])]
    for i in range(n): a = 2*pi*(i+.25)/n; V.append(ch([(cx+r*.62*cos(a), y1+.34, z+r*.62*sin(a)), (cx+r*.86*cos(a), y1+.16, z+r*.8*sin(a)), (cx+r*1.0*cos(a)+.05*sin(a*2), y1+.02*(i % 2), z+r*.9*sin(a))], [r*.42, r*.30, .018]))
    return V
# ——— la troupe
def popcorn():   # Mademoiselle Popcorn : elle vend toujours le dernier cornet de 1952
    b = Bete(t='fant', lueur='#ffe04a'); pa = '#efe0c8'; ch0 = '#e6dcc6'; bl = '#fbf5e2'
    pli = lambda P: (.013*sin(np.arctan2(P[..., 2], P[..., 0])*15+2*sin(P[..., 1]*5))+.006*sin(np.arctan2(P[..., 2], P[..., 0])*31))*np.clip((.98-P[..., 1])*3, 0, 1)
    b.peau([*queue(0, .92, .02, .30, 9), el((0, .72, .02), (.33, .26, .28)), el((0, 1.00, .01), (.235, .16, .19)), el((0, 1.20, .02), (.255, .19, .20)), *[el((q*.10, 1.20, .12), (.125, .115, .11)) for q in S2], ch([(-.21, 1.36, 0), (.21, 1.36, 0)], [.10, .10])], ch0, .07, rel=pli, tri=5200, haut=('#f6ecd2', .2, 1.3))
    b.peau([el((0, .66, .155), (.255, .36, .185)), el((0, 1.05, .10), (.165, .20, .155)), el((0, 1.17, .145), (.15, .12, .11))], bl, .05, rel=lambda P: pli(P)*.8+.003*bru(P*20), tri=1700)
    b.peau([to((0, .975, .02), .238, .026), *[el((q*.11, 1.0, -.235), (.10, .062, .035), R(z=q*.35)) for q in S2], *[ch([(q*.03, .98, -.235), (q*.12, .80, -.29), (q*.20, .62, -.27), (q*.30, .52, -.32)], [.026, .034, .036, .012]) for q in S2]], bl, .015, tri=1600, rel=lambda P: .003*sin(P[..., 1]*90))
    b.peau([ch([(q*.02, 1.375, .150), (q*.085, 1.43, .115), (q*.115, 1.485, .02)], [.026, .040, .030]) for q in S2]+[el((q*.065, 1.385, .150), (.055, .038, .018), R(z=q*.8)) for q in S2], bl, .012, tri=900, pas=.010); [b._boule((0, y, z), .013, '#c8a878', .1, 10, 7) for y, z in ((1.335, .185), (1.27, .232))]
    b.peau([ch([(0, 1.36, .0), (0, 1.52, .03)], [.085, .075]), el((0, 1.68, .03), (.165, .185, .160)), el((0, 1.575, .065), (.145, .100, .125)), *[el((q*.095, 1.640, .125), (.062, .055, .050)) for q in S2], el((0, 1.525, .125), (.060, .042, .045)), el((0, 1.665, .200), (.031, .030, .036)), *[el((q*.026, 1.655, .185), (.020, .018, .022)) for q in S2], ch([(0, 1.74, .180), (0, 1.69, .195)], [.016, .022]), *[ch([(q*.028, 1.755, .180), (q*.075, 1.775, .168), (q*.125, 1.745, .125)], [.014, .019, .012]) for q in S2]], pa, .030, creux=[*[el((q*.070, 1.715, .185), (.043, .030, .040)) for q in S2], el((0, 1.592, .195), (.084, .046, .075)), el((0, 1.572, .195), (.062, .046, .075))], cg='#5a1420', tri=5200, pas=.0085, kc=.008)
    b.yeux([(q*.070, 1.714, .143, .035) for q in S2], '#fff06a', None, 1); [b._boule((q*.105, 1.640, .162), (.030, .024, .014), '#f09a80', .15) for q in S2]
    for q in S2: b.peau([ch([(q*.090, 1.622, .160), (q*.048, 1.632, .186), (0, 1.628, .193)], [.004, .0075, .0065]), ch([(q*.090, 1.622, .160), (q*.060, 1.552, .176), (0, 1.528, .184)], [.004, .008, .0095])], '#d8525a', .006, tri=500, pas=.007); b.peau([ch([(q*.030, 1.785, .186), (q*.075, 1.812, .172), (q*.125, 1.780, .125)], [.007, .010, .005])], '#9a7a4a', .004, tri=200, pas=.007)
    for i in range(7): x = (i-3)*.0225; b._boule((x, 1.612, .172-abs(x)*.30), (.0112, .0155, .008), '#ffeeb0', .25, 10, 8)
    for i in range(6): x = (i-2.5)*.0225; b._boule((x, 1.546+.0022*(i-2.5)**2, .164-abs(x)*.26), (.0100, .0110, .008), '#f4dc96', .2, 10, 8)
    b._boule((0, 1.572, .150), (.050, .020, .045), '#d85a5a', .1)
    bk = []
    for q in S2:
        for a, y, r in ((.05, 1.80, .062), (.55, 1.74, .068), (.25, 1.655, .070), (.75, 1.635, .068), (.35, 1.565, .066), (1.0, 1.545, .064), (1.25, 1.70, .072), (1.45, 1.59, .068)): c = A(q*.185*cos(a), y, -.02-.17*sin(a)+.03); bk += [ch([c+A(q*r*.75*cos(t), r*.75*sin(t), .03*sin(t*2)) for t in np.linspace(0, 5.2, 7)], [r*.55, r*.55, r*.5, r*.42, r*.32, r*.22, .008], 3)]
    b.peau([el((0, 1.76, -.03), (.172, .135, .155)), ch([(-.12, 1.835, .10), (.02, 1.865, .130), (.13, 1.83, .095), (.19, 1.76, .07), (.21, 1.70, .10)], [.030, .038, .040, .036, .012]), *bk], '#f6e6b8', .016, tri=4000, pas=.0095, rel=lambda P: .0035*sin(P[..., 0]*150+P[..., 1]*130))
    K = R(-.16, 0, .10); m = A(-.01, 1.92, -.01); f0 = lambda P: np.maximum(np.abs((P-m)@K)[..., 0]*1.0+np.maximum(0, ((P-m)@K)[..., 1])*.62-.150, np.maximum(np.abs(((P-m)@K)[..., 2])+np.maximum(0, ((P-m)@K)[..., 1])*.50-.135, np.abs(((P-m)@K)[..., 1]-.035)-.10-.05*np.cos(np.clip(((P-m)@K)[..., 0]*9, -1.5, 1.5))))*.75
    b.peau([(f0, m-.24, m+.27)], '#fbf8ee', .01, tri=1300, pas=.010); b.peau([(lambda P: np.maximum(f0(P)-.004, np.abs(((P-m)@K)[..., 1]+.012)-.008), m-.24, m+.27)], '#e0603a', .004, tri=900, pas=.008, lum=.1)
    for q in S2: b.peau([ch([(q*.16, 1.42, -.06), (q*.17, 1.43, .08), (q*.185, 1.28, .235), (q*.205, 1.05, .30), (q*.215, .88, .36)], [.020]*5)], '#7a4a28', .004, tri=500, pas=.011)
    B0 = lambda x, z, hx_, hz: bo((x, .80, .47+z), (hx_, .085, hz), .010); b.peau([B0(0, .16, .30, .012), B0(0, -.16, .30, .012), B0(-.29, 0, .012, .165), B0(.29, 0, .012, .165), bo((0, .73, .47), (.29, .012, .165), .006)], '#8f7c68', .008, tri=1500, pas=.011, tache=('#a8501c', 9, .10, .8)); b.peau([ch([(-.30, .885, .30), (.30, .885, .30), (.30, .885, .64), (-.30, .885, .64), (-.30, .885, .30)], .015, 1) if 0 else ch([(-.30, .885, .635), (.30, .885, .635)], .015), ch([(-.30, .885, .305), (.30, .885, .305)], .015), *[ch([(q*.30, .885, .30), (q*.30, .885, .64)], .015) for q in S2]], '#c4b49c', .006, tri=600, pas=.010)
    rn = np.random.default_rng(3)
    for i in range(52): x, z = rn.uniform(-.26, .26), rn.uniform(-.13, .13); y = .872+.085*(1-(x/.3)**2)*(1-(z/.17)**2)+rn.uniform(-.008, .012); r = rn.uniform(.023, .031); [b._boule((x+dx*r, y+dy*r, .47+z+dz*r), r*.72, c, .22, 6, 4) for (dx, dy, dz), c in zip(((.6, .1, 0), (-.5, .2, .4), (0, .5, -.4), (.1, .2, .6)), ('#fff2c0', '#ffe8a0', '#fff6d4', '#f4c860'))]
    for q in S2:
        b.os_('bg' if q < 0 else 'bd', (q*.27, 1.35, .01)); b.peau([ch([(q*.25, 1.36, .01), (q*.36, 1.26, .04), (q*.42, 1.18, .06)], [.105, .100, .096])], ch0, .03, tri=900, rel=lambda P: .005*sin(np.linalg.norm(P-A(q*.25, 1.36, 0), axis=-1)*70)); b.peau([to((q*.425, 1.172, .062), .083, .016, R(.0, 0, -q*.75))], bl, .01, tri=500)
    bras(b, -1, (.40, 1.20, .06), (.56, 1.12, .12), (.66, 1.40, .24), .056, pa, '', 4, .032, main=.064); b.os['bg'] = [-.27, 1.35, .01]; bras(b, 1, (.40, 1.20, .06), (.58, 1.10, .14), (.72, 1.32, .26), .056, pa, '', 5, .034, main=.060); b.os['bd'] = [.27, 1.35, .01]
    b.g = 'bg'; b.peau([ch([(-.60, 1.33, .30), (-.74, 1.52, .30)], [.017, .015])], '#5a5e66', .004, tri=200, pas=.009); K2 = R(0, 0, .64); C = A(-.84, 1.66, .30); b.peau([(lambda P: np.maximum(np.maximum(np.hypot(((P-C)@K2)[..., 0]*1.0, ((P-C)@K2)[..., 2]*1.0)-.085, -(np.hypot(((P-C)@K2)[..., 0], ((P-C)@K2)[..., 2])-.073)), np.maximum(np.abs(((P-C)@K2)[..., 1])-.14, ((P-C)@K2)[..., 2]-.02+((P-C)@K2)[..., 1]*.25)), C-.2, C+.2)], '#a8aeb8', .004, tri=900, pas=.009)
    for i in range(20): p = C+K2@A(rn.uniform(-.05, .05), rn.uniform(-.09, .12), rn.uniform(-.02, .035)); [b._boule(p+d, .016, c, .25, 6, 4) for d, c in ((A(.011, 0, .004), '#fff2c0'), (A(-.009, .008, 0), '#ffe08a'), (A(0, -.004, .012), '#fff6d4'))]
    b.os_('l0', (.95, 1.62, .22)); C3 = A(.95, 1.62, .22); K3 = R(.15, -.2, -.22); q3 = lambda P: (P-C3)@K3; co_ = lambda P: np.maximum(np.maximum(np.abs(q3(P)[..., 0]), np.abs(q3(P)[..., 2]))-(.085+.16*q3(P)[..., 1]), np.abs(q3(P)[..., 1])-.135+.012*np.abs(sin(q3(P)[..., 0]*60)))*.9; b.peau([(co_, C3-.24, C3+.24)], '#fff6e4', .004, tri=900, pas=.010, lum=.15)
    ra = lambda P: np.maximum(co_(P)-.003, .011-np.abs(((q3(P)[..., 0]+q3(P)[..., 2])/(.085+.16*q3(P)[..., 1])*3.5+3.5) % 1-.5)*.05); b.peau([(ra, C3-.24, C3+.24)], '#e2402c', .002, tri=1500, pas=.0075, lum=.12)
    for i in range(26): p = C3+K3@A(rn.uniform(-.09, .09), .145+rn.uniform(-.01, .04), rn.uniform(-.09, .09)); [b._boule(p+d, .018, c, .25, 6, 4) for d, c in ((A(.013, 0, .004), '#fff2c0'), (A(-.010, .009, 0), '#ffe08a'), (A(0, -.004, .014), '#fff6d4'))]
    b.g = 'corps'; return b
def baguette():   # Gaston la Baguette : le pain de la veille s'est levé
    b = Bete(t='solide', lueur='#ffb45a'); f = lambda P: np.maximum(0, .017-np.abs(((P[..., 1]+P[..., 0]*.55) % .27)-.135)*.42)*np.clip(P[..., 2]*9, 0, 1)*-1.5+.004*bru(P*30)
    b.peau([ch([(.02, .16, -.02), (-.04, .8, .02), (.01, 1.45, .02), (.07, 2.0, -.03)], [.13, .215, .225, .11], 8)], '#c67f32', .04, creux=[el((-.01, 1.18, .27), (.125, .085, .12), R(z=.1))], cg='#4a120e', rel=f, tri=4200, tache=('#f3d79a', 9, .06, .55), haut=('#a85f1e', 1.4, 2.1))
    b.yeux([(-.085, 1.44, .19, .068), (.105, 1.45, .185, .055)], pup='#3a1606'); b.peau([ch([(-.17, 1.55, .20), (-.08, 1.525, .25), (-.02, 1.49, .24)], [.012, .024, .016]), ch([(.17, 1.575, .19), (.10, 1.535, .24), (.045, 1.495, .24)], [.010, .022, .015])], '#6e3a12', .01, tri=500)
    b.dents((-.01, 1.18), .115, .07, .235, 6, .055); b.dents((-.01, 1.18), .105, .072, .235, 5, .05, True)
    b.peau([cy((.075, 2.075, -.03), .115, .115, .055, .015, R(z=-.14)), *[el((.09+.10*cos(a), 2.20+.02*sin(a*3), -.03+.10*sin(a)), .085) for a in np.arange(6)*pi/3], el((.10, 2.27, -.03), .11)], '#f7f3ea', .03, tri=1500, pas=.012)
    for q in S2: bras(b, q, (.20, .98, .02), (.42, .80, .06), (.50, 1.10, .20), .042, '#b8712a', main=.07); b.peau([ch([(q*.09, .24, 0), (q*.12, .10, .02), (q*.13, .05, .05)], [.055, .045, .05]), el((q*.13, .045, .10), (.065, .045, .11))], '#9a5618', .03, tri=500)
    return b
def gargouille():   # Rhumatos : trois siècles sous la gouttière, un rhume terrible
    b = Bete(t='solide', lueur='#9fd0ff'); g = '#8d8f86'; r = lambda P: .012*bru(P*17)+.005*bru(P*48); ta = ('#4f6244', 6, .10, .75)
    b.peau([el((0, .78, -.02), (.30, .34, .25)), el((0, .42, .02), (.33, .26, .27)), ch([(0, .95, 0), (0, 1.18, .08)], [.17, .15]), el((0, 1.36, .10), (.225, .20, .20)), el((0, 1.27, .26), (.15, .10, .14)), *[ch([(q*.20, .38, .05), (q*.36, .42, .24), (q*.29, .10, .22)], [.15, .13, .075]) for q in S2], *[el((q*.29, .06, .32), (.10, .06, .15)) for q in S2], ch([(0, .35, -.22), (.10, .16, -.42), (.38, .10, -.40), (.52, .28, -.30)], [.09, .06, .045, .02])], g, .07, creux=[el((0, 1.235, .40), (.115, .055, .10))], cg='#2a2230', rel=r, tri=5200, tache=ta)
    b.peau([ch([(q*.05, 1.47, .29), (q*.13, 1.475, .25), (q*.20, 1.53, .16)], [.032, .036, .02]) for q in S2]+[ch([(q*.17, 1.42, .03), (q*.31, 1.50, -.02), (q*.40, 1.64, -.05)], [.06, .045, .012]) for q in S2]+[el((0, 1.325, .41), (.055, .045, .045))], g, .03, rel=r, tri=1700, tache=ta)
    for q in S2: b.cone((q*.12, 1.50, .06), (q*.17, 1.74, -.03), .050, '#5f625c', 0); b.cone((q*.075, 1.20, .385), (q*.078, 1.30, .41), .020); b.cone((q*.03, 1.255, .39), (q*.03, 1.205, .40), .014)
    b.yeux([(-.088, 1.415, .245, .050), (.088, 1.415, .245, .050)], '#ffe07a', '#5a1408', .9, True); b._boule((.02, 1.235, .445), (.022, .045, .022), '#8fe08a', .35); b._boule((.02, 1.29, .438), (.012, .03, .012), '#8fe08a', .35)
    b.peau([to((0, 1.10, .06), .175, .05, R(.2)), ch([(.12, 1.07, .20), (.15, .92, .27), (.13, .74, .30)], [.055, .05, .055])], '#c22a34', .03, tri=1300, rel=lambda P: .004*sin(P[..., 1]*160))
    for q in S2:
        b.os_('ag' if q < 0 else 'ad', (q*.16, .98, -.20)); W = lambda x, y: (q*x, y, -.24-.10*x)
        b.peau([ch([W(.14, .96), W(.45, 1.42), W(.62, 1.50)], [.045, .035, .016]), *[ch([W(.58, 1.48), W(x*.5+.27, (1.48+y)/2+.05), W(x, y)], [.022, .016, .010]) for x, y in ((.98, 1.18), (.80, .84), (.50, .70))]], g, .02, rel=r, tri=1100, tache=ta)
        b.peau([(lambda a: (lambda P: np.maximum(np.maximum(np.abs(P[..., 2]+.245+.10*np.abs(P[..., 0]))-.008, uni(.03, [np.maximum(np.maximum((P[..., 0]*q-.13), 0)*0+np.max([-(P[..., 0]*q-.14)*.95+(.92-P[..., 1])*-.2, (P[..., 1]-1.47)+np.abs(P[..., 0]*q-.60)*.62, -(P[..., 1]-.76)+np.abs(((P[..., 0]*q+.02) % .30)-.15)*-.55+.10-np.clip(.5-P[..., 0]*q, 0, 1)*.15, P[..., 0]*q-.96+np.maximum(0, 1.18-P[..., 1])*.45], 0), -9)])), -9), A(-1.0 if q < 0 else .1, .6, -.40), A(-.1 if q < 0 else 1.0, 1.55, -.22)))(0)], '#6f7268', .02, tri=900, pas=.011, tache=ta); b.g = 'corps'
        bras(b, q, (.27, .92, .06), (.43, .74, .20), (.33, .62, .40), .07, g, '#4a4c48', 3, .038, .04, .08, rel=r, tache=ta)
    return b
def ticket():   # Le Ticket Fou : jamais composté, jamais calmé
    b = Bete(t='fant', lueur='#fff09a'); Z = lambda P: .10*sin((P[..., 1]-.3)*3.2)
    pl = lambda x0, x1, y0, y1, e, dz=0.: ((lambda P: np.maximum(np.maximum(np.abs(P[..., 0]-(x0+x1)/2)-(x1-x0)/2, np.abs(P[..., 1]-(y0+y1)/2)-(y1-y0)/2+.012*np.abs(sin(P[..., 0]*46))*(e > .03)), np.abs(P[..., 2]-Z(P)-dz)-e)*.8), A(x0, y0, -.22), A(x1, y1, .26))
    go = [el((0, .98, .12), (.20, .15, .16))]; b.peau([pl(-.36, .36, .30, 1.95, .035)], '#f1e2a4', .01, creux=go, cg='#4a1030', tri=5200, pas=.012)
    b.peau([pl(-.335, .335, 1.655, 1.80, .012, .034)], '#6a3a1c', .005, tri=900, pas=.010); b.peau([pl(-.30, .30, .44, .475, .012, .034), pl(-.30, .12, .52, .55, .012, .034), pl(-.30, .20, .60, .63, .012, .034)], '#7a4a2a', .005, tri=700, pas=.009)
    b.peau([ch([(.20, 1.86, Zp+.045), (.27, 1.90, Zp+.045)], [.014, .014]) for Zp in (.10*sin((1.88-.3)*3.2),)], '#6a3a1c', .005, tri=100)
    z = .10*sin(1.03*3.2)+.02; b.yeux([(-.135, 1.36, z, .095), (.13, 1.38, z, .080)], pup='#4a1030'); b.peau([ch([(-.26, 1.50, z+.03), (-.14, 1.485, z+.08), (-.03, 1.43, z+.06)], [.012, .026, .016]), ch([(.25, 1.53, z+.03), (.14, 1.495, z+.07), (.04, 1.44, z+.06)], [.012, .026, .016])], '#6a3a1c', .01, tri=500)
    b.dents((0, .98), .185, .13, .115, 8, .075); b.dents((0, .98), .17, .13, .115, 7, .07, True); b.peau([ch([(0, .90, .04), (.02, .88, .20), (.05, .74, .27), (.06, .66, .26)], [.07, .075, .062, .03])], '#e0486a', .02, tri=700)
    for q in S2: bras(b, q, (.34, 1.05, .07), (.60, .92, .12), (.66, 1.26, .24), .036, '#e8d48a', '#6a3a1c', main=.068)
    return b
def reverbere():   # Dame Réverbère : elle s'allume toute seule, et elle marche
    b = Bete(t='solide', lueur='#ffd97a'); v = '#24463a'; r = lambda P: .006*cos(np.arctan2(P[..., 2], P[..., 0])*10)
    b.peau([ch([(0, .30, 0), (.06, .75, 0), (-.03, 1.2, 0), (0, 1.62, 0)], [.085, .06, .055, .05]), cy((0, .34, 0), .17, .10, .13, .02), to((0, .50, 0), .10, .028), to((0, 1.52, 0), .065, .024), to((-.02, 1.12, 0), .062, .02)], v, .03, rel=r, tri=2600, haut=('#2f5a4a', .3, 1.6))
    for i in range(4): a = pi/4+i*pi/2; c, s = cos(a), sin(a); b.os_('p%d' % i, (c*.12, .28, s*.12)); b.peau([ch([(c*.10, .30, s*.10), (c*.32, .32, s*.32), (c*.36, .06, s*.36), (c*.46, .03, s*.46)], [.055, .042, .034, .022])], v, .02, tri=600)
    b.g = 'corps'; b.peau([cy((0, 1.90, 0), .165, .235, .20, .02)], '#ffd978', .01, creux=[el((0, 1.82, .225), (.10, .055, .10))], cg='#5a1c08', lum=.85, tri=1800)
    b.peau([to((0, 1.70, 0), .165, .024), to((0, 2.10, 0), .235, .026), cy((0, 2.17, 0), .27, .13, .06, .02), cy((0, 2.27, 0), .13, .07, .055, .02), el((0, 2.36, 0), .045), *[ch([(cos(a)*.170, 1.70, sin(a)*.170), (cos(a)*.240, 2.10, sin(a)*.240)], .014) for a in pi/4+np.arange(4)*pi/2]], v, .02, tri=2600, pas=.011); b.cone((0, 2.38, 0), (0, 2.56, 0), .03, v, 0)
    b.yeux([(-.085, 1.965, .185, .056), (.085, 1.965, .185, .056)], '#ffffff', '#4a1408', .9); b.peau([ch([(q*.15, 2.055, .19), (q*.09, 2.045, .235), (q*.035, 2.01, .23)], [.012, .022, .014]) for q in S2], v, .01, tri=400); b.dents((0, 1.82), .092, .045, .20, 5, .035)
    for q in S2: bras(b, q, (.05, 1.42, 0), (.36, 1.28, .05), (.46, 1.60, .16), .032, v, '#c9a04a', 3, .032, .02, .055)
    return b
def glouton():   # Glouboulga des Égouts : tout ce qui tombe dans la grille est pour lui
    b = Bete(t='solide', lueur='#c98aff'); r = lambda P: .010*bru(P*9)+.004*bru(P*26)
    go = [el((0, .72, .34), (.33, .20, .36))]; b.peau([el((0, .62, 0), (.52, .50, .44)), el((0, .24, .02), (.60, .22, .50)), el((0, 1.04, -.02), (.34, .24, .28)), *[ch([(q*.20, 1.12, .06), (q*.24, 1.32, .10)], [.12, .13]) for q in S2], *[el((q*.50, .10, .34), (.20, .09, .20)) for q in S2], *[ch([(x, .30, z), (x*1.06, .06, z*1.06)], [.12, .09]) for x, z in ((.35, .32), (-.38, .28), (-.1, .46), (.55, 0), (-.55, -.05))]], '#7a3fa0', .12, creux=go, cg='#3a0a30', rel=r, tri=6200, pas=.016, tache=('#b58ad8', 7, .16, .7), haut=('#9a5cc4', .5, 1.4))
    for s_, y, z in ((1, .885, .42),): b.dents((0, .72), .31, .18, .37, 9, .10, r=.026); b.dents((0, .72), .29, .185, .39, 8, .085, True, r=.025)
    b.peau([ch([(0, .60, .18), (.04, .58, .42), (.14, .42, .58), (.18, .24, .60)], [.13, .13, .11, .06])], '#e85a86', .03, tri=1000, rel=lambda P: .005*bru(P*40)); b.yeux([(-.235, 1.36, .17, .098), (.24, 1.37, .17, .085)], '#fff2b0', '#1c4a1c', .7, True)
    b.peau([el((q*.24, 1.425, .15), (.125, .06, .12), R(z=-q*.35)) for q in S2], '#5a2a7c', .02, tri=700)
    b.peau([bo((.02, 1.24, -.04), (.17, .018, .14), .015, R(.1, .3, .25)), *[bo((.02+x*.1, 1.262, -.04+z*.1), (.010, .02, .12), .008, R(.1, .3, .25)) for x, z in ((-1, 0), (0, 0), (1, 0))]], '#4a4e54', .01, tri=700, pas=.010)
    for x, y, z, u in ((-.42, .92, .20, .05), (.44, .86, .18, .06), (.30, .36, .46, .07), (-.36, .34, .44, .055)): b._boule((x, y, z), u, '#c9f07a', .5)
    for q in S2: bras(b, q, (.44, .74, .12), (.68, .62, .24), (.70, .92, .40), .085, '#8a4cb4', '#f2e8c0', 3, .055, .05, .11, rel=r)
    return b
def baron():   # Le Baron Sanstête : il la porte sous le bras, et elle n'arrête pas de parler
    b = Bete(t='fant', lueur='#8fd8ff'); c = '#7fb4e0'
    b.peau([*queue(0, .95, .02, .23), el((0, 1.18, 0), (.25, .28, .19)), ch([(-.22, 1.36, 0), (.22, 1.36, 0)], [.11, .11]), cy((0, 1.50, 0), .10, .085, .05, .02)], c, .06, creux=[el((0, 1.58, 0), (.065, .05, .065))], cg='#1c3a6a', tri=4200, haut=('#5a86c4', .2, 1.4))
    b.peau([el((q*.045, 1.42-.075*i, .17+.016*i), (.075, .040, .035), R(z=q*.4)) for i in range(4) for q in S2], '#f2f8ff', .015, tri=1200, pas=.010); b.peau([ch([(q*.12, 1.44, .15), (q*.15, 1.15, .20), (q*.20, .80, .22), (q*.24, .48, .20)], [.035, .045, .04, .02]) for q in S2], '#c9a04a', .01, tri=900, rel=lambda P: .004*sin(P[..., 1]*90))
    [b._boule((q*.115, y, .215), .018, '#ffe9a0', .4) for q in S2 for y in (1.28, 1.16, 1.04)]
    bras(b, -1, (.29, 1.33, .02), (.42, 1.08, .06), (.52, 1.36, .22), .058, c, '', 4, .036); bras(b, 1, (.29, 1.33, .02), (.50, 1.12, .04), (.42, .95, .22), .058, c, '', 4, .036)
    b.os_('tete', (.40, 1.12, .28)); m = A(.40, 1.18, .30); V = lambda x, y, z: tuple(m+A(x, y, z))
    b.peau([el(V(0, .02, 0), (.125, .155, .13)), el(V(0, -.09, .03), (.085, .07, .085)), el(V(0, -.005, .135), (.028, .042, .035)), *[el(V(q*.125, 0, 0), (.02, .04, .03)) for q in S2]], '#a8d0f0', .03, creux=[el(V(0, -.082, .115), (.055, .030, .05))], cg='#1c2a5a', tri=2000, pas=.009); b.yeux([(*V(-.05, .04, .105), .031), (*V(.05, .04, .105), .031)], '#fff6b0', None, 1)
    b.peau([el(V(0, .13, -.03), (.13, .085, .13)), *[ch([V(q*.135, y, -.02), V(q*.165, y, .02)], [.034, .034]) for q in S2 for y in (.05, -.02, -.09)]], '#f4f8ff', .02, tri=1500, pas=.010, rel=lambda P: .004*sin(P[..., 1]*130)); b.peau([ch([V(q*.09, .088, .115), V(q*.05, .098, .135), V(q*.02, .08, .135)], [.007, .013, .008]) for q in S2]+[ch([V(q*.005, -.048, .135), V(q*.04, -.052, .135), V(q*.075, -.025, .115)], [.012, .012, .004]) for q in S2], '#e8f0ff', .006, tri=600, pas=.007)
    b.g = 'corps'; return b
def camembert():   # Vieux-Coulant : affiné depuis 1789
    b = Bete(t='solide', lueur='#ffe98a'); r = lambda P: .007*bru(P*16)+.003*bru(P*50); rt = R(pi/2)
    b.peau([cy((0, 1.0, 0), .50, .50, .17, .06, rt)], '#f3ecd8', .03, creux=[bo((.36, 1.44, 0), (.32, .27, .4), .01, R(z=.72)), el((-.06, .84, .20), (.24, .12, .14))], cg='#f6d76a', rel=r, tri=4600, pas=.015, tache=('#c9b88a', 8, .12, .6))
    b.peau([ch([(.16, 1.24, .02), (.30, 1.16, .06), (.40, .96, .10), (.44, .60, .10), (.45, .34, .10)], [.12, .12, .10, .07, .05]), ch([(.22, 1.10, .12), (.24, .80, .20), (.23, .56, .20)], [.09, .06, .045]), el((.45, .30, .10), (.075, .10, .07)), el((.23, .50, .20), (.055, .08, .055)), el((.12, 1.32, 0), (.16, .10, .13)), el((.42, .04, .12), (.24, .04, .18))], '#f8d75a', .06, tri=2600, lum=.06)
    b.peau([el((-.06, .84, .16), (.215, .10, .035))], '#6a1c14', .01, tri=400); b.dents((-.06, .84), .22, .105, .20, 7, .07, col='#fffbe8'); b.dents((-.06, .84), .20, .105, .20, 6, .06, True, col='#fffbe8')
    b.yeux([(-.19, 1.17, .175, .085), (.05, 1.18, .175, .070)], pup='#3a2a08'); b.peau([ch([(-.32, 1.30, .17), (-.20, 1.29, .23), (-.10, 1.23, .22)], [.015, .030, .018]), ch([(.17, 1.31, .17), (.06, 1.285, .22), (-.02, 1.24, .22)], [.013, .027, .016])], '#8a9a5a', .012, tri=500)
    for i, (x, y) in enumerate(((-.40, 1.22), (-.44, .88), (-.30, .62), (-.02, 1.44))): b.peau([el((x*.94, y, .165), (.05+.008*i, .042, .022)), el((x*.94+.03, y+.03, .165), (.028, .03, .022))], '#7a9a7c', .02, tri=300, rel=lambda P: .006*bru(P*70))
    for q in S2: bras(b, q, (.44, .98, .06), (.66, .84, .12), (.70, 1.14, .24), .045, '#e8dcc0', '#7a9a7c', main=.075); b.peau([ch([(q*.18, .54, 0), (q*.20, .24, .02), (q*.20, .07, .04)], [.065, .05, .05]), el((q*.21, .05, .12), (.085, .05, .13))], '#e0d2ae', .03, tri=600, rel=r)
    return b
def dame():   # La Dame de la ligne 7 : elle attend toujours le dernier métro
    b = Bete(t='fant', lueur='#ffb0e0'); c = '#e0b8d8'
    b.peau([*queue(0, .92, .02, .26, 7), el((0, 1.12, .01), (.17, .22, .14)), ch([(-.13, 1.32, 0), (.13, 1.32, 0)], [.075, .075]), ch([(0, 1.32, 0), (0, 1.46, .01)], [.055, .05])], c, .06, tri=4600, haut=('#f2dcee', .4, 1.4), rel=lambda P: .010*sin(np.arctan2(P[..., 2], P[..., 0])*13)*np.clip((.95-P[..., 1])*2, 0, 1))
    b.peau([el((0, 1.60, .02), (.125, .155, .125)), el((0, 1.50, .06), (.075, .06, .07)), el((0, 1.585, .145), (.018, .03, .024))], '#f6e8f4', .03, creux=[el((q*.052, 1.625, .135), (.036, .040, .04)) for q in S2]+[el((0, 1.505, .13), (.026, .036, .035))], cg='#4a1c4a', tri=2400, pas=.009); b.yeux([(q*.052, 1.622, .108, .026) for q in S2], '#fff6b0', None, 1)
    ch_ = [ch([(.11*cos(a), 1.69, .11*sin(a)-.01), (.17*cos(a), 1.50, .16*sin(a)-.04), (.24*cos(a)+.03*sin(a*5), 1.22, .20*sin(a)-.10), (.30*cos(a)+.05*sin(a*4), .92+.05*sin(a*7), .22*sin(a)-.20)], [.045, .050, .038, .010]) for a in np.linspace(-pi*1.12, pi*.12, 13)]
    b.peau([el((0, 1.68, -.02), (.145, .11, .14)), *ch_], '#a47ac8', .02, tri=3000, rel=lambda P: .003*sin(np.arctan2(P[..., 2]+.05, P[..., 0])*60)); b.peau([to((0, 1.745, .0), .20, .020, R(.12, 0, .1)), cy((0, 1.775, -.01), .20, .13, .02, .012, R(.12, 0, .1)), cy((0, 1.85, -.02), .125, .115, .075, .02, R(.12, 0, .1))], '#6a4a9a', .02, tri=1500, pas=.010)
    b.peau([el((.13, 1.82, .09), .045), el((.17, 1.80, .05), .035), el((.10, 1.80, .125), .035)], '#ff7ab0', .01, tri=500, pas=.008, lum=.3)
    bras(b, -1, (.17, 1.30, .01), (.34, 1.12, .06), (.44, 1.34, .24), .038, '#f0d8ec', '#c86aa8', 4, .030, .02, .048); bras(b, 1, (.17, 1.30, .01), (.30, 1.06, .06), (.38, .92, .22), .038, '#f0d8ec', '', 4, .030, .02, .048)
    b.os_('bd', (.17, 1.30, .01)); b.peau([bo((.41, .70, .25), (.15, .10, .055), .03), ch([(.33, .80, .25), (.35, .90, .25), (.47, .90, .25), (.49, .80, .25)], .013)], '#8a3a5a', .02, tri=800, pas=.011); b._boule((.41, .77, .31), .02, '#ffe08a', .5); b.g = 'corps'; return b
def rat():   # Le Rat-Garou des Halles : à la pleine lune, il double de taille
    b = Bete(t='solide', lueur='#ff9a6a'); f = lambda P: .016*bru(P*np.array([46, 15, 46])); c = '#6a5548'
    b.peau([el((0, .92, -.02), (.29, .34, .24)), el((0, .55, 0), (.25, .24, .22)), ch([(0, 1.18, 0), (0, 1.42, .06)], [.21, .16]), *[ch([(q*.14, .48, 0), (q*.24, .32, .14), (q*.19, .10, .02)], [.13, .10, .055]) for q in S2]], c, .08, rel=f, tri=3600, tache=('#8a7460', 9, .05, .7)); b.peau([el((0, .86, .12), (.20, .30, .155))], '#c8ac90', .02, tri=900, rel=f)
    b.peau([el((0, 1.52, .06), (.185, .165, .185)), ch([(0, 1.47, .16), (0, 1.435, .38)], [.12, .062]), *[el((q*.09, 1.43, .18), (.07, .06, .10)) for q in S2]], c, .05, creux=[el((0, 1.355, .30), (.075, .055, .15))], cg='#4a0e18', rel=lambda P: .5*f(P), tri=2800, pas=.011); b.peau([ch([(0, 1.375, .12), (0, 1.315, .30)], [.075, .040])], c, .02, tri=500)
    b._boule((0, 1.465, .435), (.038, .032, .03), '#e87a8a', .1); [b.cone((q*.020, 1.405, .385), (q*.018, 1.27, .40), .021) for q in S2]; [b.cone((q*.052, 1.415, z), (q*.050, 1.365, z), .012) for q in S2 for z in (.33, .28, .23)]
    b.peau([el((q*.18, 1.69, -.01), (.125, .135, .030), R(y=q*.35, z=-q*.35)) for q in S2], c, .01, tri=900); b.peau([el((q*.186, 1.69, .018), (.092, .10, .018), R(y=q*.35, z=-q*.35)) for q in S2], '#e0a0a0', .01, tri=500)
    b.yeux([(q*.085, 1.565, .190, .044) for q in S2], '#ffd84a', '#5a0a08', .9, True); b.peau([ch([(q*.15, 1.65, .16), (q*.085, 1.622, .222), (q*.03, 1.585, .235)], [.014, .026, .014]) for q in S2], '#3a2c26', .01, tri=400); [b.peau([ch([(q*.05, 1.44, .37), (q*.18, 1.46+y, .38), (q*.30, 1.45+y*2.4, .34)], [.005, .0045, .0035]) for q in S2 for y in (-.03, 0, .03)], '#f0e8dc', .003, tri=500, pas=.007)]
    b.peau([el((q*.19, .055, .10), (.075, .05, .16)) for q in S2], '#d89a94', .02, tri=500); [b.cone((q*(.19+x), .055, .24), (q*(.19+x*1.2), .02, .32), .018, '#3a2c26', 0) for q in S2 for x in (-.045, 0, .045)]
    b.os_('queue', (0, .48, -.18)); b.peau([ch([(0, .48, -.16), (-.12, .26, -.42), (-.48, .16, -.40), (-.66, .40, -.26), (-.56, .62, -.24)], [.055, .045, .036, .026, .010], 8)], '#d89a94', .01, tri=900, rel=lambda P: .003*sin(np.linalg.norm(P, axis=-1)*150)); b.g = 'corps'
    b.peau([(lambda P: np.maximum(ch([(-.27, 1.16, .0), (0, 1.20, .16), (.27, 1.16, 0)], .06)[0](P), -9), A(-.4, 1.0, -.1), A(.4, 1.3, .3)), bo((0, .62, .205), (.20, .14, .03), .02, R(-.1))], '#8a2a2a', .02, tri=900, rel=lambda P: .004*bru(P*30))
    for q in S2: bras(b, q, (.27, 1.10, .02), (.50, .92, .10), (.52, 1.22, .28), .072, c, '#f0e2c0', 4, .042, .04, .080, rel=f)
    return b
def pigeon():   # Pigeonstein : cousu avec trois pigeons et demi
    b = Bete(t='solide', lueur='#9affc8'); f = lambda P: .007*sin(P[..., 1]*62+4*np.abs(sin(P[..., 0]*26)))+.004*bru(P*30)
    b.peau([el((0, .78, -.02), (.36, .42, .34)), ch([(0, 1.05, .04), (0, 1.36, .08)], [.22, .145]), ch([(0, .60, -.24), (0, .44, -.50), (0, .40, -.66)], [.17, .11, .07])], '#7d8798', .08, rel=f, tri=3800, haut=('#4e8a7a', .85, 1.35)); b.peau([el((0, .74, .12), (.27, .33, .245))], '#b8c0cc', .02, rel=f, tri=1200)
    b.peau([el((0, 1.55, .08), (.165, .165, .16))], '#6a8f8a', .03, tri=1300, rel=lambda P: .003*bru(P*40)); b.peau([bo((.05, 1.66, .07), (.115, .055, .115), .04, R(0, .2, -.15))], '#a87a98', .02, tri=600)
    b.yeux([(-.088, 1.585, .185, .066), (.092, 1.575, .19, .050)], '#ffb84a', '#1c0a08', .8); b.peau([ch([(0, 1.505, .20), (0, 1.485, .32), (0, 1.43, .40)], [.055, .042, .010]), ch([(0, 1.455, .20), (0, 1.425, .30)], [.036, .016]), el((-.026, 1.528, .235), (.026, .022, .032)), el((.026, 1.528, .235), (.026, .022, .032))], '#e8b05a', .008, tri=900, pas=.009)
    def couture(P_, n, l=.035): C = [ch(P_, .006)]+[ch([(A(*P_[0])*(1-t)+A(*P_[-1])*t+A(0, l, .006)).tolist(), (A(*P_[0])*(1-t)+A(*P_[-1])*t+A(0, -l, .006)).tolist()], .0055) for t in (np.arange(n)+.5)/n]; b.peau(C, '#241a2a', .004, tri=700, pas=.007)
    couture([(-.10, 1.655, .185), (.0, 1.655, .222), (.13, 1.63, .19)], 5, .022); couture([(-.24, .98, .285), (0, .93, .375), (.24, .98, .285)], 7, .03)
    for q in S2: b.peau([cy((q*.20, 1.30, .05), .030, .030, .055, .008, R(z=pi/2)), cy((q*.262, 1.30, .05), .045, .045, .014, .006, R(z=pi/2))], '#9aa0a8', .004, tri=400, pas=.008)
    for q in S2:
        b.peau([ch([(q*.13, .42, .02), (q*.15, .22, .0), (q*.15, .06, .02)], [.07, .030, .030]), *[ch([(q*.15, .05, .02), (q*.15+x, .028, z)], [.030, .016]) for x, z in ((-.09, .17), (0, .22), (.09, .17), (0, -.12))]], '#e0705a', .02, tri=800)
        b.os_('bg' if q < 0 else 'bd', (q*.30, 1.00, .0)); b.peau([ch([(q*.28, 1.0, .0), (q*.52, 1.12, .02), (q*.72, 1.02, .04)], [.085, .07, .05]), *[ch([(q*(.40+.07*i), 1.08, .02), (q*(.50+.095*i), .90-.03*i+.035*i*i*.5, .02), (q*(.52+.13*i), .62+.085*i, .03)], [.050, .046, .018]) for i in range(5)]], '#6a7488', .02, tri=1800, tache=('#3a4254', 5, .05, .8)); b.g = 'corps'
    return b
def accordeon():   # L'Accordéon Hurleur : il ne connaît qu'une chanson, et il la joue faux
    b = Bete(t='fant', lueur='#ff8a8a'); cx = lambda y: .16*sin((y-.5)*2.2); pli = lambda P: .034*sin(P[..., 1]*78)
    b.peau([ch([(cx(y), y, 0) for y in np.linspace(.62, 1.30, 7)], [.21, .215, .22, .215, .21, .205, .20])], '#d8483c', .02, rel=pli, tri=5600, pas=.0115, creux=[el((cx(.93)+.02, .93, .21), (.155, .125, .16))], cg='#3a0810')
    ca = R(0, 0, -.18); m = A(cx(1.42), 1.45, 0); b.peau([bo(m, (.26, .13, .20), .035, ca)], '#8a1c24', .02, tri=1200); b.peau([bo(m+ca@A(0, y, .195), (.235, .012, .014), .008, ca) for y in (-.105, .105)]+[bo(m+ca@A(x, 0, .195), (.012, .10, .014), .008, ca) for x in (-.235, .235)], '#e8c05a', .006, tri=600, pas=.009)
    M = A(cx(.5), .50, 0); cb = R(0, 0, .12); b.peau([bo(M, (.27, .11, .20), .035, cb)], '#8a1c24', .02, tri=1000); [b._boule(M+cb@A(-.18+.09*i, .045-.09*j, .20), .021, '#fff4e0', .25, 10, 7) for i in range(5) for j in range(2)]
    b.peau([bo(m+ca@A(-.21+.06*i, .145, .02), (.026, .014, .15), .006, ca) for i in range(8)], '#fbf6ea', .003, tri=900, pas=.009); b.peau([bo(m+ca@A(-.18+.06*i, .165, -.03), (.014, .016, .09), .005, ca) for i in (0, 1, 3, 4, 5)], '#1c1418', .003, tri=500, pas=.008)
    b.yeux([(*(m+ca@A(-.10, .01, .17)), .075), (*(m+ca@A(.09, .01, .17)), .062)], pup='#3a0810'); b.peau([ch([m+ca@A(-.20, .115, .20), m+ca@A(-.10, .10, .255), m+ca@A(-.02, .055, .24)], [.012, .024, .014]), ch([m+ca@A(.19, .115, .20), m+ca@A(.09, .10, .25), m+ca@A(.02, .055, .24)], [.012, .024, .014])], '#1c1418', .01, tri=500)
    k = cx(.93)+.02; b.dents((k, .93), .14, .10, .20, 7, .06); b.dents((k, .93), .13, .10, .20, 6, .055, True); V = queue(M[0], .46, .02, .15, 5); b.peau(V, '#a82c38', .04, tri=1700)
    for q in S2: bras(b, q, (.22, 1.30, .02), (.50, 1.12, .08), (.56, 1.44, .22), .038, '#b8323a', '#e8c05a', main=.066)
    return b
def poubelle():   # Poubellator : le camion est passé trop tôt, il est vexé
    b = Bete(t='solide', lueur='#a0ff7a'); g = '#5c7a5e'; r = lambda P: .007*cos(np.arctan2(P[..., 2], P[..., 0])*18)*(np.hypot(P[..., 0], P[..., 2]) > .2)
    b.peau([cy((0, .72, 0), .27, .335, .46, .03)], g, .02, rel=r, tri=4200, pas=.014, creux=[el((0, .74, .33), (.24, .14, .22))], cg='#1c2414', tache=('#8a5a34', 6, .14, .8)); b.peau([to((0, 1.17, 0), .335, .028), to((0, .30, 0), .275, .024), to((0, 1.03, 0), .325, .014)], '#7f9a80', .01, tri=1300)
    b.dents((0, .74), .225, .125, .30, 8, .08); b.dents((0, .74), .21, .125, .295, 7, .07, True); b.peau([ch([(0, .66, .16), (-.04, .63, .34), (-.10, .47, .43), (-.11, .38, .42)], [.075, .08, .065, .03])], '#9ad05a', .02, tri=600)
    b.yeux([(-.115, 1.29, .13, .098), (.12, 1.27, .15, .080)], '#eaffb0', '#1c2a08', .7); b.peau([el((x, 1.16, z), u) for x, z, u in ((-.18, -.10, .13), (.14, -.12, .14), (.02, .04, .12), (.22, .04, .09), (-.24, .06, .08))], '#4a4438', .05, tri=1000, rel=lambda P: .02*bru(P*20))
    b.os_('tete', (0, 1.24, -.30)); K = R(-.42); b.peau([cy((0, 1.47, -.08), .37, .33, .032, .02, K), cy((0, 1.51, -.095), .25, .10, .045, .02, K), ch([(-.09, 1.55, -.10), (-.07, 1.63, -.13), (.07, 1.63, -.13), (.09, 1.55, -.10)], .018)], '#6f8c70', .02, tri=1600); b.g = 'corps'
    b.peau([ch([(.02, 1.30, -.14), (.07, 1.44, -.02), (.16, 1.50, .06)], [.018]*3), ], '#f0e6c8', .01, tri=200); b.peau([ch([(-.30, 1.16, .16), (-.37, 1.04, .22), (-.38, .90, .22), (-.33, .80, .24)], [.035, .034, .028, .010])], '#f2d24a', .01, tri=500)
    for q in S2: bras(b, q, (.32, .92, .02), (.56, .76, .10), (.60, 1.06, .26), .050, '#4a6450', '#c8d0c0', 4, .042, main=.078); b.peau([ch([(q*.15, .28, 0), (q*.17, .14, .02)], [.07, .06]), el((q*.18, .06, .07), (.10, .06, .15))], '#3a4e40', .03, tri=500)
    return b
def tenor():   # Le Ténor Transparent : une seule note, depuis cent ans
    b = Bete(t='fant', lueur='#c0a0ff'); c = '#2e2a4e'
    b.peau([*queue(0, .90, .02, .27, 6), el((0, 1.10, .02), (.29, .32, .23)), ch([(-.21, 1.34, 0), (.21, 1.34, 0)], [.10, .10])], c, .07, tri=3800, haut=('#4a4280', .2, 1.3)); b.peau([el((0, 1.14, .15), (.13, .25, .115))], '#efeaff', .02, tri=700); b.peau([el((q*.055, 1.375, .195), (.062, .040, .028), R(z=q*.25)) for q in S2]+[el((0, 1.375, .205), .024)], '#e0486a', .006, tri=600, pas=.009, lum=.1); [b._boule((0, y, .268-abs(y-1.12)*.15), .013, '#1c1830', 0, 10, 7) for y in (1.25, 1.14, 1.03)]
    b.peau([el((0, 1.59, .02), (.145, .17, .145)), el((0, 1.49, .05), (.115, .08, .10)), el((0, 1.60, .165), (.026, .044, .036))], '#d8ccf4', .03, creux=[el((0, 1.485, .15), (.072, .070, .08))], cg='#3a1440', tri=2600, pas=.010); b.peau([el((0, 1.70, -.03), (.15, .085, .135)), *[ch([(q*.02, 1.775, .05), (q*.10, 1.77, .04), (q*.155, 1.66, 0)], [.02, .035, .025]) for q in S2]], '#1c1830', .02, tri=800)
    b.yeux([(q*.058, 1.638, .130, .036) for q in S2], '#fff6b0', None, 1); b.peau([ch([(q*.105, 1.70, .125), (q*.06, 1.712, .155), (q*.02, 1.69, .155)], [.008, .014, .009]) for q in S2]+[ch([(q*.006, 1.556, .178), (q*.05, 1.560, .170), (q*.095, 1.605, .135)], [.013, .012, .004]) for q in S2], '#1c1830', .008, tri=700, pas=.008)
    f = lambda P: .014*sin(P[..., 0]*34); b.os_('cape', (0, 1.40, -.08)); b.peau([(lambda P: np.maximum(np.abs(P[..., 2]+.20+.22*np.clip(1.4-P[..., 1], 0, 2)*.5-.35*P[..., 0]**2+.02*sin(P[..., 0]*22))-.014, np.maximum(np.abs(P[..., 0])-(.24+(1.42-P[..., 1])*.30), np.maximum(P[..., 1]-1.46, .42+.06*sin(P[..., 0]*22)-P[..., 1])))*.75, A(-.56, .34, -.46), A(.56, 1.48, .06))], '#8a1c4a', .02, tri=2200, pas=.013); b.g = 'corps'
    for q in S2: bras(b, q, (.28, 1.34, .02), (.50, 1.24, .08), (.62, 1.50, .18), .060, c, '', 4, .034, main=.066)
    return b
def escargot():   # L'Escargotaure : dix kilomètres… par siècle, mais il arrive toujours
    b = Bete(t='solide', lueur='#ffd08a'); r = lambda P: .009*bru(P*20)
    b.peau([ch([(0, .13, -.62), (0, .15, -.20), (0, .16, .22), (0, .26, .42), (0, .62, .50), (0, .88, .52)], [.07, .20, .23, .22, .17, .15]), el((0, 1.00, .55), (.20, .18, .18)), *[ch([(q*.09, 1.12, .55), (q*.14, 1.32, .55), (q*.19, 1.46, .57)], [.045, .034, .036]) for q in S2], *[el((q*.18, .06, z), (.12, .055, .20)) for q in S2 for z in (.2, -.15)]], '#c98f5a', .07, rel=r, tri=4200, pas=.014, creux=[el((0, .94, .72), (.115, .060, .10))], cg='#4a1408', tache=('#8a5a34', 8, .10, .7), haut=('#e0ae78', .3, 1.1))
    b.yeux([(-.20, 1.53, .59, .078), (.20, 1.53, .59, .066)], pup='#3a1808'); b.dents((0, .94), .105, .05, .69, 5, .055); [b.cone((q*.05, .895, .69), (q*.05, .965, .70), .016) for q in S2]
    A_ = np.linspace(0, 4.6*pi, 58); C0 = A(0, .66, -.22); rr = .40*np.exp(-.115*A_); P_ = [(.0+.02*sin(a), C0[1]+q*sin(a+2.4), C0[2]+q*cos(a+2.4)) for a, q in zip(A_, rr)]; b.peau([ch(P_, [.235*np.exp(-.115*a) for a in A_], 2)], '#6a3a5a', .012, tri=5200, pas=.014, rel=lambda P: .006*sin(np.arctan2(P[..., 1]-C0[1], P[..., 2]-C0[2])*26), haut=('#b0627a', .3, 1.2))
    for i, a in enumerate(np.linspace(-.5, 2.2, 5)): d = A(0, sin(a), -cos(a)*.9); b.cone(C0+d*.55, C0+d*.80, .055, '#f0dcae', .05)
    b.peau([ch([(q*.12, 1.10, .50), (q*.30, 1.16, .50), (q*.36, 1.36, .52)], [.045, .040, .010]) for q in S2], '#f0dcae', .01, tri=600)
    for q in S2: bras(b, q, (.15, .66, .54), (.38, .56, .60), (.44, .84, .74), .045, '#c98f5a', '#f0dcae', 3, .036, main=.066, rel=r)
    return b
def moine():   # Frère Gloussard : le moine qui rigole pendant la messe
    b = Bete(t='fant', lueur='#a8ffb0'); c = '#4e7a5a'
    b.peau([*queue(0, .82, .02, .33, 7), el((0, .98, .04), (.36, .34, .31)), ch([(-.18, 1.30, 0), (.18, 1.30, 0)], [.13, .13])], c, .08, tri=4200, haut=('#76a880', .2, 1.3), rel=lambda P: .010*sin(np.arctan2(P[..., 2], P[..., 0])*11)*np.clip((.9-P[..., 1])*2, 0, 1)); b.peau([to((0, .86, .03), .325, .030, R(.04))]+[ch([(.12, .86, .33), (.15, .68, .36), (.13, .50, .36)], [.022, .020, .030]), ch([(.17, .86, .31), (.21, .72, .34), (.21, .58, .34)], [.022, .020, .030])], '#e8dca8', .01, tri=1100)
    b.peau([el((0, 1.60, -.01), (.235, .255, .225)), ch([(0, 1.76, -.10), (0, 1.90, -.20), (.02, 1.86, -.32)], [.13, .08, .03]), to((0, 1.36, .01), .20, .075)], c, .05, creux=[el((0, 1.575, .19), (.165, .19, .17))], cg='#12241a', tri=2800, haut=('#76a880', .6, 1.6)); b.peau([el((0, 1.58, .07), (.155, .165, .11)), el((0, 1.555, .175), (.038, .036, .038)), *[el((q*.085, 1.53, .125), (.055, .045, .045)) for q in S2]], '#c8f4c0', .025, creux=[el((0, 1.475, .15), (.088, .044, .07))], cg='#1c3a20', tri=1800, pas=.009, lum=.18)
    b.yeux([(q*.062, 1.628, .128, .038) for q in S2], '#fff6b0', None, 1); b.peau([ch([(q*.105, 1.685, .13), (q*.062, 1.70, .155), (q*.02, 1.685, .155)], [.007, .013, .008]) for q in S2], '#2a4a30', .006, tri=300, pas=.008); [b.cone((x, 1.508, .155), (x, 1.478, .165), .012, '#ffffff') for x in (-.04, -.013, .015, .042)]
    for q in S2: bras(b, q, (.27, 1.26, .02), (.46, 1.02, .12), (.36, .98, .36), .085, c, '', 4, .034, .05, .070)
    return b
def suie():   # Boule-de-Suie : elle est descendue par la cheminée, avec ses yeux
    b = Bete(t='solide', lueur='#ff8a4a'); c = '#2c2834'; g = np.arange(170); t = np.arccos(1-2*(g+.5)/170); p = g*2.39996; D = np.stack([sin(t)*cos(p), cos(t), sin(t)*sin(p)], 1); O = A(0, .92, 0)
    D = [d for d in D if not (d[2] > .55 and -.62 < d[1] < .02 and abs(d[0]) < .58)]; b.peau([el(O, .41), *[ch([O+d*.36, O+d*(.47+.07*sin(i*7.3))+A(0, .03, 0)+np.cross(d, [0, 1, 0])*.10*sin(i*3.1), O+d*(.56+.09*sin(i*5.7))+np.cross(d, [0, 1, 0])*.16*sin(i*3.1)], [.085, .048, .006], 3) for i, d in enumerate(D)]], c, .03, tri=9000, pas=.015, creux=[el((0, .80, .40), (.20, .13, .20))], cg='#ff6a1c', haut=('#4e4660', .6, 1.4))
    b.dents((0, .80), .19, .115, .40, 7, .08); b.dents((0, .80), .17, .115, .40, 6, .07, True); b.yeux([(-.16, 1.07, .37, .10), (.13, 1.10, .37, .082), (-.02, 1.25, .33, .055), (.29, .98, .33, .045), (-.32, .96, .31, .042), (.24, 1.27, .28, .038)], '#fff0a8', '#7a1c08', .85)
    for q in S2:
        for i in range(3): b.os_('p%d' % (i*2+(q > 0)), (q*.30, .78, .18-.20*i)); b.peau([ch([(q*.28, .78, .16-.18*i), (q*.62, 1.02-.06*i, .24-.26*i), (q*.74, .50, .30-.33*i), (q*.80, .02, .34-.38*i)], [.050, .036, .030, .010])], c, .01, tri=700, rel=lambda P: .008*bru(P*50))
    b.g = 'corps'; return b
def pieuvre():   # La Pieuvre du Pont-Neuf : elle collectionne les parapluies
    b = Bete(t='solide', lueur='#7ae8ff'); c = '#c8506a'; r = lambda P: .006*bru(P*18)
    b.peau([el((0, 1.30, -.06), (.36, .42, .34)), el((0, .92, .02), (.29, .22, .26)), *[el((q*.17, 1.10, .20), (.12, .12, .10)) for q in S2]], c, .09, rel=r, tri=3400, pas=.015, creux=[el((0, .86, .27), (.13, .060, .11))], cg='#3a0a20', tache=('#f0909a', 7, .15, .8), haut=('#8a3a7a', 1.1, 1.8)); b.yeux([(-.17, 1.13, .265, .092), (.17, 1.13, .265, .078)], '#fff4c0', '#1c1a3a', .7, True); b.dents((0, .86), .115, .05, .255, 5, .04)
    b.peau([el((q*.17, 1.205, .25), (.115, .045, .10), R(z=-q*.3)) for q in S2], '#8a3a5a', .02, tri=500)
    for i in range(8):
        a = pi/8+i*pi/4; k, s = cos(a), sin(a); b.os_('t%d' % i, (k*.18, .84, s*.16)); av = i in (0, 3) ; H = .92 if av else 0
        P_ = [(k*.16, .86, s*.14), (k*.42, .60, s*.36), (k*.60, .22, s*.52), (k*.84, .07+.0*i, s*.74), (k*1.02+.10*s, .16, s*.88-.10*k), (k*.98+.18*s, .28, s*.84-.18*k)] if not av else [(k*.16, .86, s*.14), (k*.46, .66, s*.42), (k*.70, .84, s*.62), (k*.72, 1.18, s*.74), (k*.56, 1.34, s*.80), (k*.52, 1.22, s*.86)]
        b.peau([ch(P_, [.13, .105, .080, .058, .036, .014])], c, .02, rel=r, tri=1100, pas=.014, tache=('#f0909a', 7, .15, .8)); Q = [A(*x) for x in P_]
        for j in range(9): t = .8+j*.42; n = int(t); u = t-n; q_ = Q[n]*(1-u)+Q[min(5, n+1)]*u; rd = np.interp(t, range(6), [.13, .105, .080, .058, .036, .014]); d = A(k, 0, s)*(-.55 if av else .35)+A(0, .2 if av else -.5, 0)+A(0, 0, .75); d /= np.linalg.norm(d); b._boule(q_+d*rd*.86, (rd*.36,)*3, '#ffd8d0', .08, 9, 6)
    b.os_('t0', (cos(pi/8)*.18, .84, sin(pi/8)*.16)); u = A(.52, 1.22, .34); b.peau([ch([u+A(0, -.05, 0), u+A(.03, .62, 0)], .012), ch([u+A(0, -.05, 0), u+A(-.03, -.10, 0), u+A(-.07, -.05, 0)], .014)], '#5a3a20', .004, tri=300, pas=.009)
    top = u+A(.03, .62, 0)
    def toile(P): q = P-top; return np.maximum(np.abs(np.sqrt(((q+A(0, .34, 0))**2).sum(-1))-.40)-.009, -(q[..., 1]+.16-.028*np.abs(sin(np.arctan2(q[..., 2], q[..., 0])*4))))
    b.peau([(toile, top-.45, top+.12)], '#2a4a8a', .01, tri=1500, pas=.012); b.g = 'corps'; return b
def facteur():   # Le Facteur Fantôme : une lettre de 1912, enfin distribuée
    b = Bete(t='fant', lueur='#9ac0ff'); c = '#5a78c0'
    b.peau([*queue(0, .90, .02, .22, 5), el((0, 1.12, .01), (.22, .27, .17)), ch([(-.18, 1.33, 0), (.18, 1.33, 0)], [.09, .09])], c, .06, tri=3600, haut=('#7c9ae0', .2, 1.4)); [b._boule((q*.055, y, .185-abs(y-1.15)*.1), .015, '#ffe08a', .5, 10, 7) for q in S2 for y in (1.30, 1.18, 1.06)]
    b.peau([el((0, 1.58, .02), (.135, .155, .135)), el((0, 1.50, .05), (.10, .07, .09)), ch([(0, 1.62, .14), (0, 1.565, .215)], [.022, .036])], '#cfdcff', .03, creux=[el((0, 1.455, .13), (.060, .032, .05))], cg='#1c2450', tri=2000, pas=.010); b.yeux([(-.055, 1.62, .125, .044), (.055, 1.62, .125, .036)], '#fff6b0', None, 1)
    b.peau([ch([(0, 1.518, .165), (q*.07, 1.52, .165), (q*.14, 1.49, .13), (q*.19, 1.54, .10)], [.020, .028, .018, .005]) for q in S2], '#f2f4ff', .01, tri=800, pas=.008, rel=lambda P: .002*sin(P[..., 0]*200)); K = R(.10, 0, -.10); b.peau([cy((0, 1.735, 0), .145, .165, .055, .02, K)], '#2e4488', .02, tri=800); b.peau([el((0, 1.688, .13), (.13, .014, .085), R(.35))], '#1a2040', .01, tri=400); b.peau([el((0, 1.735, .155), (.045, .034, .014))], '#ffd84a', .01, tri=200, pas=.008, lum=.3)
    b.peau([ch([(-.18, 1.38, .06), (0, 1.12, .22), (.24, .86, .16)], .022), bo((.28, .74, .13), (.18, .14, .075), .03, R(0, -.2, .1)), bo((.29, .81, .185), (.18, .085, .03), .02, R(0, -.2, .1))], '#8a5228', .01, tri=1300)
    let = lambda p, rt, s=1.: (b.peau([bo(p, (.085*s, .058*s, .006), .004, rt)], '#fff8e4', .002, tri=160, pas=.008, lum=.15), b._boule(A(*p)+rt@A(0, 0, .008), (.014*s, .014*s, .005), '#d8303a', .2, 9, 5)); let((.24, .92, .15), R(0, -.2, .3)); let((.33, .93, .12), R(0, -.2, -.2))
    bras(b, 1, (.22, 1.31, .02), (.38, 1.10, .06), (.40, .96, .20), .052, c, '', 4, .032, main=.058); bras(b, -1, (.22, 1.31, .02), (.42, 1.14, .08), (.52, 1.42, .24), .052, c, '', 4, .032, main=.058); b.os_('bg', (-.22, 1.31, .02)); let((-.55, 1.60, .30), R(0, .2, .25), 1.25); b.g = 'corps'
    for i, (x, y, z) in enumerate(((-.55, .55, .20), (.62, .52, -.05), (.60, 1.70, .05), (-.40, 1.86, -.10))): b.os_('l%d' % i, (x, y, z)); let((x, y, z), R(.3*i, .5-.3*i, .6*i-.7), .95)
    b.g = 'corps'; return b
def croque():   # Le Croque-Mitaine des Caves : il mange les chaussettes dépareillées
    b = Bete(t='solide', lueur='#ff6a6a'); f = lambda P: .026*bru(P*np.array([30, 10, 30])); c = '#2f5a78'
    b.peau([el((0, 1.15, -.02), (.37, .50, .30)), el((0, .72, .0), (.36, .30, .29)), el((0, 1.62, .04), (.27, .26, .24)), *[ch([(q*.18, .60, 0), (q*.21, .32, .02), (q*.21, .10, .03)], [.15, .12, .10]) for q in S2], *[el((q*.22, .07, .13), (.14, .075, .20)) for q in S2]], c, .10, rel=f, tri=6200, pas=.016, creux=[el((0, 1.50, .27), (.21, .11, .16))], cg='#2a0612', haut=('#4a86a0', .6, 1.8)); b.peau([el((0, .98, .16), (.24, .34, .165))], '#a8c8c8', .02, tri=1000, rel=lambda P: .4*f(P))
    b.dents((0, 1.50), .20, .10, .245, 7, .10, r=.022); b.dents((0, 1.50), .18, .10, .25, 6, .11, True, r=.022); b.yeux([(-.115, 1.72, .22, .080), (.115, 1.73, .22, .066)], '#ffef9a', '#7a0a14', .85, True); b.peau([ch([(q*.24, 1.86, .16), (q*.13, 1.825, .25), (q*.03, 1.765, .27)], [.018, .036, .022]) for q in S2], '#1c3a50', .012, tri=500, rel=lambda P: .3*f(P))
    for q in S2: b.peau([ch([(q*.17, 1.80, .02), (q*.34, 1.92, .0), (q*.36, 2.12, .05), (q*.27, 2.24, .08)], [.065, .055, .036, .008])], '#e8d8b0', .01, tri=700, rel=lambda P: .005*sin(P[..., 1]*90))
    for q in S2: [b.cone((q*.22+x, .07, .30), (q*.22+x*1.2, .03, .42), .028, '#f0e2c0', 0) for x in (-.07, 0, .07)]; bras(b, q, (.34, 1.38, .02), (.64, 1.02, .10), (.66, .66, .30), .105, c, '#f0e2c0', 4, .055, .05, .115, rel=f, pas=.016)
    b.os_('bg', (-.34, 1.38, .02)); so = [ch([(-.66, .58, .40), (-.66, .40, .43), (-.60, .30, .48)], [.045, .042, .040])]; b.peau(so, '#e8e0d0', .02, tri=400, rel=lambda P: .004*sin(P[..., 1]*110)); b.g = 'corps'; return b
def grognard():   # Le Grognard Grognon : il cherche encore la sortie des Invalides
    b = Bete(t='fant', lueur='#8affea'); c = '#3f6a9a'
    b.peau([*queue(0, .88, .02, .24, 6), el((0, 1.12, .02), (.255, .29, .20)), ch([(-.21, 1.36, 0), (.21, 1.36, 0)], [.095, .095])], c, .06, tri=3600, haut=('#5f94c0', .2, 1.4)); b.peau([el((0, 1.12, .12), (.15, .25, .125))], '#eef8f4', .02, tri=700); b.peau([ch([(q*.19, 1.38, .14), (-q*.12, .92, .23)], .024) for q in S2], '#dfeee8', .01, tri=600); b.peau([bo((0, 1.15, .258), (.040, .040, .012), .008)], '#ffd84a', .004, tri=160, pas=.008, lum=.3)
    b.peau([el((q*.27, 1.42, .01), (.115, .035, .10)) for q in S2]+[ch([(q*.36, 1.41, z), (q*.385, 1.32, z*1.1)], [.017, .012]) for q in S2 for z in (-.07, -.035, 0, .035, .07)], '#e85a4a', .012, tri=1300, pas=.010)
    b.peau([el((0, 1.60, .03), (.135, .155, .135)), el((0, 1.51, .06), (.105, .075, .10)), el((0, 1.60, .18), (.036, .042, .042))], '#c8e8e0', .03, creux=[el((0, 1.475, .15), (.058, .028, .05))], cg='#123a3a', tri=1900, pas=.010); b.yeux([(q*.058, 1.645, .135, .036) for q in S2], '#fff6b0', None, 1); b.peau([ch([(q*.115, 1.70, .125), (q*.065, 1.69, .165), (q*.015, 1.655, .172)], [.010, .020, .014]) for q in S2]+[ch([(0, 1.535, .185), (q*.075, 1.515, .175), (q*.15, 1.50, .13), (q*.20, 1.56, .10)], [.026, .034, .024, .006]) for q in S2], '#f4fffb', .010, tri=1300, pas=.008, rel=lambda P: .003*bru(P*60))
    b.peau([cy((0, 1.90, .0), .165, .195, .155, .03), ], '#26384e', .02, tri=1400, rel=lambda P: .014*bru(P*np.array([44, 16, 44]))); b.peau([ch([(-.17, 1.80, .10), (0, 1.775, .21), (.17, 1.80, .10)], .013)], '#ffd84a', .004, tri=300, pas=.009, lum=.2); b.peau([el((.02, 1.92, .185), (.055, .055, .016))], '#ffd84a', .004, tri=250, pas=.009, lum=.25); b.peau([ch([(-.17, 1.92, .03), (-.21, 2.10, .03), (-.17, 2.26, .02)], [.026, .044, .018])], '#e85a4a', .01, tri=400, rel=lambda P: .010*bru(P*50))
    bras(b, -1, (.27, 1.34, .02), (.46, 1.12, .08), (.50, 1.38, .26), .058, c, '', 4, .034, main=.064); bras(b, 1, (.27, 1.34, .02), (.46, 1.12, .08), (.50, 1.30, .26), .058, c, '', 4, .034, main=.064)
    b.os_('bd', (.27, 1.34, .02)); b.peau([ch([(.50, 1.16, .30), (.50, 1.40, .30), (.54, 1.86, .24)], [.016, .017, .013])], '#8a5a34', .01, tri=300); b.peau([ch([(.54, 1.84, .24), (.565, 2.06, .20)], [.014, .003]), to((.50, 1.22, .30), .025, .008)], '#e8f8ff', .004, tri=300, pas=.008, lum=.35); b.g = 'corps'; return b
TOUS = dict(popcorn=popcorn, baguette=baguette, gargouille=gargouille, ticket=ticket, reverbere=reverbere, glouton=glouton, baron=baron, camembert=camembert, dame=dame, rat=rat, pigeon=pigeon, accordeon=accordeon, poubelle=poubelle, tenor=tenor, escargot=escargot, moine=moine, suie=suie, pieuvre=pieuvre, facteur=facteur, croque=croque, grognard=grognard)
def un(a):
    try: TOUS[a[1]]().fin(*a)
    except Exception as e: import traceback; print(a[1], 'ERREUR', traceback.format_exc()[-700:], flush=True)
if __name__ == '__main__':
    d = sys.argv[1]; os.makedirs(d, exist_ok=True); L = sys.argv[2:] or list(TOUS)
    with Pool(4) as p: p.map(un, [(d, n) for n in L], 1)

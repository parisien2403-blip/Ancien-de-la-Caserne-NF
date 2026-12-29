# Outils de sculpture et de cuisson de la lumière (Blender) pour les décors « peints » de la caserne.
# Les formes de base viennent de « Lueurs de Lutèce » (du même auteur). Repère : X à droite, Y vers le fond, Z en haut ; mètres.
import bpy, math, struct, json, numpy as np
from contextlib import contextmanager
FIN = 1.   # (la version téléphone : .5)
pi = math.pi; NR = np.random.default_rng(7)
def lin(h): h = h.lstrip('#'); return tuple((lambda c: c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2], 16)/255) for i in (0, 2, 4))
MAT = {}   # nom -> couleur, reflet, rugosité, métal, texture, échelle de la texture (m), lumière propre
def mat(n, c, refl=.25, rough=.6, metal=0, tex=None, ech=1., emit=0): MAT[n] = dict(c=lin(c), refl=refl, rough=rough, metal=metal, tex=tex, ech=ech, emit=emit)
def rot(a, ax):
    c, s = math.cos(a), math.sin(a); return np.array({'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax])
class _G:
    st = []; objs = {}; cur = None
    def objet(s, nom): s.cur = nom; s.objs.setdefault(nom, [])
    @contextmanager
    def at(s, x=0, y=0, z=0, rz=0, rx=0, ry=0, sc=1.):
        s.st.append((rot(rz, 'z')@rot(ry, 'y')@rot(rx, 'x')*sc, np.array([x, y, z], float))); yield; s.st.pop()
    def add(s, V, F, m, uv=None, L=None, ang=42, dehors=False):
        """V sommets, F liste de faces (tableaux n×k) ; uv en mètres (sinon projeté) ; L : longueur d'arête maximale"""
        V = np.asarray(V, float).reshape(-1, 3); T = []
        for f in F:
            f = np.atleast_2d(np.asarray(f, int))
            for k in range(1, f.shape[1]-1): T.append(f[:, [0, k, k+1]])
        T = np.concatenate(T)
        if dehors: q = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); T = np.where((((V[T].mean(1)-V.mean(0))*q).sum(1) < 0)[:, None], T[:, ::-1], T)
        U = None if uv is None else np.asarray(uv, float).reshape(-1, 2)
        mi = 1
        for R_, t in reversed(s.st): V = V@R_.T+t; mi *= np.linalg.det(R_)
        if mi < 0: T = T[:, ::-1]   # (un repère en miroir : on retourne les faces)
        A, B, C = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; ar = np.linalg.norm(np.cross(B-A, C-A), axis=1); T = T[ar > 1e-10]
        L = (max(L or 0, .26) if m in ('platre', 'boiserie', 'or') else L or .16)/FIN
        for _ in range(12):   # on coupe les arêtes trop longues (la même coupe des deux côtés : pas de trou)
            E_ = np.stack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]], 1); ln = np.linalg.norm(V[E_[..., 0]]-V[E_[..., 1]], axis=2); c = ln > L
            if not c.any(): break
            key = np.sort(E_, 2); uq, inv = np.unique(key[c], axis=0, return_inverse=True); inv = inv.ravel(); mid = np.full(c.shape, -1); mid[c] = len(V)+inv
            V = np.concatenate([V, (V[uq[:, 0]]+V[uq[:, 1]])/2])
            if U is not None: U = np.concatenate([U, (U[uq[:, 0]]+U[uq[:, 1]])/2])
            O = [T[c.sum(1) == 0]]
            for r in range(3):
                a, b, d = T[:, r], T[:, (r+1) % 3], T[:, (r+2) % 3]; m0, m1, m2 = mid[:, r], mid[:, (r+1) % 3], mid[:, (r+2) % 3]
                k = (c.sum(1) == 1) & c[:, r]; O += [np.stack([a, m0, d], 1)[k], np.stack([m0, b, d], 1)[k]]
                k = (c.sum(1) == 2) & ~c[:, (r+2) % 3]; O += [np.stack([m0, b, m1], 1)[k], np.stack([a, m0, m1], 1)[k], np.stack([a, m1, d], 1)[k]]
            k = c.all(1); m0, m1, m2 = mid.T; O += [np.stack(q, 1)[k] for q in ((T[:, 0], m0, m2), (m0, T[:, 1], m1), (m2, m1, T[:, 2]), (m0, m1, m2))]
            T = np.concatenate(O)
        s.objs[s.cur].append((V, T, m, U, ang))
G = _G()
# ------------------------------------------------------------------ formes
_S = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
def bx(x0, x1, y0, y1, z0, z1, m, b=.008, L=None):
    """boîte aux arêtes abattues"""
    h = np.array([x1-x0, y1-y0, z1-z0])/2; c = np.array([x0+x1, y0+y1, z0+z1])/2; b = min(b, h.min()*.6); V = []; ix = {}
    for p in np.ndindex(2, 2, 2):
        for a in range(3): q = np.array(p)*2-1; ix[(*p, a)] = len(V); V.append(c+q*(h-b*(np.arange(3) != a)))
    V = np.array(V); F = []
    def f(l):
        P = V[l]; n = np.cross(P[1]-P[0], P[2]-P[0]); F.append(l if n@(P.mean(0)-c) > 0 else l[::-1])
    for a in range(3):
        i, j = [k for k in range(3) if k != a]
        for s in (0, 1):
            l = []
            for p, q in ((0, 0), (1, 0), (1, 1), (0, 1)): k = [0]*3; k[a] = s; k[i] = p; k[j] = q; l.append(ix[(*k, a)])
            f(l)
        for p in (0, 1):
            for q in (0, 1):
                g = lambda t, w: ix[(*[(t if e == a else p if e == i else q) for e in range(3)], w)]; f([g(0, i), g(1, i), g(1, j), g(0, j)])
    for p in np.ndindex(2, 2, 2): f([ix[(*p, a)] for a in range(3)])
    G.add(V, [np.array([q]) for q in F], m, L=L, ang=30)
def nappe(P, m, uv=None, ferme=False, L=None, double=False, vers=None):
    """surface tendue sur une grille P[j][i]"""
    P = np.asarray(P, float); nj, ni = P.shape[:2]; j, i = np.mgrid[0:nj-1, 0:ni-(0 if ferme else 1)]; j, i = j.ravel(), i.ravel(); k = (i+1) % ni
    F = np.stack([j*ni+i, j*ni+k, (j+1)*ni+k, (j+1)*ni+i], 1); V = P.reshape(-1, 3)
    if vers is not None:   # la bonne face devant : vers une direction, ou « dehors »
        n = np.cross(V[F[:, 2]]-V[F[:, 0]], V[F[:, 3]]-V[F[:, 1]]); d = V[F].mean(1)-V.mean(0) if isinstance(vers, str) else np.asarray(vers, float)
        if (n*d).sum() < 0: F = F[:, ::-1]
    G.add(V, [F], m, uv, L)
def lathe(x, y, z, prof, m, seg=24, L=None, can=0, ferme=True):
    """tournage ; can : cannelures"""
    seg = max(6, int(seg*FIN**.6)); a = np.arange(seg)*2*pi/seg; P = [np.stack([x+r*np.cos(a), y+r*np.sin(a), np.full(seg, z+h)], 1) for r, h in prof]; ni = seg; V = np.concatenate(P); F = []
    i = np.arange(seg); k = (i+1) % seg
    for j in range(len(prof)-1): F.append(np.stack([j*ni+i, j*ni+k, (j+1)*ni+k, (j+1)*ni+i], 1))
    if ferme and prof[-1][0] > 1e-3: F.append((i+(len(prof)-1)*ni)[None])
    if ferme and prof[0][0] > 1e-3: F.append(i[::-1][None])
    G.add(V, F, m, L=L)
def tube(P, r, m, seg=8, L=None):
    if FIN < 1: seg = max(4, int(seg*.62))
    P = np.asarray(P, float); n = len(P); r = np.broadcast_to(np.asarray(r, float), (n,)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9
    up = np.array([0, 0, 1.]) if abs(T[0][2]) < .9 else np.array([1., 0, 0]); u = np.cross(T[0], up); a = np.arange(seg)*2*pi/seg; V = []
    for k in range(n): u = u-T[k]*(u@T[k]); u /= np.linalg.norm(u)+1e-9; w = np.cross(T[k], u); V.append(P[k]+r[k]*(np.cos(a)[:, None]*u+np.sin(a)[:, None]*w))
    i = np.arange(seg); q = (i+1) % seg; F = [np.stack([k*seg+i, k*seg+q, (k+1)*seg+q, (k+1)*seg+i], 1) for k in range(n-1)]+[i[::-1][None], (i+(n-1)*seg)[None]]
    G.add(np.concatenate(V), F, m, L=L)
def courbe(P, k=8):
    k = max(1, round(k*FIN)); P = [np.array(p, float) for p in P]; Q = [2*P[0]-P[1], *P, 2*P[-1]-P[-2]]; O = []
    for i in range(1, len(Q)-2):
        a, b, c, d = Q[i-1:i+3]
        for t in np.arange(k)/k: O.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(O+[P[-1]])
def lisr(P, r, m, seg=8, k=6): O = courbe(P, k); r = r if isinstance(r, (list, tuple)) else [r]*len(P); tube(O, np.interp(np.linspace(0, 1, len(O)), np.linspace(0, 1, len(r)), r), m, seg)
def boule(x, y, z, r, m, s=(1, 1, 1), nu=14, nv=9, e=1.):
    if FIN < 1: nu, nv = max(4, int(nu*.6)), max(2, int(nv*.6))
    f = lambda c: np.sign(c)*np.abs(c)**e; ph = np.linspace(-pi/2, pi/2, nv+1)[:, None]; th = (np.arange(nu)*2*pi/nu)[None]
    nappe(np.stack([x+r*s[0]*f(np.cos(ph))*f(np.cos(th)), y+r*s[1]*f(np.cos(ph))*f(np.sin(th)), z+r*s[2]*f(np.sin(ph))*np.ones_like(th)], -1), m, ferme=True)
def profil(pts, prof, m, ferme=True, n=(0, -1, 0), L=.14):
    """moulure à onglets : prof = [(vers l'intérieur du cadre, saillie)], pts = coins (x, z) dans l'ordre inverse des aiguilles, sur le mur y=0"""
    P = np.asarray(pts, float); N = len(P); O = []
    for i in range(N):
        a, b, c = P[i-1], P[i], P[(i+1) % N]; d0 = (b-a)/np.linalg.norm(b-a); d1 = (c-b)/np.linalg.norm(c-b)
        if not ferme and i == 0: d0 = d1
        if not ferme and i == N-1: d1 = d0
        n0, n1 = np.array([-d0[1], d0[0]]), np.array([-d1[1], d1[0]]); w = (n0+n1)/(1+n0@n1); O.append([(b[0]+w[0]*e, -s, b[1]+w[1]*e) for e, s in prof])
    O = np.array(O).transpose(1, 0, 2); nappe(O, m, ferme=ferme, L=L)
def corniche(coins, prof, m, L=.26, stations=None):
    """profil qui fait le tour : prof = [(saillie, z)] ; stations : fractions de chaque pan où l'on coupe (entre les modillons)"""
    P = np.asarray(coins, float); N = len(P); par = np.asarray(prof, float); sm = par[:, 0].max()
    for i in range(N):
        a, b = P[i], P[(i+1) % N]; l = np.linalg.norm(b-a); d = (b-a)/l; n = np.array([d[1], -d[0]]); u = np.r_[0, (stations[i] if stations else np.linspace(0, 1, max(2, int(l/L)+1))[1:-1])*l, l]
        nappe([[(*(a+d*min(max(x, s_), l-s_)+n*s_), z) for x in u] for s_, z in par], m, L=9)
def feuille(p, d, l, w, m, tw=0, creux=.12):
    """une feuille galbée : du point p, dans la direction d"""
    d = np.asarray(d, float); d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u)+1e-9; v = np.cross(u, d); u = u*math.cos(tw)+v*math.sin(tw); v = np.cross(u, d); T = np.linspace(0, 1, 7); O = []
    for t in T:
        q = np.asarray(p)+d*l*t-np.array([0, 0, 1.])*l*.35*t*t; ww = w*math.sin(pi*min(1, t**.75))**.8*.5+1e-4; O.append([q-u*ww+v*ww*creux*3, q, q+u*ww+v*ww*creux*3])
    nappe(O, m, vers=v)
# ------------------------------------------------------------------ cuisson
def _maillage(nom):
    """assemble un objet : normales adoucies, sommets dédoublés là où il faut"""
    PV, PN, PU, PM, PT = [], [], [], [], []; off = 0; noms = list(MAT); assert len(noms) <= 256, f'trop de couleurs : {len(noms)}'
    for V, T, m, U, ang in G.objs[nom]:
        me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], T.tolist()); me.set_sharp_from_angle(angle=math.radians(ang)) ; me.shade_smooth() if False else None
        me.polygons.foreach_set('use_smooth', np.ones(len(T), bool)); me.update(); N = np.empty(len(T)*9, 'f4'); me.corner_normals.foreach_get('vector', N); N = N.reshape(-1, 3); bpy.data.meshes.remove(me)
        c = T.ravel(); P = V[c]
        if U is None:   # projeté selon la face
            fn = np.repeat(np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]), 3, 0); ax = np.abs(fn).argmax(1); uv = np.where((ax == 0)[:, None], P[:, [1, 2]], np.where((ax == 1)[:, None], P[:, [0, 2]], P[:, [0, 1]]))
            if MAT[m]['tex'] == 'bois':   # le fil du bois suit la plus grande longueur
                e = V.max(0)-V.min(0); g = e.argmax(); o = [i for i in range(3) if i != g]; uv = np.stack([P[:, g], np.where(ax == o[0], P[:, o[1]], P[:, o[0]])+hash(len(PV)*.37) % 7*.13], 1)
            if not MAT[m]['tex']: uv = uv*0
        else: uv = U[c]
        k = np.concatenate([c[:, None], np.round(N*50), np.round(uv*2000)], 1); _, i, inv = np.unique(k, axis=0, return_index=True, return_inverse=True)
        PV.append(P[i]); PN.append(N[i]); PU.append(uv[i]/MAT[m]['ech']); PM.append(np.full(len(i), noms.index(m))); PT.append(inv.reshape(-1, 3)+off); off += len(i)
    return [np.concatenate(q) for q in (PV, PN, PU, PM, PT)]
def _mateb():
    m = bpy.data.materials.get('cuit')
    if m: return m
    m = bpy.data.materials.new('cuit'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'teinte'; P = N['Principled BSDF']; P.inputs['Roughness'].default_value = .7; P.inputs['Specular IOR Level'].default_value = .0; L.new(a.outputs['Color'], P.inputs['Base Color']); return m
def poser(nom):
    V, N, U, Mi, T = _maillage(nom); cs = np.array([m['c'] for m in MAT.values()]); em = np.array([m['emit'] for m in MAT.values()])
    me = bpy.data.meshes.new(nom); me.from_pydata(V.tolist(), [], T.tolist()); me.polygons.foreach_set('use_smooth', np.ones(len(T), bool)); me.normals_split_custom_set_from_vertices(N.tolist())
    t = me.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); t.data.foreach_set('color', np.c_[cs[Mi]*.9, np.ones(len(V))].astype('f4').ravel()); me.color_attributes.new('cuit', 'FLOAT_COLOR', 'POINT'); me.materials.append(_mateb())
    o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o)
    if em[Mi].any() and em[Mi].all(): o.visible_shadow = o.visible_diffuse = False
    return o, dict(V=V, N=N, U=U, M=Mi, T=T)
def scene():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.max_bounces = 6; c.diffuse_bounces = 5; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False; sc.render.bake.margin = 6
    w = bpy.data.worlds.new('w'); w.use_nodes = True; sc.world = w; fond((0, 0, 0), 0); return sc
def fond(c, k): b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = k
def lampe(p, E, c, r=.05): l = bpy.data.lights.new('l', 'POINT'); l.energy = E; l.color = c; l.shadow_soft_size = r; o = bpy.data.objects.new('l', l); o.location = p; bpy.context.scene.collection.objects.link(o); return o
def surface(p, vers, sx, sy, E, c):
    from mathutils import Vector
    l = bpy.data.lights.new('s', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.energy = E; l.color = c; o = bpy.data.objects.new('s', l); o.location = p; o.rotation_euler = (Vector(vers)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def cuire(o, spp, image=False):
    sc = bpy.context.scene; sc.cycles.samples = spp; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; me = o.data
    if not image: me.color_attributes.active_color = me.color_attributes['cuit']; me.color_attributes.render_color_index = me.color_attributes.find('cuit')
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='IMAGE_TEXTURES' if image else 'VERTEX_COLORS', margin=6)
    if image: return
    c = np.empty(len(me.vertices)*4, 'f4'); me.color_attributes['cuit'].data.foreach_get('color', c); return c.reshape(-1, 4)[:, :3].copy()
def lisse(D, c, n=2, r=.03):
    """efface le grain du calcul : moyenne entre sommets voisins de même orientation"""
    from mathutils.kdtree import KDTree
    k = KDTree(len(D['V'])); [k.insert(v, i) for i, v in enumerate(D['V'])]; k.balance(); O = c.copy()
    for i, v in enumerate(D['V']):
        J = np.array([q[1] for q in k.find_n(v, 14) if q[2] < r]); w = np.clip(D['N'][J]@D['N'][i], 0, 1)**6+1e-6; O[i] = (c[J]*w[:, None]).sum(0)/w.sum()
    return O
ENC = 6.
enc = lambda c: np.clip(np.sqrt(np.clip(c, 0, ENC)/ENC)*255+.5, 0, 255).astype('u1')
def remplir(D, c, V=None):
    """les sommets enfouis dans une autre forme sont noirs : ils prennent la lumière de leurs voisins visibles"""
    from mathutils.bvhtree import BVHTree; from mathutils import Vector
    if 'enf' not in D:
        B = BVHTree.FromPolygons(D['V'].tolist(), D['T'].tolist()); FN = np.cross(D['V'][D['T'][:, 1]]-D['V'][D['T'][:, 0]], D['V'][D['T'][:, 2]]-D['V'][D['T'][:, 0]]); enf = np.zeros(len(D['V']), bool); rn = np.random.default_rng(1).normal(0, .45, (5, 3)); rn[0] = 0
        for i in np.nonzero(c.mean(1) < np.median(c.mean(1))*.6)[0]:
            n = D['N'][i]; o = Vector(D['V'][i]+n*.0012); k = 0
            for q in rn:
                d = n+q; d = d/np.linalg.norm(d); h = B.ray_cast(o, Vector(d), .6)
                if h[2] is not None and FN[h[2]]@d > 0: k += 1
            enf[i] = k >= 3
        D['enf'] = enf
    e = D['enf'].copy(); c = c.copy(); T = D['T']; A = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); A = np.concatenate([A, A[:, ::-1]])
    for _ in range(12):
        k = e[A[:, 0]] & ~e[A[:, 1]]
        if not k.any(): break
        s_ = np.zeros_like(c); w = np.zeros(len(c)); np.add.at(s_, A[k, 0], c[A[k, 1]]); np.add.at(w, A[k, 0], 1); q = w > 0; c[q] = s_[q]/w[q, None]; e &= ~q
    for _ in range(6):   # un coin noir tout seul (sommet coincé entre deux formes) remonte vers ses voisins
        s_ = np.zeros_like(c); w = np.zeros(len(c)); np.add.at(s_, A[:, 0], c[A[:, 1]]); np.add.at(w, A[:, 0], 1); c = np.maximum(c, .5*s_/np.maximum(w, 1)[:, None])
    return c
def copier(D, S):
    """la lumière de la version fine, reprise au plus près (même orientation) pour la version légère"""
    from mathutils.kdtree import KDTree
    k = KDTree(len(S['V'])); [k.insert(v, i) for i, v in enumerate(S['V'])]; k.balance(); J = np.empty((len(D['V']), 2), int); W = np.empty((len(D['V']), 2))
    for i, v in enumerate(D['V']): q = k.find_n(v, 10); j = [a[1] for a in q]; w = np.clip(S['N'][j]@D['N'][i], .01, 1)**2/(np.array([a[2] for a in q])+.004); o = np.argsort(-w)[:2]; J[i] = np.array(j)[o]; W[i] = w[o]
    W /= W.sum(1, keepdims=True)
    for n in 'LJ': D[n] = (S[n][J]*W[..., None]).sum(1)
def ecrire(chemin, objs, extra):
    """un seul fichier : l'en-tête JSON, puis les tableaux (positions sur 16 bits, normales sur 8, lumières sur 8)"""
    B = bytearray(); H = dict(enc=ENC, mats=[dict(m, nom=n) for n, m in MAT.items()], objets={}, **extra)
    def met(a):
        while len(B) % 4: B.append(0)
        o = len(B); B.extend(a.tobytes()); return o
    for nom, D in objs.items():
        V = np.stack([D['V'][:, 0], D['V'][:, 2], -D['V'][:, 1]], 1); N = np.stack([D['N'][:, 0], D['N'][:, 2], -D['N'][:, 1]], 1); T = D['T']; tx = [MAT[n]['tex'] or '' for n in MAT]; G_ = []
        tt = np.array(tx)[D['M'][T[:, 0]]]; O = []
        for x in dict.fromkeys(tt.tolist()): k = T[tt == x]; G_.append([x, sum(len(q)*3 for q in O), len(k)*3]); O.append(k)
        T = np.concatenate(O); mn, mx = V.min(0), V.max(0); e = np.maximum(mx-mn, 1e-6); u0 = np.floor(D['U'].min(0)); ue = np.maximum(D['U'].max(0)-u0, 1e-3)
        H['objets'][nom] = dict(n=len(V), i=T.size, groupes=G_, p0=mn.tolist(), pe=e.tolist(), u0=u0.tolist(), ue=ue.tolist(),
            pos=met((np.c_[(V-mn)/e, np.zeros(len(V))]*65535+.5).astype('<u2')), nor=met(np.round(np.c_[N, np.zeros(len(V))]*127).astype('i1')), uv=met(((D['U']-u0)/ue*65535+.5).astype('<u2')),
            lampe=met(np.c_[enc(D['L']), D['M'].astype('u1')]), jour=met(np.c_[enc(D['J'])[:, :1], D['H']] if 'H' in D else np.c_[enc(D['J']), np.zeros(len(V), 'u1')]), idx=met(T.astype('<u4').ravel()))
    j = json.dumps(H, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); import gzip; open(chemin, 'wb').write(gzip.compress(struct.pack('<I', len(j))+j+B, 9, mtime=0))

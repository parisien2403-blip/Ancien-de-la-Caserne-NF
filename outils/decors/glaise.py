# La glaise : des volumes qui se fondent les uns dans les autres (distances signées), pour modeler visages, corps et drapés en finesse ; puis la peau est tendue dessus
import numpy as np
class Glaise:
    def __init__(s, mn, mx, pas):
        s.pas, s.mn = pas, np.array(mn, float); s.n = np.ceil((np.array(mx, float)-s.mn)/pas).astype(int)+1; s.D = np.full(s.n, 9., 'f4'); s.ax = [s.mn[i]+np.arange(s.n[i])*pas for i in range(3)]
    def _zone(s, a, b, marge):
        i0 = np.clip(((np.minimum(a, b)-marge-s.mn)/s.pas).astype(int), 0, s.n); i1 = np.clip(((np.maximum(a, b)+marge-s.mn)/s.pas).astype(int)+2, 0, s.n); z = tuple(slice(p, q) for p, q in zip(i0, i1)); return z, [s.ax[i][z[i]].reshape([-1 if j == i else 1 for j in range(3)]).astype('f4') for i in range(3)]
    def _met(s, z, d, k, creuse=False):
        A = s.D[z]
        if not A.size: return
        if creuse: h = np.maximum(k-np.abs(A+d), 0)/k; s.D[z] = np.maximum(A, -d)+h*h*k*.25
        else: h = np.maximum(k-np.abs(A-d), 0)/k; s.D[z] = np.minimum(A, d)-h*h*k*.25
    def cone(s, a, b, ra, rb=None, k=.01, creuse=False, plat=None):   # un boudin de a à b ; plat : (axe, facteur) pour l'aplatir
        a, b = np.array(a, float), np.array(b, float); rb = ra if rb is None else rb; z, X = s._zone(a, b, max(ra, rb)*1.6+k*1.6+s.pas*3); u = b-a; l = max(u@u, 1e-12); t = np.clip(sum((X[i]-a[i])*u[i] for i in range(3))/l, 0, 1); f = [1, 1, 1]
        if plat: f[plat[0]] = 1/plat[1]
        s._met(z, (np.sqrt(sum(((X[i]-a[i]-u[i]*t)*f[i])**2 for i in range(3)))-(ra+(rb-ra)*t)).astype('f4'), k, creuse)
    def ell(s, c, r, k=.01, creuse=False, rot=None):
        c, r = np.array(c, float), np.array(r, float); R = r.max(); z, X = s._zone(c-R, c+R, k*1.6+s.pas*3); Q = [X[i]-c[i] for i in range(3)]
        if rot is not None: Q = [sum(rot[j][i]*Q[j] for j in range(3)) for i in range(3)]
        k0 = np.sqrt(sum((Q[i]/r[i])**2 for i in range(3))); k1 = np.sqrt(sum((Q[i]/r[i]**2)**2 for i in range(3)))+1e-9; s._met(z, (k0*(k0-1)/k1).astype('f4'), k, creuse)
    def meche(s, P, r, k=.004, n=5, creuse=False, plat=None):   # une mèche, une ride, un pli : une courbe douce qui s'affine
        P = [np.array(p, float) for p in P]; Q = [2*P[0]-P[1], *P, 2*P[-1]-P[-2]]; O = []
        for i in range(1, len(Q)-2):
            a, b, c, d = Q[i-1:i+3]; O += [.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.arange(n)/n]
        O.append(P[-1]); r = r if isinstance(r, (list, tuple)) else [r, r]; R = np.interp(np.linspace(0, 1, len(O)), np.linspace(0, 1, len(r)), r)
        for i in range(len(O)-1): s.cone(O[i], O[i+1], R[i], R[i+1], k, creuse, plat)
    def peau(s, lis=2):   # la surface : un sommet par case traversée, des quadrilatères entre cases voisines
        D = s.D; S = D < 0; C = np.zeros(np.array(S.shape)-1, int); co = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]; w = lambda c: tuple(slice(c[a], D.shape[a]-1+c[a]) for a in range(3))
        for c in co: C += S[w(c)]
        A = (C > 0) & (C < 8); I = np.full(A.shape, -1); I[A] = np.arange(A.sum()); ij = np.argwhere(A); P = np.zeros((len(ij), 3)); m = np.zeros(len(ij))
        for a in range(3):
            for c in co:
                if c[a]: continue
                e = np.array(c); f = e.copy(); f[a] = 1; d0, d1 = D[tuple((ij+e).T)], D[tuple((ij+f).T)]; q = (d0 < 0) != (d1 < 0); t = d0[q]/(d0[q]-d1[q]); p = np.repeat(e[None].astype(float), q.sum(), 0); p[:, a] = t; P[q] += p; m[q] += 1
        V = (ij+P/m[:, None])*s.pas+s.mn; F = []
        for a in range(3):
            b, c = (a+1) % 3, (a+2) % 3; e = [slice(1, -1)]*3; e[a] = slice(0, -1); g = [slice(1, -1)]*3; g[a] = slice(1, None); s0, s1 = S[tuple(e)], S[tuple(g)]; q = np.argwhere(s0 != s1); base = q.copy(); base[:, b] += 1; base[:, c] += 1; sens = s0[tuple(q.T)]; o = np.zeros((4, 3), int); o[1, b] = o[2, b] = o[2, c] = o[3, c] = -1
            f = np.stack([I[tuple((base+x).T)] for x in o], 1); F.append(np.where(sens[:, None], f, f[:, ::-1]))
        F = np.concatenate(F); F = F[(F >= 0).all(1)]; E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]])
        for _ in range(lis):
            M = np.zeros_like(V); n = np.zeros(len(V)); np.add.at(M, E[:, 0], V[E[:, 1]]); np.add.at(M, E[:, 1], V[E[:, 0]]); np.add.at(n, E.ravel(), 1); V = V*.55+M/n[:, None]*.45
        return V, F
def reduire(V, F, nf):
    """moins de facettes, là où la forme est calme"""
    import bpy
    me = bpy.data.meshes.new('m'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('m', me); bpy.context.scene.collection.objects.link(o); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, nf/(len(F)*2)); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; e.calc_loop_triangles(); R = np.array([v.co[:] for v in e.vertices]), np.array([t.vertices[:] for t in e.loop_triangles]); bpy.data.objects.remove(o); return R

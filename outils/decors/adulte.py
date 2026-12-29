# Les vraies têtes et les vraies mains de tous les personnages (lu par gens.py) : l'anatomie libre de droits (CC0) de MakeHuman (adulte.npz, fait par adulte/base.py), réglée pour chacun avec les mêmes mots que l'ancienne pâte (nez, menton, joue, âge…).
#   Les visages sont inventés : un tirage au sort par nom s'ajoute aux réglages, pour que deux personnages ne se ressemblent jamais. Aucune photo, aucune personne réelle.
import zlib, json as _js
_AD = {}; DIV = 1.55   # DIV : combien les visages s'écartent les uns des autres
def _ad():
    if not _AD: Z = np.load(os.path.join(ICI, 'adulte.npz')); _AD.update({k: (Z[k].astype(float) if Z[k].dtype.kind == 'f' else Z[k]) for k in Z.files})
    return _AD
def _sousdiv(V, F, W, n):   # la surface lissée ; W : ce qui suit chaque point (poids, lèvres)
    me = bpy.data.meshes.new('m'); me.from_pydata(V.tolist(), [], [list(dict.fromkeys(q)) for q in F.tolist()]); o = bpy.data.objects.new('m', me); bpy.context.scene.collection.objects.link(o)
    for j in range(W.shape[1]): me.attributes.new('w%d' % j, 'FLOAT', 'POINT').data.foreach_set('value', W[:, j].astype('f4'))
    if n > 0: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = n
    if n < 0: s = o.modifiers.new('d', 'DECIMATE'); s.ratio = -n
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; e.calc_loop_triangles(); k = len(e.vertices); P = np.zeros(k*3); e.vertices.foreach_get('co', P); T = np.zeros(len(e.loop_triangles)*3, 'i4'); e.loop_triangles.foreach_get('vertices', T); w = np.zeros((k, W.shape[1]))
    for j in range(W.shape[1]): a = np.zeros(k, 'f4'); e.attributes['w%d' % j].data.foreach_get('value', a); w[:, j] = a
    bpy.data.objects.remove(o); return P.reshape(-1, 3), T.reshape(-1, 3), w
def _garde(V, F): u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); return u, r[F]
def _lum(m): c = MAT[m]['c'] if 'c' in MAT[m] else (1, 1, 1); return c
def _sphere(P): A = np.c_[2*P, np.ones(len(P))]; x = np.linalg.lstsq(A, (P**2).sum(1), rcond=None)[0]; return x[:3], float(np.sqrt(x[3]+x[:3]@x[:3]))
def forme_tete(v, noirceur):   # les réglages -> les points de la tête (repère : les yeux à leur place, l'échelle des sculptures)
    A = _ad(); h = v['homme']; sx = 'male' if h else 'female'; ag = min(1., v['age']); r = np.random.default_rng(zlib.crc32((NOM+str(v.get('graine', ''))).encode())); dv = DIV if not v['rond'] else .75; u = lambda s: float(np.clip(r.normal()*s*dv, -1.7*s*dv, 1.7*s*dv)); V = A['V'].copy(); X = {}
    def x(n, k):   # deux sens : « nom-moins|nom-plus »
        if '|' in n: a, b = n.split('|'); n, k = (b, k) if k > 0 else (a, -k)
        X[n] = X.get(n, 0)+k
    vi = .95*max(0, ag-.35)/.65; af = v['org'][0] if 'org' in v else float(sm((.30-noirceur)/.16)); asi = v['org'][1] if 'org' in v else 0.
    for a, ka in (('young', 1-vi), ('old', vi)):
        for e, ke in (('caucasian', 1-af-asi), ('african', af), ('asian', asi)):
            if ka*ke: V += ka*ke*A[f'M:{sx}-{a}-{e}']
        p = float(np.clip((v['joue']-1)*1.6+(v['m']-1)*1.2+u(.12), -.9, 1.)); V += ka*((1-abs(p))*A[f'M:{sx}-{a}-averageweight']+abs(p)*A[f'M:{sx}-{a}-'+('maxweight' if p > 0 else 'minweight')])
    d = lambda n: v[n]-1
    x('head-scale-horiz-decr|head-scale-horiz-incr', d('m')*.9+u(.12)); x('l-cheek-volume-decr|l-cheek-volume-incr'.replace('l-', '*-'), d('joue')*1.3+u(.10)); x('*-cheek-bones-decr|*-cheek-bones-incr', u(.30)); x('head-fat-decr|head-fat-incr', d('joue')*1.0)
    x('nose-scale-depth-decr|nose-scale-depth-incr', d('nez')*1.5+u(.16)); x('nose-scale-vert-decr|nose-scale-vert-incr', d('nez')*1.1+u(.16)); x('nose-scale-horiz-decr|nose-scale-horiz-incr', d('nezl')*1.6+u(.12)); x('nose-point-width-decr|nose-point-width-incr', d('nezl')*1.2+u(.25)); x('nose-hump-decr|nose-hump-incr', v['busque']*.8+u(.22)); x('nose-point-down|nose-point-up', u(.22)-(.12 if h else -.15)); x('nose-nostrils-width-decr|nose-nostrils-width-incr', d('nezl')+u(.12)); x('nose-width2-decr|nose-width2-incr', u(.22)); x('nose-curve-concave|nose-curve-convex', u(.20))
    x('chin-height-decr|chin-height-incr', d('menton')*.55+u(.14)); x('chin-width-decr|chin-width-incr', d('menton')*(.6 if h else .2)+u(.16)); x('chin-prominent-decr|chin-prominent-incr', u(.22)+(.12 if h else 0)); x('chin-bones-decr|chin-bones-incr', (d('menton')*.9 if h else -.15)+u(.16))
    if h and r.random() < .25: x('chin-cleft-incr', .5)
    f = ['head-oval', 'head-round', 'head-square', 'head-rectangular', 'head-diamond', 'head-invertedtriangular', 'head-triangular']; pf = A_([.25, .12, .22, .20, .10, .08, .03] if h else [.36, .20, .02, .06, .16, .18, .02]); x(f[int(r.choice(7, p=pf/pf.sum()))], .30+.30*r.random())
    x('mouth-scale-horiz-decr|mouth-scale-horiz-incr', d('bouche')*1.6+u(.12)); x('mouth-upperlip-volume-decr|mouth-upperlip-volume-incr', d('levre')*1.3+u(.16)); x('mouth-lowerlip-volume-decr|mouth-lowerlip-volume-incr', d('levre')*1.3+u(.16)); x('mouth-cupidsbow-incr', .25*r.random()+(.2 if not h else 0)); x('mouth-corner-puller', float(np.clip((v['sourire']-.55)*.72, 0, .80))); x('mouth-trans-down|mouth-trans-up', u(.12)); s_ = float(np.clip((v['sourire']-1)*.45, 0, .3)); x('eye-left-slit', s_); x('eye-right-slit', s_)
    x('*-eye-scale-decr|*-eye-scale-incr', d('oeil')*1.3+u(.14)+(.10 if not h else 0)); x('*-eye-corner1-down|*-eye-corner1-up', u(.22)); x('*-eye-corner2-down|*-eye-corner2-up', u(.22)+(.12 if not h else -.10)-.35*ag); x('*-eye-height2-decr|*-eye-height2-incr', (v['ouv']-.60)*2.2+u(.12)+(.34 if not v['rond'] else .20)); x('*-eye-eyefold-angle-down', max(0, u(.12))+.3*ag); x('*-eye-trans-in|*-eye-trans-out', u(.14)); x('*-eye-bag-incr', .75*ag+max(0, u(.12)))
    x('eyebrows-trans-down|eyebrows-trans-up', (v['arc']-1)*.55+u(.22)-(.15 if h else 0)); x('eyebrows-angle-down|eyebrows-angle-up', u(.35)); x('forehead-nubian-incr', max(0, u(.12))); x('forehead-temple-decr|forehead-temple-incr', u(.2)); x('forehead-scale-vert-decr|forehead-scale-vert-incr', u(.16)); x('*-ear-scale-decr|*-ear-scale-incr', u(.18)+.30*ag); x('*-ear-wing-decr|*-ear-wing-incr', u(.22))
    if v['rond']: x('head-age-decr', .95*v['rond']); x('head-round', .55); x('nose-scale-vert-decr', .5); x('nose-scale-depth-decr', .55); x('chin-height-decr', .35); x('*-cheek-volume-incr', .45); x('*-eye-scale-incr', .35)
    elif not ag: x('head-age-decr', .12 if h else .22)
    if ag: x('mouth-laugh-lines-out', .55*ag); x('neck-double-incr', .3*max(0, d('joue'))+.12*ag)
    for n, k in v.get('vis', {}).items(): x(n, k)
    for n, k in X.items():
        if abs(k) > 1e-4: V += k*A['v:'+n]
    J = {k: V[i].mean(0) for k, i in _js.loads(str(A['jn'])).items()}; cv = lambda P: np.stack([P[..., 0], -P[..., 2], P[..., 1]], -1)*.1
    C = cv(V); J = {k: cv(p) for k, p in J.items()}; Y = C[np.unique(A['F_yeux'])]; c1, r1 = _sphere(Y[Y[:, 0] > 0]); c0, r0 = _sphere(Y[Y[:, 0] < 0]); e = (c0+c1)/2
    T_ = C[np.unique(A['F_tete'])]; ht = T_[:, 2].max()-e[2]; k = v['echelle']*.1105/ht if v['echelle'] else 1.09; C = (C-e)*k; T_ = (T_-e)*k; hau = (T_[:, 2] > .035)&(T_[:, 2] < .075); ymid = (T_[hau, 1].min()+T_[hau, 1].max())/2; dy = .013-ymid; O_ = A_([0, dy, .008]); C += O_
    v.update(ecart=abs(c1[0])*k, ye=float(dy), ze=.008, r_oeil=r1*k); v['J'] = {n: (p-e)*k+O_ for n, p in J.items()}; return C
def _couleurpeau(): c = MAT['peau'].get('c'); return A_(c[:3], float) if c is not None else A_([.85, .55, .36])
class Champ:   # la peau vue comme une glaise : de quoi poser des choses dessus (surf), et lire où elle est
    def __init__(s, V, T, pas=.0022):
        from mathutils.bvhtree import BVHTree
        s.V, s.T = V, T; s.pas = pas; s.mn = A_([-.112, -.150, -.170]); s.n = np.ceil((A_([.112, .135, .145])-s.mn)/pas).astype(int)+1; s.ax = [s.mn[i]+np.arange(s.n[i])*pas for i in range(3)]; s.bvh = BVHTree.FromPolygons(V.tolist(), T.tolist()); s.D = np.full(s.n, 9., 'f4')
        for i, x in enumerate(s.ax[0]):
            for j, z in enumerate(s.ax[2]):
                a = s.bvh.ray_cast((x, -.3, z), (0, 1, 0))[0]
                if a is None: continue
                b = s.bvh.ray_cast((x, .4, z), (0, -1, 0))[0]; s.D[i, :, j] = np.maximum(a[1]-s.ax[1], s.ax[1]-max(b[1], a[1]+.004))
    def ell(s, *a, **k): pass
    def cone(s, *a, **k): pass
    def meche(s, *a, **k): pass
def _oeil(q, c, r, froid=0.):   # le globe humide : la pupille, l'iris rayonné et son bord sombre, le blanc un peu rosé au coin
    b = 0 if q < 0 else 1; n = F_(34, 16); mi = lambda V: np.arccos(np.clip(-(pt_i(V)-c)[:, 1]/r, -1, 1))
    pt_i = lambda V: loc(V, _oeil.TM, _oeil.TT)
    def ti(V): p = pt_i(V)-c; a = np.arccos(np.clip(-p[:, 1]/r, -1, 1)); t = np.arctan2(p[:, 2], p[:, 0]); g = 1+.30*np.sin(t*23+3*np.sin(t*5))*sm((a-.20)/.10); g *= 1-.72*sm((a-.43)/.08); g *= .72+.55*sm((-p[:, 2]/r+.25)/.6); return np.clip(g, 0, 3)[:, None]*A_([1, 1, 1.])
    def tb(V): p = pt_i(V)-c; a = np.arccos(np.clip(-p[:, 1]/r, -1, 1)); k = sm((a-.62)/.6)[:, None]; hz = sm((p[:, 2]/r-.12)/.35)[:, None]; return (1-k*A_([.06, .24, .24]))*(1-.42*hz)
    S = lambda a, t, e=0.: (c[0]+(r+e)*sin(a)*cos(t), c[1]-(r+e)*cos(a), c[2]+(r+e)*sin(a)*sin(t)); As = np.linspace(0, 2*pi, n+1)
    with os_('oeil%d' % b, None, ti): nappe([[S(a, t) for t in As] for a in np.linspace(.185, .50, F_(6, 3))], 'iris1', vers='dehors')
    with os_('oeil%d' % b): nappe([[S(a, t) for t in As] for a in (0, .10, .19)], 'pupO' if 'pupO' in MAT else 'pup', vers='dehors')
    with os_('oeil%d' % b, None, tb): nappe([[S(a, t) for t in As] for a in np.r_[np.linspace(.50, 1.2, F_(6, 4)), 1.9]], 'blancO' if 'blancO' in MAT else 'blanc', vers='dehors')
    with os_('tete'):
        boule(c[0]-.0027*r/.0125, c[1]-r*.985, c[2]+.0036*r/.0125, .0013, 'clair', (1, .4, 1), 8, 5); FOU or boule(c[0]+.0024*r/.0125, c[1]-r*.995, c[2]-.0024*r/.0125, .0006, 'clair', (1, .4, 1), 6, 4)
def brins(L, m, plat=.0009, bout=.25):   # des poils : L = [(points, largeur, normale)] -> des rubans fins, en une seule nappe
    V = []; F = []; o = 0
    for P, w, no in L:
        P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); d = np.cross(T, no); d /= np.linalg.norm(d, axis=-1)[:, None]+1e-12; W = w*np.linspace(1, bout, n)**.6; V.append(np.stack([P-d*W[:, None], P+d*W[:, None]], 1).reshape(-1, 3)); i = np.arange(n-1)*2+o; F.append(np.stack([i, i+1, i+3, i+2], 1)); o += 2*n
    if V: G.add(np.concatenate(V), np.concatenate(F), m, L=9, ang=180)
def _poils_sourcils(v, g, q):
    r = np.random.default_rng(31+int(q)); ec, ze = v['ecart'], v['ze']; K = v['sourcil']; hb = v['z_sourcil']; L = []; ag = v['age']
    f = lambda t, o: surf(g, q*(ec-.0165+.0375*t), hb-.0030*(1-t)**2+.0042*v['arc']*sin(pi*min(1, t*.80))-.0036*t*t+o, .0004 if not LEG else .0013)
    for _ in range(N_(300, 170) if not FOU else 26):
        t = r.random()**.8; w = (.0022+.0022*sin(pi*min(1, t*.80+.16)))*(1-.62*t**1.6)*(.66+.24*K)*(.35+.65*min(1, t/.16)); o = r.uniform(-1, 1)*w; lo = r.uniform(.055, .115); mo = .0022*(1-t)**3*(1+o/w)*.5-o*.60*min(1, t/.25); a, c = f(t, o), f(min(1.1, t+lo), o+mo); mi = (a+c)/2+A_((0, -.0007, 0)); L.append(([a, mi, c], (.00024 if not FOU else .0011)*(1 if not LEG or FOU else 1.7), A_((0, 1., 0))))
    with os_('tete'): brins(L, 'sourcil')
def _teinte_sourcil():   # les sourcils ont la couleur des cheveux, un peu plus sombres (jamais noirs sur un blond)
    if 'cheveu' in MAT and 'sourcil' in MAT: c = A_(MAT['cheveu']['c'][:3]); MAT['sourcil'] = dict(MAT['sourcil'], c=tuple(float(max(.012, x*.62)) for x in c), gr=2)
YEUX = (('#5a3418', 34), ('#3a2012', 22), ('#7a5a2a', 14), ('#5c6e3c', 10), ('#5f86a6', 13), ('#7d8a92', 7))   # marron, brun, noisette, vert, bleu, gris
def _regard(v, noir_):   # la couleur des yeux et le teint, chacun les siens
    r = np.random.default_rng(zlib.crc32(('yeux'+NOM).encode())); p = A_([q[1]*(1 if noir_ > .33 or i < 2 else .02)*(1 if i < 2 or max(v.get('org', (0, 0))) < .3 else .01) for i, q in enumerate(YEUX)], float); MAT['iris1'] = dict(MAT['iris1'], c=lin(v.get('yeux') or YEUX[int(r.choice(len(YEUX), p=p/p.sum()))][0]))
    if v.get('teint_libre', True) and noir_ > .33: k = r.normal()*.06; MAT['peau'] = dict(MAT['peau'], c=tuple(float(np.clip(x*(1+k*q), 0, 1)) for x, q in zip(MAT['peau']['c'][:3], (.6, 1.1, 1.5))))
    if 'taches' not in v and noir_ > .45 and r.random() < .16: v['taches'] = True
def visage(o):   # -> le repère de la tête et la peau (g), comme l'ancienne ; tout le reste (chapeaux, lunettes, cheveux) se pose dessus
    _teinte_sourcil(); v = {**VIS, 'echelle': 1., **o}; A = _ad(); S = v['sc']; TM, TT = np.eye(3)*S, A_([0, -.006, v['zc']]); h, ag = v['homme'], v['age']; ch_ = _couleurpeau(); noir_ = float(ch_@A_([.3, .6, .1])); _regard(v, noir_); ch_ = _couleurpeau(); C = forme_tete(v, noir_)
    ec, ye, ze, re_ = v['ecart'], v['ye'], v['ze'], v['r_oeil']; niv = 0 if LEG else 1; Wt = np.c_[A['mach'], A['paup'], A['levre']]
    u, Ft = _garde(C, A['F_tete']); V, T, W = _sousdiv(C[u], Ft, Wt[u], niv)
    if FOU: V, T, W = _sousdiv(V, T, W, -.24)
    # le cou : redressé pour entrer dans le col, à la place de l'ancien
    zb = V[:, 2].min(); men = float(V[np.abs(V[:, 0]) < .012][:, 2][V[np.abs(V[:, 0]) < .012][:, 1] < ye-.012].min()) if ((np.abs(V[:, 0]) < .012)&(V[:, 1] < ye-.012)).any() else -.115; v['men'] = men; J = v['J']; n0, n1 = J['neck01'], J['head']; bas_ = (1.400-TT[2])/S
    def cou_(P):
        P = P.copy(); t = sm((n1[2]+.005-P[:, 2])/max(.02, n1[2]-n0[2]+.02)); y = n1[1]+(n0[1]-n1[1])*np.clip((n1[2]-P[:, 2])/(n1[2]-n0[2]), 0, 1.6); av = np.clip((P[:, 1]-(-.03))/.03, 0, 1)*0+1; P[:, 1] += t*(.014-y)*av; r_ = .0600 if h else .0515; q = np.hypot(P[:, 0], P[:, 1]-.014); k = sm((n0[2]+.018-P[:, 2])/.03); f = np.where(q > r_, (r_+(q-r_)*.0)/np.maximum(q, 1e-9), 1); f = 1+(f-1)*k; P[:, 0] *= f; P[:, 1] = .014+(P[:, 1]-.014)*f; b2 = P[:, 2] < n0[2]; z0 = n0[2]; P[b2, 2] = z0-(z0-P[b2, 2])*max(0, (z0-bas_))/max(1e-6, z0-zb) if z0 > bas_ else P[b2, 2]; return P
    V = cou_(V); os_nu = v.get('oreilles', True)
    zm = float((W[:, 3]*V[:, 2]*(V[:, 1] < ye)).sum()/(W[:, 3]*(V[:, 1] < ye)).sum()); lv = V[(W[:, 3] > .5)&(V[:, 1] < ye)]; bo = float(np.abs(lv[:, 0]).max())*.94; v.update(zm=zm, bo=bo, TM=TM, TT=TT)
    g = Champ(V, T, .0022 if not LEG else .0032); v['g'] = g
    fr = [float(surf(g, 0, z)[1]) for z in np.linspace(ze+.012, ze+.036, 9)]; v['z_sourcil'] = ze+.0188*(re_/.0132)+.0028*(v['arc']-1)+(.0 if h else .0016)
    tl = lambda P: loc(P, TM, TT); from mathutils.kdtree import KDTree; kd = KDTree(len(V)); [kd.insert(p, i) for i, p in enumerate(V)]; kd.balance(); id_ = {}
    def ix(P): k = (len(P), float(P[0, 0]), float(P[-1, 1])); id_[k] = id_[k] if k in id_ else A_([kd.find(p)[1] for p in tl(P)]); return id_[k]
    def wm(P):
        p = tl(P); w = W[ix(P)]; o2 = np.full(len(p), IO['machoire']); k = np.clip(w[:, 0], 0, 1)
        for i in (0, 1): s = w[:, 1+i]*.62 > k; o2 = np.where(s, IO['paup%d' % i], o2); k = np.where(s, np.clip(w[:, 1+i]*.62, 0, 1), k)
        nk = sm((n1[2]-.030-p[:, 2])/.050)*sm((p[:, 1]+.055)/.03); s = nk > k; return np.where(s, IO['buste'], o2), np.where(s, nk, k)
    cl = A_((.62, .22, .19)) if not h else ch_*A_([.86, .62, .60]); cl = A_(MAT['levre']['c'][:3], float) if ('levre' in MAT and not h and 'c' in MAT['levre']) else cl
    if v['rond']: cl = ch_*A_([.92, .60, .58])
    if noir_ < .22: cl = ch_*A_([1.02, .72, .74])
    def ts(P):
        p = tl(P); w = W[ix(P)]; Q = np.ones((len(p), 3)); gs = lambda c, r: np.exp(-(((p-A_(c))/A_(r))**2).sum(1))[:, None]; f = (.62 if h else .85)*(1 if noir_ > .25 else .45)
        for q in S2:
            Q *= 1-f*.36*gs((q*.040, ye-.012, zm+.030), (.019, .040, .017))*A_([.05, .80, .72]); Q *= 1-f*.30*gs((q*.082, .010, -.006), (.016, .03, .028))*A_([0, .8, .7]); Q *= 1-.30*gs((q*ec*.98, ye-.012, ze-.0155), (.0125, .02, .0050))*A_([.55, .85, .70])*(.5+ag); Q *= 1-.22*gs((q*ec*1.02, ye-.012, ze+.0105), (.0165, .02, .0055))*A_([.45, .85, .80]); Q *= 1-.30*gs((q*(ec-.0155), ye-.01, ze-.002), (.0040, .02, .005))*A_([.1, .9, .7])
        nz = surf(g, 0, ze-.030)[1]; Q *= 1-f*.30*gs((0, nz, ze-.032), (.012, .016, .010))*A_([0, .8, .7]); Q *= 1-.10*gs((0, ye, zm-.020), (.02, .03, .005))
        if h: b = sm((zm+.026-p[:, 2])/.018)*sm((p[:, 2]-men+.030)/.03)*sm((.012-p[:, 1])/.040)*(1-sm((np.abs(p[:, 2]-zm)-.0)/.008 < 0)); k_ = .11+.30*v.get('mal_rase', 0); Q *= 1-(k_*b)[:, None]*A_([1.1, .92, .72])
        if v['barbe']: bb = sm((zm+.022-p[:, 2])/.010)*sm((p[:, 2]-men+.022)/.02)*sm((-p[:, 1]-.0)/.030)*(np.abs(p[:, 0]) < .050); Q *= 1-(.35*bb)[:, None]*A_([.7, .85, 1])
        if v['rase']: Q *= 1-(.12*sm((p[:, 1]+.040)/.05)*sm((p[:, 2]-.018)/.03))[:, None]*A_([1.1, .9, .6])
        if ag: Q *= 1-(.05*ag*np.sin(p[:, 0]*230+9*np.sin(p[:, 2]*60))*np.sin(p[:, 2]*250+7*np.sin(p[:, 0]*50)))[:, None]*A_([.5, 1, 1.1])
        k = sm((w[:, 3]-.42)/.34)[:, None]*(p[:, 1] < ye)[:, None]; Q = Q*(1-k)+k*np.clip(cl/np.maximum(ch_, .02), .10, 1.6)
        Q *= (1+.020*np.sin(p[:, 0]*310)*np.sin(p[:, 1]*270+1)*np.sin(p[:, 2]*290))[:, None]
        if v.get('taches') and not FOU:
            Rt = np.random.default_rng(5)
            for _ in range(46): q = Rt.random(3); Q *= 1-.34*gs(((q[0]-.5)*.095, ye-.020+.020*abs(q[0]-.5)*2, ze-.038+.032*q[1]), .0013+.0008*q[2])*A_([.5, 1, 1.2])
        return Q
    G.objet('tete'); _oeil.TM, _oeil.TT = TM, TT
    with G.at(0, TT[1], TT[2], sc=S):
        with os_('tete', wm, ts): G.add(V, T, 'peau', L=9, ang=180)
        for q in S2: c_ = A_([q*ec, ye, ze]); _oeil(q, c_, re_)
        for n, b in (('dents_h', 'tete'), ('dents_b', 'machoire'), ('langue', 'machoire')):
            if FOU: continue
            u, f = _garde(C, A['F_'+n]); P, t_, _ = _sousdiv(C[u], f, np.zeros((len(u), 1)), 0 if LEG else 1)
            with os_(b): G.add(P, t_, 'dent' if n != 'langue' else 'rose', L=9, ang=80)
        if not FOU:
            u, f = _garde(C, A['F_cils']); P, t_, _ = _sousdiv(C[u], f, np.zeros((len(u), 1)), 0); 
            def wc_(X): p = tl(X); up = p[:, 2] > ze-.002; return np.where(p[:, 0] > 0, IO['paup1'], IO['paup0']), np.where(up, .62, 0.)
            co = []; r = np.random.default_rng(3)
            for q in S2:   # les cils, un à un
                for k in range(N_(64, 26)):
                    a = -1+2*(k+.5)/N_(64, 26); 
                    for hb in (1, 0):
                        z_ = ze; cand = P[(np.sign(P[:, 0]) == q)&((P[:, 2] > ze) == bool(hb))]
                        if len(cand) < 4: continue
                        x_ = q*ec+a*(np.ptp(cand[:, 0])/2)*.96; d = np.abs(cand[:, 0]-x_); s = cand[d < .0042]
                        if len(s) < 2: continue
                        o_ = np.argsort(s[:, 1]); n2 = max(1, len(s)//3); p1 = s[o_[:n2]].mean(0); p0 = s[o_[-n2:]].mean(0); p0[0] = p1[0] = x_; e_ = p1-p0; lo = ((.62 if h else 1.05)*(1+.25*a*q) if hb else .38)*v.get('cil', 1.)*(.50 if v['rond'] else .82)*r.uniform(.72, 1.15); co.append(([p0, p0+e_*.55*lo+A_([a*.0007, 0, (-.0004 if hb else .0002)]), p0+e_*lo+A_([a*.0024+r.normal()*.0004, 0, .0016*hb])], .00020*(1.35 if LEG else 1), A_((0, .4, 1.))))
            with os_('tete', wc_): brins(co, 'pup', bout=.2)
        for q in S2: _poils_sourcils(v, g, q)
        if v['barbe']:
            Rb = np.random.default_rng(7); L = []; n_ = N_(2600, 800) if not FOU else 60
            for _ in range(60000):
                if len(L) >= n_: break
                x, z = Rb.uniform(-.052, .052), Rb.uniform(men-.004, zm+.024); d_ = _barbe(x, z, zm, bo, men)
                if Rb.random() > d_: continue
                p = surf(g, x, z); 
                if p[1] > -.012: continue
                m_ = z > zm; lo = Rb.uniform(.004, .008); d = A_((x*7+Rb.normal()*.25, 0, -1.)) if m_ else A_((-x*2.0+Rb.normal()*.3, 0, -1.)); d /= np.linalg.norm(d); q_ = surf(g, x+d[0]*lo, max(men-.006, z+d[2]*lo)); L.append(([p, (p+A_([q_[0], min(q_[1], p[1]+.004), q_[2]]))/2+A_((0, -.0022, 0)), A_([q_[0], min(q_[1], p[1]+.004)-.0022, q_[2]])], .00034*(1.7 if LEG else 1)*(4 if FOU else 1), A_((0, 1., 0))))
            with os_('tete', wm): brins(L[::2], 'poil' if 'poil' in MAT else 'cheveu'); brins(L[1::2], 'poil2' if 'poil2' in MAT else 'cheveu')
        if v['lunettes']:
            with os_('tete'): lunettes_(v, 'acier')
    return v
def _barbe(x, z, zm, bo, men):   # la moustache, la mouche, le bouc
    x = abs(x); mo = (abs(z-zm-.0110-.004*float(np.exp(-(x/.005)**2))*0) < .0065-.12*max(0, x-.012))*(x < bo+.006)*(.4 if x < .002 else 1.); r = np.hypot(x/(bo+.004), (z-(zm+men)/2+.002)/((zm-men)/2+.002)); bo_ = (r < 1.12)*(r > (.72 if z > zm-.012 else 0))*(z < zm+.004)*(1 if abs(z-zm) > .007 or x > bo else 0); return float(max(mo, bo_))
def lunettes_(v, m, R=(.0235, .0205), e=.0011, teinte=None):
    g = v['g']; ec, ye, ze = v['ecart'], v['ye'], v['ze']; av = lambda x, z: surf(g, x, z)[1]; yb = av(0, ze+.004); yf = min(yb-.0025, min(av(q*(ec+dx), ze+dz) for q in S2 for dx in (-.012, 0, .012) for dz in (-.014, .013))-.0040); 
    f = lambda q, t: (q*ec+R[0]*cos(t), yf+.0050*max(0, (cos(t)*q))**2, ze-.002+R[1]*sin(t))
    for q in S2:
        tube([f(q, t) for t in np.linspace(0, 2*pi, F_(40, 18))], e, m, 6); a = f(q, .25 if q > 0 else pi-.25); xo = q*.0785; lisr([a, (q*(ec+R[0]+.004), yf+.012, ze+.003), (xo, -.030, ze+.004), (q*.0805, .012, ze+.003), (q*.0800, .030, ze-.014)], [e, e*1.1, e, e, e*.8], m, 5, 5)
        if teinte: nappe([[(q*ec+R[0]*s*cos(t), yf+.0050*max(0, s*cos(t)*q)**2-.0006*(1-s), ze-.002+R[1]*s*sin(t)) for t in np.linspace(0, 2*pi, F_(30, 16))] for s in (.001, .5, .98)], teinte, double=True)
    lisr([f(-1, .35), (0, yf-.0012, ze+.0070), f(1, pi-.35)], e, m, 6, 6)
def cou(v, m='peau', z0=1.40):
    if m != 'peau' or 'J' not in v: cou0(v, m, z0)

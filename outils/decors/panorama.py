# Paris en 1990 vu de la butte Montmartre : des îlots haussmanniens par milliers, chaque monument à sa vraie place et à sa vraie taille ; rendu tout autour, de jour et de nuit
#   python panorama.py <dossier> [largeur] [échantillons]     x : est, y : nord, z : haut, en mètres ; l'œil est au Sacré-Cœur, 95 m au-dessus de la ville
import sys, os, time, math, numpy as np, bpy; from PIL import Image
OUT = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 8192; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 24; TMP = os.environ.get('TMPDIR', '/tmp'); t0 = time.time(); pi = math.pi; R = np.random.default_rng(75018); CEN = None; LA0, LA1 = -20., 8.
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
class M:   # un maillage qu'on remplit : sommets, faces, couleurs, coordonnées de façade
    def __init__(s): s.V, s.F, s.C, s.U = [], [], [], []
    def q(s, P, c, u=None): n = len(s.V); s.V += [tuple(p) for p in P]; s.F.append(tuple(range(n, n+len(P)))); s.C += [c]*len(P); s.U += u or [(-9, -9)]*len(P)
    def boite(s, x0, x1, y0, y1, z0, z1, c, haut=None, fac=0, base=True):
        for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): L = math.dist(a, b); o = R.integers(99)*10.4; s.q([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], c, [(o, 0), (o+L, 0), (o+L, z1-z0), (o, z1-z0)] if fac else None)
        s.q([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], haut or c)
    def tour(s, x, y, P, c, n=24, a0=0.):   # un solide de révolution
        A = [a0+2*pi*i/n for i in range(n+1)]
        for (r0, z0), (r1, z1) in zip(P, P[1:]): [s.q([(x+r0*math.cos(a), y+r0*math.sin(a), z0), (x+r0*math.cos(b), y+r0*math.sin(b), z0), (x+r1*math.cos(b), y+r1*math.sin(b), z1), (x+r1*math.cos(a), y+r1*math.sin(a), z1)], c(i) if callable(c) else c) for i, (a, b) in enumerate(zip(A, A[1:]))]
    def poutre(s, p, q, e, c): p, q = np.array(p, float), np.array(q, float); d = q-p; d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u); K = [(u+v)*e, (u-v)*e, (-u-v)*e, (v-u)*e]; [s.q([p+K[i], p+K[(i+1) % 4], q+K[(i+1) % 4], q+K[i]], c) for i in range(4)]
    def toit(s, x0, x1, y0, y1, z, h, e, c):   # un comble : les pans, le faîte
        s.q([(x0, y0, z), (x1, y0, z), (x1-e, (y0+y1)/2, z+h), (x0+e, (y0+y1)/2, z+h)], c); s.q([(x1, y1, z), (x0, y1, z), (x0+e, (y0+y1)/2, z+h), (x1-e, (y0+y1)/2, z+h)], c); s.q([(x0, y1, z), (x0, y0, z), (x0+e, (y0+y1)/2, z+h)], c); s.q([(x1, y0, z), (x1, y1, z), (x1-e, (y0+y1)/2, z+h)], c)
    def fini(s, nom, mat):
        if CEN: V = np.array(s.V); c = np.array([0, 0, 0] if abs(V[:, :2].mean(0)).max() < 50 else [*CEN[:2], 0]); s.V = [tuple(q) for q in (V-c)*CEN[2]+c]
        me = bpy.data.meshes.new(nom); me.from_pydata(s.V, [], s.F); a = me.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.array(s.C, 'f4'), np.ones(len(s.C), 'f4')].ravel()); l = me.uv_layers.new(name='u'); I = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', I); l.data.foreach_set('uv', np.array(s.U, 'f4')[I].ravel()); me.materials.append(mat); return me
# ---------- la façade : deux travées, un étage ; et les fenêtres allumées, tirées au sort
n = 52; F = np.ones((62, n, 3))*.97; F[:4] *= .80; F[4:6] *= 1.06
for x in (13, 39): F[10:50, x-6:x+6] = (.20, .23, .28); F[10:50, x-1:x+1] = (.62, .62, .60); F[28:30, x-6:x+6] = (.62, .62, .60); F[8:22, x-8:x+8:2] *= .45; F[50:53, x-8:x+8] = 1.08; F[10:50, x-9:x-6] *= .93; F[10:50, x+6:x+9] *= .93
F = np.tile(F, (4, 4, 1)); A = np.ones((*F.shape[:2], 4), 'f4'); A[..., :3] = np.clip(F, 0, 1)
def image(nom, a, nc=False): h, w = a.shape[:2]; i = bpy.data.images.new(nom, w, h, float_buffer=False); nc and setattr(i.colorspace_settings, 'name', 'Non-Color'); i.pixels.foreach_set(a.astype('f4').ravel()); i.update(); i.pack(); return i
I1 = image('fac', A); N_ = np.zeros((64*8, 64*8, 4), 'f4'); N_[..., 3] = 1
for i in range(64):
    for j in range(64):
        if R.random() < .34: N_[i*8+1:i*8+7, j*8+2:j*8+6, :3] = np.array([(1, .74, .36), (1, .84, .55), (1, .66, .28), (.86, .92, 1)][R.choice(4, p=(.45, .3, .2, .05))])*R.uniform(.35, 1)
I2 = image('nuit', N_)
def matiere(nom, fac=True, lum=0.):
    m = bpy.data.materials.new(nom); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; B = N['Principled BSDF']; B.inputs['Roughness'].default_value = .85; at = N.new('ShaderNodeAttribute'); at.attribute_name = 'teinte'; c = at.outputs['Color']; uv = N.new('ShaderNodeUVMap'); uv.uv_map = 'u'; sp = N.new('ShaderNodeSeparateXYZ'); K.new(uv.outputs[0], sp.inputs[0]); g = N.new('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = -5; K.new(sp.outputs[0], g.inputs[0])
    if fac:
        def tex(im, ex, ey, it): mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (ex, ey, 1); K.new(uv.outputs[0], mp.inputs[0]); t = N.new('ShaderNodeTexImage'); t.image = im; t.interpolation = it; K.new(mp.outputs[0], t.inputs[0]); return t.outputs[0]
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; K.new(g.outputs[0], x.inputs[0]); K.new(c, x.inputs[6]); K.new(tex(I1, 1/20.8, 1/12.4, 'Linear'), x.inputs[7]); c = x.outputs[2]; y = N.new('ShaderNodeMix'); y.data_type = 'RGBA'; K.new(g.outputs[0], y.inputs[0]); y.inputs[6].default_value = (0, 0, 0, 1); K.new(tex(I2, 1/166.4, 1/198.4, 'Closest'), y.inputs[7]); K.new(y.outputs[2], B.inputs['Emission Color'])
    elif lum: K.new(c, B.inputs['Emission Color'])
    K.new(c, B.inputs['Base Color']); B.inputs['Emission Strength'].default_value = 0; m['lum'] = 2.6 if fac else lum; return m
VILLE, MONU, TOUR = matiere('ville'), matiere('monument', False, .34), matiere('tour', False, 2.4); VERT = matiere('nature', False, .006); RUE = matiere('rue', False, .5); RUE.node_tree.links.remove(RUE.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].links[0]); RUE.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (.30, .15, .045, 1); LAMPE = matiere('lampe', False, 9.); OBJ = lambda me, x=0, y=0, a=0., s=1.: (lambda o: (setattr(o, 'location', (x, y, 0)), setattr(o, 'rotation_euler', (0, 0, a)), setattr(o, 'scale', (s, s, 1) if not isinstance(s, tuple) else s), col.objects.link(o)))(bpy.data.objects.new('o', me))
PIERRE = [(.72, .64, .50), (.78, .70, .56), (.66, .57, .44), (.82, .76, .64), (.70, .60, .46), (.76, .71, .62)]; ZINC = [(.30, .34, .40), (.36, .40, .46), (.26, .29, .35), (.33, .35, .38)]; TUILE = (.42, .22, .15); POT = (.62, .26, .14)
# ---------- les îlots : une couronne d'immeubles autour des cours, chacun sa hauteur, son comble, ses souches de cheminées
def immeuble(m, x0, x1, p, a, h):   # dans le repère d'un côté de l'îlot : la façade en y = 0, la profondeur vers +y
    c = PIERRE[R.integers(6)]; z = ZINC[R.integers(4)] if R.random() < .93 else TUILE; ca, sa = math.cos(a[2]), math.sin(a[2]); f = lambda x, y, q: (a[0]+x*ca-y*sa, a[1]+x*sa+y*ca, q); o = R.integers(16)*10.4; oh = R.integers(9)*3.1
    m.q([f(x0, 0, 0), f(x1, 0, 0), f(x1, 0, h), f(x0, 0, h)], c, [(o, oh), (o+x1-x0, oh), (o+x1-x0, oh+h), (o, oh+h)]); m.q([f(x1, p, 0), f(x0, p, 0), f(x0, p, h), f(x1, p, h)], tuple(q*.92 for q in c), [(o, oh), (o+x1-x0, oh), (o+x1-x0, oh+h), (o, oh+h)])
    for x, s in ((x0+.08, 1), (x1-.08, -1)): m.q([f(x, 0, 0), f(x, p, 0), f(x, p, h), f(x, p-1.6, h+4.2), f(x, p/2, h+5.6), f(x, 1.6, h+4.2), f(x, 0, h)][::s], tuple(q*.9 for q in c))
    for y0, z0, y1, z1, k in ((0, 0, 1.6, 4.2, .82), (1.6, 4.2, p/2, 5.6, 1.12), (p, 0, p-1.6, 4.2, .82), (p-1.6, 4.2, p/2, 5.6, 1.12)): m.q([f(x0, y0, h+z0), f(x1, y0, h+z0), f(x1, y1, h+z1), f(x0, y1, h+z1)], tuple(q*k for q in z))
    for i in range(int((x1-x0)/3.4)): x = x0+(i+.5)*(x1-x0)/int((x1-x0)/3.4); m.q([f(x-.7, .3, h+.8), f(x+.7, .3, h+.8), f(x+.7, .3, h+3.1), f(x-.7, .3, h+3.1)], (.16, .19, .24)); m.q([f(x-.9, .25, h+3.1), f(x+.9, .25, h+3.1), f(x+.9, 1.7, h+3.4), f(x-.9, 1.7, h+3.4)], c)   # les lucarnes
    y = p*R.uniform(.3, .5); X = x1-.3; [m.q(P, (.60, .46, .34)) for P in ([f(X-.4, y-2.4, h+3), f(X+.4, y-2.4, h+3), f(X+.4, y-2.4, h+8), f(X-.4, y-2.4, h+8)], [f(X+.4, y-2.4, h+3), f(X+.4, y+2.4, h+3), f(X+.4, y+2.4, h+8), f(X+.4, y-2.4, h+8)], [f(X-.4, y+2.4, h+3), f(X-.4, y-2.4, h+3), f(X-.4, y-2.4, h+8), f(X-.4, y+2.4, h+8)], [f(X+.4, y+2.4, h+3), f(X-.4, y+2.4, h+3), f(X-.4, y+2.4, h+8), f(X+.4, y+2.4, h+8)])]
    for i in range(5): q = y-2.+i; [m.q([f(X-.25*s, q-.2*t, h+8), f(X+.25*s, q-.2*t, h+8), f(X+.25*s, q-.2*t, h+9), f(X-.25*s, q-.2*t, h+9)] if s else 0, POT) for s, t in ((1, 1), (-1, -1))]; m.q([f(X-.25, q+.2, h+8), f(X-.25, q-.2, h+8), f(X-.25, q-.2, h+9), f(X-.25, q+.2, h+9)], POT)
def ilot(L, D):
    m = M(); p = 11.5; H0 = R.uniform(16.5, 21)
    for a, l in (((-L/2, -D/2, 0), L), ((L/2, -D/2, pi/2), D), ((L/2, D/2, pi), L), ((-L/2, D/2, 3*pi/2), D)):
        x = 0
        while x < l-6: w = min(R.uniform(11, 20), l-x); w = l-x if l-x-w < 8 else w; immeuble(m, x, x+w, p, a, H0+R.choice((-3.1, 0, 0, 0, 1.2, 3.1))); x += w
    if D > 60: a = (-L/2+18, -5, 0); x = 0; l = L-36; [immeuble(m, i*l/3, (i+1)*l/3-.0, 10, a, H0-R.uniform(3, 7)) for i in range(3)]
    return m.fini('ilot', VILLE)
TAILLES = [(L, D) for L in (62, 84, 108) for D in (44, 66)]; ILOTS = {t: [ilot(*t) for _ in range(3)] for t in TAILLES}; print('ilots', round(time.time()-t0), flush=True)
from mathutils import noise, Vector as Ve
def arbre(g):   # un feuillage en paquets : quatre boules bosselées, plus claires dessus, creuses entre elles
    q = np.random.default_rng(g); m = M(); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4); o = bpy.context.object; V0 = [v.co.copy() for v in o.data.vertices]; F0 = [tuple(f.vertices) for f in o.data.polygons]; bpy.data.objects.remove(o)
    for c, r in [((0, 0, .1), .72)]+[((.5*math.cos(a), .5*math.sin(a), q.uniform(-.2, .3)), q.uniform(.40, .56)) for a in np.arange(5)*1.257+q.random()]:
        P = []; C = []
        for v in V0: k = noise.fractal(v*4.5+Ve((g*7+c[0]*9, c[1]*9, 0)), 1., 2., 3); P.append(tuple(Ve(c)+v*r*(1+.30*k))); t = .55+.55*(P[-1][2]+.6)/1.4+.55*k; C.append((.115*t, .19*t, .055*t))
        n = len(m.V); m.V += P; m.C += C; m.U += [(-9, -9)]*len(P); m.F += [tuple(n+i for i in f) for f in F0]
    me = m.fini('arbre', VERT); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); return me
ARBRES = [arbre(g) for g in range(4)]
geo = lambda la, lo: ((lo-2.3431)*73170., (la-48.8867)*111200.)
MO = dict(eiffel=(48.8584, 2.2945, 130), montp=(48.8421, 2.3220, 90), inval=(48.8551, 2.3125, 110), panth=(48.8462, 2.3460, 80), nd=(48.8530, 2.3499, 95), opera=(48.8719, 2.3316, 95), beaub=(48.8607, 2.3522, 100), arc=(48.8738, 2.2950, 90), eust=(48.8634, 2.3451, 65), trin=(48.8771, 2.3319, 45), sulp=(48.8510, 2.3348, 70), louvre=(48.8611, 2.3358, 150), vinc=(48.8787, 2.3520, 50), garen=(48.8806, 2.3551, 110), augu=(48.8761, 2.3190, 45), madel=(48.8700, 2.3245, 60), jacq=(48.8580, 2.3490, 30), grandp=(48.8661, 2.3125, 110), tuil=(48.8637, 2.3275, 190), luxe=(48.8462, 2.3371, 260), concorde=(48.8656, 2.3212, 110), zamansky=(48.8470, 2.3555, 60), bast=(48.8530, 2.3691, 45), opbast=(48.8522, 2.3703, 60), bercy=(48.8400, 2.3790, 90)); POS = {k: (*geo(a, b), r) for k, (a, b, r) in MO.items()}
# ---------- la ville : des quartiers qui ont chacun leur sens, des boulevards plantés entre eux, la Seine
SEINE = np.array([geo(*p) for p in ((48.8300, 2.4000), (48.8440, 2.3690), (48.8530, 2.3530), (48.8585, 2.3410), (48.8625, 2.3215), (48.8640, 2.3060), (48.8600, 2.2920), (48.8480, 2.2780), (48.8380, 2.2660), (48.8300, 2.2500))])
def dseine(P): d = np.full(len(P), 9e9); [d.__setitem__(slice(None), np.minimum(d, np.linalg.norm(P-(a+np.clip(((P-a)@(b-a))/((b-a)@(b-a)), 0, 1)[:, None]*(b-a)), axis=1))) for a, b in zip(SEINE, SEINE[1:])]; return d
GR = np.array([(x, y) for x in np.arange(-6600, 6600, 620) for y in np.arange(-7200, 3400, 620)])+R.uniform(-230, 230, (22*18, 2))[:len([0 for x in np.arange(-6600, 6600, 620) for y in np.arange(-7200, 3400, 620)])]; nb = na = 0; TREES = []
for k, g in enumerate(GR):
    d0 = np.linalg.norm(g)
    if d0 > 6900: continue
    a = R.uniform(0, pi/2); L, D = TAILLES[R.integers(6)]; e = R.uniform(11, 15); P = np.array([(i*(L+e), j*(D+e)) for i in range(-9, 10) for j in range(-13, 14)], float); c, s = math.cos(a), math.sin(a); P = P@np.array([[c, s], [-s, c]])+g; de = np.linalg.norm(P[:, None]-GR[None], axis=2); de.sort(axis=1); me_ = np.argmin(np.linalg.norm(P[:, None]-GR[None], axis=2), axis=1) == k; r = np.linalg.norm(P, axis=1); bord = de[:, 1]-de[:, 0]
    ok = me_ & (r > 260) & (r < 6900) & (bord > 62) & (dseine(P) > 95+D/2)
    for x, y, q in POS.values(): ok &= np.hypot(P[:, 0]-x, P[:, 1]-y) > q+L*.45
    for x, y in P[ok]: OBJ(ILOTS[(L, D)][R.integers(3)], x, y, a+(pi if R.random() < .5 else 0)); nb += 1
    for x, y in P[me_ & (bord <= 62) & (bord > 0) & (r > 260) & (r < 3000)]: TREES += [(x+dx, y+dy) for dx, dy in R.uniform(-38, 38, (9, 2))]
for k, f in (('tuil', 1.), ('luxe', 1.)): x, y, q = POS[k]; TREES += [(x+q*r*math.cos(a), y+q*r*math.sin(a)*(.45 if k == 'tuil' else 1)) for r, a in zip(np.sqrt(R.random(230)), R.uniform(0, 2*pi, 230))]
TREES += [(x, y) for x, y in zip(R.uniform(-520, 520, 700), R.uniform(-400, -150, 700))]
for x, y in TREES: s = R.uniform(4.5, 7.5); OBJ(ARBRES[R.integers(4)], x, y, R.uniform(0, 6), (s, s, 1)); o = col.objects[-1]; o.scale = (s, s, s*1.1); o.location.z = s*1.1
lp = M(); lp.tour(0, 0, [(.01, 6.2), (.55, 6.7), (.01, 7.3)], (1, .66, .30), 6); lp = lp.fini('lampe', LAMPE); [OBJ(lp, x+R.uniform(-9, 9), y+R.uniform(-9, 9)) for x, y in TREES[::2]]   # les réverbères des boulevards
for _ in range(900):   # la banlieue et les tours des arrondissements du bord : barres et tours claires de l'après-guerre
    a, r = R.uniform(0, 2*pi), R.uniform(5200, 11500); x, y = r*math.sin(a), r*math.cos(a); m = M(); h = R.choice((28, 36, 50, 85), p=(.5, .3, .15, .05)); c = R.uniform(.55, .85); m.boite(-9 if h > 40 else -40, 9 if h > 40 else 40, -8, 8, 0, h, (c, c*.98, c*.94), fac=1); OBJ(m.fini('barre', VILLE), x, y, R.uniform(0, 3))
print(nb, 'îlots,', len(TREES), 'arbres', round(time.time()-t0), flush=True)
sol = M(); sol.q([(-16000, -16000, 0), (16000, -16000, 0), (16000, 16000, 0), (-16000, 16000, 0)], (.17, .17, .17)); OBJ(sol.fini('sol', RUE)); eau = M()
for a, b in zip(SEINE, SEINE[1:]): d = (b-a)/np.linalg.norm(b-a); v = np.array([-d[1], d[0]])*65; eau.q([(*(a-v), .5), (*(b-v), .5), (*(b+v), .5), (*(a+v), .5)], (.16, .22, .20))
OBJ(eau.fini('eau', VERT)); col_ = M(); A = np.linspace(0, 2*pi, 241); HH = 55+38*np.sin(A*3+1)+22*np.sin(A*7+.4)+14*np.sin(A*17); [col_.q([(9500*math.sin(a), 9500*math.cos(a), 0), (9500*math.sin(b), 9500*math.cos(b), 0), (13000*math.sin(b), 13000*math.cos(b), h1), (13000*math.sin(a), 13000*math.cos(a), h0)], (.16, .21, .14)) for a, b, h0, h1 in zip(A, A[1:], HH+60, HH[1:]+60)]; OBJ(col_.fini('collines', VERT))
# ---------- les monuments
PI_, OR_, ARD, FER = (.80, .74, .62), (.95, .66, .20), (.24, .28, .34), (.34, .24, .16)
CEN = None; GRAND = dict(eiffel=1.5, garen=1.15, louvre=1., beaub=1.25, inval=1.35, grandp=1.2, nd=1.5)
def lieu(k): global CEN; x, y, _ = POS[k]; CEN = (x, y, GRAND.get(k, 1.6)); return x, y   # (un peu plus grands que nature : on les cherche tous du regard)
def dome(m, x, y, r, z0, zt, h, c, lant=.12, n=24, cote=None): m.tour(x, y, [(r, z0), (r, zt)], PI_, n); [m.tour(x+r*1.06*math.cos(a), y+r*1.06*math.sin(a), [(r*.055, z0), (r*.055, zt*.96+z0*.04)], (.9, .85, .74), 6) for a in np.arange(n)*2*pi/n]; m.tour(x, y, [(r*1.10, zt), (r*1.10, zt+r*.10), (r*.98, zt+r*.12)], PI_, n); m.tour(x, y, [(r*.98*math.cos(t), zt+r*.12+h*math.sin(t)) for t in np.linspace(0, pi/2-.18, 10)], (lambda i: tuple(q*(1.15 if i % 2 else .8) for q in cote)) if cote else c, n); z = zt+r*.12+h*.98; m.tour(x, y, [(r*lant*1.3, z), (r*lant*1.3, z+r*.35), (r*lant*1.6, z+r*.36), (r*lant*.8, z+r*.6), (.01, z+r*1.25)], cote or c, 10)
m = M(); x, y = lieu('eiffel'); prof = lambda z: np.interp(z, [0, 20, 40, 57, 80, 115, 150, 200, 276, 300], [62, 51, 41.5, 35, 27, 19.5, 13.5, 8.5, 4.2, 2.6]); lar = lambda z: np.interp(z, [0, 57, 115, 160], [25, 17, 11, 13.4]); ca, sa = math.cos(pi/4), math.sin(pi/4); T_ = lambda a, b, z: (x+a*ca-b*sa, y+a*sa+b*ca, z)
Z = [0, 11, 22, 33, 45, 57, 71, 85, 100, 115]
for sx in (-1, 1):
    for sy in (-1, 1):
        for z0, z1 in zip(Z, Z[1:]):
            K = [[(prof(z)-dx*lar(z), prof(z)-dy*lar(z)) for dx, dy in ((0, 0), (1, 0), (1, 1), (0, 1))] for z in (z0, z1)]
            for i in range(4): a0, b0, a1, b1 = K[0][i], K[0][(i+1) % 4], K[1][i], K[1][(i+1) % 4]; w = lambda p, z: T_(sx*p[0], sy*p[1], z); m.poutre(w(a0, z0), w(a1, z1), 1.0, FER); m.poutre(w(a0, z0), w(b1, z1), .55, FER); m.poutre(w(b0, z0), w(a1, z1), .55, FER); m.poutre(w(a1, z1), w(b1, z1), .6, FER)
for z0, z1 in zip(np.linspace(115, 270, 15), np.linspace(115, 270, 15)[1:]):
    p0, p1 = prof(z0), prof(z1); K = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    for i in range(4): a, b = K[i], K[(i+1) % 4]; m.poutre(T_(a[0]*p0, a[1]*p0, z0), T_(a[0]*p1, a[1]*p1, z1), .95, FER); m.poutre(T_(a[0]*p0, a[1]*p0, z0), T_(b[0]*p1, b[1]*p1, z1), .5, FER); m.poutre(T_(b[0]*p0, b[1]*p0, z0), T_(a[0]*p1, a[1]*p1, z1), .5, FER); m.poutre(T_(a[0]*p1, a[1]*p1, z1), T_(b[0]*p1, b[1]*p1, z1), .5, FER)
for z, r, h in ((55, 37.5, 6), (113, 21.5, 5), (272, 7.5, 6)): m.tour(x, y, [(r*1.36, z), (r*1.42, z+h*.4), (r*1.42, z+h), (.1, z+h)], FER, 4)
for i in range(4):   # les grands arcs du bas
    P_ = [(36*math.cos(t), 8+31*math.sin(t)) for t in np.linspace(0, pi, 19)]; q = 57; u = lambda a, z: {0: T_(a, prof(z), z), 1: T_(a, -prof(z), z), 2: T_(prof(z), a, z), 3: T_(-prof(z), a, z)}[i]; [m.poutre(u(a, z), u(b, w_), 1.1, FER) for (a, z), (b, w_) in zip(P_, P_[1:])]
m.tour(x, y, [(3, 278), (3, 292), (1.2, 296), (.8, 318), (.05, 322)], FER, 8); OBJ(m.fini('eiffel', TOUR))
m = M(); x, y = lieu('montp'); m.boite(-16, 16, -31, 31, 0, 209, (.16, .14, .13), (.2, .2, .2)); [m.boite(-16.4, 16.4, -31+i*6.2-.2, -31+i*6.2+.2, 0, 209, (.30, .26, .22)) for i in range(11)]; [m.boite(-16.3, 16.3, -31.3, 31.3, z, z+.7, (.24, .21, .18)) for z in range(6, 209, 7)]; OBJ(m.fini('montparnasse', MONU), x, y, .6)
m = M(); x, y = lieu('inval'); m.boite(x-28, x+28, y-28, y+28, 0, 34, PI_, ARD); dome(m, x, y, 13.5, 34, 62, 22, OR_, .16, 24, OR_); [m.boite(x-110, x+110, y+q, y+q+14, 0, 19, PI_, ARD) for q in (60, 110, 160)]; OBJ(m.fini('invalides', MONU))
m = M(); x, y = lieu('panth'); m.boite(x-55, x+55, y-20, y+20, 0, 27, PI_, ARD); m.boite(x-16, x+16, y-42, y+42, 0, 27, PI_, ARD); dome(m, x, y, 13, 27, 53, 17, (.50, .53, .54), .16, 32); OBJ(m.fini('pantheon', MONU))
m = M(); x, y = lieu('nd'); m.boite(x-62, x+58, y-10, y+10, 0, 34, PI_); m.toit(x-62, x+60, y-10, y+10, 34, 11, 0, ARD); m.boite(x-62, x+45, y-20, y+20, 0, 12, PI_, ARD); m.boite(x-5, x+9, y-24, y+24, 0, 33, PI_, ARD); [m.boite(x-64, x-50, y+s-7, y+s+7, 0, 69, PI_) for s in (-13.5, 13.5)]; [m.boite(x-64.3, x-49.7, y+s-2.8+q, y+s-.6+q, 47, 64, (.12, .11, .10)) for s in (-13.5, 13.5) for q in (0, 3.4)]; m.tour(x+2, y, [(2.2, 44), (1.9, 58), (.1, 93)], ARD, 8); [m.poutre((x-40+i*11, y+s*20, 14), (x-40+i*11, y+s*10, 30), .8, PI_) for i in range(9) for s in (-1, 1)]; OBJ(m.fini('notre-dame', MONU))
m = M(); x, y = lieu('opera'); m.boite(x-35, x+35, y-85, y-30, 0, 32, PI_, (.42, .60, .50)); m.boite(x-50, x+50, y-30, y+25, 0, 26, PI_, ARD); dome(m, x, y-5, 18, 30, 38, 13, (.38, .60, .50), .2, 24, (.38, .62, .50)); m.boite(x-18, x+18, y+15, y+48, 0, 46, PI_); m.toit(x-18, x+18, y+15, y+48, 46, 12, 0, (.38, .60, .50)); [m.tour(x+s*32, y-82, [(2.5, 32), (2.5, 36), (.1, 41)], OR_, 8) for s in (-1, 1)]; OBJ(m.fini('opera', MONU))
m = M(); x, y = lieu('beaub'); m.boite(x-30, x+30, y-83, y+83, 0, 42, (.50, .58, .66)); [m.poutre((x+30.5, y-83+i*12.8, 0), (x+30.5, y-83+i*12.8, 44), .7, (.92, .92, .90)) for i in range(14)]; [m.poutre((x-30-s, y-80+i*8, 0), (x-30-s, y-80+i*8, 46), 1.3, c) for i in range(20) for s, c in ((1.5, [(.10, .28, .70), (.10, .55, .25), (.85, .70, .10), (.75, .10, .10)][i % 4]),)]; [m.tour(x-22+q*9, y-60+i*24, [(2, 42), (2, 48)], (.92, .94, .96), 8) for i in range(6) for q in (0, 2, 4)]; OBJ(m.fini('beaubourg', MONU))
m = M(); x, y = lieu('arc'); [m.boite(x+s*14-8.4, x+s*14+8.4, y-11, y+11, 0, 32, PI_) for s in (-1, 1)]; m.boite(x-22.4, x+22.4, y-11, y+11, 30, 50, PI_); OBJ(m.fini('arc', MONU))
m = M(); x, y = lieu('eust'); m.boite(x-50, x+50, y-20, y+20, 0, 26, PI_, ARD); m.boite(x-50, x+50, y-8, y+8, 0, 34, PI_); m.toit(x-50, x+50, y-8, y+8, 34, 10, 6, ARD); m.boite(x-6, x+6, y-22, y+22, 0, 34, PI_); m.toit(x-7, x+7, y-22, y+22, 34, 9, 0, ARD); m.tour(x, y, [(2.4, 42), (2, 54), (.1, 66)], ARD, 8); OBJ(m.fini('eustache', MONU))
m = M(); x, y = lieu('trin'); m.boite(x-15, x+15, y-10, y+70, 0, 28, PI_, ARD); m.boite(x-6, x+6, y-22, y-9, 0, 45, PI_); m.tour(x, y-15, [(6, 45), (6, 54), (6.4, 55), (4, 58), (3.4, 63), (.1, 70)], PI_, 8); [m.tour(x+s*13, y-14, [(3, 28), (3, 36), (.1, 42)], PI_, 8) for s in (-1, 1)]; OBJ(m.fini('trinite', MONU))
m = M(); x, y = lieu('sulp'); m.boite(x-60, x+55, y-14, y+14, 0, 33, PI_, ARD); [(m.boite(x-68, x-55, y+s-6, y+s+6, 0, 45, PI_), m.tour(x-61.5, y+s, [(5.6, 45), (5.6, 60+q), (6, 61+q), (3, 66+q), (.1, 69+q)], PI_, 12)) for s, q in ((-21, 4), (21, 0))]; OBJ(m.fini('sulpice', MONU))
m = M(); x, y = lieu('louvre'); [m.boite(x-330, x+200, y+s-13, y+s+13, 0, 23, PI_, ARD) for s in (-130, 60)]; [(m.boite(x+q-17, x+q+17, y+s-16, y+s+16, 0, 30, PI_), m.toit(x+q-17, x+q+17, y+s-16, y+s+16, 30, 16, 12, ARD)) for s in (-130, 60) for q in (-320, -120, 40, 190)]; OBJ(m.fini('louvre', MONU))
m = M(); x, y = lieu('vinc'); m.boite(x-14, x+14, y-10, y+60, 0, 26, PI_); m.toit(x-14, x+14, y-10, y+60, 26, 6, 0, ARD); [m.boite(x+s*12-4.5, x+s*12+4.5, y-12, y-3, 0, 54, PI_) for s in (-1, 1)]; OBJ(m.fini('vincent', MONU))
m = M(); x, y = lieu('garen'); m.boite(x-85, x+85, y-95, y-80, 0, 26, PI_, ARD); [m.toit(x-85+i*34, x-51+i*34, y-80, y+100, 14, 12, 0, (.44, .50, .54)) for i in range(5)]; OBJ(m.fini('gare', MONU))
m = M(); x, y = lieu('augu'); m.boite(x-14, x+14, y-20, y+45, 0, 30, PI_, ARD); dome(m, x, y+30, 12, 30, 48, 15, (.46, .50, .52), .2); OBJ(m.fini('augustin', MONU)); m = M(); x, y = lieu('madel'); m.boite(x-21, x+21, y-54, y+54, 0, 22, (.86, .80, .68)); m.toit(x-22, x+22, y-54, y+54, 22, 8, 0, (.42, .48, .48)); OBJ(m.fini('madeleine', MONU)); m = M(); x, y = lieu('jacq'); m.boite(x-6, x+6, y-6, y+6, 0, 54, PI_); [m.tour(x+a*5.5, y+b*5.5, [(1.2, 54), (.1, 60)], PI_, 6) for a in (-1, 1) for b in (-1, 1)]; OBJ(m.fini('jacques', MONU))
m = M(); x, y = lieu('grandp'); m.boite(x-100, x+100, y-30, y+30, 0, 24, PI_, (.42, .52, .52)); A_ = np.linspace(0, pi, 13); [m.q([(x-100, y+28*math.cos(a), 24+20*math.sin(a)), (x+100, y+28*math.cos(a), 24+20*math.sin(a)), (x+100, y+28*math.cos(b), 24+20*math.sin(b)), (x-100, y+28*math.cos(b), 24+20*math.sin(b))], (.46, .60, .58)) for a, b in zip(A_, A_[1:])]; m.tour(x, y, [(24*math.cos(t), 36+20*math.sin(t)) for t in np.linspace(0, 1.5, 9)], (.46, .62, .58), 20); OBJ(m.fini('grandpalais', MONU)); m = M(); x, y = lieu('concorde'); m.tour(x, y, [(1.6, 0), (1.2, 21), (.1, 23)], (.8, .6, .42), 4); OBJ(m.fini('obelisque', MONU))
m = M(); x, y = lieu('zamansky'); m.boite(x-11, x+11, y-16, y+16, 0, 90, (.62, .62, .60), fac=1); OBJ(m.fini('jussieu', VILLE)); m = M(); x, y = lieu('bast'); m.tour(x, y, [(4, 0), (4, 6), (1.8, 8), (1.8, 46), (2.6, 47), (.4, 50), (.3, 54)], (.30, .48, .42), 12); OBJ(m.fini('colonne', MONU)); m = M(); x, y = lieu('opbast'); m.tour(x+30, y-20, [(48, 0), (48, 40), (40, 46), (.1, 46)], (.70, .72, .74), 28); OBJ(m.fini('bastille', MONU)); m = M(); x, y = lieu('bercy'); m.tour(x, y, [(75, 0), (52, 30), (.1, 30)], (.22, .40, .20), 4, .4); OBJ(m.fini('bercy', MONU))
CEN = None
for la, lo, hs in ((48.8492, 2.2830, (98, 98, 86, 98, 72, 95, 90)), (48.8230, 2.3630, (104, 104, 98, 104, 90, 104, 70, 104)), (48.8790, 2.3880, (55, 60, 48)), (48.8920, 2.2400, (120, 185, 155, 178, 105, 160, 110, 130, 180, 118)), (48.8990, 2.3790, (60, 85, 60))):   # le Front de Seine, les Olympiades, les Buttes, la Défense, les Orgues de Flandre
    x0, y0 = geo(la, lo)
    for i, h in enumerate(hs): m = M(); w = R.uniform(13, 19); c = [(.62, .58, .52), (.42, .45, .50), (.74, .72, .68), (.34, .36, .42), (.55, .42, .34)][i % 5]; m.boite(-w, w, -w*.8, w*.8, 0, h, c, fac=1); OBJ(m.fini('tour', VILLE), x0+(i % 5-2)*85+R.uniform(-20, 20), y0+(i//5)*90+R.uniform(-40, 40), R.uniform(0, 1.5))
m = M(); x, y = geo(48.8926, 2.2359); [m.boite(x-55, x+55, y+s*46-9, y+s*46+9, 0, 110, (.92, .92, .90)) for s in (-1, 1)]; m.boite(x-55, x+55, y-55, y+55, 92, 110, (.92, .92, .90)); OBJ(m.fini('grande arche', MONU))
print('monuments', round(time.time()-t0), flush=True)
# ---------- trois images : le jour, la nuit, la distance
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.max_bounces = 3; cy.diffuse_bounces = 2; cy.use_denoising = True; cy.sample_clamp_indirect = 3; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = W; sc.render.resolution_y = int(W*(LA1-LA0)/360); sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.use_persistent_data = True
w = bpy.data.worlds.new('w'); w.use_nodes = True; sc.world = w; bg = w.node_tree.nodes['Background']; ca = bpy.data.cameras.new('c'); ca.type = 'PANO'; cam = bpy.data.objects.new('c', ca); col.objects.link(cam); sc.camera = cam; cam.location = (0, 0, 95); cam.rotation_euler = (pi/2, 0, pi); ca.clip_end = 40000; ca.clip_start = 1
P_ = ca if hasattr(ca, 'panorama_type') else ca.cycles; P_.panorama_type = 'EQUIRECTANGULAR'; P_.latitude_min = math.radians(LA0); P_.latitude_max = math.radians(LA1); P_.longitude_min = -pi; P_.longitude_max = pi
l = bpy.data.lights.new('soleil', 'SUN'); l.color = (1, .86, .66); l.angle = .02; so = bpy.data.objects.new('soleil', l); from mathutils import Vector; az, el = math.radians(286), math.radians(27); so.rotation_euler = Vector((math.sin(az)*math.cos(el), math.cos(az)*math.cos(el), math.sin(el))).to_track_quat('Z', 'Y').to_euler(); col.objects.link(so)
def rendu(nom, spp): cy.samples = spp; sc.render.filepath = f'{TMP}/pano_{nom}.png'; bpy.ops.render.render(write_still=True); print(nom, round(time.time()-t0), flush=True)
bg.inputs[0].default_value = (.60, .74, 1, 1); bg.inputs[1].default_value = .75; l.energy = 3.6; rendu('jour', SPP)
for m in bpy.data.materials: m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = m['lum']
bg.inputs[0].default_value = (.20, .28, .55, 1); bg.inputs[1].default_value = .055; l.energy = 0; rendu('nuit', SPP)
d = bpy.data.materials.new('loin'); d.use_nodes = True; N, K = d.node_tree.nodes, d.node_tree.links; cd = N.new('ShaderNodeCameraData'); dv = N.new('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = 14000; em = N.new('ShaderNodeEmission'); K.new(cd.outputs['View Distance'], dv.inputs[0]); K.new(dv.outputs[0], em.inputs[0]); K.new(em.outputs[0], N['Material Output'].inputs[0]); bpy.context.view_layer.material_override = d; cy.use_denoising = False; sc.view_settings.view_transform = 'Raw'; sc.render.image_settings.color_depth = '16'; rendu('loin', 4)

"""(10.607) L'atelier des bornes de La Tête dans les Nuages : personnages et décors modelés ici, rendus en images (Cycles), rangés dans une planche par jeu.
   Repère d'un lutin : x à droite, z vers le haut, la caméra devant (du côté -y). Une planche -> public/images/bornes/<jeu>.webp, ses cadres -> <jeu>.json {nom:[x,y,l,h]} ; deux pixels par point d'écran."""
import bpy, math, json, os, sys, tempfile, numpy as np
from mathutils import Vector, Matrix, Euler
from skimage.measure import marching_cubes
from PIL import Image
sin, cos, pi = math.sin, math.cos, math.pi
ICI = os.path.dirname(os.path.abspath(__file__)); DEST = os.environ.get('BORNES_DEST') or os.path.join(ICI, '../../public/images/bornes'); os.makedirs(DEST, exist_ok=True)
S = None; MATS = {}
def neuf(ech=40):
    global S; bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); S = bpy.context.scene; S.render.engine = 'CYCLES'; c = S.cycles; c.samples = ech; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    S.render.threads_mode = 'FIXED'; S.render.threads = int(os.environ.get('FILS', '2')); S.render.film_transparent = True; S.view_settings.view_transform = 'Standard'; S.view_settings.look = 'None'; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.world = bpy.data.worlds.new('w'); S.world.use_nodes = True
    return S
def monde(col, f=1.): n = S.world.node_tree.nodes['Background']; n.inputs[0].default_value = (*lin(col), 1); n.inputs[1].default_value = f
def lin(c):
    if not isinstance(c, str): return tuple(c)
    c = c.lstrip('#'); return tuple(((v/12.92) if v <= .04045 else ((v+.055)/1.055)**2.4) for v in (int(c[i:i+2], 16)/255 for i in (0, 2, 4)))
def mat(col='#ffffff', r=.4, m=0., sss=0., e=0., vernis=0., verre=0., ec=None, bruit=0, be=6, duvet=0.):
    if m > .5: m, e, vernis = m*.55, max(e, .10), max(vernis, .6)   # (un métal n'a rien à refléter dans un studio vide)
    k = (str(col), r, m, sss, e, vernis, verre, str(ec), bruit, be, duvet)
    if k in MATS: return MATS[k]
    M = bpy.data.materials.new('m'); M.use_nodes = True; b = M.node_tree.nodes['Principled BSDF']; I = b.inputs; c = lin(col); I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = m; I['Coat Weight'].default_value = vernis; I['Coat Roughness'].default_value = .06; I['Transmission Weight'].default_value = verre
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = tuple(.25+.75*x for x in c); I['Subsurface Scale'].default_value = .22
    if e: I['Emission Color'].default_value = (*lin(ec or col), 1); I['Emission Strength'].default_value = e
    if duvet: I['Sheen Weight'].default_value = duvet; I['Sheen Roughness'].default_value = .4
    if bruit: N = M.node_tree; t = N.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = be; t.inputs['Detail'].default_value = 5; u = N.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bruit; u.inputs['Distance'].default_value = .06; co = N.nodes.new('ShaderNodeTexCoord'); N.links.new(co.outputs['Object'], t.inputs['Vector']); N.links.new(t.outputs['Fac'], u.inputs['Height']); N.links.new(u.outputs['Normal'], I['Normal'])
    MATS[k] = M; return M
def noeuds(col1, col2, ech=4., r=.6, bump=.3, contraste=(.35, .65), detail=6, axe=None, m=0.):
    """une matière à deux tons mêlés par un bruit"""
    M = bpy.data.materials.new('n'); M.use_nodes = True; N = M.node_tree; b = N.nodes['Principled BSDF']; t = N.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = ech; t.inputs['Detail'].default_value = detail; co = N.nodes.new('ShaderNodeTexCoord'); mp = N.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = axe or (1, 1, 1); N.links.new(co.outputs['Object'], mp.inputs[0]); N.links.new(mp.outputs[0], t.inputs['Vector'])
    rp = N.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = contraste; rp.color_ramp.elements[0].color = (*lin(col1), 1); rp.color_ramp.elements[1].color = (*lin(col2), 1); N.links.new(t.outputs['Fac'], rp.inputs[0]); N.links.new(rp.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m
    if bump: u = N.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .08; N.links.new(t.outputs['Fac'], u.inputs['Height']); N.links.new(u.outputs['Normal'], b.inputs['Normal'])
    return M
class G:
    """un groupe que l'on place, tourne, grossit"""
    def __init__(s, p=None, l=(0, 0, 0), r=(0, 0, 0), e=1.): s.o = bpy.data.objects.new('g', None); S.collection.objects.link(s.o); s.o.parent = p.o if p else None; s.o.location = l; s.o.rotation_euler = r; s.o.scale = (e,)*3 if not hasattr(e, '__len__') else e
    def met(s, l=None, r=None, e=None):
        if l is not None: s.o.location = l
        if r is not None: s.o.rotation_euler = r
        if e is not None: s.o.scale = (e,)*3 if not hasattr(e, '__len__') else e
        return s
def _ob(me, m, p, l=(0, 0, 0), r=(0, 0, 0), e=(1, 1, 1), lisse=True):
    o = bpy.data.objects.new('o', me); S.collection.objects.link(o); o.location = l; o.rotation_euler = r; o.scale = e if hasattr(e, '__len__') else (e,)*3; o.parent = p.o if p else None
    if m: me.materials.append(m)
    if lisse: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    return o
def maille(V, F, m, p=None, lisse=True, **k): me = bpy.data.meshes.new('v'); me.from_pydata([tuple(v) for v in V], [], [tuple(f) for f in F]); me.update(); return _ob(me, m, p, lisse=lisse, **k)
def _bm(f, m, p, l, r, e, lisse=True):
    import bmesh; b = bmesh.new(); f(bmesh, b); me = bpy.data.meshes.new('b'); b.to_mesh(me); b.free(); return _ob(me, m, p, l, r, e, lisse)
def sph(m, l=(0, 0, 0), e=1., p=None, r=(0, 0, 0), n=32): return _bm(lambda B, b: B.ops.create_uvsphere(b, u_segments=n, v_segments=n//2+2, radius=1), m, p, l, r, e)
def cyl(m, l=(0, 0, 0), r1=1., r2=None, h=1., p=None, r=(0, 0, 0), n=40, bis=.0, e=1.):
    o = _bm(lambda B, b: B.ops.create_cone(b, cap_ends=True, segments=n, radius1=r1, radius2=r1 if r2 is None else r2, depth=h), m, p, l, r, e); _bis(o, bis); return o
def boite(m, l=(0, 0, 0), e=(1, 1, 1), p=None, r=(0, 0, 0), bis=.04, seg=3):
    def f(B, b): B.ops.create_cube(b, size=1); B.ops.scale(b, vec=e, verts=b.verts)
    o = _bm(f, m, p, l, r, 1); _bis(o, bis, seg); return o
def _bis(o, w, seg=3):
    if w: d = o.modifiers.new('b', 'BEVEL'); d.width = w; d.segments = seg; d.limit_method = 'ANGLE'; d.angle_limit = .6; n = o.modifiers.new('w', 'WEIGHTED_NORMAL')
    else: o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)) if len(o.data.polygons) < 14 else _bis(o, 1e-4, 1)
def tore(m, l=(0, 0, 0), R=1., r_=.2, p=None, r=(0, 0, 0), a=1., n=48, e=1.):
    k = 14; V = [((R+r_*cos(2*pi*j/k))*cos(2*pi*i*a/n), (R+r_*cos(2*pi*j/k))*sin(2*pi*i*a/n), r_*sin(2*pi*j/k)) for i in range(n+1) for j in range(k)]; F = [(i*k+j, (i+1)*k+j, (i+1)*k+(j+1) % k, i*k+(j+1) % k) for i in range(n) for j in range(k)]; return maille(V, F, m, p, l=l, r=r, e=e)
def tube(m, P, r_=.05, p=None, bouts=None, k=12, **kw):
    """un tuyau souple le long de points ; r_ peut varier d'un bout à l'autre"""
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = 5; c.use_fill_caps = True; s = c.splines.new('NURBS'); s.points.add(len(P)-1); s.use_endpoint_u = True; s.order_u = min(4, len(P)); s.resolution_u = 10
    for i, q in enumerate(P): s.points[i].co = (*q, 1); s.points[i].radius = r_[i] if hasattr(r_, '__len__') else r_
    o = bpy.data.objects.new('t', c); S.collection.objects.link(o); c.materials.append(m); o.parent = p.o if p else None
    if 'l' in kw: o.location = kw['l']
    if 'r' in kw: o.rotation_euler = kw['r']
    return o
def tour(m, prof, p=None, n=56, **kw): V = [(r*cos(2*pi*i/n), r*sin(2*pi*i/n), z) for i in range(n) for r, z in prof]; k = len(prof); F = [(i*k+j, ((i+1) % n)*k+j, ((i+1) % n)*k+j+1, i*k+j+1) for i in range(n) for j in range(k-1)]; return maille(V, F, m, p, **kw)
def plaque(m, P, ep=.1, p=None, bis=.02, **kw):
    """une forme découpée (contour x,z), épaisse selon y"""
    n = len(P); V = [(x, -ep/2, z) for x, z in P]+[(x, ep/2, z) for x, z in P]; F = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)]; o = maille(V, F, m, p, **kw); import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); _bis(o, bis); return o
def etoile(m, ray=1., k=.48, ep=.35, p=None, n=5, bis=.08, **kw): return plaque(m, [(sin(i*pi/n)*ray*(1 if i % 2 == 0 else k), cos(i*pi/n)*ray*(1 if i % 2 == 0 else k)) for i in range(2*n)], ep, p, bis, **kw)
def blob(m, B, k=.12, p=None, pas=.045, creux=(), **kw):
    """des boules (x,y,z,r) et des capsules (x,y,z,r,x,y,z,r) fondues ensemble ; « creux » : ce que l'on retire"""
    A = [np.array(b, float) for b in B]; lo = np.min([np.minimum(b[:3]-b[3], b[4:7]-b[7]) if len(b) > 4 else b[:3]-b[3] for b in A], 0)-.12; hi = np.max([np.maximum(b[:3]+b[3], b[4:7]+b[7]) if len(b) > 4 else b[:3]+b[3] for b in A], 0)+.12
    g = [np.arange(lo[i], hi[i]+pas, pas) for i in range(3)]; P = np.stack(np.meshgrid(*g, indexing='ij'), -1).astype(np.float32)
    def d(b):
        if len(b) == 4: return np.linalg.norm(P-b[:3], axis=-1)-b[3]
        a, u = b[:3], b[4:7]-b[:3]; t = np.clip((P-a)@u/(u@u+1e-9), 0, 1); return np.linalg.norm(P-a-t[..., None]*u, axis=-1)-(b[3]+(b[7]-b[3])*t)
    f = d(A[0])
    for b in A[1:]: q = d(b); h = np.clip(.5+.5*(q-f)/k, 0, 1); f = q+(f-q)*h-k*h*(1-h)
    for b in creux: q = -d(np.array(b, float)); h = np.clip(.5-.5*(q-f)/.05, 0, 1); f = q+(f-q)*h+.05*h*(1-h)
    V, F, _, _ = marching_cubes(f, 0, spacing=(pas,)*3); return maille(V+lo, F[:, ::-1], m, p, **kw)
NU = [(0, 0, 0, .74), (-.66, .05, -.12, .46), (.66, .05, -.12, .46), (-.36, .02, .42, .46), (.30, .05, .50, .50), (0, -.12, -.30, .58), (-.36, -.05, -.38, .40), (.38, -.05, -.38, .40), (0, .35, .1, .6)]
def nuage(m, p=None, plus=(), k=.10, pas=.045, **kw): return blob(m, NU+list(plus), k, p, pas, **kw)
def oeil(p, l, r=.2, iris='#2a1a4a', regard=(0, 0), paup=None, ouv=.55, pen=0., gros=.62):
    """un œil brillant : le blanc, l'iris, la pupille, le reflet, la paupière"""
    g = G(p, l); sph(mat('#ffffff', .12, vernis=1, e=.12), e=(r, r*.72, r*1.12), p=g); x, z = regard; q = G(g, (0, 0, 0), (z*.55, 0, x*.6))
    sph(mat(iris, .15, vernis=1), (0, -r*.40, 0), (r*gros, r*.40, r*gros*1.08), q); sph(mat('#08060e', .1, vernis=1), (0, -r*.56, 0), (r*gros*.58, r*.28, r*gros*.64), q); sph(mat('#ffffff', .2, e=4), (-r*.20+x*.1*r, -r*.86, r*.30), r*.13, g); sph(mat('#ffffff', .2, e=1.5), (r*.17, -r*.84, -r*.20), r*.06, g)
    if paup:   # la paupière : une calotte par-dessus
        h = G(g, (0, .0, 0), (0, pen, 0)); n = 20; V = []; F = []
        for i in range(n+1):
            a = pi*i/n
            for j in range(9): b = (ouv*pi/2)*j/8-.35; V.append((cos(a)*r*1.10*1., -sin(a)*cos(b)*r*.84, 0)); V[-1] = (cos(a)*r*1.12, -sin(a)*cos(pi/2-b*1.0)*r*.86, sin(a)*sin(pi/2-b)*r*1.24)
        for i in range(n):
            for j in range(8): F.append((i*9+j, (i+1)*9+j, (i+1)*9+j+1, i*9+j+1))
        o = maille(V, F, paup, h); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = r*.12
    return g
def bouche(p, l, w=.3, h=.14, dents=0, humeur=1, langue=True):
    g = G(p, l); sph(mat('#2a0a1c', .5), e=(w, .10, h), p=g)
    if langue: sph(mat('#ff5a7a', .3, vernis=.6), (0, -.05, -h*.45), (w*.55, .07, h*.42), g)
    for i in range(dents): x = (i-(dents-1)/2)/max(1, dents)*w*1.7; cyl(mat('#fffbe8', .2, vernis=.8), (x, -.085, h*.55*(1 if humeur > 0 else -1)), .05, .005, h*.8, g, (pi if humeur > 0 else 0, 0, 0), 14)
    return g
def lampe(l, col, f, t=2., vise=(0, 0, 0)): d = bpy.data.lights.new('l', 'AREA'); d.energy = f; d.color = lin(col); d.size = t; o = bpy.data.objects.new('l', d); S.collection.objects.link(o); o.location = l; o.rotation_euler = (Vector(vise)-Vector(l)).to_track_quat('-Z', 'Y').to_euler(); return o
def soleil(r, col, f, a=.05): d = bpy.data.lights.new('s', 'SUN'); d.energy = f; d.color = lin(col); d.angle = a; o = bpy.data.objects.new('s', d); S.collection.objects.link(o); o.rotation_euler = r; return o
def studio(cle='#fff2dc', bord1='#ff5ac8', bord2='#4ac8ff', f=1., amb=('#8f86c8', .55)):
    monde(*amb); lampe((-2.6, -4.2, 4.2), cle, 330*f, 2.6); lampe((3.8, -3.2, .6), '#a8b8ff', 70*f, 3); lampe((3.4, 3.0, 2.2), bord1, 420*f, 1.6); lampe((-3.6, 2.8, .6), bord2, 380*f, 1.6)
def camera(l=(0, -10, 0), vise=(0, 0, 0), larg=2.6, persp=None):
    d = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', d); S.collection.objects.link(o); o.location = l; o.rotation_euler = (0, 0, 0) if math.hypot(l[0]-vise[0], l[1]-vise[1]) < 1e-6 else (Vector(vise)-Vector(l)).to_track_quat('-Z', 'Y').to_euler()
    if persp: d.lens_unit = 'FOV'; d.angle = persp
    else: d.type = 'ORTHO'; d.ortho_scale = larg
    d.clip_end = 2000; S.camera = o; return o
def rendu(w, h, fond=False):
    S.render.film_transparent = not fond; S.render.resolution_x, S.render.resolution_y = int(w), int(h); S.render.resolution_percentage = 100; f = tempfile.mktemp('.png'); S.render.filepath = f; bpy.ops.render.render(write_still=True); a = np.asarray(Image.open(f).convert('RGBA')).copy(); os.remove(f); return a
def ciel(K, f=1.):
    """un dégradé de bas en haut de l'image"""
    N = S.world.node_tree; co = N.nodes.new('ShaderNodeTexCoord'); sp = N.nodes.new('ShaderNodeSeparateXYZ'); r = N.nodes.new('ShaderNodeValToRGB'); N.links.new(co.outputs['Window'], sp.inputs[0]); N.links.new(sp.outputs[1], r.inputs[0]); E = r.color_ramp.elements
    while len(E) < len(K): E.new(.5)
    for e, (p, c) in zip(E, K): e.position = p; e.color = (*lin(c), 1)
    N.links.new(r.outputs[0], N.nodes['Background'].inputs[0]); N.nodes['Background'].inputs[1].default_value = f
def texte(t, m, taille=1., ep=.1, p=None, l=(0, 0, 0), r=(pi/2, 0, 0), police='DejaVuSans-Bold.ttf'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.size = taille; c.extrude = ep; c.bevel_depth = ep*.25; c.align_x = 'CENTER'; c.align_y = 'CENTER'; f = [d+police for d in ('/usr/share/fonts/truetype/dejavu/',) if police and os.path.exists(d+police)]
    if f: c.font = bpy.data.fonts.load(f[0], check_existing=True)
    c.materials.append(m); o = bpy.data.objects.new('t', c); S.collection.objects.link(o); o.parent = p.o if p else None; o.location = l; o.rotation_euler = r; return o
class Planche:
    def __init__(s, nom): s.nom = nom; s.L = []
    def met(s, nom, a, serre=True):
        A = a[..., 3]; h, w = A.shape; cx, cy = w/2, h/2
        if serre and A.max():   # on rogne autour du centre : le centre reste le centre
            y, x = np.nonzero(A > 3); dx = int(math.ceil(max(cx-x.min(), x.max()+1-cx)))+1; dy = int(math.ceil(max(cy-y.min(), y.max()+1-cy)))+1; dx, dy = min(dx, int(cx)), min(dy, int(cy)); a = a[int(cy)-dy:int(cy)+dy, int(cx)-dx:int(cx)+dx]
        s.L.append((nom, a)); print(s.nom, nom, a.shape[1], a.shape[0], flush=True)
    def finir(s, W=1024, q=86):
        x = y = hl = 1; C = {}; P = []
        for n, a in sorted(s.L, key=lambda t: -t[1].shape[0]):
            h, w = a.shape[:2]
            if x+w+1 > W: x = 1; y += hl+2; hl = 0
            C[n] = [x, y, w, h]; P.append((a, x, y)); x += w+2; hl = max(hl, h)
        I = np.zeros((y+hl+1, W, 4), np.uint8)
        for a, x, y in P: I[y:y+a.shape[0], x:x+a.shape[1]] = a
        Image.fromarray(I).save(f'{DEST}/{s.nom}.webp', quality=q, method=6); json.dump(C, open(f'{DEST}/{s.nom}.json', 'w'), separators=(',', ':')); print(s.nom, I.shape, os.path.getsize(f'{DEST}/{s.nom}.webp')//1024, 'Ko')
def fond(nom, a, q=84): Image.fromarray(a[..., :3]).save(f'{DEST}/{nom}.webp', quality=q, method=6); print(nom, a.shape, os.path.getsize(f'{DEST}/{nom}.webp')//1024, 'Ko')

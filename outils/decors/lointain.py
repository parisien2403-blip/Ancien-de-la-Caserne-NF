# Les immeubles du lointain : ma façade sculptée, dessinée de face une fois pour toutes (8 travées, 21 m x 23,1 m), et ses fenêtres allumées
#   python lointain.py <dossier>
import sys, os; ICI = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; sys.argv = ['haussmann.py', 'x', '8']; exec(open(ICI+'/haussmann.py').read().split("if __name__")[0].replace('__file__', "ICI+'/x'").replace("tout(False); tout(True)", "tout(False); tout(True)"))
from mathutils import Vector
scene(); ME = {}
def met(n, x, y, z, s=1.):
    if n not in ME: o, _ = poser(n); ME[n] = o.data; bpy.data.objects.remove(o)
    o = bpy.data.objects.new(n, ME[n]); o.location = (x, y, z); o.scale = (s, 1, 1); bpy.context.scene.collection.objects.link(o)
H = HR+5*HE; q = np.random.default_rng(3); C = [('teinte', (.02, .06, .04)), ('teinte', (.16, .015, .02))]
for i in range(-1, 9):
    x = (i+.5)*P; k = i % 8
    for e, n in enumerate(('e0', 'e1', ('e2', 'e2b')[k % 2], 'e3', 'e4')):
        met(n, x, 0, HR+e*HE); met('clos' if (k*5+e*3) % 9 == 0 else 'fen', x, 0, HR+e*HE); e and met('cord', x, 0, HR+e*HE); (k*3+e*2) % 7 == 0 and e not in (1, 4) and met('geran', x, 0, HR+e*HE)
    met('corn', x, 0, H); met('toit', x, 0, H); met('imposte', x, 0, 0); met('pile', x-P/2, 0, 0)
    if k == 3: met('cochere', x, 0, 0)
    else: [met(n, x, 0, 0) for n in (('devp', 'devpo') if k in (1, 6) else ('dev', 'devo'))+('bandeau', 'bandeauo', ('b_cafe', 'b_livre')[k > 3])]; k > 3 and met('store', x, 0, 0)
for m in bpy.data.materials:
    if m.name.startswith('teinte') and m.use_nodes: [setattr(n.inputs['Base Color'], 'default_value', (.035, .10, .075, 1)) or [m.node_tree.links.remove(l) for l in list(n.inputs['Base Color'].links)] for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED']
fond((.80, .88, 1), .85); l = bpy.data.lights.new('s', 'SUN'); l.energy = 1.9; l.color = (1, .95, .86); l.angle = .05; o = bpy.data.objects.new('s', l); o.rotation_euler = (.80, 0, -.45); bpy.context.scene.collection.objects.link(o)
sc = bpy.context.scene; sc.cycles.samples = 24; sc.render.resolution_x = 1024; sc.render.resolution_y = 1126; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = 0
ca = bpy.data.cameras.new('c'); ca.type = 'ORTHO'; ca.ortho_scale = 23.1; oc = bpy.data.objects.new('c', ca); oc.location = (4*P, -30, 11.55); oc.rotation_euler = (pi/2, 0, 0); sc.collection.objects.link(oc); sc.camera = oc
sc.render.filepath = os.environ.get('TMPDIR', '/tmp')+'/lointain.png'; os.environ.get('DEJA') or bpy.ops.render.render(write_still=True)
from PIL import Image, ImageDraw
im = Image.open(sc.render.filepath).convert('RGB'); a = np.asarray(im).astype(float); hh, ww = a.shape[:2]   # les devantures de bois, peintes : vert bouteille, bleu nuit et store rouge
for x0, x1, c, cs in ((0, 3*P, (.17, .34, .27), None), (4*P, 8*P, (.16, .22, .38), (.62, .16, .16))):
    for z0, z1, k in ((0, 2.34, c), (2.34, 3.42, cs or c), (3.42, 3.92, c)):
        b = a[int(hh*(1-z1/23.1)):int(hh*(1-z0/23.1)), int(ww*x0/21):int(ww*x1/21)]; m = ((b[..., 0]-b[..., 2] < 15) & (b[..., 0] > 120))[..., None]; b[:] = np.where(m, b*np.array(k), b)
im = Image.fromarray(a.astype('uint8')); os.makedirs(D, exist_ok=True); im.resize((1024, 1024), Image.LANCZOS).save(D+'/lointain.webp', quality=88)
n = Image.new('L', (512, 512)); d = ImageDraw.Draw(n); X = lambda x: x/21*512; Y = lambda z: 512-z/23.1*512
for k in range(8):
    for e in range(5):
        if (k*7+e*5+k*e) % 5 < 2 and (k*5+e*3) % 9: x = (k+.5)*P; z = HR+e*HE; [d.rectangle((X(x+s*.30)-X(.24), Y(z+Z1-.05), X(x+s*.30)+X(.24), Y(z+Z0+.1)), fill=210-e*12) for s in S2]
    if k != 3: x = (k+.5)*P; d.rectangle((X(x-.75), Y(2.9), X(x+.75), Y(.7)), fill=235)
n.save(D+'/lointain-nuit.webp', quality=80); print({f: os.path.getsize(D+'/'+f)//1024 for f in ('lointain.webp', 'lointain-nuit.webp')})

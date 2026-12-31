# L'affiche de la grande grotte (10.655) : un chanteur des années soixante aux cheveux longs, INVENTÉ (aucun modèle réel, aucune photo) : une tête sculptée (MakeHuman, CC0) éclairée de côté, puis les cheveux et la barbe naissante peints mèche à mèche, tirage noir et blanc passé.
#   python affiche_grotte.py tete <dossier>   puis   python affiche_grotte.py peindre <dossier> <sortie.webp>
import sys, math, json, os, numpy as np
D = '/home/user/makehumancommunity/makehuman/makehuman/data/'; W, H = 900, 1120
if sys.argv[1] == 'tete':
    import bpy; from mathutils import Vector
    V = []; F = []; G = []; g = ''
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('g '): g = l.split()[1]
        elif l.startswith('f '): F.append([int(q.split('/')[0])-1 for q in l.split()[1:]]); G.append(g)
    V = np.array(V)
    def T(n, k):
        for s in (('l', 'r') if '*' in n else ('',)):
            for l in open(D+'targets/'+n.replace('*', s)+'.target'):
                if l.strip() and l[0] != '#': a = l.split(); V[int(a[0])] += k*np.array([float(x) for x in a[1:4]])
    for n, k in (('macrodetails/caucasian-male-young', 1), ('macrodetails/universal-male-young-averagemuscle-averageweight', 1), ('head/head-oval', .5), ('head/head-rectangular', .35), ('cheek/*-cheek-bones-incr', .55), ('cheek/*-cheek-volume-decr', .45), ('nose/nose-scale-vert-incr', .25), ('nose/nose-hump-incr', .30), ('nose/nose-width3-incr', .2), ('chin/chin-width-incr', .30), ('chin/chin-cleft-incr', .4), ('eyes/*-eye-trans-in', .2), ('mouth/mouth-scale-horiz-incr', .25), ('mouth/mouth-lowerlip-volume-incr', .3)): T(n, k)
    co = [f for f, g in zip(F, G) if g == 'body']; ye = [f for f, g in zip(F, G) if g in ('helper-l-eye', 'helper-r-eye')]; yc = [np.mean([V[i] for f, g in zip(F, G) if g == n for i in f], 0) for n in ('helper-l-eye', 'helper-r-eye')]
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = 96; sc.cycles.use_denoising = False; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0, 0, 0, 1)
    def mini(N, L, a, b): m = N.new('ShaderNodeMath'); m.operation = 'MINIMUM'; L.new(a, m.inputs[0]); L.new(b, m.inputs[1]); return m.outputs[0]
    ec_ = abs(yc[0][0]-yc[1][0])/2
    def ob(n, F, c, r):
        me = bpy.data.meshes.new(n); me.from_pydata([(a, -b, c_) for a, c_, b in V], [], F); me.polygons.foreach_set('use_smooth', [True]*len(F)); o = bpy.data.objects.new(n, me); sc.collection.objects.link(o); m = bpy.data.materials.new(n); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*c, 1); p.inputs['Roughness'].default_value = r; me.materials.append(m)
        if n == 'y':   # l'iris et la pupille, à leur vraie place : les paupières les couvrent
            N, L = m.node_tree.nodes, m.node_tree.links; ge = N.new('ShaderNodeNewGeometry'); pr = None
            for q in yc: v = N.new('ShaderNodeVectorMath'); v.operation = 'DISTANCE'; v.inputs[1].default_value = (q[0]+(.012 if q[0] < 0 else .0), -max(V[i][2] for f in ye for i in f), q[1]+.004); L.new(ge.outputs['Position'], v.inputs[0]); o_ = v.outputs['Value']; pr = o_ if pr is None else mini(N, L, pr, o_)
            ra = N.new('ShaderNodeValToRGB'); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 1/(ec_*.62); L.new(pr, mu.inputs[0]); L.new(mu.outputs[0], ra.inputs[0]); e_ = ra.color_ramp.elements; e_[0].position = .16; e_[0].color = (.002,)*3+(1,); e_[1].position = .72; e_[1].color = (.62,)*3+(1,); [setattr(e_.new(a), 'color', (c,)*3+(1,)) for a, c in ((.20, .10), (.44, .16), (.56, .03), (.62, .60))]; L.new(ra.outputs['Color'], p.inputs['Base Color'])
        s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; return o
    ob('c', co, (.62,)*3, .55); ob('y', ye, (.75,)*3, .15); m = (yc[0]+yc[1])/2; ec = abs(yc[0][0]-yc[1][0])/2; c = Vector((m[0], -m[2], m[1]-ec*.95)); cd = bpy.data.cameras.new('c'); cd.type = 'ORTHO'; cd.ortho_scale = ec*10.4; cam = bpy.data.objects.new('c', cd); sc.collection.objects.link(cam); cam.location = c+Vector((0, -30, 0)); cam.rotation_euler = (math.pi/2, 0, 0); sc.camera = cam
    for p, e, s in (((-5.5, -7, 3.6), 820, 1.6), ((6, -5, 1), 34, 3.)):
        l = bpy.data.lights.new('l', 'AREA'); l.size = s; l.energy = e; o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = c+Vector(p); o.rotation_euler = (-Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.resolution_x, sc.render.resolution_y = W, H; sc.view_settings.view_transform = 'Standard'; sc.render.filepath = sys.argv[2]+'/tete.png'; bpy.ops.render.render(write_still=True); k = H/(ec*10.4); json.dump(dict(k=k*ec, y=[[W/2+(q[0]-m[0])*k, H/2-(q[1]-m[1]+ec*.95)*k] for q in yc]), open(sys.argv[2]+'/tete.json', 'w')); sys.exit()
from PIL import Image, ImageDraw, ImageFilter
R = np.random.default_rng(12); d = json.load(open(sys.argv[2]+'/tete.json')); E = d['k']; (rx, ry), (lx, ly) = sorted(d['y']); cx, cy = (rx+lx)/2, (ry+ly)/2; im = Image.open(sys.argv[2]+'/tete.png').convert('L'); a = np.asarray(im, float)/255; S = 2
f = Image.new('L', (W, H), 0); a = np.clip((a-.01)*1.10, 0, 1)**.95; im = Image.fromarray((a*255).astype('u1')).resize((W*S, H*S), Image.LANCZOS); dr = ImageDraw.Draw(im, 'L'); P = lambda x, y: ((cx+x*E)*S, (cy+y*E)*S)
def trait(pts, w0, w1, v, dst=None):   # une courbe douce, l'épaisseur qui file
    q = np.array(pts, float); n = 26; t = np.linspace(0, 1, n); o = []
    m = len(q)-1; C = [math.comb(m, i) for i in range(m+1)]; B = sum(C[i]*(1-t)[:, None]**(m-i)*t[:, None]**i*q[i] for i in range(m+1)); dd = dst or dr
    for i in range(n-1): dd.line([P(*B[i]), P(*B[i+1])], fill=int(v), width=max(1, int((w0+(w1-w0)*t[i])*E*S)))
# les yeux : l'iris, la pupille, le reflet ; les paupières, les cils
for s, x in ((-1, (rx-cx)/E), (1, (lx-cx)/E)):
    for i in range(210): t = R.uniform(-1, 1); xx = x+t*.44; yy = -.50+.13*t*t-.05*s*t+R.normal(0, .042)*(1-.4*abs(t)); trait([(xx, yy+.06), (xx+s*.05, yy-.02), (xx+s*R.uniform(.08, .19), yy-.01)], .012, .003, R.uniform(4, 34))
im = im.filter(ImageFilter.GaussianBlur(.8)); dr = ImageDraw.Draw(im)
A_ = np.asarray(im, float); yy, xx = np.mgrid[0:H*S, 0:W*S]; X = (xx/S-cx)/E; Y = (yy/S-cy)/E; barbe = np.clip((Y-1.1)/.9, 0, 1)*np.clip((4.4-Y)/.5, 0, 1)*np.clip(1-np.exp(-((X/.42)**2+((Y-1.72)/.17)**2)**2), 0, 1); A_ *= 1-.40*barbe*(.6+.8*R.random(A_.shape)); cou = np.clip((Y-3.2)/.8, 0, 1); A_ *= 1-.75*cou; im = Image.fromarray(np.clip(A_, 0, 255).astype('u1')); dr = ImageDraw.Draw(im)
# la chemise sombre, le col ouvert, le collier de perles
dr.polygon([P(-5, 6), P(-4.6, 4.9), P(-1.6, 3.95), P(-.35, 5.6), P(.35, 5.6), P(1.6, 3.95), P(4.6, 4.9), P(5, 6)], fill=13)
for x in (-1, 1): trait([(x*1.55, 3.9), (x*1.2, 4.6), (x*.75, 5.2), (x*.34, 5.8)], .05, .05, 34)
# les cheveux : la masse, puis des milliers de mèches ondulées, la lumière sur les crêtes
P0 = P; P = lambda x, y: P0(x*1.27+.05*math.sin(y*3), (-1+(y+1)*1.42) if y < -1 else y*1.12)   # la coiffure, à la taille du crâne
ma = Image.new('L', im.size, 0); q = ImageDraw.Draw(ma); T_ = np.linspace(-math.pi, 0, 60); ext_ = [(2.42*math.cos(t)*(1+.05*math.sin(t*9)), -.75+2.45*math.sin(t)*(1+.03*math.sin(t*11))) for t in T_]+[(2.62, .4), (2.75, 1.4), (2.55, 2.6), (2.75, 3.6), (2.2, 4.5), (1.75, 4.2), (1.45, 3.2), (1.42, 2.2), (1.52, 1.2), (1.50, .3), (1.42, -.5), (1.15, -1.15), (.75, -1.30), (.2, -1.62), (-.5, -1.35), (-1.1, -1.05), (-1.45, -.45), (-1.53, .3), (-1.52, 1.3), (-1.42, 2.3), (-1.5, 3.3), (-1.8, 4.3), (-2.3, 4.5), (-2.8, 3.5), (-2.6, 2.5), (-2.78, 1.4), (-2.62, .4)]
q.polygon([P(*k) for k in ext_], fill=255); ma = ma.filter(ImageFilter.GaussianBlur(9)); im = Image.composite(Image.new('L', im.size, 9), im, ma); dr = ImageDraw.Draw(im)
def boucle(t, k, n):   # une mèche : n cheveux qui ondulent ensemble et se rejoignent en pointe ; t : l'angle autour du crâne ; k : la profondeur, 0 contre le visage, 1 dehors
    s = 1 if t > .07 else -1; ph = R.uniform(0, 6.28); fr = R.uniform(1.5, 2.5); am = R.uniform(.12, .32); L_ = R.uniform(.66, 1.05); x1 = 1.50+k*R.uniform(.95, 1.30); g0 = R.random()**2.2; jour = 1 if s < 0 else .42; m = 46; u = np.linspace(0, 1, m); a0 = .07
    # du haut du crâne vers le côté, puis la chute
    top = np.clip(u/.36, 0, 1)*(math.pi/2); xo = a0+s*(x1*np.sin(top)); yo = -1.0-(1.05+k*1.12+R.uniform(-.08, .08))*np.cos(top)+np.clip((u-.36)/.64, 0, 1)*5.1*L_+t*0; w = np.clip((u-.10)/.5, 0, 1)
    dx = am*w*np.sin(u*fr*2*math.pi+ph)+.10*w*np.sin(u*fr*4.3*math.pi+ph*2); dy = am*.5*w*np.cos(u*fr*2*math.pi+ph)
    for i in range(n):
        o = (i/(n-1)-.5)*2; e = .15*o*(1-.75*np.clip((u-.75)/.25, 0, 1))+R.normal(0, .010); br = g0*jour*(1-o*o*.8); x = xo+dx+e*(1+.2*np.sin(u*9+ph)); y = yo+dy+e*.3; pt = [P(a, b) for a, b in zip(x, y)]
        lu = .25+.75*np.clip(np.cos(u*fr*2*math.pi+ph+.8), 0, 1)**2+.8*np.exp(-((u-.17)/.07)**2)
        for a in range(m-1): dr.line([pt[a], pt[a+1]], fill=int(np.clip(6+br*205*lu[a]+R.uniform(0, 5), 0, 225)), width=2 if i % 3 else 3)
for i in range(330): boucle(R.uniform(-1, 1), R.random(), 15)
for i in range(26): boucle(R.uniform(-1, 1), R.uniform(-.16, .02), 9)
for i in range(64):   # la frange, en désordre, qui retombe sur le front
    x = R.uniform(-1.25, 1.25); s = 1 if x > .1 else -1; g = R.random()**2.2; ph = R.uniform(0, 6); l = R.uniform(-1.42, -1.0)+.42*abs(x)
    for j in range(9): o = (j-4)*.018; trait([(.07+x*.35+o, -2.7), (x*.95+o*2, -2.6), (x*1.25+o*2+.15*math.sin(ph), -1.9), (x*1.1+s*.30+o*2, -1.6), (x*1.0+s*R.uniform(.45, .85)+o*.4, l+R.normal(0, .16))], .016, .004, 6+g*(130 if x < .2 else 52)*(1-abs(j-4)/6))
for i in range(90):   # les cheveux fous, sur le fond
    t = R.uniform(-math.pi, 0); x, y = 2.35*math.cos(t), -.75+2.4*math.sin(t); trait([(x*.9, y*.9), (x*1.05, y*1.04), (x*1.08+R.normal(0, .12), y*1.05+R.normal(.1, .15))], .008, .003, 14)
im = im.resize((W, H), Image.LANCZOS); a = np.asarray(im, float)/255
# le tirage : le grain, le blanc jauni, les plis, les bords mangés
yy, xx = np.mgrid[0:H, 0:W]; fond = .30+.30*np.exp(-((xx-W*.24)**2+(yy-H*.40)**2)/(2*(W*.42)**2)); msk = np.asarray(Image.fromarray((a < .012).astype('u1')*255).filter(ImageFilter.GaussianBlur(2)), float)/255; mk = np.maximum(np.asarray(ma.resize((W, H), Image.LANCZOS), float)/255, np.clip(((yy-cy)/E-3.95-.12*np.maximum(0, np.abs(xx-cx)/E-1.4))*6, 0, 1)); inte = np.clip((1.62-np.abs(xx-cx)/E)*8, 0, 1)*(yy > cy-1.6*E); mk = np.maximum(mk, inte); b = np.where(a > .045, a, fond*(1-mk)+a*mk); b = np.asarray(Image.fromarray((b*255).astype('u1')).filter(ImageFilter.GaussianBlur(.9)), float)/255
n = np.asarray(Image.fromarray((R.random((H//2, W//2))*255).astype('u1')).resize((W, H), Image.BICUBIC), float)/255-.5; b = np.clip((b*1.5)**1.35*.95+n*.12+.045, 0, 1)
for x0 in (W/2-3,): b *= 1-.22*np.exp(-((xx-x0)/2.2)**2); b += .10*np.exp(-((xx-x0-4)/2.5)**2)
for y0 in (H/3, 2*H/3): b *= 1-.20*np.exp(-((yy-y0)/2.2)**2); b += .09*np.exp(-((yy-y0-4)/2.5)**2)
t = np.asarray(Image.fromarray((R.random((9, 7))*255).astype('u1')).resize((W, H), Image.BICUBIC), float)/255; c = np.stack([b*.93+.03, b*.86+.022, b*.70+.012], -1)*(.80+.30*t)[..., None]
bo = np.minimum.reduce([xx, yy, W-1-xx, H-1-yy]).astype(float); r = np.asarray(Image.fromarray((R.random((70, 56))*255).astype('u1')).resize((W, H), Image.BICUBIC), float)/255; al = (bo > 4+r*r*30) & ~((xx+yy*.8 < 90+r*50)) & ~((W-xx+(H-yy)*.7 < 120+r*70)); lis = (bo < 34+r*14); c = np.where(lis[..., None], np.array([.72, .66, .52])*(.8+.3*r)[..., None], c)
Image.fromarray(np.dstack([np.clip(c, 0, 1)*255, al*255]).astype('u1'), 'RGBA').save(sys.argv[3], quality=88, method=6)

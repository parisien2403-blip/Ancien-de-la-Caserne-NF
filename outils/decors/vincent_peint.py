# Les peintures de Saint-Vincent-de-Paul, composées pour le jeu d'après l'ordonnance des vraies : la coupole d'or (Picot), la frise de l'abside, la longue procession des saints (Flandrin), les laves émaillées du porche (Jollivet)
#   python vincent_peint.py <dossier des matières>     Planche 2048 × 2048 (peinte en double)
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
K = 2; W, H = 2048*K, 2048*K; R = np.random.default_rng(12); im = Image.new('RGB', (W, H), (190, 140, 60)); d = ImageDraw.Draw(im); q_ = open(os.path.dirname(os.path.abspath(__file__))+'/mosaique.py').read()
OR, ORF, ORC = (206, 154, 62), (134, 88, 34), (236, 196, 104); BL, BF, BC = (36, 62, 112), (20, 32, 66), (92, 128, 168); BLANC, OMB = (232, 222, 202), (168, 156, 142); PEAU, PEAUF = (218, 172, 134), (150, 98, 70); CX = CY = 0
def bloc(a, b): i = q_.index(a); return q_[i:q_.index(b, i)]
exec(bloc('def cr(', '# ----')); exec(bloc('ROB = ', 'for q in (-1, 1)')); exec(bloc('def ailes(', 'agenou(CX-292'))
ROB[:] = [((146, 48, 42), (92, 26, 28)), ((52, 82, 128), (26, 44, 82)), ((86, 112, 74), (46, 68, 44)), ((226, 214, 188), (158, 142, 122)), ((112, 74, 108), (68, 42, 68)), ((188, 138, 70), (124, 82, 36)), ((98, 70, 50), (58, 38, 28)), ((206, 190, 150), (146, 124, 84))]
def rayures(x0, y0, x1, y1, c=OR, n=9000):   # le fond d'or, à la feuille : les carrés, l'usure
    d.rectangle([x0, y0, x1, y1], fill=c); p = 26*K
    for X in np.arange(x0, x1, p):
        for Y in np.arange(y0, y1, p): e = int(R.normal(0, 9)); d.rectangle([X, Y, min(x1, X+p), min(y1, Y+p)], fill=tuple(int(np.clip(a+e, 0, 255)) for a in c))
def bandes(y0, L): [d.rectangle([0, (y0+a)*K, W, (y0+b)*K], fill=c) for a, b, c in L]
def grecque(y, h, c, pas=40):   # un rang de fleurons
    for x in np.arange(pas/2, 2048, pas): d.ellipse([(x-h*.42)*K, (y+h*.08)*K, (x+h*.42)*K, (y+h*.92)*K], outline=c, width=2*K); d.polygon([((x+a*h*.3)*K, (y+h/2+b*h*.3)*K) for a, b in ((0, -1), (1, 0), (0, 1), (-1, 0))], fill=c)
# ---------------------------------------------------------------- la coupole : 2048 × 900
rayures(0, 0, W, 900*K, (196, 144, 58))
for _ in range(420):
    x, y = R.uniform(0, 2048), R.uniform(20, 560); k = R.uniform(3, 5.5)
    if abs(x-1024) > 250 or y < 120: d.polygon([((x+k*(1 if i % 2 else .4)*np.cos(i*np.pi/4))*K, (y+k*(1 if i % 2 else .4)*np.sin(i*np.pi/4))*K) for i in range(8)], fill=ORF)
bandes(0, ((0, 18, (74, 52, 34)), (18, 26, ORC))); X0 = 1024
for r, c in ((258, (74, 46, 30)), (246, ORC), (238, (128, 62, 36)), (214, ORC), (206, (214, 168, 78))): d.ellipse([(X0-r)*K, (400-r*1.12)*K, (X0+r)*K, (400+r*1.12)*K], fill=c)
for a in np.linspace(0, 2*np.pi, 60, endpoint=False): x, y = X0+226*np.cos(a), 400+226*1.12*np.sin(a); d.ellipse([(x-6)*K, (y-6)*K, (x+6)*K, (y+6)*K], fill=ORC)
[d.rectangle([(X0-l)*K, y*K, (X0+l)*K, 900*K], fill=c) for l, y, c in ((330, 706, (120, 88, 56)), (326, 712, (168, 132, 84)), (400, 770, (112, 80, 50)), (396, 776, (156, 120, 76)))]
bandes(886, ((0, 5, ORC), (5, 14, (90, 58, 36))))
# ---------------------------------------------------------------- la frise de l'abside (les sacrements) : 900-1120
rayures(0, 900*K, W, 1120*K, (126, 92, 58)); [d.rectangle([x*K, 922*K, (x+l)*K, 1100*K], fill=c) for x, l, c in [(R.uniform(0, 2000), R.uniform(30, 80), tuple(int(a) for a in R.uniform((96, 74, 52), (150, 120, 86)))) for _ in range(30)]]
bandes(900, ((0, 10, (90, 58, 36)), (10, 15, ORC), (200, 205, ORC), (205, 220, (90, 58, 36))))
# ---------------------------------------------------------------- la procession de la nef : deux rangs de 220
for r in range(2):
    y0 = 1120+220*r; rayures(0, y0*K, W, (y0+220)*K, (150, 112, 60))
    bandes(y0, ((0, 14, (74, 36, 32)), (14, 19, ORC), (192, 197, ORC), (197, 220, (38, 48, 78)))); grecque(y0+199, 19, ORC, 36)
# ---------------------------------------------------------------- les laves émaillées du porche : 1560-2048 (la Trinité 560 × 488, puis six panneaux de 496 × 244)
F_ = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', int(s*K))
def lave(x0, y0, w, h, titre, fond=(238, 168, 60)):
    rayures(x0*K, y0*K, (x0+w)*K, (y0+h)*K, fond); return x0+w/2, y0+h-44
def cartouche(x0, y0, w, h, titre):
    d.rectangle([x0*K, (y0+h-38)*K, (x0+w)*K, (y0+h)*K], fill=(28, 44, 118)); d.rectangle([(x0+4)*K, (y0+h-34)*K, (x0+w-4)*K, (y0+h-4)*K], outline=BLANC, width=2*K); f = F_(24)
    while d.textlength(titre, font=f) > (w-76)*K: f = f.font_variant(size=f.size-2)
    d.text(((x0+w/2)*K, (y0+h-19)*K), titre, font=f, fill=(244, 238, 220), anchor='mm')
    for s in (x0+20, x0+w-20): d.polygon([((s+a*9)*K, (y0+h-19+b*9)*K) for a, b in ((0, -1), (.3, -.3), (1, 0), (.3, .3), (0, 1), (-.3, .3), (-1, 0), (-.3, -.3))], fill=ORC)
    d.rectangle([x0*K, y0*K, (x0+w)*K, (y0+h)*K], outline=(118, 66, 24), width=5*K); d.rectangle([(x0+6)*K, (y0+6)*K, (x0+w-6)*K, (y0+h-42)*K], outline=(150, 40, 30), width=2*K)
def paysage(x0, y0, w, h):
    d.polygon([((x0+a*w)*K, (y0+b*h)*K) for a, b in ((0, .62), (.2, .5), (.42, .58), (.7, .46), (1, .56), (1, .86), (0, .86))], fill=(110, 146, 128)); d.polygon([((x0+a*w)*K, (y0+b*h)*K) for a, b in ((0, .74), (.35, .66), (.7, .72), (1, .66), (1, 1), (0, 1))], fill=(104, 134, 66))
def arbre_(x, y, k): v = V(x*K, y*K, k*K); v.l([(0, 0), (6, 60), (-2, 130)], (96, 66, 38), 12); [(v.o(a*34, 150+b*24, 36, 25, c, (52, 84, 40), 2)) for a, b, c in ((-1.1, 0, (76, 116, 54)), (1.1, .1, (76, 116, 54)), (0, .8, (96, 138, 62)), (-.5, -.4, (88, 128, 58)), (.6, -.3, (88, 128, 58)))]; [v.o(a, b, 5, 5, (206, 52, 40)) for a, b in ((-30, 140), (12, 170), (34, 146), (-8, 146))]
cx, yb = lave(0, 1560, 560, 488, ''); v = V(cx*K, yb*K, 1.7*K); [d.line([(cx*K, 1640*K), ((cx+(r_ := min(420, 272/max(.01, abs(np.cos(a))), (396 if np.sin(a) > 0 else 74)/max(.01, abs(np.sin(a)))))*np.cos(a))*K, (1640+r_*np.sin(a))*K)], fill=(250, 206, 110), width=4*K) for a in np.linspace(0, 2*np.pi, 40)]
v = V(cx*K, 1614*K, 1.0*K); v.o(0, 0, 46, 40, ORC, (176, 110, 40), 3); v.f([(-52, 12), (-16, 20), (0, 30), (16, 20), (52, 12), (20, 2), (8, -22), (0, -30), (-8, -22), (-20, 2)], BLANC, OMB, 3)
P = [(560+496*(i % 3), 1560+244*(i//3)) for i in range(6)]; [lave(*q, 496, 244, '') for q in P]; [paysage(*P[i], 496, 206) for i in (0, 1, 3, 4, 5)]
i = 0; d.polygon([((P[i][0]+a*496)*K, (P[i][1]+b)*K) for a, b in ((.60, 206), (.60, 60), (.80, 14), (1, 60), (1, 206))], fill=(112, 80, 50)); i = 1; d.polygon([((P[i][0]+a*496)*K, (P[i][1]+b)*K) for a, b in ((.24, 206), (.40, 132), (.62, 128), (.80, 206))], fill=(92, 140, 166)); i = 2; [d.rectangle([(P[i][0]+a*496)*K, (P[i][1]+18)*K, (P[i][0]+(a+.11)*496)*K, (P[i][1]+104)*K], fill=(158, 98, 42)) for a in (.05, .28, .61, .84)]
for y0 in (1120, 1340):
    for x in np.arange(128, 2048, 256): v = V(x*K, (y0+192)*K, .98*K); v.l([(0, 0), (4, 60), (0, 128)], (92, 66, 40), 9); [v.f([(0, 122), (np.cos(a)*24, 142+np.sin(a)*22), (np.cos(a)*54, 122+np.sin(a)*34)], (78, 98, 52), (44, 62, 34), 2) for a in np.linspace(-.3, 3.4, 9)]
FD = np.asarray(im.resize((2048, 2048), Image.LANCZOS), float)/255
im2 = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im2); cartouche(0, 1560, 560, 488, 'LA SAINTE TRINITÉ'); [cartouche(*P[i], 496, 244, t) for i, t in enumerate(("ADORATION DES MAGES", "BAPTÊME DE JÉSUS", "LA CÈNE", "ADAM ET ÈVE", "CRÉATION D'ÈVE", "ADAM ET ÈVE CHASSÉS"))]; DEV = np.asarray(im2.resize((2048, 2048), Image.LANCZOS), float)/255
# ---------------------------------------------------------------- les personnages : sculptés, vêtus, éclairés d'en haut à gauche, puis repeints à l'huile
SORTIE, PANS = sys.argv[1], P; sys.argv = ['x', 'x', '8', 'compte']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); _t = open(os.path.dirname(os.path.abspath(__file__))+'/tableaux.py').read()
from notredame_meubles import *; import sculpt, statues, inspect
R, P = np.random.default_rng(12), PANS; S2_ = (-1, 1)
exec(_t[_t.index('def flou('):_t.index('for n, c in dict(p_ciel')]); exec(_t[_t.index('R0 = '):_t.index('for i in seul')])
for n, f in [*[(f'a{k}', statues.apotre(k)) for k in range(5)], ('juge_', statues.assis(0)), ('trone', statues.assis(1)), ('mere_', statues.assis(2)), ('gen', statues.genoux), ('roig', roi_genoux), ('ang', statues.ange(0)), ('vie', statues.vierge), ('adam_', statues.nu(0)), ('eve_', statues.nu(1)), ('fem', sans(statues.apotre(4), barbe=0, cheveux=0, voile=1)), ('fem2', sans(statues.apotre(1), barbe=0, cheveux=0, voile=1)), ('evq', sans(statues.apotre(2), barbe=1, mitre=1))]: modele(n, f, .0065, 5200, 700)
PAL = dict(R='#8f3a30', B='#3d5682', V='#5d7350', W='#ddd2bb', P='#6d4f68', O='#b5823f', M='#6b4c36', C='#c3b28c', T='#3f7370', G='#7d7a78', U='#2746ae', N='#4a3028'); [mat('v_'+k, c) for k, c in PAL.items()]; mat('ch_', '#c99a76'); mat('ail', '#8c7864'); CHV = ('brun', 'chenef', 'ocre', 'creme')
def gens(n, x, z, h, r, m, y=0, rz=0, nb=1, c=0):
    peint(n, x, y, z, h, 'v_'+r, 'v_'+m, rz=rz, cheveux=CHV[c % 4])
    if nb: a = np.linspace(0, 2*pi, 29); zz = h*(.915 if n not in ('gen', 'roig', 'juge_', 'trone', 'mere_') else statues.MOD[n][0][:, 2].max()-.085); nappe([[(x+h*k*math.cos(t), y+.12, z+zz+h*k*math.sin(t)) for t in a] for k in (.128, .114)], 'v_N', vers=(0, -1, 0), L=9); nappe([[(x+h*k*math.cos(t), y+.13, z+zz+h*k*math.sin(t)) for t in a] for k in (.116, .001)], 'dore', vers=(0, -1, 0), L=9)
_p = inspect.getsource(peint).replace('th > .845', 'th > SEUIL').replace('th < .965', 'th < 1-(1-SEUIL)*.30').replace('(c[:, 1] < -.10)', '(c[:, 1] < -.10) | (ASSIS & (abs(c[:, 0]) > .13) & (th > .74) & (th < .88))'); ASSIS = False; SEUIL = .845; exec(_p); _g = gens
def gens(n, *a, **k): global SEUIL, ASSIS; ASSIS = n == 'juge_'; SEUIL = 1-(.215 if ASSIS else .150)/statues.MOD[n][0][:, 2].max() if n in ('juge_', 'trone', 'mere_', 'gen', 'roig') else .845; _g(n, *a, **k)
def arb(x, h, y=.8):
    lisr([(x, y, 0), (x+.04, y, h*.3), (x-.03, y, h*.62)], [.07, .05, .035], 'v_N', 9, 6); [boule(x+math.cos(a)*r*h, y+.12*math.sin(a*3), h*(.74+e), .15*h, m, (1.25, 1, .8), 16, 10) for a, r, e, m in ((0, .24, -.02, 'v_V'), (pi, .24, -.03, 'v_V'), (1, .10, .10, 'fe2'), (2.2, .12, .09, 'fe2'), (4, .08, -.06, 'v_V'), (5.4, .16, .03, 'fe2'))]; [boule(x+a*h, y-.22, h*(.72+b), .035, 'v_R', nu=8, nv=6) for a, b in ((-.2, 0), (.05, .08), (.24, .02), (-.06, -.03), (.13, -.06))]
mat('fe2', '#7a9350')
DEBOUT = ['a0', 'fem', 'a1', 'evq', 'a2', 'fem2', 'a3', 'fem', 'a4']; ROB_ = 'RWBOVCPMTW'; MAN = 'BORMWTGRCP'
def foule(x0, x1, pas, h, sens, g=0, z=0., gen=0):
    for i, x in enumerate(np.arange(x0, x1, pas)):
        k = i+g; n = 'gen' if gen and k % gen == 2 else 'roig' if gen and k % gen == 4 else DEBOUT[(k*4+k//9) % 9]; bas = n in ('gen', 'roig'); gens(n, x+R.uniform(-.05, .05), z+R.uniform(0, .03), h*(1.0 if not bas else 1.18)*(1+.05*math.sin(k*2.3)), ROB_[(k*3) % 10], MAN[(k*7+1) % 10], y=.25*(k % 2)-(.4 if bas else 0), rz=sens*(.75+.35*math.sin(k*1.9)), c=k)
def scene_(nom, x0, y0, w, h, haut, f):   # peindre un pan : la fenêtre de la planche, la hauteur de la scène ; le sol est au bas
    G.objs.clear(); G.objet('t'); f(); scene(); sc = bpy.context.scene
    for o in list(sc.collection.objects): bpy.data.objects.remove(o)
    o, _ = sculpt.poser('t'); o.data.materials.clear(); m = bpy.data.materials.new('t'); m.use_nodes = True; N, K_ = m.node_tree.nodes, m.node_tree.links; a = N.new('ShaderNodeAttribute'); a.attribute_name = 'teinte'; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .8; K_.new(a.outputs['Color'], b.inputs['Base Color']); o.data.materials.append(m); o.data.polygons.foreach_set('material_index', [0]*len(o.data.polygons))
    fond((.80, .78, .80), .55); l = bpy.data.lights.new('s', 'SUN'); l.energy = 2.5; l.angle = .25; l.color = (1., .90, .74); so = bpy.data.objects.new('s', l); so.rotation_euler = (.95, 0, -.75); sc.collection.objects.link(so)
    L_ = haut*w/h; cd = bpy.data.cameras.new('c'); cd.type = 'ORTHO'; cd.ortho_scale = max(L_, haut); co = bpy.data.objects.new('c', cd); co.location = (0, -12, haut/2); co.rotation_euler = (pi/2, 0, 0); sc.collection.objects.link(co); sc.camera = co
    r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; sc.cycles.samples = 40; r.film_transparent = True; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; sc.cycles.use_denoising = False; r.filepath = os.environ['TMPDIR']+'/vp.png'; bpy.ops.render.render(write_still=True); A = np.asarray(Image.open(r.filepath).convert('RGBA'), float)/255
    al = A[..., 3:]; o_ = np.clip(flou(al[..., 0], 3.)-al[..., 0], 0, 1)[..., None]*.75; F0 = FD[y0:y0+h, x0:x0+w]*(1-o_); FD[y0:y0+h, x0:x0+w] = F0*(1-al)+A[..., :3]*al; print(nom, flush=True)
def coupole():
    bx(-.98, .98, .5, .9, .55, 2.35, 'v_M', .05); [lathe(s*1.0, .45, .55, [(.10, 0), (.07, .1), (.07, 1.7), (.12, 1.8), (.0, 2.0)], 'dore', 14) for s in S2_]; bx(-1.6, 1.6, .2, 1.2, .30, .58, 'v_O', .02); bx(-2.0, 2.0, 0, 1.2, .0, .30, 'v_M', .02)
    gens('juge_', 0, .55, 2.75, 'R', 'T', y=.1, c=0)
    for s in S2_:
        gens('ang', s*1.52, .55, 1.95, 'C' if s > 0 else 'W', 'P' if s > 0 else 'M', y=.2, rz=-s*.5, c=2)
        for (dx, z, a) in ((3.75, 2.75, 1.15), (4.35, 2.35, .95)):
            with G.at(s*(dx-1.0), 0, z, ry=-s*a): gens('ang', 0, 0, 1.25, 'N' if dx < 3 else 'P', 'M', rz=-s*.5, nb=0, c=1)
        for i, x in enumerate((2.65, 3.05, 3.42, 3.82, 4.2, 4.6, 4.95)): gens(DEBOUT[(i*2+(s > 0)*3) % 9], s*x, .02+.10*(i % 2), 1.72, 'RMBCPVW'[(i+(s > 0)*2) % 7], 'BRCVMOP'[(i*3+(s > 0)) % 7], y=.3*(i % 2)-.2, rz=-s*(.7+.2*math.sin(i*2)), c=i+(s > 0))
        for i, x in enumerate((2.15, 1.62, 1.12)): gens('gen' if i % 2 else 'roig', s*x, .0, 1.55, 'WRVBOP'[i+(s > 0)*3], 'MPTCWR'[i+(s > 0)*3], y=-.9, rz=-s*(1.5-.15*i), c=i, nb=0)
        gens('gen', s*.52, 0, 1.0, 'W' if s > 0 else 'R', 'C', y=-1.1, rz=-s*1.9, nb=0, c=2)
    gens('a2', 0, 0, 1.18, 'N', 'W', y=-1.0, c=3)
S2_ = (-1, 1)
def trinite():
    [bx(-2.4-.2*k, 2.4+.2*k, .4-.4*k, 1.5, 0, .5-.22*k, 'v_C', .02) for k in range(2)]; bx(-1.35, 1.35, .7, 1.1, .4, 2.5, 'v_O', .06)
    for s in S2_: gens('juge_', s*.62, .48, 2.35, 'W', 'U', y=0, rz=-s*.10, c=3 if s > 0 else 0)
    for s in S2_: [gens(DEBOUT[(i*2+(s > 0)) % 9], s*x, .0, 1.9, 'RVOB'[(i+(s > 0)) % 4], 'BWPR'[i % 4], y=-.2+.35*(i % 2), rz=-s*.8, c=i) for i, x in enumerate((1.55, 1.95, 2.3))]
def mages(): gens('mere_', 1.35, .0, 1.72, 'R', 'U', rz=-.7, y=.1); gens('a3', 1.95, 0, 1.62, 'M', 'O', rz=-.6, y=.5, c=3); gens('roig', .45, 0, 1.75, 'O', 'R', rz=1.5, y=-.4, nb=0, c=3); gens('roig', -.35, 0, 1.75, 'V', 'P', rz=1.4, y=-.2, nb=0); gens('a4', -1.15, 0, 1.55, 'B', 'O', rz=.9, c=1); gens('a1', -1.75, 0, 1.55, 'W', 'R', rz=.9, nb=0)
def nus(n, x, h, rz=0): V_, F_2 = statues.MOD[n]; G.add((V_*h) @ np.array([[math.cos(rz), math.sin(rz), 0], [-math.sin(rz), math.cos(rz), 0], [0, 0, 1]])+np.array([x, 0, 0]), [F_2], 'ch_', L=99, ang=62)
def bapteme(): arb(1.95, 1.7); nus('adam_', .02, 1.5, .15); lisr([(-.18, .02, .82), (0, -.16, .80), (.18, .02, .82)], .055, 'v_W', 8); gens('a3', 1.1, 0, 1.68, 'M', 'C', rz=-.9); gens('ang', -1.15, 0, 1.62, 'W', 'P', rz=.8, c=2); gens('ang', -1.8, 0, 1.55, 'R', 'W', rz=.8, y=.4, c=2)
def cene():
    [gens(DEBOUT[(i*2) % 9] if DEBOUT[(i*2) % 9][0] == 'a' else 'a'+str(i % 5), x, .1, 1.5, 'RVOBPMCWGT'[i % 10], 'BWPRMTORCV'[(i*3) % 10], y=.3, rz=-math.copysign(.8, x), c=i) for i, x in enumerate((-2.05, -1.7, -1.35, -1.0, -.62, .62, 1.0, 1.35, 1.7, 2.05))]; gens('a0', 0, .12, 1.66, 'R', 'B', y=.2); bx(-2.15, 2.15, -.7, -.1, .62, .68, 'v_W', .02); nappe([[(x, -.7-.02*math.sin(x*22), z) for x in np.linspace(-2.15, 2.15, 90)] for z in (.05, .64)], 'v_W', vers=(0, -1, 0), L=9); [boule(x, -.45, .70, .055, 'v_O', (1.3, 1, .7)) for x in np.arange(-1.9, 2, .42)]; lathe(0, -.5, .68, [(.05, 0), (.02, .04), (.02, .1), (.06, .16), (.055, .22)], 'dore', 12)
def adam(): arb(0, 1.85); lisr([(.10+.10*math.sin(t*9), .62-.05*math.cos(t*9), .1+t*1.0) for t in np.linspace(0, 1, 16)], .028, 'v_G', 8); nus('adam_', -.85, 1.55, .5); nus('eve_', .85, 1.5, -.5)
def creation(): arb(-1.75, 1.75); arb(1.85, 1.6); nus('eve_', -.35, 1.5, .7); gens('a0', .75, 0, 1.72, 'R', 'B', rz=-.9, c=3)
def chasses(): arb(-1.95, 1.75); nus('eve_', -1.15, 1.45, -.6); nus('adam_', -.35, 1.55, -.7); gens('ang', 1.1, 0, 1.7, 'W', 'R', rz=-.6, c=2); tube([(.75, -.3, .95), (.25, -.35, 1.6)], .025, 'dore', 8)
scene_('coupole', 0, 0, 2048, 886, 4.35, coupole); scene_('abside', 0, 915, 2048, 185, 1.72, lambda: foule(-9.4, 9.5, .335, 1.52, 1, 0, .02, 9))
for r in range(2): scene_('nef', 0, 1139+220*r, 2048, 173, 1.70, lambda: foule(-10, 10.1, .50, 1.55, 1, r*11+3, .02))
scene_('trinite', 6, 1566, 548, 440, 3.6, trinite)
for i, f in enumerate((mages, bapteme, cene, adam, creation, chasses)): scene_(f.__name__, P[i][0]+6, P[i][1]+6, 484, 196, 1.86, f)
def huile_(A, rs):   # la touche courte des peintres de l'Institut : lisse, les bords gardés
    h, w, _ = A.shape
    for r in rs:
        best = np.full((h, w), 1e9); O = A.copy(); g = A.mean(2); k = r+1; M = np.stack([moy(A[..., c], k) for c in range(3)], 2); V2 = moy(g*g, k)-moy(g, k)**2
        for dy in (-r//2, r//2+1):
            for dx in (-r//2, r//2+1): s = np.roll(V2, (dy, dx), (0, 1)); m = s < best; best[m] = s[m]; O[m] = np.roll(M, (dy, dx), (0, 1))[m]
        A = .35*A+.65*O
    return A
A = huile_(FD, (2,)); g_ = lambda a: (lambda n: n/n.std())(flou(R0.normal(size=(2048, 2048)), a)); A = A*(1+.022*g_((1, 4))+.02*g_((9, 9))+.035*g_((50, 50)))[..., None]; y = np.arange(2048)[:, None, None]; A = np.where(y < 1560, A*np.array([1.0, .95, .84])*.97, A*1.04); dv = DEV[..., 3:]; A = A*(1-dv)+DEV[..., :3]*dv
Image.fromarray((np.clip(A, 0, 1)*255).astype('u1')).save(SORTIE+'/vincent.webp', quality=88, method=6); Image.fromarray(np.full((8, 8, 3), (128, 128, 255), 'u1')).save(SORTIE+'/vincent_n.webp')

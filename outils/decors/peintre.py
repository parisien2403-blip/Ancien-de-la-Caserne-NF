# Le peintre du quai : le chevalet, la toile sur son châssis, la palette, le pinceau, la boîte de couleurs ; et la pièce des vœux ; deux finesses
#   python peintre.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/fous.py").read().split("SH, W = ")[0]+"\n"+[l for l in open(ICI+"/fous.py") if l.startswith("disque")][0])
from glaise import Glaise, reduire
from math import sqrt
for n, c in (('pgarg', '#cfc7b4'), ('pmousse', '#bdb99c'), ('pnoir', '#b3ab9a'), ('acajou', '#6a2a18'), ('marquet', '#c88a4a'), ('velours', '#8a1424'), ('porcel', '#f2dccb'), ('tulle', '#f8d9e2'), ('satin', '#e58aa6'), ('croute', '#d08a3a'), ('croute2', '#b8722e'), ('mie', '#f0dcae'), ('or_cle', '#e8b440'), ('or_boite', '#d9a53c'), ('verre_miroir', '#c8d4dc')): mat(n, c, rough=.8)
objet = lambda n: G.objet(n)
def argile(b0, b1, pas, m, nf, f, quoi=None, L=9): g = Glaise(b0, b1, pas); f(g); V, F = g.peau(2); V, F = reduire(V, F, nf); K = None if quoi is None else quoi(V, F); G.add(V, F, m, L=L) if K is None else [G.add(V, F[K == k], m[k], L=L) for k in range(len(m)) if (K == k).any()]
A_ = lambda *v: np.array(v, float); P_ = lambda x, y, z: (x, -z, y); R_ = np.random.default_rng(7); TB = R_.random((32, 32, 32))   # P_ : les mesures du jeu (y en haut, z devant)
def bruit(P): i = np.floor(P).astype(int); f = P-i; f = f*f*(3-2*f); a = lambda x, y, z: TB[(i[:, 0]+x) % 32, (i[:, 1]+y) % 32, (i[:, 2]+z) % 32]; m = lambda u, v, t: u+(v-u)*t; return m(m(m(a(0, 0, 0), a(1, 0, 0), f[:, 0]), m(a(0, 1, 0), a(1, 1, 0), f[:, 0]), f[:, 1]), m(m(a(0, 0, 1), a(1, 0, 1), f[:, 0]), m(a(0, 1, 1), a(1, 1, 1), f[:, 0]), f[:, 1]), f[:, 2])

for n, c in (('hetre', '#b98a55'), ('hetre2', '#96683a'), ('lin', '#cdbf9f'), ('laiton', '#c79a4a'), ('fer', '#4a4a4e'), ('soie', '#6a4426'), ('poil', '#e2cda4'), ('plomb', '#b9bcc0'), ('p_rouge', '#b02a22'), ('p_ocre', '#cf9434'), ('p_bleu', '#2f4f96'), ('p_vert', '#3f6e46'), ('p_blanc', '#f2efe4'), ('p_terre', '#6a3a22'), ('p_rose', '#dd9a8c'), ('p_ciel', '#8fb6cf'), ('or_piece', '#e4b64a'), ('faience', '#e9e4d6')): mat(n, c, rough=.8)
S2 = (1, -1)
def latte(a, b, w, e, m='hetre', u=(0, -1, 0)):   # une latte de bois aux arêtes adoucies, de a à b ; u : la face
    a, b, u = A_(*a), A_(*b), A_(*u); d = (b-a)/np.linalg.norm(b-a); u = u-(u @ d)*d; u /= np.linalg.norm(u); v = np.cross(d, u); c = min(w, e)*.18
    pr = [(x, y) for x, y in ((-w+c, -e), (w-c, -e), (w, -e+c), (w, e-c), (w-c, e), (-w+c, e), (-w, e-c), (-w, -e+c))]; nappe([[tuple(p+v*x+u*y) for x, y in pr+pr[:1]] for p in (a, a+d*.004, b-d*.004, b)], m)
    for p, s in ((a, 1), (b, -1)): q = [tuple(p+v*x+u*y) for x, y in pr]; G.add(np.array(q), np.array([(0, i+1, i) if s > 0 else (0, i, i+1) for i in range(1, 7)]), m, L=9)
objet('chevalet')   # le chevalet de campagne : trois pieds de hêtre, la crémaillère, la tablette, les papillons de laiton ; le peintre est du côté -y
for s in S2: latte((s*.055, .02, 1.72), (s*.40, -.34, .0), .021, .012); lathe(s*.392, -.332, 0, [(0, 0), (.014, .001), (.011, .03), (0, .031)], 'laiton', 10)
latte((0, .035, 1.70), (0, .62, .0), .021, .012); latte((0, .0, .52), (0, -.005, 1.98), .024, .011, 'hetre2'); latte((-.24, -.105, .74), (.24, -.105, .74), .016, .012); latte((-.085, .012, 1.66), (.085, .012, 1.66), .026, .016)
latte((-.36, -.125, 1.045), (.36, -.125, 1.045), .046, .011, 'hetre', (0, 0, 1)); latte((-.36, -.172, 1.058), (.36, -.172, 1.058), .014, .006); latte((-.05, -.03, 1.705), (.05, -.03, 1.705), .026, .034, 'hetre2')
for x, z in ((0, 1.10), (0, 1.60), (-.20, .74), (.20, .74)): lathe(x, -.135 if z > 1 else -.12, z, [(0, -.006), (.012, -.005), (.012, .005), (0, .006)], 'laiton', 12); [boule(x+s*.017, -.135 if z > 1 else -.12, z, .010, 'laiton', (1.3, .4, .8), 10, 6) for s in S2]
for i in range(14): boule(0, -.018, 1.12+i*.032, .0038, 'fer', (1.6, 1, .6), 6, 4)
objet('toile')   # la toile de lin sur son châssis : les chants cloutés, le dos et ses clés ; le devant (vide) est en y = 0, x de -.46 à .46, z de 0 à .69
W, H = .46, .69
for a, b in (((-W, 0, 0), (W, 0, 0)), ((W, 0, 0), (W, 0, H)), ((W, 0, H), (-W, 0, H)), ((-W, 0, H), (-W, 0, 0))):
    a, b = A_(*a), A_(*b); nappe([[tuple(a+(b-a)*t+A_(0, y, 0)) for t in np.linspace(0, 1, 6)] for y in (0, .024)], 'lin', double=True)
    for i in range(11): p = a+(b-a)*(i+.5)/11+A_(0, .013, 0); boule(*p, .0028, 'fer', (1, 1, 1), 6, 4)
nappe([[(x, .020, z) for x in np.linspace(-W+.02, W-.02, 5)] for z in np.linspace(.02, H-.02, 5)], 'lin', double=True)
for x in (-W+.026, W-.026, 0): latte((x, .030, .003), (x, .030, H-.003), .024, .009, 'hetre2')
for z in (.026, H-.026): latte((-W+.003, .031, z), (W-.003, .031, z), .024, .009, 'hetre2')
objet('palette')   # la palette, le trou du pouce, les couleurs en tas, les mélanges
def pal(g):
    [g.ell((x, y, 0), (rx, ry, .0052), .02) for x, y, rx, ry in ((0, 0, .150, .098), (.06, .02, .115, .090), (-.075, -.012, .085, .080))]; g.ell((-.095, -.020, 0), (.021, .016, .05), .002, True); g.ell((-.170, -.070, 0), (.045, .034, .05), .004, True)
argile((-.20, -.13, -.03), (.21, .14, .03), .0022 if not LOIN else .0045, 'hetre', F_(6000, 1100), pal)
for i, c in enumerate(('p_blanc', 'p_ocre', 'p_rose', 'p_rouge', 'p_terre', 'p_vert', 'p_bleu', 'p_ciel')):
    a = -.35+i*.36; x, y = .035+.120*cos(a), .010+.070*sin(a); argile((x-.03, y-.03, 0), (x+.03, y+.03, .03), .0014 if not LOIN else .0026, c, F_(500, 160), lambda g: (g.ell((x, y, .004), (.0165, .0135, .0065), .003), g.meche([(x-.008, y, .009), (x, y+.004, .0130), (x+.007, y-.002, .0185)], [.0075, .0060, .0012], .003, 5), g.meche([(x, y-.004, .006), (x-.018*cos(a), y-.022*sin(a), .0052)], [.006, .0025], .003, 4)))
for x, y, c in ((.03, .005, 'p_ciel'), (.065, .012, 'p_rose'), (.005, .030, 'p_ocre'), (.045, -.020, 'p_blanc')): boule(x, y, .0052, .013, c, (1.6, .9, .13), 12, 6)
objet('pinceau')   # la pointe à l'origine, le manche monte vers +z
lathe(0, 0, 0, [(0, 0), (.0016, .003), (.0046, .012), (.0052, .022), (.0040, .030)], 'soie', F_(12, 8)); lathe(0, 0, .029, [(.0041, 0), (.0046, .002), (.0044, .010), (.0048, .012), (.0044, .014), (.0042, .034)], 'laiton', F_(12, 8)); lathe(0, 0, .062, [(.0042, 0), (.0062, .025), (.0050, .07), (.0034, .16), (.0030, .215), (0, .220)], 'p_terre', F_(12, 8)); lathe(0, 0, -.0005, [(0, 0), (.0020, .002), (.0044, .010), (.0040, .014)], 'p_ciel', F_(12, 8))
objet('boite')   # la boîte de peintre ouverte : les tubes de plomb, les chiffons, le godet, le bouquet de pinceaux dans leur pot
bx(-.22, .22, -.15, .15, 0, .012, 'hetre2', .003); [bx(-.22, .22, y-.006, y+.006, 0, .075, 'hetre', .003) for y in (-.15, .15)]; [bx(x-.006, x+.006, -.15, .15, 0, .075, 'hetre', .003) for x in (-.22, 0, .22)]
nappe([[(x, .155+.05*t, .075+.29*t) for x in np.linspace(-.22, .22, 4)] for t in np.linspace(0, 1, 4)], 'hetre', double=True); latte((-.22, .15, .075), (-.22, .20, .365), .010, .008); latte((.22, .15, .075), (.22, .20, .365), .010, .008); latte((-.22, .205, .365), (.22, .205, .365), .010, .008)
COL = ('p_rouge', 'p_ocre', 'p_bleu', 'p_vert', 'p_terre', 'p_blanc', 'p_rose', 'p_ciel')
for i in range(14):
    x, y, a = R_.uniform(-.19, -.03), R_.uniform(-.11, .11), R_.uniform(-.5, .5); d = A_(cos(a), sin(a), 0); n = A_(-sin(a), cos(a), 0); z = .024+.014*(i // 5); P0 = A_(max(-.17, min(-.075, x)), y, z)
    nappe([[tuple(P0+d*(.075*t-.02)+n*(.0098*cos(u))+A_(0, 0, .0092*sin(u)*max(.08, 1-(1-t)**3))) for u in np.linspace(0, 2*pi, 11)] for t in (0, .15, .4, .7, .92, 1)], 'plomb'); nappe([[tuple(P0+d*(.075*t-.02)+n*(.0103*cos(u))+A_(0, 0, .0097*sin(u)*max(.08, 1-(1-t)**3))) for u in np.linspace(0, 2*pi, 11)] for t in (.34, .62)], COL[i % 8]); q = P0+d*.055; tube([tuple(q), tuple(q+d*.012)], .0045, 'fer', 8)
lathe(.12, 0, .012, [(0, 0), (.036, 0), (.040, .010), (.034, .05), (.038, .095), (.036, .097), (.031, .05), (0, .02)], 'faience', F_(24, 14))
for i in range(9): a, r = i*2.4, .012+.012*(i % 3)/2; p, q = A_(.12+r*.5*cos(a), r*.5*sin(a), .04), A_(.12+r*2.1*cos(a), r*2.1*sin(a), .27+.02*(i % 4)); tube([tuple(p), tuple(q)], .0034, ('hetre', 'p_terre', 'p_rouge')[i % 3], 7); d = (q-p)/np.linalg.norm(q-p); tube([tuple(q), tuple(q+d*.022)], .0042, 'laiton', 7); tube([tuple(q+d*.022), tuple(q+d*.040), tuple(q+d*.052)], [.0050, .0046, .0010], ('soie', 'poil')[i % 2], 7)
objet('piece')   # la pièce à souhait : le listel, le grènetis, l'étoile à huit branches et ses rameaux, en relief ; à plat, rayon 1 (le jeu la réduit)
lathe(0, 0, -.055, [(0, 0), (.90, 0), (.92, -.022), (.99, -.022), (1.0, -.010), (1.0, .120), (.99, .132), (.92, .132), (.90, .110), (0, .110)], 'or_piece', F_(96, 40))
for i in range(F_(72, 36)): a = i*2*pi/F_(72, 36); [boule(.865*cos(a), .865*sin(a), z, .020, 'or_piece', (1, 1, .8), 6, 4) for z in (.056, -.056)]
for sg in S2:
    for i in range(8): a = i*pi/4; r = .50 if i % 2 == 0 else .34; w = .075; P0 = [(0, 0, sg*.112), (w*cos(a+pi/8*3)*1.2, w*sin(a+pi/8*3)*1.2, sg*.056), (r*cos(a), r*sin(a), sg*.056), (w*cos(a-pi/8*3)*1.2, w*sin(a-pi/8*3)*1.2, sg*.056)]; G.add(np.array(P0), np.array([(0, 2, 1), (0, 3, 2)] if sg > 0 else [(0, 1, 2), (0, 2, 3)]), 'or_piece', L=9)
    for q in S2:
        P1 = [(q*.69*sin(b), -.69*cos(b), sg*.060) for b in np.linspace(.18, 2.5, 14)]; tube(P1, .010, 'or_piece', 6)
        for j in range(1, 13): b = .18+j*.18; [boule(q*(.69+e*.055)*sin(b+.05), -(.69+e*.055)*cos(b+.05), sg*.062, .055, 'or_piece', (.95, .42, .30), 8, 5) for e in S2]
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/peintre.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.015).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/peintre{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

"""(10.610) Chez Mouchon : les images du snack, toutes modelées ici — la fresque du mur (la boîte, le burger, les tours au soleil couchant), les petits bonshommes des affiches, les plats de la carte. Rendues une à une dans $MO (dossier de travail), puis mises en page par mouchon_cartes.py.
   python mouchon_dessins.py fresque | plats | bons"""
from bornes_lib import *
D = os.environ['MO']; Q = sys.argv[1:]
def sauve(nom, a): Image.fromarray(a).save(f'{D}/{nom}.png'); print(nom, a.shape, flush=True)
PAIN = lambda: noeuds('#c9782c', '#eab264', 2.2, .42, .06, (.25, .75)); MIE = lambda: mat('#ffe9bd', .8, bruit=.4, be=14); SAL = lambda: mat('#6cc23a', .5, sss=.2); TOM = lambda: mat('#e0301c', .25, vernis=.8); FROM = lambda: mat('#ffc62a', .35, sss=.2); VIA = lambda: noeuds('#4a2412', '#7a4122', 7, .7, .8); FRI = lambda: noeuds('#eaa62a', '#ffdd70', 3, .5, .15)
rs = np.random.default_rng(4)
def feuille(m, R, z, p, sx=1., n=90, amp=.10, k=11):   # la salade froissée
    V = [(0, 0, z)]; F = []
    for j in range(1, 7):
        for i in range(n): a = 2*pi*i/n; r = R*(j/6)*(1+(.05*sin(a*5+1)+.03*sin(a*k)) * (j/6)); V.append((r*cos(a)*sx, r*sin(a), z+(j/6)**3*(amp*sin(a*k)+amp*.5*sin(a*(k*2+3)))-(j/6)**4*.05))
    for i in range(n): F.append((0, 1+i, 1+(i+1) % n))
    for j in range(5):
        for i in range(n): a, b = 1+j*n+i, 1+j*n+(i+1) % n; F.append((a, a+n, b+n, b))
    o = maille(V, F, m, p); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .03; return o
def frite(p, l, r, L=1., m=None): return boite(m or FRI(), l, (.13, .13, L), p, r, .03)
def tas(p, n, R, h, L=.9, z=0):   # une montagne de frites
    m = [FRI() for _ in range(3)]
    for i in range(n): a = i*2.4; q = math.sqrt((i+.5)/n); frite(p, (R*q*cos(a), R*q*sin(a), z+h*(1-q**1.6)*(.35+.65*rs.random())+.08), (pi/2+rs.normal()*.35, rs.random()*pi, rs.random()*pi), L*(.7+.5*rs.random()), m[i % 3])
def burger(p, et=1, chapeau=0):
    P_, M_ = PAIN(), MIE(); tour(P_, [(0, 0), (.86, 0), (.98, .08), (1., .20), (.96, .28), (0, .28)], p); tour(M_, [(0, .285), (.95, .285), (.94, .31), (0, .31)], p); z = .32
    feuille(SAL(), 1.16, z+.04, p); z += .08
    for k in range(et): tour(VIA(), [(0, z), (.96, z), (1.02, z+.06), (1.02, z+.17), (.94, z+.24), (0, z+.24)], p); z += .24; maille(*nap(1.02, z+.02), FROM(), p); z += .05
    [cyl(TOM(), (.42*cos(a), .42*sin(a), z+.05), .52, None, .09, p, bis=.03) for a in (.4, 2.5, 4.6)]; z += .11; feuille(SAL(), 1.10, z+.02, p, k=13); z += .05; tour(M_, [(0, z), (.94, z), (.95, z+.03)], p); tour(P_, [(.95, z+.02), (1.0, z+.10), (.99, z+.24), (.88, z+.46), (.66, z+.64), (.36, z+.75), (0, z+.79)], p)
    g = mat('#fff0c8', .5)
    for i in range(70): a = i*2.4; q = .86*math.sqrt((i+.5)/70); zz = z+.79-.55*q**2.6-.02*q; sph(g, (q*cos(a), q*sin(a), zz), (.045, .026, .02), p, (0, q*.9, a), 10)
    return z
def nap(R, z):   # la tranche de fromage qui fond
    n = 24; V = []; F = []
    for i in range(n+1):
        for j in range(n+1): x, y = (i/n*2-1)*R*1.02, (j/n*2-1)*R*1.02; d = math.hypot(x, y); V.append((x, y, z-max(0, d-R*.93)*1.15))
    for i in range(n):
        for j in range(n): a = i*(n+1)+j; F.append((a, a+n+1, a+n+2, a+1))
    return V, F
def baguette(p, dedans='viande', L=1.9):   # un sandwich long, ouvert vers nous
    P_ = PAIN(); M_ = MIE(); blob(P_, [(-L, 0, .0, .40, L, 0, .0, .40)], .02, p, .05, l=(0, .12, 0), e=(1, 1.1, .78)); o = blob(P_, [(-L, 0, 0, .40, L, 0, 0, .40)], .02, p, .05, l=(0, .18, .60), r=(-.30, 0, 0), e=(1, 1.1, .80)); boite(M_, (0, .10, .28), (L*2.1, .74, .10), p, bis=.04); boite(M_, (0, .20, .44), (L*2.1, .72, .08), p, (-.15, 0, 0), .04)
    [cyl(P_, (x, -.02 if x else 0, .915-abs(x)*.02), .02, None, .5, p, (pi/2, 0, .5)) for x in np.arange(-1.4, 1.6, .55)]
    for i in range(9): x = -L+.1+i*L*2/8.6; feuille(SAL(), .34, .36, G(p, (x, -.34, 0), (.5, 0, i)), n=40, k=7, amp=.06)
    if dedans == 'viande':
        for i in range(34): sph(VIA() if i % 3 else noeuds('#8a4a22', '#c07a3a', 6, .6, .6), (-L+.15+rs.random()*(L*2-.3), -.42+rs.random()*.22, .36+rs.random()*.16), (.16, .10, .08), p, tuple(rs.random(3)*3), 14)
    if dedans in ('viande', 'jambon'): [cyl(TOM(), (x, -.36, .42), .24, None, .06, p, (.35, .1, 0), bis=.02) for x in np.linspace(-L+.4, L-.4, 5)]
    if dedans == 'jambon': [feuille(mat('#f29aa0', .4, sss=.3), .44, .46, G(p, (x, -.18, 0), (.35, 0, x)), n=36, k=5, amp=.09) for x in np.linspace(-L+.3, L-.3, 6)]; [boite(FROM(), (x, -.36, .40), (.5, .5, .03), p, (.3, 0, .5), .01) for x in (-1, 0, 1)]
    if dedans == 'merguez': [tube(noeuds('#7a1c10', '#b03a1c', 5, .35, .3), [(x-.85, -.42, .42), (x-.3, -.47, .46), (x+.4, -.45, .44), (x+.85, -.40, .42)], [.13, .15, .15, .13], p) for x in (-.9, .9)]
def saucisse(p, m, L=1.5, l=(0, 0, 0), r=.2): return blob(m, [(-L, 0, .08, r, -L*.4, 0, 0, r), (-L*.4, 0, 0, r, L*.4, 0, 0, r), (L*.4, 0, 0, r, L, 0, .08, r)], .08, p, .04, l=l)
def hotdog(p): P_ = PAIN(); [blob(P_, [(-1.25, 0, 0, .34, 1.25, 0, 0, .34)], .02, p, .05, l=(0, s*.30, .0), r=(s*.3, 0, 0), e=(1, 1, .9)) for s in (-1, 1)]; saucisse(p, mat('#c8441c', .22, vernis=1, sss=.1), 1.62, (0, 0, .28), .24); tube(mat('#ffd21c', .2, vernis=1), [(-1.5+i*.2, .12*(-1)**i, .54-.0*i) for i in range(16)], .05, p)
def croque(p): boite(noeuds('#b0641e', '#e8ae58', 3, .6, .3), (0, 0, .12), (1.9, 1.7, .22), p, bis=.09); boite(mat('#f0929a', .4, sss=.3), (0, 0, .27), (1.94, 1.74, .07), p, bis=.03); maille(*nap(.98, .33), FROM(), p); boite(noeuds('#a8581a', '#ecc068', 3, .6, .3), (0, 0, .46), (1.9, 1.7, .22), p, bis=.09); blob(noeuds('#d88a22', '#ffd86a', 3, .4, .4), [(x, y, .60, .30) for x in (-.6, -.2, .25, .65) for y in (-.5, 0, .5)], .25, p, .05, l=(0, 0, .30), e=(1, 1, .5))
def painpizza(p):
    blob(PAIN(), [(-1.7, 0, 0, .52, 1.7, 0, 0, .52)], .02, p, .05, e=(1, 1, .45)); blob(mat('#d23a1c', .5, bruit=.4), [(-1.6, 0, 0, .44, 1.6, 0, 0, .44)], .02, p, .05, l=(0, 0, .10), e=(1, 1, .42)); blob(noeuds('#ffc84a', '#fff0b0', 3, .4, .3), [(-1.5+i*.3, .16*(-1)**i, 0, .28) for i in range(11)], .2, p, .05, l=(0, 0, .20), e=(1, 1, .45))
    [cyl(mat('#b03a26', .4, vernis=.4), (-1.4+i*.47, .14*(-1)**i, .34), .19, None, .04, p, (.1*(-1)**i, .1, 0), bis=.015) for i in range(7)]; [tore(mat('#1c1a22', .2, vernis=1), (-1.2+i*.5, -.20*(-1)**i, .36), .07, .035, p) for i in range(6)]; [sph(SAL(), (-1.5+i*.4, .05, .35), (.10, .05, .02), p, (0, 0, i)) for i in range(8)]
def brochette(p): cyl(mat('#d8b070', .6), (0, 0, 0), .035, None, 4.4, p, (0, pi/2, 0)); [(sph(VIA(), (x, 0, 0), (.24, .27, .27), p, (i, 0, 0)) if i % 2 == 0 else boite(mat(('#e03020', '#58b030', '#ffd040')[i//2 % 3], .3, vernis=.6), (x, 0, 0), (.12, .52, .5), p, (i*.4, 0, 0), .05)) for i, x in enumerate(np.linspace(-1.5, 1.5, 11))]
def boite_s(p, c='#d81c24', t=''):   # la canette
    tour(mat(c, .22, .55, vernis=.8), [(0, 0), (.50, 0), (.60, .10), (.62, .16), (.62, 1.92), (.60, 2.0)], p); tour(mat('#dfe4ea', .22, .8), [(.60, 2.0), (.54, 2.10), (.53, 2.16), (.50, 2.16), (.48, 2.08), (0, 2.08)], p); tore(mat('#dfe4ea', .2, .8), (.02, -.12, 2.13), .13, .03, p); tour(mat('#ffffff', .3), [(.622, .50), (.622, .62)], p); tour(mat('#ffffff', .3), [(.622, 1.52), (.622, 1.58)], p)
def oeuf(p): blob(mat('#fffdf4', .3, vernis=.6), [(0, 0, 0, .5), (.4, .1, 0, .36), (-.3, .25, 0, .38), (0, -.4, 0, .3)], .15, p, .05, e=(1, 1, .16)); sph(mat('#ffb01c', .15, vernis=1, sss=.2), (.05, 0, .06), (.24, .24, .16), p)
def cornet(p, n=26, z=.55): plaque(mat('#ffffff', .5), [(-.62, -.95), (.62, -.95), (.80, .55), (.4, .42), (0, .55), (-.4, .42), (-.80, .55)], .7, p, .06); [boite(mat('#d81c24', .5), (x, -.365, -.24+abs(x)*0), (.16, .02, 1.36), p, (0, x*.12, 0), .005) for x in (-.55, -.2, .2, .55)]; [frite(p, (-.66+1.32*i/(n-1), -.18+.36*rs.random(), z+.10+.25*rs.random()), (rs.normal()*.12, (-.66+1.32*i/(n-1))*.45+rs.normal()*.10, 0), 1.1+.5*rs.random()) for i in range(n)]
# ---- les bonshommes : un plat, deux yeux, un sourire, des bras à gants blancs, une toque
def gant(p, l, pouce=0, s=1): m = mat('#ffffff', .4); g = G(p, l); B = [(0, 0, 0, .20), (.0, -.02, .16, .13)]+([(-s*.02, -.02, .16, .09, -s*.02, -.04, .44, .08), (s*.16, -.10, .02, .08, s*.02, -.2, .06, .08)] if pouce else [(-.12, 0, .14, .07, -.20, 0, .36, .06), (0, 0, .18, .07, 0, 0, .42, .06), (.12, 0, .14, .07, .20, 0, .34, .06)]); blob(m, B, .06, g, .03); return g
def bras(p, c, a, b, pouce=0, s=1): m = tuple((np.array(a)+np.array(b))/2+np.array((s*.22, -.05, -.18))); tube(mat(c, .4), [a, m, b], .085, p); gant(p, tuple(np.array(b)+np.array((0, 0, .12))), pouce, s)
def toque(p, l, e=1.): g = G(p, l, e=e); m = mat('#ffffff', .6, sss=.2); cyl(m, (0, 0, .12), .42, .44, .34, g, bis=.04); blob(m, [(0, 0, .50, .34), (.34, 0, .44, .28), (-.34, 0, .44, .28), (.12, -.2, .46, .28), (-.14, -.2, .48, .28), (0, .2, .5, .28)], .06, g, .04)
def tete(p, y, z, e=1., d=.24, lun=0):
    g = G(p, (0, y, z), e=e)
    if lun: [sph(mat('#101018', .06, vernis=1), (s*d*1.05, -.05, 0), (.27, .08, .20), g) for s in (-1, 1)]; boite(mat('#101018', .1, vernis=1), (0, -.05, .07), (.9, .06, .05), g); [boite(mat('#ffffff', e=1.5), (s*d-.10, -.135, .06), (.10, .01, .03), g, (0, .6, 0), 0) for s in (-1, 1)]
    else: [oeil(g, (s*d, 0, 0), .21, '#3a6ad8' if 0 else '#2a1a12', (.1*s*-1, 0)) for s in (-1, 1)]; [tube(mat('#3a1a0c', .5), [(s*(d-.14), -.10, .29), (s*d, -.14, .36), (s*(d+.16), -.08, .30)], .03, g) for s in (-1, 1)]
    bouche(g, (0, .02, -.36), .32, .17); return g
if 'plats' in Q:
    for nom, f, larg, haut, vz in (('hamburger', lambda g: burger(g), 2.9, .62, 3.2), ('double', lambda g: burger(g, 2), 2.9, .72, 3.0), ('americain', lambda g: (baguette(g), [frite(g, (-1.6+i*.17, -.50+rs.random()*.2, .5+rs.random()*.12), (rs.random()*3, rs.random()*3, rs.random()), .55) for i in range(20)]), 5.4, .42, 3.6), ('bagnat', lambda g: baguette(g, 'jambon'), 5.4, .42, 3.6), ('merguez', lambda g: baguette(g, 'merguez'), 5.4, .42, 3.6), ('hotdog', hotdog, 4.0, .45, 4.6), ('croque', croque, 3.0, .6, 4.2), ('painpizza', painpizza, 4.9, .42, 5.4), ('brochette', brochette, 4.8, .25, 4.0), ('canette', boite_s, 2.6, 1.05, 2.0), ('orangeade', lambda g: boite_s(g, '#ff8a1c'), 2.6, 1.05, 2.0), ('oeuf', oeuf, 2.4, .6, 6), ('cornet', cornet, 3.0, 1.1, 1.0), ('mont', lambda g: tas(g, 150, 1.7, 1.25), 5.0, .6, 3.4)):
        if len(Q) > 1 and nom not in Q[1:]: continue
        neuf(56); studio('#fff2e0', '#ffd0a0', '#ffe0c0', 1.15, ('#d8c8c0', .7)); z = {'canette': 1.05, 'orangeade': 1.05, 'cornet': .15}.get(nom, .4); camera((0, -10, vz+z), (0, 0, z), larg); f(G(r=(0, 0, .0 if nom in ('hamburger', 'double', 'cornet', 'canette', 'orangeade') else .22))); W = 640; sauve('plat_'+nom, rendu(W, W*haut if nom not in ('hamburger', 'double', 'croque', 'canette', 'orangeade', 'cornet', 'mont', 'oeuf') else W))
if 'bons' in Q:
    T = {'frites': '#e8b02a', 'hotdog': '#f07a1c', 'sandwich': '#ff8a2a', 'brochette': '#e84a1c', 'croque': '#3a9ad8', 'fricandelle': '#e02a7a', 'hamburger': '#f0c81c', 'strasbourg': '#ff7a1c', 'merguez': '#f0a01c', 'carbonnade': '#2a9a5a'}
    for nom in T:
        if len(Q) > 1 and nom not in Q[1:]: continue
        neuf(56); studio('#fff4e4', '#ffd0a0', '#c8e0ff', 1.15, ('#c8c0d0', .7)); camera((0, -10, .9), (0, 0, .15), 3.9); g = G(); R_ = '#d8261c'
        if nom == 'frites': cornet(g, 20, .62); tete(g, -.42, -.12, .92, .27, 1); bras(g, R_, (.74, -.05, -.15), (1.42, -.3, .10), 1, 1); bras(g, R_, (-.74, -.05, -.15), (-1.40, -.3, -.35), 0, -1); [tube(mat(R_, .4), [(s*.3, 0, -.9), (s*.34, 0, -1.25), (s*.36, -.05, -1.5)], .10, g) for s in (-1, 1)]; [sph(mat('#ffffff', .3, vernis=.6), (s*.40, -.18, -1.58), (.24, .38, .16), g) for s in (-1, 1)]
        if nom in ('hotdog', 'fricandelle', 'strasbourg', 'merguez'):
            c = {'hotdog': '#d8401c', 'fricandelle': '#a8602a', 'strasbourg': '#c86a3a', 'merguez': '#a82a14'}[nom]; m = mat(c, .25, vernis=.9, sss=.1); r = .46 if nom != 'merguez' else .40; q = G(g, r=(0, .10 if nom != 'strasbourg' else -.12, 0)); blob(m, [(0, 0, -.95, r, .06, 0, 0, r), (.06, 0, 0, r, 0, 0, .95, r)], .1, q, .05)
            if nom == 'hotdog': [blob(PAIN(), [(0, 0, -.8, .40, 0, 0, .75, .40)], .02, q, .05, l=(s*.52, .16, 0), r=(0, 0, s*.5)) for s in (-1, 1)]
            if nom in ('fricandelle', 'strasbourg'):   # le tablier et le nœud papillon du cuisinier
                T_ = mat('#ffffff' if nom == 'fricandelle' else '#2a78c8', .6); tour(T_, [(r+.015, -.95), (r+.05, -.90), (r+.05, -.20), (r+.02, -.17)], q); [cyl(mat('#d8261c', .4, vernis=.4), (s*.16, -r-.06, -.03), .15, .03, .28, q, (0, -s*pi/2, 0)) for s in (-1, 1)]; sph(mat('#d8261c', .4), (0, -r-.08, -.03), .07, q); boite(mat('#f2b51c', .5), (0, -r-.05, -.55), (.34, .05, .24), q, bis=.02)
            tete(q, -r*.92, .45, .92); [bras(g, c, (s*.42, -.1, -.10), (s*1.28, -.3, .15 if s > 0 else -.25), int(s > 0), s) for s in (-1, 1)]; toque(q, (0, 0, 1.28), .85) if nom != 'merguez' else [tube(mat('#3a9a2a', .4), [(0, 0, 1.3), (.1, 0, 1.55), (.3, 0, 1.65)], .06, q)]
            [tube(mat(c, .4), [(s*.18, 0, -1.25), (s*.24, 0, -1.5), (s*.26, -.05, -1.62)], .08, g) for s in (-1, 1)]; [sph(mat('#ffffff', .3), (s*.30, -.18, -1.68), (.20, .32, .13), g) for s in (-1, 1)]
        if nom == 'hamburger': burger(G(g, (0, .1, -1.0), e=1.12)); tete(g, -1.02, .34, .80, .27); toque(g, (0, .0, .86), .95); [bras(g, '#c9782c', (s*1.05, -.2, -.3), (s*1.55, -.5, .10), 0, s) for s in (-1, 1)]
        if nom == 'sandwich': baguette(G(g, (0, 0, -.75), (0, -.08, 0), .84), 'jambon'); tete(g, -.70, -.12, .72, .26); toque(g, (0, .0, .16), .95); [bras(g, '#c9782c', (s*1.2, -.35, -.3), (s*1.55, -.6, .30), int(s > 0), s) for s in (-1, 1)]
        if nom == 'brochette': q = G(g, r=(0, -pi/2+.35, 0), e=.88); brochette(q); tete(g, -.36, .42, .72, .24); [bras(g, '#7a4122', (s*.2, -.2, -.2), (s*1.2, -.4, .0), int(s > 0), s) for s in (-1, 1)]
        if nom == 'croque': q = G(g, (0, 0, -.25), (pi/2, 0, 0), .98); croque(q); tete(g, -.86, .05, .95, .28); toque(g, (0, -.3, .66), 1.05); [bras(g, '#c9782c', (s*.95, -.2, -.3), (s*1.5, -.45, .10), 0, s) for s in (-1, 1)]
        if nom == 'carbonnade': tour(mat('#e8901c', .25, vernis=1), [(0, -.95), (.80, -.95), (.98, -.80), (1.0, .10), (1.06, .16), (.96, .18), (.92, .05), (0, .05)], g, l=(0, 0, 0)); [sph(VIA(), (.75*math.sqrt((i+.5)/16)*cos(i*2.4), .75*math.sqrt((i+.5)/16)*sin(i*2.4), .16), .24, g) for i in range(16)]; [tore(mat('#e8901c', .25, vernis=1), (s*1.05, 0, -.25), .20, .07, g, (pi/2, 0, 0)) for s in (-1, 1)]; tete(g, -1.0, -.25, .92, .28); toque(g, (-.1, 0, .35), 1.05); bras(g, '#e8901c', (1.0, -.2, -.35), (1.5, -.5, .25), 1, 1)
        sauve('bon_'+nom, rendu(560, 560))
if 'fresque' in Q:
    # le mur : 9,4 m sur 3,25 m
    neuf(48); S = bpy.context.scene; S.render.threads = 4; cam = camera((0, -40, 2.4), (0, 0, 2.2), persp=.44); ciel([(0, '#ffb24a'), (.34, '#ff5a7a'), (.50, '#e88ac0'), (.66, '#3f9ae0'), (1, '#0c2f7a')], .8); soleil((1.0, .55, -.3), '#ffe2b0', 3.6, .1); lampe((-14, -16, 10), '#ffc8d8', 5200, 8); lampe((16, -10, 3), '#8ab8ff', 2600, 8)
    C = [mat('#ffffff', .9, sss=.0, e=.10), mat('#ffd2dc', .9, e=.12), mat('#b8c8f0', .9, e=.05), mat('#8a7ab8', .9)]
    for i in range(44):
        y = 6+rs.random()*16; x = (rs.random()*2-1)*(9.5+y*.22); z = 4.0+rs.random()**1.2*(3.2+y*.12); w = .5+rs.random()*1.0; q = G(l=(x, y, z), e=(w*1.5, w*.8, w*.62)); blob(C[(0, 0, 1, 1, 2, 3)[i % 6]], NU+[(1.15, 0, -.2, .40), (-1.2, 0, -.22, .36), (.1+rs.random()*.5, 0, .72, .30), (1.6, 0, -.3, .24)], .06, q, .07)
    gris = [noeuds(a, b, 1.1, .8, .1) for a, b in (('#5f7482', '#9fb4bc'), ('#4a5a78', '#7f94b0'), ('#6a7a86', '#b8c4c4'))]
    for x, h, w, y in ((2.35, 5.2, .95, 4.5), (4.75, 6.0, 1.45, 3)):   # les deux tours
        boite(gris[2], (x, y, h/2-1), (w, w, h+2), None, (0, 0, .5), .02); [boite(gris[0], (x+u*cos(.5)*w-w*.5*sin(-.5)*0, y+u*sin(.5)*w-w*.52, h/2-1), (.035, .06, h+2), None, (0, 0, .5), 0) for u in np.linspace(-.42, .42, 9)]
    for i in range(120): x = 1.4+rs.random()*8.6; y = 1.5+rs.random()*9; h = .5+rs.random()**2*2.2*(1 if x > 5.4 else .8); w = .25+rs.random()*.45; boite(gris[i % 3], (x, y, h/2-.3), (w, w, h+.6), None, (0, 0, .5*(i % 2)), .015); [boite(mat('#ffe08a', e=1.2), (x+(rs.random()-.5)*w*.7, y-w*.72 if i % 2 else y-w*.505, .2+rs.random()*(h-.3)), (.05, .02, .07), bis=0) for _ in range(3)]
    for i in range(26): sph(noeuds('#1f6a2a', '#5aa83a', 4, .8, .5), (4.6+rs.random()*5.4, .4+rs.random()*1.2, -.15+rs.random()*.35), (.35+rs.random()*.3, .3, .26))
    [sph(noeuds('#2a5a4a', '#4a8a6a', 1, .9, .3), (x, 14, .2), (4, 1, 1.4+i*.3)) for i, x in enumerate((6, 10.5, -11))]
    boite(noeuds('#1a78b8', '#2aa8d8', .8, .25, .05), (0, 8, -.62), (60, 24, .2), bis=0)   # l'eau
    B = mat('#0f5fb0', .35, vernis=.5); B2 = mat('#1c86d0', .35, vernis=.5); maille([(-6.2, -1.5, -1.0), (4.9, -1.5, -1.0), (5.3, 1.6, -1.0), (1.0, 1.9, -1.0), (-6.4, 1.8, -1.0), (-6.2, -1.5, .95), (.9, -1.5, 1.25), (4.9, -1.5, -.10), (5.3, 1.6, .62), (1.0, 1.9, 1.75), (-6.4, 1.8, 1.45)], [(0, 1, 7, 6, 5), (1, 2, 8, 7), (5, 6, 9, 10), (6, 7, 8, 9)], B2, lisse=False)   # le grand socle bleu en pan coupé
    g = G(l=(-1.3, .1, 1.32), r=(.10, .05, .3), e=1.62); burger(g)
    q = G(l=(-5.35, .2, .05), r=(.06, -.08, 0), e=1.95); boite_s(q, '#e01c24'); tour(mat('#30343c', .5), [(0, 2.09), (.30, 2.09)], G(q, (.1, -.05, .01)))
    a = rendu(2350, 812, True)[..., :3].astype(np.float32)
    # la main du peintre : des aplats au pinceau (filtre de Kuwahara), le trait sombre, un grain de mur
    from scipy.ndimage import uniform_filter, sobel, gaussian_filter
    r = 5; m = []; v = []; L = a.mean(-1)
    for dy in (-r//2, r//2+1):
        for dx in (-r//2, r//2+1):
            M_ = np.stack([np.roll(uniform_filter(a[..., k], r), (dy, dx), (0, 1)) for k in range(3)], -1); mm = np.roll(uniform_filter(L, r), (dy, dx), (0, 1)); v.append(np.roll(uniform_filter(L*L, r), (dy, dx), (0, 1))-mm*mm); m.append(M_)
    i = np.argmin(v, 0); K = np.take_along_axis(np.stack(m), i[None, ..., None], 0)[0]; l = gaussian_filter(L, 1.6); e = np.hypot(sobel(l, 0), sobel(l, 1)); K *= (1-.50*np.clip((e-26)/90, 0, 1))[..., None]; n = gaussian_filter(np.random.default_rng(1).normal(size=L.shape), (1.2, 7)); K = np.clip(K*(1+.05*n[..., None]/n.std())*1.04, 0, 255); sauve('fresque', K.astype(np.uint8))

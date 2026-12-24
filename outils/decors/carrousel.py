# Le manège de chevaux de bois du parvis, sculpté comme ceux de la Belle Époque : douze sujets, le tambour à miroirs, les frontons peints et dorés, la toile rayée, les ampoules
#   python carrousel.py <dossier> [échantillons] [leger|compte]     un sujet regarde vers -y, l'origine au milieu du corps
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *; import statues; from statues import modele
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/nd_carrousel.pkl'
for n, c in dict(or_='#d8a63c', or2='#b17d24', rouge='#b3221f', rougef='#7d1517', creme='#f3e8cd', turq='#6fb9b0', turqf='#2f7d78', bleu='#2c4f9c', vert='#2f7a4a', rose='#dd8f94', plancher='#8b5c35', plancher2='#6f4627', miroir='#c9d8de', ampoule='#fff3cf', blanc='#f5f0e4', alezan='#8b4a22', pommele='#c9c6bd', noirc='#23201e', isabelle='#d3aa69', bai='#5f3218', crin_o='#dcb048', crin_n='#2a1a12', crin_g='#76736d', crin_b='#f2e8d2', sabot='#2a211b', cuir='#4b2a17', oeil='#120d0a', violet='#6d3277', orange='#df7a25', nuit='#141210').items(): mat(n, c, **(dict(tex='taille', ech=1.6) if n.startswith('planch') else {}))
R = 4.4
def cheval(k):
    def f():
        lisr([(0, .46, .04), (0, .22, .005), (0, -.08, -.02), (0, -.36, .03)], [.185, .198, .205, .19], 'x', 20, 7); boule(0, .40, .055, .215, 'x', (.92, 1.05, .98), 18, 12); boule(0, -.36, .03, .20, 'x', (.92, .95, 1.1), 18, 12)
        lisr([(0, -.34, .08), (0, -.50, .27), (0, -.60, .47), (0, -.62, .62)], [.175, .142, .108, .085], 'x', 16, 7); lisr([(0, -.60, .64), (0, -.72, .57), (0, -.86, .43), (0, -.93, .355)], [.088, .083, .058, .052], 'x', 14, 7); boule(0, -.66, .555, .082, 'x', (.72, 1.2, 1.05), 14, 9); boule(0, -.935, .345, .052, 'x', (.95, .9, .9), 12, 8); boule(0, -.90, .325, .030, 'x', (.9, 1.2, .7), 9, 6)
        for s in (-1, 1): lisr([(s*.045, -.585, .69), (s*.060, -.585, .75), (s*.050, -.60, .81)], [.026, .024, .006], 'x', 8, 4); boule(s*.070, -.715, .605, .018, 'x', nu=8, nv=6); boule(s*.032, -.975, .355, .014, 'x', nu=7, nv=5); boule(s*.10, -.33, .06, .13, 'x', (.7, 1, 1.2)); boule(s*.115, .38, .03, .155, 'x', (.7, 1.05, 1.2))
        A = {0: (((-.40, -.08), (-.62, -.20), (-.58, -.40), (-.50, -.50)), ((-.38, -.10), (-.52, -.30), (-.72, -.44), (-.84, -.48)), ((.44, -.08), (.62, -.24), (.80, -.34), (.96, -.46)), ((.40, -.10), (.50, -.30), (.68, -.42), (.80, -.55))),
             1: (((-.40, -.06), (-.66, -.10), (-.70, -.30), (-.60, -.40)), ((-.40, -.08), (-.60, -.16), (-.58, -.36), (-.46, -.44)), ((.42, -.10), (.46, -.30), (.60, -.46), (.62, -.62)), ((.42, -.10), (.56, -.28), (.72, -.42), (.78, -.58)))}[k % 2]
        for (a, b, c, d), s in zip(A, (1, -1, 1, -1)): L = .088 if a[0] < 0 else .108; lisr([(s*.10, *a), (s*.115, *b), (s*.108, *c), (s*.105, *d)], [L, .058, .037, .034], 'x', 12, 7); boule(s*.115, *b, .050, 'x', nu=9, nv=6); boule(s*.108, *c, .042, 'x', nu=9, nv=6)
        G.piedsK = A
    return f
modele('chevalA', cheval(0), .0075, 4200, 700); modele('chevalB', cheval(1), .0075, 4200, 700)
def harnais(robe, crin, c1, c2, v):
    A = 'AB'[v % 2]; pose('cheval'+A, 0, 0, 0, 1, robe); cheval(v)(); G.st and None
def monture(nom, robe, crin, c1, c2, v):
    G.objet('_p'); cheval(v)(); P = G.piedsK; G.objs.pop('_p'); G.objet(nom); pose('cheval'+'AB'[v % 2], 0, 0, 0, 1, robe)
    for (a, b, c, d), s in zip(P, (1, -1, 1, -1)):   # les sabots
        d0 = np.array([0, d[0]-c[0], d[1]-c[1]]); d0 /= np.linalg.norm(d0); p = np.array([s*.105, *d]); tube([p-d0*.01, p+d0*.075], [.036, .054], 'sabot', 10); tube([p+d0*.066, p+d0*.082], [.057, .057], 'or_', 10)
    for s in (-1, 1): boule(s*.080, -.718, .607, .013, 'oeil', nu=8, nv=6); boule(s*.043, -.978, .355, .009, 'oeil', nu=6, nv=4)
    n = 13 if not LEGER else 6
    for i in range(n):   # la crinière, mèche par mèche, rejetée d'un côté et de l'autre ; le toupet ; la queue en panache
        t = i/(n-1); y, z = -.44-.12*t+.03*t*t, .33+.42*t; y0 = np.interp(z, [.25, .45, .62, .75], [-.36, -.49, -.525, -.555])
        for s in ((-1, 1) if not LEGER else (1 if i % 2 else -1,)): w = math.sin(i*2.1+s); lisr([(s*.012, y0, z), (s*(.075+.01*w), y0+.055, z-.02), (s*(.115+.02*w), y0+.075+.02*w, z-.13), (s*(.10+.03*w), y0+.13+.03*w, z-.21)], [.026, .030, .024, .005], crin, 7, 4)
    [lisr([(s*.015, -.59, .73), (s*.03, -.68, .72), (s*.025, -.755, .64)], [.022, .022, .005], crin, 6, 3) for s in (-1, 0, 1)]
    for i in range(9 if not LEGER else 4): a = i*.8; lisr([(0, .58, .12), (.03*math.cos(a), .72, .13+.02*math.sin(a)), (.07*math.cos(a), .84+.03*math.sin(a), -.06), (.075*math.cos(a+.5), .84+.05*math.sin(a), -.30), (.04*math.cos(a+1), .93+.04*math.sin(a), -.47)], [.030, .038, .036, .028, .005], crin, 7, 5)
    # la selle, sa couverture frangée, la sangle, les étriers
    for e, m, dy, h in ((.210, c1, .27, -.03), (.217, 'or_', .285, -.045), (.224, c2, .20, .06)):
        if m != 'or_': nappe([[(e*1.0*math.sin(a), y, .0+e*math.cos(a)*1.02) for a in np.linspace(-1.75 if m == c1 else -1.25, 1.75 if m == c1 else 1.25, 17)] for y in np.linspace(-dy*.8, dy, 7)], m, vers='dehors')
    for y in (-.22, .275): tube([(.214*math.sin(a), y, .216*math.cos(a)) for a in np.linspace(-1.75, 1.75, 21)], .010, 'or_', 6)
    for s in (-1, 1): tube([(s*.214*math.sin(1.75), -.22, .216*math.cos(1.75)), (s*.214*math.sin(1.75), .275, .216*math.cos(1.75))], .010, 'or_', 6); LEGER or [boule(s*.215*math.sin(1.72), y, .216*math.cos(1.78)-.03, .014, 'or_', (1, 1, 1.8), 6, 4) for y in np.arange(-.20, .27, .045)]; LEGER or [boule(s*.222*math.sin(1.42), y, .222*math.cos(1.42), .022, 'or_', (.5, 1, 1), 7, 5) for y in (-.13, .02, .17)]
    lisr([(0, -.17, .265), (0, -.10, .235), (0, .04, .225), (0, .16, .255), (0, .21, .31)], [.045, .085, .115, .105, .045], 'cuir', 12, 6); lisr([(0, -.17, .26), (0, -.185, .33)], [.03, .022], 'or_', 8); boule(0, -.187, .345, .028, 'or_', nu=9, nv=6); tube([(.10*math.cos(a), .20+.02*math.sin(a), .305+.02*math.sin(a)) for a in np.linspace(0, pi, 9)], .014, 'or_', 6)
    for s in (-1, 1): tube([(s*.115, -.02, .22), (s*.225, -.03, .02), (s*.232, -.03, -.13)], .010, 'cuir', 5); tube([(s*.232+.0, -.03+.045*math.sin(a), -.18+.05*math.cos(a)) for a in np.linspace(0, 2*pi, 13)], .008, 'or_', 5)
    # la bride, le poitrail et sa cocarde, les roses et le panache
    ring = lambda P, r, m='rouge': tube(P, r, m, 6)
    ring([(.093*math.sin(a), -.612+.06*math.cos(a)*.3, .655+.090*math.cos(a)) for a in np.linspace(0, 2*pi, 17)], .009, c1); ring([(.062*math.sin(a), -.852-.035*math.cos(a), .440+.055*math.cos(a)) for a in np.linspace(0, 2*pi, 15)], .008, c1)
    for s in (-1, 1): ring([(s*.090, -.625, .63), (s*.080, -.75, .53), (s*.060, -.86, .43)], .008, c1); boule(s*.066, -.862, .425, .017, 'or_', nu=8, nv=5); ring([(s*.062, -.862, .42), (s*.13, -.62, .30), (s*.13, -.35, .27), (s*.03, -.19, .33)], .008, 'cuir'); boule(s*.092, -.635, .665, .020, 'or_', nu=8, nv=5); ring([(s*.02, -.565, .07), (s*.13, -.50, .10), (s*.195, -.33, .12), (s*.20, -.18, .10)], .016, c1); LEGER or [boule(s*x, y, z, .015, 'or_', nu=6, nv=4) for x, y, z in ((.08, -.545, .085), (.15, -.455, .11), (.19, -.36, .125))]
    boule(0, -.575, .065, .045, 'or_', (1, .5, 1), 12, 7); boule(0, -.60, .065, .022, c1, nu=8, nv=5); ring([(.195*math.sin(a), .40+.02*math.cos(a), .06+.205*math.cos(a)) for a in np.linspace(-1.5, 1.5, 15)], .013, c1); ring([(0, .20, .29), (0, .32, .275), (0, .45, .25), (0, .57, .15)], .013, c1)
    for x, y, z, m in ((.150, -.47, .28, 'rose'), (.168, -.42, .22, 'creme'), (.155, -.50, .22, 'rouge'), (.0, .41, .285, 'or_')):
        boule(x, y, z, .026, m, nu=8, nv=5); LEGER or [boule(x+.004, y+.026*math.cos(a), z+.026*math.sin(a), .017, m, nu=6, nv=4) for a in np.arange(5)*2*pi/5]
    lisr([(0, -.60, .74), (0, -.60, .84), (0, -.55, .93), (0, -.49, .95)], [.012, .035, .032, .006], c2, 8, 5); boule(0, -.60, .755, .022, 'or_', nu=8, nv=5)
C = [('blanc', 'crin_o', 'bleu', 'rouge'), ('alezan', 'crin_b', 'rouge', 'turq'), ('pommele', 'crin_g', 'vert', 'orange'), ('noirc', 'crin_o', 'violet', 'rouge'), ('isabelle', 'crin_b', 'rouge', 'bleu'), ('bai', 'crin_n', 'turqf', 'orange')]
for i, c in enumerate(C): monture(f'cheval{i}', *c, i)
# ------------------------------------------------------------------ le cygne et le carrosse
def cygne():
    lisr([(0, .55, .10), (0, .25, .02), (0, -.15, .0), (0, -.45, .10)], [.10, .27, .30, .19], 'x', 20, 7); lisr([(0, -.48, .12), (0, -.72, .32), (0, -.66, .62), (0, -.50, .84), (0, -.58, 1.02), (0, -.72, 1.02)], [.16, .105, .078, .068, .068, .072], 'x', 14, 8); boule(0, -.72, 1.01, .078, 'x', (.85, 1.15, .95)); lisr([(0, .52, .14), (0, .72, .30), (0, .78, .38)], [.11, .07, .01], 'x', 10)
    for s in (-1, 1):
        for r in range(3):
            for j in range(6): t = j/5; lisr([(s*(.24+.02*r), -.28+.10*j, .20-.02*r), (s*(.36-.02*r), -.14+.12*j, .34+.05*t-.09*r), (s*(.30-.02*r), .08+.13*j, .36+.08*t-.12*r)], [.05, .06, .012], 'x', 7, 4)
modele('cygne', cygne, .010, 4600, 700); G.objet('cygne'); pose('cygne', 0, 0, 0, 1, 'blanc'); lisr([(0, -.78, 1.0), (0, -.87, .97), (0, -.93, .95)], [.035, .026, .010], 'orange', 8); boule(0, -.785, 1.03, .024, 'oeil', (1, 1.3, .8), 8, 5); [boule(s*.062, -.745, 1.035, .012, 'oeil', nu=7, nv=5) for s in (-1, 1)]; bx(-.17, .17, -.06, .34, .24, .32, 'rouge', .035); bx(-.18, .18, .30, .37, .28, .62, 'rouge', .03); tube([(-.18, .335, .62), (0, .335, .70), (.18, .335, .62)], .018, 'or_', 6); lisr([(0, -.735, .33), (.09, -.68, .38), (0, -.62, .44), (-.09, -.68, .38), (0, -.735, .33)], .014, 'or_', 6); boule(0, -.79, .30, .035, 'or_', nu=9, nv=6)
G.objet('carrosse')
for s in (-1, 1):
    P = lambda y, z: (s*.46, y, z); prof = [(-.72, .10), (-.62, -.12), (-.30, -.20), (.10, -.18), (.45, -.20), (.70, .0), (.80, .42), (.72, .62), (.55, .46), (.38, .22), (.05, .14), (-.35, .16), (-.55, .30)]
    G.add([P(*q) for q in prof], [np.arange(13)[None] if s < 0 else np.arange(13)[::-1][None]], 'rouge', L=9); G.add([(s*.41, *q) for q in prof], [np.arange(13)[None] if s > 0 else np.arange(13)[::-1][None]], 'creme', L=9); lisr([P(*q) for q in prof+[prof[0]]], .026, 'or_', 7, 3)
    for y, z, r, e in ((-.46, .02, .10, 1), (.52, .12, .15, -1), (.02, -.02, .08, 1)): lisr([(s*.475, y+e*r*k*math.cos(a), z+r*k*math.sin(a)) for a, k in zip(np.linspace(-1.2, 7, 10), np.linspace(1.4, .1, 10))], np.linspace(.026, .010, 10).tolist(), 'or_', 6, 2)
    [boule(s*.475, y, z, .03, 'rose', nu=8, nv=5) for y, z in ((-.2, -.04), (.24, .0), (.65, .34))]; tube([(s*.42, .55*math.cos(a)*.0+.38+.26*math.cos(a), -.42+.26*math.sin(a)) for a in np.linspace(0, 2*pi, 21)], .024, 'or_', 7); tube([(s*.42, -.42+.21*math.cos(a), -.47+.21*math.sin(a)) for a in np.linspace(0, 2*pi, 19)], .024, 'or_', 7); [(tube([(s*.42, .38, -.42), (s*.42, .38+.26*math.cos(a), -.42+.26*math.sin(a))], .013, 'creme', 5), tube([(s*.42, -.42, -.47), (s*.42, -.42+.21*math.cos(a), -.47+.21*math.sin(a))], .012, 'creme', 5)) for a in np.arange(8)*pi/4]
nappe([[(x, y, z) for x in (-.43, .43)] for y, z in ((-.62, .06), (-.55, -.13), (-.28, -.18), (.5, -.18))], 'plancher', vers=(0, 0, 1)); nappe([[(x, y, z) for x in np.linspace(-.42, .42, 7)] for y, z in ((.02, -.17), (.02, .10), (.42, .10), (.55, .20), (.74, .60))], 'bleu', vers=(0, -.4, 1)); nappe([[(x, y+.03, z) for x in (-.42, .42)] for y, z in ((.42, -.18), (.64, .0), (.78, .42), (.72, .62))], 'rouge', vers=(0, 1, 0)); [boule(x, y, z, .02, 'or_', nu=6, nv=4) for x in (-.21, 0, .21) for y, z in ((.60, .29), (.68, .46))]; tube([(-.42, -.42, -.47), (.42, -.42, -.47)], .02, 'or2', 6); tube([(-.42, .38, -.42), (.42, .38, -.42)], .02, 'or2', 6)
# ------------------------------------------------------------------ le socle fixe et ses marches ; la plate-forme tournante, le tambour, la couronne, la toile
G.objet('socle'); nappe([[(r*math.cos(a), r*math.sin(a), z) for a in np.linspace(0, 2*pi, 73)] for r, z in ((R+.62, 0), (R+.62, .16), (R+.58, .18), (R+.42, .18), (R+.42, .34), (R+.38, .355), (.0+R-.1, .355))], 'creme', vers=None); [bx(-.18, .18, -.012, .012, .03, .14, 'rouge', .006) for _ in ()]
for i in range(36):
    with G.at((R+.625)*math.cos(i*pi/18), (R+.625)*math.sin(i*pi/18), 0, rz=i*pi/18+pi/2): bx(-.33, .33, -.012, .02, .035, .135, 'rouge' if i % 2 else 'turqf', .006); boule(.41, 0, .085, .035, 'or_', (1, .5, 1), 8, 5)
def anneau(P, m, n=72, **k): nappe([[(r*math.cos(a), r*math.sin(a), z) for a in np.linspace(0, 2*pi, n+1)] for r, z in P], m, **k)
G.objet('tour'); nr = 5 if not LEGER else 2
for j in range(48): a, b = j*pi/24, (j+1)*pi/24; nappe([[(r*math.cos(t), r*math.sin(t), .375) for t in (a, b)] for r in np.linspace(.8, R+.36, nr)], 'plancher' if j % 2 else 'plancher2', vers=(0, 0, 1))
anneau([(R+.36, .33), (R+.40, .345), (R+.40, .385), (R+.36, .395), (R+.30, .38)], 'or_')
for j in range(12):   # le tambour : douze pans, miroirs biseautés, vases de fleurs, guirlandes
    a = (j+.5)*pi/6; w = .98*math.tan(pi/12)
    with G.at(.98*math.cos(a), .98*math.sin(a), 0, rz=a+pi/2):
        bx(-w, w, 0, .08, .37, 3.5, 'turq' if j % 2 else 'creme', .008); bx(-w, w, -.03, .03, .37, .58, 'rougef', .01); bx(-w-.01, w+.01, -.045, .03, .56, .62, 'or_', .012); bx(-w-.01, w+.01, -.05, .03, 3.02, 3.10, 'or_', .015); o = Og(0, 2.45, .175, .10)
        if j % 2: plein(o, -.012, 'miroir', .82); tore(o, .012, -.02, .017, 'or_', 9, .80, 6); bx(-.19, .19, -.035, .0, .77, .81, 'or_', .01); [boule(s*.20, -.02, z, .018, 'or_', nu=7, nv=5) for s in (-1, 1) for z in np.arange(.95, 2.5, .22)]; boule(0, -.02, 2.86, .045, 'rose', (1, .6, 1), 9, 6)
        else:
            lathe(0, -.05, .95, [(.05, 0), (.03, .04), (.08, .16), (.095, .26), (.06, .34), (.085, .38)], 'or_', 12); R_ = np.random.default_rng(j); [(lisr([(0, -.05, 1.30), (x*.5, -.06, 1.3+(z-1.3)*.6), (x, -.05, z)], .008, 'vert', 5, 3), boule(x, -.055, z, r, m, (1, .6, 1), 8, 6), boule(x, -.055-r*.5, z, r*.4, 'or_', nu=6, nv=4)) for x, z, r, m in zip(R_.uniform(-.15, .15, 14), np.linspace(1.42, 2.25, 14), R_.uniform(.03, .052, 14), ['rose', 'rouge', 'creme', 'orange', 'violet', 'bleu', 'rouge']*2)]; tore(Og(0, 2.45, .19, .10), 0, -.02, .013, 'or_', 9, .82, 6)
            pose('p_ange', 0, -.03, 2.40, .52, 'or_')
        lathe(w, -.0, .6, [(.045, 0), (.028, .05), (.028, 2.3), (.05, 2.36), (.05, 2.42)], 'or_', 8)
for i in range(12):   # les barres de laiton torsadées
    a = i*pi/6; r = R-.5 if i % 2 else R-1.5; X, Y = r*math.cos(a), r*math.sin(a); tube([(X, Y, .37), (X, Y, 3.55)], .021, 'or2', 8, L=9); H = np.linspace(.42, 3.5, 150 if not LEGER else 44); [tube([(X+.024*math.cos(z*17+p), Y+.024*math.sin(z*17+p), z) for z in H], .013, 'or_', 5) for p in (0, pi)]; lathe(X, Y, .37, [(.07, 0), (.07, .02), (.035, .06)], 'or_', 10)
N = 12; am = pi/N; RA = R+.55; ap = RA*math.cos(am); hw = RA*math.sin(am)
anneau([(R+.30, 3.36), (.95, 3.42)], 'creme', 48, vers=(0, 0, -1)); [tube([(.95*math.cos(a), .95*math.sin(a), 3.44), (RA*.98*math.cos(a), RA*.98*math.sin(a), 3.36)], .03, 'or2', 6) for a in np.arange(24)*pi/12]
for j in range(N):   # les frontons de la couronne : cartouche, miroir, angelot, volutes, guirlande, ampoules
    a = (j+.5)*2*pi/N
    with G.at(ap*math.cos(a), ap*math.sin(a), 0, rz=a+pi/2):
        bx(-hw, hw, 0, .06, 3.22, 4.02, 'turq', .01); bx(-hw, hw, -.05, .05, 3.16, 3.25, 'or_', .02); bx(-hw, hw, -.06, .05, 3.98, 4.07, 'or_', .02); X = np.linspace(-hw, hw, 41); up = lambda x: 4.07+.16+.30*np.exp(-(x/.42)**2)+.10*np.cos(x/hw*pi*3)
        nappe([[(x, -.0, 4.04+(up(x)-4.04)*k) for x in X] for k in (0, .5, 1)], 'creme', vers=(0, -1, 0)); nappe([[(x, .05, 4.04+(up(x)-4.04)*k) for x in X] for k in (0, .5, 1)], 'creme', vers=(0, 1, 0)); tube([(x, .02, up(x)) for x in X], .026, 'or_', 7)
        el = lambda rx, rz, y, r, m: tube([(rx*math.cos(t), y, 3.62+rz*math.sin(t)) for t in np.linspace(0, 2*pi, 33)], r, m, 7)
        G.add([(.40*math.cos(t), -.018, 3.62+.27*math.sin(t)) for t in np.arange(28)*2*pi/28], [np.arange(28)[None]], 'miroir' if j % 2 else 'bleu', L=9); el(.42, .285, -.02, .026, 'or_'); el(.35, .225, -.02, .008, 'or_')
        if j % 2 == 0: pose('p_ange', 0, -.06, 3.42, .40, 'creme')
        for s in (-1, 1):
            for x, z, r, e in ((.66, 3.74, .15, 1), (.70, 3.45, .11, -1), (1.0, 3.62, .12, 1)): lisr([(s*(x+e*r*k*math.cos(t)), -.035, z+r*k*math.sin(t)) for t, k in zip(np.linspace(-1, 6.6, 10), np.linspace(1.35, .12, 10))], np.linspace(.030, .010, 10).tolist(), 'or_', 6, 2)
            LEGER or [feuille((s*(.52+.13*i), -.03, 3.62+.03*math.sin(i*2)), (s*.7, -.25, .5*(-1)**i), .15, .07, 'or_') for i in range(4)]; boule(s*.52, -.05, 3.62, .04, 'rouge', nu=9, nv=6); lisr([(s*.40, .0, 4.30), (s*.62, -.03, 4.36), (s*.80, .0, 4.18), (s*1.05, -.02, 4.24)], [.03, .04, .03, .012], 'or_', 7)
        G.add([(.13*math.cos(t), -.03, 4.42+.17*math.sin(t)) for t in np.arange(20)*pi/10], [np.arange(20)[None]], 'miroir', L=9); tube([(.14*math.cos(t), -.03, 4.42+.18*math.sin(t)) for t in np.linspace(0, 2*pi, 21)], .02, 'or_', 6); boule(0, -.02, 4.68, .055, 'rouge', nu=9, nv=7); lathe(0, .0, 4.72, [(.03, 0), (.045, .04), (0, .16)], 'or_', 8)
        for i in range(9): boule(-hw+hw*2*(i+.5)/9, -.085, 3.205, .034, 'ampoule', (1, 1, 1.2), 8, 6)
        [boule(.47*math.cos(t), -.045, 3.62+.335*math.sin(t), .022, 'ampoule', nu=7, nv=5) for t in np.arange(12)*pi/6]
        for i in range(5):   # le lambrequin festonné et ses glands
            x0 = -hw+i*hw*2/5; w = hw/5; nappe([[(x0+w+w*q, .0-.015*math.sin(q*9), 3.18-(.13+.17*math.sqrt(max(0, 1-q*q)))*k) for q in np.linspace(-1, 1, 11)] for k in (0, .5, 1)], 'rouge' if (i+j) % 2 else 'creme', vers=(0, -1, 0)); tube([(x0+w+w*q, -.0, 3.18-(.13+.17*math.sqrt(max(0, 1-q*q)))) for q in np.linspace(-1, 1, 11)], .010, 'or_', 5); lathe(x0, .0, 2.92, [(0, 0), (.022, .02), (.016, .07), (.024, .09), (0, .13)], 'or_', 7)
    b = j*2*pi/N; X, Y = RA*math.cos(b), RA*math.sin(b); lathe(X, Y, 3.14, [(.0, -.10), (.05, -.03), (.09, 0), (.09, .08), (.06, .14), (.06, .80), (.10, .88), (.10, .98), (.05, 1.04), (.09, 1.16), (.05, 1.28), (0, 1.52)], 'or_', 10)
NT = 24; prof = lambda t: (RA*(1-t)*.985+.34*t, 4.08+1.95*t+.42*math.sin(t*pi*.9)*.35)
for j in range(NT):   # la toile, creusée entre les arêtiers
    A = np.linspace(j*2*pi/NT, (j+1)*2*pi/NT, 7); nappe([[(prof(t)[0]*math.cos(a), prof(t)[0]*math.sin(a), prof(t)[1]-.07*math.sin((a-A[0])/(A[-1]-A[0])*pi)*math.sin(t*pi)) for a in A] for t in np.linspace(0, 1, 9)], 'rouge' if j % 2 else 'creme', vers=(0, 0, 1)); tube([(prof(t)[0]*math.cos(A[0]), prof(t)[0]*math.sin(A[0]), prof(t)[1]+.012) for t in np.linspace(0, 1, 9)], .017, 'or_', 5)
lathe(0, 0, 6.0, [(.40, 0), (.46, .06), (.46, .16), (.34, .22), (.30, .5), (.36, .56), (.22, .74), (.08, .86), (.12, .96), (.04, 1.04), (.03, 1.5), (0, 1.52)], 'or_', 20); [boule(.42*math.cos(a), .42*math.sin(a), 6.27, .032, 'ampoule', nu=7, nv=5) for a in np.arange(12)*pi/6]; nappe([[(x, .03*math.sin(x*9), z+.05*math.sin(x*6)) for x in np.linspace(0, .75, 12)] for z in (7.1, 7.45)], 'bleu', double=True); nappe([[(x, .03*math.sin(x*9)-.004, z+.05*math.sin(x*6)) for x in np.linspace(.25, .5, 5)] for z in (7.1, 7.45)], 'blanc', double=True)
[tube([(r_*math.cos(a), r_*math.sin(a), 3.33) for a in np.linspace(0, 2*pi, 49)], .012, 'or2', 5) for r_ in (2.4, 3.6)]; [boule(r_*math.cos(a), r_*math.sin(a), 3.30, .03, 'ampoule', nu=7, nv=5) for r_ in (2.4, 3.6) for a in np.arange(24)*pi/12]
NOMS = [n for n in G.objs if G.objs[n] and not n.startswith('_') and n != 'x']; assert not LEGER or os.path.exists(TMP)
G.objs.pop('_p', None); finir(NOMS, OUT, 'carrousel', SPP, TMP, t0, {'cheval0': 2, 'cheval1': 2}, sol=False)

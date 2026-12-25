# Le secret de Notre-Dame : la gargouille grincheuse (tête, paupières, bras et ailes à part), la clé dorée, la boîte à musique et sa danseuse, le croissant ; deux finesses
#   python secret.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/fous.py").read().split("SH, W = ")[0]+"\n"+[l for l in open(ICI+"/fous.py") if l.startswith("disque")][0])
from glaise import Glaise, reduire
from math import sqrt
for n, c in (('pgarg', '#cfc7b4'), ('pmousse', '#bdb99c'), ('pnoir', '#b3ab9a'), ('acajou', '#6a2a18'), ('marquet', '#c88a4a'), ('velours', '#8a1424'), ('porcel', '#f2dccb'), ('tulle', '#f8d9e2'), ('satin', '#e58aa6'), ('croute', '#d08a3a'), ('croute2', '#b8722e'), ('mie', '#f0dcae'), ('or_cle', '#e8b440'), ('or_boite', '#d9a53c'), ('verre_miroir', '#c8d4dc')): mat(n, c, rough=.8)
objet = lambda n: G.objet(n)
def argile(b0, b1, pas, m, nf, f, quoi=None, L=9): g = Glaise(b0, b1, pas); f(g); V, F = g.peau(2); V, F = reduire(V, F, nf); K = None if quoi is None else quoi(V, F); G.add(V, F, m, L=L) if K is None else [G.add(V, F[K == k], m[k], L=L) for k in range(len(m)) if (K == k).any()]
A_ = lambda *v: np.array(v, float); P_ = lambda x, y, z: (x, -z, y); R_ = np.random.default_rng(7); TB = R_.random((32, 32, 32))   # P_ : les mesures du jeu (y en haut, z devant)
def bruit(P): i = np.floor(P).astype(int); f = P-i; f = f*f*(3-2*f); a = lambda x, y, z: TB[(i[:, 0]+x) % 32, (i[:, 1]+y) % 32, (i[:, 2]+z) % 32]; m = lambda u, v, t: u+(v-u)*t; return m(m(m(a(0, 0, 0), a(1, 0, 0), f[:, 0]), m(a(0, 1, 0), a(1, 1, 0), f[:, 0]), f[:, 1]), m(m(a(0, 0, 1), a(1, 0, 1), f[:, 0]), m(a(0, 1, 1), a(1, 1, 1), f[:, 0]), f[:, 1]), f[:, 2])
def lichen(V, F): c = V[F].mean(1); n = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-12; b = bruit(c*9+3)*.6+bruit(c*26)*.4+n[:, 2]*.16; return np.where(b > .70, 1, np.where(bruit(c*7+11)*.6+bruit(c*22+5)*.4-n[:, 2]*.10 > .66, 2, 0))
PI = ('pgarg', 'pmousse', 'pnoir'); PAS = .0105 if not LOIN else .017
# ================================================================== la gargouille grincheuse : bedonnante, debout sur ses pattes griffues, la couronne de cornes, le gros nez, le sourire en coin
def c_(g, a, b, r0, r1=None, k=.03, cr=False): g.cone(P_(*a), P_(*b), r0, r1, k, cr)
def e_(g, c, r, k=.03, cr=False): g.ell(P_(*c), (r[0], r[2], r[1]), k, cr)
def m_(g, P, r, k=.012, n=5, cr=False): g.meche([P_(*p) for p in P], r, k, n, cr)
def corps(g):
    e_(g, (0, .80, .07), (.400, .440, .370), .06); e_(g, (0, 1.10, -.01), (.385, .280, .285), .08); e_(g, (0, 1.30, .02), (.21, .16, .19), .08); [e_(g, (s*.34, 1.18, .01), (.135, .125, .130), .06) for s in S2]; [e_(g, (s*.17, 1.06, .21), (.165, .115, .10), .05) for s in S2]
    m_(g, [(-.30, .93, .26), (0, .885, .40), (.30, .93, .26)], [.014, .022, .014], .02, 8, True); m_(g, [(-.33, .60, .18), (0, .52, .33), (.33, .60, .18)], [.016, .026, .016], .02, 8, True); e_(g, (0, .735, .452), (.030, .024, .030), .012, True); m_(g, [(-.045, .757, .435), (0, .772, .445), (.045, .757, .435)], .010, .008, 5)
    for i in range(5): m_(g, [(-.18+.03*i, 1.0-.055*i, .30+.03*i), (0, .965-.055*i, .345+.03*i), (.18-.03*i, 1.0-.055*i, .30+.03*i)], [.003, .0065, .003], .006, 6, True) if i < 2 else None
    for s in S2:
        c_(g, (s*.15, .60, .03), (s*.21, .36, .15), .165, .120, .06); c_(g, (s*.21, .36, .15), (s*.20, .12, .06), .110, .070, .04); e_(g, (s*.215, .37, .235), (.075, .070, .055), .03); e_(g, (s*.205, .055, .15), (.105, .060, .165), .03)
        for k in (-1, 0, 1): m_(g, [(s*.205+k*.055, .085, .22), (s*.205+k*.072, .080, .30), (s*.205+k*.080, .040, .355)], [.040, .037, .028], .012, 6); m_(g, [(s*.205+k*.080, .052, .360), (s*.205+k*.084, .040, .405), (s*.205+k*.086, .004, .432)], [.024, .018, .003], .006, 5); m_(g, [(s*.205+k*.066-.03, .118, .275), (s*.205+k*.066, .121, .285), (s*.205+k*.066+.03, .118, .275)], .005, .004, 4, True)
        m_(g, [(s*.20, .10, .02), (s*.20, .07, -.05), (s*.20, .015, -.075)], [.034, .024, .004], .012, 5)
        for i in range(4): m_(g, [(s*(.31-.012*i), .52-.05*i, .02), (s*(.29-.012*i), .50-.05*i, .12), (s*(.20-.01*i), .49-.05*i, .185)], [.004, .009, .004], .007, 6)
    m_(g, [(0, .62, -.28), (.10, .42, -.42), (.30, .20, -.42), (.46, .10, -.28), (.50, .09, -.12)], [.085, .062, .046, .032, .022], .04, 8); [m_(g, [(.50, .09, -.12), (.50+.05*q, .10, -.04), (.50+.012*q, .10, .035)], [.022, .028, .004], .012, 5) for q in S2]   # la queue fourchue
    for i in range(7): u = i/6; e_(g, (0, 1.30-.62*u, -.25-.055*sin(u*pi)), (.030, .034, .040-.012*u), .014)
objet('g_corps'); argile((-.60, -.52, -.01), (.62, .56, 1.56), PAS, PI, F_(26000, 7000), corps, lichen)
def tete(g):   # l'origine au cou
    e_(g, (0, .02, 0), (.265, .250, .240), .04); [e_(g, (s*.135, -.075, .145), (.115, .095, .100), .05) for s in S2]; e_(g, (0, -.10, .10), (.155, .10, .13), .04)
    e_(g, (0, -.010, .270), (.080, .068, .095), .03); m_(g, [(0, .115, .205), (0, .070, .250), (0, .010, .325)], [.046, .050, .056], .03, 6); [e_(g, (s*.060, -.022, .285), (.038, .032, .046), .015) for s in S2]; [e_(g, (s*.036, -.052, .330), (.018, .014, .024), .008, True) for s in S2]; m_(g, [(-.05, .085, .262), (0, .094, .272), (.05, .085, .262)], .006, .006, 4, True)
    for s in S2:
        e_(g, (s*.100, .056, .235), (.066, .058, .050), .014, True); m_(g, [(s*.025, .100, .262), (s*.080, .150, .268), (s*.165, .148, .215), (s*.215, .100, .130)], [.034, .040, .032, .016], .016, 8); m_(g, [(s*.045, -.002, .245), (s*.105, -.020, .248), (s*.165, .012, .205)], [.010, .016, .010], .012, 6); [m_(g, [(s*.180, .070-.022*i, .200), (s*.215, .078-.034*i, .165), (s*.240, .080-.045*i, .120)], [.0055, .005, .002], .005, 5, True) for i in range(3)]
        for i in range(5): m_(g, [(s*(.045+.034*i), .160+.004*i, .268-.013*i), (s*(.060+.036*i), .192, .262-.018*i), (s*(.082+.038*i), .206-.004*i, .240-.022*i)], [.013, .010, .002], .006, 4)
        m_(g, [(s*.070, -.030, .270), (s*.128, -.075, .245), (s*.165, -.135, .190)], [.006, .010, .005], .008, 6, True)
        m_(g, [(s*.225, .055, .01), (s*.330, .095, -.03), (s*.460, .180, -.10)], [.070, .055, .006], .02, 7); m_(g, [(s*.250, .060, .055), (s*.330, .092, .025), (s*.420, .150, -.045)], [.028, .030, .004], .010, 7, True); [m_(g, [(s*(.30+.04*i), .135+.028*i, -.02-.022*i), (s*(.315+.042*i), .165+.03*i, -.04-.022*i)], [.010, .003], .006, 3) for i in range(3)]
    m_(g, [(-.150, -.120, .205), (-.060, -.150, .252), (.050, -.142, .256), (.155, -.085, .205), (.185, -.050, .170)], [.006, .013, .013, .012, .006], .008, 9, True); m_(g, [(-.140, -.098, .220), (-.05, -.122, .272), (.05, -.114, .272), (.145, -.062, .222)], [.012, .020, .020, .014], .014, 8)
    for x, d in ((-.080, .034), (.092, .044)): m_(g, [(x, -.165, .238), (x*1.05, -.140, .262), (x*1.08, -.140+d, .266)], [.015, .012, .002], .004, 4)
    for x, z, l, r, dx in ((0, .02, .36, .062, 0), (.105, .03, .27, .050, .10), (-.105, .03, .27, .050, -.10), (.195, -.03, .21, .042, .13), (-.195, -.03, .21, .042, -.13), (.09, -.12, .22, .044, .07), (-.09, -.12, .22, .044, -.07)):
        y0 = .235-.55*abs(x)**1.3; Q = [(x, y0-.03, z), (x+dx*.35, y0+l*.45, z+.012), (x+dx, y0+l, z-.045)]; m_(g, Q, [r, r*.66, .005], .018, 8)
        for i in range(1, 6): u = i/6.5; c = (1-u)**2*A_(*Q[0])+2*u*(1-u)*(2*A_(*Q[1])-.5*A_(*Q[0])-.5*A_(*Q[2]))+u*u*A_(*Q[2]); rr = r*(1-u)*.96+.006; m_(g, [(c[0]+rr*cos(a), c[1], c[2]+rr*sin(a)) for a in np.linspace(0, 2*pi, 7)], .0042, .004, 3, True)
    for i in range(9): x = (i-4)*.026; m_(g, [(x, -.178+.004*abs(i-4), .20-.004*abs(i-4)), (x*1.1, -.225, .225), (x*1.25+.01*sin(i*2.1), -.285+.012*abs(i-4), .195)], [.020, .016, .003], .010, 4)
    for x, y, z in ((.150, -.045, .232), (-.175, .000, .205), (.045, .040, .318), (-.120, -.165, .175)): e_(g, (x, y, z), (.012, .012, .012), .006)
objet('g_tete'); argile((-.50, -.36, -.34), (.50, .30, .66), PAS*.72, PI, F_(24000, 6500), tete, lichen)
objet('g_socle')   # son piédestal, posé sur la terrasse, contre la balustrade : la tablette, la gorge, le dé à panneau et ses feuilles, la plinthe
bx(-.56, .56, -.52, .50, -.10, 0, 'pgarg', .022); bx(-.52, .52, -.48, .46, -.16, -.10, 'pgarg', .02); bx(-.43, .43, -.39, .38, -1.16, -.16, 'pgarg', .014); bx(-.50, .50, -.46, .45, -1.24, -1.14, 'pgarg', .025); bx(-.55, .55, -.51, .49, -1.34, -1.22, 'pgarg', .015)
for z in (-.42, -1.04): bx(-.33, .33, -.405, -.38, z-.012, z+.012, 'pgarg', .006)
for x in (-.33, .33): bx(x-.012, x+.012, -.405, -.38, -1.05, -.41, 'pgarg', .006)
def feuilles(g):
    e_(g, (0, -.73, .395), (.085, .085, .035), .01)
    for i in range(8): a = i*pi/4; m_(g, [(.07*cos(a), -.73+.07*sin(a), .40), (.17*cos(a), -.73+.17*sin(a), .425), (.255*cos(a), -.73+.255*sin(a), .395)], [.030, .048, .012], .012, 6)
    for x in (-.32, -.16, 0, .16, .32): m_(g, [(x, -.36, .385), (x, -.24, .43), (x*1.04, -.165, .475)], [.055, .062, .030], .012, 6)
argile((-.46, -.56, -1.05), (.46, -.34, -.12), .008 if not LOIN else .014, PI, F_(7000, 2000), feuilles, lichen)
objet('g_paup'); nappe([[(.058*sin(b)*cos(a), -.050*sin(b)*sin(a), .058*cos(b)) for a in np.linspace(-.12, pi+.12, F_(15, 9))] for b in np.linspace(0, pi/2+.06, F_(11, 7))], 'pgarg', double=True, vers=None)   # la paupière : une calotte autour de l'œil
for q, n_ in ((1, 'g'), (-1, 'd')):
    objet('g_epaule_'+n_)
    def epaule(g):
        e_(g, (0, 0, 0), (.128, .124, .126), .02); c_(g, (0, -.05, 0), (0, -.33, 0), .092, .076, .04); e_(g, (0, -.165, .035), (.070, .095, .062), .03); e_(g, (0, -.33, -.02), (.076, .068, .078), .02)
        for r in range(3):
            for i in range(5): a = -1.0+i*.5+(r % 2)*.25; m_(g, [(q*.11*cos(a), .06-.055*r, .11*sin(a)), (q*.150*cos(a), .03-.055*r, .150*sin(a)), (q*.135*cos(a), -.035-.055*r, .135*sin(a))], [.026, .024, .008], .008, 4)
    argile((-.20, -.20, -.44), (.20, .20, .17), PAS*.85, PI, F_(5000, 1500), epaule, lichen)
    objet('g_main_'+n_)
    def avbras(g):
        c_(g, (0, 0, 0), (0, -.25, 0), .078, .058, .03); e_(g, (0, -.09, .01), (.084, .10, .080), .03); e_(g, (0, -.315, .005), (.078, .070, .050), .02); m_(g, [(q*.02, -.02, -.07), (q*.02, -.05, -.115), (q*.02, -.115, -.135)], [.030, .020, .003], .012, 5)
        for k in range(4): x = (k-1.5)*.040; m_(g, [(x, -.355, .015), (x*1.08, -.405, .050), (x*1.05, -.425, .095)], [.0265, .0240, .0200], .008, 6); m_(g, [(x*1.05, -.427, .098), (x*1.04, -.428, .130), (x*1.03, -.412, .155)], [.017, .012, .002], .004, 5); m_(g, [(x-.02, -.395, .064), (x*1.05, -.402, .068), (x+.02, -.395, .064)], .004, .003, 3, True)
        m_(g, [(-q*.055, -.295, .02), (-q*.098, -.335, .055), (-q*.088, -.375, .085)], [.028, .024, .019], .010, 6); m_(g, [(-q*.088, -.377, .087), (-q*.076, -.392, .112)], [.016, .002], .004, 4); [m_(g, [(-.07, -.22-.018*i, .02), (0, -.225-.018*i, .062), (.07, -.22-.018*i, .02)], [.003, .005, .003], .005, 5, True) for i in range(3)]
    argile((-.18, -.22, -.48), (.18, .20, .12), PAS*.75, PI, F_(7000, 2000), avbras, lichen)
    objet('g_aile_'+n_)   # l'aile : l'os, trois étages de plumes de pierre, chacune avec sa nervure
    def aile(g):
        B = [(0, 0, 0), (q*.22, .30, -.05), (q*.50, .42, -.07), (q*.66, .24, -.06)]; m_(g, B, [.070, .058, .046, .030], .02, 9); m_(g, [(q*.50, .44, -.06), (q*.53, .52, -.04), (q*.50, .575, .01)], [.026, .018, .003], .010, 5)
        for et, (n, l0, w, z0) in enumerate(((9, .74, .056, -.030), (8, .46, .054, .004), (8, .25, .050, .030))):
            for i in range(n):
                u = (i+.5)/n; k = min(2, int(u*3)); f = u*3-k; b = A_(*B[k])*(1-f)+A_(*B[k+1])*f; an = .06+.50*u**1.3; l = l0*(1-.42*u) if et == 0 else l0*(1-.30*u); d = A_(q*sin(an), -cos(an), 0); t_ = A_(d[1], -d[0], 0)
                for sg in S2:
                    if sg < 0 and et == 1: continue
                    p = b+A_(0, 0, z0*sg if sg > 0 else -.055-z0*.5); a0, a1, a2 = p, p+d*l*.55+A_(0, 0, .014*sg), p+d*l+A_(0, 0, .004*sg); g.cone(P_(*a0), P_(*a1), w*.62, w, .010, False, (1, .34)); g.cone(P_(*a1), P_(*a2), w, w*.52, .010, False, (1, .34)); off = A_(0, 0, w*.34*sg); m_(g, [a0+off, a1+off, a2+off*.6], [.004, .0055, .002], .004, 4, True)
                    [m_(g, [p+d*l*v_+off*.9, p+d*l*(v_+.10)+t_*w*.8*h_+off*.55], [.0032, .0018], .003, 2, True) for v_ in ((.45, .60, .75) if not LOIN else ()) for h_ in S2]
    argile((min(0, q*.92)-.09, -.16, -.86), (max(0, q*.92)+.09, .20, .62), PAS*.80, PI, F_(17000, 4500), aile, lichen)
# ================================================================== la clé dorée, la boîte à musique, sa danseuse, le croissant
objet('cle')   # l'anneau en trèfle, un cœur ajouré ; la tige à bagues ; le panneton découpé — pend vers le bas
for a in (pi/2, pi/2+2.2, pi/2-2.2): tube([(.030*cos(a)+.0245*cos(t), 0, .028*sin(a)+.0245*sin(t)) for t in np.linspace(0, 2*pi, F_(25, 13))], .0062, 'or_cle', F_(9, 6))
boule(0, 0, 0, .012, 'or_cle', (1, .8, 1), 12, 8); lathe(0, 0, -.215, [(0, 0), (.0055, .002), (.0080, .010), (.0080, .150), (.0125, .154), (.0125, .162), (.0085, .166), (.0150, .172), (.0150, .180), (.0090, .186), (.0090, .200)], 'or_cle', F_(14, 8)); boule(0, 0, -.217, .0092, 'or_cle', nu=10, nv=7)
for x0, x1, z0, z1 in ((.004, .050, -.196, -.184), (.004, .018, -.184, -.160), (.030, .050, -.184, -.172), (.004, .046, -.160, -.148), (.030, .046, -.172, -.166)): bx(x0, x1, -.0045, .0045, z0, z1, 'or_cle', .0018)
bL, bP, bH = .175, .125, .175
objet('boite')   # la caisse d'acajou, les filets d'or, les pieds de lion, la serrure ; dedans le velours et le mécanisme
bx(-bL, bL, -bP, bP, .022, bH, 'acajou', .008); [boule(x*.150, y*.100, .016, .020, 'or_boite', (1, 1, .85), 10, 7) for x in S2 for y in S2]
for z in (.040, bH-.016): lisr([(-bL-.001, -bP-.001, z), (bL+.001, -bP-.001, z), (bL+.001, bP+.001, z), (-bL-.001, bP+.001, z), (-bL-.001, -bP-.001, z)], .0045, 'or_boite', 6, 1)
for x in (-.095, .095): O_ = [(x+.052*cos(t)*(1+.12*cos(4*t)), -bP-.002, .098+.034*sin(t)*(1+.12*cos(4*t))) for t in np.linspace(0, 2*pi, 33)]; lisr(O_, .0026, 'or_boite', 5, 1); [lisr([(x, -bP-.002, .098), (x+.016*cos(a), -bP-.005, .098+.014*sin(a)), (x+.034*cos(a+.5), -bP-.002, .098+.024*sin(a+.5))], [.004, .0032, .001], 'or_boite', 5, 4) for a in np.linspace(0, 2*pi, 7)[:-1]]
lathe(0, -bP-.001, .098, [(0, 0), (.026, 0), (.026, .004), (.020, .006), (0, .006)], 'or_boite', 20) if False else None
with G.at(0, -bP-.0005, .098, rx=pi/2): lathe(0, 0, 0, [(.026, 0), (.027, .003), (.020, .006), (0, .006)], 'or_boite', 20); bx(-.0035, .0035, -.013, .004, .0055, .0072, 'pnoir', .001); boule(0, .005, .006, .006, 'pnoir', (1, 1, .3), 9, 5)
nappe([[(x*(bL-.014), y*(bP-.014), bH+.0015-.012*(1-max(abs(x), abs(y))**6)) for x in np.linspace(-1, 1, 11)] for y in np.linspace(-1, 1, 9)], 'velours', vers=(0, 0, 1)); lathe(0, 0, bH-.012, [(.046, 0), (.046, .010), (.040, .014), (0, .015)], 'or_boite', 24)
for i in range(18): a = i*2*pi/18; boule(.043*cos(a), .043*sin(a), bH-.001, .0030, 'or_boite', nu=6, nv=4)
objet('couvercle')   # la charnière à l'origine, il s'ouvre vers l'arrière ; le dessus marqueté, le miroir dessous
with G.at(0, -bP, 0):
    bx(-bL, bL, -bP, bP, 0, .034, 'acajou', .008); lisr([(-bL-.001, -bP-.001, .010), (bL+.001, -bP-.001, .010), (bL+.001, bP+.001, .010), (-bL-.001, bP+.001, .010), (-bL-.001, -bP-.001, .010)], .0042, 'or_boite', 6, 1); lisr([(x*(bL-.022), y*(bP-.022), .0345) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .0022, 'or_boite', 5, 1)
    [nappe([[(r_*cos(a+d*(.30*(1-r_/.075)))*1.25, r_*sin(a+d*(.30*(1-r_/.075))), .0352) for r_ in np.linspace(.012, .075, 6)] for d in (-.6, 0, .6)], 'marquet' if i % 2 else 'or_boite', vers=(0, 0, 1)) for i, a in enumerate(np.linspace(0, 2*pi, 13)[:-1])]; boule(0, 0, .035, .013, 'or_boite', (1.2, 1, .45), 12, 7); bx(-bL+.020, bL-.020, -bP+.020, bP-.020, -.003, .001, 'verre_miroir', .001)
objet('danseuse')   # l'arabesque sur la pointe, les bras en couronne, le tutu à trois volants
argile((-.05, -.06, 0), (.05, .06, .155), .00125 if not LOIN else .0019, 'porcel', F_(5000, 1500), lambda g: (g.meche([(0, 0, .002), (0, 0, .012), (.001, .001, .036), (0, 0, .066)], [.0014, .0030, .0040, .0060], .003, 6), g.meche([(0, 0, .066), (.004, .020, .060), (.005, .044, .068), (.005, .058, .078)], [.0058, .0045, .0032, .0012], .003, 6), g.ell((0, 0, .070), (.0095, .0080, .0090), .004), g.meche([(0, 0, .072), (0, -.001, .084), (0, -.001, .096)], [.0070, .0058, .0082], .004, 6), g.cone((0, -.001, .098), (0, -.0015, .110), .0036, .0030, .003), g.ell((0, -.002, .1175), (.0068, .0074, .0086), .002), g.ell((0, .0055, .1245), (.0042, .0042, .0042), .002), [g.meche([(q*.0090, -.001, .099), (q*.0185, -.006, .111), (q*.0150, -.009, .127), (q*.0040, -.010, .137)], [.0027, .0021, .0017, .0011], .002, 6) for q in S2]))
for k, (r, z) in enumerate(((.040, .0745), (.036, .0775), (.031, .0800))): nappe([[(((.007+(r-.007)*t)*cos(a)), ((.007+(r-.007)*t)*sin(a)), z+.0035*t*sin(a*F_(17, 9)+k)*t+.004*t*(1-t)*2-.003*t) for t in np.linspace(0, 1, 4)] for a in np.linspace(0, 2*pi, F_(103, 46))], 'tulle', double=True)
nappe([[(.0088*cos(a)*(1-.2*t), -.001+.0078*sin(a)*(1-.2*t), .073+.022*t) for t in np.linspace(0, 1, 4)] for a in np.linspace(0, 2*pi, 17)], 'satin', double=True)
objet('croissant')
def cro(g):   # les tours de pâte feuilletée, chacun déborde sur le suivant ; les pointes rentrent
    for i in range(-5, 6):
        a = i*.262; r = .0335*(1-abs(i)/6.1)**.75+.0035; R1 = .078-.0012*i*i; c = A_(R1*sin(a), R1*cos(a)-.062, r*.80); d = A_(cos(a), -sin(a), 0)*(-1 if i > 0 else 1); w = .0125 if i else .0150
        g.cone(c-d*w, c+d*w, r*.74, r, .0022) if i else g.ell(c, (.0175, r, r*.96), .0022)
argile((-.13, -.12, -.002), (.13, .07, .09), .0015 if not LOIN else .0026, ('croute', 'croute2'), F_(5000, 1400), cro, lambda V, F: (bruit(V[F].mean(1)*A_(160, 160, 160))*.5+V[F].mean(1)[:, 2]*16 < .72).astype(int))
for i in range(26): a, r = R_.uniform(0, 2*pi), .06+.10*R_.random()**.7; boule(r*cos(a), -.03+r*sin(a)*.8, .003, R_.uniform(.0025, .0065), 'croute' if i % 3 else 'mie', (1, R_.uniform(.6, 1), .7), 6, 4)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/secret.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.015).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/secret{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

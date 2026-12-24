# Les petits objets des cours de derrière : la ferronnerie des rampes, les murets, les marches, les bacs et leurs buissons ardents, le banc, la corbeille, le local poubelle, les cadres de liège
#   python objets.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long, y vers l'intérieur, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cours.py').read().split('\ndef cours(')[0])
for n, c in dict(vertp='#2f6b42', vertq='#23523a', fe1='#3f7a34', fe2='#2f6328', fe3='#5b9443', fe4='#224c20', baie='#d4202a', baie2='#e2502a', bran='#5a4028', terr='#3f2d20', sac='#dfe8ea', pap='#f1ead8').items(): mat(n, c)
def fers():
    G.objet(N('p_rail')); P = [(-.034, -.012), (.034, -.012), (.036, .004), (.026, .020), (0, .027), (-.026, .020), (-.036, .004)] if not LOIN else [(-.032, -.012), (.032, -.012), (.026, .020), (-.026, .020)]; n = len(P); G.add([(x, y, z) for x in (-.5, .5) for y, z in P], [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)])], 'fonte', L=9, ang=40)   # la main courante, bombée
    LOIN or lz(-.5, .5, -.016, .016, -.030, -.011, 'fonte', .003)
    G.objet(N('p_lisse')); lz(-.5, .5, -.022, .022, -.010, .010, 'fonte', .004)
    G.objet(N('p_bar')); s = F3(8, 6, 4); tube([(0, 0, 0), (0, 0, 1)], .0095, 'fonte', s, L=9); LOIN or [lathe(0, 0, z, [(.0095, -.030), (.019, -.016), (.012, -.008), (.021, 0), (.012, .008), (.019, .016), (.0095, .030)], 'fonte', 8, L=9) for z in (.30, .74)]
    G.objet(N('p_pot')); lathe(0, 0, 0, [(.045, 0), (.045, .02), (.030, .035), (.026, .06), (.022, .10), (.020, .80), (.030, .84), (.032, .87), (.020, .90), (.022, .985)] if not LOIN else [(.032, 0), (.024, .06), (.022, 1)], 'fonte', F3(10, 6, 4), L=9); boule(0, 0, 1.045, .036, 'fonte', nu=F3(10, 7, 4), nv=F3(7, 5, 3)); LOIN or lathe(0, 0, .40, [(.020, -.04), (.032, -.02), (.026, 0), (.032, .02), (.020, .04)], 'fonte', 10, L=9)
    G.objet(N('p_orn'))   # l'ornement, un barreau sur deux : l'anneau et les deux crosses
    if LOIN: lz(-.03, .03, -.004, .004, .47, .57, 'fonte', .001)
    else: tube([(.040*math.cos(t), 0, .52+.040*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .006, 'fonte', 5, L=9); [volute(s*.043, 0, z, .036, s, 'fonte', .010, 'xz') for s in S2 for z in (.625, .415)]; [lz(*sorted((s*.006, s*.012)), -.008, .008, z-.012, z+.012, 'fonte', .002) for s in S2 for z in (.625, .415)]
def murets():   # le muret d'un mètre vingt : trois pierres de parement, le pied, le couvre-mur en chaperon
    G.objet(N('p_mur')); C = (-.6, -.18, .20, .6)
    for f in S2:
        with G.at(0, 0, 0, rz=0 if f > 0 else pi): [lz(u+.003, v-.003, -.205, 0, z0+.003, z1-.003, PB(), .012, L=.7) for z0, z1, D_ in ((0, .5, 0), (.5, 1, .21)) for u, v in zip([max(-.6, q-D_) for q in C], [min(.6, q-D_) if q < .6 else .6 for q in C[1:]]) if v-u > .02]
    G.objet(N('p_cou')); Q = [(-.25, 0), (-.26, .025), (-.25, .055), (-.10, .085), (.10, .085), (.25, .055), (.26, .025), (.25, 0)]; n = len(Q); G.add([(x, y, z) for x in (-.6, .597) for y, z in Q], [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]), np.arange(n)[::-1][None], np.arange(n, 2*n)[None]], 'pb', L=.8, ang=25)
def marches():   # la dalle d'une marche : le nez arrondi, les deux filets antidérapants (p_das : symétrique ; p_dal : le bord d'un palier)
    for nm, d in (('p_das', .15), ('p_dal', .32)):
        G.objet(N(nm)); S = nm == 'p_das'; a, b = (-d, d) if S else (0, d); R = [(-.022, -.034), (-.030, -.020), (-.027, -.006), (-.016, .002)] if not LOIN else [(-.028, -.030), (-.018, .002)]; Q = [(a+y, z) for y, z in R]+([(b-y, z) for y, z in R[::-1]] if S else [(b, .002), (b, -.034)]); n = len(Q); G.add([(x, y, z) for x in (-.497, .497) for y, z in Q], [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)]), np.arange(n)[::-1][None], np.arange(n, 2*n)[None]], 'pb2', L=.7, ang=40)
        LOIN or [lz(-.46, .46, *sorted((q*(d-e) if S else e, q*(d-e-.012) if S else e+.012)), .002, .0045, 'pb3', .001) for q in ((-1, 1) if S else (1,)) for e in (.03, .055)]
LM_, DB_, PB_, BS_, BR_, TW_ = 3.0, 14.8, [float(q) for q in [0]][0], 1.5, .9, 1.4
def bac(s, PBf, BS, BR, TW, HM=.70, EP=.14):
    G.objet(N('p_bac1' if s > 0 else 'p_bac2')); xa, xb = LM_, DB_; cx = xa+BS; n = F3(12, 9, 5)
    def cont(e): return [(xa+e, 0)]+[(xa+e, PBf+TW-e)]+[(cx+math.sin(t)*(BR-e), PBf+math.cos(t)*(TW-e)) for t in np.linspace(0, pi/2, n)]+[(xb-e, PBf-e), (xb-e, 0)]
    def paroi(e, pr, m):
        C = cont(e); k = len(C)
        for (o0, z0), (o1, z1) in zip(pr, pr[1:]):
            A, B = cont(e-o0), cont(e-o1); G.add([(s*x, -y, z0) for x, y in A]+[(s*x, -y, z1) for x, y in B], [np.array([[i, i+1, k+i+1, k+i] if s < 0 else [i+1, i, k+i, k+i+1] for i in range(k-1)])], m, L=.8, ang=40)
    paroi(0, [(.05, 0), (.05, .10), (.02, .13), (0, .14)], 'pb2'); paroi(0, [(0, .14), (0, HM-.06)], 'pb'); paroi(0, [(0, HM-.06), (.03, HM-.04), (.045, HM), (.04, HM+.05), (.01, HM+.07)], 'pb3'); paroi(0, [(.01, HM+.07), (-EP, HM+.07), (-EP, HM-.16)], 'pb')
    for A in ([(xa+EP, 0)]+cont(EP)[1:-2]+[(cx+BR-EP, 0)], [(cx+BR-EP-.01, 0), (cx+BR-EP-.01, PBf-EP), (xb-EP, PBf-EP), (xb-EP, 0)]): k = len(A); G.add([(s*x, -y, HM-.12) for x, y in A], [np.arange(k)[None] if s < 0 else np.arange(k)[::-1][None]], 'terr', L=9)
    if not LOIN:
        for x in np.arange(cx+BR+.55, xb-.5, 1.18): cadre_(s*x-.48, s*x+.48, .22, HM-.12, -PBf-.0, .025)   # les tables, sur la face
def haies():   # les buissons ardents : les rameaux, les petites feuilles vernies, les grappes de baies
    for q in range(3):
        G.objet(N(f'buis_{q}')); g = np.random.default_rng(60+q); w, d, h = .46, .30, .50; F = ('fe1', 'fe2', 'fe3', 'fe4')
        boule(0, 0, h*.42, .30, 'fe4', (w/.30*.74, d/.30*.74, h/.30*.50), F3(12, 8, 6), F3(8, 6, 4))
        n = F3(560, 260, 50); l0 = F3(.10, .13, .27)
        for i in range(n):
            u = g.uniform(0, 2*pi); v = math.asin(g.uniform(-.25, 1)); k = g.uniform(.84, 1.10)*(1+.10*math.sin(3*u+q)*math.cos(2*v)); c = np.array((math.cos(u)*math.cos(v), math.sin(u)*math.cos(v), math.sin(v))); p = c*np.array((w, d, h*.62))*k+np.array((0, 0, h*.42)); dd = c*.55+g.normal(0, .55, 3)+np.array((0, 0, .25)); dd /= np.linalg.norm(dd); s = np.cross(dd, c); s /= np.linalg.norm(s)+1e-6; l = l0*g.uniform(.7, 1.25); up = c*l*.10
            G.add([p, p+dd*l*.5+s*l*.24+up, p+dd*l, p+dd*l*.5-s*l*.24+up], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], F[int(g.integers(4)) if v < .5 else int(g.integers(3))], L=9)
        for i in range(F3(13, 9, 5)):
            u = g.uniform(0, 2*pi); v = math.asin(g.uniform(-.05, .95)); c = np.array((math.cos(u)*math.cos(v), math.sin(u)*math.cos(v), math.sin(v))); p = c*np.array((w, d, h*.62))*1.06+np.array((0, 0, h*.42)); m = 'baie' if i % 4 else 'baie2'
            if LOIN: boule(*p, .045, m, nu=4, nv=3); continue
            for j in range(F3(9, 5, 2)): boule(*(p+g.normal(0, .028, 3)), g.uniform(.012, .017), m, nu=6, nv=4)
def banc_():   # le banc de lattes vertes, ses trois pieds de fonte à volutes, le blason de la Ville
    G.objet(N('m_ban'))
    for i in range(4): lz(-.95, .95, -.30+i*.115, -.30+i*.115+.095, .425+.008*abs(i-1.6), .462+.008*abs(i-1.6), 'vertp', .012)
    for i in range(3): z = .56+i*.125; y = .20+i*.028; G.add([(x, y+a, z+b) for x in (-.95, .95) for a, b in ((-.018, 0), (.016, -.006), (.036, .094), (.002, .10))], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]), np.array([[3, 2, 1, 0]]), np.array([[4, 5, 6, 7]])], 'vertp', L=9, ang=20)
    for x in (-.78, 0, .78):
        lisr([(x, -.30, .02), (x, -.24, .16), (x, -.27, .30), (x, -.28, .42)], [.030, .020, .018, .026], 'fonte', F3(8, 5, 4), 4); lisr([(x, .24, .02), (x, .15, .18), (x, .14, .34), (x, .20, .55), (x, .30, .94)], [.030, .022, .020, .020, .016], 'fonte', F3(8, 5, 4), 5); lz(x-.022, x+.022, -.31, .18, .39, .425, 'fonte', .006); [lathe(x, y, 0, [(.055, 0), (.055, .015), (.03, .035)], 'fonte', F3(12, 8, 4), L=9) for y in (-.30, .24)]
        LOIN or (volute(x, -.10, .27, .085, 1, 'fonte', .012, 'yz'), volute(x, .04, .27, .085, -1, 'fonte', .012, 'yz'), boule(x, .315, .96, .024, 'fonte', nu=8, nv=6))
    LOIN or [boule(x, -.30+i*.115+.047, .464+.008*abs(i-1.6), .008, 'laiton', (1, 1, .4), 6, 3) for x in (-.78, 0, .78) for i in range(4)]
def corbeille_():   # la corbeille de rue verte : la cuve cannelée, le cerclage, le couvercle relevé, les papiers
    G.objet(N('m_cor')); k = F3(20, 12, 8); lathe(0, -.24, .30, [(.17, 0), (.185, .02), (.20, .28), (.225, .56), (.24, .60), (.245, .63), (.225, .645), (.205, .62), (.20, .50)], 'vertp', k, L=9); LOIN or [tube([((.186+.04*t+.002)*math.cos(a), -.24+(.186+.04*t+.002)*math.sin(a), .32+.52*t) for t in (0, .5, 1)], .006, 'vertq', 4, L=9) for a in np.linspace(0, 2*pi, 21)[:-1]]
    [tube([(r*math.cos(a), -.24+r*math.sin(a), z) for a in np.linspace(0, 2*pi, F3(25, 15, 9))], .009, 'vertq', 5, L=9) for r, z in ((.205, .46), (.224, .74))]; lathe(0, -.24, .80, [(.195, 0), (.215, .15), (.235, .16), (.24, .10)], 'sac', k, L=9); lz(-.05, .05, -.03, 0, .35, .95, 'vertq', .008); [lz(-.13, .13, -.06, -.02, z, z+.03, 'vertq', .005) for z in (.45, .78)]
    if not LOIN:
        g = np.random.default_rng(3); [boule(g.uniform(-.10, .10), -.24+g.uniform(-.10, .10), .86+g.uniform(0, .05), g.uniform(.04, .06), ('pap', 'crem', 'brunp')[i % 3], (1, .8, .6), 7, 5) for i in range(6)]; lathe(0, -.462, .62, [(.055, 0), (.05, .008), (0, .010)], 'vertq', 14, L=9)
def poubelle_():   # le local poubelle : l'aération, la porte de tôle, la planche à croix rouge ; la trappe du creux ; le cadre des panneaux de liège ; le cabanon du mur
    G.objet(N('p_aer')); grille_v(-.13, .13, -.10, .10, 0, 'pb2')
    G.objet(N('p_por')); lz(-.62, .62, -.05, 0, 0, 1.98, 'pb2', .012); lz(-.50, .50, -.075, -.04, .02, 1.86, 'vertf', .008); [grille_v(-.36, .36, a, b, -.075, 'vertf') for a, b in ((.22, .52), (1.36, 1.66))]; tube([(.38, -.07, .92), (.38, -.12, .94), (.38, -.12, 1.08), (.38, -.07, 1.10)], .012, 'acier', 6, L=9); LOIN or [boule(x, -.078, z, .010, 'vertf', (1, .5, 1), 6, 3) for x in (-.46, .46) for z in np.linspace(.10, 1.78, 8)]
    G.objet(N('p_ent')); w, h = .62, 2.30   # une porte de chêne à deux vantaux, posée devant le mur : chambranle, imposte, marquise sur consoles
    profil([(w+.16, 0), (w+.16, h+.16), (-w-.16, h+.16), (-w-.16, 0)], [(0, 0), (0, .10), (.02, .125), (.05, .10), (.11, .095), (.12, .125), (.16, .125), (.16, 0)], 'pb', ferme=False, L=.6); bande(-w-.28, w+.28, [(.10, h+.16), (.16, h+.21), (.24, h+.26), (.28, h+.31), (.28, h+.37), (0, h+.42)], 'pb'); [console(s*(w+.08), h+.26, .28, .19, .12) for s in S2]
    lz(-w, w, -.03, 0, .02, h, 'bran', .004); lz(-w, w, -.07, -.02, 1.90, 1.97, 'chene', .008); nappe([[(x, -.036, z) for x in (-w, w)] for z in (1.97, h)], 'miroir', vers=(0, -1, 0), L=9); [lz(-w+2*w*i/4-.011, -w+2*w*i/4+.011, -.06, -.03, 1.97, h, 'chene', .003) for i in range(5)]
    for s in S2:
        a, b = sorted((s*.006, s*w)); lz(a, b, -.045, -.02, .05, 1.90, 'chene', .006)
        with G.at(0, -.155, 0): panneaux(a, b, (.23, .76, .98, 1.86), .11, 'chene')
        boule(s*.07, -.09, .90, .030, 'laiton', nu=F3(10, 7, 4), nv=6)
    lz(-w-.02, w+.02, -.22, 0, 0, .035, 'pb3', .008); lz(-w+.02, w-.02, -.066, -.045, .06, .22, 'laiton', .002)
    G.objet(N('p_cro')); [lz(-.35, .35, -.03, 0, -.35+i*.175+.002, -.35+(i+1)*.175-.002, 'crem', .005) for i in range(4)]; lz(-.08, .08, -.042, -.02, -.24, .24, 'roug', .004); lz(-.24, .24, -.0405, -.02, -.08, .08, 'roug', .004); LOIN or [boule(s*.31, -.032, z, .010, 'laiton', (1, .5, 1), 7, 4) for s in S2 for z in (-.26, -.09, .09, .26)]
    G.objet(N('m_tra')); lz(-.56, .56, -.56, .56, 0, .03, 'acier2', .008); lz(-.50, .50, -.50, .50, .025, .05, 'acier', .006); LOIN or [G.add([(x+c*.035+n*.009, y+n*.035*1-c*.0, .0505) if False else (x+a, y+b, z) for a, b, z in ((-.03, -.01, .050), (.03, .01, .050), (.022, .024, .056), (-.038, .004, .056))], [np.array([[0, 1, 2, 3]])], 'acier2', L=9) for i, x in enumerate(np.linspace(-.42, .42, 11)) for y in np.linspace(-.42, .42, 11) for c, n in ((1, 1),)]; tube([(-.13, .36, .05), (-.13, .36, .09), (.13, .36, .09), (.13, .36, .05)], .012, 'noir', 6, L=9); [lz(s*.3-.07, s*.3+.07, -.55, -.44, .045, .07, 'acier2', .006) for s in S2]
    G.objet(N('m_lie')); w, h = 2.2, .75; profil([(w, -h), (w, h), (-w, h), (-w, -h)], [(0, 0), (0, .045), (.02, .06), (.05, .055), (.07, .035), (.085, .02), (.085, 0)], 'chene', L=9); LOIN or [rosace(s*(w-.042), t*(h-.042), .035, -.058, 'laiton', 6) for s in S2 for t in S2]; lz(-.42, .42, -.07, -.0, h-.01, h+.13, 'chene', .012); lz(-.36, .36, -.078, -.05, h+.02, h+.10, 'laiton', .004)
C3v = eval(os.environ.get('BAC', '(1.4,.6,.9,1.6)'))
def objets(): fers(); murets(); marches(); bac(1, *C3v); bac(-1, *C3v); haies(); banc_(); corbeille_(); poubelle_()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(83); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'objets').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'objets'), sols={n: None for n in G.objs}, r_l=.05, clair=.18)

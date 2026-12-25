# Montmartre, les petites scènes : le banc de la Ville et le chevalet du peintre, la toile entoilée, la palette, le fusain, la boîte de couleurs, le sachet de pain
#   python butte_scene.py <dossier> [échantillons] [leger|compte]
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c, r, m in (('vert', '#27492f', .45, 0), ('vert2', '#345c3c', .45, 0), ('fonte', '#1c2320', .45, .4), ('hetre', '#a87a48', .55, 0), ('hetre2', '#8a6038', .6, 0), ('laiton', '#c89a3e', .3, .85), ('toile', '#efe6d2', .9, 0), ('clou', '#8d8f90', .35, .7), ('noyer', '#5e3a20', .45, 0), ('charbon', '#17161a', .85, 0), ('kraft', '#c39a66', .9, 0), ('mie', '#f0dcae', .95, 0), ('croute', '#b9763a', .8, 0), ('etain', '#aab0b4', .35, .7), ('sangle', '#6e2f22', .8, 0), ('chiffon', '#d8d0c0', .95, 0)): mat(n, c, rough=r, metal=m)
TA = ['#c8322a', '#e8b428', '#f4efe4', '#3f8a58', '#26407a', '#d8743a', '#7a3a20', '#3aa0b8']; [mat('ta%d' % i, c, rough=.35) for i, c in enumerate(TA)]
A_ = lambda p: np.array(p, float)
N = lambda n: n+('_l' if LOIN else '')
def tout(loin_):
    global LOIN
    LOIN = loin_; loin = loin_; sculpt.FIN = .5 if (loin or MOB) else 1.; q_ = lambda a, b: F_(a, b) if not loin else b
    # le banc : dix lattes de chêne laqué, bombées, sur trois piètements de fonte à volutes
    G.objet(N('banc'))
    for k in range(6): y = -.21+.078*k; z = .452-.018*math.sin(math.pi*k/5); bx(-.92, .92, y-.031, y+.031, z-.016, z+.016, 'vert', .009)   # l'assise, creusée
    for k in range(5): z = .56+.082*k; y = .235+.050*k/4*1.6; bx(-.92, .92, y-.013, y+.013, z-.032, z+.032, 'vert2', .009)
    for x in (-.78, 0, .78):
        tube([(x, -.255, .455), (x, -.20, .425), (x, 0, .410), (x, .20, .430), (x, .235, .50), (x, .285, .72), (x, .325, .945)], .017, 'fonte', 8)
        tube([(x, -.18, .415), (x, -.235, .30), (x, -.200, .16), (x, -.260, .018)], .018, 'fonte', 8); tube([(x, .17, .420), (x, .215, .30), (x, .180, .16), (x, .275, .018)], .018, 'fonte', 8)
        for s, y0 in ((-1, -.180), (1, .160)):   # les volutes
            tube([(x, y0-s*(.050-.050*t+.050*(1-t)*math.cos(t*9)), .265+.055*(1-t)*math.sin(t*9)) for t in np.linspace(0, .92, 18)], .010, 'fonte', 6)
        tube([(x, -.205, .165), (x, 0, .235), (x, .185, .165)], .012, 'fonte', 6)
        for y in (-.262, .277): bx(x-.030, x+.030, y-.045, y+.045, 0, .020, 'fonte', .006)
    for x in (-.88, .88): tube([(x, .250, .660), (x, .10, .700), (x, -.12, .690), (x, -.235, .640), (x, -.225, .560), (x, -.200, .455)], .016, 'fonte', 8); boule(x, -.236, .640, .022, 'fonte', nu=9, nv=7)
    if not loin: [boule(x, y, .452-.018*math.sin(math.pi*k/5)+.0165, .0065, 'laiton', (1, 1, .5), 7, 4) for x in (-.78, 0, .78) for k, y in enumerate(-.21+.078*np.arange(6))]
    # le chevalet de campagne : trois jambes de hêtre, la crémaillère, la tablette ; la toile est posée par le jeu
    G.objet(N('chevalet'))
    for s in S2:
        P = A_((s*.30, -.16, 0)); Q = A_((s*.055, .045, 1.72)); tube([tuple(P+(Q-P)*t) for t in (0, 1)], .0165, 'hetre', 8, ); tube([tuple(P+(Q-P)*t) for t in (0, .02)], .019, 'laiton', 8)
        for t in (.30, .335): a = P+(Q-P)*t; tube([tuple(a+A_((0, 0, -.012))), tuple(a+A_((0, 0, .012)))], .021, 'laiton', 8)
    tube([(0, .62, 0), (0, .060, 1.68)], .0165, 'hetre', 8); tube([(0, .62, 0), (0, .609, .033)], .019, 'laiton', 8)
    bx(-.075, .075, .030, .065, 1.690, 1.745, 'hetre2', .008); boule(0, .025, 1.717, .014, 'laiton', nu=10, nv=7)
    tube([(-.235, -.100, .52), (.235, -.100, .52)], .011, 'hetre2', 7); tube([(0, .435, .52), (0, -.100, .52)], .009, 'hetre2', 7)
    bx(-.36, .36, -.140, -.045, .888, .912, 'hetre2', .006); bx(-.36, .36, -.148, -.138, .888, .936, 'hetre', .003)
    bx(-.022, .022, -.010, .020, .70, 1.80, 'hetre2', .004); bx(-.060, .060, -.075, .016, 1.735, 1.765, 'hetre', .006); boule(0, .022, 1.60, .013, 'laiton', nu=10, nv=7)
    for i, (x, l, m) in enumerate(((-.27, .16, 'charbon'), (-.20, .09, 'charbon'), (.22, .13, 'ta4'), (.27, .07, 'ta0'))): tube([(x-l/2, -.105+.012*(i % 2), .918), (x+l/2, -.098-.010*(i % 2), .918)], .0055, m, 6)
    nappe([[(.12+.12*u, -.142-.012*math.sin(v*5+u*3), .915-.13*v+.012*math.sin(u*7)) for u in np.linspace(0, 1, q_(9, 5))] for v in np.linspace(0, 1, q_(9, 5))], 'chiffon', double=True)
    # le châssis entoilé (0,62 x 0,78) : la toile clouée sur les bords, les clés de bois derrière ; la face est dessinée par le jeu
    G.objet(N('chassis')); w, h = .31, .39
    for s in S2: bx(s*w-.022, s*w+.022, .003, .024, -h, h, 'hetre', .003); bx(-w, w, .003, .024, s*h-.022, s*h+.022, 'hetre', .003)
    bx(-.018, .018, .003, .020, -h, h, 'hetre2', .002)
    for s in S2: nappe([[(s*(w+.024), y, z) for y in (-.004, .012, .026)] for z in (-h-.024, h+.024)], 'toile', double=True); nappe([[(x, y, s*(h+.024)) for y in (-.004, .012, .026)] for x in (-w-.024, w+.024)], 'toile', double=True)
    if not loin: [boule(s*(w+.0245), .011, z, .0035, 'clou', nu=6, nv=4) for s in S2 for z in np.linspace(-h, h, 11)]; [boule(x, .011, s*(h+.0245), .0035, 'clou', nu=6, nv=4) for s in S2 for x in np.linspace(-w, w, 9)]
    # la palette (dans le plan xz, le pouce en 0) et ses couleurs, la brosse, le fusain
    G.objet(N('palette')); R = lambda a: .150*(1+.16*math.cos(a-.5)+.07*math.cos(2*a+.6)); A = np.linspace(0, 2*math.pi, q_(49, 25)); ce = (.075, .055)
    tr = lambda a: (.0135*math.cos(a), .0135*math.sin(a))
    for y, d in ((0, 1), (-.007, -1)): nappe([[(tr(a)[0]*(1-t)+(ce[0]+R(a)*math.cos(a)*1.10)*t, y, tr(a)[1]*(1-t)+(ce[1]+R(a)*math.sin(a)*.86)*t) for a in A] for t in np.linspace(0, 1, 6)], 'noyer', double=True)
    lisr([(ce[0]+R(a)*math.cos(a)*1.10, -.0035, ce[1]+R(a)*math.sin(a)*.86) for a in A], .0046, 'noyer', 6, 1)
    for i in range(8):
        a = -.55+i*.42; x, z = ce[0]+R(a)*math.cos(a)*.86, ce[1]+R(a)*math.sin(a)*.66; boule(x, -.009, z, .0165, 'ta%d' % i, (1, .55, .9), 12, 7); lisr([(x, -.014, z), (x-.018*math.cos(a), -.010, z-.018*math.sin(a)), (x-.040*math.cos(a+.3), -.0085, z-.040*math.sin(a+.3))], [.009, .007, .002], 'ta%d' % i, 6, 3)
    G.objet(N('fusain')); tube([(0, 0, .060), (0, 0, .004)], .0052, 'charbon', 7); lisr([(0, 0, .004), (0, 0, -.004)], [.0050, .0012], 'charbon', 7, 1)
    # la boîte de couleurs ouverte sur son pliant : les tubes d'étain, les brosses
    G.objet(N('boite'))
    for s in S2: tube([(-.20, s*.15, 0), (.20, s*.15, .42)], .011, 'hetre2', 7); tube([(.20, s*.15, 0), (-.20, s*.15, .42)], .011, 'hetre2', 7)
    nappe([[(-.20+.40*u, -.17+.34*v, .425-.018*math.sin(math.pi*u)) for u in np.linspace(0, 1, 7)] for v in (0, 1)], 'sangle', double=True)
    bx(-.21, .21, -.145, .145, .418, .432, 'noyer', .003); [bx(-.21, .21, s*.139-.006, s*.139+.006, .43, .495, 'noyer', .003) for s in S2]; [bx(s*.204-.006, s*.204+.006, -.145, .145, .43, .495, 'noyer', .003) for s in S2]; bx(-.20, .20, -.004, .004, .43, .485, 'hetre', .002)
    with G.at(0, .150, .495, rx=-1.15): bx(-.21, .21, -.005, .285, -.006, .006, 'noyer', .004); [bx(s*.10-.012, s*.10+.012, .27, .295, -.010, .010, 'laiton', .003) for s in S2]
    for i in range(8):
        x = -.165+.047*i; m = 'ta%d' % i; y0 = -.075; tube([(x, y0-.045, .445), (x, y0+.020, .447)], .0125, 'etain', 8); nappe([[(x+u*.0135, y0+.020+.026*t, .447+.004*(1-t)*math.cos(u*2)) for u in (-1, 0, 1)] for t in (0, 1)], 'etain', double=True); tube([(x, y0-.060, .445), (x, y0-.044, .445)], .0075, m, 7); tube([(x, y0-.030, .4452), (x, y0-.004, .4458)], .0129, m, 8)
    for i in range(6): x = -.16+.055*i; tube([(x, .030+.01*(i % 2), .450), (x+.01, .125, .470)], .0045, ('hetre', 'sangle', 'vert')[i % 3], 6); lisr([(x, .030+.01*(i % 2), .450), (x-.003, .004, .446)], [.0060, .0015], 'ta%d' % ((i*3) % 8), 6, 2)
    # le sachet de papier et la croûte de pain
    G.objet(N('sachet')); H = lambda a, z: (lambda r: (r*1.25*math.cos(a), r*.80*math.sin(a), z+(.010*math.sin(a*7) if z > .15 else 0)))(.062+.006*math.sin(a*5+z*40)+.004*math.sin(a*11-z*60)); A = np.linspace(0, 2*math.pi, q_(41, 21))
    nappe([[H(a, z) for a in A] for z in np.linspace(0, .185, q_(12, 6))], 'kraft', double=True); nappe([[tuple(A_(H(a, .002))*A_((r, r, 1))) for a in A] for r in (0, 1)], 'kraft', double=True); nappe([[tuple(A_(H(a, .12))*A_((r*.96, r*.96, 1))+A_((0, 0, .02*(1-r)))) for a in A] for r in (0, .5, 1)], 'mie', double=True)
    tube([(.01, 0, .10), (.03, .005, .17), (.065, .008, .235)], .026, 'croute', 10); boule(.067, .008, .238, .0255, 'mie', nu=10, nv=6)
    G.objet(N('miette')); boule(0, 0, 0, .0085, 'mie', (1.2, .9, .8), 6, 4)
    # le tabouret de paille, pour poser
    G.objet(N('tabouret'))
    for sx in S2:
        for sy in S2: tube([(sx*.185, sy*.185, 0), (sx*.165, sy*.165, .425)], .0165, 'hetre2', 8)
        tube([(sx*.178, -.178, .15), (sx*.178, .178, .15)], .010, 'hetre2', 7); tube([(-.176, sx*.176, .22), (.176, sx*.176, .22)], .010, 'hetre2', 7)
    for k in range(4):
        with G.at(0, 0, 0, rz=k*math.pi/2): [lisr([(-w, -w, .436), (0, -w, .447-.02*(.19-w)), (w, -w, .436)], .0072, 'kraft', 6, 1) for w in np.linspace(.185, .010, q_(15, 8))]
tout(False); tout(True)
if __name__ == '__main__': finition('butte_scene', sols=dict(chassis=None, palette=None, fusain=None, miette=None), vu=(), voisins={}, r_l=.10, clair=0, sol0=0)

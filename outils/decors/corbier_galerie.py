# Le Corbier, l'intérieur de la galerie marchande : le décor d'origine, dont on affine seulement les murs et les plafonds (10.516), et la passerelle vue du dedans
#   python corbier_galerie.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut ; « i_g_ » : les morceaux visibles de tous les côtés
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_bout.py').read().split('\ndef passerelle():')[0])
_s = open(_d+'/corbier_bout.py').read(); exec(_s[_s.index('def affiche('):_s.index('\ndef cinema():')])
for n, c, k in (('miel', '#c08a4e', dict(tex='bardage', ech=1.2)), ('mieb', '#d3a468', dict(tex='bardage', ech=1.2)), ('noy', '#6a3c20', dict(tex='bardage', ech=1.4)), ('noyf', '#472612', dict(tex='bardage', ech=1.4)), ('blg', '#8a9395', {}), ('blgf', '#7f888b', {}), ('crep', '#efe6d4', dict(tex='taille', ech=.7)), ('tom', '#a06a50', dict(tex='taille', ech=.8)), ('tom2', '#8c5a44', dict(tex='taille', ech=.8)), ('tom3', '#b07c60', dict(tex='taille', ech=.8)), ('joi', '#5a4338', {}), ('ard1', '#3e4a5a', dict(tex='taille', ech=.8)), ('ard2', '#4a5668', dict(tex='taille', ech=.8)), ('cab', '#e6dcc6', {}), ('mqc', '#9fc0cf', {}), ('mqs', '#e8eef0', {}), ('mqg', '#8b9aa6', {}), ('mqf', '#5f7180', {}), ('mqv', '#6d8a48', {}), ('mqt', '#3f5c36', {}), ('mqo', '#e0a24c', {}), ('moqu', '#5b6670', {}), ('moqr', '#a83a2c', {}), ('chat_', '#a8774a', {}), ('chatf', '#7a4f2c', {})): mat(n, c, **k)
S_ = lambda *a: sorted(a)
def L0(*p): LAMPES[G.cur] = list(p) or [(0, -1.4, 2.7, 1.1, .4)]
def plat(P, y, e, m):   # un aplat découpé dans le plan du mur (sens trigonométrique vu de devant)
    n = len(P); G.add([(x, y-e, z) for x, z in P]+[(x, y, z) for x, z in P], [np.array([list(range(n))]), np.array([[j, j+n, (j+1) % n+n, (j+1) % n] for j in range(n)])], m, L=9 if m.startswith(('mq', 'fl', 'bl', 'suie', 'crem', 'rouge')) else .8, ang=20)
for n, c in (('pli', '#7a2e1e'), ('plf', '#5a2014')): mat(n, c)
def murs():   # (10.516 : la galerie d'origine ; ses murs, ses sols et ses plafonds sont peints en relief dans le jeu, ici seulement la plinthe)
    G.objet(N('i_gmur')); lz(-1, 1, -.016, 0, .02, .088, 'pli', .004, L=9); lz(-1, 1, -.018, 0, 0, .024, 'plf', .002, L=9); L0()
def passdedans():   # 3,2 m de passerelle, vue du dedans, au dessin d'origine (10.515) : pin clair couché, le bandeau de fenêtres, les chevrons, la faîtière noire
    w = 1.6; mat('pinc', '#a2683a'); mat('pinl', '#ad7343'); mat('pinv', '#86522a'); mat('pinb', '#8c5a30'); mat('chev', '#80522c'); [mat('cl%d' % k, '#%02x%02x%02x' % tuple(round(a+(b-a)*k/8) for a, b in zip((176, 198, 208), (238, 246, 250)))) for k in range(9)]; mat('jauc', '#f0d020'); mat('jauf', '#d0b010'); P3 = 2*w/3
    G.objet(N('i_g_pas'))
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):   # la paroi du fond (y = +1,5), qui regarde -y
            n = 3 if LOIN else 8; H = 1.17/n
            for i in range(n): z = .5+i*H; G.add([(-w, 1.482, z+.004), (w, 1.482, z+.004), (w, 1.482, z+H-.012), (-w, 1.482, z+H-.012), (w, 1.5, z+H), (-w, 1.5, z+H)], [np.array([[0, 1, 2, 3], [3, 2, 4, 5]])], 'pinc' if i % 3 else 'pinl', L=9, ang=20); g = np.random.default_rng(20+i); LOIN or [lz(a, a+q, 1.4815, 1.483, z+u, z+u+.004, 'pinv', 0, L=9) for a, q, u in ((g.uniform(-w, .6), g.uniform(.4, 1.0), g.uniform(.02, H-.03)) for _ in range(7))]
            lz(-w, w, 1.44, 1.5, 1.66, 1.73, 'pinb', .012, L=9); lz(-w, w, 1.45, 1.5, 2.60, 2.74, 'pinb', .012, L=9); lz(-w, w, 1.46, 1.5, .5, .57, 'pinb', .008, L=9)
            for i in range(3):
                x = -w+(i+.5)*P3; [lz(x+s*P3/2-.11, x+s*P3/2+.0, 1.455, 1.5, 1.72, 2.62, 'pinb', .01, L=9) if s > 0 else lz(x-P3/2, x-P3/2+.11, 1.455, 1.5, 1.72, 2.62, 'pinb', .01, L=9) for s in S2]; lz(x-.025, x+.025, 1.46, 1.5, 1.72, 2.62, 'pinb', .008, L=9)
            f = lambda t: (1.52*(1-t), 2.71+.89*t); n = 3 if LOIN else 10
            for i in range(n): (y0, z0), (y1, z1) = f(i/n), f((i+1)/n); G.add([(-w, y0, z0), (w, y0, z0), (w, y1+.006, z1-.004), (-w, y1+.006, z1-.004)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'pinl' if i % 3 else 'pinc', L=9, ang=20)
            for x in (-.9, .7): poutre((x, 1.52, 2.66), (x, 0, 3.55), .10, .14, .1, 'chev', (1, 0, 0), L=9)
    lz(-w, w, -.08, .08, 3.50, 3.66, 'nr', .012, L=9); LAMPES[G.cur] = [(-1., 0, 2.2, 1.2, .5), (1., 0, 2.2, 1.2, .5)]
    G.objet(N('p_gvit'))   # les vitres, éclairées par le jour
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):
            for i in range(3):
                x = -w+(i+.5)*P3; [nappe([[(q, 1.492, z) for q in (x-.43, x+.43)] for z in (1.72+k*.1, 1.82+k*.1)], 'cl%d' % k, vers=(0, -1, 0), L=9) for k in range(9)]
    G.objet(N('i_g_pig'))   # le pignon de bois sombre du bout, côté Yéti, et la boîte jaune
    n = 3 if LOIN else 26; W = 1.6
    for i in range(n):
        a, b = -W+i*2*W/n, -W+(i+1)*2*W/n; m = 'noyf' if i % 4 else 'noy'; f = lambda x: 4.30-.9*abs(x)/W; z0 = 2.4 if abs((a+b)/2) < .9 else .5
        G.add([(a+.003, -.06, z0), (b-.003, -.06, z0), (b-.003, -.06, f(b)), (a+.003, -.06, f(a)), (a+.003, .06, z0), (b-.003, .06, z0), (b-.003, .06, f(b)), (a+.003, .06, f(a))], [np.array([[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [0, 3, 7, 4], [1, 5, 6, 2]])], m, L=1.4, ang=20)
    [lz(*sorted((s*.86, s*.96)), -.09, .09, .5, 2.48, 'noyf', .01, L=1.4) for s in S2]; lz(-.96, .96, -.09, .09, 2.38, 2.48, 'noyf', .01, L=1.4); L0((0, -1., 2.2, 1., .5), (0, 1., 2.2, 1., .5))
    G.objet(N('i_g_jau')); lz(-.175, .175, -.125, .125, -.22, .22, 'jauc', .02, L=9); lz(-.19, .19, -.14, .14, .22, .29, 'jauf', .015, L=9); lz(-.03, .03, -.15, -.12, .14, .24, 'nr', .006, L=9); L0((0, -.6, .6, .8, .4))
def porte_():
    G.objet(N('i_g_dou'))   # la porte battante (1 m, la charnière à x = 0)
    for r in (0, pi):
        with G.at(.5 if r == 0 else .5, 0, 0, rz=r):
            [lz(*q, -.03, 0, *z, 'miel', .008, L=1.2) for q, z in (((-.49, .49), (.02, .30)), ((-.49, .49), (.92, 1.08)), ((-.49, .49), (1.95, 2.08)), ((-.49, -.36), (.3, 1.95)), ((.36, .49), (.3, 1.95)))]; lames(-.36, .36, -.018, 0, .30, .92, 'noy', 1 if LOIN else 5, .005, 5); profil([(-.36, 1.08), (.36, 1.08), (.36, 1.95), (-.36, 1.95)], [(-.02, .02), (-.02, .042), (.015, .042), (.02, .02)], 'noy', L=1.4); tube([(-.32, -.03, 1.0), (-.32, -.09, 1.0), (.32, -.09, 1.0), (.32, -.03, 1.0)], .014, 'dorc', 6, L=9); lz(-.44, .44, -.036, -.02, .06, .24, 'dorc', .004, L=9)
    L0((0, -1.2, 2.3, .8, .4), (0, 1.2, 2.3, .8, .4))
    G.objet(N('verre_g_dou')); lz(.14, .86, -.004, .004, 1.08, 1.95, 'toi_', 0, L=9)
# --- (10.517) les vitrines et les accessoires : le dessin d'origine (mêmes rayons, mêmes couleurs, mêmes places), mais de vrais objets ---
for n, c in (('vr', '#c8202a'), ('vb', '#2a5ab8'), ('vj', '#f0c020'), ('vv', '#2a9a4a'), ('vw', '#f4f2ec'), ('vp', '#e86a9a'), ('vn', '#1c1c1e'), ('vg', '#b4b8bc'), ('vgf', '#6e7276'), ('fond', '#e6ddcb'), ('fonb', '#f0f0ec'), ('tab', '#8a5a32'), ('tabf', '#6a4022'), ('cro1', '#b8783a'), ('cro2', '#a8682e'), ('cro3', '#c8904a'), ('cro4', '#94541f'), ('mie', '#f0d8a4'), ('cho', '#4a2614'), ('cre', '#fbf3e4'), ('fra', '#d02030'), ('ros', '#f0a8c0'), ('lait', '#c89a3a'), ('laif', '#96701e'), ('marm', '#8a5e38'), ('marf', '#5a3a20'), ('marc', '#d8b88a'), ('cuir', '#6a3418'), ('gla', '#cfe4ee'), ('ray', '#c8a878'), ('vio', '#7a4aa0'), ('ambr', '#9a4a14'), ('osi', '#b98a4e'), ('osif', '#8a6030')): mat(n, c)
C6 = ('vr', 'vb', 'vj', 'vv', 'vw', 'vp')
def bb(x0, x1, y0, y1, z0, z1, m, cul=False):   # une boîte sans biseau ni dos : cinq faces
    G.add([(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]]+([[3, 2, 1, 0]] if cul else []))], m, L=9, ang=20)
def ray(x0, x1, z, p, m='tab', e=.022, h=0): bb(x0, x1, -p, 0, z-e, z, m, True); LOIN or bb(x0, x1, -p-.012, -p, z-e-.012, z+.006, m, True)
def prix(x, y, z, m='vw'):   # la petite étiquette de prix, inclinée
    if LOIN: return
    G.add([(x-.022, y, z), (x+.022, y, z), (x+.022, y+.012, z+.03), (x-.022, y+.012, z+.03)], [np.array([[0, 1, 2, 3]])], m, L=9); bb(x-.014, x+.010, y-.001, y+.004, z+.011, z+.017, 'vn')
def lathe_y(x, y, z, r, m):   # un petit disque bombé, face à nous
    with G.at(x, y, z, rx=pi/2): lathe(0, 0, 0, [(r, -.003), (r, .002), (r*.8, .004), (0, .004)], m, F_(20, 9), L=9, ferme=False)
def mug(x, y, z, m, m2='vw'):
    lathe(x, y, z, [(.034, 0), (.038, .008), (.038, .088), (.033, .088), (.031, .02), (0, .018)], m, F_(14, 7), L=9, ferme=False)
    if not LOIN: tube([(x+.036, y, z+.072), (x+.062, y, z+.068), (x+.064, y, z+.036), (x+.036, y, z+.022)], .006, m, 5, L=9); bb(x-.018, x+.018, y-.0405, y-.034, z+.03, z+.062, m2)
def cloche(x, y, z, s, m='vr'):   # la cloche de vache, son collier de cuir
    lathe(x, y, z, [(.075*s, 0), (.078*s, .006*s), (.066*s, .05*s), (.052*s, .10*s), (.030*s, .118*s), (0, .122*s)], 'lait', F_(16, 8), L=9, ferme=False); LOIN or boule(x, y, z+.006*s, .016*s, 'laif', nu=7, nv=5)
    if not LOIN: tube([(x+.064*s*math.sin(a), y, z+.158*s-.068*s*math.cos(a)) for a in np.linspace(.75, 2*pi-.75, 13)], .010*s, m, 6, L=9); lathe(x, y, z+.03*s, [(.0735*s, 0), (.0745*s, .004*s), (.0705*s, .012*s)], 'laif', 16, L=9, ferme=False)
def neige(x, y, z, m='vr'):   # la boule à neige : le socle, le chalet, le dôme
    lathe(x, y, z, [(.042, 0), (.042, .014), (.034, .03), (0, .032)], m, F_(14, 7), L=9); lathe(x, y, z+.028, [(.034, 0), (.0385, .018), (.034, .042), (.020, .058), (0, .064)], 'gla', F_(14, 7), L=9, ferme=False)
    if not LOIN: bb(x-.014, x+.014, y-.041, y-.030, z+.034, z+.050, 'marm'); G.add([(x-.019, y-.043, z+.049), (x+.019, y-.043, z+.049), (x, y-.036, z+.066)], [np.array([[0, 1, 2]])], 'vr', L=9)
def marmotte(x, y, z, s, bon=None):   # la marmotte en peluche, debout
    boule(x, y, z+.075*s, .075*s, 'marm', (1., .85, 1.12), F_(12, 7), F_(8, 5)); boule(x, y-.028*s, z+.068*s, .055*s, 'marc', (.95, .85, 1.15), F_(10, 6), F_(7, 4)); boule(x, y-.006*s, z+.185*s, .054*s, 'marm', (1, 1, .92), F_(12, 7), F_(8, 5))
    if LOIN: return
    boule(x, y-.050*s, z+.172*s, .026*s, 'marc', (1.2, .9, .8), 9, 6); boule(x, y-.074*s, z+.180*s, .008*s, 'vn', nu=6, nv=4); bb(x-.008*s, x+.008*s, y-.072*s, y-.062*s, z+.146*s, z+.162*s, 'vw')
    for q in S2: boule(x+q*.022*s, y-.049*s, z+.197*s, .0075*s, 'vn', nu=6, nv=4); boule(x+q*.040*s, y+.004*s, z+.226*s, .014*s, 'marf', (1, .6, 1), 7, 5); boule(x+q*.060*s, y-.035*s, z+.10*s, .020*s, 'marf', (.8, 1.2, 1.5), 7, 5); boule(x+q*.036*s, y-.055*s, z+.012*s, .024*s, 'marf', (1, 1.5, .6), 7, 5)
    if bon: lathe(x, y, z+.212*s, [(.050*s, 0), (.052*s, .012*s), (.040*s, .040*s), (0, .058*s)], bon, 12, L=9, ferme=False); boule(x, y, z+.274*s, .014*s, 'vw', nu=7, nv=5)
def bonnet(x, y, z, m, m2):   # le bonnet de laine à pompon
    lathe(x, y, z, [(.074, 0), (.080, .010), (.080, .040), (.074, .046), (.068, .080), (.040, .122), (0, .134)], m, F_(16, 8), L=9, ferme=False)
    if not LOIN: lathe(x, y, z+.052, [(.0765, 0), (.0765, .016), (.072, .018)], m2, 16, L=9, ferme=False); boule(x, y, z+.150, .026, m2, nu=9, nv=6)
def boite(x, y, z, w, h, m, m2, p=.06):   # la boîte illustrée : la bande, la pastille
    bb(x-w/2, x+w/2, y, y+p, z, z+h, m)
    if not LOIN: bb(x-w/2+.006, x+w/2-.006, y-.002, y+.01, z+h*.12, z+h*.40, m2); bb(x-w*.28, x+w*.28, y-.0025, y+.01, z+h*.55, z+h*.62, m2); bb(x-w*.20, x+w*.20, y-.0025, y+.01, z+h*.72, z+h*.78, m2)
def bouteille(x, y, z, m, h=.24, et='vw', cap='vn'):
    k = h/.24; lathe(x, y, z, [(.030, 0), (.032, .008*k), (.032, .135*k), (.013, .175*k), (.012, .215*k)], m, F_(12, 6), L=9); lathe(x, y, z+.205*k, [(.0145, 0), (.0145, .035*k)], cap, F_(9, 6), L=9)
    LOIN or lathe(x, y, z+.045*k, [(.0328, 0), (.0328, .062*k)], et, 12, L=9, ferme=False)
def lunettes(x, y, z, m, sol=False, k=1.):   # la monture, les verres, les branches vers le mur
    for q in S2:
        c = [(x+k*(q*.034+.027*math.cos(t)), y, z+k*.022*math.sin(t)) for t in np.linspace(0, 2*pi, F_(13, 7))]; tube(c, .0045*k, m, F_(5, 4), L=9)
        if not LOIN: G.add([(a, y+.001, b) for a, _, b in c[:-1]], [np.array([list(range(len(c)-1))])], 'vn' if sol else 'gla', L=9, ang=20); tube([(x+k*q*.061, y, z+k*.010), (x+k*q*.064, y+k*.06, z+k*.010), (x+k*q*.060, y+k*.10, z-k*.004)], .003*k, m, 4, L=9)
    LOIN or tube([(x-k*.008, y, z+k*.008), (x, y-k*.003, z+k*.012), (x+k*.008, y, z+k*.008)], .004*k, m, 4, L=9)
def miche(x, y, z, r, m, t, g):   # un pain : la boule, la bâtarde, la couronne, la tresse… et ses coups de lame
    if t == 'cour' and not LOIN: tube([(x+r*.72*math.cos(a), y+r*.55*math.sin(a), z+r*.32) for a in np.linspace(0, 2*pi, 15)], [r*.30*(1+.10*(i % 2)) for i in range(15)], m, 7, L=9); return
    if t == 'tres' and not LOIN: [boule(x+r*(-1.0+.5*i), y+r*.10*(-1)**i, z+r*.36, r*.40, m if i % 2 else 'cro3', (1.05, .95, .85), 9, 6) for i in range(5)]; return
    s = (1.25, .85, .62) if t == 'bat' else (1, .92, .66); boule(x, y, z+r*s[2]*.92, r, m, s, F_(12, 7), F_(8, 4))
    if LOIN: return
    for i in (-1, 0, 1):
        q = [(x+r*s[0]*(.34*i+.20*u), y-r*s[1]*(.52-.05*abs(i)+.0*u)+r*.30*(u), z+r*s[2]*(.92+.80-.10*abs(i))-r*.05*abs(u)) for u in (-1, 0, 1)]; tube(q, [.002, r*.085, .002], 'mie', 4, L=9)
def baguette(A, B, m='cro1', r=.030):
    A, B = np.array(A, float), np.array(B, float); tube([A+(B-A)*t for t in (0, .04, .15, .5, .85, .96, 1)], [r*.25, r*.7, r, r*1.05, r, r*.7, r*.25], m, F_(8, 4), L=9)
    if not LOIN: d = B-A; [tube([A+d*(t-.045)+np.array([-r*.4, -r*.86, 0]), A+d*(t+.045)+np.array([r*.4, -r*.86, 0])], .0055, 'mie', 4, L=9) for t in (.22, .40, .58, .76)]
def chaussure(x, y, z, m, m2):   # la chaussure de ski, de profil : la coque, le collier, les quatre crochets
    S = lambda P: nappe([[(x+a, y+q*b, z+c) for q, b in ((-1, w), (-1, w*.6), (1, w*.6), (1, w))] for a, c, w in P], m, L=9)
    bb(x-.135, x+.135, y-.045, y+.045, z, z+.030, 'vn')
    G.add([(x+a, y+q*w, z+c) for q in (-1, 1) for a, c, w in ((-.125, .03, .044), (.13, .03, .040), (.138, .062, .034), (.095, .105, .036), (.02, .135, .042), (-.125, .135, .044))], [np.array([[0, 1, 2, 3, 4, 5]]), np.array([[11, 10, 9, 8, 7, 6]]), np.array([[j, j+6, (j+1) % 6+6, (j+1) % 6] for j in range(6)])], m, L=9, ang=50)
    G.add([(x+a, y+q*w, z+c) for q in (-1, 1) for a, c, w in ((-.128, .125, .046), (.022, .125, .046), (.060, .262, .052), (-.085, .275, .052))], [np.array([[0, 1, 2, 3]]), np.array([[7, 6, 5, 4]]), np.array([[j, j+4, (j+1) % 4+4, (j+1) % 4] for j in range(4)])], m2, L=9, ang=50)
    if LOIN: return
    boule(x-.012, y, z+.272, .062, 'vn', (1.05, .78, .30), 12, 6)
    for a, b, c in ((.075, .040, .098), (.030, .044, .128), (.012, .050, .175), (.024, .054, .225)): bb(x+a-.040, x+a+.012, y-b-.006, y-b+.006, z+c-.008, z+c+.004, 'vg'); bb(x+a-.046, x+a-.034, y-b-.010, y-b+.004, z+c-.012, z+c+.008, 'vn')
    bb(x-.10, x-.03, y-.0475, y-.040, z+.052, z+.084, 'vw')
def masque(x, y, z, m):   # le masque de ski
    P = [(-.075, .012), (-.055, -.034), (-.012, -.028), (0, -.016), (.012, -.028), (.055, -.034), (.075, .012), (.055, .038), (0, .044), (-.055, .038)]
    for k, e, mm in ((1.0, 0, m), (.80, .014, 'ambr')): plat([(x+a*k, z+b*k) for a, b in P], y-e, .018, mm)
    LOIN or [tube([(x+q*.072, y+.004, z+.004), (x+q*.095, y+.05, z+.004), (x+q*.06, y+.11, z)], .011, 'vn', 5, L=9) for q in S2]
def ski(x, m, m2, h=1.78):   # un ski debout : la spatule, la rayure, la fixation
    w = .038; Zs = (0, .02, .5, .9, 1.45, 1.62, 1.70, 1.755, 1.78); Ws = (.7, 1, .92, .86, .98, 1.08, .92, .55, .08); Ys = (0, 0, 0, 0, 0, -.012, -.034, -.062, -.080); V = []
    for z, q, d in zip(Zs, Ws, Ys): V += [(x-w*q, d-.10, z+.10), (x+w*q, d-.10, z+.10), (x+w*q, d-.088, z+.10), (x-w*q, d-.088, z+.10)]
    n = len(Zs); F = [np.array([[4*j, 4*j+1, 4*j+5, 4*j+4] for j in range(n-1)]), np.array([[4*j+1, 4*j+2, 4*j+6, 4*j+5] for j in range(n-1)]), np.array([[4*j+3, 4*j, 4*j+4, 4*j+7] for j in range(n-1)])]; G.add(V, F, m, L=9, ang=30)
    if LOIN: return
    bb(x-.026, x+.026, -.1015, -.095, .26, .30, m2); bb(x-.026, x+.026, -.1015, -.095, .33, .345, m2); bb(x-.028, x+.028, -.1015, -.095, 1.24, 1.44, m2); bb(x-.016, x-.006, -.1015, -.095, .40, .70, m2); bb(x-.010, x+.010, -.1025, -.095, 1.28, 1.40, m)
    bb(x-.030, x+.030, -.112, -.10, .80, 1.10, 'vn'); bb(x-.026, x+.026, -.150, -.10, 1.03, 1.10, 'vg'); bb(x-.022, x+.022, -.145, -.10, .80, .86, 'vr'); lathe_y(x, -.15, 1.065, .014, 'vn'); tube([(x-.024, -.14, .87), (x-.030, -.155, .94), (x+.030, -.155, .94), (x+.024, -.14, .87)], .004, 'vg', 4, L=9)
def baton(x, m): tube([(x, -.13, .12), (x, -.12, 1.30)], [.004, .008], 'vg', F_(6, 4), L=9); tube([(x, -.12, 1.28), (x, -.12, 1.42)], .014, 'vn', F_(7, 4), L=9); LOIN or (lathe(x, -.13, .20, [(.045, 0), (.045, .006), (.012, .012)], m, 12, L=9), tube([(x, -.12, 1.40), (x+.03, -.15, 1.36), (x+.01, -.14, 1.26), (x, -.125, 1.38)], .004, m, 4, L=9))
def pull(x, y, z, m, m2, n=3):   # la pile de pulls pliés
    for i in range(n): c = (m, m2, 'vw')[i % 3]; (bb if LOIN else lz)(x-.10, x+.10, y-.02, y+.20, z+i*.036, z+i*.036+.034, c, *(() if LOIN else (.013,)))
def panierb(x, y, z, r, h):   # le panier d'osier
    n = 3 if LOIN else 7
    for i in range(n): lathe(x, y, z+h*i/n, [(r*(.80+.2*i/n), 0), (r*(.86+.2*i/n), h/n*.5), (r*(.80+.2*(i+1)/n), h/n)], 'osi' if i % 2 else 'osif', F_(18, 8), L=9, ferme=False)
    lathe(x, y, z+h*.55, [(0, 0), (r*.95, .002)][::-1], 'osif', F_(18, 8), L=9, ferme=False)
def dos(m, w=.65, h=2.45): bb(-w, w, -.006, 0, 0, h, m)
W, X7 = .65, np.linspace(-.56, .56, 8)
def fini(): L0((0, -1.2, 2.3, .8, .4), (0, -1.0, 1.2, .8, .3))
def vitrines():
    g = np.random.default_rng(517); R = lambda *a: a[int(g.integers(len(a)))]
    G.objet(N('i_v_opt')); dos('fonb'); bb(-W, W, -.30, 0, 0, .34, 'vw')   # l'opticien : cinq rangs de montures, chacune sur sa réglette
    for s in range(5):
        z = .66+s*.36; bb(-W, W, -.09, 0, z-.05, z-.04, 'vg', True); LOIN or bb(-W, W, -.092, -.086, z-.052, z-.030, 'gla')
        for i in range(8): lunettes(X7[i], -.075, z, ('vn', 'marm', 'vb', 'vr')[i % 4], (i+s) % 3 == 0)
    fini()
    G.objet(N('i_v_opr')); dos('fonb'); bb(-W, W, -.30, 0, 0, .34, 'vw')   # le grand panneau de bois, sa paire géante
    for s in range(5):
        z = .66+s*.36; bb(-W, -.40, -.09, 0, z-.05, z-.04, 'vg', True); lunettes(-.55, -.075, z, ('vn', 'marm', 'vb', 'vr', 'vn')[s], s % 2 == 0)
    (bb if LOIN else lz)(-.36, .60, -.05, 0, .52, 2.16, 'ray'); lettres('Ray-Ban', .12, -.05, 1.50, .17, .012, 'vn', SB); lunettes(.12, -.10, 1.10, 'vn', True, 4.6); LOIN or [bb(-.30, .54, -.056, -.045, z, z+.008, 'marf') for z in (.60, 2.07)]; LOIN or lettres('lunettes de soleil', .12, -.05, .72, .06, .006, 'marf', SB); fini()
    for v in 'ab':
        G.objet(N('i_v_pa'+v)); dos('fond')   # le boulanger : quatre rayons de bois, les miches, les couronnes, les tresses, les baguettes debout
        for s in range(4):
            z = .46+s*.48; ray(-W, W, z, .34); x = -.56; k = 0
            if s == (0 if v == 'a' else 1): [baguette((-.60+i*.088, -.22+.05*(i % 2), z+.01), (-.60+i*.088+g.uniform(-.01, .01), -.07, z+.42), R('cro1', 'cro3', 'cro2')) for i in range(6 if LOIN else 14)]; bb(-W, W, -.30, -.285, z, z+.13, 'osi'); LOIN or [bb(-W, W, -.304, -.30, z+q, z+q+.012, 'osif') for q in (.02, .055, .09)]; continue
            while x < .60: r = g.uniform(.060, .078); miche(x, -.17+g.uniform(-.02, .02), z, r, R('cro1', 'cro2', 'cro3', 'cro4'), R('boule', 'bat', 'bat', 'cour', 'tres'), g); LOIN or s < 3 and k % 2 or miche(x+.07, -.07, z, r*.9, R('cro1', 'cro2'), 'boule', g); k % 3 == 1 and prix(x, -.335, z); x += r*2.45; k += 1
        bb(-W, W, -.36, 0, 0, .40, 'tabf'); LOIN or [bb(x-.30, x+.30, -.37, -.35, .05, .35, 'tab') for x in (-.325, .325)]; fini()
    for v in 'abc':
        G.objet(N('i_v_so'+v)); dos('fond')   # les souvenirs : cinq rayons, les mêmes six couleurs
        k0 = 'abc'.index(v)
        for s in range(5):
            z = .30+s*.42; ray(-W, W, z, .32, 'vw'); t = (s+k0*2) % 5
            for i in range(8):
                x, m, m2 = X7[i], C6[(i+s+k0) % 6], C6[(i+s+k0+4) % 6]
                if t == 0: i % 2 or pull(x+.07, -.24, z, m, m2, 5)
                elif t == 1: mug(x, -.23, z, m, m2 if m != 'vw' else 'vr'); LOIN or mug(x+.02, -.10, z, m2, m)
                elif t == 2: marmotte(x, -.18, z, 1.1, m) if i % 2 == 0 else neige(x, -.20, z, m)
                elif t == 3: boite(x, -.24, z, .125, .24+.05*((i+k0) % 3), m, m2, .10)
                elif t == 4: cloche(x, -.18, z, 1.0+.2*(i % 2), m)
                i % 3 == 0 and prix(x, -.325, z)
        fini()
    for v in 'ab':
        G.objet(N('i_v_sk'+v)); dos('fonb'); [bb(-W, W, -.085, 0, z, z+.07, 'tab') for z in (.62, 1.36)]; bb(-W, W, -.26, 0, 0, .10, 'tabf')   # la location : les skis au râtelier, dans l'ordre des couleurs d'origine
        for i in range(8): ski(X7[i], ('vr', 'vb', 'vj', 'vn', 'vw')[(i+(3 if v == 'b' else 0)) % 5], ('vw', 'vj', 'vr', 'vj', 'vb')[(i+(3 if v == 'b' else 0)) % 5])
        [baton((X7[i]+X7[i+1])/2, C6[i % 6]) for i in range(0, 7, 2)]; fini()
    for v in 'ab':
        G.objet(N('i_v_ph'+v)); dos('fonb'); bb(-W, W, -.34, 0, 0, .36, 'vw'); LOIN or [lz(x-.30, x+.30, -.352, -.34, .05, .32, 'fonb', .006) for x in (-.325, .325)]   # la pharmacie : cinq rayons de boîtes et de flacons
        for s in range(5):
            z = .56+s*.38; ray(-W, W, z, .26, 'vg', .012); x = -.61; i = 0
            while x < .60:
                m = ('vw', 'vv', 'vb', 'fonb', 'vr')[(i+s) % 5]; t = (i+s+(v == 'b')) % 6
                if t == 5: bouteille(x+.03, -.17, z, R('ambr', 'ambr', 'vv'), .20, 'vw', 'vw'); x += .085
                elif t == 2: w = .115; boite(x+w/2, -.20, z, w, .075, m, 'vb' if m in ('vw', 'fonb') else 'vw', .12); boite(x+w/2+.004, -.19, z+.076, w, .075, m, 'vb' if m in ('vw', 'fonb') else 'vw', .12); x += w+.018
                else: w = g.uniform(.062, .085); boite(x+w/2, -.20, z, w, g.uniform(.13, .20), m, R('vr', 'vv', 'vb') if m in ('vw', 'fonb') else 'vw', .10); x += w+.012
                i += 1
        fini()
    for v in 'ab':
        G.objet(N('i_v_bo'+v)); dos('fond')   # la boutique du skieur : les chaussures de ski aux mêmes couleurs, les masques en haut
        for s in range(5):
            z = .22+s*.42; ray(-W, W, z, .32)
            for i in range(4 if s < 4 else 6):
                m, m2 = [('vn', 'vr', 'vb', 'vw', 'vj', 'vp')[(i+s+q+3*(v == 'b')) % 6] for q in (0, 2)]
                if s < 4: chaussure(-.485+i*.323, -.17, z, m, m2 if i % 2 else m); i % 2 or prix(-.33+i*.323, -.325, z)
                else: masque(-.54+i*.216, -.22, z+.05, m)
        fini()
    for v in 'ab':
        G.objet(N('i_v_sa'+v)); dos('fond'); k0 = 3*(v == 'b')   # les souvenirs de Savoie : bonnets, bols, marmottes, cloches, aux mêmes couleurs
        for s in range(6):
            z = .22+s*.365; ray(-W, W, z, .32); t = (s+k0) % 4
            for i in range(6):
                x = -.54+i*.216; m, m2 = C6[(i+s) % 6], C6[(i+s+3) % 6]
                if t == 0: bonnet(x, -.18, z, m, m2)
                elif t == 1: lathe(x, -.18, z, [(.034, 0), (.036, .012), (.070, .050), (.080, .082), (.073, .082), (.060, .05), (0, .02)], m, F_(16, 8), L=9, ferme=False); LOIN or lathe(x, -.18, z+.060, [(.0755, 0), (.0795, .010)], m2, 16, L=9, ferme=False)
                elif t == 2: marmotte(x, -.18, z, 1.15, m)
                else: cloche(x, -.18, z, 1.25, m)
                i % 2 or prix(x+.10, -.325, z)
        fini()
    G.objet(N('i_v_cai')); lames(-W, W, -.012, 0, 0, 2.4, 'miel', 2 if LOIN else 9, .004, 4)   # l'arrière-boutique du Yéti : les caisses de bois, inclinées
    for s in range(5):
        z = .22+s*.40
        with G.at(0, -.04, z, rx=.35):
            for a, b in ((-.62, -.01), (.01, .62)): bb(a, b, -.30, 0, 0, .012, 'osi', True); [bb(a, b, y, y+.012, .0, .10, 'osi', True) for y in (-.30, -.012)]; [bb(x, x+.012, -.30, 0, 0, .10, 'osif', True) for x in (a, b-.012)]
            for h in range(2): m, t = (('fra', 0), ('mie', 1), ('vv', 0), ('vj', 0), ('cro3', 1), ('vr', 0))[(s*2+h) % 6]; [boule(-.56+h*.63+i*.082+.04*(j % 2)-.01, -.255+j*.085, .055, .042, m, (1.2, 1, .85) if t else (1, 1, 1), F_(8, 5), F_(6, 3)) for i in range(7) for j in range(3)]
    fini()
    G.objet(N('i_g_rou'))   # la fenêtre rouge du 1550 : le cadre en relief, deux rangs de bouteilles aux mêmes couleurs (posée sur le mur)
    profil([(-.55, -.45), (.55, -.45), (.55, .45), (-.55, .45)], [(0, 0), (0, .13), (.02, .145), (.08, .145), (.10, .125), (.10, .01)], 'vr', L=9); bb(-.46, .46, -.012, 0, -.36, .36, 'fond')
    for z in (-.355, .0): bb(-.46, .46, -.11, 0, z-.012, z, 'vw', True); [bouteille(-.39+i*.111, -.062, z, C6[(i+(z == 0)) % 6], .30, 'vw' if C6[(i+(z == 0)) % 6] != 'vw' else 'vr', R('vn', 'lait', 'vr')) for i in range(8)]
    fini()
def gateaux():   # 2,5 m de vitrine à gâteaux : deux étages, se regarde des deux côtés
    g = np.random.default_rng(3); G.objet(N('i_g_gat'))
    for z, d in ((0, .25), (.26, .17)):
        bb(-1.25, 1.25, -d, d, z-.012, z, 'vg' if z else 'fonb', True)
        for i in range(10):
            x = -1.12+i*.249; lz(x-.115, x+.115, -d+.02, d-.02, z, z+.008, 'vg', .002); t = (i+(3 if z else 0)) % 7
            for y in ((-.11, .02, .15) if not z else (-.09, .07)):
                if t == 0: lathe(x, y, z+.008, [(.085, 0), (.095, .022), (.088, .024), (0, .026)], 'cro1', F_(18, 8), L=9); [boule(x+q*.028*(1+(q > 1)*0)*math.cos(a), y+q*.028*math.sin(a), z+.038, .014, 'fra', (1, 1, 1.1), F_(6, 4), F_(4, 3)) for q in (0, 1, 2) for a in np.linspace(0, 2*pi, (1, 6, 11)[q]+1)[:-1] if not LOIN or q == 1]   # la tarte aux fraises
                elif t == 1: [(boule(x+q, y, z+.030, .030, 'cro3', (1, 2.0, .75), F_(9, 5), F_(6, 3)), boule(x+q, y, z+.044, .026, 'cho', (.9, 2.0, .45), F_(9, 5), F_(5, 3))) for q in (-.07, 0, .07)]   # les éclairs
                elif t == 2: [(boule(x+q, y, z+.034, .034, 'cho', (1, 1, .8), F_(10, 6), F_(6, 3)), LOIN or lathe(x+q, y, z+.050, [(.022, 0), (.026, .006), (.018, .012)], 'cre', 10, L=9), boule(x+q, y, z+.074, .019, 'cho', nu=F_(9, 5), nv=F_(5, 3)), LOIN or boule(x+q, y, z+.095, .006, 'cre', nu=6, nv=4)) for q in (-.045, .045)]   # les religieuses
                elif t == 3: lathe(x, y, z+.008, [(.078, 0), (.078, .022), (.079, .022), (.079, .034), (.078, .034), (.078, .06), (0, .062)], 'cho', F_(18, 8), L=9); [boule(x+.055*math.cos(a), y+.055*math.sin(a), z+.076, .014, 'cre' if not LOIN else 'fra', nu=F_(7, 4), nv=F_(5, 3)) for a in np.linspace(0, 2*pi, 7)[:-1]]; LOIN or [boule(x+.055*math.cos(a), y+.055*math.sin(a), z+.093, .008, 'fra', nu=6, nv=4) for a in np.linspace(0, 2*pi, 7)[:-1]]; LOIN or lathe(x, y, z+.030, [(.0795, 0), (.0795, .012)], 'cre', 18, L=9, ferme=False)   # la forêt-noire
                elif t == 4: [[bb(x+q-.030, x+q+.030, y-.045, y+.045, z+.008+k*.013, z+.020+k*.013, ('cro3', 'cre')[k % 2]) for k in range(5)] and bb(x+q-.030, x+q+.030, y-.045, y+.045, z+.073, z+.080, 'cre') for q in (-.045, .045)]; LOIN or [bb(x+q-.030, x+q+.030, y+b, y+b+.006, z+.0795, z+.0812, 'cho') for q in (-.045, .045) for b in (-.03, 0, .03)]   # les mille-feuilles
                elif t == 5: [(lathe(x+q, y, z+.008, [(.026, 0), (.034, .034), (0, .036)], 'vw', F_(10, 6), L=9), boule(x+q, y, z+.050, .030, 'ros', (1, 1, .8), F_(10, 6), F_(6, 3)), LOIN or boule(x+q, y, z+.076, .009, 'fra', nu=6, nv=4)) for q in (-.06, .02 if False else 0, .06)]   # les petits fours roses
                else: [boule(x+q, y, z+.030, .034, 'cro1', (.85, 1.35, .72), F_(10, 6), F_(6, 3)) for q in (-.07, 0, .07)]; LOIN or [tube([(x+q-.022, y+b, z+.046), (x+q, y+b-.006, z+.055), (x+q+.022, y+b, z+.046)], .006, 'cro3', 4, L=9) for q in (-.07, 0, .07) for b in (-.022, 0, .022)]   # les croissants
            for s in S2: G.add([(x-.03, s*(d-.004), z+.010), (x+.03, s*(d-.004), z+.010), (x+.03, s*(d-.014), z+.045), (x-.03, s*(d-.014), z+.045)], [np.array([[0, 1, 2, 3]])[:, ::int(s*-1)]], 'vw', L=9)
    [tube([(x, y, 0), (x, y, .26)], .005, 'vg', 5, L=9) for x in (-1.23, 0, 1.23) for y in (-.16, .16)]; L0((0, -1.2, 1.3, .8, .4), (0, 1.2, 1.3, .8, .4))
def etalages():   # devant, juste derrière la vitre : une estrade basse et quelques belles pièces
    def est(m='tab', m2='vr'): (bb if LOIN else lz)(-.50, .50, -.19, .19, 0, .30, m); (bb if LOIN else lz)(-.52, .52, -.21, .21, .30, .325, m2)
    G.objet(N('i_v_eso')); est('tab', 'vr'); marmotte(-.30, -.02, .325, 2.2, 'vr'); cloche(.02, 0, .325, 2.3, 'vb'); neige(.19, -.12, .325, 'vv'); neige(.27, -.09, .325, 'vj'); mug(.20, .06, .325, 'vr'); mug(.31, .05, .325, 'vb'); bonnet(.41, -.06, .325, 'vp', 'vw'); fini()
    G.objet(N('i_v_esv')); est('tab', 'vb')   # une autre : la pile de pulls, les bols, la grande boule à neige, le petit chalet de bois
    pull(-.38, -.08, .325, 'vr', 'vb', 5); bonnet(-.38, .02, .505, 'vr', 'vw'); lathe(-.10, -.03, .325, [(.10, 0), (.10, .035), (.082, .07), (0, .072)], 'cuir', F_(20, 9), L=9); lathe(-.10, -.03, .395, [(.085, 0), (.094, .045), (.084, .10), (.05, .14), (0, .155)], 'gla', F_(20, 9), L=9, ferme=False); [cloche(.10+i*.09, .09, .325, 1.0-.12*i, ('vv', 'vr')[i]) for i in range(2)]
    bb(.17, .43, -.10, .06, .325, .37, 'fonb'); bb(.16, .44, -.12, .07, .37, .47, 'cuir'); [G.add([(.12, y0, .455), (.30, y0, .60), (.48, y0, .455), (.12, y1, .455), (.30, y1, .60), (.48, y1, .455)], [np.array([[0, 1, 4, 3], [1, 2, 5, 4]]), np.array([[3, 4, 1, 0], [4, 5, 2, 1]])], 'vw', L=9, ang=20) for y0, y1 in ((-.16, .10),)]; G.add([(.16, -.121, .465), (.44, -.121, .465), (.30, -.121, .585)], [np.array([[0, 1, 2]])], 'cuir', L=9)
    if not LOIN: [bb(.20+i*.08, .245+i*.08, -.124, -.12, .395, .44, 'jfl') for i in range(3)]; [bb(.195+i*.08, .25+i*.08, -.135, -.12, .383, .393, 'vr') for i in range(3)]; bb(.15, .45, -.135, -.122, .372, .378, 'miel')
    mug(.05, -.12, .325, 'vj', 'vr'); fini()
    G.objet(N('i_v_epa')); est('tabf', 'fond'); panierb(-.26, 0, .325, .18, .20); [baguette((-.26+.10*math.cos(i*1.9), .10*math.sin(i*1.9), .42), (-.26+.20*math.cos(i*1.9), .15*math.sin(i*1.9), .88), ('cro1', 'cro3')[i % 2]) for i in range(5 if LOIN else 9)]; miche(.12, .02, .325, .13, 'cro4', 'boule', None); miche(.38, -.05, .325, .10, 'cro1', 'tres', None); miche(.36, .09, .325, .08, 'cro3', 'cour', None); fini()
    G.objet(N('i_v_eph')); est('vw', 'vv'); [bouteille(-.40+i*.13, .06, .325, ('ambr', 'vb', 'ambr')[i], .34, 'vw', 'lait') for i in range(3)]; lathe(.06, -.02, .325, [(.045, 0), (.05, .01), (.03, .03), (.072, .07), (.088, .15), (.080, .15), (.05, .07), (0, .06)], 'vw', F_(18, 9), L=9, ferme=False); tube([(.06, -.02, .40), (.15, -.06, .56)], [.018, .010], 'vw', 7, L=9)   # les bocaux, le mortier, la balance
    lathe(.33, 0, .325, [(.07, 0), (.07, .012), (.015, .025), (.010, .30), (0, .31)], 'lait', F_(14, 7), L=9); tube([(.20, 0, .60), (.33, 0, .62), (.46, 0, .60)], .006, 'lait', 6, L=9); [(lathe(.33+s*.13, 0, .44, [(.0, 0), (.05, .006), (.062, .02)], 'lait', F_(14, 7), L=9, ferme=False), LOIN or [tube([(.33+s*.13+.06*math.cos(a), .06*math.sin(a), .46), (.33+s*.13, 0, .60)], .0018, 'laif', 3, L=9) for a in (0, 2.1, 4.2)]) for s in S2]; fini()
    G.objet(N('i_v_esk')); est('tabf', 'vb'); chaussure(-.32, 0, .325, 'vr', 'vw'); chaussure(.05, .08, .325, 'vj', 'vn'); masque(.08, -.10, .372, 'vb'); masque(.30, -.08, .372, 'vr'); bonnet(.36, .08, .325, 'vb', 'vw'); fini()
    G.objet(N('i_v_eop')); est('vw', 'vn'); [(lathe(x, 0, .325, [(.035, 0), (.035, .008), (.008, .014), (.007, h), (0, h+.004)], 'vg', F_(12, 6), L=9), lunettes(x, -.03, .325+h, m, s, 1.3)) for x, h, m, s in ((-.38, .10, 'marm', 0), (-.19, .22, 'vn', 1), (0, .32, 'vr', 1), (.19, .22, 'vb', 0), (.38, .10, 'lait', 1))]; fini()
def accessoires():
    G.objet(N('i_g_pre'))   # le présentoir grillagé à cartes postales, sur roulettes (les cartes sont peintes dans le jeu)
    lz(-.35, .35, -.35, .35, .085, .12, 'vn', .008); lz(-.33, .33, -.33, .33, .118, .126, 'vgf', .003)
    for s in S2:
        for t in S2: tube([(s*.24, t*.24, .12), (s*.24, t*.24, 2.07)], .014, 'vn', F_(8, 5), L=9); boule(s*.24, t*.24, 2.08, .022, 'vn', nu=F_(9, 5), nv=F_(6, 4)); LOIN or [bb(s*.31-.016+q, s*.31-.010+q+.004, t*.31-.022, t*.31+.022, .035, .09, 'vg', True) for q in (0, .020)]
        for t in S2:
            with G.at(s*.31, t*.31, .035, ry=pi/2): lathe(0, 0, -.012, [(.034, 0), (.034, .024)], 'vn', F_(12, 7), L=9)
    [lz(-.25, .25, y-.012, y+.012, z, z+.022, 'vn', .004) for y in (-.24, .24) for z in (.17, 2.03)]; [lz(x-.012, x+.012, -.25, .25, z, z+.022, 'vn', .004) for x in (-.24, .24) for z in (.17, 2.03)]
    for f in range(4):
        with G.at(0, 0, 0, rz=f*pi/2):
            for r in range(12):   # douze gradins de fil par face : le fond, la lèvre, les butées
                z = .235+r*.150; tube([(-.232, -.262, z+.016), (.232, -.262, z+.016)], .0035, 'vg', 4, L=9)
                if LOIN: continue
                tube([(-.232, -.262, z), (.232, -.262, z)], .0035, 'vg', 4, L=9); [tube([(x, -.236, z+.006), (x, -.262, z), (x, -.264, z+.030)], .003, 'vg', 4, L=9) for x in (-.232, -.078, .078, .232)]
            LOIN or [tube([(x, -.236, .19), (x, -.236, 2.04)], .003, 'vgf', 4, L=9) for x in (-.155, 0, .155)]
    L0((0, -1.4, 2.2, .7, .4), (0, 1.4, 2.2, .7, .4))
    for nom, w, h, inc, m, bd in (('i_g_ard', .62, 1.0, .17, 'noy', .055), ('i_g_che', .70, 1.15, .20, 'noyf', .050)):   # l'ardoise et le chevalet : deux cadres de bois en A, les pieds, la chaînette (l'ardoise écrite est posée par le jeu)
        G.objet(N(nom)); ec = (h+.06)*math.sin(inc)+.015
        for r in (0, pi):
            with G.at(0, 0, 0, rz=r):
                with G.at(0, -ec, 0, rx=-inc):
                    f = lambda x0, x1, z0, z1, y0=-.016, y1=.014, mm=m: lz(x0, x1, y0, y1, z0, z1, mm, .005, L=1.4)
                    f(-w/2-.02, -w/2+bd, .0, h+.04); f(w/2-bd, w/2+.02, .0, h+.04); f(-w/2+bd, w/2-bd, h+.04-bd, h+.04); f(-w/2+bd, w/2-bd, .07, .07+bd); lz(-w/2+bd-.004, w/2-bd+.004, -.002, .010, .08, h, 'vn', .001)
                    if not LOIN: f(-w/2+bd, w/2-bd, .115, .127, -.045, -.012); boule(-.12, -.034, .135, .008, 'vw', (4, 1, 1), 7, 5); lz(.06, .16, -.044, -.018, .128, .152, 'rouge_', .004); [lathe_y(x, -.017, h-.01, .009, 'lait') for x in (-w/2+.02, w/2-.02)]
        if not LOIN: [tube([(s*(w/2+.0), y, .52-.10*(1-(y/(ec*.52))**2)) for y in np.linspace(-ec*.52, ec*.52, 9)], .004, 'lait', 4, L=9) for s in S2]; [tube([(s*w*.32-.035, 0, h*math.cos(inc)+.045), (s*w*.32+.035, 0, h*math.cos(inc)+.045)], .011, 'lait', 7, L=9) for s in S2]
        L0((0, -1.4, 1.8, .7, .4), (0, 1.4, 1.8, .7, .4))
    G.objet(N('i_g_pou'))   # la poubelle blanche au couvercle jaune
    lathe(0, 0, 0, [(.315, 0), (.322, .012), (.322, .045), (.316, .05), (.322, .12), (.350, .80), (.357, .81), (.357, .85), (.350, .86), (.358, .955)], 'vw', F_(36, 14), L=9)
    LOIN or [bb(.331+.0-.003, .345, -.03, .03, .30, .56, 'vw') for _ in (0,)]; lathe(0, 0, .945, [(.372, 0), (.384, .006), (.384, .050), (.372, .062), (.30, .115), (.20, .142), (0, .150)], 'vj', F_(36, 14), L=9)
    with G.at(0, -.318, 1.055, rx=-1.05): lz(-.15, .15, -.02, .012, -.075, .075, 'vn', .012); lz(-.135, .135, -.032, -.012, -.06, .064, 'jfl', .012)
    if not LOIN:
        lathe(0, 0, .915, [(.362, 0), (.372, -.03), (.364, -.055)][::-1], 'vg', 36, L=9, ferme=False)
        plat([(-.075, .46), (.075, .46), (.075, .64), (-.075, .64)], -.337, .006, 'vv'); [tube([(.045*math.cos(a), -.345, .55+.045*math.sin(a)), (.045*math.cos(a+1.5), -.345, .55+.045*math.sin(a+1.5))], .006, 'vw', 5, L=9) for a in (.3, 2.4, 4.5)]
    L0((0, -1.4, 2.0, .8, .4), (0, 1.4, 2.0, .8, .4))
    G.objet(N('i_g_cha'))   # le chat qui dort : allongé, comme avant, la queue derrière lui
    [boule(*p, r, m, s, F_(14, 8), F_(9, 5)) for p, r, m, s in (((-.10, 0, .115), .155, 'chat_', (1.25, .92, .72)), ((.10, 0, .115), .135, 'chat_', (1.25, .95, .76)), ((.33, -.045, .125), .088, 'chat_', (1.05, .98, .86)), ((-.18, -.09, .075), .085, 'chat_', (1.3, .8, .82)))]
    tube([(-.27, .03, .07), (-.42, .08, .05), (-.55, .06, .045), (-.64, -.03, .04), (-.66, -.12, .04)], [.032, .030, .028, .026, .016], 'chatf', F_(8, 5), L=9); [tube([(.14, y, .05), (.28, y-.02, .035), (.40, y-.03, .032)], [.034, .030, .026], 'chat_', F_(8, 5), L=9) for y in (-.10, .07)]
    if not LOIN:
        [boule(-.20+i*.085, -.004, .122+.105-.012*abs(i-2), .030, 'chatf', (.55, 2.6, .35), 8, 5) for i in range(5)]; boule(.405, -.055, .108, .036, 'crem_', (.9, 1.05, .75), 10, 6); boule(.436, -.058, .122, .009, 'rose_', nu=6, nv=4)
        for s in S2: lathe(.318, -.045+s*.052, .180, [(.030, 0), (.018, .036), (0, .062)], 'chatf', 7, L=9); tube([(.392, -.05+s*.040, .142), (.402, -.05+s*.030, .137), (.408, -.05+s*.018, .142)], .003, 'vn', 4, L=9); [tube([(.425, -.057+s*.012, .108), (.445, -.057+s*.075, .110+.012*k)], .0011, 'vw', 3, L=9) for k in (-1, 0, 1)]; boule(.41, -.10 if s < 0 else .04, .032, .028, 'crem_', (1.2, 1, .8), 8, 5)
    L0((0, -.8, 1.6, .7, .4), (0, .8, 1.6, .7, .4))
    G.objet(N('i_g_ext'))   # l'extincteur au mur : le corps, la poignée, le manomètre, le flexible, l'étiquette (l'axe à y = 0)
    lathe(0, 0, .675, [(.070, 0), (.078, .012), (.080, .03), (.080, .44), (.070, .50), (.040, .53), (.024, .54), (.024, .56)], 'vr', F_(18, 9), L=9); lathe(0, 0, 1.225, [(.026, 0), (.026, .03), (.014, .036)], 'lait', F_(10, 6), L=9)
    [bb(-.012, .012, -.11, .02, z, z+.010, 'vn', True) for z in (1.262, 1.300)]; bb(-.010, .010, .0, .02, 1.25, 1.31, 'vn')
    if not LOIN: tube([(.02, 0, 1.24), (.075, 0, 1.235), (.105, -.02, 1.15), (.10, -.03, .95), (.095, -.03, .84)], .010, 'vn', 6, L=9); lathe(.095, -.03, .74, [(.020, 0), (.012, .10)], 'vn', 9, L=9); lathe_y(-.03, -.02, 1.245, .018, 'vw'); lathe(0, 0, .84, [(.0808, 0), (.0808, .19)], 'vw', 18, L=9, ferme=False); lathe(0, 0, .97, [(.0814, 0), (.0814, .035)], 'vv', 18, L=9, ferme=False); lathe(0, 0, .80, [(.0808, 0), (.0808, .014)], 'vj', 18, L=9, ferme=False)
    [lz(-.05, .05, .055, .10, z, z+.03, 'vg', .004) for z in (.78, 1.08)]; L0((0, -1.4, 1.8, .7, .4))
    G.objet(N('i_v_por'))   # la porte de service blanche, son cadre brun (1 m x 2,1)
    [lz(*q, -.055, 0, *z, 'noyf', .008, L=1.4) for q, z in (((-.57, -.49), (0, 2.18)), ((.49, .57), (0, 2.18)), ((-.49, .49), (2.10, 2.18)))]; lz(-.49, .49, -.040, 0, .012, 2.10, 'blanc_', .004)
    for z0, z1 in ((.18, .92), (1.06, 1.94)): profil([(-.36, z0), (.36, z0), (.36, z1), (-.36, z1)], [(0, .040), (.004, .052), (.022, .052), (.034, .042)], 'blanc_', L=9)
    lz(.375, .43, -.048, -.038, .93, 1.13, 'vg', .004); tube([(.402, -.045, 1.05), (.402, -.085, 1.05), (.29, -.085, 1.05)], .010, 'vg', F_(8, 5), L=9); LOIN or [tube([(-.492, -.048, z), (-.492, -.048, z+.10)], .010, 'vg', 7, L=9) for z in (.25, 1.0, 1.75)]; lz(-.40, .40, -.046, -.038, .03, .15, 'vg', .003); L0()
    G.objet(N('i_v_plc'))   # le placard de pin à deux portes
    lz(-.8, .8, -.5, 0, 0, 2.2, 'miel', .01, L=1.2)
    for a, b in ((-.785, -.006), (.006, .785)):
        lames(a, b, -.522, -.49, .08, 2.17, 'mieb', 1 if LOIN else 5, .003, 6)
        [lz(*q, -.540, -.515, *z, 'miel', .006, L=1.2) for q, z in (((a, a+.07), (.08, 2.17)), ((b-.07, b), (.08, 2.17)), ((a, b), (.08, .16)), ((a, b), (2.09, 2.17)), ((a, b), (1.02, 1.10)))]; c = b-.10 if a < -.1 else a+.10; LOIN or (lathe_y(c, -.545, 1.06, .024, 'vg'), boule(c, -.565, 1.06, .017, 'vg', nu=8, nv=6))
    L0()
    G.objet(N('i_v_ria'))   # l'armoire à incendie : le coffret rouge, sa porte, le dévidoir derrière la vitre
    lz(-.45, .45, -.27, 0, 1.325, 2.075, 'vr', .015); profil([(-.41, 1.365), (.41, 1.365), (.41, 2.035), (-.41, 2.035)], [(0, .27), (0, .288), (.045, .288), (.055, .272)], 'vr', L=9); lz(-.355, .355, -.274, -.26, 1.42, 1.98, 'vn', .002); lettres('R.I.A.', 0, -.274, 1.865, .080, .008, 'vw', SB)
    [lathe_y(0, -.274-.004*i, 1.67, r, m) for i, (r, m) in enumerate(((.160, 'vr'), (.140, 'fonb'), (.050, 'vr')))]; LOIN or [tube([(q*math.cos(a), -.290, 1.67+q*math.sin(a)) for a in np.linspace(0, 2*pi, 22)], .008, 'fonb', 5, L=9) for q in (.075, .095, .115, .132)]; LOIN or lettres('INCENDIE', 0, -.274, 1.438, .034, .004, 'vw', SB); lz(.30, .34, -.300, -.28, 1.66, 1.76, 'vg', .004); L0()
    G.objet(N('i_g_tbs'))   # le guéridon du salon de thé, le dessus blanc
    lathe(0, 0, 0, [(.20, 0), (.20, .014), (.05, .035), (.028, .06), (.026, .66), (.06, .70), (.10, .72)], 'vn', F_(20, 8), L=9); lathe(0, 0, .72, [(.310, 0), (.322, .008), (.322, .030), (.314, .038), (0, .038)], 'vw', F_(30, 12), L=9); LOIN or lathe(0, 0, .716, [(.326, 0), (.326, .016)], 'lait', 30, L=9, ferme=False)
    if not LOIN: lathe(.10, .08, .758, [(.05, 0), (.062, .006), (.02, .006)], 'vw', 14, L=9); lathe(.10, .08, .764, [(.022, 0), (.034, .045), (.030, .045), (0, .036)], 'vw', 12, L=9, ferme=False); lathe(.10, .08, .800, [(.0305, 0), (0, .001)], 'cho', 12, L=9, ferme=False); lathe(-.09, -.05, .758, [(.03, 0), (.035, .04), (.02, .055), (0, .056)], 'gla', 12, L=9)
    L0((0, -1.2, 1.8, .7, .4), (0, 1.2, 1.8, .7, .4))
    G.objet(N('i_g_chb'))   # la chaise bistrot de bois brun, le dossier vers -y… l'assise à 0,46
    lathe(0, 0, .435, [(.17, 0), (.185, .008), (.185, .026), (.16, .032), (0, .024)], 'noy', F_(22, 9), L=1.4); [tube([(s*.13, -.12, .44), (s*.165, -.17, 0)], [.017, .012], 'noyf', F_(7, 4), L=1.4) for s in S2]
    tube([(-.165, .19, 0), (-.145, .15, .44), (-.155, .185, .72), (-.10, .205, .87), (0, .212, .905), (.10, .205, .87), (.155, .185, .72), (.145, .15, .44), (.165, .19, 0)], .015, 'noyf', F_(7, 4), L=1.4); LOIN or tube([(-.085, .155, .45), (-.09, .19, .70), (0, .205, .81), (.09, .19, .70), (.085, .155, .45)], .010, 'noyf', 6, L=1.4); LOIN or lathe(0, 0, .22, [(.150, 0), (.156, .008), (.150, .016)], 'noyf', 20, L=1.4, ferme=False)
    L0((0, -1.2, 1.6, .7, .4), (0, 1.2, 1.6, .7, .4))
def portes_():   # (10.518) les portes des magasins qui se traversent : côté terrasse le bâti d'origine et son battant, côté galerie un battant vitré
    w = .475; a = w-.075; G.objet(N('p_pob')); [lz(*sorted((s*w, s*(w-.07))), -.09, .07, 0, 2.56, 'melf', .012, L=1.4) for s in S2]; lz(-w, w, -.09, .07, 2.14, 2.22, 'melf', .01, L=9); lz(-w, w, -.14, .10, 0, .035, 'ac', .01, L=9); L0((0, -1.4, 2.4, .8, .4), (0, 1.4, 2.4, .8, .4))
    G.objet(N('verre_g_pob')); lz(-w+.07, w-.07, -.016, -.008, 2.22, 2.55, 'toi_', 0, L=9)
    G.objet(N('p_pov'))
    for r in (0, pi):
        with G.at(a, 0, 0, rz=r):
            [lz(*sorted((s*a, s*(a-.085))), -.034, 0, 0, 2.09, 'mel', .010, L=1.4) for s in S2]; lz(-a+.085, a-.085, -.034, 0, 0, .74, 'mel', .010, L=9); lz(-a+.085, a-.085, -.034, 0, 1.99, 2.09, 'mel', .010, L=9); G.add([(.20, -.036, .38), (0, -.036, .62), (-.20, -.036, .38), (0, -.036, .14), (0, -.074, .38)], [np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]])], 'melc', L=9, ang=12, dehors=True)
            h = (a-.045)*(1 if r == 0 else -1); tube([(h, -.03, .88), (h, -.10, .91), (h, -.10, 1.28), (h, -.03, 1.31)], .013, 'laiton', F_(7, 4), L=9); LOIN or (lz(-.16, .16, -.012, -.006, 1.46, 1.64, 'blc', .002, L=9), lettres('OUVERT', 0, -.012, 1.525, .045, .004, 'verta', 'LiberationSans-Bold.ttf'))
    L0((.4, -1.4, 2.2, .8, .4), (.4, 1.4, 2.2, .8, .4))
    G.objet(N('verre_g_pov')); lz(.08, .72, -.004, .004, .74, 1.99, 'toi_', 0, L=9)
    G.objet(N('i_g_vtl')); [lz(*q, -.026, .026, *z, 'vw', .006, L=9) for q, z in (((0, .075), (0, 2.28)), ((.925, 1), (0, 2.28)), ((.075, .925), (0, .24)), ((.075, .925), (2.18, 2.28)))]; [lz(.075, .925, s*.020-.006, s*.020+.006, .236, .250, 'vg', .002) for s in S2]
    for s in S2: tube([(.86, s*.025, .86), (.86, s*.075, .88), (.86, s*.075, 1.30), (.86, s*.025, 1.32)], .014, 'vg', F_(8, 4), L=9)
    L0((.5, -1.4, 2.2, .8, .4), (.5, 1.4, 2.2, .8, .4))
    G.objet(N('verre_g_vtl')); lz(.075, .925, -.004, .004, .24, 2.18, 'toi_', 0, L=9)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; murs(); passdedans(); porte_(); vitrines(); gateaux(); etalages(); accessoires(); portes_()
tout(False); tout(True)
_u = {q for o in G.objs.values() for p in o for q in p if isinstance(q, str)}; [MAT.pop(k) for k in list(MAT) if k not in _u and len(_u) > 20]
VU = [n for n in G.objs if n.startswith(('verre', 'p_gvit', 'zz'))]
finition('galerie', sols={n: None for n in G.objs}, vu=VU, r_l=.05, clair=.16)

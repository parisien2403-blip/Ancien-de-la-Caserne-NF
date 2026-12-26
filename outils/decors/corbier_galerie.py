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
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; murs(); passdedans(); porte_()
tout(False); tout(True)
_u = {q for o in G.objs.values() for p in o for q in p if isinstance(q, str)}; [MAT.pop(k) for k in list(MAT) if k not in _u and len(_u) > 20]
VU = [n for n in G.objs if n.startswith(('verre', 'p_gvit', 'zz'))]
finition('galerie', sols={n: None for n in G.objs}, vu=VU, r_l=.05, clair=.16)

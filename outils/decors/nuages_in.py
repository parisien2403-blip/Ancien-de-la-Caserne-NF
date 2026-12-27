# (10.596) La grande salle de La Tête dans les Nuages : l'entrée en balcon, l'escalier et sa charpente verte, les hexagones de lumière au plafond noir, les bornes, les simulateurs, le palet, le piano géant, le manège, la fête foraine ; jeux et personnages inventés
#   python nuages_in.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0 (2,16 m plus haut que la salle), le fond à y = 31. b_inS (la salle), v_inL (ce qui brille), b_inM (le plateau tournant du manège, son axe à l'origine)
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime_in.py').read().split("\nMENU = (")[0])
_q = open(_d+'/nuages.py').read(); exec(_q[_q.index("for n, c, k in (('nbl'"):_q.rindex("# ---- la façade")])
W, P, H_, YM, ZE = 13., 31., 5.4, 31., 2.16
for n, c, k in (('mro', '#a3182a', {}), ('mr2', '#7d1020', {}), ('mbu', '#1f4fae', {}), ('mb5', '#173c8a', {}), ('mpa', '#4a3a3c', dict(refl=.14, rough=.45)), ('mp2', '#3c2f33', dict(refl=.14, rough=.45)), ('mp3', '#574548', dict(refl=.14, rough=.45)), ('mno', '#17171d', {}), ('mn2', '#22222b', {}), ('mgr', '#30303c', {}), ('mcl', '#e9ecf4', {}), ('mfo', '#c8202e', {}), ('mfb', '#fbf3e0', {}), ('mfj', '#f2b632', {}), ('mou', '#a8683a', {}), ('mlo', '#e8dfff', {}), ('mlb', '#9fc0ff', {}), ('mlr', '#e8707c', {}), ('msa', '#c9ccd4', {}), ('mve', '#e3eef2', dict(refl=.4, rough=.08))): mat(n, c, **k)
for n, c in dict(vli='#d9ccff', vbn='#fffdf6', vcy='#38e4f0', vma='#ff4fb0', vja='#ffd23c', vor='#ff8a2a', vve='#4ce070', vbu='#3f7cff', vvi='#9a5cff', vro='#ff3a48', vci='#7cc0ee', vnu='#eef6ff', vno='#14101e').items(): mat(n, c)
NEON = ('vcy', 'vma', 'vja', 'vve', 'vor', 'vvi', 'vbu', 'vro'); TON = ('nro', 'nbu', 'nve', 'nor', 'nvi', 'ntu', 'nro2', 'nja')
JEUX = ("L'ORAGE", 'CASSE-NUAGES', 'TURBO NUAGE', 'NINJA PLUME', 'BULLE & CO', 'GALAXIE 12', 'SERPENTIN', 'CHEVALIER', 'SUPER VENT', 'DRAGONNEAU')
ECR = []   # les écrans, animés dans le jeu : [x, y, z (milieu), cap, bascule, largeur, hauteur, numéro]
_B = dict(on=None)
def sur(n): G.objet(N(n))
def ecran(x, y, z, a, t, w, h, k): ECR.append([round(float(q), 3) for q in (x, y, z, a, t, w, h)]+[k])
def loc(x, y, a, u, v): return x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a)
def pan(pts, x0, x1, m, mc=None, ep=0):   # un profil (y, z) tiré de x0 à x1, ses deux joues
    n = len(pts); V = [(x, y, z) for x in (x0, x1) for y, z in pts]; G.add(V, [np.array([[i, (i+1) % n, n+(i+1) % n, n+i]]) for i in range(n)], m, L=9, ang=25); G.add(V, [np.arange(n)[::-1][None], (np.arange(n)+n)[None]], mc or m, L=9)
def neon_t(p, m, r=.014): sur('v_inL'); tube(p, r, m, F3(6, 5, 3), L=9); sur('b_inS')
def borne(x, y, a, k):   # la borne d'arcade : on joue du côté -y ; joues découpées et peintes, pupitre, écran penché, fronton allumé
    c, c2 = TON[k % 8], TON[(k*3+2) % 8]; J = [(.40, 0), (.40, 1.86), (-.30, 1.90), (-.34, 1.62), (-.05, 1.54), (-.10, 1.06), (-.44, .94), (-.44, .80), (-.30, .74), (-.30, 0)][::-1]
    with G.at(x, y, 0, rz=a):
        for s in S2: q = sorted((s*.335, s*.365)); pan(J, *q, 'mno', c)
        if not LOIN:
            for s in S2:   # la peinture des joues : un éclair, un rond, une vague
                X = s*.3665; D = lambda pts, m, e=0: G.add([(X+s*e, p[0], p[1]) for p in pts], [np.arange(len(pts))[::(1 if s > 0 else -1)][None]], m, L=9)
                D([(-.25, .15), (.10, .15), (.34, 1.75), (.05, 1.75)], c2, .001); D([(.12, .15), (.20, .15), (.38, 1.5), (.38, 1.75)], 'nbl', .001); D([(.02+.13*math.cos(t), 1.22+.13*math.sin(t)) for t in np.linspace(0, 2*pi, 14)[:-1]], 'nja' if c != 'nja' else 'nro', .002)
        pan([(.38, .02), (.38, 1.84), (-.24, 1.84), (-.24, 1.60), (.0, 1.55), (-.03, 1.06), (-.36, .955), (-.36, .80), (-.24, .74), (-.24, .02)][::-1], -.335, .335, 'mno')
        G.add([(-.335, -.40, .925), (.335, -.40, .925), (.335, -.05, 1.045), (-.335, -.05, 1.045)], [np.array([[0, 1, 2, 3]])], c, L=9); bx(-.335, .335, -.425, -.395, .80, .93, c, .008, 9)
        for s in ((-1, 1) if not LOIN else (1,)): zc = .965; lathe(s*.17-.05, -.28, zc, [(.028, 0), (.008, .008), (.008, .055)], 'nnr', 8, L=9); boule(s*.17-.05, -.28, zc+.07, .024, ('vro', 'vbu')[s > 0] if 0 else ('nro', 'nbu')[s > 0], nu=F3(10, 7, 5), nv=F3(7, 5, 3)); LOIN or [lathe(s*.17+.04+.045*(j % 2), -.30+.05*(j//2), zc+.008+.017*(j//2), [(.017, 0), (.015, .012), (0, .013)], ('nja', 'nro', 'nve', 'nbl')[j], 8, L=9) for j in range(4)]
        LOIN or (bx(-.20, .20, -.250, -.240, .22, .62, 'mgr', .004, 9), [bx(q-.05, q+.05, -.258, -.248, .44, .56, 'nn3', .003, 9) for q in (-.09, .09)], [bx(q-.008, q+.008, -.262, -.256, .47, .53, 'nro', .001, 9) for q in (-.09, .09)])
        G.add([(-.335, -.095, 1.052), (.335, -.095, 1.052), (.335, -.03, 1.56), (-.335, -.03, 1.56)], [np.array([[0, 1, 2, 3]])], 'nnr', L=9)
        sur('v_inL'); quad_(-.33, .33, -.327 if 0 else -.300, 1.655, 1.865, ('vja', 'vma', 'vcy', 'vor', 'vve', 'vvi')[k % 6]); quad_(-.315, .315, -.302, 1.67, 1.85, 'vno'); t = JEUX[k % 10]; LOIN or lettres(t, 0, -.304, 1.725, min(.105, .92/len(t)), .001, ('vja', 'vbn', 'vma', 'vcy')[k % 4], SAI); sur('b_inS')
    X, Y = loc(x, y, a, 0, -.078); ecran(X, Y, 1.305, a, .128, .56, .42, k % 8)
def voiture(x, y, a, k):   # le simulateur de course : le baquet, le volant, l'écran, les filets de lumière ; on regarde vers +y
    c = TON[k % 8]
    with G.at(x, y, 0, rz=a):
        pan([(-1.02, 0), (.95, 0), (.95, .16), (.30, .20), (-.95, .20), (-1.02, .12)], -.42, .42, 'mno'); bx(-.44, .44, -1.0, -.92, .03, .17, c, .01, 9)
        pan([(-.92, .20), (-.18, .20), (-.12, .42), (-.55, .38), (-.72, .52), (-.92, 1.18), (-1.02, 1.16), (-1.0, .30)], -.27, .27, c); boule(0, -.90, 1.17, .17, c, (1.1, .42, .7), nu=F3(12, 8, 5), nv=F3(8, 5, 3))
        for s in S2: pan([(-.90, .22), (-.16, .22), (-.14, .50), (-.52, .54), (-.80, 1.05), (-.98, 1.05), (-.98, .3)], *sorted((s*.25, s*.32)), 'mgr')
        LOIN or pan([(-.55, .385), (-.20, .425), (-.20, .435), (-.55, .395)], -.20, .20, 'nn3'); pan([(.18, 0), (.95, 0), (.95, 1.95), (.62, 1.95), (.50, .98), (.20, .84), (.18, .80)], -.40, .40, 'mno', c)
        G.add([(-.40, .488, 1.0), (.40, .488, 1.0), (.40, .610, 1.62), (-.40, .610, 1.62)], [np.array([[0, 1, 2, 3]])], 'nnr', L=9)
        with G.at(0, .16, .86, rx=-.45): lathe_y0(0, 0, 0, [(.17, 0), (.185, .015), (.17, .03), (.155, .015), (.17, 0)], 'nn2'); lathe_y0(0, -.01, 0, [(.05, 0), (0, .01)], c); [tube([(0, 0, 0), (.16*math.cos(t), 0, .16*math.sin(t))], .012, 'nm2', 5, L=9) for t in (.2, 2.94, -pi/2)]; tube([(0, 0, 0), (0, .16, 0)], .03, 'nn3', 6, L=9)
        lathe(.32, -.05, .50, [(.05, 0), (.03, .03), (.010, .05), (.010, .15)], 'nnr', 8, L=9); boule(.32, -.05, .67, .03, c, nu=7, nv=5); LOIN or [pan([(.10, .2), (.16, .34), (.18, .34), (.13, .2)], q-.035, q+.035, 'nme') for q in (-.09, .03, .13)]
        sur('v_inL'); G.add([(-.40, .612, 1.68), (.40, .612, 1.68), (.40, .600, 1.92), (-.40, .600, 1.92)], [np.array([[0, 1, 2, 3]])], NEON[(k+2) % 8], L=9); G.add([(-.38, .609, 1.70), (.38, .609, 1.70), (.38, .598, 1.90), (-.38, .598, 1.90)], [np.array([[0, 1, 2, 3]])], 'vno', L=9); LOIN or lettres('TURBO NUAGE', 0, .600, 1.765, .085, .001, 'vja', SAI)
        for s in S2: tube([(s*.43, .92, .10), (s*.43, -.95, .10)], .012, NEON[k % 8], F3(5, 4, 3), L=9); tube([(s*.41, .60, 1.0), (s*.41, .64, 1.9)], .011, NEON[k % 8], F3(5, 4, 3), L=9)
        sur('b_inS')
    X, Y = loc(x, y, a, 0, .545); ecran(X, Y, 1.32, a, .194, .72, .54, 8)
def moto(x, y, a, k):   # la moto qui penche : la roue de lumière, la selle, la bulle, l'écran devant
    c = TON[(k+1) % 8]
    with G.at(x, y, 0, rz=a):
        pan([(-.95, 0), (1.0, 0), (1.0, .10), (-.95, .10)], -.38, .38, 'mno'); pan([(.55, 0), (1.0, 0), (1.0, 1.9), (.80, 1.9), (.62, .95), (.55, .9)], -.38, .38, 'mno', c); G.add([(-.38, .628, 1.0), (.38, .628, 1.0), (.38, .75, 1.62), (-.38, .75, 1.62)], [np.array([[0, 1, 2, 3]])], 'nnr', L=9)
        lisr([(0, -.72, .62), (0, -.35, .66), (0, .02, .72), (0, .30, .82)], [.05, .13, .16, .11], c, F3(12, 8, 5), F3(5, 3, 2)); boule(0, -.42, .74, .15, 'nnr', (.85, 1.9, .42), nu=F3(12, 8, 5), nv=F3(8, 5, 3)); lisr([(0, -.70, .66), (0, -.92, .84)], [.07, .03], c, 7, 2); pan([(.26, .82), (.40, .86), (.36, 1.12), (.33, 1.12)], -.13, .13, 'mve')
        for yy in (-.60, .32): nappe([[(X, yy+.30*math.cos(t), .40+.30*math.sin(t)) for t in np.linspace(0, 2*pi, F3(25, 15, 9))] for X in (-.06, .06)], 'nnr', vers='dehors', L=9); [G.add([(s*.055, yy+.30*math.cos(t), .40+.30*math.sin(t)) for t in np.linspace(0, 2*pi, F3(25, 15, 9))[:-1]], [np.arange(F3(24, 14, 8))[::(1 if s > 0 else -1)][None]], 'nn2', L=9) for s in S2]
        tube([(-.27, .20, .98), (0, .27, .95), (.27, .20, .98)], .016, 'nnr', 6, L=9); [tube([(s*.10, -.12, .30), (s*.24, -.12, .30)], .018, 'nme', 5, L=9) for s in S2]; tube([(0, -.15, .1), (0, -.15, .6)], .05, 'nm2', 7, L=9)
        sur('v_inL')
        for yy in (-.60, .32):
            for s in S2:
                nappe([[(s*.063, yy+r*math.cos(t), .40+r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(25, 15, 9))] for r in (.255, .225)], NEON[k % 8], double=True, L=9); LOIN or [G.add([(s*.062, yy+.21*math.cos(t-.09), .40+.21*math.sin(t-.09)), (s*.062, yy+.21*math.cos(t+.09), .40+.21*math.sin(t+.09)), (s*.062, yy+.05*math.cos(t), .40+.05*math.sin(t))], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], NEON[(k+3) % 8], L=9) for t in AFR(6)*pi/3]
        G.add([(-.37, .748, 1.66), (.37, .748, 1.66), (.37, .778, 1.88), (-.37, .778, 1.88)], [np.array([[0, 1, 2, 3]])], NEON[(k+1) % 8], L=9); LOIN or lettres('MOTO ÉCLAIR', 0, .742, 1.735, .08, .001, 'vno', SAI); sur('b_inS')
    with G.at(x, y, 0, rz=a+pi):   # le dos : l'affiche peinte du jeu
        bx(-.35, .35, -1.022, -1.0, .30, 1.82, 'nme', .006, 9); quad_(-.32, .32, -1.024, .33, 1.79, NEON[(k+4) % 8].replace('v', 'n', 1) if NEON[(k+4) % 8].replace('v', 'n', 1) in MAT else c)
        if not LOIN: nuage(0, 1.22, .50, -1.028, 'nbl', 0); [boule(s*.06, -1.030, 1.25, .020, 'nnr', (.8, .2, 1.2), nu=8, nv=5) for s in S2]; trait([(-.07, 1.17), (0, 1.14), (.07, 1.17)], .008, -1.032, 'nnr'); [quad_(-.32, .32, -1.026, q, q+.035, 'nnr') for q in (.46, .54, .60)]; lettres('MOTO', 0, -1.028, .84, .15, .001, 'nbl', SAI); lettres('ÉCLAIR', 0, -1.028, .67, .13, .001, 'nja', SAI)
    X, Y = loc(x, y, a, 0, .680); ecran(X, Y, 1.32, a, .194, .68, .52, 8)
def distributeur(x, y, a, k):   # les boissons : la grande façade allumée, les boutons, la trappe
    c = ('nro', 'nbu')[k % 2]
    with G.at(x, y, 0, rz=a):
        bx(-.46, .46, -.38, .38, .04, 1.90, c, .02, 9); bx(-.44, .44, -.36, .36, 0, .04, 'nnr', .004, 9); bx(-.40, .10, -.40, -.375, .16, .38, 'nn2', .008, 9); [bx(.20, .36, -.395, -.378, 1.42-i*.085, 1.48-i*.085, ('nor', 'nja', 'nve', 'nro2', 'ntu', 'nbl')[i], .006, 9) for i in range(6)]; bx(.24, .32, -.392, -.378, .74, .86, 'nme', .004, 9)
        sur('v_inL'); quad_(-.40, .12, -.384, .50, 1.80, (NEON[3], NEON[1])[k % 2]); sur('b_inS')
        if not LOIN: nuage(-.14, 1.42, .40, -.388, 'nbl', 0); lettres(('NUAGE', 'PSCHITT')[k % 2], -.14, -.394, 1.35, (.10, .078)[k % 2], .001, 'nnr', SAI); [lathe(-.27+.26*i, -.42, .62, [(.052, 0), (.056, .01), (.056, .17), (.046, .19), (0, .19)], ('nro', 'nve')[i], 12, L=9) for i in range(2)]
def photomaton(x, y, a):   # la cabine photo : le rideau, les bandes de portraits (des nuages), l'enseigne allumée
    with G.at(x, y, 0, rz=a):
        bx(-.95, .95, -.42, .42, 1.92, 2.16, 'nbl', .02, 9); bx(-.95, .95, -.42, .42, 0, .08, 'nme', .01, 9); bx(.10, .95, -.42, .42, .08, 1.92, 'nbl', .015, 9); bx(-.95, -.88, -.42, .42, .08, 1.92, 'nbl', .01, 9); bx(-.95, .10, .38, .42, .08, 1.92, 'nb2', .004, 9); lathe(-.40, .05, .08, [(.05, 0), (.05, .42), (.17, .44), (.17, .49), (0, .50)], 'nn2', F3(16, 10, 6), L=9)
        nappe([[(-.88+.62*u, -.36+.035*math.sin(u*32), z) for u in np.linspace(0, 1, F3(41, 21, 9))] for z in (.42, 1.90)], 'nor', double=True, L=9); tube([(-.92, -.36, 1.90), (.10, -.36, 1.90)], .012, 'nme', 5, L=9)
        for i in range(3):
            bx(.20+i*.23, .36+i*.23, -.430, -.42, .72, 1.52, 'nnr', .002, 9)
            if not LOIN: [(quad_(.215+i*.23, .345+i*.23, -.432, .74+j*.195, .915+j*.195, ('ntu', 'nro2', 'nja', 'nve')[(i+j) % 4]), nuage(.28+i*.23, .825+j*.195, .11, -.434, 'nbl', 0)) for j in range(4)]
        bx(.42, .64, -.435, -.42, .40, .60, 'nn2', .006, 9); sur('v_inL'); quad_(-.92, .92, -.424, 1.95, 2.13, 'vbn'); lettres('PHOTO-NUAGE', 0, -.428, 1.985, .12, .001, 'vro', SAN); sur('b_inS')
def grande_borne(x, y, a):   # la grosse borne à quatre joueurs : le donjon des nuages
    with G.at(x, y, 0, rz=a):
        pan([(-.55, 0), (.75, 0), (.75, 2.45), (.10, 2.45), (.16, 1.12), (-.55, 1.0)], -1.1, 1.1, 'mno', 'nvi'); G.add([(-1.12, -.62, .98), (1.12, -.62, .98), (1.12, .16, 1.13), (-1.12, .16, 1.13)], [np.array([[0, 1, 2, 3]])], 'nn2', L=9); bx(-1.12, 1.12, -.64, -.56, .84, .985, 'nvi', .01, 9)
        for i in range(4):
            X = -.81+i*.54; m = ('nro', 'nbu', 'nve', 'nja')[i]; bx(X-.20, X+.20, -.60, -.53, .06, .80, 'mgr', .01, 9); bx(X-.12, X+.12, -.615, -.59, .42, .66, m, .006, 9); lathe(X-.08, -.32, 1.035, [(.03, 0), (.009, .01), (.009, .06)], 'nnr', 8, L=9); boule(X-.08, -.32, 1.115, .028, m, nu=8, nv=5); LOIN or [lathe(X+.06+.055*q, -.30, 1.045, [(.02, 0), (.018, .014), (0, .015)], m, 8, L=9) for q in (0, 1, 2)]
        bx(-1.02, 1.02, .05, .14, 1.22, 2.28, 'nnr', .02, 9)
        for s in S2: lathe(s*1.22, .45, 0, [(.20, 0), (.20, 2.35), (.24, 2.40), (.24, 2.55), (.16, 2.55)], 'nn3', F3(12, 8, 6), L=9); lathe(s*1.22, .45, 2.55, [(.24, 0), (.02, .55), (0, .56)], 'nvi', F3(12, 8, 6), L=9)
        sur('v_inL'); [tube([(-1.08+i*.54, -.62, .05), (-1.08+i*.54, -.62, .82)], .014, 'vma', F3(6, 4, 3), L=9) for i in range(5)]; quad_(-1.0, 1.0, .085, 2.48, 2.95, 'vvi'); quad_(-.96, .96, .082, 2.52, 2.91, 'vno'); lettres('LE DONJON', 0, .078, 2.72, .15, .001, 'vja', SAI); LOIN or lettres('DES NUAGES', 0, .078, 2.56, .11, .001, 'vcy', SAI); sur('b_inS'); bx(-1.03, 1.03, .09, .30, 2.45, 2.98, 'mno', .02, 9)
    X, Y = loc(x, y, a, 0, .046); ecran(X, Y, 1.75, a, 0, 1.86, .96, 9)
def palet(x, y, a):   # la table de palet sur coussin d'air
    with G.at(x, y, 0, rz=a):
        for s in S2: [pan([(-.10, 0), (.10, 0), (.16, .62), (-.16, .62)], s*.80-.09, s*.80+.09, 'mcl')]
        bx(-1.22, 1.22, -.66, .66, .60, .80, 'nbu', .03, 9); bx(-1.16, 1.16, -.60, .60, .795, .805, 'mcl', .002, 9)
        for s in S2: bx(-1.24, 1.24, *sorted((s*.60, s*.68)), .78, .87, 'nn2', .01, 9); bx(*sorted((s*1.16, s*1.24)), -.68, -.17, .78, .87, 'nn2', .01, 9); bx(*sorted((s*1.16, s*1.24)), .17, .68, .78, .87, 'nn2', .01, 9); lathe(s*.72, .06*s, .806, [(.065, 0), (.065, .02), (.030, .03), (.026, .07), (0, .08)], ('nro', 'nve')[s > 0], F3(14, 9, 6), L=9)
        lathe(.12, .16, .806, [(.045, 0), (.045, .012), (0, .013)], 'nro2', F3(14, 9, 6), L=9); nappe([[(q*math.cos(t), q*math.sin(t), .8065) for t in np.linspace(0, 2*pi, F3(25, 15, 9))] for q in (.24, .215)], 'nro', vers=(0, 0, 1), L=9); bx(-.010, .010, -.6, .6, .805, .8065, 'nro', .0005, 9)
        LOIN or [lettres('NUAGE HOCKEY', 0, -.662, .655, .10, .001, 'nja', SAI)]
        for s in S2: tube([(s*.45, .66, .8), (s*.45, .60, 1.55), (s*.45, .0, 1.72)], .022, 'nn2', 6, L=9)
        bx(-.50, .50, -.06, .06, 1.62, 1.86, 'nn2', .02, 9); sur('v_inL'); [tube([(-1.2, s*.685, .74), (1.2, s*.685, .74)], .012, 'vcy', F3(6, 4, 3), L=9) for s in S2]; lettres('3 : 2', 0, -.064, 1.68, .13, .001, 'vro', SAN); sur('b_inS')
def babyfoot(x, y, a):
    with G.at(x, y, 0, rz=a):
        [pan([(-.05, 0), (.05, 0), (.06, .62), (-.06, .62)], s*.58-.05, s*.58+.05, 'nn2') for s in S2 for _ in (0,)]; [tube([(s*.6, q*.32, 0), (s*.6, q*.32, .65)], .04, 'nn2', F3(7, 5, 4), L=9) for s in S2 for q in S2]
        for s in S2: bx(-.72, .72, *sorted((s*.36, s*.41)), .60, .92, 'mou', .012, 9); bx(*sorted((s*.67, s*.72)), -.40, .40, .60, .92, 'mou', .012, 9)
        bx(-.67, .67, -.36, .36, .74, .76, 'nve', .002, 9); LOIN or (bx(-.005, .005, -.36, .36, .76, .762, 'nbl', .0005, 9), nappe([[(q*math.cos(t), q*math.sin(t), .7615) for t in np.linspace(0, 2*pi, 17)] for q in (.11, .10)], 'nbl', vers=(0, 0, 1), L=9))
        for i, (n, m) in enumerate(((1, 'nro'), (2, 'nro'), (3, 'nbu'), (5, 'nro'), (5, 'nbu'), (3, 'nro'), (2, 'nbu'), (1, 'nbu'))):
            X = -.56+i*.16; s = 1 if m == 'nro' else -1; tube([(X, -.60, .88), (X, .60, .88)], .008, 'nme', F3(6, 4, 3), L=9); lathe_y0(X, -s*.60, .88, [(.022, -.05), (.022, .05)], 'nnr') if not LOIN else 0
            for j in range(n if not LOIN else 0): Y = (j-(n-1)/2)*(.60/max(n, 2)); bx(X-.016, X+.016, Y-.024, Y+.024, .79, .905, m, .006, 9); boule(X, Y, .925, .020, 'npa', nu=6, nv=4)
def flipper_(x, y, a, k):   # le flipper : on joue côté -y
    c = ('nro', 'nvi', 'nor')[k % 3]
    with G.at(x, y, 0, rz=a):
        [tube([(s*.25, q, 0), (s*.25, q, .60)], .022, 'nme', F3(7, 5, 3), L=9) for s in S2 for q in (-.55, .55)]; pan([(-.62, .60), (.62, .72), (.62, 1.04), (-.62, .90)], -.30, .30, 'mno', c); pan([(.44, .95), (.70, .95), (.70, 1.88), (.50, 1.88)], -.33, .33, 'mno', c)
        G.add([(-.27, -.58, .912), (.27, -.58, .912), (.27, .44, 1.028), (-.27, .44, 1.028)], [np.array([[0, 1, 2, 3]])], ('nb4', 'nv3', 'nv2')[k % 3], L=9); f = lambda v: .914+(v+.58)*.1137
        for q in range(3): lathe(-.10+.10*q, .10+.12*(q % 2), f(.12), [(.034, 0), (.03, .03), (.046, .045), (0, .055)], ('nja', 'nro', 'nbl')[q], F3(10, 7, 5), L=9)
        LOIN or [tube([(s*.14, -.36, f(-.36)+.02), (s*.03, -.42, f(-.42)+.02)], .012, 'nro', 6, L=9) for s in S2]; LOIN or lisr([(.22, .3, f(.3)+.02), (.10, .40, f(.4)+.04), (-.15, .38, f(.38)+.04), (-.22, .1, f(.1)+.02)], .009, 'nme', 5, 4); bx(-.30, .30, -.64, -.60, .62, .93, 'nme', .006, 9); LOIN or boule(.20, -.40, f(-.40)+.016, .014, 'nme', nu=7, nv=5)
        G.add([(-.29, .447, 1.12), (.29, .447, 1.12), (.29, .492, 1.84), (-.29, .492, 1.84)], [np.array([[0, 1, 2, 3]])], 'nnr', L=9); sur('v_inL')
        [boule(X, V, f(V)+.004, .013, NEON[(q+k) % 8], (1, 1, .5), nu=6, nv=4) for q, (X, V) in enumerate(((-.2, -.2), (.18, -.15), (-.15, .3), (.12, .32), (0, -.1), (0, -.28), (-.2, .05), (.21, .1)))] if not LOIN else 0; t = ('COMÈTE', 'CYCLONE', 'SOLEIL')[k % 3]; q = lambda z: .447+(z-1.12)*.0625-.004; quad_(-.28, .28, q(1.5), 1.52, 1.82, NEON[(k*2+1) % 8]); LOIN or lettres(t, 0, q(1.5)-.003, 1.61, .11, .001, 'vno', SAI); sur('b_inS')
    X, Y = loc(x, y, a, 0, .447); ecran(X, Y, 1.30, a, .06, .50, .26, 7)
def peluche(x, y, z, r, k):   # une petite peluche ronde : deux oreilles, deux yeux
    m = ('nro2', 'nja', 'nbu', 'nve', 'nbl', 'nor', 'nvi')[k % 7]; boule(x, y, z+r, r, m, (1, .95, .95), nu=F3(9, 6, 5), nv=F3(6, 4, 3))
    if LOIN: return
    [boule(x+s*r*.62, y, z+r*1.72, r*.38, m, nu=6, nv=4) for s in S2]; [boule(x+s*r*.34, y-r*.88, z+r*1.18, r*.13, 'nnr', nu=5, nv=3) for s in S2]
def pince(x, y, a, k):   # la machine à peluches
    c = ('nro2', 'ntu', 'nja')[k % 3]
    with G.at(x, y, 0, rz=a):
        bx(-.45, .45, -.42, .42, 0, .82, c, .03, 9); bx(-.45, .45, -.42, .42, 1.92, 2.16, c, .03, 9); [bx(*sorted((s*.41, s*.45)), *sorted((q*.38, q*.42)), .82, 1.92, 'nme', .006, 9) for s in S2 for q in S2]; bx(-.30, .05, -.435, -.415, .18, .56, 'nn2', .006, 9); pan([(-.56, .82), (-.42, .74), (-.42, .92), (-.56, .87)], -.40, .40, 'nn2'); lathe(-.15, -.50, .87, [(.02, 0), (.007, .01), (.007, .08)], 'nnr', 7, L=9); boule(-.15, -.50, .97, .024, 'nro', nu=7, nv=5); lathe(.18, -.50, .87, [(.035, 0), (.03, .02), (0, .022)], 'nve', 9, L=9)
        quad_(-.41, .41, .405, .84, 1.92, 'mcl'); R = np.random.default_rng(k+20); [peluche(-.30+.60*R.random(), -.28+.56*R.random(), .82+.12*R.random(), .085+.03*R.random(), i+k) for i in range(F3(16, 10, 6))]
        bx(-.40, .40, -.02, .02, 1.84, 1.88, 'nm2', .004, 9); tube([(.08, 0, 1.86), (.08, 0, 1.52)], .010, 'nme', 5, L=9); [lisr([(.08, 0, 1.52), (.08+.10*math.cos(t), .10*math.sin(t), 1.46), (.08+.05*math.cos(t), .05*math.sin(t), 1.32)], .009, 'nme', 5, 3) for t in AFR(3)*2*pi/3+.5]
        sur('v_inL'); quad_(-.42, .42, -.425, 1.96, 2.12, 'vbn'); LOIN or lettres('LA PINCE', 0, -.428, 2.00, .10, .001, 'vma', SAI); [tube([(s*.43, -.425, .84), (s*.43, -.425, 1.9)], .010, NEON[(k*2) % 8], F3(5, 4, 3), L=9) for s in S2]; sur('b_inS')
def panier(x, y, a, k):   # le jeu de paniers : le plan incliné, le filet, le panneau
    with G.at(x, y, 0, rz=a):
        pan([(-1.0, 0), (1.1, 0), (1.1, .95), (-1.0, .62)], -.48, .48, 'nn2', 'nbu'); [tube([(s*.46, -.95, .62), (s*.46, 1.08, 2.0), (s*.46, 1.08, 2.75)], .02, 'nme', 6, L=9) for s in S2]; bx(-.48, .48, 1.05, 1.10, 1.9, 2.75, 'nbl', .01, 9); LOIN or [bx(*q, 1.044, 1.05, *z, 'nro', .001, 9) for q, z in (((-.18, .18), (2.42, 2.45)), ((-.18, .18), (2.15, 2.18)), ((-.18, -.15), (2.15, 2.45)), ((.15, .18), (2.15, 2.45)))]
        tube([(.17*math.cos(t), .86+.17*math.sin(t), 2.12) for t in np.linspace(0, 2*pi, F3(21, 13, 8))], .012, 'nor', 6, L=9); LOIN or [tube([(.17*math.cos(t), .86+.17*math.sin(t), 2.12), (.10*math.cos(t+.3), .86+.10*math.sin(t+.3), 1.86)], .004, 'nbl', 3, L=9) for t in AFR(10)*pi/5]
        for q, (X, Y) in enumerate(((-.2, -.7), (.1, -.72), (.3, -.55), (-.05, -.45))): boule(X, Y, .62+(Y+1)*.157+.115, .115, 'nor', nu=F3(12, 8, 6), nv=F3(8, 5, 4))
        sur('v_inL'); quad_(-.42, .42, 1.04, 2.52, 2.72, 'vno'); lettres(('48', '36')[k % 2], 0, 1.036, 2.54, .15, .001, 'vro', SAN); [tube([(s*.485, -.98, .60), (s*.485, 1.08, .92)], .011, 'vor', F3(5, 4, 3), L=9) for s in S2]; sur('b_inS')
def taupes(x, y, a):   # le jeu des taupes ; les taupes sortent toutes seules dans le jeu
    with G.at(x, y, 0, rz=a):
        pan([(-.55, 0), (.55, 0), (.55, .98), (-.55, .78)], -.62, .62, 'nve', 'nv3'); pan([(.40, .9), (.58, .9), (.58, 1.95), (.46, 1.95)], -.62, .62, 'nor', 'nro'); G.add([(-.60, -.53, .788), (.60, -.53, .788), (.60, .42, .960), (-.60, .42, .960)], [np.array([[0, 1, 2, 3]])], 'nv4', L=9)
        for i in range(5): X, Y = ((-.36, -.28), (0, -.28), (.36, -.28), (-.18, .10), (.18, .10))[i]; z = .79+(Y+.53)*.181; lathe(X, Y, z-.005, [(.125, 0), (.12, .025), (.10, .03), (.095, .01), (0, .008)], 'nnr', F3(16, 10, 7), L=9)
        tube([(.52, -.50, .80), (.40, -.30, .92)], .014, 'mou', 6, L=9); lathe(.385, -.27, .88, [(.045, 0), (.05, .02), (.05, .11), (.045, .13), (0, .13)], 'nro', F3(12, 8, 6), L=9)
        sur('v_inL'); G.add([(-.57, .425, 1.45), (.57, .425, 1.45), (.57, .452, 1.90), (-.57, .452, 1.90)], [np.array([[0, 1, 2, 3]])], 'vja', L=9); lettres('TAPE-TAUPES', 0, .428, 1.60, .125, .001, 'vno', SAI); sur('b_inS')
def piano(x, y):   # le piano géant : on marche dessus et il joue ; quinze touches blanches, dix noires
    n, l, w = 15, .42, 1.9; X0 = x-n*l/2; bx(X0-.12, X0+n*l+.12, y-w/2-.12, y+w/2+.12, 0, .02, 'nnr', .006, 9)
    for i in range(n): bx(X0+i*l+.008, X0+(i+1)*l-.008, y-w/2, y+w/2, .02, .035, 'nbl', .004, .8)
    for i in range(n-1):
        if i % 7 not in (2, 6): bx(X0+(i+1)*l-.12, X0+(i+1)*l+.12, y-w/2+.78, y+w/2, .035, .045, 'nnr', .004, 9)
    neon_t([(X0-.13, y-w/2-.13, .02), (X0+n*l+.13, y-w/2-.13, .02), (X0+n*l+.13, y+w/2+.13, .02), (X0-.13, y+w/2+.13, .02), (X0-.13, y-w/2-.13, .02)], 'vma', .016)
MAN = (7.6, 23.4)   # le manège
def manege():
    x, y = MAN; lathe(x, y, 0, [(2.72, 0), (2.72, .26), (2.66, .30), (2.55, .30)], 'nro', F3(48, 28, 16), L=9)
    for i in range(F3(24, 24, 12)): t = i*2*pi/F3(24, 24, 12); r = 2.725; X, Y = x+r*math.sin(t), y-r*math.cos(t); G.st or None; LOIN or boule(X, Y, .14, .05, ('nbl', 'mfj')[i % 2], (1, 1, 1), nu=6, nv=4)
    sur('b_inM')
    for i in range(16): t0, t1 = i*pi/8, (i+1)*pi/8; T = np.linspace(t0, t1, F3(4, 3, 2)); nappe([[(r*math.cos(t), r*math.sin(t), .31) for t in T] for r in (.4, 1.5, 2.6)], ('mcl', 'mlb')[i % 2], vers=(0, 0, 1), L=9)
    nappe([[(2.6*math.cos(t), 2.6*math.sin(t), z) for t in np.linspace(0, 2*pi, F3(49, 29, 17))] for z in (.22, .31)], 'mfj', vers='dehors', L=9)
    lathe(0, 0, .31, [(.52, 0), (.52, .10), (.44, .14), (.44, 2.35), (.52, 2.40), (.52, 2.62)], 'mcl', F3(16, 10, 8), L=9)
    for i in range(8):   # les panneaux du fronton : rouges, étoilés, bordés d'or
        t = i*pi/4; r = 2.42; w = r*math.tan(pi/8)
        with G.at(r*math.sin(t), -r*math.cos(t), 0, rz=t):
            n = F3(11, 7, 4); top = lambda u: 3.18+.20*math.cos(u*pi/2)**.7; nappe([[(u*w, q, 2.58) for u in np.linspace(-1, 1, n)], [(u*w, q, top(u)) for u in np.linspace(-1, 1, n)]] if (q := 0) == 0 else 0, 'nro', vers=(0, -1, 0), L=9); nappe([[(u*w, .05, 2.58) for u in np.linspace(-1, 1, n)], [(u*w, .05, top(u)) for u in np.linspace(-1, 1, n)]], 'mr2', vers=(0, 1, 0), L=9); tube([(u*w, 0, top(u)) for u in np.linspace(-1, 1, n)], .03, 'mfj', 5, L=9); tube([(-w, 0, 2.58), (w, 0, 2.58)], .03, 'mfj', 5, L=9)
            if not LOIN: nuage(0, 2.88, .60, -.006, 'nbl'); trait([(-.10, 2.80), (0, 2.75), (.10, 2.80)], .010, -.016, 'nr2'); [ovale(s*.09, 2.90, .022, .035, -.016, 'nnr', n=(9, 7, 5)) for s in S2]; [plat_([(s*.62+.07*(1 if j % 2 == 0 else .42)*math.sin(j*pi/5), 2.80+.07*(1 if j % 2 == 0 else .42)*math.cos(j*pi/5)) for j in range(10)][::-1], -.006, 'nja') for s in S2]
    nappe([[(r*math.cos(t), r*math.sin(t), z) for t in np.linspace(0, 2*pi, F3(33, 17, 9))] for r, z in ((2.62, 3.16), (1.4, 3.55), (.05, 3.75))], 'nro', vers=(0, 0, 1), L=9); nappe([[(r*math.cos(t), r*math.sin(t), 2.62) for t in np.linspace(0, 2*pi, F3(33, 17, 9))] for r in (2.5, .5)], 'mcl', vers=(0, 0, -1), L=9)
    for i in range(6): t = i*pi/3; X, Y = 1.72*math.sin(t), -1.72*math.cos(t); lisr([(X, Y, .31), (X, Y, 1.4), (X, Y, 2.62)], .022, 'mfj', F3(8, 6, 4), 1)
    sur('v_inM'); [boule(2.46*math.sin(t), -2.46*math.cos(t), z, .042, ('vcy', 'vbn')[i % 2], nu=F3(7, 5, 4), nv=F3(5, 3, 2)) for z in (2.56, 3.22) for i, t in enumerate(AFR(F3(56, 40, 20))*2*pi/F3(56, 40, 20))]; [tube([(.50*math.cos(t), .50*math.sin(t), z) for t in np.linspace(0, 2*pi, F3(25, 15, 9))], .016, m, 5, L=9) for z, m in ((.8, 'vma'), (1.4, 'vcy'), (2.0, 'vma'))]
    sur('b_inS'); neon_t([(x+2.76*math.cos(t), y+2.76*math.sin(t), .03) for t in np.linspace(0, 2*pi, F3(49, 29, 17))], 'vbu', .02)
_c = open(_d+'/carrousel.py').read(); exec(_c[_c.index("def cheval(k):"):_c.index("modele('chevalA'")].replace("'x'", "CORPS")); CORPS = 'mcl'
def petit_cheval(k):   # le cheval blanc, sa crinière de couleur, sa selle ; il regarde vers -y, l'origine au milieu du corps
    c, m = (('nro2', 'ntu'), ('ntu', 'nro2'), ('mfj', 'nvi'))[k]; cheval(k)(); P = G.piedsK
    for (a, b, c_, d), s in zip(P, (1, -1, 1, -1)): boule(s*.105, d[0], d[1], .052, 'mfj', nu=8, nv=5)
    for i in range(F3(11, 8, 5)):
        t = i/(F3(11, 8, 5)-1); y, z = -.44-.12*t, .33+.42*t; y0 = np.interp(z, [.25, .45, .62, .75], [-.36, -.49, -.525, -.555])
        for s in S2: lisr([(s*.012, y0, z), (s*.09, y0+.06, z-.03), (s*.12, y0+.09, z-.14), (s*.10, y0+.14, z-.22)], [.030, .036, .028, .006], c, F3(6, 5, 3), F3(4, 3, 1))
    for i in range(F3(7, 5, 3)): a = i*.95; lisr([(0, .58, .12), (.03*math.cos(a), .74, .12), (.07*math.cos(a), .86, -.08), (.05*math.cos(a+1), .90, -.42)], [.035, .042, .038, .006], c, F3(6, 5, 3), F3(4, 3, 1))
    boule(0, -.02, .165, .19, m, (1.0, 1.25, .42), nu=F3(14, 9, 6), nv=F3(8, 6, 4)); lisr([(-.10, .20, .20), (0, .24, .27), (.10, .20, .20)], .035, m, 6, 3); boule(0, -.16, .24, .05, m, nu=7, nv=5); lisr([(math.sin(t)*.215, -.30, .02+math.cos(t)*.215) for t in np.linspace(0, 2*pi, 11)], .020, m, 5, 2)
    for s in S2: tube([(s*.20, -.02, .12), (s*.24, -.06, -.22)], .012, 'nch', 4, L=9); boule(s*.078, -.715, .607, .022, 'nnr', nu=7, nv=5); lisr([(s*.05, -.93, .36), (s*.10, -.66, .42), (s*.10, -.30, .26)], .010, m, 4, 3)
    lisr([(s*.085*q, -.80+.02*q, .44+.03*q) for s, q in ((-1, 1), (0, 0), (1, 1))], .012, m, 4, 2); lisr([(0, 0, -.75), (0, 0, .2), (0, 0, 1.55)], .024, 'mfj', F3(8, 6, 4), 1)
def treillis(p, q, l, m='nv3', n=6, axe='x'):   # une poutre de fer : deux semelles, des croisillons
    p, q = np.array(p, float), np.array(q, float); u = np.array([0, 0, l]) if axe == 'x' else np.array([l, 0, 0]); k = n if not LOIN else 2
    for s in (0, 1): tube([p+u*s, q+u*s], .035, m, F3(5, 4, 3), L=9)
    for i in range(k): a, b = p+(q-p)*i/k, p+(q-p)*(i+1)/k; tube([a, b+u], .016, m, F3(4, 3, 3), L=9); tube([a+u, b], .016, m, F3(4, 3, 3), L=9)
def pylone(x, y, z0, z1, l=.34, m='nv3'):   # un pied de tour Eiffel, vert
    k = max(2, int((z1-z0)/.55)) if not LOIN else 2
    for a in S2:
        for b in S2: tube([(x+a*l*.62, y+b*l*.62, z0), (x+a*l*.5, y+b*l*.5, z1)], .030, m, F3(5, 4, 3), L=9)
    for i in range(k):
        za, zb = z0+(z1-z0)*i/k, z0+(z1-z0)*(i+1)/k; f = lambda z: l*(.62-.12*(z-z0)/(z1-z0))
        for a, b in (((-1, -1), (1, -1)), ((1, -1), (1, 1)), ((1, 1), (-1, 1)), ((-1, 1), (-1, -1))): P0 = [(x+c[0]*f(z), y+c[1]*f(z), z) for c, z in ((a, za), (b, zb), (b, za), (a, zb))]; tube(P0[:2], .012, m, 3, L=9); tube(P0[2:], .012, m, 3, L=9); tube([P0[0], P0[2]], .014, m, 3, L=9)
def coque():
    # les sols : l'allée de lames sombres, la moquette rouge, la moquette bleue, leurs nuages
    def tapis(x0, x1, y0, y1, m, m2): nx, ny = max(1, int((x1-x0)/1.0)), max(1, int((y1-y0)/1.0)); nappe([[(x, y, .002) for x in np.linspace(x0, x1, nx+1)] for y in np.linspace(y0, y1, ny+1)], m, vers=(0, 0, 1), L=9)
    tapis(-13, -2, 7, 18.6, 'mro', 'mr2'); tapis(2, 13, 7, 31, 'mbu', 'mb5'); tapis(-13, -2, 18.6, 31, 'mb5', 'mbu')
    l = .20 if not LOIN else 1.
    for i in range(int(4/l)):
        x = -2+i*l; y = 3.4-(i*.7 % 1.4)
        while y < 31: b = min(31, y+1.4); y < b and carreau(x, x+l, max(3.4, y), b, .003, ('mpa', 'mp2', 'mpa', 'mp3')[(i*7+int(y*3)) % 4]); y += 1.4
    [bx(*sorted((s*1.98, s*2.03)), 7, 31, 0, .008, 'nme', .002, 9) for s in S2]
    def motif(cx, cy, w, m):   # un nuage souriant tissé dans la moquette
        with G.at(cx, cy, .004, rx=-pi/2): nuage(0, 0, w, 0, m); nuage(0, 0, w*.90, -.001, 'mro' if m == 'mlr' else 'mbu'); trait([(-.17*w, -.10*w), (0, -.19*w), (.17*w, -.10*w)], .02*w, -.003, m); [ovale(s*.12*w, .10*w, .03*w, .05*w, -.003, m, n=(9, 7, 5)) for s in S2]
    LOIN or ([motif(x, y, .95, 'mlr') for x, y in ((-3.4, 9.0), (-9.7, 8.2), (-9.7, 11.2), (-9.7, 14.2), (-3.4, 12.4), (-3.4, 16.0), (-8.2, 17.5))], [motif(x, y, .95, 'mlb') for x, y in ((3.2, 8.4), (3.2, 12.0), (3.2, 15.6), (9.4, 17.6), (3.4, 20.2), (3.4, 26.8), (11.4, 27.6), (-3.3, 24.8), (-11.0, 25.0), (-3.4, 19.6), (12.0, 20.0))])
    # les murs : violet nuit, le bas noir, un liseré ; le plafond noir et ses gaines
    for s in S2:
        nappe([[(s*W, y, z) for y in np.linspace(7, P, 13)] for z in np.linspace(0, H_, 7)], 'nv2', vers=(-s, 0, 0), L=9); boite_m('y', s*W, -s, 7, P, 0, .05, 0, .95, 'mno', .006, 1.2); nappe([[(x, 7, z) for x in np.linspace(*sorted((s*4.2, s*W)), 6)] for z in np.linspace(0, H_, 7)], 'nv2', vers=(0, 1, 0), L=9)
    nappe([[(x, P, z) for x in np.linspace(-W, W, 17)] for z in np.linspace(0, H_, 7)], 'nv2', vers=(0, -1, 0), L=9); nappe([[(x, y, H_) for x in np.linspace(-W, W, 14)] for y in np.linspace(0, P, 16)], 'mno', vers=(0, 0, -1), L=9)
    [tube([(x, 7, 5.12), (x, P, 5.12)], .17, 'mgr', F3(10, 7, 5), L=2.5 if not LOIN else 9) for x in (-10.9, 10.9)]; [bx(-W, W, y-.06, y+.06, 5.22, 5.36, 'mn2', .01, 2) for y in (10, 16, 22, 28)]
    if not LOIN:   # de grands nuages peints sur les murs
        for s in S2:
            with G.at(s*W, 0, 0, rz=-s*pi/2):
                for y, z, w in ((9.4, 3.8, 1.7), (12.6, 4.1, 1.3), (16.2, 3.7, 1.9), (20.4, 4.0, 1.6), (25.4, 3.8, 1.8)): x = -y if s > 0 else y; nuage(x, z, w, -.004, 'nvi'); nuage(x, z, w*.88, -.006, 'nl2')
    for x, y in ((-6.2, 18.6), (6.2, 18.6), (-2.6, 28.4), (2.6, 28.4)): bx(x-.26, x+.26, y-.26, y+.26, 0, H_, 'mno', .02, 1.2); [bx(x-.28, x+.28, y-.28, y+.28, z, z+.05, 'nme', .006, 9) for z in (1.0, 2.9)]
def entree():   # le balcon d'entrée, l'escalier, la charpente verte, le totem
    nappe([[(x, y, ZE) for x in np.linspace(-4.2, 4.2, 9)] for y in np.linspace(0, 3.4, 5)], 'mn2', vers=(0, 0, 1), L=9); bx(-.95, .95, .2, 1.3, ZE, ZE+.014, 'nnr', .004, 9); bx(-4.2, 4.2, 3.34, 3.44, ZE-.22, ZE+.004, 'nv3', .006, 1)
    nappe([[(x, 3.4, z) for x in np.linspace(-4.2, 4.2, 9)] for z in (0, ZE-.2)], 'mno', vers=(0, 1, 0), L=9)
    for i in range(12): z = ZE-(i+1)*.18; y = 3.4+i*.30; bx(-2.0, 2.0, y, y+.30, z-.001 if i > 10 else 0, z, 'mn2', .004, 1.) if z > .001 else 0; bx(-2.0, 2.0, y-.02, y+.03, z+.145, z+.183, 'nme', .004, 9)
    for s in S2:
        c = s*4.2; nappe([[(c, y, z) for y in np.linspace(0, 7, 8)] for z in np.linspace(0, H_, 7)], 'mr2', vers=(-s, 0, 0), L=9); boite_m('y', c, -s, 0, 3.4, 0, .03, ZE, ZE+.14, 'mno', .004, 1.2)
        for k, (za, zb) in enumerate(((4.75, 2.9), (4.5, 2.65), (4.25, 2.4))): G.add([(c-s*.006, .3+k*.1, za-.04), (c-s*.006, 6.9, zb-.55-.04), (c-s*.006, 6.9, zb-.55+.05), (c-s*.006, .3+k*.1, za+.05)], [np.array([[0, 1, 2, 3][::-s]])], 'mcl', L=9)   # les filets blancs qui filent en biais
        with G.at(c, 0, 0, rz=-s*pi/2): u = lambda y: -y if s > 0 else y; bx(u(2.4)-.62, u(2.4)+.62, -.05, 0, 2.95, 4.35, 'nme', .01, 9)
        # le garde-corps du balcon, la rampe
        for y0, y1, x0, x1 in ((3.36, 3.36, s*2.0, s*4.2),): [tube([(x0, y0, ZE+h), (x1, y1, ZE+h)], r, m, 6, L=9) for h, r, m in ((1.02, .026, 'nme'), (.12, .014, 'nv4'))]; [tube([(x, y0, ZE), (x, y0, ZE+1.02)], .012, 'nv4', 4, L=9) for x in np.linspace(x0, x1, F3(17, 9, 4))]
        tube([(s*2.0, 3.36, ZE+1.02), (s*2.0, 6.95, 1.02), (s*2.0, 7.05, 0)], .026, 'nme', 6, L=9); [tube([(s*2.0, 3.36+i*.60, ZE-i*.36+.0), (s*2.0, 3.36+i*.60, ZE-i*.36+1.02)], .014, 'ntu', 4, L=9) for i in range(6)]; G.add([(s*2.0, 3.4, 0), (s*2.0, 7.0, 0), (s*2.0, 3.4, ZE)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'mno', L=9)
        pylone(s*3.72, 6.4, 0, 4.3); LOIN or lisr([(s*3.72, 6.4, 3.5), (s*3.2, 6.4, 4.35), (s*2.2, 6.4, 4.85), (0, 6.4, 5.0)], .045, 'nv3', 6, 6); treillis((s*4.2, 6.4, 4.95), (0, 6.4, 4.95), .36, n=9); treillis((s*3.72, 0.4, 4.95), (s*3.72, 6.4, 4.95), .36, n=10)
        LOIN or [tube([(s*3.72+(0-s*3.72)*t, 6.4, 4.95), (s*3.72+(0-s*3.72)*t, 6.4, 3.5+1.5*math.sin(min(1, t*1.05)*pi/2)**.8)], .012, 'nv3', 3, L=9) for t in np.linspace(.12, .9, 8)]
    # la façade vue du dedans
    B = [(-4.0, -1.3), (1.3, 4.0)]; nappe([[(x, 0, z) for x in np.linspace(-4.2, 4.2, 9)] for z in (4.95, H_)], 'mno', vers=(0, 1, 0), L=9)
    for a, b in ((-4.2, -4.0), (-1.3, -1.12), (1.12, 1.3), (4.0, 4.2)): bx(a, b, -.12, .06, ZE, 4.97, 'nbl', .01, 9)
    for a, b in B: bx(a, b, -.10, .04, ZE, ZE+.14, 'nbl', .008, 9); bx(a, b, -.10, .04, 4.72, 4.97, 'nbl', .008, 9); bx((a+b)/2-.04, (a+b)/2+.04, -.08, .02, ZE, 4.8, 'nbl', .006, 9)
    bx(-1.12, 1.12, -.10, .04, 4.55, 4.97, 'nbl', .008, 9)
    # le totem : le pylône vert, l'œuf d'or et le nom, deux hublots de mascottes
    x, y = 3.05, 8.2; pylone(x, y, 0, 1.5, .62); bx(x-.40, x+.40, y-.34, y+.34, 1.5, 2.9, 'ncu', .03, 9); bx(x-.44, x+.44, y-.38, y+.38, 1.46, 1.56, 'nv3', .01, 9); bx(x-.46, x+.46, y-.40, y+.40, 2.86, 2.98, 'nv3', .01, 9)
    for s in S2:
        with G.at(x, y, 0, rz=0 if s > 0 else pi):
            nappe([[(q*math.cos(t), yy, 3.80+q*1.22*math.sin(t)) for t in np.linspace(0, 2*pi, F3(37, 21, 13))] for q, yy in ((.62, -.10), (.70, -.16), (.80, -.10), (.80, 0))], 'mfj', vers=None, double=True, L=9)
            if not LOIN:
                for i, z in enumerate((1.92, 2.48)): lathe_y0(0, -.35, z, [(.23, 0), (.23, .03), (.19, .03)], 'nme'); quad_(-.17, .17, -.352, z-.17, z+.17, 'nci'); 
    nimbus(2.15 if 0 else 3.05, 8.2, 4.62, .001, 0, 0) if 0 else None
    nimbus(-3.0, 8.3, 0, 1.75, .35, 0); nimbus(-3.05, 5.2, 0, 1.6, .2, 2)
def fete():   # au fond : la façade de fête foraine, le stand de tir, le comptoir des lots
    y = 30.2
    for s in S2: bx(*sorted((s*4.8, s*5.3)), y-.25, y+.4, 0, 3.6, 'mfo', .02, 1.2); lathe(s*5.05, y-.02, 3.6, [(.30, 0), (.30, .08), (.16, .14), (.22, .30), (.14, .46), (.03, .56), (0, .58)], 'mfj', F3(14, 9, 6), L=9)
    n = F3(33, 19, 11); top = lambda x: 3.9+.95*max(0, 1-(x/2.6)**2)**.5 if abs(x) < 2.6 else 3.9; X = np.linspace(-5.3, 5.3, n); [nappe([[(x, yy, 3.05) for x in X], [(x, yy, top(x)) for x in X]], 'mfo', vers=(0, -1, 0), L=9) for yy in (y-.30,)]; tube([(x, y-.31, top(x)) for x in X], .05, 'mfj', 6, L=9); tube([(-5.3, y-.31, 3.05), (5.3, y-.31, 3.05)], .05, 'mfj', 6, L=9); nappe([[(x, yy, 3.05) for x in np.linspace(-5.3, 5.3, 7)] for yy in (y-.3, P)], 'mr2', vers=(0, 0, -1), L=9)
    for i in range(9 if not LOIN else 5): t = -1.35+2.7*i/(8 if not LOIN else 4); plat_([(.0+.30*math.sin(t-.12), 3.55+.30*math.cos(t-.12)), (1.9*math.sin(t-.14), 3.55+1.1*math.cos(t-.14)), (1.9*math.sin(t+.14), 3.55+1.1*math.cos(t+.14)), (.30*math.sin(t+.12), 3.55+.30*math.cos(t+.12))], y-.312, ('mfj', 'nor')[i % 2])
    for i in range(24): x = -4.8+i*.4; plat_([(x, 3.05), (x+.4, 3.05), (x+.4, 2.82), (x+.2, 2.70), (x, 2.82)][::-1], y-.33, ('mfb', 'mfo')[i % 2])
    # à gauche : le tir à la carabine ; à droite : les lots
    for s, m in ((-1, 'nbu'), (1, 'nro2')): a, b = sorted((s*1.15, s*4.8)); bx(a, b, y-.55, y-.15, 0, .92, m, .02, 1.); bx(a-.03, b+.03, y-.60, y-.10, .92, .98, 'mou', .012, 1.); [bx(a+.05+i*.365, a+.23+i*.365, y-.56, y-.545, .06, .86, 'mfb', .003, 9) for i in range(10)] if not LOIN else 0
    bx(-1.15, 1.15, y-.2, P, 0, 2.8, 'mn2', .02, 1.2); insigne(0, 1.75, 1.55, y-.21, 'nli', 'nv2', 'nbl', .05); LOIN or lettres('MERCI, À BIENTÔT !', 0, y-.21, .75, .14, .004, 'mfb', SAN)
    for j in range(3): bx(-4.8, -1.15, P-.35+.02*j, P-.05, 1.05+j*.52, 1.09+j*.52, 'mou', .006, 9); bx(1.15, 4.8, P-.50, P-.05, 1.05+j*.55, 1.09+j*.55, 'mfb', .006, 9); [peluche(1.42+i*.36, P-.30, 1.09+j*.55, .14, i+j*2) for i in range(9 if not LOIN else 5)]; [lathe(-4.55+i*.42, P-.22, 1.09+j*.52, [(.075, 0), (.08, .02), (.075, .20), (.03, .24), (0, .24)], ('nja', 'mfo', 'nbl')[(i+j) % 3], F3(10, 7, 5), L=9) for i in range(8)]
    LOIN or [(tube([(x, y-.42, 1.02), (x, y-.05, 1.10)], .016, 'nnr', 6, L=9), pan([(y-.72, .98), (y-.42, 1.0), (y-.42, 1.05), (y-.72, 1.08)], x-.02, x+.02, 'mou')) for x in (-4.1, -3.0, -1.9)]; LOIN or [bx(2.0+i*.8, 2.4+i*.8, y-.45, y-.25, .98, 1.16, ('nja', 'ntu', 'nve')[i], .01, 9) for i in range(3)]
    for s in S2: panier(s*7.0 if s < 0 else 12.0, 29.3 if s < 0 else 28.9, 0, 0) if s < 0 else None; 
    panier(-8.3, 29.3, 0, 1); taupes(-10.2, 29.9, 0); taupes(-12.0, 29.9, 0)
# ---- où sont les machines : (x, y, cap) ; le même tableau sert au jeu
BORNES = [(-12.45, 8.4+i*.95, pi/2) for i in range(9)]+[(-7.55, 9.6+i*.90, -pi/2) for i in range(5)]+[(-6.65, 9.6+i*.90, pi/2) for i in range(5)]
AUTOS = [(11.75, 8.6+i*1.25, -pi/2) for i in range(7)]; MOTOS = [(6.35, 9.4+i*1.3, pi/2) for i in range(5)]; FLIP = [(-12.1, 19.6+i*1.0, pi/2) for i in range(4)]; PINCES = [(12.4, 18.6+i*1.2, -pi/2) for i in range(2)]+[(12.4, 26.2, -pi/2), (12.4, 27.4, -pi/2)]
def machines():
    [borne(x, y, a, i) for i, (x, y, a) in enumerate(BORNES)]; [voiture(x, y, a, i) for i, (x, y, a) in enumerate(AUTOS)]; [moto(x, y, a, i) for i, (x, y, a) in enumerate(MOTOS)]; [flipper_(x, y, a, i) for i, (x, y, a) in enumerate(FLIP)]; [pince(x, y, a, i) for i, (x, y, a) in enumerate(PINCES)]
    grande_borne(-4.6, 17.4, 0); palet(-5.0, 21.2, 0); babyfoot(-8.9, 20.4, pi/2); babyfoot(-8.9, 23.2, pi/2); piano(-7.2, 26.6); manege()
    for k in range(3): sur('b_inC%d' % k); petit_cheval(k)
    sur('b_inS')
    # le comptoir des jetons, à droite de l'escalier
    bx(5.0, 8.4, 7.75, 8.25, 0, 1.02, 'nv3', .02, 1.); bx(4.95, 8.45, 7.68, 8.32, 1.02, 1.07, 'nbl', .01, 1.); LOIN or [bx(5.15+i*.36, 5.27+i*.36, 8.25, 8.262, .08, .94, 'nv4', .003, 9) for i in range(9)]; bx(5.6, 6.05, 7.85, 8.15, 1.07, 1.36, 'nn2', .02, 9); lathe(7.6, 8.0, 1.07, [(.12, 0), (.16, .22), (.15, .22), (.10, .02)], 'mve', F3(14, 9, 6), L=9); LOIN or [boule(7.6+.07*math.cos(i*2.4), 8.0+.07*math.sin(i*2.4), 1.12+.012*i, .024, 'mfj', (1, 1, .3), nu=6, nv=4) for i in range(10)]
def coin():   # le coin du fond, à droite du manège : la cabine photo, les boissons, une mascotte
    photomaton(7.6, 30.52, 0); distributeur(9.5, 30.55, 0, 0); distributeur(10.55, 30.55, 0, 1); nimbus(12.0, 29.9, 0, 1.25, -.5, 1)
def feux():
    sur('v_inL')
    def ruban(p, q, z, l, m, h=.05): dx, dy = q[0]-p[0], q[1]-p[1]; d = math.hypot(dx, dy); nx, ny = -dy/d*l, dx/d*l; nappe([[(a+s*nx, b+s*ny, z) for a, b in (p, q)] for s in (1, -1)], m, vers=(0, 0, -1), L=9); [nappe([[(a+s*nx, b+s*ny, z+e) for a, b in (p, q)] for e in (0, h)], m, double=True, L=9) for s in S2] if not LOIN else 0
    r = 1.28; vu = set()   # le nid d'abeilles de lumière
    for j in range(12):
        for i in range(12):
            cx = -12.2+(i+.5*(j % 2))*r*3**.5; cy = 8.3+j*r*1.5
            if cx > 12.2 or cy > 29.6 or (cx-MAN[0])**2+(cy-MAN[1])**2 < 5 or (j*5+i*3) % 7 == 0: continue
            for t in range(6):
                p, q = [(cx+r*math.sin((t+u)*pi/3), cy+r*math.cos((t+u)*pi/3)) for u in (0, 1)]; k = tuple(sorted(((round(p[0], 2), round(p[1], 2)), (round(q[0], 2), round(q[1], 2)))))
                if k in vu or max(p[1], q[1]) > 30.6 or min(p[1], q[1]) < 7.1 or max(abs(p[0]), abs(q[0])) > 12.8: continue
                vu.add(k); ruban(p, q, 4.98, .035, 'vli' if (j+i) % 5 else 'vbn')
    for x0, x1, y0, y1 in ((8.4, 11.6, 10.6, 13.6), (-11.8, -8.8, 10.2, 13.2)):   # les fenêtres de ciel
        n = F3(7, 5, 3); nappe([[(x, y, 5.10) for x in np.linspace(x0, x1, n)] for y in np.linspace(y0, y1, n)], 'vci', vers=(0, 0, -1), L=9)
        with G.at((x0+x1)/2, (y0+y1)/2, 5.095, rx=pi/2): nuage(-.5, .5, 1.5, 0, 'vnu'); nuage(.7, -.6, 1.2, .002, 'vnu')
    for s in S2: tube([(s*12.97, 7.1, .97), (s*12.97, P-.1, .97)], .02, ('vma', 'vcy')[s > 0], F3(6, 4, 3), L=9); tube([(s*12.97, 7.1, 4.75), (s*12.97, P-.1, 4.75)], .02, 'vvi', F3(6, 4, 3), L=9)
    tube([(-W+.1, P-.03, 4.95), (W-.1, P-.03, 4.95)], .02, 'vvi', 4, L=9)
    for i in range(12): z = ZE-(i+1)*.18; bx(-1.98, 1.98, 3.4+i*.30-.026, 3.4+i*.30-.018, z+.15, z+.165, 'vcy', .001, 9)
    y = 30.2-.315; X = np.linspace(-5.2, 5.2, F3(53, 53, 27)); top = lambda x: 3.9+.95*max(0, 1-(x/2.6)**2)**.5 if abs(x) < 2.6 else 3.9
    for i, x in enumerate(X): boule(x, y-.04, top(x), .045, ('vbn', 'vja')[i % 2], nu=F3(7, 5, 4), nv=F3(5, 3, 2)); boule(x, y-.04, 3.05, .04, ('vja', 'vbn')[i % 2], nu=F3(7, 5, 4), nv=F3(5, 3, 2))
    lettres('LA GRANDE FÊTE', 0, y-.01, 3.28, .42, .03, 'vbn', SAN); lettres('TIR', -3.0, y-.02, 2.35 if 0 else 3.25, .001, .001, 'vbn', SAN) if 0 else 0
    for x, t in ((-3.0, 'À LA CARABINE'), (3.0, 'LES LOTS')): quad_(x-1.1, x+1.1, 29.85, 2.28, 2.58, 'vno'); lettres(t, x, 29.845, 2.36, .17, .002, 'vja', SAN)
    for s in S2:   # les nuages du totem, les affiches lumineuses de l'entrée
        with G.at(3.05, 8.2, 0, rz=0 if s > 0 else pi): ovale(0, 3.80, .63, .77, -.105, 'vbn', n=(33, 19, 11)); insigne(0, 3.80, .98, -.108, 'vbn', 'vno')
        with G.at(s*4.2, 0, 0, rz=-s*pi/2): u = -2.4 if s > 0 else 2.4; quad_(u-.57, u+.57, -.055, 3.0, 4.3, 'vci'); nuage(u-.1, 3.95, .8, -.057, 'vnu'); LOIN or (lettres(('LE MANÈGE', '40 BORNES')[s > 0], u, -.065, 3.38, .125, .001, 'vno', SAN), lettres(('tourne toute la journée', 'sous les nuages')[s > 0], u, -.065, 3.22, .065, .001, 'vno', SAN))
    ruban((-3.4, 1.2), (3.4, 1.2), 5.05, .05, 'vli'); ruban((-3.4, 3.0), (3.4, 3.0), 5.05, .05, 'vli'); insigne(6.7, 1.0 if 0 else 2.6, 1.3, 7.02, 'vli', 'vno') if 0 else 0
    with G.at(6.7, 7.02, 0, rz=pi): lettres('JETONS', 0, 0, 2.35, .42, .03, 'vja', SAN); tube([(-1.25, -.02, 2.22), (1.25, -.02, 2.22), (1.25, -.02, 2.90), (-1.25, -.02, 2.90), (-1.25, -.02, 2.22)], .016, 'vma', 5, L=9)
    [boule(x, y_, 1.0 if 0 else .97, .02, 'vja', nu=5, nv=3) for x, y_ in ()]
def salle(): G.objet(N('b_inS')); coque(); entree(); fete(); machines(); coin(); feux()
LAMPES['b_inS'] = [(x, y, 4.6, 1.5, .5) for x in (-10, -5, 0, 5, 10) for y in (9, 13.5, 18, 22.5, 27)]+[(0, 1.6, 4.7, .8, .3), (0, 5.0, 4.4, .8, .3), (-3, 29.6, 2.5, .3), (3, 29.6, 2.5, .3)]
LAMPES['b_inM'] = [(4*math.cos(t), 4*math.sin(t), 2.4, 1.) for t in AFR(4)*pi/2+.4]+[(1.6*math.cos(t), 1.6*math.sin(t), 2.3, .5) for t in AFR(3)*2.1]
for k in range(3): LAMPES['b_inC%d' % k] = [(2.2*math.cos(t), 2.2*math.sin(t), 1.8, 1.) for t in AFR(4)*pi/2+.4]+[(0, 0, -2.5, .6)]
TEINT = [((-12.9, None, 1.0), (1, .45, .85), 2.2, .5), ((12.9, None, 1.0), (.45, .9, 1), 2.2, .5), ((MAN[0], MAN[1], .1), (.45, .65, 1.), 4.2, .55), ((0, 30.0, 3.3), (1., .86, .6), 4.5, .55), ((-7.2, 26.6, 0), (1, .6, .9), 2.6, .5), ((0, 5.2, 1.), (.55, .95, 1.), 2.6, .35)]   # les reflets des néons : (où, couleur, portée, force)
_ecr = ecrire
def ecrire(f, D, x):
    for n, d in D.items():
        if n.startswith('b_inS'):
            V = d['V']; J = d['J'].copy(); J *= np.array([.93, .90, 1.06])
            for (a, b, c), t, p, k in TEINT: q = np.sqrt((V[:, 0]-a)**2+(0 if b is None else (V[:, 1]-b)**2)+(V[:, 2]-c)**2); w = (k*np.exp(-(q/p)**2))[:, None]; J = J*(1-w)+J*1.25*np.array(t)*w
            d['J'] = np.clip(J, 0, 1.2)
    _ecr(f, D, x)
if __name__ == '__main__':
    LOIN = False; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if MOB else 1.; salle()
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]; import json; open(os.environ.get('TMPDIR', '/tmp')+'/nuages_ecrans.json', 'w').write(json.dumps(ECR, separators=(',', ':')))
    SANS_FOND = True; finition('nuages_in', sols={n: None for n in G.objs}, vu=('v_inL', 'v_inM'), r_l=.05, clair=.16)

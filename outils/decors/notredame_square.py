# Derrière Notre-Dame en 1990 : la fontaine de la Vierge (1845), les grilles, les bancs doubles, les candélabres, les vases, le parapet du quai de l'Archevêché
#   python notredame_square.py <dossier> [échantillons] [leger|compte]     chaque objet est à l'origine, sa face vers -y
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/notredame_square.pkl'
mat('fonte', '#24392e', tex='taille', ech=1.6); mat('latte', '#2f5a40', tex='taille', ech=1.6); mat('verre', '#fff0d0'); mat('dore', '#c09a3a'); mat('sombre', '#3a3a36', tex='taille', ech=1.6)
Lf = (lambda a, b: b if LEGER else a); hexa = lambda R, a0=0: [(R*math.cos(a0+k*pi/3), R*math.sin(a0+k*pi/3)) for k in range(6)]
def corniche(coins, prof, m, L=None):   # la moulure qui fait le tour d'un polygone régulier, coupée d'onglet aux angles
    P = np.asarray(coins, float); n = len(P); R = np.linalg.norm(P[0]); a = np.arctan2(P[:, 1], P[:, 0]); k = 1/math.cos(pi/n)
    for i in range(n):
        A, B = [np.array([math.cos(q), math.sin(q)]) for q in (a[i], a[(i+1) % n])]; j = max(1, round(np.linalg.norm(P[0]-P[1])/1.2)); nappe([[(*((A*(1-t)+B*t)*(R+s_*k)), z) for t in np.linspace(0, 1, j+1)] for s_, z in prof], m, vers=(*(A+B), .4), L=L)
# ------------------------------------------------------------------ la fontaine de la Vierge
G.objet('fontaine')
corniche(hexa(5.6), [(0, 0), (0, .15), (-.02, .17), (-.7, .17)], 'taille', L=1.5); corniche(hexa(5.15), [(0, .17), (0, .32), (-.02, .34), (-.6, .34)], 'taille', L=1.5)
corniche(hexa(4.6), [(0, .30), (.14, .34), (.14, .46), (.05, .52), (0, .56), (0, .90), (.05, .94), (.13, 1.0), (.16, 1.10), (.10, 1.17), (-.30, 1.17), (-.36, 1.10), (-.36, .30)], 'taille', L=1.2); G.add([(*p, .42) for p in hexa(4.4)], [np.arange(6)[None]], 'sombre')
for k in range(6):   # les panneaux du grand bassin : des arcs aveugles, une feuille entre deux
    a = k*pi/3+pi/6
    with G.at(4.6*math.cos(pi/6)*math.cos(a), 4.6*math.cos(pi/6)*math.sin(a), 0, rz=a+pi/2):
        for i in range(8): x = (i-3.5)*.52; tore(Og(x, .72, .20, .06), 0, -.015, .024, 'sculpte', 5, .57, 5); crochet(x+.26, -.03, .80, (0, -1, 0), .085) if i < 7 else 0
corniche(hexa(2.35, pi/6), [(0, .42), (0, .9), (.10, .95), (.10, 1.05), (0, 1.12), (0, 1.55), (.06, 1.60), (.20, 1.74), (.24, 1.86), (.16, 1.94), (-.22, 1.94), (-.28, 1.86), (-.28, 1.2)], 'taille', L=.9); G.add([(*p, 1.62) for p in hexa(2.2, pi/6)], [np.arange(6)[None]], 'sombre')
for k in range(6):
    a = k*pi/3+pi/3
    with G.at(2.35*math.cos(pi/6)*math.cos(a), 2.35*math.cos(pi/6)*math.sin(a), 0, rz=a+pi/2):
        for i in range(4): tore(Og((i-1.5)*.50, 1.33, .19, .06), 0, -.015, .024, 'sculpte', 5, 1.14, 5)
        with G.at(0, -.20, 1.80): boule(0, 0, 0, .13, 'chimere', (1, .8, 1.05), 10, 7); [boule(s*.05, -.09, .03, .025, 'chimere', nu=6, nv=4) for s in (-1, 1)]; boule(0, -.11, -.02, .035, 'chimere', nu=6, nv=4); [lisr([(s*.05, -.02, .10), (s*.15, 0, .06), (s*.15, 0, -.08), (s*.06, -.03, -.14)], [.035, .045, .04, .02], 'chimere', 6, 4) for s in (-1, 1)]
RT = 1.35; ap, dw = RT*.5, RT*math.sin(pi/3)
lathe(0, 0, 1.2, [(1.15, 0), (1.15, .75), (1.25, .8), (1.25, .92), (1.0, 1.05), (.92, 1.6), (1.02, 1.68), (1.35, 1.80), (1.40, 1.95), (1.25, 2.05)], 'taille', 12, L=.8)
for i in range(12): a = i*pi/6; crochet(1.05*math.cos(a), 1.05*math.sin(a), 2.92, (math.cos(a), math.sin(a), 0), .20)
for k in range(3):
    a = pi/2+k*2*pi/3; ca, sa = math.cos(a), math.sin(a)   # les trois archanges, sur leurs consoles, le dragon sous les pieds
    with G.at(1.42*ca, 1.42*sa, 0, rz=a+pi/2):
        lathe(0, 0, 1.55, [(.20, 0), (.24, .25), (.42, .42), (.46, .55), (.40, .60)], 'sculpte', 8); pose('ange2' if LEGER else 'ange', 0, -.05, 2.22, 1.85, 'statue'); lisr([(-.36, -.10, 2.22), (-.1, -.26, 2.30), (.16, -.24, 2.26), (.34, -.12, 2.40), (.28, -.26, 2.52)], [.03, .09, .10, .06, .04], 'chimere', 7); boule(.27, -.31, 2.54, .07, 'chimere', (1, 1.4, .8), 8, 5); tube([(.24, -.22, 2.35), (.17, -.20, 4.25)], .018, 'fer', 5); lathe(.17, -.20, 4.22, [(.05, 0), (0, .22)], 'fer', 4)
    for d in (-.17, .17, 0): col((RT+(.12 if d == 0 else -.03))*ca-d*sa, (RT+(.12 if d == 0 else -.03))*sa+d*ca, 3.25, 5.75, .072, seg=8)   # le faisceau de colonnettes, son clocheton
    with G.at(RT*ca, RT*sa, 5.72, rz=a+pi/4):
        bx(-.24, .24, -.24, .24, 0, .18, 'taille', .03); bx(-.18, .18, -.18, .18, .18, 1.15, 'taille', .02); lathe(0, 0, 1.1, [(.27, 0), (.27, .08), (.20, .14), (.03, 1.45), (.03, 1.5)], 'sculpte', 6); boule(0, 0, 2.64, .08, 'sculpte', nu=7, nv=5)
        for q in range(4):
            with G.at(0, 0, 0, rz=q*pi/2): tore(Og(0, .72, .11, .04), 0, -.185, .02, 'sculpte', 4, .28, 4); [tube([(s*.22, -.2, .95), (0, -.2, 1.42)], .03, 'sculpte', 4) for s in (-1, 1)]; [crochet(.16*(1-t)*.7, -.16*(1-t)*.7, 1.25+1.25*t, (.7, -.7, .1), .10) for t in np.linspace(.1, .85, Lf(5, 3))]
for k in range(3):   # les trois arcades, leurs gâbles, la voûte
    a = -pi/2+k*2*pi/3
    with G.at(ap*math.cos(a), ap*math.sin(a), 0, rz=a+pi/2):
        o = Og(0, 4.95, .93, .35); perce(-dw, dw, 4.95, 6.35, 0, [(o, 0, 4.95)], 'taille'); perce(-dw, dw, 4.95, 6.35, .18, [(o, 0, 4.95)], 'taille'); bande(o, [(0, 0), (0, .18)], 'taille', 9); tore(o, -.01, -.02, .055, 'sculpte', 10, None, 6); tore(o, .13, -.03, .035, 'sculpte', 10, None, 5)
        for s in (-1, 1): tore(Og(s*.42, 5.05, .36, .02), 0, .08, .04, 'sculpte', 7, None, 5); boule(s*.06, .08, 5.05, .07, 'sculpte', nu=7, nv=5)
        for s in (-1, 1): nappe([[(s*1.12*(1-u), -.02-e, 5.85+1.75*u+h) for u in (0, .33, .66, 1)] for e, h in ((-.12, -.09), (.08, -.06), (.12, .04), (.04, .09), (-.12, .09))], 'taille', vers=(s*.7, -.5, .5)); [crochet(s*1.12*(1-u), -.05, 5.95+1.75*u, (s*.7, -.2, .3), .17) for u in np.linspace(.12, .9, Lf(6, 4))]
        nappe([[(x*1.08, -.01, 5.85+t*1.75*(1-abs(x))) for x in np.linspace(-1, 1, 9)] for t in (0, 1)], 'taille', vers=(0, -1, 0)); cercle(.24, -.04, .04, z=6.55, n=22); [cercle(.10, -.04, .025, x=.12*math.cos(b), z=6.55+.12*math.sin(b), n=10, seg=4) for b in np.arange(3)*2*pi/3+pi/2]; lathe(0, -.02, 7.6, [(.05, 0), (.04, .15), (.11, .22), (.04, .32), (0, .42)], 'sculpte', 6)
nappe([[(1.3*r*math.cos(b), 1.3*r*math.sin(b), 5.75+.42*(1-r)) for b in np.linspace(0, 2*pi, 19)] for r in (1, .5, .02)], 'taille', vers=(0, 0, -1))
lathe(0, 0, 6.3, [(.95, 0), (.70, .5), (.62, .6), (.62, 1.5), (.74, 1.58), (.74, 1.70), (.56, 1.8), (.05, 5.0), (.05, 5.15)], 'taille', 6, L=1.2)   # la flèche à six pans
for k in range(6):
    a = k*pi/3; [crochet((.56-.51*t)*math.cos(a), (.56-.51*t)*math.sin(a), 8.1+3.2*t, (math.cos(a), math.sin(a), .1), .20-.08*t) for t in np.linspace(.04, .93, Lf(13, 7))]
    with G.at(.62*math.cos(pi/6)*math.cos(a+pi/6), .62*math.cos(pi/6)*math.sin(a+pi/6), 0, rz=a+pi/6+pi/2): o = Og(0, 7.35, .19, .08); plein(o, -.012, 'ombre', 6.98); tore(o, 0, -.02, .028, 'sculpte', 5, 6.98, 5); [tube([(s*.31, -.05, 7.55), (0, -.05, 8.2)], .035, 'sculpte', 4) for s in (-1, 1)]; crochet(0, -.05, 8.2, (0, -.5, .5), .12)
[boule(0, 0, z, r, 'sculpte', (1, 1, .7), 9, 5) for z, r in ((11.42, .17), (11.62, .10))]; bx(-.03, .03, -.03, .03, 11.6, 12.35, 'dore', .005); bx(-.22, .22, -.03, .03, 12.03, 12.09, 'dore', .005)
lathe(0, 0, 3.22, [(.55, 0), (.50, .12), (.36, .18), (.36, .32), (.42, .38)], 'taille', 8); pose('vierge', 0, -.02, 3.6, 1.72, 'statue'); dais(0, 0, 5.45, .28)
# ------------------------------------------------------------------ la grille du square (3 m), le pilier du portail
G.objet('grille'); bx(0, 3, -.16, .16, 0, .34, 'taille', .04, L=1.5)
for z, r in ((.46, .022), (1.62, .022), (1.86, .022)): bx(0, 3, -r, r, z-r, z+r, 'fonte', .004, L=9)
n = Lf(20, 12)
for i in range(n): x = (i+.5)*3/n; tube([(x, 0, .42), (x, 0, 2.02)], .012, 'fonte', 5, L=9); lathe(x, 0, 2.0, [(.012, 0), (.030, .035), (.026, .06), (0, .17)], 'fonte', 4, L=9); (tube([(x+.045*math.cos(t), 0, 1.74+.045*math.sin(t)) for t in np.linspace(0, 2*pi, 9)], .008, 'fonte', 4, L=9) if i % 1 == 0 and not LEGER else 0)
lathe(0, 0, .34, [(.07, 0), (.07, .1), (.045, .14), (.04, 1.6), (.065, 1.64), (.065, 1.70), (.03, 1.76), (.07, 1.84), (.05, 1.92), (0, 2.08)], 'fonte', 8)
G.objet('pilier'); corniche([(-.38, -.38), (.38, -.38), (.38, .38), (-.38, .38)], [(.08, 0), (.08, .34), (0, .42), (0, 2.15), (.05, 2.2), (.12, 2.32), (.14, 2.44), (.05, 2.5), (-.38, 2.72)], 'mur', L=.9); boule(0, 0, 2.95, .26, 'taille', nu=16, nv=10); lathe(0, 0, 2.62, [(.2, 0), (.12, .06), (.12, .14)], 'taille', 12)
for q in range(4):
    with G.at(0, 0, 0, rz=q*pi/2): tore(Og(0, 1.55, .22, .1), 0, -.385, .025, 'sculpte', 7, .6, 5)
# ------------------------------------------------------------------ le banc double, le candélabre, la corbeille, les arceaux, le vase, le parapet
G.objet('banc')
for x in (-1.05, 0, 1.05):
    for s in (-1, 1): lisr([(x, s*.34, 0), (x, s*.29, .20), (x, s*.36, .38)], [.03, .022, .028], 'fonte', 6); lisr([(x, s*.02, .36), (x, s*.24, .40), (x, s*.44, .42)], [.024, .02, .016], 'fonte', 5); lisr([(x, s*.05, .10), (x, s*.18, .20), (x, s*.10, .32)], .014, 'fonte', 5, 4)
    lisr([(x, 0, .02), (x, 0, .5), (x, 0, .92)], [.035, .026, .022], 'fonte', 6); boule(x, 0, .95, .034, 'fonte', nu=8, nv=5)
for s in (-1, 1): [bx(-1.2, 1.2, *sorted((s*(.09+.125*i), s*(.195+.125*i))), .425+.004*i, .458+.004*i, 'latte', .01, L=.8) for i in range(3)]; [bx(-1.2, 1.2, *sorted((s*.026, s*.052)), z, z+.10, 'latte', .008, L=.8) for z in (.60, .75)]
G.objet('candelabre'); lathe(0, 0, 0, [(.24, 0), (.24, .10), (.19, .16), (.17, .48), (.21, .54), (.21, .60), (.12, .72), (.10, .95), (.13, 1.0), (.085, 1.08), (.055, 2.9), (.085, 2.95), (.085, 3.02), (.045, 3.10), (.045, 3.25), (.10, 3.36), (.12, 3.40)], 'fonte', 12, L=.6)
for a in np.arange(8)*pi/4: tube([(.082*math.cos(a), .082*math.sin(a), 1.1), (.056*math.cos(a), .056*math.sin(a), 2.88)], .009, 'fonte', 4, L=9); feuille((.13*math.cos(a), .13*math.sin(a), .62), (.35*math.cos(a), .35*math.sin(a), 1), .30, .10, 'fonte')
for s in (-1, 1): lisr([(s*.05, 0, 2.98), (s*.30, 0, 3.0)], [.018, .012], 'fonte', 5, 2); boule(s*.31, 0, 3.0, .025, 'fonte', nu=6, nv=4)
for q in range(4):
    a = q*pi/2+pi/4; tube([(.15*math.cos(a), .15*math.sin(a), 3.38), (.25*math.cos(a), .25*math.sin(a), 3.86)], .012, 'fonte', 4, L=9)
corniche([(-.18, -.18), (.18, -.18), (.18, .18), (-.18, .18)], [(0, 3.84), (.03, 3.87), (.03, 3.90), (-.08, 4.02), (-.10, 4.10), (-.07, 4.12), (-.16, 4.20)], 'fonte', L=.5); lathe(0, 0, 4.18, [(.05, 0), (.03, .05), (.05, .09), (0, .2)], 'fonte', 8)
G.objet('verre_l'); corniche([(-.098, -.098), (.098, -.098), (.098, .098), (-.098, .098)], [(0, 3.40), (.072, 3.84)], 'verre', L=.5)
G.objet('corbeille'); [tube([(.20*math.cos(a), .20*math.sin(a), .16), (.25*math.cos(a), .25*math.sin(a), .72)], .010, 'fonte', 4, L=9) for a in np.arange(Lf(20, 12))*2*pi/Lf(20, 12)]; [cercle_ for cercle_ in ()]
for r, z in ((.20, .16), (.225, .42), (.25, .72)): tube([(r*math.cos(t), r*math.sin(t), z) for t in np.linspace(0, 2*pi, 21)], .014, 'fonte', 5)
lathe(0, 0, 0, [(.14, 0), (.12, .03), (.03, .06), (.03, .16)], 'fonte', 8); lathe(0, 0, .16, [(.19, 0), (.19, .01)], 'sombre', 12)
G.objet('arceau'); [lisr([(x, 0, 0), (x+.02, 0, .26), (x+.20, 0, .40), (x+.38, 0, .26), (x+.40, 0, 0)], .011, 'fonte', 5, 4) for x in (0, .25, .5, .75)]
G.objet('vase'); corniche([(-.34, -.34), (.34, -.34), (.34, .34), (-.34, .34)], [(.06, 0), (.06, .16), (0, .22), (0, .80), (.06, .86), (.08, .94), (-.2, .96)], 'taille', L=.5); lathe(0, 0, .95, [(.20, 0), (.20, .05), (.09, .11), (.08, .20), (.14, .25), (.30, .36), (.33, .50), (.27, .72), (.27, .78), (.44, .90), (.44, .94), (.36, .93), (.24, .80)], 'taille', 24, L=.5)
for a in np.arange(12)*pi/6: lisr([(.10*math.cos(a), .10*math.sin(a), 1.20), (.29*math.cos(a), .29*math.sin(a), 1.31), (.335*math.cos(a), .335*math.sin(a), 1.45), (.30*math.cos(a), .30*math.sin(a), 1.56)], [.02, .045, .04, .012], 'sculpte', 5, 4)
G.objet('parapet'); bx(0, 4, -.24, .24, 0, .86, 'mur', .02, L=1.2); bx(-.0, 4, -.31, .31, .86, 1.04, 'taille', .05, L=1.2); bx(0, 4, -.30, .30, -.02, .16, 'taille', .03, L=1.2)
nappe([[(x, .30+.05*(-z/7), z) for x in np.linspace(0, 4, 4)] for z in np.linspace(0, -6.6, 6)], 'mur', vers=(0, 1, 0)); bx(0, 4, .28, .46, -.42, -.18, 'taille', .04, L=1.2)
G.st = [] if False else G.st; lathe(2, .40, -2.6, [(.10, 0), (.13, .05), (.13, .12), (.10, .16)], 'fer', 10); tube([(2+.17*math.cos(t), .50, -2.72+.17*math.sin(t)) for t in np.linspace(0, 2*pi, 15)], .022, 'fer', 5)
finir(['fontaine', 'grille', 'pilier', 'banc', 'candelabre', 'corbeille', 'arceau', 'vase', 'parapet', 'verre_l'], OUT, 'square', SPP, TMP, t0, {'grille': 36, 'arceau': 160, 'parapet': 20, 'banc': 8})

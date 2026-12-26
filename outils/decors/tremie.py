# (10.549) L'entrée de métro d'après photos (Poissonnière, rue La Fayette) : la trémie, un vrai trou dans le trottoir ; les marches qui descendent, les carreaux blancs biseautés, le muret de granit, la grille de fer vert, le M jaune dans ses deux anneaux, le plan de quartier
#   python tremie.py <dossier> [échantillons] [leger|compte|apercu]     Repère : y le long de l'escalier (-3,4 l'ouverture … 3,4 le fond), x en travers (±0,98), z = 0 au niveau du trottoir
import os, sys; exec(open(os.path.dirname(os.path.abspath(__file__))+'/folies.py').read().split("\ndef tout(loin)")[0])
for n, c, k in (('car_', '#f4f1e8', dict(tex='carreau', ech=1.2)), ('frb', '#2b4a86', {}), ('grr', '#b5a294', {}), ('grr2', '#c4b2a4', {}), ('mar_', '#b3ada3', {}), ('nez_', '#3a3836', {}), ('fev', '#24493a', dict(refl=.35, rough=.4)), ('fev2', '#1b382c', dict(refl=.35, rough=.4)), ('ino_', '#c3c7ca', dict(refl=.6, rough=.25)), ('mja', '#ffc21a', {}), ('neo_', '#fff4d6', {}), ('sols', '#a39c90', {}), ('pls', '#cfcabd', {}), ('boh', '#6a3a1e', {})): mat(n, c, **k)
W, Y0, Y1, NM, HM = .78, -3.2, 3.2, 20, .168
ZF = -NM*HM; zp = lambda y: -HM*min(NM, max(0, (y-Y0)/.31))   # la pente des nez de marches
def poly(P, y0, y1, m): n = len(P); G.add([(x, y, z) for y in (y0, y1) for x, z in P], [np.array([list(range(n))]), np.array([list(range(n, 2*n))[::-1]]), np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)])], m, L=9)
def tremie():
    G.objet(N('m_trem'))
    for i in range(NM):   # les marches de granit, leur nez antidérapant
        y = Y0+i*.31; z = -(i+1)*HM; lz(-W, W, y-.02, y+.31, z-.20, z, 'mar_', .012, L=9)
        LOIN or [lz(-W+.06, W-.06, y+.025+.045*k, y+.050+.045*k, z-.002, z+.004, 'nez_', .001, L=9) for k in range(2)]
    lz(-W, W, Y0-.22, Y0+.0, -.02, .012, 'grr', .006, L=9)
    ZL = ZF+2.22   # le linteau du fond ; le couloir dessous
    lz(-W, W, Y0+NM*.31-.02, Y1, ZF-.1, ZF, 'sols', .002, L=9)
    for s in S2:   # les murs de carreaux, la plinthe, la frise bleue, la main courante
        Y = np.linspace(Y0-.0, Y1, F3(16, 9, 5)); lo = [zp(y)-.25 for y in Y]; hi = [.02 for y in Y]
        nappe([[(s*W, y, b+(h-b)*v) for y, b, h in zip(Y, lo, hi)] for v in np.linspace(0, 1, F3(9, 5, 3))], 'car_', vers=(-s, 0, 0), L=.8)
        lz(*sorted((s*W, s*(W-.012))), Y0+.02, Y1, -.36, -.285, 'frb', .002, L=9)
        Yh = [Y0-.12, Y0+.05, Y0+.35, Y0+NM*.31-.2, Y0+NM*.31+.2, 6.6]; H = [(s*(W-.085), y, zp(y)+.92) for y in Yh]; tube(H, .024, 'boh', F3(9, 6, 4), L=9)
        LOIN or [tube([(s*W, y, zp(y)+.80), (s*(W-.05), y, zp(y)+.80), (s*(W-.085), y, zp(y)+.90)], .010, 'ino_', 5, L=9) for y in np.linspace(Y0+.4, Y1-.3, 6)]
    nappe([[(x, Y1, z) for x in (-W, 0, W)] for z in np.linspace(ZL, .02, 5)], 'car_', vers=(0, -1, 0), L=.8); lz(-W, W, Y1-.03, Y1+.02, ZL-.05, ZL+.10, 'frb', .006, L=9); lz(-W, W, Y1-.012, Y1, -.36, -.285, 'frb', .002, L=9)
    # le muret de granit rosé, posé par longueurs, sa tablette arrondie
    B = np.linspace(-3.4, 3.4, 6)
    for s in S2:
        for a, b in zip(B[:-1], B[1:]): lz(*sorted((s*W, s*.98)), a+.003, b-.003, -.05, .17, 'grr', .008, L=9); lz(*sorted((s*(W-.015), s*1.0)), a+.003, b-.003, .17, .235, 'grr2', .022, L=9)
    lz(-W-.0, W+.0, Y1, 3.4, -.05, .17, 'grr', .008, L=9); lz(-W+.012, W-.012, Y1-.015, 3.42, .17, .235, 'grr2', .022, L=9)
    # la grille : fers plats verticaux entre deux lisses, la main courante roulée, les crosses de l'ouverture
    r = .88; z0, z1 = .235, 1.06
    for s in S2:
        P = [(s*r, -3.30, z1-.17), (s*r, -3.40, z1-.10), (s*r, -3.36, z1-.01), (s*r, -3.22, z1+.012), (s*r, 0, z1+.012), (s*r, 3.16, z1+.012), (s*(r-.03), 3.27, z1+.012), (s*(r-.14), 3.30, z1+.012), (0, 3.30, z1+.012)]; tube(P, .030, 'fev', F3(9, 6, 4), L=9)
        for z in (.33, z1-.07): lz(*sorted((s*(r-.008), s*(r+.008))), -3.20, 3.28, z-.016, z+.016, 'fev', .002, L=9)
        for k, y in enumerate(np.arange(-3.12, 3.25, .118 if not LOIN else .236)): bt(s*r-.006, s*r+.006, y-.016, y+.016, .33, z1-.07, 'fev2' if k % 2 else 'fev', 0 if LOIN else .001)
        for y in (-3.20, -1.6, 0, 1.6, 3.28): bt(s*r-.020, s*r+.020, y-.020, y+.020, z0, z1, 'fev', .004); LOIN or lathe(s*r, y, z0, [(.045, 0), (.045, .012), (.030, .022), (.028, .05)], 'fev', 9, L=9)
    for z in (.33, z1-.07): lz(-r, r, 3.292, 3.308, z-.016, z+.016, 'fev', .002, L=9)
    [bt(x-.016, x+.016, 3.294, 3.306, .33, z1-.07, 'fev', 0 if LOIN else .001) for x in np.arange(-.77, .8, .118 if not LOIN else .236)]
def couloir():   # le couloir éclairé, au bas des marches : les carreaux, l'affiche dans son cadre, la flèche des quais
    ZL = ZF+2.22; Y2 = 7.4; G.objet(N('i_trem')); lz(-W, W, Y1, Y2, ZF-.1, ZF, 'sols', .002, L=9)
    for s in S2: nappe([[(s*W, y, ZF+2.22*v) for y in np.linspace(Y1, Y2, 6)] for v in np.linspace(0, 1, 4)], 'car_', vers=(-s, 0, 0), L=.8); lz(*sorted((s*W, s*(W-.012))), Y1, Y2, ZL-.30, ZL-.22, 'frb', .002, L=9)
    nappe([[(x, y, ZL) for x in (-W, W)] for y in np.linspace(Y1, Y2, 5)], 'pls', vers=(0, 0, -1), L=.8); nappe([[(x, Y2, z) for x in (-W, 0, W)] for z in np.linspace(ZF, ZL, 4)], 'car_', vers=(0, -1, 0), L=.8)
    lz(-.56, .56, Y2-.05, Y2, ZF+.55, ZF+1.72, 'grr', .012, L=9); lz(-.50, .50, Y2-.06, Y2-.045, ZF+.61, ZF+1.66, 'mja', .004, L=9); LOIN or [lz(-.42, a, Y2-.066, Y2-.058, ZF+h, ZF+h+.09, 'frb', .002, L=9) for a, h in ((.30, 1.45), (.42, 1.28), (.12, .74))]; LOIN or lathe(.05, Y2-.08, ZF+.98, [(.16, 0), (.17, .10), (.10, .20), (0, .24)], 'rgv', 12, L=9)
    lz(-.60, .60, Y1+.9, Y1+.96, ZL-.36, ZL-.10, 'frb', .006, L=9)
def mat_m():   # le mât d'inox, les deux anneaux, le M jaune éclairé ; le pied est à l'origine
    G.objet(N('m_tmat')); lathe(0, 0, 0, [(.10, 0), (.10, .02), (.055, .05), (.050, .10), (.050, 3.0), (.034, 3.04), (.034, 3.32)], 'ino_', F3(14, 9, 6), L=9); Z = 3.92
    for q, e in ((.60, .020), (.50, .016)): t = np.linspace(0, 2*pi, F3(41, 25, 15)); [tube([(q*math.sin(a), y, Z+q*math.cos(a)) for a in t], e, 'ino_', F3(7, 5, 4), L=9) for y in ((-.05, .05) if q > .55 else (0,))]
    LOIN or [tube([(.49*math.sin(a), 0, Z+.49*math.cos(a)), (.61*math.sin(a), 0, Z+.61*math.cos(a))], .012, 'ino_', 5, L=9) for a in (pi*.25, pi*.75, pi*1.25, pi*1.75)]; tube([(0, 0, Z-.62), (0, 0, Z-.49)], .03, 'ino_', 7, L=9)
    G.objet(N('lum_tmat')); m = [(-.38, -.27), (-.27, -.27), (-.235, .06), (-.04, -.22), (.04, -.22), (.235, .06), (.27, -.27), (.38, -.27), (.315, .29), (.215, .29), (0, -.03), (-.215, .29), (-.315, .29)]; T = [(0, 1, 2, 12), (2, 11, 12), (2, 3, 10, 11), (3, 4, 10), (4, 5, 9, 10), (5, 8, 9), (5, 6, 7, 8)]
    n = len(m); G.add([(x, y, Z+z) for y in (-.045, .045) for x, z in m], [np.array([t]) for t in T]+[np.array([[n+i for i in t][::-1]]) for t in T]+[np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)])], 'mja', L=9)
def cadre_plan():   # le porte-plan : la fenêtre du plan est posée par le jeu (1,06 × 1,30, centrée à 1,62 m)
    G.objet(N('m_tplan')); [bt(s*.60-.03, s*.60+.03, -.03, .03, 0, 2.45, 'fev', .008) for s in S2]; bt(-.63, .63, -.055, .055, .90, 2.62, 'fev', .02); [bt(-.565, .565, *sorted((q*.05, q*.066)), .955, 2.565, 'fev2', .004) for q in S2]
    LOIN or [bt(a, b, *sorted((q*.055, q*.080)), c, d, 'ino_', .004) for q in S2 for a, b, c, d in ((-.575, -.548, .945, 2.575), (.548, .575, .945, 2.575), (-.575, .575, .945, .968), (-.575, .575, 2.552, 2.575))]
def lampes():
    G.objet(N('lum_trem')); [lz(-.09, .09, y, y+1.0, ZF+2.14, ZF+2.20, 'neo_', .02, L=9) for y in (3.5, 5.6)]; lz(-.5, .5, 3.13, 3.17, ZF+2.30, ZF+2.36, 'neo_', .01, L=9)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(5); sculpt.FIN = .5 if (loin or MOB) else 1.; tremie(); couloir(); mat_m(); cadre_plan(); lampes()
tout(False); tout(True)
if __name__ == '__main__': finition('tremie', sols=dict(m_trem=None), vu=('i_trem', 'lum_trem', 'lum_tmat'), r_l=.05, clair=.0)

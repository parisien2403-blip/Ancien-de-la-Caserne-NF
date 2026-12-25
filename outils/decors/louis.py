# Louis XIII à cheval, en marbre blanc (Dupaty et Cortot, 1825), au milieu de la place des Vosges : le roi à la romaine, couronné de laurier, la main tendue ; le tronc d'arbre sous le cheval ; le piédestal
#   python louis.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut ; le cheval est celui du parvis de Notre-Dame (parvis.py), le cavalier est neuf
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); src_ = open(ICI+'/cavaliers.py').read(); exec(open(ICI+'/parvis.py').read().split("def statue():")[0])
for n, c in (('mb', '#f6f1e6'), ('mb2', '#ece5d6'), ('mb3', '#fffaf0'), ('soc', '#c9c2b2'), ('pie', '#efe7d6')): mat(n, c, tex='taille', ech=2.2)
mat('dorl', '#c9a046'); FT = '/usr/share/fonts/truetype/liberation/'; exec("def lettres("+open(ICI+'/hauteville.py').read().split('\ndef lettres(')[1].split('\n# ----')[0]); n5 = lambda a, b=5: a if not LOIN and not MOB else b
def cavalier_roi(g):   # le torse cuirassé, les bras : le droit tendu, la main ouverte ; le gauche aux rênes ; les jambes nues à la romaine
    E, M, C = g.ell, g.meche, g.cone
    E((0, .02, 1.72), (.23, .19, .15), .06); E((0, .02, 1.95), (.205, .145, .25), .08); E((0, .02, 2.11), (.26, .150, .12), .07); C((0, .0, 2.18), (0, -.02, 2.34), .080, .070, .05)
    for s in S2:
        E((s*.10, -.10, 2.05), (.095, .05, .075), .04); E((s*.27, .02, 2.14), (.11, .11, .10), .05); C((s*.13, -.02, 1.66), (s*.36, -.36, 1.50), .125, .092, .05); C((s*.36, -.36, 1.50), (s*.385, -.20, 1.08), .080, .050, .03); E((s*.370, -.39, 1.49), (.070, .065, .075), .03); E((s*.405, -.14, 1.28), (.045, .06, .11), .03); C((s*.385, -.18, 1.02), (s*.40, -.41, .985), .050, .034, .03)
        for q in range(6): a = q/5; C((s*(.10+.20*a), -.13+.20*a, 1.72), (s*(.17+.24*a), -.27+.26*a, 1.53-.04*a), .034, .030, .012)   # les lambrequins de cuir
        for q in range(4): a = (q-1.5)*.45; C((s*.29+s*.06*math.cos(a), .02+.09*math.sin(a), 2.10), (s*.33+s*.08*math.cos(a), .02+.12*math.sin(a), 1.98), .028, .024, .01)
        for q in range(3): M([(s*.36, -.27+.02*q, 1.12+.10*q), (s*.44, -.20, 1.14+.10*q), (s*.40, -.12, 1.15+.10*q)], .012, .012)   # les brodequins lacés
    C((-.27, .02, 2.14), (-.50, -.16, 2.03), .076, .062, .03); C((-.50, -.16, 2.03), (-.60, -.50, 2.17), .058, .040, .02); E((-.61, -.56, 2.19), (.040, .065, .026), .02)
    for q in range(4): C((-.585-.018*q, -.60, 2.195), (-.580-.022*q, -.70+.012*abs(q-1.5), 2.20), .012, .009, .008)
    C((-.57, -.55, 2.20), (-.53, -.61, 2.23), .014, .010, .01); C((.27, .02, 2.13), (.42, -.06, 1.86), .076, .060, .03); C((.42, -.06, 1.86), (.16, -.38, 1.78), .056, .040, .02); poing(g, (.12, -.41, 1.78), 1, .048)
    M([(-.17, -.13, 1.86), (0, -.17, 1.84), (.17, -.13, 1.86)], .016, .02); E((0, -.165, 2.0), (.045, .02, .055), .02)   # la ceinture, l'emblème de la cuirasse
def tete_roi(g):   # le visage, la moustache et la mouche à la mode du roi
    visage(g, False, False); M = g.meche
    for s in S2: M([(s*.03, -.88, -.27), (s*.17, -.84, -.30), (s*.34, -.72, -.24), (s*.40, -.66, -.14)], [.045, .06, .045, .012], .02)
    M([(0, -.78, -.58), (0, -.80, -.72), (0, -.72, -.92)], [.05, .075, .015], .02)
def roi():
    G.objet(N('louis'))
    with G.at(0, 0, 0, sc=1.72):
        glaise('cheval', ((-.52, -1.72, -.02), (.52, 1.42, 2.42)), .024, 9000, cheval, 'mb'); glaise('roi', ((-.80, -.80, .88), (.62, .45, 2.46)), .020, 8000, cavalier_roi, 'mb')
        with G.at(0, -.045, 2.435, sc=.135, rz=-.18):
            glaise('teteL', ((-1.1, -1.2, -1.7), (1.1, 1.0, 1.15)), .050, 4000, tete_roi, 'mb', ang=70)
            for s in S2:   # la couronne de laurier
                for q in range(n5(11, 6)): a = .25+q*.24; p = np.array([s*.80*math.sin(a), -.80*math.cos(a)+.05, .62+.05*math.sin(q)]); feuille(p, (s*math.cos(a)*.6+s*.35*math.sin(a), math.sin(a)*.7-.2*math.cos(a), .55*(1 if q % 2 else -.05)), .36, .17, 'mb3')
                for q in range(n5(9, 4)): lisr([(s*.60, .10+.05*q, .35-.1*q), (s*(.78+.04*math.sin(q*2)), .20+.04*q, -.10-.1*q), (s*(.66+.06*math.cos(q*3)), .16+.05*q, -.62-.07*q)], [.09, .12, .05], 'mb2', n5(7, 4), 3)   # les longues boucles
        def manteau(u, v): t = (u-.5)*2; w = v**.85; pl_ = math.sin(t*13+1.2*v)*(.012+.045*v); a = t*(1.25+.15*w); R = .23+.25*w; return (R*math.sin(a)*(1+pl_*.6)-.02, .10+.80*w*(1-.12*t*t)+.03*math.cos(a)+pl_*math.cos(a)*.6, 2.20-.62*w**1.05-(1-math.cos(a))*(.05+.50*w)+pl_*.75*math.cos(a))
        drap(manteau, n5(46, 16), n5(18, 6), 'mb2'); ruban([manteau(u, 1.) for u in np.linspace(0, 1, n5(24, 9))], .018, 'mb3', k=2); lisr([(-.24, -.02, 2.20), (-.06, -.14, 2.17), (.12, -.12, 2.20), (.24, .0, 2.21)], [.045, .055, .05, .045], 'mb2', n5(8, 5), 4); boule(-.20, -.10, 2.20, .045, 'mb3', nu=10, nv=7)
        def tapis(u, v): t = (u-.5)*2; a = t*1.62; return ((.375+.02*abs(t))*math.sin(a), -.24+.56*v, 1.215+.40*math.cos(a)-(abs(t) > .6)*(abs(t)-.6)*.55)
        drap(tapis, n5(24, 10), n5(6, 3), 'mb2', .02); [ruban([tapis(u, v) for u in np.linspace(0, 1, n5(14, 7))], .014, 'mb3', k=1) for v in (.03, .97)]
        for s in S2: ruban([(0, -1.085, 2.185), (s*.112, -1.12, 2.10), (s*.128, -1.27, 1.86), (s*.098, -1.43, 1.60)], .013, 'mb3'); ruban([(0, -1.475, 1.735), (s*.098, -1.41, 1.70), (s*.095, -1.33, 1.63), (0, -1.33, 1.60)], .012, 'mb3'); ruban([(s*.098, -1.43, 1.60), (s*.20, -1.06, 1.60), (s*.215, -.72, 1.74), (.12+s*.04, -.42, 1.78)], .013, 'mb3'); ruban([(0, -.880, 1.26), (s*.18, -.80, 1.30), (s*.325, -.52, 1.36), (s*.345, -.22, 1.42)], .023, 'mb3')
        # le tronc d'arbre qui porte le ventre du cheval ; la terrasse de marbre
        n = n5(16, 8); nappe([[(r*(1+.12*math.sin(3*a+z*4)+.06*math.sin(7*a))*math.cos(a)+.04*math.sin(z*5), .06+r*(1+.12*math.sin(3*a+z*4))*math.sin(a), z) for a in np.arange(n)*2*pi/n] for z, r in ((0, .30), (.10, .22), (.35, .17), (.65, .16), (.95, .20))], 'mb2', ferme=True, vers='d', L=9); LOIN or [lisr([(0, .06, .42), (s*.18, .10, .60), (s*.24, .12, .82)], [.07, .05, .035], 'mb2', 7, 3) for s in S2]
        R = np.random.default_rng(3); LOIN or [feuille((.17*math.cos(a), .06+.17*math.sin(a), z), (math.cos(a), math.sin(a), .4), .15, .09, 'mb3') for a, z in zip(R.uniform(0, 6.3, 34), R.uniform(.25, .9, 34))]; bx(-.62, .62, -1.35, 1.25, -.13, .02, 'mb2', .04)
def socle():
    G.objet(N('socle')); b_ = lambda a, b, z0, z1, m='pie', e=.02: bx(-a, a, -b, b, z0, z1, m, e)
    b_(2.75, 3.9, 0, .22, 'soc', .04); b_(2.42, 3.55, .22, .44, 'soc', .04); b_(2.1, 3.2, .44, .66, 'soc', .04); P = [(1.95, .66), (1.95, .86), (1.88, .92), (1.90, .98), (1.74, 1.06), (1.70, 1.14), (1.62, 1.18), (1.62, 3.62), (1.70, 3.66), (1.72, 3.74), (1.88, 3.84), (1.98, 3.92), (1.98, 4.06), (1.86, 4.12), (1.70, 4.16), (1.2, 4.18), (0, 4.18)]
    nappe([[(sx*a, sy*(a+1.05 if a > 0 else 0), z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for a, z in P], 'pie', ferme=True, vers='d', L=1.2); LOIN or None
    if LOIN: return
    for rz, l, d in ((0, 1.62, 2.67), (pi, 1.62, 2.67), (pi/2, 2.67, 1.62), (-pi/2, 2.67, 1.62)):
        with G.at(0, 0, 0, rz=rz):
            with G.at(0, -d, 0): profil([(-l+.22, 1.42), (l-.22, 1.42), (l-.22, 3.40), (-l+.22, 3.40)], [(0, 0), (0, .035), (.04, .05), (.08, .02), (.12, .005)], 'mb3', L=9)
            if l < 2:   # devant, derrière : le cartel de marbre et les lettres d'or
                with G.at(0, -d, 0): bx(-1.02, 1.02, -.05, .02, 1.75, 3.05, 'mb3', .02); lettres('LOUIS XIII', 0, -.05, 2.42, .26, .012, 'dorl', 'LiberationSerif-Bold.ttf', 1.05, 9); lettres('ROI DE FRANCE', 0, -.05, 2.13, .13, .010, 'dorl', 'LiberationSerif-Bold.ttf', 1.1, 9); lettres('ET DE NAVARRE', 0, -.05, 1.92, .13, .010, 'dorl', 'LiberationSerif-Bold.ttf', 1.1, 9); [lisr([(s*.15, -.04, 3.12), (s*.55, -.05, 3.25), (s*.98, -.04, 3.12)], [.03, .045, .02], 'mb3', 7, 4) for s in S2]; [feuille((s*(.2+.13*q), -.05, 3.16+.02*q), (s*.8, -.15, .6*(1 if q % 2 else -.6)), .20, .09, 'mb3') for s in S2 for q in range(6)]; boule(0, -.06, 3.18, .09, 'mb3', (1, .6, 1), 12, 8)
            else:   # les longs côtés : la guirlande de laurier et les fleurs de lys
                with G.at(0, -d, 0):
                    for a, b in ((-1.9, 0), (0, 1.9)):
                        Q = [(a+(b-a)*t, -.08-.05*math.sin(pi*t), 2.95-.62*math.sin(pi*t)) for t in np.linspace(0, 1, 23)]; R = np.random.default_rng(int(a*10+40)); tube(Q, [.03+.06*math.sin(pi*i/22) for i in range(23)], 'mb2', 7, L=9); [feuille(np.array(q)+R.normal(0, .02, 3), (R.normal(0, .8), -.8, R.normal(-.2, .7)), .19, .09, 'mb3') for q in Q for _ in range(4)]
                    for x in (-1.9, 0, 1.9): lathe(0, 0, 0, [(0, 0)], 'mb') if 0 else boule(x, -.07, 2.98, .12, 'mb3', (1, .5, 1), 14, 9); lisr([(x, -.06, 2.9), (x-.06, -.06, 2.6), (x-.02, -.05, 2.3)], [.03, .045, .01], 'mb2', 6, 3); lisr([(x, -.06, 2.9), (x+.08, -.06, 2.65), (x+.05, -.05, 2.36)], [.03, .045, .01], 'mb2', 6, 3)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; roi(); socle()
tout(False); tout(True)
exec(src_[src_.index("if __name__ == '__main__':"):].replace('cavaliers', 'louis'))

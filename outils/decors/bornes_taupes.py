"""Tape-Taupes : la taupe et le petit nuage, avant et après le coup, le trou, le maillet, le pré."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
def cadre(l=3.0): studio(cle='#fff4e0', bord1='#fff0a0', bord2='#a0e0ff', f=1.1); camera((0, -10, 2.2), (0, 0, 0), larg=l)
if 'lutins' in Q:
    P = Planche('taupes')
    for v in (0, 1):
        neuf(64); cadre(); M = mat('#8a5634', .6, sss=.2, duvet=.8, bruit=.25, be=16); C = mat('#e8b88a', .5, sss=.3, duvet=.4); blob(M, [(0, 0, -.9, .80, 0, 0, .25, .66), (-.52, 0, .62, .16), (.52, 0, .62, .16)], .12, None, .045); sph(C, (0, -.55, -.10), (.44, .34, .32)); sph(mat('#ff4a78', .2, sss=.4, vernis=1), (0, -.92, .04), (.17, .15, .14)); sph(mat('#ffffff', e=2), (-.05, -1.05, .10), .03)
        if v:
            for s in (-1, 1): [tube(mat('#1a1020', .4), [(s*.30-.13, -.72, .30+q*.13), (s*.30+.13, -.72, .30-q*.13)], .035) for q in (-1, 1)]
            bouche(None, (0, -.86, -.26), .13, .11, 0); [etoile(mat('#ffd23c', .2, e=.8, vernis=1), .20, ep=.1, p=G(l=(.82*sin(a), -.5*cos(a), 1.10))) for a in (-1.2, 0, 1.2)]
        else: [oeil(None, (s*.27, -.64, .30), .19, '#2a1408', (-s*.2, -.2)) for s in (-1, 1)]; bouche(None, (0, -.80, -.24), .15, .06); [boite(mat('#fffbe8', .2, vernis=1), (s*.052, -.92, -.25), (.09, .05, .13), bis=.02) for s in (-1, 1)]
        for s in (-1, 1): [tube(C, [(s*.62, -.55, -.62), (s*(.66+.07*q), -.82, -.52), (s*(.64+.07*q), -.95, -.66)], [.10, .07, .03]) for q in (-1, 0, 1)]
        [tube(mat('#3a2010', .5), [(s*.34, -.78, -.06+q*.08), (s*.80, -.80, -.04+q*.16)], .012) for s in (-1, 1) for q in (-1, 0, 1)]; P.met(f't{v}', rendu(190, 190))
        neuf(64); cadre(); nuage(mat('#ffffff', .5, sss=.4, duvet=.4, e=.08), G(e=.98))
        for s in (-1, 1): oeil(None, (s*.28, -.74, .12), .20, '#2a62e0', (0, 0), mat('#ffffff', .5, sss=.4) if v else None, .5, -s*.4); sph(mat('#ff9ab8', .6, sss=.4), (s*.56, -.68, -.18), (.13, .04, .08))
        (bouche(None, (0, -.74, -.30), .12, .14, 0) if v else bouche(None, (0, -.74, -.26), .17, .10)); [sph(mat('#5ac0ff', .05, vernis=1, e=.3), (s*.40, -.86, -.16), (.07, .05, .12)) for s in (-1, 1)] if v else None; P.met(f'n{v}', rendu(190, 190))
    T = noeuds('#6a3c1c', '#a86a38', 5, .9, 1.4); rs = np.random.default_rng(2)
    for nom in ('trou', 'bord'):
        neuf(64); studio(cle='#fff4e0', f=1.1); camera((0, -10, 5.2), (0, 0, 0), larg=3.0); T = noeuds('#6a3c1c', '#a86a38', 5, .9, 1.4); rs = np.random.default_rng(2); av = nom == 'bord'
        A = np.linspace(pi*1.02, pi*1.98, 11) if av else np.linspace(0, 2*pi, 24)[:-1]; blob(T, [(1.12*cos(a), .82*sin(a), .02+rs.uniform(-.04, .05), rs.uniform(.17, .25)) for a in A], .10, None, .035)
        if not av: sph(mat('#120804', 1), (0, 0, -.10), (1.08, .78, .06))
        for a in A[::2]: g = G(l=(1.30*cos(a), .98*sin(a), 0)); [tube(mat(['#4aa83a', '#7ad04a'][q % 2], .6), [(0, 0, -.05), (rs.uniform(-.06, .06), 0, .15), (rs.uniform(-.18, .18), -.05, .28)], [.03, .025, .005], g) for q in range(4)]
        P.met(nom, rendu(230, 170), True)
    neuf(64); studio(bord1='#ffd060'); camera(larg=3.0); g = G(l=(0, 0, .5)); cyl(noeuds('#b87038', '#e8a860', 5, .5, .3, axe=(1, 1, .2)), (0, 0, -.9), .10, .13, 1.7, g, bis=.03); cyl(mat('#e8263a', .2, vernis=1), (0, 0, 0), .46, h=1.3, p=g, r=(0, pi/2, 0), bis=.10); [tore(mat('#ffd23c', .2, .8), (s*.48, 0, 0), .465, .055, g, (0, pi/2, 0)) for s in (-1, 1)]; etoile(mat('#ffffff', .2, vernis=1, e=.3), .26, ep=.1, p=g, l=(0, -.46, 0)); P.met('m', rendu(180, 180)); P.finir()
if 'fond' in Q:
    rs = np.random.default_rng(8); S = neuf(80); ciel([(0, '#eafaff'), (.62, '#bfeaff'), (1, '#3a9af0')], .85); soleil((.75, .45, .3), '#fff0c8', 3.4); camera((0, -14, 9.0), (0, 2.2, 0), persp=.80); H_ = noeuds('#4aa82e', '#86d848', 1.3, .85, .5)
    n = 60; V = [((i/n-.5)*60, -12+j/n*60, .14*sin(i*.9)*cos(j*.7)+(max(0, j/n*60-24)**1.25)*.10*(1+.5*sin(i*.35))) for j in range(n+1) for i in range(n+1)]; maille(V, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)], H_)
    G1, G2 = mat('#3f9a2a', .7), mat('#a0e058', .7)
    for i in range(2200): x, y = rs.uniform(-9, 9), rs.uniform(-9, 9); h = rs.uniform(.12, .34); a = rs.uniform(-.1, .1); maille([(x-.03, y, 0), (x+.03, y, 0), (x+a, y, h)], [(0, 1, 2)], G1 if i % 2 else G2, lisse=False)
    for i in range(90):
        x, y = rs.uniform(-8.5, 8.5), rs.uniform(-8.5, 9.5); c = ['#ffffff', '#ff6a9a', '#ffd23c', '#b08aff'][i % 4]; g = G(l=(x, y, .30), r=(.5, 0, rs.uniform(0, 3)), e=.8); [sph(mat(c, .5, sss=.3), (.10*cos(a), .10*sin(a), 0), (.07, .07, .03), g, n=10) for a in np.arange(5)*2*pi/5]; sph(mat('#ffb01c', .4), (0, 0, .02), .055, g, n=10)
    B = mat('#ffffff', .5, vernis=.3)
    for x in np.arange(-11, 11.1, 1.0): plaque(B, [(-.30, 0), (.30, 0), (.30, 1.5), (0, 1.95), (-.30, 1.5)], .12, G(l=(x, 11.5, .1)), .03)
    [boite(B, (0, 11.65, z), (24, .10, .22)) for z in (.6, 1.25)]
    for x, y, e in [(-9, 17, 2.2), (-4.6, 21, 2.6), (5.2, 19, 2.6), (9.6, 16, 2.0), (0, 25, 2.6)]: cyl(mat('#7a4a28', .8), (x, y, e*.5), e*.13, h=e*1.2); blob(noeuds('#2a8a34', '#80d84a', 3, .8, .8), [(rs.uniform(-.7, .7), rs.uniform(-.5, .5), rs.uniform(-.4, .8), .52) for _ in range(12)], .1, None, .06, l=(x, y, e*1.6), e=e)
    fond('taupes-fond', rendu(720, 960, True))

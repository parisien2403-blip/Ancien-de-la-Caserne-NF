"""Turbo Nuage : le cabriolet rouge et son pilote-nuage, les voitures à doubler (vues de l'arrière, sous trois angles), les bords de route, la baie au couchant."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
def roue(g, x, y, r=.42, l=.34, br=0):
    q = G(g, (x, y, r), (0, pi/2, br)); cyl(mat('#16151b', .7), h=l, r1=r, p=q, bis=.07); [cyl(mat('#c8ccd8', .25, .9), (0, 0, s*l*.40), r*.58, h=l*.25, p=q, bis=.02) for s in (-1, 1)]
def auto(col, ouvert=False, k=0, br=0, roulis=0):
    g = G(r=(0, 0, 0)); M = mat(col, .16, vernis=1, e=.04); C = mat('#e4e8f2', .15, .9); N = mat('#17161d', .5); V = mat('#1b2a48', .05, vernis=1); b = G(g, (0, 0, .12), (0, roulis, 0)); hk = [.0, .0, .18, .0][k]
    for x in (-.86, .86): roue(g, x, -1.35); roue(g, x, 1.45, br=br)
    boite(M, (0, 0, .50), (2.02, 4.4, .56), b, bis=.24, seg=6); boite(M, (0, -.1, .72), (1.88, 4.1, .34), b, bis=.16, seg=5); [boite(M, (s*.92, y, .56), (.30, 1.15, .52), b, bis=.14, seg=5) for s in (-1, 1) for y in (-1.35, 1.45)]
    if ouvert:
        boite(N, (0, .15, .90), (1.40, 1.6, .10), b, bis=.04); [boite(mat('#f0dcb8', .5, vernis=.3), (s*.38, -.42, 1.02), (.58, .24, .56), b, bis=.12, seg=5) for s in (-1, 1)]; boite(mat('#a8dcff', .03, vernis=1, e=.05), (0, .98, 1.12), (1.50, .05, .42), b, (-.5, 0, 0), .03); tube(C, [(-.78, .92, .86), (-.74, 1.08, 1.32), (.74, 1.08, 1.32), (.78, .92, .86)], .035, b)
        n = G(b, (-.38, -.05, 1.44), e=.40); nuage(mat('#ffffff', .5, sss=.3, e=.10), n, k=.1, pas=.07); tore(mat('#7a4a24', .5), (0, 0, .24), .98, .10, n); etoile(mat('#ffd23c', .3, vernis=1), .3, ep=.2, p=n, l=(0, -1.0, .0)) if 0 else None
        for q in (0, 1): tube(mat('#ffd23c', .4, sss=.2), [(.0, -.25, 1.10), (.12, -.75, 1.22+.05*q), (.10+.2*q, -1.2, 1.16+.12*q), (.32+.15*q, -1.65, 1.34)], [.07, .09, .09, .02], b)
    else:
        boite(M, (0, -.25, 1.12+hk/2), (1.56, 2.1+hk, .62+hk), b, bis=.24, seg=6); boite(V, (0, -1.27-hk*.5, 1.16+hk/2), (1.26, .12, .34+hk*.6), b, (-.30, 0, 0), .07); [boite(V, (s*.76, -.2, 1.16+hk/2), (.08, 1.5, .30), b, bis=.05) for s in (-1, 1)]
        if k == 0: boite(M, (0, -1.98, 1.14), (1.86, .34, .07), b, (.12, 0, 0), .03); [boite(N, (s*.7, -1.95, 1.0), (.08, .2, .28), b, bis=.02) for s in (-1, 1)]
        if k == 1: [boite(mat('#ffffff', .2, vernis=1), (s*.22, -.2, 1.44), (.16, 2.0, .02), b, bis=.005) for s in (-1, 1)]; [boite(mat('#ffffff', .2, vernis=1), (s*.22, -2.215, .78), (.16, .02, .20), b, bis=.005) for s in (-1, 1)]
        if k == 2: [tube(C, [(s*.6, .5, 1.72), (s*.6, -1.0, 1.72)], .03, b) for s in (-1, 1)]; boite(mat('#7a4a28', .6), (-.1, -.3, 1.92), (.9, .8, .30), b, bis=.06); boite(mat('#3a7a5a', .6), (.2, .2, 1.86), (.7, .4, .22), b, bis=.05)
        if k == 3: boite(mat('#ffd23c', .3, e=1.2), (0, -.1, 1.52), (.62, .22, .20), b, bis=.05)
    for s in (-1, 1): boite(mat('#ff2a2a', .15, e=2.4, vernis=1), (s*.74, -2.21, .66), (.36, .08, .17), b, bis=.05); boite(mat('#ffb040', .2, e=1.0, vernis=1), (s*.50, -2.21, .66), (.10, .07, .15), b, bis=.03); cyl(C, (s*.52, -2.22, .24), .075, h=.24, p=b, r=(pi/2, 0, 0), n=20)
    boite(C, (0, -2.24, .40), (1.96, .16, .13), b, bis=.06); boite(mat('#ffd84a', .4, e=.2), (0, -2.24, .62), (.52, .04, .17), b, bis=.02); return g
if 'lutins' in Q:
    P = Planche('course')
    for i in range(5): neuf(64); studio(cle='#ffe0b0', bord1='#ff7a5a', bord2='#7ab8ff', f=1.3); camera((0, -11, 4.0), (0, 0, .82), larg=4.1); a = (i-2)/2; auto('#e81f2e', True, br=-a*.45, roulis=a*.05).met(r=(0, 0, -a*.27)); P.met(f'h{i}', rendu(310, 236))
    for k, c in enumerate(['#2a62f0', '#1fb86a', '#ffb81c', '#f0eef8']):
        for i in range(3): neuf(48); studio(cle='#ffe0b0', bord1='#ff7a5a', bord2='#7ab8ff', f=1.3); camera((0, -11, 3.6), (0, 0, .82), larg=3.95); auto(c, k=k).met(r=(0, 0, (i-1)*.24)); P.met(f'v{k}_{i}', rendu(256, 200))
    def pose(nom, f, w=2.6, h=240, z=1.2, l=200): neuf(48); studio(cle='#ffe0b0', bord1='#ff7a5a', bord2='#ff9ad0', f=1.25); camera((0, -10, z+1.0), (0, 0, z), larg=w); f(); P.met(nom, rendu(l, h), True)
    def palmier():
        T = noeuds('#8a5a34', '#d09a60', 3, .8, .9, axe=(1, 1, 5)); tube(T, [(0, 0, -.1), (.10, 0, .7), (.02, 0, 1.5), (-.20, 0, 2.3)], [.17, .12, .10, .09]); F = mat('#2fae4a', .45, sss=.2, vernis=.3); F2 = mat('#7ad84a', .45, sss=.2, vernis=.3)
        for i in range(11):
            a = i*2*pi/11; g = G(l=(-.20, 0, 2.32), r=(0, 0, a)); d = .25*(i % 3); n = 12; V = []; Fc = []
            for q in range(n+1): u = q/n; x = u*1.15; z = .34*sin(u*2.4)*(1+d*.4)-u*u*(.75+d*.7); w = .20*sin(pi*min(1, u*.9+.08))*(1-.25*(q % 2)); V += [(x, -w, z-.05), (x, 0, z+.03), (x, w, z-.05)]
            for q in range(n): Fc += [(q*3, q*3+3, q*3+4, q*3+1), (q*3+1, q*3+4, q*3+5, q*3+2)]
            maille(V, Fc, F if i % 2 else F2, g)
        [sph(mat('#7a4a24', .4, vernis=.4), (-.20+.15*sin(a), -.15*cos(a), 2.16), .11) for a in (-.9, .2, 1.4)]
    pose('palmier', palmier, 3.1, 250, 1.35, 250)
    for q, s in (('fg', -1), ('fd', 1)):
        def fleche(s=s): [cyl(mat('#d8dce8', .3, .8), (x, .1, .4), .05, h=.9) for x in (-.7, .7)]; boite(mat('#c8102e', .25, vernis=.8), (0, 0, 1.05), (2.2, .10, .82)); [plaque(mat('#ffffff', .3, e=.5), [(s*(x+px), 1.05+pz) for px, pz in [(-.18, .30), (.02, .30), (.24, 0), (.02, -.30), (-.18, -.30), (.04, 0)][::s]], .06, l=(0, -.07, 0), bis=.01) for x in (-.62, 0, .62)]
        pose(q, fleche, 2.6, 140, .75, 210)
    def buisson(): blob(noeuds('#1f8a3a', '#6ad84a', 5, .7, .8), [(x, 0, .3+z, .36) for x, z in ((-.6, 0), (-.2, .2), (.25, .25), (.65, 0), (0, -.05))], .08, None, .04); [sph(mat(c, .4, sss=.3, e=.2), (x, -.36, z), .09) for x, z, c in ((-.5, .35, '#ff5a9a'), (-.1, .62, '#ffd23c'), (.3, .40, '#ff5a9a'), (.62, .30, '#ffffff'), (.05, .22, '#ffd23c'))]
    pose('buisson', buisson, 2.5, 120, .4, 180)
    def reverbere(): C = mat('#2a3a6a', .3, .4, vernis=.7); tube(C, [(0, 0, 0), (0, 0, 2.2), (.15, 0, 2.55), (.6, 0, 2.6)], .05); cyl(C, (0, 0, .15), .16, .08, .3); sph(mat('#fff0b0', .2, e=5), (.62, 0, 2.48), (.20, .16, .12)); sph(C, (.62, 0, 2.56), (.24, .2, .10))
    pose('lampe', reverbere, 3.0, 250, 1.35, 150)
    def ballon(): nuage(mat('#ffffff', .4, sss=.3, e=.1), G(l=(0, 0, 1.75), e=.72)); [oeil(None, (s*.22, -.55, 1.80), .15) for s in (-1, 1)]; bouche(None, (0, -.52, 1.55), .13, .08); [tube(mat('#f0dcb8', .6), [(s*.4, 0, 1.3), (s*.24, 0, .72)], .018) for s in (-1, 1)]; boite(noeuds('#a8683a', '#e0a860', 9, .7, .8), (0, 0, .55), (.55, .5, .38), bis=.08)
    pose('ballon', ballon, 2.7, 220, 1.35, 200)
    P.finir()
if 'fond' in Q:
    rs = np.random.default_rng(12); S = neuf(100); ciel([(0, '#ffd890'), (.30, '#ff9a5a'), (.55, '#e8508a'), (.80, '#7a3ab0'), (1, '#33207a')]); camera((0, -30, 2.0), (0, 0, 4.55), persp=.72); sph(mat('#fff4c8', e=4), (4.6, 60, 5.4), 3.0); soleil((1.45, 0, 2.9), '#ffb070', 3.5); soleil((.9, .3, -.4), '#ff9ac0', 1.2)
    boite(noeuds('#c85a8a', '#ffc890', .25, .12, .5, axe=(.3, 3, 1)), (0, 40, -.2), (120, 80, .4), bis=0)
    for x, y, e, h in [(-15, 46, 5, 5.2), (-9, 52, 5, 7.5), (-3, 56, 4, 4.4), (12, 54, 5, 5.6), (17, 48, 5, 7.6), (22, 50, 5, 5)]: r2 = rs; blob(noeuds('#5a2a7a', '#b05a90', .8, .9, .8), [(r2.uniform(-1, 1)*(1-q/9), 0, q*.18, .62*(1-q/9.5)+.05) for q in range(9) for _ in range(2)], .08, None, .06, l=(x, y, -.5), e=(e, 2, h/1.75))
    for i in range(46):
        x = rs.uniform(-15, 3) if i < 34 else rs.uniform(8, 15); h = rs.uniform(1.0, 4.2)*(1.35 if -9 < x < -3 else .8); w = rs.uniform(.6, 1.2); y = rs.uniform(16, 30); g = G(l=(x, y, 0)); boite(mat(['#6a3a8a', '#8a4a90', '#4a3a8a', '#a85a88'][i % 4], .5), (0, 0, h/2), (w, .8, h), g, bis=.03)
        for a in range(int(w/.24)):
            for b in range(int(h/.34)):
                if rs.random() < .55: boite(mat(['#ffd878', '#fff0c0', '#ff9a6a'][int(rs.integers(3))], .4, e=2.6), ((a+.5)*.24-w/2+.02, -.41, .24+b*.34), (.11, .02, .17), g, bis=0)
    M = mat('#ffd0d8', .9, e=.10)
    for x, y, z, e in [(-9, 44, 12.4, 2.2), (6, 50, 14.0, 2.4), (13, 44, 10.6, 1.7), (-3, 55, 9.6, 1.7), (-15, 50, 10, 1.6)]: blob(M, [(rs.uniform(-1.4, 1.4), 0, rs.uniform(-.2, .25), rs.uniform(.2, .45)) for _ in range(11)], .1, None, .05, l=(x, y, z), e=(e*1.2, e, e*.8))
    fond('course-fond', rendu(1080, 420, True))
if 'moto' in Q:
    P = Planche('moto')
    for i in range(5):
        neuf(64); studio(cle='#ffe0b0', bord1='#ff7a5a', bord2='#7ab8ff', f=1.3); camera((0, -11, 3.4), (0, 0, 1.0), larg=3.4); a = (i-2)/2; g = G(r=(0, a*.62, -a*.16)); B_ = mat('#1a5af0', .14, vernis=1); C = mat('#e4e8f2', .15, .9); N = mat('#17161d', .5)
        for y in (-1.05, 1.15): cyl(N, (0, y, .50), .50, h=.34, p=g, r=(0, pi/2, 0), bis=.13); [cyl(C, (s*.13, y, .50), .30, h=.10, p=g, r=(0, pi/2, 0), bis=.02) for s in (-1, 1)]
        blob(B_, [(0, -1.1, 1.05, .20, 0, -.5, 1.0, .30), (0, .2, 1.1, .38, 0, .9, 1.05, .30)], .15, g, .05); boite(N, (0, -.55, 1.28), (.42, 1.0, .16), g, bis=.07); [tube(C, [(s*.30, .4, .45), (s*.36, -.4, .42), (s*.40, -1.35, .62)], [.07, .08, .11], g) for s in (-1, 1)]; boite(mat('#ff2a2a', e=2.6), (0, -1.36, 1.10), (.34, .08, .13), g, bis=.04); boite(mat('#ffd84a', .4, e=.2), (0, -1.42, .84), (.36, .04, .22), g, bis=.02); boite(N, (0, -1.38, .72), (.30, .10, .5), g, bis=.04)
        tube(C, [(-.62, .55, 1.62), (-.2, .75, 1.55), (.2, .75, 1.55), (.62, .55, 1.62)], .05, g); [cyl(N, (s*.62, .53, 1.62), .075, h=.24, p=g, r=(0, pi/2, 0)) for s in (-1, 1)]; [sph(C, (s*.66, .70, 1.86), (.13, .05, .10), g) for s in (-1, 1)]
        n = G(g, (0, -.28, 1.86), e=.58); W_ = mat('#ffffff', .5, sss=.3, e=.10); nuage(W_, n, k=.1, pas=.06); tore(mat('#ffd23c', .3, vernis=1), (0, 0, .22), 1.0, .10, n); etoile(mat('#ffd23c', .3, vernis=1), .3, ep=.1, p=n, l=(0, 1, 0))
        for s in (-1, 1): tube(W_, [(s*.42, -.2, 1.75), (s*.66, .15, 1.62), (s*.62, .5, 1.62)], [.15, .12, .13], g); tube(mat('#2a2a50', .5), [(s*.22, -.45, 1.40), (s*.44, .05, 1.10), (s*.36, -.20, .62)], [.17, .15, .12], g); sph(mat('#e8203c', .3, vernis=.6), (s*.36, -.16, .50), (.13, .24, .12), g)
        [tube(mat('#e8203c', .4, sss=.2), [(0, -.75, 1.75), (.10*q, -1.2, 1.86), (.22*q+.1, -1.7, 1.78+.1*q), (.30*q+.1, -2.1, 1.95)], [.08, .10, .10, .02], g) for q in (0, 1)]; P.met(f'h{i}', rendu(250, 250))
    P.finir()

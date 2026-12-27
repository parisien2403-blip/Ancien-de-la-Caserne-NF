"""Le Donjon des Nuages : le petit chevalier, les trois fantômes, la pièce d'or, la salle aux torches."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
def cadre(l=3.0): studio(cle='#ffd8a0', bord1='#ff9a4a', bord2='#6a8aff', f=1.25); camera((0, -9, 4.6), (0, 0, 0), larg=l)
if 'lutins' in Q:
    P = Planche('donjon')
    for d, ang in enumerate((0, pi/2*.8, pi)):   # de face, de côté, de dos
        for i in range(4):
            neuf(48); cadre(3.3); t = i/4*2*pi; g = G(l=(0, 0, .06*abs(sin(t))), r=(0, .05*sin(t), ang)); A = mat('#c8d2e4', .22, .85); N = mat('#ffffff', .5, sss=.35, e=.08); O = mat('#ffc83a', .2, .85); nuage(N, g, e=(.86, .86, .74), l=(0, 0, -.12))
            H = tour(A, [(0, 1.02), (.30, .98), (.56, .80), (.72, .50), (.78, .18), (.80, .14), (.74, .12)], g); tore(O, (0, 0, .16), .78, .07, g); boite(O, (0, -.66, .46), (.10, .24, .66), g, (-.55, 0, 0), .03); [tube(mat('#e8203c', .4, sss=.2), [(0, -.05-.02*q, .95), (0, .20, 1.45+.05*q), (0, .65+.1*q, 1.30-.12*q), (0, .95, .95-.1*q)], [.06, .15, .13, .03], g) for q in (0, 1)]
            if d < 2: [oeil(g, (s*.27, -.70, -.02), .19, '#1a1a3a', (0, -.1)) for s in (-1, 1)]; bouche(g, (0, -.72, -.34), .11, .05)
            for s in (-1, 1): sph(mat('#7a4a28', .4, vernis=.6), (s*.32, -.12+.30*sin(t)*s, -.78+.10*max(0, cos(t)*s)), (.22, .30, .16), g)
            tube(mat('#c81e3c', .5, duvet=.4), [(0, .62, .05), (0, .95, -.25), (.08*sin(t), 1.10, -.62)], [.42, .46, .34], g); b = G(g, (-.86, -.28, -.18), (0, 0, -.5)); plaque(mat('#2a62e0', .25, vernis=1), [(-.34, .34), (.34, .34), (.32, -.08), (0, -.46), (-.32, -.08)], .10, b, .04); etoile(mat('#ffd23c', .2, .5, e=.2), .20, ep=.08, p=b, l=(0, -.08, .02)); P.met(f'h{d}_{i}', rendu(112, 112))
    neuf(64); studio(cle='#ffd8a0', bord1='#ff9a4a', bord2='#8ab0ff', f=1.2); camera(larg=3.2); g = G(r=(0, pi/2, 0)); plaque(mat('#e4ecff', .12, .8, vernis=1), [(-.15, .25), (.15, .25), (.15, 1.25), (0, 1.52), (-.15, 1.25)], .08, g, .035); boite(mat('#ffc83a', .2, .85), (0, 0, .20), (.62, .16, .13), g, bis=.05); tube(mat('#6a3a1c', .5), [(0, 0, .15), (0, 0, -.15)], .07, g); sph(mat('#ff3a5a', .1, vernis=1, e=.4), (0, 0, -.22), .11, g); P.met('e', rendu(116, 116))
    for k, c in enumerate(['#8a6ae0', '#28b8a8', '#e84a8a']):
        for i in range(4):
            neuf(48); cadre(3.0); t = i/4*2*pi; M = mat(c, .3, sss=.5, vernis=.5, e=.22); g = G(l=(0, 0, .08*sin(t))); blob(M, [(0, 0, .15, .74), (0, 0, -.25, .70)]+[(x, y, -.75+.10*sin(t+j*1.7), .24) for j, (x, y) in enumerate([(-.55, 0), (-.18, -.35), (.22, -.35), (.56, 0), (0, .3)])], .14, g, .045); [oeil(g, (s*.27, -.62, .20), .20, ['#ffd23c', '#e82040', '#1a1440'][k], (0, -.4), M, .55, s*.40) for s in (-1, 1)]; bouche(g, (0, -.70, -.18), .24, .12, 3)
            if k == 0: [tube(mat('#f4e8c8', .3, vernis=.6), [(s*.40, 0, .72), (s*.72, 0, .92), (s*.70, 0, 1.25)], [.13, .09, .01], g) for s in (-1, 1)]
            if k == 1: [cyl(mat('#1a8a80', .3, vernis=.6), (x, .1, .86-abs(x)*.35), .12, .01, .42, g, (0, x*.9, 0)) for x in (-.5, 0, .5)]
            if k == 2: sph(mat('#3a1a5a', .35, vernis=.5), (0, 0, .78), (.72, .72, .06), g); cyl(mat('#3a1a5a', .35, vernis=.5), (.06, 0, 1.15), .42, .03, .8, g, (0, .15, 0)); tore(mat('#ffd23c', .2, .8), (0, 0, .84), .42, .05, g)
            P.met(f'm{k}_{i}', rendu(104, 104))
    for i in range(8): neuf(48); cadre(2.4); camera((0, -10, 1.6), larg=2.4); g = G(r=(0, 0, i/8*pi)); O = mat('#ffc22a', .16, .9, e=.15); cyl(O, (0, 0, 0), .92, h=.20, p=g, r=(pi/2, 0, 0), bis=.06, n=56); [tore(O, (0, s*.10, 0), .76, .05, g, (pi/2, 0, 0)) for s in (-1, 1)]; [etoile(mat('#fff0a8', .2, vernis=1, e=.4), .48, ep=.08, p=g, l=(0, s*.12, 0)) for s in (-1, 1)]; P.met(f'o{i}', rendu(54, 54))
    P.finir()
if 'fond' in Q:
    rs = np.random.default_rng(6); S = neuf(120); monde('#6a68b0', .75); camera((0, -26, 34), (0, -.2, 0), larg=24); f = 1/sin(math.atan2(34, 26))   # vue plongeante ; le sol étiré pour rester carré à l'écran
    P_ = [noeuds('#4a4668', '#6a6590', 1.6, .6, .7), noeuds('#544c74', '#7a709c', 1.4, .6, .7), noeuds('#403c5c', '#5c5880', 1.8, .6, .7)]
    for j in range(16):
        for i in range(12): boite(P_[int(rs.integers(3))], (-9.9+i*1.8+rs.uniform(-.02, .02), (-14+j*1.8)*f, rs.uniform(-.06, .06)), (1.72, 1.72*f, .5), bis=.09, r=(0, 0, rs.uniform(-.012, .012)))
    M = [noeuds('#5a4a78', '#8a78a8', 1.6, .7, .9), noeuds('#4e4068', '#786898', 1.6, .7, .9)]; y0 = 7.9*f
    for j in range(4): [boite(M[int(rs.integers(2))], (-10+i*2+(j % 2), y0+.5, .55+j*.72), (1.94, .9, .68), bis=.09) for i in range(12)]
    boite(noeuds('#8a7aa8', '#b0a0c8', 2, .6, .6), (0, y0+.4, 3.17), (24, 1.3, .32), bis=.08)
    for x in (-7.2, -2.4, 2.4, 7.2):
        g = G(l=(x, y0-.05, 1.55)); tube(mat('#3a3040', .4, .8), [(0, .1, -.3), (0, -.25, -.2), (0, -.3, .15)], .08, g); cyl(mat('#6a4a2a', .6), (0, -.3, .2), .20, .13, .4, g); blob(mat('#ffa02a', e=9, ec='#ff8a1a'), [(0, 0, 0, .20), (0, 0, .22, .13), (.04, 0, .42, .06)], .12, g, .03, l=(0, -.3, .5)); d = bpy.data.lights.new('p', 'POINT'); d.energy = 520; d.color = lin('#ff9a3c'); d.shadow_soft_size = .4; o = bpy.data.objects.new('p', d); S.collection.objects.link(o); o.location = (x, y0-1.5, 2.6)
    for x in (-4.8, 0, 4.8): g = G(l=(x, y0-.02, 1.55)); plaque(mat('#b01e3c', .7, duvet=.5), [(-.8, 1.0), (.8, 1.0), (.8, -.7), (0, -1.15), (-.8, -.7)], .06, g, .01); etoile(mat('#ffc83a', .3, .7), .44, ep=.08, p=g, l=(0, -.06, .15))
    lampe((-10, -8, 16), '#8aa0ff', 2600, 5, (0, 0, 0)); lampe((0, -14, 14), '#ffb070', 2000, 6, (0, -6, 0)); fond('donjon-fond', rendu(720, 960, True))

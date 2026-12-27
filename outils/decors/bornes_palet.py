"""Nuage Hockey : la table vue d'en haut (rails de néon, buts), les deux poussoirs, le palet."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
def dessus(l): camera((0, 0, 10), (0, 0, 0), larg=l); monde('#8a9ac8', .75); lampe((-3, 3.6, 5), '#ffffff', 420, 2.4); lampe((3, -3, 3), '#8ad0ff', 130, 2)
if 'lutins' in Q:
    P = Planche('palet')
    for nom, c, c2 in (('moi', '#18c45a', '#aaffc8'), ('lui', '#ee1f3c', '#ffc0c8')): neuf(72); dessus(2.5); M = mat(c, .14, vernis=1); tour(M, [(0, .32), (.42, .32), (.56, .30), (.70, .22), (.84, .22), (.98, .30), (1.0, .18), (1.0, 0)]); tour(M, [(0, .92), (.24, .90), (.36, .80), (.38, .62), (.32, .30)]); tore(mat(c2, .2, e=1.6), (0, 0, .235), .77, .035); etoile(mat('#ffffff', .2, vernis=1, e=.3), .20, ep=.06, p=G(l=(0, 0, .93), r=(-pi/2, 0, 0)), bis=.02); P.met(nom, rendu(108, 108))
    neuf(72); dessus(2.5); tour(mat('#1a1630', .16, vernis=1), [(0, .20), (.60, .20), (.64, .26), (.92, .26), (1.0, .18), (1.0, 0)]); tore(mat('#ffd23c', .2, e=1.8), (0, 0, .25), .76, .05); etoile(mat('#ffd23c', .2, vernis=1, e=.9), .42, ep=.08, p=G(l=(0, 0, .22), r=(-pi/2, 0, 0)), bis=.02); P.met('p', rendu(72, 72)); P.finir()
if 'fond' in Q:   # une unité = 20 points ; la table occupe y de 36 à 480
    S = neuf(110); monde('#7a88c0', .55); lampe((-7, 8, 13), '#ffffff', 2300, 5); lampe((8, -9, 9), '#b0d8ff', 900, 5); camera((0, 0, 40), larg=24); Y = lambda y: 12-y/20; m = Y(258); I = mat('#eef6ff', .10, vernis=1); boite(I, (0, m, -.2), (18.4, 24.6, .3), bis=0)
    for j in range(22):
        for i in range(17): cyl(mat('#7a9cd0', .5), (-8+i, Y(48)-j, -.05), .055, h=.02, n=10)
    R, Bl = mat('#ff2848', .25, vernis=1, e=.15), mat('#2a6cf0', .25, vernis=1, e=.15); boite(R, (0, m, -.045), (18.4, .22, .02), bis=0); tore(R, (0, m, -.05), 2.6, .10, e=(1, 1, .3), n=96); tore(Bl, (0, Y(36), -.05), 3.5, .10, e=(1, 1, .3), n=96); tore(Bl, (0, Y(480), -.05), 3.5, .10, e=(1, 1, .3), n=96); [boite(Bl, (0, Y(y), -.05), (18.4, .12, .02), bis=0) for y in (147, 369)]
    blob(mat('#a8c8f4', .3, vernis=.6, e=.1), [(x, m+z, 0, r) for x, z, r in ((0, -.1, .9), (-.95, -.25, .62), (.95, -.25, .62), (-.45, .5, .62), (.5, .55, .66))], .1, None, .06, e=(1, 1, 1), l=(0, 0, -.92)) if 0 else [cyl(mat('#a4c4f4', .3, vernis=.6), (x, m+z, -.030+q*.004), r, h=.02, n=48) for q, (x, z, r) in enumerate(((0, -.1, .9), (-.95, -.25, .62), (.95, -.25, .62), (-.45, .5, .62), (.5, .55, .66)))]; [cyl(mat('#1a2a5a', .3), (s*.36, m+.05, .01), .13, h=.03) for s in (-1, 1)]
    V = mat('#2a1a6a', .2, vernis=1); N1, N2 = mat('#ff4fd0', e=4.5), mat('#38e4ff', e=4.5)
    for s in (-1, 1): boite(V, (s*9.0, m, .2), (.34, 24.4, .7), bis=.10); boite(N1 if s < 0 else N2, (s*8.92, m, .56), (.09, 24.4, .06), bis=.02)
    for y, c in ((36, N2), (480, N1)):
        k = 1 if y == 36 else -1
        for s in (-1, 1): boite(V, (s*6.2, Y(y)+k*.02, .2), (6.2, .34, .7), bis=.10); boite(c, (s*6.2, Y(y), .56), (6.0, .08, .06), bis=.02); sph(mat('#ffd23c', .2, .9), (s*3.1, Y(y), .42), .30)
        boite(mat('#08060e', .9), (0, Y(y)+k*.0, -.03), (6.0, .5, .05), bis=0)
    boite(mat('#140e34', .4), (0, 11.2, .1), (18.4, 1.6, .4), bis=0); fond('palet-fond', rendu(720, 960, True))

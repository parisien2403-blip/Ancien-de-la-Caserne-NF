"""Serpentin : le petit dragon vu d'en haut (huit directions), ses anneaux, l'étoile qui tourne, le jardin de jade."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
def haut(l): camera((0, 0, 10), (0, 0, 0), larg=l); monde('#90a8c0', .8); lampe((-3, 3.5, 5), '#fff2dc', 420, 2.4); lampe((4, -3, 3), '#7ac8ff', 120, 3); lampe((3, 4, 1), '#ffb0e0', 120, 2)
def piece(P, nom, n, px, l=2.6):
    for i in range(n): neuf(40); haut(l); etoile(mat('#ffc21c', .18, vernis=1, e=.30), .95, ep=.34, bis=.12, r=(-pi/2+.5*0, 0, 0), p=G(r=(0, i/n*pi, 0))); P.met(f'{nom}{i}', rendu(px, px))
if 'lutins' in Q:
    P = Planche('serpent'); R = '#e8263a'
    for i in range(8):
        neuf(48); haut(3.5); g = G(r=(0, 0, -i*pi/4)); M = mat(R, .3, sss=.25, vernis=.7); O = mat('#ffc83a', .2, .8); blob(M, [(0, -.25, 0, .72), (0, .28, .05, .56), (0, .78, -.02, .40), (-.22, .92, .02, .24), (.22, .92, .02, .24), (-.52, -.25, 0, .42), (.52, -.25, 0, .42)], .16, g, .045)
        for s in (-1, 1):
            tube(O, [(s*.30, -.30, .55), (s*.55, -.75, .75), (s*.50, -1.25, .85)], [.13, .09, .015], g); sph(mat('#ffffff', .1, vernis=1, e=.2), (s*.36, .30, .44), (.22, .24, .20), g); sph(mat('#141020', .1, vernis=1), (s*.38, .38, .58), (.12, .13, .08), g); sph(mat('#ffffff', e=4), (s*.34, .42, .67), .045, g); sph(mat('#3a0a14', .4), (s*.16, 1.06, .20), .06, g)
            tube(O, [(s*.28, .95, .1), (s*.70, .90, .15), (s*.95, .50, .1), (s*1.15, .30, .1)], [.05, .045, .035, .01], g); [cyl(mat('#ff9a2a', .35, vernis=.5), (s*(.62+.10*q), -.45-.22*q, 0), .16, .01, .6, g, (pi/2+.2, 0, -s*(2.1+q*.4)), 16) for q in range(3)]
        for q in range(4): cyl(O, (0, .20-.32*q, .62), .12, .01, .34, g, (.5, 0, 0), 14)
        P.met(f't{i}', rendu(86, 86))
    for k, c in enumerate(['#ff9a1e', '#f0382e']):
        neuf(48); haut(2.4); sph(mat(c, .28, sss=.25, vernis=.8), e=(.95, .95, .8), n=48); [sph(mat(['#ffc85a', '#ff7a4a'][k], .3, vernis=.8), (.50*cos(a), .50*sin(a), .60), (.22, .22, .12)) for a in np.arange(6)*pi/3]; sph(mat('#ffd23c', .2, .8), (0, 0, .76), (.26, .26, .22)); P.met(f'a{k}', rendu(60, 60))
    piece(P, 's', 8, 56); P.finir()
if 'fond' in Q:
    rs = np.random.default_rng(5); S = neuf(90); monde('#7ab0c8', .55); lampe((-8, 9, 12), '#fff0d0', 2600, 3, (0, 0, 0)); lampe((9, -10, 8), '#5ad0ff', 700, 5, (0, 0, 0)); camera((0, 0, 40), larg=24)   # 24 de haut = 480 points : une unité = 20 points
    A = [noeuds('#1f7a68', '#2a9a80', 2.2, .28, .15, m=.1), noeuds('#1a6a60', '#23877a', 2.2, .28, .15, m=.1)]; u = .9; Y = 12-36/20
    boite(mat('#123c44', .5), (0, 0, -.6), (18.4, 24.4, .6), bis=0)
    for j in range(24):
        for i in range(20): boite(A[(i+j) % 2], (-9+(i+.5)*u, Y-(j+.5)*u, -.2+rs.uniform(-.012, .012)), (u*.97, u*.97, .24), bis=.05)
    for x, y in [(-4.5, 5.0), (4.5, 5.0), (0, -.6), (-4.5, -6.2), (4.5, -6.2)]:   # des fleurs de lotus incrustées, discrètes
        for a in np.arange(8)*pi/4: sph(mat('#3cb898', .3, vernis=.6), (x+.62*cos(a), y+.62*sin(a), -.07), (.42, .17, .035), r=(0, 0, a))
        sph(mat('#e8c860', .3, .7), (x, y, -.06), (.22, .22, .06))
    boite(noeuds('#7a2030', '#a83040', 3, .4, .3), (0, 11.2, .05), (18.4, 1.7, .5), bis=.08); boite(noeuds('#7a2030', '#a83040', 3, .4, .3), (0, -11.75, .05), (18.4, .62, .5), bis=.08); [sph(mat('#ffc84a', .25, .9), (x, y, .32), .14) for x in np.arange(-8.5, 9, 1) for y in (10.62, -11.62)]
    fond('serpent-fond', rendu(720, 960, True))

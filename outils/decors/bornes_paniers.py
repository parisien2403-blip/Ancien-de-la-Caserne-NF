"""Paniers : la cabine, le panneau qui se promène, le ballon qui tourne."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
if 'lutins' in Q:
    P = Planche('paniers')
    for i in range(8):
        neuf(56); studio(bord1='#ff6ad0', f=1.1); camera(larg=2.3); g = G(r=(i/8*pi, .3, .4)); sph(mat('#f27a1c', .5, sss=.1, bruit=.35, be=46, vernis=.2), p=g, n=64); K = mat('#2a140a', .6); [tore(K, R=.995, r_=.022, p=g, r=r, n=72) for r in ((0, 0, 0), (pi/2, 0, 0), (0, pi/2, 0))]; [tore(K, (0, s*.62, 0), .80, .022, g, (pi/2, 0, 0), n=72) for s in (-1, 1)]; P.met(f'b{i}', rendu(128, 128))
    neuf(80); studio(bord1='#ff6ad0', f=1.1); camera((0, -10, 1.0), (0, 0, 0), larg=3.4); boite(mat('#f4f8ff', .12, vernis=1), e=(3.0, .10, 2.0), bis=.03); RG = mat('#ee2038', .2, vernis=1, e=.25)
    for w, h, e, y in ((2.9, 1.9, .10, 0), (1.15, .86, .07, -.22)): [boite(RG, (0, -.07, y+s*h/2), (w+e, .05, e), bis=.01) for s in (-1, 1)]; [boite(RG, (s*w/2, -.07, y), (e, .05, h), bis=.01) for s in (-1, 1)]
    [boite(mat('#4a3aa0', .3, vernis=.6), (s*.9, .2, .0), (.14, .2, 2.5), bis=.04) for s in (-1, 1)]; nuage(mat('#bcd8ff', .4, vernis=.4), G(l=(0, -.06, .56), e=(.30, .08, .30))); P.met('pan', rendu(156, 120)); P.finir()
if 'fond' in Q:
    S = neuf(110); monde('#3a2a78', .5); camera((0, -11, 2.6), (0, 0, .15), persp=.86); V = mat('#3a1c8a', .3, vernis=.5); O = mat('#ff9a1c', .3, vernis=.6)
    B = noeuds('#b8682c', '#eaa050', 1.6, .22, .12, axe=(.25, 3, 1)); boite(B, (0, -1, -2.9), (12, 12, .4), r=(.10, 0, 0), bis=0); L_ = mat('#ffffff', .3, e=.15); tore(L_, (0, .6, -2.60), 1.7, .05, r=(.10, 0, 0), n=80); [boite(L_, (s*1.7, -2, -2.92), (.09, 6, .05), r=(.10, 0, 0), bis=0) for s in (-1, 1)]
    boite(mat('#241258', .5), (0, 4.6, 1.5), (12, .3, 10), bis=0)
    for j in range(9):
        for i in range(11): q = (i+j) % 2; boite(mat('#4a2aa0' if q else '#35207e', .35, vernis=.4), (-5+i, 4.40, -2.6+j), (.94, .12, .94), bis=.05)
    for s in (-1, 1): boite(V, (s*4.1, .6, .8), (.4, 9, 8), bis=.08); [tube(mat(['#ff4fd0', '#38e4ff', '#ffd23c'][q], e=6), [(s*3.82, -4, -1.6+q*1.5), (s*3.82, 0, -1.3+q*1.5), (s*3.82, 4.3, -1.3+q*1.5)], .05) for q in range(3)]
    N = mat('#d8d0ff', .4, vernis=.3)
    for i in range(17): tube(N, [(-4+i*.5, 3.6, -2.4), (-4+i*.5, 3.6, 5)], .010); tube(N, [(-4, 3.6, -2.4+i*.45), (4, 3.6, -2.4+i*.45)], .010)
    boite(mat('#e8203c', .25, vernis=1), (0, 2.6, 4.05), (8.2, .4, .95), bis=.12); texte('PANIERS', mat('#ffe14a', .3, e=1.6), .82, .06, l=(0, 2.34, 4.05)); [sph(mat(['#ffd23c', '#ffffff', '#ff6ad0'][i % 3], e=6), (-3.9+i*.60, 2.36, y), .085, n=14) for i in range(14) for y in (3.48, 4.62)]
    lampe((0, -3, 7), '#fff0d8', 520, 3, (0, 2, 0)); lampe((-3.4, -2, 1), '#ff4fd0', 160, 2, (0, 2, -1)); lampe((3.4, -2, 1), '#38c8ff', 160, 2, (0, 2, -1)); fond('paniers-fond', rendu(720, 960, True))

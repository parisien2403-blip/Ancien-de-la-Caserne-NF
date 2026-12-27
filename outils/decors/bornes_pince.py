"""La Pince : sept peluches (l'ours, le lapin, le chat, l'éléphant, la grenouille, le canard, l'ours en or), la pince ouverte et fermée, la vitrine."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
def peluche(k, p=None, pas=.045):
    c = ['#ff6ab0', '#fff0e0', '#ff9a2a', '#6a9af0', '#4ac85a', '#ffd21c', '#ffb81c'][k]; M = mat(c, .75, sss=.15, duvet=1., bruit=.5, be=22) if k < 6 else mat(c, .25, .8, e=.12); C = mat(['#ffd0e8', '#ffc0d8', '#ffe0b0', '#c8dcff', '#c8f4b8', '#ff8a1c', '#fff0a0'][k], .7, sss=.2, duvet=.8); g = G(p)
    B = [(0, 0, -.55, .60), (0, -.02, .30, .60), (-.55, -.12, -.40, .22), (.55, -.12, -.40, .22), (-.36, -.30, -.98, .24), (.36, -.30, -.98, .24)]
    if k in (0, 6): B += [(-.48, .05, .80, .22), (.48, .05, .80, .22)]
    if k == 1: B += [(-.26, .05, .75, .15, -.36, .10, 1.38, .15), (.26, .05, .75, .15, .44, .05, 1.30, .15)]
    if k == 4: B += [(-.32, -.10, .82, .22), (.32, -.10, .82, .22)]
    if k == 5: B += [(0, 0, .85, .10), (.06, .05, 1.0, .06)]
    blob(M, B, .10, g, pas); sph(C, (0, -.46, -.55), (.38, .20, .40), g); m = .34 if k != 4 else .84
    if k == 2: [cyl(M, (s*.40, .02, .82), .24, .03, .42, g, (0, s*.35, 0)) for s in (-1, 1)]; [tube(mat('#5a3a2a', .5), [(s*.22, -.62, .18+q*.05), (s*.68, -.60, .20+q*.13)], .012, g) for s in (-1, 1) for q in (-1, 0, 1)]
    if k == 3: [sph(M, (s*.70, .02, .34), (.40, .10, .46), g, (0, 0, s*.4)) for s in (-1, 1)]; [sph(C, (s*.70, -.07, .34), (.28, .06, .34), g, (0, 0, s*.4)) for s in (-1, 1)]; tube(M, [(0, -.55, .22), (0, -.85, .05), (0, -.90, -.22), (.05, -1.02, -.36)], [.20, .16, .12, .10], g)
    if k == 5: sph(mat('#ff7a1c', .4, vernis=.4), (0, -.70, .20), (.30, .24, .10), g)
    if k in (0, 1, 2, 6): sph(C, (0, -.52, .14), (.24, .18, .18), g); sph(mat('#3a1a2a', .15, vernis=1), (0, -.71, .20), (.09, .06, .07), g); tube(mat('#3a1a2a', .5), [(-.10, -.69, .06), (0, -.71, .02), (.10, -.69, .06)], .014, g)
    if k == 4: tube(mat('#1a5a2a', .5), [(-.28, -.52, .20), (0, -.62, .08), (.28, -.52, .20)], .02, g)
    for s in (-1, 1): sph(mat('#140c18', .08, vernis=1), (s*.23, -.54 if k != 4 else -.28, m), (.10, .07, .12), g); sph(mat('#ffffff', e=4), (s*.23-.03, -.615 if k != 4 else -.355, m+.04), .028, g)
    if k in (0, 3, 6): [sph(mat('#ff4a7a' if k != 6 else '#e8203c', .4, vernis=.5), (s*.17, -.56, -.20), (.17, .08, .12), g, (0, s*.3, 0)) for s in (-1, 1)]; sph(mat('#c8204a', .4), (0, -.60, -.20), .07, g)
    if k == 6: tour(mat('#ffe14a', .2, .8, e=.3), [(.28, 0), (.32, .22), (.28, .20)], g, l=(0, 0, .86)); [cyl(mat('#ffe14a', .2, e=.5), (.30*cos(a), .30*sin(a), 1.12), .08, .005, .2, g) for a in np.arange(6)*pi/3]
    return g
if 'lutins' in Q:
    P = Planche('pince')
    for k in range(7): neuf(64); studio(cle='#fff2e0', bord1='#ff8ad0', bord2='#9ad8ff', f=1.1); camera((0, -10, 1.6), larg=3.4); peluche(k).met(l=(0, 0, -.05)); P.met(f'p{k}', rendu(150, 150))
    for nom, o in (('po', 1.), ('pf', .45)):
        neuf(64); studio(bord1='#ff8ad0'); camera((0, -10, 1.0), larg=3.2); A = mat('#c8d0e0', .16, .9); g = G(l=(0, 0, .85)); cyl(mat('#e8203c', .2, vernis=1), (0, 0, .30), .36, .26, .5, g, bis=.08); tour(A, [(0, .05), (.42, .05), (.46, -.02), (.40, -.18), (.2, -.26), (0, -.26)], g); sph(mat('#ffd23c', .2, e=1.5), (0, -.33, .32), .07, g)
        for a in (0, 2*pi/3, 4*pi/3): q = G(g, r=(0, 0, a+pi/2+.0)); tube(A, [(.25, 0, -.12), (.30+.75*o, 0, -.38), (.28+.85*o, 0, -1.0), (.10+.50*o, 0, -1.62)], [.085, .085, .075, .04], q); sph(A, (.28+.72*o, 0, -.55), .11, q)
        P.met(nom, rendu(140, 140))
    P.finir()
if 'fond' in Q:
    rs = np.random.default_rng(3); S = neuf(120); monde('#c8a0e0', .6); camera((0, -24, 3.2), (0, 0, 0), persp=.80); boite(mat('#ff9ad0', .4, vernis=.3), (0, 5, 0), (22, .3, 24), bis=0); [boite(mat(['#ffb8de', '#ff8ac8'][i % 2], .4, vernis=.3), (-10+i*1.25, 4.8, 0), (1.2, .1, 24), bis=.02) for i in range(17)]
    for i in range(16): x, z = rs.uniform(-7, 7), rs.uniform(-3, 7); (etoile(mat('#fff0f8', .3, vernis=.6, e=.3), .42, ep=.1, l=(x, 4.6, z)) if i % 2 else nuage(mat('#ffffff', .5, e=.2), G(l=(x, 4.6, z), e=(.6, .15, .5)), pas=.08))
    for s in (-1, 1): boite(mat('#7a3ad0', .2, vernis=1), (s*8.6, 0, 0), (.9, 10, 24), bis=.15); tube(mat('#38e4ff' if s > 0 else '#ff4fd0', e=6), [(s*8.05, -4, -7), (s*8.05, -4, 0), (s*8.05, -4, 9)], .08)
    boite(mat('#c8d0e0', .2, .9), (0, 0, 8.05), (17, .5, .42), bis=.08); [boite(mat('#a0a8bc', .3, .9), (0, y, 8.15), (17, .22, .3), bis=.05) for y in (-3, 3)]; boite(mat('#7a3ad0', .2, vernis=1), (0, 0, 9.9), (18, 10, 1.8), bis=.2); [sph(mat(['#ffd23c', '#ffffff', '#ff6ad0'][i % 3], e=6), (-7.6+i*.95, -5.1, 9.4), .16, n=14) for i in range(17)]
    for i in range(64): k = int(rs.integers(6)); e = rs.uniform(1.0, 1.25); x = rs.uniform(-3.3, 7.2); y = rs.uniform(-2.5, 4); peluche(k, pas=.075).met(l=(x, y, -6.9+rs.uniform(-.5, .5)+y*.28), r=(rs.uniform(-.5, .3), rs.uniform(-.7, .7), rs.uniform(-.7, .7)), e=e)
    C = mat('#ffd23c', .2, vernis=1); boite(mat('#2a1050', .6), (-5.45, -1, -7.4), (2.7, 4, 3.4), bis=.05); [boite(C, (-5.45+a, -1+b, -5.6), c, bis=.08) for a, b, c in ((-1.35, 0, (.3, 4.3, .5)), (1.35, 0, (.3, 4.3, .5)), (0, -2.05, (3.0, .3, .5)), (0, 2.05, (3.0, .3, .5)))]; boite(mat('#7a3ad0', .2, vernis=1), (-5.45, -3.2, -7.6), (2.9, .2, 3.5), bis=.05); texte('SORTIE', mat('#ffe14a', .3, e=2), .50, .04, l=(-5.35, -3.35, -6.9)); boite(mat('#5a28a8', .2, vernis=1), (0, -5, -10.0), (18, 1.2, 3.0), bis=.2)
    lampe((-5, -12, 9), '#fff4e4', 2600, 5, (0, 0, -3)); lampe((6, -10, 6), '#ffd0f0', 1100, 4, (0, 0, -5)); lampe((0, 0, 7.6), '#ffffff', 500, 4, (0, 0, -6)); fond('pince-fond', rendu(720, 960, True))

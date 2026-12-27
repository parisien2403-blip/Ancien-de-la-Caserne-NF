"""Ninja Plume : l'oiseau ninja et ses huit battements, les colonnes de cristal coiffées de nuages, les pagodes au couchant (trois plans qui défilent)."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond', 'jour']; JOUR = 'jour' in Q; V = '-2' if JOUR else ''   # « jour » : le même paysage au matin, pour Super Vent
if 'lutins' in Q:
    P = Planche('plume')
    for i in range(8):
        neuf(48); studio(bord1='#ff9ae0'); camera((3.2, -9.5, 1.2), larg=3.4); t = i/8*2*pi; f = sin(t); g = G(l=(0, 0, -.06*f)); J = mat('#ff8a1e', .45, sss=.3, vernis=.25, duvet=.6); C = mat('#ffd98a', .5, sss=.3, duvet=.6); N = mat('#c8203a', .35, vernis=.5); K = mat('#24204a', .4, vernis=.4)
        blob(J, [(0, 0, 0, .80), (-.42, 0, -.05, .58), (.18, 0, .22, .62)], .2, g, .045); sph(C, (.16, 0, -.30), (.68, .66, .56), g); tour(N, [(.60, -.13), (.665, -.10), (.68, 0), (.655, .10), (.58, .14)], g, l=(.16, 0, .36), r=(0, -.10, 0))
        for s in (-1, 1): oeil(g, (.62, s*.34, .34), .20, '#1a1626', (.9, 0), K, .30, 0).o.rotation_euler = (0, 0, s*.45+pi/2)
        for q in (0, 1): tube(N, [(-.42, .05, .42), (-.85, .1, .50+.10*sin(t+q)), (-1.2, .1, .36+q*.22+.14*sin(t+1+q)), (-1.55, .1, .42+q*.30+.20*sin(t+2+q))], [.07, .10, .09, .02], g)
        sph(N, (-.42, .02, .42), .13, g); cyl(mat('#ffc21e', .25, vernis=.8), (1.02, 0, .12), .20, .015, .46, g, (0, pi/2+.10, 0)); cyl(mat('#e08a10', .3, vernis=.8), (.94, 0, -.04), .13, .02, .28, g, (0, pi/2+.35, 0))
        for s in (-1, 1):
            a = G(g, (-.12, s*.62, .10), (s*(-f*.95-.15), 0, 0)); [tube(c_, [(x, 0, 0), (x-.10, s*.45, .03), (x-.34-.1*j, s*(1.02-.13*j), -.02)], [.17, .19, .03], a) for j, (x, c_) in enumerate([(.24, J), (.02, J), (-.18, mat('#ffb02e', .5, sss=.3)), (-.36, C)])]
        for j in (-1, 0, 1): tube(J if j else C, [(-.85, 0, -.05), (-1.15, j*.10, .02), (-1.42, j*.22, .10+.08*f)], [.14, .15, .02], g)
        for s in (-1, 1): tube(mat('#ffb21c', .4), [(-.10, s*.26, -.72), (-.30, s*.26, -.90), (-.50, s*.26, -.92)], [.06, .05, .03], g)
        P.met(f'o{i}', rendu(128, 128))
    # la colonne (une travée qui se raccorde) et son chapeau de nuage
    neuf(64); studio(bord1='#ff8ad0', bord2='#8a5ae8', f=.8); camera(larg=2.0); monde('#8a70c8', .7); V = noeuds('#5a34b0', '#a884ff', 2.4, .3, .5, axe=(1, 1, .0)); cyl(V, (0, 0, 0), .60, h=6, n=8)
    for z in (-2, 0, 2): tore(mat('#ffc84a', .2, .95), (0, 0, z), .64, .10); [sph(mat('#ff5ac8', .1, e=1.4, vernis=1), (.66*sin(a), -.66*cos(a), z), .10) for a in np.arange(8)*pi/4]
    for a in (-.45, .45): [etoile(mat('#e8d8ff', .2, vernis=1, e=.3), .17, ep=.1, p=G(None, (.56*sin(a), -.60*cos(a), z), (0, 0, a))) for z in (-1, 1)]
    P.met('c', rendu(112, 112), False)
    for k in range(2): neuf(56); studio(bord1='#ff8ad0'); camera(larg=3.2); M = mat('#fbf4ff', .6, sss=.4, duvet=.4, e=.06); s = -1 if k else 1; blob(M, [(-1.0, 0, 0, .42), (1.0, 0, 0, .42), (-.5, 0, s*.18, .55), (.45, 0, s*.22, .58), (0, -.2, -s*.05, .60), (-.75, -.1, -s*.15, .38), (.75, -.1, -s*.15, .38)], .10, None, .045); P.met(f'n{k}', rendu(150, 96))
    P.finir()
if 'fond' in Q or JOUR:
    rs = np.random.default_rng(3); S = neuf(80); ciel([(0, '#f4ffe8'), (.30, '#a8f0f0'), (.62, '#3fb0f4'), (1, '#1c58d0')] if JOUR else [(0, '#ffb070'), (.28, '#ff8a9a'), (.55, '#a050b8'), (1, '#1c1650')]); camera((0, -20, 0), (0, 0, 0), larg=16); sph(mat('#fffbe0' if JOUR else '#ffe9a0', e=1.15), (1.4, 30, -1.2), 1.9); soleil((1.9, .2, .2), '#ffb080', 3); M = mat('#ffffff' if JOUR else '#e88ab8', .9, e=.25 if JOUR else 0)
    for i in range(13): blob(M, [(rs.uniform(-1.5, 1.5), 0, rs.uniform(-.22, .22), rs.uniform(.18, .4)) for _ in range(9)], .1, None, .05, l=(rs.uniform(-6, 6), 12+i*.2, rs.uniform(-5, 6.5)), e=rs.uniform(.5, 1.2))
    for _ in range(0 if JOUR else 60): sph(mat('#ffffff', e=3), (rs.uniform(-6, 6), 25, rs.uniform(2.5, 8)), rs.uniform(.010, .030), n=8)
    fond('plume-fond'+V, rendu(720, 960, True))
    # deux plans transparents qui se raccordent (largeur 1440 -> 720 points)
    P = Planche('plume-plans'+V)
    for pl, (c1, c2, e, H) in enumerate(([('#4a9a9a', '#8ad8b0', 1.25, 300), ('#1f6a4a', '#58b050', 1.9, 330)] if JOUR else [('#7a3a90', '#b05aa0', 1.25, 300), ('#3a2068', '#6a3a90', 1.9, 330)])):
        S = neuf(56); monde('#b0d8f0' if JOUR else '#a868b0', .8); soleil((1.0 if JOUR else 1.2, .5, -.5), '#fff4d0' if JOUR else '#ffb088', 3.4); camera((0, -40, 0), (0, 0, 0), larg=24); base = -(H/1440*24)/2; R = noeuds(c1, c2, 1.2, .85, .8); T = mat('#c8405a' if pl else '#b85a90', .5, vernis=.3); W = mat('#ffe0b8' if pl else '#e8b0b8', .6)
        for q in range(20):   # le socle, d'un bord à l'autre
            for d in (-24, 0, 24): sph(R, (-12+q*1.2+d, .5, base-.3+.25*sin(q*2.1)), (1.5, 1.2, 1.35+.45*sin(q*1.3)), n=24)
        for j in range(9 if not pl else 6):
            x = -12+j*(24/(9 if not pl else 6))+rs.uniform(-.5, .5); h = rs.uniform(1.6, 3.2)*(1 if not pl else .62); a = rs.integers(1e6)
            for d in (-24, 0, 24): r2 = np.random.default_rng(a); blob(R, [(r2.uniform(-.9, .9)*(1-q/7), r2.uniform(-.3, .3), q*.32, .62*(1-q/8.5)+.10) for q in range(7) for _ in range(2)], .08, None, .06, l=(x+d, 0, base-.2), e=(e, 1, h/1.6))
            if j % 3 == 1 or pl and j % 2:
                for d in (-24, 0, 24):
                    g = G(l=(x+d+.9*e, -1.5, base+.55+.15*pl), e=.8+.35*pl)
                    for q in range(4): w = 1.0-.17*q; z = q*.62; boite(W, (0, 0, z+.22), (w*.9, w*.9, .44), g, bis=.02); [boite(mat('#ffd060', .4, e=3.), (xx*w, -w*.46, z+.22), (.12, .02, .24), g, bis=0) for xx in (-.25, 0, .25)]; tour(T, [(w*.45, .28), (w*.62, .16), (w*.98, .06), (w*1.02, .02), (w*.45, .05)], g, 4, l=(0, 0, z+.42), r=(0, 0, pi/4))
                    cyl(mat('#ffd060', .3, .9), (0, 0, 2.9), .05, .01, .8, g)
        P.met(f'l{pl}', rendu(1440, H), False)
    P.finir(1444, 84)

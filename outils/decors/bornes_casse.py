"""Casse-Nuages : bonbons-nuages de verre, la planche violette, la balle étoilée, l'archipel dans le ciel."""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
if 'lutins' in Q:
    P = Planche('casse')
    for k, c in enumerate(['#ff3d66', '#ff8a24', '#ffc81e', '#3fd06a', '#3fa8ff', '#a678ff']):
        neuf(48); studio(f=.9, bord1='#ffffff', bord2='#ffffff'); camera(larg=2.7); g = G(e=(1.12, 1, .86)); nuage(mat(c, .10, sss=.55, vernis=1, e=.10), g, k=.14, pas=.04); sph(mat('#ffffff', .3, e=1.2), (-.42, -.62, .50), (.17, .03, .075), g, (0, -.45, 0)); et_ = etoile(mat('#fff6d8', .2, vernis=1, e=.35), .30, p=g, ep=.18, l=(0, -.80, -.06)); P.met(f'b{k}', rendu(94, 70))
    for i in range(8): neuf(40); studio(); camera(larg=2.3); g = G(r=(0, 0, i/8*pi/2.5*2)); sph(mat('#ffae14', .16, .15, vernis=1, e=.22), p=g, n=48); [etoile(mat('#fff2c0', .2, vernis=1, e=.5), .44, p=G(g, r=(0, 0, a*2*pi/5)), ep=.12, l=(0, -.98, 0)) for a in range(5)]; P.met(f's{i}', rendu(38, 38))
    neuf(64); studio(); camera(larg=6.4); O = mat('#ffc53a', .18, .95); V = mat('#6a35d8', .15, vernis=1, m=.2); tube(V, [(-2.2, 0, 0), (-1, 0, 0), (1, 0, 0), (2.2, 0, 0)], .50)
    for s in (-1, 1): sph(O, (s*2.32, 0, 0), (.62, .56, .56)); tore(O, (s*1.55, 0, 0), .51, .07, None, (0, pi/2, 0)); sph(mat('#7af0ff', .1, e=2.5, vernis=1), (s*2.42, -.50, .05), .16)
    etoile(mat('#ffe27a', .2, .4, vernis=1, e=.4), .36, ep=.2, l=(0, -.50, 0)); [sph(mat('#ff5ac8', .15, e=1.8, vernis=1), (s*.88, -.48, 0), .11) for s in (-1, 1)]; P.met('p', rendu(168, 40))
    P.finir()
if 'fond' in Q:
    S = neuf(110); N = S.world.node_tree; co = N.nodes.new('ShaderNodeTexCoord'); sp = N.nodes.new('ShaderNodeSeparateXYZ'); r = N.nodes.new('ShaderNodeValToRGB'); N.links.new(co.outputs['Window'], sp.inputs[0]); N.links.new(sp.outputs[1], r.inputs[0]); E = r.color_ramp.elements; E[0].color = (*lin('#ffe9c8'), 1); E[1].color = (*lin('#1f5fc4'), 1); e = E.new(.35); e.color = (*lin('#8fd8f8'), 1); N.links.new(r.outputs[0], N.nodes['Background'].inputs[0]); N.nodes['Background'].inputs[1].default_value = .9
    soleil((.75, .35, .5), '#fff0d0', 3.6); camera((0, -20, 1.5), (0, 0, .6), persp=.62); rs = np.random.default_rng(9); H_ = noeuds('#4fae3a', '#8fdc4a', 5, .8, .6); R = noeuds('#8a5a3c', '#d09a68', 2.4, .85, 1, axe=(1, 1, 2.2)); W_ = mat('#fff4e4', .5); T = mat('#e8485a', .35, vernis=.4); BL = mat('#4a6ad8', .35, vernis=.4)
    def ile(x, y, z, e, ch=0):
        g = G(l=(x, y, z), e=e); B = [(rs.uniform(-1.5, 1.5)*(1-j/9), rs.uniform(-.7, .7)*(1-j/9), -.35-j*.24, .62*(1-j/11)+.1) for j in range(9) for _ in range(2)]+[(x_, 0, -.35, .60) for x_ in (-1.3, -.6, 0, .6, 1.3)]; blob(R, B, .10, g, .06); blob(H_, [(x_, y_, .02+rs.uniform(-.05, .06), .44) for x_ in np.linspace(-1.55, 1.55, 6) for y_ in (-.45, .1, .5)], .22, g, .05, e=(1, 1, .55))
        for _ in range(7 if not ch else 5):
            a = rs.uniform(-1.6, 1.6); 
            if ch and abs(a) < 1.0: a = 1.35*np.sign(a)
            q = G(g, (a, rs.uniform(-.6, .3), .22), e=rs.uniform(.55, .95)); cyl(mat('#7a4a28', .8), (0, 0, .12), .06, h=.3, p=q); blob(noeuds('#2f8a3a', '#7ad04a', 6, .8, .6), [(rs.uniform(-.16, .16), rs.uniform(-.16, .16), .42+rs.uniform(-.1, .22), .20) for _ in range(6)], .06, q, .04)
        if ch:
            for a, b, h, w, c in [(0, .1, 1.5, .34, T), (-.62, 0, .95, .25, BL), (.62, 0, 1.05, .25, BL), (-.30, -.25, .60, .20, T), (.32, -.28, .66, .20, T)]:
                cyl(W_, (a, b, .2+h/2), w, w*.92, h, g); tore(mat('#f0c860', .3, .7), (a, b, .2+h), w*.98, .035, g); cyl(c, (a, b, .2+h+w*1.1), w*1.22, .01, w*2.3, g); sph(mat('#ffd23c', .2, .8), (a, b, .2+h+w*2.35), .045, g)
                for zz in np.arange(.5, h, .34): boite(mat('#4a5a9a', .2, vernis=1), (a, b-w*.96, .2+zz), (w*.38, .06, .17), g, bis=.02)
            boite(W_, (0, -.15, .42), (1.4, .5, .5), g); tour(mat('#7a4220', .6), [(0, .1), (.13, .1), (.13, .0), (0, 0)], g, l=(0, -.42, .45), r=(pi/2, 0, 0))
        w = tube(mat('#d8f6ff', .08, vernis=1, e=.35), [(1.0, -.75, .1), (1.05, -.92, .0), (1.05, -.95, -.6), (1.05, -.9, -1.6), (1.05, -.86, -2.5)], [.06, .09, .09, .07, .01], g)
    ile(-2.6, 4, 1.6, 1.25, 1); ile(4.1, 10, 4.4, 1.0); ile(3.1, 2, -2.6, .95); ile(-4.4, 14, 6.8, .8)
    M = mat('#ffffff', .8, sss=.2, e=.10)
    for y, z, n, e in [(24, -7.4, 8, 2.4), (12, -6.4, 7, 1.9), (3, -6.9, 7, 1.4), (1, -7.9, 8, 1.2)]:
        for i in range(n): B = [(rs.uniform(-1.1, 1.1), rs.uniform(-.4, .4), rs.uniform(-.4, .4), rs.uniform(.32, .60)) for _ in range(14)]; blob(M, B, .09, None, .05, l=((i-(n-1)/2)*2.5*e/1.7+rs.uniform(-.5, .5), y, z+rs.uniform(-.3, .3)), e=e)
    for x, y, z, e in [(3.6, 16, 1.4, .9), (-4.8, 18, -1.6, 1.0), (.8, 22, 8.2, 1.1), (-1.6, 9, -3.4, .5)]: blob(M, [(rs.uniform(-1.2, 1.2), 0, rs.uniform(-.2, .3), rs.uniform(.25, .5)) for _ in range(9)], .1, None, .05, l=(x, y, z), e=e)
    fond('casse-fond', rendu(720, 960, True))

"""L'Orage : l'escadrille des nuages d'orage, la fusée orange et son pilote, la mer de nuages sous la nébuleuse.   python bornes_orage.py [lutins] [fond]"""
from bornes_lib import *
Q = sys.argv[1:] or ['lutins', 'fond']
if 'lutins' in Q:
    P = Planche('orage')
    for k in range(3):
        for i in range(4):
            neuf(36); studio(); camera(larg=3.1); t = i/4*2*pi; g = G(e=(1+.05*sin(t), 1, 1-.05*sin(t)))
            col = ['#7a5cf0', '#2f9cf0', '#f0509c'][k]; som = ['#4a2cb0', '#1a5cb8', '#b0286c'][k]; M = mat(col, .42, sss=.35, vernis=.35, duvet=.5); D = mat(som, .4, vernis=.5); nuage(M, g)
            if k == 0:   # le chef : cornes et crocs
                for s in (-1, 1): tube(mat('#ffe9b8', .25, vernis=.8), [(s*.42, -.1, .72), (s*.70, -.12, 1.0), (s*.62, -.14, 1.28)], [.15, .11, .015], g); oeil(g, (s*.30, -.74, .12), .235, '#d01c3c', (-s*.3, -.4), M, .62, s*.42)
                bouche(g, (0, -.72, -.36), .34, .15, 4)
            elif k == 1:   # le pilote : lunettes d'aviateur, antenne
                tube(mat('#5a3418', .5, bruit=.2), [(-.98, .1, .22), (-.6, -.62, .30), (0, -.82, .30), (.6, -.62, .30), (.98, .1, .22)], .075, g)
                for s in (-1, 1): tore(mat('#f0b23c', .2, 1), (s*.29, -.80, .20), .235, .055, g, (pi/2, 0, 0)); oeil(g, (s*.29, -.72, .19), .21, '#0c2a5a', (-s*.2, -.5), M, .45, s*.25)
                bouche(g, (0, -.72, -.36), .20, .12, 2, -1); tube(D, [(0, 0, .9), (.05, 0, 1.12), (.02+.08*sin(t), 0, 1.30)], .035, g); sph(mat('#ffe14a', .3, e=3), (.02+.08*sin(t), 0, 1.34), .10, g)
            else:   # la petite peste : ailes de chauve-souris
                f = .55*sin(t)
                for s in (-1, 1):
                    a = G(g, (s*.80, .15, .10), (0, s*(-.25+f), s*.25)); plaque(D, [(s*x, z) for x, z in [(0, -.12), (.10, .34), (.52, .62), (.60, .22), (.50, .02), (.36, .12), (.28, -.10), (.14, .02)][::s]], .05, a, .02); tube(mat(som, .35, vernis=.6), [(0, 0, .1), (s*.2, 0, .42), (s*.54, 0, .64)], [.05, .04, .015], a)
                    oeil(g, (s*.28, -.74, .10), .23, '#4a1a8a', (-s*.25, -.35), M, .38, s*.18); cyl(mat(som, .3, vernis=.7), (s*.22, 0, 1.02), .10, .01, .34, g, (0, s*.3, 0))
                bouche(g, (0, -.72, -.34), .26, .17, 2)
            P.met(f'n{k}_{i}', rendu(116, 116))
    for i in range(5):   # la fusée
        a = (i-2)/2; neuf(48); studio(bord1='#ffb060'); camera(larg=3.0); g = G(r=(0, a*.30, a*.85)); R = mat('#ff6a1c', .22, vernis=1); J = mat('#ffd23c', .25, vernis=1); C = mat('#e8ecf4', .2, .85)
        tour(R, [(0, 1.32), (.10, 1.24), (.26, .98), (.40, .58), (.47, .10), (.45, -.40), (.36, -.80), (.30, -.90), (0, -.90)], g); tour(mat('#fff4e2', .25, vernis=1), [(0, 1.345), (.10, 1.26), (.262, .99), (.275, .95)], g); tore(C, (0, 0, -.42), .455, .045, g); tour(C, [(.24, -.86), (.30, -.92), (.36, -1.12), (.28, -1.12), (.2, -.95)], g)
        for q in range(4):
            r = G(g, r=(0, 0, q*pi/2+pi/4)); plaque(J, [(.40, .05), (.72, -.32), (.86, -.98), (.60, -.80), (.36, -.72)], .09, r, .03); sph(mat('#ff3a5a', .2, vernis=1), (.86, 0, -.98), .07, r)
        tore(mat('#ffd23c', .2, .9), (0, -.40, .20), .30, .055, g, (pi/2-.12, 0, 0)); sph(mat('#12204a', .1), (0, -.26, .20), (.28, .16, .28), g); n = G(g, (0, -.40, .15), e=.235); nuage(mat('#ffffff', .5, sss=.4, e=.10), n, k=.1, pas=.08)
        for s in (-1, 1): oeil(n, (s*.32, -.72, .05), .24, '#1a1626')
        sph(mat('#9fe4ff', .02, verre=.0, vernis=1, e=.0), (-.12, -.655, .34), (.07, .02, .035), g); P.met(f'f{i}', rendu(124, 124))
    P.finir()
if 'fond' in Q:
    S = neuf(90); rs = np.random.default_rng(4); N = S.world.node_tree; bg = N.nodes['Background']; co = N.nodes.new('ShaderNodeTexCoord'); L = N.links.new   # le ciel : dégradé, nébuleuse, étoiles
    def nois(e, d, s=0): n = N.nodes.new('ShaderNodeTexNoise'); n.noise_dimensions = '4D'; n.inputs['Scale'].default_value = e; n.inputs['Detail'].default_value = d; n.inputs['W'].default_value = s; n.inputs['Distortion'].default_value = .9; L(co.outputs['Window'], n.inputs['Vector']); return n.outputs['Fac']
    def rampe(f, *K):
        r = N.nodes.new('ShaderNodeValToRGB'); E = r.color_ramp.elements
        while len(E) < len(K): E.new(.5)
        for e, (p, c) in zip(E, K): e.position = p; e.color = (*lin(c), 1)
        L(f, r.inputs[0]); return r.outputs[0]
    def mele(a, b, f=1., t='ADD'): m = N.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = t; m.inputs[0].default_value = f; L(a, m.inputs[6]); L(b, m.inputs[7]); return m.outputs[2]
    sp = N.nodes.new('ShaderNodeSeparateXYZ'); L(co.outputs['Window'], sp.inputs[0]); c = rampe(sp.outputs[1], (0, '#5a2a8c'), (.30, '#3a1c74'), (.62, '#140d3e'), (1, '#070620')); c = mele(c, rampe(nois(2.1, 7, 1), (.46, '#000000'), (.60, '#4a1f86'), (.74, '#c04aa8'))); c = mele(c, rampe(nois(2.9, 8, 5), (.52, '#000000'), (.68, '#15588c'), (.80, '#58c8e0')), .75); v = N.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 46; L(co.outputs['Window'], v.inputs['Vector']); c = mele(c, rampe(v.outputs['Distance'], (.0, '#ffffff'), (.045, '#8f9cff'), (.07, '#000000'))); L(c, bg.inputs[0]); bg.inputs[1].default_value = 1
    lampe((-14, 6, 16), '#ffd0f0', 9000, 5, (0, 20, 0)); lampe((12, 34, 5), '#ff4fb0', 16000, 8, (0, 24, -4)); lampe((-13, 30, 2), '#3aa0ff', 12000, 8, (0, 24, -5)); camera((0, -20, 0), (0, 0, 0), persp=.62)
    pl = noeuds('#e0a05a', '#7a3a6a', 1.1, .7, .5, axe=(.35, .35, 2.6)); q = G(l=(3.0, 16, 7.4), r=(.42, .30, 0)); sph(pl, e=2.0, p=q, n=64); tore(mat('#f0c890', .5, e=.12), R=3.2, r_=.40, p=q, n=96, e=(1, 1, .04)); tore(mat('#a06ad0', .5, e=.15), R=2.55, r_=.16, p=q, n=96, e=(1, 1, .05)); sph(noeuds('#b8c0e8', '#6a70a8', 2., .8, .6), (-4.6, 18, 4.2), .62, n=48)
    M = mat('#8a78d8', .8, sss=.0); M2 = mat('#5a48b0', .8)
    for j, (y, z, n) in enumerate([(30, -9.4, 9), (22, -9.2, 9), (13, -8.9, 8)]):
        for i in range(n): x = (i-(n-1)/2)*3.0+rs.uniform(-.8, .8); e = rs.uniform(1.5, 2.3); B = [(rs.uniform(-1, 1), rs.uniform(-.5, .5), rs.uniform(-.5, .45), rs.uniform(.35, .62)) for _ in range(15)]; blob([M2, M, mat('#a894f0', .8)][j], B, .10, None, .05, l=(x, y, z+rs.uniform(-.4, .4)), e=(e*1.15, e, e*.9))
    fond('orage-fond', rendu(720, 960, True))

"""(10.605) la salle de café : la maison du bar-tabac (tabac.py), sans le comptoir à cigarettes ni la presse — à la place, une longue banquette, ses guéridons, ses glaces, le portemanteau."""
import os
_s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tabac.py'), encoding='utf8').read()
_s = _s.replace("def tabac(): G.objet(N('b_taS')); murs_t(); coin_tabac(); bar(); presse();", '''def cote():
    with G.at(-W+.02, 4.8, 0, rz=pi/2):
        banquette(-3.3, 3.3, -.0); [gueridon(x, -1.0, i) for i, x in enumerate((-2.4, -.8, .8, 2.4))]; [chaise(x+q, -1.64, pi+q) for x, q in ((-2.4, .08), (-.8, -.1), (.8, .06), (2.4, -.07))]
        for a, b in ((-3.2, -1.2), (-1.0, 1.0), (1.2, 3.2)): bx(a, b, -.03, 0, 1.30, 2.45, 'lai', .012, 9); nappe([[(x, -.033, z) for x in np.linspace(a+.05, b-.05, 7)] for z in np.linspace(1.35, 2.40, 5)], 'miroir', vers=(0, -1, 0), L=9)
        for x in (-1.1, 1.1): lathe_y0(x, -.0, 1.95, [(.055, 0), (.055, .02), (0, .03)], 'lai'); lisr([(x, -.02, 1.95), (x, -.12, 1.92), (x, -.15, 2.0)], .009, 'lai', 6, 6); lathe(x, -.15, 2.0, [(.03, 0), (.075, .02), (.085, .10), (.05, .13), (.047, .13), (.08, .10), (.07, .02)], 'blt', F3(18, 12, 8), L=9)
        lettres('CAFÉ  ·  VINS FINS  ·  LIMONADE', 0, -.012, 2.72, .15, .006, 'ch4', SER, 1.05)
    # le portemanteau à boules, un parapluie, un manteau
    with G.at(-3.55, .72, 0):
        lathe(0, 0, 0, [(.22, 0), (.22, .02), (.05, .05), (.025, .10), (.022, 1.75), (.03, 1.80), (0, 1.84)], 'ch2', F3(14, 9, 6))
        for k in range(6):
            a = k*pi/3; lisr([(0, 0, 1.55), (.13*math.cos(a), .13*math.sin(a), 1.58), (.20*math.cos(a), .20*math.sin(a), 1.70)], .012, 'ch2', 6, 6); boule(.20*math.cos(a), .20*math.sin(a), 1.71, .022, 'lai', nu=8, nv=5)
def tabac(): G.objet(N('b_taS')); murs_t(); cote(); bar();''').replace("finition('tabac'", "finition('bistrot'")
assert 'cote(); bar();' in _s; exec(compile(_s, 'bistrot', 'exec'))

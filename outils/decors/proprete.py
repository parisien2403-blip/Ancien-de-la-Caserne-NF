# (10.552) La Propreté de Paris vers 1990 : le bac roulant vert, les sacs et les cartons du soir, la colonne à verre
#   python proprete.py <dossier> [échantillons] [leger|compte|apercu]     Repère : posé au sol, l'avant vers -y, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
for n, c, k in (('vba', '#2f6b3c', dict(rough=.55)), ('vba2', '#1f4c2b', dict(rough=.6)), ('pneu', '#17181a', {}), ('blb', '#eef0e8', {}), ('sacn', '#2a3a2e', dict(rough=.35)), ('sacg', '#3c4246', dict(rough=.35)), ('cart', '#b08a5c', {}), ('car2', '#94713f', {}), ('cage', '#c09a64', {}), ('vig', '#3c8a4c', dict(rough=.4)), ('vig2', '#1e4f2d', {})): mat(n, c, **k)
def b_(x0, x1, y0, y1, z0, z1, m, r=.008): lz(x0, x1, y0, y1, z0, z1, m, 0 if LOIN else r, 9)
def bac():   # 330 litres : la cuve évasée et ses nervures, le bourrelet, le couvercle bombé, la poignée, les deux roues, l'écu blanc
    w0, w1, d0, d1, h = .27, .33, .24, .33, .92; q = lambda t: (w0+(w1-w0)*t, d0+(d1-d0)*t, .12+(h-.12)*t)
    for s in S2:
        nappe([[(s*q(t)[0], y*q(t)[1], q(t)[2]) for y in (-1, 1)] for t in (0, 1)], 'vba', vers=(s, 0, 0), L=9); nappe([[(x*q(t)[0], s*q(t)[1], q(t)[2]) for x in (-1, 1)] for t in (0, 1)], 'vba', vers=(0, s, 0), L=9)
        if not LOIN: [tube([(s*(q(t)[0]+.004), y*q(t)[1], q(t)[2]) for t in (.12, .9)], .014, 'vba2', 5, L=9) for y in (-.55, 0, .55)]; [tube([(x*q(t)[0], -q(t)[1]-.004, q(t)[2]) for t in (.08, .30)], .014, 'vba2', 5, L=9) for x in (s*.7, s*.25)]
        lathe_ = [(.0, -.03), (.135, -.03), (.145, 0), (.135, .03), (0, .03)]; A = np.linspace(0, 2*pi, F3(17, 11, 9)); nappe([[(s*(.24+u), .27+r*math.cos(a), .145+r*math.sin(a)) for a in A] for r, u in ((.0, .035), (.10, .035), (.14, .02), (.14, -.03))], 'pneu', vers=None, L=9) if False else [tube([(s*.215, .27, .145), (s*.285, .27, .145)], .14, 'pneu', F3(16, 10, 8), L=9), tube([(s*.284, .27, .145), (s*.292, .27, .145)], .07, 'vba2', 10, L=9)]
    b_(-w1-.03, w1+.03, -d1-.03, d1+.03, h-.02, h+.035, 'vba2', .012); T = np.linspace(-1, 1, F3(9, 5, 3))
    nappe([[(x*(w1+.02), y*(d1+.02), h+.04+.10*(1-abs(x)**3)*(1-abs(y)**3)) for x in T] for y in T], 'vba', vers=(0, 0, 1), L=9); tube([(-.24, d1+.03, h), (-.24, d1+.10, h+.02), (.24, d1+.10, h+.02), (.24, d1+.03, h)], .016, 'vba2', 6, L=9)
    b_(-.13, .13, -.318, -.302, .52, .72, 'blb', .003); LOIN or [b_(-.10, .10, -.322, -.316, .56+.045*k, .58+.045*k, 'vba2', 0) for k in range(3)]
def sac(x, y, r, m, k):
    U, V = F3(12, 8, 6), F3(8, 6, 4); g = np.random.default_rng(k); f = g.uniform(.88, 1.1, 8); P = [[(x+r*math.sin(pi*v/V)**.8*math.cos(a)*np.interp(a % 6.28, np.arange(8)*.9, f), y+r*.9*math.sin(pi*v/V)**.8*math.sin(a)*np.interp((a+2) % 6.28, np.arange(8)*.9, f), max(.0, r*.82-r*.86*math.cos(pi*v/V))) for a in np.linspace(0, 2*pi, U+1)] for v in range(V+1)]
    nappe(P, m, vers=None, L=9) if False else boule(x, y, r*.72, r, m, (1*f[0], .9*f[1], .84), U, V); tube([(x, y, r*1.45), (x+.02, y, r*1.62), (x+.05, y+.02, r*1.85)], [.05, .02, .055], m, 6, L=9)
def sacs():
    sac(-.45, .02, .27, 'sacn', 1); sac(.02, .10, .30, 'sacg', 2); sac(-.20, -.24, .23, 'sacn', 3)
    b_(.38, .84, -.12, .26, 0, .34, 'cart', .004); b_(.44, .78, -.08, .20, .34, .58, 'car2', .004); LOIN or b_(.60, .62, -.123, .263, .01, .342, 'blb', 0)
    if not LOIN:
        for k in range(3): z = .02+.13*k; [b_(-1.12, -.72, y-.008, y+.008, z+q, z+q+.045, 'cage', 0) for y in (-.14, .14) for q in (0, .06)]; [b_(x-.012, x+.012, -.15, .15, z, z+.12, 'cage', 0) for x in (-1.11, -.73)]
    else: b_(-1.12, -.72, -.15, .15, 0, .38, 'cage')
def verre():   # l'igloo : deux coques, l'anneau de levage, les hublots
    lathe(0, 0, 0, [(.0, .02), (.62, .02), (.66, .06), (.70, .45), (.70, .80), (.64, 1.12), (.50, 1.38), (.30, 1.54), (.12, 1.60), (0, 1.61)], 'vig', F3(32, 18, 10), L=9); lathe(0, 0, .74, [(.70, 0), (.725, .02), (.725, .08), (.70, .10)], 'vig2', F3(32, 18, 10), L=9)
    tube([(.10*math.cos(a), 0, 1.68+.10*math.sin(a)) for a in np.linspace(0, 2*pi, F3(13, 9, 6))], .018, 'pneu', 6, L=9)
    for a in (0, pi/2, pi, 3*pi/2):
        with G.at(0, 0, 0, rz=a): boule(0, -.605, 1.14, .13, 'pneu', (1, .42, 1), F3(16, 10, 6), F3(8, 6, 4)); LOIN or tube([(.15*math.cos(t), -.655+.05*math.sin(t), 1.14+.15*math.sin(t)) for t in np.linspace(0, 2*pi, 17)], .022, 'vig2', 6, L=9)
    b_(-.24, .24, -.722, -.69, .30, .62, 'blb', .004); LOIN or [b_(-.18, .18, -.727, -.72, .36+.08*k, .40+.08*k, 'vig2', 0) for k in range(3)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for n, f in (('pr_bac', bac), ('pr_sac', sacs), ('pr_ver', verre)): G.objet(N(n)); f()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('proprete', sols={}, r_l=.04, clair=.1)

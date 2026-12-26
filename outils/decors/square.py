# Le square Montholon (rue La Fayette) : la grille de fonte verte à volutes, ses portillons, les arceaux des pelouses, le kiosque rond, le monument aux ouvrières parisiennes, le bac à sable et son toboggan
#   python square.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
for n, c, k in (('gv', '#2f5a48', {}), ('gv2', '#25483a', {}), ('zincs', '#7f8b92', {}), ('boisk', '#8a6a44', {}), ('acier', '#c3c8ca', {}), ('rouge_', '#b5342a', {}), ('jaune_', '#d9a52c', {}), ('sable_', '#d8c193', {}), ('bronze_', '#5f6f5c', {})): mat(n, c, **k)
def ouvriere(k):   # une cousette de la Belle Époque : la longue jupe, la taille fine, le grand chapeau, un panier ou un bouquet
    def f():
        statues.corps(plis=13+k, larg=.90, ph=.7*k, manteau=0); statues.tete(barbe=0, cheveux=1)
        with G.at(0, 0, .972, ry=(-.12, .10, -.05, .14)[k]): lathe(0, .004, 0, [(.0, .062), (.040, .060), (.056, .040), (.060, .010), (.125, .002), (.130, -.006), (.058, -.010), (0, -.010)], 'x', 26); [boule(.062*math.cos(a), .062*math.sin(a), .020, .020, 'x', (1, 1, .8), 8, 6) for a in np.linspace(0, 2*pi, 9)[:-1]]
        boule(0, -.070, .735, .050, 'x', (1.5, .7, .9), 12, 8); lathe(0, 0, .600, [(.104, 0), (.108, .012), (.104, .024)], 'x', 24)
        if k == 1: statues.bras(1, (.150, -.02, .62), (.050, -.125, .60)); statues.bras(-1, (.150, -.02, .62), (.050, -.125, .60)); [boule(.03*math.cos(a)*q, -.135, .63+.03*math.sin(a)*q, .024, 'x', None or (1, 1, 1), 7, 5) for a in np.arange(6)*pi/3 for q in (0, 1)]
        else: statues.bras(1, (.165, 0, .62), (.175, -.075, .52)); statues.bras(-1, (.165, 0, .62), (.175, -.075, .52))
        if k == 3: lathe(.185, -.08, .36, [(.040, 0), (.055, .06), (.058, .07), (.050, .07), (0, .05)], 'x', 14); tube([(.185+.05*math.cos(a), -.08, .43+.09*math.sin(a)) for a in np.linspace(0, pi, 9)], .008, 'x', 5)
    return f
def rinceau(cx, z0, h, w, m='gv'):   # un panneau de la grille : les deux grandes volutes adossées, la palmette, l'anneau
    y = 0; r = .013 if not LOIN else .018
    if LOIN: [tube([(cx+s*w*.42*math.sin(t), y, z0+h*(.5-.42*math.cos(t))) for t in np.linspace(0, pi, 5)], r, m, 3, L=9) for s in S2]; return
    for s in S2:
        for q in S2:
            T = np.linspace(0, 1, F3(12, 9, 5)); tube([(cx+s*(w*.24-(w*.21)*(1-.80*t)*math.cos(q*0+t*2.5*pi)), y, z0+h*.5+q*(h*.25+(h*.21)*(1-.80*t)*math.sin(t*2.5*pi))) for t in T], [r*(1.25-.5*t) for t in T], m, 4, L=9)
        boule(cx+s*w*.24, y, z0+h*.25, .024, m, (1, .8, 1), 8, 6); boule(cx+s*w*.24, y, z0+h*.75, .024, m, (1, .8, 1), 8, 6)
    tube([(cx+.055*math.cos(a), y, z0+h*.5+.055*math.sin(a)) for a in np.linspace(0, 2*pi, 13)], r, m, 5, L=9)
    for k in (-1, 0, 1): boule(cx+.045*k, y, z0+h*.5+.12-.02*abs(k), .024, m, (.55, .5, 1.6), 7, 6); boule(cx+.045*k, y, z0+h*.5-.12+.02*abs(k), .024, m, (.55, .5, 1.6), 7, 6)
def barre(x0, x1, z, e=.022, m='gv'): lz(x0, x1, -e, e, z-e*.8, z+e*.8, m, .004, 9)
def poteau(x, h=1.42):
    lathe(x, 0, .20, [(.060, 0), (.060, .08), (.040, .11), (.034, .16), (.030, h-.34), (.045, h-.31), (.050, h-.28), (.030, h-.25), (.026, h-.22), (.055, h-.14), (.030, h-.05), (.006, h+.03), (0, h+.04)], 'gv', F3(12, 8, 5), L=9)
def grille(l=2.):
    bx(-l/2, l/2, -.16, .16, 0, .20, 'pjc', .02, 2); [barre(-l/2, l/2, z) for z in (.28, .40, 1.14, 1.26)]; n = 3; w = l/n
    for i in range(n): rinceau(-l/2+(i+.5)*w, .40, .74, w); i and tube([(-l/2+i*w, 0, .28), (-l/2+i*w, 0, 1.36)], .014, 'gv', F3(6, 5, 3), L=9)
    if not LOIN: [boule(-l/2+(i+.5)*l/18, 0, .34, .020, 'gv', (1.3, .6, 1), 6, 5) for i in range(18)]; [boule(-l/2+(i+.5)*l/18, 0, 1.20, .020, 'gv', (1.3, .6, 1), 6, 5) for i in range(18)]
    [boule(-l/2+(i+.5)*l/12, 0, 1.325, .022, 'gv', (.6, .5, 1.9), 6, 5) for i in range(12)]; poteau(-l/2)
def portillon():   # deux piles de fonte, les deux vantaux ouverts vers le jardin, l'écriteau
    for s in S2:
        lz(s*1.62-.17, s*1.62+.17, -.17, .17, 0, .30, 'pjc', .02, 2); lathe(s*1.62, 0, .30, [(.12, 0), (.12, .10), (.085, .15), (.080, 1.45), (.11, 1.50), (.13, 1.56), (.08, 1.62), (.05, 1.68), (.12, 1.80), (.12, 1.90), (.05, 2.02), (0, 2.05)], 'gv', F3(16, 10, 6), L=9)
        with G.at(s*1.54, .10, 0, rz=-s*1.35): w = -s*1.45; a, b = sorted((0, w)); [barre(a, b, z) for z in (.14, .30, 1.22, 1.40)]; [tube([(x, 0, .14), (x, 0, 1.40)], .018, 'gv', F3(6, 5, 3), L=9) for x in (0, w)]; rinceau(w*.27, .30, .92, .70); rinceau(w*.73, .30, .92, .70)
def arceau(): tube([(-.24+.48*(1-math.cos(t))/2, 0, .02+.27*math.sin(t)) for t in np.linspace(0, pi, F3(13, 9, 5))], .011, 'gv2', F3(6, 4, 3), L=9)
def kiosque():   # l'abri rond : huit poteaux de fonte, l'aisselier ajouré, la banquette, le toit de zinc à lanternon
    R = 2.7; lathe(0, 0, 0, [(R+.35, 0), (R+.35, .14), (0, .15)], 'pjc', F3(40, 24, 12)); n = 8; P = [(R*math.cos(2*pi*(i+.5)/n), R*math.sin(2*pi*(i+.5)/n)) for i in range(n)]
    for x, y in P: lathe(x, y, .14, [(.10, 0), (.10, .20), (.06, .28), (.05, .9), (.065, .95), (.045, 1.0), (.045, 2.35), (.08, 2.42), (.10, 2.56), (.10, 2.62)], 'gv', F3(12, 8, 5), L=9)
    for i in range(n):
        a, b = P[i], P[(i+1) % n]; f = lambda t, z: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, z); tube([f(0, 2.70), f(1, 2.70)], .07, 'gv', 6, L=9); tube([f(0, 2.36), f(1, 2.36)], .02, 'gv', 5, L=9)
        for k in range(1, 8): tube([f(k/8, 2.36), f(k/8, 2.68)], .012, 'gv', 4, L=9)
        for q in ((0, .30), (1, .70)): tube([f(q[0], 1.85), f((q[0]+q[1])/2, 2.18), f(q[1], 2.36)], .018, 'gv', 5, L=9)
        if i not in (5, 6): c = lambda t, e, z: tuple(v*e for v in f(t, 0)[:2])+(z,); [G.add([c(.08, .97-.055*j, .60), c(.92, .97-.055*j, .60), c(.92, .93-.055*j, .60), c(.08, .93-.055*j, .60), c(.08, .97-.055*j, .56), c(.92, .97-.055*j, .56), c(.92, .93-.055*j, .56), c(.08, .93-.055*j, .56)], [np.array([[0, 3, 2, 1], [4, 5, 6, 7], [2, 3, 7, 6], [0, 1, 5, 4]])], 'boisk', L=9) for j in range(4)]; tube([c(.2, .90, .14), c(.2, .90, .58)], .03, 'gv2', 5, L=9); tube([c(.8, .90, .14), c(.8, .90, .58)], .03, 'gv2', 5, L=9)
    m = F3(48, 24, 16); lathe(0, 0, 2.70, [(R+.55, -.06), (R+.62, .00), (R+.60, .06), (R*.62, .62), (.62, .98), (.60, 1.02)], 'zincs', m); lathe(0, 0, 2.66, [(R+.55, 0), (0, .30)], 'boisk', m)
    if not LOIN: [tube([((R+.58)*math.cos(a), (R+.58)*math.sin(a), 2.80), (.62*math.cos(a), .62*math.sin(a), 3.73)], .018, 'zincs', 4, L=9) for a in np.arange(24)*pi/12]
    lathe(0, 0, 3.68, [(.56, 0), (.56, .42), (.80, .44), (.78, .52), (.30, .80), (.08, .94), (.05, 1.10), (.10, 1.18), (.02, 1.45), (0, 1.5)], 'zincs', F3(24, 14, 8))
def monument():   # le socle de pierre et les quatre ouvrières qui vont bras dessus, bras dessous
    for a, b, z0, z1 in ((2.25, 1.55, 0, .16), (1.95, 1.25, .16, .32)): bx(-a, a, -b, b, z0, z1, 'pjc', .02, 2)
    bx(-1.55, 1.55, -.80, .80, .32, 1.62, 'pj', .03, 2); tr(rect(-1.55, 1.55, -.80, .80), [(.14, .32), (.14, .46), (.05, .58), (0, .60)]); tr(rect(-1.55, 1.55, -.80, .80), [(0, 1.44), (.07, 1.48), (.12, 1.56), (.12, 1.66), (0, 1.68)])
    if not LOIN: profil([(-1.25, .74), (1.25, .74), (1.25, 1.34), (-1.25, 1.34)], [(0, .80), (0, .83), (.04, .84), (.06, .80)], 'pjs', L=9); [boule(s*1.40, -.82, .74+.12*i, .055, 'pjs', (1, .6, 1), 7, 5) for s in S2 for i in range(6)]
    for k, x in enumerate((-.99, -.33, .33, .99)): V, T = statues.MOD['ouv%d' % k]; e = G.at(x, -.10+.10*(k % 2), 1.66, rz=(-.10, .06, -.05, .10)[k]); e.__enter__(); G.add(V*[1.95*(1 if k < 2 else -1), 1.95, 1.95], [T if k < 2 else T[:, ::-1]], 'pjs', L=99, ang=62); e.__exit__(None, None, None)
    lz(-1.42, 1.42, -.55, .60, 1.64, 1.72, 'pjs', .02, 9)
def jeux():   # le bac à sable, la margelle de pierre, le toboggan de tôle, le tape-cul
    for a in (((-3.2, 3.2, -2.4, -2.15)), ((-3.2, 3.2, 2.15, 2.4)), ((-3.2, -2.95, -2.15, 2.15)), ((2.95, 3.2, -2.15, 2.15))): bx(*a, 0, .30, 'pjc', .03, 2)
    xs, ys = np.linspace(-2.95, 2.95, F3(24, 14, 6)), np.linspace(-2.15, 2.15, F3(18, 10, 5)); nappe([[(x, y, .16+.05*math.sin(x*2.3+y)*math.cos(y*2.7)+.03*math.sin(x*5)*math.sin(y*4.1)) for x in xs] for y in ys], 'sable_', vers=(0, 0, 1))
    T = np.linspace(0, 1, 13); C = [(-2.2+3.6*t, 2.05-1.80*(t+.10*math.sin(2*pi*t))*.98) for t in T]; X = lambda u: 3.6+u   # le toboggan, à côté du bac
    for (x0, z0), (x1, z1) in zip(C, C[1:]): nappe([[(x, y, z) for y in (-.24, .24)] for x, z in ((X(x0), z0), (X(x1), z1))], 'acier', vers=(0, 0, 1), L=9)
    for s in S2: tube([(X(x), s*.26, z+.10) for x, z in C], .035, 'rouge_', F3(8, 6, 4), L=9); [tube([(X(x), s*.26, 0), (X(x), s*.26, z)], .03, 'jaune_', 6, L=9) for x, z in (C[0], C[5], C[-1])]; tube([(X(-2.95), s*.26, 0), (X(-2.2), s*.26, 2.05), (X(-2.2), s*.26, 2.75)], .03, 'jaune_', 6, L=9)
    [tube([(X(-2.95+.75*k/7), -.26, 2.05*k/7), (X(-2.95+.75*k/7), .26, 2.05*k/7)], .022, 'rouge_', 5, L=9) for k in range(1, 8)]; tube([(X(-2.2), -.26, 2.75), (X(-2.2), .26, 2.75)], .03, 'jaune_', 6, L=9)
def carre_():
    G.objet(N('sq_gr')); grille(); G.objet(N('sq_pt')); portillon(); G.objet(N('sq_arc')); arceau(); G.objet(N('sq_kio')); kiosque(); G.objet(N('sq_mon')); monument(); G.objet(N('sq_jeu')); jeux()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; [modele('ouv%d' % k, ouvriere(k), .007, 5200, 500) for k in range(4)]; carre_()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('square', sols={}, r_l=.08, clair=.14)

# (10.555) L'intérieur du Memphis (inventé, dans l'esprit de sa devanture) : le vestiaire, la grande salle noir et or, la piste en contrebas, le grand soleil derrière le disc-jockey, le bar sous son auvent rayé, les alcôves léopard
#   python memphis.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu ; la porte à y = 0, le fond à y = 20 ; la piste à -0,9 m
import os; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/tabac.py').read().split("\nW, P, H_ = ")[0])
_f = open(_d+'/memphis_f.py').read(); exec(_f[_f.index("def pave("):_f.index("def persienne(")]); exec(_f[_f.index("for n, c, k in (('mno'"):_f.index("\nW, H1")])
def bt(x0, x1, y0, y1, z0, z1, m, b=0): brut(x0, x1, y0, y1, z0, z1, m); G.add([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], [np.array([[1, 0, 3, 2]])], m, L=9)
POL = '../../../../..'+_d+'/polices/SpicyRice-Regular.ttf'; SAN = 'LiberationSans-Bold.ttf'; W, P, H_ = 8., 20., 4.4; PX, PY0, PY1, PZ = 3.6, 8., 16., -.9
for n, c, k in (('mno', '#2a2a2f', dict(refl=.3, rough=.3)), ('mno2', '#3a3a41', dict(refl=.15, rough=.5)), ('mno3', '#17171a', {}), ('mor', '#e8aa2c', dict(refl=.3, rough=.35)), ('mor2', '#b67d1c', dict(refl=.3, rough=.4)), ('vel', '#8e1626', {}), ('vel2', '#6c0f1c', {}), ('moq', '#5a1420', {}), ('moq2', '#c98a24', {}), ('leo', '#d9a14e', {}), ('leo2', '#8a5a24', {}), ('leo3', '#24180f', {}), ('chr', '#c9ced4', dict(refl=.6, rough=.15)), ('gl', '#dfeef4', dict(refl=.5, rough=.1)), ('b1', '#2f7a3c', {}), ('b2', '#c97a1e', {}), ('b3', '#7a1f2a', {}), ('b4', '#e6e2d2', {}), ('b5', '#2a5fb0', {}), ('b6', '#d8c23a', {}), ('vyl', '#141416', dict(refl=.4, rough=.25)), ('v1', '#ffd9a0', {}), ('v2', '#ff4a5a', {}), ('v3', '#7fd8ff', {}), ('v4', '#ff8ad0', {}), ('v5', '#8dff9a', {}), ('vlb', '#fff6e0', {}), ('pmu', '#6d6a78', {}), ('man1', '#3a4a6a', {}), ('man2', '#7a5a3a', {}), ('man3', '#8a2a3a', {}), ('man4', '#2a2a2e', {}), ('man5', '#b8ad94', {})): mat(n, c, **k)
def tenture(d, c, s, a, b, z0, z1, m='vel', amp=.045, p=.21):   # le velours plissé, sa frange d'or
    n = max(4, int((b-a)/p*F3(6, 4, 2))); U = np.linspace(a, b, n); f = lambda u: c+s*(.05+amp*math.sin(u*2*pi/p)+.012*math.sin(u*5.1)); Q = lambda u, z, e=0: (u, f(u)+s*e, z) if d == 'x' else (f(u)+s*e, u, z)
    nappe([[Q(u, z) for u in U] for z in np.linspace(z0, z1, 4)], m, vers=(0, s, 0) if d == 'x' else (s, 0, 0), L=9); nappe([[Q(u, z, .006) for u in U] for z in (z0, z0+.09)], 'mor', vers=(0, s, 0) if d == 'x' else (s, 0, 0), L=9)
def frise(d, c, s, a, b, z0, z1, p=.16):   # la frise en touches de piano
    boite_m(d, c, s, a, b, 0, .07, z0, z1, 'mno', .004); [boite_m(d, c, s, a, b, 0, .085, z, z+.03, 'mor', .002) for z in (z0-.03, z1)]; p = p if not LOIN else p*3; n = int((b-a)/p)
    for i in range(n): u = a+(i+.5)*(b-a)/n; q = [(u-p*.27, z0+.02), (u+p*.27, z0+.02), (u+p*.27, z1-.02), (u-p*.27, z1-.02)]; e = c+s*.073; V = [(x, e, z) if d == 'x' else (e, x, z) for x, z in q]; G.add(V, [np.array([[0, 1, 2, 3] if (s < 0) == (d == 'x') else [3, 2, 1, 0]])], 'mor' if i % 2 else 'mbl', L=9)
def dado(d, c, s, a, b, h=1.15):   # le soubassement noir, ses lames d'or
    boite_m(d, c, s, a, b, 0, .04, 0, h, 'mno', .004); boite_m(d, c, s, a, b, 0, .07, 0, .14, 'mno2', .006); boite_m(d, c, s, a, b, 0, .08, h, h+.05, 'mor', .008); n = max(1, round((b-a)/1.15)); w = (b-a)/n
    for i in range(n): u0, u1 = a+i*w+.08, a+(i+1)*w-.08; [boite_m(d, c, s, u0, u1, .03, .055, z, z+.045, 'mor', .003) for z in np.arange(.24, h-.1, .115 if not LOIN else .23)]
def mur_c(d, c, s, a, b, drap=True): dado(d, c, s, a, b); (tenture if drap else (lambda *q, **k: boite_m(d, c, s, a, b, 0, .03, 1.2, 3.42, 'vel2', .004)))(d, c, s, a, b, 1.22, 3.42); frise(d, c, s, a, b, 3.45, 3.80); boite_m(d, c, s, a, b, 0, .03, 3.8, H_, 'mno3', .002)
def tache(o, u, v, r, k):   # la rosette du léopard, sur un plan
    o, u, v = map(np.asarray, (o, u, v)); n = np.cross(u, v); n = n/np.linalg.norm(n)*.0025; T = np.linspace(0, 2*pi, 7)[:-1]+k; f = lambda q, a, e=1: tuple(o+n*e+u*q*r*math.cos(a)*1.15+v*q*r*math.sin(a)*.9); G.add([f(.55, a) for a in T], [np.arange(6)[None]], 'leo2', L=9)
    for j in range(3 if not MOB else 2): a = k+j*2.1; G.add([f(.62, a, 1.6), f(1.05, a+.1, 1.6), f(1., a+1.15, 1.6), f(.6, a+1.3, 1.6)], [np.array([[0, 1, 2, 3]])], 'leo3', L=9)
def leopard(o, U, V, pas=.105):   # couvrir un pan de rosettes ; U, V : les deux côtés du pan
    if LOIN: return
    o, U, V = map(np.asarray, (o, U, V)); a, b = np.linalg.norm(U), np.linalg.norm(V); u, v = U/a, V/b; pas *= 1.45 if MOB else 1; nx, ny = max(1, int(a/pas)), max(1, int(b/pas))
    for i in range(nx):
        for j in range(ny): k = math.sin(i*12.99+j*78.2+a*7)*437.5; q = k-math.floor(k); tache(o+u*(i+.5+(.5 if j % 2 else 0)*.9+(q-.5)*.3)*a/(nx+.5)+v*(j+.5+(q-.5)*.3)*b/ny, u, v, pas*(.36+.10*q), q*6)
def piste():
    # le sol de l'étage : la moquette pourpre semée de soleils d'or, percée de la piste et de son escalier
    for a, b, c, d in ((-W, W, 0, 6.4), (-W, -1.5, 6.4, 8), (1.5, W, 6.4, 8), (-W, -PX, 8, 16), (PX, W, 8, 16), (-W, W, 16, P)): nappe([[(x, y, 0) for x in np.linspace(a, b, max(2, int((b-a)/.5)+1))] for y in np.linspace(c, d, max(2, int((d-c)/.5)+1))], 'moq', vers=(0, 0, 1), L=9)
    if not LOIN:
        for i in range(17):
            for j in range(21):
                x, y = -7.6+i*.95+(.47 if j % 2 else 0), .5+j*.95
                if x > 7.8 or -PX-.3 < x < PX+.3 and 7.7 < y < 16.3 or abs(x) < 1.8 and 6.1 < y < 8: continue
                [G.add([(x+r*math.cos(t), y+r*math.sin(t), .003) for r, t in ((.05, a-.3), (.17, a-.12), (.17, a+.12), (.05, a+.3))], [np.array([[0, 1, 2, 3]])], 'moq2', L=9) for a in np.arange(8 if not MOB else 5)*2*pi/(8 if not MOB else 5)]
    for k in range(5): y = 6.4+k*.32; z = -(k+1)*.18; bt(-1.5, 1.5, y, y+.33, -1.0, z, 'mno'); bt(-1.5, 1.5, y-.012, y, z, z+.18, 'mno2'); bt(-1.5, 1.5, y-.02, y+.015, z+.17, z+.185, 'mor')
    nappe([[(x, y, PZ) for x in np.linspace(-PX, PX, 13)] for y in np.linspace(7.9, PY1, 14)], 'mno', vers=(0, 0, 1), L=9)
    for d, c, s, a, b in (('x', PY1, -1, -PX, PX), ('x', PY0, 1, -PX, -1.5), ('x', PY0, 1, 1.5, PX), ('y', -PX, 1, PY0, PY1), ('y', PX, -1, PY0, PY1)): 
        with G.at(0, 0, PZ): boite_m(d, c, s, a, b, 0, .03, 0, .9, 'mno', .004); frise(d, c, s, a, b, .42, .76, .14)
        boite_m(d, c, s, a-.04, b+.04, -.12, .05, -.05, .035, 'mor', .010)
    for s in S2: bt(*sorted((s*1.5, s*1.44)), 6.4, 8, -1, .03, 'mno2')
    def gc(p, q):   # le garde-corps de laiton, un demi-soleil dans chaque travée
        p, q = np.array(p), np.array(q); l = np.linalg.norm(q-p); n = max(1, round(l/1.3)); a = math.atan2(q[1]-p[1], q[0]-p[0])
        with G.at(p[0], p[1], 0, rz=a):
            for i in range(n+1): lathe(l*i/n, 0, .03, [(.045, 0), (.045, .02), (.02, .05), (.02, .88), (.032, .90), (.032, .93), (.0, .96)], 'mor', F3(12, 8, 5), L=9)
            [tube([(0, 0, z), (l, 0, z)], r, 'mor', F3(9, 6, 4), L=9) for z, r in ((.95, .026), (.16, .012))]
            for i in range(0 if LOIN else n):
                c = l*(i+.5)/n; w = l/n/2-.08; tube([(c+w*math.cos(t), 0, .17+min(w, .62)*math.sin(t)) for t in np.linspace(0, pi, 15)], .010, 'mor', 5, L=9); tube([(c+w*.32*math.cos(t), 0, .17+w*.32*math.sin(t)) for t in np.linspace(0, pi, 9)], .010, 'mor', 5, L=9)
                [tube([(c+w*.32*math.cos(t), 0, .17+w*.32*math.sin(t)), (c+w*.98*math.cos(t), 0, .17+min(w, .62)*.98*math.sin(t))], .007, 'mor', 4, L=9) for t in np.linspace(0, pi, 9)[1:-1]]
    e = .10; gc((-PX-e, PY0-e), (-1.55, PY0-e)); gc((1.55, PY0-e), (PX+e, PY0-e)); gc((-PX-e, PY0-e), (-PX-e, PY1+e)); gc((PX+e, PY0-e), (PX+e, PY1+e)); gc((-PX-e, PY1+e), (PX+e, PY1+e)); gc((-1.55, 6.4), (-1.55, PY0-e)); gc((1.55, 6.4), (1.55, PY0-e))
    for x, y in ((-4.15, 7.45), (4.15, 7.45), (-4.15, 16.55), (4.15, 16.55)):   # les colonnes en touches de piano
        lathe(x, y, 0, [(.30, 0), (.30, .10), (.24, .16), (.22, .22), (.22, H_-.5), (.25, H_-.42), (.34, H_-.12), (.34, H_)], 'mno', F3(28, 16, 9), L=9); [lathe(x, y, z, [(.226, 0), (.24, .02), (.24, .05), (.226, .07)], 'mor', F3(28, 16, 9), L=9) for z in (.24, 1.2, 2.6, H_-.6)]
        for i in range(0 if LOIN else 14): a = i*2*pi/14; [G.add([(x+.2235*math.cos(a+q), y+.2235*math.sin(a+q), z) for z in (z0, z1) for q in ((-.10, 0, .10) if z == z0 else (.10, 0, -.10))], [np.array([[0, 1, 4, 5], [1, 2, 3, 4]])], 'mor' if i % 2 else 'mbl', L=9) for z0, z1 in ((.36, 1.12), (2.72, H_-.68))]
def plafond():   # le plafond noir ; au-dessus de la piste, le grand soleil d'or
    nappe([[(x, y, H_) for x in np.linspace(-W, W, 17)] for y in np.linspace(0, P, 21)], 'mno3', vers=(0, 0, -1), L=9)
    for c in np.arange(-6, 6.1, 4): bt(c-.12, c+.12, 0, P, H_-.16, H_, 'mno'); LOIN or [bt(c+s*.12-.012, c+s*.12+.012, 0, P, H_-.17, H_-.14, 'mor2') for s in S2]
    for y in np.arange(3.4, P, 4.2): bt(-W, W, y-.12, y+.12, H_-.16, H_, 'mno')
    cx, cy = 0, 12; z = H_-.18; T = np.linspace(0, 2*pi, F3(49, 33, 17)); nappe([[(cx+r*math.cos(t), cy+r*math.sin(t), zz) for t in T] for r, zz in ((3.45, H_), (3.45, z), (3.2, z-.06), (.0, z-.06))], 'mno', vers=(0, 0, -1), L=9)
    for i in range(24): a = 2*pi*i/24; G.add([(cx+r*math.cos(t), cy+r*math.sin(t), z-.07) for r, t in ((.75, a+.085), (3.05, a+.06), (3.05, a-.06), (.75, a-.085))], [np.array([[0, 1, 2, 3]])], 'mor' if i % 2 else 'mro', L=9)
    for r in (.62, 3.15): nappe([[(cx+q*math.cos(t), cy+q*math.sin(t), z-.075) for t in T] for q in (r, r+.07)], 'mor', vers=(0, 0, -1), L=9)
    # le pont de lumière : quatre poutres d'aluminium, les projecteurs en boîte de conserve
    zt = H_-.75; R = 2.75; K = [(-R, 12-R-.6), (R, 12-R-.6), (R, 12+R+.6), (-R, 12+R+.6)]
    for (x0, y0), (x1, y1) in zip(K, K[1:]+K[:1]):
        l = math.hypot(x1-x0, y1-y0)
        with G.at(x0, y0, zt, rz=math.atan2(y1-y0, x1-x0)):
            [tube([(0, u, v), (l, u, v)], .022, 'chr', F3(6, 5, 4), L=9) for u, v in ((-.11, -.10), (.11, -.10), (0, .12))]; n = int(l/.4)
            if not LOIN: [tube([(l*i/n, (-.11, .11, 0)[i % 3], (-.10, -.10, .12)[i % 3]), (l*(i+1)/n, (-.11, .11, 0)[(i+1) % 3], (-.10, -.10, .12)[(i+1) % 3])], .010, 'chr', 4, L=9) for i in range(n)]
            for i in range(4):
                u = l*(i+.5)/4; tube([(u, 0, -.1), (u, 0, -.2)], .014, 'mno3', 4, L=9)
                with G.at(u, .02, -.32, rx=-.75): lathe(0, 0, -.16, [(.085, 0), (.10, .02), (.10, .22), (.06, .30), (0, .31)], 'mno2', F3(14, 9, 6), L=9)
    [tube([(x, y, zt+.1), (x, y, H_)], .012, 'chr', 4, L=9) for x, y in K]
def murs():
    mur_c('y', W, -1, 3.3, P); mur_c('y', -W, 1, 14.9, P); mur_c('x', P, -1, -W, W, False); bt(-W-.02, -W, 3.2, 15, 0, H_, 'mno3')
    # le mur du soleil, derrière le disc-jockey : l'estrade, l'arc rayonnant
    bt(-3.9, 3.9, 19.55, 19.98, .0, .30, 'mno2'); lune_g()
    # la cloison d'entrée et son arche de rideaux ; le vestiaire à gauche, la caisse à droite
    for s in S2: a, b = sorted((s*1.35, s*W)); mur_c('x', 3.3, 1, a, b); bt(a, b, 3.12, 3.30, 0, H_, 'mno3')
    bt(-1.35, 1.35, 3.12, 3.32, 2.75, H_, 'mno3'); frise('x', 3.30, 1, -1.35, 1.35, 3.45, 3.80); frise('x', 3.12, -1, -2.4, 2.4, 2.9, 3.2); [bx(*sorted((s*1.28, s*1.42)), 3.06, 3.40, 0, 2.82, 'mor', .02, 9) for s in S2]; bx(-1.42, 1.42, 3.06, 3.40, 2.75, 2.88, 'mor', .02, 9)
    for s in S2: a, b = sorted((s*1.42, s*2.4)); dado('x', 3.12, -1, a, b); tenture('x', 3.12, -1, a, b, 1.22, 2.88)
    for s in S2:   # les rideaux relevés par une embrasse
        n = F3(26, 16, 8); nappe([[(s*(1.27-(.62*(1-t)**.8 if t < .62 else .62*(.38**.8)*(1-(t-.62)/.38*.45))*(i/(n-1))-.0), 3.22+.035*math.sin(i*1.5), 2.74-2.7*t) for i in range(n)] for t in np.linspace(0, 1, F3(14, 9, 5))], 'vel', double=True, L=9); boule(s*1.2, 3.17, 1.06, .07, 'mor', (1.6, 1, .6), 9, 6)
    bt(-2.4, 2.4, -.02, .0, 0, H_, 'mno3'); bt(-2.42, -2.4, 0, 3.2, 0, .02, 'mno3'); mur_c('y', 2.4, -1, 0, 3.12); bt(-2.4, 2.4, 0, .02, 2.6, H_, 'vel2')
    for s in S2:   # la porte de la rue, vue de dedans
        a, b = sorted((s*.03, s*1.15)); bt(a, b, .02, .05, .02, 2.45, 'vel'); [bt(q-.04, q+.04, .02, .08, 0, 2.5, 'mor') for q in (a+.04, b-.04)]; tube([(s*.14, .06, .9), (s*.14, .13, .95), (s*.14, .13, 1.6), (s*.14, .06, 1.65)], .018, 'mor', 7, L=9); LOIN or [G.add([(s*.6+r*math.cos(t), .056, 1.35-r*math.sin(t)) for r, t in ((.10, q-.10), (.40, q-.07), (.40, q+.07), (.10, q+.10))], [np.array([[3, 2, 1, 0]])], 'mor', L=9) for q in np.arange(12)*pi/6]
        dado('x', 0, 1, *sorted((s*1.2, s*2.4))); tenture('x', 0, 1, *sorted((s*1.2, s*2.4)), 1.22, 2.9)
def lune_g():
    with G.at(0, 19.90, .32): 
        T = np.linspace(0, pi, F3(41, 25, 13)); G.add([(3.75*math.cos(t), 0, 3.75*math.sin(t)) for t in T], [np.arange(len(T))[None]], 'mno', L=9); nappe([[(r*math.cos(t), y, r*math.sin(t)) for t in T] for r, y in ((3.75, 0), (3.75, -.10), (3.90, -.10), (3.90, 0))], 'mor', double=True, L=9)
def vestiaire():   # la banque du vestiaire, les manteaux sur leurs portants, les tickets
    bx(-2.72, -2.34, .55, 2.75, 0, 1.0, 'mno', .02, 9); bx(-2.80, -2.28, .50, 2.80, 1.0, 1.06, 'mor', .012, 9); [bx(-2.345, -2.325, .62, 2.68, z, z+.045, 'mor', .003, 9) for z in np.arange(.2, .92, .115)]
    [bt(-2.5, -2.38, *q, 0, H_, 'mno3') for q in ((0, .5), (2.8, 3.12))]; bt(-2.5, -2.38, .5, 2.8, 2.35, H_, 'mno3'); frise('y', -2.38, 1, .3, 2.95, 2.42, 2.68)
    bt(-5.6, -5.5, 0, 3.12, 0, H_, 'vel2'); nappe([[(x, y, H_-.9) for x in (-5.6, -2.4)] for y in (0, 3.12)], 'mno3', vers=(0, 0, -1), L=9); [bt(-5.6, -2.5, *q, 0, H_, 'vel2') for q in ((0, .05), (3.07, 3.12))]
    for r, x in enumerate((-5.05, -4.2)):
        tube([(x, .15, 1.72), (x, 2.95, 1.72)], .018, 'chr', 6, L=9)
        for i in range(F3(15, 10, 6)):
            y = .3+i*2.5/F3(15, 10, 6); m = ('man4', 'man1', 'man2', 'man5', 'man3')[(i*3+r) % 5]; l = .95+.25*((i*7+r) % 4)/3
            nappe([[(x+u*(.13+.10*min(1, v*5)+.05*v), y+q*(.035+.02*math.sin(u*4+i)), 1.62-l*v) for u in np.linspace(-1, 1, 7)] for v in (0, .06, .2, .6, 1) for q in (1,)], m, double=True, L=9); lisr([(x-.2, y, 1.58), (x, y, 1.66), (x+.2, y, 1.58)], .010, 'man2', 5, 3)
    bx(-2.62, -2.42, 2.05, 2.45, 1.06, 1.16, 'mor2', .01, 9); [bx(-2.60+k*.05, -2.57+k*.05, 2.1, 2.4, 1.16, 1.21, 'b4', .002, 9) for k in range(3)]; lathe(-2.55, 1.0, 1.06, [(.09, 0), (.11, .03), (.10, .035), (.06, .012), (0, .012)], 'chr', F3(18, 11, 7), L=9)
def bar_m():   # le bar : la façade capitonnée, le comptoir noir, l'auvent rayé de la devanture, les étagères lumineuses
    y0, y1 = 4.6, 14.6; yc = (y0+y1)/2; w = (y1-y0)/2
    with G.at(-5.6, yc, 0, rz=pi/2):   # -y local : vers la salle
        bx(-w, w, 0, .10, 0, 1.06, 'mno', .01, 9); bx(-w-.05, w+.05, -.14, .52, 1.06, 1.13, 'mno', .02, 9); bx(-w-.06, w+.06, -.155, -.135, 1.065, 1.12, 'mor', .005, 9); bx(-w, w, .10, .42, .82, .86, 'mno2', .004, 9)
        n = 20; dw = 2*w/n
        for i in range(n if not LOIN else 0):
            for j in range(3): x, z = -w+(i+.5)*dw, .36+j*.24; nappe([[(x+u*dw/2, -.004-.045*(1-u*u)**.6*(1-v*v)**.6, z+v*.12) for u in np.linspace(-1, 1, 5)] for v in np.linspace(-1, 1, 5)], 'vel', vers=(0, -1, 0), L=9)
        [boule(-w+i*dw, -.012, .24+j*.24, .016, 'mor', nu=7, nv=4) for i in range(1, n) for j in range(4)] if not LOIN else 0; bx(-w, w, -.03, 0, .0, .22, 'mno2', .006, 9); tube([(-w, -.22, .20), (w, -.22, .20)], .024, 'mor', 8, L=9); [tube([(x, -.22, .20), (x, 0, .20)], .014, 'mor', 5, L=9) for x in np.linspace(-w+.3, w-.3, 8)]
        # l'auvent rayé au-dessus du comptoir, suspendu
        with G.at(0, 1.0, 0): berceau(-w, w, 2.62, .55, 1.25, ray=1); touches(-w+.05, w-.05, -1.255, 2.66, 2.80, .12, .06); bt(-w, w, -1.262, -1.23, 2.60, 2.64, 'mor'); nappe([[(x, y, 2.60) for x in (-w, w)] for y in (-1.25, 1.4)], 'mno3', vers=(0, 0, -1), L=9)
        # les verres suspendus, la pompe à bière, les shakers, les verres servis
        if not LOIN:
            for i in range(0, 44): x = -w+.4+i*.21; lathe(x, .30, 2.36, [(.030, .22), (.030, .215), (.005, .20), (.005, .12), (.034, .09), (.040, .02), (.036, 0)], 'gl', F3(10, 7, 5), L=9)
        for x in (-1.6, 2.2): lathe(x, .26, 1.13, [(.09, 0), (.09, .02), (.05, .05), (.05, .32), (.11, .36), (.11, .46), (0, .47)], 'mor', F3(18, 11, 7), L=9); [tube([(x+q*.07, .24, 1.55), (x+q*.07, .10, 1.55), (x+q*.07, .10, 1.48)], .012, 'chr', 6, L=9) for q in (-1, 0, 1)]; [lathe(x+q*.07, .19, 1.59, [(.012, 0), (.018, .06), (.012, .13), (0, .14)], ('b3', 'mbl', 'b1')[q+1], 7, L=9) for q in (-1, 0, 1)]
        for i, x in enumerate((-4.2, -3.1, -2.4, -.6, .5, 1.3, 3.0, 3.9)): (lathe(x, .02, 1.13, [(.024, 0), (.026, .004), (.030, .14), (.028, .14), (.024, .01)], 'gl', F3(12, 8, 6), L=9), lathe(x, .02, 1.136, [(.0235, 0), (.027, .10), (0, .10)], ('b6', 'b2', 'b3', 'b5')[i % 4], F3(12, 8, 6), L=9)) if i % 2 else (lathe(x, .02, 1.13, [(.032, 0), (.032, .004), (.004, .01), (.004, .09), (.052, .15), (.050, .15), (.004, .095)], 'gl', F3(14, 9, 6), L=9), lathe(x, .02, 1.225, [(.006, 0), (.044, .05), (0, .05)], ('b3', 'b6')[i//2 % 2], F3(14, 9, 6), L=9), boule(x+.04, .02, 1.285, .012, 'b3', nu=6, nv=4))
        [lathe(x, .30, 1.13, [(.04, 0), (.048, .12), (.036, .15), (.036, .19), (.018, .22), (0, .225)], 'chr', F3(14, 9, 6), L=9) for x in (-.1, .02)]; lathe(-2.9, .28, 1.13, [(.10, 0), (.13, .18), (.125, .18), (.095, .01)], 'chr', F3(18, 11, 7), L=9)
        for k in range(8): tabouret_l(-w+.9+k*(2*w-1.8)/7, -.55)
    with G.at(-7.98, yc, 0, rz=pi/2):   # le mur de bouteilles
        bx(-w, w, -.50, 0, 0, .92, 'mno', .01, 9); bx(-w, w, -.54, 0, .92, .97, 'mor2', .008, 9); nb = 8; dw = 2*w/nb; bt(-w, w, -.03, 0, .97, 2.6, 'mno3')
        for i in range(nb+1): x = -w+i*dw; bx(x-.04, x+.04, -.36, 0, .97, 2.6, 'mor', .006, 9)
        for i in range(nb):
            a, b = -w+i*dw+.05, -w+(i+1)*dw-.05; [bt(a, b, -.33, -.03, z-.02, z, 'gl') for z in (1.42, 1.86, 2.26)]; [cadre_b(a+q*(b-a)/2+.02, a+(q+1)*(b-a)/2-.02, .10, .86, -.50, -1) for q in (0, 1)] if not LOIN else 0
            if LOIN: [bt(a+.1, b-.1, -.24, -.12, z, z+.25, ('b1', 'b2', 'b3')[k]) for k, z in enumerate((.97, 1.42, 1.86))]; continue
            for r, z in enumerate((.97, 1.42, 1.86, 2.26)): m_ = int((b-a)/(.115 if not MOB else .19)); [bout(a+(q+.5)*(b-a)/m_, -.18, z, i*13+r*7+q, .26 if r < 3 else .22) for q in range(m_)]
def bout(x, y, z, k, h):   # une bouteille de bar
    m = ('b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'gl')[(k*5+k//3) % 7]; r = h*(.13+.03*(k % 3)/2); lathe(x, y, z, [(r, 0), (r, h*.58), (r*.40, h*.74), (r*.36, h*.95), (0, h*.97)], m, F3(9, 6, 5), L=9); lathe(x, y, z+h*.94, [(r*.44, 0), (r*.44, h*.07), (0, h*.075)], ('mor', 'mno', 'mro')[k % 3], 6, L=9); lathe(x, y, z+h*.18, [(r*1.03, 0), (r*1.03, h*.26)], ('b4', 'mor', 'mbl', 'mro')[k % 4], F3(9, 6, 5), L=9, ferme=False)
def tabouret_l(x, y):   # le tabouret chromé, l'assise léopard
    lathe(x, y, 0, [(.20, 0), (.20, .015), (.05, .05), (.028, .08), (.028, .70), (.10, .72)], 'chr', F3(18, 11, 7), L=9); lathe(x, y, .72, [(.17, 0), (.185, .02), (.185, .055), (.16, .085), (0, .092)], 'leo', F3(20, 12, 8), L=9); lathe(x, y, .715, [(.188, 0), (.192, .012), (.188, .024)], 'mor', F3(20, 12, 8), L=9, ferme=False); LOIN or tube([(x+.15*math.cos(t), y+.15*math.sin(t), .30) for t in np.linspace(0, 2*pi, 15)], .010, 'chr', 5, L=9)
    LOIN or [tache((x+.115*math.cos(a)*q, y+.115*math.sin(a)*q, .812), (1, 0, 0), (0, 1, 0), .040, a) for q, a in [(0, 0)]+[(1, a) for a in np.arange(6)*pi/3]]
ALC = (4.95, 8.25, 11.55, 14.85)
def alcoves():   # quatre alcôves : la banquette léopard en fer à cheval, la table et sa lampe, la bouteille dans son seau
    for k, y in enumerate(ALC):
        with G.at(W-.04, y, 0, rz=-pi/2):   # -y local : vers la salle ; x local de -1.5 à 1.5
            for a, b, c, d in ((-1.5, 1.5, -.62, -.16), (-1.5, -1.0, -1.75, -.62), (1.0, 1.5, -1.75, -.62)): bx(a, b, c, d, .12, .34, 'mno', .02, 9); bx(a, b, c, d, .33, .47, 'leo', .045, 9)
            bx(-1.5, 1.5, -.18, 0, .30, 1.10, 'leo', .05, 9); [bx(*sorted((s*1.5, s*1.36)), -1.75, -.16, .30, .98, 'leo', .05, 9) for s in S2]; bx(-1.52, 1.52, -.20, .02, 1.09, 1.13, 'mor', .012, 9); [bx(*sorted((s*1.53, s*1.34)), -1.79, -.1, .97, 1.01, 'mor', .012, 9) for s in S2]
            leopard((-1.32, -.62, .474), (2.64, 0, 0), (0, .42, 0)); leopard((-1.33, -.184, .50), (2.66, 0, 0), (0, 0, .56)); [leopard((s*1.18-.17, -1.72, .474), (.34, 0, 0), (0, 1.08, 0)) for s in S2]; leopard((-1.356, -1.7, .5), (0, 1.5, 0), (0, 0, .44)); leopard((1.356, -.2, .5), (0, -1.5, 0), (0, 0, .44))
            lathe(0, -1.15, 0, [(.26, 0), (.26, .02), (.05, .06), (.035, .10), (.035, .60), (.14, .64)], 'mor', F3(20, 12, 8), L=9); lathe(0, -1.15, .64, [(.42, 0), (.43, .01), (.43, .03), (0, .032)], 'mno', F3(28, 16, 9), L=9); lathe(0, -1.15, .642, [(.432, 0), (.436, .012), (.432, .024)], 'mor', F3(28, 16, 9), L=9, ferme=False)
            lathe(.0, -1.02, .672, [(.05, 0), (.05, .01), (.012, .02), (.012, .16), (.0, .17)], 'mor', F3(12, 8, 6), L=9)
            if k % 2 == 0: lathe(-.20, -1.22, .672, [(.075, 0), (.10, .19), (.108, .195), (.095, .19), (.07, .01)], 'chr', F3(20, 12, 8), L=9); [boule(-.20+.05*math.cos(a), -1.22+.05*math.sin(a), .85, .022, 'gl', nu=5, nv=3) for a in np.arange(6)]; lathe_t((-.19, -1.22, .74), (.25, 0, 1), [(.040, 0), (.040, .16), (.014, .24), (.014, .31), (0, .32)], 'b1'); lathe_t((-.112, -1.22, 1.05), (.25, 0, 1), [(.018, -.10), (.018, .02), (0, .025)], 'mor')
            for q, (x, z) in enumerate(((.18, -1.05), (.10, -1.36), (-.05, -1.32))[:2+k % 2]): lathe(x, z, .672, [(.026, 0), (.026, .003), (.004, .008), (.004, .08), (.020, .10), (.024, .19), (.022, .19), (.018, .10)], 'gl', F3(12, 8, 6), L=9); lathe(x, z, .775, [(.017, 0), (.021, .06), (0, .06)], 'b6', F3(10, 7, 5), L=9)
            lathe(.25, -1.28, .672, [(.05, 0), (.06, .02), (.052, .02), (.04, .006), (0, .006)], 'chr', F3(14, 9, 6), L=9)
        if k < 3: yy = y+1.65; bx(W-1.9, W-.05, yy-.06, yy+.06, 0, 1.45, 'mno', .015, 9); bx(W-1.94, W-.05, yy-.075, yy+.075, 1.45, 1.51, 'mor', .012, 9); lathe(W-1.9, yy, 0, [(.09, 0), (.09, 1.5), (.12, 1.55), (.12, 1.6), (0, 1.62)], 'mor', F3(16, 10, 7), L=9); [frise('x', yy+s*.06, s, W-1.8, W-.1, .95, 1.25, .14) for s in S2]
def console():   # la cabine du disc-jockey : les deux platines, la table de mixage, les bacs de disques, les enceintes
    bt(-2.5, 2.5, 16.55, 19.5, 0, .28, 'mno2'); bt(-2.52, 2.52, 16.53, 16.56, .25, .30, 'mor')
    with G.at(0, 16.75, .28):
        bx(-1.75, 1.75, 0, .10, 0, 1.0, 'mno', .02, 9); [bx(*sorted((s*1.75, s*1.65)), 0, .85, 0, 1.0, 'mno', .02, 9) for s in S2]; bx(-1.80, 1.80, -.05, .72, 1.0, 1.06, 'mno2', .015, 9); bx(-1.81, 1.81, -.065, -.045, 1.005, 1.055, 'mor', .004, 9); [bx(-1.7, 1.7, -.015, 0, z, z+.04, 'mor', .003, 9) for z in (.06, .90)]
        with G.at(0, 0, 0): soleil(0, .36, -.03, .62); lettres('Memphis', 0, -.03, .10, .24, .03, 'mro', POL, 1.)
        for s in S2:
            touches(*sorted((s*.80, s*1.62)), -.008, .16, .84, .115, .055)
            with G.at(s*.98, .34, 1.06):
                bx(-.24, .24, -.19, .19, 0, .10, 'chr', .012, 9); lathe(-.04, 0, .10, [(.165, 0), (.168, .012), (.155, .022), (0, .022)], 'chr', F3(30, 18, 10), L=9); lathe(-.04, 0, .122, [(.150, 0), (.150, .003), (.052, .0035)], 'vyl', F3(30, 18, 10), L=9); lathe(-.04, 0, .1262, [(.050, 0), (0, .001)], 'mro' if s > 0 else 'b5', F3(20, 12, 8), L=9); lathe(-.04, 0, .126, [(.004, 0), (.004, .012), (0, .013)], 'chr', 6, L=9)
                lathe(.17, .12, .10, [(.035, 0), (.035, .03), (.015, .05), (0, .05)], 'chr', F3(12, 8, 6), L=9); lisr([(.17, .13, .145), (.17, .0, .145), (.15, -.06, .14), (.10, -.10, .133)], .006, 'chr', 6, 4); bx(.075, .115, -.125, -.085, .124, .136, 'mno3', .003, 9); bx(.18, .20, -.14, -.02, .10, .108, 'mno3', .001, 9)
        bx(-.42, .42, .16, .56, 1.06, 1.16, 'mno3', .01, 9)
        if not LOIN: [bx(-.38+i*.095-.010, -.38+i*.095+.010, .20+.0, .24+.05*((i*3) % 4), 1.16, 1.175, 'chr', .003, 9) for i in range(9)]; [lathe(-.38+i*.095, .34+j*.06, 1.16, [(.013, 0), (.011, .018), (0, .019)], ('mbl', 'mro', 'mor')[(i+j) % 3], 7, L=9) for i in range(9) for j in range(3)]
        lisr([(-.52, .45, 1.10), (-.60, .45, 1.24), (-.52, .45, 1.30), (-.44, .45, 1.24), (-.52, .45, 1.10)], .010, 'mno3', 6, 5); [boule(x, .45, 1.10, .04, 'mno3', (.6, 1, 1), 9, 6) for x in (-.57, -.47)]; tube([(.52, .55, 1.06), (.52, .5, 1.30), (.46, .3, 1.36)], .008, 'chr', 5, L=9)
    for s in S2:   # derrière : les bacs à disques ; aux coins de la piste, les murs d'enceintes
        for i in range(2):
            x = s*(.75+i*.72); y = 18.7; bx(x-.32, x+.32, y-.17, y+.17, .28, .80, 'mno2', .01, 9); [bx(x-.29+q*.035, x-.268+q*.035, y-.155, y+.155, .52, .86-.02*(q % 3), ('b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'mro')[(q*3+i) % 7], .001, 9) for q in range(F3(17, 10, 5))]
        with G.at(s*3.15, 16.95, 0, rz=s*.35):
            for z, h, d, r in ((0, .92, .62, .24), (.94, .92, .62, .24), (1.88, .62, .46, .15)):
                bx(-.42, .42, -.05, d, z, z+h, 'mno3', .02, 9); [bx(*sorted((q*.42, q*.36)), -.065, -.045, z+.01, z+h-.01, 'mno2', .004, 9) for q in S2]
                for c in ((h*.5,) if r > .2 else (h*.36, h*.78)): R = r if c < h*.6 else .08; lathe_y0(0, -.05, z+c, [(R*1.22, 0), (R*1.22, .02), (R*1.05, .025), (R*.95, .0), (R*.45, -.06), (R*.36, -.045), (0, -.02)], 'mno2'); LOIN or [boule(R*1.13*math.cos(a), -.075, z+c+R*1.13*math.sin(a), .010, 'chr', nu=5, nv=3) for a in np.arange(8)*pi/4]
def fond_salle():   # au fond : les toilettes, le téléphone, le distributeur, la porte privée
    for x, t in ((5.0, 'DAMES'), (6.2, 'HOMMES'), (-6.6, 'PRIVÉ')):
        with G.at(x, P-.05, 0): bx(-.45, .45, -.05, 0, 0, 2.1, 'mno', .01, 9); bx(-.52, .52, -.07, .0, 2.1, 2.2, 'mor', .01, 9); [bx(*sorted((s*.52, s*.45)), -.07, 0, 0, 2.15, 'mor', .01, 9) for s in S2]; [cadre_b(-.34, .34, a, b, -.05, -1, 'mno2', 'mor2') for a, b in ((.15, .95), (1.1, 1.95))]; boule(.36, -.09, 1.02, .03, 'mor', nu=9, nv=6); lettres(t, 0, -.072, 2.24, .10, .008, 'mor', SAN)
    with G.at(-5.1, P-.05, 0):   # le distributeur de cigarettes
        bx(-.40, .40, -.36, 0, .12, 1.65, 'mro', .02, 9); bx(-.35, .35, -.375, -.355, .85, 1.55, 'mbl', .004, 9); [bx(-.31+q*.105, -.225+q*.105, -.385, -.37, 1.12+r*.20, 1.27+r*.20, ('b1', 'b2', 'b3', 'b5', 'b6', 'mor')[(q*5+r) % 6], .002, 9) for q in range(6) for r in range(2)]; [bx(-.30+q*.105, -.235+q*.105, -.40, -.36, .90, .96, 'chr', .006, 9) for q in range(6)]; bx(-.3, .3, -.38, -.34, .35, .55, 'mno3', .01, 9)
    with G.at(7.3, P-.05, 0): bx(-.24, .24, -.18, 0, 1.05, 1.75, 'chr', .02, 9); [bx(-.04+q*.055, -.0+q*.055, -.19, -.175, 1.30+r*.055, 1.34+r*.055, 'mno3', .002, 9) for q in range(3) for r in range(4)]; lisr([(-.15, -.21, 1.30), (-.15, -.26, 1.36), (-.15, -.26, 1.58), (-.15, -.21, 1.64)], .022, 'mno3', 7, 5); lisr([(-.15, -.22, 1.29), (-.10, -.25, 1.0), (.05, -.2, .95), (.0, -.08, 1.06)], .007, 'chr', 5, 7)
def ampoules():   # ce qui brille tout seul : les guirlandes, les étagères du bar, les lampes des alcôves, l'arc du grand soleil
    y0, y1 = 4.6, 14.6; yc = 9.6; w = 5.
    with G.at(-7.98, yc, 0, rz=pi/2):
        for i in range(8): a = -w+i*1.25+.05; [nappe([[(x, -.034, z) for x in (a, a+1.15)] for z in q], m, vers=(0, -1, 0), L=9) for q, m in (((.98, 1.39), 'v1'), ((1.43, 1.83), 'v4' if i % 2 else 'v1'), ((1.87, 2.23), 'v1'), ((2.27, 2.58), 'v3' if i % 2 else 'v1'))]
    with G.at(-5.6, yc, 0, rz=pi/2): tube([(-w, -.10, 1.03), (w, -.10, 1.03)], .013, 'v2', 5, L=9); [boule(-w+.25+i*.5, -.0, 2.57, .045, 'vlb', nu=F3(8, 6, 5), nv=F3(5, 4, 3)) for i in range(20)]
    for y in ALC:
        with G.at(W-.04, y, 0, rz=-pi/2): lathe(0, -1.02, .82, [(.095, 0), (.06, .13), (.055, .13), (.09, 0)], 'v1', F3(18, 11, 7), L=9)
    T = np.linspace(0, 2*pi, F3(49, 33, 17)); [boule(3.32*math.cos(a), 12+3.32*math.sin(a), H_-.25, .05, 'vlb', nu=F3(8, 6, 4), nv=F3(5, 4, 3)) for a in np.arange(F3(40, 28, 16))*2*pi/F3(40, 28, 16)]
    for d, c, a, b in (('x', PY1-.07, -PX, PX), ('y', -PX+.07, PY0, PY1), ('y', PX-.07, PY0, PY1)): n = int((b-a)/F3(.33, .5, 1.)); [boule(*((u, c) if d == 'x' else (c, u)), -.60, .026, 'vlb', nu=6, nv=4) for u in a+(np.arange(n)+.5)*(b-a)/n]
    with G.at(0, 19.86, .32):
        n = 13; R = 3.6; r = 1.5
        for i in range(n): t0, t1 = pi*(i+.2)/n, pi*(i+.8)/n; G.add([(q*r*math.cos(t), 0, q*r*math.sin(t)) for q, t in ((.36, t0), (.93, t0), (.93, t1), (.36, t1))], [np.array([[0, 1, 2, 3]])], 'mor', L=9)
        T = np.linspace(0, pi, 33); nappe([[(q*math.cos(t), -.001, q*math.sin(t)) for t in T] for q in (r, r*1.12)], 'mbl', vers=(0, -1, 0), L=9); G.add([(0, 0, 0)]+[(.42*math.cos(t), -.002, .42*math.sin(t)) for t in np.linspace(0, pi, 17)], [np.array([[0, i+1, i+2] for i in range(16)])], 'mbl', L=9)
        for i in range(17): goutte(0, 0, 0, pi*(i+.5)/17, r*1.22, R*(.80 if i % 2 == 0 else .74), .115, 'mbl' if i % 2 == 0 else 'mro')
    lettres('MEMPHIS', 0, 19.8, 3.72, .50, .05, 'mor', POL, 1.12)
    with G.at(-2.36, 1.65, 0, rz=pi/2): lettres('VESTIAIRE', 0, -.02, 2.74, .17, .02, 'mor', SAN, 1.1)
    with G.at(0, 3.06, 0): lettres('Memphis', 0, -.03, 3.30, .46, .03, 'mro', POL)
    with G.at(2.36, 1.55, 0, rz=-pi/2): bt(-.55, .55, -.05, -.02, 1.35, 2.45, 'v1'); bt(-.5, .5, -.055, -.045, 1.40, 2.40, 'mno3'); soleil(0, 1.72, -.06, .42); [lettres(t, 0, -.06, z, h, .002, 'mor' if h > .06 else 'mbl', SAN) for t, z, h in (('ENTRÉE  70 F', 2.24, .085), ('avec une consommation', 2.16, .04), ('DISCO · FUNK · NEW WAVE', 1.56, .05), ('jusqu’à l’aube', 1.47, .045))]
def club(): G.objet(N('b_meS')); piste(); plafond(); murs(); vestiaire(); bar_m(); alcoves(); console(); fond_salle(); G.objet(N('v_meN')); ampoules()
LAMPES['b_meS'] = [(x, y, 3.0, 1.) for x in (-4.8, 0, 5) for y in (5.5, 9.5, 13.5, 17.8)]+[(0, 12, 1.2, 1.2), (0, 1.5, 2.4, .6), (-4.6, 1.5, 2.6, .4), (-6.8, 7, 1.8, .5), (-6.8, 12, 1.8, .5)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; club()
SANS_FOND = True
tout(False); [G.objs.__setitem__(n, G.objs.pop(n)) for n in list(G.objs)]
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('memphis', sols={n: None for n in G.objs}, vu=('v_meN',), r_l=.05, clair=.14)

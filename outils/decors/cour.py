# La cour d'honneur de la caserne : le bâtiment à l'horloge, les deux pavillons aux garages voûtés, la façade du porche et ses deux ailes de brique
#   python cour.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y vers l'intérieur (0 = le nu du mur, 30 cm devant l'ancien), z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/caserne.py').read().split('def tout(')[0]); exec(open(ICI+'/voute.py').read().split('PL, HT, LV')[1].split('\n', 1)[1].split('def cote(')[0]) if False else None
mat('briq', '#ffffff', tex='brique', ech=.98); mat('briqc', '#f3d9cf', tex='brique', ech=.98)
for n, c in dict(pb='#f4f0e6', pb2='#ebe4d4', pb3='#f8f5ee').items(): mat(n, c, tex='taille', ech=1.4)
for n, c in dict(toile_='#e8dcc0', vertp='#24382f', carm='#8c7b5e', ardo='#454e5a', ardo2='#525c69', ardo3='#3b434e', bronze='#7a5a30', beige='#d9c8a0', carrel='#b98a5a', cuiv='#b87a45').items(): mat(n, c)
mat('joint', '#cdc2ac', tex='taille', ech=1.2); D = .28; PB = lambda: ('pb', 'pb', 'pb2', 'pb3')[int(NR.integers(4))]
def lz(x0, x1, y0, y1, z0, z1, m, b=.008, L=9): bx(x0, x1, y0, y1, z0, z1, m, b, L=L)
def pierres(x0, x1, z0, z1, h=.46, trous=(), l=.95, dec=0, y=-.035):   # l'appareil : chaque pierre, son arête abattue ; trous : (x0, x1, z0, z1) ou l'arc (cx, r, hs)
    nappe([[(x, 0, z) for x in (x0, x1)] for z in (z0, z1)], 'joint', vers=(0, -1, 0), L=1.2) if not trous else None
    n = max(1, round((z1-z0)/h)); h = (z1-z0)/n
    for i in range(n):
        a, b = z0+i*h, z0+(i+1)*h; S = [(x0, x1)]
        for t in trous:
            u, v, c, d = t[:4]
            if b <= c+.02 or a >= d-.02: continue
            if len(t) > 4 and a >= t[4]-.02: cx, r, hs = (u+v)/2, (v-u)/2, t[4]; q = math.sqrt(max(0, r*r-min(r, max(0, a-hs))**2)); u, v = cx-q, cx+q
            S = [w for p, q in S for w in ((p, min(q, u)), (max(p, v), q)) if w[1]-w[0] > .03]
        for p, q in S:
            k = max(1, round((q-p)/l)); C = [p+(q-p)*e/k for e in range(k+1)]
            if (i+dec) % 2: C = [p]+[p+(q-p)*(e+.5)/k for e in range(k)]+[q] if k > 1 else ([p, p+(q-p)*.6, q] if q-p > .75 else C)
            for u, v in zip(C, C[1:]): lz(u+.004, v-.004, y, 0, a+.004, b-.004, PB(), .010, L=.7)
def fondp(x0, x1, z0, z1, w, a, b, m='joint', c=0): trouer(x0, x1, z0, z1, w, a, b, m, D) if not c else None
def socle_(x0, x1, t=None): [(lz(p, q, -.10, 0, 0, .52, 'socle', .02, L=.6), bande(p, q, [(.10, .52), (.08, .56), (.04, .60), (0, .60)], 'pb2', False)) for p, q in ([(x0, x1)] if not t else [(x0, t[0]), (t[1], x1)]) if q-p > .02]
def lesene(P, H, w=.36):   # la chaîne de brique en saillie, qui cache la couture des travées
    lz(-P/2, -P/2+w, -.045, 0, 0, H, 'briq', .004, L=1)
def mur_b(P, H, w, a, b): trouer(-P/2, P/2, 0, H, w, a, b, 'briq', D); lesene(P, H)
def encadre(w, a, b, l=.17, s=.075, cle=True, appui=True, cons=True):   # l'encadrement de pierre blanche : chambranle mouluré, crossettes, clé, appui sur consoles
    pts = [(w+l, a), (w+l, b+l), (-w-l, b+l), (-w-l, a)]; profil(pts, [(0, 0), (0, s), (l, s), (l, 0)] if LOIN else [(0, 0), (0, s*.8), (.02, s), (.045, s*.75), (l*.6, s*.72), (l*.68, s), (l, s), (l, 0)], 'pb', ferme=False, L=.6)
    if cle: V = [(-.09, b-.03), (.09, b-.03), (.135, b+l+.07), (-.135, b+l+.07)]; G.add([(x, -s-.05, z) for x, z in V]+[(x, 0, z) for x, z in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'pb3', L=1, ang=20)
    if appui: bande(-w-l-.05, w+l+.05, [(.05, a-.13), (.10, a-.09), (.14, a-.06), (.14, a-.01), (0, a+.02)], 'pb'); cons and [lz(s_*(w+l*.4)-.065, s_*(w+l*.4)+.065, -.09, 0, a-.32, a-.12, 'pb', .018) for s_ in S2]
def croisee(w, a, b, pb=(.36, .68), y=.13, m='blanc', imp=None):   # la croisée blanche à petits bois
    [lz(*sorted((s*w, s*(w-.065))), y-.01, y+.05, a, b, m) for s in S2]; lz(-.04, .04, y-.02, y+.05, a, b, m, .010); [lz(-w, w, y-.01, y+.05, z, z+h, m) for z, h in ((a, .11), (b-.06, .06))]; LOIN or [lz(-w, w, y, y+.03, a+(b-a)*t-.011, a+(b-a)*t+.011, m, .004) for t in pb]
def appui_fer(w, z0, z1, y=-.05, orne=1):   # l'appui de fer forgé : barreaux, volutes adossées
    [lz(-w-.02, w+.02, y-.014, y+.014, z, z+e, 'fonte', .004) for z, e in ((z0, .02), (z1-.12, .016), (z1-.03, .03))]; X = np.linspace(-w, w, F3(11, 9, 6))
    for x in X: lancette(x, y, z0, z1-.02, .0075 if not LOIN else .012)
    if orne and not LOIN: [tube([((X[i]+X[i+1])/2+.036*math.cos(t), y, z1-.072+.036*math.sin(t)) for t in np.linspace(0, 2*pi, F_(10, 6))], .005, 'fonte', 4, L=9) for i in range(len(X)-1)]
def balcon(l, z, s=.86, h=.94):   # le balcon de pierre blanche sur ses consoles, son garde-corps à volutes
    for x in (-l/2+.28, l/2-.28): console(x, z-.02, .52, s*.72, .15)
    lz(-l/2, l/2, -s, 0, z, z+.09, 'pb', .012, L=.7)
    for x0, x1, y0, y1 in ((-l/2-.03, l/2+.03, -s-.04, -s+.10),): bande_y(x0, x1, y0, z)
    [lz(*sorted((t*(l/2+.03), t*(l/2-.06))), -s, 0, z+.05, z+.15, 'pb', .014) for t in S2]
    y = -s+.05; z0 = z+.17; z1 = z0+h; X = np.linspace(-l/2+.05, l/2-.05, F3(19, 13, 7)); [lz(-l/2+.03, l/2-.03, y-.018, y+.018, q, q+e, 'fonte', .005) for q, e in ((z0+.05, .022), (z1-.17, .018), (z1-.03, .036))]
    for i, x in enumerate(X): lancette(x, y, z0-.02, z1-.02, .0085 if not LOIN else .015)
    for t in S2:
        x = t*(l/2-.05); lz(x-.02, x+.02, y-.02, y+.02, z0-.03, z1+.03, 'fonte', .004); LOIN or boule(x, y, z1+.06, .032, 'fonte', nu=8, nv=6); [lz(x-.012, x+.012, y, 0, q, q+.03, 'fonte', .004) for q in (z0+.05, z1-.03)]; [lancette(x, yy, z0-.02, z1-.02, .0085 if not LOIN else .015) for yy in np.linspace(y+.12, -.08, F3(6, 4, 3))]
    if not LOIN:
        for i in range(len(X)-1): c = (X[i]+X[i+1])/2; tube([(c+.043*math.cos(t), y, z1-.095+.043*math.sin(t)) for t in np.linspace(0, 2*pi, F_(11, 6))], .006, 'fonte', 4, L=9)
        for c in (-l*.25, l*.25): [volute(c+t*.12, y-.012, z0+.40, .11, t, 'fonte', .016, 'xz') for t in S2]; [volute(c+t*.10, y-.012, z0+.22, .07, -t, 'fonte', .014, 'xz') for t in S2]; boule(c, y-.012, z0+.31, .035, 'fonte', (1, .6, 1.6), 8, 6)
def bande_y(x0, x1, y, z):   # la moulure du bord de la dalle
    with G.at(0, y+.08, 0): bande(x0, x1, [(0, z+.02), (.05, z+.04), (.05, z+.07), (.09, z+.10), (.09, z+.15), (0, z+.16)], 'pb')
def rideaux(nm, w, a, b, k):
    G.objet(N(nm)); y = .22; nappe([[(x, D-.01, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); U = np.linspace(0, 1, F3(15, 9, 3))
    if k == 0: [nappe([[(s*(w-(w-.03)*u*np.interp(t, [0, .28, .40, 1], [.60, .34, .46, 1.])), y+.018*math.sin(u*19), a+(b-a)*t) for u in U][::-s] for t in (0, .14, .28, .40, .7, 1)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
    if k == 1: nappe([[(-w+2*w*u, y+.018*math.sin(u*40), z) for u in np.linspace(0, 1, F3(27, 14, 3))] for z in (a, a+(b-a)*.55)], 'voile', vers=(0, -1, 0), L=9); tube([(-w, y-.02, a+(b-a)*.55), (w, y-.02, a+(b-a)*.55)], .008, 'laiton', 5, L=9)
    if k == 2: nappe([[(x, y, z) for x in (-w, w)] for z in (a+(b-a)*.6, b)], 'creme', vers=(0, -1, 0), L=9); lz(-w+.02, w-.02, y-.01, y+.01, a+(b-a)*.59, a+(b-a)*.605, 'chene', .003)
def vitre(nm, w, a, b, y=.15): G.objet(N(nm)); nappe([[(x, y, z) for x in (-w+.05, w-.05)] for z in (a+.08, b-.05)], 'miroir', vers=(0, -1, 0), L=9)
# ------------------------------------------------------------------ le bâtiment à l'horloge
PF = 44/14; HF_ = 2.8
def horloge():
    w, a, b = .74, .80, 2.60; G.objet(N('co_a')); mur_b(PF, HF_, w, a, b); encadre(w, a, b); croisee(w, a, b); appui_fer(w, a+.06, a+.52)
    G.objet(N('co_b')); mur_b(PF, HF_, w, a, b); encadre(w, a, b, appui=False); croisee(w, a, b, (.30, .54, .78)); balcon(2.3, .56)
    [rideaux(f'co_ri{k}', w, a, b, k) for k in range(3)]; vitre('verre_c', w, a, b)
    G.objet(N('co_cord')); bande(-PF/2, PF/2, [(.02, -.32), (.06, -.28), (.06, -.10), (.12, -.05), (.20, .0), (.22, .08), (.22, .14), (.05, .20), (0, .21)], 'pb', False); LOIN or [lz(-PF/2+PF*(i+.5)/14-.045, -PF/2+PF*(i+.5)/14+.045, -.15, -.05, -.10, .0, 'pb', .006) for i in range(14)]
    G.objet(N('co_corn')); corn_(PF); G.objet(N('co_toit')); mansarde(PF, 3.2, 1.6, 1)
    # le rez-de-chaussée : la grande baie à trois vantaux
    L_ = 4.775; w, a, b = 1.45, .78, 4.40; H = 6.42; G.objet(N('co_rdc')); trouer(-L_/2, L_/2, 0, H, w, a, b, 'joint', D); socle_(-L_/2, L_/2); pierres(-L_/2, L_/2, .60, 5.20, .46, [(-w, w, a, b+.48)]); platebande(w, b, 9, .48); encadre(w, a, b, .16, .10, cle=False, cons=False); [lz(-L_/2, L_/2, -.03, 0, 5.2, 6.42, 'pb', .004, L=.6)]
    if not LOIN: [cadre_(c-.82, c+.82, 5.36, 5.98) for c in (-1.15, 1.15)]
    grande_baie(w, a, b, 3); G.objet(N('co_rdr')); fond_baie(w, a, b); vitre('verre_g', w, a, b)
    # le passage : les chaînes, la plate-bande, le cartouche à la grenade
    G.objet(N('co_pas')); w, b = 2.4, 4.4; H = 6.42; q = lambda p, r, c, d: nappe([[(x, 0, z) for x in (p, r)] for z in (c, d)], 'joint', vers=(0, -1, 0), L=1.2); q(-2.95, -w, 0, H); q(w, 2.95, 0, H); q(-w, w, b, H)
    [nappe([[(s*w, y, z) for y in (-.09, D+.02)] for z in np.linspace(0, b, 9)], 'pb', vers=(-s, 0, 0), L=.7) for s in S2]; nappe([[(x, y, b) for y in (-.09, D+.02)] for x in np.linspace(-w, w, 9)], 'pb', vers=(0, 0, -1), L=.7)
    for s in S2: [lz(*sorted((s*w, s*(2.95 if i % 2 else 2.82))), -.12, 0, i*.44+.006, (i+1)*.44-.006, PB(), .025, L=.6) for i in range(10)]
    platebande(w, b, 13, .55, -.12, .10); lz(-2.95, 2.95, -.05, 0, 4.95, H, 'pb', .004, L=.6)
    with G.at(0, 0, 0): bande(-1.35, 1.35, [(.05, 4.90), (.12, 4.95), (.16, 5.0), (.05, 5.06)], 'pb'); [volute(s*1.12, -.10, 5.22, .17, s, 'pb', .09, 'xz') for s in S2]; LOIN or [lisr([(s*1.1, -.09, 5.08), (s*1.0, -.12, 5.5), (s*.92, -.11, 6.0), (s*.6, -.09, 6.32)], [.05, .07, .05, .03], 'pb', 7, 6) for s in S2]
    G.objet(N('m_horl')); cadran()
def corn_(P, n=14):   # la grande corniche à modillons
    bande(-P/2, P/2, [(0, -.10), (.05, -.07), (.05, .10), (.10, .14), (.10, .24)], 'pb', False); bande(-P/2, P/2, [(.10, .24), (.46, .28), (.46, .38), (.50, .42), (.57, .50), (.60, .58), (.60, .63), (.05, .68)], 'pb', False)
    for i in range(F3(n, n, n//2)): x = -P/2+P*(i+.5)/F3(n, n, n//2); lz(x-.055, x+.055, -.40, -.08, .12, .25, 'pb', .010 if not LOIN else 0)
def mansarde(P, H, R, luc=1, m=('ardo', 'ardo', 'ardo2', 'ardo3')):   # le brisis d'ardoises, posées une à une ; la lucarne de pierre à fronton
    y = lambda z: R*z/H; nappe([[(x, y(z)+.03, z) for x in (-P/2, P/2)] for z in (0, H)], 'ardo3', vers=(0, -1, .4), L=9); w = .46; n, hh = (F_(26, 14), H/F_(26, 14)); e = F_(.20, .36)
    if not LOIN:
        for i in range(n):
            z = i*hh; k = int(P/e); 
            for j in range(k+(i % 2)):
                x0 = max(-P/2, -P/2+(j-.5*(i % 2))*P/k); x1 = min(P/2, -P/2+(j+1-.5*(i % 2))*P/k)
                if luc and max(abs(x0), abs(x1)) < w+.16 and z < 2.1: continue
                z1 = min(H, z+hh*1.25); G.add([(x0+.004, y(z)-.022, z), (x1-.004, y(z)-.022, z), (x1-.004, y(z1), z1), (x0+.004, y(z1), z1)], [np.array([[0, 1, 2, 3]])], m[int(R_.integers(len(m)))], L=9)
    bande(-P/2, P/2, [(.10, .0), (.13, .08), (.06, .13), (0, .13)], 'zinc2', False)
    with G.at(0, R, H): tube([(-P/2, 0, 0), (P/2, 0, 0)], .07, 'zinc2', F3(8, 5, 4), L=9); nappe([[(x, yy, zz) for x in (-P/2, P/2)] for yy, zz in ((0, .02), (4.4, .34))], 'zinc', vers=(0, 0, 1), L=9); LOIN or [tube([(x, 0, .05), (x, 4.4, .37)], .025, 'zinc2', 4, L=9) for x in np.arange(-P/2, P/2, .6)]
    if not luc: return
    a, b = .42, 1.75; f = -.04; [lz(*sorted((s*w, s*(w+.17))), f, 1.2, .10, 1.95, 'pb', .015) for s in S2]; lz(-w-.17, w+.17, f, 1.2, 1.95, 2.10, 'pb'); lz(-w, w, f, .5, .10, a, 'pb')
    with G.at(0, f, 0): bande(-w-.24, w+.24, [(0, a-.10), (.08, a-.06), (.08, a), (0, a+.01)], 'pb'); bande(-w-.30, w+.30, [(.03, 2.08), (.10, 2.13), (.13, 2.20), (0, 2.22)], 'pb')
    V = [(-w-.30, f-.10, 2.21), (w+.30, f-.10, 2.21), (0, f-.10, 2.70)]; G.add(V+[(x, 1.5, z) for x, _, z in V], [np.array([[0, 1, 2]]), np.array([[0, 2, 5, 3], [2, 1, 4, 5]])], 'pb', L=9, ang=10); LOIN or tube([(-w-.31, f-.11, 2.22), (0, f-.11, 2.72), (w+.31, f-.11, 2.22)], .028, 'pb', 5, L=9); LOIN or boule(0, f-.11, 2.42, .09, 'pb', (1, .5, 1), 10, 7)
    with G.at(0, f, 0): croisee(w, a, 1.95, (.36, .68), .06); nappe([[(x, .2, z) for x in (-w, w)] for z in (a, 1.95)], 'noir', vers=(0, -1, 0), L=9)
def platebande(w, b, n, h, y=-.07, ev=.16):   # les claveaux rayonnants, la clé
    for i in range(n):
        u = lambda t, z: (-w+2*w*t)*(1+ev*(z-b)/h*.55); t0, t1 = i/n+.003, (i+1)/n-.003; c = i == n//2; yy = y-(.07 if c else 0); hh = h+(.09 if c else 0); z_ = b-(.07 if c else 0); V = [(u(t0, z_), yy, z_), (u(t1, z_), yy, z_), (u(t1, b+hh), yy, b+hh), (u(t0, b+hh), yy, b+hh)]
        G.add(V+[(p, 0, r) for p, _, r in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], PB(), L=1, ang=20)
def cadre_(x0, x1, z0, z1, y=-.03, e=.04):
    with G.at(0, y, 0): profil([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(0, 0), (0, e*.5), (.03, e), (.055, e*.8), (.075, e*.25), (.09, 0)], 'pb', L=9)
def grande_baie(w, a, b, n, y=.12, m='blanc'):   # la baie vitrée : les vantaux à grands carreaux, l'imposte, l'allège à tables
    [lz(-w, w, y-.01, y+.06, z, z+h, m) for z, h in ((a, .12), (b-.07, .07), (b-1.0, .09))]; X = np.linspace(-w, w, n+1); [lz(max(-w, x-.05), min(w, x+.05), y-.02, y+.06, a, b, m, .010) for x in X]
    if LOIN: return
    for u, v in zip(X, X[1:]): c = (u+v)/2; lz(c-.012, c+.012, y+.005, y+.035, a+.75, b, m, .004); lz(u, v, y, y+.05, a+.12, a+.72, m, .006); profil([(u+.10, a+.20), (v-.10, a+.20), (v-.10, a+.64), (u+.10, a+.64)], [(0, -y+.0), (.02, -y+.03), (.05, -y+.005)], m, L=9)
    [lz(-w, w, y+.005, y+.035, z-.012, z+.012, m, .004) for z in np.linspace(a+.72, b-1.0, 4)[1:-1]]; lz(-w, w, y-.005, y+.05, a+.70, a+.76, m, .005)
def fond_baie(w, a, b): nappe([[(x, D-.01, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); [nappe([[(s*(w-w*.42*u), .215+.02*math.sin(u*34), z) for u in np.linspace(0, 1, F3(19, 11, 4))][::-s] for z in (a, b)], 'toile_', vers=(0, -1, 0), L=9) for s in S2]
def cadran():   # l'horloge : le cadran d'émail, la lunette de bronze, les chiffres romains, la couronne de laurier et de chêne ; les aiguilles sont à part
    with G.at(0, 0, 0, rx=pi/2): lathe(0, 0, 0, [(.74, 0), (.74, .06), (.70, .11), (.655, .10), (.63, .06), (.61, .055), (0, .055)], 'bronze', F3(48, 28, 14), L=9); lathe(0, 0, .002, [(.605, .055), (.60, .06), (0, .062)], 'blanc', F3(48, 28, 14), L=9)
    for i in range(12):
        a = pi/2-i*pi/6; r = .48; d = ('XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')[i]
        if LOIN: p = lambda e, f: ((r+e)*math.cos(a)-f*math.sin(a), -.068, (r+e)*math.sin(a)+f*math.cos(a)); G.add([p(-.07, -.03), p(-.07, .03), p(.07, .03), p(.07, -.03)], [np.array([[0, 3, 2, 1]])], 'noir', L=9); continue
        W_ = dict(I=.026, V=.062, X=.062); L_ = sum(W_[c] for c in d); u = -L_/2
        for c in d:
            for x0, x1 in dict(I=((.013, .013),), V=((.008, .031), (.054, .031)), X=((.008, .054), (.054, .008)))[c]:
                P_ = [(u+x0, .06), (u+x1, -.06)]; q = [((r+z)*math.cos(a)+x*math.sin(a), -.068, (r+z)*math.sin(a)-x*math.cos(a)) for x, z in P_]; tube(q, .0085, 'noir', 4, L=9)
            u += W_[c]
    LOIN or [tube([(.572*math.cos(t), -.066, .572*math.sin(t)), (.594*math.cos(t), -.066, .594*math.sin(t))], .005 if k % 5 else .010, 'noir', 4, L=9) for k in range(60) for t in (k*pi/30,)]
    if not LOIN:
        for s in S2:
            for i in range(17): t = -pi/2+s*(.12+i*.155); p = (.80*math.cos(t), -.06, .80*math.sin(t)); [sculpt.feuille(np.array(p), np.array((-s*math.sin(t)*1.0+math.cos(t)*e, -.5, s*math.cos(t)*1.0+math.sin(t)*e)), .15, .06, 'pb') for e in (.6, -.5)]
        [volute(s*.09, -.09, -.84, .07, s, 'pb', .04, 'xz') for s in S2]
    G.objet(N('m_aigh')); aig(.32, .022); G.objet(N('m_aigm')); aig(.50, .016)
def aig(l, e): G.add([(-e, -.078, -.10), (e, -.078, -.10), (e*1.3, -.080, l*.62), (0, -.082, l), (-e*1.3, -.080, l*.62)], [np.arange(5)[None]], 'noir', L=9); boule(0, -.08, 0, .035, 'bronze', (1, .4, 1), 10, 6)
# ------------------------------------------------------------------ les pavillons
def pavillons():
    H = 6.05; G.objet(N('pa_arc')); L_, r, hs = 4.6, 1.9, 2.9; mur_arc(-L_/2, L_/2, 0, H, 0, r, hs, 'joint', D+.02, 0); [socle_(*q) for q in ((-L_/2, -r), (r, L_/2))]; pierres(-L_/2, L_/2, .60, H, .454, [(-r-.40, r+.40, 0, hs+r+.40, hs)] if False else [(-r-.0, r+.0, 0, hs+r, hs)], .9); n = 15   # les claveaux de l'arc
    for i in range(n):
        t0, t1 = pi*i/n+.004, pi*(i+1)/n-.004; c = i == n//2; r1 = r+(.62 if c else .46 if i % 2 == 0 else .40); y = -.16 if c else -.075; K_ = F3(3, 2, 2); T_ = np.linspace(t0, t1, K_); A_i = [(r*math.cos(t), hs+r*math.sin(t)) for t in T_]; A_o = [(r1*math.cos(t), hs+r1*math.sin(t)) for t in T_][::-1]; V = A_i+A_o; m = len(V); G.add([(x, y, z) for x, z in V]+[(x, 0, z) for x, z in V], [np.arange(m)[None], np.array([[j, j+m, (j+1) % m+m, (j+1) % m] for j in range(m)])], PB(), L=1, ang=20)
    for s in S2: [lz(*sorted((s*(r-.0), s*(r+(.40 if i % 2 else .30)))), -.06, 0, .60+i*.46+.005, .60+(i+1)*.46-.005, PB(), .018, L=.7) for i in range(5)]; lz(*sorted((s*(r-.02), s*L_/2)), -.10, 0, hs-.06, hs+.06, 'pb', .02, L=.7)
    if not LOIN:   # sur la clé : la grenade enflammée de la gendarmerie
        boule(0, -.19, hs+r+.20, .10, 'pb3', (1, .6, 1), 12, 8); [lisr([(0, -.19, hs+r+.27), (x*.5, -.20, hs+r+.37), (x, -.19, hs+r+.40+.10*math.cos(x*9))], [.035, .03, .006], 'pb3', 5, 4) for x in (-.13, -.065, 0, .065, .13)]
    w, a, b = .95, .65, 5.45
    for nm, P0, P1, w0 in (('pa_b', -1.42, 1.42, -w), ('pa_b1', -.90, 1.42, -.86), ('pa_b2', -1.42, .90, -w)):   # la baie vitrée de 4,80 m entre deux pilastres
        w1 = .86 if nm == 'pa_b2' else w; G.objet(N(nm)); q = lambda u, v, c, d: v > u+.001 and nappe([[(x, 0, z) for x in (u, v)] for z in (c, d)], 'pb2', vers=(0, -1, 0), L=1); q(P0, w0, 0, H); q(w1, P1, 0, H); q(w0, w1, 0, a); q(w0, w1, b, H); [nappe([[(x, y, z) for y in (0, D)] for z in (a, b)], 'pb', vers=(-s, 0, 0), L=1) for x, s in ((w0, -1), (w1, 1))]; nappe([[(x, y, b) for y in (0, D)] for x in (w0, w1)], 'pb', vers=(0, 0, -1), L=1); nappe([[(x, y, a) for y in (0, D)] for x in (w0, w1)], 'pb', vers=(0, 0, 1), L=1)
        socle_(P0, P1); profil([(w1+.09, a), (w1+.09, b+.10), (w0-.09, b+.10), (w0-.09, a)] if nm == 'pa_b' else [(w1+(.09 if nm != 'pa_b2' else .03), a), (w1+(.09 if nm != 'pa_b2' else .03), b+.10), (w0-(.09 if nm != 'pa_b1' else .03), b+.10), (w0-(.09 if nm != 'pa_b1' else .03), a)], [(0, 0), (0, .05), (.03, .07), (.06, .05), (.09, .04), (.09, 0)], 'pb', ferme=False, L=.6); console(( w0+w1)/2, b+.40, .40, .16, .15)
        for u, v in ((P0, w0-.13), (w1+.13, P1)):   # le demi-pilastre cannelé, contre celui du voisin
            if v-u < .2: continue
            lz(u, v, -.09, 0, .60, 5.45, 'pb', .008, L=.7); bande(u-.0, v+.0, [(.13, .60), (.15, .66), (.12, .74), (.10, .80)], 'pb'); LOIN or [lz(x-.022, x+.022, -.105, -.09, .95, 5.25, 'pb3', .006) for x in np.linspace(u+.07, v-.07, 3)]; bande(u, v, [(.10, 5.42), (.13, 5.46), (.13, 5.52), (.17, 5.58), (.19, 5.66), (.19, 5.74), (0, 5.76)], 'pb')
        c, e = (w0+w1)/2, (w1-w0)/2
        with G.at(c, 0, 0): grande_baie(e, a, b, 2, .14)
    G.objet(N('pa_bf')); nappe([[(x, D-.01, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); [nappe([[(s*(w-w*.62*u*np.interp(t, [0, .3, .42, 1], [.62, .40, .52, 1.])), .205+.016*math.sin(u*30), a+(b-a)*t) for u in np.linspace(0, 1, F3(17, 10, 4))][::-s] for t in (0, .15, .3, .42, .7, 1)], 'toile_', vers=(0, -1, 0), L=9) for s in S2]; tube([(-w, .20, b-.12), (w, .20, b-.12)], .018, 'laiton', 6, L=9); vitre('verre_p', w, a, b, .17)
    G.objet(N('pa_p')); pierres(-.5, .5, .60, H, .454, l=.6); socle_(-.5, .5)
    G.objet(N('pa_cor')); P = 2.6; lz(-P/2, P/2, -.05, 0, 6.05, 6.36, 'pb', .004, L=.7); LOIN or [rosace(x, 6.205, .115, -.055, 'pb', 6) for x in (-.975, -.325, .325, .975)]
    with G.at(0, 0, 6.36): corn_(P, 12)
    zb = 7.04; [lz(-P/2, P/2, y0, y1, z0, z1, 'pb', .012, L=.7) for y0, y1, z0, z1 in ((-.16, .16, zb, zb+.13), (-.15, .15, zb+.72, zb+.86))]; lz(-P/2, -P/2+.34, -.19, .19, zb+.0, zb+.92, 'pb', .014, L=.7); LOIN or cadre_(-P/2+.05, -P/2+.29, zb+.20, zb+.66, -.19, .02)   # la balustrade du toit
    for x in np.linspace(-P/2+.50, P/2-.13, F3(9, 9, 7)): lathe(x, 0, zb+.13, [(.055, 0), (.055, .04), (.03, .07), (.062, .20), (.066, .27), (.034, .42), (.03, .48), (.05, .53), (.055, .59)] if not LOIN else [(.05, 0), (.06, .25), (.04, .59)], 'pb', F3(9, 6, 4), L=9)
    G.objet(N('pa_mar')); LM_ = 10.44   # les marches de pierre, leur nez arrondi
    for k in range(4): la = 2-k*.45+.012; z = k*.17; lz(-LM_/2, LM_/2, -la-.02, 0, z+.12, z+.176, 'pb', .02, L=.7); nappe([[(x, -la+.012, zz) for x in np.linspace(-LM_/2, LM_/2, 12)] for zz in (z, z+.125)], 'pb2', vers=(0, -1, 0), L=.7); [nappe([[(s*(LM_/2-.004), y, zz) for y in (-la+.012, 0)] for zz in (z, z+.125)], 'pb2', vers=(s, 0, 0), L=.7) for s in S2]
def ailes():
    # la façade du porche : cinq étages de brique, 3,20 × 3,00
    P, H = 3.2, 3.0; w, a, b = .72, .55, 2.30; G.objet(N('po_a')); mur_b(P, H, w, a, b); encadre(w, a, b, .20, .09); croisee(w, a, b); appui_fer(w, a+.06, a+.60); bande(-P/2, P/2, [(0, -.06), (.05, -.04), (.055, .04), (0, .06)], 'pb', False); [rideaux(f'po_ri{k}', w, a, b, k) for k in range(3)]; vitre('verre_q', w, a, b)
    G.objet(N('po_f')); nappe([[(x, 0, z) for x in (-.16, .16)] for z in (0, 1.5, H)], 'briq', vers=(0, -1, 0), L=1.2); bande(-.16, .16, [(0, -.06), (.05, -.04), (.055, .04), (0, .06)], 'pb', False); G.objet(N('po_cor')); corn_(P); G.objet(N('po_toit')); mansarde(P, 4.4, .9, 1)
    L_ = 5.4; c0 = 2.7+.25; w, a, b = .85, .90, 3.15; HS = 4.6
    for nm, cx in (('po_soc', -.9625), ('po_sod', .9625)):
        G.objet(N(nm))
        with G.at(cx, 0, 0): trouer(-L_/2-cx, L_/2-cx, 0, HS, w, a, b, 'joint', D); platebande(w, b, 7, .42); encadre(w, a, b, .15, .09, cle=False); croisee(w, a, b, (.33, .66)); LOIN or [lancette(x, -.04, a+.05, b-.03, .011) for x in np.linspace(-w+.08, w-.08, 9)]; LOIN or [lz(-w, w, -.055, -.025, z, z+.025, 'fonte', .003) for z in (a+.3, a+1.1, b-.3)]
        socle_(-L_/2, L_/2); pierres(-L_/2, L_/2, .60, HS-.12, .43, [(cx-w, cx+w, a, b+.42)]); bande(-L_/2, L_/2, [(.03, HS-.14), (.08, HS-.10), (.08, HS), (.14, HS+.04), (.17, HS+.12), (.04, HS+.18), (0, HS+.19)], 'pb', False)
    vitre('verre_s', w, a, b); rideaux('po_ris', w, a, b, 1)
    G.objet(N('po_pas')); w, b = 2.4, 4.4; q = lambda p, r, c, d: nappe([[(x, 0, z) for x in (p, r)] for z in (c, d)], 'joint', vers=(0, -1, 0), L=1.2); q(-2.95, -w, 0, 5.2); q(w, 2.95, 0, 5.2); q(-w, w, b, 5.2)
    [nappe([[(s*w, y, z) for y in (-.09, D+.02)] for z in np.linspace(0, b, 9)], 'pb', vers=(-s, 0, 0), L=.7) for s in S2]; nappe([[(x, y, b) for y in (-.09, D+.02)] for x in np.linspace(-w, w, 9)], 'pb', vers=(0, 0, -1), L=.7)
    for s in S2: [lz(*sorted((s*w, s*(2.95 if i % 2 else 2.82))), -.12, 0, i*.44+.006, (i+1)*.44-.006, PB(), .025, L=.6) for i in range(10)]
    platebande(w, b, 13, .40, -.12, .10); bande(-2.95, 2.95, [(.05, 4.80), (.14, 4.86), (.20, 4.92), (.20, 4.99), (.03, 5.05)], 'pb')
    if not LOIN: boule(0, -.17, 4.60, .15, 'pb3', (1, .6, 1), 14, 9); [lisr([(0, -.17, 4.72), (x*.5, -.19, 4.88), (x, -.17, 4.95+.12*math.cos(x*8))], [.05, .045, .008], 'pb3', 6, 5) for x in (-.18, -.09, 0, .09, .18)]
    # les ailes : la face vers la cour (8,2 m), ses losanges de briques en relief ; la joue (3,5 m), la verrière de l'escalier
    G.objet(N('ai_f')); P = 8.2; nappe([[(x, 0, z) for x in np.linspace(-P/2, P/2, 5)] for z in (0, 1.5, H)], 'briq', vers=(0, -1, 0), L=1.2); chaines(P, H); bande(-P/2, P/2, [(0, -.06), (.05, -.04), (.055, .04), (0, .06)], 'pb', False)
    if not LOIN: [lz(-1.95*0+c+u*.147-.055, c+u*.147+.055, -.028, 0, 1.5+v*.07*2-.03, 1.5+v*.07*2+.03, 'briqc', .004, L=1) for c in (-2.05, 0, 2.05) for u in range(-6, 7) for v in {8-abs(u), -(8-abs(u))}]
    G.objet(N('ai_s')); P = 3.5; w, a, b = .48, .0, 3.0; trouer(-P/2, P/2, 0, H, w, a, b, 'briq', D) if False else None; q = lambda p, r: nappe([[(x, 0, z) for x in (p, r)] for z in (0, H)], 'briq', vers=(0, -1, 0), L=1.2)
    cs = .30
    for sg, nm in ((1, 'ai_s'), (-1, 'ai_t')):
        G.objet(N(nm)); c = cs*sg; q(-P/2, c-w); q(c+w, P/2); [nappe([[(c+s*w, y, z) for y in (0, .12)] for z in (0, H)], 'pb', vers=(-s, 0, 0), L=9) for s in S2]; [lz(*sorted((c+s*w, c+s*(w+.16))), -.06, 0, 0, H, 'pb', .01, L=.7) for s in S2]; [lz(c-w, c+w, .03, .10, z-.05, z+.05, 'pb', .01) for z in (.05, 1.5, 2.95)]
        for i in range(F_(4, 2)): LOIN or [lz(c-w+.03+i*(2*w-.06)/F_(4, 2)+.012, c-w+.03+(i+1)*(2*w-.06)/F_(4, 2)-.012, .06, .10, z0+j*F_(.23, .345)+.012, z0+(j+1)*F_(.23, .345)-.012, 'miroir', .012) for z0 in (.10, 1.55) for j in range(F_(6, 4))]
        LOIN and nappe([[(c+x, .10, z) for x in (-w, w)] for z in (0, H)], 'miroir', vers=(0, -1, 0), L=9); nappe([[(c+x, .11, z) for x in (-w, w)] for z in (0, H)], 'pb2', vers=(0, -1, 0), L=9); bande(-P/2, P/2, [(0, -.06), (.05, -.04), (.055, .04), (0, .06)], 'pb', False); lz(-P/2 if sg > 0 else P/2-.5, -P/2+.5 if sg > 0 else P/2, -.05, 0, .06, H-.06, 'pb', .01, L=.7) if False else None
        # le pied de la joue : la porte ouverte de l'escalier
        G.objet(N(nm+'r')); wp, hp = .72, 2.88; HS = 4.6; qq = lambda p, r, d, e: nappe([[(x, 0, z) for x in (p, r)] for z in (d, e)], 'joint', vers=(0, -1, 0), L=1.2); qq(-P/2, c-wp, 0, HS); qq(c+wp, P/2, 0, HS); qq(c-wp, c+wp, hp, HS); socle_(-P/2, P/2, (c-wp-.18, c+wp+.18)); pierres(-P/2, P/2, .60, HS-.12, .43, [(c-wp, c+wp, 0, hp+.40)], .8)
        with G.at(c, 0, 0): platebande(wp, hp, 5, .40); profil([(wp+.17, 0), (wp+.17, hp+.17), (-wp-.17, hp+.17), (-wp-.17, 0)], [(0, 0), (0, .09), (.03, .11), (.06, .085), (.12, .08), (.14, .11), (.17, .11), (.17, 0)], 'pb', ferme=False, L=.6); [nappe([[(s*wp, y, z) for y in (-.09, D)] for z in (0, hp)], 'pb2', vers=(-s, 0, 0), L=9) for s in S2]; nappe([[(x, y, hp) for y in (-.09, D)] for x in (-wp, wp)], 'pb2', vers=(0, 0, -1), L=9); nappe([[(x, D-.004, z) for x in (-wp, wp)] for z in (0, hp)], 'beige', vers=(0, -1, 0), L=9); [lz(-wp, wp, .02+i*.055, D, i*.16, (i+1)*.16, ('carrel', 'pb2')[i % 2], .01) for i in range(5)]; [lancette(x, .10, .8, 1.75, .012) for x in np.linspace(-wp+.1, wp-.1, 5)]; lisr([(-wp, .09, 1.75), (wp, .09, 1.75)], .025, 'chene', 6, 1)
        bande(-P/2, P/2, [(.03, HS-.14), (.08, HS-.10), (.08, HS), (.14, HS+.04), (.17, HS+.12), (.04, HS+.18), (0, HS+.19)], 'pb', False)
    P = 8.2
    for nm, fen in (('ai_fr', 0), ('ai_fw', 1)):
        G.objet(N(nm)); c = 0
        if fen:
            c = -2.05; w, a, b = .85, .95, 3.15
            with G.at(c, 0, 0): trouer(-P/2-c, P/2-c, 0, HS, w, a, b, 'joint', D); platebande(w, b, 7, .42); encadre(w, a, b, .15, .09, cle=False); croisee(w, a, b, (.33, .66)); nappe([[(x, D-.01, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); [nappe([[(s*(w-w*.8*u*np.interp(t, [0, .28, .40, 1], [.60, .34, .46, 1.])), .22+.018*math.sin(u*19), a+(b-a)*t) for u in np.linspace(0, 1, F3(15, 9, 3))][::-s] for t in (0, .14, .28, .40, .7, 1)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
        socle_(-P/2, P/2); pierres(-P/2, P/2, .60, HS-.12, .43, [(c-w, c+w, a, b+.42)] if fen else ()); bande(-P/2, P/2, [(.03, HS-.14), (.08, HS-.10), (.08, HS), (.14, HS+.04), (.17, HS+.12), (.04, HS+.18), (0, HS+.19)], 'pb', False)
        if not fen: cadre_(.4, 3.4, 1.2, 3.7)
    G.objet(N('ai_cf')); corn_(8.2, 34); G.objet(N('ai_cs')); corn_(3.5, 14)
def chaines(P, H):   # les chaînes d'angle : pierres longues et courtes
    for s in S2: [lz(*sorted((s*P/2, s*(P/2-(.80 if i % 2 else .50)))), -.055, 0, i*.5+.008, (i+1)*.5-.008, PB(), .016, L=.7) for i in range(6)]
def recoins():
    # au bout des pavillons : le mur en retour (3,8 m), avec ou sans la porte du mess ; le mur du fond du renfoncement, avec le bar ou ses deux fenêtres
    HS = 6.05; P = 3.8
    for nm, por in (('re_m', 1), ('re_p', 0)):
        G.objet(N(nm)); w, hp = .95, 3.38
        if por: qq = lambda p, r, d, e: nappe([[(x, 0, z) for x in (p, r)] for z in (d, e)], 'joint', vers=(0, -1, 0), L=1.2); qq(-P/2, -w, 0, HS); qq(w, P/2, 0, HS); qq(-w, w, hp, HS); [nappe([[(s*w, y, z) for y in (-.09, D)] for z in (0, hp)], 'pb2', vers=(-s, 0, 0), L=9) for s in S2]; nappe([[(x, y, hp) for y in (-.09, D)] for x in (-w, w)], 'pb2', vers=(0, 0, -1), L=9); platebande(w, hp, 7, .42); profil([(w+.19, 0), (w+.19, hp+.19), (-w-.19, hp+.19), (-w-.19, 0)], [(0, 0), (0, .10), (.03, .13), (.06, .095), (.13, .09), (.16, .12), (.19, .12), (.19, 0)], 'pb', ferme=False, L=.6); bande(-w-.30, w+.30, [(.06, hp+.48), (.16, hp+.55), (.22, hp+.60), (.22, hp+.66), (0, hp+.70)], 'pb'); [console(s*(w+.12), hp+.52, .34, .15, .13) for s in S2]
        pierres(-P/2, P/2, .60, HS, .454, [(-w, w, 0, hp+.42)] if por else ()); socle_(-P/2, P/2, (-w-.19, w+.19) if por else None)
        G.objet(N(nm+'c')); lz(-P/2, P/2, -.05, 0, 6.05, 6.36, 'pb', .004, L=.7)
        with G.at(0, 0, 6.36): corn_(P, 16)
    P = 4.0; HS = 6.2
    for nm, bar in (('re_b', 1), ('re_f', 0)):
        G.objet(N(nm)); F_n = (.56, 1.52) if bar else (-1.52, -.56); T = [(x-.40, x+.40, 2.36, 4.20) for x in F_n]; d0, d1, hd = -1.68, -.08, 2.30; Xs = sorted({-P/2, P/2, *[v for t in T for v in t[:2]], *((d0, d1) if bar else ())})
        for u, v in zip(Xs, Xs[1:]):
            c = (u+v)/2; z0 = hd if bar and d0 < c < d1 else 0; t = [t for t in T if t[0] < c < t[1]]
            for p, r in ([(z0, HS)] if not t else [(z0, t[0][2]), (t[0][3], HS)]): nappe([[(x, .0, z) for x in (u, v)] for z in (p, r)], 'joint', vers=(0, -1, 0), L=1.2)
        pierres(-P/2, P/2, .60, HS-.35, .454, T+([(d0-.12, d1+.12, 0, hd+.12)] if bar else []), .8); socle_(-P/2, P/2, (d0-.12, d1+.12) if bar else None)
        for x in F_n:
            with G.at(x, 0, 0): encadre(.40, 2.36, 4.20, .11, .08, cons=False); croisee(.40, 2.36, 4.20, (.33, .66), .03); nappe([[(q, .09, z) for q in (-.40, .40)] for z in (2.36, 4.20)], 'noir', vers=(0, -1, 0), L=9); nappe([[(-.36+.72*u, .08+.006*math.sin(u*40), z) for u in np.linspace(0, 1, F3(21, 12, 3))] for z in (2.4, 3.42)], 'voile', vers=(0, -1, 0), L=9); tube([(-.38, .07, 3.43), (.38, .07, 3.43)], .008, 'laiton', 5, L=9)
        if bar:
            c, w = (d0+d1)/2, (d1-d0)/2
            with G.at(c, 0, 0): profil([(w+.12, 0), (w+.12, hd+.12), (-w-.12, hd+.12), (-w-.12, 0)], [(0, 0), (0, .09), (.03, .12), (.06, .08), (.12, .08), (.12, 0)], 'pb', ferme=False, L=.6); bande(-w-.24, w+.24, [(.05, hd+.14), (.12, hd+.20), (.20, hd+.25), (.20, hd+.31), (0, hd+.35)], 'pb')
        bande(-P/2, P/2, [(.0, HS-.40), (.05, HS-.36), (.05, HS-.18), (.14, HS-.10), (.24, HS-.04), (.26, HS+.04), (.26, HS+.10), (0, HS+.16)], 'pb', False)
    G.objet(N('verre_re')); [nappe([[(x, .055, z) for x in (c-.36, c+.36)] for z in (2.42, 4.16)], 'miroir', vers=(0, -1, 0), L=9) for c in (.56, 1.52)]; G.objet(N('m_vant')); w, h = .475, 2.70   # un vantail de la porte du mess (gond en x = 0, il s'étend vers la gauche)
    with G.at(-w, 0, 0): lz(-w, w, -.03, .03, 0, h, 'chene', .008); [[profil([(-w+.10, z0), (w-.10, z0), (w-.10, z1), (-w+.10, z1)], [(-.0, .03), (.0, .045), (.03, .055), (.06, .035)], 'chene', L=9)] for z0, z1 in ((.22, .95), (1.12, 2.50))]; nappe([[(x, -.032, z) for x in (-w+.16, w-.16)] for z in (1.18, 2.44)], 'miroir', vers=(0, -1, 0), L=9); lz(-w+.02, w-.02, -.036, -.03, .03, .18, 'laiton', .002); lisr([(-w+.07, -.03, 1.0), (-w+.07, -.09, 1.02), (-w+.07, -.09, 1.28), (-w+.07, -.03, 1.30)], .013, 'laiton', F3(8, 5, 3), 4)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(82); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'horloge,pavillons,ailes,recoins').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'cour'), sols={n: None for n in [q for q in G.objs if q[:4] in ('co_a', 'co_b', 'co_c', 'co_t', 'co_r', 'po_a', 'po_c', 'po_t', 'po_r', 'ai_f', 'ai_s', 'ai_t', 'ai_c', 'm_ho', 'm_ai', 'pa_c', 're_m', 're_p')]}, vu=('verre_c', 'verre_g', 'verre_p', 'verre_q', 'verre_s', 'verre_re', 'm_aigh', 'm_aigm'), r_l=.05, clair=.18)

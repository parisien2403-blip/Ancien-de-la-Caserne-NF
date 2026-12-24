# La salle des fêtes : le grès à frise, les lames vernies, les portes vitrées, le plafond à poutres, le bar d'acajou, la scène et son rideau, le coin du DJ, le flipper, la cible, l'escalier et son couloir
#   python fetes.py <dossier> [échantillons] [leger|compte]     Repère : x du jeu, y = -z du jeu, le sol de la salle à 0
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/mess.py').read().split("\ndef lambris(")[0])
for d in ('encadr(', 'ebras(', 'corniche_p(', 'cadre_b(', 'bouteille(', 'verre_s(', 'soucoupe(', 'caisse(', 'tabouret(', 'horloge_k(', 'pile_t('): _lire('mess.py', d, '\ndef ')
_lire('mess.py', 'BT = ', '\ndef ') if 0 else exec([l for l in open(ICI+'/mess.py').read().split('\n') if l.startswith('BT = ')][0])
_lire('soussol.py', 'extincteur(', '\ndef ')
for n, c, k in (('cre', '#ece0bf', dict(tex='platre', ech=2)), ('cr2', '#dfcfa6', dict(tex='platre', ech=2)), ('grr', '#a2564a', dict(tex='gres', ech=1.6)), ('grb', '#4d6fa3', dict(tex='gres', ech=1.6)), ('la1', '#8d4f26', {}), ('la2', '#7b421f', {}), ('la3', '#9c5b2e', {}), ('laf', '#4e2814', {}), ('orn', '#c99a3c', {}), ('orf', '#e2b95a', {}), ('vel', '#7c1420', {}), ('ve2', '#92202c', {}), ('ve3', '#5c0d18', {}), ('ns1', '#1c1b1d', {}), ('ns2', '#222123', {}), ('ns3', '#171618', {}), ('drp', '#141416', {}), ('tol', '#1d1d20', {}), ('gri', '#3a3a40', {}), ('chr', '#b4babf', dict(tex='inox', ech=1.4)), ('in3', '#bcc2c7', dict(tex='inox', ech=1.4)), ('alu', '#aeb3b8', dict(tex='inox', ech=1.4)), ('cog', '#8e1420', {}), ('co2', '#a81d2a', {}), ('pea', '#f1ece0', {}), ('cym', '#d2a944', dict(tex='inox', ech=1.4)), ('vdo', '#dfe9ea', {}), ('fa1', '#e9eef2', {}), ('fa2', '#cdd6de', {}), ('fa3', '#a9b5c0', {}), ('fa4', '#8794a1', {}), ('nab', '#f3efe4', {}), ('na2', '#e4decf', {}), ('vin', '#141416', {}), ('vi2', '#26262a', {}), ('etq', '#c0392b', {}), ('vro', '#a91d1d', {}), ('vr2', '#7d1414', {}), ('jau', '#eec32f', {}), ('vio', '#6a3a86', {}), ('bva', '#f6f0dd', {}), ('ble', '#24469a', {}), ('rou', '#c5202b', {}), ('blc', '#f4f2ea', {}), ('vrd', '#1f7a44', {}), ('nr', '#161412', {}), ('ivo', '#efe6cd', {}), ('aff', '#f2e6c4', {}), ('fer', '#191a1c', {}), ('cui2', '#c98a3a', {}), ('car1', '#a9834f', {}), ('car2', '#8d6a3c', {}), ('sig', '#1f8a4c', {}), ('lvl', '#d8432f', {}), ('lj', '#f3c64a', {})): mat(n, c, **k)
H = 5.4; X0, X1, YA, YB = -5.8, 5.8, -15., 3.; PORTES = [1.2, -2.4, -6., -9.6, -13.2]; PIL = [3-3.6*i for i in range(6)]; EL, EZ, NM, HM, PM = 1., -12.6, 5, .17, .3; LA = 1.15
SX0, SX1, SY0, SY1, SH = -4.5, 3.7, -1.25, 2.8, .78; SX = (SX0+SX1)/2; BOU = (0, -6., H-1.45)
def lames(d, c, s, a, b, h=LA, z=0):   # le lambris de lames vernies à joints creux, sa plinthe, sa cimaise
    n = max(1, round((b-a)/.095)); w = (b-a)/n; P = lambda u, e, zz: (u, c+s*e, zz) if d == 'x' else (c+s*e, u, zz); v = (0, s, 0) if d == 'x' else (s, 0, 0)
    if LOIN: face_m(d, c, s, a, b, z, z+h, 'la1', .016)
    else: [nappe([[P(a+(k+q)*w, e, zz) for q, e in ((0, .004), (.09, .017), (.91, .017), (1, .004))] for zz in (z, z+h*.45, z+h)], ('la1', 'la2', 'la1', 'la3', 'la2')[int(R_.integers(5))], vers=v, L=9) for k in range(n)]
    boite_m(d, c, s, a, b, 0, .035, z, z+.13, 'laf', .008, 1.2); boite_m(d, c, s, a, b, 0, .046, z, z+.035, 'laf', .010, 1.2); boite_m(d, c, s, a, b, 0, .030, z+h-.07, z+h-.02, 'la2', .006, 1.2); boite_m(d, c, s, a, b, 0, .060, z+h-.02, z+h+.022, 'laf', .012, 1.2)
def panneaux(a, b, z0, z1, n):   # les cadres de staff du mur (repère du mur)
    w = (b-a)/n; [profil([(a+k*w+.12, z0), (a+(k+1)*w-.12, z0), (a+(k+1)*w-.12, z1), (a+k*w+.12, z1)], [(0, 0), (.006, .018), (.022, .026), (.040, .016), (.052, .016), (.060, 0)], 'plb', L=1.2) for k in range(n)]
def mur_v(d, c, s, a, b, trous=(), lam=True):
    cs = [a]+[q for t in sorted(trous) for q in t[:2]]+[b]
    for u0, u1 in zip(cs[::2], cs[1::2]): face_m(d, c, s, u0, u1, LA-.05 if lam else 0, H, 'cre'); lam and u1-u0 > .02 and lames(d, c, s, u0, u1)
    for u0, u1, z0, z1 in trous: face_m(d, c, s, u0, u1, z1, H, 'cre')
def pilier(s, y):
    c = s*5.8; a, b = max(y-.275, YA), min(y+.275, YB); i = PIL.index(y); xf = s*5.3; q = -s
    face_m('y', xf, q, a, b, 0, H, 'cre'); [face_m('x', yy, w, *sorted((c, xf)), 0, H, 'cre') for yy, w in ((a, -1), (b, 1)) if YA < yy < YB]
    [bx(*sorted((xf-q*.004, xf+q*.022)), *sorted((yy-w*.004, yy+w*.022)), 0, LA+.01, 'laf', .006, .6) for yy, w in ((a, -1), (b, 1)) if YA < yy < YB]
    lames('y', xf, q, a, b); [lames('x', yy, w, *sorted((c, xf))) for yy, w in ((a, -1), (b, 1)) if YA < yy < YB]
    for e, z0, z1 in ((.03, H-.62, H-.58), (.02, H-.50, H-.47), (.05, H-.47, H-.42), (.08, H-.42, H-.36)): bx(*sorted((c, xf-s*e)), a-e, b+e, z0, z1, 'plb', .010, 9)
    if 0 < i < 5:
        with G.at(xf, y, 0, rz=-s*PI2):   # l'applique de laiton : la platine, la coupe, la demi-boule d'opaline
            profil([(-.15, 1.45), (.15, 1.45), (.15, 3.05), (-.15, 3.05)], [(0, 0), (.006, .014), (.022, .018), (.034, 0)], 'plb', L=1.2)
            lathe_t((0, 0, 3.6), (0, -1, 0), [(.255, 0), (.262, .012), (.250, .026), (.235, .030)], 'lai'); A = np.linspace(0, PI2, F3(8, 6, 4)); T = np.linspace(0, 2*pi, F3(25, 16, 10)); nappe([[(.232*math.cos(q)*math.cos(t), -.03-.20*math.sin(q), 3.6+.232*math.cos(q)*math.sin(t)) for t in T] for q in A], 'lampe', vers=(0, -1, 0), L=9); boule(0, -.236, 3.6, .018, 'lai', nu=8, nv=5)
            [lisr([(w*.10, -.012, 3.36), (w*.19, -.05, 3.28), (w*.12, -.06, 3.22), (w*.05, -.03, 3.28)], .010, 'lai', 6, 5) for w in S2]; lathe_t((0, 0, 3.27), (0, -1, 0), [(.035, 0), (.035, .02), (.012, .05), (0, .055)], 'lai')
        LAMPES['b_inF'] += [(xf-s*.55, y, 3.6)]
def etoile():   # la rose des vents au milieu de la piste : carreau par carreau
    cx, cy, S = 0, -6.0, .1; R = 13
    for i in range(-R-2, R+3):
        for j in range(-R-2, R+3):
            x, y = abs(i), abs(j); r = math.hypot(i, j); a, b = max(x, y), min(x, y); m = None
            if 13.5 <= r < 14.6: m = 'grr'
            elif b <= (12.2-a)*.20 and a <= 12: m = 'grb' if (i*j >= 0 if x != y else 1) and not b == 0 or a == 0 else 'grb'
            elif abs(a-b) <= (17-(a+b))*.16 and a+b <= 16: m = 'grr'
            elif 8.6 <= r < 9.5: m = 'cr3'
            if m: X, Y = cx+i*S, cy+j*S; nappe([[(p, q, .003) for p in (X, X+S)] for q in (Y, Y+S)], m, vers=(0, 0, 1), L=9)
mat('cr3', '#c9b98c', tex='gres', ech=1.6)
def sol():
    def r(x0, x1, y0, y1, m='gre', z=0): nappe([[(x, y, z) for x in np.linspace(x0, x1, max(2, int((x1-x0)/.55)+1))] for y in np.linspace(y0, y1, max(2, int((y1-y0)/.55)+1))], m, vers=(0, 0, 1), L=9)
    r(X0-.32, X1, EZ, YB); r(X0, -EL, YA, EZ); r(EL, X1, YA, EZ)
    a, b, c, d = -4.6, 2.7, -11.2, -1.9
    for e, m in ((0, 'grr'), (.2, 'grb')): [r(*q, m, .0025) for q in ((a+e, b-e, c+e, c+e+.1), (a+e, b-e, d-e-.1, d-e), (a+e, a+e+.1, c+e+.1, d-e-.1), (b-e-.1, b-e, c+e+.1, d-e-.1))]
    etoile()
def plafond():
    nappe([[(x, y, H) for x in np.linspace(X0, X1, 20)] for y in np.linspace(YA, YB, 32)], 'plb', vers=(0, 0, -1), L=9); corniche_p(X0, X1, YA, YB, H, .8)
    for y in (0, -3, -6, -9, -12):
        nappe([[(x, y+e, z) for x in np.linspace(X0+.05, X1-.05, 16)] for e, z in ((-.21, H), (-.19, H-.05), (-.15, H-.07), (-.15, H-.30), (-.12, H-.34), (.12, H-.34), (.15, H-.30), (.15, H-.07), (.19, H-.05), (.21, H))], 'plb', vers=(0, 0, -1), L=9)
        for s in S2:   # la console sous la poutre
            x = s*5.8; P = [(0, 0), (.42, 0), (.40, -.06), (.28, -.10), (.20, -.20), (.10, -.28), (.09, -.36), (0, -.40)]; [G.add([(x-s*e, y+w*.10, H-.34+z) for e, z in P], [np.array([list(range(len(P)))][:1]) if (w*s < 0) else np.array([list(range(len(P)))[::-1]])], 'plb', L=9) for w in S2]; nappe([[(x-s*e, y+w, H-.34+z) for w in (-.10, .10)] for e, z in P[1:]], 'plb', vers=(-s, 0, -1), L=9)
    for y in (1.5, -1.5, -4.5, -7.5, -10.5, -13.5):   # chaque travée : son cadre de staff, sa rosace, le plafonnier d'opaline
        K = [(X0+.55, y-1.0), (X1-.55, y-1.0), (X1-.55, y+1.0), (X0+.55, y+1.0)]; nappe([[(px-np.sign(px)*e, py-np.sign(py-y)*e, H-z) for px, py in K+K[:1]] for e, z in ((0, 0), (.01, .02), (.04, .03), (.07, .012), (.09, .012), (.10, 0))], 'plb', vers=(0, 0, -1), L=1.2)
        lathe(0, y, H-.06, [(.20, .0), (.28, .004), (.31, .022), (.40, .018), (.46, .034), (.55, .036), (.58, .06)], 'plb', F3(36, 20, 12), L=9)
        if not LOIN: [boule(.355*math.cos(a), y+.355*math.sin(a), H-.044, .030, 'plb', (1, 1, .6), 6, 3) for a in np.arange(16)*pi/8]
        lathe(0, y, H-.115, [(.235, .0), (.255, .012), (.25, .045), (.21, .06)], 'lai', F3(30, 18, 10), L=9); lathe(0, y, H-.235, [(0, 0), (.07, .004), (.14, .025), (.20, .065), (.23, .12), (.228, .135)], 'lampe', F3(30, 18, 10), L=9); lathe(0, y, H-.255, [(0, 0), (.012, .006), (.018, .02), (0, .026)], 'lai', 10, L=9); LAMPES['b_inF'] += [(0, y, H-.62)]
W, HP, YH = 2.5, 2.9, 4.95
def vantail_v(s, w, verre=False):   # un battant : la gonde à l'origine, il s'étend vers s*w ; y : l'épaisseur
    q = lambda a, b, z0, z1, m='la1', e=.026, bz=.006: lz(*sorted((s*a, s*b)), -e, e, z0, z1, m, bz)
    q(0, .10, .02, HP); q(w-.10, w, .02, HP); q(.10, w-.10, .02, .20); q(.10, w-.10, .66, .80); q(.10, w-.10, HP-.12, HP); q(.10, w-.10, .20, .66, 'la2', .010, .002)
    for f in S2: a, b = sorted((s*.16, s*(w-.16))); lz(a, b, *sorted((f*.010, f*.022)), .26, .60, 'la3', .010); lz(a+.05, b-.05, *sorted((f*.018, f*.030)), .31, .55, 'la1', .010)
    q(w/2-.014, w/2+.014, .80, HP-.12, 'la2', .018, .004); [q(.10, w-.10, z-.014, z+.014, 'la2', .018, .004) for z in np.linspace(.80, HP-.12, 5)[1:-1]]
    if verre: nappe([[(s*x, 0, z) for x in (.10, w-.10)] for z in (.80, HP-.12)], 'vdo', double=True, L=9)
    [lathe_t((s*.008, -.030, z), (0, 0, 1), [(.011, 0), (.011, .11)], 'lai') for z in (.30, 1.45, 2.55)]
    lz(*sorted((s*(w-.075), s*(w-.030))), -.034, -.026, .92, 1.22, 'lai', .004); lisr([(s*(w-.052), -.032, 1.10), (s*(w-.052), -.075, 1.10), (s*(w-.09), -.085, 1.10), (s*(w-.16), -.080, 1.095)], .009, 'lai', 7, 4); lathe_t((s*(w-.052), -.034, .97), (0, -1, 0), [(.010, 0), (.010, .004), (0, .004)], 'nr'); lz(*sorted((s*.12, s*(w-.12))), -.030, -.026, .03, .17, 'lai', .002)
def porte_v(y, ouverte=False):
    e = .13
    with G.at(X0, y, 0, rz=PI2):   # face à la salle : -y ; l'ébrasement s'enfonce vers +y
        for s in S2: lz(*sorted((s*W/2, s*(W/2+.012))), -.004, .30, 0, YH, 'cre', .002, .8); lz(*sorted((s*(W/2-.06), s*W/2)), e-.05, e+.05, 0, YH, 'la2', .008, 1.2)
        lz(-W/2, W/2, -.004, .30, YH, YH+.012, 'cre', .002, .8); lz(-W/2, W/2, e-.05, e+.05, HP, HP+.14, 'la2', .010, 1.2); lz(-W/2, W/2, e-.065, e-.03, HP+.03, HP+.10, 'la3', .012, 1.2); lz(-W/2, W/2, e-.05, e+.05, YH-.07, YH, 'la2', .008, 1.2); lz(-W/2, W/2, -.02, .32, -.02, .018, 'gri', .008, .8)
        [lz(x-.016, x+.016, e-.022, e+.022, HP+.14, YH-.07, 'la1', .005) for x in np.linspace(-W/2+.06, W/2-.06, 6)[1:-1]]; zq = HP+.14+(YH-.07-HP-.14)*.62; lz(-W/2+.06, W/2-.06, e-.022, e+.022, zq-.016, zq+.016, 'la1', .005)
        LOIN or [lisr([(x+q*.20, e-.012, zq+.02), (x+q*.17, e-.012, zq+.30), (x, e-.012, zq+.47)], .010, 'la1', 5, 4) for x in (np.linspace(-W/2+.06, W/2-.06, 6)[:-1]+(W-.12)/10) for q in S2]
        profil([(-W/2, 0), (W/2, 0), (W/2, YH), (-W/2, YH)][1:]+[(-W/2, 0)], [(-.13, 0), (-.125, .020), (-.11, .040), (-.08, .030), (-.02, .034), (0, .022), (0, 0)], 'plb', ferme=False, L=.8)
        lz(-.13, .13, -.075, 0, YH+.02, YH+.26, 'plb', .02); lz(-.17, .17, -.09, 0, YH+.24, YH+.29, 'plb', .012); lisr([(-.06, -.078, YH+.20), (.05, -.085, YH+.18), (.05, -.085, YH+.10), (-.04, -.080, YH+.08), (-.03, -.08, YH+.14)], .014, 'plb', 6, 5)
        w = W/2-.062
        for s in S2:
            if ouverte:
                with G.at(s*(W/2-.05), .31, 0, rz=-s*1.42): vantail_v(-s, w, True)
            else:
                with G.at(s*(W/2-.06), e, 0): vantail_v(-s, w)
        if not ouverte:   # la crémone à bouton ovale
            tube([(.0, e-.040, .10), (.0, e-.040, HP-.05)], .008, 'lai', 7, L=9); [lz(-.02, .02, e-.050, e-.026, z-.02, z+.02, 'lai', .004) for z in (.12, .75, 1.9, HP-.10)]; lz(-.024, .024, e-.056, e-.026, 1.32, 1.50, 'lai', .008); boule(0, e-.085, 1.41, .028, 'lai', (1.3, .8, .8), 10, 7)
        else: lz(-.36, .36, -.085, -.045, 4.62, 4.80, 'sig', .010); lettres('SORTIE', 0, -.085, 4.665, .085, .004, 'blc', 'LiberationSans-Bold.ttf', 1.25); [tube([(x, -.045, 4.71), (x, e-.02, 4.71)], .008, 'fer', 5, L=9) for x in (-.25, .25)]
def murs():
    trous = [(y-W/2, y+W/2, 0, YH) for y in PORTES]; mur_v('y', X0, 1, YA, YB, trous); mur_v('y', X1, -1, YA, YB); mur_v('x', YB, -1, X0, X1); 
    # le mur de l'escalier : percé jusqu'en bas des marches
    for a, b in ((X0, -1.03), (1.03, X1)): face_m('x', YA, 1, a, b, LA-.05, H, 'cre'); lames('x', YA, 1, a, b)
    face_m('x', YA, 1, -1.03, 1.03, 1.65, H, 'cre'); [face_m('x', YA, 1, *sorted((s*EL, s*1.03)), -.85, 1.65, 'cre') for s in S2]
    for s in S2: [pilier(s, y) for y in PIL]
    [porte_v(y, i == 2) for i, y in enumerate(PORTES)]
    with G.at(X1, 0, 0, rz=-PI2): [panneaux(-y0+.30, -y1-.30, 3.32 if k in (1, 2, 3) else 1.42, 4.72, n) for k, (y0, y1, n) in enumerate(((3, -.6, 3), (-.6, -4.2, 3), (-4.2, -7.8, 3), (-7.8, -11.4, 3), (-11.4, -15, 3)))]
    with G.at(0, YA, 0, rz=pi): panneaux(-5.3, -1.25, 3.3, 4.8, 4); panneaux(1.25, 5.3, 1.42, 1.43, 4) if 0 else panneaux(1.25, 5.3, 3.55, 4.8, 4); panneaux(-1.25, 1.25, 3.3, 4.8, 2)
def bouteille(x, y, z, k):   # une bouteille, son bouchon, son étiquette (allégée : il y en a deux cents)
    m, r, h, q = BT[k % 7]; hc = h*(.60, .52, .66, .56)[q]; lathe(x, y, z, [(r, .004), (r, hc), (.014, hc+.07), (.014, h)], m, F3(9, 7, 5), L=9); lathe(x, y, z+h-.04, [(.0165, 0), (.0165, .045)], ('jau', 'lib', 'blc', 'nr')[(k*3) % 4], F3(6, 5, 4), L=9)
    if not LOIN: T = np.linspace(-1.1, 1.1, 5)-PI2; nappe([[(x+(r+.003)*math.cos(t), y+(r+.003)*math.sin(t), zz) for t in T] for zz in (z+hc*.28, z+hc*.80)], ('rep', 'pa2', 'pap')[k % 3], vers=(0, -1, 0), L=9); nappe([[(x+(r+.0045)*math.cos(t), y+(r+.0045)*math.sin(t), zz) for t in T[1:4]] for zz in (z+hc*.50, z+hc*.64)], ('lib', 'ble', 'nr', 'vlp')[(k*5) % 4], vers=(0, -1, 0), L=9)
def verre_s(x, y, z): lathe(x, y, z, [(.026, 0), (.005, .008), (.004, .06), (.030, .09), (.028, .15), (0, .09)], 'bcl', F3(8, 6, 5), L=9)
def bar():
    w = 4.95
    with G.at(4.2, -6.45, 0, rz=-PI2):
        lz(-w, w, -.31, .33, .10, 1.05, 'aca', .006, .5); lz(-w, w, -.27, .33, 0, .12, 'ac3', .006, .8); lz(-w-.02, w+.02, -.36, .35, .97, 1.055, 'ac2', .016, .8); nd = 11; dw = 2*w/nd
        LOIN or nappe([[(x, -.366-.010*(k % 2), z) for k, x in enumerate(np.linspace(-w, w, 199))] for z in (.985, 1.035)], 'ac3', vers=(0, -1, 0), L=9)
        for k in range(nd): u = -w+(k+.5)*dw; lz(u-dw/2+.08, u+dw/2-.08, -.325, -.30, .20, .90, 'ac2', .008); lz(u-dw/2+.13, u+dw/2-.13, -.336, -.32, .25, .85, 'ac3', .010); lz(u-dw/2+.17, u+dw/2-.17, -.344, -.33, .29, .81, 'aca', .012); LOIN or (lathe_t((u, -.340, .55), (0, -1, 0), [(.085, 0), (.085, .012), (.070, .018), (.062, .010), (.030, .012), (.018, .022), (0, .024)], 'ac2'), [lisr([(u+q*.10, -.344, .55), (u+q*.19, -.350, .55+t*.05), (u+q*.21, -.350, .55+t*.15), (u+q*.15, -.350, .55+t*.17), (u+q*.13, -.350, .55+t*.11)], [.013, .012, .010, .008, .006], 'ac2', 4, F3(3, 2, 1)) for q in S2 for t in S2])
        for k in range(nd+1):
            u = min(w-.05, max(-w+.05, -w+k*dw)); lz(u-.05, u+.05, -.350, -.30, .12, .97, 'aca', .008); lathe(u, -.362, .20, [(.040, 0), (.042, .03), (.028, .05), (.034, .20), (.036, .36), (.026, .58), (.040, .61), (.042, .66)], 'ac2', F3(14, 9, 6), L=9); lz(u-.055, u+.055, -.41, -.30, .12, .20, 'aca', .008); lz(u-.055, u+.055, -.41, -.30, .86, .97, 'aca', .010)
        T = ((.40, 1.055), (.40, 1.115), (.39, 1.13), (-.42, 1.13), (-.46, 1.124), (-.475, 1.10), (-.46, 1.075), (-.42, 1.06), (-.33, 1.055)); nappe([[(x, y, z) for x in np.linspace(-w-.08, w+.08, 24)] for y, z in T], 'ac3', L=9); [G.add([(s*(w+.08), y, z) for y, z in T], [np.array([list(range(len(T)))[::int(s)]])], 'ac3', L=9, dehors=False) for s in S2]; lz(-w-.02, w+.02, -.36, -.30, 1.1305, 1.1345, 'cui2', .001, .8)
        tube([(x, -.58, .20) for x in np.linspace(-w+.02, w-.02, 12)], .026, 'lai', F3(12, 8, 5), L=9); [lathe_t((s*(w-.02), -.58, .20), (s, 0, 0), [(.036, 0), (.040, .02), (.026, .05), (0, .055)], 'lai') for s in S2]; [(tube([(u, -.58, .20), (u, -.40, .23), (u, -.35, .24)], .013, 'lai', 7, L=9), lathe_t((u, -.345, .24), (0, -1, 0), [(.036, 0), (.030, .012), (.015, .016)], 'lai')) for u in np.linspace(-w+.45, w-.45, 10)]
        z = 1.13   # sur le comptoir : la tireuse à trois becs, la caisse, les soucoupes, l'égouttoir, les verres retournés, les sous-bocks, le bouquet de pailles
        lz(-.42, .42, .0, .22, z, z+.022, 'alu', .006); LOIN or [lz(-.39, .39, .02+q*.03, .032+q*.03, z+.020, z+.026, 'gri', .002) for q in range(6)]; [lathe(q*.24, .19, z, [(.045, 0), (.045, .02), (.028, .04), (.026, .30)], 'lai', F3(14, 9, 6), L=9) for q in (-1, 1)]; lathe_ax((0, .19, z+.34), (1, 0, 0), .058, .66, 'lai'); [lathe_t((q*.33, .19, z+.34), (q, 0, 0), [(.066, 0), (.066, .02), (.03, .04), (0, .045)], 'lai') for q in S2]
        for q, m in ((-1, 'cog'), (0, 'ivo'), (1, 'vrd')): tube([(q*.20, .14, z+.34), (q*.20, .07, z+.335), (q*.20, .055, z+.27)], .012, 'chr', 7, L=9); lathe(q*.20, .11, z+.39, [(.010, 0), (.016, .04), (.024, .12), (.020, .15), (0, .155)], m, F3(12, 8, 6), L=9); lathe_y0(q*.20, .135, z+.34, [(.046, 0), (.046, .006), (0, .008)], m)
        for q in range(12): verre_r(3.3+(q % 6)*.085, .10+(q//6)*.085, z)
        lz(3.2, 3.82, .04, .26, z, z+.004, 'lin', .001); caisse(-3.4, .12, z); [soucoupe(-1.6+q*.21, -.10-.05*(q % 2), z, 1+q % 3) for q in range(4)]; [soucoupe(2.3+q*.22, -.06, z, 1) for q in range(2)]
        for u in (-4.3, -.95, 1.55, 4.35): lathe(u, -.17, z, [(.055, 0), (.07, .025), (.055, .022), (.045, .008), (0, .008)], ('jau', 'ble', 'rou', 'jau')[int(u) % 4], F3(18, 11, 7), L=9); [lathe(u+.19, -.16+.012*q, z+q*.004, [(.052, 0), (.052, .004), (0, .004)], ('car1', 'blc')[q % 2], F3(16, 10, 6), L=9) for q in range(4)]
        lathe(1.05, .12, z, [(.04, 0), (.05, .01), (.045, .12), (.05, .13), (.045, .13), (.04, .02), (0, .02)], 'chr', F3(16, 10, 7), L=9); [tube([(1.05+.015*math.cos(a), .12+.015*math.sin(a), z+.02), (1.05+.055*math.cos(a), .12+.055*math.sin(a), z+.23)], .0035, ('rou', 'blc', 'ble', 'jau')[i % 4], 5, L=9) for i, a in enumerate(np.arange(9)*.7)]
    for z in np.arange(2.05, 11.1, 1.1): tabouret(3.2, -z)
    for a, b, k in ((.93, 3.90, 0), (4.50, 7.50, 1), (8.10, 11.10, 2)):   # derrière : trois travées de boiserie, leurs glaces, leurs étagères
        a = 1.5 if k == 0 else a; w = (b-a)/2
        with G.at(5.8, -(a+b)/2, 0, rz=-PI2):
            lz(-w, w, -.42, 0, 0, .96, 'aca', .006, .5); lz(-w-.02, w+.02, -.45, 0, .96, 1.0, 'ac3', .012, .7); lz(-w, w, -.425, -.40, 0, .10, 'ac3', .006, .8); nd = round(2*w/.5); dw = 2*w/nd
            for q in range(nd): u = -w+(q+.5)*dw; cadre_b(u-dw/2+.03, u+dw/2-.03, .13, .70, -.42, -1, 'ac2', 'ac3'); lz(u-dw/2+.03, u+dw/2-.03, -.434, -.42, .74, .92, 'ac2', .008); lz(u-dw/2+.07, u+dw/2-.07, -.440, -.43, .775, .885, 'aca', .008); boule(u, -.452, .83, .015, 'lai', nu=8, nv=6); boule(u+(dw/2-.07)*(1 if q % 2 == 0 else -1), -.455, .45, .014, 'lai', nu=8, nv=6)
            nappe([[(x, -.012, zz) for x in np.linspace(-w+.08, w-.08, 8)] for zz in np.linspace(1.0, 2.62, 5)], 'miroir', vers=(0, -1, 0), L=9)
            for u in (-w+.06, 0, w-.06): lz(u-.06, u+.06, -.09, 0, 1.0, 2.62, 'aca', .008, .8); LOIN or [lz(u-.034+q*.026, u-.020+q*.026, -.098, -.085, 1.10, 2.50, 'ac2', .004) for q in range(3)]; lz(u-.075, u+.075, -.115, 0, 2.52, 2.62, 'ac2', .012)
            nappe([[(x, y_, zz) for x in np.linspace(-w-.04, w+.04, 6)] for y_, zz in ((0, 2.62), (-.12, 2.62), (-.12, 2.72), (-.15, 2.74), (-.17, 2.80), (-.23, 2.84), (-.24, 2.87), (0, 2.87))], 'aca', L=9); [G.add([(s*(w+.04), y_, zz) for y_, zz in ((0, 2.62), (-.12, 2.62), (-.12, 2.72), (-.15, 2.74), (-.17, 2.80), (-.23, 2.84), (-.24, 2.87), (0, 2.87))], [np.array([list(range(8))[::int(s)]])], 'aca', L=9) for s in S2]
            if k == 1: P = [(-.62, 2.87), (.62, 2.87), (.60, 2.93), (.42, 2.97), (.30, 3.10), (.0, 3.17), (-.30, 3.10), (-.42, 2.97), (-.60, 2.93)]; nappe([[(x, y_, zz) for x, zz in P+P[:1]] for y_ in (0, -.09)], 'ac2', L=9); G.add([(x, -.09, zz) for x, zz in P], [np.array([list(range(9))])], 'ac2', L=9); lettres('BAR', 0, -.09, 2.935, .13, .008, 'orf', 'LiberationSerif-Bold.ttf', 1.5); [lisr([(s*.56, -.095, 2.90), (s*.40, -.10, 2.92), (s*.33, -.10, 3.03), (s*.40, -.10, 3.05), (s*.42, -.10, 2.99)], .012, 'orn', 6, 5) for s in S2]
            for i, zz in enumerate((1.42, 1.80, 2.18)):
                for s in S2:
                    u0, u1 = sorted((s*.075, s*(w-.12))); lz(u0, u1, -.24, -.02, zz, zz+.022, 'ac2', .006, .8); tube([(u0, -.235, zz+.055), (u1, -.235, zz+.055)], .005, 'lai', 6, L=9); [tube([(q, -.235, zz+.02), (q, -.235, zz+.055)], .005, 'lai', 5, L=9) for q in (u0+.03, (u0+u1)/2, u1-.03)]; n = int((u1-u0-.10)/.105)
                    for q in range(n): x = u0+.06+q*(u1-u0-.12)/max(1, n-1); (verre_s(x, -.13, zz+.022) if (i == 0 and s < 0) else (R_.random() < .06) or bouteille(x, -.13+.02*(q % 2), zz+.022, int(R_.integers(60))))
            for q in range(int((2*w-.4)/.16)): x = -w+.25+q*.16; (bouteille(x, -.16, 1.0, int(R_.integers(60))) if q % 5 else pile_t(x, -.25, 1.0, 3)) if (k != 1 or abs(x) > .45) else None
            if k == 1: percolateur_(0, -.22, 1.0)
            if k == 0:   # le seau à glace et le shaker
                lathe(-.45, -.30, 1.0, [(.075, 0), (.095, .02), (.105, .19), (.115, .20), (.10, .20), (.09, .16), (0, .16)], 'chr', F3(20, 12, 8), L=9); [boule(-.45+.05*math.cos(a), -.30+.05*math.sin(a), 1.17, .028, 'fa1', nu=6, nv=4) for a in (0, 1.6, 3, 4.6)]; lathe(-.18, -.30, 1.0, [(.036, 0), (.046, .13), (.047, .14), (.040, .18), (.022, .20), (.022, .235), (0, .24)], 'chr', F3(16, 10, 7), L=9)
def verre_r(x, y, z): lathe(x, y, z, [(.032, 0), (.032, .004), (.026, .10), (0, .102)], 'bcl', F3(12, 8, 6), L=9)
_lire('mess.py', 'percolateur(', '\ndef '); percolateur_ = percolateur
def scene_f():
    nb = 28; dy = (SY1-SY0)/nb
    for k in range(nb): y = SY0+k*dy; nappe([[(x, q, SH) for x in np.linspace(SX0, SX1, 15)] for q in (y+.004, y+dy-.004)], ('ns1', 'ns2', 'ns3')[int(R_.integers(3))], vers=(0, 0, 1), L=9)
    nappe([[(x, y, SH-.006) for x in (SX0, SX1)] for y in (SY0, SY1)], 'nr', vers=(0, 0, 1), L=9)
    lz(SX0-.02, SX1+.02, SY0-.03, SY0+.035, SH-.045, SH+.004, 'alu', .006, .8); [lz(*sorted((x, x+s*.055)), SY0, SY1, SH-.045, SH+.004, 'alu', .006, .8) for x, s in ((SX0-.02, 1), (SX1+.02, -1))]; LOIN or [boule(x, SY0-.030, SH-.02, .006, 'gri', nu=6, nv=4) for x in np.arange(SX0+.2, SX1, .4)]
    def jupe(p, q, n, no): p, q = np.array(p), np.array(q); u = np.linspace(0, 1, n); nappe([[tuple(p+(q-p)*t+np.array(no)*(.014+.012*math.sin(i*1.9)+.012*(1-zz/SH)*math.sin(i*1.9+.4)))+(zz,) for i, t in enumerate(u)] for zz in (.01, .25, .5, SH-.045)], 'drp', vers=(*no, 0), L=9)
    jupe((SX0, SY0), (SX1, SY0), F3(170, 80, 40), (0, -1)); jupe((SX1, SY0), (SX1, SY1), F3(60, 30, 14), (1, 0)); jupe((SX0, SY1), (SX0, SY0), F3(60, 30, 14), (-1, 0))
    for k in range(3): lz(SX1+.03, SX1+.75, .55+k*.28, 1.75, 0, (k+1)*.195, 'ns2', .008, .6); lz(SX1+.03, SX1+.75, .55+k*.28, .59+k*.28, (k+1)*.195, (k+1)*.195+.006, 'alu', .002, .8)   # les marches, côté cour
    # le rideau de velours, ses plis, la frange, le lambrequin et ses festons, la tringle
    n = F3(230, 110, 50); U = np.linspace(-5.1, 5.1, n); f = lambda x, z: .055*math.sin(x*15.5+.5*math.sin(x*2.1))*(1.05-.18*z/4.6)+.02*math.sin(x*7.1)
    teinte_ = lambda x: 've3' if f(x, 2) > .028 else 've2' if f(x, 2) < -.036 else 'vel'; T_ = [teinte_((p+q)/2) for p, q in zip(U, U[1:])]; i = 0   # le creux des plis plus sombre, la crête plus claire
    while i < n-1:
        j = i
        while j < n-1 and T_[j] == T_[i]: j += 1
        nappe([[(x, 2.80+f(x, z), z) for x in U[i:j+1]] for z in np.linspace(.10, 4.70, 6)], T_[i], vers=(0, -1, 0), L=9); i = j
    nappe([[(x, 2.795+f(x, z), z) for x in U] for z in (.10, .20)], 'orn', vers=(0, -1, 0), L=9); tube([(-5.2, 2.80, 4.74), (5.2, 2.80, 4.74)], .028, 'lai', 9, L=.8); [lathe_t((s*5.2, 2.80, 4.74), (s, 0, 0), [(.03, 0), (.06, .04), (.06, .09), (.02, .13), (0, .14)], 'lai') for s in S2]
    nf = 9; wf = 10.3/nf
    for k in range(nf):
        a = -5.15+k*wf; M = F3(15, 9, 6); nappe([[(a+t*wf, 2.66-.07*math.sin(pi*t)*v-.012*math.sin(v*17), 4.92-v*(.16+.40*math.sin(pi*t)**.8)) for t in np.linspace(0, 1, M)] for v in np.linspace(0, 1, F3(10, 6, 4))], 've2' if k % 2 else 'vel', vers=(0, -1, 0), L=9); T = [(a+t*wf, 2.655-.07*math.sin(pi*t), 4.92-(.16+.40*math.sin(pi*t)**.8)) for t in np.linspace(0, 1, M)]; nappe([T, [(x, y, z-.055) for x, y, z in T]], 'orf', double=True, L=9)
        lathe(a, 2.62, 4.42, [(0, 0), (.030, .02), (.026, .17), (.012, .19), (.026, .21), (.022, .25), (.008, .27), (.008, .46)], 'orn', F3(10, 7, 5), L=9)
    lz(-5.25, 5.25, 2.60, 2.92, 4.90, 5.02, 'laf', .014, .8); lz(-5.28, 5.28, 2.56, 2.94, 5.00, 5.05, 'orn', .010, .8)
    for ax in (SX0+.75, SX1-.75): ampli(ax, 2.48)
    for fx in np.linspace(SX0+.55, SX1-.55, 6):   # la rampe : six projecteurs sur leur étrier
        y = SY0+.18; P = np.array((fx, y, SH+.12)); D = np.array((SX+(fx-SX)*.55, 1.3, SH+1.7))-P; D /= np.linalg.norm(D); lathe_t(P-D*.09, D, [(0, 0), (.05, .0), (.066, .03), (.070, .10), (.084, .105), (.084, .19), (.076, .19), (.074, .17)], 'tol'); lz(fx-.10, fx+.10, y-.05, y+.05, SH, SH+.012, 'tol', .003); [tube([(fx+s*.092, y, SH+.01), (fx+s*.092, y, SH+.13), (fx+s*.07, y, SH+.13)], .007, 'tol', 5, L=9) for s in S2]
    lisr([(SX0+.6, SY0+.25, SH+.01), (-2.2, SY0+.34, SH+.01), (0, SY0+.27, SH+.01), (2, SY0+.36, SH+.01), (SX1-.05, SY0+.6, SH+.01)], .010, 'nr', 5, 10); lisr([(SX0+.9, 2.2, SH+.01), (-2.9, 1.7, SH+.01), (-2.6, .8, SH+.01), (-3.2, .2, SH+.01)], .008, 'nr', 5, 7); lisr([(SX1-.9, 2.2, SH+.01), (2.2, 1.6, SH+.01), (2.6, .9, SH+.01)], .008, 'nr', 5, 7)
    for x, a in ((-3.6, .35), (2.8, -.35)):   # les retours de scène
        with G.at(x, SY0+.62, SH, rz=pi-a): P = [(-.20, 0), (.20, 0), (.20, .12), (.02, .36), (-.12, .36), (-.20, .28)]; nappe([[(q*.28, y, z) for y, z in P+P[:1]] for q in S2], 'tol', L=9); [G.add([(q*.28, y, z) for y, z in P], [np.array([list(range(6))[::int(q)]])], 'tol', L=9) for q in S2]; LOIN or nappe([[(u, .20-.005+.02-(v*.18), .125+v*.235+.012) for u in np.linspace(-.25, .25, 3)] for v in (0, 1)], 'gri', vers=(0, 1, 1), L=9)
def ampli(x, y):
    with G.at(x, y, SH):
        lz(-.37, .37, -.19, .19, .03, .78, 'tol', .018); lz(-.32, .32, -.196, -.185, .06, .62, 'gri', .004); LOIN or [nappe([[(q, -.198, z) for q in (-.31, .31)] for z in (w, w+.006)], 'tol', vers=(0, -1, 0), L=9) for w in np.arange(.08, .61, .022)]; [lathe_t((s*.155, -.197, z), (0, -1, 0), [(.125, 0), (.128, .003), (.112, .004)], 'tol') for s in S2 for z in (.20, .48)]
        lz(-.33, .33, -.203, -.19, .622, .634, 'orn', .003); [lathe(a*.32, b*.15, 0, [(.02, 0), (.02, .03)], 'gom', 8, L=9) for a in S2 for b in S2]; [boule(a*.36, b*.18, z, .022, 'chr', nu=7, nv=5) for a in S2 for b in S2 for z in (.045, .765)]
        lz(-.37, .37, -.17, .17, .79, 1.0, 'tol', .016); lz(-.33, .33, -.176, -.165, .82, .97, 'orn', .004); [(lathe_t((-.25+k*.075, -.176, .895), (0, -1, 0), [(.022, 0), (.020, .02), (0, .021)], 'nr'), lz(-.252+k*.075, -.248+k*.075, -.199, -.196, .895, .915, 'blc', .0005)) for k in range(6)]; [lathe_t((u, -.176, .895), (0, -1, 0), [(.010, 0), (.010, .008), (0, .009)], m) for u, m in ((.24, 'rou'), (.29, 'chr'))]; lettres('SONOR 100', .17, -.176, .945, .020, .002, 'nr', 'LiberationSans-Bold.ttf'); lisr([(-.12, 0, 1.0), (-.10, 0, 1.035), (.10, 0, 1.035), (.12, 0, 1.0)], .012, 'nr', 6, 5)
def batterie():
    G.objet(N('m_feK'))
    with G.at(SX, 1.62, SH):
        def fut(c, d, r, l, m='cog'):   # la coque, les cercles, les peaux, les tirants
            d = np.array(d, float); d /= np.linalg.norm(d); c = np.array(c, float); lathe_t(c-d*l/2, d, [(r, 0), (r, l)], m); [lathe_t(c+d*q*(l/2-.012), d*q, [(r+.002, -.014), (r+.014, -.012), (r+.014, .012), (r-.004, .014)], 'chr') for q in S2]; [lathe_t(c+d*q*(l/2-.002), d*q, [(r-.003, 0), (r*.6, .001), (0, .001)], 'pea') for q in S2]
            a = np.cross(d, (1, 0, 0) if abs(d[0]) < .9 else (0, 1, 0)); a /= np.linalg.norm(a); b = np.cross(d, a); [(tube([c+(r+.012)*(a*math.cos(t)+b*math.sin(t))-d*(l/2-.01), c+(r+.012)*(a*math.cos(t)+b*math.sin(t))+d*(l/2-.01)], .004, 'chr', 5, L=9), tube([c+(r+.010)*(a*math.cos(t)+b*math.sin(t))-d*l*.13, c+(r+.010)*(a*math.cos(t)+b*math.sin(t))+d*l*.13], .011, 'chr', 6, L=9)) for t in np.arange(8 if r < .25 else 10)*2*pi/(8 if r < .25 else 10)+.2]
        def pied(x, y, h, r=.22): tube([(x, y, .10), (x, y, h)], .010, 'chr', 7, L=9); tube([(x, y, h*.5), (x, y, h*.5+.05)], .016, 'chr', 8, L=9); [tube([(x, y, .24), (x+r*math.cos(a), y+r*math.sin(a), .015)], .007, 'chr', 6, L=9) or boule(x+r*math.cos(a), y+r*math.sin(a), .014, .014, 'gom', nu=6, nv=4) for a in np.arange(3)*2*pi/3+.5]
        def cymbale(x, y, h, r, a): pied(x, y, h-.02); d = np.array((math.sin(a), .12, math.cos(a))); lathe_t((x, y, h), d, [(r, 0), (r, .002), (r*.62, .010), (r*.22, .016), (r*.17, .030), (r*.06, .038), (.006, .038)], 'cym'); lathe_t((x, y, h), -d, [(r, 0), (r*.2, -.012), (.01, -.012)], 'cym'); tube([(x, y, h-.02), tuple(np.array((x, y, h))+d*.06)], .006, 'chr', 6, L=9)
        fut((0, 0, .31), (0, -1, 0), .30, .42); lathe_t((0, -.215, .31), (0, -1, 0), [(.283, 0), (.284, .003), (0, .004)], 'nr'); lathe_t((0, -.219, .31), (0, -1, 0), [(.235, 0), (.235, .002), (.215, .002), (.215, 0)], 'orn'); lettres('NF', 0, -.219, .24, .15, .002, 'orn', 'LiberationSerif-Bold.ttf', 1.2); [tube([(s*.26, -.10, .16), (s*.40, -.18, .012)], .009, 'chr', 6, L=9) for s in S2]
        [fut((s*.165, .04, .73), (s*-.05, .36, 1), .135+.005*s, .17) for s in S2]; tube([(0, .02, .58), (0, .02, .74)], .014, 'chr', 7, L=9); [tube([(0, .02, .73), (s*.06, .03, .72)], .010, 'chr', 6, L=9) for s in S2]
        fut((-.43, .30, .60), (0, .05, 1), .172, .10, 'chr'); pied(-.43, .30, .54, .20); fut((.46, .28, .38), (0, .04, 1), .20, .30); [tube([(.46+.21*math.cos(a), .28+.21*math.sin(a), .42), (.46+.24*math.cos(a), .28+.24*math.sin(a), .01)], .007, 'chr', 6, L=9) for a in (0, 2.1, 4.2)]
        cymbale(-.56, -.06, 1.22, .23, -.28); cymbale(.58, -.02, 1.27, .24, .28); cymbale(.80, .12, 1.0, .26, .16); pied(-.68, .32, .92); lathe(-.68, .32, .86, [(.16, 0), (.16, .002), (.04, .012), (.02, .024), (.006, .024)], 'cym', F3(26, 15, 9), L=9); lathe(-.68, .32, .85, [(.006, -.020), (.02, -.020), (.04, -.008), (.16, 0), (.006, .001)], 'cym', F3(26, 15, 9), L=9)
        pied(0, .64, .50, .20); lathe(0, .64, .50, [(.15, 0), (.175, .015), (.175, .06), (.15, .08), (0, .085)], 'nr', F3(22, 13, 8), L=9); [tube([(-.42+q*.02, .22, .663), (-.30+q*.05, .42, .668)], .006, 'la3', 6, L=9) for q in (0, 1)]; lz(-.05, .05, .24, .44, .01, .03, 'chr', .004); tube([(0, .25, .03), (0, .24, .30)], .006, 'chr', 6, L=9); boule(0, .235, .31, .024, 'nab', nu=8, nv=5)
        lz(-1.0, 1.05, -.36, .95, .0005, .006, 've3', .002, .5); [lz(-1.0+e, 1.05-e, y0, y0+.03, .005, .008, 'orn', .001, .8) for e in (.05,) for y0 in (-.31, .87)]
def claviers():
    G.objet(N('m_feY'))
    with G.at(SX+1.8, 1.05, SH):
        lathe(0, 0, 0, [(.30, 0), (.30, .012), (.06, .03), (.045, .05), (.045, 1.12), (.03, 1.14), (0, 1.14)], 'tol', F3(24, 14, 9), L=9)
        for z, a, nt in ((.82, .12, 25), (1.10, .30, 22)):   # la joue tournée vers le musicien (+y)
            with G.at(0, 0, z, rx=-a):
                lz(-.63, .63, -.18, .18, -.045, .035, 'gri', .012); [lz(*sorted((s*.63, s*.65)), -.185, .185, -.05, .045, 'la2', .006) for s in S2]; w = 1.08/nt; [lz(-.59+k*w+.001, -.59+(k+1)*w-.001, .02, .17, .035, .050, 'ivo', .003) for k in range(nt)]; [lz(-.59+(k+1)*w-.010, -.59+(k+1)*w+.010, .02, .11, .048, .062, 'nr', .003) for k in range(nt-1) if k % 7 not in (2, 6)]
                lz(-.60, .60, -.16, .0, .034, .040, 'nr', .003); lz(-.10, .12, -.12, -.05, .040, .043, 'vlp', .002); [lz(-.55+k*.045, -.535+k*.045, -.13, -.04, .040, .043, 'gri', .001) or lz(-.555+k*.045, -.530+k*.045, -.10+.03*(k % 3), -.085+.03*(k % 3), .042, .054, 'blc', .002) for k in range(9)]; [lathe(.20+k*.055, -.09, .040, [(.014, 0), (.012, .016), (0, .017)], 'alu', F3(10, 7, 5), L=9) for k in range(7)]; [lz(*sorted((-.02, -.02)), 0, 0, 0, 0, 'nr') if 0 else None]; tube([(-.45, 0, -.06), (.45, 0, -.06)], .014, 'tol', 6, L=9)
def micro():
    G.objet(N('m_feM'))
    with G.at(SX, -.62, SH): lathe(0, 0, 0, [(.12, 0), (.125, .012), (.05, .03), (.016, .045), (.013, .06), (.013, .80), (.020, .81), (.020, .90), (.010, .91), (.009, 1.40)], 'tol', F3(20, 12, 8), L=9); lathe_t((0, .03, 1.425), (0, .95, .32), [(.015, -.04), (.018, -.03), (.018, .03), (.015, .04)], 'nr'); lathe_t((0, -.04, 1.40), (0, .95, .32), [(.010, 0), (.014, .02), (.018, .14), (.022, .15), (.026, .165)], 'tol'); q = np.array((0, .95, .32)); q /= np.linalg.norm(q); boule(*(np.array((0, -.04, 1.40))+q*.185), .028, 'chr', nu=12, nv=8); lisr([(0, -.05, 1.395), (.01, -.09, 1.30), (.03, -.02, .9), (-.02, .02, .4), (.03, -.03, .10), (.22, -.20, .01), (.5, -.1, .01)], .005, 'nr', 5, 6)
def facettes():   # la boule à facettes : chaque miroir est une plaquette
    G.objet(N('m_feB')); x, y, z = BOU; nv = F3(22, 15, 10); lathe(x, y, z+.47, [(.10, 0), (.10, .03), (.03, .05), (.012, .10), (0, .10)], 'chr', F3(16, 10, 7), L=9); boule(x, y, z, .488, 'gri', nu=F3(26, 16, 10), nv=F3(16, 10, 7))
    for j in range(nv):
        a0, a1 = -PI2+pi*j/nv+.006, -PI2+pi*(j+1)/nv-.006; am = (a0+a1)/2; n = max(5, round(2*pi*math.cos(am)/(pi/nv)))
        for i in range(n):
            t0, t1 = 2*pi*i/n+.006/max(.2, math.cos(am)), 2*pi*(i+1)/n-.006/max(.2, math.cos(am)); V = [(x+.5*math.cos(a)*math.cos(t), y+.5*math.cos(a)*math.sin(t), z+.5*math.sin(a)) for a, t in ((a0, t0), (a0, t1), (a1, t1), (a1, t0))]; G.add(V, [np.array([[0, 1, 2, 3]])], ('fa1', 'fa2', 'fa3', 'fa1', 'fa2', 'fa4', 'fa1')[int(R_.integers(7))], L=9)
def dj():
    dz = -13.55
    for xt in (-2.6, -4.2):   # les deux tables sous leur nappe blanche, qui casse au sol
        nappe([[(x, y, .78) for x in np.linspace(xt-.79, xt+.79, 7)] for y in np.linspace(dz-.41, dz+.41, 4)], 'nab', vers=(0, 0, 1), L=9); n = F3(34, 20, 10)
        for p, q, no in (((xt-.79, dz+.41), (xt+.79, dz+.41), (0, 1)), ((xt+.79, dz-.41), (xt-.79, dz-.41), (0, -1)), ((xt+.79, dz+.41), (xt+.79, dz-.41), (1, 0)), ((xt-.79, dz-.41), (xt-.79, dz+.41), (-1, 0))):
            k = n if no[0] == 0 else n//2; nappe([[(p[0]+(q[0]-p[0])*t+no[0]*(.004+v*(.019+.021*math.sin(i*1.15))), p[1]+(q[1]-p[1])*t+no[1]*(.004+v*(.019+.021*math.sin(i*1.15))), .78-.70*v) for i, t in enumerate(np.linspace(0, 1, k))] for v in (0, .03, .3, .65, 1)], 'nab', vers=(*no, 0), L=9)
        [tube([(xt+a*.70, dz+b*.32, 0), (xt+a*.70, dz+b*.32, .1)], .016, 'gri', 7, L=9) for a in S2 for b in S2]
    for x in (-2.25, -3.25):   # la platine à entraînement direct, plateau stroboscopique, bras en S, réglage de vitesse
        with G.at(x, dz, .78, rz=pi):
            lz(-.225, .225, -.18, .18, .02, .10, 'alu', .010); [lathe(a*.18, b*.14, 0, [(.026, 0), (.026, .02)], 'gom', 10, L=9) for a in S2 for b in S2]; lathe(.04, 0, .10, [(.166, 0), (.166, .016), (.150, .019), (0, .019)], 'chr', F3(40, 22, 12), L=9); LOIN or [boule(.04+.167*math.cos(a), .167*math.sin(a), .108, .0035, 'gri', nu=4, nv=3) for a in np.arange(48)*2*pi/48]
            lathe(-.16, .11, .10, [(.036, 0), (.036, .012), (.022, .02), (.020, .045), (0, .046)], 'alu', F3(18, 11, 7), L=9); lisr([(-.16, .15, .145), (-.16, .11, .148), (-.155, .02, .146), (-.135, -.05, .142), (-.105, -.10, .130)], .005, 'chr', 6, 6); lathe_t((-.16, .15, .145), (0, 1, 0), [(.015, 0), (.015, .03), (0, .03)], 'gri'); lz(-.118, -.090, -.125, -.095, .122, .134, 'nr', .003); lz(-.21, -.17, -.15, .02, .10, .103, 'nr', .001); lz(-.205, -.175, -.075, -.055, .102, .114, 'chr', .003); lathe(.19, -.15, .10, [(.016, 0), (.015, .014), (0, .015)], 'gri', 10, L=9); lz(.10, .15, -.165, -.145, .10, .104, 'gri', .001)
    with G.at(-2.75, dz, .78, rz=pi):   # la table de mixage
        nappe([[(q*.17, y, z) for q in S2] for y, z in ((-.18, 0), (-.18, .055), (.18, .095), (.18, 0))], 'tol', L=9); [G.add([(q*.17, y, z) for y, z in ((-.18, 0), (-.18, .055), (.18, .095), (.18, 0))], [np.array([[0, 1, 2, 3][::int(q)]])], 'tol', L=9) for q in S2]; zt = lambda y: .055+(y+.18)*.111
        for k in range(4): x = -.105+k*.07; lz(x-.004, x+.004, -.13, -.02, zt(-.075)-.004, zt(-.075)+.003, 'nr', .001); yy = (-.05, -.09, -.04, -.10)[k]; lz(x-.013, x+.013, yy-.010, yy+.010, zt(yy), zt(yy)+.015, 'blc', .003); [lathe(x, y, zt(y)-.002, [(.011, 0), (.009, .016), (0, .017)], ('lvl', 'sig', 'ble')[j], F3(10, 7, 5), L=9) for j, y in enumerate((.02, .06, .10))]
        lz(-.06, .06, -.165, -.160, .056, .058, 'nr', .001); lz(-.012, .012, -.172, -.150, .058, .070, 'blc', .003); [lz(.142, .154, .02+k*.014, .030+k*.014, zt(.02+k*.014), zt(.02+k*.014)+.003, 'sig' if k < 6 else 'lj' if k < 8 else 'lvl', .001) for k in range(9)]
    with G.at(-3.72, dz-.08, .78, rz=.5): lisr([(-.085, 0, .03), (-.095, .06, .035), (0, .125, .04), (.095, .06, .035), (.085, 0, .03)], .009, 'nr', 7, 6); [(lathe_t((s*.088, -.02, .035), (-s, 0, .25), [(.040, 0), (.044, .012), (.040, .028), (.024, .030), (0, .024)], 'nr'), lathe_t((s*.092, -.02, .034), (s, 0, -.25), [(.028, 0), (.026, .008), (0, .010)], 'alu')) for s in S2]; lisr([(.09, -.05, .02), (.16, -.12, .006), (.10, -.2, .006), (.20, -.26, .006)], .004, 'nr', 5, 6)
    lathe(-4.35, dz+.12, .78, [(.075, 0), (.078, .014), (.03, .03), (.012, .04)], 'tol', F3(20, 12, 8), L=9); lisr([(-4.35, dz+.12, .82), (-4.36, dz+.10, 1.06), (-4.32, dz+.02, 1.26), (-4.24, dz-.12, 1.32)], .006, 'chr', 6, 7); lathe_t((-4.25, dz-.10, 1.317), (.5, -.85, .15), [(.012, 0), (.014, .03), (.018, .05), (.024, .06), (.024, .085), (.014, .105), (0, .11)], 'gri')
    for x, k in ((-4.75, 0), (-4.02, 1)):   # les bacs à disques, les pochettes
        with G.at(x, dz+(.10 if k == 0 else -.20), .782, rz=pi+(.05 if k else -.04)):
            if k == 0:
                [lz(*q, 0, .20, 'car1', .004) for q in ((-.17, .17, -.17, -.155), (-.17, .17, .155, .17), (-.17, -.155, -.17, .17), (.155, .17, -.17, .17))]
                for q in range(20): m = ('rou', 'ble', 'jau', 'blc', 'nr', 'vio', 'vrd', 'cog', 'cui2')[int(R_.integers(9))]; y = -.14+q*.0145; nappe([[(u, y+v*.045, .01+v*.30) for u in (-.152, .152)] for v in (0, 1)], m, double=True, L=9)
            else: [lz(-.155+q*.012, .155+q*.012, -.155, .155, q*.004, q*.004+.003, m, .001) for q, m in enumerate(('nr', 'blc', 'vio'))]; lathe(.024, 0, .0112, [(.105, 0), (.105, .0006), (0, .0006)], 'jau', F3(24, 14, 9), L=9); lathe(.024, 0, .0118, [(.05, 0), (.05, .0006), (0, .0006)], 'cog', F3(18, 11, 7), L=9)
    for x, h, d in ((-1.5, 1.0, 0), (-5.2, 1.15, 0)): enceinte(x, dz-.10, h)
    # le portique : deux pieds, la poutre treillis, les quatre projecteurs à volets, le laser
    for x in (-1.75, -5.05): tube([(x, dz-.25, 0), (x, dz-.25, 3.18)], .026, 'alu', 9, L=.6); [tube([(x, dz-.25, .55), (x+.34*math.cos(a), dz-.25+.34*math.sin(a), .03)], .014, 'alu', 6, L=9) for a in (.3, 2.4, 4.5)]; tube([(x, dz-.25, 1.55), (x, dz-.25, 1.63)], .036, 'nr', 9, L=9)
    A = [(-.09, 0), (.09, 0), (0, .16)]; X = np.linspace(-5.15, -1.65, F3(15, 9, 5)); [tube([(x, dz-.25+a, 3.18+b) for x in (X[0], X[-1])], .013, 'alu', 7, L=.6) for a, b in A]
    for i in range(len(X)-1): xm = (X[i]+X[i+1])/2; [tube([(X[i], dz-.25+A[p][0], 3.18+A[p][1]), (xm, dz-.25+A[q][0], 3.18+A[q][1]), (X[i+1], dz-.25+A[p][0], 3.18+A[p][1])], .006, 'alu', 5, L=9) for p, q in ((0, 2), (1, 2), (0, 1))]
    for k in range(4): x = -2.2-k*.8; projecteur((x, dz-.17, 2.95), (0, .80, -.56), .075, (x, dz-.25, 3.17))
    for x in (-3.2, 3.2): lz(x-.15, x+.15, dz-.22, dz+.03, 2.96, 3.14, 'tol', .012); LOIN or [lz(x-.14, x+.14, dz-.228, dz-.215, 2.99+q*.026, 3.0+q*.026, 'gri', .002) for q in range(5)]; lathe_t((x, dz+.03, 3.0), (0, 1, 0), [(.030, 0), (.030, .01), (.022, .012), (0, .006)], 'chr'); (tube([(x, dz-.10, 3.14), (x, dz-.10, 3.18 if x < 0 else 3.5)], .012, 'alu', 6, L=9), x > 0 and (lz(x-.03, x+.03, dz-1.45, dz-.07, 3.47, 3.52, 'tol', .006), lz(x-.09, x+.09, YA, YA+.02, 3.40, 3.60, 'tol', .006)))
    with G.at(-3.2, dz-.05, 0): lz(-.20, .20, -.15, .15, .02, .20, 'tol', .014); lathe_t((0, .15, .10), (0, 1, 0), [(.026, 0), (.022, .05), (.014, .05), (.014, .02), (0, .02)], 'alu'); lisr([(-.10, 0, .20), (-.08, 0, .26), (.08, 0, .26), (.10, 0, .20)], .010, 'alu', 6, 4)
    for x in (-2.25, -3.25): pass
    lisr([(-2.0, dz-.45, .02), (-1.6, dz-.6, .012), (-1.55, dz-.34, .012), (-1.5, dz-.33, .2)], .007, 'nr', 5, 6); lisr([(-4.6, dz-.45, .02), (-4.9, dz-.55, .012), (-5.2, dz-.40, .012), (-5.2, dz-.33, .3)], .007, 'nr', 5, 6)
def vinyle():
    G.objet(N('m_feD'))
    with G.at(-2.29, -13.55, .90): lathe(0, 0, 0, [(.150, 0), (.151, .003), (.148, .006), (.052, .006), (.050, .0065), (0, .0065)], 'vin', F3(40, 24, 14), L=9); LOIN or [lathe(0, 0, .0058, [(r, 0), (r+.0012, .0006), (r+.0024, 0)], 'vi2', F3(40, 24, 14), L=9, ferme=False) for r in (.066, .083, .097, .112, .128, .140)]; lathe(0, 0, .006, [(.048, 0), (.048, .0012), (0, .0012)], 'etq', F3(26, 15, 9), L=9); nappe([[(u, y, .0075) for u in (-.03, .03)] for y in (.018, .030)], 'blc', vers=(0, 0, 1), L=9); nappe([[(u, y, .0075) for u in (-.02, .025)] for y in (-.028, -.022)], 'blc', vers=(0, 0, 1), L=9); lathe(0, 0, .006, [(.0035, 0), (.0035, .012), (0, .013)], 'chr', 8, L=9)
def enceinte(x, y, h):
    with G.at(x, y, 0, rz=pi):
        lz(-.275, .275, -.21, .225, .02, h, 'tol', .014); lz(-.25, .25, -.222, -.205, .045, h-.03, 'nr', .006); [boule(a*.268, b*.21, z, .024, 'chr', nu=7, nv=5) for a in S2 for b in S2 for z in (.035, h-.015)]; [lathe(a*.22, b*.16, 0, [(.022, 0), (.022, .02)], 'gom', 8, L=9) for a in S2 for b in S2]
        for zz, r in ((h*.32, .19), (h*.72, .10)): lathe_t((0, -.222, zz), (0, -1, 0), [(r+.022, 0), (r+.020, .010), (r+.002, .012), (r-.006, .004), (r-.02, .010), (r-.035, .002), (r*.36, -.05), (r*.34, -.04), (r*.2, -.026), (0, -.022)], 'gri'); LOIN or [boule((r+.012)*math.cos(a), -.235, zz+(r+.012)*math.sin(a), .006, 'chr', nu=5, nv=3) for a in np.arange(8)*pi/4]
        lz(-.17, .17, -.236, -.215, h*.88, h*.95, 'gri', .004); nappe([[(u*.15*k, -.237+.03*(1-k), h*.915+w*.022*k) for u, w in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for k in (1, .55)], 'nr', L=9); [lisr([(s*.276, -.05, h*.62), (s*.30, -.05, h*.63), (s*.30, .07, h*.63), (s*.276, .07, h*.62)], .009, 'nr', 5, 4) for s in S2]
def projecteur(p, d, r, acc=None, long=1.):   # l'objectif à p, tourné vers d ; le corps derrière, la lyre, les volets
    p, d = np.array(p, float), np.array(d, float); d /= np.linalg.norm(d); lathe_t(p-d*.24*long, d, [(0, 0), (r*.75, 0), (r*1.02, .05*long), (r*1.10, .12*long), (r*1.10, .20*long), (r*1.26, .205*long), (r*1.26, .25*long), (r*1.12, .25*long), (r*1.05, .235*long)], 'tol')
    s = np.cross(d, (0, 0, 1)); s /= np.linalg.norm(s); u = np.cross(s, d); c = p-d*.10*long
    if acc is not None: a = np.array(acc, float); [tube([c+q*s*r*1.12, c+q*s*r*1.32, a+q*s*r*1.32-np.array((0, 0, .02)), a-np.array((0, 0, .02))], .008, 'tol', 5, L=9) for q in S2]; [lathe_t(c+q*s*r*1.30, q*s, [(.018, 0), (.018, .012), (0, .013)], 'nr') for q in S2]; tube([a-np.array((0, 0, .03)), a+np.array((0, 0, .03))], .014, 'tol', 7, L=9)
    for a_, b_ in ((u, s), (-u, s), (s, u), (-s, u)): q0, q1 = p+a_*r*1.22, p+a_*r*2.0+d*r*1.0; nappe([[q0-b_*r*.8, q0+b_*r*.8], [q1-b_*r*1.2, q1+b_*r*1.2]], 'tol', double=True, L=9)
def plafond_feux():
    for px, cx in ((-3.2, -1.9), (2.4, 1.1)): P = np.array((px, -4.2, H-.35)); D = np.array((cx, .8, .8))-P; D /= np.linalg.norm(D); projecteur(P+D*.2, D, .15, (px, -4.2, H-.02), 1.5)
    for lx in (-3.2, 3.2):
        for ly in (-2.5, -10.5): lz(lx-.18, lx+.18, ly-.13, ly+.13, H-.13, H, 'tol', .014); LOIN or [lz(lx-.12+q*.05, lx-.10+q*.05, ly-.136, ly+.136, H-.10, H-.04, 'gri', .002) for q in range(5)]; lathe(lx, ly, H-.17, [(.09, 0), (.10, .04)], 'gri', F3(18, 11, 7), L=9); [lz(*sorted((lx+s*.155, lx+s*.185)), ly-.05, ly+.05, H-.42, H-.15, 'tol', .010) for s in S2]; lz(lx-.185, lx+.185, ly-.05, ly+.05, H-.19, H-.15, 'tol', .010); lathe(lx, ly, H-.475, [(.128, 0), (.150, .0), (.152, .05), (.14, .08), (.14, .20), (.10, .24), (0, .25)], 'tol', F3(22, 13, 8), L=9)
    x, y, z = BOU; lathe(x, y, H-.46, [(.06, 0), (.07, .02), (.07, .10), (.04, .12)], 'gri', F3(16, 10, 7), L=9); tube([(x, y, z+.55), (x, y, H-.44)], .006, 'chr', 6, L=9)
def fanions():   # les guirlandes de fanions tricolores, d'un pilier à l'autre
    for y in (-.6, -11.4, -7.8):
        P = lambda t: (-5.28+10.56*t, y, 4.28-.42*4*t*(1-t)); n = 34; tube([P(t) for t in np.linspace(0, 1, F3(20, 12, 7))], .005, 'nab', 5, L=9)
        for k in range(n): a, b = P((k+.12)/n), P((k+.88)/n); c = ((a[0]+b[0])/2, y+.03*math.sin(k*2.3), min(a[2], b[2])-.25); m = ('ble', 'blc', 'rou')[k % 3]; G.add([a, b, c], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], m, L=9)
def escalier():
    for k in range(NM): y = EZ-k*PM; z = -k*HM; face_m('x', y, -1, -EL, EL, z-HM, z, 'gre'); nappe([[(x, q, z-HM) for x in np.linspace(-EL, EL, 5)] for q in (y-PM, y)], 'gre', vers=(0, 0, 1), L=9); bx(-EL, EL, y-.025, y+.045, z-.030, z+.006, 'laf', .008, .6); LOIN or [bx(-EL+.03, EL-.03, y-.012+q*.014, y-.006+q*.014, z+.005, z+.009, 'lai', .001, 9) for q in range(3)]
    zb = -NM*HM; yp = EZ-NM*PM; nappe([[(x, y, zb) for x in np.linspace(-EL, EL, 5)] for y in np.linspace(YA-.32, yp, 4)], 'gre', vers=(0, 0, 1), L=9)
    for s in S2: face_m('y', s*EL, -s, YA, EZ, zb, 0, 'cre'); bx(*sorted((s*(EL-.01), s*(EL+.10))), YA, EZ+.02, -.02, .018, 'laf', .008, .6); boite_m('y', s*EL, -s, YA, yp, 0, .02, zb, zb+.12, 'laf', .006, 1)
    # le garde-corps de fer forgé : poteau à boule de laiton, volutes en C, main courante de bois
    for s in S2:
        x = s*(EL-.04); prof = lambda y: 0 if y >= EZ else max(zb, -(EZ-y)/PM*HM); Y = [EZ+.9, EZ, yp, YA+.15]; m = lambda y, h: (x, y, prof(y)+h)
        for h, r in ((.10, .010), (.80, .010), (.14, .006), (.76, .006)): tube([m(y, h) for y in Y], r, 'fer', 6, L=9)
        nappe([[(x+a, y, prof(y)+.86+b) for y in Y] for a, b in ((-.03, 0), (-.035, .02), (-.02, .042), (.02, .042), (.035, .02), (.03, 0), (-.03, 0))], 'laf', L=.6); tube([m(y, .84) for y in Y], .012, 'fer', 6, L=9)
        lathe(x, Y[0], 0, [(.05, 0), (.055, .03), (.032, .06), (.026, .30), (.038, .34), (.026, .38), (.026, .84), (.044, .88), (.044, .92), (.02, .95)], 'fer', F3(16, 10, 7), L=9); boule(x, Y[0], 1.0, .058, 'lai', nu=F3(16, 10, 7), nv=F3(11, 7, 5))
        for a, b, n in ((Y[0], Y[1], 3), (Y[1], Y[2], 5), (Y[2], Y[3], 2)):
            for k in range(n):
                y0, y1 = a+(b-a)*k/n, a+(b-a)*(k+1)/n; ym = (y0+y1)/2; w = abs(y1-y0)/2; tube([m(y1, .10), m(y1, .84)], .009, 'fer', 6, L=9); q = lambda u, h: m(ym+u*w, h)
                for t in S2: lisr([q(t*.08, .45), q(t*.62, .52), q(t*.80, .62), q(t*.55, .72), q(t*.24, .68), q(t*.24, .60), q(t*.44, .59)], .0065, 'fer', 4, F3(3, 2, 1)); lisr([q(t*.08, .45), q(t*.62, .38), q(t*.80, .28), q(t*.55, .18), q(t*.24, .22), q(t*.24, .30), q(t*.44, .31)], .0065, 'fer', 4, F3(3, 2, 1))
                boule(*q(0, .45), .022, 'lai', nu=8, nv=5)
    # la porte double, rabattue ; le couloir et ses quatre marches
    hp, CW, C0, C1 = 2.5, .97, YA-.30, YA-2.9; [face_m('x', YA, 1, *sorted((s*.95, s*1.03)), zb, 1.65, 'cre') for s in S2]
    with G.at(0, YA, 0, rz=pi): [lz(*sorted((s*.93, s*1.07)), -.04, .30, zb, zb+hp+.02, 'plb', .010, .8) for s in S2]; lz(-1.07, 1.07, -.04, .30, zb+hp-.01, zb+hp+.15, 'plb', .010, .8); lz(-1.13, 1.13, -.065, 0, zb+hp+.15, zb+hp+.19, 'plb', .012, .8)
    for s in S2:
        face_m('y', s*CW, -s, C1, C0+.02, -1.53, zb+hp, 'cre'); prof = lambda y: max(-1.53, zb-max(0, (C0-y)/PM*HM)); Y = np.linspace(C1, C0, 14); nappe([[(s*(CW-.02*(j > 0)), y, prof(y)+h) for y in Y] for j, h in enumerate((1.02, 1.0, .94, .92))], 'laf', vers=(-s, 0, 0), L=9)
        tube([(s*(CW-.07), y, prof(y)+.82) for y in (C1+.2, C0-4*PM, C0-.1)], .020, 'laf', 8, L=.6); [tube([(s*CW, y, prof(y)+.78), (s*(CW-.07), y, prof(y)+.78), (s*(CW-.07), y, prof(y)+.81)], .008, 'lai', 6, L=9) for y in (C1+.4, C0-1.35, C0-.3)]
        with G.at(s*(.95-.05), YA-.32, zb, rz=0):   # le battant de chêne, contre le mur
            f = -s; bx(-.030, .030, -.92, 0, .01, hp-.03, 'la2', .005, .6); [(bx(*sorted((f*.030, f*.044)), -.80, -.12, z0, z1, 'la3', .010, 9), bx(*sorted((f*.040, f*.052)), -.73, -.19, z0+.07, z1-.07, 'la2', .012, 9)) for z0, z1 in ((.16, .92), (1.08, 2.32))]; bx(*sorted((f*.030, f*.036)), -.88, -.83, .92, 1.20, 'lai', .003, 9); lisr([(f*.034, -.855, 1.10), (f*.080, -.855, 1.10), (f*.085, -.80, 1.10), (f*.080, -.74, 1.095)], .009, 'lai', 6, 4)
    nappe([[(x, y, zb+hp) for x in np.linspace(-CW, CW, 4)] for y in np.linspace(C1, C0+.02, 6)], 'plb', vers=(0, 0, -1), L=9)
    for k in range(4): y = C0-k*PM; z = zb-k*HM; face_m('x', y, -1, -CW, CW, z-HM, z, 'gre'); nappe([[(x, q, z-HM) for x in np.linspace(-CW, CW, 5)] for q in (y-PM, y)], 'gre', vers=(0, 0, 1), L=9); bx(-CW, CW, y-.025, y+.045, z-.030, z+.006, 'laf', .008, .6)
    nappe([[(x, y, -1.53) for x in np.linspace(-CW, CW, 5)] for y in np.linspace(C1, C0-4*PM, 4)], 'gre', vers=(0, 0, 1), L=9); lathe(0, YA-1.5, zb+hp-.06, [(.13, 0), (.15, .02), (.15, .06)], 'lai', F3(24, 14, 9), L=9); lathe(0, YA-1.5, zb+hp-.15, [(0, 0), (.06, .01), (.11, .045), (.13, .095)], 'lampe', F3(24, 14, 9), L=9); LAMPES['b_inF'] += [(0, YA-1.5, zb+hp-.5)]
def cible(u, z):   # la cible de fléchettes : vingt secteurs, les doubles, les triples, le fil d'acier, les chiffres
    y = -.05; lathe_y0(u, 0, z, [(.40, 0), (.40, .02), (.385, .03), (0, .03)], 'la2'); lathe_y0(u, -.02, z, [(.275, 0), (.275, .028), (.268, .032), (0, .032)], 'nr'); NU = [20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5]; y = -.054; k = .213/.17
    for i, n in enumerate(NU):
        a0, a1 = (i-.5)*pi/10, (i+.5)*pi/10; A = np.linspace(a0, a1, F3(5, 3, 2))
        for r0, r1, m in ((.0159, .099, 0), (.099, .107, 1), (.107, .162, 0), (.162, .170, 1)): nappe([[(u+r*k*math.sin(a), y, z+r*k*math.cos(a)) for a in A] for r in (r0, r1)], (('nr', 'bva'), ('rou', 'vrd'))[m][i % 2], vers=(0, -1, 0), L=9)
        lettres(str(n), u+.236*math.sin((a0+a1)/2), y+.001, z+.236*math.cos((a0+a1)/2)-.013, .026, .002, 'blc', 'LiberationSans-Bold.ttf'); LOIN or tube([(u+.0159*k*math.sin(a0), y-.001, z+.0159*k*math.cos(a0)), (u+.172*k*math.sin(a0), y-.001, z+.172*k*math.cos(a0))], .0009, 'chr', 3, L=9)
    lathe_y0(u, y+.003, z, [(.0159*k, 0), (.0159*k, .004), (0, .004)], 'vrd'); lathe_y0(u, y, z, [(.0064*k, 0), (.0064*k, .003), (0, .003)], 'rou'); LOIN or [tube([(u+r*k*math.cos(t), y-.001, z+r*k*math.sin(t)) for t in np.linspace(0, 2*pi, 41)], .0009, 'chr', 3, L=9) for r in (.099, .107, .162, .170)]
    for dx, dy, a, m in ((.02, .125, .10, 'rou'), (-.09, -.02, -.14, 'rou'), (.012, .131, -.05, 'rou')): d = np.array((a, -1, -.12+a*.5)); d /= np.linalg.norm(d); P = np.array((u+dx, y, z+dy)); lathe_t(P, d, [(.0005, 0), (.0015, .03), (.0036, .034), (.0040, .075), (.0026, .08), (.0024, .12)], 'alu'); [G.add([P+d*.115, P+d*.155, P+d*.15+q*.020, P+d*.128+q*.016], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], m, L=9) for q in (np.array((1, 0, 0)), np.array((-1, 0, 0)), np.array((0, 0, 1)), np.array((0, 0, -1)))]
def cadre_s(u, z, w, h): profil([(u-w/2, z-h/2), (u+w/2, z-h/2), (u+w/2, z+h/2), (u-w/2, z+h/2)], [(.012, 0), (.012, .035), (-.01, .045), (-.05, .045), (-.07, .025), (-.085, .030), (-.09, 0)], 'aca', L=9); lz(u-w/2-.06, u+w/2+.06, -.012, 0, z-h/2-.06, z+h/2+.06, 'nr', .002)
def flipper():
    with G.at(4.85, -13.7, 0, rz=pi):   # face au joueur : -y ; la caisse rouge, la porte des pièces, la glace inclinée, le fronton
        f = .36; g = lambda y: 1.0+(y+.75)/1.5*.17; P = [(-.75, .62), (.75, .66), (.75, g(.75)), (-.75, g(-.75))]
        [nappe([[(s*f, y, z) for y, z in ((-.75, q0), (0, (q0+q1)/2), (.75, q1))] for q0, q1 in ((.62, .66), (g(-.75), g(.75)))], 'vro', vers=(s, 0, 0), L=9) for s in S2]; nappe([[(x, -.75, z) for x in (-f, 0, f)] for z in (.62, g(-.75))], 'vro', vers=(0, -1, 0), L=9); nappe([[(x, y, z) for x in (-f, f)] for y, z in P[:2]], 'nr', vers=(0, 0, -1), L=9); nappe([[(x, .75, z) for x in (-f, f)] for z in (.66, 1.17)], 'vr2', vers=(0, 1, 0), L=9)
        [nappe([[(s*(f-e), y, g(y)-h) for y in np.linspace(-.72, .56, 4)] for e, h in ((-.004, .03), (-.004, -.012), (.022, -.012), (.022, .10))], 'chr', L=9) for s in S2]; lz(-f-.004, f+.004, -.765, -.70, g(-.75)-.035, g(-.75)+.014, 'chr', .010); lz(-f+.02, f-.02, .545, .56, 1.03, 1.17, 'nr', .003); nappe([[(x, -.705, z) for x in (-f+.02, f-.02)] for z in (g(-.72)-.10, g(-.72))], 'nr', vers=(0, 1, 0), L=9)
        for a in S2:
            for b in S2: x, y = a*(f-.02), b*.70; nappe([[(x+a*(.012+u*.0), y+b*.012, z), (x+a*.012, y-b*.05, z)] for u, z in ((0, .03), (0, .80))], 'chr', double=True, L=9); nappe([[(x+a*.012, y+b*.012, z), (x-a*.05, y+b*.012, z)] for z in (.03, .80)], 'chr', double=True, L=9); lathe(x, y, 0, [(.028, 0), (.028, .010), (.010, .016), (.010, .05)], 'chr', F3(12, 8, 6), L=9); LOIN or [boule(x+a*.014, y-b*.02, z, .008, 'chr', nu=6, nv=4) for z in (.70, .77)]
        lz(-.15, .15, -.762, -.75, .66, .90, 'alu', .006); lz(-.13, .13, -.768, -.76, .68, .88, 'gri', .004); [(lz(s*.06-.035, s*.06+.035, -.776, -.766, .79, .86, 'nr', .005), lz(s*.06-.004, s*.06+.004, -.779, -.775, .805, .845, 'chr', .001), lz(s*.06-.025, s*.06+.025, -.776, -.766, .70, .75, 'nr', .004)) for s in S2]; lettres('1F', -.06, -.776, .765, .018, .002, 'lj', 'LiberationSans-Bold.ttf'); lettres('5F', .06, -.776, .765, .018, .002, 'lj', 'LiberationSans-Bold.ttf'); lathe_t((-.25, -.752, .84), (0, -1, 0), [(.020, 0), (.020, .010), (.014, .012), (.014, .018), (0, .019)], 'rou')
        lathe_t((f-.10, -.76, .92), (0, -1, 0), [(.020, 0), (.020, .010), (.010, .014), (.010, .07), (.018, .075), (.020, .09), (0, .095)], 'chr'); [lathe_t((s*(f+.004), -.62, .93), (s, 0, 0), [(.022, 0), (.022, .006), (.015, .008), (.015, .018), (0, .020)], 'blc' if s < 0 else 'blc') for s in S2]
        for s in S2:   # le décor au pochoir des flancs : le drakkar, les vagues, les entrelacs
            x = s*(f+.002); q = lambda y, z: (x, y, z); lisr([q(-.42, .84), q(-.36, .755), q(-.1, .72), q(.16, .735), q(.26, .80), q(.30, .93), q(.25, .985), q(.19, .965), q(.20, .93)], [.010, .014, .016, .015, .012, .010, .008, .006, .004], 'jau', 5, 7); tube([q(-.02, .73), q(-.02, 1.02)], .006, 'jau', 5, L=9); nappe([[(x+s*.003, -.02+u*.15*(1-.1*v), 1.0-.18*v) for u in np.linspace(-1, 1, 7)] for v in np.linspace(0, 1, 3)], 'bva', vers=(s, 0, 0), L=9); [nappe([[(x+s*.005, -.02+(u+w)*.15*(1-.1*v), 1.0-.18*v) for w in (0, .14)] for v in (0, .5, 1)], 'rou', vers=(s, 0, 0), L=9) for u in (-.86, -.43, 0, .43, .72)]; [lathe_t(q(yy, .765-.03*math.cos(yy*5)), (s, 0, 0), [(.024, 0), (.024, .004), (.008, .006), (0, .007)], ('vio', 'jau')[i % 2]) for i, yy in enumerate(np.linspace(-.27, .17, 7))]; [lisr([q(-.66+k*.13, .685), q(-.625+k*.13, .705), q(-.59+k*.13, .690), q(-.56+k*.13, .700)], .005, 'vio', 5, 4) for k in range(10)]; [lisr([q(yy, .74), q(yy+.06, .84), q(yy-.02, .90), q(yy+.05, .98), q(yy+.02, 1.03)], [.008, .010, .009, .007, .003], 'jau', 5, 5) for yy in (-.62, .52)]
        # le plateau : le rebord, les champignons, les cibles, les élastiques, les couloirs, les batteurs (le dessin du bois est peint à part)
        pf = lambda u, v, h=0: (u, -.70+v*.92, g(-.70+v*.92)-.085+h)
        for u, v in ((-.13, 1.02), (.10, 1.06), (-.01, .84)): x, y, z = pf(u, v); lathe(x, y, z, [(.030, 0), (.030, .018), (.040, .020), (.040, .024), (.026, .028), (.026, .034), (.048, .040), (.050, .046), (.034, .054), (.010, .058), (0, .058)], 'rou', F3(20, 12, 8), L=9); LOIN or [G.add([(x, y, z+.0605), (x+.048*math.cos(a), y+.048*math.sin(a), z+.0475), (x+.048*math.cos(a+.39), y+.048*math.sin(a+.39), z+.0475)], [np.array([[0, 1, 2]])], 'bva', L=9) for a in np.arange(8)*pi/4]
        for s in S2:
            E = [pf(s*.21, .42, .012), pf(s*.255, .44, .012), pf(s*.255, .27, .012), pf(s*.15, .205, .012), pf(s*.21, .42, .012)]; tube(E, .004, 'blc', 5, L=9); [lathe(*pf(a, b), [(.007, 0), (.007, .02), (.010, .022), (0, .026)], 'rou', 8, L=9) for a, b in ((s*.21, .42), (s*.255, .44), (s*.255, .27), (s*.15, .205))]; G.add([(a, b, c+.012) for a, b, c in E[:4]], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'vr2', L=9)
            a, b = np.array(pf(s*.115, .15, .014)), np.array(pf(s*.032, .10, .014)); tube([a, b], [.014, .008], 'bva', 8, L=9); boule(*a, .015, 'rou', nu=8, nv=5); tube([pf(s*.30, .58, .012), pf(s*.30, .20, .012), pf(s*.12, .10, .012)], .005, 'chr', 6, L=9); [lz(s*.19-.013+q*.032, s*.19+.013+q*.032, pf(0, .70)[1]-.004, pf(0, .70)[1]+.004, pf(0, .70)[2], pf(0, .70)[2]+.030, ('jau', 'blc', 'vio')[q+1], .002) for q in (-1, 0, 1)]
        [tube([pf(u, 1.20, .012), pf(u, 1.30, .012)], .005, 'blc', 6, L=9) for u in (-.18, -.09, 0, .09, .18)]; lisr([pf(-.30, 1.15, .012), pf(-.26, 1.32, .012), pf(0, 1.39, .012), pf(.24, 1.33, .012), pf(.315, 1.12, .012), pf(.315, .2, .012)], .004, 'chr', 6, 7); tube([pf(.285, .15, .012), pf(.285, 1.05, .012)], .004, 'chr', 6, L=9); boule(*pf(.302, .17, .011), .011, 'chr', nu=10, nv=7)
        # le fronton
        lz(-.25, .25, .58, .72, 1.12, 1.28, 'nr', .010); w = .37; [lz(*sorted((s*w, s*(w-.025))), .55, .75, 1.27, 1.95, 'vro', .006) for s in S2]; lz(-w, w, .55, .75, 1.27, 1.30, 'vro', .006); lz(-w, w, .55, .75, 1.92, 1.95, 'vro', .006); lz(-w+.02, w-.02, .60, .75, 1.29, 1.93, 'vr2', .004); profil([(-.345, 1.30), (.345, 1.30), (.345, 1.92), (-.345, 1.92)], [(0, -.56), (.0, -.545), (.012, -.545), (.014, -.58)], 'chr', L=9)
def murales():
    with G.at(0, YA, 0, rz=pi):
        cible(-2.4, 1.73); cadre_s(-2.4, 2.75, TB[0], TB[1]); cadre_s(-4.45, 2.75, TB[0], TB[1]); horloge_k(0, 2.32); plaque_f('BAR · JEUX', 0, 1.93, .62)
        with G.at(-1.58, 0, 1.78):   # l'affiche du bal
            nappe([[(u, -.006, z) for u in np.linspace(-.27, .27, 9)] for z in np.linspace(-.39, .39, 13)], 'aff', vers=(0, -1, 0), L=9); profil([(-.27, -.39), (.27, -.39), (.27, .39), (-.27, .39)], [(.01, 0), (.01, .012), (-.012, .018), (-.024, .010), (-.026, 0)], 'nr', L=9); [lz(-.25, .25, -.0075, -.006, *q, m, .0005) for q, m in (((.30, .37), 'ble'), ((.23, .30), 'blc'), ((.16, .23), 'rou'))]
            for t, z, h, m in (('GRAND BAL', .055, .062, 'nr'), ('DU 14 JUILLET', -.02, .044, 'rou'), ('1990', -.13, .088, 'ble'), ('CASERNE NOUVELLE-FRANCE', -.20, .023, 'nr'), ('ORCHESTRE · BUVETTE', -.25, .026, 'nr'), ('de 21 h à l\'aube', -.295, .026, 'rou'), ('ENTRÉE LIBRE', -.35, .034, 'nr')): lettres(t, 0, -.006, z, h, .0015, m, 'LiberationSans-Bold.ttf')
            LOIN or [lisr([(math.cos(a)*.02+u, -.009, .265+math.sin(a)*.02), (math.cos(a)*.055+u, -.009, .265+math.sin(a)*.055)], .0025, ('jau', 'rou', 'blc')[i % 3], 4, 2) for u in (-.13, .13) for i, a in enumerate(np.arange(12)*pi/6)]
    extincteur(5.25, -11.95, -PI2) if 0 else extincteur(-5.27, -7.8, PI2)
def plaque_f(t, x, z, w): lz(x-w/2, x+w/2, -.014, 0, z-.075, z+.075, 'lai', .006); profil([(x-w/2+.014, z-.061), (x+w/2-.014, z-.061), (x+w/2-.014, z+.061), (x-w/2+.014, z+.061)], [(0, .014), (.001, .017), (.005, .017), (.006, .014)], 'nr', L=9); lettres(t, x, -.014, z-.028, .058, .003, 'nr', 'LiberationSerif-Bold.ttf', 1.15)
TB = (1.4, .98)
def fetes():
    G.objet(N('b_inF')); LAMPES['b_inF'] = []; sol(); murs(); plafond(); bar(); scene_f(); dj(); plafond_feux(); fanions(); escalier(); flipper(); murales(); batterie(); claviers(); micro(); facettes(); vinyle()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; fetes()
mat('pav_', '#3a332c')
SANS_FOND = True
vus = set(); ajoute_ = G.add
def note(V, F, m, *a, **k): vus.add(m); return ajoute_(V, F, m, *a, **k)
G.add = note; tout(True); G.objs.clear(); LAMPES.clear(); tout(False); G.add = ajoute_
for m_ in [m for m in MAT if m not in vus]: del MAT[m_]
if __name__ == '__main__': finition('fetes', sols={n: None for n in G.objs}, r_l=.05, clair=.16)

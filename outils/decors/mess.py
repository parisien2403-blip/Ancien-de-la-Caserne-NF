# Le mess : la grande salle (lambris de chêne, poutres, hautes fenêtres, bar au comptoir de zinc), la cuisine et son escalier, la cuisine du bas et les toilettes, la courette ; tables, chaises, couverts et plats à part
#   python mess.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x du jeu, y = -z du jeu, le sol de la salle à 0
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/poste.py').read().split("\ndef tomettes(")[0])
for d in ('lathe_t(', 'chaise(', 'corbeille(', 'nappe_c('): _lire('poste.py', d, '\ndef ')
for n, c, k in (('gre', '#ffffff', dict(tex='gres', ech=1.6)), ('fai', '#ffffff', dict(tex='faience', ech=1.2)), ('plc', '#ecdcb4', dict(tex='platre', ech=2)), ('plb', '#f4f0e4', dict(tex='platre', ech=2)), ('laq', '#e6d8ae', dict(tex='platre', ech=2)), ('ch1', '#8a4f28', {}), ('ch2', '#754020', {}), ('ch3', '#9a5c31', {}), ('ch4', '#5a3018', {}), ('aca', '#5a2615', {}), ('ac2', '#74351c', {}), ('ac3', '#46190d', {}), ('zin', '#c3cacd', dict(tex='inox', ech=1.4)), ('ino', '#d5dadd', dict(tex='inox', ech=1.4)), ('in2', '#b2b8bd', dict(tex='inox', ech=1.4)), ('in3', '#eef1f3', dict(tex='inox', ech=1.4)), ('fon', '#232427', {}), ('cuv', '#b9703f', {}), ('lin', '#ece4d0', {}), ('omb', '#c9bea6', {}), ('om2', '#d8cfb9', {}), ('lib', '#c23a3a', {}), ('noy', '#8a5530', {}), ('no2', '#6e4024', {}), ('bvr', '#2c5a37', {}), ('bbr', '#5a3216', {}), ('bcl', '#cfdcd6', {}), ('bam', '#a35d1c', {}), ('bro', '#7a1d1f', {}), ('jau', '#e0b23c', {}), ('via', '#7a3d22', {}), ('fri', '#e2ab4a', {}), ('sal', '#6fa03c', {}), ('sa2', '#4f8a33', {}), ('tom', '#cf3a26', {}), ('pou', '#c9853c', {}), ('pur', '#efd98c', {}), ('car', '#dd7428', {}), ('oeu', '#f2c63d', {}), ('mie', '#d79a50', {}), ('mi2', '#b87434', {}), ('jbe', '#d9c78e', dict(tex='platre', ech=2)), ('mar', '#6a3d25', {}), ('ma2', '#532d1a', {}), ('ctn', '#b18d5e', {}), ('ct2', '#9b7849', {}), ('pba', '#8b9096', {}), ('pbb', '#c39a33', {}), ('pbc', '#a93a2e', {}), ('pbd', '#3a6ea8', {}), ('blr', '#2d4d80', {}), ('mrj', '#efe9da', {}), ('lai', '#d9a93f', dict(tex='inox', ech=1.4)), ('cuv', '#c9743c', dict(tex='inox', ech=1.4))): mat(n, c, **k)
HT = H = 5.2; YB = -3.2; PI2 = pi/2
def face_m(d, c, s, u0, u1, z0, z1, m, e=0, L=.6):   # un pan de mur plan ; d = 'x' : il court en x à y = c ; s : le côté visible
    if u1-u0 < .005 or z1-z0 < .005: return
    pas = lambda a, b: np.unique(np.round(np.r_[np.linspace(a, b, max(2, int((b-a)/L)+2)), [q for q in (a+.05, a+.14, b-.14, b-.05) if a < q < b]], 4)); U = pas(u0, u1); Z = pas(z0, z1); nappe([[(u, c+s*e, z) if d == 'x' else (c+s*e, u, z) for u in U] for z in Z], m, vers=(0, s, 0) if d == 'x' else (s, 0, 0), L=9)
def boite_m(d, c, s, u0, u1, e0, e1, z0, z1, m, b=.004, L=9): v0, v1 = sorted((c+s*e0, c+s*e1)); bx(*((u0, u1, v0, v1) if d == 'x' else (v0, v1, u0, u1)), z0, z1, m, b, L)
def lambris(d, c, s, a, b, h=1.15):   # le lambris de chêne : montants, traverses, panneaux à table saillante, plinthe, cimaise à doucine
    n = max(1, round((b-a)/.62)); w = (b-a)/n; B = lambda *q, **k: boite_m(d, c, s, *q, **k)
    B(a, b, 0, .012, 0, h, 'ch2', b=.001, L=.6); B(a, b, 0, .045, 0, .15, 'ch4', b=.010, L=1.2); B(a, b, 0, .034, .15, .19, 'ch2', b=.010, L=1.2); B(a, b, .0, .030, h-.13, h-.03, 'ch1', b=.004, L=1.2); B(a, b, 0, .065, h-.03, h+.012, 'ch4', b=.012, L=1.2); B(a, b, 0, .040, h-.055, h-.03, 'ch4', b=.010, L=1.2); B(a, b, .0, .030, .19, .27, 'ch1', b=.004, L=1.2)
    for k in range(n+1): u = a+k*w; B(max(a, u-.045), min(b, u+.045), 0, .030, .27, h-.13, 'ch1', b=.004)
    for k in range(n): u0, u1 = a+k*w+.045, a+(k+1)*w-.045; (u1-u0 > .12) and (B(u0+.012, u1-.012, 0, .020, .285, h-.145, 'ch3', b=.008), LOIN or B(u0+.055, u1-.055, 0, .028, .335, h-.195, ('ch1', 'ch3', 'ch1')[k % 3], b=.008))
def mur_l(d, c, s, a, b, trous=(), h=HT, m='plc', lam=True):   # l'enduit, le lambris, percés de trous (u0, u1, bas, haut)
    cs = [a]+[q for t in sorted(trous) for q in t[:2]]+[b]
    for u0, u1 in zip(cs[::2], cs[1::2]): face_m(d, c, s, u0, u1, 1.10 if lam else 0, h, m); lam and u1-u0 > .02 and lambris(d, c, s, u0, u1)
    for u0, u1, z0, z1 in trous: face_m(d, c, s, u0, u1, z1, h, m); z0 > 0 and (face_m(d, c, s, u0, u1, 0, z0, m))
def encadr(d, c, s, u0, u1, z0, z1, l=.09, e=.03, m='ch4', seuil=False): [boite_m(d, c, s, *sorted((q, q+w*l)), 0, e+.018, z0, z1+l, m, .010) for q, w in ((u0, -1), (u1, 1))]; boite_m(d, c, s, u0-l, u1+l, 0, e+.018, z1, z1+l, m, .010); boite_m(d, c, s, u0-l-.03, u1+l+.03, 0, e+.045, z1+l, z1+l+.035, m, .012)
def ebras(d, c0, c1, u0, u1, z0, z1, m='ch4', bas=False):   # l'épaisseur d'une ouverture
    v0, v1 = sorted((c0, c1)); q = lambda a, b, y0, y1: bx(*((a, b, v0, v1) if d == 'x' else (v0, v1, a, b)), y0, y1, m, .003, .8); q(u0-.02, u0+.012, z0, z1); q(u1-.012, u1+.02, z0, z1); q(u0, u1, z1-.012, z1+.02); bas and q(u0, u1, z0-.02, z0+.012)
def corniche_p(x0, x1, y0, y1, z, k=1):   # la corniche de plâtre à modillons
    P = [(0, -.30), (.02, -.29), (.03, -.24), (.07, -.21), (.08, -.17), (.17, -.13), (.20, -.07), (.24, -.05), (.25, 0)]
    for d, c, s, a, b in (('x', y1, -1, x0, x1), ('x', y0, 1, x0, x1), ('y', x0, 1, y0, y1), ('y', x1, -1, y0, y1)):
        U = np.linspace(a, b, max(2, int((b-a)/.8))); nappe([[(u, c+s*e*k, z+h*k) if d == 'x' else (c+s*e*k, u, z+h*k) for u in U] for e, h in P], 'plb', vers=((0, s, -.4) if d == 'x' else (s, 0, -.4)), L=9)
        LOIN or [boite_m(d, c, s, u-.045, u+.045, .06*k, .165*k, z-.165*k, z-.115*k, 'plb', .008) for u in np.arange(a+.3, b-.2, .34)]
def suspension(n, x, y, z=HT, l=1.04, r=.24):   # la rosace, la tige, la griffe de laiton, le globe d'opaline
    lathe(x, y, z-.05, [(.05, .0), (.07, -.004), (.16, .008), (.23, .024), (.30, .022), (.34, .036), (.36, .05)], 'plb', F3(32, 18, 10), L=9); lathe(x, y, z-.10, [(.012, -.03), (.03, 0), (.06, .03), (.07, .06)], 'lai', F3(16, 10, 7), L=9); tube([(x, y, z-.08), (x, y, z-l+.06)], .010, 'lai', 7, L=9); lathe(x, y, z-l-.035, [(.150, -.03), (.155, 0), (.12, .035), (.05, .06), (.02, .10)], 'lai', F3(22, 13, 8), L=9)
    A = np.linspace(0, 1, F3(13, 8, 6)); lathe(x, y, z-l-.25, [(r*math.sin(pi*(.86*a)), -r*math.cos(pi*.86*a)) for a in A], 'lampe', F3(30, 18, 11), L=9); LAMPES[n] = LAMPES.get(n, [])+[(x, y, z-l-.62)]
# ---------- la grande salle ----------
def fenetre_h(yc):   # la haute fenêtre à petits carreaux : dormant, deux battants, imposte, espagnolette, tablette ; le radiateur entre deux
    c, w, z0, z1 = 6.0, .95, .55, 5.0; zi = 3.7
    [bx(c-.02, c+.28, *sorted((yc+s*w, yc+s*(w+.02))), z0, z1, 'plb', .003, .6) for s in S2]; bx(c-.02, c+.28, yc-w, yc+w, z1, z1+.02, 'plb', .003, .6); bx(c-.14, c+.28, yc-w-.10, yc+w+.10, z0-.05, z0, 'ch4', .014, 9)
    encadr('y', c, -1, yc-w, yc+w, z0, z1, .10, .02, 'plb'); X = c+.06
    for q in ((yc-w, yc-w+.06, z0, z1), (yc+w-.06, yc+w, z0, z1), (yc-w, yc+w, z0, z0+.10), (yc-w, yc+w, z1-.06, z1), (yc-w, yc+w, zi-.05, zi+.05), (yc-.06, yc+.06, z0, zi)): bx(X, X+.06, *q, 'mrj', .006, 9)
    for s in S2:
        for k in (1, 2): y = yc+s*(.06+k*(w-.12)/3); bx(X+.012, X+.048, y-.011, y+.011, z0+.1, zi-.05, 'mrj', .003, 9)
    [bx(X+.012, X+.048, yc-w+.06, yc+w-.06, z-.011, z+.011, 'mrj', .003, 9) for z in np.linspace(z0+.1, zi-.05, 6)[1:-1]]; [bx(X+.012, X+.048, y-.011, y+.011, zi+.05, z1-.06, 'mrj', .003, 9) for y in np.linspace(yc-w+.06, yc+w-.06, 7)[1:-1]]; bx(X+.012, X+.048, yc-w+.06, yc+w-.06, 4.34, 4.362, 'mrj', .003, 9)
    tube([(X-.012, yc, z0+.12), (X-.012, yc, zi-.06)], .009, 'lai', 7, L=9); [boule(X-.012, yc, z, .018, 'lai', nu=8, nv=5) for z in (z0+.12, 1.45, 2.4, zi-.07)]; lisr([(X-.012, yc, 1.75), (X-.05, yc, 1.75), (X-.06, yc-.03, 1.70), (X-.055, yc-.06, 1.62)], .008, 'lai', 6, 4); boule(X-.055, yc-.062, 1.61, .015, 'lai', nu=7, nv=5)
def salle():
    n = 'b_meS'; G.objet(N(n)); PF = 24/7; Yf = [-(-12+(i+.5)*PF) for i in range(7)]
    nappe([[(x, y, 0) for x in np.linspace(-10, 6, 27)] for y in np.linspace(-12, 12, 41)], 'gre', vers=(0, 0, 1), L=9); nappe([[(x, y, HT-.01) for x in np.linspace(-10, 6, 27)] for y in np.linspace(-12, 12, 41)], 'plb', vers=(0, 0, -1), L=9)
    mur_l('y', -10, 1, -12, 12); mur_l('x', 12, -1, -10, 6); mur_l('x', -12, 1, -10, 6, [(-9.6, -8.0, 0, 2.6), (-1.05, 1.05, 0, 2.75)]); mur_l('y', 6, -1, -12, 12, [(y-.95, y+.95, .55, 5.0) for y in Yf]); [fenetre_h(y) for y in Yf]
    encadr('x', -12, 1, -9.6, -8.0, 0, 2.6); ebras('x', -12, -12.3, -9.6, -8.0, 0, 2.6); encadr('x', -12, 1, -1.05, 1.05, 0, 2.75); nappe([[(x, y, .003) for x in (-9.6, -8.0)] for y in (-12.3, -12)], 'gre', vers=(0, 0, 1), L=9)
    for y in (-6, 0, 6):   # les poutres et leurs consoles, les pilastres
        bx(-10, 6, y-.20, y+.20, HT-.36, HT, 'plb', .02, .7); [bx(-10, 6, *sorted((y+s*.18, y+s*.235)), HT-.10, HT, 'plb', .018, .9) for s in S2]; bx(-10, 6, y-.13, y+.13, HT-.385, HT-.35, 'plb', .012, .9)
        for x, s in ((-10, 1), (6, -1)): profil_k(x, y, s); boite_m('y', x, s, y-.20, y+.20, 0, .07, 1.16, HT-.90, 'plc', .010, .7); boite_m('y', x, s, y-.13, y+.13, .06, .085, 1.35, HT-1.1, 'plb', .010, .7); boite_m('y', x, s, y-.24, y+.24, 0, .10, 1.16, 1.26, 'plb', .012)
    corniche_p(-10, 6, -12, 12, HT)
    for d, c, s, L_ in (('y', -10, 1, [(y0+.35, y0+5.25) for y0 in (-11.75, -5.6, .4, 6.4)]), ('x', 12, -1, [(-9.6, -4.6), (-4.3, .3), (.6, 5.6)])):   # les grands cadres moulurés de plâtre
        for a, b in L_:
            for e, l, q in ((.018, .05, 0), (.010, .018, .075)): z0, z1 = 1.42+q, 4.55-q; [boite_m(d, c, s, *sorted((u, u+w*l)), 0, e, z0, z1, 'plb', .006, .9) for u, w in ((a+q, 1), (b-q, -1))]; [boite_m(d, c, s, a+q, b-q, 0, e, *sorted((z, z+w*l)), 'plb', .006, .9) for z, w in ((z0, 1), (z1, -1))]
    for a, b in zip(Yf[1:], Yf[:-1]): radiateur(5.98, (a+b)/2+(.0 if min(abs((a+b)/2-q) for q in (-6, 0, 6)) > .5 else .45), -PI2, 14)
    # les cloisons basses, crème et lambris, leur chapeau de chêne ; le passage et la lucarne
    ZC = -(12-PF); XC, e = 2.2, .15; HC = 3.0; ouv = [(-11.5, -10.5, 0, 2.35), (-10.0, -8.9, 1.2, 2.2)]
    for s in S2: mur_l('y', XC+s*e, s, -12, ZC+(.15 if s < 0 else -.15), ouv, HC); mur_l('y', -XC+s*e, s, -12, ZC+.15, (), HC); mur_l('x', ZC+s*e, s, XC+(.15 if s < 0 else -.15), 6, (), HC); [encadr('y', XC+s*e, s, *q, .08) for q in ouv]; lambris('y', XC+s*e, s, -10.0, -8.9, 1.12)
    [ebras('y', XC-e, XC+e, *q, bas=q[2] > 0) for q in ouv]; bx(XC-.24, XC+.24, -10.05, -8.85, 1.13, 1.215, 'ch4', .010, 9); face_m('x', ZC+.15, 1, -XC-e, -XC+e, 0, HC, 'plc')
    for q in ((XC-.2, XC+.2, -12, ZC+.2), (-XC-.2, -XC+.2, -12, ZC+.2), (XC-.2, 6, ZC-.2, ZC+.2)): bx(*q, HC, HC+.05, 'ch4', .014, .9)
    for x in (-7.4, -2.6, 2.6): [suspension(n, x, -(-12+3+k*6)) for k in range(4)]
    # la double porte ouverte, son sas ; dehors, la clarté du jour dans les vitres dépolies
    for s in S2:
        with G.at(s*1.0, -12.02, 0, rz=pi-s*1.4): battant(s)
    [bx(*sorted((s*1.05, s*1.10)), -13.25, -12, 0, 2.75, 'plc', .003, .6) for s in S2]; bx(-1.1, 1.1, -13.25, -12, 2.75, 2.80, 'plb', .003, .6); nappe([[(x, y, .002) for x in np.linspace(-1.05, 1.05, 5)] for y in np.linspace(-13.25, -12, 4)], 'gre', vers=(0, 0, 1), L=9); bx(-.75, .75, -12.95, -12.25, .002, .020, 'cord', .006, 9); [bx(-.70+k*.1, -.67+k*.1, -12.93, -12.27, .018, .024, 'cui', .002, 9) for k in range(15)]
    for q in ((-1.05, -.97, 0, 2.75), (.97, 1.05, 0, 2.75), (-.06, .06, 0, 2.75), (-1.05, 1.05, 2.66, 2.75), (-1.05, 1.05, 0, .55), (-1.05, 1.05, 1.28, 1.34), (-1.05, 1.05, 1.98, 2.04)): bx(q[0], q[1], -13.22, -13.14, q[2], q[3], 'ch2', .008, 9)
    [bx(x-.012, x+.012, -13.20, -13.15, .55, 2.66, 'ch2', .004, 9) for x in (-.52, .52)]; [tube([(s*.12, -13.13, .95), (s*.12, -13.08, .95), (s*.12, -13.08, 1.20), (s*.12, -13.13, 1.20)], .012, 'lai', 7, L=9) for s in S2]
    bar(); [extincteur(*q) for q in ((-2.35-.02, -10.6, PI2+pi/2*0+pi/2*0),)] if 0 else None; inter(1.35, -12, pi); extincteur(-1.5, -12, pi)
def profil_k(x, y, s): pts = [(0, HT-.36), (.55, HT-.36), (.52, HT-.42), (.30, HT-.50), (.20, HT-.62), (.10, HT-.80), (0, HT-.86)]; G.add([(x+s*a, y+q*.15, z) for q in S2 for a, z in pts], [np.array([list(range(7))])[:, ::-s], np.array([list(range(13, 6, -1))])[:, ::-s], np.array([[i, 7+i, 7+(i+1) % 7, (i+1) % 7] for i in range(7)])[:, ::-s]], 'plb', L=9, ang=35)
def battant(s):   # un battant de la porte, ses panneaux, la poignée de laiton, la plaque de propreté
    a, b = sorted((0, -s*.95)); a, b = (0, .95) if s > 0 else (-.95, 0); bx(a, b, -.055, 0, .01, 2.71, 'ch2', .006, .8)
    for yy, q in ((-.055, -1), (0, 1)):
        for z0, z1 in ((.12, 1.05), (1.22, 2.60)): cadre_b(a+.10, b-.10, z0, z1, yy, q)
        c = a+.06 if s < 0 else b-.06; bx(c-.035, c+.035, *sorted((yy, yy+q*.004)), 1.0, 1.32, 'lai', .002, 9); tube([(c, yy, 1.10), (c, yy+q*.05, 1.10), (c, yy+q*.05, 1.24), (c, yy, 1.24)], .010, 'lai', 7, L=9)
def cadre_b(a, b, z0, z1, y, q, m='ch1', m2='ch3'): bx(a, b, *sorted((y, y+q*.010)), z0, z1, m, .006, 9); bx(a+.05, b-.05, *sorted((y, y+q*.018)), z0+.05, z1-.05, m2, .010, 9); bx(a+.10, b-.10, *sorted((y, y+q*.024)), z0+.10, z1-.10, m, .010, 9)
BT = [('bvr', .038, .30, 0), ('bbr', .040, .29, 1), ('bcl', .037, .31, 2), ('bam', .042, .27, 1), ('bvr', .036, .32, 3), ('bcl', .040, .26, 0), ('bro', .038, .30, 2)]
def bouteille(x, y, z, k, ):
    m, r, h, q = BT[k % 7]; hc = h*(.60, .52, .66, .56)[q]; lathe(x, y, z, [(r*.9, 0), (r, .012), (r, hc), (r*.75, hc+.035), (.014, hc+.075), (.013, h-.03), (.016, h-.028), (.016, h), (0, h+.002)], m, F3(12, 8, 6), L=9); lathe(x, y, z+h-.045, [(.0165, 0), (.0165, .045), (0, .047)], ('jau', 'lib', 'bla', 'noi')[(k*3) % 4], F3(9, 7, 6), L=9)
    if not LOIN: T = np.linspace(-1.15, 1.15, 6)-PI2; nappe([[(x+(r+.0012)*math.cos(t), y+(r+.0012)*math.sin(t), zz) for t in T] for zz in (z+hc*.30, z+hc*.80)], ('rep', 'pa2', 'pap')[k % 3], vers=(0, -1, 0), L=9); nappe([[(x+(r+.002)*math.cos(t), y+(r+.002)*math.sin(t), zz) for t in T] for zz in (z+hc*.52, z+hc*.62)], ('lib', 'ble', 'noi', 'vlp')[(k*5) % 4], vers=(0, -1, 0), L=9)
def bar():
    B0, B1 = -2.35, -5.8; c, L_, y = (B0+B1)/2, B0-B1, -(12-24/7+.1); w = L_/2
    with G.at(c, y, 0, rz=pi):   # le comptoir : la façade d'acajou regarde la salle
        bx(-w, w, -.23, .25, .10, 1.03, 'aca', .006, .5); bx(-w, w, -.20, .25, 0, .12, 'ac3', .006, .8); bx(-w-.02, w+.02, -.275, .27, .95, 1.03, 'ac2', .016, .8); nd = 6; dw = L_/nd
        for k in range(nd): u = -w+(k+.5)*dw; bx(u-dw/2+.07, u+dw/2-.07, -.245, -.22, .20, .88, 'ac2', .008, 9); bx(u-dw/2+.12, u+dw/2-.12, -.256, -.24, .25, .83, 'ac3', .010, 9); bx(u-dw/2+.16, u+dw/2-.16, -.262, -.25, .29, .79, 'aca', .012, 9)
        for k in range(nd+1): u = min(w-.035, max(-w+.035, -w+k*dw)); bx(u-.035, u+.035, -.262, -.22, .12, .95, 'aca', .008, 9); LOIN or [bx(u-.020+q*.016, u-.012+q*.016, -.268, -.258, .24, .84, 'ac2', .003, 9) for q in range(3)]; volute_c(u)
        nappe([[(x, yy, z) for x in np.linspace(-w-.05, w+.05, 9)] for yy, z in ((.31, 1.03), (.31, 1.085), (-.26, 1.085), (-.325, 1.080), (-.345, 1.055), (-.325, 1.030), (-.27, 1.03))], 'zin', L=9); [bx(*sorted((s*(w+.05), s*(w+.035))), -.325, .31, 1.03, 1.085, 'zin', .004, 9) for s in S2]; bx(-w-.04, w+.04, .27, .31, 1.07, 1.12, 'zin', .012, 9)
        tube([(-w+.05, -.38, .20), (w-.05, -.38, .20)], .022, 'lai', F3(10, 7, 5), L=.6); [(tube([(u, -.38, .20), (u, -.22, .23)], .012, 'lai', 7, L=9), lathe_t((u, -.225, .23), (0, -1, 0), [(.035, 0), (.030, .012), (.014, .016)], 'lai')) for u in np.linspace(-w+.25, w-.25, 5)]
        # sur le zinc : la colonne à bière, les soucoupes, les tasses, le présentoir à œufs durs, le cendrier
        lathe(-.55, .10, 1.085, [(.10, 0), (.10, .02), (.05, .035), (.045, .30), (.075, .33), (.075, .40), (.045, .43), (.02, .47), (0, .475)], 'lai', F3(20, 12, 8), L=9); [(tube([(-.55+q*.06, .05, 1.45), (-.55+q*.06, -.03, 1.44), (-.55+q*.06, -.04, 1.37)], .009, 'lai', 7, L=9), tube([(-.55+q*.06, .04, 1.46), (-.55+q*.06, .0, 1.56)], .012, ('aca', 'noi')[q > 0], 7, L=9)) for q in S2]; bx(-.72, -.38, -.18, .0, 1.085, 1.10, 'in3', .004, 9)
        for q in range(4): soucoupe(.35+q*.16, .04+.05*(q % 2), 1.085, 1+(q == 3)*4)
        lathe(1.05, .05, 1.085, [(.07, 0), (.07, .008), (.008, .014), (.008, .20)], 'aci', 14, L=9); [tube([(1.05+r*math.cos(a), .05+r*math.sin(a), z) for a in np.linspace(0, 2*pi, 17)], .003, 'aci', 4, L=9) for r, z in ((.07, 1.17), (.045, 1.25))]; [boule(1.05+.055*math.cos(a), .05+.055*math.sin(a), 1.185, .021, 'pap', (1, 1, 1.3), 8, 6) for a in np.arange(7)*2*pi/7]; [boule(1.05+.03*math.cos(a), .05+.03*math.sin(a), 1.265, .021, 'pap', (1, 1, 1.3), 8, 6) for a in np.arange(4)*PI2]
        lathe(-1.25, -.02, 1.085, [(.055, 0), (.07, .025), (.055, .022), (.045, .008), (0, .008)], 'jau', F3(18, 11, 7), L=9)
        for k in range(4): tabouret(-w+.6+(3-k)*(L_-1.2)/3, -.75)
    # derrière : le meuble du bar, la glace, les étagères de bouteilles, le percolateur, la caisse
    with G.at(-4.9, -11.98, 0, rz=pi):
        w = 2.35; bx(-w, w, -.42, 0, 0, .92, 'aca', .006, .5); bx(-w-.03, w+.03, -.45, 0, .92, .96, 'zin', .012, .7); nd = 6; dw = 2*w/nd
        for k in range(nd): u = -w+(k+.5)*dw; cadre_b(u-dw/2+.03, u+dw/2-.03, .12, .88, -.42, -1, 'ac2', 'ac3'); boule(u+(dw/2-.07)*(1 if k % 2 == 0 else -1), -.455, .55, .014, 'lai', nu=8, nv=6)
        nappe([[(x, -.012, z) for x in np.linspace(-w+.1, w-.1, 12)] for z in np.linspace(1.0, 2.35, 5)], 'miroir', vers=(0, -1, 0), L=9)
        for u in (-w+.05, -w/3, w/3, w-.05): bx(u-.05, u+.05, -.07, 0, .96, 2.40, 'aca', .008, 9); LOIN or [bx(u-.028+q*.022, u-.016+q*.022, -.077, -.065, 1.04, 2.30, 'ac2', .003, 9) for q in range(3)]
        bx(-w-.05, w+.05, -.14, 0, 2.40, 2.52, 'aca', .012, .8); bx(-w-.09, w+.09, -.20, 0, 2.52, 2.57, 'ac2', .016, .8); lettres('BAR DU MESS', 0, -.142, 2.425, .075, .006, 'lai', 'LiberationSerif-Bold.ttf', 1.35)
        for z in (1.52, 1.95): bx(-w+.1, w-.1, -.20, -.02, z, z+.022, 'ac2', .006, .8); [bouteille(-w+.17+k*.097, -.12, z+.022, k*3+(z > 1.6)*2) for k in range(int((2*w-.3)/.097))] if z > 1.6 else [bouteille(-w+.17+k*.097, -.12, z+.022, k*2) if k*.097 < 1.35 or k*.097 > 3.1 else verre_s(-w+.17+k*.097, -.11, z+.022) for k in range(int((2*w-.3)/.097))]
        percolateur(0, -.22, .96); caisse(1.75, -.22, .96); [pile_t(-1.75+k*.13, -.20, .96, 3+k % 2) for k in range(4)]; [soucoupe(-1.0+q*.0, -.2, .96+q*.0, 6) for q in (0,)]
def volute_c(u): lisr([(u, -.262, .95), (u, -.30, .94), (u, -.31, .90), (u, -.285, .875), (u, -.268, .89)], .013, 'ac2', 6, 4)
def soucoupe(x, y, z, n):
    for q in range(n): lathe(x, y, z+q*.010, [(.035, 0), (.062, .010), (.064, .012), (.034, .005), (0, .005)], 'por', F3(18, 11, 7), L=9)
    if n == 1: lathe(x, y, z+.007, [(.020, 0), (.034, .020), (.037, .048), (.034, .048), (.030, .020), (0, .016)], 'por', F3(16, 10, 7), L=9); lathe(x, y, z+.007, [(.0345, .040), (0, .0402)], 'cui', 12, L=9); lisr([(x+.034, y, z+.045), (x+.055, y, z+.043), (x+.055, y, z+.025), (x+.032, y, z+.022)], .0035, 'por', 5, 3)
def pile_t(x, y, z, n): [lathe(x, y, z+q*.036, [(.022, 0), (.036, .022), (.038, .050), (.035, .050), (0, .046)], 'por', F3(14, 9, 7), L=9) for q in range(n)]
def verre_s(x, y, z): lathe(x, y, z, [(.026, 0), (.026, .004), (.005, .010), (.004, .06), (.022, .075), (.032, .11), (.028, .15), (.027, .15), (.030, .11), (0, .07)], 'bcl', F3(12, 8, 6), L=9)
def percolateur(x, y, z):   # la machine à café chromée, sa galerie de tasses, les deux groupes
    bx(x-.36, x+.36, y-.18, y+.18, z+.02, z+.09, 'in2', .008, 9); [lathe(x+a*.30, y+b*.14, z, [(.018, 0), (.018, .03)], 'acn', 8, L=9) for a in S2 for b in S2]; bx(x-.36, x+.36, y+.02, y+.18, z+.09, z+.34, 'ino', .010, 9); lathe_ax((x, y+.0, z+.40), (1, 0, 0), .125, .70, 'in3'); [lathe_ax((x+s*.355, y, z+.40), (1, 0, 0), .135, .02, 'lai') for s in S2]
    for s in S2: lathe(x+s*.17, y-.10, z+.24, [(.034, 0), (.040, .01), (.040, .05), (.045, .055), (.045, .09)], 'aci', F3(14, 9, 7), L=9); tube([(x+s*.17, y-.13, z+.262), (x+s*.17, y-.26, z+.255)], .011, 'noi', 7, L=9); [tube([(x+s*.17+q*.012, y-.10, z+.24), (x+s*.17+q*.016, y-.10, z+.215)], .005, 'aci', 5, L=9) for q in S2]
    [lathe_y0(x+q*.09, y-.124, z+.41, [(.036, 0), (.036, .010), (.030, .012), (0, .012)], ('lai', 'ivo')[abs(q) == 0]) for q in (-1, 0, 1)]; tube([(x+.33, y-.12, z+.36), (x+.35, y-.17, z+.30), (x+.34, y-.18, z+.14)], .006, 'aci', 6, L=9); [tube([(x-.32, y+q, z+.56), (x+.32, y+q, z+.56)], .005, 'lai', 5, L=9) for q in (-.10, .10)]; [tube([(x+a*.32, y+q, z+.50), (x+a*.32, y+q, z+.56)], .005, 'lai', 5, L=9) for q in (-.10, .10) for a in (-1, 0, 1)]; [pile_t(x-.27+q*.09, y+(.04 if q % 2 else -.04), z+.52, 1) for q in range(7)]; bx(x-.33, x+.33, y-.11, y+.11, z+.51, z+.52, 'ino', .003, 9)
def caisse(x, y, z):   # la caisse enregistreuse
    bx(x-.19, x+.19, y-.20, y+.16, z, z+.10, 'ac3', .008, 9); bx(x-.17, x+.17, y-.206, y-.19, z+.015, z+.085, 'aca', .006, 9); boule(x, y-.212, z+.05, .010, 'lai', nu=7, nv=5); nappe([[(x+q*.18, yy, zz) for q in S2] for yy, zz in ((y-.17, z+.10), (y-.16, z+.16), (y+.02, z+.27), (y+.02, z+.40), (y+.14, z+.40), (y+.14, z+.10))], 'ecr', L=9); [G.add([(x+q*.18, yy, zz) for yy, zz in ((y-.17, z+.10), (y-.16, z+.16), (y+.02, z+.27), (y+.02, z+.40), (y+.14, z+.40), (y+.14, z+.10))], [np.array([[0, 1, 2, 3, 4, 5]])], 'ecr', L=9) for q in S2]
    [boule(x-.13+c*.037, y-.135+r*.034, z+.182+r*.021, .011, ('ivo', 'ivo', 'rou')[(c == 7)*2], (1, 1, .6), 7, 4) for r in range(5) for c in range(8)]; bx(x-.13, x+.13, y+.008, y+.018, z+.31, z+.37, 'vlp', .002, 9); lettres('12,50 F', x, y+.007, z+.322, .034, .002, 'bla', 'LiberationSans-Bold.ttf')
def tabouret(x, y):
    lathe(x, y, 0, [(.20, 0), (.205, .012), (.19, .026), (.05, .045), (.028, .06), (.026, .56), (.05, .575)], 'in3', F3(26, 15, 9), L=9); tube([(x+.15*math.cos(a), y+.15*math.sin(a), .25) for a in np.linspace(0, 2*pi, F3(22, 13, 8))], .010, 'in3', 6, L=9); [tube([(x, y, .25), (x+.15*math.cos(a), y+.15*math.sin(a), .25)], .007, 'in3', 5, L=9) for a in np.arange(3)*2*pi/3]
    lathe(x, y, .575, [(.18, 0), (.195, .015), (.198, .03), (.195, .045)], 'in3', F3(26, 15, 9), L=9); lathe(x, y, .60, [(.188, 0), (.205, .02), (.205, .045), (.17, .070), (.02, .078), (0, .070)], 'bro', F3(26, 15, 9), L=9); boule(x, y, .674, .012, 'bro', nu=8, nv=5)
# ---------- les meubles d'inox ----------
def casserole(x, y, z, r, h, a=0, m='ino', couv=False):
    lathe(x, y, z, [(r*.94, 0), (r, .012), (r, h), (r+.006, h+.004), (r-.004, h), (r-.006, .012), (0, .010)], m, F3(22, 13, 8), L=9); tube([(x+r*math.cos(a), y+r*math.sin(a), z+h*.75), (x+(r+.18)*math.cos(a), y+(r+.18)*math.sin(a), z+h*.85)], .009, m if r > .1 else 'acn', 6, L=9)
    if couv: lathe(x, y, z+h, [(r+.004, 0), (r+.004, .008), (r*.6, .022), (.02, .026), (.02, .042), (0, .046)], m, F3(22, 13, 8), L=9)
def marmite(x, y, z, r, h, m='ino'):
    lathe(x, y, z, [(r*.95, 0), (r, .015), (r, h), (r+.008, h+.004), (r+.008, h+.014), (r*.55, h+.032), (.024, h+.036), (.012, h+.045), (.026, h+.060), (0, h+.066)], m, F3(24, 14, 8), L=9); [lisr([(x+s*r, y-.04, z+h*.8), (x+s*(r+.035), y-.03, z+h*.8), (x+s*(r+.035), y+.03, z+h*.8), (x+s*r, y+.04, z+h*.8)], .007, m, 6, 4) for s in S2]
def assiettes(x, y, z, n, r=.125): [lathe(x, y, z+q*.011, [(r*.62, .006), (r, .020), (r, .023), (r*.62, .010), (0, .009)] if q == n-1 else [(r*.62, .006), (r, .020), (r*.9, .021)], 'por', F3(18, 11, 7), L=9) for q in range(n)]
def meuble(kind, cx, cz, ang, w, y0=0, sans=False, k0=0):
    with G.at(cx, -cz, y0, rz=ang):
        D, hw = .35, w/2; F = -D; R = np.random.default_rng(int(abs(cx*7+cz*13))+k0)
        [(lathe(sx*(hw-.06), sy*(D-.08), 0, [(.032, 0), (.032, .01), (.020, .02), (.020, .13)], 'in3', F3(10, 7, 5), L=9)) for sx in S2 for sy in S2] if kind != 'rayon' else None
        if kind == 'frigo':
            bx(-hw, hw, F, D, .12, 2.07, 'ino', .010, .5); bx(-hw, hw, F-.01, D, 2.07, 2.24, 'in2', .008, 9); [bx(-hw+.06, hw-.06, F-.016, F, 2.10+q*.028, 2.112+q*.028, 'acn', .002, 9) for q in range(4)]
            for s in S2: a, b = sorted((s*.006, s*(hw-.012))); [(bx(a, b, F-.035, F, z0, z1, 'in3', .012, .5), bx(a+.05, b-.05, F-.040, F-.03, z0+.05, z1-.05, 'ino', .008, 9)) for z0, z1 in ((.15, 1.06), (1.08, 2.05))]; [(bx(*sorted((s*.03, s*.10)), F-.075, F-.035, z, z+.16, 'in2', .008, 9), tube([(s*.065, F-.075, z+.13), (s*.065, F-.095, z+.10), (s*.065, F-.095, z+.02)], .009, 'in3', 7, L=9)) for z in (.62, 1.45)]; [bx(*sorted((s*(hw-.02), s*(hw-.07))), F-.045, F-.03, z, z+.07, 'in2', .004, 9) for z in (.25, .90, 1.18, 1.90)]
            lathe_y0(-hw+.16, F-.01, 2.18, [(.040, 0), (.040, .012), (.034, .014), (0, .013)], 'ivo'); tube([(-hw+.16, F-.026, 2.18), (-hw+.18, F-.026, 2.20)], .002, 'rou', 4, L=9)
        elif kind == 'rayon':
            [tube([(sx*(hw-.03), sy*(D-.05), 0), (sx*(hw-.03), sy*(D-.05), 1.92)], .014, 'in3', 7, L=1) for sx in S2 for sy in S2]; [boule(sx*(hw-.03), sy*(D-.05), 1.925, .018, 'in3', nu=7, nv=4) for sx in S2 for sy in S2]; Z = (.18, .62, 1.06, 1.5, 1.86)
            for z in Z: [tube([(-hw+.03, y, z), (hw-.03, y, z)], .006, 'in3', 4, L=2) for y in (F+.05, D-.05)]; [tube([(x, F+.05, z), (x, D-.05, z)], .003, 'in3', 3, L=9) for x in np.arange(-hw+.05, hw-.04, .045 if not LOIN else .15)]
            for i, z in enumerate(Z[:4]):
                x = -hw+.20
                while x < hw-.15:
                    r = R.uniform(.10, .15)
                    if i == 0: marmite(x, 0, z+.008, r, R.uniform(.20, .30), ('ino', 'cuv')[R.random() < .25])
                    elif i == 1: casserole(x, .02, z+.008, r, R.uniform(.10, .18), -PI2+R.uniform(-.4, .4), 'ino', R.random() < .5)
                    elif i == 2: assiettes(x, 0, z+.008, R.integers(6, 14))
                    else: bx(x-.13, x+.13, -.18, .18, z+.008, z+.07, 'ino', .010, 9); [bx(x-.12, x+.12, -.17, .17, z+.07+q*.012, z+.078+q*.012, 'in3', .003, 9) for q in range(3)]
                    x += .33
        else:
            bx(-hw, hw, F+.05, D, .12, .92, 'ino', .006, .5); bx(-hw-.01, hw+.01, F-.012, D, .915, .955, 'in3', .010, .5); bx(-hw-.01, hw+.01, D-.03, D, .95, 1.10, 'in3', .008, .7)
            if kind == 'feux':
                bx(-hw+.01, hw-.01, F-.005, D-.06, .95, .968, 'fon', .006, 9); bx(-hw, hw, F-.02, F+.05, .78, .92, 'in2', .008, 9)
                for i in range(3):
                    for j in range(2): x, y = -w/3+i*w/3, .15-j*.30; bruleur(x, y, w/3-.02)
                for i in range(6): lathe_y0(-hw+.14+i*(w-.28)/5, F-.02, .85, [(.026, 0), (.026, .016), (.018, .022), (.018, .040), (0, .042)], 'noi'); bx(-hw+.137+i*(w-.28)/5, -hw+.143+i*(w-.28)/5, F-.066, F-.055, .85, .872, 'rou', .001, 9)
                bx(-hw+.08, hw-.08, F, F+.05, .20, .74, 'in3', .012, 9); bx(-hw*.55, hw*.55, F-.006, F, .36, .58, 'nui', .004, 9); cad_x(hw*.55, .11, .47, F-.012, F, 'in2', .02); tube([(-hw+.18, F, .69), (-hw+.18, F-.05, .69), (hw-.18, F-.05, .69), (hw-.18, F, .69)], .011, 'in3', 7, L=9)
                marmite(-w/3, .15, .99, .135, .22); casserole(0, -.15, .99, .10, .10, -PI2-.4, 'cuv'); lathe(w/3, -.15, .99, [(.10, 0), (.13, .035), (.126, .035), (.098, .006), (0, .006)], 'acn', F3(22, 13, 8), L=9); tube([(w/3-.08, -.23, 1.015), (w/3-.22, -.38, 1.04)], .008, 'acn', 6, L=9)
                # la hotte, ses filtres, son conduit ; les louches au crochet
                P = [(-hw-.1, F-.12, 2.05), (hw+.1, F-.12, 2.05), (hw+.1, D, 2.05), (-hw-.1, D, 2.05)]; Q = [(-hw+.25, -.05, 2.62), (hw-.25, -.05, 2.62), (hw-.25, D, 2.62), (-hw+.25, D, 2.62)]; G.add(P+[(a, b, c+.14) for a, b, c in P]+Q, [np.array([[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]+[[4+i, 4+(i+1) % 4, 8+(i+1) % 4, 8+i] for i in range(4)]+[[8, 9, 10, 11]])], 'ino', L=9, ang=20)
                nf = max(3, round(w/.42)); [(bx(-hw-.06+q*(w+.12)/nf, -hw-.09+(q+1)*(w+.12)/nf, F-.06, D-.03, 2.07, 2.10, 'in2', .006, 9), LOIN or [bx(-hw-.04+q*(w+.12)/nf, -hw-.11+(q+1)*(w+.12)/nf, y, y+.012, 2.062, 2.072, 'acn', .002, 9) for y in np.arange(F-.03, D-.06, .05)]) for q in range(nf)]; lathe(0, .13, 2.62, [(.19, 0), (.17, .03), (.17, HT-2.64)], 'in2', F3(22, 13, 8), L=.8); [lathe(0, .13, z, [(.17, 0), (.185, .006), (.185, .03), (.17, .036)], 'in3', F3(22, 13, 8), L=9) for z in (3.2, 4.1)]
                tube([(-hw+.1, F-.15, 2.10), (hw-.1, F-.15, 2.10)], .008, 'in3', 6, L=9); [louche(-hw+.22+q*.17, F-.15, 2.09, q) for q in range(int((w-.4)/.17))]
            elif kind == 'plonge':
                for s in S2: a, b = sorted((s*.03, s*(hw-.14))); bac(a, b, F+.07, D-.09, .957); cad_h(a-.012, b+.012, F+.058, D-.078, .955, .962, 'in3'); [cadre_b(*sorted((s*.02, s*(hw-.03))), .18, .86, F+.05, -1, 'in3', 'ino')]; tube([(s*.07, F+.03, .80), (s*.07, F-.01, .80), (s*.07, F-.01, .62), (s*.07, F+.03, .62)], .008, 'in3', 6, L=9)
                lathe(0, D-.08, .955, [(.03, 0), (.03, .012), (.014, .02), (.014, .30)], 'in3', 12, L=9); lisr([(0, D-.08, 1.25), (0, D-.09, 1.36), (0, D-.20, 1.40), (0, D-.29, 1.36), (0, D-.30, 1.30)], .012, 'in3', 8, 5); [(tube([(s*.10, D-.08, .955), (s*.10, D-.08, 1.0)], .012, 'in3', 7, L=9), etoile(s*.10, D-.08, 1.01, ('ble', 'rou')[s > 0])) for s in S2]
                lathe(.34, D-.07, .955, [(.022, 0), (.012, .02), (.012, .80)], 'in3', 10, L=9); n_ = F3(90, 40, 16); tube([(.34+.018*math.cos(t*60)+.0, D-.07-.10*math.sin(t*pi)+.018*math.sin(t*60), 1.75+.16*math.sin(t*pi)-t*.55) for t in np.linspace(0, 1, n_)], .005, 'in3', 4, L=9); lathe(.34, D-.07, 1.08, [(.034, 0), (.030, .02), (.014, .05), (.014, .13)], 'acn', 12, L=9)
                [assiettes(-hw+.0+.075, F+.18, .955, 5, .06)]; bx(hw-.13, hw-.01, F+.08, D-.10, .955, .965, 'in2', .003, 9); [assiette_v(hw-.07, F+.12+q*.035, .965) for q in range(10)]
            else:
                n_ = max(1, round(w/.6)); dw = w/n_
                for k in range(n_):
                    a, b = -hw+k*dw+.012, -hw+(k+1)*dw-.012; tir = (k+k0) % 3 == 0
                    if tir: [(bx(a, b, F+.03, F+.055, z, z+.235, 'in3', .006, 9), tube([(a+.14, F+.03, z+.17), (a+.14, F-.002, z+.17), (b-.14, F-.002, z+.17), (b-.14, F+.03, z+.17)], .007, 'in2', 6, L=9)) for z in (.15, .40, .65)]
                    else: bx(a, b, F+.03, F+.055, .15, .885, 'in3', .006, .5); bx(a+.05, b-.05, F+.024, F+.034, .20, .74, 'ino', .008, 9); tube([(a+.12, F+.03, .81), (a+.12, F-.002, .81), (b-.12, F-.002, .81), (b-.12, F+.03, .81)], .007, 'in2', 6, L=9)
                if not sans:   # les étagères du mur, la barre à crochets
                    for z in (1.52, 1.95): bx(-hw, hw, D-.36, D, z, z+.020, 'ino', .005, .6); [G.add([(x+e, D, z), (x+e, D-.32, z), (x+e, D, z-.16)], [np.array([[0, 1, 2]])], 'in2', L=9) or None for x in np.linspace(-hw+.05, hw-.05, max(2, int(w/.7)+1)) for e in (-.003, .003)]
                    x = -hw+.17; i = k0
                    while x < hw-.12:
                        q = (i*5) % 4; (casserole(x, D-.18, 1.54, .10, .12, -PI2+.3, ('cuv', 'ino')[i % 2]), assiettes(x, D-.18, 1.54, 9), bocal(x, D-.18, 1.54, i), pile_b(x, D-.18, 1.54))[0:0]; [lambda: casserole(x, D-.18, 1.54, .10, .12, -PI2+.3, ('cuv', 'ino')[i % 2]), lambda: assiettes(x, D-.18, 1.54, 9), lambda: bocal(x, D-.18, 1.54, i), lambda: pile_b(x, D-.18, 1.54)][q](); [lambda: bocal(x, D-.18, 1.97, i+3), lambda: marmite(x, D-.18, 1.97, .11, .16), lambda: pile_b(x, D-.18, 1.97), lambda: casserole(x, D-.18, 1.97, .11, .09, -PI2, 'cuv', True)][q](); x += .29; i += 1
                    tube([(-hw+.05, D-.34, 1.46), (hw-.05, D-.34, 1.46)], .007, 'in3', 6, L=9); [louche(-hw+.2+j*.16, D-.34, 1.45, j+k0, .8) for j in range(int((w-.3)/.16))]
                if w > 1.1 and not (k0 == 1 and y0 == 0):   # (le passe des serveurs reste libre)   # sur le plan : la planche, le couteau, les légumes, le saladier, la balance
                    c = -w/4; bx(c-.25, c+.25, -.17, .16, .955, .985, 'bo3', .006, 9); [boule(c-.16+j*.075, .06, 1.015, .033, 'tom', (1, 1, .85), 12, 8) for j in range(3)]; [lathe_ax((c-.10+j*.035, -.05-j*.012, .992), (.2, 0, 1), .020-.001*j, .010, 'car') for j in range(6)]; bx(c+.0, c+.19, -.115, -.080, .987, .989, 'in3', .001, 9); bx(c-.11, c+.0, -.110, -.085, .985, 1.000, 'noi', .005, 9)
                    lathe(w/4, .02, .955, [(.07, 0), (.16, .07), (.175, .11), (.170, .11), (.15, .07), (0, .015)], ('por', 'ino')[k0 % 2], F3(26, 15, 9), L=9); RS = np.random.default_rng(3); buisson_s(w/4, .02, 1.05, .13, RS)
                    k0 % 2 and balance(w/4+.33 if w > 1.7 else w/4-.33, .05, .955)
def cad_x(w, h, z, y0, y1, m, e): [bx(-w, w, y0, y1, *sorted((z+s*h, z+s*(h-e))), m, .004, 9) for s in S2]; [bx(*sorted((s*w, s*(w-e))), y0, y1, z-h, z+h, m, .004, 9) for s in S2]
def cad_h(a, b, c, d, z0, z1, m): [bx(*q, z0, z1, m, .002, 9) for q in ((a, b, c, c+.014), (a, b, d-.014, d), (a, a+.014, c, d), (b-.014, b, c, d))]
def bac(a, b, c, d, z): e = .02; nappe([[(x, y, zz) for x, y in ((a+q, c+q), (b-q, c+q), (b-q, d-q), (a+q, d-q), (a+q, c+q))] for q, zz in ((0, z), (e*.4, z-.012), (e, z-.02))], 'in2', L=9); nappe([[(x, y, z-.0205) for x in np.linspace(a+e, b-e, 5)] for y in np.linspace(c+e, d-e, 4)], 'acn', vers=(0, 0, 1), L=9); lathe((a+b)/2, (c+d)/2, z-.020, [(.035, 0), (.035, .003), (.02, .001), (0, .001)], 'in3', 12, L=9)
def etoile(x, y, z, m): [tube([(x, y, z), (x+.032*math.cos(a), y+.032*math.sin(a), z)], .007, 'in3', 6, L=9) for a in np.arange(4)*PI2]; boule(x, y, z+.008, .010, m, (1, 1, .5), 8, 5)
def assiette_v(x, y, z): lathe_t((x, y, z+.10), (0, -1, .15), [(.05, 0), (.095, .012), (.097, .014), (.05, .005), (0, .005)], 'por')
def bruleur(x, y, w):
    lathe(x, y, .968, [(.075, 0), (.07, .010), (.045, .012), (.045, .022), (.030, .026), (0, .026)], 'acn', F3(18, 11, 7), L=9); q = min(w/2-.01, .14); [bx(x-q, x+q, y-e-.006, y-e+.006, .978, .992, 'fon', .003, 9) for e in (-.13, .13)]; [bx(x-e-.006, x-e+.006, y-.13, y+.13, .978, .992, 'fon', .003, 9) for e in (-q, q)]
    for a in np.arange(4)*PI2+pi/4: tube([(x+.05*math.cos(a), y+.05*math.sin(a), .988), (x+(q*1.25)*math.cos(a), y+.17*math.sin(a), .988)], .006, 'fon', 4, L=9)
def louche(x, y, z, k, e=1.):
    m = ('in3', 'in3', 'bo1', 'cuv')[k % 4]; l = (.30, .34, .32, .28)[k % 4]*e; lisr([(x, y, z), (x, y-.012, z+.018), (x, y-.018, z), (x, y-.010, z-.03)], .003, 'in3', 5, 3); tube([(x, y-.010, z-.03), (x, y-.010, z-l)], .005, m, 5, L=9); q = k % 4
    if q == 0: lathe(x, y-.03, z-l-.045, [(0, 0), (.028, .008), (.040, .030), (.040, .045), (.036, .045), (0, .012)], m, F3(14, 9, 6), L=9)
    if q == 1: lathe_t((x, y-.008, z-l-.045), (0, -1, 0), [(.050, 0), (.050, .004), (0, .006)], m)
    if q == 2: bx(x-.028, x+.028, y-.014, y-.007, z-l-.10, z-l, m, .003, 9)
    if q == 3: [lisr([(x, y-.010, z-l+.02), (x+.028*math.cos(a), y-.010+.028*math.sin(a), z-l-.05), (x+.018*math.cos(a), y-.010+.018*math.sin(a), z-l-.11), (x, y-.010, z-l-.12)], .0018, 'in3', 4, 4) for a in np.arange(6)*pi/3]
def bocal(x, y, z, k): lathe(x, y, z, [(.050, 0), (.055, .01), (.055, .15), (.044, .17), (.044, .18)], ('fri', 'mie', 'car', 'bbr', 'pur')[k % 5], F3(16, 10, 7), L=9); lathe(x, y, z+.175, [(.050, 0), (.050, .022), (0, .026)], ('rou', 'jau', 'aci')[k % 3], F3(16, 10, 7), L=9); LOIN or nappe([[(x+.0558*math.cos(t), y+.0558*math.sin(t), zz) for t in np.linspace(-1, 1, 5)-PI2] for zz in (z+.045, z+.11)], 'pap', vers=(0, -1, 0), L=9)
def pile_b(x, y, z): [lathe(x, y, z+q*.022, [(.10, .045), (.103, .055), (.099, .055), (.04, .008), (0, .008)] if q == 4 else [(.045, 0), (.10, .045), (.103, .055), (.092, .052)] if q == 0 else [(.10, .045), (.103, .055), (.092, .052)], 'por', F3(14, 9, 7), L=9) for q in range(5)]
def buisson_s(x, y, z, r, R):
    n = F3(70, 40, 16); V, F = [], []
    for _ in range(n): a, q, b = R.uniform(0, 6.3), r*R.random()**.5, R.uniform(0, 6.3); s = R.uniform(.03, .055); p = np.array((x+q*math.cos(a), y+q*math.sin(a), z+R.uniform(-.02, .05)*(1-q/r*.6))); u = np.array((math.cos(b), math.sin(b), R.uniform(-.3, .6)))*s; v = np.array((-math.sin(b), math.cos(b), R.uniform(-.3, .3)))*s*.6; k = len(V); V += [tuple(p-u), tuple(p+v+(0, 0, .008)), tuple(p+u), tuple(p-v+(0, 0, .008))]; F.append((k, k+1, k+2, k+3))
    G.add(V, [np.array(F[::2])], 'sal', L=9); G.add(V, [np.array(F[1::2])], 'sa2', L=9)
def balance(x, y, z): bx(x-.10, x+.10, y-.12, y+.10, z, z+.09, 'rou', .012, 9); lathe(x, y, z+.09, [(.02, 0), (.02, .03), (.12, .04), (.125, .055), (.12, .05), (0, .045)], 'in3', F3(20, 12, 8), L=9); lathe_t((x, y-.12, z+.05), (0, -1, 0), [(.036, 0), (.036, .004), (0, .005)], 'pap'); tube([(x, y-.126, z+.05), (x+.018, y-.126, z+.07)], .0015, 'rou', 3, L=9)
def mur_f(d, c, s, a, b, z0, z1, trous=(), hf=2.1, haut='laq'):   # le mur de cuisine : faïence, listel bleu, laque crème au-dessus
    cs = [a]+[q for t in sorted(trous) for q in t[:2]]+[b]; T = [(u0, u1, z0) for u0, u1 in zip(cs[::2], cs[1::2])]+[(t[0], t[1], t[3]) for t in trous]; zf = z0+hf if z1-z0 < 8 else 1e9; zf = min(z1, (0 if z0 >= -.01 else z0)+hf)
    for u0, u1, zb in T:
        if zb < zf: face_m(d, c, s, u0, u1, zb, zf, 'fai'); zb <= z0+.01 and boite_m(d, c, s, u0, u1, 0, .020, z0, z0+.15, 'blr', .006, 1.0)
        if z1 > zf+.01: face_m(d, c, s, u0, u1, max(zb, zf), z1, haut); zb < zf and (boite_m(d, c, s, u0, u1, 0, .014, zf-.055, zf, 'blr', .004, 1.0), boite_m(d, c, s, u0, u1, 0, .020, zf, zf+.025, 'por', .008, 1.0))
KX0, KX1, KZ0, KZ1 = -10., -3., 12.3, 24.3; SX0, SX1, SZ0, SZ1 = -9.8, -7.4, 14.3, 17.5
def sol_g(x0, x1, z0, z1, h, m='gre'): x1-x0 > .01 and z1-z0 > .01 and nappe([[(x, -z, h) for x in np.linspace(x0, x1, max(2, int((x1-x0)/.6)+1))] for z in np.linspace(z0, z1, max(2, int((z1-z0)/.6)+1))], m, vers=(0, 0, 1), L=9)
def cuisine():
    n = 'b_meK'; G.objet(N(n)); [sol_g(*q, 0) for q in ((KX0, KX1, KZ0, SZ0), (KX0, KX1, SZ1, KZ1), (KX0, SX0, SZ0, SZ1), (SX1, KX1, SZ0, SZ1))]; nappe([[(x, -z, HT-.01) for x in np.linspace(KX0, KX1, 13)] for z in np.linspace(KZ0, KZ1, 21)], 'plb', vers=(0, 0, -1), L=9)
    mur_f('y', KX0, 1, -KZ1, -KZ0, 0, HT); mur_f('y', KX1, -1, -KZ1, -KZ0, 0, HT); mur_f('x', -KZ1, 1, KX0, KX1, 0, HT); mur_f('x', -KZ0, -1, KX0, KX1, 0, HT, [(-9.6, -8.0, 0, 2.6)]); encadr('x', -KZ0, -1, -9.6, -8.0, 0, 2.6)
    [bx(KX0, KX1, -z-.14, -z+.14, HT-.30, HT, 'plb', .015, .7) for z in (16.3, 20.3)]; corniche_p(KX0, KX1, -KZ1, -KZ0, HT, .6)
    for z in (KZ0+3.5, KZ1-3.5): suspension(n, -6.5, -z)
    LAMPES[n] += [(-8.6, -15.6, -1.2)]
    # la trémie : murets carrelés, tablette de marbre ; les dix marches et leur nez de laiton ; la main courante
    for x in (SX0-.08, SX1+.08): bx(x-.08, x+.08, -SZ1, -SZ0+.16, YB, 1.0, 'fai', .004, .6)
    bx(SX0-.16, SX1+.16, -SZ0, -SZ0+.16, -.3, 1.0, 'fai', .004, .6); bx(SX0-.16, SX1+.16, -SZ1-.16, -SZ1, YB, -.002, 'fai', .004, .6); sol_g(SX0-.16, SX1+.16, SZ1-.01, SZ1+.17, .001); [bx(*q, 1.0, 1.045, 'mrj', .014, .7) for q in ((SX0-.19, SX0+.03, -SZ1-.02, -SZ0+.19), (SX1-.03, SX1+.19, -SZ1-.02, -SZ0+.19), (SX0-.19, SX1+.19, -SZ0-.03, -SZ0+.19))]
    for k in range(9): t = -(k+1)*.32; za, zb = SZ1-(k+1)*.32, SZ1-k*.32; bx(SX0, SX1, -zb, -za, YB, t, 'gre', .003, .6); bx(SX0, SX1, -za-.045, -za+.012, t-.035, t+.004, 'lai', .004, 9)
    for x, s in ((SX0, 1), (SX1, -1)): tube([(x+s*.07, -SZ1-.05, .92), (x+s*.07, -SZ0, -2.28)], .020, 'bo2', F3(10, 7, 5), L=9); [tube([(x, -(SZ1-q*3.2), .84-q*3.2), (x+s*.07, -(SZ1-q*3.2), .84-q*3.2), (x+s*.07, -(SZ1-q*3.2), .90-q*3.2)], .008, 'lai', 6, L=9) for q in (.05, .35, .65, .95)]
    xR, z = KX1-.37, KZ0+.9
    for i, (w, k) in enumerate(((1.4, 'frigo'), (1.6, 'plan'), (1.6, 'feux'), (1.2, 'plan'), (1.8, 'plonge'), (1.6, 'plan'), (1.3, 'frigo'))): meuble(k, xR, z+w/2, -PI2, w, k0=i); z += w+.02
    x = KX0+.4
    for i, (w, k) in enumerate(((2.0, 'plan'), (1.8, 'plan'), (1.6, 'rayon'))): meuble(k, x+w/2, KZ1-.37, pi, w, k0=i+3); x += w+.02
    meuble('plan', SX1+.16+.37, (SZ0+SZ1)/2, PI2, SZ1-SZ0, sans=True, k0=2); inter(-7.6, -KZ0, 0); extincteur(-9.0, -KZ1, pi) if 0 else None; tuyau([(KX0+.10, -KZ1+.10, 0), (KX0+.10, -KZ1+.10, HT)], .045, 'tuv'); tuyau([(KX1-.10, -KZ0-.35, 0), (KX1-.10, -KZ0-.35, HT)], .040, 'tuc')
    with G.at(KX0+.0, -20.4, 0, rz=PI2): horloge_k(0, 2.75); [torchon(-1.4+q*.32, 1.62, q) for q in range(3)]; bx(-1.6, -.55, -.03, 0, 1.60, 1.68, 'bo1', .008, 9)
def horloge_k(x, z): lathe_y0(x, 0, z, [(.20, 0), (.20, .04), (.185, .055), (.17, .055)], 'aci'); lathe_y0(x, 0, z, [(.171, .050), (.170, .056), (0, .056)], 'ivo'); [tube([(x+.142*math.sin(a), -.057, z+.142*math.cos(a)), (x+.12*math.sin(a), -.057, z+.12*math.cos(a))], .003, 'noi', 4, L=9) for a in np.arange(12)*pi/6]
def torchon(x, z, k): n = F3(16, 9, 5); nappe([[(x+u*(.10+.05*v), -.045-.012*math.sin(u*9+k)*v, z-.62*v) for u in np.linspace(-1, 1, n)] for v in np.linspace(0, 1, 6)], 'lin', double=True, L=9); [nappe([[(x+u*(.10+.05*v), -.047-.012*math.sin(u*9+k)*v, z-.62*v) for u in np.linspace(-1, 1, n)] for v in (v0, v0+.035)], ('lib', 'ble')[k % 2], double=True, L=9) for v0 in (.80, .88)]
def bas():
    n = 'b_meB'; G.objet(N(n)); sol_g(KX0, KX1, KZ0, KZ1, YB); [nappe([[(x, -z, -.31) for x in np.linspace(a, b, max(2, int((b-a)/.6)+1))] for z in np.linspace(c, d, max(2, int((d-c)/.6)+1))], 'plb', vers=(0, 0, -1), L=9) for a, b, c, d in ((KX0, KX1, KZ0, SZ0-.16), (KX0, KX1, SZ1+.16, KZ1), (SX1+.16, KX1, SZ0-.16, SZ1+.16))]
    mur_f('y', KX0, 1, -KZ1, -KZ0, YB, -.3, hf=1.95); mur_f('y', KX1, -1, -KZ1, -KZ0, YB, -.3, [(-19.6, -17.4, YB, YB+2.4)], hf=1.95); mur_f('x', -KZ1, 1, KX0, KX1, YB, -.3, hf=1.95); mur_f('x', -KZ0, -1, KX0, KX1, YB, -.3, hf=1.95)
    encadr('y', KX1, -1, -19.6, -17.4, YB, YB+2.4); ebras('y', KX1, KX1+.3, -19.6, -17.4, YB, YB+2.4); sol_g(KX1, KX1+.3, 17.4, 19.6, YB+.002)
    for z in (KZ0+3, KZ1-3): plafonnier(n, -5.5, -z, -.31)
    x = KX0+.4
    for i, (w, k) in enumerate(((1.8, 'plan'), (1.8, 'plonge'), (2.0, 'plan'))): meuble(k, x+w/2, KZ1-.37, pi, w, YB, k0=i+5); x += w+.02
    z = KZ1-1.24
    for i, (w, k) in enumerate(((1.4, 'frigo'), (1.6, 'rayon'), (1.4, 'plan'))): meuble(k, KX0+.37, z-w/2, PI2, w, YB, k0=i+8); z -= w+.02
    meuble('plan', -5.1, KZ0+.37, 0, 3.0, YB, k0=11); tuyau([(KX0+.05, -23.0, -.50), (KX0+.05, -KZ0, -.50)], .05); tuyau([(KX0, -KZ0-.10, -.62), (KX1, -KZ0-.10, -.62)], .025, 'tuc')
    # les deux toilettes à la turque
    for a, b in ((-2.55, -1.05), (-.95, .55)):
        c = (a+b)/2; z0, z1 = 13.45, 14.7; h = YB+2.7; sol_g(a, b, z0, z1, YB+.001); face_m('x', -z0, -1, a, b, YB+1.5, h, 'jbe'); face_m('x', -z0, -1, a, b, YB, YB+1.5, 'fai'); [(face_m('y', x, s, -z1, -z0, YB+1.5, h, 'jbe'), face_m('y', x, s, -z1, -z0, YB, YB+1.5, 'fai')) for x, s in ((a, 1), (b, -1))]; nappe([[(x, -z, h) for x in np.linspace(a, b, 4)] for z in np.linspace(z0, z1, 4)], 'plb', vers=(0, 0, -1), L=9); face_m('x', -z1, 1, a, b, YB+2.1, h, 'jbe'); face_m('x', -z1, 1, a, c-.375, YB, YB+2.1, 'jbe'); face_m('x', -z1, 1, c+.375, b, YB, YB+2.1, 'jbe')
        with G.at(c, -14.05, YB):   # le receveur de grès émaillé, ses repose-pieds striés, la trompe ; la chasse haute et sa chaîne
            nappe([[(u*w, v*d, z) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for w, d, z in ((.36, .42, 0), (.36, .42, .05), (.33, .39, .06), (.31, .37, .045), (.10, .10, .02))], 'por', L=9); lathe(0, .10, .018, [(.09, .008), (.07, 0), (.06, -.01), (0, -.012)], 'noi', F3(18, 11, 7), L=9)
            for s in S2: bx(s*.17-.055, s*.17+.055, -.22, .08, .035, .075, 'por', .012, 9); LOIN or [bx(s*.17-.045, s*.17+.045, -.20+q*.034, -.186+q*.034, .074, .080, 'in3', .002, 9) for q in range(8)]
            bx(-.23, .23, .36, .57, 2.02, 2.32, 'fon', .016, 9); bx(-.24, .24, .35, .58, 2.31, 2.34, 'fon', .008, 9); [profil_w(s*.18) for s in S2]; tube([(-.10, .47, 2.02), (-.10, .50, 1.90), (-.10, .54, 1.7), (-.10, .54, .25), (-.06, .45, .10), (0, .40, .06)], .020, 'aci', 8, L=.8); tube([(.12, .47, 2.33), (.12, .30, 2.36), (.12, .27, 2.34)], .006, 'aci', 5, L=9)
            LOIN or [tube([(.12, .27, 2.34-q*.045), (.12+.004*(-1)**q, .27, 2.30-q*.045)], .0028, 'aci', 4, L=9) for q in range(20)]; lathe(.12, .27, 1.33, [(0, 0), (.016, .012), (.018, .045), (.010, .075), (0, .08)], 'bo1', 10, L=9); bx(.60, .74, .0, .14, .86, .98, 'in3', .006, 9); lathe_ax((.66, .07, .94), (0, 1, 0), .055, .10, 'pap'); lathe(0, 0, 2.62, [(.0, 0), (.06, .008), (.085, .04), (.09, .07)], 'lampe', 14, L=9); lathe(0, 0, 2.66, [(.095, 0), (.095, .035)], 'por', 14, L=9)
        LAMPES[n] += [(c, -14.05, YB+2.35)]
def profil_w(x): tube([(x, .57, 1.80), (x, .57, 2.02), (x, .38, 2.02), (x, .57, 1.80)], .008, 'fon', 5, L=9)
def plafonnier(n, x, y, z): lathe(x, y, z-.08, [(.10, .0), (.13, .01), (.14, .05), (.15, .08)], 'lai', F3(24, 14, 8), L=9); A = np.linspace(0, 1, 9); lathe(x, y, z-.27, [(.22*math.sin(pi*.82*a), -.18*math.cos(pi*.82*a)+.02) for a in A], 'lampe', F3(28, 16, 9), L=9); LAMPES[n] = LAMPES.get(n, [])+[(x, y, z-.65)]
# ---------- la courette ----------
def courette():
    G.objet(N('m_meO')); x0, x1, z0, z1, top = -2.7, 2.3, 15.0, 22.0, YB+15; sol_g(x0, x1, z0, z1, YB); P = [((-1.8-.375), (-1.8+.375), YB, YB+2.1), ((-.2-.375), (-.2+.375), YB, YB+2.1)]
    def haut(d, c, s, a, b, tr=()):   # la faïence jusqu'à 1 m, sa tablette, puis la brique
        cs = [a]+[q for t in tr for q in t[:2]]+[b]; [face_m(d, c, s, u0, u1, YB, 1.0, 'fai') for u0, u1 in zip(cs[::2], cs[1::2])]; [face_m(d, c, s, t[0], t[1], t[3], 1.0, 'fai') for t in tr]; [boite_m(d, c, s, u0, u1, 0, .02, YB, YB+.15, 'blr', .006, 1) for u0, u1 in zip(cs[::2], cs[1::2])]; boite_m(d, c, s, a, b, 0, .07, .97, 1.05, 'ps', .014, 1); face_m(d, c, s, a, b, 1.0, top, 'briq', L=.9); boite_m(d, c, s, a, b, 0, .16, top-.22, top, 'ps', .03, 1.2); [boite_m(d, c, s, a, b, 0, .05, z, z+.16, 'ps', .012, 1.2) for z in (4.6, 8.2)]
    haut('x', -z0, -1, x0, x1, P); haut('x', -z1, 1, x0, x1); haut('y', x0, 1, -z1, -z0, [(-19.6, -17.4, YB, YB+2.4)]); encadr('y', x0, 1, -19.6, -17.4, YB, YB+2.4)
    # le grand mur de la caserne : le soubassement de pierre à refends, la brique, neuf fenêtres
    face_m('y', x1, -1, -z1, -z0, YB+3.6, top, 'briq', L=.9); boite_m('y', x1, -1, -z1, -z0, -.02, .02, YB, YB+3.62, 'ps', .002, .9); [boite_m('y', x1, -1, -z1+.02+j*0, -z0, 0, .045, YB+k*.45, YB+(k+1)*.45-.018, 'ps', .012, .9) for k in range(8) for j in (0,)]; boite_m('y', x1, -1, -z1, -z0, 0, .10, YB+3.6, YB+3.76, 'ps', .02, 1)
    for r in range(3):
        for c in range(3): fen_c(x1, -(z0+1.35+c*2.15), YB+4.9+r*3.2)
    boite_m('y', x1, -1, -z1, -z0, 0, .18, top-.25, top, 'ps', .03, 1.2)
    for i, (a, b, *_) in enumerate(P):   # les portes des toilettes, ouvertes
        c = (a+b)/2; ebras('x', -14.7, -15.0, a, b, YB, YB+2.1, 'ma2'); encadr('x', -15.0, -1, a, b, YB, YB+2.1, .07, .02, 'ma2')
        with G.at(a, -15.03, YB, rz=-1.75): bx(0, .73, -.02, .02, .02, 2.06, 'mar', .005, .7); [(cadre_b(.09, .64, .18, .92, y, q, 'ma2', 'mar'), cadre_b(.09, .64, 1.08, 1.92, y, q, 'ma2', 'mar')) for y, q in ((-.02, -1), (.02, 1))]; [(lathe_t((.67, q*.02, 1.0), (0, q, 0), [(.025, 0), (.025, .004), (.010, .006), (.010, .03), (.024, .04), (.024, .055), (0, .062)], 'lai')) for q in S2]
        with G.at(c, -15.0, 0): lz(-.16, .16, -.018, 0, YB+2.26, YB+2.40, 'ema', .004); lettres('W.-C.', 0, -.018, YB+2.30, .065, .003, 'bla', 'LiberationSans-Bold.ttf')
    # les étagères de fer, leurs pots de peinture et cartons
    for i, (x, z, a, w) in enumerate(((x1-.3, 16.6, PI2, 1.8), (x1-.3, 20.0, PI2, 1.8), (0, z1-.3, pi, 1.6))):
        with G.at(x, -z, YB, rz=a):
            R = np.random.default_rng(i); [(bx(*sorted((s*w/2, s*(w/2-.035))), y-.018, y+.018, 0, 1.86, 'fon', .003, 9), LOIN or [boule(s*(w/2-.017), y-.019*(1 if y < 0 else -1), q, .005, 'aci', nu=5, nv=3) for q in np.arange(.1, 1.85, .10)]) for s in S2 for y in (-.2, .2)]
            for z_ in (.12, .62, 1.12, 1.62): bx(-w/2, w/2, -.21, .21, z_, z_+.012, 'fon', .002, 9); [bx(-w/2, w/2, *sorted((s*.21, s*.20)), z_-.03, z_+.012, 'fon', .002, 9) for s in S2]
            [tube([(-w/2+.02, .205, .15), (w/2-.02, .205, 1.60)], .006, 'fon', 4, L=9), tube([(w/2-.02, .205, .15), (-w/2+.02, .205, 1.60)], .006, 'fon', 4, L=9)]
            for z_ in (.132, .632, 1.132):
                u = -w/2+.2
                while u < w/2-.15:
                    if R.random() < .5: pot(u, R.uniform(-.04, .04), z_, ('pba', 'pbb', 'pbc', 'pbd', 'por')[R.integers(5)])
                    elif R.random() < .85: carton(u, 0, z_, R.uniform(.20, .28), R.uniform(-.1, .1))
                    u += .33
    tuyau([(x0+.12, -z1+.14, YB), (x0+.12, -z1+.14, top)], .055, 'aci'); tuyau([(x1-.12, -z0-.14, YB), (x1-.12, -z0-.14, top)], .055, 'aci'); bx(-.35, .05, -18.9, -18.5, YB, YB+.012, 'fonte', .004, 9); LOIN or [bx(-.32, .02, -18.87+k*.045, -18.85+k*.045, YB+.010, YB+.016, 'noi', .001, 9) for k in range(8)]
    with G.at(x0, -21.0, YB, rz=PI2): lz(-.30, .30, -.36, 0, .62, .86, 'por', .03); tube([(0, 0, 1.12), (0, -.10, 1.12), (0, -.13, 1.06)], .012, 'lai', 7, L=9); etoile(0, -.05, 1.16, 'lai')   # le petit poste d'eau
def fen_c(x, y, z0):   # la fenêtre de la caserne : appui, linteau de pierre, clé, croisée, rideau
    w, h = .55, 2.0; boite_m('y', x, -1, y-w, y+w, 0, .006, z0, z0+h, 'nui', .001, 9); [boite_m('y', x, -1, *sorted((y+s*w, y+s*(w+.16))), 0, .06, z0-.02, z0+h, 'ps', .012, 9) for s in S2]; boite_m('y', x, -1, y-w-.22, y+w+.22, 0, .07, z0+h, z0+h+.24, 'ps', .014, 9); boite_m('y', x, -1, y-.10, y+.10, 0, .11, z0+h-.03, z0+h+.30, 'ps', .014, 9); boite_m('y', x, -1, y-w-.24, y+w+.24, 0, .16, z0-.12, z0, 'ps', .016, 9)
    for q in ((y-w, y-w+.05, z0, z0+h), (y+w-.05, y+w, z0, z0+h), (y-.04, y+.04, z0, z0+h), (y-w, y+w, z0, z0+.08), (y-w, y+w, z0+h-.05, z0+h), (y-w, y+w, z0+h*.68, z0+h*.68+.05), (y-w, y+w, z0+h*.34, z0+h*.34+.025)): boite_m('y', x, -1, q[0], q[1], 0, .035, q[2], q[3], 'mrj', .005, 9)
    n = F3(14, 8, 5); [nappe([[(x-.012-.006*math.sin(u*30), y+s*(w-.06-u*.26*(1-.25*v)), z0+.09+v*(h*.60)) for u in np.linspace(0, 1, n)] for v in np.linspace(0, 1, 4)], 'lin', vers=(-1, 0, 0), L=9) for s in S2]
def pot(x, y, z, m): lathe(x, y, z, [(.098, 0), (.10, .006), (.10, .20), (.104, .204), (.104, .214), (.092, .212), (0, .208)], 'aci', F3(20, 12, 7), L=9); lathe(x, y, z+.035, [(.1005, 0), (.1008, .002), (.1008, .125), (.1005, .127)], m, F3(20, 12, 7), L=9); LOIN or [nappe([[(x+.1015*math.cos(t), y+.1015*math.sin(t), zz) for t in np.linspace(-.6, .6, 4)-PI2] for zz in (z+.06, z+.13)], 'pap', vers=(0, -1, 0), L=9), nappe([[(x+.1015*math.cos(t+e), y+.1015*math.sin(t+e), z+.17-q*.02*(1+abs(math.sin(t*7)))) for t in np.linspace(-.3, .3, 6)] for q in (0, 1) for e in (-2.2,)], m, double=True, L=9)]; lisr([(x-.10, y, z+.18), (x-.09, y-.07, z+.12), (x, y-.115, z+.09), (x+.09, y-.07, z+.12), (x+.10, y, z+.18)], .003, 'aci', 4, 4)
def carton(x, y, z, h, a):
    with G.at(x, y, z, rz=a): bx(-.14, .14, -.16, .16, 0, h, 'ctn', .004, 9); bx(-.142, .142, -.025, .025, h-.002, h+.002, 'ct2', .001, 9); [bx(-.025, .025, *sorted((s*.1615, s*.159)), h*.6, h, 'ct2', .001, 9) for s in S2]; lz(-.10, .02, -.163, -.160, h*.15, h*.45, 'pap', .001); [lz(-.09, .0-.02*q, -.1645, -.163, h*.20+q*.02, h*.20+q*.02+.006, 'ecr', .0002) for q in range(3)]
# ---------- ce qui se déplace ou se répète : table, chaise, couvert, centre de table, trois plats ----------
def mobiles():
    TW, TD, TH = 1.7, .9, .76; G.objet(N('m_meT')); a, b = TW/2+.06, TD/2+.06; bx(-a, a, -b, b, TH, TH+.025, 'lin', .006, .4)
    pts = []; n = F3(30, 16, 8); m = F3(17, 9, 5)
    for (x0, y0), (x1, y1), k in (((-a, -b), (a, -b), n), ((a, -b), (a, b), m), ((a, b), (-a, b), n), ((-a, b), (-a, -b), m)): pts += [(x0+(x1-x0)*q/k, y0+(y1-y0)*q/k, (y1-y0, x0-x1)) for q in range(k)]
    pts.append(pts[0]); rows = []
    for v in np.linspace(0, 1, 5):
        r = []
        for i, (x, y, (nx, ny)) in enumerate(pts): l = math.hypot(nx, ny); nx, ny = nx/l, ny/l; coin = max(0, 1-min(math.hypot(abs(x)-a, abs(y)-b), .25)/.25); q = v*(.012+.014*math.sin(i*1.9)+.045*coin); r.append((x+nx*q, y+ny*q, TH+.018-v*(.30+.035*coin)))
        rows.append(r)
    nappe(rows, 'lin', double=True, L=9); nappe([[(x*1.0+(x/a)*.002, y+(y/b)*.002, z) for x, y, z in rows[4]], [(x+(x/a)*.003, y+(y/b)*.003, z+.012) for x, y, z in rows[4]]], 'lib', double=True, L=9) if 0 else None
    for sx in S2:
        for sy in S2: lathe(sx*(TW/2-.1), sy*(TD/2-.1), 0, [(.022, 0), (.026, .02), (.020, .06), (.028, .30), (.034, .48), (.024, .52), (.036, .55), (.036, .57), (.030, .58)], 'noy', F3(12, 8, 6), L=9); bx(sx*(TW/2-.1)-.034, sx*(TW/2-.1)+.034, sy*(TD/2-.1)-.034, sy*(TD/2-.1)+.034, .58, TH, 'noy', .004, 9)
    [bx(-TW/2+.13, TW/2-.13, *sorted((s*(TD/2-.09), s*(TD/2-.11))), .64, TH, 'no2', .003, 9) for s in S2]; [bx(*sorted((s*(TW/2-.09), s*(TW/2-.11))), -TD/2+.13, TD/2-.13, .64, TH, 'no2', .003, 9) for s in S2]
    G.objet(N('m_meC'))   # la chaise de hêtre teinté, dossier à trois barreaux cintrés (le dossier vers -y)
    nappe([[(u*(.205+.012*(v < .5)), .20-v*.40, .462+.008*abs(u)+.006*math.cos(v*6)) for u in np.linspace(-1, 1, 7)] for v in np.linspace(0, 1, 6)], 'noy', vers=(0, 0, 1), L=9); bx(-.21, .21, -.205, .205, .435, .464, 'noy', .010, 9)
    for s in S2: lisr([(s*.180, .175, .44), (s*.185, .185, .22), (s*.192, .20, 0)], [.019, .016, .012], 'no2', F3(8, 6, 4), 4); lisr([(s*.188, -.235, 0), (s*.182, -.200, .24), (s*.178, -.185, .46), (s*.182, -.205, .72), (s*.190, -.245, .96)], [.013, .017, .019, .016, .013], 'no2', F3(8, 6, 4), 5); tube([(s*.186, .185, .20), (s*.184, -.205, .20)], .009, 'no2', 6, L=9)
    [bx(-.17, .17, *sorted((s*.18, s*.16)), .37, .437, 'no2', .004, 9) for s in S2]; [bx(*sorted((s*.17, s*.19)), -.17, .17, .37, .437, 'no2', .004, 9) for s in S2]; tube([(-.185, -.01, .20), (.185, -.01, .20)], .009, 'no2', 6, L=9)
    for z, h in ((.86, .11), (.72, .055), (.60, .055)): nappe([[(x, -.196-(z+q-.46)*.10-.030*(1-(x/.18)**2)+e, z+q+(.018*(1-(x/.18)**2) if h > .1 and q > 0 else 0)) for x in np.linspace(-.18, .18, 9)] for q, e in ((0, .008), (h, .008), (h, -.008), (0, -.008), (0, .008))], 'noy', L=9)
    G.objet(N('m_meA')); [nappe([[(-.006+r*math.cos(a), -.008+r*math.sin(a), z) for a in np.linspace(0, 2*pi, 25)] for r in (.05, q)], m, vers=(0, 0, 1), L=9) for q, z, m in ((.150, .0005, 'om2'), (.139, .0010, 'omb'))]; lathe(0, 0, 0, [(.070, 0), (.078, .006), (.128, .018), (.130, .021), (.127, .022), (.080, .011), (0, .009)], 'por', F3(32, 18, 10), L=9); LOIN or tube([(.117*math.cos(a), .117*math.sin(a), .0195) for a in np.linspace(0, 2*pi, 33)], .0012, 'ble', 3, L=9)
    couvert(-.17, 0); couteau(.17, 0); bx(-.235, -.195, -.09, .09, 0, .012, 'lin', .005, 9)
    G.objet(N('m_meV')); lathe(-.0, 0, 0, [(.0, 0)]*0 or [(.05, 0), (.105, .055), (.11, .06), (.10, .055), (0, .012)], 'cord', F3(22, 13, 8), L=9); [boule(.05*math.cos(a), .05*math.sin(a), .062+.012*(i % 2), .036, ('mie', 'mi2')[i % 2], (1.5, .8, .8), 10, 7) for i, a in enumerate(np.arange(5)*2*pi/5)]
    lathe(.26, .04, 0, [(.018, 0), (.020, .01), (.016, .05), (.018, .055)], 'bcl', 10, L=9); lathe(.26, .04, .053, [(.019, 0), (.017, .016), (0, .020)], 'in3', 10, L=9); lathe(.31, .0, 0, [(.018, 0), (.020, .01), (.016, .05), (.018, .055)], 'bbr', 10, L=9); lathe(.31, .0, .053, [(.019, 0), (.017, .016), (0, .020)], 'in3', 10, L=9); lathe(.28, -.09, 0, [(.028, 0), (.034, .01), (.034, .06), (.028, .07), (.030, .078)], 'jau', F3(16, 10, 7), L=9); lathe(.28, -.09, .076, [(.032, 0), (.032, .012), (0, .016)], 'rou', F3(16, 10, 7), L=9)
    # un petit vase et trois fleurs
    lathe(-.33, 0, 0, [(.024, 0), (.034, .03), (.024, .08), (.014, .11), (.020, .125)], 'por', F3(16, 10, 7), L=9); [(lisr([(-.33, 0, .10), (-.33+.02*math.cos(a), .02*math.sin(a), .17), (-.33+.045*math.cos(a), .045*math.sin(a), .22+.01*i)], .0022, 'sa2', 4, 3), boule(-.33+.045*math.cos(a), .045*math.sin(a), .225+.01*i, .010, 'oeu', nu=7, nv=5), LOIN or [boule(-.33+.045*math.cos(a)+.018*math.cos(b), .045*math.sin(a)+.018*math.sin(b), .224+.01*i, .011, 'bla', (1, 1, .35), 6, 4) for b in np.arange(7)*2*pi/7]) for i, a in enumerate((.3, 2.4, 4.5))]
    R = np.random.default_rng(9)
    G.objet(N('m_mf0')); plat_b(); nappe([[(x*(.052+.010*math.sin(a*3)), y, z) for x, y, z in ((0, 0, 0),)][:0] or [(-.03+r*(.050+.008*math.sin(a*3))*math.cos(a), .02+r*(.036+.005*math.cos(a*2))*math.sin(a), z) for a in np.linspace(0, 2*pi, 19)] for r, z in ((1, .010), (1.03, .020), (.95, .027), (0, .028))], 'via', L=9); [bx(-.07+q*.022, -.062+q*.022, .0, .045, .0275, .0290, 'noi', .0005, 9) for q in range(4)]
    for _ in range(F3(34, 22, 10)): a, x, y = R.uniform(0, 3.1), R.normal(.045, .020), R.normal(-.035, .022); l = R.uniform(.018, .030); d = np.array((math.cos(a), math.sin(a), R.uniform(-.2, .3)))*l; p = np.array((x, y, .018+R.uniform(0, .022))); tube([tuple(p-d), tuple(p+d)], .0042, 'fri', 4, L=9)
    buisson_s(-.045, -.055, .018, .030, R)
    G.objet(N('m_mf1')); plat_b(); boule(-.035, .025, .026, .040, 'pou', (1.25, .85, .62), 14, 9); lisr([(.0, .045, .03), (.03, .062, .034), (.058, .078, .036)], [.018, .009, .007], 'pou', 8, 4); boule(.062, .081, .036, .009, 'pap', nu=7, nv=5); nappe([[(.045+r*.040*math.cos(a), -.030+r*.034*math.sin(a), z+.003*math.sin(a*4)) for a in np.linspace(0, 2*pi, 15)] for r, z in ((1.1, .010), (1, .026), (.6, .036), (0, .032))], 'pur', L=9); [boule(R.normal(-.045, .016), R.normal(-.050, .011), .016+R.uniform(0, .008), .0075, 'sa2', nu=6, nv=4) for _ in range(F3(30, 18, 8))]
    G.objet(N('m_mf2')); plat_b(); nappe([[(-.02+u*.075, .02+math.sin(v)*.030, .012+.022*abs(math.cos(v))*(1-.7*u*u)) for u in np.linspace(-1, 1, 11)] for v in np.linspace(-1.57, 1.57, 8)], 'oeu', double=True, L=9); [boule(.050+.018*math.cos(a), -.045+.018*math.sin(a), .020, .015, 'tom', (1, 1, .7), 9, 6) for a in (.3, 2.4, 4.5)]; buisson_s(-.030, -.050, .020, .042, R); [boule(-.05+q*.03, .02, .037, .003, 'sa2', nu=5, nv=3) for q in range(4)]
def plat_b(): lathe(0, 0, 0, [(.070, 0), (.078, .006), (.128, .018), (.130, .021), (.127, .022), (.080, .011), (0, .009)], 'por', F3(28, 16, 9), L=9)
def couvert(x, y): lisr([(x, y-.095, .003), (x, y-.02, .005), (x, y+.03, .008), (x, y+.05, .006)], [.005, .0035, .0032, .004], 'in3', 5, 3); [tube([(x+q*.0045, y+.050, .006), (x+q*.0045, y+.095, .008)], .0014, 'in3', 4, L=9) for q in (-1.5, -.5, .5, 1.5)]; bx(x-.008, x+.008, y+.044, y+.054, .004, .008, 'in3', .001, 9)
def couteau(x, y): bx(x-.007, x+.007, y-.10, y-.005, .001, .008, 'in3', .003, 9); bx(x-.009, x+.006, y-.005, y+.10, .003, .005, 'in3', .001, 9)
def mess(): salle(); cuisine(); bas(); courette(); mobiles()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; mess()
SANS_FOND = True
vus = set(); ajoute_ = G.add   # (256 couleurs au plus dans un fichier : on ne garde que celles qui servent)
def note(V, F, m, *a, **k): vus.add(m); return ajoute_(V, F, m, *a, **k)
G.add = note; tout(True); G.objs.clear(); LAMPES.clear(); tout(False); G.add = ajoute_
for m_ in [m for m in MAT if m not in vus]: del MAT[m_]
if __name__ == '__main__': finition('mess', sols={n: None for n in G.objs}, r_l=.05, clair=.14)

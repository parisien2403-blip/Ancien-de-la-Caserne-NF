# (10.564) Le lycée Lamartine, 121 rue du Faubourg-Poissonnière, d'après photos : l'hôtel bas à onze travées de persiennes, son comble d'ardoise, le portail et sa plaque de marbre ; à sa gauche l'annexe du n° 119 en briques de deux couleurs ; les barrières du trottoir
#   python lamartine_f.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade, -y devant (la rue), z en haut
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/cadet2.py').read().split("\nW1, N1 = ")[0])
_f = open(_d+'/memphis_f.py').read(); exec(_f[_f.index("def pave("):_f.index("def touches(")])
for n, c, k in (('lcr', '#f3ecdc', dict(tex='taille', ech=3.4)), ('lcr2', '#e9e0cc', dict(tex='taille', ech=2.6)), ('ljo', '#c4b9a2', {}), ('lpl', '#6f6c69', dict(tex='taille', ech=2.2)), ('lsd', '#8d8880', {}), ('lvo', '#dfdfd7', {}), ('lvo2', '#b4b5ad', {}), ('lbl', '#eeece4', {}), ('lvi', '#5a6a74', dict(refl=.5, rough=.12)), ('lri', '#efe8d6', {}), ('lar', '#4a515c', dict(refl=.15, rough=.5)), ('lar2', '#3b414b', {}), ('lar3', '#5a616c', {}), ('lzi', '#8b9298', dict(refl=.2, rough=.5)),
    ('lfe', '#3a3d40', {}), ('lbr', '#4a4039', {}), ('lpv', '#2a4f40', dict(refl=.12, rough=.5)), ('lpv2', '#345f4d', dict(refl=.12, rough=.5)), ('lma', '#7a3a2c', dict(refl=.3, rough=.3)), ('lor', '#d9ae55', {}), ('lem', '#1f3f86', {}), ('lno', '#2a2c2e', dict(refl=.3, rough=.3)), ('lpa', '#efe9d8', {}), ('lbo', '#5a4a3f', {}), ('dbb', '#23408e', {}), ('dbr', '#c0202a', {}), ('ltu', '#d5cebd', {}),
    ('ajb', '#dfc493', dict(tex='assise', ech=1.35)), ('arb', '#bd6c50', dict(tex='assise', ech=1.35)), ('ajb2', '#d9b079', {}), ('arb2', '#ad5c42', {}), ('acr', '#f3e4bd', dict(tex='taille', ech=3.4)), ('apl', '#cdbfa3', dict(tex='taille', ech=2.4)), ('apv', '#2d5a4f', {}), ('cha', '#f3d79b', {})): mat(n, c, **k)
W = 32.92; A, B = -W/2, W/2; SER = 'LiberationSerif-Bold.ttf'; SAN = 'LiberationSans-Bold.ttf'; ZB, ZE, ZT = 3.45, 7.75, 10.75; PO = 2.65
VOL = [-15.35, -12.8, -9.15, -6.2, -3.1, -.25, PO, 6.0, 8.1, 10.8, 13.85]
def mur(x0, x1, z0, z1, O, m, y=0, p=.34, ja=None, jm='ljo', emb=None):   # un pan de mur percé ; O : (a, b, bas, haut) de gauche à droite ; ja : le pas des joints d'assise
    O = sorted(O); X = [x0]+[v for o in O for v in o[:2]]+[x1]; seg = [(X[2*i], X[2*i+1], z0, z1) for i in range(len(O)+1)]+[(a, b, z0, q) for a, b, q, r in O]+[(a, b, r, z1) for a, b, q, r in O]
    for a, b, c, d in seg:
        if b-a > .01 and d-c > .01: G.add([(a, y, c), (b, y, c), (b, y, d), (a, y, d)], [np.array([[0, 1, 2, 3]])], m, L=1.2)
    for a, b, q, r in O:
        for P in ([(a, y, q), (a, y+p, q), (a, y+p, r), (a, y, r)], [(b, y+p, q), (b, y, q), (b, y, r), (b, y+p, r)], [(a, y+p, r), (b, y+p, r), (b, y, r), (a, y, r)][::1], [(a, y, q), (b, y, q), (b, y+p, q), (a, y+p, q)]): G.add(P, [np.array([[0, 1, 2, 3]])], emb or m, L=1.2)
    if ja and not LOIN:
        for z in np.arange(z0+ja, z1-.1, ja):
            for i in range(len(O)+1): X[2*i+1]-X[2*i] > .05 and pave(X[2*i], X[2*i+1], y-.003, z, z+.012, jm)
            for a, b, q, r in O:
                if z < q-.02 or z > r+.02: pave(a, b, y-.003, z, z+.012, jm)
def panneau_(a, b, z0, z1, y, m, L=.42): G.add([(a, y, z0), (b, y, z0), (b, y, z1), (a, y, z1)], [np.array([[0, 1, 2, 3]])], m, L=9 if LOIN else L)   # un panneau coupé fin : la lumière s'y pose bien
def lame_v(c, z, w, h, y, pas=.075):   # un vantail de persienne : le cadre, les lames ; le bas plein en lames serrées
    if LOIN: bt(c-w/2, c+w/2, y, y+.045, z, z+h, 'lvo'); return
    [bt(p-.03, p+.03, y, y+.045, z, z+h, 'lvo') for p in (c-w/2+.03, c+w/2-.03)]; [bt(c-w/2+.002, c+w/2-.002, y-.004, y+.041, q+.002, q+e-.004, 'lvo') for q, e in ((z, .08), (z+h*.30, .10), (z+h-.08, .08))]; panneau_(c-w/2+.03, c+w/2-.03, z, z+h, y+.030, 'lvo2')
    for q in np.arange(z+.10, z+h-.10, pas if not MOB else pas*1.7):
        if abs(q-z-h*.30-.04) > .06: nappe([[(p, y+e, q+f) for p in (c-w/2+.05, c+w/2-.05)] for e, f in ((.008, 0), (.027, .05))], 'lvo', vers=(0, -1, .5), L=9)
def croisee(x, z, w, h, y, imp=None):   # la fenêtre : le dormant, deux vantaux à petits bois, l'imposte
    panneau_(x-w/2, x+w/2, z, z+h, y+.055, 'lvi'); [bt(p-.035, p+.035, y, y+.06, z, z+h, 'lbl') for p in (x-w/2+.035, x, x+w/2-.035)]; [bt(x-w/2+.002, x+w/2-.002, y-.004, y+.056, q+.002, q+.058, 'lbl') for q in (z, z+h-.06)+((z+imp,) if imp else ())]
    LOIN or [bt(x-w/2, x+w/2, y+.02, y+.05, q, q+.03, 'lbl') for q in np.linspace(z, z+(imp or h), 4)[1:-1]]; [panneau_(*sorted((x+s*w*.08, x+s*w*.46)), z+.05, z+h-.05, y+.050, 'lri') for s in S2]
def grille(a, b, z0, z1, y=-.02, m='lfe'):   # les barreaux de fer
    n = max(3, round((b-a)/.135)); [tube([(a+(b-a)*(i+.5)/n, y, z0), (a+(b-a)*(i+.5)/n, y, z1)], .012, m, 4, L=9) for i in range(0, n, 2 if LOIN else 1)]; LOIN or [bt(a, b, y-.012, y+.012, q, q+.03, m) for q in np.linspace(z0+.18, z1-.18, 4)]
def porte_p(a, b, h, m='lbr', p=.30):   # une porte de service
    panneau_(a, b, 0, h, p, m); LOIN or [bt(c-w_/2, c+w_/2, p-.02, p, z, z+k, m) for c, w_ in (((a+b)/2-(b-a)/4, (b-a)*.34), ((a+b)/2+(b-a)/4, (b-a)*.34)) for z, k in ((.25, .55), (.95, h-1.15))]; LOIN or bt((a+b)/2-.01, (a+b)/2+.01, p-.03, p, .05, h, 'lno'); LOIN or boule((a+b)/2+.08, p-.05, 1.05, .035, 'lor', nu=8, nv=5)
def rdc():
    F = [(-13.4, -12.5, .95, 2.70), (-10.0, -8.80, .95, 2.70), (-2.05, -.80, .90, 2.75), (6.72, 7.95, .85, 2.78), (10.05, 11.35, .85, 2.78), (13.1, 14.4, .85, 2.78)]; D = [(-16.3, -14.1, 0, 2.72), (-7.1, -5.7, 0, 2.80)]; P = (PO-1.42, PO+1.42, 0, 3.02)
    mur(A, B, 0, ZB, F+D+[P], 'lcr', ja=.46, emb='lcr2')
    X = [A, D[0][0], D[0][1], D[1][0], D[1][1], P[0]-.30, P[1]+.30, B]; [bt(X[2*i], X[2*i+1], -.03, 0, 0, .62, 'lpl') for i in range(4)]
    for a, b, q, r in F:
        c, w = (a+b)/2, b-a; croisee(c, q, w, r-q, .26, None); grille(a, b, q, r, .08); bt(a-.10, b+.10, -.07, .30, q-.09, q, 'lcr2')
        if not LOIN: [G.add([(c+s*w*.5*t, -.004, r+.02), (c+s*(w*.5*t+.02), -.004, r+.02), (c+s*(w*.62*t+.02), -.004, r+.42), (c+s*w*.62*t, -.004, r+.42)], [np.array([[0, 1, 2, 3]] if s > 0 else [[3, 2, 1, 0]])], 'ljo', L=9) for s in S2 for t in (.35, 1.)]   # les claveaux
    porte_p(*D[0][:2], 2.72); porte_p(*D[1][:2], 2.80); bt(D[1][0]-.05, D[1][1]+.05, -.30, .3, 0, .16, 'lpl')
    LOIN or bt(11.5, 12.4, -.034, -.03, .12, .48, 'lno')   # le soupirail
    # le portail : l'encadrement mouluré, l'arc aplati, les deux vantaux à panneaux
    a, b = P[:2]; zs = 2.72; n = F3(19, 11, 6); T = np.linspace(-1, 1, n); arc = lambda t, e: (PO+(1.42+e)*t, zs+(.30+e*.8)*(1-t*t)**.5 if abs(t) < 1 else zs)
    G.add([(a, 0, zs)]+[(arc(t, 0)[0], .02, arc(t, 0)[1]) for t in T]+[(b, .02, zs), (b, .02, 3.03), (a, .02, 3.03)], [np.array([[0, i+1, i+2] for i in range(0, 0)] or [[0, 1, 2]])], 'lcr2', L=9)
    for i in range(n-1):   # le tympan plein au-dessus de l'arc, l'ébrasement
        (x0, z0), (x1, z1) = arc(T[i], 0), arc(T[i+1], 0); G.add([(x0, .01, z0), (x1, .01, z1), (x1, .01, 3.03), (x0, .01, 3.03)], [np.array([[0, 1, 2, 3]])], 'lcr2', L=9); G.add([(x0, .34, z0), (x1, .34, z1), (x1, .01, z1), (x0, .01, z0)], [np.array([[0, 1, 2, 3]])], 'lcr2', L=9)
        for e0, e1, s in ((.02, .14, .06), (.14, .27, .10)):
            (p0, q0), (p1, q1), (p2, q2), (p3, q3) = arc(T[i], e0), arc(T[i+1], e0), arc(T[i+1], e1), arc(T[i], e1); G.add([(p0, -s, q0), (p1, -s, q1), (p2, -s, q2), (p3, -s, q3)], [np.array([[0, 1, 2, 3]])], 'lcr2', L=9); G.add([(p3, -s, q3), (p2, -s, q2), (p2, 0, q2), (p3, 0, q3)], [np.array([[0, 1, 2, 3]])], 'lcr2', L=9); G.add([(p0, 0, q0), (p1, 0, q1), (p1, -s, q1), (p0, -s, q0)], [np.array([[0, 1, 2, 3]])], 'lcr2', L=9)
    for s in S2:
        for e0, e1, q in ((.0, .14, .06), (.14, .27, .10)): bt(PO+s*(1.42+e0), PO+s*(1.42+e1), -q, .0, 0, zs, 'lcr2')
        bt(PO+s*1.40, PO+s*1.75, -.13, 0, 0, .40, 'lpl'); tube([(PO+s*1.40, -.16, .0), (PO+s*1.30, -.24, .20), (PO+s*1.40, -.16, .42)], .035, 'lfe', 6, L=9)   # les chasse-roues
        c = PO+s*.71; panneau_(c-.70, c+.70, .03, 3.02, .24, 'lpv')
        if LOIN: continue
        for z, h, w in ((.22, .72, 1.02), (1.10, 1.18, 1.02), (2.40, .26, 1.02)):
            bt(c-w/2, c+w/2, .215, .24, z, z+h, 'lpv2', .012); bt(c-w/2+.07, c+w/2-.07, .205, .216, z+.07, z+h-.07, 'lpv', .01); h > .5 and bt(c-w/2+.16, c+w/2-.16, .185, .206, z+.16, z+h-.16, 'lpv2', .02)
        lathe(c, .20, 1.02, [(.0, 0), (.05, .01), (.05, .04), (0, .05)], 'lor', 10, L=9); bt(c-.68, c+.68, .20, .24, .03, .16, 'lpv2')
    bt(PO-.035, PO+.035, .19, .25, .03, 3.02, 'lpv2'); LOIN or bt(PO+.42, PO+.72, .195, .21, 1.30, 1.37, 'lor')
    # le tableau d'affichage, le numéro, les plaques
    bt(-.08, .62, -.06, 0, 1.12, 2.02, 'lvo2'); bt(-.03, .57, -.065, -.055, 1.17, 1.97, 'lpa')
    if not LOIN:
        [(bt(x, x+w, -.069, -.064, z, z+h, 'lbl'), [pave(x+.03, x+w-.03-(.05 if k % 3 == 2 else 0), -.0705, z+h-.05-k*.035, z+h-.04-k*.035, 'lsd') for k in range(int(h/.035)-2)]) for x, w, z, h in ((0, .24, 1.52, .38), (.30, .22, 1.58, .32), (.02, .22, 1.20, .28), (.29, .25, 1.20, .33))]
        bt(4.72, 5.0, -.015, 0, 2.70, 2.90, 'lem'); lettres('121', 4.86, -.018, 2.745, .11, .002, 'lbl', SAN)
        bt(4.72, 5.12, -.02, 0, 1.52, 1.80, 'lno'); lettres('CITÉ SCOLAIRE', 4.92, -.022, 1.70, .035, .001, 'lor', SER); lettres('LAMARTINE', 4.92, -.022, 1.60, .05, .001, 'lor', SER)
        bt(5.22, 6.02, -.025, 0, 2.35, 2.85, 'lno'); [lettres(t, 5.62, -.027, 2.75-i*.075, .036, .001, 'lor', SER) for i, t in enumerate(('ANCIEN HÔTEL', 'DU XVIIIe SIÈCLE', 'LYCÉE DE JEUNES FILLES', 'DEPUIS 1893'))]
    for x, r in ((-12.15, .075), (4.52, .07)): tube([(x, -.11, .0), (x, -.11, 2.6)], r+.012, 'ltu', 9, L=9); tube([(x, -.11, 2.6), (x, -.11, ZE)], r, 'ltu', 9, L=9); LOIN or [tube([(x, -.11, z), (x, -.11, z+.05)], r+.03, 'ltu', 9, L=9) for z in (.9, 2.6, 4.4, 6.2)]
def etage():
    w, h = 1.10, 2.72; z = 3.98; O = [(x-w/2, x+w/2, z if x != PO else 4.62, z+h) for x in VOL]; mur(A, B, ZB, ZE, O, 'lcr', ja=.46, emb='lcr2')
    LOIN or [(pave(x-.006, x+.006, -.003, z+(0 if k % 2 else .46), z+(.46 if k % 2 else .92), 'ljo')) for k, z in enumerate(np.arange(ZB+.32, ZE-.5, .46)) for x in (A+.35+.25*(k % 2), B-.35-.25*(k % 2))]
    # le bandeau entre les étages, coupé par la table du portail ; la corniche, le chéneau
    for a, b in ((A, B),): bande(a, b, [(0, 3.42), (.05, 3.46), (.05, 3.56), (.12, 3.62), (.15, 3.70), (.15, 3.75), (0, 3.80)], 'lcr2'); bande(a, b, [(0, ZE-.22), (.05, ZE-.18), (.05, ZE-.08), (.16, ZE+.02), (.26, ZE+.14), (.26, ZE+.20), (0, ZE+.24)], 'lcr2')
    tube([(A, -.30, ZE+.27), (B, -.30, ZE+.27)], .085, 'lzi', 8, L=9)
    for i, x in enumerate(VOL):
        a, b, q, r = x-w/2, x+w/2, O[i][2], O[i][3]
        if i == 10 or i == 7: croisee(x, q, w, r-q, .16, (r-q)*.72); [lame_v(x+s*(w*.75+.03), q, w/2, r-q, -.05) for s in S2]; bt(a, b, .05, .09, q, q+.55, 'lvo') if LOIN else lame_v(x, q, w-.02, .62, .04)
        else: [lame_v(x+s*w/4, q, w/2-.012, r-q, .02) for s in S2]
        if not LOIN: bt(a-.03, b+.03, -.05, .02, q-.05, q, 'lcr2'); [bt(x+s*(w/2+.06)-.02, x+s*(w/2+.06)+.02, -.06, 0, z+.75, z+.79, 'lfe') for s in S2]
        if i in (3, 4, 5) and not LOIN: [tube([(a-.1, -.07, q+k), (b+.1, -.07, q+k)], .014, 'lfe', 5, L=9) for k in (.62, .78)]
    # la table de marbre du lycée : deux consoles, la corniche, la plaque rouge et ses lettres d'or
    x0, x1 = PO-1.62, PO+1.62; bt(x0+.05, x1-.05, -.10, 0, 3.78, 4.42, 'lcr2'); bande(x0-.06, x1+.06, [(0, 4.40), (.12, 4.42), (.14, 4.47), (.22, 4.52), (.22, 4.57), (0, 4.62)], 'lcr2'); bt(x0+.36, x1-.36, -.125, -.09, 3.86, 4.36, 'lma')
    for s in S2:
        if not LOIN: G.add([(PO+s*u, -.17, v) for u, v in ((1.30, 4.40), (1.56, 4.40), (1.50, 4.12), (1.62, 3.82), (1.34, 3.82))], [np.arange(5)[None][:, ::-s]], 'lcr2', L=9)
        bt(PO+s*1.34, PO+s*1.54, -.165, -.09, 3.80, 4.40, 'lcr2')
    if LOIN: pave(x0+.55, x1-.55, -.128, 4.03, 4.20, 'lor')
    else: lettres('LYCÉE LAMARTINE', PO, -.127, 4.0, .225, .012, 'lor', SER, .88); [tube([(PO+s*1.18, -.125, 3.94), (PO+s*1.18, -.14, 3.94)], .02, 'lor', 6, L=9) for s in S2]
def drapeaux():
    bt(PO-.10, PO+.10, -.12, 0, 5.85-.0, 6.0, 'lfe') ; c = (PO, -.12, 5.92)
    for s in S2:
        e = (PO+s*.95, -1.0, 7.35); tube([c, e], .022, 'lfe', 6, L=9); boule(*e, .045, 'lor', nu=8, nv=5)
        n = F3(9, 7, 4); d = np.array(e)-np.array(c); d = d/np.linalg.norm(d); f = np.array([s*.10, -.05, -.98])   # le drapeau tombe le long de la hampe
        for k, m in enumerate(('dbb', 'lbl', 'dbr')): nappe([[tuple(np.array(e)-d*(.06+.95*v)+f*((k+t)/3*.95)*(1-.25*v)+np.array([.07*math.sin(5*((k+t)/3)+3*v), .05*math.cos(6*((k+t)/3)+2*v), 0])) for v in np.linspace(0, 1, n)] for t in np.linspace(0, 1, 4)], m, double=True, L=9)
    # la lanterne sur sa crosse, à gauche du portail
    x = -7.7; tube([(x, 0, 5.0), (x, -.10, 5.0)], .05, 'lfe', 7, L=9); lisr([(x, -.10, 4.85), (x, -.16, 5.4), (x, -.22, 6.2), (x, -.55, 6.75), (x, -1.15, 6.80)], .032, 'lfe', 6, 4); lathe(x, -1.35, 6.62, [(.20, 0), (.24, .05), (.20, .16), (.08, .24), (0, .25)], 'lsd', 12, L=9)
def comble():
    y0, y1, z0 = .02, 1.15, ZE+.24; nappe([[(x, y, z) for x in np.linspace(A, B, 17)] for y, z in ((y0, z0), (y0+.55, z0+1.55), (y1, ZT))], 'lar', vers=(0, -1, .4), L=9)
    if not LOIN:   # les rangs d'ardoises
        for k, t in enumerate(np.arange(.06, .99, .075 if not MOB else .15)):
            f = lambda t: (float(np.interp(z0+(ZT-z0)*t, (z0, z0+1.55, ZT), (y0, y0+.55, y1))), z0+(ZT-z0)*t); (a, c), (b, d) = f(t), f(t+.012); nappe([[(x, y-.012, z) for x in (A, B)] for y, z in ((a, c), (b, d))], 'lar2', vers=(0, -1, .3), L=9)
            q = f(min(1, t+.075))
            for x in np.arange(A+.12+.14*(k % 2), B, .28 if not MOB else .56): G.add([(x, a-.010, c), (x+.012, a-.010, c), (x+.012, q[0]-.010, q[1]), (x, q[0]-.010, q[1])], [np.array([[0, 1, 2, 3]])], 'lar2' if (k*7+int(x*9)) % 5 else 'lar3', L=9)
    nappe([[(x, y, z) for x in np.linspace(A, B, 9)] for y, z in ((y1, ZT), (3.8, ZT+.75), (7.0, ZT-.2), (7.2, ZE))], 'lzi', vers=(0, .1, 1), L=9); bt(A, B, y1-.10, y1+.06, ZT-.06, ZT+.05, 'lzi'); LOIN or [tube([(x, y1, ZT+.05), (x, 3.8, ZT+.78)], .016, 'lzi', 3, L=9) for x in np.arange(A+.6, B, .9)]
    for s in S2: G.add([(s*W/2, y, z) for y, z in ((0, 0), (0, ZE+.2), (y0, z0), (y0+.55, z0+1.6), (y1, ZT+.05), (3.8, ZT+.80), (7., ZT-.1), (7.2, ZE), (7.2, 0))], [np.arange(9)[None][:, ::-s]], 'lcr2', L=9)
    for i, x in enumerate(VOL):   # les lucarnes à fronton cintré, leurs petites persiennes
        w, q, h = .82, ZE+.62, 1.45; yf = .02; n = F3(11, 7, 5); T = np.linspace(0, pi, n); ar = [(x-(w/2+.12)*math.cos(t), q+h+.26*math.sin(t)) for t in T]; C = [(x-w/2-.12, q-.12)]+ar+[(x+w/2+.12, q-.12)]
        nappe([[(u, y, v) for u, v in C] for y in (yf, 1.35)], 'lzi', vers=None, double=True, L=9)
        G.add([(u, yf, v) for u, v in C], [np.arange(len(C))[None][:, ::-1]], 'lbl', L=9)
        nappe([[(x+(u-x)*e, y, q+h-.02+(v-q-h)*e+(.05 if e > 1 else 0)) for u, v in ar] for e, y in ((.86, yf-.02), (.90, yf-.08), (1.12, yf-.10), (1.12, yf+.1))], 'lbl', vers=None, double=True, L=9)
        bt(x-w/2-.18, x+w/2+.18, -.12, .1, q-.16, q-.08, 'lbl')
        if i in (1, 4, 6, 9): [lame_v(x+s*w/4, q, w/2-.01, h-.04, yf-.05) for s in S2]
        else: croisee(x, q, w, h-.04, yf-.05, None); [lame_v(x+s*(w*.75+.02), q, w/2, h-.04, yf-.09) for s in S2]; LOIN or [tube([(x-w/2, -.10, q+k), (x+w/2, -.10, q+k)], .012, 'lfe', 4, L=9) for k in (.12, .48)]+[tube([(x-w/2+.05+j*(w-.1)/6, -.10, q+.12), (x-w/2+.05+j*(w-.1)/6, -.10, q+.48)], .008, 'lfe', 4, L=9) for j in range(7)]
    for x in (-9.6, 1.2, 12.4):   # les souches et leurs mitrons
        bt(x-.75, x+.75, 3.2, 3.8, ZT+.3, ZT+2.0, 'lcr2'); bt(x-.80, x+.80, 3.15, 3.85, ZT+1.9, ZT+2.02, 'lcr2'); LOIN or [lathe(x-.55+k*.36, 3.5, ZT+2.02, [(.11, 0), (.09, .40), (.12, .42), (0, .42)], 'arb2', 9, L=9) for k in range(4)]
WA = 21.13
def annexe():   # le n° 119 : briques jaunes et rouges, trois grandes baies, deux portes de fer, les arcs, le crépi jaune
    a0, b0 = -WA/2, WA/2; ZL, ZS, ZI = 2.85, 3.78, 5.25; D1 = (a0+.55, a0+2.65); D2 = (b0-2.75, b0-.65); u = (D2[0]-D1[1]-1.05)/3; BA = [(D1[1]+1.05+i*u, D1[1]+i*u+u) for i in range(3)]; BA = [(p, q) for p, q in BA]
    TR = [(D1, 0)]+[(b, 1) for b in BA]+[(D2, 0)]; bar = lambda z: 'arb' if any(abs(z-q) < .02 for q in ZR) else 'ajb'
    # le mur, rang par rang : une bande rouge toutes les cinq
    H = .20; nz = int(round(ZI/H)); [None]; X = [a0]+[v for (p, q), _ in TR for v in (p, q)]+[b0]
    for i in range(0, 27):
        z0 = i*H; z1 = min(ZI+.02, z0+H); red = i % 4 == 2 and i > 2; m = 'arb' if red else 'ajb'; e = .10
        if z0 >= ZI: break
        for k in range(len(TR)+1): p, q = X[2*k], X[2*k+1]; G.add([(p, 0, z0), (q, 0, z0), (q, 0, z1), (p, 0, z1)], [np.array([[0, 1, 2, 3]])], m, L=1.4); [G.add([(p_, 0 if s > 0 else .30, z0), (p_, .30 if s > 0 else 0, z0), (p_, .30 if s > 0 else 0, z1), (p_, 0 if s > 0 else .30, z1)], [np.array([[0, 1, 2, 3]])], m, L=9) for p_, s in ((q, 1), (p, -1))]
        for (p, q), _ in TR:   # l'allège, avec ses losanges
            if ZL+.16 <= z0+.01 < ZS-.02 or (_ and z0 < .72): G.add([(p, .05, z0), (q, .05, z0), (q, .05, min(z1, ZS-.10) if z0 > 1 else z1), (p, .05, min(z1, ZS-.10) if z0 > 1 else z1)], [np.array([[0, 1, 2, 3]])], 'ajb', L=1.4)
    for (p, q), g in TR:
        c, w = (p+q)/2, q-p
        if not LOIN:   # les losanges de brique rouge
            n = max(3, round(w/.44)); h = .055
            for j in range(n):
                x = p+w*(j+.5)/n
                for k in range(-3, 4):
                    z = 3.34+k*h; l = (3-abs(k))*.055+.05; [pave(x+s*(.055*(3-abs(k)))-.05, x+s*(.055*(3-abs(k)))+.05, .046, z, z+h-.008, 'arb2') for s in S2]
        bt(p-.12, q+.12, -.02, .28, ZL-.02, ZL+.16, 'lno'); bt(p-.05, q+.05, -.09, .3, ZS-.10, ZS, 'apl')   # le linteau de fer, l'appui
        # la baie du haut, son arc surbaissé, ses claveaux
        R = .62 if g else .50; n = F3(17, 11, 7); T = np.linspace(-1, 1, n); f = lambda t, e=0: (c+(w/2+e)*t, ZI+(R+e)*(1-abs(t)**2.2)**.62)
        for i in range(n-1):
            (x0, z0), (x1, z1), (x2, z2), (x3, z3) = f(T[i]), f(T[i+1]), f(T[i+1], .36), f(T[i], .36)
            if not LOIN and g: x2 = x1+(x2-x1)*1; 
            G.add([(x0, -.035, z0), (x1, -.035, z1), (x2, -.035, z2), (x3, -.035, z3)], [np.array([[0, 1, 2, 3]])], 'arb' if i % 2 == 0 else 'ajb', L=9); G.add([(x3, -.035, z3), (x2, -.035, z2), (x2, 0, z2), (x3, 0, z3)], [np.array([[0, 1, 2, 3]])], 'arb', L=9)
            G.add([(x0, .30, z0), (x1, .30, z1), (x1, -.035, z1), (x0, -.035, z0)], [np.array([[0, 1, 2, 3]])], 'ajb', L=9); G.add([(x0, 0, z0), (x1, 0, z1), (x1, 0, 6.6), (x0, 0, 6.6)], [np.array([[0, 1, 2, 3]])], 'acr', L=1.5)
            G.add([(x0, .27, ZS), (x1, .27, ZS), (x1, .27, z1), (x0, .27, z0)], [np.array([[0, 1, 2, 3]])], 'lvi', L=9)
            tube([(x0, .24, z0-.03), (x1, .24, z1-.03)], .04, 'lbl', 4, L=9)
        k = 4 if g else 2; [bt(p+w*j/k-(.05 if j % 2 == 0 else .035), p+w*j/k+(.05 if j % 2 == 0 else .035), .21, .27, ZS, f(max(-1, min(1, 2*j/k-1)))[1]-.02, 'lbl') for j in range(k+1)]; [bt(p, q, .205, .265, z+.002, z+.07, 'lbl') for z in (ZS, ZI-.10)]
        [panneau_(p+w*(j+(.12 if j % 2 == 0 else .42))/k, p+w*(j+(.58 if j % 2 == 0 else .88))/k, ZS+.1, ZI-.1, .262, 'lri') for j in range(k)]
        # le garde-corps bas de fonte
        [bt(p-.05, q+.05, -.10, -.06, z, z+.03, 'lno') for z in (ZS+.02, ZS+.26)]
        if not LOIN:
            m_ = int(w/.17); [tube([(p+w*(j+.5)/m_+.075*math.cos(t), -.08, ZS+.15+.10*math.sin(t)) for t in np.linspace(0, 2*pi, 9)], .008, 'lno', 3, L=9) for j in range(m_)]; [lisr([(c+s*w*.28, -.08, ZS), (c+s*w*.28, -.14, ZS-.14), (c+s*w*.28, 0, ZS-.20)], .012, 'lno', 4, 3) for s in S2]
        if g:   # la grande fenêtre du bas et sa cage de fer
            z0 = .80; panneau_(p, q, z0, ZL, .27, 'lvi'); [bt(p+w*j/4-(.06 if j % 2 == 0 else .035), p+w*j/4+(.06 if j % 2 == 0 else .035), .20, .27, z0, ZL, 'lbl') for j in range(5)]; [bt(p, q, .195, .265, z+.002, z+.07, 'lbl') for z in (z0, 2.28, ZL-.10)]; bt(p-.06, q+.06, -.06, .28, z0-.12, z0, 'apl')
            [panneau_(p+w*(j+.5)/4-.36, p+w*(j+.5)/4+.36, z0+.08, 1.62, .262, 'lri') for j in range(4)]
            y = -.16; n_ = round((w+.2)/.16); [tube([(p-.1+(w+.2)*j/n_, y, .66), (p-.1+(w+.2)*j/n_, y, ZL-.10), (p-.1+(w+.2)*j/n_, y-.0, ZL-.02)], .011, 'lfe', 4, L=9) for j in range(0, n_+1, 3 if LOIN else 1)]; [bt(p-.14, q+.14, y-.015, y+.015, z, z+.035, 'lfe') for z in (.68, .82, 1.74, 2.58)]
            for s in S2: [bt(c+s*(w/2+.12)-.015, c+s*(w/2+.12)+.015, y, 0, z, z+.035, 'lfe') for z in (.68, 1.74, 2.58)]; bt(c+s*w*.17-.022, c+s*w*.17+.022, y-.03, y+.01, .42, ZL+.05, 'lfe'); bt(c+s*w*.17-.02, c+s*w*.17+.02, y-.03, 0, .40, .44, 'lfe')
            LOIN or [tube([(p-.1+(w+.2)*(j+.5)/n_+.05*math.cos(t), y, 2.72+.045*math.sin(t)) for t in np.linspace(0, 2*pi, 7)], .007, 'lfe', 3, L=9) for j in range(n_)]
        else:   # la porte de fer forgé
            panneau_(p, q, 0, ZL, .26, 'apv'); [bt(x-.05, x+.05, .18, .26, 0, ZL, 'apv') for x in (p+.05, c, q-.05)]; [bt(p, q, .175, .255, z+.002, z+.08, 'apv') for z in (0, .62, 2.32, ZL-.10)]
            if not LOIN:
                [tube([(x, .20, .68), (x, .20, 2.32)], .012, 'apv', 5, L=9) for x in np.linspace(p+.12, q-.12, 15)]
                for s in S2:
                    k_ = c+s*w/4
                    for z, r in ((2.05, .17), (.92, .15), (1.5, .13), (.34, .14)): [lisr([(k_+e*r*1.2*(1-t)*math.cos(t*9), .185, z+r*1.2*(1-t)*math.sin(t*9)) for t in np.linspace(0, .85, 13)], .013, 'lno', 4, 1) for e in S2]; tube([(k_+r*1.35*math.cos(t), .19, z+r*1.35*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .012, 'lno', 4, L=9)
                boule(c+.10, .15, 1.1, .04, 'lor', nu=8, nv=5)
    # le crépi jaune : entre les arcs, puis l'acrotère à gradins
    for k in range(len(TR)+1): p, q = X[2*k], X[2*k+1]; G.add([(p, 0, ZI), (q, 0, ZI), (q, 0, 6.6), (p, 0, 6.6)], [np.array([[0, 1, 2, 3]])], 'acr', L=1.5)
    m1, m2 = BA[0][0]-.5, BA[2][0]-.5
    for a, b, z in ((a0, m1, 7.0), (m1, m2, 7.75), (m2, b0, 7.1)): bt(a, b, 0, .32, 6.6, z, 'acr'); bt(a-.05, b+.05, -.09, .40, z, z+.09, 'lzi'); 
    nappe([[(x, y, 6.75) for x in (a0, b0)] for y in (.3, 11.)], 'apl', vers=(0, 0, 1), L=9); [bt(s*(WA/2-.0), s*(WA/2-.2), .3, 11, 0, 6.95, 'acr') for s in S2]; bt(a0, b0, 10.8, 11, 0, 6.95, 'acr'); bt(a0, a0+9, 6.5, 11, 6.7, 7.4, 'lsd')
    if not LOIN:
        for k in range(4):   # les ancres de fer en fleur
            x = (X[2*k+2]+X[2*k+1])/2 if False else (TR[k][0][1]+TR[k+1][0][0])/2; z = 5.52; bt(x-.022, x+.022, -.05, 0, z-.24, z+.20, 'lno'); [boule(x+dx, -.05, z+dz, .05, 'lno', (1.1, .5, 1.1), 8, 5) for dx, dz in ((-.09, .08), (.09, .08), (0, .22), (0, -.22))]
        bt(D2[0]+.6, D2[0]+.95, -.02, .05, 3.30, 3.50, 'lem'); lettres('119', D2[0]+.775, -.024, 3.345, .11, .002, 'lbl', SAN); bt(D1[0]+.35, D1[1]-.35, .12, .17, 2.46, 2.74, 'lem'); lettres('LYCÉE LAMARTINE', (D1[0]+D1[1])/2, .115, 2.60, .085, .002, 'lbl', SAN); lettres('annexe', (D1[0]+D1[1])/2, .115, 2.50, .06, .002, 'lbl', SAN)
        x = D1[1]+.28; bt(x, x+.5, -.06, 0, 1.25, 1.95, 'lvo2'); bt(x+.04, x+.46, -.065, -.055, 1.29, 1.91, 'lpa')
def barriere():   # la barrière du trottoir : deux mètres, le cadre, la croix, le grillage
    r = .024; [tube([(s*.99, 0, -.05), (s*.99, 0, 1.02)], .034, 'lbr', 7, L=9) for s in S2]; [boule(s*.99, 0, 1.03, .044, 'lbr', nu=8, nv=5) for s in S2]; [bt(-.99, .99, -.022, .022, z, z+.04, 'lbr') for z in (.16, .94)]
    for s in S2: G.add([(s*.97, y, z) for y, z in ((-.018, .20), (-.018, .25))]+[(-s*.97, -.018, .94), (-s*.97, -.018, .89)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'lbr', L=9); G.add([(s*.97, .018, .20), (s*.97, .018, .25), (-s*.97, .018, .94), (-s*.97, .018, .89)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'lbr', L=9)
    for y in (-.02, .02): lathe_y0(0, y+.01, .57, [(.07, 0), (.07, .02), (0, .02)], 'lbr') if False else None
    if not LOIN: boule(0, 0, .57, .06, 'lbr', (1, .5, 1), 10, 6); [bt(x-.004, x+.004, -.004, .004, .2, .94, 'lbr') for x in np.arange(-.9, .95, .10 if not MOB else .2)]; [bt(-.97, .97, -.004, .004, z, z+.008, 'lbr') for z in np.arange(.30, .92, .12 if not MOB else .24)]
def potelet(): lathe(0, 0, 0, [(.075, 0), (.075, .10), (.052, .13), (.048, .98), (.06, 1.0), (.06, 1.03)], 'lbr', F3(12, 8, 6), L=9); boule(0, 0, 1.09, .068, 'lbl', nu=F3(12, 8, 6), nv=F3(7, 5, 4))
def allume():   # la loge du concierge
    a, b = 6.72, 7.95; [bt(a+.08+k*.60, a+.52+k*.60, .30, .305, .95, 2.70, 'cha') for k in range(2)]; lathe(-7.7, -1.35, 6.58, [(0, 0), (.15, .02), (.17, .06)], 'cha', 10, L=9)
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for CUR, fs in (('p_lam', (rdc, etage, comble, drapeaux)), ('p_ann', (annexe,)), ('p_bar', (barriere,)), ('p_pot', (potelet,)), ('lum_lam', (allume,))): G.objet(N(CUR)); [f() for f in fs]
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('lamartine_f', sols={'p_lam': 0, 'p_ann': 0}, vu=('lum_lam',), r_l=.06, clair=.0)

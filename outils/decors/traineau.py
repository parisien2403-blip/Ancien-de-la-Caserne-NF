# Le traîneau du Père Noël : la caisse rouge vernie aux volutes d'or, les patins, le velours capitonné, la hotte de toile et les paquets, la guirlande ; le renne (le corps, les jambes à part), son harnais à grelots ; les traits de cuir
#   python traineau.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os; _I = os.path.dirname(os.path.abspath(__file__)); exec(open(_I+'/commun.py').read()); _NO = open(_I+'/noel.py').read().split('\n')
for n, c, r, m in (('laque', '#a80f1a', .25, 0), ('laque2', '#6e0a12', .3, 0), ('or_', '#e3b04a', .3, .9), ('orf', '#a97a28', .4, .8), ('velours', '#8c1220', .85, 0), ('velours2', '#5e0a14', .9, 0), ('toile', '#b48a56', .95, 0), ('toile2', '#8c6638', .95, 0), ('corde', '#d8bc84', .9, 0), ('vert', '#1f4a2a', .9, 0), ('vert2', '#2f6a3c', .9, 0), ('rouge', '#b81624', .5, 0), ('rouge2', '#7a0c16', .5, 0), ('bleu', '#2a5aa8', .5, 0), ('creme', '#f2e6c8', .6, 0), ('blanc', '#f6f4ee', .7, 0), ('violet', '#6a3a8a', .5, 0), ('cuirn', '#3a1a12', .5, 0), ('cuirr', '#8a1a20', .5, 0), ('poil', '#7c5334', .9, 0), ('poilf', '#6a4529', .9, 0), ('poilc', '#b08c62', .9, 0), ('poilb', '#d9c6a6', .9, 0), ('bois', '#b99a70', .6, 0), ('boisf', '#8a6c48', .7, 0), ('sabot', '#241a14', .5, 0), ('oeil', '#120c08', .1, 0), ('truffe', '#2a1c18', .4, 0), ('nez', '#ff2a18', .2, 0), ('ours', '#b47a42', .95, 0)): mat(n, c, rough=r, metal=m)
exec('\n'.join(_NO[next(i for i, l in enumerate(_NO) if l.startswith('def noeud')):next(i for i, l in enumerate(_NO) if l.startswith('def chalet'))])); B = lambda x0, x1, y0, y1, z0, z1, m, b=.008: bx(x0, x1, y0, y1, z0, z1, m, b if not LOIN else 0, L=9)
S2 = (-1, 1); sin, cos = math.sin, math.cos; li_ = lambda P, n: np.array(courbe(P, n))
def argile(nom, b0, b1, pas, m, nf, f, quoi=None, os_=1):
    c = nom+str(pas)
    if c not in CP: g = Glaise(b0, b1, pas); f(g); CP[c] = g.peau(2)
    V, F = CP[c]; V, F = reduire(V, F, nf)
    if quoi is None: G.add(V, F, m, L=9); return
    K = quoi(V[F].mean(1)); [G.add(V, F[K == k], m[k], L=9) for k in range(len(m)) if (K == k).any()]
def spirale(x, y, z, r, s, m, e, t=1.7, a0=0.): lisr([(x, y+s*r*math.exp(-.24*u)*cos(u+a0), z+r*math.exp(-.24*u)*sin(u+a0)) for u in np.linspace(0, t*2*pi, F3(26, 16, 8))], [e, e*.45], m, F3(8, 6, 4), 1)
def paquet(x, y, z, a, b, h, m, r, rz=0):
    with G.at(x, y, z, rz=rz):
        B(-a, a, -b, b, 0, h, m, .008); B(-a-.004, a+.004, -.022, .022, -.002, h+.005, r, 0); B(-.022, .022, -b-.004, b+.004, -.002, h+.005, r, 0)
        for q in S2: lisr([(0, 0, h), (q*.05, -.02, h+.075), (q*.12, 0, h+.055), (q*.06, .02, h+.01), (0, 0, h)], [.010, .020, .024, .018, .010], r, F3(7, 5, 4), F3(5, 3, 1))
        boule(0, 0, h+.018, .022, r, nu=F3(9, 6, 4), nv=F3(6, 4, 3))
# ================================================================== le traîneau
FO = [(-1.02, 1.44), (-1.20, 1.46), (-1.34, 1.32), (-1.30, 1.08), (-1.12, .80), (-.84, .58), (-.40, .50), (.20, .48), (.78, .52), (1.12, .70), (1.28, 1.02), (1.36, 1.38), (1.50, 1.60)]   # le fond, de la crosse avant au dossier
HA = [(-1.02, 1.44), (-1.01, 1.40), (-.99, 1.30), (-.94, 1.17), (-.84, 1.04), (-.66, .95), (-.36, .92), (.02, .99), (.40, 1.17), (.76, 1.38), (1.06, 1.53), (1.30, 1.60), (1.50, 1.60)]   # le bord des flancs
def traineau():
    G.objet(N('traineau')); n = F3(4, 3, 1); P = li_([(0, *p) for p in FO], n); Q = li_([(0, *p) for p in HA], n); k = len(P); T = np.linspace(0, 1, F3(9, 6, 4)); la = lambda t, i: .60+.085*sin(pi*min(1, t*.86+.10))*sin(pi*i/(k-1))**.4
    pt = lambda q, i, t, e=0.: (q*(la(t, i)+e), P[i][1]+(Q[i][1]-P[i][1])*t, P[i][2]+(Q[i][2]-P[i][2])*t)
    for q in S2:
        nappe([[pt(q, i, t) for t in T] for i in range(k)], 'laque', vers=(q, 0, 0), L=9); nappe([[pt(q, i, t, -.035) for t in T] for i in range(k)], 'velours2', vers=(-q, 0, 0), L=9)
        lisr([pt(q, i, 1, -.014) for i in range(0, k, F3(1, 1, 1))], .030, 'or_', F3(10, 7, 4), 1); lisr([pt(q, i, 0, -.004) for i in range(k)], .024, 'or_', F3(9, 6, 4), 1)
        if not LOIN: lisr([pt(q, i, .84, .008) for i in range(int(k*.14), int(k*.93))], .0075, 'or_', 6, 1); lisr([pt(q, i, .15, .006) for i in range(int(k*.20), int(k*.88))], .0075, 'or_', 6, 1)
        with G.at(0, 0, 0):   # les volutes : la crosse, le grand rinceau du flanc, le dossier
            for (y, z, r, s, a0, e) in ((-.08, .735, .105, 1, 2.6, .017), (-.34, .725, .085, -1, 2.6, .015), (.30, .80, .120, 1, 2.9, .018), (.66, .95, .150, -1, .4, .019), (1.02, 1.20, .140, 1, 2.2, .018), (-.66, .78, .075, -1, 2.0, .014), (-1.13, 1.20, .085, 1, 1.2, .015)): spirale(q*(.694 if abs(y) < .9 else .672), y, z, r, s, 'or_', e, a0=a0)
            if not LOIN:
                for i, (y, z, a, l) in enumerate(((-.50, .70, .5, .13), (.10, .66, .3, .15), (.46, .74, .8, .15), (.86, 1.00, 1.0, .16), (-.22, .84, 2.6, .10), (.50, 1.02, .9, .14), (.16, .90, .5, .12), (1.16, 1.40, 1.2, .13))): u = (cos(a), sin(a)); lisr([(q*.690, y, z), (q*.708, y+u[0]*l*.5-u[1]*l*.14, z+u[1]*l*.5+u[0]*l*.14), (q*.690, y+u[0]*l, z+u[1]*l)], [.008, .024, .002], 'or_', 8, 5)
                etoile5 = [(q*.700, .92+.10*cos(pi/2+j*pi/5)*(1 if j % 2 == 0 else .42), .80+.10*sin(pi/2+j*pi/5)*(1 if j % 2 == 0 else .42)) for j in range(11)]; lisr(etoile5, .010, 'or_', 6, 1); boule(q*.698, .92, .80, .022, 'rouge', (.5, 1, 1), 9, 7)
    nappe([[(x*la(0, i), P[i][1], P[i][2]) for x in np.linspace(-1, 1, 7)] for i in range(k)], 'laque', vers=(0, -.3, -1), L=9); nappe([[(x*la(0, i), P[i][1]+.02, P[i][2]+.028) for x in np.linspace(-1, 1, 7)] for i in range(k)], 'velours2', vers=(0, .3, 1), L=9)
    for i, r in ((0, .030), (k-1, .036)): tube([(-.62, *Q[i][1:]), (.62, *Q[i][1:])], r, 'or_', F3(10, 7, 4), L=9); [boule(q*.65, *Q[i][1:], r*1.7, 'or_', nu=F3(12, 8, 5), nv=F3(8, 6, 4)) for q in S2]
    if not LOIN:   # l'avant : le soleil d'or, le nœud
        for j in range(9): a = pi*(.08+.84*j/8); p0, p1 = [(r*cos(a), -1.20-.10*(1-(r*sin(a))/.36), .96+r*sin(a)) for r in (.07, .26)]; lisr([p0, tuple((np.array(p0)+p1)/2+[0, -.03, 0]), p1], [.014, .020, .003], 'or_', 7, 4)
        boule(0, -1.27, .97, .062, 'or_', (1, .6, 1), 14, 10)
    # la banquette : l'assise et le dossier capitonnés, les clous d'or
    nx, ny = F3(37, 25, 9), F3(17, 11, 5); cap = lambda u, v: abs(sin(u*pi*6+v*pi*0)*sin(v*pi*3))**.55
    nappe([[(-.545+1.09*u, -.18+.62*v, .845+.045*cap(u, v)+.03*sin(pi*v)) for u in np.linspace(0, 1, nx)] for v in np.linspace(0, 1, ny)], 'velours', vers=(0, 0, 1), L=9); nappe([[(-.55+1.1*u, -.185, .60+.26*v) for u in (0, 1)] for v in (0, .5, 1)], 'velours2', vers=(0, -1, 0), L=9)
    top = lambda u: 1.62+.13*sin(pi*u); nappe([[(-.55+1.1*u, .42+.20*v-.050*cap(u, v), .86+(top(u)-.86)*v) for u in np.linspace(0, 1, nx)] for v in np.linspace(0, 1, ny)], 'velours', vers=(0, -1, 0), L=9); nappe([[(-.55+1.1*u, .49+.17*v, .60+(top(u)-.60)*v) for u in np.linspace(0, 1, 9)] for v in np.linspace(0, 1, 5)], 'laque', vers=(0, 1, 0), L=9); lisr([(-.56, .62, .95), (-.57, .64, 1.60)]+[(-.55+1.1*u, .635, top(u)+.012) for u in np.linspace(0, 1, 9)]+[(.57, .64, 1.60), (.56, .62, .95)], .026, 'or_', F3(9, 6, 4), F3(3, 2, 1))
    LOIN or [boule(-.55+1.1*(i+.5*(j % 2 == 0))/6, .42+.20*j/3-.004, .86+(1.68-.86)*j/3, .014, 'or_', nu=7, nv=5) for j in (1, 2) for i in range(1, 6)]
    # les patins : deux lames d'or qui s'enroulent, les jambes ouvragées, les traverses
    for q in S2:
        x = q*.56; PA = [(x, -1.52, .72), (x, -1.62, .60), (x, -1.80, .62), (x, -1.90, .44), (x, -1.78, .20), (x, -1.46, .06), (x, -.9, .025), (x, 0, .02), (x, .9, .025), (x, 1.40, .06), (x, 1.62, .17)]; lisr(PA, [.018, .026, .034, .036, .036, .034, .034, .034, .034, .030, .014], 'or_', F3(10, 7, 4), F3(7, 4, 2)); lisr([(p[0], p[1], p[2]-.028) for p in PA[4:]], .014, 'orf', F3(6, 5, 3), F3(6, 3, 1))
        for y in (-.86, -.02, .84):
            z1 = .52 if y > -.5 else .60; lisr([(x, y-.16, .04), (x, y-.05, .22), (x+q*.02, y, z1)], .022, 'or_', F3(8, 6, 4), F3(5, 3, 1)); lisr([(x, y+.16, .04), (x, y+.05, .22), (x+q*.02, y, z1)], .022, 'or_', F3(8, 6, 4), F3(5, 3, 1)); LOIN or [spirale(x, y+w*.17, .30, .070, w, 'or_', .011, 1.3, 2.4) for w in S2]; boule(x, y, .24, .034, 'or_', nu=F3(10, 7, 4), nv=F3(7, 5, 3))
        lisr([(x, -1.50, .10), (x, -1.32, .34), (x*1.02, -1.16, .78)], .020, 'or_', F3(8, 6, 4), F3(5, 3, 1))
    for y in (-1.46, -.02, .84): tube([(-.56, y, .075 if y < -1 else .22), (.56, y, .075 if y < -1 else .22)], .018, 'orf', F3(7, 5, 3), L=9)
    # les deux lanternes de cuivre à l'avant (la flamme est au jeu)
    for q in S2:
        with G.at(q*.79, -.80, 1.02): lisr([(-q*.13, .04, -.02), (-q*.05, 0, -.045), (0, 0, -.03)], .012, 'or_', F3(7, 5, 3), F3(4, 2, 1)); lathe(0, 0, -.04, [(0, 0), (.045, .01), (.060, .035), (.060, .05)], 'or_', F3(14, 9, 6), L=9); boule(0, 0, .105, .050, 'creme', (1, 1, 1.5), F3(12, 8, 5), F3(9, 6, 4)); [tube([(.058*cos(a), .058*sin(a), .01), (.058*cos(a), .058*sin(a), .20)], .006, 'or_', 4, L=9) for a in np.arange(6)*pi/3]; lathe(0, 0, .20, [(.074, 0), (.066, .02), (.040, .05), (.026, .065), (.030, .08), (.012, .10), (.016, .115), (0, .125)], 'or_', F3(14, 9, 6), L=9)
    # la guirlande de sapin sur les bords, les nœuds
    for q in S2: guirlande([(q*.67, -.62, .96), (q*.71, -.36, .87), (q*.72, -.06, .97), (q*.72, .16, .98), (q*.72, .40, 1.14), (q*.71, .66, 1.24), (q*.68, .92, 1.47), (q*.66, 1.24, 1.58)], .040, 150)
    with G.at(0, -1.33, 1.34, rx=-.15): noeud(0, 0, 0, .17)
    for q in S2:
        with G.at(q*.74, -.06, .98, rz=q*pi/2): noeud(0, 0, 0, .10)
    # la hotte et les paquets, derrière le dossier
    argile('hotte', (-.62, .52, .50), (.62, 1.50, 2.36), .020 if not MOB else .032, ('toile', 'corde'), F3(9000, 3200, 700), hotte, lambda C: ((np.abs(C[:, 2]-2.02-.05*np.sin(C[:, 0]*5)) < .035) & (np.hypot(C[:, 0]-.02, C[:, 1]-1.0) < .27)).astype(int))
    for a in ((.40, .84, 1.50, .13, .11, .20, 'bleu', 'blanc', .3), (-.42, .82, 1.48, .12, .12, .24, 'vert2', 'rouge', -.2), (.46, 1.16, 1.42, .12, .13, .16, 'creme', 'rouge', -.35), (-.45, 1.16, 1.44, .13, .10, .15, 'violet', 'or_', .25), (.06, .98, 2.14, .11, .11, .17, 'rouge', 'or_', .5), (-.17, 1.03, 2.10, .08, .08, .22, 'blanc', 'vert2', -.3), (.40, .85, 1.72, .08, .08, .10, 'rouge', 'blanc', .8)): paquet(*a)
    # l'ours qui dépasse, le sucre d'orge
    with G.at(.20, .84, 2.12, rz=.25, rx=-.1):
        boule(0, 0, .02, .105, 'ours', (1, .9, 1), F3(16, 10, 6), F3(11, 7, 4)); boule(0, -.02, .17, .088, 'ours', (1.05, .95, .95), F3(16, 10, 6), F3(11, 7, 4)); boule(0, -.092, .150, .038, 'poilc', (1.1, .8, .85), F3(11, 7, 4), F3(8, 5, 3)); boule(0, -.125, .165, .012, 'oeil', nu=7, nv=5); [(boule(q*.072, .0, .245, .034, 'ours', (1, .6, 1), F3(10, 7, 4), F3(7, 5, 3)), boule(q*.034, -.090, .195, .0095, 'oeil', nu=7, nv=5), boule(q*.115, -.04, .06, .036, 'ours', (.9, 1, 1.5), F3(9, 6, 4), F3(7, 5, 3))) for q in S2]
    SU = li_([(-.30, .92, 2.02), (-.33, .90, 2.32), (-.31, .88, 2.43), (-.23, .86, 2.45), (-.18, .85, 2.36)], F3(6, 4, 2)); [tube([tuple(a), tuple(b)], .020, 'rouge' if i % 2 else 'blanc', F3(8, 6, 4), L=9) for i, (a, b) in enumerate(zip(SU, SU[1:]))]
def hotte(g):
    g.ell((0, 1.0, 1.15), (.46, .33, .46), .10); g.ell((.03, 1.0, 1.55), (.41, .31, .40), .14); g.cone((.02, 1.0, 1.80), (.02, 1.0, 1.98), .27, .19, .08); g.cone((.02, 1.0, 2.02), (.02, 1.0, 2.16), .185, .265, .02); g.ell((.02, 1.0, 2.22), (.21, .21, .14), .02, creuse=True)
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); A = np.arctan2(Y-1.0, X-.02); g.D = (g.D+.014*np.sin(A*9+Z*3)*np.exp(-((Z-1.92)/.18)**2)+.010*np.sin(A*5+Z*9+1)*np.exp(-((Z-1.3)/.4)**2)).astype('f4')
    for k in (0, 1): g.meche([(.02+.225*cos(a), 1.0+.225*sin(a), 2.00+.045*k+.012*sin(a)) for a in np.linspace(0, 2*pi, 13)], .026, .008, 3)
# ================================================================== le renne : au garrot 1,12 m ; les pivots des jambes en (±.13, -.40, .80) et (±.13, .42, .84)
def renne():
    G.objet(N('renne')); pas = .0150 if not MOB else .026
    def corps(g):
        E, C, M = g.ell, g.cone, g.meche; E((0, -.36, .92), (.185, .28, .255), .06); E((0, .02, .90), (.200, .40, .225), .10); E((0, .42, .95), (.180, .25, .225), .10); [E((q*.10, .44, .84), (.095, .17, .19), .07) for q in S2]; [E((q*.115, -.40, .85), (.080, .14, .18), .06) for q in S2]
        C((0, -.52, 1.00), (0, -.84, 1.33), .160, .098, .09); E((0, -.60, 1.12), (.085, .13, .14), .08)
        E((0, -.93, 1.42), (.078, .115, .088), .05); C((0, -.98, 1.405), (0, -1.21, 1.325), .070, .046, .04); E((0, -1.235, 1.318), (.044, .038, .040), .02); [E((q*.050, -.97, 1.455), (.026, .038, .026), .02) for q in S2]; [E((q*.024, -1.262, 1.328), (.010, .010, .008), .006, creuse=True) for q in S2]; M([(-.032, -1.250, 1.296), (0, -1.268, 1.290), (.032, -1.250, 1.296)], .0050, .004, 4, creuse=True)
        for q in S2: E((q*.058, -.995, 1.448), (.021, .020, .017), .010, creuse=True); M([(q*.070, -.90, 1.47), (q*.125, -.875, 1.500), (q*.190, -.86, 1.490)], [.018, .036, .006], .012, 6, plat=(1, .5))
        R = np.random.default_rng(3)
        for k in range(F_(64, 26)): t = R.random(); x = R.uniform(-.075, .075); y, z = -.55-.30*t, .93+.34*t; M([(x, y, z), (x*1.15, y-.035, z-.09), (x*1.05, y-.015, z-.20)], [.018, .026, .003], .010, 5)   # la barbe de cou
        for k in range(F_(18, 10)): a = R.uniform(-1.2, 1.2); M([(0, .66, 1.05), (.05*sin(a), .735, 1.06), (.075*sin(a), .765+.02*cos(a), .97)], [.028, .030, .003], .012, 5)   # la queue
        for k in range(F_(90, 0)): y = R.uniform(-.45, .50); q = S2[k % 2]; a = R.uniform(-.9, .5); z = .90+.215*sin(a); x = q*.195*cos(a); M([(x*.98, y, z), (x*1.012, y+.05, z-.02), (x*.98, y+.10, z-.045)], [.012, .014, .002], .008, 4)
    def ton(C):
        y, z, x = C[:, 1], C[:, 2], np.abs(C[:, 0]); b = .022*np.sin(y*14+z*9)+.010*np.sin(x*25+z*19); K = np.zeros(len(C), int); K[z+b < .765] = 2; K[(z+b > 1.045) & (y > -.42) & (y < .50)] = 1; K[(y < -.50+b) & (y > -.86) & (z+b < 1.42+(y+.86)*.9)] = 2; K[(y > .60+b)] = 3; K[(y+b < -1.165)] = 2; K[(y < -1.243) & (z > 1.302)] = 4; K[(y > -.86) & (y < -.55) & (z+b < 1.02)] = 3; K[(y < -.88) & (z+b > 1.455) & (x < .08)] = 1; return K
    argile('renne', (-.26, -1.32, .58), (.26, .82, 1.60), pas, ('poil', 'poilf', 'poilc', 'poilb', 'truffe'), F3(22000, 6500, 900), corps, ton)
    for q in S2:   # les yeux, les bois : la perche, l'andouiller d'œil, les pointes
        boule(q*.060, -.998, 1.448, .0195, 'oeil', nu=F3(12, 8, 5), nv=F3(9, 6, 4)); LOIN or boule(q*.0735, -1.008, 1.455, .0045, 'blanc', nu=6, nv=4)
        s6 = F3(9, 6, 4); BM = [(q*.038, -.90, 1.49), (q*.085, -.84, 1.60), (q*.190, -.70, 1.72), (q*.265, -.62, 1.88), (q*.262, -.66, 2.04), (q*.205, -.78, 2.17)]; lisr(BM, [.021, .020, .018, .016, .013, .004], 'bois', s6, F3(6, 4, 2)); lisr([(q*.038, -.90, 1.488), (q*.042, -.905, 1.515)], .029, 'boisf', s6, 1)
        for P in ([(q*.055, -.88, 1.545), (q*.060, -.99, 1.60), (q*.045, -1.10, 1.66)], [(q*.120, -.79, 1.645), (q*.150, -.92, 1.72), (q*.155, -1.02, 1.82)], [(q*.255, -.63, 1.85), (q*.300, -.52, 1.93), (q*.300, -.46, 2.04)], [(q*.268, -.63, 1.94), (q*.340, -.68, 2.02), (q*.350, -.74, 2.13)], [(q*.245, -.70, 2.09), (q*.265, -.73, 2.20), (q*.250, -.80, 2.29)], [(q*.225, -.745, 2.13), (q*.165, -.74, 2.20), (q*.130, -.77, 2.28)]): lisr(P, [.014, .011, .003], 'bois', s6, F3(5, 3, 1))
    # le harnais : le collier à grelots, la sous-ventrière, le tapis rouge frangé d'or, la têtière
    co = lambda a, r=1.: (.172*r*cos(a), -.565-.070*sin(a), 1.09+.215*r*sin(a)); lisr([co(a) for a in np.linspace(0, 2*pi, F3(30, 20, 9))], .024, 'cuirr', F3(8, 6, 4), 1)
    LOIN or [boule(*(np.array(co(a, 1.12))+[0, -.02, 0]), .022, 'or_', nu=F_(11, 7), nv=F_(8, 5)) for a in np.linspace(-pi*.95, -.05*pi, 9)]
    tp = lambda u, t, e=0.: ((.208+e)*sin(u), -.16+.44*t, .905+(.232+e)*cos(u)); nappe([[tp(u, t, .004) for u in np.linspace(-1.55, 1.55, F3(25, 15, 7))] for t in np.linspace(0, 1, F3(9, 6, 3))], 'rouge', double=True, vers='dehors', L=9); BO = [tp(-1.55, t, .008) for t in np.linspace(0, 1, 7)]+[tp(u, 1, .008) for u in np.linspace(-1.55, 1.55, F3(17, 11, 5))[1:]]+[tp(1.55, t, .008) for t in np.linspace(1, 0, 7)[1:]]+[tp(u, 0, .008) for u in np.linspace(1.55, -1.55, F3(17, 11, 5))[1:]]; lisr(BO, .0085, 'or_', F3(6, 5, 3), 1)
    if not LOIN: [tube([tp(q*1.55, t, .008), (q*.214, -.16+.44*t, .860)], .0055, 'or_', 4, L=9) for q in S2 for t in np.linspace(.02, .98, F_(20, 11))]
    ve = [(.205*cos(a)*1.02, -.03, .905+.236*sin(a)) for a in np.linspace(0, 2*pi, F3(26, 18, 9))]; lisr(ve, .014, 'cuirr', F3(6, 5, 3), 1)
    for q in S2:
        lisr([(q*.178, -.60, 1.02), (q*.212, -.30, .99), (q*.214, -.03, .97), (q*.206, .40, .94), (q*.16, .78, .90)], .0125, 'cuirr', F3(6, 5, 3), F3(5, 3, 1)); lisr([(q*.050, -1.120, 1.385), (q*.074, -1.00, 1.415), (q*.080, -.90, 1.450)], .0065, 'cuirr', F3(6, 5, 3), F3(5, 3, 1)); boule(q*.055, -1.115, 1.350, .012, 'or_', nu=F_(8, 6), nv=F_(6, 4))
    lisr([(.055*cos(a), -1.115-.012*sin(a), 1.352+.056*sin(a)) for a in np.linspace(0, 2*pi, F3(20, 14, 8))], .0068, 'cuirr', F3(6, 5, 3), 1)
    for nom, P, r in (('jav_h', ((0, .01, .07), (0, .03, -.32)), (.088, .046)), ('jar_h', ((0, -.02, .08), (0, .19, -.33)), (.118, .046))):
        G.objet(N(nom)); argile(nom, (-.16, -.22, -.46), (.16, .34, .24), pas*.8, ('poil', 'poilc'), F3(1100, 500, 120), lambda g: (g.cone(P[0], P[1], *r, .03), g.ell(P[1], (.043, .050, .056), .02)), lambda C: (C[:, 2] < -.27).astype(int))
    for nom, y1 in (('jav_b', 0.), ('jar_b', -.13)):
        G.objet(N(nom)); argile(nom, (-.11, -.30, -.56), (.11, .16, .09), pas*.62, ('poilf', 'poilc', 'sabot'), F3(1900, 800, 160), lambda g: (g.ell((0, 0, 0), (.040, .046, .052), .015), g.cone((0, 0, 0), (0, y1, -.33), .034, .025, .015), g.ell((0, y1, -.345), (.032, .036, .034), .015), g.cone((0, y1, -.35), (0, y1-.045, -.435), .028, .034, .015), [g.meche([(q*.017, y1-.040, -.42), (q*.026, y1-.075, -.465), (q*.020, y1-.115, -.500)], [.030, .034, .012], .006, 5) for q in S2], [g.meche([(.024*sin(a), y1+.026*cos(a), -.33), (.034*sin(a), y1+.046*cos(a), -.40), (.030*sin(a), y1+.040*cos(a), -.45)], [.014, .015, .003], .008, 4) for a in np.linspace(-1.4, 1.4, 6)]), lambda C: np.where(C[:, 2] < -.445, 2, np.where(C[:, 2] < -.31, 1, 0)))
    G.objet(N('nez')); boule(0, 0, 0, .046, 'nez', (1.05, .95, 1), F3(16, 10, 6), F3(12, 8, 5))
def traits():   # les traits de cuir : du traîneau aux quatre rangs (un rang tous les 2,25 m), les rênes qui remontent aux mains, les grelots
    G.objet(N('traits')); Y = [-3.05-2.25*i for i in range(4)]; lisr([(0, -1.30, .80), (0, -1.9, .66)]+[(0, y+.3, .88) for y in Y]+[(0, Y[-1]-.4, .92)], .017, 'cuirn', F3(7, 5, 3), F3(5, 3, 1))
    for y in Y:
        lisr([(-.52, y+.84, .90), (-.26, y+.90, .885), (0, y+.92, .88), (.26, y+.90, .885), (.52, y+.84, .90)], .015, 'cuirr', F3(6, 5, 3), F3(4, 2, 1)); LOIN or [boule(x, y+.90, .855, .017, 'or_', nu=7, nv=5) for x in (-.38, -.19, 0, .19, .38)]
        lisr([(-.36, y-.60, 1.03), (0, y-.63, 1.00), (.36, y-.60, 1.03)], .012, 'cuirr', F3(6, 5, 3), F3(3, 2, 1))
    for q in S2: lisr([(q*.20, -.62, 1.24), (q*.28, -1.10, 1.52), (q*.40, -1.9, 1.38)]+[(q*.47, y-.1, 1.34) for y in Y[:-1]]+[(q*.48, Y[-1]-.9, 1.38), (q*.485, Y[-1]-1.10, 1.36)], .0085, 'cuirn', F3(5, 4, 3), F3(6, 4, 2))
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(5); sculpt.FIN = .5 if (loin or MOB) else 1.; traineau(); renne(); traits()
tout(False); tout(True)
if __name__ == '__main__': finition('traineau', sols={n: None for n in ('traineau', 'renne', 'jav_h', 'jav_b', 'jar_h', 'jar_b', 'nez', 'traits')}, vu=('nez', 'traits'), r_l=.05, clair=.22)

# Le métro de Paris en 1990 : la station (la voûte de carreaux biseautés, les grandes affiches dans leurs cadres de faïence, les sièges coques, les bandeaux de lumière), le tunnel, et la rame MF 67 dedans comme dehors
#   python metro.py <dossier du décor> <échantillons> <dossier des matières> [leger|compte|peaumetro] [=pièce …] [joindre]     Repère du jeu : la voie est l'axe x (z = 0), le quai commence en z = 1,33 (y = 0) ; l'autre voie est en z = -2,9 ; tout tourne autour de z = -1,45
#   k (lu par la lumière du jeu, metro.js) : 0 mat, 1 carreau, émail et laque, 2 velours, 3 chrome et inox, 4 néon, 5 la livrée (teintée), 6 la couleur de la station (teintée), 7 caoutchouc, 8 sol ciré, 9 phare, 10 feu rouge, 11 feu vert
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/epoque12.py').read().split("# ================================================================== la salle à manger")[0])
for n, c, k, t, e in (('tui', '#ffffff', 1, 'carreau', 1.2), ('pli', '#5b3622', 1, None, 1), ('cad', '#a8742a', 1, None, 1), ('cad2', '#c99a4c', 1, None, 1), ('mot', '#ffffff', 6, None, 1), ('sqi', '#ffffff', 8, 'quaimetro', 3.), ('nez', '#c9c4b6', 8, None, 1), ('bal', '#ffffff', 0, 'ballast', 2.), ('rai', '#c4beb4', 3, None, 1), ('raf', '#4a2f20', 0, None, 1), ('tra', '#4d4236', 0, None, 1), ('sui', '#ffffff', 0, 'suie', 4.), ('sup', '#8a8174', 0, 'suie', 4.), ('cab', '#1a1817', 7, None, 1), ('cag', '#5d5a55', 7, None, 1), ('ema', '#f1efe8', 1, None, 1), ('emb', '#173a86', 1, None, 1), ('emr', '#b81c1c', 1, None, 1), ('gri', '#77787a', 1, None, 1), ('grf', '#34363a', 1, None, 1),
    ('liv', '#ffffff', 5, None, 1), ('cre', '#e6e2d4', 1, None, 1), ('toi', '#77797a', 0, None, 1), ('alu', '#b9bcc0', 3, None, 1), ('ino', '#d9dcdf', 3, None, 1), ('for', '#e9e0c8', 1, None, 1), ('fob', '#b9ab8c', 1, None, 1), ('pla', '#f3efe2', 1, None, 1), ('lin2', '#ffffff', 8, 'linometro', 1.2), ('tur', '#0f7a7c', 1, None, 1), ('tis', '#ffffff', 2, 'chine', .35), ('cao', '#131417', 7, None, 1), ('neo', '#fff1d8', 4, None, 1), ('jau', '#e2b21c', 1, None, 1), ('noi2', '#0c0c0e', 7, None, 1), ('fmo', '#2e2c2b', 0, None, 1), ('pha', '#fff2d0', 9, None, 1), ('feu', '#ff2210', 10, None, 1), ('vfe', '#20ff70', 11, None, 1), ('aff', '#ffffff', 1, 'affmetro', 1.), ('sig', '#ffffff', 1, 'signmetro', 1.), ('ver2', '#22303a', 1, None, 1)): m_(n, c, k, t, e)
ZC, YC, RA, RB = -1.45, 1.10, 6.95, 4.15; QB = 1.33; YR = -1.06   # la voûte de la station (une ellipse), le bord du quai, le dessus des rails
sig = lambda P, a, b, w, h, vers, m='sig', T=1024, Tv=1024: NA(P, m, uv=[[((a+1+(w-2)*u)/T, 1-(b+h-1-(h-2)*v)/Tv) for u in np.linspace(0, 1, len(P[0]))] for v in np.linspace(0, 1, len(P))], vers=(vers[0], -vers[2], vers[1]), L=9)   # une étiquette de la planche
def VO(x, th, e=0.): n = A_(cos(th)/RA, sin(th)/RB); n = n/np.linalg.norm(n); return (x, YC+RB*sin(th)-n[1]*e, ZC+RA*cos(th)-n[0]*e)
TH0 = -math.asin(YC/RB); thy = lambda y: math.asin((y-YC)/RB)
lon = [0]; _T = np.linspace(TH0, pi/2, 400); _S = np.r_[0, np.cumsum(np.hypot(np.diff(RA*np.cos(_T)), np.diff(RB*np.sin(_T))))]; SV = lambda th: float(np.interp(th, _T, _S))
def voute(xs, t0, t1, m='tui', trou=None):
    n = max(2, int((SV(t1)-SV(t0))/N_(.26, .52))+1); T = np.interp(np.linspace(SV(t0), SV(t1), n), _S, _T); X = np.linspace(xs[0], xs[1], max(2, int((xs[1]-xs[0])/N_(.30, .60)+.5)+1)); P = [[VO(x, t) for x in X] for t in T]
    if trou is None: NA(P, m, uv=[[(x, SV(t)) for x in X] for t in T], vers=(0, 1, -.6), L=9); return
    V = gj([p for l in P for p in l]); q = len(X); F = [(j*q+i, j*q+i+1, (j+1)*q+i+1, (j+1)*q+i) for j in range(len(T)-1) for i in range(q-1) if not trou((X[i]+X[i+1])/2, (P[j][0][1]+P[j+1][0][1])/2)]; G.add(V, [np.array(F)], m, uv=[(x, SV(t)) for t in T for x in X], L=9)
def bande(x0, x1, t0, t1, e, m, bord=.02, uv=None):   # un bandeau en relief qui suit la voûte
    n = max(2, int((SV(t1)-SV(t0))/.35)+2); T = np.linspace(t0, t1, n); X = np.linspace(x0, x1, max(2, int((x1-x0)/N_(.4, .9))+2)); g = min(bord, e)
    NA([[VO(min(max(x, x0+g*.6), x1-g*.6), min(max(t, t0+g/RB*.6), t1-g/RB*.6), e) for x in X] for t in T], m, vers=(0, 0, 0) if 0 else (0, 1, .15), L=9)
    for A, C in (([(x, t0) for x in X], [(min(max(x, x0+g*.6), x1-g*.6), t0+g/RB*.6) for x in X]), ([(x, t1) for x in X], [(min(max(x, x0+g*.6), x1-g*.6), t1-g/RB*.6) for x in X]), ([(x0, t) for t in T], [(x0+g*.6, min(max(t, t0+g/RB*.6), t1-g/RB*.6)) for t in T]), ([(x1, t) for t in T], [(x1-g*.6, min(max(t, t0+g/RB*.6), t1-g/RB*.6)) for t in T])): NA([[VO(*a) for a in A], [VO(*c, e) for c in C]], m, L=9)
def cadre(x0, x1, y0, y1, w=.13):   # le cadre de faïence : la moulure, ses perles, les cabochons d'angle
    t0, t1 = thy(y0), thy(y1); d = w/RB*1.0
    for a, b, c, e in ((x0, x1, t0, t0+d), (x0, x1, t1-d, t1), (x0, x0+w, t0+d, t1-d), (x1-w, x1, t0+d, t1-d)): bande(a, b, c, e, .055, 'cad', .03)
    q = w*.42
    for a, b in ((t0+d*.5, 0), (t1-d*.5, 0)): TU([VO(x, a, .058) for x in np.linspace(x0+w*.6, x1-w*.6, N_(16, 6))], .020, 'cad2', 7)
    for a in (x0+w*.5, x1-w*.5): TU([VO(a, t, .058) for t in np.linspace(t0+d*.6, t1-d*.6, N_(10, 5))], .020, 'cad2', 7)
    if not LEG:
        for a in np.arange(x0+w, x1-w+.01, .22):
            for t in (t0+d*.86, t1-d*.86): p = VO(a, t, .055); boule(p[0], -p[2], p[1], .016, 'cad2', (1.5, 1, .8), 7, 4)
    for a in (x0+w*.5, x1-w*.5):
        for t in (t0+d*.5, t1-d*.5): p = VO(a, t, .06); boule(p[0], -p[2], p[1], .055, 'cad2', (1, .7, 1), N_(12, 7), N_(7, 4))
def coque(x, z, y=.46):   # le siège coque, moulé d'une pièce, son trou et son pied
    n, k = N_(12, 7), N_(9, 6); P = []
    for t in np.linspace(0, 1, n):
        if t < .46: u = t/.46; zz, yy = -.21+.36*u, .025*(1-u)**2*1.4-.018*sin(pi*u); la = .205+.012*u
        elif t < .60: u = (t-.46)/.14; zz, yy = .15+.065*sin(u*pi/2), .058*(1-cos(u*pi/2)); la = .217
        else: u = (t-.60)/.40; zz, yy = .215+.055*u, .058+.33*u; la = .217-.04*u**3
        P.append([(x+q*la*(1-.10*(t > .93)), y+yy+.045*abs(q)**3*(1 if t < .5 else .3), z+zz-(.05*abs(q)**3 if t > .55 else 0)) for q in np.linspace(-1, 1, k)])
    NA(P, 'mot', double=True, vers=(0, 1, 1), L=9); TU([P[i][0] for i in range(n)]+[P[-1][j] for j in range(k)]+[P[i][-1] for i in range(n-1, -1, -1)]+[P[0][j] for j in range(k-1, -1, -1)], .009, 'mot', 5)
    cyl((x, y-.01, z), (x, y-.08, z), .06, 'ino', 10)
def rails():
    for zc in (0, -2.9)[:1]:
        for q in S2:
            z = zc+q*.755; pr = [(-.075, 0), (-.075, .018), (-.012, .035), (-.012, .105), (-.036, .118), (-.036, .148), (.036, .148), (.036, .118), (.012, .105), (.012, .035), (.075, .018), (.075, 0)]
            NA([[(x, YR-.148+b, z+a) for a, b in pr] for x in np.linspace(-L2, L2, N_(9, 4))], 'raf', vers='dehors', L=9); NA([[(x, YR+.002, z+a) for a in (-.030, .030)] for x in np.linspace(-L2, L2, N_(9, 4))], 'rai', vers=(0, 0, 1), L=9)
        for x in np.arange(-L2+.3, L2, .6): B('tra', x-.12, x+.12, YR-.24, YR-.146, zc-1.18, zc+1.18, .02, .6); [N_(1, 0) and B('raf', x-.05, x+.05, YR-.146, YR-.115, zc+q*.755+s*.05, zc+q*.755+s*.13, .008) for q in S2 for s in S2]
        NA([[(x, YR-.155, zc-1.30+.09*0+a) for a in (0, .035)] for x in (-L2, L2)], 'raf', L=9); pr = [(-.05, 0), (.05, 0), (.05, .02), (.012, .03), (.012, .10), (.045, .11), (.045, .13), (-.045, .13), (-.045, .11), (-.012, .10), (-.012, .03), (-.05, .02)]
        NA([[(x, YR-.02+b, zc-1.27+a) for a, b in pr] for x in np.linspace(-L2, L2, N_(9, 4))], 'rai', vers='dehors', L=9)   # le rail de courant, au milieu, sur ses isolateurs
        for x in np.arange(-L2+1.2, L2, 2.4): TO(x, YR-.16, zc-1.27, [(.07, 0), (.07, .03), (.045, .05), (.065, .07), (.045, .09), (.05, .13)], 'pli', 10)
    X = np.linspace(-L2, L2, N_(49, 17)); Z = np.linspace(-1.45, QB+.02, N_(15, 7)); NA([[(x, YR-.165+.02*sin(x*7.1+z*5)*cos(z*9+x*3)*(abs(x) < L2-.1), z) for x in X] for z in Z], 'bal', vers=(0, 0, 1), L=9)
def quai(trou=False):
    global L2; L2 = 6.; rails()
    X = (-6, 6); tr = (lambda x, y: abs(x-3) < 1.2 and y < 2.35) if trou else None
    if trou: voute((-6, 1.8), TH0, pi/2); voute((4.2, 6), TH0, pi/2); voute((1.8, 4.2), thy(2.38), pi/2)
    else: voute(X, TH0, pi/2)
    zm = VO(0, TH0)[2]; Z = np.linspace(QB+.30, zm, N_(16, 7)); NA([[(x, .0, z) for x in np.linspace(*X, N_(41, 13))] for z in Z], 'sqi', uv=[[(x, z) for x in np.linspace(*X, N_(41, 13))] for z in Z], vers=(0, 0, 1), L=9)
    NA([[(x, y, z) for x in np.linspace(*X, N_(31, 11))] for y, z in ((-.10, QB+.02), (-.10, QB), (-.015, QB), (.0, QB+.02), (.0, QB+.30))], 'nez', vers=(0, 1, 1), L=9)   # le nez du quai, ses stries
    [NA([[(x, .003, QB+.06+.05*k+a) for x in np.linspace(*X, 13)] for a in (-.007, .007)], 'grf', vers=(0, 0, 1), L=9) for k in range(4) if not LEG]
    NA([[(x, y, z) for x in np.linspace(*X, N_(31, 9))] for y, z in ((-.10, QB+.02), (-.16, QB+.10), (-.55, QB+.12), (-1.25, QB+.05))], 'sup', vers=(0, 1, 0), L=9)   # la paroi sous le quai
    for j in range(3): TU([(x, -.34-.09*j-.018*abs(sin(x*pi/3)), QB+.06) for x in np.linspace(*X, N_(37, 9))], .022, ('cab', 'cag', 'cab')[j], 6)
    for x in (-4.5, -1.5, 1.5, 4.5): B('fmo', x-.02, x+.02, -.60, -.26, QB+.03, QB+.13, .006)
    for a, b in ((-6, 1.8), (4.2, 6)) if trou else (X,): bande(a, b, TH0, thy(.17), .035, 'pli', .02); bande(a, b, thy(3.08), thy(3.17), .05, 'cad', .03)
    if trou: bande(1.8, 4.2, thy(3.08), thy(3.17), .05, 'cad', .03)
    cadre(-5.08, -.92, .80, 2.98) if 1 else 0; trou or cadre(.92, 5.08, .80, 2.98)
    # le bandeau de lumière : le caisson de couleur pendu à la voûte, ses tubes
    t = thy(4.12); p = VO(0, t); y, z = p[1]-.42, p[2]-.38; PR = [(-.20, .10), (-.17, .17), (.17, .17), (.20, .10), (.20, -.04), (.13, -.04), (.13, .03), (-.13, .03), (-.13, -.04), (-.20, -.04)]
    NA([[(x, y+b, z+a) for a, b in PR+PR[:1]] for x in np.linspace(*X, N_(25, 9))], 'mot', vers='dehors', L=9)
    for x in np.arange(-5.25, 6, 1.5): [cyl((x-.66, y-.005, z+a), (x+.66, y-.005, z+a), .019, 'neo', 7) for a in (-.06, .06)]; [B('ino', x+s*.70-.02, x+s*.70+.02, y-.035, y+.03, z-.10, z+.10, .006) for s in S2]
    for x in (-4.5, -1.5, 1.5, 4.5): cyl((x, y+.17, z), VO(x, t, -.02), .012, 'gri', 6); q = VO(x, t, .0); boule(q[0], -q[2], q[1], .04, 'gri', (1, 1, .5), 8, 5)
    # au milieu : la grande plaque (le nom est peint dans le jeu), les cinq sièges coques sur leur poutre
    bande(-1.55*0-.80, .80, thy(2.02), thy(2.62), .06, 'ema', .02)
    zs = VO(0, thy(.6))[2]-.33; B('gri', -.72, .72, .33, .39, zs-.04, zs+.04, .012); [B('gri', x-.03, x+.03, 0, .34, zs-.03, zs+.03, .01) or TO(x, 0, zs, [(.10, 0), (.10, .012), (.04, .02)], 'gri', 12) for x in (-.5, .5)]; [coque(x, zs-.02) for x in (-.48, 0, .48)]
    # contre la paroi : le distributeur de confiseries, la corbeille, l'extincteur, le plan
    zd = VO(0, thy(1.0))[2]
    if not trou:
        B('emr', 5.36, 5.94, .12, 1.72, zd-.42, zd-.10, .035); B('grf', 5.40, 5.90, 0, .12, zd-.38, zd-.12, .01); B('ino', 5.42, 5.88, .30, .52, zd-.432, zd-.415, .012); sig([[(5.42, .62, zd-.424), (5.88, .62, zd-.424)][::-1], [(5.42, 1.62, zd-.424), (5.88, 1.62, zd-.424)][::-1]], 0, 512, 236, 512, (0, 0, -1)); [cyl((5.42+.092*k+.046, .56, zd-.425), (5.42+.092*k+.046, .56, zd-.45), .018, 'ino', 8) for k in range(5)]
    xb = -5.6; TO(xb, 0, zd-.45, [(.17, 0), (.18, .02), (.19, .62), (.205, .64), (.205, .68), (.17, .68), (.165, .35), (0, .33)], 'mot', 20); anneau((xb, .60, zd-.45), (1, 0, 0), (0, 0, 1), .195, .012, 'ino', 18, 5)
    if trou:   # le couloir de sortie : l'embrasure, ses carreaux, la voûte, les marches qui montent
        z0, z1 = zm-.35, zm+4.2; pts = [(1.2, 0), (1.2, 1.55)]+[(1.2*cos(a), 1.55+.80*sin(a)) for a in np.linspace(0, pi, N_(15, 8))[1:]]+[(-1.2, 0)]; ss = np.r_[0, np.cumsum([math.dist(a, b) for a, b in zip(pts, pts[1:])])]
        for s0, s1 in ((0, 1), (len(pts)-2, len(pts)-1)): pass
        R = []; W = []
        for k, (a, b) in enumerate(pts): R.append((a, b)); W.append(ss[k])
        Zc = np.linspace(0, 1, N_(16, 8)); f = lambda a, b, t: (3+a, b, (VO(0, thy(max(.02, min(b, 3))))[2]-.02)*(1-t)+z1*t)
        NA([[f(a, b, t) for a, b in R] for t in Zc], 'tui', uv=[[(t*4.2, w) for w in W] for t in Zc], vers=(0, 0, 0) if 0 else (0, 0, -1), L=.5)
        TU([f(a, b, 0) for a, b in R], .05, 'cad', 8); NA([[(3+a, .001, z) for a in np.linspace(-1.2, 1.2, 7)] for z in np.linspace(zm-.35, zm+1.6, 7)], 'sqi', uv=[[(a, z) for a in np.linspace(-1.2, 1.2, 7)] for z in np.linspace(zm-.35, zm+1.6, 7)], vers=(0, 0, 1), L=9)
        for k in range(9): B('nez', 1.8, 4.2, .16*k, .16*(k+1), zm+1.6+.29*k, zm+1.6+.29*(k+1)+.02, .012)
        [LI([(3+s*1.12, .9, zm+1.2), (3+s*1.12, .95, zm+1.6), (3+s*1.12, 2.35, zm+4.1)], .022, 'ino', 8) for s in S2]
        for z in (zm+.9, zm+2.4): B('ema', 2.7, 3.3, 2.27, 2.33, z-.1, z+.1, .01); B('neo', 2.74, 3.26, 2.255, 2.272, z-.06, z+.06, .004)
        a = thy(2.62); q = VO(3, a, .30); B('emb', 2.25, 3.75, 2.52, 2.90, q[2]-.12, q[2]-.02, .02); sig([[(3.70, 2.55, q[2]-.124), (2.30, 2.55, q[2]-.124)], [(3.70, 2.87, q[2]-.124), (2.30, 2.87, q[2]-.124)]], 512, 512, 512, 120, (0, 0, -1)); [cyl((x, 2.88, q[2]-.07), VO(x, thy(3.4), .0), .012, 'gri', 6) for x in (2.5, 3.5)]
def sortie(): quai(True)
def affiche():   # l'affiche collée dans son cadre (son image est choisie dans le jeu : la planche en compte six)
    t0, t1 = thy(.80)+.13/RB, thy(2.98)-.13/RB; X, T = np.linspace(-1.95, 1.95, N_(14, 6)), np.linspace(t0, t1, N_(9, 5)); NA([[VO(3+x, t, .02) for x in X] for t in T], 'aff', uv=[[((-x/1.95*.5+.5)*.5, (t-t0)/(t1-t0)/3) for x in X] for t in T], vers=(0, 1, .15), L=9)
def pignon():   # le bout de la station (en x = 0) : le mur, la bouche du tunnel, les barrières, les feux
    a1, b1, y1 = 3.62, 3.05, .55; n = N_(40, 20); E1 = [(0, YR-.2, ZC+a1)]+[(0, y1+b1*sin(t), ZC+a1*cos(t)) for t in np.linspace(0, pi, n)]+[(0, YR-.2, ZC-a1)]; T = np.linspace(TH0, pi-TH0, n); E2 = [(0, YR-.2, VO(0, TH0)[2])]+[VO(0, t) if t <= pi/2 else (0, VO(0, pi-t)[1], 2*ZC-VO(0, pi-t)[2]) for t in T]+[(0, YR-.2, 2*ZC-VO(0, TH0)[2])]
    K = np.linspace(0, 1, N_(14, 6)); P = [[tuple(A_(*a)*(1-k)+A_(*b)*k) for a, b in zip(E1, E2)] for k in K]; NA(P, 'tui', uv=[[(p[2], p[1]) for p in l] for l in P], vers=(1, 0, 0), L=9)
    for j, (r, e, m) in enumerate(((.0, .10, 'cad'), (.16, .07, 'emb'), (.30, .04, 'cad2'))):   # l'archivolte de faïence
        Q = [(0, YR-.2, ZC+a1+r)]+[(0, y1+(b1+r)*sin(t), ZC+(a1+r)*cos(t)) for t in np.linspace(0, pi, n)]+[(0, YR-.2, ZC-a1-r)]; TU([(e*.4, p[1], p[2]) for p in Q], .075 if j != 1 else .05, m, 8)
    for s in S2:
        z = ZC+s*(ZC*-1+QB+.55); z = QB+.45 if s > 0 else 2*ZC-QB-.45
        g = (z, z+s*3.0); [cyl((.9, 0, q), (.9, 1.05, q), .022, 'emr', 8) for q in np.linspace(*g, 5)]; [cyl((.9, h, g[0]), (.9, h, g[1]), .020, 'emr', 8) for h in (.55, 1.05)]; w = (z+s*.7, z+s*1.7); P = [[(.925, .62, w[1]), (.925, .62, w[0])], [(.925, .98, w[1]), (.925, .98, w[0])]]; P = P if s > 0 else [l[::-1] for l in P]; B('ema', .895, .92, .60, 1.0, min(w)-.02, max(w)+.02, .004); sig(P, 512, 632, 340, 122, (1, 0, 0))
        for k in range(4): B('nez', .02, .62, -.25*(k+1), -.25*k-.02, z-s*(.10+.24*k)-.12, z-s*(.10+.24*k)+.12, .01)
        zf = z+s*.25; B('grf', .02, .22, 1.75, 2.5, zf-.13, zf+.13, .03); [TO(.0, 0, 0, [(0, 0)], 'grf') if 0 else cyl((.20, y, zf), (.30, y, zf), .085, 'grf', 14, .095) or disque((.235, y, zf), (0, 1, 0), (0, 0, 1), .07, m, 14) for y, m in ((2.32, 'vfe' if s > 0 else 'ver2'), (2.13, 'jau' if 0 else 'ver2'), (1.94, 'ver2' if s > 0 else 'feu'))]
        B('ema', .02, .05, 1.2, 1.6, zf-.2, zf+.2, .01)
def tunnel():   # huit mètres de tunnel : la maçonnerie noire de suie, les câbles sur leurs corbeaux, la niche, la lampe
    global L2; L2 = 4.; rails()
    a, b, y1 = 3.62, 3.05, .55; T = np.r_[[(ZC+a, YR-.2)], [(ZC+a*cos(t), y1+b*sin(t)) for t in np.linspace(0, pi, N_(34, 16))], [(ZC-a, YR-.2)]]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(T, axis=0).T))]; X = np.linspace(-4, 4, N_(27, 11)); f = lambda x, i: .035*sin(x*pi/4*3+i*.9)*sin(i*1.7+x*pi/2)*(0 < i < len(T)-1)
    NA([[(x, p[1]+f(x, i)*.6, p[0]+f(x, i)*(1 if p[0] < ZC else -1)) for x in X] for i, p in enumerate(T)], 'sui', uv=[[(x, q) for x in X] for q in s], vers=(0, 0, 0) if 0 else (0, 0, -1), L=9)
    G.objs[G.cur][-1] = G.objs[G.cur][-1]
    for q in S2:
        z = lambda y: ZC+q*(a*math.sqrt(max(0, 1-(max(0, y-y1)/b)**2))-.06)
        NA([[(x, y, ZC+q*zz) for x in X] for y, zz in ((YR-.2, 2.72), (-.62, 2.72), (-.60, 2.74), (-.60, a+.02))], 'sup', vers=(0, q*1, 1), L=9)   # la banquette de service
        for j in range(5): y = .55+.17*j; TU([(x, y-.045*abs(sin((x+4)*pi/2)), z(y)-q*.09) for x in np.linspace(-4, 4, N_(33, 13))], (.030, .022, .034, .02, .026)[j], ('cab', 'cag', 'cab', 'emb', 'cab')[j], 6)
        for x in (-3, -1, 1, 3): B('fmo', x-.03, x+.03, .44, 1.40, z(.9)-.03, z(.9)+.05, .008); [LI([(x, .5+.17*j, z(.9)-q*.02), (x, .49+.17*j, z(.9)-q*.13), (x, .56+.17*j, z(.9)-q*.16)], .010, 'fmo', 5) for j in range(5)]
    zl = ZC+a*math.sqrt(1-((1.95-y1)/b)**2)-.10; B('fmo', -.16, .16, 1.86, 2.06, zl-.02, zl+.14, .02); boule(0, -(zl-.05), 1.95, .085, 'neo', (1.35, .7, 1), 14, 8); [LI([(x, 1.85, zl-.02), (x, 1.95, zl-.15), (x, 2.05, zl-.02)], .007, 'fmo', 5) for x in (-.09, 0, .09)]
    B('emb', 2.0, 2.45, 1.52, 1.72, zl+.0, zl+.10, .006); B('ema', 2.04, 2.41, 1.56, 1.68, zl-.008, zl+.01, .003)
# ------------------------------------------------------------------ la rame : une voiture de 14,4 m, quatre portes par face
DO, WI = 1.20, 1.13; PX = (-5.4, -1.8, 1.8, 5.4); DP = .62; FEN = [(c-.95, c+.95) for c in (-3.6, 0, 3.6)]+[(-6.98, -6.24), (6.24, 6.98)]; HV0, HV1, HP = .86, 1.80, 1.90
TR = [(p-DP, p+DP, -.02, HP) for p in PX]+[(a, b, HV0, HV1) for a, b in FEN]
def paroi(z, bandes, vers, pas):
    xs = sorted({-7.2, 7.2, *[q for t in TR for q in t[:2]]}); 
    for y0, y1, m in bandes:
        ys = sorted({y0, y1, *[q for t in TR for q in t[2:] if y0 < q < y1]})
        for a, b in zip(xs, xs[1:]):
            for c, d in zip(ys, ys[1:]):
                if any(t[0]-1e-6 <= a and b <= t[1]+1e-6 and t[2]-1e-6 <= c and d <= t[3]+1e-6 for t in TR): continue
                NA([[(x, y, z) for x in np.linspace(a-.003, b+.003, max(2, int((b-a)/pas)+2))] for y in np.linspace(c-.003, d+.003, max(2, int((d-c)/pas)+2))], m, vers=vers, L=9)
def arrondi(a, b, c, d, z, r=.09, n=5): return [(b-r+r*cos(t), d-r+r*sin(t), z) for t in np.linspace(0, pi/2, n)]+[(a+r-r*sin(t), d-r+r*cos(t), z) for t in np.linspace(0, pi/2, n)]+[(a+r-r*cos(t), c+r-r*sin(t), z) for t in np.linspace(0, pi/2, n)]+[(b-r+r*sin(t), c+r-r*cos(t), z) for t in np.linspace(0, pi/2, n)]
def baie(a, b, c, d, z0, z1, m, r=.09):   # les coins ronds d'une vitre, son joint de caoutchouc et l'épaisseur de la caisse
    n = N_(5, 3); A = arrondi(a, b, c, d, z0, r, n); C = [(p[0], p[1], z1) for p in A]; NA([A+A[:1], C+C[:1]], 'cao', L=9)
    for z, mm in ((z0, m[0]), (z1, m[1])):
        for k, (cx, cy) in enumerate(((b, d), (a, d), (a, c), (b, c))): Q = A[k*n:(k+1)*n]; G.add(gj([(cx, cy, z)]+[(p[0], p[1], z) for p in Q]), [np.array([(0, i, i+1) for i in range(1, n)])], mm, L=9)
        P = [(p[0], p[1], z) for p in A]; TU(P+P[:1], .013, 'cao', 6)
def assise(x, z, dx):   # le siège : la coque turquoise, le velours chiné, la poignée chromée
    n = N_(6, 4); w = .225; f = lambda P, m, **k: NA(P, m, **k); S = [(-.20, .455, .0), (-.23, .43, .0), (-.23, .40, 0), (.20, .40, 0)]
    B('tur', x-.23, x+.21, .39, .435, z-w, z+w, .018); P = [[(x+a*dx*-1*0+a, .438+.045*(1-(abs(2*(a+.02)/.40))**4)**.5*(1-abs(q)**5)**.5*.95+.004, z+q*w*.93) for q in np.linspace(-1, 1, N_(9, 5))] for a in np.linspace(-.22, .18, N_(9, 5))]; f(P, 'tis', uv=[[(p[0], p[2]) for p in l] for l in P], vers=(0, 0, 1), L=9)
    e = lambda t, o: (x+dx*(.19+.10*t+o), .44+.62*t)
    for o, m, h in ((.052, 'tur', 1.06), (.0, 'tis', 1.0)):
        P = [[(e(t*h, o)[0]-dx*(0 if m == 'tur' else .045*((1-abs(q)**5)*(1-abs(2*t-1)**5))**.5), e(t*h, o)[1], z+q*w*(1 if m == 'tur' else .92)) for q in np.linspace(-1, 1, N_(9, 5))] for t in np.linspace(0, 1, N_(9, 5))]; f(P, m, uv=[[(p[2], p[1]) for p in l] for l in P], vers=(dx*(1 if m == 'tur' else -1), 0, 0), L=9)
    R = [e(0, .03)+(z-w,), e(1.06, .03)+(z-w,), e(1.06, .03)+(z+w,), e(0, .03)+(z+w,)]; TU(R, .022, 'tur', 6); LI([e(1.0, .03)+(z-.17,), e(1.16, .03)+(z-.15,), e(1.19, .03)+(z,), e(1.16, .03)+(z+.15,), e(1.0, .03)+(z+.17,)], .013, 'ino', 8, 5)
def voiture():
    ext = [(-.28, .02, 'grf'), (.02, .82, 'liv'), (.82, 1.90, 'cre'), (1.90, 2.12, 'liv')]; dedans = [(.0, .08, 'cao'), (.08, .80, 'fob'), (.80, 1.94, 'for')]
    for s in S2:
        paroi(s*DO, ext, (0, -s, 0), .5); paroi(s*WI, dedans, (0, s, 0), N_(.34, .7))
        for y in (.82, 1.90): B('alu', -7.2, 7.2, y-.012, y+.012, s*DO, s*(DO+.014), .004) if 0 else [B('alu', a, b, y-.012, y+.012, s*DO, s*(DO+.014), .004) for a, b in zip([-7.2]+[p+DP+.05 for p in PX], [p-DP-.05 for p in PX]+[7.2])]
        for a, b in FEN:
            baie(a, b, HV0, HV1, s*DO, s*WI, ('cre', 'for'));
            if b-a > 1: B('alu', a+.01, b-.01, 1.50, 1.53, s*1.150, s*1.185, .006); B('alu', (a+b)/2-.012, (a+b)/2+.012, 1.53, HV1-.01, s*1.155, s*1.180, .005)
        for p in PX:   # l'encadrement d'inox, le seuil strié, le linteau et son plan de ligne (peint dans le jeu)
            for q in S2: B('ino', p+q*DP-.02, p+q*DP+.02, -.02, HP, s*(WI-.018), s*(DO+.012), .008)
            B('ino', p-DP, p+DP, HP-.015, HP+.02, s*(WI-.018), s*(DO+.012), .008); B('alu', p-DP, p+DP, -.03, .004, s*1.0, s*(DO+.055), .008); [B('cao', p-DP, p+DP, .004, .007, s*(1.02+.045*k), s*(1.035+.045*k), .001) for k in range(4) if not LEG]
            B('ema', p-.60, p+.60, 1.945, 2.075, s*(WI-.03), s*(WI-.012), .005) if 0 else None
    # le plafond : la gorge, les deux rampes de néons, les grilles d'aération ; le toit et ses nervures
    pr = [(WI, 1.94), (WI-.03, 2.00), (WI-.10, 2.07), (.75, 2.115), (.62, 2.12)]; pr = pr+[(.36, 2.12), (.2, 2.135), (0, 2.14)]; pr = pr+[(-a, b) for a, b in pr[-2::-1]]; X = np.linspace(-7.2, 7.2, N_(40, 15)); NA([[(x, b, a) for a, b in pr] for x in X], 'pla', vers=(0, 0, -1), L=9)
    for s in S2:
        B('ema', -6.9, 6.9, 2.085, 2.13, s*.40, s*.60, .01); [B('neo', x-.62, x+.62, 2.066, 2.09, s*.425, s*.575, .008) for x in np.arange(-6.1, 6.2, 1.36)]
        cyl((-6.95, 1.90, s*.62), (6.95, 1.90, s*.62), .017, 'ino', 8); [cyl((x, 1.90, s*.62), (x, 2.12, s*.62), .013, 'ino', 7) for x in np.arange(-6.6, 6.7, 2.2)]
    for x in (-5.4, -1.8, 1.8, 5.4): TO(x+.45, 2.105, 0, [(0, 0), (.12, .0), (.17, .012), (.18, .035)], 'gri', 20); [anneau((x+.45, 2.103, 0), (1, 0, 0), (0, 0, 1), r, .006, 'grf', 18, 5) for r in (.05, .085, .12) if not LEG]
    ro = [(DO, 2.10), (1.19, 2.18), (1.12, 2.28), (.95, 2.36), (.6, 2.42), (0, 2.45)]; ro = ro+[(-a, b) for a, b in ro[-2::-1]]; NA([[(x, b, a) for a, b in ro] for x in np.linspace(-7.2, 7.2, N_(20, 7))], 'toi', vers=(0, 0, 1), L=9); [TU([(x, b+.006, a) for a, b in ro], .014, 'toi', 5) for x in np.arange(-6.6, 6.7, 1.2)]; [B('toi', x-.55, x+.55, 2.43, 2.56, -.42, .42, .04) for x in (-4.2, 0, 4.2)]
    # le plancher, les bouts
    Z = np.linspace(-WI, WI, N_(14, 7)); NA([[(x, .0, z) for x in X] for z in Z], 'lin2', uv=[[(x, z) for x in X] for z in Z], vers=(0, 0, 1), L=9)
    for s in S2:
        x0 = s*7.2; xi = s*7.12
        for x, m1, m2, v in ((x0, 'liv', 'cre', s), (xi, 'fob', 'for', -s)):
            for a, b, c, d, m in ((-WI-.07, -.36, -.0, .82, m1), (.36, WI+.07, -.0, .82, m1), (-WI-.07, -1.0, .82, 2.1, m2), (1.0, WI+.07, .82, 2.1, m2), (-.46, -.36, .82, 1.95, m2), (.36, .46, .82, 1.95, m2), (-1.0, 1.0, 1.95, 2.12, m2), (-1.0, -.46, 1.8, 1.95, m2), (.46, 1.0, 1.8, 1.95, m2), (-.36, .36, .0, .82, m1)): NA([[(x, y, z) for z in np.linspace(a, b, max(2, int((b-a)/.3)+2))] for y in np.linspace(c, d, max(2, int((d-c)/.3)+2))], m, vers=(v, 0, 0), L=9)
            for a, b in ((-1.0, -.46), (.46, 1.0), (-.36, .36)): P = [(x, p[1], p[0]) for p in arrondi(a, b, .84, 1.79 if abs(a+b) > .1 else 1.92, 0, .05, 4)]; TU(P+P[:1], .013, 'cao', 6)
        for q in S2: B('ino', xi-s*.03, xi, .0, 1.95, q*.36-.012, q*.36+.012, .005)
        B('ino', xi-s*.05, xi-s*.01, .95, 1.02, .22, .32, .008); z0 = .56; P = [[(xi-s*.006, 1.36, z0+.40), (xi-s*.006, 1.36, z0)], [(xi-s*.006, 1.66, z0+.40), (xi-s*.006, 1.66, z0)]]
        NA([[(x0+s*t, y, z) for y, z in ((.05, -.42), (2.02, -.42), (2.02, .42), (.05, .42), (.05, -.42))] for t in (.0, .04, .08, .12, .16)], 'cao', L=9) if 0 else None
        B('fmo', x0, x0+s*.30, -.62, -.40, -.16, .16, .03)
    # les sièges, face à face ; les strapontins ; les barres
    for c in (-3.6, 0, 3.6):
        for s in S2:
            for x, dx in ((c-.80, -1), (c+.80, 1)):
                for z in (.41, .885): assise(x, s*z, dx)
                [cyl((x, 0, s*z), (x, .40, s*z), .026, 'ino', 8) for z in (.45,)]; B('gri', x-.16, x+.16, .30, .39, s*.30, s*1.12, .02)
                xb = x+dx*.40; cyl((xb, .42, s*.20), (xb, 2.10, s*.20), .016, 'ino', 9); LI([(xb, 1.12, s*.20), (xb, 1.12, s*.6), (xb, 1.12, s*1.10)], .014, 'ino', 8, 3)
    for p in PX: cyl((p, 0, 0), (p, 2.13, 0), .019, 'ino', 10); [TO(p, y, 0, [(.05, 0), (.05, .012), (.02, .03)] if y < 1 else [(.02, 0), (.05, .02), (.05, .03)], 'ino', 12) for y in (0, 2.105)]
    for s in S2:
        for q in S2: x = s*6.6; [assise(x, q*z, s) if 0 else None for z in (.6,)]; B('tur', s*6.30, s*6.95, .39, .45, q*.62, q*1.08, .02); P = [[(x_, .455+.03*(1-abs(2*u-1)**4), q*(.64+.42*w)) for w in np.linspace(0, 1, N_(6, 4))] for u, x_ in zip(np.linspace(0, 1, N_(9, 5)), np.linspace(s*6.32, s*6.93, N_(9, 5)))]; NA(P, 'tis', uv=[[(p[0], p[2]) for p in l] for l in P], vers=(0, 0, 1), L=9)
    # le signal d'alarme, les plaques émaillées, les réclames dans leurs cadres d'alu
    for s in S2:
        for x in (-2.60, 2.60, 4.60): z = s*(WI-.05); B('emr', x-.05, x+.05, 1.40, 1.56, min(z, s*WI), max(z, s*WI), .012); LI([(x-.03, 1.44, z-s*.01), (x, 1.41, z-s*.035), (x+.03, 1.44, z-s*.01)], .007, 'ino', 6)
        for k, c in enumerate((-3.6, 0, 3.6)):
            z = s*(WI-.004)
            for j, x in enumerate((c-.55, c+.02, c+.55)):
                a = 256*((j+k+(s > 0)) % 4); w, h = .25, .055; P = [[(x+s*w, 1.835, z), (x-s*w, 1.835, z)], [(x+s*w, 1.835+2*h, z), (x-s*w, 1.835+2*h, z)]]; sig(P, a, 454, 256, 56, (0, 0, -s)); B('alu', x-w-.008, x+w+.008, 1.827, 1.835, s*(WI-.012), s*WI, .002); B('alu', x-w-.008, x+w+.008, 1.945, 1.953, s*(WI-.012), s*WI, .002)
    sig([[(-7.11, 1.05, -.52), (-7.11, 1.05, -.94)], [(-7.11, 1.05, -.52), (-7.11, 1.05, -.94)]], 0, 0, 8, 8, (1, 0, 0)) if 0 else None
    # dessous : les bogies, les coffres
    for s in S2:
        B('fmo', -2.8, -.3, -.75, -.28, s*.55, s*1.12, .05); B('fmo', .4, 2.6, -.68, -.28, s*.5, s*1.10, .05); [B('grf', x-.02, x+.02, -.70, -.32, s*1.12, s*1.13, .004) for x in (-2.2, -1.5, -.8, .9, 1.6)]
        for c in (-4.9, 4.9):
            B('fmo', c-1.45, c+1.45, -.62, -.44, s*.93, s*1.05, .04)
            for x in (c-1.0, c+1.0): cyl((x, YR+.43, s*.70), (x, YR+.43, s*.80), .43, 'acr' if 'acr' in MAT else 'raf', 22); disque((x, YR+.43, s*.802), (1, 0, 0), (0, 1, 0), .36, 'raf', 22); cyl((x, YR+.43, s*.80), (x, YR+.43, s*1.08), .10, 'fmo', 10); [cyl((x+q*.26, -.70, s*.99), (x+q*.26, -.46, s*.99), .055, 'grf', 9) for q in S2]
            s < 0 and B('fmo', c-.35, c+.35, YR+.10, YR+.16, -1.33, -1.0, .01); s < 0 and B('ino', c-.12, c+.12, YR+.115, YR+.135, -1.36, -1.20, .004)
    NA([[(x, -.28, z) for x in (-7.2, 0, 7.2)] for z in (-1.2, 0, 1.2)], 'fmo', vers=(0, 0, -1), L=2)
def battant():   # un vantail : la tôle, la vitre haute aux coins ronds, le loquet qu'on relève, l'autocollant (x de 0, le milieu, à 0,62)
    a, b, c, d = .10, .52, .84, 1.72; z0, z1 = -.02, .02
    for z, m1, m2, v in ((z1, 'liv', 'cre', 1), (z0, 'fob', 'for', -1)):
        for x0, x1, y0, y1, m in ((0, .62, .0, .82, m1), (0, a, .82, 1.88, m2), (b, .62, .82, 1.88, m2), (a, b, d, 1.88, m2), (a, b, .82, c, m2)): NA([[(x, y, z) for x in np.linspace(x0, x1, max(2, int((x1-x0)/.2)+2))] for y in np.linspace(y0, y1, max(2, int((y1-y0)/.2)+2))], m, vers=(0, -v, 0), L=9)
    baie(a, b, c, d, z1, z0, ('cre', 'for'), .07); B('cao', -.012, .008, 0, 1.88, -.022, .022, .006); B('ino', .61, .625, 0, 1.88, -.022, .022, .004); B('alu', 0, .62, .0, .10, z1, z1+.006, .002); B('ino', 0, .62, .0, .14, z0-.004, z0, .001)
    for s in S2: B('ino', .045, .095, .98, 1.14, s*.02, s*.032, .006); LI([(.07, 1.00, s*.03), (.07, .985, s*.06), (.07, 1.05, s*.075), (.07, 1.10, s*.05)], .009, 'ino', 7)
    sig([[(.50, .60, z0-.003), (.30, .60, z0-.003)], [(.50, .80, z0-.003), (.30, .80, z0-.003)]], 0, 256, 192, 192, (0, 0, -1))
def tete():   # la face de la motrice : le pare-brise, la girouette, les phares, les feux (x de 7,2 vers l'avant)
    n = N_(15, 9); W = lambda x, y: 1.20*(1-.10*((x-7.2)/.9)**2)
    def face(z, y): return 8.02-.10*(z/1.1)**2-.16*max(0, (y-.85)/1.3)**1.3
    TRF = [(-1.0, -.36, .92, 1.72), (-.28, .28, .92, 1.72), (.36, 1.0, .92, 1.72), (-.62, .62, 1.86, 2.08)]; zs = sorted({-1.14, 1.14, *[q for t in TRF for q in t[:2]]}); 
    for y0, y1, m in ((-.28, .02, 'grf'), (.02, .82, 'liv'), (.82, 1.80, 'cre'), (1.80, 2.14, 'liv')):
        ys = sorted({y0, y1, *[q for t in TRF for q in t[2:] if y0 < q < y1]})
        for a, b in zip(zs, zs[1:]):
            for c, d in zip(ys, ys[1:]):
                if any(t[0]-1e-6 <= a and b <= t[1]+1e-6 and t[2]-1e-6 <= c and d <= t[3]+1e-6 for t in TRF): continue
                NA([[(face(z, y), y, z) for z in np.linspace(a, b, max(2, int((b-a)/.18)+2))] for y in np.linspace(c, d, max(2, int((d-c)/.2)+2))], m, vers=(1, 0, 0), L=9)
    for a, b, c, d in TRF: P = [(face(p[0], p[1])+.004, p[1], p[0]) for p in arrondi(a, b, c, d, 0, .06, 4)]; TU(P+P[:1], .016, 'cao', 6)
    for s in S2:
        for y0, y1, m in ((-.28, .02, 'grf'), (.02, .82, 'liv'), (.82, 1.80, 'cre'), (1.80, 2.14, 'liv')):
            K = np.linspace(0, 1, 7); NA([[(7.2+(face(1.14, y)-7.2)*t, y, s*(1.20-.06*t**4)) for t in K] for y in np.linspace(y0, y1, max(2, int((y1-y0)/.3)+2))], m, vers=(0, -s, 0), L=9)
        for y, z in ((.34, .80), (.34, .56)): p = face(z, y); TO0 = [(.0, .0)]; cyl((p-.02, y, s*z), (p+.035, y, s*z), .105, 'ino', 18, .10); disque((p+.037, y, s*z), (0, 1, 0), (0, 0, 1), .088, 'pha' if z > .7 else 'feu', 18)
        LI([(face(.3, .7)+.05, .55, s*.34), (face(.3, 1.)+.05, 1.2, s*.34), (face(.3, 1.)+.02, 1.7, s*.34)], .013, 'ino', 7); LI([(face(.6, .9)+.02, .90, s*.68), (face(.6, 1.2)+.02, 1.25, s*.55), (face(.6, 1.5)+.02, 1.55, s*.48)], .008, 'cao', 5)
    [cyl((face(0, .1)+.0, y, 0), (face(0, .1)+.03, y, 0), .05, 'alu', 10) for y in (.12,)]; B('fmo', 7.6, 8.35, -.62, -.36, -.17, .17, .04); [LI([(8.0, -.45, s*.3), (8.15, -.70, s*.32), (8.02, -.85, s*.3)], .025, 'cab', 7) for s in S2]
    ro = [(1.0, 2.14), (.98, 2.20), (.90, 2.28), (.78, 2.36), (.5, 2.42), (0, 2.45)]; ro = ro+[(-a, b) for a, b in ro[-2::-1]]; NA([[(7.2+(face(a*1.14, 2.14)-7.2-(b-2.14)*.5*t)*t, b, a*1.2*(1-.05*t**4)) for a, b in ro] for t in np.linspace(0, 1, 8)], 'toi', vers=(0, 0, 1), L=9); P = [(face(a*1.14, 2.14)-(b-2.14)*.5, b, a*1.14) for a, b in ro]; Q = [(face(p[2], 2.14), 2.14, p[2]) for p in P]; NA([Q, P], 'liv', vers=(1, 0, 0), L=9)
    NA([[(7.21, y, z) for z in np.linspace(-1.13, 1.13, 7)] for y in np.linspace(0, 2.1, 6)], 'grf', vers=(1, 0, 0), L=9); NA([[(x, .02, z) for x in (7.2, 7.6, 7.95)] for z in (-1.1, 0, 1.1)], 'fmo', vers=(0, 0, 1), L=9); B('grf', 7.55, 7.85, .5, .92, -.95, .95, .04); [B('neo', 7.60, 7.64, .915, .925, z-.03, z+.03, .003) for z in (-.6, -.45, .2)]
    B('pla', 7.80, 7.82, 1.87, 2.07, -.60, .60, .004)
# ------------------------------------------------------------------ les matières
def peaumetro():
    from PIL import ImageFont; g = np.random.default_rng(5); FO = lambda f, t: ImageFont.truetype('/usr/share/fonts/truetype/'+f, t); SA, SB, SE = 'liberation/LiberationSans-Regular.ttf', 'liberation/LiberationSans-Bold.ttf', 'liberation/LiberationSerif-Bold.ttf'; SN = 'liberation/LiberationSans-Bold.ttf'
    hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-np.clip(k, 0, 1)[..., None])+b*np.clip(k, 0, 1)[..., None]; sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
    def outils(n):
        def tu(f, fy=None): fy = fy or f; a = g.random((fy, f)); a = np.pad(a, 3, mode='wrap'); kx, ky = n//f, n//fy; return np.array(Image.fromarray(a.astype('f4')).resize(((f+6)*kx, (fy+6)*ky), 3))[3*ky:3*ky+n, 3*kx:3*kx+n]
        return tu, lambda f: .5*tu(f)+.27*tu(f*2)+.15*tu(f*4)+.08*tu(min(n//2, f*8))
    def sortir(nom, C, H, f, q=86): gx, gy = np.roll(H, 1, 1)-np.roll(H, -1, 1), np.roll(H, 1, 0)-np.roll(H, -1, 0); M = np.stack([gx*f, -gy*f, np.ones_like(H)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray((np.clip(C, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(f'{MAT_}/{nom}.webp', quality=q, method=6); Image.fromarray(((M*.5+.5)*255+.5).astype('u1')).save(f'{MAT_}/{nom}_n.webp', quality=84, method=6)
    # les carreaux biseautés 15 × 7,5 : chacun son blanc, sa petite pente, son joint gris, ses usures
    n = 1024; tu, fb = outils(n); y, x = np.mgrid[0:n, 0:n]; h, w = n//16, n//8; r = y//h; xx = (x+(r % 2)*w//2) % n; c = xx//w; dx, dy = xx % w+.5, y % h+.5; e = np.minimum(np.minimum(dx, w-dx), np.minimum(dy, h-dy)); to = g.uniform(.93, 1.04, (16, 8))[r, c]; ch = g.uniform(-.02, .03, (16, 8))[r, c]; px, py = g.uniform(-.5, .5, (16, 8))[r, c], g.uniform(-.5, .5, (16, 8))[r, c]
    H = np.clip((e-2)/13, 0, 1)*9+(dx/w-.5)*px*1.6+(dy/h-.5)*py*1.6; C = np.ones((n, n, 3))*hx('#f2eee2')*to[..., None]; C[..., 2] *= 1-ch*3; C = mx(C, hx('#fffdf6'), (dy < 14)*(e > 2)*.5); C = mx(C, hx('#b9b3a4'), ((h-dy) < 14)*(e > 2)*.55); C = mx(C, hx('#6d675b'), sm(3., 1.6, e)); C = mx(C, hx('#a08c66'), sm(.66, .82, fb(8))*.10); C = mx(C, hx('#2e2a24'), (g.random((16, 8)) > .993)[r, c]*sm(.55, .6, tu(16))*.4); sortir('carreau', C, H, .34)
    # le quai : l'asphalte noir poli par les pas, les gravillons, les chewing-gums, les taches
    n = 1024; tu, fb = outils(n); a = g.random((n, n)); p = np.array(Image.fromarray(((a > .955)*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.1)))/255.*2.2; p2 = np.array(Image.fromarray(((g.random((n, n)) > .985)*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.8)))/255.*4; C = np.ones((n, n, 3))*hx('#5a5752'); C = mx(C, hx('#8b867c'), np.clip(p, 0, 1)*.7); C = mx(C, hx('#2f2d2a'), np.clip(p2, 0, 1)*.6); C = mx(C, hx('#403d39'), sm(.45, .7, fb(4))*.7); C = mx(C, hx('#7c766b'), sm(.58, .74, fb(8))*.5); im = Image.new('L', (n, n), 0); d = ImageDraw.Draw(im); [d.ellipse([q[0], q[1], q[0]+q[2], q[1]+q[3]], fill=int(q[4])) for q in np.c_[g.integers(0, n-14, 60), g.integers(0, n-14, 60), g.integers(5, 12, 60), g.integers(4, 10, 60), g.integers(90, 200, 60)]]; ta = np.array(im.filter(ImageFilter.GaussianBlur(.8)))/255.; C = mx(C, hx('#24221f'), ta); sortir('quaimetro', C, p*1.5-p2+tu(256)*1.2+ta*2, .5)
    # le ballast : des pierres concassées, brunies par la poussière des freins
    n = 1024; tu, fb = outils(n); H = np.zeros((n, n)); C = np.ones((n, n, 3))*hx('#1c1611'); col = [hx(c) for c in ('#6e6156', '#5a4a3c', '#83786b', '#4a3a2e', '#77604a', '#94897a')]
    for k in range(1900):
        R = int(g.uniform(17, 34)*(1-.35*k/1900)); cx, cy = g.integers(0, n, 2); q = int(g.integers(5, 8)); an = np.sort(g.random(q))*TAU; dd = R*g.uniform(.62, .95, q); Y, X = np.mgrid[-R:R+1, -R:R+1]; e = np.min([dd[j]-(X*cos(an[j])+Y*sin(an[j])) for j in range(q)], 0); M = (e > 0) & (np.hypot(X, Y) < R); iy, ix = (cy+Y) % n, (cx+X) % n; hh = 6+k*.004+np.minimum(e, 7)*.9+X*g.uniform(-.12, .12)+Y*g.uniform(-.12, .12); iy, ix = iy[M], ix[M]; H[iy, ix] = hh[M]; C[iy, ix] = col[int(g.integers(6))]*g.uniform(.65, 1.2)*(.45+.55*np.clip(e[M]/5, 0, 1))[:, None]
    C = mx(C, hx('#5a3420'), sm(.52, .72, fb(4))*.45); C *= (.82+.36*tu(256))[..., None]; sortir('ballast', C, H, .16)
    # le tunnel : la meulière et le ciment sous cent ans de suie, les coulures blanches de calcaire
    n = 1024; tu, fb = outils(n); y, x = np.mgrid[0:n, 0:n]; R = 16; h = n//R; r = y//h; of = g.integers(0, n, R)[r]; w = n//8; xx = (x+of) % n; dy = y % h; dx = xx % w; e = np.minimum(np.minimum(dx, w-dx), np.minimum(dy, h-dy))+tu(64)*7-3.5; to = g.uniform(.55, 1.2, (R, 8))[r, xx//w]; pi_ = sm(1, 7, e); C = mx(np.ones((n, n, 3))*hx('#4a443c'), hx('#6d6252')*1., pi_*tu(32))*to[..., None]; C = mx(C, hx('#14110f'), sm(.42, .66, fb(4))*.85); C = mx(C, hx('#0b0a09'), (1-pi_)*.6); fi = sm(.62, .82, tu(64, 2)*.6+tu(128, 4)*.4); C = mx(C, hx('#a89f8c'), fi*sm(.45, .65, fb(4))*.42); C = mx(C, hx('#5e3a22'), sm(.70, .85, tu(32, 2))*.5); sortir('suie', C, pi_*4+fb(16)*3+tu(256)*1.4, .5)
    # le plancher de la rame : le lino moucheté, ses usures ; le velours chiné prune (d'après la photo des sièges)
    n = 512; tu, fb = outils(n); C = np.ones((n, n, 3))*hx('#544e4a')
    for c, k in (('#8d857a', .985), ('#2e2a2a', .984), ('#7a4a40', .992), ('#a79e8e', .993)): q = np.array(Image.fromarray(((g.random((n, n)) > k)*255).astype('u1')).filter(ImageFilter.GaussianBlur(.9)))/255.*4; C = mx(C, hx(c), q)
    C = mx(C, hx('#393432'), sm(.45, .7, fb(4))*.6); sortir('linometro', C, tu(128), .3)
    n = 512; tu, fb = outils(n); cs = np.array([hx(c) for c in ('#4a2030', '#5c2a44', '#3a2450', '#7c2c38', '#2c2a56', '#a85a56', '#c9b4a8', '#34121e')]); ij = np.repeat(np.repeat(g.choice(8, (128, 128), p=[.28, .2, .14, .14, .1, .06, .03, .05]), 4, 0), 4, 1); C = cs[ij]*(.8+.4*tu(256))[..., None]; y, x = np.mgrid[0:n, 0:n]; sortir('chine', C, np.abs(np.sin(x*pi/4))*np.abs(np.sin(y*pi/4))*2+tu(256), .5)
    # ---------- six grandes affiches, dessinées pour ce quai (1024 × 768 chacune)
    W_, H_ = 1024, 768; PL = Image.new('RGB', (2048, 2304)); K = 2
    def page(i, f): im = Image.new('RGB', (W_*K, H_*K), '#fff'); f(im, ImageDraw.Draw(im)); PL.paste(im.resize((W_, H_), 1), (i % 2*W_, i//2*H_))
    def T_(d, x, y, t, f, s, c, a='mm', **k): d.text((x*K, y*K), t, font=FO(f, s*K), fill=c, anchor=a, **k)
    def deg(im, c0, c1, y0=0, y1=H_): y = np.clip((np.arange(H_*K)/K-y0)/(y1-y0), 0, 1)[:, None, None]; im.paste(Image.fromarray((((hx(c0)*(1-y)+hx(c1)*y)**(1/2.2)*np.ones((1, W_*K, 1)))*255).astype('u1')))
    sc = lambda P: [(x*K, y*K) for x, y in P]; el = lambda d, x, y, rx, ry, c, **k: d.ellipse([(x-rx)*K, (y-ry)*K, (x+rx)*K, (y+ry)*K], fill=c, **k); re = lambda d, a, b, c, e, f, r=0: d.rounded_rectangle([a*K, b*K, c*K, e*K], r*K, fill=f)
    def neige(im, d):
        deg(im, '#1f6fc4', '#bfe6f7', 0, 560); el(d, 850, 120, 62, 62, '#ffe680'); [d.polygon(sc([(850+math.cos(a)*80, 120+math.sin(a)*80), (850+math.cos(a+.09)*126, 120+math.sin(a+.09)*126), (850+math.cos(a+.18)*80, 120+math.sin(a+.18)*80)]), fill='#ffe680') for a in np.arange(12)*TAU/12]
        for P, c, s in (([(-40, 600), (140, 300), (240, 390), (400, 170), (560, 400), (660, 320), (900, 600)], '#e8f3fb', '#7fb0d8'), ([(300, 640), (560, 420), (700, 500), (840, 330), (1080, 640)], '#ffffff', '#93bfe2')): d.polygon(sc(P), fill=c); [d.polygon(sc([p, (p[0]+110, p[1]+190), (p[0]+20, p[1]+150), (p[0]+30, p[1]+90)]), fill=s) for p in P[1:-1:2]]
        d.polygon(sc([(0, 560), (300, 520), (1024, 660), (1024, 768), (0, 768)]), fill='#fbfdff'); [d.polygon(sc([(x, y), (x-24, y+60), (x+24, y+60)]), fill='#1d5a48') or d.polygon(sc([(x, y-34), (x-17, y+18), (x+17, y+18)]), fill='#2a7a5e') for x, y in ((60, 520), (108, 500), (150, 530), (930, 590), (985, 600))]
        d.line(sc([(392, 652), (640, 560)]), fill='#e23b2e', width=9*K); d.line(sc([(420, 670), (664, 580)]), fill='#e23b2e', width=9*K); d.line(sc([(500, 606), (470, 560), (520, 520)]), fill='#20264a', width=24*K, joint='curve'); d.line(sc([(520, 520), (556, 452)]), fill='#f2a51c', width=42*K); el(d, 556, 452, 21, 21, '#f2a51c'); el(d, 580, 408, 24, 26, '#e8b48c'); d.pieslice([552*K, 376*K, 610*K, 434*K], 170, 372, fill='#c4283c'); re(d, 578, 400, 606, 412, '#16181f', 5); d.line(sc([(548, 470), (610, 500), (640, 480)]), fill='#f2a51c', width=16*K, joint='curve'); d.line(sc([(640, 470), (560, 620)]), fill='#333', width=4*K); [el(d, *q, '#ffffff') for q in ((360, 660, 40, 20), (330, 640, 26, 18), (300, 664, 30, 16), (400, 676, 50, 14))]
        T_(d, 40, 70, 'LA MONTAGNE', SB, 78, '#ffffff', 'lm'); T_(d, 40, 142, 'vous va si bien.', SA, 56, '#ffffff', 'lm'); T_(d, 984, 724, 'HIVER 90 · SAVOIE', SB, 38, '#1f5fae', 'rm')
    def cafe(im, d):
        deg(im, '#7a1f16', '#c8472a'); [d.polygon(sc([(512, 420), (512+1200*math.cos(a), 420+1200*math.sin(a)), (512+1200*math.cos(a+.13), 420+1200*math.sin(a+.13))]), fill='#d6562f') for a in np.arange(24)*TAU/24]; el(d, 660, 610, 270, 56, '#4a120c'); el(d, 660, 596, 260, 52, '#fff6e2'); el(d, 660, 588, 170, 30, '#e6d2b0')
        d.polygon(sc([(480, 330), (840, 330), (800, 520), (740, 590), (580, 590), (520, 520)]), fill='#fff9ea'); d.arc([800*K, 370*K, 920*K, 510*K], -90, 100, fill='#fff9ea', width=26*K); d.polygon(sc([(480, 330), (560, 330), (600, 590), (580, 590), (520, 520)]), fill='#f0dcb8'); el(d, 660, 330, 180, 38, '#fffdf4'); el(d, 660, 334, 162, 30, '#3a1a0c'); el(d, 640, 330, 90, 14, '#7c4420'); el(d, 640, 329, 50, 7, '#b47a42')
        for x in (590, 660, 730): d.line(sc([(x+22*math.sin(t*5), 290-230*t) for t in np.linspace(0, 1, 40)]), fill='#f6d9b4', width=10*K, joint='curve')
        T_(d, 60, 150, 'Le premier', SE, 92, '#ffe9bf', 'lm'); T_(d, 60, 250, 'métro,', SE, 92, '#ffe9bf', 'lm'); T_(d, 60, 390, 'le premier', SE, 60, '#ffffff', 'lm'); T_(d, 60, 456, 'café.', SE, 60, '#ffffff', 'lm'); re(d, 40, 672, 430, 736, '#ffe9bf', 32); T_(d, 235, 704, 'CAFÉ DU FAUBOURG', SB, 34, '#7a1f16')
    def cirque(im, d):
        deg(im, '#0b1540', '#33246e'); [el(d, *q, 2.2, 2.2, '#ffe9a0') for q in np.c_[g.integers(0, 1024, 90), g.integers(0, 380, 90)]]
        n_ = 14; xs = np.linspace(120, 904, n_+1); [d.polygon(sc([(512, 130), (xs[i], 470), (xs[i+1], 470)]), fill=('#e02a2e', '#fff2d2')[i % 2]) for i in range(n_)]; [d.polygon(sc([(xs[i], 470), (xs[i+1], 470), (xs[i+1]+(xs[i+1]-512)*.05, 640), (xs[i]+(xs[i]-512)*.05, 640)]), fill=('#b81c24', '#ecd9ae')[i % 2]) for i in range(n_)]; [el(d, (xs[i]+xs[i+1])/2, 470, 29, 20, ('#ffcf3a', '#2a55b8')[i % 2]) for i in range(n_)]
        d.polygon(sc([(440, 640), (470, 500), (554, 500), (584, 640)]), fill='#1a0d2a'); d.polygon(sc([(512, 40), (512, 90), (590, 66)]), fill='#ffcf3a'); d.line(sc([(512, 36), (512, 134)]), fill='#fff2d2', width=5*K); d.rectangle([0, 640*K, W_*K, H_*K], fill='#ffcf3a'); T_(d, 512, 692, 'LE GRAND CIRQUE DE PARIS', SN, 64, '#a3121c')
        for s in S2: d.line(sc([(512+s*330, 0), (512+s*250, 210)]), fill='#fff', width=3*K); d.line(sc([(512+s*380, 0), (512+s*300, 218)]), fill='#fff', width=3*K); d.line(sc([(512+s*245, 210), (512+s*305, 218)]), fill='#ffcf3a', width=7*K); d.line(sc([(512+s*275, 214), (512+s*250, 262), (512+s*196, 292)]), fill='#ff6f91', width=17*K, joint='curve'); el(d, 512+s*182, 300, 14, 14, '#f1c39c'); d.line(sc([(512+s*204, 288), (512+s*150, 330), (512+s*120, 322)]), fill='#f1c39c', width=8*K, joint='curve')
        T_(d, 512, 752, 'NOËL 1990', SB, 26, '#a3121c')
    def ticket(im, d):
        deg(im, '#00857c', '#0fb8a4'); [d.line(sc([(x, 0), (x-420, 768)]), fill='#0a988c', width=26*K) for x in range(0, 1500, 120)]
        t = Image.new('RGBA', (560*K, 270*K), (0, 0, 0, 0)); q = ImageDraw.Draw(t); q.rounded_rectangle([0, 0, 560*K-1, 270*K-1], 14*K, fill='#f7d02c'); q.rectangle([0, 108*K, 560*K, 162*K], fill='#5a2c16'); q.text((30*K, 52*K), 'MÉTRO · AUTOBUS', font=FO(SB, 40*K), fill='#5a2c16', anchor='lm'); q.text((30*K, 214*K), '2e classe', font=FO(SA, 40*K), fill='#5a2c16', anchor='lm'); q.text((530*K, 214*K), 'Z 90412', font=FO(SA, 34*K), fill='#5a2c16', anchor='rm'); o = Image.new('RGBA', t.size, (0, 40, 38, 110)); o.putalpha(t.getchannel('A').point(lambda v: v*110//255)); [im.paste(a.rotate(r, expand=True, resample=3), (int(x*K), int(y*K)), a.rotate(r, expand=True, resample=3)) for r, x, y in ((13, 420, 260), (-7, 380, 380)) for a, x, y in ((o, x+14, y+18), (t, x, y))]
        T_(d, 54, 96, 'Un petit ticket,', SB, 82, '#ffffff', 'lm'); T_(d, 54, 188, 'tout Paris.', SB, 82, '#f7d02c', 'lm'); T_(d, 54, 700, 'Carnet de dix : 34 F', SA, 40, '#ffffff', 'lm')
        for x, h, w in ((70, 120, 46), (116, 170, 40), (156, 90, 60), (216, 140, 44), (260, 100, 52)): re(d, x, 640-h, x+w, 640, '#04645e'); [re(d, x+8+16*i, 650-h+22*j, x+16+16*i, 662-h+22*j, '#f7d02c') for i in range(w//18) for j in range(h//26)]
    def film(im, d):
        deg(im, '#f3e3c0', '#e9b25a'); d.polygon(sc([(130, 380), (1024, 60), (1024, 768), (1024, 690)]), fill='#fff6d8'); re(d, 60, 330, 250, 520, '#22252c', 14); el(d, 110, 290, 66, 66, '#22252c'); el(d, 220, 272, 56, 56, '#22252c'); [el(d, a+24*math.cos(k*TAU/5)*1.4, b+24*math.sin(k*TAU/5)*1.4, 13, 13, '#e9b25a') for a, b in ((110, 290), (220, 272)) for k in range(5)]; re(d, 240, 366, 300, 440, '#3a3f4a', 8); d.line(sc([(150, 520), (90, 768)]), fill='#22252c', width=14*K); d.line(sc([(170, 520), (240, 768)]), fill='#22252c', width=14*K)
        g2 = np.random.default_rng(4)
        for r, (y, R, n_) in enumerate(((560, 30, 8), (640, 38, 7), (740, 48, 6))):   # la salle, de dos : les rangées de têtes devant l'écran, les fauteuils rouges
            for k in range(n_): x = 420+(k+.5+(r % 2)*.35)*(620/n_); c = ('#5a2f1c', '#1f1a18', '#b8752c', '#7a3a22', '#d9b26a', '#3a2a24')[int(g2.integers(6))]; el(d, x, y, R*.80, R, c); el(d, x-R*.72, y+R*.2, R*.16, R*.24, '#eab98e'); el(d, x+R*.72, y+R*.2, R*.16, R*.24, '#eab98e'); re(d, x-R*1.35, y+R*.75, x+R*1.35, y+R*4, ('#8c1626', '#a51c2e', '#c4283c')[r], int(R*.5))
        T_(d, 40, 96, 'LA FÊTE', SN, 104, '#a3121c', 'lm'); T_(d, 40, 200, 'DU CINÉMA', SN, 76, '#22252c', 'lm'); re(d, 640, 24, 1000, 74, '#a3121c', 8); T_(d, 820, 50, 'Paris · été 1990', SB, 32, '#fff6d8')
    def musique(im, d):
        deg(im, '#241046', '#a02a6e'); [d.arc([(512-r)*K, (820-r)*K, (512+r)*K, (820+r)*K], 180, 360, fill=c, width=20*K) for r, c in zip(range(290, 610, 32), ('#ffcf3a', '#ff9a3a', '#ff5f56', '#ff4d92', '#b04df0', '#5a6cf5', '#2fb4e8', '#33d0a0', '#a6dd3f', '#ffe45a', '#ff9a3a'))]
        d.polygon(sc([(300, 330), (420, 300), (420, 600), (300, 630)]), fill='#c81e34'); d.polygon(sc([(720, 300), (840, 330), (840, 630), (720, 600)]), fill='#c81e34'); [d.polygon(sc([(420+25*i, 300+(14 if i % 2 else 0)), (445+25*i, 300+(0 if i % 2 else 14)), (445+25*i, 600-(0 if i % 2 else 14)), (420+25*i, 600-(14 if i % 2 else 0))]), fill=('#f2e6cc', '#d9c49a')[i % 2]) for i in range(12)]; [re(d, 312, 362+26*j, 346, 380+26*j, ('#fff', '#1a1a1a')[j % 3 == 1], 4) for j in range(9)]; [el(d, 760+28*i, 380+30*j, 9, 9, '#fff6e0') for i in range(3) for j in range(7)]
        T_(d, 512, 96, 'TOUT PARIS EN MUSIQUE', SN, 78, '#ffffff'); T_(d, 512, 186, 'le 21 juin, dans la rue et dans le métro', SE, 44, '#ffcf3a'); T_(d, 512, 716, '1990', SN, 92, '#241046')
    [page(i, f) for i, f in enumerate((neige, cafe, cirque, ticket, film, musique))]; A = np.asarray(PL)/255.; pap = np.array(Image.fromarray((g.random((2304, 2048))*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.)))/255.; A = np.clip(A*(.955+.09*pap[..., None]), 0, 1)
    for i in range(1, 4): A[:, [i*512-1]] *= .86
    for j in range(6): A[[j*384-1 if j else 0]] *= .88   # (les plis des grandes feuilles collées)
    Image.fromarray((A*255).astype('u1')).save(f'{MAT_}/affmetro.webp', quality=84, method=6); no = np.full((512, 512, 3), (128, 128, 255), 'u1'); Image.fromarray(no).save(f'{MAT_}/affmetro_n.webp', quality=80)
    # ---------- les étiquettes de la rame et du quai (1024 × 1024)
    im = Image.new('RGB', (2048, 2048), '#f2efe6'); d = ImageDraw.Draw(im); K = 2
    re(d, 0, 256, 192, 448, '#f4c21a'); re(d, 12, 268, 180, 436, '#ffffff', 12); d.polygon(sc([(70, 400), (60, 350), (72, 346), (80, 372), (78, 312), (90, 310), (96, 362), (98, 304), (111, 304), (112, 362), (118, 312), (130, 314), (128, 380), (142, 358), (152, 366), (130, 410), (84, 412)]), fill='#1d1d1f'); d.line(sc([(40, 296), (160, 420)]), fill='#d32a20', width=14*K); T_(d, 96, 285, 'NE PAS OUVRIR', SB, 17, '#1d1d1f'); T_(d, 96, 426, 'attention aux doigts', SA, 14, '#1d1d1f')
    for i, (a, b, c, e, f) in enumerate((('#1a4f9c', '#ffffff', 'LES GRANDS MAGASINS', 'le blanc en janvier', '#ffd23a'), ('#f6d8c4', '#8a1c34', 'CHOCOLAT DES GALERIES', 'fondant, croquant, à vous', '#5a2c16'), ('#17a06a', '#ffffff', 'APPRENEZ L\'ANGLAIS', 'le soir, à deux pas du métro', '#ffe45a'), ('#fbf3da', '#1f3a7a', 'THÉÂTRE DES BOULEVARDS', '« Ciel, mon métro ! » · 80 F', '#c81e34'))): re(d, i*256, 454, i*256+256, 510, a); T_(d, i*256+128, 473, c, SB, 17, b); T_(d, i*256+128, 497, e, SA, 15, f)
    re(d, 0, 512, 236, 1024, '#1b1e24'); [re(d, 10, 540+90*j, 226, 616+90*j, '#3a3226', 4) or [re(d, 16+42*i, 552+90*j, 50+42*i, 612+90*j, ('#d8262c', '#f0a81c', '#1f8a4c', '#2a62c4', '#e85a9a', '#f4ecd0', '#7a3a1c')[(i*3+j*2) % 7], 4) or re(d, 16+42*i, 570+90*j, 50+42*i, 584+90*j, ('#fff', '#ffe45a')[(i+j) % 2]) for i in range(5)] for j in range(4)]; T_(d, 118, 526, 'CONFISERIE', SB, 22, '#ffd23a'); [T_(d, 33+42*i, 912, p, SB, 15, '#fff') for i, p in enumerate(('2 F', '2 F', '5 F', '5 F', '10 F'))]; re(d, 16, 930, 220, 1010, '#c81e28', 6); T_(d, 118, 955, 'Bonbons · Gommes', SB, 19, '#fff'); T_(d, 118, 985, 'rend la monnaie', SA, 17, '#fff')
    re(d, 512, 512, 1024, 632, '#173a86'); T_(d, 660, 572, 'SORTIE', SB, 74, '#ffffff'); d.polygon(sc([(860, 572), (912, 530), (912, 556), (980, 556), (980, 588), (912, 588), (912, 614)]), fill='#ffffff')
    re(d, 512, 632, 852, 754, '#ffffff'); re(d, 518, 638, 846, 748, '#c41c1c', 6); T_(d, 682, 674, 'PASSAGE INTERDIT', SB, 31, '#fff'); T_(d, 682, 716, 'AU PUBLIC · DANGER', SB, 27, '#fff')
    im = im.resize((1024, 1024), 1); im.save(f'{MAT_}/signmetro.webp', quality=88, method=6); Image.fromarray(no[:64, :64]).save(f'{MAT_}/signmetro_n.webp', quality=80)
if 'peaumetro' in sys.argv: peaumetro(); sys.exit()
OBJ = [('quai', quai), ('sortie', sortie), ('affiche', affiche), ('pignon', pignon), ('tunnel', tunnel), ('voiture', voiture), ('battant', battant), ('tete', tete)]
if __name__ == '__main__':
    PA = [a[1:] for a in sys.argv if a.startswith('=')]; os.makedirs(OUT, exist_ok=True); TMP = lambda n: f"{OUT}/me-{n}{'-l' if LEG else ''}.pkl"
    if 'joindre' in sys.argv: D0 = {n: pickle.load(open(TMP(n), 'rb')) for n, _ in OBJ}; c = f"{OUT}/metro{'-l' if LEG else ''}.bin"; ecrire(c, D0, dict(dedans=1)); print(c, os.path.getsize(c)//1024, 'Ko', {n: len(d['T']) for n, d in D0.items()}); sys.exit()
    LUMI_ = [i for i, m in enumerate(MAT.values()) if m.get('k') in (4, 9, 10, 11)]; BL = (1., .93, .80); P0_ = VO(0, thy(4.12)); GY, GZ = P0_[1]-.50, P0_[2]-.38
    from mathutils import Matrix
    def double(n, f, T):   # les voisins, présents pour leur ombre et leur reflet : (x, tourné)
        objet(n); G.objs[n] = []; F0 = sculpt.FIN; sculpt.FIN = min(F0, .6); f(); sculpt.FIN = F0; v, _ = poser(n)
        for i, (x, r) in enumerate(T):
            w = v if i == 0 else bpy.data.objects.new(n, v.data); i and bpy.context.scene.collection.objects.link(w); w.matrix_world = Matrix.Translation((x, 0, 0)) @ (Matrix.Translation((0, -ZC*2, 0)) @ Matrix.Rotation(pi, 4, 'Z') if r else Matrix.Identity(4))
    def neons(xs, E, zs=(1, -1)):
        for x in xs:
            for s in zs: z = ZC+s*(GZ-ZC); surface((x, -z, GY), (x, -(z-s*.5), 0), 1.4, .2, E, BL); surface((x, -z, GY+.42), (x, -z, 9), 1.4, .3, E*.16, BL)
    for n, f in OBJ:
        if PA and n not in PA: continue
        rg = np.random.default_rng(sum(map(ord, n))); objet(n); G.objs[n] = []; LD[0] = N_(.34, .8) if n in ('quai', 'sortie', 'tunnel', 'pignon') else N_(.4, .9); f(); D = dict(zip('VNUMT', _maillage(n))); print(n, len(D['T']), 'triangles', round(time.time()-t0), 's', flush=True)
        if 'compte' in sys.argv: print(sorted(((int(c), list(MAT)[i]) for i, c in enumerate(np.bincount(D['M'][D['T'][:, 0]])) if c), reverse=True)[:14]); continue
        R = []
        for tour in ((0, 1) if n in ('voiture', 'battant', 'tete') else (0,)):
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 5; c_.diffuse_bounces = 4; fond((1., .95, .88), .02)
            if tour or n in ('quai', 'sortie', 'affiche', 'pignon'):   # la lumière de la station
                if n in ('quai', 'sortie', 'affiche'): double('v_', quai, [(-12, 0), (12, 0), (-12, 1), (0, 1), (12, 1)]+([(0, 0)] if n == 'affiche' else [])); neons(np.arange(-17.25, 18, 1.5), 26)
                elif n == 'pignon': double('v_', quai, [(6, 0), (6, 1), (18, 0), (18, 1)]); neons(np.arange(.75, 24, 1.5), 26)
                else: double('v_', quai, [(-6, 0), (6, 0), (-6, 1), (6, 1)]); neons(np.arange(-11.25, 12, 1.5), 26)
            elif n == 'tunnel': [lampe((x, -(ZC+3.62*math.sqrt(1-((1.95-.55)/3.05)**2)-.30), 1.93), 34, (1., .80, .52), .07) for x in (-16, -8, 0, 8, 16)]; double('v_', tunnel, [(-8, 0), (8, 0)])
            else:
                if n != 'voiture': double('v_', voiture, [(0, 0)])
                if n == 'battant': o.matrix_world = Matrix.Translation((1.8, -1.165, 0)); 
                [surface((x, -s*.5, 2.05), (x, -s*.42, 0), 1.24, .15, 11, BL) for x in np.arange(-6.1, 6.2, 1.36) for s in S2]
                if n == 'tete': lampe((7.6, 0, 1.9), 1.2, (1., .7, .4), .05)
            c = cuire(o, SPP); L = remplir(D, lisse(D, c, r=.05 if n in ('battant', 'tete') else .22 if tour else .10)); MN = list(MAT)
            if n in ('quai', 'sortie', 'pignon', 'tunnel'):   # les grandes surfaces unies : on efface le grain du calcul
                q = np.isin(D['M'], [MN.index(m) for m in ('tui', 'sqi', 'bal', 'sui', 'pli')]); L2_ = lisse(D, L, n=3, r=.55); L[q] = L2_[q]
            if tour and n in ('voiture', 'battant'):   # dehors, la lumière de la station est la même tout le long de la rame
                V_, N_x = D['V'], D['N']; q = np.isin(D['M'], [MN.index(m) for m in ('liv', 'cre', 'toi', 'alu')]) & ((np.abs(V_[:, 1]) > 1.175) | (V_[:, 2] > 2.1) if n == 'voiture' else V_[:, 1] < 0); cle = np.round(np.c_[V_[:, 2]*14, V_[:, 1]*14*(n == 'voiture'), N_x[:, 1]*3, N_x[:, 2]*3]); cle[:, 1] *= (V_[:, 2] > 2.0); cle[:, 1] += np.sign(V_[:, 1])*100; u_, iv = np.unique(cle[q], axis=0, return_inverse=True); iv = iv.ravel(); W = L[q]
                for k_ in range(len(u_)): e_ = iv == k_; W[e_] = np.percentile(W[e_], 60, axis=0)
                L[q] = W
            k = np.isin(D['M'], LUMI_); L[k] = 1.; R.append(L); print(n, tour, np.percentile(L[~k].mean(1), [2, 25, 50, 75, 98]).round(2), round(time.time()-t0), 's', flush=True)
        D['L'] = R[0]; D['J'] = R[1] if len(R) > 1 else R[0]*0; pickle.dump(D, open(TMP(n), 'wb'))

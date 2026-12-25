# La voiture à bras de la fleuriste, place des Vosges, et ses roses : la charrette peinte, ses roues à rayons, le petit auvent rayé, les seaux de zinc pleins de fleurs ; à part, la grande rose et ses pétales, un par un
#   python fleurs.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, l'avant (le client) vers -y, le sol à 0
import os; _S = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vosges.py'); exec(compile(open(_S).read(), _S, 'exec'))
for n, c in (('ch1', '#2c6b45'), ('chb', '#1f4f34'), ('jau', '#d9a93c'), ('ray', '#f4ecd8'), ('rayv', '#2f7a50'), ('r1', '#b3102a'), ('r2', '#d42a45'), ('r3', '#8a0a1e'), ('p1', '#f5c3cf'), ('p2', '#fbe3e4'), ('v1', '#6a3fa8'), ('v2', '#8d62c8'), ('b1', '#fbf8ee'), ('b2', '#efe6d0'), ('y1', '#f2c637'), ('tig', '#3f7a35'), ('tig2', '#2f6329'), ('fe1', '#3f8a40'), ('fe2', '#2f7034'), ('zi2', '#97a1a8'), ('roue', '#c23a2a'), ('kra', '#c9a273')): mat(n, c)
for n, c in (('cho', '#7fa552'), ('cho2', '#a9c878'), ('car', '#e07a28'), ('pom', '#c8322a'), ('pom2', '#d9b640'), ('nav', '#efe6ee'), ('nav2', '#a86a9a'), ('poi', '#e9efd8'), ('cag', '#c59a62'), ('cuiv', '#d08748'), ('crg', '#f6f0e2'), ('ros5', '#d88a96'), ('pap5', '#efe3c4'), ('van', '#f5e2a8'), ('fra', '#e58a95'), ('caf', '#a5774e')): mat(n, c)
cos, sin = math.cos, math.sin
def rot_(d):   # un repère dont l'axe z suit d
    d = np.array(d, float); d /= np.linalg.norm(d); a = np.cross(d, (0, 0, 1) if abs(d[2]) < .95 else (1, 0, 0)); a /= np.linalg.norm(a); return a, np.cross(d, a), d
def petale(p, R3, a, q, H, m, n=(8, 5), g=1.):   # un pétale galbé, ourlé vers le dehors, autour de l'axe R3
    ea, eb, ed = R3; w = .62+.30*(1-q); R = (.010+.040*q)*g; ouv = .04+1.10*q*q; O = []; nu, nv = n
    for v in np.linspace(0, 1, nv):
        L_ = w*sin(pi*min(1, .16+v*.66))*1.55; l = []
        for u in np.linspace(-1, 1, nu): r = R*(.35+.65*sin(min(1, v*1.5)*1.57))+ouv*v*v*.034*g; y = H*g*v*(1-.16*u*u)-ouv*.024*g*max(0, v-.72)/.28*(1+.5*u*u)+.002*g*sin(u*7+a*3)*v; l.append(np.array(p)+ea*(sin(a+u*L_)*r)+eb*(cos(a+u*L_)*r)+ed*y)
        O.append(l)
    nappe(O, m, double=True)
def rose_(p, d, g, ms, n, fin=(8, 5)):
    R3 = rot_(d)
    for i in range(n): q = i/(n-1); petale(p, R3, i*2.4, q, .068+.010*sin(q*3), ms[1] if q > .72 and i % 2 else ms[2] if q < .25 else ms[0], fin, g)
    if not LOIN: [feuille(np.array(p)+R3[2]*.004*g, R3[0]*cos(k*1.257)+R3[1]*sin(k*1.257)-R3[2]*.25, .055*g, .022*g, 'tig') for k in range(5)]
def tige_(P, r=.0060, ep=True): lisr(P, [r*1.15, r, r*.9, r], 'tig', F3(7, 5, 3), 4)
def seau_(x, y, z, r=.13, h=.27):
    lathe(x, y, z, [(0, 0), (r*.78, 0), (r*.80, .012), (r*.98, h-.02), (r*1.05, h-.012), (r*1.05, h), (r*.97, h), (r*.95, h-.05), (0, h-.05)], 'zin', F3(24, 14, 8))
    if not LOIN: [tube([(x+r*k*cos(t), y+r*k*sin(t), z+h*q) for t in np.linspace(0, 2*pi, 21)], .004, 'zi2', 5) for k, q in ((.86, .30), (.93, .68))]; lisr([(x-r*1.03, y, z+h-.02), (x-r*.8, y-r*.75, z+h*.62), (x, y-r*1.12, z+h*.44), (x+r*.8, y-r*.75, z+h*.62), (x+r*1.03, y, z+h-.02)], .0045, 'zi2', 5, 4)
def bouquet(x, y, z, r, genre, k):
    R = np.random.default_rng(40+k); n = F3(20, 15, 8)
    P = [(x+r*1.25*math.sqrt((i+.5)/n)*cos(i*2.4), y+r*1.25*math.sqrt((i+.5)/n)*sin(i*2.4), z+.20+.10*(1-(i+.5)/n)+R.uniform(-.012, .012)) for i in range(n)]
    nf = F3(120, 60, 12); A = R.uniform(0, 6.3, nf); q = np.sqrt(R.random(nf)); F_c = np.c_[x+r*1.15*q*np.cos(A), y+r*1.15*q*np.sin(A), z+.06+.16*R.random(nf)]; nuee(F_c, np.c_[np.cos(A)*1.2, np.sin(A)*1.2, .8+0*A], .052 if not LOIN else .09, ('fe1', 'fe2', 'tig', 'fe1'), 5, .5)
    for i, p in enumerate(P):
        d = np.array((p[0]-x, p[1]-y, .24)); LOIN or lisr([(x+(p[0]-x)*.4, y+(p[1]-y)*.4, z), p], .0035, 'tig', 4, 2)
        if genre == 'rose': rose_(p, d, .62, (('p1', 'p2', 'p1') if k % 2 else ('b1', 'p2', 'b2')), F3(10, 7, 4), (5, 3) if not LOIN else (3, 3))
        elif genre == 'viol':
            for j in range(F3(4, 3, 1)): c = np.array(p)+R.normal(0, .017, 3)-(0, 0, .02); [feuille(c, (cos(a), sin(a), .5), .026, .022, ('v1', 'v2')[j % 2]) for a in np.arange(5)*1.257]; boule(*c, .005, 'y1', nu=5, nv=4)
        elif genre == 'marg': ea, eb, ed = rot_(d); [feuille(np.array(p), ea*cos(a)+eb*sin(a)+ed*.25, .040, .015, 'b1') for a in np.arange(F3(12, 9, 6))*2*pi/F3(12, 9, 6)]; boule(*(np.array(p)+ed*.004), .013, 'y1', nu=8, nv=5)
        elif genre == 'tour': ea, eb, ed = rot_(d); [feuille(np.array(p), ea*cos(a)+eb*sin(a)+ed*.35, .062, .024, 'y1') for a in np.arange(F3(12, 9, 6))*2*pi/F3(12, 9, 6)]; boule(*(np.array(p)+ed*.004), .022, 'ec2', nu=8, nv=5)
        else:   # le muguet : la hampe qui se penche, ses clochettes
            Q = [np.array(p)-(0, 0, .06), np.array(p)+(0, 0, .02), np.array(p)+(d[0]*.35, d[1]*.35, .03)]; lisr(Q, .0022, 'tig', 4, 3); [boule(*(Q[0]*(1-t)+Q[2]*t+np.array((d[0]*.12*(j % 2), d[1]*.12*(j % 2), -.004))), .0085, 'b1', (1, 1, 1.15), 6, 5) for j, t in enumerate(np.linspace(.25, 1, F3(6, 4, 2)))]
def voiture():
    pc('m_voit'); lz(-.98, .98, -.46, .46, .66, .74, 'ch1', .012); lz(-1.0, 1.0, -.48, -.45, .60, .80, 'chb', .008); lz(-1.0, 1.0, .45, .48, .60, .80, 'chb', .008)
    for z0, y0, y1 in ((1.00, .00, .44), (1.30, .18, .46)): lz(-.96, .96, y0, y1, z0-.035, z0, 'ch1', .006); lz(-.96, .96, y0-.012, y0+.01, z0-.05, z0+.045, 'jau', .005)
    [lz(s*.965-.02, s*.965+.02, -.44, .46, .74, z, 'chb', .006) for s in S2 for z in (.80,)]; [tube([(s*.95, .44, .74), (s*.95, .44, 2.42)], .017, 'ch1', F3(8, 6, 4)) for s in S2]; [tube([(s*.95, -.42, .74), (s*.95, -.42, 2.20)], .015, 'ch1', F3(8, 6, 4)) for s in S2]
    LOIN or (cadre(-.92, .92, .625, .775, 'jau', -.48, .010, .012), lettres('FLEURS DE FRANCE', 0, -.482, .655, .085, .008, 'jau', SR, 1.1, 8))
    for s in S2:   # les roues : la jante cerclée de fer, le moyeu, douze rayons
        X = s*1.06; C = (.10, .42)
        for r, e, m in ((.395, .024, 'roue'), (.420, .010, 'fer')): tube([(X, C[0]+r*cos(t), C[1]+r*sin(t)) for t in np.linspace(0, 2*pi, F3(41, 25, 13))], e, m, F3(8, 6, 4))
        for i in range(F3(12, 12, 6)): t = i*2*pi/F3(12, 12, 6)+.1; tube([(X, C[0]+.05*cos(t), C[1]+.05*sin(t)), (X, C[0]+.38*cos(t), C[1]+.38*sin(t))], .011, 'roue', F3(6, 5, 3))
        tube([(X-.06, C[0], C[1]), (X+.06, C[0], C[1])], .055, 'jau', F3(12, 8, 5)); tube([(X+.06*s, C[0], C[1]), (X+.085*s, C[0], C[1])], .026, 'fer', 8)
        lisr([(s*.70, .46, .68), (s*.60, .90, .74), (s*.56, 1.30, .86)], [.026, .022, .017], 'kra', F3(8, 6, 4), 5)   # le brancard
        tube([(s*.80, -.38, .66), (s*.80, -.40, .0)], .020, 'kra', 7)   # la béquille
    tube([(-1.06, .10, .42), (1.06, .10, .42)], .022, 'fer', 7)
    n = F3(14, 14, 8)   # l'auvent rayé, ses festons
    for i in range(n):
        x0, x1 = -1.12+2.24*i/n, -1.12+2.24*(i+1)/n; m = 'rayv' if i % 2 else 'ray'; f = lambda x, t: (x, .54-1.22*t, 2.46-.34*t-.045*sin(pi*t)-.012*sin((x-x0)/(x1-x0)*pi)); nappe([[f(x, t) for x in np.linspace(x0, x1, F3(5, 4, 2))] for t in np.linspace(0, 1, F3(8, 5, 3))], m, double=True)
        nappe([[(x, -.68-.006*t, 2.12-t*(.075+.055*sin((x-x0)/(x1-x0)*pi))) for x in np.linspace(x0, x1, F3(9, 6, 3))] for t in (0, .5, 1)], m, double=True)
    for j, (x, y, z, r, g) in enumerate(((-.74, .24, 1.0, .125, 'viol'), (-.37, .22, 1.0, .125, 'rose'), (.0, .22, 1.0, .125, 'marg'), (.37, .22, 1.0, .125, 'rose'), (.74, .24, 1.0, .125, 'mug'), (-.62, .34, 1.30, .115, 'tour'), (-.21, .34, 1.30, .115, 'rose'), (.21, .34, 1.30, .115, 'viol'), (.62, .34, 1.30, .115, 'marg'), (-.70, -.20, .74, .14, 'mug'), (.70, -.20, .74, .14, 'rose'), (-.36, -.25, .74, .12, 'marg'), (.37, -.25, .74, .12, 'viol'))): seau_(x, y, z, r); bouquet(x, y, z+.23, r, g, j)
    seau_(0, -.24, .74, .165, .30)   # le seau des grandes roses rouges (posées à part)
    R = np.random.default_rng(3); nf = F3(150, 70, 14); A = R.uniform(0, 6.3, nf); q = np.sqrt(R.random(nf)); nuee(np.c_[.19*q*np.cos(A), -.24+.19*q*np.sin(A), 1.0+.20*R.random(nf)], np.c_[np.cos(A), np.sin(A), .9+0*A], .058 if not LOIN else .10, ('fe1', 'fe2', 'tig', 'fe1'), 5, .5)
    if not LOIN: tube([(.86, -.44, 1.92), (.86, -.44, 1.60)], .003, 'fer', 4); lz(.72, 1.0, -.455, -.445, 1.36, 1.60, 'no2', .005); cadre(.72, 1.0, 1.36, 1.60, 'kra', -.455, .010, .014); lettres('2 SOUS', .86, -.458, 1.50, .045, .002, 'blc', SR, 1., 6); lettres('LE BOUQUET', .86, -.458, 1.43, .026, .002, 'blc', SR, 1., 6)
def roses():   # la grande rose rouge (l'origine au cœur, la tige dessous) ; sans son dernier pétale, qui s'envolera
    pc('m_rose'); T = [(.02, .01, -.62), (.006, -.012, -.40), (-.008, .006, -.18), (0, 0, 0)]; tige_(T)
    if not LOIN:
        for k in range(9): z = -.56+k*.058; a = k*2.4; p = np.array((.004*sin(z*20), 0, z)); d = np.array((cos(a), sin(a), .35)); lisr([p, p+d*.013, p+d*.021-(0, 0, .003)], [.0046, .0026, .0004], 'tig2', 5, 2)
    for z, a, l in ((-.42, .5, .17), (-.30, 2.9, .15), (-.20, 4.7, .13)): d = np.array((cos(a), sin(a), .55)); b = np.array((0, 0, z)); lisr([b, b+d*l*.5], .0030, 'tig', 4, 2); [feuille(b+d*l*.5*(1 if k == 0 else .8), (cos(a+k*.95), sin(a+k*.95), .30), l*(.62 if k == 0 else .46), l*.36, 'fe1' if k else 'fe2', .2*k) for k in (0, 1, -1)]
    rose_((0, 0, 0), (0, 0, 1), 1., ('r1', 'r2', 'r3'), F3(30, 20, 7), (9, 6) if not LOIN else (4, 3))
def roue_(X, y, r, m='roue', n=12, e=1.):   # la jante cerclée de fer, le moyeu, les rayons
    s = 1 if X > 0 else -1; C = (y, r+.02)
    for q, w, mm in ((r-.025, .024*e, m), (r, .010, 'fer')): tube([(X, C[0]+q*cos(t), C[1]+q*sin(t)) for t in np.linspace(0, 2*pi, F3(41, 25, 13))], w, mm, F3(8, 6, 4))
    for i in range(F3(n, n, 6)): t = i*2*pi/F3(n, n, 6)+.1; tube([(X, C[0]+.05*cos(t), C[1]+.05*sin(t)), (X, C[0]+(r-.04)*cos(t), C[1]+(r-.04)*sin(t))], .011*e, m, F3(6, 5, 3))
    tube([(X-.06, C[0], C[1]), (X+.06, C[0], C[1])], .050*e, 'jau', F3(12, 8, 5)); tube([(X+.06*s, C[0], C[1]), (X+.085*s, C[0], C[1])], .024, 'fer', 8)
def quatre_saisons():   # la charrette des quatre-saisons : les cageots de légumes et de fruits, les ardoises des prix, la balance de cuivre ; les brancards vers +y (la marchande)
    pc('m_qs'); lz(-.62, .62, -1.05, .95, .80, .87, 'kra', .012); [lz(s*.64-.02, s*.64+.02, -1.07, .97, .78, .98, 'ch1', .008) for s in S2]; [lz(-.64, .64, y-.02, y+.02, .78, .98, 'ch1', .008) for y in (-1.07, .97)]; [roue_(s*.76, 0, .52) for s in S2]; tube([(-.8, 0, .54), (.8, 0, .54)], .022, 'fer', 7)
    for s in S2: lisr([(s*.50, .95, .84), (s*.46, 1.45, .92), (s*.42, 1.95, 1.0)], [.028, .024, .018], 'kra', F3(8, 6, 4), 5); tube([(s*.50, -.90, .80), (s*.50, -.92, 0)], .022, 'kra', 7)
    R = np.random.default_rng(8)
    def cageot(x, y, w, d, z=.87, h=.13):
        for k in range(F3(3, 2, 1)): q = z+.012+k*h/3; [lz(x-w, x+w, y+t*d-.006, y+t*d+.006, q, q+.030, 'cag', .003) for t in S2]; [lz(x+t*w-.006, x+t*w+.006, y-d, y+d, q, q+.030, 'cag', .003) for t in S2]
    def tas(x, y, w, d, f, n, z=.95):
        for i in range(n): u, v = R.uniform(-1, 1, 2); f(x+u*w*.86, y+v*d*.86, z+.13*(1-max(abs(u), abs(v)))*R.random()+.02*(i % 3), i)
    def chou(x, y, z, i): boule(x, y, z+.04, .070, 'cho2', nu=F3(10, 7, 5), nv=F3(7, 5, 3)); [feuille((x+.02*cos(a), y+.02*sin(a), z), (cos(a), sin(a), 1.0+.5*(j % 2)), .135, .13, 'cho' if j % 3 else 'cho2', 0, -.35) for j, a in enumerate(np.arange(F3(9, 6, 3))*2*pi/F3(9, 6, 3)+i)]
    def carotte(x, y, z, i): a = R.normal(1.57, .25); d = np.array((cos(a), sin(a), 0)); p = np.array((x, y, z)); lisr([p-d*.09, p, p+d*.10], [.005, .017, .021], 'car', F3(8, 6, 4), 3); LOIN or [feuille(p+d*.10, d+R.normal(0, .35, 3), .10, .02, 'fe1') for _ in range(3)]
    def pomme(x, y, z, i): boule(x, y, z, .040, 'pom' if i % 4 else 'pom2', (1, 1, .9), F3(10, 7, 5), F3(7, 5, 3)); LOIN or tube([(x, y, z+.030), (x+.006, y, z+.050)], .0022, 'kra', 4)
    def poire(x, y, z, i): lisr([(x, y, z-.03), (x, y, z), (x+.008, y, z+.045), (x+.012, y, z+.06)], [.030, .038, .018, .004], 'pom2', F3(9, 6, 4), 3)
    def navet(x, y, z, i): boule(x, y, z, .042, 'nav', nu=F3(9, 6, 4), nv=F3(6, 4, 3)); boule(x, y, z+.012, .040, 'nav2', (1, 1, .8), F3(9, 6, 4), F3(6, 4, 3)); LOIN or [feuille((x, y, z+.04), (R.normal(0, .5), R.normal(0, .5), 1), .09, .03, 'fe1') for _ in range(3)]
    def poireau(x, y, z, i): p = np.array((x, y, z)); lisr([p-(0, .20, 0), p, p+(0, .10, .01)], [.012, .013, .018], 'poi', F3(7, 5, 4), 2); [feuille(p+(0, .09, 0), (R.normal(0, .3), 1, R.uniform(0, .4)), .20, .035, 'fe2') for _ in range(F3(4, 3, 2))]
    for (x, y), f, n in zip(((-.31, -.80), (.31, -.80), (-.31, -.27), (.31, -.27), (-.31, .26), (.31, .26)), (chou, carotte, pomme, navet, poireau, poire), (F3(8, 7, 5), F3(26, 18, 8), F3(30, 20, 9), F3(20, 14, 7), F3(12, 9, 5), F3(24, 16, 8))): cageot(x, y, .28, .25); tas(x, y, .27, .24, f, n)
    lathe(-.30, .74, .87, [(.07, 0), (.02, .03), (.02, .16), (.0, .17)], 'cuiv', F3(14, 9, 6)); tube([(-.48, .74, 1.05), (-.12, .74, 1.05)], .008, 'cuiv', 6); [(lathe(x, .74, .98, [(0, 0), (.075, .012), (.085, .03), (.075, .022), (0, .01)], 'cuiv', F3(16, 10, 6)), LOIN or [tube([(x+.07*cos(a), .74+.07*sin(a), 1.0), (x, .74, 1.05)], .0015, 'fer', 3) for a in (0, 2.1, 4.2)]) for x in (-.48, -.12)]; pomme(-.12, .74, 1.03, 1); lz(.12, .48, .62, .86, .87, .90, 'pap5', .004)
    if not LOIN:
        for (x, y, t) in ((-.31, -1.09, 'CHOUX'), (.31, -1.09, 'CAROTTES')): lz(x-.15, x+.15, y-.008, y+.004, 1.0, 1.16, 'no2', .004); lettres(t, x, y-.010, 1.085, .036, .002, 'blc', SR, 1., 6); lettres('2 SOUS', x, y-.010, 1.03, .032, .002, 'blc', SR, 1., 6)
def glaces():   # la voiture du glacier : la caisse crème à filets, les colonnettes torses, le dais festonné, les sorbetières de cuivre à couvercle, les cornets
    pc('m_glace'); lz(-.86, .86, -.42, .42, .48, 1.16, 'crg', .02); lz(-.92, .92, -.48, .48, 1.16, 1.21, 'mbl', .012); lz(-.90, .90, -.46, .46, .44, .49, 'ros5', .01)
    for y, s in ((-.42, 1), (.42, -1)):
        with G.at(0, 0, 0, rz=0 if s > 0 else pi): LOIN or (cadre(-.80, .80, .53, 1.11, 'or1', -.42, .012, .016), lettres('GLACES', 0, -.43, .80, .20, .012, 'bdx', SR, 1.1, 9), lettres('VANILLE · FRAISE · CAFÉ', 0, -.43, .62, .075, .008, 'or1', SR, 1.05, 7))
    for x in (-.84, .84):
        for y in (-.40, .40): tube([(x+.010*cos(k*1.2), y+.010*sin(k*1.2), 1.21+k*.047) for k in range(F3(24, 24, 3))] if not LOIN else [(x, y, 1.21), (x, y, 2.30)], .017, 'crg', F3(8, 6, 4)); boule(x, y, 1.24, .032, 'or1', nu=8, nv=5)
    n = F3(16, 16, 8)
    for d, ax in ((-1, 0), (1, 0), (-1, 1), (1, 1)):
        L_ = (1.0, .56) if ax == 0 else (.56, 1.0)
        for i in range(n):
            a0, a1 = -L_[0]+2*L_[0]*i/n, -L_[0]+2*L_[0]*(i+1)/n; m = 'ros5' if i % 2 else 'crg'; g = lambda a, t: ((a*(1-t*(1-.02 if ax else .44)), d*L_[1]*(1-t)) if ax == 0 else (d*(L_[1]-t*.44), a*(1-t)))+(2.28+.34*t+.05*sin(pi*t),)
            nappe([[g(a, t) for a in np.linspace(a0, a1, 3)] for t in np.linspace(0, 1, F3(6, 4, 2))], m, double=True); nappe([[g(a, 0)[:2]+(2.28-t*(.07+.05*sin((a-a0)/(a1-a0)*pi)),) for a in np.linspace(a0, a1, F3(7, 5, 3))] for t in (0, 1)], m, double=True)
    boule(0, 0, 2.70, .05, 'or1', nu=12, nv=8)
    for x, m in ((-.45, 'van'), (0, 'fra'), (.45, 'caf')):
        lathe(x, 0, 1.21, [(.150, 0), (.150, .20), (.158, .205), (.158, .225), (.150, .23), (.13, .23), (.128, .17), (0, .17)], 'cuiv', F3(26, 16, 9)); boule(x, 0, 1.39, .11, m, (1, 1, .45), F3(14, 9, 6), F3(8, 5, 3))
        with G.at(x+.17, .20, 1.21, rx=-.9): lathe(0, 0, .02, [(.152, 0), (.150, .03), (.09, .10), (.02, .13), (.022, .16), (0, .175)], 'cuiv', F3(24, 14, 8))
    for i in range(F3(9, 7, 4)): x = -.72+.05*i; lathe(x, -.30, 1.21, [(.004, 0), (.028, .11), (.031, .112), (.024, .108)], 'cag', F3(10, 7, 5))
    for i in range(3): lathe(.52+.12*i, -.30, 1.21, [(.03, 0), (.006, .01), (.006, .05), (.04, .07), (.048, .13), (.044, .13), (.036, .075), (0, .065)], 'verb' if 'verb' in MAT else 'crg', F3(14, 9, 6)); boule(.52+.12*i, -.30, 1.345, .038, ('van', 'fra', 'caf')[i], nu=10, nv=7)
    [[roue_(s*.94, y, .28, 'ros5', 10, .8) for s in S2] for y in (-.26, .26)]; [tube([(-.94, y, .30), (.94, y, .30)], .016, 'fer', 6) for y in (-.26, .26)]; lisr([(-.5, .42, .9), (-.5, .62, .98), (0, .68, 1.0), (.5, .62, .98), (.5, .42, .9)], .016, 'cuiv', 7, 5)
def camelot():   # l'éventaire du camelot : la caisse où il monte, la table pliante à tréteaux, les almanachs, les lacets, les images, l'affiche peinte
    pc('m_came'); lz(-.80, .80, -.38, .38, .88, .915, 'kra', .006)
    for s in S2: [lisr([(s*.62, -y*.34, 0), (s*.62, y*.34, .88)], .018, 'cag', 6, 1) for y in S2]; tube([(s*.62, 0, .44), (0, 0, .44)], .012, 'cag', 5)
    nappe([[(x, -.385-.008*sin(x*20)*t, .915-.42*t) for x in np.linspace(-.80, .80, F3(41, 21, 9))] for t in np.linspace(0, 1, 4)], 'bdx', double=True); R = np.random.default_rng(5)
    for i in range(F3(12, 9, 6)):
        with G.at(-.66+(i % 6)*.25, -.20+(i//6)*.24, .915, rz=R.normal(0, .12)):
            h = .006+.022*R.random(); lz(-.085, .085, -.10, .10, 0, h, 'pap5', .002); LOIN or (cadre(-.07, .07, -.085, .085, ('bdx', 'ble', 'vt')[i % 3], 0, 0, .006) if 0 else [bt(-.055, .055, .055-w, .061-w, h, h+.002, ('bdx', 'ble', 'vt')[i % 3]) for w in (0, .02, .10)], bt(-.045, .045, -.02, .025, h, h+.002, ('r1', 'emb', 'jau')[i % 3]))
    for i in range(F3(14, 10, 5)): x = -.62+.095*i; LOIN or lisr([(x, .36, .95), (x+.008, .375, .80), (x-.004, .38, .62+.03*(i % 3))], .004, ('no', 'r1', 'jau', 'ble')[i % 4], 4, 3)
    [tube([(s*.86, .30, 0), (s*.86, .30, 2.30)], .016, 'kra', 7) for s in S2]; lz(-.90, .90, .28, .32, 1.92, 2.30, 'crg', .008); LOIN or (cadre(-.86, .86, 1.95, 2.27, 'r1', .28, .008, .014), lettres('EXPOSITION 1900', 0, .275, 2.11, .115, .006, 'r1', SR, 1.05, 8), lettres('ALMANACHS · LACETS · ÉPINGLES', 0, .275, 2.0, .060, .005, 'no2', SR, 1.0, 7)); lz(-.32, .32, .55, 1.0, 0, .36, 'cag', .012); LOIN or [bt(-.33, .33, .54, .551, z, z+.012, 'kra') for z in (.11, .23)]
if __name__ == '__main__':
    tout = preparer(lambda: (voiture(), roses(), quatre_saisons(), glaces(), camelot())); tout(False); tout(True); [G.objs.pop(n) for n in list(G.objs) if not G.objs[n]]; U_ = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in U_]
    finition('fleurs', sols={'m_rose': None}, vu=[], voisins={}, r_l=.04, clair=.14)

# Le petit théâtre de Clopin : les deux marionnettes à gaine (le fou, la petite sonneuse), le décor de papier découpé, la cloche d'or, la rampe ; deux finesses
#   python marionnettes.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers les enfants, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/fous.py").read().split("SH, W = ")[0]+"\n"+[l for l in open(ICI+"/fous.py") if l.startswith("disque")][0])
from glaise import Glaise, reduire
for n, c in (('peau', '#dc9f74'), ('joue2', '#cf5f4c'), ('levre', '#a82a2c'), ('cheveu', '#6b3416'), ('cheveu2', '#84451f'), ('fichu', '#c3202b'), ('robe', '#23713f'), ('robe2', '#1a5a31'), ('tabl', '#f3ecdc'), ('iris', '#2f6a4a'), ('iris2', '#3f5fa8'), ('ciel0', '#0c1338'), ('ciel1', '#1b2a66'), ('ciel2', '#3d4a93'), ('ciel3', '#8a6aa0'), ('ciel4', '#d99a6e'), ('pierre0', '#e9d6ab'), ('pierre1', '#c9ae7c'), ('ombre0', '#5b4568'), ('eau0', '#24478c'), ('eau1', '#3b6cb4'), ('fen', '#ffd873'), ('nuage', '#cfc6e4'), ('luth', '#a8682c')): mat(n, c)
def objet(n): G.objet(n)
def peau(g, m, nf): V, F = g.peau(2); V, F = reduire(V, F, nf); G.add(V, F, m, L=9)
def tete(fille):
    g = Glaise((-.085, -.105, -.095), (.085, .085, .10), .0021 if not LOIN else .003)
    g.ell((0, 0, .008), (.060, .058, .064), .01); g.ell((0, -.012, -.028), (.046, .044, .038), .02)   # le crâne, la mâchoire
    if fille: g.ell((0, -.052, -.052), (.012, .010, .011), .018); [g.ell((q*.032, -.040, -.022), (.021, .018, .019), .014) for q in S2]; g.cone((0, -.056, .004), (0, -.070, -.010), .0045, .0075, .010)
    else: g.cone((0, -.045, -.050), (0, -.078, -.066), .015, .0085, .016); [g.ell((q*.034, -.044, -.018), (.020, .018, .017), .012) for q in S2]; g.cone((0, -.054, .014), (0, -.086, .002), .009, .014, .010); g.ell((0, -.088, -.004), (.0125, .011, .011), .006); [g.meche([(q*.012, -.062, .034), (q*.026, -.060, .044), (q*.042, -.046, .034)], [.004, .006, .003], .008) for q in S2]
    for q in S2: g.ell((q*.022, -.056, .016), (.0135, .008, .0125), .008, True)   # les orbites
    r = .021 if fille else .030; P = [(x*r, -.060+.32*abs(x*r)-(0 if fille else .004), -.030-(.004 if fille else 0)+(.007 if fille else .012)*x*x) for x in np.linspace(-1, 1, 7)]; g.meche(P, [.0016, .0035 if fille else .006, .0016], .004, 5, True); g.meche([(x, y+.001, z-.0065) for x, y, z in P[1:-1]], [.002, .005, .002], .006)
    for q in S2: g.ell((q*.060, .002, .004), (.009, .012, .016), .006); g.ell((q*.066, -.004, .004), (.004, .007, .010), .004, True)
    g.cone((0, .005, -.05), (0, .008, -.092), .024, .022, .015); peau(g, 'peau' if fille else 'carton', F_(5200, 1500))
    for q in S2:
        boule(q*.022, -.0475, .016, .0118, 'blanc', nu=F_(18, 10), nv=F_(12, 7)); d = np.array((q*.05, -1, -.05)); d /= np.linalg.norm(d); c = np.array((q*.022, -.0475, .016)); boule(*(c+d*.0072), .0062, 'iris' if fille else 'iris2', nu=12, nv=8); boule(*(c+d*.0106), .0034, 'fer', nu=8, nv=6); boule(*(c+d*.0128+np.array((.0022, 0, .0026))), .0013, 'blanc', nu=6, nv=4)
        lisr([(q*.0095, -.0580, .0205), (q*.022, -.0620, .0285), (q*.0345, -.0525, .0205)], [.0011, .0022, .0009], 'fer', 6, 6)   # les cils
        lisr([(q*.010, -.0585, .038+(0 if fille else .004)), (q*.024, -.0585, .0445+(0 if fille else .010)), (q*.040, -.0465, .037)], [.0012, .0028 if fille else .0036, .0008], 'cheveu' if fille else 'v0', 6, 6)   # les sourcils
        n = F_(12, 8); c = np.array((q*.035, -.0585 if fille else -.0600, -.019)); nx = np.array((q*.62, -1, .05)); nx /= np.linalg.norm(nx); a = np.cross(nx, (0, 0, 1)); a /= np.linalg.norm(a); b = np.cross(a, nx); pl([tuple(c+(a*cos(t)+b*sin(t))*.0095) for t in np.arange(n)*2*pi/n][::-1 if True else 1], 'joue2' if fille else 'v0')
    lisr([(x, y-.0012, z-.0035) for x, y, z in P[1:-1]], [.001, .0032 if fille else .0042, .001], 'levre', 8, 8)
    if not fille: boule(0, -.0925, -.0035, .0118, 'v0', nu=12, nv=8); lisr([(x, y-.0006, z+.001) for x, y, z in P[1:-1]], [.0008, .0018, .0008], 'blanc', 6, 8)
def robe(fille):
    nu, nv = F_(96, 40), F_(18, 9); mm = ('robe', 'robe') if fille else ('v0', 'jaune'); R = lambda v: .040+.040*v**.85+(.006 if fille else 0)*v**3
    for d in (0, 1): nappe([[((R(v)+.0065*v*cos(a*(12 if fille else 8)))*sin(a), -(R(v)+.0065*v*cos(a*(12 if fille else 8)))*cos(a)*.82, .20-.215*v) for a in np.linspace(d*pi, d*pi+pi, nu//2+1)] for v in np.linspace(0, 1, nv+1)], mm[d], double=True)
    B = [((R(1)+.0065*cos(a*(12 if fille else 8))+.001)*sin(a), -(R(1)+.0065*cos(a*(12 if fille else 8))+.001)*cos(a)*.82) for a in np.linspace(0, 2*pi, nu+1)]
    tube([(x, y, -.014) for x, y in B], .0024, 'or', 5); tube([(x*.985, y*.985, .004) for x, y in B], .0013, 'or', 4)
    for k in range(F_(24, 14)):
        a = k*2*pi/F_(24, 14); r = R(1)+.0065*cos(a*(12 if fille else 8)); x, y = r*sin(a), -r*cos(a)*.82
        if fille: boule(x*1.0, y*1.0, -.005, .0026, 'or', nu=6, nv=4)
        else: tube([(x, y, -.014), (x, y, -.021)], .0008, 'or', 4); boule(x, y, -.0245, .0042, 'or', nu=8, nv=6)
    if fille:   # le tablier à dentelle, noué ; le lacet du corsage
        f = lambda a, v: ((R(v)+.0065*v+.0022)*sin(a), -(R(v)+.0065*v+.0022)*cos(a)*.82, .20-.215*v); T = [[f(a, v) for a in np.linspace(-.72-.12*v, .72+.12*v, F_(22, 12))] for v in np.linspace(.34, .84, F_(12, 6))]; nappe(T, 'tabl', double=True, vers=(0, -1, 0)); [boule(x, y-.0008, z-.001, .0042, 'tabl', (1, .5, 1), 7, 5) for x, y, z in T[-1]]; [lisr([(x, y-.0012, z+.012) for x, y, z in T[-1]], .0009, 'v0', 4, 1)]; tube([f(a, .33) for a in np.linspace(0, 2*pi, 30)], .0036, 'v0', 6)
        for k in range(4): z = .186-k*.012; [tube([(q*.010, -.0365-.0022*k, z), (-q*.010, -.0365-.0022*k, z-.010)], .0010, 'or', 4) for q in S2]
        for q in S2: boule(q*.012+.0, .046, .128, .011, 'v0', (1.3, .5, .8), 10, 7); lisr([(q*.004, .048, .126), (q*.016, .062, .09), (q*.012, .072, .055)], [.003, .005, .004], 'v0', 6, 6)
    else:   # les losanges brodés
        for k in range(8):
            a = (k+.5)*pi/4; v = .60; r = R(v)+.0045; P = [(r*sin(a+da), -r*cos(a+da)*.82, .20-.215*(v+dv)) for da, dv in ((0, -.16), (.17, 0), (0, .16), (-.17, 0))]; pl(P[::-1], 'v2' if k < 4 else 'v0'); boule(r*1.02*sin(a), -r*1.02*cos(a)*.82, .20-.215*v, .003, 'or', nu=6, nv=4)
    # la collerette
    if fille:
        for z, r in ((.199, .058), (.193, .066)): nappe([[((.030+(r-.030)*t+.0)*sin(a), -(.030+(r-.030)*t)*cos(a), z+.006*t*sin(a*18)-.006*t) for a in np.linspace(0, 2*pi, F_(108, 54))] for t in (0, .5, 1)], 'tabl', double=True, vers=(0, 0, 1))
    else:
        for k in range(8): a = k*pi/4+.2; m = ('v0', 'v2', 'jaune', 'v0')[k % 4]; s, c = sin(a), -cos(a); da = .36; P = [(.030*sin(a-da), -.030*cos(a-da), .205), (.030*sin(a+da), -.030*cos(a+da), .205), (.056*sin(a+da*.62), -.056*cos(a+da*.62), .199), (.082*s, .082*c, .180), (.056*sin(a-da*.62), -.056*cos(a-da*.62), .199)]; pl(P, m); pl([(x, y, z-.002) for x, y, z in P][::-1], m); boule(.084*s, .084*c, .177, .0062, 'or', nu=10, nv=7)
def bras(fille, q):   # épaule en (0,0,0), le bras vers q·x
    m = 'robe' if fille else ('v0' if q < 0 else 'jaune'); nu = F_(18, 10); nappe([[(q*(.058*v-.004), (.013+.007*v+.0016*v*sin(5*a))*cos(a), (.013+.007*v+.0016*v*sin(5*a))*sin(a)-.004*v) for a in np.linspace(0, 2*pi, nu+1)] for v in np.linspace(0, 1, F_(9, 5))], m, double=True); tube([(q*.054, .0205*cos(a), .0205*sin(a)-.004) for a in np.linspace(0, 2*pi, nu+1)], .0024, 'tabl' if fille else 'or', 5)
    g = Glaise((min(q*.045, q*.112), -.03, -.034), (max(q*.045, q*.112), .03, .030), .0016 if not LOIN else .0024); X = lambda *p: (q*p[0], p[1], p[2]); g.cone(X(.046, 0, -.004), X(.070, 0, -.003), .0085, .0095, .004); g.ell(X(.077, 0, -.003), (.0125, .0085, .0125), .005)
    for k, (z, l) in enumerate(((.008, .017), (.0025, .020), (-.0035, .019), (-.0095, .015))): g.cone(X(.084, 0, z), X(.084+l, -.0015-.001*k, z*1.25), .0036, .0030, .003)
    g.cone(X(.072, -.004, .008), X(.082, -.013, .020), .0040, .0032, .004); peau(g, 'peau' if fille else 'blanc', F_(1300, 500))
def cloche(s=1., m='or'):   # l'anse en haut, à l'origine
    lathe(0, 0, -.150*s, [(.066*s, 0), (.070*s, .004*s), (.064*s, .016*s), (.052*s, .040*s), (.044*s, .075*s), (.040*s, .100*s), (.030*s, .118*s), (.012*s, .126*s), (0, .127*s)], m, F_(36, 18), L=9); lathe(0, 0, -.150*s, [(.060*s, 0), (.046*s, .04*s), (.036*s, .1*s), (0, .114*s)], 'or2', F_(24, 14)); [tube([(r*s*cos(a), r*s*sin(a), -.150*s+z*s) for a in np.linspace(0, 2*pi, F_(36, 18))], .0018*s, 'or2', 5) for z, r in ((.022, .062), (.030, .058), (.092, .0425))]
    tube([(.012*s*cos(a), 0, -.018*s+.018*s*sin(a)) for a in np.linspace(-.6, pi+.6, 14)], .004*s, 'or2', 6); lisr([(0, 0, -.04*s), (.004*s, 0, -.10*s), (.006*s, 0, -.148*s)], .003*s, 'fer', 5, 4); boule(.006*s, 0, -.156*s, .0105*s, 'fer', nu=10, nv=7)
for f, n in ((False, 'fou'), (True, 'son')):
    objet(n+'_corps'); robe(f)
    for q in S2:
        objet(f'{n}_bras{0 if q < 0 else 1}'); bras(f, q)
        if f and q > 0:
            with G.at(.098, -.004, -.004): cloche(.42)
    objet(n+'_tete'); tete(f)
    if not f:   # le bonnet à trois cornes, ses grelots
        nappe([[((.0665-.004*v)*cos(a)*(1-.55*v**2.2), (.0650-.004*v)*sin(a)*(1-.55*v**2.2)+.004, .034+.046*v+.012*(1-v)*sin(a)) for a in np.linspace(0, 2*pi, F_(40, 22))] for v in np.linspace(0, 1, F_(8, 5))], 'v2'); tube([(.068*cos(a), .0665*sin(a)+.004, .034+.012*sin(a)+.0016*sin(a*12)) for a in np.linspace(0, 2*pi, F_(60, 30))], .0062, 'or', 7)
        for q, m in ((-1, 'v0'), (1, 'v2')): corne([(q*.026, .004, .066), (q*.066, .002, .108), (q*.112, -.006, .100), (q*.134, -.012, .058)], [.036, .027, .016, .006], m, .0125)
        corne([(0, .014, .072), (.004, .016, .124), (-.008, -.004, .160), (.004, -.040, .164)], [.034, .024, .015, .006], 'jaune', .0125)
    else:   # les cheveux, les nattes, le fichu à pois noué sous le menton
        for q in S2:
            for k in range(F_(9, 5)): t = k/8; lisr([(q*.004, -.040+.010*t, .066-.002*k), (q*(.030+.012*t), -.052+.030*t, .050-.004*k), (q*(.056+.004*t), -.026+.022*t, .018-.012*t)], [.004, .0062, .003], ('cheveu', 'cheveu2')[k % 2], 6, F_(8, 4))
            for j in range(F_(9, 6)): s = j/F_(8, 5); [boule(q*(.063+.012*s)+.0042*cos(j*pi+w*pi), -.012-.010*s+.003*sin(j*pi+w*pi), -.012-.095*s, .0098-.0035*s, ('cheveu', 'cheveu2')[w], (.9, .9, 1.25), F_(10, 6), F_(8, 5)) for w in (0, 1)]
            x, y, z = q*.0755, -.022, -.112; [boule(x+w*.008, y-.004, z, .0068, 'v0', (1.3, .6, .8), 9, 6) for w in S2]; lisr([(x, y, z), (x+q*.002, y-.002, z-.012), (x, y, z-.024)], [.006, .0055, .001], 'cheveu', 7, 4)
        nappe([[(.0695*cos(a)*sin(v), .010+.0695*sin(a)*sin(v)*(1 if sin(a) > 0 else .86), .010+.0735*cos(v)+.020*max(0, -sin(a))*v*v*.55) for a in np.linspace(0, 2*pi, F_(48, 26))] for v in np.linspace(.02, 1.62, F_(16, 9))], 'fichu', double=True, vers=(0, 0, 1)); g_ = R_.random
        for k in range(F_(46, 20)): v = math.acos(1-1.0*(k+.5)/F_(46, 20)); a = k*2.39996; r = .0700; boule(r*cos(a)*sin(v), .010+r*sin(a)*sin(v)*(1 if sin(a) > 0 else .86), .0103+.0740*cos(v)+.020*max(0, -sin(a))*v*v*.55, .0030, 'jaune', nu=7, nv=5)
        lisr([(0, .070, .002), (.004, .080, -.020), (0, .078, -.046)], [.020, .016, .003], 'fichu', 8, 6)
objet('cloche'); cloche(1.)
# le théâtre de papier : cinq plans découpés, bordés d'or ; Paris la nuit, Notre-Dame, la Seine
objet('papier'); L9, H9 = .84, 1.22
bl = ['ciel4', 'ciel3', 'ciel2', 'ciel1', 'ciel0', 'ciel0']; [nappe([[(x, -.005-.004*k, z+(.018*sin(x*9+k*2)+.010*sin(x*21+k)) * (0 if z in (.30, H9) else 1)) for x in np.linspace(-L9, L9, F_(60, 26))] for z in (.30, .30+(H9-.30)*(1-k/6))], bl[5-k] if False else bl[::-1][k], vers=(0, -1, 0)) for k in range(6)]
def etoile(x, y, z, r, m='or', n=5, a0=pi/2): pl([(x+r*(1 if j % 2 == 0 else .42)*cos(a0+j*pi/n), y, z+r*(1 if j % 2 == 0 else .42)*sin(a0+j*pi/n)) for j in range(2*n)], m)
for k in range(F_(46, 26)): etoile(-.80+1.6*R_.random(), -.034, .78+.42*R_.random(), .007+.011*R_.random()**2, 'fen')
fil = lambda P, r=.0028, m='or': tube([tuple(p) for p in P], r, m, 5)
c_, z_ = .46, .99; disque(c_, -.045, z_, .125, 'fen'); fil([(c_+.127*cos(a), -.047, z_+.127*sin(a)) for a in np.linspace(0, 2*pi, 36)]); [boule(c_+a, -.047, z_+b, r, 'jaune', (1, .25, 1), 10, 6) for a, b, r in ((-.045, .025, .016), (.040, .03, .014), (.0, -.05, .022), (.07, -.02, .012))]
def nuage(x, y, z, s, m='nuage'): [disque(x+a*s, y-.002*k, z+b*s, r*s, m) for k, (a, b, r) in enumerate(((-.10, 0, .05), (-.03, .025, .065), (.05, .015, .055), (.12, -.005, .04)))]; bx(x-.14*s, x+.15*s, y-.006, y+.002, z-.05*s, z-.012*s, m, .001)
nuage(.30, -.07, .90, .9); nuage(-.66, -.07, 1.06, .8); nuage(.70, -.075, 1.12, .6)
def carton(P, y, m, e=.010, bord=True):   # une découpe : la face, la tranche, le liseré d'or
    pl([(x, y, z) for x, z in P], m); Q = P+[P[0]]; nappe([[(x, y, z) for x, z in Q], [(x, y+e, z) for x, z in Q]], 'ombre0', double=True); bord and fil([(x, y-.001, z) for x, z in Q], .0022)
def arc(x, w, z0, z1, n=9): h = w*1.15; return [(x-w/2, z0), (x+w/2, z0), (x+w/2, z1-h)]+[(x+w/2*cos(a)*(1.0), z1-h+h*sin(a)) for a in np.linspace(0, pi, n)][1:-1]+[(x-w/2, z1-h)]
X, Y = -.40, -.14; tw = .135   # Notre-Dame
carton([(X-.235, .30), (X+.235, .30), (X+.235, 1.10), (X+.10, 1.10), (X+.10, .90), (X-.10, .90), (X-.10, 1.10), (X-.235, 1.10)], Y, 'pierre0')
for q in S2:
    [carton(arc(X+q*(.1675+w*.030), .040, .915, 1.055), Y-.004, 'ombre0', .002) for w in S2]; [bx(X+q*(.1675+w*.0665)-.007, X+q*(.1675+w*.0665)+.007, Y-.014, Y, .30, 1.10, 'pierre1', .002) for w in S2]; [boule(X+q*(.1675+w*.022), Y-.006, 1.112, .009, 'or', nu=8, nv=6) for w in (-3, -1, 1, 3)]
for x in (-.155, 0, .155): [carton(arc(X+x, .125-.026*k, .30, .475-.018*k), Y-.004-.004*k, ('pierre1', 'pierre0', 'ombre0')[k], .003, k != 1) for k in range(3)]
for k in range(F_(17, 11)): x = X-.215+.43*k/F_(16, 10); boule(x, Y-.008, .520, .0085, 'pierre1', (.8, .8, 1.8), 7, 5)
for z in (.495, .548, .755, .885): bx(X-.245, X+.245, Y-.016, Y, z-.006, z+.006, 'or' if z > .8 else 'pierre1', .002)
for k in range(11): x = X-.085+.017*k; carton(arc(x, .011, .770, .870, 5), Y-.004, 'ombre0', .002, False)
for q in S2: [carton(arc(X+q*.1675+w*.026, .040, .575, .725), Y-.004, 'fen', .002) for w in S2]
disque(X, Y-.006, .652, .082, 'v1'); fil([(X+.085*cos(a), Y-.009, .652+.085*sin(a)) for a in np.linspace(0, 2*pi, 40)], .0045)
for r, n, m, s in ((.064, 16, ('v0', 'nuit2'), .0105), (.040, 12, ('fen', 'nuit2'), .0085), (.019, 6, ('v0', 'fen'), .0065)): [disque(X+r*cos(a), Y-.010, .652+r*sin(a), s, m[k % 2]) for k, a in enumerate(np.arange(n)*2*pi/n)]
disque(X, Y-.011, .652, .009, 'fen'); lisr([(X, Y+.03, .9), (X, Y+.03, 1.02), (X, Y+.03, 1.15)], [.012, .008, .001], 'ombre0', 6, 2)
def maison(x, w, h, y, m, t):   # une maison de carton
    c = x+w/2; carton([(x, .30), (x+w, .30), (x+w, .30+h), (c, .30+h+w*.75), (x, .30+h)], y, m); [lisr([(c+q*(w/2+.012), y-.006, .30+h-.012), (c+q*w*.25, y-.006, .30+h+w*.37), (c, y-.006, .30+h+w*.77)], .008, t, 6, 2) for q in S2]
    for r in range(max(1, int(h/.085))):
        for q in (-.24, .24): carton(arc(c+q*w, w*.22, .325+r*.085, .375+r*.085, 5), y-.004, 'fen' if (r*7+int(x*50)) % 3 else 'nuit2', .002, False)
        bx(x+.004, x+w-.004, y-.006, y, .30+(r+1)*.085-.002, .30+(r+1)*.085+.002, 'ombre0', .0006)
for x, w, h, m, t in ((-.84, .13, .30, 'mur1', 'toit'), (-.71, .11, .20, 'mur2', 'toit2'), (.26, .13, .22, 'mur2', 'toit2'), (.39, .15, .33, 'mur0', 'toit'), (.54, .12, .25, 'mur1', 'toit2'), (.66, .17, .38, 'mur2', 'toit')): maison(x, w, h, -.22, m, t)
for j, (y, z, m) in enumerate(((-.27, .355, 'eau0'), (-.30, .335, 'eau1'), (-.33, .315, 'eau0'))): W_ = [(x, z+.014*abs(sin(x*14+j*1.1))) for x in np.linspace(-L9, L9, F_(80, 40))]; nappe([[(x, y, .26) for x, _ in W_], [(x, y, b) for x, b in W_]], m, vers=(0, -1, 0)); fil([(x, y-.001, b) for x, b in W_], .0020, 'blanc')
carton([(.02, .335), (.20, .335), (.235, .375), (-.015, .375)], -.285, 'v0'); lisr([(.11, -.288, .375), (.11, -.288, .50)], .003, 'bois', 5, 1); pl([(.115, -.289, .39), (.19, -.289, .39), (.115, -.289, .49)], 'blanc')
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/marion.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.02 if n == 'papier' else .006).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/marionnettes{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

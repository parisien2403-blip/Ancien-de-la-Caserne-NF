# Les étages de la caserne : le couloir des chambres (douze portes), la cage d'escalier (volées de granito, rampe de fer forgé, murs peints à soubassement), le rez-de-chaussée (boîtes aux lettres, réduit), la cabine téléphonique
#   python etage.py <dossier> [échantillons] [leger|compte]     Repère : x du jeu, y = z du plan - 0,5 (z du jeu = -y), le sol de l'étage à 0 ; la cage est celle de droite, celle de gauche en est le reflet
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/mess.py').read().split("\ndef lambris(")[0])
for d in ('encadr(', 'ebras(', 'cadre_b('): _lire('mess.py', d, '\ndef ')
for n, c, k in (('gra', '#ffffff', dict(tex='granito', ech=1.2)), ('grb', '#8d8478', dict(tex='granito', ech=1.2)), ('noirg', '#4a4744', dict(tex='granito', ech=1.2)), ('mhau', '#eadfbe', dict(tex='platre', ech=2)), ('msou', '#8d9c84', dict(tex='platre', ech=2)), ('lise', '#4d3524', {}), ('por1', '#8b5630', {}), ('por2', '#754526', {}), ('por3', '#9b6438', {}), ('chb', '#e6dcc2', {}), ('vdo', '#eef0e6', {}), ('ferf', '#26282a', {}), ('chm', '#8a5228', {}), ('pai', '#8a6a3c', {}), ('pa4', '#6f5430', {}), ('gal', '#9aa0a3', dict(tex='inox', ech=1.4)), ('bal', '#7a6a4a', {}), ('blt', '#2f56a0', {}), ('vlt', '#48744a', {}), ('rgt', '#b13a30', {}), ('alub', '#c3c6c6', dict(tex='inox', ech=1.4)), ('gma', '#5b6064', {}), ('jnl', '#d9d4c4', {}), ('crn', '#2a2320', {}), ('pav', '#dfeef0', {})): mat(n, c, **k)
HE, HP, X0, XM, X1 = 3.4, 2.7, 11.2, 12.8, 14.4; Y0, Y1, YC, YE = -3.5, 3.0, .8, 5.5; YA, YB_ = 1.1, -1.9   # (YA : le pied de la première volée ; YB_ : le palier de repos)
LI = 1.32; H = HP
face0 = face_m
def face_m(d, c, s, u0, u1, z0, z1, *a, **k):   # (aux angles, les murs se chevauchent de 4 mm : pas de jour entre eux)
    B = (X0, X1, -X0, -X1) if d == 'x' else (Y0, Y1, YE); f = lambda u, q: u+q*.004 if any(abs(u-b) < 1e-6 for b in B) else u; return face0(d, c, s, f(u0, -1), f(u1, 1), z0, z1, *a, **k)
def mur_e(d, c, s, a, b, trous=(), h=HE, z0=0., bas=True):   # le mur peint : plinthe de granito, soubassement vert, liseré brun, haut crème
    cs = [a]+[q for t in sorted(trous) for q in t[:2]]+[b]
    for u0, u1 in zip(cs[::2], cs[1::2]):
        if bas: face_m(d, c, s, u0, u1, z0, z0+LI, 'msou'); face_m(d, c, s, u0, u1, z0+LI, h, 'mhau'); boite_m(d, c, s, u0, u1, 0, .003, z0+LI-.012, z0+LI+.012, 'lise', .001, 1.); boite_m(d, c, s, u0, u1, 0, .016, z0, z0+.13, 'grb', .006, .8)
        else: face_m(d, c, s, u0, u1, z0, h, 'mhau')
    for u0, u1, za, zb in trous: za > z0+.01 and face_m(d, c, s, u0, u1, z0, za, 'msou'); h > zb and face_m(d, c, s, u0, u1, zb, h, 'mhau')
def gamelle(n, x, y, z, bras=None, haut=HP):   # l'abat-jour de tôle émaillée ; pendu à son fil, ou au bout d'un bras de fer (bras : le mur)
    lathe(x, y, z, [(.045, .13), (.050, .10), (.055, .085), (.075, .075), (.155, .015), (.165, 0), (.158, .002), (.072, .062), (.04, .07)], 'gma' if False else 'vlt', F3(24, 14, 8), L=9); lathe(x, y, z+.001, [(.160, .003), (.074, .066), (0, .068)], 'bla', F3(24, 14, 8), L=9); lathe(x, y, z-.004, [(.166, 0), (.166, .006)], 'noi', F3(24, 14, 8), L=9)
    if bras is None: tube([(x, y, z+.12), (x, y, haut)], .006, 'noi', 6, L=9); lathe(x, y, haut-.035, [(.02, 0), (.045, .02), (.048, .035)], 'ivo', F3(14, 9, 6), L=9)
    else: s = 1 if bras > y else -1; lisr([(x, bras, z-.02), (x, bras-s*.10, z+.10), (x, (y+bras)/2, z+.26), (x, y+s*.08, z+.26), (x, y, z+.20), (x, y, z+.12)], .010, 'ferf', F3(8, 6, 5), 5); lathe_t((x, bras, z-.02), (0, -s, 0), [(.045, 0), (.045, .010), (.02, .018), (0, .02)], 'ferf')
    LAMPES[n] = LAMPES.get(n, [])+[(x, y, z-.16)]
def feuille(k, m1='por1', m2='por3', m3='por2'):   # la porte de chambre, vue de -y, au fond de son embrasure de .10 : trois panneaux, bec-de-cane, serrure, judas ; l'imposte vitrée
    y = .10; lz(-.44, .44, y, y+.04, .02, 2.03, m1, .004)
    for z0, z1 in ((.16, .80), (.92, 1.06), (1.18, 1.90)): lz(-.34, .34, y-.004, y+.01, z0, z1, m3, .006); lz(-.30, .30, y-.012, y+.01, z0+.045, z1-.045, m2, .010)
    [lz(*q, y-.05, y+.05, *z, 'chb', .008) for q, z in (((-.50, -.44), (0, 2.42)), ((.44, .50), (0, 2.42)), ((-.50, .50), (2.03, 2.09)), ((-.50, .50), (2.36, 2.42)))]; lz(-.44, .44, y+.0, y+.01, 2.09, 2.36, 'vdo', .001); lz(-.010, .010, y-.02, y, 2.09, 2.36, 'chb', .003)
    [lz(*sorted((s*.50, s*.58)), -.022, .0, 0, 2.50, 'chb', .008) for s in S2]; lz(-.58, .58, -.022, .0, 2.42, 2.50, 'chb', .008); lz(-.61, .61, -.040, .0, 2.50, 2.53, 'chb', .008); lz(-.5, .5, .0, .12, -.004, .012, 'grb', .003)
    lz(.33, .375, y-.008, y, .90, 1.10, 'lai', .003); tube([(.352, y-.005, 1.045), (.352, y-.045, 1.045), (.345, y-.055, 1.045), (.24, y-.052, 1.040)], .009, 'lai', 7, L=9); lathe_t((.352, y-.008, .95), (0, -1, 0), [(.010, 0), (.010, .004), (0, .004)], 'noi'); lathe_t((.352, y-.004, 1.26), (0, -1, 0), [(.022, 0), (.022, .008), (.012, .012), (0, .012)], 'lai'); k % 3 and lathe_t((0, y-.012, 1.52), (0, -1, 0), [(.012, 0), (.012, .005), (.006, .006), (0, .004)], 'lai'); [lathe(-.445, y-.006, z, [(.008, 0), (.008, .07), (0, .075)], 'lai', 7, L=9) for z in (.28, 1.02, 1.80)]
    [face_m('y', s*.50, -s, 0, .10, 0, 2.42, 'chb') for s in S2]
def dalles(x0, x1, y0, y1, z, m='gre', bord=.16):   # le sol, sa bordure de granito sombre
    nx, ny = max(2, int((x1-x0)/.6)+1), max(2, int((y1-y0)/.4)+2); nappe([[(x, y, z) for x in np.linspace(x0, x1, nx)] for y in np.r_[y0, np.linspace(y0+bord, y1-bord, ny), y1]], m, vers=(0, 0, 1), L=9)
def couloir():
    n = 'b_inC'; G.objet(N(n)); P = [-X0+(i+.5)*X0*2/6 for i in range(6)]; T = [(p-.5, p+.5, 0, 2.42) for p in P]; dalles(-X0, X0, YC, Y1, .003); [nappe([[(x, y, .005) for x in np.linspace(-X0, X0, 40)] for y in (a, b)], 'noirg', vers=(0, 0, 1), L=9) for a, b in ((YC, YC+.10), (Y1-.10, Y1))]; [nappe([[(x, y, .005) for x in np.linspace(-X0, X0, 40)] for y in (a, a+.03)], 'grb', vers=(0, 0, 1), L=9) for a in (YC+.14, Y1-.17)]
    nappe([[(x, y, HP) for x in np.linspace(-X0, X0, 40)] for y in np.linspace(YC, Y1, 6)], 'plb', vers=(0, 0, -1), L=9); mur_e('x', YC, 1, -X0, X0, T, HP); mur_e('x', Y1, -1, -X0, X0, T, HP)
    for i, p in enumerate(P):
        with G.at(p, Y1, 0): feuille(i)
        with G.at(p, YC, 0, rz=pi): feuille(i+7)
        gamelle(n, p, (YC+Y1)/2, HP-.42)
    for y, s in ((YC, 1), (Y1, -1)): [boite_m('x', y, s, -X0, X0, 0, e, z0, z1, 'plb', .010, 1.2) for e, z0, z1 in ((.09, HP-.04, HP), (.05, HP-.09, HP-.04))]
    for p in P[:-1]:   # entre les portes : un arc doubleau, ses pilastres ; sous le plafond, les tuyaux et la gaine électrique
        x = p+X0/6; bx(x-.10, x+.10, YC, Y1, HP-.12, HP, 'plb', .012, .5); [boite_m('x', y, s, x-.10, x+.10, 0, .05, .13, HP-.12, 'mhau', .008, .5) for y, s in ((YC, 1), (Y1, -1))]; [boite_m('x', y, s, x-.102, x+.102, 0, .052, .0, LI, 'msou', .008, .5) for y, s in ((YC, 1), (Y1, -1))]; [boite_m('x', y, s, x-.13, x+.13, 0, .07, HP-.20, HP-.12, 'plb', .010) for y, s in ((YC, 1), (Y1, -1))]
    for k, (y, z, r, m) in enumerate(((Y1-.08, 2.60, .022, 'mhau'), (Y1-.08, 2.545, .014, 'cuv'))): tuyau([(-X0, y, z), (X0, y, z)], r, m, 1.6)
    tuyau([(-X0, YC+.02, 2.585), (X0, YC+.02, 2.585)], .010, 'mhau', 1.0); [tuyau([(p+.68, YC+.02, 2.585), (p+.68, YC+.02, 1.16)], .008, 'mhau', .6) for p in P[::2]]; [inter(p+.68, YC, pi) for p in P[::2]]
    [radiateur(-X0+X0/3*k*1.0+X0/6+1.0, Y1-.02, 0, 9) for k in (1, 4)]; extincteur(X0/3*1-.62, YC+.0, pi)
    for x in (-X0/3-.9, X0*2/3-.9):   # le robinet d'incendie armé : le touret rouge, la lance
        with G.at(x, YC, 0, rz=pi): lathe_y0(0, -.0, 1.42, [(.24, .04), (.24, .055), (.10, .055), (.10, .13), (.24, .13), (.24, .145), (.05, .15), (0, .15)], 'rgt'); [tube([(.155*math.cos(a)*(1+.02*q), -.075-.02*q, 1.42+.155*math.sin(a)*(1+.02*q)) for a in np.linspace(0, 2*pi, F3(26, 15, 9))], .018, 'bal', 6, L=9) for q in range(3)]; tube([(0, 0, 1.42), (0, -.04, 1.42)], .03, 'ferf', 8, L=9); lisr([(.17, -.08, 1.40), (.20, -.07, 1.20), (.23, -.05, 1.05)], .016, 'bal', 6, 4); tube([(.23, -.05, 1.06), (.23, -.05, .86)], [.016, .010], 'lai', 8, L=9) if 0 else lathe(.23, -.05, .84, [(.008, 0), (.010, .10), (.018, .16), (.018, .22), (0, .22)], 'lai', 10, L=9)
def numeros(k):   # l'étage k : les numéros des portes, les paillassons et ce qui traîne devant ; la plaque de l'étage dans les deux cages
    G.objet(N('b_inN%d' % k)); LAMPES['b_inN%d' % k] = [(-X0+(i+.5)*X0*2/6, 1.9, 2.1) for i in range(6)]+[(s*13.2, 1.5, 2.2) for s in S2]; R = np.random.default_rng(k*7+1); P = [-X0+(i+.5)*X0*2/6 for i in range(6)]; j = 0
    for y, rz in ((YC, pi), (Y1, 0)):
        for p in (P if rz else P[::-1]):
            j += 1
            with G.at(p, y, 0, rz=rz):
                lz(-.055, .055, .088, .098, 1.655, 1.735, 'ema', .004); lettres('%d%02d' % (k, j), 0, .088, 1.675, .045, .002, 'bla', 'LiberationSans-Bold.ttf', 1.05)
                if R.random() < .75: m = ('pai', 'pa4', 'rgt', 'vlt')[R.integers(4)]; bx(-.33, .33, -.50, -.10, .004, .020, m, .006, 9); LOIN or [bx(-.31, .31, -.49+q*.048, -.462+q*.048, .018, .025, m, .003, 9) for q in range(8)]
                q = R.integers(9); x = .78*(1 if R.random() < .5 else -1)
                if q == 0: rangers(x*.95, -.16)
                elif q == 1: parapluie(x, -.13)
                elif q == 2: journaux(x, -.17)
                elif q == 3: ficus(x*1.05, -.20, R)
                elif q == 4: caisse_b(x, -.18)
                elif q == 5: seau(x, -.17)
                elif q == 6: ballon(x, -.14)
    for s in S2:   # sur le mur du palier, face à l'escalier
        with G.at(s*12.9, Y1, 0): plaque_n('%s ÉTAGE' % ('1er' if k == 1 else '%de' % k), 1.95)
def plaque_n(t, z, l=.62, h=.17): lz(-l/2, l/2, -.014, 0, z-h/2, z+h/2, 'ema', .006); cad(l/2-.014, h/2-.014, z, -.0165, -.012, 'bla', .006); lettres(t, 0, -.014, z-.036, .072, .003, 'bla', 'LiberationSans-Bold.ttf', 1.1); [boule(a*(l/2-.03), -.015, z+b*(h/2-.03), .005, 'lai', nu=6, nv=4) for a in S2 for b in S2]
def rangers(x, y):   # une paire de rangers cirées
    for s in S2:
        with G.at(x+s*.065, y, .0, rz=s*.08+.1): lathe(0, .04, .02, [(.045, 0), (.044, .10), (.050, .20), (.048, .205), (.03, .19), (0, .15)], 'crn', F3(14, 9, 7), L=9); boule(0, -.055, .035, .048, 'crn', (.95, 1.9, .85), 12, 7); bx(-.045, .045, -.14, .09, 0, .022, 'noi', .008, 9); [tube([(-.022, -.012-q*.0, .07+q*.025), (.022, -.012, .075+q*.025)], .003, 'pa4', 4, L=9) for q in range(5)]
def parapluie(x, y): tube([(x, y, .02), (x+.03, y+.10, .72)], .012, 'crn', 6, L=9); lathe_t((x+.004, y+.012, .08), (.04, .14, .98), [(.012, 0), (.045, .12), (.038, .46), (.012, .54)], 'blt'); lisr([(x+.03, y+.10, .72), (x+.034, y+.11, .80), (x+.06, y+.10, .84), (x+.085, y+.09, .80)], .010, 'por2', 6, 4)
def journaux(x, y): [bx(x-.15+.01*(q % 3), x+.15+.01*(q % 2), y-.11, y+.11-.008*(q % 2), .004+q*.012, .015+q*.012, ('jnl', 'pap')[q % 2], .003, 9) for q in range(7)]; tube([(x, y-.115, .004), (x, y-.115, .092), (x, y+.115, .092), (x, y+.115, .004)], .002, 'cord', 4, L=9); lz(x-.11, x+.09, y-.08, y+.0, .088, .0895, 'ecr', .0003)
def ficus(x, y, R): lathe(x, y, 0, [(.09, 0), (.12, .20), (.13, .20), (.13, .235), (.11, .235), (.10, .20), (0, .20)], 'rot', F3(20, 12, 8), L=9); lisr([(x, y, .18), (x+.01, y, .50), (x-.01, y-.01, .80)], .012, 'pa4', 6, 4); buisson(x, y, .82, .22, 'vlt', R, F3(120, 60, 24), (.8, .8, 1.3))
def caisse_b(x, y):   # une caisse de limonade, ses bouteilles
    [bx(x-.20, x+.20, *sorted((y+s*.13, y+s*.118)), z, z+.07, 'bo3', .003, 9) for s in S2 for z in (.01, .11)]; [bx(*sorted((x+s*.20, x+s*.188)), y-.13, y+.13, 0, .20, 'bo3', .003, 9) for s in S2]; bx(x-.19, x+.19, y-.12, y+.12, .005, .012, 'bo3', .001, 9); [bouteille(x-.13+a*.087, y-.06+b*.11, .012, a+b*3) for a in range(4) for b in range(2)]
def seau(x, y): lathe(x, y, 0, [(.10, .015), (.10, 0), (.105, .02), (.14, .27), (.146, .275), (.136, .272), (.10, .03), (0, .03)], 'gal', F3(22, 13, 8), L=9); lisr([(x-.14, y, .26), (x-.10, y-.10, .16), (x, y-.15, .10), (x+.10, y-.10, .16), (x+.14, y, .26)], .004, 'gal', 5, 4); tube([(x+.05, y+.02, .05), (x+.16, y+.12, 1.30)], .012, 'bo3', 7, L=9); lathe(x+.03, y, .03, [(.07, 0), (.08, .06), (.04, .14), (.02, .16)], 'jnl', 12, L=9)
def ballon(x, y): boule(x, y, .11, .11, 'por', nu=F3(20, 12, 8), nv=F3(13, 8, 6)); [boule(x+.0+.106*math.cos(a)*math.cos(b), y+.106*math.sin(a)*math.cos(b), .11+.106*math.sin(b), .026, 'noi', (1, 1, 1), 7, 5) for a, b in ((-1.6, .3), (-.4, .5), (-2.8, .5), (-1.0, -.5), (-2.2, -.5), (0, 1.5))]
_lire('poste.py', 'buisson(', '\ndef '); _lire('mess.py', 'bouteille(', '\ndef bar('); BT = [('bvr', .038, .30, 0), ('bbr', .040, .29, 1), ('bcl', .037, .31, 2), ('bam', .042, .27, 1), ('bvr', .036, .32, 3), ('bcl', .040, .26, 0), ('bro', .038, .30, 2)]
# ---------- la cage ----------
def rampe(p, q, s0=0):   # la rampe d'une volée : barreaux carrés à la marche, un losange forgé toutes les trois, la main courante de chêne
    (xa, ya, za), (xb, yb, zb) = p, q; n = 10
    for j in range(n):
        t = (j+.5)/n; y = ya+(yb-ya)*t; b = za+(j+1)*.17; h = za+(zb-za)*t+.93
        bx(xa-.008, xa+.008, y-.008, y+.008, b, h, 'ferf', .001, 9); bx(xa-.016, xa+.016, y-.016, y+.016, b, b+.02, 'ferf', .003, 9)
        if j % 3 == 1: m = (b+h)/2; [lisr([(xa, y, m-.17), (xa, y+s*.055, m-.07), (xa, y+s*.055, m+.07), (xa, y, m+.17)], .006, 'ferf', 5, 4) for s in S2]; boule(xa, y, m, .016, 'lai', nu=8, nv=5)
        else: boule(xa, y, (b+h)/2, .014, 'ferf', (1, 1, 1.4), 7, 5)
    tube([(xa, ya, za+.93), (xb, yb, zb+.93)], .010, 'ferf', 4, L=9); k = 9; pr = [(-.026, 0), (-.030, .018), (-.022, .040), (0, .048), (.022, .040), (.030, .018), (.026, 0), (0, -.004), (-.026, 0)]; nappe([[(xa+a, y, z+.935+b) for a, b in pr] for y, z in ((ya, za), (yb, zb))], 'chm', L=9)
def volee(x0, x1, ya, za, s, bord):   # dix marches de granito : le nez arrondi, la bande antidérapante ; la paillasse, le limon ; s : le sens en y
    for i in range(10): t = za+(i+1)*.17; a, b = ya+s*i*.30, ya+s*(i+1)*.30; bx(x0, x1, *sorted((a-s*.02, b+s*.02)), t-.045, t, 'gra', .010, .8); bx(x0, x1, *sorted((a, a+s*.02)), t-.17, t-.04, 'gra', .002, .8); bx(x0+.05, x1-.05, *sorted((a+s*.025, a+s*.065)), t-.002, t+.0025, 'noirg', .001, 9)
    e = ya+s*3.0; P = [(ya, za-.14), (e, za+1.7-.14)]; nappe([[(x, ya+(e-ya)*t, za-.14+1.7*t) for t in np.linspace(0, 1, 9)] for x in np.linspace(x0, x1, 5)], 'mhau', vers=(0, 0, -1), L=9)
    for c, o in ((bord, -1), ((x0+x1)-bord, 1)):
        w = .035 if o < 0 else .012; xx = (c-w/2, c+w/2) if o < 0 else ((c-w, c) if c > (x0+x1)/2 else (c, c+w))
        V = [(x, y, z) for x in xx for y, z in ((ya-s*.02, za-.15), (e+s*.0, za+1.55), (e+s*.0, za+1.78+.0), (ya-s*.02, za+.20))]; G.add(V, [np.array([[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'msou' if o > 0 else 'mhau', L=.4)
def escalier():
    n = 'b_inE'; G.objet(N(n)); LAMPES[n] = [(13.6, 2.0, 2.3), (12.8, -2.7, 3.6), (12.0, 1.9, 5.7), (12.8, -2.7, .9)]
    volee(XM, X1, YA, 0, -1, XM); volee(X0, XM, YB_, 1.7, 1, XM); bx(X0, X1, Y0, YB_+.02, 1.45, 1.698, 'plb', .004, .5); dalles(X0, X1, Y0, YB_+.01, 1.70, 'gra'); bx(X0, X1, YA-.02, Y1, HE-.25, HE-.002, 'plb', .004, .5); dalles(X0, X1, YA-.01, Y1, HE, 'gra')
    [bx(X0+.1, X1-.1, y, y+.05, z, z+.003, 'noirg', .001, 1) for y, z in ((Y0+.12, 1.70), (Y1-.17, HE), (YA+.10, HE))]; bx(X0, X1, YB_-.03, YB_+.025, 1.655, 1.702, 'gra', .010, .8) if 0 else None
    rampe((XM, YA, 0), (XM, YB_, 1.7)); rampe((XM+.0, YB_, 1.7), (XM+.0, YA, 3.4))
    lathe(XM, YB_, 1.70, [(.040, 0), (.040, .05), (.022, .07), (.018, .50), (.028, .54), (.018, .58), (.020, .92), (.034, .95), (.034, .99), (.05, 1.02), (.052, 1.06), (.03, 1.10), (0, 1.115)], 'ferf', F3(16, 10, 7), L=9); lathe(XM, YA, 0, [(.045, 0), (.045, .06), (.024, .08), (.019, .50), (.030, .54), (.019, .58), (.022, .92), (.036, .95), (.036, .985), (.058, 1.02), (.062, 1.07), (.035, 1.12), (0, 1.135)], 'ferf', F3(16, 10, 7), L=9)
def pavillon(x0, x1, z0, z1, nx, nz, y=Y0):   # le châssis de pavés de verre, son cadre de ciment
    for i in range(nx):
        for j in range(nz): w, h = (x1-x0)/nx, (z1-z0)/nz; c = x0+(i+.5)*w; q = z0+(j+.5)*h; bx(c-w/2+.008, c+w/2-.008, y+.0, y+.022, q-h/2+.008, q+h/2-.008, 'pav', .008, 9); LOIN or bx(c-w/2+.035, c+w/2-.035, y+.014, y+.030, q-h/2+.035, q+h/2-.035, 'pav', .008, 9)
def cage(etg):   # les murs d'un étage courant
    n = 'b_inM'; G.objet(N(n)); LAMPES[n] = [(13.6, 2.0, 2.2), (12.8, -2.7, 3.2), (12.0, .4, 2.6), (12.8, -2.7, .4)]
    murs_c([(YC, Y1, 0, HP)]); arche(); gamelle(n, 13.6, 2.35, HE-1.0, Y1); gamelle(n, 12.8, -2.85, 2.35, Y0) if 0 else None; [LAMPES[n].pop() for _ in (0,)]; bras_repos(n)
def bras_repos(n): gamelle(n, 12.8, -2.75, 3.72-HE+HE*0+0.0 if 0 else 3.30, Y0); LAMPES[n].pop()
FEN = (12.10, 13.50, 2.42, 3.10)
def murs_c(tr, h=HE, z_=0):   # les trois murs de la cage et celui du couloir ; le soubassement suit les volées
    pente = lambda y: max(0, min(1, (YA-y)/3))
    mur_e('x', Y1, -1, X0, X1, (), h)
    def suit(c, s, f, ya, yb):   # une bande en pente : plinthe, soubassement, liseré ; f(y) : la hauteur des marches
        U = np.linspace(ya, yb, 13)
        for a, b, e, m in ((-.02, LI, .0, 'msou'),): nappe([[(c+s*e, y, f(y)+q) for y in U] for q in np.linspace(a, b, 5)], m, vers=(s, 0, 0), L=9)
        nappe([[(c+s*.003, y, f(y)+q) for y in U] for q in (LI-.012, LI+.012)], 'lise', vers=(s, 0, 0), L=9); nappe([[(c+s*.014, y, f(y)+q) for y in U] for q in (.0, .24)], 'grb', vers=(s, 0, 0), L=9); nappe([[(c+s*e, y, f(y)+.24) for y in U] for e in (.014, 0)], 'grb', vers=(0, 0, 1), L=9)
    for c, s in ((X1, -1), (X0, 1)):
        t = tr if c == X0 else []
        f = (lambda y: 1.7*(YA-y)/3) if c == X1 else (lambda y: 1.7+1.7*(y-YB_)/3)
        face_m('y', c, s, Y0, Y1 if not t else YC, 0, h, 'mhau') if not t else (face_m('y', c, s, Y0, YC, 0, h, 'mhau'), [face_m('y', c, s, u0, u1, z1, h, 'mhau') for u0, u1, z0, z1 in t])
        if h == HE: suit(c-s*0+s*.0015, s, f, YB_, YA) if c == X1 else suit(c+s*.0015, s, f, YB_, YC)
        z = 1.7; face_m('y', c+s*.0015, s, Y0, YB_, z, min(h, z+LI), 'msou'); boite_m('y', c, s, Y0, YB_, 0, .005, z+LI-.012, z+LI+.012, 'lise', .001, 1.); boite_m('y', c, s, Y0, YB_, 0, .016, z, z+.13, 'grb', .006, .8)
        if c == X1: face_m('y', c+s*.0015, s, YA, Y1, 0, LI, 'msou'); boite_m('y', c, s, YA, Y1, 0, .005, LI-.012, LI+.012, 'lise', .001, 1.); boite_m('y', c, s, YA, Y1, 0, .016, 0, .13, 'grb', .006, .8)
    x0, x1, z0, z1 = FEN; face_m('x', Y0, 1, X0, X1, 0, z0, 'mhau'); face_m('x', Y0, 1, X0, x0, z0, h, 'mhau'); face_m('x', Y0, 1, x1, X1, z0, h, 'mhau'); face_m('x', Y0, 1, x0, x1, z1, h, 'mhau'); face_m('x', Y0+.0015, 1, X0, X1, 1.7, 1.7+.72, 'msou'); face_m('x', Y0+.0015, 1, X0, x0-.06, 1.7+.72, 1.7+LI, 'msou'); face_m('x', Y0+.0015, 1, x1+.06, X1, 1.7+.72, 1.7+LI, 'msou'); [boite_m('x', Y0, 1, a, b, 0, .005, 1.7+LI-.012, 1.7+LI+.012, 'lise', .001, 1.) for a, b in ((X0, x0-.06), (x1+.06, X1))]; boite_m('x', Y0, 1, X0, X1, 0, .016, 1.7, 1.83, 'grb', .006, .8)
    [boite_m('x', Y0, 1, *q, 0, .035, *z, 'chb', .008) for q, z in (((x0-.06, x0), (z0-.06, z1+.06)), ((x1, x1+.06), (z0-.06, z1+.06)), ((x0-.06, x1+.06), (z1, z1+.06)))]; boite_m('x', Y0, 1, x0-.10, x1+.10, 0, .11, z0-.06, z0, 'gra', .010, 9)
def arche():   # l'entrée du couloir : l'encadrement, la corniche
    [bx(X0-.21, X0+.03, *sorted((y, y+s*.07)), 0, HP, 'chb', .010, .8) for y, s in ((YC, 1), (Y1, -1))]; bx(X0-.21, X0+.03, YC, Y1, HP-.09, HP+.02, 'chb', .010, .5); boite_m('y', X0, 1, YC-.06, Y1, 0, .05, HP+.02, HP+.07, 'chb', .012, 9); dalles(X0-.21, X0+.01, YC, Y1, .004, 'grb', .05)
def sommet():   # le sixième : le plafond, la barrière de la trémie, l'échelle de la trappe
    n = 'b_inH'; G.objet(N(n)); LAMPES[n] = [(13.6, 1.5, 2.0), (12.6, -1.8, 1.4)]; h = HP; murs_c([(YC, Y1, 0, HP)], h) if 0 else None
    face_m('y', X1, -1, Y0, Y1, 0, h, 'mhau'); face_m('y', X1-.0015, -1, YA, Y1, 0, LI, 'msou'); face_m('y', X1-.0015, -1, Y0, YA, -.02, LI*.0+.24, 'msou') if 0 else None; face_m('y', X0, 1, Y0, YC, 0, h, 'mhau'); face_m('x', Y0, 1, X0, X1, 0, h, 'mhau'); mur_e('x', Y1, -1, X0, X1, (), h); boite_m('y', X1, -1, YA, Y1, 0, .005, LI-.012, LI+.012, 'lise', .001, 1.); boite_m('y', X1, -1, YA, Y1, 0, .016, 0, .13, 'grb', .006, .8)
    nappe([[(x, y, h) for x in np.linspace(X0, X1, 8)] for y in np.linspace(Y0, Y1, 14)], 'plb', vers=(0, 0, -1), L=9); [boite_m(d, c, s, a, b, 0, .10, h-.06, h, 'plb', .02, .8) for d, c, s, a, b in (('x', Y0, 1, X0, X1), ('x', Y1, -1, X0, X1), ('y', X0, 1, Y0, Y1), ('y', X1, -1, Y0, Y1))]; arche(); gamelle(n, 13.6, 2.35, 2.36, Y1)
    for P, Q in (((XM, YA), (X1, YA)), ((XM, YB_), (XM, YA))):
        l = math.dist(P, Q); k = int(l/.14); [bx(*(lambda x, y: (x-.008, x+.008, y-.008, y+.008))(P[0]+(Q[0]-P[0])*j/k, P[1]+(Q[1]-P[1])*j/k), 0, .93, 'ferf', .001, 9) for j in range(k+1)]; tube([(*P, .93), (*Q, .93)], .012, 'ferf', 4, L=9); tube([(*P, .97), (*Q, .97)], .028, 'chm', 8, L=.6); tube([(*P, .10), (*Q, .10)], .010, 'ferf', 4, L=9)
    [tube([(X1-.10, y, 1.0), (X1-.10, y, h)], .014, 'ferf', 6, L=9) for y in (2.1, 2.5)] if 0 else None; bx(12.9, 13.6, .0+1.4-.3, 1.4+.35, h-.03, h, 'por2', .010, 9); boule(13.25, 1.15, h-.035, .02, 'lai', nu=8, nv=5)
def rdc(d):   # le rez-de-chaussée : le sol, la porte de la cour, le réduit sous la volée, les boîtes aux lettres ; à droite, le fond agrandi pour la cabine
    n = 'b_inR%s' % 'gd'[d]; G.objet(N(n)); sg = 1 if d else -1; LAMPES[n] = [(sg*13.6, 2.0, 2.2), (sg*12.8, -2.7, 1.1), (sg*12.0, 1.7, 2.5)]+([(sg*12.8, 4.3, 2.7)] if d else [])
    ye = YE if d else Y1; o = (1.4, 2.6, 0, 2.3); fx = lambda c: sg*c
    dalles(*sorted((fx(X0), fx(X1))), Y0, ye, .002, 'gra'); [bx(*sorted((fx(a), fx(b))), c, e, .002, .005, 'noirg', .001, 1) for a, b, c, e in ((X0+.10, X0+.15, Y0+.1, ye-.1), (X1-.15, X1-.10, Y0+.1, ye-.1), (X0+.1, X1-.1, ye-.15, ye-.10))]
    def M(c, s, a, b, t=()): mur_e('y', fx(c), s*sg, a, b, t, HE)
    M(X0, 1, Y0, ye, [o]); 
    # le mur de droite : le soubassement suit la première volée
    c, s = fx(X1), -sg; face_m('y', c, s, Y0, ye, 0, HE, 'mhau'); face_m('y', c+s*.0015, s, YA, ye, 0, LI, 'msou'); boite_m('y', c, s, YA, ye, 0, .005, LI-.012, LI+.012, 'lise', .001, 1.); boite_m('y', c, s, YA, ye, 0, .016, 0, .13, 'grb', .006, .8); f = lambda y: 1.7*(YA-y)/3; U = np.linspace(YB_, YA, 13); nappe([[(c+s*.0015, y, f(y)+q) for y in U] for q in np.linspace(-.02, LI, 5)], 'msou', vers=(s, 0, 0), L=9); nappe([[(c+s*.003, y, f(y)+q) for y in U] for q in (LI-.012, LI+.012)], 'lise', vers=(s, 0, 0), L=9); nappe([[(c+s*.014, y, f(y)+q) for y in U] for q in (0, .24)], 'grb', vers=(s, 0, 0), L=9)
    face_m('y', c+s*.0015, s, Y0, YB_, 1.7, 1.7+LI, 'msou'); a, b = sorted((fx(X0), fx(X1))); x0, x1 = sorted((fx(FEN[0]), fx(FEN[1]))); z0, z1 = FEN[2:]; face_m('x', Y0, 1, a, b, 0, z0, 'mhau'); face_m('x', Y0, 1, a, x0, z0, HE, 'mhau'); face_m('x', Y0, 1, x1, b, z0, HE, 'mhau'); face_m('x', Y0, 1, x0, x1, z1, HE, 'mhau'); face_m('x', Y0+.0015, 1, a, b, 1.7, 2.42, 'msou'); [face_m('x', Y0+.0015, 1, *q, 2.42, 1.7+LI, 'msou') for q in ((a, x0-.06), (x1+.06, b))]
    [boite_m('x', Y0, 1, *q, 0, .035, *z, 'chb', .008) for q, z in (((x0-.06, x0), (z0-.06, z1+.06)), ((x1, x1+.06), (z0-.06, z1+.06)), ((x0-.06, x1+.06), (z1, z1+.06)))]; boite_m('x', Y0, 1, x0-.10, x1+.10, 0, .11, z0-.06, z0, 'gra', .010, 9)
    mur_e('x', ye, -1, a, b, (), HE); d and (nappe([[(x, y, HE-.25) for x in np.linspace(a, b, 8)] for y in np.linspace(Y1, YE, 8)], 'plb', vers=(0, 0, -1), L=9), face_m('x', Y1, 1, a, b, HE-.25, HE, 'plb'), boite_m('x', YE, -1, a, b, 0, .08, HE-.31, HE-.25, 'plb', .02, .8))
    # la porte de la cour : le chambranle de pierre, l'imposte, le battant ouvert contre le mur, le paillasson brosse
    encadr('y', fx(X0), sg, 1.4, 2.6, 0, 2.3, .10, .02, 'chb'); [bx(*sorted((fx(X0-.22), fx(X0+.005))), *sorted((y, y-s_*.02)), 0, 2.3, 'chb', .003, .6) for y, s_ in ((1.4, 1), (2.6, -1))]; bx(*sorted((fx(X0-.22), fx(X0))), 1.4, 2.6, 2.28, 2.32, 'chb', .003, .6); bx(*sorted((fx(X0-.24), fx(X0+.02))), 1.4, 2.6, -.02, .012, 'gra', .006, .6); bx(*sorted((fx(X0+.20), fx(X0+.85))), 1.55, 2.45, .004, .022, 'pai', .006, 9); LOIN or [bx(*sorted((fx(X0+.215), fx(X0+.835))), 1.57+q*.055, 1.60+q*.055, .020, .028, 'pa4', .003, 9) for q in range(16)]
    # le porche, dehors : le seuil de granito, les deux joues et le plafond de pierre
    q = sorted((fx(X0-1.05), fx(X0-.20))); bx(*q, .9, 3.1, -.03, .006, 'gra', .004, .6); [bx(*q, *sorted((y, y+e)), 0, 2.75, 'chb', .010, .6) for y, e in ((1.22, -.3), (2.78, .3))]; bx(*q, .9, 3.1, 2.48, 2.75, 'chb', .010, .6); LAMPES[n].append((fx(X0-.8), 2.0, 2.0))
    gamelle(n, fx(13.6), 2.35, HE-1.0, None if d else Y1, HE-.25); gamelle(n, fx(12.8), -2.75, 3.30, Y0); LAMPES[n] = LAMPES[n][:-2]; d and (gamelle(n, fx(12.8), 4.25, HE-.95, YE), LAMPES[n].pop())
    if d:   # le cadre de l'affiche
        with G.at(X0, 4.05, 0, rz=PI2): lz(-.40, .40, -.022, 0, 1.03, 2.17, 'crn', .002); cad(.42, .60, 1.60, -.045, 0, 'por2', .05); cad(.375, .555, 1.60, -.032, 0, 'lai', .012)
    # les boîtes aux lettres de bois, sur le mur du fond de la cage, au pied de l'escalier
    with G.at(fx(X1), 2.05, 0, rz=-sg*PI2):
        w, zb, nx, nz = .86, .98, 6, 4; lz(-w, w, -.17, 0, zb, zb+nz*.17+.05, 'por2', .006); lz(-w-.03, w+.03, -.20, 0, zb+nz*.17+.05, zb+nz*.17+.085, 'por1', .008)
        for i in range(nx):
            for j in range(nz): u = -w+.02+(i+.5)*(2*w-.04)/nx; z = zb+.025+j*.17; g = (2*w-.04)/nx/2-.006; lz(u-g, u+g, -.182, -.17, z+.004, z+.166, ('por1', 'por3')[(i+j) % 2], .003); lz(u-g+.03, u+g-.03, -.1845, -.181, z+.128, z+.142, 'crn', .0005); lz(u-g+.05, u+g-.05, -.1855, -.181, z+.085, z+.112, 'pap', .0005); LOIN or lz(u-.045, u+.03+.01*((i*3+j) % 3), -.1862, -.1852, z+.096, z+.101, 'ecr', .0001); lathe_t((u, -.182, z+.045), (0, -1, 0), [(.009, 0), (.009, .004), (0, .005)], 'lai')
            (i*7) % 4 == 1 and lz(u-.06, u+.06, -.23, -.18, zb+.025+.17*(i % 4)+.130, zb+.025+.17*(i % 4)+.138, 'jnl', .001)
    # le tableau des consignes et la plaque d'émail (à lire dans le bon sens : ces deux pièces ne sont pas des reflets)
    with G.at(fx(X0), .15, 0, rz=sg*PI2): lz(-.36, .36, -.030, 0, 1.46, 2.02, 'por2', .008); lz(-.32, .32, -.034, -.02, 1.50, 1.98, 'lie', .001); [(lz(u-l/2, u+l/2, -.037, -.034, z, z+h, m, .0008), [lz(u-l/2+.015, u+l/2-.015-.02*(q % 3), -.0374, -.037, z+h-.03-q*.018, z+h-.024-q*.018, 'ecr', .0001) for q in range(1, int(h/.02)-1)], boule(u, -.040, z+h-.012, .006, 'rgt', nu=6, nv=4)) for u, z, l, h, m in ((-.20, 1.66, .17, .27, 'pap'), (.02, 1.70, .20, .25, 'pa2'), (.21, 1.58, .16, .22, 'pa3'), (-.03, 1.52, .15, .13, 'pap'))]
    with G.at(fx(12.0), ye, 0): plaque_n("ESCALIER %s" % 'AB'[d], 2.05, .84)
    # sous la seconde volée : le vélo, les poubelles de tôle, la caisse
    for x, y in ((11.75, .65), (12.32, .55)):
        x = fx(x); lathe(x, y, 0, [(.20, 0), (.21, .02), (.235, .55), (.245, .56), (.245, .585)], 'gal', F3(26, 15, 9), L=9); [lathe(x, y, z, [(.212+z*.045, 0), (.219+z*.045, .008), (.212+z*.045, .016)], 'gal', F3(26, 15, 9), L=9) for z in (.10, .20, .30, .40)]; lathe(x, y, .575, [(.255, 0), (.255, .02), (.20, .05), (.05, .075), (0, .078)], 'gal', F3(26, 15, 9), L=9); lisr([(x-.06, y, .645), (x-.05, y, .70), (x+.05, y, .70), (x+.06, y, .645)], .009, 'gal', 6, 4)
    with G.at(fx(11.80), -.75, 0, rz=.12*sg): velo()
    seau(fx(12.45), -1.15)
def velo():   # le vélo de service, appuyé au mur : jantes, rayons, cadre, garde-boue, selle, guidon
    r = .335; W = ((-.52, r), (.52, r)); T = lambda P, e, m='ferf': tube(P, e, m, F3(8, 6, 4), L=9)
    for y, z in W:
        A = np.linspace(0, 2*pi, F3(37, 21, 11)); T([(0, y+r*math.cos(a), z+r*math.sin(a)) for a in A], .017, 'crn'); T([(0, y+(r-.028)*math.cos(a), z+(r-.028)*math.sin(a)) for a in A], .008, 'gal'); T([(-.04, y, z), (.04, y, z)], .016, 'gal'); LOIN or [tube([(.02*(-1)**q, y, z), (0, y+(r-.03)*math.cos(a), z+(r-.03)*math.sin(a))], .0014, 'gal', 3, L=9) for q, a in enumerate(np.arange(20)*pi/10)]; nappe([[(e, y+(r+.03)*math.cos(a), z+(r+.03)*math.sin(a)) for a in np.linspace(.2, 2.9, 15)] for e in (-.026, 0, .026)], 'vlt', double=True, L=9)
    pd, sl, gu = (0, -.06, .30), (0, -.20, .80), (0, .36, .82); [T(P, .015, 'vlt') for P in ([pd, sl], [sl, gu], [pd, (0, .40, .70)], [gu, (0, .42, .62), (0, .52, r)], [(0, .345, .90), gu], [pd, (0, -.52, r)], [(0, -.18, .74), (0, -.52, r)])]; T([(0, -.20, .80), (0, -.215, .90)], .012, 'gal'); boule(0, -.24, .93, .07, 'cui', (1, 1.8, .45), 12, 7); lisr([(-.26, .20, .93), (-.24, .34, .97), (0, .345, .95), (.24, .34, .97), (.26, .20, .93)], .011, 'gal', 7, 5); [T([(s*.262, .20, .93), (s*.275, .10, .92)], .016, 'crn') for s in S2]; lathe_ax((.03, -.06, .30), (1, 0, 0), .085, .008, 'gal'); [T([(s*.05, -.06, .30), (s*.055, -.06+s*.12, .30-s*.10)], .008, 'gal') for s in S2]; [bx(*sorted((s*.055, s*.15)), -.06+s*.12-.03, -.06+s*.12+.03, .29-s*.10, .31-s*.10, 'crn', .004, 9) for s in S2]; lathe_t((0, .43, .80), (0, 1, 0), [(.045, 0), (.05, .03), (.03, .05), (0, .052)], 'gal')
def verres(): G.objet(N('b_inV')); LAMPES['b_inV'] = [(12.8, -2.2, 2.8)]; x0, x1, z0, z1 = FEN; bx(x0, x1, Y0-.01, Y0+.006, z0, z1, 'chb', .001, .4); pavillon(x0, x1, z0, z1, 7, 4 if not LOIN else 4)
def cabine():   # la cabine des P et T de 1980 : châssis d'aluminium, bandeau brun, le publiphone gris, la tablette, les annuaires ; au centre, la face ouverte vers -y
    n = 'b_inT'; G.objet(N(n)); LAMPES[n] = [(0, -.1, 1.95)]; L_, Hc = 1.05, 2.05; h = L_/2; q = .03
    bx(-h, h, -h, h, 0, .045, 'gma', .006, 9); [bx(-h+.06+i*.062, -h+.10+i*.062, -h+.06+j*.062, -h+.075+j*.062, .044, .050, 'alub', .002, 9) for i in range(15) for j in range(15) if not LOIN and (i+j) % 2]
    [bx(sx*(h-q)-q, sx*(h-q)+q, sy*(h-q)-q, sy*(h-q)+q, 0, Hc+.30, 'alub', .008, 9) for sx in S2 for sy in S2]
    for d, c, s in (('x', h, -1), ('y', h, -1), ('y', -h, 1)): [boite_m(d, c, s, -h+.05, h-.05, 0, .045, z, z+.075, 'alub', .006) for z in (.085, 1.11, Hc-.04)]; [boite_m(d, c, s, -h+.05, h-.05, .012, .030, a, b, 'noi', .002) for a, b in ((.16, .172), (1.098, 1.11), (1.185, 1.197), (Hc-.052, Hc-.04))]
    boite_m('x', -h, 1, -h+.05, h-.05, 0, .045, Hc-.04, Hc+.035, 'alub', .006); bx(-h+.01, h-.01, -h+.01, h-.01, Hc+.03, Hc+.27, 'crn', .010, 9)
    for rz in (0, PI2, pi, -PI2):
        with G.at(0, 0, 0, rz=rz): lettres('Téléphone', 0, -h+.010, Hc+.105, .115, .004, 'bla', 'LiberationSans-Bold.ttf', 1.02)
    bx(-h-.06, h+.06, -h-.06, h+.06, Hc+.27, Hc+.34, 'alub', .016, 9); bx(-h-.02, h+.02, -h-.02, h+.02, Hc+.34, Hc+.375, 'por', .012, 9); lathe(0, 0, Hc-.02, [(0, 0), (.09, .008), (.13, .03), (.135, .05)], 'lampe', F3(20, 12, 8), L=9)
    with G.at(0, h-.045, 0):   # le fond : le panneau bleu, l'appareil, le mode d'emploi
        lz(-.27, .27, -.030, 0, .72, 1.98, 'blt', .010); lz(-.30, .30, -.24, -.02, .93, .955, 'alub', .008); [lz(-.27+i*.19, -.10+i*.19, -.21, -.05, .955, .955+.045, ('jau', 'pap', 'blt')[i], .004) for i in range(3)]
        lz(-.14, .12, -.13, -.028, 1.06, 1.50, 'gma', .016); lz(-.125, .105, -.140, -.12, 1.075, 1.485, 'in2', .010); lz(-.02, .09, -.146, -.138, 1.42, 1.46, 'vlp', .002); [lz(-.012+i*.034, .014+i*.034, -.150, -.138, 1.36-j*.034, 1.385-j*.034, 'por', .004) for i in range(3) for j in range(4)]; lz(-.10, -.04, -.146, -.138, 1.43, 1.445, 'crn', .001); lz(-.02, .08, -.146, -.138, 1.16, 1.21, 'crn', .003); lz(.0, .06, -.150, -.139, 1.10, 1.115, 'in3', .001); [lz(-.115+i*.022, -.098+i*.022, -.1455, -.139, 1.12, 1.15, ('in3', 'jau')[i % 2], .001) for i in range(3)]
        lisr([(-.18, -.10, 1.14), (-.205, -.13, 1.17), (-.21, -.15, 1.28), (-.205, -.13, 1.40), (-.18, -.10, 1.43)], [.026, .018, .015, .018, .026], 'crn', F3(10, 7, 5), 5); [lathe_t((-.185, -.115, z), (1, .4, 0), [(.030, 0), (.034, .012), (.030, .028), (0, .03)], 'crn') for z in (1.13, 1.44)]; n_ = F3(80, 34, 14); tube([(-.185+.25*0+.009*math.cos(t*70)+.03*t, -.12+.009*math.sin(t*70), 1.12-.42*math.sin(t*pi)*.55-.02*t) for t in np.linspace(0, 1, n_)], .004, 'gal', 4, L=9)
        lz(-.22, .22, -.040, -.028, 1.62, 1.92, 'alub', .006); lz(-.20, .20, -.043, -.038, 1.64, 1.90, 'pap', .001); lz(-.20, .20, -.0440, -.042, 1.855, 1.90, 'blt', .0005); lettres('Mode d\u2019emploi', 0, -.044, 1.868, .022, .001, 'bla', 'LiberationSans-Bold.ttf'); [lz(-.18, .18-.05*(i % 3), -.0436, -.0425, 1.835-i*.020, 1.841-i*.020, 'ecr', .0001) for i in range(9)]
    with G.at(h-.03, -h+.03, 0, rz=-1.24-.0): [bx(-.94, 0, -.018, .018, z, z+.065, 'alub', .006, 9) for z in (.085, 1.11, Hc-.09)]; [bx(a, a+.045, -.02, .02, .05, Hc-.03, 'alub', .006, 9) for a in (-.96, -.045)]; [tube([(-.90, s*.02, 1.0), (-.90, s*.055, 1.0), (-.90, s*.055, 1.25), (-.90, s*.02, 1.25)], .010, 'crn', 6, L=9) for s in S2]
def etages(): couloir(); [numeros(k) for k in range(1, 7)]; escalier(); cage(0); sommet(); rdc(0); rdc(1); verres(); cabine()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; etages()
SANS_FOND = True
vus = set(); ajoute_ = G.add
def note(V, F, m, *a, **k): vus.add(m); return ajoute_(V, F, m, *a, **k)
G.add = note; tout(True); G.objs.clear(); LAMPES.clear(); tout(False); G.add = ajoute_
for m_ in [m for m in MAT if m not in vus]: del MAT[m_]
if __name__ == '__main__': finition('etage', sols={n: None for n in G.objs}, r_l=.05, clair=.14)

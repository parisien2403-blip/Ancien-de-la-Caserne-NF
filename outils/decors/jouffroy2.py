# Le passage Jouffroy, la suite : le coude, les neuf marches, la seconde galerie des libraires et des marchands d'estampes, la sortie rue de la Grange-Batelière
#   python jouffroy2.py <dossier> [échantillons] [leger|compte]     même repère que jouffroy.py ; ici le sol est à -1,40
import os; __file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jouffroy.py'); exec(compile(open(__file__).read(), __file__, 'exec'))
Z2, XA, XB, HB2, ZT2 = -1.4, -12., -8.5, 3.4, 4.6; YL, YF = 116., 126.5
def gravure(cx, cz, k, y, w=.42, m='or1'): t = k % 4; tableau('q', 4+k % 3, cx, cz, w, w, m, y, .05) if t < 2 else tableau('pho', (k*5) % 32, cx, cz, w*1.15, w*.84, m, y, .05)
def v_estampes(i, a, b, z):   # des gravures sous passe-partout, sur de petits chevalets ; dessous, les cartons à dessin
    for j, x in enumerate(pas(a+.04, b-.04, .52)):
        with G.at(x, .34, z+.06, rx=-.16): gravure(0, .30, j+i*3, 0, .34, ('or1', 'ac3')[j % 2])
    etageres(a+.03, b-.03, .64, (z+.86,), lambda p, q, y, zz, r: [gravure(x, zz+.30, j+i, y+.02, .34, ('ac3', 'or2')[j % 2]) for j, x in enumerate(pas(p, q, .52))], 'ac3', .16); [lz(x-.17, x+.17, .10, .26, z, z+.02+.012*(j % 3), ('vt', 'bdx', 'ble')[j % 3], .004) for j, x in enumerate(pas(a+.05, b-.05, .42))]
def f_estampes(L, y, h):
    lz(.25, L-.25, y-.5, y, .02, 1.0, 'ac', .01); LOIN or [(bt(x-.42, x+.42, y-.515, y-.5, z-.04, z+.05, 'ac2'), [boule(x+s*.25, y-.52, z, .012, 'lai', nu=5, nv=3) for s in S2]) for x in pas(.3, L-.3, .95) for z in np.arange(.12, .98, .115)]; [gravure(x, 1.48+.62*r, j*3+r*5, y-.01, .40, ('or1', 'ac3', 'or2')[(j+r) % 3]) for r in range(3) for j, x in enumerate(pas(.25, L-.25, .62)) if 1.48+.62*r < h-.2]
def v_cartes(i, a, b, z): [(image('q', 7, x-.16, x+.16, z+.03+r*.36, z+.35+r*.36, .20+.13*r, .07) if (j+r) % 3 else image('pho', (j*7+r*3+i) % 32, x-.16, x+.16, z+.05+r*.36, z+.29+r*.36, .20+.13*r, .06)) for r in range(4) for j, x in enumerate(pas(a+.02, b-.02, .345))]; [lz(a+.02, b-.02, .13+.13*r, .15+.13*r, z+.36*r, z+.36*r+.03, 'ac3', .003) for r in range(4)]
def f_cartes(L, y, h):   # les centaines de boîtes étiquetées
    etageres(.2, L-.2, y, (.30, .62, .94, 1.26, 1.58, 1.90, 2.22), lambda a, b, yy, z, r: [(bt(x-.10, x+.10, y-.27, y-.02, z, z+.20, ('cu2', 'cre', 'bdx', 'vt')[int(rj(0, 4))]), LOIN or pan(x-.05, x+.05, z+.09, z+.15, y-.272, 'bla', 9)) for x in pas(a, b, .23)], 'ac', .28)
    for x in pas(.6, L-.6, 1.8): lz(x-.6, x+.6, y-1.15, y-.75, .7, .78, 'ac', .01); [bt(x-.56+.23*q, x-.36+.23*q, y-1.12, y-.78, .78, .92, 'cu2') for q in range(5)]; [bt(x-.55+.02*q+.03*(q//10), x-.55+.02*q+.03*(q//10)+.010, y-1.10, y-.80, .80, .94+.02*(q % 3), ('bla', 'cre', 'pap2')[q % 3]) for q in range(0, 46, F3(1, 2, 6))]; [lz(x+s*.55-.03, x+s*.55+.03, y-1.0, y-.94, 0, .7, 'ac', .005) for s in S2]
def v_affiches(i, a, b, z): w = min(.80, b-a-.22); n = 2 if b-a > 1.7 else 1; [tableau('aff', (i*3+j*5) % 16, a+(j+.5)*(b-a)/n, z+.16+w*.75, w, w*1.5, ('no', 'or2', 'ac3')[(i+j) % 3], .42) for j in range(n)]; [lathe(x, .20, z, [(.035, 0), (.035, rj(.5, .75)), (.02, .5)], ('bla', 'cre', 'pap2')[int(x*9) % 3], F3(10, 7, 5), L=9) for x in (a+.10, a+.18, b-.12)]
def f_affiches(L, y, h): [tableau('aff', (j*7+r) % 16, x, 1.75, .74, 1.11, ('no', 'or2', 'ac3')[j % 3], y-.01) for r in (0,) for j, x in enumerate(pas(.25, L-.25, .98))]; [(lz(x-.45, x+.45, y-1.1, y-.5, .02, .75, 'ac', .01), [nappe([[(x-.36+.72*u, y-1.02+.44*v, .78+.05*q+.02*math.sin(u*4+q)) for u in (0, .5, 1)] for v in (0, 1)], ('bla', 'cre')[q % 2], vers=(0, 0, 1), L=9) for q in range(2)]) for x in pas(.8, L-.8, 2.2)]; [lathe(x, y-.35, .02, [(.045, 0), (.045, rj(.7, 1.1)), (.02, .6)], ('bla', 'cre', 'cie')[int(x*7) % 3], F3(9, 7, 5), L=9) for x in pas(.4, L-.4, .8)]
def chambre(x, y, z, k=1.):   # l'appareil à soufflet sur sa planchette
    with G.at(x, y, z, sc=k): lz(-.10, .10, -.14, .12, 0, .015, 'ac2', .003); lz(-.10, .10, .08, .12, .015, .20, 'ac', .005); lz(-.075, .075, -.13, -.10, .015, .17, 'ac', .005); nappe([[(sx*w, yy, .10+sz*w*.95) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for yy, w in [(-.10+.18*q/F3(12, 8, 4), .055+.03*q/F3(12, 8, 4)+(.010 if q % 2 else 0)) for q in range(F3(12, 8, 4)+1)]], 'cu3', vers='dehors', L=9); lathe_y0(0, -.13, .10, [(.036, 0), (.036, .05), (.028, .055), (.026, .02)], 'lai'); lathe_y0(0, -.15, .10, [(.026, 0), (0, .004)], 'vf2')
def v_photo(i, a, b, z):
    [tableau('pho', (i*7+j*5) % 32, x, z+.38, .42, .31, 'no', .34+.0*j, .06) for j, x in enumerate(pas(a+.03, b-.03, .66))]; [chambre(x, .18, z, 1.1) for x in pas(a+.1, b-.1, .85)]; etageres(a+.03, b-.03, .64, (z+.92,), lambda p, q, y, zz, r: [tableau('pho', (i*3+j*11+4) % 32, x, zz+.28, .46, .34, ('no', 'ac3')[j % 2], y+.02, .06) for j, x in enumerate(pas(p, q, .68))], 'no2', .16)
def f_photo(L, y, h): [tableau('pho', (j*5+r*9) % 32, x, 1.12+.62*r, .54, .40, ('no', 'no', 'ac3')[(j+r) % 3], y-.01, .06) for r in range(3) for j, x in enumerate(pas(.2, L-.2, .84))]; [(tube([(x, y-.8, 1.25), (x+.28*math.cos(t), y-.8+.28*math.sin(t), .012)], .014, 'ac2', 5, L=9)) for x in (L*.3, L*.72) for t in (.5, 2.6, 4.7)]; [chambre(x, y-.8, 1.25, 1.6) for x in (L*.3, L*.72)]
def ouvert(x, y, z, w, k):   # le grand livre ancien, ouvert
    lz(x-w, x+w, y-w*.62, y+w*.62, z, z+.012, 'cui', .004); [nappe([[(x+s*w*.96*u, yy, z+.016+.045*math.sin(pi*min(1, u*1.15)*.5+.35)*(1-u)**.5) for u in np.linspace(0.02, 1, F3(6, 4, 3))] for yy in (y-w*.58, y+w*.58)], 'cre', vers=(0, 0, 1), L=9) for s in S2]; LOIN or [bt(x+s*w*(.16+.0*q), x+s*w*.82, y+w*(.42-.13*q), y+w*(.45-.13*q), z+.05, z+.056, 'cui') if s > 0 else bt(x-w*.82, x-w*.16, y+w*(.42-.13*q), y+w*(.45-.13*q), z+.05, z+.056, 'cui') for s in S2 for q in range(7)]
def v_livres(i, a, b, z):
    ouvert((a+b)/2, .28, z+.02, min(.24, (b-a)*.22), i); [livre_p(x, .30, z, int(x*7)+i, .20, .29) for x in pas(a+.03, b-.03, .24) if abs(x-(a+b)/2) > .30]; etageres(a+.03, b-.03, .64, (z+.52, z+.92, z+1.32), lambda p, q, y, zz, r: livres(p, q, y-.09, zz, .29, .17) if (r+i) % 3 else [livre_p(x, y-.0, zz, int(x*9)+r, .20, .28) for x in pas(p, q, .24)], 'ac3', .20)
    for j, x in enumerate((a+.16, b-.16)): [bt(x-.10+.01*(q % 3), x+.09+.01*(q % 2), .08+.01*(q % 2), .20, z+.035*q, z+.035*(q+1)-.003, f'l{(q*3+j+i) % 10}') for q in range(5)]
def f_livres(L, y, h):   # du plancher au plafond ; l'échelle sur son rail
    n = int((h-.3)/.36); etageres(.12, L-.12, y, [.12+.36*q for q in range(n)], lambda a, b, yy, z, r: livres(a, b, y-.24, z, .31, .22), 'ac', .28); [lz(x-.02, x+.02, y-.29, y, .02, h-.1, 'ac2', .005) for x in np.linspace(.12, L-.12, max(2, int(L/1.4)+1))]; tube([(.2, y-.34, h-.45), (L-.2, y-.34, h-.45)], .014, 'lai', 6, L=9); x = L*.62; [lisr([(x+s*.20, y-.36, h-.45), (x+s*.23, y-.95, .02)], .020, 'ch2', 6, 1) for s in S2]; [tube([(x-.21, y-.36-.59*t, h-.45-(h-.47)*t), (x+.21, y-.36-.59*t, h-.45-(h-.47)*t)], .014, 'ch2', 6, L=9) for t in np.linspace(.12, .9, 7)]
    for x in pas(.6, L-.6, 2.4): lz(x-.55, x+.55, y-1.25, y-.75, .70, .76, 'ac', .01); [lz(x+s*.48-.03, x+s*.48+.03, y-1.18, y-.84, 0, .7, 'ac', .006) for s in S2]; [bt(x-.5+.21*q+.01*(k % 3), x-.32+.21*q+.01*(k % 2), y-1.18, y-.90, .76+.032*k, .76+.032*(k+1)-.003, f'l{(q*3+k) % 10}') for q in range(5) for k in range(2+(q*3) % 4)]
def bobine(x, y, z, r, m='arg'):   # la bobine de film
    lathe_y0(x, y, z, [(r, 0), (r, .008), (0, .008)], m); lathe_y0(x, y-.008, z, [(r*.93, 0), (r*.93, .022), (r*.3, .022)], 'no2'); lathe_y0(x, y-.032, z, [(r, 0), (r, .008), (r*.90, .008), (r*.90, 0)], m); LOIN or [bt(x-r*.12 if not q % 2 else x-r*.95, x+r*.12 if not q % 2 else x+r*.95, y-.042, y-.036, z-r*.95 if not q % 2 else z-r*.12, z+r*.95 if not q % 2 else z+r*.12, m) for q in range(2)]
def v_cine(i, a, b, z): tableau('aff', (13, 12, 6)[i % 3], (a+b)/2, z+.86, min(.62, b-a-.2), 1.5*min(.62, b-a-.2), 'no', .50); bobine(a+.20, .30, z+.17, .16); bobine(b-.20, .24, z+.13, .125, 'lai'); [livre_p(x, .16, z, int(x*9), .16, .22) for x in pas(a+.35, b-.35, .19) if b-a > .8]
def f_cine(L, y, h): [tableau('aff', q, x, 1.9, .58, .87, 'no', y-.01) for q, x in zip((13, 9, 6, 12), pas(.2, L-.2, .75))]; etageres(.2, L-.2, y, (.45, .82), lambda a, b, yy, z, r: livres(a, b, yy-.09, z, .30, .2), 'no2', .26); [bobine(x, y-.32, 1.02, .15) for x in pas(.4, L-.4, .7)]
def v_galerie(i, a, b, z): x = (a+b)/2; lz(x-.16, x+.16, .28, .60, z, z+.55, 'bla', .008); pose(('a0', 'vie', 'fem')[i % 3], x, .44, z+.55, .85, ('or2', 'mbl', 'mbv')[i % 3], rz=.2); [vase(a+.20, .3, z, .34, i), chandelier(b-.20, .28, z, .42, 3)]
def f_galerie(L, y, h): [(gravure(x, 1.75, j*2, y-.01, .72, 'or1') if j % 2 else tableau('aff', (j*3) % 8, x, 1.75, .62, .93, 'or1', y-.01)) for j, x in enumerate(pas(.3, L-.3, 1.2))]; [(lz(x-.17, x+.17, y-.9, y-.56, .012, .95, 'bla', .008), pose(('vie', 'a2', 'a1')[int(x) % 3], x, y-.73, .95, .75, ('mbl', 'or2', 'mbr')[int(x) % 3])) for x in pas(1., L-1., 2.2)]
def v_atelier(i, a, b, z):   # l'atelier du restaurateur : cadres nus, pots, pinceaux ; la grille devant
    [cadre(x-.20, x+.20, z+.10, z+.10+rj(.5, .8), ('or1', 'ac2', 'or2')[j % 3], .50, .03, .05) for j, x in enumerate(pas(a+.05, b-.05, .55))]
    for j, x in enumerate(pas(a+.05, b-.05, .24)): tour_x(x, .24, z, [(.04, 0), (.045, .10), (.04, .10), (0, .04)], ('trn', 'bla', 'cie', 'arg')[j % 4], F3(10, 7, 5)); LOIN or [tube([(x, .24, z+.05), (x+.05*math.cos(t), .24+.05*math.sin(t), z+.26)], .004, 'chn', 4, L=9) for t in (0, 1.5, 3., 4.5)]
def f_atelier(L, y, h): [cadre(x-.30, x+.30, 1.0, 1.9, ('or1', 'ac2', 'or2', 'cre')[j % 4], y-.02, .04, .07) for j, x in enumerate(pas(.3, L-.3, .85))]; [(lz(x-.8, x+.8, y-1.2, y-.6, .78, .84, 'chn', .01), [lz(x+sx*.7-.04, x+sx*.7+.04, y-.9+sy*.22-.04, y-.9+sy*.22+.04, 0, .78, 'chn', .006) for sx in S2 for sy in S2], vase(x-.4, y-.9, .84, .3, 1), cadre(x-.05, x+.55, .86, 1.45, 'or1', y-.75, .03, .06)) for x in pas(.8, L-.8, 3.2)]
OU2 = [(72., 78., dict(nom='ESTAMPES · DESSINS', m='ac', m2='ac2', n=3, porte_=1, vit=v_estampes, fond=f_estampes, mur='papc')),
    (78., 84.6, dict(nom='CARTES POSTALES', m='ble', m2='bl2', lt='or3', n=3, porte_=1, vit=v_cartes, fond=f_cartes, mur='papb')),
    (84.6, 97., dict(nom='AFFICHES ANCIENNES', m='no', m2='no2', n=6, porte_=2, vit=v_affiches, fond=f_affiches, mur='cre', hl=.27)),
    (97., 108., dict(nom='PARIS DE PHOTO', m='gr', m2='gr2', lt='bla', n=5, porte_=2, vit=v_photo, fond=f_photo, mur='bla', font=SB, hl=.25)),
    (108., 116., dict(nom='LIBRAIRIE ANCIENNE', m='vt', m2='vt2', n=4, porte_=1, vit=v_livres, fond=f_livres, mur='papc'))]
ES2 = [(72., 84., dict(nom='LIBRAIRIE DU PASSAGE', m='bdx', m2='bd2', n=6, porte_=3, vit=v_livres, fond=f_livres, mur='papc', hl=.27)),
    (100., 116., dict(nom='LIVRES ANCIENS · GRAVURES', m='bdx', m2='bd2', n=8, porte_=4, vit=lambda i, a, b, z: (v_livres if i % 2 else v_estampes)(i, a, b, z), fond=f_livres, mur='papc', hl=.27))]
FIN2 = [(1, 'ATELIER · RESTAURATION', dict(m='vt', m2='vt2', n=5, porte_=2, vit=v_atelier, fond=f_atelier, mur='papc')), (-1, "GALERIE D'ART", dict(m='ac3', m2='ac', n=5, porte_=2, vit=v_galerie, fond=f_galerie, mur='bla', soc='mbn'))]
def sol2():
    plat(-4.6, -2.0, YC0, YC1, 0, 'sm', p=.7); GH, GP = 1.4/9, .4
    for i in range(9):   # les marches de pierre usée et leur nez
        x1 = -4.6-GP*i; x0 = x1-GP; z = -(i+1)*GH; plat(x0-.0, x1, YC0, YC1, z, 'mbg', p=.6); flanc(x1, YC0, YC1, z, z+GH, 'mbg', -1, .7); lz(x1-.02, x1+.05, YC0, YC1, z+GH-.035, z+GH+.003, 'mbl', .006); LOIN or bt(x1+.005, x1+.03, YC0+.15, YC1-.15, z+GH, z+GH+.006, 'lai')
    plat(XA, -8.2, YC0, YC1, Z2, 'sm', p=.8); c = (XA+XB)/2; w = 1.37; plat(c-w, c+w, YC1, 128., Z2, 'sm', p=.8 if not LOIN else 5)
    for s in S2: plat(*sorted((c+s*w, c+s*(w+.06))), YC1, 128., Z2+.002, 'mbn', p=1.2); plat(*sorted((c+s*(w+.06), c+s*1.87)), YC1, 128., Z2, 'mbl', p=1.2)
def rampe():   # la main courante de laiton, sa volute, ses balustres de fonte
    y = 70.6; P = [(-4.45, y, .95), (-4.75, y, .90)]+[(-4.6-.4*(i+.5), y, -(i+1)*1.4/9+.90) for i in range(1, 9)]+[(-8.35, y, Z2+.92)]; lisr([(-4.30, y, .80), (-4.18, y, .88), (-4.26, y, .98)]+P+[(-8.52, y, Z2+.96), (-8.60, y, Z2+.86), (-8.50, y, Z2+.80)], .028, 'lai', F3(12, 8, 5), F3(7, 4, 2))
    for i in range(9): x = -4.6-.4*(i+.5); z = -(i+1)*1.4/9; tube([(x, y, z), (x, y, z+.90)], .012, 'fer', 6, L=9); LOIN or (tube([(x+.10*math.cos(t), y, z+.46+.16*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .008, 'fer', 4, L=9), boule(x, y, z+.46, .028, 'or2', nu=7, nv=5))
    for x, z in ((-4.45, 0), (-8.38, Z2)): tour_x(x, y, z, [(.05, 0), (.055, .03), (.028, .08), (.024, .45), (.04, .50), (.024, .55), (.024, .90)], 'lai', F3(14, 9, 6))
    for yy in (YC0+.09, YC1-.09): lisr([(-4.6, yy, .92), (-8.3, yy, Z2+.95)], .020, 'ac2', F3(8, 6, 5), 1); [tube([(x, yy, zz), (x, yy+(-.09 if yy < 70 else .09), zz-.06)], .010, 'lai', 5, L=9) for x, zz in ((-5.2, .75), (-6.5, .24), (-7.8, -.27))]
def vitrine_m(x0, x1, z0, z1, m, m2, f, soc='mbr', bas=None, e=.10):   # une vitrine murale en saillie, avec son socle qui descend jusqu'au sol
    b = z0-.9 if bas is None else bas; lz(x0, x1, -e*.6, .02, b, z0, soc, .01); lz(x0-.03, x1+.03, -e-.03, .02, z0-.05, z0+.03, m2, .01); lz(x0-.03, x1+.03, -e-.03, .02, z1-.03, z1+.10, m2, .012); [lz(a, a+.07, -e, .02, z0, z1, m, .008) for a in (x0, x1-.07)]; [flanc(a, .0, .55, z0, z1, m2, v) for a, v in ((x0+.05, 1), (x1-.05, -1))]; pan(x0, x1, z0, z1, .55, m2); plat(x0, x1, 0, .55, z1-.03, 'bla', -1); plat(x0, x1, -.05, .55, z0+.03, m2); glace(x0+.07, x1-.07, z0+.03, z1-.03, -e*.6); f(0, x0+.06, x1-.06, z0+.035); lampe_ici((x0+x1)/2, .12, z1-.12)
def mur_ouvert(x0, x1, z0, z1, m, trous, p=.7):   # un mur percé là où sont les vitrines
    X = sorted({x0, x1, *[t[0] for t in trous], *[t[1] for t in trous]})
    for a, b in zip(X, X[1:]):
        t = [q for q in trous if q[0] <= a+1e-6 and q[1] >= b-1e-6]
        for c, d in ([(z0, z1)] if not t else [(z0, t[0][2]), (t[0][3], z1)]): d-c > .01 and pan(a, b, c, d, 0, m, p)
def coude():
    zc = 5.0; plat(XB, -2., YC0, YC1, zc, 'plf', -1); [lz(x-.10, x+.10, YC0, YC1, zc-.22, zc, 'cr2', .014) for x in (-2.25, -4.4, -6.55, -8.4)]; flanc(XB, YC0, YC1, ZT2-.12, zc, 'cr2', -1); flanc(XB+.0, YC0, YC1, ZT2-.12, zc, 'cr2', 1)
    for x in (-3.3, -5.5, -7.5): globe(x, 70.25, zc-.85, .13); tube([(x, 70.25, zc-.72), (x, 70.25, zc)], .009, 'lai', 5, L=9); lathe(x, 70.25, zc-.76, [(.09, 0), (.06, .05), (.02, .08)], 'lai', F3(12, 8, 6), L=9); LAMPES[G.cur].append((x, 70.25, zc-1.15))
    with G.at(0, YC1, 0):   # au nord : la librairie, ses panneaux bordeaux, ses vitrines en saillie
        mur_ouvert(XB, -2., 0, zc, 'bdx', [(-7.35, -5.55, .35, 2.75), (-5.35, -4.05, .75, 2.75), (-2.75, -2.10, .8, 2.7)]); pan(XB, -4.4, Z2, 0, 0, 'bd2', .7); lz(XB, -2, -.10, .02, 3.1, 3.62, 'bdx', .01); bande(XB, -2, [(.10, 3.60), (.13, 3.64), (.20, 3.70), (.22, 3.78), (0, 3.80)], 'bd2'); lettres('LIBRAIRIE DU PASSAGE', -5.3, -.10, 3.22, .27, .03, 'or1', 'LiberationSerif-Bold.ttf', 1.1, 9); pan(XB, -2, 3.8, zc, -.004, 'crm', .9)
        vitrine_m(-7.35, -5.55, .35, 2.75, 'ac', 'bd2', lambda i, a, b, z: v_livres(i, a, b, z), 'bdx', -1.3); vitrine_m(-5.35, -4.05, .75, 2.75, 'ac', 'bd2', v_estampes, 'bdx', -.4); LOIN or lettres('LIVRES', -8.0, -.0, 1.9, .16, .012, 'or1', 'LiberationSerif-Bold.ttf', 1, 9); LOIN or lettres('ESTAMPES', -8.0, 0, 1.6, .115, .012, 'or1', 'LiberationSerif-Bold.ttf', 1, 9)
        a, b = -3.9, -2.95   # l'entrée et ses trois marches couvertes d'un tapis
        lz(a-.10, a, -.08, .02, 0, 2.9, 'ac', .01); lz(b, b+.10, -.08, .02, 0, 2.9, 'ac', .01); lz(a-.10, b+.10, -.08, .02, 2.75, 2.95, 'ac', .01); pan(a, b, .0, 2.8, -.006, 'no2'); [lz(a, b, -.30+.10*q, 0, .0, .10*(q+1), 'mbg', .008) for q in range(2)]; porte(a, b, 2.75, 'ac', 'ac2', y=-.05); vitrine_m(-2.75, -2.10, .8, 2.7, 'ac', 'bd2', v_livres, 'bdx', 0)
    with G.at(0, YC0, 0, rz=pi):   # au sud (x local = -x) : la bande dessinée, le placard, le pilastre au plan
        mur_ouvert(2., -XB, 0, zc, 'crm', [(2.74, 4.35, .75, 2.75)]); pan(4.4, -XB, Z2, 0, 0, 'cr3', .7); vitrine_m(2.74, 4.35, .75, 2.75, 'tq', 'tq2', v_bd, 'mbr', 0); lz(2.68, 4.41, -.10, .02, 2.95, 3.4, 'tq', .01); lettres('BANDES DESSINÉES', 3.545, -.10, 3.08, .125, .02, 'bla', SB, 1.1, 9)
        x0, x1 = 4.75, 5.55; lz(x0, x1, -.10, .02, -.35, 2.75, 'ocr', .012); LOIN or [profil([(q0, a), (q1, a), (q1, b), (q0, b)], [(0, .10), (0, .115), (.03, .125), (.05, .10)], 'oc2', L=9) for q0, q1 in ((x0+.05, (x0+x1)/2-.02), ((x0+x1)/2+.02, x1-.05)) for a, b in ((-.25, .7), (.85, 2.6))]; [boule((x0+x1)/2+s*.06, -.13, 1.0, .02, 'lai', nu=7, nv=5) for s in S2]
        lz(5.85, 6.75, -.09, .02, -.9, 3.6, 'cr2', .014); LOIN or acanthe(6.3, -.09, 3.15, .36, .5, 'or2'); a, b, w, h = CASE('q', 0); image('q', 0, 5.95, 6.65, .75, 1.45, -.095); cadre(5.95, 6.65, .75, 1.45, 'ble', -.092, .02, .035); lettres('PLAN DU PASSAGE', 6.3, -.092, 1.55, .06, .006, 'ble', SB, 1, 9)
        tableau('aff', 4, 7.65, .95, .72, 1.08, 'no', -.005); [bande(2., -XB, [(0, 3.75), (.05, 3.77), (.07, 3.86), (.16, 3.92), (.17, 4.0), (0, 4.02)], 'cr2')]
        with G.at(-XB, 0, Z2): devanture(3.5, HB2, nom='LA BOÎTE À JOUJOUX', m='tq', m2='tq2', lt='or3', n=2, porte_=0, vit=v_epices, fond=f_epices, mur='cre', font=SI, hl=.2)
        with G.at(-XB, 0, 0): entresol(3.5, Z2+HB2, ZT2, 3.5)
    with au_mur(1, XA, YC0, YC1, Z2): devanture(3.5, HB2, nom='CINÉDOC', m='no', m2='no2', lt='or1', n=2, porte_=1, vit=v_cine, fond=f_cine, mur='papr', font=SB, hl=.26)
    with au_mur(1, XA, YC0, YC1): entresol(3.5, Z2+HB2, ZT2, 3.5)
def verriere2(y0, y1):   # deux versants de verre sur de fines fermes de fer
    c = (XA+XB)/2; zr = Z2+7.6; T = [(XA, ZT2), (c, zr), (XB, ZT2)]; dans('v_ciel', lambda: nappe([[(x, y, z) for x, z in T] for y in np.linspace(y0, y1, 10)], 'qua', vers=(0, 0, -1), L=9)); k = round((y1-y0)/3.4); P = (y1-y0)/k
    for i in range(k+1):
        y = y0+i*P; [tube([(xa, y, ZT2), (c, y, zr)], .045, 'fer', 5, L=9) for xa in (XA, XB)]; tube([(XA, y, ZT2+.05), (XB, y, ZT2+.05)], .018, 'fer', 5, L=9); tube([(c, y, ZT2+.05), (c, y, zr)], .014, 'fer', 5, L=9); LOIN or ([tube([(c, y, ZT2+.05), (c+s*.85, y, ZT2+.82)], .012, 'fer', 4, L=9) for s in S2], [tube([(c+s*.95+.16*math.cos(t), y, ZT2+.26+.16*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .010, 'fer', 4, L=9) for s in S2], boule(c, y, ZT2+.05, .05, 'or2', nu=7, nv=5))
        i < k and [tube([(xa, y+P*q/6, ZT2+.02), (c, y+P*q/6, zr-.01)], .013, 'fe2', 3, L=9) for q in range(1, 6, 1 if not LOIN else 3) for xa in (XA, XB)]
    [tube([(xa+(c-xa)*t, y, ZT2+(zr-ZT2)*t) for y in np.linspace(y0, y1, 4)], .013, 'fe2', 4, L=9) for t in (.33, .66) for xa in (XA, XB)]; lz(c-.06, c+.06, y0, y1, zr-.08, zr, 'fer', .008)
    for yy, v in ((y0, 1), (y1, -1)):   # les deux pignons ; au bout, l'œil en demi-lune
        G.add([(XA, yy, ZT2-.4), (XB, yy, ZT2-.4), (XB, yy, ZT2), (c, yy, zr), (XA, yy, ZT2)], [np.arange(5)[::v][None] if v < 0 else np.arange(5)[::-1][None]], 'crm', L=.9, dehors=False)
    with G.at(c, y1-.01, ZT2+.35): T = np.linspace(0, pi, F3(17, 11, 7)); nappe([[(r*math.cos(t), -e, r*math.sin(t)) for t in T] for r, e in ((.78, .0), (.80, .05), (.92, .06), (.96, 0))], 'cr2', vers=(0, -1, 0), L=9); G.add([(.78*math.cos(t), -.008, .78*math.sin(t)) for t in T], [np.arange(len(T))[None]], 'vf2', L=9); [tube([(0, -.02, 0), (.78*math.cos(t), -.02, .78*math.sin(t))], .014, 'bla', 4, L=9) for t in np.arange(1, 6)*pi/6]
def rideaux_fer():   # les boutiques fermées : les rideaux de fer baissés sous un store, les caisses des bouquinistes
    with au_mur(-1, XB, 84., 100., Z2):
        L = 16.; pan(0, L, 0, HB2, .06, 'cr3', .9); lz(0, L, -.10, .06, 2.86, HB2, 'vt', .012)
        for i in range(5):
            x0 = .15+i*3.17; x1 = x0+2.95; [lz(x, x+.12, -.08, .06, 0, 2.86, 'vt', .01) for x in (x0-.08, x1-.04)]; n = F3(26, 16, 7); nappe([[(x, .02-.018*(q % 2), .04+2.80*q/(2*n)) for x in (x0+.04, x1-.04)] for q in range(2*n+1)], ('gr2', 'gs2', 'cr3', 'gr2', 'papv')[i], vers=(0, -1, 0), L=1.); lz(x0+.04, x1-.04, -.03, .03, .0, .09, 'fer', .008); lz((x0+x1)/2-.09, (x0+x1)/2+.09, -.05, .0, .04, .14, 'lai', .006)
            X = np.linspace(x0-.05, x1+.05, F3(13, 13, 5)); [nappe([[(a, y, z) for a in (X[q], X[q+1])] for y, z in ((-.06, 2.84), (-.85, 2.52), (-.87, 2.34))], ('tps', 'cre')[q % 2], vers=(0, -1, .6), L=9) for q in range(len(X)-1)]; [lisr([(x, -.06, 2.2), (x, -.84, 2.5)], .012, 'fer', 5, 1) for x in (x0, x1)]
            c = (x0+x1)/2   # la caisse des bouquinistes : ses livres, dos en l'air
            for s in S2:
                a, b = c+s*.70-.62, c+s*.70+.62; lz(a, b, -.40, -.06, .55, .62, 'cvs', .006); lz(a, b, -.40, -.37, .62, .80, 'cvs', .004); [lz(q, q+.025, -.40, -.06, .62, .84, 'cvs', .004) for q in (a, b-.025)]; [tube([(q, y, 0), (q, y, .55)], .014, 'fer', 5, L=9) for q in (a+.05, b-.05) for y in (-.36, -.10)]; livres(a+.03, b-.03, -.36, .62, .26, .15); livres(a+.03, b-.03, -.20, .62, .30, .12)
            i % 2 or tableau('aff', (i*3+1) % 16, c, 1.72, .60, .90, 'no', .0)
def grille(L, z0, z1, y=-.16):   # la grille de fer devant l'atelier
    [lz(0, L, y-.01, y+.01, z, z+.03, 'fer', .004) for z in (z0, (z0+z1)/2, z1)]; [(tube([(x, y, z0-.08), (x, y, z1+.12)], .010, 'fer', 5, L=9), LOIN or tour_x(x, y, z1+.12, [(.016, 0), (.020, .03), (0, .09)], 'or2', 6)) for x in pas(0, L, .16)]
def fin2():   # les dix derniers mètres, sous le plafond bas, puis la porte vitrée et la rue
    c = (XA+XB)/2; zp = Z2+4.2; plat(XA, XB, YL, 128., zp, 'plf', -1); [lz(XA, XB, y-.12, y+.12, zp-.24, zp, 'cr2', .014) for y in (YL+.12, 119.4, 122.9, 126.4)]; pan(XA, XB, zp-.02, ZT2+.0, YL, 'crm', vers=(0, -1, 0))
    for s, nom, k in FIN2:
        with au_mur(s, XA if s > 0 else XB, YL, YF, Z2): devanture(YF-YL, HB2, nom=nom, **k); pan(0, YF-YL, HB2-.02, 4.2, 0, 'crm'); s > 0 and [grille(q, .62, 2.45) for q in (4.0,)]
    for y in (117.8, 121.2, 124.7): globe(c, y, zp-.55, .12); tube([(c, y, zp-.43), (c, y, zp)], .009, 'lai', 5, L=9); LAMPES[G.cur].append((c, y, zp-.85))
    with G.at(c, 127.4, Z2):   # la baie de sortie à petits carreaux, sa porte ouverte
        for a, b in ((-1.75, -.95), (.95, 1.75)): lz(a, b, -.05, .05, 0, .75, 'ac', .01); [lz(a+(b-a)*t-.02, a+(b-a)*t+.02, -.03, .03, .75, 2.6, 'ac2', .004) for t in (0.02, .5, .98)]; [lz(a, b, -.03, .03, z-.018, z+.018, 'ac2', .004) for z in np.linspace(.8, 2.6, 5)]; glace(a, b, .75, 2.6, 0)
        lz(-1.75, 1.75, -.07, .07, 2.6, 2.78, 'ac', .01); [lz(x-.02, x+.02, -.03, .03, 2.78, 4.2, 'ac2', .004) for x in np.linspace(-1.75, 1.75, 9)]; [lz(-1.75, 1.75, -.03, .03, z-.018, z+.018, 'ac2', .004) for z in (3.25, 3.72)]; glace(-1.75, 1.75, 2.78, 4.2, 0); [lz(x-.06, x+.06, -.08, .08, 0, 4.2, 'ac', .01) for x in (-.95, .95)]
        for s in S2:
            with G.at(s*.90, .06, 0, rz=s*pi/2+(0 if s > 0 else 0)): p, q = sorted((0, s*.88)) if False else (0, .88); [lz(u, u+.08, -.02, .02, .02, 2.5, 'ac', .006) for u in (p, q-.08)]; [lz(p, q, -.02, .02, z, z+.10, 'ac', .006) for z in (.02, .75, 2.4)]; lz(p, q, -.01, .01, .1, .75, 'ac2', .004); [lz(p, q, -.012, .012, z, z+.03, 'ac2', .003) for z in (1.3, 1.85)]
        lz(-1.5, 1.5, -.12, -.06, 2.9, 3.18, 'ble', .01); lettres('RUE DE LA GRANGE-BATELIÈRE', 0, -.12, 2.98, .115, .008, 'bla', SB, 1.05, 9)
def mobilier2():
    for y in (75.2, 79.5, 82.2): tourniquet(-11.35, y, Z2, 1.65)
    with G.at(0, 0, Z2): [chevalet(-11.0, y, pi/2, ('pho', k*7 % 32) if y > 100 else ('aff', (3, 7)[k % 2])) for k, y in enumerate((88., 91., 103.5, 106., 109.))]; [chevalet_l(-9.15, y) for y in (74.6, 78.4)]; lz(-11.52, -11.08, 98.15, 99.05, 0, .8, 'no', .01)
    with G.at(-11.10, 98.6, Z2+.8, rz=pi/2, rx=0): [image('pho', q*9+2, -.42+.43*(q % 2), -.02+.43*(q % 2), .02+.30*(q//2), .30+.30*(q//2), .02+.14*(q//2), .10) for q in range(4)]; 
def chevalet_l(x, y):   # la table de livres devant la librairie : une caisse pleine, deux rangs, quelques volumes à plat
    lz(x-.30, x+.30, y-.80, y+.80, .10, .72, 'bdx', .012); lz(x-.34, x+.34, y-.84, y+.84, .70, .76, 'bd2', .01); lz(x-.26, x+.26, y-.76, y+.76, 0, .10, 'no', .008)
    with G.at(x, y, .76, rz=-pi/2): [livres(-.76, .76, -.27+.18*q, 0, .24, .15) for q in range(3)]
def murs2():
    boutiques_j(OU2, 1, XA, Z2, HB2); boutiques_j(ES2, -1, XB, Z2, HB2); rideaux_fer()
    for s, x in ((1, XA), (-1, XB)):
        with au_mur(s, x, YC1, YL): entresol(YL-YC1, Z2+HB2, ZT2)
        with G.at(x, 0, 0, rz=s*pi/2): a, b = (YC1, YL) if s > 0 else (-YL, -YC1); bande(a, b, [(0, ZT2-.22), (.05, ZT2-.20), (.06, ZT2-.12), (.14, ZT2-.06), (.15, ZT2+.02), (0, ZT2+.03)], 'cr2')
    for i, y in enumerate(np.arange(75.6, 115, 6.8)): lanterne_j(-1 if i % 2 else 1, XB-.08 if i % 2 else XA+.08, y, Z2+4.35)
    for y, s, t, m, lt in ((81.3, 1, 'CARTES|POSTALES', 'ble', 'or3'), (90.8, 1, 'AFFICHES', 'no', 'or1'), (102.5, 1, 'PHOTO', 'gr', 'bla'), (78., -1, 'LIBRAIRIE', 'bdx', 'or3'), (108., -1, 'LIVRES|GRAVURES', 'bdx', 'or3')):
        with G.at(XA if s > 0 else XB, y, Z2, rz=s*pi/2): drapeau(t, m, lt, 2.5, .56, .32)
def rue_gb():   # la rue de la Grange-Batelière et, en face, le passage Verdeau
    n = 'b_inR'; G.objet(N(n)); c = (XA+XB)/2; LAMPES[n] = [(c-6, 133., 6.), (c+6, 133., 6.)]; plat(c-14, c+14, 128., 130.2, Z2, 'mbg', p=2.); [plat(p, q, 125.5, 128., Z2-.004, 'mbg', p=2.) for p, q in ((c-14, min(XA, XB)-.02), (max(XA, XB)+.02, c+14))]; plat(c-14, c+14, 130.2, 136.2, Z2-.14, 'gr', p=2.); plat(c-14, c+14, 136.2, 138.4, Z2, 'mbg', p=2.); [lz(c-14, c+14, y-.08, y+.08, Z2-.14, Z2+.01, 'mbl', .01) for y in (130.2, 136.2)]
    with G.at(c, 138.4, 0):
        facade_l(-14, -2.4, Z2, 4, ('vt', 'bdx', 'ble')); facade_l(2.4, 14, Z2, 4, ('ocr', 'gr', 'bdx')); pan(-2.4, 2.4, Z2+4.4, Z2+16.3, 0, 'crm', 2.); [lz(x-.55, x+.55, -.03, .02, Z2+4.9+3.1*e, Z2+7.1+3.1*e, 'vf2', .003) for x in (-1.1, 1.1) for e in range(3)]
        T = np.linspace(0, pi, F3(17, 11, 7)); [lz(s*1.95-.45, s*1.95+.45, -.15, .1, Z2, Z2+3.0, 'cr2', .02) for s in S2]; nappe([[(r*math.cos(t), -.15, Z2+2.6+r*.9*math.sin(t)) for t in T] for r in (1.5, 2.4)], 'cr2', vers=(0, -1, 0), L=9); pan(-2.4, 2.4, Z2+3.9, Z2+4.8, -.12, 'cr2'); lettres('PASSAGE VERDEAU', 0, -.14, Z2+4.25, .30, .03, 'no', 'LiberationSerif-Bold.ttf', 1.1, 9)
        plat(-1.5, 1.5, 0, 12, Z2+.01, 'sm'); [flanc(s*1.5, 0, 12, Z2, Z2+3.6, ('vt', 'bdx')[s > 0], -s, 2.) for s in S2]; pan(-1.5, 1.5, Z2, Z2+4, 12, 'pap2'); [lz(*sorted((s*1.5, s*1.42)), .5+q*2.8, 2.7+q*2.8, Z2+.7, Z2+2.7, 'lampe', .01) for s in S2 for q in range(4)]; LAMPES[n].append((c, 142., 1.2))
def suite2():
    n = 'b_inK'; G.objet(N(n)); LAMPES[n] = [(-10.25, y, 5.4, 3., 1.) for y in np.arange(70., 116, 3.4)]+[(-10.25, 128.4, 1.2, 1.4, .7)]; [G.objet(N(q)) for q in ('v_gl', 'v_glo', 'v_ciel', n)]; sol2(); rampe(); coude(); murs2(); verriere2(YC0, YL); fin2(); mobilier2(); rue_gb()
if __name__ == '__main__' and os.path.basename(sys.argv[0]) == 'jouffroy2.py': finir('jouffroy2', suite2)

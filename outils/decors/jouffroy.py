# Le passage Jouffroy vers 1990, la grande galerie : le sol de marbre, les devantures de bois et leurs étalages, l'entresol, la verrière en ogive, le musée Grévin, l'hôtel Chopin et son hall
#   python jouffroy.py <dossier> [échantillons] [leger|compte]     Repère : x du jeu, y = -z du jeu, le sol à 0 ; une devanture se dessine de 0 à L, face à -y
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cave.py').read().split("\ndef salle_c():")[0])
def _lire(f, a, b): t = open(ICI+'/'+f).read(); i = t.index('\ndef '+a)+1; exec(compile('\n'*t[:i].count('\n')+t[i:t.index(b, i)], ICI+'/'+f, 'exec'), globals())
_lire('hauteville.py', 'lettres(', '# ----'); _lire('hauteville.py', 'lathe_y0(', 'def balus'); _lire('notredame_meubles.py', 'sans(', '# ----'); _lire('haussmann.py', 'acanthe(', 'def console'); feuille = sculpt.feuille
FT = '/usr/share/fonts/truetype/liberation/'; import statues; from statues import modele, pose
TEX = (('veine', 1.1, 'ac ac2 ac3 chn ch2 cui cu2 par pa2 pa3 ocr oc2 acr ac4 ac5'), ('peint', 1.3, 'vt vt2 bdx bd2 ble bl2 no no2 gs gs2 tq tq2 gr gr2'), ('damas', 1.5, 'papc papb papr papv'), ('cuirj', .24, 'cvs cv2 tps vlr vl2 sa1 sa2 sa3'))   # (ce que chaque teinte recouvre)
for n, c, k in (('sm', '#ffffff', dict(tex='marbre_d', ech=1.8)), ('es', '#ffffff', dict(tex='estampes', ech=1.)), ('mbl', '#e4dfd2', dict(tex='granito', ech=.5)), ('mbn', '#2c2b2e', dict(tex='granito', ech=1.4)), ('mbr', '#7d3f36', dict(tex='granito', ech=1.4)), ('mbv', '#3d5246', dict(tex='granito', ech=1.4)), ('mbg', '#8f8c86', dict(tex='granito', ech=.8)),
    ('crm', '#ebdfc4', dict(tex='platre', ech=2.)), ('cr2', '#f6eedb', dict(tex='platre', ech=2.)), ('cr3', '#d9caa8', dict(tex='platre', ech=2.)), ('plf', '#f1ead9', dict(tex='platre', ech=2.)), ('par', '#a56c3e', {}), ('pa2', '#925c34', {}), ('pa3', '#b37a49', {}),
    ('ac', '#743c22', {}), ('ac2', '#8a4a2a', {}), ('ac3', '#532a18', {}), ('vt', '#24402f', {}), ('vt2', '#335641', {}), ('bdx', '#5c1a22', {}), ('bd2', '#7a2630', {}), ('ble', '#22384f', {}), ('bl2', '#33506d', {}), ('chn', '#bd8a4e', {}), ('ch2', '#c0935a', {}), ('no', '#1c1c1f', {}), ('no2', '#2d2d32', {}), ('gs', '#7d8570', {}), ('gs2', '#949c86', {}), ('tq', '#2f8ea3', {}), ('tq2', '#47a9bd', {}), ('gr', '#5d646c', {}), ('gr2', '#747c85', {}), ('ocr', '#b98a3e', {}), ('oc2', '#d2a654', {}),
    ('or1', '#d9ab4a', {}), ('or2', '#a87a2a', {}), ('or3', '#f0cf7c', {}), ('lai', '#c99a3c', dict(metal=.7, rough=.3)), ('fer', '#26282c', {}), ('fe2', '#3a3e44', {}), ('acr', '#8d1a1c', {}), ('ac4', '#a62a26', {}), ('ac5', '#6c1214', {}), ('vlr', '#a01420', {}), ('vl2', '#7c0e18', {}), ('vfe', '#3a4b55', {}), ('vf2', '#2f414c', {}), ('voi', '#f3ecdc', {}), ('bla', '#f6f3ea', {}), ('ivo', '#e9dfc4', {}), ('papc', '#e9d8ae', {}), ('pap2', '#dcc794', {}), ('papb', '#c9d3cf', {}), ('papr', '#a8453c', {}), ('papv', '#6d8467', {}), ('mir', '#b9c6c8', dict(metal=.6, rough=.1)), ('arg', '#c0c4c8', {}), ('arf', '#83898f', {}), ('lampe', '#ffe9b8', {}), ('cui', '#6b4226', {}), ('cu2', '#8f5c34', {}), ('cu3', '#3b241a', {}), ('cvs', '#1f3a2c', {}), ('cv2', '#2c4f3d', {}), ('tps', '#a5262c', {}), ('tpc', '#eadcc0', {}), ('tpv', '#2f5a3c', {}), ('pea', '#e6b794', {}), ('chv', '#6a4224', {}), ('chb', '#d8b05e', {}), ('pel', '#a5713e', {}), ('pe2', '#c79a62', {}), ('ros', '#e08ea0', {}), ('mau', '#8a6aa8', {}), ('vrt', '#4f8a4a', {}), ('vrc', '#8fb05a', {}), ('jau', '#efc23a', {}), ('org', '#dd7a2c', {}), ('rou', '#c22f2a', {}), ('cie', '#7fb2d6', {}), ('bln', '#2c5aa0', {}), ('nui', '#1b2446', {}), ('ame', '#7a52a8', {}), ('am2', '#b08ad0', {}), ('qua', '#dfe6ea', {}), ('mala', '#1f7a56', {}), ('pyr', '#c8a94e', {}), ('sa1', '#80502c', {}), ('sa2', '#b0764a', {}), ('sa3', '#432a1c', {}), ('cho', '#3c1f12', {}), ('gan', '#7a4526', {}), ('cre', '#f4e3c0', {}), ('fra', '#cf3440', {}), ('bts', '#2f5f3a', {}), ('btb', '#7a3a1c', {}), ('btc', '#cfd8d2', {}), ('trn', '#b8623c', {}), ('trf', '#8c4526', {})): k = k or next((dict(tex=t, ech=e) for t, e, l in TEX if n in l.split()), {}); mat(n, c, **k)
for i, c in enumerate(('#7a2a24', '#2f4a6a', '#3f5e42', '#c9a45a', '#5a3a5e', '#8a5a34', '#d8cbb0', '#23262c', '#a8562c', '#4d6d78')): mat(f'l{i}', c)
FR = [None]; SB = 'LiberationSans-Bold.ttf'; SI = 'LiberationSerif-BoldItalic.ttf'; RJ = np.random.default_rng(11); rj = lambda a, b: RJ.uniform(a, b); PLEIN = lambda: not (LOIN or MOB)
def bande(x0, x1, prof, m):   # une moulure horizontale : prof = [(saillie, z)] de bas en haut ; coupée tous les mètres, l'ombre s'y accroche
    nappe([[(x, -s, z) for x in np.linspace(x0, x1, max(2, int((x1-x0)/(1.1 if not LOIN else 4))+1))] for s, z in prof], m, vers=(0, -1, 0), L=9)
    for x, v in ((x0, -1), (x1, 1)): LOIN or G.add([(x, -s, z) for s, z in prof], [np.arange(len(prof))[::v][None]], m, L=9)
ARR = False   # au fond des boutiques, derrière deux vitres : les mêmes objets, moins de facettes
F3 = lambda a, b, c: c if LOIN else b if (MOB or ARR) else a
def bt(x0, x1, y0, y1, z0, z1, m, b=0): brut(x0, x1, y0, y1, z0, z1, m)   # une petite pièce sans arrondi
def monde(x, y, z):
    P = np.array([[x, y, z]], float)
    for M_, t in reversed(G.st): P = P@M_.T+t
    return tuple(P[0])
def lampe_ici(x, y, z): LAMPES.setdefault(G.cur, []).append(monde(x, y, z))
def dans(nom, f): o = G.cur; G.objet(N(nom)); f(); G.cur = o
def glace(x0, x1, z0, z1, y=-.01): dans('v_gl', lambda: nappe([[(x, y, z) for x in (x0, x1)] for z in (z0, z1)], 'mir', vers=(0, -1, 0), L=9))
def globe(x, y, z, r): dans('v_glo', lambda: boule(x, y, z, r, 'lampe', nu=F3(14, 9, 7), nv=F3(9, 6, 5)))
def pan(x0, x1, z0, z1, y, m, p=.6, vers=(0, -1, 0)): nappe([[(x, y, z) for x in np.linspace(x0, x1, max(2, int(abs(x1-x0)/p)+1))] for z in np.linspace(z0, z1, max(2, int(abs(z1-z0)/p)+1))], m, vers=vers, L=9)
def flanc(x, y0, y1, z0, z1, m, v, p=.6): nappe([[(x, y, z) for y in np.linspace(y0, y1, max(2, int(abs(y1-y0)/p)+1))] for z in np.linspace(z0, z1, max(2, int(abs(z1-z0)/p)+1))], m, vers=(v, 0, 0), L=9)
def plat(x0, x1, y0, y1, z, m, v=1, p=.6): nappe([[(x, y, z) for x in np.linspace(x0, x1, max(2, int(abs(x1-x0)/p)+1))] for y in np.linspace(y0, y1, max(2, int(abs(y1-y0)/p)+1))], m, vers=(0, 0, v), L=9)
CASE = lambda k, i: (i % 8*256, i//8*384, 256, 384) if k == 'aff' else (i % 8*256+10, 768+i//8*192+10, 236, 172) if k == 'pho' else (i % 8*256, 1536, 256, 256) if k == 'bd' else (i*256, 1792, 256, 256)
def image(k, i, x0, x1, z0, z1, y=0., inc=0.):   # une image de notre planche, face à -y (inc : le pied avancé)
    a, b, w, h = CASE(k, i); u = lambda t: (a+1+(w-2)*t)/2048; v = lambda t: 1-(b+h-1-(h-2)*t)/2048
    nappe([[(x, y-inc*(1-t), z0+(z1-z0)*t) for x in (x0, x1)] for t in (0, 1)], 'es', uv=[[(u(s), v(t)) for s in (0, 1)] for t in (0, 1)], vers=(0, -1, 0), L=9)
def cadre(x0, x1, z0, z1, m='or1', y=0., e=.03, l=.035): 
    with G.at(0, y, 0): profil([(x0-l, z0-l), (x1+l, z0-l), (x1+l, z1+l), (x0-l, z1+l)], [(0, 0), (0, e), (l*.5, e*1.25), (l, e*.4), (l, 0)] if not LOIN else [(0, 0), (0, e), (l, 0)], m, L=9)
def tableau(k, i, cx, cz, w, h, m='or1', y=-.005, pp=0): pp and pan(cx-w/2-pp, cx+w/2+pp, cz-h/2-pp, cz+h/2+pp, y, 'bla', 9); image(k, i, cx-w/2, cx+w/2, cz-h/2, cz+h/2, y-.004); cadre(cx-w/2-pp, cx+w/2+pp, cz-h/2-pp, cz+h/2+pp, m, y+.006)
def tour_x(x, y, z, prof, m, n): lathe(x, y, z, prof, m, n, L=9)
# ================================================================== les objets des étalages
def livres(x0, x1, y, z, h=.25, prof=.17):   # une rangée de livres
    u = x0+.005
    while u < x1-.02:
        e = min(RJ.uniform(.022, .052)*F3(1, 2., 5), x1-u); q = h*RJ.uniform(.72, .98)
        if RJ.random() > .04: brut(u, u+e-.003, y, y+prof*RJ.uniform(.8, 1), z, z+q, f'l{RJ.integers(10)}')
        u += e
def livre_p(x, y, z, k, w=.17, h=.24, bd=False):   # un livre debout sur son lutrin, la couverture vers la rue
    with G.at(x, y, z, rx=-.28): lz(-w/2, w/2, 0, .018, 0, h, f'l{k % 10}', .003); image('bd' if bd else 'pho', (k*3) % (8 if bd else 32), -w/2+.012, w/2-.012, (.012 if bd else h*.30), h-.03, -.002) if not LOIN else 0
def bouteille(x, y, z, h, m, m2='bla'): tour_x(x, y, z, [(h*.13, 0), (h*.13, h*.58), (h*.045, h*.76), (h*.045, h), (0, h)], m, F3(9, 6, 5)); LOIN or tour_x(x, y, z+h*.2, [(h*.133, 0), (h*.133, h*.28)], m2, F3(9, 6, 5))
def pierre(x, y, z, r, m, m2):   # un amas de cristaux sur sa gangue
    boule(x, y, z+r*.25, r*.8, 'mbg', (1.1, .9, .5), 7, 4)
    for q in range(F3(9, 5, 3)): a = q*2.4; t = .15+.6*(q % 4)/4; d = np.array([math.cos(a)*t, math.sin(a)*t, 1.]); d /= np.linalg.norm(d); p = np.array([x+math.cos(a)*r*.45*t, y+math.sin(a)*r*.4*t, z+r*.25]); l = r*rj(.7, 1.5); tube([p, p+d*l*.8, p+d*l], [r*.17, r*.17, .001], (m, m2)[q % 2], 6, L=9)
def buste(x, y, z, k):   # le buste de velours et son collier
    tour_x(x, y, z, [(.05, 0), (.05, .01), (.02, .03), (.05, .06), (.075, .12), (.07, .18), (.032, .23), (.030, .27), (0, .275)], 'no2' if k % 2 else 'bdx', F3(12, 8, 6)); m = ('or1', 'mala', 'qua', 'ame')[k % 4]; LOIN or [boule(x+.062*math.sin(a), y-.058*math.cos(a)-.008, z+.165-.05*math.cos(a)+.03, .009, m, nu=6, nv=4) for a in np.linspace(-1.9, 1.9, F3(13, 9, 5))]
def ours(x, y, z, h, m='pel', m2='pe2'):   # l'ours en peluche, assis
    f = lambda *a, **k: boule(*a, nu=F3(9, 6, 5), nv=F3(6, 4, 3), **k); f(x, y, z+h*.34, h*.24, m, s=(1, .85, 1.2)); f(x, y-h*.02, z+h*.76, h*.2, m); f(x, y-h*.18, z+h*.71, h*.085, m2)
    for s in S2: f(x+s*h*.16, y, z+h*.93, h*.07, m); f(x+s*h*.27, y-h*.08, z+h*.42, h*.085, m, s=(1, 1.2, 1.6)); f(x+s*h*.17, y-h*.26, z+h*.10, h*.10, m, s=(1, 1.7, 1)); LOIN or boule(x+s*h*.07, y-h*.185, z+h*.80, h*.02, 'no', nu=5, nv=3)
    LOIN or boule(x, y-h*.262, z+h*.735, h*.026, 'no', nu=6, nv=4)
def poupee(x, y, z, h, k):   # une poupée ancienne : robe, col, chapeau de paille
    m = ('ros', 'cie', 'bla', 'tps', 'mau')[k % 5]; tour_x(x, y, z, [(h*.26, 0), (h*.24, h*.12), (h*.09, h*.52), (h*.11, h*.66), (h*.04, h*.74)], m, F3(14, 9, 6)); boule(x, y, z+h*.84, h*.105, 'pea', nu=F3(10, 7, 5), nv=F3(7, 5, 3)); boule(x, y+h*.03, z+h*.87, h*.12, ('chv', 'chb', 'cho')[k % 3], (1, .9, 1), F3(10, 7, 5), F3(7, 4, 3))
    if not LOIN: tour_x(x, y+h*.02, z+h*.90, [(h*.2, 0), (h*.11, h*.02), (h*.09, h*.10), (0, h*.11)], ('paille_' if False else 'cre', m)[k % 2], F3(14, 9, 6)); [boule(x+s*h*.04, y-h*.10, z+h*.85, h*.014, 'nui', nu=5, nv=3) for s in S2]; [tube([(x+s*h*.10, y, z+h*.64), (x+s*h*.20, y-h*.06, z+h*.48)], h*.032, m, 6, L=9) for s in S2]; lathe(x, y, z+h*.10, [(h*.252, 0), (h*.262, h*.02), (h*.245, h*.035)], 'bla', F3(14, 9, 6), L=9, ferme=False)
def maison_p(x, y, z, w, h, k):   # la maison de poupée, ouverte : trois étages, les petites pièces meublées
    d = .24; m = ('ros', 'papb', 'cre')[k % 3]; mt = ('ac', 'gr', 'trf')[k % 3]; [lz(x+s*w/2-.012, x+s*w/2+.012, y, y+d, z, z+h, m, .003) for s in S2]; pan(x-w/2, x+w/2, z, z+h, y+d-.006, 'pap2', 9); lz(x-w/2-.03, x+w/2+.03, y-.03, y+d+.01, z-.03, z, 'ac', .004)
    for q in range(1, 4): lz(x-w/2, x+w/2, y, y+d, z+h*q/3-.008, z+h*q/3, 'chn', .002)
    lz(x-.008, x+.008, y, y+d, z, z+h, m, .002)
    G.add([(x+s*(w/2+.05), yy, z+h) for s in S2 for yy in (y-.04, y+d+.02)]+[(x+s*w*.16, yy, z+h+w*.36) for s in S2 for yy in (y-.0, y+d-.02)], [np.array(q)[None] for q in ((0, 4, 6, 2), (1, 3, 7, 5), (0, 1, 5, 4), (2, 6, 7, 3), (4, 5, 7, 6))], mt, L=9, dehors=True)
    if LOIN: return
    for s in S2: lz(x+s*w*.3-.02, x+s*w*.3+.02, y+.05, y+.09, z+h+w*.1, z+h+w*.45, 'trn', .003); 
    lz(x-.05, x+.05, y-.045, y-.0, z+h+w*.06, z+h+w*.24, 'bla', .004); pan(x-.035, x+.035, z+h+w*.08, z+h+w*.21, y-.047, 'vf2', 9)
    for q in range(3):
        for s in S2:
            cx, zz = x+s*w*.25, z+h*q/3+.002; pan(cx-w*.22, cx+w*.22, zz, zz+h/3-.012, y+d-.009, ('papr', 'papv', 'papb', 'pap2', 'ros', 'cie')[(q*2+(s > 0)+k) % 6], 9)
            j = (q*2+(s > 0)+k) % 4
            if j == 0: lz(cx-.05, cx+.05, y+.10, y+.20, zz, zz+.035, 'bla', .004); lz(cx-.05, cx+.05, y+.10, y+.115, zz, zz+.06, 'ac', .003); lz(cx-.045, cx+.045, y+.115, y+.17, zz+.03, zz+.042, 'tps', .004)
            elif j == 1: tour_x(cx, y+.12, zz, [(.02, 0), (.006, .01), (.006, .045), (.04, .05), (.04, .055)], 'ac', 10); [bt(cx+t*.055-.012, cx+t*.055+.012, y+.108, y+.132, zz, zz+.035, 'cu2', .002) for t in S2]
            elif j == 2: lz(cx-.045, cx+.045, y+.19, y+.23, zz, zz+.075, 'ac2', .003); [bt(cx+t*.022-.017, cx+t*.022+.017, y+.186, y+.191, zz+.008, zz+.066, 'cu2', .002) for t in S2]
            else: lz(cx-.04, cx+.04, y+.17, y+.22, zz, zz+.03, 'bl2', .006); lz(cx-.04, cx+.04, y+.205, y+.22, zz+.02, zz+.06, 'bl2', .005)
            boule(cx, y+.13, zz+h/3-.035, .009, 'lampe', nu=6, nv=4)
def cheval(x, y, z, h, m='bla', rz=0):   # le cheval à bascule
    with G.at(x, y, z, rz=rz, sc=h):
        f = lambda *a, **k: boule(*a, nu=F3(12, 8, 5), nv=F3(8, 5, 3), **k); f(0, 0, .56, .17, m, s=(1.75, .85, .9)); lisr([(-.22, 0, .60), (-.36, 0, .78), (-.42, 0, .90)], [.12, .085, .07], m, F3(9, 6, 5), 4); lisr([(-.40, 0, .93), (-.50, 0, .87), (-.58, 0, .80)], [.075, .06, .045], m, F3(9, 6, 5), 4)
        for sx in S2:
            for sy in S2: lisr([(sx*.20, sy*.08, .50), (sx*.27, sy*.09, .30), (sx*.36, sy*.10, .10)], [.055, .035, .032], m, F3(7, 5, 4), 3)
        for sy in S2: lisr([(-.56, sy*.10, .10), (-.36, sy*.10, .055), (0, sy*.10, .03), (.36, sy*.10, .055), (.56, sy*.10, .10)], .022, 'rou', 6, 4)
        lz(-.10, .12, -.15, .15, .66, .72, 'rou', .02); lisr([(.29, 0, .62), (.40, 0, .56), (.42, 0, .36)], [.03, .045, .01], 'cho', 6, 3); LOIN or [feuille((-.27-.05*q, 0, .72+.06*q), (.6, 0, -.6), .14, .05, 'cho') for q in range(4)]; LOIN or [tube([(-.04, s*.15, .68), (-.04, s*.16, .44)], .008, 'cui', 4, L=9) for s in S2]; lisr([(-.50, -.05, .88), (-.30, -.10, .76), (-.12, -.06, .74)], .008, 'cui', 5, 4)
def loco(x, y, z, k=1.):   # le petit train : la locomotive, le tender, deux wagons, la voie
    with G.at(x, y, z, sc=k):
        lz(-.55, .55, -.05, .05, 0, .008, 'mbg', .002); [tube([(-.55, s*.028, .012), (.55, s*.028, .012)], .004, 'arg', 4, L=9) for s in S2]
        with G.at(-.36, 0, .065, ry=pi/2): lathe(0, 0, -.09, [(.034, 0), (.034, .18), (0, .18)], 'vt', F3(12, 8, 6), L=9)
        lz(-.27, -.19, -.038, .038, .03, .135, 'vt2', .004); lz(-.285, -.175, -.044, .044, .135, .143, 'no', .003); tour_x(-.42, 0, .09, [(.011, 0), (.011, .035), (.016, .05)], 'no', 8); boule(-.35, 0, .10, .013, 'lai', nu=7, nv=4); lz(-.46, -.18, -.03, .03, .025, .04, 'rou', .003)
        for q, (a, m) in enumerate(((-.14, 'vt'), (.10, 'bdx'), (.36, 'bln'))): w = .06 if q == 0 else .11; lz(a-w, a+w, -.036, .036, .03, .075 if q == 0 else .115, m, .004); q and lz(a-w, a+w, -.040, .040, .115, .125, 'arf', .004); q and not LOIN and [pan(a+d-.012, a+d+.012, .07, .098, -.0375, 'lampe', 9) for d in (-.08, -.04, 0, .04, .08)]
        LOIN or [lathe_y0(a, s*.036+.004, .026, [(.017, 0), (.017, .008), (0, .008)], 'no2') for a in (-.43, -.38, -.33, -.24, -.17, -.11, .03, .06, .14, .17, .29, .32, .40, .43) for s in (-1,)]
def ballon_(x, y, z, r, a='rou', b='bla'): boule(x, y, z+r, r, a, nu=12, nv=8); LOIN or lathe(x, y, z+r*.86, [(r*.998, 0), (r*1.012, r*.14), (r*.998, r*.28)], b, 14, L=9, ferme=False)
def canne(x, y, z, k, h=.92):   # une canne à pommeau : argent, ivoire, tête d'animal
    m = ('ac3', 'no', 'cui', 'chn', 'ac2')[k % 5]; p = ('arg', 'or1', 'ivo', 'lai')[k % 4]; tube([(x, y, z), (x, y, z+h*.93)], [.007, .010], m, 6, L=9); tour_x(x, y, z+h*.84, [(.012, 0), (.012, .02)], 'or1', 7); t = k % 4
    if t == 0: boule(x, y, z+h*.95, .021, p, nu=8, nv=6)
    elif t == 1: lisr([(x, y, z+h*.92), (x, y, z+h), (x+.045, y, z+h*1.04), (x+.085, y, z+h), (x+.088, y, z+h*.95)], .011, m, 6, 3)
    elif t == 2: lisr([(x-.02, y, z+h*.95), (x+.03, y, z+h*.965), (x+.075, y, z+h*.94)], [.013, .013, .006], p, 6, 3)
    else: boule(x, y, z+h*.96, .022, p, (1, 1, 1.2), 8, 6); boule(x+.022, y, z+h*.955, .011, p, (1.6, .8, .8), 6, 4); [boule(x-.004, y+s*.013, z+h*.99, .007, p, nu=4, nv=3) for s in S2]
def parapluie_(x, y, z, k): m = ('no', 'bdx', 'ble', 'vt', 'mau')[k % 5]; lathe(x, y, z+.06, [(.004, 0), (.022, .12), (.034, .50), (.020, .60), (.008, .62)], m, F3(8, 6, 5), L=9); tube([(x, y, z), (x, y, z+.80)], .006, 'fer', 5, L=9); lisr([(x, y, z+.76), (x, y, z+.86), (x+.035, y, z+.90), (x+.07, y, z+.86)], .010, 'chn', 6, 3)
def ombrelle(x, y, z, r, m, rx=-1.1):   # une ombrelle ouverte
    with G.at(x, y, z, rx=rx): n = 10; [nappe([[(r*t*math.cos(a), r*t*math.sin(a), r*.42*(1-t*t)+.02*r*(1-abs(2*w-1))*-t) for a, w in ((q*2*pi/n, 0), ((q+.5)*2*pi/n, .5), ((q+1)*2*pi/n, 1))] for t in (.02, .4, .75, 1)], (m, 'bla')[q % 2] if m != 'no' else m, L=9, double=False) for q in range(n)]; [nappe([[(r*t*math.cos(a), r*t*math.sin(a), r*.42*(1-t*t)-.006) for a in np.linspace(0, 2*pi, 11)][::-1] for t in (.02, .5, 1)], m, L=9)]; tube([(0, 0, r*.5), (0, 0, -r*.95)], .009, 'chn', 6, L=9)
def chapeau(x, y, z, k, r=.15):   # le feutre, le canotier, le melon, le haut-de-forme, la cloche ; sur son champignon
    t = k % 5; m = ('gan', 'cre', 'fer', 'fe2', 'mau', 'arf', 'pe2', 'nui')[(k*3) % 8]; m = 'cre' if t == 1 else 'fer' if t in (2, 3) else m; n = F3(18, 11, 7); tour_x(x, y, z, [(.07, 0), (.07, .01), (.015, .02), (.012, .16), (.05, .18)], 'chn', 8); z += .16
    P = {0: [(r*1.05, .015), (r*1.02, 0), (r*.62, .012), (r*.60, .06), (r*.52, .115), (r*.30, .105), (0, .10)], 1: [(r, 0), (r, .012), (r*.60, .014), (r*.60, .085), (0, .088)], 2: [(r*.95, .022), (r*.9, 0), (r*.62, .012), (r*.60, .06), (r*.45, .11), (0, .13)], 3: [(r*.95, .02), (r*.9, 0), (r*.56, .012), (r*.53, .10), (r*.60, .19), (0, .195)], 4: [(r*.80, 0), (r*.62, .035), (r*.60, .08), (r*.42, .13), (0, .145)]}[t]; lathe(x, y, z, P, m, n, L=9); LOIN or lathe(x, y, z+.016, [(r*.626, 0), (r*.622, .032)], ('fe2', 'rou', 'or2', 'arf', 'cre')[t], n, L=9, ferme=False); t == 4 and not LOIN and boule(x+r*.5, y-r*.35, z+.05, .028, 'ros', nu=7, nv=5)
def montre(x, z, r, k, y=0., m='ac'):   # une horloge murale : son cadran émaillé, ses aiguilles
    if k % 3 == 1: lz(x-r*1.2, x+r*1.2, y-.10, y, z-r*3.6, z+r*1.3, m, .012); lz(x-r*1.35, x+r*1.35, y-.12, y, z+r*1.3, z+r*1.5, m, .01); pan(x-r*.8, x+r*.8, z-r*3.3, z-r*1.25, y-.101, 'no2', 9); LOIN or (tube([(x, y-.106, z-r*1.2), (x+.02, y-.106, z-r*2.6)], .005, 'lai', 4, L=9), lathe_y0(x+.02, y-.102, z-r*2.7, [(r*.42, 0), (r*.42, .012), (0, .014)], 'lai')); G.add([(x-r*1.3, y-.09, z+r*1.5), (x+r*1.3, y-.09, z+r*1.5), (x, y-.09, z+r*2.3)], [np.array([[0, 1, 2]])], m, L=9, dehors=False)
    d = .10 if k % 3 == 1 else .03; a, b, w, h = CASE('q', 1); n = F3(24, 14, 9); T = np.linspace(0, 2*pi, n+1)[:-1]; lathe_y0(x, y-d+.02, z, [(r*1.16, 0), (r*1.18, .03), (r*1.05, .05), (r, .035)], ('lai', 'or1', 'no2')[k % 3]); G.add([(x+r*math.cos(t), y-d-.021, z+r*math.sin(t)) for t in T], [np.arange(n)[None]], 'es', uv=[((a+128+126*math.cos(t))/2048, 1-(b+128-126*math.sin(t))/2048) for t in T], L=9, dehors=False)
    if LOIN: return
    for an, l, e in ((RJ.uniform(0, 6.2), .55, .035), (RJ.uniform(0, 6.2), .82, .022)): u = np.array([math.sin(an), math.cos(an)]); v = np.array([u[1], -u[0]]); G.add([(x+r*q[0], y-d-.026, z+r*q[1]) for q in (u*-.12-v*e, u*l*.7-v*e, u*l, u*l*.7+v*e, u*-.12+v*e)], [np.arange(5)[None], np.arange(5)[::-1][None]], 'no', L=9)
def pendule(x, y, z, h, k):   # la pendule de cheminée, bronze doré et marbre
    lz(x-h*.38, x+h*.38, y-h*.14, y+h*.14, z, z+h*.16, ('mbn', 'mbr', 'mbl')[k % 3], .008); lz(x-h*.22, x+h*.22, y-h*.11, y+h*.11, z+h*.16, z+h*.62, 'or1', .012); boule(x, y, z+h*.78, h*.10, 'or1', (1, 1, 1.4), 8, 6); [boule(x+s*h*.30, y, z+h*.24, h*.08, 'or1', (.8, .8, 1.5), 7, 5) for s in S2]; montre(x, z+h*.42, h*.14, 2, y-h*.11)
def patisserie(x, y, z, k):
    t = k % 6; n = F3(10, 7, 5)
    if t == 0: tour_x(x, y, z, [(.036, 0), (.042, .018), (.036, .022), (0, .022)], 'pe2', n); LOIN or [boule(x+.022*math.cos(a), y+.022*math.sin(a), z+.030, .012, 'fra', nu=4, nv=3) for a in np.arange(5)*1.257]
    elif t == 1: lisr([(x-.05, y, z+.018), (x, y, z+.022), (x+.05, y, z+.018)], [.016, .020, .016], 'pe2', 6, 2); lz(x-.045, x+.045, y-.012, y+.012, z+.034, z+.043, 'cho', .004)
    elif t == 2: [lz(x-.042, x+.042, y-.026, y+.026, z+.013*q, z+.013*q+.011, ('pe2', 'cre')[q % 2], .002) for q in range(4)]
    elif t == 3: boule(x, y, z+.022, .032, 'gan', (1, 1, .75), n, 5); boule(x, y, z+.052, .021, 'gan', nu=n, nv=4); tour_x(x, y, z+.036, [(.024, 0), (.020, .006)], 'cre', n)
    elif t == 4: tour_x(x, y, z, [(.034, 0), (.034, .032), (.030, .036), (0, .036)], 'cho', n); boule(x, y, z+.044, .010, 'fra', nu=6, nv=4)
    else: boule(x, y, z+.026, .034, 'cre', (1, 1, .9), n, 6); boule(x, y, z+.060, .010, 'cho', nu=5, nv=3)
def bocal_(x, y, z, k, h=.2): m = ('fra', 'jau', 'vrc', 'org', 'ros', 'gan', 'bla', 'mau')[k % 8]; r = h*.33; tour_x(x, y, z, [(r, 0), (r*1.04, h*.05), (r*1.04, h*.72), (r*.75, h*.82), (r*.78, h*.84)], m, F3(12, 8, 6)); tour_x(x, y, z+h*.84, [(r*.82, 0), (r*.84, h*.06), (r*.2, h*.11), (r*.22, h*.2), (0, h*.22)], 'lai' if k % 2 else 'btc', F3(12, 8, 6)); LOIN or ARR or [boule(x+r*1.02*math.cos(a), y+r*1.02*math.sin(a), z+h*(.16+.15*(q % 4)), r*.2, m if q % 3 else 'bla', nu=5, nv=3) for q, a in enumerate(np.arange(10)*2.4)]
def sac(x, y, z, k, w=.3):   # un sac de cuir, son rabat, son anse
    m, m2 = (('sa1', 'sa3'), ('sa2', 'sa1'), ('sa3', 'sa1'), ('tps', 'sa3'), ('cvs', 'cv2'))[k % 5]; h = w*(.62+.12*(k % 3)); G.add([(x+s*w*(.5 if zz == 0 else .42), y+t*(.07 if zz == 0 else .035), z+zz*h) for zz in (0, 1) for s in S2 for t in S2], [np.array(q)[None] for q in ((0, 2, 6, 4), (1, 3, 7, 5), (0, 1, 5, 4), (2, 3, 7, 6), (4, 5, 7, 6), (0, 1, 3, 2))], m, L=9, dehors=True, ang=20); lz(x-w*.43, x+w*.43, y-.068, y-.040, z+h*.42, z+h*1.0, m2, .008); lz(x-.018, x+.018, y-.078, y-.066, z+h*.42, z+h*.55, 'lai', .003); lisr([(x-w*.26, y, z+h*.98), (x-w*.20, y, z+h*1.45), (x+w*.20, y, z+h*1.45), (x+w*.26, y, z+h*.98)], .010, m2, 5, 4)
def pelotes(x0, x1, y, z, n=None):   # des pelotes de laine rangées par couleur
    r = .052; [boule(x, y, z+r*.9, r, ('rou', 'org', 'jau', 'vrc', 'vrt', 'cie', 'bln', 'mau', 'ros', 'bla')[int((x-x0)/(x1-x0)*9.99)], (1, .9, .9), F3(8, 6, 4), F3(5, 4, 3)) for x in np.arange(x0+r, x1-r*.5, r*2.02*(2 if LOIN else 1))]
def tambour(x, z, r, k, y=0.):   # le tambour à broder et son ouvrage
    lathe_y0(x, y, z, [(r, 0), (r*1.03, .012), (r*.96, .018), (r*.94, .006), (0, .006)], 'bla'); lathe_y0(x, y-.004, z, [(r*1.05, 0), (r*1.05, .018), (r*.95, .018), (r*.95, .004)], 'ch2'); C_ = ('rou', 'bln', 'vrt', 'ros', 'jau', 'mau')
    if LOIN: return
    for q in range(4 if ARR else 6): a = q*pi/(2 if ARR else 3)+k; [boule(x+r*.5*math.cos(a)+r*.13*math.cos(b), y-.008, z+r*.5*math.sin(a)+r*.13*math.sin(b), r*.09, C_[(k+q % 2) % 6], (1, .3, 1), 4, 3) for b in np.arange(5)*1.257]; boule(x+r*.5*math.cos(a), y-.010, z+r*.5*math.sin(a), r*.06, 'jau', nu=5, nv=3)
    boule(x, y-.008, z, r*.16, C_[(k+3) % 6], (1, .3, 1), 7, 4)
def chandelier(x, y, z, h, b=5): tour_x(x, y, z, [(h*.18, 0), (h*.17, h*.03), (h*.05, h*.08), (h*.035, h*.3), (h*.07, h*.36), (h*.03, h*.42), (h*.03, h*.62)], 'or1', F3(11, 7, 5)); [(lisr([(x, y, z+h*.45), (x+h*.16*math.cos(a), y+h*.16*math.sin(a), z+h*.42), (x+h*.26*math.cos(a), y+h*.26*math.sin(a), z+h*.62)], h*.018, 'or1', 5, 3), tour_x(x+h*.26*math.cos(a), y+h*.26*math.sin(a), z+h*.62, [(h*.05, 0), (h*.025, h*.02), (h*.02, h*.02), (h*.02, h*.30), (0, h*.31)], 'cre', 6)) for a in np.arange(b)*2*pi/b]
def vase(x, y, z, h, k): m = ('bln', 'cre', 'mala', 'bdx', 'cie')[k % 5]; tour_x(x, y, z, [(h*.16, 0), (h*.14, h*.05), (h*.30, h*.40), (h*.28, h*.62), (h*.11, h*.82), (h*.13, h*.92), (h*.19, h)], m, F3(16, 10, 6)); LOIN or [lathe(x, y, z+h*q, [(h*r1, 0), (h*r1, h*.03)], 'or1', 16, L=9, ferme=False) for q, r1 in ((.40, .306), (.93, .15), (.04, .15))]
def guer(x, y, z, r=.24, h=.72, m='mbl', p='fer'): tour_x(x, y, z, [(r*.8, 0), (r*.75, .02), (.03, .06), (.022, h*.5), (.035, h*.55), (.022, h*.6), (.03, h-.04), (r*.5, h-.03)], p, F3(14, 9, 6)); tour_x(x, y, z+h-.03, [(r, 0), (r, .025), (r*.97, .03)], m, F3(20, 12, 8))
def chaise_b(x, y, z, a, m='ac', a2='cu2'):   # la chaise de bistrot en bois courbé
    with G.at(x, y, z, rz=a):
        tour_x(0, 0, .44, [(.19, 0), (.20, .015), (.19, .03), (0, .028)], a2, F3(16, 10, 7)); [lisr([(sx*.13, sy*.13, .44), (sx*.17, sy*.17, 0)], .014, m, F3(6, 5, 4), 1) for sx in S2 for sy in S2]; lisr([(-.17, .15, .44), (-.18, .20, .70), (-.13, .22, .88), (0, .225, .94), (.13, .22, .88), (.18, .20, .70), (.17, .15, .44)], .014, m, F3(7, 5, 4), F3(4, 3, 2)); LOIN or lisr([(-.09, .16, .46), (-.10, .20, .68), (0, .215, .82), (.10, .20, .68), (.09, .16, .46)], .010, m, 6, 3); LOIN or lathe(0, 0, .22, [(.155, 0), (.155, .016)], m, 14, L=9, ferme=False)
def tapis_(x0, x1, y0, y1, z): a, b, w, h = CASE('q', 3); nappe([[(x, y, z) for x in (x0, x1)] for y in (y0, y1)], 'es', uv=[[((a+1+254*s)/2048, 1-(b+255-254*t)/2048) for s in (0, 1)] for t in (0, 1)], vers=(0, 0, 1), L=9)
def tourniquet(x, y, z, h=1.6):   # le tourniquet de cartes postales
    tube([(x, y, z), (x, y, z+h)], .014, 'arf', 6, L=9); [tube([(x, y, z+.10), (x+.20*math.cos(a), y+.20*math.sin(a), z+.02)], .010, 'arf', 5, L=9) for a in np.arange(4)*pi/2]
    for q in range(F3(6, 6, 3)):
        zz = z+.50+q*(h-.62)/F3(6, 6, 3)
        for j in range(6):
            with G.at(x, y, zz, rz=j*pi/3): k_ = (q*5+j*3) % 32; (image('pho', k_, -.075, .075, 0, .11, -.135) if (q+j) % 3 else image('q', 7, -.075, .075, 0, .13, -.135)); LOIN or tube([(-.08, -.15, .03), (.08, -.15, .03)], .003, 'arg', 4, L=9)
def ficus_(x, y, z, k=1., m='trn'):
    tour_x(x, y, z, [(.15*k, 0), (.20*k, .32*k), (.215*k, .32*k), (.215*k, .37*k), (.19*k, .37*k), (.18*k, .33*k), (0, .33*k)], m, F3(18, 11, 7)); [lisr([(x+.02*math.cos(a), y+.02*math.sin(a), z+.33*k), (x+.05*math.cos(a+1), y+.05*math.sin(a+1), z+.75*k), (x+.09*math.cos(a+2), y+.09*math.sin(a+2), z+1.25*k)], .013*k, 'cui', 5, 4) for a in (0, 2.1, 4.2)]
    n = F3(150, 80, 34)
    for q in range(n): a, t = q*2.39996, (q+.5)/n; r = .36*k*math.sqrt(1-(2*t-1)**2)*rj(.7, 1.05); feuille((x+r*math.cos(a), y+r*math.sin(a), z+(.86+.82*t)*k), (math.cos(a), math.sin(a), rj(-.3, .5)), .13*k*(1 if PLEIN() else 1.5), .05*k*(1 if PLEIN() else 1.6), ('vrt', 'tpv', 'cv2')[q % 3])
# ================================================================== la devanture
PW = .17
def etageres(x0, x1, y, zs, f, m='ac2', p=.26):   # des tablettes et ce qu'on y pose : f(x, y, z, k)
    for r, z in enumerate(zs): lz(x0, x1, y-p, y, z-.024, z, m, .004); f and f(x0, x1, y-p*.5, z, r)
def pas(x0, x1, d): d = d*(2 if LOIN else 1); n = max(1, int((x1-x0)/d)); return [x0+(i+.5)*(x1-x0)/n for i in range(n)]
def poignee(x, z0, z1, y=-.05): lisr([(x, y+.02, z0), (x, y-.05, z0+.04), (x, y-.05, z1-.04), (x, y+.02, z1)], .013, 'lai', F3(7, 5, 4), 3)
def porte(a, b, zt, m, m2, bas=.72, y=.02):   # la porte vitrée : le cadre, le panneau, la barre de laiton, la plaque de propreté
    lz(a+.02, a+.13, y, y+.05, .02, zt, m, .008); lz(b-.13, b-.02, y, y+.05, .02, zt, m, .008); lz(a+.12, b-.12, y, y+.05, .02, bas, m, .008); lz(a+.12, b-.12, y, y+.05, zt-.12, zt, m, .008); glace(a+.12, b-.12, bas, zt-.12, y+.02)
    with G.at(0, y, 0): profil([(a+.20, .14), (b-.20, .14), (b-.20, bas-.10), (a+.20, bas-.10)], [(0, 0), (.0, .018), (.022, .026), (.045, .004), (.06, .004)], m2, L=9)
    poignee(b-.10, .95, 1.45, y-.0); lz(a+.13, b-.13, y-.012, y, .03, .11, 'lai', .003); LOIN or (lz((a+b)/2-.10, (a+b)/2+.10, y+.0, y+.008, 1.5, 1.6, 'bla', .002), lettres('OUVERT', (a+b)/2, y, 1.532, .038, .001, 'bln', SB, 1, 9), tube([((a+b)/2-.06, y+.004, 1.6), ((a+b)/2, y+.004, 1.68), ((a+b)/2+.06, y+.004, 1.6)], .002, 'fer', 3, L=9))
def enseigne(nom, L, zf, H, m, lt, font='LiberationSerif-Bold.ttf', hl=.24, ec=1.05):
    if not nom: return
    lg = L-2*PW-.3; w = len(nom)*hl*(.80 if 'Sans' in font else .84); hl = hl*min(1, lg/w); zc = (zf+H-.10)/2; lettres(nom, L/2, -.108, zc-hl/2, hl, .022, lt, font, ec, 9)
def devanture(L, H, nom='', m='ac', m2='ac2', lt='or1', n=3, porte_=1, soc=None, mur='crm', vit=None, fond=None, sol='par', prof=1.9, font='LiberationSerif-Bold.ttf', hb=.60, hl=.24, arc=False, lampes=1, plaf=None, bois_v='ac2', salle=True, ret=0.):
    zf = H-.66; zt = zf-.44; LOIN or RJ.random()
    lz(0, L, -.10, .10, zf, H-.12, m, .01); 
    with G.at(0, -.10, 0): bande(0, L, [(0, H-.16), (.03, H-.15), (.04, H-.11), (.10, H-.06), (.13, H-.05), (.14, H), (0, H)], m2); bande(0, L, [(0, zf-.02), (.035, zf-.01), (.045, zf+.03), (.0, zf+.05)], m2); profil([(PW+.06, zf+.08), (L-PW-.06, zf+.08), (L-PW-.06, H-.19), (PW+.06, H-.19)], [(0, 0), (0, .012), (.018, .018), (.03, .003)], lt, L=9)
    LOIN or [bt(x-.022, x+.022, -.165, -.12, H-.145, H-.095, m2, .004) for x in pas(.04, L-.04, .15)]
    enseigne(nom, L, zf, H, m, lt, font, hl)
    for a in (0, L-PW):   # les pilastres : la base, les cannelures, le petit chapiteau doré
        lz(a, a+PW, -.13, .10, 0, zf+.02, m, .01); lz(a-.012, a+PW+.012, -.16, .10, 0, .20, soc or m2, .012); lz(a-.012, a+PW+.012, -.155, .10, zf-.05, zf+.02, m2, .01); LOIN or [bt(a+PW*q-.011, a+PW*q+.011, -.142, -.128, .30, zf-.20, m2, .004) for q in (.28, .5, .72)]; LOIN or acanthe(a+PW/2, -.13, zf-.18, .13, PW*.8, lt)
    x0, x1 = PW, L-PW; w = (x1-x0)/n; X = [x0+i*w for i in range(n+1)]
    for x in X[1:-1]: lz(x-.035, x+.035, -.09, .09, 0, zf, m, .01); LOIN or tube([(x, -.095, hb+.06), (x, -.095, zt-.02)], .014, m2, 6, L=9)
    for i in range(n):
        a, b = X[i]+(.035 if i else 0), X[i+1]-(.035 if i < n-1 else 0); lz(a, b, -.07, .07, zt, zt+.06, m, .008); glace(a, b, zt+.06, zf); LOIN or [bt(q-.010, q+.010, -.03, .02, zt+.05, zf, m, .003) for q in np.linspace(a, b, max(3, int((b-a)/.32)+1))[1:-1]]
        if i == porte_: porte(a, b, zt, m, m2); lz(a, b, -.05, .12, 0, .022, 'mbg', .004); continue
        lz(a, b, -.07, .08, 0, hb, soc or m, .01); lz(a-.0, b+.0, -.14, .08, hb-.03, hb+.02, m2, .01); lz(a, b, -.10, .05, 0, .11, m2 if not soc else m, .008); glace(a, b, hb, zt)
        with G.at(0, -.07, 0): profil([(a+.09, .19), (b-.09, .19), (b-.09, hb-.11), (a+.09, hb-.11)], [(0, 0), (0, .012), (.025, .022), (.05, .003), (.06, .003)], m2 if not soc else soc, L=9)
        if arc and not LOIN: A = np.linspace(0, pi, 11); c, r = (a+b)/2, (b-a)/2-.02; nappe([[(c+r*math.cos(t), -.02, zt-.34+.34*math.sin(t)) for t in A], [(c+r*math.cos(t), -.02, zt+.01) for t in A]], m, vers=(0, -1, 0), L=9)
        plat(a, b, .08, .66, hb+.005, bois_v); pan(a, b, .02, hb, .66, bois_v, vers=(0, 1, 0)); vit and vit(i, a, b, hb+.006)
    if not salle: return
    # la boutique
    plat(.02, L-.02-ret, .06, prof, .012, sol); pan(.02, L-.02-ret, 0, H-.35, prof, mur); flanc(.02, .06, prof, 0, H-.35, mur, 1); flanc(L-.02, .06, .68 if ret else prof, 0, H-.35, mur, -1); ret and (plat(L-ret, L-.02, .06, .68, .012, sol), plat(L-ret, L-.02, .06, .68, H-.35, plaf or 'plf', -1), flanc(L-ret, .68, prof, 0, H-.35, mur, -1), pan(L-ret, L, 0, H-.35, .68, mur))   # (ret : la place d'une vitrine qui donne de l'autre côté)
    plat(.02, L-.02-ret, .06, prof, H-.35, plaf or 'plf', -1); pan(0, L, zf, H-.12, .10, 'crm', vers=(0, 1, 0))
    global ARR; ARR = True; fond and fond(L-ret, prof-.01, H-.35); ARR = False
    k = max(1, int(L/3.4))*lampes
    for q in range(k): x = L*(q+.5)/k; globe(x, 1.05, H-.86, .095); tube([(x, 1.05, H-.76), (x, 1.05, H-.35)], .008, 'lai', 4, L=9); lathe(x, 1.05, H-.79, [(.06, 0), (.05, .03), (.015, .05)], 'lai', F3(12, 8, 6), L=9); lampe_ici(x, 1.05, H-1.05); LAMPES[G.cur][-1] += (.22, .30)
def drapeau(nom, m, lt, z=2.55, w=.62, h=.34, x=.0):   # l'enseigne en drapeau au bout de sa potence ; à appeler dans le repère de la devanture
    lisr([(x, -.12, z+h+.12), (x, -.45, z+h+.16), (x, -.95, z+h+.12)], .012, 'fer', 5, 3); LOIN or lisr([(x, -.12, z+h-.10), (x, -.24, z+h+.06), (x, -.40, z+h+.13)], .009, 'fer', 5, 4); [tube([(x, y, z+h), (x, y, z+h+.13)], .006, 'fer', 4, L=9) for y in (-.35, -.80)]
    lz(x-.02, x+.02, -.58-w/2, -.58+w/2, z, z+h, m, .006); T = nom.split('|')
    for s in S2:
        with G.at(x+s*.02, -.58, 0, rz=s*pi/2): cadre(-w/2+.05, w/2-.05, z+.05, z+h-.05, lt, 0, .006, .012); [lettres(t, 0, -.004, z+h*(.5-(q-(len(T)-1)/2)*.34)-h*.12, min(h*.24, (w-.14)/max(3, len(t))*1.25), .006, lt, 'LiberationSerif-Bold.ttf', 1, 9) for q, t in enumerate(T)]
# ================================================================== les boutiques, l'une après l'autre
def f_tabac(L, y, h): etageres(.3, L-.3, y, (.95, 1.35, 1.75, 2.15), lambda a, b, yy, z, r: [(bt(x-.05, x+.05, yy-.05, yy+.05, z, z+rj(.05, .15), ('cui', 'or2', 'bdx', 'bla', 'vt')[int(rj(0, 5))], .004)) for x in pas(a, b, .13)]); comptoir(.5, L-.5, y-.75)
def comptoir(a, b, y, m='ac', m2='ac2', h=.95, d=.42, haut='ac3'):
    lz(a, b, y-d, y, 0, h, m, .01); lz(a-.04, b+.04, y-d-.05, y+.03, h, h+.04, haut, .012)
    with G.at(0, y-d, 0): LOIN or [profil([(x-.18, .16), (x+.18, .16), (x+.18, h-.12), (x-.18, h-.12)], [(0, 0), (0, .012), (.02, .02), (.045, .003)], m2, L=9) for x in pas(a, b, .5)]
def v_tabac(i, a, b, z):
    for j, x in enumerate(pas(a+.05, b-.05, .19)):   # les pipes sur leur râtelier, les boîtes à cigares
        if j % 4 == 3: lz(x-.08, x+.08, .30, .48, z, z+.07, 'cu2', .005); LOIN or image('q', 7, x-.07, x+.07, z+.07, z+.20, .47); continue
        with G.at(x, .28, z+.10): lisr([(.05, 0, .10), (0, 0, .015), (-.045, 0, 0)], [.008, .010, .020], ('ac', 'cui', 'cre')[j % 3], 6, 4); tour_x(-.05, 0, -.01, [(.018, 0), (.026, .02), (.024, .055), (.018, .055), (.015, .02)], ('ac', 'cui', 'cre')[j % 3], F3(10, 7, 5))
        lz(x-.09, x+.09, .24, .32, z, z+.085, 'bdx', .006)
    etageres(a+.04, b-.04, .62, (z+.55,), lambda p, q, y, zz, r: [vase(x, y, zz, .17, int(x*9)) for x in pas(p, q, .3)], 'mir', .22)
def v_cafe(i, a, b, z):   # au café : le brise-bise, les tables contre la vitre, une ardoise
    tube([(a, .06, z+.62), (b, .06, z+.62)], .010, 'lai', 6, L=9); XX = np.linspace(a+.02, b-.02, F3(41, 21, 9)); nappe([[(x, .06+.014*math.sin(x*52), zz) for x in XX] for zz in (z+.02, z+.32, z+.61)], 'voi', vers=(0, -1, 0), L=9)
    [ficus_(x, .36, z-.0, .42, 'lai') for x in ((a+b)/2,)] if i % 2 else [bouteille(x, .34, z, rj(.26, .34), ('bts', 'btb', 'btc')[int(x*7) % 3], 'cre') for x in pas(a+.1, b-.1, .13)]
def f_cafe(L, y, h):   # le zinc, les glaces, les bouteilles, la banquette de moleskine
    flanc(.03, .1, y, 0, 1.1, 'ac2', 1); lz(L*.38, L-.3, y-.95, y-.45, 0, 1.06, 'ac', .02); lz(L*.38-.05, L-.25, y-1.02, y-.40, 1.06, 1.12, 'arg', .03); LOIN or [profil_v(x, y-.95) for x in pas(L*.38, L-.3, .55)]; tube([(L*.38, y-1.08, .22), (L-.3, y-1.08, .22)], .02, 'lai', 6, L=9)
    for x in pas(L*.38, L-.3, 1.6): pan(x-.72, x+.72, 1.55, 2.75, y-.01, 'mir', 9); cadre(x-.72, x+.72, 1.55, 2.75, 'or1', y-.01, .05, .07)
    etageres(L*.38, L-.3, y, (1.36, 1.80, 2.24), lambda a, b, yy, z, r: [bouteille(x, yy, z, rj(.24, .32), ('bts', 'btb', 'btc', 'btb', 'bdx')[int(rj(0, 5))], ('cre', 'rou', 'bla')[int(rj(0, 3))]) for x in pas(a, b, .11)], 'ac3', .16)
    x = L*.62; lz(x-.34, x+.34, y-.86, y-.54, 1.12, 1.55, 'arg', .05); lz(x-.36, x+.36, y-.90, y-.50, 1.55, 1.60, 'lai', .02); LOIN or [(tube([(x+d, y-.88, 1.34), (x+d, y-.98, 1.30)], .02, 'no', 6, L=9), tour_x(x+d*1.1, y-.7, 1.60, [(.03, 0), (.042, .05), (.038, .05), (0, .01)], 'bla', 9)) for d in (-.2, 0, .2)]
    lz(.06, L*.34, y-.50, y-.02, .02, .46, 'tps', .05); lz(.06, L*.34, y-.14, y-.02, .44, 1.05, 'tps', .05); pan(.1, L*.34, 1.25, 2.6, y-.01, 'mir', 9); cadre(.1, L*.34, 1.25, 2.6, 'or1', y-.01, .05, .07)
    for x in pas(.4, L*.36, 1.05): guer(x, y-.95, .012, .28); [bouteille(x+.08, y-.95, .74, .26, 'btb')]; tour_x(x-.1, y-1.0, .742, [(.06, 0), (.085, .012), (.08, .012), (0, .006)], 'bla', F3(14, 9, 6)); chaise_b(x, y-1.42, .012, pi)
    tableau('aff', 9, L-.75, 1.9, .5, .75, 'ac3', y-.02) if L < 9 else [tableau('aff', q, xx, 2.0, .42, .63, 'ac3', y-.02) for q, xx in ()]
def profil_v(x, y):
    with G.at(0, y, 0): profil([(x-.2, .16), (x+.2, .16), (x+.2, .92), (x-.2, .92)], [(0, 0), (0, .014), (.025, .024), (.05, .003)], 'ac2', L=9)
def v_parfum(i, a, b, z): [(lz(x-w/2, x+w/2, y-w*.35, y+w*.35, zz, zz+hh, ('org', 'ros', 'qua', 'jau', 'am2', 'cie')[(j+int(y*9)) % 6], .008), tour_x(x, y, zz+hh, [(w*.18, 0), (w*.18, hh*.12), (w*.26, hh*.14), (w*.26, hh*.42), (0, hh*.46)], ('lai', 'no', 'arg')[j % 3], F3(9, 6, 5))) for y, zz, d in ((.22, z, .20), (.44, z+.16, .19), (.58, z+.62, .17), (.58, z+1.08, .17)) for j, x in enumerate(pas(a+.06, b-.06, d)) for w, hh in ((rj(.07, .11), rj(.09, .17)),)]; lz(a+.02, b-.02, .34, .64, z, z+.16, 'bdx', .01); [lz(a+.02, b-.02, .48, .66, z+q-.012, z+q, 'mir', .003) for q in (.62, 1.08)]
def f_parfum(L, y, h): etageres(.25, L-.25, y, (.7, 1.1, 1.5, 1.9, 2.3), lambda a, b, yy, z, r: [(bt(x-.045, x+.045, yy-.03, yy+.03, z, z+rj(.08, .16), ('ros', 'org', 'jau', 'qua', 'am2', 'bla')[int(rj(0, 6))], .006)) for x in pas(a, b, .14)], 'cr2'); comptoir(.4, L-.4, y-.7, 'cr3', 'or1')
def v_bijoux(i, a, b, z):   # les bustes de velours, les pierres sur leurs gradins
    [lz(a+.02, b-.02, .24+.14*q, .64, z+.09*q, z+.09*(q+1), 'nui', .008) for q in range(3)]
    for q in range(4):
        for j, x in enumerate(pas(a+.10, b-.10, .24)): y, zz = .17+.14*q, z+.09*q; (pierre(x, y, zz, rj(.045, .075), *(('ame', 'am2'), ('qua', 'bla'), ('mala', 'vrt'), ('pyr', 'or1'), ('fra', 'ros'), ('cie', 'bln'))[(j*2+q+i) % 6]) if (q+j) % 2 else buste(x, y+.02, zz, j+q))
    etageres(a+.03, b-.03, .64, (z+.98,), lambda p, r, y, zz, k: [pierre(x, y, zz, .08, *(('ame', 'am2'), ('qua', 'bla'), ('mala', 'vrt'))[j % 3]) for j, x in enumerate(pas(p, r, .26))], 'mir', .2)
def f_bijoux(L, y, h):   # les tiroirs de minéraux, les géodes
    lz(.2, L-.2, y-.4, y, .02, 1.05, 'ac', .01); LOIN or [(bt(x-.13, x+.13, y-.415, y-.40, z-.05, z+.05, 'ac2', .005), boule(x, y-.42, z, .012, 'lai', nu=6, nv=4)) for x in pas(.25, L-.25, .30) for z in np.arange(.14, 1.0, .125)]
    etageres(.2, L-.2, y, (1.45, 1.85, 2.25), lambda a, b, yy, z, r: [pierre(x, yy, z, rj(.07, .11), *(('ame', 'am2'), ('qua', 'bla'), ('mala', 'vrt'), ('pyr', 'or1'), ('fra', 'ros'))[int(rj(0, 5))]) for x in pas(a, b, .32)]); [boule(x, y-.2, 1.20, .15, 'mbg', (1, .7, 1.1), 10, 7) for x in ()]
def f_hall(L, y, h):   # l'entrée vitrée d'un hôtel : le tapis, le fauteuil, la plante, l'applique
    tapis_(.5, L-.5, .3, y-.2, .02); ficus_(L-.5, y-.4, .02, .85); lz(.35, 1.05, y-.75, y-.1, .22, .48, 'tps', .06); lz(.35, 1.05, y-.22, y-.08, .4, 1.1, 'tps', .06); [lz(x, x+.13, y-.75, y-.08, .3, .68, 'tps', .05) for x in (.24, 1.03)]; tableau('q', 5, L/2, 1.75, .55, .55, 'or1', y-.02)
def v_plante(i, a, b, z): ficus_((a+b)/2, .36, z, .62, 'bln'); [boule(x, .30, z+.05, .05, 'vrt', nu=7, nv=4) for x in ()]
def v_miroirs(i, a, b, z):
    for j, (x, w, hh) in enumerate(((a+(b-a)*.28, .34, .62), (a+(b-a)*.72, .40, .80))):
        with G.at(x, .46, z+.04, rx=-.12):
            zc = hh/2+.05; T = np.linspace(0, 2*pi, F3(29, 17, 11)); e = 1 if (i+j) % 2 else .45; f = lambda c: np.sign(c)*abs(c)**e; O = lambda k_: [(w/2*k_*f(math.cos(t)), zc+hh/2*k_*f(math.sin(t))) for t in T]; G.add([(p, -.012, q) for p, q in O(.86)[:-1]], [np.arange(len(T)-1)[None]], 'mir', L=9); nappe([[(p, -s, q) for p, q in O(k_)] for k_, s in ((.84, .012), (.88, .04), (.94, .05), (1.0, .03), (1.0, 0))], 'or1', vers=(0, -1, 0), L=9)
            if not LOIN: acanthe(0, -.04, zc+hh/2-.02, .13, .16, 'or1'); [lisr([(s*.02, -.04, zc+hh/2), (s*.09, -.05, zc+hh/2+.05), (s*.14, -.05, zc+hh/2+.01), (s*.10, -.05, zc+hh/2-.01)], .011, 'or1', 5, 4) for s in S2]
    chandelier((a+b)/2, .28, z, .34, 3)
def f_miroirs(L, y, h):
    for j, x in enumerate(pas(.25, L-.25, 1.15)): pan(x-.42, x+.42, .9, 2.55, y-.012, 'mir', 9); cadre(x-.42, x+.42, .9, 2.55, ('or1', 'ac3', 'or2')[j % 3], y-.012, .06, .09); LOIN or acanthe(x, y-.06, 2.62, .24, .3, 'or1')
    for x in pas(.4, L-.4, 1.9): lz(x-.5, x+.5, y-.62, y-.2, .72, .78, 'mbr', .012); [lisr([(x+s*.42, y-.55, .72), (x+s*.36, y-.52, .4), (x+s*.44, y-.58, .02)], [.035, .022, .03], 'or1', 6, 4) for s in S2]; vase(x, y-.4, .78, .32, int(x)); 
def v_laine(i, a, b, z):   # le Bonheur des dames : pelotes en pyramide, tambours, mannequin de couture
    etageres(a+.02, b-.02, .64, (z+.40, z+.80, z+1.20), lambda p, q, y, zz, r: pelotes(p, q, y, zz), 'cr2', .16); [tambour(x, z+1.62, .13, j+i, .40) for j, x in enumerate(pas(a+.08, b-.08, .34))] if i % 2 else 0
    if i % 2: [tambour(x, z+.19, .15, j+i*2, .36) for j, x in enumerate(pas(a+.05, b-.05, .38))]
    else: x = (a+b)/2; tour_x(x, .32, z, [(.12, 0), (.11, .02), (.02, .05), (.02, .42), (.14, .46), (.16, .58), (.11, .74), (.155, .90), (.13, 1.02), (.05, 1.08), (.045, 1.14), (0, 1.15)], 'cre', F3(18, 11, 7)); LOIN or lisr([(x-.10, .20, z+1.0), (x, .155, z+.86), (x+.06, .18, z+.60), (x+.02, .165, z+.34)], .008, 'jau', 5, 4); pelotes(a+.03, x-.18, .24, z); pelotes(x+.18, b-.03, .24, z)
def f_laine(L, y, h):   # le mur d'échevaux : des casiers de toutes les couleurs
    C_ = ('rou', 'org', 'jau', 'vrc', 'vrt', 'tq2', 'cie', 'bln', 'mau', 'ros', 'cre', 'gan'); nz, dx = F3(9, 6, 3), F3(.24, .36, .8); X = pas(.25, L-.25, dx if not LOIN else .4); dz = 2.0/nz; w = X[1]-X[0]; pan(.2, L-.2, .55, 2.6, y-.03, 'ac3', 9)
    for r in range(nz):
        for j, x in enumerate(X): m = C_[(j*len(C_)//len(X)+r//3) % 12]; boule(x, y-.10, .60+r*dz+dz*.42, w*.42, m, (1, .5, dz/w*.9), 5 if LOIN else 7 if MOB else 11, 3 if LOIN else 5 if MOB else 7)
    comptoir(.6, L-.6, y-.75, 'cr3', 'or1', haut='ch2'); [tambour(x, 1.12, .12, int(x*3), y-1.0) for x in pas(.8, L-.8, 1.1)]
def v_timbres(i, a, b, z):
    [image('q', 2, x-.19, x+.19, z+.03+r*.42, z+.41+r*.42, .30+.10*r, .06) for r in range(3) for x in pas(a+.03, b-.03, .42)]; [tour_x(x, .18, z, [(.022, 0), (.022, .004), (0, .004)], ('or1', 'arg', 'or2')[j % 3], F3(10, 7, 5)) for j, x in enumerate(pas(a+.03, b-.03, .07 if PLEIN() else .16))]; lz(a+.02, b-.02, .12, .25, z-.004, z+.001, 'bdx', .001)
def f_albums(L, y, h): etageres(.2, L-.2, y, (.5, .88, 1.26, 1.64, 2.02, 2.40), lambda a, b, yy, z, r: livres(a, b, yy-.09, z, .29, .2), 'ac2', .26); comptoir(.5, L-.5, y-.8)
def v_epices(i, a, b, z):   # Pain d'épices : la maison de poupée, les ours, les poupées, le cheval, le train
    if i % 3 == 0: maison_p((a+b)/2, .28, z+.03, min(.72, (b-a)*.62), .80, i); ours(a+.17, .26, z, .30); poupee(b-.16, .26, z, .36, i+1); ballon_(a+.38, .17, z, .055)
    elif i % 3 == 1: cheval((a+b)/2, .36, z, .72, 'bla', .35); ours(b-.18, .24, z, .26, 'cre', 'bla'); poupee(a+.15, .30, z, .42, i); [ballon_(a+.32+.12*q, .18, z, .045, ('jau', 'bln', 'vrt')[q]) for q in range(3)]
    else: [poupee(x, .42, z+.16, .44, j) for j, x in enumerate(pas(a+.08, b-.08, .27))]; lz(a+.02, b-.02, .32, .64, z, z+.16, 'tps', .01); loco((a+b)/2, .20, z, min(1.05, (b-a)/1.2)); 
    etageres(a+.03, b-.03, .65, (z+1.24,), lambda p, q, y, zz, r: [(ours(x, y, zz, .22, ('pel', 'cre', 'gan')[j % 3], ('pe2', 'bla', 'cre')[j % 3]) if j % 2 else maison_p(x, y-.10, zz+.03, .20, .18, j)) for j, x in enumerate(pas(p, q, .28))] if PLEIN() else [ours(x, y, zz, .22) for x in pas(p, q, .34)], 'ch2', .22)
def f_epices(L, y, h):
    C_ = ('rou', 'jau', 'bln', 'vrt', 'org', 'ros'); etageres(.2, L-.2, y, (.55, 1.0, 1.45, 1.90, 2.35), lambda a, b, yy, z, r: [(ours(x, yy-.02, z, .28, *(('pel', 'pe2'), ('cre', 'bla'), ('gan', 'pe2'))[int(rj(0, 3))]) if (j+r) % 4 == 0 else poupee(x, yy, z, .32, j+r) if (j+r) % 4 == 1 else [lz(x-.08, x+.08, yy-.07, yy+.07, z+.08*q, z+.08*(q+1), C_[int(rj(0, 6))], .006) for q in range(3)] if (j+r) % 4 == 2 else ballon_(x, yy, z, .085, C_[int(rj(0, 6))])) for j, x in enumerate(pas(a, b, .30))], 'ch2', .30); cheval(L*.7, y-.85, .012, .85, 'pe2', -.5); [tube([(x, .9, h-.02), (x, .9, h-.5)], .003, 'bla', 3, L=9) or avion(x, .9, h-.55, .3, j) for j, x in enumerate(pas(1., L-1., 2.2))]
def avion(x, y, z, k, j):
    with G.at(x, y, z, rz=.6+j, sc=k): lisr([(-.6, 0, 0), (-.2, 0, .02), (.4, 0, 0), (.7, 0, .03)], [.05, .11, .08, .03], ('rou', 'jau', 'bln')[j % 3], 7, 3); [lz(-.22, .06, -.75, .75, q-.012, q+.012, ('bla', 'cre')[j % 2], .01) for q in (.10, -.12)]; lz(.58, .72, -.24, .24, .03, .05, 'bla', .008); lz(.58, .74, -.01, .01, .04, .24, 'bla', .006); [tube([(-.08, s*.5, -.12), (-.08, s*.5, .10)], .010, 'cui', 4, L=9) for s in S2]; lz(-.72, -.69, -.02, .02, -.2, .2, 'cui', .008)
def v_bd(i, a, b, z):   # les albums, face au passant, sur trois gradins ; une fusée de bois peint au milieu
    [livre_p(x, .22+.15*r, z+.02+.36*r, int(x*13)+r, .235, .32, True) for r in range(3) for x in pas(a+.02, b-.02, .27)]; [lz(a+.01, b-.01, .15+.15*r, .66, z+.36*r-.0, z+.36*r+.012, 'ch2', .003) for r in range(1, 3)]
    if i == 0: x = b-.18; tour_x(x, .17, z+.09, [(.02, 0), (.055, .08), (.075, .22), (.05, .40), (.0, .56)], 'rou', F3(14, 9, 6)); lathe(x, .17, z+.24, [(.0735, 0), (.0745, .06), (.073, .09)], 'bla', F3(14, 9, 6), L=9, ferme=False); [lisr([(x+.05*math.cos(t), .17+.05*math.sin(t), z+.20), (x+.10*math.cos(t), .17+.10*math.sin(t), z+.13), (x+.10*math.cos(t), .17+.10*math.sin(t), z)], [.012, .012, .008], 'rou', 5, 3) for t in (.5, 2.6, 4.7)]
def f_bd(L, y, h): etageres(.2, L-.2, y, (.45, .82, 1.19, 1.56), lambda a, b, yy, z, r: livres(a, b, yy-.09, z, .31, .22), 'ch2', .28); [image('bd', j % 8, x-.24, x+.24, 2.02, 2.60, y-.02) or cadre(x-.24, x+.24, 2.02, 2.60, 'no', y-.018, .02, .02) for j, x in enumerate(pas(.2, L-.2, .56))]
def v_sacs(i, a, b, z): [sac(x, .24+.0*j, z, j+i, .29) for j, x in enumerate(pas(a+.03, b-.03, .37))]; etageres(a+.03, b-.03, .64, (z+.52, z+1.05), lambda p, q, y, zz, r: [sac(x, y, zz, j*2+r+i, .25) for j, x in enumerate(pas(p, q, .34))], 'mir', .22)
def f_sacs(L, y, h): etageres(.25, L-.25, y, (.75, 1.25, 1.75, 2.25), lambda a, b, yy, z, r: [sac(x, yy, z, int(rj(0, 9)), .30) for x in pas(a, b, .40)], 'ac3', .28); [(lz(x-.32, x+.32, y-1.0, y-.6, .02+.24*q, .24+.24*q, ('cu2', 'cui')[q % 2], .02), [bt(x+s*.2-.02, x+s*.2+.02, y-1.01, y-.99, .02+.24*q, .24+.24*q, 'cu3', .003) for s in S2]) for x in (L*.3, L*.75) for q in range(3)]
def tour_eiffel(x, y, z, h, m):
    for sx in S2:
        for sy in S2: tube([(x+sx*h*.20, y+sy*h*.20, z), (x+sx*h*.11, y+sy*h*.11, z+h*.26), (x+sx*h*.045, y+sy*h*.045, z+h*.55), (x, y, z+h)], [h*.040, h*.030, h*.018, h*.008], m, 4, L=9)
    [lz(x-h*a, x+h*a, y-h*a, y+h*a, z+h*q, z+h*(q+.03), m, .002) for a, q in ((.14, .25), (.07, .53), (.03, .88))]
def v_souv(i, a, b, z):
    [tour_eiffel(x, .22, z, rj(.18, .34), ('lai', 'arg', 'no')[j % 3]) for j, x in enumerate(pas(a+.04, b-.04, .20))]; lz(a+.02, b-.02, .36, .64, z, z+.20, 'tps', .01)
    for j, x in enumerate(pas(a+.04, b-.04, .22)): tour_x(x, .46, z+.20, [(.055, 0), (.05, .025)], 'no', F3(10, 7, 5)); boule(x, .46, z+.275, .055, 'qua', nu=F3(10, 7, 5), nv=F3(7, 5, 4)); LOIN or tour_eiffel(x, .46, z+.225, .07, 'lai')
    etageres(a+.03, b-.03, .64, (z+.86,), lambda p, q, y, zz, r: [image('pho', int(x*17) % 32, x-.12, x+.12, zz, zz+.18, y+.05, .04) for x in pas(p, q, .27)], 'ac2', .18); [image('q', 7, x-.15, x+.15, z+1.18, z+1.48, .60) for x in pas(a+.02, b-.02, .36)]
def f_souv(L, y, h): [tableau('aff', (j*3) % 8, x, 1.95, .52, .78, 'no', y-.01) for j, x in enumerate(pas(.2, L-.2, .72))]; etageres(.2, L-.2, y, (.6, 1.05), lambda a, b, yy, z, r: [tour_eiffel(x, yy, z, .34, ('lai', 'arg')[j % 2]) if j % 3 else ours(x, yy, z, .26) for j, x in enumerate(pas(a, b, .30))], 'ac2', .3)
def v_chap(i, a, b, z):
    [chapeau(x, .22, z, j*2+i, .15) for j, x in enumerate(pas(a+.02, b-.02, .33))]; etageres(a+.03, b-.03, .64, (z+.52, z+1.0), lambda p, q, y, zz, r: [chapeau(x, y-.02, zz-.05, j+r*3+i+1, .135) for j, x in enumerate(pas(p, q, .32))], 'ac3', .20)
def f_chap(L, y, h): etageres(.25, L-.25, y, (.8, 1.2, 1.6, 2.0, 2.4), lambda a, b, yy, z, r: [(chapeau(x, yy, z-.12, int(rj(0, 20)), .14) if (j+r) % 3 else tour_x(x, yy, z, [(.15, 0), (.15, .20), (.155, .20), (.155, .26), (0, .265)], ('cre', 'bdx', 'cie', 'ros')[int(rj(0, 4))], F3(16, 10, 7))) for j, x in enumerate(pas(a, b, .37))], 'ac3', .32); comptoir(.6, L-.6, y-.8)
def v_conf(i, a, b, z):
    [lz(a+.02, b-.02, .24+.16*q, .65, z+.15*q, z+.15*(q+1), ('cre', 'fra')[q % 2], .01) for q in range(2)]
    for q in range(3):
        for j, x in enumerate(pas(a+.05, b-.05, .22)):
            y, zz = .16+.16*q, z+.15*q
            if q == 2: bocal_(x, y+.05, zz, j+i, .24)
            elif (j+q) % 3 == 0: lz(x-.075, x+.075, y-.05, y+.05, zz, zz+.05, ('fra', 'jau', 'cie')[j % 3], .005); LOIN or [boule(x+u, y+v, zz+.055, .016, ('cho', 'gan', 'cre')[(int(u*99)+j) % 3], nu=5, nv=3) for u in (-.05, -.015, .02, .055) for v in (-.025, .02)]
            else: tour_x(x, y, zz, [(.03, 0), (.075, .05), (.08, .05), (0, .03)], 'btc', F3(14, 9, 6)); [boule(x+.045*math.cos(t*2.4)*math.sqrt(t/7), y+.045*math.sin(t*2.4)*math.sqrt(t/7), zz+.06+.02*(t < 3), .021, ('fra', 'jau', 'vrc', 'org', 'ros', 'bla')[(t+j) % 6], nu=5, nv=4) for t in range(F3(9, 5, 2))]
    etageres(a+.03, b-.03, .65, (z+.98,), lambda p, q, y, zz, r: [bocal_(x, y, zz, j*3+i, .20) for j, x in enumerate(pas(p, q, .19))], 'mir', .18)
def f_conf(L, y, h): etageres(.25, L-.25, y, (.95, 1.35, 1.75, 2.15), lambda a, b, yy, z, r: [bocal_(x, yy, z, int(rj(0, 20)), .27) for x in pas(a, b, .24)], 'cr2', .24); comptoir(.5, L-.5, y-.7, 'cr2', 'or1', haut='mbl'); [patisserie(x, y-.9, .99, j) for j, x in enumerate(pas(.6, L-.6, .13 if PLEIN() else .3))]
def v_horl(i, a, b, z):
    [pendule(x, .26, z, .34, j+i) for j, x in enumerate(pas(a+.05, b-.05, .38))]; pan(a+.01, b-.01, z+.55, z+1.75, .64, 'ac3', 9); [montre(x, z+.85+.55*((j) % 2), .12, (j*2+i) % 3 if (j % 2) else 0, .63, 'ac') for j, x in enumerate(pas(a+.02, b-.02, .34))]
def f_horl(L, y, h):
    for j, x in enumerate(pas(.3, L-.3, .62)): montre(x, 2.05, .17, 1 if j % 2 else 0, y-.01, ('ac', 'cui')[j % 2]); j % 2 or montre(x, 1.45, .14, 2, y-.01)
    for x in (L*.18, L*.82): lz(x-.26, x+.26, y-.32, y, .02, .40, 'ac', .012); lz(x-.18, x+.18, y-.26, y, .40, 1.62, 'ac', .012); lz(x-.25, x+.25, y-.32, y, 1.62, 2.18, 'ac2', .012); montre(x, 1.90, .17, 0, y-.32); pan(x-.11, x+.11, .56, 1.5, y-.262, 'no2', 9); lathe_y0(x, y-.262, .78, [(.09, 0), (.09, .012), (0, .016)], 'lai'); tube([(x, y-.268, .8), (x, y-.268, 1.48)], .006, 'lai', 4, L=9)
def v_antiq(i, a, b, z):   # La Maison du Roy : la statue, le candélabre, les porcelaines, le fauteuil doré
    x = (a+b)/2; tour_x(x-.0, .38, z, [(.13, 0), (.13, .05), (.10, .07), (.09, .30), (.13, .33), (.13, .36)], 'mbv', F3(16, 10, 7)); pose(('vie', 'a1', 'a3')[i % 3], x, .38, z+.36, .78, ('mbl', 'or2', 'or1')[i % 3]); chandelier(a+.24, .30, z, .55); vase(b-.22, .28, z, .46, i); vase(a+.46, .18, z, .20, i+2); lz(b-.52, b-.38, .14, .24, z, z+.07, 'or1', .008); tableau('q', 4+i % 3, a+.32, z+1.15, .40, .40, 'or1', .58); tableau('pho', i*5+1, b-.32, z+1.15, .44, .32, 'or1', .58)
def f_antiq(L, y, h):
    [tableau(('q', 'pho')[j % 2], (4+j % 3) if j % 2 == 0 else j*3, x, 2.0, .62, .58, 'or1', y-.01) for j, x in enumerate(pas(.2, L-.2, .85))]; lz(.5, 1.9, y-.5, y, .02, .84, 'ac', .02); lz(.45, 1.95, y-.54, y, .84, .89, 'mbr', .012); LOIN or [(lz(x-.30, x+.30, y-.515, y-.5, q, q+.20, 'ac2', .006), boule(x, y-.53, q+.10, .016, 'lai', nu=6, nv=4)) for x in (.86, 1.55) for q in (.10, .34, .58)]; pendule(1.2, y-.28, .89, .42, 1); [chandelier(x, y-.28, .89, .46, 3) for x in (.65, 1.75)]
    for x in (L*.55, L*.8): [lisr([(x+sx*.26, y-.5+sy*.22, .42), (x+sx*.24, y-.5+sy*.20, .2), (x+sx*.28, y-.5+sy*.25, .015)], [.03, .018, .022], 'or1', 6, 3) for sx in S2 for sy in S2]; lz(x-.30, x+.30, y-.76, y-.24, .40, .50, 'papr', .035); lz(x-.28, x+.28, y-.28, y-.20, .56, 1.05, 'papr', .04); cadre(x-.27, x+.27, .56, 1.05, 'or1', y-.28, .03, .05); [lisr([(x+s*.30, y-.24, .78), (x+s*.33, y-.46, .74), (x+s*.31, y-.66, .70), (x+s*.30, y-.70, .46)], .020, 'or1', 6, 3) for s in S2]
def v_the(i, a, b, z):   # Le Valentin : les plateaux à trois étages, les tartes, les macarons, la théière
    [lz(a+.03, b-.03, y0, y1, zz-.012, zz, 'mbl', .004) for y0, y1, zz in ((.12, .40, z+.012), (.32, .62, z+.30), (.42, .64, z+.62))]
    for y, zz, d in ((.18, z+.012, .11), (.31, z+.012, .11), (.40, z+.30, .11), (.54, z+.30, .11), (.53, z+.62, .11)): [patisserie(x, y, zz, j+int(zz*30)+i) for j, x in enumerate(pas(a+.06, b-.06, d if PLEIN() else .2))]
    x = (a+b)/2; tube([(x, .5, z+.62), (x, .5, z+1.12)], .008, 'lai', 5, L=9); [(tour_x(x, .5, z+.80+.16*q, [(.15-.035*q, 0), (.16-.035*q, .012), (0, .008)], 'bla', F3(18, 11, 7)), [boule(x+(.11-.035*q)*math.cos(t), .5+(.11-.035*q)*math.sin(t), z+.83+.16*q, .022, ('ros', 'vrc', 'cre', 'gan', 'jau', 'mau')[int(t*3+q) % 6], (1, 1, .7), F3(7, 5, 4), F3(5, 4, 3)) for t in np.arange(F3(9, 6, 4))*2*pi/F3(9, 6, 4)]) for q in range(3)]
def f_the(L, y, h):   # la salle de thé : les petites tables, les tableaux, le lambris
    pan(.03, L-.03, 0, 1.05, y-.012, 'papv', 9); lz(.02, L-.02, y-.05, y, 1.05, 1.11, 'or2', .01); [tableau('aff' if j % 2 else 'q', (j*5) % 16 if j % 2 else 4+j % 3, x, 1.95, .46, .64 if j % 2 else .46, 'or1', y-.01) for j, x in enumerate(pas(.3, L-.3, .95))]
    for x in pas(.4, L-.4, 1.55): guer(x, y-.62, .012, .30, .74, 'mbl', 'lai'); [chaise_b(x+s*.48, y-.62, .012, -s*pi/2, 'cre', 'papv') for s in S2]; boule(x, y-.62, .81, .055, 'bla', (1.15, 1, .9), F3(10, 7, 5), F3(7, 5, 4)); LOIN or [tour_x(x+s*.15, y-.70, .752, [(.045, 0), (.05, .006), (.02, .008), (.034, .05), (.030, .05), (0, .02)], 'bla', 10) for s in S2]
def v_cannes(i, a, b, z):
    lz(a+.02, b-.02, .40, .64, z, z+.05, 'ac3', .008); [lz(a+.02, b-.02, .46, .50, z+q, z+q+.03, 'ac3', .006) for q in (.30, .72)]; [canne(x, .45, z+.05, j*3+i, .92) for j, x in enumerate(pas(a+.04, b-.04, .085 if PLEIN() else .17))]; [parapluie_(x, .20, z, j+i) for j, x in enumerate(pas(a+.04, b-.04, .20))]; ombrelle((a+b)/2, .50, z+1.35, .30, ('ros', 'cie')[i % 2])
def f_cannes(L, y, h): [canne(x, y-.10, 1.0+.0, j, 1.0) for j, x in enumerate(pas(.2, L-.2, .10 if PLEIN() else .22))]; lz(.2, L-.2, y-.2, y, .02, 1.0, 'ac', .01); lz(.2, L-.2, y-.14, y-.06, 1.75, 1.79, 'ac3', .006); [ombrelle(x, y-.35, 2.5, .34, ('bdx', 'cre')[j % 2], -1.25) for j, x in enumerate(pas(.3, L-.3, .8))]
# ================================================================== la galerie
HB = 3.62; ZV = 7.2; YP, YC0, YC1 = 7., 68.5, 72.
OUEST = [(.3, 6.9, dict(nom='TABAC · PIPES · CIGARES', m='vt', m2='vt2', n=3, porte_=1, vit=v_tabac, fond=f_tabac, mur='papc')),
    (7., 18., dict(nom='CAFÉ DU PASSAGE', m='gs', m2='gs2', lt='or3', n=5, porte_=2, vit=v_cafe, fond=f_cafe, mur='papc', arc=True, hl=.27, sol='sm')),
    (18., 21.6, dict(nom='PARFUMS', m='ac', m2='ac2', n=2, porte_=1, vit=v_parfum, fond=f_parfum, mur='ros', font=SI)),
    (21.6, 27.6, dict(nom='AMOUR DE PIERRES', m='bdx', m2='bd2', n=3, porte_=1, soc='mbn', vit=v_bijoux, fond=f_bijoux, mur='papb')),
    (27.6, 30.8, dict(nom='HÔTEL', m='gr', m2='gr2', n=2, porte_=0, vit=v_plante, fond=f_hall, mur='papc', sol='sm')),
    (30.8, 37.2, dict(nom='SALON DES MIROIRS', m='ble', m2='bl2', n=3, porte_=1, soc='mbn', vit=v_miroirs, fond=f_miroirs, mur='papr')),
    (37.2, 49.5, dict(nom='AU BONHEUR DES DAMES', m='chn', m2='ch2', lt='cho', n=6, porte_=2, vit=v_laine, fond=f_laine, mur='crm', arc=True, hl=.27)),
    (49.5, 55.2, dict(nom='TIMBRES · MONNAIES', m='vt', m2='vt2', n=3, porte_=1, vit=v_timbres, fond=f_albums, mur='papv')),
    (55.2, 64.4, dict(nom="PAIN D'ÉPICES", m='chn', m2='ch2', lt='bdx', n=5, porte_=2, vit=v_epices, fond=f_epices, mur='papc', hl=.30, font=SI)),
    (64.4, 68.5, dict(nom='BANDES DESSINÉES', m='tq', m2='tq2', lt='bla', n=3, porte_=1, soc='mbr', vit=v_bd, fond=f_bd, mur='bla', font=SB, hl=.22, ret=.60))]
EST = [(.3, 6.9, dict(nom='MAROQUINERIE', m='no', m2='no2', n=3, porte_=1, vit=v_sacs, fond=f_sacs, mur='papc')),
    (7., 12.2, dict(nom='SOUVENIRS DE PARIS', m='gr', m2='gr2', lt='or3', n=3, porte_=1, vit=v_souv, fond=f_souv, mur='bla')),
    (12.2, 17.6, dict(nom='HÔTEL RONCERAY', m='no', m2='no2', n=3, porte_=1, soc='mbv', vit=v_plante, fond=f_hall, mur='papr', sol='sm')),
    (17.6, 24.8, dict(nom='CHAPELLERIE', m='ac', m2='ac2', n=4, porte_=1, vit=v_chap, fond=f_chap, mur='papv', hl=.26)),
    (24.8, 31.2, dict(nom='CONFISERIE · BISCUITS', m='ocr', m2='oc2', lt='cho', n=3, porte_=1, soc='mbr', vit=v_conf, fond=f_conf, mur='cre')),
    (31.2, 36.6, dict(nom='HORLOGERIE ANCIENNE', m='ble', m2='bl2', n=3, porte_=1, vit=v_horl, fond=f_horl, mur='papc')),
    (49.6, 55.6, dict(nom='LA MAISON DU ROY', m='ac3', m2='ac', n=3, porte_=1, soc='mbr', vit=v_antiq, fond=f_antiq, mur='papb')),
    (55.6, 64.6, dict(nom='LE VALENTIN · SALON DE THÉ', m='gs', m2='gs2', lt='or3', n=5, porte_=2, vit=v_the, fond=f_the, mur='cre', arc=True, font=SI, sol='sm')),
    (64.6, 67.4, dict(nom='CANNES · PARAPLUIES', m='no', m2='no2', n=2, porte_=0, vit=v_cannes, fond=f_cannes, mur='papc'))]
def au_mur(s, x, a, b, z=0.): return G.at(x, a if s > 0 else b, z, rz=s*pi/2)
def boutiques_j(lst, s, x, z, H): 
    for a, b, k in lst:
        with au_mur(s, x, a, b, z): devanture(b-a, H, **k)
def sol_():
    for a, b in ((0, YC0), (YC0, YC1)):
        plat(-1.62, 1.62, a, b, 0, 'sm', p=.8 if not LOIN else 4)
        for s in S2:
            if s < 0 and a: continue
            plat(*sorted((s*1.62, s*1.68)), a, b, .002, 'mbn', p=1.2); plat(*sorted((s*1.68, s*2.12)), a, b, 0, 'mbl', p=1.2)
    plat(-2., -1.62, YC0, YC1, 0, 'sm')
    plat(-2.1, 2.1, -.5, 0, -.002, 'mbg'); lz(-1.9, 1.9, .55, 1.75, .0, .010, 'cui', .002); LOIN or [bt(x-.006, x+.006, .6, 1.7, .010, .016, 'cu3', 0) for x in np.arange(-1.85, 1.86, .10)]
OG_C = .75; OG_R = 2+OG_C; OG_H = math.sqrt(OG_R**2-OG_C**2)
def ogive(n, d=0.): R = OG_R-d; m = math.acos(OG_C/OG_R); D = [(-OG_C+R*math.cos(t), R*math.sin(t)) for t in np.linspace(0, m, n)]; D[-1] = (0, math.sqrt(max(0, R*R-OG_C**2))); return D+[(-x, z) for x, z in D[::-1][1:]]
def verriere_(y0, y1):
    n = F3(10, 7, 5); dans('v_ciel', lambda: nappe([[(x, y, ZV+z) for x, z in ogive(n)] for y in np.linspace(y0, y1, 12)], 'qua', vers=(0, 0, -1), L=9))
    def arceau(y, l, d, m='fer'): A, B = ogive(n), ogive(n, d); nappe([[(x, y-l, ZV+z) for x, z in A], [(x, y-l, ZV+z) for x, z in B], [(x, y+l, ZV+z) for x, z in B], [(x, y+l, ZV+z) for x, z in A]], m, vers=(0, 0, -1), L=9)
    k = round((y1-y0)/3.6); P = (y1-y0)/k
    for i in range(k+1):
        y = y0+i*P; arceau(y, .055, .15); LOIN or [arceau(y+P*q/6, .014, .05, 'fe2') for q in range(1, 6) if i < k]
        if LOIN: continue
        for s in S2: lathe_ann(s*1.40, y, ZV+.30, .20); lathe_ann(s*1.60, y, ZV+.62, .11); lisr([(s*1.18, y, ZV+.02), (s*1.05, y, ZV+.25), (s*1.14, y, ZV+.62), (s*1.30, y, ZV+1.05)], .016, 'fer', 5, 3)
        tube([(-1.95, y, ZV+.04), (1.95, y, ZV+.04)], .018, 'fer', 6, L=9); boule(0, y, ZV+.04, .06, 'or2', nu=8, nv=5); tube([(0, y, ZV+.04), (0, y, ZV+OG_H-.12)], .012, 'fer', 5, L=9)
    for t in (.25, .5, .75):
        A = ogive(41, .02); j = int(t*20)
        for s in S2: x, z = A[j]; tube([(s*x, y, ZV+z) for y in np.linspace(y0, y1, 3)], .016, 'fe2', 4, L=9)
    lz(-.07, .07, y0, y1, ZV+OG_H-.12, ZV+OG_H-.02, 'fer', .01); LOIN or [acanthe(0, 0, 0, .01, .01, 'or2') for _ in ()]
    for s in S2: 
        with G.at(s*2, 0, 0, rz=-s*pi/2): a, b = (-y1, -y0) if s > 0 else (y0, y1); bande(a, b, [(0, ZV-.30), (.05, ZV-.28), (.06, ZV-.18), (.14, ZV-.10), (.17, ZV-.04), (.17, ZV+.02), (.04, ZV+.03)], 'cr2'); LOIN or [bt(x-.04, x+.04, -.12, -.03, ZV-.19, ZV-.10, 'cr2', .01) for x in pas(a, b, .30)]
def lathe_ann(x, y, z, r): tube([(x+r*math.cos(t), y, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(17, 11, 7))], .014, 'fer', 5, L=9)
def entresol(L, z0, z1, P=3.6, m='crm', cons=True):   # l'étage sur la galerie, de 0 à L : pilastres, croisées à petits bois, balconnets
    k = max(1, round(L/P)); P = L/k
    for i in range(k):
        c = (i+.5)*P; w = P*.27; a, b = z0+.62, z1-.62
        for x0, x1, q0, q1 in ((c-P/2, c-w, z0, z1), (c+w, c+P/2, z0, z1), (c-w, c+w, z0, a), (c-w, c+w, b, z1)): pan(x0, x1, q0, q1, 0, m, 1.)
        [flanc(c+s*w, 0, .16, a, b, 'cr2', -s) for s in S2]; plat(c-w, c+w, 0, .16, b, 'cr2', -1); pan(c-w, c+w, a, b, .16, 'vfe', .9)
        for s in S2:   # les deux vantaux, les petits bois, le rideau de mousseline
            q0, q1 = sorted((c+s*.012, c+s*(w-.01))); [bt(u, u+.055, .06, .10, a, b, 'bla', .006) for u in (q0, q1-.055)]; [bt(q0, q1, .06, .10, u, u+.055, 'bla', .006) for u in (a, b-.055)]; LOIN or [bt(q0+.05, q1-.05, .07, .09, a+(b-a)*t-.012, a+(b-a)*t+.012, 'bla', .003) for t in (.25, .5, .75)]
            T = np.linspace(0, 1, F3(8, 6, 3)); LOIN or nappe([[(c+s*(w-.05-(w-.10)*u*(1-.62*math.sin(pi*min(1, (1-t)*1.25)*.5)**2)), .125+.012*math.sin(u*22), a+.04+(b-a-.08)*t) for u in T] for t in np.linspace(0, 1, F3(6, 4, 3))], 'voi', vers=(0, -1, 0), L=9)
        profil([(c+w, a), (c+w, b), (c-w, b), (c-w, a)][::1], [(0, 0), (0, .03), (-.05, .05), (-.11, .045), (-.12, 0)], 'cr2', ferme=False, L=9); lz(c-w-.14, c+w+.14, -.12, .02, a-.10, a, 'cr2', .012); bandeau_f(c, w, b)
        if not LOIN: fer_g(c-w, c+w, a, a+.62)
        # le panneau sous la fenêtre
        LOIN or profil([(c-w+.02, z0+.14), (c+w-.02, z0+.14), (c+w-.02, a-.18), (c-w+.02, a-.18)], [(0, 0), (0, .014), (.03, .022), (.05, .003)], 'cr2', L=9)
    for i in range(k+1):
        x = i*P; x0, x1 = max(0, x-.19), min(L, x+.19); lz(x0, x1, -.10, .02, z0, z1-.42, 'cr2', .014); lz(max(0, x0-.03), min(L, x1+.03), -.13, .02, z0, z0+.24, 'cr2', .014); LOIN or [bt(u-.018, u+.018, -.114, -.098, z0+.42, z1-.80, 'crm', .006) for u in (x-.09, x, x+.09) if x0 < u < x1]
        lz(max(0, x0-.05), min(L, x1+.05), -.17, .02, z1-.50, z1-.42, 'cr2', .012); 0 < x < L and not LOIN and (acanthe(x, -.10, z1-.76, .26, .26, 'or2'), [volute(x+s*.13, -.12, z1-.55, .075, s=s, e=.05, plan='xz', m='cr2') for s in S2])
def bandeau_f(c, w, b): lz(c-w-.16, c+w+.16, -.13, .02, b+.13, b+.19, 'cr2', .012); LOIN or (G.add([(c-w-.14, -.06, b+.19), (c+w+.14, -.06, b+.19), (c, -.06, b+.40)], [np.array([[0, 1, 2]])], 'cr2', L=9), profil([(c-w-.16, b+.19), (c+w+.16, b+.19), (c, b+.42)], [(0, 0), (0, .12), (.03, .13), (.05, .06)], 'cr2', L=9), boule(c, -.08, b+.265, .045, 'or2', (1, .5, 1), 8, 5))
def fer_g(a, b, z0, z1):   # le garde-corps de fonte
    [lz(a, b, -.09, -.06, z, z+.025, 'fer', .004) for z in (z0+.03, z1-.03)]; n = max(2, int((b-a)/.24))
    for i in range(n): x = a+(i+.5)*(b-a)/n; h = z1-z0-.08; r = (b-a)/n*.42; T = np.linspace(0, 2*pi, 9); tube([(x+r*math.cos(t), -.075, z0+.06+h*.5+h*.36*math.sin(t)) for t in T], .008, 'fer', 4, L=9); tube([(x, -.075, z0+.05), (x, -.075, z1-.03)], .007, 'fer', 4, L=9); boule(x, -.08, z0+.06+h*.5, .022, 'or2', nu=5, nv=3)
def lanterne_j(s, x, y, z):   # la potence de fonte et son globe
    k = -s   # vers l'axe
    lisr([(x, y, z-.34), (x+k*.10, y, z-.12), (x+k*.30, y, z+.02), (x+k*.52, y, z)], [.022, .018, .016, .014], 'fer', F3(7, 5, 4), 4); lz(*sorted((x, x+k*.03)), y-.05, y+.05, z-.42, z+.10, 'fer', .008); LOIN or lisr([(x+k*.03, y, z+.02), (x+k*.20, y, z+.02), (x+k*.24, y, z-.08), (x+k*.15, y, z-.12), (x+k*.13, y, z-.05)], .009, 'fer', 5, 4)
    X = x+k*.52; tube([(X, y, z), (X, y, z-.10)], .010, 'fer', 5, L=9); lathe(X, y, z-.19, [(.10, 0), (.08, .035), (.03, .07), (.02, .10)], 'lai', F3(14, 9, 6), L=9); globe(X, y, z-.31, .135); lathe(X, y, z-.47, [(0, 0), (.025, .02), (.05, .05)], 'lai', F3(10, 7, 5), L=9); LAMPES.setdefault(G.cur, []).append(monde(X, y, z-.62)+(.35, .2))
def porche():   # les sept premiers mètres : le plafond à caissons
    plat(-2.1, 2.1, 0, YP, 4.2, 'plf', -1); [lz(-2.05, 2.05, y-.13, y+.13, 3.95, 4.2, 'cr2', .02) for y in (.13, 2.3, 4.6, 6.87)]
    for s in S2:
        pan_y = lambda z0, z1, m: flanc(s*2.02, 0, YP, z0, z1, m, -s, 1.2); pan_y(HB-.05, 4.2, 'crm')
        for a, b in ((.26, 2.17), (2.43, 4.47), (4.73, 6.74)):
            if LOIN: continue
            with G.at(0, 0, 4.2, rx=pi/2): profil([(s*1.0-.82, -b+.12), (s*1.0+.82, -b+.12), (s*1.0+.82, -a-.12), (s*1.0-.82, -a-.12)] , [(0, 0), (0, .03), (.05, .05), (.09, .01)], 'cr2', L=9, n=(0, -1, 0))
    for y in (1.2, 3.45, 5.7): globe(0, y, 3.62, .13); tube([(0, y, 3.75), (0, y, 4.2)], .010, 'lai', 5, L=9); lathe(0, y, 3.72, [(.09, 0), (.07, .04), (.02, .07)], 'lai', F3(14, 9, 6), L=9); lathe(0, y, 4.13, [(.03, 0), (.12, .03), (.16, .07)], 'cr2', F3(16, 10, 7), L=9); LAMPES.setdefault(G.cur, []).append((0, y, 3.3))
    lz(-1.35, 1.35, 6.62, 6.68, 3.10, 3.42, 'ble', .01); [tube([(s*1.2, 6.65, 3.42), (s*1.2, 6.65, 3.98)], .010, 'fer', 5, L=9) for s in S2]
    with G.at(0, 6.62, 0): cadre(-1.30, 1.30, 3.15, 3.37, 'or1', 0, .006, .012); lettres('VISITEZ LES GALERIES', 0, -.004, 3.19, .14, .008, 'or3', SB, 1.05, 9)
    with G.at(0, 6.68, 0, rz=pi): lettres('BOULEVARD MONTMARTRE', 0, -.004, 3.19, .12, .008, 'or3', SB, 1.05, 9)
def tympan(y, v):   # le fond de la verrière, au-dessus d'un mur ; v : vers où il regarde
    A = ogive(F3(10, 7, 5)); n = len(A); G.add([(x, y, ZV+z) for x, z in A]+[(x, y, ZV) for x, z in A], [np.array([[i, i+1, n+i+1, n+i] for i in range(n-1)])], 'crm', L=9, dehors=False) if v > 0 else nappe([[(x, y, ZV+z) for x, z in A], [(x, y, ZV) for x, z in A]], 'crm', vers=(0, v, 0), L=9)
def fond_sud(): 
    nappe([[(x, YP+.0, z) for x in np.linspace(-2, 2, 5)] for z in (4.2, 5.7, ZV)], 'crm', vers=(0, 1, 0), L=9); A = ogive(F3(10, 7, 5)); nappe([[(x, YP, ZV+z) for x, z in A], [(x, YP, ZV) for x, z in A]], 'crm', vers=(0, 1, 0), L=9)
    with G.at(0, YP, 0, rz=pi): profil([(-1.5, 4.7), (1.5, 4.7), (1.5, 6.7), (-1.5, 6.7)], [(0, 0), (0, .04), (.06, .06), (.10, .01)], 'cr2', L=9); lettres('PASSAGE', 0, 0, 5.75, .34, .03, 'or2', 'LiberationSerif-Bold.ttf', 1.1, 9); lettres('JOUFFROY', 0, 0, 5.25, .34, .03, 'or2', 'LiberationSerif-Bold.ttf', 1.1, 9); lettres('1845', 0, 0, 4.92, .18, .02, 'or2', 'LiberationSerif-Bold.ttf', 1.1, 9)
def silhouette(x, z, h, k, y): pose(('a0', 'fem', 'a2', 'gen', 'a3', 'vie', 'a1')[k % 7], x, y, z, h*(.62 if k % 7 == 3 else 1), 'or1', rz=(-.5, .4, 0, .6, -.3, .2)[k % 6])
def grevin():   # la façade du musée : l'acajou rouge, la frise des figures dorées, la grande main, la vitrine au rideau de velours
    L, H = 11.8, HB; a0, a1, b0, b1 = 1.0, 3.3, 4.6, 10.8
    with au_mur(-1, 2, 37.8, 49.6):
        lz(0, L, -.10, .06, 2.62, H-.10, 'acr', .01); [lz(p, q, -.10, .06, 0, 2.7, 'acr', .01) for p, q in ((0, a0), (a1, b0), (b1, L))]; lz(b0, b1, -.10, .06, 0, .45, 'acr', .01); lz(0, a0, -.16, .0, 0, .22, 'mbv', .012); lz(a1, L, -.16, .0, 0, .22, 'mbv', .012)
        with G.at(0, -.10, 0):
            bande(0, L, [(0, H-.16), (.03, H-.15), (.04, H-.11), (.10, H-.06), (.13, H-.05), (.14, H), (0, H)], 'or1'); bande(0, L, [(0, 2.60), (.03, 2.61), (.04, 2.66), (0, 2.68)], 'or1')
            for p, q in ((.12, a0-.12), (a1+.12, a1+.60), (a1+.72, b0-.12), (b1+.12, L-.12)): [profil([(p, z0), (q, z0), (q, z1), (p, z1)], [(0, 0), (0, .02), (.03, .035), (.06, .004)], 'ac4', L=9) for z0, z1 in ((.34, .98), (1.12, 2.48))]
            for x in pas(b0, b1, .62): profil([(x-.24, .10), (x+.24, .10), (x+.24, .38), (x-.24, .38)], [(0, 0), (0, .015), (.02, .025), (.04, .003)], 'ac4', L=9)
        lettres('MUSÉE GRÉVIN', (b0+b1)/2, -.10, 3.12, .32, .04, 'or1', 'LiberationSerif-Bold.ttf', 1.15, 9); lettres('MUSÉE GRÉVIN', (a0+a1)/2, -.10, 3.14, .20, .03, 'or1', 'LiberationSerif-Bold.ttf', 1.05, 9)
        for k, x in enumerate(np.linspace(.35, L-.35, F3(17, 13, 8))): silhouette(x, 2.70, .36, k, -.13)
        # la vitrine
        cadre(b0+.05, b1-.05, .50, 2.55, 'or1', -.09, .07, .10); glace(b0, b1, .5, 2.6, -.05); n = F3(150, 70, 30); X = np.linspace(b0+.02, b1-.02, n); nappe([[(x, .42+.055*math.sin(x*19)+.02*math.sin(x*7), z) for x in X] for z in (.48, 1.5, 2.7)], 'vlr', vers=(0, -1, 0), L=9); plat(b0, b1, .0, .6, .50, 'ac3'); [flanc(x, -.05, .6, .45, 2.75, 'ac5', v) for x, v in ((b0, 1), (b1, -1))]; pan(b0, b1, .45, 2.75, .6, 'ac5'); plat(b0, b1, -.05, .6, 2.70, 'ac5', -1); pan(b0, b1, 2.55, 2.75, -.0, 'ac5')
        for i in range(5): c = b0+(i+.5)*(b1-b0)/5; w = (b1-b0)/10; T = np.linspace(-1, 1, F3(13, 9, 5)); nappe([[(c+u*w, .16-.06*math.sin(pi*(u+1)/2)*q, 2.62-(.10+.34*q)*(1-u*u)**.8*q-.02*q) for u in T] for q in (0, .35, .7, 1)], 'vl2', vers=(0, -1, 0), L=9); LOIN or lisr([(c+u*w, .10, 2.60-.46*(1-u*u)**.8) for u in np.linspace(-1, 1, 7)], .014, 'or1', 5, 3); LOIN or [boule(c+w, .10, 2.55, .04, 'or1', (1, 1, 1.5), 7, 5)]
        [lathe(x, .16, .50, [(.05, 0), (.06, .05), (.045, .06)], 'lampe', F3(10, 7, 5), L=9) for x in pas(b0+.3, b1-.3, .75)]; lampe_ici((b0+b1)/2-1.5, .2, 1.2); lampe_ici((b0+b1)/2+1.5, .2, 1.2)
        tresors(b0, b1, .50)
        # l'entrée : le tambour, la double porte, le tapis, les affiches
        plat(a0, a1, 0, 1.6, .012, 'vlr'); [flanc(x, 0, 1.6, 0, 2.7, 'acr', v) for x, v in ((a0, 1), (a1, -1))]; pan(a0, a1, 0, 2.7, 1.6, 'ac5'); plat(a0, a1, 0, 1.6, 2.62, 'ac5', -1); c = (a0+a1)/2; [(lz(*sorted((c+s*.01, c+s*.86)), 1.52, 1.58, .02, 2.3, 'ac4', .01), [cadre(*sorted((c+s*.14, c+s*.73)), z0, z1, 'or1', 1.52, .015, .02) for z0, z1 in ((.22, .9), (1.12, 2.1))], poignee(c+s*.08, 1.0, 1.5, 1.50)) for s in S2]; [lathe(c+s*.98, .9, .012, [(.12, 0), (.11, .02), (.02, .05), (.018, .92), (.035, .95), (0, 1.0)], 'lai', F3(12, 8, 6), L=9) for s in S2]; globe(c, .8, 2.36, .10); lampe_ici(c, .8, 2.1)
        cadre(a0-.0, a1+.0, .02, 2.58, 'or1', -.10, .05, .07)
        main_or(b0-.62, -.16, 2.02)
def tresors(b0, b1, z):   # dans la vitrine du musée : les costumes et les accessoires des tableaux de cire, sur des bustes sans visage
    X = np.linspace(b0+.62, b1-.62, 6); y = .17; n = F3(34, 20, 11); T = np.linspace(0, 2*pi, n+1)
    ell = lambda x, zz, P, m: nappe([[(x+rx*math.cos(t)*(1+o*math.cos(t*14)), y+ry*math.sin(t)*(1+o*math.cos(t*14)), zz+h) for t in T] for rx, ry, h, o in P], m, vers='dehors', L=9)
    def socle_(x, h, w=.17): lz(x-w, x+w, y-.15, y+.15, z, z+h, 'ac4', .012); lz(x-w-.02, x+w+.02, y-.17, y+.17, z+h-.03, z+h, 'or1', .008); return z+h
    def coussin(x, zz, m='vlr'): boule(x, y, zz+.045, .15, m, (1.05, .92, .34), F3(18, 11, 7), F3(9, 6, 4)); LOIN or [(boule(x+p*.145, y+q*.12, zz+.045, .018, 'or3', nu=6, nv=4), lisr([(x+p*.15, y+q*.125, zz+.04), (x+p*.165, y+q*.135, zz-.02)], [.008, .016], 'or3', 6, 2)) for p in S2 for q in S2]
    for q, (i, m, m2) in enumerate(((0, 'ble', 'or3'), (3, 'bdx', 'cr2'))):   # la robe à paniers et l'habit de cour
        x = X[i]; tour_x(x, y, z, [(.16, 0), (.15, .02), (.02, .05), (.02, .5)], 'or1', F3(12, 8, 6)); H = z+.02
        if q == 0: ell(x, H, [(.46, .19, .02, .02), (.45, .19, .30, .03), (.40, .17, .60, .03), (.26, .13, .74, .02), (.11, .085, .80, 0)], m); ell(x, H, [(.105, .085, .78, 0), (.10, .08, .86, 0), (.135, .10, 1.06, 0), (.125, .085, 1.12, 0)], m); [nappe([[(x+p*(.02+.12*u+.10*u*v), y-.10-.10*min(1., v*1.4), H+.80-.76*v) for u in (0, .5, 1)] for v in np.linspace(0, 1, 6)], m2, vers=(0, -1, 0), L=9) for p in S2]
        else: ell(x, H, [(.24, .15, .28, .03), (.20, .13, .55, .02), (.13, .10, .80, 0), (.16, .11, 1.06, 0), (.14, .09, 1.14, 0)], m); LOIN or [boule(x+p*.035, y-.125+.02*(k > 3), H+.52+.075*k, .013, 'or3', nu=7, nv=4) for p in S2 for k in range(8)]; [lz(*sorted((x+p*.01, x+p*.022)), y-.145, y-.09, H+.32, H+1.10, 'or3', .003) for p in S2]
        [lisr([(x+p*.13, y, H+1.05), (x+p*.21, y-.01, H+.88), (x+p*.19, y-.08, H+.70)], [.055, .05, .04], m, F3(10, 7, 5), 4) for p in S2]; LOIN or [boule(x+p*.19, y-.085, H+.67+.0*k, .06, 'cre', (1, 1, .7), 9, 6) for p in S2 for k in (0,)]; tour_x(x, y, H+1.12, [(.05, 0), (.045, .08), (.075, .16), (.08, .24), (.05, .33), (0, .35)], 'cre', F3(16, 10, 7)); boule(x, y-.09, H+1.10, .05, 'cre', (1.2, .5, 1.3), 9, 6)
        if q == 0: [boule(x+a, y+.01, H+1.38+b, r, 'bla', nu=F3(14, 9, 6), nv=F3(9, 6, 4)) for a, b, r in ((0, .10, .10), (-.07, .02, .07), (.07, .02, .07), (0, .20, .075), (-.09, -.10, .045), (.09, -.10, .045))]; feuille((x+.03, y-.05, H+1.52), (.3, -.1, 1), .26, .08, 'vlr')
        else: boule(x, y, H+1.46, .11, 'no', (1.35, .85, .32), F3(20, 12, 8), F3(9, 6, 4)); boule(x, y, H+1.50, .085, 'no', (1, .85, .8), F3(16, 10, 7), F3(9, 6, 4)); [feuille((x+.02*p, y-.05, H+1.50), (p, -.1, .7), .16, .06, 'bla') for p in S2]
    zz = socle_(X[1], .62); coussin(X[1], zz); c = X[1]; ell(c, zz+.09, [(.095, .085, 0, 0), (.098, .088, .012, 0), (.095, .085, .045, 0)], 'or1'); ell(c, zz+.09, [(.085, .075, .03, 0), (.10, .09, .10, 0), (.05, .045, .15, 0), (.01, .01, .16, 0)], 'vlr'); [(boule(c+.097*math.cos(t), y+.087*math.sin(t), zz+.112, .012, ('vlr', 'vfe', 'ble')[k % 3], nu=6, nv=4), boule(c+.105*math.cos(t), y+.095*math.sin(t), zz+.165, .014, 'or3', nu=6, nv=4), lisr([(c+.098*math.cos(t), y+.088*math.sin(t), zz+.13), (c+.108*math.cos(t), y+.098*math.sin(t), zz+.19), (c, y, zz+.27)], .009, 'or1', 5, 4)) for k, t in enumerate(np.arange(8)*pi/4)]; boule(c, y, zz+.285, .022, 'or3', nu=8, nv=5); lz(c-.006, c+.006, y-.006, y+.006, zz+.30, zz+.36, 'or3', 0, L=9); lz(c-.022, c+.022, y-.006, y+.006, zz+.33, zz+.342, 'or3', 0, L=9)
    zz = socle_(X[2], .86); c = X[2]; tour_x(c, y, zz, [(.09, 0), (.03, .03), (.025, .16)], 'or1', F3(12, 8, 6)); boule(c, y, zz+.20, .10, 'no', (1.9, .75, .62), F3(22, 13, 8), F3(11, 7, 5)); nappe([[(c+.25*math.sin(t)*(1.0+.05*q), y-.075+.15*q, zz+.17+.15*math.cos(t)**1*(1-.15*abs(math.sin(t)))) for t in np.linspace(-1.75, 1.75, F3(21, 13, 8))] for q in (0, 1)], 'no', L=9); LOIN or (lisr([(c+.25*math.sin(t), y-.08, zz+.175+.15*math.cos(t)) for t in np.linspace(-1.7, 1.7, 17)], .008, 'or3', 5, 2), [lathe_y0(c+.10, y-.085, zz+.24, [(r, 0), (r, .006*k), (0, .006*k)], m) for k, (r, m) in enumerate(((.034, 'vlr'), (.024, 'bla'), (.013, 'ble')), 1)])
    zz = socle_(X[4], .74); c = X[4]; tour_x(c, y, zz, [(.09, 0), (.05, .03), (.045, .10), (.075, .18), (.082, .27), (.05, .36), (0, .38)], 'cre', F3(16, 10, 7)); boule(c, y+.01, zz+.36, .095, 'bla', (1, .95, .8), F3(16, 10, 7), F3(10, 7, 5)); [lisr([(c+p*.075, y-.02+.03*k, zz+.36-.055*k), (c+p*.105, y-.02+.03*k, zz+.34-.055*k), (c+p*.10, y-.02+.03*k, zz+.31-.055*k), (c+p*.075, y-.02+.03*k, zz+.32-.055*k)], .022, 'bla', F3(9, 6, 5), 4) for p in S2 for k in range(3)]; lisr([(c, y+.09, zz+.34), (c, y+.12, zz+.18), (c, y+.11, zz+.05)], [.04, .03, .015], 'bla', 8, 4); lz(c-.05, c+.05, y+.12, y+.14, zz+.13, zz+.18, 'no', .004)
    zz = socle_(X[5], .50); c = X[5]; tour_x(c, y, zz, [(.08, 0), (.02, .04), (.018, .5), (.03, .53)], 'or1', F3(12, 8, 6))   # les deux masques, qui rit et qui pleure
    for p, m in ((-1, 'or1'), (1, 'cre')):
        with G.at(c+p*.095, y-.06, zz+.44+.06*(p < 0), ry=p*.22):
            boule(0, .02, 0, .10, m, (.85, .55, 1.15), F3(18, 11, 7), F3(11, 7, 5)); [boule(e*.034, -.032, .025, .016, 'no', (1.2, .5, .75), 8, 5) for e in S2]; lisr([(-.04, -.026, -.042-p*.022*-1), (0, -.036, -.045+p*.012*-1), (.04, -.026, -.042-p*.022*-1)], .009, 'no', 6, 4); LOIN or [lisr([(e*.075, .01, .06), (e*.16, .02, -.04), (e*.13, .0, -.20)], .007, 'vlr', 5, 4) for e in S2]
def main_or(x, y, z):   # la grande main dorée qui montre la vitrine, sa manchette de dentelle
    with G.at(x, y, z, ry=.0, rz=-.25):
        lathe_x = lambda x0, P, m: nappe([[(x0+h, r*math.cos(t), r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(17, 11, 7))] for r, h in P], m, vers='dehors', L=9)
        lathe_x(-.42, [(.0, 0), (.13, 0), (.12, .22), (.10, .26)], 'ac4'); [boule(-.13, .115*math.cos(t), .115*math.sin(t), .035, 'or3', nu=6, nv=4) for t in np.arange(10)*2*pi/10]; boule(.02, 0, 0, .10, 'or1', (1.35, .62, 1.0), F3(14, 9, 6), F3(9, 6, 4)); lisr([(.10, -.01, .055), (.24, -.01, .075), (.36, -.01, .07), (.44, -.01, .065)], [.034, .030, .026, .018], 'or1', F3(8, 6, 5), 3)
        [lisr([(.10, -.01, .02-.045*q), (.17, -.02, .02-.045*q), (.17, -.07, .01-.045*q), (.10, -.075, .005-.045*q)], [.030, .030, .028, .022], 'or1', F3(8, 6, 5), 3) for q in range(3)]; lisr([(-.02, -.05, .06), (.06, -.095, .055), (.14, -.09, .035)], [.034, .030, .022], 'or1', F3(8, 6, 5), 3)
def sortie_g():   # la sortie du musée, au fond à droite : les colonnes ocre, la porte rouge, le grand bas-relief
    y0, y1 = 67.4, 72.
    with au_mur(-1, 2, y0, y1):
        L = y1-y0; c = L/2; lz(0, c-.78, -.06, .08, 0, 3.0, 'acr', .01); lz(c+.78, L, -.06, .08, 0, 3.0, 'acr', .01); lz(0, L, -.08, .08, 2.98, 3.95, 'acr', .01); [lz(p, q, -.12, 0, 0, .28, 'mbv', .012) for p, q in ((0, c-.78), (c+.78, L))]
        with G.at(0, -.06, 0): [profil([(p, z0), (q, z0), (q, z1), (p, z1)], [(0, 0), (0, .02), (.03, .035), (.07, .004)], 'ac4', L=9) for p, q in ((.15, c-1.22), (c+1.22, L-.15)) for z0, z1 in ((.42, 1.12), (1.28, 2.84))]
        for s in S2:
            x = c+s*.98; lz(x-.19, x+.19, -.34, .02, 0, .55, 'mbv', .014); tour_x(x, -.15, .55, [(.16, 0), (.16, .04), (.135, .08), (.125, .12), (.115, 2.0)], 'ocr', F3(20, 12, 8)); LOIN or [tube([(x+.128*math.cos(t), -.15+.128*math.sin(t), .72), (x+.118*math.cos(t), -.15+.118*math.sin(t), 2.5)], .010, 'oc2', 4, L=9) for t in np.linspace(-pi, 0, 8)]
            LOIN or [acanthe(x+.10*math.sin(t), -.15-.10*math.cos(t), 2.55, .22, .12, 'or1') for t in (-1.1, 0, 1.1)]; [boule(x+q*.13, -.24, 2.80, .05, 'or1', nu=8, nv=5) for q in S2]; lz(x-.19, x+.19, -.34, .02, 2.86, 2.98, 'or1', .012)
        flanc(c-.78, -.0, .5, 0, 2.7, 'ac5', 1); flanc(c+.78, 0, .5, 0, 2.7, 'ac5', -1); pan(c-.78, c+.78, 0, 2.98, .5, 'ac5'); lz(c-.78, c+.78, -.04, .5, 2.66, 3.0, 'ac5', .01)
        for s in S2: p, q = sorted((c+s*.012, c+s*.74)); lz(p, q, .42, .48, .02, 2.62, 'vlr', .01); [cadre(p+.13, q-.13, z0, z1, 'ac4', .42, .02, .035) for z0, z1 in ((.22, .95), (1.25, 2.42))]
        tube([(c-.66, .36, 1.08), (c+.66, .36, 1.08)], .022, 'lai', 7, L=9); [tube([(c+s*.6, .36, 1.08), (c+s*.6, .43, 1.08)], .014, 'lai', 5, L=9) for s in S2]; lettres('SORTIE DU MUSÉE', c, .415, 2.48, .09, .008, 'or1', SB, 1.05, 9)
        lettres('MUSÉE GRÉVIN', c, -.08, 3.38, .32, .035, 'cr2', SI, 1.1, 9); [silhouette(x, 3.02, .30, k, -.10) for k, x in enumerate(np.linspace(.3, L-.3, 9))]
        with G.at(0, -.08, 0): bande(0, L, [(0, 3.90), (.05, 3.92), (.14, 4.0), (.16, 4.08), (.30, 4.10), (.30, 4.16), (0, 4.17)], 'mbv')
        # le grand relief peint : une foule de l'histoire entre deux colonnes rouges, sous un rideau
        pan(0, L, 4.16, 7.1, .30, 'papb', .8); [flanc(x, -.05, .30, 4.16, 7.1, 'acr', v) for x, v in ((.02, 1), (L-.02, -1))]; [(tour_x(x, .02, 4.16, [(.17, 0), (.17, .10), (.13, .16), (.12, 2.3), (.17, 2.36), (.18, 2.5)], 'acr', F3(16, 10, 7)), lathe(x, .02, 6.38, [(.13, 0), (.19, .12), (.19, .18)], 'or1', F3(16, 10, 7), L=9)) for x in (.24, L-.24)]
        for r_, (yy, zz, hh, n) in enumerate(((.22, 4.86, 1.50, 8), (.07, 4.18, 1.62, 7))):
            for k, x in enumerate(np.linspace(.62, L-.62, n)): m = ('R2', 'Rf', 'R0', 'Rg', 'Rv', 'R3', 'R1')[(k*3+r_*2) % 7]; pose(m, x, yy, zz, hh*(.62 if m == 'Rg' else 1)*(.95+.04*((k*7) % 3)), ('cr2', 'cre')[r_], rz=(-.5, .4, 0, .3, -.2)[k % 5])
        T = np.linspace(0, 1, F3(31, 17, 9)); nappe([[(.4+(L-.8)*u, -.02+.03*math.sin(u*60), 7.1-(.25+.35*abs(math.sin(u*3*pi)))*q) for u in T] for q in (0, .5, 1)], 'vlr', vers=(0, -1, 0), L=9)
# ================================================================== l'hôtel Chopin
def ornement(x, z, h, y, m='ac2'): boule(x, y, z, h*.16, m, (1, .5, 1), 8, 5); LOIN or [lisr([(x+s*h*.1, y, z), (x+s*h*.36, y-.004, z+t*h*.16), (x+s*h*.52, y, z+t*h*.02), (x+s*h*.42, y, z-t*h*.06)], h*.035, m, 5, 3) for s in S2 for t in S2]
def chopin():
    with G.at(0, YC1, 0):
        lz(-2, -.5, -.12, .06, 0, .18, 'mbr', .012); lz(.5, 2, -.12, .06, 0, .18, 'mbr', .012); lz(-.5, .5, -.10, .10, 0, .02, 'mbg', .004)
        for x in (-1.91, -.52, .52, 1.91): lz(x-.09, x+.09, -.14, .06, .16, 3.0, 'ac', .012); lz(x-.115, x+.115, -.17, .06, .16, .36, 'ac3', .012); LOIN or [boule(x, -.145, z, .026, 'ac2', (1, .6, 1), 7, 4) for z in np.arange(.46, 2.62, .115)]; LOIN or acanthe(x, -.14, 2.68, .22, .16, 'or2')
        for s in S2:
            a, b = sorted((s*.61, s*1.82)); lz(a, b, -.06, .04, .16, .86, 'ac', .01); lz(a, b, -.10, .04, .84, .90, 'ac2', .01); lz(a, b, -.05, .04, 2.18, 2.24, 'ac2', .008); lz(a, b, -.05, .04, 2.84, 3.0, 'ac', .008); glace(a, b, .9, 2.84, -.01)
            with G.at(0, -.06, 0): profil([(a+.09, .25), (b-.09, .25), (b-.09, .77), (a+.09, .77)], [(0, 0), (0, .02), (.03, .035), (.06, .004)], 'ac2', L=9)
            ornement((a+b)/2, .51, .62, -.075); [lz(a+(b-a)*t-.012, a+(b-a)*t+.012, -.03, .02, 2.22, 2.86, 'ac2', .003) for t in (.25, .5, .75)]; lz(a, b, -.03, .02, 2.52, 2.545, 'ac2', .003)
            for t in S2:   # les rideaux de dentelle relevés
                c = (a+b)/2+t*(b-a)*.25; U = np.linspace(0, 1, F3(11, 7, 4)); nappe([[((a+b)/2+t*(b-a)/2*(1-u*(.94 if q > .75 else .30+.64*max(0, (q-.25)/.5)**1.4 if q > .25 else .30+.10*(.25-q)*4)), .05+.012*math.sin(u*28), .92+1.22*q) for u in U] for q in np.linspace(0, 1, F3(9, 6, 4))], 'voi', vers=(0, -1, 0), L=9)
            lettres('HÔTEL', (a+b)/2, -.02, 1.62, .13, .004, 'or1', 'LiberationSerif-Bold.ttf', 1.1, 9)
        # la porte ouverte : l'imposte, l'œil-de-bœuf, les battants rabattus dedans
        lz(-.44, .44, -.06, .04, 2.30, 2.38, 'ac2', .01); lz(-.44, .44, -.03, .03, 2.38, 3.0, 'ac', .008); lathe_y0(0, -.03, 2.68, [(.24, 0), (.25, .03), (.20, .045), (.185, .02), (.185, 0)], 'or2'); lathe_y0(0, -.034, 2.68, [(.185, 0), (0, 0.001)], 'vf2')
        for s in S2:
            with G.at(s*.43, .04, 0, rz=s*1.42):
                p, q = sorted((0, -s*.42)); lz(p, q, 0, .045, .02, .82, 'ac', .008); lz(p, q, 0, .045, 2.16, 2.28, 'ac', .008); [lz(*sorted((u, u+v)), 0, .045, .8, 2.18, 'ac', .008) for u, v in ((p, .07), (q, -.07))]; [lz(p+.06, q-.06, .01, .035, z-.012, z+.012, 'ac2', .003) for z in (1.25, 1.7)]
        # le bandeau et ses lettres d'or, la corniche
        lz(-2, 2, -.12, .06, 3.0, 3.62, 'no', .01); cadre(-1.84, 1.84, 3.08, 3.54, 'or1', -.12, .012, .02); lettres('HÔTEL CHOPIN', 0, -.12, 3.16, .30, .035, 'or1', 'LiberationSerif-Bold.ttf', 1.15, 9)
        with G.at(0, -.12, 0): bande(-2, 2, [(0, 3.60), (.04, 3.62), (.06, 3.70), (.16, 3.76), (.18, 3.84), (0, 3.86)], 'ac2')
        # au-dessus : le mur clair, deux croisées, l'horloge dans le tympan
        with G.at(-2, 0, 0): entresol(4., 3.84, ZV, 2.)
        A = ogive(F3(10, 7, 5)); nappe([[(x, 0, ZV+z) for x, z in A], [(x, 0, ZV) for x, z in A]], 'crm', vers=(0, -1, 0), L=9); 
        with G.at(0, 0, 0): bande(-2, 2, [(0, ZV-.28), (.05, ZV-.26), (.06, ZV-.16), (.15, ZV-.08), (.17, ZV+.02), (0, ZV+.03)], 'cr2')
        lathe_y0(0, 0, ZV+.98, [(.80, 0), (.82, .06), (.72, .10), (.66, .06), (.62, .06)], 'or1'); montre(0, ZV+.98, .60, 2, -.05); LOIN or [acanthe(.0+.86*math.sin(t), -.02, ZV+.90+.86*math.cos(t), .20, .16, 'cr2') for t in (-.55, 0, .55)]
        [ficus_(x, -.55, 0, .98, 'fe2') for x in (-1.55, .72+.83)]
        lz(1.66, 1.88, -.165, -.14, 1.95, 2.28, 'bln', .008)
        with G.at(0, -.165, 0): lettres('H', 1.77, 0, 2.08, .13, .004, 'bla', SB, 1, 9); lettres('**', 1.77, 0, 1.99, .05, .004, 'bla', SB, 1, 9)
def chesterfield(x, y, rz, L, m='cvs', m2='cv2'):   # dos à +y
    with G.at(x, y, 0, rz=rz):
        lz(-L/2, L/2, -.40, .38, .12, .36, m, .03); n = 3 if L > 1.5 else 2; [boule(-L/2+.22+(k+.5)*(L-.44)/n, -.06, .42, (L-.44)/n/2, m2, (.98, .33/((L-.44)/n/2), .095/((L-.44)/n/2)), F3(16, 10, 7), F3(9, 6, 5), .45) for k in range(n)]
        lz(-L/2+.08, L/2-.08, .18, .38, .34, .84, m, .05)
        with G.at(0, .28, .86, ry=pi/2): lathe(0, 0, -L/2+.04, [(.10, 0), (.115, .02), (.115, L-.10), (.10, L-.08)], m2, F3(14, 9, 7), L=9)
        for s in S2:
            lz(*sorted((s*L/2, s*(L/2-.2))), -.40, .38, .12, .74, m, .05)
            with G.at(s*(L/2-.08), 0, .80, rx=pi/2): lathe(0, 0, -.36, [(.09, 0), (.12, .02), (.12, .74), (.09, .76)], m2, F3(14, 9, 7), L=9)
            LOIN or [boule(s*(L/2-.08)+.095*math.cos(t), -.402, .80+.095*math.sin(t), .009, 'lai', nu=5, nv=3) for t in np.arange(10)*2*pi/10]
        if not LOIN: [boule(-L/2+.24+.17*k+(.085 if r % 2 else 0), .175, .50+.12*r, .014, 'cu3', nu=6, nv=4) for r in range(3) for k in range(int((L-.44)/.17))]; [boule(u, -.405, .135, .009, 'lai', nu=5, nv=3) for u in np.arange(-L/2+.05, L/2, .075)]
        [tour_x(sx*(L/2-.09), sy*.30, 0, [(.02, 0), (.035, .05), (.035, .12)], 'ac3', 9) for sx in S2 for sy in S2]
def fauteuil_v(x, y, rz):   # le fauteuil voltaire, dos à +y : le bois sculpté, le cuir capitonné
    with G.at(x, y, 0, rz=rz):
        lz(-.28, .28, -.30, .24, .36, .44, 'ac', .02); boule(0, -.03, .46, .27, 'cv2', (1, .95, .28), F3(16, 10, 7), F3(9, 6, 4), .5); P = [(.20, .44), (.25, .70), (.27, .95), (.33, 1.18), (.31, 1.30)]; w = lambda z: .27-.03*max(0, z-1.)*3; nappe([[(u*w(z), y_-.05*math.cos(u*1.45)+.05, z) for u in np.linspace(-1, 1, F3(9, 6, 4))] for y_, z in P], 'cv2', vers=(0, -1, 0), L=9); nappe([[(u*w(z), y_+.06, z) for u in (-1, 1)] for y_, z in P], 'cvs', vers=(0, 1, 0), L=9)
        for s in S2: lisr([(s*.28, y_+.03, z) for y_, z in P], .026, 'ac', F3(7, 5, 4), 3); lisr([(s*.29, .22, .74), (s*.32, .0, .70), (s*.32, -.22, .68), (s*.31, -.29, .62), (s*.30, -.24, .58)], .026, 'ac', F3(7, 5, 4), 3); lisr([(s*.29, -.24, .60), (s*.27, -.27, .40)], .022, 'ac', 6, 2); lisr([(s*.25, -.26, .40), (s*.27, -.31, .2), (s*.25, -.27, .0)], [.035, .022, .018], 'ac', 6, 3); lisr([(s*.25, .20, .40), (s*.25, .26, .2), (s*.25, .34, .0)], [.030, .022, .018], 'ac', 6, 3)
        lisr([(-.25, .32, 1.28), (-.12, .335, 1.36), (0, .34, 1.33), (.12, .335, 1.36), (.25, .32, 1.28)], .028, 'ac', F3(7, 5, 4), 3); LOIN or [boule(u, .19+.10*(z-.6), z, .010, 'cvs', nu=5, nv=3) for z in (.70, .86, 1.02, 1.16) for u in (-.14, 0, .14)]
def lampe_r(x, y, z, h=.42, pied='bla'): tour_x(x, y, z, [(.06, 0), (.065, .02), (.05, h*.12), (.07, h*.30), (.02, h*.50), (.012, h*.62)], pied, F3(14, 9, 6)); lathe(x, y, z+h*.55, [(.15, 0), (.085, h*.42)], 'org', F3(18, 11, 7), L=9, ferme=False); lathe(x, y, z+h*.55, [(.146, .001), (.082, h*.418)], 'lampe', F3(18, 11, 7), L=9, ferme=False); globe(x, y, z+h*.68, .032)
def piano(x, y, rz):   # le piano droit : le clavier, le pupitre, les bougeoirs, la partition ; dos à +y
    with G.at(x, y, 0, rz=rz):
        lz(-.74, .74, .0, .30, 0, 1.24, 'ac', .015); lz(-.77, .77, -.04, .32, 1.24, 1.28, 'ac3', .012); lz(-.74, .74, -.32, .02, .62, .72, 'ac', .015); lz(-.66, .66, -.30, -.12, .72, .735, 'bla', .003); [lz(*sorted((s*.74, s*.67)), -.34, .02, .60, .86, 'ac3', .02) for s in S2]
        if not LOIN: [lz(-.655+k*.0252-.0006, -.655+k*.0252+.0006, -.301, -.12, .735, .7365, 'no2', 0) for k in range(1, 52, 1 if PLEIN() else 3)]; [bt(-.655+k*.0252-.007, -.655+k*.0252+.007, -.24, -.12, .735, .748, 'no', .002) for k in range(1, 52) if k % 7 in (1, 2, 4, 5, 6)]
        [tour_x(s*.68, -.27, 0, [(.045, 0), (.05, .06), (.03, .12), (.045, .42), (.03, .52), (.05, .60)], 'ac3', F3(12, 8, 6)) for s in S2]
        with G.at(0, 0, 0): profil([(-.66, .82), (.66, .82), (.66, 1.18), (-.66, 1.18)], [(0, 0), (0, .012), (.03, .02), (.05, .003)], 'ac2', L=9); profil([(-.66, .10), (.66, .10), (.66, .54), (-.66, .54)], [(0, 0), (0, .012), (.03, .02), (.05, .003)], 'ac2', L=9)
        lz(-.30, .30, -.07, -.02, .84, .86, 'ac3', .004); [lz(*sorted((s*.005, s*.20)), -.035, -.03, .86, 1.12, 'bla', .001) for s in S2]; LOIN or [lz(s*.10-.08, s*.10+.08, -.0365, -.035, .90+.045*q, .902+.045*q, 'no2', 0) for s in S2 for q in range(5)]
        for s in S2: lisr([(s*.5, .0, 1.02), (s*.5, -.09, 1.0), (s*.5, -.12, 1.06)], .010, 'lai', 6, 3); tour_x(s*.5, -.12, 1.06, [(.03, 0), (.012, .015), (.012, .15), (0, .155)], 'cre', 7)
        lampe_r(.50, .14, 1.28, .42, 'lai'); tour_x(-.42, .14, 1.28, [(.075, 0), (.075, .03), (.04, .05), (.09, .12), (.095, .17), (.045, .21), (.04, .23)], 'mbl', F3(14, 9, 6)); boule(-.42, .13, 1.58, .068, 'mbl', (.85, 1, 1.15), F3(12, 8, 6), F3(8, 6, 4)); boule(-.42, .16, 1.60, .072, 'mbl', (.95, 1, 1.1), F3(12, 8, 6), F3(8, 6, 4)); livres(-.22, .22, .08, 1.28, .22, .15)
        tour_x(0, -.62, 0, [(.17, 0), (.15, .03), (.03, .06), (.03, .42), (.16, .46)], 'ac3', F3(14, 9, 6)); tour_x(0, -.62, .46, [(.18, 0), (.19, .03), (.17, .07), (0, .08)], 'cv2', F3(16, 10, 7))
HX, HY0, HY1, HH = 2.6, 72., 78.2, 4.5
def lambris_h(x0, x1, y=0., n=None):   # le soubassement rouge à panneaux, le papier rayé, la corniche ; face à -y
    L = x1-x0; pan(x0, x1, 1.02, HH, y, 'papc', .8); LOIN or [pan(u-.055, u+.055, 1.05, HH-.12, y-.003, 'pap2', 1.2) for u in pas(x0, x1, .26)]; lz(x0, x1, y-.03, y+.01, 0, 1.0, 'acr', .006); lz(x0, x1, y-.06, y+.01, .98, 1.05, 'ac4', .012); lz(x0, x1, y-.05, y+.01, 0, .13, 'ac5', .008)
    with G.at(0, y-.03, 0): [profil([(u-.33, .24), (u+.33, .24), (u+.33, .88), (u-.33, .88)], [(0, 0), (0, .014), (.03, .022), (.05, .003)], 'ac4', L=9) for u in pas(x0, x1, .82) if L > .7]
    with G.at(0, y, 0): bande(x0, x1, [(0, HH-.18), (.03, HH-.17), (.05, HH-.10), (.12, HH-.05), (.13, HH), (0, HH)], 'cr2')
def hall():
    for i in range(int((2*HX)/.14) if not LOIN else 1):   # le parquet, lame à lame
        x0, x1 = (-HX+i*.14, min(HX, -HX+(i+1)*.14-.003)) if not LOIN else (-HX, HX); ys = [HY0, *(HY0+np.cumsum([rj(.7, 1.5) for _ in range(6)])), HY1] if PLEIN() else [HY0, HY0+3, HY1]; ys = sorted({min(max(HY0, q), HY1) for q in ys}); [plat(x0, x1, a, b-.003, .02, ('par', 'pa2', 'pa3')[int(rj(0, 3))], p=9) for a, b in zip(ys, ys[1:])]
    plat(-HX, HX, HY0, HY1, .012, 'cu3'); plat(-HX, HX, HY0, HY1, HH, 'cr2', -1)
    with G.at(0, HY0, 0, rz=pi):   # le dos de la devanture
        for a, b in ((-HX, -.5), (.5, HX)): lz(a, b, -.02, .02, 0, .86, 'acr', .006); 
        pan(-HX, HX, 3.0, HH, -.07, 'papc', .8); [pan(*sorted((s*2.0, s*HX)), .86, 3.0, -.07, 'papc') for s in S2]; [lz(x-.10, x+.10, -.10, .0, 0, 3.0, 'ac4', .01) for x in (-1.91, -.52, .52, 1.91)]; lz(-2, 2, -.10, 0, 2.86, 3.05, 'ac4', .01); lz(-2, 2, -.09, 0, .84, .90, 'ac4', .01)
    with G.at(-HX, 0, 0, rz=pi/2): lambris_h(HY0, HY1)
    OY0, OY1 = HY1-1.15, HY1-.12
    with G.at(HX, 0, 0, rz=-pi/2): lambris_h(-OY0, -HY0); [lz(-y-.05, -y+.05, -.06, .02, 0, 4.4, 'ac4', .01) for y in (OY0, OY1)]; lz(-OY1, -OY0, -.06, .02, 4.3, 4.4, 'ac4', .01); pan(-OY1, -OY0, 4.38, HH, 0, 'papc')
    with G.at(0, HY1, 0): lambris_h(-HX, HX)
    plat(HX, HX+1.8, OY0, OY1, 14*.17, 'tpv'); [nappe([[(x, y, z) for x in (HX, HX+1.8)] for z in (0, 4.4)], 'pap2', vers=(0, v, 0), L=9) for y, v in ((OY0, 1), (OY1, -1))]; flanc(HX+1.8, OY0, OY1, 2.3, 4.4, 'ac5', -1); LAMPES[G.cur].append((HX+.9, HY1-.6, 3.8)); globe(HX+.9, HY1-.6, 4.05, .09)
    tapis_(-1.25, 1.05, HY0+.75, HY0+3.75, .028)
    # le lustre
    z = HH-.62; y = HY0+2.4; tube([(0, y, z), (0, y, HH)], .012, 'lai', 6, L=9); lathe(0, y, HH-.05, [(.02, 0), (.10, .02), (.13, .05)], 'or1', F3(16, 10, 7), L=9); tour_x(0, y, z-.14, [(0, 0), (.03, .02), (.07, .09), (.04, .15), (.02, .22)], 'or1', F3(14, 9, 6)); 
    for t in np.arange(6)*pi/3: lisr([(0, y, z), (.16*math.cos(t), y+.16*math.sin(t), z-.09), (.30*math.cos(t), y+.30*math.sin(t), z-.06), (.38*math.cos(t), y+.38*math.sin(t), z+.05)], .011, 'or1', 6, 4); X, Y = .38*math.cos(t), y+.38*math.sin(t); lathe(X, Y, z+.05, [(.045, 0), (.02, .02), (.014, .03), (.014, .10)], 'or1', 8, L=9); globe(X, Y, z+.18, .036); LOIN or [boule(.38*math.cos(t+q*.18), y+.38*math.sin(t+q*.18), z-.01-.05*math.sin(q*1.05), .012, 'qua', nu=5, nv=4) for q in range(1, 6)]
    LAMPES[G.cur] += [(0, y, z-.35), (1.7, HY1-3.9, 2.1), (-1.6, HY1-1.6, 2.2)]
    # à gauche : les deux canapés, l'étagère de livres, les cadres ; le guéridon et sa plante
    chesterfield(-HX+.46, HY0+1.6, pi/2, 2.1); chesterfield(-HX+.46, HY1-2.6, pi/2, 1.3, 'cv2', 'cvs')
    with G.at(-HX, HY0+1.6, 0, rz=pi/2): lz(-.78, .78, -.22, 0, 1.60, 1.63, 'ac', .006); livres(-.74, .74, -.19, 1.63, .26, .17); [lisr([(u, 0, 1.44), (u, -.14, 1.55), (u, -.2, 1.60)], .012, 'lai', 5, 2) for u in (-.6, .6)]; tableau('q', 4, -.42, 2.38, .44, .44, 'or1', -.005); tableau('q', 6, .30, 2.42, .50, .50, 'or1', -.005); tableau('pho', 9, 1.25, 1.95, .36, .27, 'ac3', -.005, .05); tableau('pho', 18, 2.7, 1.75, .44, .33, 'or1', -.005, .05); tableau('aff', 14, 3.7, 1.95, .40, .60, 'ac3', -.005)
    guer(-1.75, HY0+.45, .02, .28, .74, 'ac2', 'ac'); ficus_(-1.75, HY0+.45, .755, .42, 'bla')
    fauteuil_v(1.45, HY0+.85, -.55+pi+.2*0+pi/2*0-.0+pi if False else -.6); fauteuil_v(1.3, HY1-2.05, .2)
    piano(HX-.33, HY1-3.95, -pi/2)
    with G.at(HX, HY1-3.95, 0, rz=-pi/2):   # le portrait ovale : un profil en médaillon
        zc = 2.35; T = np.linspace(0, 2*pi, F3(29, 17, 11)); nappe([[(k_*.25*math.cos(t), -s, zc+k_*.32*math.sin(t)) for t in T] for k_, s in ((.80, .012), (.84, .035), (.92, .05), (1, .03), (1, 0))], 'or1', vers=(0, -1, 0), L=9); G.add([(.2*math.cos(t), -.012, zc+.256*math.sin(t)) for t in T[:-1]], [np.arange(len(T)-1)[None]], 'cre', L=9); Q = [(-.07, -.17), (-.02, -.06), (-.055, -.045), (-.05, -.02), (-.066, .0), (-.05, .015), (-.075, .035), (-.052, .07), (-.045, .11), (.0, .145), (.06, .13), (.095, .07), (.09, -.02), (.06, -.07), (.11, -.13), (.13, -.17)]; G.add([(x*.95, -.018, zc+z_*1.05) for x, z_ in Q], [np.array([[i, (i+1) % 16, 15-0 if False else (i+2) % 16] for i in range(0)] or [list(range(16))])], 'cu3', L=9, dehors=False)
    # la cheminée de marbre, le miroir doré, les deux petites lampes
    with G.at(HX, HY1-2.5, 0, rz=-pi/2):
        lz(-.68, .68, -.40, 0, 1.08, 1.15, 'mbr', .014); lz(-.60, .60, -.30, 0, .84, 1.08, 'mbr', .012); [lz(*sorted((s*.60, s*.38)), -.32, 0, 0, .86, 'mbr', .012) for s in S2]; LOIN or [volute(s*.49, -.33, .80, .09, s=s, e=.05, plan='xz', m='mbr') for s in S2]; pan(-.38, .38, .02, .84, -.06, 'no'); [flanc(s*.38, -.30, -.06, .02, .84, 'no2', -s) for s in S2]; boule(0, -.32, .96, .07, 'mbr', (1.5, .5, 1), 9, 6); [lisr([(-.24, -.2+.06*q, .10+.05*q), (.22, -.17+.05*q, .12+.04*q)], .040, 'cu3', 7, 1) for q in range(3)]; lz(-.5, .5, -.62, -.40, 0, .025, 'mbr', .006)
        pan(-.44, .44, 1.32, 2.62, -.02, 'mir', 9); cadre(-.44, .44, 1.32, 2.62, 'or1', -.02, .06, .09); LOIN or (acanthe(0, -.07, 2.66, .28, .34, 'or1'), [volute(s*.22, -.07, 2.74, .10, s=s, e=.04, plan='xz', m='or1') for s in S2]); [lampe_r(s*.48, -.20, 1.15, .36, 'or1') for s in S2]; pendule(0, -.18, 1.15, .30, 0); LAMPES[G.cur].append((HX-.8, HY1-2.5, 1.9))
    reception(); escalier_h()
def reception():
    x, y = -1.5, HY1-1.2
    with G.at(x, y, 0):
        lz(-.65, .65, -.28, .28, 0, 1.06, 'ac', .014); lz(-.72, .72, -.34, .32, 1.06, 1.11, 'ac3', .016); lz(-.67, .67, -.31, .30, 0, .12, 'ac3', .01)
        with G.at(0, -.28, 0): [profil([(u-.19, .20), (u+.19, .20), (u+.19, .92), (u-.19, .92)], [(0, 0), (0, .016), (.03, .028), (.06, .004)], 'ac2', L=9) for u in (-.43, 0, .43)]; LOIN or [ornement(u, .56, .34, -.012, 'or2') for u in (-.43, 0, .43)]
        lampe_r(-.46, .02, 1.11, .46, 'bla'); tour_x(.36, -.12, 1.11, [(.05, 0), (.05, .01), (.045, .03), (.02, .055), (.006, .06), (.006, .075), (0, .076)], 'lai', F3(14, 9, 6)); lz(-.16, .16, -.20, .04, 1.11, 1.125, 'vt', .003); lz(-.15, .15, -.19, .03, 1.125, 1.14, 'bla', .003); tube([(.05, -.10, 1.145), (.14, .0, 1.15)], .005, 'no', 5, L=9); lz(.40, .60, .06, .22, 1.11, 1.17, 'no', .015); lisr([(.40, .14, 1.20), (.50, .14, 1.215), (.60, .14, 1.20)], [.024, .014, .024], 'no', 6, 2)
    with G.at(0, HY1, 0):   # le tableau des clés, la pendule, les cadres
        a, b, z0, z1 = -2.35, -1.45, 1.45, 2.10; lz(a, b, -.05, 0, z0, z1, 'ac3', .006); cadre(a, b, z0, z1, 'ac2', -.04, .03, .04)
        for r in range(4):
            for k in range(8): u, w = a+.06+k*.111, z0+.02+r*.158; bt(u-.045, u+.045, -.052, -.049, w, w+.135, 'cui', .001); LOIN or (boule(u, -.058, w+.11, .007, 'lai', nu=5, nv=3), tube([(u, -.062, w+.105), (u+.004, -.062, w+.03)], .005, 'lai', 4, L=9), bt(u-.012, u+.018, -.066, -.060, w+.008, w+.04, 'bdx', .002)) if (r*5+k*3) % 7 else 0
        montre(-1.9, 2.42, .15, 2, 0.); tableau('q', 5, -1.05, 2.35, .42, .42, 'or1', -.005); tableau('pho', 11, -.45, 2.65, .42, .32, 'or1', -.005, .04); tableau('q', 6, .35, 3.10, .38, .38, 'or1', -.005)
def escalier_h():   # l'escalier tournant au tapis vert, sa rampe de bois sur barreaux de fer ; le même tracé que l'on contourne dans le jeu
    hs, W, S_ = .17, 1., []; sx, sy = -.05, HY1-1.75
    for k in range(2): S_.append((sx, sy+k*.27, pi/2))
    R0 = .62; cx, cy = sx+R0, sy+.27+.05
    for k in range(1, 6): a = pi-k*(pi/2)/5; S_.append((cx+math.cos(a)*R0, cy+math.sin(a)*R0, pi/2-k*(pi/2)/5))
    for k in range(1, 8): S_.append((cx+k*.27, cy+R0, 0))
    P_ = []
    for k, (x, y, d) in enumerate(S_):   # d : vers où l'on monte
        z = (k+1)*hs
        with G.at(x, y, 0, rz=d-pi/2): lz(-W/2, W/2, -.15, .16, 0, z-.03, 'ac2', .004); lz(-W/2-.02, W/2+.02, -.175, .16, z-.03, z, 'ac', .008); lz(-W/2+.10, W/2-.10, -.18, .16, z-.028, z+.006, 'tpv', .008); lz(-W/2+.10, W/2-.10, -.158, -.148, z-hs, z-.03, 'tpv', .003); LOIN or tube([(-W/2+.08, -.165, z-hs+.012), (W/2-.08, -.165, z-hs+.012)], .008, 'lai', 5, L=9)
        gx, gy = -math.sin(d), math.cos(d); xr, yr = x+gx*(W/2-.05), y+gy*(W/2-.05)
        if yr < HY1-.02: tube([(xr, yr, z), (xr, yr, z+.86)], .010, 'fer', 5, L=9); LOIN or lathe_ann2(xr, yr, z+.42, d); 
        P_.append((xr, min(yr, HY1-.05), z+.88))
    with G.at(sx, sy-.30, 0): boule(0, 0, .085, .66, 'ac', (1, .42, .128), F3(28, 16, 10), F3(8, 6, 4), .4); lathe(0, 0, .165, [(.001, 0)], 'tps', 6, L=9) if False else plat(-.42, .42, -.18, .16, .172, 'tps')
    xn, yn = sx-(W/2-.05), sy-.34; tour_x(xn, yn, .16, [(.05, 0), (.055, .03), (.03, .07), (.026, .5), (.042, .54), (.026, .58), (.026, .92), (.045, .96)], 'lai', F3(14, 9, 6)); boule(xn, yn, 1.19, .062, 'lai', nu=F3(14, 9, 6), nv=F3(9, 6, 4)); lisr([(xn, yn, 1.10)]+P_, .030, 'ac2', F3(8, 6, 5), F3(3, 2, 1))
    # le vase de fleurs blanches sur sa colonne ; la malle sous l'escalier
    x, y = .75, sy-.05; tour_x(x, y, .02, [(.15, 0), (.15, .05), (.10, .09), (.085, .14), (.075, .84), (.12, .90), (.13, .95)], 'mbl', F3(18, 11, 7)); vase(x, y, .97, .32, 4); R2 = np.random.default_rng(3)
    for q in range(F3(26, 14, 7)): a, t = q*2.4, math.sqrt((q+.5)/F3(26, 14, 7)); X, Y, Z = x+.19*t*math.cos(a), y+.19*t*math.sin(a), 1.44+.16*(1-t*t); boule(X, Y, Z, .042, ('bla', 'cre')[q % 2], (1, 1, .8), F3(10, 7, 4), F3(7, 5, 3)); tube([(x, y, 1.24), (X, Y, Z)], .004, 'vrt', 4, L=9); q % 3 or feuille((X, Y, Z-.03), (math.cos(a), math.sin(a), .1), .12, .05, 'vrt')
def lathe_ann2(x, y, z, d): tube([(x+.055*math.cos(t)*math.cos(d), y+.055*math.cos(t)*math.sin(d), z+.075*math.sin(t)) for t in np.linspace(0, 2*pi, 11)], .006, 'fer', 4, L=9)
def terrasse():   # devant le café : les tables hautes et leurs tabourets, l'ardoise ; plus loin les tourniquets
    for y in (9.2, 12., 14.8):
        tour_x(-1.32, y, 0, [(.19, 0), (.18, .02), (.03, .06), (.026, .95), (.06, 1.0), (.10, 1.01)], 'fer', F3(16, 10, 7)); tour_x(-1.32, y, 1.01, [(.25, 0), (.255, .012), (.25, .025)], 'mbl', F3(22, 13, 8))
        for s in S2: Y = y+s*.52; tour_x(-1.32, Y, .70, [(.15, 0), (.165, .02), (.15, .045), (0, .05)], 'tps', F3(16, 10, 7)); [tube([(-1.32+.11*math.cos(t), Y+.11*math.sin(t), .70), (-1.32+.17*math.cos(t), Y+.17*math.sin(t), 0)], .013, 'ac', F3(6, 5, 4), L=9) for t in np.arange(4)*pi/2+pi/4]; LOIN or lathe(-1.32, Y, .24, [(.150, 0), (.150, .014)], 'lai', 16, L=9, ferme=False)
        LOIN or (tour_x(-1.40, y+.06, 1.035, [(.06, 0), (.07, .008), (.02, .01), (.04, .06), (.036, .06), (0, .03)], 'bla', 12), bouteille(-1.24, y-.08, 1.035, .24, 'bts'), tour_x(-1.38, y-.12, 1.035, [(.045, 0), (.06, .03), (.05, .025), (0, .01)], 'jau', 10))
    [table_the(1.25, y) for y in (57.6, 60.4, 63.2)]; chariot(.98, 54.4)
    chevalet(-1.42, 16.9, pi/2, None, ['PLAT DU JOUR', 'Pot-au-feu', '45 F', 'Tarte maison', '18 F'])
    for y in (26.2, 60.6): chevalet(-1.42 if y > 40 else 1.42, y, pi/2 if y > 40 else -pi/2, ('aff', 14) if y < 40 else ('aff', 10))
    for x, y in ((1.45, 12.0), (-1.42, 66.2)): tourniquet(x, y, 0, 1.65)
def table_the(x, y):   # la petite table nappée du salon de thé et ses deux chaises
    guer(x, y, 0, .30, .74, 'mbl', 'lai'); [chaise_b(x, y+s*.55, 0, 0 if s > 0 else pi, 'cre', 'papv') for s in S2]; tour_x(x+.05, y+.04, .74, [(.05, 0), (.055, .02), (.035, .10), (.04, .12)], 'bla', F3(12, 8, 6)); LOIN or [boule(x+.05+.04*math.cos(a), y+.04+.04*math.sin(a), .90, .026, ('ros', 'bla')[k % 2], nu=6, nv=4) for k, a in enumerate(np.arange(6)*1.047)]
def chariot(x, y):   # la voiture du marchand de glaces : blanche et dorée, quatre colonnes torses, sa grande roue
    with G.at(x, y, 0, rz=-pi/2):
        lz(-.55, .55, -.28, .28, .35, .90, 'bla', .02); lz(-.58, .58, -.31, .31, .88, .93, 'or1', .01); cadre(-.45, .45, .44, .82, 'or1', -.28, .012, .02); lettres('GLACES', 0, -.285, .58, .13, .006, 'bdx', SI, 1.1, 9)
        for k in range(4): X = -.36+k*.24; tour_x(X, 0, .93, [(.09, 0), (.09, .10), (.10, .11)], 'arg', F3(14, 9, 6)); boule(X, 0, 1.03, .075, ('ros', 'gan', 'vrc', 'cre')[k], (1, 1, .7), F3(10, 7, 5), F3(6, 4, 3))
        [tube([(sx*.50+.022*math.cos(t*22), sy*.23+.022*math.sin(t*22), .93+1.12*t) for t in np.linspace(0, 1, F3(30, 16, 7))], .018, 'or1', F3(6, 5, 4), L=9) for sx in S2 for sy in S2]
        lz(-.66, .66, -.38, .38, 2.05, 2.16, 'bla', .012); lz(-.68, .68, -.40, .40, 2.03, 2.07, 'or1', .008); G.add([(sx*.64, sy*.36, 2.16) for sx in S2 for sy in S2]+[(0, 0, 2.52)], [np.array([[0, 2, 4], [2, 3, 4], [3, 1, 4], [1, 0, 4]])], 'cre', L=9, dehors=True); boule(0, 0, 2.55, .045, 'or1', nu=9, nv=6)
        lathe_y0(-.32, -.30, .34, [(.33, 0), (.33, .035), (.29, .035), (.29, 0)], 'bla'); [tube([(-.32+.05*math.cos(a), -.32, .34+.05*math.sin(a)), (-.32+.30*math.cos(a), -.32, .34+.30*math.sin(a))], .012, 'or1', 5, L=9) for a in np.arange(8)*pi/4]; lathe_y0(-.32, -.31, .34, [(.06, 0), (.06, .04), (0, .05)], 'or1'); [lz(.40, .45, sy*.22-.025, sy*.22+.025, 0, .36, 'bla', .006) for sy in S2]
def ouverture():   # au bout, à gauche : le passage tourne ; le linteau et son inscription
    with au_mur(1, -2, YC0, YC1):
        L = YC1-YC0; lz(0, L, -.06, .20, 4.55, 5.05, 'cr2', .014); pan(0, L, 5.0, ZV, 0, 'crm', .9); profil([(.35, 5.35), (L-.35, 5.35), (L-.35, 6.7), (.35, 6.7)], [(0, 0), (0, .03), (.04, .05), (.08, .01)], 'cr2', L=9); lettres('GALERIE', L/2, 0, 6.12, .26, .02, 'or2', 'LiberationSerif-Bold.ttf', 1.1, 9); lettres('GRANGE-BATELIÈRE', L/2, 0, 5.68, .19, .02, 'or2', 'LiberationSerif-Bold.ttf', 1.05, 9)
        for a in (.0, L-.24): lz(a, a+.24, -.05, .22, 0, 4.55, 'mbr', .012); lz(a-.02 if a else a, a+.26 if not a else a+.24, -.08, .24, 0, .24, 'mbn', .012); LOIN or acanthe(a+.12, -.05, 4.22, .28, .22, 'or2')
def facade_l(x0, x1, z0, et, rdc, m='crm'):   # une façade d'en face, vue de loin : le rez-de-chaussée des boutiques, les étages, les balcons, le toit de zinc
    h = 3.1; L = x1-x0; pan(x0, x1, z0, z0+3.9, 0, 'cr3', 2.5)
    for k, x in enumerate(pas(x0, x1, 4.)): w = 1.7; lz(x-w, x+w, -.12, .02, z0, z0+3.3, rdc[k % len(rdc)], .01); lz(x-w+.12, x+w-.12, -.15, -.10, z0+.7, z0+2.5, 'vf2', .003); lz(x-w-.05, x+w+.05, -.18, .02, z0+2.7, z0+3.35, rdc[(k+1) % len(rdc)], .01); lz(x-w+.3, x+w-.3, -.19, -.17, z0+2.95, z0+3.12, 'or3', .003); lisr([(x-w, -.15, z0+2.62), (x-w, -1.0, z0+2.42)], .02, 'fer', 4, 1); nappe([[(x+u*w, y, z) for u in (-1, 1)] for y, z in ((-.14, z0+2.72), (-1.1, z0+2.40), (-1.1, z0+2.22))], ('tps', 'cvs', 'ble')[k % 3], vers=(0, -1, 1), L=9)
    for e in range(et):
        z = z0+3.9+e*h; pan(x0, x1, z, z+h, 0, m, 2.5); lz(x0, x1, -.16 if e else -.5, .02, z-.10, z+.05, 'cr2', .01); e in (0, et-1) and [lz(x0, x1, -.48, -.45, z+q, z+q+.03, 'fer', .002) for q in (.12, .92)]
        for x in pas(x0, x1, 2.4): lz(x-.55, x+.55, -.03, .02, z+.12, z+2.35, 'vf2', .003); [lz(x+s*.60-.07, x+s*.60+.07, -.08, .02, z+.05, z+2.45, 'cr2', .006) for s in S2]; lz(x-.72, x+.72, -.14, .02, z+2.42, z+2.62, 'cr2', .008); lz(x-.025, x+.025, -.06, .0, z+.12, z+2.35, 'bla', .002); [lz(x-.55, x+.55, -.05, .0, z+q, z+q+.04, 'bla', .002) for q in (.85, 1.6)]; [bt(u-.012, u+.012, -.48, -.455, z+.12, z+.95, 'fer') for u in np.arange(x-1.1, x+1.2, .2)] if e in (0, et-1) else [bt(x-.55, x+.55, -.12, -.09, z+q, z+q+.03, 'fer') for q in (.35, .6, .85)]
    z = z0+3.9+et*h; lz(x0, x1, -.35, .05, z-.1, z+.2, 'cr2', .02); nappe([[(x, y, zz) for x in np.linspace(x0, x1, 12)] for y, zz in ((-.1, z+.2), (1.2, z+3.0))], 'gr', vers=(0, -1, 1), L=9); [lz(x-.6, x+.6, .1, 1.0, z+.5, z+2.3, 'cr2', .01) or lz(x-.4, x+.4, .06, .12, z+.7, z+2.1, 'vf2', .003) for x in pas(x0, x1, 2.4)]
def boulevard():   # dehors : le trottoir, les platanes, l'autre côté du boulevard Montmartre
    n = 'b_inB'; G.objet(N(n)); LAMPES[n] = [(x, -14., 9.) for x in (-12, 0, 12)]; plat(-22, 22, -7, -.5, -.02, 'mbg', p=2.5); plat(-22, 22, -20, -7, -.16, 'gr', p=2.5); lz(-22, 22, -7.1, -6.85, -.16, -.01, 'mbl', .01); plat(-22, 22, -26, -20, -.02, 'mbg', p=2.5)
    for x in (-7.5, 7.5): lisr([(x, -6, 0), (x+.05, -6, 2.5), (x-.08, -5.9, 5)], [.20, .16, .11], 'cu2', F3(9, 7, 5), 3); lathe(x, -6, -.01, [(.7, 0), (.7, .02), (.25, .02)], 'fer', 16, L=9); R2 = np.random.default_rng(5); [feuille((x+R2.normal(0, 1.2), -6+R2.normal(0, 1.), 5.6+R2.normal(0, .8)), R2.normal(0, 1, 3), .42, .24, ('vrt', 'tpv', 'cv2')[q % 3]) for q in range(F3(420, 200, 90))]
    with G.at(0, -26, 0, rz=pi): facade_l(-22, 22, -.02, 5, ('bdx', 'vt', 'ble', 'ocr', 'no2'))
def chevalet(x, y, rz, img=None, txt=None, H=1.15, w=.32):
    with G.at(x, y, 0, rz=rz):
        for f in S2:
            with G.at(0, -f*.20, 0, rx=-f*.16, rz=0): [lz(*sorted((s*w, s*(w-.05))), -.018, .018, 0, H, 'ac', .005) for s in S2]; [lz(-w, w, -.018, .018, z, z+.05, 'ac', .005) for z in (H-.05, .22)]
            with G.at(0, -f*.20, 0, rz=0 if f > 0 else pi):
                with G.at(0, 0, 0, rx=-.16):
                    if img and img[0] == 'pho': pan(-w+.05, w-.05, .27, H-.05, -.003, 'bla', 9); image(*img, -w+.09, w-.09, .27+(H-.32)*.36, .27+(H-.32)*.36+(2*w-.18)*.73, -.005)
                    elif img: image(*img, -w+.05, w-.05, .27, H-.05, -.004)
                    else: pan(-w+.05, w-.05, .27, H-.05, -.004, 'no2', 9); LOIN or [lettres(t, 0, -.005, H-.19-.155*q, .06 if q else .055, .002, ('jau', 'bla', 'ros', 'bla', 'ros')[q], SI if q else SB, 1, 9) for q, t in enumerate(txt)]
def elements():   # les murs hauts, les potences
    for s in S2:
        with au_mur(s, s*-2, YP, YC0 if s > 0 else 67.4): entresol((YC0 if s > 0 else 67.4)-YP, HB, ZV)
    for i, y in enumerate(np.arange(10.6, 66, 7.2)): lanterne_j(-1 if i % 2 else 1, -1.9 if i % 2 else 1.9, y, 4.6)
    for y, s, t, m, lt in ((20.0, 1, 'PARFUMS', 'bdx', 'or3'), (34., 1, 'SALON|DES MIROIRS', 'ble', 'or3'), (52.3, 1, 'TIMBRES', 'vt', 'or3'), (62.6, 1, "PAIN|D'ÉPICES", 'cre', 'bdx'), (14.9, -1, 'HÔTEL|RONCERAY', 'no', 'or1'), (28., -1, 'CONFISERIE', 'ocr', 'cho'), (52.6, -1, 'LA MAISON|DU ROY', 'bdx', 'or3'), (60.1, -1, 'LE|VALENTIN', 'gs', 'or3'), (66., -1, 'CANNES', 'no', 'or1')):
        with G.at(-s*2, y, 0, rz=s*pi/2): drapeau(t, m, lt, 2.62 if s > 0 else 2.7)
def porte16():
    with au_mur(-1, 2, 36.6, 37.8): lz(0, 1.2, -.10, .10, 2.55, HB, 'no', .01); lz(0, .12, -.10, .10, 0, 2.6, 'no', .01); lz(1.08, 1.2, -.10, .10, 0, 2.6, 'no', .01); lz(.12, 1.08, .0, .05, .02, 2.55, 'no2', .008); [cadre(.24, .96, a, b, 'no', 0., .02, .04) for a, b in ((.2, .95), (1.15, 2.4))]; boule(.90, -.04, 1.05, .035, 'lai', nu=9, nv=6); lettres('16', .6, -.10, 2.72, .22, .02, 'or1', 'LiberationSerif-Bold.ttf', 1, 9); LOIN or [lz(.98, 1.06, -.105, -.09, 1.2+.08*q, 1.25+.08*q, 'lai', .003) for q in range(4)]
def modeles():
    for n, f in [*[(f'a{k}', statues.apotre(k)) for k in range(4)], ('fem', sans(statues.apotre(4), barbe=0, cheveux=0, voile=1)), ('gen', statues.genoux), ('vie', statues.vierge)]:
        if n not in statues.MOD: modele(n, f, .011, 620, 160); modele('R'+dict(fem='f', gen='g', vie='v').get(n, n[1:]), f, .008, 2600, 700)
def galerie():
    n = 'b_inJ'; G.objet(N(n)); LAMPES[n] = [(0, y, 8.7, 3., 1.1) for y in np.arange(9., 72, 3.6)]+[(0, -.6, 3.2, 1.6, .8)]; G.objet(N('v_gl')); G.objet(N('v_glo')); G.objet(N('v_ciel')); G.objet(N(n)); sol_(); porche(); boutiques_j(OUEST, 1, -2, 0, HB); boutiques_j(EST, -1, 2, 0, HB); porte16(); elements(); verriere_(YP, YC1); fond_sud(); grevin(); sortie_g(); chopin(); terrasse(); ouverture()
    n = 'b_inH'; G.objet(N(n)); LAMPES[n] = []; hall(); boulevard()
def preparer(f):
    global LOIN, R_, NR, RJ, G_
    def tout(loin):
        global LOIN, RJ
        LOIN = loin; RJ = np.random.default_rng(11); sculpt.FIN = .5 if (loin or MOB) else 1.; modeles(); LAMPES.clear(); f()
    return tout
SANS_FOND = True
def finir(nom, f):
    tout = preparer(f); tout(False); [G.objs.pop(n) for n in list(G.objs) if not G.objs[n]]; U_ = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in U_]; print(len(MAT), 'matières'); finition(nom, sols={n: None for n in G.objs}, vu=('v_gl', 'v_glo', 'v_ciel'), r_l=.05, clair=.12, doux=.92)
if __name__ == '__main__' and os.path.basename(sys.argv[0]) == 'jouffroy.py': finir('jouffroy', galerie)

# Le passage Verdeau (1846-1847), dans l'axe du passage Jouffroy, de la rue de la Grange-Batelière (y = 0) au 31 bis, rue du Faubourg-Montmartre (y = 75) : 75 m de long, 3,75 m de large
#   python verdeau.py <dossier> [échantillons] [leger|compte]     le sol à z = 0 ; les outils et les objets sont ceux du passage Jouffroy, l'architecture est la sienne
import os; __file__ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jouffroy2.py'); exec(compile(open(__file__).read(), __file__, 'exec'))
W, HV, ZT, ZR, LV, PO = 1.875, 3.5, 7.5, 10.3, 75., 3.2   # demi-largeur, boutiques, corniche, faîte, longueur, porches
for n, c, k in (('vd1', '#d6ccb4', dict(tex='peint', ech=1.3)), ('vd2', '#efe7d2', dict(tex='peint', ech=1.3)), ('da1', '#e6dfce', dict(tex='granito', ech=1.1)), ('da2', '#cdc4b0', dict(tex='granito', ech=1.1)), ('da3', '#4a4440', dict(tex='granito', ech=.9)), ('mui', '#e7dac0', dict(tex='platre', ech=2.))): mat(n, c, **k)
def sol_v():   # de grands carreaux de pierre pâle, un cabochon noir à chaque coin, la bordure
    c = W/4 if not LOIN else W/2; nx, ny = round(2*(W-.16)/c), round((LV-.0)/c); cx, cy = 2*(W-.16)/nx, LV/ny; q = cx*.17
    for i in range(nx):
        for j in range(ny): x, y = -(W-.16)+i*cx, j*cy; G.add([(x+q, y, 0), (x+cx-q, y, 0), (x+cx, y+q, 0), (x+cx, y+cy-q, 0), (x+cx-q, y+cy, 0), (x+q, y+cy, 0), (x, y+cy-q, 0), (x, y+q, 0)], [np.arange(8)[None]], 'da1' if (i+j) % 2 else 'da2', L=9)
    for i in range(nx+1):
        for j in range(ny+1): x, y = -(W-.16)+i*cx, j*cy; a, b = max(-(W-.16), x-q), min(W-.16, x+q); G.add([(a, y, 0), (x, max(0, y-q), 0), (b, y, 0), (x, min(LV, y+q), 0)], [np.arange(4)[None]], 'da3', L=9)
    for s in S2: plat(*sorted((s*(W-.16), s*(W-.11))), 0, LV, .002, 'da3', p=1.5); plat(*sorted((s*(W-.11), s*W)), 0, LV, .001, 'mbl', p=1.5)
def etage_v(L, P=3.45):   # l'étage : les fenêtres en plein cintre, les pilastres cannelés, les médaillons, la frise et ses denticules
    k = max(1, round(L/P)); P = L/k; z0, z1 = HV, ZT; r, b, hs = .66, z0+.72, z0+2.25; T = np.linspace(0, pi, F3(17, 11, 7))
    for i in range(k):
        c = (i+.5)*P; h = P/2
        for x0, x1, a, d in ((c-h, c-r, z0, z1), (c+r, c+h, z0, z1), (c-r, c+r, z0, b)): pan(x0, x1, a, d, 0, 'mui', 1.)
        nappe([[(c+r*math.cos(t), 0, hs+r*math.sin(t)) for t in T], [(c+r*math.cos(t), 0, z1) for t in T]], 'mui', vers=(0, -1, 0), L=9)
        nappe([[(c+r*math.cos(t), y, hs+r*math.sin(t)) for t in T] for y in (0, .18)], 'cr2', vers=(0, 0, -1), L=9); [flanc(c+s*r, 0, .18, b, hs, 'cr2', -s) for s in S2]; plat(c-r, c+r, 0, .18, b, 'cr2'); G.add([(c-r, .18, b), (c+r, .18, b)]+[(c+r*math.cos(t), .18, hs+r*math.sin(t)) for t in T], [np.arange(len(T)+2)[None]], 'vfe', L=9)
        [bt(x-.026, x+.026, .10, .15, b, hs+(r if abs(x-c) < .1 else 0), 'bla', .005) for x in (c-r+.03, c, c+r-.03)]; bt(c-r, c+r, .09, .15, hs-.03, hs+.04, 'bla', .005); bt(c-r, c+r, .09, .15, b, b+.07, 'bla', .005)
        if not LOIN:
            [bt(c-r, c+r, .105, .145, b+(hs-b)*q-.012, b+(hs-b)*q+.012, 'bla') for q in (.35, .68)]; [tube([(c, .12, hs), (c+r*math.cos(t), .12, hs+r*math.sin(t))], .014, 'bla', 4, L=9) for t in (pi*.28, pi*.72)]
            [nappe([[(c+s*(r-.05-(r-.12)*u*(1-.6*math.sin(pi*min(1, (1-t)*1.2)*.5)**2)), .16+.010*math.sin(u*22), b+.06+(hs-b-.08)*t) for u in np.linspace(0, 1, F3(8, 6, 3))] for t in np.linspace(0, 1, F3(6, 4, 3))], 'voi', vers=(0, -1, 0), L=9) for s in S2]; fer_g(c-r, c+r, b, b+.55)
        pr = ((r-.01, 0), (r+.01, .05), (r+.06, .05), (r+.08, .085), (r+.16, .085), (r+.18, .02), (r+.18, 0)); nappe([[(c+q*math.cos(t), -e, hs+q*math.sin(t)) for t in T] for q, e in pr], 'cr2', vers=(0, -1, 0), L=9); [nappe([[(c+s*q, -e, z) for q, e in pr] for z in (b, hs)], 'cr2', vers=(0, -1, 0), L=9) for s in S2]
        lz(c-r-.26, c+r+.26, -.15, .02, b-.11, b, 'cr2', .012); lz(c-.09, c+.09, -.15, .02, hs+r-.02, hs+r+.30, 'cr2', .01); LOIN or [console_v(c+s*(r+.12), b-.11) for s in S2]
    for i in range(k+1):
        x = i*P; a, d = max(0, x-.21), min(L, x+.21); lz(a, d, -.10, .02, z0, z1-.62, 'cr2', .012); lz(max(0, a-.03), min(L, d+.03), -.13, .02, z0, z0+.26, 'cr2', .012); lz(max(0, a-.05), min(L, d+.05), -.16, .02, z1-.72, z1-.62, 'cr2', .01)
        if not LOIN: [bt(u-.016, u+.016, -.114, -.098, z0+.40, z1-1.06, 'mui') for u in (x-.12, x-.04, x+.04, x+.12) if a < u < d]; 0 < x < L and (acanthe(x, -.10, z1-1.02, .28, .30, 'or2'), lathe_y0(x, -.10, z0+1.7, [(.11, 0), (.11, .02), (.08, .03), (.07, .015), (0, .025)], 'or2'))
    bande(0, L, [(0, z1-.62), (.05, z1-.60), (.06, z1-.44), (.03, z1-.42), (.03, z1-.26), (.10, z1-.20), (.12, z1-.12), (.22, z1-.06), (.24, z1+.02), (.05, z1+.05)], 'cr2'); LOIN or [bt(x-.035, x+.035, -.115, -.03, z1-.25, z1-.18, 'cr2') for x in pas(0, L, .16)]
def console_v(x, z): lz(x-.05, x+.05, -.11, .02, z-.20, z, 'cr2', .01); boule(x, -.09, z-.17, .05, 'cr2', nu=8, nv=5)
def verriere_v(y0, y1):   # la haute verrière à deux pentes, ses petits fers en arête de poisson
    P0 = [(-W, ZT), (0, ZR), (W, ZT)]; dans('v_ciel', lambda: nappe([[(x, y, z) for x, z in P0] for y in np.linspace(y0, y1, 12)], 'qua', vers=(0, 0, -1), L=9)); k = round((y1-y0)/3.45); P = (y1-y0)/k; h = ZR-ZT; m = 8
    for i in range(k+1):
        y = y0+i*P; [tube([(s*W, y, ZT), (0, y, ZR-.03)], .042, 'fer', 6, L=9) for s in S2]; tube([(-W, y, ZT+.04), (W, y, ZT+.04)], .016, 'fer', 5, L=9); [lisr([(s*W, y, ZT-.30), (s*W*.90, y, ZT+.50), (s*W*.52, y, ZT+h*.52), (0, y, ZT+h*.62)], .022, 'fer', F3(6, 5, 4), F3(14, 8, 4)) for s in S2]
        if not LOIN: ro = lambda x, z, r: tube([(x+r*math.cos(t), y, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, 15)], .012, 'fer', 5, L=9); ro(0, ZT+h*.77, .20); [ro(s*W*.60, ZT+h*.24, .15) for s in S2]; [ro(s*W*.30, ZT+h*.40, .10) for s in S2]; boule(0, y, ZT+h*.62, .05, 'or2', nu=8, nv=5); boule(0, y, ZT+.04, .05, 'or2', nu=8, nv=5); tube([(0, y, ZT+.04), (0, y, ZT+h*.60)], .010, 'fer', 4, L=9)
    n = round((y1-y0)/(P/m)); d = P/m*2.2   # l'arête de poisson
    for i in range(0, n+1, 1 if not LOIN else 4):
        y = y0+i*P/m
        for s in S2: t = min(1, (y1-y)/d); t > .05 and tube([(0, y, ZR-.03), (s*W*t, y+d*t, ZR-.03-h*t)], .012, 'fe2', 3, L=9)
    [tube([(s*W, y0+(d*(1-t) if False else 0), ZT), (s*W, y1, ZT)], .02, 'fe2', 4, L=9) for s in S2 for t in (1,)]; lz(-.07, .07, y0, y1, ZR-.10, ZR, 'fer', .008); [tube([(s*W*t, y, ZR-.02-h*t) for y in (y0, y1)], .012, 'fe2', 4, L=9) for t in (.33, .66) for s in S2]
def grille_o(z0, z1, w, r=.95):   # la grille haute du portail : les rayons, les volutes, les lances dorées
    [lz(-w, w, -.02, .02, z-.02, z+.02, 'fer', .004) for z in (z0, z1)]; [tube([(q*math.cos(t), 0, z0+q*math.sin(t)) for t in np.linspace(0, pi, F3(19, 11, 7))], .014, 'fer', 5, L=9) for q in (r*.35, r*.62, r)]; [tube([(r*.35*math.cos(t), 0, z0+r*.35*math.sin(t)), (r*math.cos(t), 0, z0+r*math.sin(t))], .010, 'fer', 4, L=9) for t in np.linspace(0, pi, F3(13, 9, 5))]
    if LOIN: return
    [tube([(s*(w-.28)+.20*(1-.8*t)*math.cos(t*13)*s, 0, z1-.32+.20*(1-.8*t)*math.sin(t*13)) for t in np.linspace(0, 1, 27)], .010, 'fer', 5, L=9) for s in S2]; [boule(r*.80*math.cos(t), -.02, z0+r*.80*math.sin(t), .028, 'or2', nu=6, nv=4) for t in np.linspace(.2, pi-.2, 9)]; lathe_y0(0, -.01, z0+.0, [(.14, 0), (.14, .02), (.10, .035), (0, .04)], 'or2')
def porche_v(sens, nom):   # un porche : le plafond bas à caissons, les pilastres, la grille repliée, le tympan de fer ; sens +1 : au début
    z = 4.4; y0 = 0 if sens > 0 else LV
    with G.at(0, y0, 0, rz=0 if sens > 0 else pi):
        plat(-W, W, 0, PO, z, 'plf', -1); [lz(-W, W, y-.11, y+.11, z-.22, z, 'cr2', .012) for y in (.12, PO/2, PO-.12)]; [lz(x-.08, x+.08, .1, PO-.1, z-.16, z, 'cr2', .012) for x in (-W+.1, 0, W-.1)]; LOIN or [lathe(x, y, z-.05, [(0, 0), (.05, .01), (.16, .02), (.18, .05)], 'or2', 14, L=9) for x in (-.95, .95) for y in (PO*.27, PO*.74)]
        pan(-W, W, z-.02, ZT+.02, PO, 'mui', vers=(0, 1, 0)); G.add([(W, PO, ZT), (-W, PO, ZT), (0, PO, ZR)], [np.array([[0, 1, 2]])], 'mui', L=9, dehors=False); G.add([(W, PO, ZT), (-W, PO, ZT), (0, PO, ZR)], [np.array([[2, 1, 0]])], 'mui', L=9, dehors=False)
        with G.at(0, PO, 0, rz=pi):   # au-dessus du porche, côté galerie : l'œil-de-bœuf et l'enseigne
            lathe_y0(0, 0, 6.2, [(.62, -.02), (.62, .05), (.54, .09), (.46, .05), (.44, 0), (0, 0)], 'cr2'); lathe_y0(0, -.02, 6.2, [(.44, 0), (0, .005)], 'vfe'); [tube([(-.44*math.cos(t), -.04, 6.2-.44*math.sin(t)), (.44*math.cos(t), -.04, 6.2+.44*math.sin(t))], .014, 'bla', 4, L=9) for t in (0, pi/3, 2*pi/3)]; bande(-W, W, [(0, 4.42), (.05, 4.44), (.07, 4.60), (.14, 4.66), (.14, 4.72), (0, 4.76)], 'cr2'); lz(-1.55, 1.55, -.06, .02, 4.86, 5.28, 'vt', .012); cadre(-1.50, 1.50, 4.91, 5.23, 'or1', -.06, .008, .012); lettres(nom, 0, -.07, 5.02, .098, .02, 'or1', 'LiberationSerif-Bold.ttf', 1.05, 9)
        for s in S2:
            flanc(s*W, 0, PO, 0, z, 'mui', -s); [lz(*sorted((s*W, s*(W-.10))), y-.20, y+.20, 0, z-.22, 'cr2', .014) for y in (.32, PO-.24)]; lz(*sorted((s*W, s*(W-.05))), .5, PO-.44, 0, .85, 'ac2', .01); lz(*sorted((s*W, s*(W-.09))), .5, PO-.44, .83, .90, 'ac', .01)
            with G.at(s*(W-.0), PO/2, 0, rz=-s*pi/2): tableau('aff', 5 if s > 0 else 10, 0, 1.95, .80, 1.20, 'or1', -.02)
            with G.at(s*(W-.16), .62, 0, rz=s*pi/2*1.0): [tube([(x, 0, .05), (x, 0, 2.9)], .011, 'fer', 5, L=9) for x in np.linspace(-.42, .42, F3(8, 6, 4))]; [lz(-.45, .45, -.014, .014, q, q+.04, 'fer', .003) for q in (.05, 1.0, 1.12, 2.85)]; LOIN or [boule(x, 0, 2.96, .022, 'or2', (1, 1, 2), 6, 4) for x in np.linspace(-.42, .42, 8)]
        with G.at(0, .12, 0): grille_o(3.05, z-.2, W, 1.0)
        globe(0, PO*.5, 3.72, .16); tube([(0, PO*.5, 3.88), (0, PO*.5, z)], .010, 'lai', 5, L=9); lathe(0, PO*.5, 3.85, [(.11, 0), (.07, .06), (.02, .10)], 'lai', F3(12, 8, 6), L=9); LAMPES[G.cur].append(monde(0, PO*.5, 3.3))
C1 = dict(m='vd1', m2='vd2', lt='vt')
OV = [(3.2, 11., dict(nom='CHAMBRE NOIRE · PHOTO', m='no', m2='no2', lt='or1', n=4, porte_=1, vit=v_photo, fond=f_photo, mur='bla', font=SB, hl=.22)), (11., 20., dict(nom='LE CABINET DES MERVEILLES', n=4, porte_=2, vit=v_antiq, fond=f_antiq, mur='papb', hl=.24, **C1)), (20., 29., dict(nom='BANDES DESSINÉES', m='gs', m2='gs2', lt='bla', n=4, porte_=1, vit=v_bd, fond=f_bd, mur='cre', font=SB)), (29., 38., dict(nom='AU FIL DES DAMES', n=4, porte_=2, vit=v_laine, fond=f_laine, mur='papc', font=SI, hl=.28, **C1)),
    (38., 47., dict(nom='DESSINS · GRAVURES', m='bdx', m2='bd2', n=4, porte_=1, vit=v_estampes, fond=f_estampes, mur='papc')), (47., 55.6, dict(nom='CARTES ANCIENNES', n=4, porte_=2, vit=v_cartes, fond=f_cartes, mur='papb', **C1)), (55.6, 63.6, dict(nom='HORLOGERIE', m='vt', m2='vt2', n=4, porte_=1, vit=v_horl, fond=f_horl, mur='papc')), (63.6, LV-PO, dict(nom='SALON DE THÉ', n=4, porte_=1, vit=v_the, fond=f_the, mur='papr', font=SI, hl=.30, **C1))]
EV = [(3.2, 12., dict(nom='LIBRAIRIE ANCIENNE', n=4, porte_=2, vit=v_livres, fond=f_livres, mur='papc', hl=.27, **C1)), (12., 20., dict(nom='TIMBRES · MONNAIES', m='vt', m2='vt2', n=4, porte_=1, vit=v_timbres, fond=f_albums, mur='papc')), (20., 30., dict(nom='AU VIEUX COMPTOIR', m='ac', m2='ac2', n=5, porte_=2, vit=v_cafe, fond=f_cafe, mur='papr', font=SI, hl=.30)), (30., 38., dict(nom="JOUETS D'AUTREFOIS", m='bdx', m2='bd2', lt='or3', n=4, porte_=1, vit=v_epices, fond=f_epices, mur='cre', hl=.24)),
    (38., 46., dict(nom='MINÉRAUX · BIJOUX', n=4, porte_=2, vit=v_bijoux, fond=f_bijoux, mur='papv', **C1)), (46., 54.6, dict(nom='AFFICHES DE CINÉMA', m='no', m2='no2', n=5, porte_=2, vit=v_cine, fond=f_cine, mur='papr', font=SB, hl=.22)), (54.6, 63., dict(nom='CHAPEAUX · CANNES', n=4, porte_=1, vit=v_chap, fond=f_chap, mur='papb', **C1)), (63., LV-PO, dict(nom='TABLEAUX · CADRES', m='ble', m2='bl2', lt='or3', n=4, porte_=2, vit=v_galerie, fond=f_galerie, mur='bla', soc='mbn'))]
def horloge_v(y):   # l'horloge à deux faces, pendue à la verrière
    z = 5.3; [tube([(s*.22, y, z+.42), (s*.22, y, ZT+.04)], .010, 'fer', 5, L=9) for s in S2]; lathe_y0(0, y+.13, z, [(.50, 0), (.50, .26), (0, .26)], 'vt'); [(montre(0, z, .37, 1, 0, 'no2') if False else 0) for _ in (0,)]
    for r in (0, pi):
        with G.at(0, y, 0, rz=r): montre(0, z, .38, 2, -.12)
    boule(0, y, z+.54, .06, 'or2', nu=8, nv=6); [boule(s*.52, y, z, .05, 'or2', nu=8, nv=6) for s in S2]; lisr([(-.40, y, z-.40), (0, y, z-.66), (.40, y, z-.40)], [.012, .026, .012], 'or2', 6, 6)
def mobilier_v():
    for i, y in enumerate(np.arange(6.5, 70, 6.9)): lanterne_j(-1 if i % 2 else 1, W-.06 if i % 2 else -W+.06, y, 4.35)
    for y, s, t, m, lt in ((7.1, 1, 'PHOTO|OPTIQUE', 'no', 'or1'), (24.5, 1, 'BD', 'gs', 'bla'), (42.5, 1, 'GRAVURES', 'bdx', 'or3'), (59.6, 1, 'MONTRES|PENDULES', 'vt', 'or3'), (7.6, -1, 'LIVRES|ANCIENS', 'vt', 'or3'), (25., -1, 'AU VIEUX|COMPTOIR', 'ac', 'or1'), (34., -1, 'JOUETS', 'bdx', 'or3'), (50.3, -1, 'CINÉMA', 'no', 'or1'), (67.4, -1, 'TABLEAUX', 'ble', 'or3')):
        with G.at(-s*W, y, 0, rz=s*pi/2): drapeau(t, m, lt, 2.62, .54, .32)
    [table_l(x, y) for x, y in ((1.42, 4.9), (1.42, 10.2))]; [tourniquet(-1.45, y, 0, 1.65) for y in (48.6, 54.2)]; chevalet(-1.42, 40.0, pi/2, ('pho', 11)); chevalet(-1.42, 45.6, pi/2, ('q', 5)); chevalet(1.42, 47.4, -pi/2, ('aff', 9)); chevalet(1.42, 31.2, -pi/2, None, ('JOUETS', 'Ours · Poupées', 'Trains', 'Réparations', '1er étage')); chevalet(1.42, 20.9, -pi/2, None, ('Plat du jour', 'Blanquette 48 F', 'Œufs mimosa', 'Café 6 F', 'Tarte 22 F'))
    for x, L_ in ((1.40, (22.6, 27.8)), (-1.40, (64.9, 69.4))):
        for y in L_: guer(x, y, 0, .25, .72); [chaise_b(x, y+q*.55, 0, (0 if q > 0 else pi)) for q in S2]; tour_x(x-.08, y, .72, [(.035, 0), (.045, .05), (0, .05)], 'bla', 9); vase(x+.09, y+.04, .72, .12, 1)
    [ficus_(x, y, 0, .92) for x, y in ((-1.48, 12.0), (1.48, 37.6), (-1.48, 62.6))]; horloge_v(38.)
def table_l(x, y):
    s = 1 if x > 0 else -1; lz(x-.28, x+.28, y-.75, y+.75, .10, .72, 'vt', .012); lz(x-.32, x+.32, y-.79, y+.79, .70, .76, 'vt2', .01); lz(x-.24, x+.24, y-.7, y+.7, 0, .10, 'no', .008)
    with G.at(x, y, .76, rz=-s*pi/2): [livres(-.72, .72, -.26+.18*q, 0, .24, .15) for q in range(3)]
def rue_v(nom, face):   # la rue, au bout ; nom : la plaque ; face : ce qu'on voit en face
    n = 'b_inR'; G.objet(N(n)); LAMPES.setdefault(n, []).extend([monde(x, -5., 6.) for x in (-6, 6)]); plat(-13, 13, -2.4, 0, -.004, 'mbg', p=2.); plat(-13, 13, -8.6, -2.4, -.14, 'gr', p=2.); plat(-13, 13, -11., -8.6, 0, 'mbg', p=2.); [lz(-13, 13, y-.08, y+.08, -.14, .008, 'mbl', .01) for y in (-2.4, -8.6)]
    with G.at(0, -11., 0, rz=pi):
        if face:
            facade_l(-13, -2.4, 0, 4, ('bdx', 'vt', 'ble')); facade_l(2.4, 13, 0, 4, ('gr', 'ocr', 'vt')); pan(-2.4, 2.4, 4.4, 16.3, 0, 'crm', 2.); [lz(x-.55, x+.55, -.03, .02, 4.9+3.1*e, 7.1+3.1*e, 'vf2', .003) for x in (-1.1, 1.1) for e in range(3)]; [lz(s*1.95-.45, s*1.95+.45, -.15, .1, 0, 3.9, 'cr2', .02) for s in S2]; pan(-2.4, 2.4, 3.6, 4.6, -.12, 'cr2'); lettres(face, 0, -.14, 3.95, .30, .03, 'no', 'LiberationSerif-Bold.ttf', 1.1, 9)
            plat(-1.5, 1.5, 0, 12, .01, 'sm'); [flanc(s*1.5, 0, 12, 0, 3.6, ('vt', 'bdx')[s > 0], -s, 2.) for s in S2]; pan(-1.5, 1.5, 0, 4, 12, 'pap2'); [lz(*sorted((s*1.5, s*1.42)), .5+q*2.8, 2.7+q*2.8, .7, 2.7, 'lampe', .01) for s in S2 for q in range(4)]
        else: facade_l(-13, 13, 0, 4, ('bdx', 'no2', 'ocr', 'vt', 'ble'))
def verdeau():
    n = 'b_inV'; G.objet(N(n)); LAMPES.clear(); LAMPES[n] = [(0, y, 8.6, 3., 1.1) for y in np.arange(5., 72, 3.6)]; [G.objet(N(q)) for q in ('v_gl', 'v_glo', 'v_ciel', n)]; sol_v(); porche_v(1, 'RUE DE LA GRANGE-BATELIÈRE'); porche_v(-1, 'RUE DU FAUBOURG-MONTMARTRE'); boutiques_j(OV, 1, -W, 0, HV); boutiques_j(EV, -1, W, 0, HV)
    for s in S2:
        with au_mur(s, -s*W, PO, LV-PO): etage_v(LV-2*PO)
    verriere_v(PO, LV-PO); mobilier_v(); rue_v('', 'PASSAGE JOUFFROY')
    with G.at(0, LV, 0, rz=pi): rue_v('', '')
if __name__ == '__main__' and os.path.basename(sys.argv[0]) == 'verdeau.py': finir('verdeau', verdeau)

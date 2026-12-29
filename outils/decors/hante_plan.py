# (10.639) Ce que le plan de la famille ajoute à l'appartement hanté : la salle à manger avec les meubles de celle de l'escalier Z, le renfoncement du couloir, la cloison de la douche, le placard du fond et sa cloison qui s'ouvre ; lu par hante.py
for n, c, t, e in (('pman', '#efd6d2', 'h79sal', .56), ('chene', '#8e5029', 'h79noy', .72), ('cheneF', '#5e3118', 'h79noy', .72), ('noyer', '#7c4a26', 'h79noy', .60), ('noyerF', '#4c2a14', 'h79noy', .60), ('ferN', '#26211d', 'h79chr', .3), ('paille', '#b99450', 'h79tis', .10), ('pailleC', '#937136', 'h79tis', .10), ('cristal', '#c9d6da', 'h79mir', .5), ('porce', '#ece7da', 'h79ema', .5), ('plomb', '#6f716e', 'h79chr', .3), ('faienceB', '#e9e4d6', 'h79ema', .5), ('bleuF', '#2f5490', 'h79laq', .5), ('laiton', '#b98f3a', 'h79chr', .3), ('or', '#b98f3a', 'h79chr', .3), ('chemin', '#b7a684', 'h79lin', .12), ('tigeF', '#4a4526', None, 1), ('feuB', '#5a4a26', None, 1), ('petR', '#4e2420', None, 1), ('petJ', '#7d5a2c', None, 1), ('petB', '#8a7a60', None, 1), ('coeurF', '#2c1c10', None, 1), ('bl', '#33476e', 'h79tis', .1), ('rg', '#6d1d18', 'h79tis', .1), ('tap', '#7a2a20', 'h79tis', .12), ('tap2', '#2c3a4e', 'h79tis', .12), ('tap3', '#c2a878', 'h79tis', .12), ('mant1', '#3b3a3c', 'h79tis', .14), ('mant2', '#5b4128', 'h79tis', .14), ('mant3', '#4a5140', 'h79tis', .14), ('mant4', '#6b2a24', 'h79tis', .14), ('plan', '#6e5638', 'veine', .8), ('plan2', '#5a452c', 'veine', .8)): M(n, c, t, e)
# ————————————————————————————————————————————————————————— les meubles de l'escalier Z, repris tels quels
_z = open(ICI+'/appart_meubles.py').read(); _c = open(ICI+'/appart_commun.py').read()
ESZ = dict(globals()); ESZ.update(mt=lambda *a, **k: None); exec(_c[_c.index("MOUL = [(0, 0)"):_c.index('def bequille(')], ESZ); exec(_z[_z.index('def arche('):_z.index("mt('couvre'")], ESZ); exec(_z[_z.index('PLAT = lambda'):].split('\n')[0], ESZ); exec(_z[_z.index('def tourne('):_z.index("G.objet('ferme')")], ESZ)
def _seg(a, b): return compile(_z[_z.index(a)+len(a):_z.index(b)].lstrip('; '), a, 'exec')
Z_FERME, Z_PAILLEE, Z_BUFFET = _seg("G.objet('ferme')", "G.objet('paillee')"), _seg("G.objet('paillee')", '# le grand buffet de chêne'), _seg("G.objet('buffet')", '# ================================================================== les chambres')
def z_(q): d = dict(ESZ); d['NR'] = np.random.default_rng(7); exec(q, d)
CHZ = [(1.72, 6.40, pi), (2.42, 6.36, pi+.05), (3.10, 6.40, pi-.04), (1.75, 7.34, 0), (2.44, 7.32, -.06)]   # cinq chaises autour de la table ; la sixième est tombée
def manger():
    piece('man', 'pman', 'sctc', 'cheneF'); fenetre(2.1, 8.4, 0, 1.2, 'ric', 'ric2')
    with G.at(.505, 6.62, 0, rz=pi/2): z_(Z_BUFFET)
    with G.at(2.42, 6.87, .012, rz=0): z_(Z_FERME)
    for x, y, a in CHZ:
        with G.at(x, y, .012, rz=a): z_(Z_PAILLEE)
    with G.at(3.42, 7.72, .235, rz=.55, rx=-pi/2): z_(Z_PAILLEE)
    # le tapis, ses bandes, ses franges
    for a, b, m, z in ((1.42, .98, 'tap2', .004), (1.34, .90, 'tap', .006), (1.18, .74, 'tap3', .0072), (1.15, .71, 'tap', .0084), (.62, .34, 'tap2', .0096), (.58, .30, 'tap3', .0106)): nappe([[(2.42+u*a, 6.87+v*b, z+.0015*sin(u*9+v*5)) for u in np.linspace(-1, 1, fi(24, 10))] for v in np.linspace(-1, 1, fi(16, 7))], m, vers=(0, 0, 1), L=.16)
    [lisr([(2.42+s*1.42, y, .005), (2.42+s*1.485, y+.008*sin(y*90), .004)], [.0026, .001], 'tap3', 4, 1) for s in S2 for y in np.linspace(5.91, 7.83, fi(70, 24))]
    # la suspension de cuivre et d'opaline, à contrepoids, au-dessus de la table
    x, y = 2.45, 6.85; lathe(x, y, H-.05, [(.055, .05), (.050, .02), (.012, 0)], 'lai', 22, ferme=False); lisr([(x, y, H-.05), (x+.004, y, 2.15), (x, y, 1.96)], .0035, 'brun', 6, 6); boule(x, y, 2.06, .040, 'lai', (1, 1, 1.25), 20, 13); lathe(x, y, 1.70, [(.255, 0), (.258, .010), (.235, .060), (.170, .135), (.090, .195), (.045, .225), (.040, .262)], 'bla', fi(48, 26), ferme=False); lathe(x, y, 1.70, [(.250, .004), (.228, .058), (.163, .130), (.085, .190)], 'amp', fi(48, 26), ferme=False); anneau(x, y, 1.702, .258, .006, 'lai', 'z', 48, 7); lathe(x, y, 1.93, [(.052, 0), (.056, .012), (.040, .034), (.016, .05)], 'lai', 24); boule(x, y, 1.74, .036, 'amp', (1, 1, 1.15), 14, 10)
    [lisr([(x+.245*cos(a), y+.245*sin(a), 1.72), (x+.15*cos(a), y+.15*sin(a), 1.93), (x+.03*cos(a), y+.03*sin(a), 2.03)], .0032, 'lai', 6, 5) for a in np.arange(3)*2*pi/3+.5]
    # les murs : les trois assiettes, la nature morte, le vieux baromètre
    for k, (yy, zz, r) in enumerate(((7.02, 1.60, .135), (7.42, 1.72, .115), (7.78, 1.58, .125))):
        with G.at(4.2, yy, zz, rz=-pi/2): tournage((0, -.004, 0), (0, -.026, 0), [(r*.55, 0), (r*.62, .20), (r, .85), (r*.985, 1), (r*.60, .55), (.001, .50)], 'faienceB', 40); [anneau(0, -.0265 if q > .9 else -.0225, 0, r*q, .0016, 'bleuF', 'y', 40, 4) for q in (.94, .80)]; [boule(r*.30*cos(a), -.020, r*.30*sin(a), r*.095, 'bleuF', (1, .12, 1), 10, 6) for a in np.arange(5)*2*pi/5+k]; boule(0, -.020, 0, r*.10, 'sat2', (1, .12, 1), 10, 6)
    with G.at(3.02, 5.0, 1.72, rz=pi): cadre(.66, .50, 'cheneF', 'brun', .055, lambda w, h: [pl_([(-w/2, -h/2), (w/2, -h/2), (w/2, -h*.14), (-w/2, -h*.10)], 'kra', -.008), pl_([(-w*.26+w*.09*cos(t), h*.02+h*.17*sin(t)) for t in np.arange(20)*pi/10], 'sat2', -.0088), pl_([(-w*.285, h*.16), (-w*.235, h*.16), (-w*.24, h*.36), (-w*.28, h*.36)], 'sat2', -.0088)]+[pl_([(x_*w+r_*w*cos(t), z_*h+r_*w*sin(t)) for t in np.arange(18)*pi/9], m_, -.0092-.0004*i) for i, (x_, z_, r_, m_) in enumerate(((.02, -.10, .055, 'rou2'), (.12, -.13, .060, 'sat'), (.20, -.09, .050, 'rou2'), (.08, -.20, .048, 'ver2'), (.30, -.18, .040, 'sat')))])
    with G.at(1.05, 5.0, 1.62, rz=pi): lathe_ = [(-.060, -.20), (.060, -.20), (.085, -.06), (.060, .05), (.045, .16), (.075, .24), (0, .30), (-.075, .24), (-.045, .16), (-.060, .05), (-.085, -.06)]; C_ = courbe([(a, 0, b) for a, b in lathe_+[lathe_[0]]], fi(5, 3)); nappe([[(p[0]*q, y_, p[2]*q) for p in C_] for y_, q in ((0, 1), (-.016, 1), (-.024, .93), (-.024, .02))], 'noyer', vers=(0, -1, 0)); tournage((0, -.022, -.08), (0, -.036, -.08), [(.070, 0), (.070, .6), (.060, .75), (.058, .5), (.001, .5)], 'lai', 34); tournage((0, -.024, -.08), (0, -.0305, -.08), [(.057, .9), (.001, 1)], 'faienceB', 30); lisr([(-.030, -.032, -.10), (.034, -.032, -.055)], .0016, 'noir', 4, 1); bx(-.006, .006, -.030, -.022, .05, .19, 'bla', .002)
    interrupteur((4.2, 6.20, 1.15), (-1, 0))
    with G.at(3.02, 5.005, 0, rz=pi): chaine_hifi()
    with G.at(2.00, 5.005, 0, rz=pi): vitrine()
def couvs():   # le couvercle de la soupière ; pivot : son bord, au centre
    lathe(0, 0, 0, [(.120, 0), (.122, .006), (.100, .034), (.055, .058), (.020, .066), (.012, .072), (.020, .086), (.016, .098), (0, .102)], 'faienceB', fi(48, 26)); anneau(0, 0, .010, .117, .0022, 'bleuF', 'z', 48, 5); [boule(.080*cos(a), .080*sin(a), .046, .009, 'bleuF', (1, 1, .35), 10, 6) for a in np.arange(8)*pi/4]
def soup():   # la soupière, vide ; pivot : la table
    lathe(0, 0, 0, [(.062, 0), (.070, .006), (.050, .022), (.062, .034), (.105, .060), (.128, .100), (.126, .128), (.130, .134), (.122, .134), (.118, .110), (.095, .066), (.050, .046), (0, .044)], 'faienceB', fi(52, 28)); [anneau(0, 0, z, r, .0022, 'bleuF', 'z', 52, 5) for z, r in ((.127, .1275), (.036, .064))]; [boule(.1245*cos(a), .1245*sin(a), .092, .011, 'bleuF', (.5, .5, 1), 10, 6) for a in np.arange(10)*pi/5]; [lisr([(s*.122, 0, .118), (s*.165, 0, .124), (s*.172, 0, .096), (s*.124, 0, .078)], .0085, 'faienceB', 10, 7) for s in S2]
# ————————————————————————————————————————————————————————— le renfoncement : un petit meuble à chaussures, un cadre, un fil de lumière qui n'arrive pas
def renfoncement():
    with G.at(5.28, 6.2, 0):   # la face vers -y
        rond(-.46, .46, -.30, -.006, .10, .82, 'teck2', .04, .012); rond(-.49, .49, -.325, -.004, .82, .846, 'teck', .05, .010, bas=True); [pied_o(x, y, .11, sx*.03, 0, 'teck2', .022) for x, sx in ((-.38, -1), (.38, 1)) for y in (-.26, -.06)]
        for i in range(2): bouge(-.43, .43, .135+.340*i, .455+.340*i, -.30, 'teck', .026, .016, .010, .004); bouton(0, -.322, .395+.340*i, .013)
        lathe(-.24, -.16, .846, [(.040, 0), (.052, .010), (.060, .09), (.034, .17), (.030, .20), (.044, .225), (.040, .225), (.026, .20)], 'ora2', 30, ferme=False); [lisr([(-.24, -.16, 1.03), (-.24+.05*cos(a), -.16+.05*sin(a), 1.20), (-.24+.13*cos(a), -.16+.10*sin(a), 1.34+.05*sin(a*3))], [.0028, .0022, .0014], 'kra', 5, 5) for a in np.arange(7)*.9]; [boule(-.24+.13*cos(a), -.16+.10*sin(a), 1.35+.05*sin(a*3), .017, 'brun', (1, 1, 1.5), 9, 6) for a in np.arange(7)*.9]   # des fleurs sèches
        lathe(.20, -.17, .846, [(.070, 0), (.105, .012), (.115, .030), (.110, .030), (.095, .014), (0, .008)], 'ver2', 30); [lisr([(.17+.02*i, -.18+.02*(i % 2), .864), (.20+.02*i, -.14, .866)], .003, 'lai', 6, 2) for i in range(3)]   # le vide-poche
    with G.at(5.28, 6.2, 1.62): cadre(.40, .52, 'noy2', 'pap', .042, portrait)
    with G.at(7.3, 5.55, 1.60, rz=-pi/2): cadre(.50, .38, 'teck2', 'ble2', .040, paysage)
# ————————————————————————————————————————————————————————— les toilettes : la cloison carrelée qui cache la douche
def cloison():
    for x, s, a in ((4.0, -1, 'pbla'), (4.1, 1, 'pbla')): nappe([[(x, y, z) for y in np.linspace(6.72, 7.6, 6)] for z in np.linspace(0, H, 12)], a, vers=(s, 0, 0), L=.16)
    nappe([[(x, 6.72, z) for x in (4.0, 4.1)] for z in np.linspace(0, H, 12)], 'bla', vers=(0, -1, 0), L=.16); [bx(3.986, 4.0, 6.72, 7.6, 0, .11, 'bla', .004, L=.3), bx(3.988, 4.112, 6.705, 6.72, 0, H, 'boisb', .004, L=.3)]
# ————————————————————————————————————————————————————————— le placard du fond : deux battants, des manteaux serrés ; le fond en planches n'est pas un mur
def manteau(l, h, m, k):   # pendu à plat ; pivot : le crochet, le vêtement tombe vers le bas, la face vers -y
    n = fi(26, 13); f = lambda u, t: (l*(.30+.70*lisser(t*3.2))*u*(1+.10*t)+.006*sin(t*9+k), -.030-.036*(1-abs(u)**2.4)*lisser(t*5)-.016*sin(u*11+k+t*1.6)*lisser(t*1.6)-.010*sin(u*23+k*2), -.05-h*t-.012*cos(u*3)); nappe([[f(u, t) for u in np.linspace(-1, 1, n)] for t in np.linspace(0, 1, fi(22, 11))], m, double=True, L=9)
    for s in S2: lisr([(s*l*.78, -.040, -.17), (s*l*1.02, -.052, -.36), (s*l*1.0, -.058, -.60), (s*l*.96, -.064, -.78)], [.036, .040, .036, .033], m, fi(12, 8), fi(6, 4))
    lisr([(0, -.074, -.10), (.004, -.082, -h*.5), (0, -.080, -h*.96)], .0035, 'noir', 5, 5); [boule(.022, -.084, -.22-.17*i, .010, 'brun', (1, .5, 1), 9, 6) for i in range(4)]; lisr([(0, -.02, -.05), (0, -.03, .0), (0, -.012, .012)], .0035, 'lai', 6, 3)
def placardf():
    piece('pla', 'plan', 'slin', 'plan2'); x0, y0, x1, y1 = PI['pla']
    for y, d in ((y0, 0), (y1, pi)):   # les crochets, les manteaux sur les deux côtés
        with G.at((x0+x1)/2, y, 1.78, rz=pi-d): rond(-.26, .26, -.020, 0, -.045, .045, 'plan2', .010, .006, bas=True); manteau(.150, 1.12 if d else 1.22, ('mant1', 'mant3')[d > 0], 1.3+d)
        with G.at((x0+x1)/2+.13, y-(.010 if d else -.010), 1.74, rz=pi-d): manteau(.105, .92, ('mant4', 'mant2')[d > 0], 4.1+d)
    bx(x0, x1, y0, y1, 2.10, 2.125, 'plan2', .004, L=.2)   # la planche du haut, la valise, les cartons à chapeau
    rond(x0+.05, x1-.10, 3.86, 4.34, 2.125, 2.32, 'brun', .03, .016, bas=True); [bx(x0+.045, x0+.052, y, y+.03, 2.19, 2.25, 'lai', .002) for y in (3.96, 4.21)]; lathe(x0+.27, 4.60, 2.125, [(.155, 0), (.155, .12), (.162, .122), (.162, .165), (.150, .172), (0, .174)], 'ros2', fi(44, 24))
def porte_f():   # le fond du placard : des planches brutes, sans poignée ; le gond en x=0, comme les autres portes
    n = 6; w = .82/n
    for i in range(n): bx(i*w+.001, (i+1)*w-.001, -.014, .014, .004, HP-.004, ('plan', 'plan2', 'plan')[i % 3], .003, L=.18)
    for z in (.35, 1.70): bx(.03, .79, .014, .034, z, z+.09, 'plan2', .004, L=.25); [boule((i+.5)*w, s*.016, z+.045, .005, 'fer', (1, .5, 1), 7, 4) for i in range(n) for s in S2]
def chez(k, f):
    with ici(k): f()
KITS_P = dict(porte_p=lambda: porte(.495, HP), porte_f=porte_f, soup=soup, couvs=couvs)

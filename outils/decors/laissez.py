# (10.568) Les laissez-passer 4, 1, 2 et 3 enfants, avec leurs habits des photos de famille : le pull rose à torsades et ses lunettes ; le sweat bordeaux au basketteur et son jean. Lu par gens.py, après passants.py
#   Les visages sont sculptés (aucune photo n'est collée)
def plaque_(b, P, m, e=.0040, c=None):   # une pièce de tissu cousue : un contour (x, z) posé sur la peau, étoilé depuis son centre
    P = A_(P); c = P.mean(0) if c is None else A_(c); P = np.concatenate([P, P[:1]]); nappe([[surf(b, *(c+(p-c)*t), e) for p in P] for t in ((.02, 1) if FOU else (.02, .5, 1))], m, double=True, vers=(0, -1, 0))
def bandeau_(b, P, L, m, e=.0045, k=3):   # une bande qui suit un trajet, de largeur variable (les membres du basketteur)
    P = courbe([(p[0], 0, p[1]) for p in P], k)[:, [0, 2]]; n = len(P); L = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(L)), L); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; Q = np.stack([-T[:, 1], T[:, 0]], 1); nappe([[surf(b, *(p+q*l*u), e+.0012*(1-u*u)) for u in (-1, -.5, .5, 1)] for p, q, l in zip(P, Q, L)], m, double=True, vers=(0, -1, 0))
etoile_ = lambda x, z, r, a=0.: [(x+r*(1 if k % 2 == 0 else .42)*sin(a+k*pi/5), z+r*(1 if k % 2 == 0 else .42)*cos(a+k*pi/5)) for k in range(10)]
rond_ = lambda x, z, r, n=14, e=1.: [(x+r*cos(a), z+r*e*sin(a)) for a in np.linspace(0, 2*pi, n+1)[:-1]]
def enfant_(d): return {**d, 'enf': [[0, 0], [.09, .080], [.93, .735], [1.45, 1.185], [2.2, 1.935]]}   # des proportions d'enfant : les jambes et le buste raccourcis, la tête entière (appliqué par fabriquer)
def tronc_(m, ep, zbas, teint, encol=False):   # le buste d'un enfant sous un grand pull : droit, sans taille ni poitrine, qui blouse sur le bord-côte
    G.objet('buste'); g = Glaise((-.31, -.26, zbas-.03), (.31, .23, 1.50), P_(.0044, .0066)); X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True)
    a, b = .153-.016*sm((Z-1.20)/.16)-.045*sm((Z-1.27)/.10)+.008*np.exp(-((Z-zbas-.09)/.06)**2)-.010*sm((zbas+.05-Z)/.05), .121-.016*sm((Z-1.18)/.18)-.050*sm((Z-1.25)/.12)+.008*np.exp(-((Z-zbas-.09)/.06)**2)-.008*sm((zbas+.05-Z)/.05)
    k = (np.abs(X/a)**2.3+np.abs((Y-.006)/b)**2.3)**(1/2.3); g.D = np.maximum((k-1)*.105, (Z-1.375)*.8).astype('f4')
    for q in S2: g.cone((q*.020, .012, 1.412), (q*(ep*.86), .006, 1.350), .046, .046, .060); g.ell((q*ep*.9, .004, 1.330), (.040, .050, .050), .05)
    g.D = (g.D+.0030*np.sin(Z*46+X*16+2*np.sin(X*19))*np.exp(-((Z-zbas-.12)/.07)**2)+.0016*np.sin(Z*58+np.abs(X)*50)*sm((np.abs(X)-.07)/.05)*sm((1.30-Z)/.1)); g.D = np.maximum(g.D, zbas-Z).astype('f4')
    if encol: g.D = np.maximum(g.D, (Z-1.374-.30*(Y+.05)-1.8*np.maximum(0, np.abs(X)-.052))*.75).astype('f4')   # l'encolure évidée, le cou passe dedans
    with os_('buste', wT, teint): peau(g, m, N_(15000, 2600), 1)
    return g
def bord9(m, z, h=.034, rx=.150, ry=.121, teint=None):   # le bord-côte du bas
    G.objet('buste')
    with os_('bassin', None, teint): nappe([[((rx+e)*cos(a), .010+(ry+e)*sin(a), q) for a in np.linspace(0, 2*pi, F_(45, 23))] for q, e in ((z+h, .002), (z+h-.004, .009), (z+.004, .008), (z, .001))], m, double=True, vers='dehors')
def carre9(v):   # le carré au menton, la frange épaisse
    with dans_tete(v):
        c = Glaise((-.17, -.16, -.17), (.17, .20, .20), P_(.0030, .0044)); c.ell((0, .018, .032), (.0875, .1040, .1040), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074-(Y+.075)*.80-Z)*.78).astype('f4')
        for k in range(84): a = -pi/2+.98+(2*pi-1.96)*k/83; b = math.exp(-((k-41.5)/34)**2); meche_(c, a, 1.45, .108+.012*b+.004*sin(k*2.1), .0112, .003, .02, 11, (.004, .010, .032))
        for k in range(25): u = k/12-1; c.meche([(u*.020, -.010, .134), (u*.052, -.062-.005*(1-u*u), .110), (u*.070, -.092+.014*u*u, .080), (u*.075+.003*sin(k*3), -.0935+.022*u*u, .040+.004*sin(k*2.3)+.006*u*u)], [.006, .0095, .0090, .0030], .0016, 6)
        for q in S2:
            for k in range(8): t = k/7; c.meche([(q*.040, -.050+.03*t, .118), (q*.076, -.056+.03*t, .080), (q*.0925, -.036+.03*t, .030), (q*(.0955+.002*t), -.032+.03*t, -.030), (q*.0890, -.036+.028*t, -.064-.010*t)], [.006, .0095, .0098, .0095, .0070], .0014, 7)
        _brillant(v, c)
def _brillant(v, c):
    def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (1+.17*np.sin(a*33+p[:, 2]*24)*np.sin(a*13+p[:, 2]*20+1)+.20*np.exp(-((p[:, 2]-.092)/.022)**2)-.12*sm((.02-p[:, 2])/.08))[:, None]*np.ones(3)
    with os_('tete', None, th): peau(c, 'cheveu', N_(21000, 4300), 1)
def bol9(v, bas=0., raie=None):   # la coupe au bol, blonde, la frange droite jusqu'aux sourcils
    with dans_tete(v):
        c = Glaise((-.17, -.16, -.12), (.17, .19, .20), P_(.0030, .0044)); c.ell((0, .016, .034), (.0880, .1040, .1130), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.060-bas-sm((Y+.02)/.09)*.085-Z)*.8).astype('f4'); T = A_((.006, .026, .1395))
        for k in range(104):
            a = -pi+2*pi*(k+.5)/104; d = -sin(a); f = max(0, d); z = .053-bas+.004*sin(k*2.3)+(.020*math.exp(-((.0905*cos(a)-raie)/.015)**2)*(f > .5) if raie is not None else 0)-(.020*(1-f)+.050*sm((.1-d)/.9)); p = A_((.0905*cos(a), .010+.1040*sin(a), z)); m1 = A_((.060*cos(a), .018+.070*sin(a), .1185)); m2 = A_((.0880*cos(a), .014+.1015*sin(a), .078)); c.meche([T+(m1-T)*.12, m1, m2, p*A_((1.01, 1., 1))+A_((0, 0, .004)), p], [.006, .0098, .0102, .0085, .0030], .0018, 7)
        _brillant(v, c)
def lunettes9(v):   # la grande monture claire de 1990, les branches rouges
    with os_('tete'), dans_tete(v):
        ec, y, z = v['ecart'], -.1010, .004; R = lambda a: (.0265*np.sign(cos(a))*abs(cos(a))**.80, .0225*np.sign(sin(a))*abs(sin(a))**.80)
        for q in S2:
            c = q*(ec+.0015); Q = [R(a) for a in np.linspace(0, 2*pi, F_(37, 19))]; fy = lambda x: y+.55*max(0, abs(x)-.030)**1.0*.55; lisr([(c+u, fy(c+u), z+w) for u, w in Q], .00165, 'monture', 6, 1)
            lisr([(q*(ec+.0275), fy(ec+.0275), z+.010), (q*(ec+.0400), -.080, z+.012), (q*.0850, -.045, z+.012), (q*.0900, .012, z+.006), (q*.0880, .030, z-.010)], .0017, 'branche', 6, 5)
        lisr([(-ec+.0250, y, z+.006), (0, y-.003, z+.010), (ec-.0250, y, z+.006)], .0016, 'monture', 6, 4); lisr([(-ec+.022, y+.001, z+.0165), (0, y-.002, z+.0185), (ec-.022, y+.001, z+.0165)], .0012, 'monture', 6, 4)
def fille4():   # laissez-passer n° 4 : le carré châtain-roux, les lunettes, le grand pull rose à col roulé et à torsades, le pantalon sombre
    _mats9('#dc8fa6', '#211d24', '#6a3c26', levre=('#cf8576', .5, 0, 0, 1), peau=('#f3cdb2', .55, 0, 0, 1), monture=('#d8b9a4', .25, 0, 0, 0), branche=('#c8303c', .35, 0, 0, 0), sourcil=('#8a5232', .7, 0, 0, 0), maille2=('#e39cb1', .85, 0, 1, 3), taches=('#d99a78', .6, 0, 0, 0)); v = visage(dict(ENF9, sc=1.52, zc=1.630, m=1.02, joue=1.12, nez=.60, nezl=.84, levre=.74, bouche=.86, sourire=1.0, oeil=1.06, arc=1.0, ouv=.56, menton=1.25, rond=1., fossette=.15, ouverte=.02, clos=.55, trait=.12, pli=0, sourcil=.75, cils=False)); ep = .162; cou(v)
    laine = lambda V: (1+.055*np.sin(V[:, 2]*620)+.05*np.sin(np.arctan2(V[:, 1], V[:, 0])*120))[:, None]*np.ones(3)
    b = tronc_('ton', ep, .80, laine); G.objet('buste')
    with os_('buste', wT, laine):   # les côtes en relief, du côté droit du pull
        for k in range(3 if FOU else 9):
            x = -.118+.0135*k*(3 if FOU else 1); z1 = 1.345-.5*max(0, abs(x)-.075); lisr([surf(b, x+.004*sin(z*9), z, .0010) for z in np.linspace(.835, z1, F_(20, 10))], .0036, 'maille2', 5, 1)
        for q in S2: lisr([(q*.030, *surf(b, q*.030, z, .001)[1:]) for z in np.linspace(.835, 1.36, F_(16, 8))], .0026, 'maille2', 5, 1) if q > 0 else None
    with os_('buste', lambda V: (IO['tete'], .45*sm((V[:, 2]-1.44)/.05)), laine):   # le col roulé, rabattu
        nappe([[(r*cos(a), .008+r*.95*sin(a)-.004*(z-1.40)/.09, z+.004*sin(a*7)*(e_ > 1)) for a in np.linspace(0, 2*pi, F_(41, 21))] for z, r, e_ in ((1.392, .076, 0), (1.408, .080, 2), (1.436, .0745, 2), (1.462, .0690, 2), (1.476, .0650, 1), (1.482, .0600, 0), (1.470, .0540, 0))], 'ton', double=True, vers='dehors')
    bord9('ton', .795, .046, .148, .116, lambda V: (1+.16*np.sin(np.arctan2(V[:, 1], V[:, 0])*150))[:, None]*np.ones(3))
    for q in S2:
        manche9(q, ep, 'ton', .832, .031, 1.24, laine); main_(q, ep); G.objet('bras%d' % (0 if q < 0 else 1)); sx = q*ep; b_ = 0 if q < 0 else 1
        with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062)), laine):   # les torsades de la manche, en biais
            for k in range(3 if FOU else 8):
                a0 = -pi/2+(-.9+.26*k*(2.4 if FOU else 1)); rr = lambda z: np.interp(z, (.85, 1.05, 1.335), (.036, .0510, .0600)); lisr([(sx+rr(z)*cos(a0+.5*(1.32-z)*q), .003+rr(z)*sin(a0+.5*(1.32-z)*q), z) for z in np.linspace(.875, 1.325, F_(16, 8))], .0034, 'maille2', 5, 1)
    jambes9('ton2', .076, .94, fin=.050, zh=.875, pli=False, fd=.004); pied9(.078, 'basket', 'basket'); G.objet('buste'); carre9(v); lunettes9(v); return enfant_(os_de(v, ep))
def garcon1():   # laissez-passer n° 1 : la coupe au bol blonde, le sweat bordeaux au basketteur, les étoiles bleues, le grand numéro, le jean
    _mats9('#8c1226', '#5d5f9c', '#a48658', levre=('#cb8272', .5, 0, 0, 1), iris0=('#33423f', .2, 0, 0, 5), iris1=('#6f8a83', .2, 0, 0, 5), iris2=('#a9c0b4', .2, 0, 0, 5), peau=('#f3c8a8', .55, 0, 0, 1), sourcil=('#a07a4c', .7, 0, 0, 0), etoileb=('#4d72cc', .75, 0, 1, 0), vernis=('#e0202c', .18, 0, 0, 0), brun=('#7a4526', .7, 0, 0, 0), brun2=('#56301c', .7, 0, 0, 0), creme=('#efd9a4', .8, 0, 1, 0), oranged=('#d8742a', .7, 0, 0, 0), num=('#c81420', .7, 0, 1, 0), pique=('#e09a30', .6, 0, 0, 0), chauss=('#e07a24', .6, 0, 0, 0)); v = visage(dict(ENF9, sc=1.54, zc=1.632, m=1.04, joue=1.16, nez=.58, nezl=.92, levre=.70, bouche=.90, sourire=.85, oeil=1.0, arc=.7, ouv=.48, cils=False, sourcil=.85, menton=1.35, rond=1.04, fossette=.15, ouverte=.02, clos=.55, trait=.12, pli=0)); ep = .160; cou(v)
    moll = lambda V: (1+.03*np.sin(V[:, 2]*300)*np.sin(V[:, 0]*260))[:, None]*np.ones(3); b = tronc_('ton', ep, .84, moll); G.objet('buste'); E = .0042
    with os_('buste', wT):
        # les étoiles, du col jusqu'en bas
        for x, z, r in ((.098, 1.335, .0155), (.074, 1.318, .0165), (.090, 1.298, .0140), (.060, 1.292, .0150), (.080, 1.272, .0150), (.062, 1.246, .0150), (.092, 1.238, .0145), (-.052, 1.135, .0135), (-.058, 1.105, .0130), (.046, 1.100, .0125), (.040, 1.030, .0125), (-.046, 1.060, .0110)): plaque_(b, etoile_(x, z, r, .15), 'etoileb', E)
        # le grand numéro, surpiqué d'orange
        x0, z0 = .082, 1.105; O8 = [(x0+.043*sx_, z0+.090*sz) for sx_, sz in ((-.55, 1), (.55, 1), (1, .72), (1, .22), (.80, 0), (1, -.22), (1, -.72), (.55, -1), (-.55, -1), (-1, -.72), (-1, -.22), (-.80, 0), (-1, .22), (-1, .72))]; plaque_(b, O8, 'num', .0036); lisr([surf(b, x, z, .0052) for x, z in O8+O8[:1]], .0013, 'pique', 4, 1)
        for dz in (.044, -.044): T8 = [(x0+.015*u, z0+dz+.024*w) for u, w in ((-.6, 1), (.6, 1), (1, .6), (1, -.6), (.6, -1), (-.6, -1), (-1, -.6), (-1, .6))]; plaque_(b, T8, 'ton', .0050); lisr([surf(b, x, z, .0062) for x, z in T8+T8[:1]], .0011, 'pique', 4, 1)
        # les lettres vernies, l'une sous l'autre
        for z, L in ((1.300, ((-1, -1, -1, 1), (-1, 1, 0, -.2), (0, -.2, 1, 1), (1, 1, 1, -1))), (1.236, ((-1, -1, -.2, 1), (-.2, 1, .2, 1), (.2, 1, 1, -1), (-.6, -.2, .6, -.2))), (1.172, ((-1, 1, 1, 1), (0, 1, 0, -1))), (1.108, ((-1, 1, 0, -1), (0, -1, 1, 1))), (1.044, ((-1, -1, -1, 1), (-1, 1, 1, 1), (-1, 0, .6, 0), (-1, -1, 1, -1)))):
            for a, c, d, f in L: bandeau_(b, [(-.103+.017*a, z+.023*c), (-.103+.017*d, z+.023*f)], [.0062, .0062], 'vernis', .0046, 1)
        # le basketteur (une silhouette inventée) : la peau, le maillot, le short, le ballon, les chaussures
        c = -.004; J = lambda P, L, m, e=.0056: bandeau_(b, [(c+x, z) for x, z in P], L, m, e)
        J([(-.012, 1.195), (-.036, 1.170), (-.034, 1.140), (-.004, 1.142)], [.0085, .0080, .0070, .0060], 'brun'); J([(-.010, 1.105), (-.022, 1.045), (-.014, .990), (-.018, .945)], [.0135, .0110, .0085, .0060], 'brun'); J([(.012, 1.105), (.030, 1.055), (.034, 1.010), (.052, .955)], [.0135, .0110, .0085, .0060], 'brun')
        plaque_(b, [(c+x, z) for x, z in ((-.020, 1.208), (-.008, 1.216), (.004, 1.202), (.016, 1.216), (.026, 1.206), (.022, 1.160), (.024, 1.128), (-.020, 1.128), (-.018, 1.160))], 'creme', .0064); plaque_(b, [(c+x, z) for x, z in ((-.022, 1.130), (.025, 1.130), (.034, 1.078), (.012, 1.072), (.002, 1.096), (-.008, 1.070), (-.030, 1.076))], 'creme', .0068)
        J([(.020, 1.200), (.040, 1.178), (.040, 1.150)], [.0085, .0078, .0065], 'brun', .0072); J([(-.018, .985), (-.018, .952)], [.0088, .0078], 'creme', .0074); J([(.038, 1.000), (.049, .962)], [.0088, .0078], 'creme', .0074)
        J([(-.026, .938), (-.010, .926), (.006, .926)], [.0105, .0120, .0080], 'chauss', .0076); J([(.046, .945), (.062, .930), (.076, .928)], [.0105, .0120, .0080], 'chauss', .0076)
        J([(.003, 1.212), (.004, 1.232)], [.0070, .0070], 'brun', .0066); plaque_(b, rond_(c+.005, 1.250, .0150, 14, 1.22), 'brun', .0074); plaque_(b, [(c+.005+.0165*cos(a), 1.254+.0200*sin(a)) for a in np.linspace(.1, pi-.1, 9)], 'brun2', .0084, (c+.005, 1.262))
        plaque_(b, rond_(c+.040, 1.138, .0205, 18), 'oranged', .0092); [lisr([surf(b, c+.040+x, 1.138+z, .0104) for x, z in P], .0009, 'brun2', 4, 2) for P in ([(-.020, 0), (0, .003), (.020, 0)], [(0, -.020), (.003, 0), (0, .020)], [(-.014, .014), (-.006, 0), (-.014, -.014)], [(.014, .014), (.007, 0), (.014, -.014)])]
        if not FOU: [lisr([surf(b, c+.003+(i-1)*.0125+x*.0042, 1.178+z*.0062, .0076) for x, z in P], .0010, 'num', 4, 1) for i, P in enumerate(([(-1, 1), (-1, -.5), (0, -1), (1, -.5), (1, 1)], [(1, .8), (0, 1), (-1, .5), (1, -.5), (0, -1), (-1, -.8)], [(-1, -1), (0, 1), (1, -1), (.5, -.1), (-.5, -.1)]))]
    with os_('buste', None, moll):   # la capuche : le col croisé devant, le sac rabattu dans le dos
        nappe([[(( .074+e)*cos(a)*(1+.10*max(0, sin(a))), .010+(.066+e)*sin(a)+.018*max(0, sin(a)), z-.036*max(0, -sin(a))**2) for a in np.linspace(0, 2*pi, F_(45, 23))] for z, e in ((1.398, .006), (1.424, .016), (1.450, .012), (1.458, .002), (1.446, -.006))], 'ton', double=True, vers='dehors')
        nappe([[(.098*w*(.62+.38*sin(min(1, t*1.6)*pi/2))*(1-.40*t**2), .080+.040*sin(t*pi)*(1-.5*w*w)-.018*w*w+.012*t, 1.452-.185*t+.012*w*w*(1-t)) for w in np.linspace(-1, 1, F_(15, 8))] for t in np.linspace(0, 1, F_(12, 7))], 'ton', double=True, vers=(0, 1, 0))
    bord9('ton', .835, .042, .148, .116, lambda V: (1+.14*np.sin(np.arctan2(V[:, 1], V[:, 0])*140))[:, None]*np.ones(3))
    for q in S2:
        manche9(q, ep, 'ton', .832, .031, 1.20, moll); main_(q, ep)
    G.objet('bras1'); sx = ep; R9 = lambda z: float(np.interp(z, (.90, 1.05, 1.30), (.042, .0505, .0590)))+.0022; pm = lambda a, z, e=0.: (sx+(R9(z)+e)*cos(-.75+a), .003+(R9(z)+e)*sin(-.75+a), z)
    with os_('bras1', lambda V: (IO['avant1'], sm((1.075-V[:, 2])/.062))):   # l'écusson bleu et l'étoile jaune de la manche
        for z0, r in ((1.165, .036), (1.085, .026)): lisr([pm(r/.056*cos(a)*1.0, z0+r*sin(a)) for a in np.linspace(pi/8, 2*pi+pi/8, 9)], .0044, 'etoileb', 5, 1)
        nappe([[pm(x*t/.056, 1.165+z*t, .001) for x, z in etoile_(0, 0, .021)+etoile_(0, 0, .021)[:1]] for t in (.03, .5, 1)], 'jaunev', double=True, vers=(.7, -.7, 0))
    g = jambes9('ton2', .078, 1.0, denim, fin=.058, zh=.90, pli=False, fd=.004); pied9(.080, 'basket', 'basket'); G.objet('buste'); bol9(v); return enfant_(os_de(v, ep))

def raie9(v):   # les cheveux noirs, la raie sur le côté, la mèche lissée en travers du front, les pattes devant l'oreille
    with dans_tete(v):
        c = Glaise((-.17, -.16, -.12), (.17, .19, .20), P_(.0030, .0044)); c.ell((0, .018, .034), (.0900, .1060, .1110), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074-sm((Y+.050)/.07)*.110-Z)*.8).astype('f4'); xr = .044
        for k in range(30):   # la grande mèche, de la raie vers la tempe
            t = k/29; y0 = -.050+.100*t; c.meche([(xr, y0, .112+.012*sin(t*pi)), (xr-.045, y0-.016*(1-t), .134+.004*sin(t*pi)-.012*(1-t)), (-.040, y0-.020*(1-t), .117-.012*(1-t)), (-.076, y0-.004*(1-t)+.010, .076-.010*t), (-.0885, y0+.020+.012*(1-t), .030-.030*t+.002*sin(k*3))], [.006, .0105, .0110, .0095, .0035], .0045, 7)
        for k in range(9): t = k/8; c.meche([(xr-.004, -.062-.004*t, .108-.004*t), (xr-.040, -.084-.004*t, .096-.010*t), (-.030, -.086-.002*t, .084-.010*t), (-.064, -.064, .066-.012*t), (-.0820, -.036, .036-.010*t)], [.005, .0090, .0095, .0085, .0030], .0045, 7)
        for k in range(22): t = k/21; y0 = -.058+.112*t; c.meche([(xr+.002, y0, .114+.010*sin(t*pi)), (.072, y0+.002, .088), (.0870, y0+.006, .044), (.0885, y0+.010, .004-.012*t+.002*sin(k*3))], [.006, .0100, .0095, .0035], .0020, 6)
        for q in S2:
            for k in range(3): c.meche([(q*.0800, -.040+.010*k, .050), (q*.0850, -.038+.009*k, .015), (q*.0820, -.036+.008*k, -.022-.004*k)], [.008, .0070, .0020], .003)
        for k in range(34): a = -.1+(pi+.2)*k/33; c.meche([(.050*cos(a), .030+.060*sin(a), .122), (.0850*cos(a), .018+.0980*sin(a), .060), (.0850*cos(a), .018+.0960*sin(a), .0), (.0740*cos(a), .016+.0850*sin(a), -.046+.004*sin(k*2.3))], [.008, .0100, .0092, .0030], .0020, 6)
        _brillant(v, c)
def hors_(b, p, d, s=1.):   # sort un point de l'argile vers le haut (s=0) ou vers l'avant (s=1), jusqu'à la distance d
    p = A_(p); n = A_((0, -s, 1-s+.02)); n = n/np.linalg.norm(n)
    def f(p): i = np.clip((p-b.mn)/b.pas, 0, np.array(b.D.shape)-2.001); a = i.astype(int); u = i-a; c = b.D[a[0]:a[0]+2, a[1]:a[1]+2, a[2]:a[2]+2]; c = c[0]*(1-u[0])+c[1]*u[0]; c = c[0]*(1-u[1])+c[1]*u[1]; return float(c[0]*(1-u[2])+c[1]*u[2])
    for _ in range(60):
        q = f(p)
        if q >= d-.0004: break
        p = p+n*max(.0004, d-q)
    return p
def col_(b, m, deco=None, bout=(.074, 1.300), ouvre=.012, zc=1.442):   # le grand col de chemise à pointes, rabattu sur le pull ; deco(q, point) pose les motifs
    def brut(q, t, u):
        a = pi/2-q*pi*.985*t if q > 0 else pi/2+pi*.985*t; h = np.array([.0610*cos(a), .010+.0580*sin(a), zc-.030*t*t]); l = .046+.022*t; o = np.array([(.0610+l*.85)*cos(a), .010+(.0580+l*.85)*sin(a), zc-.012-l*.95]); w = float(np.clip((t-.52)/.48, 0, 1)); h[0] = h[0]*(1-w)+q*ouvre*w; o = o*(1-w)+A_((q*bout[0], o[1], bout[1]))*w; p = h+(o-h)*u; p[2] += .010*sin(u*pi)*(1-.6*w)
        return p, float(sm((t-.45)/.35))
    NT, NU, GR = 41, 13, {}
    for q in S2:   # la grille du col : posée sur le pull, puis repassée (les écarts sont lissés)
        A = np.array([[brut(q, t, u)[0] for u in np.linspace(0, 1, NU)] for t in np.linspace(0, 1, NT)]); B = np.array([[hors_(b, A[i, k], .0070+.003*sin(k/(NU-1)*pi), brut(q, i/(NT-1), 0)[1]) if k > 2 else A[i, k] for k in range(NU)] for i in range(NT)]); E = B-A; k_ = np.linalg.norm(E, axis=2) > .035; E[k_] = 0
        for _ in range(10): E_ = np.pad(E, ((1, 1), (1, 1), (0, 0)), 'edge'); E = (E_[2:, 1:-1]+E_[:-2, 1:-1]+E_[1:-1, 2:]+E_[1:-1, :-2]+2*E)/6
        E[:, 0] = 0; GR[q] = A+E*1.12
    def pt_(q, t, u, e=0.):
        g = GR[q]; x, y = np.clip(t, 0, 1)*(NT-1), np.clip(u, 0, 1)*(NU-1); i, k = min(int(x), NT-2), min(int(y), NU-2); x -= i; y -= k; p = (g[i, k]*(1-y)+g[i, k+1]*y)*(1-x)+(g[i+1, k]*(1-y)+g[i+1, k+1]*y)*x; n = np.cross(g[i+1, k]-g[i, k], g[i, k+1]-g[i, k]); n = n/(np.linalg.norm(n)+1e-9); n = n if n@A_((p[0], p[1]-.01, .06)) > 0 else -n; return p+n*e
    with os_('buste', lambda V: (IO['tete'], .25*sm((V[:, 2]-1.42)/.04))):
        nappe([[(.0605*cos(a), .010+.0575*sin(a), z) for a in (np.linspace(0, 2*pi, F_(33, 17)) if ouvre < .02 else np.linspace(-pi/2+.75, 3*pi/2-.75, F_(27, 15)))] for z in (1.380, zc-.002)], m, double=True, vers='dehors')
        for q in S2:
            nappe([[pt_(q, t, u) for u in np.linspace(0, 1, F_(9, 5))] for t in np.linspace(0, 1, F_(30, 15))], m, double=True); lisr([pt_(q, t, 1.) for t in np.linspace(0, 1, F_(30, 15))]+[pt_(q, 1., u) for u in np.linspace(1, 0, 6)], .0016, m, 5, 1)
            deco and deco(q, lambda t, u, e=.0016, q=q: pt_(q, t, u, e))
def garcon2():   # laissez-passer n° 2 : les cheveux noirs, la raie sur le côté, le pull bleu ciel, le grand col à carreaux orange
    _mats9('#a9bfd8', '#2a3350', '#1c1718', peau=('#edbf9c', .55, 0, 0, 1), levre=('#cf8370', .55, 0, 0, 1), sourcil=('#2a1d18', .7, 0, 0, 0), iris0=('#1c100a', .2, 0, 0, 5), iris1=('#3c2416', .2, 0, 0, 5), iris2=('#5a3822', .2, 0, 0, 5), ecru=('#e9e2d6', .8, 0, 1, 0), carreau=('#e08a34', .8, 0, 0, 0), marine=('#26345c', .8, 0, 1, 0)); v = visage(dict(ENF9, sc=1.46, zc=1.622, m=1.0, joue=1.06, nez=.74, nezl=1.0, levre=.95, bouche=.92, sourire=.55, oeil=.98, arc=.45, ouv=.48, cils=False, sourcil=1.35, menton=1.35, ouverte=.02, clos=.55, trait=.12, pli=0, rond=.98, fossette=.1)); ep = .162; cou(v, z0=1.36)
    laine = lambda V: (1+.05*np.sin(V[:, 2]*560))[:, None]*np.ones(3); b = tronc_('ton', ep, .83, laine, True); G.objet('buste')
    with os_('buste', wT): lisr([hors_(b, (.066*cos(a), .010+.066*sin(a), 1.392-.012*max(0, -sin(a))), .002) for a in np.linspace(-pi/2-.62, -pi/2+.62, F_(17, 9))], .0062, 'marine', F_(8, 5), 1)
    def carreaux(q, p):
        if FOU: return
        for t in np.linspace(.04, .97, 15): lisr([p(t, u) for u in np.linspace(.02, .98, 7)], .0010, 'carreau', 4, 1)
        for u in (.2, .42, .64, .86): lisr([p(t, u) for t in np.linspace(.02, .99, 26)], .0010, 'carreau', 4, 1)
    col_(b, 'ecru', carreaux, (.082, 1.292)); bord9('ton', .825, .044, .148, .116, lambda V: (1+.14*np.sin(np.arctan2(V[:, 1], V[:, 0])*140))[:, None]*np.ones(3))
    for q in S2: manche9(q, ep, 'ton', .832, .031, 1.18, laine); main_(q, ep)
    jambes9('ton2', .077, .97, lambda V: (1+.10*np.sin(V[:, 0]*900))[:, None]*np.ones(3), fin=.054, zh=.89, pli=False, fd=.004); pied9(.077, 'basket', 'basket'); G.objet('buste'); raie9(v); return enfant_(os_de(v, ep))
def garcon3():   # laissez-passer n° 3 : le bol brun aux reflets, le pull crème en V, la chemise bleue à petits motifs
    _mats9('#ead5a8', '#6a4a34', '#3a261c', peau=('#f0c3a2', .55, 0, 0, 1), levre=('#cf8674', .55, 0, 0, 1), sourcil=('#4a3024', .7, 0, 0, 0), iris0=('#1c2630', .2, 0, 0, 5), iris1=('#3a4c58', .2, 0, 0, 5), iris2=('#5c717c', .2, 0, 0, 5), bleuc=('#1c4aa6', .7, 0, 1, 0), motifr=('#c8323c', .7, 0, 0, 0), motifb=('#f0ece4', .7, 0, 0, 0), maille2=('#f3e3bd', .85, 0, 1, 3)); v = visage(dict(ENF9, sc=1.56, zc=1.634, m=1.04, joue=1.20, nez=.60, nezl=1.0, levre=.80, bouche=1.06, sourire=1.25, oeil=1.0, arc=.8, ouv=.46, cils=False, sourcil=.9, menton=1.25, ouverte=.02, clos=.55, trait=.12, pli=0, rond=1.02, fossette=.25)); ep = .160; cou(v, z0=1.36)
    laine = lambda V: (1+.05*np.sin(V[:, 2]*560))[:, None]*np.ones(3); b = tronc_('ton', ep, .83, laine, True); G.objet('buste')
    with os_('buste', wT):   # l'encolure en V : la chemise dedans, la peau, la bordure à côtes
        bas = 1.215; hw = lambda z: .064*(z-bas)/(1.385-bas); hs = lambda z: .032*max(0, z-1.290)/(1.385-1.290)
        def fv(x, z, e):   # le devant, jusqu'en haut du cou
            if z < 1.36: return surf(b, x, z, e)
            t = (z-1.36)/.065; return surf(b, x, 1.36, e)*(1-t)+t*A_((x, .008-.0560*math.sqrt(max(.05, 1-(x/.080)**2))-e*.6, 1.425))
        nappe([[fv(x*hw(z), z, .0036) for x in np.linspace(-1, 1, F_(11, 7))] for z in np.linspace(bas+.002, 1.418, F_(20, 10))], 'bleuc', double=True, vers=(0, -1, 0)); nappe([[fv(x*hs(z), z, .0056) for x in np.linspace(-1, 1, 7)] for z in np.linspace(1.292, 1.420, F_(12, 6))], 'peau', double=True, vers=(0, -1, 0)); lisr([fv(-hs(z) if z > 1.292 else 0, z, .0056) for z in np.linspace(1.400, bas+.004, F_(16, 8))], .0014, 'bleuc', 4, 1)
        for q in S2:
            bandeau_(b, [(q*hw(z), z) for z in (1.385, 1.30, bas)], [.0095, .0095, .0095], 'ton', .0052, 4)
            [lisr([surf(b, q*(hw(z)+d), z, .0062) for z in np.linspace(bas+.004, 1.372, F_(14, 7))], .0016, 'maille2', 5, 1) for d in ((-.007, -.0023, .0023, .007) if not FOU else (.006,))]
    def motifs(q, p):   # de petits motifs de couleur jetés sur le bleu
        if FOU: return
        for k, (t, u) in enumerate(((.90, .70), (.80, .45), (.72, .78), (.60, .35), (.52, .70), (.40, .40), (.28, .72), (.16, .40))):
            for j in range(3): lisr([p(t+.012*(j-1), u-.09+.02*j), p(t+.012*(j-1)+.006, u+.02), p(t+.012*(j-1), u+.09)], [.0012, .0028, .0012], ('motifb', 'motifr', 'motifb')[(j+k*(q > 0)) % 3], 5, 2)
    col_(b, 'bleuc', motifs, (.096, 1.318), .040); bord9('ton', .825, .044, .148, .116, lambda V: (1+.14*np.sin(np.arctan2(V[:, 1], V[:, 0])*140))[:, None]*np.ones(3))
    for q in S2: manche9(q, ep, 'ton', .832, .031, 1.22, laine); main_(q, ep)
    jambes9('ton2', .077, .97, lambda V: (1+.12*np.sin(V[:, 0]*900))[:, None]*np.ones(3), fin=.054, zh=.89, pli=False, fd=.004); pied9(.077, 'basket', 'basket'); G.objet('buste'); bol9(v, .012, -.026); return enfant_(os_de(v, ep))

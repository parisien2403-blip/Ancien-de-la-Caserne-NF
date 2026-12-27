# (10.604) Les pains, les viennoiseries et les gâteaux de la boulangerie : lus par volcans.py (la vitrine de la rue) et par boulangerie.py (la boutique). Rien n'est cuit d'ici.
for n, c, k in (('pd1', '#c9832f', dict(rough=.6)), ('pd2', '#b06a22', dict(rough=.6)), ('pd3', '#e0a850', dict(rough=.6)), ('pmi', '#f3dfb2', {}), ('pfa', '#f7efdc', {}), ('pch', '#3b1d10', dict(refl=.15, rough=.35)), ('pcr', '#fbf3dd', {}), ('pfr', '#c81f2c', dict(refl=.2, rough=.3)), ('pci', '#f6cf3a', dict(refl=.2, rough=.3)), ('pro', '#f2a6b4', {}), ('pve', '#8fb53a', {}), ('pmy', '#3b3560', {}), ('pab', '#f0922c', dict(refl=.2, rough=.3)), ('pdo', '#d8b25a', {}), ('ppa', '#fffdf6', {}), ('pos', '#c99a5e', {}), ('po2', '#a87a42', {}), ('pet', '#1c1c1e', {})): mat(n, c, **k)
def baguette(p, q, r=.030, m='pd1', coups=1):
    A_, B_ = np.array(p, float), np.array(q, float); D = B_-A_; tube([A_+D*t for t in ((0, .04, .16, .5, .84, .96, 1) if not LOIN else (0, .1, .9, 1))], [r*.3, r*.72, r, r*1.05, r, r*.72, r*.3] if not LOIN else [r*.4, r, r, r*.4], m, F3(8, 6, 4), L=9)
    if LOIN or not coups: return
    n = np.cross(D/np.linalg.norm(D), (1, 0, 0) if abs(D[0]) < abs(D[2])+abs(D[1]) else (0, 0, 1)); n = np.array((0, -1., 0)) if abs(D[2]) > .5*np.linalg.norm(D) else np.array((0, 0, 1.)); e = np.cross(D/np.linalg.norm(D), n)
    for t in (.17, .33, .5, .67, .83)[::1 if not MOB else 2]: tube([A_+D*(t-.05)+n*r*.80-e*r*.45, A_+D*t+n*r*1.02, A_+D*(t+.05)+n*r*.80+e*r*.45], [.001, r*.17, .001], 'pfa', 4, L=9)
def miche(x, y, z, r, t=0, m='pd2'):   # 0 la boule farinée, 1 la bâtarde, 2 la couronne, 3 la tresse
    if t == 2: tube([(x+r*.72*math.cos(a), y+r*.72*math.sin(a), z+r*.30) for a in np.linspace(0, 2*pi, F3(17, 11, 7))], r*.29, m, F3(8, 6, 4), L=9); LOIN or [tube([(x+r*q*math.cos(a), y+r*q*math.sin(a), z+r*(.59-.10*abs(q-.72)/.2)) for q in (.52, .72, .92)], .006, 'pfa', 4, L=9) for a in np.arange(0, 6.2, .9)]; return
    if t == 3: [boule(x+r*(-1.05+.42*i), y+r*.14*(-1)**i, z+r*.36, r*.40, 'pd1' if i % 2 else 'pd3', (1.05, .95, .85), F3(9, 6, 5), F3(6, 4, 3)) for i in range(6)]; return
    s = (1.45, .85, .62) if t == 1 else (1, 1, .64); boule(x, y, z+r*s[2]*.92, r, m, s, F3(14, 9, 6), F3(9, 6, 4)); LOIN or [tube([(x+r*s[0]*(.36*i-.16), y-r*.55, z+r*s[2]*1.62), (x+r*s[0]*.36*i, y, z+r*s[2]*1.93), (x+r*s[0]*(.36*i+.16), y+r*.55, z+r*s[2]*1.62)], [.002, r*.07, .002], 'pfa', 4, L=9) for i in (-1, 0, 1)]
def croissant(x, y, z, a=0., k=1.):
    T = np.linspace(-1.3, 1.3, F3(9, 6, 4)); P = [(x+k*(.050*math.sin(t)*math.cos(a)-.042*(math.cos(t)-.6)*math.sin(a)), y+k*(.050*math.sin(t)*math.sin(a)+.042*(math.cos(t)-.6)*math.cos(a)), z+k*.020) for t in T]; tube(P, [k*(.007+.019*max(0, math.cos(t*1.12))*(1+.10*(i % 2))) for i, t in enumerate(T)], 'pd1', F3(8, 6, 4), L=9)
    if not LOIN and not MOB: [boule(*P[i], k*.0225*max(.4, math.cos(T[i]*1.1)), 'pd2', (1, 1, .9), 7, 5) for i in (2, 4, 6)]
def painchoc(x, y, z, k=1.): boule(x, y, z+.022*k, .030*k, 'pd1', (1.55, 1.05, .72), F3(10, 7, 5), F3(6, 5, 3)); LOIN or [(tube([(x+s*.046*k, y+q*.013*k, z+.020*k), (x+s*.052*k, y+q*.013*k, z+.020*k)], .0055*k, 'pch', 5, L=9)) for s in S2 for q in S2]
def eclair_p(x, y, z, m='pch', a=0.): u = np.array((math.cos(a), math.sin(a), 0)); c = np.array((x, y, z)); tube([c-u*.066+(0, 0, .018), c-u*.05+(0, 0, .018), c+u*.05+(0, 0, .018), c+u*.066+(0, 0, .018)], [.010, .020, .020, .010], 'pd3', F3(8, 6, 4), L=9); tube([c-u*.050+(0, 0, .030), c+(0, 0, .032), c+u*.050+(0, 0, .030)], [.009, .014, .009], m, F3(7, 5, 4), L=9)
def religieuse(x, y, z, m='pch'): boule(x, y, z+.022, .032, 'pd3', (1, 1, .8), F3(10, 7, 5), F3(6, 5, 3)); boule(x, y, z+.036, .027, m, (1, 1, .55), F3(10, 7, 5), F3(5, 4, 3)); boule(x, y, z+.061, .018, 'pd3', nu=F3(8, 6, 4), nv=F3(6, 4, 3)); boule(x, y, z+.071, .014, m, (1, 1, .6), F3(8, 6, 4), F3(5, 4, 3)); LOIN or [boule(x+.026*math.cos(a), y+.026*math.sin(a), z+.046, .006, 'pcr', nu=5, nv=4) for a in np.arange(0, 6.2, 6.283/7)]
def tarte(x, y, z, r, k=0):   # 0 fraises, 1 citron meringué, 2 pommes, 3 abricots, 4 flan, 5 myrtilles
    lathe(x, y, z, [(r*.88, 0), (r, .030), (r*.97, .034), (r*.92, .022), (0, .024)], 'pd3', F3(22, 14, 8), L=9)
    if k == 4: lathe(x, y, z, [(r*.93, .02), (r*.93, .040), (r*.80, .046), (0, .045)], 'pd1', F3(20, 12, 8), L=9); return
    if k == 1: lathe(x, y, z, [(r*.92, .024), (r*.90, .028), (0, .030)], 'pci', F3(20, 12, 8), L=9); LOIN or [boule(x+q*r*math.cos(a), y+q*r*math.sin(a), z+.036, r*.13, 'pcr', (1, 1, 1.2), 6, 4) for q in ((0, .38, .74) if r > .06 else (.45,)) for a in np.arange(0, 6.2, 6.283/max(1, round(q*17) if r > .06 else 5))]; return
    if LOIN: lathe(x, y, z, [(r*.90, .03), (0, .034)], {0: 'pfr', 2: 'pd1', 3: 'pab', 5: 'pmy'}[k], 8, L=9); return
    for q in ((0, .30, .58, .82) if r > .06 else (0, .62)):
        n = 1 if q == 0 else max(5, round(q*(16 if k != 5 else 20)*(1 if not MOB else .6)))
        for a in np.arange(n)*2*pi/n+q*3: boule(x+q*r*math.cos(a), y+q*r*math.sin(a), z+.034, r*(.155 if r > .06 else .26), {0: 'pfr', 2: 'pd3', 3: 'pab', 5: 'pmy'}[k], (1, 1, .9) if k in (0, 5) else (1.25, .8, .5), 6 if k != 0 else 7, 4)
def millefeuille(x, y, z, a=0.): 
    with G.at(x, y, 0, rz=a): [bt(-.030, .030, -.052, .052, z+h0, z+h1, m, 0) for h0, h1, m in ((0, .010, 'pd1'), (.010, .024, 'pcr'), (.024, .034, 'pd1'), (.034, .048, 'pcr'), (.048, .056, 'pd1'), (.056, .062, 'ppa'))]; LOIN or [bt(-.030, .030, q, q+.005, z+.062, z+.0627, 'pch', 0) for q in (-.034, -.010, .014, .036)]
def gateau(x, y, z, r, k=0):   # 0 forêt-noire, 1 saint-honoré, 2 fraisier, 3 opéra (carré)
    if k == 3: bt(x-r, x+r, y-r*.7, y+r*.7, z, z+.052, 'pch', .003); LOIN or lettres_h('Opéra', x, y-.02, z+.0525, .045, 'pdo'); return
    c1, c2 = (('pch', 'pcr'), ('pd3', 'pcr'), ('pcr', 'pfr'))[k]; lathe(x, y, z, [(r, 0), (r, .020), (r*1.004, .020), (r*1.004, .034), (r, .034), (r, .062), (r*.96, .068), (0, .070)], c1, F3(26, 16, 9), L=9); LOIN or lathe(x, y, z, [(r*1.006, .021), (r*1.006, .033)], c2, F3(26, 16, 9), L=9, ferme=False)
    n = F3(10, 8, 4); [(boule(x+r*.78*math.cos(a), y+r*.78*math.sin(a), z+.080, r*.16, 'pcr' if k != 1 else 'pd1', nu=F3(8, 6, 4), nv=F3(6, 4, 3)), LOIN or boule(x+r*.78*math.cos(a), y+r*.78*math.sin(a), z+.080+r*.17, r*.09, 'pfr' if k != 1 else 'pdo', nu=6, nv=4)) for a in np.arange(n)*2*pi/n]
    LOIN or [boule(x+r*.3*math.cos(a), y+r*.3*math.sin(a), z+.076, r*.14, 'pcr' if k != 0 else 'pch', (1, 1, .6), 7, 4) for a in np.arange(0, 6.2, 1.26)]
def lettres_h(t, x, y, z, h, m): pass
def prix_p(x, y, z, t, w=.085, h=.05):   # l'étiquette blanche pliée, au bord du plateau
    G.add([(x-w/2, y, z), (x+w/2, y, z), (x+w/2, y+h*.35, z+h), (x-w/2, y+h*.35, z+h)], [np.array([[0, 1, 2, 3]])], 'ppa', L=9)
    if not LOIN: q = h*.33; G.add([(x-w*.38, y+.12*h-.001, z+q), (x+w*.38, y+.12*h-.001, z+q), (x+w*.38, y+.2*h-.001, z+q*1.7), (x-w*.38, y+.2*h-.001, z+q*1.7)], [np.array([[0, 1, 2, 3]])], 'pet', L=9)
def panier(x, y, z, rx, ry, h, m='pos', m2='po2'):   # le panier d'osier rond : quatre brins, le bord tressé
    lathe(0, 0, 0, [(0, 0)], m, 4) if 0 else None; n = F3(18, 12, 7); A_ = np.linspace(0, 2*pi, n)
    for i in range(F3(5, 4, 2)): t = i/(F3(5, 4, 2)-1); f = .84+.16*t; tube([(x+rx*f*math.cos(a), y+ry*f*math.sin(a), z+.012+h*t) for a in A_], h*.13 if not LOIN else h*.3, m if i % 2 else m2, F3(5, 4, 3), L=9)
def gerbe(x, y, z, n, h, r=.12, seed=0, pan=True):   # les baguettes debout dans leur panier
    R = np.random.default_rng(seed); pan and panier(x, y, z, r*1.15, r*1.15, h*.34)
    for i in range(n): a = i*2.4; q = r*.78*math.sqrt((i+.5)/n); b = 1.25; l = h*(.93+.12*R.random()); baguette((x+q*math.cos(a), y+q*math.sin(a), z+.02), (x+q*b*math.cos(a)+.02*R.normal(), y+q*b*math.sin(a), z+l), .028, ('pd1', 'pd2', 'pd3')[i % 3])

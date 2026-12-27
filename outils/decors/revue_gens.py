# Les artistes de la revue (10.597), inventés pour le jeu : la danseuse de cancan (corselet, culotte bouffante, bas noirs, bottines ; ses jupons bougent dans le jeu), la meneuse de revue en fourreau et coiffe de plumes, l'acrobate. Lu par gens.py.
def _plume9(p, d, l, w, m, m2=None, retombe=.35, e2=None):   # une grande plume : la tige, la palme qui retombe
    p, d = A_(p), A_(d)/np.linalg.norm(d); s = np.cross(d, e2 if e2 is not None else (0, 1., 0)); s = s/(np.linalg.norm(s)+1e-9); f = np.cross(s, d); n = F_(12, 7)
    C = [p+d*l*t+f*retombe*l*t*t*(1 if f[2] < 0 else -1)*-1+A_((0, 0, -.10*l*t**3)) for t in np.linspace(0, 1, n)]; L_ = lambda t: w*(.25+1.5*t-.75*t*t)*max(.05, 1-t**7)
    nappe([[tuple(c+s*u*L_(t)*(1+.10*math.sin(i*2.7+u*3))-A_((0, 0, .22*L_(t)*u*u))) for u in np.linspace(-1, 1, F_(7, 5))] for i, (c, t) in enumerate(zip(C, np.linspace(0, 1, n)))], m, double=True); lisr([tuple(c) for c in C], [.0030, .0008], m2 or m, 4, 1)
def _cou9(m='galon'):   # le ruban de velours et son bijou
    lisr([(.0530*cos(a), .008+.0510*sin(a), 1.452) for a in np.linspace(0, 2*pi, F_(29, 15))], .0062, m, 6, 1); boule(0, -.047, 1.444, .0085, 'galon', (1, .6, 1.3), 9, 6)
def cancan():
    M_('ton', '#c41e2c', .34, 0, 1, 3); M_('ton2', '#fff8ee', .8, 0, 1, 4); M_('galon', '#e8bd52', .3, .8, 0, 0); M_('bas9', '#17141a', .55, 0, 1, 0); M_('velours', '#141016', .8, 0, 1, 0)
    v = visage(dict(sc=1.04, joue=1.08, nez=.82, nezl=.92, levre=1.28, bouche=1.08, sourire=1.65, oeil=1.14, arc=1.35, ouv=.62)); ep = .150; cou(v); b = buste_(ep, 'ton', True, .93)
    for q in S2:
        main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_); a = Glaise((q*ep-.08, -.08, .78), (q*ep+.08, .08, 1.42), P_(.0038, .0056)); a.cone((q*ep, 0, 1.34), (q*ep, .004, 1.055), .043, .033, .02); a.cone((q*ep, .004, 1.05), (q*ep, 0, .80), .034, .0215, .02); a.ell((q*ep, .003, .97), (.036, .036, .070), .03)
        with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062))): peau(a, 'peau', N_(3000, 900), 1)
        a = Glaise((q*ep-.11, -.11, 1.18), (q*ep+.11, .11, 1.47), P_(.0045, .0066)); a.ell((q*(ep-.004), 0, 1.342), (.088, .080, .074), .02); X, Y, Z = np.meshgrid(*a.ax, indexing='ij', sparse=True); a.D = (a.D+.0040*np.sin(np.arctan2(Y, X-q*ep)*9)).astype('f4')
        with os_('bras%d' % b_): peau(a, 'ton', N_(2200, 700), 1); nappe([[(q*ep+(.047+.014*t+.005*t*sin(9*A))*cos(A), (.047+.014*t+.005*t*sin(9*A))*sin(A), 1.282-.036*t) for A in np.linspace(0, 2*pi, F_(55, 28))] for t in np.linspace(0, 1, 4)], 'ton2', double=True, vers='dehors')
        # la culotte bouffante de dentelle, le bas noir, la bottine
        G.objet('jambes'); j = Glaise((q*.076-.12, -.13, .46), (q*.076+.12, .14, .94), P_(.0050, .0076)); j.cone((q*.070, .004, .88), (q*.078, .004, .56), .098, .078, .03); X, Y, Z = np.meshgrid(*j.ax, indexing='ij', sparse=True); j.D = (j.D+.0040*np.sin(np.arctan2(Y, X-q*.076)*11+Z*20)).astype('f4')
        with os_('cuisse%d' % b_, lambda V: (IO['bassin'], sm((V[:, 2]-.80)/.10))): peau(j, 'ton2', N_(2800, 800), 1); [nappe([[(q*.078+(.066+.032*t+.006*t*sin(10*A+k))*cos(A), .004+(.066+.032*t+.006*t*sin(10*A+k))*sin(A), zf-.040*t) for A in np.linspace(0, 2*pi, F_(61, 30))] for t in np.linspace(0, 1, 4)], 'ton2', double=True, vers='dehors') for k, zf in enumerate((.575, .545))]; lisr([(q*.078+.070*cos(A), .004+.070*sin(A), .572) for A in np.linspace(0, 2*pi, F_(29, 15))], .0052, 'ton', 6, 1)
        a = Glaise((q*.072-.08, -.07, .02), (q*.072+.08, .08, .62), P_(.0045, .007)); a.cone((q*.074, 0, .60), (q*.070, .004, .44), .058, .046, .02); a.cone((q*.070, .004, .44), (q*.070, .014, .10), .050, .028, .02); a.ell((q*.070, .022, .32), (.044, .048, .10), .03)
        with os_('tibia%d' % b_, lambda V, b_=b_: (IO['cuisse%d' % b_], sm((V[:, 2]-.42)/.06))): peau(a, 'bas9', N_(1500, 500), 1)
    M_('soulier', '#b3121b', .3, 0, 1, 3); souliers('soulier', bas='soulier')
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):   # le corselet : la pointe, le laçage d'or, les baleines
        for x in np.linspace(-.105, .105, 7): lisr([surf(b, x*(1-.18*t), 1.300-.27*t, .0030) for t in np.linspace(.12, 1, F_(9, 6))], .0016, 'galon', 4, 1)
        for i in range(6): z = 1.255-.036*i; [lisr([surf(b, q*.017, z, .006), surf(b, -q*.017, z-.026, .006)], .0022, 'galon', 4, 2) for q in S2]
        nappe([[(.124*cos(a)*(1+.06*t), .104*sin(a)*(1+.06*t)-.003, 1.022+.016*t-.050*max(0, -sin(a))**5) for a in np.linspace(0, 2*pi, F_(40, 20))] for t in np.linspace(0, 1, 3)], 'galon', vers='dehors')
    with os_('buste'):   # le haut du corselet : la guimpe claire et la collerette de dentelle
        [nappe([[(R*(1+.0)*cos(a), .006+R*.88*sin(a), 1.418-.050*t+.006*t*sin(14*a+k*2)) for a in np.linspace(0, 2*pi, F_(85, 42))] for t, R in ((0, .062+.004*k), (.5, .088+.010*k), (1, .108+.014*k))], 'ton2', double=True, vers=(0, 0, 1)) for k in (0, 1)]; _cou9('velours')
    cheveux(v, 'chignon')
    def pl():   # les plumes d'autruche et l'aigrette, le nœud
        for i, (x, y, z, l) in enumerate(((-.34, .10, 1, .20), (-.05, .05, 1, .25), (.30, .10, 1, .21), (.08, .55, .9, .19))): _plume9((.020, .050, .118), (x, y, z), l, .034, ('ton', 'ton2', 'ton', 'ton2')[i], None, .30, (0, 1., .05))
        boule(.020, .036, .124, .017, 'galon', (1, .7, 1), 12, 8); [boule(.020+q*.026, .040, .122, .022, 'ton', (1.1, .5, .8), 10, 7) for q in S2]
    _teteobj(v, pl); return os_de(v, ep)
def meneuse():
    M_('ton', '#b3121b', .22, .35, 1, 3); M_('ton2', '#fdf4e4', .7, 0, 1, 4); M_('galon', '#f0c860', .25, .85, 0, 0); M_('velours', '#141016', .8, 0, 1, 0)
    v = visage(dict(sc=1.03, joue=1.0, nez=.88, nezl=.90, levre=1.25, bouche=1.06, sourire=1.4, oeil=1.10, arc=1.5, ouv=.58)); ep = .152; cou(v); b = buste_(ep, 'ton', True, .92); jupe('ton', 1.05, .045, .106, .300, 9, 'ton2', 'galon', amp=.014); souliers('soulier')
    for q in S2:
        manche(q, ep, 'ton', z1=.800, fin=.028); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): [nappe([[(q*ep+(.030+.045*t+.006*t*sin(8*A+k))*cos(A), (.030+.045*t+.006*t*sin(8*A+k))*sin(A), .845-.012*k-.030*t) for A in np.linspace(0, 2*pi, F_(49, 24))] for t in np.linspace(0, 1, 4)], 'ton2', double=True, vers='dehors') for k in (0, 1)]
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):   # les rayons d'or brodés, la ceinture
        for i in range(-4, 5): lisr([surf(b, i*.0045, 1.075, .004), surf(b, i*.020, 1.20, .004), surf(b, i*.030, 1.335-.004*i*i, .004)], [.0030, .0024, .0012], 'galon', 4, 3)
        nappe([[(.123*cos(a)*(1+.05*t), .102*sin(a)*(1+.05*t)-.003, 1.030+.036*t) for a in np.linspace(0, 2*pi, F_(40, 20))] for t in np.linspace(0, 1, 3)], 'galon', vers='dehors'); boule(0, -.110, 1.050, .020, 'ton2', (1, .5, 1), 12, 8)
    with os_('buste'): _cou9('galon'); [lisr([(R*sin(a), .006-R*.92*cos(a), z-.018*math.cos(a)) for a in np.linspace(-1.9, 1.9, F_(25, 13))], .0036, 'galon', 5, 1) for R, z in ((.072, 1.424), (.086, 1.410))]
    cheveux(v, 'chignon')
    def pl():   # la grande coiffe : le diadème, l'éventail de plumes
        n = F_(15, 9)
        for k, (l, dy) in enumerate(((.40, .055), (.30, .030))):
            for i in range(n-k*2): a = (i/(n-1-k*2)-.5)*2.7; _plume9((.055*sin(a), dy, .075+.045*cos(a)), (sin(a), .12+.10*k, cos(a)*1.0+.12), l*(1-.10*abs(a)), .040, ('ton2', 'ton')[(i+k) % 2], 'galon', .10, (0, 1., 0))
        nappe([[((.088+.004*t)*sin(a), .012-(.106+.004*t)*cos(a), .072+(.018+.052*math.cos(a*.8)**4)*t) for a in np.linspace(-1.7, 1.7, F_(33, 17))] for t in np.linspace(0, 1, 4)], 'galon', double=True, vers=(0, -1, 0)); [boule(.090*sin(a), .010-.110*cos(a), .086+.028*math.cos(a)**4, .0085 if i % 2 else .012, 'ton', nu=8, nv=6) for i, a in enumerate(np.linspace(-1.2, 1.2, 9))]
    _teteobj(v, pl); return os_de(v, ep)
def acrobate():   # le collant blanc, l'étoile et la ceinture d'or, les poignets rouges
    def ex(v, ep, b):
        with os_('buste', wT):
            _ceint(b, 1.030, .044, 'galon9', .0120, 'or9'); P9 = [((.050 if i % 2 == 0 else .021)*sin(i*pi/5), (.050 if i % 2 == 0 else .021)*cos(i*pi/5)) for i in range(11)]; nappe([[surf(b, x*t, 1.260+z*t, .0100) for x, z in P9] for t in (.02, .5, 1)], 'galon9', double=True, vers=(0, -1, 0))
        for q in S2:
            G.objet('bras%d' % (q > 0))
            with os_('avant%d' % (q > 0)): nappe([[(q*ep+(r)*cos(a), r*sin(a), z) for a in np.linspace(0, 2*pi, F_(29, 15))] for z, r in ((.895, .032), (.890, .0365), (.822, .0300), (.816, .026))], 'rouge9', vers='dehors')
    return _sc(dict(m=1.10, menton=1.30, joue=.96, nez=1.04, levre=.98, sourire=1.55, sourcil=1.3), '#f6f1e6', '#f6f1e6', '#2a1a10', '#e2ae86', 'd', mats=dict(ton=('#f6f1e6', .5, 0, 1, 3), ton2=('#f6f1e6', .5, 0, 1, 4), galon9=('#e8bd52', .3, .8, 0, 0), rouge9=('#b3121b', .5, 0, 1, 0)), tete=lambda v: court9(v, vers=.35), extra=ex, tj=None, jb=dict(w=.80, fin=.046), pied=('mocassin', 'ton2'), ceint=False)

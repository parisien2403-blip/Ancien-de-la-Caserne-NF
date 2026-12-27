# Les gens de la caserne (10.569) : gendarmes, chef de poste, barmen, DJ, éboueurs… puis les musiciens et les danseurs de la scène. Visages inventés, jamais une photo. Lu par gens.py.
HO9 = dict(F9, zc=1.590, m=1.08, menton=1.20, joue=.96, nez=1.08, nezl=1.06, levre=.88, sourire=1.15, homme=True, cils=False, sourcil=1.45, arc=.75, ouv=.60, oeil=1.04)
def ho_(**o): return visage(dict(HO9, **o))
def tronch(m, _, ep, gros=1., ventre=0., zbas=.98, hanche=1., poids=wT, n=(7500, 2000), pau=0., teint=None, pli=1.):   # le torse d'homme : les épaules larges, la poitrine plate, la taille droite
    G.objet('buste'); g = Glaise((-.31, -.26, zbas-.03), (.31, .23, 1.50), P_(.0044, .0066)); g.ell((0, .006, 1.235), (.146*gros, .100*gros, .165), .01); ta = .121 if hanche < .96 else .133; g.ell((0, .002, 1.05), (ta*gros, ta*.735*gros, .150), .07)
    if zbas < 1.0: g.ell((0, .010, .920), (.147*hanche, .108*hanche, .110), .06)
    if zbas < .85: g.cone((0, .010, .90), (0, .012, zbas-.02), .135*hanche, .150*hanche, .05)
    if ventre: g.ell((0, -.040, 1.045), (.118*gros, .090+.050*ventre, .115), .06)
    for q in S2: g.cone((q*.020, .014, 1.418), (q*(ep*.80), .006, 1.364+pau), .046, .043+pau*.5, .05); g.ell((q*.058, -.052, 1.290), (.066, .034, .062), .07)
    g.ell((0, -.018, 1.375), (.072, .050, .050), .03); g.ell((0, .046, 1.392), (.066, .040, .050), .03)
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); g.D = np.maximum(g.D+pli*(.0020*np.sin(X*70+4*np.sin(Z*12))*np.exp(-((Z-1.05)/.09)**2)+.0014*np.sin(X*55-Z*50)*np.exp(-((Z-1.36)/.05)**2)), zbas-Z).astype('f4')
    with os_('buste', poids, teint): peau(g, m, N_(*n), 1)
    return g
def pochev(b, x, z, m, bt, w=.036, h=.060, e=.0135):   # la poche à rabat, posée sur la veste
    with os_('buste', wT): pochev_(b, x, z, m, bt, w, h, e)
def pochev_(b, x, z, m, bt, w, h, e):
    f = lambda u: x+u*w; nappe([[surf(b, f(u), z-h*t, e+.0030*sin(pi*min(1, t*.9+.1))) for u in np.linspace(-1, 1, F_(7, 4))] for t in np.linspace(0, 1, F_(6, 4))], m, double=True, vers=(0, -1, 0)); nappe([[surf(b, x+u*w*1.06, z+.008-(.022+.009*(1-abs(u)))*t, e+.0062) for u in np.linspace(-1, 1, F_(7, 5))] for t in (0, .5, 1)], m, double=True, vers=(0, -1, 0)); lisr([surf(b, x+u*w*1.06, z+.008-(.022+.009*(1-abs(u))), e+.0064) for u in np.linspace(-1, 1, F_(9, 5))], .0011, m, 5, 1); bt and boule(*surf(b, x, z-.014, e+.0085), .0054, bt, (1, .5, 1), F_(9, 6), F_(6, 4))
def poing_(q, ep, r=.0105):   # la main fermée sur un manche tenu d'avant en arrière
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('main%d' % b_); h = Glaise((sx-.062, -.072, .640), (sx+.062, .062, .840), P_(.0024, .0038)); h.cone((sx, 0, .835), (sx, -.002, .775), .0185, .0190, .01); h.ell((sx+q*.002, -.002, .742), (.0155, .0345, .0400), .016)
    for (y, l) in ((-.0270, .0086), (-.0098, .0090), (.0080, .0086), (.0243, .0075)):
        P = [A_((sx+q*.004, y, .716)), A_((sx-q*.002, y, .690)), A_((sx-q*.026, y, .684)), A_((sx-q*.036, y, .706))]; [h.cone(P[i], P[i+1], l, l*.94, .004) for i in range(3)]
    h.cone((sx-q*.006, -.030, .752), (sx-q*.026, -.046, .726), .0112, .0092, .008); h.cone((sx-q*.026, -.046, .726), (sx-q*.036, -.026, .706), .0092, .0076, .006)
    with os_('avant%d' % b_, None, lambda V: 1-.10*sm((.69-V[:, 2])/.03)[:, None]*A_([-.6, .8, 1.])): peau(h, 'peau', N_(4200, 1100), 1)
def tenu_(q, ep, y=0., z=.704): return A_((q*ep-q*.017, y, z))   # le creux du poing
def court9(v, rec=0., epi=.0, dens=0, patte=True, r=.0062, haut=9., vers=.35, gonfle=.0):   # les cheveux courts : les mèches partent de la ligne du front et se couchent en arrière ; vers : la raie de côté ; rec : le front dégarni
    with dans_tete(v):
        c = Glaise((-.13, -.14, -.12), (.13, .17, .19), P_(.0025, .0040)); O = A_((0, .016, .030)); Ra = A_((.0835, .0995, .1005)); c.ell(tuple(O), tuple(Ra), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); aX = np.abs(X)
        ln = np.where(Y < -.030, .078+rec-.30*np.clip(aX-.045, 0, 1)-.0*Y, np.where(Y < .010, .030-(Y+.030)*.6, -.040+.0*Y)); ln = np.maximum(ln, -.034-(Y-.03)*.12); c.D = np.maximum(c.D, (ln-Z)*.7).astype('f4'); Rk = np.random.default_rng(3); n = F_(300, 170)
        for k in range(n):
            u = Rk.uniform(-1, 1); w = Rk.random()**1.2; f = abs(u)   # la racine : du milieu du front (0) à la tempe et derrière l'oreille (1)
            a = -pi/2+u*(1.30 if f < .55 else 1.30)*1.0; z0 = .080+rec*(1-f)-.020*f if f < .62 else .058-.09*(f-.62)/.38
            d = A_((cos(a)*(1.0), sin(a), 0)); h = np.clip((z0-O[2])/Ra[2], -.95, .97); d = A_((d[0]*math.sqrt(1-h*h), d[1]*math.sqrt(1-h*h), h)); d = d+w*A_((-d[0]*.45, 1.25, .55-.9*f)); d /= np.linalg.norm(d); av = max(0, 1-f*1.5)*(1-w)
            t1 = A_((u*.75+vers*.55*(1-f)*(1-w*.5), 1.0, .30-1.35*f-.75*w)); t1 /= np.linalg.norm(t1); L = Rk.uniform(.45, .66)
            P = []
            for t in (0, .30, .65, 1.):
                e = d*(1-t*L)+t1*(t*L); e /= np.linalg.norm(e); ep_ = (-.0022, .0052+gonfle*av+epi*max(0, e[2]), .0058+gonfle*av*.8+epi*max(0, e[2]), .0012)[int(round(t*3.03))]; P.append(O+e*(Ra+ep_))
            if P[-1][2] < -.040: P[-1][2] = -.040
            c.meche(P, [r*.62, r, r*.95, .0022], .0016, 5)
        for q in S2 if patte else (): [c.meche([(q*.0790, -.040+.009*k, .040), (q*.0825, -.032+.008*k, .008), (q*.0800, -.029+.007*k, -.018-.003*(k % 2))], [.0060, .0052, .0014], .003) for k in range(4)]
        for k in range(F_(46, 26)): a = -.25+(pi+.5)*(k+.5)/F_(46, 26); c.meche([O+A_((cos(a)*(Ra[0]+.004), sin(a)*(Ra[1]+.004), .030)), O+A_((cos(a)*(Ra[0]+.0045), sin(a)*(Ra[1]+.0045), -.020)), O+A_((cos(a+.04)*(Ra[0]*.965), sin(a+.04)*(Ra[1]*.955), -.064-.012*max(0, sin(a))+.003*sin(k*2.7)))], [r*.8, r, .0018], .0018, 5) if sin(a) > -.05 else None
        c.D = np.maximum(c.D, Z-haut).astype('f4'); _brillant(v, c)
def frise9(v, L=.045, n0=230, rec=0., bas=-.30, r=.0088):   # les boucles souples, la tignasse
    with dans_tete(v):
        e = .13+L; c = Glaise((-e, -e, -e), (e, e+.03, e+.05), P_(.0034, .0050)); c.ell((0, .020, .034), (.0865, .1020, .1030), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074+rec-(Y+.075)*.80-Z)*.8).astype('f4')
        for k in range(n0):
            u = (k*.618034) % 1; z = 1-1.62*(k+.5)/n0; a = u*2*pi; s_ = math.sqrt(1-z*z); d = A_((s_*cos(a), s_*sin(a), z)); p = A_((0, .020, .032))+d*A_((.088, .104, .103))
            if p[2] < .078+rec-(p[1]+.075)*.80 or z < bas and d[1] < 0: continue
            e1 = np.cross(d, (0, .3, 1.))+1e-6; e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); c.meche([p+d*(L*t)+(e1*cos(t*8+k)+e2*sin(t*8+k))*.0125*min(1, t*2)+A_((0, 0, -.014*t*t)) for t in np.linspace(0, 1, 7)], [r*.85, r*1.05, r, r*.5], .0026, 3)
        _brillant(v, c)
def lun9(v, m='monture', R=(.0250, .0205), teinte=None, e=.0016, goutte=0.):   # les lunettes ; teinte : les verres fumés
    with os_('tete'), dans_tete(v):
        ec, y, z = v['ecart'], -.1010, .003
        for q in S2:
            c = q*(ec+.0010); f = lambda a, k=1.: (c+R[0]*k*np.sign(cos(a))*abs(cos(a))**.85+q*goutte*.004*sin(a)*-1, z+R[1]*k*np.sign(sin(a))*abs(sin(a))**.85*(1+goutte*.28*(sin(a) < 0))-goutte*.002); fy = lambda x: y+.30*max(0, abs(x)-.030); lisr([(f(a)[0], fy(f(a)[0]), f(a)[1]) for a in np.linspace(0, 2*pi, F_(37, 19))], e, m, 6, 1)
            if teinte: nappe([[(f(a, k)[0], fy(f(a, k)[0])-.0016*(1-k*k), f(a, k)[1]) for a in np.linspace(0, 2*pi, F_(29, 15))] for k in (.01, .5, .97)], teinte, double=True)
            lisr([(q*(ec+R[0]), fy(ec+R[0]), z+.008), (q*.0800, -.072, z+.010), (q*.0850, -.040, z+.010), (q*.0890, .012, z+.005), (q*.0870, .030, z-.010)], e*.95, m, 6, 5)
        lisr([(-ec+R[0]*.94, y, z+.006), (0, y-.003, z+.010), (ec-R[0]*.94, y, z+.006)], e, m, 6, 4)
def bouc9(v, long=0.):   # le bouc et la moustache jointe
    _teteobj(v, lambda: mous9(.8))
    with os_('machoire'), dans_tete(v):
        c = Glaise((-.05, -.135, -.175-long), (.05, -.04, -.055), P_(.0018, .0030)); g = v['g']; Rb = np.random.default_rng(4)
        for k in range(46):
            x = Rb.uniform(-.024, .024); z = -.080-.022*Rb.random(); p = surf(g, x, z, .001); c.meche([p, p+A_((-x*.1, -.004, -.012)), A_((x*.72, -.0880, -.122-long*.5)), A_((x*.45, -.0850, -.130-long+.01*abs(x)/.024))], [.0024, .0044, .0036, .0008], .0024, 5)
        peau(c, 'cheveu', N_(4200, 1000), 1)
def mous9(ep=1.):   # la moustache fournie, posée sur la lèvre
    m = Glaise((-.055, -.130, -.090), (.055, -.055, -.025), P_(.0016, .0028)); [m.meche([(q*.0008, -.1046+.0004*k, -.0440-.0011*k), (q*.0140, -.1050+.0005*k, -.0445-.0014*k), (q*(.0265+.0005*k), -.0945, -.0480-.0016*k), (q*(.0345+.0004*k), -.0850, -.0540-.0010*k)], [.0026*ep, .0036*ep, .0030*ep, .0008], .0018, 6) for q in S2 for k in range(6)]; peau(m, 'cheveu', N_(2200, 560), 1)
def favoris9(v, bas=-.040):   # les pattes larges
    g = v['g']
    with os_('tete'), dans_tete(v):
        for q in S2:
            c = Glaise((min(q*.05, q*.10), -.075, bas-.03), (max(q*.05, q*.10), .02, .06), P_(.0020, .0032)); [c.meche([(q*.0800, -.040+.007*k, .040), (q*.0825, -.036+.006*k, .002), (q*(.0755), -.034+.006*k, bas-.003*(k % 3))], [.006, .0056, .0014], .003) for k in range(6)]; peau(c, 'cheveu', N_(1200, 360), 1)
def chem9(b, m='chem', cravate=None, ouv=False, z0=.98):   # la chemise : le col, la patte, les boutons, la cravate
    col9(m, ouv); patte9(b, m, z0, 1.40 if not ouv else 1.33)
    if cravate: cravate9(b, cravate)
    else: boutons9(b, [z for z in (1.03, 1.10, 1.17, 1.24, 1.31) if z > z0], 'nacre9', 0, .0054, .0048)
    if ouv:
        with os_('buste'): nappe([[surf(b, x*(.06+.94*t), 1.330+.110*t, .0030) for x in np.linspace(-.036, .036, 7)] for t in np.linspace(0, 1, 6)], 'peau', double=True, vers=(0, -1, 0))
def kepi9(v, haut=1., pen=-.10):   # le képi bleu nuit : le bandeau noir, les soutaches et la grenade d'argent, la visière vernie, la jugulaire
    def f():
        with G.at(0, .008, .062, rx=pen):
            A0 = np.linspace(0, 2*pi, F_(61, 29)); ov = lambda a, r, z, k=0.: (r*cos(a), .004+r*1.13*sin(a), z-k*max(0, -sin(a))); h = haut
            nappe([[ov(a, r, z) for a in A0] for r, z in ((.0905, -.014), (.0922, -.010), (.0922, .026), (.0915, .030))], 'bandeau', vers='dehors'); nappe([[ov(a, r, z*h, k) for a in A0] for r, z, k in ((.0912, .030, 0), (.0895, .058, .005), (.0885, .080, .012), (.0868, .0855, .014), (.080, .0865, .014), (.040, .0840, .013), (.001, .0830, .012))], 'kepi', vers='dehors')
            lisr([ov(a, .0925, .031) for a in A0], .0016, 'argentv', 5, 1); lisr([ov(a, .0885, .0835*h, .013) for a in A0], .0017, 'argentv', 5, 1); [lisr([ov(a+d, .0918, .032), ov(a+d, .0893, .080*h, .012)], .0013, 'argentv', 5, 2) for a in (0, pi, pi/2) for d in (-.03, .03)]
            y = -.1015; boule(0, y-.001, .0430, .0098, 'argentv', (1, .35, 1), 14, 8); [lisr([(s*.0035, y-.001, .050), (s*.0075, y-.002, .060), (s*.0055+.002*k*s, y, .067+.003*k)], [.0024, .0022, .0006], 'argentv', 5, 3) for s in S2 for k in (0, 1)]; lisr([(0, y-.001, .050), (0, y-.0025, .062), (0, y, .072)], [.0028, .0026, .0006], 'argentv', 5, 3)
            vi = lambda a, t: ((.0905+.002*t)*cos(a), .004+(.1020+(.012+.034*t)*max(0, -sin(a))**.8)*sin(a), -.010-.022*t*max(0, -sin(a))**1.1); AV = np.linspace(-pi+.30, -.30, F_(27, 13)); nappe([[vi(a, t) for a in AV] for t in np.linspace(0, 1, F_(7, 4))], 'verni', double=True, vers=(0, 0, 1)); lisr([vi(a, 1.) for a in AV], .0018, 'verni', 5, 1); lisr([ov(a, .0945, -.004) for a in np.linspace(-pi+.18, -.18, F_(23, 11))], .0022, 'argentv', 5, 1); [boule(*ov(-pi/2+q*1.36, .0950, -.003), .0045, 'argentv', nu=8, nv=5) for q in S2]
    _teteobj(v, f)
GEND = dict(chem=('#a9c4e4', .82, 0, 1, 0), nuit9=('#18203c', .8, 0, 1, 0), kepi=('#1d2748', .8, 0, 1, 0), bandeau=('#0d0f18', .85, 0, 1, 0), verni=('#0b0b0e', .12, 0, 0, 0), argentv=('#cfd3da', .28, .6, 0, 0), cuirn=('#15151a', .32, 0, 0, 0), nacre9=('#eef0f2', .3, 0, 0, 0), rouge9=('#b81f2c', .7, 0, 1, 0), monture=('#6a5a48', .3, .3, 0, 0))
def _gendarme(o, ch, cheveu, peau9='#e8b996', plus=None, tete=None, grade=1):   # la vareuse bleu nuit à boutons d'argent, la chemise bleu ciel, la cravate noire, le ceinturon, le pantalon bleu à bande noire
    _mats9('#1b2543', '#3a5a94', cheveu, peau=(peau9, .55, 0, 0, 1), sourcil=(cheveu, .7, 0, 0, 0), soulier=('#101014', .22, 0, 0, 0), **GEND); v = ho_(**o); ep = .188; cou(v); b = tronch('chem', False, ep, 1.06, .30, zbas=.80, hanche=1.0, pau=.004); G.objet('buste'); chem9(b, 'chem', 'noirv')
    veste9(b, 'ton', .775, lambda z: -.012+.36*max(0, z-1.190)-.18*max(0, z-1.35), .0115, (1.225, .040))
    boutons9(b, (1.195, 1.125, .975, .905), 'argentv', .012, .0165, .0078)
    with os_('buste', wT):
        for q in S2:
            pochev(b, q*.088, 1.275, 'ton', 'argentv', .034, .058, .0125); G.objet('buste')
            nappe([[surf(b, q*(.070+.014*u), 1.372-.026*w-.008*u, .0225) for u in np.linspace(-1, 1, 4)] for w in (0, 1)], 'nuit9', double=True, vers=(0, -1, 0)); boule(*surf(b, q*.070, 1.359, .0250), .0052, 'argentv', (1, .45, 1), 9, 6)
            nappe([[(q*(.092+.088*t), .004+w*.020, 1.455-.062*t**1.3-.004*w*w) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'nuit9', double=True, vers=(0, 0, 1)); [lisr([(q*(.100+.010*k), -.016, 1.456-.055*((.008+.010*k)/.088)**1.3), (q*(.106+.010*k), .004, 1.4590-.055*((.014+.010*k)/.088)**1.3), (q*(.100+.010*k), .024, 1.456-.055*((.008+.010*k)/.088)**1.3)], .0022, 'argentv', 5, 3) for k in range(grade)]
        _ceint(b, 1.050, .046, 'cuirn', .0165, 'argentv')
        p = _tour(b, -.45, 1.0, .030)   # l'étui du pistolet, à gauche
        with G.at(p[0]+.004, p[1], .985, rz=-.45+pi/2): bx(-.032, .032, -.018, .018, -.075, .030, 'cuirn', .009); bx(-.034, .034, -.022, -.010, -.010, .034, 'cuirn', .006); boule(0, -.024, -.002, .005, 'argentv', nu=8, nv=5)
    for q in S2:
        manche9(q, ep, 'ton', .822, .034, 1.10, pau=.004, bord='nuit9'); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): [boule(q*ep+q*.0420, -.010+.022*(k-.5), .852, .0066, 'argentv', (.4, 1, 1), 8, 5) for k in (0, 1)]
        if q > 0:
            with os_('bras1'): nappe([[(ep+.0525*cos(a), .002+.0525*sin(a), 1.262+.024*w) for a in np.linspace(-.42, .42, 7)] for w in (-1, 0, 1)], 'nuit9', double=True, vers=(1, 0, 0)); boule(ep+.0545, .002, 1.262, .0105, 'argentv', (.25, 1, 1.1), 10, 6); boule(ep+.0545, .002, 1.276, .0060, 'rouge9', (.25, .8, 1.4), 8, 5)
    jambes9('ton2', .084, .95, fin=.058); pied9(.084, 'lacets', 'soulier')
    for q in S2:   # la bande noire du pantalon
        b_ = 0 if q < 0 else 1; f = lambda z: float(np.interp(z, (.06, .30, .45, .62, .87), (.0585, .0570, .0570, .0625, .0790)))+.0042
        for o_, z0, z1 in (('tibia', .065, .455), ('cuisse', .445, .80)):
            with os_('%s%d' % (o_, b_)): nappe([[(q*(.084+(f(z))*cos(a)), .003+f(z)*sin(a), z) for a in (-.17, 0, .17)] for z in np.linspace(z0, z1, F_(9, 5))], 'bandeau', double=True, vers=(q, 0, 0))
    G.objet('buste'); tete(v) if tete else court9(v, haut=.048); plus and _teteobj(v, plus); return v, ep, b
def gend1(): v, ep, b = _gendarme(dict(m=1.04, menton=1.22, joue=1.0, nez=1.02, sourire=1.35), 0, '#3b2618', grade=2); kepi9(v); return os_de(v, ep)
def gend2(): v, ep, b = _gendarme(dict(m=1.12, menton=1.32, joue=.92, nez=1.14, nezl=1.00, levre=.80, sourire=.95, sourcil=1.7, oeil=1.0), 0, '#17120f', '#dba67e', grade=3); kepi9(v, 1.04); return os_de(v, ep)
def gend3(): v, ep, b = _gendarme(dict(m=.98, menton=1.08, joue=1.12, nez=.94, nezl=1.12, levre=1.0, sourire=1.55, oeil=1.10, ouv=.64), 0, '#a06a34', '#efc4a4', grade=1); kepi9(v, .96, -.14); return os_de(v, ep)
def gend4(): v, ep, b = _gendarme(dict(m=1.14, menton=1.18, joue=1.10, nez=1.18, nezl=1.16, levre=.82, sourire=1.2, sourcil=1.75, age=.35), 0, '#4a2f1c', '#e4b18c', lambda: mous9(1.15), grade=3); kepi9(v); return os_de(v, ep)
def gend5(): v, ep, b = _gendarme(dict(m=1.06, menton=1.26, joue=.98, nez=.98, nezl=1.36, levre=1.14, sourire=1.4, sourcil=1.3, ouv=.62), 0, '#15100d', '#86573a', None, _ras, 2); kepi9(v, 1., -.08); return os_de(v, ep)
CHEF = dict(m=1.16, menton=1.12, joue=1.22, nez=1.20, nezl=1.22, busque=.2, levre=.82, sourire=1.35, sourcil=1.75, arc=.6, age=.75, ouv=.52, oeil=1.0)
def _tchef(v): couronne9(v); lun9(v, 'monture', (.0245, .0195)); _teteobj(v, lambda: mous9(1.2))
def chefposte(): v, ep, b = _gendarme(CHEF, 0, '#6a5e54', '#eab894', None, _tchef, 4); return os_de(v, ep)
def chefvac():   # en vacances : le tee-shirt kaki, le short beige, les baskets blanches ; le caméscope au poing
    _mats9('#6b7a3a', '#d8c49a', '#6a5e54', peau=('#eab894', .55, 0, 0, 1), sourcil=('#6a5e54', .7, 0, 0, 0), noirp=('#1c1c20', .4, .2, 0, 0), verre9=('#3a5a90', .08, .3, 0, 0), voyant=('#ff2a20', .3, 0, 0, 0), **GEND); v = ho_(**CHEF); ep = .190; cou(v); b = tronch('ton', False, ep, 1.10, .8, zbas=.93, hanche=1.14); encol9(b, 'ton')
    for q in S2: bras9(q, ep, 'ton', 1.165, 1.16, homme=True); (poing_ if q < 0 else main_)(q, ep)
    short9('ton2', .084); jambenue9('peau', .084, .66, 1.12); pied9(.084); p = tenu_(-1, ep, 0, .704); G.objet('main0')
    with os_('avant0'), G.at(p[0]-.030, p[1]-.02, p[2]-.03): bx(-.030, .030, -.120, .075, -.048, .040, 'noirp', .010); bx(-.033, -.026, -.080, .040, -.030, .024, 'argentv', .003); tube([(0, -.115, 0), (0, -.165, 0)], .027, 'noirp', 18); boule(0, -.166, 0, .0235, 'verre9', (1, .22, 1), 14, 8); tube([(0, .070, .034), (0, .110, .038)], .016, 'noirp', 12); boule(.020, -.112, .034, .0050, 'voyant', nu=8, nv=5)
    G.objet('buste'); _tchef(v); return os_de(v, ep)
def _barman(o, tete, cheveu, peau9, ton='#efe8d2', tab='#4a4636', pap=True, clair='#b8a88a'):   # la chemise aux manches retroussées, le nœud papillon, le grand tablier noué, le torchon
    _mats9(ton, '#26262c', cheveu, peau=(peau9, .55, 0, 0, 1), sourcil=(cheveu, .7, 0, 0, 0), tabl=(tab, .85, 0, 1, 4), tabl2=(clair, .8, 0, 1, 0), **GEND); v = ho_(**o); ep = .188; cou(v); b = tronch('ton', False, ep, 1.06, .35 if o.get('joue', 1) > 1.05 else 0, zbas=.99, hanche=.78); G.objet('buste'); chem9(b, 'ton', None, False)
    if pap:
        with os_('buste'): _noeud9('noirv')
    for q in S2:
        manche9(q, ep, 'ton', 1.02, .040, 1.12); _avant(q, ep); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): nappe([[(q*ep+(r)*cos(a), .003+r*sin(a), z) for a in np.linspace(0, 2*pi, F_(29, 15))] for z, r in ((1.040, .044), (1.036, .0500), (1.000, .0500), (.994, .0440))], 'ton', double=True, vers='dehors')
    jambes9('noirv', .084, 1.0, fin=.058); pied9(.084, 'lacets', 'soulier'); G.objet('buste')
    with os_('buste', wT): nappe([[surf(b, x*(.050+.055*sm((1.30-z)/.20)), z, .0058) for x in np.linspace(-1, 1, F_(13, 7))] for z in np.linspace(1.045, 1.315, F_(12, 6))], 'tabl', double=True, vers=(0, -1, 0)); [lisr([surf(b, q*.050, 1.312, .006), surf(b, q*.058, 1.375, .006), (q*.062, -.020, 1.440), (q*.050, .055, 1.435)], .0048, 'tabl', 5, 5) for q in S2]
    n = F_(60, 28); f = lambda a, t, d=0.: ((.150+.022*t+d+.005*t*sin(a*9))*cos(a), (.122+.030*t+d+.005*t*sin(a*9))*sin(a)+.006, 1.050-.56*t); As = np.linspace(-pi*1.14, pi*.14, n)
    with os_('bassin', wB): nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(16, 8))], 'tabl', double=True, vers='dehors'); lisr([f(a, .006, .005) for a in np.linspace(0, 2*pi, F_(41, 21))], .0068, 'tabl2', 5, 1); [lisr([(q*.008, .134, 1.040), (q*.032, .154, 1.0), (q*.036, .160, .88)], .0055, 'tabl2', 5, 4) for q in S2]; nappe([[f(-pi/2-.55+.26*u, .10+.26*t, .006+.004*sin(u*6)) for u in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 6)], 'blancv', double=True, vers=(0, -1, 0))
    G.objet('buste'); tete(v); return v, ep
def barman1(): v, ep = _barman(dict(m=1.08, menton=1.12, joue=1.0, nez=1.14, sourire=1.35, age=.55), lambda v: (court9(v, .008), lun9(v, 'monture', (.0245, .0190))), '#5c5852', '#e8b996'); return os_de(v, ep)
def barman2(): v, ep = _barman(dict(m=1.10, menton=1.16, joue=1.08, nez=1.10, nezl=1.12, sourire=1.6, sourcil=1.7), lambda v: (court9(v), _teteobj(v, lambda: mous9(1.))), '#1a120e', '#d8a27a'); return os_de(v, ep)
def barman3(): v, ep = _barman(dict(m=1.0, menton=1.18, joue=.98, nez=1.04, nezl=1.18, levre=1.08, sourire=1.7, ouv=.64), lambda v: _teteobj(v, lambda: None) or frise9(v, .012, 260, 0, -.1, .0078), '#120d0b', '#b07a52'); return os_de(v, ep)
def barmanss(): v, ep = _barman(dict(CHEF, sourire=1.8), _tchef, '#6a5e54', '#eab894', '#f6f4ee', '#1b2a4a', False, '#22345c'); return os_de(v, ep)
def manu():   # le DJ : la banane brune, le polo crème, le pantalon beige, le casque autour du cou
    _mats9('#e8e2d6', '#c8b48a', '#24170f', peau=('#e6b48e', .55, 0, 0, 1), sourcil=('#24170f', .7, 0, 0, 0), noirp=('#18181c', .45, .1, 0, 0), mousse9=('#2a2a30', .9, 0, 1, 0), brun9=('#5a3a24', .8, 0, 1, 0), **GEND); v = ho_(m=1.04, menton=1.18, joue=1.02, nez=1.04, levre=.98, sourire=1.6, oeil=1.08); ep = .186; cou(v); b = tronch('ton', False, ep, 1.03, zbas=.99, hanche=.78); col9('ton', True); patte9(b, 'ton', 1.26, 1.36, .012); boutons9(b, (1.285, 1.325), 'nacre9', 0, .0052, .0044)
    with os_('buste', wT): [lisr([surf(b, x, z, .0010) for x in np.linspace(-.150, .150, F_(23, 11)) if abs(x) < .150-.4*max(0, z-1.25)], .0024, 'brun9', 5, 1) for z in (1.190, 1.176)]
    for q in S2: bras9(q, ep, 'ton', 1.175, 1.12, bord='brun9', homme=True); main_(q, ep)
    jambes9('ton2', .083, 1.0, fin=.060); pied9(.083, 'mocassin', 'soulier'); G.objet('buste'); ceintu_(b, 'cuirb', 'laiton')
    with os_('buste'):   # le casque
        lisr([(q_*1., y, z) for q_, y, z in ((-.082, -.050, 1.430), (-.092, .020, 1.445), (-.060, .085, 1.462), (0, .108, 1.468), (.060, .085, 1.462), (.092, .020, 1.445), (.082, -.050, 1.430))], .0070, 'noirp', 7, 5)
        for q in S2:
            with G.at(q*.072, -.074, 1.415, rz=q*.5, rx=.35): tube([(0, .018, 0), (0, -.014, 0)], [.034, .034], 'noirp', 18); boule(0, -.014, 0, .030, 'argentv', (1, .20, 1), 16, 8); tube([(.030*cos(a), .020, .030*sin(a)) for a in np.linspace(0, 2*pi, F_(21, 11))], .010, 'mousse9', 7)
    court9(v, 0, 0, gonfle=.022, vers=.5); return os_de(v, ep)
def _eboueur(o, tete, cheveu, peau9):   # la veste et le pantalon verts de la Propreté de Paris, les bandes claires, les gros gants, les bottes
    _mats9('#1f7a3a', '#1f7a3a', cheveu, peau=(peau9, .55, 0, 0, 1), sourcil=(cheveu, .7, 0, 0, 0), bande9=('#e8ecd8', .35, 0, 0, 0), gants9=('#c89a4a', .8, 0, 1, 0), botte9=('#17181a', .4, 0, 0, 0), bonnet9=('#2a5ab0', .9, 0, 1, 0), bonnet92=('#3a6cc4', .9, 0, 1, 0), **GEND); v = ho_(**o); ep = .192; cou(v); b = tronch('blancv', False, ep, 1.08, zbas=.86, hanche=1.05); encol9(b, 'blancv'); G.objet('buste'); veste9(b, 'ton', .845, lambda z: -.012+.36*max(0, z-1.24), .0135, None); col9('ton', True); patte9(b, 'ton', .86, 1.28, .014, .0165); boutons9(b, (.92, 1.01, 1.10, 1.19), 'nacre9', 0, .0195, .0060)
    with os_('buste', wT):
        for z in (1.145, .925): nappe([[(lambda p: (p[0], p[1], w))(_tour(b, a, w, .0215)) for a in np.linspace(0, 2*pi, F_(49, 25))] for w in (z, z+.030)], 'bande9', double=True, vers='dehors')
        [pochev(b, q*.086, 1.290, 'ton', 'nacre9', .036, .056, .0150) for q in S2]
    for q in S2:
        manche9(q, ep, 'ton', .835, .038, 1.22); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): nappe([[(q*ep+.0490*cos(a), .003+.0490*sin(a), w) for a in np.linspace(0, 2*pi, F_(29, 15))] for w in (.930, .958)], 'bande9', double=True, vers='dehors')
    k0 = MAT['peau']; jambes9('ton2', .086, 1.08, fin=.070, bas=.17); G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; x = q*.086
        with os_('tibia%d' % b_): nappe([[(x+.0665*cos(a), .004+.0665*sin(a), w) for a in np.linspace(0, 2*pi, F_(33, 17))] for w in (.255, .285)], 'bande9', double=True, vers='dehors'); nappe([[(x+(r)*cos(a), .010+r*sin(a), z) for a in np.linspace(0, 2*pi, F_(33, 17))] for z, r in ((.235, .060), (.232, .0655), (.12, .056), (.06, .052))], 'botte9', double=True, vers='dehors')
    pied9(.086, 'mocassin', 'botte9'); G.objet('buste'); tete(v); return os_de(v, ep)
def ebou1(): return _eboueur(dict(m=1.08, menton=1.18, joue=.98, nez=1.14, nezl=1.10, levre=1.02, sourire=1.6, age=.45, sourcil=1.6), lambda v: court9(v, .008, vers=-.3), '#4a4440', '#b98058')
def _bonnet9(m='bonnet9', m2='bonnet92'):
    with G.at(0, .012, .040, rx=-.10): A0 = np.linspace(0, 2*pi, F_(73, 31)); nappe([[((r+.0014*cos(a*36)*(z < .09))*cos(a), (r*1.14+.0014*cos(a*36)*(z < .09))*sin(a), z) for a in A0] for r, z in ((.0930, .016), (.0935, .045), (.0890, .074), (.074, .100), (.046, .117), (.002, .123))], m, vers='dehors'); nappe([[((r+.0022*cos(a*30))*cos(a), (r*1.13+.0022*cos(a*30))*sin(a), z) for a in A0] for r, z in ((.0900, .004), (.0985, .008), (.1000, .034), (.0945, .040))], m2, double=True, vers='dehors')
def ebou2(): return _eboueur(dict(m=.98, menton=1.12, joue=1.08, nez=1.0, nezl=1.06, sourire=1.75, oeil=1.10, ouv=.64), lambda v: (couronne9(v), _teteobj(v, _bonnet9)), '#8a5a30', '#f0c6a6')
def profjudo():   # le professeur de judo : les cheveux gris en brosse, le kimono blanc, la ceinture noire, les pieds nus
    _mats9('#f6f4ee', '#f4f2ea', '#8f8b86', peau=('#e2b08a', .55, 0, 0, 1), sourcil=('#6a625c', .7, 0, 0, 0), kimono=('#f6f4ee', .92, 0, 1, 3), noire9=('#141416', .75, 0, 1, 0)); v = ho_(m=1.12, menton=1.28, joue=.98, nez=1.08, sourire=1.2, age=.5); ep = .192; cou(v); b = tronch('peau', False, ep, 1.08, zbas=.95, hanche=.95); veste9(b, 'kimono', .82, lambda z: .002+.30*max(0, z-1.22), .0150, None)
    with os_('buste', wT):
        for q in S2: nappe([[surf(b, (q*(.064*t)-q*.044*(1-t))+u*.019, 1.03+.385*t, .0185+(.004 if q > 0 else 0)+.004*(1-u*u)) for u in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, F_(15, 8))], 'blancv', double=True, vers=(0, -1, 0))
        nappe([[(lambda p: (p[0], p[1], 1.045+.022*w))(_tour(b, a, 1.045, .0225)) for a in np.linspace(0, 2*pi, F_(49, 25))] for w in (-1, 0, 1)], 'noire9', double=True, vers='dehors'); boule(*surf(b, 0, 1.045, .030), .018, 'noire9', (1.25, .7, .9), 10, 7); [nappe([[(q*(.012+.040*t)+w*.018, -.140-.020*sin(t*2)-.014*t, 1.040-.200*t) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'noire9', double=True) for q in S2]
    for q in S2: manche9(q, ep, 'kimono', .885, .046, 1.42); _avant(q, ep); main_(q, ep)
    jambenue9('peau', .086, .20, .8); jambes9('ton2', .086, 1.12, fin=.076, bas=.13); G.objet('jambes'); pied9(.086, 'mocassin', 'peau'); G.objet('buste'); court9(v, .006, .006, vers=0); return os_de(v, ep)
def mamancaserne():   # la maman en peignoir rose, les boucles brunes, les chaussons
    _mats9('#d23c6c', '#d23c6c', '#1e1410', peau=('#eebd9a', .55, 0, 0, 1), sourcil=('#2a1c16', .7, 0, 0, 0), rose92=('#f2a8c0', .9, 0, 1, 3), levre=('#b8434e', .45, 0, 0, 1)); v = visage(dict(F9, sourcil=.9, m=1.0, menton=1.02, joue=1.04, nez=.94, levre=1.12, sourire=1.4)); ep = .166; cou(v); b = tronc9('peau', True, ep, 1.02, zbas=.95); G.objet('buste'); veste9(b, 'ton', 1.0, lambda z: .002+.26*max(0, z-1.20), .0150, None); pan9('ton', 1.06, .40, .146, .205, amp=.006)
    with os_('buste', wT):
        for q in S2: nappe([[surf(b, (q*(.060*t)-q*.040*(1-t))+u*.021, 1.03+.385*t, .0185+(.004 if q > 0 else 0)+.005*(1-u*u)) for u in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, F_(15, 8))], 'rose92', double=True, vers=(0, -1, 0))
        nappe([[(lambda p: (p[0], p[1], 1.045+.022*w))(_tour(b, a, 1.045, .0235)) for a in np.linspace(0, 2*pi, F_(49, 25))] for w in (-1, 0, 1)], 'rose92', double=True, vers='dehors'); boule(*surf(b, .03, 1.045, .031), .017, 'rose92', (1.25, .7, .9), 10, 7); [nappe([[(.03+q*(.010+.030*t)+w*.015, -.142-.020*sin(t*2)-.022*t, 1.040-.26*t) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'rose92', double=True) for q in S2]
    for q in S2: manche9(q, ep, 'ton', .865, .046, 1.30, bord='rose92'); main_(q, ep)
    jambenue9('peau', .072, .62); pied9(.072, 'mocassin', 'rose92'); G.objet('buste'); frise9(v, .036, 250, -.004, -.34, .0088); boucles_o9(v) if 0 else None; return os_de(v, ep)
def promeneur():   # le monsieur au chien : la casquette de tweed, les cheveux gris, le gilet de laine
    _mats9('#2f5fae', '#4a4640', '#b8b4ac', peau=('#eab894', .55, 0, 0, 1), sourcil=('#8a8680', .7, 0, 0, 0), tweed=('#5a5248', .92, 0, 1, 3), laine9=('#7a3a34', .9, 0, 1, 3), **GEND); v = ho_(m=1.08, menton=1.06, joue=1.14, nez=1.22, nezl=1.18, levre=.84, sourire=1.5, age=.9, ouv=.5); ep = .182; cou(v); b = tronch('chem', False, ep, 1.06, .6, zbas=.99, hanche=.78); G.objet('buste'); chem9(b, 'chem'); veste9(b, 'laine9', .88, lambda z: -.010+.34*max(0, z-1.10)-.14*max(0, z-1.34), .0125, None); boutons9(b, (1.09, 1.01, .93), 'nacre9', .010, .0180, .0066); [pochev(b, q*.082, 1.02, 'laine9', None, .036, .060, .0135) for q in S2]
    for q in S2: manche9(q, ep, 'laine9', .835, .035, 1.14); main_(q, ep)
    jambes9('ton2', .083, 1.02, fin=.060); pied9(.083, 'lacets', 'soulier'); G.objet('buste'); couronne9(v); _teteobj(v, lambda: mous9(1.05))
    def cq():
        with G.at(0, .006, .058, rx=-.06): A0 = np.linspace(0, 2*pi, F_(61, 29)); nappe([[(r*cos(a), .004+r*1.13*sin(a)-dy, z+.012*max(0, sin(a))*k) for a in A0] for r, z, dy, k in ((.0885, -.012, 0, 0), (.0920, .004, 0, .2), (.1010, .024, .006, .8), (.0990, .042, .012, 1), (.080, .058, .014, 1), (.040, .066, .012, 1), (.001, .068, .010, 1))], 'tweed', vers='dehors'); vi = lambda a, t: ((.0890+.002*t)*cos(a), .004+(.1000+.036*t*max(0, -sin(a)))*sin(a), -.006-.016*t*max(0, -sin(a))); nappe([[vi(a, t) for a in np.linspace(-pi+.2, -.2, F_(27, 13))] for t in np.linspace(0, 1, 5)], 'tweed', double=True, vers=(0, 0, 1)); boule(0, -.008, .067, .008, 'tweed', (1, 1, .5), 9, 6)
    _teteobj(v, cq); return os_de(v, ep)
def docteur():   # le docteur en imperméable : le crâne nu, le bouc gris, la chemise et la cravate
    _mats9('#c9b07a', '#4e4036', '#9a948c', peau=('#e6b592', .55, 0, 0, 1), sourcil=('#8a8680', .7, 0, 0, 0), **GEND); v = ho_(m=1.10, menton=1.24, joue=.98, nez=1.12, levre=.82, sourire=.8, age=.9, sourcil=1.5); ep = .186; cou(v); b = tronch('blancv', False, ep, 1.04, zbas=.99, hanche=.78); G.objet('buste'); chem9(b, 'blancv', 'laine9' if 0 else 'noirv'); veste9(b, 'ton', 1.0, lambda z: .022+.34*max(0, z-1.13), .0160, (1.20, .052)); pan9('ton', 1.06, .52, .152, .200, .30, amp=.004); boutons9(b, (1.13,), 'soulier', .040, .0215, .0085); boutons9(b, (1.13,), 'soulier', -.040, .0215, .0085)
    with os_('buste', wT): [nappe([[(q*(.090+.095*t), .004+w*.022, 1.459-.064*t**1.3) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'ton', double=True, vers=(0, 0, 1)) for q in S2]; nappe([[(lambda p: (p[0], p[1], 1.030+.019*w))(_tour(b, a, 1.030, .0255)) for a in np.linspace(0, 2*pi, F_(49, 25))] for w in (-1, 0, 1)], 'ton', double=True, vers='dehors'); boule(*surf(b, .012, 1.030, .031), .017, 'soulier', (1.1, .3, 1.1), 10, 6)
    for q in S2: manche9(q, ep, 'ton', .825, .037, 1.24); main_(q, ep)
    jambes9('ton2', .084, 1.0, fin=.058); pied9(.084, 'lacets', 'soulier'); G.objet('buste'); couronne9(v); bouc9(v, .012); return os_de(v, ep)
def livreur9():   # le livreur : la salopette bleue, le tee-shirt blanc, la moustache brune
    _mats9('#f2f0ea', '#1f4e8c', '#2a1a12', peau=('#d9a882', .55, 0, 0, 1), sourcil=('#2a1a12', .7, 0, 0, 0), **GEND); v = ho_(m=1.10, menton=1.16, joue=1.08, nez=1.10, sourire=1.5); ep = .190; cou(v); b = tronch('ton', False, ep, 1.06, .5, zbas=.99, hanche=.78); encol9(b, 'ton')
    for q in S2: bras9(q, ep, 'ton', 1.165, 1.16, homme=True); main_(q, ep)
    jambes9('ton2', .084, 1.06, denim, fin=.062); pied9(.084, 'lacets', 'soulier'); G.objet('buste')
    with os_('buste', wT):
        nappe([[(lambda p: (p[0], p[1], z))(_tour(b, a, z, .0150 if z < 1 else .0100)) for a in np.linspace(0, 2*pi, F_(41, 21))] for z in (.975, 1.045, 1.085)], 'ton2', double=True, vers='dehors'); nappe([[surf(b, x*(.078+.040*sm((1.24-z)/.16)), z, .0074) for x in np.linspace(-1, 1, F_(13, 7))] for z in np.linspace(1.070, 1.300, F_(10, 6))], 'ton2', double=True, vers=(0, -1, 0)); pochev(b, 0, 1.225, 'ton2', 'argentv', .040, .065, .0090)
        for q in S2: lisr([surf(b, q*.066, 1.285, .010), surf(b, q*.072, 1.36, .008), (q*.078, -.012, 1.446), (q*.060, .070, 1.40), (q*.020, .108, 1.24), (0, .112, 1.10)], .0080, 'ton2', 6, 6); boule(*surf(b, q*.066, 1.288, .0170), .0088, 'argentv', (1, .5, 1), 10, 6)
    court9(v); _teteobj(v, lambda: mous9(1.1)); return os_de(v, ep)
# ——— la scène : les instruments, les chapeaux, puis les musiciens et les danseurs
SCENE = dict(bois9=('#7a3a1c', .22, 0, 0, 0), bois92=('#c98a3a', .22, 0, 0, 0), erable=('#c89a5a', .35, 0, 0, 0), touche=('#2a1a12', .5, 0, 0, 0), plaque9=('#f0ece0', .25, 0, 0, 0), chrome=('#c8ccd2', .18, .75, 0, 0), noirl=('#0c0c0f', .16, 0, 0, 0), sangle=('#1a1a1e', .5, 0, 0, 0), cuirn=('#141418', .32, 0, 0, 0), cuirm=('#6a3e20', .42, 0, 0, 0), acier9=('#c4c8ce', .28, .6, 0, 0), micro9=('#8a8c92', .4, .5, 0, 0), or9=('#d8a83a', .24, .7, 0, 0), verref=('#101014', .08, 0, 0, 0), monture=('#121214', .25, 0, 0, 0), baguette=('#d8b47c', .5, 0, 0, 0), nacre9=('#eef0f2', .3, 0, 0, 0), argentv=('#cfd3da', .28, .6, 0, 0))
def guitare_(forme='s', m='noirl', bas=False, pg='plaque9'):   # la guitare (ou la basse) électrique, sa sangle ; portée sur le ventre, le manche vers la gauche
    G.objet('buste'); al = math.radians(24); U = A_((cos(al), 0, sin(al))); W = A_((-sin(al), 0, cos(al))); N = A_((0, -1., 0)); C0 = A_((-.075, -.148, 1.010)); T = lambda u, w, d: C0+u*U+w*W+d*N+A_((0, .16*max(0, u-.10)*.18, 0)); LM = .70 if bas else .56
    PF = {'s': [(-.170, .0), (-.160, .075), (-.110, .112), (-.045, .092), (.010, .082), (.075, .108), (.150, .118), (.168, .100), (.120, .062), (.100, .028), (.108, -.020), (.140, -.060), (.150, -.092), (.110, -.108), (.050, -.096), (.0, -.086), (-.050, -.098), (-.115, -.112), (-.160, -.070)], 'l': [(-.180, 0), (-.165, .080), (-.105, .118), (-.035, .090), (.020, .072), (.075, .092), (.120, .078), (.132, .034), (.116, .005), (.120, -.030), (.150, -.058), (.140, -.088), (.090, -.102), (.030, -.080), (-.035, -.092), (-.105, -.118), (-.165, -.080)], 'v': [(-.05, .0), (-.200, .150), (-.170, .175), (.02, .085), (.105, .045), (.105, -.045), (.02, -.085), (-.170, -.175), (-.200, -.150)]}[forme]
    if forme == 'v': E = [tuple(A_(PF[i])*(1-t)+A_(PF[(i+1) % len(PF)])*t) for i in range(len(PF)) for t in np.linspace(0, 1, 4)[:-1]]
    else: E = [tuple(p[:2]) for p in courbe([(a, b, 0) for a, b in PF+PF[:1]], F_(5, 3))][:-1]
    E = E+E[:1]; c0 = A_((-.02, 0)); an = lambda k, d: [T(*(c0+(A_(p)-c0)*k), d) for p in E]
    with os_('buste'):
        nappe([an(k, d) for k, d in ((.01, .021), (.5, .0212), (.90, .0205), (.975, .017), (1, .010), (1, -.010), (.975, -.017), (.9, -.0205), (.01, -.021))], m, double=True); 
        if pg and forme != 'v': nappe([[T(*(A_((.02, -.018))+(A_(p)-A_((.02, -.018)))*k*A_((.62, .60))), .0225+.0005*(1-k)) for p in E] for k in (.01, .5, 1)], pg, double=True, vers=(0, -1, 0))
        def pav(u0, u1, w0, w1, d0, d1, mt):   # un pavé dans le repère de la guitare
            c = lambda u, w, d: T(u, w, d); [nappe([[c(*p) for p in l] for l in f], mt, double=True) for f in ([[(u0, w0, d1), (u1, w0, d1)], [(u0, w1, d1), (u1, w1, d1)]], [[(u0, w0, d0), (u0, w0, d1)], [(u0, w1, d0), (u0, w1, d1)]], [[(u1, w0, d0), (u1, w0, d1)], [(u1, w1, d0), (u1, w1, d1)]], [[(u0, w0, d0), (u1, w0, d0)], [(u0, w0, d1), (u1, w0, d1)]], [[(u0, w1, d0), (u1, w1, d0)], [(u0, w1, d1), (u1, w1, d1)]])]
        for u in ((-.06, .035) if forme != 's' else (-.055, -.008, .040)): pav(u-.010, u+.010, -.033, .033, .022, .029, 'chrome' if forme == 'l' else 'cuirn')
        pav(-.118, -.098, -.034, .034, .022, .031, 'chrome'); [boule(*T(-.075-.030*k, -.070-.004*k, .026), .0075, 'or9' if forme == 'l' else 'noirl', (1, .7, 1), 9, 6) for k in range(F_(3, 2))]
        nappe([[T(u, .0225*cos(a), .026-.024*sin(a)*(1 if sin(a) > 0 else .15)) for a in np.linspace(0, 2*pi, 11)] for u in np.linspace(.085, LM, F_(9, 5))], 'erable', double=True); nappe([[T(u, w, .0325) for w in (-.0225, 0, .0225)] for u in np.linspace(.06, LM, F_(9, 5))], 'touche', double=True, vers=(0, -1, 0))
        if not FOU: [lisr([T(u, -.022, .0332), T(u, .022, .0332)], .0010, 'chrome', 4, 1) for u in [LM-.62*(1-2**(-k/12))*(1.15 if bas else 1) for k in range(1, 15)]]; [boule(*T(LM-.62*(1-2**(-k/12))+.014, 0, .0330), .0036, 'plaque9', (1, .3, 1), 7, 4) for k in (3, 5, 7, 9)]
        H = [(LM, .020), (LM+.050, .046), (LM+.150, .040), (LM+.165, .010), (LM+.120, -.016), (LM, -.020)]; nappe([[T(*(A_((LM+.07, .012))+(A_(p)-A_((LM+.07, .012)))*k), .016+.0*k) for p in H+H[:1]] for k in (.01, 1)], m if forme == 's' else 'noirl', double=True); nappe([[T(*p, d) for p in H+H[:1]] for d in (.016, .004)], 'erable', double=True)
        for k in range(4 if bas else 6): u = LM+.024+.021*k*(1.35 if bas else 1); p, q_ = T(u, .046-.002*k, .010), T(u, .066-.002*k, .010); tube([p, q_], .0030, 'chrome', 6); boule(*q_, .0075, 'chrome', (1, .5, 1), 8, 5)
        [tube([T(-.108, w, .0325), T(LM+.02, w*.8, .0355)], .0011 if bas else .0008, 'chrome', 4) for w in np.linspace(-.0165, .0165, 4 if bas else F_(6, 3))]
        P = [T(.150, .110, .0) if forme != 'v' else T(.09, .04, 0), (.110, -.120, 1.300), (.092, -.030, 1.452), (.060, .070, 1.432), (-.020, .122, 1.280), (-.120, .110, 1.100), (-.175, .0, .985), T(-.175, 0, 0)]; O = courbe([tuple(p) for p in P], 6); O = [A_(p) for p in O]
        nappe([[p+w*.020*(lambda t, r: np.cross(t, r)/(np.linalg.norm(np.cross(t, r))+1e-9))(O[min(i+1, len(O)-1)]-O[max(i-1, 0)], A_((p[0], p[1], .0))+1e-6) for w in (-1, 0, 1)] for i, p in enumerate(O)], 'sangle', double=True)
def baguettes_(ep):
    for q in S2:
        p = tenu_(q, ep); G.objet('main%d' % (q > 0))
        with os_('avant%d' % (q > 0)): lisr([p+A_((0, .055, .075)), p+A_((0, -.17, -.232))], [.0062, .0046], 'baguette', 7, 2); boule(*(p+A_((0, -.173, -.236))), .0068, 'baguette', nu=8, nv=6)   # (dans le prolongement de l'avant-bras)
def micro_(q, ep, fil=True):
    p = tenu_(q, ep); G.objet('main%d' % (q > 0))
    with os_('avant%d' % (q > 0)): lisr([p+A_((0, .070, 0)), p+A_((0, -.075, 0))], [.0110, .0150], 'noirl', 10, 2); boule(p[0], p[1]-.098, p[2], .0255, 'micro9', (1, 1.1, 1), 14, 10); lisr([p+A_((0, -.076, 0)), p+A_((0, -.082, 0))], .0175, 'chrome', 12, 1)
def kasq9(m, vis='verni', bandeau=None, badge='argentv', haut=.050, l=1.10, mou=0.):   # la casquette plate à visière
    def f():
        with G.at(0, .008, .056, rx=-.08):
            A0 = np.linspace(0, 2*pi, F_(61, 29)); ov = lambda a, r, z: (r*cos(a), .004+r*1.13*sin(a), z+.55*(max(0, -sin(a))**1.5)*.020*(z > .03)-mou*max(0, sin(a+.7))*(z > .03)*.02)
            nappe([[ov(a, r, z) for a in A0] for r, z in ((.0905, -.012), (.0925, -.006), (.0925, .026), (.0905, .030))], bandeau or m, vers='dehors'); nappe([[ov(a, r, z) for a in A0] for r, z in ((.0905, .028), (.0905*l, .028+haut*.55), (.0925*l, .028+haut*.80), (.0890*l, .028+haut), (.060, .034+haut), (.001, .036+haut))], m, vers='dehors'); lisr([ov(a, .0925*l, .028+haut*.80) for a in A0], .0024, m, 5, 1)
            vi = lambda a, t: ((.0905+.002*t)*cos(a), .004+(.1020+(.013+.036*t)*max(0, -sin(a))**.8)*sin(a), -.007-.022*t*max(0, -sin(a))**1.1); AV = np.linspace(-pi+.30, -.30, F_(27, 13)); nappe([[vi(a, t) for a in AV] for t in np.linspace(0, 1, 6)], vis, double=True, vers=(0, 0, 1)); lisr([vi(a, 1.) for a in AV], .0018, vis, 5, 1)
            if badge: boule(0, -.1080, .036+haut*.25, .0135, badge, (1, .3, 1.25), 12, 8); lisr([ov(a, .0950, -.002) for a in np.linspace(-pi+.2, -.2, F_(23, 11))], .0022, badge, 5, 1)
    return f
def feutre9(m='cuirn', ruban='sangle', bord=.075, haut=.105, releve=.030, creux=.022):   # le chapeau : le feutre noir, le chapeau de cow-boy
    def f():
        with G.at(0, .008, .060, rx=-.06):
            A0 = np.linspace(0, 2*pi, F_(73, 33)); ov = lambda a, r, z: (r*cos(a), .004+r*1.13*sin(a), z)
            nappe([[ov(a, r, z-cr*(math.exp(-(cos(a)/.45)**2))) for a in A0] for r, z, cr in ((.0925, .0, 0), (.0935, .020, 0), (.0890, haut*.70, .004), (.0810, haut*.95, .010), (.070, haut, .014), (.040, haut-.004, creux), (.001, haut-creux, 0))], m, vers='dehors')
            nappe([[ov(a, .0925+bord*t, .002+releve*t*t*(2.2*abs(cos(a))**2.4-.55*abs(sin(a)))) for a in A0] for t in np.linspace(0, 1, F_(7, 4))], m, double=True, vers=(0, 0, 1)); lisr([ov(a, .0925+bord, .002+releve*(2.2*abs(cos(a))**2.4-.55*abs(sin(a)))) for a in A0], .0026, m, 5, 1); nappe([[ov(a, .0955, z) for a in A0] for z in (.004, .024)], ruban, double=True, vers='dehors')
    return f
def chantier9():   # le casque de chantier blanc
    with G.at(0, .008, .050, rx=-.05):
        A0 = np.linspace(0, 2*pi, F_(61, 29)); nappe([[(r*cos(a), .004+r*1.14*sin(a), z+.004*(abs(cos(a)) < .16)*(z > .02)) for a in A0] for r, z in ((.0960, -.006), (.0980, .020), (.0950, .050), (.082, .078), (.055, .097), (.025, .105), (.001, .107))], 'nacre9', vers='dehors'); nappe([[((.096+.012*t)*cos(a), .004+(.109+(.012+.040*max(0, -sin(a))**1.5)*t)*sin(a), -.004-.008*t) for a in A0] for t in (0, .5, 1)], 'nacre9', double=True, vers=(0, 0, 1)); [lisr([(x, .004+.111*-cos(t)*.98, .010+.100*sin(t)) for t in np.linspace(.30, pi-.30, F_(17, 9))], [.001, .0045, .0045, .0045, .001], 'nacre9', 6, 1) for x in ()]; [lisr([(x, .004-.112*cos(t), .008+.1005*sin(t)*math.sqrt(1-(x/.098)**2)) for t in np.linspace(.42, pi-.42, 5)], [.001, .0045, .0050, .0045, .001], 'nacre9', 6, F_(6, 3)) for x in (-.022, 0, .022)]
def coiffe9():   # la grande coiffe de plumes, le bandeau de perles
    A0 = np.linspace(0, 2*pi, F_(49, 25)); nappe([[(.0935*cos(a), .012+.1075*sin(a), z-.10*0) for a in A0] for z in (.050, .092)], 'rougep', double=True, vers='dehors'); [boule(.0965*cos(a), .012+.1105*sin(a), .071, .0080, ('blancp', 'bleup', 'or9')[k % 3], (.8, .8, 1), 8, 5) for k, a in enumerate(np.linspace(-pi+.2, -.2, F_(17, 9)))]
    n = F_(27, 15)
    for k in range(n):
        t = -1+2*k/(n-1); a = t*1.95; b0 = A_((.092*sin(a), .010-.070*cos(a)+.03, .080)); d = A_((sin(a)*.95, .30+.15*abs(t), cos(a)*1.05+.10)); d /= np.linalg.norm(d); L = .235-.030*t*t; s = np.cross(d, (0, 1, 0)); s /= np.linalg.norm(s); f = lambda u, w, b0=b0, d=d, s=s, L=L: b0+d*(L*u)+s*(w*.0165*(sin(pi*min(1, .12+u*.93))**.55))+A_((0, .035*u*u-.004*(1-w*w), 0))
        nappe([[f(u, w) for w in (-1, 0, 1)] for u in np.linspace(0, .74, F_(6, 4))], 'blancp', double=True); nappe([[f(u, w) for w in (-1, 0, 1)] for u in np.linspace(.74, 1, 4)], 'brunp', double=True); boule(*(b0+d*.012+A_((0, -.008, 0))), .0110, 'rougep', (1, .7, 1), 8, 5)
    for q in S2: [lisr([(q*.094, .010, .060-.02*k), (q*.104, .0, -.02-.05*k), (q*.104, -.004, -.10-.05*k)], [.004, .010, .002], ('blancp', 'rougep')[k], 6, 4) for k in (0, 1)]
def cheveuxlongs9(v, l=.16, rec=0., ond=.012, vol=.0, n0=150, derriere=.0, r=.0086):   # les cheveux longs, la raie au milieu, bien coiffés autour du visage
    with dans_tete(v):
        c = Glaise((-.17, -.15, -.12-l), (.17, .20, .20), P_(.0030, .0046)); O = A_((0, .018, .030)); Ra = A_((.0850, .1015, .1015)); c.ell(tuple(O), tuple(Ra), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); ln = .080+rec-(Y+.078)*.85-1.3*np.clip(np.abs(X)-.030, 0, 1)*(Y < -.02); c.D = np.maximum(c.D, (ln-Z)*.7).astype('f4'); Rk = np.random.default_rng(7)
        for k in range(F_(n0, 90)):
            u = Rk.uniform(-1, 1); q = 1 if u > 0 else -1; f = abs(u); y0 = -.070+.150*Rk.random(); av = max(0, 1-(y0+.070)/.09); a1 = q*(1.02+.0*f)+(pi-1.35)*q*(y0+.070)/.150*f**.6; dr = lambda a, e, z: A_(((Ra[0]+e)*sin(a), O[1]-(Ra[1]+e)*cos(a), z)); L = l*Rk.uniform(.80, 1.05); ph = Rk.uniform(0, 6)
            top = A_((q*.004, y0, O[2]+(Ra[2]+.002)*math.sqrt(max(.05, 1-((y0-O[1])/Ra[1])**2)))); c.meche([top+A_((0, 0, -.003)), A_(((.048+vol*.4)*q, y0*.95, min(.102, O[2]+Ra[2]*math.sqrt(max(.05, 1-((y0-O[1])/Ra[1])**2))-.012)+vol*.7+rec*.3)), dr(a1, .004+vol, .050), dr(a1, .008+vol+ond*.5*sin(ph), -.010), dr(a1+.05*q, .008+vol*.9+ond*sin(ph+1.4), -.055-L*.3), dr(a1+.10*q, .004+vol*.7+ond*sin(ph+2.8), -.070-L*.65), dr(a1+.12*q, -.004+vol*.4+ond*sin(ph+4), -.080-L)], [r*.6, r, r*1.05, r*1.05, r, r*.8, .0018], .0024, 12)
        _brillant(v, c)
def folle9(v, L=.075, n0=150, rec=0., r=.0070):   # la tignasse hérissée, en épis
    with dans_tete(v):
        e = .13+L; c = Glaise((-e, -e, -.13), (e, e+.03, e+.05), P_(.0032, .0050)); c.ell((0, .018, .032), (.0860, .1020, .1030), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074+rec-(Y+.075)*.80-Z)*.8).astype('f4'); Rk = np.random.default_rng(5)
        for k in range(n0):
            u = (k*.618034) % 1; z = 1-1.55*(k+.5)/n0; a = u*2*pi; s_ = math.sqrt(1-z*z); d = A_((s_*cos(a), s_*sin(a), z)); p = A_((0, .018, .032))+d*A_((.086, .102, .102))
            if p[2] < .078+rec-(p[1]+.075)*.80 or z < -.35 and d[1] < 0: continue
            v_ = d+Rk.normal(size=3)*.38+A_((0, 0, .25)); v_ /= np.linalg.norm(v_); l = L*Rk.uniform(.55, 1.15); c.meche([p-d*.004, p+d*l*.35+v_*l*.15, p+d*l*.45+v_*l*.55, p+d*l*.35+v_*l*.95+A_((0, 0, -.25*l*(z < .3)))], [r, r*1.1, r*.8, .0010], .0040, 5)
        _brillant(v, c)
def _sc(o, haut, bas, cheveu, chair='#e8b996', type='t', ouv=None, tete=None, chap=None, extra=None, mains=(main_, main_), jb=dict(w=.98, fin=.056), pied=('mocassin', 'cuirn'), lx=.082, gros=1.03, femme=False, ventre=0., teint=None, tj=denim, mats={}, ceint=True, zc=1.17):
    """un personnage de la scène ; type : t (manches courtes), d (sans manches), n (torse nu), c (chemise), b (blouson ouvert), v (costume)"""
    _mats9(haut, bas, cheveu, **dict(SCENE, peau=(chair, .55, 0, 0, 1), sourcil=(cheveu, .7, 0, 0, 0))); [M_(n, *(c if isinstance(c, tuple) else (c, .75, 0, 1, 0))) for n, c in mats.items()]; v = visage(dict(HO9, **o)) if not femme else visage(dict(F9, **o)); ep = .166 if femme else .187; cou(v); T = tronc9 if femme else tronch; nu = type == 'n'; mt = 'peau' if nu else 'sous9' if type in 'bv' and 'sous9' in mats else 'peau' if type == 'b' else 'ton'
    b = T(mt, femme, ep, gros, ventre, zbas=.99, hanche=.78, **({} if nu or mt == 'peau' else dict(teint=teint))); G.objet('buste')
    if type in 'td': encol9(b, 'ton')
    if type == 'c': chem9(b, 'ton', None, bool(ouv)); 
    if type == 'b': veste9(b, 'ton', .97, lambda z: .030+(ouv or .14)*max(0, z-1.05), .0130, (1.16, .052))
    if type == 'v': veste9(b, 'ton', .80, lambda z: -.004+.36*max(0, z-1.09)-.18*max(0, z-1.32), .0120, (1.12, .050)); boutons9(b, (1.075, 1.0), 'nacre9', .010, .0175, .0070)
    for i, q in enumerate(S2):
        if type in 'tdn': bras9(q, ep, 'peau' if type in 'dn' else 'ton', 1.30 if type in 'dn' else zc, 1.0 if type in 'dn' else 1.14, homme=not femme, teint=teint if type == 't' else None, bord=False if type in 'dn' else None)
        else: manche9(q, ep, 'ton', .832, .034, 1.10, teint)
        mains[i](q, ep)
    g = jambes9('ton2', lx, teint=tj, **jb); pied9(lx, *pied); G.objet('buste'); ceint and ceintu_(b, 'cuirn', 'or9'); extra and ex_(extra, v, ep, b); G.objet('buste'); tete and tete(v); chap and _teteobj(v, chap); return os_de(v, ep)
def batteuse():   # la batteuse : les boucles rousses, les lunettes noires, le débardeur
    return _sc(dict(m=1.0, menton=1.04, joue=1.04, nez=.94, levre=1.14, sourire=1.6, sourcil=.9), '#17171b', '#22242c', '#a8582a', '#f0c6a6', 'd', tete=lambda v: (frise9(v, .062, 330, 0, -.42, .0094), lun9(v, 'monture', (.0270, .0215), 'verref')), mains=(poing_, poing_), extra=lambda v, ep, b: baguettes_(ep), femme=True, lx=.074, jb=dict(w=.92, fin=.052), pied=('basket', 'basket'))
def bassiste():
    def ex(v, ep, b): guitare_('s', 'bois9', True, 'plaque9')
    return _sc(dict(m=1.10, menton=1.24, joue=.96, nez=1.12, sourire=1.2, age=.45), '#2c2e31', '#4a5f80', '#a89878', type='t', tete=lambda v: (cheveuxlongs9(v, .17, .004), bouc9(v, .014)), extra=ex)
def guitariste():
    def ex(v, ep, b): guitare_('l', 'bois92', False, 'plaque9')
    return _sc(dict(m=1.08, menton=1.16, joue=1.0, nez=1.10, sourire=1.2), '#17171b', '#3a4252', '#4a2e1c', type='b', ouv=.10, mats=dict(sous9=('#8a2a2e', .85, 0, 1, 0), ton=('#1a1a1f', .36, 0, 0, 3)), tete=lambda v: (court9(v, haut=.050), barbe_(v), lun9(v, 'monture', (.0265, .0205), 'verref')), chap=feutre9('cuirn', 'cuirm', .062, .100, .014), extra=ex)
def synthg():   # le guitariste aux boucles blondes, tout en noir
    def ex(v, ep, b): guitare_('s', 'plaque9', False, 'noirl')
    return _sc(dict(m=1.0, menton=1.08, joue=1.02, nez=.98, levre=1.06, sourire=1.5, oeil=1.10, ouv=.64), '#141417', '#17171a', '#d8bc7a', '#f2cbae', 'd', tete=lambda v: frise9(v, .030, 280, .002, -.12, .0086), extra=ex, tj=None, jb=dict(w=.93, fin=.050), pied=('lacets', 'cuirn'))
def synthc():   # le chanteur au gilet de cuir, les cheveux noirs plaqués en arrière, le micro au poing
    def ex(v, ep, b): veste9(b, 'cuirn', .985, lambda z: .026+.16*max(0, z-1.06), .0120, None); micro_(-1, ep)
    return _sc(dict(m=1.06, menton=1.26, joue=.92, nez=1.06, levre=1.04, sourire=1.3, ouv=.56, rase=True), '#e8e6e0', '#1a1a1e', '#17110e', '#e9bd9b', 'd', tete=lambda v: (court9(v, 0, .002, gonfle=.010, vers=0), favoris9(v, -.02)), mains=(poing_, main_), extra=ex, tj=None, jb=dict(w=.92, fin=.050), pied=('lacets', 'cuirn'))
def synthk():   # aux claviers : les cheveux châtain-roux courts, les lunettes d'aviateur, le blouson
    return _sc(dict(m=1.08, menton=1.22, joue=1.0, nez=1.06, sourire=1.1), '#1d1d22', '#1c1c20', '#8a5a3a', '#f0c6a8', 'b', .10, mats=dict(sous9=('#e8e6e0', .85, 0, 1, 0), ton=('#1c1c21', .36, 0, 0, 3)), tete=lambda v: (court9(v, .004), lun9(v, 'monture', (.0275, .0225), 'verref', goutte=1.)), tj=None)
def eic():   # le chanteur au crâne lisse, la chemise noire ouverte, le micro
    return _sc(dict(m=1.12, menton=1.22, joue=1.02, nez=1.02, nezl=1.34, levre=1.18, sourire=1.6, sourcil=1.2), '#17171b', '#1c1c20', '#17110e', '#6e4530', 'c', True, mains=(poing_, main_), extra=lambda v, ep, b: micro_(-1, ep), tj=None, pied=('lacets', 'cuirn'))
def eib():   # le batteur : le tee-shirt blanc, les cheveux noirs ondulés
    return _sc(dict(m=1.04, menton=1.18, joue=1.0, nez=1.08, sourire=1.4), '#f4f4f2', '#2c3240', '#17120f', '#dfa983', 't', tete=lambda v: frise9(v, .024, 270, .004, -.12, .0086), mains=(poing_, poing_), extra=lambda v, ep, b: baguettes_(ep), pied=('basket', 'basket'))
def eig():   # le guitariste aux tempes grises
    return _sc(dict(m=1.10, menton=1.20, joue=1.02, nez=1.12, sourire=1.3, age=.4), '#17171b', '#2a2c34', '#8a7258', '#e9ba96', 'c', False, tete=lambda v: court9(v, .006, vers=-.5, gonfle=.006), extra=lambda v, ep, b: guitare_('s', 'bois92', False, 'plaque9'))
def rockgoth():   # la grande tignasse noire hérissée, la chemise noire trop large, la guitare noire
    return _sc(dict(m=1.0, menton=1.06, joue=1.14, nez=1.0, levre=1.06, sourire=.9, ouv=.60), '#141417', '#141417', '#0e0c0c', '#f4dccc', 'c', True, tete=lambda v: folle9(v, .088, 210), extra=lambda v, ep, b: guitare_('l', 'noirl', False, None), mats=dict(levre=('#a8323a', .45, 0, 0, 1)), tj=None, pied=('basket', 'nacre9'))
def ceintu_(b, m, bo):
    with os_('buste', wT): _ceint(b, 1.018, .034, m, .0125, bo)
def ex_(f, v, ep, b):
    with os_('buste', wT): f(v, ep, b)
SATIN = lambda c: (c, .24, 0, 0, 0)
def _disco(o, cheveu, barbe, c, c2, tete, blouson=True):   # le trio disco : le satin crème et or, le col pelle à tarte, le pantalon évasé, la chaîne
    def ex(v, ep, b):
        with os_('buste', wT): nappe([[surf(b, x*(.004+.050*t**.9), 1.215+.225*t, .0040) for x in np.linspace(-1, 1, F_(9, 6))] for t in np.linspace(0, 1, F_(9, 5))], 'peau', double=True, vers=(0, -1, 0)); O = [surf(b, x, 1.250+.150*(abs(x)/.050)**1.4, .0065) for x in np.linspace(-.050, .050, F_(23, 11))]; lisr(O, .0024, 'or9', 6, 1); boule(*(O[len(O)//2]+A_((0, -.003, -.012))), .0110, 'or9', (1, .3, 1), 12, 8); [nappe([[(q*(.030+.072*t+.020*w*(1-t)), surf(b, q*(.030+.066*t), 1.405-.075*t+.024*w*(1-t*.8), .0190)[1], 1.415-.080*t+.026*w*(1-t)) for w in (-1, 0, 1)] for t in np.linspace(0, 1, F_(7, 4))], 'sous9', double=True, vers=(0, -1, 0)) for q in S2]
    return _sc(o, c, c, cheveu, '#e9b996', 'b', .30, mats=dict(ton=SATIN(c), ton2=SATIN(c), sous9=SATIN(c2)), tete=lambda v: (tete(v), barbe and barbe_(v)), extra=ex, tj=None, jb=dict(w=.98, fin=.092, pli=True), pied=('mocassin', 'nacre9'), ceint=False)
def disco1(): return _disco(dict(m=1.0, menton=1.14, joue=.90, nez=1.20, nezl=.98, sourire=1.4), '#5a3620', False, '#d9c48e', '#f4ecd6', lambda v: cheveuxlongs9(v, .09, .002, .012, .008))
def disco2(): return _disco(dict(m=1.12, menton=1.24, joue=.96, nez=1.08, sourire=1.6), '#7a4c28', True, '#e6d6ae', '#fbf6ea', lambda v: cheveuxlongs9(v, .13, 0, .016, .020))
def disco3(): return _disco(dict(m=1.06, menton=1.14, joue=1.02, nez=1.10, sourire=1.4), '#3e2718', True, '#c9ae70', '#efe4c6', lambda v: (court9(v, .010, vers=.2), favoris9(v, -.03)))
def danseurblanc():   # le roi de la piste : le costume blanc à gilet, la chemise noire au grand col, la banane brune
    def ex(v, ep, b):
        with os_('buste', wT): [nappe([[(q*(.012+.092*t+.018*w*(1-t)), surf(b, q*(.030+.066*t), 1.400-.080*t+.024*w*(1-t*.8), .0190)[1], 1.420-.095*t+.030*w*(1-t)) for w in (-1, 0, 1)] for t in np.linspace(0, 1, F_(7, 4))], 'sous9', double=True, vers=(0, -1, 0)) for q in S2]
        [nappe([[surf(b, q*((lambda a, c: a+(c-a)*x)(max(0, (z-1.165)*.36), .016+.36*max(0, z-1.09)-.18*max(0, z-1.32)+.012)), z, .0070) for x in np.linspace(0, 1, 5)] for z in np.linspace(.99, 1.375, F_(15, 8))], 'gilet9', double=True, vers=(0, -1, 0)) for q in S2]; boutons9(b, (1.055, 1.105, 1.150), 'nacre9', 0, .0085, .0052)
    return _sc(dict(m=1.08, menton=1.30, joue=.98, nez=1.06, levre=1.02, sourire=1.5, ouv=.56), '#f4f1ea', '#f4f1ea', '#20140d', '#e4b08a', 'v', mats=dict(ton=('#f6f3ec', .55, 0, 1, 0), ton2=('#f6f3ec', .55, 0, 1, 0), gilet9=('#ece7da', .5, 0, 1, 0), sous9=('#17171b', .35, 0, 0, 0)), tete=lambda v: (court9(v, 0, 0, gonfle=.026, vers=.35), favoris9(v, -.015)), extra=ex, tj=None, jb=dict(w=.98, fin=.090), pied=('mocassin', 'cuirn'), ceint=False)
def vpcow():   # le cow-boy : le chapeau, la chemise rouge à carreaux, les franges, le jean
    ca = lambda V: (1-.42*(np.sin(V[:, 0]*230) > .25)-.30*(np.sin(V[:, 2]*230) > .25))[:, None]*np.ones(3)
    def ex(v, ep, b):
        veste9(b, 'cuirm', .985, lambda z: .034+.12*max(0, z-1.06), .0130, None)
        with os_('buste', wT): [lisr([surf(b, q*x, 1.235-.02*abs(x-.09)*4, .0165), surf(b, q*x*1.01, 1.17, .0190)], [.0026, .0016], 'cuirm', 4, 3) for q in S2 for x in np.linspace(.055, .135, F_(12, 6))]; lisr([(.064*cos(a), .010+.061*sin(a), 1.436-.014*max(0, -sin(a))) for a in np.linspace(0, 2*pi, F_(29, 15))], .0115, 'bleuv', 8, 1); _ceint(b, 1.022, .036, 'cuirm', .0150, 'or9')
    return _sc(dict(m=1.10, menton=1.24, joue=1.0, nez=1.06, sourire=1.7), '#c8202a', '#3d5a80', '#6a3f22', '#e8b48c', 'c', False, teint=ca, tete=lambda v: (court9(v, haut=.050), _teteobj(v, lambda: mous9(1.15))), chap=feutre9('cuirm', 'sangle', .092, .112, .034), extra=ex, pied=('mocassin', 'cuirm'), ceint=False)
def vpouv():   # l'ouvrier : le casque blanc, la chemise de travail bleu clair, le jean, la ceinture à outils
    def ex(v, ep, b): patte9(b, 'ton', 1.0, 1.33, .013, .0040); boutons9(b, (1.05, 1.12, 1.19, 1.26), 'nacre9', 0, .0062, .0050); col9('ton', True); [pochev(b, q*.080, 1.290, 'ton', 'nacre9', .034, .054, .0050) for q in S2]; _ceint(b, 1.022, .046, 'cuirm', .0150, 'acier9'); [bx(q*.150-.020, q*.150+.020, -.050, .030, .905, 1.005, 'cuirm', .010) for q in S2]; tube([(-.150, -.030, .98), (-.150, -.030, 1.05)], .010, 'or9', 10); tube([(.150, -.020, .97), (.152, -.020, 1.045)], .008, 'rougev', 10)
    return _sc(dict(m=1.12, menton=1.18, joue=1.04, nez=1.12, sourire=1.6), '#9ec0e2', '#5f7fae', '#241812', '#dfa67e', 't', tete=lambda v: (court9(v, haut=.040), _teteobj(v, lambda: mous9(1.25))), chap=chantier9, extra=ex, pied=('mocassin', 'cuirm'), ceint=False)
def vpplumes():   # la grande coiffe de plumes, le plastron d'os et de perles, le pantalon de daim à franges
    PL = dict(rougep=('#c8262c', .7, 0, 1, 0), blancp=('#f2eee4', .75, 0, 0, 0), brunp=('#3a2418', .75, 0, 0, 0), bleup=('#2a6ab8', .4, 0, 0, 0), osp=('#ece2c8', .4, 0, 0, 0))
    def ex(v, ep, b):
        with os_('buste', wT):
            for q in S2:
                for k in range(F_(9, 6)): z = 1.335-.024*k*(9/F_(9, 6)); lisr([surf(b, q*.012, z, .0075), surf(b, q*.062, z+.003, .0075)], [.0055, .0040], 'osp', 6, 3); boule(*surf(b, q*.068, z+.003, .0070), .0055, 'rougep', nu=7, nv=5)
            [boule(*surf(b, 0, 1.335-.024*k, .0080), .0060, ('bleup', 'rougep', 'or9')[k % 3], nu=8, nv=5) for k in range(F_(9, 6))]; _ceint(b, 1.022, .040, 'cuirm', .0130, 'or9')
        for q in S2:
            G.objet('bras%d' % (q > 0))
            with os_('bras%d' % (q > 0)): nappe([[(q*ep+.0470*cos(a), .002+.0470*sin(a), z) for a in np.linspace(0, 2*pi, F_(23, 12))] for z in (1.205, 1.235)], 'rougep', double=True, vers='dehors')
        G.objet('jambes'); [lisr([(q*(lx_+.064), .004+.030*(j-.5), z), (q*(lx_+.092), .004+.036*(j-.5), z-.045)], [.0026, .0014], 'cuirm', 4, 2) for q in S2 for lx_ in (.082,) for z in np.linspace(.20, .58, F_(9, 5)) for j in (0, 1)] if 0 else None
    return _sc(dict(m=1.10, menton=1.22, joue=1.0, nez=1.14, levre=1.04, sourire=1.4), '#a8744e', '#9a6a3e', '#17110e', '#b8805a', 'n', mats=PL, tete=lambda v: cheveuxlongs9(v, .20, 0, .004, 0, 120), chap=coiffe9, extra=ex, tj=None, pied=('mocassin', 'cuirm'), ceint=False)
def vpsold():   # le soldat : la casquette verte, le treillis
    cam = lambda V: 1+(.55*sm((np.sin(V[:, 0]*34+3*np.sin(V[:, 2]*23))*np.sin(V[:, 2]*29+2*np.sin(V[:, 1]*31))-.25)/.05)-.42*sm((np.sin(V[:, 0]*27+4+2*np.sin(V[:, 2]*19))*np.cos(V[:, 2]*25+1)-.30)/.05))[:, None]*A_([1, .92, .8])
    def ex(v, ep, b): patte9(b, 'ton', 1.0, 1.33, .014, .0040); col9('ton', True); [pochev(b, q*.082, 1.290, 'ton', 'touche', .036, .058, .0050) for q in S2]; _ceint(b, 1.022, .046, 'ton2', .0130, 'acier9'); [lisr([surf(b, q*.050*t, 1.40-.115*(1-t**1.6), .0085) for t in np.linspace(0, 1, 7)], .0016, 'acier9', 5, 1) for q in S2]; bx(-.011, .011, -.128, -.123, 1.255, 1.290, 'acier9', .003)
    return _sc(dict(m=1.12, menton=1.30, joue=1.0, nez=1.06, sourire=1.4), '#5c6644', '#5c6644', '#2a1c14', '#e2ab84', 't', teint=cam, tj=cam, tete=lambda v: court9(v, haut=.040), chap=kasq9('ton', 'ton', None, None, .040, .99), extra=ex, jb=dict(w=1.04, fin=.062), pied=('mocassin', 'cuirn'), ceint=False)
def vpflic9():   # le policier de scène : la casquette blanche, la chemise blanche, l'insigne doré, les lunettes d'aviateur
    def ex(v, ep, b):
        patte9(b, 'ton', 1.0, 1.40, .014, .0040); col9('ton', False); cravate9(b, 'noirv'); [pochev(b, q*.082, 1.285, 'ton', 'or9', .034, .055, .0050) for q in S2]; _ceint(b, 1.022, .050, 'cuirn', .0140, 'or9')
        with os_('buste', wT): boule(*surf(b, .082, 1.325, .012), .0165, 'or9', (1, .3, 1.2), 7, 5); [nappe([[(q*(.092+.080*t), .004+w*.020, 1.444-.052*t**1.3) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'noirv', double=True, vers=(0, 0, 1)) for q in S2]
        bx(.128, .170, -.030, .024, .90, 1.0, 'cuirn', .009)
    return _sc(dict(m=1.12, menton=1.26, joue=.98, nez=1.04, nezl=1.30, levre=1.12, sourire=1.6), '#f4f4f2', '#22283e', '#17110e', '#7a5038', 't', tete=lambda v: (_ras(v), _teteobj(v, lambda: mous9(1.1)), lun9(v, 'or9', (.0275, .0225), 'verref', goutte=1.)), chap=kasq9('nacre9', 'noirl', 'noirl', 'or9', .056, 1.14), extra=ex, tj=None, pied=('lacets', 'noirl'), ceint=False)
def vpmot():   # le motard : la casquette de cuir, la grande moustache, le blouson de cuir ouvert, les chaînes
    def ex(v, ep, b):
        with os_('buste', wT): [lisr([surf(b, q*.098, 1.05, .0160), surf(b, q*.080, 1.16, .0165), surf(b, q*.092, 1.28, .0200)], .0030, 'acier9', 5, 5) for q in S2]; [lisr([surf(b, x, 1.205-d+.14*(abs(x)/.075)**1.5, .0165) for x in np.linspace(-.075, .075, F_(21, 11))], .0032, 'acier9', 5, 1) for d in (0, .032)]; [boule(*surf(b, q*(.070+.013*k), 1.352-.006*k, .0230), .0050, 'acier9', nu=7, nv=5) for q in S2 for k in range(4)]; _ceint(b, 1.022, .046, 'ton', .0160, 'acier9'); [boule(*_tour(b, a, 1.022, .0180), .0052, 'acier9', nu=7, nv=5) for a in np.linspace(-pi/2+.35, 3*pi/2-.35, F_(19, 11))]
    return _sc(dict(m=1.14, menton=1.26, joue=1.02, nez=1.12, sourire=1.4), '#17171b', '#17171b', '#24160e', '#e0a880', 'b', .10, mats=dict(ton=('#1a1a1f', .30, 0, 0, 3), ton2=('#17171b', .32, 0, 0, 3)), tete=lambda v: (court9(v, haut=.040), _teteobj(v, lambda: mous9(1.45)), favoris9(v, -.045)), chap=kasq9('cuirn', 'noirl', None, 'acier9', .046, 1.10, 1.), extra=ex, tj=None, pied=('mocassin', 'noirl'), ceint=False)
def hernandez():   # le danseur à la canne : les boucles brunes, la chemise noire ouverte, le pantalon noir, les chaussures blanches
    return _sc(dict(m=1.04, menton=1.14, joue=1.0, nez=1.10, sourire=1.8, oeil=1.08), '#161619', '#161619', '#2a190f', '#dda37a', 'c', True, tete=lambda v: (frise9(v, .040, 310, 0, -.25, .0088), _teteobj(v, lambda: mous9(1.))), mains=(poing_, main_), tj=None, jb=dict(w=.96, fin=.082), pied=('mocassin', 'nacre9'))

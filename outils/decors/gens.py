# Les gens, d'après Clopin (personnages.py) : un visage à modeler (âge, nez, joues, sourire, sourcils), une chevelure, un habit
#   python gens.py <dossier> <nom> [échantillons] [leger|foule|compte]     Les teintes 1 peau, 2 cheveux, 3 et 4 tissus, 5 iris se recolorent dans le jeu
from personnages import *; from personnages import _maillage; import personnages as PS
N_ = lambda a, b: int(b*.34) if PS.FOU else b if LEG else a; P_ = lambda a, b: b*1.45 if PS.FOU else b if LEG else a; FOU = PS.FOU
def M_(n, c, ro=.7, me=0, et=1, gr=0): mat(n, c, rough=ro, metal=me); MAT[n].update(et=et, gr=gr)
for n, c, ro, et, gr in (('peau', '#eec3a0', .62, 0, 1), ('levre', '#c4675c', .45, 0, 1), ('rose', '#b8584e', .5, 0, 1), ('iris0', '#2a1a10', .2, 0, 5), ('iris1', '#6a4322', .2, 0, 5), ('iris2', '#a87a44', .2, 0, 5), ('cheveu', '#5a3820', .5, 0, 2), ('cheveu2', '#74492a', .5, 0, 2), ('sourcil', '#48301e', .7, 0, 2),
    ('noir', '#17171d', .85, 1, 0), ('noir2', '#0e0e13', .85, 1, 0), ('lin', '#f6f1e6', .8, 1, 0), ('lin2', '#e4dccb', .8, 1, 0), ('ton', '#b3121b', .75, 1, 3), ('ton2', '#7c0b13', .75, 1, 3), ('corde', '#8a6238', .7, 1, 0), ('bois', '#5a3320', .5, 0, 0), ('soulier', '#17110e', .35, 0, 0), ('acier', '#c9ccd2', .25, 0, 0), ('verre', '#dfe8ee', .08, 0, 0)): M_(n, c, ro, .5 if n == 'acier' else 0, et, gr)
VIS = dict(sc=1.02, zc=1.568, crane=1., ecart=.0335, m=1., menton=1., joue=1., nez=1., nezl=1., busque=0., levre=1., bouche=1., sourire=1., oeil=1., ouv=.62, sourcil=1., arc=1., cils=True, age=0., lunettes=False, oreilles=True, homme=False, ouverte=.55, ep=.156, barbe=False, rase=False, arcade=1., sch=0., clos=1., rond=0., fossette=1.)
def visage(o):   # -> l'argile du visage, le repère de la tête
    v = {**VIS, **o}; S = v['sc']; TM, TT = np.eye(3)*S, A_([0, -.006, v['zc']]); tl = lambda V: loc(V, TM, TT); h, ag = v['homme'], v['age']; ye, ze, re_ = -.0725, .008, .0192*v['oeil']; ec = v['ecart']; W = v['m']; J = v['joue']; L = v['levre']; bo = .0245*v['bouche']; sr = .0062*v['sourire']
    if h: M_('levre', '#cf8f76', .5, 0, 0, 1)
    G.objet('tete')
    with G.at(0, TT[1], TT[2], sc=S):
        g = Glaise((-.108, -.140, -.150), (.108, .125, .140), P_(.0020, .0030)); c = v['crane']
        g.ell((0, .014, .030), (.0800*c, .095, .096), .01); g.ell((0, -.016, -.034), (.0650*W, .0675, .0740), .045)
        if h: [g.cone((q*.050*W, .002, -.050), (q*.0130*v['menton'], -.056, -.0930), .0150, .0150, .040) for q in S2]
        for q in S2:
            g.ell((q*.0360*W, -.0520, -.0290), (.0290*J, .0265, .0270*J), .045)
            ac = v['arcade']; ac and g.meche([(q*.012, -.0850, .033+v['sch']), (q*.032, -.0850, .039+v['sch']), (q*.055, -.067, .028+v['sch'])], [.0040*ac, .0060*ac, .0030*ac] if h else [.0010, .0018, .0010], .022)
        g.ell((0, -.0640, -.0975), (.0170*v['menton'], .0130, .0120), .034)
        if v['rond']: g.ell((0, -.0250, -.0560), (.0660*W, .0560, .0500*v['rond']), .035)   # la mâchoire ronde des enfants
        for q in S2: g.ell((q*ec, -.1010, ze), (.0230, .0165, .0180), .024, True)
        n, nl = v['nez'], v['nezl']; g.cone((0, -.0780, .022), (0, -.0790-.0215*n, -.0165), .0062*nl, .0070*nl, .015); g.ell((0, -.0805-.0245*n, -.0225-.002*v['busque']), (.0090*nl, .0092, .0082), .010)
        if v['busque']: g.ell((0, -.094, .004), (.0066*nl, .0090*v['busque'], .013), .010)
        for q in S2: g.ell((q*.0098*nl, -.0830-.0125*n, -.0245), (.0062*nl, .0092, .0062), .009); g.ell((q*.0052*nl, -.0820-.0210*n, -.0318), (.0030*nl, .0050, .0026), .004, True)
        # les yeux : le globe sous la peau, la paupière tendue dessus, puis la fente en amande
        w_, hu, hl = .0176*v['oeil'], .0112*v['oeil']*v['ouv']/.62, .0084*v['oeil']; haut = lambda x, q: hu*np.clip(1-((x-q*ec)/w_)**2, 0, 1)**.62+.0016*q*(x-q*ec)/w_; bas_ = lambda x, q: -hl*np.clip(1-((x-q*ec)/w_)**2, 0, 1)**.75+.0016*q*(x-q*ec)/w_
        for q in S2: g.ell((q*ec, ye, ze), (re_+.0024,)*3, .020); g.meche([(q*(ec-.0175), -.0900, ze+hu*.75+.001), (q*ec, -.0980, ze+hu+.0056), (q*(ec+.0180), -.0830, ze+hu*.6+.002)], [.0005, .0010, .0005], .005 if v.get('pli', 1) else .0030, 6, True)
        X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True)
        for q in S2: k = np.maximum(np.maximum(Z-ze-haut(X, q), ze+bas_(X, q)-Z), np.maximum(np.abs(X-q*ec)-w_, Y-ye)); g.D = np.maximum(g.D, -k*.9).astype('f4')
        g.ell((0, -.0690, -.061), (.032, .0215, .024), .036)
        zm = lambda x: -.0635+sr*(x/bo)**2; e = v['ouverte']; xs_ = np.linspace(-bo-.012, bo+.012, 41); ys_ = A_([surf(g, x, zm(x))[1] for x in xs_]); ys_ = np.convolve(np.pad(ys_, 3, 'edge'), np.ones(7)/7, 'valid')+.0010; ym = lambda x: float(np.interp(x, xs_, ys_)); SU = lambda x, z, e=0: tuple(surf(g, x, z, e))
        g.ell((0, -.062, -.0640), (bo*.93, .027, .0085), .003, True); g.meche([(x, ym(x)+.0015, zm(x)) for x in np.linspace(-bo, bo, 9)], [.0006, .0030*e, .0040*e, .0030*e, .0006], .002, 6, True); g.meche([(x, ym(x)+.008, zm(x)) for x in np.linspace(-bo*.9, bo*.9, 7)], [.002, .0046, .0052, .0046, .002], .003, 5, True)
        for q in S2: g.meche([SU(q*(bo+.002), zm(bo)-.004), SU(q*(bo+.0045), zm(bo)+.001), SU(q*(bo+.004), zm(bo)+.007)], [.0004*v['fossette'], .0008*v['fossette'], .0004*v['fossette']], .001+.005*v['fossette'], 4, True)
        g.meche([SU(0, -.041, .0012), SU(0, -.0500, .0008)], [.0014, .0020], .009, 4, True)
        for q in S2 if v['oreilles'] else (): g.ell((q*.080*c, .010, -.008), (.0080, .0175, .0255), .008); g.ell((q*.0860*c, .004, -.004), (.0048, .0110, .0170), .004, True); g.ell((q*.081*c, .001, -.031), (.0052, .0080, .0085), .005)
        if ag:   # les rides : le sillon du nez à la bouche, les poches, la patte-d'oie, le front
            for q in S2:
                g.meche([SU(q*.0185, -.0290, .0006), SU(q*.0300, -.0430, .0004), SU(q*.0355, -.0620, .0008)], [.0008, .0021*ag, .0008], .006, 6, True); g.meche([SU(q*(ec-.013), -.0100, .0008), SU(q*ec, -.0150, .0006), SU(q*(ec+.015), -.0100, .0008)], [.0006, .0014*ag, .0006], .005, 5, True); g.meche([SU(q*.0290, -.0740, .0010), SU(q*.0320, -.0860, .0010)], [.0014*ag, .0006], .006, 4, True)
                for k in range(3): g.meche([SU(q*.0590, .010-.006*k, .0004), SU(q*.0670, .016-.012*k, .0004)], [.0011*ag, .0004], .003, 4, True)
            for k in range(3): z = .050+.013*k; g.meche([SU(x, z+.003*math.cos(x*60), .0004) for x in np.linspace(-.036, .036, 7)], [.0004, .0012*ag, .0012*ag, .0012*ag, .0004], .004, 6, True)
        def wm(V):   # la mâchoire : la lèvre du bas descend en rond, les coins restent
            p = tl(V); x = np.abs(p[:, 0]); dz = -.0635+sr*(np.minimum(x, bo)/bo)**2-p[:, 2]; co = np.sqrt(np.clip(1-(x/(bo*1.06))**2, 0, 1)); la = 1-sm((x-bo-.002)/.030); return IO['machoire'], sm(dz/.006+.35)*sm((-p[:, 1]-.012)/.045)*(co*.92+(la-co*.92)*sm((dz-.002)/.036))
        def barbe_(x, y, z):   # la moustache, la mouche, le bouc qui remonte vers les coins, le filet le long de la mâchoire
            x = np.abs(x); av = sm((-y-.030)/.03); zb = zm(np.minimum(x, bo)); mo = sm((z-zb-.0045)/.003)*sm((zb+.0205-.0040*np.exp(-(x/.004)**2)-.20*np.maximum(0, x-.012)-z)/.004)*sm((.0325-x)/.005)*av
            r_ = np.hypot(x/.0350, (z+.0700)/.0330); bo_ = sm((r_-.80)/.13)*sm((1.32-r_)/.16)*sm((-.0640-z)/.010)*av; cote = sm((.0050-np.abs(x-.0325-.10*np.maximum(0, -.066-z)))/.004)*sm((-.050-z)/.006)*sm((z+.092)/.008)*av; mou = sm((.0050-x)/.003)*sm((-.0745-z)/.003)*sm((z+.0870)/.004)*av
            jl = .20*sm((x-.030)/.012)*sm((.0135-np.abs(z+.0900-.95*np.maximum(0, x-.032)))/.008)*sm((-.020-z)/.02); return np.maximum.reduce([mo, bo_, cote, .7*mou, jl])
        def ts(V):
            p = tl(V); T = np.ones((len(p), 3)); gs = lambda c, r: np.exp(-(((p-c)/r)**2).sum(1))[:, None]; f = .75 if h else 1.; ch = f*gs((.043, -.075, -.030), .021)+f*gs((-.043, -.075, -.030), .021)+.7*gs((0, -.11, -.024), .012)+.6*gs((.083, 0, -.02), .02)+.6*gs((-.083, 0, -.02), .02)+.35*gs((0, -.085, -.112), .016); T = T*(1+ch*(A_([1.08, .78, .74])-1))
            if h: b = np.exp(-((p[:, 2]+.085)/.030)**2)*sm((-p[:, 1]-.01)/.05); T *= (1-.14*b)[:, None]*A_([1, 1.01, 1.03])
            T *= (1+.022*np.sin(p[:, 0]*310)*np.sin(p[:, 1]*270+1)*np.sin(p[:, 2]*290))[:, None]
            yb = np.interp(p[:, 0], xs_, ys_); ded = sm((p[:, 1]-yb-.0035)/.004)*(np.abs(p[:, 2]-zm(np.clip(p[:, 0], -bo, bo))) < .016)*(np.abs(p[:, 0]) < bo*1.15)*(p[:, 1] < -.025); T *= 1-ded[:, None]*A_([.72, .93, .93])
            if v['barbe']: T *= 1-(.40*np.clip(barbe_(p[:, 0], p[:, 1], p[:, 2]), 0, 1))[:, None]*A_([.62, .80, .98])
            if v['rase']: T *= 1-(.10*sm((p[:, 1]+.030)/.05)*sm((p[:, 2]-.010)/.03)*sm((.115-p[:, 2])/.05))[:, None]*A_([1.1, .9, .6])
            if v.get('taches') and not FOU:
                for k in range(46): q = R_.random(3); T *= 1-.34*gs(((q[0]-.5)*.095, -.092+.020*abs(q[0]-.5)*2, -.030+.032*q[1]), .0013+.0008*q[2])*A_([.5, 1, 1.2])
            if v.get('fard'): T = T*v['fard'](p)
            return T
        with os_('tete', wm, ts): peau(g, 'peau', N_(17000, 4600), 2)
        with os_('tete'):
            nappe([[(x, -.050-.030*(1-(x/.030)**2)*q, -.0635+.024*(q-.5)) for x in np.linspace(-.030, .030, 9)] for q in (0, .5, 1)], 'bouche', double=True); y0 = -.0600
            if not FOU:
                for k in range(-4, 5): a = k*.21; x = bo*.86*sin(a); boule(x, y0-.0275*cos(a), zm(x)+.0010, .0062, 'dent', (.50 if abs(k) > 1 else .60, .42, .95), F_(10, 7), F_(8, 5), .62)
            else: lisr([(bo*.86*sin(a), y0-.0262*cos(a), zm(bo*.86*sin(a))+.0032) for a in np.linspace(-.85, .85, 5)], .0036, 'dent', 5, 2)
            if v['barbe'] and not FOU:
                k = 0; Rb = np.random.default_rng(7)
                with os_('tete', wm):
                    for _ in range(9000):
                        if k >= N_(1250, 380): break
                        x, z = Rb.uniform(-.075, .075), Rb.uniform(-.118, -.030); p = surf(g, x, z)
                        if p[1] > -.012 or Rb.random() > float(barbe_(*p))**1.2: continue
                        m_ = z > float(zm(np.clip(x, -bo, bo))); L_ = Rb.uniform(.0022, .0042); d = A_((x*7+Rb.normal()*.18, 0, -1.)) if m_ else A_((x*2.0+Rb.normal()*.20, 0, -1.)); d /= np.linalg.norm(d); q_ = surf(g, x+d[0]*L_, max(-.128, z+d[2]*L_)); lisr([p+A_((0, .0004, 0)), (p+q_)/2+A_((0, -.0011, 0)), A_((q_[0], min(q_[1], p[1]+.004), q_[2]))+A_((0, -.0012, -.0004))], [.00040, .00034, .00010], 'poil' if k % 3 else 'poil2', 3, 1); k += 1
            fl = lambda x: 1-(abs(x)/(bo*1.06))**2.2; lisr([(x, ym(x)-.0022-.0012*L*fl(x), zm(x)+.0040*v['clos']*fl(x)*(.7+.3*L)-.0014*math.exp(-(x/.0035)**2)+.0006) for x in np.linspace(-bo*1.05, bo*1.05, 13)], [.0005, .0020*L, .0031*L, .0027*L, .0031*L, .0020*L, .0005], 'levre', F_(8, 6), F_(4, 2))
        with os_('machoire'):
            if not FOU:
                for k in range(-3, 4): a = k*.21; x = bo*.80*sin(a); boule(x, y0-.0240*cos(a), zm(x)-.0076, .0046, 'dent', (.52, .45, .8), F_(9, 6), F_(7, 5), .65)
                boule(0, -.064, -.0735, .0145, 'rose', (1.05, 1.15, .42), F_(14, 9), F_(8, 5))
        with os_('tete', wm): lisr([(x, ym(x)-.0022-.0014*L*fl(x), zm(x)-v['clos']*(.0046*fl(x)*(.7+.3*L)+.0006)) for x in np.linspace(-bo*1.03, bo*1.03, 13)], [.0005, .0026*L, .0041*L, .0043*L, .0041*L, .0026*L, .0005], 'levre', F_(8, 6), F_(4, 2))
        for q in S2:
            c_ = (q*ec, ye, ze); oeil(q, c_, re_); paupieres(q, c_, re_, math.asin(min(.95, hu/re_))*1.02, 'peau', 'noir' if v['cils'] else 'sourcil', 1.03, False, 1. if v['cils'] else .10 if v['barbe'] else v.get('trait', .45))
            if v['barbe'] and not FOU:
                Rs = np.random.default_rng(11+int(q))
                with os_('tete'):
                    for k in range(N_(430, 130)):
                        t = Rs.random(); w = (.0044+.0026*sin(pi*min(1, t*.85+.10)))*(1-.52*t); o_ = Rs.uniform(-1, 1); f = lambda t, o: surf(g, q*(ec-.0175+.0400*t), ze+.0255+v['sch']+.0062*v['arc']*sin(pi*(t*.80+.08))-.0040*t*t+o*w, .0002); a_, b2 = f(t, o_), f(min(1.08, t+.085+.03*Rs.random()), o_*.55+.25*(1-t)*(o_ < 0)); lisr([a_, (a_+b2)/2+A_((0, -.0013, .0002)), b2+A_((0, -.0007, 0))], [.00055, .00050, .00012], 'sourcil' if k % 3 else 'poil', 3, 1)
            with os_('tete'):   # le sourcil : des poils couchés
                for k in range(N_(26, 10) if not FOU and not v['barbe'] else 0):
                    t = k/N_(25, 9); f = lambda t: surf(g, q*(ec-.0165+.0360*t), ze+.0262+v['sch']+.0060*v['arc']*sin(pi*(t*.80+.10))-.0050*t+(.0035 if v['sourcil'] > 1.3 else 0), .0008); w = (.0020+.0014*sin(pi*min(1, t*.9+.15)))*v['sourcil']*(1-.45*t); [lisr([f(t)+A_((0, 0, s*w*.55)), f(min(1.05, t+.09))+A_((0, -.0006, s*w*.4+.0004))], [w*.55, w*.22], 'sourcil', 5, 2) for s in (-1, 0, 1)]
                if FOU: lisr([surf(g, q*(ec-.0165+.0360*t), ze+.0262+v['sch']+.0060*v['arc']*sin(pi*(t*.80+.10))-.0050*t, .0008) for t in (0, .35, .7, 1)], [.0016*v['sourcil'], .0026*v['sourcil'], .0007], 'sourcil', 5, 2)
                if v['lunettes']:
                    R = .0235; tube([(q*ec+R*cos(t), ye-.0285+.012*(cos(t)*q > .5)*0, ze-.002+R*.92*sin(t)) for t in np.linspace(0, 2*pi, F_(34, 16))], .0013, 'acier', 6); lisr([(q*(ec+R), ye-.0285, ze+.003), (q*.076, -.080, ze+.004), (q*.084, .004, ze+.004), (q*.086, .022, ze-.012)], .0011, 'acier', 5, 4)
        if v['lunettes']:
            with os_('tete'): lisr([(-ec+.0235, ye-.0285, ze+.002), (0, ye-.0330, ze+.0065), (ec-.0235, ye-.0285, ze+.002)], .0012, 'acier', 5, 5)
    v.update(g=g, TM=TM, TT=TT, ze=ze, ye=ye); return v
def dans_tete(v): return G.at(0, v['TT'][1], v['TT'][2], sc=v['sc'])
def cou(v, m='peau', z0=1.40):
    G.objet('buste'); z1 = v['zc']-.055; g = Glaise((-.09, -.09, z0-.02), (.09, .09, z1+.03), .005); r = .056 if v['homme'] else .046; g.cone((0, .012, z0), (0, .006, z1), r*1.08, r, .01)
    with os_('buste', lambda V: (IO['tete'], sm((V[:, 2]-1.42)/.06))): peau(g, m, N_(800, 300), 1)
# ——— les chevelures
def meche_(c, a, fin, tombe, r, on=.006, ou=0., n=9, dec=(0, .02, .030)):   # une mèche qui part du sommet, suit le crâne dans la direction a jusqu'à l'angle fin, puis tombe
    P = []; R = A_((.0870, .1030, .1040))
    for j in range(n):
        t = j/(n-1); s = t*(fin+tombe/.09); ph = min(s, fin); d = max(0, s-fin)*.09; p = A_(dec)+R*A_((sin(ph)*cos(a), sin(ph)*sin(a), cos(ph)))+A_((cos(a), sin(a), 0))*ou*d; p[2] -= d; w = on*sin(t*9+a*5)*t; p += A_((-sin(a), cos(a), 0))*w; P.append(p)
    c.meche(P, [r*.7, r, r, r*.85, r*.25], r*.16, 4)
def cheveux(v, genre):
    if genre == 'ras': return _ras(v)
    with dans_tete(v):
        c = Glaise((-.17, -.16, -.24), (.17, .19, .20), P_(.0030, .0044)); c.ell((0, .018, .030), (.0855, .1025, .1025), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); hz = .076 if genre not in ('court', 'pretre') else .074
        c.D = np.maximum(c.D, (hz-(Y+.075)*.80-Z)*.78).astype('f4'); f_ = -pi/2; m = N_(1, 1)
        if genre in ('court', 'pretre'):
            for k in range(90): a = R_.uniform(-pi, pi); fr = math.exp(-((a-f_+pi) % (2*pi)-pi)**2/.7); fin = 1.72-.52*fr+(.12*sin(k)); meche_(c, a, fin*R_.uniform(.8, 1), 0, .0080, .009, n=6, dec=(.010 if genre == 'court' else 0, .014, .032))
            for q in S2: c.meche([(q*.080, -.022, .030), (q*.082, -.016, -.002), (q*.079, -.014, -.022)], [.008, .006, .002], .004)
        elif genre == 'carre':
            for k in range(76): a = -pi/2+1.12+(2*pi-2.24)*k/75; b = math.exp(-((k-37.5)/30)**2); meche_(c, a, 1.45, .085+.020*b+.010*sin(k*2.1), .0105, .004, .10, 11, (.020, .010, .032))
            for q in S2:
                for k in range(7): t = k/6; w = .062 if q < 0 else .046; c.meche([(.022+q*.004, -.055-.02*t, .127-.012*t), (.018+q*(.028+.02*t), -.083-.004*t, .102-.012*t), (.012+q*(w+.012), -.070+.012*t, .072-.010*t), (q*.0870, -.036+.01*t, .040)], [.004, .0085, .0085, .004], .0014, 6)
                for k in range(9): t = k/8; w = .070 if q < 0 else .052; c.meche([(.022, -.034+.03*t, .137), (.022+q*(.018+.02*t), -.070+.030*t, .118), (.012+q*w, -.070+.038*t, .078-.016*t), (q*.0860, -.040+.034*t, .030-.03*t), (q*.0850, -.034+.030*t, -.020-.02*t)], [.004, .0085, .0090, .0080, .003], .0015, 6)
        elif genre == 'chignon':
            for k in range(64): a = -pi+2*pi*k/64; x, y = .0800*cos(a), .010+.0930*sin(a); z = .064-(y+.075)*.62; c.meche([(x*.99, y, z), (x*.80, y*.6+.03, z+.045), (x*.35, .070+y*.15, .110), (0, .092, .108)], [.006, .010, .009, .005], .0035, 5)
            if globals().get('_CHIGNON_PLEIN'): c.meche([(0, .078, .112), (0, .096, .112), (0, .112, .112), (0, .122, .112)], [.030, .036, .028, .006], .002, 9)
            for k in range(9): a = k*2*pi/9; c.meche([(.036*cos(a+t), .098+.020*t/2.2, .112+.036*sin(a+t)) for t in np.linspace(0, 2.6, 5)], [.004, .015, .017, .013, .004], .003, 4)
        elif genre == 'boucles':   # une grande masse de boucles serrées
            for k in range(230):
                u = (k*.618034) % 1; z = 1-1.72*(k+.5)/230; a = u*2*pi; s = math.sqrt(1-z*z); d = A_((s*cos(a), s*sin(a), z))
                if d[1] < -.42 and d[2] < .50: continue
                R0 = A_((.088, .100, .098)); p = A_((0, .026, .034))+d*R0; L_ = .062+.022*R_.random(); L_ *= .72 if d[2] < -.3 else 1; t0_ = R_.random()*6; e1 = np.cross(d, (0, 0, 1.))+1e-6; e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); c.meche([p+d*L_*t+(e1*cos(t*9+t0_)+e2*sin(t*9+t0_))*.0125*min(1, t*2)+A_((0, 0, -.016*t*t)) for t in np.linspace(0, 1, 7)], [.0095, .0118, .0112, .0060], .0030, 3)
        elif genre == 'folle':   # la tignasse de la novice : des mèches courtes en bataille, une frange
            for k in range(120): a = R_.uniform(-pi, pi); fr = math.exp(-((a-f_+pi) % (2*pi)-pi)**2/.5); meche_(c, a, (1.75-.72*fr)*R_.uniform(.72, 1), .02+.02*R_.random()*(1-fr), .0090, .012, .55, 7, (.012, .016, .036))
            for q in S2: [c.meche([(q*.078, -.030+.012*k, .034), (q*.086, -.034+.012*k, .000), (q*.083, -.044+.014*k, -.036-.008*k)], [.009, .008, .0015], .004) for k in range(3)]
        def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (1+.16*np.sin(a*31+p[:, 2]*40)*np.sin(a*13+p[:, 2]*25+1)+.14*sm((p[:, 2]-.06)/.07))[:, None]*np.ones(3)
        with os_('tete', (lambda V: (IO['buste'], .4*sm((1.46-V[:, 2])/.12))) if genre == 'carre' else None, th): peau(c, 'cheveu', N_(42000 if genre == 'boucles' else 17000, 7500 if genre == 'boucles' else 3600), 1)
def coiffe(v):   # la guimpe et le bandeau de lin serrés sur le visage même, le voile noir par-dessus
    g = v['g']
    with dans_tete(v):
        h = Glaise(g.mn-.02, g.mn+(g.n-1)*g.pas+.02, P_(.0024, .0034)); h.ell((0, .016, .032), (.0850, .1005, .1010), .01); h.ell((0, -.010, -.036), (.0700*v['m'], .0715, .0790), .035); h.ell((0, .02, -.085), (.062, .064, .060), .03); X, Y, Z = np.meshgrid(*h.ax, indexing='ij', sparse=True)
        o = (np.sqrt((X/(.0625*v['m']))**2+((Z+.021)/.0800)**2)-1)*.060; h.D = np.maximum(h.D, np.maximum(-(h.D+.0060), -np.maximum(o, Y-.004))).astype('f4')
        with os_('tete', lambda V: (IO['buste'], .5*sm((1.50-V[:, 2])/.06))): peau(h, 'lin', N_(8000, 2200), 1)
        n, nv = F_(73, 37), F_(44, 20); f = []; RX = A_((.0905, .1070, .1080))
        for j in range(nv):
            s = 3.9*(j/(nv-1))**1.15; ph = min(s, pi/2)+.02; d = max(0, s-pi/2)*.215; am = pi-(pi-2.02)*float(sm((s-.86)/.42))-.20*float(sm((s-1.6)/1.5)); L = []
            for i in range(n):
                a = (-1+2*i/(n-1))*am; k = float(sm(d/.45)); fo = (.003+.012*k)*sin(a*8+.5)*float(sm(d/.12)); r_ = A_((RX[0]+.058*k+fo, RX[1]+.030*k+fo)); L.append((r_[0]*sin(ph)*sin(a), .016+r_[1]*sin(ph)*cos(a), .034+RX[2]*cos(ph)-d-.02*k*cos(a)+.0015*sin(a*5)*sin(ph)))
            f.append(L)
        f = A_(f); no = f-A_((0, .016, .0)); no[..., 2] *= 0; no[..., 2] += np.linspace(.3, 0, nv)[:, None]; no /= np.linalg.norm(no, axis=2)[..., None]+1e-9
        with os_('tete', lambda V: (IO['buste'], .75*sm((1.50-V[:, 2])/.22))): nappe([list(r) for r in f+no*.0040], 'noir', double=True, vers='dehors'); nappe([list(r) for r in f-no*.0010], 'noir2', double=True); [lisr([p+w*.0018 for p, w in zip(f[:, i], no[:, i])], .0032, 'noir', 6, 2) for i in (0, n-1)]
# ——— le corps et les habits
def main_(q, ep, dz=0.):
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('main%d' % b_); k = .92; h = Glaise((sx-.062, -.072, .565), (sx+.062, .062, .840), P_(.0024, .0038)); h.cone((sx, 0, .835), (sx, -.002, .775), .0185, .0190, .01); h.ell((sx+q*.002, -.004, .738), (.0150, .0355, .0430), .016); h.ell((sx-q*.010, -.024, .752), (.0125, .0155, .0260), .012)
    for i, (y, l, r) in enumerate(((-.0270, .076, .0082), (-.0098, .086, .0085), (.0080, .080, .0082), (.0243, .062, .0071))): p = [A_((sx+q*.002, y*.95, .712)), A_((sx+q*.001, y*1.12, .712-l*.42)), A_((sx-q*.007, y*1.16, .712-l*.75)), A_((sx-q*.018, y*1.12, .712-l*.99))]; [h.cone(p[i], p[i+1], r*(1-.09*i), r*(.93-.09*i), .0042) for i in range(3)]
    h.cone((sx-q*.006, -.032, .752), (sx-q*.014, -.049, .718), .0112, .0090, .008); h.cone((sx-q*.014, -.049, .718), (sx-q*.018, -.054, .690), .0090, .0070, .008)
    with os_('avant%d' % b_, None, lambda V: 1-.10*sm((.66-V[:, 2])/.03)[:, None]*A_([-.6, .8, 1.])): peau(h, 'peau', N_(4200, 1100), 1)
def manche(q, ep, m, large=0., m2=None, bord=None, z1=.800, fin=.026):   # la manche : l'épaule, le coude plissé ; large : elle s'évase au poignet
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_); wc = lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062)); a = Glaise((sx-.09, -.09, z1-.02), (sx+.09, .09, 1.42), P_(.0038, .0056)); a.ell((sx-q*.012, .002, 1.350), (.056, .055, .050), .02); a.cone((sx, 0, 1.34), (sx, .004, 1.045), .053, .042, .02); a.cone((sx, .004, 1.045), (sx, 0, z1), .043, fin+.004 if not large else .042, .03); Z = a.ax[2][None, None]; TH = np.arctan2(a.ax[1][None, :, None], a.ax[0][:, None, None]-sx)
    a.D = (a.D+.0034*np.sin(Z*120+2.2*np.sin(TH*2+Z*20))*np.exp(-((Z-1.045)/.07)**2)+.0018*np.sin(Z*70+np.sin(TH+1)*2.)).astype('f4')
    with os_('bras%d' % b_, wc): peau(a, m, N_(4200, 1200), 1)
    if large:
        n = F_(56, 26); f = lambda a_, t, e=0: (sx+(.045+large*t**1.3+e+(.004+.007*t)*t*sin(a_*7+q))*cos(a_), (.045+large*t**1.3+e+(.004+.007*t)*t*sin(a_*7+q))*sin(a_)*1.05+.012*t, 1.02-(1.02-z1+.015)*t-.030*t*t*max(0, sin(a_)))
        with os_('bras%d' % b_, wc): nappe([[f(a_, t) for a_ in np.linspace(0, 2*pi, n+1)] for t in np.linspace(0, 1, F_(13, 7))], m2 or m, vers='dehors'); nappe([[f(a_, t, -.003) for a_ in np.linspace(0, 2*pi, n+1)] for t in np.linspace(.45, 1, 4)], m2 or m, double=True); lisr([f(a_, 1, -.001) for a_ in np.linspace(0, 2*pi, n+1)[::2]], .0030, bord or m2 or m, 5, 2)
def buste_(ep, m, femme=True, gros=1.):
    G.objet('buste'); b = Glaise((-.26, -.21, .90), (.26, .20, 1.50), P_(.0044, .0066)); f = .94 if femme else 1.
    b.ell((0, .004, 1.235), (.148*f*gros, .102*gros, .165), .01); b.ell((0, -.004, 1.03), (.126*gros**1.5, .100*gros**2, .150), .06); b.cone((-ep*.80, .008, 1.352), (ep*.80, .008, 1.352), .046, .046, .05); b.cone((0, .010, 1.36), (0, .006, 1.44), .056, .048, .03)
    if femme: b.ell((-.052, -.070, 1.215), (.056, .046, .055), .035); b.ell((.052, -.070, 1.215), (.056, .046, .055), .035)
    Z = b.ax[2][None, None]; X = b.ax[0][:, None, None]; Y = b.ax[1][None, :, None]; b.D = (b.D+.0022*np.sin(X*70+4*np.sin(Z*12))*np.exp(-((Z-1.04)/.09)**2)+.0015*np.sin(Z*60+X*22)*sm((1.2-Z)/.1)).astype('f4')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))): peau(b, m, N_(6500, 1800), 1)
    return b
def jupe(m, z0, z1, r0, r1, plis=11, m2=None, bord=None, assise=False, e=0., yk=.80, amp=.012, nom='buste'):   # la jupe à plis, qui suit les cuisses
    G.objet(nom); n = F_(120, 52); ph = R_.random()*6
    def f(a, t, d=0.): r = r0+(r1-r0)*t**.85+d; w = amp*(.25+1.2*t)*(sin(a*plis+ph)+.35*sin(a*(plis*2+1)+ph*2))+.004*sin(a*3+t*5); return ((r+w)*cos(a), (r*(yk+.14*t)+w)*sin(a)+.010*t, z0+(z1-z0)*t+.006*sin(a*5)*t)
    def poids(V, haut):   # deux os : le bassin puis la cuisse du côté
        s = V[:, 0] >= 0; o = np.where(s, IO['cuisse1'], IO['cuisse0']); return (o, sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.62)
    As = np.linspace(0, 2*pi, n+1)
    if not assise:
        with os_('bassin', lambda V: poids(V, 0)):
            nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(20, 10))], m, vers='dehors'); nappe([[f(a, t, -.004) for a in As] for t in np.linspace(.6, 1, 4)], m2 or m, double=True)
            if bord: lisr([f(a, 1, -.001) for a in As[::2]], .0034, bord, 5, 2)
    else:   # au piano : chaque moitié plie à la hanche et au genou
        for q, b_ in ((-1, 0), (1, 1)):
            A2 = [a for a in As if cos(a)*q >= -1e-9]; A2 = sorted(A2, key=lambda a: (a-(pi/2 if q > 0 else 0)+pi*(q > 0)) % (2*pi))
            for zz0, zz1, B0, B1, zc, w in ((z0, .52, 'cuisse%d' % b_, 'bassin', .86, 1), (.52, z1, 'cuisse%d' % b_, 'tibia%d' % b_, .445, -1)):
                T = np.linspace((zz0-z0)/(z1-z0), (zz1-z0)/(z1-z0), F_(13, 7)); wf = (lambda V: (IO['bassin'], sm((V[:, 2]-.80)/.10))) if w > 0 else (lambda V, b_=b_: (IO['tibia%d' % b_], sm((.50-V[:, 2])/.11)))
                with os_('cuisse%d' % b_, wf): nappe([[f(a, t) for a in A2]+[(q*.004, f(A2[-1], t)[1]*.5, f(A2[-1], t)[2])] for t in T], m, double=True, vers='dehors')
def souliers(m='soulier', lx=.070, bas='noir'):
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; f = Glaise((q*lx-.06, -.20, -.004), (q*lx+.06, .10, .40), P_(.0045, .007)); f.cone((q*lx, .012, .38), (q*lx, .012, .10), .040, .027, .01); f.ell((q*lx, .030, .040), (.032, .042, .040), .02); f.cone((q*lx, .010, .055), (q*(lx+.010), -.095, .032), .032, .029, .03); f.ell((q*(lx+.011), -.105, .028), (.034, .052, .026), .02); f.D = np.maximum(f.D, .004-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % b_): peau(f, (m, bas), N_(1500, 500), 1, lambda C: (C[:, 2] > .115).astype(int))
def croix(p, h, m, ch=None):   # la croix sur la poitrine, sa cordelière
    x, y, z = p; bx(x-h*.10, x+h*.10, y-.006, y, z-h*.62, z+h*.38, m, .0015); bx(x-h*.30, x+h*.30, y-.007, y, z+h*.02, z+h*.20, m, .0015)
def pose_(v, b, x, z, e=.004): p = surf(b, x, z, e); return p
def croix_devant(b, z, h, m, chaine=None, larg=.055, e=.010, ztop=1.40):
    p = surf(b, 0, z, e); croix(tuple(p), h, m)
    if chaine: [lisr([tuple(p+A_((0, 0, h*.36))), tuple(surf(b, q*larg*.55, z+.075, e)), tuple(surf(b, q*larg, z+.15, e)), (q*.058, -.030, ztop+.01)], .0022, chaine, 5, 5) for q in S2]
def os_de(v, ep, plume=(0, 0, 1.7)):
    TT, TM = v['TT'], v['TM']; e = v['ecart']; O = lambda q: tuple(TT+TM@A_((q*e, v['ye'], v['ze']))); return dict(os=dict(bassin=(0, 0, .86), buste=(0, 0, .97), tete=(0, .006, 1.475), machoire=tuple(TT+TM@A_((0, -.004, -.034))), bras0=(-ep, 0, 1.350), avant0=(-ep, .002, 1.045), bras1=(ep, 0, 1.350), avant1=(ep, .002, 1.045), cuisse0=(-.075, 0, .86), tibia0=(-.075, 0, .445), cuisse1=(.075, 0, .86), tibia1=(.075, 0, .445), oeil0=O(-1), oeil1=O(1), paup0=O(-1), paup1=O(1), plume=plume, cape=(0, .12, 1.34)), taille=1.72)
# ======================================================================= les personnages
def _soeur(o, voile=True, cheveu=None, assise=False, gros=1.):
    v = visage(dict(o, oreilles=not voile)); ep = .156*(1+.5*(gros-1)); cou(v, 'lin' if voile else 'peau'); b = buste_(ep, 'noir', True, gros); jupe('noir', 1.03, .055, .124*gros**1.4, .255*gros, 12, 'noir2', None, assise); souliers()
    for q in S2: manche(q, ep, 'noir', .052, 'noir', 'noir2', .815); main_(q, ep)
    G.objet('buste'); n = F_(72, 36)
    with os_('buste', lambda V: (IO['bras0'], 0*V[:, 0])):   # la guimpe de lin : un grand col rond et lisse, sur les épaules
        def f(a, t, d=0.): r = .047+.105*t; x, y = r*1.24*cos(a), .004+r*(1.04 if sin(a) < 0 else .92)*sin(a); z = 1.452-.030*t-.150*t**2.1*(1-.42*cos(a)**2)-.05*t**3*cos(a)**2; pr = -(.026*gros*t*t if sin(a) < 0 else .004)*abs(sin(a)); return (x, y+pr, z+d)
        As = np.linspace(0, 2*pi, n+1); nappe([[f(a, t, .004) for a in As] for t in np.linspace(0, 1, F_(12, 7))], 'lin', double=True, vers=(0, 0, 1)); lisr([f(a, 1, .003) for a in As[::2]], .0034, 'lin2', 6, 2)
    with os_('buste', lambda V: (IO['bassin'], sm((1.04-V[:, 2])/.05))):   # la cordelière à nœuds, le chapelet, la croix de bois
        R0 = .131*gros**1.45; Y0 = .103*gros**1.9; tresse([(R0*cos(a), Y0*sin(a)-.004, 1.030) for a in np.linspace(0, 2*pi, F_(34, 18))], .0052, 'corde'); [lisr([(R0*.55, -Y0*.92, 1.03), (R0*.62, -Y0-.030, .92), (R0*.60+.012*k, -Y0-.052, .74-.05*k)], .0048, 'corde', 7, 4) for k in (0, 1)]
        if not FOU:
            for k in (0, 1):
                for z in (.90, .84, .78): boule(R0*.60+.008*k, -Y0-.036-(.9-z)*.10, z-.03*k, .0090, 'corde', nu=9, nv=6)
        if not FOU: C = courbe([(-R0*.62, -Y0*.86, 1.025), (-R0*.95, -Y0*.62-.03, .90), (-R0*.98, -Y0*.75-.05, .76), (-R0*.80, -Y0-.045, .70), (-R0*.62, -Y0-.030, .82), (-R0*.45, -Y0*.98, 1.025)], 8); C = C[::F_(1, 3)]; [boule(*p, .0062, 'bois', nu=F_(9, 6), nv=F_(6, 4)) for p in C]; p = C[len(C)//2]; croix((p[0], p[1]-.004, p[2]-.045), .060, 'bois')
    with os_('buste'): p = A_(surf(b, 0, 1.175, 0)); y = -.150*gros; croix((0, y-.004, 1.205), .085, 'bois'); [lisr([(0, y-.006, 1.235), (q*.034, y+.004, 1.278), (q*.050, y+.036, 1.315), (q*.060, y+.060, 1.340)], .0022, 'corde', 5, 5) for q in S2]
    if voile: coiffe(v)
    if cheveu: cheveux(v, cheveu)
    return os_de(v, ep)
def soeura(): return _soeur(dict(sc=1.03, joue=1.12, nez=.80, nezl=.92, levre=1.05, sourire=1.2, oeil=1.06, arc=1.2, ouv=.70))
def soeurb(): return _soeur(dict(sc=1.00, m=.93, joue=.90, nez=1.12, nezl=.92, busque=.7, levre=.86, bouche=1.05, age=.7, menton=.9, arc=1.4, lunettes=True, ouv=.56))
def soeurc(): return _soeur(dict(sc=1.07, m=1.13, joue=1.28, nez=.76, nezl=1.12, levre=1.12, bouche=1.12, sourire=1.5, menton=1.15, sourcil=1.15, ouv=.52), gros=1.13)
def pianiste():
    M_('sourcil', '#d8d2c8', .7, 0, 0, 2); return _soeur(dict(sc=1.00, m=1.0, joue=1.10, nez=1.0, nezl=1.12, levre=.78, bouche=1.12, sourire=1.55, age=1.25, menton=.95, lunettes=True, ouv=.46, sourcil=1.25, cils=False), assise=True)
def soliste(): M_('sourcil', '#1a120e', .7, 0, 0, 0); return _soeur(dict(sc=1.03, m=1.0, joue=1.08, nez=.90, nezl=1.24, levre=1.42, bouche=1.14, sourire=1.25, oeil=1.06, arc=1.5, sourcil=1.15, ouv=.62), False, 'boucles')
def novice():
    v = visage(dict(sc=1.10, zc=1.576, m=.93, joue=1.14, nez=.72, nezl=.88, levre=.95, bouche=.98, sourire=1.35, oeil=1.14, arc=1.1, taches=True, ouv=.78, menton=.86)); ep = .146; cou(v); b = buste_(ep, 'lin', True, .90); jupe('noir', 1.03, .16, .112, .225, 12, 'noir2'); souliers()
    for q in S2: manche(q, ep, 'lin', fin=.024); main_(q, ep)
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):   # la robe chasuble à bretelles, le col rond, les boutons, la petite croix
        d = Glaise(b.mn, b.mn+(b.n-1)*b.pas, b.pas); X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); en = np.minimum(np.maximum(np.abs(X)-.112, Z-1.235-.02*(X/.1)**2), np.maximum(np.abs(np.abs(X)-.078)-.021, Z-1.5)); en = np.where(Y > 0, np.minimum(en, np.maximum(np.abs(X)-.112, Z-1.26)), en); en = np.minimum(en, Z-1.06); d.D = np.maximum(np.maximum(b.D-.0068, -(b.D+.004)), en).astype('f4'); peau(d, 'noir', N_(6000, 1700), 1); tresse([(.119*cos(a), .094*sin(a)-.003, 1.030) for a in np.linspace(0, 2*pi, F_(34, 18))], .0040, 'corde')
    with os_('buste'):
        for q in S2: nappe([[(lambda a, R: (R*cos(a), .008+R*sin(a), 1.452-.004*t-.030*t*t-.016*t*math.exp(-u*5)))(-pi/2+q*(.10+.12*t+2.4*u), .053+.040*t) for u in np.linspace(0, 1, F_(15, 9))] for t in np.linspace(0, 1, 6)], 'lin', double=True, vers=(0, -1, .3))
        [boule(*surf(b, 0, z, .002), .0050, 'lin2', (1, .5, 1), 9, 6) for z in (1.375, 1.335, 1.295)]; croix_devant(b, 1.30, .042, 'or', 'or2', .05, .010, 1.42)
    cheveux(v, 'folle'); return os_de(v, ep)
def _choriste(o, ch, femme):   # la soutane, le surplis blanc plissé et sa dentelle
    v = visage(o); ep = .156 if femme else .176; cou(v); b = buste_(ep, 'lin', femme, 1.03); jupe('noir', .80, .055, .170, .235, 11, 'noir2'); souliers(); jupe('lin', 1.24, .60, .150, .235, 17, 'lin2', 'lin2', amp=.010, yk=.74)
    for q in S2: manche(q, ep, 'lin', .070, 'lin', 'lin2', .845); main_(q, ep)
    G.objet('buste')
    with os_('buste'): tresse([(.062*cos(a), .008+.058*sin(a), 1.436) for a in np.linspace(0, 2*pi, F_(26, 14))], .0055, 'noir'); nappe([[((.060+.012*t)*cos(a), .008+(.056+.012*t)*sin(a), 1.438-.016*t) for a in np.linspace(0, 2*pi, F_(40, 20)+1)] for t in (0, 1)], 'noir', double=True)
    cheveux(v, ch); return os_de(v, ep)
def choristef(): return _choriste(dict(sc=1.02, joue=1.05, nez=.86, nezl=.95, sourire=1.1, arc=1.2), 'carre', True)
def choristeh(): return _choriste(dict(sc=1.06, zc=1.572, m=1.14, menton=1.3, joue=.92, nez=1.15, nezl=1.15, levre=.80, bouche=1.1, homme=True, cils=False, sourcil=1.7, arc=.6, oeil=.94, ouv=.52), 'court', False)
def _enfant(o, ch):   # l'enfant de chœur : l'aube blanche, le camail rouge, le ruban
    v = visage(dict(dict(sc=1.36, zc=1.602, m=.98, joue=1.22, nez=.60, nezl=.88, levre=.92, bouche=.92, sourire=1.3, oeil=1.14, arc=1.0, ouv=.80, menton=.92, crane=1.02), **o)); ep = .150; cou(v); b = buste_(ep, 'lin', False, .98); jupe('lin', 1.05, .10, .130, .250, 14, 'lin2', 'or'); souliers()
    for q in S2: manche(q, ep, 'lin', .050, 'lin', 'or', .815); main_(q, ep)
    G.objet('buste')
    with os_('buste'):
        f = lambda a, t: ((.060+.112*t)*1.16*cos(a), .004+(.060+.082*t)*sin(a)-.010*t*(sin(a) < 0), 1.452-.028*t-.125*t**2.0+.012*t*cos(a*2)-.018*t**4*sin(a)**2); As = np.linspace(0, 2*pi, F_(60, 32)+1); nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(10, 6))], 'ton', double=True, vers=(0, 0, 1)); lisr([f(a, 1) for a in As[::2]], .0036, 'or', 6, 2); tresse([(.064*cos(a), .004+.062*sin(a), 1.452) for a in np.linspace(0, 2*pi, F_(24, 14))], .0055, 'lin'); croix((0, -.150, 1.285), .075, 'or'); [lisr([(0, -.152, 1.312), (q*.045, -.135, 1.370), (q*.062, -.070, 1.440)], .0020, 'or2', 5, 4) for q in S2]
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.10))): tresse([(.134*cos(a), .106*sin(a)-.004, 1.030) for a in np.linspace(0, 2*pi, F_(30, 16))], .0050, 'or'); lisr([(.05, -.112, 1.03), (.06, -.150, .90), (.058, -.170, .74)], .0045, 'or', 6, 4)
    cheveux(v, ch); return os_de(v, ep)
def garcon(): return _enfant(dict(cils=False, sourcil=1.1), 'folle')
def fillette(): return _enfant(dict(arc=1.3), 'carre')
def _prelat(o, papal):   # la soutane à petits boutons, la mozette, la calotte, la croix pectorale ; le rochet de dentelle du cardinal
    T, T2 = ('lin', 'lin2') if papal else ('ton', 'ton2'); v = visage(o); ep = .170; cou(v); b = buste_(ep, T, False, 1.10); jupe(T, 1.02, .055, .148, .245, 10, T2, None, amp=.009); souliers('ton2' if papal else 'soulier')
    if not papal: jupe('lin', 1.02, .62, .156, .232, 15, 'lin2', 'lin2', amp=.007)
    for q in S2: manche(q, ep, T if papal else 'lin', 0 if papal else .022, 'lin', T, .815, .030); main_(q, ep)
    G.objet('buste'); As = np.linspace(0, 2*pi, F_(72, 36)+1); f = lambda a, t: ((.058+.172*t)*1.02*cos(a), .004+(.058+.105*t)*sin(a), 1.452-.030*t-.215*t**2.0+.008*t*sin(a*9)+.03*t*cos(a)**2)
    with os_('buste'):
        nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(14, 8))], T, double=True, vers=(0, 0, 1)); lisr([f(a, 1) for a in As[::2]], .0036, T2, 6, 2); [boule(0, f(-pi/2, t)[1]-.003, f(-pi/2, t)[2], .0050, 'or' if papal else 'ton2', (1, .7, 1), 8, 5) for t in np.linspace(.12, .96, F_(9, 5))]
        nappe([[(.060*cos(a), .006+.058*sin(a), z) for a in np.linspace(0, 2*pi, F_(36, 18)+1)] for z in (1.432, 1.478)], T, double=True); bx(-.016, .016, -.062, -.052, 1.440, 1.480, 'lin', .002); croix((0, -.196, 1.235), .105, 'or'); boule(0, -.205, 1.247, .0065, 'rubis', (1, .6, 1), 9, 6); [lisr([(0, -.196, 1.270), (q*.065, -.170, 1.330), (q*.082, -.090, 1.425)], .0028, 'or', 6, 5) for q in S2]
    with os_('buste', lambda V: (IO['bassin'], sm((1.03-V[:, 2])/.05))):   # la large ceinture moirée et son pan frangé
        g_ = lambda a, z: ((.151+.004*sin(z*180))*cos(a), (.127+.004*sin(z*180))*sin(a), z); nappe([[g_(a, z) for a in np.linspace(0, 2*pi, F_(48, 26)+1)] for z in np.linspace(.975, 1.075, 9)], T2 if papal else 'ton', double=True, vers='dehors'); nappe([[(.055+.030*u, -.133-.10*t**.7, 1.00-.40*t) for u in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], T2 if papal else 'ton', double=True, vers=(0, -1, 0)); [lisr([(.055+.030*u, -.233, .60), (.055+.031*u, -.236, .56)], .0028, 'or', 5, 1) for u in np.linspace(-1, 1, F_(9, 5))]
    cheveux(v, 'pretre')
    with dans_tete(v), os_('tete'), G.at(0, .016, .034, rx=-.22):   # la calotte, à huit côtes
        nappe([[(.1010*sin(p)*cos(a), .1180*sin(p)*sin(a), .1190*cos(p)+.0016*abs(sin(a*4))) for a in np.linspace(0, 2*pi, F_(48, 24)+1)] for p in np.linspace(.01, .80, F_(9, 5))], T, double=True, vers=(0, 0, 1)); lisr([(0, 0, .118), (0, 0, .130)], [.005, .002], T, 6, 2)
    return os_de(v, ep)
def pape(): M_('sourcil', '#e8e4dc', .7, 0, 0, 0); return _prelat(dict(sc=1.05, zc=1.572, m=1.08, menton=1.15, joue=1.12, nez=1.05, nezl=1.12, levre=.70, bouche=1.1, sourire=1.4, homme=True, cils=False, sourcil=1.8, arc=.7, age=1.2, oeil=.94, ouv=.44), True)
def cardinal(): M_('sourcil', '#8a8680', .7, 0, 0, 2); return _prelat(dict(sc=1.06, zc=1.572, m=1.20, menton=1.35, joue=1.20, nez=1.20, nezl=1.30, levre=.80, bouche=1.12, sourire=1.2, homme=True, cils=False, sourcil=1.9, arc=.5, age=.9, oeil=.92, ouv=.46), False)
def pretre():   # l'aube, la chasuble ample à l'orfroi rouge et or, l'étole
    M_('sourcil', '#141010', .7, 0, 0, 0); v = visage(dict(sc=1.05, zc=1.572, m=1.10, menton=1.2, joue=1.02, nez=1.0, nezl=1.35, levre=1.2, bouche=1.12, sourire=1.1, homme=True, cils=False, sourcil=1.5, arc=.8, ouv=.54)); ep = .172; cou(v); b = buste_(ep, 'lin', False, 1.05); jupe('lin', 1.03, .055, .145, .240, 10, 'lin2', None, amp=.009); souliers()
    for q in S2: manche(q, ep, 'lin', .036, 'lin', 'or', .815); main_(q, ep)
    G.objet('buste'); As = np.linspace(0, 2*pi, F_(84, 42)+1)
    def f(a, t, e=0.): r = .058+.20*min(1, t*1.7)+.05*t+e; l = 1.450-.030*t-.72*t**1.35+.40*t*t*cos(a)**2; w = .010*t*sin(a*10); return ((r*.96+w)*cos(a), .004+(r*(.70 if sin(a) < 0 else .62)+w)*sin(a), l)
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.3))):
        nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(22, 11))], 'lin', double=True, vers='dehors'); lisr([f(a, 1) for a in As[::2]], .0045, 'or', 6, 2)
        for a0 in (-pi/2, pi/2): nappe([[f(a0+u*.17*(1.6-.9*t), t, .006) for u in np.linspace(-1, 1, 7)] for t in np.linspace(.02, .985, F_(20, 10))], 'ton', double=True, vers='dehors'); [lisr([f(a0+u*.17*(1.6-.9*t), t, .008) for t in np.linspace(.02, .985, 12)], .0042, 'or', 5, 2) for u in S2]
        for z, t in ((0, .30), (1, .48), (2, .64), (3, .80)): p = f(-pi/2, t, .012); tube([(p[0]+.022*cos(k), p[1]-.004, p[2]+.022*sin(k)) for k in np.linspace(0, 2*pi, 17)], .0028, 'or', 5); bx(-.004, .004, p[1]-.009, p[1]-.003, p[2]-.015, p[2]+.015, 'or', .001); bx(-.015, .015, p[1]-.009, p[1]-.003, p[2]-.004, p[2]+.004, 'or', .001)
        nappe([[((.062+.014*t)*cos(a), .006+(.060+.012*t)*sin(a), 1.462-.020*t) for a in np.linspace(0, 2*pi, F_(36, 18)+1)] for t in (0, 1)], 'or', double=True)
    cheveux(v, 'court'); return os_de(v, ep)
def joueur():   # le joueur n° 1, d'après lui-même : le crâne rasé, les yeux clairs, la moustache et le bouc châtain clair, la chemise de jean ouverte sur un tee-shirt gris, la petite chaîne
    for n, c, ro, et, gr in (('peau', '#efc2a4', .50, 0, 1), ('iris0', '#33423f', .2, 0, 5), ('iris1', '#6f8a83', .2, 0, 5), ('iris2', '#a9c0b4', .2, 0, 5), ('sourcil', '#a5835e', .7, 0, 0), ('poil', '#a98660', .6, 0, 0), ('poil2', '#bd9c74', .6, 0, 0), ('ton', '#4d7396', .85, 1, 3), ('couture', '#a9c1d2', .85, 1, 3), ('nacre', '#e9e6dc', .2, 0, 0), ('gris', '#b9bcbc', .9, 1, 0), ('ton2', '#3f5270', .85, 1, 4), ('soulier', '#a8743f', .55, 0, 0), ('maille', '#c4c7ca', .3, 0, 0)): M_(n, c, ro, .35 if n == 'maille' else 0, et, gr)
    v = visage(dict(sc=1.07, zc=1.576, crane=1.03, ecart=.0325, m=.95, menton=.88, joue=.80, nez=.98, nezl=1.12, levre=.66, bouche=1.10, sourire=.62, oeil=1.0, ouv=.40, sourcil=1.0, arc=.45, sch=-.0070, arcade=0, cils=False, age=0, homme=True, clos=.42, ouverte=.02, barbe=True, rase=True)); M_('levre', '#cb8577', .5, 0, 0, 1); ep = .186; cou(v); b = buste_(ep, 'gris', False, 1.12); pantalon('ton2', .086, 1.0); souliers('soulier', .086)
    for q in S2: manche(q, ep, 'ton', z1=.800, fin=.033); main_(q, ep)
    # la chemise de jean, une vraie épaisseur découpée autour du buste
    G.objet('buste'); h = Glaise((-.27, -.22, .84), (.27, .21, 1.50), .0044 if not FOU else .006); gros = 1.12; h.ell((0, .004, 1.235), (.148*gros, .102*gros, .165), .01); h.ell((0, -.002, 1.00), (.139*gros, .108*gros, .175), .06); h.ell((0, .010, .915), (.158, .123, .150), .06); h.cone((-ep*.80, .008, 1.352), (ep*.80, .008, 1.352), .046, .046, .05); h.cone((0, .012, 1.36), (0, .010, 1.44), .058, .052, .03); [h.ell((q*(ep-.010), .002, 1.346), (.0500, .0500, .0480), .035) for q in S2]
    X = h.ax[0][:, None, None]; Y = h.ax[1][None, :, None]; Z = h.ax[2][None, None]; dv_ = np.where(Y < .02, 1., 0.); D0 = (h.D+dv_*(.0030*np.sin(X*60+5*np.sin(Z*11))*np.exp(-((Z-1.00)/.09)**2)+.0016*np.sin(Z*55+X*30)*sm((1.2-Z)/.1))+(Y > .02)*(.0016*np.cos(X*46)*sm((1.16-Z)/.16)*sm((.16-np.abs(X))/.05))); ou = lambda z: .030+.030*sm((z-.95)/.42)+.010*sm((z-1.36)/.05)
    h.D = np.maximum(np.maximum(np.maximum(D0-.0135, .0040-D0), np.where(Y < .01, (ou(Z)-np.abs(X))*.9, -1.)), np.maximum(.872+.012*np.cos(X*18)-Z, (Z-1.425)-.25*np.maximum(0, Y))).astype('f4')
    pr = lambda V: (np.where(V[:, 2] < 1.12, IO['bassin'], np.where(V[:, 0] > 0, IO['bras1'], IO['bras0'])), np.where(V[:, 2] < 1.12, sm((1.02-V[:, 2])/.12), .92*sm((np.abs(V[:, 0])-.120)/.075)*sm((V[:, 2]-1.20)/.08))); S_ = lambda x, z, e=.0145: tuple(surf(b, x, z, 0)) if False else (x, _yc(D0, h, x, z)-e, z)
    with os_('buste', pr):
        peau(h, 'ton', 12000 if not LEG else 8000 if not FOU else 2600, 1)
        for q in S2:
            for d in (.0055, .0215): lisr([S_(q*(ou(z)+d), z, .0165) for z in np.linspace(.895, 1.395, F_(26, 12))], .0011, 'couture', 4, 2)   # la patte de boutonnage piquée
            for z in np.linspace(.94, 1.34, 5): p = S_(q*(ou(z)+.0130), z, .0150); boule(*p, .0062, 'nacre', (1, .5, 1), F_(12, 7), F_(7, 4)); tube([(p[0]+.0064*cos(a), p[1]-.0004, p[2]+.0064*sin(a)) for a in np.linspace(0, 2*pi, F_(13, 9))], .0008, 'maille', 4)
            K = [(q*x, z) for x, z in ((.062, 1.262), (.100, 1.246), (.140, 1.262))]; bas = [S_(x, z, .0185) for x, z in K]; hau = [S_(q*x, 1.300, .0165) for x in (.062, .100, .140)]; nappe([[tuple(A_(a)*(1-t)+A_(c)*t) for a, c in zip(hau, bas)] for t in np.linspace(0, 1, 4)], 'ton', double=True, vers=(0, -1, 0))   # le rabat de la poche en pointe
            lisr([hau[0], bas[0], bas[1], bas[2], hau[2]], .0011, 'couture', 4, 1); lisr([S_(q*x, 1.180-.012*(1-abs(x-.10)/.04), .0165) for x in (.062, .08, .100, .12, .140)], .0010, 'couture', 4, 1); [lisr([S_(q*x, z, .0165) for z in np.linspace(1.18, 1.30, 5)], .0010, 'couture', 4, 1) for x in (.062, .140)]; boule(*S_(q*.100, 1.256, .0205), .0058, 'nacre', (1, .5, 1), F_(12, 7), F_(7, 4))
            for d in (0, .006): lisr([S_(q*x, 1.330-d-.010*sin((x-.06)*22), .0145) for x in np.linspace(.062, .165, 9)], .0010, 'couture', 4, 1)   # l'empiècement
        B_y = lambda x, z, e=.0160: (x, _yd(D0, h, x, z)+e, z)   # le dos : l'empiècement, le pli creux, l'ourlet piqué
        for d in (0, .006): lisr([B_y(x, 1.318-d-.018*(1-(x/.165)**2)) for x in np.linspace(-.150, .150, F_(23, 11))], .0011, 'couture', 4, 1)
        for x0 in (-.013, .013): lisr([B_y(x0*(1+.6*t), 1.294-.385*t) for t in np.linspace(0, 1, F_(17, 8))], .0010, 'couture', 4, 1)
        for d in (.011, .016): lisr([B_y(x, .872+d+.012*cos(x*18)) for x in np.linspace(-.158, .158, F_(27, 13))], .0010, 'couture', 4, 1)
        nc = F_(40, 20); f_c = lambda a, t: ((.064+.030*t)*cos(a), .010+(.058+.026*t)*sin(a), 1.462-.004*t-.046*t*t+.012*(1-t)*max(0, sin(a))-.022*t*max(0, -sin(a)))   # le col, ses deux pointes
        As = np.linspace(-pi/2+.62, 3*pi/2-.62, nc); nappe([[f_c(a, t) for a in As] for t in np.linspace(0, 1, 5)], 'ton', double=True, vers='dehors')
        for q in S2:
            a0 = -pi/2+q*.62; H_ = [A_(f_c(a0+q*(.45+u*.45), 1)) for u in (1, .5, 0)]; B_ = [A_(f_c(a0+q*u*.62, 0)) for u in (1, .5, 0)]; pt_ = A_(S_(q*.116, 1.322, .0230)); pi_ = A_(S_(q*.054, 1.372, .0215)); rang = []
            for t in np.linspace(0, 1, 7): ha = B_[2]*(1-t)+pi_*t; lo = H_[2]*(1-t)+pt_*t; rang.append([tuple(ha+(lo-ha)*u+A_((0, -.006*sin(pi*u)*(1-.3*t), .003*sin(pi*u)))) for u in np.linspace(0, 1, 6)])
            nappe(rang, 'ton', double=True, vers=(0, -1, 0)); lisr([tuple(A_(x)+A_((0, -.0022, 0))) for x in [q_[0] for q_ in rang[2:]]+rang[-1][1:]+[q_[-1] for q_ in rang[::-1][1:]]], .0010, 'couture', 4, 1)
    with os_('buste'):   # l'encolure en V du tee-shirt, la peau, la chaîne
        nappe([[tuple(surf(b, x*(1-t)*.050, 1.352+.075*(1-(1-t))*0+.075*(1-t)*abs(x)+.060*0, .0030)) for x in np.linspace(-1, 1, 9)] for t in np.linspace(0, 1, 2)], 'gris', double=True, vers=(0, -1, 0))
        V9 = [surf(b, x*.046, 1.355+.072*abs(x), .0040) for x in np.linspace(-1, 1, 15)]; nappe([[tuple(p) for p in V9], [tuple(surf(b, p[0]*.92, 1.430, .0034)) for p in V9]], 'peau', double=True, vers=(0, -1, 0)); lisr([tuple(p) for p in V9], .0032, 'gris', 6, 2)
        C = courbe([(-.062, -.010, 1.440), (-.048, -.066, 1.410), tuple(surf(b, -.024, 1.392, .0095)), tuple(surf(b, 0, 1.384, .0095)), tuple(surf(b, .024, 1.392, .0095)), (.046, -.066, 1.410), (.060, -.010, 1.440)], 9); tresse(C, .0010, 'maille') if not FOU else lisr(C[::4], .0018, 'maille', 4, 1)
    return os_de(v, ep)
def _yd(D, h, x, z):   # le dos de la chemise en (x, z)
    i = (A_([x, z])-h.mn[[0, 2]])/h.pas; a, c = [int(np.clip(round(q), 0, n-1)) for q, n in zip(i, (D.shape[0], D.shape[2]))]; L = D[a, :, c]; w = np.where(L < 0)[0]
    if not len(w) or w[-1]+1 >= len(L): return .1
    j = int(w[-1]); return h.mn[1]+h.pas*(j+L[j]/(L[j]-L[j+1]))
def _yc(D, h, x, z):   # le devant de la chemise en (x, z)
    i = (A_([x, z])-h.mn[[0, 2]])/h.pas; a, c = int(round(i[0])), int(round(i[1])); L = D[a, :, c]; j = int(np.argmax(L < 0)); return h.mn[1]+h.pas*(j-1+L[j-1]/(L[j-1]-L[j])) if j else 0.
# ——— les Parisiens de 1990 : manteau ou veste (teinte 3), pantalon et écharpe (teinte 4)
def pantalon(m, lx=.082, w=1.):
    G.objet('jambes'); h = Glaise((-.24, -.19, .48), (.24, .19, 1.04), P_(.0050, .0075)); h.ell((0, .006, .93), (.150*w, .108*w, .085), .01)
    for q in S2: h.cone((q*lx, 0, .87), (q*lx*1.04, 0, .575), .088*w, .0620*w, .04)
    X = h.ax[0][:, None, None]; Z = h.ax[2][None, None]; h.D = h.D.astype('f4')
    with os_('bassin', lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.90-V[:, 2])/.13)*sm(np.abs(V[:, 0])/.05+.15))): peau(h, m, N_(2600, 800), 1)
    for q in S2:
        b_ = 0 if q < 0 else 1; j = Glaise((q*lx-.10, -.12, .02), (q*lx+.10, .12, .68), P_(.0050, .0075)); j.cone((q*lx*1.04, 0, .64), (q*lx, -.004, .44), .0680*w, .060*w, .01); j.cone((q*lx, -.004, .44), (q*lx, .012, .06), .060*w, .058, .02); Z = j.ax[2][None, None]; Y = j.ax[1][None, :, None]; j.D = np.maximum(j.D+.0030*np.sin(Z*95+Y*20)*(np.exp(-((Z-.44)/.06)**2)+np.exp(-((Z-.10)/.06)**2)), .055-Z).astype('f4')
        with os_('cuisse%d' % b_, lambda V, b_=b_: (IO['tibia%d' % b_], sm((.480-V[:, 2])/.085))): peau(j, m, N_(2000, 700), 1)
def _passant(o, ch, femme, long_=False, echarpe=False, enfant=False):
    M_('ton', '#3d4a63', .82, 0, 1, 3); M_('ton2', '#2a2d38', .85, 0, 1, 4); v = visage(o); ep = .150 if enfant else .158 if femme else .180; cou(v); b = buste_(ep, 'ton', femme, .96 if enfant else 1.0 if femme else 1.10); pantalon('lin' if enfant else 'ton2', .078 if femme else .084, .84 if long_ else .96); souliers('soulier', .078 if femme else .084)
    if enfant: jupe('ton', 1.06, .60, .138, .205, 7, 'ton2', None, amp=.007)
    elif long_: jupe('ton', 1.06, .50, .142, .215, 5, 'ton', None, amp=.006)
    else: jupe('ton', 1.06, .80, .146, .176, 4, 'ton', None, amp=.003)
    for q in S2: manche(q, ep, 'ton', z1=.815, fin=.032); main_(q, ep)
    G.objet('buste')
    with os_('buste'):   # les revers, la chemise, les boutons, le col
        for q in S2: nappe([[surf(b, q*(.006+(.012+.058*t)*u), 1.10+.31*t, .004+.005*sin(pi*u)) for u in np.linspace(0, 1, F_(7, 4))] for t in np.linspace(0, 1, F_(9, 6))], 'ton', double=True, vers=(0, -1, 0))
        nappe([[surf(b, x*(.10+.9*t), 1.16+.25*t, .0028 if not FOU else .0075) for x in np.linspace(-.034, .034, 5)] for t in np.linspace(0, 1, F_(8, 5))], 'lin', double=True, vers=(0, -1, 0)); [boule(*surf(b, .012, z, .004), .0080, 'noir', (1, .5, 1), F_(10, 6), F_(6, 4)) for z in (1.06, .99)]
        nappe([[((.060+.026*t)*cos(a), .008+(.056+.024*t)*sin(a), 1.462-.040*t+.018*(1-t)*max(0, sin(a))) for a in np.linspace(-pi/2+.35, 3*pi/2-.35, F_(36, 18))] for t in np.linspace(0, 1, 4)], 'ton', double=True, vers='dehors')
        if echarpe:
            e = Glaise((-.13, -.17, 1.18), (.13, .12, 1.50), P_(.0045, .0066)); [e.meche([(.066*cos(a+k), .006+.064*sin(a+k)-.006*k, 1.445-.020*k+.006*sin(a*2)) for a in np.linspace(0, 2*pi, 13)], .0215, .010, 3) for k in (0, 1)]; e.meche([(.030, -.075, 1.43), (.040, -.112, 1.36), (.042, -.125, 1.27), (.046, -.128, 1.19)], [.024, .022, .020, .021], .01, 6, plat=(1, .5)); peau(e, 'ton2', N_(3400, 900), 1)
    cheveux(v, ch); return os_de(v, ep)
def passantef(): return _passant(dict(sc=1.02, joue=1.08, nez=.88, nezl=.94, sourire=1.1, arc=1.2, sourcil=.95), 'carre', True, True, True)
def passanteg(): return _passant(dict(sc=1.02, m=.95, joue=1.0, nez=1.02, nezl=.98, sourire=.9, arc=1.35, age=.5, ouv=.55), 'chignon', True, True)
def passantm(): return _passant(dict(sc=1.06, zc=1.572, m=1.12, menton=1.25, joue=.95, nez=1.12, nezl=1.12, levre=.82, bouche=1.08, homme=True, cils=False, sourcil=1.6, arc=.6, oeil=.95, ouv=.54), 'court', False)
def passantv(): return _passant(dict(sc=1.05, zc=1.572, m=1.06, menton=1.15, joue=1.08, nez=1.25, nezl=1.2, busque=.6, levre=.74, bouche=1.08, homme=True, cils=False, sourcil=1.8, arc=.5, age=1.0, lunettes=True, oeil=.92, ouv=.46), 'court', False, True, True)
def voyageur():   # le petit voyageur des étoiles : les cheveux d'or en bataille, le long manteau vert, l'écharpe (le bout qui flotte est fait dans le jeu)
    return _passant(dict(sc=1.36, zc=1.602, m=.98, joue=1.22, nez=.60, nezl=.88, levre=.92, bouche=.92, sourire=1.4, oeil=1.16, arc=1.0, ouv=.80, menton=.92, crane=1.02, cils=False, sourcil=1.0), 'folle', False, False, True, True)
# ---------------------------------------------------------------- 1900 : la dame au grand chapeau, le monsieur en haut-de-forme
def _teteobj(v, f):   # un chapeau, dans le repère de la tête
    G.objet('buste')
    with os_('tete'), dans_tete(v): f()
def dame1900():
    M_('ton', '#7c3f56', .8, 0, 1, 3); M_('ton2', '#f0e6d2', .8, 0, 1, 4); M_('paille', '#e2cfa2', .85, 0, 1); M_('fleurr', '#d8405a', .7, 0, 1); M_('fleurb', '#f6d8dc', .7, 0, 1); M_('feuille', '#3f7a48', .8, 0, 1)
    v = visage(dict(sc=1.03, joue=1.10, nez=.84, nezl=.92, levre=1.12, sourire=1.15, oeil=1.08, arc=1.25, ouv=.60)); ep = .150; cou(v, 'ton2'); b = buste_(ep, 'ton', True, .95); jupe('ton', 1.05, .025, .108, .310, 15, 'ton2', 'ton2', amp=.016); souliers()
    for q in S2:
        manche(q, ep, 'ton', fin=.024); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_); a = Glaise((q*ep-.13, -.13, 1.10), (q*ep+.13, .13, 1.46), P_(.0045, .0066)); a.ell((q*(ep+.012), 0, 1.318), (.086, .082, .092), .02); a.cone((q*(ep+.008), 0, 1.27), (q*ep, 0, 1.13), .070, .047, .03); X, Y, Z = np.meshgrid(*a.ax, indexing='ij', sparse=True); a.D = (a.D+.0042*np.sin(np.arctan2(Y, X-q*ep)*13+Z*14)*np.exp(-((Z-1.30)/.10)**2)).astype('f4')
        with os_('bras%d' % b_): peau(a, 'ton', N_(3400, 900), 1)
        with os_('avant%d' % b_): nappe([[((.027+.024*t)*cos(a_)+q*ep, (.027+.024*t+.003*sin(a_*9))*sin(a_), .845-.050*t) for a_ in np.linspace(0, 2*pi, F_(30, 16))] for t in np.linspace(0, 1, 4)], 'ton2', double=True)
    G.objet('buste')
    with os_('buste'):   # le jabot de dentelle, le col montant, la ceinture, le camée
        for k in range(5): z = 1.385-.052*k; nappe([[(lambda p: (p[0]+0, p[1]-.004-.016*t, p[2]-.040*t-.004*cos(u*26)*t))(surf(b, (.030+.010*t-.002*k)*u, z, .004)) for u in np.linspace(-1, 1, F_(21, 11))] for t in np.linspace(0, 1, 5)], 'ton2', double=True, vers=(0, -1, 0))
        boule(0, -.066, 1.425, .0125, 'or', (1, .5, 1.2), 12, 8); tresse([(.054*cos(a), .006+.052*sin(a), 1.462) for a in np.linspace(0, 2*pi, F_(30, 16))], .0050, 'ton2')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.10))): nappe([[(.118*cos(a), .098*sin(a)-.003, 1.030+.030*t) for a in np.linspace(0, 2*pi, F_(40, 20))] for t in np.linspace(0, 1, 3)], 'ton2', vers='dehors')
    cheveux(v, 'chignon')
    def chapeau():
        with G.at(0, .026, .100, rx=.17, ry=.12):
            f = lambda a, t: (((.075+.128*t)*cos(a)), (.082+.122*t)*sin(a), .012+.022*t*t+.018*t*cos(a*2+.6)); As = np.linspace(0, 2*pi, F_(56, 28)+1); nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(9, 5))], 'paille', double=True, vers=(0, 0, 1)); lisr([f(a, 1) for a in As[::2]], .0040, 'ton', 6, 2)
            lathe(0, 0, .010, [(.086, 0), (.090, .036), (.086, .074), (.066, .094), (0, .100)], 'paille', F_(36, 18)); nappe([[((.090+.002*sin(a*9))*cos(a), (.090+.002*sin(a*9))*sin(a), .012+.030*t) for a in As] for t in (0, .5, 1)], 'ton', vers='dehors')
            for i in range(F_(16, 9)):
                a = -pi*.62+1.9*i/16+.12*sin(i*7); r = .112+.024*sin(i*5); p = (r*cos(a), r*sin(a), .040+.012*sin(i*3)); m = ('fleurr', 'fleurb', 'fleurr')[i % 3]; boule(*p, .0135, m, nu=8, nv=6)
                for k in range(6): q_ = k*pi/3+i; boule(p[0]+.0150*cos(q_), p[1]+.0150*sin(q_), p[2]+.002, .0112, m, (1, 1, .7), 7, 5)
                if i % 2: boule(p[0]*1.22, p[1]*1.22, .034, .016, 'feuille', (1.3, .8, .3), 7, 5)
    _teteobj(v, chapeau)
    with os_('plume'), dans_tete(v):   # la plume d'autruche
        for k in range(F_(40, 18)):
            t = k/F_(39, 17); c = A_((.060-.02*t, .060+.17*t, .150+.075*sin(pi*t*.9)-.05*t*t)); [lisr([c, c+A_((s*.030, .012, .012))*(1-.4*t), c+A_((s*.052, .032, -.012))*(1-.4*t)], [.0040, .0034, .0008], 'ton2', 4, 3) for s in S2]
    return os_de(v, ep, plume=(.02, .06, 1.70))
def monsieur1900():
    M_('ton', '#26262e', .8, 0, 1, 3); M_('ton2', '#5a5a62', .85, 0, 1, 4); M_('soie', '#121216', .30, 0, 1); M_('gilet', '#8a7a52', .75, 0, 1)
    v = visage(dict(sc=1.06, zc=1.572, m=1.08, menton=1.20, joue=1.0, nez=1.15, nezl=1.10, levre=.80, bouche=1.05, sourire=1.1, homme=True, cils=False, sourcil=1.6, arc=.7, oeil=.95, ouv=.54)); ep = .178; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.08); pantalon('ton2', .083, .96); souliers('soulier', .083); jupe('ton', 1.06, .52, .142, .200, 5, 'ton', None, amp=.004)
    for q in S2: manche(q, ep, 'ton', z1=.815, fin=.032); main_(q, ep)
    G.objet('buste')
    with os_('buste'):   # le plastron blanc, le gilet, la lavallière, les revers, la chaîne de montre
        nappe([[surf(b, x*(.10+.9*t), 1.10+.31*t, .0028) for x in np.linspace(-.050, .050, 7)] for t in np.linspace(0, 1, F_(10, 6))], 'gilet', double=True, vers=(0, -1, 0)); nappe([[surf(b, x*t, 1.26+.15*t, .0048) for x in np.linspace(-.034, .034, 5)] for t in np.linspace(.05, 1, F_(7, 5))], 'lin', double=True, vers=(0, -1, 0))
        for q in S2: nappe([[surf(b, q*(.008+(.014+.062*t)*u), 1.10+.31*t, .005+.006*sin(pi*u)) for u in np.linspace(0, 1, F_(7, 4))] for t in np.linspace(0, 1, F_(9, 6))], 'soie', double=True, vers=(0, -1, 0)); boule(q*.022, -.070, 1.430, .017, 'soie', (1.4, .6, .9), 10, 7)
        boule(0, -.074, 1.428, .010, 'soie', nu=8, nv=6); [boule(*surf(b, 0, z, .004), .0052, 'or', (1, .5, 1), 8, 5) for z in (1.22, 1.18, 1.14)]; lisr([surf(b, x, 1.165-.030*(1-(x/.045)**2), .006) for x in np.linspace(-.045, .045, 7)], .0024, 'or', 5, 3)
        nappe([[((.056+.004*t)*cos(a), .006+(.053+.004*t)*sin(a), 1.436+.036*t) for a in np.linspace(-pi/2+.18, 3*pi/2-.18, F_(36, 18))] for t in np.linspace(0, 1, 3)], 'lin', double=True, vers='dehors')
    cheveux(v, 'court')
    def tete_():   # la moustache en croc, le haut-de-forme de soie
        [lisr([(0, -.110, -.034), (q*.018, -.108, -.039), (q*.038, -.094, -.041), (q*.055, -.080, -.030), (q*.060, -.076, -.018)], [.006, .0085, .0075, .0042, .0010], 'cheveu', 8, 5) for q in S2]
        with G.at(0, .016, .092, rx=-.06): lathe(0, 0, .0, [(.088, .008), (.090, .010), (.086, .060), (.088, .120), (.094, .152), (.092, .157), (0, .160)], 'soie', F_(44, 22)); nappe([[((.084+.058*t)*cos(a), (.088+.062*t)*sin(a), .010+.020*t*t*abs(cos(a))**2) for a in np.linspace(0, 2*pi, F_(49, 25))] for t in np.linspace(0, 1, 5)], 'soie', double=True, vers=(0, 0, 1)); lisr([(.142*cos(a), .150*sin(a), .010+.020*abs(cos(a))**2) for a in np.linspace(0, 2*pi, F_(33, 17))], .0032, 'soie', 6, 2); nappe([[(.0905*cos(a), .0905*sin(a), .012+.026*t) for a in np.linspace(0, 2*pi, F_(37, 19))] for t in (0, 1)], 'noir', vers='dehors')
    _teteobj(v, tete_); return os_de(v, ep)
# ---------------------------------------------------------------- le bal musette
def danseuse():
    M_('ton', '#c41e2c', .7, 0, 1, 3); M_('ton2', '#f4efe2', .8, 0, 1, 4); v = visage(dict(sc=1.04, joue=1.06, nez=.84, nezl=.92, levre=1.22, bouche=1.05, sourire=1.4, oeil=1.10, arc=1.3, ouv=.60)); ep = .150; cou(v); b = buste_(ep, 'ton', True, .93); jupe('ton', 1.05, .46, .108, .330, 9, 'ton2', 'ton2', amp=.022); souliers('ton')
    for q in S2:
        main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_); a = Glaise((q*ep-.08, -.08, .78), (q*ep+.08, .08, 1.42), P_(.0038, .0056)); a.cone((q*ep, 0, 1.34), (q*ep, .004, 1.055), .043, .033, .02); a.cone((q*ep, .004, 1.05), (q*ep, 0, .80), .034, .0215, .02); a.ell((q*ep, .003, .97), (.036, .036, .070), .03)
        with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062))): peau(a, 'peau', N_(3000, 900), 1)
        G.objet('jambes'); a = Glaise((q*.072-.08, -.07, .02), (q*.072+.08, .08, .62), P_(.0045, .007)); a.cone((q*.072, 0, .60), (q*.070, .004, .44), .060, .046, .02); a.cone((q*.070, .004, .44), (q*.070, .014, .10), .050, .028, .02); a.ell((q*.070, .022, .32), (.044, .048, .10), .03)
        with os_('tibia%d' % b_, lambda V, b_=b_: (IO['cuisse%d' % b_], sm((V[:, 2]-.42)/.06))): peau(a, 'peau', N_(1500, 500), 1)
        G.objet('bras%d' % b_); a = Glaise((q*ep-.10, -.10, 1.20), (q*ep+.10, .10, 1.46), P_(.0045, .0066)); a.ell((q*(ep-.008), 0, 1.342), (.082, .072, .074), .02)
        with os_('bras%d' % b_): peau(a, 'ton', N_(1800, 600), 1)
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.10))): nappe([[(.120*cos(a), .100*sin(a)-.003, 1.030+.034*t) for a in np.linspace(0, 2*pi, F_(40, 20))] for t in np.linspace(0, 1, 3)], 'ton2', vers='dehors')
    with os_('buste'): [nappe([[(lambda a, R: (R*cos(a), .008+R*sin(a), 1.446-.010*t-.030*t*t))(-pi/2+q*(.14+2.9*u), .056+.046*t) for u in np.linspace(0, 1, F_(17, 9))] for t in np.linspace(0, 1, 5)], 'ton2', double=True, vers=(0, -1, .3)) for q in S2]
    cheveux(v, 'carre'); return os_de(v, ep)
def danseur():
    M_('ton', '#2c3040', .8, 0, 1, 3); M_('ton2', '#3a3230', .85, 0, 1, 4); v = visage(dict(sc=1.06, zc=1.572, m=1.10, menton=1.25, joue=.95, nez=1.10, nezl=1.10, levre=.86, bouche=1.08, sourire=1.35, homme=True, cils=False, sourcil=1.6, arc=.6, oeil=.96, ouv=.54)); ep = .180; cou(v); b = buste_(ep, 'lin', False, 1.08); pantalon('ton2', .084, 1.04); souliers('soulier', .084)
    for q in S2: manche(q, ep, 'lin', z1=.815, fin=.032); main_(q, ep)
    G.objet('buste'); d = Glaise(b.mn, b.mn+(b.n-1)*b.pas, b.pas); X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); en = np.maximum(np.abs(X)-.135, Z-1.40); en = np.where(Y < 0, np.maximum(en, .150*0+(Z-1.24)*.36-np.abs(X)), en); en = np.maximum(en, 1.00-Z); d.D = np.maximum(np.maximum(b.D-.0060, -(b.D+.004)), en).astype('f4')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))): peau(d, 'ton', N_(6000, 1700), 1)
    with os_('buste'):
        [boule(*surf(b, 0, z, .008), .0055, 'noir', (1, .5, 1), 8, 5) for z in (1.20, 1.15, 1.10, 1.05)]; [nappe([[((.056+.020*t)*cos(a), .006+(.053+.022*t)*sin(a), 1.462-.030*t) for a in np.linspace(-pi/2+(.30 if q > 0 else -pi*.98), -pi/2+(pi*.98 if q > 0 else -.30), F_(18, 9))] for t in np.linspace(0, 1, 4)], 'lin', double=True, vers='dehors') for q in S2]
        [boule(q*.020, -.066, 1.440, .013, 'ton', (1.5, .6, 1), 9, 6) for q in S2]; boule(0, -.069, 1.440, .008, 'ton', nu=8, nv=5)
    cheveux(v, 'court')
    def casq():
        with G.at(0, .012, .080, rx=-.10):
            c = Glaise((-.15, -.17, -.05), (.15, .16, .09), P_(.0040, .0058)); c.ell((0, .010, .022), (.116, .122, .034), .02); c.ell((0, .006, -.004), (.090, .100, .030), .02); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = (c.D+.0028*np.abs(np.sin(np.arctan2(Y-.01, X)*4))).astype('f4'); peau(c, 'ton', N_(2600, 800), 1); boule(0, .010, .058, .010, 'ton', (1, 1, .6), 9, 6)
            nappe([[((.090+.030*t*max(0, -sin(a)))*cos(a), .006+(.098+.058*t)*sin(a), -.006-.020*t) for a in np.linspace(-pi+.42, -.42, F_(20, 10))] for t in np.linspace(0, 1, 4)], 'ton', double=True, vers=(0, 0, 1))
    _teteobj(v, casq); return os_de(v, ep)
# ---------------------------------------------------------------- sous les mers
def nemo():   # le capitaine Nemo, d'après le livre : grand, le front large, le regard grave ; la barbe noire striée d'argent, la casquette au nautile d'or, la longue vareuse bleu nuit à double rangée de boutons
    M_('peau', '#d9a987', .5, 0, 0, 1); M_('ton', '#1c2740', .80, 0, 1, 3); M_('ton2', '#151b2c', .82, 0, 1, 4); M_('cheveu', '#1f1a18', .5, 0, 0, 2); M_('argent', '#57524e', .5, 0, 0, 0); M_('poil', '#1f1a18', .6, 0, 0, 0); M_('poil2', '#4a4542', .6, 0, 0, 0); M_('sourcil', '#191513', .6, 0, 0, 0); M_('galon', '#d8a63e', .32, .85, 0, 0); M_('verni', '#0b0b0e', .12, 0, 0, 0); M_('cuir', '#3a2214', .4, 0, 0, 0); M_('soulier', '#141216', .3, 0, 0, 0); M_('iris0', '#1c2630', .2, 0, 0, 5); M_('iris1', '#3f5c74', .2, 0, 0, 5); M_('iris2', '#7d9db4', .2, 0, 0, 5)
    v = visage(dict(sc=1.065, zc=1.580, crane=1.02, ecart=.0332, m=1.05, menton=1.12, joue=.84, nez=1.10, nezl=1.0, busque=.55, levre=.80, bouche=1.0, sourire=.10, oeil=.94, ouv=.345, sourcil=2.0, arc=.18, sch=-.0100, arcade=1.55, cils=False, age=.55, homme=True, ouverte=.02, clos=.45, barbe=True)); ep = .186; cou(v); b = buste_(ep, 'ton', False, 1.13); pantalon('ton2', .086, .98); jupe('ton', 1.07, .50, .150, .212, 6, 'ton2', None, amp=.006)
    G.objet('jambes')
    for q in S2:   # les hautes bottes de cuir noir
        b_ = 0 if q < 0 else 1; j = Glaise((q*.086-.10, -.20, -.005), (q*.086+.10, .12, .47), P_(.0045, .0068)); j.cone((q*.086, .000, .42), (q*.086, .010, .10), .078, .066, .02); j.ell((q*.086, -.040, .040), (.046, .100, .036), .035); j.ell((q*.086, .025, .045), (.043, .048, .045), .02); j.D = np.maximum(np.maximum(j.D, .004-j.ax[2][None, None]), j.ax[2][None, None]-.42).astype('f4')
        with os_('tibia%d' % b_, lambda V, b_=b_: (IO['cuisse%d' % b_], sm((V[:, 2]-.42)/.06))): peau(j, 'soulier', N_(3000, 900), 1); lisr([(q*.086+.0800*cos(a), .000+.0800*sin(a), .418) for a in np.linspace(0, 2*pi, F_(25, 13))], .0045, 'cuir', 6, 2)
    for q in S2:
        manche(q, ep, 'ton', z1=.800, fin=.034); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_)
        with os_('avant%d' % b_):   # le parement et ses galons d'or, la boucle
            nappe([[(sx+(.0435+.003*t+e)*cos(a), .001+(.0435+.003*t+e)*sin(a)*1.04, .905-.090*t) for a in np.linspace(0, 2*pi, F_(37, 19))] for t, e in ((0, -.004), (0, .0025), (.5, .0025), (1, .0025), (1, -.006))], 'ton2', vers='dehors')
            for z in (.892, .879, .866): lisr([(sx+.0470*cos(a), .001+.0488*sin(a), z) for a in np.linspace(0, 2*pi, F_(33, 17))], .0021, 'galon', 5, 2)
            lisr([(sx+q*.0475+q*.001*0, .001+.014*sin(a), .903+.012*(1-cos(a))) for a in np.linspace(0, 2*pi, F_(17, 9))], .0021, 'galon', 5, 2)
        with os_('buste', lambda V, b_=b_: (IO['bras%d' % b_], .55*sm((np.abs(V[:, 0])-.13)/.07))):   # l'épaulette : la patte, le galon, la torsade
            e = lambda u, w: (q*(.092+.112*u), .004+w*(.026+.006*u), 1.4095-.058*u**1.9+.010*(1-(w)**2)); nappe([[e(u, w) for w in np.linspace(-1, 1, F_(9, 5))] for u in np.linspace(0, 1, F_(9, 5))], 'ton2', double=True, vers=(0, 0, 1)); lisr([e(u, 1) for u in np.linspace(0, 1, 6)]+[e(1, w) for w in (.5, 0, -.5)]+[e(u, -1) for u in np.linspace(1, 0, 6)], .0032, 'galon', 6, 2); boule(*e(.10, 0), .0085, 'galon', (1, 1, .6), F_(12, 7), F_(7, 4)); volute_(e(.72, 0), q, .014)
            if not FOU: [lisr([A_(e(1, w))+A_((0, 0, .001)), A_(e(1, w))+A_((q*.010, 0, -.010)), A_(e(1, w))+A_((q*.012, 0, -.034))], .0023, 'galon', 4, 2) for w in np.linspace(-.95, .95, F_(17, 9))]
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):   # le plastron croisé, le passepoil, les deux rangées de boutons, le ceinturon
        L_ = lambda z: .058+.030*sm((z-1.02)/.36); nappe([[surf(b, -L_(z)+2*L_(z)*u, z, .0045+.0035*sin(pi*u)) for u in np.linspace(0, 1, F_(15, 8))] for z in np.linspace(1.045, 1.405, F_(16, 9))], 'ton', double=True, vers=(0, -1, 0))
        lisr([surf(b, L_(z), z, .0050) for z in np.linspace(1.045, 1.405, F_(14, 8))]+[surf(b, x, 1.405+.004*(1-abs(x)/.09), .0050) for x in (.05, 0, -.05)], .0017, 'galon', 5, 2)
        for q in S2:
            for z in np.linspace(1.085, 1.365, 6): p = A_(surf(b, q*(L_(z)-.020), z, .0085)); boule(*p, .0088, 'galon', (1, .55, 1), F_(14, 8), F_(9, 5)); tube([tuple(p+A_((.0092*cos(a), .0015, .0092*sin(a)))) for a in np.linspace(0, 2*pi, F_(15, 9))], .0012, 'galon', 4)
        C_ = lambda t, h: (.153*1.10*cos(t), .004+.121*1.16*sin(t), 1.040+h); R9 = np.linspace(0, 2*pi, F_(57, 29)); nappe([[(C_(t, h)[0]*(1+e), C_(t, h)[1]*(1+e), C_(t, h)[2]) for t in R9] for h, e in ((-.021, -.02), (-.021, .012), (.021, .012), (.021, -.02))], 'cuir', vers='dehors'); p = A_(C_(-pi/2, 0))+A_((0, -.006, 0)); [lisr([tuple(p+A_((.024*k*cos(a), -.002, .019*k*sin(a)))) for a in np.linspace(0, 2*pi, F_(25, 13))], .0028, 'galon', 6, 2) for k in (1, .55)]; volute_(tuple(p+A_((0, -.003, 0))), 1, .012, face=True)
    with os_('buste'):   # le col montant, son galon et ses deux feuilles brodées
        co = lambda a, t, e=0: ((.0665-.0035*t+.016*(1-t)**3+e)*cos(a), .009+(.0615-.0035*t+.016*(1-t)**3+e)*sin(a), 1.398+.069*t+.006*max(0, sin(a))*t); A9 = np.linspace(-pi/2+.02, 3*pi/2-.02, F_(49, 25)); nappe([[co(a, t) for a in A9] for t in np.linspace(0, 1, F_(6, 4))], 'ton2', double=True, vers='dehors'); lisr([co(a, 1, .0005) for a in A9], .0024, 'galon', 6, 1); [lisr([co(-pi/2+q*(.16+.42*u), .42+.20*sin(u*3), .0028) for u in np.linspace(0, 1, 6)], [.0008, .0026, .0010], 'galon', 5, 2) for q in S2]; [boule(*co(-pi/2+q*(.24+.11*k), .42+.20*sin((.24+.11*k-.16)/.42*3)+w*.16, .0030), .0050, 'galon', (.9, .35, .5), F_(8, 5), F_(5, 3)) for q in S2 for k in range(4) for w in S2]
    barbe_(v)
    cheveux(v, 'court')
    def tete_():
        moustache_(); casquette_('ton', True)
    _teteobj(v, tete_); return os_de(v, ep)
def barbe_(v):   # une barbe pleine, mèche après mèche
    g = v['g']; wj = lambda V: (IO['machoire'], (lambda p: sm((-.0625-p[:, 2])/.008)*sm((-p[:, 1]-.012)/.045))(loc(V, v['TM'], v['TT'])))
    def poil_(V, F): p = loc(V[F].mean(1), v['TM'], v['TT']); a = np.arctan2(p[:, 0], -p[:, 1]); return (np.abs(np.abs(p[:, 0])-.017-.10*np.maximum(0, -.09-p[:, 2])) < .0030).__and__(p[:, 2] < -.088).astype(int)
    with dans_tete(v):   # la barbe : pleine, taillée court sur les joues, en pointe carrée sous le menton, mèche après mèche
        c = Glaise((-.108, -.150, -.185), (.108, .060, .030), P_(.0021, .0032)); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); sh = c.D.shape; PP = np.stack(np.meshgrid(*c.ax, indexing='ij'), -1).reshape(-1, 3); Df = tri_(g, PP).reshape(sh); ax_ = np.abs(X)
        jl = -.0420+.0470*sm((ax_-.030)/.044); th = .0038+.0050*sm((-.050-Z)/.030)+.0016*sm((ax_-.05)/.02); zm_ = v.get('zm', -.0665); lev = (np.sqrt((X/(v['bo']*1.02 if 'bo' in v else .0225))**2+((Z-zm_)/(.0078 if 'zm' not in v else .0066))**2)-1)*.008; c.D = np.maximum(np.maximum(Df-th, Z-jl), np.maximum(-lev, Y-.012)).astype('f4'); c.ell((0, -.0640, -.1180), (.0400, .0290, .0330), .018); c.D = np.maximum(c.D, -lev).astype('f4')
        Rb = np.random.default_rng(5)
        for k in range(N_(150, 60)):
            x = (k/(N_(150, 60)-1)*2-1); a = x*1.62; r = 1-abs(x)**2.2*.30; z0 = -.076+.066*abs(x)**1.6+Rb.uniform(-.012, .004); p = A_(surf(g, .0700*sin(a) if abs(x) < .62 else np.sign(x)*(.052+.026*(abs(x)-.62)/.38), z0, .003)) if abs(x) < .80 else A_((np.sign(x)*(.0725+.006*(1-abs(x))), -.030+.045*(abs(x)-.8)/.2, z0)); L9 = (.030+.034*(1-abs(x))**.7)*Rb.uniform(.8, 1.05); d = A_((-x*.32, -.10*(1-abs(x)), -1.)); c.meche([p, p+d*L9*.4+A_((0, -.0035, 0)), p+d*L9*.8+A_((.002*sin(k*2.3), -.002, 0)), p+d*L9*1.08+A_((.003*sin(k*1.7), .002, 0))], [.0030, .0052, .0046, .0010], .0026, 5)
        c.D = np.maximum(c.D, -lev*.9).astype('f4')
    with os_('tete', wj), dans_tete(v): V, F = c.peau(1); V, F = reduire(V, F, N_(12000, 3000)); K = poil_(np.c_[V]@v['TM'].T+v['TT'], F); [G.add(V, F[K == k], m, L=9) for k, m in ((0, 'cheveu'), (1, 'argent')) if (K == k).any()]
    if not FOU:   # poil après poil, par-dessus, quelques fils d'argent
        with os_('tete', wj), dans_tete(v):
            gr_ = lambda p: (lambda n: n/np.linalg.norm(n))(A_([float(tri_(c, (p+e)[None])[0]-tri_(c, (p-e)[None])[0]) for e in np.eye(3)*.003]))
            for i in Rb.permutation(len(V))[:N_(2600, 700)]:
                p = A_(V[i]); x = abs(p[0]); 
                if p[1] > .006 or p[2] < -.142 or (x < .027 and p[2] > (-.0775 if 'zm' not in v else zm_-.0085)): continue
                n = gr_(p)
                if n[2] > .75 or n[2] < -.8 or n[1] > .3: continue
                l = Rb.uniform(.006, .013); d = A_((-p[0]*1.2+Rb.normal()*.10, -.10 if x > .05 else 0, -1.)); d = d-n*(d @ n); d /= np.linalg.norm(d); lisr([p, p+d*l*.5+n*.0013, p+d*l+n*.0004], [.0005, .0008, .0002], 'argent' if Rb.random() < .12+.30*(abs(x-.02) < .008) else 'cheveu', 3, 1)
def moustache_():
    for q in S2:   # la moustache, les pattes, les tempes grises
        m = Glaise((-.060, -.130, -.090), (.060, -.060, -.025), P_(.0016, .0026))
        for k in range(8): t = k/7; m.meche([(q*.0012, -.1055+.001*t, -.0425-.0060*t), (q*.014, -.1060+.001*t, -.0465-.0070*t), (q*(.029+.002*t), -.0945, -.0545-.0060*t), (q*(.0365+.003*t), -.0850, -.0660-.0050*t)], [.0028, .0038, .0034, .0010], .0016, 6)
        peau(m, 'cheveu', N_(2200, 600), 1); [lisr([(q*(.0775+.0010*k), -.030+.009*k, .040), (q*(.0820+.0010*k), -.026+.009*k, .012), (q*(.0800+.0012*k), -.022+.009*k, -.014)], [.0030, .0042, .0016], 'argent' if k % 2 == 0 else 'cheveu', 6, 3) for k in range(5)]
def casquette_(coiffe_, nautile):
    with G.at(0, .006, .066, rx=-.13):   # la casquette de marine
        ov = lambda a, r, z, e=1.13: (r*cos(a), .006+r*e*sin(a), z); A0 = np.linspace(0, 2*pi, F_(61, 31)); nappe([[ov(a, r, z) for a in A0] for r, z in ((.0890, -.012), (.0915, -.006), (.0925, .022), (.0915, .028))], 'ton2', vers='dehors')
        nappe([[(lambda s, r, z: (r*cos(a), .006+r*1.10*sin(a)-.006*z*20*0, z+.018*s*max(0, -sin(a))**1.5))(s, r*(1+.006*sin(a*9)*(r > .1)), z) for a in A0] for r, z, s in ((.0915, .028, 0), (.1010, .040, .35), (.1130, .054, .75), (.1175, .062, .95), (.1140, .070, 1.), (.095, .075, 1.), (.050, .073, .9), (.002, .071, .8))], coiffe_, vers='dehors'); lisr([(.1178*cos(a), .006+.1178*1.10*sin(a), .0615+.0175*max(0, -sin(a))**1.5) for a in A0], .0018, 'ton2', 5, 1)
        for z in (.000, .016): lisr([ov(a, .0935, z) for a in A0], .0022, 'galon', 6, 1)
        if not FOU: [lisr([ov(a, .0940, .002+.012*(i % 2)), ov(a+.055, .0948, .008), ov(a+.11, .0940, .014-.012*(i % 2))], .0014, 'galon', 4, 2) for i, a in enumerate(np.linspace(0, 2*pi, F_(58, 30)))]
        vi = lambda a, t: ((.0905+.004*t)*cos(a)*(1-.02*t), .006+(.1020+.046*t*sin(pi*(a+pi+.0)/pi)**.0*max(0, -sin(a))**.8)*sin(a), -.008-.026*t*max(0, -sin(a))**1.1-.004*t*t); AV = np.linspace(-pi+.30, -.30, F_(29, 15)); nappe([[vi(a, t) for a in AV] for t in np.linspace(0, 1, F_(7, 5))], 'verni', double=True, vers=(0, 0, 1)); lisr([vi(a, 1.0) for a in AV], .0020, 'verni', 6, 1); lisr([(A_(ov(a, .0945, -.004))) for a in np.linspace(-pi+.18, -.18, F_(21, 11))], .0024, 'galon', 6, 1); [boule(*ov(-pi/2+q*1.38, .0950, -.002), .0050, 'galon', nu=F_(10, 6), nv=F_(7, 4)) for q in S2]
        o = A_((0, -.1075, .040)); nautile and volute_(tuple(o), 1, .0175, face=True, e=.0030)
        if not nautile: boule(0, -.1070, .034, .0125, 'noir', (1, .35, 1.1), 14, 9); tresse([(.0135*cos(a), -.1085, .034+.0150*sin(a)) for a in np.linspace(0, 2*pi, F_(20, 12))], .0022, 'galon'); lisr([(0, -.1120, .045), (0, -.1125, .024)], .0018, 'galon', 6, 1); lisr([(q*.0085, -.1115, .031-.007*(1-q*q)) for q in np.linspace(-1, 1, 7)], .0016, 'galon', 5, 2); boule(0, -.1080, .054, .0060, 'galon', (1.3, .5, .8), 10, 6)   # l'insigne : le nautile d'or entre deux rameaux d'algues
        for q in S2:
            T = [(q*(.012+.022*u), -.1055+.0085*u*u*1.6, .024+.026*u**1.2) for u in np.linspace(0, 1, 6)]; lisr(T, [.0020, .0013, .0006], 'galon', 5, 2); [boule(T[i][0]+q*w*.0045, T[i][1]-.0008, T[i][2]+.002-w*.003, .0050, 'galon', (.42, .30, .95), F_(8, 5), F_(6, 4)) for i in range(1, 6) for w in S2]
def tri_(g, P):   # la distance à une argile, lue entre ses cases
    q = (P-g.mn)/g.pas; n = np.array(g.D.shape); ou = ((q < 0) | (q > n-1.001)).any(1); q = np.clip(q, 0, n-1.001); i = q.astype(int); f = q-i; O = 0
    for c in np.ndindex(2, 2, 2): O = O+g.D[tuple((i+c).T)]*np.prod(np.where(np.array(c) == 1, f, 1-f), 1)
    return np.where(ou, .05, O)
def volute_(o, q, r, face=False, e=.0024):   # une petite spirale d'or brodée : la coquille du nautile
    t = np.linspace(0, 1, F_(34, 15)); a = t*2.3*2*pi; k = r*(1-t)**1.2+r*.06; P = [(o[0]+q*k_*cos(b), o[1]-.0010, o[2]+k_*sin(b)) if face else (o[0]+q*k_*cos(b), o[1]+k_*sin(b), o[2]+.0025) for k_, b in zip(k, a)]; lisr(P, [e*.9, e*1.2, e*.8], 'galon', F_(7, 4), 1)
    if face: [lisr([(o[0]+q*kk*cos(b), o[1]-.0012, o[2]+kk*sin(b)), (o[0]+q*kk*.80*cos(b+.28), o[1]-.0016, o[2]+kk*.80*sin(b+.28)), (o[0]+q*kk*.60*cos(b+.22), o[1]-.0012, o[2]+kk*.60*sin(b+.22))], e*.40, 'galon', 4, 2) for b in np.arange(0, 6.2, .62) for kk in (r*(1-b/(2.3*2*pi))**1.2,)]
# ---------------------------------------------------------------- le Titanic, avril 1912 : le commandant, le violoniste, le jeune homme, les deux dames, la fillette
def _galons(q, ep, n, m='galon', fin=.034):
    b_ = 0 if q < 0 else 1; sx = q*ep
    with os_('avant%d' % b_): nappe([[(sx+(.0435+.003*t+e)*cos(a), .001+(.0435+.003*t+e)*sin(a)*1.04, .905-.090*t) for a in np.linspace(0, 2*pi, F_(37, 19))] for t, e in ((0, -.004), (0, .0025), (.5, .0025), (1, .0025), (1, -.006))], 'ton', vers='dehors'); [lisr([(sx+.0472*cos(a), .001+.0490*sin(a), .846+.0135*k) for a in np.linspace(0, 2*pi, F_(33, 17))], .0034, m, 6, 2) for k in range(n)]; nappe([[(sx+(.0375+.001*t)*cos(a), .001+(.0375+.001*t)*sin(a), .818-.016*t) for a in np.linspace(0, 2*pi, F_(29, 15))] for t in (0, 1)], 'lin', double=True)
def _col(noeud, m='noir', casse=True):   # le col blanc casse, le nœud papillon ou la cravate
    nappe([[((.0555+.004*t)*cos(a), .006+(.0525+.004*t)*sin(a), 1.434+.034*t) for a in np.linspace(-pi/2+.20, 3*pi/2-.20, F_(36, 18))] for t in np.linspace(0, 1, 3)], 'lin', double=True, vers='dehors')
    for q in S2: nappe([[(q*(.012+.020*u), -.050-.012*t+.012*u*u, 1.468-.020*t-.006*u) for u in (0, .5, 1)] for t in (0, .5, 1)], 'lin', double=True)
    if noeud:
        for q in S2: nappe([[(q*(.004+.036*u), -.0665-.006*sin(pi*u)-.002*cos(w*2), 1.434+w*(.0065+.0125*u**1.3)) for w in np.linspace(-1, 1, 7)] for u in np.linspace(0, 1, F_(8, 5))], m, double=True); nappe([[(q*(.004+.034*u), -.0615+.003*sin(pi*u), 1.434+w*(.0065+.0125*u**1.3)) for w in np.linspace(-1, 1, 5)] for u in np.linspace(0, 1, 5)], m, double=True)
        boule(0, -.0690, 1.434, .0085, m, (1, .8, 1.05), 10, 7)
def _devant(b, gilet, rev, zb, lar=.076, chale=False):   # le plastron amidonné, le gilet, les revers
    nappe([[surf(b, x*(.10+.9*t), zb+(1.41-zb)*t, .0028) for x in np.linspace(-.054, .054, 9)] for t in np.linspace(0, 1, F_(12, 7))], gilet, double=True, vers=(0, -1, 0)); nappe([[surf(b, x*t, zb+.13+(1.41-zb-.13)*t, .0048) for x in np.linspace(-.036, .036, 7)] for t in np.linspace(.05, 1, F_(9, 5))], 'lin', double=True, vers=(0, -1, 0))
    for q in S2:
        w = (lambda t: .012+.040*sin(pi*min(1, t*1.05))**.8*(1 if chale else .9)+(.012*t if chale else .030*sm((t-.70)/.04)*(1-sm((t-.86)/.10)))); nappe([[surf(b, q*(.006+.050*t**.8+w(t)*u), zb+(1.415-zb)*t, .005+.0065*sin(pi*(.15+.85*u))) for u in np.linspace(0, 1, F_(8, 5))] for t in np.linspace(0, 1, F_(18, 10))], rev, double=True, vers=(0, -1, 0))
def commandant():
    M_('peau', '#eebfa2', .60, 0, 0, 1); M_('ton', '#1b2338', .80, 0, 1, 3); M_('ton2', '#10151f', .82, 0, 1, 4); M_('cheveu', '#e9e5dc', .6, 0, 0, 2); M_('argent', '#fbf9f4', .6, 0, 0, 0); M_('sourcil', '#e2ddd2', .7, 0, 0, 0); M_('poil', '#e9e5dc', .6, 0, 0, 0); M_('poil2', '#fbf9f4', .6, 0, 0, 0); M_('galon', '#d8a63e', .32, .85, 0, 0); M_('verni', '#0b0b0e', .12, 0, 0, 0); M_('soulier', '#141216', .3, 0, 0, 0); M_('blanc', '#f4f1ea', .75, 0, 1, 0); M_('ruban', '#2a5f86', .8, 0, 1, 0); M_('ruban2', '#8e2430', .8, 0, 1, 0)
    v = visage(dict(sc=1.075, zc=1.580, m=1.08, menton=1.12, joue=1.12, nez=1.08, nezl=1.16, levre=.80, bouche=1.0, sourire=.75, oeil=.98, ouv=.50, sourcil=2.0, arc=.6, cils=False, age=.95, homme=True, ouverte=.02, clos=.45, barbe=True)); ep = .186; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.15); pantalon('ton', .086, 1.0); jupe('ton', 1.06, .77, .152, .186, 5, 'ton2', None, amp=.003); souliers('soulier', .086)
    for q in S2: manche(q, ep, 'ton', z1=.815, fin=.034); main_(q, ep); _galons(q, ep, 4)
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        L_ = lambda z: .060+.022*sm((z-1.02)/.30); nappe([[surf(b, -L_(z)+2*L_(z)*u, z, .0045+.0030*sin(pi*u)) for u in np.linspace(0, 1, F_(15, 8))] for z in np.linspace(1.045, 1.300, F_(12, 7))], 'ton', double=True, vers=(0, -1, 0)); lisr([surf(b, L_(z), z, .0052) for z in np.linspace(1.045, 1.300, F_(14, 8))], .0014, 'ton2', 5, 2)
        for q in S2:
            for z in (1.090, 1.170, 1.250): p = A_(surf(b, q*(L_(z)-.022), z, .0090)); boule(*p, .0098, 'galon', (1, .55, 1), F_(14, 8), F_(9, 5)); tube([tuple(p+A_((.0102*cos(a), .0015, .0102*sin(a)))) for a in np.linspace(0, 2*pi, F_(15, 9))], .0013, 'galon', 4)
    with os_('buste'):
        nappe([[surf(b, x*t, 1.285+.125*t, .0042) for x in np.linspace(-.040, .040, 7)] for t in np.linspace(.03, 1, F_(9, 5))], 'lin', double=True, vers=(0, -1, 0)); nappe([[surf(b, x*(.55+.45*(1-t)), 1.300+.110*t, .0085) for x in np.linspace(-.014, .014, 5)] for t in np.linspace(0, 1, 7)], 'noir', double=True, vers=(0, -1, 0)); boule(*surf(b, 0, 1.408, .012), .0095, 'noir', (1.1, .7, 1), 9, 6)
        for q in S2: nappe([[surf(b, q*(.003+.040*t+(.030+.046*sin(pi*min(1, t*.95)))*u), 1.288+.128*t, .0060+.0060*sin(pi*(.15+.85*u))) for u in np.linspace(0, 1, F_(8, 5))] for t in np.linspace(0, 1, F_(13, 7))], 'ton', double=True, vers=(0, -1, 0))
        for k, m in enumerate(('ruban', 'ruban2')):   # les deux médailles
            x = .098+.024*k; nappe([[surf(b, x+u*.0085, 1.272-.030*t, .0075) for u in (-1, 0, 1)] for t in (0, .5, 1)], m, double=True, vers=(0, -1, 0)); p = surf(b, x, 1.230, .0095); boule(*p, .0095, 'galon', (1, .35, 1), 12, 7); [boule(p[0]+.0085*cos(a), p[1]-.001, p[2]+.0085*sin(a), .0032, 'galon', (1, .5, 1), 6, 4) for a in np.arange(5)/5*2*pi+.31]
        _col(False)
    barbe_(v); cheveux(v, 'court')
    def tete_(): moustache_(); casquette_('blanc', False)
    _teteobj(v, tete_); return os_de(v, ep)
def violoniste():
    M_('peau', '#eec0a4', .60, 0, 0, 1); M_('ton', '#24422f', .80, 0, 1, 3); M_('ton2', '#16291e', .45, 0, 1, 4); M_('cheveu', '#cfc2aa', .6, 0, 0, 2); M_('sourcil', '#c2b59c', .7, 0, 0, 0); M_('galon', '#d8a63e', .32, .85, 0, 0); M_('soulier', '#141216', .3, 0, 0, 0)
    v = visage(dict(sc=1.06, zc=1.574, m=1.06, menton=1.12, joue=1.06, nez=1.08, nezl=1.16, levre=.74, bouche=1.06, sourire=1.35, homme=True, cils=False, sourcil=1.3, arc=.8, age=1.25, oeil=.95, ouv=.50, lunettes=True)); ep = .178; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.10); pantalon('ton', .083, .98); jupe('ton', 1.06, .80, .146, .176, 5, 'ton2', None, amp=.003); souliers('soulier', .083)
    for q in S2: manche(q, ep, 'ton', z1=.815, fin=.034); main_(q, ep); _galons(q, ep, 2)
    G.objet('buste')
    with os_('buste'):
        _devant(b, 'ton2', 'ton2', 1.10, chale=True); _col(True); [boule(*surf(b, 0, z, .0055), .0050, 'galon', (1, .5, 1), 8, 5) for z in (1.215, 1.175, 1.135)]; [boule(*surf(b, 0, z, .0075), .0030, 'galon', (1, .5, 1), 7, 4) for z in (1.385, 1.350, 1.315)]
        for q in S2: p = surf(b, q*.072, 1.335, .0135); [lisr([p, (p[0]+.0085*cos(a), p[1]-.0012, p[2]+.0085*sin(a))], [.0030, .0006], 'galon', 5, 1) for a in np.arange(5)/5*2*pi+pi/2]
    cheveux(v, 'pretre'); return os_de(v, ep)
def jeunehomme():
    M_('ton', '#20222b', .8, 0, 1, 3); M_('ton2', '#2f333d', .85, 0, 1, 4); M_('soie', '#15161c', .30, 0, 1); M_('cheveu', '#523a28', .5, 0, 0, 2); M_('sourcil', '#55402c', .7, 0, 0, 2); M_('soulier', '#101014', .22, 0, 0, 0)
    v = visage(dict(sc=1.05, zc=1.572, m=1.04, menton=1.12, joue=1.06, nez=1.0, nezl=1.04, levre=.90, bouche=1.05, sourire=1.4, homme=True, cils=False, sourcil=1.35, arc=.9, oeil=1.02, ouv=.62)); ep = .176; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.05); pantalon('ton2', .082, .94); jupe('ton', 1.06, .80, .142, .172, 5, 'ton', None, amp=.003); souliers('soulier', .082)
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.032); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): nappe([[(sx+(.0365+.001*t)*cos(a), .001+(.0365+.001*t)*sin(a), .822-.018*t) for a in np.linspace(0, 2*pi, F_(29, 15))] for t in (0, 1)], 'lin', double=True); boule(sx+q*.036, -.008, .812, .0045, 'or', nu=7, nv=5)
    G.objet('buste')
    with os_('buste'):
        _devant(b, 'ton2', 'soie', 1.09); _col(True, 'lin2'); [boule(*surf(b, 0, z, .0055), .0046, 'noir', (1, .5, 1), 8, 5) for z in (1.21, 1.17, 1.13)]; [boule(*surf(b, 0, z, .0075), .0028, 'or', (1, .5, 1), 7, 4) for z in (1.385, 1.345)]; lisr([surf(b, x, 1.155-.024*(1-(x/.045)**2), .0065) for x in np.linspace(-.045, .045, 7)], .0018, 'or', 5, 3)
        p = A_(surf(b, .086, 1.352, .016)); boule(*p, .0095, 'lin', nu=9, nv=6); [boule(*(p+A_((.0095*cos(a), -.002, .0095*sin(a)))), .0075, 'lin', (1, .7, 1), 7, 5) for a in np.arange(6)/6*2*pi]   # l'œillet blanc
    cheveux(v, 'court'); return os_de(v, ep)
def _dame12(o, T, T2, hat, sautoir, assise=False):
    M_('ton', T, .8, 0, 1, 3); M_('ton2', T2, .85, 0, 1, 4); M_('cheveu', '#3c281c', .5, 0, 0, 2); M_('sourcil', '#33231a', .7, 0, 0, 2); M_('feutre', '#17171d', .85, 0, 1); M_('soie', '#22222b', .30, 0, 1); M_('perle', '#f4eee2', .2, 0, 0)
    v = visage(o); ep = .150; cou(v, 'lin'); b = buste_(ep, 'ton', True, .96); jupe('ton2', .98, .030, .128, .205, 9, 'ton2', 'ton', assise, amp=.007); jupe('ton', 1.05, .93 if assise else .795, .112, .135 if assise else .172, 7, 'ton2', 'soie', amp=.006); souliers()
    for q in S2:
        manche(q, ep, 'ton', fin=.026); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): nappe([[((.030+.013*t)*cos(a_)+q*ep, (.030+.013*t+.002*sin(a_*11))*sin(a_), .838-.034*t) for a_ in np.linspace(0, 2*pi, F_(34, 18))] for t in np.linspace(0, 1, 4)], 'lin', double=True); [boule(q*ep+q*.030, -.018, z, .0038, 'or', nu=7, nv=5) for z in (.862, .880, .898)]
    G.objet('buste')
    with os_('buste'):   # les fines côtes du corsage, le jabot, le haut col de dentelle, le camée
        for x in np.linspace(-.100, .100, F_(15, 9)): lisr([surf(b, x*(.62+.38*sm((z-1.06)/.2)), z, .0014) for z in np.linspace(1.06, 1.36-.5*abs(x), F_(10, 6))], .0011, 'ton2', 4, 1)
        for k in range(6): z = 1.398-.040*k; nappe([[(lambda p: (p[0], p[1]-.004-.012*t, p[2]-.032*t-.004*cos(u*24)*t))(surf(b, (.034-.003*k+.006*t)*u, z, .004)) for u in np.linspace(-1, 1, F_(21, 11))] for t in np.linspace(0, 1, 5)], 'lin', double=True, vers=(0, -1, 0))
        nappe([[((.0535+.0014*(i % 2)+.003*t)*cos(a), .006+(.0510+.0014*(i % 2)+.003*t)*sin(a), 1.425+.050*t) for i, a in enumerate(np.linspace(0, 2*pi, F_(57, 29)))] for t in np.linspace(0, 1, 4)], 'lin', double=True, vers='dehors'); boule(0, -.062, 1.420, .0125, 'or', (1, .5, 1.25), 14, 9); boule(0, -.0668, 1.420, .0085, 'perle', (1, .35, 1.25), 12, 8)
        for q in S2: nappe([[surf(b, q*(.036+.030*u*(.4+.6*sin(pi*t))), 1.12+.285*t, .0050+.0055*sin(pi*(.15+.85*u))) for u in np.linspace(0, 1, 6)] for t in np.linspace(0, 1, F_(12, 7))], 'soie', double=True, vers=(0, -1, 0))
        if sautoir: P = [surf(b, x, 1.075+1.30*x*x*20, .014) for x in np.linspace(-.108, .108, F_(44, 24))]; [boule(*p, .0042, 'perle', nu=7, nv=5) for p in P if p[2] < 1.40]
    with os_('buste', lambda V: (IO['bassin'], sm((1.03-V[:, 2])/.06))): nappe([[(.117*cos(a), .100*sin(a)-.003, 1.030+.030*t) for a in np.linspace(0, 2*pi, F_(40, 20))] for t in np.linspace(0, 1, 3)], 'soie', vers='dehors'); [boule(*surf(b, .0, z, .010), .0062, 'soie', (1, .6, 1), 9, 6) for z in (1.045, 1.085)]
    cheveux(v, 'chignon')
    def chapeau():
        [lisr([(q*.070, -.052, .058), (q*.092, -.030, .040), (q*.096, .000, .012), (q*.078, .030, -.012)], [.010, .017, .018, .010], 'cheveu', 8, 5) for q in S2]
        with G.at(0, .022, .098, rx=.13 if hat else .16, ry=-.13 if hat else .10):
            As = np.linspace(0, 2*pi, F_(64, 32)+1); f = lambda a, t: ((.078+.140*t)*cos(a), (.084+.134*t)*sin(a), .010+.016*t*t+(.030 if hat else .012)*t*t*cos(a*2+(.4 if hat else 2.6))); nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(10, 6))], 'feutre', double=True, vers=(0, 0, 1)); lisr([f(a, 1) for a in As[::2]], .0036, 'soie', 6, 2)
            lathe(0, 0, .010, [(.088, 0), (.096, .030), (.098, .058), (.088, .080), (.060, .092), (0, .096)], 'feutre', F_(40, 20)); nappe([[((.093+.004*t+.0022*sin(a*7+t*3))*cos(a), (.093+.004*t+.0022*sin(a*7+t*3))*sin(a), .012+.034*t) for a in As] for t in np.linspace(0, 1, 4)], 'soie', vers='dehors')
            if hat:   # la rosace de soie et les plumes noires
                c = A_((.062, -.078, .050)); [nappe([[tuple(c+A_((cos(k*1.05)*r*(1-.2*w*w)-sin(k*1.05)*w*.013, -.010-.010*sin(pi*r/.036), sin(k*1.05)*r+cos(k*1.05)*w*.013))) for w in np.linspace(-1, 1, 5)] for r in np.linspace(.002, .036, 5)], 'soie', double=True) for k in range(6)]; boule(*(c+A_((0, -.020, 0))), .011, 'perle', nu=10, nv=7)
                for k in range(5):
                    a = -.5+.33*k; L9 = .150+.02*(k % 2); Q = [c+A_((.030*t*cos(k), .10*t*L9/.15+.02*t*t, L9*(t*1.0-.42*t*t)))+A_((sin(a)*L9*.75*t, 0, 0)) for t in np.linspace(0, 1, 8)]; lisr([tuple(p) for p in Q], [.0022, .0008], 'feutre', 5, 1)
                    for s_ in S2: nappe([[tuple(Q[i]+A_((s_*.020*w*sin(pi*(.12+.80*i/7))**.6, .004*w, -.010*w))) for w in (0, .5, 1)] for i in range(8)], 'feutre', double=True)
            else: nappe([[(-.030-.050*u, -.092+.040*u*u-.004*sin(pi*w), .030+(.010+.016*u)*(w*2-1)) for w in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 6)], 'soie', double=True); nappe([[(-.030+.044*u, -.094+.020*u*u-.004*sin(pi*w), .030+(.010+.016*u)*(w*2-1)) for w in np.linspace(0, 1, 5)] for u in np.linspace(0, 1, 6)], 'soie', double=True); boule(-.030, -.098, .030, .0105, 'or', (1, .6, 1.1), 12, 8)
    _teteobj(v, chapeau); return os_de(v, ep)
def dame12a(): return _dame12(dict(sc=1.03, joue=1.08, nez=.92, nezl=.94, levre=1.08, sourire=1.0, oeil=1.05, arc=1.2, ouv=.58), '#23252f', '#3a404a', False, False)
def dame12b(): return _dame12(dict(sc=1.02, m=1.03, joue=1.14, nez=.86, nezl=.96, levre=1.05, sourire=1.25, oeil=1.06, arc=1.3, ouv=.58, age=.35), '#1c1e28', '#31353f', True, True, True)
def dame12c(): return _dame12(dict(sc=1.03, joue=1.08, nez=.92, nezl=.94, levre=1.08, sourire=1.0, oeil=1.05, arc=1.2, ouv=.58), '#23252f', '#3a404a', False, False, True)   # la même que dame12a, assise à table
def fillette12():
    M_('ton', '#26304a', .8, 0, 1, 3); M_('ton2', '#a81f30', .6, 0, 1, 4); M_('cheveu', '#33241b', .5, 0, 0, 2); M_('sourcil', '#33241b', .7, 0, 0, 2); M_('soulier', '#15131a', .15, 0, 0, 0)
    v = visage(dict(sc=1.36, zc=1.602, m=.98, joue=1.24, nez=.60, nezl=.88, levre=.95, bouche=.92, sourire=1.0, oeil=1.16, arc=1.25, ouv=.80, menton=.90, crane=1.02)); ep = .150; cou(v); b = buste_(ep, 'ton', False, .97); jupe('ton', 1.05, .40, .124, .285, 13, 'lin2', 'ton2', amp=.012); souliers('soulier', .066, 'lin'); G.objet('jambes')
    for q in S2:
        with os_('cuisse%d' % (0 if q < 0 else 1), lambda V, q=q: (IO['tibia%d' % (0 if q < 0 else 1)], sm((.480-V[:, 2])/.085))): lathe(q*.066, .012, 0, [(.0400, .36), (.0385, .42), (.0430, .47), (.0410, .50), (.0500, .60), (.0600, .74)], 'lin', F_(26, 14))
        with os_('tibia%d' % (0 if q < 0 else 1)): lisr([(q*.066+.034*cos(a), -.036+.010*sin(a)-.012*sin(a), .078+.012*sin(a)) for a in np.linspace(pi, 2*pi, 9)], .0055, 'soulier', 6, 2)
    for q in S2:
        manche(q, ep, 'ton', .012, 'ton', 'lin2', .825); main_(q, ep)
    G.objet('buste'); As = np.linspace(0, 2*pi, F_(97, 49))
    with os_('buste'):   # le grand col de dentelle festonné, ses jours
        f = lambda a, t: ((.058+.112*t+.006*t*abs(sin(a*9)))*1.10*cos(a), .004+(.058+.086*t+.006*t*abs(sin(a*9)))*sin(a)-.012*t*(sin(a) < 0), 1.452-.026*t-.105*t**2.0+.012*t*cos(a*2)-.014*t**4*sin(a)**2); nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(10, 6))], 'lin', double=True, vers=(0, 0, 1)); lisr([f(a, 1) for a in As], .0026, 'lin2', 5, 1); lisr([f(a, .62) for a in As[::2]], .0016, 'lin2', 4, 1)
        if not FOU: [boule(*(A_(f(a, t))+A_((0, -.001 if sin(a) < 0 else .001, .0016))), .0042, 'lin2', (1, .8, .6), 7, 4) for t, n in ((.80, 36), (.40, 24)) for a in np.arange(n)/n*2*pi]
        tresse([(.0600*cos(a), .004+.0580*sin(a), 1.453) for a in np.linspace(0, 2*pi, F_(24, 14))], .0040, 'lin')
    with os_('buste', lambda V: (IO['bassin'], sm((1.03-V[:, 2])/.06))):   # la ceinture de soie rouge et son grand nœud
        nappe([[((.130+.002*sin(z*300))*cos(a), (.107+.002*sin(z*300))*sin(a)-.002, z) for a in np.linspace(0, 2*pi, F_(48, 26))] for z in np.linspace(1.012, 1.062, 7)], 'ton2', vers='dehors')
        for q in S2: nappe([[(q*(.006+.082*u), .112+.020*sin(pi*u)+.006*cos(w*2), 1.040+w*(.010+.034*sin(pi*(.10+.72*u)))+.010*u) for w in np.linspace(-1, 1, 7)] for u in np.linspace(0, 1, F_(9, 6))], 'ton2', double=True); nappe([[(q*(.010+.036*t)+w*.018, .118+.030*t+.006*sin(w*3+t*5), 1.030-.260*t) for w in (-1, -.3, .3, 1)] for t in np.linspace(0, 1, 7)], 'ton2', double=True)
        boule(0, .120, 1.040, .015, 'ton2', (1, .7, 1.1), 10, 7)
    cheveux(v, 'carre'); return os_de(v, ep)
def marin():   # le petit garçon de 1900 en costume marin : la vareuse blanche, le grand col bleu à trois galons, le nœud rouge, le pantalon bleu, le béret à pompon
    M_('ton', '#f1ece0', .8, 0, 1, 3); M_('ton2', '#26345c', .8, 0, 1, 4); M_('pant', '#2a3658', .82, 0, 1, 4); M_('noeud', '#c01f2c', .5, 0, 1); M_('gal', '#ffffff', .7, 0, 0); M_('cheveu', '#5a3a22', .5, 0, 0, 2); M_('sourcil', '#4a2f1c', .7, 0, 0, 2); M_('soulier', '#17131a', .16, 0, 0, 0)
    v = visage(dict(sc=1.46, zc=1.614, m=1.0, joue=1.28, nez=.64, nezl=.95, levre=.92, bouche=.96, sourire=1.4, oeil=1.12, arc=1.2, ouv=.76, menton=.92, crane=1.02, cils=False, sourcil=1.1)); ep = .152; cou(v); b = buste_(ep, 'ton', False, 1.0); pantalon('pant', .078, .92); souliers('soulier', .078)
    jupe('ton', 1.07, .905, .150, .178, 16, None, None, amp=.003)
    for q in S2:
        manche(q, ep, 'ton', 0, 'ton', 'ton2', .825); main_(q, ep)
    G.objet('buste'); As = np.linspace(-pi*.30, pi*1.30, F_(84, 42))
    with os_('buste'):   # le grand col : rond devant en pointe, carré dans le dos
        def f(a, t):
            d = max(0., sin(a)); k = max(abs(cos(a)), abs(sin(a)))**(-.8*d*t); return ((.058+.118*t)*1.08*k*cos(a), .004+(.057+.080*t)*k*sin(a)-.010*t*(sin(a) < 0), 1.454-.024*t-(.095+.070*d)*t**2.0-.10*t*max(0., -sin(a))**3)
        nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(12, 7))], 'ton2', double=True, vers=(0, 0, 1)); [lisr([A_(f(a, t))+A_((0, 0, .0016)) for a in As], .0022, 'gal', 5, 1) for t in (.93, .82, .71)]
        nappe([[(x_*(1-t)*.98, -.076-.050*t**.6, 1.432-.115*t) for x_ in np.linspace(-.052, .052, 9)] for t in np.linspace(0, 1, 7)], 'gal', double=True, vers=(0, -1, 0))
        boule(0, -.150, 1.292, .018, 'noeud', (1, .7, 1.1), 12, 8)
        for q in S2: nappe([[(q*(.008+.070*u), -.150-.016*sin(pi*u), 1.292+w*(.008+.030*sin(pi*(.12+.72*u)))+.006*u) for w in np.linspace(-1, 1, 7)] for u in np.linspace(0, 1, F_(9, 6))], 'noeud', double=True); nappe([[(q*(.010+.034*t)+w*.018, -.152-.012*sin(pi*t)+.004*sin(w*3+t*5), 1.284-.150*t) for w in (-1, -.3, .3, 1)] for t in np.linspace(0, 1, 7)], 'noeud', double=True)
    cheveux(v, 'court')
    def beret():
        Q = np.linspace(0, 2*pi, F_(60, 30)+1); H = lambda a, r, z: (r*.96*cos(a), r*1.10*sin(a), z)
        nappe([[H(a, r, z) for a in Q] for r, z in ((.1085, .034), (.1110, .050), (.1100, .068))], 'gal', double=True, vers='dehors'); nappe([[H(a, r*(1+.012*sin(a*14)*(r > .11)), z) for a in Q] for r, z in ((.1100, .068), (.128, .074), (.143, .088), (.141, .103), (.112, .117), (.070, .125), (.030, .127), (.001, .127))], 'ton2', double=True, vers=(0, 0, 1)); lisr([H(a, .1122, .051) for a in Q[::2]], .0060, 'noeud', 6, 1)
        [boule(.016*sin(i*2.4)*sqrt_(i/26), .016*cos(i*2.4)*sqrt_(i/26), .135+.010*(1-i/26), .0085, 'noeud', nu=7, nv=5) for i in range(26)]; [nappe([[(q*.012+w*.010+.010*t*q, .114+.018*t, .046-.110*t) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'ton2', double=True) for q in S2]
    _teteobj(v, beret); return os_de(v, ep)
sqrt_ = math.sqrt
# ---------------------------------------------------------------- Jules Verne, d'après le bonhomme dessiné pour le jeu : les boucles blanches, la moustache en guidon, la grande redingote noire, le gilet bordeaux, la ceinture d'explorateur
def verne():
    M_('peau', '#f0c2a2', .60, 0, 0, 1); M_('ton', '#1c1f2a', .82, 0, 1, 3); M_('ton2', '#6e1a2c', .62, 0, 1, 4); M_('soie', '#14151d', .30, 0, 1); M_('pant', '#5a5c66', .8, 0, 1); M_('cheveu', '#f1eee8', .6, 0, 0, 2); M_('argent', '#ffffff', .6, 0, 0, 0); M_('sourcil', '#eeeae2', .7, 0, 0, 0); M_('poil', '#f1eee8', .6, 0, 0, 0); M_('poil2', '#ffffff', .6, 0, 0, 0); M_('galon', '#d8a63e', .30, .9, 0, 0); M_('soulier', '#17141a', .16, 0, 0, 0); M_('cuir', '#7a4526', .5, 0, 0, 0); M_('cuir2', '#5a3018', .5, 0, 0, 0); M_('papier', '#efe3c6', .85, 0, 0, 0); M_('cadran', '#fbf8ee', .3, 0, 0, 0); M_('rosette', '#c81e24', .6, 0, 0, 0); M_('encre', '#2f4678', .5, 0, 0, 0)
    v = visage(dict(sc=1.10, zc=1.586, crane=1.03, m=1.06, menton=1.10, joue=1.22, nez=1.0, nezl=1.28, levre=.80, bouche=1.0, sourire=1.35, oeil=1.08, ouv=.50, sourcil=2.1, arc=1.25, cils=False, age=.80, homme=True, ouverte=.03, barbe=True)); ep = .184; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.13); pantalon('pant', .086, 1.0); souliers('soulier', .086)
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.034); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_)
        with os_('avant%d' % b_):   # la manchette, son bouton d'or, le parement
            nappe([[(sx+(.0378+.001*t)*cos(a), .001+(.0378+.001*t)*sin(a), .824-.020*t) for a in np.linspace(0, 2*pi, F_(29, 15))] for t in (0, 1)], 'lin', double=True); boule(sx+q*.0385, -.008, .812, .0050, 'galon', nu=8, nv=5)
            lisr([(sx+.0440*cos(a), .001+.0455*sin(a), .880) for a in np.linspace(0, 2*pi, F_(33, 17))], .0024, 'soie', 5, 2); [boule(sx+q*.0425, .022+.0*z, z, .0048, 'galon', nu=7, nv=5) for z in (.840, .858)]
    # la redingote : les longues basques, ouvertes devant, jusqu'aux genoux
    ph = 1.3; ouv = .46
    def bas(a, t, d=0.): r = .162+.046*t**.9+d; w = .006*(.2+1.1*t)*(sin(a*6+ph)+.4*sin(a*13)); f = max(0, 1-abs(a+pi/2)/1.3) if a < pi/2 else 0; return ((r+w)*cos(a), (r*(.82+.12*t)+w)*sin(a)+.012*t, 1.055-.500*t+.004*sin(a*5)*t)
    poids = lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.55); G.objet('buste')
    with os_('bassin', poids):
        o_ = lambda t: ouv*(.55+.75*t); A9 = lambda t: np.linspace(-pi/2+o_(t), 3*pi/2-o_(t), F_(84, 40)); T9 = np.linspace(0, 1, F_(18, 9)); nappe([[bas(a, t) for a in A9(t)] for t in T9], 'ton', vers='dehors'); nappe([[bas(a, t, -.005) for a in A9(t)] for t in T9], 'soie', double=True)
        for k in (0, -1): lisr([bas(A9(t)[k], t, -.002) for t in T9], .0042, 'ton', 6, 2)
        lisr([bas(a, 1, -.002) for a in A9(1)[::2]], .0038, 'ton', 6, 2)
        for q in S2: lisr([bas(pi/2+q*.16, t, .0035) for t in np.linspace(0, .98, 8)], .0016, 'soie', 5, 2); boule(*bas(pi/2+q*.30, .015, .006), .0085, 'galon', (1, .6, 1), 9, 6)   # la fente du dos, ses deux boutons
    with os_('bassin'): nappe([[(.138*cos(a), .112*sin(a)-.002, 1.00-.13*t) for a in np.linspace(-pi/2-.75, -pi/2+.75, 13)] for t in (0, .5, 1)], 'pant', double=True)
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        _devant(b, 'ton2', 'soie', 1.055); [boule(*surf(b, 0, z, .0060), .0058, 'galon', (1, .55, 1), 9, 6) for z in (1.255, 1.215, 1.175, 1.135, 1.095)]
        lisr([surf(b, x, 1.165-.030*(1-(x/.050)**2), .0072) for x in np.linspace(-.050, .050, 9)], .0019, 'galon', 5, 3)
        p = A_(surf(b, -.098, 1.330, .0145)); boule(*p, .0080, 'rosette', (1, .6, 1), 10, 7); p = surf(b, .098, 1.300, .010); [nappe([[(p[0]+(u-.5)*.040+k*.006, p[1]-.004-.002*k, p[2]+t*(.018+.010*sin(pi*u)+.006*k)) for u in np.linspace(0, 1, 6)] for t in (0, .5, 1)], 'lin', double=True) for k in (0, 1)]
    with os_('buste'): _col(True, 'soie')
    with os_('bassin'):   # la ceinture d'explorateur : la boucle, la boussole, la sacoche aux cartes roulées, la longue-vue, la trousse aux crayons
        C_ = lambda t, h, e=0.: ((.163+e)*cos(t), .002+(.132+e)*sin(t), 1.030+h+.004*sin(t)); R9 = np.linspace(0, 2*pi, F_(61, 31)); nappe([[C_(t, h, e) for t in R9] for h, e in ((-.019, -.006), (-.019, .004), (.019, .004), (.019, -.006))], 'cuir', vers='dehors'); [lisr([C_(t, h, .0045) for t in R9], .0014, 'papier', 4, 1) for h in (-.014, .014)]
        o = C_(-pi/2+.10, 0, .006); bx(o[0]-.024, o[0]+.024, o[1]-.006, o[1]+.002, 1.004, 1.052, 'galon', .003); bx(o[0]-.015, o[0]+.015, o[1]-.009, o[1]-.004, 1.014, 1.042, 'cuir2', .002); bx(o[0]-.002, o[0]+.018, o[1]-.012, o[1]-.007, 1.025, 1.031, 'galon', .001)
        o = A_(C_(-pi/2-.40, -.030, .012)); boule(*o, .030, 'galon', (1, .34, 1), 20, 10); boule(o[0], o[1]-.005, o[2], .0245, 'cadran', (1, .32, 1), 18, 8); tube([tuple(o+A_((.029*cos(a), -.004, .029*sin(a)))) for a in np.linspace(0, 2*pi, F_(29, 15))], .0030, 'galon', 6); lisr([tuple(o+A_((0, -.0135, -.017))), tuple(o+A_((0, -.0140, .017)))], [.0004, .0024, .0004], 'encre', 5, 3); tube([tuple(o+A_((.008*cos(a), 0, .036+.008*sin(a)))) for a in np.linspace(0, 2*pi, 13)], .0020, 'galon', 5)
        for a0, l, h, k_ in ((pi+.42, .060, .080, 1), (-.62, .036, .066, 0)):
            x, y, _ = C_(a0, 0, .026)
            with G.at(x, y, 0, rz=a0+pi/2):
                bx(-l, l, -.022, .024, .945, .945+h+.02, 'cuir', .008); bx(-l-.003, l+.003, -.027, .026, .945+h*.55, .945+h+.026, 'cuir2', .007); bx(-.009, .009, -.033, -.024, .945+h*.46, .945+h*.70, 'galon', .002); lisr([(-l-.001, -.028, .945+h*.56), (l+.001, -.028, .945+h*.56)], .0014, 'papier', 4, 2)
                if k_:
                    for i, (u, w, z) in enumerate(((-.034, .06, .150), (-.008, -.05, .185), (.022, .10, .135), (.040, -.02, .165))): tube([(u+w*t*.4, .002+.006*(i % 2), .99+z*t) for t in (0, .5, 1)], .0095, 'papier', 10); tube([(u+w*.4*.98, .002+.006*(i % 2), .99+z*t) for t in (.97, 1.003)], .0060, 'cuir2', 8); i % 2 or tube([(u+w*t*.4, .002+.006*(i % 2), .99+z*t) for t in (.62, .68)], .0106, 'rosette', 10)
                else: [tube([(u, 0, 1.0), (u+.004*i, 0, 1.065+.012*i)], .0052, m, 7) for i, (u, m) in enumerate(((-.018, 'encre'), (-.004, 'rosette'), (.010, 'galon')))]
        x, y, _ = C_(-.98, 0, .024)
        with G.at(x, y, 1.0, ry=.16, rx=.10): [tube([(0, 0, z0), (0, 0, (z0+z1)/2), (0, 0, z1)], r, m, 16) for z0, z1, r, m in ((-.150, -.060, .0215, 'galon'), (-.062, .030, .0185, 'cuir2'), (.028, .092, .0150, 'galon'), (-.156, -.146, .0245, 'galon'), (-.064, -.054, .0232, 'galon'), (.088, .098, .0178, 'galon'))]
    barbe_(v)
    # les boucles blanches : le front haut, une couronne qui mousse, de grosses mèches roulées sur les tempes et la nuque
    with dans_tete(v):
        c = Glaise((-.17, -.17, -.20), (.17, .19, .21), P_(.0028, .0042)); c.ell((0, .024, .034), (.0855, .1000, .0990), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.078-(Y+.070)*.95-Z)*.72).astype('f4'); Rk = np.random.default_rng(8)
        for k in range(F_(150, 96)):
            u = (k*.618034) % 1; n_ = F_(150, 96); z = 1-1.45*(k+.5)/n_; a = u*2*pi; s = math.sqrt(1-z*z); d = A_((s*cos(a), s*sin(a), z))
            if d[1] < -.30 and d[2] < .62-.35*abs(d[0]) or d[1] < -.05 and d[2] < -.12: continue
            p = A_((0, .026, .036))+d*A_((.084, .098, .096)); L_ = Rk.uniform(.026, .040)*(1.15 if abs(d[2]) < .45 else .95); e1 = np.cross(d, (0, 0, 1.))+1e-6; e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); t0_ = Rk.random()*6; s_ = 1 if Rk.random() > .5 else -1; r_ = Rk.uniform(.011, .016)
            c.meche([p+d*L_*(.25+.75*sin(t*1.9))+(e1*cos(t*4.6*s_+t0_)+e2*sin(t*4.6*s_+t0_))*r_*(1-.35*t)+A_((0, .006*t, .004*t)) for t in np.linspace(0, 1, 8)], [.0100, .0112, .0100, .0060, .0020], .0030, 5)
        for q in S2: c.meche([(q*.079, -.030, .040), (q*.083, -.020, .016), (q*.080, -.022, -.006)], [.010, .010, .004], .006)
        def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (.97+.10*np.sin(a*31+p[:, 2]*90)*np.sin(a*13+p[:, 2]*55+1))[:, None]*np.ones(3)
        with os_('tete', None, th): peau(c, 'cheveu', N_(30000, 6500), 1)
    def tete_():   # la moustache en guidon, ses pointes relevées
        for q in S2:
            m = Glaise((-.090, -.140, -.090), (.090, -.040, -.010), P_(.0016, .0026))
            for k in range(8): t = k/7; m.meche([(q*.0010, -.1080+.001*t, -.0420-.0055*t), (q*.016, -.1090+.001*t, -.0480-.0075*t), (q*(.036+.002*t), -.1000, -.0560-.0050*t), (q*(.054+.001*t), -.0885, -.0500-.0030*t), (q*(.0625+.001*t), -.0830, -.0370-.0010*t)], [.0032, .0050, .0046, .0028, .0007], .0018, 7)
            peau(m, 'argent', N_(2600, 700), 1)
    _teteobj(v, tete_); return os_de(v, ep)
# ---------------------------------------------------------------- la place des Vosges : Victor Hugo, Léopoldine, Adèle, la marchande de livres, la fleuriste
def hugo():   # le vieux poète : la barbe et les cheveux blancs taillés court, le front haut, la redingote noire, le gilet, la chaîne de montre
    M_('peau', '#eab896', .60, 0, 0, 1); M_('ton', '#1b1c22', .84, 0, 1, 3); M_('ton2', '#3b3a40', .75, 0, 1, 4); M_('soie', '#101116', .30, 0, 1); M_('pant', '#4a4a50', .8, 0, 1); M_('cheveu', '#ece8e0', .6, 0, 0, 2); M_('argent', '#ffffff', .6, 0, 0, 0); M_('sourcil', '#b9b3a8', .7, 0, 0, 0); M_('poil', '#ece8e0', .6, 0, 0, 0); M_('poil2', '#ffffff', .6, 0, 0, 0); M_('galon', '#d8a63e', .30, .9, 0, 0); M_('soulier', '#141216', .16, 0, 0, 0)
    v = visage(dict(sc=1.09, zc=1.582, crane=1.05, m=1.08, menton=1.12, joue=1.12, nez=1.06, nezl=1.16, levre=.78, bouche=.98, sourire=.75, oeil=.98, ouv=.40, sourcil=1.9, arc=.7, arcade=1.25, cils=False, age=1.0, homme=True, ouverte=.02, barbe=True)); ep = .186; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.13); pantalon('pant', .086, 1.0); souliers('soulier', .086); jupe('ton', 1.07, .53, .150, .215, 6, 'soie', None, amp=.005)
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.034); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_)
        with os_('avant%d' % b_): nappe([[(sx+(.0378+.001*t)*cos(a), .001+(.0378+.001*t)*sin(a), .824-.020*t) for a in np.linspace(0, 2*pi, F_(29, 15))] for t in (0, 1)], 'lin', double=True); lisr([(sx+.0440*cos(a), .001+.0455*sin(a), .880) for a in np.linspace(0, 2*pi, F_(33, 17))], .0024, 'soie', 5, 2); [boule(sx+q*.0425, .022, z, .0048, 'soie', nu=7, nv=5) for z in (.840, .858)]
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        _devant(b, 'ton2', 'soie', 1.055); [boule(*surf(b, 0, z, .0060), .0055, 'soie', (1, .55, 1), 9, 6) for z in (1.255, 1.215, 1.175, 1.135, 1.095)]; lisr([surf(b, x, 1.165-.030*(1-(x/.050)**2), .0072) for x in np.linspace(-.050, .050, 9)], .0019, 'galon', 5, 3)
    with os_('buste'): _col(True, 'soie')
    barbe_(v)
    with dans_tete(v):   # les cheveux blancs, épais, rejetés en arrière
        c = Glaise((-.17, -.16, -.20), (.17, .19, .20), P_(.0026, .0042)); c.ell((0, .022, .032), (.0850, .1010, .1000), .01); c.ell((0, .044, .030), (.0865, .0930, .0940), .02); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074-(Y+.075)*.92-Z)*.74).astype('f4'); Rk = np.random.default_rng(4)
        for k in range(F_(84, 50)):
            u = -1+2*((k*.618034) % 1); h = Rk.uniform(-.006, .010); w = .010*sin(k*3.1); c.meche([(u*.066+w*.3, -.066+.030*u*u, .086-.022*u*u), (u*.079+w, -.052+.030*u*u, .113-.040*u*u+h), (u*.088+w, .006, .128-.060*u*u+h), (u*.090, .076, .104-.060*u*u+h*.6), (u*.080+w, .126, .044-.03*abs(u)), (u*.066, .124+.008*Rk.random(), -.022-.03*Rk.random())], [.0050, .0088, .0098, .0098, .0088, .0020], .0034, 9)
        for q in S2:
            for k in range(F_(19, 11)): z = .078-.0058*k*19/F_(19, 11); c.meche([(q*.0765, -.040+.004*k, z), (q*(.0885+.003*sin(k*2)), -.014+.004*k, z+.004), (q*(.0905+.003*sin(k*3)), .040+.003*k, z-.004), (q*.076, .096, z-.020)], [.0040, .0078, .0084, .0040], .0034, 6)
        def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (.98+.10*np.sin(a*31+p[:, 2]*90)*np.sin(a*13+p[:, 2]*55+1))[:, None]*np.ones(3)
        with os_('tete', None, th): peau(c, 'cheveu', N_(26000, 5000), 1)
    _teteobj(v, moustache_); return os_de(v, ep)
def _romantique(o, T, T2, ch, chx, volants=3, fleurs=None, chale=None, tablier=None, bonnet=None, canotier=False, anglaises=True, gros=.95):   # la robe à crinoline et ses volants, la berthe de dentelle, le chignon et les anglaises
    M_('ton', T, .72, 0, 1, 3); M_('ton2', T2, .7, 0, 1, 4); M_('cheveu', ch, .5, 0, 0, 2); M_('sourcil', ch, .7, 0, 0, 2); M_('fleurr', '#d8405a', .7, 0, 1); M_('fleurb', '#fbe6e4', .7, 0, 1); M_('feuille', '#3f7a48', .8, 0, 1); M_('soulier', '#2a2024', .3, 0, 0, 0)
    if chale: M_('chale', chale, .85, 0, 1, 4); M_('chale2', '#e8d6b0', .8, 0, 1)
    if tablier: M_('tabl', tablier, .85, 0, 1, 4)
    v = visage(o); ep = .150; cou(v); b = buste_(ep, 'ton', True, gros); r1 = .40 if volants else .29; jupe('ton', 1.05, .025, .108, r1, 15, 'ton2', 'ton2', amp=.016); souliers()
    pj = lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.62); As = np.linspace(0, 2*pi, F_(97, 49)); fj = lambda a, t, d: ((.108+(r1-.108)*t**.85+d)*cos(a), (.108+(r1-.108)*t**.85+d)*(.80+.14*t)*sin(a)+.010*t, 1.05-1.025*t)
    with os_('bassin', pj):
        for k in range(volants):   # les volants froncés, leur liseré
            t0 = (.40, .62, .82)[k]; t1 = t0+.17; g_ = lambda a, u: fj(a, t0+(t1-t0)*u, .012+.026*u+.007*u*sin(a*34+k)); nappe([[g_(a, u) for a in np.linspace(0, 2*pi, F_(205, 69))] for u in np.linspace(0, 1, F_(6, 4))], 'ton' if k % 2 else 'ton2', vers='dehors'); lisr([g_(a, 1) for a in np.linspace(0, 2*pi, F_(103, 35))], .0030, 'ton2', 4, 1); lisr([g_(a, 0) for a in As[::2]], .0048, 'ton2', 5, 1)
            if fleurs and not FOU:
                for i in range(9): p = A_(g_(i*2*pi/9+k*.3, .02)); p[:2] *= 1.02; boule(*p, .013, fleurs, nu=8, nv=6); [boule(p[0]+.012*cos(j*1.26)*-sin(i*.7), p[1]+.012*cos(j*1.26)*cos(i*.7), p[2]+.012*sin(j*1.26), .009, fleurs, nu=6, nv=4) for j in range(5)]
        if tablier: nappe([[(lambda p: (p[0], p[1]-.008, p[2]))(fj(-pi/2+u*.62, .03+.80*t, .012+.006*sin(u*9)*t)) for u in np.linspace(-1, 1, F_(25, 13))] for t in np.linspace(0, 1, F_(14, 8))], 'tabl', double=True, vers=(0, -1, 0))
    for q in S2:
        manche(q, ep, 'ton', fin=.024); main_(q, ep); b_ = 0 if q < 0 else 1; G.objet('bras%d' % b_)
        with os_('bras%d' % b_): nappe([[(q*ep+q*.006+(.052+.026*sin(pi*t)+.003*sin(a*11))*cos(a), (.052+.026*sin(pi*t)+.003*sin(a*11))*sin(a), 1.385-.145*t) for a in np.linspace(0, 2*pi, F_(60, 26))] for t in np.linspace(0, 1, F_(9, 5))], 'ton2' if not chale else 'ton', vers='dehors')
        with os_('avant%d' % b_): nappe([[((.027+.030*t)*cos(a_)+q*ep, (.027+.030*t+.004*sin(a_*9))*sin(a_), .845-.050*t) for a_ in np.linspace(0, 2*pi, F_(30, 16))] for t in np.linspace(0, 1, 4)], 'lin', double=True)
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.10))): nappe([[(.118*cos(a), .098*sin(a)-.003, 1.030+.034*t) for a in np.linspace(0, 2*pi, F_(40, 20))] for t in np.linspace(0, 1, 3)], 'ton2', vers='dehors')
    with os_('buste'):
        if chale:   # le châle croisé sur la poitrine, sa frange
            f = lambda a, t: ((.066+.150*t**.8+.004*sin(a*13)*t)*1.12*cos(a), .004+(.060+.088*t**.8+.004*sin(a*13)*t)*sin(a)-.018*t*(sin(a) < 0)*abs(sin(a)), 1.440-.030*t-(.150+.09*abs(sin(a))**2)*t**2); nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(12, 6))], 'chale', double=True, vers='dehors'); lisr([f(a, .93) for a in As], .0026, 'chale2', 4, 1); FOU or [lisr([f(a, 1), A_(f(a, 1))+A_((.004*cos(a), .004*sin(a), -.028))], [.0018, .0008], 'chale2', 3, 2) for a in np.linspace(0, 2*pi, 110)]
            boule(0, -.128, 1.345, .012, 'or', (1, .5, 1), 12, 8)
        else:   # la berthe de dentelle, le camée, les fleurs au corsage
            f = lambda a, t: ((.060+.112*t+.006*t*abs(sin(a*10)))*1.12*cos(a), .004+(.058+.080*t+.006*t*abs(sin(a*10)))*sin(a)-.014*t*(sin(a) < 0), 1.440-.024*t-.105*t**2.0+.010*t*cos(a*2)-.018*t**4*sin(a)**2); nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(9, 5))], 'lin', double=True, vers=(0, 0, 1)); lisr([f(a, 1) for a in As], .0026, 'ton2', 5, 1); lisr([f(a, .6) for a in As[::2]], .0016, 'ton2', 4, 1)
            for i in range(5): p = A_(f(-pi/2+(i-2)*.16, .98))+A_((0, -.010, 0)); boule(*p, .0120, 'fleurr' if i % 2 == 0 else 'fleurb', nu=9, nv=6); boule(p[0]+.012, p[1]+.003, p[2]-.012, .010, 'feuille', (1.2, .5, .7), 7, 5)
    cheveux(v, chx)
    def tete_():
        if anglaises:   # les anglaises, de chaque côté du visage
            for q in S2:
                for k in range(4): x, y = q*(.074+.006*(k % 2)), -.034+.020*k; L_ = .115-.012*k; lisr([(x+q*.006*t+.0095*cos(t*15+k), y+.0095*sin(t*15+k), .012-L_*t) for t in np.linspace(0, 1, F_(26, 13))], [.0045, .0075, .0075, .0066, .0030], 'cheveu', 6, 1)
        if fleurs:
            for i in range(F_(11, 6)): a = -pi+pi*i/10; p = (.088*cos(a), .010+.078*sin(a)*.35, .080+.036*abs(sin(a))); m = (fleurs, 'fleurb')[i % 2]; boule(*p, .0095, m, nu=8, nv=5); [boule(p[0]+.0100*cos(j*1.26), p[1]-.003, p[2]+.0100*sin(j*1.26), .0072, m, (1, .6, 1), 6, 4) for j in range(5)]
        if bonnet: h = lambda a, t: ((.092+.012*sin(pi*t))*cos(a)*(1-t**4*.6), .020+(.104+.012*sin(pi*t))*sin(a)*(1-t**4*.6)+.02*t, .030+.118*t+.030*(1-t)*max(0, -sin(a))); nappe([[h(a, t) for a in np.linspace(0, 2*pi, F_(50, 26))] for t in np.linspace(0, 1, F_(9, 5))], 'lin', double=True, vers='dehors'); nappe([[(p_[0]*(1+.13*t), .02+(p_[1]-.02)*(1+.13*t), p_[2]-.004*t+.004*sin(i_*1.5)*t) for i_, p_ in enumerate([h(a, 0) for a in np.linspace(0, 2*pi, F_(75, 35))])] for t in (0, .5, 1)], 'lin2', double=True)
        if canotier:
            with G.at(0, .020, .098, rx=.12): lathe(0, 0, 0, [(.084, 0), (.128, .003), (.130, .006), (.084, .010), (.082, .058), (0, .060)], 'paille', F_(40, 20)); lathe(0, 0, .010, [(.0845, 0), (.0850, .024)], 'fleurr', F_(40, 20), ferme=False)
    canotier and M_('paille', '#e2cfa2', .85, 0, 1); _teteobj(v, tete_); return os_de(v, ep)
def leopoldine(): return _romantique(dict(sc=1.05, joue=1.12, nez=.80, nezl=.90, levre=1.05, sourire=1.2, oeil=1.12, arc=1.25, ouv=.62), '#f4efe6', '#dfe6f2', '#5a3a24', 'chignon', 2, 'fleurb')
def adele(): return _romantique(dict(sc=1.04, m=1.02, joue=1.06, nez=.94, nezl=.94, levre=1.12, sourire=1.15, oeil=1.10, arc=1.3, ouv=.58), '#e9c9a0', '#f8ead0', '#1f1512', 'chignon', 3, 'fleurr')
def marchande(): return _romantique(dict(sc=1.02, m=1.06, joue=1.18, nez=1.08, nezl=1.08, levre=.82, bouche=1.04, sourire=1.4, age=.95, ouv=.48, sourcil=1.1), '#3a2c40', '#57435c', '#a8a29a', 'chignon', 0, None, '#8a4a5e', '#5b5348', None, False, False, 1.06)
def fleuriste(): return _romantique(dict(sc=1.04, joue=1.22, nez=.84, nezl=1.0, levre=1.1, sourire=1.5, oeil=1.06, arc=1.2, ouv=.56), '#4c5f8a', '#e9e0ce', '#8a4a26', 'chignon', 0, None, None, '#f4efe4', None, True, False, 1.0)
# ---------------------------------------------------------------- Paris, le 26 août 1944 : le soldat de la 2e DB, le général, le résistant, l'ouvrier, les deux Parisiennes (visages inventés)
def _ceint(b, z, h, m, e=.007, boucle=None):   # un ceinturon de toile ou de cuir
    n = F_(48, 24); f = lambda a, zz, e: (lambda p: (p[0], p[1], zz))(_tour(b, a, zz, e)); nappe([[f(a, z+h*q, e) for a in np.linspace(0, 2*pi, n+1)] for q in (-.5, .5)], m, double=True, vers='dehors'); [lisr([f(a, z+h*q*.5, e+.001) for a in np.linspace(0, 2*pi, n//2+1)], .0016, m, 4, 1) for q in S2]
    if boucle: q = f(-pi/2, z, e+.003); bx(q[0]-.019, q[0]+.019, q[1]-.004, q[1]+.002, z-.019, z+.019, boucle, .002)
def _tour(b, a, z, e):   # le bord de l'argile dans la direction a, à la hauteur z
    d = A_((cos(a), sin(a), 0)); P = A_((0, 0, z))+d*np.linspace(.04, .30, 131)[:, None]; D = tri_(b, P); w = np.where(D < 0)[0]; r = np.linspace(.04, .30, 131)[w[-1]] if len(w) else .13; return A_((0, 0, z))+d*(r+e)
def _poche(b, x, z, m, bt, w=.040, h=.062):   # la poche plaquée, son rabat, son bouton
    nappe([[surf(b, x+u*w, z-h*t, .0055+.004*sin(pi*(u+1)/2)*sin(pi*min(1, t+.1))) for u in np.linspace(-1, 1, F_(7, 4))] for t in np.linspace(0, 1, F_(6, 4))], m, double=True, vers=(0, -1, 0)); nappe([[surf(b, x+u*w*1.05, z+.008-(.022+.010*(1-abs(u)))*t, .0095) for u in np.linspace(-1, 1, F_(7, 5))] for t in (0, .5, 1)], m, double=True, vers=(0, -1, 0)); boule(*surf(b, x, z-.012, .0110), .0052, bt, (1, .5, 1), F_(9, 6), F_(6, 4))
def _homme44(o, gilet, ch='court', gros=1.08, bras='ton', nu=False, pant=1.02, sous=None):
    v = visage(dict(sc=1.06, zc=1.572, homme=True, cils=False, sourcil=1.6, arc=.6, oeil=.96, ouv=.55, levre=.84, bouche=1.08, **o)); ep = .180; cou(v); b = buste_(ep, bras, False, gros); pantalon('ton2', .084, pant); souliers('soulier', .084)
    for q in S2: manche(q, ep, bras, z1=.815 if not nu else 1.02, fin=.032 if not nu else .040); main_(q, ep); nu and _avant(q, ep)
    G.objet('buste'); cheveux(v, ch); return v, ep, b
def _avant(q, ep):   # l'avant-bras nu, la manche retroussée
    b_ = 0 if q < 0 else 1; sx = q*ep; h = Glaise((sx-.07, -.07, .78), (sx+.07, .07, 1.08), P_(.0034, .0050)); h.cone((sx, .004, 1.05), (sx, .002, .96), .032, .035, .02); h.cone((sx, .002, .96), (sx, 0, .815), .035, .0215, .02)
    with os_('avant%d' % b_): peau(h, 'peau', N_(1500, 500), 1); [lisr([(sx+(.0415+.0015*k)*cos(a), .003+(.0415+.0015*k)*sin(a), 1.022-.013*k) for a in np.linspace(0, 2*pi, F_(25, 13))], .0085, 'ton', 6, 2) for k in (0, 1, 2)]
def soldat44():   # la vareuse de drap kaki, le ceinturon et les bretelles de toile, les guêtres, le casque d'acier et sa jugulaire ; la croix de Lorraine sur le bras
    M_('ton', '#7a7350', .88, 0, 1, 3); M_('ton2', '#6e6844', .88, 0, 1, 4); M_('toile', '#a89c70', .85, 0, 1); M_('casque', '#4a5034', .75, .1, 0); M_('filet', '#353a26', .9, 0, 0); M_('laiton', '#b8923e', .3, .8, 0); M_('bleu', '#26409a', .7, 0, 0); M_('rougev', '#c8242c', .7, 0, 0); M_('soulier', '#4a2c1a', .4, 0, 0)
    v, ep, b = _homme44(dict(m=1.10, menton=1.22, joue=1.0, nez=1.04, nezl=1.08, sourire=1.05), None); jupe('ton', 1.06, .83, .148, .172, 4, None, None, amp=.002)
    G.objet('buste')
    with os_('buste'):
        for q in S2: _poche(b, q*.074, 1.300, 'ton', 'laiton'); nappe([[surf(b, q*(.004+(.010+.046*t)*u), 1.33+.085*t, .005+.005*sin(pi*u)) for u in np.linspace(0, 1, F_(6, 4))] for t in np.linspace(0, 1, F_(6, 4))], 'ton', double=True, vers=(0, -1, 0)); lisr([surf(b, q*.052, z, .0105) for z in np.linspace(1.07, 1.385, F_(10, 6))]+[(q*.060, .010, 1.452)]+[tuple(A_((q*.050, _tour(b, pi/2, z, .012)[1], z))) for z in np.linspace(1.36, 1.07, F_(7, 4))], .0085, 'toile', 5, 2)
        nappe([[surf(b, x, z, .0062) for x in (-.013, 0, .013)] for z in np.linspace(1.05, 1.34, F_(9, 5))], 'ton', double=True, vers=(0, -1, 0)); [boule(*surf(b, 0, z, .009), .0066, 'laiton', (1, .5, 1), F_(9, 6), F_(6, 4)) for z in (1.11, 1.18, 1.25, 1.32)]
        nappe([[((.056+.020*t)*cos(a), .008+(.054+.018*t)*sin(a), 1.462-.030*t) for a in np.linspace(-pi/2+.30, 3*pi/2-.30, F_(32, 16))] for t in np.linspace(0, 1, 4)], 'ton', double=True, vers='dehors')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        _ceint(b, 1.050, .046, 'toile', .012, 'laiton')
        for a in (-1.15, -.72, -.05, .75, pi-.75, pi+.05, pi+.72-pi*.001): p = _tour(b, a if a < 1 else a, 1.035, .016); d = A_((cos(a), sin(a), 0)); boule(*(p+d*.010), .030, 'toile', (.85, .85, 1.1), F_(9, 6), F_(6, 4), .55)
    with os_('bras1'): sx = ep; nappe([[(sx+.0560*cos(a), .058*sin(a)*.95, z) for a in np.linspace(-.42, .42, 5)] for z in (1.262, 1.205)], 'bleu', double=True, vers=(1, 0, 0)); [lisr([(sx+.0580*cos(a0), .058*sin(a0)*.95, z0), (sx+.0580*cos(a1), .058*sin(a1)*.95, z1)], .0024, 'lin', 4, 1) for a0, z0, a1, z1 in ((0, 1.258, 0, 1.210), (-.20, 1.246, .20, 1.246), (-.30, 1.234, .30, 1.234))]
    for q in S2:   # les guêtres de toile
        b_ = 0 if q < 0 else 1; lx = q*.084
        with os_('tibia%d' % b_): nappe([[(lx+(r+.0015*sin(a*3+z*60))*cos(a), .004+.010*(z < .12)+(r*1.02)*sin(a), z) for a in np.linspace(0, 2*pi, F_(25, 13))] for z, r in ((.335, .064), (.25, .063), (.15, .058), (.075, .057))], 'toile', double=True, vers='dehors'); FOU or [lisr([(lx+q*.060, -.018, z), (lx+q*.064, .014, z-.004)], .0035, 'soulier', 4, 1) for z in np.linspace(.10, .31, 6)]
    def casque():
        A0 = np.linspace(0, 2*pi, F_(49, 25)); f = lambda a, r, z: (r*(1+.02*max(0, -sin(a)))*cos(a), .012+r*1.16*sin(a), z-.020*max(0, sin(a))+.010*max(0, -sin(a))**3)
        nappe([[f(a, r, z) for a in A0] for r, z in ((.1180, .046), (.1200, .052), (.1120, .072), (.1065, .100), (.0930, .134), (.0680, .158), (.0350, .170), (.001, .173))], 'casque', double=True, vers='dehors'); lisr([f(a, .1190, .048) for a in A0], .0030, 'casque', 5, 1)
        FOU or [lisr([f(a+k*t*.55, r, z+.0012) for t, r, z in ((0, .1130, .072), (.35, .1075, .100), (.7, .0940, .135), (1, .0360, .1705))], .0011, 'filet', 3, 3) for a in np.linspace(0, 2*pi, F_(29, 13))[:-1] for k in S2]
        for q in S2: lisr([(q*.100, .000, .048), (q*.094, -.018, -.010), (q*.074, -.044, -.062), (q*.034, -.066, -.090), (0, -.070, -.094)], .0034, 'soulier', 5, 4)
    _teteobj(v, casque); return os_de(v, ep)
def general44():   # le général de brigade : très droit, le képi aux feuilles de chêne d'or, la vareuse claire, le baudrier, les deux étoiles
    M_('ton', '#b09a6c', .82, 0, 1, 3); M_('ton2', '#a38c5e', .84, 0, 1, 4); M_('cuir', '#5a3018', .35, 0, 1); M_('laiton', '#d8a63e', .3, .85, 0); M_('galon', '#d8a63e', .32, .85, 0); M_('verni', '#0b0b0e', .12, 0, 0); M_('kepi', '#1c2136', .8, 0, 1); M_('bleu', '#26409a', .7, 0, 0); M_('rougev', '#c8242c', .7, 0, 0); M_('soulier', '#3a2012', .25, 0, 0); M_('cheveu', '#2c2320', .5, 0, 0, 2); M_('sourcil', '#241c18', .7, 0, 0, 0); M_('chem', '#d8c89c', .8, 0, 1)
    v = visage(dict(sc=1.05, zc=1.572, m=1.06, menton=1.10, joue=.92, nez=1.12, nezl=1.02, levre=.80, bouche=1.0, sourire=.7, homme=True, cils=False, sourcil=1.3, arc=.6, oeil=.94, ouv=.50, age=.45)); ep = .180; cou(v); b = buste_(ep, 'ton', False, 1.06); pantalon('ton2', .084, 1.0); souliers('soulier', .084); jupe('ton', 1.06, .79, .147, .178, 4, None, None, amp=.002); cheveux(v, 'court')
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.032); main_(q, ep); b_ = 0 if q < 0 else 1
        with os_('avant%d' % b_): [boule(q*ep+q*.046, -.010+.024*(k-.5), .870, .0085, 'laiton', (.4, 1, 1), 8, 5) for k in (0, 1)]
    G.objet('buste')
    with os_('buste'):
        nappe([[surf(b, x*t, 1.300+.110*t, .0042) for x in np.linspace(-.036, .036, 7)] for t in np.linspace(.03, 1, F_(8, 5))], 'chem', double=True, vers=(0, -1, 0)); nappe([[surf(b, x*(.6+.4*(1-t)), 1.312+.098*t, .0085) for x in np.linspace(-.013, .013, 5)] for t in np.linspace(0, 1, 6)], 'cuir', double=True, vers=(0, -1, 0))
        for q in S2: _poche(b, q*.078, 1.268, 'ton', 'laiton'); nappe([[surf(b, q*(.003+.036*t+(.022+.044*sin(pi*min(1, t*.95)))*u), 1.300+.115*t, .0060+.0050*sin(pi*(.15+.85*u))) for u in np.linspace(0, 1, F_(8, 5))] for t in np.linspace(0, 1, F_(11, 6))], 'ton', double=True, vers=(0, -1, 0))
        nappe([[surf(b, x, z, .0062) for x in (-.014, 0, .014)] for z in np.linspace(1.06, 1.30, F_(8, 5))], 'ton', double=True, vers=(0, -1, 0)); [boule(*surf(b, 0, z, .0095), .0080, 'laiton', (1, .5, 1), F_(10, 6), F_(6, 4)) for z in (1.12, 1.20, 1.28)]; _col(False, casse=True)
        lisr([surf(b, .105-.17*t, 1.36-.29*t, .0125) for t in np.linspace(0, 1, F_(9, 5))], .0070, 'cuir', 5, 3); x = -.085; p = surf(b, x, 1.300, .0120); nappe([[(p[0]+u*.012, p[1], p[2]+w*.016) for u in S2] for w in S2], 'bleu', double=True, vers=(0, -1, 0)); [lisr([(p[0]-w, p[1]-.0015, p[2]+z), (p[0]+w, p[1]-.0015, p[2]+z)], .0016, 'rougev', 4, 1) for w, z in ((.006, .006), (.009, -.001))]; lisr([(p[0], p[1]-.0015, p[2]-.013), (p[0], p[1]-.0015, p[2]+.013)], .0016, 'rougev', 4, 1)
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))): _ceint(b, 1.055, .042, 'cuir', .012, 'laiton')
    def kepi():
        with G.at(0, .008, .062, rx=-.10):
            A0 = np.linspace(0, 2*pi, F_(53, 27)); ov = lambda a, r, z, k=0.: (r*cos(a), .004+r*1.13*sin(a), z-k*max(0, -sin(a))); nappe([[ov(a, r, z, k) for a in A0] for r, z, k in ((.0910, -.012, 0), (.0925, .010, 0), (.0915, .034, 0))], 'kepi', vers='dehors'); nappe([[ov(a, r, z, k) for a in A0] for r, z, k in ((.0915, .034, 0), (.0890, .070, .008), (.0870, .084, .012), (.080, .087, .012), (.001, .080, .010))], 'rougev', vers='dehors'); lisr([ov(a, .0872, .085, .012) for a in A0], .0022, 'galon', 5, 1); lisr([ov(a, .0920, .035) for a in A0], .0018, 'galon', 5, 1); [lisr([ov(a, .0925, .034), ov(a, .0885, .078, .010)], .0018, 'galon', 5, 2) for a in (0, pi/2, pi, -pi/2)]
            for k in range(F_(26, 13)):   # les deux rangs de feuilles de chêne brodées
                a = 2*pi*k/F_(26, 13); [boule(*ov(a+.06*w, .0935, .004+.018*w), .0085, 'galon', (.55, .55, .9) if abs(cos(a)) < .7 else (.3, .9, .9), F_(7, 5), F_(5, 4)) for w in (0, 1)]
            vi = lambda a, t: ((.0905+.002*t)*cos(a), .004+(.1020+.034*t*max(0, -sin(a))**.8)*sin(a), -.010-.022*t*max(0, -sin(a))**1.1); AV = np.linspace(-pi+.30, -.30, F_(25, 13)); nappe([[vi(a, t) for a in AV] for t in np.linspace(0, 1, F_(6, 4))], 'verni', double=True, vers=(0, 0, 1)); lisr([ov(a, .0945, -.004) for a in np.linspace(-pi+.18, -.18, F_(19, 9))], .0024, 'galon', 5, 1)
    _teteobj(v, kepi); return os_de(v, ep)
def ffi44():   # le jeune résistant : la chemise blanche aux manches retroussées, le brassard tricolore « FFI », le béret penché, le pantalon à bretelles
    M_('ton', '#f0ead8', .85, 0, 1, 3); M_('ton2', '#4a4238', .88, 0, 1, 4); M_('beret', '#17181f', .9, 0, 1); M_('bleu', '#26409a', .7, 0, 0); M_('rougev', '#c8242c', .7, 0, 0); M_('cuir', '#5a3018', .4, 0, 1); M_('laiton', '#b8923e', .3, .8, 0)
    v, ep, b = _homme44(dict(m=1.04, menton=1.08, joue=1.04, nez=1.0, nezl=1.02, sourire=1.55), None, 'folle', 1.0, 'ton', True)
    G.objet('buste')
    with os_('buste'):
        nappe([[surf(b, x*(.05+t), 1.31+.105*t, .0030) for x in np.linspace(-.032, .032, 5)] for t in np.linspace(0, 1, F_(7, 4))], 'peau', double=True, vers=(0, -1, 0)); [lisr([surf(b, q*(.062-.004*k), z, .0060) for k, z in enumerate(np.linspace(1.06, 1.385, F_(9, 5)))]+[(q*.066, .010, 1.440)]+[tuple(A_((q*(.055-.02*i/6), _tour(b, pi/2, z, .006)[1], z))) for i, z in enumerate(np.linspace(1.36, 1.05, F_(7, 4)))], .0062, 'cuir', 5, 2) for q in S2]
        for q in S2: nappe([[(q*(.012+.034*t+(.030+.018*t)*u), -.052-.030*(1-t)-.010*u+.03*t, 1.425-.040*(1-t)*1.0+.035*t-.028*u) for u in np.linspace(0, 1, 5)] for t in np.linspace(0, 1, 5)], 'ton', double=True)
        [boule(*surf(b, 0, z, .004), .0050, 'lin2', (1, .5, 1), F_(8, 5), F_(5, 4)) for z in (1.08, 1.15, 1.22, 1.29)]; lisr([surf(b, .002, z, .003) for z in np.linspace(1.05, 1.32, F_(9, 5))], .0014, 'lin2', 4, 2)
    jupe('ton2', 1.070, .93, .132, .150, 4, None, None, amp=.001); G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))): _ceint(b, 1.055, .034, 'cuir', .010, 'laiton')
    with os_('bras1'): [nappe([[(ep+.0565*cos(a), .003+.0565*sin(a), 1.235-.026*k-w*.026) for a in np.linspace(0, 2*pi, F_(29, 15))] for w in (0, 1)], m, double=True, vers='dehors') for k, m in enumerate(('bleu', 'lin', 'rougev'))]
    def beret():
        with G.at(0, .004, .050, ry=.16, rx=-.12):
            Q = np.linspace(0, 2*pi, F_(49, 25)); H = lambda a, r, z, dx=0: (r*.98*cos(a)+dx, .006+r*1.10*sin(a), z); nappe([[H(a, r*(1+.02*sin(a*3+1)*(r > .1)), z, dx) for a in Q] for r, z, dx in ((.0990, .020, 0), (.1010, .034, 0), (.124, .046, .008), (.140, .058, .014), (.130, .074, .012), (.090, .088, .008), (.040, .094, .004), (.001, .094, .003))], 'beret', double=True, vers=(0, 0, 1)); lisr([H(a, .1000, .026) for a in Q], .0050, 'cuir', 5, 1); lisr([(.003, .006, .092), (.006, .002, .108)], .0030, 'beret', 5, 2)
    _teteobj(v, beret); return os_de(v, ep)
def homme44():   # l'ouvrier de Paris : la casquette, la veste ouverte sur le gilet, le foulard, la cocarde
    M_('ton', '#4c5668', .86, 0, 1, 3); M_('ton2', '#3a3632', .88, 0, 1, 4); M_('gil', '#6a4a36', .85, 0, 1); M_('bleu', '#26409a', .7, 0, 0); M_('rougev', '#c8242c', .7, 0, 0)
    v, ep, b = _homme44(dict(m=1.14, menton=1.18, joue=1.14, nez=1.16, nezl=1.22, sourire=1.35, age=.6), None, 'court', 1.12); jupe('ton', 1.06, .81, .150, .182, 4, 'ton', None, amp=.003)
    G.objet('buste')
    with os_('buste'):
        nappe([[surf(b, x*(.35+.65*t), 1.06+.35*t, .0030) for x in np.linspace(-.060, .060, 9)] for t in np.linspace(0, 1, F_(10, 6))], 'gil', double=True, vers=(0, -1, 0)); nappe([[surf(b, x*t, 1.30+.11*t, .0052) for x in np.linspace(-.036, .036, 5)] for t in np.linspace(.05, 1, F_(7, 4))], 'lin', double=True, vers=(0, -1, 0)); [boule(*surf(b, 0, z, .006), .0056, 'noir', (1, .5, 1), F_(8, 5), F_(5, 4)) for z in (1.11, 1.17, 1.23, 1.29)]
        for q in S2: nappe([[surf(b, q*(.030+.040*t**.7+(.014+.032*sin(pi*min(1, t*1.02)))*u), 1.06+.352*t, .006+.0050*sin(pi*(.2+.8*u))) for u in np.linspace(0, 1, F_(7, 4))] for t in np.linspace(0, 1, F_(12, 7))], 'ton', double=True, vers=(0, -1, 0)); lisr([(q*.060, .000, 1.445), (q*.044, -.046, 1.430), (q*.012, -.070, 1.410)], [.013, .014, .009], 'rougev', 6, 4); lisr([(q*.004, -.074, 1.408), (q*.018, -.098, 1.375), (q*.022, -.112, 1.335)], [.008, .012, .004], 'rougev', 6, 3)
        p = surf(b, .088, 1.330, .010); [boule(p[0], p[1]-.0050*k, p[2], r, m, (1, .25, 1), F_(12, 8), F_(7, 4)) for k, (r, m) in enumerate(((.020, 'rougev'), (.014, 'lin'), (.0075, 'bleu')))]
    def casq():
        with G.at(0, .006, .054, rx=-.10):
            Q = np.linspace(0, 2*pi, F_(49, 25)); H = lambda a, r, z: (r*.98*cos(a), .004+r*1.10*sin(a), z+.004*sin(a*5)*(r > .1)); nappe([[H(a, r, z-.018*max(0, -sin(a))*(r > .108)) for a in Q] for r, z in ((.0960, -.006), (.0985, .012), (.118, .030), (.126, .044), (.112, .060), (.070, .070), (.001, .074))], 'ton2', double=True, vers=(0, 0, 1)); boule(0, .004, .075, .008, 'ton2', (1, 1, .5), 8, 5); vi = lambda a, t: ((.0950+.002*t)*cos(a), .004+(.1060+.040*t*max(0, -sin(a))**.8)*sin(a), -.004-.018*t*max(0, -sin(a))); AV = np.linspace(-pi+.35, -.35, F_(21, 11)); nappe([[vi(a, t) for a in AV] for t in np.linspace(0, 1, F_(6, 4))], 'ton2', double=True, vers=(0, 0, 1))
    _teteobj(v, casq); return os_de(v, ep)
def _femme44(o, ch, corsage):   # la robe d'été de 1944 : les épaules marquées, la taille prise, la jupe au genou à godets, le col blanc, les socquettes, la cocarde
    v = visage(o); ep = .160; cou(v); b = buste_(ep, 'ton', True, 1.0); jup = 'ton2' if corsage else 'ton'; jupe(jup, 1.07, .555, .134, .255, 8, None, 'lin' if not corsage else None, amp=.012)
    G.objet('jambes'); M_('jambe', '#e2b48e', .6, 0, 0, 1)
    for q in S2:
        b_ = 0 if q < 0 else 1; lx = q*.070; j = Glaise((lx-.09, -.10, .07), (lx+.09, .12, .72), P_(.0045, .0066)); j.cone((lx, 0, .70), (lx, -.004, .47), .062, .045, .02); j.ell((lx, -.006, .455), (.044, .046, .045), .02); j.cone((lx, .006, .43), (lx, .014, .30), .042, .050, .03); j.cone((lx, .014, .30), (lx, .014, .09), .048, .027, .03)
        with os_('cuisse%d' % b_, lambda V, b_=b_: (IO['tibia%d' % b_], sm((.480-V[:, 2])/.085))): peau(j, 'jambe', N_(1500, 550), 1)
        with os_('tibia%d' % b_): nappe([[(lx+r*cos(a), .013+r*1.05*sin(a), z) for a in np.linspace(0, 2*pi, F_(21, 11))] for z, r in ((.155, .037), (.150, .0385), (.135, .0375), (.09, .034), (.06, .036))], 'lin', double=True, vers='dehors')
    souliers('soulier', .070, 'lin')
    for q in S2:
        main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; h = Glaise((sx-.06, -.06, .78), (sx+.06, .07, 1.36), P_(.0034, .0050)); h.cone((sx, .002, 1.33), (sx, .002, 1.18), .036, .036, .02); h.cone((sx, .002, 1.18), (sx, .004, 1.045), .036, .032, .02); h.cone((sx, .004, 1.045), (sx, .002, .96), .032, .031, .02); h.cone((sx, .002, .96), (sx, 0, .815), .031, .0195, .02)
        with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062))): peau(h, 'peau', N_(1500, 500), 1)
        with os_('bras%d' % b_): nappe([[(sx+(r+.005*sin(a*9)*(k == 3))*cos(a), .002+(r+.005*sin(a*9)*(k == 3))*sin(a), z) for a in np.linspace(0, 2*pi, F_(33, 15))] for k, (z, r) in enumerate(((1.402, .012), (1.388, .040), (1.345, .062), (1.265, .060), (1.225, .048), (1.210, .047)))], 'ton', double=True, vers='dehors'); lisr([(sx+.0485*cos(a), .002+.0485*sin(a), 1.212) for a in np.linspace(0, 2*pi, F_(21, 11))], .0050, 'lin', 5, 1)
    G.objet('buste')
    with os_('buste'):
        nappe([[surf(b, x*(.10+.9*t), 1.33+.08*t, .0030) for x in np.linspace(-.034, .034, 5)] for t in np.linspace(0, 1, 5)], 'peau', double=True, vers=(0, -1, 0))
        for q in S2: nappe([[(q*(.012+.030*t+(.040+.020*t)*u), -.062-.034*(1-t)-.004*u+.045*t, 1.405+.045*t-.030*u*(1-.2*t)) for u in np.linspace(0, 1, 6)] for t in np.linspace(0, 1, 6)], 'lin', double=True)
        [boule(*surf(b, 0, z, .005), .0062, 'lin', (1, .5, 1), F_(9, 5), F_(6, 4)) for z in (1.14, 1.19, 1.24, 1.29)]; p = surf(b, .072, 1.300, .010); [boule(p[0], p[1]-.0050*k, p[2], r, m, (1, .25, 1), F_(12, 8), F_(7, 4)) for k, (r, m) in enumerate(((.021, 'rougev'), (.0145, 'lin'), (.0078, 'bleu')))]
        for q in S2: nappe([[(p[0]+q*.005+w*.006, p[1]+.002, p[2]-.014-.050*t) for w in S2] for t in (0, 1)], 'bleu' if q < 0 else 'rougev', double=True)
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))): _ceint(b, 1.060, .034, 'lin' if not corsage else 'ton2', .006, None)
    cheveux(v, ch); return v, ep
def _tons44(a, b, c): [M_(n, *q) for n, q in dict(ton=(a, .85, 0, 1, 3), ton2=(b, .85, 0, 1, 4), cheveu=(c, .5, 0, 0, 2), bleu=('#26409a', .7, 0, 0), rougev=('#c8242c', .7, 0, 0), soulier=('#7a4a2a', .4, 0, 0)).items()]
def femme44a():   # la coiffure en rouleaux au-dessus du front, le ruban
    _tons44('#c8485a', '#c8485a', '#6a4226'); v, ep = _femme44(dict(sc=1.03, joue=1.12, nez=.86, nezl=.92, levre=1.12, sourire=1.55, oeil=1.06, arc=1.35, ouv=.60), 'chignon', False)
    def roul():
        for q in S2:
            c = A_((q*.045, -.052, .116)); P = [tuple(c+A_(((.004+.0032*t)*cos(t)*q, -.012+.004*t*0, (.004+.0032*t)*sin(t)))) for t in np.linspace(0, 6.6, F_(18, 9))]; lisr(P, [.010, .013, .012, .008], 'cheveu', F_(7, 5), 1); lisr([tuple(c+A_((0, -.004, 0))), tuple(c+A_((q*.006, .030, .004))), tuple(c+A_((q*.004, .066, -.010)))], [.021, .024, .012], 'cheveu', F_(9, 6), 3)
        lisr([(q*.088, .010, .060) if q else (0, .000, .150) for q in (-1, 0, 1)], .0065, 'rougev', 6, 7)
    _teteobj(v, roul); return os_de(v, ep)
def femme44b(): _tons44('#f2ecdc', '#33508a', '#c08a48'); v, ep = _femme44(dict(sc=1.02, m=.96, joue=1.04, nez=.94, nezl=.94, levre=1.08, sourire=1.35, oeil=1.05, arc=1.25, ouv=.58), 'carre', True); return os_de(v, ep)
def franz():   # le tailleur-inventeur de 1912 (visage imaginé) : le vêtement-parachute de grosse toile, sa voilure pliée en bourrelets sur les épaules et le dos, la ceinture, les bottes lacées, la casquette, la moustache en guidon
    M_('ton', '#5b4a3a', .92, 0, 1, 3); M_('ton2', '#4a3b30', .92, 0, 1, 4); M_('voile', '#8a7355', .80, 0, 1); M_('voile2', '#775f45', .82, 0, 1); M_('cuir', '#5a3018', .40, 0, 1); M_('cuir2', '#3a2014', .35, 0, 0); M_('laiton', '#d0a044', .3, .85, 0); M_('soulier', '#2e1b12', .28, 0, 0); M_('cheveu', '#4a2e1c', .5, 0, 0, 2); M_('sourcil', '#3a2416', .7, 0, 0, 0); M_('argent', '#5a3a24', .5, 0, 0, 2); M_('sangle', '#c9b68c', .85, 0, 0); M_('verni', '#121216', .12, 0, 0); M_('casq', '#40464e', .85, 0, 1); M_('casq2', '#2c3036', .85, 0, 1)
    v = visage(dict(sc=1.06, zc=1.574, m=1.03, menton=1.04, joue=1.06, nez=1.10, nezl=.98, levre=.86, bouche=1.0, sourire=1.0, oeil=1.06, ouv=.62, sourcil=1.35, arc=1.1, cils=False, homme=True, age=.25)); ep = .186; cou(v, 'lin'); b = buste_(ep, 'ton', False, 1.18); pantalon('ton2', .088, 1.16); jupe('ton', 1.05, .84, .160, .188, 6, None, None, amp=.004); cheveux(v, 'court')
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.036); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; lx = q*.088
        with os_('avant%d' % b_): lisr([(sx+.045*cos(a), .001+.046*sin(a), .850) for a in np.linspace(0, 2*pi, F_(25, 13))], .0085, 'cuir', 6, 1); boule(sx+q*.047, -.012, .850, .0065, 'laiton', nu=8, nv=5)
    G.objet('jambes')
    for q in S2:   # la culotte bouffante serrée sous le genou, les bottes lacées
        b_ = 0 if q < 0 else 1; lx = q*.088; f = Glaise((lx-.09, -.21, -.004), (lx+.09, .12, .47), P_(.0045, .007)); f.cone((lx, .002, .43), (lx, .012, .28), .072, .070, .02); f.cone((lx, .012, .28), (lx, .012, .07), .069, .063, .03); f.ell((lx, .032, .042), (.038, .048, .044), .02); f.cone((lx, .010, .058), (q*(.098), -.098, .036), .037, .034, .03); f.ell((q*.099, -.112, .032), (.040, .056, .031), .02); f.D = np.maximum(f.D, .004-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % b_):
            peau(f, 'soulier', N_(2200, 700), 1); lisr([(lx+.076*cos(a), .003+.077*sin(a), .432) for a in np.linspace(0, 2*pi, F_(25, 13))], .0120, 'cuir', 6, 1)
            if not FOU: [lisr([(lx-.018*w, -.0585+.004*(z < .2), z), (lx+.018*w, -.0585+.004*(z < .2), z+.018)], .0022, 'sangle', 4, 1) for z in np.linspace(.12, .37, 11) for w in S2]
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        nappe([[surf(b, x, z, .0065) for x in (-.020, 0, .020)] for z in np.linspace(1.06, 1.38, F_(12, 6))], 'ton2', double=True, vers=(0, -1, 0)); [boule(*surf(b, 0, z, .010), .0075, 'laiton', (1, .5, 1), F_(10, 6), F_(6, 4)) for z in (1.12, 1.18, 1.24, 1.30)]
        for q in S2: _poche(b, q*.092, 1.165, 'ton', 'laiton', .040, .070); lisr([surf(b, q*(.112-.050*t), 1.36-.30*t, .0125) for t in np.linspace(0, 1, F_(9, 5))], .0085, 'sangle', 5, 3); p = A_(surf(b, q*.088, 1.225, .0165)); tube([tuple(p+A_((.015*cos(a), -.002, .013*sin(a)))) for a in np.linspace(0, 2*pi, 13)], .0030, 'laiton', 5)
        _ceint(b, 1.045, .056, 'cuir', .014, 'laiton')
    with os_('buste'):   # la voilure : des bourrelets de toile pliée, en collerette, qui retombent dans le dos comme un capuchon
        e = Glaise((-.32, -.22, 1.12), (.32, .34, 1.60), P_(.0060, .0085))
        for k, (r0, z0, ep_, ry, dy) in enumerate(((.205, 1.392, .044, .74, .030), (.170, 1.438, .040, .80, .034), (.132, 1.474, .034, .90, .034))): e.meche([(r0*cos(a)*(1+.03*sin(a*7+k)), dy+r0*ry*sin(a), z0+.030*max(0, sin(a))-.030*max(0, -sin(a))**2+.006*sin(a*9+k*2)) for a in np.linspace(-pi/2, 3*pi/2, 33)], ep_, .018, 3)
        for k, x in enumerate((-.13, -.045, .045, .13)): e.meche([(x*.95, .150, 1.44), (x*1.1, .215, 1.36), (x*1.12, .222, 1.26), (x*1.0, .180, 1.17+.02*(k % 2))], [.050, .062, .060, .036], .020, 5)
        X, Y, Z = np.meshgrid(*e.ax, indexing='ij', sparse=True); A_g = np.arctan2(Y-.03, X); e.D = (e.D+.0072*np.abs(np.sin(A_g*8.5+2.2*np.sin(Z*19)+1.3*np.sin(A_g*3)))+.0026*np.sin(A_g*23+Z*34+2*np.sin(A_g*5))).astype('f4'); peau(e, 'voile', N_(15000, 3600), 1)
        for q in S2: lisr([(q*.030, -.140, 1.392), (q*.036, -.152, 1.340), (q*.030, -.150, 1.285)], [.0045, .0040, .0050], 'sangle', 5, 3); boule(q*.030, -.150, 1.278, .0075, 'laiton', nu=7, nv=5)
    def tete_():   # la casquette de drap à visière, la moustache cirée
        with G.at(0, .006, .056, rx=-.10):
            Q = np.linspace(0, 2*pi, F_(49, 25)); H = lambda a, r, z: (r*.98*cos(a), .004+r*1.11*sin(a), z+.0035*sin(a*7)*(r > .1)); nappe([[H(a, r, z) for a in Q] for r, z in ((.0955, -.010), (.0975, .018), (.0975, .022))], 'casq2', double=True, vers='dehors'); nappe([[H(a, r, z-.014*max(0, -sin(a))*(r > .108)) for a in Q] for r, z in ((.0985, .022), (.120, .042), (.130, .060), (.120, .077), (.076, .088), (.001, .091))], 'casq', double=True, vers=(0, 0, 1)); boule(0, .004, .092, .009, 'casq2', (1, 1, .5), 9, 5); lisr([H(a, .0985, .020) for a in Q], .0022, 'casq2', 5, 1)
            vi = lambda a, t: ((.0945+.002*t)*cos(a), .004+(.1055+.044*t*max(0, -sin(a))**.8)*sin(a), -.006-.026*t*max(0, -sin(a))**1.1); AV = np.linspace(-pi+.33, -.33, F_(23, 11)); nappe([[vi(a, t) for a in AV] for t in np.linspace(0, 1, F_(6, 4))], 'verni', double=True, vers=(0, 0, 1)); [boule(q*.094, -.030, .002, .0050, 'laiton', nu=7, nv=5) for q in S2]
        for q in S2:
            m = Glaise((-.095, -.140, -.090), (.095, -.040, -.002), P_(.0016, .0026))
            for k in range(8): t = k/7; m.meche([(q*.0010, -.1080+.001*t, -.0420-.0050*t), (q*.016, -.1090+.001*t, -.0475-.0070*t), (q*(.036+.002*t), -.1000, -.0525-.0045*t), (q*(.056+.001*t), -.0890, -.0440-.0030*t), (q*(.0650+.001*t), -.0830, -.0280-.0010*t), (q*(.0625+.001*t), -.0860, -.0160)], [.0030, .0050, .0046, .0030, .0014, .0005], .0018, 7)
            peau(m, 'argent', N_(2800, 700), 1)
    _teteobj(v, tete_); return os_de(v, ep)
# ---------------------------------------------------------------- Montmartre, 1990 : le vieux monsieur aux moineaux, sa Jeanne, le peintre des portraits, la jeune femme à la lanterne (visages inventés)
def _beret(m, tige=True, pen=.10, dx=.012, dz=0.):   # le béret de laine : la bande serrée, la galette qui retombe d'un côté, la petite queue
    with G.at(0, .006, .058+dz, rx=-.12, ry=pen):
        Q = np.linspace(0, 2*pi, F_(53, 27)); H = lambda a, r, z: (r*.99*cos(a)+dx*(r > .10), .006+r*1.10*sin(a), z+.0045*sin(a*3+1)*(r > .1)+.0025*sin(a*8)*(r > .1)); nappe([[H(a, r, z) for a in Q] for r, z in ((.0935, -.010), (.0965, .002), (.0975, .012), (.112, .016), (.128, .024), (.134, .036), (.131, .051), (.112, .066), (.074, .077), (.030, .081), (.001, .0815))], m, double=True, vers='dehors')
        lisr([H(a, .0970, -.006) for a in Q], .0040, m, 6, 1)
        if tige: tube([(dx*.8, .006, .078), (dx, .008, .092), (dx+.004, .012, .102)], .0034, m, 7)
def _ouvert(b, gil, z0, chemise='lin', larg=1.):   # le manteau ouvert : la chemise dans l'échancrure, le gilet, les grands revers
    nappe([[surf(b, x*larg*(.55+.45*t), z0+(1.41-z0)*t, .0030) for x in np.linspace(-.066, .066, F_(11, 6))] for t in np.linspace(0, 1, F_(14, 8))], gil, double=True, vers=(0, -1, 0)); nappe([[surf(b, x*t, 1.225+.187*t, .0050) for x in np.linspace(-.046, .046, F_(9, 5))] for t in np.linspace(.04, 1, F_(10, 6))], chemise, double=True, vers=(0, -1, 0))
def vieux():   # le vieux monsieur du banc : le béret de laine, les lunettes rondes, la barbe blanche, le long manteau à chevrons ouvert sur le gilet et la marinière
    M_('peau', '#efbd9e', .60, 0, 0, 1); M_('ton', '#5f5c38', .92, 0, 1, 3); M_('ton2', '#35322c', .90, 0, 1, 4); M_('gil', '#6f4a2c', .85, 0, 1, 0); M_('cheveu', '#f0ece4', .6, 0, 0, 2); M_('argent', '#ffffff', .6, 0, 0, 0); M_('sourcil', '#ebe6dc', .7, 0, 0, 0); M_('poil', '#f0ece4', .6, 0, 0, 0); M_('poil2', '#ffffff', .6, 0, 0, 0); M_('laine', '#23252c', .95, 0, 1, 0); M_('bleu', '#24375e', .8, 0, 0, 0); M_('soulier', '#5c3722', .35, 0, 0, 0); M_('corne', '#3a2416', .4, 0, 0, 0); M_('chev', '#6d6a44', .92, 0, 0, 0)
    v = visage(dict(sc=1.09, zc=1.578, m=1.05, menton=1.06, joue=1.26, nez=1.10, nezl=1.32, levre=.84, bouche=1.0, sourire=1.55, oeil=1.10, ouv=.50, sourcil=1.9, arc=1.35, cils=False, age=1.0, homme=True, lunettes=True, ouverte=.03, barbe=True)); ep = .184; cou(v); b = buste_(ep, 'ton', False, 1.14); pantalon('ton2', .086, 1.02); souliers('soulier', .086)
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.035); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep
        with os_('avant%d' % b_): lisr([(sx+.0445*cos(a), .001+.0460*sin(a), .862) for a in np.linspace(0, 2*pi, F_(33, 17))], .0030, 'chev', 5, 2); nappe([[(sx+(.0378+.001*t)*cos(a), .001+(.0378+.001*t)*sin(a), .824-.016*t) for a in np.linspace(0, 2*pi, F_(29, 15))] for t in (0, 1)], 'lin', double=True); lisr([(sx+.0392*cos(a), .001+.0392*sin(a), .815) for a in np.linspace(0, 2*pi, F_(25, 13))], .0016, 'bleu', 4, 1)
    ouv = .40   # les pans du manteau, qui suivent les cuisses
    def bas(a, t, d=0.): r = .164+.050*t**.9+d; w = .006*(.2+1.1*t)*(sin(a*6+.6)+.4*sin(a*13)); return ((r+w)*cos(a), (r*(.82+.12*t)+w)*sin(a)+.012*t, 1.060-.500*t+.004*sin(a*5)*t)
    poids = lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.55); G.objet('buste')
    with os_('bassin', poids):
        o_ = lambda t: ouv*(.55+.75*t); A9 = lambda t: np.linspace(-pi/2+o_(t), 3*pi/2-o_(t), F_(84, 40)); T9 = np.linspace(0, 1, F_(18, 9)); nappe([[bas(a, t) for a in A9(t)] for t in T9], 'ton', vers='dehors'); nappe([[bas(a, t, -.005) for a in A9(t)] for t in T9], 'ton2', double=True)
        for k in (0, -1): lisr([bas(A9(t)[k], t, -.002) for t in T9], .0042, 'ton', 6, 2)
        lisr([bas(a, 1, -.002) for a in A9(1)[::2]], .0040, 'ton', 6, 2)
        for q in S2: P9 = lambda u, w, e=.006: bas(-pi/2+q*(1.02+.46*u), .30+.20*w, e); nappe([[P9(u, w, .008) for u in np.linspace(-.5, .5, 7)] for w in (0, .3)], 'ton', double=True, vers='dehors'); lisr([P9(u, .3, .009) for u in np.linspace(-.5, .5, 7)], .0024, 'chev', 5, 2)   # les rabats des poches
    with os_('bassin'): nappe([[(.138*cos(a), .112*sin(a)-.002, 1.02-.15*t) for a in np.linspace(-pi/2-.80, -pi/2+.80, 13)] for t in (0, .5, 1)], 'ton2', double=True)
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        _ouvert(b, 'gil', 1.045); [lisr([surf(b, x*t, 1.225+.187*t, .0066) for x in np.linspace(-.044, .044, F_(9, 6))], .0032, 'bleu', 4, 1) for t in (.18, .34, .50, .66, .82, .97)]; [boule(*surf(b, 0, z, .0066), .0056, 'corne', (1, .55, 1), 9, 6) for z in (1.205, 1.165, 1.125, 1.085)]
        for q in S2: nappe([[surf(b, q*(.036+.030*t**.7+(.016+.036*sin(pi*min(1, t*1.02))+.010*sm((t-.72)/.05)*(1-sm((t-.88)/.08)))*u), 1.045+.367*t, .007+.0068*sin(pi*(.18+.82*u))) for u in np.linspace(0, 1, F_(8, 5))] for t in np.linspace(0, 1, F_(18, 10))], 'ton', double=True, vers=(0, -1, 0)); lisr([surf(b, q*(.036+.030*t**.7+.016+.036*sin(pi*min(1, t*1.02))+.010*sm((t-.72)/.05)*(1-sm((t-.88)/.08))), 1.045+.367*t, .0095) for t in np.linspace(.02, 1, F_(18, 10))], .0016, 'chev', 4, 1)
        for z in (1.10, 1.045): boule(*surf(b, .078, z, .0115), .0085, 'corne', (1, .45, 1), 12, 7)
        nappe([[((.060+.030*t)*cos(a), .010+(.056+.028*t)*sin(a), 1.470-.046*t+.016*(1-t)*max(0, sin(a))) for a in np.linspace(-pi/2+.42, 3*pi/2-.42, F_(36, 18))] for t in np.linspace(0, 1, 5)], 'ton', double=True, vers='dehors')
    with os_('buste'): lisr([((.056)*cos(a), .004+.054*sin(a), 1.428+.012*sin(a)) for a in np.linspace(0, 2*pi, F_(33, 17))], .0050, 'lin', 6, 2)
    barbe_(v)
    with dans_tete(v):   # les cheveux blancs courts, sur la nuque et les tempes
        c = Glaise((-.12, -.10, -.09), (.12, .14, .10), P_(.0026, .0042)); Rk = np.random.default_rng(7); c.ell((0, .020, .016), (.0860, .1010, .0900), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(np.maximum(c.D, (Z-.074)), np.maximum((-.030-.55*(.066-Z))*1.0-Y+.0, -.052-Z-.10*np.maximum(0, Y))).astype('f4')
        for k in range(F_(170, 70)): a = -.12+(pi+.24)*((k*.618034) % 1); z = .062-.108*Rk.random()*(.30+.70*max(0, sin(a))); e = (lambda r, zz: ((.0850)*cos(a+(.04-zz)*.3)*r, .019+(.1000)*sin(a+(.04-zz)*.3)*r, zz)); c.meche([e(.985, z+.018), e(1.010, z+.002), e(1.004, z-.016), e(.975, z-.028)], [.0030, .0058, .0050, .0012], .0022, 5)
        with os_('tete'): peau(c, 'cheveu', N_(9000, 2200), 1)
    _teteobj(v, moustache_); _teteobj(v, lambda: _beret('laine', True, .09)); return os_de(v, ep)
def jeanne():   # Jeanne, sa femme : le chignon haut, les lunettes rondes, le gilet de laine, la jupe (le jeu la montre en lumière)
    M_('ton', '#8a7a9a', .9, 0, 1, 3); M_('ton2', '#c9b8c8', .9, 0, 1, 4); M_('cheveu', '#eeeaf0', .6, 0, 0, 2); M_('sourcil', '#dcd6dc', .7, 0, 0, 0)
    global _CHIGNON_PLEIN; _CHIGNON_PLEIN = True
    try: return _passant(dict(sc=1.05, zc=1.564, m=.99, joue=1.26, nez=1.0, nezl=1.10, levre=.90, bouche=1.0, sourire=1.65, oeil=1.08, arc=1.35, ouv=.46, age=.85, lunettes=True, sourcil=.9), 'chignon', True, True)
    finally: _CHIGNON_PLEIN = False
def peintre():   # le peintre : le béret grenat, la blouse bleue tachée de couleurs, le foulard, la moustache en croc et la barbiche
    M_('peau', '#e6b491', .60, 0, 0, 1); M_('ton', '#41628c', .90, 0, 1, 3); M_('ton2', '#3a3530', .90, 0, 1, 4); M_('laine', '#7c1e26', .95, 0, 1, 0); M_('foul', '#c9862a', .8, 0, 1, 0); M_('cheveu', '#6e665e', .6, 0, 0, 2); M_('argent', '#a39a8e', .6, 0, 0, 2); M_('sourcil', '#544c44', .7, 0, 0, 0); M_('soulier', '#2a1c14', .4, 0, 0, 0); TA = [('ta%d' % i, c) for i, c in enumerate(('#c8322a', '#e8b428', '#f4efe4', '#3f8a58', '#26407a', '#d8743a'))]; [M_(n, c, .45, 0, 0, 0) for n, c in TA]; M_('nacre', '#efe8d8', .3, 0, 0, 0)
    v = visage(dict(sc=1.07, zc=1.576, m=1.0, menton=1.02, joue=1.0, nez=1.18, nezl=1.02, busque=.55, levre=.88, bouche=1.02, sourire=1.2, oeil=1.04, ouv=.54, sourcil=1.7, arc=1.3, cils=False, age=.65, homme=True)); ep = .182; cou(v); b = buste_(ep, 'ton', False, 1.13); pantalon('ton2', .085, 1.0); souliers('soulier', .085); jupe('ton', 1.075, .70, .152, .208, 8, 'ton', None, amp=.009); cheveux(v, 'court')
    Rk = np.random.default_rng(3)
    for q in S2:
        manche(q, ep, 'ton', z1=.815, fin=.038); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep
        with os_('avant%d' % b_):
            lisr([(sx+.0430*cos(a), .001+.0445*sin(a), .842) for a in np.linspace(0, 2*pi, F_(33, 17))], .0042, 'ton', 5, 2)
            for k in range(F_(9, 5)): a = -pi/2+Rk.uniform(-1.3, 1.3); boule(sx+.0445*cos(a), .0460*sin(a), Rk.uniform(.85, .98), Rk.uniform(.003, .008), TA[k % 6][0], (1, .30, 1.2), 7, 4)
    G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        nappe([[surf(b, x, z, .0060) for x in (-.018, 0, .018)] for z in np.linspace(1.06, 1.385, F_(12, 6))], 'ton', double=True, vers=(0, -1, 0)); [boule(*surf(b, 0, z, .0090), .0070, 'nacre', (1, .5, 1), F_(10, 6), F_(6, 4)) for z in (1.12, 1.19, 1.26, 1.33)]
        for q in S2: _poche(b, q*.086, 1.170, 'ton', 'nacre', .044, .070); [lisr([surf(b, q*(.040+.011*k), z, .0050+.0012*(k % 2)) for z in np.linspace(1.255, 1.375, F_(9, 5))], .0032, 'ton', 5, 2) for k in range(5)]   # les fronces de l'empiècement
        for k in range(F_(26, 12)): x, z = Rk.uniform(-.115, .115), Rk.uniform(1.07, 1.34); boule(*surf(b, x, z, .0062), Rk.uniform(.0035, .0100), TA[k % 6][0], (1, .25, Rk.uniform(.6, 1.6)), 8, 4)
        for q in S2: nappe([[surf(b, q*(.004+(.012+.060*t)*u), 1.345+.072*t, .006+.007*sin(pi*u)) for u in np.linspace(0, 1, F_(6, 4))] for t in np.linspace(0, 1, F_(6, 4))], 'ton', double=True, vers=(0, -1, 0))
    with os_('buste'):   # le foulard noué
        e = Glaise((-.11, -.17, 1.27), (.11, .11, 1.50), P_(.0040, .0062)); [e.meche([(.062*cos(a+k), .006+.060*sin(a+k)-.005*k, 1.446-.016*k+.006*sin(a*2)) for a in np.linspace(0, 2*pi, 13)], .0165, .008, 3) for k in (0, 1)]; e.ell((0, -.078, 1.415), (.018, .014, .016), .006); e.meche([(.004, -.082, 1.41), (.026, -.106, 1.365), (.034, -.122, 1.310)], [.012, .019, .006], .006, 6, plat=(1, .45)); e.meche([(-.004, -.082, 1.41), (-.022, -.108, 1.370), (-.024, -.122, 1.325)], [.012, .017, .005], .006, 6, plat=(1, .45)); peau(e, 'foul', N_(4200, 1100), 1)
    def tete_():
        _beret('laine', True, -.16, -.016, .013)
        for q in S2:   # la moustache relevée en croc
            m = Glaise((-.095, -.140, -.090), (.095, -.040, -.002), P_(.0016, .0026))
            for k in range(8): t = k/7; m.meche([(q*.0010, -.1085+.001*t, -.0420-.0050*t), (q*.017, -.1095+.001*t, -.0480-.0070*t), (q*(.036+.002*t), -.1005, -.0530-.0045*t), (q*(.052+.001*t), -.0905, -.0470-.0030*t), (q*(.0590+.001*t), -.0860, -.0370-.0010*t)], [.0030, .0048, .0042, .0024, .0006], .0018, 7)
            peau(m, 'argent', N_(2600, 700), 1)
        c = Glaise((-.045, -.145, -.170), (.045, -.055, -.070), P_(.0018, .0030))
        for k in range(F_(26, 14)): u = -1+2*((k*.618034) % 1); c.meche([(u*.020, -.092+.010*u*u, -.093), (u*.021, -.1010+.012*u*u, -.112), (u*.013, -.1020+.008*u*u, -.133), (u*.004, -.1000, -.152-.008*(1-u*u))], [.0040, .0058, .0048, .0010], .0026, 5)
        peau(c, 'argent', N_(3600, 900), 1)
    _teteobj(v, tete_); return os_de(v, ep)
def lanterniere():   # la jeune femme à la lanterne : le long manteau crème, la grosse écharpe rouille, la masse de boucles auburn
    M_('peau', '#f0c8a8', .60, 0, 0, 1); M_('ton', '#d9cbb0', .85, 0, 1, 3); M_('ton2', '#a4512c', .88, 0, 1, 4); M_('cheveu', '#7a3d20', .5, 0, 0, 2); M_('sourcil', '#5c3018', .7, 0, 0, 0); M_('soulier', '#4a2a1a', .35, 0, 0, 0); M_('iris1', '#4f7048', .2, 0, 0, 5); M_('iris2', '#8fb074', .2, 0, 0, 5)
    return _passant(dict(sc=1.03, m=.96, joue=1.12, nez=.84, nezl=.92, levre=1.12, sourire=1.25, oeil=1.10, arc=1.25, ouv=.62, sourcil=1.0), 'boucles', True, True, True)
def noel():   # le Père Noël : le manteau rouge bordé de fourrure, la ceinture à boucle d'or, les bottes, le bonnet qui retombe, la grande barbe (visage inventé)
    M_('peau', '#f0b898', .60, 0, 0, 1); M_('ton', '#b01420', .90, 0, 1, 3); M_('ton2', '#8a0f1a', .90, 0, 1, 4); M_('fourr', '#f6f2ea', .95, 0, 1, 0); M_('cheveu', '#f6f3ee', .6, 0, 0, 2); M_('argent', '#ffffff', .6, 0, 0, 0); M_('sourcil', '#f2eee6', .7, 0, 0, 0); M_('poil', '#f6f3ee', .6, 0, 0, 0); M_('poil2', '#ffffff', .6, 0, 0, 0); M_('soulier', '#17120f', .30, 0, 0, 0); M_('ceint', '#17120f', .35, 0, 0, 0); M_('boucle', '#e0ac40', .3, .9, 0, 0); M_('corne', '#3a2416', .4, 0, 0, 0)
    v = visage(dict(sc=1.10, zc=1.578, m=1.12, menton=1.08, joue=1.62, nez=1.06, nezl=1.36, levre=.92, bouche=1.05, sourire=1.8, oeil=1.10, ouv=.50, sourcil=2.1, arc=1.45, cils=False, age=.8, homme=True, ouverte=.03, barbe=True)); ep = .200; cou(v); b = buste_(ep, 'ton', False, 1.46); pantalon('ton2', .092, 1.12); souliers('soulier', .092, 'soulier'); Rk = np.random.default_rng(12)
    def fourrure(P, r, n, os_n, w=None):   # un bourrelet de fourrure, touffe après touffe
        P = A_(P); mn, mx = P.min(0)-r*2.2, P.max(0)+r*2.2; c = Glaise(tuple(mn), tuple(mx), P_(.0052, .0078)); c.meche([tuple(p) for p in P], r, .006, 3)
        for k in range(F_(n, n//3)): p = P[int(Rk.integers(len(P)))]; d = Rk.normal(size=3); d /= np.linalg.norm(d); e = p+d*r*.80; c.meche([tuple(e), tuple(e+d*r*.34+A_((0, 0, -r*.20))), tuple(e+d*r*.36+A_((0, 0, -r*.62)))], [r*.34, r*.26, r*.05], r*.14, 4)
        with os_(os_n, w): peau(c, 'fourr', N_(2400, 700), 1)
    for q in S2:
        manche(q, ep, 'ton', z1=.830, fin=.042); main_(q, ep); b_ = 0 if q < 0 else 1; sx = q*ep; fourrure([(sx+.046*cos(a), .001+.048*sin(a), .846) for a in np.linspace(0, 2*pi, 13)], .021, 90, 'avant%d' % b_)
        lisr_ = [(q*.092+.060*cos(a), .012+.062*sin(a), .368) for a in np.linspace(0, 2*pi, 13)]; fourrure(lisr_, .020, 80, 'tibia%d' % b_)
        with os_('tibia%d' % b_): nappe([[(q*.092+rr*cos(a)+.002*sin(a*3+zz*40), .012+(rr+.003)*sin(a), zz) for a in np.linspace(0, 2*pi, F_(29, 15))] for zz, rr in ((.075, .050), (.13, .060), (.20, .066), (.28, .070), (.36, .070))], 'soulier', vers='dehors')
    # les pans du manteau, leur bord de fourrure
    def bas(a, t, d=0.): r = .222+.050*t**.9+d; w = .007*(.2+1.1*t)*(sin(a*6+.6)+.4*sin(a*13)); return ((r+w)*cos(a), (r*(.93+.05*t)+w)*sin(a)+.004*t, 1.050-.350*t+.004*sin(a*5)*t)
    poids = lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.62); o_ = lambda t: .05+.34*t; A9 = lambda t: np.linspace(-pi/2+o_(t), 3*pi/2-o_(t), F_(84, 40)); T9 = np.linspace(0, 1, F_(16, 8)); G.objet('buste')
    with os_('bassin', poids): nappe([[bas(a, t) for a in A9(t)] for t in T9], 'ton', vers='dehors'); nappe([[bas(a, t, -.005) for a in A9(t)] for t in T9], 'ton2', double=True)
    fourrure([bas(a, 1, .002) for a in A9(1)[::F_(4, 2)]], .024, 260, 'bassin', poids); [fourrure([bas(A9(t)[k], t, .004) for t in np.linspace(.06, 1, 8)], .017, 70, 'bassin', poids) for k in (0, -1)]
    fourrure([surf(b, .004*sin(z*30), z, .010) for z in np.linspace(1.10, 1.40, 10)], .019, 100, 'buste'); fourrure([(.074*cos(a), .010+.072*sin(a), 1.438-.012*max(0, -sin(a))) for a in np.linspace(0, 2*pi, 15)], .026, 160, 'buste')
    CE = lambda a, z, e=0.: ((.222+e)*cos(a), (.212+e)*sin(a)-.002, z)
    with os_('bassin'):   # la ceinture de cuir, la grande boucle
        nappe([[CE(a, z, e) for a in np.linspace(0, 2*pi, F_(61, 31))] for z, e in ((1.030, 0), (1.028, .009), (1.052, .011), (1.076, .009), (1.074, 0))], 'ceint', vers='dehors'); yb = -.228; lisr([(-.040, yb, 1.018), (.040, yb, 1.018), (.040, yb, 1.086), (-.040, yb, 1.086), (-.040, yb, 1.018)], .0070, 'boucle', 8, 1); lisr([(-.040, yb-.004, 1.052), (.010, yb-.008, 1.053)], .0045, 'boucle', 7, 2)
    barbe_(v)
    with dans_tete(v):   # la grande barbe : des boucles longues sur la poitrine ; les cheveux blancs sur la nuque
        c = Glaise((-.120, -.170, -.300), (.120, .070, -.060), P_(.0036, .0056)); wj = lambda V: (IO['machoire'], .55*np.ones(len(V)))
        for k in range(F_(120, 54)): u = -1+2*((k*.618034) % 1); h = Rk.uniform(0, 1); z0 = -.078-.055*h; y0 = -.088+.062*u*u+.012*h; L9 = (.150-.075*u*u)*(1-.35*h); c.meche([(u*.074, y0, z0), (u*.080+.006*sin(k*2.1), y0-.022, z0-L9*.35), (u*.066+.009*sin(k*2.1+1.5), y0-.020, z0-L9*.72), (u*.044+.008*sin(k*2.1+3), y0-.004, z0-L9)], [.0085, .0125, .0095, .0015], .0040, 6)
        with os_('tete', wj): peau(c, 'cheveu', N_(11000, 2800), 1)
        c = Glaise((-.125, -.09, -.130), (.125, .150, .090), P_(.0030, .0048))
        for k in range(F_(150, 64)): a = -.20+(pi+.40)*((k*.618034) % 1); z = .050-.060*Rk.random(); r = 1.0+.02*Rk.random(); c.meche([(.086*cos(a)*r, .019+.100*sin(a)*r, z), (.094*cos(a)*r, .022+.110*sin(a)*r, z-.045), (.092*cos(a+.1)*r, .024+.108*sin(a+.1)*r, z-.090), (.080*cos(a)*r, .020+.094*sin(a)*r, z-.112)], [.0060, .0100, .0080, .0014], .0034, 5)
        for q in S2:   # les favoris qui fondent dans la barbe
            for k in range(F_(26, 12)): u = Rk.random(); a = -.20-.62*u; c.meche([(q*.086*cos(a), .012+.100*sin(a), .036-.040*u), (q*.091*cos(a), .006+.106*sin(a), -.010-.030*u), (q*.088*cos(a), .002+.106*sin(a), -.060-.020*u), (q*.078*cos(a), .000+.100*sin(a), -.105-.010*u)], [.0040, .0080, .0085, .0014], .0040, 5)
        with os_('tete'): peau(c, 'cheveu', N_(9000, 2200), 1)
    def tete_():
        moustache_()
        for q in S2:   # la grosse moustache par-dessus
            m = Glaise((-.090, -.145, -.100), (.090, -.050, -.015), P_(.0020, .0032)); [m.meche([(q*.0015, -.1090+.0012*t, -.0420-.0060*t), (q*.018, -.1130+.0012*t, -.0490-.0085*t), (q*(.038+.003*t), -.1010, -.0600-.0070*t), (q*(.056+.003*t), -.0860, -.0620-.0030*t), (q*(.066+.002*t), -.0800, -.0500)], [.0036, .0064, .0060, .0040, .0008], .0024, 7) for t in np.linspace(0, 1, 8)]; peau(m, 'argent', N_(3000, 800), 1)
        with G.at(0, .008, .052, rx=-.16):   # le bonnet, sa bande de fourrure, son pompon
            c = Glaise((-.16, -.16, -.04), (.23, .20, .24), P_(.0040, .0062)); c.ell((0, .010, .040), (.098, .112, .070), .01); c.meche([(0, .012, .060), (.012, .020, .120), (.050, .030, .160), (.105, .036, .150), (.145, .036, .095), (.156, .034, .040)], [.088, .070, .052, .038, .028, .018], .022, 7); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, .004-Z).astype('f4') if False else (c.D+.0030*np.sin(X*62+Z*48)*np.exp(-((Z-.11)/.06)**2)).astype('f4'); peau(c, 'ton', N_(5000, 1300), 1)
    with dans_tete(v): pass
    _teteobj(v, tete_); T_ = lambda p: tuple(A_(p)@v['TM'].T+v['TT']); W = lambda p: (lambda x, y, z: (x, .008+y*cos(-.16)-z*sin(-.16), .052+y*sin(-.16)+z*cos(-.16)))(*p)
    fourrure([T_(W((.099*cos(a), .010+.113*sin(a), .010))) for a in np.linspace(0, 2*pi, 17)], .024, 200, 'tete'); fourrure([T_(W((.158+.004*cos(a), .034+.004*sin(a), .022))) for a in np.linspace(0, 6, 5)], .032, 60, 'tete'); return os_de(v, ep)
# ======================================================================= S.O.S. Fantômes (10.504) : quatre chasseurs aux visages inventés, la combinaison, le paquetage à protons, la lance (à part, sur l'avant-bras droit)
TRAITS = dict(A=((0, 0, .5, 1), (.5, 1, 1, 0), (.2, .38, .8, .38)), E=((0, 0, 0, 1), (0, 1, .8, 1), (0, .52, .65, .52), (0, 0, .8, 0)), G=((.9, .85, .4, 1), (.4, 1, 0, .5), (0, .5, .4, 0), (.4, 0, .9, .15), (.9, .15, .9, .48), (.9, .48, .5, .48)), I=((.4, 0, .4, 1),), K=((0, 0, 0, 1), (0, .45, .85, 1), (.25, .6, .9, 0)), M=((0, 0, 0, 1), (0, 1, .5, .4), (.5, .4, 1, 1), (1, 1, 1, 0)), N=((0, 0, 0, 1), (0, 1, .85, 0), (.85, 0, .85, 1)), O=((.45, 1, 0, .5), (0, .5, .45, 0), (.45, 0, .9, .5), (.9, .5, .45, 1)), R=((0, 0, 0, 1), (0, 1, .75, .85), (.75, .85, .7, .55), (.7, .55, 0, .48), (.3, .48, .85, 0)), S=((.8, .9, .1, .85), (.1, .85, .1, .55), (.1, .55, .8, .45), (.8, .45, .75, .08), (.75, .08, 0, .08)), T=((.45, 0, .45, 1), (0, 1, .9, 1)), V=((0, 1, .45, 0), (.45, 0, .9, 1)), W=((0, 1, .25, 0), (.25, 0, .5, .7), (.5, .7, .75, 0), (.75, 0, 1, 1)), Y=((0, 1, .45, .5), (.9, 1, .45, .5), (.45, .5, .45, 0)))
def _brode(b, mot, x, z, h, m, e):   # un nom brodé, lettre à lettre
    p = h*1.12; x0 = x+p*len(mot)/2-p*.44   # (lu de face : la première lettre à la droite de l'homme)
    for i, c in enumerate(mot): [lisr([surf(b, x-p*len(mot)/2+p*(i+.10)+a*h*.74, z+q*h, e) for a, q in ((u, v), (u2, v2))], .0011, m, 4, 1) for u, v, u2, v2 in TRAITS[c]]
def _tuyau(P, r, m, n=6): lisr(P, r, m, F_(9, 6), F_(n, 3))
def _axe_y(x, y, z): return G.at(x, y, z, rx=-pi/2)   # un tour dont l'axe sort du dos
def _sac():   # le paquetage : l'armature, l'accélérateur rond et ses quatre lentilles, la pile, le générateur, le filtre, les câbles
    G.objet('buste'); R = np.random.default_rng(3); k = F_(40, 18); q9 = F_(12, 7)
    with os_('buste'):
        bx(-.150, .150, .128, .142, .800, 1.405, 'pnoir', .006)
        for q in S2: _tuyau([(q*.155, .122, .800), (q*.158, .120, 1.10), (q*.150, .118, 1.36), (q*.110, .118, 1.43), (0, .118, 1.44)], .0085, 'cadre', 5); _tuyau([(q*.155, .122, .84), (q*.09, .112, .85), (0, .108, .85)], .0075, 'cadre', 3)
        # l'accélérateur : le grand disque
        with _axe_y(0, .142, .945):
            lathe(0, 0, 0, [(.160, 0), (.163, .018), (.163, .058), (.156, .072), (.138, .078), (.134, .070), (.062, .070), (.058, .092), (.044, .098), (.018, .098), (0, .098)], 'pack', k); lathe(0, 0, .030, [(.1650, 0), (.1665, .004), (.1665, .012), (.1650, .016)], 'alu', k)
            for i in range(4):
                a = pi/4+i*pi/2; X, Y = .098*cos(a), .098*sin(a); lathe(X, Y, .070, [(.0275, 0), (.0275, .014), (.0235, .018), (.0205, .015)], 'alu', F_(20, 10)); boule(X, Y, .080, .0205, 'lent', (1, 1, .55), F_(14, 8), F_(8, 5)); FOU or [boule(X+.0325*cos(t), Y+.0325*sin(t), .071, .0028, 'alu', (1, 1, .8), 6, 4) for t in np.arange(4)*pi/2]
            FOU or [boule(.150*cos(t), .150*sin(t), .073, .0036, 'alu', (1, 1, .7), 7, 4) for t in np.arange(12)*pi/6+.12]
            nappe([[(r*cos(t), r*sin(t), .0935+.0005*0) for t in np.linspace(.4, 1.9, 9)] for r in (.024, .040)], 'jaune', double=True)
        bx(-.026, .026, .150, .226, 1.095, 1.125, 'pack', .005)
        # le générateur du haut, ses ailettes, l'embiellage
        bx(-.128, .040, .142, .235, 1.120, 1.345, 'pack', .012); bx(-.115, .028, .232, .250, 1.215, 1.330, 'pack2', .006)
        for i in range(F_(7, 4)): z = 1.228+i*(.090/(F_(7, 4)-1)); bx(-.106, .019, .249, .2555, z-.0036, z+.0036, 'alu', .001)
        with _axe_y(-.045, .235, 1.168): lathe(0, 0, 0, [(.036, 0), (.036, .016), (.030, .022), (.012, .022), (.012, .034), (0, .034)], 'alu', F_(24, 12)); bx(-.005, .040, -.006, .006, .030, .037, 'pnoir', .002); lathe(.034, 0, .034, [(.007, 0), (.007, .020), (0, .021)], 'rouge', q9)
        # la pile à barres bleues, le voyant
        bx(-.158, -.132, .150, .222, 1.090, 1.290, 'pnoir', .004); [bx(-.1605, -.157, .172, .200, z-.0045, z+.0045, 'bleul', .0008) for z in np.linspace(1.105, 1.272, F_(15, 8))]
        # la colonne de droite : le filtre percé, la bobine, le robinet
        lathe(.092, .188, 1.105, [(.040, 0), (.043, .006), (.043, .100), (.036, .110), (.036, .128), (.043, .136), (.043, .150), (.038, .154)], 'pnoir', F_(28, 14)); [lathe(.092, .188, z, [(.0440, 0), (.0465, .003), (.0465, .007), (.0440, .010)], 'cuivre', F_(24, 12)) for z in np.linspace(1.118, 1.186, F_(5, 3))]
        lathe(.090, .186, 1.262, [(.047, 0), (.050, .006), (.050, .076), (.044, .088), (.020, .092), (0, .092)], 'alu', F_(30, 14)); FOU or [boule(.090+.0495*cos(t), .186+.0495*sin(t), z, .0080, 'pnoir', (1, 1, 1), 8, 5) for z in (1.288, 1.318) for t in np.linspace(.1, 2.9, 5)]
        lathe(.090, .186, 1.354, [(.012, 0), (.012, .040), (.018, .044), (.018, .056), (.010, .060), (0, .060)], 'pnoir', q9)
        # l'antenne, la poignée, les étiquettes
        _tuyau([(-.110, .190, 1.345), (-.110, .190, 1.445)], .0055, 'alu', 1); boule(-.110, .190, 1.452, .0105, 'rouge', nu=9, nv=6); _tuyau([(-.050, .165, 1.345), (-.046, .165, 1.385), (.010, .165, 1.385), (.014, .165, 1.345)], .0070, 'pnoir', 4)
        bx(-.118, -.060, .2345, .2375, 1.128, 1.146, 'jaune', .0006); [bx(-.116+i*.010, -.111+i*.010, .2374, .2384, 1.129, 1.145, 'pnoir', .0002) for i in range(6)]; bx(-.012, .034, .2345, .2375, 1.128, 1.141, 'rouge', .0006); bx(-.034, .034, .2175, .2205, .806, .818, 'jaune', .0006) if False else None
        # les câbles : le ruban de couleurs, les durites
        for i, c in enumerate(('rouge', 'orange', 'jaune', 'vertf', 'bleul', 'violet')): x = -.098+.0052*i; lisr([(x, .200, 1.345), (x+.004, .196, 1.392), (x-.012, .150, 1.428), (x-.022, .120, 1.40)], .0027, c, 4, F_(6, 3))
        _tuyau([(.040, .200, 1.300), (.062, .238, 1.275), (.118, .262, 1.200), (.150, .226, 1.080), (.142, .190, 1.010)], .0085, 'rougeh'); _tuyau([(-.030, .245, 1.340), (.018, .280, 1.372), (.066, .246, 1.376), (.090, .214, 1.352)], .0060, 'bleul'); _tuyau([(-.140, .200, 1.090), (-.178, .222, 1.040), (-.176, .206, .960), (-.150, .188, .910)], .0100, 'pnoir'); _tuyau([(.128, .190, 1.140), (.170, .214, 1.120), (.182, .204, 1.040), (.158, .180, .985)], .0062, 'jauneh')
        # la durite de la lance : du bas du sac, elle passe sous le bras droit
        _tuyau([(-.110, .186, .835), (-.170, .205, .800), (-.225, .150, .775), (-.238, .060, .800), (-.226, .010, .850)], .0118, 'pnoir', 8); FOU or [lathe(-.112, .186, .822, [(.0165, 0), (.0175, .004), (.0175, .020), (.0150, .024)], 'alu', 12)]
def _lance(ep):   # la lance à protons, dans la main droite : le corps noir, le réservoir, les tubes, l'embout orange
    G.objet('canon'); X = -ep+.030; q9 = F_(14, 8)
    with os_('avant0'):
        bx(X-.021, X+.021, -.036, .024, .650, .800, 'pnoir', .005); bx(X-.017, X+.017, -.066, -.036, .690, .775, 'pack2', .004); bx(X+.021, X+.026, -.026, .012, .690, .770, 'alu', .001)
        lathe(X, .004, .468, [(.0125, 0), (.0125, .182)], 'alu', q9); lathe(X, .004, .440, [(.0175, 0), (.0195, .003), (.0195, .030), (.0125, .036)], 'orange', q9); lathe(X, .004, .424, [(.0045, 0), (.0085, .004), (.0085, .016)], 'alu', q9); [lathe(X, .004, z, [(.0125, 0), (.0170, .002), (.0170, .008), (.0125, .010)], 'cuivre', q9) for z in np.linspace(.600, .634, F_(3, 2))]
        lathe(X, -.030, .545, [(.0070, 0), (.0070, .105)], 'pnoir', 8); lathe(X, -.018, .520, [(.0165, 0), (.0185, .003), (.0185, .012), (.0165, .015)], 'pnoir', q9)
        with G.at(X, .024, .600, rx=-.42): lathe(0, 0, 0, [(.0145, 0), (.0160, .004), (.0160, .012), (.0140, .016), (.0160, .024), (.0140, .032), (.0160, .040), (.0140, .048), (.0150, .062)], 'pnoir', q9)
        lisr([(X+.024, -.020, .690), (X+.034, -.034, .640), (X+.018, -.026, .570)], .0032, 'rougeh', 5, 4); lisr([(X, .012, .800), (X-.004, .030, .835), (X-.030, .050, .845)], .0100, 'pnoir', 8, 4)
        [bx(X+.0258, X+.0275, y-.004, y+.004, .735, .743, c, .0008) for y, c in ((-.018, 'rouge'), (-.006, 'jaune'), (.006, 'vertf'))]; boule(X, -.052, .779, .0055, 'lent', nu=8, nv=5)
def _houppe(v, haut=1., vers=0.):   # la grande mèche rejetée en arrière : des mèches fines, couchées l'une sur l'autre
    with dans_tete(v):
        c = Glaise((-.12, -.15, .02), (.12, .14, .23), P_(.0022, .0036)); n = 21; Rh = np.random.default_rng(4)
        for r_ in range(4):
            for i in range(n): u = i/(n-1)*2-1+Rh.normal()*.02; w = max(0, 1-u*u)**.6; y0 = -.066-.012*w+.020*r_; h = haut*(.030*w-.004*r_*w+Rh.uniform(-.004, .004)); c.meche([(u*.060, y0+.006, .080+.022*w+.010*r_), (u*.064+vers*.008, y0-.006*w+.004, .100+.018*w+h*.75), (u*.066+vers*.018, y0+.030, .106+.020*w+h), (u*.064+vers*.024, y0+.070, .098+.028*w+h*.55), (u*.058+vers*.026, y0+.105, .078+.036*w)], [.0045, .0064, .0062, .0052, .0012], .0010, 8)
        def th(V): p = loc(V, v['TM'], v['TT']); return (1+.24*np.sin(p[:, 0]*330+p[:, 1]*30)*np.sin(p[:, 0]*137+1))[:, None]*np.ones(3)
        with os_('tete', None, th): peau(c, 'cheveu', N_(15000, 3000), 1)
def _ras(v):   # les cheveux crépus taillés très court : la ligne nette du front, les tempes dégagées
    with dans_tete(v):
        c = Glaise((-.13, -.13, -.12), (.13, .15, .16), P_(.0020, .0034)); c.ell((0, .016, .030), (.0835, .0995, .1010), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); Rn = np.random.default_rng(8); B_ = np.random.default_rng(8).normal(size=tuple((np.array(c.D.shape)+1)//2)); B_ = np.repeat(np.repeat(np.repeat(B_, 2, 0), 2, 1), 2, 2)[:c.D.shape[0], :c.D.shape[1], :c.D.shape[2]]
        l = np.where(Y < -.028, .070-.10*np.clip(np.abs(X)-.040, 0, 1)*0, np.where(Y < .000, .012, -.052+.0*Y)); f_ = np.maximum(np.maximum(.072-Z, 0-(Y+.028)-.0)*0+np.where(Y < -.030, .070-Z, np.where(Y < -.004, np.minimum(.070-Z, 9), -.055-Z)), -9.); D2 = np.where(Y < -.034, .070-Z, np.where(Y < .002, .070-(Y+.034)*1.6-Z, -.050-Z)); c.D = np.maximum(c.D+.0011*B_, D2*.75).astype('f4')
        with os_('tete'): peau(c, 'crepu', N_(15000, 3600), 1)
def _chasseur(o, mot, ch='court', cheveu='#5a3a22', gros=1.06, plus=None, clair='#e9b795'):
    for n, c, r, m, e, g in (('peau', clair, .55, 0, 0, 1), ('ton', '#b79f72', .86, 0, 1, 3), ('ton2', '#ae966a', .86, 0, 1, 4), ('cheveu', cheveu, .5, 0, 0, 2), ('crepu', cheveu, .95, 0, 1, 2), ('argent', cheveu, .5, 0, 0, 2), ('sourcil', cheveu, .6, 0, 0, 0), ('soulier', '#141317', .30, 0, 0, 0), ('pnoir', '#1b1c21', .55, .1, 0, 0), ('pack', '#474a51', .5, .15, 0, 0), ('pack2', '#2c2e34', .55, .1, 0, 0), ('cadre', '#4a4d55', .4, .5, 0, 0), ('alu', '#c3c7cd', .28, .85, 0, 0), ('cuivre', '#c4813e', .3, .85, 0, 0), ('lent', '#ff2418', .12, 0, 0, 0), ('jaune', '#f2c21c', .5, 0, 0, 0), ('jauneh', '#d9ac22', .5, 0, 0, 0), ('rouge', '#d8231e', .4, 0, 0, 0), ('rougeh', '#a81f1c', .45, 0, 0, 0), ('orange', '#f07a1a', .45, 0, 0, 0), ('vertf', '#3fae4a', .45, 0, 0, 0), ('bleul', '#3f9be8', .3, 0, 0, 0), ('violet', '#7a4fc0', .45, 0, 0, 0), ('sangle', '#2a2b26', .9, 0, 1, 0), ('sangle2', '#3a3b33', .9, 0, 1, 0), ('gant', '#1f1f23', .8, 0, 1, 0), ('verreg', '#6fd0b8', .08, .2, 0, 0)): M_(n, c, r, m, e, g)
    v, ep, b = _homme44(o, None, ch, gros, pant=1.10); wc = lambda q: (lambda V: (IO['avant%d' % (0 if q < 0 else 1)], sm((1.075-V[:, 2])/.062))); G.objet('buste')
    with os_('buste', lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12))):
        lisr([surf(b, 0, z, .0030) for z in np.linspace(.95, 1.405, F_(16, 8))], .0026, 'alu', 5, 1); [nappe([[surf(b, q*(.004+.011*t), z, .0040+.002*t) for t in (0, .5, 1)] for z in np.linspace(.95, 1.40, F_(12, 6))], 'ton2', double=True, vers=(0, -1, 0)) for q in S2]; bx(-.006, .006, surf(b, 0, 1.392, .010)[1], surf(b, 0, 1.392, 0)[1], 1.370, 1.390, 'alu', .002)
        _ceint(b, 1.052, .054, 'sangle', .015); p = _tour(b, -pi/2, 1.052, .018); bx(-.030, .030, p[1]-.007, p[1]+.004, 1.022, 1.082, 'alu', .004); bx(-.021, .021, p[1]-.0095, p[1]-.006, 1.032, 1.072, 'pack2', .003)
        for a, m, c in ((-1.02, 'sangle2', None), (-2.20, 'pack2', 'alu')):   # l'étui, le petit relevé
            p = _tour(b, a, 1.045, .030); d = degrees_(a)
            with G.at(p[0], p[1], 1.02, rz=a+pi/2): bx(-.026, .026, -.016, .016, -.046, .036, m, .004); c and [bx(-.018, .018, -.0185, -.015, .006, .026, 'vertf', .001), bx(-.018, .018, -.0185, -.015, -.032, -.004, 'alu', .001)]; c or [bx(-.027, .027, -.0185, -.014, .014, .038, 'sangle', .002), boule(0, -.019, .020, .0045, 'alu', nu=7, nv=5)]
        p = _tour(b, .10, 1.03, .040)   # le piège à la hanche gauche
        with G.at(p[0]+.006, p[1], .975, rz=0): bx(-.030, .030, -.070, .070, -.026, .026, 'pnoir', .004); [nappe([[(s*.0308, -.066+.0220*i+w+.012*t, -.022+.044*t) for w in (0, .010)] for t in (0, 1)], 'jaune', double=True) for s in S2 for i in range(6)]; [bx(s*.002, s*.028, -.064, .064, .026, .030, 'alu', .001) for s in S2] if False else bx(-.027, .027, -.064, .064, .026, .031, 'alu', .002); lisr([(0, -.040, .031), (0, -.036, .062), (0, .036, .062), (0, .040, .031)], .0062, 'pnoir', 7, 4)
    with os_('buste'):
        for q in S2:   # les bretelles du sac, leurs boucles
            P_a = [tuple(A_((q*.078, _tour(b, pi/2-q*.55, 1.20, 0)[1]+.022, 1.20)))]+[(q*.082, .108, 1.365), (q*.084, .055, 1.440), (q*.086, -.010, 1.446)]+[tuple(surf(b, q*(.084+.012*t), 1.40-.315*t, .010)) for t in np.linspace(0, 1, F_(9, 5))]; C = np.array(courbe(P_a, F_(4, 2)))
            nappe([[tuple(c+A_((w*.019, -.0015*(1-abs(w)), 0))) for w in (-1, 0, 1)] for c in C], 'sangle', double=True); [lisr([tuple(c+A_((w*.0185, -.001, 0))) for c in C], .0018, 'sangle2', 4, 1) for w in S2]; p = surf(b, q*.092, 1.215, .015); bx(p[0]-.023, p[0]+.023, p[1]-.005, p[1]+.003, 1.204, 1.232, 'alu', .003)
        z = 1.300; x = .0; nappe([[surf(b, .030+.074*u*(len(mot)*.013+.012)/.074, z+.019*t-.004, .0068) for u in np.linspace(-.08, 1, F_(8, 5))] for t in (0, .5, 1)], 'noir2', double=True, vers=(0, -1, 0)) if False else None
        w = len(mot)*.0125/2+.005; xc = .040 if len(mot) < 6 else .036; nappe([[surf(b, xc+w*u, 1.330+.0105*t, .0062) for u in np.linspace(-1, 1, F_(9, 5))] for t in (-1, 0, 1)], 'noir2', double=True, vers=(0, -1, 0)); FOU or _brode(b, mot, xc, 1.3245, .0110, 'rouge', .0076); [_poche(b, q*.052, 1.300, 'ton2', 'alu', .034, .070) for q in S2]
        nappe([[((.057+.024*t)*cos(a), .008+(.055+.020*t)*sin(a)-.004*t, 1.470-.036*t) for a in np.linspace(-pi/2+.22, 3*pi/2-.22, F_(32, 16))] for t in np.linspace(0, 1, 4)], 'ton', double=True, vers='dehors')
    for q in S2:
        b_ = 0 if q < 0 else 1; sx = q*ep; lx = q*.084; G.objet('bras%d' % b_)
        with os_('bras%d' % b_, wc(q)):   # la coudière, sa sangle
            c = Glaise((sx-.075, -.085, .97), (sx+.075, .085, 1.12), P_(.0034, .0050)); c.cone((sx, .004, 1.088), (sx, .006, .998), .0570, .0550, .01); c.ell((sx, .044, 1.045), (.036, .022, .042), .012); Z = c.ax[2][None, None]; c.D = np.maximum(c.D, np.abs(Z-1.043)-.046).astype('f4'); peau(c, 'gant', N_(1500, 500), 1); [lisr([(sx+.0580*cos(a), .005+.0580*sin(a), z_) for a in np.linspace(0, 2*pi, F_(17, 9))], .0022, 'sangle2', 4, 1) for z_ in (1.086, 1.002)]
        with os_('bras%d' % b_):   # l'écusson rond : un fantôme blanc sur fond noir
            if q > 0: O_ = lambda r, a, e: (sx+.0535+e-.10*(r*sin(a))**2*8, .002+r*cos(a), 1.262+r*sin(a)); nappe([[O_(r, a, 0) for a in np.linspace(0, 2*pi, F_(25, 13))] for r in (.0005, .016, .032)], 'noir2', double=True, vers=(1, 0, 0)); lisr([O_(.032, a, .001) for a in np.linspace(0, 2*pi, F_(25, 13))], .0030, 'rouge', 5, 1); boule(sx+.0545, .002, 1.268, .0145, 'lin', (.22, .85, 1.), 10, 7); FOU or [boule(sx+.0580, .002+s*.0055, 1.272, .0026, 'noir2', (.5, 1, 1.3), 6, 4) for s in S2]; [lisr([(sx+.0550, .002+d*.0085, 1.262), (sx+.0550, .002+d*.0100, 1.245)], [.0052, .0024], 'lin', 6, 2) for d in (-1, 0, 1)]
        G.objet('jambes')
        with os_('cuisse%d' % b_): A = np.linspace(-1.9, -.5, 6) if q < 0 else np.linspace(-2.64, -1.24, 6); f = lambda a, z, r: (lx*1.02+r*cos(a), r*1.0*sin(a), z); nappe([[f(a, z, .0885+.005*sin(pi*(a-A[0])/(A[-1]-A[0]))-.10*max(0, .74-z)*.6) for a in A] for z in np.linspace(.745, .625, 5)], 'ton2', double=True, vers='dehors'); nappe([[f(a, z, .0945-.02*(.755-z)) for a in A] for z in (.757, .742, .726)], 'ton2', double=True, vers='dehors'); boule(*f(A.mean(), .736, .0965), .005, 'alu', nu=7, nv=5)
        with os_('tibia%d' % b_):   # la botte lacée
            nappe([[(lx+(r+.0012*sin(a*2+z*70))*cos(a), .005+.012*(z < .12)+(r*1.03)*sin(a), z) for a in np.linspace(0, 2*pi, F_(29, 15))] for z, r in ((.352, .0690), (.345, .0725), (.336, .0705), (.25, .0690), (.16, .0670), (.10, .0660), (.06, .0640), (.022, .0600))], 'soulier', double=True, vers='dehors'); FOU or [lisr([(lx+s*.022, -.0615, z), (lx-s*.022, -.0615, z+.022)], .0026, 'sangle2', 4, 1) for i, z in enumerate(np.linspace(.29, .10, 7)) for s in S2]
    _sac(); _lance(ep); plus and _teteobj(v, plus); return os_de(v, ep)
def degrees_(a): return a
def _lunettes_nuit():   # les grosses lunettes relevées sur le front
    k = F_(30, 14); lisr([(.0925*cos(a), .012+.112*sin(a), .072+.020*max(0, -sin(a))) for a in np.linspace(0, 2*pi, k)], .0062, 'sangle', 5, 1)
    for q in S2:
        with G.at(q*.034, -.096, .096, rx=pi/2-.35): lathe(0, 0, -.004, [(.0300, 0), (.0320, .006), (.0320, .024), (.0260, .040), (.0260, .056), (.0225, .058), (.0215, .050)], 'pnoir', F_(22, 11)); boule(0, 0, .049, .0215, 'verreg', (1, 1, .28), F_(14, 8), 6)
    bx(-.012, .012, -.128, -.098, .092, .108, 'pack2', .003); bx(-.020, .020, -.122, -.100, .110, .132, 'pack', .003); boule(.010, -.124, .122, .0042, 'lent', nu=7, nv=5)
def chasseur1():   # Egon : grand, maigre, les lunettes rondes, la houppe
    o = dict(m=1.0, menton=1.40, joue=.86, nez=1.10, nezl=.98, busque=.4, sourire=.75, lunettes=True); global cheveux; C_ = cheveux
    def cheveux(v, g): C_(v, 'court'); _houppe(v, 1.15, .3); G.objet('buste')
    globals()['cheveux'] = cheveux; r = _chasseur(o, 'EGON', 'court', '#7a4a22', 1.00); globals()['cheveux'] = C_; return r
def chasseur2(): return _chasseur(dict(m=1.18, menton=1.45, joue=1.24, nez=.96, nezl=1.12, sourire=1.45), 'RAY', 'court', '#2a1c14', 1.14, _lunettes_nuit)
def chasseur3(): return _chasseur(dict(m=1.10, menton=1.50, joue=1.02, nez=1.10, nezl=1.10, sourire=1.25), 'VENKMAN', 'folle', '#6b4526', 1.06)
def chasseur4(): return _chasseur(dict(m=1.14, menton=1.50, joue=1.06, nez=.98, nezl=1.36, sourire=1.10), 'WINSTON', 'ras', '#1d1613', 1.10, moustache_, '#7d5239')
visage0, cou0, main0_, manche0_ = visage, cou, main_, manche   # l'ancienne pâte : gardée pour ceux qu'on ne refait pas
GARDES = ('chefposte', 'chefvac', 'barman1', 'barman2', 'barman3', 'barmanss', 'mamancaserne', 'chasseur1', 'chasseur2', 'chasseur3', 'chasseur4', 'joueur', 'joueurh', 'joueurc')
if NOM not in GARDES: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'adulte.py')).read())   # les vraies têtes et les vraies mains
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'passants.py')).read())   # les Parisiens de 1990
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'laissez.py')).read())   # les laissez-passer 4 et 1, enfants
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'caserne_gens.py')).read())   # les gens de la caserne : gendarmes, barmen, musiciens, danseurs
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'enfants_caserne.py')).read())   # les enfants de la caserne
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hantee.py')).read())   # la dame de l'appartement hanté
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gosse.py')).read())   # le petit garçon de l'appartement hanté
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'famille.py')).read())   # les laissez-passer 1 à 4, enfants
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'revue_gens.py')).read())   # les artistes de la revue du Moulin Rouge
if NOM not in GARDES: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'habits.py')).read())   # les habits plissés, les mains, les cheveux en vraies mèches
if __import__('re').match(r'g[pk]\d\d$', NOM): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'divers.py')).read())   # le peuple de Paris
if NOM not in GARDES and not __import__('re').match(r'(garcon[123]|fille4|gosse|hantee)[hc]?$', NOM): exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fin.py')).read())   # le rendu fin : cheveux fil à fil, yeux, mailles
if __name__ == '__main__': fabriquer(globals()[NOM])

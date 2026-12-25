# Les gens, d'après Clopin (personnages.py) : un visage à modeler (âge, nez, joues, sourire, sourcils), une chevelure, un habit
#   python gens.py <dossier> <nom> [échantillons] [leger|foule|compte]     Les teintes 1 peau, 2 cheveux, 3 et 4 tissus, 5 iris se recolorent dans le jeu
from personnages import *; from personnages import _maillage; import personnages as PS
N_ = lambda a, b: int(b*.34) if PS.FOU else b if LEG else a; P_ = lambda a, b: b*1.45 if PS.FOU else b if LEG else a; FOU = PS.FOU
def M_(n, c, ro=.7, me=0, et=1, gr=0): mat(n, c, rough=ro, metal=me); MAT[n].update(et=et, gr=gr)
for n, c, ro, et, gr in (('peau', '#eec3a0', .62, 0, 1), ('levre', '#c4675c', .45, 0, 1), ('rose', '#b8584e', .5, 0, 1), ('iris0', '#2a1a10', .2, 0, 5), ('iris1', '#6a4322', .2, 0, 5), ('iris2', '#a87a44', .2, 0, 5), ('cheveu', '#5a3820', .5, 0, 2), ('cheveu2', '#74492a', .5, 0, 2), ('sourcil', '#48301e', .7, 0, 2),
    ('noir', '#17171d', .85, 1, 0), ('noir2', '#0e0e13', .85, 1, 0), ('lin', '#f6f1e6', .8, 1, 0), ('lin2', '#e4dccb', .8, 1, 0), ('ton', '#b3121b', .75, 1, 3), ('ton2', '#7c0b13', .75, 1, 3), ('corde', '#8a6238', .7, 1, 0), ('bois', '#5a3320', .5, 0, 0), ('soulier', '#17110e', .35, 0, 0), ('acier', '#c9ccd2', .25, 0, 0), ('verre', '#dfe8ee', .08, 0, 0)): M_(n, c, ro, .5 if n == 'acier' else 0, et, gr)
VIS = dict(sc=1.02, zc=1.568, crane=1., ecart=.0335, m=1., menton=1., joue=1., nez=1., nezl=1., busque=0., levre=1., bouche=1., sourire=1., oeil=1., ouv=.62, sourcil=1., arc=1., cils=True, age=0., lunettes=False, oreilles=True, homme=False, ouverte=.55, ep=.156, barbe=False, rase=False, arcade=1., sch=0., clos=1.)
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
        for q in S2: g.ell((q*ec, -.1010, ze), (.0230, .0165, .0180), .024, True)
        n, nl = v['nez'], v['nezl']; g.cone((0, -.0780, .022), (0, -.0790-.0215*n, -.0165), .0062*nl, .0070*nl, .015); g.ell((0, -.0805-.0245*n, -.0225-.002*v['busque']), (.0090*nl, .0092, .0082), .010)
        if v['busque']: g.ell((0, -.094, .004), (.0066*nl, .0090*v['busque'], .013), .010)
        for q in S2: g.ell((q*.0098*nl, -.0830-.0125*n, -.0245), (.0062*nl, .0092, .0062), .009); g.ell((q*.0052*nl, -.0820-.0210*n, -.0318), (.0030*nl, .0050, .0026), .004, True)
        # les yeux : le globe sous la peau, la paupière tendue dessus, puis la fente en amande
        w_, hu, hl = .0176*v['oeil'], .0112*v['oeil']*v['ouv']/.62, .0084*v['oeil']; haut = lambda x, q: hu*np.clip(1-((x-q*ec)/w_)**2, 0, 1)**.62+.0016*q*(x-q*ec)/w_; bas_ = lambda x, q: -hl*np.clip(1-((x-q*ec)/w_)**2, 0, 1)**.75+.0016*q*(x-q*ec)/w_
        for q in S2: g.ell((q*ec, ye, ze), (re_+.0024,)*3, .020); g.meche([(q*(ec-.0175), -.0900, ze+hu*.75+.001), (q*ec, -.0980, ze+hu+.0056), (q*(ec+.0180), -.0830, ze+hu*.6+.002)], [.0005, .0010, .0005], .005, 6, True)
        X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True)
        for q in S2: k = np.maximum(np.maximum(Z-ze-haut(X, q), ze+bas_(X, q)-Z), np.maximum(np.abs(X-q*ec)-w_, Y-ye)); g.D = np.maximum(g.D, -k*.9).astype('f4')
        g.ell((0, -.0690, -.061), (.032, .0215, .024), .036)
        zm = lambda x: -.0635+sr*(x/bo)**2; e = v['ouverte']; xs_ = np.linspace(-bo-.012, bo+.012, 41); ys_ = A_([surf(g, x, zm(x))[1] for x in xs_]); ys_ = np.convolve(np.pad(ys_, 3, 'edge'), np.ones(7)/7, 'valid')+.0010; ym = lambda x: float(np.interp(x, xs_, ys_)); SU = lambda x, z, e=0: tuple(surf(g, x, z, e))
        g.ell((0, -.062, -.0640), (bo*.93, .027, .0085), .003, True); g.meche([(x, ym(x)+.0015, zm(x)) for x in np.linspace(-bo, bo, 9)], [.0006, .0030*e, .0040*e, .0030*e, .0006], .002, 6, True); g.meche([(x, ym(x)+.008, zm(x)) for x in np.linspace(-bo*.9, bo*.9, 7)], [.002, .0046, .0052, .0046, .002], .003, 5, True)
        for q in S2: g.meche([SU(q*(bo+.002), zm(bo)-.004), SU(q*(bo+.0045), zm(bo)+.001), SU(q*(bo+.004), zm(bo)+.007)], [.0004, .0008, .0004], .006, 4, True)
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
            c_ = (q*ec, ye, ze); oeil(q, c_, re_); paupieres(q, c_, re_, math.asin(min(.95, hu/re_))*1.02, 'peau', 'noir' if v['cils'] else 'sourcil', 1.03, False, 1. if v['cils'] else .10 if v['barbe'] else .45)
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
def souliers(m='soulier', lx=.070):
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; f = Glaise((q*lx-.06, -.20, -.004), (q*lx+.06, .10, .40), P_(.0045, .007)); f.cone((q*lx, .012, .38), (q*lx, .012, .10), .040, .027, .01); f.ell((q*lx, .030, .040), (.032, .042, .040), .02); f.cone((q*lx, .010, .055), (q*(lx+.010), -.095, .032), .032, .029, .03); f.ell((q*(lx+.011), -.105, .028), (.034, .052, .026), .02); f.D = np.maximum(f.D, .004-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % b_): peau(f, (m, 'noir'), N_(1500, 500), 1, lambda C: (C[:, 2] > .115).astype(int))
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
    G.objet('buste'); h = Glaise((-.27, -.22, .84), (.27, .21, 1.50), .0044 if not FOU else .006); gros = 1.12; h.ell((0, .004, 1.235), (.148*gros, .102*gros, .165), .01); h.ell((0, -.002, 1.00), (.139*gros, .108*gros, .175), .06); h.cone((-ep*.80, .008, 1.352), (ep*.80, .008, 1.352), .046, .046, .05); h.cone((0, .012, 1.36), (0, .010, 1.44), .058, .052, .03); [h.ell((q*(ep-.010), .002, 1.346), (.0500, .0500, .0480), .035) for q in S2]
    X = h.ax[0][:, None, None]; Y = h.ax[1][None, :, None]; Z = h.ax[2][None, None]; D0 = (h.D+.0030*np.sin(X*60+5*np.sin(Z*11))*np.exp(-((Z-1.00)/.09)**2)+.0016*np.sin(Z*55+X*30)*sm((1.2-Z)/.1)); ou = lambda z: .030+.030*sm((z-.95)/.42)+.010*sm((z-1.36)/.05)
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
if __name__ == '__main__': fabriquer(globals()[NOM])

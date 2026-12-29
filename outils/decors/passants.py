# Les Parisiens de 1990 : un corps mieux bâti (épaules tombantes, hanches), une vraie garde-robe. Lu par gens.py (mêmes outils). Teintes : 1 peau, 2 cheveux, 3 le haut, 4 le bas
def _mats9(ton, ton2, ch='#5a3820', **o):
    for n, c, ro, et, gr in (('ton', ton, .85, 1, 3), ('ton2', ton2, .88, 1, 4), ('cheveu', ch, .5, 0, 2), ('argent', ch, .5, 0, 2), ('crepu', ch, .9, 1, 2), ('sourcil', '#3a271a', .7, 0, 0), ('soulier', '#2a1a12', .35, 0, 0), ('basket', '#f2f0ea', .6, 0, 0), ('semelle', '#e4e0d6', .7, 0, 0), ('cuirb', '#6a3a1e', .45, 0, 0), ('laiton', '#c8a24a', .3, 0, 0), ('rougev', '#c02a30', .7, 1, 0), ('bleuv', '#2a56a8', .7, 1, 0), ('jaunev', '#e8b838', .7, 1, 0), ('blancv', '#f4f1e8', .8, 1, 0), ('collant', '#3a302c', .6, 0, 0), ('noirv', '#1a1a20', .6, 1, 0), ('fil', '#d8b878', .8, 0, 0)): M_(n, c, ro, .7 if n == 'laiton' else 0, et, gr)
    for n, c in o.items(): M_(n, *(c if isinstance(c, tuple) else (c, .75, 0, 1, 0)))
F9 = dict(sc=1.12, zc=1.584, oeil=1.10, ouv=.66)
def wT(V): return (IO['bassin'], sm((1.03-V[:, 2])/.12))
def wB(V, h=.90):   # le bas d'un vêtement long : le bassin, puis la cuisse du côté
    return (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((h-V[:, 2])/.36)*sm(np.abs(V[:, 0])/.10)*.66)
def tronc9(m, femme, ep, gros=1., ventre=0., zbas=.98, hanche=1., te=None, pli=1., teint=None, poids=wT, n=(7500, 2000), pau=0.):
    G.objet('buste'); f = .93 if femme else 1.; g = Glaise((-.31, -.26, zbas-.03), (.31, .23, 1.50), P_(.0044, .0066))
    g.ell((0, .006, 1.235), (.143*f*gros, .102*gros, .150), .01); g.ell((0, .002, 1.06), (.122*f*gros, .094*gros, .130), .06)
    if zbas < 1.0: g.ell((0, .010, .920), (.147*hanche, .108*hanche, .110), .055)
    if zbas < .85: g.cone((0, .010, .90), (0, .012, zbas-.02), .135*hanche, .150*hanche, .05)
    if ventre: g.ell((0, -.040, 1.045), (.118*gros, .090+.050*ventre, .115), .06)
    for q in S2:
        g.cone((q*.020, .014, 1.418), (q*(ep*.80), .006, 1.364+pau), .046, .043+pau*.5, .045)
        if femme: g.ell((q*.056, -.074, 1.222), (.052, .042, .050), .032)
        else: g.ell((q*.062, -.070, 1.285), (.062, .034, .050), .045)
    g.ell((0, -.018, 1.375), (.072, .050, .050), .03); g.ell((0, .046, 1.392), (.066, .040, .050), .03)
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); g.D = np.maximum(g.D+pli*(.0022*np.sin(X*70+4*np.sin(Z*12))*np.exp(-((Z-1.05)/.09)**2)+.0014*np.sin(Z*60+X*22)*sm((1.2-Z)/.1)+.0016*np.sin(X*55-Z*50)*np.exp(-((Z-1.36)/.05)**2)), zbas-Z).astype('f4')
    if te is not False:
        with os_('buste', poids, teint): peau(g, m, N_(*n), 1)
    return g
def manche9(q, ep, m, z1=.812, fin=.030, large=1., teint=None, pau=0., bord=None):
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_); wc = lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062)); a = Glaise((sx-.10, -.10, z1-.02), (sx+.10, .10, 1.45), P_(.0038, .0056)); L = large
    a.ell((sx-q*.020, .004, 1.350+pau), (.060, .058, .053), .02); a.cone((sx, .002, 1.335), (sx, .004, 1.05), .0475*L, .0405*L, .025); a.cone((sx, .004, 1.05), (sx, 0, z1-.02), .0405*L, fin+.004, .03); Z = a.ax[2]; T9 = np.arctan2(a.ax[1][None, :, None], a.ax[0][:, None, None]-sx)
    a.D = np.maximum(a.D+.0036*np.sin(Z*115+2.2*np.sin(T9*2+Z*20))*np.exp(-((Z-1.045)/.07)**2)+.0018*np.sin(Z*70+np.sin(T9+1)*2.)+.0018*np.sin(Z*150+T9)*np.exp(-((Z-z1-.03)/.03)**2), z1-Z).astype('f4')
    with os_('bras%d' % b_, wc, teint):
        peau(a, m, N_(4200, 1200), 1); r = fin+.0055
        nappe([[(sx+(r+e)*cos(a_), (r+e)*sin(a_), z) for a_ in np.linspace(0, 2*pi, F_(25, 13))] for z, e in ((z1+.030, -.001), (z1+.028, .0022), (z1-.004, .0018), (z1-.006, -.006))], bord or m, double=True, vers='dehors')
def bras9(q, ep, m, zc=1.17, large=1., teint=None, bord=None, homme=False):   # le bras nu, la manche courte
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_); k = 1.12 if homme else 1.; h = Glaise((sx-.06, -.06, .78), (sx+.06, .07, 1.36), P_(.0034, .0050)); h.cone((sx, .002, 1.33), (sx, .002, 1.18), .036*k, .037*k, .02); h.cone((sx, .002, 1.18), (sx, .004, 1.045), .037*k, .031*k, .02); h.cone((sx, .004, 1.045), (sx, .002, .96), .031*k, .032*k, .02); h.cone((sx, .002, .96), (sx, 0, .815), .032*k, .0198, .02)
    with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062))): peau(h, 'peau', N_(1700, 520), 1)
    a = Glaise((sx-.10, -.10, zc-.02), (sx+.10, .10, 1.44), P_(.0040, .0058)); a.ell((sx-q*.020, .004, 1.350), (.058, .056, .051), .02); a.cone((sx, .002, 1.335), (sx, .002, zc-.02), .049*large, .049*large, .02); Z = a.ax[2]; a.D = np.maximum(a.D+.0018*np.sin(Z*70+X9(a, sx)*2), zc-Z).astype('f4')
    with os_('bras%d' % b_, None, teint): peau(a, m, N_(1800, 600), 1); bord is not False and lisr([(sx+.049*large*cos(t), .002+.049*large*sin(t), zc+.004) for t in np.linspace(0, 2*pi, F_(23, 12))], .0030, bord or m, 5, 1)
def X9(a, sx): return np.sin(np.arctan2(a.ax[1][None, :, None], a.ax[0][:, None, None]-sx)+1)
def denim(V):   # le jean délavé : plus clair sur les cuisses, les genoux et l'arrière, plus foncé aux coutures
    x = np.abs(V[:, 0])-.080; t = .84+.42*np.exp(-(x/.030)**2)*np.exp(-((V[:, 2]-.62)/.20)**2)*(np.abs(V[:, 1]) > .02)+.16*np.exp(-((V[:, 2]-.45)/.05)**2)+.05*np.sin(V[:, 2]*210+V[:, 0]*90)*np.sin(V[:, 0]*160); return t[:, None]*np.ones(3)
def jambes9(m, lx=.080, w=1., teint=None, zh=1.045, bas=.055, fin=.056, haut=True, pli=True, revers=None, fd=.02):   # le pantalon : une seule argile par jambe, coupée à mi-cuisse (deux paires d'os)
    G.objet('jambes'); g = Glaise((-.25, -.21, bas-.03), (.25, .21, zh+.03), P_(.0048, .0070)); g.ell((0, .008, .945), (.143*w, .106*w, .085), .01); g.cone((0, .004, 1.0), (0, .002, zh+.02), .108*w, .112*w, .05); g.ell((0, .060, .880), (.115*w, .062*w, .075), .04)
    for q in S2: g.cone((q*lx*.94, .004, .87), (q*lx, 0, .62), .078*w, .0615*w, .03); g.cone((q*lx, 0, .62), (q*lx, -.002, .45), .0615*w, .0560*w, fd); g.cone((q*lx, -.002, .45), (q*lx, .010, bas-.02), .0560*w, fin, fd)
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); g.D = g.D+(.0017*np.sin(Z*95+Y*20)*(np.exp(-((Z-.45)/.05)**2)+np.exp(-((Z-bas-.05)/.05)**2))+.0020*np.sin(Z*80-np.abs(X)*70)*np.exp(-((Z-.84)/.05)**2) if pli else 0); g.D = np.maximum(np.maximum(g.D, bas-Z), Z-zh).astype('f4'); D = g.D
    g.D = np.maximum(D+(.0050*sm((.612-Z)/.026) if fd < .01 else 0), (.60 if fd >= .01 else .585)-Z).astype('f4')
    with os_('bassin', lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.90-V[:, 2])/.13)*np.maximum(sm(np.abs(V[:, 0])/.05+.15), sm((.80-V[:, 2])/.07))), teint): peau(g, m, N_(4200, 1100), 1)
    for q in S2:
        b_ = 0 if q < 0 else 1; k = Glaise(g.mn, g.mn+(g.n-1)*g.pas, g.pas); k.D = np.maximum(np.maximum(D+(.0050*sm((Z-.598)/.026) if fd < .01 else 0), Z-(.62 if fd >= .01 else .635)), -q*X).astype('f4')
        with os_('cuisse%d' % b_, lambda V, b_=b_: (IO['tibia%d' % b_], sm((.480-V[:, 2])/.085)), teint): peau(k, m, N_(2600, 800), 1)
        if revers:
            with os_('tibia%d' % b_): nappe([[(q*lx+(fin+e)*cos(a), .010+(fin+e)*sin(a), z) for a in np.linspace(0, 2*pi, F_(25, 13))] for z, e in ((bas+.034, .001), (bas+.033, .006), (bas-.002, .006), (bas-.004, -.004))], revers, double=True, vers='dehors')
    return g
def jambenue9(m='peau', lx=.072, haut=.72, w=1.):   # les jambes nues ou en collant
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; x = q*lx; j = Glaise((x-.09, -.10, .05), (x+.09, .12, haut), P_(.0045, .0066)); j.cone((x, 0, haut-.03), (x, -.004, .47), .064*w, .046*w, .02); j.ell((x, -.006, .455), (.044*w, .046*w, .045), .02); j.cone((x, .006, .43), (x, .014, .30), .042*w, .050*w, .03); j.cone((x, .014, .30), (x, .014, .07), .048*w, .026, .03)
        with os_('cuisse%d' % b_, lambda V, b_=b_: (IO['tibia%d' % b_], sm((.480-V[:, 2])/.085))): peau(j, m, N_(1700, 560), 1)
def pied9(lx=.080, genre='basket', m='basket', chair='peau'):   # la basket (semelle, bandes, lacets), l'escarpin, le mocassin
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; x = q*lx; o = q*(lx+.010); f = Glaise((x-.065, -.20, -.004), (x+.065, .10, .20), P_(.0036, .0058)); f.cone((x, .012, .19), (x, .012, .09), .030, .029, .01); f.ell((x, .030, .042), (.031, .040, .040), .02); f.cone((x, .012, .062), (o, -.092, .034), .034, .030, .03); f.ell((o, -.106, .030), (.035, .052, .027), .02); X, Y, Z = np.meshgrid(*f.ax, indexing='ij', sparse=True); D = f.D.copy()
        with os_('tibia%d' % b_):
            if genre == 'basket':
                f.D = np.maximum(np.maximum(D-.004, .010-Z), Z-.112-.10*np.clip(Y, -.03, .1)).astype('f4'); peau(f, m, N_(1900, 520), 1); f.D = np.maximum(np.maximum(D-.0095, .001-Z), Z-.030).astype('f4'); peau(f, 'semelle', N_(900, 260), 1)
                for k in range(F_(5, 3)): t = k/4; y = -.030-.048*t; lisr([(x+q*.008*t-.020, y, .086-.034*t), (x+q*.008*t, y-.006, .0945-.035*t), (x+q*.008*t+.020, y, .086-.034*t)], .0030, 'semelle', 5, 3)
                for w_ in S2: nappe([[(x+w_*(.0375-.002*t)+q*.006*t, .026-.075*t+dy, .040+.028*(1-t)+u) for t in np.linspace(0, 1, 5)] for u, dy in ((0, 0), (.012, -.004))], 'bleuv', double=True)
            elif genre == 'escarpin':
                f.D = np.maximum(D, .012-Z).astype('f4'); peau(f, chair, N_(1300, 360), 1); f.D = np.maximum(np.maximum(D-.0042, .003-Z), Z-.040-.34*np.clip(Y+.010, 0, .1)-.30*np.clip(-Y-.105, 0, .1)).astype('f4'); peau(f, m, N_(1400, 420), 1)
            else:
                f.D = np.maximum(np.maximum(D-.004, .008-Z), Z-.082-.10*np.clip(Y, -.03, .1)).astype('f4'); peau(f, m, N_(1700, 460), 1); f.D = np.maximum(np.maximum(D-.0070, .001-Z), Z-.013).astype('f4'); peau(f, 'noir2', N_(600, 200), 1)
                if genre == 'lacets': [lisr([(x+q*.008*t-.016, -.034-.045*t, .082-.032*t), (x+q*.008*t, -.040-.045*t, .090-.033*t), (x+q*.008*t+.016, -.034-.045*t, .082-.032*t)], .0024, 'noir2', 4, 3) for t in (0, .35, .7)]
def col9(m='lin', ouvert=True):   # le col de chemise, ouvert ou serré sur la cravate
    with os_('buste'): [nappe([[((.058+.022*t+(.010*t*(1-u) if ouvert else 0))*cos(a), .007+(.055+.022*t)*sin(a), 1.462-.034*t-.012*t*(1-u)) for u, a in ((u, -pi/2+q*(.10+(.22 if ouvert else 0)*(1-u)+(pi-.10)*u)) for u in np.linspace(0, 1, F_(18, 9)))] for t in np.linspace(0, 1, 4)], m, double=True, vers='dehors') for q in S2]
def veste9(b, m, zbas, w=lambda z: .010, ep_=.0095, rev=None, teint=None, poids=wT, n=(7500, 2100), revn=1.):   # la veste ouverte : l'argile du corps, gonflée, fendue devant ; de vrais bords épais, les revers
    d = Glaise(b.mn, b.mn+(b.n-1)*b.pas, b.pas); X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); W = np.interp(Z, np.linspace(.4, 1.5, 111), [w(z) for z in np.linspace(.4, 1.5, 111)]); D = np.maximum(b.D-ep_, -(b.D+.003)); D = np.maximum(D, np.where(Y < .01, W-np.abs(X), -1)); D = np.maximum(np.maximum(D, zbas-Z), np.where(np.hypot(X/.066, (Y-.008)/.062) < 1, .02, -.02) if True else 0); d.D = np.maximum(D, Z-1.452).astype('f4'); G.objet('buste')
    with os_('buste', poids, teint): peau(d, m, N_(*n), 1)
    if rev:
        zr, lar = rev
        with os_('buste', wT, teint):
            for q in S2: nappe([[surf(b, q*(w(z_)+.002+(lar*sin(pi*min(1, .12+t*.88))**.7*(1.18 if .70 < t < .84 else 1)*(1-.25*t))*u), z_, ep_+.0045+.0085*sin(pi*(.10+.75*u))) for u in np.linspace(0, 1, F_(7, 4))] for t, z_ in ((t, zr+(1.418-zr)*t) for t in np.linspace(0, 1, F_(17, 10)))], m, double=True, vers=(0, -1, 0))
            nappe([[((.064+.020*t)*cos(a), .010+(.060+.022*t)*sin(a), 1.470-.036*t) for a in np.linspace(-pi/2+.75, 3*pi/2-.75, F_(30, 15))] for t in np.linspace(0, 1, 4)], m, double=True, vers='dehors')
    return d
def boutons9(b, Z, m='lin2', x=0., e=.004, r=.0052):
    with os_('buste', wT): [boule(*surf(b, x, z, e), r, m, (1, .5, 1), F_(8, 5), F_(5, 4)) for z in Z]
def patte9(b, m, z0, z1=1.40, l=.013, e=.0030):
    with os_('buste', wT): nappe([[surf(b, x, z, e) for x in (-l, 0, l)] for z in np.linspace(z0, z1, F_(13, 7))], m, double=True, vers=(0, -1, 0))
def cravate9(b, m, z0=1.06, e=.006):
    with os_('buste', wT): nappe([[surf(b, x*(.010+.024*(1-t)*min(1, t*8+.15)), z0+(1.415-z0)*t, e+.004*(1-x*x)) for x in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, F_(14, 8))], m, double=True, vers=(0, -1, 0)); boule(0, -.071, 1.428, .0135, m, (1, .7, 1.15), 9, 6)
def ceinture9(g, z=1.030, m='cuirb'):
    G.objet('jambes')
    with os_('bassin'): _ceint(g, z, .030, m, .005, 'laiton')
def encol9(b, m, r=.0055):   # le bord-côte de l'encolure ronde
    with os_('buste'): lisr([(.0640*cos(a), .009+.0590*sin(a), 1.446-.012*max(0, -sin(a))) for a in np.linspace(0, 2*pi, F_(33, 17))], r, m, 6, 1)
# ——— les coiffures de 1990
def longs9(v, l=.17, frange=True, ond=.010, ou=.12, n0=88):   # les cheveux longs, la frange ; ils tombent dans le dos
    with dans_tete(v):
        c = Glaise((-.18, -.16, -.17-l), (.18, .21, .20), P_(.0032, .0046)); c.ell((0, .018, .030), (.0855, .1025, .1025), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.076-(Y+.075)*.80-Z)*.78).astype('f4')
        for k in range(n0): a = -pi/2+1.02+(2*pi-2.04)*k/(n0-1); b = math.exp(-((k-n0/2)/(n0*.4))**2); meche_(c, a, 1.45, l*(.72+.28*b)+.012*sin(k*2.1), .0105, ond, ou, 12, (.012, .012, .032))
        if frange:
            for k in range(19): u = k/9-1; c.meche([(u*.022, -.014, .128), (u*.050, -.062-.005*(1-u*u), .104), (u*.064, -.090+.012*u*u, .075), (u*.067+.004*sin(k*3), -.090+.018*u*u, .052+.004*sin(k*2.3))], [.006, .0095, .0085, .0025], .0022, 6)
        else:
            for q in S2:
                for k in range(7): t = k/6; c.meche([(q*.002, -.070+.034*t, .110+.024*t), (q*.034, -.096+.026*t, .092+.022*t), (q*.066, -.082+.022*t, .058+.022*t), (q*.087, -.046+.012*t, .018)], [.0060, .0100, .0098, .0050], .0016, 6)
                for k in range(8): t = k/7; c.meche([(q*.004, -.040+.03*t, .136), (q*(.030+.02*t), -.076+.02*t, .116-.006*t), (q*.066, -.070+.028*t, .076-.012*t), (q*.0870, -.038+.034*t, .024), (q*(.094+.004*t), -.026+.034*t, -.050)], [.005, .0090, .0092, .0085, .004], .0016, 7)
        def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (1+.18*np.sin(a*31+p[:, 2]*30)*np.sin(a*13+p[:, 2]*20+1)+.16*sm((p[:, 2]-.06)/.07))[:, None]*np.ones(3)
        with os_('tete', lambda V: (IO['buste'], .75*sm((1.50-V[:, 2])/.16)), th): peau(c, 'cheveu', N_(20000, 4200), 1)
def tires9(v, queues=((0, 1, .14),), chouchou='rougev', frange=True):   # tirés en arrière : la queue de cheval, les couettes
    with dans_tete(v):
        c = Glaise((-.20, -.15, -.24), (.20, .26, .20), P_(.0032, .0046)); c.ell((0, .018, .031), (.0880, .1050, .1045), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, ((.074 if frange else .055)-(Y+.075)*.70-Z)*.8).astype('f4')
        for k in range(60):
            a = -pi+2*pi*k/60; x, y = .0815*cos(a), .012+.0940*sin(a); z = .064-(y+.075)*.60; s = 1 if x > 0 else -1; T = A_((0, .105, .080)) if len(queues) == 1 else A_((s*.094, .030, .070)); p = A_((x*.99, y, z)); m_ = (p+T)/2; r_ = m_-A_((0, .018, .030)); m_ = A_((0, .018, .030))+r_/np.linalg.norm(r_/A_((.0875, .1045, .1040))); c.meche([p, m_, T], [.006, .0095, .007], .0030, 6)
        for (qx, d, l) in queues:
            B = A_((0, .112, .082)) if len(queues) == 1 else A_((qx*.102, .030, .070))
            for k in range(11):
                a = k*2*pi/11; e = A_((cos(a), sin(a)*.8, 0))*.018; o = A_((qx*.05, .050 if len(queues) == 1 else .006, 0)); c.meche([B+e*.35, B+o*.55+e+A_((0, 0, .012)), B+o+e*1.1+A_((0, 0, -l*.45)), B+o*.95+e*(.9+.2*sin(k*3))+A_((0, 0, -l)), B+o*.85+e*.5+A_((0, 0, -l*1.22))], [.008, .0125, .0120, .0085, .002], .004, 7)
        if frange:
            for k in range(17): u = k/8-1; c.meche([(u*.022, -.014, .127), (u*.050, -.062-.005*(1-u*u), .103), (u*.064, -.089+.012*u*u, .075), (u*.067+.004*sin(k*3), -.089+.018*u*u, .053+.004*sin(k*2.3))], [.006, .0095, .0085, .0025], .0022, 6)
        def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (1+.16*np.sin(a*31+p[:, 2]*40)*np.sin(a*13+p[:, 2]*25+1)+.14*sm((p[:, 2]-.06)/.07))[:, None]*np.ones(3)
        with os_('tete', None, th): peau(c, 'cheveu', N_(16000, 3600), 1)
        with os_('tete'):
            for (qx, d, l) in queues: B = A_((0, .116, .083)) if len(queues) == 1 else A_((qx*.106, .031, .072)); U = A_((0, 0, 1.)) ; W = A_((1., 0, 0)) if len(queues) == 1 else A_((0, 1., 0)); lisr([B+(U*sin(a)+W*cos(a))*(.0155+.0022*sin(a*7)) for a in np.linspace(0, 2*pi, F_(29, 15))], .0066, chouchou, 7, 1)
def perm9(v, L=.026, n0=250):   # la permanente : des petites boucles serrées, le front et les tempes bien dégagés
    with dans_tete(v):
        c = Glaise((-.15, -.15, -.12), (.15, .18, .19), P_(.0028, .0044)); c.ell((0, .020, .032), (.0850, .1010, .1010), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074-(Y+.075)*.80-Z)*.8).astype('f4')
        for k in range(n0):
            u = (k*.618034) % 1; z = 1-1.55*(k+.5)/n0; a = u*2*pi; s_ = math.sqrt(1-z*z); d = A_((s_*cos(a), s_*sin(a), z)); p = A_((0, .020, .032))+d*A_((.088, .104, .103))
            if p[2] < .074-(p[1]+.075)*.80: continue
            e1 = np.cross(d, (0, .3, 1.))+1e-6; e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); c.meche([p+d*(.004+L*.42*sin(t/5.2*pi))+(e1*cos(t+k)+e2*sin(t+k))*.0098 for t in np.linspace(0, 5.2, 7)], [.0070, .0084, .0080, .0045], .0022, 2)
        with os_('tete'): peau(c, 'cheveu', N_(24000, 4200), 1)
def pan9(m, z0=1.04, z1=.52, r0=.132, r1=.200, ferme=True, teint=None, amp=.006, yk=.80, n=(4200, 1000)):   # le bas du manteau : une vraie épaisseur, des plis lourds, il suit les cuisses
    # (de loin : plein, une paroi si mince se trouait)
    G.objet('buste'); g = Glaise((-.29, -.27, z1-.03), (.29, .27, z0+.03), P_(.0052, .0076)); X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); t = np.clip((z0-Z)/(z0-z1), 0, 1); a = np.arctan2(Y, X); R = r0+(r1-r0)*t**.8+amp*t*np.sin(a*6+.8)+amp*.5*t*np.sin(a*13); d = (np.hypot(X, (Y-.006)/(yk+.14*t))-R)*.85; d = np.maximum(d, -(d+.014)) if P_(1, 0) else d; g.D = np.maximum(np.maximum(d, z1-Z), Z-z0).astype('f4')
    with os_('bassin', wB, teint): peau(g, m, N_(*n), 1)
def couronne9(v):   # le dessus du crâne nu, la couronne de cheveux
    with dans_tete(v):
        c = Glaise((-.13, -.10, -.10), (.13, .16, .10), P_(.0024, .0038)); c.ell((0, .018, .030), (.0850, .1010, .1010), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True)
        for k in range(60): a = -.42+(pi+.84)*k/59; c.meche([(.0830*cos(a), .016+.1000*sin(a), .040), (.0885*cos(a), .018+.1060*sin(a), .010), (.0830*cos(a+.05), .016+.0990*sin(a+.05), -.034-.028*max(0, sin(a)))], [.004, .0085, .003], .003, 5)
        c.D = np.maximum(c.D, np.maximum(Z-.046-.0022*np.sin(np.arctan2(Y, X)*21), -(Y+.036)-.35*np.clip(.02-Z, 0, 1))).astype('f4')
        with os_('tete'): peau(c, 'cheveu', N_(8000, 2200), 1)
def moust9(ep=1.):   # la moustache de 1990, fournie
    m = Glaise((-.055, -.130, -.090), (.055, -.060, -.025), P_(.0016, .0028)); [m.meche([(q*.0010, -.1050+.0008*k, -.0415-.0010*k), (q*.0140, -.1050+.0008*k, -.0425-.0013*k), (q*(.0265+.0006*k), -.0935, -.0480-.0010*k)], [.0022*ep, .0036*ep, .0012], .0018, 6) for q in S2 for k in range(7)]; peau(m, 'cheveu', N_(1800, 480), 1)
def casquette9(m='ton', visiere='ton', logo=None, arriere=False):   # la casquette de baseball
    with G.at(0, .010, .034, rx=.10 if arriere else -.05, rz=pi if arriere else 0):
        c = Glaise((-.13, -.14, -.03), (.13, .15, .12), P_(.0030, .0048)); c.ell((0, .010, .004), (.1030, .1200, .0990), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D+.0012*np.exp(-(np.abs(np.sin(np.arctan2(Y-.01, X)*3))/.10)**2), .020-Z).astype('f4'); peau(c, m, N_(2600, 760), 1); boule(0, .010, .098, .008, visiere, (1, 1, .5), 9, 5)
        nappe([[((.094+.002*t)*cos(a), .004+(.104+.078*t*max(0, -sin(a))**.6)*sin(a), .027-.016*t-.022*t*cos(a)**2) for a in np.linspace(-pi+.30, -.30, F_(23, 12))] for t in np.linspace(0, 1, 6)], visiere, double=True, vers=(0, 0, 1))
        if logo: boule(0, -.1000, .060, .020, logo, (1, .16, .8), 14, 7)
def boucles_o9(v, m='laiton', r=.0075):   # les boucles d'oreilles
    with dans_tete(v):
        with os_('tete'): [tube([(q*.0850+.0010, -.002+r*cos(a), -.047+r*sin(a)) for a in np.linspace(0, 2*pi, 13)], .0021, m, 5) for q in S2]
def collier9(b, m='blancv', z=1.385, perles=True):
    with os_('buste'):
        P = [(.062*cos(a), .010+.066*sin(a) if a > 0 else 0, 0) for a in ()]
        for x in np.linspace(-.052, .052, F_(17, 9)): p = surf(b, x, z+.030*(x/.052)**2, .0040); boule(*p, .0052, m, nu=7, nv=5)
def bandouliere9(b, m, cote=1, x=.120, y=.155, z=.900, t=(.075, .040, .062), rabat=None, boucle=True):   # le sac porté en travers, posé sur la hanche, derrière le bras
    G.objet('buste')
    with os_('buste', wT): lisr([surf(b, -cote*.085, 1.385, .012), surf(b, -cote*.045, 1.30, .013), surf(b, cote*.020, 1.16, .013), surf(b, cote*.078, 1.04, .013)], .0075, m, 5, 6)
    with os_('bassin'):
        s = Glaise((cote*x-.12, -y-.09, z-.11), (cote*x+.12, -y+.12, z+.11), P_(.0042, .0062)); X, Y, Z = np.meshgrid(*s.ax, indexing='ij', sparse=True); d = np.maximum(np.maximum(np.abs(X-cote*x)-t[0]+.018, np.abs(Y+y)-t[1]+.018), np.abs(Z-z)-t[2]+.018); q_ = np.sqrt(np.maximum(np.abs(X-cote*x)-t[0]+.018, 0)**2+np.maximum(np.abs(Y+y)-t[1]+.018, 0)**2+np.maximum(np.abs(Z-z)-t[2]+.018, 0)**2); s.D = (np.where(d > 0, q_, d)-.018).astype('f4'); peau(s, m, N_(1500, 460), 1)
        nappe([[(cote*x+u*t[0]*.97, -y-t[1]*(.2+.86*min(1, w*3))-.003, z+t[2]*(1.02-1.25*max(0, w-.12))-.012*u*u*w) for u in np.linspace(-1, 1, F_(9, 5))] for w in np.linspace(0, 1, 7)], rabat or m, double=True); boucle and boule(cote*x, -y-t[1]*1.08-.004, z-t[2]*.05, .009, 'laiton', (1.3, .5, 1), 9, 6)
def cartable9(m='cuirb', m2='jaunev', w=.125, h=.135, z=1.185):   # le cartable d'écolier dans le dos, ses deux bretelles
    G.objet('buste')
    with os_('buste'):
        s = Glaise((-.17, .08, z-.17), (.17, .24, z+.17), P_(.0046, .0068)); X, Y, Z = np.meshgrid(*s.ax, indexing='ij', sparse=True); A3 = (np.abs(X)-w+.02, np.abs(Y-.158)-.045+.02, np.abs(Z-z)-h+.02); d = np.maximum(np.maximum(A3[0], A3[1]), A3[2]); q_ = np.sqrt(sum(np.maximum(a, 0)**2 for a in A3)); s.D = (np.where(d > 0, q_, d)-.02).astype('f4'); peau(s, m, N_(1800, 500), 1)
        nappe([[(u*w*.98, .206+.004*sin(pi*t), z+h*(1.01-.95*t)) for u in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 5)], m, double=True, vers=(0, 1, 0)); [bx(q*w*.55-.013, q*w*.55+.013, .206, .214, z-.040, z+.025, m2, .002) for q in S2]
        [lisr([(q*.070, .120, z+h*.8), (q*.086, .060, 1.435), (q*.092, -.030, 1.420), (q*.098, -.098, 1.330), (q*.112, -.088, 1.20), (q*.130, .010, 1.10), (q*.100, .120, 1.08)], .0095, m2, 5, 5) for q in S2]
# ——— les gens
def jeunef9():   # la jeune femme : la masse de boucles, le blouson de jean sur un tee-shirt blanc, le jean taille haute, les baskets
    _mats9('#7f9cc4', '#3f5a86', '#6a3f22'); v = visage(dict(F9, joue=1.10, nez=.84, nezl=.92, levre=1.18, sourire=1.4, arc=1.25)); ep = .164; cou(v); b = tronc9('blancv', True, ep, .96, zbas=1.0); G.objet('buste')
    veste9(b, 'ton', 1.035, lambda z: .048+.05*max(0, z-1.25), .013, (1.20, .040), denim9); encol9(b, 'blancv', .0050)
    with os_('buste', wT): [_poche(b, q*.098, 1.300, 'ton', 'laiton', .030, .046) for q in S2]
    for q in S2: manche9(q, ep, 'ton', .845, .032, 1.05, denim9); main_(q, ep)
    g = jambes9('ton2', .076, .95, denim, fin=.050, revers='ton'); ceinture9(g); pied9(.076); G.objet('buste'); cheveux(v, 'boucles'); boucles_o9(v); return os_de(v, ep)
def denim9(V): return (1+.10*np.sin(V[:, 2]*190+V[:, 0]*110)*np.sin(V[:, 0]*150)+.12*np.exp(-((V[:, 2]-1.05)/.03)**2))[:, None]*np.ones(3)
def jeuneh9():   # l'étudiant : le blouson teddy bicolore, le tee-shirt, le jean, la casquette
    _mats9('#8a2030', '#5a78a4', '#2e1d12'); v = visage(dict(F9, zc=1.590, sc=1.12, m=1.08, menton=1.18, joue=1.0, nez=1.02, nezl=1.10, levre=.92, sourire=1.4, homme=True, cils=False, sourcil=1.35, arc=.7, ouv=.62, oeil=1.06)); ep = .186; cou(v); b = tronc9('blancv', False, ep, 1.04, zbas=1.0); G.objet('buste'); veste9(b, 'ton', 1.02, lambda z: .034+.03*max(0, z-1.2), .017); encol9(b, 'lin2', .005)
    with os_('buste', wT): nappe([[(lambda p: (p[0], p[1], z))(_tour(b, a, z, .017)) for a in np.linspace(-pi/2+.24, 3*pi/2-.24, F_(48, 24))] for z in (1.018, 1.030, 1.050, 1.056)], 'noirv', double=True, vers='dehors'); boule(*surf(b, .088, 1.300, .020), .026, 'jaunev', (1, .14, 1), 13, 7); [boule(*surf(b, .046, z, .019), .0062, 'lin2', (1, .5, 1), 7, 5) for z in (1.09, 1.16, 1.23, 1.30)]
    with os_('buste'): nappe([[((.060+.016*t)*cos(a), .009+(.057+.016*t)*sin(a), 1.476-.030*t) for a in np.linspace(-pi/2+.55, 3*pi/2-.55, F_(30, 15))] for t in np.linspace(0, 1, 4)], 'noirv', double=True, vers='dehors')
    for q in S2: manche9(q, ep, 'lin2', .825, .032, 1.12, bord='noirv'); main_(q, ep)
    g = jambes9('ton2', .083, 1.0, denim, fin=.058); pied9(.083); G.objet('buste'); couronne9(v); _teteobj(v, lambda: casquette9('noirv', 'rougev', 'lin2')); return os_de(v, ep)
def cadre9():   # le cadre pressé : le costume croisé aux épaules larges, la chemise blanche, la cravate, l'attaché-case est dans le jeu
    _mats9('#39424f', '#343c48', '#3a2616', cravate='#a8283a'); v = visage(dict(F9, zc=1.590, m=1.12, menton=1.25, joue=.94, nez=1.12, nezl=1.10, levre=.84, sourire=1.05, homme=True, cils=False, sourcil=1.5, arc=.6, ouv=.58, oeil=1.02, age=.25, lunettes=True)); ep = .194; cou(v); b = tronc9('blancv', False, ep, 1.08, zbas=.86, hanche=1.02, pau=.006); G.objet('buste'); col9('blancv', False); cravate9(b, 'cravate')
    veste9(b, 'ton', .80, lambda z: .004+.30*max(0, z-1.16)-.24*max(0, z-1.33), .0115, (1.16, .048), poids=lambda V: wB(V, .92) if False else (IO['bassin'], sm((1.03-V[:, 2])/.12)))
    with os_('buste', wT): [boule(*surf(b, q*.034, z, .0165), .0085, 'noir', (1, .5, 1), 9, 5) for q in S2 for z in (1.10, 1.02)]; nappe([[surf(b, .070+u*.026, 1.300+.004*w, .0150) for u in (-1, 0, 1)] for w in (-1, 1)], 'noirv', double=True); nappe([[surf(b, .070+u*.018, 1.304+w*(.020-.008*abs(u)), .0145) for u in (-1, 0, 1)] for w in (0, 1)], 'blancv', double=True); [nappe([[surf(b, q*.090+u*.034, .955+w*.022, .0155) for u in (-1, 0, 1)] for w in (0, 1)], 'ton', double=True) for q in S2]
    for q in S2: manche9(q, ep, 'ton', .822, .035, 1.12, pau=.006, bord='blancv'); main_(q, ep)
    jambes9('ton2', .084, 1.02, fin=.060); pied9(.084, 'lacets', 'soulier'); G.objet('buste'); cheveux(v, 'court'); return os_de(v, ep)
def dame9():   # la dame élégante : le tailleur à épaulettes et boutons dorés, la jupe droite, les perles, le foulard, l'escarpin
    _mats9('#b03048', '#b03048', '#8a5a30', soulier=('#1a1a20', .3, 0, 0, 0)); v = visage(dict(F9, joue=1.02, nez=.96, nezl=.94, levre=1.22, sourire=1.15, arc=1.4, age=.2)); ep = .176; cou(v); b = tronc9('blancv', True, ep, .98, zbas=.93, hanche=.98, pau=.008); G.objet('buste')
    veste9(b, 'ton', .945, lambda z: .003+.26*max(0, z-1.18)-.14*max(0, z-1.33), .0105, (1.18, .044)); collier9(b, 'blancv', 1.375); boutons9(b, (1.15, 1.08, 1.01), 'laiton', .012, .0150, .0085)
    with os_('buste', wT): [(nappe([[surf(b, q*.086+u*.030, .985+w*.018, .0140) for u in (-1, 0, 1)] for w in (0, 1)], 'noirv', double=True), boule(*surf(b, q*.086, .992, .0165), .0052, 'laiton', (1, .5, 1), 7, 5)) for q in S2]
    for q in S2: manche9(q, ep, 'ton', .835, .030, 1.05, pau=.008); main_(q, ep)
    jupe('ton2', 1.04, .52, .128, .150, 3, None, None, amp=.0016); jambenue9('collant', .070, .74, .96); pied9(.070, 'escarpin', 'soulier', 'collant'); bandouliere9(b, 'noirv', 1); G.objet('buste'); longs9(v, .055, True, .004, .16); boucles_o9(v); return os_de(v, ep)
def fleurs9(V):   # le tissu imprimé : des petites fleurs claires semées
    p = V*A_([1, 1, 1]); a = np.arctan2(p[:, 1], p[:, 0])*.17; u, w = a*24, p[:, 2]*24; i, j = np.floor(u), np.floor(w); h = np.sin(i*12.98+j*78.2)*43758.5; h -= np.floor(h); d = np.hypot(u-i-.5-.2*np.sin(h*9), w-j-.5-.2*np.cos(h*17)); k = sm((.30-d)/.07)*(h > .25); T = np.ones((len(V), 3)); return T+k[:, None]*(A_([1.7, 1.75, 1.45])-1)
def robe9():   # la robe d'été à fleurs, les longs cheveux, les ballerines, le panier
    _mats9('#3f6a9a', '#3f6a9a', '#8a5426', soulier=('#b8483a', .4, 0, 0, 0)); v = visage(dict(F9, joue=1.12, nez=.80, nezl=.90, levre=1.14, sourire=1.55, oeil=1.14, arc=1.2)); ep = .160; cou(v); b = tronc9('ton', True, ep, .94, zbas=1.0, teint=fleurs9, n=(12000, 2300)); G.objet('buste')
    with os_('buste'): nappe([[surf(b, x*(.10+.9*t), 1.335+.10*t, .0026) for x in np.linspace(-.044, .044, 7)] for t in np.linspace(0, 1, 6)], 'peau', double=True, vers=(0, -1, 0)); [lisr([surf(b, q*(.004+.044*t), 1.335+.10*t, .0040) for t in np.linspace(0, 1, 7)], .0034, 'blancv', 5, 2) for q in S2]
    boutons9(b, (1.10, 1.16, 1.22, 1.28), 'blancv'); jupe_fl9('ton', 1.045, .50, .122, .262); G.objet('buste')
    with os_('buste', wT): _ceint(b, 1.050, .030, 'blancv', .006, 'laiton')
    for q in S2: bras9(q, ep, 'ton', 1.205, 1.10, fleurs9, 'blancv'); main_(q, ep)
    jambenue9('peau', .070, .72, .95); pied9(.070, 'escarpin', 'soulier'); G.objet('buste'); longs9(v, .17, False); return os_de(v, ep)
def jupe_fl9(m, z0, z1, r0, r1, plis=9, amp=.013):
    G.objet('buste'); n = F_(170, 52); f = lambda a, t, d=0.: (lambda r, w: ((r+w)*cos(a), (r*(.80+.14*t)+w)*sin(a)+.010*t, z0+(z1-z0)*t))(r0+(r1-r0)*t**.85+d, amp*(.25+1.2*t)*(sin(a*plis+.7)+.35*sin(a*(plis*2+1)))); As = np.linspace(0, 2*pi, n+1)
    with os_('bassin', wB, fleurs9): nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, F_(60, 12))], m, vers='dehors'); nappe([[f(a, t, -.004) for a in As[::2]] for t in np.linspace(.55, 1, 4)], m, double=True)
def polo9():   # le monsieur en polo rayé, un peu de ventre, le crâne dégarni, la moustache, la banane à la ceinture
    _mats9('#e6dfce', '#8a7a5c', '#4a3322'); v = visage(dict(F9, zc=1.588, m=1.16, menton=1.12, joue=1.22, nez=1.14, nezl=1.22, levre=.86, sourire=1.35, homme=True, cils=False, sourcil=1.7, arc=.6, ouv=.58, oeil=1.0, age=.5)); ep = .190; cou(v); raies = lambda V: 1-(.62*sm((np.abs((V[:, 2]*17) % 1-.5)-.33)/.05))[:, None]*A_([.80, .45, .22]); b = tronc9('ton', False, ep, 1.12, .55, zbas=.90, hanche=1.09, teint=raies, n=(19000, 2600)); G.objet('buste'); col9('blancv', True); patte9(b, 'blancv', 1.29); boutons9(b, (1.31, 1.35), 'ton')
    for q in S2: bras9(q, ep, 'ton', 1.165, 1.06, raies, 'blancv', True); main_(q, ep)
    jambes9('ton2', .086, 1.05, fin=.062, zh=.945); pied9(.086, 'mocassin', 'cuirb'); G.objet('buste')
    with os_('avant0'): lisr([(-ep+.0225*cos(a), .0245*sin(a), .835) for a in np.linspace(0, 2*pi, F_(21, 11))], .0052, 'noir2', 5, 1); boule(-ep-.021, -.006, .835, .0125, 'laiton', (.45, 1, 1), 10, 6)
    couronne9(v); _teteobj(v, moust9); return os_de(v, ep)
def mamie9():   # la grand-mère : le chignon gris, le gilet de laine sur le chemisier, la jupe plissée, les lunettes, les gros souliers
    _mats9('#7a5a72', '#4a4a56', '#c9c4bb', collant=('#c9a58c', .6, 0, 0, 0), sourcil=('#a8a298', .7, 0, 0, 0)); v = visage(dict(F9, sc=1.13, m=1.03, joue=1.16, nez=1.06, nezl=1.06, levre=.86, sourire=1.5, arc=1.2, age=1.0, ouv=.52, lunettes=True, sourcil=.8)); ep = .164; cou(v); b = tronc9('blancv', True, ep, 1.06, .35, zbas=.90, hanche=1.02); maille = lambda V: (1+.13*np.sin(V[:, 2]*420)*np.sin(np.arctan2(V[:, 1], V[:, 0])*60))[:, None]*np.ones(3); G.objet('buste')
    veste9(b, 'ton', .915, lambda z: .022+.16*max(0, z-1.24), .0110, None, maille); col9('blancv', False); boutons9(b, (1.22, 1.14, 1.06, .98), 'laiton', .020, .0145, .0062)
    with os_('buste'): boule(0, -.074, 1.430, .0100, 'laiton', (1, .5, 1.2), 10, 6)
    for q in S2: manche9(q, ep, 'ton', .830, .031, 1.02, maille); main_(q, ep)
    jupe('ton2', .945, .40, .146, .205, 22, None, None, amp=.006); jambenue9('collant', .072, .60, 1.05); pied9(.072, 'mocassin', 'soulier'); G.objet('buste'); perm9(v); boucles_o9(v, 'blancv', .004); return os_de(v, ep)
def papi9():   # le grand-père : la casquette de tweed, la moustache blanche, la veste de velours, le pull sans manches et la cravate
    _mats9('#6a4e34', '#55524c', '#cfcac0', pull='#7a2f34', cravate='#2f4a3a', casq=('#7a6e5c', .9, 0, 1, 0), sourcil=('#b8b2a6', .7, 0, 0, 0)); v = visage(dict(F9, zc=1.586, m=1.10, menton=1.10, joue=1.10, nez=1.24, nezl=1.22, busque=.5, levre=.78, sourire=1.3, homme=True, cils=False, sourcil=2.0, arc=.6, ouv=.52, oeil=.98, age=1.0)); ep = .184; cou(v); b = tronc9('pull', False, ep, 1.08, .4, zbas=.86, hanche=1.02); G.objet('buste')
    with os_('buste'): nappe([[surf(b, x*t, 1.25+.165*t, .0030) for x in np.linspace(-.050, .050, 7)] for t in np.linspace(.04, 1, F_(9, 6))], 'blancv', double=True, vers=(0, -1, 0))
    col9('blancv', False); cravate9(b, 'cravate', 1.255); cotes = lambda V: (1+.10*np.sin(np.arctan2(V[:, 1], V[:, 0])*150))[:, None]*np.ones(3); veste9(b, 'ton', .82, lambda z: .030+.10*max(0, z-1.10), .0115, (1.12, .044), cotes)
    for q in S2: manche9(q, ep, 'ton', .822, .035, 1.08, bord='blancv'); main_(q, ep)
    jambes9('ton2', .084, 1.02, fin=.062); pied9(.084, 'lacets', 'soulier'); G.objet('buste'); couronne9(v)
    def casq():
        moust9(1.25)
        with G.at(0, .006, .054, rx=-.12): Q = np.linspace(0, 2*pi, F_(49, 25)); H = lambda a, r, z: (r*.98*cos(a), .004+r*1.12*sin(a), z+.003*sin(a*5)*(r > .1)); nappe([[H(a, r, z-.024*max(0, -sin(a))*(r > .108)) for a in Q] for r, z in ((.0965, -.008), (.0985, .012), (.118, .028), (.126, .042), (.112, .060), (.070, .072), (.001, .076))], 'casq', double=True, vers=(0, 0, 1)); boule(0, .004, .077, .008, 'casq', (1, 1, .5), 8, 5); nappe([[((.0950+.002*t)*cos(a), .004+(.1060+.036*t*max(0, -sin(a))**.8)*sin(a), -.006-.016*t*max(0, -sin(a))) for a in np.linspace(-pi+.35, -.35, F_(21, 11))] for t in np.linspace(0, 1, F_(6, 4))], 'casq', double=True, vers=(0, 0, 1))
    _teteobj(v, casq); return os_de(v, ep)
ENF9 = dict(sc=1.40, zc=1.612, m=.99, joue=1.22, nez=.62, nezl=.90, levre=.95, bouche=.95, sourire=1.5, oeil=1.15, arc=1.0, ouv=.80, menton=.92, crane=1.02)
def gamin9():   # le garçon : le tee-shirt rayé, le short, les genoux à l'air, les baskets, le cartable
    _mats9('#f0ece0', '#37548a', '#7a4a26'); v = visage(dict(ENF9, cils=False, sourcil=1.15)); ep = .158; cou(v); raies = lambda V: 1-(sm((np.abs((V[:, 2]*13) % 1-.5)-.25)/.04))[:, None]*A_([.22, .82, .80]); b = tronc9('ton', False, ep, .98, zbas=.93, hanche=.98, teint=raies, n=(19000, 2600)); G.objet('buste'); encol9(b, 'rougev')
    for q in S2: bras9(q, ep, 'ton', 1.15, 1.08, raies, 'rougev'); main_(q, ep)
    jambenue9('peau', .080, .66, 1.0); short9('ton2', .080); pied9(.080)
    G.objet('jambes')
    for q in S2:
        with os_('tibia%d' % (0 if q < 0 else 1)): nappe([[(q*.080+r*cos(a), .013+r*1.05*sin(a), z) for a in np.linspace(0, 2*pi, F_(21, 11))] for z, r in ((.215, .040), (.212, .045), (.190, .045), (.15, .0385), (.09, .036))], 'blancv', double=True, vers='dehors')
    cartable9(); G.objet('buste'); cheveux(v, 'folle'); return os_de(v, ep)
def short9(m, lx, z=.60, teint=None):
    G.objet('jambes'); g = Glaise((-.25, -.21, z-.03), (.25, .21, 1.06), P_(.0048, .0070)); g.ell((0, .008, .945), (.146, .110, .085), .01); g.cone((0, .004, 1.0), (0, .002, 1.06), .112, .115, .05); [g.cone((q*lx*.94, .004, .87), (q*lx*1.04, 0, z-.02), .082, .084, .03) for q in S2]; X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); g.D = np.maximum(np.maximum(g.D+.0022*np.sin(Z*70+X*60), z-Z), Z-1.045).astype('f4')
    with os_('bassin', lambda V: (np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']), sm((.90-V[:, 2])/.13)*np.maximum(sm(np.abs(V[:, 0])/.05+.15), sm((.80-V[:, 2])/.07))), teint): peau(g, m, N_(4200, 1100), 1)
def gamine9():   # la fillette : les couettes, la salopette de jean, le sous-pull jaune, les baskets
    _mats9('#f0c23a', '#4f74a8', '#9a5a2a'); v = visage(dict(ENF9, arc=1.2, joue=1.26, levre=1.0)); ep = .154; cou(v); b = tronc9('ton', False, ep, .96, zbas=.98); G.objet('buste'); encol9(b, 'ton', .0085)
    for q in S2: manche9(q, ep, 'ton', .830, .030, 1.02); main_(q, ep)
    g = jambes9('ton2', .076, 1.0, denim, fin=.056, zh=1.06, revers='rougev'); pied9(.076, 'basket', 'rougev'); G.objet('buste')
    with os_('buste', wT, denim9):
        nappe([[surf(b, x*(1.0-.22*t), 1.02+.26*t, .0075) for x in np.linspace(-.105, .105, F_(13, 7))] for t in np.linspace(0, 1, F_(11, 6))], 'ton2', double=True, vers=(0, -1, 0)); _poche(b, 0, 1.215, 'ton2', 'laiton', .044, .062)
        for q in S2: lisr([surf(b, q*.078, 1.262, .0105), surf(b, q*.082, 1.34, .011), (q*.078, .000, 1.440), (q*.060, .085, 1.36), (q*.020, .118, 1.20), (q*.010, .112, 1.05)], .0100, 'ton2', 5, 5); boule(*surf(b, q*.078, 1.262, .0190), .0105, 'laiton', (1, .5, 1), 10, 6)
    tires9(v, ((-1, 1, .115), (1, 1, .115)), 'rougev'); return os_de(v, ep)
def serveur9():   # le garçon de café : la chemise blanche, le gilet noir à poches, le nœud papillon, le long tablier blanc, le torchon
    _mats9('#17171c', '#1c1c22', '#241811'); v = visage(dict(F9, zc=1.590, m=1.08, menton=1.18, joue=.96, nez=1.14, nezl=1.02, levre=.84, sourire=1.3, homme=True, cils=False, sourcil=1.6, arc=.9, ouv=.58, oeil=1.02)); ep = .186; cou(v); b = tronc9('blancv', False, ep, 1.04, zbas=.98); G.objet('buste'); veste9(b, 'ton', 1.0, lambda z: .003+.30*max(0, z-1.24), .0085, None); col9('blancv', False); boutons9(b, (1.21, 1.16, 1.11, 1.06), 'laiton', 0, .0115, .0055)
    with os_('buste'): _noeud9('noirv')
    with os_('buste', wT): [nappe([[surf(b, q*.080+u*.026, 1.145+w*.010-.006*u*q, .0105) for u in (-1, 0, 1)] for w in (0, 1)], 'noirv', double=True) for q in S2]
    for q in S2: manche9(q, ep, 'blancv', .822, .030, 1.06); main_(q, ep)
    jambes9('ton2', .084, 1.0, fin=.058); pied9(.084, 'lacets', 'soulier'); G.objet('buste'); n = F_(60, 28)
    with os_('bassin', wB): f = lambda a, t, d=0.: ((.150+.030*t+d+.005*t*sin(a*9))*cos(a), (.118+.034*t+d+.005*t*sin(a*9))*sin(a)+.006, 1.045-.63*t); As = np.linspace(-pi*1.12, pi*.12, n); [nappe([[f(a, t, d) for a in As] for t in np.linspace(0, 1, F_(16, 8))], 'blancv', double=True, vers='dehors') for d in (0,)]; lisr([f(a, .012, .004) for a in np.linspace(0, 2*pi, F_(41, 21))], .0075, 'blancv', 5, 1); [lisr([(q*.008, .128, 1.038), (q*.030, .150, 1.0), (q*.034, .158, .86)], .0060, 'blancv', 5, 4) for q in S2]; nappe([[(.118+.030*u, -.098+.018*u-.006*t, 1.045-.24*t) for u in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, 6)], 'lin2', double=True)
    cheveux(v, 'court'); _teteobj(v, lambda: moust9(.7)); return os_de(v, ep)
def _tablier9(b, femme):   # le tablier blanc à bavette, ses bretelles croisées, son nœud dans le dos
    with os_('buste', wT): nappe([[surf(b, x*(1.0-.16*t), 1.03+.27*t, .0125) for x in np.linspace(-.098, .098, F_(13, 7))] for t in np.linspace(0, 1, F_(11, 6))], 'blancv', double=True, vers=(0, -1, 0)); [lisr([surf(b, q*.080, 1.296, .0135), surf(b, q*.080, 1.36, .0135), (q*.074, .000, 1.442), (q*.055, .085, 1.36), (-q*.020, .122, 1.18), (-q*.045, .120, 1.05)], .0085, 'blancv', 5, 5) for q in S2]
    n = F_(60, 28); L_ = .46 if femme else .60
    with os_('bassin', wB):
        f = lambda a, t, d=0.: ((.156+(.056 if femme else .036)*t+d+.006*t*sin(a*(13 if femme else 9)))*cos(a), (.124+(.060 if femme else .042)*t+d+.006*t*sin(a*(13 if femme else 9)))*sin(a)+.006, 1.050-L_*t); nappe([[f(a, t) for a in np.linspace(-pi*1.10, pi*.10, n)] for t in np.linspace(0, 1, F_(16, 8))], 'blancv', double=True, vers='dehors'); lisr([f(a, .012, .004) for a in np.linspace(0, 2*pi, F_(41, 21))], .0085, 'blancv', 5, 1)
        [lisr([(q*.008, .134, 1.040), (q*.045, .158, 1.065), (q*.060, .160, 1.03), (q*.012, .140, 1.036)], .0070, 'blancv', 5, 4) for q in S2]; [lisr([(q*.010, .136, 1.036), (q*.030, .158, .98), (q*.036, .166, .84)], .0062, 'blancv', 5, 4) for q in S2]
        if femme: nappe([[f(a, 1.0+.10*w, .010*w+.007*sin(a*46)) for a in np.linspace(-pi*1.10, pi*.10, F_(150, 60))] for w in (0, 1)], 'blancv', double=True, vers='dehors')
def boulangere9():   # la boulangère : la blouse rose, le tablier blanc à volant, le serre-tête, la permanente, le sourire
    _mats9('#d9808e', '#c96f80', '#7a4a26'); v = visage(dict(F9, joue=1.22, nez=.94, nezl=.98, levre=1.12, sourire=1.75, arc=1.25, age=.12)); ep = .170; cou(v); b = tronc9('ton', True, ep, 1.08, zbas=.92, hanche=1.04); G.objet('buste'); col9('blancv', False); _tablier9(b, True)
    with os_('buste'): boule(0, -.078, 1.428, .0085, 'laiton', (1, .5, 1), 10, 6)
    for q in S2: bras9(q, ep, 'ton', 1.12, 1.08, None, 'blancv'); main_(q, ep)
    jupe('ton', 1.04, .50, .138, .182, 9, None, None, amp=.004); jambenue9('collant', .072, .70, 1.02); pied9(.072, 'mocassin', 'blancv'); G.objet('buste'); perm9(v); boucles_o9(v); return os_de(v, ep)
def boulanger9():   # le boulanger : la veste blanche croisée, le foulard, le pantalon à petits carreaux, le tablier, la toque, la farine
    _mats9('#f4f2ec', '#7a8796', '#4a3222'); v = visage(dict(F9, zc=1.590, m=1.10, menton=1.14, joue=1.14, nez=1.22, nezl=1.14, levre=.9, sourire=1.6, homme=True, cils=False, sourcil=1.6, arc=1.0, ouv=.56, oeil=1.0)); ep = .190; cou(v); b = tronc9('blancv', False, ep, 1.14, zbas=.98); G.objet('buste'); col9('blancv', False); _tablier9(b, False)
    with os_('buste', wT): [boule(*surf(b, q*.052, z, .0150), .0065, 'noirv', (1, .5, 1), 8, 5) for q in S2 for z in (1.335,)]; lisr([(.064*cos(a), .010+.061*sin(a), 1.436-.012*max(0, -sin(a))) for a in np.linspace(0, 2*pi, F_(29, 15))], .0115, 'rougev', 8, 1); boule(0, -.070, 1.418, .014, 'rougev', (1, .7, 1), 9, 6)
    for q in S2: manche9(q, ep, 'blancv', .845, .033, 1.10); main_(q, ep)
    car = lambda V: 1+.55*((np.floor(V[:, 2]*60)+np.floor(np.arctan2(V[:, 1], V[:, 0]-np.sign(V[:, 0])*.085)*9)) % 2)[:, None]*np.ones(3); jambes9('ton2', .084, 1.06, car, fin=.060); pied9(.084, 'mocassin', 'soulier'); G.objet('buste'); cheveux(v, 'court')
    def toque():
        z0 = .050; A_l = np.linspace(0, 2*pi, F_(49, 25)); R = lambda a, z, r: (r*1.0*cos(a), .014+r*1.13*sin(a), z)
        nappe([[R(a, z0+h, r) for a in A_l] for h, r in ((0, .0915), (.055, .0945), (.062, .092))], 'blancv', double=True, vers='dehors'); nappe([[R(a, z0+h+.004*sin(a*3), r*(1+k*sin(a*14))) for a in A_l] for h, r, k in ((.058, .092, 0), (.078, .112, .03), (.105, .124, .05), (.128, .116, .05), (.142, .080, .04), (.146, .030, 0), (.146, .002, 0))], 'blancv', double=True, vers='dehors')
    _teteobj(v, lambda: moust9(1.0)); _teteobj(v, toque); return os_de(v, ep)
def _noeud9(m):
    for q in S2: nappe([[(q*(.004+.036*u), -.0800-.006*sin(pi*u), 1.432+w*(.0065+.0125*u**1.3)) for w in np.linspace(-1, 1, 5)] for u in np.linspace(0, 1, F_(8, 5))], m, double=True)
    boule(0, -.0830, 1.432, .0088, m, (1, .8, 1.05), 10, 7)
def rockeur9():   # le rockeur : les cheveux longs, le perfecto noir, le tee-shirt, le jean serré, le foulard
    _mats9('#1a1a20', '#4a5f80', '#2a1a10'); M_('ton', '#22222a', .42, 0, 0, 3); v = visage(dict(F9, zc=1.590, m=1.04, menton=1.18, joue=.90, nez=1.10, nezl=1.02, levre=.98, sourire=1.05, homme=True, cils=False, sourcil=1.5, arc=.7, ouv=.54, oeil=1.04, rase=True)); ep = .186; cou(v); b = tronc9('noirv', False, ep, 1.02, zbas=.98); G.objet('buste'); veste9(b, 'ton', 1.03, lambda z: .040+.10*max(0, z-1.15), .0125, (1.16, .056)); encol9(b, 'noirv')
    with os_('buste', wT): lisr([surf(b, .098, 1.05, .0160), surf(b, .080, 1.16, .0165), surf(b, .092, 1.28, .0200)], .0032, 'acier', 5, 5); lisr([surf(b, -.066, 1.18, .0160), surf(b, -.108, 1.21, .0160)], .0032, 'acier', 5, 3); lisr([surf(b, .108, 1.12, .0160), surf(b, .076, 1.10, .0160)], .0030, 'acier', 5, 3); [boule(*surf(b, q*.088, 1.335, .0230), .0052, 'acier', nu=7, nv=5) for q in S2]; _ceint(b, 1.045, .030, 'ton', .0155, 'acier')
    for q in S2: manche9(q, ep, 'ton', .822, .033, 1.06); main_(q, ep)
    jambes9('ton2', .080, .93, denim, fin=.050); pied9(.080, 'mocassin', 'noir'); G.objet('buste')
    with os_('buste'): lisr([(.063*cos(a), .010+.060*sin(a), 1.440-.012*max(0, -sin(a))) for a in np.linspace(0, 2*pi, F_(29, 15))], .0125, 'rougev', 8, 1); lisr([(0, -.062, 1.424), (.006, -.090, 1.385), (.010, -.100, 1.335)], [.013, .012, .003], 'rougev', 6, 4)
    longs9(v, .10, False, .016, .10); return os_de(v, ep)
def chemise9():   # le monsieur en chemise à manches courtes, col ouvert, jean clair, cheveux crépus ras, grand sourire
    _mats9('#d8762a', '#7c93b4', '#17110f'); v = visage(dict(F9, zc=1.590, m=1.12, menton=1.28, joue=1.02, nez=.96, nezl=1.38, levre=1.18, bouche=1.08, sourire=1.7, homme=True, cils=False, sourcil=1.35, arc=.8, ouv=.60, oeil=1.06)); ep = .190; cou(v); motif = lambda V: 1+(.55*sm((np.abs(np.sin(V[:, 0]*46+1.2*np.sin(V[:, 2]*40)))-.80)/.08))[:, None]*A_([.25, .7, 1.4]); b = tronc9('ton', False, ep, 1.08, zbas=.90, hanche=1.08, teint=motif, n=(16000, 2400)); G.objet('buste')
    with os_('buste'): nappe([[surf(b, x*(.10+.9*t), 1.325+.115*t, .0026) for x in np.linspace(-.040, .040, 7)] for t in np.linspace(0, 1, 6)], 'peau', double=True, vers=(0, -1, 0))
    col9('ton', True); patte9(b, 'ton', .93, 1.325, .012, .0034); boutons9(b, (.97, 1.05, 1.13, 1.21, 1.29), 'blancv', 0, .0052)
    with os_('buste', wT): nappe([[surf(b, .072+u*.032, 1.300-w*.068-.006*w*(1-abs(u)), .0040) for u in (-1, -.5, 0, .5, 1)] for w in (0, .5, 1)], 'ton', double=True, vers=(0, -1, 0))
    for q in S2: bras9(q, ep, 'ton', 1.150, 1.12, motif, 'ton', True); main_(q, ep)
    jambes9('ton2', .085, 1.0, denim, fin=.058, zh=.940); pied9(.085); G.objet('buste')
    with os_('avant0'): lisr([(-ep+.0225*cos(a), .0245*sin(a), .835) for a in np.linspace(0, 2*pi, F_(21, 11))], .0052, 'laiton', 5, 1); boule(-ep-.021, -.006, .835, .0125, 'blancv', (.45, 1, 1), 10, 6)
    _ras(v); return os_de(v, ep)
def maman9():   # la maman : la queue de cheval, le grand pull à motifs, le caleçon, les baskets, la banane
    _mats9('#7a4a9a', '#22222c', '#4a2c1a'); v = visage(dict(F9, joue=1.14, nez=.90, nezl=.96, levre=1.10, sourire=1.5, arc=1.15)); ep = .172; cou(v); jac = lambda V: 1+((np.abs(V[:, 2]-1.27) < .052)*sm((np.sin(np.arctan2(V[:, 1], V[:, 0])*22)*.5+.5-np.abs(V[:, 2]-1.27)/.055)/.10))[:, None]*A_([1.6, 1.9, .5])+(.10*np.sin(V[:, 2]*380))[:, None]; b = tronc9('ton', True, ep, 1.08, zbas=.84, hanche=1.10, teint=jac, n=(19000, 2600)); encol9(b, 'ton', .0085); G.objet('buste')
    with os_('bassin'): nappe([[((.152+e)*cos(a), .012+(.122+e)*sin(a), z) for a in np.linspace(0, 2*pi, F_(41, 21))] for z, e in ((.872, .004), (.868, .011), (.842, .011), (.838, .002))], 'ton', double=True, vers='dehors')
    for q in S2: manche9(q, ep, 'ton', .822, .029, 1.16); main_(q, ep)
    jambes9('ton2', .074, .86, fin=.036, bas=.10, pli=False); pied9(.074, 'basket', 'basket'); tires9(v, ((0, 1, .13),), 'jaunev', True); boucles_o9(v); return os_de(v, ep)
def _manteau9(femme, o, ch, T, T2, cx, z1=.50, echarpe=True, pap=False, lx=None):   # l'hiver : le grand manteau croisé, l'écharpe, les gants
    _mats9(T, T2, cx, sourcil=((cx if pap else '#3a271a'), .7, 0, 0, 0)); v = visage(dict(F9, **o)); ep = .172 if femme else .190; cou(v); G.objet('buste'); b = tronc9('ton', femme, ep, 1.02 if femme else 1.12, zbas=1.0, pau=.004); pan9('ton', 1.045, z1, .128 if femme else .140, .205 if femme else .190)
    with os_('buste', wT): [nappe([[surf(b, q*(.006+(.012+.066*sin(pi*min(1, .10+t*.86))**.8*(1-.30*t))*u), 1.17+.245*t, .005+.0095*sin(pi*(.10+.75*u))) for u in np.linspace(0, 1, F_(7, 4))] for t in np.linspace(0, 1, F_(15, 8))], 'ton', double=True, vers=(0, -1, 0)) for q in S2]; lisr([surf(b, .046, z, .004) for z in np.linspace(1.01, 1.17, 6)], .0030, 'ton', 5, 2); [boule(*surf(b, q*.040+.004, z, .006), .0100, 'noirv', (1, .5, 1), 10, 6) for q in S2 for z in (1.14, 1.06)]
    with os_('bassin', wT): nappe([[((.139 if femme else .150)*cos(a), .006+(.112 if femme else .121)*sin(a), 1.030+w*.017) for a in np.linspace(0, 2*pi, F_(41, 21))] for w in (-1, 1)], 'ton', double=True, vers='dehors') if femme else None
    with os_('buste'): nappe([[((.064+.028*t)*cos(a), .010+(.060+.030*t)*sin(a), 1.486-.050*t+.010*(1-t)*max(0, sin(a))) for a in np.linspace(-pi/2+.55, 3*pi/2-.55, F_(32, 16))] for t in np.linspace(0, 1, 5)], 'ton', double=True, vers='dehors')
    if echarpe:
        with os_('buste'): e = Glaise((-.13, -.18, 1.14), (.13, .12, 1.51), P_(.0045, .0066)); [e.meche([(.063*cos(a+k), .006+.061*sin(a+k)-.006*k, 1.452-.022*k+.006*sin(a*2)) for a in np.linspace(0, 2*pi, 13)], .0190, .010, 3) for k in (0, 1)]; e.meche([(.026, -.078, 1.43), (.036, -.122, 1.36), (.040, -.140, 1.27), (.044, -.142, 1.17)], [.022, .021, .020, .022], .01, 6, plat=(1, .5)); X, Y, Z = np.meshgrid(*e.ax, indexing='ij', sparse=True); e.D = (e.D+.0016*np.sin(Z*230+X*60)).astype('f4'); peau(e, 'ton2', N_(5200, 1000), 1)
    for q in S2: manche9(q, ep, 'ton', .822, .034, 1.12, pau=.004); main_(q, ep)
    if femme: jambenue9('collant', .072, .72, 1.0); pied9(.072, 'mocassin', 'soulier')
    else: jambes9('ton2', .084, 1.0, fin=.060); pied9(.084, 'lacets', 'soulier')
    G.objet('buste'); ch(v); return os_de(v, ep)
def passantef(): return _manteau9(True, dict(joue=1.08, nez=.88, nezl=.94, sourire=1.25, arc=1.2, levre=1.12), lambda v: longs9(v, .07, False, .004, .14), '#3d4a63', '#8a2f3a', '#5a3820')
def passanteg(): return _manteau9(True, dict(m=.97, joue=1.02, nez=1.02, nezl=.98, sourire=1.0, arc=1.35, age=.45, ouv=.58, levre=1.05), lambda v: (cheveux(v, 'chignon'), boucles_o9(v)), '#3d4a63', '#2a2d38', '#5a3820', echarpe=False)
def passantm(): return _manteau9(False, dict(zc=1.590, m=1.10, menton=1.22, joue=.96, nez=1.10, nezl=1.10, levre=.86, sourire=1.1, homme=True, cils=False, sourcil=1.45, arc=.6, oeil=1.02, ouv=.57), lambda v: cheveux(v, 'court'), '#3d4a63', '#2a2d38', '#5a3820', .72, False)
def passantv(): return _manteau9(False, dict(zc=1.586, m=1.08, menton=1.12, joue=1.08, nez=1.22, nezl=1.18, busque=.5, levre=.78, sourire=1.2, homme=True, cils=False, sourcil=1.8, arc=.5, age=.95, lunettes=True, oeil=1.0, ouv=.52), lambda v: couronne9(v), '#3d4a63', '#2a2d38', '#8a8680', .52, True, True)
def sportif9():   # le survêtement de nylon : les bandes, la fermeture à demi ouverte, le bandeau
    _mats9('#2a6ab0', '#2a6ab0', '#6a4426'); v = visage(dict(F9, zc=1.590, m=1.08, menton=1.2, joue=.94, nez=1.04, nezl=1.10, levre=.92, sourire=1.3, homme=True, cils=False, sourcil=1.35, arc=.7, ouv=.62, oeil=1.06)); ep = .186; cou(v); b = tronc9('blancv', False, ep, 1.03, zbas=.92); G.objet('buste'); epaul = lambda V: 1+(sm((V[:, 2]-1.300-.10*np.abs(V[:, 0]))/.004)*(V[:, 2] > 1.2))[:, None]*(A_([5.0, 2.2, 1.38])-1)*.96
    veste9(b, 'ton', .935, lambda z: .002+.22*max(0, z-1.22), .0135, None, epaul); encol9(b, 'blancv')
    with os_('buste'): nappe([[((.061+.012*t)*cos(a), .009+(.058+.012*t)*sin(a), 1.482-.040*t) for a in np.linspace(-pi/2+.42, 3*pi/2-.42, F_(30, 15))] for t in np.linspace(0, 1, 4)], 'ton', double=True, vers='dehors')
    with os_('buste', wT): lisr([surf(b, 0, z, .0140) for z in np.linspace(.95, 1.215, 8)], .0028, 'acier', 5, 2)
    for q in S2:
        manche9(q, ep, 'ton', .822, .031, 1.14); main_(q, ep); b_ = 0 if q < 0 else 1
        with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062))): [lisr([(q*(ep+r), y, z) for z, r in ((1.37, .044), (1.30, .056), (1.18, .052), (1.05, .049), (.94, .045), (.85, .040))], .0040, 'blancv', 4, 4) for y in (-.012, .012)]
    jambes9('ton2', .083, 1.02, fin=.050); G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; [None for _ in ()]
        with os_('cuisse%d' % b_, lambda V, b_=b_: (IO['tibia%d' % b_], sm((.480-V[:, 2])/.085))): [lisr([(q*(.083+r), y, z) for z, r in ((.62, .0625), (.55, .0605), (.45, .0580), (.28, .0550), (.10, .0520))], .0040, 'blancv', 4, 4) for y in (-.010, .014)]
    pied9(.083); G.objet('buste'); court9(v); _teteobj(v, lambda: lisr([(.0905*cos(a), .010+.1050*sin(a), .062-.010*sin(a)) for a in np.linspace(0, 2*pi, F_(41, 21))], .0095, 'rougev', 6, 1)); return os_de(v, ep)
def gaminh9():   # l'enfant en hiver : l'anorak bicolore, le bonnet à pompon, l'écharpe, les moufles, les après-ski
    _mats9('#c8303a', '#2c3a5c', '#7a4a26', soulier=('#3a4a7a', .6, 0, 0, 0)); v = visage(dict(ENF9, cils=False, sourcil=1.1)); ep = .170; cou(v); boud = lambda V: (1+.10*np.cos((V[:, 2]-.93)*2*pi/.078))[:, None]*np.ones(3); b = tronc9('ton', False, ep, 1.16, zbas=.88, hanche=1.10, te=False); X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); b.D = np.maximum(b.D-.0065*np.abs(np.sin((Z-.93)*pi/.078))**.6*(Z < 1.40), .88-Z).astype('f4'); G.objet('buste')
    with os_('buste', wT, boud): peau(b, 'ton', N_(12000, 2300), 1)
    patte9(b, 'jaunev', .90, 1.39, .010, .0070)
    with os_('buste'): e = Glaise((-.13, -.18, 1.12), (.13, .13, 1.52), P_(.0045, .0066)); [e.meche([(.070*cos(a+k), .006+.066*sin(a+k)-.008*k, 1.448-.024*k+.006*sin(a*2)) for a in np.linspace(0, 2*pi, 13)], .0215, .010, 3) for k in (0, 1)]; e.meche([(-.030, -.088, 1.43), (-.042, -.138, 1.36), (-.046, -.150, 1.27), (-.050, -.150, 1.18)], [.024, .023, .022, .024], .01, 6, plat=(1, .5)); peau(e, 'jaunev', N_(4600, 900), 1)
    for q in S2:
        manche9(q, ep, 'ton', .830, .036, 1.24, bord='jaunev'); b_ = 0 if q < 0 else 1; G.objet('main%d' % b_); h = Glaise((q*ep-.06, -.08, .66), (q*ep+.06, .06, .86), P_(.0034, .0050)); h.ell((q*ep, -.004, .755), (.026, .040, .062), .01); h.cone((q*(ep-.006), -.034, .775), (q*(ep-.014), -.056, .735), .015, .013, .012); h.cone((q*ep, 0, .85), (q*ep, 0, .80), .027, .026, .02)
        with os_('avant%d' % b_): peau(h, 'jaunev', N_(1600, 480), 1)
    jambes9('ton2', .084, 1.0, fin=.062, bas=.13, zh=.93); G.objet('jambes')
    for q in S2:
        x = q*.084; f = Glaise((x-.08, -.21, -.004), (x+.08, .11, .24), P_(.0044, .0066)); f.cone((x, .012, .20), (x, .012, .06), .062, .056, .02); f.cone((x, .010, .060), (q*.094, -.095, .042), .046, .042, .03); f.ell((q*.095, -.110, .038), (.044, .055, .036), .02); f.D = np.maximum(f.D, .003-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % (0 if q < 0 else 1)): peau(f, 'soulier', N_(2200, 620), 1); lisr([(x+.066*cos(a), .012+.066*sin(a), .200) for a in np.linspace(0, 2*pi, F_(25, 13))], .0110, 'blancv', 6, 1)
    G.objet('buste'); cheveux(v, 'court')
    def bonnet():
        c = Glaise((-.16, -.16, -.02), (.16, .17, .24), P_(.0032, .0048)); c.ell((0, .012, .040), (.1010, .1180, .1040), .01); c.ell((0, .016, .130), (.040, .044, .030), .05); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D+.0016*np.sin(np.arctan2(Y-.012, X)*34), .052-Z).astype('f4'); peau(c, 'ton2', N_(6000, 1100), 1); lisr([(.1015*cos(a), .012+.1185*sin(a), .060) for a in np.linspace(0, 2*pi, F_(41, 21))], .0155, 'jaunev', F_(9, 6), 1); [boule(.024*sin(i*2.4)*sqrt_(i/22), .016+.024*cos(i*2.4)*sqrt_(i/22), .186+.016*cos(i*1.3)*(1-i/26), .0150, 'jaunev', nu=7, nv=5) for i in range(F_(22, 10))]
    _teteobj(v, bonnet); return os_de(v, ep)
def _nageur9(femme, ch):   # à la piscine : la peau, le maillot
    _mats9('#1a3aa8', '#1a3aa8', '#4a2e1c'); v = visage(dict(F9, joue=1.06, nez=.92, sourire=1.4, arc=1.2) if femme else dict(F9, zc=1.590, m=1.10, menton=1.24, joue=.96, nez=1.06, nezl=1.1, sourire=1.4, homme=True, cils=False, sourcil=1.4, arc=.7)); ep = .168 if femme else .190; cou(v); b = tronc9('peau', femme, ep, .96 if femme else 1.06, zbas=.86, hanche=.96, pli=.25)
    for q in S2:
        bras9(q, ep, 'peau', 1.30, .74, None, 'peau', not femme); main_(q, ep)
    G.objet('buste'); X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); d = Glaise(b.mn, b.mn+(b.n-1)*b.pas, b.pas); zh = np.where(Y < 0, 1.255+.16*np.clip(np.abs(X)-.035, 0, .05)/.05*(np.abs(X) < .095), 1.16+.24*np.clip(np.abs(X)-.030, 0, .05)/.05*(np.abs(X) < .095)) if femme else .985+0*X; d.D = np.maximum(np.maximum(b.D-.0042, Z-zh), .84-Z).astype('f4')
    with os_('buste', wT): peau(d, 'ton', N_(6000, 1600), 1)
    jambes9('peau', .076, .86, pli=False, zh=.95, bas=.09, fin=.026); G.objet('jambes'); g = Glaise((-.24, -.20, .74), (.24, .20, 1.0), P_(.0048, .0070)); g.ell((0, .010, .915), (.146, .108, .088), .01); g.ell((0, .058, .868), (.110, .062, .066), .04); X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); g.D = np.maximum(g.D-.002, .815+.42*np.clip(np.abs(X)-.045, 0, .2)*(.9 if femme else .35)-Z).astype('f4')
    with os_('bassin'): peau(g, 'ton', N_(3000, 800), 1)
    pied9(.076, 'escarpin', 'peau'); G.objet('buste'); (tires9(v, ((0, 1, .10),), 'rougev', False) if femme else _ras_court9(v)); return os_de(v, ep)
def _ras_court9(v): cheveux(v, 'court')
def nageur9(): return _nageur9(False, 'court')
def nageuse9(): return _nageur9(True, 'queue')
def judoka9():   # le petit judoka : le kimono blanc croisé, la ceinture de couleur, les pieds nus
    _mats9('#f6f4ee', '#f0c83a', '#5a3820', kimono=('#f6f4ee', .92, 0, 1, 3)); v = visage(dict(ENF9, cils=False, sourcil=1.1)); ep = .166; cou(v); b = tronc9('peau', False, ep, .96, zbas=1.0, pli=.2); G.objet('buste'); veste9(b, 'kimono', 1.0, lambda z: .002+.30*max(0, z-1.24), .0140); pan9('kimono', 1.05, .80, .146, .176, amp=.004)
    with os_('buste', wT):
        for q in S2: nappe([[surf(b, (q*(.060*t**1.0)-q*.040*(1-t))+u*.017, 1.03+.385*t, .0155+(.004 if q > 0 else 0)+.004*(1-u*u)) for u in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, F_(15, 8))], 'blancv', double=True, vers=(0, -1, 0))
        _ceint(b, 1.045, .034, 'ton2', .021, None); boule(*surf(b, 0, 1.045, .032), .017, 'ton2', (1.2, .7, .9), 10, 7); [nappe([[(q*(.012+.040*t)+w*.015, -.128-.020*sin(t*2)-.012*t, 1.040-.190*t) for w in (-1, 0, 1)] for t in np.linspace(0, 1, 6)], 'ton2', double=True) for q in S2]
    for q in S2: manche9(q, ep, 'kimono', .880, .046, 1.28); main_(q, ep)
    jambes9('kimono', .082, .95, fin=.074, bas=.13, zh=.92); jambenue9('peau', .082, .20, .8); pied9(.082, 'escarpin', 'peau'); G.objet('buste'); cheveux(v, 'folle'); return os_de(v, ep)

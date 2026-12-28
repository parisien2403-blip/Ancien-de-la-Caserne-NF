# La Dame aux coquelicots, dans l'appartement hanté (escalier C) : une adulte inventée pour le jeu, longue et maigre, la vieille chemise de nuit de coton blanc, tachée, où montent de grands coquelicots sombres, les cheveux roux sombre, mouillés, jusqu'à la taille, les yeux d'ambre cerclés de rouge, pieds nus. Lu par gens.py
def _fard_h(p):   # le teint : les orbites creusées et violettes, les veines, les tempes, les joues creuses
    gs = lambda c, r: np.exp(-(((p-c)/r)**2).sum(1))[:, None]; T = np.ones((len(p), 3))
    for q in S2:
        T *= 1-.93*gs((q*.0335, -.088, .004), A_((.0290, .034, .0230)))*A_([.72, .98, .82]); T *= 1-.34*gs((q*.030, -.092, -.0145), A_((.017, .02, .008)))*A_([.5, 1, .8]); T *= 1-.62*gs((q*.050, -.056, -.042), A_((.013, .03, .024)))*A_([.8, 1, .9]); T *= 1-.25*gs((q*.066, -.05, .040), .022)
    T *= 1-.5*gs((0, -.095, -.0640), A_((.030, .02, .0085)))*A_([.6, 1, .8])
    x, y, z = p.T; T *= 1-(.20*sm(.5+.5*np.sin(x*75+2*np.sin(z*60))*np.sin(z*62+y*50)))[:, None]*A_([1., .9, .7]); T *= 1-(.45*sm((-.070-z)/.05))[:, None]*A_([.8, .9, .9]); return T   # la peau marbrée, le bas du visage dans l'ombre
def _cheveux_h(v):   # les cheveux mouillés : deux rideaux devant le visage, une fente au milieu, jusqu'à la taille
    with dans_tete(v):
        c = Glaise((-.17, -.175, -.62), (.17, .20, .19), P_(.0034, .0052)); O = A_((0, .018, .030)); Ra = A_((.0835, .0995, .1000)); c.ell(tuple(O), tuple(Ra), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True)
        ln = .088-(Y+.078)*.85-1.3*np.clip(np.abs(X)-.034, 0, 1)*(Y < -.02); c.D = np.maximum(c.D, (ln-Z)*.7).astype('f4'); Rk = np.random.default_rng(31); n = F_(300, 130)
        for k in range(n):   # chaque mèche part de la raie, suit le crâne, puis tombe droit, collée par l'eau
            q = 1 if k % 2 else -1; t = (k+.5)/n; a = (.52 if q > 0 else .24)+(2.50 if q > 0 else 2.78)*t**1.05+Rk.uniform(-.05, .05); av = max(0, 1-t*3.0); f = Rk.uniform(-1, 1); L = Rk.uniform(.30, .58); e0 = Rk.uniform(-.001, .003); y0 = -.066+.150*t
            su = lambda ph, e=0.: A_((q*(Ra[0]+e0+e)*sin(a)*sin(ph), O[1]-(Ra[1]+e0+e)*(cos(a)*sin(ph))+y0*.55*(1-sin(ph))*(1 if ph < 1.5 else 0), O[2]+(Ra[2]+e0+e)*cos(ph)))
            bas = lambda e, z, da=0.: A_((q*(Ra[0]+e)*sin(a+da), O[1]-(Ra[1]+e)*cos(a+da), z)); r = Rk.uniform(.0026, .0058)*(1-.45*av)
            P = [su(p, .024*av**.5*sm((p-.7)/.6)) for p in (.06, .35, .65, .95, 1.25, 1.52)]+[bas(.004+.029*av**.5, -.050, .06*f), bas(.004+.026*av**.5, -.115, .10*f), bas(-.004+.012*av, -.115-L*.4, .14*f), bas(-.012, -.115-L*.75, .10*f), bas(-.018-.01*t, -.115-L, .12*f)]
            c.meche(P, [r*.7, r, r, r, r, r, r, r*.95, r*.85, r*.6, .0008], .0014, 16)
        def th(V): p = loc(V, v['TM'], v['TT']); a = np.arctan2(p[:, 1]-.02, p[:, 0]); return (1+.35*np.sin(a*37+p[:, 2]*18)*np.sin(a*17+p[:, 2]*11+1)+.35*sm((p[:, 2]-.07)/.05))[:, None]*np.ones(3)
        with os_('tete', lambda V: (IO['plume'], sm((1.53-V[:, 2])/.14)), th): peau(c, 'cheveu', N_(26000, 6500), 1)
def _pied_h(lx):   # les pieds nus, sales
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; f = Glaise((q*lx-.06, -.20, -.004), (q*lx+.06, .10, .16), P_(.0034, .0055)); f.cone((q*lx, .012, .15), (q*lx, .014, .07), .0255, .027, .01); f.ell((q*lx, .036, .030), (.026, .036, .030), .02); f.cone((q*lx, .012, .058), (q*(lx+.008), -.085, .024), .026, .021, .03); f.ell((q*(lx+.008), -.092, .018), (.036, .040, .017), .02)
        for k in range(5): x = q*(lx-.022+.0125*k); r = .0098 if k == 0 else .0068-.0005*k; f.cone((x, -.112, .013), (x+q*.002, -.142+.0065*k+(.004 if k == 0 else 0), .010), r, r*.92, .004)
        f.D = np.maximum(f.D, .003-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % b_, None, lambda V: 1-(.55*sm((.030-V[:, 2])/.03))[:, None]*A_([.7, .85, 1])): peau(f, 'peau', N_(3000, 800), 1)
def jupe_h(m, z0, z1, r0, r1, teint):   # la longue chemise : le tour serré pour que les fleurs s'y dessinent
    n, k = F_(190, 84), F_(130, 56); As = np.linspace(0, 2*pi, n+1)
    def f(a, t): w = .013*(.45+1.0*t)*(sin(a*8+.6)+.35*sin(a*17+1.2))+.004*sin(a*3+t*5); r = r0+(r1-r0)*t**.85; return ((r+w)*cos(a), (r*(.80+.14*t)+w)*sin(a)+.010*t, z0+(z1-z0)*t+.010*sin(a*5)*t)
    def poids(V): s = V[:, 0] >= 0; o = np.where(s, IO['cuisse1'], IO['cuisse0']); return (o, sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.62)
    with os_('buste', poids, lambda V: np.minimum(teint(V)*1.75, 1.3)): nappe([[f(a, t) for a in As] for t in np.linspace(0, 1, k)], m, double=True, L=9)
def hantee():
    _mats9('#d9d3c2', '#d9d3c2', '#c9c2ae', peau=('#8b8e80', .50, 0, 0, 1), levre=('#57484a', .4, 0, 0, 1), iris0=('#8e1206', .12, 0, 0, 5), iris1=('#e8780c', .10, 0, 0, 5), iris2=('#ffd23a', .10, 0, 0, 5), dent=('#a89a6c', .4, 0, 0, 0), blanc=('#a8743c', .22, 0, 0, 0), sourcil=('#2a2224', .7, 0, 0, 0), cheveu=('#26100a', .42, 0, 0, 2), ong=('#3a3430', .4, 0, 0, 0))
    v = visage(dict(F9, sc=1.10, m=.94, menton=1.02, joue=.72, nez=1.02, nezl=.88, levre=.50, bouche=1.16, sourire=-.35, oeil=1.16, ouv=.62, sourcil=.18, arc=.5, cils=False, trait=.35, ouverte=.8, fossette=.4, arcade=.8, homme=False, oreilles=False, fard=_fard_h)); ep = .150; cou(v); _R = np.random.default_rng(5); FL_ = [(_R.uniform(-pi, pi), z, _R.uniform(.026, .044)*(1.25-.35*z)) for z in (.36, .46, .58, .70, .84, 1.0, 1.16, 1.30) for _ in range(int(10-5.2*z))]
    def fane(V):   # le coton jauni, l'ourlet noir de crasse, les coquelicots (cinq pétales, le cœur noir) et leurs tiges
        T = (.62-.16*sm(.5+.5*np.sin(V[:, 0]*31+3*np.sin(V[:, 2]*9))*np.sin(V[:, 2]*23+V[:, 1]*17))-.38*sm((.62-V[:, 2])/.34))[:, None]*A_([1, .97, .90])**1.; a = np.arctan2(V[:, 1]+.02, V[:, 0]); R0 = np.hypot(V[:, 0], V[:, 1]+.02)
        for b_, z, r_ in FL_:
            du = np.arctan2(np.sin(a-b_), np.cos(a-b_))*R0; dz = V[:, 2]-z; q = np.hypot(du, dz); t = np.arctan2(dz, du); k = sm((r_*(.78+.24*np.cos(5*t+b_*3))-q)/.006); T = T*(1-k[:, None])+k[:, None]*A_([.52, .045, .05])*(.55+.6*np.clip(q/r_, 0, 1))[:, None]; k = sm((r_*.30-q)/.004)[:, None]; T = T*(1-k)+k*A_([.05, .04, .05]); k = (sm((.0035-np.abs(du-.010*np.sin(dz*40)))/.003)*(dz < -r_*.6)*(dz > -r_-.075))[:, None]; T = T*(1-k)+k*A_([.10, .15, .08])
        return T
    b = tronch('ton', False, ep, .74, zbas=1.0, teint=fane, n=(12000, 2600)); G.objet('buste'); boutons9(b, (1.30, 1.35), 'blancv')
    jupe_h('ton', 1.285, .20, .128, .215, fane); G.objet('buste')
    for q in S2: manche9(q, ep, 'ton', .850, .026, .70, fane); main_(q, ep)
    jambenue9('peau', .066, .72, .84); _pied_h(.066); _cheveux_h(v); return os_de(v, ep, plume=(0, .010, 1.545))

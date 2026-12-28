# La Dame aux coquelicots, dans l'appartement hanté (escalier C) : une adulte inventée pour le jeu, longue et osseuse, la vieille chemise de nuit de coton où montent de grands coquelicots, une tresse rousse à moitié défaite sur l'épaule, des coquelicots fanés pris dans les cheveux, les yeux d'ambre cerclés de rouge, pieds nus. Lu par gens.py
#   Les fleurs du tissu, la trame, les taches, les veines, les pores et le fil des cheveux sont dessinés au pixel par la matière (public/hante.js, « peauDame »)
_RH = np.random.default_rng(31); _HT, _HS = A_([0, -.008, 1.586]), 1.03; _HM = np.eye(3)*_HS
_hl = lambda V: loc(V, _HM, _HT); _hw = lambda p: _HT+_HS*A_(p)
def _tete_h():
    G.objet('tete'); ec, ye, ze, re_ = .0315, -.0665, .000, .0140; bo = .0250; zm = lambda x: -.0665-.0035*(np.abs(x)/bo)**2; wh, hu, hl = .0156, .0058, .0046
    with G.at(0, _HT[1], _HT[2], sc=_HS):
        g = Glaise((-.100, -.130, -.150), (.100, .122, .130), P_(.00135, .0027)); g.ell((0, .014, .034), (.0745, .0930, .0820), .01); g.ell((0, -.018, -.034), (.0590, .0620, .0760), .040); g.ell((0, -.040, .046), (.0560, .0480, .0420), .03)
        for q in S2:
            g.cone((q*.0440, .006, -.046), (q*.0385, -.010, -.070), .0095, .0092, .024); g.cone((q*.0385, -.010, -.070), (q*.0085, -.0640, -.1040), .0088, .0092, .026)   # la mâchoire, anguleuse
            g.meche([(q*.0500, -.030, -.0130), (q*.0440, -.0520, -.0190), (q*.0340, -.0660, -.0260)], [.0040, .0058, .0056], .026)   # les pommettes
        g.ell((0, -.0700, -.1040), (.0105, .0095, .0090), .022)
        for q in S2:
            g.ell((q*.0640, -.0620, -.0560), (.0110, .0200, .0210), .034, True); g.ell((q*.0860, -.0440, .0060), (.0200, .0300, .0420), .030, True)   # les joues creuses, les tempes
            g.meche([(q*.0090, -.0820, .0190), (q*.0300, -.0815, .0245), (q*.0520, -.0610, .0180)], [.0022, .0028, .0020], .016); g.ell((q*.0310, -.0965, .0000), (.0165, .0150, .0125), .016, True)   # l'arcade et l'orbite
        g.cone((0, -.0800, .0160), (0, -.1010, -.0290), .0052, .0062, .011); g.ell((0, -.0925, -.0060), (.0052, .0070, .0110), .008); g.ell((0, -.1050, -.0335), (.0072, .0074, .0066), .007); g.ell((0, -.0960, -.0390), (.0032, .0080, .0040), .005)
        for q in S2: g.ell((q*.0098, -.0950, -.0360), (.0050, .0080, .0056), .006); g.ell((q*.0050, -.1010, -.0420), (.0027, .0046, .0036), .003, True); g.meche([(q*.0165, -.0900, -.0300), (q*.0170, -.0860, -.0400)], [.0010, .0014], .004, 4, True)
        g.ell((0, -.0670, -.0660), (.0260, .0185, .0200), .022); sf = lambda x, z, e=0.: tuple(surf(g, x, z, e))
        g.meche([sf(0, -.0460, .0010), sf(0, -.0560, .0008)], [.0014, .0020], .007, 4, True)
        for q in S2: g.ell((q*ec, ye, ze), (re_+.0021,)*3, .010); g.meche([sf(q*.0145, -.0100, .0004), sf(q*.0270, -.0180, .0006), sf(q*.0440, -.0140, .0004)], [.0007, .0016, .0006], .004, 6, True)
        X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); am = lambda X, q: np.clip(1-((X-q*ec)/wh)**2, 0, 1); inc = lambda X, q: .0022*q*(X-q*ec)/wh
        for q in S2: k = np.maximum(np.maximum(Z-ze-hu*am(X, q)**.60-inc(X, q), ze-hl*am(X, q)**.72+inc(X, q)-Z), np.maximum(np.abs(X-q*ec)-wh, Y-ye)); g.D = np.maximum(g.D, -k*.9).astype('f4')
        for q in S2: g.meche([sf(q*(ec-.0165), .0050, .0004), sf(q*ec, .0125, .0004), sf(q*(ec+.0170), .0070, .0004)], [.0004, .0010, .0004], .0028, 6, True)
        # la bouche entrouverte : une fente sèche, les lèvres minces et gercées
        xs_ = np.linspace(-bo-.008, bo+.008, 33); ys_ = np.convolve(np.pad([surf(g, x, zm(x))[1] for x in xs_], 3, 'edge'), np.ones(7)/7, 'valid'); ym = lambda x: float(np.interp(x, xs_, ys_))
        fl = lambda x: max(0, 1-(abs(x)/(bo*1.02))**2.2); g.meche([(x, ym(x)-.0002, zm(x)+.0050*fl(x)-.0010*math.exp(-(x/.003)**2)) for x in np.linspace(-bo, bo, 11)], [.0004, .0022, .0030, .0022, .0004], .0030, 5); g.meche([(x, ym(x)+.0004, zm(x)-.0062*fl(x)) for x in np.linspace(-bo*.94, bo*.94, 9)], [.0004, .0030, .0038, .0030, .0004], .0035, 5); g.meche([sf(-.012, -.0830, .0006), sf(0, -.0850, .0006), sf(.012, -.0830, .0006)], [.0006, .0022, .0006], .006, 5, True)
        g.ell((0, -.0610, -.0670), (bo*.92, .0260, .0070), .003, True); g.meche([(x, ym(x)+.0010, zm(x)) for x in np.linspace(-bo, bo, 11)], [.0004, .0020, .0030, .0020, .0004], .0016, 6, True); g.meche([(x, ym(x)+.0080, zm(x)-.0005) for x in np.linspace(-bo*.85, bo*.85, 7)], [.002, .0042, .0048, .0042, .002], .003, 5, True)
        for q in S2:   # les sillons, les rides fines
            g.meche([sf(q*.0165, -.0330, .0004), sf(q*.0270, -.0470, .0004), sf(q*.0310, -.0680, .0004), sf(q*.0290, -.0840, .0004)], [.0003, .0009, .0008, .0003], .0060, 6, True); g.meche([sf(q*.0040, .0220, .0004), sf(q*.0055, .0370, .0004)], [.0010, .0004], .003, 4, True); [g.meche([sf(q*.0520, .003-.005*k, .0003), sf(q*.0600, .008-.010*k, .0003)], [.0008, .0002], .002, 4, True) for k in range(3)]; g.ell((q*.0760, .012, -.008), (.0070, .0160, .0240), .008); g.ell((q*.0815, .006, -.004), (.0042, .0100, .0160), .004, True)
        for k in range(2): g.meche([sf(x, .036+.011*k+.002*math.cos(x*70+k), .0003) for x in np.linspace(-.032, .032, 7)], [.0001, .00025, .0003, .00025, .0001], .004, 6, True)
        g.D = (g.D+.00014*np.sin(X*620+3*np.sin(Z*210))*np.sin(Z*540+2*np.sin(Y*260))).astype('f4')
        def wm(V): p = _hl(V); x = np.abs(p[:, 0]); dz = zm(np.minimum(x, bo))-p[:, 2]; co = np.sqrt(np.clip(1-(x/(bo*1.06))**2, 0, 1)); la = 1-sm((x-bo-.002)/.030); return IO['machoire'], sm(dz/.006+.35)*sm((-p[:, 1]-.012)/.045)*(co*.92+(la-co*.92)*sm((dz-.002)/.036))
        def ts(V):   # le teint : l'orbite brûlée de violet, la joue creusée, les lèvres bleuies
            p = _hl(V); gs = lambda c, r: np.exp(-(((p-c)/r)**2).sum(1))[:, None]; T = np.ones((len(p), 3))
            for q in S2: T *= 1-.80*gs((q*.0325, -.080, .0005), A_((.0215, .030, .0165)))*A_([.62, .95, .72]); T *= 1-.42*gs((q*.0290, -.082, -.0170), A_((.018, .02, .0070)))*A_([.45, 1, .60]); T *= 1-.50*gs((q*.0500, -.052, -.0540), A_((.014, .03, .021)))*A_([.8, 1, .85]); T *= 1-.35*gs((q*.074, -.034, .030), .020)
            T *= 1-.62*gs((0, -.092, -.0675), A_((.0235, .020, .0068)))*A_([.50, .95, .62]); T *= 1-.30*gs((0, -.103, -.034), .012)*A_([.3, 1, .9]); return T
        with os_('tete', wm, ts): peau(g, 'peau', N_(46000, 9000), 1)
        with os_('tete'): nappe([[(x, -.046-.026*(1-(x/.030)**2)*q, -.0665+.024*(q-.5)) for x in np.linspace(-.026, .026, 9)] for q in (0, .5, 1)], 'bouche', double=True); [boule(.0205*sin(k*.23)*1.05, -.0600-.0215*cos(k*.23)+.0008*(k % 3), zm(0)+.0030-.0006*(k % 2), .0052, 'dent', (.52, .42, .95), 9, 7, .7) for k in range(-4, 5)]
        with os_('machoire'): [boule(.0185*sin(k*.23)*1.05, -.0590-.0205*cos(k*.23)+.0009*(k*7 % 3), zm(0)-.0072+.0005*(k*5 % 3), .0044, 'dent', (.52, .45, .9), 8, 6, .7) for k in range(-4, 5)]
        for q in S2:
            c_ = (q*ec, ye, ze); oeil(q, c_, re_); paupieres(q, c_, re_, .56, 'peau', 'sourcil', 1.035, False, .1)
            with os_('tete'):
                lisr([(q*ec+wh*.96*u, float(surf(g, q*ec+wh*.96*u, ze-hl*max(0, 1-u*u)**.72-.0008+.0022*q*u)[1])+.0012, ze-hl*max(0, 1-u*u)**.72-.0002+.0022*q*u) for u in np.linspace(-.97, .97, 9)], .00085, 'rougeo', 5, 3)   # le bord de la paupière, à vif
                Rs = np.random.default_rng(11)
                for k in range(N_(70, 26)): t = Rs.random(); f = lambda t, o: surf(g, q*(.0140+.0400*t), .0195+.0060*sin(pi*(t*.80+.08))-.0060*t*t+o, .0003); o_ = Rs.uniform(-1, 1)*.0022*(1-.5*t); lisr([f(t, o_), f(min(1.05, t+.06), o_*.7+.0008), f(min(1.1, t+.12), o_*.3)], [.00032, .00026, .00008], 'sourcil', 3, 1)
                for k in range(N_(15, 0)): u = -.85+1.7*k/14; p = A_(surf(g, q*ec+wh*u, ze+hu*max(0, 1-u*u)**.6+.0012+.0022*q*u, .0002)); lisr([p, p+A_((u*.0025, -.0040, -.0012)), p+A_((u*.0045, -.0070, .0018))], [.00034, .00024, .00006], 'sourcil', 3, 2)
    return dict(ec=ec, ye=ye, ze=ze, g=g)
# ——— le corps
_tx = lambda z: np.interp(z, [.90, 1.05, 1.18, 1.28, 1.36, 1.40], [.112, .098, .110, .118, .112, .070]); _ty = lambda z: np.interp(z, [.90, 1.05, 1.18, 1.24, 1.30, 1.40], [.092, .080, .098, .104, .088, .056])
def _torse_h(ep):   # le cou aux tendons saillants, les clavicules, puis l'empiècement de la chemise échancré par-dessus
    G.objet('buste'); g = Glaise((-.17, -.13, 1.27), (.17, .13, 1.56), P_(.0026, .0046)); g.cone((0, .016, 1.40), (0, .008, 1.56), .0400, .0410, .02); g.ell((0, .006, 1.34), (.112, .070, .062), .03); g.cone((-.105, .010, 1.366), (.105, .010, 1.366), .028, .028, .035)
    for q in S2: g.meche([(q*.0420, .010, 1.545), (q*.0300, -.022, 1.470), (q*.0080, -.046, 1.402)], [.0070, .0076, .0058], .008); g.meche([(q*.0090, -.052, 1.396), (q*.050, -.050, 1.402), (q*.100, -.018, 1.408), (q*.130, .004, 1.394)], [.0060, .0064, .0066, .0060], .008); g.ell((q*.058, -.036, 1.424), (.036, .020, .014), .014, True)
    g.ell((0, -.054, 1.418), (.0080, .0100, .0095), .009, True); g.ell((0, -.036, 1.478), (.0085, .0110, .0120), .010)
    for k in range(4): g.meche([(-.030, -.060, 1.372-.020*k), (0, -.070, 1.366-.020*k), (.030, -.060, 1.372-.020*k)], [.001, .0018, .001], .006, 5)
    with os_('buste', lambda V: (IO['tete'], sm((V[:, 2]-1.43)/.085))): peau(g, 'peau', N_(12000, 2600), 1)
    b = Glaise((-.24, -.17, 1.13), (.24, .16, 1.45), P_(.0026, .0048)); b.ell((0, .002, 1.24), (.116, .084, .150), .01); b.cone((-.112, .010, 1.366), (.112, .010, 1.366), .0355, .0355, .05); b.ell((0, -.010, 1.330), (.100, .072, .060), .03)
    for q in S2: b.ell((q*(ep-.004), .005, 1.338), (.0440, .0450, .0560), .025); b.ell((q*.047, -.056, 1.232), (.044, .034, .048), .035)
    X, Y, Z = np.meshgrid(*b.ax, indexing='ij', sparse=True); th = np.arctan2(Y, X); b.D = b.D+.0024*np.sin(X*230)*sm((1.350-Z)/.02)*sm((-Y-.01)/.02)*sm((Z-1.24)/.03)+.0020*np.sin(X*62+Z*95+2*np.sin(Y*50))*sm((np.abs(X)-.06)/.05)+.0011*np.sin(Z*210+X*60)*sm((np.abs(X)-.05)/.04)
    kc = np.sqrt((X/.078)**2+((Y-.002)/.074)**2+((Z-1.440)/.072)**2); b.D = np.maximum(b.D, (1-kc)*.060); b.D = np.maximum(b.D, 1.15-Z).astype('f4')
    with os_('buste'):
        peau(b, 'ton', N_(20000, 4200), 1); As = np.linspace(0, 2*pi, F_(121, 60))
        def col(a, e, dz):   # le volant froncé du col, au bord de l'échancrure
            for _ in range(1): x, y = .070*cos(a), .002+.066*sin(a)
            z = 1.440-.072*math.sqrt(max(0, 1-(x/.078)**2-((y-.002)/.074)**2))-.002; w = 1+(e+.0035*sin(a*31)*e/.010)/.072; return (x*w, .002+(y-.002)*w-.004*(sin(a) < 0), z+dz+.0020*sin(a*31+1)*e/.010)
        nappe([[col(a, e, dz) for a in As] for e, dz in ((-.003, .000), (.004, .0050), (.011, .0055), (.018, .0010))], 'lin2h', double=True, L=9); lisr([col(a, .002, .0050) for a in As[::2]], .0016, 'rubanh', 5, 1)
        for k in range(3): p = surf(b, 0, 1.335-.026*k, .0008); boule(*p, .0046, 'nacre', (1, .45, 1), 10, 6)
        q0 = surf(b, .004, 1.352, .003); [lisr([q0, q0+A_((s*.012, -.005, .004)), q0+A_((s*.019, -.004, -.006)), q0+A_((s*.008, -.003, -.004)), q0], .0014, 'rubanh', 5, 4) for s in S2]; [lisr([q0, q0+A_((s*.006, -.003, -.020)), q0+A_((s*.011, -.004, -.052+.01*s))], [.0015, .0016, .0008], 'rubanh', 5, 4) for s in S2]
    return b
def _chemise_h():   # la jupe, froncée sous la poitrine par un volant, le coton lourd d'eau, l'ourlet déchiré
    n, k = N_(300, 110), N_(100, 40); As = np.linspace(0, 2*pi, n+1); dt = np.abs(np.interp(As, np.linspace(0, 2*pi, 61), np.r_[_RH.random(60), 0]))**3; dt[-1] = dt[0]
    def pli(a, t): b = a+.22*sin(3*a+1)+.09*sin(7*a+2)+.12*t*sin(5*a+3*t); return abs(sin(b*6.5))**.75*2-1+.40*(abs(sin(b*11+1.3))**.8*2-1)
    def f(i, t):
        a = As[i]; rx = float(np.interp(t, [0, .10, .28, .60, 1], [.122, .129, .124, .152, .196])); ry = float(np.interp(t, [0, .06, .26, .60, 1], [.094, .108, .104, .124, .162])); w = (.0022+.026*t**1.15)*pli(a, t)+.0035*sin(a*64)*math.exp(-t/.045)+.0016*sin(t*46+6*sin(a*2+1)+a*3)*(1-t)
        zh = .165+.020*sin(3*a)+.060*dt[i]; z = 1.272-(1.272-zh)*t; return ((rx+w)*cos(a), (ry+w)*sin(a)+.004+.010*t, z)
    def poids(V): s = V[:, 0] >= 0; o = np.where(s, IO['cuisse1'], IO['cuisse0']); return (o, sm((.86-V[:, 2])/.45)*sm(np.abs(V[:, 0])/.12)*.62)
    crasse = lambda V: (1-.45*sm((.42-V[:, 2])/.26))[:, None]*A_([1, 1, 1])
    with os_('buste', poids, crasse): nappe([[f(i, t) for i in range(n+1)] for t in np.linspace(0, 1, k)], 'ton', vers='dehors', L=9)
    with os_('buste'):   # le volant de dentelle sur la couture
        def v(a, t): w = .004*t*sin(a*46)+.0015*sin(a*90); r = .010*sin(pi*min(1, t*.8))+w+.003; return ((.1245+r)*cos(a), (.0985+r)*sin(a)+.004, 1.290-.034*t-.0030*abs(sin(a*46))*(t > .9))
        nappe([[v(a, t) for a in np.linspace(0, 2*pi, F_(300, 110))] for t in np.linspace(0, 1, F_(6, 4))], 'lin2h', double=True, L=9); lisr([v(a, .04) for a in np.linspace(0, 2*pi, F_(100, 50))], .0022, 'rubanh', 5, 1)
def _bras_h(q, ep):   # la manche longue et molle, qui poche au poignet ; la main osseuse, les doigts trop longs
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_); n, k = N_(64, 30), N_(74, 30); wc = lambda V, b_=b_: (IO['avant%d' % b_], sm((1.075-V[:, 2])/.062)); As = np.linspace(0, 2*pi, n+1); zs = np.linspace(1.375, .842, k)
    def f(a, z):
        r = float(np.interp(z, [.842, .850, .875, .93, 1.04, 1.12, 1.25, 1.34, 1.375], [.0245, .0255, .0410, .0450, .0385, .0380, .0385, .0350, .020])); po = math.exp(-((z-.90)/.05)**2); co = math.exp(-((z-1.045)/.06)**2)
        w = (.0016+.0040*po+.0036*co)*(abs(sin(z*(62+25*co)+1.6*sin(a+q)+.7*sin(a*3+z*30)))**.8*2-1)+.0022*(abs(sin(a*4+z*14+q))**.8*2-1)*(1-.5*po)+.0024*sin(a*23)*math.exp(-((z-.862)/.012)**2); return (sx+(r+w)*cos(a), .003+(r+w)*sin(a)+.004*po, z-.010*po*max(0, sin(a+1)))
    with os_('bras%d' % b_, wc):
        nappe([[f(a, z) for a in As] for z in zs], 'ton2', vers='dehors', L=9); nappe([[(sx+(r+.0024*sin(a*17)*t)*cos(a), .003+(r+.0024*sin(a*17)*t)*sin(a), z) for a in As] for t, r, z in ((0, .0245, .846), (.6, .0290, .834), (1, .0335, .820))], 'lin2h', double=True, L=9); lisr([(sx+.0262*cos(a), .003+.0262*sin(a), .846) for a in As[::3]], .0017, 'rubanh', 5, 1)
    G.objet('main%d' % b_); h = Glaise((sx-.062, -.072, .520), (sx+.062, .062, .880), P_(.0018, .0034)); h.cone((sx, 0, .875), (sx, -.002, .795), .0170, .0150, .01); h.ell((sx+q*.002, -.002, .752), (.0115, .0320, .0420), .014); h.ell((sx-q*.008, -.022, .762), (.0105, .0130, .0250), .010); h.ell((sx+q*.013, .014, .822), (.0055, .0060, .0070), .008)
    D_ = [(-.0265, .098, .0066), (-.0092, .112, .0068), (.0085, .104, .0065), (.0245, .082, .0057)]; ON = []
    for i, (y, l, r) in enumerate(D_):
        p = [A_((sx+q*.004, y*.90, .722)), A_((sx+q*.006, y*1.16, .722-l*.44)), A_((sx-q*.004, y*1.24, .722-l*.76)), A_((sx-q*.018, y*1.22, .722-l*1.0))]; [h.cone(p[j], p[j+1], r*(1-.10*j), r*(.90-.10*j), .0030) for j in range(3)]; [h.ell(p[j], (r*1.26-.0004*j,)*3, .003) for j in (0, 1, 2)]; h.cone((sx+q*.0085, y*.55, .795), tuple(p[0]+A_((q*.004, 0, 0))), .0022, .0030, .005); ON.append((p[3], p[3]-p[2], r))
    P_t = [A_((sx-q*.004, -.028, .770)), A_((sx-q*.012, -.050, .732)), A_((sx-q*.018, -.058, .690))]; h.cone(P_t[0], P_t[1], .0098, .0076, .007); h.cone(P_t[1], P_t[2], .0074, .0058, .006); ON.append((P_t[2], P_t[2]-P_t[1], .0062))
    with os_('avant%d' % b_, None, lambda V: 1-(.62*sm((.690-V[:, 2])/.080))[:, None]*A_([.80, .95, .85])): peau(h, 'peau', N_(15000, 3000), 1)
    with os_('avant%d' % b_):
        for p, d, r in ON: d = d/np.linalg.norm(d); o = A_((q*.0030, 0, 0)); lisr([p-d*.007+o*1.5, p+d*.002+o*1.35, p+d*.011+o*.4], [r*.42, r*.52, r*.16], 'ong', 7, 3)
def _pied_h(lx):   # les pieds nus, maigres, sales
    G.objet('jambes')
    for q in S2:
        b_ = 0 if q < 0 else 1; f = Glaise((q*lx-.06, -.20, -.004), (q*lx+.06, .10, .16), P_(.0028, .0050)); f.cone((q*lx, .012, .15), (q*lx, .014, .07), .0235, .024, .01); f.ell((q*lx, .036, .030), (.024, .034, .030), .02); f.cone((q*lx, .012, .058), (q*(lx+.008), -.085, .022), .023, .018, .03); f.ell((q*(lx+.008), -.092, .017), (.034, .040, .015), .018); [f.ell((q*(lx+s*.022), .014, .080), (.007, .009, .010), .008) for s in S2]
        for k in range(5): x = q*(lx-.022+.0125*k); r = .0092 if k == 0 else .0062-.0004*k; e = A_((x+q*.002, -.146+.0065*k+(.004 if k == 0 else 0), .009)); f.cone((x, -.112, .013), tuple(e), r, r*.90, .003); f.cone((q*(lx+.004*(k-2)), -.030, .046), (x, -.104, .022), .0020, .0030, .006)
        f.D = np.maximum(f.D, .003-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % b_, None, lambda V: 1-(.60*sm((.045-V[:, 2])/.045))[:, None]*A_([.7, .85, 1])): peau(f, 'peau', N_(7000, 1500), 1)
# ——— les cheveux : une calotte, puis des centaines de mèches ; la raie de côté, la tresse sur l'épaule gauche, le reste dans le dos
_CO, _CR = A_([0, .010, .030]), A_([.0800, .0975, .0930])
def _hors(p, e):   # hors du buste et des épaules (repère du monde)
    x, y, z = p; h = float(np.interp(z, [1.20, 1.36, 1.41, 1.46], [1, 1, .72, 0]))
    if h > 0:
        a, b = .128+.040*h*(z > 1.30)+e, .098+e; k = math.hypot(x/a, (y-.004)/b)
        if k < 1 and k > 1e-4: y = .004+(y-.004)/k*1.0 if abs(y-.004) > .02 else .004+math.copysign(b*math.sqrt(max(0, 1-(x/a)**2)), y-.004+1e-6); y = y*h+p[1]*(1-h)
    return A_([x, y, z])
_wH = lambda V: (IO['plume'], sm((1.545-V[:, 2])/.16))
def _fil_h(V): return (.80+.40*np.clip(.5+.5*np.sin(V[:, 0]*260+V[:, 1]*190+np.sin(V[:, 2]*16)*2), 0, 1))[:, None]*A_([1, .97, .94])
def _cheveux_h():
    G.objet('tete'); S = lambda a, ph, e=0.: _hw(_CO+(_CR+e)*A_([sin(ph)*sin(a), -sin(ph)*cos(a), cos(ph)])); xr = .020
    fr = lambda a: float(np.interp(abs(a), [0, .55, .95, 1.30, 1.75, 2.3, pi], [1.06, 1.12, 1.28, 1.52, 1.92, 2.15, 2.25]))   # la ligne des cheveux (l'angle depuis le sommet)
    with os_('tete', None, _fil_h): nappe([[S(a, max(.001, (fr(a)-.06+.035*sin(a*7+1.1)*sin(a*4))*t), .0010+.0016*sin(pi*t)) for a in np.linspace(-pi, pi, F_(81, 41))] for t in np.linspace(0, 1, F_(22, 12))], 'cheveu2', double=True, L=9)
    n = N_(470, 170); K = N_(15, 9)
    with os_('tete', _wH, _fil_h):
        for i in range(n):   # chaque mèche : elle naît à la raie, se couche sur le crâne, passe derrière l'oreille ou devant, puis pend
            q = 1 if i % 2 else -1; u = ((i//2)+.5)/(n/2); a = q*(.34+2.75*u**.92)+_RH.normal()*.05; f0 = fr(a); e = _RH.uniform(.0005, .0060); av = max(0, 1-abs(a)/1.15); P = []; y0 = -.062+.135*u; pa = _hw(_CO+A_([_CR[0]*math.sin(.25), 0, 0])*0+A_([xr*(1-u*.6), y0*.9, 0]))
            top = _CO+A_([xr*(1-u*.6), y0*.92, _CR[2]*math.sqrt(max(0, 1-(xr/_CR[0])**2-(y0*.92/_CR[1])**2))]); pt_ = _hw(top+A_([0, 0, e*.6])); P.append(pt_); ab = a+q*av*.95; ph1 = f0*(.80+.20*_RH.random())
            for t in (.30, .55, .78, 1.0): d = S(a+(ab-a)*t**1.6, ph1*(.25+.75*t), e+.0045*sin(pi*t)); P.append(pt_*(1-t)**1.6+d*(1-(1-t)**1.6))
            P = [_HT+(p-_HT)*max(1, 1/max(1e-6, math.sqrt((((_hl(p[None])[0]-_CO)/(_CR+e))**2).sum()))) for p in P]
            if q > 0 and abs(ab) > 1.0 and u < .62 and _RH.random() < .72: ab_ = 1; Q = [A_([.086, -.004, 1.545]), A_([.082, -.034, 1.490]), A_([.072, -.058, 1.452])]; j = _RH.normal(size=3)*.0050; P += [p+j*(1-.35*k) for k, p in enumerate(Q)]; R0 = _RH.uniform(.0022, .0036); r = [R0*.6, R0, R0, R0, R0, R0, R0*.9, R0*.7]   # prise dans la tresse
            else:
                l = _RH.uniform(.36, .66)*(1 if abs(ab) > 1.3 else .72); p = P[-1].copy(); dos = 1 if abs(ab) > 1.25 else -1; w1, w2 = _RH.uniform(0, 6, 2); vx = _RH.normal()*.10+.05*np.sign(p[0]); M_n = N_(9, 6)
                for k in range(1, M_n+1): s = l*k/M_n; x = p[0]*(1+.12*s)+vx*s*.6+.0045*sin(s*19+w1); y = p[1]+(dos*.030*sm(s/.12) if dos > 0 else -.012*sm(s/.15))+.0045*sin(s*17+w2); P.append(_hors(A_([x, y, p[2]-s]), .012+e*1.6+.006*_RH.random()))
                R0 = _RH.uniform(.0014, .0042); r = [R0*.6, R0, R0, R0*.9, R0*.7, R0*.45, .0003]
            lisr(P, r, 'cheveu' if i % 3 else 'cheveu2', 4, 2 if not LEG else 1)
        for i in range(N_(260, 50)):   # le duvet de la lisière
            a = _RH.uniform(-1.35, 1.35); f0 = fr(a)-.09+.035*sin(a*7+1.1)*sin(a*4); q = 1 if a > 0 else -1; l = _RH.uniform(.10, .26); lisr([S(a, f0, .002), S(a+q*l*.7, f0+l*.45, .0042), S(a+q*l*1.6, f0+l*.60, .003)], [.0007, .0006, .0001], 'cheveu', 3, 2)
        for i in range(N_(150, 34)):   # les fils échappés, mouillés, dont quelques-uns sur le front et la joue
            a = _RH.uniform(-pi, pi) if i % 4 else _RH.uniform(-.9, .9); f0 = fr(a); p = [S(a*.6, f0*.35, .004), S(a*.9, f0*.8, .006), S(a, f0*1.02, .006)]; l = _RH.uniform(.05, .13) if abs(a) < 1 else _RH.uniform(.2, .6); z0 = p[-1]
            if abs(a) < 1: s_ = 1 if a > 0 else -1; p += [_hw(A_([s_*(.044+.020*abs(a)), -.074+.022*abs(a), .016])), _hw(A_([s_*(.056+.010*abs(a)), -.058, -.030])), _hw(A_([s_*(.054+.008*abs(a)), -.054, -.060-l*.4]))]
            else: p += [_hors(z0+A_([_RH.normal()*.02, .02*np.sign(z0[1])+_RH.normal()*.01, -l*t]), .020) for t in (.35, .7, 1)]
            lisr(p, [.0005, .0006, .0005, .0002], 'cheveu', 3, 3)
        # la tresse : trois brins, qui se défont vers le bas
        C = courbe([(.074, -.054, 1.458), (.076, -.094, 1.400), (.070, -.122, 1.320), (.064, -.136, 1.220), (.058, -.132, 1.120), (.060, -.128, 1.030), (.056, -.128, .950)], N_(16, 8)); m = len(C); T = np.linspace(0, 1, m); gr = .0145*(1-.40*T)
        for b in range(3):
            fz = 2*pi*b/3; wv = T*2*pi*5.6; B = C+np.stack([gr*1.05*np.sin(wv+fz), -gr*.62*np.cos(2*(wv+fz)), 0*T], 1)
            for j in range(N_(9, 4)): d = _RH.normal(size=3)*A_([.0032, .0030, .001]); fr_ = (1+1.4*sm((T-.72)/.28))[:, None]; lisr(B[::2]+d*fr_[::2], [.0030, .0042, .0040, .0034, .0024, .0008], 'cheveu' if j % 2 else 'cheveu2', 5, 1)
        c = C[int(m*.80)]; [lisr([c+A_([.0135*cos(a), .0110*sin(a), .0035*(k-1)+.001*sin(a)]) for a in np.linspace(0, 2*pi, 14)], .0019, 'rubanh', 5, 1) for k in range(3)]; [lisr([c+A_([0, -.010, 0]), c+A_([s*.014, -.016, -.020]), c+A_([s*.018, -.012, -.055-.01*s])], [.0022, .0024, .0012], 'rubanh', 5, 5) for s in S2]
        for k in range(N_(26, 10)): d = _RH.normal(size=3)*A_([.010, .008, 0]); e_ = C[-1]; lisr([C[int(m*.86)]+d*.4, e_+d, e_+d*1.7+A_([0, 0, -.05-.05*_RH.random()])], [.0020, .0018, .0003], 'cheveu', 4, 4)
        # les coquelicots fanés
    Fl = [((-1.05, .92), .021), ((-1.50, 1.05), .025), ((-1.85, .86), .019), ((-1.25, .62), .017), ((1.55, 1.18), .022), ((1.95, 1.02), .018), ((2.75, 1.15), .023), ((-2.55, 1.2), .021)]
    with os_('tete'):
        for i, ((a, ph), r) in enumerate(Fl): p = S(a, ph, .013); d = p-_hw(_CO); _coqueli(p, d, r, i); t = S(a+.25, ph+.35, .010); lisr([p-d/np.linalg.norm(d)*.004, t, S(a+.32, ph+.62, .008)], [.0011, .0012, .0008], 'tigeh', 5, 5)
    with os_('tete', _wH): [_coqueli(C[int(m*k)]+A_([s*.010, -.016, 0]), A_([s*.5, -1, .1]), r, 9+i) for i, (k, s, r) in enumerate(((.18, -1, .018), (.42, 1, .021), (.63, -1, .016)))]
def _coqueli(p, d, r, i):   # quatre pétales froissés, le cœur noir, les étamines
    R = np.random.default_rng(50+i); d = A_(d)/np.linalg.norm(d); u = np.cross(d, [0, 0, 1.]); u /= np.linalg.norm(u)+1e-9; w = np.cross(d, u); a0 = R.uniform(0, 6)
    for k in range(4):
        ou = R.uniform(.15, .75)+(.18 if k % 2 else 0); c = a0+k*pi/2; dr = R.uniform(.8, 1.12); f = lambda s, t: (lambda b, l: p+(u*cos(b)+w*sin(b))*l*cos(ou*t**.6)+d*(l*sin(ou*t**.6)*.9+.0016*(k % 2)+.0022*t*sin(s*9+k*2+i)+.0014*t*sin(s*17+i)-.10*r*t**4))(c+s*.98*min(1, t*2.2+.2), r*dr*t*(1-.16*s*s))
        nappe([[f(s, t) for s in np.linspace(-1, 1, F_(15, 8))] for t in np.linspace(.04, 1, F_(8, 4))], 'petale' if k % 2 else 'petale2', double=True, L=9)
    q = p+d*r*.16; boule(*q, r*.20, 'coeurh', nu=10, nv=7)
    for k in range(F_(16, 0)): b = k*2.4; e = (u*cos(b)+w*sin(b)); lisr([q+e*r*.14, q+e*r*.34+d*r*.20], [.0003, .0005], 'coeurh', 3, 1)
def hantee():
    _mats9('#8296a6', '#8296a6', '#7b8f9f', peau=('#a3a18e', .46, 0, 0, 1), iris0=('#0c0406', .12, 0, 0, 5), iris1=('#b0100c', .10, 0, 0, 5), iris2=('#e23a1c', .10, 0, 0, 5), dent=('#8f7f52', .3, 0, 0, 0), blanc=('#b08a4c', .16, 0, 0, 0), sourcil=('#241410', .7, 0, 0, 0), cheveu=('#5a2213', .40, 0, 0, 2), cheveu2=('#3a140c', .42, 0, 0, 2), ong=('#2c241e', .3, 0, 0, 0), rougeo=('#8a2018', .2, 0, 0, 0), lin2h=('#a9b2b0', .85, 0, 1, 0), rubanh=('#4a1012', .5, 0, 1, 0), nacre=('#d8d0c0', .2, 0, 0, 0), petale=('#8e1010', .55, 0, 0, 0), petale2=('#6a0a0c', .55, 0, 0, 0), coeurh=('#0c090a', .7, 0, 0, 0), tigeh=('#3a3a1a', .8, 0, 0, 0))
    v = _tete_h(); ep = .148; _torse_h(ep); _chemise_h()
    for q in S2: _bras_h(q, ep)
    jambenue9('peau', .066, .72, .80); _pied_h(.066); _cheveux_h(); O = lambda q: tuple(_hw((q*v['ec'], v['ye'], v['ze'])))
    return dict(os=dict(bassin=(0, 0, .86), buste=(0, 0, .97), tete=(0, .006, 1.475), machoire=tuple(_hw((0, -.004, -.034))), bras0=(-ep, 0, 1.350), avant0=(-ep, .002, 1.045), bras1=(ep, 0, 1.350), avant1=(ep, .002, 1.045), cuisse0=(-.066, 0, .86), tibia0=(-.066, 0, .445), cuisse1=(.066, 0, .86), tibia1=(.066, 0, .445), oeil0=O(-1), oeil1=O(1), paup0=O(-1), paup1=O(1), plume=(0, .010, 1.545), cape=(0, .12, 1.34)), taille=1.74)

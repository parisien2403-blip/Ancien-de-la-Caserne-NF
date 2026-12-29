# Le peuple de Paris en 1990 : vingt-huit passants de plus, chacun son âge, son origine, son corps, sa coiffure et sa tenue (lu par gens.py après habits.py). Teintes : 1 peau, 2 cheveux, 3 le haut, 4 le bas
def _raies(n, c, l=.5):  # les rayures en travers
    return lambda V: 1+(sm((np.sin(V[:, 2]*2*pi*n)-l)/.12))[:, None]*(A_(c)-1)
def _carreaux(c, n=17):  # la chemise à carreaux
    def f(V): a = np.arctan2(V[:, 1], V[:, 0])*.14; k = (sm((np.sin(a*2*pi*n)-.35)/.1)+sm((np.sin(V[:, 2]*2*pi*n)-.35)/.1))/2; return 1+k[:, None]*(A_(c)-1)
    return f
def _motifs(c, c2, n=11):  # le wax, l'imprimé à grands motifs
    def f(V):
        a = np.arctan2(V[:, 1], V[:, 0])*.17*n*1.6; w = V[:, 2]*n; i, j = np.floor(a+.5*(np.floor(w) % 2)), np.floor(w); x = a+.5*(np.floor(w) % 2)-i-.5; y = w-j-.5; d = np.hypot(x, y); k = sm((.38-d)/.04); k2 = sm((.20-d)/.04)+sm((.05-np.abs(d-.45))/.03); return 1+k[:, None]*(A_(c)-1)+(np.clip(k2, 0, 1)*.9)[:, None]*(A_(c2)-A_(c))*k[:, None]
    return f
def _maille(V): return (1+.10*np.sin(V[:, 2]*420)*np.sin(np.arctan2(V[:, 1], V[:, 0])*70))[:, None]*np.ones(3)
def tresses_(v, l=.20, n=46, perles=None):  # les petites tresses, la raie au milieu
    with dans_tete(v):
        with os_('tete', lambda V: (IO['buste'], .55*sm((1.49-V[:, 2])/.14))):
            c = Glaise((-.12, -.13, -.10), (.12, .15, .16), P_(.0030, .0044)); c.ell((0, .016, .030), (.0830, .0990, .1000), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.074-(Y+.075)*.80-Z)*.8).astype('f4'); _peau(c, _nuance('cheveu', 'd', .7), N_(2600, 800), 2); R = np.random.default_rng(GR_ % 777)
            for k in range(n if not FOU else 14):
                q = 1 if k % 2 else -1; y0 = -.066+.150*(k/n); a1 = q*(1.05+(pi-1.15)*(k/n)); t0 = A_((q*.004, y0, .030+.101*math.sqrt(max(.05, 1-((y0-.016)/.099)**2)))); d = lambda a, e, z: A_(((.085+e)*sin(a), .018-(.101+e)*cos(a), z)); L = l*R.uniform(.85, 1.1); P = [t0, A_((q*.050, y0*.95, .098)), d(a1, .004, .045), d(a1, .009, -.02), d(a1+.05*q, .010+.004*R.normal(), -.06-L*.4), d(a1+.08*q, .006, -.07-L)]
                tw = lambda s: .0052*(1+.18*abs(sin(s*60))); C = courbe([tuple(p) for p in P], F_(6, 3) if not FOU else 2); tube([tuple(p) for p in C], .0050 if not FOU else .011, 'cheveu', F_(6, 4)); boule(*C[-1], .0066, perles or 'cheveu', nu=6, nv=4)
def voile_(v, m='ton', pend=True):  # le foulard noué, qui laisse voir le visage
    with dans_tete(v):
        c = Glaise((-.17, -.17, -.22), (.17, .19, .19), P_(.0032, .0048)); c.ell((0, .018, .030), (.0940, .1110, .1090), .01); c.cone((0, .010, -.02), (0, .006, -.125), .088, .074, .05); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); a = np.arctan2(Y-.01, X); vis = ((np.abs(X)/.0665)**2.3+(np.abs(Z+.020)/.098)**2.3)**(1/2.3)-1; c.D = np.maximum(c.D+.0022*np.sin(a*9+Z*40)*sm((-.0-Z)/.1)+.0012*np.sin(Z*90+a*3), np.where(Y < .010, -vis*.055, -1.)); c.D = np.maximum(c.D, -.150-Z).astype('f4')
        with os_('tete', lambda V: (IO['buste'], .8*sm((1.50-V[:, 2])/.06))): _peau(c, m, N_(9000, 2000), 1)
def turban_(v, m='ton'):  # le turban, ses bandes croisées
    with dans_tete(v):
        with os_('tete'):
            c = Glaise((-.15, -.15, -.03), (.15, .17, .20), P_(.0034, .0050)); c.ell((0, .016, .074), (.100, .118, .082), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, .040-.10*np.clip(Y+.03, 0, .1)*-0-Z).astype('f4'); peau(c, m, N_(2400, 800), 1)
            for q in S2: [lisr([((.0985+.004*k*0)*cos(a), .014+.117*sin(a), .058+.012*k+q*cos(a)*(.030+.004*k)+.012*max(0, -sin(a))*k*.8) for a in np.linspace(-pi, pi, F_(29, 15))], .0135, m, 6, 2) for k in range(4)]
def bonnet_(v, m='ton2'):
    def b(): c = Glaise((-.14, -.14, 0), (.14, .16, .18), P_(.0030, .0046)); c.ell((0, .012, .036), (.0985, .1155, .1080), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D+.0013*np.sin(np.arctan2(Y-.012, X)*40), .040-Z).astype('f4'); peau(c, m, N_(5000, 1100), 1); [lisr([((.0990+.001*k)*cos(a), .012+(.1165+.001*k)*sin(a), .048+.011*k) for a in np.linspace(0, 2*pi, F_(41, 21))], .0085, m, 6, 1) for k in (0, 1)]
    _teteobj(v, b)
def beret_(v, m='noirv'):
    def b(): c = Glaise((-.17, -.17, .02), (.17, .19, .18), P_(.0032, .0048)); c.ell((.012, .010, .098), (.128, .138, .032), .01); c.ell((0, .010, .070), (.096, .113, .026), .02); boule(.012, .010, .134, .005, m, (1, 1, 1.6), 6, 4); peau(c, m, N_(3600, 900), 1)
    _teteobj(v, b)
def feutre_(v, m='noirv', m2='noir2', bord=.050):
    def b():
        c = Glaise((-.13, -.15, .02), (.13, .17, .20), P_(.0030, .0046)); c.ell((0, .010, .090), (.0960, .1130, .074), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(np.maximum(c.D, .046-Z), .012*np.exp(-(X/.022)**2)*sm((Z-.12)/.02)+Z-.158).astype('f4'); peau(c, m, N_(3200, 900), 1); lisr([(.0975*cos(a), .010+.1145*sin(a), .060) for a in np.linspace(0, 2*pi, F_(37, 19))], .0085, m2, 6, 1)
        nappe([[((.094+bord*t)*cos(a), .010+(.111+bord*t)*sin(a), .050+.016*t*cos(a)**2-.006*t*max(0, -sin(a))) for a in np.linspace(0, 2*pi, F_(41, 21))] for t in np.linspace(0, 1, 5)], m, double=True, vers=(0, 0, 1))
    _teteobj(v, b)
def casque_audio(v):  # le baladeur : l'arceau et les mousses orange
    def b(): lisr([(.0900*cos(a), .004, .030+.1090*sin(a)) for a in np.linspace(-.10, pi+.10, F_(25, 13))], .0022, 'acier', 5, 1); [boule(q*.0925, .004, .006, .021, 'mousse9', (.45, 1, 1), 12, 8) for q in S2]
    _teteobj(v, b)
def bretelles_(b, m='rougev'):
    with os_('buste', wT):
        for q in S2: nappe([[surf(b, q*(.062+.012*(1-t))+u*.011, 1.03+.39*t, .0040 if not LEG else .0105) for u in (-1, 0, 1)] for t in np.linspace(0, 1, F_(17, 11))], m, double=True, vers=(0, -1, 0))
def echarpe_(m='ton2'):
    with os_('buste'):
        e = Glaise((-.13, -.18, 1.14), (.13, .12, 1.51), P_(.0045, .0066)); [Glaise0.meche(e, [(.064*cos(a+k), .006+.062*sin(a+k)-.006*k, 1.452-.022*k+.006*sin(a*2)) for a in np.linspace(0, 2*pi, 13)], .0190, .010, 3) for k in (0, 1)]; Glaise0.meche(e, [(.026, -.080, 1.43), (.036, -.126, 1.36), (.040, -.146, 1.27), (.044, -.148, 1.17)], [.022, .021, .020, .022], .01, 6, plat=(1, .5)); X, Y, Z = np.meshgrid(*e.ax, indexing='ij', sparse=True); e.D = (e.D+.0012*np.sin(Z*300)).astype('f4'); _peau(e, m, N_(5200, 1100), 1)
def _bas(o, b, ep):
    g = o.get('bas', 'jean'); lx = .076 if o['f'] else .083; w = 1.; pi_ = o.get('pied', ('basket', 'basket'))
    if g == 'jean': jambes9('ton2', lx, w, denim, fin=.052, zh=o.get('zh', 1.035))
    elif g == 'large': jambes9('ton2', lx, w*1.04, fin=.066, zh=o.get('zh', 1.035))
    elif g == 'pant': jambes9('ton2', lx, w, fin=.057, zh=o.get('zh', 1.035))
    elif g == 'serre': jambes9('ton2', .074, .88, fin=.038, bas=.10, pli=False, zh=o.get('zh', 1.035))
    elif g == 'pattes': jambes9('ton2', lx, w, fin=.078, zh=o.get('zh', 1.035))
    elif g == 'short': short9('ton2', lx, .60); jambenue9('peau', lx, .66, .98 if o['f'] else 1.06)
    elif g == 'jupe': jupe('ton2', o.get('zh', 1.035), .56, .126, .156, 3, None, None, amp=.0018); jambenue9(o.get('jambe', 'collant'), .070, .74, .97)
    elif g == 'plis': jupe('ton2', o.get('zh', 1.035), .42, .128, .205, 20, None, None, amp=.006); jambenue9(o.get('jambe', 'collant'), .072, .62, 1.0)
    elif g == 'mini': jupe('ton2', o.get('zh', 1.030), .70, .126, .160, 5, None, None, amp=.003); jambenue9('collant', .070, .86, .95)
    elif g == 'longue': jupe('ton2', o.get('zh', 1.035), .13, .128, .225, 9, None, None, amp=.010); jambenue9(o.get('jambe', 'peau'), .072, .40, .95)
    pied9(.070 if g in ('jupe', 'mini') else .072 if g in ('plis', 'longue') else .074 if g == 'serre' else lx, *pi_, *(('collant',) if pi_[0] == 'escarpin' and g not in ('longue', 'short') else ()))
    if o.get('ceint') and g in ('jean', 'large', 'pant', 'pattes'): ceinture9(b, 1.022, 'cuirb')
def _div(f, haut, c3, c4, ch, chair, tete, coif, bas='jean', pied=('basket', 'basket'), motif=None, extra=None, corps=None, ventre=0., pau=0., zc=1.17, mats={}, **k):
    _mats9(c3, c4, ch, **dict(dict(peau=(chair, .55, 0, 0, 1), mousse9=('#e8702a', .9, 0, 1, 0), wax2=('#e8c030', .8, 0, 1, 0), monture=('#4a3a2c', .35, 0, 0, 0)), **mats)); o = dict(f=f, bas=bas, pied=pied, **k)
    v = visage({**F9, **({} if f else dict(zc=1.590, m=1.09, menton=1.20, homme=True, cils=False, sourcil=1.4, arc=.65, ouv=.60, oeil=1.04)), **({'corps': corps} if corps else {}), **tete}); ep = .170 if f else .188; cou(v); gr = .98 if f else 1.05
    def T(m, zb=.95, te=None, **q): o['zh'] = zb+.022 if zb < .97 else 1.035; b = tronc9(m, f, ep, gr, ventre, zbas=zb, hanche=1.10 if zb < .97 else 1., teint=te, pau=pau, n=(26000, 3600) if motif else (9000, 2300), **q); G.objet('buste'); return b
    L = lambda m, te=None, z1=.822, fin=.030, large=1., bord=None: [(manche9(q, ep, m, z1, fin, large, te, pau, bord), main_(q, ep)) for q in S2]
    C = lambda m, te=None, bord=None: [(bras9(q, ep, m, zc, 1.05, te, bord, not f), main_(q, ep)) for q in S2]
    if haut == 'tee': b = T('ton', .94, motif); encol9(b, 'ton'); C('ton', motif)
    elif haut == 'marcel': b = T('ton', .94, motif); encol9(b, 'ton'); zc = 1.235; C('ton', motif)
    elif haut == 'pull': b = T('ton', .93, motif or _maille); encol9(b, 'ton', .0075); L('ton', motif or _maille, large=1.10)
    elif haut == 'roule':
        b = T('ton', .93, motif or _maille); L('ton', motif or _maille, large=1.06)
        with os_('buste'): [lisr([((.0625-.001*k)*cos(a), .009+(.0600-.001*k)*sin(a), 1.450+.013*k) for a in np.linspace(0, 2*pi, F_(33, 17))], .0092, 'ton', 6, 1) for k in range(3)]
    elif haut in ('chemise', 'chemisette', 'retrousse'):
        b = T('ton', .93 if k.get('dehors') else 1.0, motif); col9('ton', True); patte9(b, 'ton', 1.02, 1.40); boutons9(b, (1.06, 1.14, 1.22, 1.30, 1.37), 'blancv')
        if haut == 'chemise': L('ton', motif)
        elif haut == 'chemisette': C('ton', motif)
        else: [(manche9(q, ep, 'ton', 1.02, .040, 1.10, motif), main_(q, ep), _avant(q, ep)) for q in S2]
    elif haut in ('blouson', 'cuir', 'parka', 'gilet', 'cardigan', 'costume', 'tailleur', 'treillis'):
        col = haut in ('costume', 'gilet', 'cardigan') and not k.get('tee'); b = T(k.get('dessous', 'blancv'), .95); zb = dict(blouson=.99, cuir=.98, parka=.80, gilet=.965, cardigan=.90, costume=.86, tailleur=.93, treillis=.88)[haut]; w = (lambda z: .004+.24*max(0, z-1.16)-.12*max(0, z-1.33)) if haut in ('costume', 'tailleur') else (lambda z: .030+.05*max(0, z-1.2))
        if zb < .95: b = T(False, zb-.02, None, te_=0) if False else tronc9('ton', f, ep, gr, ventre, zbas=zb-.02, hanche=1.06, te=False, pau=pau)
        G.objet('buste'); veste9(b, 'ton', zb, w, .0125 if haut == 'parka' else .0100, (1.16, .046) if haut in ('costume', 'tailleur') else None, motif)
        if col: col9(k.get('dessous', 'blancv'), not k.get('cravate'))
        else: encol9(b, k.get('dessous', 'blancv')); haut in ('blouson', 'cuir', 'parka', 'treillis') and col9('ton', True)
        if k.get('cravate'): cravate9(b, k['cravate'])
        if haut in ('costume', 'tailleur'): boutons9(b, (1.13, 1.05), 'noir2' if haut == 'costume' else 'laiton', .010, .0130, .0070)
        if haut in ('cuir', 'blouson', 'parka'):
            with os_('buste', wT): [lisr([surf(b, q*(w(z)+.002), z, .0125) for z in np.linspace(zb+.01, 1.40, 9)], .0022, 'acier', 5, 2) for q in S2]
        if haut in ('treillis', 'parka', 'blouson'):
            with os_('buste', wT): [nappe([[surf(b, q*.082+u*.030, 1.300-w_*.066, .0150) for u in np.linspace(-1, 1, 5)] for w_ in (0, .5, 1)], 'ton', double=True, vers=(0, -1, 0)) for q in S2]
        if haut == 'gilet': [(manche9(q, ep, k.get('dessous', 'blancv')), main_(q, ep)) for q in S2]
        else: L('ton', motif, large=1.16 if haut in ('parka', 'blouson', 'cuir') else 1.06)
    elif haut in ('robe', 'boubou', 'tunique', 'sari'):
        b = T('ton', 1.0, motif)
        if haut == 'robe': encol9(b, 'ton', .004); C('ton', motif); pan9('ton', 1.045, k.get('zr', .50), .124*CORPS['gros'], k.get('r1', .235), teint=motif, amp=.010)
        elif haut == 'boubou':
            pan9('ton', 1.09, .14, .150*CORPS['gros'], .250, teint=motif, amp=.012); [(manche9(q, ep, 'ton', .90, .058, 1.45, motif, pau), bras_nu_(q, ep)) for q in S2]
            with os_('buste', wT): nappe([[surf(b, x*(.030+.012*t), 1.24+.19*t, .0040) for x in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 8)], 'wax2', double=True, vers=(0, -1, 0))
        elif haut == 'tunique': pan9('ton', 1.06, .60, .138*CORPS['gros'], .185, teint=motif, amp=.006); L('ton', motif, large=1.05); encol9(b, 'wax2', .004)
        else:   # le sari : le corsage court, la jupe drapée, le pan sur l'épaule
            C('ton2'); pan9('ton', 1.05, .10, .134*CORPS['gros'], .185, teint=motif, amp=.007)
            with os_('buste', wT): nappe([[surf(b, -.10+.215*t+u*.052, 1.03+.395*t, .0085+.0025*sin(u*9)) for u in np.linspace(-1, 1, F_(13, 7))] for t in np.linspace(0, 1, F_(17, 9))], 'ton', double=True, vers=(0, -1, 0)); [lisr([surf(b, -.10+.215*t+q*.052, 1.03+.395*t, .0100) for t in np.linspace(0, 1, 10)], .0030, 'wax2', 5, 1) for q in S2]
            with os_('buste'): nappe([[(.115+u*.050, .080+.030*sin(t*2)+.004*sin(u*9), 1.42-.52*t) for u in np.linspace(-1, 1, F_(11, 6))] for t in np.linspace(0, 1, F_(13, 7))], 'ton', double=True, vers=(0, 1, 0))
            bas = o['bas'] = None; pied9(.072, 'escarpin', 'soulier')
    if haut in ('robe', 'boubou', 'tunique'):
        if haut == 'tunique': jambes9('ton2', .078, .96, fin=.046)
        else: jambenue9(k.get('jambe', 'peau'), .072, .62 if haut == 'robe' else .30, 1.0)
        pied9(.074, *pied)
    elif o['bas']: _bas(o, b, ep)
    G.objet('buste'); coif(v); extra and extra(v, b); return os_de(v, ep)
def bras_nu_(q, ep):  # la main et l'avant-bras qui sortent d'une manche large
    b_ = 0 if q < 0 else 1; V, T = _brasnu(q, ep, .96, -1); G.objet('main%d' % b_)
    with os_('avant%d' % b_, None, _tmain(q, ep)): G.add(V, T, 'peau', L=9, ang=180)
_lon = lambda l=.12, fr=False, **k: lambda v: longs9(v, l, fr, **k)
_ml = lambda l=.12, **k: lambda v: cheveuxlongs9(v, l, **k)
_ct = lambda **k: lambda v: court9(v, **k)
_ch = lambda g: lambda v: cheveux(v, g)
_af = lambda L=.03, n=2600: lambda v: frises_(v, L, n, .0042, 2.2, .02, m='cheveu')
def _et(*F): return lambda v, b: [f(v, b) for f in F]
_bo = lambda v, b: boucles_o9(v); _sac = lambda m, c=1: lambda v, b: bandouliere9(b, m, c); _lu = lambda m='monture', **k: lambda v, b: lun9(v, m, **k); _mo = lambda e=1.: lambda v, b: _teteobj(v, lambda: moust9(e)); _ba = lambda v, b: barbe_(v)
SD = ('escarpin', 'soulier'); ML = ('mocassin', 'soulier'); LA = ('lacets', 'soulier')
def gp01(): return _div(True, 'tee', '#f0ead8', '#4a6a98', '#14100e', '#5e3826', dict(org=(1., 0), joue=1.06, sourire=1.6, age=.0), lambda v: tresses_(v, .20, 52, 'jaunev'), motif=_raies(22, (.25, .35, .9)), ceint=True, extra=_et(_bo, _sac('cuirb')), corps=dict(gros=.94, taille=1.02))
def gp02(): return _div(False, 'costume', '#2f3a50', '#2f3a50', '#0e0c0c', '#5a3320', dict(org=(1., 0), menton=1.24, age=.35, sourire=1.1), _ras, 'pant', LA, cravate='jaunev', extra=_et(_lu()), corps=dict(gros=1.04, taille=1.05))
def gp03(): return _div(True, 'boubou', '#c8541e', '#c8541e', '#14100e', '#54321f', dict(org=(1., 0), joue=1.22, age=.45, sourire=1.4), lambda v: turban_(v, 'ton'), None, ('escarpin', 'cuirb'), motif=_motifs((.25, .9, 2.6), (2.2, 3.6, 1.2)), extra=_bo, corps=dict(gros=1.20, taille=.99))
def gp04(): return _div(False, 'tunique', '#e9e4d6', '#e9e4d6', '#d8d4cc', '#b88a62', dict(org=(.15, .1), age=.95, nez=1.12), lambda v: turban_(v, 'orange9'), 'pant', ('mocassin', 'cuirb'), extra=_et(_ba), corps=dict(gros=1.06, taille=1.03), mats=dict(orange9=('#d8621e', .85, 0, 1, 0)))
def gp05(): return _div(True, 'sari', '#b01e4e', '#2a7a5a', '#17110f', '#a87650', dict(org=(.15, .15), joue=1.04, arc=1.3, sourire=1.2), lambda v: (cheveux(v, 'chignon'), boucles_o9(v)), motif=lambda V: 1+(sm((.022-np.abs(V[:, 2]-.135))/.004))[:, None]*(A_([3.0, 12., 1.2])-1), extra=lambda v, b: _teteobj(v, lambda: boule(0, -.1045, .036, .0040, 'rougev', (1, .4, 1), 8, 5)), corps=dict(gros=1.02, taille=.95))
def gp06(): return _div(False, 'blouson', '#8a2030', '#3f5a86', '#120f10', '#e0b088', dict(org=(0, 1.), menton=1.10, age=.0, sourire=1.3), _ct(gonfle=.006, vers=.8), 'jean', extra=lambda v, b: casque_audio(v), corps=dict(gros=.95, taille=.99), ceint=True, tee=True)
def gp07(): return _div(True, 'tailleur', '#2a2a30', '#2a2a30', '#120f10', '#ecc4a0', dict(org=(0, 1.), joue=1.05, age=.15, levre=1.1), lambda v: cheveux(v, 'carre'), 'jupe', SD, extra=_et(_bo, _sac('noirv')), corps=dict(gros=.92, taille=.95))
def gp08(): return _div(True, 'cardigan', '#4a6a5a', '#4a4a56', '#9a9690', '#e2b790', dict(org=(0, 1.), age=.95, joue=1.05), perm9, 'pant', ('mocassin', 'noirv'), extra=_et(_lu()), corps=dict(gros=1.0, taille=.93))
def gp09(): return _div(False, 'chemise', '#d8d2c0', '#5a5048', '#1c1614', '#c08a62', dict(org=(.25, 0), nez=1.15, age=.5, sourire=1.2), _ct(rec=.012), 'pant', LA, motif=_raies(60, (.72, .80, .95), .2), dehors=True, extra=_et(_mo(1.2)), corps=dict(gros=1.10, taille=.98), ventre=.5)
def gp10(): return _div(True, 'parka', '#7a6a50', '#4a3a5a', '#2a1c14', '#cf9d74', dict(org=(.2, 0), age=.55, joue=1.15, sourire=1.2), lambda v: voile_(v, 'voile9'), 'longue', ('mocassin', 'soulier'), extra=_et(_sac('noirv')), corps=dict(gros=1.14, taille=.95), mats=dict(voile9=('#7a4a8a', .85, 0, 1, 0)), dessous='voile9')
def gp11(): return _div(False, 'cuir', '#1c1c20', '#2c3c5c', '#c8a050', '#f0c8a6', dict(menton=1.25, age=.0, nez=1.02), lambda v: folle9(v, .05), 'serre', ('lacets', 'noir2'), tee=True, dessous='rougev', extra=_et(lambda v, b: boucles_o9(v, 'acier', .006)), corps=dict(gros=.93, taille=1.05))
def gp12(): return _div(True, 'cuir', '#1c1c20', '#26262c', '#a8202a', '#f2d0b4', dict(nez=.88, levre=1.2, age=.0), lambda v: court9(v, gonfle=.012, epi=.010), 'mini', ('lacets', 'noir2'), tee=True, dessous='blancv', extra=_et(_bo), corps=dict(gros=.92, taille=.99))
def gp13(): return _div(True, 'roule', '#e8dcc0', '#6a3a2a', '#d8b468', '#f4d2b6', dict(nez=.92, joue=.96, age=.1, oeil=1.14), _ml(.20, vol=.004), 'plis', ('mocassin', 'cuirb'), extra=_et(_bo, _sac('cuirb', -1)), corps=dict(gros=.94, taille=1.05))
def gp14(): return _div(False, 'retrousse', '#c8303a', '#4a5f8a', '#8a3a1a', '#f2cdb0', dict(taches=True, menton=1.22, age=.25, sourire=1.5), _ct(gonfle=.004), 'jean', LA, motif=_carreaux((.12, .3, .5)), ceint=True, extra=_ba, corps=dict(gros=1.12, taille=1.04))
def gp15(): return _div(False, 'gilet', '#3a3a40', '#55524c', '#e4e0d8', '#eec2a0', dict(age=.95, nez=1.2, nezl=1.15, joue=1.10), couronne9, 'pant', LA, extra=_et(lambda v, b: beret_(v), _mo(1.3), lambda v, b: echarpe_('rougev')), corps=dict(gros=1.12, taille=.96), ventre=.6, tee=True)
def gp16(): return _div(True, 'robe', '#2f6a8a', '#2f6a8a', '#e6e2da', '#f0cbb0', dict(age=.95, joue=.98), lambda v: cheveux(v, 'chignon'), None, ML, motif=fleurs9, zr=.40, r1=.200, jambe='collant', extra=_et(_bo, _lu(), lambda v, b: collier9(b, 'blancv', 1.385), _sac('cuirb')), corps=dict(gros=1.05, taille=.95))
def gp17(): return _div(False, 'tee', '#f4f1e8', '#6a7a8a', '#0e0c0c', '#6a4028', dict(org=(.9, 0), age=.0, sourire=1.7), _ras, 'large', extra=_et(lambda v, b: _teteobj(v, lambda: casquette9('rougev', 'bleuv', None, True))), corps=dict(gros=1.0, taille=1.05), motif=lambda V: 1+(sm((.055-np.abs(V[:, 2]-1.22))/.004))[:, None]*(A_([.12, .30, .62])-1))
def gp18(): return _div(True, 'pull', '#e8b838', '#26262c', '#0e0c0c', '#7a4a30', dict(org=(.8, 0), joue=1.08, sourire=1.7, age=.0), _af(.050, 1700), 'serre', extra=_bo, corps=dict(gros=1.02, taille=.98))
def gp19(): return _div(False, 'costume', '#8a7a64', '#8a7a64', '#7a7670', '#f0c8a8', dict(age=.6, menton=1.15, nez=1.12), _ct(rec=.020, vers=.6), 'pant', LA, cravate='bleuv', extra=_et(lambda v, b: feutre_(v, 'feutre9'), _lu()), corps=dict(gros=1.16, taille=1.0), ventre=.8, mats=dict(feutre9=('#5a4a3a', .9, 0, 1, 0)))
def gp20(): return _div(False, 'chemisette', '#3f8a9a', '#d8ccb0', '#2a1c14', '#dba47c', dict(age=.3, joue=1.15, sourire=1.7), _ct(rec=.018), 'pant', ('mocassin', 'cuirb'), dehors=True, motif=fleurs9, extra=_et(_lu('monture', teinte='noir2')), corps=dict(gros=1.22, taille=.97), ventre=1.)
def gp21(): return _div(True, 'chemise', '#6a8ab8', '#22222c', '#6a3c20', '#f0c6a4', dict(joue=1.18, sourire=1.4, age=.2), lambda v: tires9(v, ((0, 1, .10),), 'bleuv', False), 'pant', ('mocassin', 'noirv'), dehors=True, extra=_et(_bo), corps=dict(gros=1.22, taille=1.0))
def gp22(): return _div(True, 'tee', '#e86a8a', '#6a8ab8', '#c89048', '#f2ccae', dict(nez=.82, joue=1.10, age=.0, sourire=1.6), lambda v: tires9(v, ((0, 1, .16),), 'jaunev', True), 'short', extra=_et(lambda v, b: cartable9('bleuv', 'jaunev', .115, .150)), corps=dict(gros=.95, taille=.95))
def gp23(): return _div(False, 'treillis', '#5a5a3a', '#3a3a40', '#4a2e1c', '#eabf9a', dict(age=.3, menton=1.1, nez=1.1), _ml(.10, rec=.010), 'jean', ('lacets', 'cuirb'), tee=True, extra=_et(_ba, _sac('cuirb')), corps=dict(gros=.96, taille=1.03))
def gp24(): return _div(True, 'parka', '#c8a878', '#2a2a33', '#3a2418', '#e8bb96', dict(age=.35, arc=1.3, nez=1.0), lambda v: cheveux(v, 'carre'), 'serre', SD, dessous='noirv', extra=_et(_bo, lambda v, b: echarpe_('rougev')), corps=dict(gros=.97, taille=1.03))
def gp25(): return _div(False, 'pull', '#2f5a4a', '#8a7a5c', '#d0a860', '#f2cbac', dict(age=.1, menton=1.18, oeil=1.08), _ct(vers=.9, gonfle=.005), 'pant', ('mocassin', 'cuirb'), motif=_carreaux((2.6, 1.4, .6), 7), extra=_et(_lu()), corps=dict(gros=.94, taille=1.04))
def gp26(): return _div(False, 'marcel', '#2a4a9a', '#2a4a9a', '#120e0e', '#8a5a3a', dict(org=(.5, 0), age=.1, menton=1.25, sourire=1.4), _ras, 'large', extra=_et(_mo(.7)), corps=dict(gros=1.10, taille=1.03, epaule=1.05))
def gp27(): return _div(False, 'retrousse', '#dfe6ec', '#3a4a6a', '#5a5048', '#eec4a2', dict(age=.75, joue=1.12, nez=1.18), couronne9, 'large', LA, extra=_et(lambda v, b: bretelles_(b), _mo(1.4)), corps=dict(gros=1.22, taille=1.01), ventre=1.)
def gp28(): return _div(True, 'costume', '#7a3a6a', '#3a3a44', '#b8482a', '#f4d0b6', dict(taches=True, nez=.94, levre=1.15, age=.1), lambda v: frises_(v, .085, 1500, .0085, 2.0, .60), 'pant', ('mocassin', 'noirv'), dessous='noirv', tee=True, pau=.008, extra=_et(_bo, _sac('noirv')), corps=dict(gros=1.0, taille=1.03))

# ——— (10.655) les enfants de Paris : douze de plus, toujours habillés pour jouer dehors ; visages inventés
def _gk(f, haut, c3, c4, ch, chair, tete, coif, bas='jean', pied='basket', motif=None, bande=None, col='ton', dessin=None, extra=None, mats={}):
    noir = tete.get('org', (0, 0))[0] > .5; _mats9(c3, c4, ch, **dict(dict(peau=(chair, .55, 0, 0, 1), levre=(LV9 if not noir else ('#8a4a40', .5, 0, 0, 1)), monture=('#c03a3a', .35, 0, 0, 0)), **mats)); v = visage(dict(EC9, cils=bool(f), sourcil=.8 if f else 1.1, **{**dict(joue=1.10, sourire=1.3), **tete})); ep = .158; cou(v)
    b = tronc_('ton', ep, .87 if haut == 'tee' else .84, motif or (laine9 if haut == 'pull' else None)); G.objet('buste'); encol9(b, col, .0085 if haut == 'pull' else .0065)
    with os_('buste', wT): [tour9(b, z, h, m) for z, h, m in bande or ()]; dessin and dessin(b)
    if haut == 'pull': bord9('ton', .835, .042, .148, .116, bord_t)
    for q in S2: (manche9(q, ep, 'ton', .832, .031, 1.18, motif or laine9) if haut == 'pull' else bras9(q, ep, 'ton', 1.150, 1.10, motif, col)); main_(q, ep)
    if bas == 'jean': jambes9('ton2', .077, .98, denim, fin=.056, zh=.89, pli=False, fd=.004); pied9(.078, 'basket', pied)
    elif bas == 'pant': jambes9('ton2', .077, 1.0, None, fin=.060, zh=.89, pli=False, fd=.004); pied9(.078, 'basket', pied)
    elif bas == 'short': jambenue9('peau', .079, .66, 1.0); short9('ton2', .079); pied9(.079, 'basket', pied); chaussette9(.079, 'blancv', col if col != 'ton' else 'bleuv')
    else: jupe('ton2', .950, .56, .122, .196, 18, None, None, amp=.007); jambenue9('collant', .074, .74, 1.0); pied9(.074, 'basket', pied)
    G.objet('buste'); coif(v); extra and extra(v, b); return os_de(v, ep)
_disque = lambda m, m2=None: lambda b: (plaque_(b, [(.052*cos(t), 1.190+.052*sin(t)) for t in np.linspace(0, 2*pi, 25)[:-1]], m, .0046, (0, 1.190)), m2 and plaque_(b, etoile_(0, 1.190, .036, 0), m2, .0062))
_eclair = lambda m: lambda b: plaque_(b, [(-.006, 1.250), (.034, 1.250), (.012, 1.200), (.036, 1.200), (-.022, 1.120), (-.004, 1.176), (-.030, 1.176)], m, .0050, (.002, 1.188))
_tir = lambda *Q, m='rougev': lambda v: tires9(v, Q, m)
def gk01(): return _gk(False, 'tee', '#f0c830', '#2a4a82', '#100d0c', '#5e3826', dict(org=(1., 0), sourire=1.6), _ras, 'short', col='blancv', dessin=_disque('bleuv', 'blancv'))
def gk02(): return _gk(True, 'pull', '#e06a9a', '#3a4a7a', '#110e0c', '#6a4028', dict(org=(1., 0), joue=1.14, sourire=1.5), lambda v: frises_(v, .040, 2200, .0042, 2.2, .02, m='cheveu'), 'jean', 'rougev', dessin=_disque('jaunev'))
def gk03(): return _gk(False, 'pull', '#2f7a5a', '#6a5a3a', '#0f0d0d', '#e2b48c', dict(org=(0, .7), joue=1.16), lambda v: bol9(v, .004, .024), 'pant', bande=[(1.20, .016, 'blancv'), (1.15, .016, 'rougev')])
def gk04(): return _gk(True, 'pull', '#d8402a', '#26262c', '#0f0d0d', '#ecc4a0', dict(org=(0, .7), joue=1.12, sourire=1.2), _tir((-1, 1, .15), (1, 1, .15), m='jaunev'), 'jupe', 'noirv', bande=[(z, .006, 'blancv') for z in (1.24, 1.18, 1.12, 1.06, 1.0, .94)], mats=dict(collant=('#26304a', .7, 0, 0, 0)))
def gk05(): return _gk(False, 'tee', '#e8e4da', '#4a648c', '#b84e1c', '#f6d4bc', dict(taches=True, sourire=1.7, nez=.66), lambda v: folle9(v, .035), 'jean', motif=_raies(18, (.25, .55, .35)), col='bleuv')
def gk06(): return _gk(True, 'pull', '#5aa0c8', '#7a4a8a', '#b8501e', '#f6d4bc', dict(taches=True, arc=1.1, sourire=1.4), lambda v: longs9(v, .14, True), 'jean', 'basket', dessin=_eclair('jaunev'))
def gk07(): return _gk(False, 'pull', '#3a5ab0', '#5a5a60', '#e0b860', '#f6d8c0', dict(joue=1.18, sourire=1.2), lambda v: court9(v, gonfle=.008, vers=.7), 'pant', extra=lambda v, b: lun9(v, 'monture'), bande=[(1.16, .030, 'jaunev')])
def gk08(): return _gk(True, 'tee', '#f2efe6', '#c84a6a', '#dcb050', '#f6d8c0', dict(arc=1.15, oeil=1.08, sourire=1.5), _tir((0, 1, .18), m='rougev'), 'jupe', 'rougev', dessin=_disque('bleuv', 'jaunev'), mats=dict(collant=('#f0ece2', .7, 0, 0, 0)))
def gk09(): return _gk(False, 'tee', '#c83a3a', '#3a3a40', '#1a1310', '#b8865c', dict(org=(.2, 0), sourire=1.5, nezl=1.04), lambda v: frises_(v, .030, 1700, .0050, 2.2, .10, m='cheveu'), 'jean', col='blancv', dessin=_eclair('blancv'))
def gk10(): return _gk(True, 'pull', '#e8a030', '#4f74a8', '#1c1410', '#c69068', dict(org=(.2, 0), arc=1.2, sourire=1.3), lambda v: cheveuxlongs9(v, .16), 'jean', 'basket', bande=[(1.14, .022, 'rougev')])
def gk11(): return _gk(False, 'pull', '#8a4a9a', '#4a648c', '#4a2e1c', '#efc8a8', dict(joue=1.26, sourire=1.4), lambda v: cheveux(v, 'folle'), 'jean', 'bleuv', dessin=_disque('blancv', 'rougev'))
def gk12(): return _gk(True, 'pull', '#3a9a8a', '#5a3a4a', '#6a4426', '#f2cdb0', dict(joue=1.10, sourire=1.4, arc=1.05), carre9, 'jupe', 'basket', extra=lambda v, b: lun9(v, 'monture'), bande=[(z, .012, 'jaunev') for z in (1.21, 1.13)], mats=dict(collant=('#c0453a', .7, 0, 0, 0), monture=('#2a6ab0', .35, 0, 0, 0)))
def _autre(fn, ch, chair, coiffe, **o):   # un vêtement déjà sculpté (l'anorak, le kimono), sur un autre enfant : son visage, sa peau, ses cheveux
    G0 = globals(); a, b, m = G0['ENF9'], G0['cheveux'], G0['_mats9']; lv = ('#8a4a40', .5, 0, 0, 1) if o.get('org', (0, 0))[0] > .5 else LV9
    G0['ENF9'] = dict(EC9, **o); G0['_mats9'] = lambda t, t2, c, **k: m(t, t2, ch, **{**k, 'levre': lv, 'peau': (chair, .55, 0, 0, 1)}); G0['cheveux'] = lambda v, *l: coiffe(v)
    try: return fn()
    finally: G0['ENF9'], G0['cheveux'], G0['_mats9'] = a, b, m
def gk13(): return _autre(gaminh9, '#100d0c', '#5e3826', _sousbonnet9, org=(1., 0), sourire=1.5)
def gk14(): return _autre(gaminh9, '#0f0d0d', '#ecc4a0', lambda v: _nattes9(v, 0), org=(0, .7), joue=1.12, sourire=1.2)
def gk15(): return _autre(gaminh9, '#b84e1c', '#f6d4bc', _sousbonnet9, taches=True, sourire=1.6)
def gk16(): return _autre(gaminh9, '#1c1410', '#b8865c', lambda v: _nattes9(v, 0), org=(.4, 0), arc=1.2, sourire=1.4)
def gk17(): return _autre(judoka9, '#100d0c', '#6a4028', _ras, org=(1., 0), sourire=1.4)
def gk18(): return _autre(judoka9, '#0f0d0d', '#ecc4a0', _tir((0, 1, .15), m='noirv'), org=(0, .7), arc=1.1, sourire=1.2)
def gk19(): return _autre(judoka9, '#dcb050', '#f6d8c0', _tir((0, 1, .18), m='bleuv'), arc=1.1, sourire=1.4)

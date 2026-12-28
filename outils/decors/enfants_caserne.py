# (10.587) Les enfants de la caserne : quatre sculptures au style des enfants des laissez-passer, visages inventés ; le jeu change la peau, les cheveux et les habits. Lu par gens.py.
EC9 = dict(ENF9, sc=1.53, zc=1.631, m=1.03, menton=1.28, oeil=1.03, ouv=.54, ouverte=.02, clos=.55, trait=.12, pli=0, rond=1.02, fossette=.15, nez=.62)
LV9 = ('#cb8272', .5, 0, 0, 1)
laine9 = lambda V: (1+.05*np.sin(V[:, 2]*560))[:, None]*np.ones(3)
bord_t = lambda V: (1+.14*np.sin(np.arctan2(V[:, 1], V[:, 0])*140))[:, None]*np.ones(3)
def tour9(b, z, h, m, e=.0036, n=None):   # une rayure tricotée, tout autour du pull
    n = n or F_(73, 33); D = b.D; mn = b.mn; pas = b.pas
    def f(p): i = np.clip((p-mn)/pas, 0, np.array(D.shape)-2.001); a = i.astype(int); u = i-a; c = D[a[0]:a[0]+2, a[1]:a[1]+2, a[2]:a[2]+2]; c = c[0]*(1-u[0])+c[1]*u[0]; c = c[0]*(1-u[1])+c[1]*u[1]; return float(c[0]*(1-u[2])+c[1]*u[2])
    def pt(a, z):
        lo, hi = .03, .24; d = A_((cos(a), sin(a), 0)); o = A_((0, .006, z))
        for _ in range(15): m_ = (lo+hi)/2; lo, hi = (m_, hi) if f(o+d*m_) < e else (lo, m_)
        return o+d*hi
    nappe([[pt(a, z+w*h) for a in np.linspace(0, 2*pi, n)] for w in (-1, 1)], m, double=True, vers='dehors')
def chaussette9(lx, m='blancv', m2='rougev'):   # la chaussette montante et ses deux rayures
    G.objet('jambes')
    for q in S2:
        with os_('tibia%d' % (0 if q < 0 else 1)):
            nappe([[(q*lx+r*cos(a), .013+r*1.05*sin(a), z) for a in np.linspace(0, 2*pi, F_(21, 11))] for z, r in ((.300, .046), (.298, .0535), (.272, .0535), (.215, .0475), (.15, .0395), (.09, .037))], m, double=True, vers='dehors')
            [lisr([(q*lx+.0535*cos(a), .013+.0560*sin(a), z) for a in np.linspace(0, 2*pi, F_(21, 11))], .0040, m2, 4, 1) for z in (.288, .276)]
def enfca():   # le bol, le grand pull à une bande, le jean, les baskets
    _mats9('#c8323c', '#4a648c', '#7a4e2c', sourcil=('#6a4428', .7, 0, 0, 0), levre=LV9); v = visage(dict(EC9, cils=False, sourcil=1.0, joue=1.18, nezl=.95, sourire=1.25)); ep = .160; cou(v)
    b = tronc_('ton', ep, .83, laine9); G.objet('buste')
    with os_('buste', wT):
        for z, h, m in ((1.145, .028, 'blancv'), (1.106, .008, 'bleuv'), (1.184, .008, 'bleuv')): tour9(b, z, h, m)
    encol9(b, 'bleuv', .0085); bord9('ton', .825, .044, .148, .116, bord_t)
    for q in S2: manche9(q, ep, 'ton', .832, .031, 1.20, laine9); main_(q, ep)
    jambes9('ton2', .077, .98, denim, fin=.056, zh=.89, pli=False, fd=.004); pied9(.078, 'basket', 'basket'); G.objet('buste'); bol9(v, .004, .024); return enfant_(os_de(v, ep))
def enfcb():   # la tignasse, le tee-shirt à étoile, le short, les genoux nus, les chaussettes à rayures
    _mats9('#e8b62c', '#2a4a82', '#4a2e1c', sourcil=('#3a2418', .7, 0, 0, 0), levre=LV9); v = visage(dict(EC9, cils=False, sourcil=1.2, joue=1.14, nezl=1.0, sourire=1.4, m=1.02)); ep = .158; cou(v); b = tronc_('ton', ep, .87, None); G.objet('buste'); encol9(b, 'blancv', .0065)
    with os_('buste', wT): plaque_(b, etoile_(0, 1.195, .052, 0), 'blancv', .0044); plaque_(b, etoile_(0, 1.195, .034, 0), 'rougev', .0060)
    for q in S2: bras9(q, ep, 'ton', 1.150, 1.10, None, 'blancv'); main_(q, ep)
    jambenue9('peau', .079, .66, 1.0); short9('ton2', .079); pied9(.079); chaussette9(.079); G.objet('buste'); cheveux(v, 'folle'); return enfant_(os_de(v, ep))
def enfcc():   # les couettes, le pull au cœur, la jupe plissée, les collants
    _mats9('#f0a8bc', '#7a3a5a', '#a8682e', sourcil=('#7a4c28', .7, 0, 0, 0), levre=LV9, collant=('#f0ece2', .7, 0, 0, 0)); v = visage(dict(EC9, arc=1.05, joue=1.18, levre=.86, sourire=1.25, oeil=1.08, ouv=.58, sourcil=.75)); ep = .158; cou(v); b = tronc_('ton', ep, .90, laine9); G.objet('buste'); encol9(b, 'blancv', .0085)
    with os_('buste', wT): plaque_(b, [(.050*(sin(t)**3), 1.180+.0034*(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t))) for t in np.linspace(0, 2*pi, 27)[:-1]], 'rougev', .0048, (0, 1.185))
    bord9('ton', .895, .040, .146, .115, bord_t)
    for q in S2: manche9(q, ep, 'ton', .832, .031, 1.18, laine9); main_(q, ep)
    jupe('ton2', .950, .600, .122, .196, 18, None, None, amp=.007); jambenue9('collant', .074, .74, 1.0); pied9(.074, 'basket', 'rougev'); G.objet('buste'); tires9(v, ((-1, 1, .115), (1, 1, .115)), 'rougev'); return enfant_(os_de(v, ep))
def enfcd():   # le carré et sa frange, le pull rayé, le jean, les baskets rouges
    _mats9('#3f8a68', '#5a6f98', '#2e1e16', sourcil=('#2a1c14', .7, 0, 0, 0), levre=LV9); v = visage(dict(EC9, arc=1.0, joue=1.12, levre=.84, sourire=1.15, oeil=1.06, ouv=.56, sourcil=.8, m=1.01)); ep = .158; cou(v); b = tronc_('ton', ep, .84, laine9); G.objet('buste')
    with os_('buste', wT): [tour9(b, z, .0085, 'blancv') for z in (1.285, 1.225, 1.165, 1.105, 1.045, .985, .925)]
    encol9(b, 'ton', .0095); bord9('ton', .835, .042, .148, .116, bord_t)
    for q in S2:
        manche9(q, ep, 'ton', .832, .031, 1.18, laine9); main_(q, ep)
    jambes9('ton2', .076, .96, denim, fin=.054, zh=.89, pli=False, fd=.004); pied9(.077, 'basket', 'rougev'); G.objet('buste'); carre9(v); return enfant_(os_de(v, ep))
def _hiver(ch, coiffe, **o):   # en hiver : l'anorak, le bonnet à pompon, l'écharpe, les moufles, les après-ski (le vêtement de gaminh9), avec la tête et les proportions de la bande
    G0 = globals(); a, b, m = G0['ENF9'], G0['cheveux'], G0['_mats9']; G0['ENF9'] = dict(EC9, **o); G0['_mats9'] = lambda t, t2, c, **k: m(t, t2, ch, levre=LV9, **k); G0['cheveux'] = coiffe or b
    try: return enfant_(gaminh9())
    finally: G0['ENF9'], G0['cheveux'], G0['_mats9'] = a, b, m
def _sousbonnet9(v, g=None):   # les cheveux qui dépassent du bonnet : courts devant les oreilles et sur la nuque, rien au-dessus du revers
    with dans_tete(v):
        c = Glaise((-.15, -.15, -.10), (.15, .17, .12), P_(.0030, .0044)); c.ell((0, .018, .026), (.0835, .0985, .0900), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); c.D = np.maximum(c.D, (.058-sm((Y+.045)/.09)*.080-Z)*.8).astype('f4')
        for k in range(54): a = -.22+(pi+.44)*k/53; s = max(0, sin(a)); c.meche([(.0800*cos(a), .016+.0920*sin(a), .066), (.0862*cos(a), .016+.0985*sin(a), .022), (.0840*cos(a), .015+.0960*sin(a), -.012-.026*s+.004*sin(k*2.3))], [.008, .0092, .0032], .0016, 6)
        c.D = np.maximum(c.D, Z-.088).astype('f4'); _brillant(v, c)
def enfche(): return _hiver('#7a4a26', _sousbonnet9, joue=1.18, sourire=1.35)
def _nattes9(v, _):   # deux nattes qui sortent du bonnet, la frange dessous
    _sousbonnet9(v)
    with dans_tete(v):
        c = Glaise((-.16, -.14, -.27), (.16, .12, .02), P_(.0032, .0046))
        for q in S2:
            for s in (0, 1, 2): c.meche([(q*(.088+.010*sin(t*15+s*2.1)), -.020-.030*t+.010*cos(t*15+s*2.1), -.030-.180*t) for t in np.linspace(0, 1, F_(17, 9))], [.012, .013, .012, .009], .003, 3)
        with os_('tete'): peau(c, 'cheveu', N_(5200, 1200), 1)
    with os_('tete'), dans_tete(v): [lisr([(q*.088+.0155*cos(a), -.048+.0155*sin(a), -.190) for a in np.linspace(0, 2*pi, 13)], .0060, 'rougev', 6, 1) for q in S2]
def enfchf(): return _hiver('#a8682e', _nattes9, joue=1.18, sourire=1.25, arc=1.05, oeil=1.08, ouv=.58)
# ——— les laissez-passer 1, 2, 3, 4 et le joueur n° 1 en tenue d'hiver : le même visage, la doudoune, les gants, l'écharpe, le bonnet à pompon
class _Vu(Exception): pass
def _tete_de(fn):   # le visage et les couleurs d'un personnage déjà sculpté, sans le refaire
    G0 = globals(); a, b = G0['visage'], G0['M_']; R = {}
    def vis(d): raise _Vu(d)
    G0['visage'] = vis; G0['M_'] = lambda n, *l: (R.__setitem__(n, l), b(n, *l))[1]
    try: fn()
    except _Vu as e: return e.args[0], {n: l for n, l in R.items() if n in ('peau', 'levre', 'iris0', 'iris1', 'iris2', 'sourcil', 'cheveu', 'poil', 'poil2', 'monture', 'branche')}
    finally: G0['visage'], G0['M_'] = a, b
def _frange9(v, z=.034, raie=0.):
    with dans_tete(v):
        c = Glaise((-.12, -.15, -.03), (.12, .02, .10), P_(.0030, .0044))
        for k in range(27): u = k/13-1; c.meche([(u*.070, -.078+.030*u*u, .074), (u*.078, -.0925+.040*u*u, .054), (u*.080+raie, -.0925+.040*u*u, z+.003*sin(k*2.3)-.010*u*u)], [.0085, .0092, .0030], .0016, 6)
        with os_('tete'): peau(c, 'cheveu', N_(3600, 900), 1)
def _long9(v):   # le carré qui dépasse du bonnet
    with dans_tete(v):
        c = Glaise((-.16, -.14, -.17), (.16, .18, .10), P_(.0030, .0044))
        for k in range(62): a = -.62+(pi+1.24)*k/61; c.meche([(.0820*cos(a), .016+.0940*sin(a), .066), (.0905*cos(a), .016+.1040*sin(a), .010), (.0920*cos(a), .016+.1060*sin(a), -.050), (.0850*cos(a), .014+.0980*sin(a), -.108+.004*sin(k*2.1))], [.008, .0105, .0108, .0040], .0020, 8)
        c.D = np.maximum(c.D, c.ax[2][None, None]-.088).astype('f4'); _brillant(v, c)
def _doudoune(fn, ton, ton2, echarpe, coiffe, enfant=True, soulier='#3a4a7a'):
    G0 = globals(); face, C = _tete_de(fn); a, b, m, vi = G0['cheveux'], G0['visage'], G0['_mats9'], G0['M_']
    def mats(t, t2, c, **k): m(ton, ton2, '#5a3820', **{**k, 'jaunev': (echarpe, .7, 0, 1, 0), 'soulier': (soulier, .6, 0, 0, 0)}); [M_(n, *l) for n, l in C.items()]
    G0['visage'] = lambda d: b(face); G0['cheveux'] = lambda v, g: coiffe(v); G0['_mats9'] = mats
    try: r = gaminh9()
    finally: G0['cheveux'], G0['visage'], G0['_mats9'] = a, b, m
    return enfant_(r) if enfant else r
def garcon1h(): return _doudoune(garcon1, '#8c1226', '#3a4468', '#3f66c0', lambda v: (_sousbonnet9(v), _frange9(v)))
def garcon2h(): return _doudoune(garcon2, '#3f78b4', '#232b44', '#e08a34', lambda v: _sousbonnet9(v))
def garcon3h(): return _doudoune(garcon3, '#1f7a52', '#3a2c24', '#ead5a8', lambda v: (_sousbonnet9(v), _frange9(v, .030, -.004)))
def fille4h(): return _doudoune(fille4, '#d8688c', '#3a2a48', '#f2e8e2', lambda v: (_long9(v), _frange9(v, .030), lunettes9(v)), soulier='#7a3a5a')
def joueurh(): return _doudoune(joueur, '#24406a', '#2c3448', '#b8392e', lambda v: None, False, '#4a2e1c')
# ---------- (10.619) la combinaison de chasseur de fantômes : une création à nous — bleu nuit, bandes orange et réfléchissantes, l'écusson de la lune prise au filet
def combine9():
    _mats9('#24325c', '#24325c', '#5a3820', orange=('#f08a22', .6, 0, 1, 0), refl=('#e4ebee', .25, .3, 0, 0), noirg=('#1b1d24', .5, 0, 0, 0), laitonc=('#c9a04a', .3, .8, 0, 0), lune=('#ffe07a', .4, 0, 0, 0), nuit=('#121a38', .6, 0, 0, 0), soulier=('#20222a', .5, 0, 0, 0)); v = visage(dict(ENF9)); ep = .165; cou(v); b = tronc9('ton', False, ep, 1.10, zbas=.90, hanche=1.04, pli=1.6, n=(11000, 2300))
    G.objet('buste')
    with os_('buste', wT):
        patte9(b, 'noirg', .955, 1.40, .0075, .0036); boule(*surf(b, 0, 1.385, .010), .0085, 'laitonc', (.8, .6, 1.4), 9, 7)
        for q in S2:   # les bretelles réfléchissantes bordées d'orange
            for d, m, e in ((.0, 'refl', .0050), (.0165, 'orange', .0042), (-.0165, 'orange', .0042)): nappe([[surf(b, q*(.088+d+u), z, e) for u in ((-.0100, 0, .0100) if m == 'refl' else (-.0072, 0, .0072))] for z in np.linspace(1.00, 1.375, F_(15, 8))], m, double=True, vers=(0, -1, 0))
        c, z0, R = .088, 1.235, .036   # l'écusson
        plaque_(b, rond_(c, z0, R, 28), 'orange', .0085); plaque_(b, rond_(c, z0, R*.87, 28), 'nuit', .0100)
        plaque_(b, [(c-.003+.0205*cos(a), z0+.0205*sin(a)) for a in np.linspace(.75, 2*pi-.75, 17)]+[(c+.0085+.0172*cos(a), z0+.0172*sin(a)) for a in np.linspace(2*pi-1.05, 1.05, 13)], 'lune', .0118, (c-.0165, z0))
        if not FOU: [lisr([surf(b, c+x, z0+z, .0128) for x, z in P], .0007, 'refl', 4, 1) for P in [[(k*.011-.012, -.026), (k*.011+.012, .026)] for k in (-1, 0, 1)]+[[(k*.011+.012, -.026), (k*.011-.012, .026)] for k in (-1, 0, 1)]]
        plaque_(b, [(-.122, 1.255), (-.056, 1.255), (-.056, 1.232), (-.122, 1.232)], 'refl', .0090); lisr([surf(b, x, 1.243, .0104) for x in np.linspace(-.114, -.064, 9)], .0016, 'nuit', 4, 1)
    with os_('buste'): nappe([[((.070+e)*cos(a), .010+(.063+e)*sin(a), z-.030*max(0, -sin(a))**2) for a in np.linspace(-pi/2+.16, 3*pi/2-.16, F_(41, 21))] for z, e in ((1.392, .004), (1.420, .014), (1.446, .016), (1.450, .010), (1.430, .004))], 'orange', double=True, vers='dehors')
    with os_('bassin'):   # le ceinturon, ses étuis
        T = lambda a, z, e: ((.156+e)*cos(a), .010+(.121+e)*sin(a), z)
        nappe([[T(a, z, e) for a in np.linspace(0, 2*pi, F_(49, 25))] for z, e in ((1.000, .000), (.998, .0075), (.957, .0085), (.955, .000))], 'noirg', double=True, vers='dehors'); lisr([(-.022, -.123, .995), (.022, -.123, .995), (.022, -.123, .960), (-.022, -.123, .960), (-.022, -.123, .995)], .0034, 'laitonc', 6, 1)
        for a in (-2.45, -.70, .10, 3.05): p = T(a, .955, .018); boule(p[0], p[1], .955, .030, 'noirg', (.95 if abs(sin(a)) > .5 else .55, .55 if abs(sin(a)) > .5 else .95, 1.15), 14, 10); q_ = T(a, .966, .036); boule(q_[0], q_[1], .966, .0052, 'laitonc', (1, 1, 1), 8, 6)
    for q in S2:
        manche9(q, ep, 'ton', .830, .035, 1.16, bord='orange'); b_ = 0 if q < 0 else 1; sx = q*ep
        with os_('avant%d' % b_):
            for z, r, m in ((.965, .0465, 'refl'), (.985, .0475, 'orange'), (.945, .0455, 'orange')): nappe([[(sx+(r+e)*cos(a), .002+(r+e)*sin(a), z+d) for a in np.linspace(0, 2*pi, F_(29, 15))] for d, e in ((.0095, 0), (.0085, .0030), (-.0085, .0030), (-.0095, 0))], m, double=True, vers='dehors')
        G.objet('main%d' % b_); h = Glaise((sx-.06, -.09, .63), (sx+.06, .06, .87), P_(.0028, .0044)); h.cone((sx, 0, .85), (sx, 0, .795), .029, .0265, .02); h.ell((sx, -.004, .752), (.020, .038, .044), .014)
        for i, (y, l) in enumerate(((-.030, .050), (-.0105, .058), (.0095, .054), (.028, .042))): h.cone((sx, y, .722), (sx-q*.008, y*1.06, .722-l*.6), .0110, .0105, .004); h.cone((sx-q*.008, y*1.06, .722-l*.6), (sx-q*.022, y*1.04, .722-l), .0105, .0090, .004)
        h.cone((sx-q*.006, -.034, .770), (sx-q*.018, -.054, .722), .0135, .0108, .010)
        with os_('avant%d' % b_): peau(h, 'orange', N_(3000, 800), 1); lisr([(sx+.0300*cos(a), .030*sin(a), .846) for a in np.linspace(0, 2*pi, F_(25, 13))], .0060, 'noirg', 6, 1)
    jambes9('ton2', .082, 1.0, fin=.058, bas=.13, zh=.98); G.objet('jambes')
    for q in S2:
        x = q*.082; b_ = 0 if q < 0 else 1
        with os_('tibia%d' % b_):
            for z, r, m in ((.300, .0590, 'refl'), (.322, .0592, 'orange'), (.278, .0590, 'orange')): nappe([[(x+(r+e)*cos(a), .006+(r+e)*sin(a), z+d) for a in np.linspace(0, 2*pi, F_(33, 17))] for d, e in ((.0105, 0), (.0095, .0032), (-.0095, .0032), (-.0105, 0))], m, double=True, vers='dehors')
        f = Glaise((x-.08, -.21, -.004), (x+.08, .11, .24), P_(.0040, .0062)); f.cone((x, .012, .20), (x, .012, .06), .064, .054, .02); f.cone((x, .010, .058), (q*.092, -.100, .040), .045, .041, .03); f.ell((q*.093, -.112, .038), (.043, .052, .036), .02); f.D = np.maximum(f.D, .003-f.ax[2][None, None]).astype('f4')
        with os_('tibia%d' % b_):
            peau(f, 'soulier', N_(2600, 700), 1); lisr([(x+.067*cos(a), .012+.067*sin(a), .198) for a in np.linspace(0, 2*pi, F_(25, 13))], .0085, 'orange', 6, 1)
            if not FOU: [lisr([(x-.026, -.046-.012*i, .150-.024*i), (x, -.056-.014*i, .154-.024*i), (x+.026, -.046-.012*i, .150-.024*i)], .0030, 'refl', 5, 3) for i in range(4)]
    G.objet('buste'); cheveux(v, 'court'); return os_de(v, ep)
def _combi(fn, coiffe, enfant=True):
    G0 = globals(); face, C = _tete_de(fn); a, b, m = G0['cheveux'], G0['visage'], G0['_mats9']
    def mats(t, t2, c, **k): m(t, t2, c, **k); [M_(n, *l) for n, l in C.items()]
    G0['visage'] = lambda d: b(face); G0['cheveux'] = lambda v, g: coiffe(v); G0['_mats9'] = mats
    try: r = combine9()
    finally: G0['cheveux'], G0['visage'], G0['_mats9'] = a, b, m
    return enfant_(r) if enfant else r
def garcon1c(): return _combi(garcon1, lambda v: bol9(v))

def garcon2c(): return _combi(garcon2, lambda v: raie9(v))
def garcon3c(): return _combi(garcon3, lambda v: bol9(v, .012, -.026))
def fille4c(): return _combi(fille4, lambda v: (carre9(v), lunettes9(v)))
def joueurc(): return _combi(joueur, lambda v: None, False)

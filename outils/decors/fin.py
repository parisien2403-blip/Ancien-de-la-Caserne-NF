# Le rendu fin des gens (lu par gens.py, après les habits) : le même que celui des enfants de la famille, du petit garçon et de la dame. Ici on range ce qu'il faut pour le dessiner au pixel (public/sculpte.js, « SC_fin ») :
#   chaque ruban de cheveux sait où il en est (d'un bord à l'autre, de la racine à la pointe, son numéro) ; les yeux ont leur matière (6) ; la bouche, l'âge ; et chaque tissu dit s'il est tissé (1), tricoté (.9) ou en jean (.8)
_brins0 = brins
def brins(L, m, plat=.0009, bout=.25):
    if FOU or MAT[m].get('gr') != 2 or not L or L[0][1] < .0005 or m == 'sourcil': return _brins0(L, m, plat, bout)
    V = []; F = []; U = []; o = 0; R = np.random.default_rng(len(L)); fr = bout > .3   # les boucles gardent leur finesse ; les mèches lisses s'élargissent, l'image y dessine sept cheveux
    for P, w, no in L:
        P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); d = np.cross(T, no); d /= np.linalg.norm(d, axis=-1)[:, None]+1e-12; t = np.linspace(0, 1, n); W = w*(1.15 if fr else 1.75 if np.linalg.norm(P[-1]-P[0]) > .045 else 1.05)*np.interp(t, [0, .2, .7, 1], [.75, 1, .9, .5]); V.append(np.stack([P-d*W[:, None], P+d*W[:, None]], 1).reshape(-1, 3)); k = int(R.integers(1, 60)); U.append(np.stack([np.stack([1+x+4.*k+0*t, t], 1) for x in (0, 1)], 1).reshape(-1, 2)); i = np.arange(n-1)*2+o; F.append(np.stack([i, i+1, i+3, i+2], 1)); o += 2*n
    G.add(np.concatenate(V), np.concatenate(F), m, uv=np.concatenate(U), L=9, ang=180)
_oeil0 = _oeil
def _oeil(q, c, r, froid=0.):
    if FOU: return _oeil0(q, c, r, froid)
    b, p = MAT['blanc'], MAT['pup']; g0 = globals(); bo = g0['boule']
    g0['boule'] = lambda *a, **k: None   # l'éclat de l'œil vient des vraies lumières
    MAT['blancO'], MAT['pupO'] = dict(b, gr=6), dict(p, gr=6)
    try: _oeil0(q, c, r, froid)
    finally: g0['boule'] = bo
_visage9 = visage
def visage(o):
    v = _visage9(o); _voircou(v); v['_fin'] = dict(age=round(float(v['age']), 2), rond=1 if v['rond'] else 0, h=1 if v['homme'] else 0); return v
_TIS = dict(jean=dict(jeuneh9='4', jeunef9='4', polo9='4', chemise9='4', rockeur9='4', gamin9='4', gamine9='4', enfca='4', enfcb='4', enfcc='4', enfcd='4', hernandez='4', manu='4', bassiste='4', danseur='4', livreur9='4', promeneur=''),
    maille=dict(maman9='3', gamine9='3', mamie9='3', enfca='3', enfcc='3', papi9='3', adele='', peintre='3'))
def _tissus():
    if 'habits_fin' in globals(): return
    for k, e in (('jean', .8), ('maille', .9)):
        for gr in _TIS[k].get(NOM, ''):
            for m in MAT.values():
                if m.get('gr') == int(gr) and m.get('et', 0) == 1: m['et'] = e
if '_div' in globals():
    _div0, _gk0 = _div, _gk
    def _tq(haut, bas):
        if haut in ('pull', 'roule', 'cardigan') and 'ton' in MAT: MAT['ton'].update(et=.9)
        if bas in ('jean', 'large') and 'ton2' in MAT: MAT['ton2'].update(et=.8)
        if haut == 'cuir': MAT['ton'].update(et=0, rough=.42)
        if haut == 'marcel' or haut == 'tee': pass
    def _div(f, haut, *a, **k): r = _div0(f, haut, *a, **k); _tq(haut, a[6] if len(a) > 6 else k.get('bas', 'jean')); return r
    def _gk(f, haut, *a, **k): r = _gk0(f, haut, *a, **k); _tq(haut, a[6] if len(a) > 6 else k.get('bas', 'jean')); return r
_os_fin = os_de
def os_de(v, *a, **k):
    I = _os_fin(v, *a, **k); _tissus()
    if not FOU: I['fin'] = v.get('_fin', dict(age=0, rond=0, h=0)); I['os'] = dict(I['os'], bouche=(float(v.get('bo', .022)*v['sc']), float((v['TT']+v['TM']@A_((0, v['ye'], v['zm'])))[1]) if 'zm' in v else 0., float((v['TT']+v['TM']@A_((0, v['ye'], v.get('zm', -.06))))[2])))
    return I
# ——— la pousse : la méthode des enfants de la famille (famille/cheveux.py), pour toutes les têtes : des milliers de cheveux partent du crâne, suivent la peau, l'implantation, la raie et la ligne de coupe
_LEG9 = globals().get('LEG', False)
_HA = [0, .5, .9, 1.15, 1.35, 1.6, 1.9, 2.4, pi]; _RAC = [.066, .062, .050, .021, .001, .004, -.018, -.051, -.060]
_miroir = lambda L: [(-a, z) for a, z in L[::-1] if a > 0]+list(L)
def pousse_(v, m='cheveu', rec=0., EP=(.006, .100, .098), vol=.8, L=(.13, .19), coupe=None, raie=None, fente=None, ec=.15, am=.10, fou=.016, long=0., blow=0., arriere=None, gonfle=0., haut=9., epi=0., tempe=0., n=None, large=1., poids=None, couronne=False, zone=None, vers=None):
    from mathutils.bvhtree import BVHTree
    g = v['g']; O_ = A_([0, v['ye'], v['ze']]); K = 1.09/1.13; P = (np.asarray(g.V, float)-O_)/K; T = np.asarray(g.T); CT = A_([0, .062, .020]); R = np.random.default_rng(GR_ % 7919)
    k = (np.linalg.norm(P[T].mean(1)-[0, .06, 0], axis=1) < .21)&(P[T].mean(1)[:, 2] > -.13); T = T[k]; u = np.unique(T); r_ = np.full(len(P), -1); r_[u] = np.arange(len(u)); P = P[u]; T = r_[T]
    N = np.zeros_like(P); q = np.cross(P[T[:, 1]]-P[T[:, 0]], P[T[:, 2]]-P[T[:, 0]]); [np.add.at(N, T[:, i], q) for i in range(3)]; N /= np.linalg.norm(N, axis=1)[:, None]+1e-12; ang = lambda p: np.arctan2(p[..., 0], -(p[..., 1]-CT[1])); A9 = ang(P); a_ = np.abs(A9)
    E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); c_ = np.maximum(1, np.bincount(E.ravel(), minlength=len(P)))[:, None]; Pp = P.copy(); mo = (a_ > 1.02)&(a_ < 1.98)&(P[:, 2] < .030)&(P[:, 2] > -.064)
    def moy(P): return np.stack([np.bincount(E[:, 0], P[E[:, 1], i], minlength=len(P))+np.bincount(E[:, 1], P[E[:, 0], i], minlength=len(P)) for i in range(3)], 1)/c_
    for _ in range(300): Pp[mo] = moy(Pp)[mo]   # l'oreille aplatie : les cheveux passent devant
    q = (P[:, 2] > -.02)&(a_ > .2)
    for _ in range(3 if LEG else 12): Pp[q] = moy(Pp)[q]
    Pp = np.where(mo[:, None], Pp*.90+P*.10, Pp); bv = BVHTree.FromPolygons(Pp.tolist(), T.tolist()); racine = lambda a: np.interp(np.abs(a), _HA, _RAC)+rec*np.interp(np.abs(a), [0, .5, .95, 1.2], [1, 1.25, .6, 0])+tempe*np.exp(-((np.abs(a)-1.35)/.25)**2)
    ok = (P[:, 2] > racine(A9)+.0014*np.sin(A9*37)+.0010*np.sin(A9*91))&(np.linalg.norm(P-CT, axis=1) > .07)&((N*(P-CT)).sum(1) > .03)&((P[:, 2] < haut+.02) if zone is None else True)&((not couronne)|((a_ > 1.0)&(P[:, 2] < .048+.004*np.sin(A9*23)))); ok = zone(P, A9)&((N*(P-CT)).sum(1) > 0) if zone else ok; cap = ok[T].all(1)
    if not cap.any(): return
    vers_ = lambda Q: Q*K+O_
    if not zone:
     with os_('tete', poids): G.add(vers_(P+N*.0009), T[cap], _nuance(m, 'd', .55), L=9, ang=180)
    Tc = T[cap]; ar = np.linalg.norm(np.cross(P[Tc[:, 1]]-P[Tc[:, 0]], P[Tc[:, 2]]-P[Tc[:, 0]]), axis=1); po_ = 1+(1.5 if raie is not None else .8)*sm((P[Tc].mean(1)[:, 2]-.045)/.03); nL = int((1550 if LEG else 5200)*(n or 1)); fi = R.choice(len(ar), nL*3, p=(ar*po_)/(ar*po_).sum()); ba = R.dirichlet([1, 1, 1], nL*3); R0 = (Pp[Tc[fi]]*ba[:, :, None]).sum(1); o = []; Gr = set(); d0 = .0046 if LEG else .0027
    for i, p in enumerate(R0):
        c = tuple((p//d0).astype(int))
        if c in Gr and R.random() < .85: continue
        Gr.add(c); o.append(i)
        if len(o) >= nL: break
    p = R0[o]; n_ = len(p); EP = A_(EP); phi = R.uniform(0, 6.28, 12); fr = R.normal(size=(12, 3)); fr *= (R.uniform(28, 75, 12)/np.linalg.norm(fr, axis=1))[:, None]; di = R.normal(size=(12, 3)); bruit = lambda p: np.sin(p@fr.T+phi)@di*.12; nor = lambda d: d/(np.linalg.norm(d, axis=1)[:, None]+1e-9); tan = lambda d, n, k=1.: d-n*((d*n).sum(1)*k)[:, None]
    def pres(p): L_ = [bv.find_nearest(tuple(x)) for x in p]; return A_([tuple(x[0]) for x in L_]), A_([tuple(x[1]) for x in L_])
    cp = coupe or _miroir([(0, .0185), (.5, .0165), (.85, .013), (1.1, 0), (1.35, -.004), (1.75, -.014), (2.1, -.036), (3.15, -.050)]); cx, cz = [q[0] for q in cp], [q[1] for q in cp]; coup = lambda a: np.interp(a, cx, cz)
    c = R.random(n_)**1.4; c = np.where(R.random(n_) > .05, c, 1.08); e = (.0016+.0095*c)*vol; _, n0 = pres(p); nn = n0; am_ = bruit(p); am_ = tan(am_, nn); fo = R.normal(size=(n_, 3))*np.where(c < 1, fou, .055)[:, None]; Lo = R.uniform(L[0], L[1], n_); ga = np.where(p[:, 0] < (raie if raie is not None else 0)-.036*np.clip((p[:, 1]-.07)/.05, 0, 1)*(raie is not None and raie != 0), -1., 1.); ec_ = R.normal(size=n_)*.0022
    av = np.clip(1-np.abs(ang(p))/1.15, 0, 1)*sm((p[:, 2]-.03)/.03)   # la houppe : la racine du front se soulève
    if arriere is not None: d = np.stack([p[:, 0]*6+arriere*np.exp(-(p[:, 0]/.05)**2)*sm((p[:, 2]-.05)/.03), np.full(n_, 1.), .15-.9*np.clip(np.abs(p[:, 0])/.075, 0, 1)**2], 1)
    else: d = p-EP
    if zone: d = np.repeat(A_([[0, .15, -1.]]), n_, 0)
    if vers: CI = vers(p); d = CI-p
    if epi: d = n0*1.2+R.normal(size=(n_, 3))*.35+am_*4.0+A_([0, 0, .35])
    d = nor(tan(d, nn, 1. if not epi else 0.)); p = p+nn*.0006; Q = [p]; Nq = [nn]; vie = np.ones(n_, bool); fin = np.full(n_, 1); l = 0.; pas = .0075 if not epi else min(.006, L[0]/4) if not zone else .005; it = 0
    while vie.any() and it < 90:
        it += 1; a = ang(p); g_ = tan(np.repeat(A_([[0, 0, -1.]]), n_, 0), nn); X = np.zeros((n_, 3)); w_ = np.full(n_, .20); hau = sm((p[:, 2]-.045)/.03)
        if epi: d = nor(d+fo*.5+A_([0, 0, -.045])); p2 = p+d*pas; n2 = nn
        else:
            if raie is not None: mil = raie == 0; X = np.stack([ga*1.0, np.where((ga < 0)&(p[:, 1] < .03)&(not mil), -.30, .05), 0*ga], 1)*(hau*(np.where(ga < 0, .75, .5) if not mil else .8))[:, None]; w_ = .20+.10*(1-hau)
            if raie is not None and long: X[:, 0] += ga*1.3*np.exp(-(a/.80)**2)*sm((.075-p[:, 2])/.02); X[:, 1] += .5*np.exp(-(a/.80)**2)*sm((.060-p[:, 2])/.02)
            elif fente is not None: X[:, 0] += np.where(np.abs(a) < 1, np.sign(p[:, 0]-fente)*ec*np.exp(-((p[:, 0]-fente)/.012)**2), 0)
            elif blow: X[:, 0] += blow*np.exp(-(a/.7)**2)
            if arriere is not None: X += np.stack([p[:, 0]*3, 1.1*np.ones(n_), 0*a], 1)*(.55*sm((p[:, 2]-.005)/.05))[:, None]
            if vers: X = nor(CI-p)*3.0; w_ = 0*w_
            X = tan(X, nn); lg = (np.abs(a) > (.72 if raie is None else .55))&(p[:, 2] < -.012) if long else np.zeros(n_, bool)
            r_ = np.stack([p[:, 0], p[:, 1]-CT[1], 0*a], 1); r_ = nor(r_); ci = sm((-.030-p[:, 2])/.045)*(1-.8*sm((-.085-p[:, 2])/.03)); d1 = nor(d*.70+.30*(A_([[0, 0, -1.]])-r_*(.10+.50*ci)[:, None]+fo*.25+am_*.15)); d2 = nor(tan(d*.70+w_[:, None]*g_+.30*am_*am+fo*.12+X*.30, nn, .9)); d = np.where(lg[:, None], d1, d2); p2 = p+d*pas; h_, n2 = pres(p2); s_ = ((p2-h_)*n2).sum(1); cc = coup(a)
            ee = e*sm((l+pas)/.016)+.0016+.0035*sm((l+pas-.02)/.05)*c*min(1, vol)+gonfle*av*sin(pi*min(1, (l+pas)/.075)) ; ee = ee if vers or zone else ee*(1-.72*(1-sm((p2[:, 2]-cc)/.045))*sm((l+pas-.03)/.03)*(not lg.all())); mo_ = np.where(s_ < ee, .8, .20)*np.where(lg, 0, 1); p2 = p2+n2*((ee-s_)*mo_)[:, None]; b = lg&(s_ < .006+.5*e)&(p2[:, 2] > -.075); p2 = p2+n2*(np.where(b, (.006+.5*e-s_)*.5, 0))[:, None]
            if long > .06: z = p2[:, 2]; dy = p2[:, 1]-.060; bo = .046+.052*sm((-.115-z)/.07); s9 = np.where(np.abs(a) > 1.30, 1., -1.); k9 = (z < -.09)&(np.abs(p2[:, 0]) < .19); y9 = np.where(s9 > 0, np.maximum(dy, bo), np.minimum(dy, -bo-.022)); p2[:, 1] = np.where(k9, p2[:, 1]+(y9-dy)*.45, p2[:, 1])
            n2 = nor(nn*np.where(lg, .8, .45)[:, None]+np.where(lg[:, None], .2*r_, .55*n2))
            vie = vie&(~(p2[:, 2] < coup(ang(p2))+ec_) if not vers else (np.linalg.norm(CI-p2, axis=1) > .020))
        l += pas; vie = vie&(l < Lo*np.where(c <= 1, 1, .9)); p = np.where(vie[:, None], p2, p); nn = np.where(vie[:, None], n2, nn); fin += vie; Q.append(p); Nq.append(nn)
    Q, Nq = np.stack(Q, 1), np.stack(Nq, 1); ne = (5 if LEG else 9)+(2 if long > .06 else 0); B = []
    for i in np.where(fin > 3)[0]:
        q, nq = Q[i, :fin[i]], Nq[i, :fin[i]]
        if haut < 9:   # sous le chapeau : le cheveu n'existe qu'à partir du bord
            k = np.where(q[:, 2] > haut)[0]
            if len(k): q, nq = q[k[-1]+1:], nq[k[-1]+1:]
            if len(q) < 3: continue
        for _ in range(2): q[1:-1] = q[1:-1]*.5+.25*(q[:-2]+q[2:])
        if len(q) > ne: k = np.unique(np.linspace(0, len(q)-1, ne).round().astype(int)); q, nq = q[k], nq[k]
        B.append((vers_(q), R.uniform(.00080, .00140)*(1.90 if LEG else 1.08)*large, nq))
    with os_('tete', poids): brins(B, m, bout=.18)
_lepoids = lambda V: (IO['buste'], .75*sm((1.50-V[:, 2])/.16))
def _tomb(bas, front=.017, cote=None): c = bas if cote is None else cote; return _miroir([(0, front), (.45, front-.001), (.60, front-.003), (.78, .000), (.90, c+.045), (1.08, c+.012), (1.5, bas+.006), (2.1, bas), (3.15, bas-.002)])
def _zb(l): return -.075-l
_court0, _longs0, _ml0, _folle0, _bol0, _raie0, _carre0, _chev0 = court9, longs9, cheveuxlongs9, folle9, bol9, raie9, carre9, cheveux
_CHAP = dict(danseur=.040, nemo=.036, boulanger9=.040, franz=.036, jeuneh9=.040, monsieur1900=.046, soldat44=.044, homme44=.044, general44=.046, ffi44=.048, vpcow=.044, vpouv=.044, vpsold=.044, vpflic9=.044, vpmot=.044, guitariste=.044, peintre=.044, marin=.046, commandant=.042, vieux=.044)
def _poils(v, **k):
    G.objet('tete')
    if NOM in _CHAP: k['haut'] = min(k.get('haut', 9.), _CHAP[NOM])
    with dans_tete(v): pousse_(v, **k)
def court9(v, rec=0., epi=.0, dens=0, patte=True, r=.0062, haut=9., vers=.35, gonfle=.0):
    if FOU: return _court0(v, rec, epi, dens, patte, r, haut, vers, gonfle)
    if haut < 9: return _poils(v, rec=rec, arriere=0., vol=.60, L=(.05, .09), haut=haut)
    if epi > .008: return _poils(v, rec=rec, epi=1, L=(.022+epi, .040+2*epi), n=1.2)
    if gonfle > .003 or rec > .006 or abs(vers) < .1: return _poils(v, rec=rec, arriere=vers*.9, gonfle=gonfle, vol=.62+gonfle*14, L=(.065+gonfle, .105+1.6*gonfle), coupe=_miroir([(0, -9), (.9, .01), (1.1, .002), (1.35, -.006), (1.75, -.014), (2.1, -.040), (3.15, -.056)]))
    C = _miroir([(0, .040), (.35, .043), (.52, .054), (.75, .046), (.95, .028), (1.08, .008), (1.22, -.020), (1.45, -.010), (1.75, -.012), (2.1, -.038), (3.15, -.056)]); return _poils(v, rec=rec, EP=(.024, .095, .095), vol=.72, L=(.085, .13), coupe=C, raie=.034)
def longs9(v, l=.17, frange=True, ond=.010, ou=.12, n0=88):
    if FOU: return _longs0(v, l, frange, ond, ou, n0)
    _poils(v, EP=(0, .075, .108), vol=.80+2*ou, L=(.20+l, .27+l), coupe=_tomb(_zb(l), .016) if frange else _tomb(_zb(l), -9, _zb(l)+.02), long=max(l, .03), blow=.10 if frange else 0, raie=None if frange else 0., fente=None if frange else None, am=.10+ond*8, poids=_lepoids, n=1.15)
def cheveuxlongs9(v, l=.16, rec=0., ond=.012, vol=.0, n0=150, derriere=.0, r=.0086):
    if FOU: return _ml0(v, l, rec, ond, vol, n0, derriere, r)
    _poils(v, rec=rec, EP=(0, .075, .108), vol=.95+vol*30, L=(.21+l, .28+l), coupe=_tomb(_zb(l), -9, _zb(l)+.015), long=l, raie=0., am=.10+ond*8, poids=_lepoids, n=1.15)
def folle9(v, L=.075, n0=150, rec=0., r=.0070):
    if FOU: return _folle0(v, L, n0, rec, r)
    _poils(v, rec=rec, epi=1, L=(L*.55, L*1.15), n=1.5, large=1.1)
def bol9(v, bas=0., raie=None):
    if FOU: return _bol0(v, bas, raie)
    _poils(v, EP=(-.002, .092, .100), vol=.95, L=(.15, .21), coupe=_miroir([(0, .011-bas*.4), (.36, .012-bas*.4), (.7, .006-bas*.4), (.95, -.008-bas), (1.2, -.020-bas), (1.6, -.032-bas), (2.1, -.046-bas), (3.15, -.056-bas)]), fente=raie, blow=.06 if raie is None else 0)
def raie9(v):
    if FOU: return _raie0(v)
    _poils(v, EP=(.030, .095, .095), vol=.85, L=(.12, .18), raie=.036, coupe=[(-3.15, -.060), (-2.1, -.040), (-1.75, -.012), (-1.45, -.012), (-1.22, -.024), (-1.02, .002), (-.82, .020), (-.5, .0325), (0, .0335), (.35, .0375), (.52, .054), (.75, .046), (.95, .028), (1.08, .008), (1.22, -.024), (1.45, -.012), (1.75, -.012), (2.1, -.040), (3.15, -.060)])
def carre9(v):
    if FOU: return _carre0(v)
    _poils(v, EP=(0, .075, .108), vol=.78, L=(.20, .28), coupe=_tomb(-.102, .016, -.094), long=.03, blow=.10, poids=_lepoids)
def cheveux(v, genre):
    if FOU or genre not in ('court', 'pretre', 'carre', 'folle'): return _chev0(v, genre)
    if genre == 'court': return court9(v)
    if genre == 'pretre': return _poils(v, rec=.004, arriere=.35, vol=.55, L=(.06, .10))
    if genre == 'carre': return _poils(v, EP=(.012, .070, .108), vol=1.05, L=(.21, .29), coupe=_tomb(-.100, -9, -.088), long=.03, raie=0., am=.12, poids=_lepoids, n=1.1)
    return _poils(v, EP=(.008, .105, .095), vol=1.10, L=(.10, .16), coupe=_miroir([(0, .024), (.5, .020), (.85, .010), (1.1, -.006), (1.35, -.014), (1.75, -.022), (2.1, -.044), (3.15, -.062)]), blow=.12, am=.34, fou=.05)
# ——— les encolures : le bord-côte passe devant le cou, le col de chemise passe devant la veste
_COU = [None]
def _anneau(b, d, z0=1.33, z1=1.50):   # tout autour du cou, à la distance d de la peau : le point le plus haut du vêtement
    n = F_(57, 41); A = np.linspace(0, 2*pi, n); r = _COU[0](A)+d; z = np.linspace(z0, z1, 171); H = []
    for a, q in zip(A, r):
        x, y = q*cos(a), .010+q*sin(a); w = np.where(map_coordinates(b.D, [np.full(171, (x-b.mn[0])/b.pas), np.full(171, (y-b.mn[1])/b.pas), (z-b.mn[2])/b.pas], order=1, mode='nearest') < .0006)[0]; H.append(z[w[-1]] if len(w) else np.nan)
    H = A_(H); H = np.where(np.isnan(H), np.nanmedian(H) if (~np.isnan(H)).any() else 1.42, H)[:-1]; q = np.fft.rfft(H); q[4:] = 0; H = np.fft.irfft(q, len(H)); H = np.r_[H, H[0]]; return A, r, H
def _voircou(v):   # l'épaisseur du cou, dans chaque direction
    V = (v['TM']@np.asarray(v['g'].V, float).T).T+v['TT']; V = V[(V[:, 2] > 1.385)&(V[:, 2] < 1.455)]; a = np.arctan2(V[:, 1]-.010, V[:, 0]) % (2*pi); q = np.hypot(V[:, 0], V[:, 1]-.010); B = np.linspace(0, 2*pi, 25)[:-1]
    R_ = A_([np.percentile(q[np.abs((a-b+pi) % (2*pi)-pi) < .28], 80) if (np.abs((a-b+pi) % (2*pi)-pi) < .28).any() else .055 for b in B]); R_ = np.clip(np.mean([np.roll(R_, i) for i in (-1, 0, 1)], 0), .050, .090); _COU[0] = lambda x: np.interp(np.asarray(x) % (2*pi), np.r_[B, 2*pi], np.r_[R_, R_[0]])
_encol0, _col0 = encol9, col9
def encol9(b, m, r=.0055):   # le bord-côte : un bourrelet souple, posé sur le bord coupé, tout contre le cou
    if _COU[0] is None: return _encol0(b, m, r)
    r = max(r, .0050)*1.30; L = [_anneau(b, d) for d in (.004, .010, .016, .022)]; H = np.max([q[2] for q in L], 0); A, q, _ = L[0]; H = np.minimum(H, np.percentile(H, 60)+.022); e = np.linspace(0, 2*pi, 9); c = q+r*.55
    with os_('buste'): nappe([[((c[i]+r*.80*cos(t))*cos(a), .010+(c[i]+r*.80*cos(t))*sin(a), H[i]-.0015+r*1.15*sin(t)) for i, a in enumerate(A)] for t in e], m, vers=None if False else 'dehors')
def col9(m='lin', ouvert=True):   # le col de chemise : le pied tout contre le cou, la tombée nette, ses deux pointes
    if _COU[0] is None: return _col0(m, ouvert)
    A0 = .50 if ouvert else .10
    def f(q, u, t):
        a = -pi/2+q*(A0+(pi-A0)*u); po = max(0, 1-u*1.9)**2; rn = float(_COU[0](a)); c, s_ = cos(a), sin(a); z0 = 1.476-.016*po*(1 if not ouvert else 1.6)+.004*u
        if t <= 0: rr = rn+.0030+.0015*(t+1); return (rr*c, .010+rr*s_, z0+.030*t)
        rr = rn+.0060+.0050*sin(pi*min(1, t*1.6)/2)+(.020+.018*po)*t; return (rr*c+q*.010*po*t, .010+rr*s_-.012*po*t, z0+.0030*sin(pi*min(1, t*2.2))-(.030+.036*po)*t)
    with os_('buste'): [nappe([[f(q, u, t) for u in np.linspace(0, 1, F_(26, 17))] for t in np.r_[np.linspace(-1, 0, 3), np.linspace(.10, 1, F_(8, 6))]], m, double=True, vers='dehors') for q in S2]
_cour0 = couronne9
def couronne9(v):
    if FOU: return _cour0(v)
    _poils(v, couronne=True, EP=(0, .062, .115), vol=.95, L=(.045, .085), coupe=_miroir([(0, 9), (.95, 9), (1.05, .004), (1.35, -.010), (1.75, -.022), (2.1, -.048), (3.15, -.064)]), n=.8)
# ——— les cheveux tirés : chacun file droit vers l'élastique ; puis la queue, les couettes ou le chignon
def _gerbe(B, o, l, n, m, ray=.017, bout=.45, graine=3):   # une queue : les cheveux sortent de l'élastique et retombent
    R = np.random.default_rng(graine); L = []; t = np.linspace(0, 1, 7 if LEG else 11)
    for _ in range(int(n*(.42 if LEG else 1))):
        a = R.uniform(0, 2*pi); q = math.sqrt(R.random()); e = A_((cos(a), sin(a)*.85, 0))*ray*q; lo = l*R.uniform(.72, 1.12); ph = R.uniform(0, 6); P = np.stack([B+e*.35*(1-u)+o*sm(u*2.6)+e*(1.25*sin(pi*min(1, u*.80+.15)))*(1 if u < .75 else 1-(u-.75)*1.6)+A_((.004*sin(u*5+ph), .004*cos(u*4+ph), -lo*u**1.25+.012*sin(pi*min(1, u*3)))) for u in t]); L.append((P, R.uniform(.0009, .0015)*(1.8 if LEG else 1.1), np.repeat((e/ray*1.2+o/(np.linalg.norm(o)+1e-6)*.4+A_((1e-4, 0, 0)))[None], len(t), 0)))
    with os_('tete'): brins(L, m, bout=.18)
def _tires(v, vers, frange, m='cheveu', n=1.25):
    _poils(v, m=m, vers=vers, vol=.62, L=(.30, .34), n=n)
    if frange: _poils(v, m=m, zone=lambda P, A: (np.abs(A) < .62)&(P[:, 2] > .046)&(P[:, 2] < .082), EP=(0, .06, .13), vol=.9, L=(.05, .075), coupe=_miroir([(0, .015), (.5, .013), (.9, .010), (1.2, .0), (3.15, -9)]), n=.28)
_tires0, _tail = tires9, None
def tires9(v, queues=((0, 1, .14),), chouchou='rougev', frange=True):
    if FOU: return _tires0(v, queues, chouchou, frange)
    O_ = A_([0, v['ye'], v['ze']]); K = 1.09/1.13; un = len(queues) == 1; Bs = [A_((0, .116, .084)) if un else A_((q[0]*.094, .034, .064)) for q in queues]
    _tires(v, (lambda p: np.repeat(((Bs[0]-O_)/K)[None], len(p), 0)) if un else (lambda p: np.where((p[:, 0] > 0)[:, None], ((max(Bs, key=lambda b: b[0])-O_)/K)[None], ((min(Bs, key=lambda b: b[0])-O_)/K)[None])), frange)
    G.objet('tete')
    with dans_tete(v):
        for i, ((qx, d, l), B) in enumerate(zip(queues, Bs)):
            _gerbe(B, A_((qx*.030, .036 if un else .004, .004)), l*1.15, 900 if un else 620, 'cheveu', .017, graine=i+3); W = A_((1., 0, 0)) if un else A_((0, 1., 0)); U = A_((0, .25, 1.)) if un else A_((-qx*.25, 0, 1.)); U /= np.linalg.norm(U)
            with os_('tete'): lisr([B+(U*sin(a)+W*cos(a))*(.0135+.0018*sin(a*7)) for a in np.linspace(0, 2*pi, F_(29, 17))], .0060, chouchou, 7, 1)
_chev1 = cheveux
def cheveux(v, genre):
    if FOU or genre != 'chignon': return _chev1(v, genre)
    O_ = A_([0, v['ye'], v['ze']]); K = 1.09/1.13; B = A_((0, .098, .100)); _tires(v, lambda p: np.repeat(((B-O_)/K)[None], len(p), 0), False); R = np.random.default_rng(6); L = []; G.objet('tete'); C = A_((0, .108, .116)); r0 = .031
    with dans_tete(v), os_('tete'):
        boule(C[0], C[1], C[2], r0*.93, _nuance('cheveu', 'd', .55), (1, .95, .95), F_(18, 11), F_(12, 7))
        for _ in range(1100 if not LEG else 430):   # le chignon : des mèches enroulées l'une sur l'autre
            ax_ = R.normal(size=3)*A_((.55, .55, 1)); ax_ /= np.linalg.norm(ax_); u = np.cross(ax_, (.3, 1, .2)); u /= np.linalg.norm(u); w = np.cross(ax_, u); a0 = R.uniform(0, 6.28); t = a0+np.linspace(0, R.uniform(1.3, 2.4), 6 if LEG else 9); h = R.uniform(-.55, .55); rr = r0*(1+.07*R.random()+.035*np.sin(t*2+a0)); D = (np.cos(t)[:, None]*u+np.sin(t)[:, None]*w)*math.sqrt(1-h*h)+ax_*h; L.append((C+D*rr[:, None], R.uniform(.0009, .0015)*(1.8 if LEG else 1.1), D))
        brins(L, 'cheveu', bout=.18)
def favoris9(v, bas=-.040):   # les pattes : couchées sur la joue, devant l'oreille
    if FOU: return
    _poils(v, zone=lambda P, A: (np.abs(A) > .98)&(np.abs(A) < 1.34)&(P[:, 2] > bas+.010)&(P[:, 2] < .040), vol=.5, L=(.016, .026), coupe=_miroir([(0, -9), (3.15, -9)]), n=.30)
_ras0 = _ras
def _ras(v):   # les cheveux crépus taillés ras : des milliers de petits poils drus
    if FOU: return _ras0(v)
    _poils(v, epi=1, L=(.007, .011), n=2.0, large=.75, rec=-.004)

# Les habits plissés de tous les personnages (lu par gens.py, en dernier) : les volumes de habits.npz (un vrai calcul de tissu, adulte/) prennent la place des anciens boudins, sous les mêmes noms ; boutons, cols, poches, ceintures se posent dessus comme avant.
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
_HB = {}
def _hb(k):
    if not _HB: Z = np.load(os.path.join(ICI, 'habits.npz')); _HB.update({n: Z[n] for n in Z.files})
    return _HB[k]
_sx = lambda: 'h' if SEXE_[0] == 'm' else 'f'
SEXE_ = ['f']; BAS_ = [9.]; TUCK_ = [0]; TETE_ = [None]; CORPS = dict(gros=1., taille=1., epaule=1.)
def _corps(v):   # la corpulence, la stature, les épaules : une personne = un corps
    r = np.random.default_rng(zlib.crc32(('corps'+NOM).encode())); c = v.get('corps', {}); enfant = bool(v['rond'])
    CORPS.update(gros=c.get('gros', 1. if enfant else float(np.clip(1+.07*r.normal()+.55*(v['joue']-1), .86, 1.24))), taille=c.get('taille', 1. if enfant else float(np.clip(1+.032*r.normal(), .93, 1.07))), epaule=c.get('epaule', float(np.clip(1+.03*r.normal(), .94, 1.06))))
_vis = visage
PETITS_ = NOM in ('gamin9', 'gamine9', 'gaminh9', 'judoka9') or NOM[:2] == 'gk'   # les enfants des rues : un vrai visage et des proportions d'enfant
def visage(o):
    if PETITS_: o = {**o, 'sc': 1.53, 'zc': 1.631, 'm': 1.03, 'menton': 1.24, 'oeil': 1.05, 'ouv': .58, 'nez': .62, 'rond': 1.}
    if NOM in ('fillette', 'fillette12', 'garcon', 'marin'): o = {**o, 'rond': .9, 'ouv': min(o.get('ouv', .6), .62)}
    if o.get('rond'): o = {**o, 'nez': max(.86, o.get('nez', 1)), 'nezl': max(.94, o.get('nezl', 1)), 'joue': min(1.08, o.get('joue', 1)), 'menton': float(np.clip(o.get('menton', 1), 1.0, 1.14)), 'age': 0}
    v = _vis(o); SEXE_[0] = 'm' if v['homme'] or v['rond'] else 'f'; _corps(v); TETE_[0] = v['g']; return v
HAU_ = dict(torse=.80, manche=.79, jambe=.03); PLIS_ = dict(torse=1.15, manche=1.25, jambe=1.25); GR_ = zlib.crc32(('plis'+NOM).encode())
def plis_(nom, X, Y, Z, cx=0., cy=.004, q=1, sexe=None):   # les plis du vrai tissu, en creux et en bosses ; q=-1 : l'autre côté, retourné ; chacun les siens
    H = _hb((sexe or _sx())+'_p_'+nom).astype('f4'); X, Y, Z = np.broadcast_arrays(X, Y, Z); a = (np.arctan2(Y-cy, q*(X-cx))/(2*pi)*96) % 96; m = GR_ >> (3 if q > 0 else 5); a = (-a) % 96 if nom == 'torse' and m & 1 else a; dz = ((m >> 1) % 7-3)*.006 if nom != 'torse' else 0
    H = np.concatenate([H, H[:, :1]], 1); return PLIS_[nom]*map_coordinates(H, [np.clip((Z+dz-HAU_[nom])/.004, 0, len(H)-1), a], order=1, mode='nearest')
_tronc9, _tronch, _buste = tronc9, tronch, buste_
def tronc9(m, femme, ep, gros=1., ventre=0., zbas=.98, hanche=1., te=None, pli=1., teint=None, poids=wT, n=(9000, 2300), pau=0.):
    BAS_[0] = zbas+.022 if m != 'peau' and .90 <= zbas < .97 else 9.
    G.objet('buste'); g = Glaise((-.33, -.30, zbas-.03), (.33, .25, 1.50), P_(.0042, .0062)); gc = CORPS['gros']; gt = gros*gc**1.15; gh = gros*gc**.55; f = .93 if femme else 1.; ha = hanche*gc**.8
    if femme: g.ell((0, .006, 1.235), (.140*f*gh, .099*gt**.8, .150), .01); g.ell((0, .002, 1.06), (.119*f*gt, .092*gt, .130), .06)
    else: g.ell((0, .006, 1.235), (.147*gh, .101*gt**.8, .165), .01); ta = .121 if hanche < .96 else .131; g.ell((0, .002, 1.05), (ta*gt, ta*.735*gt, .150), .07)
    if zbas < 1.0: g.ell((0, .010, .920), (.146*ha, .108*ha, .110), .06)
    if zbas < .85: g.cone((0, .010, .90), (0, .012, zbas-.02), .135*ha, .150*ha, .05)
    v_ = max(ventre, (gc-1.07)*4.2 if gc > 1.07 and not femme else 0)
    if v_: g.ell((0, -.040, 1.045), (.118*gt, .090+.050*v_, .115), .07)
    ep2 = ep*.80
    for q in S2:   # l'épaule : le trapèze qui descend, puis l'arrondi
        g.cone((q*.026, .016, 1.420), (q*ep2, .006, 1.358+pau), .044, .042+pau*.5, .05)
        if femme: g.ell((q*.055, -.066, 1.222), (.052, .042*gc, .050), .045)
        else: g.ell((q*.058, -.052, 1.290), (.066, .034, .062), .07)
    g.ell((0, -.018, 1.375), (.072, .050, .050), .03); g.ell((0, .046, 1.392), (.066, .040, .050), .03)
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); g.D = np.maximum(g.D-pli*plis_('torse', X, Y, Z, sexe='f' if femme else 'h')*sm((1.42-Z)/.06)*(1-.80*np.exp(-((Y-.006)/.045)**2)*(np.abs(X) > .06)), zbas-Z).astype('f4')
    if TUCK_[0]: g.D = (g.D+.022*sm((1.045-Z)/.035)).astype('f4'); TUCK_[0] = 0; BAS_[0] = 9.
    if zbas == 1.0: g.D = (g.D+.011*sm((1.056-Z)/.030)).astype('f4')   # rentré sous la ceinture
    if m and m != 'peau': g.D = np.maximum(g.D, np.where(Z > 1.36, .0615-np.hypot(X, (Y-.010)*1.06), -1.)).astype('f4')   # l'encolure, nette
    if te is not False:
        with os_('buste', poids, teint): peau(g, m, N_(*n), 1)
    return g
def tronch(m, _, ep, gros=1., ventre=0., zbas=.98, hanche=1., poids=wT, n=(9000, 2300), pau=0., teint=None, pli=1.): return tronc9(m, False, ep, gros, ventre, zbas, hanche, None, pli, teint, poids, n, pau)
def buste_(ep, m, femme=True, gros=1.): TUCK_[0] = 1; return tronc9(m, femme, ep, gros, 0, .92, .92, None, .8, None, lambda V: (IO['bassin'], sm((1.02-V[:, 2])/.12)), (8000, 2100))
def _manche(q, ep, z1, fin, large, pau, zh=1.45):   # le deltoïde, le coude, le poignet
    sx = q*ep; a = Glaise((sx-.115, -.11, z1-.02), (sx+.115, .11, zh), P_(.0036, .0054)); L = large*CORPS['gros']**.6*(1 if _sx() == 'h' else .94)
    a.ell((sx-q*.024, .005, 1.346+pau), (.057*L**.5, .055*L**.5, .050), .02); a.cone((sx-q*.003, .003, 1.325), (sx, .005, 1.05), .0475*L, .0410*L, .03); a.cone((sx, .005, 1.05), (sx, 0, z1-.02), .0410*L, (fin or .034)+.005, .04); X, Y, Z = np.meshgrid(*a.ax, indexing='ij', sparse=True)
    a.D = np.maximum(a.D-plis_('manche', X, Y, Z, sx, .002, q)*sm((1.36-Z)/.08)*min(1.4, L), z1-Z).astype('f4'); return a
def manche9(q, ep, m, z1=.812, fin=.030, large=1., teint=None, pau=0., bord=None):
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_); wc = lambda V, b_=b_: (IO['avant%d' % b_], sm((1.085-V[:, 2])/.080)); a = _manche(q, ep, z1, fin, large, pau)
    with os_('bras%d' % b_, wc, teint):
        peau(a, m, N_(6000, 1500), 1); r = fin+.0055
        nappe([[(sx+(r+e)*cos(a_), (r+e)*sin(a_), z) for a_ in np.linspace(0, 2*pi, F_(25, 13))] for z, e in ((z1+.030, -.001), (z1+.028, .0022), (z1-.004, .0018), (z1-.006, -.006))], bord or m, double=True, vers='dehors')
def _brasnu(q, ep, zh, zb, grosse=1.):   # l'avant-bras, la main : l'anatomie, entre deux hauteurs
    s = _sx(); V = _hb(s+'_bras_V').astype(float); F = _hb(s+'_bras_F'); c = V[F][:, :, 2]; k = (c.min(1) < zh)&(c.max(1) > zb); u, f = _garde(V, F[k]); V = V[u]*A_([q, 1, 1])*A_([grosse, grosse, 1])
    if q < 0: f = f[:, ::-1]
    if not FOU and not LEG: V, T, _ = _sousdiv(V, f, np.zeros((len(V), 1)), 1)
    else: V, T, _ = _sousdiv(V, f, np.zeros((len(V), 1)), 0 if not FOU else -.30)
    V[:, 0] += q*ep; return V, T
def _tmain(q, ep):
    def t(P): T = np.ones((len(P), 3)); T *= 1-(.20*sm((.700-P[:, 2])/.05))[:, None]*A_([0, .55, .45]); T *= (1+.03*np.sin(P[:, 2]*420+P[:, 1]*200)*np.sin(P[:, 1]*330))[:, None]; return T
    return t
def main_(q, ep, dz=0.):
    b_ = 0 if q < 0 else 1; G.objet('main%d' % b_); V, T = _brasnu(q, ep, .850, -1)
    with os_('avant%d' % b_, None, _tmain(q, ep)): G.add(V+A_((0, 0, dz)), T, 'peau', L=9, ang=180)
def bras9(q, ep, m, zc=1.17, large=1., teint=None, bord=None, homme=False):   # le bras nu, la manche courte
    b_ = 0 if q < 0 else 1; sx = q*ep; G.objet('bras%d' % b_); zc = min(zc, 1.195); V, T = _brasnu(q, ep, 1.27, .846)
    with os_('bras%d' % b_, lambda V, b_=b_: (IO['avant%d' % b_], sm((1.085-V[:, 2])/.080))): G.add(V, T, 'peau', L=9, ang=180)
    p0 = PLIS_['manche']; PLIS_['manche'] = 0 if m == 'peau' else p0; a = _manche(q, ep, zc, 0, large*(1.05 if m != 'peau' else 1.0), 0); PLIS_['manche'] = p0
    with os_('bras%d' % b_, None, teint): peau(a, m, N_(2800, 800), 1); bord is not False and lisr([_tour1(a, sx, t, zc+.003) for t in np.linspace(0, 2*pi, F_(25, 13))], .0026, bord or m, 5, 1)
def _tour1(a, sx, t, z):   # le bord de la manche dans la direction t
    r = np.linspace(.01, .10, 91); i = [int(round((z-a.mn[2])/a.pas))]; P = np.stack([(sx+r*cos(t)-a.mn[0])/a.pas, (r*sin(t)-a.mn[1])/a.pas, np.full(91, i[0]+1.)]); d = map_coordinates(a.D, P, order=1, mode='nearest'); w = np.where(d < 0)[0]; e = r[w[-1]] if len(w) else .05; return (sx+e*cos(t), e*sin(t), z)
def _avant(q, ep):   # l'avant-bras nu, la manche retroussée
    b_ = 0 if q < 0 else 1; sx = q*ep; V, T = _brasnu(q, ep, 1.028, .846)
    with os_('avant%d' % b_): G.add(V, T, 'peau', L=9, ang=180); [lisr([(sx+(.0445+.0015*k)*cos(a), .003+(.0445+.0015*k)*sin(a), 1.022-.013*k) for a in np.linspace(0, 2*pi, F_(25, 13))], .0080, 'ton', 6, 2) for k in (0, 1, 2)]
def manche(q, ep, m, large=0., m2=None, bord=None, z1=.800, fin=.026):
    if large: return manche0_(q, ep, m, large, m2, bord, z1, fin)
    manche9(q, ep, m, z1, fin, 1.)
def jambes9(m, lx=.080, w=1., teint=None, zh=1.045, bas=.055, fin=.056, haut=True, pli=True, revers=None, fd=.02):   # le pantalon : une argile par jambe, coupée à mi-cuisse (deux paires d'os)
    zh = min(zh, BAS_[0]); G.objet('jambes'); gc = CORPS['gros']; w0 = w; w = w*gc**.7; wt = w0*gc; g = Glaise((-.27, -.24, bas-.03), (.27, .23, zh+.03), P_(.0046, .0066)); fe = _sx() == 'f'; g.ell((0, .008, .945), ((.146 if fe else .140)*w, .106*w, .085), .01); g.cone((0, .004, 1.0), (0, .002, zh+.02), (.104 if fe else .110)*wt, (.106 if fe else .113)*wt, .05)
    for q in S2: g.ell((q*.045, .058, .885), (.075*w, .064*w, .078), .05); g.cone((q*lx*.94, .004, .87), (q*lx, .001, .62), .078*w, .0640*w, .03); g.cone((q*lx, .001, .62), (q*lx, -.004, .455), .0640*w, .0560*w, fd); g.cone((q*lx, -.004, .455), (q*lx, .012, .28), .0560*w, max(fin, .0585*w), fd); g.cone((q*lx, .012, .28), (q*lx, .008, bas-.02), max(fin, .0585*w), fin, fd)
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); S_ = np.where(X >= 0, 1, -1)
    if pli: h = np.where(X >= 0, plis_('jambe', X, Y, Z, lx, .002, 1), plis_('jambe', X, Y, Z, -lx, .002, -1)); g.D = g.D-h*sm((.84-Z)/.10)*sm((np.abs(X)-.004)/.03)*(1-.75*np.exp(-((np.abs(X)-lx+.060)/.022)**2)*sm((Z-.35)/.1))
    if m in ('costume',) or w0 > 0 and fd < .01: pass
    g.D = np.maximum(np.maximum(g.D, bas-Z), Z-zh).astype('f4'); D = g.D
    def poids(V):   # une seule peau : le bassin et la cuisse en haut, la cuisse et le tibia en bas
        c = np.where(V[:, 0] >= 0, IO['cuisse1'], IO['cuisse0']); t = np.where(V[:, 0] >= 0, IO['tibia1'], IO['tibia0']); h = V[:, 2] > .61
        return np.where(h, IO['bassin'], c), np.where(h, c, t), np.where(h, sm((.90-V[:, 2])/.13)*np.maximum(sm(np.abs(V[:, 0])/.05+.15), sm((.80-V[:, 2])/.07)), sm((.485-V[:, 2])/.095))
    with os_('bassin', poids, teint): peau(g, m, N_(13000, 3600), 1)
    for q in S2:
        b_ = 0 if q < 0 else 1
        if revers:
            with os_('tibia%d' % b_): nappe([[(q*lx+(fin+e)*cos(a), .010+(fin+e)*sin(a), z) for a in np.linspace(0, 2*pi, F_(25, 13))] for z, e in ((bas+.034, .001), (bas+.033, .006), (bas-.002, .006), (bas-.004, -.004))], revers, double=True, vers='dehors')
    return g
# ——— les cheveux : la pâte n'est plus que le fond ; par-dessus, des milliers de mèches fines suivent les mêmes chemins
Glaise0 = Glaise
class Glaise(Glaise0):
    def __init__(s, *a): super().__init__(*a); s.chemins = []
    def meche(s, P, r, k=.004, n=5, creuse=False, plat=None):
        if not creuse: s.chemins.append((np.array(P, float), r if isinstance(r, (list, tuple)) else [r, r]))
        super().meche(P, r, k, n, creuse, plat)
def _peau(g, m, nf, lis=2, trie=None):   # comme peau, mais les cheveux ne laissent jamais le crâne les percer
    t = TETE_[0]
    if trie is not None or t is None or not str(m).startswith(('cheveu', 'argent', 'crepu', 'perruque')) or g.mn[2] < -.5: return _peau0(g, m, nf, lis, trie)
    V, F = g.peau(lis); V0 = np.array(V, float); V, F = reduire(V, F, nf); V = np.array(V, float); F = np.asarray(F); t0 = cKDTree(V0); dd, ii = t0.query(V); k = dd > .0030; V[k] = V0[ii[k]]   # l'allègement ne laisse pas de pointe
    fn = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); n = np.zeros_like(V); [np.add.at(n, F[:, i], fn) for i in range(3)]; n /= np.linalg.norm(n, axis=1)[:, None]+1e-12
    c = A_((0, .016, .024)); d = V-c; r = np.linalg.norm(d, axis=1); d /= r[:, None]+1e-9; ok = ((n*d).sum(1) > .25)&(V[:, 2] > -.01)&(r < .135)
    for i in np.where(ok)[0]:
        h = t.bvh.ray_cast(tuple(c+d[i]*.25), tuple(-d[i]))[3]
        if h is not None and 0 < .25-h+.0022-r[i] < .024: V[i] = c+d[i]*(.25-h+.0022)
    U_ = np.zeros(len(V)); bon = ok[F].all(1)&((fn*(V[F].mean(1)-c)).sum(1) > 0)
    for _ in range(3):   # une facette plate ne doit pas couper dans le crâne : on soulève ses trois coins
        T = V[F]; up = np.zeros(len(V))
        for q in ((1/3, 1/3, 1/3), (.5, .5, 0), (0, .5, .5), (.5, 0, .5)):
            C = T[:, 0]*q[0]+T[:, 1]*q[1]+T[:, 2]*q[2]-c; rc = np.linalg.norm(C, axis=1); dc = C/(rc[:, None]+1e-9)
            for j in np.where(bon&(rc < .135)&(C[:, 2] > -.02))[0]:
                h = t.bvh.ray_cast(tuple(c+dc[j]*.25), tuple(-dc[j]))[3]
                if h is not None and 0 < .25-h+.0010-rc[j] < .024: up[F[j]] = np.maximum(up[F[j]], .25-h+.0014-rc[j])
        up = np.minimum(up, .0075-U_); U_ += up
        if up.max() < 1e-5: break
        V += d*up[:, None]
    G.add(V, F, m, L=9, ang=80)
tot_court = lambda ch: max(np.linalg.norm(P[-1]-P[0]) for P, r in ch) < .05   # une moustache, un bouc : la courbe reste ronde
_peau0 = peau; CHEV = ('cheveu', 'argent', 'crepu', 'cheveu2', 'perruque')
def _nuance(m, n, k):
    if m+n not in MAT: MAT[m+n] = dict(MAT[m], c=tuple(float(min(1, x*k+(.004 if k > 1 else 0))) for x in MAT[m]['c'][:3]))
    return m+n
def peau(g, m, nf, lis=2, trie=None):
    ch = getattr(g, 'chemins', None)
    if trie is not None or m not in CHEV or not ch or len(ch) < 8: return _peau(g, m, nf, lis, trie)
    R = np.random.default_rng(GR_ % 9973); D0 = g.D.copy(); g.D = (g.D+.0012).astype('f4'); _peau(g, _nuance(m, 'd', .62), int(nf*(1 if FOU else .55 if not LEG else .95)), 3 if not FOU else lis); g.D = D0
    if FOU: return
    W = []; 
    for P, r in ch: L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); W.append(L*(max(r)**.5))
    W = A_(W); tot = N_(6400, 1700); sub = 4 if not LEG else 2; np_ = A_([max(2, (len(P)-1)*sub+1) for P, r in ch]); tot = min(tot, N_(34000, 6500)/max(1e-6, (W/W.sum()*np_).sum())); nb = R.poisson(W/W.sum()*tot); gr = {'': [], 'c': [], 'f': []}; ce = A_([0, .015, .02]); sub = 4 if not LEG or tot_court(ch) else 2
    def val(p): i = np.clip((p-g.mn)/g.pas, 0, A_(D0.shape)-1.001); return map_coordinates(D0, i.T, order=1)
    for (P, r), n_ in zip(ch, nb):
        if not n_: continue
        C = courbe([tuple(p) for p in P], sub) if len(P) > 1 else P; C = A_(C, float); t = np.linspace(0, 1, len(C)); ra = np.interp(t, np.linspace(0, 1, len(r)), r); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; o = C-ce; o -= (o*T).sum(1)[:, None]*T; o /= np.linalg.norm(o, axis=1)[:, None]+1e-9; b = np.cross(T, o)
        for _ in range(n_):
            a = R.normal()*.95; d = o*cos(a)+b*sin(a); e = R.uniform(.72, 1.18); wv = R.normal()*.0010; ph = R.random()*6; Q = C+d*(ra*e*(1-.25*t))[:, None]+b*(wv*np.sin(t*7+ph)*t)[:, None]; i0 = int(R.random()*.35*len(Q)); i1 = len(Q)-int(R.random()**2*.25*len(Q)); Q = Q[i0:i1]
            if len(Q) < 3: continue
            w = val(Q)
            if w[len(Q)//2] < -.014: continue
            if w.min() < .0004: gd = np.stack([val(Q+e)-val(Q-e) for e in np.eye(3)*g.pas], 1); gd /= np.linalg.norm(gd, axis=1)[:, None]+1e-9; Q = Q+gd*np.clip(.0007-w, 0, .02)[:, None]
            Q[-1] += T[min(i1, len(C))-1]*R.uniform(0, .006); k = R.random(); gr['c' if k < .22 else 'f' if k > .70 else ''].append((Q, R.uniform(.00055, .00115)*(1.9 if LEG else 1), d[i0:i1]+b[i0:i1]*R.normal()*.35))
    for n, L in gr.items():
        if L: brins(L, _nuance(m, n, 1.45 if n == 'c' else .74) if n else m, bout=.18)
# ——— les cols, la cravate, les revers
def encol9(b, m, r=.0055):   # le bord-côte, posé juste sur le bord de l'encolure
    P = []; z = np.linspace(1.36, 1.49, 131)
    for a in np.linspace(0, 2*pi, F_(37, 19)):
        x, y = .0632*cos(a), .010+.0597*sin(a); d = map_coordinates(b.D, [np.full(131, (x-b.mn[0])/b.pas), np.full(131, (y-b.mn[1])/b.pas), (z-b.mn[2])/b.pas], order=1, mode='nearest'); w = np.where(d < .0006)[0]; P.append([x*.985, .010+(y-.010)*.985, z[w[-1]] if len(w) else 1.43])
    P = A_(P); h = P[:-1, 2]; h = np.mean([np.roll(h, k) for k in range(-2, 3)], 0); P[:, 2] = np.r_[h, h[0]]
    with os_('buste'): lisr([tuple(p) for p in P], r, m, 6, 1)
def col9(m='lin', ouvert=True):   # le col de chemise : le pied, puis la tombée et ses deux pointes ; ouvert, ou serré sur la cravate
    A0 = .46 if ouvert else .06
    def f(q, u, t):   # u : du devant (0) à la nuque (1) ; t : le pied (-1..0), la tombée (0..1)
        a = -pi/2+q*(A0+(pi-A0)*u); po = (1-u)**3
        if t <= 0: return (.0615*cos(a), .010+.0600*sin(a)-.002*po, 1.474+.030*t-.012*po*(1 if not ouvert else 1.6))
        r = .0625+.028*t+.010*po*t; return (r*cos(a)+q*(.012*po*t), .010+(r-.002)*sin(a)-.004*po*t, 1.476-.046*t-.012*po*(1 if not ouvert else 1.6)-.024*po*t+.004*sin(pi*t))
    with os_('buste'): [nappe([[f(q, u, t) for u in np.linspace(0, 1, F_(18, 9))] for t in np.r_[np.linspace(-1, 0, 3), np.linspace(.12, 1, F_(6, 4))]], m, double=True, vers='dehors') for q in S2]
def cravate9(b, m, z0=1.06, e=.006):   # la cravate : la lame, le nœud en trapèze serré entre les pointes du col
    with os_('buste', wT):
        f = lambda x, t: A_(surf(b, x*(.0095+.026*(1-t)**.8*min(1, t*7+.10)), z0+(1.412-z0)*t, e+.0040*(1-x*x))); nappe([[tuple(f(x, t)) for x in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, F_(18, 9))], m, double=True, vers=(0, -1, 0))
        y = surf(b, 0, 1.405, 0)[1]-.006; K = lambda x, t, d: (x*(.0085+.0085*t), min(y, -.058)-d*(1-.6*x*x)-.004*sin(pi*t), 1.404+.036*t-.002*x*x)
        nappe([[K(x, t, .0095) for x in np.linspace(-1, 1, 7)] for t in np.linspace(0, 1, 5)], m, double=True, vers=(0, -1, 0)); nappe([[(x*(.0085+.0085*t), min(y, -.058)-.0095*(1-.6)*k, 1.404+.036*t-.002) for k in (0, 1)] for x in S2 for t in np.linspace(0, 1, 4)][:4], m, double=True); lisr([K(x, 1, .0065) for x in np.linspace(-1, 1, 5)], .0028, m, 6, 2)
_veste9 = veste9
def veste9(b, m, zbas, w=lambda z: .010, ep_=.0095, rev=None, teint=None, poids=wT, n=(8500, 2300), revn=1.):
    G.objet('buste'); d = _veste9(b, m, zbas, w, ep_, None, teint, poids, n, revn)
    if rev:
        zr, lar = rev; lar = lar*1.05
        def larg(t): return lar*(min(1, .10+t*1.30) if t < .74 else (1.0 if t < .80 else .70-.9*(t-.80)))   # le revers, son cran
        with os_('buste', wT, teint):
            for q in S2:
                nappe([[surf(d, q*max(.004, w(z_)+.001+larg(t)*u), z_, .0022+.0058*sin(pi*min(1, .12+.80*u))) for u in np.linspace(0, 1, F_(8, 5))] for t, z_ in ((t, zr+(1.414-zr)*t) for t in np.linspace(0, 1, F_(30, 15)))], m, double=True, vers=(0, -1, 0))
                lisr([surf(d, q*max(.004, w(z_)+.001+larg(t)), z_, .0030) for t, z_ in ((t, zr+(1.414-zr)*t) for t in np.linspace(0, .78, F_(16, 8)))], .0012, m, 5, 1)
        with os_('buste', None, teint):   # le col, couché sur les épaules
            def c_(a, t): po = min(1, max(0, -sin(a)))**2; r = .0690+.034*t; return (r*1.06*cos(a), .012+r*.96*sin(a), 1.474-.012*po-(.052-.006*po)*t**1.25+.007*sin(pi*t))
            nappe([[c_(a, t) for a in np.linspace(-pi/2+.70, 3*pi/2-.70, F_(34, 17))] for t in np.linspace(0, 1, F_(7, 4))], m, double=True, vers='dehors')
    return d
# ——— les vraies boucles : des milliers de tire-bouchons qui partent du crâne et retombent
def frises_(v, L=.075, n=900, ray=.0065, tours=2.4, tombe=.35, rec=0., masse=1., m='cheveu', bas=-.62):
    R = np.random.default_rng(GR_ % 9001); n = int(n*(.40 if LEG else 1)*(.20 if FOU else 1)); G.objet('tete')
    with dans_tete(v):
        c = Glaise0((-.21, -.20, -.24), (.21, .22, .24), P_(.0034, .0050)); c.ell((0, .018, .030), (.0855+L*.20, .1010+L*.20, .1000+L*.20), .01); X, Y, Z = np.meshgrid(*c.ax, indexing='ij', sparse=True); th = np.arctan2(Y-.018, X); c.D = c.D+.0045*np.sin(X*150+3*np.sin(Z*70))*np.sin(Y*140+2*np.sin(X*80))*np.sin(Z*150); vis = ((np.abs(X)/.066)**2.4+(np.abs(Z+.020)/(.094+rec))**2.4)**(1/2.4)-1   # le visage reste dégagé
        c.D = np.maximum(np.maximum(c.D, np.where(Y < .012, -vis*.055, -1.)), (bas*.13-Z)*.8+np.maximum(0, -Y-.0)*.0).astype('f4')
        with os_('tete'): _peau(c, _nuance(m, 'd', .50), N_(5200, 1500), 2)
        gr = {'': [], 'c': [], 'f': []}; k = 0; ph = R.random(n*4)*2*pi; zz = 1-(1-bas)*R.random(n*4)**1.15
        for i in range(n*4):
            if k >= n: break
            z = zz[i]; s_ = math.sqrt(max(0, 1-z*z)); d = A_((s_*cos(ph[i]), s_*sin(ph[i]), z)); p = A_((0, .018, .030))+d*A_((.084, .099, .099))
            if p[1] < .010 and (abs(p[0])/.063)**2.4+(abs(p[2]+.020)/(.092+rec))**2.4 < 1: continue
            k += 1; lo = L*R.uniform(.70, 1.15)*masse; e1 = np.cross(d, (.1, .2, 1.)); e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1); t = np.linspace(0, 1, F_(15, 9) if not FOU else 5); a0 = R.random()*6; to = tours*R.uniform(.8, 1.25)*(1 if R.random() < .5 else -1); ra = ray*R.uniform(.7, 1.3)
            ax_ = p+d*(lo*(t-.18*t*t))[:, None]+A_((0, 0, -1))*(tombe*lo*t**2)[:, None]+(e1*R.normal()+e2*R.normal())*(lo*.16*t)[:, None]
            if p[1] < .0: ax_[:, 1] += .30*lo*t*(p[2] < .05)
            for b_ in range(1 if FOU else 3 if not LEG else 2):   # chaque boucle : quelques cheveux collés
                q = a0+b_*.55; H = ax_+(e1*np.cos(to*2*pi*t+q)[:, None]+e2*np.sin(to*2*pi*t+q)[:, None])*(ra*np.minimum(1, t*4))[:, None]; no = (e1*np.cos(to*2*pi*t+q)[:, None]+e2*np.sin(to*2*pi*t+q)[:, None])+d*.6; u = R.random(); gr['c' if u < .25 else 'f' if u > .72 else ''].append((H, R.uniform(.0011, .0019)*(1.6 if LEG else 1)*(3 if FOU else 1), no))
        with os_('tete'):
            for n_, B in gr.items():
                if B: brins(B, _nuance(m, n_, 1.5 if n_ == 'c' else .70) if n_ else m, bout=.35)
_cheveux = cheveux
def cheveux(v, genre):
    if genre == 'boucles': return frises_(v, .072, 1700, .0075, 2.2, .45)
    return _cheveux(v, genre)
def perm9(v, L=.026, n0=250): return frises_(v, .034, 2000, .0050, 2.0, .15, masse=1.)
def frise9(v, L=.045, n0=230, rec=0., bas=-.30, r=.0088): return frises_(v, L*1.05, 1700, .0055, 2.2, .20, rec, 1., 'cheveu', min(-.35, bas))
_os_de = os_de
def os_de(*a, **k): I = _os_de(*a, **k); I['stature'] = round(CORPS['taille'], 3); return enfant_(I) if PETITS_ else I
_short9, _pan9 = short9, pan9
def short9(m, lx, z=.60, teint=None):
    global peau; h = BAS_[0]; p0 = peau
    def p1(g, *a): g.D = np.maximum(g.D, g.ax[2][None, None]-min(1.045, h)).astype('f4'); return p0(g, *a)
    peau = p1
    try: return _short9(m, lx, z, teint)
    finally: peau = p0
def pan9(m, z0=1.04, z1=.52, r0=.132, r1=.200, ferme=True, teint=None, amp=.006, yk=.80, n=(4200, 1000)):   # la ceinture cousue ferme le haut
    _pan9(m, z0, z1, r0, r1, ferme, teint, amp, yk, (n[0]*2, n[1]*2))
    with os_('bassin', None, teint): nappe([[((r0+e)*cos(a), .006+(r0+e)*yk*sin(a), z) for a in np.linspace(0, 2*pi, F_(49, 25))] for z, e in ((z0-.020, .000), (z0-.018, .0045), (z0+.004, .0045), (z0+.008, -.001), (z0+.006, -.034))], m, double=True, vers='dehors')

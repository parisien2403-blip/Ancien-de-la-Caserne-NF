# Les plantes de maman, en pots
for n, c in dict(terre='#b0623a', terreF='#8c4a2a', terreau='#33241a', faiB='#ece6d8', faiR='#c99a50', ve0='#3f7d34', ve1='#2f6a2a', ve2='#5a9a44', ve3='#24531f', ve4='#74ac4f', jau='#c9c46a', tigeV='#6b8f45', tigeB='#6d4f30').items(): mt(n, c, .35 if n[0] == 'v' else .15, .45 if n[0] in 'vj' else .8)
def pot(r, h, z=0, m='terre', mF='terreF', sou=1):
    if sou: lathe(0, 0, z, [(r*.95, 0), (r*1.08, .006), (r*1.14, .022), (r*1.10, .022), (r*1.02, .008), (0, .008)], mF, 32, L=9, ferme=False); z += .008; h -= .008
    lathe(0, 0, z, [(r*.68, 0), (r*.70, .004), (r*.92, h*.78), (r*.92, h*.80), (r*1.02, h*.81), (r*1.04, h*.84), (r*1.04, h*.97), (r*1.0, h), (r*.93, h), (r*.90, h*.86)], m, 36, L=9, ferme=False)
    nu = 26; nappe([[(k*r*.91*math.cos(a), k*r*.91*math.sin(a), z+h*.90+.006*math.sin(7*a+k*9)*k*(k < .95)) for a in np.arange(nu)*2*pi/nu] for k in (1, .75, .5, .25, .02)], 'terreau', ferme=True, vers=(0, 0, 1), L=9); return z+h*.90
def limbe(P, w, m, plat=None, creux=.15, nq=3, m2=None):   # une feuille le long d'une courbe P : sa largeur w(t)
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; c = np.asarray(plat if plat is not None else (0, 0, 1.), float); O = []
    for i in range(n): u = np.cross(T[i], c); u /= np.linalg.norm(u)+1e-9; v = np.cross(u, T[i]); ww = w(i/(n-1)); O.append([P[i]+u*ww*q+v*ww*creux*(abs(q)*2-.6) for q in np.linspace(-1, 1, nq)])
    O = np.array(O)
    if m2 is None: nappe(O, m, L=9, vers=c if abs(np.asarray(c)).sum() else None)
    else: [nappe(O[:, a:b], q, L=9, vers=c) for a, b, q in ((0, 2, m2), (1, nq-1, m), (nq-2, nq, m2))]
def penne(p, a, lon, el, tomb, n, lf, m, wf=.16, seuil=.12, arr=1.):   # une fronde : la nervure courbe, ses folioles par paires
    ca, sa = math.cos(a), math.sin(a); C = [(p[0]+ca*r, p[1]+sa*r, p[2]+z) for r, z in ((0, 0), (lon*.30, el*.72), (lon*.65, el), (lon, el-tomb))]; P = courbe(C, fi(8, 5)); tube(P, np.linspace(.0032, .0009, len(P)), 'tigeV', 5); s_ = np.linspace(0, 1, len(P)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    for i in range(n):
        t = seuil+(1-seuil)*(i+.5)/n; q = np.array([np.interp(t, s_, P[:, k]) for k in range(3)]); d = np.array([np.interp(t, s_, T[:, k]) for k in range(3)]); d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u)+1e-9; l = lf*math.sin(pi*min(1, .16+.84*t**.8))**.7*arr+.004; ha = np.cross(u, d)
        for s in S2: e = u*s*.93+d*.42; e = e/np.linalg.norm(e); f = [q, q+e*l*.5+ha*l*.10, q+e*l-np.array([0, 0, 1.])*l*.22]; wv = np.cross(e, ha); wv /= np.linalg.norm(wv)+1e-9; ww = l*wf; G.add([f[0]-wv*ww*.3, f[1]-wv*ww, f[2], f[1]+wv*ww, f[0]+wv*ww*.3, f[1]-ha*ww*.45], [np.array([[0, 1, 5], [1, 2, 5], [5, 2, 3], [4, 5, 3], [0, 5, 4]])], m[(i+(s > 0)) % len(m)], L=9)
# ---- la fougère sur sa sellette tournée
G.objet('fougere'); [lisr([(.0, 0, .10), (.09*math.cos(a), .09*math.sin(a), .095), (.17*math.cos(a), .17*math.sin(a), .035), (.215*math.cos(a), .215*math.sin(a), .014)], [.020, .022, .017, .020], 'noyerF', 12, 5) for a in (pi/2, pi/2+2*pi/3, pi/2+4*pi/3)]
lathe(0, 0, .06, [(.012, 0), (.030, .012), (.036, .035), (.022, .055), (.026, .075), (.044, .130), (.050, .190), (.036, .280), (.022, .330), (.030, .345), (.030, .358), (.020, .372), (.023, .46), (.034, .54), (.046, .575), (.060, .590), (.060, .600)], 'noyer', 30, L=9); lathe(0, 0, .655, [(.10, 0), (.185, .006), (.200, .014), (.203, .024), (.196, .031), (0, .031)], 'noyer', 44, L=9)
z = pot(.165, .19, .686, 'faiB', 'faiB', 0); tube([(.172*math.cos(a), .172*math.sin(a), .686+.166) for a in np.linspace(0, 2*pi, 40)], .003, 'faiR', 6); 0
for i in range(18):   # une guirlande peinte autour du cache-pot
    a = i*2*pi/18; r = .148; [boule((r+.001)*math.cos(a+d*.5), (r+.001)*math.sin(a+d*.5), .775+dz, .0075, ('faiR', 've0')[k], (1, 1, 1.2) if k == 0 else (1.2, 1.2, .6), 7, 5) for d, dz, k in ((0, 0, 0), (.15, .008, 1), (-.15, -.008, 1))]
nf = fi(46, 26)
for i in range(nf): a = i*2.39996; k = i/nf; penne((.03*math.cos(a), .03*math.sin(a), z-.005), a+RN.normal(0, .15), .16+.30*k+RN.uniform(-.03, .03), .40-.26*k+RN.uniform(-.03, .03), .06+.36*k, fi(24, 14), .060, ('ve0', 've2', 've4') if i % 3 else ('ve1', 've0', 've2'), .17 if not LEGER else .30)
[lisr([(.02*math.cos(a), .02*math.sin(a), z), (.035*math.cos(a), .035*math.sin(a), z+.10), (.05*math.cos(a), .05*math.sin(a), z+.145), (.066*math.cos(a), .066*math.sin(a), z+.135), (.060*math.cos(a), .060*math.sin(a), z+.118)], [.003, .0028, .003, .0035, .002], 've4', 6, 5) for a in (.5, 2.3, 4.4)]   # (les crosses qui se déroulent)
# ---- la langue de belle-mère : les lames zébrées, bordées de jaune
G.objet('sansev'); z = pot(.150, .24, 0, 'faiB', 'faiB'); tube([(.146*math.cos(a), .146*math.sin(a), .150) for a in np.linspace(0, 2*pi, 40)], .0025, 'faiR', 6); r = np.random.default_rng(5)
for i in range(17):
    a = i*2.39996; R0 = .022*math.sqrt(i+.5); H = r.uniform(.34, .72)*(1-.025*i); pen = .10+.35*R0/.09; dx, dy = math.cos(a), math.sin(a); n = fi(26, 13); tw = r.uniform(-.9, .9); fa = a+r.uniform(-.8, .8)
    O_ = []
    for t in np.linspace(0, 1, n):
        w = .030*(.62+.75*t)*min(1, ((1-t)/.42))**.62+.0006; b = fa+tw*t; ux, uy = -math.sin(b), math.cos(b); c = np.array([dx*(R0+pen*H*t*t*.55), dy*(R0+pen*H*t*t*.55), z-.01+H*t]); O_.append([c+np.array([ux*w*q-math.cos(b)*w*.45*(abs(q)-.3), uy*w*q-math.sin(b)*w*.45*(abs(q)-.3), 0]) for q in (-1, -.80, -.35, 0, .35, .80, 1)])
    O_ = np.array(O_); vv = (math.cos(fa), math.sin(fa), 0); nappe(O_[:, :2], 'jau', L=9, vers=vv); nappe(O_[:, 5:], 'jau', L=9, vers=vv); [nappe(O_[k:k+2, 1:6], ('ve3', 've1', 've2')[(k*2+i) % 3 if (k+i) % 5 else 2], L=9, vers=vv) for k in range(n-1)]
# ---- le petit palmier : le stipe écailleux, les palmes arquées
G.objet('palmier'); z = pot(.19, .30, 0, 'terre', 'terreF'); st = courbe([(0, 0, z-.02), (.008, .004, z+.22), (-.006, 0, z+.45), (0, 0, z+.62)], 6); lt = fi(19, 11); [lathe(*[np.interp(k/lt, np.linspace(0, 1, len(st)), st[:, q]) for q in range(3)], [(.030-.006*k/lt, 0), (.036-.007*k/lt, .020), (.030-.006*k/lt, .042)], ('tigeB', 'terreF')[k % 2], 14, L=9, ferme=False) for k in range(lt)]
zt = z+.61; (mt('paille2', '#a5824e', .05, .9), [tube([(.026*math.cos(a), .026*math.sin(a), zt-.06+.05*math.sin(a*3)), (.034*math.cos(a+.3), .034*math.sin(a+.3), zt-.02), (.024*math.cos(a+.7), .024*math.sin(a+.7), zt+.05)], .0018, 'paille2', 4) for a in np.arange(26)*.7])
for i in range(17): a = i*2.39996; k = i/16; penne((.012*math.cos(a), .012*math.sin(a), zt), a, .22+.27*k, .46-.26*k, .02+.36*k, fi(26, 15), .165, ('ve1', 've0', 've3') if i % 2 else ('ve0', 've2', 've1'), .055 if not LEGER else .10, .16)
# ---- le pot de géraniums
for n, c in dict(ge0='#d8242f', ge1='#ec4652', ge2='#b3141f', zon='#5e3f28', pe0='#7a3fb8', pe1='#935ad0', pe2='#5f2c98', etam='#f3cf3c', bouG='#8fae5a').items(): mt(n, c, .12, .6)
G.objet('geranium'); z = pot(.104, .145, 0, 'terre', 'terreF')
def ronde_(p, d, r, m, zone=None, lob=5):   # une feuille ronde festonnée, plissée, sa zone brune
    d = np.asarray(d, float); d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u)+1e-9; n = np.cross(u, d); n = n if n[2] > 0 else -n; nu = fi(26, 16); O = []
    for k in (.02, .45, .68, 1.): O.append([np.asarray(p)+(d*math.cos(a)+u*math.sin(a))*r*k*(1+(.09*math.cos(lob*2*a))*(k > .9)-.38*math.exp(-((a-pi)/.32)**2)*(k > .4))+n*r*(.20*k*k+.07*math.cos(lob*2*a)*k*k) for a in np.linspace(0, 2*pi, nu, endpoint=False)])
    O = np.array(O); [nappe(O[a:b], q, ferme=True, vers=n, L=9) for a, b, q in (((0, 2, m), (1, 3, zone or m), (2, 4, m)))]
for i in range(fi(34, 24)):
    a = i*2.39996; k = (i+.5)/fi(34, 24); R_ = .035+.115*k; h = .155*(1-.72*k*k)+.02; e = np.array([R_*math.cos(a), R_*math.sin(a), z+h]); lisr([(.02*math.cos(a), .02*math.sin(a), z), (R_*.55*math.cos(a), R_*.55*math.sin(a), z+h*.75), tuple(e)], [.0030, .0022, .0014], 'tigeV', 5, 4); ronde_(e, (math.cos(a), math.sin(a), .25-.5*k), .030+.010*math.sin(i*1.9)**2, ('ve0', 've2', 've4')[i % 3], ('zon', 've3')[i % 2])
for i, (x, y, h) in enumerate(((0, -.02, .245), (.065, .02, .215), (-.066, .015, .222), (.02, .075, .20), (-.025, -.082, .185), (.085, -.055, .165), (-.090, -.045, .155))):
    lisr([(x*.2, y*.2, z), (x*.7, y*.7, z+h*.55), (x, y, z+h)], [.0032, .0026, .0022], 'bouG', 6, 4); nb = fi(26, 14)
    for j in range(nb):
        ph = math.acos(1-1.45*(j+.5)/nb); th = j*2.39996; n_ = np.array([math.sin(ph)*math.cos(th), math.sin(ph)*math.sin(th), math.cos(ph)]); q = np.array([x, y, z+h])+n_*.027; tube([(x, y, z+h), tuple(q)], .0008, 'bouG', 4); u = np.cross(n_, (.3, .5, .81)); u /= np.linalg.norm(u); v = np.cross(n_, u); m = ('ge0', 'ge1', 'ge0', 'ge2')[(i+j) % 4]
        V = [q]; F = []
        for p in range(5): a = p*2*pi/5+j; e = u*math.cos(a)+v*math.sin(a); s = np.cross(n_, e); b0 = len(V); V += [q+e*.0055-s*.0042+n_*.002, q+e*.0112-s*.0030+n_*.0012, q+e*.0112+s*.0030+n_*.0012, q+e*.0055+s*.0042+n_*.002]; F.append([0, b0, b0+1, b0+2, b0+3])
        G.add(V, [np.array(F)], m, L=9)
# ---- les violettes africaines
G.objet('violettes'); z = pot(.082, .105, 0, 'faiB', 'faiB')
for i in range(20): a = i*2.39996; k = (i+.5)/20; R_ = .030+.068*k; e = (R_*math.cos(a), R_*math.sin(a), z+.028*(1-k)+.012); lisr([(0, 0, z), (R_*.6*math.cos(a), R_*.6*math.sin(a), z+.026), e], .0022, 'tigeV', 5, 3); ronde_(e, (math.cos(a), math.sin(a), .10-.35*k), .026, ('ve3', 've1', 've0')[i % 3], None, 3)
for i in range(15):
    a = i*2.39996; R_ = .013*math.sqrt(i+.3); q = np.array([R_*math.cos(a), R_*math.sin(a), z+.066-.22*R_+.006*math.sin(i*2.2)]); n_ = np.array([math.cos(a)*R_*14, math.sin(a)*R_*14-.35, 1.]); n_ /= np.linalg.norm(n_); lisr([(0, 0, z), (q[0]*.6, q[1]*.6, z+.035), tuple(q)], .0013, 'bouG', 5, 3); u = np.cross(n_, (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(n_, u)
    for p in range(5): b = p*2*pi/5+.3*i; e = u*math.cos(b)+v*math.sin(b); s = np.cross(n_, e); L_ = .0165 if p > 1 else .0125; nappe([[q+e*L_*t+s*L_*.62*math.sin(pi*min(1, .12+.80*t))*w+n_*(.004*t*t+.0015*(p % 2)-.002*abs(w)*t) for w in (-1, 0, 1)] for t in (.05, .35, .7, .92, 1.)], ('pe0', 'pe1', 'pe2')[(i+p) % 3 if p < 2 else i % 2], vers=n_, L=9)
    [boule(*(q+u*d*.0022+n_*.003), .0020, 'etam', nu=6, nv=4) for d in S2]
SANS = (); CIBLES = dict(fougere=.38, sansev=.38, palmier=.38, geranium=.36, violettes=.36)

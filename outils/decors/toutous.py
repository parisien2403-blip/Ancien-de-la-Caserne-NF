"""(10.605) Les chiens que l'on promène en laisse : cinq races, modelées en volumes fondus (surface implicite), couleurs au sommet.
   python toutous.py <sortie.bin>      -> un seul fichier : en-tête JSON (races, os, pièces), puis positions, normales, couleurs, indices.
   Repère : x à gauche du chien, y vers le haut, z vers le museau ; l'origine sous les épaules, au sol. Pièces rigides : corps, tete, queue, et pour chaque patte le haut et le bas."""
import sys, json, struct, numpy as np
from skimage.measure import marching_cubes
rg = np.random.default_rng(7); TB = rg.random((32, 32, 32))
def bru(P):
    i = np.floor(P).astype(int); f = P-i; f = f*f*(3-2*f); a = lambda x, y, z: TB[(i[..., 0]+x) % 32, (i[..., 1]+y) % 32, (i[..., 2]+z) % 32]; m = lambda u, v, t: u+(v-u)*t
    return m(m(m(a(0,0,0), a(1,0,0), f[..., 0]), m(a(0,1,0), a(1,1,0), f[..., 0]), f[..., 1]), m(m(a(0,0,1), a(1,0,1), f[..., 0]), m(a(0,1,1), a(1,1,1), f[..., 0]), f[..., 1]), f[..., 2])-.5
def cap(P, a, b, r0, r1): a, b = np.array(a, float), np.array(b, float); u = b-a; t = np.clip((P-a)@u/(u@u+1e-12), 0, 1); return np.linalg.norm(P-a-t[..., None]*u, axis=-1)-(r0+(r1-r0)*t)
def ell(P, c, r, rot=None):
    q = P-np.array(c, float)
    if rot is not None: q = q@rot
    k = q/np.array(r, float); n = np.linalg.norm(k, axis=-1); return (n-1)*min(r)*1.0
def uni(k, *D):
    d = D[0]
    for e in D[1:]: h = np.clip(.5+.5*(e-d)/k, 0, 1); d = e+(d-e)*h-k*h*(1-h)
    return d
def rx(a): c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def rz(a): c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def peau(f, lo, hi, pas, poil=None):
    lo, hi = np.array(lo), np.array(hi); n = np.ceil((hi-lo)/pas).astype(int)+1; A = [lo[i]+np.arange(n[i])*pas for i in range(3)]; P = np.stack(np.meshgrid(*A, indexing='ij'), -1)
    g = (lambda Q: f(Q)-poil(Q)) if poil else f; V, F, _, _ = marching_cubes(g(P), 0, spacing=(pas,)*3); V = V+lo; e = 6e-4
    N = np.stack([g(V+np.eye(3)[i]*e)-g(V-np.eye(3)[i]*e) for i in range(3)], -1); N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-9
    fn = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); mal = (fn*N[F].mean(1)).sum(1) < 0; F[mal] = F[mal][:, ::-1]; return V, N, F
hx = lambda c: np.array([int(c[i:i+2], 16)/255 for i in (1, 3, 5)])**2.2   # (couleurs en lumière)
# H hauteur au garrot, L des épaules aux hanches, R la poitrine, T l'échelle de la tête, mu longueur du museau
RACES = dict(
  caniche =dict(H=.36, L=.27, R=.085, V=.062, p=.018, T=.88, mu=.085, mw=.021, ori='pompon', q='pompon', c='#e9e4da', c2='#f6f2ea', boucle=.012, cou=.13, col='#c02a3a'),
  teckel  =dict(H=.215, L=.37, R=.074, V=.062, p=.021, T=.86, mu=.098, mw=.024, ori='tombe', q='fine', c='#7a3f1c', c2='#a8622c', boucle=0, cou=.10, col='#2a5a3a'),
  westie  =dict(H=.27, L=.25, R=.092, V=.082, p=.028, T=.92, mu=.062, mw=.030, ori='droite', q='courte', c='#eeeae0', c2='#fbf8f0', boucle=.008, cou=.08, col='#2f4f8f', meche=1),
  labrador=dict(H=.56, L=.46, R=.128, V=.100, p=.034, T=1.36, mu=.092, mw=.043, ori='tombe', q='grosse', c='#c99a56', c2='#e6c88f', boucle=0, cou=.17, col='#7a2a1c'),
  beagle  =dict(H=.38, L=.32, R=.098, V=.080, p=.026, T=1.04, mu=.082, mw=.029, ori='tombe', q='levee', c='#a55a26', c2='#f4efe4', c3='#241a16', boucle=0, cou=.12, col='#b8862a'))
def chien(nom, q):
    H, L, R, Vr, p, T, mu = (q[k] for k in ('H', 'L', 'R', 'V', 'p', 'T', 'mu')); ya = H-R*.95; yh = H-Vr*1.05; bo = q['boucle']; fin = .0035*T
    if nom == 'caniche': poil = lambda P: bo*(.30-np.abs(bru(P*44)))*1.9
    elif bo: poil = lambda P: bo*1.7*bru(P*np.array([58, 20, 40]))
    else: poil = lambda P: .0022*bru(P*np.array([120, 120, 34]))+.0030*bru(P*22)
    cn = np.array([0, H-.015, .055*T+R*.25]); inc = q['cou']; ct = cn+np.array([0, inc*.86, inc*.50])   # le cou : du garrot à la nuque
    tr = [cap(np.zeros(1), (0,)*3, (0, 0, 1), 1, 1)] if 0 else None
    def corps(P):
        d = uni(.05*T, ell(P, (0, ya, -.02), (R*.86, R*1.08, R*1.25)), ell(P, (0, ya+.004, -L*.42), (Vr*.93, Vr*1.02, L*.42)), ell(P, (0, yh, -L), (Vr*.98, Vr*1.12, Vr*1.22)), cap(P, (0, ya+R*.15, R*.25), ct, R*.62, .050*T), cap(P, (0, ya+R*.08, -.02), (0, yh+Vr*.10, -L), R*.80, Vr*.90))
        for s in (1, -1): d = uni(.035*T, d, ell(P, (s*R*.60, ya-.02*T, .005), (R*.42, R*.95, R*.60)), ell(P, (s*Vr*.62, yh-.02*T, -L), (Vr*.52, Vr*1.12, Vr*.86)))
        if q.get('meche'): d = uni(.03, d, ell(P, (0, ya-R*.75, -L*.45), (R*.62, R*.55, L*.62)))   # la jupe de poil du westie
        if nom == 'caniche': d = uni(.02, d, ell(P, (0, ya+.012, .02), (R*1.18, R*1.28, R*1.45)))
        return d
    m = .06*T; pieces = {}; os = {}
    res = lambda a: a*(.65+.35*T)
    pieces['corps'] = peau(corps, (-R*1.6-.02, ya-R*1.9-.03, -L-Vr*1.6-.03), (R*1.6+.02, ct[1]+.07*T, max(ct[2], R*1.5)+.08*T), res(.0165), poil); os['corps'] = [0, 0, 0]
    # la tête, autour de la nuque : le crâne, le stop, le museau, les babines, les oreilles
    zc = .030*T; w = q['mw']; zm = zc+.052*T; yo = .012*T
    def tete(P):
        d = uni(.022*T, ell(P, (0, .020*T, zc), (.052*T, .050*T, .062*T)), cap(P, (0, -.002*T, zm-.01), (0, -.008*T, zm+mu*.80), w*1.18, w*.86)); d = uni(.012*T, d, cap(P, (0, -.021*T, zm), (0, -.022*T, zm+mu*.66), w*.80, w*.62))
        d = uni(.03*T, d, ell(P, (0, -.012*T, zc-.030*T), (.046*T, .05*T, .05*T)))
        for s in (1, -1):
            d = uni(.012*T, d, ell(P, (s*.024*T, .040*T, zc+.045*T), (.017*T, .012*T, .016*T))); d = -uni(.007*T, -d, np.linalg.norm(P-np.array([s*.0275*T, .024*T, zc+.0600*T]), axis=-1)-.0100*T)   # l'arcade, l'orbite
            if q['ori'] == 'tombe': d = uni(.008*T, d, ell(P, (s*.056*T, -.006*T, zc-.006*T), (.0095*T, .056*T, .030*T), rz(s*.20)))
            elif q['ori'] == 'droite': d = uni(.010*T, d, cap(P, (s*.034*T, .052*T, zc-.012*T), (s*.044*T, .098*T, zc-.012*T), .017*T, .004*T))
            else: d = uni(.012, d, ell(P, (s*.060*T, -.012*T, zc-.010*T), (.024*T, .056*T, .034*T)))
        if nom == 'caniche': d = uni(.018, d, ell(P, (0, .060*T, zc-.010*T), (.054*T, .046*T, .056*T)))
        if q.get('meche'): d = uni(.022, d, ell(P, (0, -.018*T, zm+.012*T), (.048*T, .040*T, .040*T)), ell(P, (0, .030*T, zc+.004*T), (.062*T, .050*T, .055*T)))
        return d
    lis = lambda P: poil(P)*np.clip((zm+mu*.10-P[..., 2])/.03, .12, 1); pieces['tete'] = peau(tete, (-.10*T, -.085*T, -.075*T), (.10*T, .13*T, zm+mu+.05*T), res(.0078), lis); os['tete'] = list(ct)
    # la queue
    bq = np.array([0, yh+Vr*.62, -L-Vr*.95])
    Q = dict(fine=([(0, 0, 0), (0, .02, -.10), (0, .055, -.20)], .015, .005), grosse=([(0, 0, 0), (0, -.03, -.13), (0, .02, -.30)], .030, .011), levee=([(0, 0, 0), (0, .07, -.05), (0, .17, -.045)], .017, .008), courte=([(0, 0, 0), (0, .05, -.018), (0, .10, -.012)], .024, .008), pompon=([(0, 0, 0), (0, .05, -.018), (0, .10, -.02)], .012, .011))[q['q']]
    def queue(P):
        A, r0, r1 = Q; d = uni(.02, cap(P, A[0], A[1], r0, (r0+r1)/2), cap(P, A[1], A[2], (r0+r1)/2, r1)); return uni(.012, d, ell(P, A[2], (.034, .036, .034))) if q['q'] == 'pompon' else d
    A = np.array(Q[0]); pieces['queue'] = peau(queue, A.min(0)-.055, A.max(0)+.055, res(.0115), poil); os['queue'] = list(bq)
    # les pattes : le bras et l'avant-bras, la cuisse et le jarret
    for av in (1, 0):
        yy, zz, rr = (ya-R*.30, .005, R) if av else (yh-Vr*.25, -L, Vr); g = yy*.50; bas = yy-g; e = R*.60 if av else Vr*.66
        for i, s in enumerate((1, -1)):
            k = ('av' if av else 'ar')+str(i); os[k+'h'] = [s*e, yy, zz]; os[k+'b'] = [0, -g, 0 if av else -.018*T]; ge = os[k+'b']
            haut = (lambda P: cap(P, (0, 0, 0), ge, p*1.55, p*1.04)) if av else (lambda P: uni(.02*T, cap(P, (0, 0, 0), (0, -g*.55, .024*T), Vr*.56, p*1.45), cap(P, (0, -g*.55, .024*T), ge, p*1.35, p*.98)))
            pieces[k+'h'] = peau(haut, (-Vr-.02, -g-.05*T-.01, -Vr-.05*T), (Vr+.02, Vr*.8+.02, Vr+.05*T), res(.0125), poil)
            zp = p*.85
            def basf(P, b=bas):
                d = cap(P, (0, 0, 0), (0, -b+p*.85, 0 if av else .010*T), p*1.02, p*.80); d = uni(.014*T, d, ell(P, (0, -b+p*.62, zp*.8+(0 if av else .010*T)), (p*1.16, p*.68, p*1.55)))
                for u in (-1, 0, 1): d = uni(.006*T, d, np.linalg.norm(P-np.array([u*p*.60, -b+p*.46, zp*1.75-abs(u)*p*.22+(0 if av else .010*T)]), axis=-1)-p*.44)   # les doigts
                d = np.maximum(d, -(P[..., 1]+b)) if 1 else d
                if nom == 'caniche': d = uni(.012, d, ell(P, (0, -b*.60, .002), (p*2.2, p*2.1, p*2.2)))
                if q.get('meche'): d = uni(.014, d, cap(P, (0, -b*.25, 0), (0, -b*.72, 0), p*1.25, p*1.35))
                return d
            pieces[k+'b'] = peau(basf, (-p*2.6-.01, -bas-.012, -p*2.8-.012), (p*2.6+.01, p*1.4+.01, p*3.4+.02), res(.0100), poil)
    # la robe
    c, c2, c3 = hx(q['c']), hx(q['c2']), hx(q.get('c3', '#1c1410')); noir = hx('#17110e'); rose = hx('#b8705e'); R_ = {}
    for n, (V, N, F) in pieces.items():
        o = np.array(os[n]); 
        if n[-1] == 'b' and n[:2] in ('av', 'ar'): o = o+np.array(os[n[:-1]+'h'])
        W = V+o; t = np.clip(.5+1.3*bru(W*9)+.6*bru(W*np.array([70, 70, 18])), 0, 1)[:, None]; ventre = np.clip(.45-N[:, 1:2]*.75, 0, 1)*np.clip((ya+R*.2-W[:, 1:2])/(R*1.2), 0, 1) if n == 'corps' else np.zeros((len(V), 1)); C = c*(.86+.24*t); C = C+(c2-C)*ventre*.8
        if nom == 'beagle':
            b = bru(W*11)*.05; sel = np.clip((W[:, 1]-(ya+R*.28)+b)/.012, 0, 1)*np.clip((.02-W[:, 2]+b)/.02, 0, 1); C = c*(.9+.2*t)
            if n == 'corps': bl = np.clip((W[:, 2]-.045+b*.8)/.018, 0, 1)+np.clip((ya-R*.25-W[:, 1]+b)/.016, 0, 1); C = C+(c3-C)*sel[:, None]; C = C+(c2-C)*np.clip(bl, 0, 1)[:, None]
            elif n == 'tete': li = np.clip((.011*T-np.abs(V[:, 0])+.02*np.clip(V[:, 2]-zm, 0, 1)+b*.1)/.005, 0, 1)*np.clip((V[:, 2]-zc+.02)/.02, 0, 1)+np.clip((V[:, 2]-zm-mu*.18)/.012, 0, 1)*(1-np.clip((np.abs(V[:, 0])-w*3)/.01, 0, 1)); C = C+(c2-C)*np.clip(li, 0, 1)[:, None]
            elif n == 'queue': C = C+(c2-C)*np.clip((V[:, 1]-.11)/.02, 0, 1)[:, None]
            else: C = C+(c2-C)*np.clip(((ya-R*.6) - W[:, 1]+b)/.02, 0, 1)[:, None]
        if nom == 'labrador': C = C+(c2-C)*(np.clip((ya-W[:, 1])/.35, 0, .55)[:, None] if n != 'tete' else np.clip((V[:, 2]-zm)/.12, 0, .5)[:, None])
        if nom == 'teckel': C = C+(c2-C)*(np.clip((bas+.03-W[:, 1])/.04, 0, .8)[:, None] if n not in ('corps', 'tete', 'queue') else (np.clip((V[:, 2]-zm)/.05, 0, .7)[:, None]*np.clip(-N[:, 1:2]*2+.4, 0, 1) if n == 'tete' else 0))
        if n == 'tete':
            for s in (1, -1): d = np.linalg.norm(V-np.array([s*.0275*T, .024*T, zc+.0600*T]), axis=1); C = C+(noir-C)*np.clip((.0150*T-d)/(.0045*T), 0, .85)[:, None]
            bou = np.exp(-((V[:, 1]+.0165*T)/(.0022*T))**2)*np.clip((V[:, 2]-zm-.01)/.02, 0, 1); C = C+(noir-C)*(bou*.8)[:, None]
            if q['ori'] == 'tombe': of = np.clip((np.abs(V[:, 0])-.050*T)/.008, 0, 1); C = C*(1-.22*of[:, None])
        ao = np.clip(.62+.38*(W[:, 1:2]/H)*1.2, .55, 1) if n not in ('tete',) else np.clip(1+N[:, 1:2]*.18, .78, 1); C = np.clip(C*ao, 0, 1); R_[n] = (V, N, F, C)
    yeux = [[s*.0285*T, .0235*T, zc+.0535*T, .0098*T] for s in (1, -1)]; nez = [0, .000*T, zm+mu*.80+w*.62, w*.50]
    colr = [list(cn+(ct-cn)*.62), float((.050*T+R*.62)/2*1.13), float(np.arctan2(inc*.50, inc*.86))]
    return dict(H=H, L=L, os={k: [round(float(x), 4) for x in v] for k, v in os.items()}, yeux=yeux, nez=nez, collier=colr, cc=q['col'], bas=float(bas)), R_
E_, tamp = {}, b''; Vs = Fs = 0
for nom, q in RACES.items():
    inf, P = chien(nom, q); inf['p'] = {}; nt = 0
    for k, (V, N, F, C) in P.items():
        v = V.astype('<f4').tobytes(); nn = np.concatenate([np.clip(np.round(N*127), -127, 127).astype('i1'), np.zeros((len(N), 1), 'i1')], 1).tobytes(); cc = np.concatenate([np.clip(np.round(C**(1/2.2)*255), 0, 255).astype('u1'), np.full((len(C), 1), 255, 'u1')], 1).tobytes(); f = F.astype('<u2').tobytes(); f += b'\0'*(-len(f) % 4); assert len(V) < 65536
        inf['p'][k] = [len(tamp), len(V), F.size]; tamp += v+nn+cc+f; nt += len(F)
    E_[nom] = inf; print(nom, nt)
j = json.dumps(E_, separators=(',', ':')).encode(); j += b' '*(-len(j) % 4); open(sys.argv[1], 'wb').write(struct.pack('<I', len(j))+j+tamp); print(len(tamp)//1024, 'Ko')

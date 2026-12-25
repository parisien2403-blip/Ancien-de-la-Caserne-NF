# La féerie des cinématiques : la lune (peinte), la Voie lactée (peinte), la Dame de la Lune (sculptée dans la glaise).   feerie.py <sortie> [lune] [ciel] [dame] [leger]
import sys, os, math, json, struct, gzip; import numpy as np; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); OUT = sys.argv[1]; Q = set(sys.argv[2:]); os.makedirs(OUT, exist_ok=True); pi = math.pi
def grille(p, g, rs): i = np.floor(p).astype(int); f = p-i; f = f*f*(3-2*f); T = rs; a = lambda dx, dy, dz: T[(i[..., 0]+dx) % 64, (i[..., 1]+dy) % 64, (i[..., 2]+dz) % 64]; m = lambda u, v, t: u+(v-u)*t; return m(m(m(a(0, 0, 0), a(1, 0, 0), f[..., 0]), m(a(0, 1, 0), a(1, 1, 0), f[..., 0]), f[..., 1]), m(m(a(0, 0, 1), a(1, 0, 1), f[..., 0]), m(a(0, 1, 1), a(1, 1, 1), f[..., 0]), f[..., 1]), f[..., 2])
TB = np.random.default_rng(3).random((64, 64, 64)); fbm = lambda P, o=6, k=.52: sum(grille(P*2.03**n+n*7.1, None, TB)*k**n for n in range(o))/sum(k**n for n in range(o))
if 'lune' in Q:
    from PIL import Image
    n = 1024; y, x = np.mgrid[0:n, 0:n]; X = (x+.5)/n*2-1; Y = 1-(y+.5)/n*2; r = np.hypot(X, Y); Z = np.sqrt(np.clip(1-r*r, 0, 1)); P = np.stack([X, Y, Z], -1); w = P+(np.stack([fbm(P*3+k*9, 5) for k in range(3)], -1)-.5)*.62
    MER = [(-.36, .52, .30, 1.), (-.60, .18, .34, .95), (-.42, .02, .22, .8), (.22, .46, .21, .95), (.34, .20, .23, 1.), (.58, .02, .17, .85), (.44, -.12, .13, .7), (.70, .36, .11, .9), (-.40, -.34, .15, .8), (-.12, -.30, .17, .75), (-.02, .78, .10, .5), (.05, .16, .10, .55), (-.14, .20, .12, .5)]   # les mers, à peu près à leur place
    mer = np.zeros((n, n))
    for a, b, s, f in MER: c = np.array([a, b, math.sqrt(max(0, 1-a*a-b*b))]); d = np.arccos(np.clip((w/np.linalg.norm(w, axis=-1, keepdims=True)) @ c, -1, 1)); mer = np.maximum(mer, f*np.clip((s-d)/.11+.15, 0, 1))
    mer = mer*(.80+.4*(fbm(P*7, 5)-.5)); H = (fbm(P*5, 7)-.5)*.030*(1-.75*mer)+(fbm(P*22, 4)-.5)*.007; alb = .80+.26*(fbm(P*4+5, 6)-.5)-.40*mer+.10*(fbm(P*30, 3)-.5); R = np.random.default_rng(8)
    CR = [(.03, -.70, .052, 1.), (-.35, .16, .040, .9), (-.62, .14, .026, .8), (-.08, -.60, .03, .2), (.20, -.52, .05, .1), (-.22, -.86, .07, .1), (.0, -.86, .05, .1), (.55, -.42, .045, .15), (.42, -.70, .05, .1), (-.72, .38, .022, .9), (.80, -.10, .03, .3)]
    for _ in range(900):
        a, u = R.uniform(0, 2*pi), math.sqrt(R.random())*.985; q = (u*math.cos(a), u*math.sin(a)); s = .0045/(R.random()**.62+.055); s = min(s, .05); m = mer[min(n-1, int((1-q[1])/2*n)), min(n-1, int((q[0]+1)/2*n))]
        if m > .4 and (s > .012 or R.random() < .6): continue
        CR.append((*q, s, .5 if R.random() < .05 else 0))
    for a, b, s, ray in CR:
        c = np.array([a, b, math.sqrt(max(0, 1-a*a-b*b))]); L = s*(24 if ray > .5 else 3.2); i0, i1 = max(0, int((1-b-L)/2*n)), min(n, int((1-b+L)/2*n)+1); j0, j1 = max(0, int((a-L+1)/2*n)), min(n, int((a+L+1)/2*n)+1); W = P[i0:i1, j0:j1]
        if not W.size: continue
        d = np.linalg.norm(W-c, axis=-1)/s; H[i0:i1, j0:j1] += s*.24*(np.where(d < 1, (d**2-1)*.8, 0)+np.exp(-((d-1)*4.2)**2)*.62)+(s*.10*np.exp(-(d*5)**2) if s > .035 else 0); alb[i0:i1, j0:j1] += .07*np.exp(-(d*1.1)**4)*(ray > 0)
        if ray:
            e = np.cross(c, (0, 1, 0)); e /= np.linalg.norm(e); f = np.cross(e, c); t = np.arctan2((W-c) @ f, (W-c) @ e); st = sum(np.clip(np.cos((t-R.uniform(0, 2*pi))*1.), 0, 1)**R.uniform(60, 700)*R.uniform(.4, 1.) for _ in range(26)); alb[i0:i1, j0:j1] += ray*(.20*st*np.exp(-d*.12)+.16*np.exp(-d*.55))*(d > .8)*(.7+.6*(fbm(W*26, 3)-.2))
    gx = (np.roll(H, -1, 1)-np.roll(H, 1, 1))*n/4; gy = (np.roll(H, 1, 0)-np.roll(H, -1, 0))*n/4; N = P-np.stack([gx, gy, 0*gx], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); l = np.array([-.36, .30, .88]); l = l/np.linalg.norm(l); lum = np.clip(N @ l, 0, 1)/np.clip(.35+.65*(P @ l), .25, 1); I = np.clip(alb*(.34+.66*lum**.95)*(.72+.28*np.sqrt(Z)), 0, 1.2); I *= .93/np.percentile(I[r < .95], 97); t = np.clip(mer, 0, 1)[..., None]*.5
    C = I[..., None]*((1-t)*np.array([1., .985, .945])+t*np.array([.90, .96, 1.06])); A = np.clip((1.-r)*n/2, 0, 1); Image.fromarray((np.clip(np.dstack([C, A]), 0, 1)*255+.5).astype('u1')).save(f'{OUT}/lune.webp', quality=88, method=6); print('lune', os.path.getsize(f'{OUT}/lune.webp')//1024, 'Ko')
if 'ciel' in Q:   # l'équirectangulaire de la nuit : le dégradé, la clarté de la ville à l'horizon, la Voie lactée et ses poussières sombres (les étoiles nettes sont dessinées à part)
    from PIL import Image
    h, w = 1024, 2048; y, x = np.mgrid[0:h, 0:w]; el = (.5-(y+.5)/h)*pi; az = (x+.5)/w*2*pi; P = np.stack([np.cos(el)*np.cos(az), np.sin(el), np.cos(el)*np.sin(az)], -1); s = np.clip(np.sin(el), 0, 1)[..., None]
    C = np.array([.013, .026, .070])*(1-s)+np.array([.004, .009, .030])*s; C = C+np.array([.034, .034, .056])*np.exp(-s*7)+np.array([.030, .020, .018])*np.exp(-s*20); e = P @ (np.array([.80, -.50, .33])/np.linalg.norm([.80, -.50, .33])); b = np.exp(-(e/.17)**2); f = fbm(P*5, 7); g = fbm(P*9+4, 6); so = np.clip((fbm(P*7+11, 6)-.50)*7, 0, 1)*np.exp(-(e/.075)**2)
    v = np.clip(b*(.30+1.5*(f-.32)), 0, 1.4)*(1-.80*so); C += v[..., None]*(np.array([.062, .066, .105])*(1-g[..., None])+np.array([.110, .080, .092])*g[..., None])*.95*np.clip(s*6, 0, 1); b_ = np.clip(-el/.16, 0, 1)[..., None]; C = np.where(el[..., None] < 0, C*(1-b_)+np.array([.010, .014, .030])*b_, C); C += np.random.default_rng(1).normal(0, .0012, C.shape); O = np.where(C < .0031308, C*12.92, 1.055*np.clip(C, 1e-6, 1)**(1/2.4)-.055)
    Image.fromarray((np.clip(O, 0, 1)*255+np.random.default_rng(2).random(O.shape)).clip(0, 255).astype('u1')).save(f'{OUT}/nuit.webp', quality=90, method=6); print('ciel', os.path.getsize(f'{OUT}/nuit.webp')//1024, 'Ko')
AN = 'ange' in Q
if AN: Q.add('dame')   # l'ange de la nuit de Noël : la même main, les paumes jointes, une robe de chœur, les cheveux plus courts
if 'dame' in Q:
    from glaise import Glaise, reduire; LG = 'leger' in Q; fi = lambda a, b: b if LG else a; S2 = (-1, 1); PV, PN, PW, PF, nv = [], [], [], [], [0]; r = np.random.default_rng(6)
    def normales(V, F): T = np.concatenate([F[:, :3], F[:, [0, 2, 3]]]) if F.shape[1] == 4 else F; n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, k], n) for k in range(3)]; return N/np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12), T
    def met(V, F, W, N=None): V = np.asarray(V, float); n, T = normales(V, np.asarray(F)); PV.append(V); PN.append(n if N is None else N); PW.append(np.asarray(W, float)); PF.append(T+nv[0]); nv[0] += len(V)
    # elle regarde vers -y ; 1,70 m, le cou long, la tête un peu penchée ; la main gauche sur l'épaule de son cavalier, la droite tenue au loin, dans la valse
    HT = np.array([.010, -.018, 1.555]); ca, sa = math.cos(.10), math.sin(.10); T3 = lambda p: HT+np.array([p[0]*ca+p[2]*sa, p[1], -p[0]*sa+p[2]*ca])
    g = Glaise((-.12, -.15, 1.33), (.14, .13, 1.70), fi(.0022, .0042)); rot = np.array([[ca, 0, -sa], [0, 1, 0], [sa, 0, ca]]).T; E = lambda c, q, k=.01, cr=False: g.ell(T3(c), q, k, cr, rot); M = lambda L, q, k=.004, n=5, cr=False, plat=None: g.meche([T3(p) for p in L], q, k, n, cr, plat)
    E((0, .012, .040), (.069, .083, .072), .02); E((0, -.022, -.004), (.052, .058, .070), .030); E((0, -.042, -.047), (.0315, .034, .033), .030); E((0, -.0665, -.0735), (.0105, .0115, .0105), .017)   # le crâne, l'ovale, la mâchoire, le menton
    [E((s*.036, -.047, -.012), (.018, .020, .018), .022) for s in S2]; [M([(s*.008, -.0780, .0235), (s*.024, -.0755, .0290), (s*.043, -.0600, .0215)], [.0008, .0010, .0008], .014) for s in S2]   # les pommettes, l'arcade
    [E((s*.0255, -.0770, .0085), (.0150, .0110, .0085), .008, True) for s in S2]; [E((s*.0250, -.0625, .0070), (.0130, .0125, .0098), .003) for s in S2]   # l'orbite, la paupière baissée
    M([(0, -.0765, .022), (0, -.0830, .004), (0, -.0935, -.0150)], [.0036, .0034, .0044], .010); E((0, -.0940, -.0170), (.0046, .0058, .0044), .005); [E((s*.0072, -.0855, -.0188), (.0038, .0056, .0036), .004) for s in S2]; [E((s*.0042, -.0905, -.0228), (.0020, .0034, .0016), .001, True) for s in S2]   # le nez fin, ses ailes
    M([(-.0165, -.0735, -.0405), (-.0050, -.0820, -.0368), (0, -.0822, -.0380), (.0050, -.0820, -.0368), (.0165, -.0735, -.0405)], [.0012, .0040, .0035, .0040, .0012], .003, 6); M([(-.0140, -.0745, -.0430), (0, -.0820, -.0462), (.0140, -.0745, -.0430)], [.0018, .0056, .0018], .003, 6); M([(-.0185, -.0730, -.0402), (0, -.0855, -.0412), (.0185, -.0730, -.0402)], [.0007, .0010, .0007], .001, 7, True)   # la bouche, un sourire à peine
    [M([(s*.066, .004, .012), (s*.0735, .013, .016), (s*.0720, .015, -.004), (s*.0655, .006, -.020)], [.005, .0065, .0060, .0045], .004, 5) for s in S2]; [g.ell(T3((s*.0675, .006, -.028)), (.0042, .0042, .0060), .002) for s in S2]   # les oreilles, une perle
    M([(0, .006, -.045), (-.003, .016, -.10), (-.010, .022, -.155), (-.016, .024, -.20)], [.034, .0290, .0310, .040], .03)
    V, F = g.peau(2); V, F = reduire(V, F, fi(26000, 7000)); VT = V; met(V, F, np.tile([0, 0, 0, 0], (len(V), 1)))
    b = Glaise((-.66, -.52, .92), (.40, .24, 1.50), fi(.0058, .0095)); B = lambda L, q, k=.02, n=6, plat=None: b.meche(L, q, k, n, False, plat)
    B([(.002, .008, 1.415), (.001, .008, 1.37)], [.024, .046], .045); b.ell((0, .006, 1.335), (.128, .070, .085), .05); b.ell((0, .004, 1.24), (.112, .074, .100), .05); [b.ell((s*.052, -.050, 1.268), (.050, .046, .052), .035) for s in S2]; b.ell((0, 0, 1.12), (.088, .064, .09), .06); b.ell((0, .004, 1.00), (.118, .092, .09), .06)   # le buste, la taille fine, la naissance des hanches (sous la robe)
    [B([(s*.02, -.030, 1.392), (s*.09, -.034, 1.400), (s*.150, -.004, 1.390)], [.007, .008, .006], .02) for s in S2]; [b.ell((s*.150, .006, 1.362), (.044, .042, .044), .035) for s in S2]
    if AN:   # les mains jointes devant le cœur, les coudes un peu ouverts
        for s in S2:
            B([(s*.155, .002, 1.360), (s*.215, -.040, 1.235), (s*.200, -.105, 1.140)], [.037, .031, .028], .03); B([(s*.200, -.105, 1.140), (s*.105, -.190, 1.205), (s*.024, -.232, 1.275)], [.028, .023, .0165], .02); b.ell((s*.0125, -.240, 1.318), (.0115, .024, .040), .008)
            for dy, l in ((-.018, .050), (-.006, .062), (.006, .060), (.017, .046)): B([(s*.0100, -.240+dy, 1.345), (s*.0078, -.243+dy, 1.345+l*.6), (s*.0050, -.246+dy*.8, 1.345+l)], [.0070, .0062, .0046], .005, 4)
            B([(s*.0130, -.222, 1.300), (s*.0120, -.206, 1.326), (s*.0070, -.200, 1.350)], [.0085, .0070, .0050], .008, 4)
    else:
        B([(.155, .002, 1.360), (.205, -.130, 1.290), (.196, -.215, 1.300)], [.038, .032, .030], .03); B([(.196, -.215, 1.300), (.165, -.330, 1.350), (.140, -.425, 1.392)], [.030, .025, .0175], .02); b.ell((.134, -.455, 1.398), (.024, .034, .0125), .015)   # le bras gauche, la main posée
        B([(-.155, .002, 1.360), (-.290, -.020, 1.330), (-.395, -.060, 1.310)], [.038, .032, .029], .03); B([(-.395, -.060, 1.310), (-.490, -.120, 1.365), (-.560, -.170, 1.415)], [.029, .024, .0165], .02); b.ell((-.580, -.186, 1.430), (.028, .020, .022), .014)   # le bras droit, tendu
        for i, (dx, l) in enumerate(((-.018, .040), (-.006, .048), (.006, .046), (.017, .038))): B([(.134+dx, -.478, 1.398), (.130+dx*1.3, -.478-l*.6, 1.396), (.128+dx*1.4, -.478-l, 1.384)], [.0068, .0062, .0045], .006, 4); B([(-.596-.004*i, -.196+dx*.6, 1.440-.007*i), (-.622-l*.3, -.206+dx, 1.448-.008*i), (-.630-l*.62, -.212+dx, 1.440-.011*i)], [.0068, .0062, .0045], .006, 4)
        B([(.112, -.450, 1.392), (.098, -.474, 1.384), (.094, -.494, 1.376)], [.0085, .0072, .0052], .008, 4); B([(-.574, -.206, 1.444), (-.584, -.222, 1.466), (-.592, -.230, 1.484)], [.0085, .0072, .0052], .008, 4)
    V, F = b.peau(2); V, F = reduire(V, F, fi(30000, 8000)); met(V, F, np.tile([0, 0, 0, 0], (len(V), 1)))
    def tissu(P, W, ferme=True): P = np.asarray(P, float); nj, ni = P.shape[:2]; j, i = np.mgrid[0:nj-1, 0:ni-(0 if ferme else 1)]; j, i = j.ravel(), i.ravel(); k = (i+1) % ni; met(P.reshape(-1, 3), np.stack([j*ni+i, j*ni+k, (j+1)*ni+k, (j+1)*ni+i], 1), W)
    # la robe : le bustier cœur et ses drapés, la taille ceinte, la grande jupe à godets, deux voiles par-dessus
    na = fi(220, 96); A = np.arange(na)*2*pi/na; ca_, sa_ = np.cos(A), np.sin(A)
    def buste(z): z_ = [.98, 1.05, 1.12, 1.19, 1.25, 1.29, 1.335]; return np.interp(z, z_, [.128, .108, .0935, .106, .119, .122, .121]), np.interp(z, z_, [.098, .078, .0705, .0785, .083, .079, .070]), np.interp(z, z_, [0, 0, .001, .020, .034, .030, .012])
    R_ = []; hb = 1.312+.020*np.abs(np.sin(A))**1.5*(sa_ < 0)*(1-np.exp(-(ca_/.16)**2))-.045*(sa_ > 0)*sa_-.016*np.exp(-(ca_/.13)**2)*(sa_ < 0)
    for t in np.linspace(0, 1, fi(44, 20)):
        z = 1.115+(hb-1.115)*t; q = np.array([buste(v) for v in z]); pl = .0028*np.sin(A*1+t*46+2.2*ca_)*np.sin(pi*min(1, t*1.05)); de = np.exp(-((np.abs(ca_)-.48)/.36)**2)*(sa_ < 0); R_.append(np.stack([ca_*(q[:, 0]+.007+pl), sa_*(q[:, 1]+.007+pl)-q[:, 2]*de, z], 1))
    R_.append(R_[-1]*[.965, .965, 1]+[0, 0, -.004]); w = np.zeros((len(R_)*na, 4)); w[:, 1] = 1; tissu(R_, w)
    def jupe(z0, z1, r0, r1, n, pl, ph, e=1.35, nt=fi(80, 34)):
        R_, W = [], []
        for t in np.linspace(0, 1, nt):
            rr = r0+(r1-r0)*t**e; am = pl*rr*min(1, t*3.2)*(.55+.45*t); f = np.cos(A*n+ph+.55*np.sin(A*3+ph))+.35*np.cos(A*(n*2+1)+ph*2); x = 1+am/rr*f; R_.append(np.stack([ca_*rr*x*1.06, sa_*rr*x*(.80+.20*min(1, t*2)), np.full(na, z0+(z1-z0)*t)-(.022*np.cos(A*n+ph)+.035*np.sin(A*2+ph))*t**3], 1)); W.append(np.stack([np.full(na, t), np.ones(na), np.full(na, ph/7), np.zeros(na)], 1))
        tissu(R_, np.concatenate(W))
    if AN:
        jupe(1.128, -.16, .088, .40, 13, .085, 0., 1.15); jupe(1.126, .16, .092, .33, 9, .085, 2.1, 1.05, fi(60, 26))
        C_ = [(1.262, .127, .088, .012), (1.300, .134, .092, .022), (1.345, .172, .084, .014), (1.378, .166, .074, .004), (1.402, .118, .066, -.002), (1.420, .072, .058, -.004), (1.434, .054, .050, -.002), (1.437, .050, .047, -.002)]; tissu([np.stack([ca_*(a+.0022*np.sin(A*16+i)), sa_*(b_+.0022*np.sin(A*16+i))-d*np.exp(-((np.abs(ca_)-.48)/.40)**2)*(sa_ < 0), np.full(na, z)], 1) for i, (z, a, b_, d) in enumerate(C_)], np.tile([0, 1, .9, 0], (len(C_)*na, 1)))
        for s in S2:   # les longues manches, évasées au poignet
            P_ = np.array([(s*.085, .002, 1.392), (s*.132, .003, 1.376), (s*.172, -.008, 1.330), (s*.211, -.040, 1.240), (s*.203, -.095, 1.158), (s*.165, -.140, 1.158), (s*.105, -.185, 1.198), (s*.058, -.214, 1.236)]); r_ = [.040, .062, .060, .052, .050, .058, .072, .084]; m_ = fi(40, 20); U_ = np.arange(m_)*2*pi/m_; D_ = np.gradient(P_, axis=0); D_ /= np.linalg.norm(D_, axis=1, keepdims=True); R_ = []
            for q, d, rr in zip(P_, D_, r_): e1 = np.cross(d, (0, 0, 1.)); e1 /= np.linalg.norm(e1); e2 = np.cross(e1, d); pl = 1+.07*np.cos(U_*7)*(rr > .055); R_.append(q-e2*(rr-.046)*.55+(np.cos(U_)*rr*pl)[:, None]*e1+(np.sin(U_)*rr*pl)[:, None]*e2*1.15)
            tissu(R_, np.tile([0, 1, .5, 0], (len(R_)*m_, 1)))
    else:
        jupe(1.128, .035, .088, .50, 15, .105, 0.); jupe(1.126, .30, .092, .455, 11, .120, 2.1, 1.25, fi(60, 26)); jupe(1.124, .62, .096, .345, 9, .130, 4.3, 1.1, fi(40, 18))
    tissu([np.stack([ca_*(.0975+d), sa_*(.0740+d), np.full(na, z)+.004*np.sin(A)], 1) for z, d in ((1.095, .002), (1.099, .008), (1.110, .011), (1.123, .011), (1.134, .008), (1.138, .002))], np.tile([0, 1, 0, 0], (6*na, 1)))
    # les cheveux : la masse coiffée en arrière, puis de longues mèches de lumière qui flottent derrière elle
    def meche_(P, l, W0, W1, ph, e=.35, nt=fi(20, 11), ns=fi(6, 4)):
        P = [np.array(p, float) for p in P]; Q_ = [2*P[0]-P[1], *P, 2*P[-1]-P[-2]]; C = []; m = len(P)-1
        for t in np.linspace(0, m-1e-6, nt): i = int(t)+1; a, b_, c, d = Q_[i-1:i+3]; u = t-int(t); C.append(.5*(2*b_+(c-a)*u+(2*a-5*b_+4*c-d)*u*u+(3*b_-a-3*c+d)*u**3))
        C = np.array(C); D = np.gradient(C, axis=0); D /= np.linalg.norm(D, axis=1, keepdims=True); o = C-T3((0, 0, 0)); n = o-(o*D).sum(1, keepdims=True)*D; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6); s_ = np.cross(D, n); t = np.linspace(0, 1, nt); la = l*np.interp(t, [0, .12, .5, 1], [.55, 1, .9, .04]); a = np.arange(ns)*2*pi/ns
        R_ = [C[i]+la[i]*(np.cos(a)[:, None]*s_[i]+e*np.sin(a)[:, None]*n[i]) for i in range(nt)]; W = np.concatenate([np.tile([W0+(W1-W0)*v**1.2, .5, ph, 0], (ns, 1)) for v in t]); tissu(R_, W)
    def crane(d, e): d = np.array(d, float); d /= np.linalg.norm(d); return T3(np.array([0, .012, .040])+d*(np.array([.0690, .0830, .0720])+e))
    for i in range(fi(420, 150)):   # de la raie vers les tempes, l'oreille, la nuque : la chevelure épouse le crâne
        s = -1 if i % 2 else 1; u = r.random()**.85; al = -1.16+2.49*u; d0 = np.array([s*r.uniform(.0, .05), math.sin(al), math.cos(al)]); d2 = np.array([s*(.98-.55*u), .30+.75*u, -.22-.55*u-.12*r.random()]); d1 = np.array([s*(.90-.29*u), -.56+1.39*u, .40-.15*u]); L = [crane((1-f)**2*d0+2*f*(1-f)*d1+f*f*d2, .0045+.0060*math.sin(pi*min(1, f*1.1))**.6+r.normal(0, .0010)) for f in (0, .17, .36, .56, .78, 1)]; meche_(L, r.uniform(.0045, .0085), 0, .04, r.random(), .40, fi(16, 9), fi(6, 4))
    def peau_(x, z, d): p = T3((x, 0, z)); k = np.hypot(VT[:, 0]-p[0], VT[:, 2]-p[2]) < .0028; k &= VT[:, 1] < HT[1]; p[1] = (VT[k, 1].min() if k.any() else HT[1]-.07)-d; return p   # la peau, à cet endroit du visage
    for s in S2:   # les cils baissés, le sourcil : un trait fin posé sur la peau
        for L, q in (([(.0125, .0022), (.0190, -.0012), (.0265, -.0024), (.0340, -.0008), (.0400, .0036)], .00095), ([(.0095, .0262), (.0200, .0300), (.0310, .0312), (.0425, .0262)], .00125)): meche_([peau_(s*x, z, .0002) for x, z in L], q, 0, 0, 0, .8, 14, 5); PW[-1][:, 1] = .3
        for k_ in range(11): f = k_/10; x = .0145+.0255*f; z = .0022-.0046*math.sin(pi*min(1, f*.8+.1))+.0055*max(0, f-.62)/.38; b0 = peau_(s*x, z, .0002); meche_([b0, b0+[s*.0012*f, -.0030, -.0012], b0+[s*.0030*f, -.0058, -.0010+.0012*f]], .00045, 0, 0, 0, .9, 5, 4); PW[-1][:, 1] = .3
    GU = []   # les longues boucles : une quinzaine de mèches maîtresses, et leurs sœurs qui les suivent
    for i in range(16):
        s = -1+2*(i+.5)/16; q = np.array([s*.050, .080-abs(s)*.020, r.uniform(-.050, .040)]); L = [q*[1, .78, 1], q+[s*.010, .018, -.030]]; lon = r.uniform(.60, .92)*(.52 if AN else 1); di = np.array([s*.20, .46, -.92]) if not AN else np.array([s*.34, .26, -1.05]); q = L[-1].copy(); ph = r.uniform(0, 6)
        for j in range(5): di = di+np.array([-.03, .13, .15+.05*r.random()]); q = q+di/np.linalg.norm(di)*lon/5; o_ = .010+.012*j; L.append(q+[o_*math.sin(j*1.75+ph), o_*.6*math.cos(j*1.75+ph), o_*.5*math.sin(j*1.75+ph+1)])
        GU.append(L)
    for i in range(fi(300, 100)):
        L = GU[i % 16]; dv = r.normal(0, 1, 3)*[.012, .008, .014]; k_ = r.uniform(.80, 1.04); v = r.normal(0, 1, 3)*[.007, .006, .008]; P_ = [T3(L[0]+(p-L[0])*(1 if j < 2 else k_)+dv*(.75 if j < 2 else .75+.18*j)+v*j*.5) for j, p in enumerate(L)]; meche_(P_, r.uniform(.0055, .0130), .04, 1, (i % 16)/16+r.uniform(0, .02), .24, fi(24, 13), fi(6, 4))
    for i in range(fi(26, 14)): a = pi*1.12+(pi*.76)*i/(fi(26, 14)-1); p = T3((.0770*math.cos(a), .012+.0935*math.sin(a), .0775+.012*math.sin(a)*-1*(1-abs(math.cos(a)))-.012*abs(math.cos(a)))); met(*(lambda V, F: (V, F, np.tile([0, .5, 0, 0], (len(V), 1))))(*(lambda k: (np.array([p+k*np.array(q) for q in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1.7), (0, 0, -1))]), np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]])))(.0032+.0030*math.exp(-((i-(fi(26, 14)-1)/2)/5)**2))))   # un fil de petites étoiles au front
    V, N, W, T = np.concatenate(PV), np.concatenate(PN), np.concatenate(PW), np.concatenate(PF); V = np.stack([V[:, 0], V[:, 2], -V[:, 1]], 1); N = np.stack([N[:, 0], N[:, 2], -N[:, 1]], 1); mn, e = V.min(0), np.ptp(V, axis=0); B_ = bytearray(); H = dict(n=len(V), i=int(T.size), p0=mn.tolist(), pe=e.tolist())
    for k, a in (('pos', (np.c_[(V-mn)/e, np.zeros(len(V))]*65535+.5).astype('<u2')), ('nor', np.round(np.c_[N, np.zeros(len(V))]*127).astype('i1')), ('poids', (np.clip(W, 0, 1)*255+.5).astype('u1')), ('idx', T.astype('<u4').ravel())): B_ += b'\0'*(-len(B_) % 4); H[k] = len(B_); B_ += a.tobytes()
    j = json.dumps(H).encode(); j += b' '*(-len(j) % 4); f = f"{OUT}/{'ange' if AN else 'dame'}{'-l' if LG else ''}.bin"; open(f, 'wb').write(gzip.compress(struct.pack('<I', len(j))+j+bytes(B_), 9, mtime=0)); print('dame', len(V), 'sommets', len(T), 'triangles', os.path.getsize(f)//1024, 'Ko', V.min(0).round(2), V.max(0).round(2))

if 'colombe' in Q:   # la colombe : le corps rond, la gorge, la petite tête, le bec, l'œil ; ses ailes et sa queue sont faites plume par plume dans le jeu
    from glaise import Glaise, reduire
    LG = 'leger' in Q; g = Glaise((-.10, -.13, -.24), (.10, .17, .30), .0036 if LG else .0019); g.ell((0, 0, 0), (.066, .060, .110), .03); g.ell((0, -.012, .070), (.060, .060, .070), .04); g.cone((0, .010, .080), (0, .075, .150), .046, .030, .04); g.ell((0, .092, .166), (.030, .029, .035), .020); g.cone((0, 0, -.08), (0, .008, -.19), .044, .014, .04)
    [g.ell((s*.022, .096, .180), (.0075, .0075, .0075), .006, True) for s in (1, -1)]; g.cone((0, .089, .196), (0, .083, .222), .0085, .0025, .005); g.ell((0, .092, .203), (.0062, .0042, .0060), .003); [g.cone((s*.022, -.045, -.030), (s*.018, -.066, -.085), .010, .005, .02) for s in (1, -1)]
    V, F = g.peau(2); V, F = reduire(V, F, 3500 if LG else 14000); K = np.zeros(len(V)); K[(V[:, 2] > .1985) & (V[:, 1] > .07)] = .35; K[V[:, 1] < -.058] = .35
    n_ = len(V); PV, PF, PK = [V], [F], [K]
    for s in (1, -1): a = np.arange(14)*2*math.pi/14; T_ = np.linspace(0, math.pi, 10); S_ = np.stack([np.sin(T_)[:, None]*np.cos(a), np.sin(T_)[:, None]*np.sin(a), np.cos(T_)[:, None]*np.ones(14)], -1).reshape(-1, 3)*.0066+(s*.0225, .0965, .1795); q, w = np.mgrid[0:9, 0:14]; q, w = q.ravel(), w.ravel(); f_ = np.concatenate([np.stack([q*14+w, (q+1)*14+w, (q+1)*14+(w+1) % 14], 1), np.stack([q*14+w, (q+1)*14+(w+1) % 14, q*14+(w+1) % 14], 1)]); PF.append(f_+n_); PV.append(S_); PK.append(np.ones(140)); n_ += 140
    V, T, K = map(np.concatenate, (PV, PF, PK)); n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); N = np.zeros_like(V); [np.add.at(N, T[:, i], n) for i in range(3)]; N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-12; mn, e = V.min(0), np.ptp(V, axis=0); B_ = bytearray(); H = dict(n=len(V), i=int(T.size), p0=mn.tolist(), pe=e.tolist())
    for k, a in (('pos', (np.c_[(V-mn)/e, np.zeros(len(V))]*65535+.5).astype('<u2')), ('nor', np.round(np.c_[N, np.zeros(len(V))]*127).astype('i1')), ('poids', (np.c_[K, K, K, K]*255+.5).astype('u1')), ('idx', T.astype('<u4').ravel())): B_ += b'\0'*(-len(B_) % 4); H[k] = len(B_); B_ += a.tobytes()
    j = json.dumps(H).encode(); j += b' '*(-len(j) % 4); f = f"{OUT}/colombe{'-l' if LG else ''}.bin"; open(f, 'wb').write(gzip.compress(struct.pack('<I', len(j))+j+bytes(B_), 9, mtime=0)); print('colombe', len(V), 'sommets', len(T), 'triangles', os.path.getsize(f)//1024, 'Ko')

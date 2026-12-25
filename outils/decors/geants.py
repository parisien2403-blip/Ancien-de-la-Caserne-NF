# Les grandes bêtes des mers du Nautilus : la baleine à bosse, la raie manta, le requin-marteau, le dauphin et la baudroie des abysses ; le corps est tendu sur des sections, la peau est peinte ici (cicatrices, plis du ventre, tubercules, verrues)
#   python geants.py <dossier du décor> 0 <dossier des matières> [leger|peau]     Repère : la tête vers +x (la baudroie vers -x), -y à la droite du jeu (+z), z en haut ; k : 0 la peau, 1 une nageoire, 2 l'œil, 3 les dents, 4 la lueur, 5 la gueule ; J.r = la place le long de la nageoire (pectorale), J.g = son côté
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from PIL import Image, ImageFilter
MAT_ = sys.argv[3]; LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; T_ = 2048
for n, c, k in (('peau', '#ffffff', 0), ('nage', '#ffffff', 1), ('oeil', '#0b0a0c', 2), ('oeil2', '#c8d8c0', 2), ('dent', '#e9e2cc', 3), ('lueur', '#c8fff4', 4), ('gueule', '#1c0a0e', 5), ('fil', '#5a4c42', 0), ('bern', '#cfc9b8', 0)): mat(n, c, rough=.6, tex='geants'); MAT[n]['k'] = k
REG = dict(bal=(0, 0, 2048, 640), pec=(0, 640, 512, 320), cau=(512, 640, 512, 320), reqn=(1024, 640, 512, 320), daun=(1536, 640, 512, 320), mh=(0, 960, 1024, 512), mb=(1024, 960, 1024, 512), req=(0, 1472, 1024, 288), dau=(1024, 1472, 1024, 288), bau=(0, 1760, 1024, 288), mac=(1024, 1760, 512, 288), baun=(1536, 1760, 400, 288), blanc=(1960, 1800, 80, 240))
def UV(r, u, v): x, y, w, h = REG[r]; return (float((x+3+np.clip(u, 0, 1)*(w-6))/T_), float(1-(y+3+np.clip(v, 0, 1)*(h-6))/T_))
sm = lambda a, b, x: (lambda u: u*u*(3-2*u))(np.clip((np.asarray(x, float)-a)/(b-a), 0, 1))
def dou(T, x):   # une table (x croissant) lue en douceur
    T = np.array(T, float); X = T[:, 0]; o = []
    for c in range(1, T.shape[1]):
        Y = T[:, c]; d = np.gradient(Y, X); i = np.clip(np.searchsorted(X, x)-1, 0, len(X)-2); h = X[i+1]-X[i]; t = np.clip((x-X[i])/h, 0, 1); o.append((2*t**3-3*t**2+1)*Y[i]+(t**3-2*t**2+t)*h*d[i]+(-2*t**3+3*t**2)*Y[i+1]+(t**3-t**2)*h*d[i+1])
    return o
def loft(reg, xs, na, f, m='peau'):   # le corps : f(x, a) -> (x, y, z du jeu), a = 0 en haut, pi au ventre ; les deux côtés partagent la même peau
    x0, x1 = xs[0], xs[-1]; A = np.linspace(0, 2*pi, na); P, U = [], []
    for x in xs:
        for a in A: b = min(a, 2*pi-a); p = f(x, b); P.append((p[0], -p[2]*(1 if a <= pi else -1), p[1])); U.append(UV(reg, (x-x0)/(x1-x0), b/pi))
    nappe(np.array(P).reshape(len(xs), na, 3), m, uv=U, vers='dehors', L=9)
def lame(reg, le, te, ep, pos, n=(24, 10), kc=(9, 5), m='nage', u0=0., u1=1.):   # une nageoire : le bord d'attaque le(s), le bord de fuite te(s), l'épaisseur ep(s) ; pos(p, q, h)
    S = 1-(1-np.linspace(0, 1, N_(*n)))**1.35; C = (1-np.cos(np.linspace(0, pi, N_(*kc))))/2; P, U = [], []
    for s in S:
        a, b = np.array(le(s), float), np.array(te(s), float); e = ep(s)
        for c, d in [(c, 1) for c in C]+[(c, -1) for c in C[::-1]]: q = a+(b-a)*c; h = d*e*2.2*(c**.5)*(1-c)**.95; P.append(pos(q[0], q[1], h)); U.append(UV(reg, u0+(u1-u0)*s, c*.5 if d > 0 else 1-c*.5))
    P = [(x, -z, y) for x, y, z in P]; nappe(np.array(P).reshape(len(S), 2*len(C), 3), m, uv=U, vers='dehors', L=9)
tab = lambda *T: (lambda s: tuple(float(np.interp(s, [t[0] for t in T], [t[i] for t in T])) for i in range(1, len(T[0]))))
dt = lambda T: (lambda s: tuple(float(q) for q in dou(T, s)))
pt = lambda x, y, z: (x, -z, y)
# ================================================================== la baleine à bosse (17 de long)
BAL = [(-8.3, .24, -.20, .18, .02), (-6.8, .56, -.42, .31, .08), (-5, .90, -.66, .58, .10), (-3, 1.40, -1.20, 1.14, .10), (-1, 1.78, -1.82, 1.74, 0.), (1, 1.88, -2.22, 2.12, -.15), (3, 1.52, -2.34, 2.16, -.34), (4.5, 1.02, -2.20, 1.98, -.42), (6, .68, -1.92, 1.68, -.44), (7.5, .40, -1.42, 1.20, -.46), (8.2, .10, -.96, .72, -.46), (8.5, -.30, -.62, .22, -.46)]
aml = lambda x: pi/2+.10+.34*sm(5.2, 4.2, x)
def fbal(x, a):
    h, b, w, m = (float(q) for q in dou(BAL, x)); te = float(sm(3.6, 5.4, x)); d = a-float(aml(x)); lv = float(sm(-.05, .05, d)); g = te*np.exp(-(d/.045)**2)
    y = m+((h-m) if a < pi/2 else (m-b))*np.sign(cos(a))*abs(cos(a))**(.92 if a > pi/2 else 1.04-.14*te); z = w*sin(a)**.92*(1-.13*te*(1-lv)*min(1, sin(a)))*(1-.06*g)
    car = .16*te*np.exp(-(a/.16)**2)*float(sm(8.4, 7, x)); pl = .020*max(0, np.sin(a*38))*float(sm(1.95, 2.1, a))*float(sm(-.5, 1.5, x)); return x, y+car, z*(1-pl)
objet('baleine'); loft('bal', np.r_[np.linspace(-8.3, 7.4, N_(76, 30)), np.linspace(7.55, 8.5, N_(12, 6))], N_(97, 33), fbal)
rg = np.random.default_rng(8)
for x, a in [(8.05-.62*i, .42+.10*(i % 2)) for i in range(6)]+[(7.8-.7*i, .95+.08*(i % 2)) for i in range(5)]+[(7.9-.75*i, .02) for i in range(4)]+[(8.0-.6*i, 1.95+.1*(i % 3)) for i in range(5)]:   # les tubercules de la tête et de la mâchoire
    for s in S2 if a > .1 else (1,): p = fbal(x, a); boule(p[0], -p[2]*s, p[1], .085+.03*rg.random(), 'fil', (1.2, 1.1, .8), N_(10, 6), N_(7, 4))
for i in range(N_(46, 18)):   # les balanes : sous le menton, sur la lèvre
    x = 8.25-1.5*rg.random()**1.5; a = pi-.75*rg.random()**.8; s = S2[i % 2]; p = fbal(x, a); r = .035+.045*rg.random(); boule(p[0], -p[2]*s, p[1], r, 'bern', (1, 1, .8), N_(8, 5), N_(5, 3))
for s in S2: x, y, z = fbal(4.30, pi/2-.03); boule(x, -s*(z+.0), y, .15, 'oeil', (1, .55, .9), N_(16, 8), N_(10, 5)); q = np.linspace(-2.6, 2.6, N_(15, 7)); [tube([(x+(.21+.03*j)*np.sin(t), -s*(z+.045-.05*j-.05*abs(np.sin(t))), y+(.15+.05*j)*np.cos(t)) for t in q], .035, 'fil', N_(6, 4)) for j in (0, 1)]
kn = lambda s: .13*np.abs(np.sin(s*pi*5.2+.5))*(1-s*.35)*(s > .06)
def pec(sd):
    q = A_(-.30, -.50, sd*.81); q /= np.linalg.norm(q); p = A_(1, 0, 0)-q*q[0]; p /= np.linalg.norm(p); n = np.cross(p, q)*sd; n = n if n[1] > 0 else -n; o = A_(3.05, -1.25, sd*1.72)
    le = tab((0, .72, -.3), (.1, .80, .4), (.3, .86, 1.7), (.55, .66, 3.2), (.8, .18, 4.7), (.94, -.28, 5.6), (1, -.62, 5.95)); te = tab((0, -.72, -.3), (.1, -.66, .5), (.3, -.62, 1.7), (.55, -.58, 3.1), (.8, -.68, 4.6), (.94, -.78, 5.5), (1, -.66, 5.95))
    lame('pec', lambda s: (le(s)[0]+kn(s), le(s)[1]), te, lambda s: .19*(1-s)**.7+.02, lambda a, b, h: tuple(o+p*a+q*b+n*h), (46, 16), (11, 5))
for i, sd in enumerate((1, -1)): objet('bal_n%d' % i); pec(sd)
objet('baleine'); le = tab((0, -7.5, 0), (.12, -7.7, .45), (.35, -8.1, 1.4), (.65, -8.75, 2.6), (.88, -9.5, 3.5), (1, -10.1, 3.85)); te = tab((0, -9.0, .0), (.06, -9.18, .14), (.2, -9.42, .8), (.45, -9.55, 1.8), (.7, -9.62, 2.75), (.9, -9.82, 3.5), (1, -10.12, 3.85))
for sd in S2: lame('cau', le, lambda s: (te(s)[0]+.07*np.sin(s*46)*(s < .93), te(s)[1]), lambda s: .13*(1-s)**.6+.012, lambda a, b, h, sd=sd: (a, .02+h*.9, sd*b), (34, 14), (9, 5))
lame('cau', dt([(0, -1.5, 1.45), (.4, -2.2, 1.95), (.75, -3.0, 2.35), (1, -3.55, 2.45)]), dt([(0, -4.0, .95), (.4, -3.75, 1.5), (.75, -3.6, 2.05), (1, -3.6, 2.43)]), lambda s: .22*(1-s)**.7+.02, lambda a, b, h: (a, b, h), (16, 8), (9, 5))
# ================================================================== la raie manta (7,4 d'envergure)
objet('manta'); LE = [(0, 1.42), (.10, 1.50), (.19, 1.34), (.38, 1.06), (.60, .52), (.80, -.18), (.94, -.86), (1, -1.24)]; TE = [(0, -1.50), (.07, -1.52), (.16, -1.38), (.36, -.92), (.60, -.68), (.80, -.78), (.94, -1.06), (1, -1.27)]
yb = lambda s: -.16*s*s-.05*s**4
def fman(s, c, d): a, b = float(dou(LE, abs(s))[0]), float(dou(TE, abs(s))[0]); e = .30*(1-abs(s))**2.1+.075*(1-abs(s))**.8+.008; x = a+(b-a)*c; h = e*2.0*c**.52*(1-c)**.8*(1.12 if d > 0 else .72); dos = .10*np.exp(-(s/.10)**2)*sin(pi*c) if d > 0 else 0; return x, yb(s)+d*h+dos, s*3.7
S = np.linspace(-1, 1, N_(73, 27)); C = (1-np.cos(np.linspace(0, pi, N_(21, 9))))/2
for d, r in ((1, 'mh'), (-1, 'mb')): nappe([[pt(*fman(s, c, d)) for c in C] for s in S], 'peau', uv=[UV(r, (s+1)/2, c) for s in S for c in C], vers=(0, 0, d), L=9)
for sd in S2:   # les cornes : deux palettes qui s'enroulent devant la bouche ; l'œil
    ax = lambda t: A_(1.36+.74*t-.10*t*t, -.05-.10*t-.16*t*t, sd*(.52-.10*t-.08*t*t)); P, U = [], []
    for t in np.linspace(0, 1, N_(14, 7)):
        w = .27*(1-t**3*.75); c = ax(t)
        for v, dd in [(v, 1) for v in np.linspace(-1, 1, N_(7, 4))]+[(v, -1) for v in np.linspace(1, -1, N_(7, 4))]: th = v*(1.0+.4*t); P.append(pt(c[0], c[1]+w*np.sin(th)*.95, c[2]+sd*(w*(np.cos(th)-1)*.8+.018*dd))); U.append(UV('mh' if dd > 0 else 'mb', .5+.04*v, .3+.2*t))
    nappe(np.array(P).reshape(N_(14, 7), -1, 3), 'nage', uv=U, vers=(0, -sd, 0), L=9); boule(1.33, -sd*.80, .015, .07, 'oeil', (1.1, .7, .9), N_(12, 7), N_(8, 5))
tube([(-1.45-2.5*t, .03*np.sin(t*5), .03-.10*t) for t in np.linspace(0, 1, N_(16, 7))], [.05*(1-t)**.8+.006 for t in np.linspace(0, 1, N_(16, 7))], 'gueule', N_(7, 4)); lame('mh', tab((0, -1.12, .10), (1, -1.42, .36)), tab((0, -1.52, .06), (1, -1.50, .33)), lambda s: .03*(1-s)+.004, lambda a, b, h: (a, b, h), (6, 4), (5, 4), u0=.49, u1=.51)
# ================================================================== le requin-marteau (4,5) et le dauphin (2,3) : s de 0 (le museau) à 1 (la queue)
REQ = [(0, .05, .10, 0), (.04, .11, .15, 0), (.1, .20, .21, 0), (.2, .31, .27, .01), (.3, .37, .30, .02), (.42, .35, .27, .02), (.55, .28, .21, .02), (.68, .19, .14, .02), (.8, .11, .085, .03), (.9, .072, .06, .04), (1, .05, .03, .05)]
DAU = [(0, .012, .014, -.045), (.03, .036, .042, -.042), (.065, .046, .054, -.036), (.088, .072, .078, -.018), (.112, .135, .125, .022), (.15, .190, .17, .038), (.22, .25, .22, .04), (.32, .29, .255, .03), (.44, .30, .26, .02), (.56, .28, .23, .02), (.68, .23, .17, .02), (.78, .17, .11, .02), (.87, .125, .07, .015), (.94, .09, .045, .005), (1, .05, .03, 0)]
def fus(T, lg, bas=.86, quille=0.):
    def f(s, a): h, w, c = (float(q) for q in dou(T, s)); y = cos(a); return lg/2-s*lg, c+h*y*(1 if y > 0 else bas), w*sin(a)**.95*(1-quille*float(sm(.7, .95, s))*abs(y)**2)
    return f
fr, fd = fus(REQ, 4.5), fus(DAU, 2.3, .92); objet('requin'); loft('req', np.r_[np.linspace(0, .12, N_(9, 5)), np.linspace(.14, 1, N_(44, 18))], N_(41, 19), fr)
le = dt([(0, 2.22, 0), (.18, 2.30, .12), (.40, 2.27, .30), (.66, 2.20, .50), (.88, 2.09, .64), (1, 1.99, .68)]); te = dt([(0, 1.92, 0), (.18, 1.98, .12), (.40, 2.03, .30), (.66, 2.00, .50), (.88, 1.93, .63), (1, 1.93, .68)])
for sd in S2: lame('reqn', lambda s: (le(s)[0]+.022*np.cos(s*21), le(s)[1]), te, lambda s: .055-.012*s-.02*s**12, lambda a, b, h, sd=sd: (a, .01+h, sd*b), (26, 11), (9, 5), u0=0, u1=.45); boule(2.03, -sd*.672, .012, .042, 'oeil', (1.1, .8, 1), N_(12, 7), N_(8, 5))
def vert(reg, le, te, e, n=(20, 9), u=(.5, 1.)): lame(reg, dt(le), dt(te), lambda s: e*(1-s)**.7+.006, lambda a, b, h: (a, b, h), n, (7, 5), u0=u[0], u1=u[1])
X = lambda s: 2.25-4.5*s
vert('reqn', [(0, X(.235), .30), (.4, X(.29), .72), (.8, X(.35), 1.14), (1, X(.395), 1.32)], [(0, X(.375), .30), (.4, X(.36), .66), (.8, X(.378), 1.06), (1, X(.40), 1.31)], .035); vert('reqn', [(0, X(.70), .16), (.6, X(.735), .32), (1, X(.775), .39)], [(0, X(.775), .10), (.6, X(.765), .28), (1, X(.79), .37)], .018, (9, 5)); vert('reqn', [(0, X(.68), -.13), (.6, X(.72), -.28), (1, X(.765), -.36)], [(0, X(.76), -.07), (.6, X(.75), -.24), (1, X(.775), -.35)], .018, (9, 5))
vert('reqn', [(0, X(.965), .09), (.3, X(1.03), .34), (.7, X(1.13), .78), (1, X(1.215), 1.05)], [(0, X(1.075), .03), (.3, X(1.10), .27), (.7, X(1.17), .70), (1, X(1.22), 1.02)], .028); vert('reqn', [(0, X(.97), .04), (.5, X(1.0), -.22), (1, X(1.045), -.50)], [(0, X(1.075), .05), (.5, X(1.055), -.18), (1, X(1.05), -.49)], .024, (12, 6))
for sd in S2:
    lame('reqn', dt([(0, X(.20), 0), (.4, X(.235), .38), (.8, X(.30), .78), (1, X(.345), .98)]), dt([(0, X(.325), 0), (.4, X(.315), .36), (.8, X(.335), .74), (1, X(.348), .97)]), lambda s: .030*(1-s)**.7+.005, lambda a, b, h, sd=sd: (a, -.17-b*.42+h, sd*(.21+b*.90)), (20, 9), (7, 5), u0=.5)
    lame('reqn', dt([(0, X(.555), 0), (1, X(.62), .26)]), dt([(0, X(.62), 0), (1, X(.635), .25)]), lambda s: .014*(1-s)+.003, lambda a, b, h, sd=sd: (a, -.19-b*.55+h, sd*(.08+b*.8)), (8, 5), (5, 4), u0=.5)
objet('dauphin'); loft('dau', np.r_[np.linspace(0, .16, N_(17, 9)), np.linspace(.18, 1, N_(40, 17))], N_(45, 21), fd); X = lambda s: 1.15-2.3*s
vert('daun', [(0, X(.415), .29), (.4, X(.475), .43), (.8, X(.555), .56), (1, X(.61), .605)], [(0, X(.60), .27), (.4, X(.582), .40), (.8, X(.594), .52), (1, X(.614), .60)], .024, u=(0, 1))
for sd in S2:
    lame('daun', dt([(0, X(.245), 0), (.4, X(.275), .14), (.8, X(.335), .29), (1, X(.385), .36)]), dt([(0, X(.325), 0), (.4, X(.355), .12), (.8, X(.385), .27), (1, X(.392), .355)]), lambda s: .022*(1-s)**.7+.004, lambda a, b, h, sd=sd: (a, -.135-b*.62+h*.8, sd*(.175+b*.78)), (18, 8), (7, 5))
    lame('daun', dt([(0, X(.945), 0), (.3, X(.975), .16), (.7, X(1.03), .37), (1, X(1.10), .54)]), dt([(0, X(1.045), 0), (.12, X(1.078), .06), (.5, X(1.068), .27), (1, X(1.105), .535)]), lambda s: .022*(1-s)**.7+.004, lambda a, b, h, sd=sd: (a, h, sd*b), (20, 9), (7, 5)); x, y, z = fd(.128, pi/2-.02); boule(x, -sd*z, y, .019, 'oeil', (1.1, .7, .9), N_(12, 7), N_(8, 5))
# ================================================================== la baudroie des abysses (la gueule vers -x)
TB_ = [(-2.55, .95, 1.02, .35), (-2.2, 1.36, 1.30, .36), (-1.4, 1.86, 1.68, .30), (-.4, 2.05, 1.86, .12), (.7, 1.82, 1.62, .02), (1.7, 1.22, 1.02, .0), (2.5, .66, .46, .0), (3.1, .42, .20, .0)]
def fbau(x, a):   # le bas de la gueule est coupé : la mâchoire vient dessous
    k = float(sm(1.35, 2.5, a)); x2 = max(x, -2.55+1.75*k); h, w, c = (float(q) for q in dou(TB_, x2)); r = rg_(x2*1.1, a*1.5); y = cos(a); q = 1+.075*(r-.5)+.05*np.sin(a*5+x2*2)*sin(a); return x2, c+h*y*q*(1 if y > 0 else .92), w*sin(a)**.9*q
rg_ = lambda u, v: float(bruit(np.array([[u*2.2+9, v*2.2+9, 4.]]))[0]*.6+bruit(np.array([[u*5+3, v*5+7, 9.]]))[0]*.4)
objet('baudroie'); XB = np.r_[np.linspace(-2.55, 3.1, N_(56, 24))]; loft('bau', XB, N_(73, 29), fbau)
A = np.linspace(0, 2*pi, N_(49, 21)); bo = np.array([(lambda p, s: (p[0], -p[2]*s, p[1]))(fbau(-2.55, min(a, 2*pi-a)), 1 if a <= pi else -1) for a in A]); fo = A_(.4, 0, .05); nappe([bo+(fo-bo)*t**1.1*A_(1, .72*t**1.5+.28*t, .72*t**1.5+.28*t) if t else bo*.999+fo*.001 for t in np.linspace(0, 1, N_(9, 5))], 'gueule', double=True, L=9)
def dents(P, D, N, seed, L0):   # des crocs de verre, longs et courbes, rentrants
    r = np.random.default_rng(seed)
    for i in range(N): t = (i+.5)/N; j = t*(len(P)-1); k = int(j); p = P[k]+(P[min(k+1, len(P)-1)]-P[k])*(j-k); l = L0*(.45+.85*r.random()**1.6)*(1.15-.5*abs(2*t-1)); d = D+A_(.10*(r.random()-.5), .16*(r.random()-.5), 0); q = np.linspace(0, 1, N_(7, 4)); tube([tuple(p+d*l*u+A_(.30*l*u*u, 0, 0)) for u in q], [.055*(l/L0)**.5*(1-u)**.8+.004 for u in q], 'dent', N_(7, 4))
a_ = np.linspace(-1.5, 1.5, 40); hautb = np.array([(lambda p, s: (p[0]+.06, -p[2]*s*.97, p[1]*.97))(fbau(-2.55, abs(a)), 1 if a >= 0 else -1) for a in a_]); dents(hautb, A_(-.05, 0, -1.), N_(21, 11), 3, .78)
for sd in S2: x, y, z = fbau(-1.75, .74); boule(x, -sd*z, y+.03, .17, 'oeil2', (1, 1, 1), N_(16, 8), N_(12, 6)); boule(x-.10, -sd*(z+.075), y+.07, .095, 'oeil', (1, 1, 1), N_(12, 6), N_(8, 5))
R2 = np.random.default_rng(4)
for i in range(N_(90, 30)):   # les verrues, les filaments
    x = -2.3+4.6*R2.random(); a = R2.random()**.8*2.3; s = S2[i % 2]; p = A_(*(lambda q: (q[0], -q[2]*s, q[1]))(fbau(x, a))); n = p-A_(p[0]+.3, 0, 0); n /= np.linalg.norm(n); r = .03+.05*R2.random(); boule(*p, r, 'fil', (1, 1, 1), 6, 4)
    if i % 2 == 0: l = .16+.42*R2.random(); q = np.linspace(0, 1, N_(6, 4)); tube([tuple(p+n*l*u+A_(.35*l*u*u, .12*l*np.sin(u*4+i), -.25*l*u*u)) for u in q], [.014*(1-u)+.003 for u in q], 'fil', 4)
eve = lambda b0, dirs, lg, reg='baun', e=.05: None
def eventail(o, u, v, lg, a0, a1, nr, reg='baun'):   # une nageoire à rayons, déchirée au bord
    o, u, v = A_(*o), A_(*u), A_(*v); T = np.linspace(a0, a1, N_(nr*4+1, nr*2+1)); R = np.linspace(.06, 1, N_(8, 4)); n = np.cross(u, v); P = [[tuple(o+(u*np.cos(t)+v*np.sin(t))*lg*r*(1-.16*(.5-.5*np.cos((t-a0)/(a1-a0)*2*pi*nr))*r**3)+n*.05*lg*r*np.sin((t-a0)/(a1-a0)*2*pi*nr)) for t in T] for r in R]; nappe(P, 'nage', uv=[UV(reg, (t-a0)/(a1-a0), r) for r in R for t in T], double=True, L=9)
eventail((3.0, 0, 0), (1, 0, 0), (0, 0, 1), 1.75, -1.05, 1.05, 8); eventail((1.5, 0, 1.25), (.75, 0, .66), (-.66, 0, .75), 1.15, -.7, .9, 6); eventail((1.7, 0, -1.05), (.8, 0, -.6), (.6, 0, .8), .95, -.7, .7, 5)
for sd in S2: eventail((.5, -sd*1.62, -.45), (.62, -sd*.72, -.30), (.42, 0, .90), 1.25, -.85, .85, 7)
q = np.linspace(0, 1, N_(26, 11)); il = [(-1.15-1.0*u*2*(1-u)*1.1-3.25*u*u, .06*np.sin(u*9), 2.0+(4.4)*u*(1-u)*1.35+.40*u*u) for u in q]; tube(il, [.085*(1-u)+.028 for u in q], 'fil', N_(8, 5)); E_ = A_(*il[-1])
for i in range(N_(12, 7)): a = i*2.4; q = np.linspace(0, 1, 6); tube([tuple(E_+A_(np.cos(a)*(.10+.34*u), np.sin(a)*(.10+.34*u), -.10-.5*u*(.6+.4*np.sin(i)))) for u in q], [.018*(1-u)+.004 for u in q], 'lueur' if i % 3 == 0 else 'fil', 4)
print('la lueur', E_); objet('bau_leurre'); boule(*E_, .24, 'lueur', (1, 1, 1.15), N_(20, 10), N_(14, 7)); [boule(*(E_+.23*A_(np.cos(a), np.sin(a), .35*np.sin(3*a))), .05, 'lueur', (1, 1, 1), 8, 5) for a in np.arange(7)*.9]
objet('bau_mach'); S = np.linspace(0, 1, N_(15, 8)); W_ = np.linspace(-1, 1, N_(37, 17))   # la mâchoire : une auge qui avance sous la gueule ; le pivot (-1.2, -.6)
def fm(s, w): a = w*pi/2; k = 1-s; r = 1.62-.34*s; l = np.sqrt(max(0, 1-w*w)); x = 1.05-3.05*l**.8-(0 if s else 0)+s*(.9+.5*l); y = -.02-1.35*s**.75+.10*l-(-.10)*abs(w)**3; z = r*np.sign(w)*abs(w)**.62*(1-.25*s*s); return x, y, z*(1 if s < .98 else .02)
nappe([[pt(*fm(s, w)) for w in W_] for s in S], 'peau', uv=[UV('mac', (w+1)/2, s) for s in S for w in W_], double=True, L=9); nappe([[pt(fm(s, w)[0]+.08+.12*s, fm(s, w)[1]+.03+.10*s, fm(s, w)[2]*.94) for w in W_] for s in S], 'gueule', double=True, L=9)
nappe([[(lambda p: pt(p[0]+.04+.05*np.cos(b), p[1]+.05*np.sin(b)+.02, p[2]*(.97+.03*np.cos(b))))(fm(0, w)) for w in W_] for b in np.linspace(0, 2*pi, 7)], 'peau', uv=[UV('mac', (w+1)/2, .04) for _ in range(7) for w in W_], double=True, L=9)
bas = np.array([(lambda p: (p[0]+.05, -p[2]*.96, p[1]+.03))(fm(0, w)) for w in np.linspace(-.93, .93, 50)]); dents(bas, A_(.05, 0, 1.), N_(23, 12), 11, .88)
# ================================================================== la peau
def peau():
    I = np.ones((T_, T_, 3), 'f4')*.8; H = np.zeros((T_, T_), 'f4'); hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-np.asarray(k)[..., None])+b*np.asarray(k)[..., None]; g = np.random.default_rng(5)
    def br(h, w, fy, fx=None): fx = fx or fy; a = g.random((max(2, int(h/fy))+3, max(2, int(w/fx))+3)); return np.array(Image.fromarray(a.astype('f4')).resize((w+int(3*fx), h+int(3*fy)), 3))[:h, :w]
    fb = lambda h, w, f: .5*br(h, w, f)+.27*br(h, w, f/2)+.15*br(h, w, f/4)+.08*br(h, w, f/8)
    def met(r, C, B): x, y, w, h = REG[r]; I[y:y+h, x:x+w] = C; H[y:y+h, x:x+w] = B
    def gr(r): x, y, w, h = REG[r]; return (*np.meshgrid(np.clip((np.arange(w)-3)/(w-6), 0, 1), np.clip((np.arange(h)-3)/(h-6), 0, 1)), h, w)
    def griffes(C, B, n, L, c, k=.6):   # des cicatrices : de fines courbes pâles
        from PIL import ImageDraw; h, w = B.shape; im = Image.new('L', (w*2, h*2)); d = ImageDraw.Draw(im)
        for _ in range(n): x, y = g.random()*w*2, g.random()*h*2; a = g.normal(0, .5)+(pi if g.random() < .5 else 0); l = L*(.4+g.random()); cv = g.normal(0, .5); P = [(x+l*t*np.cos(a+cv*t), y+l*t*np.sin(a+cv*t)) for t in np.linspace(0, 1, 8)]; d.line(P, fill=int(90+150*g.random()), width=int(1+g.random()*2.4))
        q = np.array(im.resize((w, h), 1))/255.; return mx(C, hx(c), q*k), B-.35*q
    u, v, h, w = gr('bal'); x = -8.3+16.8*u; a = v*pi; f = fb(h, w, 90); f2 = fb(h, w, 26); f3 = fb(h, w, 9)   # ——— la baleine
    C = np.ones((h, w, 3))*hx('#26323f'); C = mx(C, hx('#3b4b5a'), sm(.45, .68, f)*.8); C = mx(C, hx('#141b24'), sm(.55, .72, f2)*.6); ve = sm(1.85, 2.35, a+.55*(f-.5)+.35*(f2-.5)+.25*sm(-2, -5, x)*-1); C = mx(C, hx('#c3cbcc'), ve*.88*sm(-7.6, -5, x)); C = mx(C, hx('#6d7b84'), ve*sm(.56, .70, f2)*.55)
    pl = sm(1.72, 1.86, a)*sm(-.8, .8, x+.6*np.sin(a*9))*sm(8.4, 8.1, x); si = np.abs(((a+.012*np.sin(x*1.7+a*4))*11.8) % 1-.5)*2; so = np.exp(-(si/.24)**2)*pl; C = mx(C, hx('#2a3038'), so*.86); B = -1.9*so+.9*pl*(1-si)*0+.22*f3
    d = a-(pi/2+.10+.34*sm(5.2, 4.2, x)); bo = np.exp(-(d/.020)**2)*sm(4.1, 4.4, x); C *= (1-.85*bo)[..., None]; B -= 2.2*bo; C = mx(C, hx('#7f8d94'), np.exp(-((d-.055)/.022)**2)*sm(4.3, 5, x)*.5)
    for s in (0,): q = np.exp(-((a-.055)/.022)**2)*sm(4.55, 4.75, x)*sm(5.35, 5.2, x); C *= (1-.8*q)[..., None]; B -= 1.6*q
    C, B = griffes(C, B, 130, 190, '#aab8bf', .55); C, B = griffes(C, B, 60, 60, '#dfe6e6', .6)
    for _ in range(150):   # les cercles pâles laissés par les balanes
        cx, cy, r = g.random()*w, g.random()**.8*h, 2+7*g.random()**2.5; X0, X1, Y0, Y1 = int(max(0, cx-r*2)), int(cx+r*2)+1, int(max(0, cy-r*2)), int(cy+r*2)+1; yy, xx = np.mgrid[Y0:min(h, Y1), X0:min(w, X1)]; q = np.hypot(xx-cx, yy-cy); k = np.exp(-((q-r)/(1.1))**2)*.65; C[yy, xx] = mx(C[yy, xx], hx('#c9d2d2'), k); B[yy, xx] += k*.5
    C *= (.84+.32*f3)[..., None]; met('bal', C, B)
    u, v, h, w = gr('pec'); f, f2 = fb(h, w, 60), fb(h, w, 14); c = np.where(v < .5, v*2, (1-v)*2); dos = v < .5; C = np.where(dos[..., None], hx('#2b3743'), hx('#cdd3d2')); C = mx(C, hx('#c6cfd0'), sm(.52, .60, f+.25*(.3-c)+.2*(u-.5))*dos*.9); C = mx(C, hx('#3c4852'), sm(.58, .66, f)*~dos*.8); C = mx(C, hx('#3a444c'), sm(.94, 1, c)*.5); C *= (.82+.36*f2)[..., None]; B = .3*f2; C, B = griffes(C, B, 40, 120, '#dde4e4', .5); met('pec', C, B)
    u, v, h, w = gr('cau'); f, f2 = fb(h, w, 70), fb(h, w, 14); c = np.where(v < .5, v*2, (1-v)*2); dos = v < .5; C = np.where(dos[..., None], hx('#232e3a'), hx('#c9d0d0')); C = mx(C, hx('#1c242c'), (sm(.80, .97, c)+sm(.22, .06, c)+sm(.52, .62, f)).clip(0, 1)*~dos*.88); C = mx(C, hx('#46555f'), sm(.55, .7, f)*dos*.6); C *= (.82+.36*f2)[..., None]; B = .3*f2+.25*np.sin(u*70+c*9)*.4; C, B = griffes(C, B, 60, 150, '#c2cdd0', .5); met('cau', C, B)
    # ——— la manta : le dos, le ventre
    u, v, h, w = gr('mh'); s = u*2-1; z = np.abs(s); f, f2, f3 = fb(h, w, 80), fb(h, w, 20), fb(h, w, 7); C = np.ones((h, w, 3))*hx('#10141b'); C = mx(C, hx('#2a3440'), sm(.46, .7, f)*.7); q = sm(.05, .09, z)*sm(.46, .30, z+.35*np.abs(v-.24-.35*z)+.10*(f-.5))*sm(.05, .10, v)*sm(.40, .30, v-.10*z); C = mx(C, hx('#d5dcde'), q*.92); C = mx(C, hx('#8b98a0'), q*sm(.52, .62, f2)*.6); q = sm(.80, .97, v)*sm(.95, .3, z); C = mx(C, hx('#52616c'), q*.35); C = mx(C, hx('#9aa8b0'), sm(.93, 1., z)*.5)
    C = mx(C, hx('#5a6a76'), np.exp(-(s/.012)**2)*.25); B = .35*f3-.35*np.exp(-(s/.05)**2)*0; C, B = griffes(C, B, 46, 120, '#8fa0aa', .45); C *= (.8+.4*f3)[..., None]; met('mh', C, B)
    f, f2, f3 = fb(h, w, 90), fb(h, w, 24), fb(h, w, 7); C = np.ones((h, w, 3))*hx('#dfe3e1'); C = mx(C, hx('#4a5560'), (sm(.62, .98, z+.22*(f-.5))*.75+sm(.80, .97, v+.10*(f2-.5))*sm(.1, .3, z)*.8).clip(0, .92)); B = .3*f3
    for i in range(5): c = .16+.075*i; q = np.exp(-((v-c-.05*np.cos(z*9))/.011)**2)*sm(.045, .065, z)*sm(.185-.012*i, .160-.012*i, z); C = mx(C, hx('#1e2228'), q); B -= 1.8*q; q2 = np.exp(-((v-c-.026-.05*np.cos(z*9))/.012)**2)*sm(.05, .07, z)*sm(.18, .15, z); C = mx(C, hx('#8d979c'), q2*.5)
    for _ in range(34): cx, cy, r = g.normal(0, .16), .5+.36*g.random(), .008+.022*g.random()**2; q = np.hypot((s-cx)*.95, (v-cy)*.60)+.008*(f2-.5); C = mx(C, hx('#14181e'), sm(r, r*.72, q)*.95)
    q = sm(.135, .12, z)*sm(.050, .035, v); C = mx(C, hx('#07070a'), q); C *= (.86+.28*f3)[..., None]; met('mb', C, B); x0, y0, w0, h0 = REG['mh']; q = sm(.135, .12, z)*sm(.030, .018, v); I[y0:y0+h0, x0:x0+w0] = mx(I[y0:y0+h0, x0:x0+w0], hx('#07070a'), q)
    # ——— le requin, le dauphin
    u, v, h, w = gr('req'); a = v*pi; f, f2, f3 = fb(h, w, 60), fb(h, w, 14), fb(h, w, 5); C = np.ones((h, w, 3))*hx('#59666c'); C = mx(C, hx('#7c7a68'), sm(.4, .7, f)*.45); C = mx(C, hx('#38434a'), sm(.9, .2, a)*.6); C = mx(C, hx('#e2e6e2'), sm(1.62, 1.95, a+.35*(f-.5))); B = .22*f3
    for i in range(5): c = .152+.0195*i; q = np.exp(-((u-c-.010*np.cos((a-1.6)*2.6))/.0022)**2)*sm(1.08, 1.2, a)*sm(2.1, 1.95, a); C = mx(C, hx('#20262a'), q*.9); B -= 1.5*q
    q = np.exp(-((u-.066+.026*((a-pi)/.9)**2)/.0040)**2)*sm(2.2, 2.35, a); C = mx(C, hx('#2a1416'), q); B -= 1.8*q; q = np.exp(-((a-1.5)/.02)**2)*sm(.16, .2, u); C *= (1-.12*q)[..., None]; C, B = griffes(C, B, 26, 90, '#a9b4b6', .4); C *= (.86+.28*f3)[..., None]; met('req', C, B)
    u, v, h, w = gr('reqn'); f3 = fb(h, w, 6); c = np.where(v < .5, v*2, (1-v)*2); dos = v < .5; t = u < .475; C = np.where((dos | ~t)[..., None], hx('#56636a'), hx('#dfe3df')); C = mx(C, hx('#2c353a'), sm(.80, 1., c)*~t*.6); C = mx(C, hx('#2c353a'), sm(.90, 1., u)*.55); C = mx(C, hx('#c9d0ce'), ~dos*~t*sm(.9, .5, u)*.45); C *= (.86+.28*f3)[..., None]; met('reqn', C, .2*f3+.18*np.sin(c*60)*~t*sm(.3, .8, c))
    u, v, h, w = gr('dau'); a = v*pi; f, f2, f3 = fb(h, w, 80), fb(h, w, 16), fb(h, w, 5); cp = 1.10-.22*np.sin(u*8.5+.4)*sm(.12, .3, u)+.22*sm(.62, .9, u); C = np.ones((h, w, 3))*hx('#8fa0ab'); C = mx(C, hx('#465763'), sm(cp+.16, cp-.10, a+.05*(f-.5))); C = mx(C, hx('#ecEFee'), sm(1.86, 2.12, a+.10*(f-.5)-.12*np.sin(u*6))); C = mx(C, hx('#c4cfd4'), np.exp(-((a-1.52-.10*np.sin(u*9))/.12)**2)*sm(.3, .45, u)*sm(.8, .6, u)*.55); C = mx(C, hx('#5d6e79'), sm(.10, .07, u)*sm(1.75, 1.45, a)*.7)
    q = np.exp(-((a-(1.66+.20*sm(.05, 0, u)-.22*sm(.082, .118, u)))/.030)**2)*sm(.121, .112, u); C = mx(C, hx('#1f262b'), q*.92); B = .10*f3-1.6*q; q = np.exp(-(np.hypot((u-.128)*8.4, (a-1.55)*.55)/.055)**2); C = mx(C, hx('#2b353c'), q*.75); q = np.exp(-(np.hypot((u-.165)*10, a*.5)/.07)**2); C = mx(C, hx('#12181c'), q); B -= q*1.6; q = np.exp(-((a-1.56-(u-.128)*3.)/.05)**2)*sm(.13, .14, u)*sm(.24, .19, u); C = mx(C, hx('#51626d'), q*.6); C, B = griffes(C, B, 30, 60, '#d5dee2', .4); C *= (.93+.14*f3)[..., None]; met('dau', C, B)
    u, v, h, w = gr('daun'); f3 = fb(h, w, 6); c = np.where(v < .5, v*2, (1-v)*2); C = np.ones((h, w, 3))*hx('#4a5a66'); C = mx(C, hx('#33404a'), sm(.7, 1, c)*.5); C *= (.92+.16*f3)[..., None]; met('daun', C, .1*f3)
    # ——— la baudroie : une peau noire et brune, verruqueuse, plissée autour de la gueule
    for r in ('bau', 'mac'):
        u, v, h, w = gr(r); f, f2, f3 = fb(h, w, 60), fb(h, w, 18), fb(h, w, 6); C = np.ones((h, w, 3))*hx('#33261f'); C = mx(C, hx('#6b5040'), sm(.45, .68, f)*.85); C = mx(C, hx('#120d0c'), sm(.52, .7, f2)*.8); C = mx(C, hx('#7f5a52'), (sm(.10, .0, u) if r == 'bau' else sm(.14, 0, v))*.8); B = 1.3*f2+.6*f3; pli = np.abs(np.sin((u*42 if r == 'bau' else v*30)+4*f))**4*(sm(.30, .05, u) if r == 'bau' else .5); B -= 1.1*pli; C *= (1-.45*pli)[..., None]
        for _ in range(700 if r == 'bau' else 330): cx, cy, q0 = g.random()*w, g.random()*h, 1.5+5*g.random()**2.4; yy, xx = np.mgrid[int(max(0, cy-q0*2)):int(min(h, cy+q0*2+1)), int(max(0, cx-q0*2)):int(min(w, cx+q0*2+1))]; k = np.clip(1-(np.hypot(xx-cx, yy-cy)/q0)**2, 0, 1)**.5 if len(yy) else 0; C[yy, xx] = mx(C[yy, xx], hx('#8d7058') if g.random() < .7 else hx('#c8b69a'), k*.6); B[yy, xx] += k*1.5
        if r == 'bau': li = np.exp(-((v-.46-.05*np.sin(u*7))/.012)**2)*(np.sin(u*170) > .2)*sm(.2, .3, u); C = mx(C, hx('#d8c8a4'), li*.75); B += li
        C *= (.75+.5*f3)[..., None]; met(r, C, B)
    u, v, h, w = gr('baun'); f3 = fb(h, w, 8); ra = np.abs(np.sin(u*pi*24)); C = np.ones((h, w, 3))*hx('#241a18'); C = mx(C, hx('#7a5a48'), (1-ra)**2*.9); C = mx(C, hx('#8a6a62'), sm(.8, 1, v)*.4); C *= (.75+.5*f3)[..., None]; met('baun', C, 1.3*(1-ra)**2)
    x, y, w, h = REG['blanc']; I[y:y+h, x:x+w] = 1; H[y:y+h, x:x+w] = 0
    Image.fromarray((np.clip(I, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(MAT_+'/geants.webp', quality=88, method=6); gy, gx = np.gradient(H); n = np.stack([-gx*2.2, gy*2.2, np.ones_like(H)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); Image.fromarray(((n*.5+.5)*255+.5).astype('u1')).save(MAT_+'/geants_n.webp', quality=84, method=6)
if __name__ == '__main__':
    if 'peau' not in sys.argv:
        D0 = {}; G.objs = {k: v for k, v in G.objs.items() if v}; bl = UV('blanc', .5, .5)
        for n in G.objs:
            D0[n] = D = dict(zip('VNUMT', _maillage(n))); M = np.array(D['M']); noms = list(MAT); lis = np.array([noms.index(q) if isinstance(q, str) else q for q in np.unique(M)]); D['L'] = np.ones((len(D['V']), 3)); J = np.zeros((len(D['V']), 3))
            uni = np.isin(M, [i for i, q in enumerate(noms) if q in ('oeil', 'oeil2', 'dent', 'lueur', 'gueule', 'fil', 'bern')]); D['U'] = np.array(D['U'], float); D['U'][uni] = bl
            if n.startswith('bal_n'): J[:, 0] = np.clip((np.linalg.norm(np.asarray(D['V'])-A_(3.05, (1 if n[-1] == '1' else -1)*1.72, -1.25), axis=1))/6, 0, 1); J[:, 1] = float(n[-1])
            D['J'] = J
        print({n: len(d['T']) for n, d in D0.items()}); os.makedirs(OUT, exist_ok=True); f = f"{OUT}/geants{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko')
    if not LEG: peau(); print('peau', round(time.time()-t0), 's')

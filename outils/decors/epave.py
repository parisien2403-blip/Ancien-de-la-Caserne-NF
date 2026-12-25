# L'épave du Titanic : la proue, le gaillard, le puits avant, les superstructures, la cassure, le champ de débris ; dedans la cale, le grand couloir, le salon et le puits du grand escalier ; les objets ; les rusticles ; et leurs matières, peintes
#   python epave.py <dossier du décor> <échantillons> <dossier des matières> [leger|compte|peau] [p0|p1|p2|joindre] [=pièce]     Repère du jeu : la proue en x = 0, la cassure en x = 140, y en haut, bâbord z > 0 (les mesures sont celles des collisions de nautilus.js)
#   k : 0 tôle rouillée, 1 pont de bois mangé, 2 fer des pièces, 3 bronze et laiton, 4 noir, 5 porcelaine et verre dépoli, 6 peinture écaillée, 7 rusticle, 8 vase, 9 vitrail, 10 charbon, 11 bois sculpté, 12 verre sombre, 13 dorure ternie
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from PIL import Image, ImageDraw, ImageFilter
import pickle; MAT_ = sys.argv[3]; LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; rg = np.random.default_rng(12); rnd = lambda a, b: a+(b-a)*rg.random(); S2 = (1, -1); TAU = 2*pi; XB = 140; W0 = 14
def m_(n, c, k, tex=None, ech=4.): mat(n, c, rough=.8, tex=tex, ech=ech); MAT[n]['k'] = k
for n, c, k, t, e in (('bord', '#ffffff', 0, 'bordage', 16.), ('rou', '#ffffff', 0, 'rouille', 4.), ('ros', '#a89c94', 0, 'rouille', 3.), ('pnt', '#ffffff', 1, 'pontepave', 4.), ('fer', '#c9b4a6', 2, 'rouille', 1.6), ('fen', '#8f7c70', 2, 'rouille', 1.2), ('bro', '#8c7a48', 3, None, 1), ('lai', '#b89448', 3, None, 1), ('noi', '#0b0806', 4, None, 1), ('por', '#d8d0be', 5, None, 1), ('pei', '#c9c2b2', 6, 'rouille', 4.), ('pec', '#a9b0a4', 6, 'rouille', 3.), ('rus', '#ffffff', 7, 'rusticle', .5), ('vas', '#8d8574', 8, 'sable', 4.), ('cha', '#1a1715', 10, None, 1), ('boi', '#5a3c26', 11, None, 1), ('bos', '#3c2a1e', 11, None, 1), ('ver', '#0a1214', 12, None, 1), ('dor', '#a07c38', 13, None, 1), ('cui', '#4a2c1c', 11, None, 1), ('vbo', '#24432c', 12, None, 1),
    ('v0', '#a9cfe0', 9, None, 1), ('v1', '#d9a032', 9, None, 1), ('v2', '#2b5fae', 9, None, 1), ('v3', '#b8452a', 9, None, 1), ('v4', '#dfe9e6', 9, None, 1), ('v5', '#4f8f5c', 9, None, 1)): m_(n, c, k, t, e)
_a0 = G.add; LD = [N_(1.5, 3.)]; G.add = lambda V, F, m, uv=None, L=None, ang=42, dehors=False: _a0(V, F, m, uv, (L or LD[0])*sculpt.FIN, ang, dehors)
# ------------------------------------------------------------------ les matières (elles se raccordent)
def peau():
    g = np.random.default_rng(3)
    def outils(n):
        def tu(f, fy=None):
            fy = fy or f; a = g.random((fy, f)); a = np.pad(a, 3, mode='wrap'); kx, ky = n//f, n//fy; return np.array(Image.fromarray(a.astype('f4')).resize(((f+6)*kx, (fy+6)*ky), 3))[3*ky:3*ky+n, 3*kx:3*kx+n]
        return tu, lambda f: .5*tu(f)+.27*tu(f*2)+.15*tu(f*4)+.08*tu(min(n//2, f*8))
    hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-np.clip(k, 0, 1)[..., None])+b*np.clip(k, 0, 1)[..., None]; sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
    def sortir(nom, C, H, f, q=84): gx, gy = np.roll(H, 1, 1)-np.roll(H, -1, 1), np.roll(H, 1, 0)-np.roll(H, -1, 0); M = np.stack([gx*f, -gy*f, np.ones_like(H)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray((np.clip(C, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(f'{MAT_}/{nom}.webp', quality=q, method=6); Image.fromarray(((M*.5+.5)*255+.5).astype('u1')).save(f'{MAT_}/{nom}_n.webp', quality=82, method=6)
    def rouille(n, tu, fb):   # la rouille en couches : le noir de la magnétite, le brun, l'orange vif des cloques, l'ocre des dépôts
        a, b, c, d = fb(4), fb(8), fb(16), fb(32); C = np.ones((n, n, 3))*hx('#4a2a1a'); C = mx(C, hx('#241812'), sm(.42, .30, a)*.85); C = mx(C, hx('#7a3c1c'), sm(.50, .66, b)*.8); C = mx(C, hx('#a8541f'), sm(.56, .70, c)*sm(.40, .60, a)*.8); C = mx(C, hx('#c98a48'), sm(.62, .74, d)*sm(.48, .62, b)*.65); C = mx(C, hx('#6d6a5c'), sm(.60, .74, fb(8))*.45)
        clo = sm(.57, .62, c*.6+d*.4); cr = sm(.42, .36, d*.55+tu(n//8)*.45); C *= (.78+.44*tu(n//4))[..., None]; C = mx(C, hx('#120b08'), cr*.75); return C, clo*1.6-cr*2.2+d*2+tu(n//4)*.5
    def coulures(C, H, n, tu, y0s, col, k, lg, fb=None):
        fb = fb or outils(n)[1]   # des filets qui descendent d'une ligne de rivets
        y = np.mgrid[0:n, 0:n][0]; f = tu(n//8, 4)*.45+tu(n//16, 8)*.55; k = k*sm(.40, .62, fb(8))
        for y0 in y0s: d = (y-y0) % n; C = mx(C, hx(col), sm(.52, .75, f)*np.exp(-d/(lg*(.3+1.4*tu(n//16, 4))))*k)
        return C
    n = 2048; tu, fb = outils(n); C, H = rouille(n, tu, fb); y, x = np.mgrid[0:n, 0:n]; R = 8; h = n//R; C *= .80   # le bordé de la coque : 16 m sur 16 m, huit virures de deux mètres
    vieux = sm(.52, .60, fb(4)); C = mx(C, hx('#15110f'), vieux*.62)   # (ce qui reste de la peinture noire)
    for r in range(R):
        y0 = r*h; dy = (y-y0) % n; k = dy < h; C = np.where(k[..., None], C*g.uniform(.82, 1.16), C); H = H+np.where(k, 3.2*np.exp(-dy/3.)-2.5*np.exp(-((dy-2) % n)/5.), 0); C = mx(C, hx('#0a0604'), np.exp(-dy/4.)*.8)
        js = [(int(g.integers(n))+q*n//2) % n for q in (0, 1)]
        for q in js: dx = np.minimum((x-q) % n, (q-x) % n); kk = k*np.exp(-dx/3.); C = mx(C, hx('#0a0604'), kk*.8); H -= kk*4; C = np.where((k & (((x-q) % n) < n//2))[..., None], C*g.uniform(.9, 1.1), C)
        riv = np.zeros((n, n))
        for o in (13, 27): cx = (x+(o == 27)*11) % 22-11; riv = np.maximum(riv, np.clip(1.25-np.hypot(cx, dy-o)/5., 0, 1))
        for q in js:
            for o in (-24, -11, 11, 24): dx = (x-q-o+n//2) % n-n//2; cy = (y-y0) % 21-10; riv = np.maximum(riv, k*np.clip(1.25-np.hypot(dx, cy)/5., 0, 1))
        riv *= sm(.30, .40, fb(16)); H += riv*5; C = mx(C, hx('#b06a34'), riv*.55); C = coulures(C, H, n, tu, [y0+20], '#a5521e', .75, 60)
    C = coulures(C, H, n, tu, [0, n//2], '#d08838', .7, 260); C = coulures(C, H, n, tu, [300, 1300], '#0c0806', .6, 420); bal = tu(256)*tu(512); C = mx(C, hx('#b8ab92'), sm(.70, .80, bal)*.5); sortir('bordage', C, H, .22, 82)
    n = 1024; tu, fb = outils(n); C, H = rouille(n, tu, fb); C = coulures(C, H, n, tu, [100, 480, 800], '#b86020', .55, 120); sortir('rouille', C, H, .34)
    # le pont : des bordages de pin de douze centimètres, creusés, disjoints, l'acier rouillé dessous
    y, x = np.mgrid[0:n, 0:n]; Cr, Hr = rouille(n, tu, fb); R = 32; h = n//R; r = y//h; dy = y % h; fil = tu(16, 512)*.6+tu(64, 512)*.4; to = np.array([g.uniform(.6, 1.25) for _ in range(R)])[r]; C = mx(np.ones((n, n, 3))*hx('#6a5a48'), hx('#2e241b'), sm(.45, .7, fil)); C = mx(C, hx('#8d8370'), sm(.58, .74, fb(16))*.6)*to[..., None]
    bo = np.array([g.integers(n) for _ in range(R)])[r]; dx = np.minimum((x-bo) % n, (bo-x) % n); jo = np.maximum(np.clip(1.4-np.minimum(dy, h-1-dy)/2.2, 0, 1), np.clip(1-dx/2.5, 0, 1)); use = fb(8)*.7+np.array([g.uniform(-.09, .09) for _ in range(R)])[r]+.3*tu(64, 32); parti = sm(.565, .60, use); H = fil*3-jo*5+(1-parti)*7; C = mx(C, hx('#0d0906'), jo*.85); C = C*(1-parti[..., None])+Cr*.75*parti[..., None]; H = H+Hr*parti*.6; C = mx(C, hx('#a08d6c'), sm(.62, .75, fb(8))*.35); sortir('pontepave', C, H, .26)
    # la rusticle : la rouille vivante, en filets et en alvéoles
    n = 512; tu, fb = outils(n); f = tu(64, 8)*.6+tu(128, 16)*.4; al = tu(128); C = mx(np.ones((n, n, 3))*hx('#c9713a'), hx('#5a2410'), sm(.55, .30, f)); C = mx(C, hx('#efb062'), sm(.58, .78, f)*.75); C = mx(C, hx('#3a160a'), sm(.30, .16, al)*.8); C *= (.8+.4*tu(256))[..., None]; sortir('rusticle', C, f*6+sm(.2, .4, al)*3, .5)
if 'peau' in sys.argv: peau(); sys.exit()
# ------------------------------------------------------------------ les outils : tout est donné dans le repère du jeu
def boite0(x0, x1, y0, y1, z0, z1, m, L=None):   # une boîte toute simple, pour les petites choses
    V = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]; G.add(V, [np.array([(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)])], m, L=L, ang=30)
def B(m, x0, x1, y0, y1, z0, z1, b=.03, L=None): x0, x1 = min(x0, x1), max(x0, x1); z0, z1 = min(z0, z1), max(z0, z1); x1-x0 > 1e-3 and y1-y0 > 1e-3 and z1-z0 > 1e-3 and (boite0(x0, x1, -z1, -z0, y0, y1, m, L) if b <= .016 or LEG else bx(x0, x1, -z1, -z0, y0, y1, m, b, L))
gj = lambda P: [(p[0], -p[2], p[1]) for p in P]
def TU(P, r, m, seg=8, L=9): tube(gj(P), r, m, N_(seg, max(4, seg//2+1)), L)
def LI(P, r, m, seg=8, k=6): O = courbe(gj(P), N_(k, max(2, k//2))); rr = r if isinstance(r, (list, tuple)) else [r]*len(P); tube(O, np.interp(np.linspace(0, 1, len(O)), np.linspace(0, 1, len(rr)), rr), m, N_(seg, max(4, seg//2+1)), 9)
def NA(P, m, **k): nappe([[(x, -z, y) for x, y, z in l] for l in P], m, **k)
def TO(x, y, z, prof, m, seg=20): lathe(x, -z, y, prof, m, N_(seg, max(7, int(seg*.55))), 9)
def AT(x=0, y=0, z=0, ry=0, rx=0, rz=0, sc=1.): return G.at(x, -z, y, rz=ry, rx=rx, ry=-rz, sc=sc)
def anneau(c, u, v, R, r, m, n=20, s=6, a0=0, a1=TAU): c, u, v = map(lambda q: A_(*q), (c, u, v)); n = N_(n, max(8, n//2)); TU([tuple(c+R*(u*cos(a)+v*sin(a))) for a in np.linspace(a0, a1, n+1)], r, m, s)
def disque(c, u, v, R, m, n=20): c, u, v = map(lambda q: A_(*q), (c, u, v)); n = N_(n, 10); G.add(gj([tuple(c+R*(u*cos(a)+v*sin(a))) for a in np.arange(n)/n*TAU]), [np.arange(n)[None]], m, L=99)
def cyl(a, b, r, m, seg=10, r2=None): TU([a, tuple((A_(*a)+A_(*b))/2), b], [r, (r+(r2 or r))/2, r2 or r], m, seg)
def volute(c, u, v, R, tr, r, m, sens=1, n=26):   # une volute de fer forgé dans le plan u, v
    c, u, v = map(lambda q: A_(*q), (c, u, v)); n = N_(n, 11); T = np.linspace(0, 1, n); TU([tuple(c+R*(1-.86*t)*(u*cos(t*tr*TAU)+sens*v*sin(t*tr*TAU))) for t in T], [r*(1-.35*t) for t in T], m, 6)
yPont = lambda x: 14+1.7*max(0, 1-x/38)**2 if x < 38 else 11 if x < 58 else 14
yBord = lambda x: yPont(x) if x < 38 else 12.3 if x < 58 else 14
def demi(x, y):
    if x < 0: return .12
    f = 1-(1-x/46)**2.3 if x < 46 else 1; fl = 1-.16*(1-x/34)*(1-min(1, max(0, (y+4)/19))) if x < 34 else 1; return max(.12, W0*f*fl)
b1 = lambda x, y, z: float(bruit(A_([x, y, z])*1.+40)[0]) if False else float(bruit(np.array([[x+40, y+40, z+40]]))[0])
def murL(m, x0, x1, zA, zB, y0, y1, T):   # un mur le long du navire, percé
    x = x0
    for a, b, ya, yb in T:
        if a > x: B(m, x, a, y0, y1, zA, zB)
        if ya > y0: B(m, a, b, y0, ya, zA, zB)
        if yb < y1: B(m, a, b, yb, y1, zA, zB)
        x = b
    if x < x1: B(m, x, x1, y0, y1, zA, zB)
def murT(m, xA, xB, z0, z1, y0, y1, T):
    z = z0
    for a, b, ya, yb in T:
        if a > z: B(m, xA, xB, y0, y1, z, a)
        if ya > y0: B(m, xA, xB, y0, ya, a, b)
        if yb < y1: B(m, xA, xB, yb, y1, a, b)
        z = b
    if z < z1: B(m, xA, xB, y0, y1, z, z1)
def cadreL(a, b, ya, yb, z, s, m='fer', e=.07, bar=0):   # l'encadrement d'une baie du mur long ; z : la face, s : le dehors
    f = lambda x0, x1, y0, y1: B(m, x0, x1, y0, y1, z-s*.03, z+s*.05, .015, 9); f(a-e, b+e, yb, yb+e); f(a-e, b+e, ya-e, ya); f(a-e, a, ya, yb); f(b, b+e, ya, yb)
    for q in range(1, bar+1): x = a+(b-a)*q/(bar+1); rg.random() < .75 and B(m, x-.025, x+.025, ya, yb, z-s*.05, z-s*.01, .01, 9)
def cadreT(a, b, ya, yb, x, s, m='fer', e=.07, bar=0):
    f = lambda z0, z1, y0, y1: B(m, x-s*.03, x+s*.05, y0, y1, z0, z1, .015, 9); f(a-e, b+e, yb, yb+e); f(a-e, b+e, ya-e, ya); f(a-e, a, ya, yb); f(b, b+e, ya, yb)
    for q in range(1, bar+1): z = a+(b-a)*q/(bar+1); rg.random() < .75 and B(m, x-s*.05, x-s*.01, ya, yb, z-.025, z+.025, .01, 9)
def tole(w, l, ep=.03, cour=.8, m='rou', dech=.35):   # une tôle arrachée : tordue, le bord déchiqueté ; elle part de x = 0 vers +x
    nu, nv = N_(9, 5), N_(9, 5); a, b, c = rnd(-1, 1)*cour, rnd(-1, 1)*cour*.6, rnd(0, 9); L = [l*(1-dech*rg.random()) for _ in range(nv)]
    f = lambda i, j, o: (L[j]*i/(nu-1), a*(i/(nu-1))**2*l*.45+b*((j/(nv-1)-.5)*2)**2*w*.3*(i/(nu-1))+.10*sin(i*1.3+j*1.1+c)+o, (j/(nv-1)-.5)*w*(1-.2*(i/(nu-1))**2*rg.random()))
    P = [[f(i, j, 0) for i in range(nu)] for j in range(nv)]; NA(P, m, double=True); NA([[(x, y-ep, z) for x, y, z in l_] for l_ in P], m)
def poutre(a, b, h, m='fer', tord=0.):   # une poutrelle en I
    a, b = A_(*a), A_(*b); d = b-a; l = np.linalg.norm(d); d /= l; w = np.cross(d, (0, 1, 0)); w = w/np.linalg.norm(w) if np.linalg.norm(w) > .1 else A_(0, 0, 1); v = np.cross(w, d); n = N_(7, 4) if tord else 2; e = h*.42; T = np.linspace(0, 1, n); c = [a+d*l*t+v*tord*t*t+w*tord*.4*sin(t*3) for t in T]
    for y in (-h/2, h/2): NA([[tuple(p+v*(y+q)+w*z) for p in c] for q, z in ((-.02, -e), (.02, -e), (.02, e), (-.02, e), (-.02, -e))], m, vers='dehors')
    NA([[tuple(p+v*y+w*z) for p in c] for y, z in ((-h/2, -.015), (h/2, -.015), (h/2, .015), (-h/2, .015), (-h/2, -.015))], m, vers='dehors')
# ------------------------------------------------------------------ la coque et les ponts, par tranches
def flancs(x0, x1, yb):
    n = max(2, int((x1-x0)/N_(.55, 1.5)))+1; X = np.linspace(x0, x1, n)
    if x0 == 0: X = x1*np.linspace(0, 1, n)**1.35
    for s in S2:
        T = []; U = []; NJ = N_(37, 13)
        for j in range(NJ):
            l = []; u = []
            for x in X: y = -4+(yb(x)+4)*j/(NJ-1); vi = int((y+4)//2) % 2; bo = .16*(b1(x*.22, y*.35, s*3.)-.5)+.07*(b1(x*.8, y*.9, s*7.)-.5) if x > .8 else 0; l.append((x, y, s*(demi(x, y)+.035*vi+bo*min(1, x/4)))); u.append((x, y+4))
            T.append(l); U.append(u)
        NA(T, 'bord', uv=U, L=99, vers=(0, -s, 0)); TU([(x, yb(x)-.02, s*(demi(x, yb(x))+.03)) for x in X], .075, 'fer', 6); TU([(x, yb(x)-1.05, s*(demi(x, yb(x)-1.05)+.07)) for x in X], .05, 'fer', 5)
def pont(x0, x1, yf, ins, trou=None):   # le pont bombé, ses bordages mangés
    dx = N_(.5, 1.3); X = sorted(set([round(v, 3) for v in np.linspace(x0, x1, max(3, int((x1-x0)/dx)))]+(list(trou[:2]) if trou else []))); w = lambda x: max(.05, demi(x, yf(x))-ins); nk = N_(14, 6); P = []
    for x in X:
        W = w(x); Z = [-W+(W-trou[2])*k/nk for k in range(nk+1)]+[W-(W-trou[2])*k/nk for k in range(nk, -1, -1)] if trou and W > trou[2]+.4 else np.linspace(-W, W, 2*nk+2); P.append([(x, yf(x)+.2*(1-(z/W)**2)+.05*(b1(x*.7, 3, z*.7)-.5), z) for z in Z])
    V = np.array(gj([p for l in P for p in l])); ni = 2*nk+2; F = []
    for i in range(len(X)-1):
        for k in range(ni-1):
            if trou and trou[0] < (X[i]+X[i+1])/2 < trou[1] and k == nk: continue
            if trou and trou[0] < (X[i]+X[i+1])/2 < trou[1] and abs(sum(P[i][q][2]+P[i+1][q][2] for q in (k, k+1))/4) < trou[2]: continue
            F.append((i*ni+k, i*ni+k+1, (i+1)*ni+k+1, (i+1)*ni+k))
    G.add(V, [np.array(F)], 'pnt', L=99)
def ecoutille(x0, x1, hw, y, fermee=False):   # le surbau, ses cornières, ses taquets
    for a, b, c, d in ((x0, x1, -hw, -hw+.16), (x0, x1, hw-.16, hw), (x0, x0+.16, -hw, hw), (x1-.16, x1, -hw, hw)): B('rou', a, b, y-.1, y+.62, c, d, .02, .6)
    for s in S2: B('fer', x0-.06, x1+.06, y+.56, y+.66, s*hw-.02, s*hw+.09*s, .02); [B('fer', x-.03, x+.03, y, y+.5, s*hw, s*(hw+.13), .015) for x in np.arange(x0+.3, x1, .62)]
    if fermee:
        B('noi', x0+.16, x1-.16, y+.2, y+.24, -hw+.16, hw-.16)
        for z in np.arange(-hw+.35, hw-.2, .42):
            if rg.random() < .6:
                with AT((x0+x1)/2+rnd(-.1, .1), y+rnd(.48, .56), z, rx=rnd(-.08, .08), rz=rnd(-.06, .06)): B('bos', -(x1-x0)/2+.1, (x1-x0)/2-.1-rnd(0, 1.4), -.04, .04, -.17, .17, .015, .7)
def lettre(ch, h=.62):   # une capitale à empattements, creusée dans la tôle : des plats de fer
    w = h*.5; t = .085; e = lambda x, y, l=.2: B('por', x-l/2, x+l/2, y-.022, y+.022, 0, .035, .006, 9)
    if ch in 'TI':
        B('por', -t/2, t/2, 0, h, 0, .035, .008, 9); e(0, 0)
        if ch == 'T': B('por', -w*.55, w*.55, h-.045, h, 0, .035, .008, 9); [B('por', s*w*.55-.018, s*w*.55+.018, h-.14, h, 0, .035, .006, 9) for s in S2]
        else: e(0, h)
    pl = lambda a, b, r: NA([[(a[0]-r, a[1], z), (b[0]-r, b[1], z)] if q < 0 else [(a[0]+r, a[1], z), (b[0]+r, b[1], z)] for q, z in ((-1, 0), (-1, .035), (1, .035), (1, 0))], 'por', L=9)
    if ch == 'A': pl((-w*.5, 0), (0, h), .02); pl((w*.5, 0), (0, h), .045); B('por', -w*.28, w*.28, h*.32, h*.38, 0, .034, .006, 9); e(-w*.5, 0, .16); e(w*.5, 0, .18)
    if ch == 'N': [B('por', s*w*.45-.02, s*w*.45+.02, 0, h, 0, .035, .006, 9) for s in S2]; pl((w*.45, 0), (-w*.45, h), .045); e(-w*.45, 0, .16); e(w*.45, h, .16); e(-w*.52, h, .12)
    if ch == 'C': A = np.linspace(.75, TAU-.75, N_(20, 9)); NA([[(w*.62*cos(a)*q, h/2+h*.5*sin(a)*(1-(1-q)*.35), z) for a in A] for q, z in ((1, 0), (1, .035), (.74, .035), (.74, 0))], 'por', L=9); B('por', w*.44, w*.48, h*.68, h*.88, 0, .035, .006, 9)
def dh0():
    flancs(0, 38, yPont); pont(0, 38, yPont, .04, (19.66, 22.84, 1.84)); TU([(.0, y, 0) for y in np.linspace(-4, yPont(0)+.12, 12)], .19, 'rou', 8)
    y = lambda x: yPont(x)
    ecoutille(19.5, 23, 2, y(23)-.02)
    for s in S2:   # le brise-lames, les écubiers de pont, le chemin des chaînes, les caillebotis d'aération
        NA([[(26+a*1.8, y(26)+.1+h, s*(.2+a*6.2)) for a in np.linspace(0, 1, N_(10, 5))] for h in (0, .75, .8, .8, 0)], 'rou', double=True); [B('fer', 26+a*1.8+.02, 26+a*1.8+.5, y(27), y(27)+.5-.1*k, s*(.2+a*6.2)-.02, s*(.2+a*6.2)+.02, .01) for k, a in enumerate((.12, .4, .7, .95))]
        TO(5, y(5)-.05, s*2.9, [(.34, -.3), (.36, .08), (.46, .17), (.56, .14), (.60, .02), (.60, -.1)], 'fer', 24); disque((5, y(5)+.0, s*2.9), (1, 0, 0), (0, 0, -1), .36, 'noi'); NA([[(x, y(x)+.215+.012*(q in (0, 3)), s*(2.1+(11-x)*.122+z)) for x in np.linspace(5.6, 10.4, N_(9, 4))] for q, z in enumerate((-.32, -.28, .28, .32))], 'fer')
        for x, z in ((14, 5.2), (24.5, 6.4), (34, 5.8)): TO(x, y(x)+.1, s*z, [(.22, 0), (.22, .5), (.34, .55), (.36, .68), (.2, .82), (0, .84)], 'fer', 16)
        for i, ch in enumerate('TITANIC'):
            x = 4.4+i*.95 if s > 0 else 10.1-i*.95; p = (demi(x+.1, 13.55)-demi(x-.1, 13.55))/.2; ang = math.atan2(-p, s)
            with AT(x, 13.24, s*(demi(x, 13.4)+.05), ry=ang, rx=.05): lettre(ch)
        for k in range(N_(7, 3)): x = rnd(2, 36); q = rnd(4, 12); B('fer', x, x+rnd(1, 2.4), q, q+.05, s*demi(x, q)-.02, s*(demi(x, q)+.09), .01) if x > 20 else None
    B('fer', .2, 1.4, y(1)+.15, y(1)+.32, -.16, .16, .03); LI([(.15, y(0)+.1, 0), (.1, y(0)+1.3, 0), (.0, y(0)+2.3, 0)], .05, 'fer')
def dh1():   # le puits avant : les cloisons, leurs portes, les pavois, les écoutilles, les treuils
    flancs(38, 58, yBord); pont(38.05, 58, lambda x: 11, .3)
    for x0, x1, s, h in ((37.8, 38.1, 1, 14.1), (57.9, 58.2, -1, 14.05)):
        w = 12.05 if s > 0 else 13.9; w = demi(38, 11)-.1 if s > 0 else 13.9; B('pei', x0, x1, 11, h, -w, w, .03, 1.); xf = x1 if s > 0 else x0
        for z in np.arange(-w+.8, w-.4, 1.5): B('fer', xf-.02, xf+s*.09, 11, h-.1, z-.04, z+.04, .01)
        B('fer', xf-.05, xf+s*.16, h-.12, h+.02, -w, w, .02)
        for z in (3, -4.2) if s > 0 else (3.4, -4.6): B('noi', xf, xf+s*.012, 11.05, 13, z, z+1.2, .002); cadreT(z, z+1.2, 11.1, 13, xf, s, 'fer', .09)
        for z in (-8.5, -6.8, 6.8, 8.5): anneau((xf+s*.02, 12.6, z), (0, 0, 1), (0, 1, 0), .2, .045, 'bro'); disque((xf+s*.01, 12.6, z), (0, 0, -s), (0, 1, 0), .19, 'ver')
    for s in S2:
        for a, b, z0, z1 in ((38.1, 46, 13.45, 13.8), (46, 57.9, 13.7, 14)): B('rou', a, b, 11, 12.3, s*z0, s*z1, .03, .9)
        for x in np.arange(39, 58, 1.4): NA([[(x, 11.1, s*12.7), (x, 12.2, s*13.6)], [(x+.05, 11.1, s*12.7), (x+.05, 12.2, s*13.6)]], 'fer', double=True); B('fer', x, x+.05, 11, 12.2, s*13.4, s*13.62, .005)
        for x in (41, 47.5, 54.5): B('noi', x, x+.8, 11.1, 11.45, s*13.43, s*13.44, .002)
    ecoutille(42, 45.5, 2.2, 11.1, True); ecoutille(50.5, 54, 2.2, 11.1, True)
def fenB(x, s, z=13.4, w=.42, y0=14.85, y1=16.25):   # une fenêtre du pont B : la glace noire, le châssis, son linteau
    B('ver', x-w, x+w, y0, y1, s*(z-.02), s*(z+.012), .002, 9); cadreL(x-w, x+w, y0, y1, s*z, s, 'fer', .065, 1)
def superst(x0, x1):
    ZO = 13.4; dans = lambda a, b: (max(a, x0), min(b, x1)) if min(b, x1) > max(a, x0)+.01 else None
    def bl(m, a, b, y0, y1, z0, z1, L=None): q = dans(a, b); q and B(m, *q, y0, y1, z0, z1, .03, L)
    # le pont B fermé, ses fenêtres, ses bandeaux
    for a, b, z0, z1 in ((60, 76, -ZO, ZO), (76, 81, 2.6, ZO), (76, 81, -ZO, -2.6), (81, 87, -ZO, ZO), (87, 92, 3.2, ZO), (87, 92, -ZO, -3.2), (92, 134, -ZO, ZO)): bl('pei', a, b, 14, 17, z0, z1)
    for s in S2:
        for x in np.arange(61.3, 133.2, 1.42):
            if x0+.6 < x < x1-.6: fenB(x, s)
        for y, h, e in ((16.86, .2, .12), (14.0, .16, .1), (14.62, .06, .05)): bl('fer', 60, 134, y, y+h, s*ZO, s*(ZO+e))
        bl('fer', 60, 126, 19.86, 20.12, s*ZO, s*(ZO+.14)); bl('fer', 60, 126, 20.3, 20.46, s*(ZO-.05), s*(ZO+.1))
        # la galerie du pont A : ses grandes baies, ses montants ; les cabines
        T = [(x, x+2.4, 17.9, 19.4) for x in np.arange(61.2, 132, 3.2)]; f = lambda T, a, b: [(max(p, a), min(q, b), r, t) for p, q, r, t in T if min(q, b) > max(p, a)+.01]; q = dans(60.4, 134)
        if q: murL('pei', *q, s*13, s*ZO, 17, 20, f(T, *q))
        for a, b, ya, yb in T:
            if x0 <= a and b <= x1:
                cadreL(a, b, ya, yb, s*ZO, s, 'fer', .08, 2)
                for sx, xa in ((1, a), (-1, b)): NA([[(xa+sx*.32*(1-cos(t)), yb-.32*(1-sin(t)), z) for t in np.linspace(0, pi/2, N_(6, 3))] for z in (s*13.05, s*13.35)], 'fer', double=True); NA([[(xa+sx*.32*(1-cos(t)), yb-.32*(1-sin(t)), s*13.36) for t in np.linspace(0, pi/2, N_(6, 3))], [(xa, yb, s*13.36)]*N_(6, 3)], 'pei', double=True)
        T2 = []
        for xa in range(62, 132, 5): T2 += [(87.4, 91.6, 17, 19.6)] if xa == 87 else [(xa+1.4, xa+2.8, 17, 19.3), (xa+3.4, xa+4.5, 17.9, 19.2)]
        q = dans(60.4, 132.2)
        if q: murL('pec', *q, s*9.2, s*9.6, 17, 20, f(T2, *q))
        for a, b, ya, yb in T2:
            if x0 <= a and b <= x1: cadreL(a, b, ya, yb, s*9.6, s, 'boi', .1); cadreL(a, b, ya, yb, s*9.2, -s, 'boi', .1); ya > 17 and B('por' if rg.random() < .3 else 'ver', a, a+(b-a)*rnd(.3, 1), ya, ya+(yb-ya)*rnd(.2, .6), s*9.38, s*9.4, .004, 9)
        for xa in range(62, 133, 5): bl('pec', xa-.1, xa+.1, 17, 20, s*3.2, s*9.2)
        bl('pec', 76, 81, 17, 20, s*2.6, s*3.2)
        # le plafond de la galerie : ses barrots, le bordé du pont au sol
        for x in np.arange(61, 126, 1.6): x0 < x < x1 and B('fer', x-.04, x+.04, 19.78, 20, s*9.6, s*13, .01, 9)
        bl('pnt', 60.4, 134, 17, 17.05, s*9.6, s*13); bl('pnt', 60.4, 132.2, 17, 17.03, s*3.2, s*9.2)
    if x0 <= 60:
        T = [(-11, -8.6, 17.9, 19.4), (-5.5, -3.1, 17.9, 19.4), (3.1, 5.5, 17.9, 19.4), (8.6, 11, 17.9, 19.4)]; murT('pei', 60, 60.4, -ZO, ZO, 17, 20, T); [cadreT(a, b, c, d, 60, -1, 'fer', .08, 2) for a, b, c, d in T]
        for z in np.arange(-12.4, 12.6, 1.55): B('ver', 59.985, 60.01, 14.95, 16.3, z-.42, z+.42, .002, 9); cadreT(z-.42, z+.42, 14.95, 16.3, 60, -1, 'fer', .065, 1)
        for y, h in ((16.86, .2), (14, .16), (19.86, .26)): B('fer', 59.86, 60, y, y+h, -ZO, ZO, .02)
        for s in S2:   # les ailes de la passerelle et leurs abris
            B('pnt', 60.4, 62, 20.15, 20.4, s*ZO, s*15.4); LI([(60.6, 17.2, s*13.45), (60.8, 19, s*13.9), (61.1, 20.1, s*15.1)], .09, 'fer'); LI([(61.8, 17.2, s*13.45), (61.7, 19, s*13.9), (61.4, 20.1, s*15.1)], .09, 'fer')
        for z in np.arange(-9, 9.1, 3): B('rou', 60.42, 60.52, 20.4, 20.4+rnd(.12, .7), z-rnd(.8, 1.4), z+rnd(.8, 1.4), .02)   # (le bas de la timonerie, arasée)
        for z in (-4.2, 4.2): TU([(62.8, 20.4, z), (62.8, 20.62, z)], .3, 'fer', 10)
    for a, b in ((60.4, 62), (62, 76), (81, 87), (92, 132.2)): bl('pec', a, b, 17, 20, -9.6 if a == 60.4 else -3.2, 9.6 if a == 60.4 else 3.2)
    if x1 >= 134: B('pec', 132.2, 134, 17, 20, -13, 13)
    # le pont des embarcations
    for a, b, z0, z1 in ((60, 76, -ZO, ZO), (76, 81, 2.6, ZO), (76, 81, -ZO, -2.6), (81, 87, -ZO, ZO), (87, 92, 3.2, ZO), (87, 92, -ZO, -3.2), (92, 126, -ZO, ZO)): bl('pnt', a, b, 20, 20.4, z0, z1, N_(.9, 2.2))
    for a, b, hw in ((76, 81, 2.6), (87, 92, 3.2)):
        if x0 <= a and b <= x1:
            for p, q, c, d in ((a, b, -hw-.2, -hw), (a, b, hw, hw+.2), (a-.2, a, -hw-.2, hw+.2), (b, b+.2, -hw-.2, hw+.2)): B('fer', p, q, 20.4, 20.75, c, d, .02, .7)
    if x0 <= 76 < x1:   # le pied de la première cheminée : une collerette ovale, déchirée
        A = np.linspace(0, TAU, N_(49, 21)); NA([[(78.5+(3.15+e)*cos(a), 20.4+h*(1 if h < .5 else .55+.9*b1(a*1.7, 2, 5)), (3.35+e)*sin(a)) for a in A] for e, h in ((.35, 0), (.12, .16), (0, .3), (-.02, .8), (.04, 1.15), (.0, 1.15), (-.06, .8), (-.06, .1))], 'rou', double=True)
        for k in range(8): a = k/8*TAU+.3; cyl((78.5+3.5*cos(a), 20.4, 3.7*sin(a)), (78.5+3.2*cos(a), 21.1, 3.4*sin(a)), .04, 'fer', 6)
        for z in (-2.6, 2.6): B('noi', 76, 81, 11, 14, z-.1, z+.1)
        B('noi', 76, 81, 10.6, 11, -2.6, 2.6); B('noi', 75.8, 76, 11, 14, -2.8, 2.8); B('noi', 81, 81.2, 11, 14, -2.8, 2.8)
        for z in (-1.8, 0, 1.8): poutre((76.1, 14+z*.3, z), (80.9, 14.6-z*.4, z+.4), .22, 'fer', -.5)
def maison():   # la maison des officiers ; à tribord, la paroi tombée
    y0, y1 = 20.4, 23.2; F_ = lambda a: (a, a+1, 21.3, 22.4); T = [(-4, -3, 21.3, 22.4), (-1.6, -.6, 21.3, 22.4), (.6, 1.6, 21.3, 22.4), (3, 4, 21.3, 22.4)]; murT('pei', 63, 63.3, -5.5, 5.5, y0, y1, T); [cadreT(a, b, c, d, 63, -1, 'boi', .08) for a, b, c, d in T]
    T1 = [F_(64), F_(66.5), F_(69), F_(71.5), (73.4, 74.2, 21.3, 22.4)]; T3 = [F_(64), (66.6, 71.2, y0, y1), F_(72.4)]; murL('pei', 63, 75, 5.2, 5.5, y0, y1, T1); murL('pei', 63, 75, -5.5, -5.2, y0, y1, T3); [cadreL(a, b, c, d, 5.5, 1, 'boi', .08) for a, b, c, d in T1]; [cadreL(a, b, c, d, -5.5, -1, 'boi', .08) for a, b, c, d in T3 if c > y0]; murT('pei', 74.7, 75, -5.5, 5.5, y0, y1, [(-1, 0, y0, 22.5)])
    for a, b, c, d in ((63, 66.6, -5.5, 5.5), (66.6, 71.2, -2, 5.5), (71.2, 75, -5.5, 5.5)): B('rou', a, b, y1, y1+.12, c, d, .03, .8)
    for s in S2: s > 0 and B('fer', 62.85, 75.15, y1+.05, y1+.27, 5.45, 5.68, .02); B('fer', 62.8, 63.02, y1+.05, y1+.27, -5.6, 5.6, .02)
    for x, a in ((67.6, .5), (69.9, -.4)):
        with AT(x, 20.5, -5.9, ry=pi/2+.2+a*.3, rz=1.05): tole(2.1, 2.4, .04, .5, 'pei')
    for x in (67.3, 68.6, 70.1): poutre((x, 23.1, -2), (x+rnd(-.3, .3), 22.2+rnd(-.3, .5), -5.2), .12, 'fer', -.35)
    for i in range(5): LI([(66.7+i, 22.9, -5.4), (66.9+i, 22.3-.2*i % .7, -5.7), (66.6+i, 21.6, -5.5)], .025, 'fen')
    B('pec', 71, 71.12, y0, y1, -5.2, -2, .02); B('pec', 66.7, 71, y0, y1, -2.06, -1.94, .02); [B('por', 66.8+.31*(k % 14), 67.08+.31*(k % 14), 20.6+.31*(k//14), 20.88+.31*(k//14), -2.09, -2.06, .008, 9) for k in range(56) if rg.random() < .72]   # (les carreaux de faïence de la salle de bains)
    B('pnt', 63.3, 74.7, 20.4, 20.44, -5.2, 5.2)
    TO(68, 23.3, 2, [(.35, 0), (.35, .5), (.5, .6), (.5, .75), (.2, .9), (0, .92)], 'fer'); TO(72.5, 23.3, -2.5, [(.3, 0), (.3, .35), (.42, .4), (.4, .5), (0, .6)], 'fer'); B('fer', 65, 67, 23.3, 23.62, -1.2, 1.2, .05)
def dh2(): superst(60, 81.01); flancs(58, 81, yBord); pont(58, 60.2, lambda x: 14, .02); maison()
def dh3(): superst(81.01, 107.5); flancs(81, 107.5, yBord); [B('fer', x-.6, x+.6, 20.4, 21.1, s*8.6, s*9.8, .04) or [B('ver', x-.5+.36*k, x-.24+.36*k, 21.1, 21.13, s*8.7, s*9.7, .004, 9) for k in range(3)] for x in (96, 105) for s in S2]
def dechirure():
    XE = 139.6
    for y in (2.4, 5, 7.6, 10.2, 12.4, 14):   # les ponts sectionnés, leurs barrots, leurs tôles retournées
        for z in np.arange(-12.6, 12.7, 1.5):
            if 5 < y < 8.2 and 3.4 < z < 8: continue
            l = rnd(.4, 3.4); poutre((XE-.5, y-.14, z), (XE+l, y-.14-rnd(0, .8)*l*.4, z+rnd(-.4, .4)), .24, 'fer', -rnd(0, .9))
            if rg.random() < .8:
                with AT(XE, y, z+.7, rz=rnd(-.35, .1), ry=rnd(-.15, .15)): tole(rnd(1.2, 2.2), rnd(.5, 3.2), .04, rnd(.3, 1.3), 'rou' if y < 14 else 'pnt', .5)
    for s in S2:   # le bordé ouvert comme une boîte
        for y in np.arange(-2.5, 13.4, 1.35):
            with AT(XE+.3, y, s*13.95, rx=pi/2, ry=-s*rnd(.05, .75)): tole(rnd(1.2, 1.9), rnd(1, 4), .04, rnd(.4, 1.5), 'bord', .55)
        for y in np.arange(-2, 14, 2.1): poutre((XE-1, y, s*13.6), (XE+rnd(.6, 2.6), y+rnd(-.5, .5), s*rnd(12.6, 15)), .22, 'fer', rnd(-.6, .6))
    for i in range(N_(26, 12)):   # les tuyaux, les câbles
        a = (XE-.3, rnd(1, 13.6), rnd(-12.5, 12.5))
        if 3.6 < a[2] < 8 and 4.4 < a[1] < 8.6: continue
        l = rnd(1, 4.5); LI([a, (a[0]+l*.4, a[1]-.1*l, a[2]+rnd(-.4, .4)), (a[0]+l*.8, a[1]-.5*l*rnd(.2, 1), a[2]+rnd(-.9, .9)), (a[0]+l, a[1]-l*rnd(.5, 1.1), a[2]+rnd(-1, 1))], rnd(.03, .13), 'fen' if i % 3 else 'bro', 7)
def dh4():
    superst(107.5, 134); flancs(107.5, 140, yBord); pont(134, 140, lambda x: 14, .02); murT('noi', 139.55, 139.8, -13.8, 13.8, -4, 14, [(4.5, 7, 5.2, 7.8)]); B('noi', 133.8, 134, 14, 20, -13, 13); dechirure()
    n = N_(19, 9); X = np.linspace(125.8, 134.4, N_(10, 5)); Z = np.linspace(-13.4, 13.4, n); f = lambda x, z, o: (x+(.8*b1(z*.6, 3, 9) if x > 134 else 0), 20.42-.22*(x-126)-.05*(x-126)*b1(z*.3, 2, x*.3)*1.6+o, z); NA([[f(x, z, 0) for x in X] for z in Z], 'pnt', double=True); NA([[f(x, z, -.3) for x in X] for z in Z], 'rou')   # l'arrière, affaissé
    for z in np.arange(-12.5, 13, 1.7):
        with AT(134.2, 18.4, z, rz=rnd(-1.2, -.2)): tole(1.5, rnd(.6, 2.4), .04, 1.2, 'rou', .6)
    for i in range(9):
        with AT(rnd(127, 133), rnd(19.6, 20.5), rnd(-11, 11), ry=rnd(0, 6), rz=rnd(-.1, .5)): tole(rnd(1.4, 3), rnd(1.6, 3), .04, 1., 'pei' if i % 2 else 'rou')
def mat_():   # le mât de misaine, tombé vers la passerelle : ses frettes, la porte de l'échelle, le nid-de-pie, ses haubans
    a, b = A_(35.6, 14.3, .3), A_(61.4, 22.6, 1.6); d = (b-a); u = d/np.linalg.norm(d); pt = lambda t: a+d*t; rr = lambda t: .48-.18*t+.03*(b1(t*40, 1, 1)-.5); TU([tuple(pt(t)-A_(0, .25*sin(pi*t), 0)) for t in np.linspace(0, 1, N_(40, 16))], [rr(t) for t in np.linspace(0, 1, N_(40, 16))], 'rou', N_(20, 10))
    q = np.cross(u, (0, 0, 1)); q /= np.linalg.norm(q); w = np.cross(u, q)
    for t in np.arange(.06, 1, .085): c = pt(t)-A_(0, .25*sin(pi*t), 0); anneau(tuple(c), tuple(q), tuple(w), rr(t)+.015, .035, 'fer', 22, 6)
    c = pt(.55)-A_(0, .25*sin(pi*.55), 0); n = N_(26, 13)   # le nid-de-pie, sa cuve de tôle béante
    NA([[tuple(c+u*h+r*(q*cos(t)+w*sin(t))) for t in np.linspace(0, TAU, n+1)] for r, h in ((.44, -.62), (.80, -.60), (.84, .55), (.88, .60), (.84, .62), (.80, .55), (.76, -.55), (.42, -.57))], 'rou', double=True); [anneau(tuple(c+u*h), tuple(q), tuple(w), .85, .03, 'fer', 26, 5) for h in (-.4, .05, .4)]
    for s in S2: LI([tuple(pt(.70)), (52, 16, s*5), (47, 11.4, s*9), (44.5, 11.2, s*11.5)], .03, 'fen', 6); LI([tuple(pt(.92)), (58, 19, s*4), (55, 13, s*7.5), (54.5, 11.3, s*8)], .022, 'fen', 6)
    TO(35.2, 14.0, .3, [(.95, 0), (.95, .1), (.74, .16), (.68, .5), (.60, .55), (.52, .42), (0, .38)], 'fer', 24); [boule(35.2+.85*cos(t), -(.3+.85*sin(t)), 14.12, .05, 'fer', nu=6, nv=4) for t in np.arange(12)/12*TAU]
def debris():   # le champ de débris : des tôles, des poutres, des pans de mur (le sol est à peu près plat ; tout est un peu enfoncé)
    for i in range(N_(24, 14)):
        x, z = rnd(145, 198), rnd(-30, 30)
        if abs(z-9) < 3 and abs(x-158) < 4 or abs(z+7) < 3 and abs(x-168) < 4: continue
        with AT(x, sol(x, z)+rnd(-.05, .3), z, ry=rnd(0, 6.3), rz=rnd(-.15, .4), rx=rnd(-.2, .2)): tole(rnd(1.5, 3.6), rnd(2, 6), .05, rnd(.3, 1.1), ('bord', 'rou', 'pei', 'pnt')[i % 4])
    for i in range(N_(14, 9)): x, z = rnd(144, 196), rnd(-28, 28); poutre((x, sol(x, z)+.2, z), (x+rnd(-6, 6), sol(x, z)+rnd(.4, 2.5), z+rnd(-6, 6)), .3, 'fer', rnd(-.8, .8))
    for x, z, r in ((150, -12, .4), (173, 6, 1.9), (188, 18, 2.6)):   # des baies entières, tombées à plat
        with AT(x, sol(x, z)+.3, z, ry=r, rx=1.3): murL('pei', -2.2, 2.2, -.1, .1, 0, 2.6, [(-1.7, -.2, .8, 2), (.3, 1.8, .8, 2)]); cadreL(-1.7, -.2, .8, 2, .1, 1, 'fer', .08, 2); cadreL(.3, 1.8, .8, 2, .1, 1, 'fer', .08, 2)
def sol(x, z):
    az = abs(z); w = demi(max(0, min(XB, x)), 0); h = .35*sin(x*.09+z*.05)*sin(z*.11-x*.03)+.18*sin(x*.31+1.3)*sin(z*.27)
    if -12 < x < XB+8: k = (max(0, 1+x/12) if x < 0 else max(0, 1-(x-XB)/8) if x > XB else 1)*(1.8+1.8*(1-max(0, x)/80) if x < 80 else 1.8-(min(XB, x)-80)/60*.6); h += k*math.exp(-max(0, az-w)**2/30)
    return h
STAT = [('dh0', dh0), ('dh1', dh1), ('dh2', dh2), ('dh3', dh3), ('dh4', dh4), ('mat', mat_), ('debris', debris)]
exec(open(ICI+'/epave_dedans.py').read()); exec(open(ICI+'/epave_pieces.py').read())
# ------------------------------------------------------------------ peser l'ombre, écrire
if __name__ == '__main__':
    PA = [a[1:] for a in sys.argv if a.startswith('=')]; PART = [a for a in sys.argv if a in ('p0', 'p1', 'p2')]; TMP = f"{OUT}/ep{'-l' if LEG else ''}"; os.makedirs(OUT, exist_ok=True); FI = dict(epave=[n for n, f in STAT], epavein=[n for n, f in DEDANS], epaveob=[n for n, f in PIECES])
    if 'joindre' in sys.argv:
        D0 = {}; [D0.update(pickle.load(open(f'{TMP}.{p}', 'rb'))) for p in ('p0', 'p1', 'p2', 'essai') if os.path.exists(f'{TMP}.{p}')]
        for f, L_ in FI.items(): c = f"{OUT}/{f}{'-l' if LEG else ''}.bin"; ecrire(c, {n: D0[n] for n in L_ if n in D0}, dict(dedans=1)); print(c, os.path.getsize(c)//1024, 'Ko', sum(len(D0[n]['T']) for n in L_), 'triangles')
        sys.exit()
    LOT = dict(p0=[n for n, f in STAT], p1=[n for n, f in DEDANS], p2=[n for n, f in PIECES])
    for n, f in STAT+DEDANS+PIECES:
        if (PA and n not in PA) or (PART and n not in LOT[PART[0]]): continue
        rg = np.random.default_rng(sum(map(ord, n))); objet(n); LD[0] = N_(2.2, 6.) if n in FI['epave'] else N_(2., 5.) if n in FI['epavein'] else 9; f()
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in G.objs if G.objs[n]}; print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    for n in D0:
        scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 3; c_.diffuse_bounces = 2; fond((1, 1, 1), 1.); ded = n in FI['epavein']; st = n in FI['epave']
        if ded:   # dedans : l'ombre des coins, pas la nuit (une lumière douce partout, par le plafond retiré au calcul)
            for x0, x1, y0, y1, z0, z1 in LUM[n]:
                for x in np.arange(x0+1.5, x1, 3.): lampe((x, -(z0+z1)/2, (y0+y1)/2+.2*(y1-y0)), 60*max(1, (y1-y0)/3)*max(1, (z1-z0)/6), (1, 1, 1), .5)
        c = cuire(o, SPP); J = lisse(D, c, r=.6 if st else .35 if ded else .06).mean(1, keepdims=True); J = remplir(D, np.repeat(J, 3, 1))[:, :1]
        if ded: J = J/max(1e-3, np.percentile(J, 78)); J = J**.62
        elif st: nz = D['N'][:, 2:3]; J = np.clip(J/(.5+.5*nz+.5*(1-nz)*.42), 0, 1.15)
        D['J'] = np.repeat(np.clip(J, 0, 1.15), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 25, 50, 98]).round(2), round(time.time()-t0), 's', flush=True)
    pickle.dump(D0, open(f"{TMP}.{PART[0] if PART else 'essai'}", 'wb'))

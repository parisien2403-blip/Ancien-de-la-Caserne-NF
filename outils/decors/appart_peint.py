# Les papiers peints, les sols, les bois et les étiquettes de l'appartement, peints par calcul et à la main (aucune photo)
#   python appart_peint.py <dossier>
import sys, os, math, numpy as np
exec(open(os.path.dirname(os.path.abspath(__file__))+'/textures.py').read().split("# --- le bois")[0]); from PIL import ImageFont
pi = math.pi; RN = np.random.default_rng(1990); flou = lambda im, r: im.filter(ImageFilter.GaussianBlur(r))
def grille(n, m, h=None): h = h or n; return np.mgrid[0:h, 0:n]*m/n
def gris(A): return np.repeat(A[..., None], 3, 2)
class Toile:   # une toile sans couture : tout ce qu'on y peint se répète de l'autre côté
    def __init__(s, w, h, fond, S=2): s.w, s.h, s.S = w, h, S; s.im = Image.new('RGB', (w*3*S//1, h*3*S//1) if 0 else (w*S, h*S), fond); s.d = ImageDraw.Draw(s.im, 'RGBA')
    def tuile(s, f, x0, x1, y0, y1):
        for dx in (-s.w, 0, s.w):
            for dy in (-s.h, 0, s.h):
                if x1+dx >= 0 and x0+dx <= s.w and y1+dy >= 0 and y0+dy <= s.h: f(dx, dy)
    def poly(s, P, c, w=None):
        P = np.asarray(P, float); (x0, y0), (x1, y1) = P.min(0)-(w or 0), P.max(0)+(w or 0)
        s.tuile(lambda dx, dy: s.d.line([tuple(q) for q in ((P+[dx, dy])*s.S)], fill=c, width=max(1, int(w*s.S)), joint='curve') if w else s.d.polygon([tuple(q) for q in ((P+[dx, dy])*s.S)], fill=c), x0, x1, y0, y1)
    def rond(s, x, y, a, b, c): T = np.linspace(0, 2*pi, 28); s.poly(np.c_[x+a*np.cos(T), y+b*np.sin(T)], c)
    def fini(s, fl=.6): return np.array(flou(s.im, fl).resize((s.w, s.h), Image.LANCZOS), float)
rgba = lambda c, a=255: (*[int(v) for v in hx(c)], a)
def mel(c, d, t): return tuple(int(v) for v in hx(c)*(1-t)+hx(d)*t)
def petale(T, x, y, a, L, l, c, al=255, cr=0):
    t = np.linspace(0, 1, 12); w = l*np.sin(pi*t**.8)**.8; cx = L*t; q = np.r_[np.c_[cx, w], np.c_[cx[::-1], -w[::-1]]]; q[:, 1] += cr*q[:, 0]**2/L; R_ = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); T.poly(q@R_+[x, y], (*c, al) if len(c) == 3 else c)
def feuilleP(T, x, y, a, L, c='#6f8248', k=.24):
    petale(T, x, y, a, L, L*k, mel(c, '#3f4f2a', RN.uniform(0, .5))); petale(T, x, y, a+.03, L*.92, L*k*.42, mel(c, '#c9cf96', .55), 150); T.poly([(x, y), (x+L*.9*math.cos(a), y+L*.9*math.sin(a))], (*mel(c, '#2d3a1c', .6), 170), L*.035)
def rose(T, x, y, r, c='#c8556a', cl='#f0b4b6', fo='#8c2c44'):   # une rose ancienne, vue de trois quarts : cinq couronnes de pétales
    for i, (q, n) in enumerate(((1., 7), (.82, 6), (.62, 5), (.44, 5), (.27, 4))):
        for j in range(n):
            a = j*2*pi/n+i*.6+RN.uniform(-.1, .1); X, Y = x+math.cos(a)*r*q*.42, y+math.sin(a)*r*q*.40; T.rond(X, Y, r*q*.52, r*q*.48, (*mel(c, fo, .25+.12*i), 235)); T.rond(X+math.cos(a)*r*.05, Y+math.sin(a)*r*.05-r*.02, r*q*.46, r*q*.42, (*mel(c, cl, RN.uniform(.25, .75)-.06*i), 235))
    T.rond(x, y, r*.13, r*.12, (*mel(fo, '#000000', .1), 230)); T.poly([(x+r*.11*t*math.cos(t*4), y+r*.11*t*math.sin(t*4)) for t in np.linspace(.3, 2.6, 24)], (*mel(c, cl, .6), 210), r*.05)
def marguerite(T, x, y, r, c='#d9566e', co='#e9b04a', n=11):
    for k, (q, m) in enumerate(((1., 0), (.72, .35))):
        for j in range(n): a = j*2*pi/n+k*.28; petale(T, x, y, a, r*q, r*.17, mel(c, '#ffffff', m+RN.uniform(0, .25)))
    T.rond(x, y, r*.24, r*.24, rgba(co)); [T.rond(x+RN.uniform(-.14, .14)*r, y+RN.uniform(-.14, .14)*r, r*.04, r*.04, rgba('#8a5a1e')) for _ in range(7)]
def tige(T, P, c='#6d7a48', w=1.4): T.poly(P, rgba(c), w)
def bouquet(T, x, y, s, k):   # un petit bouquet : tiges, feuilles, une fleur maîtresse, des boutons
    a0 = [-1.35, -1.9, -1.6, -1.2][k % 4]
    for j in range(5):
        a = a0+(j-2)*.34; L = s*(.95-.10*abs(j-2)); E = (x+math.cos(a)*L, y+math.sin(a)*L); tige(T, [(x+math.cos(a)*L*t+(j-2)*s*.05*math.sin(pi*t), y+math.sin(a)*L*t) for t in np.linspace(-.25, 1, 9)], w=s*.022)
        for t in (.35, .6, .82): [feuilleP(T, x+math.cos(a)*L*t, y+math.sin(a)*L*t, a+sg*RN.uniform(.6, 1.0), s*.24) for sg in S2_] if (j+int(t*10)) % 2 else 0
        if j in (0, 4): petale(T, *E, a, s*.16, s*.07, mel('#d9566e', '#f6c0b8', .4)); petale(T, E[0], E[1], a, s*.08, s*.05, mel('#6f8248', '#3f4f2a', .3))
        if j in (1, 3): (marguerite if k % 2 else rose)(T, *E, s*(.17 if k % 2 else .14), *(('#e2836a', '#c8862e') if k % 2 else ('#e08a5a', '#f8cfae', '#a84a2a')))
    X, Y = x+math.cos(a0)*s*.62, y+math.sin(a0)*s*.62; [feuilleP(T, X, Y, a0+pi+g, s*.36, '#788a50') for g in (-1.1, -.5, .5, 1.1)]; (rose if k % 2 == 0 else marguerite)(T, X, Y, s*.27, *(('#c4506a', '#f4bcc0', '#84284a') if k % 2 == 0 else ('#cf4a66', '#eab448')))
S2_ = (-1, 1)
# ================================================================== les papiers peints
def rayures():   # le couloir : 48 cm, bandes marron clair et gris, le grain du lin, des filets satinés
    N = 1024; Y, X = grille(N, .48); per = .12; f = X % per; brun, gri, fil, cl = hx('#a3957f'), hx('#bdb4a4'), hx('#7f715d'), hx('#d5cdbd'); A = np.where((f < .072)[..., None], brun, gri)
    lin = .5*bruit(N, N, 256, 7, 3)+.5*bruit(N, N, 7, 256, 3); A = A*(.86+.28*lin)[..., None]; motif = Image.new('L', (N*2, N*2), 0); T = Toile(N, N, (0, 0, 0)); k = N/.48
    for i in range(4):   # au milieu des bandes brunes, une fine liane ton sur ton
        x0 = (i*per+.036)*k; T.poly([(x0+k*.006*math.sin(t*4*pi), t*N) for t in np.linspace(0, 1, 80)], (150, 150, 150), 2.2)
        for j in range(16):
            y0 = (j+.5)*N/16; xx = x0+k*.006*math.sin(y0/N*4*pi); [petale(T, xx, y0, sg*(.75)+(-pi/2), k*.020, k*.0048, (205, 205, 205)) for sg in S2_]
            if j % 4 == 1+i % 2*2: [petale(T, xx, y0+N/32, q*pi/4, k*.013, k*.0036, (240, 240, 240)) for q in range(8)]; T.rond(xx, y0+N/32, k*.003, k*.003, (120, 120, 120))
    M = T.fini(1.4)[..., 0]/255; rel = np.roll(M, 2, 0)-np.roll(M, -2, 0)+np.roll(M, 2, 1)-np.roll(M, -2, 1); A = A*(1-.16*M*0)[..., None]+(cl-A)*(M*.30)[..., None]; A *= (1-.16*rel)[..., None]
    for c, l, t in ((.0, .0030, fil), (.0045, .0016, cl), (.072, .0030, fil), (.0675, .0016, cl), (.090, .0012, fil), (.102, .0012, fil)): q = np.abs(((f-c+per/2) % per)-per/2); a = np.clip(1-(q-l/2)*k/1.5, 0, 1)[..., None]; A = A*(1-a*.8)+t*a*.8
    sauve(A*(.95+.10*bruit(N, N, 3, 3, 4))[..., None], 'papC', 84)
def nuages():   # la première chambre : bleu ciel, de petits nuages ronds bien modelés
    N = 1024; A = hx('#9cccee')*(.97+.06*bruit(N, N, 4, 4, 4))[..., None]; Y, X = np.mgrid[0:N, 0:N].astype(float); H_ = np.zeros((N, N)); k = N/.9
    for cx, cy, s, m in ((.11, .13, 1., 1), (.47, .09, .72, -1), (.78, .20, 1.05, 1), (.28, .36, .8, -1), (.62, .42, .95, 1), (.07, .56, .7, 1), (.86, .60, .78, -1), (.40, .66, 1.08, -1), (.15, .82, .9, 1), (.68, .83, .85, 1)):
        B = np.zeros((N, N)); O = np.zeros((N, N))
        for dx, dy, r in ((0, 0, .030), (-.032, .008, .021), (.033, .006, .024), (-.013, -.017, .023), (.017, -.013, .021), (-.054, .014, .012), (.057, .013, .014), (0, .010, .026)):
            x = (X-(cx+m*dx*s)*k+N/2) % N-N/2; y = (Y-(cy+dy*s)*k+N/2) % N-N/2; r = r*s*k; z = np.clip(1-(x*x+y*y)/(r*r), 0, 1)**.5*r; O = np.maximum(O, z)
        y = (Y-(cy+.021*s)*k+N/2) % N-N/2; O = O*np.clip(.5-y/2.2, 0, 1); B = np.clip(O/3., 0, 1); gy = (np.roll(O, 1, 0)-np.roll(O, -1, 0))*.5; gx = (np.roll(O, 1, 1)-np.roll(O, -1, 1))*.5; n = 1/np.sqrt(1+gx*gx+gy*gy); l = np.clip((-gy*-.62*-1+gx*-.35+.72)*n, 0, 1); t = np.clip(.35+.75*(l+.35*(-gy)*n), 0, 1); C = hx('#c4d9ec')*(1-t)[..., None]+hx('#ffffff')*t[..., None]; A = A*(1-B[..., None])+C*B[..., None]
    tr = np.roll(A, 1, 1); sauve(A*(.985+.03*bruit(N, N, 200, 200, 2))[..., None], 'papN', 88)
def fleurettes():   # la deuxième chambre : le blanc cassé, les bouquets de roses et de marguerites (64 cm)
    N = 1536; T = Toile(N, N, tuple(int(v) for v in hx('#f3eee6'))); P = [(.14, .20), (.40, .12), (.68, .22), (.92, .13), (.25, .46), (.55, .42), (.82, .48), (.09, .70), (.40, .73), (.66, .69), (.93, .80), (.23, .95), (.54, .96), (.78, .97)]
    for i, (x, y) in enumerate(P): bouquet(T, x*N, y*N, N*(.092 if i % 3 else .108), i)
    for i in range(26):
        x, y = RN.uniform(0, N, 2)
        if min(abs((x-p*N+N/2) % N-N/2)+abs((y-q*N+N*.04+N/2) % N-N/2) for p, q in P) < N*.105: continue
        a = RN.uniform(0, 6.3); feuilleP(T, x, y, a, N*.020); feuilleP(T, x, y, a+1.2, N*.016); [petale(T, x, y, a+3+q*.5, N*.012, N*.004, mel('#d9566e', '#ffffff', .3)) for q in (-1, 0, 1)]
    Y, X = np.mgrid[0:N, 0:N]; tr = .5+.25*np.sin(X*2*pi/6)*np.sin(Y*2*pi/6)+.25*np.sin((X-Y)*2*pi/8); sauve(T.fini(.9)*(.955+.05*tr+.03*bruit(N, N, 5, 5, 4))[..., None], 'papF', 86)
def cafetieres(nom='papK'):   # la cuisine : la cafetière sur sa console, l'assiette et les couverts, les bouquets (48 cm)
    N = 1536; k = N/.48; T = Toile(N, N, tuple(int(v) for v in hx('#efe5d2'))); br, ro, cl, om = '#a8503f', '#d98a78', '#f2c4b4', '#7a2f28'
    for i in range(64): T.poly([(i*N/64, 0), (i*N/64, N)], (*[int(v) for v in hx('#e2d5bd')], 120), 2 if i % 4 else 5)
    def motif(cx, cy, m):
        u = k*.0100; p = lambda *q: [(cx+m*a*u, cy+b*u) for a, b in q]; g = lambda c, *q: T.poly(p(*q), rgba(c)); l = lambda c, w, *q: T.poly(p(*q), rgba(c), w*u)
        bez = lambda P: [tuple(sum(math.comb(len(P)-1, i)*(1-t)**(len(P)-1-i)*t**i*np.array(q) for i, q in enumerate(P))) for t in np.linspace(0, 1, 24)]
        def corps(c, e): g(c, *(bez([(-1.0*e, -.6), (-1.9*e, .3), (-1.7*e, 1.9), (-.9*e, 2.0)])+bez([(.9*e, 2.0), (1.7*e, 1.9), (1.9*e, .3), (1.0*e, -.6)])+[(.62*e, -2.0), (-.62*e, -2.0)]))
        l(br, .30, *bez([(1.05, -1.2), (2.6, -1.9), (2.6, .9), (1.35, .9)])); l(ro, .14, *bez([(1.05, -1.2), (2.6, -1.9), (2.6, .9), (1.35, .9)])); g(br, *(bez([(-1.3, 1.2), (-2.4, .8), (-2.2, -.7), (-2.75, -1.7)])+[(-2.35, -1.8)]+bez([(-2.35, -1.8), (-1.6, -.7), (-1.7, .1), (-1.1, .1)]))); corps(br, 1.); corps(ro, .92)
        g(cl, *(bez([(-.95, -.4), (-1.55, .4), (-1.35, 1.6), (-.95, 1.7)])+bez([(-.65, 1.7), (-1.05, 1.2), (-1.0, .2), (-.55, -.5)]))); g(om, (-.80, -2.0), (.80, -2.0), (.70, -2.25), (-.70, -2.25)); g(br, *bez([(-.72, -2.25), (-.6, -3.2), (.6, -3.2), (.72, -2.25)])); T.rond(cx, cy-3.15*u, .24*u, .28*u, rgba(om)); g(br, (-.95, 2.0), (.95, 2.0), (1.15, 2.35), (-1.15, 2.35))
        [marguerite(T, cx+m*a*u, cy+b*u, .40*u, ro, om, 7) for a, b in ((-.25, .65), (.45, .35), (.35, 1.25))]; [feuilleP(T, cx+m*a*u, cy+b*u, q, .55*u, '#76844e') for a, b, q in ((-.6, .95, 2.6), (.85, .75, .2), (.0, 1.35, 1.9))]
        g(br, (-2.6, 2.4), (2.6, 2.4), (2.35, 2.72), (-2.35, 2.72)); g(ro, (-2.35, 2.72), (2.35, 2.72), (1.6, 3.15), (-1.6, 3.15)); [l(om, .08, (a, 2.45), (a, 2.70)) for a in np.linspace(-2.3, 2.3, 12)]   # la console
        X, Y = cx, cy+5.0*u; [T.rond(X, Y, r*u, r*u, rgba(c)) for r, c in ((1.92, br), (1.80, '#f7f1e8'), (1.34, '#d9b7a8'), (1.27, '#fbf7f0'))]; [T.rond(X+1.56*u*math.cos(a), Y+1.56*u*math.sin(a), .10*u, .10*u, rgba(ro if j % 2 else '#8f9a62')) for j, a in enumerate(np.arange(16)*pi/8)]; marguerite(T, X, Y, .62*u, ro, om, 9); [feuilleP(T, X, Y, a, .85*u, '#76844e') for a in (.6, 2.2, 3.9, 5.4)]
        l(br, .22, (-2.35, 4.2), (-2.35, 7.0)); [l(br, .09, (-2.35+d, 3.2), (-2.35+d*.9, 4.3)) for d in (-.24, -.08, .08, .24)]; l(br, .20, (-2.55, 4.3), (-2.15, 4.3)); g(br, *bez([(2.25, 5.2), (2.25, 3.0), (2.85, 3.3), (2.65, 5.2)])); l(br, .24, (2.4, 5.1), (2.4, 7.0))
        for sg in S2_:   # les deux rameaux
            P = bez([(sg*2.7, 2.2), (sg*3.4, .8), (sg*3.0, -.6), (sg*3.7, -1.6)]); l('#76844e', .10, *P); [feuilleP(T, *p(P[j])[0], (-pi/2+q*.8), .62*u, '#76844e') for j, q in ((4, 1), (8, -1), (12, 1), (16, -1), (20, 1))]; [marguerite(T, *p(P[j])[0], .46*u, '#cf6c5e', '#e2b25a', 8) for j in (6, 14, 23)]
    motif(N*.25, N*.21, 1); motif(N*.75, N*.71, -1)
    for x, y in ((.75, .235), (.25, .735)): bouquet(T, x*N, (y+.03)*N, N*.085, 2)
    for x, y in ((0, .47), (.5, .47), (0, .97), (.5, .97)): X, Y = x*N, y*N; tige(T, [(X, Y+N*.02), (X, Y-N*.02)], w=2.5); feuilleP(T, X, Y+N*.008, -.6, N*.016); feuilleP(T, X, Y+N*.008, pi+.6, N*.016); [marguerite(T, X+a*N, Y+b*N, N*.0085, '#d06a5c', '#e2b25a', 8) for a, b in ((0, -.024), (-.012, -.012), (.012, -.012))]
    sauve(T.fini(.9)*(.96+.05*bruit(N, N, 300, 60, 2)+.03*bruit(N, N, 4, 4, 4))[..., None], nom, 86)
def crepi():   # la peinture beige des autres pièces, sur un papier à gros grain (la teinte vient de la couleur)
    N = 1024; h = bruit(N, N, 70, 70, 5, .62); g = np.roll(h, 2, 0)-np.roll(h, -2, 0)+np.roll(h, 2, 1)-np.roll(h, -2, 1); sauve(gris(np.clip(.91+.55*g+.07*(bruit(N, N, 3, 3, 4)-.5), 0, 1)*255), 'crepi', 80)
# ================================================================== les bois
g_ = bruit(1024, 1024, 22, 2, 6); v_ = bruit(1024, 1024, 3, 2, 3); f_ = bruit(1024, 1024, 220, 6, 3); an_ = .5+.5*np.sin((g_*8+v_*9)*2*pi)
CHENE = np.clip(.60+.26*an_**1.5+.20*(f_-.5)-.30*np.clip(bruit(1024, 1024, 256, 14, 2)-.70, 0, 1)*3, .12, 1)
def bois():
    c0, c1 = hx('#4d2310'), hx('#b0683a'); t = np.clip((CHENE-.35)*1.7, 0, 1)[..., None]; sauve(c0*(1-t)+c1*t, 'chene', 84)   # le chêne foncé verni du buffet
    n1, n2 = bruit(1024, 1024, 3, 6, 6, .62), bruit(1024, 1024, 4, 9, 6, .6); r = .5+.5*np.sin((n1*7+n2*4)*2*pi); q = .5+.5*np.sin((n2*22+n1*13)*2*pi); t = np.clip(.18+.62*r*.8+.22*q*r+.10*(bruit(1024, 1024, 200, 200, 2)-.5), 0, 1)[..., None]; sauve(hx('#2c0d07')*(1-t)+hx('#8a3d20')*t, 'ronce', 84)
def parquet():   # les lames d'acajou foncé, laquées : 2 m × 2 m, lames de 10 cm, joints décalés
    N = 1536; m = 2.; Y, X = grille(N, m); l = np.floor(X/.10).astype(int) % 20; fx = X/.10-np.floor(X/.10); r = np.random.default_rng(5); dec = r.random(20); lg = r.choice([.5, 2/3., 1.], 20); t = (Y/m+dec[l]) % 1; n = np.floor(t*m/lg[l]).astype(int); fy = (t*m/lg[l]) % 1; id_ = (l*7+n*31) % 97; a, b = r.random(97), r.random(97)
    G = CHENE[((fx*.10+b[id_]*5.1)*1024).astype(int) % 1024, ((Y+a[id_]*3.3)*1024*.8).astype(int) % 1024]; c = hx('#4a2010')*(1-a[id_])[..., None]+hx('#7a3c1e')*a[id_][..., None]; A = c*(.42+.95*G)[..., None]*(.84+.32*b[id_])[..., None]
    e = np.minimum(np.minimum(fx, 1-fx)*.10, np.minimum(fy, 1-fy)*lg[l]); A *= np.clip((e-.0003)/.0018, .14, 1)[..., None]*(1+.14*np.exp(-((e-.0032)/.0015)**2))[..., None]; sauve(A*(.92+.16*bruit(N, N, 4, 4, 4))[..., None], 'parq', 86)
def clair(): t = np.clip((CHENE-.3)*1.5, 0, 1)[..., None]; sauve(hx('#b98a52')*(1-t)+hx('#e6c48c')*t, 'pin', 84)
# ================================================================== les sols et les murs carrelés
def carreaux():   # les petits grès cérame beiges et bleus : 1,6 m, 16 × 16
    N = 1536; Y, X = grille(N, 1.6); i, j = (X/.1).astype(int) % 16, (Y/.1).astype(int) % 16; fx, fy = X/.1 % 1, Y/.1 % 1; r = np.random.default_rng(23); ID = r.random((16, 16)); V = r.random((16, 16)); C = np.zeros((16, 16, 3))
    for a in range(16):
        for b in range(16): q = ID[a, b]; C[a, b] = hx('#2b4c78') if q < .045 else hx('#3f6c9c') if q < .085 else hx('#6f2c2a') if q < .095 else hx('#cdb98c')*(1-V[a, b])+hx('#e0cfa6')*V[a, b]
    A = C[j, i]*(.88+.20*bruit(N, N, 90, 90, 4))[..., None]; e = np.minimum(np.minimum(fx, 1-fx), np.minimum(fy, 1-fy))*.1; cx, cy = np.minimum(fx, 1-fx)*.1, np.minimum(fy, 1-fy)*.1; rr = np.where((cx < .008) & (cy < .008), .008-np.hypot(.008-cx, .008-cy), np.minimum(cx, cy)); a = np.clip((rr-.0026)/.0012, 0, 1)[..., None]
    A *= (1+.16*np.exp(-((rr-.0045)/.0014)**2)*np.where((fx < .5) ^ (fy < .5), .2, np.where(fy < .5, 1, -1)))[..., None]; jt = hx('#6b5d4a')*(.75+.4*bruit(N, N, 200, 200, 2))[..., None]; sauve(A*a+jt*(1-a), 'carr', 86)
def damier():   # la cuisine : grands carreaux de 20 cm, terre cuite et blanc (80 cm)
    N = 1536; Y, X = grille(N, .8); i, j = (X/.2).astype(int) % 4, (Y/.2).astype(int) % 4; fx, fy = X/.2 % 1, Y/.2 % 1; r = np.random.default_rng(4); V = r.random((4, 4))[j, i][..., None]; n1, n2 = bruit(N, N, 12, 12, 6, .6), bruit(N, N, 160, 160, 3)
    tc = hx('#b3633c')*(1-V)+hx('#cf8256')*V; bl = hx('#ddd6c8')*(1-V)+hx('#efe9dd')*V; A = np.where(((i+j) % 2 == 0)[..., None], tc*(.72+.52*n1)[..., None]*(.92+.16*n2)[..., None], bl*(.88+.22*n1)[..., None]*(1-.22*(n2 > .72))[..., None])
    e = np.minimum(np.minimum(fx, 1-fx), np.minimum(fy, 1-fy))*.2+.0006*(n2-.5); a = np.clip((e-.0016)/.0016, 0, 1)[..., None]; A *= (1+.10*np.exp(-((e-.004)/.0018)**2))[..., None]; sauve(A*a+hx('#a39684')*(.8+.3*n2)[..., None]*(1-a), 'damier', 86)
def faience():   # les carreaux blancs de 15 cm, et une frise de fleurs bleues (60 cm)
    N = 1024; T = Toile(N, N, (243, 241, 234)); p = N/4
    for i, j in ((1, 0), (3, 2), (0, 3)):
        x, y = (i+.5)*p, (j+.5)*p; [feuilleP(T, x, y, a, p*.30, '#5c7a9c') for a in np.arange(4)*pi/2+pi/4]; marguerite(T, x, y, p*.20, '#4a6fa2', '#d9b25a', 10); [T.rond(x+sx*p*.36, y+sy*p*.36, p*.035, p*.035, rgba('#4a6fa2')) for sx in S2_ for sy in S2_]
    A = T.fini(); Y, X = np.mgrid[0:N, 0:N]; i, j = (X//p).astype(int), (Y//p).astype(int); V = np.random.default_rng(8).random((4, 4))[j, i]; fx, fy = X/p % 1, Y/p % 1; e = np.minimum(np.minimum(fx, 1-fx), np.minimum(fy, 1-fy))*.15; a = np.clip((e-.0010)/.0011, 0, 1)[..., None]
    A *= (.955+.05*V+.02*bruit(N, N, 40, 40, 3))[..., None]*(1+.05*np.exp(-((e-.0035)/.0016)**2))[..., None]; sauve(A*a+hx('#b9b2a4')*(1-a), 'faience', 86)
# ================================================================== les étoffes
def etoffes():
    N = 1024; Y, X = np.mgrid[0:N, 0:N]; ch, tr = np.sin(X*2*pi/8), np.sin(Y*2*pi/8); s = np.where(((X//8+Y//8) % 2) == 0, ch*ch*.8+.2*tr*tr, tr*tr*.8+.2*ch*ch); q = bruit(N, N, 6, 200, 3)*.5+bruit(N, N, 200, 6, 3)*.5; sauve(gris((.66+.20*s+.26*(q-.5)+.10*bruit(N, N, 5, 5, 4))*255), 'lin', 78)   # la toile (25 cm)
    p = bruit(N, N, 128, 128, 3); m = np.sin((X+6*np.sin(Y*2*pi/64))*2*pi/32)*.5+.5; r = np.abs(np.sin(Y*2*pi/32+pi*((X//16) % 2))); sauve(gris((.45+.36*r*m+.36*(p-.3))*255), 'laine', 80)   # la laine tricotée (20 cm)
    T = Toile(N, N, tuple(int(v) for v in hx('#efe4cf'))); [bouquet(T, x*N, y*N, N*.17, i) for i, (x, y) in enumerate(((.25, .30), (.75, .30), (0, .80), (.5, .80)))]   # le couvre-lit piqué : bouquets, losanges de piqûre (50 cm)
    A = T.fini(.9); u, v = ((X+Y)/N*4) % 1, ((X-Y)/N*4) % 1; h = (np.sin(pi*u)*np.sin(pi*v))**.35; g = np.roll(h, 3, 0)-np.roll(h, -3, 0); sauve(A*(.78+.22*h-.35*g)[..., None]*(.95+.07*s)[..., None], 'couvre', 86)
    P = np.zeros((512, 512, 3)); Y, X = np.mgrid[0:512, 0:512]/511.*2-1; o = np.abs(X) > np.abs(Y); w = np.where(o, np.abs(X), np.abs(Y)); f = (w*17) % 1; t = np.where(o, Y, X); tor = np.sin((t*40+f*3)*pi)*.5+.5; k = np.sin(pi*f)**.6; a = np.random.default_rng(2).random(18)[(w*17).astype(int)]; P = (hx('#7b5722')*(1-k[..., None])+(hx('#e3c57c')*(1-a[..., None]*.4)+hx('#a9853f')*a[..., None]*.4)*k[..., None])*(.82+.22*tor)[..., None]; e = np.abs(np.abs(X)-np.abs(Y)); P *= np.clip(e*22, .45, 1)[..., None]; sauve(P, 'paille', 84)
# ================================================================== les étiquettes et les petits dessins (planche 1024 ; cases en pixels dans CASES)
def etiquettes():
    K = 2; im = Image.new('RGB', (1024*K, 1024*K), (236, 232, 222)); d = ImageDraw.Draw(im); FL = '/usr/share/fonts/truetype/liberation/Liberation'; F = lambda s, f='Sans-Bold': ImageFont.truetype(FL+f+'.ttf', int(s*K)); o = [0, 0]
    P = lambda *p: [((o[0]+a)*K, (o[1]+b)*K) for a, b in p]; re = lambda x, y, X, Y, c, r=0: d.rounded_rectangle(P((x, y), (X, Y)), r*K, fill=c); el = lambda x, y, a, b, c: d.ellipse(P((x-a, y-b), (x+a, y+b)), fill=c); li = lambda c, w, *p: d.line(P(*p), fill=c, width=int(w*K), joint='curve'); po = lambda c, *p: d.polygon(P(*p), fill=c)
    def tx(t, x, y, h, c, f='Sans-Bold', a='mm', L=999):
        while d.textlength(t, font=F(h, f)) > L*K: h -= .5
        d.text(((o[0]+x)*K, (o[1]+y)*K), t, font=F(h, f), fill=c, anchor=a)
    G_, N_ = '#4a4d50', '#1c1c20'
    for q, ti in ((0, 'LAVE-LINGE  AUTOMATIQUE  800'), (1, 'SÉCHOIR  ÉLECTRONIQUE')):   # les bandeaux : 512 × 86
        o[:] = 0, q*88; re(0, 0, 512, 86, '#ebeae4'); re(0, 80, 512, 86, '#d3d1c9'); re(138, 6, 141, 78, '#c9c7bf'); tx(ti, 160, 17, 14, G_, a='lm'); [tx(t, 178+i*52, 72, 10, G_) for i, t in enumerate(('DÉPART', 'ÉCO', '1/2 CH.') if not q else ('CHAUD', 'TIÈDE', 'ARRÊT'))]
        for i in range(24): a = -pi*.8+i*pi*1.6/23; r = 40 if i % 4 else 44; li(G_, 1.2, (430+34*math.cos(a), 43+34*math.sin(a)), (430+(r-3)*math.cos(a), 43+(r-3)*math.sin(a)))
        T_ = ('120', '90', '60', '30', '0') if q else ('A', 'B', 'C', 'D', 'E', 'F'); [tx(t, 430+56*math.cos(a), 43+36*math.sin(a), 9, G_) for t, a in zip(T_, np.linspace(-pi*.8, pi*.8, len(T_)))]
        if not q: tx('I', 32, 70, 11, G_); tx('II', 66, 70, 11, G_); el(104, 70, 4, 4, G_)
    o[:] = 512, 0; re(0, 0, 200, 280, '#f5f2ea'); im2 = np.zeros((130*K, 184*K, 3)); y = np.linspace(0, 1, 130*K)[:, None, None]; im.paste(Image.fromarray((hx('#5d92c8')*(1-y)+hx('#f0d8ae')*y+im2).astype('u1')), (520*K, 8*K))   # le calendrier des Postes 1990 : 200 × 280
    po('#8b9ab4', (8, 100), (40, 62), (66, 84), (100, 44), (140, 88), (166, 66), (192, 92), (192, 138), (8, 138)); po('#f2f4f8', (88, 58), (100, 44), (113, 58), (104, 56), (98, 62)); po('#5d7f45', (8, 112), (60, 98), (120, 110), (192, 96), (192, 138), (8, 138)); po('#3f6033', (8, 126), (70, 116), (192, 128), (192, 138), (8, 138)); [po('#2c4a2a', (x-6, 124), (x, 100), (x+6, 124)) for x in (22, 32, 160, 172, 183)]; re(92, 104, 122, 120, '#c9a27a'); po('#8a3b2a', (88, 105), (107, 92), (126, 105)); re(102, 110, 108, 120, '#4a2c1c')
    tx('ALMANACH DU FACTEUR', 100, 150, 12, '#1d3a78', L=180); tx('1990', 100, 171, 24, '#c2231e', 'Serif-Bold')
    for m in range(6): X, Y = 38+(m % 3)*62, 192+(m//3)*46; tx(('JANV.', 'FÉV.', 'MARS', 'AVRIL', 'MAI', 'JUIN')[m], X, Y, 7.5, '#c2231e'); [tx(str(q+1), X-22+(q % 7)*7.4, Y+9+(q//7)*6.4, 5, '#c2231e' if q % 7 == 6 else N_) for q in range(30)]
    o[:] = 716, 0; re(0, 0, 110, 140, '#fbf6c8'); [li('#2a3a8a', 1.4, *[(10+k*6, 20+i*15+(3*math.sin(k*2.1+i*3))*(1 if k % 5 else .2)) for k in range(int(9+6*((i*7) % 3)/2))]) for i in range(7)]; li('#2a3a8a', 1.6, (62, 126), (70, 118), (78, 128), (90, 116), (98, 124))   # le petit mot
    o[:] = 830, 0; re(0, 0, 128, 28, '#c4c6c4'); tx('FROID 2 ★★★'.replace('★', '*'), 64, 14, 15, '#3c3f42')   # la plaque du frigo
    o[:] = 830, 32; re(0, 0, 180, 100, '#e9e2cf'); re(4, 4, 176, 96, '#1f4e96', 4); re(4, 34, 176, 74, '#f6f2e6'); tx('Chicorée', 90, 54, 28, '#7a2c1c', 'Serif-BoldItalic'); tx('LA BONNE TASSE', 90, 18, 11, '#f3d27a'); tx('SOLUBLE · 250 g', 90, 85, 10, '#ffffff')
    o[:] = 716, 144; re(0, 0, 90, 230, '#f4f6f8'); y0 = 120; po('#2b7fcb', (0, 118), (22, 108), (46, 120), (70, 106), (90, 116), (90, 230), (0, 230)); tx('LAIT', 45, 60, 32, '#2b7fcb'); tx('DEMI-ÉCRÉMÉ', 45, 88, 9.5, '#2b7fcb'); el(45, 172, 24, 15, '#f7f4ee'); el(24, 158, 7, 5, '#f7f4ee'); el(66, 158, 7, 5, '#f7f4ee'); el(45, 184, 14, 8, '#e8a9a0'); [el(x, 168, 2.5, 3, N_) for x in (36, 54)]; el(35, 160, 9, 7, '#3a2a24'); tx('1 LITRE', 45, 216, 12, '#ffffff')
    o[:] = 830, 136; re(0, 0, 190, 90, '#eed84a'); re(0, 0, 190, 22, '#3a8a3a'); tx('SANS SEL AJOUTÉ', 95, 11, 10, '#ffffff'); tx('BISCOTTES', 95, 44, 27, '#c03426'); [(re(20+i*52, 62, 64+i*52, 84, '#c98a45', 5), re(24+i*52, 65, 60+i*52, 81, '#e2b274', 4)) for i in range(3)]
    o[:] = 830, 230; re(0, 0, 190, 90, '#f3efe5'); [(el(33+i*62, 45, 27, 34, '#b99a5e'), el(33+i*62, 45, 23, 30, c)) for i, c in enumerate(('#7f9d62', '#c96a4a', '#6a86bf'))]; [(el(33+i*62, 40, 8, 10, '#f2d8bc'), po(c, (18+i*62, 70), (26+i*62, 50), (40+i*62, 50), (48+i*62, 70)), el(33+i*62, 32, 10, 6, '#5a3420')) for i, c in enumerate(('#e8dcc4', '#f1e6d2', '#f0ead8'))]   # la boîte en fer aux médaillons
    o[:] = 0, 180; re(0, 0, 500, 176, '#cfcabb')   # le clavier : 500 × 176
    def touche(x, y, w, t='', h=22): re(x, y, x+w, y+h, '#a9a290', 2); re(x+.6, y+.3, x+w-1.2, y+h-2.6, '#f3f0e6', 2); tx(t, x+w/2-.5, y+h/2-1, 7 if len(t) < 3 else 5, '#3b3a36', L=w-3) if t else 0
    touche(6, 5, 21, 'Échap'); [touche(38+i*24+(i//4)*7, 5, 21, f'F{i+1}') for i in range(12)]
    for r, (x, L_) in enumerate(((6, ['²', *'&éçàè', '(', '-', '_', ')', '=', '1', '2']), (6, ['Tab', *'AZERTYUIOP', '^', '$']), (6, ['Verr', *'QSDFGHJKLM', 'ù', '*']), (6, ['Maj', *'WXCVBN', ',', ';', ':', '!']))):
        for i, t in enumerate(L_): w = 21+(i == 0)*(0, 9, 13, 24)[r]; touche(x, 32+r*28, w, t, 24); x += w+3
        touche(x, 32+r*28, 340-x, ('<--', 'Entrée', '', 'Maj')[r], 24)
    [touche(x, 144, w, t, 24) for x, w, t in ((6, 34, 'Ctrl'), (64, 30, 'Alt'), (98, 150, ''), (252, 34, 'Alt Gr'), (306, 34, 'Ctrl'))]; [touche(350+i*20, 32+r*28, 17, t, 24) for r, L_ in enumerate((('In', '^'), ('Su', 'v'))) for i, t in enumerate(L_)]; [touche(404+i*23, 32+r*28, 20, t, 24) for r, L_ in enumerate((('V', '/', '*', '-'), '789+', '456+', '123='.replace('=', 'E'), '0.0E')) for i, t in enumerate(L_)]; [touche(350+i*17, 144, 15, t, 24) for i, t in enumerate('<v>')]
    o[:] = 0, 360; re(0, 0, 400, 300, '#f6f5f0'); f_ = lambda c, l, X: (re(X, 28, X+108, 210, c), tx(l, X+54, 121, 158, '#ffffff', L=100)); f_('#2a62b4', 'P', 34); f_('#d8242e', 'S', 146); f_('#2a62b4', 'G', 258); re(34, 220, 366, 268, '#1c2030'); tx('PARIS SAINT-GERMAIN', 200, 244, 30, '#ffffff', L=316); [(el(x, y, 6, 6, '#a8843a'), el(x, y, 3, 3, '#4a4438')) for x in (13, 387) for y in (13, 287)]   # le drapeau : 400 × 300
    o[:] = 404, 360   # six couvertures de cahiers et de livres : 100 × 140 chacune
    for i, (c, t) in enumerate((('#2a74c4', 'Cahier de français'), ('#d23c38', 'Mathématiques'), ('#3a9a55', 'Poésies'), ('#e8b52c', 'Mon atlas'), ('#7a3f8c', 'Contes'), ('#e07a2c', 'Dictionnaire'))): X, Y = (i % 3)*102, (i//3)*142; re(X, Y, X+100, Y+140, c); re(X, Y, X+10, Y+140, mel(c, '#000000', .3)); re(X+20, Y+26, X+90, Y+62, '#fbf8ee', 3); tx(t, X+55, Y+38, 9, N_, L=64); li('#8a8a96', .8, (X+28, Y+52), (X+82, Y+52)); el(X+55, Y+100, 20, 20, mel(c, '#ffffff', .35)); marg = [po(mel(c, '#ffffff', .75), (X+55, Y+100), (X+55+18*math.cos(a-.25), Y+100+18*math.sin(a-.25)), (X+55+18*math.cos(a+.25), Y+100+18*math.sin(a+.25))) for a in np.arange(6)*pi/3]
    o[:] = 716, 380; re(0, 0, 300, 220, '#8a4a2a'); [li('#6a3218', 1, (0, y), (300, y+3*math.sin(y))) for y in range(4, 220, 7)]   # un grand dessin d'enfant, encadré de scotch : 300 × 220
    re(6, 6, 294, 214, '#fbf8ee'); el(250, 46, 20, 20, '#f2c22c'); [li('#f2c22c', 3, (250+25*math.cos(a), 46+25*math.sin(a)), (250+36*math.cos(a), 46+36*math.sin(a))) for a in np.arange(10)*pi/5]; re(70, 96, 170, 180, '#e6a08a'); po('#b8322a', (58, 98), (120, 46), (182, 98)); re(108, 134, 134, 180, '#5a3a8a'); [(re(x, 110, x+22, 130, '#9ad2f2'), li(N_, 1.5, (x+11, 110), (x+11, 130)), li(N_, 1.5, (x, 120), (x+22, 120))) for x in (80, 142)]; [li('#3e9a3e', 2.5, (x, 200), (x+3*math.sin(x), 180)) for x in range(10, 292, 6)]
    for x, h, c in ((206, 60, '#2a62b4'), (232, 52, '#d8242e'), (256, 38, '#e8b52c'), (276, 30, '#3a9a55')): el(x, 190-h, 8, 8, '#f3cfae'); li(c, 9, (x, 198-h), (x, 174)); li(N_, 2, (x-4, 176), (x-6, 194)); li(N_, 2, (x+4, 176), (x+6, 194)); li(c, 2.5, (x-12, 178-h*.4), (x+12, 178-h*.4))
    tx('MA FAMILLE', 60, 30, 17, '#d8242e')
    o[:] = 0, 664; re(0, 0, 330, 220, '#1a2a5a'); y = np.linspace(0, 1, 212*K)[:, None, None]; im.paste(Image.fromarray((hx('#0c1838')*(1-y)+hx('#c8643a')*y**2+np.zeros((212*K, 322*K, 3))).clip(0, 255).astype('u1')), (4*K, 668*K))   # une affiche de Paris la nuit : 330 × 220
    [el(int(RN.integers(8, 320)), int(RN.integers(6, 110)), .9, .9, '#fffbe0') for _ in range(70)]; el(270, 44, 15, 15, '#fbf0c8'); E_ = [(165-46, 200), (165-30, 150), (165-17, 104), (165-6, 50), (165-1.5, 18), (165+1.5, 18), (165+6, 50), (165+17, 104), (165+30, 150), (165+46, 200), (165+28, 200), (165+16, 172), (165-16, 172), (165-28, 200)]; po('#e2a94a', *E_); [re(165-w, y, 165+w, y+4, '#fbe09a') for y, w in ((148, 33), (102, 20), (52, 8))]; [li('#8a5a1e', 1, (165-w, y), (165+w*.7, y-16)) for y, w in ((190, 40), (170, 34), (140, 26), (125, 21), (90, 13), (75, 10))]; [re(x, 200-h, x+w, 212, '#141428') for x, w, h in ((4, 30, 30), (34, 26, 40), (60, 34, 26), (232, 32, 38), (264, 26, 24), (290, 36, 34))]; [re(x, y, x+3, y+4, '#ffd98a') for x in range(8, 322, 8) for y in range(172, 208, 9) if (x < 94 or x > 234) and RN.random() < .35]; tx('PARIS', 60, 40, 34, '#fbe9b8', 'Serif-BoldItalic')
    o[:] = 334, 664   # les dos des livres : 340 × 120
    x = 0
    while x < 330: w = int(RN.integers(9, 20)); c = ['#7c2620', '#2f4f3a', '#28406a', '#8a5a30', '#d2bc8a', '#3a2a3a', '#a8622c', '#e0d8c4'][int(RN.integers(0, 8))]; re(x, 0, x+w, 120, c); [re(x, y, x+w, y+2, '#c99a45') for y in (12, 18, 88, 104)]; re(x+2, 30, x+w-2, 56, mel(c, '#000000', .35)); x += w
    o[:] = 334, 788; [(re(i*56, 0, i*56+54, 40, '#f2e8cc'), tx(t, i*56+27, 20, 11, '#2a1a0a', 'Serif-Bold', L=48)) for i, t in enumerate(('SEL', 'POIVRE', 'THYM', 'LAURIER', 'PAPRIKA', 'CUMIN'))]; o[1] += 42; [(re(i*56, 0, i*56+54, 40, '#f2e8cc'), tx(t, i*56+27, 20, 11, '#2a1a0a', 'Serif-Bold', L=48)) for i, t in enumerate(('ORIGAN', 'CANNELLE', 'MUSCADE', 'CURRY', 'SUCRE', 'FARINE'))]
    o[:] = 716, 604; re(0, 0, 300, 90, '#f3efe4'); tx("SAVON DE MARSEILLE", 150, 30, 19, '#2f5a3a', 'Serif-Bold', L=280); tx('72 % EXTRA PUR', 150, 60, 14, '#2f5a3a'); o[1] = 698; re(0, 0, 140, 190, '#d8342c'); re(8, 30, 132, 120, '#f8f4e8'); tx('LESSIVE', 70, 58, 24, '#1f4e96', L=116); tx('PLUS BLANC', 70, 84, 13, '#d8342c', L=112); el(70, 154, 34, 22, '#f2c22c'); tx('5 kg', 70, 154, 17, '#1f4e96'); o[0] = 860; re(0, 0, 140, 190, '#2a7a8c'); tx('Shampooing', 70, 50, 18, '#ffffff', 'Serif-BoldItalic', L=126); tx('aux œufs', 70, 74, 13, '#fbe9b8'); el(70, 126, 26, 32, '#fbe9b8'); el(70, 130, 13, 13, '#eab02c')
    im.resize((1024, 1024), Image.LANCZOS).save(f'{D}/etiq.webp', quality=90, method=6)
if __name__ == '__main__':
    F_ = dict(rayures=rayures, nuages=nuages, fleurettes=fleurettes, cafetieres=cafetieres, crepi=crepi, bois=bois, parquet=parquet, clair=clair, carreaux=carreaux, damier=damier, faience=faience, etoffes=etoffes, etiquettes=etiquettes)
    for n in (sys.argv[2:] or F_): F_[n](); print(n, flush=True)

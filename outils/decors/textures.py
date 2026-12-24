# Les matières du salon, peintes par calcul (aucune photo) : parquet à chevrons, bois, tissu damassé, tapis persan
import numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFilter
R = np.random.default_rng(3); D = sys.argv[1]
def bruit(h, w, fy, fx, oct=5, p=.55):
    """bruit qui se répète sans couture"""
    O = np.zeros((h, w)); a = 1; s = 0
    for o in range(oct):
        ny, nx = max(1, int(fy*2**o)), max(1, int(fx*2**o)); 
        if ny > h or nx > w: break
        G = R.random((ny, nx)); y = np.arange(h)*ny/h; x = np.arange(w)*nx/w; y0, x0 = y.astype(int), x.astype(int); f = lambda t: t*t*(3-2*t); ty, tx = f(y-y0)[:, None], f(x-x0)[None]; y1, x1 = (y0+1) % ny, (x0+1) % nx
        O += a*((G[y0][:, x0]*(1-ty)+G[y1][:, x0]*ty)*(1-tx)+(G[y0][:, x1]*(1-ty)+G[y1][:, x1]*ty)*tx); s += a; a *= p
    return O/s
hx = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def sauve(A, n, q=88): Image.fromarray(np.clip(A, 0, 255).astype('u1')).save(f'{D}/{n}.webp', quality=q, method=6)
# --- le bois : 1 m (fil horizontal) × 1 m, en gris clair (la teinte vient du meuble)
g = bruit(1024, 1024, 26, 2, 6); g2 = bruit(1024, 1024, 160, 5, 3); v = bruit(1024, 1024, 3, 2, 3)
an = .5+.5*np.sin((g*9+v*7)*2*math.pi); B = .72+.24*an*.7+.16*(g2-.5)*2-.16*(g2 > .68)
sauve(np.repeat((B*225)[..., None], 3, 2), 'bois', 80); BOIS = B
# --- le parquet à chevrons (point de Hongrie) : 1,44 m × 1,44 m
N = 1536; m = 1.44; Y, X = np.mgrid[0:N, 0:N]*m/N; col = np.floor(X/.36).astype(int); fx = X/.36-col; pente = np.where(col % 2 == 0, fx, 1-fx)*.36*.8; t = (Y+pente) % m; ep = .09; k = np.floor(t/ep).astype(int) % 16; ft = (t/ep) % 1
idp = k*4+col; tt = R.random(64); th = R.random(64); c0, c1, c2 = hx('#b9783f'), hx('#8a4f26'), hx('#d79a5a')
u = (fx*.45+tt[idp]*3.7); w = ft*.09+th[idp]*5.3; G = BOIS[(w*1024).astype(int) % 1024, (u*1024).astype(int) % 1024]
T = (c0*(1-tt[idp])[..., None]+c1*tt[idp][..., None])*.72+c2*.28*th[idp][..., None]; T = T*(.35+.85*G)[..., None]
bd = np.minimum(ft, 1-ft)*ep; bj = np.minimum(fx, 1-fx)*.36; e = np.minimum(bd, bj); T *= np.clip((e-.0004)/.0022, .16, 1)[..., None]; T *= (1+.10*np.exp(-((e-.004)/.0018)**2))[..., None]; T *= (.93+.14*bruit(N, N, 4, 4, 4))[..., None]
sauve(T, 'sol', 86)
# --- le tissu damassé : 0,5 m, rinceaux ton sur ton, trame fine
N = 1024; im = Image.new('L', (N*2, N*2), 0); d = ImageDraw.Draw(im)
def feuT(x, y, a, L, l, f):
    T_ = np.linspace(0, 1, 16); P = [(x+math.cos(a+.5*t*s0)*L*t-math.sin(a)*s*l*math.sin(math.pi*t)**.8, y+math.sin(a+.5*t*s0)*L*t+math.cos(a)*s*l*math.sin(math.pi*t)**.8) for s0 in (0,) for s, U in ((1, T_), (-1, T_[::-1])) for t in U]; d.polygon(P, fill=f)
def motif(cx, cy, s):   # une ogive de feuillage, et sa fleur
    for sg in (-1, 1):
        O = [(cx+sg*s*.42*math.sin(math.pi*t)**1.15, cy-s*.62+s*1.24*t) for t in np.linspace(0, 1, 60)]; d.line(O, fill=200, width=int(s*.022))
        for j in range(6, 56, 6): x, y = O[j]; an = math.atan2(O[j+1][1]-O[j-1][1], O[j+1][0]-O[j-1][0]); feuT(x, y, an+.75, s*.15, s*.032, 215); feuT(x, y, an-.75, s*.15, s*.032, 215)
    for q in range(10): feuT(cx, cy, q*math.pi/5+.314, s*.21, s*.045, 235)
    for q in range(10): feuT(cx, cy, q*math.pi/5, s*.13, s*.03, 150)
    d.ellipse([cx-s*.045, cy-s*.045, cx+s*.045, cy+s*.045], fill=255)
for (a, b) in ((.5, .5), (0, 0), (1, 0), (0, 1), (1, 1)): motif(a*N*2, b*N*2, N*.8)
M_ = np.array(im.filter(ImageFilter.GaussianBlur(2)).resize((N, N), Image.LANCZOS))/255.; y, x = np.mgrid[0:N, 0:N]; tr = .5+.25*np.sin(x*2*math.pi/8)*np.sin(y*2*math.pi/8)+.25*np.sin((x+y)*2*math.pi/16)
gx = np.roll(M_, 2, 1)-np.roll(M_, -2, 1); gy = np.roll(M_, 2, 0)-np.roll(M_, -2, 0)
C = .74+.13*M_+.07*(tr-.5)+.14*(gx+gy)*.6+.10*(bruit(N, N, 6, 6, 5)-.5); sauve(np.repeat((C*255)[..., None], 3, 2), 'tissu', 80)
# --- le tapis persan : 2 m × 3 m, mêmes couleurs que l'ancien (champ rouge, médaillon et bordure bleu marine, crème)
W, H = 1024, 1536; S = 2; im = Image.new('RGB', (W*S, H*S), '#1d2747'); d = ImageDraw.Draw(im); px = lambda v: v*W*S/2.0
ro, bl, cr, os_, or_, ve = '#a32a2c', '#1d2747', '#eadcb8', '#d08a78', '#cf9a45', '#5f7f70'
def cad(a, c, e): d.rectangle([px(a), px(a), W*S-px(a), H*S-px(a)], outline=c, width=int(px(e)))
def fleur(x, y, r, c, c2, n=8, a0=0):
    for q in range(n): a = a0+q*2*math.pi/n; ex, ey = x+math.cos(a)*r*.62, y+math.sin(a)*r*.62; d.ellipse([ex-r*.36, ey-r*.36, ex+r*.36, ey+r*.36], fill=c)
    d.ellipse([x-r*.34, y-r*.34, x+r*.34, y+r*.34], fill=c2)
def feu(x, y, a, L, c):
    P = [(x+math.cos(a)*L*t-math.sin(a)*s*L*.2*math.sin(math.pi*t), y+math.sin(a)*L*t+math.cos(a)*s*L*.2*math.sin(math.pi*t)) for s, tt_ in ((1, np.linspace(0, 1, 9)), (-1, np.linspace(1, 0, 9))) for t in tt_]; d.polygon(P, fill=c)
def rosl(cx, cy, r, n, k, c, asp=1.35, ph=0): d.polygon([(cx*S+math.cos(a)*r*(1+k*math.cos(n*a+ph))*S, cy*S+math.sin(a)*r*asp*(1+k*math.cos(n*a+ph))*S) for a in np.linspace(0, 2*math.pi, 720)], fill=c)
d.rectangle([0, 0, W*S, H*S], fill=bl); cad(.03, cr, .012); cad(.05, ro, .05); cad(.105, cr, .008); cad(.33, cr, .008); cad(.342, ro, .035); cad(.38, cr, .006)
def tour(m, pas):
    w, h = 2-2*m, 3-2*m; nx, ny = round(w/pas), round(h/pas); return [(m+w*i/nx, m, 0) for i in range(nx)]+[(2-m, m+h*i/ny, math.pi/2) for i in range(ny)]+[(2-m-w*i/nx, 3-m, math.pi) for i in range(nx)]+[(m, 3-m-h*i/ny, -math.pi/2) for i in range(ny)]
for i, (x, y, a) in enumerate(tour(.075, .05)): fleur(px(x), px(y), px(.013), cr, or_, 6)
Q = tour(.22, .2)
for i, (x, y, a) in enumerate(Q):
    x2, y2, a2 = Q[(i+1) % len(Q)]; T_ = np.linspace(0, 1, 26); sn = 1 if i % 2 else -1; d.line([(px(x+(x2-x)*t-math.sin(a)*sn*.05*math.sin(math.pi*t)), px(y+(y2-y)*t+math.cos(a)*sn*.05*math.sin(math.pi*t))) for t in T_], fill=ve, width=int(px(.008)))
    for t in (.3, .5, .7): xx, yy = px(x+(x2-x)*t-math.sin(a)*sn*.05*math.sin(math.pi*t)), px(y+(y2-y)*t+math.cos(a)*sn*.05*math.sin(math.pi*t)); [feu(xx, yy, a+s*1.1, px(.045), c) for s, c in ((1, ve), (-1, or_))]
    fleur(px(x), px(y), px(.058), cr if i % 2 else os_, ro if i % 2 else cr, 8); fleur(px(x), px(y), px(.03), ro if i % 2 else cr, or_, 8, .4)
for i, (x, y, a) in enumerate(tour(.36, .06)): d.regular_polygon((px(x), px(y), px(.012)), 4, fill=cr)
d.rectangle([px(.386), px(.386), W*S-px(.386), H*S-px(.386)], fill=ro)
r2 = np.random.default_rng(5)   # le semis de rinceaux, en quatre quartiers symétriques
for q in range(46):
    x, y = r2.uniform(.42, .98), r2.uniform(.42, 1.48); a = r2.uniform(0, 6.3); rr = r2.uniform(.016, .032); c = [cr, os_, or_][q % 3]
    for sx in (0, 1):
        for sy in (0, 1):
            X_, Y_ = px(2-x if sx else x), px(3-y if sy else y); A = (math.pi-a) if sx else a; A = -A if sy else A; O = [(X_+math.cos(A+t*1.6)*px(.1)*t, Y_+math.sin(A+t*1.6)*px(.1)*t) for t in np.linspace(0, 1, 14)]; d.line(O, fill=ve, width=int(px(.005))); [feu(*O[j], A+j*.1+s, px(.034), ve) for j, s in ((4, 1), (7, -1), (10, 1))]; fleur(X_, Y_, px(rr), c, bl, 8); fleur(*O[-1], px(rr*.55), cr, ro, 6)
cx, cy = W/2, H/2
for sx in (0, 1):
    for sy in (0, 1):   # les écoinçons
        o = (px(2-.386) if sx else px(.386), px(3-.386) if sy else px(.386)); q = lambda r, n=5, k=.09: d.polygon([o]+[(o[0]+(-1 if sx else 1)*math.cos(a)*r*(1+k*math.cos(n*4*a)), o[1]+(-1 if sy else 1)*math.sin(a)*r*1.35*(1+k*math.cos(n*4*a))) for a in np.linspace(0, math.pi/2, 120)], fill=co)
        for r, co in ((.40, cr), (.385, bl), (.27, cr), (.258, os_), (.15, cr), (.14, bl)): q(px(r))
        for r in (.32, .2):
            for a in np.linspace(.18, math.pi/2-.18, 5 if r > .3 else 3): fleur(o[0]+(-1 if sx else 1)*math.cos(a)*px(r), o[1]+(-1 if sy else 1)*math.sin(a)*px(r)*1.35, px(.024), cr if r > .3 else ro, or_, 8)
for s in (-1, 1): d.polygon([(cx*S+math.sin(t)*px(.085)*(1+.25*math.cos(3*t)), cy*S+s*(px(.88)-math.cos(t)*px(.15))) for t in np.linspace(0, 2*math.pi, 90)], fill=cr); d.polygon([(cx*S+math.sin(t)*px(.07)*(1+.25*math.cos(3*t)), cy*S+s*(px(.88)-math.cos(t)*px(.13))) for t in np.linspace(0, 2*math.pi, 90)], fill=bl); fleur(cx*S, cy*S+s*px(.88), px(.035), or_, cr)
k = W/2.0
for r, n, a, c, ph in ((.50, 16, .05, cr, 0), (.485, 16, .05, bl, 0), (.375, 16, .06, cr, math.pi), (.362, 16, .06, os_, math.pi), (.29, 12, .07, cr, 0), (.278, 12, .07, bl, 0), (.17, 8, .1, cr, 0), (.16, 8, .1, ro, 0)): rosl(cx, cy, r*k, n, a, c, 1.3, ph)
for r, n, s, c in ((.43, 24, .024, cr), (.325, 16, .022, ro), (.225, 12, .024, or_)):
    for q in range(n): a = q*2*math.pi/n; fleur(cx*S+math.cos(a)*r*k*S, cy*S+math.sin(a)*r*k*S*1.3, px(s), c, bl if c != or_ else cr, 8)
fleur(cx*S, cy*S, px(.1), cr, ro, 10); fleur(cx*S, cy*S, px(.05), or_, bl, 8)
A = np.array(im.resize((W, H), Image.LANCZOS), float); y, x = np.mgrid[0:H, 0:W]; A *= (.86+.10*np.sin(y*math.pi/1.5)*np.sin(x*math.pi/1.5)+.28*(bruit(H, W, 9, 6, 7, .7)))[..., None]*.92; sauve(A, 'tapis', 84)
# --- la tapisserie : rayures crème et vieux rose, damas ton sur ton, filets d'or en relief (0,72 m × 0,96 m, sans couture)
W, H = 1152, 1536; S = 2; k = W*S/.72; fond = np.zeros((H*S, W*S, 3)); xm = np.arange(W*S)/k
cr, ro, ta, orr = hx('#efe2c6'), hx('#b98f80'), hx('#d9c3a2'), hx('#c99a45'); per = .24
im = Image.new('L', (W*S, H*S), 0); d = ImageDraw.Draw(im)
for i in range(3):      # sur chaque rayure crème : une tige qui monte, ses feuilles et ses fleurs
    x0 = (i*per+.06)*k
    for j in range(4):
        y0 = (j+.5*(i % 2))*.24*k; m = .043*k
        for dy in (-H*S, 0, H*S):
            Y0 = y0+dy; d.line([(x0+math.sin(t*2*math.pi)*m*.35, Y0-.12*k+.24*k*t) for t in np.linspace(0, 1, 40)], fill=150, width=int(.0026*k))
            for q in range(10): feuT(x0, Y0, q*math.pi/5, m*.72, m*.15, 230)
            for q in range(10): feuT(x0, Y0, q*math.pi/5+.314, m*.42, m*.1, 120)
            d.ellipse([x0-m*.15, Y0-m*.15, x0+m*.15, Y0+m*.15], fill=255)
            for s in (-1, 1):
                for h, L_ in ((.055, .9), (.075, .8), (.1, .62)): feuT(x0, Y0+h*k, -math.pi/2+s*1.0, m*L_, m*.17, 200); feuT(x0, Y0-h*k, math.pi/2+s*1.0, m*L_, m*.17, 200)
M_ = np.array(im.filter(ImageFilter.GaussianBlur(1.6)), float)/255
f = xm % per; base = np.where((f < .12)[:, None], cr, ro)[None]*np.ones((H*S, 1, 1)); fin = (np.abs(((f-.18+.12) % per)-.12) < .022)
base[:, fin] = base[:, fin]*.9+ta*.1; base = base*(1-.0)-(M_*.30)[..., None]*(base-ta*.92)
rel = np.roll(M_, 3, 0)-np.roll(M_, -3, 0)+np.roll(M_, 3, 1)-np.roll(M_, -3, 1); base *= (1-.10*rel)[..., None]
for c in (0, .12): 
    for o, l in ((.0055, .0016), (-.0055, .0016), (0, .0030)):
        q = np.abs(((xm-c-o+per/2) % per)-per/2); a = np.clip(1-(q-l*.5)*k/2, 0, 1)[None, :, None]; s_ = (1.12-.5*np.clip((((xm-c-o+per/2) % per)-per/2)/l+.5, 0, 1))[None, :, None]; base = base*(1-a)+orr*s_*a
rosace = np.zeros((H*S, W*S)); yy = (np.arange(H*S)/k) % .06
base = base.reshape(H, S, W, S, 3).mean((1, 3)); t = bruit(H, W, 300, 220, 2); y, x = np.mgrid[0:H, 0:W]; base *= (.965+.05*t+.02*np.sin(y*math.pi/2)*np.sin(x*math.pi/2)+.05*(bruit(H, W, 3, 3, 4)-.5))[..., None]
sauve(base, 'papier', 86)

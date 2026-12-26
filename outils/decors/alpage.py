# Les matières du Corbier, peintes par calcul (aucune photo) : l'herbe d'alpage, le sentier de gravier, le platelage, le bardage de mélèze ; le rameau d'épicéa, les touffes d'herbe et les fleurs (découpés)
#   python alpage.py <public/decors/matieres> <public/decors/corbier> [nom…]
import numpy as np, math, sys, os; from PIL import Image, ImageDraw, ImageFilter
D, D2 = sys.argv[1:3]; SEUL = sys.argv[3:]; os.makedirs(D2, exist_ok=True); R = np.random.default_rng(1550)
src = open(os.path.dirname(os.path.abspath(__file__))+'/textures.py').read(); exec(src[src.index('def bruit'):src.index('hx =')]); veut = lambda n: not SEUL or n in SEUL
def flou(a, s):
    f = np.fft.rfft2(a, axes=(0, 1)); h, w = a.shape[:2]; y = np.fft.fftfreq(h)[:, None]; x = np.fft.rfftfreq(w)[None]; g = np.exp(-2*(math.pi*s)**2*(x*x+y*y)); return np.fft.irfft2(f*(g if a.ndim == 2 else g[..., None]), s=(h, w), axes=(0, 1))
def ecrit(n, C, h, force, q=84, d=None):
    d = d or D; Image.fromarray(np.clip(C, 0, 255).astype('u1')).save(f'{d}/{n}.webp', quality=q, method=6); gx = (np.roll(h, 1, 1)-np.roll(h, -1, 1))*force; gy = (np.roll(h, -1, 0)-np.roll(h, 1, 0))*force; k = 1/np.sqrt(1+gx*gx+gy*gy); Image.fromarray(np.stack([127.5+127*gx*k, 127.5+127*gy*k, 127.5+127*k], 2).astype('u1')).save(f'{d}/{n}_n.webp', quality=88, method=6); print(n, os.path.getsize(f'{d}/{n}.webp')//1024, os.path.getsize(f'{d}/{n}_n.webp')//1024, flush=True)
def traits(N, dess, S=2, modes=('RGB', 'L')):   # dessine en grand, avec les bords qui se rejoignent
    P = [Image.new(m, (N*S, N*S), 0) for m in modes]; dess([ImageDraw.Draw(p) for p in P], N*S); return [np.asarray(p.resize((N, N), Image.LANCZOS), float) for p in P]
if veut('alpage'):   # 3 m : des milliers de brins couchés, du trèfle, de la mousse, la terre au fond
    N = 1024; base = bruit(N, N, 6, 6, 5)
    def des(d, W):
        d[0].rectangle([0, 0, W, W], fill=(44, 46, 22))
        for i in range(52000):
            t = i/52000; x, y = R.uniform(0, W, 2); a = R.normal(-1.3, .9); l = R.uniform(26, 62)*(.6+.6*t); c = R.uniform(-.5, .5); g = R.random(); b = .48+.62*t
            col = ((98, 122, 44), (78, 108, 38), (122, 138, 58), (146, 140, 74), (88, 118, 52))[int(g*g*5)] if g < .97 else (168, 150, 92); col = tuple(int(q*b*R.uniform(.85, 1.12)) for q in col); P = [(x+math.cos(a+c*s)*l*s, y+math.sin(a+c*s)*l*s) for s in (0, .35, .7, 1)]
            for ox in (0, -W) if x+l > W else (0, W) if x-l < 0 else (0,):
                for oy in (0, -W) if y+l > W else (0, W) if y-l < 0 else (0,): Q = [(p+ox, q+oy) for p, q in P]; d[0].line(Q, fill=col, width=int(R.integers(2, 5))); d[1].line(Q, fill=int(60+190*t*R.uniform(.7, 1)), width=3)
            if i % 60 == 0:   # le trèfle
                for k in range(3): u = k*2.09+a; r = R.uniform(5, 8); d[0].ellipse([x+math.cos(u)*r-r, y+math.sin(u)*r-r, x+math.cos(u)*r+r, y+math.sin(u)*r+r], fill=(int(62*b), int(104*b), int(44*b))); d[1].ellipse([x+math.cos(u)*r-r, y+math.sin(u)*r-r, x+math.cos(u)*r+r, y+math.sin(u)*r+r], fill=220)
    C, h = traits(N, des); C *= (.80+.40*base)[..., None]; ecrit('alpage', C, h/255, 1.6, 80)
if veut('sentier'):   # 3 m : la terre damée, les graviers clairs et gris, chacun son ombre
    N = 1024; b = bruit(N, N, 5, 5, 6); C0 = np.stack([150+44*b, 134+40*b, 108+34*b], 2)*(.90+.2*bruit(N, N, 90, 90, 3))[..., None]
    def des(d, W):
        for i in range(15000):
            x, y = R.uniform(0, W, 2); r = 2+22*R.random()**4.5+2*R.random(); k = R.uniform(.55, 1); a = R.uniform(0, 3.1); n = 7; g = int(R.uniform(130, 215)); w = R.uniform(-14, 18); P = [(math.cos(a+u*2*math.pi/n)*r*R.uniform(.8, 1.1), math.sin(a+u*2*math.pi/n)*r*k*R.uniform(.8, 1.1)) for u in range(n)]
            for ox in (-W, 0, W):
                for oy in (-W, 0, W):
                    if -30 < x+ox < W+30 and -30 < y+oy < W+30: Q = lambda s, e=0: [(x+ox+p*s+e, y+oy+q*s+e) for p, q in P]; d[0].polygon(Q(1.12, r*.22), fill=(62, 52, 40)); d[0].polygon(Q(1), fill=(int(g*.86+w), int(g*.82), int(g*.74-w))); d[0].polygon(Q(.62, -r*.16), fill=(int(min(255, g+w)), int(g*.96), int(g*.88-w))); d[1].polygon(Q(1), fill=int(110+r*4)); d[1].polygon(Q(.6), fill=int(min(255, 140+r*5)))
    C, h = traits(N, des); m = np.clip(C.sum(2)/60, 0, 1)[..., None]*np.clip(.35+1.5*(bruit(N, N, 4, 4, 4)-.3), .15, 1)[..., None]; ecrit('sentier', C0*(1-m)+C*m, flou(h/255*m[..., 0], .7)+.25*b, 2.2, 82)
if veut('sable'):   # 3 m : le sable du terrain de volley, les traces de pas, les grains, quelques petits cailloux
    N = 1024; b = bruit(N, N, 4, 4, 5); y, x = np.mgrid[0:N, 0:N]; h = .9*b+.25*bruit(N, N, 22, 30, 3)
    for i in range(46):   # un pas : le creux ovale, le bourrelet autour
        X, Y = R.uniform(0, N, 2); a = R.uniform(0, 2*math.pi); dx = (x-X+N/2) % N-N/2; dy = (y-Y+N/2) % N-N/2; u = (dx*math.cos(a)+dy*math.sin(a))/52; v = (-dx*math.sin(a)+dy*math.cos(a))/(19+5*np.sin(np.clip(u, -1.4, 1.4)*2.2)); q = np.minimum(u**4, 30)+np.minimum(v*v, 30); h += R.uniform(.25, .6)*(-np.exp(-q**2)*.55+.40*np.exp(-((np.sqrt(q)-1.22)/.22)**2))
    gr = R.random((N, N)); gf = flou(gr, .7); gf = (gf-gf.mean())/gf.std(); l = np.roll(h, 3, 0)-np.roll(h, -3, 0); C = np.stack([208+14*b, 184+14*b, 142+14*b], 2)*(1+.026*gf-np.clip(l, -.3, .3)*.55+.10*(h-h.mean()))[..., None]; C[gr > .9965] *= .66; C[gr < .003] = C[gr < .003]*.5+118
    ecrit('sable', C, h*5+gf*.03, .9, 82)
if veut('sousbois'):   # 3 m : la terre du sentier et l'herbe de l'alpage qui gagne, les aiguilles sèches, les pommes d'épicéa
    N = 1024; lit = lambda n: np.asarray(Image.open(f'{D}/{n}.webp').convert('RGB'), float); T, G = lit('sentier')*np.array([.80, .74, .66]), lit('alpage'); b = bruit(N, N, 3, 3, 6)+.10*(G.mean(2)/90-1); m = np.clip((b-np.quantile(b, .56))*11+.5, 0, 1)
    def des(d, W):
        for i in range(5200):
            x, y = R.uniform(0, W, 2); a = R.uniform(0, 6.3); l = R.uniform(14, 30); c = R.uniform(.6, 1.1); col = ((150, 98, 46), (118, 74, 36), (172, 124, 66), (96, 92, 48))[R.integers(4)]
            for ox in (-W, 0, W):
                for oy in (-W, 0, W):
                    if -40 < x+ox < W+40 and -40 < y+oy < W+40: d[0].line([(x+ox, y+oy), (x+ox+math.cos(a)*l, y+oy+math.sin(a)*l)], fill=tuple(int(q*c) for q in col), width=3); d[1].line([(x+ox, y+oy), (x+ox+math.cos(a)*l, y+oy+math.sin(a)*l)], fill=200, width=3)
        for i in range(9):   # la pomme : ses écailles en quinconce
            x, y = R.uniform(90, W-90, 2); a = R.uniform(0, 6.3); ca, sa = math.cos(a), math.sin(a)
            for k in range(13):
                t = k/12*2-1; w = 25*math.sqrt(max(.05, 1-t*t*.92))
                for j in range(-2, 3): v = (j+(k % 2)*.5)/2.6*w; X, Y = x+ca*t*66-sa*v, y+sa*t*66+ca*v; r = 8.5; f = .62+.5*(1-abs(v)/27); d[0].ellipse([X-r-1, Y-r-1, X+r+3, Y+r+3], fill=(44, 26, 14)); d[0].ellipse([X-r, Y-r, X+r, Y+r], fill=(int(146*f), int(94*f), int(52*f))); d[1].ellipse([X-r, Y-r, X+r, Y+r], fill=int(120+120*f))
    A, h = traits(N, des); k = np.clip(A.sum(2)/90, 0, 1)*np.clip(1-m*.75, 0, 1); k = np.maximum(k, (h > 232)*.9)[..., None]; C = T*(1-m[..., None])+G*m[..., None]; sh = np.clip(m-np.roll(np.roll(m, 5, 0), 5, 1), 0, 1); C *= (1-.35*sh)[..., None]; C = C*(1-k)+A*k; ecrit('sousbois', C, flou(C.mean(2)/255, .8)+m*.35+h/255*.5, 1.6, 82)
def planches(N, nb, sens, teintes, joint, noeuds, gris, L=None):   # nb planches dans la largeur : le fil, les nœuds, les vis, la patine
    y, x = np.mgrid[0:N, 0:N]/N; k = np.floor(x*nb).astype(int); f = x*nb-k; r = R.random((nb, 6)); C = np.zeros((N, N, 3)); H = np.zeros((N, N)); g1, g2, g3 = bruit(N, N, 2, 60, 5), bruit(N, N, 5, 220, 3), bruit(N, N, 4, 5, 5)
    bout = np.full((N, N), 9.)
    if L is not None: s = (y*L+r[k, 0]*1.0) % 1; bout = np.minimum(s, 1-s)*N/L; k2 = (k*7+np.floor(y*L+r[k, 0]).astype(int) % L*3) % nb
    else: k2 = k
    warp = np.zeros((N, N)); no = np.zeros((N, N))
    for i in range(noeuds): a, b, s = R.random(), (R.integers(nb)+R.uniform(.25, .75))/nb, R.uniform(.10, .20)/nb; dy = (y-a+.5) % 1-.5; dx = x-b; q = (dy/1.6)**2+dx**2; warp += np.sign(dx)*np.exp(-q/(s*2.6)**2)*.9; no = np.maximum(no, np.exp(-(q/s**2)**1.5))*(1)
    fil = .5+.5*np.sin((f*(5+6*r[k2, 1])+g1*7+warp*3+r[k2, 2]*9)*2*math.pi); t = np.array(teintes, float); c = t[(k2*5) % len(t)]*(1-r[k2, 3][..., None]*.35)+t[(k2*3+1) % len(t)]*r[k2, 3][..., None]*.35; c = c*(.72+.22*fil+.30*g2)[..., None]*(.86+.28*g3)[..., None]; gr = np.clip(gris*(.4+1.2*g3), 0, 1)[..., None]; lum = c.mean(2, keepdims=True); c = c*(1-gr)+(lum*np.array([1.02, 1.0, .95])*1.05)*gr; c = c*(1-.72*no[..., None])+np.array([58, 32, 18.])*.72*no[..., None]
    e = np.minimum(f, 1-f)*N/nb; j = np.clip((np.minimum(e, bout)-joint)/3, 0, 1); bo = np.exp(-((np.minimum(e, bout)-joint-3)/3)**2); c = c*(.10+.90*j)[..., None]*(1+.10*bo)[..., None]; H = j*1.0+.10*fil*j-.25*no+.05*g2
    if L is not None:   # deux vis à chaque bout
        for sx in (.25, .75): d = np.hypot((f-sx)*N/nb, bout-16); v = d < 4.2; c[v] = c[v]*.25+30; H -= .5*np.exp(-(d/4)**2); c *= (1-.35*np.exp(-((d-6)/5)**2))[..., None]
    c = c if sens == 'v' else c.transpose(1, 0, 2); H = H if sens == 'v' else H.T; return c, H
if veut('platelage'): C, h = planches(1024, 14, 'h', [(176, 140, 104), (158, 126, 96), (190, 156, 120), (148, 116, 88)], 2.2, 34, .55, 1); ecrit('platelage', C, h, 1.5, 84)
if veut('bardage'): C, h = planches(1024, 12, 'v', [(196, 168, 140), (176, 146, 118), (208, 182, 156), (184, 158, 132), (166, 138, 112)], 2.4, 44, .22); ecrit('bardage', C*1.10, h, 1.7, 86)
def sauve_a(n, im, q=88): im.save(f'{D2}/{n}.webp', quality=q, method=6, exact=True); print(n, os.path.getsize(f'{D2}/{n}.webp')//1024, flush=True)
def saigne(im, fond):   # la couleur déborde sous la découpe : pas de liseré
    a = np.asarray(im, float); al = a[..., 3:]/255; c = a[..., :3]*al; w = al.copy(); o = a[..., :3].copy(); r = np.zeros_like(o); m = np.zeros_like(al)
    for s in (2, 6, 18): b = np.stack([flou(c[..., k], s) for k in range(3)], 2); g = flou(w[..., 0], s)[..., None]; v = np.where(g > .02, b/np.maximum(g, .02), 0); u = (m < .5) & (g > .02); r = np.where(u, v, r); m = np.where(u, 1, m)
    r = np.where(m > .5, r, np.array(fond, float)); return Image.fromarray(np.dstack([np.where(al > .35, o, r), a[..., 3]]).clip(0, 255).astype('u1'))
if veut('rameau'):   # une branche d'épicéa vue de dessus : l'axe, les rameaux qui s'écartent, des milliers d'aiguilles ; du tronc (à gauche) au bout
    W, H = 2048, 1024; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def aiguilles(P, l0, l1, clair, dens=1.):
        P = np.array(P); n = len(P)
        for i in range(n-1):
            p, q = P[i], P[i+1]; a = math.atan2(*(q-p)[::-1]); L = np.hypot(*(q-p)); u = i/(n-1)
            for s in np.arange(0, L, 2.6/dens):
                o = p+(q-p)*s/L; l = (l0+(l1-l0)*u)*R.uniform(.75, 1.15)
                for sg in (-1, 1): b = a+sg*R.uniform(.55, 1.15); v = R.uniform(.62, 1.18)*(.72+.5*u); c = (int((34+30*clair*u)*v), int((66+42*clair*u)*v), int((40+10*clair*u)*v), 255); d.line([tuple(o), (o[0]+math.cos(b)*l, o[1]+math.sin(b)*l)], fill=c, width=int(R.integers(4, 6)))
        d.line([tuple(p) for p in P], fill=(74, 52, 34, 255), width=5)
    ax = lambda t: np.array([20+1930*t, 512+26*math.sin(t*3.2)]); RA = []
    for t in np.linspace(.07, .95, 12):   # (ajouré : on voit le jour entre les brindilles)
        for sg in (-1, 1):
            t_ = min(.97, t+R.uniform(-.012, .012)); L = 455*math.sin(math.pi*min(1, .20+.80*t_)**.75)**.9*(1-t_**5)*R.uniform(.70, 1.12)+40; a = sg*(1.02-.42*t_+R.normal(0, .05)); p = ax(t_); Q = [p+np.array([math.cos(a*(1-.32*s)), math.sin(a*(1-.32*s))])*L*s for s in np.linspace(0, 1, 8)]; RA.append((t_, a, L, Q))
    for t_, a, L, Q in RA:
        for k in (2, 4):
            for s2 in (-1, 1):
                if R.random() < .9: l = L*.40*(1-k/8.5)*R.uniform(.7, 1.1); b = a+s2*.72; p = Q[k]; aiguilles([p+np.array([math.cos(b), math.sin(b)])*l*s for s in np.linspace(0, 1, 4)], 27, 19, 1, .75)
        aiguilles(Q, 31, 22, 1.0)
    aiguilles([ax(t) for t in np.linspace(0, 1, 30)], 33, 26, .9, 1.); im = saigne(im.resize((1024, 512), Image.LANCZOS), (30, 54, 34)); sauve_a('rameau', im)
if veut('touffes'):   # quatre touffes côte à côte : l'herbe haute, la graminée, l'arnica jaune, la gentiane et la marguerite
    W = 2048; im = Image.new('RGBA', (W, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def brin(x, y, l, a, c, w0, col, bout=None):
        P = [(x+math.sin(a*s+c*s*s)*l*s, y-math.cos(a*s+c*s*s)*l*s) for s in np.linspace(0, 1, 9)]
        for i in range(8): u = i/7; w = max(1, w0*(1-u**1.6)); k = .42+.70*u; d.line([P[i], P[i+1]], fill=tuple(int(q*k) for q in col)+(255,), width=int(w)+1)
        return P[-1]
    V = [(112, 142, 56), (92, 126, 46), (134, 156, 70), (150, 148, 84), (104, 134, 62)]
    for t in range(4):
        x0 = t*512+256
        for i in range((150, 110, 120, 120)[t]): brin(x0+R.normal(0, 92), 512, R.uniform(150, 420)*(1, .8, .72, .62)[t], R.normal(0, .30), R.normal(0, .55), R.uniform(4, 8), V[R.integers(5)])
        for i in range((0, 26, 9, 15)[t]):
            x = x0+R.normal(0, 95); l = R.uniform(260, 470) if t < 3 else R.uniform(130, 330); e = brin(x, 512, l, R.normal(0, .18), R.normal(0, .2), 4, (124, 138, 74)); X, Y = e
            if t == 1:
                for k in range(16): s = k/16; d.ellipse([X-5+math.sin(k*2.4)*6*(1-s), Y+s*70-7, X+4+math.sin(k*2.4)*6*(1-s), Y+s*70+5], fill=(int(176-30*s), int(150-30*s), int(104-20*s), 255))
            if t == 2:
                for k in range(15): b = k*2*math.pi/15; r = 25; d.line([(X, Y), (X+math.cos(b)*r, Y+math.sin(b)*r*.62)], fill=(236, 172+int(26*math.sin(b*3)), 26, 255), width=8)
                d.ellipse([X-10, Y-7, X+10, Y+7], fill=(176, 104, 18, 255))
            if t == 3 and i % 2:
                for k in range(13): b = k*2*math.pi/13; d.line([(X, Y), (X+math.cos(b)*21, Y+math.sin(b)*13)], fill=(246, 244, 236, 255), width=8)
                d.ellipse([X-8, Y-6, X+8, Y+6], fill=(232, 178, 32, 255))
            elif t == 3:
                for k in range(5): b = k*2*math.pi/5; d.ellipse([X+math.cos(b)*12-10, Y+math.sin(b)*8-8, X+math.cos(b)*12+10, Y+math.sin(b)*8+8], fill=(44, 62, 188, 255))
                d.ellipse([X-5, Y-4, X+5, Y+4], fill=(210, 214, 250, 255))
    a = np.asarray(im).copy(); sauve_a('touffes', saigne(im.resize((1024, 256), Image.LANCZOS), (70, 92, 36)))
if veut('ramille'):
    # la branche feuillue du bouleau : un rameau qui se divise, des centaines de petites feuilles pointues, chacune sa teinte
    R = np.random.default_rng(91); im = Image.new('RGBA', (2048, 1024), (78, 104, 40, 0)); d = ImageDraw.Draw(im); F = []
    def bois(x, y, a, l, w, n):
        N = 14
        for k in range(N):
            x2 = x+math.cos(a)*l/N; y2 = y+math.sin(a)*l/N; d.line([(x, y), (x2, y2)], fill=(74, 56, 44, 255), width=max(2, int(w*(1-.6*k/N)))); x, y = x2, y2; a += R.normal(0, .06)
            if n and k > 1 and k % 2 == 0:
                for s in (-1, 1): bois(x, y, a+s*R.uniform(.55, .95), l*R.uniform(.20, .31)*(1.1-.5*k/N), w*.5, n-1)
            for s in (-1, 1): F.append((x+R.normal(0, 14), y+R.normal(0, 14), a+s*R.uniform(.4, 1.5), R.uniform(44, 66)))
    bois(20, 512, 0, 1780, 16, 2); R.shuffle(F); F = F[:int(len(F)*.42)]
    for i, (x, y, a, l) in enumerate(F):
        p = i/len(F); c = np.array([(66, 92, 32), (92, 122, 42), (118, 142, 52), (84, 112, 36)][R.integers(4)])*(.62+.5*p); ux, uy = math.cos(a), math.sin(a); w = l*.40
        d.polygon([(x, y), (x+ux*l*.32-uy*w, y+uy*l*.32+ux*w), (x+ux*l*.62-uy*w*.62, y+uy*l*.62+ux*w*.62), (x+ux*l, y+uy*l), (x+ux*l*.62+uy*w*.62, y+uy*l*.62-ux*w*.62), (x+ux*l*.32+uy*w, y+uy*l*.32-ux*w)], fill=tuple(int(min(255, v)) for v in c)+(255,))
        d.line([(x, y), (x+ux*l*.9, y+uy*l*.9)], fill=tuple(int(min(255, v*1.25)) for v in c)+(255,), width=2)
    sauve_a('ramille', saigne(im.resize((1024, 512), Image.LANCZOS), (84, 110, 40)))

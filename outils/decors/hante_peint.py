# Les papiers peints (clairs : souvenir de la famille), le carrelage, la moquette de l'appartement hanté (1979) : dessinés ici, carreaux qui se répètent
#   python hante_peint.py <dossier matieres>
import sys, math, numpy as np; from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; N = 1024; K = 2; W = N*K; R = np.random.default_rng(79)
def neuf(c): im = Image.new('RGB', (W, W), c); return im, ImageDraw.Draw(im)
def repete(f):   # dessiner neuf fois, pour que les bords se rejoignent
    for dx in (-W, 0, W):
        for dy in (-W, 0, W): f(dx, dy)
def bruit(f, g):   # un bruit doux qui boucle
    q = np.zeros((N, N)); y, x = np.mgrid[0:N, 0:N]/N*2*math.pi
    for _ in range(f): a, b = g.integers(-7, 8, 2); q += np.sin(a*x+b*y+g.uniform(0, 6))/(1+math.hypot(a, b))
    return q/np.abs(q).max()
def finir(im, nom, vieux=.10, grain=.03, rel=None, jaune=(1.01, .985, .93), rl=1.):   # l'âge : le jaunissement, les taches, le grain ; et le relief
    a = np.asarray(im.resize((N, N), Image.LANCZOS)).astype(float)/255; b = bruit(26, R); a *= (1-vieux*(.5+.5*b))[..., None]*np.array(jaune)**(1+b[..., None]*.6); a += R.normal(0, grain, (N, N))[..., None]*.6; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).resize((768, 768), Image.LANCZOS).save(f'{OUT}/{nom}.webp', quality=86)
    h = (np.asarray(im.convert('L').resize((N, N), Image.LANCZOS)).astype(float)/255 if rel is None else rel)+R.normal(0, .10, (N, N)); h = np.asarray(Image.fromarray((np.clip(h*.7+.15, 0, 1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.4))).astype(float)/255*4*rl; gx = np.roll(h, 1, 1)-np.roll(h, -1, 1); gy = np.roll(h, -1, 0)-np.roll(h, 1, 0); n = np.stack([gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).resize((512, 512), Image.LANCZOS).save(f'{OUT}/{nom}_n.webp', quality=82)
def ell(d, x, y, a, b, c): d.ellipse((x-a, y-b, x+a, y+b), fill=c)
def petale(d, x, y, a, r0, r1, w, c, n=20):
    P = []
    for s in (1, -1):
        for i in range(n+1): t = i/n if s > 0 else 1-i/n; r = r0+(r1-r0)*t; e = w*math.sin(math.pi*t**.8)*s; P.append((x+r*math.cos(a)-e*math.sin(a), y+r*math.sin(a)+e*math.cos(a)))
    d.polygon(P, fill=c)
def salon():   # clair : les anneaux beige et miel pâle, à peine marqués, sur un fond ivoire
    im, d = neuf('#f4eee0'); u = W/4
    def f(dx, dy):
        for j in range(4):
            for i in range(3):
                x, y = dx+i*u*2-(j % 2)*u+u, dy+j*u+u/2
                for a, c in ((.98, '#e8dcc2'), (.86, '#f7f2e6'), (.66, '#ecdcba'), (.52, '#f7f2e6'), (.30, '#e4cba0')): d.rounded_rectangle((x-u*a, y-u*a*.62, x+u*a, y+u*a*.62), radius=u*a*.60, fill=c)
    repete(f); finir(im, 'h79sal', .10)
def parents():   # les grosses fleurs stylisées, bleu pâle et tilleul, sur fond ivoire
    im, d = neuf('#efe8d6')
    def fl(x, y, r, c1, c2, c3, n, a0):
        for k in range(n): petale(d, x, y, a0+k*2*math.pi/n, r*.18, r, r*.30, c1)
        for k in range(n): petale(d, x, y, a0+k*2*math.pi/n, r*.22, r*.74, r*.17, c2)
        ell(d, x, y, r*.30, r*.30, c3); ell(d, x, y, r*.18, r*.18, '#b79a6a')
        for k in range(9): ell(d, x+r*.24*math.cos(k*.698), y+r*.24*math.sin(k*.698), r*.035, r*.035, '#f0dca0')
    def f(dx, dy):
        for x, y in ((.25, .25), (.75, .75)):
            X, Y = dx+x*W, dy+y*W
            for s in (1, -1):
                d.line([(X+s*W*.02*math.sin(t/6)+s*W*.25*(t/30)**1.6, Y+W*.5*t/30) for t in range(31)], fill='#c3c8a4', width=16, joint='curve')
                for t in (9, 15, 21): q = X+s*W*.02*math.sin(t/6)+s*W*.25*(t/30)**1.6; petale(d, q, Y+W*.5*t/30, (.4 if s > 0 else 2.7), 0, W*.095, W*.026, '#ccd1ae'); petale(d, q, Y+W*.5*t/30, (3.5 if s > 0 else -.4), 0, W*.080, W*.022, '#b9bf98')
        fl(dx+.25*W, dy+.25*W, W*.190, '#a9bfcc', '#cddbe2', '#ecd9a4', 9, .2); fl(dx+.75*W, dy+.75*W, W*.190, '#a9bfcc', '#cddbe2', '#ecd9a4', 9, .5); fl(dx+.75*W, dy+.25*W, W*.115, '#d9c79c', '#ece0c0', '#a9bfcc', 7, .1); fl(dx+.25*W, dy+.75*W, W*.115, '#d9c79c', '#ece0c0', '#a9bfcc', 7, .8)
    repete(f); finir(im, 'h79par', .10)
def fleurettes(nom, fond, blanc, coeur, tige, n, r, vieux, seme):   # un semis serré de petites fleurs blanches : la chambre du frère (saumon), celle des sœurs (rose, des bouquets et des rubans)
    im, d = neuf(fond); g = np.random.default_rng(seme); P = []
    for _ in range(9000):
        p = g.random(2)*W; q = np.array([(p[0]-a[0]+W/2) % W-W/2 for a in P]); w = np.array([(p[1]-a[1]+W/2) % W-W/2 for a in P])
        if not len(P) or np.hypot(q, w).min() > W/n: P.append((*p, g.uniform(.72, 1.12), g.uniform(0, 6.3), int(g.integers(5, 7))))
    def f(dx, dy):
        for x, y, e, a, k in P:
            X, Y, q = dx+x, dy+y, r*e
            if not -200 < X < W+200 or not -200 < Y < W+200: continue
            for t in (a+.5, a+2.6): petale(d, X, Y, t, q*.8, q*1.75, q*.24, tige)
            for i in range(k): b = a+i*2*math.pi/k; ell(d, X+q*.56*math.cos(b), Y+q*.56*math.sin(b), q*.42, q*.42, blanc)
            for i in range(k): d.line([(X+q*.3*math.cos(a+i*2*math.pi/k), Y+q*.3*math.sin(a+i*2*math.pi/k)), (X+q*.7*math.cos(a+i*2*math.pi/k), Y+q*.7*math.sin(a+i*2*math.pi/k))], fill=tige, width=3)
            ell(d, X, Y, q*.22, q*.22, coeur); ell(d, X, Y, q*.10, q*.10, blanc)
    repete(f); return im
def enfants():
    finir(fleurettes('h79fre', '#efcdb8', '#fbf1ea', '#e0ad92', '#e4bba2', 15.5, 66, .1, 3), 'h79fre', .08)
    im = fleurettes('h79enf', '#f0c6cc', '#fbf0f0', '#dd98a6', '#e2aab6', 7., 74, .1, 5); d = ImageDraw.Draw(im)   # les sœurs : rose, les fleurs plus rares, de fines rayures blanches
    q = Image.new('L', (W, W), 0); e = ImageDraw.Draw(q); [e.rectangle((x*W/8-5, 0, x*W/8+5, W), fill=120) for x in range(9)]; [e.rectangle((x*W/8+16, 0, x*W/8+19, W), fill=90) for x in range(8)]; im.paste(Image.new('RGB', (W, W), '#fbf2f0'), (0, 0), q); finir(im, 'h79enf', .10)
def peinture():   # la peinture blanche, à l'huile : le relief de la brosse, deux ou trois coulures
    b = np.zeros((N, N)); g = np.random.default_rng(12); F = np.fft.fft2(g.normal(size=(N, N))); u = np.abs(np.fft.fftfreq(N)*N); b = np.real(np.fft.ifft2(F*np.exp(-(u[None]/150)**2-(u[:, None]/7)**2))); b /= b.std(); im = Image.fromarray(np.clip(236+b[..., None]*1.6+np.array([2, 0, -7]), 0, 255).astype('u1')).resize((W, W), Image.BICUBIC); finir(im, 'h79bla', .05, .012, b*.10+.5, (1, 1, .985), .35)
def drap():   # le drap-housse du frère : bleu-vert, de grandes fleurs blanches et pâles, les feuilles bleu nuit
    im, d = neuf('#4f97a4'); g = np.random.default_rng(21); Q = [(g.random()*W, g.random()*W, g.uniform(0, 6)) for _ in range(46)]; P = [(.20, .22, 1.25), (.70, .16, .95), (.46, .52, 1.15), (.92, .58, 1.0), (.18, .74, .95), (.66, .84, 1.3), (.40, .96, .7), (.93, .90, .7), (.02, .46, .75)]
    def f(dx, dy):
        for i, (x, y, a) in enumerate(Q): petale(d, dx+x, dy+y, a, 0, 210, 58, ('#1f4a6e', '#2f7486', '#8fb99a', '#17365a')[i % 4]); petale(d, dx+x, dy+y, a+.8, 0, 160, 44, ('#8fb99a', '#1f4a6e', '#3a8494', '#6fa8a0')[i % 4])
        for i, (x, y, e) in enumerate(P):
            X, Y, q = dx+x*W, dy+y*W, 190*e; c, c2 = (('#f1ece2', '#d8d2cc'), ('#e8cfc6', '#f6eae4'), ('#dfe6c8', '#8fb070'))[i % 3]
            for k in range(6): a = i+k*math.pi/3; petale(d, X, Y, a, q*.08, q, q*.33, c); petale(d, X, Y, a, q*.16, q*.72, q*.09, c2)
            ell(d, X, Y, q*.17, q*.17, '#e0b84e'); [ell(d, X+q*.22*math.cos(t), Y+q*.22*math.sin(t), q*.030, q*.030, '#a87c2c') for t in np.arange(9)*.698]
    repete(f); finir(im, 'h79drp', .10, .03)
def cuisine():   # le vinyle de la cuisine : carreaux, une marguerite sur deux, orange et vert
    im, d = neuf('#f1ebd8'); n = 8; u = W/n
    for j in range(n):
        for i in range(n):
            x, y = (i+.5)*u, (j+.5)*u
            if (i+j) % 2:
                for k in range(8): petale(d, x, y, k*math.pi/4, u*.08, u*.40, u*.10, '#ecc890')
                ell(d, x, y, u*.11, u*.11, '#d9a860')
            else: d.rounded_rectangle((x-u*.32, y-u*.32, x+u*.32, y+u*.32), u*.16, outline='#cdd3ac', width=16); d.rounded_rectangle((x-u*.16, y-u*.16, x+u*.16, y+u*.16), u*.08, fill='#dde0c2')
    for k in range(n+1): d.line((k*u, 0, k*u, W), fill='#dcd2b6', width=8); d.line((0, k*u, W, k*u), fill='#dcd2b6', width=8)
    finir(im, 'h79cui', .10)
def damas(nom, fond, enc, ray, vieux):   # le couloir, la chambre du fond : le grand motif damassé, sur des rayures
    im, d = neuf(fond)
    for k in range(0, 8, 2): d.rectangle((k*W/8, 0, (k+1)*W/8, W), fill=ray)
    def f(dx, dy):
        for x, y in ((.25, .25), (.75, .75), (.25, 1.25), (.75, -.25)):
            X, Y = dx+x*W, dy+y*W; h = W*.25
            for s in (1, -1):
                d.line([(X+s*W*.165*math.sin(math.pi*t/24)**.8, Y-h+2*h*t/24) for t in range(25)], fill=enc, width=13, joint='curve')
                for k, (a, l) in enumerate(((-1.2, .115), (-.55, .13), (.1, .12), (.8, .10))): petale(d, X, Y+W*.03, (a if s > 0 else math.pi-a), W*.015, W*l, W*.021, enc)
            petale(d, X, Y+W*.02, -math.pi/2, 0, W*.175, W*.040, enc); petale(d, X, Y+W*.05, math.pi/2, 0, W*.125, W*.030, enc); ell(d, X, Y+W*.035, W*.026, W*.026, fond); ell(d, X, Y-h, W*.022, W*.022, enc)
    repete(f); finir(im, nom, vieux)
def sols():
    im, d = neuf('#5a3a22'); n = 6; u = W/n   # le lino de la cuisine : octogones bruns et cabochons
    for j in range(n):
        for i in range(n): x, y = i*u, j*u; q = u*.29; m = 9; v = R.uniform(-9, 9); c = tuple(int(a+v) for a in (178, 128, 78)); d.polygon([(x+q, y+m), (x+u-q, y+m), (x+u-m, y+q), (x+u-m, y+u-q), (x+u-q, y+u-m), (x+q, y+u-m), (x+m, y+u-q), (x+m, y+q)], fill=c); d.polygon([(x+u*.5, y+u*.28), (x+u*.72, y+u*.5), (x+u*.5, y+u*.72), (x+u*.28, y+u*.5)], fill=tuple(int(a*.82) for a in c))
    for j in range(n+1):
        for i in range(n+1): x, y = i*u, j*u; q = u*.25; d.polygon([(x-q, y), (x, y-q), (x+q, y), (x, y+q)], fill='#7a2f18')
    finir(im, 'h79car', .24, .03)
    a = R.normal(0, 1, (N, N)); b = np.asarray(Image.fromarray(((a*30+128).clip(0, 255)).astype('u1')).filter(ImageFilter.GaussianBlur(1.1))).astype(float)/128-1; c = np.array([.56, .27, .10])*(1+b*2.2)[..., None]; c[(R.random((N, N)) > .975)] = (.80, .52, .22); im = Image.fromarray((np.clip(c, 0, 1)*255).astype('u1')); finir(im, 'h79moq', .22, .05, b*1.4+.5, rl=1.6)
salon(); parents(); enfants(); peinture(); drap(); cuisine(); damas('h79cou', '#f3ecdc', '#dccaa4', '#ebe1c9', .09); damas('h79fon', '#c9c8b0', '#a5aa90', '#bdbda4', .34); sols()

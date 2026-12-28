# Les papiers peints, le carrelage, la moquette de l'appartement hanté (1979) : dessinés ici, carreaux qui se répètent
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
def finir(im, nom, vieux=.10, grain=.03, rel=None, jaune=(1.02, .97, .84), rl=1.):   # l'âge : le jaunissement, les taches, le grain ; et le relief
    a = np.asarray(im.resize((N, N), Image.LANCZOS)).astype(float)/255; b = bruit(26, R); a *= (1-vieux*(.5+.5*b))[..., None]*np.array(jaune)**(1+b[..., None]*.6); a += R.normal(0, grain, (N, N))[..., None]*.6; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).resize((768, 768), Image.LANCZOS).save(f'{OUT}/{nom}.webp', quality=86)
    h = (np.asarray(im.convert('L').resize((N, N), Image.LANCZOS)).astype(float)/255 if rel is None else rel)+R.normal(0, .10, (N, N)); h = np.asarray(Image.fromarray((np.clip(h*.7+.15, 0, 1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.4))).astype(float)/255*4*rl; gx = np.roll(h, 1, 1)-np.roll(h, -1, 1); gy = np.roll(h, -1, 0)-np.roll(h, 1, 0); n = np.stack([gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=2, keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).resize((512, 512), Image.LANCZOS).save(f'{OUT}/{nom}_n.webp', quality=82)
def ell(d, x, y, a, b, c): d.ellipse((x-a, y-b, x+a, y+b), fill=c)
def petale(d, x, y, a, r0, r1, w, c, n=20):
    P = []
    for s in (1, -1):
        for i in range(n+1): t = i/n if s > 0 else 1-i/n; r = r0+(r1-r0)*t; e = w*math.sin(math.pi*t**.8)*s; P.append((x+r*math.cos(a)-e*math.sin(a), y+r*math.sin(a)+e*math.cos(a)))
    d.polygon(P, fill=c)
def salon():   # les grands anneaux orange et bruns, en quinconce
    im, d = neuf('#6a3718'); u = W/4
    def f(dx, dy):
        for j in range(4):
            for i in range(2):
                x, y = dx+(i*2+(j % 2))*u+u, dy+j*u+u/2
                for a, c in ((1.02, '#4a2411'), (.92, '#d9671d'), (.72, '#f0a43a'), (.52, '#8a3f16'), (.34, '#e8d3a0'), (.17, '#c9521a')): d.rounded_rectangle((x-u*a, y-u*a*.98/2-u*a*.45, x+u*a, y+u*a*.98/2+u*a*.45), radius=u*a*.86, fill=c)
    im, d = neuf('#4a2411')
    def f(dx, dy):
        for j in range(4):
            for i in range(3):
                x, y = dx+i*u*2-(j % 2)*u+u, dy+j*u+u/2
                for a, c in ((.98, '#d9671d'), (.78, '#f0a43a'), (.60, '#8a3f16'), (.42, '#e8d3a0'), (.24, '#c9521a')): d.rounded_rectangle((x-u*a, y-u*a*.62, x+u*a, y+u*a*.62), radius=u*a*.60, fill=c)
    repete(f); finir(im, 'h79sal', .20)
def parents():   # les grosses fleurs stylisées, vieux rose et vert olive
    im, d = neuf('#d9c49a')
    def fl(x, y, r, c1, c2, c3, n, a0):
        for k in range(n): petale(d, x, y, a0+k*2*math.pi/n, r*.18, r, r*.30, c1)
        for k in range(n): petale(d, x, y, a0+k*2*math.pi/n, r*.22, r*.74, r*.17, c2)
        ell(d, x, y, r*.30, r*.30, c3); ell(d, x, y, r*.18, r*.18, '#3f2a18')
        for k in range(9): ell(d, x+r*.24*math.cos(k*.698), y+r*.24*math.sin(k*.698), r*.035, r*.035, '#f0dca0')
    def f(dx, dy):
        for x, y in ((.25, .25), (.75, .75)):
            X, Y = dx+x*W, dy+y*W
            for s in (1, -1):
                d.line([(X+s*W*.02*math.sin(t/6)+s*W*.25*(t/30)**1.6, Y+W*.5*t/30) for t in range(31)], fill='#7c7a34', width=16, joint='curve')
                for t in (9, 15, 21): q = X+s*W*.02*math.sin(t/6)+s*W*.25*(t/30)**1.6; petale(d, q, Y+W*.5*t/30, (.4 if s > 0 else 2.7), 0, W*.095, W*.026, '#8f8c3c'); petale(d, q, Y+W*.5*t/30, (3.5 if s > 0 else -.4), 0, W*.080, W*.022, '#6a6a2c')
        fl(dx+.25*W, dy+.25*W, W*.190, '#b8604a', '#d98a68', '#e8b04a', 9, .2); fl(dx+.75*W, dy+.75*W, W*.190, '#b8604a', '#d98a68', '#e8b04a', 9, .5); fl(dx+.75*W, dy+.25*W, W*.115, '#a8823a', '#d0ac5c', '#b8604a', 7, .1); fl(dx+.25*W, dy+.75*W, W*.115, '#a8823a', '#d0ac5c', '#b8604a', 7, .8)
    repete(f); finir(im, 'h79par', .18)
def enfant():   # les ballons, les bateaux, les petites autos, sur fond crème
    im, d = neuf('#e6d8ae')
    def f(dx, dy):
        for i, (x, y) in enumerate([(.13, .15), (.63, .12), (.38, .38), (.88, .40), (.13, .64), (.63, .62), (.38, .87), (.88, .88)]):
            X, Y = dx+x*W, dy+y*W; c = ('#c8482c', '#3f7a94', '#d99a28', '#5c8a4a')[i % 4]
            if i % 3 == 0:
                ell(d, X, Y, 88, 104, c); ell(d, X-28, Y-38, 22, 30, '#f2e8cc'); d.polygon([(X-16, Y+122), (X+16, Y+122), (X, Y+98)], fill=c); d.line([(X+14*math.sin(t*.5), Y+122+t*9) for t in range(20)], fill='#5a4630', width=6)
            elif i % 3 == 1:
                d.polygon([(X-110, Y+30), (X+110, Y+30), (X+72, Y+86), (X-72, Y+86)], fill=c); d.polygon([(X-6, Y+20), (X-6, Y-110), (X-84, Y+20)], fill='#f2e8cc'); d.polygon([(X+8, Y+20), (X+8, Y-84), (X+72, Y+20)], fill='#c8482c' if c != '#c8482c' else '#3f7a94'); d.line((X, Y-116, X, Y+32), fill='#5a4630', width=8)
            else:
                d.rounded_rectangle((X-112, Y-8, X+112, Y+46), 26, fill=c); d.polygon([(X-62, Y-6), (X-40, Y-62), (X+40, Y-62), (X+68, Y-6)], fill=c); d.polygon([(X-44, Y-10), (X-30, Y-48), (X-4, Y-48), (X-4, Y-10)], fill='#f2e8cc'); d.polygon([(X+6, Y-10), (X+6, Y-48), (X+32, Y-48), (X+48, Y-10)], fill='#f2e8cc'); [(ell(d, X+q, Y+48, 27, 27, '#3a2c20'), ell(d, X+q, Y+48, 11, 11, '#d8c89a')) for q in (-60, 62)]
        for k in range(26): x, y = P[k]; ell(d, dx+x*W, dy+y*W, 9, 9, '#c8a868')
    P = R.random((26, 2)); repete(f); finir(im, 'h79enf', .22)
def cuisine():   # le vinyle de la cuisine : carreaux, une marguerite sur deux, orange et vert
    im, d = neuf('#e4d6ac'); n = 8; u = W/n
    for j in range(n):
        for i in range(n):
            x, y = (i+.5)*u, (j+.5)*u
            if (i+j) % 2:
                for k in range(8): petale(d, x, y, k*math.pi/4, u*.08, u*.40, u*.10, '#d8701f')
                ell(d, x, y, u*.11, u*.11, '#6a3a16')
            else: d.rounded_rectangle((x-u*.32, y-u*.32, x+u*.32, y+u*.32), u*.16, outline='#8a9040', width=16); d.rounded_rectangle((x-u*.16, y-u*.16, x+u*.16, y+u*.16), u*.08, fill='#a8ac58')
    for k in range(n+1): d.line((k*u, 0, k*u, W), fill='#b8a878', width=8); d.line((0, k*u, W, k*u), fill='#b8a878', width=8)
    finir(im, 'h79cui', .20)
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
salon(); parents(); enfant(); cuisine(); damas('h79cou', '#7a5a2c', '#c09a4c', '#6c4e26', .22); damas('h79fon', '#5c6350', '#7c846a', '#545b49', .42); sols()

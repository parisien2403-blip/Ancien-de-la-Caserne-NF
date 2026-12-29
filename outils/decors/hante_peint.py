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
# ————————————————————————————————————————————————————————— les papiers peints des photos de la famille (redessinés)
def tache(d, x, y, r, n, c, g, a=.55, o=0.):   # une fleur touffue : des pétales serrés, au bord irrégulier
    for k in range(n): q = o+k*2*math.pi/n+g.uniform(-.2, .2); e = r*g.uniform(.82, 1.12); ell(d, x+e*.62*math.cos(q), y+e*.62*math.sin(q), r*a*g.uniform(.7, 1.05), r*a*g.uniform(.7, 1.05), c)
def eventail(d, x, y, r, a, c, c2, c3, n=7):   # l'œillet vu de profil : l'éventail festonné, ses stries, son cœur clair
    P = []
    for k in range(n*8+1): t = k/(n*8); q = a+(t-.5)*4.1; e = r*(.86+.14*abs(math.sin(math.pi*t*n))**.6); P.append((x+e*math.cos(q), y+e*math.sin(q)))
    d.polygon(P, fill=c); P = [(x+(px-x)*.80, y+(py-y)*.80) for px, py in P]; d.polygon(P, fill=c2); P = [(x+(px-x)*.72, y+(py-y)*.72) for px, py in P]; d.polygon(P, fill=c)
    for k in range(n+1): q = a+(k/n-.5)*3.9; d.line([(x+r*.30*math.cos(q), y+r*.30*math.sin(q)), (x+r*.78*math.cos(q), y+r*.78*math.sin(q))], fill=c2, width=max(2, int(r*.045)))
    ell(d, x, y, r*.22, r*.22, c3); ell(d, x, y, r*.11, r*.11, c)
def salon_photo():   # le salon : les œillets par trois, ton sur ton, brun rosé sur beige, pris dans des rubans de feuillage
    im, d = neuf('#dcc6ac'); C, C2, C3, F, F2 = '#a87a5c', '#c39a7c', '#e8d6c0', '#c4a184', '#b58d70'
    def f(dx, dy):
        for x, y in ((.25, .25), (.75, .75)):
            X, Y = dx+x*W, dy+y*W; q = W*.5
            for s in (1, -1):   # le ruban ondulé, ses feuilles
                R_ = [(X+s*(q*.5+q*.095*math.sin(2*math.pi*t/40)), Y-q+2*q*t/40) for t in range(41)]; d.line(R_, fill=F, width=int(W*.012), joint='curve')
                for t in range(1, 40, 3): px, py = R_[t]; k = 1 if t % 2 else -1; petale(d, px, py, -math.pi/2+k*.75, 0, W*.050, W*.012, F); petale(d, px, py, -math.pi/2+k*1.25, 0, W*.034, W*.010, F2)
            for a, l, w, c in ((-2.5, .17, .020, F), (-.64, .17, .020, F), (2.35, .19, .021, F), (.79, .19, .021, F), (1.57, .215, .022, F), (-1.57, .20, .018, F), (2.75, .15, .016, F2), (.39, .15, .016, F2), (1.95, .175, .014, F2), (1.19, .175, .014, F2)): petale(d, X, Y+W*.01, a, W*.03, W*l, W*w, c)
            for (u, v, r, a) in ((-.090, .040, .092, -2.45), (.090, .040, .092, -.69), (0, -.085, .108, -math.pi/2), (0, .125, .070, math.pi/2)): eventail(d, X+u*W, Y+v*W, r*W, a, C, C2, C3)
            for s in (1, -1): [petale(d, X+s*W*.25, Y+v*W, (.2 if s > 0 else math.pi-.2)+o_, 0, W*.10, W*.018, F) for v in (-.13, .02, .15) for o_ in (-.5, .5)]
            for u, v, r in ((-.150, -.105, .040), (.150, -.105, .040), (-.088, .175, .034), (.088, .175, .034), (0, -.232, .034), (0, .225, .026)): eventail(d, X+u*W, Y+v*W, r*W, -math.pi/2, F2, F, C3, 5)
    repete(f); finir(im, 'h79sal', .12)
def couloir_photo():   # le couloir et les panneaux des portes : les bouquets sombres dans leur médaillon clair, cerclés de feuillage brun, sur un fond crème
    im, d = neuf('#d9ccb2'); g0 = np.random.default_rng(5).bit_generator.state
    def bouq(X, Y, s):
        g = np.random.default_rng(11+s); r = W*.142
        for k in range(110):   # la couronne de feuillage : touffue, brune, plus lâche dehors
            q = k*2*math.pi/110; e = g.uniform(.90, 1.17)+.05*math.sin(q*6); x, y = X+r*1.62*e*math.cos(q)*.92, Y+r*1.62*e*math.sin(q)*1.12; c = ('#8d765f', '#a08a70', '#7c6655', '#93806f')[k % 4]; petale(d, x, y, q+g.uniform(-1.3, 1.3), -W*.012, W*g.uniform(.030, .052), W*.011, c); petale(d, x, y, q+math.pi/2+g.uniform(-.5, .5), -W*.02, W*.034, W*.010, c); k % 4 == 0 and tache(d, x, y, W*.021, 6, ('#6d5548', '#85695a')[k % 2], g)
        for k in range(26): q = k*2*math.pi/26; petale(d, X+r*1.24*math.cos(q)*.9, Y+r*1.24*math.sin(q)*1.1, q, 0, W*.034, W*.008, '#bba88e')   # les pointes claires du halo
        for k in range(24): q = k*2*math.pi/24+.1; petale(d, X, Y, q, r*.55, r*(.98+.12*(k % 2)), W*.015, ('#463b38', '#5a4a40', '#3a3232')[k % 3])   # le bouquet
        for u, v, q, c, c2 in ((-.045, -.045, .050, '#2f2a2e', '#54474a'), (.048, -.038, .046, '#3b3230', '#6b5548'), (.002, .012, .054, '#54403a', '#7e6455'), (-.052, .045, .044, '#40353a', '#665052'), (.050, .050, .048, '#2c272b', '#50444a'), (.0, -.092, .034, '#5b473c', '#84695a'), (.0, .096, .036, '#4a3b36', '#735a4c')): tache(d, X+u*W, Y+v*W, q*W, 9, c, g); tache(d, X+u*W, Y+v*W, q*W*.55, 6, c2, g); ell(d, X+u*W, Y+v*W, q*W*.16, q*W*.16, c)
    def f(dx, dy):
        for x, y, s in ((.25, .25, 0), (.75, .75, 1)): bouq(dx+x*W, dy+y*W, s)
        for x, y in ((.75, .25), (.25, .75)):   # entre les médaillons, les petites fleurs
            X, Y = dx+x*W, dy+y*W; g = np.random.default_rng(23)
            for a in range(14): petale(d, X, Y, a*math.pi/7+.2, W*.01, W*g.uniform(.055, .098), W*.013, ('#a39078', '#8f7b66')[a % 2])
            tache(d, X, Y, W*.040, 8, '#6e5749', g); tache(d, X, Y, W*.014, 5, '#a58c76', g)
            for u, v in ((0, -.115), (0, .115), (-.085, .03), (.085, -.03), (.05, .16), (-.05, -.16), (.03, -.20), (-.03, .20)): tache(d, X+u*W, Y+v*W, W*.020, 6, '#8d7462', g); [petale(d, X+u*W, Y+v*W, a, W*.012, W*.040, W*.008, '#b09c82') for a in (.6, 2.5, 3.7, 5.6)]
    repete(f); im = im.filter(ImageFilter.GaussianBlur(3.2)); finir(im, 'h79cou', .12, .035)
def arbres():   # le mur derrière le canapé : le ciel d'aube orangé et mauve, les arbres nus aux feuilles blanches ; un tour de papier = la hauteur du mur
    y, x = np.mgrid[0:N, 0:N]/N; T = 2*math.pi; g = np.random.default_rng(31); q = np.zeros((N, N))
    for k in range(60): a, b = int(g.integers(-2, 3)), int(g.integers(1, 15)); q += np.sin(T*(a*x+b*y)+g.uniform(0, 6)+.6*np.sin(T*x+g.uniform(0, 6)))/(1+.35*b+abs(a)*.8)
    q /= np.abs(q).max(); m = np.clip(.5+.5*np.sin(T*x+.8)*.7+.35*q, 0, 1)[..., None]; b = np.clip(y*1.1+.25*q, 0, 1)[..., None]
    c = np.array((212, 172, 146.))*m+np.array((192, 166, 163.))*(1-m); c = c*(1-.55*b)+np.array((220, 168, 128.))*.55*b; c += 22*q[..., None]*np.array((1, .75, .45))
    im = Image.fromarray(np.clip(c, 0, 255).astype('u1')).resize((W, W), Image.BICUBIC); d = ImageDraw.Draw(im, 'RGBA')
    def arbre(X, Y, h, s):
        g = np.random.default_rng(s)
        def br(px, py, a, l, w, n):
            P = [(px, py)]
            for t in range(6): a += g.uniform(-.10, .10)-.05*math.cos(a)*(1 if a > -math.pi/2 else -1)*0; px += l/6*math.cos(a); py += l/6*math.sin(a); P.append((px, py))
            d.line(P, fill=(122, 88, 74, 175 if n > 2 else 135), width=max(2, int(w)), joint='curve')
            if n == 0:
                if g.random() < .24:   # la feuille blanche, dressée, un peu floue
                    for e, al in ((1.5, 60), (1.15, 110), (.8, 200)): petale(d, px, py, a+g.uniform(-.25, .25), 0, h*.150*e, h*.019*e, (246, 236, 230, al))
                return
            for k in range(2 if n < 4 else 3): br(px, py, a+(k-(.5 if n < 4 else 1))*g.uniform(.55, .85), l*g.uniform(.66, .84), w*.62, n-1)
            n < 4 and g.random() < .7 and br(*P[3], a+g.choice((-1, 1))*.7, l*.5, w*.5, max(0, n-2))
        br(X, Y, -math.pi/2, h*.26, h*.016, 4)
    for dx in (-W, 0, W):
        for x, y, h, s in ((.20, .66, .40, 3), (.55, .80, .50, 8), (.86, .60, .34, 14), (.38, .47, .26, 21), (.72, .44, .24, 27), (.04, .86, .36, 33), (.34, .93, .30, 40), (.78, .95, .32, 47)): arbre(dx+x*W, y*W, h*W, s)
    im = im.filter(ImageFilter.GaussianBlur(1.6)); finir(im, 'h79arb', .08, .035, rel=np.random.default_rng(3).uniform(.3, .7, (N, N)), rl=.6)
parents(); enfants(); peinture(); drap(); cuisine(); damas('h79fon', '#c9c8b0', '#a5aa90', '#bdbda4', .34); sols(); salon_photo(); couloir_photo(); arbres()

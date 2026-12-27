# (10.555) Le Memphis, 3 impasse de Bonne-Nouvelle, d'après photos : le rez-de-chaussée noir et or, l'auvent rayé en touches de piano, les soleils, les sept lettres en drapeau ; au-dessus, l'immeuble crème aux persiennes mauves
#   python memphis_f.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade, -y devant (la rue), z en haut
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/cadet2.py').read().split("\nW1, N1 = ")[0])
for n, c, k in (('mno', '#34343a', dict(refl=.12, rough=.55)), ('mno2', '#45454c', {}), ('mno3', '#1d1d21', {}), ('mor', '#e0a126', dict(refl=.1, rough=.5)), ('mbl', '#f2efe6', {}), ('mro', '#c9303a', {}), ('mcr', '#f1e8d2', {}), ('mcr2', '#e2d7bd', {}), ('mcr3', '#f8f1e0', {}), ('mau', '#efe6ec', {}), ('mau2', '#b9a2ba', {}), ('mzi', '#7f868c', dict(refl=.2, rough=.5)), ('mvi', '#333d46', dict(refl=.5, rough=.12)), ('mri', '#eee4cc', {}), ('mch', '#f7dfae', {}), ('mfe', '#2a2a2c', {}), ('mtu', '#b9ae97', {}), ('aff1', '#7a2f86', {}), ('aff2', '#1f6f9a', {}), ('aff3', '#c8501e', {})): mat(n, c, tex=k.pop('tex', None), **k)
W, H1 = 19.6, 5.3; A, B = -W/2, W/2; POL = '../../../../..'+_d+'/polices/SpicyRice-Regular.ttf'; SAN = 'LiberationSans-Bold.ttf'; HE, NE = 3.0, 4; ZH = H1+NE*HE; PORTE = -1.7
def pave(x0, x1, y0, z0, z1, m='mor'): G.add([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], [np.array([[0, 1, 2, 3]])], m, L=9)
def touches(a, b, y, z0, z1, p=.105, l=.055):   # les touches de piano dorées
    if LOIN: p *= 3; l *= 3
    n = max(1, int((b-a)/p)); [pave(a+(i+.5)*(b-a)/n-l/2, a+(i+.5)*(b-a)/n+l/2, y-.004, z0, z1) for i in range(n)]
def berceau(a, b, z0, h, d, m='mno', ray=None, y0=0.):   # l'auvent en quart de cylindre
    n = F3(9, 6, 4); T = np.linspace(0, pi/2, n); P = [(y0-d*math.cos(t)**.8 if t < pi/2 else y0, z0+h*.36+h*.64*math.sin(t)) for t in T]; Q = [(y0-d, z0)]+P
    X = [a, b] if not ray or LOIN else None
    if X: nappe([[(x, y, z) for x in (a, b)] for y, z in Q], m, vers=(0, -1, .6), L=9)
    else:   # rayé : noir, or étroit, noir, or large
        k = int((b-a)/.30); u = (b-a)/k
        for i in range(k):
            for p, q, c in ((0, .34, m), (.34, .44, 'mor'), (.44, .56, m), (.56, .80, 'mor'), (.80, 1, m)): nappe([[(x, y-(.006 if c == 'mor' else 0), z) for x in (a+(i+p)*u, a+(i+q)*u)] for y, z in Q], c, vers=(0, -1, .6), L=9)
    for x, s in ((a, -1), (b, 1)): G.add([(x, y0, z0)]+[(x, y, z) for y, z in Q], [np.array([[0, i+1, i+2] if s < 0 else [0, i+2, i+1] for i in range(len(Q)-1)])], m, L=9)
    nappe([[(x, y, z0) for x in (a, b)] for y in (y0-d, y0)], 'mno3', vers=(0, 0, -1), L=9)
def goutte(cx, cz, y, a, r0, r1, l, m):   # une goutte qui jaillit du soleil
    n = 7; P = [(r0, 0)]+[(r0+(r1-r0)*(.25+.75*t), l*math.sin(min(1, .35+t*.9)*pi*.62)) for t in np.linspace(0, 1, n)]+[(r1+l*.5, 0)]; pts = [(r, w) for r, w in P]+[(r, -w) for r, w in P[-2:0:-1]]; e = (1.28, 1.)
    G.add([(cx+(r*math.cos(a)-w*math.sin(a))*e[0], y, cz+(r*math.sin(a)+w*math.cos(a))*e[1]) for r, w in pts], [np.array([[0, i, i+1]]) for i in range(1, len(pts)-1)], m, L=9)
def soleil(cx, cz, y, R, texte=None):   # le demi-soleil, son arc, les gouttes blanches et rouges, les vagues
    r = R*.40; n = 9; e = 1.0
    G.add([(cx, y, cz)]+[(cx+r*.24*math.cos(t), y-.002, cz+r*.24*math.sin(t)) for t in np.linspace(0, pi, 13)], [np.array([[0, i+1, i+2] for i in range(12)])], 'mbl', L=9)
    for i in range(n): t0, t1 = pi*(i+.18)/n, pi*(i+.82)/n; G.add([(cx+q*r*math.cos(t), y, cz+q*r*math.sin(t)) for q, t in ((.30, t0), (.92, t0), (.92, t1), (.30, t1))], [np.array([[0, 1, 2, 3]])], 'mor', L=9)
    T = np.linspace(0, pi, F3(25, 15, 9)); nappe([[(cx+q*math.cos(t), y-.001, cz+q*math.sin(t)) for t in T] for q in (r, r*1.17)], 'mbl' if not texte else 'mor', vers=(0, -1, 0), L=9)
    if not LOIN:
        for i in range(13): goutte(cx, cz, y, pi*(i+.5)/13, r*1.32, R*(.92 if i % 2 == 0 else .84), R*.040, 'mbl' if i % 2 == 0 else 'mro')
        for s in S2: tube([(cx+s*(r*1.3+R*.95*t), y-.004, cz+.03+.028*abs(math.sin(t*4*pi))) for t in np.linspace(0, .85, 25)], .011, 'mro', 4, L=9)
def lune(cx, z0, w, h, d, texte=None):   # l'enseigne en demi-lune : la face, la tranche aux touches dorées
    n = F3(23, 15, 9); T = np.linspace(0, pi, n); C = [(cx-w/2*math.cos(t), z0+h*math.sin(t)**.86) for t in T]
    G.add([(cx, -d, z0)]+[(x, -d, z) for x, z in C], [np.array([[0, i+2, i+1][::-1] for i in range(n-1)])], 'mno', L=9)
    for i in range(n-1):
        (x, z), (x2, z2) = C[i], C[i+1]; nappe([[(p, y, q) for p, q in ((x, z), (x2, z2))] for y in (-d, .02)], 'mno', vers=(x+x2-2*cx, 0, z+z2-2*z0), L=9)
        if not LOIN: f = lambda u: (x+(x2-x)*u, z+(z2-z)*u); a, b = f(.25), f(.75); nx, nz = z-z2, x2-x; l = math.hypot(nx, nz); o = lambda p: (p[0]+nx/l*.005*(-1 if nz < 0 else 1)*1, p[1]+abs(nz)/l*.005); nappe([[(o(p)[0]+(.004 if x > cx else -.004), y, o(p)[1]) for p in (a, b)] for y in (-d+.05, -.05)], 'mor', vers=(x+x2-2*cx, 0, z+z2-2*z0), L=9)
    nappe([[(x, y, z0) for x in (cx-w/2, cx+w/2)] for y in (-d, .02)], 'mno3', vers=(0, 0, -1), L=9)
def persienne(x, z, w, h, ouv, seed):   # la fenêtre et ses persiennes mauves
    bt(x-w/2-.10, x+w/2+.10, -.05, .10, z-.10, z, 'mcr3'); [bt(x+s*(w/2+.05)-.05, x+s*(w/2+.05)+.05, -.03, .06, z, z+h+.1, 'mcr3') for s in S2]; bt(x-w/2-.10, x+w/2+.10, -.03, .06, z+h, z+h+.12, 'mcr3'); LOIN or bt(x-w/2-.16, x+w/2+.16, -.09, .06, z+h+.12, z+h+.18, 'mcr3')
    if ouv:
        bt(x-w/2, x+w/2, .16, .18, z, z+h, 'mvi' if seed % 3 else 'mri'); [bt(p-.03, p+.03, .11, .17, z, z+h, 'mbl') for p in (x-w/2+.03, x, x+w/2-.03)]; bt(x-w/2, x+w/2, .11, .17, z+h*.66, z+h*.66+.05, 'mbl')
        for q in range(0 if LOIN else 9): bt(x-w/2+.05+q*(w-.1)/8-.007, x-w/2+.05+q*(w-.1)/8+.007, -.03, -.015, z+.05, z+.86, 'mfe')
        LOIN or bt(x-w/2, x+w/2, -.04, -.005, z+.86, z+.90, 'mfe')
        for q in S2: volet(x+q*(w/2+w/4+.02), z, w/2, h, -.05)
    else: [volet(x+q*w/4, z, w/2-.01, h, .04) for q in S2]
def volet(c, z, w, h, y):
    if LOIN: bt(c-w/2, c+w/2, y, y+.04, z, z+h, 'mau'); return
    [bt(p-.022, p+.022, y, y+.04, z, z+h, 'mau') for p in (c-w/2+.022, c+w/2-.022)]; [bt(c-w/2, c+w/2, y, y+.04, q, q+.05, 'mau') for q in (z, z+h*.48, z+h-.05)]
    bt(c-w/2+.03, c+w/2-.03, y+.03, y+.038, z, z+h, 'mau2')
    for q in np.arange(z+.08, z+h-.05, .088 if not MOB else .15): nappe([[(p, y+e, q+f) for p in (c-w/2+.04, c+w/2-.04)] for e, f in ((.004, 0), (.03, .05))], 'mau', vers=(0, -1, .5), L=9)
def etages():
    bt(A, B, .20, .60, H1, ZH, 'mcr2'); X = [A+W*(i+.5)/9 for i in range(9)]; w, h = 1.02, 2.0
    for f in range(NE):
        z = H1+f*HE+.55; hh = h-(.12*f)
        ed = [A]+[v for x in X for v in (x-w/2, x+w/2)]+[B]; [bt(ed[2*i], ed[2*i+1], 0, .2, H1+f*HE, H1+(f+1)*HE, 'mcr') for i in range(10)]
        for x in X: bt(x-w/2, x+w/2, 0, .2, H1+f*HE, z, 'mcr'); bt(x-w/2, x+w/2, 0, .2, z+hh, H1+(f+1)*HE, 'mcr')
        for i, x in enumerate(X): persienne(x, z, w, hh, (i*5+f*7) % 11 in (1, 4, 8), i+f)
        bt(A, B, -.07, .02, H1+f*HE+.02, H1+f*HE+.16, 'mcr3'); LOIN or bt(A, B, -.11, .02, H1+f*HE+.16, H1+f*HE+.20, 'mcr3')
    bt(A, B, -.10, .2, ZH-.25, ZH, 'mcr3'); bt(A, B, -.34, .3, ZH, ZH+.18, 'mcr3'); LOIN or [bt(x-.05, x+.05, -.28, 0, ZH-.13, ZH, 'mcr3') for x in np.arange(A+.15, B, .32)]
    # le comble de zinc, ses lucarnes, les souches
    nappe([[(x, y, z) for x in np.linspace(A, B, 15)] for y, z in ((-.05, ZH+.18), (.75, ZH+2.5), (3.2, ZH+3.3), (6, ZH+3.4))], 'mzi', vers=(0, -.5, 1), L=9); LOIN or [tube([(x, -.06, ZH+.2), (x, .74, ZH+2.52), (x, 3.2, ZH+3.32)], .016, 'mzi', 3, L=9) for x in np.arange(A+.3, B, .65)]
    for x in X[::2]: bt(x-.55, x+.55, -.02, 1.2, ZH+.45, ZH+2.0, 'mzi'); bt(x-.42, x+.42, -.05, -.02, ZH+.58, ZH+1.85, 'mvi'); [bt(x+s*.45-.05, x+s*.45+.05, -.08, -.02, ZH+.5, ZH+1.95, 'mbl') for s in S2]; bt(x-.03, x+.03, -.07, -.02, ZH+.58, ZH+1.85, 'mbl'); bt(x-.62, x+.62, -.12, 1.3, ZH+2.0, ZH+2.1, 'mzi')
    for x in (A+.35, B-.35): bt(x-.32, x+.32, 1.2, 3.0, ZH+1.5, ZH+4.3, 'mcr2'); LOIN or [lathe(x, 1.5+k*.4, ZH+4.3, [(.12, 0), (.10, .5), (.13, .52), (0, .52)], 'ocr', 9, L=9) for k in range(4)]
    tube([(A+.16, -.12, 0), (A+.16, -.12, 2.9)], .085, 'mno', 9, L=9); tube([(A+.16, -.12, 2.9), (A+.16, -.12, ZH-.1)], .07, 'mtu', 9, L=9); tube([(B-.55, -.1, H1+.6), (B-.55, -.1, ZH-.1)], .06, 'mtu', 7, L=9); LOIN or [bt(A+.05, A+.27, -.14, 0, z, z+.05, 'mfe') for z in np.arange(1, ZH, 2.2)]
def rdc():
    d0, d1 = PORTE-1.45, PORTE+1.45; e0, e1 = -5.85, -4.65   # la grande entrée ; la petite porte du n° 3
    for a, b in ((A, e0), (e1, d0), (d1, B)): bt(a, b, -.02, .3, 0, H1-.1, 'mno'); bt(a, b, -.07, 0, 0, .42, 'mno2'); LOIN or [bt(x-.012, x+.012, -.075, -.065, 0, .42, 'mno3') for x in np.arange(a+.5, b, .75)]
    bt(e0, e1, -.02, .3, 2.35, H1-.1, 'mno'); bt(d0, d1, -.02, .3, 2.55, H1-.1, 'mno'); bt(A, B, .9, 1.0, 0, H1, 'mno3')
    # le bandeau : le filet d'or, les touches, puis le grand auvent rayé
    for a, b in ((A+.35, -6.2), (-4.2, d0-.25), (d1+.25, B-.1)): pave(a, b, -.026, 4.02, 4.13)
    bt(A+.3, B, -.10, 0, 4.36, 4.40, 'mor'); bt(A+.3, B, -.12, 0, 4.40, 4.62, 'mno2'); touches(A+.35, B-.05, -.122, 4.42, 4.60, .10, .05); bt(A+.3, B, -.50, 0, 4.62, 4.68, 'mor'); berceau(A+.3, B, 4.68, .66, .55, ray=1)
    LOIN or [(tube([(x, -.45, 5.2), (x, -.72, 5.42)], .016, 'mfe', 5, L=9), bt(x-.13, x+.13, -.86, -.68, 5.36, 5.52, 'mfe')) for x in (-6.6, -2.4, 2.6, 7.4)]
    # à gauche : la haute fenêtre aveugle à lames, l'appui, l'affiche sous verre et son petit auvent
    x0, x1 = -9.15, -6.75; bt(x0, x1, -.03, .0, 1.62, 3.92, 'mno3'); [bt(p-.05, p+.05, -.06, 0, 1.55, 4.0, 'mno2') for p in (x0, x1)]; bt(x0-.12, x1+.12, -.16, 0, 1.48, 1.60, 'mno2')
    if not LOIN: [[bt(x-.13, x+.13, -.05, -.02, 1.64, 3.9, 'mno'), [bt(x-.09, x+.09, -.062, -.05, z, z+.05, 'mno2') for z in np.arange(1.85, 3.75, .16)]] for x in np.linspace(x0+.2, x1-.2, 7)]
    # la petite porte du n° 3 : le rideau de lames, l'auvent, le soleil
    c = (e0+e1)/2; bt(e0, e1, .10, .14, 0, 2.35, 'mno2'); LOIN or [bt(e0+.06, e1-.06, .08, .10, z, z+.07, 'mno') for z in np.arange(.2, 2.3, .13)]; berceau(c-1.0, c+1.0, 2.38, .42, .46); touches(c-.96, c+.96, -.462, 2.44, 2.62); bt(c-1.0, c+1.0, -.468, -.45, 2.385, 2.41, 'mor')
    bt(c-.42, c+.42, -.04, 0, 2.85, 3.4, 'mno3'); lune(c, 3.18, 1.75, .86, .26)
    for s in S2: bt(*sorted((c+s*.66, c+s*.98)), -.045, 0, .9, 2.1, 'mno3'); [pave(*sorted((c+s*.70, c+s*.94)), -.049, z, z+.07) for z in np.arange(1.0, 2.05, .14 if not LOIN else .28)]
    LOIN or lettres('3', c+1.12, -.03, 2.68, .13, .004, 'mbl', SAN)
    # la grande entrée : le renfoncement, les portes de laiton, la marquise à touches, la demi-lune
    for s in S2: bt(*sorted((PORTE+s*1.45, PORTE+s*1.37)), -.05, .9, 0, 2.55, 'mno2')
    bt(d0+.08, d1-.08, -1.1, .84, 0, .014, 'mro'); bt(d0, d1, .84, .9, 0, 2.55, 'mno2'); berceau(d0-.12, d1+.12, 2.55, .42, .98); touches(d0-.06, d1+.06, -.982, 2.60, 2.80); bt(d0-.12, d1+.12, -.99, -.96, 2.55, 2.59, 'mor')
    LOIN or [nappe([[(d1+.126 if s > 0 else d0-.126, y, z) for y in (q, q+.055)] for z in (2.60, 2.74)], 'mor', vers=(s, 0, 0), L=9) for s in S2 for q in np.arange(-.92, -.05, .11)]
    lune(PORTE, 2.94, 2.7, 1.52, .72)
    # la longue aile : le vasistas grillé, les lames noires et or, les petits auvents
    bt(d1+.5, 5.2, -.03, 0, 3.05, 3.85, 'mno3'); LOIN or [bt(x-.025, x+.025, -.055, -.02, 3.05, 3.85, 'mno2') for x in np.arange(d1+.55, 5.2, .17)]
    for a, b in ((d1+.35, 1.7), (1.85, 3.4), (3.55, 4.9), (5.05, 7.1), (7.25, 9.4)):
        bt(a, b, -.05, 0, .55, 2.15, 'mno2'); fin = b > 5.5; p = .085 if fin else .15
        if LOIN: p *= 2.5
        for z in np.arange(.64, 2.08, p): nappe([[(x, y, z+q) for x in (a+.05, b-.05)] for y, q in ((-.085, 0), (-.055, p*.42))], 'mor', vers=(0, -1, .4), L=9)
    for a, b in ((.6, 2.6), (3.7, 5.6), (7.6, 9.3)): berceau(a, b, 2.38, .36, .40); touches(a+.03, b-.03, -.402, 2.43, 2.58); bt(a, b, -.408, -.39, 2.385, 2.405, 'mor')
    LOIN or [bt(6.2, 6.7, -.04, 0, 3.1, 3.7, 'mno3'), [bt(6.22, 6.68, -.05, -.03, z, z+.03, 'mno2') for z in np.arange(3.14, 3.7, .08)]]
def porte_():   # les portes de laiton et de verre fumé, éclairées de l'intérieur ; l'affiche de la semaine
    for s in S2:
        a, b = sorted((PORTE+s*.03, PORTE+s*1.30)); bt(a, b, .80, .82, .02, 2.5, 'mch' if LOIN else 'mro'); [bt(q-.04, q+.04, .74, .83, 0, 2.52, 'mor') for q in (a+.04, b-.04)]; [bt(a, b, .74, .83, z, z+.10, 'mor') for z in (.0, 2.42)]
        LOIN or tube([(PORTE+s*.16, .72, .9), (PORTE+s*.16, .64, .95), (PORTE+s*.16, .64, 1.65), (PORTE+s*.16, .72, 1.7)], .02, 'mor', 7, L=9)
    if not LOIN: [G.add([(PORTE+.62*s+r*math.cos(t), .735, 1.35+r*math.sin(t)) for r, t in ((.10, q-.10), (.42, q-.07), (.42, q+.07), (.10, q+.10))], [np.array([[0, 1, 2, 3]])], 'mor', L=9) for s in S2 for q in np.arange(12)*pi/6]; [boule(PORTE+x, y, 2.545, .055, 'mch', (1, 1, .5), 9, 5) for x in (-1.1, -.55, 0, .55, 1.1) for y in (-.75, -.35, .05, .45)]
def affiches():   # les affiches de la semaine, dans leur cadre éclairé (dessins inventés)
    for k, (x, c, t) in enumerate(((-3.95, 'aff1', ('VENDREDI', 'SOIRÉE', 'DISCO')), (.22-.0, 'aff2', ('SAMEDI', 'NUIT', 'FUNK')))):
        w = .34; z0, z1 = .95, 2.1; bt(x-w-.05, x+w+.05, -.09, 0, z0-.05, z1+.05, 'mor'); bt(x-w, x+w, -.10, -.08, z0, z1, c)
        if LOIN: continue
        for i in range(12): a = 2*pi*i/12; G.add([(x+r*math.cos(q), -.103, 1.42+r*math.sin(q)) for r, q in ((.09, a-.12), (.27, a-.09), (.27, a+.09), (.09, a+.12))], [np.array([[0, 1, 2, 3]])], 'mor' if i % 2 else 'aff3', L=9)
        lettres(t[0], x, -.106, 1.90, .085, .001, 'mbl', SAN); lettres(t[1], x, -.112, 1.44, .12, .002, 'mbl', POL); lettres(t[2], x, -.112, 1.28, .12, .002, 'mbl', POL); lettres('de 23 h à l’aube', x, -.106, 1.03, .05, .001, 'mbl', SAN)
XE, ZE, PE, RE = -3.62, 11.75, .92, (.52, .36)
def drapeau():   # les sept plaques en tonneau, l'une sous l'autre, au bout de leurs potences
    n = F3(25, 17, 11); T = np.linspace(0, 2*pi, n)[:-1]; C = [(RE[0]*math.copysign(abs(math.cos(t))**.62, math.cos(t)), RE[1]*math.copysign(abs(math.sin(t))**.72, math.sin(t))) for t in T]; m = len(C); yc = -.98
    tube([(XE, -.40, ZE-6*PE-.5), (XE, -.40, ZE+.5)], .022, 'mfe', 5, L=9)
    for i in range(7):
        z = ZE-i*PE
        for s in S2: G.add([(XE+s*.075, yc+u, z+v) for u, v in C], [np.arange(m)[None] if s > 0 else np.arange(m)[::-1][None]], 'mno', L=9)
        nappe([[(XE+q*.075, yc+u, z+v) for u, v in C+C[:1]] for q in S2], 'mbl', vers=None, double=True, L=9); tube([(XE, 0, z), (XE, yc+RE[0], z)], .035, 'mno', 6, L=9); LOIN or bt(XE-.06, XE+.06, -.03, 0, z-.12, z+.12, 'mno')
def neon():   # ce qui s'allume la nuit : les lettres, les soleils, les mots
    for i, l in enumerate('MEmPHIS'.upper()):
        for s in S2:
            with G.at(XE+s*.078, -.98, ZE-i*PE, rz=s*pi/2): lettres(l, 0, 0, -.235, .47, .02, 'mor', POL)
    soleil((-5.25), 3.24, -.268, .80); soleil(PORTE, 3.62, -.728, .84); lettres('Memphis', PORTE, -.725, 3.12, .47, .05, 'mro', POL, .98)
    # le disque en drapeau, au bout de l'aile
    for s in S2:
        with G.at(8.7+s*.06, -.55, 3.55, rz=s*pi/2):
            G.add([(0, 0, 0)]+[(.17*math.cos(t), 0, .17*math.sin(t)) for t in np.linspace(0, 2*pi, 21)], [np.array([[0, i+1, i+2] for i in range(20)])], 'mor', L=9)
            [G.add([(r*math.cos(t), 0, r*math.sin(t)) for r, t in ((.20, q-.13), (.36, q-.10), (.36, q+.10), (.20, q+.13))], [np.array([[0, 1, 2, 3]])], 'mbl' if k % 2 else 'mor', L=9) for k, q in enumerate(np.arange(16)*pi/8)]
def disque():
    T = np.linspace(0, 2*pi, 21); tube([(8.7, 0, 3.55), (8.7, -.2, 3.55)], .035, 'mno', 6, L=9)
    with G.at(8.7, -.55, 3.55):
        for s in S2: G.add([(s*.055, .44*math.cos(t), .44*math.sin(t)) for t in T[:-1]], [np.arange(20)[None] if s > 0 else np.arange(20)[::-1][None]], 'mno', L=9)
        nappe([[(q*.055, .44*math.cos(t), .44*math.sin(t)) for t in T] for q in S2], 'mor', double=True, L=9)
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for CUR, fs in (('p_mem', (etages, rdc, drapeau, disque)), ('i_mem', (porte_, affiches)), ('lum_mem', (neon,))): G.objet(N(CUR)); [f() for f in fs]
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('memphis_f', sols={}, vu=('i_mem', 'lum_mem'), r_l=.06, clair=.0)

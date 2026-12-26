# La gare du Nord (Jacques-Ignace Hittorff, 1861-1865), côté rue de Dunkerque : le grand pavillon et sa verrière en plein cintre, les pilastres ioniques jumelés, les ailes à colonnes doriques, les pavillons d'angle à fronton, les statues des villes
#   python gare_nord.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; 160 m de long
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
for n, c, k in (('ve', '#56707c', {}), ('ver', '#58777c', {}), ('hor', '#f3efe0', {}), ('bois', '#4f6d72', {}), ('bois2', '#38525a', {}), ('laiton_', '#c79a3e', {}), ('ver2', '#3f5a60', {})): mat(n, c, **k)
def ville(k):   # une ville du Nord : la robe, la couronne de tours, le bouclier ou le sceptre
    def f():
        statues.corps(plis=11+k, larg=.94, ph=.5*k, manteau=1 if k % 2 else -1); statues.tete(barbe=0, cheveux=1, couronne=1); statues.bras(1, (.150, -.02, .60), (.120, -.120, .56 if k else .70)); statues.bras(-1, (.150, 0, .60), (.150, -.05, .46))
        if k != 1: statues.sceptre(.125, -.13, .02, 1.02)
        lathe_y0(-.150, -.06, .30, [(.115, 0), (.115, .02), (.09, .03), (.05, .045), (0, .05)], 'x')
    return f
def st(k, x, y, z, h, rz=0, mir=1, nf=0): V, T = statues.MOD['vil%d%s' % (k, 'g' if nf > 3000 else '')]; e = G.at(x, y, z, rz=rz); e.__enter__(); G.add(V*[mir*h, h, h], [T if mir > 0 else T[:, ::-1]], 'pjs', L=99, ang=62); e.__exit__(None, None, None)
def ent(x0, x1, z, h, y=0, s=1., dent=1):   # l'entablement : architrave, frise, denticules, corniche
    with G.at(0, y, 0):
        bande(x0, x1, [(0, z), (.12*s, z+.02), (.12*s, z+h*.16), (.18*s, z+h*.17), (.18*s, z+h*.32), (.26*s, z+h*.36), (.10*s, z+h*.40), (.10*s, z+h*.68), (.24*s, z+h*.72), (.26*s, z+h*.78), (.66*s, z+h*.82), (.70*s, z+h*.92), (.86*s, z+h*.98), (.86*s, z+h), (0, z+h*1.03)] if not LOIN else [(0, z), (.15*s, z+.02), (.2*s, z+h*.34), (.1*s, z+h*.42), (.2*s, z+h*.76), (.7*s, z+h*.83), (.86*s, z+h), (0, z+h*1.03)], 'pjs')
        if dent and not LOIN: n = max(1, round((x1-x0)/.80)); [lz(x0+(i+.24)*(x1-x0)/n, x0+(i+.76)*(x1-x0)/n, -.46*s, -.18*s, z+h*.735, z+h*.81, 'pjs', 0, L=9) for i in range(n)]
def verriere(cx, w, hs, zb, y=.5, nr=9, nh=5):   # la baie vitrée : le verre, la fonte rayonnante, les traverses
    A = arcade(cx, w, hs, F3(29, 15, 9), zb); G.add([(x, y, z) for x, z in A], [np.arange(len(A))[None]], 've', L=9)
    t = .10*w/8+.05; f = lambda P, r: tube([(x, y-.10, z) for x, z in P], r, 'ver', 4 if LOIN else 6, L=9)
    for k in range(1, nr): x = cx-w+2*w*k/nr; f([(x, zb), (x, hs)], t)
    for k in range(nh+1): z = zb+(hs-zb)*k/nh; f([(cx-w, z), (cx+w, z)], t*(1.5 if k in (0, nh) else .9))
    n = 9 if w > 6 else 7
    for k in range(1, n): a = pi*k/n; f([(cx+w*.30*math.cos(a), hs+w*.30*math.sin(a)), (cx+w*math.cos(a), hs+w*math.sin(a))], t)
    for r in (.30, .66): f([(cx+w*r*math.cos(a), hs+w*r*math.sin(a)) for a in np.linspace(0, pi, F3(19, 11, 7))], t)
def urne(x, y, z, k=1.): lathe(x, y, z, [(.42*k, 0), (.42*k, .18*k), (.16*k, .28*k), (.14*k, .46*k), (.42*k, .70*k), (.56*k, 1.1*k), (.50*k, 1.3*k), (.30*k, 1.36*k), (.40*k, 1.46*k), (.20*k, 1.6*k), (.06*k, 1.9*k), (0, 1.95*k)], 'pjs', F3(14, 9, 6), L=9)
def fronton(x0, x1, z, h, y=0, s=.8):   # le fronton : le tympan, ses rampants moulurés
    xm = (x0+x1)/2; G.add([(x0, y, z), (x1, y, z), (xm, y, z+h)], [np.array([[0, 1, 2]])], 'pjc', L=2)
    P = [(0, 0), (.14, .06), (.16, .34), (.60, .44), (.66, .70), (.80, .84), (.80, .98), (-.6, 1.1)]
    for q in S2:
        a = (x0-.7 if q < 0 else x1+.7, z-.05*h); b = (xm, z+h); nappe([[(p[0], y-s*e, p[1]+zz) for p in ((a, b) if q < 0 else (b, a))] for e, zz in P], 'pjs', vers=(0, -1, .5), L=9)
def porte(cx, w, z0, h, y=.35):
    bx(cx-w, cx+w, y+.04, y+.10, z0, z0+h, 'bois', 0, 9)
    for q in S2:
        c, l = cx+q*w/2, w*.47; bx(c-l, c+l, y-.02, y+.06, z0+.05, z0+h*.99, 'bois', 0, 9); bx(c-l*.80, c+l*.80, y-.05, y, z0+h*.36, z0+h*.95, 've', 0, 9)
        if not LOIN: bx(c-l*.82, c+l*.82, y-.06, y, z0+h*.05, z0+h*.30, 'bois2', 0, 9); bx(c-l*.62, c+l*.62, y-.08, y, z0+h*.09, z0+h*.26, 'bois', 0, 9); [bx(c-l*.82, c+l*.82, y-.08, y, z0+h*a, z0+h*a+.06, 'bois2', 0, 9) for a in (.355, .60, .78, .95)]; bx(c-.03, c+.03, y-.08, y, z0+h*.36, z0+h*.95, 'bois2', 0, 9); tube([(c-q*l*.72, y-.13, z0+h*.33), (c-q*l*.72, y-.13, z0+h*.48)], .03, 'laiton_', 5, L=9)
def centre():
    zc = 20.6; W0 = 27.2; hs = 10.8; bx(-W0, W0, .62, 14, 0, zc+2.2, 'pj', 0, 6)
    # la grande arche, les deux petites
    mur_arc(-11.2, 11.2, 0, zc, 0, 8.6, hs, 'pj', .60, 0, L=5); archivolte(0, 8.6, hs, 5.6, [(0, 0), (0, .20), (.28, .24), (.32, .34), (.74, .36), (.80, .50), (1.0, .50), (1.04, 0)], 'pjc'); verriere(0, 8.6, hs, 5.7, .42, 9, 3); lz(-8.6, 8.6, -.1, .5, 4.9, 5.7, 'pjc', 0, 5); lz(-.85, .85, -.72, 0, hs+8.4, zc+.1, 'pjs', .05, 9)
    for k in range(5): x = (k-2)*3.44; porte(x, 1.45, .1, 4.4, .30); [lz(x+q*1.72-.22, x+q*1.72+.22, -.12, .5, 0, 4.9, 'pjc', .02, 2) for q in S2]
    for s in S2:
        mur_arc(*sorted((s*13.6, s*24.0)), 0, zc, s*18.8, 3.9, 9.6, 'pj', .60, 0, L=5); archivolte(s*18.8, 3.9, 9.6, 5.6, [(0, 0), (0, .16), (.2, .2), (.24, .28), (.5, .3), (.62, .38), (.66, 0)], 'pjc'); verriere(s*18.8, 3.9, 9.6, 5.7, .42, 5, 3); lz(*sorted((s*18.8-3.9, s*18.8+3.9)), -.1, .5, 4.9, 5.7, 'pjc', 0, 5); porte(s*18.8, 1.7, .1, 4.4, .30); [lz(s*18.8+q*3.0-.9, s*18.8+q*3.0+.9, 0, .5, 0, 4.9, 'pj', .02, 2) for q in S2]
        # l'écusson et ses guirlandes au-dessus des petites arches
        lathe_y0(s*18.8, -.02, 17.0, [(1.15, 0), (1.15, .10), (.92, .16), (.86, .08), (0, .14)], 'pjs'); LOIN or [boule(s*18.8+1.5*math.cos(a), -.10, 17.0+1.35*math.sin(a), .20, 'pjs', (1.2, .6, 1), 7, 5) for a in np.linspace(-pi, 0, 11)]
        lz(*sorted((s*11.2, s*13.6)), 0, .62, 0, zc, 'pj', 0, 2.6); lz(*sorted((s*24.0, s*W0)), 0, .62, 0, zc, 'pj', 0, 2.6)
        for x in (10.55, 14.3, 23.35, 26.4): lz(s*x-1.05, s*x+1.05, -.95, .1, 0, 3.4, 'pjc', 0, 5); bande(s*x-1.15, s*x+1.15, [(.95, 3.3), (1.08, 3.42), (1.10, 3.7), (.8, 3.8)], 'pjs'); pilastre(s*x, 1.55, 3.7, zc, 0, .62)
        # la statue entre les pilastres jumelés
        lz(s*12.42-.62, s*12.42+.62, -1.25, .1, 0, 4.6, 'pjc', 0, 5); bande(s*12.42-.72, s*12.42+.72, [(1.2, 4.5), (1.36, 4.6), (1.36, 4.85), (.6, 4.9)], 'pjs'); st(2 if s > 0 else 0, s*12.42, -.70, 4.88, 4.4)
    bande(-8.6, 8.6, [(.1, 5.2), (.62, 5.3), (.70, 5.62), (.70, 5.86), (0, 5.9)], 'pjs')
    for k in range(8): x = -7.35+k*2.1; lz(x-.44, x+.44, -.62, .3, 5.86, 6.7, 'pjc'); st(k % 3, x, -.16, 6.7, 2.85, mir=1 if k % 2 else -1, nf=1700); lz(x-.24, x+.24, .14, .44, 5.86, hs+.2, 'pjc')
    lz(-8.6, 8.6, .02, .44, hs-.34, hs+.22, 'pjc')
    lathe_y0(0, .10, hs+2.7, [(1.42, 0), (1.42, .26), (1.18, .34), (1.08, .16), (0, .16)], 'pjs'); lathe_y0(0, -.08, hs+2.7, [(1.06, 0), (0, .01)], 'hor')
    if not LOIN: [lz(.90*math.sin(a)-.03, .90*math.sin(a)+.03, -.14, -.08, hs+2.7+.90*math.cos(a)-.09, hs+2.7+.90*math.cos(a)+.09, 'nri', 0, 9) for a in np.arange(12)*pi/6]; tube([(0, -.14, hs+2.7), (.44, -.14, hs+3.1)], .045, 'nri', 5, L=9); tube([(0, -.15, hs+2.7), (-.12, -.15, hs+3.52)], .03, 'nri', 5, L=9)
    for s in S2: bande(*sorted((s*14.9, s*22.7)), [(.1, 5.2), (.62, 5.3), (.70, 5.62), (.70, 5.86), (0, 5.9)], 'pjs'); lz(s*18.8-.62, s*18.8+.62, -.68, .3, 5.86, 6.9, 'pjc'); st(1 if s > 0 else 2, s*18.8, -.16, 6.9, 3.5, mir=s, nf=1700); [lz(s*18.8+q-.26, s*18.8+q+.26, .1, .44, 5.86, 9.8, 'pjc') for q in (-1.5, 1.5)]
    ent(-W0, W0, zc, 2.9, -.62, 1.35)
    # l'attique et son grand gable, l'horloge, les statues
    zt = zc+2.9; lz(-W0+.3, W0-.3, -.3, 2, zt, zt+1.5, 'pjc', 0, 5); fronton(-13.4, 13.4, zt+1.4, 5.4, -.45, 1.1); G.add([(-13.4, 3, zt+1.4), (13.4, 3, zt+1.4), (0, 3, zt+6.8)], [np.array([[1, 0, 2]])], 'pj', L=3); [nappe([[(q*13.4, y, zt+1.4), (0, y, zt+6.8+.9)] for y in (-.45, 3)], 'zinc2', vers=(0, 0, 1), L=3) for q in S2]
    lathe_y0(0, -.42, zt+3.3, [(1.62, 0), (1.62, .30), (1.34, .36), (1.24, .16), (0, .16)], 'pjs'); lathe_y0(0, -.60, zt+3.3, [(1.10, 0), (1.0, .10), (0, .22)], 'pjc')
    if not LOIN: [boule(1.28*math.cos(a), -.70, zt+3.3+1.28*math.sin(a), .19, 'pjs', (1.1, .6, 1), 7, 5) for a in np.linspace(0, 2*pi, 19)[:-1]]; [boule(q*(2.3+.75*i), -.55, zt+2.6-.12*i, .30-.03*i, 'pjs', (1.5, .5, 1), 8, 5) for q in S2 for i in range(5)]
    lz(-1.5, 1.5, -1.3, 1.5, zt+6.3, zt+7.8, 'pjc', .06, 3); st(0, 0, -.1, zt+7.8, 5.2, nf=3600)
    for s in S2:
        for x, k in ((12.4, 1), (18.8, 2), (25.4, 0)): z = zt+1.5; lz(s*x-.95, s*x+.95, -1.15, .8, z-.1, z+.8, 'pjc', 0, 5); st(k, s*x, -.2, z+.8, 4.3, mir=s)
        [balus(*sorted((s*a, s*b)), -.4, zt+1.45, 1.2) for a, b in ((13.5, 17.7), (19.9, 24.3))]
def baie_h(c, w, z0, z1, y, nx, Z):   # une haute baie droite : le verre, ses montants et traverses bleu-vert
    lz(c-w, c+w, y, y+.03, z0, z1, 've', 0, 9)
    for k in range(nx+1): x = c-w+2*w*k/nx; lz(x-.06, x+.06, y-.12, y, z0, z1, 'ver', 0, 9)
    for z in Z: lz(c-w, c+w, y-.13, y, z-.06, z+.06, 'ver', 0, 9)
def aile(s):   # une aile : le grand portique dorique et ses hautes baies, « GARE DU NORD » gravé, l'étage des fenêtres derrière sa rangée de statues, la balustrade
    x0, x1 = 27.2, 61.8; z1 = 8.3; bx(*sorted((s*x0, s*x1)), 2.1, 12, 0, 16.6, 'pj', 0, 6); n = 12; p = (x1-x0)/n; zc = 15.0; m = z1+1.75
    nappe([[(s*x, y, z1-.02) for x in ((x0, x1) if s > 0 else (x1, x0))] for y in (-.7, 1.9)], 'pjc', vers=(0, 0, -1), L=5); lz(*sorted((s*x0, s*x1)), -1.35, 2, 0, .16, 'pjc', 0, 5)
    for i in range(n):
        c = s*(x0+(i+.5)*p); w = p/2-.52; mur = [(c-p/2, c-w), (c+w, c+p/2)]; [lz(a, b, 1.35, 2.1, .16, z1, 'pjc', 0, 4) for a, b in mur]; lz(c-w, c+w, 1.35, 2.1, 7.5, z1, 'pjc', 0, 4); baie_h(c, w, .16, 7.5, 1.72, 2, (.2, 2.9, 4.6, 6.1, 7.44)); lz(c-w, c+w, 1.60, 1.72, 2.9, 3.4, 'ver2', 0, 9)
        if not LOIN: [lz(c+q*w/2-w*.36, c+q*w/2+w*.36, 1.58, 1.72, .3, 1.0, 'ver2', 0, 9) for q in S2]
        # l'étage : la fenêtre droite entre les piles
        w2 = p/2-.62; nappe([[(x, 0, z) for x in (c-p/2, c+p/2)] for z in (m+3.55, zc)], 'pj', vers=(0, -1, 0), L=5); [lz(a, b, 0, .6, m, m+3.6, 'pj', 0, 4) for a, b in ((c-p/2, c-w2), (c+w2, c+p/2))]; lz(c-w2, c+w2, 0, .6, m, m+.55, 'pjc', 0, 4); baie_h(c, w2, m+.55, m+3.55, .36, 2, (m+.6, m+2.4, m+3.5)); bande(c-w2-.14, c+w2+.14, [(0, m+3.5), (.14, m+3.54), (.20, m+3.72), (.08, m+3.84), (0, m+3.9)], 'pjs')
    for i in range(n+1):   # les colonnes ; au-dessus, les villes debout devant les piles
        c = s*(x0+i*p+(.56 if i == 0 else -.56 if i == n else 0)); lz(c-.60, c+.60, -1.30, -.02, .16, .62, 'pjc', 0, 5); lathe(c, -.66, .62, [(.56, 0), (.56, .16), (.50, .24), (.47, .3), (.47, 2.6), (.40, 6.5), (.43, 6.56), (.40, 6.66), (.54, 6.94), (.56, 7.0)], 'pjc', F3(18, 10, 6), can=0, L=9); lz(c-.62, c+.62, -1.32, -.02, 7.62, z1, 'pjs', .03, 9)
        if 0 < i < n: lz(c-.46, c+.46, -1.0, .02, m-.1, m+.62, 'pjc', 0, 5); bande(c-.52, c+.52, [(1.0, m+.56), (1.08, m+.62), (1.08, m+.74), (.4, m+.78)], 'pjs'); st((i+(s > 0)) % 3, c, -.48, m+.76, 2.75, mir=1 if i % 2 else -1, nf=1700)
    ent(*sorted((s*x0, s*x1)), z1, 1.75, -.62*1.0, 1.0); lz(*sorted((s*x0, s*x1)), -.62, .1, z1, z1+1.7, 'pjc', 0, 3); ent(*sorted((s*x0, s*x1)), zc, 1.6, 0, .9)
    n = 7; p = (x1-x0)/n
    for i in range(n): a, b = sorted((s*(x0+i*p+.5), s*(x0+(i+1)*p-.5))); balus(a, b, -.1, 16.6, 1.15)
    for i in range(1, n): c = s*(x0+i*p); lz(c-.5, c+.5, -.45, .4, 16.6, 18.0, 'pjc', 0, 5); urne(c, -.05, 18.0, .8)
def pavillon(s):   # le pavillon d'angle : une arche, les pilastres jumelés, le fronton
    c, w = s*70.6, 8.8; zc = 17.4; bx(c-w, c+w, .6, 14, 0, zc+2, 'pj', 0, 6); mur_arc(c-w, c+w, 0, zc, c, 4.0, 9.4, 'pj', .6, 0, L=5); archivolte(c, 4.0, 9.4, 5.6, [(0, 0), (0, .16), (.2, .2), (.24, .28), (.5, .3), (.62, .38), (.66, 0)], 'pjc'); verriere(c, 4.0, 9.4, 5.7, .42, 5, 3); lz(c-4, c+4, -.1, .5, 4.9, 5.7, 'pjc', 0, 5); [porte(c+q*1.9, 1.45, .1, 4.4, .30) for q in S2]; [lz(c+q-.4, c+q+.4, -.05, .5, 0, 4.9, 'pjc', .02, 2) for q in (-3.7, 0, 3.7)]
    for x in (5.1, 7.7): [(lz(c+q*x-.95, c+q*x+.95, -.85, .1, 0, 3.0, 'pjc', 0, 5), pilastre(c+q*x, 1.4, 3.0, zc, 0, .5)) for q in S2]
    ent(c-w, c+w, zc, 2.5, -.5, 1.2); fronton(c-w, c+w, zc+2.5, 3.6, -.4, 1.0); [nappe([[(c+q*w, y, zc+2.5), (c, y, zc+6.9)] for y in (-.4, 13)], 'zinc2', vers=(0, 0, 1), L=3) for q in S2]; lz(c-.9, c+.9, -1.0, .8, zc+6.3, zc+7.5, 'pjc', 0, 5); st(1, c, -.1, zc+7.5, 3.8, mir=s); [urne(c+q*(w-.7), -.2, zc+2.6, 1.3) for q in S2]
    lathe_y0(c, -.38, zc+4.0, [(1.0, 0), (1.0, .14), (.8, .2), (.74, .1), (0, .18)], 'pjs')
def gare_():
    G.objet(N('p_gnC')); centre()
    for s, n in ((-1, 'p_gnG'), (1, 'p_gnD')): G.objet(N(n)); aile(s); pavillon(s)
_pil = pilastre; _lz = lz
def lz(x0, x1, y0, y1, z0, z1, m, b=0, L=5): _lz(x0, x1, y0, y1, z0, z1, m, 0, max(L or 5, 5))
def pilastre(*a, **k):
    global LOIN
    o = LOIN; F0 = sculpt.FIN; sculpt.FIN = min(F0, .6); _pil(*a, **k); sculpt.FIN = F0
    x, w, z0, z1 = a[:4]; y = a[4] if len(a) > 4 else 0; e = a[5] if len(a) > 5 else .24
    if w < 1.3: return
    r = w*.21; zv = z1-.30
    for s in S2:
        xv = x+s*(w/2+.02); lathe_y0(xv, y-e-.02, zv-r*.55, [(r, 0), (r, .20), (r*.86, .26), (r*.78, .18), (r*.60, .18), (r*.52, .27), (r*.30, .27), (r*.2, .36), (0, .38)], 'pjs')
    if LOIN: return
    lz(x-w/2, x+w/2, y-e-.24, y-e, zv-.04, zv+.10, 'pjs'); G_ = [(x+(t-.5)*w*.86, y-e-.13, zv-r*.9-.42*math.sin(pi*t)) for t in np.linspace(0, 1, 9)]; [boule(*q, .13+.05*math.sin(pi*i/8), 'pjs', (1.1, .7, 1), 6, 4) for i, q in enumerate(G_)]; [boule(x+u*w*.17, y-e-.12, zv-.16, .085, 'pjs', (.8, .7, 1.3), 6, 4) for u in (-1, 0, 1)]
def balus(x0, x1, y, z, h):
    lz(x0, x1, y-.18, y+.18, z, z+h*.18, 'pjc', 0, L=9); lz(x0, x1, y-.20, y+.20, z+h*.84, z+h, 'pjc', 0, L=9); n = max(1, round((x1-x0)/F_(.52, 1.2))); [lathe(x0+(i+.5)*(x1-x0)/n, y, z+h*.18, [(.10, 0), (.11, h*.30), (.05, h*.56), (.09, h*.66)], 'pjc', F_(6, 4), L=9) for i in range(n)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; [modele('vil%d' % k, ville(k), .011, 700, 90) for k in range(3)]; modele('vil0g', ville(0), .008, 3000, 200); gare_()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('gareN', sols={}, r_l=.08, clair=.14)

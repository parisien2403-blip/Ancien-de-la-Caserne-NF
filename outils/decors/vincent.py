# L'église Saint-Vincent-de-Paul (Lepère et Hittorff, 1824-1844), vue de la place Franz-Liszt : le grand escalier et ses rampes, le portique ionique, les laves émaillées, les deux tours et leurs horloges, la balustrade aux quatre évangélistes
#   python vincent.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; la place à 0, le sol de l'église à 8
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/hauteville.py').read().split("\ndef tours_(")[0]); exec("def lathe_y0("+open(ICI+'/hauteville.py').read().split("\ndef lathe_y0(")[1].split("\ndef eglise(")[0]); _i = open(ICI+'/hauteville.py').read(); exec(_i[_i.index("def ionique("):_i.index("\ndef tours_(")].replace(".085*abs", ".15*abs"))
import statues; from statues import modele
for n, c, k in (('pec', '#e6d2a4', dict(tex='taille', ech=1.4)), ('ps', '#ecdab2', dict(tex='taille', ech=1.4)), ('pjn', '#8d7a58', dict(tex='taille', ech=1.5)), ('marf', '#a59d8a', dict(tex='taille', ech=1.5)), ('pj', '#e4cfa0', dict(tex='assise', ech=2.6)), ('pjc', '#ead8ae', dict(tex='taille', ech=1.5)), ('pjs', '#efdfb8', dict(tex='taille', ech=1.5)), ('pjf', '#c9ad7c', dict(tex='taille', ech=1.5)), ('mar', '#d8ccb4', dict(tex='taille', ech=1.5)), ('lave', '#ffffff', dict(tex='vincent', ech=1.)), ('brz', '#4a3b2a', {}), ('brz2', '#6b5334', {}), ('blan', '#ece8dc', {}), ('nri', '#17171a', {}), ('lant', '#e9e6d6', {}), ('fnt', '#1f2a26', {}), ('jal', '#5d574c', {}), ('grv', '#8d877a', dict(tex='dalle', ech=3.)), ('herb', '#5d7a3c', {}), ('herb2', '#48632f', {})): mat(n, c, **k)
W, ZP, YB_ = 18.6, 8., 1.8; HC = 13.4; XC_ = [-12.5, -7.5, -2.5, 2.5, 7.5, 12.5]
def tr(coins, prof, m='pjc', L=2.6): tour(coins, prof, m, L)
def rect(a, b, c, d): return [(a, c), (b, c), (b, d), (a, d)]
def panneau_lave(x0, x1, z0, z1, y, px, py, w, h):   # un pan de la planche peinte, dans son cadre de pierre
    u = lambda a: (px+a*w)/2048; v = lambda b: 1-(py+h*(1-b))/2048; nappe([[(x, y, z) for x in (x0, x1)] for z in (z0, z1)], 'lave', uv=[[(u(a), v(b)) for a in (.004, .996)] for b in (.006, .994)], vers=(0, -1, 0), L=9); profil([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(0, -y), (0, -y+.05), (-.09, -y+.05), (-.09, -y)], 'pjc', L=9)
def ion(x, y, r=.94, n=20): ionique(x, y, ZP, HC, r, F3(n, 14, 8))
def denticules(x0, x1, y, z, h=.26, p=.62, m='pjs'): n = max(1, round((x1-x0)/p)); LOIN or [lz(x0+(i+.22)*(x1-x0)/n, x0+(i+.78)*(x1-x0)/n, y-.26, y, z, z+h, m, .02, L=9) for i in range(n)]
def pilastre(x, w, z0, z1, y=0, e=.24):   # un pilastre plat, cannelé, sa base, son chapiteau
    lz(x-w/2, x+w/2, y-e, y+.02, z0, z1, 'pjc', .03, L=2.); LOIN or [lz(x-w/2+(k+.5)*w/5-.035, x-w/2+(k+.5)*w/5+.035, y-e-.035, y-e, z0+.8, z1-.9, 'pjs', .015, L=3) for k in range(5)]
    bande(x-w/2-.08, x+w/2+.08, [(e-y, z0), (e+.10-y, z0+.03), (e+.10-y, z0+.34), (e+.03-y, z0+.46), (e+.06-y, z0+.56), (e-y, z0+.66)], 'pjc'); bande(x-w/2-.10, x+w/2+.10, [(e-y, z1-.78), (e+.05-y, z1-.72), (e+.02-y, z1-.58), (e+.02-y, z1-.40), (e+.10-y, z1-.22), (e+.14-y, z1-.18), (e+.14-y, z1), (e-y, z1)], 'pjs')
    LOIN or [boule(x+s*(w/2-.04), y-e-.05, z1-.42, .13, 'pjs', nu=F3(10, 7, 5), nv=F3(7, 5, 4)) for s in S2]
def niche(x, y, z, nom, f):   # la niche, son fronton, son saint de pierre
    w, h = .95, 3.7; lz(x-w, x+w, y-.02, y+.02, z, z+h, 'nri', 0, L=9); A = np.linspace(0, pi, F3(13, 9, 5)); nappe([[(x+w*math.cos(a), y-.03-.55*math.sin(a)*0, zz) for a in A] for zz in (z, z+h)], 'pjf', vers=(0, -1, 0), L=2)
    [pilastre(x+s*(w+.30), .46, z-.15, z+h+.1, y, .16) for s in S2]; lz(x-w-.75, x+w+.75, y-.42, y+.02, z-.45, z-.12, 'pjc', .04, L=9); [console(x+s*(w+.25), z-.45, .55, .34, .3) if False else lz(x+s*(w+.25)-.16, x+s*(w+.25)+.16, y-.34, y, z-.95, z-.45, 'pjs', .05, L=9) for s in S2]
    bande(x-w-.62, x+w+.62, [(.16-y, z+h+.1), (.26-y, z+h+.16), (.24-y, z+h+.55), (.42-y, z+h+.68), (.46-y, z+h+.86), (0-y, z+h+.92)], 'pjs'); z1 = z+h+.9; G.add([(x-w-.6, y-.18, z1), (x+w+.6, y-.18, z1), (x, y-.18, z1+.78)], [np.array([[0, 1, 2]])], 'pjf', L=9)
    for s in S2: nappe([[(x+s*(1-t)*(w+.72), y+dy, z1+t*.86+dz) for t in (0, 1)] for dy, dz in ((-.18, -.06), (-.44, .02), (-.46, .14), (0, .20))], 'pjc', vers=(0, -1, .3), L=9)
    lathe(x, y-.36, z, [(.44, 0), (.44, .16), (.36, .22), (0, .22)], 'pjs', F3(16, 10, 6), L=9); statue(nom, ((-.75, -.55, -.02), (.75, .45, 2.3)), .030, 2600, f, 'pjs', 500, x, y-.40, z+.22, 2.9/1.75)
def tour_h(s):   # une tour : l'étage de l'horloge, le beffroi à deux baies jumelles, le garde-corps ajouré
    X = s*13.9; w = 3.72; ya = YB_-.12; yb = ya+2*w; z0 = 31.6; FACES = ((0, (X, ya)), (pi/2, (X+w, (ya+yb)/2)), (-pi/2, (X-w, (ya+yb)/2)), (pi, (X, yb)))
    bx(X-w, X+w, ya, yb, z0-.6, z0+6.6, 'pj', .02, 2.6); tr(rect(X-w, X+w, ya, yb), [(.12, z0-.1), (.20, z0+.05), (.20, z0+.62), (.05, z0+.78), (0, z0+.80)])
    for i, (rz, o) in enumerate(FACES):
        with G.at(*o, 0, rz=rz):
            for q in S2: lz(*sorted((q*w, q*(w-.9))), -.12, .02, z0+.8, z0+5.7, 'pjc', .02, L=2)
            profil([(-2.5, z0+1.2), (2.5, z0+1.2), (2.5, z0+5.5), (-2.5, z0+5.5)], [(0, 0), (.04, .07), (.12, .08), (.18, .02), (.18, 0)], 'pjc', L=3)
            if i == 3: continue
            cz = z0+3.35; lathe_y0(0, -.02, cz, [(1.78, 0), (1.80, .14), (1.66, .22), (1.52, .16), (1.44, .06), (0, .05)], 'pjs'); lathe_y0(0, -.05, cz, [(1.40, 0), (1.40, .04), (0, .04)], 'blan'); LOIN or tube([(.90*math.cos(a), -.10, cz+.90*math.sin(a)) for a in np.linspace(0, 2*pi, 33)], .016, 'nri', 4, L=9)
            for k in range(12):   # les heures en chiffres romains (des bâtons), les minutes
                a = k*pi/6; nb = (2, 1, 2, 3, 3, 1, 2, 3, 4, 2, 1, 2)[k]; c_, s_ = math.cos(a), math.sin(a)
                for q in range(nb if not LOIN else 1): e = (q-(nb-1)/2)*.085; G.add([(c_*(e+u*.022)+s_*r, -.105, cz-s_*(e+u*.022)+c_*r) for r, u in ((.99, -1), (.99, 1), (1.26, 1), (1.26, -1))], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'nri', L=9)
            for a, l, e in ((-.95, .74, .055), (.42, 1.12, .038)): G.add([(math.sin(a)*r+math.cos(a)*u*e, -.125, cz+math.cos(a)*r-math.sin(a)*u*e) for r, u in ((-.2, -.7), (-.2, .7), (l*.8, 1), (l, 0), (l*.8, -1))], [np.arange(5)[None], np.arange(5)[::-1][None]], 'nri', L=9)
            boule(0, -.13, cz, .07, 'nri', (1, .5, 1), 9, 6)
    tr(rect(X-w, X+w, ya, yb), [(0, z0+5.6), (.14, z0+5.72), (.14, z0+6.0), (.34, z0+6.16), (.40, z0+6.42), (.44, z0+6.5), (.30, z0+6.66), (-.5, z0+6.74)])
    w2 = 3.05; yc = (ya+yb)/2; zb = z0+6.7; zh = zb+9.9; bx(X-w2+.55, X+w2-.55, yc-w2+.55, yc+w2-.55, zb, zh, 'nri', 0, 5); tr(rect(X-w2, X+w2, yc-w2, yc+w2), [(.22, zb-.02), (.22, zb+.62), (.06, zb+.80), (0, zb+.82)])
    for i, (rz, o) in enumerate(((0, (X, yc-w2)), (pi/2, (X+w2, yc)), (-pi/2, (X-w2, yc)), (pi, (X, yc+w2)))):
        with G.at(*o, 0, rz=rz):
            b0, b1 = zb+1.9, zh-1.0; lz(-w2, w2, 0, .5, zb, b0, 'pj', .02, L=2.6); lz(-w2, w2, 0, .5, b1, zh, 'pj', .02, L=2.6); [lz(*sorted((q*w2, q*1.86)), 0, .5, b0, b1, 'pj', .02, L=2.6) for q in S2]; lz(-.34, .34, -.02, .5, b0, b1, 'pjc', .02, L=2)
            for q in S2:
                pilastre(q*(w2-.42), .80, zb+.8, zh-.05, 0, .16); cx = q*1.10; bande(cx-.92, cx+.92, [(0, b0-.26), (.14, b0-.2), (.16, b0-.06), (0, b0)], 'pjs'); profil([(cx-.76, b0), (cx+.76, b0), (cx+.76, b1), (cx-.76, b1)], [(0, -.30), (0, .02), (-.07, .06), (-.13, .04), (-.13, 0)], 'pjc', L=3)
                n = F3(20, 10, 0); [lz(cx-.76, cx+.76, .20, .40, z, z+.05, 'jal', 0, L=9) for z in np.linspace(b0+.05, b1-.2, n)] if n else lz(cx-.76, cx+.76, .28, .32, b0, b1, 'jal', 0, L=9); LOIN or [lz(cx+u-.025, cx+u+.025, .14, .20, b0, b1, 'jal', 0, L=9) for u in (-.38, 0, .38)]
            LOIN or [boule(u, -.05, zh-.40, .13, 'pjs', (1, .5, 1), 9, 6) for u in np.linspace(-1.5, 1.5, 5)]
    tr(rect(X-w2, X+w2, yc-w2, yc+w2), [(.16, zh-.1), (.18, zh+.20), (.30, zh+.28), (.30, zh+.58), (.72, zh+.72), (.78, zh+1.02), (.92, zh+1.2), (.92, zh+1.28), (-.4, zh+1.45)])
    for rz, o in ((0, (X, yc-w2-.18)), (pi/2, (X+w2+.18, yc)), (-pi/2, (X-w2-.18, yc)), (pi, (X, yc+w2+.18))):
        with G.at(*o, 0, rz=rz):
            denticules(-w2-.1, w2+.1, -.10, zh+.32, .24, .46); z = zh+1.4; lz(-w2, w2, -.10, .10, z, z+.18, 'pjc', .02, L=3); lz(-w2, w2, -.12, .12, z+1.12, z+1.32, 'pjc', .03, L=3)
            [lz(u-.22, u+.22, -.14, .14, z, z+1.40, 'pjc', .03, L=9) for u in (-w2-.0, 0, w2)]
            if LOIN: lz(-w2, w2, -.03, .03, z+.18, z+1.12, 'pjf', 0, L=9); continue
            for q in S2:   # la balustrade ajourée : les croisillons et leurs rosaces
                for k in range(3): c = q*(.52+.84*k); [tube([(c-.38, 0, z+.65-d*.42), (c+.38, 0, z+.65+d*.42)], .055, 'pjc', 5, L=9) for d in S2]; boule(c, -.02, z+.65, .13, 'pjs', (1, .7, 1), 8, 5); lz(c+.38, c+.46, -.06, .06, z+.18, z+1.12, 'pjc', .01, L=9)
    bx(X-w2-.4, X+w2+.4, yc-w2-.4, yc+w2+.4, zh+1.2, zh+1.42, 'zinc2', .02, 6)
def reverbere_(x, y, z):   # le candélabre de fonte et sa lanterne carrée, sur son dé
    lathe(x, y, z, [(.30, 0), (.30, .10), (.20, .22), (.24, .40), (.12, .62), (.10, .9), (.15, 1.0), (.075, 1.15), (.06, 2.7), (.12, 2.8), (.05, 2.92), (.05, 3.0)], 'fnt', F3(14, 9, 6), L=9); z += 3.0
    for a, b, r in ((0, .62, None),): G.add([(x+sx*(.16 if k == 0 else .27), y+sy*(.16 if k == 0 else .27), z+(.05 if k == 0 else .62)) for k in (0, 1) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'lant', L=9); [tube([(x+sx*.165, y+sy*.165, z+.05), (x+sx*.28, y+sy*.28, z+.62)], .018, 'fnt', 4, L=9) for sx in S2 for sy in S2]
    lathe(x, y, z+.62, [(.42, 0), (.40, .05), (.22, .26), (.14, .28), (.14, .38), (.06, .46), (.03, .62), (0, .64)], 'fnt', 4 if LOIN else 8, L=9); lz(x-.18, x+.18, y-.18, y+.18, z, z+.06, 'fnt', .01, L=9)
VOL = [(-26.6, 0., 13, .32, 13.4), (-20.0, 2.6, 14, .32, 11.6), (-13.0, 5.4, 13, .32, 10.4)]   # les trois volées : début, niveau, marches, giron, demi-largeur
def escalier():
    for y0, z0, n, g, l in VOL:
        h = .2
        if LOIN: m = n; [(nappe([[(x, y0+i*g, z0+(i+d)*h) for x in (-l, l)] for d in (0, 1)], 'marf', vers=(0, -1, 0), L=9), nappe([[(x, y0+(i+q)*g, z0+(i+1)*h) for x in (-l, l)] for q in (0, 1)], 'mar', vers=(0, 0, 1), L=9)) for i in range(m)]
        else: [nappe([[(x, y0+i*g+dy, z0+i*h+dz) for x in np.linspace(-l, l, 6)] for dy, dz in ((0, 0), (0, h-.05))], 'marf', vers=(0, -1, 0), L=9) for i in range(n)]; [nappe([[(x, y0+i*g+dy, z0+i*h+dz) for x in np.linspace(-l, l, 6)] for dy, dz in ((0, h-.05), (-.035, h-.04), (-.04, h-.012), (-.02, h), (g, h))], 'mar', vers=(0, -1, 1), L=9) for i in range(n)]
    for (y0, z0, n, g, l), y1 in zip(VOL, (-20.0, -13.0, YB_-10.2)): nappe([[(x, y, z0+n*.2) for x in np.linspace(-l-(2 if y1 < -5 else 6), l+(2 if y1 < -5 else 6), 5)] for y in (y0+n*g, y1)], 'grv', vers=(0, 0, 1), L=2)
    for s in S2:   # les rampes de pierre, volée par volée, leurs dés et leurs lanternes ; les murs des terrasses
        for i, (y0, z0, n, g, l) in enumerate(VOL):
            ye, z1 = y0+n*g, z0+n*.2; a, b = sorted((s*l, s*(l+1.0)))
            P = [(y0-.3, 0), (y0-.3, z0+1.0), (y0, z0+1.05), (ye, z1+1.05), (VOL[i+1][0]-.3 if i < 2 else ye+1.0, z1+1.05), (VOL[i+1][0]-.3 if i < 2 else ye+1.0, 0)]
            for x, d in ((a, 1), (b, -1)): G.add([(x, y, z) for y, z in P], [np.arange(6)[None] if d < 0 else np.arange(6)[::-1][None]], 'pj', L=2.6)
            nappe([[(x, y, z) for x in (a, b)] for y, z in P[:5]], 'pjc', vers=(0, -1, 1), L=2); nappe([[(x, y, z+.0) for x, z in ((a-.10, z+.0), (a-.10, z+.24), (b+.10, z+.24), (b+.10, z+.0))] for y, z in P[1:5]], 'pjs', vers=(0, 0, 1), L=2)
            c = s*(l+.5); yy = y0-.55; bx(c-.78, c+.78, yy-.78, yy+.78, 0 if i == 0 else z0-1.4, z0+1.75, 'pj', .04, 3); tour(rect(c-.78, c+.78, yy-.78, yy+.78), [(0, z0+1.6), (.10, z0+1.66), (.14, z0+1.84), (0, z0+1.98), (-.7, z0+2.0)], 'pjc', 9); reverbere_(c, yy, z0+1.96)
        for y0, y1, x0, z, zt in ((-20.0, -12.7, 14.6, 5.4, 5.4), (-12.7, YB_, 12.6, 8., 8.)):   # deux terrasses plantées, leur balustrade
            a, b = sorted((s*x0, s*(W+4.4))); bx(a, b, y0+.3, 14 if zt == 8. else y1+.4, 0, z, 'pj', .03, 3); tour(rect(a, b, y0+.3, 20), [(0, z-.55), (.12, z-.48), (.20, z-.28), (.20, z-.04), (0, z)], 'pjc', 4); nappe([[(x, y, z+.02) for x in np.linspace(a, b, 4)] for y in (y0+1.0, y1+.4 if zt < 8 else 14)], 'herb' if zt < 8 else 'grv', vers=(0, 0, 1), L=3)
            with G.at(0, y0+.62, 0): nb = 3; q = (b-a)/nb; [balus(a+k*q+.5, a+(k+1)*q-.5, 0, z, 1.05) for k in range(nb)]; [lz(a+k*q-.42*(k > 0), a+k*q+.42+.0*(k < nb), -.26, .26, z, z+1.16, 'pjc', .03, L=9) if k < nb else lz(b-.45, b, -.26, .26, z, z+1.16, 'pjc', .03, L=9) for k in range(nb+1)]
            if zt < 8 and not LOIN: [boule(x+R_.normal()*.1, y0+1.7+R_.random()*.5, z+.25, .38+.12*R_.random(), ('herb2', 'herb')[int(R_.integers(2))], (1.2, 1, .9), 8, 6) for x in np.arange(a+.6, b-.4, .55)]
    bx(-14.6, 14.6, YB_-10.3, 14, 0, ZP-.03, 'pj', .02, 6)
def portique():
    y1, y2 = -7.2, -2.7; [ion(x, y1) for x in XC_]; [ion(x, y2, .94, 14) for x in XC_ if abs(x) > 3]; z = ZP+HC
    # le mur du fond : les pilastres, la porte de bronze, la Trinité, les six laves
    with G.at(0, YB_, 0):
        lz(-13.6, 13.6, 0, .3, ZP, z, 'pjf', 0, L=3); [pilastre(s*x, 1.5, ZP, z-.1, 0, .22) for s in S2 for x in (7.5, 12.6)]; bande(-13.6, 13.6, [(0, z-1.0), (.18, z-.9), (.2, z-.5), (.42, z-.3), (.45, z-.02), (0, z)], 'pjs')
        w, h = 1.75, 6.9; lz(-w, w, -.02, .04, ZP, ZP+h, 'brz', 0, L=9); profil([(w, ZP), (w, ZP+h), (-w, ZP+h), (-w, ZP)], [(0, 0), (0, .30), (.14, .42), (.42, .38), (.56, .50), (.78, .46), (.78, 0)], 'pjc', ferme=False, L=9)
        for k in S2:   # les vantaux : saint Vincent au milieu, les apôtres dans leurs caissons, le rinceau ajouré
            for q in range(3):
                zz = ZP+.35+q*1.55; profil([(k*w/2-.66, zz), (k*w/2+.66, zz), (k*w/2+.66, zz+1.36), (k*w/2-.66, zz+1.36)], [(0, .02), (0, .10), (.05, .12), (.10, .05)], 'brz2', L=9); LOIN or [statue('ap%d' % j, ((-.75, -.55, -.02), (.75, .45, 2.3)), .034, 900, saint(j % 2), 'brz2', 260, k*w/2+(j*2-1)*.30, -.07, zz+.10, .66, ec=.45) for j in range(2)]
            LOIN or [(lathe_y0(k*w/2+(a-.5)*.62, -.06, ZP+5.5+b*.62, [(.27, 0), (.27, .05), (.21, .05), (.21, 0)], 'brz2'), boule(k*w/2+(a-.5)*.62, -.08, ZP+5.5+b*.62, .07, 'brz2', nu=7, nv=5)) for a in range(2) for b in range(2)]
        lz(-.07, .07, -.14, 0, ZP, ZP+h, 'brz2', .02, L=9); LOIN or statue('fr0', ((-.75, -.55, -.02), (.75, .45, 2.3)), .030, 2600, saint(0), 'brz2', 500, 0, -.22, ZP+3.4, 1.15)
        zf = ZP+h+.40; lz(-2.75, 2.75, -.30, 0, zf, zf+.9, 'pjc', .03, L=9); LOIN or [(lathe_y0(u, -.30, zf+.45, [(.30, 0), (.31, .06), (.24, .08), (.20, .03), (0, .03)], 'pjs'), boule(u, -.36, zf+.45, .10, 'pjs', nu=8, nv=5)) for u in np.linspace(-2.2, 2.2, 7)]
        bande(-3.0, 3.0, [(.30, zf+.9), (.46, zf+1.02), (.52, zf+1.2), (.62, zf+1.28), (0, zf+1.4)], 'pjs'); [lz(s*2.45-.22, s*2.45+.22, -.44, 0, zf-.85, zf+.02, 'pjs', .06, L=9) for s in S2]
        panneau_lave(-2.15, 2.15, zf+1.87, zf+1.87+3.28, -.04, 0, 1560, 560, 488)
        for s in S2:
            for q in range(3):   # à gauche : l'Adoration, le Baptême, la Cène ; à droite : l'histoire d'Adam et d'Ève
                i = q if s < 0 else (4, 3, 5)[q]; panneau_lave(s*4.85-1.75, s*4.85+1.75, ZP+11.7-(q+1)*3.25, ZP+11.7-q*3.25-.25, -.04, 560+496*(i % 3), 1560+244*(i//3), 496, 244) if False else panneau_lave(s*4.85-1.78, s*4.85+1.78, ZP+11.9-(q+1)*2.35, ZP+11.9-(q+1)*2.35+1.75+.0, -.04, 560+496*(i % 3), 1560+244*(i//3), 496, 244)
            bande(s*4.85-1.9, s*4.85+1.9, [(0, ZP+4.3), (.12, ZP+4.36), (.14, ZP+4.55), (0, ZP+4.62)], 'pjs'); profil([(s*4.85-1.6, ZP+.8), (s*4.85+1.6, ZP+.8), (s*4.85+1.6, ZP+4.0), (s*4.85-1.6, ZP+4.0)], [(0, 0), (.04, .06), (.12, .07), (.18, 0)], 'pjc', L=3)
            cx = s*10.05; lz(cx-1.1, cx+1.1, -.02, .04, ZP, ZP+4.7, 'brz', 0, L=9); profil([(cx+1.1, ZP), (cx+1.1, ZP+4.7), (cx-1.1, ZP+4.7), (cx-1.1, ZP)], [(0, 0), (0, .2), (.10, .28), (.32, .24), (.42, .34), (.42, 0)], 'pjc', ferme=False, L=9); bande(cx-1.7, cx+1.7, [(.1, ZP+5.1), (.42, ZP+5.3), (.46, ZP+5.5), (0, ZP+5.6)], 'pjs'); [profil([(cx+k*.55-.40, ZP+.3+q*1.1), (cx+k*.55+.40, ZP+.3+q*1.1), (cx+k*.55+.40, ZP+1.2+q*1.1), (cx+k*.55-.40, ZP+1.2+q*1.1)], [(0, .02), (0, .08), (.05, .09), (.08, .03)], 'brz2', L=9) for k in S2 for q in range(4)]
    # le plafond : les poutres, les caissons à deux ressauts et leurs roses
    for x in XC_: lz(x-.62, x+.62, y1-.8, YB_+.4, z-.02, z+.85, 'pjc', .03, L=3); LOIN or [lz(x-.40, x+.40, a, b, z-.06, z-.02, 'pjs', .02, L=9) for a, b in ((y1+1.3, y2-1.3), (y2+1.3, YB_-.5))]
    for y in (y1, y2, YB_): lz(-13.1, 13.1, y-.62, y+.62, z-.02, z+.85, 'pjc', .03, L=3)
    zc = z+1.35; nappe([[(x, y, zc) for x in (-13, 13)] for y in (y1, YB_+.4)], 'pjf', vers=(0, 0, -1), L=4)
    if not LOIN:
        for a, b in zip(XC_, XC_[1:]):
            for c, d_ in ((y1+.62, y2-.62), (y2+.62, YB_-.62)):
                nx, ny = 3, 2; X, Y = np.linspace(a+.62, b-.62, nx+1), np.linspace(c, d_, ny+1)
                for i in range(nx):
                    for j in range(ny):
                        p = [(X[i], Y[j]), (X[i+1], Y[j]), (X[i+1], Y[j+1]), (X[i], Y[j+1])]; k = len(p)
                        for (e0, h0), (e1, h1) in zip(((0, z+.62), (.10, z+.62), (.10, z+.86), (.22, z+.86), (.24, z+1.1)), ((.10, z+.62), (.10, z+.86), (.22, z+.86), (.24, z+1.1), (.60, z+1.1))):
                            f = lambda e, h_: [(X[i]+e, Y[j]+e, h_), (X[i+1]-e, Y[j]+e, h_), (X[i+1]-e, Y[j+1]-e, h_), (X[i]+e, Y[j+1]-e, h_)]; A_, B_ = f(e0, h0), f(min(e1, (X[i+1]-X[i])/2-.01, (Y[j+1]-Y[j])/2-.01), h1); G.add(A_+B_, [np.array([[q, 4+q, 4+(q+1) % 4, (q+1) % 4] for q in range(4)])], 'pjs' if h0 == h1 else 'pjc', L=9)
                        boule((X[i]+X[i+1])/2, (Y[j]+Y[j+1])/2, z+1.06, .17, 'pjs', (1, 1, .5), 9, 5)
    # l'entablement et le fronton
    f = y1-.80; tr(rect(-13.35, 13.35, f, YB_+.4), [(-.9, z), (0, z), (0, z+.42), (.06, z+.45), (.06, z+.86), (.18, z+.96), (.02, z+1.02), (.02, z+1.85), (.16, z+1.95), (.20, z+2.12), (.22, z+2.42), (.80, z+2.52), (.86, z+2.78), (1.02, z+2.96), (1.02, z+3.02), (-1., z+3.12)]); denticules(-13.4, 13.4, f-.18, z+2.14)
    for s in S2:
        with G.at(s*13.35, (f+YB_)/2, 0, rz=s*pi/2): denticules((f-YB_)/2, (YB_-f)/2, -.18, z+2.14)
    zf = z+3.05; H_ = 4.7; l = 13.35; G.add([(-l, f+.30, zf), (l, f+.30, zf), (0, f+.30, zf+H_-.1)], [np.array([[0, 1, 2]])], 'pjn', L=9)
    for s in S2:
        nappe([[(s*(l+1.05)*(1-t), y, zf+t*(H_+.35)+d) for t in np.linspace(0, 1, 5)] for y, d in ((f+.30, -.42), (f, -.40), (f-.16, -.16), (f-.24, -.10), (f-.80, -.06), (f-.86, .20), (f-1.02, .38), (f-1.02, .46), (YB_+.4, .50))], 'pjc', vers=(0, -1, .3), L=9)
        nappe([[(s*(l+1.05)*(1-t), y, zf+t*(H_+.35)+.52) for t in np.linspace(0, 1, 5)] for y in (f-1.02, YB_+.4)], 'zinc2', vers=(s*.3, 0, 1), L=9)
        if not LOIN:
            for i in range(24): t = (i+.5)/24; x = s*(l+.4)*(1-t); zz = zf+t*(H_+.35)*(l+.4)/(l+1.05)+.36*(1-t)*0; lz(x-.14, x+.14, f-.42, f-.2, zz-.12, zz+.10, 'pjs', .02, L=9)
            for i in range(30): t = (i+.5)/30; x = s*(l+1.0)*(1-t); zz = zf+t*(H_+.35)+.86; G.add([(x-.16, f-1.0, zz-.02), (x+.16, f-1.0, zz-.02), (x+.13, f-1.0, zz+.22), (x, f-1.0, zz+.36), (x-.13, f-1.0, zz+.22)], [np.arange(5)[None], np.arange(5)[::-1][None]], 'zinc2', L=9)
    zz = zf+H_+.85; lz(-.42, .42, f-.95, f-.35, zz-.3, zz+.18, 'pjc', .04, L=9); tube([(0, f-.65, zz+.1), (0, f-.65, zz+1.55)], .13, 'pjs', 8, L=9); tube([(-.56, f-.65, zz+1.0), (.56, f-.65, zz+1.0)], .13, 'pjs', 8, L=9); [boule(x, f-.65, z_, .20, 'pjs', (1, .7, 1), 8, 6) for x, z_ in ((-.6, zz+1.0), (.6, zz+1.0), (0, zz+1.6))]
    # la glorification de saint Vincent de Paul (Leboeuf-Nanteuil) : le saint debout, la Foi et la Charité, les missionnaires, les sœurs, les pauvres, les enfants
    B_ = ((-.75, -.55, -.02), (.75, .45, 2.3)); y = f-.02; pt = lambda n, g_, x, h, rz=0, mir=1, nf=1700: statue(n, B_, .034, nf, g_, 'pjs', 420, x, y, zf+.14, h/1.75, rz, mir, ec=.75)
    lz(-1.0, 1.0, f-.55, f+.3, zf, zf+.30, 'pjc', .03, L=9); statue('fr0', B_, .030, 2600, saint(0), 'pjs', 500, 0, y-.10, zf+.28, 3.35/1.75, ec=.8)
    for s in S2:
        for i, (x, h) in enumerate(((1.75, 2.75), (2.95, 2.50), (4.1, 2.10), (5.2, 1.80))): pt('ap%d' % (i % 2), saint(i % 2), s*x, h, s*(-.35-.1*i), s)
        for x, h, n in ((3.55, 1.5, 'gen_'), (4.7, 1.35, 'gen_'), (6.35, 1.75, 'gen_'), (7.5, 1.35, 'gen_'), (8.45, .95, 'gen_')): relief(n, s*x, y-.15, zf+.10, h, -s*1.25)
        with G.at(s*9.7, y+.02, zf+.10): [boule(s*(.1+.32*k), 0, .34-.06*k, .34-.05*k, 'pjs', (1.5, .7, .8), 12, 8) for k in range(4)]; boule(-s*.45, -.05, .52, .19, 'pjs', nu=9, nv=7)
def relief(n, x, y, z, h, rz): V_, T_ = statues.MOD[n]; k = h/V_[:, 2].max(); G.at(x, y, z, rz=rz).__enter__(); G.add(V_*k, [T_], 'pjs', L=99, ang=62); G.st.pop()
def corps_e():
    """le grand mur : deux ordres de pilastres, les cordons, les niches ; l'attique et sa balustrade entre les tours ; la nef derrière"""
    z1, z2, z3 = ZP+12.8, ZP+14.2, ZP+22.; bx(-W, W, YB_+.02, 34., 0, 31.0, 'pj', .02, 3); [bx(*sorted((s*14.0, s*W)), YB_-.02, YB_+.1, ZP, 31., 'pj', .01, 2.6) for s in S2]
    with G.at(0, YB_, 0):
        for s in S2:
            [pilastre(s*x, 1.15, ZP+.9, z1, 0, .26) for x in (W-.62, 13.5)]; [pilastre(s*x, 1.05, z2, z3, 0, .22) for x in (W-.62, 10.2)]; niche(s*15.75, 0, z2+1.5, 'ap%d' % (s > 0), saint(int(s > 0)))
            [profil([(s*16.2-1.0, a), (s*16.2+1.0, a), (s*16.2+1.0, b), (s*16.2-1.0, b)], [(0, 0), (.04, .06), (.12, .07), (.18, 0)], 'pjc', L=3) for a, b in ((ZP+2.2, ZP+6.0), (ZP+6.8, ZP+11.2))]
    C = rect(-W, W, YB_, 34.); tr(C, [(.30, ZP), (.30, ZP+.7), (.12, ZP+.9), (0, ZP+.92)]); tr(C, [(0, z1-.1), (.28, z1), (.30, z1+.42), (.42, z1+.52), (.36, z1+.60), (.36, z1+.92), (.70, z1+1.06), (.78, z1+1.28), (0, z1+1.42)])
    tr(C, [(0, z3-.1), (.26, z3), (.28, z3+.46), (.40, z3+.56), (.34, z3+.64), (.34, z3+1.0), (1.0, z3+1.16), (1.08, z3+1.46), (1.24, z3+1.64), (1.24, z3+1.72), (-.6, z3+1.9)]); [lz(x-.13, x+.13, YB_-.92, YB_-.30, z3+.86, z3+1.14, 'pjs', .02, L=9) for x in (np.arange(-W+.2, W, .74) if not LOIN else ())]
    for s in S2:   # les côtés : les pilastres, les fenêtres des bas-côtés
        with G.at(s*W, 17.9, 0, rz=s*pi/2): [(pilastre(x, 1.0, ZP+.9, z1, 0, .24), pilastre(x, 1.0, z2, z3, 0, .2)) for x in np.linspace(-15.4, 15.4, 7)]; [(lz(x-1.0, x+1.0, -.03, 0, ZP+4., ZP+9.6, 'nri', 0, L=9), profil([(x-1.0, ZP+4.), (x+1.0, ZP+4.), (x+1.0, ZP+9.6), (x-1.0, ZP+9.6)], [(0, .02), (0, .14), (-.14, .16), (-.20, 0)], 'pjc', L=9)) for x in np.linspace(-12.8, 12.8, 6)]
    zt = z3+1.8; YT_ = YB_+.5
    with G.at(0, YT_, 0):
        for i, x in enumerate((-6.45, -2.15, 2.15, 6.45)): lz(x-.72, x+.72, -.62, .82, zt-.1, zt+1.75, 'pjc', .05, L=3); bande(x-.80, x+.80, [(.62, zt+1.5), (.74, zt+1.56), (.76, zt+1.74), (.62, zt+1.82)], 'pjs'); statue('ev%d' % (i % 2), ((-.75, -.55, -.02), (.75, .45, 2.3)), .026, 3600, saint(i % 2), 'pjs', 800, x, .08, zt+1.8, 3.2/1.75, rz=(.25, .1, -.1, -.25)[i], mir=1 if i < 2 else -1)
        [balus(a, b, 0, zt, 1.45) for a, b in ((-10.2, -7.17), (-5.73, -2.87), (-1.43, 1.43), (2.87, 5.73), (7.17, 10.2))]
        LOIN or [boule(x-.55, -.30, zt+2.05, .30, 'pjs', (1.2, .8, .9), 12, 8) for x in (-6.45, 2.15)]
    nappe([[(x, y, zt-.02) for x in (-W, W)] for y in (YB_, 34.)], 'zinc2', vers=(0, 0, 1), L=9)
    [nappe([[(s*10.*(1-t), y, zt+.6+5.6*t) for t in (0, 1)] for y in (9.4, 34.)], 'zinc2', vers=(s*.4, 0, 1), L=9) for s in S2]; G.add([(-10, 9.4, zt), (10, 9.4, zt), (10, 9.4, zt+.6), (0, 9.4, zt+6.2), (-10, 9.4, zt+.6)], [np.arange(5)[None]], 'pj', L=3)
def vincent():
    G.objet(N('p_svC')); corps_e(); [tour_h(s) for s in S2]; G.objet(N('p_svP')); portique(); G.objet(N('p_svE')); escalier()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; modele('gen_', statues.genoux, .010, 1300, 320); vincent()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('vincent', sols={'p_svC': None, 'p_svP': None}, r_l=.06, clair=.12)

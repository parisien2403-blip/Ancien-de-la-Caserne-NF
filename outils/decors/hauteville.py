# La rue des Messageries et la rue d'Hauteville : l'église Saint-Vincent-de-Paul (Hittorff, 1844), l'angle « Garde républicaine », les avancées de pierre, l'immeuble courbe à persiennes, la boîte aux lettres, les panneaux, l'étal du primeur
#   python hauteville.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cours.py').read().split('\ndef cours(')[0])
def _lire(f, a, b): t = open(ICI+'/'+f).read(); i = t.index('\ndef '+a)+1; exec(compile('\n'*t[:i].count('\n')+t[i:t.index(b, i)], ICI+'/'+f, 'exec'), globals())   # (une recette d'un autre atelier)
_lire('commun.py', 'tour(', 'def rosace'); _lire('concorde.py', 'tympan(', '# ----'); _lire('concorde.py', 'saint(', 'def tout'); _lire('haussmann.py', 'boite(', 'LAMPES = {}'); _lire('haussmann.py', 'bouteille(', 'def rayon'); WB = 2.625/2-.45
for n, c, k in (('pe', '#ece4d2', dict(tex='assise', ech=2.4)), ('pec', '#f2ebdb', dict(tex='taille', ech=1.4)), ('pef', '#cfc4ae', dict(tex='taille', ech=1.4)), ('ps', '#f4eddd', dict(tex='taille', ech=1.4)), ('chx', '#f3f0e8', dict(tex='taille', ech=1.4)), ('chx2', '#e6e1d5', dict(tex='taille', ech=1.4)), ('pers', '#a9adac', {}), ('pers2', '#8f9493', {}), ('pt_j', '#f2c21a', {}), ('pt_j2', '#d9a70e', {}), ('pt_b', '#1d3f8a', {}), ('rg', '#c3202a', {}), ('bcs', '#f4f3ee', {}), ('nr', '#17181a', {}), ('lett', '#5e4a30', {}), ('bl', '#2350a8', {}), ('gal', '#9aa0a4', {}), ('cag', '#c79a62', {}), ('cag2', '#a87c48', {}), ('dorc', '#d8ab45', {}), ('pbr', '#5b4630', {})): mat(n, c, **k)
for n, c in dict(f_po='#c9281f', f_or='#ee861c', f_ci='#f0cf2a', f_pv='#86b03a', f_ra='#5a2450', f_to='#dd3a22', f_sa='#5e9a34', f_me='#e8cf8a', f_pe='#d3ad3c', f_co='#3b6a2a').items(): mat(n, c)
FT = '/usr/share/fonts/truetype/liberation/'
def lettres(t, x, y, z, h, e, m, f='LiberationSerif-Bold.ttf', ec=1., L=.5):   # des lettres taillées : le pied à y, la face à y-e
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FT+f); c.align_x = 'CENTER'; c.size = 1; c.space_character = ec; c.extrude = .5; c.resolution_u = 1 if (LOIN or MOB) else 3; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; hh = V[:, 1].max()-V[:, 1].min(); k = h/hh; V = np.c_[V[:, 0]*k+x, y-(V[:, 2]+.5)*e, (V[:, 1]-V[:, 1].min())*k+z]; by = {}; [by.setdefault(len(q), []).append(q) for q in F]; G.add(V, [np.array(v) for v in by.values()], m, L=L, ang=30); o.to_mesh_clear(); bpy.data.objects.remove(o)
# ------------------------------------------------------------------ Saint-Vincent-de-Paul
def ionique(x, y, z, h, r, n=16):
    hb, hc = r*1.0, r*1.15; bx(x-r*1.36, x+r*1.36, y-r*1.36, y+r*1.36, z, z+hb*.32, 'pec', .02, 9); lathe(x, y, z+hb*.32, [(r*1.34, 0), (r*1.36, hb*.14), (r*1.18, hb*.28), (r*1.10, hb*.36), (r*1.16, hb*.52), (r*1.02, hb*.68)], 'pec', F_(18, 10), L=9); z0, z1 = z+hb, z+h-hc; R = lambda t: r*(1-.15*max(0, t-.2)/.8); T = (0, 1.); A = np.linspace(0, 2*pi, n*2+1)
    for q in range(4): S = A[q*(len(A)//4):(q+1)*(len(A)//4)+1]; c = S[len(S)//2]; nappe([[(x+R(t)*(1-.085*abs(math.sin(a*n/2))**.7)*math.cos(a), y+R(t)*(1-.085*abs(math.sin(a*n/2))**.7)*math.sin(a), z0+(z1-z0)*t) for a in S] for t in T], 'pec', vers=(math.cos(c), math.sin(c), 0), L=9)
    rt = R(1.); lathe(x, y, z1, [(rt*1.04, 0), (rt*1.10, hc*.06), (rt*1.02, hc*.12), (rt*1.22, hc*.42), (rt*1.10, hc*.56)], 'ps', F_(16, 9), L=9); bx(x-rt*1.35, x+rt*1.35, y-rt*1.22, y+rt*1.22, z1+hc*.80, z1+hc, 'ps', .02, 9); bx(x-rt*1.18, x+rt*1.18, y-rt*1.08, y+rt*1.08, z1+hc*.52, z1+hc*.82, 'ps', .02, 9)
    for s in S2:   # les volutes, devant et derrière, et leur coussinet
        cx, cz = x+s*rt*1.28, z1+hc*.42
        for f in S2: Q = [(cx+s*rt*.50*math.exp(-.17*u)*math.cos(u*1.+pi/2)*1., y+f*rt*1.12, cz+rt*.50*math.exp(-.17*u)*math.sin(u+pi/2)) for u in np.linspace(0, 4.2*pi, F_(34, 14))]; tube(Q, rt*.085, 'ps', F_(5, 3), L=9); boule(cx, y+f*rt*1.12, cz, rt*.13, 'ps', nu=8, nv=5)
        with G.at(cx, y, cz, rx=pi/2): lathe(0, 0, -rt*1.08, [(0, 0), (rt*.46, 0), (rt*.46, rt*.1), (rt*.32, rt*1.08), (rt*.46, rt*2.06), (rt*.46, rt*2.16), (0, rt*2.16)], 'ps', F_(14, 8), L=9)
def tours_(s):
    X, w = s*14.0, 4.5; A, B = X-w, X+w; y0, y1 = 2.2, 2.2+2*w; Z0 = 8.
    def pil(z, h, l=.95, n=3):   # les pilastres aux angles et au milieu, sur la face et sur les côtés
        for rz, o in ((0, (X, y0)), (pi/2, (B, (y0+y1)/2)), (-pi/2, (A, (y0+y1)/2))):
            with G.at(*o, 0, rz=rz):
                for p in (-w+l/2, w-l/2): lz(p-l/2, p+l/2, -.28, .02, z, z+h, 'pec', .03, L=2); bande(p-l/2-.06, p+l/2+.06, [(.28, z), (.36, z+.02), (.36, z+.30), (.28, z+.40)], 'pec'); bande(p-l/2-.10, p+l/2+.10, [(.28, z+h-.62), (.34, z+h-.55), (.32, z+h-.40), (.42, z+h-.16), (.42, z+h), (.28, z+h)], 'ps')
    def baie(z, h, l, cintre=1, abat=0):
        for rz, o in ((0, (X, y0)), (pi/2, (B, (y0+y1)/2)), (-pi/2, (A, (y0+y1)/2))):
            with G.at(*o, 0, rz=rz):
                hs = z+h-l; AA = [(l*math.cos(t), hs+l*math.sin(t)) for t in np.linspace(0, pi, F_(13, 7))] if cintre else [(l, z+h), (-l, z+h)]; AA = [(l, z)]+AA+[(-l, z)]
                G.add([(x, -.03, q) for x, q in AA], [np.arange(len(AA))[None]], 'nr', L=9); profil(AA, [(0, .02), (0, .16), (.10, .20), (.28, .18), (.36, .24), (.36, 0)], 'pec', ferme=False, L=9); lz(-l-.5, l+.5, -.30, 0, z-.34, z, 'pec', .03, L=9)
                if abat: [lz(-l+.02, l-.02, -.14, -.03, q, q+.09, 'ardo', 0, L=9) for q in np.arange(z+.2, hs+l*.4, .42)]
                else: [lz(-.05, .05, -.09, -.03, z, hs, 'pbr', .01, L=9)]
    corps_ = lambda a, b: bx(A, B, y0, y1, a, b, 'pe', .02, 5)
    co = lambda z, g=1.: tour([(A, y0), (B, y0), (B, y1), (A, y1)], [(0, z), (.30*g, z+.05), (.30*g, z+.55), (.42*g, z+.62), (.42*g, z+1.0), (.95*g, z+1.12), (1.0*g, z+1.42), (1.12*g, z+1.60), (0, z+1.75)], 'pec', 6)
    corps_(Z0, 21.5); pil(Z0+1.2, 11.); baie(Z0+3.0, 6.2, 1.15); tour([(A, y0), (B, y0), (B, y1), (A, y1)], [(.34, Z0), (.34, Z0+.9), (.18, Z0+1.1), (0, Z0+1.2)], 'pec', 6); co(20.2)
    corps_(21.5, 32.); pil(22.0, 8.4); co(30.4, .9)
    # l'horloge, d'un côté ; de l'autre, le cadran du calendrier
    corps_(32., 42.6); pil(32.2, 8.0); baie(33.6, 5.6, 1.35, 1, 1); co(40.2)
    cz = 26.2; y0 += .25; bx(X-1.9, X+1.9, y0-.42, y0, cz-1.9, cz+1.9, 'pec', .05, 9); lathe_y0(X, y0-.42, cz, [(1.72, 0), (1.74, .10), (1.56, .16), (1.50, .05), (0, .05)], 'pec'); lathe_y0(X, y0-.44, cz, [(1.50, 0), (1.50, .05), (0, .05)], 'bl' if s > 0 else 'bcs')
    for i in range(12): a = i*pi/6; lz(X+1.26*math.sin(a)-.05, X+1.26*math.sin(a)+.05, y0-.52, y0-.48, cz+1.26*math.cos(a)-.13, cz+1.26*math.cos(a)+.13, 'dorc' if s > 0 else 'nr', .005)
    for a, l in ((-.95, .78), (.42, 1.14)): tube([(X, y0-.54, cz), (X+l*math.sin(a), y0-.54, cz+l*math.cos(a))], .05, 'dorc' if s > 0 else 'nr', 5, L=9)
    y0 -= .25
    for px, py in ((A+.6, y0+.6), (B-.6, y0+.6), (A+.6, y1-.6), (B-.6, y1-.6)): bx(px-.45, px+.45, py-.45, py+.45, 41.9, 43.2, 'pec', .04, 9); lathe(px, py, 43.2, [(.42, 0), (.30, .15), (.38, .5), (.20, .95), (.10, 1.05), (.12, 1.2), (0, 1.35)], 'ps', F_(12, 7), L=9)
    for rz, o in ((0, (X, y0+.55)), (pi/2, (B-.55, (y0+y1)/2)), (-pi/2, (A+.55, (y0+y1)/2)), (pi, (X, y1-.55))):
        with G.at(*o, 0, rz=rz): balus(-w+1.1, w-1.1, 0, 42.0, 1.1)
def lathe_y0(x, y, z, prof, m):
    with G.at(x, y, z, rx=pi/2): lathe(0, 0, 0, prof, m, F_(36, 18), L=9)
def balus(x0, x1, y, z, h):
    lz(x0, x1, y-.18, y+.18, z, z+h*.18, 'pec', .02, L=9); lz(x0, x1, y-.20, y+.20, z+h*.84, z+h, 'pec', .02, L=9); n = max(1, round((x1-x0)/F_(.5, .8))); [lathe(x0+(i+.5)*(x1-x0)/n, y, z+h*.18, [(.10, 0), (.06, h*.10), (.11, h*.30), (.05, h*.56), (.09, h*.66)], 'pec', F_(7, 4), L=9) for i in range(n)]
def eglise():
    if LOIN: return
    G.objet('p_eglise'); W = 18.6; ZP = 8.
    # le grand escalier, ses deux volées, les murs d'échiffre et leurs lampadaires ; les rampes de la place
    n = 20
    for i in range(n): h = ZP/n; y = -26.5+i*.62+(2.6 if i >= 10 else 0); lz(-11.2, 11.2, y, y+.64+(2.6 if i == 9 else 0)+(.02 if i < n-1 else 8), i*h-.02, (i+1)*h, 'pec', 0, L=9)
    for i in range(n-1): pass
    for s in S2:
        for a, b, z in ((-27.2, -19.6, 3.2), (-19.6, -10.4, 5.6), (-10.4, 2.4, 8.0)): bx(*sorted((s*11.2, s*12.8)), a, b, 0, z, 'pe', .03, 5); bx(*sorted((s*11.0, s*13.0)), a-.1, b, z, z+.32, 'pec', .04, 3)
        bx(*sorted((s*12.8, s*W)), -9.0, 2.4, 0, ZP, 'pe', .03, 5); tour([(min(s*12.8, s*W), -9.0), (max(s*12.8, s*W), -9.0), (max(s*12.8, s*W), 5), (min(s*12.8, s*W), 5)], [(0, ZP-.5), (.25, ZP-.35), (.25, ZP), (0, ZP+.02)], 'pec', 6)
        with G.at(0, -8.7, 0): balus(*sorted((s*13.0, s*(W-.3))), 0, ZP, 1.1)
        for y, z in ((-26.3, 3.5), (-18.6, 5.9), (-9.6, 8.3)):   # les lampadaires de bronze
            x = s*12.0; bx(x-.55, x+.55, y-.55, y+.55, z, z+.9, 'pec', .05, 9); lathe(x, y, z+.9, [(.30, 0), (.30, .12), (.12, .30), (.16, .6), (.08, .9), (.07, 2.7), (.16, 2.85), (.05, 3.0)], 'fonte', F_(12, 7), L=9); [(tube([(x, y, z+3.4), (x+q*.45, y, z+3.35), (x+q*.62, y, z+3.75)], .035, 'fonte', 5, L=9), boule(x+q*.62, y, z+3.98, .19, 'bcs', nu=9, nv=7)) for q in S2]; boule(x, y, z+4.12, .21, 'bcs', nu=9, nv=7)
    bx(-W, W, -10., 14, 0, ZP-.03, 'pe', .02, 6)
    # le portique : six colonnes ioniques de front, sur deux rangs ; le mur du fond peint et doré, les portes de bronze
    HK, r = 10.2, .62; Xc = [-8.3, -5.0, -1.72, 1.72, 5.0, 8.3]; [ionique(x, -6.9, ZP, HK, r) for x in Xc]; [ionique(x, -3.3, ZP, HK, r, 12) for x in Xc]
    bx(-9.6, 9.6, 1.6, 12, ZP, 22., 'pe', .02, 5)
    with G.at(0, 1.6, 0):
        for cx, l, h in ((0, 1.55, 6.6), (-6.2, 1.05, 4.6), (6.2, 1.05, 4.6)):
            lz(cx-l, cx+l, -.05, 0, ZP, ZP+h, 'bronze', .01, L=9); profil([(cx+l, ZP), (cx+l, ZP+h), (cx-l, ZP+h), (cx-l, ZP)], [(0, 0), (0, .18), (.10, .26), (.30, .22), (.42, .32), (.42, 0)], 'pec', ferme=False, L=9); bande(cx-l-.7, cx+l+.7, [(.1, ZP+h+.42), (.5, ZP+h+.62), (.55, ZP+h+.85), (0, ZP+h+.95)], 'ps')
            for k in S2:
                for q in range(4): z0 = ZP+.25+q*(h-.4)/4; profil([(cx+k*l/2-l*.40, z0), (cx+k*l/2+l*.40, z0), (cx+k*l/2+l*.40, z0+(h-.4)/4-.18), (cx+k*l/2-l*.40, z0+(h-.4)/4-.18)], [(0, .05), (0, .12), (.06, .13), (.10, .07)], 'dorc', L=9); boule(cx+k*l/2, -.09, z0+(h-.6)/8, l*.17, 'bronze', (1, .4, 1.5), 8, 6)
        [lz(*sorted((s*9.6, s*8.8)), -.25, 0, ZP, ZP+HK, 'pec', .03, L=2) for s in S2]
    nappe([[(x, y, ZP+HK) for x in np.linspace(-9.4, 9.4, 7)] for y in (-7.4, 1.6)], 'pef', vers=(0, 0, -1), L=9); [lz(x-.35, x+.35, -7.3, 1.6, ZP+HK-.35, ZP+HK, 'pec', .02, L=4) for x in Xc]
    z = ZP+HK; R4 = [(-9.3, -7.6), (9.3, -7.6), (9.3, 1.6), (-9.3, 1.6)]; tour(R4, [(-.5, z), (.0, z), (0, z+.5), (.08, z+.54), (.08, z+.95), (.20, z+1.05), (0, z+1.10), (0, z+2.0), (.20, z+2.1), (.24, z+2.35), (.9, z+2.5), (.95, z+2.85), (1.15, z+3.05), (0, z+3.15)], 'pec', 6)
    k = 31; [lz(-9.3+(i+.25)*18.6/k, -9.3+(i+.75)*18.6/k, -7.95, -7.6, z+2.12, z+2.36, 'ps', .02) for i in range(k)]; lettres('SAINT VINCENT DE PAUL', 0, -7.6, z+1.28, .52, .06, 'dorc', ec=1.3, L=9)
    z += 3.12; q = 3.9; e = 10.4; G.add([(-9.3, -7.55, z), (9.3, -7.55, z), (0, -7.55, z+q-.45)], [np.array([[0, 1, 2]])], 'pef', L=9)
    for s in S2: nappe([[(s*(e-t*e), y, z+t*q+d) for t in (0, 1)] for y, d in ((-7.55, -.40), (-7.85, -.34), (-8.35, -.10), (-8.6, .10), (-8.6, .26), (-7.5, .30), (4., .30))], 'pec', vers=(0, -1, .3), L=9)
    [statue('relP', ((-3.1, -.75, -.02), (3.1, .25, 1.75)), 0.030, 2600, tympan, 'ps', 260, x, -7.6, z+.05, h, ec=.7) for x, h in ((0, 2.3), (-6.0, .85), (6.0, .85))]
    boule(0, -8.3, z+q+.95, .55, 'ps', (.8, .4, 1.2), 9, 7)
    # l'attique entre les tours : la terrasse, ses quatre évangélistes, la grande rose du pignon de la nef
    bx(-9.6, 9.6, 2.6, 12, 21., 27.5, 'pe', .02, 2.6); tour([(-9.6, 2.6), (9.6, 2.6), (9.6, 12), (-9.6, 12)], [(0, 26.4), (.3, 26.5), (.3, 26.9), (.9, 27.1), (1., 27.5), (0, 27.6)], 'pec', 6)
    with G.at(0, 2.4, 0): [balus(a, b, 0, 27.6, 1.25) for a, b in ((-9.4, -7.5), (-6.1, -3.0), (-1.6, 1.6), (3.0, 6.1), (7.5, 9.4))]
    for i, x in enumerate((-6.8, -2.3, 2.3, 6.8)): bx(x-.72, x+.72, 1.6, 3.1, 27.6, 29.1, 'pec', .05, 9); statue('fr1' if i % 2 else 'fr6', ((-.75, -.55, -.02), (.75, .45, 2.3)), .034, 900, saint(i % 2 if False else 0 if i % 2 else 1) if False else saint(int(i % 2)), 'ps', 200, x, 2.35, 29.1, 3.3)
    G.add([(-9., 8., 27.5), (9., 8., 27.5), (0, 8., 33.2)], [np.array([[0, 1, 2]])], 'pe', L=3); [nappe([[(s*9.6*(1-t), y, 27.5+6.1*t) for t in (0, 1)] for y in (7.6, 30.)], 'zinc2', vers=(s*.4, 0, 1), L=9) for s in S2]; bx(-9.4, 9.4, 12, 30., 8, 27.5, 'pe', .02, 5); bx(-W, W, 11, 30, 0, 17., 'pe', .02, 5)
    lz(-.09, .09, 7.4, 7.6, 33.4, 35.6, 'dorc', .02); lz(-.62, .62, 7.4, 7.6, 34.7, 34.88, 'dorc', .02)
    for s in S2: tours_(s)
# ------------------------------------------------------------------ l'angle de la caserne
def angle():
    W, r, hs, H = 10.54, 2.3, 3.3, 8.82; G.objet(N('m_pan')); mur_arc(-W/2, W/2, 0, H, 0, r, hs, 'briq', .30, 0); n = 25
    for s in S2:
        p, q = sorted((s*(r+.55), s*W/2)); lz(p, q, -.09, 0, 0, .62, 'socle', .02, L=.7); bande(p, q, [(.09, .62), (.07, .68), (.03, .74), (0, .76)], 'pb2', False); [lz(p+j*(q-p)/2+.004, p+(j+1)*(q-p)/2-.004, -.06, 0, .76+i*.45+.004, .76+(i+1)*.45-.004, PB(), .014, L=.7) for i in range(2) for j in range(2)]; bande(p, q, [(.06, 1.66), (.12, 1.70), (.12, 1.80), (0, 1.86)], 'pb', False)
        for i in range(7): lz(*sorted((s*r, s*(r+(.80 if i % 2 else .56)))), -.14, .02, i*.462+.004, (i+1)*.462-.004, PB() if i else 'socle', .02, L=.7)
        lz(*sorted((s*(r-.05), s*(r+.92))), -.22, .02, hs-.10, hs+.08, 'pb', .03, L=.7)
        LOIN or cadre_(s*4.25-.55, s*4.25+.55, 2.3, 5.7, 0, .05)
    for rg, (a, b, y, nn) in enumerate(((0, .34, .10, n), (.35, .62, .06, n+4), (.63, .80, .13, 1))):   # les trois rouleaux : les claveaux de brique et de pierre, la moulure
        if rg == 2: A_ = np.linspace(0, pi, F3(33, 21, 11)); nappe([[((r+R_a)*math.cos(t), -yy, hs+(r+R_a)*math.sin(t)) for t in A_] for R_a, yy in ((a, .05), (a, y), (a+.06, y+.05), (b, y+.02), (b, 0))], 'pb', vers=(0, -1, 0), L=9); continue
        for i in range(nn):
            t0, t1 = pi*i/nn+.003, pi*(i+1)/nn-.003; st = rg == 0 and i % 4 == 0; K_ = F3(3, 2, 2); T_ = np.linspace(t0, t1, K_); A_ = [((r+a)*math.cos(t), hs+(r+a)*math.sin(t)) for t in T_]+[((r+b)*math.cos(t), hs+(r+b)*math.sin(t)) for t in T_][::-1]; m = len(A_); yy = y+(.03 if st else 0); G.add([(x, -yy, z) for x, z in A_]+[(x, .02, z) for x, z in A_], [np.arange(m)[None], np.array([[j, j+m, (j+1) % m+m, (j+1) % m] for j in range(m)])], PB() if st else 'briqc', L=1, ang=20)
    V = [(-.20, hs+r-.06), (.20, hs+r-.06), (.32, hs+r+.98), (-.32, hs+r+.98)]; G.add([(x, -.30, z) for x, z in V]+[(x, 0, z) for x, z in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'pb3', L=1, ang=20)
    # la clé : la grenade enflammée, l'emblème
    boule(0, -.36, hs+r+.32, .13, 'pb3', (1, .7, 1), F3(14, 9, 6), F3(9, 6, 4)); LOIN or [lisr([(x*.3, -.36, hs+r+.42), (x*.8, -.38, hs+r+.60), (x*1.3, -.36, hs+r+.70+.10*math.cos(x*9))], [.045, .04, .006], 'pb3', 5, 4) for x in (-.15, -.075, 0, .075, .15)]
    # le linteau : la table de pierre, ses denticules, ses consoles, les lettres en relief et leurs filets
    z0 = 6.66; lz(-4.2, 4.2, -.36, 0, z0, z0+1.72, 'pb', .03, L=.8); profil([(-4.08, z0+.12), (4.08, z0+.12), (4.08, z0+1.60), (-4.08, z0+1.60)], [(0, .36), (0, .41), (.03, .42), (.06, .39), (.08, .36)], 'pb3', L=9); bande(-4.35, 4.35, [(.36, z0+1.72), (.42, z0+1.76), (.50, z0+1.84), (.50, z0+1.94), (0, z0+2.0)], 'pb')
    k = 25; [lz(-3.4+(i+.2)*6.8/k, -3.4+(i+.8)*6.8/k, -.30, 0, z0-.18, z0+.02, 'pb2', .012, L=9) for i in range(k)]
    for s in S2: console(s*3.9, z0+.0, .72, .32, .34); lz(*sorted((s*3.55, s*4.25)), -.34, 0, z0-.10, z0+.02, 'pb', .015); [lz(*sorted((s*1.62, s*3.62)), -.41, -.35, z0+z, z0+z+.07, 'lett', .01) for z in (1.10, 1.30)]
    lettres('GARDE', 0, -.355, z0+.98, .46, .075, 'lett', ec=1.45); lettres('RÉPUBLICAINE', 0, -.355, z0+.26, .50, .075, 'lett', ec=1.22)
    G.objet(N('m_pba')); balcon(2.9, 0, .72, .92)
def avancees():   # l'avancée de pierre en encorbellement : quatre étages de croisées, sur trois assises de consoles
    G.objet(N('m_ori')); w, d, E = 1.30, .78, 2.94
    for i, (l, p) in enumerate(((.62, .22), (.86, .38), (1.08, .56), (1.30, .76))): lz(-l, l, -p, 0, -1.12+i*.28, -1.12+(i+1)*.28+.002, PB(), .05, L=.7)
    for s in S2: console(s*.72, -.30, .62, .44, .24)
    for f in range(4):
        z = f*E; [lz(*sorted((s*w, s*(w-.24))), -d, 0, z, z+E, 'pb', .012, L=.8) for s in S2]; lz(-w+.24, w-.24, -d+.02, 0, z, z+.62, 'pb2', .01, L=.8); lz(-w+.24, w-.24, -d+.02, 0, z+2.40, z+E, 'pb', .01, L=.8); lz(-.11, .11, -d-.02, 0, z+.62, z+2.42, 'pb3', .012, L=.8)
        bande(-w-.02, w+.02, [(d, z+2.56), (d+.05, z+2.60), (d+.10, z+2.70), (d+.10, z+2.78), (d, z+2.84)], 'pb'); [lz(*sorted((s*w, s*(w+.08))), -d-.08, 0, z+2.62, z+2.78, 'pb', .015) for s in S2]; bande(-w+.2, w-.2, [(d-.02, z+.52), (d+.07, z+.58), (d+.07, z+.65), (d-.02, z+.68)], 'pb'); LOIN or [cadre_(q*.62-.40, q*.62+.40, z+.10, z+.46, -d+.02, .03) for q in S2]
        for q in S2:
            x0, x1 = q*.60-.46, q*.60+.46
            with G.at(q*.585, -d+.02, 0): croisee(.475, z+.66, z+2.40, (.36, .70), .10); nappe([[(x, .30, y) for x in (-.47, .47)] for y in (z+.66, z+2.40)], 'noir', vers=(0, -1, 0), L=9); LOIN or [nappe([[(s*(.46-.24*u*(1 if t < .5 else .6+t*.4)), .22+.014*math.sin(u*17), z+.68+1.7*t) for u in np.linspace(0, 1, 7)][::-s] for t in (0, .5, 1)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
    z = 4*E; bande(-w-.02, w+.02, [(d, z), (d+.12, z+.06), (d+.20, z+.18), (d+.20, z+.30), (d, z+.34)], 'pb'); [lz(*sorted((s*w, s*(w+.18))), -d-.18, 0, z+.10, z+.30, 'pb', .02) for s in S2]; nappe([[(x, y, zz) for x in (-w-.16, w+.16)] for y, zz in ((-d-.16, z+.32), (0, z+.80))], 'zinc2', vers=(0, -1, 1), L=9); lz(-w+.2, w-.2, -d+.3, 0, -.02, .02, 'pb')
    G.objet(N('verre_ori')); [nappe([[(q*.585+x, -d+.15, y) for x in (-.43, .43)] for y in (f*E+.72, f*E+2.36)], 'miroir', vers=(0, -1, 0), L=9) for f in range(4) for q in S2]
# ------------------------------------------------------------------ l'immeuble courbe à persiennes grises : la travée de 2,51 m
def persienne(x0, x1, z0, z1, y, m='pers'):
    lz(x0, x0+.05, y-.035, y, z0, z1, m, .004); lz(x1-.05, x1, y-.035, y, z0, z1, m, .004); [lz(x0+.05, x1-.05, y-.035, y, z, z+.06, m, .004) for z in (z0, (z0+z1)/2-.03, z1-.06)]; nappe([[(x, y-.006, z) for x in (x0+.05, x1-.05)] for z in (z0, z1)], 'pers2', vers=(0, -1, 0), L=9)
    if LOIN: return
    n = F_(20, 11); [G.add([(x0+.05, y-.008, z), (x1-.05, y-.008, z), (x1-.05, y-.032, z+(z1-z0)/n*.72), (x0+.05, y-.032, z+(z1-z0)/n*.72)][::-1], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], m, L=9) for z in np.linspace(z0+.06, z1-.12, n)]
def courbes():
    P = 2.514; w = .56; E = 3.15
    def mur_(nm, o):   # o : ouvertes ou closes
        G.objet(N(nm)); a, b = .55, 2.62; trouer(-P/2, P/2, 0, E, w, a, b, 'chx', .26); tableau_(w, a, b, 'chx'); bande(-P/2, P/2, [(0, -.02), (.04, 0), (.05, .09), (0, .13)], 'chx2', False); bande(-w-.10, w+.10, [(.0, a-.10), (.08, a-.06), (.08, a), (0, a+.02)], 'chx2'); profil([(w+.10, a), (w+.10, b+.10), (-w-.10, b+.10), (-w-.10, a)], [(0, 0), (0, .02), (.10, .02)], 'chx2', ferme=False, L=9)
        if o:
            [persienne(*sorted((s*(w+.03), s*(w+.60))), a, b, -.02) for s in S2]; croisee(w, a, b, (.34, .67), .14); nappe([[(x, .25, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); LOIN or [nappe([[(s*(w-w*.5*u*(1 if t < .5 else .7+t*.3)), .20+.016*math.sin(u*21), a+(b-a)*t) for u in np.linspace(0, 1, 9)][::-s] for t in (0, .5, 1)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
        else: [persienne(*sorted((s*.005, s*w)), a, b, .06) for s in S2]
        appui_fer(w+.02, a+.04, a+.92, -.06)
    mur_('vo_e', 1); mur_('vo_f', 0)
    G.objet(N('verre_vo')); nappe([[(x, .155, z) for x in (-w+.06, w-.06)] for z in (.64, 2.55)], 'miroir', vers=(0, -1, 0), L=9)
    G.objet(N('vo_r')); w2 = .92; H = 4.4; trouer(-P/2, P/2, 0, H, w2, .30, 3.35, 'chx', .30); tableau_(w2, .30, 3.35, 'chx'); lz(-P/2, P/2, -.05, 0, 0, .30, 'socle', .012, L=.7); bande(-P/2, P/2, [(0, 3.95), (.06, 4.0), (.10, 4.10), (.16, 4.18), (.16, 4.30), (0, 4.38)], 'chx2', False); [lz(-P/2, P/2, -.012, .0, z, z+.02, 'pef', .003, L=9) for z in (.95, 1.55, 2.15, 2.75, 3.35)] if False else None
    profil([(w2+.14, .30), (w2+.14, 3.49), (-w2-.14, 3.49), (-w2-.14, .30)], [(0, 0), (0, .05), (.04, .06), (.14, .04)], 'chx2', ferme=False, L=9); lz(-w2, w2, .12, .16, 2.60, 2.68, 'pers2', .006); lz(-.035, .035, .10, .16, .30, 3.35, 'pers2', .006); [lz(*sorted((s*w2, s*(w2-.07))), .10, .16, .30, 3.35, 'pers2', .006) for s in S2]; lz(-w2, w2, .10, .16, .30, .70, 'pers2', .006); nappe([[(x, .29, z) for x in (-w2, w2)] for z in (.30, 3.35)], 'noir', vers=(0, -1, 0), L=9)
    [tube([(x, .02, .32), (x, .02, 3.33)], .012, 'fonte', F3(6, 4, 3), L=9) for x in np.linspace(-w2+.08, w2-.08, F3(13, 9, 6))]; [lz(-w2, w2, .005, .035, z, z+.03, 'fonte', .003) for z in (.62, 1.85, 3.02)]; LOIN or [boule(x, .02, 1.865, .026, 'fonte', nu=6, nv=4) for x in np.linspace(-w2+.08, w2-.08, 13)]
    G.objet(N('vo_c')); bande(-P/2, P/2, [(0, -.02), (.08, .02), (.08, .16), (.14, .22), (.40, .30), (.42, .42), (.50, .52), (.50, .58), (0, .64)], 'chx2', False); LOIN or [lz(-P/2+(i+.3)*P/7, -P/2+(i+.7)*P/7, -.34, -.10, .20, .31, 'chx', .012) for i in range(7)]
    G.objet(N('toit_v')); mansarde(P, 3.0, 1.0, 1)
# ------------------------------------------------------------------ la boîte aux lettres, les panneaux, l'étal
def rue_():
    G.objet(N('m_pos')); lz(-.30, .30, -.32, 0, .0, .70, 'pt_j', .03); lz(-.33, .33, -.36, 0, .70, .76, 'pt_j2', .02); lz(-.33, .33, -.35, 0, -.04, .02, 'pt_j2', .015); lz(-.21, .21, -.335, -.30, .55, .60, 'nr', .004); lz(-.24, .24, -.355, -.31, .605, .63, 'pt_j2', .006)
    lz(-.13, .13, -.332, -.31, .07, .24, 'bcs', .004); LOIN or [lz(-.10, .10, -.336, -.331, z, z+.014, 'pt_b', .001) for z in (.20, .165, .13, .10)]; lettres('LA POSTE', 0, -.318, .29, .055, .008, 'pt_b', 'LiberationSans-BoldItalic.ttf')
    G.add([(x, -.326, z) for x, z in ((-.13, .40), (.03, .47), (.14, .50), (.06, .43), (.10, .39), (-.02, .41))], [np.arange(6)[None]], 'pt_b', L=9); lz(-.06, .06, -.02, .10, -.25, .0, 'gal', .01)
    G.objet(N('m_pst')); tube([(0, 0, 0), (0, 0, 2.86)], .030, 'gal', F3(10, 7, 4), L=9); lathe(0, 0, 0, [(.08, 0), (.08, .02), (.035, .05)], 'gal', 10, L=9)
    def disque(z, y, l): 
        with G.at(0, y, z, rx=pi/2): [lathe(0, 0, a, [(0, b), (r, b), (r, 0), (0, 0)], m, F3(36, 22, 12), L=9) for r, a, b, m in l]
    disque(2.52, -.03, [(.30, 0, .02, 'gal'), (.295, .015, .012, 'rg'), (.215, .024, .008, 'bl')])
    for i in (0,): G.add([(x, -.0635, 2.52+z) for x, z in ((-.17, .125), (-.125, .17), (.17, -.125), (.125, -.17))], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'rg', L=9)
    G.objet(N('m_p30')); disque(0, 0, [(.30, 0, .02, 'gal'), (.295, .015, .012, 'rg'), (.225, .024, .008, 'bcs')]); lettres('30', 0, -.030, -.10, .20, .006, 'nr', 'LiberationSans-Bold.ttf')
    G.objet(N('m_arc')); tube([(0, -.42, 0), (0, -.42, .70), (0, -.36, .80), (0, .36, .80), (0, .42, .70), (0, .42, 0)], .024, 'fonte', F3(9, 6, 4), L=9); [lathe(0, y, 0, [(.07, 0), (.07, .015), (.03, .03)], 'fonte', F_(10, 6), L=9) for y in (-.42, .42)]
    G.objet(N('m_ptl')); lathe(0, 0, 0, [(.085, 0), (.085, .03), (.062, .05), (.055, .12), (.050, .74), (.066, .76), (.066, .80), (.046, .82), (.040, .86), (.058, .90), (.066, .945), (.052, .99), (.02, 1.012), (0, 1.015)], 'fonte', F3(16, 10, 6), L=9)
    G.objet(N('m_eta'))   # trois mètres vingt d'étal : les tréteaux, le tapis vert, les cagettes en gradins, les fruits rangés, les ardoises
    g = np.random.default_rng(8); FR = [('f_po', .040), ('f_or', .042), ('f_ci', .034), ('f_pv', .040), ('f_ra', .018), ('f_to', .036), ('f_sa', .085), ('f_me', .070), ('f_pe', .038), ('f_co', .030)]
    for x in (-1.45, 0, 1.45): [lz(x-.03, x+.03, y-.03, y+.03, 0, z, 'cag2', .005) for y, z in ((-.05, .86), (-1.20, .50))]
    for k, (y0, z0) in enumerate(((-.52, .86), (-1.10, .56))):
        lz(-1.6, 1.6, y0-.04, y0+.50, z0-.04, z0, 'vertp', .006)
        with G.at(0, y0, z0, rx=.16):
            for i in range(4):
                X = -1.2+i*.8; m, r = FR[(k*4+i) % 10]; [lz(a, b, c, d, 0, .13, 'cag', .004) for a, b, c, d in ((X-.36, X+.36, 0, .015), (X-.36, X+.36, .445, .46), (X-.36, X-.345, 0, .46), (X+.345, X+.36, 0, .46))]; [lz(p-.018, p+.018, q-.018, q+.018, 0, .17, 'cag2', .003) for p in (X-.35, X+.35) for q in (.01, .45)]; lz(X-.34, X+.34, .01, .45, .04, .07, 'cag2', .003); LOIN or lz(X-.36, X+.36, -.004, .0, .055, .075, 'cag2', .001)
                if LOIN: lz(X-.32, X+.32, .03, .43, .07, .16, m, .03); continue
                e = r*2.02; nx, ny = max(2, int(.64/e)), max(2, int(.40/e)); nx, ny = min(nx, F_(11, 6)), min(ny, F_(7, 4)); rr = min(.64/nx, .40/ny)/2 if m != 'f_ra' else .024
                for a in range(nx):
                    for b in range(ny): px, py = X-.32+(a+.5)*.64/nx, .03+(b+.5)*.40/ny; boule(px+g.normal(0, rr*.08), py, .10+rr*.6+g.uniform(0, rr*.35), rr*g.uniform(.94, 1.06), m, (1, 1, .9) if m not in ('f_ci', 'f_co', 'f_pe') else (1.2, .85, .85), F_(8, 6), F_(6, 4))
                lz(X-.13, X+.13, .40, .41, .20, .36, 'nr', .003); lettres(('8 F', '12 F', '9 F', '10 F', '18 F', '7 F', '5 F', '15 F', '11 F', '6 F')[(k*4+i) % 10], X, .40, .245, .07, .003, 'bcs', 'LiberationSans-Bold.ttf')
# ------------------------------------------------------------------ deux boutiques garnies : l'épicerie de quartier, les bains et sanitaires
def boutiques_():
    w = WB; g = np.random.default_rng(31); C = ('rg', 'pt_j', 'f_sa', 'bl', 'bcs', 'f_or', 'f_to', 'f_co', 'pt_j2', 'pers')
    G.objet(N('b_epi')); boite('carreau', 'creme')   # les rayons de conserves, de bocaux et de paquets, le comptoir, la balance, la caisse, les saucissons pendus
    Z = (.16, .58, 1.0, 1.42, 1.84, 2.26); [lz(-w, w, 2.86, 3.19, z-.03, z, 'chene', .004, L=.9) for z in Z]
    for k, z in enumerate(Z):
        x = -w+.05
        while x < w-.05:
            r = float(g.uniform(.034, .05)); m = C[int(g.integers(10))]; t = (k+int((x+w)/.42)) % 3
            if LOIN: lz(x, min(w, x+.24), 2.9, 3.1, z, z+.24, m, .01); x += .27; continue
            if t == 0: [lathe(x+r, 2.93+j*.10, z+q*.115, [(r, 0), (r, .11), (0, .11)], m if q % 2 else C[(k*3+q) % 10], F_(8, 6), L=9) for j in (0,) for q in range(3)]; lz(x+.01, x+2*r-.01, 2.932-r, 2.936-r, z+.03, z+.08, 'bcs', .001, L=9)
            elif t == 1: bouteille(x+r, 2.94, z, int(g.integers(9)))
            else: h = float(g.uniform(.20, .32)); lz(x, x+2*r+.02, 2.90, 3.06, z, z+h, m, .004, L=9); lz(x+.012, x+2*r+.008, 2.897, 2.90, z+h*.45, z+h*.75, 'bcs', .001, L=9); x += .02
            x += 2*r+.010
    lz(-w+.04, w-.40, 1.75, 2.25, .1, .98, 'crem2', .02); lz(-w+.02, w-.38, 1.70, 2.30, .98, 1.03, 'chenef', .012); lz(-.62, -.28, 1.86, 2.16, 1.03, 1.26, 'acier', .03); lz(-.60, -.30, 1.84, 1.88, 1.26, 1.40, 'nr', .01)
    lz(.02, .28, 1.88, 2.12, 1.03, 1.12, 'rg', .02); lathe(.15, 2.0, 1.12, [(.03, 0), (.03, .05), (.15, .07), (.16, .10), (.15, .09)], 'acier', F_(16, 8), L=9)
    for i, x in enumerate(np.linspace(-.62, .62, F_(9, 5))): z = 2.62+.05*(i % 3); LOIN or (tube([(x, 1.5, 3.4), (x, 1.5, z+.12)], .004, 'cag', 3, L=9), boule(x, 1.5, z-.02, .034, ('vieb', 'moe3', 'vieb2')[i % 3], (1, 1, 4), 7, 6))
    for k in range(2):   # en vitrine : les cagettes en gradins
        for i in range(3):
            X = -.53+i*.53; y0, z0 = .16+.36*k, .42+.22*k; m = ('f_po', 'f_ci', 'f_or', 'f_pv', 'f_to', 'f_pe')[k*3+i]; lz(X-.24, X+.24, y0-.02, y0+.34, .1, z0-.01, 'vertp', .005); lz(X-.24, X+.24, y0, y0+.02, z0, z0+.10, 'cag', .003); LOIN or [lz(X+s*.23-.01, X+s*.23+.01, y0, y0+.32, z0, z0+.10, 'cag', .003) for s in S2]
            if LOIN: lz(X-.21, X+.21, y0+.02, y0+.30, z0, z0+.12, m, .03); continue
            [boule(X-.18+a*.09+.02*(b % 2), y0+.07+b*.085, z0+.075+float(g.uniform(0, .02)), .043, m, (1, 1, .92), F_(8, 6), F_(6, 4)) for a in range(5) for b in range(3)]; lz(X-.09, X+.09, y0-.012, y0-.004, z0+.02, z0+.09, 'nr', .001, L=9); lettres(('9 F', '10 F', '12 F', '8 F', '7 F', '11 F')[k*3+i], X, y0-.012, z0+.035, .036, .003, 'bcs', 'LiberationSans-Bold.ttf')
    globe(-.2, 1.2, 2.75)
    G.objet(N('b_san')); boite('carreau', 'carreau')   # la baignoire à pieds de lion, le lavabo colonne, la glace, les robinets de laiton, les carrelages en panneaux
    A = np.linspace(0, 2*pi, F_(28, 14)); pr = [(.0, .10, .24), (.56, .20, .24), (.66, .28, .34), (.70, .32, .58), (.74, .36, .66), (.70, .32, .67), (.64, .26, .56), (.50, .18, .32), (0, 0, .30)]; nappe([[(a*math.cos(t), 1.15+b*math.sin(t), .10+z) for t in A] for a, b, z in pr], 'bcs', L=9); [lisr([(sx*.42, 1.15+sy*.17, .36), (sx*.52, 1.15+sy*.24, .24), (sx*.50, 1.15+sy*.23, .12)], [.05, .035, .05], 'dor', 6, 4) for sx in S2 for sy in S2]
    tube([(.52, 1.15, .72), (.52, 1.15, .98), (.40, 1.15, 1.02), (.36, 1.15, .94)], .018, 'laiton', 7, L=9); LOIN or [boule(.52, 1.15+s*.08, .92, .026, 'laiton', nu=7, nv=5) for s in S2]
    lathe(-.42, 2.72, .10, [(.15, 0), (.13, .04), (.08, .14), (.07, .50), (.11, .66)], 'bcs', F_(16, 9), L=9); lz(-.72, -.12, 2.48, 2.95, .74, .86, 'bcs', .05); boule(-.42, 2.70, .87, .20, 'chx2', (1, .75, .10), F_(14, 8), 5); tube([(-.42, 2.88, .86), (-.42, 2.88, 1.02), (-.42, 2.76, 1.02)], .014, 'laiton', 6, L=9); profil([(-.66, 1.25), (-.18, 1.25), (-.18, 1.95), (-.66, 1.95)], [(0, -3.18), (0, -3.14), (.03, -3.13), (.05, -3.17)], 'laiton', L=9); nappe([[(x, 3.17, z) for x in (-.66, -.18)] for z in (1.25, 1.95)], 'miroir', vers=(0, -1, 0), L=9)
    lz(.18, .62, 2.62, 3.12, .10, .50, 'chx', .06); lz(.16, .64, 2.60, 2.95, .50, .54, 'cag2', .02); lz(.14, .66, 2.95, 3.18, .50, .92, 'chx', .04); LOIN or lathe(.40, 3.06, .92, [(.03, 0), (.03, .03), (0, .035)], 'acier', 8, L=9)
    LOIN or [(tube([(x, 3.17, 1.62), (x, 3.08, 1.62), (x, 3.06, 1.52)], .014, ('laiton', 'acier')[i % 2], 6, L=9), [boule(x+s*.05, 3.12, 1.65, .018, ('laiton', 'acier')[i % 2], nu=6, nv=4) for s in S2]) for i, x in enumerate((.12, .36, .60))]
    for s in S2:
        for j, (y, m) in enumerate(((.75, 'bl'), (1.45, 'f_sa'), (2.15, 'f_or'))):
            lz(*sorted((s*(w-.03), s*(w-.012))), y-.30, y+.30, .9, 2.1, 'bcs', .004)
            if LOIN: continue
            [G.add([(s*(w-.034), y-.24+(a+u)*.16, .96+(b+v)*.16) for u, v in ((.12, .12), (.88, .12), (.88, .88), (.12, .88))][::int(s)], [np.array([[0, 3, 2, 1]]), np.array([[0, 1, 2, 3]])], m, L=9) for a in range(3) for b in range(7) if (a+b) % 2 == 0]
    globe(0, 1.6, 2.8)
def hauteville():
    global F_; f = F_; F_ = lambda a, b: b; eglise(); F_ = f   # (toujours vue de loin)
    angle(); avancees(); courbes(); rue_(); boutiques_()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'hauteville').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'hauteville'), sols={n: None for n in G.objs if n != 'p_eglise'}, vu=('verre_ori', 'verre_vo'), r_l=.05, clair=.18)

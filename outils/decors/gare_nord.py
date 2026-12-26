# La gare du Nord (Jacques-Ignace Hittorff, 1861-1865), côté rue de Dunkerque : le grand pavillon et sa verrière en plein cintre, le fronton en pente, les pylônes à pilastres ioniques et leurs attiques « NORD », les arches latérales, les cabochons, les ailes à colonnes doriques (d'après les photos du propriétaire du jeu ; les villes sont dans villes.py)
#   python gare_nord.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; 160 m de long
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
for n, c, k in (('ve', '#56707c', {}), ('ver', '#58777c', {}), ('hor', '#f3efe0', {}), ('bois', '#4f6d72', {}), ('bois2', '#38525a', {}), ('laiton_', '#c79a3e', {}), ('ver2', '#3f5a60', {}), ('mat_', '#e8e6de', {}), ('dr1', '#27408b', {}), ('dr2', '#f4f2ea', {}), ('dr3', '#c8242c', {})): mat(n, c, **k)
mat('pj', '#f0e2c0', tex='assise', ech=4.4)
PLACES = []
def st(k, x, y, z, h, rz=0): LOIN or MOB or PLACES.append([k, round(x, 2), round(z, 2), round(-y, 2), h, rz])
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
RB = [(0, -.10), (0, .10), (.10, .16), (.22, .16), (.30, .08), (1.20, .08), (1.28, .20), (1.42, .24), (1.56, .20), (1.66, .02), (1.66, -.05)]
def cab(x, z, y, r=.15): lathe_y0(x, y, z, [(r, 0), (r, .05), (r*.80, .08), (r*.66, .05), (r*.55, .10), (0, .13)], 'pjs')
def bague(cx, R, hs, zb, y, n, k=1.):   # l'archivolte à cabochons : le bandeau plat, ses filets, un cabochon tous les claveaux
    archivolte(cx, R, hs, zb, [(e*k, d*k-y) for e, d in RB], 'pjc'); r = R+.75*k; [cab(cx+r*math.cos(a), hs+r*math.sin(a), y-.08*k, .16*k) for a in np.linspace(.04, pi-.04, n)]; m = max(1, int((hs-zb)/(pi*r/n))); [cab(cx+q*r, zb+(hs-zb)*(i+.5)/m, y-.08*k, .16*k) for i in range(m) for q in S2]
    if not LOIN: [G.add([(cx+(R+.32*k)*math.cos(a-e), y-.083*k, hs+(R+.32*k)*math.sin(a-e)) if j == 0 else (cx+(R+1.19*k)*math.cos(a+f), y-.083*k, hs+(R+1.19*k)*math.sin(a+f)) for j, (e, f) in enumerate(((.0016, 0), (0, -.0012), (0, .0012)))], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'pjn', L=9) for a in np.linspace(.04, pi-.04, n)[:-1]+(pi-.08)/(n-1)/2]
def feuille(x, z, y, a, l, m='pjs'):   # une feuille d'acanthe couchée sur le mur
    for i in range(F3(5, 3, 0)):
        t = (i+.6)/5; c, s_ = math.cos(a), math.sin(a); [boule(x+c*l*t-s_*q*l*.17*(1-t*.6), y-.03, z+s_*l*t+c*q*l*.17*(1-t*.6), l*.13*(1-t*.45), m, (1.2, .5, 1.2), 6, 4) for q in S2]
def rinceau(x, z, y, r, s, a0=0.):   # une volute de feuillage
    P = [(x+s*r*(1-.80*t)*math.cos(a0+t*7.5), y-.05, z+r*(1-.80*t)*math.sin(a0+t*7.5)) for t in np.linspace(0, 1, F3(26, 14, 8))]; tube(P, r*.075, 'pjs', F3(6, 5, 4), L=9); boule(*P[-1], r*.17, 'pjs', (1, .6, 1), 8, 5); LOIN or [feuille(P[i][0], P[i][2], y, a0*s+(0 if s > 0 else pi)+s*(i*.29+1.2), r*.42) for i in (2, 6, 10, 14) if i < len(P)]
def grille_v(x0, x1, z0, f, y=.46, nx=3, pz=.72):   # les vitraux : le verre et ses petits fers ; f(x) : la hauteur du haut
    X = np.linspace(x0, x1, F3(9, 7, 4)); G.add([(x0, y, z0)]+[(x1, y, z0)]+[(x, y, f(x)) for x in X[::-1]], [np.arange(len(X)+2)[None]], 've', L=9)
    if LOIN: c = (x0+x1)/2; h = min(f(x0+.05), f(x1-.05)); [G.add([(a, y-.04, b), (c_, y-.04, b), (c_, y-.04, d), (a, y-.04, d)], [np.array([[0, 1, 2, 3]])], 'ver', L=9) for a, c_, b, d in ((c-.035, c+.035, z0, f(c)), (x0, x1, (z0+h)/2-.03, (z0+h)/2+.03))]; return
    for i in range(1, nx): x = x0+(x1-x0)*i/nx; _lz(x-.022, x+.022, y-.05, y, z0, f(x), 'ver', 0, 9)
    z = z0+pz
    while z < max(f(x0), f(x1), f((x0+x1)/2))-.1:
        L = [x for x in np.linspace(x0, x1, 25) if f(x) > z]; L and _lz(L[0], L[-1], y-.045, y, z-.018, z+.018, 'ver', 0, 9); z += pz
def cadre_v(x0, x1, z0, z1, y=.44): [_lz(a, b, y-.12, y, z0, z1, 'ver', 0, 9) for a, b in ((x0, x0+.09), (x1-.09, x1))]; [_lz(x0, x1, y-.12, y, a, b, 'ver', 0, 9) for a, b in ((z0, z0+.09), (z1-.09, z1))]
def bas_vitre(x0, x1, h=7.45):   # une travée du rez-de-chaussée : la porte bleue, son imposte, la haute grille vitrée
    c, w = (x0+x1)/2, (x1-x0)/2; porte(c, w, .1, 3.3, .42); lz(x0, x1, .30, .52, 3.4, 3.72, 'ver', 0, 9); grille_v(x0, x1, 3.72, lambda x: h, .50, 5 if w > 1.1 else 3, .62); cadre_v(x0, x1, 3.72, h, .50); LOIN or _lz(c-.05, c+.05, .36, .48, 3.72, h, 'ver', 0, 9)
def col_dor(x, y, r=.56, h=7.6):   # la colonne du rez-de-chaussée : le fût cannelé, l'échine, le tailloir
    lz(x-r*1.25, x+r*1.25, y-r*1.25, y+r*1.25, 0, .34, 'pjc'); lathe(x, y, .34, [(r*1.16, 0), (r*1.16, .10), (r*1.04, .20), (r, .26)], 'pjc', F3(24, 12, 7), L=9); lathe(x, y, .60, [(r, 0), (r*.98, h*.28), (r*.84, h-1.42)], 'pjc', F3(48, 12, 7), can=0 if LOIN else 16, L=9); lathe(x, y, h-.82, [(r*.88, 0), (r*.90, .05), (r*.84, .10), (r*.84, .28), (r*.92, .32), (r*1.16, .48), (r*1.18, .52)], 'pjs', F3(24, 12, 7), L=9); lz(x-r*1.28, x+r*1.28, y-r*1.28, y+r*1.28, h-.30, h, 'pjs')
def entre(x0, x1, y=0., z=7.6):   # l'entablement du rez-de-chaussée, sa frise lisse
    bande(x0, x1, [(-y, z), (.14-y, z+.02), (.14-y, z+.26), (.20-y, z+.28), (.20-y, z+.46), (.26-y, z+.52), (.16-y, z+.56), (.16-y, z+1.14), (.26-y, z+1.18), (.30-y, z+1.24), (.62-y, z+1.32), (.66-y, z+1.46), (.74-y, z+1.54), (.74-y, z+1.60), (-y, z+1.64)], 'pjs')
    if not LOIN: n = round((x1-x0)/.42); [_lz(x0+(i+.25)*(x1-x0)/n, x0+(i+.75)*(x1-x0)/n, y-.44, y-.2, z+1.18, z+1.29, 'pjs', 0, 9) for i in range(n)]
def appui(x0, x1, y=.1, z=9.24):   # l'appui des vitraux : la frise d'entrelacs
    lz(x0, x1, y-.12, y+.34, z, z+.12, 'pjs'); lz(x0, x1, y-.04, y+.3, z+.12, z+.80, 'pjc'); lz(x0, x1, y-.14, y+.36, z+.80, z+.94, 'pjs'); n = max(1, round((x1-x0)/.52))
    if not LOIN: [tube([(x0+(i+.5)*(x1-x0)/n+.20*math.cos(a), y-.055, z+.46+.24*math.sin(a)) for a in np.linspace(0, 2*pi, 11)], .035, 'pjs', 4, L=9) for i in range(n)]; [boule(x0+i*(x1-x0)/n, y-.05, z+.46, .07, 'pjs', (1, .7, 1.6), 6, 4) for i in range(1, n)]
def socle(x, y, z, h, w=.56, d=.5): lz(x-w+.02, x+w-.02, y-d+.02, y+d, z, z+h-.12, 'pjc'); bande(x-w-.08, x+w+.08, [(d-y, z), (d+.08-y, z+.03), (d+.08-y, z+.10), (d-y, z+.18), (d-y, z+h-.26), (d+.06-y, z+h-.20), (d+.12-y, z+h-.12), (d+.12-y, z+h), (0-y, z+h)], 'pjs')
def lettre(c, x, z, h, y):   # une lettre de pierre en relief
    w, e = h*.36, h*.095; b = lambda P: tube([(x+a*w, y-.06, z+q*h) for a, q in P], e, 'pjs', 6, L=9)
    if c == 'N': b([(-1, 0), (-1, 1)]); b([(-1, 1), (1, 0)]); b([(1, 0), (1, 1)])
    elif c == 'O': b([(1.15*math.cos(a), .5+.5*math.sin(a)) for a in np.linspace(0, 2*pi, 17)])
    elif c == 'R': b([(-1, 0), (-1, 1)]); b([(-1, 1), (.3, 1), (.85, .88), (.95, .74), (.8, .58), (.3, .48), (-1, .48)]); b([(.1, .48), (1, 0)])
    elif c == 'D': b([(-1, 0), (-1, 1)]); b([(-1, 1), (.1, 1), (.8, .82), (1.05, .5), (.8, .18), (.1, 0), (-1, 0)])
def pylone(c, w, zp, s, ys=-.95):   # un pylône : le socle, deux pilastres cannelés, la petite fenêtre, le médaillon, l'attique « NORD » et ses deux villes ; zp : le haut des pilastres
    x0, x1 = c-w/2, c+w/2; xp = w/2-1.12; xi = xp-.95; y = ys; bx(x0, x1, y+.55, 6, 0, zp+6.2, 'pj', 0, 6)
    for q in S2:
        x = c+q*xp; lz(x-1.12, x+1.12, y-.42, y+.6, 0, 3.5, 'pjc', 0, 5); bande(x-1.12, x+1.12, [(.42-y, 0), (.58-y, .02), (.58-y, .42), (.50-y, .52), (.42-y, .60)], 'pjs'); bande(x-1.16, x+1.16, [(.42-y, 3.3), (.52-y, 3.36), (.56-y, 3.52), (.40-y, 3.60), (0, 3.62)], 'pjs')
        LOIN or lz(x-.80, x+.80, y-.45, y-.40, .90, 3.0, 'pjs'); lz(x-1.02, x+1.02, y-.02, y+.6, 3.5, zp, 'pjc', 0, 5); pilastre(x, 1.72, 3.6, zp, y, .30)
    a, b = c-xi, c+xi; u = xi*.62; [lz(*sorted((c+q*u, c+q*xi)), y+.40, y+.62, 0, 7.6, 'pjc', 0, 4) for q in S2]; G.at(0, y+.55, 0).__enter__(); bas_vitre(c-u, c+u); G.st.pop(); entre(a, b, y+.42); lz(a, b, y+.36, y+.55, 7.55, 7.65, 'pjc')
    G.at(0, y+.40, 0).__enter__(); appui(c-1.0, c+1.0, .0); f = lambda x: 12.4+math.sqrt(max(0, .78**2-(x-c)**2)); G.at(0, -.30, 0).__enter__(); grille_v(c-.78, c+.78, 10.2, f, .44, 3, .55); G.st.pop(); archivolte(c, .78, 12.4, 10.2, [(0, -.12), (0, .10), (.06, .14), (.16, .14), (.22, .20), (.30, .20), (.32, 0)], 'pjs'); lz(c-.13, c+.13, -.30, 0, 13.1, 13.65, 'pjs'); bande(c-1.2, c+1.2, [(0, 13.7), (.12, 13.72), (.2, 13.86), (.2, 13.98), (0, 14.02)], 'pjs'); G.st.pop()
    zm = min(zp-2.9, 17.2); R = min(1.12, xi*.86); yy = y+.38   # le médaillon : la couronne, la tête de Mercure, les clous
    lathe_y0(c, yy, zm, [(R, 0), (R, .12), (R*.93, .20), (R*.84, .20), (R*.80, .12), (R*.80, .05), (R*.58, .04), (R*.56, .10), (R*.50, .10), (R*.48, .02), (0, .02)], 'pjs')
    if not LOIN: [boule(c+R*.69*math.cos(a), yy-.07, zm+R*.69*math.sin(a), R*.075, 'pjs', (1, .7, 1), 6, 4) for a in np.arange(18)*pi/9]
    boule(c, yy-.10, zm, R*.24, 'pjs', (.88, .8, 1.2), 12, 9); boule(c, yy-.12, zm+R*.18, R*.26, 'pjs', (1.05, .7, .62), 12, 7); boule(c, yy-.30, zm-R*.02, R*.05, 'pjs', (.7, 1, 1.5), 6, 4); [(boule(c+q*R*.27, yy-.08, zm+R*.32, R*.12, 'pjs', (1.5, .5, .7), 7, 5), boule(c+q*R*.25, yy-.07, zm-R*.10, R*.10, 'pjs', (.7, .7, 1.7), 7, 5)) for q in S2]
    lz(a, b, y+.30, y+.55, zm+R+.35, zm+R+.55, 'pjs'); LOIN or [cab(c+q*(xi-.22), zm+qq*R*.95, y+.52, .11) for q in S2 for qq in S2]
    # l'entablement, l'attique gravé, la corniche, les deux socles
    G.at(0, y-.32, 0).__enter__(); e0, e1 = x0-.05, x1+.05; bande(e0, e1, [(-.4, zp), (.04, zp+.02), (.04, zp+.34), (.10, zp+.36), (.10, zp+.62), (.22, zp+.74), (.28, zp+.86), (.36, zp+.92), (.36, zp+1.02), (-.4, zp+1.06)], 'pjs'); lz(e0, e1, 0, .9, zp+1.0, zp+3.5, 'pjc', 0, 5); [flanc_(e, -.0, 6, zp, zp+3.5, 'pjc', q) for e, q in ((e0, -1), (e1, 1))]
    lz(c-w*.40, c+w*.40, -.05, .02, zp+1.32, zp+3.06, 'pjs'); lz(c-w*.40+.10, c+w*.40-.10, -.055, .02, zp+1.42, zp+2.96, 'pjc'); [lettre('NORD'[i], c+(i-1.5)*w*.135, zp+1.72, .98, -.03) for i in range(4)]; [cab(c+q*w*.335, zp+2.2, -.055, .20) for q in S2]
    k = zp+3.5; bande(e0-.0, e1+.0, [(0, k), (.10, k+.03), (.14, k+.16), (.10, k+.22), (.10, k+.46), (.30, k+.58), (.36, k+.66), (.78, k+.74), (.82, k+.98), (.98, k+1.12), (.98, k+1.24), (-.5, k+1.32)], 'pjs')
    for e, q in ((e0, -1), (e1, 1)):   # le retour de la corniche
        P = [(0, k), (.10, k+.03), (.14, k+.16), (.10, k+.46), (.36, k+.66), (.78, k+.74), (.82, k+.98), (.98, k+1.12), (.98, k+1.24)]; nappe([[(e+q*d*(1 if j else 1), yq if j else -d, z) for j, yq in ((0, 0), (1, 6))] for d, z in P], 'pjs', vers=(q, 0, -.2), L=9); nappe([[(e, -d, z), (e+q*d, -d, z)] for d, z in P], 'pjs', vers=(0, -1, 0), L=9)
    if not LOIN: n = round((e1-e0)/.40); [_lz(e0+(i+.22)*(e1-e0)/n, e0+(i+.78)*(e1-e0)/n, -.30, -.08, k+.46, k+.62, 'pjs', 0, 9) for i in range(n)]
    lz(e0-.4, e1+.4, -.5, 6, k+1.2, k+1.7, 'pjc', 0, 5); zz = k+1.7
    for j, q in enumerate(S2): x = c+q*(w/2-1.35); socle(x, .15, zz, .95, .86, .74); st(*VT(s, zp, j), x, y-.32+.15, zz+.95, 4.3)
    G.st.pop(); return zz
def flanc_(x, y0, y1, z0, z1, m, s): nappe([[(x, y, z) for y in (y0, y1)] for z in (z0, z1)], m, vers=(s, 0, 0), L=4)
_nv = [0]
def VT(s, zp, j): _nv[0] += 1; return ([1, 5, 2, 6, 7, 4, 3, 5][_nv[0] % 8],)
def rampant(x0, z0, x1, z1, y=0., fond=4.):   # la corniche en pente du grand fronton, ses modillons
    P = [(0, 0), (.08, .04), (.10, .28), (.20, .32), (.20, .60), (.34, .72), (.40, .82), (.86, .92), (.90, 1.20), (1.06, 1.36), (1.06, 1.50), (-fond, 1.62)]; q = (x1 > x0)*2-1; X = [(x0, z0), (x1, z1)][::q]; nappe([[(x, y-d, z+h) for x, z in X] for d, h in P], 'pjs', vers=(0, -1, -.1), L=9)
    if not LOIN: n = round(abs(x1-x0)/.46); [(lambda t: _lz(x0+(x1-x0)*t-.13, x0+(x1-x0)*t+.13, y-.36, y-.18, z0+(z1-z0)*t+.56, z0+(z1-z0)*t+.78, 'pjs', 0, 9))((i+.5)/n) for i in range(n)]
def arche(cx, R, hs, nb, zb, z1f, x0, x1, clous, k, ordre):   # une grande baie : le mur sous la pente, l'archivolte à cabochons, les vitraux entre leurs meneaux de pierre, les villes debout devant, les colonnes du bas
    T = np.linspace(0, pi, F3(41, 23, 13)); C = [(cx+R*math.cos(t), hs+R*math.sin(t)) for t in T]; nappe([[(x, 0, z) for x, z in C], [(x, 0, z1f(x)) for x, z in C]], 'pj', vers=(0, -1, 0), L=2)
    for q in S2:
        a, b = sorted((cx+q*R, x1 if q > 0 else x0)); nappe([[(x, 0, z) for x in (a, b)] for z in (0, hs)], 'pj', vers=(0, -1, 0), L=2.6); nappe([[(x, 0, z) for x in (a, b)] if z else [(a, 0, z1f(a)), (b, 0, z1f(b))] for z in (0, 1)], 'pj', vers=(0, -1, 0), L=2.6) if False else G.add([(a, 0, hs), (b, 0, hs), (b, 0, z1f(b)), (a, 0, z1f(a))], [np.array([[0, 1, 2, 3]])], 'pj', L=2.6)
    bague(cx, R, hs, 9.3, 0, clous, k); nappe([[(x, y, z) for x, z in [(cx+R, 9.2)]+C+[(cx-R, 9.2)]] for y in (0, .62)], 'pjc', vers=(0, 0, -1), L=9)
    h_ = lambda x: hs+math.sqrt(max(0, R*R-(x-cx)**2)); L = 2*R/nb; e = .24 if R > 5 else .20; zt = 13.0
    for i in range(nb): a, b = cx-R+i*L+(e if i else 0), cx-R+(i+1)*L-(e if i < nb-1 else 0); grille_v(a, b, 10.18, lambda x: zt-.05, .46, 3, .62); cadre_v(a, b, 10.18, zt-.1); grille_v(a, b, zt+.5, h_, .46, 3, .66)
    for i in range(1, nb): x = cx-R+i*L; lz(x-e, x+e, -.02, .50, 10.1, h_(x)-.02, 'pjc'); lz(x-e*.5, x+e*.5, -.12, 0, zt+.5, h_(x)-.05, 'pjs')
    lz(cx-R, cx+R, -.10, .52, zt, zt+.5, 'pjs'); lz(cx-R, cx+R, -.16, .1, zt+.36, zt+.5, 'pjs'); appui(cx-R-.0, cx+R+.0, .0)
    for i in range(1, nb): x = cx-R+i*L; socle(x, -.42, 9.24, 1.05, .50, .46); st(ordre[(i-1) % len(ordre)], x, -.44, 10.29, 3.05)
    # le bas : les colonnes engagées
    w0, w1 = cx-R-1.1*k, cx+R+1.1*k; n = nb if nb > 3 else 3; p = (w1-w0)/n; entre(w0-.4, w1+.4, -.55); lz(w0-.4, w1+.4, -.52, .5, 7.55, 7.7, 'pjc'); lz(w0-.4, w1+.4, -.55, .3, 9.14, 9.26, 'pjs')
    for i in range(n): bas_vitre(w0+i*p+.42, w0+(i+1)*p-.42)
    for i in range(n+1): x = w0+i*p; lz(x-.44, x+.44, .10, .6, 0, 7.6, 'pjc'); col_dor(x, -.18, .47)
def masque(x, y, z, h):   # la clef : la console à volutes, la tête couronnée
    lz(x-h*.26, x+h*.26, y-.55, y+.2, z, z+h*.60, 'pjs'); bande(x-h*.32, x+h*.32, [(.55-y, z+h*.56), (.72-y, z+h*.60), (.74-y, z+h*.70), (0-y, z+h*.72)], 'pjs'); [lathe_y0(x+q*h*.20, y-.5, z+h*.44, [(h*.13, 0), (h*.13, .16), (h*.09, .20), (h*.05, .14), (0, .24)], 'pjs') for q in S2]
    boule(x, y-.55, z+h*.90, h*.19, 'pjs', (.86, .95, 1.2), F3(16, 10, 7), F3(12, 7, 5)); boule(x, y-.55-h*.185, z+h*.90, h*.035, 'pjs', (.8, 1, 1.6), 6, 4); [boule(x+q*h*.07, y-.55-h*.15, z+h*.955, h*.035, 'pjs', (1.4, .6, .6), 6, 4) for q in S2]; boule(x, y-.55-h*.165, z+h*.81, h*.035, 'pjs', (1.5, .6, .5), 6, 4)
    [boule(x+h*.21*math.sin(a), y-.50, z+h*.93+h*.22*math.cos(a), h*.075, 'pjs', nu=7, nv=5) for a in np.linspace(-2.1, 2.1, F3(13, 9, 6))]; lathe(x, y-.5, z+h*1.08, [(h*.20, 0), (h*.21, h*.03), (h*.20, h*.10), (0, h*.10)], 'pjs', F3(14, 9, 6), L=9); [lz(x+h*.2*math.sin(a)-h*.035, x+h*.2*math.sin(a)+h*.035, y-.5-h*.2*math.cos(a)-.03, y-.5-h*.2*math.cos(a)+.05, z+h*1.12, z+h*1.26, 'pjs') for a in np.linspace(-1.3, 1.3, 5)]
def centre():   # la grande arche, les pylônes, les arches latérales, les pylônes du bout, le fronton en pente
    XA, XB, XC, XD = 10.5, 17.9, 27.6, 35.0; Z0 = 27.0; pente = lambda x: Z0-.265*abs(x)
    arche(0, 7.6, 14.6, 7, 0, pente, -XA, XA, 25, 1.15, [4, 2, 6, 1, 3, 7]); [arche(s*(XB+XC)/2, 3.75, 13.4, 3, 0, pente, s*(XB+XC)/2-4.85, s*(XB+XC)/2+4.85, 15, .62, [5, 2] if s < 0 else [6, 4]) for s in S2]
    for s in S2: rampant(s*(XA+.3), pente(XA+.3)-1.0, 0, pente(0)-1.0, 0, 5); rampant(s*(XC+.3), pente(XC+.3)-1.0, s*(XB-.3), pente(XB-.3)-1.0, 0, 5)
    for s in S2:
        pylone(s*(XA+XB)/2, XB-XA, 20.4, s); pylone(s*(XC+XD)/2, XD-XC, 17.0, s)
        G.add([(s*x, y, z) for x, y, z in ((0, .5, Z0+.6), (XD, .5, pente(XD)+.4), (XD, 14, pente(XD)+.4), (0, 14, Z0+.6))], [np.array([[0, 1, 2, 3]] if s > 0 else [[3, 2, 1, 0]])], 'zinc2', L=3)
    masque(0, -.10, 22.0, 2.5); lz(-.85, .85, -1.0, 3, Z0+.2, Z0+1.0, 'pjc'); socle(0, -.1, Z0+.9, 2.1, 1.35, 1.0); st(0, 0, -.1, Z0+3.0, 5.6); lz(-.95, .95, -1.13, -1.0, Z0+1.55, Z0+2.35, 'pjs')
    # l'horloge et son cadre doré
    zc, y = 15.0, -.12; lathe_y0(0, y, zc, [(1.12, 0), (1.12, .14), (1.0, .22), (.92, .22), (.88, .10), (0, .10)], 'pjs'); lathe_y0(0, y-.10, zc, [(.86, 0), (.86, .10), (.80, .12), (.78, .03), (0, .03)], 'laiton_'); lathe_y0(0, y-.13, zc, [(.77, 0), (0, .01)], 'hor'); [boule(q*1.05, y-.08, zc-.95, .18, 'pjs', (1, .6, 1.5), 8, 5) for q in S2]; lz(-1.0, 1.0, y-.10, .2, zc-1.35, zc-1.05, 'pjs')
    if not LOIN: [_lz(.64*math.sin(a)-.022, .64*math.sin(a)+.022, y-.17, y-.13, zc+.64*math.cos(a)-.07, zc+.64*math.cos(a)+.07, 'nri', 0, 9) for a in np.arange(12)*pi/6]; tube([(0, y-.18, zc), (.32, y-.18, zc+.28)], .035, 'nri', 5, L=9); tube([(0, y-.19, zc), (-.09, y-.19, zc+.60)], .024, 'nri', 5, L=9); [boule(.96*math.cos(a), y-.22, zc+.96*math.sin(a), .055, 'pjs', nu=6, nv=4) for a in np.arange(24)*pi/12]
    # le drapeau, derrière Paris
    zf = Z0+3; tube([(.0, 1.6, zf-1), (.0, 1.6, zf+9.2)], .055, 'mat_', 6, L=9); boule(0, 1.6, zf+9.3, .11, 'laiton_', nu=8, nv=5)
    for i, m in enumerate(('dr1', 'dr2', 'dr3')): X = np.linspace(i*1.05, (i+1)*1.05, F3(8, 5, 3)); g = [[(.06+x, 1.6+.20*math.sin(x*2.6)*min(1, x), zf+9.0-1.95*v-.12*x*x*.35+.05*math.sin(x*3)) for x in X] for v in (0, .33, .66, 1)]; nappe(g, m, vers=(0, -1, 0), L=9); nappe(g, m, vers=(0, 1, 0), L=9)
def baie_h(c, w, z0, z1, y, nx, Z):   # une haute baie droite : le verre, ses montants et traverses bleu-vert
    lz(c-w, c+w, y, y+.03, z0, z1, 've', 0, 9)
    for k in range(nx+1): x = c-w+2*w*k/nx; lz(x-.06, x+.06, y-.12, y, z0, z1, 'ver', 0, 9)
    for z in Z: lz(c-w, c+w, y-.13, y, z-.06, z+.06, 'ver', 0, 9)
def aile(s):   # une aile : la colonnade du rez-de-chaussée et ses hautes grilles, l'étage aux petites fenêtres cintrées entre leurs pilastres, la corniche
    x0, x1 = 35.0, 61.8; n = 9; p = (x1-x0)/n; y = .5; bx(*sorted((s*x0, s*x1)), y+.6, 12, 0, 16.4, 'pj', 0, 6); entre(*sorted((s*x0, s*x1)), y-.75); lz(*sorted((s*x0, s*x1)), y-.75, y+.7, 7.55, 7.66, 'pjc', 0, 5); lz(*sorted((s*x0, s*x1)), y-.7, y+.7, 9.15, 9.3, 'pjs', 0, 5)
    for i in range(n):
        c = s*(x0+(i+.5)*p); G.at(0, y, 0).__enter__(); bas_vitre(c-p/2+.52, c+p/2-.52); [lz(*sorted((c+q*(p/2-.52), c+q*p/2)), .15, .62, 0, 7.6, 'pjc', 0, 4) for q in S2]
        R = .82; hs = 12.35; mur_arc(c-p/2, c+p/2, 9.2, 14.9, c, R, hs, 'pj', .45, 10.25, L=2.6); f = lambda x: hs+math.sqrt(max(0, R*R-(x-c)**2)); grille_v(c-R, c+R, 10.25, f, .42, 3, .55); archivolte(c, R, hs, 10.25, [(0, 0), (0, .08), (.06, .14), (.18, .14), (.24, .20), (.32, .20), (.34, 0)], 'pjs'); lz(c-.12, c+.12, -.30, 0, hs+R-.05, hs+R+.55, 'pjs'); appui(c-R-.3, c+R+.3, -.02); LOIN or [cab(c+q*1.12, 14.1, -.0, .13) for q in S2]; G.st.pop()
    for i in range(n+1):
        c = s*(x0+i*p+(.45 if i == 0 else -.45 if i == n else 0)); col_dor(c, y-.62, .47); G.at(0, y, 0).__enter__(); lz(c-.40, c+.40, -.34, 0, 9.3, 10.2, 'pjc'); lz(c-.29, c+.29, -.24, 0, 10.2, 14.5, 'pjc'); bande(c-.36, c+.36, [(.24, 10.18), (.34, 10.2), (.34, 10.34), (.26, 10.44)], 'pjs'); bande(c-.36, c+.36, [(.24, 14.0), (.30, 14.04), (.27, 14.16), (.38, 14.40), (.40, 14.56), (0, 14.6)], 'pjs'); [LOIN or lathe_y0(c+q*.30, -.24, 14.28, [(.13, 0), (.13, .10), (.07, .13), (0, .15)], 'pjs') for q in S2]; G.st.pop()
    G.at(0, y, 0).__enter__(); ent(*sorted((s*x0, s*x1)), 14.9, 1.7, -.08, .9); a, b = sorted((s*x0, s*x1)); lz(a, b, -.1, 3, 16.5, 17.0, 'pjc', 0, 5); LOIN or [cab(s*(x0+(i+.5)*p), 15.72, -.17, .16) for i in range(n)]; G.st.pop(); G.add([(a, y, 17), (b, y, 17), (b, 12, 18.6), (a, 12, 18.6)], [np.array([[0, 1, 2, 3]])], 'zinc2', L=3)
def pavillon(s):   # le pavillon d'angle : une arche à cabochons et ses deux villes, les pilastres jumelés, le fronton
    c, w = s*70.6, 8.8; zp = 17.4; pente = lambda x: 21.6-.30*abs(x-c); bx(c-w, c+w, .75, 14, 0, zp+.8, 'pj', 0, 6); arche(c, 3.75, 13.0, 3, 0, lambda x: zp+.6, c-w, c+w, 15, .62, [1, 3] if s < 0 else [7, 2])
    for q in S2:
        for x in (5.55, 7.75): x = c+q*x; lz(x-.92, x+.92, -1.0, .1, 0, 3.2, 'pjc', 0, 5); bande(x-.96, x+.96, [(1.0, 3.0), (1.08, 3.05), (1.12, 3.2), (.6, 3.3)], 'pjs'); lz(x-.82, x+.82, -.62, .1, 3.2, zp, 'pjc', 0, 5); pilastre(x, 1.35, 3.25, zp, -.60, .24)
    ent(c-w, c+w, zp, 2.4, -.85, 1.1); lz(c-w, c+w, -.85, .5, zp+.2, zp+2.3, 'pjc', 0, 5); fronton(c-w, c+w, zp+2.4, 3.6, -.85, 1.0); [nappe([[(c+q*w, y, zp+2.4), (c, y, zp+6.8)] for y in (-.4, 13)], 'zinc2', vers=(0, 0, 1), L=3) for q in S2]; socle(c, -.6, zp+6.2, 1.2, .8, .7); [urne(c+q*(w-.7), -.6, zp+2.5, 1.2) for q in S2]; urne(c, -.6, zp+7.4, 1.3)
    lathe_y0(c, -.85, zp+3.8, [(1.0, 0), (1.0, .14), (.8, .2), (.74, .1), (0, .18)], 'pjs'); [rinceau(c+q*2.6, zp+3.25, -.85, .60, q, .3) for q in S2]
def gare_():
    G.objet(N('p_gnC')); centre()
    for s, n in ((-1, 'p_gnG'), (1, 'p_gnD')): G.objet(N(n)); aile(s); pavillon(s)
_lz = lz
def lz(x0, x1, y0, y1, z0, z1, m, b=0, L=5): _lz(x0, x1, y0, y1, z0, z1, m, 0, max(L or 5, 5))
def pilastre(x, w, z0, z1, y=0, e=.24):   # le pilastre ionique : la base à bourrelets, le fût creusé de cannelures, le chapiteau à volutes et sa guirlande
    b = 1.55 if w > 1.5 else 1.2; P = [(e+.16, 0), (e+.18, .10), (e+.10, .20)]; n = 5
    for i in range(n): z = .22+(b-.42)*i/n; h = (b-.42)/n; P += [(e+.06, z), (e+.15-.012*i, z+h*.30), (e+.15-.012*i, z+h*.70), (e+.05, z+h*.97)] if not LOIN else [(e+.13-.012*i, z+h*.5)]
    P += [(e+.10, b-.16), (e+.10, b-.06), (e, b)]; bande(x-w/2-.10, x+w/2+.10, [(d-y, z0+z) for d, z in P], 'pjc'); r = w*.255; zc_ = z1-r*2.2; m = 7 if w > 1.5 else 5
    if LOIN: X = [(x-w/2, .0), (x+w/2, .0)]
    else:
        X = [(x-w/2, 0)]; q = w*.93/m; [X.extend([(x-w*.465+(i+u)*q, d) for u, d in ((.10, 0), (.16, .055), (.34, .115), (.5, .13), (.66, .115), (.84, .055), (.90, 0))]) for i in range(m)]; X.append((x+w/2, 0))
    nappe([[(a, y-e+d*f, z) for a, d in X] for z, f in ((z0+b, .1), (z0+b+.18, 1), (zc_-.20, 1), (zc_, .1))], 'pjc', vers=(0, -1, 0), L=9); [flanc_(x+s*w/2, y-e, y+.1, z0+b, z1, 'pjc', s) for s in S2]
    bande(x-w/2-.03, x+w/2+.03, [(e-y, zc_), (e+.07-y, zc_+.03), (e+.07-y, zc_+.10), (e+.01-y, zc_+.14), (e+.02-y, z1-r*1.15), (e+.16-y, z1-r*.75), (e+.16-y, z1-.30)], 'pjs'); bande(x-w/2-r*.55, x+w/2+r*.55, [(e-y, z1-.32), (e+.24-y, z1-.30), (e+.28-y, z1-.18), (e+.34-y, z1-.14), (e+.34-y, z1), (-y, z1)], 'pjs')
    for s in S2:
        xv, zv, yv = x+s*(w/2-r*.10), z1-.32-r*.92, y-e-.10; lathe_y0(xv, yv, zv, [(r, 0), (r, .10), (r*.90, .15), (r*.80, .10), (0, .10)], 'pjs'); LOIN or tube([(xv+s*r*(.80*(1-.82*t))*math.cos(pi/2+t*4.4*pi), yv-.12, zv+r*(.80*(1-.82*t))*math.sin(pi/2+t*4.4*pi)) for t in np.linspace(0, 1, 30)], .052 if w > 1.5 else .04, 'pjs', 5, L=9); boule(xv, yv-.13, zv, r*.17, 'pjs', (1, .8, 1), 8, 5)
    if LOIN: return
    n = 5 if w > 1.5 else 3; [boule(x+(i-(n-1)/2)*w*.13, y-e-.13, z1-r*.98, w*.055, 'pjs', (.9, .7, 1.35), 7, 5) for i in range(n)]; [boule(x+(t-.5)*w*.74, y-e-.14, zc_+.42*r-.30*math.sin(pi*t)*r*1.6+.12, .075+.055*math.sin(pi*t), 'pjs', (1.15, .8, 1), 7, 5) for t in np.linspace(0, 1, 11)]; boule(x, y-e-.36, z1-.17, .13, 'pjs', (1.2, .7, 1.1), 8, 5)
def balus(x0, x1, y, z, h):
    lz(x0, x1, y-.18, y+.18, z, z+h*.18, 'pjc', 0, L=9); lz(x0, x1, y-.20, y+.20, z+h*.84, z+h, 'pjc', 0, L=9); n = max(1, round((x1-x0)/F_(.52, 1.2))); [lathe(x0+(i+.5)*(x1-x0)/n, y, z+h*.18, [(.10, 0), (.11, h*.30), (.05, h*.56), (.09, h*.66)], 'pjc', F_(6, 4), L=9) for i in range(n)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; gare_()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': MOB or print('PLACES', PLACES); finition('gareN', sols={}, r_l=.08, clair=.14)

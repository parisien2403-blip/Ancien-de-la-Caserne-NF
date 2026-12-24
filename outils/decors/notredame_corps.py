# Notre-Dame de Paris, le corps de la cathédrale en 1990 : la travée de la nef et son arc-boutant, le croisillon et sa grande rose, le chevet, les toits de plomb, la flèche de Viollet-le-Duc
#   python notredame_corps.py <dossier> [échantillons] [leger|compte]     Repère : x vers le sud (0 = l'axe), y vers le chevet (0 = le nu de la façade), z en haut
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *
import gothique
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); TMP = os.environ.get('TMPDIR', '/tmp')+'/notredame_corps.pkl'
mat('plomb', '#97a1a9', tex='taille', ech=1.6); mat('plomb2', '#98a2aa', tex='taille', ech=3.); mat('cuivre', '#7d9c8c', tex='taille', ech=1.6); mat('dore', '#c09a3a')
Lf = (lambda a, b: b if LEGER else a)
def dans(nom): return type('D', (), {'__enter__': lambda s: (setattr(s, 'c', G.cur), G.objet(nom)), '__exit__': lambda s, *a: setattr(G, 'cur', s.c)})()
def vitre(o, zb, y, nom, k=0):   # le verre d'une lancette : panneaux de couleur sertis, bordure rouge
    with dans(nom):
        plein(o, y+.03, 'noir', zb); H_ = o.som()-.1; w = o.hw-.05; n = max(2, round((o.hs-zb)/Lf(.7, 1.9))); Z = np.linspace(zb+.04, o.hs, n+1)
        for i, (a, b) in enumerate(zip(Z, Z[1:])):
            for x0, x1, c in ((-w, -w*.72, 'v1'), (w*.72, w, 'v1'), (-w*.69, 0, ('v0', 'v5', 'v4')[(i+k) % 3]), (0, w*.69, ('v5', 'v0', 'v0')[(i+k) % 3])): nappe([[(o.cx+x0, y, z), (o.cx+x1-.012, y, z)] for z in (a+.015, b-.015)], c, vers=(0, -1, 0))
            if not LEGER:   # le médaillon : son filet d'or, son fond, la petite scène
                for q, (r1, r0, c) in enumerate(((1, .84, 'v2'), (.80, .34, ('v1', 'v3', 'v1', 'v5')[(i+k) % 4]), (.30, .02, ('v7', 'v2')[(i+k) % 2]))): nappe([[(o.cx+r*w*.52*math.cos(t), y-.004, (a+b)/2+r*min(w*.52, (b-a)*.44)*math.sin(t)) for t in np.linspace(0, 2*pi, 11)] for r in (r1, r0)], c, vers=(0, -1, 0))
        plein(Og(o.cx, o.hs, o.hw-.06, o.c), y, 'v0', o.hs, 0, rang=2)
def rosette(x, z, R, y, nom, n=6):   # le petit cercle à lobes au-dessus des lancettes
    cercle(R, y, R*.13, x=x, z=z, n=Lf(30, 22), seg=6); [cercle(R*.30, y+.02, R*.07, x=x+R*.55*math.cos(a), z=z+R*.55*math.sin(a), n=11, seg=4) for a in np.arange(n)*2*pi/n+pi/2] if not LEGER else 0
    with dans(nom): nappe([[(x+r*math.cos(t), y+.06, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, 13)] for r in (R, R*.5, .01)], 'v1', vers=(0, -1, 0))
def fenetre(cx, zb, hs, hw, c, nom, y=0, prof=.62, k=0, gable=0):   # la grande fenêtre : ébrasement mouluré, deux lancettes, une rosette, le gâble et ses crochets
    o = Og(cx, hs, hw, c); bande(o, [(.30, y), (.26, y+.10), (.12, y+.14), (.10, y+prof*.5), (0, y+prof*.58), (0, y+prof)], 'taille', 10, zb)
    for off, dy, r in ((.30, -.03, .08), (.11, .16, .06)): tore(o, off, y+dy, r, 'sculpte', 10, zb+.05, 6)
    Y = y+prof-.10; R = hw*.42; zr = o.som()-R*1.75; L_ = [Og(cx+s*hw/2, min(hs, zr-R*1.35)-.1, hw/2-.07, .28) for s in (-1, 1)]; plein(o, Y+.06, 'abri', L_[0].hs-.0)
    for i, l in enumerate(L_): tore(l, .02, Y, .055, 'sculpte', 5, zb, 4); vitre(l, zb, Y+.02, nom, k+i)
    col(cx, Y-.02, zb, L_[0].hs, .07, seg=7); rosette(cx, zr, R, Y, nom, 5); nappe([[(cx-hw-.3, y-e, z), (cx+hw+.3, y-e, z)] for e, z in ((0, zb-.32), (.16, zb-.22), (.16, zb-.12), (-prof, zb+.05))], 'taille')
    if gable:
        za = o.som(.3)-.35; zt = o.som()+gable; xb = hw+.75; zs = hs+.15
        for s in (-1, 1): nappe([[(cx+s*xb*(1-t), y-e, zs+(zt-zs)*t+h) for t in np.linspace(0, 1, 5)] for e, h in ((0, -.12), (.13, -.08), (.18, .06), (.08, .13), (-.25, .13))], 'taille', vers=(s*.6, -.6, .6)); [crochet(cx+s*xb*(1-t), y-.06, zs+(zt-zs)*t+.1, (s*.7, -.25, .3), .22) for t in np.linspace(.08, .9, Lf(8, 5))]
        lathe(cx, y-.02, zt+.05, [(.07, 0), (.07, .3), (.17, .38), (.12, .48), (.05, .55), (.05, .75), (.11, .84), (0, 1.0)], 'sculpte', 8); n = 9
        nappe([[(cx+xb*x, y-.0, zz(x)) for x in np.linspace(-1, 1, 2*n+1)] for zz in (lambda x: min(o.haut(cx+xb*x, .3) if abs(xb*x) < hw+.3 else zs, zs+(zt-zs)*(1-abs(x))), lambda x: zs+(zt-zs)*(1-abs(x)))], 'taille', vers=(0, -1, 0)); cercle(.26, y-.03, .05, x=cx, z=zt-1.05, n=16, seg=5)
    return o
def pinacle(x, y, z, r, h, m='sculpte', carre=1):   # le clocheton : ses quatre petits gâbles, sa flèche à crochets, son fleuron
    lathe(x, y, z, [(r*1.05, 0), (r*1.05, h*.05), (r*.92, h*.06), (r*.92, h*.30), (r*1.12, h*.32), (r*1.12, h*.35), (r*.80, h*.38), (r*.10, h*.93), (r*.10, h*.94)], m, 8); boule(x, y, z+h*.95, r*.26, m, (1, 1, .8), 7, 5); boule(x, y, z+h, r*.13, m, (1, 1, 1.5), 6, 4)
    for a in np.arange(4)*pi/2: X, Y = x+r*1.0*math.cos(a), y+r*1.0*math.sin(a); lathe(X, Y, z+h*.22, [(r*.20, 0), (r*.24, h*.10), (r*.02, h*.24)], m, 5)
    for a in np.arange(4)*pi/2+pi/4: [crochet(x+(r*.80-(r*.70)*t)*math.cos(a), y+(r*.80-r*.70*t)*math.sin(a), z+h*(.38+.55*t), (math.cos(a), math.sin(a), .1), r*.34) for t in np.linspace(.05, .85, Lf(5, 2))]
def murR(x, z0, z1, l0, l1, arcs=(), m='mur'):   # un mur dont le dehors regarde vers +x : on travaille dans son plan
    return G.at(x, 0, 0, rz=pi/2)
def culee(w=.75, x0=16.2, x1=19.1, haut=25.2):   # la pile de l'arc-boutant et son clocheton
    for a, b, z0, z1 in ((x0-.3, x1+.35, 0, 1.0), (x0-.3, x1, 1.0, 12.2), (x0+.1, x1-.35, 12.2, 19.0), (x0+.3, x1-.7, 19.0, haut)):
        nappe([[(x, y, z) for x, y in ((a, -w), (b-.0, -w), (b, -w*.0), (b, w), (a, w))] for z in np.linspace(z0, z1, max(2, round((z1-z0)/Lf(1.8, 4))))], 'mur', ferme=True, vers='dehors')
    for x, z, e in ((x1, 1.0, .35), (x1, 12.2, .35), (x1-.35, 19.0, .35)): nappe([[(x+(e if z == 1. else .10), y, z-.05) for y in (-w-.08, w+.08)], [(x-e, y, z+.75) for y in (-w-.08, w+.08)]], 'taille', vers=(1, 0, 1)); nappe([[(x0-.2, y, z+k) for y in (-w-.0, w)] for k in (0,)]*2, 'taille') if 0 else 0
    [bx(x0-.35, x1+.12, s*w-.06, s*w+.06, 11.75, 11.95, 'taille', .03) for s in (-1, 1)]; xm = (x0+.3+x1-.7)/2; hx = (x1-.7-x0-.3)/2
    bx(x0+.15, x1-.55, -w-.15, w+.15, haut-.1, haut+.12, 'taille', .05)
    for s in (-1, 1):   # le tabernacle : deux gâbles, une statue dans sa niche
        o = Og(0, haut+1.5, w*.62, .3)
    with G.at(xm, 0, 0): pinacle(0, 0, haut+.1, .86, 6.6); [col(a*hx, b*w, haut+.1, haut+1.9, .09, seg=6) for a in (-1, 1) for b in (-1, 1)] if not LEGER else 0
    with G.at(x1-.32, 0, 0, rz=pi/2): console(0, 0, 14.6, .28); pose('p_roi' if LEGER else 'roi3', 0, -.02, 14.6, 2.1, 'statue'); dais(0, -.02, 16.8, .40)
    with G.at(x1-.05, 0, 11.4, rz=pi/2): pose('gargouille_', 0, 0, 0, 1.7, 'chimere', rx=.14)
    with G.at(x1-.75, 0, 24.3, rz=pi/2): pose('gargouille_', 0, 0, 0, 1.5, 'chimere', rx=.14)
def volee(xa, za, xb, zb, w=.36):   # l'arc-boutant : de la pile (xa, za) au mur (xb, zb), l'intrados en quart de cercle, le chaperon et ses crochets
    n = Lf(9, 5); T = np.linspace(0, 1, n+1); H = lambda t: za+.9+(zb+.55-za-.9)*t; B = lambda t: za-2.6+(zb-1.0-za+2.6)*math.sin(t*pi/2)**.85; X = lambda t: xa+(xb-xa)*t
    for s in (-1, 1): nappe([[(X(t), s*w, B(t)+(H(t)-B(t))*k) for t in T] for k in (0, .5, 1)], 'mur2', vers=(0, s, 0)); LEGER or tube([(X(t), s*w, B(t)+.05) for t in T], .06, 'sculpte', 4)
    nappe([[(X(t), y, B(t)) for t in T] for y in (-w, w)], 'mur2', vers=(0, 0, -1)); nappe([[(X(t), y, H(t)+h) for t in T] for y, h in ((-w-.1, -.10), (-w-.1, .06), (0, .22), (w+.1, .06), (w+.1, -.10))], 'taille', vers=(0, 0, 1)); [crochet(X(t), 0, H(t)+.2, (.6, 0, .4), .24) for t in np.linspace(.1, .9, Lf(8, 4))]
def verriere(l, nom, x=7.4, k=0, hw=1.95):   # le mur haut : la fenêtre, la corniche à crochets, la balustrade
    with G.at(x, 0, 0, rz=pi/2):
        o = fenetre(l/2, 21.6, 27.3, hw, 1.15, nom, prof=.36, k=k); perce(0, l, 19.4, 33.0, 0, [(o, .3, 21.6)]); nappe([[(q, -e, 32.2+h) for q in np.linspace(0, l, 4)] for e, h in ((0, 0), (.10, .05), (.14, .28), (.42, .62), (.52, .68), (.52, 1.0), (-.4, 1.05))], 'taille'); [crochet(q, -.16, 32.32, (0, -1, 0), .26) for q in np.arange(.3, l, Lf(.62, 1.24))]; balustrade(0, l, -.36, 33.2, 1.0, .62)
def contre(x=7.4, z0=19.4):   # la colonne engagée qui reçoit l'arc-boutant, sa gargouille
    bx(x-.1, x+.62, -.5, .5, z0, 31.6, 'mur', .04, L=2.4); nappe([[(x+.72, y, 31.5) for y in (-.56, .56)], [(x, y, 32.3) for y in (-.56, .56)]], 'taille', vers=(1, 0, 1)); [col(x+.68, y, z0+.3, 26.6, .10, seg=7) for y in (-.3, .3)] if not LEGER else 0
    with G.at(x+.5, 0, 32.75, rz=pi/2): pose('gargouille_', 0, 0, 0, 1.55, 'chimere', rx=.12)
# ================================================================== la travée (6,2 m), côté sud ; retournée pour le nord
G.objet('travee'); T_ = 6.2; NV = 'verre_t'; culee(); volee(16.7, 23.2, 8.0, 30.2); contre()
with G.at(16.2, 0, 0, rz=pi/2):   # la chapelle : sa grande fenêtre sous gâble, le soubassement
    o = fenetre(T_/2, 2.7, 7.1, 1.70, 1.1, NV, k=1, gable=2.7); perce(.6, T_-.6, 0, 11.7, 0, [(o, .3, 2.7)]); nappe([[(x, -e, z) for x in (.6, 3.1, T_-.6)] for e, z in ((.22, 0), (.22, .85), (.05, 1.05), (0, 1.1))], 'taille'); nappe([[(x, -e, 11.3+h) for x in (.6, 3.1, T_-.6)] for e, h in ((0, 0), (.08, .03), (.12, .16), (.34, .38), (.34, .60), (-.5, .64))], 'taille'); [crochet(x, -.12, 11.36, (0, -1, 0), .2) for x in np.arange(.9, T_-.7, Lf(.55, 1.1))]; balustrade(.7, T_-.7, -.18, 11.9, 1.0, .56)
nappe([[(x, y, z) for y in (0, T_)] for x, z in ((16.0, 11.95), (12.0, 13.4))], 'plomb2', vers=(0, 0, 1))
with G.at(11.8, 0, 0, rz=pi/2):   # la tribune
    o = fenetre(T_/2, 14.4, 16.5, 1.25, .5, NV, k=2); perce(0, T_, 13.2, 18.9, 0, [(o, .3, 14.4)]); nappe([[(x, -e, 18.6+h) for x in (0, 3.1, T_)] for e, h in ((0, 0), (.12, .04), (.3, .3), (.3, .5), (-.3, .52))], 'taille'); balustrade(0, T_, -.12, 19.1, .9, .62)
    bx(-.45, .45, -.55, .1, 12.5, 18.6, 'mur', .04, L=2.4)
nappe([[(x, y, z) for y in np.linspace(0, T_, 3)] for x, z in ((11.6, 19.1), (7.3, 20.9))], 'plomb2', vers=(0, 0, 1)); [tube([(11.6, y, 19.14), (7.3, y, 20.94)], .04, 'plomb2', 4) for y in np.arange(.4, T_, Lf(.7, 1.4))]
verriere(T_, NV)
# ================================================================== le croisillon sud (le portail Saint-Étienne, la claire-voie, la rose de 13 m), retourné pour le nord
G.objet('croisillon'); CY, XC, HC = 55.8, 17.3, 7.8; NC = 'verre_c'
def rosace(z0, R, y, nom, m='sculpte'):
    f = R/5.6; P = lambda r, a: (r*f*math.cos(a), y, z0+r*f*math.sin(a)); n1 = Lf(9, 6)
    for r, e in ((5.45, .13), (5.2, .08), (3.0, .10), (.72, .10)): cercle(r*f, y, e*f, z=z0, n=72 if r > 2 else 28)
    for i in range(12): a = i*pi/6; tube([P(.78, a), P(.92, a), P(2.15, a), P(2.3, a)], [.11*f, .065*f, .065*f, .11*f], m, 6); tube([P(2.3+.48*math.sin(pi*v)**.7, a+pi/6*v) for v in np.linspace(0, 1, n1)], .062*f, m, 6); cercle(.18*f, y, .04*f, x=2.74*f*math.cos(a), z=z0+2.74*f*math.sin(a), n=14, seg=5)
    for i in range(24): a = i*pi/12+pi/24; tube([P(3.08, a), P(3.2, a), P(4.45, a), P(4.58, a)], [.10*f, .06*f, .06*f, .10*f], m, 6); tube([P(4.58+.36*math.sin(pi*v)**.7, a+pi/12*v) for v in np.linspace(0, 1, n1)], .058*f, m, 6); cercle(.20*f, y, .04*f, x=4.98*f*math.cos(a+0), z=z0+4.98*f*math.sin(a), n=14, seg=5)
    with dans(nom):
        def sec(r0, r1, a0, a1, c): g = .012; nappe([[(r*f*math.cos(a), y+.10, z0+r*f*math.sin(a)) for a in np.linspace(a0+g/max(r, .3), a1-g/max(r, .3), 3)] for r in (r0+g, r1-g)], c, vers=(0, -1, 0))
        for n, off, L_ in ((12, 0, ((.05, .70, 1, 'v2'), (.78, 1.2, 2, 'v0 v5'), (1.2, 1.32, 1, 'v2'), (1.32, 1.95, 3, 'v1 v0 v1'), (1.95, 2.95, 2, 'v0 v4'))), (24, pi/24, ((3.08, 3.4, 2, 'v0 v1'), (3.4, 3.5, 1, 'v2'), (3.5, 4.1, 3, 'v5 v1 v5'), (4.1, 4.2, 1, 'v2'), (4.2, 4.65, 2, 'v0 v4'), (4.65, 5.4, 3, 'v0 v1 v0')))):
            for i in range(n): a = i*2*pi/n+off; q = 2*pi/n; [[sec(r0, r1, a+q*j/k, a+q*(j+1)/k, c.split()[(j+(i % 2 if k > 1 else 0)) % len(c.split())]) for j in range(k)] for r0, r1, k, c in L_]
        nappe([[(r*math.cos(t), y+.12, z0+r*math.sin(t)) for t in np.linspace(0, 2*pi, 41)] for r in (5.6*f, .01)], 'noir', vers=(0, -1, 0))
with G.at(XC, CY, 0, rz=pi/2):
    ZR, RR_ = 22.4, 5.6; T = np.linspace(0, 2*pi, 65); ca = [(HC*np.clip(1.5*math.cos(t), -1, 1), np.clip(1.5*math.sin(t), -1, 1)) for t in T]
    nappe([[(RR_*1.06*math.cos(t)*(1-k)+x*k, 0, (ZR+RR_*1.06*math.sin(t))*(1-k)+(ZR+(z*(32.2-ZR) if z > 0 else z*(ZR-16.2)))*k) for t, (x, z) in zip(T, ca)] for k in (0, .33, .66, 1)], 'mur', vers=(0, -1, 0))
    nappe([[(R*math.cos(t), y, ZR+R*math.sin(t)) for t in np.linspace(0, 2*pi, Lf(65, 41))] for R, y in ((5.94, 0), (5.94, -.22), (5.80, -.30), (5.70, -.06), (5.66, .10), (5.55, .20), (5.52, .46))], 'sculpte'); [crochet(6.05*math.cos(t), -.1, ZR+6.05*math.sin(t), (.4*math.cos(t), -.8, .4*math.sin(t)-.2), .22) for t in np.linspace(0, 2*pi, Lf(49, 25))[:-1]]; rosace(ZR, 5.6, .30, NC)
    for i in range(9):   # la claire-voie de lancettes sous la rose
        l = Og(-HC+1.0+(i+.5)*(2*HC-2)/9, 14.4, (2*HC-2)/18-.10, .32); tore(l, .04, -.02, .075, 'sculpte', 8, 10.95, 5); vitre(l, 10.95, .22, NC, i); bande(l, [(.05, 0), (0, .10), (0, .30)], 'taille', 8, 10.95)
    perce(-HC, HC, 10.4, 16.3, 0, [(Og(-HC+1.0+(i+.5)*(2*HC-2)/9, 14.4, (2*HC-2)/18-.10, .32), .05, 10.95) for i in range(9)], 'taille'); nappe([[(x, -e, z) for x in np.linspace(-HC, HC, 6)] for e, z in ((0, 16.1), (.2, 16.25), (.2, 16.4), (0, 16.5))], 'taille')
    # le portail, ses voussures, son tympan (la vie de saint Étienne), son grand gâble
    o = Og(0, 4.5, 1.95, 1.2); n = 4; t = .36; pr = []
    for k in range(n): pr += [(k*t, -.1-k*.32), (k*t+t*.8, -.1-k*.32), (k*t+t, -.1-k*.32-.1), (k*t+t, -.1-(k+1)*.32)]
    bande(o, pr, 'abri', 10, 1.6); [tore(o, k*t, -.08-k*.32, .06, 'sculpte', 10, 1.6, 6) for k in range(n+1)]; plein(o, -.02, 'abri', 4.5)
    for k in range(n):
        R = 1.95+(k+.46)*t+1.2; tm = math.acos(1.2/R); m = int((R*tm-.2)/.68)
        for i in range(m): th = tm*(i+.15)/m; [pose(('p_ange', 'p_ap', 'p_roi', 'p_priant')[k], s*(-1.2+R*math.cos(th)), -.1-k*.32-.1, 4.5+R*math.sin(th), .56, 'statue', ry=-s*(th+.14/R)) for s in (-1, 1)]
    for z, N_, h in ((4.55, 9, .72), (5.4, 7, .72), (6.25, 3, .95)): X_ = np.linspace(-1, 1, N_)*(-1.2+math.sqrt(3.15**2-(z-4.5)**2)-.22); [pose(('p_ap', 'p_priant', 'p_roi', 'p_ange')[i % 4], x, -.14, z, h, 'statue', rz=(i % 3-1)*.4) for i, x in enumerate(X_)]; bx(-abs(X_[0])-.2, abs(X_[0])+.2, -.26, 0, z-.09, z, 'sculpte', .02)
    for s in (-1, 1):
        for i in range(3): x, y = s*(2.15+i*.42), -.32-i*.36; console(x, y-.08, 1.85, .16); pose(f'apotre{(i+(s>0)*2) % 5}', x, y-.08, 1.85, 1.85, 'statue', rz=-s*.7); dais(x, y-.08, 3.78, .24)
        nappe([[(s*(1.95+u*1.45), -.18-u*1.28-e, z) for u in (0, .5, 1)] for z, e in ((0, .12), (.3, .12), (.36, 0), (1.55, 0), (1.62, .1), (1.75, .1), (1.78, 0))], 'taille', vers=(-s, -1, 0)); bx(*sorted((s*.06, s*1.9)), .02, .14, .03, 4.4, 'bois', .02, L=6); [bx(*sorted((s*.1, s*1.86)), -.01, .02, z-.05, z+.05, 'fer', .01) for z in (.8, 2.2, 3.6)]
    pose('apotre4', 0, -.25, 1.4, 2.4, 'statue'); bx(-.22, .22, -.45, .1, 0, 1.4, 'taille', .04); bx(-.12, .12, -.05, .1, 1.4, 4.45, 'taille', .03); wf = -1.38; XB = 3.6
    perce(-XB, XB, 0, 8.4, wf, [(o, n*t, 0)], 'mur'); [nappe([[(s*XB, y, z) for y in (wf, 0)] for z in (0, 4, 8.4)], 'mur', vers=(s, 0, 0)) for s in (-1, 1)]; nappe([[(x, y, z) for x in (-XB, 0, XB)] for y, z in ((wf, 8.4), (0, 8.8))], 'taille', vers=(0, -.3, 1))
    zt = 13.4
    for s in (-1, 1): nappe([[(s*(XB+.1)*(1-u), wf-e, 7.1+(zt-7.1)*u+h) for u in np.linspace(0, 1, 7)] for e, h in ((0, -.16), (.16, -.1), (.22, .06), (.1, .16), (-.3, .16))], 'taille', vers=(s*.6, -.6, .6)); [crochet(s*(XB+.1)*(1-u), wf-.08, 7.2+(zt-7.1)*u, (s*.7, -.2, .3), .3) for u in np.linspace(.06, .92, Lf(11, 6))]; pinacle(s*(XB+.35), wf+.3, 6.6, .42, 5.2)
    mur(-XB-.1, XB+.1, 7.6, 10.6, .02, 'mur'); nappe([[(XB*x, wf-.07, (max(o.haut(XB*x, n*t) if abs(XB*x) < 1.95+n*t else 4.5, 7.0) if k == 0 else 0)+(k and max(7.0, 7.1+(zt-7.1)*(1-abs(x))))) for x in np.linspace(-1, 1, 25)] for k in (0, 1)], 'taille', vers=(0, -1, 0)); cercle(.55, wf-.04, .09, z=10.6, n=26); [cercle(.2, wf-.04, .05, x=.30*math.cos(a), z=10.6+.30*math.sin(a), n=12, seg=5) for a in np.arange(3)*2*pi/3+pi/2]; pinacle(0, wf, zt, .2, 1.9)
    for s in (-1, 1):   # les gâbles aveugles et les statues de part et d'autre, les contreforts d'angle, leurs clochetons
        perce(*sorted((s*XB, s*(HC-.2))), 0, 10.5, 0, [(Og(s*5.55, 6.2, 1.25, .9), 0, 2.2)]); a_ = Og(s*5.55, 6.2, 1.25, .9); plein(a_, .5, 'abri', 2.2); bande(a_, [(0, 0), (0, .5)], 'taille', 8, 2.2); tore(a_, .06, -.03, .08, 'sculpte', 8, 2.2, 6); bx(*sorted((s*4.2, s*6.9)), -.5, .4, 1.9, 2.2, 'taille', .04); [pose(k_, s*5.55+d, -.05, 2.2, 2.5, 'statue', rz=-d*.4) for k_, d in (('ange2', -.62), (('apotre0' if s < 0 else 'roi2'), .55))]
        for sg in (-1, 1): nappe([[(s*5.55+sg*1.6*(1-u), -e, 6.7+3.4*u+h) for u in (0, .5, 1)] for e, h in ((0, -.1), (.14, 0), (0, .12))], 'taille', vers=(0, -1, 0)); [crochet(s*5.55+sg*1.6*(1-u), -.05, 6.8+3.4*u, (sg*.7, -.2, .3), .22) for u in np.linspace(.1, .9, Lf(6, 3))]
        x0, x1 = sorted((s*(HC-.75), s*(HC+.75)))
        for z0, z1, w in ((0, 16.2, 1.5), (16.2, 33.2, 1.1)): nappe([[(x, y, z) for x, y in ((x0, .5), (x0, -w), ((x0+x1)/2, -w), (x1, -w), (x1, .5))] for z in np.linspace(z0, z1, round((z1-z0)/1.6))], 'mur', vers='dehors'); nappe([[(x0-.06, -w-.03, z1), (x1+.06, -w-.03, z1)], [(x0-.06, -w+.45, z1+.55), (x1+.06, -w+.45, z1+.55)]], 'taille', vers=(0, -1, 1))
        pinacle(s*HC, -.25, 33.4, .95, 10.2); pose('gargouille_', s*HC, -1.1, 32.4, 1.7, 'chimere', rx=.14); console(s*HC, -1.62, 9.0, .25); pose('apotre2', s*HC, -1.60, 9.0, 2.2, 'statue'); dais(s*HC, -1.60, 11.3, .38)
    nappe([[(x, -e, 31.9+h) for x in np.linspace(-HC, HC, 7)] for e, h in ((0, 0), (.10, .05), (.14, .3), (.45, .66), (.52, .70), (.52, 1.1), (-.6, 1.15))], 'taille'); [crochet(x, -.16, 32.0, (0, -1, 0), .28) for x in np.arange(-6.7, 6.8, Lf(.5, 1.))]; balustrade(-7.0, 7.0, -.36, 33.0, 1.05, .5)
    ZG = 44.6; g = lambda x: 33.4+(ZG-33.4)*(1-abs(x)/7.4); ro = np.linspace(0, 2*pi, 49); pts = [(1.85*math.cos(t_), 37.4+1.85*math.sin(t_)) for t_ in ro]   # le pignon et sa petite rose
    def bord(t_):
        c_, s_ = math.cos(t_), math.sin(t_); best = 99
        for k in np.linspace(.1, 12, 400):
            x, z = k*c_, 37.4+k*s_
            if z <= 33.4 or z >= g(x): best = k; break
        return best*c_, 37.4+best*s_
    B_ = [bord(t_) for t_ in ro]; nappe([[(a_[0]*(1-k)+b_[0]*k, .25, a_[1]*(1-k)+b_[1]*k) for a_, b_ in zip(pts, B_)] for k in (0, .5, 1)], 'mur', vers=(0, -1, 0)); cercle(1.95, .2, .13, z=37.4, n=44); cercle(1.70, .3, .09, z=37.4, n=40)
    for i in range(6): a_ = i*pi/3+pi/6; cercle(.50, .36, .07, x=1.05*math.cos(a_), z=37.4+1.05*math.sin(a_), n=20, seg=6)
    cercle(.45, .36, .07, z=37.4, n=18, seg=6)
    with dans(NC): nappe([[(r*math.cos(t_), .46, 37.4+r*math.sin(t_)) for t_ in ro] for r in (1.8, 1.0, .01)], 'v0', vers=(0, -1, 0))
    for s in (-1, 1): nappe([[(s*7.5*(1-u), .25-e, 33.4+(ZG-33.4)*u+h) for u in np.linspace(0, 1, 9)] for e, h in ((0, -.2), (.24, -.1), (.30, .1), (.12, .25), (-.5, .25))], 'taille', vers=(s*.6, -.6, .6)); [crochet(s*7.5*(1-u), .1, 33.6+(ZG-33.4)*u, (s*.7, -.2, .3), .36) for u in np.linspace(.05, .94, Lf(16, 9))]; [bx(s*x_-.45, s*x_+.45, .0, .28, z_, z_+.14, 'taille', .03) for x_, z_ in ((4.4, 34.0),)]; pose('p_roi' if LEGER else 'roi1', s*4.4, .1, 34.14, 1.9, 'statue')
    pose('ange2', 0, .1, ZG+.1, 1.9, 'statue')
for s in (-1, 1):   # les murs de côté du croisillon, leurs fenêtres
    with G.at(0, CY+s*(HC+.3), 0, rz=pi if s > 0 else 0):
        f_ = -1 if s > 0 else 1; a, b = sorted((f_*7.4, f_*(XC+.2))); o = fenetre(f_*13.4, 22.0, 27.2, 1.7, 1.1, NC, prof=.36); o2 = fenetre(f_*9.6, 22.0, 27.2, 1.35, 1.0, NC, prof=.36, k=1); perce(a, b, 12.5, 33.0, 0, [q for q in sorted([(o, .3, 22.0), (o2, .3, 22.0)], key=lambda q: q[0].cx)]); nappe([[(x, -e, 32.0+h) for x in np.linspace(a, b, 5)] for e, h in ((0, 0), (.14, .3), (.45, .66), (.5, 1.0), (-.5, 1.05))], 'taille'); [crochet(x, -.16, 32.1, (0, -1, 0), .26) for x in np.arange(a+.3, b, Lf(.5, 1.))]; balustrade(a, b, -.34, 33.0, 1.0, .5)
nappe([[(x, y, 33.1) for y in (CY-HC, CY+HC)] for x in (7, XC)], 'plomb2', vers=(0, 0, 1))
# ================================================================== le chevet : l'abside, le déambulatoire, les chapelles rayonnantes, les grandes volées d'arcs-boutants
G.objet('chevet'); YE, NS = 118., 6; NA = 'verre_a'; dt = pi/NS
for k in range(NS+1):
    with G.at(0, YE, 0, rz=k*dt): culee(.65, 16.4, 19.0, 24.4); volee(16.8, 22.4, 8.2, 30.0, .32); contre(7.55)
for k in range(NS):
    with G.at(0, YE, 0, rz=(k+.5)*dt):
        for R, z0, z1 in ((7.6*math.cos(dt/2)+.12, 19.4, 33.0),):
            l = 2*(R)*math.tan(dt/2)
            with G.at(0, -l/2, 0): verriere(l, NA, R, k, 1.15)
        R = 16.6*math.cos(dt/2); l = 2*R*math.tan(dt/2)
        with G.at(R, 0, 0, rz=pi/2):
            F_ = [fenetre(s*1.95, 2.7, 7.2, 1.2, .9, NA, k=k+(s > 0), gable=2.4) for s in (-1, 1)]; perce(-l/2, l/2, 0, 11.7, 0, [(o, .3, 2.7) for o in F_]); nappe([[(x, -e, z) for x in (-l/2, 0, l/2)] for e, z in ((.22, 0), (.22, .85), (0, 1.1))], 'taille'); nappe([[(x, -e, 11.3+h) for x in (-l/2, 0, l/2)] for e, h in ((0, 0), (.12, .16), (.34, .38), (.34, .60), (-.5, .64))], 'taille'); [crochet(x, -.12, 11.36, (0, -1, 0), .2) for x in np.arange(-l/2+.6, l/2-.5, Lf(.55, 1.1))]; balustrade(-l/2+.6, l/2-.6, -.18, 11.9, 1.0, .56)
        R2 = 11.9*math.cos(dt/2); l2 = 2*R2*math.tan(dt/2)
        with G.at(R2, 0, 0, rz=pi/2): o = fenetre(0, 14.4, 16.5, 1.35, .5, NA, k=k); perce(-l2/2, l2/2, 13.2, 18.9, 0, [(o, .3, 14.4)]); nappe([[(x, -e, 18.6+h) for x in (-l2/2, 0, l2/2)] for e, h in ((0, 0), (.12, .04), (.3, .3), (.3, .5), (-.3, .52))], 'taille'); balustrade(-l2/2, l2/2, -.12, 19.1, .9, .62)
        for (ra, za), (rb, zb) in (((R, 11.95), (R2-.1, 13.4)), ((R2, 19.1), (7.4, 20.9))): nappe([[(r, s*r*math.tan(dt/2), z) for s in (-1, 0, 1)] for r, z in ((ra, za), (rb, zb))], 'plomb2', vers=(0, 0, 1)); [tube([(ra, s*ra*math.tan(dt/2), za+.04), (rb, s*rb*math.tan(dt/2), zb+.04)], .045, 'plomb2', 4) for s in np.linspace(-.85, .85, Lf(8, 4))]
# ================================================================== les toits de plomb : les tables à joints debout, la crête, les lucarnes, les croupes
G.objet('toits'); ZF_, W_ = 44.2, 7.75
def pan(P0, P1, Q0, Q1, pas=.62, n=3):   # entre l'égout P0-P1 et le faîte Q0-Q1, des tables et leurs joints debout
    P0, P1, Q0, Q1 = [np.array(p, float) for p in (P0, P1, Q0, Q1)]; l = np.linalg.norm(P1-P0); k = max(1, round(l/pas/Lf(1, 2))); N = np.cross(P1-P0, Q0-P0); N = N if np.linalg.norm(N) > 1e-6 else np.cross(P1-P0, Q1-P0); N = N/np.linalg.norm(N); N = N if N[2] > 0 else -N; U = []
    for i in range(k): U += [(i/k, 0), (i/k+.03/l, .075), (i/k+.09/l, .075), (i/k+.12/l, 0)]
    U += [(1, 0)]; nappe([[(P0+(P1-P0)*u)*(1-v)+(Q0+(Q1-Q0)*u)*v+N*h for u, h in U] for v in np.linspace(0, 1, n)], 'plomb2', vers=N, L=6)
for s in (-1, 1):
    pan((s*W_, 9.5, 33.25), (s*W_, YE, 33.25), (0, 9.5, ZF_), (0, YE, ZF_)); pan((-XC+.5, CY+s*W_, 33.25), (XC-.5, CY+s*W_, 33.25), (-XC+.5, CY, ZF_+.02), (XC-.5, CY, ZF_+.02))
    for y in (22, 34, 76, 88, 100):   # les petites lucarnes de plomb
        x = s*4.9; z = 33.25+(ZF_-33.25)*(1-4.9/W_)
        with G.at(x, y, z, rz=s*pi/2): nappe([[(-.55, -.55, -.7), (0, -.55, 1.05), (.55, -.55, -.7)], [(-.55, 1.3, -.7), (0, 1.3, 1.05), (.55, 1.3, -.7)]], 'plomb', vers=(0, 0, 1)); nappe([[(-.42, -.56, -.6), (.42, -.56, -.6)], [(-.02, -.56, .7), (.02, -.56, .7)]], 'ombre', vers=(0, -1, 0)); tube([(-.6, -.6, -.75), (0, -.6, 1.1), (.6, -.6, -.75)], .06, 'plomb', 5)
for k in range(NS): a0, a1 = k*dt, (k+1)*dt; pan((W_*math.cos(a0), YE+W_*math.sin(a0), 33.25), (W_*math.cos(a1), YE+W_*math.sin(a1), 33.25), (0, YE, ZF_), (0, YE+.02, ZF_)); tube([(W_*math.cos(a0), YE+W_*math.sin(a0), 33.3), (0, YE, ZF_+.05)], .09, 'plomb', 5)
nappe([[(-W_, 9.5, 33.25), (0, 9.5, 33.25), (W_, 9.5, 33.25)], [(0, 9.5, ZF_), (0, 9.5, ZF_), (0, 9.5, ZF_)]], 'mur2', vers=(0, -1, 0))
for a, b in (((0, 10, 0), (0, YE, 0)), ((-XC+.6, CY, 0), (XC-.6, CY, 0))):   # la crête ajourée
    a, b = np.array(a, float), np.array(b, float); l = np.linalg.norm(b-a); d = (b-a)/l; tube([a+[0, 0, ZF_+.05], b+[0, 0, ZF_+.05]], .11, 'plomb', 6, L=9)
    for i in range(int(l/Lf(.9, 1.8))): p = a+d*(i+.5)*Lf(.9, 1.8); lathe(p[0], p[1], ZF_+.1, [(.05, 0), (.03, .35), (.11, .48), (.04, .60), (0, .85)], 'plomb', 5); LEGER or tube([p+[0, 0, ZF_+.12]-d*.4, p+[0, 0, ZF_+.45], p+[0, 0, ZF_+.12]+d*.4], .025, 'plomb', 4)
with G.at(0, YE, ZF_): lathe(0, 0, 0, [(.18, 0), (.10, .5), (.3, .7), (.08, .9), (.06, 2.6), (0, 2.7)], 'plomb', 8); bx(-.5, .5, -.05, .05, 1.8, 1.92, 'dore', .02); bx(-.05, .05, -.05, .05, .9, 2.7, 'dore', .02)
# ================================================================== la flèche de Viollet-le-Duc (1859) : deux étages ajourés, l'aiguille à crochets, la croix et le coq ; les douze apôtres et les quatre symboles de cuivre
G.objet('fleche')
with G.at(0, CY, 0):
    oct_ = lambda r, z, a0=pi/8: [(r*math.cos(a), r*math.sin(a), z) for a in np.arange(8)*pi/4+a0]
    nappe([oct_(r, z) for r, z in ((3.3, 40.5), (3.0, 43.4), (2.75, 44.2), (2.95, 44.3), (2.95, 44.6), (2.6, 44.7))], 'plomb', ferme=True); G.add(oct_(2.6, 44.7), [np.arange(8)[None]], 'plomb')
    def etage(R, z0, z1, e, fl):
        P = oct_(R, 0)
        for i in range(8):
            (xa, ya, _), (xb, yb, _) = P[i], P[(i+1) % 8]; an = math.atan2((ya+yb)/2, (xa+xb)/2); w = math.hypot(xb-xa, yb-ya); ap = R*math.cos(pi/8)
            col(xa, ya, z0, z1, e, 'plomb', 6); lathe(xa*1.06, ya*1.06, z1-.6, [(e*1.5, 0), (e*1.5, .9), (e*.3, fl), (0, fl+.1)], 'plomb', 5); [crochet(xa*1.06, ya*1.06, z1+.4+(fl-1.2)*t, (math.cos(an-pi/8), math.sin(an-pi/8), .1), .16, 'plomb') for t in ((.1, .4, .7) if not LEGER else ())]
            with G.at(ap*math.cos(an), ap*math.sin(an), 0, rz=an+pi/2):
                o = Og(0, z1-1.0, w/2-e*1.1, .3); tore(o, 0, 0, e*.62, 'plomb', 6, z0+.2, 5); col(0, 0, z0, z1-1.3, e*.45, 'plomb', 6); [tore(Og(s*w/4, z1-1.5, w/4-e*.75, .15), 0, 0, e*.4, 'plomb', 5, None, 5) for s in (-1, 1)]; cercle(w*.13, 0, e*.36, 'plomb', 16, 5, 0, z1-.95); bx(-w/2, w/2, -.1, .1, z0+.0, z0+.16, 'plomb', .03); bx(-w/2, w/2, -.09, .09, z0+.95, z0+1.08, 'plomb', .03); [bx(x-.03, x+.03, -.03, .03, z0+.15, z0+.95, 'plomb', .01) for x in np.linspace(-w*.36, w*.36, Lf(5, 3))]
                for s in (-1, 1): nappe([[(s*w*.52*(1-t), -e_, z1-.55+1.9*t+h) for t in (0, .5, 1)] for e_, h in ((-.1, -.08), (.12, -.05), (.12, .08), (-.1, .08))], 'plomb'); [crochet(s*w*.52*(1-t), 0, z1-.45+1.9*t, (s*.7, 0, .4), .17, 'plomb') for t in (.2, .5, .8)]
                boule(0, 0, z1+1.55, .13, 'plomb', nu=6, nv=4)
    lathe(0, 0, 44.6, [(1.05, 0), (.95, 11.2)], 'ombre', 8); etage(2.45, 44.7, 49.6, .15, 3.2); nappe([oct_(r, z) for r, z in ((2.55, 49.5), (2.7, 49.7), (2.7, 49.95), (2.2, 50.1), (2.0, 50.6))], 'plomb', ferme=True); etage(1.9, 50.4, 55.0, .13, 3.4); nappe([oct_(r, z) for r, z in ((1.95, 54.9), (2.1, 55.1), (2.1, 55.35), (1.75, 55.5))], 'plomb', ferme=True)
    Za, Zb, Ra, Rb = 55.4, 83.5, 1.62, .13; N_ = 15; nappe([oct_(Ra+(Rb-Ra)*t, Za+(Zb-Za)*t) for t in np.linspace(0, 1, N_)], 'plomb', ferme=True)
    for a in np.arange(8)*pi/4+pi/8: tube([(Ra*1.01*math.cos(a), Ra*1.01*math.sin(a), Za), (Rb*math.cos(a), Rb*math.sin(a), Zb)], [.075, .03], 'plomb', 5, L=9); [crochet((Ra+(Rb-Ra)*t)*math.cos(a), (Ra+(Rb-Ra)*t)*math.sin(a), Za+(Zb-Za)*t, (math.cos(a), math.sin(a), .1), .30-.14*t, 'plomb') for t in np.linspace(.03, .94, Lf(24, 11))]
    for t in (.24, .48, .72): r = Ra+(Rb-Ra)*t; nappe([oct_(r+e, Za+(Zb-Za)*t+h) for e, h in ((0, -.16), (.13, -.05), (.13, .08), (0, .2))], 'plomb', ferme=True)
    lathe(0, 0, 83.4, [(.14, 0), (.34, .25), (.38, .5), (.2, .8), (.08, 1.0), (.07, 1.6)], 'plomb', 8); bx(-.045, .045, -.045, .045, 84.8, 87.3, 'plomb', .01); bx(-.62, .62, -.045, .045, 86.2, 86.3, 'plomb', .01); [boule(x, 0, z, .10, 'dore', nu=7, nv=5) for x, z in ((-.66, 86.25), (.66, 86.25), (0, 86.25))]
    lisr([(-.42, 0, 87.62), (-.12, 0, 87.45), (.12, 0, 87.55), (.26, 0, 87.85)], [.05, .15, .13, .07], 'dore', 8); boule(.30, 0, 87.92, .085, 'dore', nu=8, nv=6); lisr([(.36, 0, 87.92), (.46, 0, 87.90)], [.03, .008], 'dore', 5, 2); [lisr([(-.30, 0, 87.55), (-.50, 0, 87.75+.1*i), (-.62, 0, 87.62+.17*i)], [.05, .04, .012], 'dore', 5, 4) for i in range(3)]
    for i in range(4):   # au creux des noues : trois apôtres et un symbole d'évangéliste par rangée, qui descendent vers la ville
        a = i*pi/2+pi/4
        with G.at(0, 0, 0, rz=a+pi/2):
            for j, (r, zs) in enumerate(((3.75, 40.6), (5.35, 38.9), (6.95, 37.2), (8.45, 35.4))):
                bx(-.62, .62, -r-.55, -r+.9, zs-3.2, zs, 'plomb', .05, L=3); bx(-.7, .7, -r-.62, -r+.6, zs-.14, zs, 'plomb', .04)
                if j < 3: pose(f'apotre{(i*3+j) % 5}' if (i, j) != (0, 0) else 'christ', 0, -r, zs, 3.1, 'cuivre', rz=pi if (i, j) == (1, 0) else 0)
                else: pose(('ange2', 'lion_', 'cornu_', 'oiseau_')[i], 0, -r, zs+(0 if i == 0 else .1), 2.6 if i == 0 else 2.1, 'cuivre') if i != 2 else (lisr([(0, -r+.6, zs+.75), (0, -r, zs+.8), (0, -r-.45, zs+1.0)], [.42, .42, .34], 'cuivre', 10), boule(0, -r-.75, zs+1.35, .27, 'cuivre', (.9, 1.35, 1)), [lisr([(s*.18, -r-.6, zs+1.5), (s*.45, -r-.7, zs+1.65), (s*.42, -r-.75, zs+1.9)], [.07, .05, .02], 'cuivre', 6) for s in (-1, 1)], [lisr([(s*.24, -r+q, zs+.6), (s*.24, -r+q, zs)], [.14, .10], 'cuivre', 7) for s in (-1, 1) for q in (-.4, .55)], [lisr([(s*.3, -r+.1, zs+1.1), (s*.75, -r+.4, zs+1.9), (s*.6, -r+.8, zs+1.0)], [.12, .14, .04], 'cuivre', 7) for s in (-1, 1)])
NOMS = ['travee', 'croisillon', 'chevet', 'toits', 'fleche', 'verre_t', 'verre_c', 'verre_a']
V_ = lambda P: (P, [(0, 1, 2, 3)]); voisin = {'travee': [V_([(7.2, -30, 0), (7.2, 40, 0), (7.2, 40, 33), (7.2, -30, 33)]), V_([(16.3, 6.8, 0), (16.3, 30, 0), (16.3, 30, 11.7), (16.3, 6.8, 11.7)]), V_([(16.3, -30, 0), (16.3, -.6, 0), (16.3, -.6, 11.7), (16.3, -30, 11.7)])]}
finir(NOMS, OUT, 'corps', SPP, TMP, t0, {'travee': 30, 'verre_t': 30, 'croisillon': 2, 'verre_c': 2}, cache=voisin)

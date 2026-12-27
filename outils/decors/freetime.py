# (10.575) Le restaurant Free Time, au coin de la rue de Dunkerque et du boulevard de Denain, devant la gare du Nord ; d'après une photo d'époque et une affiche du menu (tout est redessiné)
#   python freetime.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade, -y devant (la rue), z en haut. Trois morceaux : d (Dunkerque), c (l'entrée du coin), b (Denain)
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/carrefour.py').read().split("\ndef trou(")[0])
for n, c, k in (('fst', '#e3d8c0', dict(tex='taille', ech=3.4)), ('fs2', '#ece2cc', dict(tex='taille', ech=2.6)), ('fbr', '#2b2522', dict(refl=.25, rough=.4)), ('fb2', '#3a322d', dict(refl=.2, rough=.45)), ('fwh', '#f4f3ee', dict(refl=.12, rough=.5)), ('fro', '#c4202c', dict(refl=.15, rough=.45)), ('fr2', '#9c1722', {}), ('frs', '#ee9a96', {}), ('fja', '#f2c23a', {}), ('fbl', '#fdfbf4', {}), ('fli', '#4f7d3a', {}), ('fl2', '#6f9a4a', {}), ('fl3', '#35592c', {}), ('ftg', '#6b5a3e', {}), ('fno', '#1b1c1e', dict(refl=.2, rough=.5)),
    ('ipn', '#d8954a', {}), ('ipd', '#f0c98a', {}), ('ist', '#6b3a20', {}), ('isa', '#7fae3c', {}), ('ich_', '#f5b92e', {}), ('ito', '#d23a2a', {}), ('ifr', '#f3c84c', {}), ('imc', '#f3e3c2', {}), ('imd', '#e6cfa2', {}), ('iso', '#b98a62', {}), ('iro_', '#c4242e', {}), ('irf', '#8e1a22', {}), ('ibc', '#fbf8ef', {}), ('iac', '#b9bfc2', {}), ('ilu', '#fff0c4', {}), ('ive_', '#4c7f3a', {}), ('iv2', '#76a552', {}), ('ipo', '#c8693c', {}), ('ibn', '#33302e', {}), ('iro3', '#7c2a30', {})): mat(n, c, tex=k.pop('tex', None), **k)
FAT = '../../../../..'+_d+'/polices/AbrilFatface-Regular.ttf'; ZT, ZB = 7.42, 6.36; ZM = 4.02
def plat_(pts, y, m): G.add([(x, y, z) for x, z in pts], [np.arange(len(pts))[None]], m, L=9)
def quad_(x0, x1, y, z0, z1, m): plat_([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], y, m)
def ovale(cx, cz, a, b, y, m, t0=0, t1=2*pi, n=(17, 11, 7)): k = F3(*n); plat_([(cx+a*math.cos(t), cz+b*math.sin(t)) for t in np.linspace(t0, t1, k)][:(-1 if t1-t0 > 6.2 else None)], y, m)
def lobes(cx, cz, w, h, y, m, k=1., n=(41, 25, 13), ep=0):   # le cartouche à deux lobes
    a = w*.29; d = w/2-a; T = np.linspace(-w/2, w/2, F3(*n)); f = lambda x: max(max(0, 1-abs((x-s*d)/a)**2.7)**(1/2.7) for s in S2)*h/2
    X = [(x*(1-(1-k)*h/w), f(x)*k) for x in T]; nappe([[(cx+x, y, cz+s*q) for x, q in X] for s in S2], m, vers=(0, -1, 0), L=9)
    if ep: nappe([[(cx+x, v, cz+q) for x, q in X] for v in (y, y+ep)], m, vers=(0, 0, 1), L=9); nappe([[(cx+x, v, cz-q) for x, q in X] for v in (y, y+ep)], m, vers=(0, 0, -1), L=9)
def logo(cx, cz, w, h, y, ep=0, mot=1):   # le bord jaune, le rouge, le filet clair, les lettres blanches
    lobes(cx, cz, w, h, y, 'fja', ep=ep); lobes(cx, cz, w, h, y-.004, 'fro', .93); LOIN or w < .5 or (lobes(cx, cz, w, h, y-.007, 'frs', .80, (31, 21, 9)), lobes(cx, cz, w, h, y-.010, 'fro', .75, (31, 21, 9)))
    mot and (not LOIN or w > 1) and lettres('free time', cx, y-.013, cz-h*.17, h*.40, .004 if h < .5 else .02, 'fbl', FAT, .92)
def panneau(cx, cz, w, h, y): bt(cx-w/2, cx+w/2, y, y+.05, cz-h/2, cz+h/2, 'fro'); LOIN or [quad_(cx-w/2+.03, cx+w/2-.03, y-.003, z, z+.012, 'frs') for z in (cz-h/2+.03, cz+h/2-.042)]
def barre(p, q, r=.017): tube([p, q], r if not LOIN else r*1.4, 'fwh', F3(6, 4, 3), L=9)
def treillis(x0, x1, z0, z1, d=.62, y0=-.04, lierre=1, seed=0):   # la charpente blanche en triangles, accrochée à la façade ; le lierre qui grimpe dedans
    n = max(1, round((x1-x0)/.72)); X = np.linspace(x0, x1, n+1); f = lambda i, h: (X[i], y0-(d if h else d*.86), z1 if h else z0)
    for h in (0, 1): barre(f(0, h), f(n, h), .022)
    barre((x0, y0, z1), (x1, y0, z1), .02)
    for i in range(n+1): barre((X[i], y0, z1), f(i, 1)); i in (0, n) and (barre(f(i, 0), f(i, 1), .02), barre((X[i], y0, z0), f(i, 0)), barre((X[i], y0, z0), f(i, 1), .013))
    for i in range(n): barre(f(i, i % 2), f(i+1, (i+1) % 2)); LOIN or (barre(f(i, 1), (X[i+1], y0, z1), .013), barre((X[i], y0, z1), f(i+1, 1), .013) if not MOB else None)
    LOIN or [boule(*f(i, h), .034, 'fwh', nu=6, nv=4) for i in range(n+1) for h in (0, 1)]
    if not lierre: return
    R = np.random.default_rng(seed+11); L_ = x1-x0; P = []
    for _ in range(int(L_*F3(66, 34, 11))):
        q = R.random(); P.append((x0+L_*R.random(), y0-d*(R.random() if q < .5 else 1)-.02, z1+.03+.06*R.random()) if q < .62 else (x0+L_*R.random(), y0-d*.9-.03, z0+.02*R.normal()-.03))
    for x in [x0-.04, x1+.04]+list(x0+L_*R.random(max(1, int(L_*.9)))):   # les brins qui pendent
        l = (.45+.7*R.random())*(z1-z0+.35); ph = R.random()*6; g = lambda t: (x+.07*math.sin(ph+t*5), y0-d-.02+.05*math.sin(t*4+ph), z1-l*t); LOIN or tube([g(t) for t in np.linspace(0, 1, 5)], .006, 'ftg', 3, L=9); P += [tuple(np.array(g(t))+R.normal(size=3)*(.045, .03, .02)) for t in R.random(int(l*F3(30, 17, 6)))]
    for p in P:
        r = (.050+.035*R.random())*F3(1, 1.3, 2.2); a = R.random()*6.28; b = R.normal()*.5; u = np.array([math.cos(a), .35*math.sin(b*2), math.sin(a)])*r; v = np.array([-math.sin(a), -.45*math.cos(b), math.cos(a)])*r*.8; p = np.array(p)
        G.add([tuple(p-u), tuple(p-v*.9-u*.1), tuple(p+u), tuple(p+v*.9-u*.1)], [np.array([[0, 1, 2, 3]]) if np.cross(u, v)[1] < 0 else np.array([[3, 2, 1, 0]])], ('fli', 'fl2', 'fl3')[int(R.random()*3)], L=9)
def spot(x, z, d=.62): LOIN or (bt(x-.07, x+.07, -.04-d-.10, -.04-d+.06, z+.05, z+.19, 'fno'), bt(x-.012, x+.012, -.05-d, -.03-d, z, z+.06, 'fno'), quad_(x-.05, x+.05, -.04-d-.103, z+.07, z+.17, 'ilu'))
# ---- ce qu'on mange : dessiné à plat, pour les affiches et le menu lumineux
def burger(cx, cz, w, y, long=0, m=0):
    h = w*(.62 if not long else .40); a = w/2; e = .0012; ovale(cx, cz+h*.12, a, h*.52, y, 'ipn', 0, pi, (13, 9, 5)); 
    LOIN or MOB or [ovale(cx+a*u, cz+h*(.12+v), w*.018, w*.010, y-e, 'ipd', n=(6, 5, 4)) for u, v in ((-.6, .20), (-.35, .32), (-.1, .24), (.12, .38), (.35, .26), (.62, .18), (-.15, .42), (.45, .36))]
    k = F3(11, 7, 4); X = np.linspace(-a*1.05, a*1.05, k); nappe([[(cx+x, y-e, cz+h*(.10+q)-(.03*w*(i % 2) if q < 0 else 0)) for i, x in enumerate(X)] for q in (-.07, .05)], 'isa', vers=(0, -1, 0), L=9)
    quad_(cx-a*.98, cx+a*.98, y-e*2, cz-h*.10, cz+h*.02, ('ist', 'ich_', 'ist')[m]); m < 2 and plat_([(cx-a*.9, cz+h*.03), (cx+a*.1, cz-h*.14), (cx+a*.95, cz+h*.03)], y-e*3, 'ich_' if m == 0 else 'ito'); quad_(cx-a*.9, cx+a*.9, y-e*2, cz-h*.16, cz-h*.10, 'ito'); plat_([(cx-a*.96, cz-h*.16), (cx-a*.80, cz-h*.36), (cx+a*.80, cz-h*.36), (cx+a*.96, cz-h*.16)], y-e, 'ipn')
def gobelet(cx, cz, w, y): h = w*1.45; plat_([(cx-w*.36, cz-h/2), (cx+w*.36, cz-h/2), (cx+w/2, cz+h/2), (cx-w/2, cz+h/2)], y, 'ibc'); plat_([(cx-w*.40, cz-h*.18), (cx+w*.40, cz-h*.18), (cx+w*.45, cz+h*.18), (cx-w*.45, cz+h*.18)], y-.001, 'iro_'); quad_(cx-w*.55, cx+w*.55, y-.001, cz+h/2, cz+h*.58, 'ibc'); plat_([(cx+w*.05, cz+h*.58), (cx+w*.12, cz+h*.58), (cx+w*.34, cz+h*.98), (cx+w*.27, cz+h*.98)], y-.001, 'iro_')
def frites(cx, cz, w, y): h = w*1.1; [plat_([(cx+w*u-.05*w, cz), (cx+w*u+.05*w, cz), (cx+w*u*1.35+.05*w, cz+h*(.55+.12*((i*7) % 4)/3)), (cx+w*u*1.35-.05*w, cz+h*(.55+.12*((i*7) % 4)/3))], y, 'ifr') for i, u in enumerate(np.linspace(-.4, .4, F3(8, 6, 3)))]; plat_([(cx-w*.36, cz-h/2), (cx+w*.36, cz-h/2), (cx+w/2, cz+h*.2), (cx-w/2, cz+h*.2)], y-.001, 'ibc'); quad_(cx-w*.42, cx+w*.42, y-.002, cz-h*.25, cz+h*.02, 'iro_')
def glace(cx, cz, w, y): plat_([(cx-w*.3, cz-w*.7), (cx+w*.3, cz-w*.7), (cx+w*.45, cz), (cx-w*.45, cz)], y, 'iro_'); [ovale(cx, cz+w*(.05+.2*i), w*(.44-.12*i), w*.16, y-.001*i, 'imd' if i % 2 == 0 else 'imc', n=(11, 9, 6)) for i in range(3)]; plat_([(cx-w*.3, cz+w*.16), (cx+w*.1, cz+w*.10), (cx+w*.28, cz+w*.24), (cx, cz+w*.42)], y-.004, 'ito')
def affiche(cx, z0, w, h, y, k):   # derrière la vitre : une grande image, son nom, le petit logo
    quad_(cx-w/2, cx+w/2, y, z0, z0+h, 'ibc'); quad_(cx-w/2, cx+w/2, y-.002, z0+h-.17*h, z0+h, 'iro_'); q = y-.004; c = z0+h*.47
    k = k % 6; burger(cx, c, w*.92, q, 1, 0) if k == 0 else burger(cx, c-.03, w*.84, q, 0, 0) if k == 1 else (frites(cx-w*.2, c-.05, w*.36, q), gobelet(cx+w*.24, c-.02, w*.30, q)) if k == 2 else glace(cx, c-.04, w*.52, q) if k == 3 else (burger(cx-w*.04, c+.13*h, w*.78, q, 1, 1), burger(cx+w*.05, c-.12*h, w*.78, q-.004, 1, 2)) if k == 4 else None
    if LOIN: return
    t = ('LONGBURGER', 'BIG FREETIME', 'FRITES & BOISSON', 'SUPER SUNDAE', 'LES PERFECT', '')[k]; t and lettres(t, cx, q, z0+h*.89, h*.055*min(1, 9.5/len(t)), .001, 'ibc', SAN); logo(cx, z0+h*.09, w*.42, w*.13, q)
    if k == 5: [lettres(s_, cx, q, z0+h*(.66-.12*i), h*.044, .001, 'ibn', 'LiberationSerif-Regular.ttf') for i, s_ in enumerate(('FREETIME,', 'POUR NOUS', 'LES OMNIVORES.'))]
# ---- la façade
def pierre(W, baies, porte=0):
    A, B = -W/2, W/2; e = [A]+[v for b in baies for v in b]+[B]
    for i in range(0, len(e), 2):
        a, b = e[i], e[i+1]; bt(a, b, 0, .34, 0, ZT-.05, 'fst'); bt(a, b, -.05, 0, 0, .62, 'fs2')
        LOIN or [bt(a, b, -.0025, 0, z, z+.012, 'ftg') for z in np.arange(1.28, ZB, .66)] if 0 else None
    for a, b in baies: bt(a, b, 0, .34, ZB, ZT-.05, 'fst')
    bande(A, B, [(0, 6.62), (.05, 6.66), (.05, 6.74), (0, 6.78)], 'fs2'); bande(A, B, [(0, 6.98), (.07, 7.02), (.07, 7.14), (.18, 7.22), (.30, 7.30), (.34, 7.34), (.34, ZT), (0, ZT)], 'fs2')
    LOIN or [bt(x-.045, x+.045, -.20, 0, 7.14, 7.23, 'fs2') for x in np.arange(A+.16, B-.05, .30)]
def baie(a, b, k):   # une baie : le cadre brun, trois travées, le bandeau aux petits logos, les affiches
    c = (a+b)/2; w = b-a; V = np.linspace(a, b, 4)
    for x in V: x0 = min(max(x-.035, a), b-.07); bt(x0, x0+.07, .03, .16, .10, ZB, 'fbr')
    bt(a, b, -.02, .20, 0, .34, 'fb2'); [bt(a, b, .02, .17, z, z+h, 'fbr') for z, h in ((.34, .08), (2.98, .05), (3.42, .05), (4.90, .05), (ZB-.09, .09))]; bt(a, b, .07, .12, 3.03, 3.42, 'fno')
    for x0, x1 in zip(V, V[1:]): logo((x0+x1)/2, 3.225, .74*(x1-x0), .25, .062, mot=not LOIN)
def facade(W, baies, k0=0, porte=0):
    pierre(W, baies, porte)
    for i, (a, b) in enumerate(baies):
        if porte: continue
        baie(a, b, i); treillis(a-.16, b+.16, 5.18, 6.24, seed=k0+i); c = (a+b)/2
        if (i+k0) % 2: logo(c, 5.68, 2.05, .84, -.80, ep=.10, mot=0)
        else: panneau(c, 5.70, 2.55, .66, -.78)
        [spot(x, 6.24) for x in (a+.35, c, b-.35)]
def enseignes(W, baies, k0=0, porte=0):   # les lettres, qui s'allument la nuit
    if porte: lettres('free time', 0, -.835, 5.55, .30, .02, 'fbl', FAT, .92); lettres('restaurant', 0, -.61, 3.29, .24, .02, 'fbl', FAT, .92); return
    for i, (a, b) in enumerate(baies): lettres('free time' if (i+k0) % 2 else 'restaurant', (a+b)/2, -.815 if (i+k0) % 2 else -.785, 5.53 if (i+k0) % 2 else 5.555, .335 if (i+k0) % 2 else .325, .025, 'fbl', FAT, .92)
def entree(W, baies, k0, porte):   # le coin : la double porte vitrée, « restaurant », la fenêtre haute, « free time »
    facade(W, baies, k0, 1); a, b = baies[0]; c = 0
    [bt(x-.045, x+.045, .10, .26, 0, ZB, 'fbr') for x in (a+.045, b-.045)]; [bt(a, b, .10, .26, z, z+h, 'fbr') for z, h in ((2.42, .07), (2.98, .06), (3.72, .06), (ZB-.09, .09))]; bt(c-.03, c+.03, .12, .24, 3.75, ZB, 'fbr'); bt(a, b, -.10, .5, 0, .03, 'fs2')
    for s in S2:
        q0, q1 = sorted((s*.012, s*(b-.10))); [bt(x-.028, x+.028, .15, .20, .03, 2.42, 'fb2') for x in (q0+.028, q1-.028)]; [bt(q0, q1, .15, .20, z, z+h, 'fb2') for z, h in ((.03, .16), (1.02, .05), (2.34, .08))]; LOIN or tube([(s*.10, .15, .85), (s*.10, .08, .9), (s*.10, .08, 1.3), (s*.10, .15, 1.35)], .013, 'fwh', 6, L=9)
    treillis(a-.10, b+.10, 5.10, 6.22, seed=77); logo(c, 5.66, 1.86, .76, -.82, ep=.10, mot=0); treillis(a-.06, b+.06, 3.02, 3.66, d=.46, seed=78); panneau(c, 3.38, 1.72, .44, -.60); [spot(x, 6.22) for x in (a+.1, b-.1)]
# ---- la salle
def salle(W, baies, k0, porte, cote):   # cote : 1 = le coin est à droite, -1 à gauche (la salle tourne avec l'immeuble), 0 = l'entrée
    A, B = -W/2, W/2; D = 3.15; t = 1.13; a1 = A+(t if cote == -1 or porte else 0); b1 = B-(t if cote == 1 else 0); y0 = .22
    if porte: a1, b1 = A+t, B
    fa, fb = (A+t*y0/D if porte or cote == -1 else A), (B-t*y0/D if cote == 1 else B)
    if cote == -1: a1 = fa = A
    sol = lambda z, m, s: G.add([(fa, y0, z), (fb, y0, z), (b1, D, z), (a1, D, z)], [np.array([[0, 1, 2, 3]] if s > 0 else [[3, 2, 1, 0]])], m, L=9)
    sol(.03, 'iso', 1); sol(ZM, 'imc', -1); quad_(a1, b1, D, .03, ZM, 'imc'); quad_(a1, b1, D-.004, .03, .95, 'iro3'); quad_(a1, b1, D-.006, .95, 1.01, 'fja'); quad_(a1, b1, D-.006, 3.30, 3.62, 'iro_'); 
    if not LOIN: [G.add([(x0, y0+.02, .034), (x0+.02, y0+.02, .034), (x0+.02, D, .034), (x0, D, .034)], [np.array([[0, 1, 2, 3]])], 'imd', L=9) for x0 in np.arange(a1+.3, b1-.2, .6)]; [logo(x, 3.46, .86, .25, D-.01) for x in np.arange(a1+1.2, b1-.6, 2.1)]
    if cote == 1: nappe([[(A+.02, y, z) for y in (y0, D)] for z in (.03, ZM)], 'imc', vers=(1, 0, 0), L=9)
    if cote == -1: nappe([[(B-.02, y, z) for y in (y0, D)] for z in (.03, ZM)], 'imc', vers=(-1, 0, 0), L=9)
    # la mezzanine : le mur clair, les globes, les jardinières débordantes
    for a, b in baies:
        quad_(a-.1, b+.1, .40, ZM, ZB+.05, 'imc'); bt(a, b, .19, .40, 3.44, 3.66, 'ipo') if not porte else None
        R = np.random.default_rng(int((a+30)*10)); n = int((b-a)*F3(26, 15, 6))
        for _ in range(0 if porte else n):
            x = a+.1+(b-a-.2)*R.random(); h = .25+.75*R.random()**1.5; s = R.normal()*.25; r = .05*F3(1, 1.3, 2); y = .19+.10*R.random(); plat_([(x-r*.3, 3.62), (x+r*.3, 3.62), (x+s+r, 3.62+h*.72), (x+s*1.3, 3.62+h), (x+s-r, 3.62+h*.72)], y, ('ive_', 'iv2', 'ive_')[int(R.random()*3)])
        [(boule(x, .29, 5.35, .11, 'ilu', nu=9, nv=6), tube([(x, .29, 5.45), (x, .29, ZB)], .006, 'ibn', 3, L=9)) for x in np.linspace(a, b, 4 if not porte else 3)[1:-1]+(.0 if porte else .25)]
    if porte: quad_(A+.4, B-.4, .30, 3.02, 3.74, 'ibn')
    lampe_ = lambda x, y: (tube([(x, y, 2.55), (x, y, ZM)], .007, 'ibn', 3, L=9), lathe(x, y, 2.28, [(.21, 0), (.17, .10), (.05, .20), (.02, .27)], 'iro_', F3(12, 8, 6), L=9), boule(x, y, 2.29, .07, 'ilu', nu=8, nv=5))
    if cote == 1:   # le comptoir, les machines, le menu lumineux
        bt(A+1.0, b1-1.6, 1.95, 2.45, .03, 1.02, 'iro_'); bt(A+.95, b1-1.55, 1.90, 2.50, 1.02, 1.08, 'ibc'); bt(A+1.0, b1-1.6, 1.94, 1.95, .62, .70, 'fja'); LOIN or [logo(x, .42, .9, .28, 1.945) for x in np.arange(A+2.2, b1-2, 2.4)]
        for i, x in enumerate(np.arange(A+1.9, b1-2.0, 1.62)):
            bt(x-.76, x+.76, 2.80, 2.90, 1.98, 2.92, 'ibn'); quad_(x-.72, x+.72, 2.795, 2.02, 2.88, 'ibc' if i % 2 else 'ilu'); y = 2.790
            [(burger(x-.36, 2.62, .46, y, 1, i % 3), burger(x+.34, 2.62, .34, y, 0, (i+1) % 3)) if i % 3 == 0 else (frites(x-.42, 2.58, .24, y), gobelet(x, 2.60, .19, y), glace(x+.42, 2.60, .22, y)) if i % 3 == 1 else [burger(x+u, 2.62, .36, y, 1, j) for j, u in enumerate((-.45, 0, .45))]]
            LOIN or [(quad_(x-.62, x-.62+l, y, z, z+.030, 'ibn'), quad_(x+.46, x+.62, y, z, z+.030, 'iro_')) for z, l in ((2.36, .72), (2.28, .56), (2.20, .80), (2.12, .62))]
            bt(x-.21, x+.21, 2.02, 2.34, 1.08, 1.36, 'iac'); quad_(x-.16, x+.16, 2.015, 1.14, 1.31, 'ibn')   # la caisse
            if not LOIN: bt(x+.38, x+.78, 1.96, 2.24, 1.08, 1.10, 'irf'); burger(x+.52, 1.18, .20, 2.05, 0, 0); gobelet(x+.70, 1.18, .10, 2.06)
        for x in np.arange(A+1.6, b1-1.8, 1.9): lampe_(x, 1.3)
        [bt(x-.30, x+.30, 2.85, 3.12, 1.08, 1.80, 'iac') for x in np.arange(A+2.7, b1-2, 3.2)]
    else:
        for i, x in enumerate(np.arange((a1 if porte else A)+1.0, B-(.6 if porte else 1.1), 1.95)):   # les tables rondes, les chaises rouges, les plateaux
            y = 1.55+(.35 if i % 2 else 0); lathe(x, y, .03, [(.24, 0), (.22, .03), (.04, .06), (.04, .70), (.40, .72), (.40, .76), (0, .76)], 'ibc', F3(16, 10, 6), L=9)
            for s in S2:
                q = x+s*.62; bt(q-.19, q+.19, y-.19, y+.19, .45, .49, 'iro_'); bt(*sorted((q+s*.17, q+s*.20)), y-.19, y+.19, .49, .92, 'iro_'); LOIN or [tube([(q+u*.16, y+v*.16, .03), (q+u*.16, y+v*.16, .46)], .011, 'iac', 4, L=9) for u in S2 for v in S2]
            if not LOIN: bt(x-.19, x+.19, y-.30, y-.04, .80, .815, 'irf'); burger(x-.07, .88, .17, y-.17, 0, i % 3); gobelet(x+.11, .89, .085, y-.16); frites(x+.02, .86, .09, y-.20)
            lampe_(x, y); (i % 3 == 1) and [affiche(x+.9, 1.35, .75, 1.15, D-.01, i+2)]
    for i, (a, b) in enumerate([] if porte else baies):   # les affiches du menu, collées derrière les vitres
        V = np.linspace(a, b, 4); [affiche((V[j]+V[j+1])/2, 1.32, .72, 1.28, .20, (i*2+j*5+k0) % 6) for j in ((0, 2) if i % 2 else (0, 1, 2) if cote == 1 and i == 0 else (1,))]
WD, WC, WB_ = 12.56, 2.97, 13.31; BD = [(-5.58, -2.28), (-1.33, 1.97), (2.92, 5.72)]; BC = [(-.92, .92)]; BB = [(-6.05, -2.75), (-1.75, 1.55), (2.55, 5.85)]
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for q, a, c, f in (('ftd', (WD, BD, 0, 0), 1, facade), ('ftc', (WC, BC, 0, 1), 0, entree), ('ftb', (WB_, BB, 1, 0), -1, facade)):
        for CUR, g in (('p_'+q, lambda: f(*a)), ('i_'+q, lambda: salle(*a, c)), ('lum_'+q, lambda: enseignes(*a))): G.objet(N(CUR)); g()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('freetime', sols={}, vu=tuple(p+q for p in ('i_', 'lum_') for q in ('ftd', 'ftc', 'ftb')), r_l=.06, clair=.0)

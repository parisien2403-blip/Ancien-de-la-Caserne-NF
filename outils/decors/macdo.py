# (10.594) Le McDonald's des Grands Boulevards, au coin du boulevard Poissonnière et de la rue du Faubourg-Poissonnière, en face du Rex ; d'après des photos du lieu, remis en 1990 (tout est redessiné)
#   python macdo.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade, -y devant (la rue), z en haut. Trois morceaux : mcb (le boulevard), mcc (l'entrée du coin), mcf (le Faubourg)
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime.py').read().split("# ---- la façade")[0])
_c = open(_d+"/carrefour.py").read(); exec(_c[_c.index("def chamb("):_c.index("def fenetre(")])
for n, c, k in (('mpi', '#e6dcc6', dict(tex='taille', ech=3.4)), ('mp2', '#efe7d4', dict(tex='taille', ech=2.6)), ('mjo', '#b5a88c', {}), ('mfe', '#23262a', dict(refl=.3, rough=.4)), ('mf2', '#30353a', dict(refl=.25, rough=.45)), ('mro', '#c5202b', dict(refl=.15, rough=.45)), ('mr2', '#96161f', {}), ('mja', '#ffc51c', dict(refl=.1, rough=.5)), ('mbl', '#fbfaf4', {}), ('mto', '#f3f4f2', dict(refl=.08, rough=.55)), ('mt2', '#d9dedd', {}), ('mlu', '#fff1c8', {}), ('mto2', '#ffffff', {}),
    ('ica', '#a8764c', {}), ('ic2', '#7c4f31', {}), ('ijau', '#f0b93a', {}), ('ivt', '#2f5a44', {})): mat(n, c, tex=k.pop('tex', None), **k)
def arches(cx, z0, h, y, m='mja', ep=0, n=(23, 13, 7)):   # les deux arches, tracées d'un trait qui s'affine en haut
    K = F3(*n); T = np.linspace(-1, 1, K); A, t = .315*h, .125*h
    for s in S2:
        c = cx+s*(A-t/2); O = [(c+A*math.copysign(abs(math.sin(u*pi/2))**.92, u), z0+h*max(0, math.cos(u*pi/2))**.62) for u in T]; I = [(c+(A-t)*math.copysign(abs(math.sin(u*pi/2))**.92, u), z0+(h*.925)*max(0, math.cos(u*pi/2))**.66) for u in T]
        e = .003 if s > 0 else 0; nappe([[(x, y-ep-e, z) for x, z in O], [(x, y-ep-e, z) for x, z in I]], m, vers=(0, -1, 0), L=9)
        if ep: nappe([[(x, v, z) for x, z in O] for v in (y-ep, y)], m, vers=(0, 0, 1), L=9); nappe([[(x, v, z) for x, z in I] for v in (y-ep, y)], m, vers=(0, 0, -1), L=9)
def logo(cx, cz, w, h, y, ep=0, mot=1):   # le petit panneau rouge aux arches jaunes
    quad_(cx-w/2, cx+w/2, y, cz-h/2, cz+h/2, 'mro'); k = min(h*.80, w*.62); arches(cx, cz-k/2, k, y-.004, 'mja', n=(11, 9, 5))
def affiche(cx, z0, w, h, y, k):   # une grande image, son nom, le petit panneau
    quad_(cx-w/2, cx+w/2, y, z0, z0+h, 'ibc'); quad_(cx-w/2, cx+w/2, y-.002, z0+h*.83, z0+h, 'mro'); q = y-.004; c = z0+h*.47; k %= 6
    burger(cx, c, w*.80, q, 0, 0) if k == 0 else (burger(cx-w*.05, c+.12*h, w*.62, q, 0, 0), frites(cx+w*.22, c-.18*h, w*.32, q-.004), gobelet(cx-w*.22, c-.16*h, w*.24, q-.004)) if k == 1 else (frites(cx-w*.2, c-.05, w*.40, q), gobelet(cx+w*.24, c-.02, w*.30, q)) if k == 2 else glace(cx, c-.04, w*.52, q) if k == 3 else burger(cx, c, w*.74, q, 0, 2) if k == 4 else (quad_(cx-w*.26, cx+w*.26, q, c-.20*h, c+.08*h, 'mro'), arches(cx, c+.06*h, .16*h, q, 'mja'), [ovale(cx+s*w*.11, c-.02*h, w*.035, w*.05, q-.002, 'ibc', n=(9, 7, 5)) for s in S2], ovale(cx, c-.09*h, w*.15, w*.07, q-.002, 'mja', pi, 2*pi, n=(9, 7, 5)))
    if LOIN: return
    t = ('BIG MAC', 'LES MENUS', 'FRITES & COCA', 'SUNDAE', 'FILET-O-FISH', 'HAPPY MEAL')[k]; lettres(t, cx, q, z0+h*.885, h*.058*min(1, 9.5/len(t)), .001, 'mja', SAN); logo(cx, z0+h*.085, w*.24, w*.16, q)
# ---- la façade
Z1, ZF, ZG, ZH = 3.56, 4.16, 4.98, 6.58   # le haut des vitrines, le bandeau, les fenêtres de l'étage
def joints(a, b, z0, z1, m='mjo'): LOIN or [bt(a, b, -.0025, .0, z, z+.014, m) for z in AFR(z0, z1, .46)]
AFR = np.arange
def pierre(W, baies):
    A, B = -W/2, W/2; e = [A]+[v for b in baies for v in b]+[B]
    for i in range(0, len(e), 2):
        a, b = e[i], e[i+1]; bt(a, b, 0, .36, 0, ZT-.05, 'mpi'); bt(a, b, -.06, 0, 0, .54, 'mp2'); LOIN or bt(a, b, -.075, 0, .50, .57, 'mp2'); joints(a, b, .98, Z1-.1); joints(a, b, 5.2, 6.7)
    for a, b in baies: bt(a, b, 0, .36, ZH, ZT-.05, 'mpi'); bt(a, b, 0, .36, Z1, ZG, 'mpi')
    for a, b in baies:   # le chambranle de l'étage, son agrafe
        c = (a+b)/2; w = b-a; chamb(c, w, ZG-.02, ZH-ZG+.02, .13, .055, 'mp2'); bt(c-.14, c+.14, -.13, 0, ZH-.06, ZH+.30, 'mp2', .015); LOIN or acanthe(c, -.13, ZH+.27, .27, .24, m='mp2', pend=1)
    bande(A, B, [(0, 6.86), (.07, 6.90), (.07, 6.98), (0, 7.02)], 'mp2'); bande(A, B, [(0, 7.08), (.06, 7.10), (.06, 7.18), (.20, 7.25), (.34, 7.31), (.38, 7.35), (.38, ZT), (0, ZT)], 'mp2')
    LOIN or [bt(x-.055, x+.055, -.27, 0, 7.13, 7.26, 'mp2', .008) for x in AFR(A+.17, B-.05, .34)]
def bandeau_m(a, b, m=1):   # la longue enseigne rouge de 1990, filets jaunes
    bt(a, b, -.09, .02, Z1+.05, ZF, 'mro', .01); [bt(a, b, -.098, -.08, z, z+.028, 'mja') for z in (Z1+.07, ZF-.05)]
def baie(a, b, k, porte=0):   # les cadres sombres : la vitrine en trois travées, l'imposte, la fenêtre de l'étage
    n = 3 if b-a > 2 else 2; V = np.linspace(a, b, n+1)
    for x in V: x0 = min(max(x-.035, a), b-.07); bt(x0, x0+.07, .04, .17, .06, Z1, 'mfe'); bt(x0, x0+.07, .06, .17, ZG, ZH, 'mfe')
    [bt(a, b, .03, .18, z, z+h, 'mfe') for z, h in ((2.62, .06), (Z1-.08, .09), (ZG, .08), (6.05, .05), (ZH-.08, .08))]; bt(a-.12, b+.12, -.14, .1, ZG-.13, ZG-.02, 'mp2', .01)
    if porte:
        bt(a, b, -.06, .3, 0, .03, 'mp2'); c = (a+b)/2
        for s in S2:
            q0, q1 = sorted((c+s*.012, c+s*(b-a-.14)/2)); [bt(x-.03, x+.03, .15, .20, .03, 2.62, 'mf2') for x in (q0+.03, q1-.03)]; [bt(q0, q1, .15, .20, z, z+h, 'mf2') for z, h in ((.03, .18), (1.0, .05), (2.54, .08))]; LOIN or tube([(c+s*.09, .15, .85), (c+s*.09, .08, .9), (c+s*.09, .08, 1.3), (c+s*.09, .15, 1.35)], .013, 'fwh', 6, L=9)
        return
    bt(a, b, -.03, .20, 0, .36, 'mf2'); bt(a, b, .02, .18, .36, .43, 'mfe'); LOIN or [bt((p+q)/2-(q-p)*.40, (p+q)/2+(q-p)*.40, -.04, -.028, .08, .28, 'mfe', .008) for p, q in zip(V, V[1:])]
def marquise(W, tg, td, seed):   # la grande marquise blanche, bombée, et ses guirlandes ; tg, td : la tangente du demi-angle aux coins
    A, B = -W/2, W/2; T = np.linspace(0, 1, F3(11, 7, 4)); D = 1.34; pr = [(D*math.sin(t*pi/2)**.92, 4.42+.60*math.cos(t*pi/2)**.85) for t in T]; X = lambda d: (A-(d*tg if tg else -.25), B+(d*td if td else -.25)); n = max(2, round(W/1.02))
    G.objet(N('lum_'+CQ)); nappe([[(x0+(x1-x0)*i/n, -d, z) for i in range(n+1)] for d, z in pr for x0, x1 in (X(d),)], 'mto2', vers=(0, -.5, 1), L=9); nappe([[(x0+(x1-x0)*i/n, -d, z-.02) for i in range(n+1)] for d, z in pr for x0, x1 in (X(d),)], 'mto2', vers=(0, .5, -1), L=9)
    for i in range(F3(int(W*3.4), int(W*2), 0)):   # les ampoules de la guirlande
        u = (i+.5)/int(W*(3.4 if not MOB else 2)); x0, x1 = X(1.20); boule(x0+(x1-x0)*u, -1.20, 4.20-.075*abs(math.sin(u*n*pi)), .030, 'mlu', nu=6, nv=4)
    G.objet(N(CUR)); x0, x1 = X(D)
    nappe([[(x0, -D, z), (x1, -D, z)] for z in (4.40, 4.30)], 'mfe', vers=(0, -1, 0), L=9); nappe([[(x0, -D, 4.30), (x1, -D, 4.30)], [(X(D-.08)[0], -D+.08, 4.30), (X(D-.08)[1], -D+.08, 4.30)]], 'mfe', vers=(0, 0, -1), L=9)
    for i in range(n+1):
        if i in (0, n) and (tg if i == 0 else td): 
            if i == 0: continue
        tube([(X(d)[0]+(X(d)[1]-X(d)[0])*i/n, -d-.006, z+.008) for d, z in pr], .020, 'mfe', F3(5, 4, 3), L=9); LOIN or tube([(X(.02)[0]+(X(.02)[1]-X(.02)[0])*i/n, -.02, 4.18), (X(D)[0]+(X(D)[1]-X(D)[0])*i/n, -D+.05, 4.33)], .014, 'mfe', 4, L=9)
    LOIN or [lisr([(X(1.2)[0]+(X(1.2)[1]-X(1.2)[0])*(i+u)/n, -1.20, 4.27-.075*math.sin(u*pi)) for u in (0, .25, .5, .75, 1)], .005, 'fno', 3, 2) for i in range(n)]
    for s, t in ((0, tg), (1, td)):   # le bout libre : la joue de verre
        if not t: G.add([(X(d)[s], -d, z) for d, z in pr]+[(X(0)[s], 0, 4.34)], [np.arange(len(pr)+1)[None] if s else np.arange(len(pr)+1)[::-1][None]], 'mt2', L=9)
def drapeau_m(x, z, h=1.22):   # l'enseigne en drapeau : le panneau rouge, les arches des deux côtés
    [bt(x-.02, x+.02, -.30, 0, z+q, z+q+.04, 'mfe') for q in (.14, h-.18)]; brut(x-.075, x+.075, -1.18, -.26, z, z+h, 'mr2')
    G.objet(N('lum_'+CQ))
    for s in S2:
        with G.at(x+s*.078, -.72, 0, rz=s*pi/2): quad_(-.43, .43, 0, z+.03, z+h-.03, 'mro'); arches(0, z+.36, .62, -.004, ep=.02); LOIN or lettres("McDonald's", 0, -.006, z+.15, .105, .002, 'mbl', SAN, .95)
    G.objet(N(CUR))
def jardiniere(a, b, y, z, seed):   # les plantes du balcon
    bt(a, b, y-.16, y+.12, z, z+.20, 'mfe', .01); R = np.random.default_rng(seed)
    for _ in range(int((b-a)*F3(90, 44, 14))):
        x = a+(b-a)*R.random(); r = (.055+.04*R.random())*F3(1, 1.3, 2.1); h = .10+.42*R.random()**1.4; p = np.array([x, y-.02-.16*R.random(), z+.18+(h if R.random() < .68 else -h*.7)]); a_ = R.random()*6.28; u = np.array([math.cos(a_), .3*R.normal(), math.sin(a_)])*r; v = np.array([-math.sin(a_), -.45, math.cos(a_)])*r*.75
        G.add([tuple(p-u), tuple(p-v), tuple(p+u), tuple(p+v)], [np.array([[0, 1, 2, 3]]) if np.cross(u, v)[1] < 0 else np.array([[3, 2, 1, 0]])], ('fli', 'fl2', 'fl3')[int(R.random()*3)], L=9)
def facade(W, baies, tg, td, dr=(), por=None, k0=0):
    pierre(W, baies); A, B = -W/2, W/2; bandeau_m(A-(.09*tg if tg else -.12), B+(.09*td if td else -.12)); [baie(a, b, i, i == por) for i, (a, b) in enumerate(baies)]; marquise(W, tg, td, k0); [drapeau_m(x, 5.32) for x in dr]
def enseignes(W, baies, tg, td, dr=(), por=None, k0=0):   # ce qui s'allume : les lettres, les arches
    z = Z1+.05; h = ZF-z; cs = (0,) if W < 4 else (-W*.26, W*.24)
    for c in cs: lettres("McDonald's", c+(.0 if W < 4 else .22), -.094, z+.165, .27 if W > 4 else .235, .02, 'mbl', SAN, .93); W > 4 and arches(c-1.02, z+.10, .42, -.092, ep=.02)
    if por is not None and W > 4: a, b = baies[por]; bt(a+.02, b-.02, -.03, .06, 2.70, 3.02, 'mro'); LOIN or lettres('VENTE À EMPORTER', (a+b)/2, -.032, 2.81, .095, .003, 'mbl', SAN)
    if W < 4: bt(-.80, .80, .0, .08, 2.72, 2.98, 'mro'); LOIN or lettres('OUVERT 7 JOURS SUR 7', 0, -.003, 2.80, .085, .003, 'mbl', SAN); arches(0, 5.22, .95, -.16, ep=.05)
# ---- ce qu'on voit dedans : la salle du bas, la salle de l'étage
def salle(W, baies, tg, td, cote, por=None, k0=0):
    A, B = -W/2, W/2; D = 2.86; y0 = .20; xa = lambda y: A+max(0, y)*tg*.995; xb = lambda y: B-max(0, y)*td*.995
    def plan(z, m, s, d=D): G.add([(xa(y0), y0, z), (xb(y0), y0, z), (xb(d), d, z), (xa(d), d, z)], [np.array([[0, 1, 2, 3]] if s > 0 else [[3, 2, 1, 0]])], m, L=9)
    plan(.03, 'iso', 1); plan(3.42, 'imc', -1); quad_(xa(D), xb(D), D, .03, 3.42, 'imc'); quad_(xa(D), xb(D), D-.004, .03, .95, 'ica'); quad_(xa(D), xb(D), D-.006, .95, 1.01, 'mja'); quad_(xa(D), xb(D), D-.006, 3.02, 3.30, 'mro')
    quad_(xa(.36), xb(.36), .36, 3.42, ZG, 'imc'); d2 = 2.3; plan(ZG-.12, 'ica', 1, d2); plan(6.72, 'imc', -1, d2); quad_(xa(d2), xb(d2), d2, ZG-.12, 6.72, 'ijau'); quad_(xa(d2), xb(d2), d2-.004, 5.9, 6.02, 'mro'); quad_(xa(d2), xb(d2), d2-.004, ZG-.12, 5.55, 'ica')
    for t, x in ((tg, A+.02), (td, B-.02)):
        if not t: s = 1 if x < 0 else -1; nappe([[(x, y, z) for y in (y0, D)] for z in (.03, 6.72)], 'imc', vers=(s, 0, 0), L=9)
    for a, b in baies:   # à l'étage : les globes, les dossiers, les plantes derrière les vitres
        for x in np.linspace(a, b, 4)[1:-1]: boule(x, 1.0, 6.30, .13, 'ilu', nu=9, nv=6); LOIN or tube([(x, 1.0, 6.4), (x, 1.0, 6.72)], .008, 'ibn', 3, L=9)
        for x in np.linspace(a+.35, b-.35, 3): bt(x-.20, x+.20, .62, .66, ZG+.02, ZG+.46, 'mro', .02) if W > 4 else None
    lampe_ = lambda x, y: (tube([(x, y, 2.60), (x, y, 3.42)], .007, 'ibn', 3, L=9), lathe(x, y, 2.34, [(.20, 0), (.16, .10), (.05, .19), (.02, .26)], 'mja', F3(12, 8, 6), L=9), boule(x, y, 2.35, .07, 'ilu', nu=8, nv=5))
    if W < 4: quad_(-.5, .5, D-.4, .03, 2.6, 'imc') if 0 else None; return
    if cote == 1:   # vers le boulevard : le comptoir, les menus lumineux
        x0, x1 = A+.7, xb(D)-.5; bt(x0, x1, 1.75, 2.25, .03, 1.02, 'mro'); bt(x0-.05, x1+.05, 1.70, 2.30, 1.02, 1.08, 'iac'); bt(x0, x1, 1.74, 1.75, .62, .70, 'mja'); LOIN or [logo(x, .36, .52, .36, 1.745) for x in AFR(x0+.9, x1-.4, 1.9)]
        for i, x in enumerate(AFR(x0+.85, x1-.6, 1.62)):
            bt(x-.76, x+.76, 2.56, 2.66, 1.98, 2.92, 'ibn'); quad_(x-.72, x+.72, 2.555, 2.02, 2.88, 'ibc' if i % 2 else 'ilu'); y = 2.550
            (burger(x-.36, 2.62, .44, y, 0, i % 3), burger(x+.34, 2.62, .38, y, 0, (i+1) % 3)) if i % 3 == 0 else (frites(x-.42, 2.58, .24, y), gobelet(x, 2.60, .19, y), glace(x+.42, 2.60, .22, y)) if i % 3 == 1 else [burger(x+u, 2.62, .38, y, 0, j) for j, u in enumerate((-.45, 0, .45))]
            LOIN or [(quad_(x-.62, x-.62+l, y, z, z+.030, 'ibn'), quad_(x+.46, x+.62, y, z, z+.030, 'iro_')) for z, l in ((2.36, .72), (2.28, .56), (2.20, .80), (2.12, .62))]; bt(x-.21, x+.21, 1.82, 2.14, 1.08, 1.36, 'iac'); quad_(x-.16, x+.16, 1.815, 1.14, 1.31, 'ibn')
        [lampe_(x, 1.15) for x in AFR(x0+.9, x1-.4, 1.9)]
    else:
        for i, x in enumerate(AFR(xa(1.6)+.9, B-.9, 1.95)):
            if por is not None and baies[por][0]-.5 < x < baies[por][1]+.5: continue
            y = 1.45+(.30 if i % 2 else 0); lathe(x, y, .03, [(.24, 0), (.22, .03), (.04, .06), (.04, .70), (.40, .72), (.40, .76), (0, .76)], 'ica', F3(16, 10, 6), L=9)
            for s in S2: q = x+s*.62; bt(q-.19, q+.19, y-.19, y+.19, .45, .49, 'mro'); bt(*sorted((q+s*.17, q+s*.20)), y-.19, y+.19, .49, .92, 'mro'); LOIN or [tube([(q+u*.16, y+v*.16, .03), (q+u*.16, y+v*.16, .46)], .011, 'iac', 4, L=9) for u in S2 for v in S2]
            LOIN or (bt(x-.19, x+.19, y-.30, y-.04, .80, .815, 'ic2'), burger(x-.07, .88, .17, y-.17, 0, i % 3), gobelet(x+.11, .89, .085, y-.16), frites(x+.02, .86, .09, y-.20)); lampe_(x, y); (i % 3 == 1) and affiche(x+.9, 1.30, .75, 1.15, D-.01, i+2)
    for i, (a, b) in enumerate(baies):
        if i == por: continue
        V = np.linspace(a, b, 4); [affiche((V[j]+V[j+1])/2, 1.10, .72, 1.28, .215, (i*2+j*5+k0) % 6) for j in ((0, 2) if i % 2 else (1,))]
TB, TF = math.tan(.4225), math.tan(.4775); WB, WC_, WF = 11.79, 2.88, 14.21; PB = [(-5.35, -2.40), (-1.80, 1.15), (1.75, 4.70)]; PC = [(-.92, .92)]; PF = [(-5.95, -3.0), (-2.4, .55), (1.15, 2.75), (3.35, 6.45)]
def tout(loin):
    global LOIN, R_, NR, CUR, CQ
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for CQ, W, bs, tg, td, dr, por, co in (('mcb', WB, PB, 0, TB, (-5.62,), None, 1), ('mcc', WC_, PC, TB, TF, (), 0, 0), ('mcf', WF, PF, TF, 0, (6.78,), 2, -1)):
        CUR = 'p_'+CQ; G.objet(N(CUR)); facade(W, bs, tg, td, dr, por, co+1); W < 4 and jardiniere(-1.25, 1.25, -.06, ZG-.02, 5)
        CUR = 'i_'+CQ; G.objet(N(CUR)); salle(W, bs, tg, td, co, por, co+1); CUR = 'lum_'+CQ; G.objet(N(CUR)); enseignes(W, bs, tg, td, dr, por, co+1)
if __name__ == '__main__':
    tout(False); tout(True)
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    finition('macdo', sols={}, vu=tuple(p+q for p in ('i_', 'lum_') for q in ('mcb', 'mcc', 'mcf')), r_l=.06, clair=.0)

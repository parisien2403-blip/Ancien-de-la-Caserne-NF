# De Poissonnière à Cadet : l'immeuble aux arcades de marbre noir et la porte rouge de la rue Papillon, le mât à l'horloge de la place, les lanternes murales et les étals du marché de la rue Cadet (d'après les vues de rue Panoramax)
#   python cadet.py <dossier> [échantillons] [leger|compte|apercu]     Repère : la façade à y = 0, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
for n, c, k in (('mno', '#24221f', dict(refl=.5, rough=.25)), ('mno2', '#38342f', dict(refl=.5, rough=.3)), ('lait', '#c89b4a', dict(metal=1, rough=.35)), ('cad', '#1d1d1f', {}), ('rideau_', '#d8cbb0', {}), ('fond_', '#6a3f22', {}), ('ampo', '#ffe6b0', {}), ('rge', '#8e2430', {}), ('rge2', '#74202a', {}), ('bleu_', '#2a4f9a', {}), ('fnte', '#26302c', {}), ('blanc_', '#f4f1e8', {}), ('noir_', '#141416', {}), ('verre_l', '#f3e2b8', {}), ('boisc', '#b98d58', {}), ('boisf', '#7a5634', {}), ('gazon', '#3f7a3a', {}), ('ardo', '#2a2e30', {}), ('craie', '#f2efe2', {}), ('zing', '#9aa4aa', {}), ('glace', '#dfeaf0', {}), ('pomr', '#b8322a', {}), ('pomv', '#8fae3c', {}), ('oran', '#e0821f', {}), ('citr', '#e8c832', {}), ('tomat', '#cf3a24', {}), ('sala', '#6f9a3e', {}), ('salc', '#a9c46a', {}), ('auber', '#3c2440', {}), ('caro', '#d8702a', {}), ('chou', '#dfe3cf', {}), ('pois1', '#8fa3ae', {}), ('pois2', '#c9d2d4', {}), ('saum', '#d98a66', {}), ('crev', '#dd8f78', {}), ('from1', '#e6cf96', {}), ('from2', '#c98f3c', {}), ('from3', '#ece6d4', {}), ('cuiv', '#b5652f', dict(metal=1, rough=.35)), ('seau', '#7d8a90', {}), ('tigev', '#4f7f3a', {}), ('fl1', '#d63a4a', {}), ('fl2', '#f0c23a', {}), ('fl3', '#f4eef0', {}), ('fl4', '#8a5ab0', {}), ('fl5', '#e88ab0', {}), ('pierp', '#e2cda0', dict(tex='taille', ech=1.5)), ('pierj', '#cdb88c', dict(tex='taille', ech=1.5))): mat(n, c, **k)
def bt_(x0, x1, y0, y1, z0, z1, m, b=.006): lz(*sorted((x0, x1)), y0, y1, z0, z1, m, b, 9)
def disque_y(x, y, z, prof, m, n):   # un tour d'axe y (vers l'avant)
    A = np.linspace(0, 2*pi, n+1); nappe([[(x+r*math.sin(a), y-h, z+r*math.cos(a)) for a in A] for r, h in prof], m, L=9)
def flanc(x, y0, y1, z0, z1, m, s): nappe([[(x, y, z) for y in (y0, y1)] for z in (z0, z1)], m, vers=(s, 0, 0), L=9)
def arc_(cx, zs, R, y0, y1, x0, x1, zt, m, m2):   # le mur percé d'un plein cintre : le tympan, l'intrados
    T = np.linspace(0, pi, F3(25, 13, 7)); C = [(cx+R*math.cos(t), zs+R*math.sin(t)) for t in T]; nappe([[(x, y0, z) for x, z in C], [(max(x0, min(x1, cx+(x-cx)*9 if abs(x-cx) > R*.98 else x)), y0, zt) for x, z in C]], m, vers=(0, -1, 0), L=2)
    [bt_(cx+s*R, x1 if s > 0 else x0, y0, y0+.03, zs, zs+.01, m, 0) for s in S2]; nappe([[(x, y, z) for x, z in C] for y in (y0, y1)], m2, vers=(0, 0, -1), L=9)
def arcade():   # une travée : la grande baie cintrée et la baie étroite, entre des piles de marbre noir
    F = -.40; bt_(-2.1, 2.1, F-.05, 0, 0, .42, 'mno', .015); [bt_(a, b, F, 0, .42, 3.92, 'mno', .012) for a, b in ((-2.1, -1.70), (.60, 1.12), (1.88, 2.1))]
    arc_(-.55, 2.60, 1.15, F, -.08, -1.70, .60, 3.92, 'mno', 'mno2'); bt_(1.12, 1.88, F, 0, 3.55, 3.92, 'mno'); bt_(-2.1, 2.1, F-.02, 0, 3.92, 4.12, 'mno2', .01)
    bande(-2.1, 2.1, [(-F, 4.10), (-F+.10, 4.14), (-F+.14, 4.22), (-F+.22, 4.26), (-F+.24, 4.34), (0, 4.38)], 'mno2'); [bt_(x-.17, x+.17, F-.035, F, 2.36, 2.60, 'mno2', .01) for x in (-1.90, .86)]
    if not LOIN: tube([(-.55+1.21*math.cos(t), F-.01, 2.60+1.21*math.sin(t)) for t in np.linspace(0, pi, 25)], .032, 'mno2', 6, L=9)
    for x0, x1, z1, c in ((-1.70, .60, 2.60, 1), (1.12, 1.88, 3.55, 0)):   # les châssis de fer
        y = -.20; [bt_(x-.022, x+.022, y-.03, y+.03, .42, z1, 'cad') for x in ((x0+.02, x0+.76, x1-.76, x1-.02) if c else (x0+.02, x1-.02))]; [bt_(x0, x1, y-.03, y+.03, z-.022, z+.022, 'cad') for z in ((.62, 2.60) if c else (.62, 2.60, 3.53))]
        if c: [tube([(-.55+.02*math.cos(t), y, 2.6), (-.55+1.13*math.cos(t), y, 2.6+1.13*math.sin(t))], .018, 'cad', 5, L=9) for t in (pi*.28, pi*.5, pi*.72)]
    for x in (-1.90, .86):   # les appliques de laiton
        lathe(x, F-.075, 1.92, [(.0, 0), (.035, .01), (.05, .08), (.05, .30), (.035, .37), (0, .38)], 'lait', F3(12, 8, 5), L=9); bt_(x-.05, x+.05, F-.03, F, 2.00, 2.22, 'lait')
def arcade_in():   # derrière les vitres : la salle chaude, les rideaux, les suspensions
    nappe([[(x, -.05, z) for x in (-1.72, .62)] for z in (.42, 3.78)], 'fond_', vers=(0, -1, 0), L=9); nappe([[(x, -.05, z) for x in (1.1, 1.9)] for z in (.42, 3.56)], 'fond_', vers=(0, -1, 0), L=9)
    for a, b in ((-1.68, -1.12), (.02, .58), (1.14, 1.42), (1.60, 1.86)):
        X = np.linspace(a, b, F3(25, 13, 5)); nappe([[(x, -.105+.025*math.sin((x-a)*60), z) for x in X] for z in (.46, 2.0, 3.5 if a > 1 else 2.62)], 'rideau_', vers=(0, -1, 0), L=9)
    for x, z in ((-.85, 2.35), (-.25, 2.75), (-.55, 1.95), (1.51, 2.5)): tube([(x, -.13, z), (x, -.13, 3.5)], .006, 'noir_', 3, L=9); lathe(x, -.13, z-.02, [(.10, -.02), (.09, .02), (.03, .10), (0, .11)], 'lait', F3(12, 8, 5), L=9); boule(x, -.13, z-.03, .045, 'ampo', nu=8, nv=5)
    bt_(-1.0, -.1, -.12, -.06, .46, 1.12, 'boisf'); [lathe(-.95+.16*k, -.10, 1.12, [(.022, 0), (.022, .13), (.009, .18), (.009, .24), (0, .24)], ('gazon', 'cuiv', 'rge')[k % 3], 6, L=9) for k in range(6)]
def pierre(L_, ouv, R):   # le rez-de-chaussée de pierre à refends, ouvert d'une baie droite et d'une demi-lune
    F = -.20; w = L_/2; zt = 4.34; h = 2.72; zs = 2.98; n = 11
    for i in range(n):
        a, b = i*zt/n, (i+1)*zt/n
        for s in S2:
            x = ouv if b <= h+.05 else R+.14
            if a > zs: x = max(.0, math.sqrt(max(0, (R+.14)**2-(max(a, zs)-zs)**2)))
            bt_(s*x, s*w, F, 0, a+.012, b-.012, 'pierp', .012)
    bt_(-w, w, F+.03, 0, 0, zt, 'pierj', 0) if False else [bt_(s*(ouv), s*w, F+.03, 0, 0, h, 'pierj', 0) for s in S2]; bt_(-w, w, F-.03, 0, h, zs-.02, 'pierp', .015)
    T = np.linspace(0, pi, F3(21, 13, 7)); [nappe([[(r*math.cos(t), F-e, zs+r*math.sin(t)) for t in T] for r, e in ((R, -.12), (R, .03), (R+.14, .03), (R+.16, 0), (R+.16, -.03))], 'pierp', vers=(0, -1, 0), L=9)]; nappe([[(q*math.cos(t), F+.04, zs+q*math.sin(t)) for t in T] if q else [(0, F+.04, zt)]*len(T) for q in (R+.1, R+.75)], 'pierj', vers=(0, -1, 0), L=9)
    bt_(-w, w, F-.05, 0, 0, .34, 'pierj', .015); bande(-w, w, [(-F, zt-.05), (-F+.08, zt-.02), (-F+.12, zt+.06), (0, zt+.10)], 'pierp')
    # la fenêtre en demi-lune : les petits bois rayonnants, la jardinière
    nappe([[(q*math.cos(t), -.06, zs+q*math.sin(t)) for t in T] for q in (.01, R)], 'rideau_', vers=(0, -1, 0), L=9); [tube([(.0, -.10, zs), (R*math.cos(t), -.10, zs+R*math.sin(t))], .022, 'blanc_', 5, L=9) for t in (pi*.25, pi*.5, pi*.75)]; tube([(R*.5*math.cos(t), -.10, zs+R*.5*math.sin(t)) for t in T], .018, 'blanc_', 5, L=9); bt_(-R, R, -.13, -.06, zs, zs+.05, 'blanc_')
    bt_(-.75, .75, F-.20, F-.02, zs+.0, zs+.17, 'pomr' if ouv > 1.3 else 'gazon', .015); [boule(R_.uniform(-.7, .7), F-.11+R_.uniform(-.06, .06), zs+.20+R_.uniform(0, .10), .045, ('tigev', 'tigev', 'fl1', 'fl5')[k % 4], nu=6, nv=4) for k in range(F3(46, 24, 10))]
def porte():   # la porte cochère rouge : deux vantaux à panneaux, le guichet, les heurtoirs, les chasse-roues
    pierre(4.4, 1.45, 1.12); y = -.10
    for s in S2:
        bt_(s*.01, s*1.45, y, 0, .04, 2.72, 'rge', .01); bt_(s*1.38, s*1.47, y-.05, 0, 0, 2.72, 'rge2')
        for z0, z1 in ((.18, .92), (1.08, 1.95), (2.10, 2.60)): bt_(s*.14, s*1.30, y-.03, y, z0, z1, 'rge2', .012); bt_(s*.24, s*1.20, y-.05, y-.03, z0+.09, z1-.09, 'rge', .012)
        bt_(s*.0, s*.06, y-.05, y, .04, 2.72, 'rge2'); boule(s*.17, y-.06, 1.15, .035, 'lait', nu=8, nv=6); LOIN or tube([(s*.72+.07*math.cos(t), y-.07, 1.48+.07*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .012, 'lait', 5, L=9); lathe(s*1.62, -.36, 0, [(.13, 0), (.12, .10), (.08, .40), (.09, .46), (.05, .55), (0, .56)], 'fnte', F3(12, 8, 5), L=9)
def comptoir():   # la boutique sous la demi-lune : la devanture rouge, sa porte, ses soubassements
    pierre(4.4, 1.70, 1.12); y = -.24; [bt_(s*1.52, s*1.72, y-.03, 0, 0, 2.72, 'rge', .01) for s in S2]; bt_(-1.72, 1.72, y-.08, 0, 2.30, 2.74, 'rge', .012); bt_(-1.60, 1.60, y-.10, y-.08, 2.36, 2.66, 'rge2', .01); bt_(-1.52, .50, y, 0, 0, .52, 'rge', .01); [bt_(a, b, y-.02, y, .10, .42, 'rge2', .01) for a, b in ((-1.44, -.55), (-.45, .42))]
    [bt_(x-.03, x+.03, y, y+.06, .5, 2.32, 'rge2') for x in (-1.50, -.50, .50, 1.50)]; bt_(-1.52, .52, y-.03, y+.06, .50, .56, 'rge2'); bt_(.56, 1.46, y+.02, 0, .02, .50, 'rge2', .01); [bt_(x-.05, x+.05, y+.02, y+.06, .5, 2.28, 'rge2') for x in (.60, 1.42)]; boule(.72, y-.02, 1.05, .03, 'lait', nu=8, nv=6); bt_(-1.52, 1.52, y, y+.05, 1.92, 1.97, 'rge2')
def comptoir_in():   # l'étalage : les étagères de bocaux, de boîtes et de papillons encadrés
    nappe([[(x, -.02, z) for x in (-1.5, 1.5)] for z in (.5, 2.32)], 'rideau_', vers=(0, -1, 0), L=9)
    for i, z in enumerate((.60, 1.02, 1.46)):
        bt_(-1.46, .46, -.17, -.02, z-.03, z, 'boisc')
        for k in range(F3(15, 15, 8)):
            x = -1.38+k*1.76/F3(14, 14, 7); m = ('citr', 'gazon', 'pomr', 'bleu_', 'boisc', 'from3', 'fl4')[(k*3+i*2) % 7]
            if (k+i) % 3: lathe(x, -.10, z, [(.05, 0), (.052, .17), (.035, .20), (.04, .21), (.04, .25), (0, .25)], m, F3(10, 7, 5), L=9)
            else: bt_(x-.05, x+.05, -.15, -.05, z, z+.20+.05*(k % 2), m)
    for k in range(4): x = -1.2+k*.46; bt_(x-.17, x+.17, -.05, -.03, 1.98, 2.27, 'boisf'); bt_(x-.14, x+.14, -.06, -.05, 2.01, 2.24, 'blanc_'); [boule(x+s*.05, -.065, 2.14+q, .038, ('oran', 'bleu_', 'citr', 'fl4')[k], (1, .15, .8), 8, 5) for s in S2 for q in (.02, -.03)]
def mat_horloge():   # le mât, ses deux coupoles, l'horloge octogonale à deux cadrans
    lathe(0, 0, 0, [(.20, 0), (.20, .06), (.13, .12), (.12, .95), (.09, 1.05), (.075, 3.4), (.05, 7.0), (.03, 7.6)], 'fnte', F3(14, 9, 6), L=9); [lisr([(0, 0, 7.0), (s*.45, 0, 7.45), (s*1.25, 0, 7.62)], [.035, .03, .022], 'fnte', F3(8, 6, 4), F3(7, 4, 2)) for s in S2]
    [lathe(s*1.35, 0, 7.50, [(.42, .02), (.43, .06), (.30, .15), (.08, .22), (0, .23)], 'fnte', F3(22, 12, 8), L=9) for s in S2]; disque_y(0, .19, 4.35, [(.44, 0), (.46, .02), (.46, .36), (.44, .38), (0, .38)], 'fnte', 8)
    for s, rz in ((1, 0), (-1, pi)):
        with G.at(0, 0, 0, rz=rz):
            disque_y(0, -.185, 4.35, [(.36, 0), (.36, .022), (0, .022)], 'blanc_', F3(28, 16, 10)); [bt_(-.012, .012, -.216, -.208, 0, .001, 'noir_')] if False else None
            for k in range(12): a = k*pi/6; r0, r1, e = (.24, .32, .016) if k % 3 == 0 else (.28, .32, .010); G.add([(math.sin(a)*r+math.cos(a)*u*e, -.212, 4.35+math.cos(a)*r-math.sin(a)*u*e) for r, u in ((r0, -1), (r0, 1), (r1, 1), (r1, -1))], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'noir_', L=9)
            for a, l, e in ((-1.15, .17, .018), (.95, .27, .012)): G.add([(math.sin(a)*r+math.cos(a)*u*e, -.218, 4.35+math.cos(a)*r-math.sin(a)*u*e) for r, u in ((-.05, -1), (-.05, 1), (l, .5), (l, -.5))], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'noir_', L=9)
def lanterne():   # la lanterne murale et sa console de fer forgé
    lisr([(0, 0, .55), (0, -.55, .72), (0, -1.05, .60)], .022, 'fnte', F3(8, 6, 4), F3(8, 5, 2)); LOIN or [tube([(0, -c-(r*(1-.82*t))*math.cos(a0+t*2.3*pi), z+(r*(1-.82*t))*math.sin(a0+t*2.3*pi)) for t in np.linspace(0, 1, 19)], .013, 'fnte', 5, L=9) for c, z, r, a0 in ((.25, .38, .20, pi/2), (.62, .52, .13, pi/2))]; bt_(-.05, .05, -.03, 0, 0, .75, 'fnte')
    tube([(0, 0, .05), (0, -.30, .22), (0, -.55, .70)], .015, 'fnte', 5, L=9); tube([(0, -1.05, .60), (0, -1.05, .42)], .014, 'fnte', 5, L=9); lathe(0, -1.05, .10, [(.24, 0), (.20, .10), (.09, .22), (.09, .27), (.03, .33), (0, .34)], 'fnte', 6, L=9); q = lambda a, r, z: (r*math.cos(a), -1.05+r*math.sin(a), z); [tube([q(a, .21, .10), q(a, .12, -.36)], .012, 'fnte', 4, L=9) for a in np.arange(6)*pi/3]; lathe(0, -1.05, -.42, [(0, 0), (.04, .02), (.13, .05), (.13, .08), (0, .08)], 'fnte', 6, L=9)
def potelet(): lathe(0, 0, 0, [(.075, 0), (.075, .05), (.055, .08), (.050, .12), (.042, .60), (.055, .63), (.055, .67), (.040, .70), (.040, .82), (.052, .84), (.030, .87)], 'fnte', F3(14, 8, 5), L=9); boule(0, 0, .925, .060, 'blanc_', nu=F3(12, 8, 5), nv=F3(8, 5, 3))
def ardoise(x, y, z, m='craie'): bt_(x-.09, x+.09, y-.008, y+.008, z, z+.13, 'ardo', .003); LOIN or [bt_(x-.06, x+.03+.03*k, y-.012, y-.008, z+.08-.035*k, z+.092-.035*k, m, 0) for k in range(2)]
def treteau(jupe='gazon', l=2.2):
    bt_(-l/2, l/2, -.95, -.05, .62, .67, 'boisf'); X = np.linspace(-l/2, l/2, F3(45, 23, 9)); nappe([[(x, -.95-.02*(1+math.sin(x*36))*(1 if z < .6 else .3), z) for x in X] for z in (.06, .40, .68)], jupe, vers=(0, -1, 0), L=9); [flanc(s*l/2, -.95, -.05, .06, .67, jupe, s) for s in S2]
def cagette(x, w, y0, y1, z0, z1, m='boisc'):   # une cagette inclinée
    for a, b in ((x-w/2, x-w/2+.012), (x+w/2-.012, x+w/2)): nappe([[(q, y0, z0), (q, y1, z1)] for q in (a, b)], m, vers=(0, 0, -1), L=9); [nappe([[(q, y0, z0+h), (q, y1, z1+h)] for h in (0, .12)], m, vers=(s, 0, 0), L=9) for q, s in ((a, -1), (b, 1))]
    bt_(x-w/2, x+w/2, y0-.012, y0, z0-.01, z0+.11, m); nappe([[(q, y0, z0+.03), (q, y1, z1+.03)] for q in (x-w/2, x+w/2)], m, vers=(0, 0, 1), L=9)
def tas(x, w, y0, y1, z0, z1, m, r, s=(1, 1, 1)):   # des fruits bien rangés dans leur cagette
    f = 1 if not LOIN else 1.7; nx, ny = max(1, int(w/(2*r*s[0]*f))), max(1, int((y1-y0)/(2*r*s[1]*f)))
    for i in range(nx):
        for j in range(ny): t = (j+.5)/ny; boule(x-w/2+w*(i+.5+(.25 if j % 2 else -.1)*.4)/nx, y0+(y1-y0)*t, z0+(z1-z0)*t+.06+r*.5+R_.uniform(-.008, .012), r*f, m if isinstance(m, str) else m[(i+j) % len(m)], s, F3(9, 7, 5), F3(6, 5, 3))
def fruits():
    treteau(); L_ = [('pomr', .042), ('oran', .044), ('tomat', .040), ('citr', .036), ('pomv', .042)]; M = [(('sala', 'salc'), .085, (1, 1, .7)), ('caro', .028, (.8, 2.6, .8)), ('chou', .085, (1, 1, .85)), ('auber', .042, (.9, 1.9, .9)), (('tomat', 'citr'), .042, (1, 1, .9))]
    for k in range(5): x = -.88+.44*k; m, r = L_[k]; cagette(x, .41, -.93, -.52, .70, .84); tas(x, .37, -.90, -.55, .70, .84, m, r); m, r, s = M[k]; cagette(x, .41, -.48, -.08, .90, 1.06); tas(x, .37, -.45, -.10, .90, 1.06, m, r, s); ardoise(x, -.96, .80); ardoise(x+.05, -.50, 1.02)
    bt_(-1.08, 1.08, -.48, -.06, .67, .88, 'boisf'); LOIN or [bt_(1.16+.0*k, 1.62, -.75, -.35, .02+.17*k, .16+.17*k, 'boisc') for k in range(3)]; tas(1.39, .40, -.72, -.38, .40, .40, ('pomv', 'pomr'), .042)
def poissons():
    treteau('blanc_'); bt_(-1.1, 1.1, -.95, -.05, .67, .72, 'zing'); X, Y = np.linspace(-1.06, 1.06, F3(38, 20, 8)), np.linspace(-.92, -.08, F3(16, 9, 4)); nappe([[(x, y, .76+(y+.92)*.22+.012*math.sin(x*31+y*17)+.012*math.sin(x*53-y*41)) for x in X] for y in Y], 'glace', vers=(0, 0, 1), L=9)
    for k in range(F3(15, 15, 8)):
        x = -.98+.60*k/F3(7, 7, 4)*1.0; j = k // F3(8, 8, 4); k_ = k % F3(8, 8, 4); x = -.98+k_*(.135 if not LOIN else .27); y = -.72+.42*j; z = .80+(y+.92)*.22; m = ('pois1', 'pois2')[j]; boule(x, y, z, .15, m, (.27, 1, .30), F3(9, 7, 5), F3(7, 5, 3)); G.add([(x, y+.13, z), (x-.05, y+.21, z+.01), (x, y+.18, z+.005), (x+.05, y+.21, z+.01)], [np.array([[0, 3, 2, 1]])], m, L=9); LOIN or [boule(x+s*.03, y-.115, z+.015, .010, 'noir_', nu=5, nv=3) for s in S2]
    [bt_(x-.07, x+.07, -.80, -.50, .80, .86, 'saum', .02) for x in (.22, .40, .58)]; [boule(.86+R_.uniform(-.15, .15), -.68+R_.uniform(-.14, .14), .84+R_.uniform(0, .05), .030, 'crev', (1, 1.5, .8), 6, 4) for _ in range(F3(46, 26, 10))]; [lathe(.30+.19*k, -.28, .90, [(0, 0), (.05, .01), (.07, .04), (0, .05)], 'pois2', F3(10, 7, 5), L=9) for k in range(4)]; [boule(R_.uniform(-1, 1), R_.uniform(-.5, -.42), .90, .032, 'citr', nu=7, nv=5) for _ in range(7)]; [ardoise(x, -.94, .78) for x in (-.8, -.3, .4, .86)]
def fromages():
    treteau('blanc_'); bt_(-1.1, 1.1, -.95, -.05, .67, .70, 'boisc'); [bt_(-1.05, 1.05, -.45+.0, -.06, .70, .92, 'boisc')]
    for k in range(7): x = -.92+.307*k; m = ('from1', 'from3', 'from2', 'from3', 'from1', 'from2', 'from3')[k]; lathe(x, -.72, .70, [(.125, 0), (.135, .03), (.135, .07+.02*(k % 2)), (.12, .10+.02*(k % 2)), (0, .10+.02*(k % 2))], m, F3(20, 12, 7), L=9); LOIN or k % 2 or lathe(x, -.72, .82, [(.09, 0), (.095, .03), (.08, .05), (0, .05)], 'from3', 16, L=9); ardoise(x, -.94, .71)
    for k in range(4): x = -.80+.53*k; lathe(x, -.26, .92, [(.20, 0), (.21, .03), (.21, .15), (.19, .18), (0, .18)], ('from2', 'from1')[k % 2], F3(24, 14, 8), L=9); k % 2 and lathe(x, -.26, 1.10, [(.15, 0), (.155, .03), (.155, .10), (0, .11)], 'from2', F3(20, 12, 7), L=9)
def fleurs_():
    [bt_(-1.1, 1.1, a, b, 0, z, 'boisf') for a, b, z in ((-.62, -.05, .30), (-.34, -.05, .58))]; k = 0
    for j, (y, z0) in enumerate(((-.80, 0), (-.48, .30), (-.20, .58))):
        for i in range(6):
            x = -.90+.36*i+R_.uniform(-.02, .02); lathe(x, y, z0, [(.10, 0), (.135, .26), (.145, .27), (.12, .24), (0, .24)], 'seau', F3(12, 8, 5), L=9); m = ('fl1', 'fl2', 'fl3', 'fl4', 'fl5')[(i*2+j) % 5]; k += 1; boule(x, y, z0+.36, .13, 'tigev', (1, 1, .9), F3(9, 7, 5), F3(6, 5, 3))
            for q in range(F3(16, 10, 5)): a, r = q*2.4, .16*math.sqrt((q+.5)/F3(16, 10, 5)); boule(x+r*math.cos(a), y+r*math.sin(a)*.8, z0+.52-r*r*3+R_.uniform(-.02, .02), .042 if not LOIN else .07, m, (1, 1, .8), F3(7, 6, 4), F3(5, 4, 3))
    [ardoise(x, -.96, .10) for x in (-.7, .0, .7)]
def carre_():
    for n, f in (('cd_arc', arcade), ('i_arc', arcade_in), ('cd_por', porte), ('cd_cpt', comptoir), ('i_cpt', comptoir_in), ('cd_hor', mat_horloge), ('cd_lan', lanterne), ('cd_ptl', potelet), ('cd_fru', fruits), ('cd_poi', poissons), ('cd_fro', fromages), ('cd_fle', fleurs_)): G.objet(N(n)); f()
    G.objet(N('lum_hor')); [lathe(s*1.35, 0, 7.44, [(0, 0), (.22, .02), (.36, .08), (0, .09)], 'verre_l', F3(16, 10, 6), L=9) for s in S2]
    G.objet(N('lum_lan')); lathe(0, -1.05, -.35, [(.10, 0), (.185, .44), (0, .45)], 'verre_l', 6, L=9)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; carre_()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('cadet', sols={}, vu=('i_arc', 'i_cpt', 'lum_hor', 'lum_lan'), r_l=.05, clair=.16)

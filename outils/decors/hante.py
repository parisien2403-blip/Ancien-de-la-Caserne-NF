# L'appartement hanté, premier étage de l'escalier C : trois chambres (les parents, le frère, les sœurs), salon, cuisine, couloir, la douche, les toilettes, et la chambre du fond ; meublé comme en 1979
#   python hante.py <dossier> [échantillons] [leger|compte]     Repère : x vers l'est, y vers le nord, z en haut. b_* : les pièces ; o_* : ce qui bouge (chacun autour de son pivot)
#   Six lumières séparées par sommet : J = (la lune, le salon, le couloir), L = (la cuisine, la douche et les toilettes, le frère, la chambre du fond et le palier ; les parents ; les sœurs)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
_a = open(ICI+'/appart_commun.py').read(); LEGER = MOB; Q0 = 1.; fi = lambda a, b: max(b, round(a*(.5 if a < 1000 else .25))) if MOB else a
exec(_a[_a.index('def anneau('):_a.index("MOUL = [(0, 0)")])
sin, cos = math.sin, math.cos; V3 = lambda q: np.asarray(q, float); RG = np.random.default_rng(79); H = 2.55; W_ = []
def M(n, c, tex=None, ech=1.): mat(n, c, refl=.1, rough=.9, tex=tex, ech=ech)
for n, c, t, e in (('psal', '#ffffff', 'h79sal', .56), ('parb', '#f4e6e2', 'h79arb', 2.55), ('ppar', '#ffffff', 'h79par', .80), ('penf', '#ffffff', 'h79enf', .85), ('pcui', '#ffffff', 'h79cui', .60), ('pcou', '#ffffff', 'h79cou', .42), ('pfon', '#ffffff', 'h79fon', .80), ('pfre', '#ffffff', 'h79fre', .44), ('pbla', '#ffffff', 'h79bla', 1.1), ('drp', '#ffffff', 'h79drp', .95), ('aff', '#ffffff', 'h79aff', 1), ('jrn', '#ffffff', 'h79jrn', 1), ('rid', '#e8ecea', 'h79bla', .9), ('fonte', '#e4ddcb', 'h79ema', .5), ('fonter', '#b9ab90', 'h79ema', .5), ('scar', '#ffffff', 'h79car', .75), ('smoq', '#ffffff', 'h79moq', .70), ('sver', '#b8c06a', 'h79moq', .70), ('sble', '#7fa0c8', 'h79moq', .70),
    ('plaf', '#cfc4a4', 'platre', 1.4), ('plat', '#c9bd9c', 'platre', 1.2), ('boisb', '#d8cba8', None, 1), ('boisb2', '#bcae8a', None, 1), ('teck', '#a4632c', 'veine', .9), ('teck2', '#7a431c', 'veine', .9), ('noy', '#5c3318', 'veine', .9), ('noy2', '#3c2010', 'veine', .9), ('pin', '#d49a50', 'veine', .9), ('pin2', '#b57c38', 'veine', .9), ('parq', '#9a6430', 'veine', 1.1), ('parq2', '#865224', 'veine', 1.1), ('parq3', '#a87238', 'veine', 1.1),
    ('vel', '#7a4a1e', None, 1), ('vel2', '#6a3d17', None, 1), ('ora', '#d9601a', None, 1), ('ora2', '#b04a12', None, 1), ('jau', '#d8a02c', None, 1), ('ver', '#7d8a34', None, 1), ('ver2', '#56621f', None, 1), ('brun', '#4a2c18', None, 1), ('cre', '#e6d9b6', None, 1), ('cre2', '#cbbd97', None, 1), ('bla', '#ece6d4', None, 1), ('bla2', '#cfc8b4', None, 1), ('noir', '#17140f', None, 1), ('gris', '#6b675e', None, 1), ('chr', '#a9aaa6', None, 1), ('chr2', '#6f706c', None, 1), ('lai', '#a77f34', None, 1), ('fum', '#2c211a', None, 1),
    ('fgr', '#d8c88a', None, 1), ('fgr2', '#c4b274', None, 1), ('rou', '#b3231a', None, 1), ('rou2', '#7d1710', None, 1), ('ble', '#2f5f96', None, 1), ('ble2', '#7ea6c4', None, 1), ('ros', '#c98a80', None, 1), ('ros2', '#7e4a48', None, 1), ('sat', '#a9763c', None, 1), ('sat2', '#8d5e2b', None, 1), ('dra', '#d9d2be', None, 1), ('dra2', '#b9b19a', None, 1), ('sale', '#a89c7c', None, 1), ('sale2', '#8c7f60', None, 1), ('fer', '#2e2a28', None, 1), ('rui', '#6a3a22', None, 1), ('cord', '#9a8258', None, 1),
    ('pea', '#e3b48f', None, 1), ('pep', '#dccbb0', None, 1), ('jou', '#d67a6a', None, 1), ('chv', '#8a6638', None, 1), ('oei', '#f4f2ec', None, 1), ('oeb', '#2a5a8a', None, 1), ('morte', '#8f9284', None, 1), ('morte2', '#5b5a50', None, 1), ('our', '#9a6430', None, 1), ('our2', '#d2aa74', None, 1), ('lap', '#c9c0b2', None, 1), ('lap2', '#d49a94', None, 1), ('buis', '#4f5a2a', None, 1), ('chri', '#c9b68a', None, 1), ('abj', '#e88a3a', None, 1), ('abj2', '#e8cf9a', None, 1), ('amp', '#fff0c8', None, 1), ('pap', '#ddd2b2', None, 1), ('kra', '#8a6a42', None, 1), ('lin1', '#c8a878', None, 1), ('pla', '#7a5a38', 'veine', .9), ('vit', '#0c1018', None, 1)): M(n, c, t, e)
# ------------------------------------------------------------------ le plan
# (10.639, d'après le plan de la famille) chaque pièce garde ses mesures à elle ; TF dit où elle se pose dans l'appartement : (dx, dy, 1 si elle fait demi-tour)
#   en entrant : à gauche la salle à manger, le renfoncement (qui la dessert, avec la chambre aux affiches), le salon télé, la chambre rose ; à droite les toilettes, la cuisine, les parents ; au fond le placard
PI = dict(cou=(0, 3.7, 14.7, 4.9), alc=(4.3, 4.9, 7.3, 6.2), pla=(14.8, 3.72, 15.35, 4.88), man=(0, 5.0, 4.2, 8.4), sal=(0, 0, 4.4, 3.6), par=(3.95, -1.7, 7.5, 3.6), fre=(7.6, 0, 10.6, 3.6), cui=(0, 5.0, 3.0, 8.2), enf=(5.6, 5.0, 8.4, 8.2), bai=(3.1, 5.0, 5.5, 7.6), fon=(10.7, 2.4, 14.4, 6.2),
    pas=(6.3, 6.3, 7.3, 8.1), sdb=(4.3, 6.3, 6.2, 8.1), nic=(2.35, 8.5, 4.2, 10.1))   # (10.642) le petit passage, la salle de bain, le renfoncement du salon 2
TF = dict(sal=(11.8, 8.6, 1), par=(7.2, 0, 0), fre=(14.9, 11.8, 1), cui=(7.4, 8.6, 1), enf=(6.3, 0, 0), bai=(6.4, 8.6, 1), fon=(4.75, 0, 0))
def ici(k): a, b, d = TF.get(k, (0, 0, 0)); return G.at(a, b, 0, rz=pi if d else 0)
def tr(k, x, y): a, b, d = TF.get(k, (0, 0, 0)); return (a-x, b-y) if d else (a+x, b+y)
HP = 2.06
# les ouvertures dans les murs de chaque pièce, dans ses mesures : (mur, début, fin, hauteur) ; puis les embrasures, dans l'appartement
TRO = dict(sal=[('N', 1.45, 3.15, 2.12)], par=[('N', 5.00, 5.82, HP)], fre=[('N', 7.72, 8.54, HP)], cui=[('S', 1.10, 1.92, HP)], enf=[('S', 5.72, 6.54, HP)], bai=[('S', 4.25, 5.07, HP)], fon=[('O', 3.90, 4.72, HP)], man=[('E', 5.20, 6.02, HP), ('N', 2.45, 4.10, 2.25)], nic=[('S', 2.45, 4.10, 2.25)], alc=[('O', 5.20, 6.02, HP), ('N', 4.42, 5.24, HP), ('N', 6.36, 7.18, 2.12), ('S', 4.3, 7.3, H)], pas=[('S', 6.36, 7.18, 2.12), ('N', 6.36, 7.18, HP)], sdb=[('S', 4.42, 5.24, HP)], pla=[('O', 3.80, 4.80, HP), ('E', 3.90, 4.72, HP)],
    cou=[('O', 3.87, 4.73, HP), ('E', 3.80, 4.80, HP), ('N', 4.3, 7.3, H), ('N', 8.65, 10.35, 2.12), ('N', 12.02, 12.84, HP), ('S', 1.33, 2.15, HP), ('S', 5.48, 6.30, HP), ('S', 12.20, 13.02, HP)])
EMB = [('y', 4.9, 8.65, 10.35, 2.12), ('y', 4.9, 12.02, 12.84, HP), ('y', 3.6, 1.33, 2.15, HP), ('y', 3.6, 5.48, 6.30, HP), ('y', 3.6, 12.20, 13.02, HP), ('x', 4.2, 5.20, 6.02, HP), ('y', 6.2, 6.36, 7.18, 2.12), ('y', 8.1, 6.36, 7.18, HP), ('y', 6.2, 4.42, 5.24, HP), ('y', 8.4, 2.45, 4.10, 2.25), ('x', 14.7, 3.80, 4.80, HP)]
FEN = [('sal', 'S', 1.15, 1.2), ('sal', 'S', 3.25, 1.2), ('par', 'S', 5.9, 1.1), ('cui', 'N', 1.5, 1.1), ('enf', 'N', 6.9, 1.1), ('fon', 'E', 4.3, 1.1), ('fre', 'S', 9.1, 1.1), ('bai', 'N', 5.2, .44), ('man', 'N', 1.35, 1.2)]; Z0F, Z1F = .92, 2.22
def pan(p, d, l, m, trous=(), h=H, L=.15):   # un mur : la pièce est à gauche de d ; trous : [(a, b, z0, z1)]
    p, d = V3((*p, 0)), V3((*d, 0)); n = V3((-d[1], d[0], 0)); X = sorted({0, l, *[t for q in trous for t in q[:2]]}); Z = sorted({0, h, *[t for q in trous for t in q[2:]]})
    for a, b in zip(X, X[1:]):
        for c, e in zip(Z, Z[1:]):
            if b-a < 1e-4 or e-c < 1e-4 or any(b > q[0]+1e-4 and a < q[1]-1e-4 and e > q[2]+1e-4 and c < q[3]-1e-4 for q in trous): continue
            nappe([[p+d*a+V3((0, 0, c)), p+d*b+V3((0, 0, c))], [p+d*a+V3((0, 0, e)), p+d*b+V3((0, 0, e))]], m, vers=tuple(n), L=L)
    bas = [(q[0], q[1]) for q in trous if q[2] < .01]; u = 0   # la plinthe
    for a, b in sorted(bas)+[(l, l)]:
        if a > u+.01: W_.append((p, d, n, u, a))
        u = b
def barre(p, d, n, a, b, z0, z1, e, m, bi=.004): V = [p+d*x+n*y for x, y in ((a, 0), (b, 0), (b, e), (a, e))]; X, Y = [v[0] for v in V], [v[1] for v in V]; bx(min(X), max(X), min(Y), max(Y), z0, z1, m, bi, L=.5)
def piece(k, mur, sol, plat='boisb', nom=None, murs={}):
    x0, y0, x1, y1 = PI[k]; G.objet('b_'+(nom or k)); W_.clear(); C = dict(S=((x0, y0), (1, 0), x1-x0), E=((x1, y0), (0, 1), y1-y0), N=((x1, y1), (-1, 0), x1-x0), O=((x0, y1), (0, -1), y1-y0)); T = {c: [] for c in C}
    f = lambda c, u: (u-C[c][0][0])*C[c][1][0] if c in 'SN' else (u-C[c][0][1])*C[c][1][1]
    for c, u, v, h in TRO[k]: q = sorted((f(c, u), f(c, v))); T[c].append((*q, 0, h))
    for a, c, x, w in FEN:
        if a == k: p, d, l = C[c]; t = (x-p[0])*d[0]+(x-p[1])*d[1] if c in 'SN' else 0; t = (x-p[0])*d[0] if c in 'SN' else (x-p[1])*d[1]; T[c].append((t-w/2, t+w/2, Z0F, Z1F))
    for c, (p, d, l) in C.items(): pan(p, d, l, murs.get(c, mur), T[c])
    for p, d, n, a, b in W_: barre(p, d, n, a, b, 0, .095, .014, plat); barre(p, d, n, a, b, .095, .110, .009, plat)
    PC_ = [(0, H-.085), (.012, H-.083), (.018, H-.060), (.040, H-.030), (.058, H-.018), (.062, H)]
    for c, (p, d, l) in C.items():   # la corniche ; elle tourne le coin à l'entrée du renfoncement
        p_, d_ = V3((*p, 0)), V3((*d, 0)); n = V3((-d[1], d[0], 0)); g = [q for q in T[c] if q[3] >= H-.01]; S_ = [(0, l, 0, 0)] if not g else [s for s in ((0, g[0][0], 0, 1), (g[0][1], l, 1, 0)) if s[1]-s[0] > .01]
        for a, b, ea, eb in S_: ea = ea or (k == 'alc' and c == 'E' and -1) or 0; eb = eb or 0; ka, kb = (1 if k == 'alc' and c == 'E' else ea), (1 if k == 'alc' and c == 'O' else eb); nappe([[p_+d_*(a-ka*e+(b-a+(ka+kb)*e)*u)+n*e+V3((0, 0, z)) for u in np.linspace(0, 1, int((b-a)/.4)+2)] for e, z in PC_], 'plat', vers=tuple(n+V3((0, 0, -1))), L=.5)
    nappe([[(x0, y0, H), (x1, y0, H)], [(x0, y1, H), (x1, y1, H)]], 'plaf', vers=(0, 0, -1), L=.18)
    if sol == 'parq':
        w = .092; n = int((y1-y0)/w)+1
        for j in range(n):
            y = y0+j*w; ye = min(y1, y+w-.0025); x = x0; dec = (j*.37 % 1)*.9
            while x < x1: xe = min(x1, x+(dec if x == x0 and dec > .1 else .9)-.002); nappe([[(x, y, 0), (xe, y, 0)], [(x, ye, 0), (xe, ye, 0)]], ('parq', 'parq2', 'parq3')[RG.integers(3)], vers=(0, 0, 1), L=.30 if MOB else .22); x = xe+.002
        nappe([[(x0, y0, -.004), (x1, y0, -.004)], [(x0, y1, -.004), (x1, y1, -.004)]], 'noir', vers=(0, 0, 1), L=.5)
    else: nappe([[(x0, y0, 0), (x1, y0, 0)], [(x0, y1, 0), (x1, y1, 0)]], sol, vers=(0, 0, 1), L=.13)
def cadre_porte(ax, c, u, v, h, ep=.10, faces=(1, 1), m='boisb'):   # l'embrasure et le chambranle des deux côtés
    with (G.at((u+v)/2, c, 0) if ax == 'y' else G.at(c, (u+v)/2, 0, rz=-pi/2)):
        w = (v-u)/2
        for s in S2: nappe([[(s*w, 0, 0), (s*w, ep, 0)], [(s*w, 0, h), (s*w, ep, h)]], m, vers=(-s, 0, 0), L=.2)
        nappe([[(-w, 0, h), (w, 0, h)], [(-w, ep, h), (w, ep, h)]], m, vers=(0, 0, -1), L=.2); bx(-w, w, 0, ep, .0005, .010, 'teck2', .003, L=.4)
        for y, q in ((0, -1), (ep, 1)):
            if not faces[0 if q < 0 else 1]: continue
            for s in S2: a, b = sorted((s*w, s*(w+.075))); y0, y1 = sorted((y, y+q*.018)); bx(a, b, y0, y1, 0, h+.075, m, .005, L=.4); a, b = sorted((s*(w+.055), s*(w+.075))); y0, y1 = sorted((y, y+q*.028)); bx(a, b, y0, y1, 0, h+.075, m, .004, L=.4)
            y0, y1 = sorted((y, y+q*.018)); bx(-w, w, y0, y1, h, h+.075, m, .005, L=.4); y0, y1 = sorted((y, y+q*.028)); bx(-w-.075, w+.075, y0, y1, h+.055, h+.075, m, .004, L=.4)
def porte(w, h=HP, m='boisb', m2='boisb2', vitre=0, sale=0, pan_=(None, None)):   # le vantail ; les gonds en x=0, il s'étend vers +x ; des moulures des deux côtés, le bec-de-cane
    bx(0, w, -.019, .019, .008, h-.004, m, .003, L=.25)
    for s in S2:
        for z0, z1 in ((.16, .84), (1.02, h-.13)):
            a, b, y = .10, w-.10, s*.019; 
            for x0, x1, q0, q1 in ((a, b, z0, z0+.022), (a, b, z1-.022, z1), (a, a+.022, z0, z1), (b-.022, b, z0, z1)): y0, y1 = sorted((y, y+s*.009)); bx(x0, x1, y0, y1, q0, q1, m2, .004, L=.3)
            y0, y1 = sorted((y, y+s*.004)); p_ = pan_[s > 0]; bx(a+.05, b-.05, y0, y1, z0+.05, z1-.05, m, .003, L=.25) if not p_ else nappe([[(a+.022, y+s*.002, z), (b-.022, y+s*.002, z)] for z in (z0+.022, z1-.022)], p_, vers=(0, s, 0), L=.25)   # (les panneaux tapissés du papier de la pièce, comme sur les photos)
        y0, y1 = sorted((s*.019, s*.024)); bx(w-.072, w-.034, y0, y1, .90, 1.10, 'lai', .002); boule(w-.053, s*.024, .945, .006, 'noir', (1, .4, 1.6), 8, 5); lisr([(w-.053, s*.024, 1.05), (w-.053, s*.052, 1.05), (w-.070, s*.060, 1.05), (w-.150, s*.058, 1.046)], [.009, .0085, .0085, .007], 'lai', 8, 4)
    for z in (.25, h-.25): lathe(-.006, 0, z-.05, [(.008, 0), (.008, .10), (.004, .108)], 'lai', 10)
def lits(x0, x1, y0, y1, z0, z1, m, m2=None, **k): galbe(x0, x1, y0, y1, z0, z1, m, **k)
def fenetre(x, y, rz, w, ri='rio', ri2='rio2', voile=1, planches=0, rid=1, fo='fonte'):   # vue de dedans : la pièce vers -y (repère local), la vitre derrière
    with G.at(x, y, 0, rz=rz):
        a = w/2; ep = .16; radiateur(w-.40 if rid else w-.04, fo)
        for s in S2: nappe([[(s*a, 0, Z0F), (s*a, ep, Z0F)], [(s*a, 0, Z1F), (s*a, ep, Z1F)]], 'boisb', vers=(-s, 0, 0))
        nappe([[(-a, 0, Z1F), (a, 0, Z1F)], [(-a, ep, Z1F), (a, ep, Z1F)]], 'boisb', vers=(0, 0, -1)); bx(-a-.05, a+.05, -.05, ep, Z0F-.035, Z0F, 'boisb', .006)
        for s in S2:
            c = s*a/2; b0, b1 = sorted((s*.012, s*(a-.01)))
            for x0, x1, z0, z1 in ((b0, b0+.045, Z0F, Z1F), (b1-.045, b1, Z0F, Z1F), (b0, b1, Z0F, Z0F+.06), (b0, b1, Z1F-.05, Z1F), (b0, b1, Z0F+.86, Z0F+.885)): bx(x0, x1, .10, .138, z0, z1, 'boisb', .004, L=.3)
        bx(-.016, .016, .085, .10, Z0F, Z1F, 'boisb2', .004); boule(0, .075, Z0F+.52, .020, 'lai', (1, .8, 1.3), 10, 6); tube([(0, .092, Z0F+.02), (0, .092, Z1F-.02)], .005, 'lai', 6)
        if not rid: return
        r = -.075; tube([(-a-.24, r, Z1F+.17), (a+.24, r, Z1F+.17)], .013, 'lai', 10); [boule(s*(a+.25), r, Z1F+.17, .024, 'lai', nu=10, nv=7) for s in S2]
        n = fi(110, 54); TE = .585; zt, zb = Z1F+.150, .030
        for s in S2:   # les doubles rideaux : la tête froncée, les tuyaux d'orgue, la taille prise dans l'embrasse, l'ourlet
            la = lambda t: .40*(1-.60*lisser(t/TE)**1.5) if t < TE else .16+.13*lisser((t-TE)/(1-TE))**.8
            def f(u, t, e=0, s=s):
                w = la(t)/.40; ph = u*34+.55*sin(t*3.1+u*4)+.25*sin(t*7+u*9); am = (.020+.016*lisser(t/.12))*(.35+.65*w)*(1+.22*sin(u*13+2)); y = am*(sin(ph)+.22*sin(2*ph+.6)); u_ = u+.012*cos(ph)/w*(1-w*.3)
                return (s*(a+.20-la(t)*u_-.018*math.exp(-((t-TE)/.05)**2)*0), r-.006+y+.010*sin(u*7+t*2.6)*lisser(t*4)+e, zt+(zb-zt)*t+.004*sin(u*9)*(t > .9))
            tt = np.r_[np.linspace(0, TE-.05, fi(18, 10)), np.linspace(TE-.03, TE+.03, 5), np.linspace(TE+.05, .97, fi(14, 8)), 1.]; us = np.linspace(0, 1, n); nappe([[f(u, t) for u in us] for t in tt], ri, double=True, L=9); nappe([[f(u, t, -.0035) for u in us] for t in (.968, .970, 1.002, 1.003)], ri, double=True, L=9); lisr([f(u, .969, -.005) for u in us[::2]], .0011, ri2, 4, 1)
            lisr([f(u, .012, -.002) for u in us[::2]], .0035, ri2, 5, 1); l = la(TE); cx = a+.20-l/2; ze = zt+(zb-zt)*TE; el = lambda q, h: (s*(cx+(l/2+.005+.003*sin(q*5))*SG(cos(q), .8)), r-.004+(.036+.002*sin(q*7))*SG(sin(q), .8), ze+.050*(cos(q)+.0)*1.0+h+.003*sin(q*6)); A = np.linspace(0, 2*pi, fi(48, 28))
            nappe([[tuple(np.array(el(q, h))*(1, 1, 1)+np.array((0, -e*sin(-q)*0, 0))) for q in A] for h, e in ((-.030, 0), (-.026, .003), (0, .005), (.026, .003), (.030, 0))], ri2, double=True, L=9); [lisr([el(q, h) for q in A], .0034, 'lai_c', 6, 1) for h in (-.031, .031)]
            xh = s*(a+.235); lisr([(xh, .0-.002, ze+.075), (xh, -.045, ze+.075), (xh-s*.004, -.070, ze+.088), (xh-s*.010, -.060, ze+.104)], [.006, .0055, .005, .008], 'lai', 8, 4); tournage((xh, 0, ze+.075), (xh, -.006, ze+.075), [(.020, 0), (.017, .6), (.008, 1)], 'lai', 14)
            xg = s*(cx+l/2-.030); yg = r-.046; lisr([(xg, yg, ze+.03), (xg+s*.004, yg-.004, ze-.03), (xg+s*.002, yg-.004, ze-.085)], .0032, 'lai_c', 6, 3); lathe(xg+s*.002, yg-.004, ze-.135, [(.010, 0), (.013, .010), (.012, .022), (.007, .028), (.010, .036), (.008, .046), (0, .050)], ri2, 14); [lisr([(xg+s*.002+.010*cos(q), yg-.004+.010*sin(q), ze-.130), (xg+s*.002+.013*cos(q), yg-.004+.013*sin(q), ze-.18), (xg+s*.002+.015*cos(q), yg-.004+.015*sin(q), ze-.215)], [.0022, .0020, .0014], ('lai_c', ri2)[k % 2], 4, 2) for k, q in enumerate(np.linspace(0, 2*pi, fi(18, 10), endpoint=False))]   # le gland
            [tube([(s*(a+.20-.40*(i+.5)/9), r+.012*cos(t), Z1F+.17+.020*sin(t)) for t in np.linspace(0, 2*pi, 11)], .0028, 'lai', 4) for i in range(9)]
        if planches:
            for k, (z, an) in enumerate(((Z0F+.10, .05), (Z0F+.42, -.07), (Z0F+.76, .04), (Z0F+1.08, -.03))):
                with G.at(0, -.012, z, ry=an): bx(-a-.14, a+.14, -.022, 0, 0, .15, 'pla', .004, L=.2); [boule(s*(a+.08), -.023, .04+.07*i, .006, 'fer', (1, .5, 1), 7, 4) for s in S2 for i in (0, 1)]
# ------------------------------------------------------------------ les petits meubles et objets
def pied_f(x, y, h, r0=.018, r1=.010, m='teck2', dx=0, dy=0): tournage((x+dx, y+dy, 0), (x, y, h), [(r1, 0), (r1*1.1, .05), (r0, 1)], m, 12)
def interrupteur(p, n): 
    x, y, z = p; rz = math.atan2(n[1], n[0])+pi/2
    with G.at(x, y, z, rz=rz): bx(-.038, .038, -.010, 0, -.038, .038, 'cre', .005); boule(0, -.012, .004, .012, 'cre2', (1, .7, 1.3), 10, 6)
def cadre(w, h, m='lai', fond='pap', ep=.025, dessin=None):   # sur le mur (y=0), vers -y, centré
    for x0, x1, z0, z1 in ((-w/2, w/2, -h/2, -h/2+ep), (-w/2, w/2, h/2-ep, h/2), (-w/2, -w/2+ep, -h/2, h/2), (w/2-ep, w/2, -h/2, h/2)): bx(x0, x1, -.022, 0, z0, z1, m, .005)
    nappe([[(-w/2+ep, -.006, -h/2+ep), (w/2-ep, -.006, -h/2+ep)], [(-w/2+ep, -.006, h/2-ep), (w/2-ep, -.006, h/2-ep)]], fond, vers=(0, -1, 0)); dessin and dessin(w-2*ep, h-2*ep)
def pl_(P, m, y=-.0075): G.add([(x, y, z) for x, z in P], [np.arange(len(P))[None]], m, L=9)
def portrait(w, h):   # un vieux portrait ovale, sans visage : une silhouette
    n = 24; pl_([(w*.42*cos(t), h*.44*sin(t)) for t in np.arange(n)*2*pi/n], 'kra'); pl_([(w*.15*cos(t), h*.10+h*.14*sin(t)) for t in np.arange(n)*2*pi/n], 'brun', -.0085); pl_([(-w*.30, -h*.30), (w*.30, -h*.30), (w*.22, -h*.08), (w*.06, -h*.02), (-w*.06, -h*.02), (-w*.22, -h*.08)], 'brun', -.0085)
def paysage(w, h): pl_([(-w/2, -h/2), (w/2, -h/2), (w/2, 0), (w*.2, h*.12), (-w*.1, -h*.02), (-w/2, h*.10)], 'ver2'); pl_([(-w/2, -h/2), (w*.3, -h/2), (-w*.05, -h*.05)], 'sat2', -.0085); [pl_([(x+r*cos(t), z+r*1.4*sin(t)) for t in np.arange(12)*pi/6], 'ver', -.009) for x, z, r in ((-w*.3, h*.08, h*.13), (w*.32, h*.10, h*.10))]
def abat(x, y, z, r0, r1, h, m='abj', m2='abj2'): nappe([[(x+r*cos(t), y+r*sin(t), z+q*h) for t in np.linspace(0, 2*pi, fi(33, 17))] for r, q in ((r0, 0), ((r0+r1)/2, .5), (r1, 1))], m, double=True, L=9); [anneau(x, y, z+q*h, r, .0045, m2, 'z', 30, 5) for r, q in ((r0, 0), (r1, 1))]
def lustre(x, y, m='ora', b=.55): tube([(x, y, H), (x, y, H-b)], .004, 'noir', 5); lathe(x, y, H-.05, [(.045, .05), (.045, .02), (.012, 0)], 'bla', 16, ferme=False); lathe(x, y, H-b-.20, [(.20, 0), (.205, .02), (.17, .11), (.085, .18), (.03, .20), (.03, .23)], m, 30, ferme=False); lathe(x, y, H-b-.20, [(.195, 0), (.165, .10), (.08, .17)], 'bla', 30, ferme=False); boule(x, y, H-b-.10, .035, 'amp', nu=12, nv=8)
def livres(x0, x1, y, z, prof=.15, g=1):
    x = x0; r = np.random.default_rng(int(x0*1000+z*77) % 9999)
    while x < x1-.03: e = r.uniform(.014, .038); h = r.uniform(.16, .23); c = ('rou2', 'brun', 'ver2', 'ble', 'sat2', 'ora2', 'cre2', 'noir')[r.integers(8)]; bx(x, x+e-.0015, y, y+prof*r.uniform(.8, 1), z, z+h, c, .002); LOIN or MOB or bx(x+.001, x+e-.0025, y-.0008, y+.002, z+h*.70, z+h*.78, 'lai', .0005); x += e
def plante(x, y, z, s=1.):   # la plante grasse retombante dans son pot, moitié morte
    lathe(x, y, z, [(.055*s, 0), (.075*s, .10*s), (.080*s, .11*s), (.080*s, .125*s), (.070*s, .125*s), (.062*s, .10*s)], 'ora2', 22, ferme=False); lathe(x, y, z+.10*s, [(.066*s, 0), (0, .008*s)], 'brun', 14)
    for k in range(fi(13, 8)): a = k*2.4; l = RG.uniform(.16, .30)*s; P = [V3((x, y, z+.11*s)), V3((x+l*.5*cos(a), y+l*.5*sin(a), z+.11*s+l*.8)), V3((x+l*cos(a), y+l*sin(a), z+.11*s+l*RG.uniform(-.1, .6)))]; lisr(P, [.003, .002, .001], 'ver2', 4, 4); d = P[2]-P[1]; [feuille(tuple(P[1]+(P[2]-P[1])*t), d+V3((0, 0, -.1)), .10*s, .030*s, ('ver2', 'ver', 'kra')[RG.integers(3)]) for t in (.2, .6, 1)]
# ------------------------------------------------------------------ les pièces
def salon():
    piece('sal', 'psal', 'parq'); fenetre(1.15, 0, pi, 1.2); fenetre(3.25, 0, pi, 1.2)
    # le tapis à longs poils, ses anneaux
    for r, m in ((1.05, 'brun'), (.88, 'ora2'), (.68, 'cre2'), (.48, 'ora2'), (.28, 'brun')): lathe(2.15, 1.75, 0, [(r, .004), (r*.995, .016+.002*(1.1-r)), (max(0, r-.22), .018+.003*(1.1-r))], m, fi(60, 30), L=.12, ferme=False)
    if not MOB:
        for k in range(2600): a, r = RG.uniform(0, 2*pi), 1.04*math.sqrt(RG.random()); m = 'brun' if r > .88 else 'ora2' if r > .68 else 'cre2' if r > .48 else 'ora2' if r > .28 else 'brun'; x, y = 2.15+r*cos(a), 1.75+r*sin(a); w = RG.uniform(-.02, .02, 2); G.add([(x-.003, y, .015), (x+.003, y, .015), (x+w[0], y+w[1], .036)], [np.array([[0, 1, 2]])], m, L=9)
    # le canapé de velours côtelé, dos à l'est, face au meuble de télévision (à l'ouest)
    with G.at(3.92, 1.70, 0, rz=pi/2):   # local : assise vers +y → ouest
        bx(-.98, .98, -.40, .42, .05, .22, 'vel2', .02); [pied_f(sx*.90, sy, .06, .02, .02, 'noir') for sx in S2 for sy in (-.34, .36)]
        for s in S2: galbe(s*.98-.12, s*.98+.12, -.42, .44, .08, .60, 'vel', r=.09, bomb=.02)
        galbe(-.96, .96, -.44, -.22, .14, .80, 'vel', r=.10, bomb=.02, nu=60)
        for i in range(3):
            x = -.58+.58*i; galbe(x-.285, x+.285, -.24, .44, .21, .42, 'vel', r=.06, bomb=.025); galbe(x-.28, x+.28, -.25, -.08, .40, .80, 'vel', r=.06, bomb=.03)
            if not MOB: [tube([(x-.27+.54*j/17, -.10, .424+.012*sin(pi*j/17)), (x-.27+.54*j/17, .30, .434+.012*sin(pi*j/17)), (x-.27+.54*j/17, .442, .395)], .0042, 'vel2', 4) for j in range(18)]; [tube([(x-.265+.53*j/17, -.076, .46), (x-.265+.53*j/17, -.074, .74)], .0042, 'vel2', 4) for j in range(18)]
        with G.at(-.60, -.02, .60, rx=-.35, rz=.2): galbe(-.20, .20, -.07, .07, -.20, .20, 'ora', r=.05)
        with G.at(.62, -.02, .60, rx=-.35, rz=-.3): galbe(-.20, .20, -.07, .07, -.20, .20, 'ver', r=.05)
        for i in range(8):   # le plaid au crochet, jeté sur le dossier
            for j in range(6): x, t = -.36+.095*i, j/5; y, z = ((-.10+.05*t*0, .50+.30*t) if j < 3 else (-.33, .82) if j == 3 else (-.445, .80-.10*(j-4))); m = ('ora', 'jau', 'ver', 'brun')[(i*3+j) % 4]; j == 3 or bx(x, x+.09, y-.012, y+.012, z, z+.092, m, .005)
    # la table basse en verre fumé, chromée ; le cendrier, le magazine, la tasse
    with G.at(2.35, 1.72, 0, rz=.06):
        for sx in S2:
            for sy in S2: tube([(sx*.30, sy*.46, .02), (sx*.30, sy*.46, .36)], .014, 'chr', 10)
            tube([(sx*.30, -.46, .02), (sx*.30, .46, .02)], .014, 'chr', 10)
        for s in S2: tube([(-.30, s*.46, .34), (.30, s*.46, .34)], .012, 'chr', 8)
        bx(-.36, .36, -.54, .54, .362, .374, 'fum', .004); bx(-.28, .28, -.46, .46, .14, .15, 'fum', .003); lathe(.05, .18, .374, [(.03, 0), (.075, .004), (.085, .035), (.078, .036), (.066, .012), (0, .010)], 'ora', 24); [tournage((.05+.05*cos(a), .18+.05*sin(a), .394), (.05+.10*cos(a), .18+.10*sin(a), .412), [(.0038, 0), (.0038, 1)], 'bla' if a < 3 else 'sat', 7) for a in (.4, 2.2, 4.4)]
        with G.at(-.12, -.18, .375, rz=.3): [bx(-.105+i*.004, .105+i*.004, -.14, .14, i*.005, i*.005+.0045, ('pap', 'ble2', 'jau')[i], .001) for i in range(3)]
        lathe(.18, -.05, .374, [(.055, .002), (.058, .006), (.02, .004)], 'brun', 18); lathe(.18, -.05, .379, [(.022, 0), (.034, .03), (.034, .055), (.031, .055), (.028, .02), (0, .012)], 'brun', 18)
        [livres(-.20+.0, .10, -.10, .15, .2)]
    # le grand meuble en teck contre le mur ouest : bar, étagères, tourne-disque, le poste
    with G.at(.02, 1.75, 0, rz=pi/2):   # local : x le long du mur, y vers le mur (la face vers -y → est)
        d = .42; X = (-1.45, -.70, .30, 1.10)
        with G.at(0, 0, 0): pass
        for x in X: bx(x-.012, x+.012, -d, 0, .06, 2.0, 'teck2', .003, L=.25)
        for z in (.06, .56, 1.98): bx(-1.45, 1.10, -d, 0, z, z+.022, 'teck2', .003, L=.25)
        bx(-1.44, 1.09, -.012, -.004, .06, 2.0, 'noy', .001, L=.2); bx(-1.42, 1.08, -d+.05, -.02, 0, .06, 'noir', .003)
        for x0, x1 in ((-1.43, -1.08), (-1.07, -.72), (.32, .70), (.71, 1.09)): bx(x0, x1, -d-.018, -d, .09, .55, 'teck', .003, L=.2); boule((x0+.04 if x0 in (-1.07, .71) else x1-.04), -d-.030, .32, .014, 'lai', nu=10, nv=7)
        for i in range(2): bx(-.68, .28, -d-.018, -d, .09+.235*i, .315+.235*i, 'teck', .003, L=.2); [boule(x, -d-.030, .20+.235*i, .013, 'lai', nu=10, nv=7) for x in (-.45, .05)]
        for x0, x1, zs in ((-1.45, -.70, (1.02, 1.36, 1.68)), (.30, 1.10, (1.10, 1.52))): [bx(x0+.012, x1-.012, -.30, -.01, z, z+.018, 'teck2', .002, L=.25) for z in zs]
        bx(-.69, .29, -d+.02, -.01, 1.30, 1.32, 'teck2', .002, L=.25); bx(-.69, .29, -d+.02, -d+.036, 1.32, 1.97, 'teck', .003, L=.2) if 0 else 0
        livres(-1.42, -.75, -.22, 1.04); livres(-1.40, -.95, -.22, 1.38); livres(.34, .80, -.22, 1.54); livres(-1.42, -1.1, -.22, 1.70)
        for k, x in enumerate((-.62, -.50, -.40, -.28)): lathe(x, -.16, 1.32, [((.036, .032, .042, .034)[k], 0), ((.036, .032, .042, .034)[k], .17), (.012, .23), (.012, .28), (.014, .285), (.014, .30)], ('ver2', 'sat2', 'brun', 'fum')[k], 16); bx(x-.026, x+.026, -.16-.044, -.16-.034, 1.36, 1.44, 'cre', .001)
        [lathe(x, -.24, 1.32, [(.026, 0), (.030, .09), (.028, .09), (.022, .01), (0, .01)], 'ble2', 14) for x in (-.12, -.04, .04, .12)]; lathe(.21, -.18, 1.32, [(.05, 0), (.065, .05), (.03, .16), (.04, .22)], 'ora', 20)
        plante(-.90, -.17, 1.70, .7); bx(.36, .72, -.34, -.04, .582, .70, 'noy', .004); bx(.355, .725, -.345, -.035, .70, .712, 'gris', .003); lathe(.52, -.19, .712, [(.135, 0), (.135, .012), (.02, .013)], 'noir', 34); lathe(.52, -.19, .725, [(.045, 0), (0, .001)], 'ora', 20); lisr([(.69, -.08, .735), (.685, -.17, .737), (.63, -.24, .728)], [.005, .004, .006], 'chr', 6, 4); [bx(.80+i*.012, .808+i*.012, -.32, -.03, .582, .892, ('rou2', 'cre', 'ble', 'jau', 'noir', 'ver', 'ora', 'brun')[i % 8], .001) for i in range(18)]
        # la télévision : la coque orange, l'écran bombé (o_ecran, à part), l'antenne
        with G.at(-.20, -.21, .582):
            galbe(-.33, .33, -.19, .17, .0, .50, 'ora', r=.05, e=.22, nu=44); bx(-.30, .30, -.212, -.185, .035, .465, 'noir', .010); bx(.165, .285, -.222, -.205, .06, .44, 'gris', .006); [lathe(.225, 0, 0, [(0, 0)], 'chr', 6) if 0 else tournage((.225, -.222, z), (.225, -.246, z), [(.026, 0), (.024, .8), (.016, 1)], 'chr', 16) for z in (.38, .30)]; [bx(.185, .265, -.2235, -.2215, .08+.020*i, .088+.020*i, 'noir', .001) for i in range(7)]
            boule(-.05, .02, .505, .035, 'noir', (1, 1, .5), 14, 8); [tube([(-.05, .02, .51), (-.05+s*.24, .06, .86)], .0028, 'chr', 5) for s in S2]
    # le fauteuil à bascule reste à part ; le guéridon et sa lampe champignon ; le lustre
    lathe(4.05, .42, 0, [(.17, 0), (.17, .015), (.03, .03), (.022, .30), (.03, .46), (.24, .47), (.24, .49)], 'bla', 30); lathe(4.05, .42, .49, [(.075, 0), (.07, .02), (.035, .10), (.04, .20)], 'ora', 26, ferme=False); lathe(4.05, .42, .66, [(.19, 0), (.185, .05), (.13, .13), (.05, .165), (0, .17)], 'ora', 34, ferme=False); lathe(4.05, .42, .665, [(.18, 0), (.17, .04), (.12, .115)], 'amp', 30, ferme=False)
    lustre(2.15, 1.75, 'ora')
    with G.at(4.4, 2.92, 1.55, rz=-pi/2): cadre(.62, .46, 'teck2', 'ble2', .035, paysage)
    with G.at(3.76, 3.6, 1.62): cadre(.34, .44, 'lai', 'pap', .03, portrait)
    with G.at(.72, 3.6, 1.55):   # l'horloge soleil
        [bx(-.006, .006, -.012, -.004, .11, .30 if k % 2 else .22, 'lai', .002) if 0 else tournage((.10*cos(k*pi/12), -.012, .10*sin(k*pi/12)), ((.30 if k % 2 else .22)*cos(k*pi/12), -.012, (.30 if k % 2 else .22)*sin(k*pi/12)), [(.007, 0), (.003, 1)], 'lai', 6) for k in range(24)]; tournage((0, 0, 0), (0, -.035, 0), [(.115, 0), (.115, .7), (.10, 1)], 'teck', 30); tournage((0, -.035, 0), (0, -.037, 0), [(.092, 0), (.092, 1)], 'cre', 30); bx(-.003, .003, -.040, -.038, 0, .07, 'noir', .001); bx(0, .045, -.040, -.038, -.003, .003, 'noir', .001)
    # le macramé et sa plante
    lisr([(.35, .38, H), (.35, .38, H-.45)], .004, 'cord', 5); [lisr([(.35, .38, H-.45), (.35+.09*cos(a), .38+.09*sin(a), H-.78), (.35+.10*cos(a), .38+.10*sin(a), H-.95), (.35, .38, H-1.10)], .0042, 'cord', 5, 5) for a in np.arange(4)*pi/2]; [boule(.35+.092*cos(a), .38+.092*sin(a), H-.78, .010, 'cord', nu=7, nv=5) for a in np.arange(4)*pi/2]; [tube([(.35+RG.uniform(-.01, .01), .38+RG.uniform(-.01, .01), H-1.10), (.35+RG.uniform(-.04, .04), .38+RG.uniform(-.04, .04), H-1.36)], .002, 'cord', 4) for _ in range(12)]; plante(.35, .38, H-1.04, 1.25)
def parents():
    piece('par', 'ppar', 'sver'); fenetre(6.9, 0, pi, 1.2, 'sat', 'sat2')
    with G.at(8.0, 1.62, 0, rz=-pi/2):   # le grand lit, la tête au mur est ; local : le mur en y=0, le pied vers -y
        bx(-.84, .84, -.05, 0, .05, 1.02, 'noy', .012, L=.2); [bx(s*.42-.36, s*.42+.36, -.062, -.05, .50, .94, 'noy2', .008, L=.2) for s in S2]; lisr([(-.84, -.025, 1.02), (-.4, -.025, 1.10), (0, -.025, 1.13), (.4, -.025, 1.10), (.84, -.025, 1.02)], [.02, .028, .034, .028, .02], 'noy', 10, 6)
        [bx(s*.80-.022, s*.80+.022, -2.02, -.04, .14, .34, 'noy', .008, L=.25) for s in S2]; bx(-.84, .84, -2.06, -2.02, .05, .56, 'noy', .012, L=.2); galbe(-.76, .76, -2.0, -.07, .24, .50, 'dra', r=.06, nu=60)
        # le couvre-lit de satin matelassé, sa retombée
        n, k = fi(60, 24), fi(56, 22); f = lambda x, y: .535+.010*abs(sin((x+y)*17))*abs(sin((x-y)*17))-.03*max(0, abs(x)-.70)/.1
        nappe([[(x, y, f(x, y)) for x in np.linspace(-.80, .80, n)] for y in np.linspace(-2.0, -.56, k)], 'sat', vers=(0, 0, 1)); 
        for s in S2: nappe([[(s*(.80+.012*t+.010*sin(y*26)*t), y, f(.8, y)-.38*t) for y in np.linspace(-2.0, -.56, k)] for t in np.linspace(0, 1, 6)], 'sat', double=True); lisr([(s*(.814+.010*sin(y*26)), y, f(.8, y)-.38) for y in np.linspace(-2.0, -.56, 30)], .008, 'sat2', 5, 2)
        nappe([[(x, y, .545+.006*sin(x*9+y*20)) for x in np.linspace(-.80, .80, 24)] for y in np.linspace(-.60, -.40, 6)], 'dra', double=True)
        for s in S2:
            with G.at(s*.38, -.25, .56, rx=.22): galbe(-.33, .33, -.20, .20, 0, .13, 'dra', r=.06, bomb=.03)
    for y, ch in ((.40, 1), (2.84, 0)):   # les chevets, les lampes, le réveil
        with G.at(7.80, y, 0):
            bx(-.17, .18, -.21, .21, .16, .50, 'noy', .008, L=.2); [bx(-.185, -.17, -.19, .19, .19+.15*i, .33+.15*i, 'noy2', .004) for i in (0, 1)]; [boule(-.196, 0, .26+.15*i, .013, 'lai', nu=9, nv=6) for i in (0, 1)]; [pied_f(sx*.13, sy*.17, .17, .016, .010, 'noy2', dx=sx*.02) for sx in S2 for sy in S2]
            lathe(.03, .02, .50, [(.065, 0), (.06, .015), (.02, .03), (.035, .08), (.045, .13), (.02, .19), (.010, .24)], 'ver', 24); abat(.03, .02, .70, .135, .075, .17); boule(.03, .02, .77, .028, 'amp', nu=10, nv=7)
            if ch: tournage((-.10, -.11, .555), (-.045, -.11, .555), [(.048, 0), (.05, .1), (.05, .9), (.046, 1)], 'rou', 26); tournage((-.103, -.11, .555), (-.101, -.11, .555), [(.043, 0), (.043, 1)], 'cre', 26); [boule(-.07, -.11+s*.03, .615, .021, 'chr', nu=12, nv=8) for s in S2]; [pied_f(-.07, -.11+s*.03, .0, .004, .004) if 0 else tube([(-.07, -.11+s*.025, .515), (-.07, -.11+s*.035, .50)], .005, 'chr', 6) for s in S2]; tube([(-.1035, -.11, .555), (-.1035, -.11, .588)], .0016, 'noir', 4); tube([(-.1035, -.11, .555), (-.1035, -.132, .565)], .002, 'noir', 4)
            else: bx(-.10, .0, -.16, -.03, .50, .53, 'rou2', .003); bx(-.098, .0, -.158, -.032, .503, .527, 'pap', .001)
    # l'armoire à glace, contre le mur ouest (les portes sont à part)
    with G.at(4.5, 1.55, 0, rz=pi/2):   # local : le mur en y=0, la face vers -y (est)
        with G.at(0, 0, 0): bx(-.72, -.695, -.58, -.01, .08, 2.02, 'noy', .004, L=.2); bx(.695, .72, -.58, -.01, .08, 2.02, 'noy', .004, L=.2); bx(-.70, .70, -.03, -.01, .08, 2.02, 'noy2', .002, L=.2); bx(-.72, .72, -.58, -.01, .06, .10, 'noy', .004); bx(-.76, .76, -.62, 0, 2.0, 2.05, 'noy', .010); bx(-.74, .74, -.60, 0, 2.05, 2.08, 'noy2', .010); bx(-.72, .72, -.56, -.02, 0, .06, 'noy2', .006); bx(-.70, .70, -.56, -.03, 1.72, 1.74, 'noy2', .002); tube([(-.70, -.30, 1.66), (.70, -.30, 1.66)], .012, 'lai', 8)
        for i, m in enumerate(('brun', 'ble', 'sat2', 'rou2', 'gris', 'noir', 'ver2')):   # les vêtements pendus
            x = -.52+.16*i; lisr([(x, -.30, 1.67), (x, -.30, 1.60)], .003, 'chr', 4); lisr([(x, -.50, 1.52), (x, -.30, 1.60), (x, -.10, 1.52)], .006, 'pin2', 5, 5); P = [[(x+.022*sin(v*9+i)*(.3+t)+.03*(1 if v % 2 else -1)*0, -.30+(-.20+.4*v)*(1+.06*t), 1.57-.05*abs(v-.5)*2-(1.0+.2*(i % 3)/3)*t+0) for v in np.linspace(0, 1, 9)] for t in np.linspace(0, 1, 7)]; nappe(P, m, double=True); nappe([[(p[0]+.05, p[1], p[2]) for p in r] for r in P], m, double=True)
        [bx(-.62+.42*i, -.28+.42*i, -.50, -.10, 2.08, 2.26+.05*(i % 2), ('kra', 'brun', 'cre2')[i], .008) for i in range(3)]
    # la commode et sa coiffeuse, la chaise, le tapis de prière, les cadres
    with G.at(6.55, 3.6, 0):
        bx(-.50, .50, -.44, -.01, .10, .80, 'noy', .008, L=.2); bx(-.52, .52, -.46, 0, .80, .825, 'noy2', .006, L=.2); [pied_f(sx*.44, -.40+.34*k, .11, .02, .012, 'noy2') for sx in S2 for k in (0, 1)]
        for i in range(3): bx(-.47, .47, -.456, -.44, .13+.22*i, .335+.22*i, 'noy2', .006, L=.2); [(lisr([(x-.05, -.458, .235+.22*i), (x-.04, -.482, .225+.22*i), (x+.04, -.482, .225+.22*i), (x+.05, -.458, .235+.22*i)], .005, 'lai', 6, 4)) for x in (-.26, .26)]
        nappe([[(x, -.23+y, .828) for x in np.linspace(-.24, .24, 8)] for y in (-.15, .15)], 'dra', vers=(0, 0, 1)); lathe(-.12, -.22, .828, [(.03, 0), (.045, .05), (.012, .09), (.016, .12), (.022, .125)], 'ble2', 18); lathe(.02, -.25, .828, [(.022, 0), (.022, .05), (.008, .06), (.014, .065), (.014, .085)], 'jau', 14); bx(.10, .24, -.30, -.18, .828, .885, 'teck', .004); lathe(.34, -.2, .828, [(.05, 0), (.05, .012), (.012, .02), (.012, .16)], 'lai', 18)
    with G.at(7.45, 3.6, 1.62): cadre(.30, .38, 'lai', 'pap', .028, portrait)
    lustre(6.15, 1.85, 'cre', .50)
def crucifix():   # 34 cm, le bois noir, le Christ de métal doré, le brin de buis ; pivot : le clou, en haut
    bx(-.016, .016, -.014, -.002, -.31, .03, 'noy2', .003); bx(-.095, .095, -.014, -.002, -.085, -.053, 'noy2', .003); [bx(*q, 'lai', .002) for q in ((-.018, .018, -.016, -.001, .028, .034), (-.018, .018, -.016, -.001, -.315, -.309), (-.100, -.094, -.016, -.001, -.087, -.051), (.094, .100, -.016, -.001, -.087, -.051))]
    y = -.024; boule(.004, y-.003, -.052, .0105, 'chri', (.85, 1, 1.2), 12, 9); lisr([(0, y, -.066), (.002, y-.003, -.10), (0, y, -.135), (-.003, y, -.155)], [.008, .0145, .0095, .011], 'chri', 10, 5); [lisr([(s*.008, y, -.074), (s*.045, y+.002, -.070), (s*.082, y+.006, -.064)], [.0058, .0042, .0034], 'chri', 7, 4) for s in S2]; lisr([(-.006, y, -.155), (-.012, y-.012, -.205), (-.002, y, -.262)], [.0075, .0062, .0040], 'chri', 7, 5); lisr([(.005, y, -.155), (.008, y-.012, -.205), (.002, y-.003, -.262)], [.0075, .0062, .0040], 'chri', 7, 5); lisr([(-.012, y-.003, -.143), (0, y-.010, -.150), (.012, y-.003, -.145), (.016, y-.002, -.170)], [.006, .008, .006, .003], 'chri', 7, 4); bx(-.018, .018, -.018, -.014, -.022, -.008, 'cre2', .001)
    lisr([(-.05, -.018, -.10), (.0, -.022, -.03), (.055, -.020, .055)], .0014, 'buis', 4, 5); [feuille((-.045+.10*t, -.022, -.095+.15*t), (.6*s, -.3, .6), .020, .008, 'buis') for t in np.linspace(0, 1, 9) for s in S2]
def chaise(m='ora', d='gris'):   # la chaise de cuisine en formica, tubes chromés ; assise vers -y
    for s in S2: lisr([(s*.19, -.20, 0), (s*.17, -.17, .43), (s*.17, .16, .44), (s*.18, .22, .72), (s*.18, .225, .82)], .0105, 'chr', 8, 6); lisr([(s*.17, .15, .43), (s*.19, .23, 0)], .0105, 'chr', 8, 2)
    bx(-.20, .20, -.21, .19, .445, .470, m, .010); [bx(-.20, .20, .205, .222, .66+0*k, .84, m, .008) for k in (0,)]; tube([(-.17, -.16, .42), (.17, -.16, .42)], .008, 'chr', 6); [boule(sx*.19, y, .008, .013, 'noir', nu=8, nv=5) for sx in S2 for y in (-.20, .23)]
def cuisine():
    piece('cui', 'pcui', 'scar'); fenetre(1.5, 8.2, 0, 1.1, 'jau', 'ora2')
    with G.at(0, 6.75, 0, rz=pi/2):   # les meubles bas le long du mur ouest ; local : x le long du mur (nord=+), la face vers -y (est)
        bx(-1.10, 1.44, -.54, -.02, .10, .84, 'fgr2', .004, L=.2); bx(-1.10, 1.44, -.50, 0, 0, .10, 'brun', .003); bx(-1.12, 1.45, -.60, 0, .84, .88, 'ora2', .006, L=.16); bx(-1.12, 1.45, -.606, -.598, .842, .878, 'chr', .002); 
        for i in range(4):
            if i == 1: continue
            x = -1.09+.63*i; bx(x, x+.60, -.560, -.54, .30 if i != 3 else .12, .82, 'fgr', .004, L=.2); bx(x+.22, x+.38, -.576, -.560, .74, .755, 'chr', .003); i != 3 and (bx(x, x+.60, -.560, -.54, .12, .285, 'fgr', .004), bx(x+.22, x+.38, -.576, -.560, .235, .248, 'chr', .003))
        # la cuisinière émaillée
        bx(-.47, .15, -.585, -.02, .06, .882, 'bla', .012); bx(-.42, .10, -.600, -.583, .20, .66, 'bla2', .008); bx(-.36, .04, -.603, -.598, .30, .55, 'fum', .004); tube([(-.40, -.628, .70), (.08, -.628, .70)], .009, 'chr', 8); [tournage((-.40+.10*k, -.585, .79), (-.40+.10*k, -.612, .79), [(.022, 0), (.020, .7), (.014, 1)], 'noir', 16) for k in range(6)]
        for a in (-.32, 0.0):
            for b in (-.42, -.16): lathe(a, b, .882, [(.045, 0), (.045, .010), (.03, .014)], 'noir', 18); [tube([(a+.03*cos(t), b+.03*sin(t), .905), (a+.10*cos(t), b+.10*sin(t), .905), (a+.105*cos(t), b+.105*sin(t), .884)], .005, 'fer', 5) for t in np.arange(4)*pi/2+.4]
        lathe(-.32, -.16, .908, [(.10, 0), (.115, .01), (.115, .12), (.12, .125), (.12, .135), (.10, .15), (.03, .165), (.0, .168)], 'ora', 30); boule(-.32, -.16, 1.085, .018, 'noir', nu=10, nv=6); [lisr([(-.32+s*.112, -.16, 1.0), (-.32+s*.15, -.16, 1.01), (-.32+s*.112, -.16, 1.025)], .008, 'ora', 6, 4) for s in S2]
        lathe(0, -.42, .908, [(.075, 0), (.085, .01), (.075, .10), (.04, .13), (.045, .14), (.02, .155), (0, .16)], 'cre', 26); lisr([(.06, -.42, .95), (.12, -.42, 1.0), (.135, -.42, 1.05)], [.016, .011, .009], 'cre', 8, 4); lisr([(-.07, -.42, 1.03), (-.05, -.42, 1.12), (.05, -.42, 1.12), (.07, -.42, 1.03)], .006, 'noir', 6, 5)
        # l'évier
        bx(.42, .98, -.52, -.10, .872, .884, 'chr', .003); bx(.48, .84, -.47, -.15, .8842, .8852, 'chr2', .0001); lisr([(.66, -.06, .88), (.66, -.06, 1.10), (.66, -.14, 1.16), (.66, -.26, 1.12)], .010, 'chr', 8, 5); [(boule(.66+s*.09, -.06, .915, .018, 'chr', nu=10, nv=6)) for s in S2]; [lathe(1.12, -.30, .885+.012*i, [(.05, 0), (.11, .010), (.112, .013), (.05, .004)], ('cre', 'ora', 'cre', 'brun', 'cre')[i], 24) for i in range(5)]; [lathe(1.30+.0, -.18-.12*i, .88, [(.04, 0), (.042, .15-.03*i), (.044, .155-.03*i), (.044, .175-.03*i), (0, .18-.03*i)], 'ora', 20) for i in range(3)]
        # le rang de placards hauts : la caisse (les portes sont à part)
        bx(-1.10, 1.44, -.33, -.31, 1.44, 1.46, 'fgr2', .002); bx(-1.10, 1.44, -.33, 0, 1.44, 1.46, 'fgr2', .002, L=.2); bx(-1.10, 1.44, -.33, 0, 2.08, 2.10, 'fgr2', .002, L=.2); bx(-1.10, 1.44, -.33, 0, 1.76, 1.775, 'fgr2', .002, L=.2); [bx(-1.10+.508*i-.009, -1.10+.508*i+.009, -.33, 0, 1.44, 2.10, 'fgr2', .002, L=.2) for i in range(6)]; bx(-1.09, 1.43, -.012, -.004, 1.45, 2.09, 'cre2', .001, L=.2)
        for i in range(5):
            x = -1.10+.508*i; [lathe(x+.13+.13*k, -.16, 1.46, [(.045, 0), (.05, .11+.03*((i+k) % 2)), (.03, .13+.03*((i+k) % 2))], ('ora', 'cre', 'ver', 'brun')[(i+k) % 4], 16) for k in range(3)]; [lathe(x+.17+.18*k, -.16, 1.776+.011*j, [(.04, 0), (.085, .009), (.086, .012), (.04, .003)], ('cre', 'bla')[j % 2], 18) for k in range(2) for j in range(5)]
    # le réfrigérateur arrondi (la porte à part), contre le mur est
    with G.at(3.0, 7.62, 0, rz=-pi/2): galbe(-.30, .30, -.50, -.03, .06, 1.50, 'bla', r=.09, e=.20, nu=44); bx(-.27, .27, -.505, -.49, .12, 1.44, 'bla2', .004); [bx(-.26, .26, -.508, -.500, z, z+.012, 'chr2', .002) for z in (.45, .80, 1.12)]; [pied_f(sx*.24, y, .07, .018, .018, 'noir') for sx in S2 for y in (-.44, -.10)]; bx(-.22, .22, -.40, -.10, 1.50, 1.60, 'brun', .02)
    # la table et sa toile cirée, le couvert mis pour quatre
    with G.at(1.95, 6.35, 0):
        [tube([(sx*.34, sy*.42, 0), (sx*.33, sy*.41, .72)], .014, 'chr', 8) for sx in S2 for sy in S2]; bx(-.40, .40, -.50, .50, .715, .738, 'teck2', .004); n = fi(40, 16); f = lambda x, y: .742
        for i in range(8):
            for j in range(10): nappe([[(-.40+.1*i, -.5+.1*j, .742), (-.30+.1*i, -.5+.1*j, .742)], [(-.40+.1*i, -.4+.1*j, .742), (-.30+.1*i, -.4+.1*j, .742)]], ('ora2', 'cre')[(i+j) % 2], vers=(0, 0, 1))
        for s in S2:
            for j in range(10): nappe([[(s*.402, -.5+.1*j, .742), (s*.402, -.4+.1*j, .742)], [(s*(.410+.008*sin(j*2)), -.5+.1*j, .60), (s*(.410+.008*sin(j*2+2)), -.4+.1*j, .60)]], ('ora2', 'cre')[j % 2], double=True)
            for i in range(8): nappe([[(-.40+.1*i, s*.502, .742), (-.30+.1*i, s*.502, .742)], [(-.40+.1*i, s*(.510+.008*sin(i*2)), .60), (-.30+.1*i, s*(.510+.008*sin(i*2+2)), .60)]], ('cre', 'ora2')[i % 2], double=True)
        for x, y in ((-.22, -.25), (.22, -.25), (-.22, .25), (.22, .25)): lathe(x, y, .744, [(.06, 0), (.115, .012), (.117, .016), (.07, .006), (0, .005)], 'cre', 28); anneau(x, y, .7605, .112, .002, 'brun', 'z', 28, 4); lathe(x+(.13 if x < 0 else -.13), y+.11, .744, [(.026, 0), (.032, .085), (.030, .085), (.024, .01), (0, .01)], 'ble2', 14); [bx(x-.004, x+.004, y+s*.14-.004, y+s*.14+.004, .744, .746, 'chr', .001) if 0 else bx(x-.09, x+.09, y+s*.142-.006, y+s*.142+.006, .744, .747, 'chr', .001) for s in S2]
        lathe(0, 0, .744, [(.07, 0), (.11, .05), (.115, .07), (.108, .07), (.06, .01), (0, .008)], 'ora', 28); [boule(.05*cos(a), .05*sin(a), .80, .036, ('ver2', 'brun', 'sat2')[i], (1, 1, .85), 14, 9) for i, a in enumerate((.5, 2.6, 4.6))]
    lustre(1.95, 6.35, 'ver', .75)
    with G.at(3.0, 6.45, 1.55, rz=-pi/2):   # le calendrier et l'horloge ronde
        bx(-.13, .13, -.008, 0, -.17, .17, 'bla', .001); bx(-.115, .115, -.010, -.007, .02, .155, 'ver2', .001); bx(-.115, .115, -.0105, -.007, .02, .07, 'sat', .001); [bx(-.112+.039*c, -.082+.039*c, -.0095, -.007, -.150+.028*r, -.132+.028*r, 'gris' if c else 'rou', .0005) for c in range(6) for r in range(6)]
    with G.at(1.5+.95, 8.2, 1.80): tournage((0, 0, 0), (0, -.045, 0), [(.15, 0), (.155, .3), (.15, 1)], 'ora', 36); tournage((0, -.045, 0), (0, -.047, 0), [(.132, 0), (.132, 1)], 'cre', 36); [bx(.115*cos(k*pi/6)-.004, .115*cos(k*pi/6)+.004, -.049, -.046, .115*sin(k*pi/6)-.008, .115*sin(k*pi/6)+.008, 'noir', .001) for k in range(12)]; tube([(0, -.050, 0), (.012, -.050, .085)], .0028, 'noir', 5); tube([(0, -.050, 0), (.05, -.050, -.03)], .0035, 'noir', 5)
    interrupteur((2.10, 5.0, 1.15), (0, 1))
def couloir():
    piece('cou', 'pcou', 'parq', 'teck2')
    for a, b, ax, c, u, v, h in OUV: cadre_porte(ax, c, u, v, h)
    with G.at(0, 0, 0): cadre_porte('y', 4.9, 3.6, 4.4, HP, faces=(1, 0)); cadre_porte('x', -.1, 3.87, 4.73, HP, faces=(0, 1))
    nappe([[(3.6, 5.0, 0), (4.4, 5.0, 0)], [(3.6, 5.0, HP), (4.4, 5.0, HP)]], 'noir', vers=(0, -1, 0)); nappe([[(-.1, 3.87, 0), (-.1, 4.73, 0)], [(-.1, 3.87, HP), (-.1, 4.73, HP)]], 'noir', vers=(1, 0, 0))
    # le tapis de couloir élimé
    for a, b, m in ((.34, .34, 'rou2'), (.31, .29, 'lai'), (.27, .27, 'rou2')): nappe([[(x, 4.3+s*a, .006+.002*(m == 'lai')+.001*(a < .3)+.004*sin(x*5)*sin(x*2.3)) for x in np.linspace(.9+(.34-a), 9.0-(.34-a), fi(80, 40))] for s in (-1, -.33, .33, 1)], m, vers=(0, 0, 1))
    for i in range(14): x = 1.4+.56*i; G.add([(x-.10, 4.3, .0135), (x, 4.17, .0135), (x+.10, 4.3, .0135), (x, 4.43, .0135)], [np.array([[0, 1, 2, 3]])], ('lai', 'ble')[i % 2], L=9); G.add([(x-.05, 4.3, .0142), (x, 4.235, .0142), (x+.05, 4.3, .0142), (x, 4.365, .0142)], [np.array([[0, 1, 2, 3]])], 'rou2', L=9)
    bx(.12, .62, 3.98, 4.62, .003, .020, 'kra', .006)
    with G.at(3.78, 3.7, 0, rz=pi):   # la console du téléphone (le combiné est à part) ; la face vers le nord
        bx(-.36, .36, -.28, -.01, .66, .69, 'teck', .005, L=.2); bx(-.34, .34, -.26, -.02, .54, .66, 'teck2', .005, L=.2); [bx(-.33+.335*i, -.005+.335*i, -.272, -.26, .555, .645, 'teck', .003) for i in (0, 1)]; [boule(-.17+.335*i, -.280, .60, .010, 'lai', nu=8, nv=6) for i in (0, 1)]; [pied_f(sx*.30, y, .54, .017, .010, 'teck2', dx=sx*.04) for sx in S2 for y in (-.23, -.05)]
        with G.at(-.10, -.15, .69): bx(-.10, .10, -.095, .085, .0, .016, 'gris', .006); nappe([[(x*(1-.18*t), -.088+.05*t+.0*x, .016+.085*t) for x in np.linspace(-.095, .095, 5)] for t in (0, 1)], 'gris', vers=(0, -1, .3)); G.add([(-.095, -.088, .016), (.095, -.088, .016), (.078, -.038, .101), (-.078, -.038, .101), (-.095, .08, .016), (.095, .08, .016), (.078, .06, .115), (-.078, .06, .115)], [np.array([[3, 2, 6, 7], [1, 5, 6, 2], [4, 0, 3, 7], [5, 4, 7, 6]])], 'gris', dehors=True); tournage((0, -.066, .058), (0, -.078, .051), [(.058, 0), (.056, 1)], 'bla2', 28); [boule(.040*cos(a), -.0765+.0*a, .053+.040*sin(a)*.86, .0068, 'noir', (1, .5, 1), 8, 5) for a in np.arange(10)*.56+.6]; [bx(s*.055-.012, s*.055+.012, -.02, .05, .108, .135, 'gris', .005) for s in S2]
        with G.at(.20, -.15, .69): [bx(-.09, .09, -.12, .10, i*.022, i*.022+.020, ('jau', 'bla2')[i], .003) for i in (0, 1)]
    with G.at(3.78, 3.7, 1.52, rz=pi): cadre(.44, .60, 'lai', 'noir', .04)   # le miroir terni
    with G.at(8.0, 3.7, 1.62, rz=pi): cadre(.32, .42, 'noy2', 'pap', .03, portrait)
    with G.at(7.30, 4.9, 1.62): cadre(.40, .30, 'noy2', 'ble2', .03, paysage)
    with G.at(2.75, 4.9, 1.70):   # le portemanteau, un imperméable, un cartable
        bx(-.36, .36, -.022, 0, -.05, .05, 'teck', .005); [(lisr([(x, -.022, -.01), (x, -.07, -.02), (x, -.085, .02)], .007, 'lai', 6, 4), boule(x, -.085, .024, .012, 'lai', nu=8, nv=6)) for x in (-.26, -.09, .09, .26)]
        nappe([[(-.09+(.05+.14*t**.7)*sin(a)*1.1, -.085+(.02+.055*t**.6)*(-cos(a))*(1+.18*sin(a*7)), .0-.95*t) for a in np.linspace(-pi, pi, fi(40, 20))] for t in np.linspace(0, 1, 9)], 'brun', double=True); [lisr([(-.09+s*.13, -.09, -.12), (-.09+s*.19, -.10, -.42), (-.09+s*.185, -.12, -.72)], [.045, .042, .046], 'brun', 9, 5) for s in S2]
        with G.at(.26, -.09, -.38): bx(-.14, .14, -.05, .05, -.20, .02, 'rou2', .015); bx(-.145, .145, -.058, -.048, -.10, .03, 'sat2', .008); lisr([(-.05, -.0, .02), (-.03, 0, .36), (.03, 0, .36), (.05, 0, .02)], .007, 'sat2', 5, 4)
    for x in (2.4, 7.2): lathe(x, 4.3, H-.16, [(.0, 0), (.09, .015), (.125, .06), (.12, .10), (.06, .13), (.06, .16)], 'amp', 28)
    with G.at(.55, 4.9, 0): lathe(0, -.18, 0, [(.10, 0), (.11, .02), (.105, .45), (.115, .47), (.105, .47), (.095, .04), (0, .03)], 'lai', 26); [tournage((dx, -.18+dy, .04), (dx*1.8, -.18+dy*1.8, .86), [(.012, 0), (.022, .3), (.014, .75), (.006, .80), (.011, .85), (.011, 1)], m, 9) for dx, dy, m in ((.03, .02, 'noir'), (-.04, -.02, 'ver2'))]
    interrupteur((4.55, 4.9, 1.15), (0, -1)); [interrupteur((9.6, 4.86, 1.15), (-1, 0))]
def enfant():
    piece('enf', 'penf', 'sble'); fenetre(6.7, 8.2, 0, 1.1, 'ble', 'rou2')
    # les lits superposés contre le mur est : 11 cm entre le matelas et le mur, la main passe par là
    with G.at(8.4, 6.98, 0):   # local : le mur est en x=0, le lit vers -x ; y de -.98 à .98
        X0, X1 = -.99, -.12
        for x in (X0, X1):
            for y in (-.98, .98): bx(x-.03, x+.03, y-.03, y+.03, 0, 1.72, 'pin', .006, L=.2); boule(x, y, 1.735, .036, 'pin2', (1, 1, .8), 12, 7)
        for z, lit in ((.36, 0), (1.22, 1)):
            for x in (X0, X1): bx(x-.013, x+.013, -.96, .96, z-.07, z+.07, 'pin', .005, L=.2)
            for y in (-.98, .98): bx(X0, X1, y-.013, y+.013, z-.07, z+.07, 'pin', .005, L=.2); bx(X0, X1, y-.010, y+.010, z+.22, z+.32, 'pin', .005, L=.2)
            [bx(X0+.02, X1-.02, -.92+.165*k, -.84+.165*k, z-.02, z, 'pin2', .003) for k in range(12)]; galbe(X0+.02, X1-.025, -.95, .95, z, z+.10, 'dra', r=.03, nu=56, bomb=.004)
            m, m2 = (('ora', 'brun'), ('ble', 'ble2'))[lit]; n, k = fi(26, 12), fi(56, 24); h = lambda x, y: z+.155+.012*sin(x*13+y*5)+.010*sin(y*17+x*4)
            nappe([[(x, y, h(x, y)) for x in np.linspace(X0+.0, X1-.03, n)] for y in np.linspace(-.96, .38, k)], m, vers=(0, 0, 1), L=9); nappe([[(X0-.012-.020*t+.008*sin(y*23), y, h(X0, y)-.17*t) for y in np.linspace(-.96, .38, k)] for t in np.linspace(0, 1, 5)], m, double=True); [nappe([[(x, y0+q, h(x, y0)+.004) for x in np.linspace(X0, X1-.03, n)] for q in (0, .045)], m2, vers=(0, 0, 1), L=9) for y0 in (-.7, -.4, -.1)]; nappe([[(x, y, h(x, y)+.010) for x in np.linspace(X0-.006, X1-.03, n)] for y in np.linspace(.36, .50, 5)], 'dra', double=True)
            with G.at((X0+X1)/2, .74, z+.15, rx=-.12): galbe(-.30, .30, -.18, .18, 0, .11, 'dra', r=.05, bomb=.025)
        [bx(X0-.013, X0+.013, -.96, .42, 1.50+.10*k, 1.55+.10*k, 'pin', .005, L=.2) for k in (0, 1)]
        for y in (.46, .86): bx(X0-.055, X0-.030, y-.02, y+.02, 0, 1.62, 'pin', .005, L=.2)
        [tube([(X0-.043, .46, .28+.27*k), (X0-.043, .86, .28+.27*k)], .015, 'pin2', 9) for k in range(5)]
    # le bureau d'écolier, la chaise, la lampe, le cahier, le globe
    with G.at(5.34, 7.35, 0, rz=pi/2):   # contre le mur ouest ; la face vers l'est
        bx(-.50, .50, -.20, .30, .70, .725, 'pin', .006, L=.2); bx(.18, .48, -.18, .28, .12, .70, 'pin2', .006, L=.2); [bx(.20, .46, -.195, -.18, .15+.18*i, .315+.18*i, 'pin', .005) for i in range(3)]; [boule(.33, -.205, .235+.18*i, .014, 'rou', nu=9, nv=6) for i in range(3)]; [pied_f(-.45, y, .70, .018, .012, 'pin2') for y in (-.15, .25)]
        lathe(-.36, .16, .725, [(.075, 0), (.075, .012), (.012, .02), (.010, .05)], 'rou', 22); lisr([(-.36, .16, .77), (-.40, .18, .95), (-.33, .10, 1.10)], .007, 'chr', 7, 5); 
        with G.at(-.33, .10, 1.10, rx=.5): lathe(0, 0, -.12, [(.085, 0), (.08, .03), (.035, .10), (.02, .13)], 'rou', 24, ferme=False); boule(0, 0, -.07, .026, 'amp', nu=10, nv=7)
        with G.at(.02, .0, .726, rz=.12): bx(-.16, -.002, -.11, .11, 0, .006, 'pap', .001); bx(.002, .16, -.11, .11, 0, .006, 'pap', .001); [bx(-.145, -.02, .085-.018*k, .0865-.018*k, .006, .0064, 'ble', .0001) for k in range(10)]; [lisr([(.03+.012*i, .07-.03*r+.006*sin(i*3+r), .0068) for i in range(10)], .0009, 'rou2', 3, 2) for r in range(5)]
        [tournage((.24, .02+.03*i, .732), (.36, .05+.03*i, .732), [(.0035, 0), (.0035, .9), (.0005, 1)], c, 6) for i, c in enumerate(('rou', 'ble', 'ver', 'jau'))]
        lathe(.36, .20, .725, [(.07, 0), (.065, .015), (.015, .03), (.012, .05)], 'noir', 20); boule(.36, .20, .885, .105, 'ble', nu=26, nv=16); [boule(.36+.098*cos(a)*cos(b), .20+.098*sin(a)*cos(b), .885+.098*sin(b), r, 'ver', (1, 1, 1), 9, 6) for a, b, r in ((4.2, .5, .032), (4.7, .1, .028), (5.2, .4, .034), (3.6, -.3, .026), (5.4, -.5, .024), (1, .3, .034))]; anneau(.36, .20, .885, .112, .004, 'lai', 'x', 30, 6)
    with G.at(5.92, 7.30, 0, rz=pi/2+.25): bx(-.17, .17, -.17, .17, .42, .445, 'pin', .008); [pied_f(sx*.13, sy*.13, .42, .016, .011, 'pin2', dx=sx*.02, dy=sy*.02) for sx in S2 for sy in S2]; [tournage((sx*.14, .15, .44), (sx*.15, .19, .80), [(.013, 0), (.011, 1)], 'pin2', 9) for sx in S2]; [bx(-.15, .15, .165+.02*k, .18+.02*k, .56+.15*k, .63+.15*k, 'pin', .005) for k in (0, 1)]
    # l'étagère à jouets et le coffre ; les cubes, les livres d'images, les quilles
    with G.at(5.0, 5.95, 0, rz=pi/2):
        [bx(x-.010, x+.010, -.30, 0, 0, 1.25, 'pin', .004, L=.2) for x in (-.62, 0, .62)]; [bx(-.62, .62, -.30, 0, z, z+.018, 'pin', .003, L=.2) for z in (.03, .42, .82, 1.24)]; bx(-.62, .62, -.008, 0, .03, 1.24, 'pin2', .001, L=.2)
        livres(-.60, -.12, -.22, .44); livres(.03, .40, -.22, .84)
        for i, (x, z, a, c) in enumerate(((.12, .05, .2, 'rou'), (.24, .05, -.3, 'ble'), (.18, .13, .5, 'jau'), (.40, .05, .1, 'ver'))): 
            with G.at(x, -.16, z, rz=a): bx(-.04, .04, -.04, .04, 0, .08, c, .006)
        [lathe(-.52+.10*i, -.18, .05, [(.022, 0), (.034, .05), (.030, .10), (.014, .15), (.022, .18), (.018, .205), (0, .215)], ('rou', 'jau', 'ble', 'ver')[i], 16) for i in range(4)]
        for i in range(3): lathe(.18+.12*i, -.16, .44, [(.05, 0), (.052, .01), (.052, .06), (.05, .07)], ('ora', 'jau', 'ble')[i], 20)   # les boîtes, puis la toupie, le robot
        lathe(-.45, -.16, .84, [(.004, 0), (.03, .03), (.075, .06), (.03, .095), (.008, .11), (.008, .17), (.014, .175), (0, .185)], 'rou', 26); bx(-.26, -.16, -.20, -.12, .90, 1.02, 'chr2', .008); bx(-.24, -.18, -.19, -.13, 1.025, 1.085, 'chr2', .008); [boule(-.21+s*.015, -.192, 1.06, .007, 'rou', nu=7, nv=5) for s in S2]; [bx(-.21+s*.03-.012, -.21+s*.03+.012, -.18, -.14, .838, .90, 'chr2', .004) for s in S2]
    with G.at(6.55, 5.06, 1.62, rz=pi): 
        G.st.append((np.eye(3), np.zeros(3))); bx(-.24, .24, -.006, 0, -.32, .32, 'pap', .001); [lisr([(x+.0, -.008, z), (x+.03, -.008, z+.10), (x+.09, -.008, z+.02)], .004, c, 4, 4) for x, z, c in ((-.18, -.1, 'rou'), (.02, .05, 'ble'), (-.05, -.22, 'noir'))]; [lisr([(-.10+.12*k+.028*cos(a), -.0085, .19+.028*sin(a)) for a in np.linspace(0, 2*pi, 12)], .0028, 'noir', 4, 2) for k in range(3)]; [lisr([(-.10+.12*k, -.0085, .16), (-.10+.12*k, -.0085, .07)], .0028, 'noir', 4, 2) for k in range(3)]; G.st.pop()
    for r, m in ((.62, 'jau'), (.52, 'ora'), (.34, 'bla2'), (.16, 'rou')): lathe(6.35, 6.45, 0, [(r, .003), (r, .010+.002*(.7-r)), (0, .012+.002*(.7-r))], m, 44, L=.12)
    tube([(6.35, 6.45, H), (6.35, 6.45, H-.42)], .004, 'noir', 5); boule(6.35, 6.45, H-.58, .16, 'amp', nu=30, nv=18); lathe(6.35, 6.45, H-.435, [(.05, 0), (.035, .035)], 'rou', 16)
def ours():   # la peluche : un ours râpé, assis ; le corps, puis la tête à part (o_ours_t)
    boule(0, 0, .13, .105, 'our', (1, .9, 1.15), 20, 14); boule(0, -.045, .125, .070, 'our2', (1, .7, 1.1), 16, 10); [lisr([(s*.05, -.02, .05), (s*.09, -.12, .035), (s*.10, -.17, .045)], [.045, .042, .040], 'our', 12, 5) for s in S2]; [boule(s*.10, -.205, .05, .030, 'our2', (1, .4, 1), 12, 7) for s in S2]; [lisr([(s*.08, -.01, .19), (s*.13, -.05, .14), (s*.14, -.09, .10)], [.032, .030, .032], 'our', 11, 5) for s in S2]; lisr([(-.055, -.06, .222), (0, -.085, .215), (.055, -.06, .222)], .010, 'rou', 6, 5); boule(0, -.09, .212, .015, 'rou', (1.2, .8, 1), 8, 6)
def ours_t(): boule(0, 0, .075, .085, 'our', (1.05, .95, .95), 20, 14); [(boule(s*.065, .005, .140, .032, 'our', (1, .6, 1), 12, 8), boule(s*.065, -.010, .140, .020, 'our2', (1, .5, 1), 10, 6)) for s in S2]; boule(0, -.072, .055, .036, 'our2', (1.1, .9, .85), 14, 9); boule(0, -.106, .070, .012, 'noir', (1.3, .7, .8), 9, 6); [boule(s*.032, -.076, .092, .0105, 'noir', nu=12, nv=8) for s in S2]; lisr([(0, -.106, .062), (0, -.104, .045), (.018, -.098, .038)], .0018, 'noir', 4, 4); lisr([(0, -.104, .045), (-.018, -.098, .038)], .0018, 'noir', 4, 2); lisr([(-.058, -.055, .125), (-.03, -.078, .118)], .002, 'noir', 3, 3)
def lapin():   # le lapin à grandes oreilles, un œil qui pend
    boule(0, 0, .11, .085, 'lap', (1, .85, 1.25), 18, 12); [lisr([(s*.04, -.01, .04), (s*.07, -.10, .03), (s*.075, -.17, .035)], [.034, .030, .030], 'lap', 10, 5) for s in S2]; [lisr([(s*.07, 0, .17), (s*.11, -.03, .10), (s*.115, -.05, .05)], [.022, .020, .022], 'lap', 9, 5) for s in S2]; bx(-.03, .03, -.078, -.068, .08, .14, 'lap2', .004)
def lapin_t(): boule(0, 0, .065, .068, 'lap', (1, .95, 1), 18, 12); [(lisr([(s*.028, .0, .115), (s*.050, .01, .20), (s*(.060 if s > 0 else .095), .0, (.29 if s > 0 else .23)), (s*(.055 if s > 0 else .13), -.01, (.34 if s > 0 else .17))], [.020, .027, .025, .010], 'lap', 10, 6)) for s in S2]; lisr([(.028, -.018, .13), (.050, -.014, .20), (.058, -.022, .28)], [.008, .013, .009], 'lap2', 8, 5); boule(0, -.062, .050, .024, 'bla2', (1.2, .7, .8), 12, 8); boule(0, -.078, .062, .008, 'lap2', nu=8, nv=6); boule(-.026, -.058, .082, .009, 'noir', nu=10, nv=7); lisr([(.026, -.058, .082), (.032, -.068, .055), (.030, -.066, .030)], .001, 'noir', 3, 3); boule(.030, -.068, .026, .009, 'noir', nu=10, nv=7); [tube([(0, -.076, .042), (s*.03, -.066, .038)], .0009, 'noir', 3) for s in (-1, 1)]
def poupee():   # la poupée de porcelaine, assise ; la robe de velours passé, les dentelles jaunies (la tête à part)
    n, k = fi(120, 60), fi(22, 12); P = [(.108, .0), (.116, .012), (.100, .045), (.070, .095), (.044, .135), (.036, .152), (.046, .185), (.045, .205), (.030, .226), (.016, .240), (.014, .256)]; zz = [q[1] for q in P]; rr = [q[0] for q in P]
    f = lambda a, z: (lambda r, w: ((r+w)*cos(a), (r*.92+w)*sin(a), z))(float(np.interp(z, zz, rr)), .0055*sin(a*15)*max(0, 1-z/.14)); nappe([[f(a, z) for a in np.linspace(0, 2*pi, n+1)] for z in np.linspace(0, .256, k+4)], 'ros2', double=True, L=9)
    for z, r, h, q in ((.040, .1105, .030, 26), (.090, .0790, .024, 20), (.238, .030, .030, 14)):
        nappe([[(lambda w: ((r+w)*cos(a), (r*.94+w)*sin(a), z-h*t))(.010*t+.0045*t*sin(a*q)+.002) for a in np.linspace(0, 2*pi, n+1)] for t in np.linspace(0, 1, 5)], 'cre', double=True, L=9); anneau(0, 0, z, r+.002, .0018, 'rou2', 'z', n//2, 5)
    [(lisr([(s*.030, -.07, .024), (s*.036, -.14, .022), (s*.038, -.195, .020)], [.018, .0155, .0115], 'cre', 12, 6), lisr([(s*.038, -.188, .020), (s*.039, -.205, .022), (s*.040, -.212, .046)], [.013, .0145, .0095], 'noir', 11, 5)) for s in S2]
    [(lisr([(s*.040, 0, .216), (s*.060, -.010, .198), (s*.070, -.030, .160), (s*.062, -.062, .132)], [.014, .0205, .0145, .0105], 'ros2', 12, 7), boule(s*.060, -.070, .126, .0095, 'pep', (1, 1.2, .8), 11, 7), [lisr([(s*.060+.0045*(u-1.5), -.076, .125), (s*.058+.0055*(u-1.5), -.090, .118)], [.0026, .0018], 'pep', 6, 3) for u in range(4)]) for s in S2]
def poupee_t():   # la tête : la porcelaine jaunie et fêlée, un éclat manquant à la tempe, les yeux de verre trop grands, les anglaises ternes
    C = 'crane'+str(MOB)
    if C not in CP:
        g = Glaise((-.075, -.080, -.02), (.075, .075, .14), fi(.0013, .0022)); g.ell((0, .006, .074), (.053, .056, .056), .004); g.ell((0, -.012, .040), (.040, .040, .036), .022); g.ell((0, -.040, .018), (.013, .010, .009), .012); [g.ell((s*.026, -.036, .036), (.014, .010, .012), .010) for s in S2]; g.ell((0, -.0540, .046), (.0046, .0060, .0050), .006); g.cone((0, 0, .03), (0, 0, -.012), .015, .015, .008)
        [g.ell((s*.0195, -.0535, .064), (.0125, .010, .0090), .004, True) for s in S2]; g.meche([(-.010, -.0535, .0295), (0, -.0560, .0290), (.010, -.0535, .0295)], [.0006, .0012, .0006], .002, 5, True); CP[C] = g.peau(2)
    V, F = CP[C]; V, F = reduire(V, F, fi(9000, 2200)); G.add(V, F, 'pep', L=9, ang=180)
    for s in S2:
        boule(s*.0195, -.0400, .064, .0118, 'oei', (1, 1, 1), 20, 14); boule(s*.0195, -.0480, .064, .0066, 'oeb', (1, .62, 1), 16, 9); boule(s*.0195, -.0508, .064, .0036, 'noir', (1, .5, 1), 12, 7); lisr([(s*.0065, -.0500, .0660), (s*.013, -.0535, .0718), (s*.021, -.0530, .0732), (s*.0325, -.0445, .0665)], [.0006, .0013, .0014, .0006], 'noir', 6, 5)
        [lisr([(s*(.010+.0052*k), -.0535+.0018*k*k*.35, .0722-.0009*abs(k-1.6)), (s*(.0092+.0066*k), -.0605+.002*k*k*.35, .0765)], [.0006, .0002], 'noir', 4, 2) for k in range(5)]; lisr([(s*.0095, -.0530, .0850), (s*.021, -.0520, .0885), (s*.034, -.0430, .0830)], [.0004, .0010, .0003], 'brun', 5, 5); boule(s*.030, -.0440, .0405, .010, 'jou', (1, .22, .75), 14, 9) if 0 else None
        lisr([(0, -.0562, .0318), (s*.004, -.0562, .0338), (s*.0095, -.0530, .0300)], [.0014, .0020, .0004], 'rou2', 7, 4); lisr([(0, -.0556, .0272), (s*.005, -.0545, .0268), (s*.0095, -.0528, .0296)], [.0021, .0018, .0004], 'rou2', 7, 4)
    for Q in ([(.030, -.0470, .100), (.034, -.0462, .088), (.029, -.0500, .080), (.035, -.0455, .056), (.032, -.0455, .046), (.036, -.0400, .034)], [(.034, -.0462, .088), (.042, -.0365, .084), (.047, -.0270, .088)], [(.035, -.0455, .056), (.043, -.0340, .050)], [(-.020, -.0520, .100), (-.024, -.0500, .092), (-.021, -.0525, .086)]): lisr(Q, .00065, 'noir', 4, 3)
    G.add([(.036, -.0462, .078), (.044, -.0375, .080), (.043, -.0385, .070), (.038, -.0445, .068)], [np.array([[0, 1, 2, 3]])], 'noir', L=9)
    m = fi(34, 20)
    for k in range(m):   # les anglaises : de longs tortillons qui tombent de la raie
        a = -pi/2+.60+(2*pi-1.20)*k/(m-1); r = .057; x, y = r*cos(a), r*sin(a)+.006; lisr([(x*.05, .004, .1315), (x*.60, y*.62, .122), (x*1.02, y*1.02, .092), (x*1.06, y*1.06, .070)], [.004, .0085, .0078, .0060], 'chv', 9, 7); l = 15.5+1.5*sin(k*2.3)
        lisr([(x*1.10+.0052*cos(t*1.35+k)*(1-.02*t), y*1.10+.0052*sin(t*1.35+k)*(1-.02*t), .076-.0056*t) for t in np.arange(0, l, fi(.55, .9))], [.0052*(1-.045*t*.55) if t < l*1.6 else .001 for t in range(len(np.arange(0, l, fi(.55, .9))))], 'chv', 8, 1)
    [lisr([(u*.006, -.016, .1305), (u*.020, -.045, .119), (u*.031, -.0535, .1025-.004*abs(u))], [.006, .0062, .0014], 'chv', 8, 6) for u in np.linspace(-1, 1, 11)]
    for s in S2: lisr([(s*.004, -.018, .134), (s*.022, -.016, .149), (s*.040, -.014, .142), (s*.036, -.016, .130), (s*.004, -.018, .132)], [.003, .0065, .0070, .0055, .003], 'rou2', 10, 6); lisr([(s*.004, -.020, .131), (s*.020, -.034, .124), (s*.030, -.040, .112)], [.003, .0045, .0035], 'rou2', 8, 4)
    boule(0, -.022, .133, .0070, 'rou2', nu=12, nv=8)
def camion():   # le camion de pompiers en tôle : 34 cm ; il avance vers -y ; les roues à part
    bx(-.055, .055, -.17, .17, .028, .050, 'noir', .004); bx(-.058, .058, -.175, -.060, .046, .098, 'rou', .010); bx(-.054, .054, -.130, -.062, .096, .142, 'rou', .012); bx(-.044, .044, -.1335, -.128, .103, .134, 'ble2', .003); [bx(s*.0545-.001, s*.0545+.001, -.122, -.075, .104, .134, 'ble2', .001) for s in S2]; bx(-.058, .058, -.055, .172, .046, .090, 'rou', .006); [bx(s*.0585-.0012, s*.0585+.0012, -.05, .168, .062, .068, 'jau', .0005) for s in S2]; [boule(s*.036, -.176, .068, .011, 'jau', (1, .5, 1), 12, 7) for s in S2]; bx(-.062, .062, -.186, -.172, .034, .046, 'chr', .003); [bx(-.03, .03, -.178, -.174, .056+.007*k, .059+.007*k, 'chr', .0005) for k in range(4)]
    boule(0, -.095, .150, .011, 'ble', (1, 1, 1.1), 12, 8); lathe(0, .075, .090, [(.030, 0), (.028, .018), (.018, .026)], 'chr2', 18)
    with G.at(0, .075, .116, rx=-.12):
        for s in S2: bx(s*.022-.003, s*.022+.003, -.21, .10, 0, .006, 'chr', .001)
        [tube([(-.022, -.20+.022*k, .003), (.022, -.20+.022*k, .003)], .0018, 'chr', 4) for k in range(14)]
def roue(): tournage((-.008, 0, 0), (.008, 0, 0), [(.027, 0), (.030, .15), (.030, .85), (.027, 1)], 'noir', 22); [tournage((s*.0082, 0, 0), (s*.0095, 0, 0), [(.016, 0), (.012, 1)], 'jau', 14) for s in S2]
def ballon():   # le ballon de caoutchouc, ses quartiers
    n, k = fi(30, 18), fi(18, 11)
    for q in range(6): nappe([[(.105*sin(p)*cos(a), .105*sin(p)*sin(a), .105*cos(p)) for a in np.linspace(q*pi/3, (q+1)*pi/3, n//5)] for p in np.linspace(0, pi, k)], ('rou', 'bla', 'ble')[q % 3], vers='dehors', L=9) if 0 else G.add(*(lambda P: (P.reshape(-1, 3), [np.array([[j*(n//5)+i, (j+1)*(n//5)+i, (j+1)*(n//5)+i+1, j*(n//5)+i+1] for j in range(k-1) for i in range(n//5-1)])]))(np.array([[(.105*sin(p)*cos(a), .105*sin(p)*sin(a), .105*cos(p)) for a in np.linspace(q*pi/3, (q+1)*pi/3, n//5)] for p in np.linspace(.001, pi-.001, k)])), ('rou', 'bla', 'ble')[q % 3], L=9, ang=180)
def bascule():   # le fauteuil à bascule en rotin ; pivot : le sol, au milieu des patins ; on s'y assied vers -y
    for s in S2: lisr([(s*.24, -.46, .10), (s*.24, -.25, .022), (s*.24, 0, .0135), (s*.24, .28, .024), (s*.24, .52, .13)], .0135, 'teck2', 9, 7); lisr([(s*.24, -.22, .02), (s*.25, -.24, .40), (s*.27, -.24, .60), (s*.28, -.10, .64), (s*.26, .18, .62), (s*.23, .26, .60)], .0125, 'teck2', 8, 6); lisr([(s*.24, .22, .03), (s*.23, .20, .38), (s*.22, .30, .80), (s*.19, .38, 1.10)], .0135, 'teck2', 8, 6)
    lisr([(-.19, .38, 1.10), (-.10, .40, 1.17), (0, .405, 1.19), (.10, .40, 1.17), (.19, .38, 1.10)], .0135, 'teck2', 8, 5); galbe(-.24, .24, -.26, .22, .37, .41, 'lin1', r=.018, bomb=-.012); nappe([[(x*(1-.12*t), .215+.085*t+.10*t*t*.9-.02*cos(x*6), .42+.68*t) for x in np.linspace(-.215, .215, fi(14, 8))] for t in np.linspace(0, 1, fi(12, 7))], 'lin1', double=True)
    if not MOB: [tube([(x*(1-.12*t), .208+.085*t+.10*t*t*.9-.02*cos(x*6), .42+.68*t) for t in np.linspace(0, 1, 8)], .003, 'sat2', 4) for x in np.linspace(-.20, .20, 11)]; [tube([(x*(1-.12*t), .208+.085*t+.10*t*t*.9-.02*cos(x*6), .42+.68*t) for x in np.linspace(-.21, .21, 8)], .003, 'sat2', 4) for t in np.linspace(.05, .95, 13)]
    lisr([(-.26, -.20, .36), (.26, -.20, .36)], .011, 'teck2', 7, 2); nappe([[(x, .20-.36*t if t < .55 else -.02-.0*t, .44+.36*(1-t)*0) for x in (-.1, .1)] for t in (0,)]*2, 'lin1', L=9) if 0 else None
def glaise_(nom, b0, b1, pas, m, nf, f, teint=None):
    c = nom+str(pas)
    if c not in CP: g = Glaise(b0, b1, pas); f(g); CP[c] = g.peau(2)
    V, F = CP[c]; V, F = reduire(V, F, nf); G.add(V, F, m, L=9, ang=180)
def main_():   # la main : maigre, les doigts trop longs, les ongles noirs ; l'avant-bras vient du mur (+x), la main va vers -x, la paume en bas
    D = [(-.038, .098, -.10), (-.013, .116, -.03), (.013, .112, .04), (.037, .092, .12)]; bouts = []
    def f(g):
        g.cone((.46, 0, .0), (.20, .004, .006), .036, .031, .01); g.cone((.20, .004, .006), (.02, 0, .0), .030, .0205, .015); g.ell((.015, .012, .008), (.012, .010, .010), .008); g.ell((-.045, 0, .002), (.050, .040, .0135), .016)
        for k, (y, l, e) in enumerate(D):
            P = [V3((-.080, y, .004)), V3((-.080-l*.42, y+e*l*.42, .026+.004*k % .01)), V3((-.080-l*.76, y+e*l*.80, .010)), V3((-.080-l, y+e*l*1.05, -.018))]; r = .0092-.0006*abs(k-1); g.cone(P[0], P[1], r, r*.82, .006); g.cone(P[1], P[2], r*.86, r*.72, .004); g.cone(P[2], P[3], r*.74, r*.50, .004); [g.ell(tuple(P[q]), (r*1.06,)*3, .004) for q in (0, 1, 2)]; bouts.append((P[2], P[3], r)); g.meche([V3((.0, y*.35, .017)), V3((-.045, y*.8, .0185)), P[0]+V3((0, 0, .008))], [.002, .0026, .002], .006, 5)
        P = [V3((-.015, -.036, -.002)), V3((-.050, -.072, .004)), V3((-.088, -.090, -.010))]; g.cone(P[0], P[1], .0125, .0095, .010); g.cone(P[1], P[2], .0092, .0060, .004); bouts.append((P[1], P[2], .0092))
        for q in S2: g.meche([V3((.42, q*.010, .034)), V3((.22, q*.012, .034)), V3((.03, q*.006, .020))], [.003, .004, .003], .008, 5)
    glaise_('main', (-.25, -.13, -.06), (.48, .10, .06), fi(.0026, .0040), 'morte', fi(9000, 2200), f)
    if not bouts: g_ = type('g', (), {k: (lambda s, *a, **b: None) for k in ('cone', 'ell', 'meche')})(); f(g_)
    for a, b, r in bouts: d = (b-a)/np.linalg.norm(b-a); lisr([b-d*.010+V3((0, 0, r*.42)), b+d*.004+V3((0, 0, r*.20)), b+d*.016-V3((0, 0, .004))], [r*.42, r*.40, r*.10], 'morte2', 6, 4)
def combine(): lisr([(-.095, 0, .018), (-.05, 0, .030), (.05, 0, .030), (.095, 0, .018)], [.013, .011, .011, .013], 'gris', 9, 5); [(lathe(s*.095, 0, -.012, [(.020, 0), (.026, .010), (.024, .026), (.012, .034)], 'gris', 18)) for s in S2]
def placard(): bx(0, .500, -.018, 0, 0, .635, 'fgr', .004, L=.2); bx(.40, .46, -.034, -.018, .05, .065, 'chr', .003)
def frigo_p(): galbe(0, .60, -.075, 0, .07, 1.49, 'bla', r=.035, e=.30, nu=40); bx(.52, .545, -.105, -.07, .85, 1.12, 'chr', .006); bx(.04, .16, -.080, -.074, 1.32, 1.345, 'chr', .003)
def armoire_p(s):   # une porte d'armoire, le gond en x=0, elle s'étend vers s*x ; la glace (o_glace) est posée par le jeu
    a, b = sorted((0, s*.70)); bx(a, b, -.024, 0, .11, 1.99, 'noy', .005, L=.2); a, b = sorted((s*.08, s*.62)); [bx(*q, 'noy2', .006, L=.2) for q in ((a, b, -.034, -.024, .20, .235), (a, b, -.034, -.024, 1.875, 1.91), (a, a+.03, -.034, -.024, .20, 1.91), (b-.03, b, -.034, -.024, .20, 1.91))]; boule(s*.665, -.036, 1.0, .014, 'lai', nu=10, nv=7)
def fond_():
    piece('fon', 'pfon', 'parq', 'teck2'); fenetre(13.4, 4.3, -pi/2, 1.1, 'sale', 'sale2', planches=1)
    # les traces : le papier déchiré, les marques au charbon, les photos retournées ; rien au milieu : le lit est à part
    for k in range(26):
        x, y = RG.uniform(9.9, 13.2), RG.uniform(2.6, 6.0)
        if abs(x-11.9) < .9 and abs(y-4.3) < 1.1: continue
        with G.at(x, y, .004+.0004*k, rz=RG.uniform(0, 6), rx=RG.uniform(-.05, .05)): w, h = RG.uniform(.05, .12), RG.uniform(.07, .15); nappe([[(-w+2*w*i/3, -h+2*h*j/3, .006*sin(i*2+k)*sin(j*1.7)+.005) for i in range(4)] for j in range(4)], ('pap', 'sale', 'kra')[k % 3], double=True)
    with G.at(9.95, 6.2, 0): bx(.05, .75, -.40, -.02, .08, .78, 'noy2', .008, L=.2); bx(.02, .78, -.43, 0, .78, .80, 'noy', .006); [bx(.09, .71, -.412, -.40, .11+.22*i, .315+.22*i, 'noy', .005) for i in range(3)]; [boule(x, -.42, .21+.22*i, .013, 'lai', nu=8, nv=6) for i in range(3) for x in (.25, .55)]; [(lathe(.16+.12*k, -.2+.05*(k % 2), .80, [(.028, 0), (.028, .012), (.013, .016), (.013, .05+.02*(k % 3)), (0, .055+.02*(k % 3))], 'cre', 12)) for k in range(5)]
    for x, y, h in ((10.4, 2.75, .05), (10.62, 2.70, .09), (13.05, 2.85, .06), (12.85, 2.70, .04), (13.1, 5.9, .08), (12.9, 6.0, .05)): lathe(x, y, 0, [(.045, 0), (.05, .003), (.016, .006), (.015, h), (0, h+.004)], 'cre', 14)   # les bougies fondues
    tube([(11.6, 4.3, H), (11.6, 4.3, H-.50)], .004, 'noir', 5); lathe(11.6, 4.3, H-.56, [(.02, .06), (.022, 0)], 'noir', 12, ferme=False); boule(11.6, 4.3, H-.60, .034, 'amp', (1, 1, 1.2), 14, 10)
def lit_f():   # le lit de fer : pivot au sol, au centre ; la tête vers +x ; 0,95 × 1,95, les cordes à linge nouées aux barreaux
    for x, h in ((-.99, .78), (.99, 1.12)):
        for s in S2: tube([(x, s*.48, 0), (x, s*.48, h)], .017, 'fer', 10); boule(x, s*.48, h+.018, .030, 'lai', nu=12, nv=8); boule(x, s*.48, .012, .022, 'noir', nu=8, nv=5)
        lisr([(x, -.48, h-.06), (x, -.24, h+.05), (x, 0, h+.09), (x, .24, h+.05), (x, .48, h-.06)], .013, 'fer', 8, 6); tube([(x, -.48, .42), (x, .48, .42)], .012, 'fer', 8); [tube([(x, -.40+.1*k, .42), (x, -.40+.1*k, h+.04-.12*abs(-.40+.1*k)**1.3)], .0070, 'fer' if k % 3 else 'rui', 6) for k in range(9)]; [boule(x, -.40+.1*k, h-.20, .014, 'rui', (1, 1, .8), 8, 6) for k in range(9)]
    for s in S2: bx(-.99, .99, s*.475-.012, s*.475+.012, .27, .33, 'fer', .003)
    galbe(-.96, .96, -.46, .46, .32, .50, 'sale', r=.05, nu=60); [lisr([(x, -.462, .41), (x, -.468, .41)], .008, 'sale2', 5, 2) for x in np.linspace(-.8, .8, 8)]; h = lambda x, y: .505+.008*sin(x*14+y*9)+.007*sin(y*21-x*6)
    nappe([[(x, y, h(x, y)) for x in np.linspace(-.955, .955, fi(60, 26))] for y in np.linspace(-.455, .455, fi(30, 14))], 'dra2', vers=(0, 0, 1), L=9); [nappe([[(x, s*(.458+.02*t+.010*sin(x*19)*t), h(x, s*.455)-(.10+.06*sin(x*3+s))*t) for x in np.linspace(-.955, .955, fi(60, 26))] for t in np.linspace(0, 1, 5)], 'dra2', double=True, L=9) for s in S2]
    with G.at(.72, 0, .505, ry=-.10): galbe(-.17, .17, -.31, .31, 0, .12, 'dra2', r=.05, bomb=.02)
def cle_():   # la clé : l'anneau, la tige, le panneton, et son étiquette de bois au bout d'une ficelle ; à plat, 9 cm
    anneau(0, .030, .006, .014, .0032, 'lai', 'z', 26, 7, (1.15, 1)); tournage((0, .016, .006), (0, -.050, .006), [(.0052, 0), (.0034, .06), (.0032, .94), (.0040, 1)], 'lai', 10); bx(-.0015, .0015, -.047, -.028, -.0, .0, 'lai', .0001) if 0 else bx(.002, .016, -.048, -.032, .0042, .0078, 'lai', .0005); bx(.006, .009, -.048, -.040, .0040, .0080, 'noir', .0002); lisr([(-.012, .036, .006), (-.030, .050, .004), (-.045, .044, .004)], .0011, 'cord', 4, 4)
    with G.at(-.062, .036, .001, rz=.5): bx(-.022, .022, -.012, .012, 0, .005, 'pin', .003); [bx(-.012, -.004, -.006+.010*k, -.004+.010*k, .005, .0054, 'rou2', .0001) for k in (0, 1)]; bx(-.013, -.011, -.006, .006, .005, .0054, 'rou2', .0001); bx(.006, .008, -.006, .006, .005, .0054, 'rou2', .0001)
exec(open(ICI+'/hante_meubles.py').read())   # les meubles galbés : ils remplacent ceux d'au-dessus
KITS = dict(porte=lambda: porte(.80), porte_e=porte_e, porte_s=lambda: porte(.80, m='sale', m2='sale2'), crucifix=crucifix, main=main_, ours=ours, ours_t=ours_t, lapin=lapin, lapin_t=lapin_t, poupee=poupee, poupee_t=poupee_t, camion=camion, roue=roue, ballon=ballon, cle=cle_, bascule=bascule, chaise=lambda: chaise('fobl', 'gris'), combine=combine, placard=placard, frigo_p=frigo_p, armoire_g=lambda: armoire_p(1), armoire_d=lambda: armoire_p(-1), lit_f=lit_f, rid_f=rid_f, rid_o=rid_o, chaine=chaine)
exec(open(ICI+'/hante_fouille.py').read())   # ce qui s'ouvre, et ce qu'on y trouve
KITS.update(KITS_F)
exec(open(ICI+'/hante_plan.py').read())   # la salle à manger de l'escalier Z, le renfoncement, le placard du fond
KITS.update(KITS_P)
exec(open(ICI+'/hante_photos.py').read())   # ce que montrent les photos de la famille : le meuble du poste, le sapin, la chaîne hi-fi, la vitrine
KITS.update(KITS_H); exec(open(ICI+'/hante_1042.py').read()); KITS.update(KITS_42); exec(open(ICI+'/hante_1043.py').read()); KITS.update(KITS_43); exec(open(ICI+'/hante_landau.py').read()); exec(open(ICI+'/hante_dino.py').read()); KITS.update(KITS_L)
exec(open(ICI+'/hante_jesus.py').read())   # la statue de plâtre de la chambre du frère, et ses éclats
KITS.update(jesus=jesus, jecl=jecl)
BIG = {'h79sal': .52, 'h79arb': .48, 'h79par': .68, 'h79enf': .58, 'h79fre': .60, 'h79bla': .80, 'h79drp': .22, 'h79aff': .20, 'h79jrn': .55, 'h79lin': .86, 'h79mir': .90, 'h79tab': .45, 'h79cui': .66, 'h79cou': .46, 'h79fon': .42, 'h79car': .25, 'h79gra': .30, 'h79moq': .15, 'h79vel': .62, 'h79cuir': .90, 'h79cup': .08, 'h79pul': .60, 'h79plu': .30, 'h79mou': .74, 'h79ctc': .50, 'h79lno': .05, 'h79pai': .80, 'h79tis': .70, 'h79sat': .84, 'h79tek': .78, 'h79pin': .78, 'h79noy': .74, 'h79ema': .93, 'h79laq': .92, 'h79chr': .60}
LU = lambda k, x, y, z, w, ra: ((*tr(k, x, y), z), w, ra)
LUMS = [[('surf', x) for x in range(len(FEN))], [LU('sal', 2.25, 1.75, 1.68, 26, .10), LU('sal', .35, .42, .72, 7, .06)], [LU('cou', x, 4.3, 2.32, 14, .08) for x in LAMPES_C]+[LU('pas', 6.8, 7.2, 2.36, 6, .06)], [LU('cui', 1.95, 6.35, 1.52, 20, .10), LU('fon', 12.6, 4.3, 1.95, 15, .05), LU('pal', -1.35, 4.0, 2.2, 17, .09), LU('fre', 9.1, 1.75, 1.72, 17, .10), LU('fre', 10.30, .27, 1.36, 6, .05), LU('fre', 9.42, 3.35, .99, 3, .05), LU('bai', 5.33, 6.10, 1.98, 9, .05), LU('bai', 3.55, 6.65, 2.22, 6, .05), LU('man', 2.45, 6.85, 1.62, 21, .10), LU('nic', 3.3, 9.0, 2.26, 11, .07), LU('nic', 3.69, 9.83, 1.02, 3, .04), LU('sdb', 5.25, 7.0, 2.32, 11, .09), LU('sdb', 6.06, 6.82, 2.0, 5, .05)], [LU('par', 7.33, .27, .80, 8, .07), LU('par', 7.33, 2.47, .80, 8, .07), LU('par', 6.0, 1.75, 1.72, 12, .10)], [LU('enf', 6.9, 5.95, 1.90, 18, .15)]]
if __name__ == '__main__':
    t1 = time.time(); sculpt.FIN = .66 if MOB else 1.
    couloir(); placardf(); palier(); voisin(); manger(); niche(); bains(); [chez(k, f) for k, f in (('sal', salon), ('par', parents), ('cui', cuisine), ('enf', enfant), ('fre', frere), ('bai', douche), ('fon', fond_))]
    for n, f in KITS.items(): G.objet('o_'+n); f()
    u_ = {q[2] for L in G.objs.values() for q in L}; [MAT.pop(m) for m in [m for m in MAT if m not in u_ and m != 'amp']]; print(len(MAT), 'matières')   # (256 au plus : celles qui ne servent pas s'en vont ; si leur liste change, tout recuire, pas seulement « ajout= »)
    NO = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NO}; print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), round(time.time()-t1), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/hante.pkl'
    def gris():   # le temps de la cuisson : chaque matière en gris (la lumière n'est pas colorée, elle prendra sa teinte dans le jeu)
        for q in MAT.values(): q['c0'] = q['c']; l = BIG.get(q['tex'], .30 if q['tex'] else None); l = float(np.dot(q['c'], (.3, .55, .15))) if l is None else l*float(np.dot(q['c'], (.3, .55, .15))); q['c'] = (max(.04, l),)*3
    SEUL = [a[6:].split(',') for a in sys.argv if a.startswith('ajout=')]   # hante.py <dossier> <qualité> ajout=dino,sal : ne cuire que ces objets et ces pièces, le reste vient de la dernière cuisson
    if MOB:
        A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NO]
    else:
        A = pickle.load(open(TMP, 'rb')) if SEUL else {}; fait = lambda n: not SEUL or n[2:] in SEUL[0]; gris(); amp = [i for i, n in enumerate(MAT) if n == 'amp']
        bandes = [n for n in NO if n.startswith('b_')]
        for n in NO:
            if not fait(n): D0[n] = A[n]
        for q in (0, 1) if any(fait(n) for n in bandes) else ():   # trois lumières à la fois : rouge, vert, bleu
            scene(); fond((0, 0, 0), 0); obs = {n: poser(n) for n in bandes}
            for c in range(3):
                col = tuple(float(i == c) for i in range(3))
                for l in LUMS[q*3+c]:
                    if l[0] == 'surf': k, s, x, w = FEN[l[1]]; x0, y0, x1, y1 = PI[k]; p, v = dict(S=((x, y0-.9, 2.7), (x+.5, y0+1.6, 0)), N=((x, y1+.9, 2.7), (x-.5, y1-1.6, 0)), E=((x1+.9, x, 2.7), (x1-1.6, x+.4, 0)))[s]; p, v = ((*tr(k, *q[:2]), q[2]) for q in (p, v)); surface(p, v, .7, .7, 170, col); b0, b1 = (dict(S=((x-w/2, y0-.05), (x+w/2, y0-.05)), N=((x-w/2, y1+.05), (x+w/2, y1+.05)), E=((x1+.05, x-w/2), (x1+.05, x+w/2)))[s])
                    else: lampe(l[0], l[1]*7, col, l[2])
            sc = bpy.context.scene.cycles; sc.max_bounces = 5; sc.diffuse_bounces = 4; sc.sample_clamp_indirect = 2
            me = bpy.data.meshes.new('ecran'); me.from_pydata([(-.05, 3.80, -.02), (-.05, 4.80, -.02), (-.05, 4.80, 2.10), (-.05, 3.80, 2.10)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('ecran', me))   # la porte d'entrée fermée : la lampe du palier n'entre pas dans le couloir
            for n, (o, D) in obs.items():
                if not fait(n): continue
                o_amp = np.isin(D['M'], amp); c = remplir(D, cuire(o, SPP)); c = lisse(D, c, r=.05); c = np.maximum(c, 0); D0[n].update({'V': D['V'], 'N': D['N'], 'U': D['U'], 'M': D['M'], 'T': D['T']}); D0[n]['JL'[q]] = c; print(n, 'JL'[q], np.percentile(c, [50, 90, 99], axis=0).round(3).tolist(), round(time.time()-t1), 's', flush=True)
        for n in NO:
            if n in bandes or not fait(n): continue
            scene(); fond((1, 1, 1), 1.); o, D = poser(n); c = cuire(o, SPP); c = remplir(D, c); J = lisse(D, c, r=.02).mean(1, keepdims=True); D0[n] = D; D['J'] = np.repeat(np.clip(J, .04, 1.2), 3, 1); D['L'] = D['J'].copy()
        for q in MAT.values(): q['c'] = q.pop('c0')
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/hante{'-l' if MOB else ''}.bin"; ecrire(f, D0, {'dedans': 1}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t1), 's')

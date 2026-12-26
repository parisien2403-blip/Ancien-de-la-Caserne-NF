# De Poissonnière à la gare du Nord : la banque aux arcades de pierre du carrefour, les entrées d'hôtel et leurs marquises, les cabines téléphoniques, la station de taxis, les chariots à bagages, les valises, les grilles d'aération du métro (d'après les vues de rue Panoramax)
#   python nord.py <dossier> [échantillons] [leger|compte|apercu]     Repère : la façade à y = 0, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cadet.py').read().split("\ndef arcade()")[0])
for n, c, k in (('blq', '#1f4f86', {}), ('blq2', '#173c68', {}), ('voile', '#f0e6d0', {}), ('gris_', '#5c646c', {}), ('gris2', '#474e55', {}), ('alu_', '#aab2b8', dict(metal=1, rough=.4)), ('alu2', '#7d868d', dict(metal=1, rough=.45)), ('vitre_', '#a9c4c8', {}), ('fer_', '#1f2a28', {}), ('tapis', '#8a1f2a', {}), ('buis_', '#3d6a34', {}), ('buis2', '#5a8a48', {}), ('pot_', '#b5652f', {}), ('bois_', '#6e3f20', {}), ('bois2', '#8c5a30', {}), ('cles', '#e2bf5a', dict(metal=1, rough=.3)), ('lamp', '#ffdf9e', {}), ('oran_', '#e0701f', {}), ('cuir1', '#7a4522', {}), ('cuir2', '#2c2f38', {}), ('cuir3', '#8f2a2e', {}), ('cuir4', '#b08d52', {}), ('pneu', '#17181a', {}), ('aff1', '#c8402e', {}), ('aff2', '#2f7a5a', {}), ('aff3', '#e6b93a', {}), ('neon', '#fff2cc', {})): mat(n, c, **k)
def baie_(L_, R, zs, F=-.20, zt=4.34):   # une travée de pierre à refends, ouverte d'un grand plein cintre
    w = L_/2; n = 11; T = np.linspace(0, pi, F3(25, 15, 9))
    for i in range(n):
        a, b = i*zt/n, (i+1)*zt/n; x = R+.16 if b <= zs else math.sqrt(max(0, (R+.16)**2-(max(a, zs)-zs)**2)); [bt_(s*x, s*w, F, 0, a+.012, b-.012, 'pierp', .012) for s in S2]
    [bt_(s*(R+.02), s*w, F+.03, 0, 0, zs, 'pierj', 0) for s in S2]
    nappe([[(q*math.cos(t), F+.035, zs+q*math.sin(t)) if q else (max(-w, min(w, (R+2)*math.cos(t))), F+.035, zt) for t in T] for q in (R+.05, 0)], 'pierj', vers=(0, -1, 0), L=9)
    pr = ((R, -.16), (R, .02), (R+.05, .06), (R+.16, .06), (R+.19, .02), (R+.19, -.03)); nappe([[(r*math.cos(t), F-e, zs+r*math.sin(t)) for t in T] for r, e in pr], 'pierp', vers=(0, -1, 0), L=9)
    [nappe([[(s*r, F-e, z) for z in (.34, zs)] for r, e in pr[:4]], 'pierp', vers=(0, -1, 0), L=9) for s in S2]; [bt_(s*(R-.02), s*(R+.24), F-.09, 0, zs-.13, zs, 'pierp', .015) for s in S2]
    bt_(-.13, .13, F-.13, 0, zs+R-.06, min(zt-.06, zs+R+.34), 'pierp', .03); LOIN or lathe(0, F-.13, zs+R+.02, [(0, 0), (.07, .02), (.09, .10), (.05, .20), (0, .22)], 'pierp', 10, L=9)
    [bt_(s*(R+.0), s*w, F-.05, 0, 0, .34, 'pierj', .015) for s in S2]; bande(-w, w, [(-F, zt-.05), (-F+.08, zt-.02), (-F+.12, zt+.06), (0, zt+.10)], 'pierp'); return T
def banque():
    R, zs = 1.42, 2.42; T = baie_(4.4, R, zs); y = -.07; bt_(-R, R, y-.05, 0, 0, .62, 'pierj', .015); [bt_(a, b, y-.075, y-.05, .12, .52, 'pierp', .012) for a, b in ((-1.3, -.06), (.06, 1.3))]; bt_(-R, R, y-.09, 0, .62, .69, 'blq', .01)
    [bt_(x-.035, x+.035, y-.04, y+.03, .69, zs, 'blq', .008) for x in (-1.38, -.47, .47, 1.38)]; bt_(-R, R, y-.06, y+.03, zs-.05, zs+.07, 'blq', .01); [bt_(-R, R, y-.025, y+.02, z-.018, z+.018, 'blq2') for z in (1.02, 2.0)]
    [tube([(.30*math.cos(t), y, zs+.05+.30*math.sin(t)), (R*math.cos(t), y, zs+R*math.sin(t))], .024, 'blq', 5, L=9) for t in np.linspace(0, pi, 7)[1:-1]]; [tube([(q*math.cos(t), y, zs+.02+q*math.sin(t)) for t in T], e, 'blq', 5, L=9) for q, e in ((.30, .024), (.88, .018), (R-.03, .034))]
    if not LOIN:   # la grille basse, forgée
        for k in range(17): x = -1.32+k*.165; tube([(x, y-.06, .69), (x, y-.06, 1.0)], .009, 'blq2', 4, L=9); boule(x, y-.06, 1.02, .018, 'lait', nu=6, nv=4)
def banque_in():
    nappe([[(x, -.01, z) for x in (-1.42, 1.42)] for z in (.66, 2.44)], 'voile', vers=(0, -1, 0), L=9); T = np.linspace(0, pi, F3(21, 13, 7)); nappe([[(q*math.cos(t), -.01, 2.42+q*math.sin(t)) for t in T] for q in (.01, 1.42)], 'voile', vers=(0, -1, 0), L=9)
    for s in S2: X = np.linspace(s*.95, s*1.40, F3(17, 9, 4)); nappe([[(x, -.03+.018*math.sin(x*52), z) for x in X] for z in (.68, 2.40)], 'blq2', vers=(0, -1, 0), L=9)
    for x, m, q in ((0, 'aff2', 1),):   # les affiches d'épargne : la tirelire, l'épi, la maison
        [bt_(a, b, -.05, -.03, 1.08, 1.94, 'pierp', .006) for a, b in ((-.88, -.54), (.54, .88))]; bt_(x-.30, x+.30, -.055, -.03, 1.14, 1.92, 'blanc_', .006); bt_(x-.27, x+.27, -.062, -.05, 1.17, 1.89, m); 
        if LOIN: continue
        if q == 0: boule(x, -.066, 1.55, .13, 'fl5', (1.2, .12, .9), 14, 8); boule(x+.15, -.07, 1.58, .06, 'fl5', (1, .15, 1), 8, 5); [bt_(x+s*.08-.02, x+s*.08+.02, -.07, -.06, 1.38, 1.46, 'fl5') for s in S2]; disque_y(x, -.066, 1.76, [(.045, 0), (.045, .006), (0, .006)], 'cles', 12)
        elif q == 1: tube([(x, -.066, 1.26), (x+.02, -.066, 1.78)], .010, 'cles', 4, L=9); [boule(x+.015+s*.045, -.068, 1.44+.06*k, .030, 'cles', (.7, .25, 1.4), 6, 4) for k in range(6) for s in S2]
        else: bt_(x-.13, x+.13, -.068, -.06, 1.36, 1.58, 'blanc_'); G.add([(x-.18, -.068, 1.58), (x+.18, -.068, 1.58), (x, -.068, 1.76)], [np.array([[0, 1, 2]])], 'aff1', L=9); bt_(x-.035, x+.035, -.072, -.066, 1.36, 1.49, 'bois_')
        [bt_(x-.20, x+.20-.08*k, -.066, -.06, 1.26-.045*k, 1.275-.045*k, 'blanc_') for k in range(2)]
def banque_porte():
    R, zs = 1.42, 2.42; T = baie_(4.4, R, zs); y = -.05
    for s in S2:
        bt_(s*.01, s*R, y, 0, .10, zs, 'gris_', .01); bt_(s*0, s*.05, y-.05, y, .10, zs, 'gris2')
        for z0, z1 in ((.24, .82), (.96, 1.72), (1.86, 2.28)): bt_(s*.16, s*1.28, y-.03, y, z0, z1, 'gris2', .012); bt_(s*.26, s*1.18, y-.055, y-.03, z0+.10, z1-.10, 'gris_', .014)
        boule(s*.20, y-.07, 1.34, .04, 'lait', nu=9, nv=6); [boule(s*(.14+.29*k), y-.035, .16, .018, 'lait', nu=6, nv=4) for k in range(F3(5, 3, 0))]
    nappe([[(q*math.cos(t), -.02, zs+q*math.sin(t)) for t in T] for q in (.01, R)], 'gris2', vers=(0, -1, 0), L=9); bt_(-R, R, y-.07, 0, zs-.04, zs+.08, 'gris_', .01); [tube([(.26*math.cos(t), y, zs+.05+.26*math.sin(t)), (R*math.cos(t), y, zs+R*math.sin(t))], .026, 'fer_', 5, L=9) for t in np.linspace(0, pi, 9)[1:-1]]; tube([(.26*math.cos(t), y, zs+.05+.26*math.sin(t)) for t in T], .026, 'fer_', 5, L=9)
    bt_(-R, R, -.42, 0, 0, .10, 'pierj', .015); bt_(1.74, 2.06, -.225, -.19, 1.30, 1.75, 'lait', .006); LOIN or [bt_(1.79, 2.01-.05*(k % 2), -.23, -.224, 1.63-.07*k, 1.645-.07*k, 'fer_') for k in range(5)]
def lanterne_(x, y, z): tube([(x, 0, z+.55), (x, y, z+.62), (x, y, z+.42)], .014, 'fer_', 5, L=9); lathe(x, y, z+.26, [(.13, 0), (.10, .08), (.02, .17), (0, .18)], 'fer_', 6, L=9); [tube([(x+.115*math.cos(a), y+.115*math.sin(a), z+.27), (x+.07*math.cos(a), y+.07*math.sin(a), z)], .008, 'fer_', 4, L=9) for a in np.arange(6)*pi/3]
def hotel():   # l'entrée d'hôtel : les piédroits, la porte vitrée, la marquise de fer et de verre, le tapis, les buis
    zt, w = 4.34, 2.2; n = 11; O = 1.30
    for i in range(n): a, b = i*zt/n, (i+1)*zt/n; [bt_(s*(O if b < 3.2 else 0), s*w, -.20, 0, a+.012, b-.012, 'pierp', .012) for s in S2]
    [bt_(s*O, s*w, -.17, 0, 0, 3.2, 'pierj', 0) for s in S2]; [bt_(s*O, s*w, -.25, 0, 0, .34, 'pierj', .015) for s in S2]; bande(-w, w, [(.20, zt-.05), (.28, zt-.02), (.32, zt+.06), (0, zt+.10)], 'pierp')
    [bt_(s*(O-.04), s*(O+.16), -.25, 0, 0, 3.10, 'pierp', .02) for s in S2]; y = -.08; [bt_(x-.045, x+.045, y-.04, y+.03, .02, 3.06, 'bois_', .01) for x in (-1.24, -.70, 0, .70, 1.24)]; [bt_(-1.28, 1.28, y-.05, y+.03, a, b, 'bois_', .01) for a, b in ((0, .08), (2.36, 2.48), (2.98, 3.14))]
    [bt_(a, b, y-.02, y+.02, .08, .62, 'bois2', .01) for a, b in ((-1.2, -.74), (-.66, -.04), (.04, .66), (.74, 1.2))]; [lisr([(s*.12, y-.05, .92), (s*.12, y-.12, 1.0), (s*.12, y-.12, 1.42), (s*.12, y-.05, 1.50)], .016, 'lait', F3(7, 5, 4), F3(10, 6, 3)) for s in S2]
    P, zi, ze = 1.55, 3.30, 3.12; X = np.linspace(-1.75, 1.75, F3(8, 8, 5))   # la marquise
    nappe([[(x, yy, zz) for x in np.linspace(-1.75, 1.75, F3(15, 8, 3))] for yy, zz in ((-.2, zi), (-P, ze))], 'vitre_', vers=(0, 0, 1), L=9); nappe([[(x, yy, zz-.012) for x in (-1.75, 1.75)] for yy, zz in ((-.2, zi), (-P, ze))], 'vitre_', vers=(0, 0, -1), L=9)
    [tube([(x, -.2, zi+.01), (x, -P, ze+.01)], .017, 'fer_', 5, L=9) for x in X]; bt_(-1.80, 1.80, -P-.03, -P+.01, ze-.10, ze+.05, 'fer_', .008); [bt_(s*1.74, s*1.80, -P, -.2, ze-.06, ze+.02, 'fer_') for s in S2]; bt_(-1.8, 1.8, -.24, -.18, zi-.05, zi+.05, 'fer_')
    [G.add([(x-.055, -P-.02, ze-.10), (x+.055, -P-.02, ze-.10), (x, -P-.02, ze-.24)], [np.array([[0, 2, 1]]), np.array([[0, 1, 2]])], 'vitre_', L=9) for x in np.linspace(-1.70, 1.70, F3(24, 14, 7))]
    for s in S2:   # les consoles et leurs volutes
        lisr([(s*1.5, -.2, 2.45), (s*1.5, -.45, 2.62), (s*1.5, -1.05, 2.92), (s*1.5, -1.42, 3.10)], .020, 'fer_', F3(7, 5, 4), F3(12, 6, 3)); LOIN or [tube([(s*1.5, -c-(r*(1-.8*t))*math.cos(a0+t*2.2*pi), z+(r*(1-.8*t))*math.sin(a0+t*2.2*pi)) for t in np.linspace(0, 1, 17)], .012, 'fer_', 5, L=9) for c, z, r, a0 in ((.42, 2.94, .17, pi/2), (.80, 3.04, .10, pi/2))]
        tube([(s*1.5, -.2, 4.1), (s*1.5, -P+.1, ze+.03)], .010, 'fer_', 4, L=9); lathe(s*1.72, -.62, 0, [(.0, 0), (.17, 0), (.22, .36), (.24, .38), (.24, .43), (.19, .43), (0, .40)], 'pot_', F3(14, 9, 6), L=9); lathe(s*1.72, -.62, .40, [(.025, 0), (.025, .25)], 'bois_', 5, L=9)
        for k in range(F3(70, 30, 9)): a, u = k*2.4, 1-2*(k+.5)/F3(70, 30, 9); q = math.sqrt(1-u*u)*.21; boule(s*1.72+q*math.cos(a), -.62+q*math.sin(a), .86+u*.21, .062 if not LOIN else .12, ('buis_', 'buis2')[k % 2], nu=6, nv=4)
    bt_(-.95, .95, -1.75, -.05, .004, .022, 'tapis', .004); [bt_(s*.88, s*.91, -1.75, -.05, .022, .026, 'cles', 0) for s in S2]; bt_(1.50, 1.98, -.235, -.19, 1.25, 1.85, 'lait', .006); bt_(1.54, 1.94, -.242, -.23, 1.29, 1.81, 'blq2'); LOIN or [bt_(1.62, 1.86-.04*(k % 3), -.246, -.24, 1.70-.075*k, 1.716-.075*k, 'blanc_') for k in range(5)]
def passage():   # le portail d'un passage couvert (Verdeau, Jouffroy côté Grange-Batelière) : les piédroits à bossages, l'architrave, la grille haute, les battants repliés, les lanternes
    zt, w, O = 4.34, 2.2, 1.55; n = 11
    for i in range(n): a, b = i*zt/n, (i+1)*zt/n; b < 3.86 and [bt_(s*O, s*w, -.20, 0, a+.012, b-.012, 'pierp', .012) for s in S2]
    [bt_(s*O, s*w, -.17, .4, 0, 3.9, 'pierj', 0) for s in S2]; [bt_(s*O, s*w, -.27, 0, 0, .40, 'pierj', .015) for s in S2]; [bt_(s*(O-.02), s*(O+.20), -.27, .1, .40, 3.55, 'pierp', .02) for s in S2]; [bt_(s*(O-.05), s*(O+.24), -.31, .1, a, b, 'pierp', .012) for s in S2 for a, b in ((.40, .52), (3.42, 3.55))]
    LOIN or [bt_(s*(O+.02), s*(O+.16), -.285, -.26, a, b, 'pierj', .008) for s in S2 for a, b in ((.62, 1.9), (2.02, 3.30))]
    bt_(-w, w, -.24, .4, 3.55, zt, 'pierj', .01); bande(-w, w, [(.24, 3.55), (.30, 3.57), (.30, 3.66), (.26, 3.70)], 'pierp'); bande(-w, w, [(.24, zt-.22), (.30, zt-.18), (.36, zt-.10), (.50, zt-.04), (.52, zt+.05), (0, zt+.10)], 'pierp'); LOIN or [bt_(x-.035, x+.035, -.38, -.24, zt-.17, zt-.10, 'pierp', 0) for x in np.linspace(-w+.06, w-.06, 32)]
    for s in S2:   # les consoles, les lanternes
        bt_(s*(w-.22), s*(w-.02), -.46, -.2, zt-.52, zt-.06, 'pierp', .02); boule(s*(w-.12), -.44, zt-.46, .085, 'pierp', (1, 1, 1), F3(10, 7, 5), F3(7, 5, 3)); x = s*(O+.33); lisr([(x, -.20, 2.62), (x, -.42, 2.60), (x, -.50, 2.74), (x, -.50, 2.86)], .018, 'fer_', F3(7, 5, 4), F3(10, 6, 3)); lathe(x, -.50, 2.84, [(.05, 0), (.09, .04), (.09, .06), (0, .06)], 'fer_', 6, L=9); lathe(x, -.50, 3.17, [(0, 0), (.14, 0), (.14, .03), (.05, .13), (.02, .15), (0, .21)], 'fer_', 6, L=9); [tube([(x+.095*math.cos(a), -.50+.095*math.sin(a), 2.88), (x+.125*math.cos(a), -.50+.125*math.sin(a), 3.18)], .009, 'fer_', 4, L=9) for a in np.arange(6)*pi/3]
    z0, z1, y = 2.78, 3.55, -.06; [bt_(-O, O, y-.02, y+.02, z-.025, z+.025, 'fer_', 0) for z in (z0, z1-.03)]; [tube([(q*math.cos(t), y, z0+q*.72*math.sin(t)) for t in np.linspace(0, pi, F3(21, 13, 7))], .015, 'fer_', 5, L=9) for q in (.34, .66, 1.0)]; [tube([(.34*math.cos(t), y, z0+.245*math.sin(t)), (1.0*math.cos(t), y, z0+.72*math.sin(t))], .010, 'fer_', 4, L=9) for t in np.linspace(0, pi, F3(13, 9, 5))]
    LOIN or [tube([(s*(1.27+.17*(1-.8*t)*math.cos(t*13)), y, z0+.36+.17*(1-.8*t)*math.sin(t*13)) for t in np.linspace(0, 1, 25)], .011, 'fer_', 5, L=9) for s in S2]; LOIN or [boule(.83*math.cos(t), y-.02, z0+.60*math.sin(t), .024, 'lait', nu=6, nv=4) for t in np.linspace(.25, pi-.25, 9)]
    for s in S2:   # les battants repliés contre le mur du porche
        X = s*(O-.05); [tube([(X, yy, .06), (X, yy, 2.62)], .011, 'fer_', 4, L=9) for yy in np.linspace(.02, .92, F3(9, 6, 4))]; [bt_(X-.014, X+.014, 0, .94, z, z+.04, 'fer_', 0) for z in (.06, .95, 1.10, 2.58)]; bt_(X-.008, X+.008, .02, .92, .10, .95, 'fer_', 0)
def passage_in():   # ce qu'on voit du passage depuis la rue : le dallage à cabochons, les devantures éclairées, l'étage, la verrière, la perspective
    O, D, H = 1.56, 15., 3.5; c = .52
    for i in range(6):
        for j in range(F3(29, 29, 14)): k = 1 if not LOIN else 2; x, yy = -O+i*c, j*c*k; bt_(x+.004, x+c-.004, yy, yy+c*k-.006, -.02, .012, ('blanc_', 'pierj')[(i+j) % 2], 0); LOIN or i and G.add([(x-.09, yy, .015), (x, yy-.09, .015), (x+.09, yy, .015), (x, yy+.09, .015)], [np.arange(4)[None]], 'fer_', L=9)
    for s in S2:
        T_ = ('bois_', 'pierp', 'blq2', 'pierp', 'bois2') if s > 0 else ('pierp', 'tapis', 'pierp', 'bois_', 'pierp')
        for q, m in enumerate(T_):
            a, b = .95+q*2.8, .95+q*2.8+2.74; X = s*O; e = lambda u: X+s*u; bt_(e(0), e(.12), a, b, 0, .62, m); bt_(e(-.05), e(.12), a, b, 2.72, H, m, .01); bt_(e(-.10), e(.12), a, b, H-.12, H, m, .01); [bt_(e(-.04), e(.12), y_-.05, y_+.05, 0, 2.75, m) for y_ in (a+.05, (a*2+b)/3, (a+2*b)/3, b-.05)]; nappe([[(e(.10), y_, z) for y_ in (a, b)] for z in (.62, 2.72)], 'lamp', vers=(-s, 0, 0), L=9)
            LOIN or [bt_(e(.03), e(.095), y_-.06, y_+.06, zz, zz+h_, ('cuir1', 'blq', 'aff1', 'cuir3', 'pierj', 'buis_')[(u+q+r) % 6], 0) for r, zz in enumerate((.66, 1.18, 1.70)) for u, y_ in enumerate(np.linspace(a+.2, b-.2, 11)) for h_ in (.16+.09*((u*7+r*3+q) % 4),)]; LOIN or [bt_(e(.02), e(.09), a+.08, b-.08, zz-.02, zz, 'bois_', 0) for zz in (1.16, 1.68)]; bt_(e(-.065), e(-.04), a+.35, b-.35, 2.95, 3.22, 'cles', 0)
        nappe([[(s*O, y_, z) for y_ in (0, .95)] for z in (0, H)], 'pierj', vers=(-s, 0, 0), L=9); nappe([[(s*(O+.0), y_, z) for y_ in (0, D)] for z in (H, 5.2)], 'pierj', vers=(-s, 0, 0), L=9)
        [bt_(s*(O-.03), s*O, y_-.42, y_+.42, H+.35, 5.0, 'lamp', 0) for y_ in np.arange(2.3, D, 2.8)]
    nappe([[(x, y_, z) for x, z in ((-O, 5.2), (0, 6.3), (O, 5.2))] for y_ in (0, D)], 'vitre_', vers=(0, 0, -1), L=9); [tube([(-O, y_, 5.2), (0, y_, 6.28), (O, y_, 5.2)], .03, 'fer_', 4, L=9) for y_ in np.arange(.5, D, 1.4)]
    nappe([[(x, D, z) for x in (-O, O)] for z in (0, 6.3)], 'pierj', vers=(0, -1, 0), L=9); T = np.linspace(0, pi, F3(17, 11, 7)); G.add([(-1.0, D-.02, 0), (1.0, D-.02, 0)]+[(1.0*math.cos(t), D-.02, 2.5+1.0*math.sin(t)) for t in T], [np.arange(len(T)+2)[None]], 'neon', L=9); [nappe([[(q*math.cos(t), D-e, 2.5+q*math.sin(t)) for t in T] for q, e in ((1.0, .0), (1.02, .12), (1.22, .12), (1.25, 0))], 'pierp', vers=(0, -1, 0), L=9)]; [bt_(s*1.02, s*1.22, D-.12, D, 0, 2.5, 'pierp', .01) for s in S2]; [tube([(0, D-.06, 2.5), (1.0*math.cos(t), D-.06, 2.5+1.0*math.sin(t))], .03, 'fer_', 4, L=9) for t in np.linspace(0, pi, 7)]; tube([(-1.0, D-.06, 2.5), (1.0, D-.06, 2.5)], .035, 'fer_', 4, L=9); bt_(-1., 1., D-.05, D-.03, 0, .9, 'cuir1', 0)
    [boule(0, y_, 3.1, .13, 'neon', nu=8, nv=6) for y_ in (1.6, 6., 10.5)]
    E, zo, Dm = 7.5, 1.7, 2.55   # le décor de théâtre : quinze mètres tassés dans deux et demi, justes pour l'œil du passant
    for k_, e in enumerate(G.objs[G.cur]): V = np.array(e[0], float); y_ = np.maximum(V[:, 1], 0); yn = Dm*(1-np.exp(-y_/5.))/(1-math.exp(-D/5.)); q = (E+yn)/(E+y_); V[:, 0] *= q; V[:, 2] = zo+(V[:, 2]-zo)*q; V[:, 1] = np.where(V[:, 1] > 0, yn, V[:, 1]); G.objs[G.cur][k_] = (V, *e[1:])
    for s in S2: lathe(s*(O+.33), -.50, 2.90, [(.0, 0), (.080, .01), (.108, .27), (0, .28)], 'neon', 6, L=9)
def hotel_in():   # le hall : le comptoir, le tableau des clefs, la lampe, l'escalier
    y = -.02; nappe([[(x, y, z) for x in (-1.26, 1.26)] for z in (.06, 3.0)], 'voile', vers=(0, -1, 0), L=9); bt_(-1.2, 1.2, y-.012, y, .06, 1.0, 'bois2'); bt_(-1.15, .0, y-.045, y, .62, 1.12, 'bois_', .01); bt_(-1.2, .05, y-.055, y, 1.12, 1.17, 'lait')
    bt_(-1.08, -.12, y-.02, y, 1.45, 2.22, 'bois_')
    for i in range(F3(6, 6, 3)):
        for j in range(4): x, z = -1.0+i*.80/F3(5, 5, 2), 1.55+j*.17; bt_(x-.055, x+.055, y-.026, y-.02, z-.06, z+.07, 'bois2'); (i*3+j) % 4 and bt_(x-.010, x+.010, y-.034, y-.026, z-.04, z+.04, 'cles')
    lathe(-.95, y-.03, 1.17, [(.05, 0), (.012, .03), (.012, .16), (0, .16)], 'lait', 8, L=9); lathe(-.95, y-.03, 1.30, [(.10, 0), (.06, .13), (0, .13)], 'lamp', 10, L=9)
    [bt_(.15+.13*k, 1.24, y-.02-.003*k, y-.003*k, .62+.17*k-.0, .79+.17*k, ('pierp', 'tapis')[k % 2]) for k in range(8)]; tube([(.15, y-.05, 1.35), (1.2, y-.05, 2.75)], .02, 'lait', 5, L=9); boule(0, y-.05, 2.70, .13, 'lamp', (1, .3, .8), 10, 6)
def cabine():   # la cabine téléphonique : l'aluminium, le bandeau, l'appareil à pièces et sa tablette
    [bt_(sx*.40, sx*.46, sy*.40, sy*.46, 0, 2.22, 'alu_', .008) for sx in S2 for sy in S2]; bt_(-.50, .50, -.50, .50, 2.20, 2.42, 'blq2', .02); bt_(-.47, .47, -.47, .47, 2.42, 2.46, 'alu2', .01); bt_(-.46, .46, -.46, .46, 0, .04, 'alu2')
    for z in (.30, 1.05, 2.14): [bt_(s*.41, s*.45, -.40, .40, z-.022, z+.022, 'alu_') for s in S2]; bt_(-.40, .40, .41, .45, z-.022, z+.022, 'alu_')
    bt_(-.40, .40, .415, .44, .04, .30, 'alu2'); [bt_(s*.415, s*.44, -.40, .40, .04, .30, 'alu2') for s in S2]; [bt_(a, b, -.45, -.42, .10, 2.14, 'alu_') for a, b in ((-.40, -.36), (-.02, .02), (.36, .40))]; [bt_(-.40, .40, -.45, -.42, z-.022, z+.022, 'alu_') for z in (.12, 1.05, 2.12)]; bt_(-.06, -.03, -.50, -.45, .92, 1.20, 'fer_')
    bt_(-.30, .30, .26, .42, .98, 1.02, 'alu_', .01); bt_(-.17, .17, .27, .42, 1.12, 1.72, 'gris_', .02); bt_(-.13, -.05, .20, .27, 1.22, 1.66, 'fer_', .02); bt_(.0, .14, .262, .27, 1.52, 1.62, 'vitre_'); LOIN or [bt_(.01+.045*i, .042+.045*i, .258, .27, 1.30+.05*j, 1.335+.05*j, 'alu_') for i in range(3) for j in range(4)]
    lisr([(-.09, .22, 1.24), (-.12, .16, 1.08), (.02, .18, 1.02), (.10, .26, 1.12)], .009, 'alu2', F3(6, 4, 3), F3(12, 6, 3)); bt_(.18, .38, .30, .40, 1.02, 1.26, 'aff3', .01); bt_(.18, .38, .30, .40, 1.27, 1.30, 'aff1')
def taxis():   # la borne d'appel et le caisson lumineux
    lathe(0, 0, 0, [(.10, 0), (.10, .03), (.045, .06), (.040, 2.55)], 'fer_', F3(12, 8, 5), L=9); bt_(-.14, .14, -.12, .06, 1.10, 1.62, 'oran_', .03); bt_(-.10, .10, -.135, -.12, 1.32, 1.56, 'fer_', .01); lathe(0, -.125, 1.16, [(.03, 0), (.03, .03), (0, .03)], 'alu_', 8, L=9); bt_(-.58, .58, -.10, .10, 2.52, 2.58, 'fer_', .01); bt_(-.58, .58, -.10, .10, 2.90, 2.96, 'fer_', .01)
def taxis_l(): bt_(-.56, .56, -.085, .085, 2.58, 2.90, 'neon')
def valise(x, y, z, l, p, h, m, rz=0.):
    with G.at(x, y, z, rz=rz):
        bt_(-l/2, l/2, -p/2, p/2, 0, h, m, .025); [bt_(s*l*.28-.014, s*l*.28+.014, -p/2-.006, p/2+.006, -.0, h+.006, 'cuir4' if m != 'cuir4' else 'cuir1') for s in S2]; [boule(sx*(l/2-.02), sy*(p/2-.02), zz, .026, 'lait', nu=5, nv=4) for sx in S2 for sy in S2 for zz in ((.02, h-.02) if not LOIN else ())]; tube([(-.07, 0, h), (-.06, 0, h+.045), (.06, 0, h+.045), (.07, 0, h)], .011, 'fer_', 5, L=9); bt_(-.03, .03, -p/2-.012, -p/2, h*.62, h*.74, 'lait')
def valises(): valise(-.25, 0, 0, .62, .19, .44, 'cuir1', .15); valise(.30, .10, 0, .50, .17, .36, 'cuir3', -.35); valise(-.20, .24, 0, .70, .22, .52, 'cuir2', .05); lathe(.34, -.28, 0, [(.0, 0), (.12, .0), (.13, .02), (.13, .15), (.11, .17), (0, .17)], 'cuir4', F3(18, 10, 6), L=9)
def chariot(plein=0):   # le chariot à bagages de la gare
    [disque_y(x, y+.02, .10, [(.10, 0), (.10, .04), (0, .04)], 'pneu', F3(14, 9, 6)) for x, y in ((-.42, -.24), (-.42, .24), (.44, 0))]; [tube([(-.50, s*.24, .20), (.46, s*.16, .20)], .016, 'alu_', 6, L=9) for s in S2]; [tube([(-.45+.15*k, -.24+.013*k, .20), (-.45+.15*k, .24-.013*k, .20)], .010, 'alu_', 5, L=9) for k in range(7)]
    [lisr([(-.50, s*.24, .20), (-.56, s*.25, .60), (-.62, s*.25, 1.0)], .016, 'alu_', F3(7, 5, 4), F3(8, 5, 2)) for s in S2]; tube([(-.62, -.27, 1.0), (-.62, .27, 1.0)], .022, 'oran_', 7, L=9); [tube([(-.53, -.24, z), (-.53, .24, z)], .010, 'alu_', 5, L=9) for z in (.42, .62)]; tube([(.46, -.16, .20), (.50, -.14, .34), (.50, .14, .34), (.46, .16, .20)], .014, 'alu_', 6, L=9)
    if plein: valise(-.05, 0, .22, .66, .36, .20, 'cuir2'); valise(-.02, 0, .43, .58, .32, .17, 'cuir1', .06); valise(-.10, .02, .61, .44, .28, .15, 'cuir3', -.08)
def grille(): bt_(-1.6, 1.6, -.62, .62, 0, .014, 'gris2', .004); [bt_(-1.54, 1.54, -.56+.062*k, -.53+.062*k, .014, .024, 'fer_', 0) for k in range(F3(19, 19, 9))]; [bt_(x-.015, x+.015, -.58, .58, .014, .028, 'gris_', 0) for x in (-1.55, -.78, 0, .78, 1.55)]
def fleurs(k):   # une touffe du massif : bégonias rouges, œillets d'Inde jaunes, pétunias roses et blancs
    n = F3(16, 9, 5)
    for i in range(n): a, r = i*2.4, .30*math.sqrt((i+.5)/n); boule(r*math.cos(a), r*math.sin(a), .10+.05*(1-r*3), .085 if not LOIN else .12, ('tigev', 'buis_', 'buis2')[i % 3], (1, 1, .85), F3(7, 5, 4), F3(5, 4, 3))
    n = F3(26, 14, 7); m = (('fl1', 'pomr'), ('fl2', 'oran'), ('fl5', 'fl3'))[k]
    for i in range(n): a, r = i*2.4+.7, .31*math.sqrt((i+.5)/n); boule(r*math.cos(a), r*math.sin(a), .225+.05*(1-r*3)+R_.uniform(-.015, .02), .038 if not LOIN else .06, m[i % 2], (1, 1, .55), F3(7, 5, 4), F3(4, 3, 3))
def carre_():
    for n, f in (('nd_bq', banque), ('i_bq', banque_in), ('nd_bqp', banque_porte), ('nd_hot', hotel), ('i_hot', hotel_in), ('nd_psg', passage), ('i_psg', passage_in), ('nd_tel', cabine), ('nd_tax', taxis), ('lum_tax', taxis_l), ('nd_val', valises), ('nd_cha', chariot), ('nd_chp', lambda: chariot(1)), ('nd_grl', grille), ('nd_fl1', lambda: fleurs(0)), ('nd_fl2', lambda: fleurs(1)), ('nd_fl3', lambda: fleurs(2))): G.objet(N(n)); f()
    G.objet(N('nd_ptl')); lathe(0, 0, 0, [(.07, 0), (.07, .04), (.045, .06), (.040, .94), (.052, .96), (.052, 1.0), (.03, 1.05), (0, 1.06)], 'fer_', F3(12, 8, 5), L=9)
    G.objet(N('lum_tel')); bt_(-.36, .36, -.36, .36, 2.17, 2.20, 'neon'); [bt_(a, b, c, d, 2.25, 2.37, 'neon') for a, b, c, d in ((-.42, .42, -.508, -.50), (-.42, .42, .50, .508))]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; carre_()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('nord', sols={}, vu=('i_bq', 'i_hot', 'i_psg', 'lum_tax', 'lum_tel'), r_l=.05, clair=.16)

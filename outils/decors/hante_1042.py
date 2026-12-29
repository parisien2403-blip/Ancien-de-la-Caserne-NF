# (10.642) Ce que la famille a demandé ensuite : la salle de bain blanche entre la chambre d'Olivier et le salon 2, le renfoncement du salon 2 (bureau, chaise, puzzle brun), le lit parapluie bleu et la garde-robe noire des parents,
#          le buffet de formica blanc de la cuisine, la porte du voisin sur le palier ; lu par hante.py après hante_photos.py
for n, c, t, e in (('cvm', '#734628', 'h79tis', .22), ('cvm2', '#573319', 'h79tis', .22), ('fobl', '#f2efe8', 'h79laq', .9), ('fobl2', '#dedad0', 'h79laq', .9), ('gnoir', '#19181b', 'h79laq', .9), ('gnoir2', '#0f0e10', 'h79laq', .9), ('alu', '#8b8d90', 'h79chr', .3), ('lbl', '#2c5fae', 'h79tis', .10), ('lblF', '#1b3f7c', 'h79tis', .10), ('lblC', '#4d7fca', 'h79tis', .10), ('puz1', '#7a4a24', 'h79tis', .35), ('puz2', '#5e3618', 'h79tis', .35), ('puz3', '#8f6034', 'h79tis', .35), ('puz4', '#4a2a14', 'h79tis', .35), ('puzD', '#b9a27c', None, 1), ('carB', '#e9e6dd', 'h79ema', .5), ('joint', '#a39e92', None, 1), ('eausale', '#4b4431', 'h79laq', .9)): M(n, c, t, e)
def oreilles(P):   # couper un contour en triangles, même quand il rentre
    P = [tuple(p) for p in P]; I = list(range(len(P))); T = []; ar = lambda a, b, c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    if sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))) < 0: I.reverse()
    while len(I) > 3:
        for k in range(len(I)):
            a, b, c = I[k-1], I[k], I[(k+1) % len(I)]
            if ar(P[a], P[b], P[c]) <= 1e-14: continue
            if any(q not in (a, b, c) and ar(P[a], P[b], P[q]) >= 0 and ar(P[b], P[c], P[q]) >= 0 and ar(P[c], P[a], P[q]) >= 0 for q in I): continue
            T.append((a, b, c)); I.pop(k); break
        else: break
    return T+[tuple(I)] if len(I) == 3 else T
_PZ = {}
def forme_puz(s):   # une pièce de côté 1, centrée ; s : (bas, droite, haut, gauche), 1 la tétine sort, -1 elle rentre, 0 le bord droit
    if s in _PZ: return _PZ[s]
    n = fi(9, 5); C = []
    for k, q in enumerate(s):
        u, v = ((1, 0), (0, 1), (-1, 0), (0, -1))[k], ((0, -1), (1, 0), (0, 1), (-1, 0))[k]; B = [(-.5, 0)]
        if q: B += [(-.20, .012*q), (-.085, .0), (-.070, .040*q)]+[(-.118*cos(a), q*(.125+.105*sin(a))) for a in np.linspace(-.65, pi+.65, n)]+[(.070, .040*q), (.085, .0), (.20, .012*q)]
        C += [(u[0]*a+v[0]*(.5+b), u[1]*a+v[1]*(.5+b)) for a, b in B]
    _PZ[s] = C, oreilles(C); return _PZ[s]
def piece_puz(x, y, z, a, c, s, m, e=.0024, dos=False, rx=0):
    P, T = forme_puz(s); n = len(P)
    with G.at(x, y, z, rz=a, rx=rx):
        G.add([(p[0]*c, p[1]*c, e) for p in P], [np.array(T)], 'puzD' if dos else m, L=.2); nappe([[(p[0]*c, p[1]*c, q) for p in P+[P[0]]] for q in (0, e)], 'puzD', double=True, L=.2)
def puzzle(x, y, z, a, nx, ny, c, manque=(), g=3):   # la partie déjà assemblée ; il manque des pièces
    r = np.random.default_rng(g); H_ = r.integers(0, 2, (nx+1, ny+1, 2))*2-1
    with G.at(x, y, z, rz=a):
        for i in range(nx):
            for j in range(ny):
                if (i, j) in manque: continue
                s = (-H_[i, j, 0] if j else 0, H_[i+1, j, 1] if i < nx-1 else 0, H_[i, j+1, 0] if j < ny-1 else 0, -H_[i, j, 1] if i else 0); piece_puz((i-(nx-1)/2)*c*1.006, (j-(ny-1)/2)*c*1.006, 0, r.normal()*.006, c, tuple(int(q) for q in s), ('puz1', 'puz2', 'puz3', 'puz4')[int((i*.7+j*1.3+r.random()*1.6) % 4)])
def boite_puz(x, y, z, a, w=.32, d=.23, h=.05, k=0, vide=False):
    with G.at(x, y, z, rz=a):
        if vide: [bx(*q, 0, h, 'puz3', .002, L=.2) for q in ((-w/2, w/2, -d/2, -d/2+.004), (-w/2, w/2, d/2-.004, d/2), (-w/2, -w/2+.004, -d/2, d/2), (w/2-.004, w/2, -d/2, d/2))]; bx(-w/2, w/2, -d/2, d/2, 0, .004, 'puzD', .001, L=.2)
        else: rond(-w/2, w/2, -d/2, d/2, 0, h, ('puz2', 'puz1', 'puz4')[k % 3], .006, .003); bx(-w/2+.02, w/2-.02, -d/2-.0012, -d/2+.001, .012, h-.012, 'kra', .0004, L=.2); bx(-w/2+.02, w/2-.02, -d/2+.02, d/2-.02, h, h+.0008, 'puz3', .0003, L=.2)
# ————————————————————————————————————————————————————————— le renfoncement du salon 2 : le bureau, la chaise, le puzzle brun
def niche():
    piece('nic', 'pman', 'sctc', 'cheneF', 'man'); r = np.random.default_rng(11); s_ = lambda: tuple(int(q) for q in r.integers(0, 2, 4)*2-1); bru = lambda: ('puz1', 'puz2', 'puz3', 'puz4')[r.integers(4)]
    with G.at(3.28, 9.79, 0):   # le bureau de chêne : le plateau débordant, deux caissons, le tiroir du milieu ; la face vers -y
        rond(-.70, .70, -.33, .30, .730, .765, 'chene', .020, .012, bas=True); rond(-.665, .665, -.28, .285, .610, .732, 'cheneF', .012, .006)
        for s in S2:
            a, b = sorted((s*.655, s*.300)); rond(a, b, -.28, .285, .070, .615, 'chene', .014, .008); rond(a-.008, b+.008, -.290, .290, .0, .075, 'cheneF', .010, .005)
            for i in range(3): bouge(a+.025, b-.025, .100+.168*i, .250+.168*i, -.28, 'chene', .010, .012, .004, .004); poignee((a+b)/2, -.300, .180+.168*i, .040, 'laiton')
        bouge(-.275, .275, .625, .718, -.28, 'chene', .010, .012, .004, .004); poignee(0, -.300, .676, .045, 'laiton')
        # la lampe de banquier, éteinte ou non : le pied, la verrière verte
        lathe(.50, .12, .765, [(.075, 0), (.078, .008), (.060, .018), (.018, .030), (.012, .060), (.012, .27), (.016, .28), (0, .285)], 'laiton', fi(34, 18)); lisr([(.50, .12, 1.04), (.46, .10, 1.075), (.41, .08, 1.080)], .006, 'laiton', 8, 4)
        with G.at(.41, .06, 1.075): nappe([[(x_, .072*cos(a), .060*sin(a)-.002) for a in np.linspace(-.15, pi+.15, fi(18, 10))] for x_ in np.linspace(-.125, .125, fi(9, 5))], 'verb', double=True, L=.2); [nappe([[(s*.125, .072*q*cos(a), .060*q*sin(a)) for a in np.linspace(0, pi, 14)] for q in (1, .02)], 'laiton', double=True, L=.2) for s in S2]; tournage((-.07, 0, .015), (.07, 0, .015), [(.012, 0), (.016, .1), (.016, .9), (.010, 1)], 'amp', 12)
        # le puzzle commencé, ses trous ; les pièces en vrac, la boîte ouverte et son couvercle
        puzzle(-.14, -.06, .7655, .05, 9 if not MOB else 7, 7 if not MOB else 5, .046 if not MOB else .058, ((4, 3), (5, 3), (4, 2), (7, 6), (8, 6), (8, 5), (1, 0), (0, 0), (6, 1)) if not MOB else ((3, 2), (4, 2), (6, 4), (0, 0), (5, 1)))
        for i in range(26 if not MOB else 14):
            t = i/(26 if not MOB else 14); x_, y_ = (.17+.24*r.random(), -.27+.26*r.random()) if t < .6 else (-.60+.16*r.random(), -.27+.32*r.random()); piece_puz(x_, y_, .7655+.0012*(i % 4), r.uniform(0, 6.28), .040 if not MOB else .050, s_(), bru(), dos=i % 5 == 0, rx=.03*r.normal())
        boite_puz(-.52, .17, .765, .12, vide=True); [piece_puz(-.52+.11*r.normal()*.8, .17+.07*r.normal()*.7, .771+.003*i, r.uniform(0, 6.28), .040, s_(), bru(), rx=.12*r.normal()) for i in range(16 if not MOB else 8)]
    for i in range(15 if not MOB else 8): piece_puz(2.62+1.35*r.random(), 8.75+.72*r.random(), .001, r.uniform(0, 6.28), .042 if not MOB else .052, s_(), bru(), dos=i % 4 == 1)   # tombées par terre
    for i in range(5 if not MOB else 3): piece_puz(2.7+1.1*r.random(), 7.9+.55*r.random(), .001, r.uniform(0, 6.28), .042, s_(), bru())   # et jusque dans la salle à manger
    with G.at(3.16, 9.24, 0, rz=pi+.34): z_(Z_PAILLEE)
    with G.at(4.2, 9.15, 0, rz=-pi/2):   # trois étagères et les boîtes de puzzles
        for z in (1.25, 1.62, 1.99): rond(-.44, .44, -.27, -.004, z, z+.024, 'chene', .012, .006, bas=True); [lisr([(s*.34, -.006, z-.14), (s*.34, -.05, z-.05), (s*.34, -.22, z-.004)], [.010, .011, .008], 'laiton', 7, 4) for s in S2]
        [boite_puz(-.22+.004*i, -.14, 1.274+.052*i, .04*(-1)**i, .34, .23, .050, i) for i in range(3)]; [boite_puz(.22, -.14, 1.274+.045*i, -.05*(-1)**i, .30, .22, .043, i+1) for i in range(2)]; [boite_puz(-.18, -.14, 1.644+.062*i, .03*i, .36, .24, .060, i+2) for i in range(4)]; boite_puz(.24, -.14, 1.644, .3, .30, .22, .055, 0); [boite_puz(.05, -.14, 2.014+.05*i, .08*i-.05, .38, .24, .048, i) for i in range(3)]
    with G.at(2.35, 9.35, 1.50, rz=pi/2):   # un puzzle fini, encadré ; il manque une pièce au milieu
        cadre(.52, .40, 'cheneF', 'noir', .036, None)
        with G.at(0, -.020, 0, rx=pi/2): puzzle(0, 0, 0, 0, 9 if not MOB else 6, 7 if not MOB else 5, .050 if not MOB else .070, ((4, 3),) if not MOB else ((3, 2),), 8)
    boule(3.3, 9.0, H-.16, .075, 'amp', nu=fi(26, 14), nv=fi(18, 10)); lathe(3.3, 9.0, H-.09, [(.05, 0), (.06, .02), (.055, .09)], 'laiton', 26)
# ————————————————————————————————————————————————————————— la salle de bain : petite, blanche ; la baignoire au fond, le lavabo, l'étagère
def carreaux(p, d, l, h, c=.10):   # un soubassement de faïence blanche : les joints en creux, les carreaux un à un sur la grande version
    p, d = V3((*p, 0)), V3((*d, 0)); n = V3((-d[1], d[0], 0)); nappe([[p+n*.004+V3((0, 0, z)), p+d*l+n*.004+V3((0, 0, z))] for z in (0, h)], 'joint' if not MOB else 'carB', vers=tuple(n), L=.2)
    nx, nz = max(1, round(l/c)), round(h/c); w = l/nx
    if not MOB:
        for i in range(nx):
            for k in range(nz):
                a, b, z0, z1 = i*w+.0013, (i+1)*w-.0013, k*h/nz+.0013, (k+1)*h/nz-.0013; e = .0025; q = lambda u, z, o: p+d*u+n*(.004+o)+V3((0, 0, z)); nappe([[q(a, z0, 0), q(b, z0, 0)], [q(a+e, z0+e, .004), q(b-e, z0+e, .004)], [q(a+e, z1-e, .004), q(b-e, z1-e, .004)], [q(a, z1, 0), q(b, z1, 0)]], 'carB', vers=tuple(n), L=.2)
    q0, q1 = p+n*.002, p+d*l+n*.016; bx(min(q0[0], q1[0]), max(q0[0], q1[0]), min(q0[1], q1[1]), max(q0[1], q1[1]), h, h+.022, 'bla', .004, L=.2)
def bains():
    piece('sdb', 'pbla', 'sctc', 'bla'); x0, y0, x1, y1 = PI['sdb']; carreaux((x1, y0), (0, 1), y1-y0, 1.50); carreaux((x1, y1), (-1, 0), x1-x0, 1.50); carreaux((x0, y1), (0, -1), y1-y0-.02, 1.50)
    # la baignoire émaillée, encastrée, son tablier carrelé ; l'eau brune qui stagne
    rond(x0+.02, x1-.02, 7.40, y1-.012, .505, .560, 'bla', .055, .020, haut=False, bas=True); cx, cy = (x0+x1)/2, 7.745; R_ = [tour_(a, b, r, fi(10, 5)) for a, b, r in ((.910, .333, .05), (.905, .328, .05), (.840, .262, .17), (.825, .247, .18), (.800, .225, .17), (.745, .190, .15), (.700, .160, .12), (.40, .08, .06))]
    nappe([[(cx+x, cy+y, z) for x, y in q] for q, z in zip(R_, (.556, .562, .562, .550, .42, .24, .190, .182))], 'bla', ferme=True, vers=(0, 0, 1), L=.2); G.add([(cx+x, cy+y, .182) for x, y in R_[-1]], [np.arange(len(R_[-1]))[None]], 'bla', L=.2)
    E_ = tour_(.795, .220, .17, fi(10, 5)); G.add([(cx+x, cy+y, .400) for x, y in E_], [np.arange(len(E_))[None]], 'eausale', L=.2)
    p = V3((x1-.02, 7.40, 0)); nappe([[(x, 7.405, z) for x in (x0, x1)] for z in (0, .51)], 'carB' if MOB else 'joint', vers=(0, -1, 0), L=.2)
    if not MOB: [nappe([[(x0+.10*i+.0013, 7.4048, .1*k+.0013), (x0+.10*i+.0987, 7.4048, .1*k+.0013)], [(x0+.10*i+.004, 7.4005, .1*k+.004), (x0+.10*i+.096, 7.4005, .1*k+.004)], [(x0+.10*i+.004, 7.4005, .1*k+.096), (x0+.10*i+.096, 7.4005, .1*k+.096)], [(x0+.10*i+.0013, 7.4048, .1*k+.0987), (x0+.10*i+.0987, 7.4048, .1*k+.0987)]], 'carB', vers=(0, -1, 0), L=.2) for i in range(19) for k in range(5)]
    # le mélangeur au mur, la douchette sur son crochet, son flexible
    with G.at(x1, 7.745, .78, rz=-pi/2):
        tournage((-.085, -.045, 0), (.085, -.045, 0), [(.014, 0), (.020, .1), (.020, .9), (.014, 1)], 'chr', 14); [(tournage((s*.085, -.045, 0), (s*.085, 0, 0), [(.013, 0), (.013, .7), (.030, .75), (.030, 1)], 'chr', 14), tournage((s*.085, -.045, 0), (s*.142, -.045, 0), [(.010, 0), (.024, .3), (.027, .7), (.018, 1)], 'chr', 6)) for s in S2]; lisr([(0, -.050, -.01), (0, -.10, -.015), (0, -.165, -.030), (0, -.175, -.055)], [.015, .014, .013, .013], 'chr', 12, 5)
        lisr([(.0, -.045, .02), (.0, -.055, .12), (.0, -.050, .16)], .009, 'chr', 9, 4); lisr([(-.055, -.05, .165), (.0, -.050, .17), (.075, -.055, .175)], [.012, .013, .010], 'cre', 10, 4); tournage((.075, -.055, .175), (.110, -.085, .165), [(.012, 0), (.018, .3), (.036, .8), (.034, 1)], 'chr', 20); lisr([(0, -.055, -.02), (.05, -.075, -.18), (.12, -.10, -.30), (.17, -.08, -.20), (.10, -.06, -.02), (-.02, -.055, .10), (-.05, -.05, .16)], .0070, 'alu', 8, 7)
    lisr([(cx+.62, cy, .29), (cx+.60, cy-.10, .45), (cx+.56, cy-.22, .565), (cx+.55, cy-.26, .567)], .0016, 'laiton', 5, 5)   # la chaînette de la bonde
    r = np.random.default_rng(4); [lisr([(cx-.3+.9*r.random(), cy-.1+.2*r.random(), .4015)]+[(cx-.3+.5*r.random()+.1*j, cy-.13+.26*r.random(), .4015) for j in range(3)], .0009, 'noir', 3, fi(7, 4)) for _ in range(9 if not MOB else 5)]   # de longs cheveux noirs sur l'eau
    rond(cx-.80, cx-.70, 7.435, 7.50, .562, .586, 'savon', .02, .010); lathe(cx-.86, 8.03, .562, [(.026, 0), (.030, .01), (.030, .15), (.013, .175), (.013, .20), (0, .202)], 'ver2', 20); lathe(cx-.77, 8.04, .562, [(.022, 0), (.026, .01), (.024, .12), (.012, .14), (.014, .165), (0, .166)], 'ora', 20)
    # le lavabo sur colonne, sa tablette, le globe ; local : le mur en y=0, la face vers -y
    with G.at(x1-.010, 6.82, 0, rz=-pi/2):
        ellipse_([(0, -.17, 0, .105, .095), (0, -.17, .03, .100, .090), (0, -.165, .12, .068, .062), (0, -.16, .45, .060, .055), (0, -.155, .60, .075, .068), (0, -.155, .68, .11, .095)], 'bla'); ellipse_([(0, -.20, .655, .10, .09), (0, -.21, .70, .20, .145), (0, -.215, .76, .252, .190), (0, -.218, .80, .270, .206), (0, -.218, .818, .270, .207), (0, -.218, .824, .260, .198), (0, -.226, .822, .212, .145), (0, -.228, .800, .202, .135), (0, -.225, .740, .160, .105), (0, -.220, .710, .060, .045)], 'bla'); ellipse_([(0, -.220, .710, .062, .047), (0, -.220, .709, .001, .001)], 'bla2', vers=(0, 0, 1)); lathe(0, -.22, .7105, [(.022, 0), (.022, .003), (0, .003)], 'noir', 16); rond(-.24, .24, -.075, -.002, .740, .835, 'bla', .02, .010)
        for s, c in ((-1, 'rou'), (1, 'ble')): lathe(s*.12, -.050, .835, [(.020, 0), (.016, .012), (.012, .030), (.026, .040), (.028, .058), (.018, .068), (0, .070)], 'chr', 7); boule(s*.12, -.050, .905, .008, c, (1, 1, .4), 10, 6); lisr([(s*.12, -.055, .855), (s*.12, -.095, .868), (s*.12, -.130, .858), (s*.12, -.135, .846)], [.010, .010, .008, .008], 'chr', 9, 4)
        with G.at(0, -.008, 1.62): cadre(.44, .56, 'chr', 'glace', .016)
        rond(-.25, .25, -.115, -.006, 1.235, 1.250, 'bla', .020, .004, bas=True); lathe(-.15, -.06, 1.25, [(.030, 0), (.034, .006), (.036, .095), (.033, .095), (.030, .008), (0, .008)], 'ver2', 22); [lisr([(-.15+.010*q, -.06, 1.26), (-.15+.030*q, -.06+.008*q, 1.395)], [.004, .0032], c, 6, 2) for q, c in ((-1, 'rou'), (0, 'ble'), (1, 'jau'))]; lathe(.02, -.06, 1.25, [(.020, 0), (.022, .01), (.022, .07), (.010, .085), (.010, .10), (0, .10)], 'brun', 18); rond(.09, .20, -.09, -.03, 1.25, 1.268, 'edr2', .02, .007)
        rond(-.10, .10, -.05, -.006, 1.99, 2.03, 'chr', .01, .006); boule(0, -.095, 2.005, .062, 'amp', nu=20, nv=14); [boule(s*.0, -.05, 2.0, .02, 'chr', nu=9, nv=6) for s in (0,)]
    with G.at(x0, 7.20, 1.62, rz=pi/2):   # le porte-serviettes et la serviette blanche, tachée
        [tournage((s*.13, 0, 0), (s*.13, -.06, 0), [(.018, 0), (.018, .2), (.008, .3), (.008, 1)], 'chr', 12) for s in S2]; tube([(-.14, -.06, 0), (.14, -.06, 0)], .007, 'chr', 8); nappe([[(x, -.060+(.012+.010*sin(x*46)*min(1, abs(t)*1.6))*(1 if t > 0 else -1), .008-abs(t)*(.62 if t < 0 else .50)) for x in np.linspace(-.115, .115, fi(24, 12))] for t in np.linspace(-1, 1, fi(22, 12))], 'dra', double=True, L=9)
    lathe(5.98, 6.42, 0, [(.10, 0), (.125, .03), (.14, .34), (.15, .36), (.14, .37), (.12, .05), (0, .04)], 'lin1', fi(30, 18)); nappe([[(5.98+.137*t*cos(a), 6.42+.137*t*sin(a), .35+.06*(1-t*t)+.016*sin(a*3+t*6)) for a in np.linspace(0, 2*pi, 25)] for t in np.linspace(.01, 1, 6)], 'dra', double=True, L=9)
    boule(5.25, 7.0, H-.10, .10, 'amp', (1, 1, .7), fi(28, 16), fi(16, 9)); lathe(5.25, 7.0, H-.045, [(.075, 0), (.085, .012), (.085, .045)], 'chr', 26); interrupteur((5.42, y0, 1.15), (0, 1))
# ————————————————————————————————————————————————————————— les parents : la garde-robe noire à deux portes coulissantes, le lit parapluie bleu
GRY, GRL, GRP, GRH = -.84, 1.56, .60, 2.24   # le milieu, la longueur, la profondeur, la hauteur ; contre le mur ouest
def garde_robe():   # le corps ; local : le mur en y=0, la face vers -y ; les portes sont à part (gr_p)
    w = GRL/2
    for x0, x1 in ((-w, -w+.024), (w-.024, w), (-.012, .012)): bx(x0, x1, -(GRP if abs(x0+x1) > .1 else GRP-.10), -.004, .0, GRH, 'gnoir', .003, L=.3)
    bx(-w, w, -.012, -.002, 0, GRH, 'gnoir2', .001, L=.3); rond(-w-.015, w+.015, -GRP-.018, -.002, GRH, GRH+.045, 'gnoir', .008, .006, bas=True); bx(-w+.02, w-.02, -GRP+.02, -.01, .0, .085, 'gnoir', .003, L=.3); bx(-w+.02, w-.02, -GRP, -.01, GRH-.045, GRH, 'gnoir', .003, L=.3)
    for z0, z1 in ((.085, .092), (GRH-.052, GRH-.045)): [bx(-w+.02, w-.02, y-.004, y+.004, z0, z1, 'alu', .001, L=.4) for y in (-GRP+.012, -GRP+.034, -GRP+.056)]   # les rails
    for s in S2:   # dedans : la tringle, la planche, des vêtements sombres
        a, b = sorted((s*.02, s*(w-.03))); bx(a, b, -GRP+.10, -.012, 1.92, 1.94, 'gnoir2', .002, L=.3); tube([(a, -.27, 1.80), (b, -.27, 1.80)], .012, 'chr', 10)
        for i in range(5):
            with G.at(a+.10+(b-a-.16)*i/4.6, -.27, 1.79, rz=pi/2+.12*((i*7) % 3-1)): manteau(.17, (1.10, .82, 1.24, .90, 1.02)[(i+(s > 0)) % 5], ('mant1', 'mant3', 'mant4', 'mant2', 'mant1')[(i+2*(s > 0)) % 5], i*1.7+s)
    [rond(-.70+.36*i, -.42+.36*i, -.40, -.10, .085, .085+.13+.03*(i % 2), ('brun', 'noir', 'kra')[i % 3], .012, .006) for i in range(4)]
def gr_p():   # une porte coulissante : le cadre noir, le miroir (posé par le jeu), la cuvette de doigt ; pivot : en bas au milieu, la face vers -y
    w, h = .40, 2.09; bx(-w, w, -.004, .012, 0, h, 'gnoir2', .002, L=.3)
    for q in ((-w, w, 0, .055), (-w, w, h-.045, h), (-w, -w+.040, 0, h), (w-.040, w, 0, h)): bx(q[0], q[1], -.016, .014, q[2], q[3], 'gnoir', .004, L=.3)
    [bx(s*(w-.020)-.007, s*(w-.020)+.007, -.018, -.014, .92, 1.10, 'alu', .003, L=.3) for s in S2]
def lit_parapluie():   # le lit d'enfant pliant, tout en toile bleue ; local : la longueur en y, au sol, au centre
    a, b, h = .31, .56, .74; n = fi(40, 20); P = tour_(a, b, .075, fi(9, 5)); P = np.vstack([P, P[:1]]); lg = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); T = np.linspace(0, lg[-1], fi(170, 80)); X, Y = np.interp(T, lg, P[:, 0]), np.interp(T, lg, P[:, 1])
    co = np.array([[s*(a-.02), t*(b-.02)] for s in S2 for t in S2]); pr = np.min(np.hypot(X[:, None]-co[:, 0], Y[:, None]-co[:, 1]), 1); mou = np.clip((pr-.05)/.25, 0, 1)
    f = lambda q: [(x*(1-.030*m*sin(pi*q)*(1+.4*sin(t*9+q*5))), y*(1-.018*m*sin(pi*q)*(1+.4*sin(t*7+q*4))), .10+(h-.13)*q-.022*m*q**5+.004*sin(t*60+q*7)*(1-q)*m) for x, y, m, t in zip(X, Y, mou, T)]
    nappe([f(q) for q in np.linspace(0, 1, fi(16, 9))], 'lbl', double=True, L=.6); nappe([[(x*.945, y*.968, z) for x, y, z in f(q)] for q in np.linspace(.2, 1, fi(10, 6))], 'lblF', double=True, L=.6)
    bo = [(x, y, h-.018-.020*m) for x, y, m in zip(X, Y, mou)]; lisr(bo[::fi(3, 4)]+[bo[0]], .026, 'lblF', fi(14, 8), 2); lisr([(x*1.045, y*1.03, z-.055) for x, y, z in bo[::fi(3, 4)]]+[(bo[0][0]*1.045, bo[0][1]*1.03, bo[0][2]-.055)], .0035, 'lblC', 6, 2)   # le bourrelet du haut, son passepoil
    for s in S2:
        for t in S2: lisr([(s*(a-.012), t*(b-.012), .05), (s*(a-.012), t*(b-.012), h-.03)], .021, 'lblF', 12, 6); lathe(s*(a-.012), t*(b-.012), 0, [(.024, 0), (.028, .01), (.028, .05), (.020, .062)], 'noir', 16); boule(s*(a-.012), t*(b-.012), h-.012, .034, 'lblF', (1, 1, .8), 14, 9)
    for q in (.30, .62): lisr([(x*1.006, y*1.004, z) for x, y, z in f(q)[::fi(3, 4)]]+[(f(q)[0][0]*1.006, f(q)[0][1]*1.004, f(q)[0][2])], .0028, 'lblC', 5, 2)   # les coutures piquées
    N = fi(26, 14); nappe([[(x, y, .27+.016*sin(x*21+y*8)*sin(y*13)+.012*(1-(x/.29)**4)*(1-(y/.53)**4)-.010*math.exp(-((y-.02)/.012)**2)) for x in np.linspace(-.285, .285, N)] for y in np.linspace(-.525, .525, fi(44, 22))], 'lblC', vers=(0, 0, 1), L=.6)   # le petit matelas, son pli
    with G.at(.02, .33, .325, rz=.10): coussin_(-.17, .17, -.11, .11, -.035, .045, 'lblC', .45, .20, 1.2, None, 'lblF', 5)
    nappe([[(x+.02*sin(y*9), y-.18, .312+.018*sin(x*16+y*9)+.014*sin(y*21-x*6)+.03*math.exp(-((x-.05+.2*y)/.06)**2)) for x in np.linspace(-.25, .22, N)] for y in np.linspace(-.30, .14, fi(30, 16))], 'lblF', double=True, L=.6)   # la couverture repoussée
    rond(-.10, .10, -b*1.03-.006, -b*1.03+.004, .40, .52, 'lblC', .02, .003)   # la poche, vide
# ————————————————————————————————————————————————————————— la cuisine : le buffet de formica blanc
def buffet_formica():   # local : le mur en y=0, la face vers -y ; en bas deux portes et deux tiroirs, la niche, en haut deux portes vitrées
    w = .55; rond(-w+.03, w-.03, -.37, -.01, 0, .075, 'gris', .01, .004); rond(-w, w, -.42, -.004, .075, .880, 'fobl', .014, .007); rond(-w-.012, w+.012, -.450, -.002, .880, .912, 'fobl', .018, .010, bas=True); P_ = [(-w-.012, -.004), (-w-.012, -.436), (-w, -.450), (w, -.450), (w+.012, -.436), (w+.012, -.004)]; lisr([(x, y, .896) for x, y in P_], .0055, 'chr', 6, 1)
    for s in S2:
        a, b = sorted((s*.008, s*(w-.012))); bouge(a, b, .715, .865, -.42, 'fobl', .014, .016, .003, .004); bouge(a, b, .095, .700, -.42, 'fobl', .014, .016, .003, .004); [lisr([(s*.13+q*.055, -.436, z), (s*.13+q*.050, -.462, z), (s*.13+q*.03, -.466, z), (s*.13-q*.03, -.466, z)], .0055, 'chr', 8, 3) for q in S2 for z in (.79, .640)]
    for s in S2: bx(min(s*w, s*(w-.020)), max(s*w, s*(w-.020)), -.30, -.004, .912, 1.98, 'fobl', .003, L=.3)
    bx(-w+.02, w-.02, -.012, -.004, .912, 1.98, 'fobl2', .001, L=.3); bx(-w+.02, w-.02, -.29, -.004, 1.27, 1.290, 'fobl', .003, L=.3); bx(-w+.02, w-.02, -.27, -.012, 1.62, 1.632, 'fobl2', .002, L=.3); rond(-w-.010, w+.010, -.318, -.002, 1.98, 2.005, 'fobl', .012, .007, bas=True)
    for s in S2:   # les portes vitrées : le cadre, la vitre fumée, la poignée
        a, b = sorted((s*.004, s*(w-.006))); [bx(*q, 'fobl', .003, L=.3) for q in ((a, b, -.318, -.300, 1.292, 1.332), (a, b, -.318, -.300, 1.938, 1.978), (a, a+.040, -.318, -.300, 1.292, 1.978), (b-.040, b, -.318, -.300, 1.292, 1.978))]; lisr([(s*.030, -.318, 1.58), (s*.030, -.338, 1.59), (s*.030, -.338, 1.67), (s*.030, -.318, 1.68)], .005, 'chr', 8, 3)
        [[lathe(s*(.13+.17*i), -.15, 1.291+.013*j, [(.04, 0), (.070, .010), (.074, .013), (.04, .004)], ('cre', 'bla', 'ora')[(i+j) % 3], 26) for j in range(5-i)] for i in range(3 if not MOB else 2)]; [lathe(s*(.10+.095*i), -.14, 1.633, [(.024, 0), (.026, .003), (.033, .085), (.031, .085), (.024, .010), (0, .009)], 'verb', 20) for i in range(4)]
    # dans la niche : la boîte à pain, le moulin, la balance rouge
    rond(-.44, -.06, -.27, -.05, .913, 1.10, 'fobl2', .05, .014); bouge(-.42, -.08, .935, 1.075, -.27, 'fobl', .02, .010, .010, .004); bouton(-.25, -.286, 1.055, .010, 'chr'); rond(.06, .24, -.25, -.07, .913, 1.01, 'rou', .02, .010); lathe(.15, -.16, 1.01, [(.03, 0), (.03, .015), (.095, .022), (.115, .045), (.110, .045), (.09, .028), (0, .026)], 'chr', 30); tournage((.15, -.25, .965), (.15, -.256, .965), [(.034, 0), (.034, 1)], 'cre', 22)
    rond(.33, .43, -.21, -.11, .913, 1.03, 'cheneF', .008, .005); lathe(.38, -.16, 1.03, [(.040, 0), (.044, .012), (.036, .034), (.010, .044), (.008, .060)], 'chr', 22); lisr([(.38, -.16, 1.09), (.46, -.20, 1.095)], .005, 'chr', 7, 2); boule(.46, -.20, 1.108, .012, 'noir', nu=10, nv=7)
# ————————————————————————————————————————————————————————— la porte du voisin, en face, sur le palier
def voisin():
    cadre_porte('x', -2.8, 3.88, 4.70, HP, faces=(0, 1))
    with G.at(-2.765, 3.885, 0, rz=pi/2): porte(.81)
    bx(-3.2, -2.80, 3.80, 4.80, 0, HP, 'noir', .003, L=.5) if not MOB else None
    tournage((-2.746, 4.29, 1.45), (-2.738, 4.29, 1.45), [(.013, 0), (.013, .5), (.009, 1)], 'lai', 16); tournage((-2.738, 4.29, 1.45), (-2.7365, 4.29, 1.45), [(.0055, 0), (.004, 1)], 'noir', 10)   # le judas
    with G.at(-2.746, 4.29, 1.60, rz=pi/2): bx(-.060, .060, -.004, 0, -.017, .017, 'lai', .001); bx(-.054, .054, -.0052, -.003, -.012, .012, 'pap', .0004)
    tournage((-2.7, 3.70, 1.22), (-2.686, 3.70, 1.22), [(.034, 0), (.034, .5), (.026, 1)], 'lai', 26); tournage((-2.686, 3.70, 1.22), (-2.679, 3.70, 1.22), [(.011, 0), (.009, 1)], 'cre', 16)   # sa sonnette
    for a, b, m in ((.34, .22, 'coco'), (.31, .19, 'coco')): rond(-2.40-b, -2.40+b, 4.29-a, 4.29+a, .001, .016+.004*(a < .32), m, .02, .005)
    lathe(-2.52, 3.42, 0, [(.085, 0), (.095, .01), (.115, .20), (.125, .215), (.115, .225), (.105, .20), (0, .19)], 'pal3', 26); [lisr([(-2.52+.02*cos(k), 3.42+.02*sin(k), .20), (-2.52+.07*cos(k), 3.42+.07*sin(k), .42), (-2.52+(.16+.05*(k % 2))*cos(k), 3.42+(.16+.05*(k % 2))*sin(k), .46-.05*(k % 3))], [.004, .009, .002], 'morte2' if k % 2 else 'buis', 6, 5) for k in range(9)]   # une plante oubliée
KITS_42 = dict(gr_p=gr_p)

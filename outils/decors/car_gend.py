# Le car de la gendarmerie des années 80 : bleu, le toit blanc, les grilles aux fenêtres, les gyrophares. Lu par autos.py, dans l'espace de bus.py (ses outils : flanc, bout, peau_, baie, arche, roue)
#   +x vers l'avant, la porte à droite (-y)
R2 = (.08, .08); GD = [(-4.94, -3.66, 1.50, 2.30, R2), (-3.50, -2.22, 1.50, 2.30, R2), (-2.06, -.78, 1.50, 2.30, R2), (-.62, .66, 1.50, 2.30, R2), (.82, 2.10, 1.50, 2.30, R2), (2.26, 3.54, 1.50, 2.30, R2)]
PG = [(4.02, 4.86, 1.32, 2.30, R2), (4.02, 4.86, .60, 1.10, (.05, .05))]; GG = [(4.02, 5.02, 1.36, 2.30, R2)]
def coul(h, sg=None): return 'car' if h < 2.46 else 'abn'
def contour(f, a, b, c, e, r, m='ajt', ep=.007): O = fin_(tour_(a, b, c, e, r, 4), (.6, .3)); J = [f(*q, -.002) for q in O]; LOIN or tube(J+J[:2], ep, m, 4, L=9)
def rond_(c, s, R, m, prof=.03, m2='ach'):   # un feu rond : la couronne, le verre bombé ; s = 1 devant, -1 derrière
    with G.at(c[0], c[1], c[2], ry=s*pi/2): lathe(0, 0, 0, [(R*1.12, -.02), (R*1.15, prof*.7), (R, prof)], m2, S_(24, 14, 8), L=9, ferme=False); lathe(0, 0, 0, [(R, prof*.8), (R*.6, prof*1.35), (0, prof*1.55)], m, S_(24, 14, 8), L=9)
def car_caisse():
    global VERRE
    VERRE = []; H = [HB, .45, .62, 1.0, 1.16, HC, 1.9, 2.42, 2.46, 2.54, 2.60, 2.64, 2.68, 2.72, 2.76, 2.79, 2.82, 2.84, 2.86, 2.875, 2.89, 2.90]; H = H if not LOIN else [HB, .62, 1.16, HC, 2.46, 2.60, 2.72, 2.82, 2.90]
    for sg, V in ((1, GD+PG), (-1, GD+GG)):
        f = flanc(sg); peau_(f, np.linspace(X0, X1, F3(24, 12, 5)), H, V+[(x-.66, x+.66, HB-.01, 1.16, None) for x in (RAV, RAR)], coul, sens=sg); [arche(sg, x) for x in (RAV, RAR)]; [baie(f, t, (.6, .45), coulisse=t[0] < 4) for t in V]
        E = sorted([(x-.66, x+.66) for x in (RAV, RAR)])
        def jonc(h, r, m, coupe): [tube([f(a, h, -r*.3), f(u, h, -r*.3)], r, m, F3(6, 5, 4), L=9) if u > a+.02 else None for a, u in zip([X0]+[b for _, b in coupe], [a for a, _ in coupe]+[X1])]
        jonc(HC, .016, 'abn', [(3.92, 5.3)] if 1 else []); jonc(.52, .013, 'alu', E+([(3.92, 4.98)] if sg > 0 else [])); jonc(HB+.01, .014, 'noir', E); jonc(2.46, .015, 'alu', [])
        for a, b, c, e, _ in GD:   # les grilles relevées devant les fenêtres
            if LOIN: continue
            g = lambda u, h: f(u, h, -.045); O = [g(*q) for q in ((a-.03, c-.03), (a-.03, e+.03), (b+.03, e+.03), (b+.03, c-.03))]; tube(O+O[:2], .010, 'cav', 5, L=9)
            [tube([g(a-.03, h), g(b+.03, h)], .0042, 'cav', 3, L=9) for h in np.linspace(c, e, 11 if FIN_ else 6)[1:-1]]; [tube([g(u, h) for h in (c-.03, 1.9, e+.03)], .0042, 'cav', 3, L=9) for u in np.linspace(a, b, 12 if FIN_ else 6)[1:-1]]
            [tube([f(u, h, .0), g(u, h)], .008, 'cav', 4, L=9) for u in (a+.1, b-.1) for h in (c-.03, e+.03)]
        [contour(f, *q, (.03, .03)) for q in ((-1.80, -.72, .58, .98), (-.60, .48, .58, .98), (.60, 1.68, .58, .98), (-5.05, -3.42, .62, 1.10))]; LOIN or [B(x-.05, x+.05, sg*(W-.004), sg*(W+.012), .93, .95, 'ach', .004) for x in (-1.26, -.06, 1.14)]   # les soutes
        LOIN or [T_([(-4.95, sg*(W+.004), .68+.05*i), (-3.55, sg*(W+.004), .68+.05*i)], .010, 'cav', 4) for i in range(8)]   # les ouïes du moteur
        LOIN or ecrit('GENDARMERIE', lambda u, w, e=0: f(.16+sg*u, 1.165+w, -.006), .20, 'abn', .013)
        B(3.74, 3.80, sg*W, sg*(W+.012), 1.16, 1.20, 'orange', .004)
        if sg > 0: contour(f, 3.92, 4.98, .42, 2.40, (.05, .05), 'gomme', .010); T_([(3.99, W+.02, 1.17), (4.11, W+.02, 1.17)], .012, 'ach', 6)   # la porte
        else: contour(f, 3.92, 5.10, .62, 2.40, (.05, .05), 'ajt'); T_([(3.99, -(W+.02), 1.17), (4.11, -(W+.02), 1.17)], .012, 'ach', 6)
    # la face : le pare-brise en deux vitres, la calandre, les phares ronds, le nom au front
    f = bout(1); PB = [(.018, .955, 1.36, 2.32, (.06, .10)), (-.955, -.018, 1.36, 2.32, (.06, .10))]; peau_(f, VB, H, PB, coul, sens=-1); [baie(f, t, (.12, .3)) for t in PB]
    prof = [(0, .30), (-.075, .32), (-.095, .38), (-.095, .50), (-.075, .56), (0, .575)]
    for q, sx in ((f, 1), (bout(-1), -1)): nappe([[q(v, h, d) for v in VB] for d, h in prof], 'abn', vers=(sx, 0, 0), L=9); tube([q(v, .44, -.095) for v in VB if abs(v) < .9999], .018, 'gomme', F3(7, 5, 4), L=9); tube([q(v, 2.46, -.004) for v in VB if abs(v) < .9999], .015, 'alu', F3(7, 5, 4), L=9)
    tube([f(v, HC-.10, -.004) for v in VB if abs(v) < .9999], .016, 'abn', F3(7, 5, 4), L=9); LOIN or ecrit('GENDARMERIE', lambda u, w, e=0: f(-u/1.2, 2.59+w, -.006), .135, 'cav', .010)
    O = [f(v, h, .0) for v, h in fin_(tour_(-.42, .42, .72, 1.10, (.05, .05)), (.1, 9))]; tube(O+O[:2], .014, 'ach', F3(7, 5, 4), L=9); LOIN or [tube([f(v, h, -.006) for v in np.linspace(-.40, .40, 7)], .010, 'alu', 5, L=9) for h in np.linspace(.76, 1.06, 7)]
    for s in S2:
        rond_(f(s*.70, .88, -.002), 1, .115, 'aph'); rond_(f(s*.50, .68, -.002), 1, .055, 'aph'); rond_(f(s*.86, 1.12, -.002), 1, .045, 'aor')
        T_([(5.60, s*.52, 1.315), (5.585, s*.14, 1.62), (5.575, s*.10, 1.70)], .008, 'noir', 5, 2); T_([(5.590, s*.13, 1.42), (5.555, s*.105, 2.0)], .009, 'gomme', 5)
        T_([(5.36, s*1.02, 2.42), (5.58, s*1.20, 2.44), (5.62, s*1.34, 2.36), (5.62, s*1.34, 1.90)], .013, 'noir', 7, 4)
        with G.at(*Q(5.63, s*1.34, 2.08), rz=s*.35): bx(-.035, .035, -.10, .10, -.20, .20, 'noir', .03 if not LOIN else 0, L=9); bx(-.040, -.034, -.082, .082, -.18, .18, 'ach', 0, L=9)
    immat_ = lambda q, z, s, m: (nappe([[q(v, h, -.104) for v in np.linspace(-.20, .20, 5)] for h in (z-.055, z+.055)], m, double=True, L=9), LOIN or ecrit('2920307', lambda u, w, e=0: q(-s*u/1.2 if s > 0 else u/1.2, z+w, -.108), .062, 'ajt', .005))
    immat_(f, .44, 1, 'apb'); immat_(bout(-1), .44, -1, 'ajn')
    # l'arrière : la lunette grillagée, le capot du moteur, l'échelle, les feux ronds
    f = bout(-1); LU = (-.62, .62, 1.62, 2.28, R2); peau_(f, VB, H, [LU], coul, sens=1); baie(f, LU, (.2, .4)); contour(f, -.70, .70, .66, 1.36, (.04, .05)); LOIN or [tube([f(v, h, -.004) for v in np.linspace(-.60, .60, 7)], .011, 'cav', 5, L=9) for h in np.linspace(.74, 1.08, 8)]
    LOIN or ecrit('GENDARMERIE', lambda u, w, e=0: f(u/1.2, 1.24+w, -.006), .115, 'abn', .009); LOIN or [tube([f(-.62, h, -.045), f(.62, h, -.045)], .0045, 'cav', 3, L=9) for h in np.linspace(1.62, 2.28, 9)]
    [rond_(f(s*.86, h, -.002), -1, .065, m) for s in S2 for h, m in ((.74, 'afr'), (.92, 'aor'), (1.10, 'afr'))]
    [T_([(-5.35, s, 1.40), (-5.60, s, 1.42), (-5.56, s, 2.80), (-5.30, s, 3.02)], .014, 'alu', 6, 3) for s in (.70, 1.0)]; LOIN or [T_([(-5.585+.02*(h-1.5), .70, h), (-5.585+.02*(h-1.5), 1.0, h)], .011, 'alu', 5) for h in np.arange(1.55, 2.8, .26)]
    # le toit : la calotte, la galerie et ses caisses, les trappes, les deux gyrophares, le haut-parleur, l'antenne
    U = np.linspace(-1, 1, F3(9, 5, 3)); nappe([[Q(x, (W-1.0)*u, 2.90+.012*(1-u*u)) for u in U] for x in np.linspace(-5.26, 5.215, 5)], 'abn', vers=(0, 0, 1), L=9)
    for s in S2: T_([(-5.0, s*.86, 3.06), (-1.2, s*.86, 3.06)], .014, 'alu', 6); LOIN or [T_([(x, s*.86, 2.80), (x, s*.86, 3.06)], .010, 'alu', 5) for x in np.linspace(-5.0, -1.2, 5)]
    [T_([(x, -.86, 3.06), (x, .86, 3.06)], .012, 'alu', 5) for x in np.linspace(-5.0, -1.2, 4 if LOIN else 9)]; B(-4.6, -3.3, -.62, .62, 3.07, 3.26, 'cav', .02); B(-3.0, -2.0, -.55, .20, 3.07, 3.22, 'cav', .02)
    for x in (.6, 2.8): B(x-.40, x+.40, -.36, .36, 2.895, 2.95, 'abn', .02)
    for s in S2: x, y, z = Q(4.55, s*.72, 2.86); lathe(x, y, z, [(.085, 0), (.088, .05), (.074, .058)], 'ano', S_(20, 12, 8), L=9); lathe(x, y, z, [(.072, .056), (.070, .15), (.052, .19), (.02, .205), (0, .207)], 'agy', S_(22, 14, 8), L=9)
    with G.at(*Q(4.62, 0, 2.985), ry=pi/2): lathe(0, 0, 0, [(.03, -.16), (.04, -.05), (.06, .04), (.105, .13), (.11, .135), (.095, .13), (0, .02)], 'gris', S_(20, 12, 8), L=9)
    T_([(4.0, .5, 2.88), (3.8, .5, 3.45)], .006, 'noir', 5)
    for a, b, s in ((-5.25, RAR-.6, 1.17), (RAR-.6, RAR+.6, .72), (RAR+.6, RAV-.6, 1.17), (RAV-.6, RAV+.6, .72), (RAV+.6, 5.25, 1.17)): B(a, b, -s, s, .34, .50, 'chassis', 0)
    # dedans : le plancher, les parois, les banquettes, le poste de conduite
    B(X0, 5.2, -1.17, 1.17, .92, .95, 'lino2', 0)
    for sg, V in ((1, GD+PG[:1]), (-1, GD+GG)): peau_(flanc(sg), np.linspace(X0, X1, F3(10, 6, 3)), [.95, 1.3, 1.9, 2.42, 2.60, 2.74], [(*q[:4], q[4]) for q in V], lambda h: 'ato', d=.06, sens=-sg)
    nappe([[Q(x, s, 2.74) for s in (-1.10, 1.10)] for x in (X0, X1)], 'ato', vers=(0, 0, -1), L=9)
    for x in np.arange(-4.7, 3.3, .86):
        for sg in S2: B(x-.20, x+.22, sg*.32, sg*1.14, 1.28, 1.40, 'asb', .03); B(x-.28, x-.19, sg*.32, sg*1.14, 1.36, 2.02, 'asb', .03)
    B(3.86, 4.30, -.98, -.46, 1.30, 1.42, 'skaib', .03); B(3.80, 3.90, -.98, -.46, 1.40, 2.0, 'skaib', .03); B(4.90, 5.36, -1.10, 1.05, .95, 1.33, 'bord', .03)
    c = (4.72, -.72, 1.56); ro = lambda a, r=.25: (c[0]+r*math.cos(a)*.90, c[1]+r*math.sin(a), c[2]+r*math.cos(a)*.42); T_([ro(a) for a in np.linspace(0, 2*pi, F3(25, 14, 9))], .014, 'noir', 7); [T_([ro(a), ro(a, .02)], .010, 'noir', 5) for a in (pi, pi/3, -pi/3)]; T_([c, (4.98, -.72, 1.25)], .03, 'noir', 7)
    [nappe(q, 'avi', double=True, L=9) for q in VERRE]

# Le camion-benne vert de la Propreté de Paris, vers 1990. Lu par autos.py, dans l'espace de bus.py : +x vers l'avant ; Q(x, côté droit, hauteur)
#   la cabine avancée, la benne nervurée, la trémie ouverte à l'arrière avec son lève-bac et ses marchepieds
BW = 1.22; _bh, _bw = [.62, .8, 1.9, 2.7, 2.86, 2.96, 3.04, 3.09, 3.12], [.03, 0, 0, .05, .075, .12, .20, .36, 1.0]
cw = lambda h: float(np.interp(h, _bh, _bw)); CX0, CX1 = 2.34, 4.28
bflanc = lambda sg: lambda u, h, d=0: Q(u, sg*(BW-cw(h)-d), h)
def bface(v, h, d=0): n = 4.6; nez = 4.66-.16*max(0, h-1.78)/1.2-(cw(h)*.55 if h > 2.7 else 0)-d; return Q(CX1+(nez-CX1)*max(0, 1-abs(v)**n)**(1/n), v*(BW-cw(h)-d), h)
def plat(P, m, vers):   # une face plane, tournée du bon côté
    P = np.array(P, float); n = sum(np.cross(P[i]-P[0], P[i+1]-P[0]) for i in range(1, len(P)-1)); P = P if n @ np.array(vers) > 0 else P[::-1]; G.add([tuple(q) for q in P], [np.arange(len(P))[None]], m, L=9)
def benne_corps():
    global VERRE
    VERRE = []; col = lambda h: 'car'; H = [.62, .8, 1.2, 1.7, 1.9, 2.3, 2.7, 2.78, 2.86, 2.92, 2.96, 3.0, 3.04, 3.07, 3.09, 3.105, 3.12]; H = H if not LOIN else [.62, 1.7, 2.7, 2.86, 3.0, 3.09, 3.12]
    # ------- la cabine
    R_ = (.07, .07); VI = (3.14, 4.20, 1.84, 2.64, R_)
    for sg in (1, -1):
        f = bflanc(sg); peau_(f, np.linspace(CX0, CX1, F3(8, 5, 3)), H, [VI, (2.62, 3.78, .61, 1.12, None)], col, sens=sg); baie(f, VI, (.4, .4)); contour(f, 3.02, 4.27, 1.02 if 0 else 1.14, 2.76, (.06, .06)); T_([(3.10, sg*(BW+.02), 1.62), (3.26, sg*(BW+.02), 1.62)], .014, 'ano', 6)
        A = np.linspace(0, pi, F3(19, 11, 7)); C = [(3.20+.58*math.cos(a), .60+.55*math.sin(a)) for a in A]; nappe([[Q(x, sg*(BW+.03), h) for x, h in C], [Q(x, sg*.62, h) for x, h in C]], 'ano', double=True, L=9); tube([Q(x, sg*(BW+.012), h) for x, h in C], .035, 'ano', F3(8, 6, 4), L=9)
        B(3.86, 4.24, sg*.80, sg*(BW-.02), .44, .50, 'ano'); B(3.84, 4.22, sg*.80, sg*(BW-.02), .74, .80, 'ano')   # les deux marches
        T_([(4.40, sg*1.10, 2.70), (4.62, sg*1.30, 2.70), (4.62, sg*1.42, 2.62), (4.62, sg*1.42, 1.86), (4.40, sg*1.16, 1.80)], .014, 'ano', 7, 3)
        with G.at(*Q(4.62, sg*1.42, 2.28), rz=sg*.35): bx(-.035, .035, -.11, .11, -.24, .24, 'ano', .03 if not LOIN else 0, L=9); bx(-.040, -.034, -.09, .09, -.215, .215, 'ach', 0, L=9)
        LOIN or T_([(3.02, sg*(BW+.05), 1.30), (3.02, sg*(BW+.05), 2.45)], .013, 'ach', 6)
    PB = (-.93, .93, 1.80, 2.68, (.07, .10)); peau_(bface, VB, H, [PB], col, sens=-1); baie(bface, PB, (.14, .3)); peau_(lambda u, h, d=0: Q(CX0, u, h), [-1.2, 1.2], [.8, 1.9, 2.95], [], col, sens=1)
    U = np.linspace(-1, 1, F3(9, 5, 3)); nappe([[Q(x, .30*u, 3.12+.004*(1-u*u)) for u in U] for x in (CX0, 4.2)], 'car', vers=(0, 0, 1), L=9)
    O = [bface(v, h, -.004) for v, h in fin_(tour_(-.72, .72, 1.12, 1.56, (.05, .05)), (.1, 9))]; nappe([[bface(v, h, -.005) for v in np.linspace(-.71, .71, 11)] for h in (1.13, 1.55)], 'ano', vers=(1, 0, 0), L=9); tube(O+O[:2], .012, 'ano', F3(7, 5, 4), L=9); LOIN or [tube([bface(v, h, -.012) for v in np.linspace(-.68, .68, 7)], .010, 'agr', 5, L=9) for h in np.linspace(1.18, 1.50, 7)]
    prof = [(0, .42), (-.10, .44), (-.13, .52), (-.13, .82), (-.10, .92), (0, .95)]; nappe([[bface(v, h, d) for v in VB] for d, h in prof], 'ano', vers=(1, 0, 0), L=9)
    for s in S2:
        q = lambda v, h, d=0: bface(v, h, -.134-d); O = [q(s*v, h) for v, h in fin_(tour_(.52, .80, .60, .78, (.03, .03)), (.1, 9))]; G.add(O, [np.arange(len(O))[None]], 'aph', L=9); G.add(O[::-1], [np.arange(len(O))[None]], 'aph', L=9); tube(O+O[:2], .012, 'ach', 5, L=9); rond_(bface(s*.88, 1.22, -.002), 1, .05, 'aor')
        T_([(4.665, s*.50, 1.74), (4.64, s*.10, 2.02)], .009, 'ano', 5); T_([(4.67, s*.24, 1.83), (4.56, s*.03, 2.42)], .009, 'gomme', 5)
        x, y, z = Q(3.6, s*.62, 3.10); lathe(x, y, z, [(.085, 0), (.088, .04), (.074, .05)], 'ano', S_(20, 12, 8), L=9); lathe(x, y, z, [(.072, .048), (.070, .14), (.052, .175), (0, .19)], 'aor', S_(22, 14, 8), L=9)
    nappe([[bface(v, h, -.134) for v in np.linspace(-.25, .25, 5)] for h in (.62, .73)], 'apb', double=True, L=9); LOIN or ecrit('841 KRP 75', lambda u, w, e=0: bface(-u/1.2, .675+w, -.139), .054, 'ajt', .005)
    # dedans : le plancher, les sièges, le volant
    B(CX0+.04, 4.2, -1.16, 1.16, 1.20, 1.24, 'ata', 0); peau_(lambda u, h, d=0: Q(CX0+.05, u, h), [-1.15, 1.15], [1.24, 2.9], [], lambda h: 'ato', sens=-1); B(4.18, 4.46, -1.08, 1.08, 1.24, 1.76, 'ata', .04)
    for s0, s1 in ((-.98, -.44), (-.20, 1.0)): B(2.62, 3.22, s0, s1, 1.46, 1.62, 'asi', .04); B(2.48, 2.64, s0, s1, 1.60, 2.30, 'asi', .04)
    c = (3.82, -.71, 1.92); ro = lambda a, r=.24: (c[0]+r*math.cos(a)*.88, c[1]+r*math.sin(a), c[2]+r*math.cos(a)*.46); T_([ro(a) for a in np.linspace(0, 2*pi, F3(25, 14, 9))], .014, 'noir', 7); [T_([ro(a), ro(a, .02)], .010, 'noir', 5) for a in (pi, pi/3, -pi/3)]; T_([c, (4.24, -.71, 1.55)], .03, 'noir', 7)
    # ------- le châssis, le réservoir, l'échappement vertical, les garde-boue, les pare-cyclistes
    [B(-4.0, 4.3, s*.36, s*.46, .62, .84, 'chassis', 0) for s in S2]; [T_([(x, -1.0, .50), (x, 1.0, .50)], .06, 'chassis', 8) for x in (3.2, -2.05)]; T_([(1.0, 0, .66), (-2.05, 0, .52)], .05, 'chassis', 7)
    T_([(1.5, -.78, .72), (.5, -.78, .72)], .26, 'alu', 16); LOIN or [T_([(x, -.78+.265*math.cos(a), .72+.265*math.sin(a)) for a in np.linspace(0, 2*pi, 15)], .008, 'ano', 4) for x in (.7, 1.3)]; B(.6, 1.5, .52, 1.12, .52, .96, 'ano', .03); T_([(2.16, 1.0, .9), (2.16, 1.0, 3.25), (2.06, 1.0, 3.38)], .055, 'agr', 10, 2); LOIN or [T_([(2.16+.075*math.cos(a), 1.0+.075*math.sin(a), h) for h in (1.5, 2.7)], .006, 'ach', 4) for a in np.arange(8)*pi/4]
    for s in S2:
        A = np.linspace(.12, pi-.12, F3(17, 10, 7)); nappe([[Q(-2.05+.62*math.cos(a), s*t, .50+.62*math.sin(a)) for a in A] for t in (.70, 1.24)], 'ano', double=True, L=9); [T_([(-1.25, s*1.18, h), (.3, s*1.18, h)], .022, 'alu', 6) for h in (.50, .74)]; LOIN or [T_([(x, s*1.18, .46), (x, s*1.18, .98)], .016, 'alu', 6) for x in (-.9, -.05)]
    # ------- la benne : une caisse bombée, ses nervures, les bandes et le nom
    XA, XB = 1.96, -2.85; sec = [(1.10, .98), (1.215, 1.10), (1.235, 1.6), (1.235, 2.7), (1.21, 3.02), (1.10, 3.22), (.90, 3.31), (.45, 3.36), (0, 3.37)]; tours = [(s, h) for s, h in sec]+[(-s, h) for s, h in sec[::-1][1:]]
    nappe([[Q(x, s, h) for s, h in tours] for x in np.linspace(XA, XB, F3(7, 4, 2))], 'car', double=True, L=9); [plat([Q(x, s, h) for s, h in tours], 'car', (k, 0, 0)) for x, k in ((XA, 1), (XB, -1))]; B(XB, XA, -1.10, 1.10, .84, 1.0, 'ano', 0)
    for x in np.linspace(XA-.05, XB+.05, 7): tube([Q(x, s*1.018, h+(.018 if h > 3 else 0)) for s, h in tours], .035, 'car', F3(6, 4, 4), L=9)
    for s in S2:
        P = lambda u, h, d=0, s=s: Q(u, s*(1.237+d), h); [nappe([[P(x, h, .004) for x in (XB+.09, XA-.09)] for h in q], 'abn', double=True, L=9) for q in ((1.22, 1.30), (2.62, 2.70))]
        O = [P(*q, .052) for q in tour_(-1.82, .92, 1.44, 2.58, (.06, .06), 4)]; plat(O, 'car', Q(0, s, 0)); nappe([[P(*q, d) for q in tour_(-1.82, .92, 1.44, 2.58, (.06, .06), 4)] for d in (0, .052)], 'car', ferme=True, double=True, L=9)   # le panneau du nom
        if not LOIN:
            ecrit('PROPRETE', lambda u, w, e=0: P(-.45+s*u, 2.22+w, .058), .30, 'abn', .020); ecrit('DE PARIS', lambda u, w, e=0: P(-.45+s*u, 1.72+w, .058), .30, 'abn', .020); p = .30*1.02; ue = -p*4+p*7.12; T_([(-.45+s*(ue+.07), s*1.297, 2.43), (-.45+s*(ue+.16), s*1.297, 2.50)], .018, 'abn', 5)
    # ------- la trémie, à l'arrière : deux joues, le toit, le tablier, la pelle ; dedans, il fait noir
    J = [(-2.85, .92), (-2.85, 3.42), (-3.35, 3.46), (-3.95, 2.98), (-4.22, 2.30), (-4.30, 1.62), (-4.52, 1.30), (-4.52, 1.02), (-4.20, .78), (-3.30, .78)]
    for s in S2:
        for t, k in ((1.24, 1), (1.17, -1)): plat([Q(x, s*t, h) for x, h in J], 'car' if k > 0 else 'agr', Q(0, s*k, 0))
        tube([Q(x, s*1.205, h) for x, h in J+J[:1]], .038, 'car', F3(7, 5, 4), L=9)
        T_([(-3.05, s*1.30, 1.2), (-3.45, s*1.30, 3.05)], .055, 'ano', 9); T_([(-3.17, s*1.30, 1.75), (-3.45, s*1.30, 3.05)], .034, 'ach', 9)   # les vérins
        T_([(-4.34, s*1.30, 1.55), (-4.40, s*1.34, 1.62), (-4.30, s*1.34, 2.25), (-4.20, s*1.28, 2.30)], .018, 'ajn', 7, 3); B(-4.92, -4.52, s*.74, s*1.24, .50, .54, 'alu', .01); LOIN or [T_([(-4.90+.09*i, s*.76, .546), (-4.90+.09*i, s*1.22, .546)], .006, 'ano', 4) for i in range(5)]; T_([(-4.55, s*1.0, .52), (-4.35, s*1.0, .85)], .02, 'ano', 6)   # la poignée jaune, le marchepied
        for h, m in ((1.86, 'afr'), (2.02, 'aor')): B(-4.31-.0*h, -4.22, s*1.16, s*1.24, h-.06, h+.06, m, .01)
        for i in range(5): h = .84+.085*i; nappe([[Q(-4.535, s*t, z) for t in (.82, 1.23)] for z in (h, h+.085)], ('afr', 'abn')[i % 2], double=True, L=9)
    T0 = lambda L_, m, t=1.17: nappe([[Q(x, s, h) for s in (-t, t)] for x, h in L_], m, double=True, L=9); T0([(-2.86, 3.42), (-3.35, 3.46), (-3.95, 2.98), (-4.10, 2.62)], 'car'); T0([(-4.52, 1.30), (-4.52, 1.02), (-4.20, .78), (-3.30, .78)], 'car'); T0([(-4.50, 1.30), (-4.30, 1.02), (-3.90, .90), (-3.45, 1.02), (-3.20, 1.40), (-3.05, 2.0), (-3.0, 3.3)], 'agr')
    T0([(-3.62, 2.95), (-3.42, 2.10), (-3.60, 1.65), (-3.90, 1.52)], 'agr', 1.12); T_([(-4.52, -1.17, 1.30), (-4.52, 1.17, 1.30)], .035, 'alu', 7); LOIN or [T_([(-3.61, s, 2.9), (-3.41, s, 2.10), (-3.59, s, 1.66)], .018, 'ano', 5) for s in (-.7, 0, .7)]; T_([(-4.10, -1.17, 2.62), (-4.10, 1.17, 2.62)], .045, 'car', 7)
    LOIN or ecrit('VILLE DE PARIS', lambda u, w, e=0: Q(-3.95-(2.98-(2.80+w*.92))*.15/.36-.014, u, 2.80+w*.92), .135, 'abn', .011)
    # le lève-bac et le bac vert qu'il tient
    T_([(-4.62, -.62, 1.16), (-4.62, .62, 1.16)], .035, 'ano', 7); [T_([(-4.62, s, 1.16), (-4.50, s, .95), (-4.40, s, .90)], .028, 'ano', 6) for s in (-.5, .5)]
    q = lambda h, k: [(-4.70, -k), (-4.70, k), (-4.70-k*1.5, k), (-4.70-k*1.5, -k)]; N1 = [[Q(*p_, h) for p_ in q(h, k)+q(h, k)[:1]] for h, k in ((.10, .23), (.98, .29), (1.02, .31), (1.06, .31))]; nappe(N1, 'cbac', double=True, L=9); B(-5.20, -4.66, -.32, .32, 1.06, 1.10, 'cbac', .02); T_([(-4.68, -.27, 1.12), (-4.68, .27, 1.12)], .018, 'cbac', 6); [T_([(-5.05, s*.27, .10), (-5.05, s*.23, .10)], .10, 'ano', 12) for s in S2]
    [nappe(q, 'avi', double=True, L=9) for q in VERRE]

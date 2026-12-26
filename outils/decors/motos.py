# La moto de la gendarmerie des années 80 (bicylindre à plat, carénage bleu, sacoches, gyrophare) et la mobylette. Lu par autos.py, dans l'espace de bus.py : +x vers l'avant ; Q(x, côté droit, hauteur)
def fus(S, m, n=20, p=2.6, bouts=True):   # un fuselage : des tranches (x, demi-largeur, hauteur du milieu, demi-hauteur)
    n = F3(n, 12, 8); e = lambda a: (np.sign(math.cos(a))*abs(math.cos(a))**(2/p), np.sign(math.sin(a))*abs(math.sin(a))**(2/p)); A = [e(a) for a in np.arange(n)*2*pi/n]
    S = [(S[0][0], S[0][1]*.02, S[0][2], S[0][3]*.02), *S, (S[-1][0], S[-1][1]*.02, S[-1][2], S[-1][3]*.02)] if bouts else S
    nappe([[Q(x, w*c, h+k*s) for c, s in A] for x, w, h, k in S], m, ferme=True, double=True, L=9)
def galbe(P, n=9):   # des tranches adoucies entre quelques cotes
    P = np.array(sorted(P), float); X = np.linspace(P[0, 0], P[-1, 0], F3(n, 6, 4)); return [(x, *[float(np.interp(x, P[:, 0], P[:, k])) for k in (1, 2, 3)]) for x in X]
def garde(x, R, w, a0, a1, m, ep=.02):   # le garde-boue
    A = np.linspace(a0, a1, F3(15, 9, 5)); U = np.linspace(-1, 1, F3(7, 5, 3)); nappe([[Q(x+(R-.035*u*u)*math.cos(a), w*u, R0_+(R-.035*u*u)*math.sin(a)) for u in U] for a in A], m, double=True, L=9)
def roue_(x, R, r, fils):   # le pneu, la jante, les rayons, le tambour
    s = S_(32, 20, 12)
    with G.at(*Q(x, 0, R), rx=pi/2): lathe(0, 0, 0, [(R-r*1.55, -r*.7), (R-r*.8, -r), (R-r*.2, -r*.6), (R, 0), (R-r*.2, r*.6), (R-r*.8, r), (R-r*1.55, r*.7)], 'gomme', s, L=9, ferme=False); lathe(0, 0, 0, [(R-r*1.5, -r*.75), (R-r*2.1, -r*.5), (R-r*2.1, r*.5), (R-r*1.5, r*.75)], 'ach' if fils else 'alu', s, L=9, ferme=False); lathe(0, 0, 0, [(0, -r*1.3), (R*.14, -r*1.2), (R*.16, 0), (R*.14, r*1.2), (0, r*1.3)], 'alu', S_(16, 10, 6), L=9)
    c = R-r*2; N_ = 0 if LOIN else 24 if fils else 10
    for i in range(N_): a = i*2*pi/N_; b = a+(.35 if i % 2 else -.35)*(1 if fils else 0); T_([(x+.13*R*math.cos(b), (1 if i % 4 < 2 else -1)*r*.8 if fils else 0, R+.13*R*math.sin(b)), (x+c*math.cos(a), 0, R+c*math.sin(a))], .0022 if fils else .016, 'ach' if fils else 'alu', 3 if fils else 6)
def poignees(x, h, l, recul, haut, retro=True):   # le guidon, les poignées, les leviers, les rétroviseurs
    T_([(x-recul, -l, h+haut), (x-recul*.4, -l*.55, h+haut), (x, -l*.18, h), (x, l*.18, h), (x-recul*.4, l*.55, h+haut), (x-recul, l, h+haut)], .011, 'ach', 7, 3)
    for s in S2:
        T_([(x-recul, s*l, h+haut), (x-recul*.62, s*l*.70, h+haut)], .017, 'gomme', 8); LOIN or T_([(x-recul+.05, s*l*.98, h+haut-.005), (x-recul*.45+.03, s*l*.62, h+haut-.01)], .005, 'alu', 5)
        if retro: T_([(x-recul*.5, s*l*.62, h+haut), (x+.02, s*l*.86, h+haut+.15)], .005, 'ano', 5); boule(*Q(x+.02, s*l*.90, h+haut+.18), .05, 'ano', (.35, 1, .75), 12, 7); LOIN or boule(*Q(x+.012, s*l*.90, h+haut+.18), .043, 'ach', (.35, 1, .75), 12, 7)
def moto_corps():
    global R0_; R0_ = .33; AV, AR = .75, -.73; LOIN or T_([(-.70, -.10, .34), (.02, -.10, .40)], .035, 'alu', 8)   # le bras oscillant, l'arbre
    for x in (AV, AR): roue_(x, .33, .058, 0)
    for s in S2:
        T_([(AV, s*.095, .33), (.50, s*.095, .95)], .021, 'ach', 9); T_([(AV+.01, s*.095, .31), (.655, s*.095, .57)], .030, 'ano', 9); T_([(-.70, s*.13, .36), (-.52, s*.13, .74)], .024, 'ano', 8); LOIN or T_([(-.72+.008*i+.012*math.cos(i*1.6)*0, s*.13, .40+.022*i) for i in range(2)], .03, 'ach', 7)
        with G.at(*Q(AV, s*.068, .33), rx=pi/2): lathe(0, 0, 0, [(.075, -.003), (.14, -.003), (.14, .003), (.075, .003)], 'alu', S_(24, 14, 8), L=9)
        # le cylindre à plat, ses ailettes, son cache-culbuteurs ; le collecteur et le silencieux
        with G.at(*Q(.16, s*.13, .43), rx=s*pi/2):
            pr = [(.075, 0)]+[q for i in range(7) for q in ((.075, .012+i*.022), (.098, .014+i*.022), (.098, .020+i*.022), (.075, .022+i*.022))]+[(.085, .172), (.088, .205), (.066, .232), (0, .236)]; lathe(0, 0, 0, pr if not LOIN else [(.09, 0), (.09, .2), (0, .236)], 'alu', S_(18, 12, 8), L=9)
        T_([(.24, s*.24, .42), (.33, s*.23, .34), (.24, s*.19, .20), (-.20, s*.19, .20), (-.42, s*.22, .26)], .021, 'ach', 9, 4); T_([(-.40, s*.22, .255), (-.55, s*.225, .275), (-1.02, s*.23, .34)], .043, 'ach', 12)
        T_([(-.14, s*.12, .30), (-.14, s*.30, .30)], .014, 'gomme', 7); T_([(-.46, s*.14, .42), (-.46, s*.29, .42)], .012, 'gomme', 7); T_([(-.02, s*.10, .28), (-.10, s*.17, .02), (-.16, s*.17, .015)], .013, 'ano', 6)
        T_([(.46, s*.05, .90), (.36, s*.12, .50), (.28, s*.12, .26), (-.14, s*.12, .26), (-.24, s*.12, .62), (-.86, s*.12, .74)], .017, 'ano', 8, 4)
        # la sacoche rigide : bleue, le filet blanc, la serrure
        fus([(-.42, .001, .58, .16)][:0]+[(x, w, h, k) for x, w, h, k in ((-.44, .085, .58, .15), (-.47, .100, .58, .175), (-.90, .100, .59, .175), (-.96, .080, .60, .15))], 'car', 20, 5.) if 0 else None
        with G.at(0, -s*.315, 0): fus([(-.43, .080, .58, .150), (-.46, .098, .58, .175), (-.90, .098, .59, .175), (-.95, .078, .60, .150)], 'car', 24, 5.)
        T_([(-.455, s*.410, .60), (-.905, s*.410, .605)], .010, 'abn', 5); LOIN or ecrit('GENDARMERIE', lambda u, w, e=0: Q(-.68+s*u, s*.416, .665+w), .034, 'abn', .003)
    B(-.12, .34, -.125, .125, .27, .56, 'alu', .05); B(.02, .30, -.11, .11, .54, .66, 'agr', .03); LOIN or [T_([(.345, t, .32), (.345, t, .52)], .006, 'ano', 4) for t in (-.06, -.02, .02, .06)]
    garde(AV, .385, .072, .35, 2.75, 'car'); garde(AR, .39, .09, .75, 2.9, 'ano')
    # le réservoir, la selle, le dosseret
    fus(galbe([(-.12, .10, .80, .07), (-.02, .135, .82, .10), (.14, .165, .86, .135), (.32, .165, .88, .135), (.44, .12, .88, .10), (.50, .06, .87, .06)], 13), 'car', 24, 2.5); x, y, z = Q(.18, 0, .992); lathe(x, y, z, [(.035, -.01), (.035, .010), (0, .014)], 'ach', S_(18, 12, 8), L=9); [T_([(-.05, s*.128, .84), (.10, s*.166, .865), (.34, s*.166, .885), (.42, s*.135, .89)], .006, 'abn', 5, 3) for s in S2]
    fus(galbe([(-.86, .10, .84, .045), (-.80, .13, .85, .055), (-.50, .145, .835, .060), (-.42, .15, .82, .055), (-.20, .135, .805, .055), (-.10, .09, .81, .045)], 13), 'apn', 22, 3.)
    # le carénage : une coque ouverte derrière, le phare, la bulle
    wf = lambda h: float(np.interp(h, [.42, .60, .85, 1.02, 1.09, 1.13], [.27, .35, .385, .36, .30, .26])); xf = lambda h: float(np.interp(h, [.42, .60, .85, 1.02, 1.09, 1.13], [.66, .78, .90, .87, .79, .74])); cf = lambda v, h, d=0: Q(xf(h)-d-.40*abs(v)**2.6, v*(wf(h)-d), h)
    Vf = np.linspace(-1, 1, F3(25, 15, 9)); Hf = np.linspace(.60, 1.11, F3(12, 8, 5)); nappe([[cf(v, h) for v in Vf] for h in Hf], 'car', vers=(1, 0, 0), L=9); nappe([[cf(v, h, .014) for v in Vf] for h in Hf], 'apl', vers=(-1, 0, 0), L=9)
    for s in S2: V2 = np.linspace(.86, 1, 6); [nappe([[cf(s*v, h, d) for v in V2] for h in (.40, .5, .61)], m, double=True, L=9) for d, m in ((0, 'car'),)]
    bd = [cf(v, 1.11) for v in Vf]; tube(bd, .009, 'gomme', F3(6, 5, 4), L=9); [tube([cf(s, h) for h in np.linspace(.42, 1.11, 7)], .008, 'gomme', 5, L=9) for s in S2]; tube([cf(v, .60) for v in np.linspace(-.62, .62, 11)], .008, 'gomme', 5, L=9)
    LOIN or tube([cf(v, .74, -.002) for v in Vf], .009, 'abn', 5, L=9); rond_(cf(0, .90, .012), 1, .085, 'aph'); [rond_(cf(s*.60, .93, -.002), 1, .032, 'aor') for s in S2]; LOIN or [ecrit('GENDARMERIE', lambda u, w, e=0: cf(s*(.80-s*s*u*1.15*s*s if 0 else .80)-0+(-u*1.0), 1.05+w, -.004) if 0 else cf(-u*1.75, 1.04+w, -.004), .042, 'abn', .0035) for s in (1,)]
    nappe([[Q(xf(1.11)-.012-t*.20-.35*abs(v)**2.6, v*(.27-.05*t), 1.11+.29*t-.05*t*abs(v)**3) for v in np.linspace(-1, 1, F3(17, 11, 7))] for t in np.linspace(0, 1, F3(6, 4, 3))], 'avi', double=True, L=9); LOIN or tube([Q(xf(1.11)-.212-.35*abs(v)**2.6, v*.22, 1.40-.05*abs(v)**3) for v in np.linspace(-1, 1, 17)], .005, 'gomme', 5, L=9)
    B(.46, .56, -.17, .17, .98, 1.10, 'ano', .02); LOIN or [rond_(Q(.455, t, 1.05), -1, .045, 'apb', .008) for t in (-.06, .06)]; poignees(.44, 1.02, .37, .16, .05)
    # la radio blanche, le mât du gyrophare, la plaque, le feu
    fus([(-1.04, .13, .93, .075), (-1.02, .15, .93, .09), (-.86, .15, .93, .09), (-.84, .13, .93, .075)], 'abn', 22, 5.); T_([(-.98, -.12, .98), (-.98, -.12, 1.38)], .012, 'ach', 7); x, y, z = Q(-.98, -.12, 1.38); lathe(x, y, z, [(.044, 0), (.046, .02), (.04, .026)], 'ano', S_(16, 10, 7), L=9); lathe(x, y, z, [(.039, .024), (.038, .085), (.028, .11), (0, .118)], 'agy', S_(18, 12, 7), L=9); T_([(-.98, .12, .98), (-1.06, .12, 1.72)], .0035, 'ano', 4)
    B(-1.13, -1.08, -.075, .075, .76, .82, 'afr', .01); [B(-1.10, -1.06, s*.12, s*.17, .77, .82, 'aor', .008) for s in S2]; plat([Q(-1.115, a, b) for a, b in ((-.105, .56), (.105, .56), (.105, .73), (-.105, .73))], 'ajn', (-1, 0, 0)); T_([(-1.0, 0, .74), (-1.10, 0, .66)], .012, 'ano', 5)
    if not LOIN: ecrit('3920', lambda u, w, e=0: Q(-1.12, u, .685+w), .055, 'ajt', .005); ecrit('0417', lambda u, w, e=0: Q(-1.12, u, .605+w), .055, 'ajt', .005)
def mob_corps():
    global R0_; R0_ = .30; AV, AR = .56, -.54; [roue_(x, .30, .030, 1) for x in (AV, AR)]
    garde(AV, .325, .036, .25, 2.7, 'car'); garde(AR, .325, .042, .35, 2.95, 'car'); LOIN or [T_([(x, s*.045, .30), (x+.32*math.cos(a), s*.035, .30+.31*math.sin(a))], .004, 'ach', 4) for x, a in ((AV, .5), (AR, 2.6)) for s in S2]
    # la coque du cadre : le réservoir qui descend, le berceau, le tube de selle
    fus([(.40, .030, .80, .045), (.34, .055, .765, .075), (.22, .072, .67, .100), (.08, .078, .555, .110), (-.02, .070, .47, .095), (-.10, .050, .42, .06)], 'car', 20, 2.6); T_([(-.06, 0, .40), (-.27, 0, .80)], .022, 'car', 9); T_([(-.27, 0, .74), (-.27, 0, .86)], .014, 'ach', 7)
    for s in S2: T_([(-.10, s*.045, .36), (AR, s*.060, .30)], .014, 'car', 7); T_([(-.24, s*.045, .72), (-.50, s*.065, .66), (AR-.05, s*.065, .66)], .011, 'car', 6, 3); T_([(AR, s*.065, .30), (-.50, s*.065, .64)], .017, 'ach', 7); T_([(AV, s*.055, .30), (.45, s*.055, .60), (.42, s*.04, .74)], .016, 'car', 8, 3); LOIN or T_([(AV, s*.055, .34), (.485, s*.055, .52)], .021, 'ach', 8)
    T_([(.455, 0, .70), (.385, 0, .93)], .024, 'car', 10); LOIN or [T_([(.36-.26*t, s*(.052+.03*min(1, 2*t)), .775-.24*t) for t in (0, .3, .6, 1)], .005, 'abn', 4) for s in S2]; x, y, z = Q(.18, 0, .735); lathe(x, y, z, [(.022, -.01), (.022, .012), (0, .016)], 'ach', S_(14, 10, 6), L=9)
    # la selle, le guidon, le phare
    fus(galbe([(-.44, .05, .895, .025), (-.40, .105, .90, .035), (-.32, .115, .895, .035), (-.20, .065, .885, .030), (-.10, .035, .885, .022)], 11), 'skaib', 18, 2.4); LOIN or [T_([(-.34+.004*i*0, s*.06, .82+.012*i) for i in (0, 4)], .014, 'ach', 6) for s in S2]
    poignees(.39, .95, .30, .17, .07, False); T_([(.33, -.20, 1.02), (.36, -.29, 1.14)], .004, 'ano', 4); boule(*Q(.36, -.31, 1.17), .042, 'ach', (.35, 1, 1), 12, 7)
    x, y, z = Q(.44, 0, .84)
    with G.at(x, y, z, ry=pi/2): lathe(0, 0, 0, [(0, -.05), (.04, -.04), (.062, .0), (.068, .05)], 'car', S_(18, 12, 8), L=9)
    rond_(Q(.49, 0, .84), 1, .060, 'aph', .02)
    # le moteur : le cylindre et ses ailettes, le carter, la poulie, l'échappement, les pédales
    with G.at(*Q(.00, 0, .36), ry=1.15): lathe(0, 0, 0, [(.034, 0)]+[q for i in range(7) for q in ((.034, .014+i*.013), (.052, .015+i*.013), (.052, .019+i*.013), (.034, .020+i*.013))]+[(.04, .108), (0, .112)] if not LOIN else [(.045, 0), (.045, .11), (0, .112)], 'alu', S_(16, 10, 7), L=9)
    B(-.12, .02, -.055, .055, .26, .40, 'alu', .03)
    for s, R_, x_ in ((-1, .085, -.03), (-1, .10, -.16)):
        with G.at(*Q(x_, s*.075, .32), rx=s*pi/2): lathe(0, 0, 0, [(0, -.012), (R_, -.010), (R_*1.02, .004), (R_*.6, .014), (0, .02)], 'agr', S_(24, 14, 8), L=9)
    fus([(-.58, .010, .305, .045), (-.50, .012, .31, .055), (-.10, .012, .33, .055), (-.03, .010, .33, .04)], 'ach', 14, 3.) if 0 else T_([(-.54, .075, .345), (-.14, .075, .375)], .006, 'ano', 5); T_([(-.54, .075, .255), (-.14, .075, .265)], .006, 'ano', 5)
    T_([(.10, .03, .36), (.09, .075, .24), (-.05, .085, .20), (-.20, .085, .205)], .013, 'ach', 8, 3); T_([(-.20, .085, .205), (-.62, .095, .235)], .026, 'ach', 11)
    for s, a in ((1, .6), (-1, .6+pi)): c = (-.14+.15*math.cos(a), s*.115, .32+.15*math.sin(a)); T_([(-.14, s*.105, .32), c], .009, 'ach', 6); B(c[0]-.045, c[0]+.045, s*.12, s*.21, c[2]-.012, c[2]+.012, 'gomme', .006)
    T_([(-.14, -.12, .32), (-.14, .12, .32)], .011, 'ach', 6); [T_([(-.10, s*.05, .26), (-.17, s*.11, .012), (-.21, s*.11, .010)], .010, 'ano', 6) for s in S2]
    # le porte-bagages, les sacoches de cuir, le feu, le câble
    [T_([(-.42, s*.07, .72), (-.86, s*.075, .72), (-.86, 0, .72)], .007, 'ach', 6, 2) for s in S2]; LOIN or [T_([(x, -.07, .722), (x, .07, .722)], .005, 'ach', 4) for x in (-.50, -.60, -.70, -.80)]; [T_([(-.76, s*.07, .72), (AR, s*.065, .32)], .006, 'ach', 5) for s in S2]
    for s in S2: B(-.80, -.52, s*.075, s*.155, .44, .70, 'skaib', .018); B(-.805, -.515, s*.150, s*.165, .56, .705, 'skaib', .008); LOIN or [B(x-.012, x+.012, s*.163, s*.170, .50, .70, 'ano', .002) for x in (-.72, -.60)]
    boule(*Q(-.875, 0, .60), .030, 'afr', (.6, 1, 1.2), 12, 7); plat([Q(-.872, a, b) for a, b in ((-.05, .42), (.05, .42), (.05, .54), (-.05, .54))], 'ajn', (-1, 0, 0)); LOIN or T_([(.39, -.05, .96), (.47, -.08, .86), (.40, -.06, .66), (.10, -.07, .40)], .004, 'ano', 4, 4)

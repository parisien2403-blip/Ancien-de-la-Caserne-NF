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

# (10.602) le vélo de ville des années 80 : cadre fin, garde-boue, dynamo, porte-bagages, sonnette ; les roues et le pédalier sont à part (ils tournent)
VR, VAV, VAR, VPX, VPH = .325, .52, -.50, -.06, .275
def velo_corps():
    global R0_; R0_ = VR; AV, AR = VAV, VAR; se = (-.215, 0, .715); no = (.335, 0, .74); tb = (.375, 0, .60); pe = (VPX, 0, VPH)
    # le cadre : tube horizontal, diagonal, de selle, haubans et bases, fourche cintrée, raccords chromés
    T_([(-.200, 0, .665), (.345, 0, .705)], .0145, 'car', 10); T_([pe, tb], .0165, 'car', 10); T_([pe, se], .0150, 'car', 10); T_([(.325, 0, .775), (.385, 0, .575)], .0185, 'car', 12)
    for s in S2:
        T_([(-.205, s*.016, .675), (-.36, s*.036, .50), (AR, s*.056, VR)], .0080, 'car', 7, 3); T_([(VPX, s*.030, VPH), (-.20, s*.040, .285), (AR, s*.056, VR)], .0095, 'car', 7, 3)
        T_([(.385, s*.012, .575), (.392, s*.048, .55), (.425, s*.054, .44), (AV-.022, s*.052, VR+.05), (AV, s*.052, VR)], .0105, 'car', 8, 4); T_([(AV-.03, s*.052, VR+.07), (AV, s*.052, VR)], .0108, 'ach', 8)
        for x in (AV, AR):
            with G.at(*Q(x, s*.064, VR), rx=pi/2): lathe(0, 0, 0, [(0, -.010), (.013, -.008), (.013, .008), (0, .010)], 'ach', S_(10, 6, 5), L=9)
    LOIN or [T_([a, b], .0205, 'ach', 12) for a, b in (((-.190, 0, .6655), (-.212, 0, .664)), ((.335, 0, .744), (.329, 0, .762)), ((.380, 0, .592), (.386, 0, .574)))]
    with G.at(*Q(VPX, 0, VPH), rx=pi/2): lathe(0, 0, 0, [(.021, -.040), (.021, .040)], 'car', S_(16, 10, 6), L=9)
    # la selle à ressorts, sa tige, la sacoche à outils
    T_([(-.205, 0, .69), (-.216, 0, .735)], .0125, 'ach', 9); fus(galbe([(-.345, .030, .755, .020), (-.325, .082, .758, .030), (-.27, .088, .755, .032), (-.20, .055, .752, .026), (-.12, .026, .752, .022), (-.075, .018, .746, .016)], 12), 'skaib', 20, 2.4)
    if not LOIN:
        for s in S2: T_([(-.31, s*.055, .705), (-.27, s*.03, .715), (-.13, s*.016, .730)], .004, 'ach', 5, 3); T_([(-.312+.013*math.cos(i*.9), s*.055+.013*math.sin(i*.9), .702+.0014*i) for i in range(25)], .0028, 'ach', 4)
        B(-.405, -.345, -.055, .055, .695, .742, 'asb', .012); [B(-.408, -.342, s*.03-.006, s*.03+.006, .692, .745, 'ano', .002) for s in S2]
    # la potence, le guidon cintré, les poignées, les leviers, la sonnette
    T_([(.330, 0, .765), (.318, 0, .845), (.350, 0, .862)], .0125, 'ach', 9, 2); gx, gh = .352, .862
    T_([(gx-.205, -.265, gh+.060), (gx-.10, -.255, gh+.066), (gx-.015, -.185, gh+.062), (gx, -.07, gh+.012), (gx, 0, gh), (gx, .07, gh+.012), (gx-.015, .185, gh+.062), (gx-.10, .255, gh+.066), (gx-.205, .265, gh+.060)], .0108, 'ach', 9, 4)
    for s in S2:
        T_([(gx-.215, s*.266, gh+.060), (gx-.105, s*.256, gh+.066)], .0165, 'gomme', 10); LOIN or [T_([(gx-.198+i*.018, s*(.2645-i*.0016), gh+.0608+i*.001), (gx-.192+i*.018, s*(.264-i*.0016), gh+.0611+i*.001)], .0185, 'ano', 10) for i in range(5)]
        LOIN or T_([(gx-.055, s*.235, gh+.060), (gx-.095, s*.240, gh+.032), (gx-.185, s*.246, gh+.026)], .0048, 'ach', 6, 3); LOIN or B(gx-.066, gx-.044, s*.225-.012, s*.225+.012, gh+.046, gh+.076, 'ach', .004)
    with G.at(*Q(gx-.035, -.150, gh+.074)): lathe(0, 0, 0, [(.007, -.014), (.007, .004), (.026, .005), (.0255, .014), (.018, .023), (.007, .027), (0, .0275)], 'ach', S_(18, 10, 6), L=9)
    # les freins et leurs câbles
    if not LOIN:
        T_([(gx-.055, .235, gh+.055), (gx+.055, .16, gh+.055), (gx+.080, .05, gh-.04), (.408, .012, .70)], .0032, 'ano', 5, 5); T_([(gx-.055, -.235, gh+.055), (gx+.045, -.15, gh+.06), (gx+.050, -.05, gh-.06), (.28, -.020, .722), (-.12, -.018, .688), (-.262, -.010, .69)], .0032, 'ano', 5, 5)
        for x, h, d in ((.418, .672, 1), (-.268, .640, -1)):
            for s in S2: T_([(x, s*.004, h+.022), (x+d*.004, s*.040, h+.004), (x+d*.004, s*.036, h-.035)], .0060, 'ach', 6, 3); B(x-.022, x+.022, s*.022, s*.034, h-.046, h-.030, 'gomme', .003)
    # les garde-boue et leurs tringles
    garde(AV, VR+.022, .026, .25, 2.75, 'car'); garde(AR, VR+.022, .026, .45, 3.25, 'car')
    if not LOIN:
        for x, a in ((AV, .55), (AV, 2.55), (AR, 2.75)): [T_([(x, s*.058, VR), (x+(VR+.016)*math.cos(a), s*.022, VR+(VR+.016)*math.sin(a))], .0028, 'ach', 4) for s in S2]
    # le phare, la dynamo contre le pneu, le feu rouge, la plaque blanche, le catadioptre
    T_([(.395, 0, .70), (.450, 0, .715)], .005, 'ach', 6)
    with G.at(*Q(.455, 0, .735), ry=pi/2): lathe(0, 0, 0, [(0, -.045), (.022, -.040), (.036, -.012), (.039, .020), (.036, .024)], 'ach', S_(18, 12, 7), L=9)
    rond_(Q(.482, 0, .735), 1, .034, 'aph', .010)
    if not LOIN:
        with G.at(*Q(.472, -.052, .585), ry=-.35): lathe(0, 0, -.045, [(0, 0), (.016, .002), (.018, .012), (.018, .066), (.010, .074), (.010, .082), (.013, .083), (.013, .096), (0, .098)], 'ach', 14, L=9)
        T_([(.470, -.050, .54), (.43, -.03, .60), (.44, -.01, .70)], .0022, 'ano', 4, 3)
    B(-.818, -.796, -.022, .022, .475, .545, 'ano', .006); boule(*Q(-.822, 0, .520), .017, 'afr', (.6, 1, 1.25), 12, 7); plat([Q(-.838+(b-.42)*.3, a, b) for a, b in ((-.016, .420), (.016, .420), (.016, .474), (-.016, .474))], 'apb', (-1, 0, 0))
    # le porte-bagages et ses pattes, l'antivol en spirale enroulé sous la selle
    [T_([(-.285, s*.050, .672), (-.33, s*.058, .690), (-.72, s*.058, .690), (-.745, 0, .690)], .0055, 'ach', 6, 3) for s in S2]; LOIN or [T_([(x, -.058, .691), (x, .058, .691)], .004, 'ach', 5) for x in (-.40, -.50, -.60, -.69)]; [T_([(x, s*.058, .690), (AR-.004, s*.062, VR)], .0045, 'ach', 5) for s in S2 for x in (-.63,)]
    LOIN or T_([(-.215+.050*math.cos(i*.42)*.35, .030*math.cos(i*.42), .56+.0030*i+.052*math.sin(i*.42)*.9) for i in range(46)], .0045, 'abd', 5)
    # la chaîne (deux brins), le pignon, le carter ajouré ; la béquille
    for h0, h1 in ((VPH+.086, VR+.034), (VPH-.086, VR-.034)): T_([(VPX, .048, h0), (AR, .048, h1)], .0052, 'ano', 5)
    with G.at(*Q(AR, .046, VR), rx=pi/2): lathe(0, 0, 0, [(.012, -.008), (.036, -.003), (.036, .003), (.012, .008)], 'alu', S_(18, 10, 6), L=9)
    T_([(VPX+.045, .070, VPH+.108), (-.20, .070, VPH+.112), (AR+.03, .070, VR+.056), (AR-.04, .070, VR+.030)], .0085, 'car', 7, 4)
    T_([(-.115, -.030, .27), (-.150, -.105, .125), (-.175, -.150, .008)], .0085, 'ach', 7, 2)
def velo_roue():   # centrée sur l'axe
    with G.at(0, 0, -VR):
        roue_(0, VR, .0175, 1); s = S_(32, 20, 12)
        for e in S2:
            with G.at(*Q(0, 0, VR), rx=pi/2): lathe(0, 0, 0, [(VR-.020, e*.0165), (VR-.011, e*.0178)], 'ato', s, L=9, ferme=False)
        if not LOIN: B(.10, .118, -.004, .004, VR+.150, VR+.178, 'aor', .002)
def velo_pedalier():   # centré sur l'axe : le plateau, les manivelles, les pédales
    with G.at(*Q(0, .048, 0), rx=pi/2): lathe(0, 0, 0, [(.086, -.0025), (.090, 0), (.086, .0025), (.066, .0025), (.066, -.0025), (.086, -.0025)], 'ach', S_(36, 20, 12), L=9, ferme=False); lathe(0, 0, 0, [(0, -.012), (.020, -.010), (.020, .010), (0, .012)], 'ach', S_(14, 8, 6), L=9)
    for k in range(0 if LOIN else 5): a = k*2*pi/5; T_([(.012*math.cos(a), .048, .012*math.sin(a)), (.072*math.cos(a), .048, .072*math.sin(a))], .006, 'ach', 6)
    T_([(0, -.062, 0), (0, .062, 0)], .009, 'ach', 7)
    for s, d in ((1, 1), (-1, -1)): T_([(0, s*.064, 0), (d*.140, s*.078, 0)], .0090, 'ach', 7); x = d*.140; T_([(x, s*.078, 0), (x, s*.165, 0)], .006, 'ach', 6); [B(x+e*.030-.009, x+e*.030+.009, s*.092, s*.162, -.010, .010, 'gomme', .004) for e in S2]; LOIN or [B(x+e*.0402-.002, x+e*.0402+.002, s*.105, s*.150, -.006, .006, 'aor', .001) for e in S2]

# Le Corbier, les sports : la voile du parapente et ses suspentes, la sellette, le sportif casqué (articulé), la trottinette de descente, les skis, les bâtons, la gare du haut
#   python corbier_sports.py <dossier> [échantillons] [leger|compte]     Repère : l'avant vers +y, x à droite, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_pre.py').read().split('\nR0 = 7.5')[0])
for n, c in dict(vor='#e2331d', voj='#f2c224', vob='#2b69d2', voc='#f3f2ec', vos='#1b1c20', vol='#c9ccd0', anr='#1f4a9c', anf='#17336e', anc='#e8e6de', ang_='#d0342a', pan='#23262e', pag='#343843', gan='#1c1d20', gag='#4a4d54', cas='#f1f0ea', cab='#2456b4', mas='#20232a', mav='#d98a2e', peau_='#d9a883', bot='#2a2b2f', bos='#101113', boc='#c9352a', tve='#279a45', tvf='#1b6d31', tja='#eec320', tjf='#c79a10', alu_='#c2c7cc', aluf='#80868c', noi='#17181a', grp='#3a3d42', skr='#d3242c', skb='#f2f0ea', skj='#f0c020', fer='#a9afb5').items(): mat(n, c)
def loft(R, m, n=None, plis=0, ferme=True):   # des anneaux (x, y, z, rx, ry) : le tissu, avec ses plis
    n = n or F_(28, 12); a = np.arange(n)*2*pi/n; P = []
    for j, (x, y, z, rx, ry) in enumerate(R):
        k = 1+(0 if LOIN else plis)*(np.sin(a*3+j*1.7)*.6+np.sin(a*5-j*2.3)*.4); P.append(np.stack([x+rx*k*np.cos(a), y+ry*k*np.sin(a), np.full(n, z)], 1))
    nappe(np.array(P), m, ferme=True, vers='dehors', L=9)
    if ferme:
        for Q, s in ((P[0], 1), (P[-1], -1)): b = R[0][2] < R[-1][2]; f = np.arange(n); G.add([tuple(q) for q in Q], [np.array([f[::-1] if (s > 0) == b else f])], m, L=9)
def adoucir(R, k):   # on ajoute des anneaux entre les anneaux
    if LOIN: return R
    R = np.array(R, float); t = np.linspace(0, len(R)-1, (len(R)-1)*k+1); from_ = np.arange(len(R)); m = np.gradient(R, axis=0); i = np.minimum(t.astype(int), len(R)-2); u = (t-i)[:, None]; return [tuple(q) for q in (2*u**3-3*u**2+1)*R[i]+(u**3-2*u**2+u)*m[i]+(-2*u**3+3*u**2)*R[i+1]+(u**3-u**2)*m[i+1]]
# ------------------------------------------------------------------ le parapente
RV, ZV, AV, NC = 4.9, 6.3, 1.16, 41
def corde(a): return .55+1.95*math.sqrt(max(0, 1-(a/(AV*1.03))**2))
def aile_(a, s, haut, bombe=0):   # un point de la voile : a l'angle d'envergure, s la position sur la corde (0 devant), dessus ou dessous
    c = corde(a); e = .165*c*(2.969*math.sqrt(s)-1.26*s-3.516*s*s+2.843*s**3-1.015*s**4)*1.0; h = (e*(1+bombe)+bombe*.05*min(1, s*8)*(1-s)) if haut else -(e*.32+bombe*.035*min(1, s*8)*(1-s)); r = RV+h+.035*c*math.sin(pi*min(1, s*1.1)); y = .62*c-s*c-.22*(abs(a)/AV)**2
    return (r*math.sin(a), y, ZV-RV+r*math.cos(a))
def voile():
    G.objet(N('voile')); C = ['vor', 'voj', 'vob', 'voc']; nc = 13 if LOIN else NC; sub = 1 if LOIN else 4
    S = [0, .012, .035, .075, .13, .21, .32, .45, .60, .76, .90, 1.] if not LOIN else [0, .05, .2, .5, 1.]; Sb = [0, .02, .055, .085, .16, .30, .50, .72, .90, 1.] if not LOIN else [0, .06, .4, 1.]
    for i in range(nc):
        a0, a1 = -AV+2*AV*i/nc, -AV+2*AV*(i+1)/nc; A = np.linspace(a0, a1, sub+1); B = [math.sin(pi*k/sub)*.13 if sub > 1 else 0 for k in range(sub+1)]; g = min(12, int((i+.5)/nc*13)); m = C[g % 4]; mi = (a0+a1)/2; U = np.array([math.sin(mi), 0, math.cos(mi)])
        nappe([[aile_(a, s, 1, b) for a, b in zip(A, B)] for s in S], m, vers=tuple(U), L=9)
        O = (.02, .085); nappe([[aile_(a, s, 0, b) for a, b in zip(A, B)] for s in Sb if s <= O[0]], m, vers=tuple(-U), L=9) if not LOIN else None
        nappe([[aile_(a, s, 0, b*.2-(.35 if q else 0)) if not q else tuple(np.array(aile_(a, s, 0, 0))+U*.03) for a, b in zip(A, B)] for s, q in ((O[0], 1), (O[1], 1))], 'vos', vers=tuple(-U), L=9)   # la bouche du caisson, sombre
        nappe([[aile_(a, s, 0, b) for a, b in zip(A, B)] for s in Sb if s >= O[1]-.03*LOIN], m, vers=tuple(-U), L=9)
    for a in (-AV, AV):   # les bouts d'aile, cousus
        Q = [aile_(a, s, 1) for s in S]+[aile_(a, s, 0) for s in Sb[::-1]]; f = np.arange(len(Q)); G.add(Q, [np.array([f]), np.array([f[::-1]])], 'vor', L=9)
    if not LOIN:   # le galon du bord d'attaque et du bord de fuite
        for s, r in ((.004, .011), (1., .008)): tube([aile_(a, s, 1) for a in np.linspace(-AV, AV, 80)], r, 'voc', 5, L=9)
    G.objet(N('suspentes')); r = .0045 if not LOIN else .009   # les suspentes : elles partent des élévateurs et se divisent deux fois
    for s in SG_:
        E = np.array([s*.27, .10, .34])
        for k, sc in enumerate((.10, .34, .62)):   # les rangs A, B, C
            e = E+np.array([0, .035-.035*k, 0]); H = [.10, .30, .50, .70, .90, 1.07]
            for j in range(3):
                q = [np.array(aile_(s*h, sc, 0)) for h in H[2*j:2*j+2]]; n0 = e+((q[0]+q[1])/2-e)*.62; tube([tuple(e), tuple(n0)], r*1.3, 'vol', 3, L=9)
                for p, h in zip(q, H[2*j:2*j+2]):
                    n1 = n0+(p-n0)*.55; tube([tuple(n0), tuple(n1)], r, 'vol', 3, L=9); LOIN or [tube([tuple(n1), aile_(s*(h+d), sc, 0)], r*.8, 'vol', 3, L=9) for d in (-.05, .05)]
        f = np.array([s*.33, .16, .16]); n0 = f+(np.array(aile_(s*.62, 1, 0))-f)*.7; tube([tuple(f), tuple(n0)], r, 'voj', 3, L=9); [tube([tuple(n0), aile_(s*h, 1, 0)], r*.8, 'voj', 3, L=9) for h in np.linspace(.12, 1.08, 3 if LOIN else 9)]   # la commande de frein
        for k in range(3): poutre((s*.235, .02, -.36), tuple(E+np.array([0, .035-.035*k, 0])), .030, .024, .004, ('ang_', 'vob', 'voc')[k], (0, 1, 0)); LOIN or lathe(*(E+np.array([0, .035-.035*k, -.02])), [(.010, 0), (.012, .015), (.010, .03)], 'alu_', 8, L=9)
        LOIN or tube([(s*.235, .02, -.40), (s*.250, .02, -.36), (s*.235, .02, -.32), (s*.220, .02, -.36), (s*.235, .02, -.40)], .006, 'alu_', 6, L=9)
    G.objet(N('poignee')); tube([(0, -.05, 0), (0, -.045, .03), (0, 0, .075), (0, .045, .03), (0, .05, 0), (0, .03, -.025), (0, -.03, -.025), (0, -.05, 0)], .012, 'ang_', F_(9, 5), L=9); LOIN or tube([(0, 0, .075), (0, 0, .13)], .006, 'voj', 5, L=9)
SG_ = (1, -1)
def sellette():   # origine : le bassin du pilote
    G.objet(N('sellette')); lz(-.21, .21, -.20, .30, -.20, -.10, 'vos', .045, L=9); loft(adoucir([(0, -.24, -.20, .17, .10), (0, -.27, 0, .21, .14), (0, -.26, .25, .20, .13), (0, -.22, .46, .14, .08)], 4), 'vob'); lz(-.13, .13, -.425, -.395, .02, .20, 'voj', .02, L=9)
    for s in SG_:
        lz(*sorted((s*.19, s*.235)), -.16, .28, -.18, .02, 'vob', .018, L=9); tube([(s*.21, .24, -.10), (s*.235, .16, .15), (s*.235, .02, .36)], .016, 'vos', F_(8, 4), L=9); tube([(s*.21, -.18, -.05), (s*.235, .0, .33)], .014, 'vos', F_(8, 4), L=9); tube([(s*.10, .13, .10), (s*.13, .155, .30), (s*.13, .08, .46), (s*.11, -.12, .48)], .017, 'vos', F_(8, 4), L=9)
    lz(-.13, .13, .135, .155, .22, .25, 'vos', .006, L=9); lz(-.03, .03, .150, .165, .21, .26, 'alu_', .006, L=9)
# ------------------------------------------------------------------ le sportif, pièce par pièce (chaque pièce part de son articulation)
def sportif():
    G.objet(N('s_tronc'))   # origine : le bassin ; les yeux à .70
    loft(adoucir([(0, 0, -.10, .145, .11), (0, 0, -.02, .165, .125), (0, 0, .09, .155, .115), (0, .005, .20, .168, .122), (0, .01, .33, .190, .132), (0, .0, .43, .185, .120), (0, -.005, .50, .125, .090), (0, 0, .545, .070, .065)], 4), 'anr', F_(36, 14), .022)
    loft(adoucir([(0, .010, .30, .1905, .1345), (0, .008, .355, .1935, .1355), (0, .0, .43, .1885, .1235), (0, -.004, .485, .142, .098)], 3), 'ang_', F_(36, 14), .012, False); LOIN or loft([(0, .010, .278, .1885, .1335), (0, .010, .300, .1925, .1360)], 'anc', 36, 0, False)
    loft(adoucir([(0, 0, .50, .088, .078), (0, .002, .55, .080, .074), (0, .004, .585, .078, .072)], 3), 'anf', F_(24, 10)); loft([(0, 0, -.115, .150, .114), (0, 0, -.06, .163, .122)], 'pan', F_(30, 12), 0, False)
    if not LOIN: tube([(0, .1335-.0*k, z) for k, z in enumerate((-.06, .05))]+[(0, .126, .12), (0, .137, .30), (0, .128, .42), (0, .086, .52)], .006, 'alu_', 5, L=9); [lz(*sorted((s*.06, s*.13)), .115, .128, .04, .055, 'anf', .003, L=9) for s in SG_]
    # la tête : le cou, le menton, le casque, le masque de ski
    boule(0, .012, .655, .098, 'peau_', (.86, 1.0, 1.12), F_(22, 10), F_(16, 7)); boule(0, .108, .640, .016, 'peau_', (.9, 1.1, 1.2), F_(10, 5), F_(7, 4)); LOIN or [boule(0, .098, z, .012, 'peau_', (2.2, .5, .5), 10, 5) for z in (.600, .588)]
    n = F_(30, 12); P = [[(.128*math.cos(t)*math.cos(u), -.004+.140*math.cos(t)*math.sin(u), .690+.126*math.sin(t)) for u in np.arange(n)*2*pi/n] for t in np.linspace(-.12, pi/2-.001, F_(14, 6))]; nappe(np.array(P), 'cas', ferme=True, vers='dehors', L=9)
    Q = [(u, -.55 if math.sin(u) < .35 else 0) for u in np.linspace(pi*.90, pi*2.10, F_(22, 9))]; nappe([[((.126)*math.cos(t)*math.cos(u), -.004+.138*math.cos(t)*math.sin(u), .690+.126*math.sin(t)) for u, _ in Q] for t in np.linspace(-.72, -.10, F_(6, 3))], 'cas', double=True, L=9)
    for d in (-1, 1): nappe([[(d*.018+e*.013, -.004+.1415*math.cos(t), .690+.1275*math.sin(t)) for e in (-1, 1)] for t in np.linspace(.12, pi-.15, F_(18, 7))], 'cab', vers=(0, 0, 1), L=9)
    M_ = [[(.112*math.sin(u)*(1+.02*q), .020+(.110+.020*k)*math.cos(u*.92), z) for u in np.linspace(-1.25, 1.25, F_(18, 8))] for k, q, z in ((0, 1, .636), (1, 0, .640), (1.25, 0, .670), (1, 0, .706), (0, 1, .710))]; nappe(np.array(M_), 'mas', double=True, L=9)
    nappe(np.array([[(.098*math.sin(u), .025+.1345*math.cos(u*.90)+.003*(1 if q == 1 else 0), z) for u in np.linspace(-1.12, 1.12, F_(18, 8))] for q, z in ((0, .648), (1, .672), (0, .698))]), 'mav', vers=(0, 1, 0), L=9); tube([(.128*math.cos(u), -.004+.141*math.sin(u), .672) for u in np.linspace(pi*.88, pi*2.12, F_(24, 9))], .011, 'mas', F_(6, 4), L=9)
    G.objet(N('s_bras')); loft(adoucir([(0, 0, .045, .035, .035), (0, 0, .025, .070, .068), (0, 0, -.04, .073, .070), (0, 0, -.16, .061, .060), (0, 0, -.29, .054, .056), (0, 0, -.315, .040, .040)], 4), 'anr', F_(22, 9), .045); loft([(0, 0, -.115, .0670, .066), (0, 0, -.145, .0655, .064)], 'anc', F_(22, 9), 0, False)
    G.objet(N('s_avant')); loft(adoucir([(0, 0, .03, .038, .038), (0, 0, .0, .054, .055), (0, 0, -.10, .052, .053), (0, 0, -.205, .043, .043)], 4), 'anr', F_(22, 9), .05); loft(adoucir([(0, 0, -.165, .049, .049), (0, 0, -.20, .052, .052), (0, 0, -.232, .046, .042)], 3), 'gag', F_(20, 9))
    loft(adoucir([(0, 0, -.225, .040, .034), (0, .004, -.262, .047, .040), (0, .008, -.300, .046, .042), (0, .006, -.330, .030, .030)], 3), 'gan', F_(18, 8))   # le poing ganté : la paume, quatre doigts repliés, le pouce
    if not LOIN: [tube([(x, .030, -.268), (x, .054, -.288), (x, .050, -.318), (x, .022, -.326)], .0125, 'gan', 7, L=9) for x in (-.034, -.0115, .0115, .034)]; tube([(-.040, .010, -.245), (-.048, .036, -.262), (-.030, .058, -.278)], .0135, 'gan', 7, L=9)
    G.objet(N('s_cuisse')); loft(adoucir([(0, 0, .07, .055, .06), (0, 0, .03, .092, .095), (0, 0, -.08, .094, .096), (0, .004, -.24, .076, .080), (0, .006, -.38, .064, .069), (0, .004, -.44, .050, .052)], 4), 'pan', F_(24, 10), .035); LOIN or nappe([[(s*.0 + .0965*math.cos(u)*w_, .0985*math.sin(u)*w_, z) for u in (-.10, .10)] for z, w_ in ((-.04, 1.0), (-.12, .975), (-.24, .83), (-.36, .70)) for s in (1,)], 'ang_', vers=(1, 0, 0), L=9)
    G.objet(N('s_tibia')); loft(adoucir([(0, 0, .035, .045, .05), (0, .004, .0, .066, .072), (0, 0, -.12, .066, .071), (0, -.006, -.26, .060, .064), (0, -.006, -.345, .068, .072)], 4), 'pan', F_(24, 10), .05); loft([(0, .070, -.06, .040, .016), (0, .078, .0, .046, .014), (0, .066, .05, .034, .012)], 'pag', F_(12, 6))
    loft(adoucir([(0, -.004, -.31, .060, .068), (0, 0, -.38, .056, .072), (0, .02, -.43, .054, .098), (0, .040, -.462, .055, .135), (0, .046, -.485, .054, .142)], 3), 'bot', F_(24, 10)); loft([(0, .046, -.478, .058, .147), (0, .046, -.505, .058, .148)], 'bos', F_(24, 10)); loft([(0, -.003, -.318, .064, .072), (0, -.003, -.338, .064, .073)], 'boc', F_(22, 10), 0, False)
    LOIN or [tube([(-.030, .078+.022*k, -.372-.022*k), (0, .090+.022*k, -.368-.022*k), (.030, .078+.022*k, -.372-.022*k)], .005, 'boc', 5, L=9) for k in range(4)]
# ------------------------------------------------------------------ la trottinette de descente (le sol à zéro)
def trottinette():
    def lx_(x, y, z, prof, m, seg, ferme=False):
        with G.at(x, y, z, ry=pi/2): lathe(0, 0, 0, prof, m, seg, L=9, ferme=ferme)
    G.objet(N('trot_r')); R, r = .30, .125; a = np.linspace(-pi*.80, pi*.80, F_(15, 8)); lx_(0, 0, 0, [(R+r*math.cos(t), r*1.05*math.sin(t)) for t in a], 'tja', F_(40, 18))
    if not LOIN:   # les crampons du gros pneu, la jante, les rayons, le disque
        for i in range(30):
            with G.at(0, 0, 0, rx=i*2*pi/30): [lz(x0, x1, -.018+o, .018+o, R+r-.012-dz, R+r+.014-dz, 'tjf', .003, L=9) for x0, x1, o, dz in ((-.030, .030, 0, 0), (-.088, -.045, .022, .022), (.045, .088, .022, .022))]
    for s in S2: lx_(0, 0, 0, [(.215, s*.075), (.200, s*.080), (.185, s*.055), (.178, s*.020)], 'alu_', F_(36, 16)); [tube([(s*.045, .035*math.cos(t), .035*math.sin(t)), (s*.030, .19*math.cos(t+.2), .19*math.sin(t+.2))], .010, 'alu_', F_(6, 4), L=9) for t in np.arange(F_(9, 5))*2*pi/F_(9, 5)]
    lx_(-.07, 0, 0, [(.0, 0), (.038, .002), (.040, .02), (.034, .12), (.038, .14), (0, .142)], 'noi', F_(16, 8)); lx_(.085, 0, 0, [(.045, 0), (.095, 0), (.095, .004), (.045, .004)], 'fer', F_(28, 12))
    G.objet(N('trot_c'))   # le cadre : le plateau et son grip, les longerons, le bras arrière, le garde-boue
    lz(-.135, .135, -.36, .46, .245, .275, 'tve', .012, L=9); lz(-.12, .12, -.33, .43, .2751, .280, 'grp', .002, L=9); lz(-.14, -.125, -.34, .44, .24, .285, 'tvf', .005, L=9); lz(.125, .14, -.34, .44, .24, .285, 'tvf', .005, L=9)
    LOIN or [lz(-.10, .10, y-.008, y+.008, .280, .284, 'noi', .001, L=9) for y in np.arange(-.30, .42, .06)]
    for s in S2:
        tube([(s*.105, -.35, .26), (s*.125, -.46, .34), (s*.115, -.74, .43)], .022, 'tve', F_(9, 5), L=9); tube([(s*.10, .44, .26), (s*.075, .60, .44), (s*.035, .72, .86)], .024, 'tve', F_(9, 5), L=9); tube([(s*.10, .20, .235), (s*.10, .46, .25)], .018, 'tvf', F_(8, 5), L=9); LOIN or lz(*sorted((s*.10, s*.135)), -.77, -.71, .40, .46, 'fer', .008, L=9)
    tube([(0, .705, .98), (0, .755, .76)], .040, 'tvf', F_(12, 6), L=9); poutre((0, .50, .36), (0, .735, .80), .05, .05, .035, 'tve', (1, 0, 0)); n = F_(14, 6); nappe([[(x, -.74+.47*math.cos(t), .43+.47*math.sin(t)) for x in (-.09, .09)] for t in np.linspace(.35, 2.1, n)], 'tve', double=True, L=9)
    G.objet(N('trot_g'))   # l'avant qui tourne : la fourche, le garde-boue, la potence, le guidon ; origine : l'axe de direction (0, .72, 0)
    with G.at(0, -.72, 0):
        for s in S2: tube([(s*.095, 1.10, .43), (s*.095, .95, .62), (s*.090, .80, .82)], .026, 'fer', F_(9, 5), L=9); tube([(s*.095, 1.02, .53), (s*.090, .80, .82)], .034, 'tve', F_(9, 5), L=9); LOIN or [ly_(s*.095, 1.04-.022*k, .505+.028*k, .035, 'noi') for k in range(4)]
        lz(-.12, .12, .745, .835, .79, .85, 'tvf', .012, L=9); lz(-.10, .10, .675, .735, .97, 1.01, 'tvf', .01, L=9); tube([(0, .70, .96), (0, .66, 1.09)], .024, 'alu_', F_(10, 5), L=9); lz(-.045, .045, .62, .70, 1.07, 1.13, 'noi', .012, L=9)
        tube([(-.36, .60, 1.13), (-.20, .63, 1.115), (-.07, .655, 1.10), (.07, .655, 1.10), (.20, .63, 1.115), (.36, .60, 1.13)], .0165, 'alu_', F_(10, 6), L=9)
        for s in S2:
            tube([(s*.235, .622, 1.118), (s*.36, .60, 1.13)], .023, 'noi', F_(12, 6), L=9); LOIN or [tube([(s*(.245+.015*k), .6205-.00265*k, 1.1185+.0014*k), (s*(.250+.015*k), .6195-.00265*k, 1.1190+.0014*k)], .0255, 'grp', 10, L=9) for k in range(7)]
            tube([(s*.19, .645, 1.115), (s*.215, .69, 1.105), (s*.33, .69, 1.105)], .008, 'alu_', F_(7, 4), L=9); lz(*sorted((s*.175, s*.205)), .62, .66, 1.095, 1.135, 'noi', .006, L=9); LOIN or tube([(s*.19, .66, 1.12), (s*.14, .78, 1.16), (s*.05, .82, 1.02), (s*.07, .90, .72)], .006, 'noi', 5, L=9)
        lz(-.075, .075, .79, .81, .98, 1.10, 'voc', .01, L=9)
        with G.at(0, .811, 0, rz=pi): LOIN or lettres('7', 0, 0, 1.0, .075, .003, 'tvf', SB)
        nappe([[(x, 1.10+.47*math.cos(t), .43+.47*math.sin(t)) for x in (-.09, .09)] for t in np.linspace(.9, 2.6, n)], 'tve', double=True, L=9)
def ly_(x, y, z, r, m): lathe(x, y, z, [(r*.9, -.006), (r, 0), (r*.9, .006)], m, 12, L=9)
def skis():
    G.objet(N('ski')); Y = np.concatenate([np.linspace(-.78, .62, F_(9, 4)), np.linspace(.68, .98, F_(9, 4))]); w = lambda y: .034+.012*abs((y-.02)/.8)**2*(1 if y < .86 else max(0, 1-(y-.86)/.125)); zt = lambda y: .008+(max(0, y-.60)**2)*.95
    for m, x0, x1, e in (('skr', -1, 1, .012),): nappe([[(x*w(y), y, zt(y)+e) for x in (-1, 1)] for y in Y], m, vers=(0, 0, 1), L=9); nappe([[(x*w(y), y, zt(y)) for x in (-1, 1)] for y in Y], 'noi', vers=(0, 0, -1), L=9); [nappe([[(s*w(y), y, zt(y)+d) for y in Y] for d in (0, e)], 'fer', vers=(s, 0, 0), L=9) for s in S2]
    nappe([[(x*w(y)*.42, y, zt(y)+.0135) for x in (-1, 1)] for y in Y if y > .22], 'skb', vers=(0, 0, 1), L=9); nappe([[(x*w(y)*.98, y, zt(y)+.0132) for x in (-1, 1)] for y in np.linspace(-.74, -.55, 4)], 'skj', vers=(0, 0, 1), L=9)
    lz(-.030, .030, .13, .24, .02, .055, 'noi', .008, L=9); lz(-.034, .034, .11, .15, .045, .085, 'skj', .01, L=9); lz(-.030, .030, -.24, -.14, .02, .060, 'noi', .008, L=9); lz(-.030, .030, -.17, -.14, .05, .105, 'skj', .01, L=9)
    G.objet(N('baton')); tube([(0, 0, .06), (0, .0, -1.12)], (.0085, .006), 'cab', F_(8, 4), L=9); tube([(0, 0, .075), (0, .004, .03), (0, .004, -.02), (0, 0, -.06)], (.020, .0165, .0175, .015), 'noi', F_(10, 5), L=9); lathe(0, 0, .07, [(.022, 0), (.020, .014), (0, .018)], 'noi', F_(12, 6), L=9)
    tube([(0, 0, -1.10), (0, 0, -1.18)], (.006, .001), 'fer', 5, L=9); lathe(0, 0, -1.07, [(.010, 0), (.050, .004), (.052, .010), (.010, .012)], 'noi', F_(16, 7), L=9, ferme=False); LOIN or tube([(0, -.01, .07), (0, -.05, .01), (0, -.045, -.07), (0, -.01, -.03)], .005, 'noi', 5, L=9)
# ------------------------------------------------------------------ la gare du haut : la poulie de retour sur son portique, la passerelle, le panneau ; origine : le câble
def gareh():
    G.objet(N('gareh'))
    lz(-.42, .42, -1.9, 1.9, .30, .72, 'crg', .06, L=9); lz(-2.7, 2.7, -.17, .17, .34, .62, 'grt', .03, L=9); [lz(*sorted((s*2.55, s*2.75)), -.9, .9, .30, .55, 'grt', .02, L=9) for s in S2]
    loft(adoucir([(0, 0, .70, .80, 1.55), (0, 0, .95, .86, 1.65), (0, 0, 1.25, .70, 1.40), (0, 0, 1.42, .30, .80)], 4), 'crg', F_(40, 16)); LOIN or loft([(0, 0, .86, .862, 1.655), (0, 0, .96, .866, 1.660)], 'oran', 40, 0, False)
    lathe(0, 0, -.62, [(.34, 0), (.30, .10), (.20, .16), (.18, 1.0)], 'grf', F_(20, 9), L=9)
    for s in S2:   # la passerelle de caillebotis et son garde-corps
        y0, y1 = sorted((s*1.75, s*2.65)); lz(-2.6, 2.6, y0, y1, .80, .84, 'grt', .005, L=9); LOIN or [lz(x-.006, x+.006, y0, y1, .838, .85, 'grf', 0, L=9) for x in np.arange(-2.55, 2.6, .10)]
        for z, r in ((1.90, .022), (1.40, .014)): tube([(-2.6, s*2.62, z), (2.6, s*2.62, z)], r, 'jtel', F_(8, 4), L=9)
        [tube([(x, s*2.62, .82), (x, s*2.62, 1.9)], .020, 'jtel', F_(8, 4), L=9) for x in np.linspace(-2.55, 2.55, 7)]; [poutre((x, s*.15, .48), (x, s*2.6, .76), .10, .06, .10, 'grt', (1, 0, 0)) for x in (-1.6, 1.6)]
    lz(-1.7, 1.7, -.16, .16, -.86, -.66, 'grt', .02, L=9)
    for r in (0, pi):   # le grand panneau de la gare
        with G.at(0, 0, 0, rz=r): lz(-1.75, 1.75, -2.72, -2.66, 1.95, 2.85, 'bleup', .02, L=9); lz(-1.80, 1.80, -2.735, -2.65, 2.83, 2.89, 'blanc_', .01, L=9); lz(-1.80, 1.80, -2.735, -2.65, 1.91, 1.97, 'blanc_', .01, L=9); lettres('LE CORBIER', 0, -2.722, 2.42, .26, .012, 'blanc_', SB); lettres('LES SYBELLES', 0, -2.722, 2.10, .15, .010, 'jtel', SB); [tube([(x, -2.66, .84), (x, -2.66, 2.0)], .025, 'grt', 6, L=9) for x in (-1.3, 1.3)]
    for s in S2: tube([(s*1.9, 0, .6), (s*1.9, 0, 3.4)], .035, 'grt', F_(8, 5), L=9); lz(s*1.9-.16, s*1.9+.16, -.12, .12, 3.32, 3.52, 'nrm', .03, L=9); lz(s*1.9-.13, s*1.9+.13, -.135, -.115, 3.35, 3.49, 'lampe_', .004, L=9)
    tube([(0, 0, 1.40), (0, 0, 2.6)], .020, 'grt', F_(7, 4), L=9); LOIN or [(tube([(0, 0, 2.58), (.16*math.cos(t), .16*math.sin(t), 2.58)], .006, 'nrm', 5, L=9), boule(.17*math.cos(t), .17*math.sin(t), 2.58, .035, 'nrm', nu=8, nv=5)) for t in np.arange(3)*2*pi/3]
    G.objet(N('cabh'))   # la cabane du préposé, au pied : bardage, toit de bardeaux, fenêtre, pelle et piquets ; origine : le sol
    lz(-1.3, 1.3, -1.0, 1.0, -.6, .12, 'pierre', .02, L=.9); lames(-1.25, 1.25, -.95, -.88, .12, 2.15, 'madr', 1 if LOIN else 12, .008, 4)
    for r in (pi/2, -pi/2, pi):
        with G.at(0, 0, 0, rz=r): d = .95 if r == pi else 1.25; e = 1.25 if r == pi else .95; lames(-e, e, -d, -d+.07, .12, 2.15, 'madr', 1 if LOIN else 9, .008, 5)
    for s in S2: poutre((0, 0, 2.95), (s*1.75, 0, 2.05), 2.7, 2.7, .07, 'brf', (0, 1, 0)); G.add([(-1.25, s*.94, 2.15), (1.25, s*.94, 2.15), (0, s*.94, 2.88)], [np.array([[0, 1, 2], [2, 1, 0]])], 'madf', L=2)
    lz(-.95, -.15, -1.0, -.93, .15, 1.95, 'madf', .015, L=2); lz(.20, 1.0, -.99, -.93, .95, 1.70, 'blanc_', .01, L=9); lz(.25, .95, -1.0, -.98, 1.0, 1.65, 'vitf', 0, L=9); lz(.59, .61, -1.005, -.98, 1.0, 1.65, 'blanc_', 0, L=9); lathe(-.25, -1.02, 1.0, [(.02, 0), (.025, .04), (0, .05)], 'grt', 10, L=9)
    tube([(1.36, -.7, .1), (1.30, -.6, 1.45)], .018, 'madf', 7, L=9); lz(1.24, 1.48, -.76, -.72, .02, .36, 'grt', .01, L=9)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; voile(); sellette(); sportif(); trottinette(); skis(); gareh()
tout(False); tout(True)
_u = {q for o in G.objs.values() for p in o for q in p if isinstance(q, str)}; [MAT.pop(k) for k in list(MAT) if k not in _u and len(_u) > 9]
VU = [n for n in G.objs if n.startswith(('voile', 'suspentes', 'poignee', 'trot_r', 's_bras', 's_avant', 's_cuisse', 's_tibia', 'baton'))]
finition('sports', sols={n: (0. if n.startswith('cabh') else None) for n in G.objs}, vu=VU, r_l=.05, clair=.14)

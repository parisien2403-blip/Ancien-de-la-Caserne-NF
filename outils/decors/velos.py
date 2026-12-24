# Le vieux vélo de Montmartre et la Vespa, à leur taille : le cadre (teinté dans le jeu), les accessoires, les roues et le pédalier qui tournent
#   python velos.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c in dict(peint='#ffffff', chrome='#d4d8dc', chromef='#9aa0a6', noir='#191919', gomme='#232222', cuir='#7a4424', cuirc='#d8b888', cuirf='#4e2a16', osier='#b88a4c', osier2='#96692f', osier3='#d0a868', phare='#fff4d4', rouge='#b81420', lait='#e8e2d0', pain='#c98a44', pain2='#e8bd7c', feu='#3e7030', feu2='#5c9444', rose='#e0587e', jaune='#f0c030', blanc='#f8f4ea', violet='#8a5cc0', orange='#ee7a30', laiton='#cfa040', email='#1c3a78').items(): mat(n, c)
P = lambda x, y, zg: (x, -zg, y)   # (repère du jeu : x, hauteur, avant)
B = lambda x0, x1, zg0, zg1, y0, y1, m, b=.004: bx(x0, x1, -zg1, -zg0, y0, y1, m, b if not LOIN else 0, L=9)
T_ = lambda Q, r, m, s=8, k=0: (lisr([P(*q) for q in Q], r, m, F3(s, max(5, s-3), 4), F3(k, max(2, k//2), 2)) if k else tube([P(*q) for q in Q], r, m, F3(s, max(5, s-3), 4), L=9))
S_ = lambda *q: F3(*q)
def sections(L, m, n=None, bouts=True):   # une coque tendue sur des sections : (avant, bas, haut, demi-largeur, rondeur)
    n = n or S_(20, 14, 8); a = np.arange(n)*2*pi/n; f = lambda c, e: np.sign(c)*np.abs(c)**e; O = [[P(cx+w*f(np.cos(t), e), (b+h)/2+(h-b)/2*f(np.sin(t), e), z) for t in a] for z, b, h, w, e, cx in L]; nappe(O, m, ferme=True, vers='dehors', L=9)
def roue_velo():
    G.objet(N('velo_r')); R = .338
    with G.at(0, 0, 0, ry=pi/2):
        s = S_(44, 26, 14); lathe(0, 0, 0, [(R-.026, -.012), (R-.012, -.018), (R, -.010), (R+.003, 0), (R, .010), (R-.012, .018), (R-.026, .012), (R-.026, -.012)], 'gomme', s, L=9, ferme=False); LOIN or [lathe(0, 0, q*.0175, [(R-.018, -.001*q), (R-.013, .0015*q)], 'lait', s, L=9, ferme=False) for q in S2]
        lathe(0, 0, 0, [(R-.026, -.013), (R-.034, -.011), (R-.038, 0), (R-.034, .011), (R-.026, .013)], 'chrome', s, L=9, ferme=False); lathe(0, 0, -.045, [(.010, 0), (.010, .012), (.026, .014), (.026, .018), (.014, .024), (.014, .066), (.026, .072), (.026, .076), (.010, .078), (.010, .09)], 'chrome', S_(14, 9, 6), L=9)
        for i in range(S_(36, 24, 12)):
            a = i*2*pi/S_(36, 24, 12); q = 1 if i % 2 else -1; c = a+(.55 if i % 4 < 2 else -.55); tube([(.025*math.cos(c), .025*math.sin(c), q*.029), ((R-.034)*math.cos(a), (R-.034)*math.sin(a), 0)], .0016 if not LOIN else .003, 'chrome', 3, L=9)
def garde_boue(cy, cz, r, w, a0, a1, m, bord='chrome', n=None, creux=.35):   # l'arc du garde-boue, bombé
    n = n or S_(20, 12, 7); k = S_(7, 5, 4); A = np.linspace(a0, a1, n+1); pt = lambda a, u, d=0: P(u*w, cy+(r+d-creux*w*u*u)*math.sin(a), cz+(r+d-creux*w*u*u)*math.cos(a)); U = np.linspace(-1, 1, k)
    nappe([[pt(a, u) for u in U] for a in A], m, double=True, L=9); LOIN or [tube([pt(a, u) for a in A], .003, bord, 4, L=9) for u in S2]
def cadre():
    G.objet(N('velo_c')); H, BB, SE, D1, D2 = (.93, .435), (.36, .10), (.80, -.165), (.34, -.55), (.34, .55); r = .0155; q = lambda a: (0, *a)
    T_([(0, 1.0, .415), (0, .72, .475)], .019, 'peint', 10); T_([q((.88, .447)), q(SE)], r, 'peint', 10); T_([q((.76, .467)), q(BB)], r*1.12, 'peint', 10); T_([q(BB), (0, .89, -.19)], r, 'peint', 10); [boule(*P(0, *a), .023, 'peint', nu=9, nv=6) for a in ((.88, .447), (.76, .467), SE)]
    with G.at(*P(0, *BB), ry=pi/2): lathe(0, 0, -.034, [(.026, 0), (.026, .068)], 'peint', S_(14, 9, 6), L=9)
    for s in S2:
        T_([(s*.018, *BB), (s*.03, .345, -.08), (s*.052, .34, -.54)], [.012, .011, .008], 'peint', 8, 4); T_([(s*.014, .79, -.17), (s*.034, .74, -.21), (s*.052, .35, -.55)], [.008, .008, .007], 'peint', 8, 4)
        T_([(s*.012, .72, .475), (s*.044, .68, .484), (s*.050, .52, .50), (s*.050, .40, .52), (s*.050, .34, .55)], [.014, .013, .012, .009, .008], 'peint', 8, 5)
    boule(*P(0, .715, .476), .032, 'peint', (1.5, .8, .6), 10, 6); garde_boue(.34, -.55, .372, .030, .25, 3.0, 'peint'); garde_boue(.34, .55, .372, .030, .62, 2.75, 'peint')
    # le carter de chaîne
    Q = [(.36+.105*math.sin(t), .10+.105*math.cos(t)) for t in np.linspace(-pi/2, pi/2, S_(12, 8, 5))]+[(.34+.045*math.sin(t), -.55+.045*math.cos(t)) for t in np.linspace(pi/2, 3*pi/2, S_(8, 5, 4))]; nappe([[P(x, *a) for a in Q] for x in (.052, .066)], 'peint', ferme=True, vers='dehors', L=9); G.add([P(.066, *a) for a in Q], [np.arange(len(Q))[None]], 'peint', L=9, dehors=False)
    LOIN or T_([(.068, *a) for a in Q]+[(.068, *Q[0])], .003, 'laiton', 4)
def fleur(p, m, r=.028):
    c = np.array(p); LOIN and boule(*c, r*1.1, m, nu=5, nv=4)
    if LOIN: return
    d = R_.normal(0, .45, 3)+[0, -.2, 1.]; d /= np.linalg.norm(d); u = np.cross(d, [1, .2, 0]); u /= np.linalg.norm(u); v = np.cross(d, u); n = 7
    for i in range(n): a = i*2*pi/n; e = u*math.cos(a)+v*math.sin(a); f = np.cross(d, e); G.add([c, c+e*r*.6+f*r*.36+d*r*.18, c+e*r*1.15+d*r*.05, c+e*r*.6-f*r*.36+d*r*.18], [np.array([[0, 1, 2, 3]])], m, L=9)
    boule(*(c+d*r*.12), r*.32, 'jaune' if m != 'jaune' else 'orange', nu=6, nv=4)
def accessoires():
    G.objet(N('velo_a')); s8 = S_(12, 8, 5)
    # la selle de cuir, ses rivets, ses ressorts
    L = [(-.32, .955, .99, .075), (-.305, .95, 1.005, .100), (-.26, .955, 1.012, .105), (-.20, .965, 1.005, .078), (-.13, .97, 1.0, .042), (-.06, .965, .998, .027), (-.03, .955, .985, .016)]; sections([(z, b, h, w, .85, 0) for z, b, h, w in L], 'cuir', S_(16, 10, 6)); LOIN or [boule(*P(x, 1.008, z), .006, 'laiton', nu=6, nv=4) for x, z in ((-.07, -.285), (-.035, -.295), (0, -.30), (.035, -.295), (.07, -.285), (0, -.05))]
    T_([(0, .88, -.187), (0, .965, -.205)], .012, 'chrome', s8); [T_([(s*.022, .955, -.06), (s*.03, .93, -.12), (s*.04, .93, -.22), (s*.06, .90, -.28)], .005, 'chromef', 6, 4) for s in S2]
    for s in S2: LOIN or T_([(s*.062+.016*math.cos(t), .885+.008*t/pi*1.0, -.285+.016*math.sin(t)) for t in np.linspace(0, 8*pi, S_(66, 34, 8))], .0038, 'chrome', 5)
    # la potence, le guidon qui revient vers les mains, les poignées, les freins à tringle, la sonnette
    T_([(0, .99, .417), (0, 1.045, .405)], .012, 'chrome', s8); T_([(0, 1.045, .405), (0, 1.045, .47)], .013, 'chrome', s8)
    T_([(-.27, 1.03, .30), (-.265, 1.035, .37), (-.20, 1.05, .455), (-.08, 1.045, .475), (.08, 1.045, .475), (.20, 1.05, .455), (.265, 1.035, .37), (.27, 1.03, .30)], .0115, 'chrome', s8, 5)
    for s in S2:
        T_([(s*.2695, 1.032, .385), (s*.27, 1.03, .28)], .0165, 'cuirf', s8); T_([(s*.262, 1.03, .40), (s*.255, .995, .38), (s*.262, .99, .30)], .005, 'chrome', 6, 4); T_([(s*.21, 1.03, .45), (s*.10, 1.0, .50), (s*.02, .90, .50), (0, .74, .50)], .003, 'noir', 4, 5)
    boule(*P(.12, 1.075, .47), .026, 'chrome', (1, 1, .7), S_(14, 9, 6), S_(8, 6, 4)); LOIN or boule(*P(.12, 1.094, .47), .005, 'laiton', nu=6, nv=4)
    # le phare, le feu, la dynamo
    with G.at(*P(0, .80, .53), rx=pi/2): lathe(0, 0, 0, [(.004, -.045), (.028, -.035), (.040, -.008), (.043, .008), (.043, .016), (.037, .019), (.037, .013)], 'chrome', S_(18, 11, 7), L=9, ferme=False); lathe(0, 0, 0, [(.037, .014), (.02, .021), (0, .023)], 'phare', S_(18, 11, 7), L=9)
    boule(*P(0, .56, -.86), .024, 'rouge', (1, .6, 1.1), 9, 6); T_([(.055, .56, -.50), (.055, .63, -.51)], .014, 'chromef', 9)
    # le porte-bagages, la béquille, la pompe
    for s in S2: T_([(s*.055, .735, -.27), (s*.075, .74, -.36), (s*.075, .74, -.66), (0, .74, -.74)], .006, 'chrome', 6, 4); T_([(s*.075, .735, -.60), (s*.055, .35, -.555)], .005, 'chrome', 6)
    LOIN or [T_([(-.073, .74, z), (.073, .74, z)], .005, 'chrome', 5) for z in np.linspace(-.38, -.64, 5)]; T_([(-.02, .33, .02), (-.17, .012, -.05)], .008, 'chromef', 7); T_([(-.026, .50, .055), (-.026, .74, -.05)], .011, 'chrome', 8)
    # le panier d'osier, vraiment tressé ; le bouquet, la baguette
    w0, w1, d0, d1, y0, y1, z = .125, .165, .085, .115, .795, 1.0, .70; cor = lambda t, a, k=0: (np.sign(math.cos(a))*abs(math.cos(a))**.5*(w0+(w1-w0)*t+k), y0+(y1-y0)*t, z+np.sign(math.sin(a))*abs(math.sin(a))**.5*(d0+(d1-d0)*t+k)); n = S_(56, 36, 12); A = np.arange(n+1)*2*pi/n
    if LOIN: nappe([[P(*cor(t, a)) for a in A] for t in (0, 1)], 'osier', double=True, L=9)
    else:
        nappe([[P(*cor(t, a, -.006)) for a in A] for t in (0, 1)], 'osier2', double=True, L=9)
        for j in range(11): T_([(*cor((j+.5)/11, a, .0055*(1 if (i+j) % 2 else -1)),) for i, a in enumerate(A)], .0098, ('osier', 'osier3', 'osier')[j % 3], 5)
        [T_([cor(t, a, .002) for t in (0, 1)], .0055, 'osier2', 4) for a in A[:-1:2]]
    for q in ((0, 0) if LOIN else (0, 2.1)): T_([(*np.add(cor(1, a), (0, .006*math.sin(a*14+q), 0)),) for a in np.linspace(0, 2*pi, S_(110, 60, 12)+1)], .010, 'osier3', 6)
    G.add([P(*cor(0, a)) for a in A[:-1]], [np.arange(n)[None]], 'osier2', L=9); [T_([(s*.06, 1.0, z-d1), (s*.05, 1.035, .59), (s*.045, 1.045, .478)], .006, 'cuirf', 5, 3) for s in S2]
    boule(*P(0, .975, z), .11, 'feu', (1.2, .85, .5), 9, 5)
    for i in range(S_(120, 60, 0)): a, q = R_.uniform(0, 6.28), math.sqrt(R_.random())*.14; c = np.array(P(q*math.cos(a)*1.1, 1.0+R_.uniform(0, .09)*(1-q*4), z+q*math.sin(a)*.75)); d = np.array([math.cos(a)*q*6, -math.sin(a)*q*6, .7])+R_.normal(0, .3, 3); d /= np.linalg.norm(d); u = np.cross(d, [0, 0, 1.])+1e-6; u /= np.linalg.norm(u); G.add([c, c+d*.028+u*.013, c+d*.062, c+d*.028-u*.013], [np.array([[0, 1, 2, 3]])], 'feu' if i % 2 else 'feu2', L=9)
    for i in range(S_(26, 18, 9)): a, q = i*2.4, math.sqrt((i+.5)/S_(26, 18, 9))*.125; fleur(P(q*math.cos(a)*1.15, 1.10-q*.42+R_.uniform(-.01, .02), z+q*math.sin(a)*.78), ('rose', 'blanc', 'jaune', 'violet', 'orange', 'rose')[i % 6])
    T_([(.10, .86, .66), (.135, 1.05, .69), (.19, 1.26, .72)], [.026, .030, .018], 'pain', 9, 4); LOIN or [T_([(.128+.013*i, 1.02+.052*i, .712+.007*i), (.146+.013*i, 1.045+.052*i, .714+.007*i)], .008, 'pain2', 5) for i in range(4)]
def pedalier():   # le plateau, les manivelles, les pédales
    G.objet(N('velo_m')); s = S_(26, 16, 9)
    with G.at(0, 0, 0, ry=pi/2): lathe(0, 0, .040, [(.074, 0), (.086, 0), (.086, .006), (.074, .006), (.074, 0)], 'chromef', s, L=9, ferme=False); lathe(0, 0, -.055, [(.011, 0), (.011, .13)], 'chrome', 9, L=9)
    for i in range(5): a = i*2*pi/5; T_([(.043, 0, 0), (.043, .076*math.cos(a), .076*math.sin(a))], .007, 'chrome', 5)
    for q in S2: T_([(q*.075, 0, 0), (q*.082, q*.17, 0)], [.011, .008], 'chrome', 8); T_([(q*.078, q*.17, 0), (q*.17, q*.17, 0)], .006, 'chromef', 6); [B(min(q*.09, q*.165), max(q*.09, q*.165), z-.009, z+.009, q*.17-.011, q*.17+.011, 'gomme', .003) for z in (-.028, .028)]
def vespa():
    G.objet(N('vespa_c'))   # la coque d'acier : le corps, les deux capots, le tablier, le plancher, le garde-boue, la tête de fourche
    sections([(z, b, h, w, e, 0) for z, b, h, w, e in ((.02, .215, .30, .175, .5), (-.02, .215, .48, .135, .62), (-.06, .22, .62, .128, .72), (-.12, .24, .715, .130, .74), (-.24, .30, .745, .138, .72), (-.40, .40, .745, .138, .74), (-.55, .43, .735, .125, .80), (-.68, .42, .70, .095, .86), (-.77, .42, .63, .060, .9), (-.80, .45, .57, .02, 1))], 'peint', S_(28, 18, 9))
    for s in S2: sections([(z, c-h, c+h, w, .92, s*x) for z, c, h, w, x in ((-.10, .47, .01, .005, .125), (-.12, .47, .06, .035, .128), (-.18, .465, .105, .062, .130), (-.28, .455, .135, .080, .130), (-.40, .445, .145, .088, .128), (-.52, .435, .135, .084, .120), (-.63, .43, .105, .068, .108), (-.71, .43, .06, .04, .095), (-.735, .43, .01, .006, .09))], 'peint', S_(24, 15, 8))
    if not LOIN: [T_([(-.207-.012*math.sin(pi*i/5), .40+.022*i, -.32), (-.214-.012*math.sin(pi*i/5), .40+.022*i, -.41), (-.205-.012*math.sin(pi*i/5), .40+.022*i, -.50)], .004, 'noir', 4, 3) for i in range(6)]
    n = S_(17, 11, 7); U = np.linspace(-1, 1, n); pl = lambda y, u: ((.235 if y < .5 else .235-.10*((y-.5)/.5)**2)*u*(1-.35*max(0, .32-y)), y, .455-.13*(y-.24)-.085*abs(u)**2.4-(.10*max(0, .34-y)/.10 if y < .34 else 0)); Y = np.linspace(.225, .985, S_(18, 11, 6)); nappe([[P(*pl(y, u)) for u in U] for y in Y], 'peint', double=True, L=9)
    B(-.185, .185, -.06, .40, .205, .235, 'peint', .012); sections([(z, b, h, w, .8, 0) for z, b, h, w in ((.485, .52, .92, .02), (.47, .44, .97, .040), (.44, .40, .99, .046), (.40, .40, .99, .02))], 'peint', S_(14, 9, 6))
    T_([(0, .30, .545), (0, .62, .47), (0, 1.02, .40)], .026, 'peint', 12, 4); garde_boue(.21, .55, .262, .088, .05, 2.75, 'peint', 'chrome', creux=.55); sections([(z, 1.04-h, 1.05+h, w, .85, 0) for z, h, w in ((.335, .012, .03), (.36, .040, .070), (.42, .052, .085), (.49, .055, .080), (.53, .050, .065))], 'peint', S_(18, 12, 7))
    [T_([(s*.06, 1.055, .44), (s*.15, 1.065, .44), (s*.20, 1.065, .435)], [.034, .024, .021], 'peint', 12, 3) for s in S2]
    G.objet(N('vespa_a')); c = S_(18, 11, 7)
    with G.at(*P(0, 1.05, .525), rx=pi/2): lathe(0, 0, 0, [(.066, -.012), (.071, .010), (.066, .022), (.058, .020)], 'chrome', S_(26, 16, 9), L=9, ferme=False)
    for s in S2:
        T_([(s*.20, 1.065, .435), (s*.315, 1.065, .425)], .0205, 'gomme', 12); LOIN or [T_([(s*x, 1.065, .435-.09*(x-.20)), (s*(x+.004), 1.065, .435-.09*(x-.196))], .0225, 'noir', 10) for x in (.215, .235, .255, .275, .295)]; T_([(s*.185, 1.05, .475), (s*.24, 1.052, .495), (s*.315, 1.05, .485)], [.007, .006, .006], 'chrome', 6, 4); boule(*P(s*.318, 1.05, .485), .009, 'chrome', nu=7, nv=5)
    T_([(-.17, 1.07, .43), (-.20, 1.20, .41), (-.215, 1.245, .41)], .0055, 'chrome', 6, 4); boule(*P(-.225, 1.285, .41), .052, 'chrome', (1, .22, .78), c, S_(9, 7, 4)); boule(*P(0, 1.108, .40), .028, 'noir', (1, 1, .35), 12, 5)
    LOIN or (T_([pl(y, 1) for y in np.linspace(.24, .985, 16)]+[pl(.985, u) for u in np.linspace(1, -1, 12)]+[pl(y, -1) for y in np.linspace(.985, .24, 16)], .006, 'chrome', 6), [B(x-.010, x+.010, -.04, .37, .235, .243, 'gomme', .003) for x in (-.13, -.075, .075, .13)], T_([(-.025, .245, .30), (-.10, .285, .335)], .008, 'chromef', 6), B(-.045, .045, .478, .484, .80, .822, 'chrome', .002))
    # la selle : l'assise bombée, les coutures, le passepoil, la poignée ; dessous, le tapis de caoutchouc
    sections([(z, b, h, w, .62, 0) for z, b, h, w in ((.02, .775, .79, .04), (.005, .755, .815, .095), (-.06, .75, .835, .120), (-.20, .75, .828, .130), (-.34, .75, .835, .137), (-.50, .75, .848, .137), (-.60, .755, .845, .122), (-.625, .775, .815, .07))], 'cuirc', S_(26, 16, 9))
    if not LOIN: [T_([(.128*math.sin(a), .752+.082*max(0, math.cos(a))**.38, z) for a in np.linspace(-1.45, 1.45, 15)], .0042, 'cuirf', 5) for z in (-.09, -.17, -.25, -.33, -.41, -.49)]; T_([(s*w, .757, z) for s, L in ((1, 1), (-1, -1)) for z, w in ((.0, .095), (-.06, .121), (-.20, .131), (-.34, .138), (-.50, .138), (-.60, .122))[::L]]+[(.095, .757, .0)], .0055, 'cuirf', 5)
    # le porte-bagages, le feu, la plaque
    for s in S2: T_([(s*.10, .74, -.60), (s*.11, .80, -.66), (s*.11, .81, -.86), (0, .81, -.90)], .0075, 'chrome', 7, 4); T_([(s*.09, .62, -.755), (s*.10, .805, -.80)], .006, 'chrome', 6)
    LOIN or [T_([(-.108, .81, z), (.108, .81, z)], .006, 'chrome', 6) for z in np.linspace(-.69, -.85, 5)]; B(-.045, .045, -.835, -.785, .575, .635, 'chrome', .012); B(-.037, .037, -.848, -.83, .582, .628, 'rouge', .008); B(-.085, .085, -.842, -.832, .44, .545, 'noir', .004); B(-.078, .078, -.846, -.84, .447, .538, 'jaune', .003)
    # la fourche à un bras, l'amortisseur, le moteur, le pot, le kick
    T_([(.055, .40, .52), (.075, .30, .53), (.072, .21, .55)], [.020, .020, .016], 'chromef', 9, 3); T_([(.085, .37, .47), (.085, .24, .535)], .016, 'chrome', 8); boule(*P(.055, .21, .55), .055, 'chromef', (.5, 1, 1), 12, 7)
    boule(*P(.085, .24, -.40), .105, 'chromef', (.62, 1.35, .85), S_(16, 10, 6), S_(9, 7, 4)); LOIN or [B(.05, .155, -.47+.024*i, -.462+.024*i, .30, .37, 'chrome', .001) for i in range(7)]; T_([(.02, .20, -.30), (-.02, .145, -.40), (-.05, .15, -.52)], .015, 'noir', 8, 4); T_([(-.07, .155, -.47), (-.07, .155, -.72)], .048, 'noir', 14); T_([(-.07, .14, -.72), (-.07, .13, -.80)], .013, 'chrome', 8); T_([(.15, .25, -.33), (.175, .36, -.27), (.20, .37, -.26)], .008, 'chrome', 7, 3)
def vespa_r():
    G.objet(N('vespa_r')); s = S_(36, 22, 12)
    with G.at(0, 0, 0, ry=pi/2):
        lathe(0, 0, 0, [(.128, -.040), (.150, -.047), (.190, -.045), (.212, -.034), (.220, -.012), (.220, .012), (.212, .034), (.190, .045), (.150, .047), (.128, .040)], 'gomme', s, L=9, ferme=False); LOIN or [lathe(0, 0, q*.0462, [(.158, -.001*q), (.186, .0005*q)], 'lait', s, L=9, ferme=False) for q in S2]
        for q in S2: lathe(0, 0, 0, [(.134, q*.041), (.126, q*.043), (.112, q*.026), (.070, q*.020), (.062, q*.038), (.030, q*.046), (0, q*.047)], 'chrome', S_(26, 16, 9), L=9); LOIN or [boule(.088*math.cos(a), .088*math.sin(a), q*.026, .011, 'chromef', nu=6, nv=4) for a in np.arange(5)*2*pi/5]
        LOIN or [G.add([(r*math.cos(a+d), r*math.sin(a+d), z) for r, d, z in ((.2215, 0, q*.004), (.2215, .05, q*.004), (.214, .11, q*.032), (.214, .06, q*.032))], [np.array([[0, 1, 2, 3]])], 'noir', L=9) for a in np.arange(S_(34, 20, 0))*2*pi/S_(34, 20, 1) for q in S2]
def bequille():
    c = S_(18, 11, 7); G.objet(N('vespa_b')); T_([(-.10, .20, -.12), (-.13, .02, -.16), (-.09, .012, -.18), (.09, .012, -.18), (.13, .02, -.16), (.10, .20, -.12)], .010, 'chromef', 8, 4); [T_([(s*.13, .03, -.16), (s*.128, .006, -.165)], .015, 'gomme', 8) for s in S2]
    G.objet(N('lum_vphare'))
    with G.at(*P(0, 1.05, .525), rx=pi/2): lathe(0, 0, 0, [(.060, .020), (.045, .030), (.02, .036), (0, .037)], 'phare', c, L=9)
def essai():   # (pour regarder : tout monté, de trois quarts et de profil)
    ob = G.objet; G.objet('essai' if not LOIN else 'essai_l'); c = G.cur; mm = sculpt.MAT if hasattr(sculpt, 'MAT') else None
    for i, (F, a) in enumerate(((0, -1.0), (0, pi/2), (1, -1.0), (1, pi/2))):
        with G.at(i*2.0, 0, 0, rz=a):
            G.objet = lambda n: None
            if F: vespa(); bequille(); [roue_a(z, y, vespa_r) for z, y in ((.55, .21), (-.45, .21))]
            else: cadre(); accessoires(); roue_a(.10, .36, pedalier); [roue_a(z, .34, roue_velo) for z in (.55, -.55)]
            del G.objet; G.cur = c
def roue_a(z, y, f):
    with G.at(*P(0, y, z)): f()
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(5); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'roue_velo,cadre,accessoires,pedalier,vespa,vespa_r,bequille').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition('velos', sols=dict(velo_r=None, velo_m=None, vespa_r=None, vespa_b=None, lum_vphare=None), vu=('lum_vphare',), r_l=.02, clair=.35)

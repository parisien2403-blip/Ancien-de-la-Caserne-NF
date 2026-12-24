# Le parvis de Notre-Dame : Charlemagne et ses leudes (le bronze modelé dans la glaise, le socle roman), l'étoile de bronze du point zéro ; deux finesses
#   python parvis.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
from glaise import Glaise, reduire
PI_ = dict(tex='taille', ech=1.6)
for n, c, k in (('p0', '#d6ccb7', PI_), ('p1', '#c8bda5', PI_), ('p2', '#e0d7c4', PI_), ('p3', '#a59c8b', PI_), ('joint', '#83796a', {}), ('vdg', '#6f9e88', {}), ('vdg2', '#557f6d', {}), ('vdg3', '#83ae97', {}), ('laiton', '#c08a5e', {}), ('laiton2', '#8f5f42', {}), ('granit', '#8d8d8c', PI_)): mat(n, c, **k)
N = lambda n: n+('_l' if LOIN else '')
F_ = lambda a, b: a if not LOIN and not MOB else b
E_ = 1.42   # la statue est plus grande que nature
CACHE = {}
def glaise(nom, boite, pas, nf, modele, m, lis=2, ang=60):   # modeler, tendre la peau, alléger ; la même forme sert aux deux finesses
    cle = nom
    if cle not in CACHE: g = Glaise(*boite, pas if not MOB else pas*1.35); modele(g); CACHE[cle] = g.peau(lis)
    V, F = CACHE[cle]; V, F = reduire(V, F, nf//(14 if LOIN else 3 if MOB else 1)); G.add(V, [F], m, L=99, ang=ang)
def cheval(g):
    E, M, C = g.ell, g.meche, g.cone
    E((0, 0, 1.20), (.335, .66, .37), .1); E((0, .60, 1.30), (.33, .37, .34), .12); E((0, -.52, 1.24), (.27, .33, .37), .12); E((0, -.36, 1.50), (.11, .30, .13), .10); E((0, .78, 1.30), (.22, .24, .26), .1)
    M([(0, -.52, 1.36), (0, -.82, 1.62), (0, -1.02, 1.90), (0, -1.14, 2.06)], [.30, .235, .175, .125], .10, n=6, plat=(0, .72)); M([(0, -.44, 1.60), (0, -.68, 1.90), (0, -.94, 2.12), (0, -1.12, 2.16)], [.07, .075, .07, .05], .08)
    C((0, -1.13, 2.03), (0, -1.45, 1.62), .125, .085, .05, plat=(0, .82)); E((0, -1.49, 1.55), (.076, .088, .085), .05); E((0, -1.44, 1.51), (.055, .06, .05), .03)
    for s in S2:
        E((s*.055, -1.17, 1.87), (.062, .13, .135), .04); C((s*.035, -1.20, 2.03), (s*.052, -1.41, 1.72), .030, .022, .03); E((s*.060, -1.545, 1.585), (.020, .026, .030), .012, True); M([(s*.02, -1.565, 1.525), (s*.075, -1.48, 1.55), (s*.082, -1.42, 1.60)], .008, .008, creuse=True)
        E((s*.105, -1.205, 1.945), (.028, .040, .032), .015); M([(s*.095, -1.17, 1.99), (s*.118, -1.21, 1.985), (s*.10, -1.25, 1.94)], .014, .012); C((s*.055, -1.06, 2.14), (s*.075, -1.05, 2.31), .040, .010, .02); C((s*.062, -1.085, 2.18), (s*.076, -1.075, 2.27), .018, .006, .008, True)
        E((s*.20, -.46, 1.16), (.13, .25, .35), .09); E((s*.21, .60, 1.12), (.145, .29, .33), .09); M([(s*.26, -.62, 1.36), (s*.30, -.44, 1.18), (s*.27, -.30, .98)], .035, .05); M([(s*.30, .36, 1.40), (s*.34, .56, 1.20), (s*.30, .66, .94)], .04, .06); M([(s*.14, -.76, 1.40), (s*.17, -.80, 1.20), (s*.11, -.72, 1.02)], [.05, .08, .05], .05)
        for q in range(4): M([(s*.325, .04+q*.085, 1.34), (s*.350, .05+q*.085, 1.16), (s*.27, .06+q*.085, .96)], .010, .02)
    def jambe(P, r): 
        for (a, b), (ra, rb) in zip(zip(P, P[1:]), zip(r, r[1:])): C(a, b, ra, rb, .035)
    av = [.125, .080, .052, .056]; ar = [.165, .088, .055, .058]
    J = [([(.17, -.47, 1.00), (.165, -.50, .56), (.165, -.49, .17), (.165, -.53, .11)], av), ([(-.17, -.50, 1.02), (-.17, -.90, .86), (-.17, -.80, .47), (-.17, -.74, .40)], av), ([(.19, .52, 1.00), (.175, .86, .58), (.17, .80, .18), (.17, .75, .11)], ar), ([(-.19, .46, 1.00), (-.175, .60, .56), (-.17, .40, .19), (-.17, .34, .12)], ar)]
    for i, (P, r) in enumerate(J):
        jambe(P, r); g.ell(P[1], (.072, .078, .085), .03); g.ell(P[2], (.060, .066, .062), .02); d = np.array(P[3])-np.array(P[2]); d /= np.linalg.norm(d); p = np.array(P[3]); C(p+d*.01, p+d*.085+np.array([0, -.015 if i != 1 else .0, 0]), .062, .082, .012)
        for a in np.arange(5)*.5-1.0: q = np.array(P[2])+np.array([.045*math.sin(a), .055*math.cos(a), 0]); M([q+[0, 0, .05], q+[.01*math.sin(a), .03, -.02], q+[.02*math.sin(a), .035, -.075]], [.018, .020, .006], .012)
    for q in range(9): a = (q-4)*.17; M([(.03*a, .93, 1.42), (.10*a, 1.10+.02*math.cos(q*2), 1.34), (.16*a, 1.22+.03*math.sin(q*3), 1.02), (.13*a, 1.17+.05*math.cos(q*1.7), .72), (.20*a, 1.22+.05*math.sin(q*2.3), .44+.03*(q % 3))], [.05, .062, .058, .045, .008], .018, n=6)
    for q in range(17):   # la crinière, mèche à mèche, des deux côtés
        t = q/16; p = np.array([(0, -.40-.76*t, 1.62+.60*t**.8)])[0]
        for s in S2: w = .05*math.sin(q*2.1+s); M([p, p+[s*.115, .02+w*.4, -.04], p+[s*.185, .05+w, -.20], p+[s*.19, .03-w, -.36+.05*math.sin(q*1.3)]], [.030, .040, .034, .006], .012)
    for q in range(3): M([(.03*(q-1), -1.10, 2.20), (.045*(q-1), -1.23, 2.13), (.05*(q-1), -1.29, 1.98+.02*q)], [.026, .030, .006], .012)
def corps_empereur(g):
    E, M, C = g.ell, g.meche, g.cone
    E((0, .02, 1.72), (.24, .20, .16), .06); E((0, .03, 1.94), (.205, .150, .24), .08); E((0, .02, 2.10), (.255, .150, .13), .07); C((0, .0, 2.18), (0, -.02, 2.34), .085, .075, .05)
    for s in S2:
        E((s*.25, .02, 2.13), (.105, .11, .105), .05); C((s*.13, -.02, 1.66), (s*.37, -.34, 1.50), .130, .092, .05); C((s*.37, -.34, 1.50), (s*.385, -.20, 1.07), .082, .055, .03); E((s*.375, -.38, 1.49), (.075, .070, .08), .03); C((s*.385, -.18, 1.02), (s*.40, -.40, .99), .052, .034, .03)
        for q in range(5): a = q/4; M([(s*(.06+.05*a), -.12-.02*q, 1.80), (s*(.20+.05*a), -.20+.06*q, 1.72-.02*q), (s*(.34+.06*a), -.30+.11*q, 1.50-.03*q), (s*(.38), -.26+.12*q, 1.36+.01*q)], [.020, .030, .030, .012], .025)   # les plis de la tunique
    C((-.27, .02, 2.13), (-.52, -.10, 2.04), .078, .066, .03); C((-.52, -.10, 2.04), (-.56, -.33, 2.30), .062, .043, .02); poing(g, (-.565, -.365, 2.34), -1, .054)
    C((.27, .02, 2.13), (.41, -.07, 1.86), .078, .064, .03); C((.41, -.07, 1.86), (.16, -.38, 1.80), .058, .042, .02); poing(g, (.13, -.41, 1.80), 1, .050)
    for k in range(18): a = k*2*pi/18; E((.17*math.cos(a), .02+.135*math.sin(a), 2.20+.012*math.sin(a)), (.052, .052, .042), .014)   # le col de fourrure
def poing(g, p, s, r=.050):   # la main fermée sur une hampe : la paume, quatre doigts, le pouce
    x, y, z = p; g.ell((x+s*r*.35, y+r*.35, z), (r*.72, r*.80, r*1.05), .012)
    for q in range(4): h = z+r*(.78-.52*q); g.meche([(x+s*r*.85, y-r*.05, h), (x+s*r*.45, y-r*.78, h-.004), (x-s*r*.55, y-r*.70, h-.008), (x-s*r*.62, y+r*.05, h-.006)], [r*.30, r*.31, r*.27, r*.18], .006)
    g.meche([(x+s*r*.4, y+r*.4, z+r*.6), (x-s*r*.4, y+r*.1, z+r*1.05), (x-s*r*.5, y-r*.6, z+r*.95)], [r*.36, r*.30, r*.22], .008)
def visage(g, barbe, casque=False):   # unités : la tête fait 2 de haut
    E, M = g.ell, g.meche
    E((0, 0, .12), (.62, .70, .82), .1); E((0, -.32, -.40), (.46, .42, .42), .16); E((0, .30, .25), (.60, .55, .62), .15); M([(0, -.66, .32), (0, -.82, .08), (0, -.92, -.10)], [.09, .11, .13], .05); E((0, -.64, .54), (.40, .14, .16), .12); [E((s*.10, -.82, -.13), (.08, .09, .06), .04) for s in S2]
    M([(-.18, -.72, -.42), (0, -.79, -.44), (.18, -.72, -.42)], [.03, .055, .03], .03)
    for s in S2:
        E((s*.26, -.64, .20), (.16, .12, .09), .06, True); E((s*.26, -.58, .19), (.105, .10, .075), .02); M([(s*.13, -.665, .235), (s*.26, -.70, .265), (s*.39, -.61, .20)], .028, .015); M([(s*.14, -.655, .125), (s*.26, -.672, .105), (s*.37, -.60, .145)], .018, .03); M([(s*.07, -.73, .34), (s*.26, -.75, .43), (s*.48, -.56, .33)], [.06, .08, .04], .05); E((s*.31, -.44, -.04), (.22, .24, .24), .20); E((s*.62, -.02, .06), (.08, .15, .20), .04)
        for q in range(2): M([(s*.04, -.84, -.24), (s*(.22+.05*q), -.78+.04*q, -.34-.05*q), (s*(.40+.05*q), -.58, -.56-.10*q), (s*(.44+.08*q), -.52, -.72-.10*q)], [.05, .075, .06, .015], .03)
        if barbe:
            for q in range(6): M([(s*(.04+.10*q), -.66+.06*q, -.56+.10*q), (s*(.08+.115*q), -.72+.07*q, -.86+.10*q), (s*(.03+.12*q), -.62+.06*q, -1.16+.13*q), (s*(.10+.09*q), -.56+.05*q, -1.46+.18*q)], [.10, .12, .10, .02], .035)
            for q in range(4): M([(s*(.03+.08*q), -.74+.04*q, -.62), (s*(.02+.11*q), -.80+.05*q, -.92), (s*(.07+.08*q), -.70+.04*q, -1.30+.06*q)], [.05, .065, .015], .02)
        if not casque:
            for q in range(9): a = .30+q*.31; M([(s*.40*math.sin(a), -.46*math.cos(a), .86), (s*.72*math.sin(a), -.74*math.cos(a), .46), (s*.80*math.sin(a+.08), -.70*math.cos(a+.08), .0) if q > 1 else (s*.62, -.52, .30), (s*.86*math.sin(a+.12), -.72*math.cos(a+.12), -.42) if q > 1 else (s*.70, -.40, .06), (s*.74*math.sin(a), -.60*math.cos(a), -.62-.06*(q % 3)) if q > 1 else (s*.72, -.32, -.12)], [.10, .12, .12, .11, .03], .035)
def tete(x, y, z, r, k, rz=0, rx=0):
    with G.at(x, y, z, rz, rx, 0, r): glaise(f'tete{k}', ((-1.1, -1.2, -1.7), (1.1, 1.0, 1.15)), .045, 5200, lambda g: visage(g, k != 2, k > 0), 'vdg', ang=70)
def drap(f, nu, nv, m='vdg2', ep=.022):   # une étoffe épaisse : f(u, v) dans [0,1]², deux faces et l'ourlet
    P = np.array([[f(u, v) for u in np.linspace(0, 1, nu)] for v in np.linspace(0, 1, nv)], float); du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); n = np.cross(du, dv); n /= np.linalg.norm(n, axis=2, keepdims=True)+1e-9; Q = P+n*ep; V = np.concatenate([P.reshape(-1, 3), Q.reshape(-1, 3)]); I = np.arange(nu*nv).reshape(nv, nu); q = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); F = [q[:, ::-1], q+nu*nv]
    b = np.concatenate([I[0], I[1:, -1], I[-1, -2::-1], I[-2:0:-1, 0]]); c = np.roll(b, -1); F.append(np.stack([b, c, c+nu*nv, b+nu*nv], 1)); G.add(V, [np.concatenate(F)], m, L=99, ang=55)
def ruban(P, w, m='vdg3', ep=.012, k=4):   # une sangle
    lisr(P, w, m, 6 if not LOIN else 3, k if not LOIN else 1)
def statue():
    G.objet(N('st_bronze'))
    with G.at(0, 0, .12, sc=E_):
        glaise('cheval', ((-.52, -1.72, -.02), (.52, 1.42, 2.42)), .0215, 17000, cheval, 'vdg'); glaise('emp', ((-.75, -.62, .88), (.62, .40, 2.46)), .0195, 9000, corps_empereur, 'vdg'); ecailles('emp', .02, 1.80, 2.13, 0, F_(9, 7), F_(32, 22), .262, saute=lambda a, z: math.sin(a) > .35 or z > 1.96 and abs(math.cos(a)) > .84); tete(0, -.055, 2.435, .140, 0)
        # le manteau : des épaules à la croupe, ses longs plis, sa bordure
        def manteau(u, v): t = (u-.5)*2; w = v**.85; pl = math.sin(t*15+1.2*v)*(.010+.040*v); a = t*(1.45+.10*w); R = .235+.27*w; return (R*math.sin(a)*(1+pl*.6), .10+.86*w*(1-.12*t*t)+.03*math.cos(a)+pl*math.cos(a)*.6, 2.205-.07*(1-v)*0-.66*w**1.05-(1-math.cos(a))*(.05+.52*w)+pl*.75*math.cos(a))
        drap(manteau, F_(64, 34) if not LOIN else 12, F_(26, 14) if not LOIN else 5)
        for e in (.0,): ruban([manteau(u, 1.0) for u in np.linspace(0, 1, 26 if not LOIN else 9)], .018, k=2)
        # le tapis de selle, brodé
        def tapis(u, v): t = (u-.5)*2; a = t*1.62; return ((.375+.02*abs(t))*math.sin(a), -.24+.56*v, 1.215+.40*math.cos(a)-(abs(t) > .6)*(abs(t)-.6)*.55)
        drap(tapis, F_(30, 18) if not LOIN else 7, 6 if not LOIN else 2, 'vdg2', .02)
        if not LOIN: [ruban([tapis(u, v) for u in np.linspace(0, 1, 18)], .013, k=2) for v in (.03, .97)]; [boule(*tapis(u, v), .017, 'vdg3', nu=7, nv=5) for v in (.12, .88) for u in np.linspace(.05, .95, 13)]
        # le harnais : la bride, les rênes, le poitrail à médaillons, la croupière
        for s in S2:
            ruban([(0, -1.085, 2.185), (s*.112, -1.12, 2.10), (s*.128, -1.27, 1.86), (s*.098, -1.43, 1.60)], .012); ruban([(0, -1.275, 2.04), (s*.105, -1.22, 2.01), (s*.115, -1.12, 2.04)], .011); ruban([(0, -1.475, 1.735), (s*.098, -1.41, 1.70), (s*.095, -1.33, 1.63), (0, -1.33, 1.60)], .011); ruban([(s*.098, -1.43, 1.60), (s*.20, -1.06, 1.60), (s*.215, -.72, 1.74), (.13+s*.04, -.42, 1.80)], .012)
            ruban([(0, -.880, 1.26), (s*.18, -.80, 1.30), (s*.325, -.52, 1.36), (s*.345, -.22, 1.42)], .021); ruban([(s*.30, .32, 1.45), (s*.345, .62, 1.30), (s*.24, .93, 1.20), (0, 1.00, 1.17)], .019)
            LOIN or [boule(*p, .034, 'vdg3', (1, 1, 1), 9, 6) for p in ((s*.10, -.855, 1.275), (s*.255, -.70, 1.33), (s*.335, -.44, 1.375), (s*.350, .55, 1.335), (s*.285, .84, 1.225))]; LOIN or boule(s*.10, -1.425, 1.60, .026, 'vdg3', nu=8, nv=6)
            lisr([(s*.37, -.22, 1.40), (s*.395, -.28, 1.12)], .010, 'vdg3', 5, 1); LOIN or tube([(s*.40+.0*a, -.29+.085*math.cos(a), 1.02+.085*math.sin(a)) for a in np.linspace(0, 2*pi, 13)], .012, 'vdg3', 5, L=9)   # l'étrier
        # la ceinture, l'épée Joyeuse au côté, la grande broche
        tube([(.222*math.cos(a), .02+.180*math.sin(a), 1.775) for a in np.linspace(0, 2*pi, 21 if not LOIN else 7)], .020, 'vdg3', 6 if not LOIN else 3, L=9); boule(0, -.17, 1.775, .036, 'vdg3', (1, .5, 1), 10, 6)
        lisr([(.29, -.10, 1.72), (.50, .28, 1.28), (.60, .50, 1.00)], [.030, .028, .012], 'vdg2', 6, 2); lisr([(.29, -.10, 1.72), (.235, -.20, 1.84)], .015, 'vdg3', 6, 1); lisr([(.22, -.06, 1.70), (.36, -.14, 1.74)], .015, 'vdg3', 6, 1); boule(.225, -.215, 1.86, .028, 'vdg3', nu=8, nv=6); boule(.0, -.155, 2.165, .034, 'vdg3', (1, .5, 1), 10, 6)
        # la couronne, ses fleurons ; le sceptre fleurdelisé
        lathe(0, -.040, 2.520, [(.100, 0), (.114, .004), (.114, .020), (.106, .026), (.107, .052), (.116, .058), (.116, .072), (.100, .074)], 'vdg3', 20 if not LOIN else 8, L=9)
        for q in range(8):
            a = q*pi/4; c, d = math.cos(a), math.sin(a); h = .060 if q % 2 else .098; f = lambda e, z, t=0: ((.108+e)*c-t*d, -.040+(.108+e)*d+t*c, 2.588+z); lisr([f(0, 0), f(.004, h*.45), f(.010, h)], [.010, .019, .003], 'vdg3', 7 if not LOIN else 4, 4 if not LOIN else 1); LOIN or boule(*f(.010, -.030), .012, 'vdg', nu=7, nv=5)
            if q % 2 == 0 and not LOIN: [lisr([f(.002, .016), f(.006, .040, e*.018), f(.010, .046, e*.040), f(.008, .024, e*.042)], [.008, .011, .009, .003], 'vdg3', 6, 4) for e in S2]
        lisr([(-.52, -.36, 1.62), (-.565, -.365, 2.34), (-.605, -.37, 3.02)], .016, 'vdg3', 8 if not LOIN else 4, 1); X = (-.607, -.37); lathe(X[0], X[1], 3.0, [(.018, 0), (.036, .015), (.036, .035), (.018, .05)], 'vdg3', 10, L=9); lathe(X[0], X[1], 3.04, [(.014, 0), (.022, .03), (.040, .10), (.036, .15), (.016, .21), (0, .25)], 'vdg3', 10 if not LOIN else 5, L=9); boule(X[0], X[1], 3.075, .034, 'vdg3', (1, 1, .5), 10, 6)
        for s in S2: lisr([(X[0], X[1], 3.05), (X[0]+s*.055, X[1], 3.13), (X[0]+s*.115, X[1], 3.15), (X[0]+s*.120, X[1], 3.09)], [.018, .022, .018, .008], 'vdg3', 6, 4)
        for s in S2: leude(s)
    G.objet(N('st_plinthe')); PL = [(1.62, -2.55), (1.62, 1.95), (-1.62, 1.95), (-1.62, -2.55)]; rect([(0, 0), (.0, .10), (-.03, .13), (-1.775, .135)], 1.78, 2.35, 'vdg2', dy=-.30)
def corps_leude(s):
    def f(g):
        E, M, C = g.ell, g.meche, g.cone
        E((0, 0, .98), (.185, .145, .14), .06); E((0, 0, 1.18), (.170, .125, .22), .07); E((0, 0, 1.36), (.215, .130, .13), .06); C((0, 0, 1.42), (0, -.02, 1.56), .070, .062, .04)
        av, ar = -.24, .20
        for q, y in ((-s, av), (s, ar)): C((q*.09, 0, .92), (q*.10, y*.62-.03, .50), .095, .068, .04); C((q*.10, y*.62-.03, .50), (q*.10, y, .10), .064, .042, .025); E((q*.10, y*.62+.02, .36), (.056, .060, .13), .03); C((q*.10, y+.02, .055), (q*.11, y-.17, .035), .050, .036, .03); [M([(q*.10-.05, y*(.98-.2*i)-.01*i, .16+.085*i), (q*.10, y*(.98-.2*i)-.058, .175+.085*i), (q*.10+.05, y*(.98-.2*i)-.01*i, .16+.085*i)], .009, .008) for i in range(4)]
        for q in range(16):   # la tunique plissée, jusqu'aux genoux
            a = q*2*pi/16; c, d = math.cos(a), math.sin(a); M([(.165*c, .125*d, 1.02), (.215*c, .185*d, .84), (.255*c, .250*d-.01, .60)], [.040, .055, .045], .035)
        E((0, 0, .80), (.19, .16, .24), .05)
        E((s*.225, 0, 1.40), (.085, .09, .085), .04); E((-s*.225, 0, 1.40), (.085, .09, .085), .04)
        C((-s*.24, 0, 1.40), (-s*.42, -.10, 1.24), .062, .052, .025); C((-s*.42, -.10, 1.24), (-s*.62, -.36, 1.46), .049, .036, .02); poing(g, (-s*.64, -.385, 1.49), -s, .046)   # la main à la bride
        C((s*.24, 0, 1.40), (s*.36, .04, 1.14), .062, .052, .025); C((s*.36, .04, 1.14), (s*.38, -.22, 1.10), .049, .036, .02); poing(g, (s*.38, -.262, 1.10), s, .046)
    return f
def ecailles(cle, cy, z0, z1, rz, nz, na, rmax, m='vdg3', saute=lambda a, z: False):   # de petites écailles de bronze, rang par rang, sur la forme modelée
    if LOIN: return
    V = CACHE[cle][0]; X = V[:, :2]-[0, cy]; R = np.hypot(X[:, 0], X[:, 1]); A = np.arctan2(X[:, 1], X[:, 0]); h = (z1-z0)/nz
    def ray(a, z): q = (np.abs(V[:, 2]-z) < .022) & (np.abs((A-a+pi) % (2*pi)-pi) < .16) & (R < rmax); return np.median(R[q]) if q.sum() > 2 else None
    for j in range(nz):
        z = z1-h*j
        for i in range(na):
            a = (i+.5*(j % 2))*2*pi/na
            if saute(a, z): continue
            r0, r1 = ray(a, z), ray(a, z-h*1.3)
            if r0 is None or r1 is None: continue
            w = pi/na*1.02; f = lambda q, r, zz: (r*math.cos(a+q*w), cy+r*math.sin(a+q*w), zz); zb = z-h*1.45; r1 = min(max(r1, r0-.02), r0+.03); mi = lambda t: r0+(r1-r0)*t
            G.add([f(-.9, r0+.001, z), f(.9, r0+.001, z), f(1, mi(.5)+.006, (z+zb)/2), f(.65, r1+.013, zb+h*.22), f(0, r1+.016, zb), f(-.65, r1+.013, zb+h*.22), f(-1, mi(.5)+.006, (z+zb)/2), f(0, mi(.5)+.015, (z+zb)/2)], [np.array([[0, 1, 7], [1, 2, 7], [2, 3, 7], [3, 4, 7], [4, 5, 7], [5, 6, 7], [6, 0, 7]])], m, L=99, ang=50)
def leude(s):
    with G.at(s*.86, -.86, 0, rz=-s*.10):
        glaise(f'leude{s}', ((-.78, -.56, -.02), (.78, .44, 1.62)), .019, 6200, corps_leude(s), 'vdg'); ecailles(f'leude{s}', 0, 1.02, 1.42, 0, F_(11, 8), F_(30, 20), .235, saute=lambda a, z: z > 1.24 and abs(math.cos(a)) > .80); tete(0, -.035, 1.655, .126, 1 if s > 0 else 2, rz=s*.12)
        def cape(u, v): t = (u-.5)*2; pl = math.sin(t*11+s)*(.008+.030*v); a = t*1.30; R = .215+.13*v; return (R*math.sin(a)*1.05, .04+(R*.60+.16*v)*math.cos(a)+pl, 1.44-1.12*v-.02*math.cos(t*9)*v)
        drap(cape, F_(34, 20) if not LOIN else 7, F_(14, 8) if not LOIN else 4)
        n = 18 if not LOIN else 8; lathe(0, -.015, 1.722, [(.118, 0), (.127, .003), (.127, .026), (.117, .032), (.105, .080), (.078, .120), (.044, .158), (.014, .180), (.020, .192), (.012, .215), (0, .222)], 'vdg3', n, L=9)   # le casque
        LOIN or [lisr([(.112*math.cos(a), -.02+.112*math.sin(a), 1.765), (.082*math.cos(a), -.02+.082*math.sin(a), 1.855), (.016*math.cos(a), -.02+.016*math.sin(a), 1.915)], .008, 'vdg3', 5, 3) for a in np.arange(4)*pi/2+pi/2]; bx(-.011, .011, -.158, -.136, 1.655, 1.755, 'vdg3', .004)
        [feuille((q*.115, -.02, 1.76), (q*.35, .35, 1), .22, .08, 'vdg3') for q in S2] if s < 0 else None   # les ailes d'Olivier
        tube([(.185*math.cos(a), .150*math.sin(a), 1.0) for a in np.linspace(0, 2*pi, 17 if not LOIN else 7)], .018, 'vdg3', 5 if not LOIN else 3, L=9); boule(0, -.155, 1.0, .030, 'vdg3', (1, .5, 1), 8, 6)
        x, y = s*.38, -.262
        if s > 0: lisr([(x, y+.03, .02), (x, y, 1.1), (x+.02, y-.05, 2.36)], .015, 'vdg3', 7 if not LOIN else 4, 1); G.add([(x+.02-.05, y-.05, 2.46), (x+.02, y-.066, 2.40), (x+.02+.05, y-.05, 2.46), (x+.02, y-.034, 2.40), (x+.02, y-.055, 2.74), (x+.02, y-.05, 2.32)], [np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4], [1, 0, 5], [2, 1, 5], [3, 2, 5], [0, 3, 5]])], 'vdg3', L=9, ang=20)   # la lance de Roland
        else:   # la hache à deux tranchants d'Olivier
            lisr([(x, y+.02, .34), (x, y, 1.1), (x, y-.03, 1.78)], .016, 'vdg3', 7 if not LOIN else 4, 1)
            for q in S2: H = [(.012, -.05), (.075, -.10), (.150, -.150), (.176, -.05), (.178, .05), (.150, .150), (.075, .10), (.012, .05)]; P = [(x, y-.03+q*a, 1.64+b) for a, b in H]; G.add([(p[0]+e*(.018 if i in (0, 1, 6, 7) else .003), p[1], p[2]) for e in S2 for i, p in enumerate(P)], [np.array([list(range(8))]), np.array([list(range(15, 7, -1))]), np.array([[i, (i+1) % 8, 8+(i+1) % 8, 8+i] for i in range(8)])], 'vdg3', L=9, ang=20, dehors=True)
        # le bouclier long, dans le dos
        if not LOIN: B = lambda u, v: ((u-.5)*.40*(1-v**2.6*.92), .255+.05*(1-(2*u-1)**2)+.10*v, 1.34-.80*v); drap(B, 9, 12, 'vdg3', .02); boule(0, .325, 1.12, .05, 'vdg3', nu=10, nv=6)
def rect(prof, a, b, m, dy=0, div=0):   # une moulure qui fait le tour d'un rectangle : (saillie, hauteur)
    P = []
    for e, z in prof:
        X, Y = a+e, b+e; k = 1 if LOIN else max(1, div); q = [(-X, -Y), (X, -Y), (X, Y), (-X, Y), (-X, -Y)]; P.append([(q[i][0]+(q[i+1][0]-q[i][0])*t/k, q[i][1]+(q[i+1][1]-q[i][1])*t/k+dy, z) for i in range(4) for t in range(k)]+[(q[4][0], q[4][1]+dy, z)])
    for i in range(4): k = 1 if LOIN else max(1, div); nappe([r[i*k:i*k+k+1] for r in P], m, vers=(0, 0, 1) if prof[0][1] == prof[-1][1] else [(0, -1, .2), (1, 0, .2), (0, 1, .2), (-1, 0, .2)][i], L=1.2)
def cotes(a, b): return [((0, 0, 0), 2*a, b), (pi/2, 2*b, a), (pi, 2*a, b), (-pi/2, 2*b, a)]
def socle():
    G.objet(N('st_socle')); A, B = 2.2, 3.6
    for i, (e, z0, z1) in enumerate(((.74, 0, .22), (.52, .22, .44), (.32, .44, .66))): rect([(e, z0), (e, z1-.03), (e-.03, z1), (e-.24, z1)], A, B, ('p1', 'p0', 'p2')[i], div=5)   # les trois marches
    rect([(.12, .66), (.12, .90), (.08, .95), (.11, 1.0), (.10, 1.07), (.04, 1.10), (.02, 1.15), (0, 1.18), (-.22, 1.185)], A, B, 'p0', div=6); rect([(-.16, 1.18), (-.16, 3.74)], A, B, 'p1', div=8)
    rect([(-.20, 3.60), (-.02, 3.60), (0, 3.74), (.02, 3.78), (.02, 3.98), (.05, 4.0), (.05, 4.06), (.12, 4.14), (.22, 4.26), (.24, 4.30), (.24, 4.38), (.30, 4.42), (.30, 4.56), (.27, 4.60), (-.3, 4.62), (-.32, 4.80), (-.36, 4.86), (-2.1, 4.88)], A, B, 'p2', div=6)
    if LOIN: return
    for i, (rz, L_, d) in enumerate(((0, 2*A, B), (pi/2, 2*B, A), (pi, 2*A, B), (-pi/2, 2*B, A))):   # l'arcature romane : colonnettes, chapiteaux à feuilles, arcs moulurés
        with G.at(0, 0, 0, rz=rz):
            n = 4 if i % 2 == 0 else 7; p = L_/n
            for j in range(n+1):
                x = -L_/2+j*p; bord = j in (0, n)
                if bord:
                    if j == 0: bx(x, x+.19, -d, -d+.19, 1.18, 3.62, 'p0', .015); bx(x-.03, x+.22, -d-.03, -d+.22, 2.79, 2.88, 'p2', .012); bx(x-.03, x+.22, -d-.03, -d+.22, 1.18, 1.32, 'p2', .012)
                    continue
                y = -d+.07; bx(x-.12, x+.12, y-.11, y+.13, 1.18, 1.30, 'p2', .012); lathe(x, y, 1.30, [(.105, 0), (.115, .03), (.10, .06), (.082, .075), (.092, .10), (.078, .125), (.075, 1.22), (.090, 1.235), (.090, 1.26), (.074, 1.27)], 'p2', F_(14, 9), L=.4); lathe(x, y, 2.57, [(.076, 0), (.085, .08), (.115, .18), (.13, .22)], 'p2', F_(12, 8), L=9); bx(x-.145, x+.145, y-.13, y+.15, 2.79, 2.88, 'p2', .014)
                [feuille((x+.080*math.cos(a), y+.080*math.sin(a), 2.59), (.35*math.cos(a), .35*math.sin(a), 1), .20, .10, 'p2') for a in np.arange(8)*pi/4]; [lisr([(x+q*.085, y-.075, 2.66), (x+q*.125, y-.12, 2.76), (x+q*.10, y-.135, 2.79), (x+q*.085, y-.12, 2.755)], [.018, .018, .015, .008], 'p2', 5, 3) for q in S2]
            for j in range(n):
                c = -L_/2+(j+.5)*p; r = p/2-.10; T = np.linspace(0, pi, F_(17, 11)); f = lambda q, y: [(c+q*math.cos(t), y, 2.88+q*.62*math.sin(t)+.0) for t in T]
                nappe([f(r, -d+.17), f(r, -d-.005), f(r+.035, -d-.035), f(r+.07, -d-.005), f(r+.075, -d+.02)], ('p0', 'p2', 'p1')[j % 3], L=9, vers=(0, -1, 0))
                o = [(c+(p/2)*math.copysign(min(1, abs(math.cos(t))*1.45), math.cos(t)), -d+.012, 2.88+.76*min(1, math.sin(t)*1.45)) for t in T]; nappe([f(r+.075, -d+.012), o], 'p0', vers=(0, -1, 0), L=9)   # les écoinçons
                [boule(c+(r+.035)*math.cos(t), -d-.030, 2.88+(r+.035)*.62*math.sin(t), .016, 'p2', nu=6, nv=4) for t in np.linspace(.05, pi-.05, F_(15, 0))]
                if i % 2 and j != 3 or i % 2 == 0 and j in (0, 3):   # une fleur de lys, une rosace, tour à tour
                    y, z = -d+.150, 2.30
                    if (i+j) % 2: lisr([(c, y, z-.02), (c, y-.03, z+.14), (c, y-.03, z+.28), (c, y, z+.42)], [.030, .070, .060, .006], 'p2', 8, 4); [lisr([(c+q*.02, y, z), (c+q*.12, y-.02, z+.18), (c+q*.23, y-.02, z+.20), (c+q*.23, y, z+.08)], [.030, .042, .034, .012], 'p2', 6, 4) for q in S2]; bx(c-.10, c+.10, y-.03, y+.02, z-.03, z+.02, 'p2', .008); [lisr([(c+q*.02, y, z), (c+q*.05, y-.01, z-.10), (c+q*.10, y, z-.17)], [.024, .030, .006], 'p2', 6, 3) for q in (-1, 0, 1)]
                    else: [lisr([(c+.05*math.cos(a), y, z+.10+.05*math.sin(a)), (c+.13*math.cos(a), y-.015, z+.10+.13*math.sin(a)), (c+.215*math.cos(a), y, z+.10+.215*math.sin(a))], [.018, .046, .014], 'p2', 7, 4) for a in np.arange(8)*pi/4]; boule(c, y-.02, z+.10, .055, 'p2', nu=10, nv=6); tube([(c+.26*math.cos(a), y, z+.10+.26*math.sin(a)) for a in np.linspace(0, 2*pi, F_(25, 15))], .020, 'p2', 6, L=9)
            for x in np.arange(-L_/2-.0+.12, L_/2, .235): bx(x-.055, x+.055, -d-.16, -d-.02, 4.07, 4.20, 'p1', .010)   # les modillons
def zero():   # le point zéro : l'octogone de bronze, son étoile à huit branches usée par les pas
    G.objet(N('zero')); o = lambda r, z, n=8, d=pi/8: [(r*math.cos(a+d), r*math.sin(a+d), z) for a in np.arange(n+1)*2*pi/n]
    nappe([o(.205, 0), o(.203, .010), o(.196, .013), o(.186, .013), o(.182, .009), o(.02, .009)], 'laiton', vers=(0, 0, 1), L=9)
    for i in range(8):
        a = i*pi/4; q = lambda r, t, z: (r*math.cos(t), r*math.sin(t), z); G.add([q(.158, a, .010), q(.062, a+pi/8, .010), q(0, 0, .020), q(.062, a-pi/8, .010)], [np.array([[0, 1, 2]])], 'laiton2', L=9, ang=5); G.add([q(.158, a, .010), q(0, 0, .020), q(.062, a-pi/8, .010)], [np.array([[0, 1, 2]])], 'laiton', L=9, ang=5)
    lathe(0, 0, .012, [(.076, 0), (.074, .007), (.066, .009), (.060, .007), (0, .008)], 'laiton', 24 if not LOIN else 10, L=9)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; statue(); socle(); zero()
tout(False); tout(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/parvis.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); z = -.01 if n != 'st_bronze' else .13; me = bpy.data.meshes.new('fond'); me.from_pydata([(-9, -9, z), (9, -9, z), (9, 9, z), (-9, 9, z)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.03).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/parvis{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

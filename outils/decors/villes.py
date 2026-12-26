# Les villes de la gare du Nord : huit femmes debout, la robe à plis et son rabat, le manteau drapé, la couronne de tours, chacune son blason et son attribut (dessins d'atelier, d'après l'allure des statues de 1864)
#   python villes.py <dossier> [échantillons] [leger|compte|apercu]     Repère : hauteur 1, la face vers -y
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
Z_ = [.03, .15, .27, .40, .50, .60, .64, .70, .745, .775, .792, .806]; A_ = [.142, .124, .116, .114, .116, .084, .083, .097, .106, .096, .056, .034]; B_ = [.126, .108, .098, .090, .088, .066, .066, .078, .070, .052, .040, .034]
def gau(x, c, s): return math.exp(-((x-c)/s)**2)
def pli(t): s = abs(math.sin(t)); return s**.55   # une arête ronde, un creux profond
class Femme:
    def __init__(s, j=1, ph=0., n=11): s.j, s.ph, s.n = j, ph, n   # j : la jambe pliée (1 : à droite de l'image)
    def axe(s, z): return -s.j*(.016*math.sin(pi*min(1, z/.55))-.010*math.sin(pi*max(0, (z-.55)/.45)))
    def p(s, th, z, off=0., plis=1., haut=1.):   # th = 0 devant, vers +x
        a, b = np.interp(z, Z_, A_), np.interp(z, Z_, B_); c, q = math.sin(th), math.cos(th); r = 0.; x = a*c
        if z < .62:   # la jupe : les plis tombent de la ceinture, le genou les efface
            t = min(1, (.62-z)/.5); g = gau(th, s.j*.42, .40)*gau(z, .30, .22); A = (.006+.030*t**.75)*(1-.80*g)*plis
            r += A*(pli(s.n*th/2+s.ph+.5*math.sin(3*th+s.ph)+.25*z*math.sin(th*5))-.62)+.005*plis*t*math.sin(23*th+7*z+s.ph); r += .034*gau(th, s.j*.42, .34)*(gau(z, .30, .10)*.9+gau(z, .44, .13)*.7); r -= .016*gau(th, -s.j*.12, .16)*t
        else:   # le corsage : la gorge, les plis en chaînette d'une épaule à l'autre
            r += .026*q*(gau(x, .043, .030)+gau(x, -.043, .030))*gau(z, .700, .030) if q > 0 else 0; k = min(1, (z-.62)/.03)*min(1, max(0, (.785-z)/.03)); r += .0050*k*haut*math.sin(150*(z-(7.0 if q > 0 else 3.0)*x*x)+s.ph)
        r += off; return (x+r*c+s.axe(z), -(b+r)*q, z)
def grille(G_, m='pjs', dbl=0, ang=70):
    n, k = len(G_), len(G_[0]); V = [p for L in G_ for p in L]; F = [[i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j] for i in range(n-1) for j in range(k-1)]; F = np.array(F); G.add(V, [F] if not dbl else [F, F[:, ::-1]], m, L=99, ang=ang)
def robe(f):
    n = F3(96, 54, 30); T = np.linspace(-pi, pi, n+1); grille([[f.p(t, z) for t in T] for z in F_l([.012, .05, .10, .16, .22, .28, .34, .40, .46, .52, .57, .61], 1)])
    n2 = F3(56, 34, 18); T = np.linspace(-pi, pi, n2+1); grille([[f.p(t, z) for t in T] for z in np.linspace(.615, .806, F3(26, 15, 8))])
    T = np.linspace(-pi, pi, n+1); H = lambda t: .475+.022*abs(((t*5/pi+f.ph) % 2)-1)+.030*math.sin(2*t+f.ph)   # le rabat du péplos, son bord en zigzag
    grille([[(lambda z: f.p(t, z, .008+.013*u**.7, .9))(.612+(H(t)-.612)*u) for t in T] for u in F_l([0, .12, .35, .65, 1], 0)]); grille([[f.p(t, H(t), .021, .9) for t in T], [f.p(t, H(t)+.004, .002, .9) for t in T]])
    P = [f.p(t, .610, .006, 0) for t in np.linspace(-pi, pi, F3(33, 21, 13))]; tube(P, .0075, 'pjs', F3(6, 5, 4), L=99); x, y, z = f.p(0, .610, .012, 0); boule(x, y, z, .013, 'pjs', (1, .5, 1), F3(10, 7, 5), F3(6, 5, 3)); LOIN or [lisr([(x, y, z), (x+q*.012, y-.006, z-.045), (x+q*.018, y-.008, z-.10)], [.005, .005, .006], 'pjs', 5, 6) for q in S2]
    for s in S2:   # les pieds
        x, y = s*.050+f.axe(0), -.115-.018*(s == f.j); boule(x, y, .020, .026, 'pjs', (.85, 1.7, .72), F3(10, 7, 5), F3(6, 5, 3)); LOIN or [boule(x+(k-2)*.009, y-.040+.003*abs(k-1), .014, .0065, 'pjs', (1, 1.3, .9), 5, 4) for k in range(5)]
    lathe(0, 0, 0, [(.175, 0), (.175, .012), (0, .012)], 'pjs', F3(18, 12, 8), L=99)
def F_l(L, ferme):   # moins de rangs de loin
    return L if not LOIN and not MOB else L[::2]+([L[-1]] if len(L) % 2 == 0 else [])
def manteau(f, s):   # le manteau : il descend de l'épaule s, passe dans le dos, revient devant sur la hanche et retombe du bras
    n, k = F3(64, 40, 20), F3(18, 12, 7); q = lambda u: (s*(pi*.62-2*pi*.90*u), .735-.235*min(1, u*1.35)+.045*max(0, u-.62)/.38); G_ = []
    for j in range(k+1):
        v = j/k*2-1; L = []
        for i in range(n+1): u = i/n; th, zc = q(u); w = .050+.034*math.sin(pi*min(1, u*1.1)); z = zc+v*w; b = max(0, 1-v*v)**.35; L.append(f.p(th, max(.2, min(.80, z)),   .010+.034*b*(.30+.70*pli(v*5.2+1.2*math.sin(u*7)+f.ph)), .15, .1))
        G_.append(L)
    grille(G_); n, k = F3(22, 14, 8), F3(12, 7, 4); G_ = []   # le pan qui retombe
    for i in range(k+1): t = i/k; z = .600-.33*t; G_.append([(s*(.150+.010*t+.032*math.cos(a)*(1+.5*t))+.010*math.sin(a*5+t*2)-s*.035*(1-t)**3, -.030+(.018+.036*min(1, t*2.5))*math.sin(a)*(1+.3*t)+.010*math.sin(a*7), z-(.025*abs(math.sin(a*2)) if i == k else 0)) for a in np.linspace(0, 2*pi, n+1)])
    grille(G_)
def bras(s, epaule, coude, main, prise=0):
    E, C, M = [np.array(p, float) for p in (epaule, coude, main)]; n = F3(10, 7, 5); lisr([tuple(E), tuple((E+C)/2+[s*.004, 0, 0]), tuple(C)], [.036, .031, .025], 'pjs', n, F3(8, 5, 3)); lisr([tuple(C), tuple(C*.6+M*.4), tuple(M)], [.026, .025, .0155], 'pjs', n, F3(8, 5, 3)); boule(*C, .0265, 'pjs', nu=n, nv=F3(6, 5, 3))
    boule(E[0], E[1], E[2]+.003, .044, 'pjs', (1.05, 1, .92), F3(14, 9, 6), F3(9, 6, 4)); D = C-E; D /= np.linalg.norm(D)   # la manche courte et ses fronces
    U = np.cross(D, [0, 1, .2]); U /= np.linalg.norm(U); W = np.cross(D, U); m = F3(26, 16, 9); grille([[tuple(E+D*t*.085+(U*math.cos(a)+W*math.sin(a))*(.040+.006*t+.005*pli(a*4))) for a in np.linspace(0, 2*pi, m+1)] for t in (0, .35, .7, 1)])
    d = M-C; d /= np.linalg.norm(d); boule(*(M+d*.012), .0185, 'pjs', (1, .75, 1.1), F3(9, 6, 5), F3(6, 5, 3))
    if prise: [boule(M[0]+s*.0, M[1]-.017, M[2]-.018+.012*k, .0075, 'pjs', (2.0, 1, .9), 6, 4) for k in range(F3(4, 4, 0))]
    elif not LOIN: u = np.cross(d, [0, 0, 1.]); u /= (np.linalg.norm(u) or 1); [lisr([tuple(M+d*.018+u*(k-1.5)*.0085), tuple(M+d*.036+u*(k-1.5)*.009+[0, 0, -.003]), tuple(M+d*.048+u*(k-1.5)*.009+[0, 0, -.011])], [.0060, .0055, .004], 'pjs', 5, 5) for k in range(4)]; lisr([tuple(M+d*.008+u*.016), tuple(M+d*.022+u*.026), tuple(M+d*.032+u*.024)], [.0065, .006, .004], 'pjs', 5, 5)
def visage(f, rz=0., rx=0.):   # la tête, le cou, les cheveux ondés, le chignon, la couronne de tours
    X = f.axe(.8); G.at(X, -.004, .800, rx=rx, rz=rz).__enter__(); lisr([(0, .004, -.012), (0, .002, .02), (0, -.006, .045)], [.033, .026, .026], 'pjs', F3(14, 9, 6), F3(7, 4, 2)); n, k = F3(38, 24, 16), F3(30, 18, 12); G_ = []
    def r_(a, z):   # a : 0 devant ; z de -1 (menton) à 1
        c = math.sqrt(max(0, 1-z*z)); w = .0430 if z > -.1 else .0430-.012*(-.1-z); X_, Y_, Z__ = w*c*math.sin(a), .0510*c*math.cos(a), .0625*z; av = max(0, math.cos(a)); x = X_
        d = .0125*gau(x, 0, .0068)*(gau(Z__, -.0075, .0075)+.62*gau(Z__, .004, .011)); d += .0042*(gau(x, .0155, .012)+gau(x, -.0155, .012))*gau(Z__, .0165, .0055); d -= .0066*(gau(x, .0155, .0085)+gau(x, -.0155, .0085))*gau(Z__, .0075, .0058); d += .0036*(gau(x, .0155, .0055)+gau(x, -.0155, .0055))*gau(Z__, .0070, .0034)
        d += .0045*gau(x, 0, .0105)*(gau(Z__, -.0262, .0030)+gau(Z__, -.0325, .0034)); d -= .0030*gau(x, 0, .012)*gau(Z__, -.0294, .0016); d += .0075*gau(x, 0, .013)*gau(Z__, -.0470, .0085)+.0030*(gau(x, .024, .011)+gau(x, -.024, .011))*gau(Z__, -.012, .013); d -= .0030*gau(x, 0, .02)*gau(Z__, -.0395, .004); return X_, -(Y_+d*av**.5)-.006*(1-z)*.5*av, Z__+.068
    A = [math.copysign(abs(t)**1.35, t)*pi for t in np.linspace(-1, 1, n+1)]; grille([[r_(a, z) for a in A] for z in [-math.cos(pi*(i+.02)/(k+.04)) for i in range(k+1)]], ang=80)
    n, k = F3(46, 28, 16), F3(13, 8, 5); G_ = []   # les cheveux : la raie, les ondes, relevés vers la nuque
    for i in range(k+1):
        v = i/k; L = []
        for j in range(n+1): a = -pi+2*pi*j/n; bas = .070 if abs(a) > 1.35 else .104-.030*(abs(a)/1.35)**1.6; bas = bas if abs(a) < 1.9 else .045; z = bas+(.137-bas)*v; q = (z-.068)/.066; c = math.sqrt(max(0, 1-min(1, abs(q))**2.2)); e = .0065+.0036*math.sin(abs(a)*9-v*9+z*60)*(1-v*.6)-.0030*gau(a, 0, .10); L.append(((.0445*c+e)*math.sin(a), -(.0500*c+e)*math.cos(a)+.002, z))
        G_.append(L)
    grille(G_); boule(0, .062, .070, .026, 'pjs', (1.05, .8, .95), F3(14, 9, 6), F3(9, 6, 4)); LOIN or [tube([(.022*math.cos(b+t*2.6)*(1-.2*t), .062+.021*t, .070+.022*math.sin(b+t*2.6)*(1-.2*t)) for t in np.linspace(0, 1, 7)], .0045, 'pjs', 4, L=99) for b in np.arange(5)*2*pi/5]
    for s in S2: lisr([(s*.043, .020, .055), (s*.046, .012, .025), (s*.042, -.012, -.004), (s*.048, -.034, -.035)], [.010, .010, .009, .004], 'pjs', F3(7, 5, 4), F3(16, 8, 4))
    lathe(0, .003, .112, [(.0455, 0), (.0475, .003), (.0475, .008), (.0445, .010), (.0445, .018), (.0480, .021), (.0480, .025), (.040, .025), (.040, .010)], 'pjs', F3(28, 18, 10), L=99); nt = F3(8, 8, 6)
    for i in range(nt):
        a = 2*pi*(i+.5)/nt; G.at(.0475*math.sin(a), .003-.0475*math.cos(a), .112, rz=a).__enter__(); bx(-.0088, .0088, -.0040, .005, .004, .034, 'pjs', 0, 99); LOIN or [bx(x-.0024, x+.0024, -.0045, .004, .034, .040, 'pjs', 0, 99) for x in (-.0062, 0, .0062)]; LOIN or bx(-.0026, .0026, -.0056, -.004, .012, .024, 'pjs', 0, 99); G.st.pop()
    G.st.pop()
def ecu(x, y, z, h, rz=0, rx=.10, blason='nef'):   # l'écu bombé, son cadre à enroulements, son blason en relief
    G.at(x, y, z, rz=rz, rx=rx).__enter__(); w = h*.40; n, k = F3(14, 9, 6), F3(16, 10, 6)
    ov = blason not in ('tour', 'croix'); w = h*(.36 if ov else .39)
    def b_(v): return w*(math.sqrt(max(0, 1-(2*v-1)**2))**.86*.985+.015 if ov else 1 if v > .45 else math.sqrt(max(0, 1-((.45-v)/.45)**2))*.98+.02)
    grille([[(u*b_(v), -.030*h/.4*(1-u*u)*(.4+.6*v)-.012, v*h) for u in np.linspace(-1, 1, n+1)] for v in np.linspace(.0, 1, k+1)]); C = [(b_(v), -.012, v*h) for v in np.linspace(0, 1, k+1)]; C = [(-a, b, c) for a, b, c in C[::-1]]+C+([] if ov else [(0, -.030, h*1.03), (-b_(1), -.012, h)])
    tube(C, h*.024, 'pjs', F3(7, 5, 4), L=99); grille([[(u*b_(v), .010, v*h) for u in (1, -1)] for v in np.linspace(0, 1, 6)])
    for s in S2: LOIN or ov or tube([(s*(w-.012+h*.07*(1-.8*t)*math.cos(t*8)), -.020, h*.99+h*.07*(1-.8*t)*math.sin(t*8)) for t in np.linspace(0, 1, 15)], h*.013, 'pjs', 5, L=99)
    if ov and not LOIN: [boule(.93*b_(v)*q, -.020, v*h, h*.017, 'pjs', nu=6, nv=4) for v in np.linspace(.12, .88, 9) for q in S2]
    y_ = -.040*h/.4-.006; c = (0, h*.56); e = h*.012
    B = lambda x, z, r, S=(1, .35, 1): boule(x*h, y_, z*h, r*h, 'pjs', S, F3(10, 7, 5), F3(6, 5, 3)); T = lambda P, r=e: tube([(a*h, y_, b*h) for a, b in P], r, 'pjs', F3(6, 5, 4), L=99); K = lambda a, b, c_, d: bx(a*h, b*h, y_-.004, y_+.01, c_*h, d*h, 'pjs', 0, 99)
    if blason == 'nef': T([(-.22, .42), (-.14, .34), (0, .32), (.14, .34), (.22, .42)], e*1.6); T([(0, .34), (0, .82)]); T([(-.13, .72), (.13, .72)]); G.add([(-.12*h, y_-.004, .71*h), (.12*h, y_-.004, .71*h), (.15*h, y_-.012, .47*h), (-.15*h, y_-.012, .47*h)], [np.array([[3, 2, 1, 0]])], 'pjs', L=99); [T([(-.24+.12*i, .27), (-.18+.12*i, .235), (-.12+.12*i, .27)]) for i in range(4)]
    elif blason == 'lys': [B(q*.115, .56, .055, (.8, .35, 1.5)) for q in S2]; B(0, .62, .07, (.75, .35, 2.4)); K(-.14, .14, .44, .485); B(0, .36, .05, (.7, .35, 1.6)); [T([(q*.04, .43), (q*.10, .34), (q*.15, .37)]) for q in S2]; [T([(q*.10, .62), (q*.17, .68), (q*.20, .60)]) for q in S2]
    elif blason == 'tour': K(-.15, .15, .30, .66); [K(x-.035, x+.035, .66, .74) for x in (-.115, 0, .115)]; K(-.19, .19, .28, .32); B(0, .42, .05, (.9, .5, 1.7)); [B(q*.085, .57, .022, (1, .5, 1.6)) for q in S2]
    elif blason == 'croix': K(-.05, .05, .18, .88); K(-.30, .30, .56, .66); [B(q*.18, zz, .05) for q in S2 for zz in (.77, .42)]
    elif blason == 'lion': B(-.02, .54, .10, (.8, .4, 1.5)); B(.05, .74, .085, (1, .5, 1)); [B(.05+.095*math.cos(a), .74+.095*math.sin(a), .035) for a in np.arange(F3(9, 7, 0))*2*pi/9]; [T(P, e*1.7) for P in ([(.03, .62), (.17, .66), (.21, .72)], [(.03, .55), (.17, .52), (.22, .57)], [(-.05, .42), (.05, .32), (.12, .33)], [(-.09, .42), (-.12, .30), (-.05, .27)])]; T([(-.09, .46), (-.22, .50), (-.19, .66), (-.25, .76)], e*1.2)
    elif blason == 'etoile': [T([(0, .56), (.17*math.sin(a), .56+.17*math.cos(a))], e*2) for a in np.arange(5)*2*pi/5]; B(0, .56, .07); K(-.30, .30, .80, .84)
    else: [B(.0+q*.12, zz, .055) for q, zz in ((-1, .70), (1, .70), (0, .40))]; T([(-.28, .44), (0, .60), (.28, .44)], e*2.2)
    G.st.pop()
def hampe(x, y, z0, z1, tete): 
    tube([(x, y, z0), (x, y, z1)], .0085, 'pjs', F3(8, 6, 4), L=99)
    if tete == 'lys': boule(x, y, z1+.03, .013, 'pjs', (1, .8, 2.6), F3(8, 6, 5), F3(6, 5, 3)); [lisr([(x, y, z1), (x+q*.022, y, z1+.022), (x+q*.034, y, z1+.008)], .006, 'pjs', 5, F3(8, 5, 3)) for q in S2]; boule(x, y, z1, .014, 'pjs', (1.4, 1, .5), F3(8, 6, 4), 4)
    elif tete == 'trident': tube([(x-.04, y, z1), (x+.04, y, z1)], .008, 'pjs', 5, L=99); [(tube([(x+d, y, z1), (x+d, y, z1+.075+.02*(d == 0))], .0065, 'pjs', 5, L=99), lathe(x+d, y, z1+.07+.02*(d == 0), [(.012, 0), (0, .03)], 'pjs', 5, L=99)) for d in (-.04, 0, .04)]
    elif tete == 'fer': lathe(x, y, z1, [(.012, 0), (.020, .02), (0, .085)], 'pjs', F3(8, 6, 4), L=99)
def ville(k):
    j = 1 if k % 2 else -1; f = Femme(j, ph=k*1.3, n=11 if k % 3 else 13); robe(f); manteau(f, 1 if k in (0, 1, 3, 6) else -1); visage(f, rz=(-.18, .22, .12, -.24, .20, -.10, .26, -.22)[k], rx=.05); g, d = (-.098, .0, .752), (.098, .0, .752); X = f.axe(.75); g = (g[0]+X, 0, g[2]); d = (d[0]+X, 0, d[2])
    levé = lambda s, e, t: (bras(s, e, (s*.170, -.045, .665), (s*.178, -.125, .775), 1), hampe(s*.178, -.142, .012, 1.0, t)); pose = lambda s, e, b, h=.40: (bras(s, e, (s*.150, -.020, .625), (s*.158, -.105, .470), 0), ecu(s*.165, -.105, .015, h, rz=s*.22, blason=b)); coeur = lambda s, e: bras(s, e, (s*.158, -.035, .625), (s*.030, -.118, .690), 0)
    if k == 0: levé(-1, g, 'lys'); pose(1, d, 'nef', .44)
    elif k == 1: levé(1, d, 'fer'); pose(-1, g, 'lys')
    elif k == 2:   # le port : l'ancre et son cordage
        coeur(-1, g); bras(1, d, (.150, -.020, .625), (.160, -.105, .490), 1); x, y = .160, -.125; tube([(x, y, .05), (x, y, .50)], .011, 'pjs', F3(8, 6, 4), L=99); lisr([(x-.105, y, .155), (x-.07, y, .075), (x, y, .040), (x+.07, y, .075), (x+.105, y, .155)], [.006, .013, .016, .013, .006], 'pjs', F3(8, 6, 4), F3(18, 10, 6)); [lathe(x+q*.100, y, .135, [(.022, 0), (.0, .045)], 'pjs', 5, L=99) for q in S2]; tube([(x-.05, y, .45), (x+.05, y, .45)], .009, 'pjs', 6, L=99); tube([(x+.020*math.cos(a), y, .522+.020*math.sin(a)) for a in np.linspace(0, 2*pi, 11)], .006, 'pjs', 5, L=99); tube([(x+.017*math.cos(t*22), y+.017*math.sin(t*22), .42-.26*t) for t in np.linspace(0, 1, F3(60, 34, 12))], .006, 'pjs', F3(5, 4, 3), L=99)
    elif k == 3:   # l'abondance : la corne et ses fruits
        pose(-1, g, 'autre'); bras(1, d, (.165, -.030, .630), (.090, -.125, .610), 1); lisr([(.085, -.115, .43), (.075, -.150, .50), (.105, -.150, .62), (.155, -.120, .74)], [.006, .020, .036, .056], 'pjs', F3(14, 9, 6), F3(18, 10, 6)); R = np.random.default_rng(3); [boule(.160+.040*math.cos(i*2.4)*math.sqrt(i/14), -.120+.040*math.sin(i*2.4)*math.sqrt(i/14), .765+.022*(1-i/14)+.012*R.uniform(), .015+.006*(i % 3 == 0), 'pjs', nu=F3(8, 6, 5), nv=F3(6, 4, 3)) for i in range(F3(16, 12, 7))]
    elif k == 4:   # la place forte : l'épée, la pointe à terre
        pose(1, d, 'tour'); bras(-1, g, (-.158, -.030, .625), (-.120, -.128, .520), 1); x, y = -.120, -.146; bx(x-.010, x+.010, y-.004, y+.004, .02, .47, 'pjs', 0, 99); bx(x-.045, x+.045, y-.008, y+.008, .47, .487, 'pjs', 0, 99); tube([(x, y, .487), (x, y, .555)], .008, 'pjs', 6, L=99); boule(x, y, .565, .014, 'pjs', nu=F3(8, 6, 5), nv=F3(6, 4, 3))
    elif k == 5: levé(-1, g, 'trident'); pose(1, d, 'croix')
    elif k == 6:   # la palme
        pose(1, d, 'lion'); bras(-1, g, (-.162, -.030, .630), (-.085, -.128, .600), 1); P = [(-.070+.0*t-.11*t*t, -.150+.03*t, .50+.44*t) for t in np.linspace(0, 1, 9)]; tube(P, .006, 'pjs', 5, L=99)
        for i in range(1, F3(15, 11, 7)): t = i/F3(15, 11, 7); x, y, z = -.070-.11*t*t, -.150+.03*t, .50+.44*t; [lisr([(x, y, z), (x+q*.022*(1.2-t*.7), y-.004, z+.030), (x+q*.036*(1.2-t*.7), y, z+.062)], [.005, .006, .002], 'pjs', 4, F3(6, 4, 2)) for q in S2]
    else: pose(-1, g, 'etoile'); coeur(1, d); lisr([(.02, -.128, .70), (.035, -.150, .66), (.04, -.145, .58)], [.012, .013, .011], 'pjs', F3(9, 6, 5), F3(8, 5, 3))   # le rouleau des franchises
def villes():
    for k in range(8): G.objet(N('p_vil%d' % k)); ville(k)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = 1.; villes()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('villes', sols={}, r_l=.02, clair=.12)

# La Fête des Fous : l'estrade et son théâtre, le grand mât, les torches de fer, les oriflammes, les fanions, les lampions ; deux finesses
#   python fous.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers le public, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/foire.py').read().split("LW, LL, Y0, HB = ")[0])
LOIN = False; sin, cos = math.sin, math.cos; R_ = np.random.default_rng(4)
for n, c in (('v0', '#9c1420'), ('v1', '#7d0f19'), ('v2', '#1f5a3c'), ('nuit', '#1b2a55'), ('nuit2', '#26386c'), ('mur0', '#d8c39a'), ('mur1', '#c9ab7c'), ('mur2', '#b98f68'), ('toit', '#7b3d2f'), ('toit2', '#4d5872'), ('blanc', '#efe7d3'), ('or', '#d9a336'), ('or2', '#9c6d20'), ('fer', '#26231f'), ('fer2', '#3b352e'), ('buche', '#33210f'), ('carton', '#ece2cd'), ('joue', '#d8604a'), ('bois', '#6f4a2a'), ('bois1', '#7d5532'), ('bois2', '#5f3d21'), ('bleu', '#24468a'), ('jaune', '#dcae2c')): mat(n, c)
def etoffe(x0, x1, z0, z1, y, m, plis=9, amp=.07, nu=None, nv=None, tire=0., cote=0, frange=True, dos=0.):   # une étoffe lourde qui tombe en plis ; tire : elle est nouée sur le côté
    nu, nv = nu or F_(110, 46), nv or F_(26, 12); P = []
    for j in range(nv+1):
        v = j/nv; z = z1+(z0-z1)*v; serre = tire*math.exp(-((v-.60)/.22)**2)+tire*.45*max(0, v-.6); r = []
        for i in range(nu+1):
            u = i/nu; ph = u*plis*2*pi+.5*sin(v*3+u*5); a = amp*(.55+.45*v)*(1-.3*serre); w = u if cote >= 0 else 1-u; w = w*(1-serre); w = w if cote >= 0 else 1-w; r.append((x0+(x1-x0)*w+.02*sin(ph*2), y+a*sin(ph)+.3*a*sin(ph*2.3+1)-dos*v, z+.02*cos(ph)*v))
        P.append(r)
    nappe(P, m, vers=(0, -1, 0), double=True)
    if frange:
        b = P[-1]; nappe([[(x, y_-.004, z-.0) for x, y_, z in b], [(x, y_-.004, z-.05) for x, y_, z in b]], 'or', vers=(0, -1, 0), double=True)
        for x, y_, z in b[::F_(1, 3)]: tube([(x, y_, z-.045), (x+.004, y_-.004, z-.13)], [.0055, .0075], 'or2', 4)
def feston(x0, x1, z, h, y, m, n):   # le lambrequin : des vagues d'étoffe, une frange, un gland d'or à chaque nœud
    L = (x1-x0)/n; nu, nv = F_(18, 10), F_(9, 5)
    for k in range(n):
        P = [[(x0+k*L+L*i/nu, y-.09*sin(pi*i/nu)*(1-.35*v)-.022*sin(v*pi*5), z-h*.18*v-(h*.82*v)*sin(pi*i/nu)**.8) for i in range(nu+1)] for v in np.linspace(0, 1, nv+1)]; nappe(P, m[k % len(m)], vers=(0, -1, 0), double=True)
        for x, y_, z_ in P[-1][1:-1:F_(1, 2)]: tube([(x, y_, z_+.01), (x, y_-.004, z_-.075)], [.006, .008], 'or', 4)
    for k in range(n+1): gland(x0+k*L, y-.03, z-.02, 1.)
def gland(x, y, z, s): boule(x, y, z, .045*s, 'or', nu=10, nv=7); lathe(x, y, z-.24*s, [(.040*s, 0), (.046*s, .03*s), (.030*s, .15*s), (.036*s, .17*s), (.018*s, .20*s), (.012*s, .23*s)], 'or2', F_(12, 7))
def grelot(x, y, z, r, m='or'): boule(x, y, z, r, m, nu=F_(12, 8), nv=F_(8, 6)); LOIN or tube([(x+r*1.02*cos(a), y+r*1.02*sin(a), z) for a in np.linspace(0, 2*pi, F_(14, 9))], r*.10, 'or2', 4)
def corne(P, r, m, g=.06): lisr(P, r, m, F_(12, 7), F_(6, 4)); grelot(*P[-1], g)
def fou(x, y, z, s, mm=('v0', 'v2')):   # la tête de fou, dorée : le visage rieur en ronde-bosse, le bonnet à trois cornes, les grelots
    with G.at(x, y, z, sc=s):
        nu, nv = F_(44, 26), F_(34, 20); P = []
        for j in range(nv+1):
            f = pi*j/nv; r = []
            for i in range(nu+1):
                t = -pi/2+pi*2*(i/nu); X, Z = sin(f)*sin(t+pi/2)*-1, cos(f); Y = -sin(f)*cos(t+pi/2) if False else sin(f)*sin(t)
                X = sin(f)*cos(t); a, b = X*.78, Z; d = 1.; av = max(0, -Y); g = lambda cx, cz, sx, sz: math.exp(-((X-cx)/sx)**2-((Z-cz)/sz)**2)*av
                d += .34*g(0, -.06, .13, .22)+.10*g(0, -.18, .17, .10)-.17*(g(.30, .16, .15, .10)+g(-.30, .16, .15, .10))+.12*(g(.32, .33, .22, .07)+g(-.32, .33, .22, .07))+.16*(g(.42, -.16, .19, .16)+g(-.42, -.16, .19, .16))-.20*sum(g(q*.11, -.42+.055*q*q*.45, .09, .055) for q in range(-3, 4))+.11*g(0, -.56, .24, .06)+.24*g(0, -.80, .20, .16)
                r.append((X*.78*d, Y*.80*d, Z*(1.02 if Z > 0 else 1.10)))
            P.append(r)
        nappe(P, 'carton', ferme=False, vers=(0, -1, 0)); [boule(q*.42, -.70, -.16, .15, 'joue', nu=10, nv=7) for q in S2]; [boule(q*.24, -.72, .17, .085, 'blanc', nu=10, nv=7) for q in S2]; [boule(q*.235, -.795, .165, .036, 'fer', nu=8, nv=6) for q in S2]
        for q in S2: corne([(q*.42, 0, .55), (q*.85, -.02, 1.02), (q*1.35, -.05, .92), (q*1.62, -.08, .42)], [.46, .34, .19, .06], mm[q > 0], .13)
        corne([(0, .06, .70), (.05, .02, 1.25), (-.10, -.12, 1.72), (.05, -.42, 1.86)], [.52, .34, .18, .06], 'jaune', .13); tube([(.84*cos(a), .84*sin(a), .44+.03*cos(a*8)) for a in np.linspace(0, 2*pi, F_(40, 22))], .075, 'or', 6)
        for k in range(8): a = k/8*2*pi+.2; m = mm[k % 2]; lisr([(.42*cos(a), .42*sin(a), -.92), (.80*cos(a), .80*sin(a), -1.02), (1.02*cos(a), 1.02*sin(a), -1.32)], [.17, .13, .03], m, F_(8, 5), F_(4, 3)); grelot(1.02*cos(a), 1.02*sin(a), -1.36, .075)
def masque(x, y, z, s, rit):   # un masque de carton peint, qui rit ou qui pleure
    P = []; nu, nv = F_(26, 14), F_(26, 14)
    for j in range(nv+1):
        r = []
        for i in range(nu+1):
            a, b = i/nu*2-1, j/nv*2-1; X, Z = a*math.sqrt(max(0, 1-b*b*.5)), b*math.sqrt(max(0, 1-a*a*.5)); d = math.hypot(X, Z); g = lambda cx, cz, sx, sz: math.exp(-((X-cx)/sx)**2-((Z-cz)/sz)**2); ph = 1 if rit else -1
            Y = -.55*math.sqrt(max(0, 1-d*d*.92))-.26*g(0, .02, .12, .24)+.22*(g(.36, .28, .17, .11)+g(-.36, .28, .17, .11))+.20*sum(g(q*.14, -.42+ph*(.030*q*q-.08), .11, .075) for q in range(-3, 4))-.08*(g(.45, -.10, .2, .16)+g(-.45, -.10, .2, .16)); r.append((x+X*.80*s, y+Y*s, z+Z*s))
        P.append(r)
    nappe(P, 'carton', vers=(0, -1, 0), double=True); [boule(x+q*.36*.8*s, y-.33*s, z+.27*s, .085*s, 'fer', nu=8, nv=6) for q in S2]
def torse(x, y, z0, z1, r, m='or', n2=None):   # la colonne torse, vigne en spirale, base et chapiteau
    lathe(x, y, z0, [(r*1.9, 0), (r*1.9, .10), (r*1.55, .14), (r*1.7, .20), (r*1.35, .27), (r*1.2, .30)], m, F_(28, 14)); lathe(x, y, z1-.36, [(r*1.05, 0), (r*1.25, .04), (r*1.1, .08), (r*1.5, .20), (r*1.95, .28), (r*1.95, .36)], m, F_(28, 14)); H = z1-z0-.62; nz, na = F_(110, 40), F_(24, 12)
    nappe([[(x+r*.20*cos(v*6*pi)+r*(1+.10*cos(3*(a-v*6*pi)))*cos(a), y+r*.20*sin(v*6*pi)+r*(1+.10*cos(3*(a-v*6*pi)))*sin(a), z0+.28+H*v) for a in np.linspace(0, 2*pi, na+1)] for v in np.linspace(0, 1, nz+1)], 'v0' if m == 'or' else m)
    lisr([(x+r*.20*cos(v*6*pi)+r*1.12*cos(v*6*pi+1.1), y+r*.20*sin(v*6*pi)+r*1.12*sin(v*6*pi+1.1), z0+.28+H*v) for v in np.linspace(0, 1, F_(40, 24))], .020, 'or', F_(7, 4), F_(3, 2))
    for v in np.arange(.03, .98, F_(.045, .09)): a = v*6*pi+1.1+(.5 if int(v*100) % 2 else -.5); p = np.array((x+r*.20*cos(v*6*pi)+r*1.12*cos(a), y+r*.20*sin(v*6*pi)+r*1.12*sin(a), z0+.28+H*v)); d = np.array((cos(a), sin(a), .5)); feuille(tuple(p), tuple(d/np.linalg.norm(d)), .10, .07, 'or2' if int(v*200) % 3 else 'v2')
SH, W = 1.1, 4.5
disque = lambda cx, y, cz, r, m: nappe([[(cx+r*k*cos(a), y, cz+r*k*sin(a)) for a in np.linspace(0, 2*pi, 33)] for k in (.001, .3, .6, .85, 1)], m, vers=(0, -1, 0))
def estrade():
    G.objet('estrade'); n = F_(34, 18); p = 9/n   # le plancher, ses planches clouées
    for i in range(n): x = -W+i*p; bx(x+.004, x+p-.004, -2.34, 2.3, SH-.05, SH-.006*R_.random(), ('bois', 'bois1', 'bois2')[int(R_.integers(3))], .006); MOB or [boule(x+p/2+q*.07, y, SH-.004, .010, 'fer', (1, 1, .4), 6, 4) for y in (-2.2, 0, 2.1) for q in S2]
    for x in np.linspace(-W+.1, W-.1, 7):
        for y in (-2.1, 0, 2.1): bx(x-.07, x+.07, y-.07, y+.07, 0, SH-.05, 'bois2', .01)
    bx(-W-.03, W+.03, -2.42, -2.32, SH-.12, SH+.035, 'or', .02); lisr([(x, -2.44, SH-.045) for x in (-W, 0, W)], .022, 'v0', 6, 2)
    for i in range(18):   # la jupe de losanges peints, sous la nappe de velours
        x = -W+i*.5; m = ('v0', 'jaune', 'v2', 'blanc')[i % 4]; pl([(x+.25, -2.335, .04), (x+.5, -2.335, .5), (x+.25, -2.335, .96), (x, -2.335, .5)], m); pl([(x+.25, -2.342, .30), (x+.36, -2.342, .5), (x+.25, -2.342, .70), (x+.14, -2.342, .5)], 'or')
    bx(-W, W, -2.33, -2.30, 0, SH-.05, 'v1', .004); feston(-W, W, SH-.06, .46, -2.42, ('v0', 'v1'), 10); [etoffe(q*W-.02, q*W+.02, .03, SH-.06, 0, 'v1') if False else None for q in S2]
    for q in S2:
        with G.at(q*W, 0, 0, rz=q*pi/2): etoffe(-2.3, 2.3, .06, SH-.05, -.04, 'v0', 14, .035, F_(90, 40), F_(8, 4))
    for i, h in enumerate((.9, .6, .3)): y = -2.62-i*.5+.05; w = 1.15+.10*i; bx(-w, w, y-.27, y+.25, h-.07, h, 'bois1', .012); [bx(q*w-.05, q*w+.05, y-.24, y+.25, 0, h-.07, 'bois2', .01) for q in S2]; bx(-w, w, y-.262, y-.235, h-.09, h-.012, 'or', .008); bx(-w+.05, w-.05, y-.20, y-.18, 0, h-.07, ('v0', 'v2', 'v0')[i], .004)
    for q in S2:   # les deux colonnes torses de l'avant, les deux du fond
        torse(q*4.25, -2.0, SH, SH+5.0, .15); torse(q*4.25, 2.0, SH, SH+5.0, .13); etoffe(2.95 if q > 0 else -4.15, 4.15 if q > 0 else -2.95, SH+.05, SH+4.9, -1.86, 'v0', 6, .085, tire=.55, cote=-1 if q > 0 else 1)
        lisr([(q*4.2, -1.95, SH+2.05), (q*3.92, -2.13, SH+1.90), (q*3.55, -1.95, SH+1.98)], .035, 'or', 8, 6); gland(q*3.90, -2.16, SH+1.86, 1.5)
    # le toit de toile rayée, la grande arche sculptée
    bx(-W-.05, W+.05, -2.18, -1.86, SH+4.98, SH+5.64, 'v0', .02); bx(-W-.12, W+.12, -2.24, -1.82, SH+5.62, SH+5.72, 'or', .02); bx(-W-.08, W+.08, -2.21, -1.85, SH+4.93, SH+5.0, 'or', .015); feston(-W, W, SH+4.96, .62, -2.10, ('v0', 'v2'), 9)
    for x in [q*(2.75+.2*k) for q in S2 for k in range(9)]: boule(x, -2.19, SH+5.31, .042, 'or', nu=8, nv=6)
    pts = lambda r, k: [(r*2.05*cos(a), -2.03, SH+5.70+r*1.35*sin(a)) for a in np.linspace(0, pi, k)]
    A, B_ = pts(1., F_(48, 24)), pts(.80, F_(48, 24)); nappe([[(x, -2.10, z) for x, _, z in A], [(x, -2.10, z) for x, _, z in B_]], 'v0', vers=(0, -1, 0)); nappe([[(x, -2.09, z) for x, _, z in B_], [(x, -2.09, SH+5.70) for x, _, z in B_]], 'nuit', vers=(0, -1, 0)); nappe([[(x, -2.10, z) for x, _, z in A], [(x, -1.94, z) for x, _, z in A]], 'or2', vers=(0, 0, 1)); nappe([[(x, -1.94, z) for x, _, z in A], [(x, -1.94, SH+5.70) for x, _, z in A]], 'v1', vers=(0, 1, 0))
    tube([(x, -2.11, z) for x, _, z in A], .055, 'or', F_(8, 5)); tube([(x, -2.11, z) for x, _, z in B_], .032, 'or', F_(8, 5)); [boule(2.05*.90*cos(a), -2.12, SH+5.70+1.35*.90*sin(a), .055, 'or', nu=9, nv=6) for a in np.linspace(.12, pi-.12, 19)]
    [cer(1.6*.80*cos(a)*u, -2.10, SH+5.74+1.35*.80*sin(a)*u, .028, 'or', 5) for a, u in ((.35, .9), (.7, .62), (1.05, .93), (2.1, .9), (2.5, .66), (2.8, .92), (.25, .5), (2.95, .45))]
    fou(0, -2.22, SH+6.69, .50)
    for q in S2:
        for k in range(3): x = q*(2.35+k*.72); h = .82-.2*k; volute(x, -2.05, SH+5.72+h*.45, q, h*.62, 'or', .05); feuille((x+q*.1, -2.06, SH+5.74), (q*.5, -.2, .85), .5-.1*k, .22, 'or2', .2)
        masque(q*4.28, -2.02, SH+6.20, .40, q > 0); [corne([(q*4.28+a*.2, -1.95, SH+6.44), (q*4.28+a*.45, -1.98, SH+6.76), (q*4.28+a*.72, -2.02, SH+6.54)], [.13, .08, .02], ('v0', 'v2')[a > 0], .045) for a in S2]
    # le décor de toile : Paris, ses maisons à pignons, la nuit, la lune et le soleil
    nappe([[(x, 2.16, z) for x in (-4.2, 4.2)] for z in (SH, SH+5.0)], 'nuit', vers=(0, -1, 0)); nappe([[(x, 2.20, z) for x in (-4.4, 4.4)] for z in (0.05, SH+5.1)], 'bois2', vers=(0, 1, 0)); bx(-4.4, 4.4, 1.9, 2.1, SH+4.9, SH+5.1, 'or2', .02)
    for i in range(F_(60, 30)): cer(-4.0+8*R_.random(), 2.15, SH+2.7+2.1*R_.random(), .015+.03*R_.random(), 'jaune', 5)
    x = -4.2; k = 0
    while x < 4.1:
        w = .55+.5*R_.random(); h = 1.3+1.2*R_.random()+.5*abs(x)/4; w = min(w, 4.2-x); m = ('mur0', 'mur1', 'mur2')[k % 3]; y = 2.10-.05*(k % 3); c = x+w/2; pl([(x, y, SH), (x+w, y, SH), (x+w, y, SH+h), (c, y, SH+h+w*.8), (x, y, SH+h)], m); tm = ('toit', 'toit2')[k % 2]
        for a, b in (((x-.05, SH+h-.05), (c, SH+h+w*.85)), ((c, SH+h+w*.85), (x+w+.05, SH+h-.05))): lisr([(a[0], y-.02, a[1]), ((a[0]+b[0])/2, y-.02, (a[1]+b[1])/2), (b[0], y-.02, b[1])], .045, tm, 6, 2)
        for r in range(int(h/.42)):
            for q in (-.24, .24): X, Z = c+q*w, SH+.25+r*.42; pl([(X-.07, y-.006, Z-.11), (X+.07, y-.006, Z-.11), (X+.07, y-.006, Z+.08), (X, y-.006, Z+.13), (X-.07, y-.006, Z+.08)], 'jaune' if R_.random() < .45 else 'nuit2')
        for z in np.arange(.46, h, .42): bx(x, x+w, y-.016, y-.003, SH+z-.014, SH+z+.014, 'bois2', .003)
        x += w+.01; k += 1
    disque(-2.4, 2.12, SH+4.05, .42, 'blanc'); tube([(-2.4+.42*cos(a), 2.11, SH+4.05+.42*sin(a)) for a in np.linspace(0, 2*pi, 30)], .022, 'or', 5); [cer(-2.4+a, 2.112, SH+4.05+b, r, 'mur1', 10) for a, b, r in ((-.14, .1, .06), (.14, .1, .06), (.02, -.16, .09))]
    disque(2.4, 2.12, SH+4.0, .36, 'jaune'); [pl([(2.4+.40*cos(a-.09), 2.115, SH+4+.40*sin(a-.09)), (2.4+.40*cos(a+.09), 2.115, SH+4+.40*sin(a+.09)), (2.4+(.66 if j % 2 else .56)*cos(a+.05*(j % 2)), 2.115, SH+4+(.66 if j % 2 else .56)*sin(a+.05*(j % 2)))], 'jaune') for j, a in enumerate(np.arange(20)*2*pi/20)]; [cer(2.4+a, 2.112, SH+4+b, r, 'or2', 10) for a, b, r in ((-.12, .08, .05), (.12, .08, .05), (0, -.14, .08))]
    for x in [q*(1.5+.42*k) for q in S2 for k in range(7)]: lathe(x, -2.24, SH+.03, [(.07, 0), (.075, .012), (.03, .02), (.026, .035), (.026, .13), (0, .135)], 'blanc', F_(10, 6)); nappe([[(x+r*cos(a), -2.32+.10-r*sin(a)*.5-.04, SH+.03+h) for a in np.linspace(pi, 2*pi, 9)][::1] for r, h in ((.05, 0), (.13, .10), (.15, .17))], 'or', double=True)   # la rampe : une bougie dans sa coquille
def mat_():
    G.objet('mat'); lathe(0, 0, 0, [(1.05, 0), (1.05, .12), (.95, .16), (.95, .30), (.80, .36), (.70, .42), (.72, .55), (.58, .62), (.46, .95), (.50, 1.05), (.40, 1.12), (.30, 1.5), (.33, 1.56), (.24, 1.62)], 'bois', F_(8, 8), L=9)
    for k in range(8): a = (k+.5)*pi/4; c, s = cos(a), sin(a); boule(.92*c, .92*s, .23, .05, 'or', nu=8, nv=6); feuille((.60*c, .60*s, .56), (c*.35, s*.35, .9), .42, .20, 'or', .15)
    for k in range(4):
        a = k*pi/2; 
        with G.at(0, 0, .80, rz=a): masque(0, -.40, .16, .36, k % 2 == 0)
    nz, na = F_(260, 90), F_(20, 10); H = 14; R = lambda v: .20-.07*v
    for m, d in (('v0', 0), ('blanc', pi*2/3), ('v2', pi*4/3)): nappe([[(R(v)*cos(a+v*30+d), R(v)*sin(a+v*30+d), 1.5+(H-1.5)*v) for a in np.linspace(0, 2*pi/3, na//3+1)] for v in np.linspace(0, 1, nz+1)], m)
    lisr([(R(v)*1.04*cos(v*30), R(v)*1.04*sin(v*30), 1.5+(H-1.5)*v) for v in np.linspace(0, 1, F_(90, 40))], .016, 'or', 5, F_(3, 2))
    for z, r in ((13.55, .78), (12.6, .46)):
        tube([(r*cos(a), r*sin(a), z) for a in np.linspace(0, 2*pi, F_(48, 24))], .04, 'or', 7); [lisr([(.14*cos(a), .14*sin(a), z-.35), (r*.6*cos(a), r*.6*sin(a), z-.32), (r*cos(a), r*sin(a), z)], .022, 'fer', 6, 5) for a in np.arange(6)*pi/3]
        for k in range(F_(16, 12)): a = k/F_(16, 12)*2*pi; tube([(r*cos(a), r*sin(a), z), (r*cos(a), r*sin(a), z-.13)], .007, 'fer', 4); grelot(r*cos(a), r*sin(a), z-.19, .062)
    lathe(0, 0, H-.05, [(.16, 0), (.26, .06), (.20, .14), (.10, .20), (.10, .28)], 'or', F_(18, 10)); fou(0, 0, H+.98, .50)
    for q in S2: lisr([(q*.2, 0, 13.2), (q*.7, .1, 12.3), (q*.45, .2, 11.2), (q*.95, .05, 10.0), (q*.7, 0, 9.2)], [.05, .06, .06, .05, .01], ('v0', 'jaune')[q > 0], 6, 6)
def torche():
    G.objet('torche'); lisr([(0, 0, 0), (0, 0, 1.2), (0, 0, 2.12)], .026, 'fer', F_(8, 6), 2); lisr([(.036*cos(v*40), .036*sin(v*40), .25+1.6*v) for v in np.linspace(0, 1, F_(60, 30))], .009, 'fer2', 4, 2)
    for k in range(3): a = k*2*pi/3; c, s = cos(a), sin(a); lisr([(0, 0, .55), (.16*c, .16*s, .42), (.30*c, .30*s, .10), (.42*c, .42*s, .03), (.40*c, .40*s, .10)], [.018, .018, .017, .015, .010], 'fer', 6, F_(7, 4))
    for z, r in ((2.14, .10), (2.30, .17), (2.46, .21)): tube([(r*cos(a), r*sin(a), z) for a in np.linspace(0, 2*pi, F_(24, 14))], .014, 'fer', 5)
    for k in range(F_(10, 7)): a = k/F_(10, 7)*2*pi; c, s = cos(a), sin(a); lisr([(.02*c, .02*s, 2.08), (.11*c, .11*s, 2.15), (.18*c, .18*s, 2.32), (.215*c, .215*s, 2.47), (.27*c, .27*s, 2.56), (.255*c, .255*s, 2.62)], [.010, .011, .010, .010, .008, .005], 'fer', 5, F_(5, 3))
    for k in range(7): a = k*2.4; r = .03+.09*(k % 3)/2; tube([(r*cos(a), r*sin(a), 2.16), (r*1.3*cos(a+.5), r*1.3*sin(a+.5), 2.50+.05*(k % 3))], [.042, .034], 'buche', F_(8, 5))
def fanion():   # blanc : chaque exemplaire prend sa couleur dans le jeu ; l'or reste or (objet « fanion_or »)
    n = 6; P = [[(a*(1-v*.92)*.30, .035*sin(v*3+a*2), -v*.60) for a in np.linspace(-1, 1, n+1)] for v in np.linspace(0, 1, 8)]; G.objet('fanion'); nappe(P, 'blanc', vers=(0, -1, 0), double=True)
    G.objet('fanion_or'); tube([P[0][0], P[3][0], P[-1][0]], .012, 'or', 4); tube([P[0][-1], P[3][-1], P[-1][-1]], .012, 'or', 4); boule(0, .0, -.63, .032, 'or', nu=8, nv=6); [cer(0, q*.012, -.19, .065, 'or', 8) for q in (-1, 1)]; tube([(-.34, 0, 0), (.34, 0, 0)], .010, 'fer2', 4)
def lampion():
    G.objet('i_lampion'); nz, na = F_(46, 26), F_(24, 14); nappe([[((.165*sin(pi*(.12+.76*v))+.010*abs(sin(v*pi*11)))*cos(a), (.165*sin(pi*(.12+.76*v))+.010*abs(sin(v*pi*11)))*sin(a), -.36*v) for a in np.linspace(0, 2*pi, na+1)] for v in np.linspace(0, 1, nz+1)], 'blanc')
    G.objet('lampion_or'); lathe(0, 0, -.012, [(.066, 0), (.068, .02), (.03, .03), (.012, .06)], 'or', 12); lathe(0, 0, -.385, [(.02, 0), (.066, .012), (.066, .03)], 'or', 12); lathe(0, 0, -.56, [(.026, 0), (.028, .05), (.012, .15), (.010, .18)], 'v0', 10); boule(0, 0, -.40, .02, 'or', nu=8, nv=6)
def oriflamme():
    G.objet('hampe'); lisr([(0, 0, 0), (0, 0, 4), (0, 0, 7.6)], [.075, .065, .05], 'bois', F_(12, 7), 2); lisr([(.078*cos(v*36), .078*sin(v*36), .4+6.8*v) for v in np.linspace(0, 1, F_(80, 40))], .012, 'or', 4, 2); lathe(0, 0, 0, [(.42, 0), (.42, .07), (.30, .12), (.16, .20), (.13, .42), (.09, .5)], 'fer', F_(18, 10)); lathe(0, 0, 7.55, [(.05, 0), (.11, .05), (.07, .12), (.05, .16), (.09, .30), (.04, .46), (0, .66)], 'or', F_(14, 8)); lisr([(-.10, -.1, 7.2), (.72, -.1, 7.2), (1.54, -.1, 7.2)], .032, 'or', 8, 2); [boule(x, -.1, 7.2, .06, 'or', nu=10, nv=7) for x in (-.12, 1.56)]
    for k, (f, g) in enumerate((('v0', 'or'), ('bleu', 'blanc'), ('v2', 'jaune'), ('nuit', 'or'))):   # l'étoffe (brodée des deux côtés), sa queue d'aronde, sa bordure, son emblème
        G.objet(f'drap{k}'); W_, H_ = 1.44, 3.4; nu, nv = F_(20, 10), F_(40, 18); bas = lambda u: H_-.62*(1-abs(2*u-1)); nappe([[(u*W_, 0, -v*bas(u)) for u in np.linspace(0, 1, nu+1)] for v in np.linspace(0, 1, nv+1)], f, double=True, vers=(0, -1, 0))
        for q in (-1, 1):
            y = q*.008; [nappe([[(x_+a, y, -v*bas((x_+a*.5)/W_)) for a in (0, w_)] for v in np.linspace(0, 1, nv+1)], g, double=True) for x_, w_ in ((.03, .05), (W_-.08, .05))]; nappe([[(u*W_, y, -bas(u)+z) for u in np.linspace(.02, .98, nu+1)] for z in (.03, .10)], g, double=True); nappe([[(u*W_, y, z) for u in (.02, .98)] for z in (-.06, -.12)], g, double=True); c = W_/2; Z = -1.25; y = q*.012
            if k == 0: [pl([(c+.44*cos(a-.13), y, Z+.44*sin(a-.13)), (c+.44*cos(a+.13), y, Z+.44*sin(a+.13)), (c+(.62 if j % 2 else .54)*cos(a), y, Z+(.62 if j % 2 else .54)*sin(a))][::-q], g) for j, a in enumerate(np.arange(16)*pi/8)]; pl([(c+.38*cos(a), y, Z+.38*sin(a)) for a in np.arange(26)*2*pi/26][::-q], g); [pl([(c+a_+.05*cos(a), y*1.4, Z+b_+.05*sin(a)) for a in np.arange(9)*2*pi/9][::-q], f) for a_, b_ in ((-.13, .08), (.13, .08))]; pl([(c-.2, y*1.4, Z-.08), (c, y*1.4, Z-.24), (c+.2, y*1.4, Z-.08), (c, y*1.4, Z-.15)][::q], f)
            elif k == 1: [pl([(c+a_, y, Z+b_+.24*s), (c+a_-.09*s, y, Z+b_), (c+a_, y, Z+b_-.16*s), (c+a_+.09*s, y, Z+b_)][::q], g) for a_, b_, s in ((0, .24, 1.3), (-.26, .02, .8), (.26, .02, .8), (-.36, -.52, .7), (.36, -.52, .7), (0, -.62, .9))]; pl([(c-.32, y, Z-.16), (c+.32, y, Z-.16), (c+.32, y, Z-.09), (c-.32, y, Z-.09)][::q], g)
            elif k == 2: [pl([(c+(i+(j % 2)*.5-1)*.42, y, Z+.5-j*.36+.17), (c+(i+(j % 2)*.5-1)*.42-.15, y, Z+.5-j*.36), (c+(i+(j % 2)*.5-1)*.42, y, Z+.5-j*.36-.17), (c+(i+(j % 2)*.5-1)*.42+.15, y, Z+.5-j*.36)][::q], g) for j in range(5) for i in range(3-(j % 2))]
            else: pl([(c+.42*cos(a), y, Z+.42*sin(a)) for a in np.linspace(.9, 2*pi-.9, 20)][::-q]+[(c+.12+.30*cos(a), y, Z+.30*sin(a)) for a in np.linspace(2*pi-1.2, 1.2, 14)][::-q] if False else [(c-.05+.44*cos(a), y, Z+.44*sin(a)) for a in np.arange(24)*2*pi/24][::-q], g); pl([(c+.13+.36*cos(a), y*1.4, Z+.06+.36*sin(a)) for a in np.arange(24)*2*pi/24][::-q], f); [pl([(c+a_+.085*(1 if j % 2 else .4)*cos(j*pi/5), y*1.8, Z+b_+.085*(1 if j % 2 else .4)*sin(j*pi/5)) for j in range(10)][::-q], g) for a_, b_ in ((.22, .16), (.42, -.12), (-.40, -.72), (.30, -.80), (.36, .72), (-.42, .66))]
estrade(); mat_(); torche(); fanion(); lampion(); oriflamme()
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/fous.pkl'; PLAT = ('i_', 'drap', 'fanion', 'lampion'); plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .72), L=np.zeros((len(D0[n]['V']), 3)))
    if MOB: A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith(PLAT) else copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            if n.startswith(PLAT): plat(n); continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); me = bpy.data.meshes.new('fond'); me.from_pydata([(-9, -9, -.01), (9, -9, -.01), (9, 9, -.01), (-9, 9, -.01)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.02).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/fous{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

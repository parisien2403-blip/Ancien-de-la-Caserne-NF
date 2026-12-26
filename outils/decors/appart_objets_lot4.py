# Noël : le grand sapin et la crèche
mt('terreau', '#33241a', .1, .9); mt('verS', '#4d6b3a', .08, .85)
# ---- le grand sapin
for n, c in dict(sa0='#1f5230', sa1='#2a6638', sa2='#183f26', sa3='#3a7a44', ecorce='#5b4028', cachR='#a8242a', cachO='#d9a63e', bR='#c81f28', bO='#e2ab3a', bB='#2652b8', bA='#e3e6ee', bV='#8a2cb8', papR='#b51f2c', papV='#1f6a44', papB='#2f56a8', rubO='#e6bd55', rubB='#f1ead8', etoI='#ffd96a').items(): mt(n, c, 1.3 if n[0] == 'b' else .9 if n[:3] in ('rub', 'cac') else .12, .10 if n[0] == 'b' else .3 if n[:3] in ('rub', 'cac') else .7, .55 if n[0] == 'b' else .8 if n in ('cachO', 'rubO') else 0, emit=1.1 if n == 'etoI' else 0)
G.objet('sapin'); lathe(0, 0, 0, [(.150, 0), (.160, .01), (.195, .26), (.200, .28), (.190, .28), (.180, .24), (0, .24)], 'cachR', 40, L=9, ferme=False); [tube([(R_*math.cos(a), R_*math.sin(a), zz) for a in np.linspace(0, 2*pi, 44)], .006, 'cachO', 8) for R_, zz in ((.158, .012), (.198, .278))]; tube([(0, 0, .2), (.004, 0, 1.2), (0, 0, 2.32)], [.045, .028, .008], 'ecorce', 12, L=.2)
nappe([[(.182*k*math.cos(a), .182*k*math.sin(a), .235+.01*math.sin(5*a)*k) for a in np.arange(24)*2*pi/24] for k in (1, .5, .02)], 'terreau', ferme=True, vers=(0, 0, 1), L=9)
BO = []   # les bouts de branches, pour y pendre les boules
def rameau(p, d, l, m, w):   # un rameau : trois peignes d'aiguilles autour de la tige
    d = d/np.linalg.norm(d); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u)+1e-9; v = np.cross(u, d); n = max(5, int(l/fi(.0150, .028))); V = []; F = []; W_ = fi(.0040, .0068)
    for r_, (e, f) in enumerate(((u, .06), (-u, .06), (v, 0), (u*.7+v*.7, 0), (-u*.7+v*.7, 0))[:fi(4, 3)]):
        for i in range(n): t = (i+.35*(r_ % 3)/1.)/n; q = p+d*l*t; ll = w*(1-.55*t**2); b = len(V); V += [q-d*W_, q+d*W_, q+e*ll+d*ll*.75-np.array([0, 0, 1.])*ll*f]; F.append((b, b+1, b+2))
    G.add(V, [np.array(F)], m, L=9)
    tube([p, p+d*l], [.0028, .0012], 'ecorce', 3) if not LEGER else 0
ET = [(.50, .74, 15), (.68, .70, 15), (.86, .64, 14), (1.03, .575, 13), (1.20, .51, 12), (1.36, .445, 11), (1.52, .38, 10), (1.67, .315, 9), (1.81, .25, 8), (1.94, .19, 7), (2.06, .135, 6), (2.17, .085, 5)]
for j, (h, R_, nb) in enumerate(ET):
    for i in range(nb):
        a = (i+.5*(j % 2))*2*pi/nb+RN.normal(0, .07); l = R_*RN.uniform(.90, 1.05); ch = .10+.16*(1-j/11); D_ = np.array([math.cos(a), math.sin(a), 0]); f = lambda t: np.array([0, 0, h+.10*R_])+D_*l*t+np.array([0, 0, -ch*t+.13*R_*t**3]); m = ('sa0', 'sa1', 'sa2')[(i+j) % 3]; Pb = [f(t) for t in np.linspace(0, 1, 5)]; tube(Pb, np.linspace(.0085*(1-j/16), .002, 5), 'ecorce', 5); BO.append((f(.86), j, a)); nr = max(3, int(l/fi(.064, .080))); n_ = np.cross(D_, (0, 0, 1.))
        for t in np.linspace(.22, .96, nr):
            for s in S2: q = f(t); rameau(q, D_*.80+n_*s*(1.0-.45*t)+np.array([0, 0, -.10]), l*(.40-.26*t)+.035, ('sa3' if t > .8 else m), .030)
        rameau(f(.10), f(1)-f(.10), np.linalg.norm(f(1)-f(.10)), m, .031); rameau(f(.97), D_+np.array([0, 0, -.02]), .055, 'sa3', .028)
rameau(np.array([0, 0, 2.18]), np.array([0, 0, 1.]), .16, 'sa1', .030)
r = np.random.default_rng(12)
for i, (q, j, a) in enumerate(BO):   # les boules, leur culot doré ; des nœuds rouges
    if i % 5 in (0, 2) or (i % 5 == 4 and j < 6): R_ = .036-.0011*j+r.uniform(-.003, .004); m = ('bR', 'bO', 'bB', 'bA', 'bV')[int(r.integers(5))]; X, Y, Z = q[0], q[1], q[2]-.030-R_; tube([(X, Y, Z+R_+.030), (X, Y, Z+R_)], .0007, 'cachO', 4); lathe(X, Y, Z+R_-.003, [(.0085, 0), (.0085, .009), (0, .010)], 'cachO', 10, L=9); boule(X, Y, Z, R_, m, nu=16, nv=10); i % 10 == 0 and tube([(X+R_*1.004*math.cos(t), Y+R_*1.004*math.sin(t), Z) for t in np.linspace(0, 2*pi, 22)], .0016, 'cachO', 4)
    elif i % 5 == 1 and j < 9: X, Y, Z = q[0]*1.02, q[1]*1.02, q[2]+.012; ca, sa = math.cos(a), math.sin(a); [lisr([(X, Y, Z), (X-sa*s*.022, Y+ca*s*.022, Z+.016), (X-sa*s*.030, Y+ca*s*.030, Z-.002), (X, Y, Z)], [.003, .0055, .0055, .003], 'cachR', 6, 4) for s in S2]; [lisr([(X, Y, Z), (X-sa*s*.012+ca*.006, Y+ca*s*.012+sa*.006, Z-.026), (X-sa*s*.020+ca*.004, Y+ca*s*.020+sa*.004, Z-.05)], [.0035, .0045, .0055], 'cachR', 5, 3) for s in S2]; boule(X+ca*.004, Y+sa*.004, Z, .0055, 'cachR', nu=8, nv=5)
def spi(t, tours=6.0, ph=0.): z = .42+1.70*t; R_ = np.interp(z, [e[0]-.10 for e in ET], [e[1]*1.0 for e in ET]); a = ph+t*2*pi*tours; w = .5+.5*math.cos(t*2*pi*tours*5); return np.array([math.cos(a)*(R_*.94), math.sin(a)*(R_*.94), z-.030*w+.02])
N_g = fi(560, 300); Pg = np.array([spi(t) for t in np.linspace(0, 1, N_g)]); V = []; F = []; r = np.random.default_rng(2)   # (la guirlande argentée-dorée : des milliers de brins)
for i in range(N_g):
    for k in range(fi(9, 6)): d = r.normal(size=3); d /= np.linalg.norm(d); e = np.cross(d, r.normal(size=3)); e /= np.linalg.norm(e); q = Pg[i]+r.normal(0, .003, 3); b = len(V); V += [q-e*.0016, q+e*.0016, q+d*.021]; F.append((b, b+1, b+2))
G.add(V, [np.array(F)], 'rubO', L=9)
for k in (0, 1):   # l'étoile à cinq branches, bombée, des deux côtés
    P = [((.115 if i % 2 == 0 else .046)*math.sin(i*pi/5), 0, 2.40+(.115 if i % 2 == 0 else .046)*math.cos(i*pi/5)) for i in range(10)]; V = [(0, (-.024, .024)[k], 2.40)]+P; [G.add([V[0], V[1+i], V[1+(i+1) % 10]], [np.array([[0, 1, 2]] if k else [[0, 2, 1]])], ('rubO', 'etoI')[0], L=9) for i in range(10)]
lathe(0, 0, 2.27, [(.014, 0), (.012, .04), (.006, .05)], 'rubO', 12, L=9)
def cadeau(x, y, a, w, d, h, m, ru):   # un paquet : le ruban en croix, le nœud à boucles
    with G.at(x, y, 0, rz=a):
        bx(-w/2, w/2, -d/2, d/2, .001, h, m, .003, L=.05); e = .011; bx(-e, e, -d/2-.0012, d/2+.0012, .001, h+.0012, ru, .0008, L=.05); bx(-w/2-.0012, w/2+.0012, -e, e, .001, h+.0012, ru, .0008, L=.05)
        for k in range(6): b = k*pi/3+.3; c_, s_ = math.cos(b), math.sin(b); n_ = (-s_*.008, c_*.008); P = courbe([(0, 0, h+.004), (c_*.030, s_*.030, h+.030), (c_*.046, s_*.046, h+.018), (c_*.024, s_*.024, h+.006), (0, 0, h+.004)], 4); nappe([[(p[0]+n_[0]*q, p[1]+n_[1]*q, p[2]) for q in (-1, 1)] for p in P], ru, L=9, vers=(0, 0, 1))
        boule(0, 0, h+.010, .009, ru, nu=10, nv=6)
cadeau(-.34, -.36, .3, .26, .19, .13, 'papR', 'rubO'); cadeau(.30, -.40, -.35, .20, .20, .20, 'papV', 'rubO'); cadeau(.02, -.50, .08, .30, .16, .075, 'papB', 'rubB'); cadeau(.32, -.13, .6, .17, .14, .10, 'papR', 'rubB'); cadeau(-.40, -.08, -.5, .16, .22, .16, 'papB', 'rubO')
# ---- la crèche : l'étable de bois brut, le toit de chaume, les santons, le bœuf et l'âne
for n, c in dict(bru='#6d4a2a', bruF='#4c321c', bruC='#8b6540', ch0='#c9a354', ch1='#b08a40', ch2='#dbbd74', ch3='#8f6e32', san='#ecc7a6', sanJ='#e2a586', bleu='#2f55a8', bleuF='#234080', blan='#f2ecdd', brunJ='#7a4a28', brunJ2='#a87a4a', chM='#4b2c18', chJ='#3a2718', bo0='#8a5f3c', bo1='#e4d3b8', an0='#827d78', an1='#d8d2c8', an2='#4a4643', cor='#d9cba4', rouS='#9c2f28', verS='#4d6b3a', mousse='#5b7a36', oeN='#15100d').items(): mt(n, c, .08, .85, **(dict(tex='bois') if n[:3] == 'bru' else {}))
G.objet('creche'); bx(-.42, .42, -.27, .26, 0, .024, 'bruF', .005, L=.08); r = np.random.default_rng(8)
def brins(n, x0, x1, y0, y1, z, ms, l=.05): 
    for m in ms:
        V = []; F = []
        for i in range(n//len(ms)): p = np.array([r.uniform(x0, x1), r.uniform(y0, y1), z+r.uniform(0, .010)]); a = r.uniform(0, 2*pi); d = np.array([math.cos(a), math.sin(a), r.normal(0, .16)])*l*r.uniform(.5, 1.1)/2; e = np.array([-math.sin(a), math.cos(a), 0])*fi(.0011, .0022); b = len(V); V += [p-d-e, p-d+e, p+d+e, p+d-e]; F.append((b, b+3, b+2, b+1))
        G.add(V, [np.array(F)], m, L=9)
nappe([[(x, y, .026+.006*math.sin(x*31+y*17)*math.cos(y*41)) for x in np.linspace(-.40, .40, 18)] for y in np.linspace(-.255, .245, 12)], 'ch1', vers=(0, 0, 1), L=9); brins(fi(1700, 600), -.40, .40, -.255, .24, .030, ('ch0', 'ch2', 'ch1', 'ch3'))
def rondin(p, q, R_, m='bru'): d = np.array(q, float)-np.array(p, float); tournage(p, q, [(R_*.85, 0), (R_, .02), (R_*1.05, .3), (R_*.93, .6), (R_*1.02, .85), (R_*.9, 1)], m, 12)
for x in (-.37, .37): rondin((x, -.215, .02), (x, -.21, .50), .020); rondin((x, .22, .02), (x, .22, .50), .020); rondin((x, -.25, .50), (x, .25, .505), .017, 'bruF'); [rondin((x, -.21+k*.12, .40), (x, -.21+k*.02, .49), .010, 'bruC') for k in (1,)]
rondin((-.42, -.215, .505), (.42, -.215, .505), .019); rondin((-.42, .22, .505), (.42, .22, .505), .019)
for i in range(11): x = -.355+i*.071; bx(x-.0335, x+.0335, .215+.004*math.sin(i*2.1), .228+.004*math.sin(i*2.1), .024, .52+.012*math.sin(i*1.7), ('bru', 'bruF', 'bruC')[i % 3], .003, L=.06)
for s in S2: [bx(min(s*.366, s*.378), max(s*.366, s*.378), -.02+k*.078, .052+k*.078, .024, .30+.02*math.sin(k*2), ('bruF', 'bru')[k % 2], .003, L=.06) for k in range(3)]
for x in (-.40, 0, .40): [rondin((x, s*.29, .475), (x, 0, .700), .013, 'bruF') for s in S2]
rondin((-.46, 0, .705), (.46, 0, .705), .014)
nx = fi(46, 22)
for s in S2:   # le chaume : des bottes en quatre rangs qui se recouvrent
    nappe([[(x, s*(.305*(1-t)), .478+.232*t) for x in np.linspace(-.45, .45, 5)] for t in (0, 1)], 'ch3', vers=(0, s, 1), L=.2)
    for k in range(4):
        for m in ('ch0', 'ch1', 'ch2', 'ch3'):
            V = []; F = []
            for i in range(fi(210, 90)): t0 = .16+.25*k+r.uniform(-.02, .10); t1 = t0-.30-r.uniform(0, .05); x = r.uniform(-.465, .465); e = r.uniform(.002, .020)+.004*k; P = lambda t, x: np.array([x, s*(.305*(1-t)+e*.6), .478+.232*t+e*.8]); a, b_ = P(min(t0, 1.02), x), P(t1, x+r.normal(0, .010)); w = fi(.0017, .0034); b = len(V); V += [a-[w, 0, 0], a+[w, 0, 0], b_+[w, 0, 0], b_-[w, 0, 0]]; F.append((b, b+1, b+2, b+3) if s < 0 else (b, b+3, b+2, b+1))
            G.add(V, [np.array(F)], m, L=9)
[tournage((-.47+i*.047, 0, .714), (-.47+(i+1)*.047, 0, .714), [(.016, 0), (.022, .5), (.016, 1)], ('ch0', 'ch1')[i % 2], 12) for i in range(20)]
[tube([(x, y, z) for y, z in ((-.30, .492), (0, .735), (.30, .492))], .0035, 'bruF', 5) for x in (-.28, .28)]
def santon(x, y, h, robe, manteau, rz=0, tete='san', cheveu='chM', voile=None, barbe=0, bras='joints', incl=0., baton=0, genou=0):
    H = h; nu = fi(46, 24); A = np.arange(nu)*2*pi/nu
    with G.at(x, y, .032, rz=rz):
        pr = [(0, .30), (.06, .285), (.30, .235), (.52, .185), (.62, .175), (.74, .195), (.80, .165), (.835, .075), (.86, .062)]; k_ = H
        nappe([[(R_*k_*.62*math.cos(a)*(1+(.12*math.sin(8*a+1)+.06*math.sin(13*a))*max(0, 1-z/.62)), R_*k_*.52*math.sin(a)*(1+(.12*math.sin(8*a+1)+.06*math.sin(13*a))*max(0, 1-z/.62))-incl*k_*z*z*.4, z*k_) for a in A] for z, R_ in pr], robe, ferme=True, L=9, vers='dehors')
        if manteau: nm = fi(30, 16); nappe([[(R_*k_*.66*math.cos(a)*(1+.10*math.sin(9*a)*max(0, 1-z/.7)), R_*k_*.58*math.sin(a)*(1+.10*math.sin(9*a)*max(0, 1-z/.7))-incl*k_*z*z*.4, z*k_) for a in np.linspace(-.62-.35*(z < .7), pi+.62+.35*(z < .7), nm)] for z, R_ in [(.015, .32), (.30, .262), (.52, .215), (.66, .205), (.76, .212), (.815, .180), (.85, .085)]], manteau, L=9, vers='dehors')
        T_ = (0, -incl*k_*.42, .925*k_); boule(*T_, .072*k_, tete, (.88, .95, 1.10), 18, 12); boule(T_[0], T_[1]-.066*k_, T_[2]-.012*k_, .013*k_, tete, (.8, 1.1, 1.3), 8, 5); [boule(T_[0]+s*.026*k_, T_[1]-.0635*k_, T_[2]+.012*k_, .0065*k_, 'oeN', (1, .5, 1.1), 7, 5) for s in S2]; [boule(T_[0]+s*.035*k_, T_[1]-.052*k_, T_[2]-.022*k_, .014*k_, 'sanJ', (1, .4, .8), 8, 5) for s in S2]; boule(T_[0], T_[1]-.063*k_, T_[2]-.036*k_, .010*k_, 'rouS', (1.2, .4, .4), 8, 4)
        nappe([[(T_[0]+.069*k_*math.cos(q)*math.cos(p), T_[1]+.006*k_+.074*k_*math.sin(q)*math.cos(p), T_[2]+.012*k_+.078*k_*math.sin(p)-.055*k_*(math.sin(q) > -.2)*(1-math.sin(p))) for q in np.arange(20)*2*pi/20] for p in np.linspace(.35, pi/2, 5)], cheveu, ferme=True, vers='dehors', L=9)
        if voile: nappe([[(T_[0]+rr*k_*math.cos(q), T_[1]*(1-.3*(zz < .86))+.010*k_+rr*k_*1.02*math.sin(q), zz*k_) for q in np.linspace(-.72, pi+.72, 20)] for zz, rr in ((.60, .135), (.72, .128), (.82, .108), (.90, .088), (.955, .082), (1.0, .060), (1.022, .024), (1.026, .002))], voile, L=9, vers='dehors')
        if barbe: [lisr([(T_[0]+dx*k_, T_[1]-.052*k_, T_[2]-.030*k_), (T_[0]+dx*.8*k_, T_[1]-.072*k_, T_[2]-.065*k_), (T_[0]+dx*.4*k_, T_[1]-.066*k_, T_[2]-.115*k_)], [.014*k_, .017*k_, .004*k_], cheveu, 7, 4) for dx in (-.038, -.018, 0, .018, .038)]
        for s in S2:
            E = (s*.022*k_, -.130*k_-incl*.1*k_, .60*k_) if bras == 'joints' or s < 0 else (s*.17*k_, -.13*k_, .60*k_); lisr([(s*.105*k_, -incl*k_*.25, .775*k_), (s*.150*k_, -.045*k_, .64*k_), E], [.040*k_, .044*k_, .036*k_], manteau or robe, 10, 5); boule(E[0]*.9, E[1]-.018*k_, E[2]+.014*k_, .021*k_, tete, (.9, 1.2, 1), 9, 6)
        if baton: tube([(.17*k_, -.15*k_, 0), (.17*k_, -.15*k_, .95*k_), *[(.17*k_-.035*k_+.035*k_*math.cos(t), -.15*k_, .95*k_+.035*k_*math.sin(t)) for t in np.linspace(.3, 3.6, 8)]], .009*k_, 'bruF', 7)
santon(-.125, .010, .165, 'blan', 'bleu', .55, voile='bleu', incl=.32); santon(.125, .020, .205, 'brunJ2', 'brunJ', -.50, cheveu='chJ', barbe=1, bras='baton', incl=.12, baton=1)
santon(-.295, -.150, .165, 'verS', 'brunJ', .95, cheveu='chJ', incl=.12); santon(.300, -.155, .160, 'rouS', 'blan', -.95, cheveu='chM', voile=None, incl=.10)
for sx in S2: rondin((-.055, sx*.034-.075, .032), (-.055, -sx*.040-.075, .100), .0045, 'bruF'); rondin((.055, sx*.034-.075, .032), (.055, -sx*.040-.075, .100), .0045, 'bruF')
nappe([[(x, -.075+yy, zz) for x in np.linspace(-.070, .070, 3)] for yy, zz in ((-.042, .098), (-.020, .066), (.020, .066), (.042, .098))], 'bruC', vers=(0, 0, 1), L=9); nappe([[(x, -.075+yy*1.06, zz-.004) for x in np.linspace(-.070, .070, 3)] for yy, zz in ((-.042, .100), (-.020, .066), (.020, .066), (.042, .100))], 'bru', vers=(0, 0, -1), L=9)
brins(fi(420, 140), -.066, .066, -.108, -.042, .084, ('ch0', 'ch2'), .035); lisr([(-.040, -.075, .102), (-.010, -.075, .106), (.030, -.075, .100)], [.016, .020, .012], 'blan', 14, 5); [tube([(-.030+i*.013, -.075-.021*math.cos(a), .104+.021*math.sin(a)) for a in np.linspace(.2, pi-.2, 9)], .0012, 'cor', 4) for i in range(5)]; boule(-.056, -.077, .110, .0155, 'san', nu=16, nv=10); boule(-.059, -.074, .115, .0135, 'chM', (1, 1, .9), 12, 8); [boule(-.054, -.077+s*.006, .1245, .0014, 'oeN', nu=6, nv=4) for s in S2]; [lisr([(-.030, -.075+s*.016, .108), (-.022, -.075+s*.030, .124), (-.028, -.075+s*.036, .136)], [.0055, .0045, .0038], 'san', 7, 4) for s in S2]
def bete(cx, cy, rz, ane):   # couchés dans la paille : le bœuf brun, l'âne gris à la croix de poils
    g = Glaise((-.16, -.075, -.005), (.17, .075, .19), fi(.0030, .0052)); g.ell((-.045, 0, .058), (.082, .050, .050), .02); g.ell((.035, 0, .062), (.055, .044, .046), .03); g.cone((.050, 0, .080), (.095, -.008, .130), .034, .024, .02)
    H_ = (.108, -.010, .138); g.cone(H_, (.152, -.018, .108), .023, .014 if ane else .018, .014); g.ell((.150, -.017, .107), (.015, .015, .012), .008); [g.meche([(.05, s*.040, .035), (.085, s*.048, .014), (.055, s*.050, .010)], [.016, .011, .009], .010, 5) for s in S2]; [g.meche([(-.070, s*.040, .045), (-.030, s*.058, .022), (-.075, s*.060, .010)], [.028, .017, .010], .012, 5) for s in S2]
    for s in S2:
        if ane: g.meche([(.098, -.010+s*.014, .152), (.086, -.010+s*.024, .176), (.080, -.010+s*.027, .186)], [.008, .0085, .003], .005, 4, plat=(0, .7))
        else: g.meche([(.098, -.010+s*.018, .148), (.090, -.010+s*.040, .146), (.086, -.010+s*.050, .140)], [.007, .008, .003], .005, 4, plat=(2, .7))
    V, F = g.peau(2); V, F = reduire(V, F, fi(4200, 1200)); F = np.asarray(F); c = V[F].mean(1); a, b, m3 = ('an0', 'an1', 'an2') if ane else ('bo0', 'bo1', 'chM'); k = np.where((c[:, 0] > .138) | ((c[:, 2] < .034) & (np.abs(c[:, 1]) < .03)), 1, 0); k = np.where(ane & (np.abs(c[:, 1]) < .005) & (c[:, 2] > .085) & (c[:, 0] < .09), 2, k) if ane else np.where((np.hypot(c[:, 0]+.05, c[:, 2]-.075) < .032) | (np.hypot(c[:, 0]-.112, c[:, 1]+.010) < .010), 1, k)
    with G.at(cx, cy, .034, rz=rz, sc=1.08):
        [G.add(V, [F[k == i]], m) for i, m in enumerate((a, b, m3)) if (k == i).any()]
        for s in S2: boule(.123, -.012+s*.0165, .137, .0036, 'oeN', nu=8, nv=6); boule(.1625, -.0185+s*.006, .110, .0020, 'oeN', nu=6, nv=4); ane or lisr([(.100, -.010+s*.012, .156), (.096, -.010+s*.030, .166), (.102, -.010+s*.036, .184)], [.0050, .0042, .0010], 'cor', 8, 5)
        [lisr([(.092-.0095*i, -.008, .156-.0125*i), (.082-.0095*i, -.007, .162-.0125*i)], [.004, .001], m3, 5, 3) for i in range(6)] if ane else 0
        lisr([(-.118, 0, .065), (-.140, .018, .040), (-.120, .050, .012), (-.090, .064, .010)], [.004, .003, .003, .006], a, 6, 4)
bete(-.235, .110, -.28, 0); bete(.235, .110, pi+.28, 1)
def mouton(x, y, rz, s=1.):
    with G.at(x, y, .032, rz=rz, sc=s): q = np.random.default_rng(3); [boule(-.012+.036*math.cos(a)*b, .024*math.sin(a)*b, .040+.020*c, .0135, 'blan', nu=9, nv=6) for a, b, c in [(i*2.4, math.sqrt(1-(1-2*(i+.5)/fi(44, 26))**2), 1-2*(i+.5)/fi(44, 26)) for i in range(fi(44, 26))]]; boule(-.012, 0, .040, .034, 'blan', (1.1, .75, .65), 14, 9); [tube([(dx, dy, 0), (dx, dy, .025)], .0042, 'an2', 6) for dx in (-.036, .012) for dy in S2_]; boule(.036, 0, .056, .0145, 'an2', (1.35, .85, .95), 12, 8); [boule(.028, k*.015, .060, .0065, 'an2', (.7, 1.5, .5), 7, 5) for k in S2]
S2_ = (-.013, .013); mouton(-.17, -.195, .5); mouton(.045, -.205, 2.7, .92); mouton(.18, -.215, 2.2, .8)
[boule(x, y, .026, R_, m, (1.3, 1, .45), 10, 6) for x, y, R_, m in ((-.39, -.24, .03, 'mousse'), (-.34, -.255, .022, 'verS'), (.39, -.245, .032, 'mousse'), (.335, -.26, .02, 'verS'), (.40, .10, .024, 'mousse'), (-.40, .06, .022, 'mousse'))]
for k in (0, 1):   # l'étoile du berger et sa traîne, au faîte
    P = [((.060 if i % 2 == 0 else .020)*math.sin(i*pi/8)*(1.35 if i in (0, 8) else 1), -.03, .800+(.060 if i % 2 == 0 else .020)*math.cos(i*pi/8)*(1.35 if i in (0, 8) else 1)) for i in range(16)]; V = [(0, (-.042, -.018)[k], .800)]+P; G.add(V, [np.array([[0, 1+(i+1) % 16, 1+i] if k == 0 else [0, 1+i, 1+(i+1) % 16] for i in range(16)])], 'etoI', L=9)
tube([(0, -.03, .745), (0, -.02, .71)], .003, 'cachO', 6); rondin((.33, -.222, .30), (.33, -.222, .375), .0025, 'fer'); lathe(.33, -.235, .285, [(.013, 0), (.014, .004), (.010, .008)], 'fer', 12, L=9); lathe(.33, -.235, .293, [(.009, 0), (.011, .015), (.008, .028)], 'ampoule', 12, L=9); lathe(.33, -.235, .320, [(.013, 0), (.004, .012), (0, .014)], 'fer', 12, L=9); tube([(.33, -.235, .333), (.33, -.232, .375), (.33, -.216, .485)], .0014, 'fer', 5)
SANS = (); CIBLES = dict(sapin=.38, creche=.36)

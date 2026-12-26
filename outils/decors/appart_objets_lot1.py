for n, c in dict(gris1='#d3c8b0', gris2='#c4b89e', brunM='#5b4838', brunC='#75604c', touche='#d9cfb8', beigeB='#e6dcc4').items(): mt(n, c, .28, .42)
# ---- le Minitel, sa petite table à tiroir
G.objet('minitel'); m = 'noyer'
[pied_c(sx*.262, sy*.187, .60, .021, m) for sx in S2 for sy in S2]; bx(-.30, .30, -.225, .225, .605, .635, m, .009, L=.2); corniche([(-.285, -.21), (.285, -.21), (.285, .21), (-.285, .21)], [(0, .575), (.004, .59), (.012, .597), (.014, .606)], 'noyerF', L=9)
for a in ((-.245, .245, -.202, -.186), (-.245, .245, .186, .202)): bx(*a, .505, .605, m, .003, L=.3)
[bx(s*.27-.008, s*.27+.008, -.17, .17, .505, .605, m, .003, L=.3) for s in S2]; bx(-.20, .20, -.212, -.200, .515, .595, 'noyerF', .004, L=.3); profil([(-.18, .53), (.18, .53), (.18, .58), (-.18, .58)], [(0, .212), (.004, .216), (.009, .213)], m, L=9); tournage((0, -.21, .555), (0, -.240, .555), [(.006, 0), (.005, .5), (.012, .75), (.010, 1)], 'laiton', 16)
bx(-.27, .27, -.195, .195, .185, .20, m, .005, L=.2)
for i in range(7): bx(-.17+RN.normal(0, .004), .05+RN.normal(0, .004), -.13+RN.normal(0, .004), .15, .2005+i*.012, .211+i*.012, ('gris2', 'beigeB', 'gris1')[i % 3], .003)   # (les annuaires)
bx(.09, .24, -.12, .10, .2005, .240, 'brunC', .006); tube([(.10+.01*i, -.121, .222) for i in range(13)], .0015, 'beigeB', 5)
with G.at(0, -.0, .636):
    # le corps : la face, puis le dos qui se rétrécit (le tube cathodique)
    A = [(-.150, .150, .022, .272, -.105), (-.150, .150, .018, .274, -.02), (-.146, .146, .016, .268, .03), (-.110, .110, .03, .225, .115), (-.090, .090, .045, .195, .155)]; R = []
    for x0, x1, z0, z1, y in A: b = .010; R.append([(x0+b, y, z0), (x1-b, y, z0), (x1, y, z0+b), (x1, y, z1-b), (x1-b, y, z1), (x0+b, y, z1), (x0, y, z1-b), (x0, y, z0+b)])
    nappe(R, 'gris1', ferme=True, L=.03, vers='dehors'); G.add(R[-1], [np.arange(8)[None]], 'gris2'); [bx(-.08, .08, .154, .158, z, z+.004, 'brunM', .001) for z in np.arange(.06, .185, .010)]
    [bx(-.075+i*.0125, -.068+i*.0125, .045+.0, .062, .247, .2505, 'brunM', .001) for i in range(13)]   # (les ouïes du dessus)
    profil([(-.150, .022), (.150, .022), (.150, .272), (-.150, .272)], [(0, .105), (.003, .112), (.018, .112), (.026, .104), (.030, .092)], 'gris1', L=.05); bx(-.122, .122, -.094, -.09, .05, .245, 'brunM', .001)
    n = fi(12, 6); X = np.linspace(-1, 1, n); nappe([[(.112*x, -.0945-.011*(1-.5*x*x-.5*z*z), .152+.084*z) for x in X] for z in X], 'ecran', [((8+496*(x+1)/2)/2048, 1-(1788-368*(z+1)/2)/2048) for z in X for x in X], vers=(0, -1, 0), L=9); profil([(-.114, .066), (.114, .066), (.114, .238), (-.114, .238)], [(0, .098), (.004, .103), (.010, .100)][::1], 'brunM', L=9)
    bx(.095, .128, -.1165, -.110, .030, .043, 'brunM', .002); bx(-.130, -.085, -.1145, -.111, .031, .041, 'gris2', .001); [bx(s*.105-.012, s*.105+.012, -.09, -.05, 0, .02, 'noir', .003) for s in S2]; bx(-.13, .13, -.07, .12, .006, .022, 'gris2', .004)
    # le clavier rabattu, ses soixante touches et les touches de fonction
    G.add([(-.148, -.112, .004), (.148, -.112, .004), (.148, -.262, .004), (-.148, -.262, .004), (-.148, -.112, .024), (.148, -.112, .024), (.148, -.262, .013), (-.148, -.262, .013)], [np.array([[4, 7, 6, 5], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'brunM', L=.05); zc = lambda y: .013+(y+.262)*.0733; [tournage((s*.12-.015, -.112, .016), (s*.12+.015, -.112, .016), [(.009, 0), (.009, 1)], 'brunM', 12) for s in S2]
    def touche(x, y, w, h, c, m='touche'): z = zc(y)-.001; bx(x-w/2, x+w/2, y-h/2, y+h/2, z, z+.006, m, .0016); q = z+.0062; e = .0012; feuillet([(x-w/2+e, y-h/2+e, q), (x+w/2-e, y-h/2+e, q), (x+w/2-e, y+h/2-e, q), (x-w/2+e, y+h/2-e, q)], 'pl', c, (0, 0, 1))
    for i in range(8): touche(-.1225+i*.035, -.133, .031, .012, (516+i*96, 1513, 95, 29), 'brunC')
    K = [list(range(0, 10)), list(range(10, 20)), list(range(20, 30)), list(range(30, 40))]
    for j, l in enumerate(K): [touche(-.1165+i*.0225+j*.004*(j < 3), -.156-j*.0205, .0185, .0165, (517+(k % 20)*32, 1413+(k//20)*32, 30, 30)) for i, k in enumerate(l)]
    [touche(.124, -.156-j*.0205, .020, .0165, (517+(50-40+j)*32-320, 1477, 30, 30)) for j in range(4)]; bx(-.07, .07, -.243, -.230, zc(-.236)-.001, zc(-.236)+.005, 'touche', .0016)
    lisr([(.05, .15, .05), (.08, .19, .02), (.16, .19, .004), (.24, .15, .004), (.27, .10, .004)], .0022, 'gris2', 6)
# ---- quatre poupées de porcelaine sur leur socle
for n, c in dict(biscuit='#f3dfd2', joue='#eeb4a4', levreP='#b8404a', dentelle='#fbf7ec', oeilP='#3a5a8a', blancO='#ffffff', ro0='#a83454', ro0F='#7e2240', ro1='#5572c0', ro1F='#3b5496', ro2='#e2d6ee', ro2F='#b9a4d0', ro3='#357f62', ro3F='#225a45', ch0='#3a2414', ch1='#d6a94c', ch2='#6e3c1c', ch3='#1d1715').items(): mt(n, c, .5 if n in ('biscuit', 'joue') else .15, .2 if n in ('biscuit', 'joue') else .7)
G.objet('poupees'); bx(-.29, .29, -.095, .095, 0, .012, 'noyerF', .004, L=.2); bx(-.28, .28, -.085, .085, .012, .020, 'noyer', .004, L=.2)
g = Glaise((-.034, -.034, -.036), (.034, .034, .036), fi(.0011, .002)); g.ell((0, .002, .004), (.0255, .0275, .029), .004); g.ell((0, -.006, -.010), (.0205, .021, .020), .010); [g.ell((s*.011, -.0205, -.007), (.009, .008, .008), .007) for s in S2]; g.ell((0, -.0215, -.0225), (.006, .006, .005), .005); g.meche([(0, -.0255, .004), (0, -.0285, -.004)], [.0022, .0034], .003); [g.ell((s*.0098, -.0275, .003), (.0052, .004, .0036), .002, True) for s in S2]; g.meche([(-.0045, -.0275, -.0125), (0, -.0290, -.0130), (.0045, -.0275, -.0125)], [.0012, .0017, .0012], .001); TV, TF = g.peau(1); TV, TF = reduire(TV, TF, fi(3400, 800)); TF = np.asarray(TF)
Cc = TV[TF].mean(1); joue = ((np.abs(np.abs(Cc[:, 0])-.0125) < .0055) & (np.abs(Cc[:, 2]+.0075) < .005) & (Cc[:, 1] < -.016)); lev = (np.hypot(Cc[:, 0]/.0056, (Cc[:, 2]+.0127)/.0021) < 1) & (Cc[:, 1] < -.025)
def poupee(x, k, h=1.):
    r, rF, ch = f'ro{k}', f'ro{k}F', f'ch{k}'; rr = np.random.default_rng(k)
    with G.at(x, 0, .020, sc=h):
        nu = fi(72, 30); a = np.arange(nu)*2*pi/nu
        def jupe(z0, z1, r0, r1, amp, m, n=18, nz=7): nappe([[((r1+(r0-r1)*t**.7)*(1+amp*(1-t)*math.sin(n*q))*math.cos(q), .86*(r1+(r0-r1)*t**.7)*(1+amp*(1-t)*math.sin(n*q))*math.sin(q), z0+(z1-z0)*t) for q in a] for t in np.linspace(0, 1, nz)], m, ferme=True, L=9, vers='dehors')
        jupe(.014, .128, .017, .058, .05, r); jupe(.004, .030, .052, .059, .07, 'dentelle', 24, 3)
        for z, q in ((.022, .062), (.046, .0545), (.070, .046)): jupe(z-.010, z+.008, q-.007, q, .09, rF if z != .046 else 'dentelle', 26, 4)
        lathe(0, 0, .120, [(.0175, 0), (.016, .006), (.018, .016), (.0225, .030), (.021, .040), (.012, .047), (.0065, .050), (.0065, .060)], r, 22, L=9); lathe(0, 0, .122, [(.0195, 0), (.0195, .006)], rF, 22, L=9); jupe(.158, .167, .008, .022, .10, 'dentelle', 16, 3)
        [boule(0, -.0195-.0016*i, .132+.008*i, .0016, 'or', nu=6, nv=4) for i in range(4)]
        for s in S2: lisr([(s*.020, 0, .160), (s*.031, -.004, .148), (s*.035, -.014, .128), (s*.024, -.031, .118)], [.0095, .010, .0055, .0045], r, 8, 5); lathe(s*.026, -.028, .1155, [(.0065, 0), (.0068, .003), (.005, .006)], 'dentelle', 12, L=9); boule(s*.0205, -.0345, .116, .0048, 'biscuit', (1.2, 1.1, .7), 8, 5)
        [boule(s*.014, -.050, .004, .0085, 'noir', (.7, 1.5, .55), 8, 5) for s in S2]
        with G.at(0, 0, .205, rz=(-.12, .10, -.05, .14)[k], rx=.04, sc=.86):
            for mk, m in ((~(joue | lev), 'biscuit'), (joue, 'joue'), (lev, 'levreP')): G.add(TV, [TF[mk]], m)
            for s in S2: boule(s*.0098, -.0236, .0026, .0040, 'blancO', (1.1, .6, .85), 10, 6); boule(s*.0098, -.0256, .0024, .0021, 'oeilP', (1, .45, 1.1), 8, 5); boule(s*.0098, -.02665, .0024, .0009, 'noir', (1, .4, 1), 6, 4); tube([(s*.0058, -.0258, .0058), (s*.0098, -.0272, .0068), (s*.0138, -.0252, .0056)], .0005, ch, 4); tube([(s*.0055, -.0268, .0098), (s*.0100, -.0272, .0112), (s*.0145, -.0246, .0098)], .0006, ch, 4)
            nappe([[(.0275*math.cos(q)*math.cos(p), .004+.0295*math.sin(q)*math.cos(p)*(1 if math.sin(q) > 0 else .86), .006+.030*math.sin(p)-.013*(math.sin(q) > -.25)*(1-math.sin(p))) for q in np.arange(fi(28, 14))*2*pi/fi(28, 14)] for p in np.linspace(.22, pi/2, 7)], ch, ferme=True, vers='dehors', L=9)
            for i in range(fi(17, 11)):   # les anglaises
                q = -.35+i/(fi(17, 11)-1)*(pi+.7); X, Y = .0265*math.cos(q), .003+.028*math.sin(q); H = fi(30, 14); tube([(X*(1+.10*t)+.0032*math.cos(t*22+i), Y*(1+.10*t)+.0032*math.sin(t*22+i), .012-(.036+.006*math.sin(i*2.1))*t) for t in np.linspace(0, 1, H)], [.0030*(1-.45*t) for t in np.linspace(0, 1, H)], ch, 5)
            [lisr([(s*.002, -.024, .029), (s*.012, -.027, .020), (s*.022, -.017, .012)], [.0022, .0030, .0018], ch, 6, 4) for s in S2]
            if k in (0, 2): lathe(0, .006, .021, [(.040, 0), (.0405, .0012), (.029, .003), (.026, .006), (.024, .015), (.016, .019), (0, .020)], rF if k == 0 else 'dentelle', 28, L=9); lathe(0, .006, .025, [(.0268, 0), (.0262, .004)], 'dentelle' if k == 0 else rF, 28, L=9); [boule(-.018+.009*i, -.019-.001*(i % 2), .028, .0042, ('joue', 'ro0', 'ch1')[i % 3], nu=8, nv=5) for i in range(5)]
            else: [boule(s*.009, .004, .036, .0085, r, (1.25, .5, .8), 10, 6) for s in S2]; boule(0, .003, .036, .0035, rF); [lisr([(s*.002, .006, .036), (s*.012, .012, .026), (s*.016, .020, .008)], [.002, .003, .0025], r, 6, 4) for s in S2]
[poupee(-.215+i*.143, i, (1.10, 1.02, 1.14, 1.05)[i]) for i in range(4)]
# ---- le buffet de cuisine en formica : deux corps, le bandeau, les vitres coulissantes, la vaisselle
for n, c in dict(formica='#f3f0e6', formicaB='#bcd3da', formicaF='#dcd8cb', formD='#efe9d8', fondB='#d9d2bf').items(): mt(n, c, .55, .16)
for n, c in dict(vert6='#5e8f6c', jauneP='#e8c14a', orP='#d97a34', bleuP='#4c76b0', rougeP='#c23c34').items(): mt(n, c, .6, .14)
G.objet('formica'); bx(-.62, .62, -.20, .24, 0, .07, 'noir', .004); bx(-.65, .65, -.232, .25, .07, .90, 'formica', .004, L=.2); bx(-.67, .67, -.27, .25, .90, .932, 'formicaB', .004, L=.15); bx(-.672, .672, -.274, -.268, .902, .930, 'chrome', .001, L=.15)
for i in (0, 1):
    a, b = -.643+i*.645, -.004+i*.645
    bx(a, b, -.252, -.232, .085, .640, 'formica', .004, L=.15); bx(a, b, -.252, -.232, .652, .885, 'formicaB', .004, L=.15); X = b-.05 if i == 0 else a+.05
    for (P, Q) in (((X, .46), (X, .60)), (((a+b)/2-.08, .77), ((a+b)/2+.08, .77))): d = np.sign(np.array(Q)-np.array(P)); p0, q0 = np.array(P)+d*.018, np.array(Q)-d*.018; lisr([(P[0], -.25, P[1]), (P[0], -.275, P[1]), (p0[0], -.283, p0[1]), (q0[0], -.283, q0[1]), (Q[0], -.275, Q[1]), (Q[0], -.25, Q[1])], .0055, 'chrome', 10, 5)
    [bx((a if i == 0 else b)-.004, (a if i == 0 else b)+.004, -.256, -.236, z, z+.05, 'chrome', .001) for z in (.14, .54)]
[bx(s*.638-.012, s*.638+.012, -.05, .25, .93, 1.20, 'formica', .003, L=.15) for s in S2]; bx(-.63, .63, .236, .25, .93, 1.2, 'formicaF', .002, L=.15)
bx(-.65, .65, .235, .25, 1.18, 1.93, 'fondB', .002, L=.15); [bx(s*.641-.009, s*.641+.009, -.072, .25, 1.18, 1.93, 'formica', .003, L=.15) for s in S2]; [bx(-.633, .633, -.060, .24, z, z+.018, 'formica', .003, L=.15) for z in (1.18, 1.545)]; bx(-.67, .67, -.092, .25, 1.93, 1.962, 'formicaB', .004, L=.15); bx(-.672, .672, -.096, -.090, 1.932, 1.960, 'chrome', .001, L=.15)
[bx(-.633, .633, -.076, -.060, z, z+.018, 'chrome', .002, L=.2) for z in (1.182, 1.910)]; [bx(x-.005, x+.005, y-.004, y+.004, 1.2, 1.91, 'chrome', .001) for x, y in ((-.628, -.070), (.03, -.070), (-.03, -.062), (.628, -.062))]; [bx(x-.006, x+.006, y-.012, y-.004, 1.50, 1.58, 'chrome', .002) for x, y in ((.012, -.066), (-.012, -.060))]
def assiettes(x, y, z, n, r, m, bord): [lathe(x, y, z+i*.0075, [(r*.55, 0), (r*.6, .002), (r, .012), (r, .014), (r*.62, .005), (0, .004)], m, 26, L=9) for i in range(n)]; lathe(x, y, z+(n-1)*.0075+.0135, [(r*.93, -.0008), (r*.995, .0012)], bord, 26, L=9, ferme=False)
def tasse(x, y, z, m, r=.036, h=.055): lathe(x, y, z, [(r*1.8, .006), (r*1.75, .009), (r*.7, .003)], m, 20, L=9); lathe(x, y, z+.004, [(r*.55, 0), (r*.62, .004), (r*.95, h*.5), (r, h), (r*.93, h), (r*.85, h*.5), (0, .008)], m, 20, L=9, ferme=False); tube([(x+r*.95+.017*math.sin(t), y, z+h*.62+.017*math.cos(t)) for t in np.linspace(.1, pi-.1, 8)], .0032, m, 6)
def verre_(x, y, z, r=.028, h=.10, m='verre'): lathe(x, y, z, [(r*.8, 0), (r*.8, .006), (r, h), (r*.93, h), (r*.72, .010), (0, .010)], m, 16, L=9, ferme=False)
mt('porce2', '#f7f4ea', .9, .08); assiettes(-.50, .09, 1.20, 9, .115, 'porce2', 'bleuP'); assiettes(-.24, .10, 1.20, 7, .095, 'porce2', 'orP')
[tasse(x, .06, 1.20, m) for x, m in ((-.05, 'jauneP'), (.11, 'vert6'), (.27, 'orP'))]; [tasse(x, .17, 1.20, 'porce2') for x in (.03, .19)]
lathe(.48, .08, 1.20, [(.05, 0), (.055, .004), (.095, .05), (.118, .10), (.123, .102), (.115, .10), (.09, .052), (0, .012)], 'rougeP', 30, L=9, ferme=False); lathe(.48, .08, 1.208, [(.05, 0), (.055, .004), (.09, .05), (.112, .11), (.116, .112), (.10, .10), (0, .02)], 'jauneP', 30, L=9, ferme=False)
[verre_(-.55+i*.078, .04+.10*j, 1.565) for i in range(5) for j in (0, 1)]
lathe(-.02, .08, 1.565, [(.05, 0), (.075, .02), (.082, .06), (.06, .10), (.035, .115), (.032, .13)], 'porce2', 28, L=9); lathe(-.02, .08, 1.69, [(.036, 0), (.038, .004), (.02, .014), (.006, .018), (.010, .026), (0, .033)], 'bleuP', 20, L=9); lisr([(.045, .08, 1.60), (.085, .08, 1.625), (.10, .08, 1.665), (.115, .08, 1.68)], [.016, .011, .008, .009], 'porce2', 10, 5); lisr([(-.09, .08, 1.66), (-.13, .08, 1.665), (-.135, .08, 1.62), (-.095, .08, 1.595)], .006, 'porce2', 8, 6); [boule(-.02+.075*math.sin(q), .08-.075*math.cos(q), 1.62, .008, 'bleuP', (1, .5, 1), 7, 5) for q in (-.5, 0, .5)]
for i, (m, h) in enumerate((('orP', .15), ('orP', .125), ('orP', .10), ('orP', .08))): X = .21+i*.105; lathe(X, .09, 1.565, [(.044, 0), (.046, .004), (.046, h), (.044, h+.003)], m, 24, L=9); lathe(X, .09, 1.565+h, [(.048, 0), (.048, .012), (.044, .018), (.012, .02), (.012, .030), (0, .033)], 'formD', 24, L=9); face(X-.024, X+.024, 1.565+h*.32, 1.565+h*.32+.032, .043, ((516, 1552), (906, 1552), (1296, 1552), (1686, 1552))[i]+(127, 95))
lathe(-.36, -.03, .932, [(.055, 0), (.06, .004), (.12, .045), (.135, .075), (.139, .076), (.13, .072), (.10, .04), (0, .010)], 'vert6', 32, L=9, ferme=False); [boule(-.36+.052*math.cos(q)*(k > 0), -.03+.052*math.sin(q)*(k > 0), .985+.03*(k == 0), .036, ('rougeP', 'jauneP', 'vert6', 'rougeP', 'orP')[k], (1, 1, .92), 14, 9) for k, q in enumerate(np.arange(5)*1.6)]
# ---- les trois petites pendules
for n, c in dict(palis='#6a2f18', palisF='#48200f', filet='#dfb873').items(): mt(n, c, .55, .2, tex='bois' if n != 'filet' else None)
G.objet('borne'); W, D_ = .10, .055   # la pendule borne : le socle, le cintre, le filet de marqueterie
bx(-.118, .118, -.068, .062, 0, .022, 'palisF', .005, L=.2); corniche([(-.108, -.060), (.108, -.060), (.108, .056), (-.108, .056)], [(.006, .022), (.004, .030), (-.004, .034), (-.006, .042)], 'palis', L=9)
C = [(-W, .034), (W, .034), (W, .24)]+[(W*math.cos(t), .24+W*math.sin(t)) for t in np.linspace(0, pi, fi(26, 14))[1:-1]]+[(-W, .24)]
nappe([[(x, y, z) for x, z in C] for y in (-.050, .050)], 'palis', ferme=True, L=.05, vers='dehors'); G.add([(x, .050, z) for x, z in C], [np.arange(len(C))[::-1][None]], 'palisF'); profil(C, [(0, .050), (.003, .054), (.010, .054), (.014, .049), (.017, .049)], 'palis', L=9); G.add([(x*.86, -.049, .14+(z-.14)*.90) for x, z in C], [np.arange(len(C))[None]], 'palis', L=.05)
c2 = [(x*.80, .145+(z-.145)*.86) for x, z in C]; tube([(x, -.0495, z) for x, z in c2+[c2[0]]], .0012, 'filet', 4); rond(0, -.054, .235, .066, (563, 1101, 254, 254)); anneau(0, -.054, .235, .069, .005, 'laiton', 'y', 44, 10); anneau(0, -.0555, .235, .0635, .0018, 'or', 'y', 44, 6)
acanthe(0, -.050, .062, pi/2, .055, .034, 'laiton'); [acanthe(0, -.050, .072, pi/2+s*1.05, .052, .022, 'laiton') for s in S2]; [volute(s*.012, -.052, .066, pi/2-s*1.5, .05, .0025, 'laiton', s) for s in S2]; boule(0, -.056, .070, .007, 'laiton')
G.objet('gendarme')   # la pendulette au chapeau de gendarme : la doucine de noyer, la lunette de laiton
Q = courbe([(.165, 0, .030), (.160, 0, .055), (.128, 0, .080), (.103, 0, .115), (.090, 0, .165), (.062, 0, .200), (.028, 0, .2165), (0, 0, .220)], 5); D2 = [(p[0], p[2]) for p in Q]; C = D2+[(-x, z) for x, z in D2[::-1][1:]]
bx(-.180, .180, -.062, .058, 0, .016, 'noyerF', .005, L=.2); corniche([(-.170, -.052), (.170, -.052), (.170, .050), (-.170, .050)], [(.004, .016), (.002, .024), (-.005, .031)], 'noyer', L=9)
nappe([[(x, y, z) for x, z in C] for y in (-.045, .045)], 'noyer', ferme=True, L=.05, vers='dehors'); G.add([(x, .045, z) for x, z in C], [np.arange(len(C))[::-1][None]], 'noyerF'); G.add([(x, -.045, z) for x, z in C], [np.arange(len(C))[None]], 'noyer', L=.05); profil(C, [(0, .045), (.002, .049), (.007, .049), (.010, .0455)], 'noyerF', L=9)
rond(0, -.050, .130, .056, (821, 1101, 254, 254)); anneau(0, -.049, .130, .060, .0055, 'laiton', 'y', 44, 10); anneau(0, -.0525, .130, .0545, .0015, 'or', 'y', 44, 6); [(acanthe(s*.070, -.045, .060, (pi if s < 0 else 0)+s*.12, .070, .024, 'laiton', .22), volute(s*.075, -.046, .062, (pi/2+.5) if s < 0 else pi/2-.5, .045, .002, 'laiton', -s)) for s in S2]
G.objet('capucine')   # la capucine : la cage de laiton, les colonnettes, le timbre et son anse
bx(-.082, .082, -.058, .058, .012, .022, 'laiton', .003); [lathe(sx*.068, sy*.044, 0, [(.009, 0), (.011, .004), (.007, .012)], 'laiton', 14, L=9) for sx in S2 for sy in S2]; bx(-.066, .066, -.040, .042, .022, .182, 'laiton', .003, L=.05); bx(-.082, .082, -.058, .058, .182, .192, 'laiton', .003)
[lathe(sx*.070, sy*.047, .022, [(.0075, 0), (.0075, .006), (.005, .010), (.0055, .08), (.005, .150), (.0075, .154), (.0075, .160)], 'laiton', 14, L=9) for sx in S2 for sy in S2]; [lathe(sx*.070, sy*.047, .192, [(.006, 0), (.004, .004), (.0075, .011), (.005, .018), (.0015, .023), (0, .026)], 'laiton', 12, L=9) for sx in S2 for sy in S2]
rond(0, -.047, .112, .054, (1079, 1101, 254, 254)); anneau(0, -.046, .112, .057, .0045, 'laiton', 'y', 44, 10); lathe(0, 0, .196, [(.040, 0), (.0415, .002), (.036, .016), (.022, .028), (.006, .033), (.004, .040)], 'laiton', 32, L=9); lathe(0, 0, .235, [(.004, 0), (.007, .004), (.005, .009), (0, .011)], 'laiton', 12, L=9); lisr([(-.070, 0, .192), (-.066, 0, .235), (-.030, 0, .262), (0, 0, .268), (.030, 0, .262), (.066, 0, .235), (.070, 0, .192)], [.003, .003, .0045, .0055, .0045, .003, .003], 'laiton', 9, 8); lisr([(.0, .045, .19), (0, .052, .205), (0, .044, .212)], .0022, 'fer', 6); boule(0, .044, .212, .006, 'fer')
[acanthe(s*.052, -.0405, .050+dz*.124, a, .020, .014, 'or', .2) for s in S2 for dz, a in ((0, pi/2+s*.8), (1, -pi/2-s*.8))]
# ---- le cheval à bascule : bois peint pommelé, patins rouges, selle, crin
for n, c in dict(chev='#f1ece0', chev2='#d9d4ca', chev3='#b9b5ae', rouj='#b3281f', roujF='#86190f', crin='#f4e4bd', crin2='#d9c08a', cuirR='#7c2f1c', cuirF='#4a1c10', museau='#e2b8a4', sabot='#2c2520').items(): mt(n, c, .4, .3)
G.objet('cheval'); g = Glaise((-.62, -.17, .10), (.72, .17, 1.18), fi(.0068, .012))
g.cone((-.24, 0, .575), (.20, 0, .585), .118, .122, .05); g.ell((.21, 0, .60), (.13, .118, .145), .05); g.ell((-.26, 0, .60), (.135, .122, .135), .05); g.cone((.24, 0, .68), (.40, 0, .92), .105, .062, .05, plat=(1, .72)); g.cone((.39, 0, .955), (.545, 0, .875), .066, .042, .035, plat=(1, .78)); g.ell((.415, 0, .965), (.075, .052, .062), .03); g.ell((.565, 0, .862), (.040, .034, .036), .02); g.cone((.41, 0, .90), (.50, 0, .85), .045, .026, .02, plat=(1, .8))
for s in S2:
    g.meche([(.385, s*.032, 1.005), (.378, s*.040, 1.050), (.385, s*.040, 1.082)], [.018, .015, .004], .010, 4, plat=(1, .6)); g.ell((.455, s*.049, .957), (.016, .009, .012), .006, True); g.ell((.584, s*.022, .872), (.008, .007, .006), .004, True)
    g.meche([(.22, s*.075, .55), (.325, s*.090, .435), (.36, s*.095, .305), (.415, s*.10, .185)], [.062, .040, .029, .025], .03, 5); g.ell((.425, s*.10, .172), (.036, .030, .026), .01)
    g.meche([(-.27, s*.075, .55), (-.32, s*.092, .425), (-.40, s*.097, .320), (-.405, s*.10, .185)], [.078, .048, .030, .026], .03, 5); g.ell((-.400, s*.10, .172), (.036, .030, .026), .01)
g.meche([(.540, -.030, .842), (.570, -.026, .836), (.570, .026, .836), (.540, .030, .842)], .0045, .003, 4, True); V, F = g.peau(2); V, F = reduire(V, F, fi(15000, 2600)); F = np.asarray(F); c = V[F].mean(1); po_ = RN.uniform((-.42, -.16, .42), (.34, .16, .78), (150, 3)); d = np.min([np.linalg.norm(c-p, axis=1) for p in po_], 0); k = np.where(c[:, 2] < .192, 3, np.where((c[:, 0] > .545) & (c[:, 2] < .93), 4, np.where((c[:, 0] < .30) & (c[:, 2] > .42) & (d < .026), 1, 0))); k = np.where((c[:, 0] < -.18) & (c[:, 2] > .42) & (d > .036) & (k == 0), 2, k)
[G.add(V, [F[k == i]], m) for i, m in enumerate(('chev', 'chev3', 'chev2', 'sabot', 'museau')) if (k == i).any()]
for s in S2:
    boule(.457, s*.0445, .957, .0125, 'noir', (1.1, .7, 1), 12, 8); boule(.461, s*.0535, .961, .003, 'chev', nu=6, nv=4); P = [(x, s*.165, .058+.118*(x/.60)**2+.06*max(0, abs(x)-.55)) for x in np.linspace(-.66, .66, fi(34, 18))]; nappe([[(p[0]*(1+.0*q), p[1]+y, p[2]+z) for y, z in ((-.016, -.024), (.016, -.024), (.016, .024), (-.016, .024))] for q, p in enumerate(P)], 'rouj', ferme=True, L=9, vers='dehors'); tube([(p[0], p[1]*1+s*.0168, p[2]) for p in P[1:-1]], .0022, 'or', 4); [boule(P[i][0], s*.165, P[i][2], .030, 'rouj', (1, .62, 1), 12, 8) for i in (0, -1)]; [boule(P[i][0], s*.184, P[i][2], .011, 'or', (1, .5, 1), 8, 5) for i in (0, -1)]
for x in (-.40, 0, .42): z = .058+.118*(x/.6)**2+.026; bx(x-.036, x+.036, -.185, .185, z, z+.020, 'roujF' if x == 0 else 'rouj', .005, L=.2)
[bx(x-.030, x+.030, s*.10-.028, s*.10+.028, .105+.03*(abs(x) > .1), .160, 'sabot', .004) for x in (-.40, .42) for s in S2]
nx = fi(15, 9); nappe([[(x, .1355*math.sin(a)*(1+.05*abs(math.sin(a))), .600+.137*math.cos(a)+(.034*((x+.02)/.13)**2 if abs(a) < 1 else .034*((x+.02)/.13)**2*max(0, 2-abs(a)))) for x in np.linspace(-.150, .105, nx)] for a in np.linspace(-1.75, 1.75, fi(25, 13))], 'cuirR', vers='dehors', L=9)   # (la selle)
nappe([[(x, .1275*math.sin(a), .596+.130*math.cos(a)) for x in np.linspace(-.195, .150, 6)] for a in np.linspace(-1.95, 1.95, 21)], 'rouj', vers='dehors', L=9); [tube([(x, .130*math.sin(a), .596+.132*math.cos(a)) for a in np.linspace(-1.95, 1.95, 30)], .0045, 'or', 5) for x in (-.195, .150)]; lisr([(-.135, -.06, .752), (-.150, 0, .782), (-.135, .06, .752)], [.012, .018, .012], 'cuirF', 8); boule(.100, 0, .765, .018, 'cuirF')
for s in S2: tube([(-.01, s*.140, .60), (-.005, s*.158, .52), (-.005, s*.160, .44)], .006, 'cuirR', 6); anneau(-.005, s*.160, .405, .030, .005, 'laiton', 'y', 20, 7)
tube([(.02, .1245*math.sin(a), .585+.128*math.cos(a)) for a in np.linspace(1.7, 2*pi-1.7, 16)], .008, 'cuirF', 6)
R1 = lambda x0, z0, x1, z1, w, h: tube([((x0+x1)/2+(x1-x0)/2*math.cos(a)*1.0, w*math.sin(a), (z0+z1)/2+(z1-z0)/2*math.cos(a)) for a in np.linspace(0, 2*pi, 30)], .0048, 'rouj', 6)
R1(.512, .930, .498, .822, .0415, 0); R1(.395, 1.022, .452, .848, .056, 0); [tube([(.505, s*.040, .885), (.44, s*.0545, .930)], .0042, 'rouj', 6) for s in S2]; [lisr([(.505, s*.046, .862), (.40, s*.085, .80), (.24, s*.105, .785), (.12, s*.03, .775)], .0042, 'cuirF', 6, 6) for s in S2]; [anneau(.505, s*.046, .862, .011, .003, 'laiton', 'y', 14, 6) for s in S2]
tournage((.40, -.175, .945), (.40, .175, .945), [(.013, 0), (.016, .06), (.013, .12), (.011, .3), (.011, .7), (.013, .88), (.016, .94), (.013, 1)], 'rouj', 14)
for i in range(fi(64, 34)): t = i/fi(63, 33); x, z = .405-.215*t, 1.030-.262*t; s = (-1, 1)[i % 2]; l = .10+.05*math.sin(i*1.7)**2; lisr([(x, s*.004, z), (x-.018, s*.034, z+.004), (x-.030, s*(.060+.022*t), z-l*.45), (x-.020+.012*math.sin(i), s*(.066+.030*t), z-l)], [.007, .009, .008, .002], ('crin', 'crin2')[i % 3 == 0], 5, 3)
[lisr([(.395, dy*.4, 1.035), (.440, dy*.7, 1.035), (.470, dy, .995), (.486, dy*1.1, .965)], [.006, .008, .006, .002], ('crin', 'crin2')[i % 2], 5, 3) for i, dy in enumerate(np.linspace(-.026, .026, 7))]
for i in range(fi(34, 18)): q = RN.uniform(0, 2*pi); a, b = .022*math.cos(q), .022*math.sin(q); lisr([(-.375+a*.3, b*.4, .665), (-.450+a*.6, b, .680), (-.510+a, b*1.6, .560), (-.500+a*1.5, b*1.9, .400+RN.uniform(-.03, .05))], [.007, .010, .009, .002], ('crin', 'crin2')[i % 3 == 0], 5, 4)
# ---- le paquet de papier toilette, un rouleau sorti
for n, c in dict(ouate='#f4f1ea', ouate2='#dfe6ee', tubeC='#b79a72', film='#dde9f2').items(): mt(n, c, .06 if n != 'film' else .8, .9 if n != 'film' else .12)
def rouleau(x, y, z, ax=0, r=.053, h=.098):
    with G.at(x, y, z, rx=ax): lathe(0, 0, 0, [(r*.38, h-.001), (r*.38, .001), (r-.004, 0), (r, .004), (r, h-.004), (r-.004, h), (r*.38, h)][1:], 'ouate', 30, L=9, ferme=False); lathe(0, 0, 0, [(r*.38, 0), (r*.38, h), (r*.35, h), (r*.35, .002)], 'tubeC', 18, L=9, ferme=False); [lathe(0, 0, h, [(r*q, .0003), (r*q+.0012, .0003)], 'ouate2', 26, L=9, ferme=False) for q in (.52, .66, .80, .9)]; disque(0, 0, .004, r*.36, 'noir', 'z', 14)
G.objet('papier'); [rouleau(-.112+i*.112, -.056+j*.112, .001+k*.1, 0) for i in range(3) for j in (0, 1) for k in (0, 1)]
face(-.10, .10, .045, .162, -.1135, (661, 1691, 510, 298)); X, Y = .172, .1145   # (l'étiquette ; le film : ses arêtes tendues, sa soudure froncée)
for z in (.0015, .2015): tube([(x, y, z) for x, y in ((-X+.03, -Y), (X-.03, -Y), (X-.006, -Y+.02), (X-.006, Y-.02), (X-.03, Y), (-X+.03, Y), (-X+.006, Y-.02), (-X+.006, -Y+.02), (-X+.03, -Y))], .0014, 'film', 4)
[lisr([(s*.168, y, .10+.09*math.sin(q)), (s*.178, y*.55, .10+.045*math.sin(q)), (s*.184, y*.12, .10+.01*math.sin(q))], [.0012, .0022, .003], 'film', 4, 3) for s in S2 for q in np.linspace(-1.3, 1.3, 7) for y in (-.09, -.03, .03, .09)]; [boule(s*.186, 0, .10, .010, 'film', (.7, 1.5, 1), 8, 5) for s in S2]
# ---- la pile de vieux journaux ficelée
for n, c in dict(j0='#d9cfb4', j1='#cdc2a4', j2='#e2dac4', encre='#8f8877', ficelle='#b08a50').items(): mt(n, c, .04, .95)
G.objet('journaux'); z = 0
for i in range(13):
    e = RN.uniform(.009, .016); dx, dy, a = RN.normal(0, .010, 3); hx, hy = .20*RN.uniform(.96, 1.03), .148*RN.uniform(.95, 1.02)
    with G.at(dx, dy, z, rz=a*3.4): nf = fi(4, 2); [bx(-hx+RN.uniform(0, .004), hx-RN.uniform(0, .006), -hy, hy-RN.uniform(0, .008), e*k/nf+.0004, e*(k+1)/nf-.0004, ('j0', 'j1', 'j2')[(i+k) % 3], .0008, L=.12) for k in range(nf)]; tube([(-hx, -hy+.0005, e/2), (hx, -hy+.0005, e/2)], e*.47, 'j2', 8)
    if i == 12: TOP = (dx, dy, z+e, a*3.4, hx, hy)
    z += e
with G.at(TOP[0], TOP[1], TOP[2], rz=TOP[3]):
    hx, hy = TOP[4], TOP[5]; a, b, w, h = 1210, 478, 836, 616; nu, nv = 9, 7; P = [[(-hx+2*hx*u, -hy+2*hy*v, .0012+.012*max(0, u-.72)**2*12*max(0, .5-v)) for u in np.linspace(0, 1, nu)] for v in np.linspace(0, 1, nv)]; nappe(P, 'pl', [((a+w*u)/2048, 1-(b+h*(1-v))/2048) for v in np.linspace(0, 1, nv) for u in np.linspace(0, 1, nu)], vers=(0, 0, 1), L=9)
for q in (0, 1): L_ = [(p, 0, z+.0025) for p in (-.19, 0, .19)] if q == 0 else [(0, p, z+.0025) for p in (-.146, 0, .146)]; w = .214 if q == 0 else .163; S_ = [(-w, 0, z*.96), (-w-.004, 0, z*.5), (-w, 0, .004)] if q == 0 else [(0, -w, z*.96), (0, -w-.004, z*.5), (0, -w, .004)]; tube([*S_[::-1], *L_, *[(-p[0], -p[1], p[2]) for p in S_]], .0022, 'ficelle', 5)
[lisr([(0, 0, z+.004), (s*.03, .02, z+.022), (s*.052, .004, z+.006), (s*.02, -.004, z+.005)], .0021, 'ficelle', 5) for s in S2]; [lisr([(0, 0, z+.005), (s*.03, -.03, z+.006), (s*.05, -.055, z+.003)], .002, 'ficelle', 5) for s in S2]
# ---- le carnet de mots croisés, son crayon mordillé, sa gomme
for n, c in dict(crayon='#e0a526', gomme='#e58c8a', gommeB='#5b86b8', boisC='#d9b483', virole='#b9bdc0', couv='#b8302a').items(): mt(n, c, .3, .4)
G.objet('carnet'); bx(-.075, .075, -.10, .10, 0, .0014, 'couv', .0005); bx(-.0735, .0735, -.0985, .0985, .0014, .0085, 'j2', .0008); P = [[(-.074+.148*u, -.099+.198*v, .0090+.010*max(0, u-.6)**2*6*max(0, .45-v)*2) for u in np.linspace(0, 1, 8)] for v in np.linspace(0, 1, 9)]; nappe(P, 'pl', [((1+298*u)/2048, 1-(1009+398*(1-v))/2048) for v in np.linspace(0, 1, 9) for u in np.linspace(0, 1, 8)], vers=(0, 0, 1), L=9)
for i in range(11): y = -.088+i*.0176; tube([(-.071, y, .009), (-.076, y, .0125), (-.081, y, .006), (-.077, y, .0002), (-.071, y, .001)], .0009, 'virole', 5)
with G.at(.060, -.005, .0135, rz=1.23, rx=0): tube([(-.085, 0, 0), (.062, 0, 0)], .0036, 'crayon', 6, L=9); tournage((-.085, 0, 0), (-.103, 0, 0), [(.0036, 0), (.0012, .75)], 'boisC', 10); tournage((-.0985, 0, 0), (-.104, 0, 0), [(.0012, 0), (.0002, 1)], 'noir', 8); tournage((.062, 0, 0), (.073, 0, 0), [(.0038, 0), (.0040, .3), (.0036, .5), (.0040, .7), (.0038, 1)], 'virole', 12); tournage((.073, 0, 0), (.081, 0, 0), [(.0035, 0), (.0036, .7), (.0022, 1)], 'gomme', 12)
with G.at(.048, -.080, .0095, rz=.5): bx(-.018, .004, -.008, .008, 0, .009, 'gommeB', .002); bx(.004, .018, -.0075, .0075, .0005, .0085, 'gomme', .003)
# ---- le panier à linge en plastique rose ajouré, le linge qui déborde
for n, c in dict(rose='#ee86b4', roseF='#d4669a', l0='#3a58c8', l1='#f3efe5', l2='#cc3a3a', l3='#2b2b30', l4='#7cc3dd', l5='#e8c95a').items(): mt(n, c, .5 if n[0] == 'r' else .03, .22 if n[0] == 'r' else .95)
G.objet('panier'); rp = lambda z: .222+.047*z/.55; nb = fi(26, 18); a = lambda i: i*2*pi/nb
lathe(0, 0, 0, [(.21, 0), (.224, .004), (.228, .05), (.222, .05), (.218, .012), (0, .012)], 'rose', 52, L=9, ferme=False)
for z0, z1 in ((.045, .075), (.262, .292), (.455, .555)): lathe(0, 0, 0, [(rp(z0), z0), (rp(z1), z1), (rp(z1)-.005, z1), (rp(z0)-.005, z0), (rp(z0), z0)], 'rose', 52, L=9, ferme=False)
for (z0, z1) in ((.075, .262), (.292, .455)):
    for i in range(nb):
        for s in S2: nz = fi(6, 4); nappe([[((rp(z)-e)*math.cos(t), (rp(z)-e)*math.sin(t), z) for t, e in ((q-w, 0), (q+w, 0), (q+w, .0045), (q-w, .0045))] for z, q, w in [(z0+(z1-z0)*u, a(i)+s*u*2*pi/nb*1.0, .016) for u in np.linspace(0, 1, nz)]], 'rose', ferme=True, L=9, vers='dehors')
tube([(.274*math.cos(t), .274*math.sin(t), .556) for t in np.linspace(0, 2*pi, fi(64, 32))], .010, 'rose', 10)
for s in S2: lisr([(s*.268, -.075, .50), (s*.302, -.062, .520), (s*.308, 0, .524), (s*.302, .062, .520), (s*.268, .075, .50)], [.008, .010, .011, .010, .008], 'roseF', 10, 6)
def linge(x, y, z, r, m, k, plat=.55, pend=None):   # un vêtement en boule : des plis ; un pan qui passe par-dessus le bord
    nu, nv = fi(44, 22), fi(16, 9); q = np.random.default_rng(k); ph = q.uniform(0, 6.3, 6); O_ = []
    for v in np.linspace(-.35, pi/2, nv):
        R = []
        for i in range(nu): t = i*2*pi/nu; w = 1+.10*math.sin(3*t+ph[0]+v)+.075*math.sin(7*t+ph[1]+2*v)+.05*math.sin(13*t+ph[2]-3*v)+.05*math.sin(9*v+ph[3]+2*t); R.append((x+r*w*math.cos(v)*math.cos(t), y+r*w*math.cos(v)*math.sin(t), z+r*plat*(math.sin(v)*(1+.10*math.sin(5*t+ph[4]))+.05*math.sin(11*t+6*v+ph[5]))))
        O_.append(R)
    nappe(O_, m, ferme=True, L=9, vers='dehors')
    if pend: b, l, w = pend; nl = fi(16, 9); nappe([[(lambda rr, zz, t: (rr*math.cos(t), rr*math.sin(t), zz))((.17+.115*min(1, u*3.2) if u < .32 else .289+.010*math.sin(u*9+j*1.3)+.008*math.sin(j*1.9)), (.612-.035*(u/.32)**2 if u < .32 else .577-l*(u-.32)/.68)+.004*math.sin(j*2.1), b+w*(j/8-.5)*(1+.15*u)) for j in range(9)] for u in np.linspace(0, 1, nl)], m, L=9, vers='dehors')
linge(.07, .02, .55, .135, 'l0', 1); linge(-.10, -.07, .565, .125, 'l1', 2, pend=(-2.3, .26, .75)); linge(.09, -.12, .55, .11, 'l2', 3, pend=(-.75, .20, .42)); linge(-.06, .12, .57, .125, 'l3', 4); linge(.13, .12, .57, .10, 'l4', 5); linge(-.01, 0, .60, .10, 'l5', 6, .6)
SANS = (); CIBLES = dict(minitel=.34, poupees=.32, formica=.40, borne=.42, gendarme=.42, capucine=.36, cheval=.32, papier=.32, journaux=.32, carnet=.32, panier=.34)

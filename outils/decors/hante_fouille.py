# Ce qu'on fouille dans l'appartement hanté : les tiroirs, les couvercles, les coussins... chacun autour de son pivot (lu par hante.py après hante_meubles.py) ; et les bricoles qu'on y trouve
def tiroir(w, h, d, m, mi, p, *a):   # la façade en y=0 vers -y, la caisse derrière, son papier de fond
    bouge(-w/2, w/2, 0, h, 0, m, *a); p(); q = w/2-.022; b = h-.040
    for s in S2: x0, x1 = sorted((s*q, s*(q-.010))); bx(x0, x1, .002, d, .014, b, mi, .002, L=.12)
    bx(-q, q, d-.010, d, .014, b, mi, .002, L=.12); bx(-q, q, .0005, .010, .014, b+.012, mi, .002, L=.12); bx(-q, q, .002, d, .012, .020, mi, .001, L=.12); nappe([[(x, y, .0235+.0014*sin(x*31+y*17)*sin(y*23)) for x in np.linspace(-q+.011, q-.011, fi(14, 7))] for y in np.linspace(.012, d-.012, fi(10, 5))], 'cre2', vers=(0, 0, 1), L=.12)
ZT = .0252   # le fond des tiroirs ; ce qui traîne dedans laisse libre le milieu, où se trouvent les trouvailles
def enveloppe(x, y, a, m='cre', w=.055, h=.037, z=ZT):
    with G.at(x, y, z, rz=a): bx(-w, w, -h, h, 0, .0018, m, .0004); [lisr([(s*w*.97, h*.95, .0021), (0, -.004, .0024)], .0006, 'brun', 4, 1) for s in S2]; bx(w-.018, w-.005, -h+.005, -h+.020, .0018, .0022, 'rou2', .0001)
def carte(x, y, a, k, z=ZT):
    with G.at(x, y, z, rz=a): bx(-.028, .028, -.044, .044, 0, .0008, 'bla', .0002); c = ('rou', 'noir')[k % 2]; [boule(u, v, .0009, .006, c, (1, 1.2, .08), 8, 5) for u, v in ((0, 0), (-.014, .024), (.014, -.024), (.014, .024), (-.014, -.024))[:2+k % 4]]
def crayon(x, y, a, m, l=.13, r=.0036):
    with G.at(x, y, ZT+r, rz=a): tournage((-l/2, 0, 0), (l/2, 0, 0), [(r, 0), (r, .88), (r*.25, .98), (0, 1)], m, 7)
def tournevis(x, y, a):
    with G.at(x, y, ZT+.010, rz=a): tournage((-.09, 0, 0), (-.01, 0, 0), [(.006, 0), (.011, .15), (.009, .5), (.011, .85), (.006, 1)], 'rou', 10); tournage((-.01, 0, 0), (.09, 0, -.004), [(.0032, 0), (.0030, .9), (.0045, 1)], 'chr', 8)
def bobine(x, y, m, z=ZT): lathe(x, y, z, [(.011, 0), (.012, .002), (.009, .004), (.0105, .006), (.0105, .020), (.009, .022), (.012, .024), (.011, .026), (0, .026)], m, 16)
def bazar_b():
    [carte(-.40+.035*k, .10+.018*(k*7 % 3), .4*k-.7, k, ZT+.0009*k) for k in range(6)]; enveloppe(-.24, .20, .3); enveloppe(-.22, .22, -.15, 'jau', z=ZT+.002); tournevis(-.20, .07, .25); [bobine(.20+.032*k, .07+.02*(k % 2), ('rou', 'ble', 'ver', 'noir')[k]) for k in range(4)]; bx(.31, .43, .05, .13, ZT, ZT+.026, 'ver2', .003); bx(.325, .415, .065, .115, ZT+.0258, ZT+.0265, 'jau', .0002); lisr([(.18+.05*cos(t)*(1+.1*sin(t*3)), .20+.035*sin(t)*(1+.12*cos(t*2.3)), ZT+.004+.0012*t) for t in np.linspace(0, 19, fi(80, 40))], .0016, 'cord', 5, 1); [boule(.36+.02*k, .21-.01*(k % 2), ZT+.006, .006, 'chr', (1.7, .8, .8), 9, 6) for k in range(3)]
def bazar_c():   # les mouchoirs pliés, un peigne, les flacons (les photos de famille sont posées par le jeu, à droite)
    for k, (x, y, a, m) in enumerate(((-.33, .10, .06, 'dra'), (-.325, .105, -.05, 'edr'), (-.33, .22, .02, 'cre'))): 
        with G.at(x, y, ZT+(.010 if k == 1 else 0), rz=a): galbe(-.060, .060, -.050, .050, 0, .011, m, r=.006, nu=30); bx(-.058, .058, -.002, .0, .0108, .0114, 'bla2', .0001)
    with G.at(-.19, .21, ZT, rz=.4): bx(-.055, .055, .006, .014, 0, .004, 'brun', .001); [bx(-.053+.0056*i, -.0505+.0056*i, -.014, .008, .001, .003, 'brun', .0003) for i in range(20)]
    bobine(-.20, .08, 'rou2'); [boule(-.155+.010*cos(k*.9)*k*.35, .125+.010*sin(k*.9)*k*.35, ZT+.004, .004, 'cre', nu=9, nv=6) for k in range(16)]   # un collier de perles
def bazar_v(): lathe(-.095, .06, ZT, [(.014, 0), (.015, .002), (.015, .036), (.010, .042), (.012, .044), (.012, .054), (0, .055)], 'ora2', 18); enveloppe(.085, .16, 1.3); [lisr([(.085+s*.022+.017*cos(t), .06+.014*sin(t), ZT+.003) for t in np.linspace(0, 2*pi, 17)], .0013, 'noir', 5, 1) for s in S2]; lisr([(.080, .062, ZT+.004), (.085, .066, ZT+.005), (.090, .062, ZT+.004)], .0012, 'noir', 5, 2); [boule(-.085+.030*cos(k*.33), .17+.036*sin(k*.33), ZT+.003, .0030, 'noy', nu=8, nv=5) for k in range(19)]
def bazar_j(): [crayon(-.075+.012*k, .28+.012*(k % 2), 1.45+.13*k, c) for k, c in enumerate(('rou', 'ble', 'ver', 'jau', 'ora'))]; bx(.050, .118, .06, .09, ZT, ZT+.010, 'ros', .003); bx(-.115, -.090, .03, .20, ZT, ZT+.0025, 'pin', .0005); [bx(-.115, -.108 if k % 5 else -.102, .034+.0082*k, .0346+.0082*k, ZT+.0024, ZT+.0029, 'noir', .0001) for k in range(20)]; enveloppe(.06, .24, -.3, 'ble2', .045, .06); [bx(.04+.012*k, .05+.012*k, .13, .15, ZT, ZT+.008, ('rou', 'jau', 'ver2')[k], .001) for k in range(3)]
def bazar_f(): [nappe([[(x+u*.020*cos(a)-v*.014*sin(a), y+u*.020*sin(a)+v*.014*cos(a), ZT+.004*abs(u*v)+.003*u*u) for u in np.linspace(-1, 1, 5)] for v in np.linspace(-1, 1, 4)], 'rou2', double=True, L=9) for x, y, a in RG_F.uniform((-.26, .03, 0), (.26, .25, 6), (26, 3)) if abs(x) > .07 or y > .17]; [lisr([(x, y, ZT+.003), (x+.035*cos(a), y+.035*sin(a), ZT+.003)], [.0022, .0008], 'rui', 6, 1) for x, y, a in RG_F.uniform((-.25, .04, 0), (.25, .24, 6), (9, 3))]; lathe(-.20, .08, ZT, [(.016, 0), (.017, .004), (.015, .030), (.010, .034), (0, .030)], 'cre2', 16); enveloppe(.18, .10, .5, 'sale')
RG_F = np.random.default_rng(31)
def tir_b(): tiroir(1.0, .182, .34, 'teck', 'teck2', lambda: [poignee(x, -.028, .107) for x in (-.25, .25)], .024, .017, .014); bazar_b()
def tir_c(): tiroir(.864, .188, .34, 'noy', 'noy2', lambda: [poignee(x, -.028, .110, .048) for x in (-.24, .24)], .022, .015, .018, .007); tournage((0, -.032, .113), (0, -.038, .113), [(.012, 0), (.010, 1)], 'lai', 12); bazar_c()
def tir_v(): tiroir(.300, .118, .25, 'noy', 'noy2', lambda: bouton(0, -.022, .059, .013), .018, .014, .010, .006); bazar_v()
def tir_j(): tiroir(.280, .173, .38, 'pin', 'pin2', lambda: bouton(0, -.019, .087, .014, 'rou'), .020, .015, .005, .004); bazar_j()
def tir_f(): tiroir(.600, .195, .29, 'noy', 'noy2', lambda: [poignee(x, -.024, .112, .042) for x in (-.17, .17)], .020, .014, .014, .006); bazar_f()
def cous(): coussin_(-.305, .305, 0, .705, 0, .23, 'vel', .30, .26, 1, None, 'vel2', 1)
def mags(): imprime(0, .290, .400, .007, .020)   # le journal
def lampc():
    with G.at(-4.05, -.42, -.49): lathe(4.05, .42, .49, [(.082, 0), (.080, .015), (.045, .055), (.032, .10), (.036, .15), (.045, .19)], 'ora', 48, ferme=False); lat(4.05, .42, .645, [(.176, -.004), (.193, 0), (.196, .010), (.182, .062), (.140, .120), (.075, .158), (.002, .170)], 'ora', 72, 4, ferme=False); lathe(4.05, .42, .655, [(.18, 0), (.168, .045), (.12, .11)], 'amp', 30, ferme=False)
def poch():   # la pochette du disque : un soleil orange sur fond brun
    bx(0, .009, -.145, .145, 0, .306, 'brun', .0012); [G.add([(.0094+.0002*k, r*cos(a), .165+r*sin(a)) for a in np.linspace(0, 2*pi, 40, endpoint=False)], [np.arange(40)[None]], c, L=9) for k, (r, c) in enumerate(((.105, 'ora2'), (.085, 'ora'), (.065, 'jau'), (.045, 'cre')))]; bx(.0092, .0098, -.12, .06, .020, .032, 'cre', .0001)
def or_p():
    with G.at(0, 0, 0, rx=.30): coussin_(-.345, .345, -.215, .215, -.080, .095, 'dra', .45, .30, 1.7, None, 'dra2', -3)
def or_f():
    with G.at(0, 0, 0, ry=-1.18, rz=.03): coussin_(-.215, .215, -.325, .325, -.080, .095, 'drb', .45, .24, 1.8, None, 'bla2', 4)
def bsh():   # la boîte à chaussures, son papier de soie
    for q in ((-.16, .16, -.095, -.092, 0, .105), (-.16, .16, .092, .095, 0, .105), (-.16, -.157, -.095, .095, 0, .105), (.157, .16, -.095, .095, 0, .105), (-.16, .16, -.095, .095, 0, .003)): bx(*q, 'kra', .0008, L=.1)
    nappe([[(x, y, .012+.010*abs(sin(x*37+y*19))+.012*abs(sin(y*53-x*21))) for x in np.linspace(-.155, .155, fi(26, 12))] for y in np.linspace(-.090, .090, fi(18, 9))], 'cre', double=True, L=.1)
def bshc(): bx(-.164, .164, -.099, .099, .020, .024, 'kra', .001, L=.1); [bx(*q, 'kra', .0008, L=.1) for q in ((-.164, .164, -.099, -.096, -.004, .022), (-.164, .164, .096, .099, -.004, .022), (-.164, -.161, -.099, .099, -.004, .022), (.161, .164, -.099, .099, -.004, .022))]; bx(-.07, .07, -.03, .03, .0238, .0246, 'cre2', .0002)
def couv(): lathe(0, 0, 0, [(.112, 0), (.125, .000), (.125, .004), (.116, .006), (.100, .024), (.055, .042), (.022, .048), (.014, .054), (.014, .064), (.024, .070), (.024, .082), (0, .088)], 'ora', 40); lathe(0, 0, 0, [(.112, 0), (.098, .018), (.05, .036), (0, .040)], 'cre2', 36, ferme=False)
def port_e(): bouge(0, .605, 0, .520, 0, 'fgr', .030, .018, .006, .005); poignee(.30, -.020, .465, .06, 'chr'); bx(.004, .601, 0, .012, .004, .516, 'fgr2', .002, L=.2)
def fruit(c): lat(0, 0, -.031, [(.002, .006), (.012, .001), (.026, .010), (.036, .028), (.036, .042), (.026, .058), (.012, .062), (.002, .054)], c, 34, 5); lisr([(0, 0, .022), (.002, .001, .034), (.007, .001, .046)], [.0012, .0012, .0020], 'brun', 6, 3)
def couvb(): lathe(0, 0, 0, [(.041, -.010), (.043, .0), (.049, .0), (.049, .016), (.040, .024), (.010, .028), (.012, .038), (0, .042)], 'ora', 28)
def cubes():
    with G.at(-.18, .16, -.052):
        for i, (x, z, a, c) in enumerate(((.12, .052, .2, 'rou'), (.24, .052, -.3, 'ble'), (.18, .132, .5, 'jau'), (.40, .052, .1, 'ver'))):
            with G.at(x, -.16, z, rz=a): galbe(-.040, .040, -.040, .040, 0, .080, c, r=.010, e=.16, nu=28); boule(0, 0, .0795, .022, 'cre2', (1, 1, .10), 16, 6)
def annu(): bx(-.09, .09, -.12, .10, 0, .020, 'pap', .004); bx(-.075, .075, -.03, .07, .0198, .0206, 'jau', .0002); bx(-.06, .06, -.09, -.075, .0198, .0206, 'brun', .0002)
def imper():
    with G.at(.09, 0, 0):
        n = fi(110, 60); nappe([[(-.09+(.05+.15*lisser(t/.14)+.02*t+.008*sin(a*9)*t)*sin(a)*1.05, -.095+(.022+.060*t**.6)*(-cos(a))*(1+(.10+.18*t)*sin(a*8+1.5*sin(a*3))), .02-.08*lisser(t/.14)-.95*t) for a in np.linspace(-pi, pi, n)] for t in np.linspace(0, 1, fi(22, 10))], 'gaba', vers='dehors', L=9); [lisr([(-.09+s*.135, -.095, -.10), (-.09+s*.190, -.105, -.38), (-.09+s*.205, -.118, -.55), (-.09+s*.185, -.135, -.76)], [.048, .046, .042, .046], 'gaba', 13, 7) for s in S2]; lisr([(-.09, -.180, -.12), (-.088, -.195, -.5), (-.086, -.200, -.90)], .0035, 'gaba2', 5, 4); [boule(-.105, -.186-.012*t, -.20-.6*t, .010, 'brun', (1, .4, 1), 10, 6) for t in (0, .33, .66, 1)]; lisr([(-.20, -.135, -.03), (-.09, -.165, -.075), (.02, -.135, -.03)], [.018, .026, .018], 'gaba', 9, 6)
def toile_p(p, q, m):   # la toile roulée d'un parapluie : huit pans enroulés, la bride, la pointe
    p, q = V3(p), V3(q); n = fi(64, 40); T_ = np.linspace(0, 1, fi(26, 14)); r = lambda t: float(np.interp(t, (0, .05, .12, .45, .80, .96, 1), (.005, .008, .017, .029, .026, .012, .009))); nappe([[tuple(p+(q-p)*t+V3((cos(a)*r(t)*(.80+.24*abs(sin(4*a+3.0*t))**.6), sin(a)*r(t)*(.80+.24*abs(sin(4*a+3.0*t))**.6), 0))) for a in np.linspace(0, 2*pi, n)] for t in T_], m, double=True, L=9); tournage(tuple(p-(q-p)*.055), tuple(p+(q-p)*.02), [(.0025, 0), (.0045, .2), (.0060, .6), (.0080, .8), (.0060, 1)], 'chr', 10); c = p+(q-p)*.62; anneau(c[0], c[1], c[2], .0285, .0040, 'noir', 'z', 26, 6)
def paraps():
    with G.at(0, .18, 0): [(toile_p((dx, -.18+dy, .04), (dx*1.8, -.18+dy*1.8, .70), m), lisr([(dx*1.8, -.18+dy*1.8, .70), (dx*2.0, -.18+dy*2.0, .84), (dx*2.0+.02, -.18+dy*2.0, .895), (dx*2.0+.06, -.18+dy*2.0, .895), (dx*2.0+.075, -.18+dy*2.0, .855)], .0095, 'teck2', 10, 6)) for dx, dy, m in ((.03, .02, 'noir'), (-.04, -.02, 'ver2'))]
def pail():   # le paillasson de coco : ses brins serrés, le mot tissé
    rond(0, .5, -.32, .32, 0, .014, 'coco', .03, .005); nappe([[(.018+.464*v, -.302+.604*t, .0205+.0012*sin(t*90)*sin(v*70)) for t in np.linspace(0, 1, fi(30, 12))] for v in np.linspace(0, 1, fi(24, 10))], 'tab', uv=[(.997-.494*t, .003+.494*v) for v in np.linspace(0, 1, fi(24, 10)) for t in np.linspace(0, 1, fi(30, 12))], vers=(0, 0, 1), L=9)
    for k in range(fi(2600, 700)): e = RG_F.random()*2*(.464+.604); x, y = (.018+min(e, .464), -.302) if e < .464 else (.482, -.302+e-.464) if e < 1.068 else (.482-(e-1.068), .302) if e < 1.532 else (.018, .302-(e-1.532)); x += RG_F.uniform(-.006, .006); y += RG_F.uniform(-.006, .006); w = RG_F.uniform(-.010, .010, 2); G.add([(x-.0016, y, .010), (x+.0016, y, .010), (x+w[0], y+w[1], .0245)], [np.array([[0, 1, 2]])], 'coco', L=9)
def edred():
    X0 = -2.02
    n, k = fi(70, 30), fi(80, 34); T = lambda y: lisser((abs(y)-.60)/.15); h = lambda x, y: .436+.010*sin(x*9+y*5)+.008*sin(y*13-x*7)+.005*sin(x*23+y*17)-.060*T(y)   # le drap, froissé
    f = lambda x, y: h(x, y)+.046+.020*sin(x*6+2*sin(y*3))*sin(y*5+x)+.030*math.exp(-((x+1.05+.25*sin(y*4))/.10)**2)+.012*sin(x*19+y*11); L_ = lambda y: -.98+.16*sin(y*4+.6)   # l'édredon rose, repoussé
    nappe([[(X0-.015+(L_(y)-X0)*t, y*1.045, f(X0+(L_(y)-X0)*t, y)-.045*T(y)*1.0) for y in np.linspace(-.76, .76, k)] for t in np.linspace(0, 1, n)], 'edr', vers=(0, 0, 1), L=9); [nappe([[(X0-.015+(L_(s*.76)-X0)*t, s*(.794+.02*sin(t*23)*q), f(X0+(L_(s*.76)-X0)*t, s*.76)-.045-(.17+.03*sin(t*7+s))*q) for t in np.linspace(0, 1, n)] for q in np.linspace(0, 1, 6)], 'edr', double=True, L=9) for s in S2]; nappe([[(X0-.015-.02*q, y*1.045, f(X0, y)-.045*T(y)-.16*q) for y in np.linspace(-.76, .76, k)] for q in np.linspace(0, 1, 5)], 'edr', double=True, L=9)
    [lisr([(X0+(L_(y)-X0)*t, y, f(X0+(L_(y)-X0)*t, y)+.002) for t in np.linspace(.03, .97, 14)], .0035, 'edr2', 5, 2) for y in np.linspace(-.55, .55, 6)]

# ————— les bricoles
def i_billes(): [boule(x, y, r, r, c, nu=16, nv=11) for x, y, r, c in ((-.02, .0, .009, 'ble'), (.012, .014, .008, 'ver'), (.004, -.018, .008, 'rou'), (.034, -.004, .012, 'ble2'), (-.034, .022, .008, 'ora'))]
def i_francs(): [tournage((x, y, z), (x, y, z+.0022), [(r*.94, 0), (r, .15), (r, .85), (r*.94, 1)], c, 24) or anneau(x, y, z+.0022, r*.82, .0004, c, 'z', 22, 4) for x, y, z, r, c in ((-.018, 0, 0, .013, 'chr'), (.004, .010, .0022, .0115, 'lai'), (.024, -.006, 0, .0145, 'chr'), (-.004, -.022, 0, .010, 'lai'))]
def i_photo():   # une vieille photo ; à la place des gens, on a gratté
    f = lambda x, y: .004+.010*(abs(x)/.06)**2; nappe([[(x, y, f(x, y)) for x in np.linspace(-.060, .060, 9)] for y in (-.043, .043)], 'cre', double=True, L=9); nappe([[(x, y, f(x, y)+.0006) for x in np.linspace(-.053, .053, 9)] for y in (-.036, .036)], 'sat2', double=True, L=9); nappe([[(x, y, f(x, y)+.0010) for x in np.linspace(-.053, .053, 9)] for y in (-.036, -.010)], 'brun', double=True, L=9)
    for k, x in enumerate((-.030, -.008, .014, .034)):
        h = (.020, .026, .012, .008)[k]; nappe([[(x+u*.008, y, f(x, y)+.0014) for u in np.linspace(-1, 1, 3)] for y in (-.030, -.012+h*.5)], 'noir', double=True, L=9); [lisr([(x-.007+.0024*j, -.012+h*.5-.004, f(x, 0)+.0020), (x-.004+.0024*j, -.012+h*.5+.012, f(x, 0)+.0020)], .0007, 'cre', 4, 1) for j in range(5)]
def i_boutons(): [lathe(x, y, z, [(r*.7, 0), (r, .001), (r, .0025), (r*.85, .0032), (r*.7, .0022), (0, .0022)], c, 20) or [boule(x+s*r*.22, y, z+.0024, .0011, 'noir', nu=6, nv=4) for s in S2] for x, y, z, r, c in ((-.02, 0, 0, .010, 'rou'), (.006, .012, 0, .008, 'cre'), (.012, -.010, .001, .011, 'ble'), (.034, .004, 0, .007, 'ver2'), (-.034, .018, 0, .009, 'noir'), (-.008, -.024, 0, .008, 'ora'))]
def i_casset(): bx(-.050, .050, -.032, .032, 0, .011, 'gris', .002); bx(-.044, .044, -.012, .026, .0108, .0114, 'cre', .0002); [tournage((s*.021, .004, .0112), (s*.021, .004, .0120), [(.0065, 0), (.006, 1)], 'noir', 14) for s in S2]; [bx(-.040, .030-.02*k, .017-.005*k, .0185-.005*k, .0113, .0118, 'rou2', .0001) for k in (0, 1)]
def i_dent():   # la boîte d'allumettes, une dent de lait sur du coton
    [bx(*q, .001) for q in ((-.028, .028, -.018, .018, 0, .001, 'cre2'), (-.028, .028, -.018, -.017, 0, .012, 'cre2'), (-.028, .028, .017, .018, 0, .012, 'cre2'), (-.028, -.027, -.018, .018, 0, .012, 'cre2'), (.027, .028, -.018, .018, 0, .012, 'cre2'))]; [boule(-.018+.009*k, .006*sin(k*2.), .006, .008, 'bla', (1.1, 1.2, .6), 10, 7) for k in range(5)]; boule(0, 0, .0125, .0045, 'cre', (1, .8, .8), 12, 8); [lisr([(.001*s, .0015*s, .011), (.006, .002*s, .0125)], [.002, .0007], 'cre', 6, 2) for s in S2]; bx(.034, .092, -.020, .020, 0, .014, 'rou2', .001); bx(.044, .082, -.014, .014, .0138, .0143, 'jau', .0002)
def i_cheveux():   # une poignée de cheveux mouillés
    R_ = np.random.default_rng(13)
    for k in range(fi(70, 34)): a, r, w = R_.uniform(0, 6.28), R_.uniform(.02, .10), R_.uniform(1.5, 4.5); c = R_.uniform(-.03, .03, 2); lisr([(c[0]+r*(1+.3*sin(t*2+k))*cos(a+t*w), c[1]+r*.62*(1+.3*cos(t*1.7+k))*sin(a+t*w), .004+.018*R_.random()*sin(pi*t)+.004*(k % 4)) for t in np.linspace(0, 1, 8)], [.0010, .0014, .0005], 'noir', 5, 3)
KITS_F = dict(tir_b=tir_b, tir_c=tir_c, tir_v=tir_v, tir_j=tir_j, tir_f=tir_f, cous=cous, mags=mags, lampc=lampc, poch=poch, or_p=or_p, or_f=or_f, bsh=bsh, bshc=bshc, couv=couv, port_e=port_e, fr0=lambda: fruit('ver2'), fr1=lambda: fruit('brun'), fr2=lambda: fruit('sat2'), couvb=couvb, cubes=cubes, annu=annu, imper=imper, paraps=paraps, pail=pail, edred=edred, i_billes=i_billes, i_francs=i_francs, i_photo=i_photo, i_boutons=i_boutons, i_casset=i_casset, i_dent=i_dent, i_cheveux=i_cheveux)

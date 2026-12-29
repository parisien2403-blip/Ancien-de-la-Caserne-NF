# Ce que la famille a demandé en plus dans l'appartement hanté : le poupon de la photo (cheveux blonds en bataille, pull blanc rayé de rose et de bleu, collants), le landau de la chambre des parents (lu par hante.py après hante_photos.py)
for n, c, t, e in (('vin', '#c88a62', None, 1), ('vin2', '#a9603f', None, 1), ('blo', '#d9bd84', None, 1), ('blo2', '#a88650', None, 1), ('pul', '#e9e3d4', 'h79tis', .05), ('pulo', '#ffffff', 'h79pul', .086), ('col', '#ded6c4', 'h79tis', .035), ('lan', '#1b2740', 'h79laq', .4), ('lanc', '#1d2a45', 'h79lin', .10), ('land', '#d8d0bc', 'h79lin', .10), ('pneu', '#b9b2a0', 'h79laq', .3)): M(n, c, t, e)
def modele(cle, f, faces, m, L=9):   # une forme modelée dans la glaise, gardée d'une fois sur l'autre
    c = cle+str(MOB)
    if c not in CP: CP[c] = f().peau(2)
    V, F = CP[c]; V, F = reduire(V, F, faces); G.add(V, F, m, L=L, ang=180); return V, F
def poupon():   # assis, les jambes devant ; il regarde vers -y ; 25 cm de haut sans la tête ; le bras droit levé, comme sur la photo
    def corps_():
        g = Glaise((-.17, -.30, -.01), (.17, .13, .30), fi(.0024, .0042))
        g.ell((0, .010, .075), (.078, .066, .080), .01); g.ell((0, .004, .150), (.070, .054, .085), .03); g.cone((0, 0, .20), (0, 0, .245), .040, .030, .02); [g.meche([(s*.058, .0, .205), (s*.098, -.018, .180+(.035 if s < 0 else -.03)), (s*(.118 if s < 0 else .110), -.052, .150+(.095 if s < 0 else -.045))], [.031, .027, .026], .016, 6) for s in S2]
        [g.meche([(a, -.060, .062+.004*sin(a*60)), (a+.01, -.066, .11), (a-.006, -.052, .16)], [.003, .005, .002], .012, 5, True) for a in (-.045, -.012, .026, .052)]; [g.meche([(s*.086, -.040, .200+(.05 if s < 0 else -.055)), (s*.100, -.006, .20+(.02 if s < 0 else -.045))], [.002, .004], .008, 5, True) for s in S2]; return g
    c = 'ppc'+str(MOB)
    if c not in CP: CP[c] = corps_().peau(2)
    V, F = CP[c]; V, F = reduire(V, F, fi(9000, 2400)); V = np.asarray(V); w = lisser((np.abs(V[:, 0])-.066)/.030); d = V[:, 2]*(1-w)+(np.abs(V[:, 0])*1.15+.060)*w; G.add(V, F, 'pulo', uv=np.stack([V[:, 0]*(1-w)+V[:, 2]*w+V[:, 1], d], 1), L=9, ang=180)   # (les rayures du tricot suivent le corps, puis les manches)
    def jambes():
        g = Glaise((-.17, -.31, -.01), (.17, .06, .13), fi(.0024, .0042))
        for s in S2: g.meche([(s*.040, .0, .052), (s*.060, -.095, .058), (s*.074, -.185, .040), (s*.084, -.232, .036)], [.047, .040, .030, .024], .012, 7); g.meche([(s*.084, -.232, .034), (s*.090, -.262, .052), (s*.094, -.268, .082)], [.025, .024, .016], .012, 5); [g.meche([(s*.060-.032, y, .075), (s*.060, y-.006, .098), (s*.060+.034, y, .072)], [.002, .003, .002], .006, 5, True) for y in (-.120, -.165)]
        return g
    modele('ppj', jambes, fi(6000, 1800), 'col')
    for s in S2:   # les mains de vinyle, les doigts courts écartés
        p = np.array((s*(.121 if s < 0 else .111), -.066, .262 if s < 0 else .094)); w = np.array((0, -.25, 1.) if s < 0 else (0, -1., -.35)); w /= np.linalg.norm(w); u = np.array((1., 0, 0)); boule(*(p+w*.012), .0175, 'vin', (1, .8, 1.), 14, 10)
        [lisr([tuple(p+w*.016+u*a*.011), tuple(p+w*.034+u*a*.016+np.array((0, -.005, 0))), tuple(p+w*.044+u*a*.017+np.array((0, -.012, 0)))], [.0062, .0056, .0040], 'vin', 8, 5) for a in (-1, -.33, .33, 1)]; lisr([tuple(p+w*.008-u*s*.012), tuple(p+w*.022-u*s*.026)], [.0066, .0044], 'vin', 8, 4)
        anneau(p[0], p[1]+.004, p[2]-(.004 if s < 0 else -.004), .0215, .0045, 'rou2', 'z' if s < 0 else 'y', 24, 7)
    anneau(0, -.002, .240, .036, .0055, 'rou2', 'z', 32, 8); [lisr([(0, -.040, .236), (s*.018, -.048, .246), (s*.026, -.047, .232), (0, -.041, .234)], .0028, 'rou2', 6, 5) for s in S2]; [lisr([(0, -.042, .235), (s*.008, -.052, .215), (s*.013, -.057, .200)], .0024, 'rou2', 6, 4) for s in S2]
def poupon_t():   # la tête de vinyle : les joues rondes, la bouche en cœur entrouverte, un œil dormeur qui se ferme mal ; l'origine au cou
    def crane():
        g = Glaise((-.092, -.095, -.03), (.092, .092, .165), fi(.0015, .0026)); g.cone((0, 0, -.022), (0, 0, .03), .026, .030, .01); g.ell((0, .008, .088), (.069, .072, .070), .004); g.ell((0, -.018, .050), (.053, .050, .044), .026); [g.ell((s*.034, -.043, .046), (.021, .017, .018), .014) for s in S2]; g.ell((0, -.052, .017), (.017, .012, .012), .014); g.ell((0, -.0715, .062), (.0085, .0085, .0070), .008); [g.ell((s*.0055, -.0745, .0585), (.0016, .003, .0014), .002, True) for s in S2]
        [g.ell((s*.0255, -.0665, .078), (.0145, .010, .0100), .006, True) for s in S2]; [g.meche([(s*.010, -.064, .092), (s*.026, -.066, .097), (s*.044, -.054, .090)], [.002, .0034, .002], .008, 6) for s in S2]; [g.ell((s*.070, .010, .066), (.008, .013, .018), .005) for s in S2]; [g.ell((s*.0755, .004, .068), (.004, .007, .010), .004, True) for s in S2]
        g.ell((0, -.0645, .0330), (.0135, .008, .0062), .004); g.ell((0, -.0610, .0235), (.0105, .008, .0056), .004); g.ell((0, -.0700, .0285), (.0085, .0075, .0030), .002, True); return g
    modele('ppt', crane, fi(15000, 3600), 'vin'); boule(0, -.0600, .0285, .0070, 'noir', (1.1, .5, .55), 12, 8); lisr([(-.011, -.0685, .0340), (-.004, -.0725, .0372), (0, -.0722, .0355), (.004, -.0725, .0372), (.011, -.0685, .0340)], [.0008, .0022, .0018, .0022, .0008], 'vin2', 7, 5); lisr([(-.009, -.0668, .0240), (0, -.0700, .0218), (.009, -.0668, .0240)], [.0008, .0026, .0008], 'vin2', 7, 5)
    for s in S2:
        c = (s*.0255, -.0530, .078); boule(*c, .0142, 'oei', (1, 1, .92), 22, 14); boule(c[0], c[1]-.0100, c[2], .0088, 'oeb', (1, .50, 1), 20, 12); boule(c[0], c[1]-.0126, c[2], .0044, 'noir', (1, .52, 1), 14, 8); b = -.10 if s > 0 else .62   # (la paupière : l'œil gauche tombe à moitié)
        nappe([[(c[0]+.0152*sin(a)*cos(t), c[1]-.0152*cos(a)*cos(t), c[2]+.0142*sin(t)) for a in np.linspace(-1.3, 1.3, fi(18, 9))] for t in np.linspace(.45-b*.75, 1.35, fi(9, 5))], 'vin2', double=True, L=9); t = .45-b*.75
        [lisr([(c[0]+.0155*sin(a)*cos(t), c[1]-.0155*cos(a)*cos(t), c[2]+.0145*sin(t)), (c[0]+.0205*sin(a*1.1)*cos(t), c[1]-.0215*cos(a)*cos(t), c[2]+.0145*sin(t)+.0030-.006*b)], [.0005, .0002], 'brun', 4, 2) for a in np.linspace(-1.0, 1.0, fi(11, 5))]
    g = np.random.default_rng(1979)   # les cheveux : des mèches courtes plantées en rangs, plaquées et rebroussées ; quelques rangs arrachés laissent voir les trous
    N_ = fi(1500, 420)
    for k in range(N_):
        u = (k+.5)/N_; z = 1-u*1.36; a = k*2.39996; r = math.sqrt(max(0, 1-z*z)); d = np.array((r*cos(a), r*sin(a), z)); av = max(0, -d[1])
        if d[2] < .44 and d[1] < -.30 or d[2] < -.05 and abs(d[0]) > .86 and d[1] < .15: continue
        if np.linalg.norm(d-np.array((.45, -.10, .88))) < .20 and g.random() < .92: k % 2 or boule(*(d*(.0692, .0722, .0702)+(0, .008, .088)), .0009, 'brun', nu=5, nv=4); continue
        p = d*(.068, .071, .069)+(0, .008, .088); tb = np.array((g.normal(0, .42)+.3*d[0], g.normal(0, .35)-.75*av+.35*max(0, d[1]), -.85+g.normal(0, .30)+.45*(z > .8))); tb -= d*(tb@d)*.94; tb /= np.linalg.norm(tb); l = g.uniform(.026, .044); s_ = d*g.uniform(.001, .008); n_ = np.cross(d, tb); w = g.uniform(.0022, .0042)*fi(1., 1.7)
        nappe([[p+tb*l*h+d*(.0035+.0060*sin(min(1, h*1.5)*pi*.6))+s_*(h*1.3)**2+n_*w*e*(1-h**2.2)*(.7+.6*h)-d*.0010*e*e for e in (-1, 0, 1)] for h in np.linspace(0, 1, fi(6, 4))], 'blo' if g.random() < .70 else 'blo2', vers=d, L=9)
def roue_l():   # une roue du landau : le bandage blanc jauni, la jante chromée, les rayons croisés ; l'axe selon y, le centre à l'origine
    r = .195; lisr([(r*cos(a), 0, r*sin(a)) for a in np.linspace(0, 2*pi, fi(49, 27))], .0085, 'pneu', 10, 1); [lisr([((r-.012)*cos(a), y, (r-.012)*sin(a)) for a in np.linspace(0, 2*pi, fi(49, 27))], .0032, 'chr', 7, 1) for y in (-.005, .005)]; tournage((0, -.024, 0), (0, .030, 0), [(.008, 0), (.017, .06), (.012, .25), (.012, .72), (.020, .80), (.020, .90), (.013, 1), (0, 1.02)], 'chr', 20)
    for k in range(20): a = k*pi/10; q = 1 if k % 2 else -1; tube([(.012*cos(a+.9*q), .010*q, .012*sin(a+.9*q)), ((r-.012)*cos(a), 0, (r-.012)*sin(a))], .0013, 'chr', 5)
def landau():   # x : la longueur, la capote du côté +x, la poignée à l'autre bout ; 1,05 m de long ; les roues à part
    def bord(t): return (.43*SG(cos(t), .62), .205*SG(sin(t), .60))   # le bord de la nacelle, vu de dessus
    A = np.linspace(0, 2*pi, fi(80, 40), endpoint=False); lev = lambda x: .775+.055*(x/.43)**2
    pr = ((.02, .455), (.55, .458), (.74, .475), (.86, .525), (.95, .610), (.995, .700), (1, None)); R = [[(bord(t)[0]*q, bord(t)[1]*q, (lev(bord(t)[0]) if z is None else z+(.05*(bord(t)[0]/.43)**2)*((z-.455)/.3))) for t in A] for q, z in pr]; nappe(R, 'lan', ferme=True, vers='dehors', L=.06)
    R = [[(bord(t)[0]*q, bord(t)[1]*q, lev(bord(t)[0])-d+.005*sin(t*24)*(.02 < d < .20)) for t in A] for q, d in ((1.0, 0), (.965, .004), (.945, .05), (.93, .10), (.91, .17), (.88, .22), (.02, .22))]; nappe(R, 'land', ferme=True, vers=(0, 0, 1), L=.05)   # le capitonnage
    lisr([(*bord(t), lev(bord(t)[0])+.002) for t in np.r_[A[::2], A[:1]]], .0085, 'cuir2', 9, 2); lisr([(bord(t)[0]*.992, bord(t)[1]*1.008, .655+.04*(bord(t)[0]/.43)**2) for t in np.r_[A[::2], A[:1]]], .0028, 'chr', 6, 2)
    # la capote : cinq arceaux, la toile qui creuse entre eux, un accroc, la dentelle du bord
    cx, z0 = .115, .800; th = np.linspace(0, 1, fi(41, 21)); ph = np.linspace(-.05, pi, fi(33, 19))
    def cap(q, b, o=0): a = .10+1.52*q; cr = .016*abs(sin(q*5*pi))**.8*sin(b)**.6 if 0 < b < pi else 0; rr = .315-cr+o; return (cx+rr*cos(a)*(.35+.65*max(0, sin(b))**.5)*1.0 if 0 else cx-.02+rr*cos(a+0)*sin(max(.02, b))**.45, (.208-cr*.4+o)*cos(b), z0+.0+(rr*sin(a)+.02)*sin(max(.0, b))**.8)
    g = np.random.default_rng(4); nappe([[cap(q, b) for b in ph[1:]] for q in th], 'lanc', double=True, L=.05); nappe([[cap(q, b, -.006) for b in ph[1:]] for q in th], 'land', double=True, L=.06)
    [lisr([cap(q, b, .003) for b in np.linspace(.0, pi, 25)], .0036, 'chr' if q == 1 else 'lan', 7, 2) for q in (0, .2, .4, .6, .8, 1)]; B = np.linspace(.12, pi-.12, fi(120, 50)); nappe([[(lambda p, w: (p[0]-.004-.030*t-.004*w, p[1]*(1-.05*t), p[2]-.014*t+.006*w*t))(cap(1, b), sin(i*1.05)) for i, b in enumerate(B)] for t in (0, .5, 1)], 'dra', double=True, L=9)
    for s in S2: lisr([(cx-.02, s*.213, .795), (cx+.06, s*.224, .90), (cx-.02, s*.214, .985)], .0048, 'chr', 8, 6); boule(cx+.06, s*.226, .90, .010, 'chr', nu=10, nv=7); tournage((cx-.02, s*.205, .795), (cx-.02, s*.222, .795), [(.016, 0), (.016, .7), (.006, 1)], 'chr', 16)
    # le châssis : les ressorts en C, les sangles, les essieux, la poignée de porcelaine
    for s in S2:
        for e in S2: lisr([(e*.30, s*.185, .235), (e*.40, s*.190, .235), (e*.47, s*.192, .29), (e*.485, s*.192, .38), (e*.44, s*.192, .465), (e*.385, s*.192, .475), (e*.362, s*.192, .44)], [.007, .0075, .0075, .007, .0065, .006, .005], 'chr', 9, 6); nappe([[(e*(.362-.085*t)+w*.4, s*(.192-.050*t+.010*t*t), .438+.040*t*t+w) for w in (-.009, .009)] for t in np.linspace(0, 1, 6)], 'cuir2', double=True, L=9)
        lisr([(-.33, s*.186, .235), (0, s*.186, .222), (.33, s*.186, .235)], .0085, 'chr', 9, 8); lisr([(-.30, s*.186, .235), (-.40, s*.200, .42), (-.55, s*.212, .74), (-.66, s*.212, .915), (-.70, s*.205, .945)], [.0085, .0085, .0082, .0080, .0080], 'chr', 9, 7)
    tournage((-.70, -.212, .945), (-.70, .212, .945), [(.010, 0), (.015, .03), (.0135, .06), (.015, .5), (.0135, .94), (.015, .97), (.010, 1)], 'bla', 18); [tube([(x, -.215, .196), (x, .215, .196)], .0065, 'fer', 9) for x in (-.33, .33)]; [tube([(x, s*.186, .196), (x, s*.186, .236)], .007, 'fer', 8) for x in (-.33, .33) for s in S2]; [tube([(x, -.186, .235), (x, .186, .235)], .006, 'chr', 8) for x in (-.33, .33)]
    with G.at(.235, 0, .640): coussin_(-.125, .125, -.145, .145, -.030, .040, 'dra', .45, .34, 1.6, None, 'edr2', 6)   # l'oreiller, creusé par une petite tête
    f = lambda x, y: .628+.022*math.exp(-((x+.12)/.16)**2-(y/.10)**2)+.010*sin(x*24+y*9)*.6+.006*sin(y*34-x*12)-.05*lisser((abs(y)-.13)/.06)*0; lg_ = lambda x: .176*max(.25, 1-max(0, (-x-.16)/.235)**2.4)**.5; nappe([[(x, y*lg_(x), f(x, y*lg_(x))) for y in np.linspace(-1, 1, fi(26, 13))] for x in np.linspace(-.365, .105, fi(34, 16))], 'edr2', vers=(0, 0, 1), L=.05); lisr([(.107, y, f(.105, y)+.003) for y in np.linspace(-.17, .17, 14)], .010, 'dra', 8, 3)
    lisr([(.09, .0, 1.112), (.085, .004, 1.06), (.088, 0, 1.02)], .0009, 'noir', 4, 4); [(lisr([(.088, 0, 1.02), (.088+.045*cos(a), .045*sin(a), 1.012), (.088+.050*cos(a), .050*sin(a), .975-.01*(i % 2))], .0009, 'chr', 4, 4), boule(.088+.050*cos(a), .050*sin(a), .965-.01*(i % 2), .011, ('ros2', 'jau', 'ble2')[i], nu=9, nv=7)) for i, a in enumerate((.4, 2.5, 4.6))]   # le petit mobile pendu à la capote
KITS_L = dict(poupon=poupon, poupon_t=poupon_t, landau=landau, roue_l=roue_l)

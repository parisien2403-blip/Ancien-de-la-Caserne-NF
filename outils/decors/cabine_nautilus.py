# Le poste de pilotage du Nautilus : la grande vitre ovale, la voûte aux nervures de coquille, le pupitre et ses cadrans, le compas, le télégraphe, les deux fauteuils de cuir ; L les lampes, J la mer
#   python cabine_nautilus.py <dossier> [échantillons] [leger|compte]     Repère : x du jeu, y = -z du jeu (la vitre vers +y), le sol à 0
import os; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/salon_nautilus.py").read().split("# ================================================================== la coque")[0].replace("__file__", "ICI+'/x'")); _s = open(ICI+"/salon_nautilus.py").read(); exec(_s[_s.index("def pan("):_s.index("def travee(")])
W, D, H = 2.3, 1.7, 1.86; A0, B0, ZV = 1.9, .92, 1.5; LUMI = []
AR = lambda t, h=0: ((W-h)*cos(t), H+(1.0-h)*sin(t))   # la voûte : (x, z)
cuirr = ('cur', 'cur2'); m_('cur', '#7a1c16', 5); m_('cur2', '#8e2a1e', 5); m_('laqv', '#173c3c', 5); m_('v1', '#50ff80', 6); m_('v2', '#ff5040', 6); m_('v3', '#ffc850', 6); m_('v4', '#50c8ff', 6); m_('bois', '#4a2618', 1, tex='veine', ech=.5); m_('boish', '#4a2618', 1, tex='veine', ech=.5)
E_ = lambda a, e, y: ((A0+e)*cos(a), y, ZV+(B0+e)*sin(a)); T = np.linspace(0, 2*pi, F_(97, 49))
objet('cab')
with G.at(0, D, 0):   # la paroi avant, sa vitre ovale, ses deux montants
    P = []
    for a in T: d = (cos(a), sin(a)); k = 1.0; P.append(d)
    def bord(a):   # le bord de la paroi dans la direction a, depuis le centre de la vitre
        lo, hi = .5, 4.
        for _ in range(26):
            m = (lo+hi)/2; x, z = m*A0*cos(a), ZV+m*B0*sin(a); dd = z > 0 and abs(x) < W and (z < H or (x/W)**2+((z-H)/1.)**2 < 1); lo, hi = (m, hi) if dd else (lo, m)
        return lo
    BO = [bord(a) for a in T]; nappe([[(A0*cos(a)*(1-k+k*q), 0, ZV+B0*sin(a)*(1-k+k*q)) for a, q in zip(T, BO)] for k in np.linspace(0, 1, F_(7, 4))], 'laqv', vers=(0, -1, 0), L=9)
    RG = [(-.01, .26), (-.01, -.02), (.02, -.07), (.055, -.09), (.075, -.13), (.13, -.15), (.18, -.12), (.20, -.05), (.20, 0)]; nappe([[E_(a, e, y) for a in T] for e, y in RG], 'or2', vers=(0, -1, 0), L=9)
    tube([E_(a, .065, -.105) for a in T], .010, 'or1', F_(7, 4)); n = F_(110, 50); [boule(*E_(i*2*pi/n, .022, -.072), .010, 'or1', nu=5, nv=3) for i in range(n)]
    for i in range(28): a = (i+.5)*2*pi/28; c = E_(a, .13, -.15); boule(c[0], c[1], c[2], .026, 'brz2', (1, .8, 1), F_(9, 6), F_(6, 4))
    for a, r in ((pi/2, .19), (0, .16), (pi, .16)):
        c = E_(a, .10, -.13)
        with G.at(*c, ry=-(a-pi/2)): coquille(0, 0, -.05, r, 'or1', 9, .42); [volu(s*r*1.05, 0, .05, r*.45, 0 if s < 0 else pi, s, .014, 'or1') for s in S2]
    for x in (-.65, .65): h = B0*sqrt(1-(x/A0)**2); tube([(x, .10, ZV-h), (x, .10, ZV+h)], .026, 'or2', F_(9, 6)); [boule(x, .09, ZV+s*h*q, .042, 'or1', (1, 1, .6), 10, 6) for s in S2 for q in (.97, .33)]; LOIN or [volu(x+s*.085, .095, ZV+q*h*.86, .07, pi/2 if q > 0 else -pi/2, -s*q, .010, 'or1') for s in S2 for q in S2]
nappe([[(x, y, 0) for x in np.linspace(-W, W, F_(25, 13))] for y in np.linspace(-D, D, F_(19, 10))], 'boish', vers=(0, 0, 1), L=9); [pl(-W, W, y-.004, y+.004, 0, .004, 'ebn', 0, 9) for y in np.arange(-D+.12, D, .12)]
nappe([[(-1.35+2.7*a, -1.45+1.9*b, .012+.003*sin(a*60)*sin(b*44)) for a in np.linspace(0, 1, F_(25, 13))] for b in np.linspace(0, 1, F_(19, 9))], 'vel', vers=(0, 0, 1), L=9); [tube([(x0, y0, .012), (x1, y1, .012)], .010, 'gal', 5) for x0, y0, x1, y1 in ((-1.35, -1.45, 1.35, -1.45), (1.35, -1.45, 1.35, .45), (1.35, .45, -1.35, .45), (-1.35, .45, -1.35, -1.45))]
TV = np.linspace(0, pi, F_(41, 21)); nappe([[(AR(t)[0], y, AR(t)[1]) for t in TV] for y in np.linspace(-D, D, F_(15, 8))], 'laqf', vers=(0, 0, -1), L=9)
for s in S2: nappe([[(s*W, y, z) for y in np.linspace(-D, D, F_(15, 8))] for z in np.linspace(0, H, F_(10, 6))], 'laqv', vers=(-s, 0, 0), L=9)
nappe([[(AR(t)[0]*k, -D, H+(AR(t)[1]-H)*k) for t in TV] for k in np.linspace(0, 1, 6)], 'laqf', vers=(0, 1, 0), L=9); nappe([[(x, -D, z) for x in np.linspace(-W, W, F_(20, 10))] for z in np.linspace(0, H, F_(10, 6))], 'laqv', vers=(0, 1, 0), L=9)
for k, t in enumerate(np.linspace(.32, pi-.32, 9)):   # les nervures : elles partent du fond en éventail, comme les cloisons d'une coquille
    ta_ = pi/2+(t-pi/2)*.42; YY = np.linspace(-D, D, F_(17, 9)); Q = [(lambda q, tt: (AR(tt, .035+.02*sin(q*pi))[0], y, AR(tt, .035+.02*sin(q*pi))[1]))((y+D)/2/D, ta_+(t-ta_)*((y+D)/2/D)**.7) for y in YY]; tube(Q, .038, 'brz2', F_(8, 5)); tube([(p[0]*.985, p[1], p[2]-.030) for p in Q], .012, 'or1', F_(6, 4)); LOIN or [boule(p[0]*.975, p[1], p[2]-.036, .017, 'or1', nu=6, nv=4) for p in Q[1::2]]
with G.at(0, -D+.02, H+.55, rz=pi): nautile_(0, -.05, 0, .30, 'or1', .32, m2='or2'); [volu(s*.52, -.04, -.05, .16, 0 if s < 0 else pi, s, .022, 'or1', 1.5) for s in S2]
for s in S2:   # les côtés : le lambris, la cimaise, les tuyaux et leurs robinets, le hublot
    with G.at(s*W, 0, 0, rz=-pi/2 if s > 0 else pi/2):
        lambris(-D, D, .92, 3); q = np.linspace(0, 2*pi, F_(37, 19)); cu = -.4 if s > 0 else .4; u0 = cu*(1 if s > 0 else 1)
        uh = .4 if s > 0 else -.4   # (z du jeu = .4)
        nappe([[(uh+(.20+e)*cos(a), -y, 1.5+(.20+e)*sin(a)) for a in q] for e, y in ((-.012, .0), (-.01, .05), (.01, .075), (.05, .07), (.08, .04), (.09, 0))], 'or1', vers=(0, -1, 0), L=9); [boule(uh+.255*cos(a), -.068, 1.5+.255*sin(a), .014, 'or2', nu=6, nv=4) for a in np.arange(12)*pi/6]; G.cur = 'lumieres3'; G.objs.setdefault('lumieres3', []); nappe([[(uh+.19*k*cos(a), -.012, 1.5+.19*k*sin(a)) for a in q] for k in (0, .5, 1)], 'v4', vers=(0, -1, 0), L=9); G.cur = 'cab'
        for z, r in ((2.02, .045), (1.90, .030), (1.12, .026)): tube([(x, -.09, z) for x in np.linspace(-D, D, 12)], r, 'cui', F_(10, 6)); [tube([(x-.025, -.09, z), (x+.025, -.09, z)], r*1.35, 'or2', F_(11, 7)) for x in np.arange(-1.4, 1.5, .7)]
        for ux in (-.75, .95): z = 1.12; tube([(ux, -.09, z), (ux, -.22, z)], .014, 'or1', 7); tube([(ux+.075*cos(a), -.22, z+.075*sin(a)) for a in q], .012, 'or1', F_(8, 5)); [tube([(ux, -.215, z), (ux+.075*cos(a), -.22, z+.075*sin(a))], .007, 'or1', 5) for a in np.arange(5)*2*pi/5]; boule(ux, -.225, z, .018, 'or1', nu=9, nv=6)
        i = (1, 4, 2, 9) if s > 0 else (6, 3, 10, 11)
        for j, (ux, uz, r) in enumerate(((-.62, 1.55, .15), (-1.05, 1.55, .15), (.98, 1.55, .15), (1.38, 1.55, .13))):
            ux = ux if s > 0 else -ux; f = AT(1536+128*(i[j] % 4), 860+128*(i[j]//4), 128, 128); G.cur = 'cadrans'; G.objs.setdefault('cadrans', []); nappe([[(ux+r*k*cos(a), -.045, uz+r*k*sin(a)) for a in q] for k in (0, .5, 1)], 'atb', uv=[f(.5+.47*k*cos(a), .5+.47*k*sin(a)) for k in (0, .5, 1) for a in q], vers=(0, -1, 0), L=9); G.cur = 'cab'
            nappe([[(ux+(r+e)*cos(a), -y, uz+(r+e)*sin(a)) for a in q] for e, y in ((-.006, .042), (0, .07), (.015, .078), (.03, .06), (.036, 0))], 'or1', vers=(0, -1, 0), L=9); a = R_.uniform(.9, 2.1)*pi; tube([(ux-.2*r*cos(a), -.056, uz-.2*r*sin(a)), (ux+.8*r*cos(a), -.056, uz+.8*r*sin(a))], [r*.03, r*.012], 'ebn', 5)
with G.at(0, -D, 0, rz=pi):   # le fond : la porte au hublot, les casiers à cartes, les deux bibliothèques d'instruments
    pl(-.50, .50, -.05, 0, 0, 2.05, 'brz2', .012, .25); profil([(-.50, 0), (.50, 0), (.50, 2.05), (-.50, 2.05)], [(0, 0), (0, .07), (-.03, .085), (-.07, .06), (-.08, 0)], 'or2', L=9); q = np.linspace(0, 2*pi, F_(33, 17)); nappe([[((.20+e)*cos(a), -.05-h, 1.42+(.20+e)*sin(a)) for a in q] for e, h in ((-.02, .004), (-.012, .026), (.006, .036), (.03, .026), (.04, 0))], 'or1', vers=(0, -1, 0), L=9); G.cur = 'lumieres'; G.objs.setdefault('lumieres', []); nappe([[(.185*k*cos(a), -.052, 1.42+.185*k*sin(a)) for a in q] for k in (0, 1)], 'lum', vers=(0, -1, 0), L=9); G.cur = 'cab'
    for s in S2:
        pl(*sorted((s*.72, s*2.05)), -.30, 0, .0, .95, 'bois', .010, .3); pl(*sorted((s*.70, s*2.08)), -.33, 0, .95, .985, 'boish', .012, .3)
        for i in range(4): x = s*(.72+(i+.5)*.3325); [pl(x-.14, x+.14, -.312, -.298, z0, z0+.20, 'pal2h', .008, 9) or boule(x, -.32, z0+.10, .014, 'or1', nu=8, nv=5) for z0 in (.08, .30, .52, .74)]
        for i in range(9): x, z = s*(.80+.13*i), 1.03; r = .032; [tube([(x, -.28+.0*k, 1.0+.04+.068*(k % 2)*0+0), (x, -.02, 1.04)], r, 'pap', F_(9, 6))] if i % 2 == 0 else None
        cadre_(s*1.38, 1.52, .84, .60, *((1200, 560, 424, 300) if s < 0 else (1624, 560, 424, 300)), ep=.06)
# ------------------------------------------------ le pupitre en fer à cheval : z du jeu de -1.62 à -.83
YP = lambda b: .83+.79*b; ZP_ = lambda b: .80+.22*b; XP = 2.05
for a, b in ((-XP, -.42), (-.42, .42), (.42, XP)): pl(a+.01, b-.01, .92, 1.62, .02, .80, 'pal3', .010, .3)
nappe([[(-XP+2*XP*a, YP(b), ZP_(b)) for a in np.linspace(0, 1, F_(41, 21))] for b in np.linspace(0, 1, F_(9, 5))], 'boish', vers=(0, 0, 1), L=9); nappe([[(x, .83-e, z) for x in np.linspace(-XP-.02, XP+.02, F_(25, 13))] for e, z in ((-.02, .815), (.01, .815), (.035, .80), (.035, .775), (.01, .75), (-.10, .745))], 'pal2h', vers=(0, -1, 0), L=9); tube([(x, .79, .787) for x in np.linspace(-XP, XP, 21)], .010, 'or1', F_(7, 4)); nappe([[(x, YP(1), z) for x in (-XP, XP)] for z in (1.02, .60)], 'pal', vers=(0, 1, 0), L=.3)
for i in range(6):
    a, b = -XP+.03+i*(2*XP-.06)/6, -XP-.03+(i+1)*(2*XP-.06)/6+.0
    with G.at(0, .92, 0): profil([(a+.03, .10), (b-.03, .10), (b-.03, .70), (a+.03, .70)], [(0, 0), (.004, .014), (.02, .016), (.034, .002)], 'or1', L=9); pl(a+.08, b-.08, -.014, 0, .15, .65, 'lou', .010, .3); coquille((a+b)/2, -.014, .33, .12, 'or1', 9); LOIN or [volu((a+b)/2+s*.14, -.018, .43, .06, 0 if s < 0 else pi, s, .009, 'or1') for s in S2]
RP = atan2(.22, .79); pose = lambda x, b, dz=0: G.at(x, YP(b), ZP_(b)+dz, rx=RP)   # sur la pente : z local = la normale
CAD = [(-1.72, .55, .13, 0), (-1.30, .62, .115, 1), (-1.72, .16, .085, 10), (-1.36, .22, .085, 4), (-.33, .60, .13, 3), (.33, .60, .13, 0), (1.30, .62, .115, 2), (1.72, .55, .13, 11), (1.36, .22, .085, 9), (1.72, .16, .085, 4)]   # (x, place, rayon, dessin)
q = np.linspace(0, 2*pi, F_(41, 21))
for x, b, r, i in CAD:
    with pose(x, b):
        f = AT(1536+128*(i % 4), 860+128*(i//4), 128, 128); G.cur = 'cadrans'; nappe([[(r*k*cos(a), r*k*sin(a), .028) for a in q] for k in (0, .5, 1)], 'atb', uv=[f(.5+.47*k*cos(a), .5+.47*k*sin(a)) for k in (0, .5, 1) for a in q], vers=(0, 0, 1), L=9); G.cur = 'cab'; nappe([[((r+e)*cos(a), (r+e)*sin(a), h) for a in q] for e, h in ((-.005, .024), (0, .045), (.010, .052), (.022, .044), (.030, .02), (.034, 0))], 'or1', vers=(0, 0, 1), L=9); LOIN or [boule((r+.020)*cos(a), (r+.020)*sin(a), .043, .006, 'or2', nu=6, nv=4) for a in np.arange(12)*pi/6]
for s in S2:   # les voyants, les interrupteurs à couteau, les tubes acoustiques
    for k in range(5):
        with pose(s*(.62+.10*k), .84): lathe(0, 0, 0, [(.030, 0), (.030, .012), (.022, .020), (.018, .018)], 'or1', F_(14, 8)); G.cur = 'voyants'; G.objs.setdefault('voyants', []); boule(0, 0, .018, .017, ('v1', 'v2', 'v3', 'v4', 'v1')[k], (1, 1, .7), F_(10, 6), F_(6, 4)); G.cur = 'cab'
    for k in range(6):
        with pose(s*(.56+.085*k), .60): pl(-.020, .020, -.035, .035, 0, .010, 'ebn', .003, 9); tube([(0, -.02, .012), (0, .018 if k % 2 else -.045, .055)], .005, 'or1', 6); boule(0, .018 if k % 2 else -.045, .060, .009, 'ivo', nu=7, nv=5)
    lisr([(s*1.95, 1.45, .95), (s*1.95, 1.42, 1.10), (s*1.90, 1.32, 1.20)], .020, 'or1', F_(10, 6), 6); nappe([[(s*(1.90-.05*k)+(.018+.045*k*k)*cos(a)*.7, 1.32-.09*k+(.018+.045*k*k)*sin(a)*.3, 1.20+.03*k+(.018+.045*k*k)*sin(a)) for a in q] for k in np.linspace(0, 1, 6)], 'or1', vers='dehors', double=True, L=9)
    # les lampes de pupitre, à col de cygne et coquille
    lisr([(s*.98, 1.52, .98), (s*.98, 1.55, 1.20), (s*.98, 1.42, 1.30), (s*.98, 1.30, 1.26)], .012, 'or1', F_(8, 5), 7); lathe(s*.98, 1.52, .975, [(.045, 0), (.045, .012), (.02, .03), (.012, .05)], 'or1', F_(16, 9)); nappe([[(s*.98+.075*sin(pi*k*.5)*cos(a), 1.27+.075*sin(pi*k*.5)*sin(a), 1.275-.055*(1-cos(pi*k*.5))) for a in q] for k in np.linspace(.02, 1, 7)], 'or2', vers='dehors', double=True, L=9); G.cur = 'lumieres'; boule(s*.98, 1.27, 1.225, .028, 'opa', nu=F_(10, 6), nv=F_(7, 4)); G.cur = 'cab'; LUMI.append((s*.98, 1.24, 1.19, 2.6, .04))
# le compas dans son habitacle, au milieu
lathe(0, 1.36, .93, [(.13, 0), (.13, .02), (.10, .04), (.085, .08), (.12, .12), (.135, .15), (.135, .17), (.12, .175)], 'or2', F_(30, 15)); f = AT(1536+128, 860+128, 128, 128); G.cur = 'cadrans'; nappe([[(.118*k*cos(a), 1.36+.118*k*sin(a), 1.100) for a in q] for k in (0, .5, 1)], 'atb', uv=[f(.5+.47*k*cos(a), .5+.47*k*sin(a)) for k in (0, .5, 1) for a in q], vers=(0, 0, 1), L=9); G.cur = 'cab'; [coquille(.12*cos(a), 1.36+.12*sin(a), .97, .05, 'or1', 5) if False else boule(.128*cos(a), 1.36+.128*sin(a), 1.075, .012, 'or1', nu=7, nv=5) for a in np.arange(10)*pi/5]
for s in S2: boule(s*.205, 1.36, 1.05, .045, 'brz2', nu=F_(12, 7), nv=F_(8, 5)); tube([(s*.10, 1.36, 1.0), (s*.205, 1.36, 1.02)], .012, 'or1', 7)
G.cur = 'cab'; lathe(0, .30, 2.42, [(.0, 0), (.04, .01), (.06, .05), (.17, .10), (.19, .16), (.12, .22), (.03, .26), (.02, .42)], 'or2', F_(24, 13)); G.cur = 'lumieres'; boule(0, .30, 2.40, .095, 'opa', nu=F_(18, 10), nv=F_(12, 7)); LUMI.append((0, .30, 2.24, 9, .09)); [LUMI.append((s*1.6, -.6, 2.3, 4, .12)) for s in S2]; G.cur = 'cab'; [(boule(s*1.6, -.6, 2.42, .06, 'or2', nu=10, nv=6), setattr(G, 'cur', 'lumieres'), boule(s*1.6, -.6, 2.34, .06, 'opa', nu=F_(14, 8), nv=F_(9, 5)), setattr(G, 'cur', 'cab')) for s in S2]
# ------------------------------------------------ les fauteuils (x = ±.75, z du jeu .15), assise à .45
for x in (-.75, .75):
    with G.at(x, -.15, 0):
        lathe(0, 0, 0, [(.27, 0), (.27, .02), (.20, .05), (.09, .08), (.05, .12), (.055, .26), (.10, .30), (0, .31)], 'or2', F_(28, 14)); [boule(.22*cos(a), .22*sin(a), .045, .014, 'or1', nu=6, nv=4) for a in np.arange(8)*pi/4]
        capiton(lambda a, b, h: (-.30+.60*a, -.27+.54*b, .385+.065*(1-(2*b-1)**8)*(1-(2*a-1)**8)+h), 4, 4, 'cur2', .020, (0, 0, 1), grille=(F_(56, 24), F_(56, 24))); pl(-.31, .31, -.28, .28, .30, .40, 'cur', .03, .2); tube([(-.31, .285, .345), (.31, .285, .345)], .010, 'or1', 6)
        fd = lambda a, b, h=0: (lambda q, w: (w*sin(q)/sin(1.0)*.99, -.30-(.10*b)+.13*(1-cos(q))*2-h*-1.0, .42+.68*b-.05*abs(a-.5)*2*b))((a-.5)*2.0, .31+.03*b); capiton(lambda a, b, h: fd(a, b, .02+h), 4, 4, 'cur2', .024, (0, 1, 0), grille=(F_(56, 24), F_(56, 24))); nappe([[(lambda p: (p[0]*1.06, p[1]-.10, p[2]+.02*(b > .9)))(fd(a, b)) for a in np.linspace(0, 1, F_(17, 9))] for b in np.linspace(0, 1, 7)], 'cur', vers=(0, -1, 0), L=9)
        for b0, b1, a0, a1 in ((1, 1, 0, 1), (0, 1, 0, 0), (0, 1, 1, 1)): O = [(lambda p: (p[0]*1.03, p[1]-.04, p[2]+.01))(fd(a0+(a1-a0)*t, b0+(b1-b0)*t)) for t in np.linspace(0, 1, F_(15, 8))]; tube(O, .050, 'cur', F_(10, 6)); tube([(p[0]*1.02, p[1]+.045, p[2]) for p in O], .007, 'or1', 5)
        for s in S2: lisr([(s*.335, -.30, .64), (s*.36, -.10, .655), (s*.355, .14, .65), (s*.35, .22, .62)], [.045, .048, .045, .034], 'cur', F_(10, 6), 5); volu(s*.35, .205, .565, .055, pi/2, s, .014, 'or1') if False else None; lisr([(s*.35, .20, .60), (s*.345, .20, .48), (s*.32, .16, .38)], [.018, .015, .018], 'or2', F_(8, 5), 5)
# ================================================================== ce qui bouge
objet('roue')   # la roue du gouvernail, dans le plan (x, z), rayon .26 ; l'axe vers -y (vers nous)
tube([(.26*cos(a), 0, .26*sin(a)) for a in T], .021, 'pal2', F_(11, 6)); [tube([(r*cos(a), y, r*sin(a)) for a in T], .006, 'or1', 5) for r, y in ((.26, -.021), (.26, .021))]; lathe_ = None; nappe([[(r*cos(a), y, r*sin(a)) for a in q] for r, y in ((.001, -.05), (.03, -.048), (.045, -.03), (.055, -.01), (.055, .02), (.001, .03))], 'or1', vers='dehors', L=9)
for i in range(8):
    a = i*pi/4; c, s = cos(a), sin(a); tube([(r*c, 0, r*s) for r in (.05, .09, .12, .15, .18, .24)], [.012, .010, .017, .020, .013, .011], 'or2', F_(9, 5)); tube([(r*c, 0, r*s) for r in (.275, .30, .33, .36, .385)], [.012, .016, .021, .018, .006], 'pal2', F_(10, 6)); boule(.26*c, -.018, .26*s, .012, 'or1', nu=7, nv=4)
objet('colonne')   # hauteur 1, centrée
lathe(0, 0, -.5, [(.085, 0), (.085, .03), (.055, .06), (.042, .10), (.036, .85), (.050, .90), (.042, .94), (.045, 1.0)], 'or2', F_(20, 10)); [tube([(.040*cos(a), .040*sin(a), -.38), (.036*cos(a), .036*sin(a), .33)], .006, 'or1', 4) for a in np.arange(8)*pi/4]
objet('levier'); tube([(0, 0, 0), (0, 0, .15), (0, 0, .29)], [.013, .009, .010], 'or1', F_(9, 5)); boule(0, 0, .325, .034, 'cur2', nu=F_(12, 7), nv=F_(8, 5)); lathe(0, 0, .285, [(.018, 0), (.022, .008), (.014, .016)], 'or1', 10)
objet('aiguille'); tube([(0, -.25, 0), (0, .2, 0), (0, .88, 0)], [.035, .030, .012], 'ebn', 5); boule(0, 0, .01, .085, 'or1', (1, 1, .6), 9, 5)   # rayon 1, dans le plan du cadran
objet('telegraphe')   # le chadburn : la colonne, le tambour, le cadran face à nous ; le pivot de la manette à z = .42
lathe(0, 0, 0, [(.11, 0), (.11, .02), (.07, .05), (.045, .09), (.04, .22), (.06, .27)], 'or2', F_(22, 11)); nappe([[(r*cos(a), y, .42+r*sin(a)) for a in q] for r, y in ((.12, -.052), (.155, -.060), (.172, -.045), (.178, 0), (.172, .045), (.155, .06), (.001, .065))], 'or1', vers='dehors', L=9); [boule(.166*cos(a), -.052, .42+.166*sin(a), .008, 'or2', nu=6, nv=4) for a in np.arange(16)*pi/8]
G.cur = 'cad_tel'; G.objs['cad_tel'] = []; f = AT(1536, 860+256, 128, 128); nappe([[(.145*k*cos(a), -.050, .42+.145*k*sin(a)) for a in q] for k in (0, .5, 1)], 'atb', uv=[f(.5+.46*k*cos(a), .5+.46*k*sin(a)) for k in (0, .5, 1) for a in q], vers=(0, -1, 0), L=9)
objet('manette'); lathe_y = nappe([[(r*cos(a), y, r*sin(a)) for a in q[::2]] for r, y in ((.001, -.022), (.02, -.020), (.03, -.008), (.03, .0))], 'or1', vers=(0, -1, 0), L=9); tube([(0, -.012, 0), (0, -.012, .12), (0, -.016, .19)], [.011, .008, .010], 'or1', F_(9, 5)); boule(0, -.018, .225, .028, 'pal2', nu=F_(12, 7), nv=F_(8, 5))
if __name__ == '__main__':
    G.objs = {k: v for k, v in G.objs.items() if v}; NOMS = list(G.objs); D0 = {}
    for n in NOMS: D0[n] = dict(zip('VNUMT', _maillage(n))); nm = list(MAT); h = np.isin(D0[n]['M'], [i for i, w in enumerate(nm) if w.endswith('h') and MAT[w]['tex'] == 'veine']); D0[n]['U'][h] = D0[n]['U'][h][:, ::-1]
    print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), len(LUMI), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/cabine_nautilus.pkl'; VU = ('lumieres', 'lumieres3', 'voyants'); HORS = ('roue', 'colonne', 'levier', 'aiguille', 'telegraphe', 'cad_tel', 'manette'); plein = lambda D: D.update(J=np.full((len(D['V']), 3), .35), L=np.full((len(D['V']), 3), 1.))
    if MOB: A = pickle.load(open(TMP, 'rb')); [plein(D0[n]) if n in VU else copier(D0[n], A[n]) for n in NOMS]
    elif 'ecrit' in sys.argv: D0 = pickle.load(open(TMP, 'rb'))   # (déjà éclairé : on réécrit seulement le fichier)
    else:
        def poser_(n): o, D_ = poser(n); D_['U'] = D0[n]['U']; D0[n] = D_; return o
        scene(); c_ = bpy.context.scene.cycles; c_.max_bounces = 5; c_.diffuse_bounces = 4; O = {n: poser_(n) for n in NOMS if n not in HORS and n not in VU}; CH_ = (1., .70, .40); LP = [lampe(p[:3], p[3]*2.6, CH_, p[4]) for p in LUMI]
        MR = [surface((0, D+.3, ZV), (0, 0, ZV-.35), 3.4, 1.6, 230, (1, 1, 1))]+[lampe((s*(W-.12), -.4, 1.5), 2.2, (1, 1, 1), .1) for s in S2]
        def tour_(cle, noms): [D0[n].__setitem__(cle, lisse(D0[n], remplir(D0[n], cuire(O[n], SPP)), r=.035)) for n in noms]; print(cle, {n: np.percentile(D0[n][cle].mean(1), [5, 50, 95]).round(2).tolist() for n in noms}, round(time.time()-t0), 's', flush=True)
        for cle in 'LJ':
            for w in LP: w.hide_render = cle == 'J'
            for w in MR: w.hide_render = cle == 'L'
            fond((1., .75, .5), .05 if cle == 'L' else 0.); tour_(cle, list(O))
        for n in HORS: scene(); O[n] = poser_(n); fond((1., .78, .52), .30); surface((-.4, -.9, 2.2), (0, 0, 0), 1.2, 1.2, 16, CH_); tour_('L', [n]); [setattr(w.data, 'energy', 0) for w in bpy.context.scene.objects if w.type == 'LIGHT']; fond((1, 1, 1), .16); surface((0, 2., .8), (0, 0, 0), 1.6, 1.6, 40, (1, 1, 1)); tour_('J', [n])
        for n in VU: plein(D0[n]) if n in D0 else 0
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/cabine{'-l' if MOB else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

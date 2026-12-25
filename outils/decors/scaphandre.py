# Le scaphandre du Nautilus : la toile caoutchoutée et ses plis, le casque de cuivre à quatre hublots, la pèlerine boulonnée, le réservoir Rouquayrol, les semelles de plomb
#   python scaphandre.py <dossier du décor> <échantillons> [leger|voir]     Chaque pièce dans le repère de son articulation (x la droite du jeu, z l'avant, y le haut) ; k : 0 toile, 1 cuivre, 2 laiton, 3 cuir, 4 plomb, 5 verre, 6 caoutchouc, 7 gant, 8 réservoir, 9 lampe
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0])
LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; S2 = (1, -1); TAU = 2*pi; P = lambda x, y, z: (x, -z, y)
for n, c, k in (('toile', '#e8e2d2', 0), ('cuivre', '#a8542c', 1), ('laiton', '#c89a3c', 2), ('cuir', '#4a2c1a', 3), ('plomb', '#4c5256', 4), ('verre', '#0a1418', 5), ('caout', '#1c1815', 6), ('gant', '#5a3a24', 7), ('reserv', '#8a4a2a', 8), ('lampe', '#ffe2a0', 9)): mat(n, c, rough=.6, tex=None); MAT[n]['k'] = k
def rond(c, u, v, r, e, m, n=24, q=8): c, u, v = [np.array(a, float) for a in (c, u, v)]; tube([c+(u*cos(a)+v*sin(a))*r for a in np.linspace(0, TAU, N_(n, 14)+1)], e, m, N_(q, 5))
def boulon(p, r, m='laiton'): boule(*p, r, m, nu=N_(8, 5), nv=N_(5, 3))
def chair(nom, a, b, pas, f, m, nf): g = Glaise(a, b, N_(pas, pas*1.5)); f(g); V, F = g.peau(2); V, F = reduire(V, F, N_(nf, nf//4)); G.add(V, [F], m, L=999, ang=70)
def pli(g, c, r, z, d, e=.018, a0=0., a1=TAU, inc=0., k=.03, ey=1.): g.meche([(c[0]+r*cos(a), c[1]+r*ey*sin(a), z+inc*cos(a)+d*sin(a*3)) for a in np.linspace(a0, a1, 10)], [e*.4, e, e*1.1, e, e*.4], k, 4)
# ---------------------------------------------------------------- le corps
objet('corps')
def corps(g):
    g.ell((0, .0, .10), (.215, .185, .16), .06); g.ell((0, 0, .33), (.215, .17, .26), .08); g.ell((0, 0, .55), (.26, .16, .14), .08)
    for s in S2: g.ell((s*.24, 0, .60), (.10, .10, .10), .06); g.ell((s*.11, 0, 0), (.115, .12, .11), .05)
    for i, z in enumerate((.17, .235, .30, .37)): pli(g, (0, 0), .212-.004*i, z, .012*(-1)**i, .020, .4+i*1.3, 4.6+i*1.3, .02*(-1)**i, ey=.80)
    for s in S2: [g.meche([(s*(.05+.05*i), -.165, .42+.02*i), (s*(.10+.04*i), -.16, .32), (s*(.16+.01*i), -.13, .20)], [.006, .017, .005], .02, 4) for i in range(3)]
chair('corps', (-.40, -.27, -.17), (.40, .27, .74), .0115, corps, 'toile', 9000)
el = lambda rx, ry, z, a: (rx*sin(a), -ry*cos(a), z)
O = [[el(rx, ry, z, a) for a in np.linspace(0, TAU, N_(41, 21))] for rx, ry, z in ((.234, .196, .045), (.243, .204, .052), (.243, .204, .108), (.234, .196, .115))]; nappe(O, 'cuir', vers='dehors', L=999)   # la ceinture et ses lests
nappe([[(x+.044*cos(a)*1.1, -.212+0*a, .08+.036*sin(a)) for a in np.linspace(0, TAU, 5)] for x in (0,)]*1+[[(.038*cos(a), -.222, .08+.030*sin(a)) for a in np.linspace(0, TAU, 5)]], 'laiton', L=999); bx(-.042, .042, -.222, -.205, .046, .114, 'laiton', .006); bx(-.022, .022, -.226, -.215, .062, .098, 'cuir', .004)
for a in (.75, 1.3, -.75, -1.3):
    with G.at(*el(.243, .204, 0, a)[:2], .08, a): bx(-.038, .038, -.040, .004, -.05, .05, 'plomb', .010); [boulon((x, -.042, 0), .008) for x in (-.02, .02)]
with G.at(*el(.243, .204, .0, 1.02)[:2], .02, 1.02): bx(-.016, .016, -.03, 0, -.16, .03, 'cuir', .006); lisr([(0, -.016, .03), (0, -.016, .12)], [.012, .014], 'laiton', 8, 3); boulon((0, -.016, .125), .018)   # le poignard
for s in S2: lisr([el(.236*s, .20, .11, .9), (s*.185, -.185, .30), (s*.15, -.20, .47)], .013, 'cuir', 6, 5); lisr([(s*.10, .20, .11), (s*.16, .19, .3), (s*.14, .18, .5)], .013, 'cuir', 6, 5)
# la pèlerine de cuivre, son collier et ses boulons à oreilles
B = [(.150, .150, .815), (.158, .158, .80), (.165, .160, .775), (.205, .180, .735), (.262, .212, .680), (.300, .238, .610), (.312, .250, .555), (.322, .260, .545), (.322, .260, .528), (.306, .246, .522)]
nappe([[el(a_, b_, z, a) for a in np.linspace(0, TAU, N_(57, 27))] for a_, b_, z in B], 'cuivre', vers='dehors', L=999)
for z, a_, b_, e in ((.536, .324, .262, .010), (.690, .256, .209, .006)): tube([el(a_, b_, z, a) for a in np.linspace(0, TAU, N_(41, 21))], e, 'laiton', N_(8, 5))
for i in range(12):
    a = TAU*(i+.5)/12; p = el(.300, .240, .572, a); boulon(p, .017); q = np.array((cos(a), sin(a), 0)); lisr([tuple(np.array(p)-q*.026+A_(0, 0, .012)), tuple(np.array(el(.318, .256, .575, a))), tuple(np.array(p)+q*.026+A_(0, 0, .012))], [.007, .009, .007], 'laiton', 6, 4)
lathe(0, -.213, .665, [(.001, 0), (.052, 0), (.052, .008), (.044, .014), (.001, .014)], 'laiton', 20) if False else None
# le réservoir Rouquayrol : la bonbonne de cuivre, ses cercles, le régulateur, les deux tuyaux annelés
nappe([[(sx*(.148*np.sign(cos(a))*abs(cos(a))**.55), .275+sx*(.085*np.sign(sin(a))*abs(sin(a))**.6), z) for a in np.linspace(0, TAU, N_(41, 21))] for sx, z in ((.02, .205), (.80, .21), (.95, .222), (1, .25), (1, .57), (.95, .598), (.80, .61), (.02, .615))], 'reserv', vers='dehors', L=999)
for z in (.265, .41, .555): tube([(.153*np.sign(cos(a))*abs(cos(a))**.55, .275+.090*np.sign(sin(a))*abs(sin(a))**.6, z) for a in np.linspace(0, TAU, N_(41, 21))], .009, 'laiton', 6)
lathe(0, .275, .612, [(.075, 0), (.078, .012), (.070, .030), (.045, .040), (.040, .060), (.001, .064)], 'laiton', N_(24, 12)); rond((0, .275, .69), (1, 0, 0), (0, 1, 0), .030, .006, 'laiton', 14, 6); lathe(0, .275, .67, [(.008, 0), (.008, .03)], 'laiton', 8)
with G.at(0, .372, .48, 0, pi/2): lathe(0, 0, -.012, [(.036, 0), (.036, .014), (.030, .018), (.001, .016)], 'laiton', N_(20, 10)); lathe(0, 0, .0035, [(.028, 0), (.001, .001)], 'toile', N_(18, 10))
for s in S2:
    L = courbe([(s*.05, .275, .645), (s*.11, .27, .70), (s*.215, .20, .79), (s*.225, .10, .86), (s*.19, .045, .885)], N_(18, 7)); r = .0185+.0035*np.sin(np.arange(len(L))*pi*.9); tube(L, r, 'caout', N_(10, 6), 999); boulon((s*.05, .275, .645), .026)
boule(.115, -.225, .545, .038, 'laiton', (1, .75, 1), N_(16, 8), N_(10, 5)); rond((.115, -.258, .545), (1, 0, 0), (0, 0, 1), .032, .007, 'laiton', 18, 6); boule(.115, -.252, .545, .026, 'lampe', (1, .4, 1), N_(14, 8), N_(8, 4))   # la petite lampe de poitrine
objet('plaque'); lathe(0, 0, 0, [(.054, 0), (.054, .008), (.047, .011), (.047, .006), (.001, .007)], 'laiton', 24)
# ---------------------------------------------------------------- le casque
objet('casque'); nappe([[(.207*cos(b)*sin(a), -.207*cos(b)*cos(a), .213*sin(b)+.004) for a in np.linspace(0, TAU, N_(57, 27))] for b in np.linspace(-.85, pi/2, N_(26, 13))], 'cuivre', vers='dehors', L=999)
lathe(0, 0, -.185, [(.150, -.01), (.166, 0), (.172, .012), (.172, .040), (.164, .050), (.150, .062)], 'laiton', N_(36, 18)); lathe(0, 0, -.128, [(.160, 0), (.168, .006), (.160, .014)], 'cuivre', N_(36, 18))
for i in range(8): a = TAU*(i+.5)/8; p = A_(.176*sin(a), -.176*cos(a), -.160); boulon(tuple(p), .013); q = A_(cos(a), sin(a), 0); lisr([tuple(p-q*.02+A_(0, 0, .010)), tuple(p), tuple(p+q*.02+A_(0, 0, .010))], .0055, 'laiton', 5, 3)
for a in (pi/4, -pi/4, 3*pi/4, -3*pi/4): tube([(.2085*cos(b)*sin(a), -.2085*cos(b)*cos(a), .2145*sin(b)+.004) for b in np.linspace(-.62, 1.45, N_(18, 9))], .0052, 'cuivre', 5)
def hublot(r, c, rz, rx, grille):
    with G.at(*c, rz, rx):   # l'axe vers -y
        with G.at(0, 0, 0, 0, pi/2):
            lathe(0, 0, -.035, [(r*1.16, 0), (r*1.14, .028), (r*1.26, .032), (r*1.28, .044), (r*1.18, .054), (r*1.02, .056), (r*.96, .044)], 'laiton', N_(32, 16), ferme=False); lathe(0, 0, .010, [(r*.98, 0), (r*.7, .006), (r*.35, .009), (.001, .010)], 'verre', N_(28, 14), 999)
            for i in range(N_(8, 6)): a = TAU*(i+.5)/N_(8, 6); boulon((r*1.20*cos(a), r*1.20*sin(a), .018), .0085)
            if grille: [tube([(x*r, -r*1.15*sqrt(max(0, 1-(x)**2))*1., .020), (x*r, -r*.4, .034), (x*r, r*.4, .034), (x*r, r*1.15*sqrt(max(0, 1-x*x)), .020)] if d == 0 else [(-r*1.15*sqrt(max(0, 1-x*x)), x*r, .020), (-r*.4, x*r, .035), (r*.4, x*r, .035), (r*1.15*sqrt(max(0, 1-x*x)), x*r, .020)], .0052, 'laiton', 5) for x in (-.36, .36) for d in (0, 1)]
hublot(.092, (0, -.188, .012), 0, 0, False); hublot(.062, (.186, .01, .02), pi/2, 0, True); hublot(.062, (-.186, .01, .02), -pi/2, 0, True); hublot(.050, (0, -.098, .175), 0, -1.02, True)
lathe(.066, .092, .165, [(.030, 0), (.030, .035), (.036, .040), (.036, .055), (.012, .064), (.010, .080), (.001, .082)], 'laiton', N_(14, 8)); lathe(-.066, .092, .165, [(.024, 0), (.024, .030), (.016, .040), (.001, .044)], 'laiton', N_(12, 8)); tube([(0, -.03+.05*cos(a), .212+.045*sin(a)) for a in np.linspace(0, pi, N_(12, 7))], .008, 'laiton', 6)
for s in S2: lathe_ = [(s*.13, .125, .05), (s*.175, .10, .045), (s*.195, .05, -.012)]; lisr(lathe_, [.022, .024, .022], 'laiton', 9, 5)
# ---------------------------------------------------------------- les jambes
objet('cuisse')
def cu(g):
    g.cone((0, 0, .02), (0, 0, -.44), .112, .088, .02)
    for i, z in enumerate((-.06, -.13, -.31, -.36, -.41)): pli(g, (0, 0), .100-.0045*i, z, .010*(-1)**i, .018, i*1.9, i*1.9+4.4, .014*(-1)**i, .02)
chair('cuisse', (-.17, -.17, -.55), (.17, .17, .16), .0095, cu, 'toile', 3600)
with G.at(0, -.094, -.44, 0, -.05): bx(-.055, .055, -.018, .012, -.062, .062, 'cuir', .012); [boulon((x, -.020, z), .007) for x in (-.04, .04) for z in (-.045, .045)]   # la genouillère
objet('mollet')
def mo(g):
    g.cone((0, 0, 0), (0, 0, -.40), .092, .080, .02); g.ell((0, .015, -.14), (.090, .098, .13), .04)
    for i, z in enumerate((-.035, -.085, -.25, -.30, -.345)): pli(g, (0, 0), .090-.002*i, z, .010*(-1)**i, .017, i*2.1, i*2.1+4.6, .012*(-1)**i, .02)
chair('mollet', (-.15, -.16, -.50), (.15, .16, .12), .0095, mo, 'toile', 3200)
objet('pied')
def pi_(g): g.cone((0, .0, .10), (0, 0, -.02), .092, .084, .02); g.cone((0, .05, -.035), (0, -.13, -.045), .080, .078, .04); g.ell((0, -.13, -.04), (.086, .085, .055), .03)
chair('pied', (-.14, -.26, -.11), (.14, .17, .22), .009, pi_, 'cuir', 2600)
sem = lambda e, z: [(e*.088*sin(a)*(1-.12*max(0, cos(a))**2*0-.10*(cos(a) < 0)*abs(cos(a))), -.045-e*.165*cos(a)*(1. if cos(a) > 0 else .86), z) for a in np.linspace(0, TAU, N_(33, 17))]
nappe([sem(.02, -.120), sem(.97, -.120), sem(1.06, -.114), sem(1.06, -.082), sem(.98, -.074)], 'plomb', vers='dehors', L=999)
nappe([[(.090*cos(b)*sin(a), -.128-.092*cos(b)*cos(a), -.074+.074*sin(b)) for a in np.linspace(-1.35, 1.35, N_(19, 10))] for b in np.linspace(0, 1.35, N_(9, 5))], 'laiton', double=True, L=999)   # le bout de laiton
for z in (.02, .10): O = [(.098*sin(a)*(1+.03*(z < .05)), -.099*cos(a)-(.012 if z < .05 else 0), z+.0) for a in np.linspace(0, TAU, N_(25, 13))]; tube(O, .010, 'cuir' if z < .05 else 'laiton', 6); bx(.090, .108, -.022, .022, z-.018, z+.018, 'laiton', .004)
# ---------------------------------------------------------------- les bras
objet('bras')
def br(g):
    g.ell((0, 0, 0), (.098, .098, .098), .02); g.cone((0, 0, 0), (0, 0, -.33), .092, .072, .02)
    for i, z in enumerate((-.045, -.10, -.22, -.265, -.31)): pli(g, (0, 0), .086-.0035*i, z, .009*(-1)**i, .016, i*1.7, i*1.7+4.5, .013*(-1)**i, .02)
chair('bras', (-.16, -.16, -.45), (.16, .16, .15), .009, br, 'toile', 2800)
objet('avant')
def av(g):
    g.cone((0, 0, 0), (0, 0, -.25), .076, .062, .02)
    for i, z in enumerate((-.03, -.075, -.17, -.21)): pli(g, (0, 0), .073-.003*i, z, .008*(-1)**i, .014, i*2.3, i*2.3+4.5, .010*(-1)**i, .02)
chair('avant', (-.13, -.13, -.34), (.13, .13, .11), .0085, av, 'toile', 2200)
lathe(0, 0, -.30, [(.060, 0), (.072, .006), (.078, .03), (.074, .062), (.066, .068)], 'cuir', N_(20, 12), ferme=False); [tube([(.077*sin(a), -.077*cos(a), z) for a in np.linspace(0, TAU, N_(21, 11))], .005, 'laiton', 5) for z in (-.29, -.245)]
def ma(g):   # le gant à trois doigts, à demi fermé
    g.cone((0, 0, -.28), (0, 0, -.34), .050, .046, .02); g.ell((0, 0, -.36), (.034, .052, .055), .02)
    for y, d in ((-.032, 0), (.002, .004), (.034, 0)): g.cone((0, y, -.395), (-.004, y*1.05-.006, -.440-d), .0195, .0175, .008); g.cone((-.004, y*1.05-.006, -.440-d), (-.022, y*1.05-.014, -.472-d), .0175, .0145, .006)
    g.cone((0, -.045, -.335), (-.008, -.078, -.375), .020, .0175, .015); g.cone((-.008, -.078, -.375), (-.018, -.080, -.410), .0175, .0145, .006)
chair('main', (-.09, -.13, -.53), (.09, .10, -.22), .0062, ma, 'gant', 2400)
if __name__ == '__main__':
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in G.objs if G.objs[n]}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    for n in D0: scene(); o, D = poser(n); c = bpy.context.scene.cycles; c.max_bounces = 2; c.diffuse_bounces = 1; fond((1, 1, 1), 1.); J = lisse(D, cuire(o, SPP), r=.03).mean(1); D['J'] = np.c_[np.clip(J*1.15, 0, 1.1), J*0, J*0]; D['L'] = D['J']*0; D0[n] = D
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/scaphandre{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

# Le petit robot du capitaine Nemo : le fuseau de cuivre à côtes, l'œil de verre et sa cage, les projecteurs à volets, les hélices carénées, les patins, la pince, le dévidoir du câble
#   python robot.py <dossier du décor> <échantillons> <matières> [leger]     Repère du jeu : l'avant vers +z, y le haut ; k (nMatScaph) : 1 cuivre, 2 laiton, 4 plomb, 5 verre, 9 lampe
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0])
LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; S2 = (1, -1); TAU = 2*pi; rg = np.random.default_rng(4); rnd = lambda a, b: a+(b-a)*rg.random()
for n, c, k in (('cui', '#a8542c', 1), ('lai', '#c89a3c', 2), ('fer', '#4c5256', 4), ('ver', '#0a1418', 5), ('lam', '#ffe2a0', 9), ('rou', '#8c2818', 7)): mat(n, c, rough=.6, tex=None); MAT[n]['k'] = k
_e = open(ICI+'/epave.py').read(); exec(_e[_e.index('# ------------------------------------------------------------------ les outils'):_e.index('# ------------------------------------------------------------------ la coque et les ponts')])
tz = lambda prof, m, n=34, x=0, y=0, ey=1.: NA([[(x+r*cos(a), y+ey*r*sin(a), z) for a in np.linspace(0, TAU, N_(n, n//2)+1)] for z, r in prof], m, double=True)   # tourné autour de z
an = lambda z, r, e, m='lai', n=34, x=0, y=0, ey=1.: TU([(x+r*cos(a), y+ey*r*sin(a), z) for a in np.linspace(0, TAU, N_(n, n//2)+1)], e, m, N_(8, 5))
bo = lambda x, y, z, r, m='lai': boule(x, -z, y, r, m, nu=N_(8, 5), nv=N_(5, 3))
R = lambda z: .36*max(.02, sin(pi*(.08+.84*(z/1.5+.5))))**.55
objet('corps')
tz([(z, R(z)) for z in np.linspace(-.75, .66, N_(30, 14))], 'cui', 44, ey=.92)
for z in (-.58, -.30, -.02, .26, .50): tz([(z-.028, R(z)+.001), (z-.024, R(z)+.014), (z+.024, R(z)+.014), (z+.028, R(z)+.001)], 'lai', 44, ey=.92); [bo((R(z)+.016)*cos(a), .92*(R(z)+.016)*sin(a), z, .010) for a in np.arange(N_(26, 12))/N_(26, 12)*TAU]
for a in np.arange(8)/8*TAU+pi/8: TU([((R(z)+.006)*cos(a), .92*(R(z)+.006)*sin(a), z) for z in np.linspace(-.72, .58, N_(20, 9))], .009, 'lai', 6)   # les côtes
tz([(-.74, .10), (-.80, .085), (-.86, .03), (-.87, 0)], 'lai', 20); an(.665, .285, .034); an(.70, .262, .022, 'fer'); [bo(.30*cos(a), .30*sin(a), .69, .014) for a in np.arange(12)/12*TAU]
tz([(.50, .255), (.62, .25), (.60, .13), (.54, .12)], 'fer', 30); tz([(.56, .12), (.72, .10), (.76, .10), (.76, .078), (.70, .07)], 'lai', 26); tz([(.735, .078), (.745, .05), (.75, 0)], 'ver', 20)   # l'objectif
for a in np.arange(3)/3*TAU+pi/2: TU([(.262*cos(a+q*0), .262*sin(a), .70) for q in (0,)]+[(.27*cos(t)*cos(a), .27*cos(t)*sin(a), .70+.27*sin(t)) for t in np.linspace(.1, pi/2, N_(9, 5))], .010, 'lai', 6)   # la cage du hublot
an(.70+.27*.62, .27*.785, .008)
for s in S2:   # les consoles des projecteurs, les tuyaux, les patins, les ailettes de profondeur
    cyl((s*.30, .06, .38), (s*.66, .06, .40), .028, 'lai', 10); [tz([(0, 0)], 'lai', 4) for _ in ()]; [B('fer', min(s*q, s*(q+.03)), max(s*q, s*(q+.03)), .02, .10, .34, .43, .008) for q in (.42, .60)]; LI([(s*.24, .27, .30), (s*.40, .24, .34), (s*.56, .15, .36), (s*.66, .10, .34)], .011, 'fer', 6)
    TU([(s*.21, -.44+(.10*(abs(z)-.45)/.17 if abs(z) > .45 else 0), z) for z in np.linspace(-.62, .62, N_(18, 9))], .024, 'lai', 8); [LI([(s*.21, -.44, z), (s*.20, -.36, z*.98), (s*.15, -.27, z*.9)], .016, 'fer', 6) for z in (-.36, 0, .36)]; [bo(s*.21, -.415, z, .02) for z in (-.36, 0, .36)]
    B('fer', min(s*.30, s*.42), max(s*.30, s*.42), .105, .135, -.16, -.04, .01); B('fer', min(s*.18, s*.24), max(s*.18, s*.24), -.05, .01, -.72, -.56, .01); LI([(s*.30, -.12, .1), (s*.36, -.10, -.12), (s*.33, -.06, -.38), (s*.28, -.03, -.55)], .012, 'lai', 6)
    NA([[(s*x, y, z) for x, z in ((.32, -.46), (.60, -.56), (.60, -.68), (.26, -.62))] for y in (-.012, .012)], 'lai', double=True); TU([(s*.32, 0, -.46), (s*.60, 0, -.56), (s*.60, 0, -.68), (s*.26, 0, -.62)], .010, 'lai', 6)
for s in S2:   # le gouvernail
    NA([[(s*.010, y, z) for y, z in ((.24, -.52), (.50, -.66), (.50, -.80), (.10, -.78))]], 'lai', double=True)
    if s > 0: NA([[(-.010, y, z) for y, z in ((.24, -.52), (.50, -.66), (.50, -.80), (.10, -.78))], [(.010, y, z) for y, z in ((.24, -.52), (.50, -.66), (.50, -.80), (.10, -.78))]], 'lai', double=True); TU([(0, .24, -.52), (0, .50, -.66), (0, .50, -.80), (0, .10, -.78)], .011, 'lai', 6)
an2 = lambda c, u, v, r, e, m, n=22: anneau(c, u, v, r, e, m, n, 7)
an2((0, .42, .02), (1, 0, 0), (0, 1, 0), .075, .016, 'lai'); TO(0, .32, .02, [(.09, 0), (.09, .012), (.04, .022), (.03, .04), (0, .045)], 'lai', 18); [bo(.07*cos(a), .335, .02+.07*sin(a), .009) for a in np.arange(6)/6*TAU]   # l'anneau de levage
TO(0, .30, -.30, [(.055, 0), (.055, .03), (.04, .035), (.04, .05)], 'lai', 16); [LI([(.045*cos(a), .345, -.30+.045*sin(a)), (.05*cos(a), .40, -.30+.05*sin(a)), (0, .44, -.30)], .005, 'lai', 5) for a in np.arange(4)/4*TAU]   # la cage de la balise
for x in (-.10, .10): anneau((x, .335, .27), (0, 0, 1), (0, 1, 0), .085, .014, 'lai', 22, 6)
for k in range(N_(9, 4)): anneau((-.085+.17*k/(N_(9, 4)-1), .335, .27), (0, 0, 1), (0, 1, 0), .062, .011, 'fer', 16, 5)
cyl((-.12, .335, .27), (.12, .335, .27), .018, 'lai', 8); LI([(.02, .36, .33), (.04, .33, .45), (.03, .28, .56)], .008, 'fer', 5)   # le dévidoir
for z in (-.45, .12): anneau((0, .30, z), (1, 0, 0), (0, 1, 0), .035, .008, 'fer', 14, 5)
objet('pince')   # la pince, à l'articulation
bo(0, 0, 0, .04); cyl((0, 0, 0), (0, -.10, .17), .022, 'lai', 10); cyl((0, -.02, .02), (0, -.075, .115), .032, 'fer', 12); bo(0, -.10, .17, .034); cyl((0, -.10, .17), (0, -.12, .34), .018, 'lai', 10); an2((0, -.12, .335), (1, 0, 0), (0, 1, 0), .026, .010, 'fer')
for s in S2: LI([(s*.014, -.12, .345), (s*.055, -.122, .39), (s*.050, -.125, .45), (s*.012, -.128, .495)], [.012, .013, .011, .006], 'fer', 7); LI([(s*.028, -.10, .20), (s*.03, -.108, .27), (s*.022, -.115, .33)], .007, 'lai', 5)
objet('pj')   # un projecteur, sur son étrier : l'avant vers +z
tz([(-.16, .02), (-.15, .06), (-.10, .088), (-.02, .096), (.08, .108), (.115, .122), (.13, .122), (.13, .104), (.10, .100)], 'lai', 28); an(.055, .108, .008, 'fer'); an(.13, .116, .010); [tz([(z, .08), (z+.004, .10), (z+.010, .10), (z+.012, .08)], 'fer', 24) for z in (-.09, -.065, -.04)]
for a in np.arange(4)/4*TAU+pi/4: B('fer', .113*cos(a)-.02, .113*cos(a)+.02, .113*sin(a)-.006, .113*sin(a)+.006, .10, .19, .003, 9)   # les volets
for s in S2: LI([(0, -.13, 0), (s*.09, -.12, 0), (s*.128, -.04, 0), (s*.126, .02, 0)], .010, 'fer', 6); bo(s*.128, 0, 0, .018)
objet('vi'); tz([(.108, .102), (.120, .07), (.126, .035), (.128, 0)], 'lam', 24)
objet('ca')   # le carénage d'une hélice, l'axe en z
tz([(-.075, .150), (-.07, .162), (0, .166), (.07, .162), (.078, .152), (.07, .143), (0, .147), (-.07, .143), (-.075, .150)], 'cui', 32); [an(z, .160, .008) for z in (-.068, .070)]; [bo(.168*cos(a), .168*sin(a), 0, .008) for a in np.arange(10)/10*TAU]
for a in np.arange(3)/3*TAU+.5: cyl((.148*cos(a), .148*sin(a), -.055), (.02*cos(a), .02*sin(a), -.055), .009, 'lai', 6)
tz([(-.08, 0), (-.075, .02), (-.02, .026), (-.01, 0)], 'lai', 14)
objet('he')   # l'hélice de bronze : quatre pales en vrille
tz([(-.02, 0), (-.015, .026), (.02, .026), (.045, .012), (.05, 0)], 'lai', 16)
for k in range(4):
    a0 = k*pi/2; f = lambda u, v, e: ((lambda r, a, z: (r*cos(a0+a), r*sin(a0+a), z+e))(.018+.118*u, (v-.5)*(.62+.55*sin(pi*min(1, u*1.05)))*(1-.35*u), (v-.5)*.075*(1.25-.7*u)))
    NA([[f(u, v, .004) for v in np.linspace(0, 1, N_(7, 4))] for u in np.linspace(0, 1, N_(9, 5))]+[[f(1-u, v, -.004) for v in np.linspace(0, 1, N_(7, 4))] for u in np.linspace(0, 1, N_(9, 5))], 'lai', double=True)
objet('balise'); boule(0, 0, 0, .030, 'rou', nu=12, nv=8)
D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in G.objs if G.objs[n]}; print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), flush=True)
if 'compte' not in sys.argv:
    for n in D0: scene(); o, D = poser(n); c = bpy.context.scene.cycles; c.max_bounces = 2; c.diffuse_bounces = 1; fond((1, 1, 1), 1.); J = lisse(D, cuire(o, SPP), r=.02).mean(1); D['J'] = np.c_[np.clip(J*1.15, 0, 1.1), J*0, J*0]; D['L'] = D['J']*0; D0[n] = D
    f = f"{OUT}/robot{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

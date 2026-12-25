# Paris 1900 : le fiacre verni, son cheval qui trotte (les jambes à part), les lanternes de cuivre ; le bal musette : l'accordéon, la chaise de bistrot ; deux finesses
#   python epoque.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/fous.py").read().split("SH, W = ")[0]+"\n"+[l for l in open(ICI+"/fous.py") if l.startswith("disque")][0])
from glaise import Glaise, reduire
from math import sqrt
for n, c in (('verni', '#141216'), ('verni2', '#4a1018'), ('filet', '#d9a94a'), ('laiton', '#d2a044'), ('cuirn', '#2a1a14'), ('cuirb', '#6a3e22'), ('rideau', '#d8c8a0'), ('vitre', '#a8c2cc'), ('flamme', '#ffd890'), ('boisr', '#7c2418'), ('ferr', '#3a3836'), ('robe', '#7a4a2a'), ('robef', '#4a2a18'), ('crin', '#1c120e'), ('sabot', '#241a14'), ('blancc', '#efe6d6'), ('oeilc', '#0e0a08'), ('nacre', '#e9e0d4'), ('nacre2', '#b9a79a'), ('acr', '#a8141c'), ('acrf', '#6c0c12'), ('souf', '#8a1a20'), ('souf2', '#e2c27a'), ('touche', '#f6f2e6'), ('ebene', '#15120f'), ('hetre', '#b07a42'), ('hetre2', '#8a5a2c'), ('cannage', '#d8b878'), ('lin', '#f6f1e6'), ('cuirl', '#7a1c1a'), ('feuilletp', '#efe4c8'), ('tranchel', '#d9c49a'), ('dorure', '#c99a3e')): mat(n, c, rough=.8)
objet = lambda n: G.objet(n)
def argile(b0, b1, pas, m, nf, f, quoi=None): g = Glaise(b0, b1, pas); f(g); V, F = g.peau(2); V, F = reduire(V, F, nf); K = None if quoi is None else quoi(V[F].mean(1)); G.add(V, F, m, L=9) if K is None else [G.add(V, F[K == k], m[k], L=9) for k in range(len(m)) if (K == k).any()]
# ================================================================== le cheval : le corps du parvis, sans ses jambes ; bai, les balzanes blanches, le harnais
src = open(ICI+'/parvis.py').read().split('\n'); a = next(i for i, l in enumerate(src) if l.startswith('def cheval(')); b = next(i for i, l in enumerate(src) if l.startswith('def corps_empereur')); L_ = src[a:b]; j = next(i for i, l in enumerate(L_) if 'def jambe' in l); k = next(i for i, l in enumerate(L_) if 'for q in range(9)' in l); exec('\n'.join(L_[:j]+['    CR = g.D.copy()'])+'\n'); exec('def crins(g):\n    E, M, C = g.ell, g.meche, g.cone\n'+'\n'.join(L_[k:]))
PAS = .024 if not LOIN else .034
objet('cheval')
def sans(g): cheval(g); [g.ell((q*.17, y, .98), (.13, .19, .24), .10) for q in S2 for y in (-.48,)]; [g.ell((q*.18, .52, .98), (.15, .24, .26), .10) for q in S2]
argile((-.5, -1.75, .5), (.5, 1.42, 2.45), PAS, 'robe', F_(9000, 2200), sans); argile((-.5, -1.75, .3), (.5, 1.42, 2.45), PAS*.8, 'crin', F_(6500, 1500), crins)
for q in S2: boule(q*.112, -1.212, 1.945, .026, 'oeilc', nu=10, nv=7)
def sangle(P, l, m='cuirn', n=5): lisr(P, l, m, 8, n)
tube([(.250*cos(a), -.60-.18*sin(a)*.4, 1.38+.46*sin(a)) for a in np.linspace(0, 2*pi, F_(37, 19))], .055, 'cuirn', 10); tube([(.268*cos(a), -.60-.18*sin(a)*.4, 1.38+.48*sin(a)) for a in np.linspace(0, 2*pi, F_(37, 19))], .014, 'laiton', 6)   # le collier
tube([(.36*cos(a), -.10, 1.20+.42*sin(a)) for a in np.linspace(0, 2*pi, F_(37, 19))], .026, 'cuirn', 7); [boule(q*.05, -.10, 1.65, .022, 'laiton', nu=9, nv=6) for q in S2]; bx(-.13, .13, -.22, .02, 1.58, 1.645, 'cuirn', .02)
for q in S2:
    sangle([(q*.28, -.58, 1.30), (q*.36, 0, 1.18), (q*.38, .60, 1.12), (q*.42, 1.30, 1.02)], .019); sangle([(q*.02, .30, 1.60), (q*.28, .62, 1.52), (q*.33, .82, 1.20)], .013); sangle([(q*.33, .82, 1.20), (0, 1.06, 1.16)], .015)
    lisr([(q*.48, -1.05, 1.18), (q*.47, -.4, 1.12), (q*.46, .6, 1.02), (q*.42, 1.62, .86)], [.022, .030, .030, .030], 'boisr', 9, 6); boule(q*.48, -1.06, 1.18, .032, 'laiton', nu=9, nv=6)   # les brancards
    sangle([(q*.115, -1.12, 2.10), (q*.128, -1.20, 1.86), (q*.110, -1.38, 1.70)], .010); boule(q*.118, -1.38, 1.70, .020, 'laiton', nu=9, nv=6); bx(q*.128-.008, q*.128+.008, -1.31, -1.17, 1.88, 2.00, 'cuirn', .006)   # la bride, les œillères
    lisr([(q*.10, -1.40, 1.66), (q*.24, -.95, 1.62), (q*.20, -.35, 1.70), (q*.12, .60, 1.72), (q*.10, 1.86, 1.86)], .0075, 'cuirb', 6, 7)   # les rênes
sangle([(-.10, -1.36, 1.78), (0, -1.42, 1.80), (.10, -1.36, 1.78)], .010); sangle([(-.11, -1.14, 2.09), (0, -1.21, 2.13), (.11, -1.14, 2.09)], .011)
# les jambes : le pivot à l'origine ; av/ar, le haut puis le bas (plié au genou)
for nom, P, r, zg in (('av', ((0, 0, .06), (0, -.02, -.44)), (.120, .074), .46), ('ar', ((0, .02, .08), (0, .26, -.40)), (.150, .080), .44)):
    objet(nom+'_h'); argile((-.2, -.25, -.55), (.2, .45, .25), PAS*.75, 'robe', F_(900, 300), lambda g: (g.cone(P[0], P[1], *r, .03), g.ell(P[1], (.070, .076, .085), .03)))
    objet(nom+'_b'); y1 = 0 if nom == 'av' else -.10
    argile((-.16, -.35, -.62), (.16, .25, .12), PAS*.6, ('robef', 'blancc', 'sabot'), F_(1500, 420), lambda g: (g.ell((0, 0, 0), (.066, .072, .080), .02), g.cone((0, 0, 0), (0, y1, -.36), .054, .046, .02), g.ell((0, y1, -.38), (.056, .062, .058), .02), g.cone((0, y1, -.38), (0, y1-.05, -.47), .050, .058, .02), g.cone((0, y1-.05, -.47), (0, y1-.075, -.535), .066, .086, .012), [g.meche([(.045*sin(a), y1+.045*cos(a), -.34), (.05*sin(a), y1+.075*cos(a), -.42), (.055*sin(a), y1+.07*cos(a), -.48)], [.018, .018, .005], .010) for a in np.linspace(-1.2, 1.2, 6)]), lambda C: np.where(C[:, 2] < -.475, 2, np.where(C[:, 2] < -.27, 1, 0)))
# ================================================================== le fiacre
objet('fiacre'); yl = lambda z: 2.60+.02*(z-1)+.34*max(0, (1.02-z)/.30)**2.2; yr = lambda z: 4.02-.02*(z-1)-.34*max(0, (1.05-z)/.33)**2.2; wx = lambda z: .575+.055*sin(pi*min(1, max(0, (z-.72)/1.0))*.9); Z = np.linspace(.72, 2.02, F_(27, 14)); nY = F_(18, 9)
for q in S2:
    nappe([[(q*wx(z), yl(z)+(yr(z)-yl(z))*t, z) for t in np.linspace(0, 1, nY)] for z in Z if z <= 1.36], 'verni2', vers=(q, 0, 0)); nappe([[(q*wx(z), yl(z)+(yr(z)-yl(z))*t, z) for t in np.linspace(0, 1, nY)] for z in Z if z >= 1.32], 'verni', vers=(q, 0, 0))
    fen = lambda y0, y1, z0, z1, m, e: nappe([[(q*(wx(z)+e), y, z) for y in np.linspace(y0, y1, 6)] for z in np.linspace(z0, z1, 6)], m, vers=(q, 0, 0), L=9)
    for y0, y1 in ((2.70, 2.86), (2.99, 3.55), (3.68, 3.92)):
        fen(y0, y1, 1.44, 1.90, 'vitre', .004); c = [(y0, 1.44), (y1, 1.44), (y1, 1.90), (y0, 1.90), (y0, 1.44)]; lisr([(q*(wx(z)+.006), y, z) for (a0, b0), (a1, b1) in zip(c, c[1:]) for t in np.linspace(0, .98, 7) for y, z in [(a0+(a1-a0)*t, b0+(b1-b0)*t)]], .012, 'filet', 5, 1)
        nappe([[(q*(wx(z)+.006), y0+(y1-y0)*(.02+.26*u*(1-.45*sin(pi*min(1, (1.90-z)/.46)))), z) for u in np.linspace(0, 1, 7)] for z in np.linspace(1.46, 1.89, 9)], 'rideau', double=True); nappe([[(q*(wx(z)+.006), y1-(y1-y0)*(.02+.26*u*(1-.45*sin(pi*min(1, (1.90-z)/.46)))), z) for u in np.linspace(0, 1, 7)] for z in np.linspace(1.46, 1.89, 9)], 'rideau', double=True)
    c = [(2.94, .80), (3.60, .80), (3.60, 1.96), (2.94, 1.96), (2.94, .80)]; lisr([(q*(wx(z)+.003), y, z) for (a0, b0), (a1, b1) in zip(c, c[1:]) for t in np.linspace(0, .98, 9) for y, z in [(a0+(a1-a0)*t, b0+(b1-b0)*t)]], .0055, 'verni', 5, 1); lisr([(q*(wx(1.36)+.006), yl(1.36)+(yr(1.36)-yl(1.36))*t, 1.36) for t in np.linspace(0, 1, 12)], .010, 'filet', 6, 1)
    lisr([(q*(wx(1.25)+.004), 3.08, 1.24), (q*(wx(1.25)+.030), 3.08, 1.24), (q*(wx(1.25)+.030), 3.18, 1.24)], .009, 'laiton', 7, 3)
    P = [(q*(wx(z)+.004), yy(z), z) for yy in (yl,) for z in np.linspace(.74, 2.0, 14)]; lisr(P, .008, 'filet', 5, 1); lisr([(q*(wx(z)+.004), yr(z), z) for z in np.linspace(.74, 2.0, 14)], .008, 'filet', 5, 1)
    # la lanterne de cuivre
    with G.at(q*.74, 2.50, 1.42): lisr([(-q*.14, .06, -.02), (-q*.05, 0, -.03)], .010, 'ferr', 6, 3); bx(-.055, .055, -.055, .055, 0, .19, 'laiton', .006); [bx(a-.036, a+.036, b-.036, b+.036, .025, .165, 'flamme', .002) for a, b in ((.024*q, 0), (0, -.024))]; lathe(0, 0, .19, [(.066, 0), (.050, .035), (.026, .055), (.030, .075), (.010, .095), (0, .10)], 'laiton', 14); lathe(0, 0, -.09, [(0, 0), (.018, .01), (.022, .05), (.040, .09)], 'laiton', 12)
    # les ailes, le marchepied, les ressorts
    for yc, r in ((2.12, .52), (3.82, .68)): nappe([[(q*(.60+.24*t), yc+r*cos(a), .10+r*(.62 if yc < 3 else .60)+r*.62*sin(a)*1.02+.012*sin(pi*t)) for t in np.linspace(0, 1, 5)] for a in np.linspace(.35, pi-.35, F_(17, 9))], 'verni', double=True)
    bx(q*.70-.13, q*.70+.13, 3.10, 3.44, .50, .525, 'ferr', .006); lisr([(q*.62, 3.27, .72), (q*.70, 3.27, .52)], .012, 'ferr', 6, 2)
    for yc, z0 in ((2.12, .50), (3.82, .62)):
        for k_ in range(4): l = .40-.075*k_; [lisr([(q*.50, yc-l, z0+.075+.02*0), (q*.50, yc-l*.5, z0+.075+s*(.055+.012*k_)*.8), (q*.50, yc, z0+.075+s*(.078+.013*k_)), (q*.50, yc+l*.5, z0+.075+s*(.055+.012*k_)*.8), (q*.50, yc+l, z0+.075)], .009, 'ferr', 5, 4) for s in S2]
nappe([[(x*wx(z), yl(z), z) for x in np.linspace(-1, 1, 7)] for z in Z], 'verni', vers=(0, -1, 0)); nappe([[(x*wx(z), yr(z), z) for x in np.linspace(-1, 1, 7)] for z in Z], 'verni', vers=(0, 1, 0)); nappe([[(x*wx(.72), yl(.72)+(yr(.72)-yl(.72))*t, .72) for x in (-1, 1)] for t in (0, 1)], 'verni', vers=(0, 0, -1))
nappe([[(x*.655, 2.50+1.58*t, 2.02+.075*(1-x*x)*(sin(pi*(.08+.84*t))**.5)) for x in np.linspace(-1, 1, 11)] for t in np.linspace(0, 1, 11)], 'cuirn', vers=(0, 0, 1)); lisr([(-.655, 2.50, 2.02), (.655, 2.50, 2.02), (.655, 4.08, 2.02), (-.655, 4.08, 2.02), (-.655, 2.50, 2.02)], .020, 'verni', 7, 1)
nappe([[(x*.42, yl(1.6)-.004, 1.46+.42*t) for x in (-1, 1)] for t in (0, 1)], 'vitre', vers=(0, -1, 0)); nappe([[(x*.26, yr(1.6)+.004, 1.52+.28*t) for x in (-1, 1)] for t in (0, 1)], 'vitre', vers=(0, 1, 0))
for x in (-.50, .50): lisr([(x, 2.70, 2.07), (x, 2.70, 2.17), (x, 3.90, 2.17), (x, 3.90, 2.07)], .010, 'laiton', 6, 2)
for y in (2.70, 3.10, 3.50, 3.90): lisr([(-.50, y, 2.17), (.50, y, 2.17)], .008, 'laiton', 6, 1)
with G.at(-.05, 3.35, 2.18): bx(-.36, .36, -.30, .22, 0, .24, 'cuirb', .02); [bx(x-.022, x+.022, -.306, .226, -.002, .246, 'cuirn', .004) for x in (-.22, .22)]; [boule(x, -.31, .15, .014, 'laiton', nu=8, nv=5) for x in (-.22, .22)]   # la malle
# le siège du cocher, le tablier, le fouet
bx(-.42, .42, 2.02, 2.50, 1.16, 1.26, 'cuirn', .03); bx(-.42, .42, 2.44, 2.54, 1.24, 1.58, 'cuirn', .03); [lisr([(q*.43, 2.06, 1.26), (q*.44, 2.10, 1.42), (q*.44, 2.48, 1.46)], .012, 'laiton', 7, 5) for q in S2]; bx(-.40, .40, 2.06, 2.48, .74, 1.17, 'verni', .015)
nappe([[(x*.42, 2.04-.62*min(1, t*1.5)-.10*max(0, t-.66)*3, .80+.02*t+.42*max(0, t-.60)*2.2) for x in np.linspace(-1, 1, 5)] for t in np.linspace(0, 1, 9)], 'verni', double=True); lisr([(.40, 2.00, 1.20), (.44, 1.85, 1.9), (.40, 1.45, 2.65)], [.014, .009, .005], 'cuirb', 7, 7); lisr([(.40, 1.45, 2.65), (.34, 1.10, 2.62), (.30, .95, 2.30)], .004, 'cuirn', 5, 7)
for y, r in ((2.12, .42), (3.82, .56)): lisr([(-.74, y, r), (.74, y, r)], .026, 'ferr', 8, 1)
bx(-.05, .05, 2.05, 3.90, .56, .64, 'ferr', .01)
objet('roue')   # rayon 1, l'axe sur x
tube([(0, .955*cos(a), .955*sin(a)) for a in np.linspace(0, 2*pi, F_(49, 25))], .050, 'boisr', 9); tube([(0, .99*cos(a), .99*sin(a)) for a in np.linspace(0, 2*pi, F_(49, 25))], .022, 'ferr', 7); tube([(.045, .945*cos(a), .945*sin(a)) for a in np.linspace(0, 2*pi, F_(49, 25))], .008, 'filet', 5)
for k in range(12): a = k*pi/6; lisr([(0, .10*cos(a), .10*sin(a)), (0, .5*cos(a), .5*sin(a)), (0, .93*cos(a), .93*sin(a))], [.034, .024, .030], 'boisr', 8, 3)
with G.at(0, 0, 0, ry=pi/2): lathe(0, 0, -.12, [(0, 0), (.10, .0), (.13, .05), (.13, .19), (.09, .24), (.075, .30), (.05, .32), (0, .325)], 'boisr', 18); lathe(0, 0, .165, [(.078, 0), (.080, .03), (.055, .06), (0, .065)], 'laiton', 14)
# ================================================================== le bal musette : l'accordéon chromatique (l'axe du soufflet sur x), la chaise
for nom, s in (('acc_g', -1), ('acc_d', 1)):
    objet(nom); bx(min(0, s*.115), max(0, s*.115), -.095, .095, -.17, .17, 'acr', .022); bx(min(0, s*.012), max(0, s*.012), -.10, .10, -.176, .176, 'laiton', .003); [bx(min(s*.02, s*.10), max(s*.02, s*.10), y-.003, y+.003, -.14, .14, 'souf2', .001) for y in (-.0965, .0965)]
    for k in range(5): lisr([(s*.035+s*.016*0, -.0965, -.12+.06*k), (s*.060, -.100, -.105+.06*k), (s*.090, -.0965, -.12+.06*k)], .0040, 'laiton', 5, 5)
    for i in range(F_(11, 6)):
        for j in range(3 if s > 0 else 4): boule(s*(.116), -.045+.030*j, -.145+.29*(i+.5*(j % 2))/F_(11, 6), .0095, 'nacre' if (i+j) % 3 else 'ebene', (.6, 1, 1), 9, 6)
    bx(min(s*.112, s*.118), max(s*.112, s*.118), -.075, .075, -.16, .16, 'nacre2', .003); lisr([(s*.05, .095, .15), (s*.02, .17, .10), (s*.02, .17, -.10), (s*.05, .095, -.15)], .012, 'cuirb', 8, 5)
objet('acc_s'); nP = 13   # le soufflet, large de 1 : le jeu l'étire
for q in range(4):
    pass
O = []
for i in range(2*nP+1): e = .0 if i % 2 else .020; O.append([(-.5+i/(2*nP), y*(.076+e), z*(.150+e)) for y, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))])
nappe(O, 'souf', double=True, L=.2)
for i in range(1, 2*nP, 2):
    x = -.5+(i+1)/(2*nP)
    if i < 2*nP-1: lisr([(x, -.097, -.171), (x, .097, -.171), (x, .097, .171), (x, -.097, .171), (x, -.097, -.171)], .0042, 'souf2', 4, 1)
objet('chaise'); lathe(0, 0, .44, [(0, 0), (.20, 0), (.212, .012), (.205, .030), (.17, .030)], 'hetre', F_(32, 16)); nappe([[(.17*k*cos(a), .17*k*sin(a), .468) for a in np.linspace(0, 2*pi, 25)] for k in (.01, 1)], 'cannage', vers=(0, 0, 1))
for q in S2: lisr([(q*.14, -.13, .45), (q*.17, -.17, .22), (q*.20, -.20, 0)], [.018, .015, .013], 'hetre', 9, 5); lisr([(q*.20, .24, 0), (q*.16, .17, .24), (q*.155, .16, .46), (q*.185, .20, .70), (q*.12, .235, .88), (0, .245, .92)], [.013, .015, .017, .016, .015, .015], 'hetre', 9, 6)
tube([(.115*cos(a), .215+.01*sin(a), .70+.13*sin(a)) for a in np.linspace(0, 2*pi, 33)], .010, 'hetre2', 7); tube([(.165*cos(a), .165*sin(a), .23) for a in np.linspace(0, 2*pi, 33)], .009, 'hetre2', 7)
objet('ombrelle')   # l'ombrelle de dentelle, ouverte ; la poignée à l'origine
lisr([(0, 0, -.06), (0, 0, .5), (0, 0, 1.02)], .008, 'hetre2', 7, 1); lisr([(0, 0, -.06), (0, -.03, -.10), (0, -.065, -.07)], .011, 'nacre', 8, 5); boule(0, 0, 1.03, .012, 'laiton', nu=8, nv=6)
nO = F_(80, 40); fo = lambda a, t: ((.012+.47*t)*cos(a)*(1-.045*abs(sin(a*4))*t), (.012+.47*t)*sin(a)*(1-.045*abs(sin(a*4))*t), 1.00-.25*t**1.75+.018*abs(sin(a*4))*t); AO = np.linspace(0, 2*pi, nO+1)
nappe([[fo(a_, t) for a_ in AO] for t in np.linspace(0, .86, F_(10, 6))], 'lin', double=True, vers=(0, 0, 1)); nappe([[(lambda p: (p[0]*(1+.10*t), p[1]*(1+.10*t), p[2]-.055*t-.010*abs(sin(a_*20))*t))(fo(a_, .86)) for a_ in AO] for t in np.linspace(0, 1, 4)], 'blancc', double=True)
for k in range(8): a_ = k*pi/4; lisr([tuple(np.array(fo(a_, t))-(0, 0, .006)) for t in np.linspace(.02, .86, 6)], .0032, 'ferr', 4, 2); lisr([(0, 0, .70), tuple(np.array(fo(a_, .45))-(0, 0, .008))], .0024, 'ferr', 4, 1)
objet('canne'); lisr([(0, 0, .06), (0, 0, -.45), (0, 0, -.86)], [.010, .009, .007], 'ebene', 8, 1); boule(0, 0, .075, .020, 'laiton', nu=12, nv=8); lathe(0, 0, -.89, [(0, 0), (.009, .004), (.010, .05)], 'laiton', 9)
objet('lampionm')   # le lampion de papier plissé, blanc : le jeu le teinte ; accroché à l'origine
LP = [(.045, -.04)]+[((.050+.085*sin(pi*(i+.5)/9)**.8)+(.006 if k else -.006), -.04-.26*(i+k*.5)/9) for i in range(9) for k in (0, 1)]+[(.045, -.30)]; nL = F_(24, 14)
nappe([[(r*cos(a_), r*sin(a_), z) for a_ in np.linspace(0, 2*pi, nL+1)] for r, z in LP], 'blancc', double=True, L=.3)
objet('lampionm_f'); lathe(0, 0, -.045, [(0, 0), (.048, .002), (.046, .014), (0, .016)], 'laiton', 12); lathe(0, 0, -.312, [(0, 0), (.046, .002), (.048, .014), (0, .016)], 'laiton', 12); lisr([(0, 0, -.03), (0, 0, .0)], .004, 'ferr', 5, 1); lisr([(0, 0, -.31), (0, 0, -.40)], [.010, .016], 'souf2', 7, 2)
objet('matb')   # le mât du bal : bois tourné, ruban en spirale, pomme dorée, cocarde
lathe(0, 0, 0, [(.20, 0), (.20, .05), (.16, .08), (.15, .20), (.10, .26), (.070, .32), (.060, .40)], 'boisr', F_(24, 14)); lathe(0, 0, .40, [(.058, 0), (.056, 1.0), (.050, 2.8), (.046, 3.62), (.070, 3.66), (.070, 3.70), (.046, 3.74), (.03, 3.80), (0, 3.80)], 'blancc', F_(18, 10)); boule(0, 0, 4.27, .075, 'laiton', nu=F_(16, 10), nv=F_(12, 8))
for ph, m in ((0, 'acr'), (pi, 'nacre2')): nappe([[((.0600-.0035*(z-.4))*cos(ph+z*7.5+d), (.0600-.0035*(z-.4))*sin(ph+z*7.5+d), z) for d in (-.62, 0, .62)] for z in np.linspace(.42, 4.0, F_(110, 50))], m if ph == 0 else 'acrf', vers='dehors', L=9)
objet('gueridon'); lathe(0, 0, .70, [(0, 0), (.29, 0), (.30, .010), (.295, .024), (0, .026)], 'nacre', F_(36, 18)); tube([(.299*cos(a_), .299*sin(a_), .713) for a_ in np.linspace(0, 2*pi, 37)], .011, 'laiton', 6); lathe(0, 0, .06, [(.05, 0), (.030, .08), (.024, .30), (.030, .56), (.09, .64)], 'ferr', 14)
for k in range(3): a_ = k*2*pi/3; lisr([(0, 0, .16), (.10*cos(a_), .10*sin(a_), .13), (.20*cos(a_), .20*sin(a_), .05), (.26*cos(a_), .26*sin(a_), .012)], [.022, .020, .016, .020], 'ferr', 8, 5)
lathe(.05, .08, .726, [(0, 0), (.036, 0), (.037, .16), (.030, .20), (.013, .24), (.013, .30), (0, .30)], 'v2', 16); lathe(.05, .08, .78, [(.0378, 0), (.0378, .07)], 'nacre', 16)
for x, y in ((-.12, -.06), (.13, -.09)): lathe(x, y, .726, [(0, 0), (.028, .001), (.006, .008), (.005, .055), (.024, .075), (.031, .105), (.027, .135)], 'vitre', 14); lathe(x, y, .803, [(0, 0), (.024, .002), (.028, .026), (0, .027)], 'acrf', 14)
# ================================================================== le vieux livre et le cadre des bouquinistes (même atelier) ; le livre regarde +z du jeu (-y ici), la charnière à l'origine
objet('plat')   # un plat de cuir : la planche aux bords arrondis, les coins et le fermoir de laiton ; x de 0 à .21
lC, hC = .212, .290
with G.at(0, 0, 0):
    B_ = [(0, -hC/2), (lC, -hC/2), (lC, hC/2), (0, hC/2)]; nB = F_(13, 7)
    for y, v in ((-.0045, -1), (.0045, 1)): nappe([[(lC*u, y*(1-.35*max(0, abs(2*u-1)-.94)/.06)*(1-.35*max(0, abs(2*t-1)-.95)/.05), -hC/2+hC*t) for u in np.linspace(0, 1, 9)] for t in np.linspace(0, 1, 9)], 'cuirl', vers=(0, v, 0))
    lisr([(0, 0, -hC/2), (lC, 0, -hC/2), (lC, 0, hC/2), (0, 0, hC/2), (0, 0, -hC/2)], .0046, 'cuirl', 8, 1)
    for sx, sz in ((1, 1), (1, -1)):
        x, z = lC-.001, sz*(hC/2-.001); nappe([[(x+.004-.050*u*(1-t*.0), -.0062, z+sz*.004-sz*.050*t*(1-u)) for u in np.linspace(0, 1, 7)] for t in np.linspace(0, 1, 7)], 'laiton', vers=(0, -1, 0)); lisr([(x-.046, -.0064, z+sz*.004), (x-.020, -.0070, z-sz*.020), (x+.004, -.0064, z-sz*.046)], .0022, 'laiton', 6, 4); boule(x-.012, -.0065, z-sz*.012, .0042, 'laiton', (1, .6, 1), 10, 6); lisr([(x+.004, 0, z-sz*.046), (x+.004, 0, z+sz*.004), (x-.046, 0, z+sz*.004)], .0060, 'laiton', 7, 1)
objet('dosl')   # le dos à cinq nerfs
nappe([[(.0+.017*cos(a_)*0-.004-.013*sin(a_), .020*cos(a_)+.012, z) for a_ in np.linspace(0, pi, 11)] for z in np.linspace(-hC/2, hC/2, F_(31, 13))], 'cuirl', double=True)
for z in np.linspace(-.105, .105, 5): lisr([(-.004-.0145*sin(a_), .0215*cos(a_)+.012, z) for a_ in np.linspace(0, pi, 11)], .0034, 'cuirl', 6, 2); [lisr([(-.004-.0140*sin(a_), .0210*cos(a_)+.012, z+d) for a_ in np.linspace(0, pi, 11)], .0009, 'laiton', 4, 2) for d in (-.0065, .0065)]
objet('bloc')   # le bloc des feuilles : la gouttière creusée, les tranches striées, le bombé près de la couture
nU, nF = F_(19, 9), F_(22, 9); hP = .272; lP = .196; top = lambda u: .0115*(1-exp(-u*9))*(1-.10*u)+.0008 if False else .0125*(1-math.exp(-u*11))
nappe([[(lP*u, -top(u), -hP/2+hP*t) for u in np.linspace(0, 1, nU)] for t in np.linspace(0, 1, 5)], 'feuilletp', vers=(0, -1, 0))
for sz in S2: nappe([[(lP*u-.006*sin(pi*v)*(u > .97), .010*(1-v)-top(u)*v, sz*(hP/2-.0010*(k % 2))) for u in np.linspace(0, 1, nU)] for k, v in enumerate(np.linspace(0, 1, nF))], 'tranchel', double=True, L=9)
nappe([[(lP-.006*sin(pi*v)-.0010*(k % 2), .010*(1-v)-top(1)*v, z) for z in np.linspace(-hP/2, hP/2, 5)] for k, v in enumerate(np.linspace(0, 1, nF))], 'tranchel', vers=(1, 0, 0), L=9)
objet('cadre')   # le cadre doré : gorge, rang de perles, feuilles d'acanthe aux angles ; le jour fait .64 x .46
LX, LZ = .32, .23; PR = [(0, .004), (.006, -.010), (.014, -.012), (.018, -.006), (.034, -.012), (.046, -.026), (.058, -.030), (.066, -.022), (.070, -.004), (.070, .012), (0, .012)]
for (sx, sz, h_) in ((0, 1, 1), (0, -1, 1), (1, 0, 0), (-1, 0, 0)):
    R0 = []
    for e, y in PR: R0.append([((LX+e)*(2*u-1), y, sz*(LZ+e)) if h_ else (sx*(LX+e), y, (LZ+e)*(2*u-1)) for u in np.linspace(0, 1, F_(15, 6))])
    nappe(R0, 'dorure', vers=(0, -1, 0), double=True)
    n = F_(44, 20) if h_ else F_(32, 14)
    for i in range(n): t = (2*(i+.5)/n-1); boule(*((LX*t, -.0105, sz*(LZ+.012)) if h_ else (sx*(LX+.012), -.0105, LZ*t)), .0046, 'dorure', nu=F_(7, 5), nv=F_(5, 4))
for sx in S2:
    for sz in S2:
        for k in range(5): a_ = pi/4+(k-2)*.36; l = .062-.006*abs(k-2); c = np.array([sx*(LX+.030), -.026, sz*(LZ+.030)]); d = np.array([sx*cos(a_), 0, sz*sin(a_)]); lisr([tuple(c-d*.030), tuple(c+d*l*.4+np.array([0, -.012, 0])), tuple(c+d*l+np.array([0, -.004, 0]))], [.005, .010, .002], 'dorure', 8, 5)
        boule(sx*(LX+.026), -.034, sz*(LZ+.026), .011, 'dorure', (1, .7, 1), 12, 8)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/epoque.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.015).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/epoque{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

# Le piano droit des sœurs : noyer ciré, 85 touches, bougeoirs de laiton, partitions, pédales, tabouret à vis
#   python chorale.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers le musicien, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/fous.py").read().split("SH, W = ")[0]+"\n"+[l for l in open(ICI+"/fous.py") if l.startswith("disque")][0])
for n, c, rf, ro, me in (('noyer', '#4a2614', .6, .28, 0), ('noyer2', '#6b3a1c', .6, .3, 0), ('ronce', '#7d4722', .6, .25, 0), ('ivoire', '#f4ecd8', .5, .25, 0), ('ebene', '#141012', .5, .25, 0), ('laiton', '#d2a044', .6, .3, .5), ('feutre', '#8a1420', .1, .9, 0), ('papier', '#f3ecd8', .1, .9, 0), ('encre', '#241c18', .1, .9, 0), ('cire', '#f6efdd', .2, .6, 0), ('velours', '#6d1420', .1, .85, 0)): mat(n, c, rf, ro, me)
G.objet('piano'); W2 = .74
bx(-W2, W2, -.02, .28, .06, 1.24, 'noyer', .008); bx(-W2-.03, W2+.03, -.06, .30, 1.24, 1.275, 'noyer', .010); bx(-W2-.015, W2+.015, -.045, .285, 1.222, 1.24, 'noyer2', .006); bx(-W2-.02, W2+.02, -.05, .29, 0, .07, 'noyer', .008)
for x0, x1 in ((-.68, -.25), (-.21, .21), (.25, .68)):   # les panneaux du haut et du bas : cadre mouluré, ronce au milieu, filet de laiton
    for z0, z1 in ((.90, 1.19), (.14, .60)):
        c = [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]; bx(x0+.02, x1-.02, -.024, -.018, z0+.02, z1-.02, 'ronce', .002)
        for i in range(4): a, b = c[i], c[(i+1) % 4]; tube([(a[0], -.026, a[1]), (b[0], -.026, b[1])], .010, 'noyer2', 8); k = .030; m = ((x0+x1)/2, (z0+z1)/2); q = lambda p: (p[0]+(k if p[0] < m[0] else -k), -.0255, p[1]+(k if p[1] < m[1] else -k)); tube([q(a), q(b)], .0018, 'laiton', 5)
bx(-W2, W2, -.36, 0, .655, .70, 'noyer', .008); bx(-W2, W2, -.372, -.352, .655, .725, 'noyer2', .006); bx(-W2, W2, -.045, -.02, .70, .86, 'noyer', .004); bx(-.64, .64, -.052, -.044, .733, .742, 'feutre', .001)
for q in S2:
    bx(q*.69-.05, q*.69+.05, -.365, 0, .70, .80, 'noyer', .012); tube([(q*.69, -.365, .755+.0), (q*.69, -.372, .755)], .034, 'ronce', 18)
    lathe(q*.67, -.30, 0, [(.0, 0), (.042, 0), (.042, .035), (.026, .05), (.034, .09), (.030, .16), (.022, .26), (.020, .42), (.030, .50), (.024, .53), (.040, .57), (.044, .62), (.040, .655)], 'noyer', 22)
    [lisr([(q*(.60-.0), -.028, 1.045), (q*.60, -.075, 1.020), (q*.60, -.115, 1.045), (q*.60, -.120, 1.085)], .0055, 'laiton', 7, 6)]; disque(q*.60, -.030, 1.045, .024, 'laiton'); lathe(q*.60, -.120, 1.085, [(0, 0), (.034, .002), (.036, .008), (.014, .010), (.013, .035), (.0, .035)], 'laiton', 18); lathe(q*.60, -.120, 1.115, [(.0105, 0), (.0105, .095), (.007, .100), (0, .099)], 'cire', 12); [lisr([(q*.60+.0105*cos(a), -.120+.0105*sin(a), 1.21), (q*.60+.0125*cos(a), -.120+.0125*sin(a), 1.19-.02*(k % 2)), (q*.60+.011*cos(a), -.120+.011*sin(a), 1.17-.02*(k % 3))], [.002, .003, .002], 'cire', 5, 2) for k, a in enumerate((.3, 2.2, 4.4))]
n = F_(50, 28); w = 1.24/n
for i in range(n):
    x = -.62+i*w; bx(x+.0006, x+w-.0006, -.335, -.055, .705, .737, 'ivoire', .0022)
    if i % 7 in (0, 1, 3, 4, 5) and i < n-1: bx(x+w-.0065*(50/n), x+w+.0065*(50/n), -.235, -.055, .736, .7495, 'ebene', .0025)
bx(-.30, .30, -.075, -.045, .885, .897, 'noyer2', .003)
for x0, x1 in ((-.20, -.004), (.004, .20)):   # la partition ouverte
    g = lambda u, v: (x0+(x1-x0)*u, -.062-.018*sin(pi*u)-.0*v+.028*v, .898+.265*v); nappe([[g(u, v) for u in np.linspace(0, 1, 9)] for v in np.linspace(0, 1, 5)], 'papier', double=True, vers=(0, -1, 0))
    for k in range(F_(7, 4)):
        v = .12+.115*k*(7/F_(7, 4)); [lisr([tuple(np.array(g(u, v+d*.012))+[0, -.0012, 0]) for u in np.linspace(.08, .92, 7)], .00045, 'encre', 3, 1) for d in range(F_(5, 3))]
        if not LOIN: [boule(*(np.array(g(.14+.065*j, v+.012*((j*5+k*3) % 5)))+[0, -.0018, 0]), .0034, 'encre', (1.2, .3, .9), 7, 5) for j in range(12)]
for x in (-.07, 0, .07): lisr([(x, -.02, .055), (x, -.10, .052), (x, -.155, .045)], [.008, .010, .014], 'laiton', 9, 4)
G.objet('tabouret')
lathe(0, 0, .465, [(0, .030), (.14, .026), (.168, .012), (.172, -.004), (.165, -.012), (0, -.012)], 'velours', 34); tube([(.170*cos(a), .170*sin(a), .457) for a in np.linspace(0, 2*pi, 41)], .0075, 'noyer2', 7); [boule(.171*cos(a), .171*sin(a), .468, .0045, 'laiton', nu=7, nv=5) for a in np.arange(F_(36, 18))*2*pi/F_(36, 18)]
lathe(0, 0, .12, [(.0, 0), (.030, .0), (.044, .04), (.034, .09), (.022, .12), (.026, .20), (.020, .24), (.016, .33), (.09, .336), (0, .336)], 'noyer', 24)
for k in range(4): a = k*pi/2+pi/4; lisr([(.02*cos(a), .02*sin(a), .20), (.09*cos(a), .09*sin(a), .17), (.16*cos(a), .16*sin(a), .07), (.20*cos(a), .20*sin(a), .018), (.225*cos(a), .225*sin(a), .020)], [.018, .018, .015, .014, .010], 'noyer', 9, 6)
# ——— la tribune du pape : dalle moulurée, culots sculptés, garde-corps gothique ajouré, tenture de velours frangée d'or (face vers -y, le sol à z = 0)
for n, c, rf, ro, me in (('pbl', '#cfc09c', .15, .85, 0), ('pbl2', '#b8a680', .15, .88, 0), ('dore', '#d8a83c', .7, .3, .55), ('vrouge', '#8c1019', .15, .85, 0), ('chene', '#5a3518', .35, .55, 0), ('chene2', '#472810', .35, .55, 0), ('fer', '#2a2724', .5, .45, .5)): mat(n, c, rf, ro, me)
G.objet('tribune'); L9 = 4.4; Y0, Y1 = -1.30, 1.30
pr = [(0, 0), (.10, 0), (.10, -.05), (.07, -.08), (.045, -.13), (.05, -.17), (.02, -.19), (.0, -.26), (-.06, -.30), (-.06, -.34)]   # le profil de la corniche, qui tourne sur trois côtés
nappe([[(-L9-d, Y1, z), (-L9-d, Y0-d, z), (L9+d, Y0-d, z), (L9+d, Y1, z)] for d, z in pr], 'pbl', L=30); pl([(-L9, Y0, .0), (L9, Y0, .0), (L9, Y1, .0), (-L9, Y1, .0)], 'pbl2'); pl([(-L9, Y1, -.34), (L9, Y1, -.34), (L9, Y0, -.34), (-L9, Y0, -.34)], 'pbl2'); lisr([(-L9-.055, Y0-.055, -.15), (L9+.055, Y0-.055, -.15)], .022, 'dore', 8)
for k in range(F_(44, 22)): x = -L9+.10+k*(2*L9-.2)/(F_(44, 22)-1); boule(x, Y0-.035, -.225, .035, 'pbl', (1, .8, 1), F_(9, 6), F_(6, 4))   # le rang de perles
for i in range(7):   # les culots : trois ressauts, un bouquet de feuilles, un bouton doré
    x = -3.95+i*7.9/6
    for a, b, z0, z1 in ((.23, 1.0, -.34, -.46), (.19, .82, -.46, -.62), (.14, .60, -.62, -.80)): bx(x-a, x+a, .95-b*1.55, 1.25, z1, z0, 'pbl', .03)
    for t, y, z in ((.13, -.62, -.42), (.11, -.34, -.60), (.09, .0, -.78)):
        for u in (-1, 0, 1): a = u*.75; lisr([(x+sin(a)*t*.4, y+.12, z-.10), (x+sin(a)*t, y-.02, z-.05), (x+sin(a)*t*1.35, y-.10*cos(a), z+.03), (x+sin(a)*t*1.2, y-.15*cos(a), z+.005)], [.030, .045, .035, .012], 'pbl2', F_(8, 5), F_(5, 3))
    boule(x, .30, -.86, .075, 'dore', nu=F_(14, 8), nv=F_(9, 6))
def rambarde(P0, P1, n):   # une travée = une arcade trilobée, un quatre-feuilles au-dessus
    P0, P1 = np.array(P0, float), np.array(P1, float); d = (P1-P0)/n; e = d/np.linalg.norm(d); W = np.linalg.norm(d); no = np.array([-e[1], e[0]])
    q = lambda k, u, z, o=0.: (*(P0+d*k+e*u+no*o), z)
    for z, h, t in ((.055, .055, .085), (.985, .040, .105)): a, b = P0-e*.09, P1+e*.09; nappe([[(*(a+no*o), zz) for o, zz in ((-t, z-h), (-t, z+h*.6), (-t*.7, z+h), (t*.7, z+h), (t, z+h*.6), (t, z-h), (-t, z-h))], [(*(b+no*o), zz) for o, zz in ((-t, z-h), (-t, z+h*.6), (-t*.7, z+h), (t*.7, z+h), (t, z+h*.6), (t, z-h), (-t, z-h))]], 'pbl', double=True, L=30)
    for k in range(n+1): tube([q(k, 0, .10), q(k, 0, .96)], .034, 'pbl', F_(10, 7)); [boule(*q(k, 0, z), .048, 'pbl', (1, 1, .5), F_(10, 6), F_(6, 4)) for z in (.13, .56)]
    for k in range(n):
        c = W/2; r = W*.36; tri = [q(k, c+u*W, z) for u, z in ((-.46, .54), (-.42, .60), (-.24, .60), (-.27, .67), (-.16, .73), (0, .765), (.16, .73), (.27, .67), (.24, .60), (.42, .60), (.46, .54))]; lisr(tri, .019, 'pbl', F_(8, 5), F_(3, 2)); tube([q(k, c+.105*cos(a), .860+.082*sin(a)) for a in np.linspace(0, 2*pi, F_(21, 13))], .015, 'pbl', F_(7, 5)); boule(*q(k, c, .86), .026, 'dore', nu=F_(10, 6), nv=F_(6, 4))
rambarde((-L9+.10, Y0+.10), (L9-.10, Y0+.10), 26); rambarde((-L9+.10, Y1), (-L9+.10, Y0+.10), 7); rambarde((L9-.10, Y0+.10), (L9-.10, Y1), 7)
for x in (-L9+.10, L9-.10): bx(x-.10, x+.10, Y0, Y0+.20, 0, 1.08, 'pbl', .015); lathe(x, Y0+.10, 1.08, [(.0, 0), (.09, .0), (.06, .05), (.10, .12), (.105, .19), (.05, .29), (.02, .36), (0, .38)], 'dore', F_(16, 9))
# la tenture : elle passe sur la main courante, tombe en plis lourds, bordée de galon et de franges ; la croix brodée
Wt = 1.95; no_ = F_(91, 41); U = np.linspace(-1, 1, no_)
def ten(u, t): h = 1.045-1.90*max(0, t-.10) if t > .10 else 1.045; k = min(1, max(0, t-.10)*1.6); return (u*Wt*(1-.015*k), Y0-.03-(.02 if t > .05 else -.18)-.055*k*(1+sin(u*26+.8*sin(u*7)))*.5-.05*k*abs(u)**6, h-.05*k*cos(u*pi)*k)
nappe([[ten(u, t) for u in U] for t in (0, .05, .10, .16, .25, .40, .60, .80, .95)], 'vrouge', double=True, vers=(0, -1, 0))
def pose_(u, t, e=.012): p = ten(u, t); return (p[0], p[1]-e, p[2])
for t in (.18, .93): lisr([pose_(u, t) for u in U], .016, 'dore', 6, 1)
for u in (-.985, .985, -.93, .93): lisr([pose_(u, t) for t in np.linspace(.12, .95, 14)], .013 if abs(u) > .95 else .006, 'dore', 6, 1)
for k in range(F_(130, 60)): u = -1+2*k/(F_(130, 60)-1); p = ten(u, .95); lisr([(p[0], p[1]-.004, p[2]), (p[0]+.004*sin(k), p[1]-.012, p[2]-.055), (p[0]+.006*sin(k*1.7), p[1]-.006, p[2]-.115)], [.010, .012, .008], 'dore', 5, 2)
cz = lambda x, z: (x, min(ten(x/Wt+dx, .5)[1] for dx in (-.03, 0, .03))-.016, z)
for a in (((0, -.45), (0, .72)), ((-.36, .34), (.36, .34))): lisr([cz(a[0][0]+(a[1][0]-a[0][0])*t, a[0][1]+(a[1][1]-a[0][1])*t) for t in np.linspace(0, 1, 9)], .034, 'dore', 8, 2)
for x, z in ((0, .76), (0, -.49), (.40, .34), (-.40, .34)): [boule(*cz(x+.045*cos(a), z+.045*sin(a)), .034, 'dore', (1, .5, 1), 9, 6) for a in np.arange(4)*pi/2]
tube([cz(.17*cos(a), .34+.17*sin(a)) for a in np.linspace(0, 2*pi, 33)], .012, 'dore', 7)
# ——— la porte de chêne des bas-côtés : deux vantaux de planches, pentures de fer forgé à volutes, anneaux
G.objet('porte'); Wp, Hs, Ha = 1.13, 3.60, 5.0; Rp = (Wp**2+(Ha-Hs)**2)/(2*Wp); haut_ = lambda x: Hs+math.sqrt(max(0, Rp**2-(abs(x)+Rp-Wp)**2))
NP = 14; w = 2*Wp/NP
for i in range(NP): x0 = -Wp+i*w; x1 = x0+w; o = .034+.004*((i*5) % 3); nappe([[(x0+.006, -o+.012, z(x0+.006)), (x0+.014, -o, z(x0+.014)), (x1-.014, -o, z(x1-.014)), (x1-.006, -o+.012, z(x1-.006))] for z in [(lambda x, k=k: .01+(haut_(x)-.01)*k/8) for k in range(9)]], 'chene' if i % 3 else 'chene2', vers=(0, -1, 0), L=35)
pl([(-Wp, -.012, 0), (Wp, -.012, 0), (Wp, -.012, Hs), (-Wp, -.012, Hs)], 'fer'); bx(-.045, .045, -.075, -.03, .01, Ha-.04, 'chene2', .012); lisr([(0, -.078, .1), (0, -.078, Ha-.1)], .010, 'fer', 6, 2)
for q in S2:
    for zb in (.62, 1.95, 3.25):   # la penture : une branche, des volutes en paires, une fleur au bout
        y = -.052; lisr([(q*1.08, y, zb), (q*.6, y, zb), (q*.20, y, zb)], [.030, .024, .014], 'fer', 8, 6); [boule(q*(.13+.03*cos(a)), y, zb+.04*sin(a), .022, 'fer', (1, .5, 1), 8, 5) for a in np.arange(5)*2*pi/5]
        for x, r in ((.92, .20), (.66, .17), (.42, .13)):
            for v in S2: sp = [(q*(x-.02-r*(.55*a/4.2)*1.0-r*.42*(1-a/7)*sin(a)), y, zb+v*(r*1.15*(1-.10*a)*(1-cos(a))*.62)) for a in np.linspace(0, 5.2, F_(20, 10))]; lisr(sp, [.017]+[.013]*(len(sp)-2)+[.018], 'fer', 6, 1); boule(*sp[-1], .024, 'fer', (1, .5, 1), 8, 5)
        for x in np.linspace(.22, 1.02, F_(8, 5)): boule(q*x, y-.020, zb, .013, 'fer', nu=7, nv=4)
    tube([(q*.15+.055*sin(a), -.085-.012*cos(a), 1.30-.055*cos(a)) for a in np.linspace(0, 2*pi, 25)], .009, 'fer', 7); boule(q*.15, -.070, 1.36, .030, 'fer', nu=10, nv=7); tube([(q*.15+.055*cos(a), -.045, 1.36+.055*sin(a)) for a in np.linspace(0, 2*pi, 19)], .008, 'fer', 6)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/chorale.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.012).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/chorale{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

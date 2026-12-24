# Le Noël des Champs-Élysées et la grande roue ; la tour Eiffel, dentelle de fer (pièces : chalets garnis, nœuds, bac doré, roue, nacelle, tour)
#   NOM=chalets PIECES=chalet,etals python noel.py …/paris : les chalets seuls, pour le parvis de Notre-Dame
#   python noel.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c in dict(b0='#cf9658', b1='#bd8346', b2='#dca768', bf='#8a5a32', bs='#5e3c20', neige='#f4f7fb', neige2='#dfe8f2', vert='#1f4a2a', vert2='#2c6238', rouge='#a81420', rouge2='#7a0c16', or_='#e0ac3a', orf='#a97a20', fer='#22262a', acier='#c9ced4', acierf='#8e969e', cuivre='#b8683a', creme='#f2e6c8', verre='#cfe0dc', vin='#5a0c18', choco='#4a2814', pain='#a8642a', pain2='#c8853c', glace='#fbf4ec', marron='#3f2010', marronc='#6b3a1c', rose='#e26a96', bleu='#3a78c0', jaune='#e8c234', vert3='#4aa050', blanc='#f6f4ee', velours='#a01020', velours2='#7c0a18', terre='#2c2016', ampoule='#ffe2a0', eiffel='#7d6a55', eiffelf='#5d4d3c', papier='#d8c8a0').items(): mat(n, c)
mat('blancroue', '#eceff2'); B = lambda x0, x1, y0, y1, z0, z1, m, b=.008: bx(x0, x1, y0, y1, z0, z1, m, b if not LOIN else 0, L=9)
W, D, H, HR, E, CM = 3.0, 2.3, 2.25, 3.15, .09, 1.05; Z0 = .16
def planches(x0, x1, y, z0, z1, sens='y', n=None, ep=.05, r=0):   # le mur de madriers : chaque planche est vraie
    n = n or max(1, round((z1-z0)/.17)); h = (z1-z0)/n
    if LOIN: (B(x0, x1, y-ep/2, y+ep/2, z0, z1, 'b0') if sens == 'y' else B(y-ep/2, y+ep/2, x0, x1, z0, z1, 'b0')); return
    for i in range(n): a, b = z0+i*h+.004, z0+(i+1)*h-.004; m = ('b0', 'b1', 'b2', 'b0', 'b1')[(i*3+r) % 5]; B(x0, x1, y-ep/2, y+ep/2, a, b, m, .012) if sens == 'y' else B(y-ep/2, y+ep/2, x0, x1, a, b, m, .012)
def noeud(x, y, z, s, m='rouge'):   # un nœud de velours : deux coques, deux pans, le cœur
    for q in S2: lisr([(x, y, z), (x+q*s*.45, y-s*.10, z+s*.34), (x+q*s*.92, y-s*.06, z+s*.24), (x+q*s*.88, y-s*.04, z-s*.10), (x+q*s*.40, y-s*.10, z-s*.10), (x, y, z)], [s*.10, s*.20, s*.24, s*.22, s*.15, s*.08], m, F3(8, 6, 4), F3(5, 3, 1)); lisr([(x, y, z), (x+q*s*.22, y-s*.12, z-s*.50), (x+q*s*.34, y-s*.04, z-s*.95), (x+q*s*.50, y-s*.10, z-s*1.35)], [s*.09, s*.15, s*.18, s*.21], m+'2' if m == 'rouge' else m, F3(6, 5, 3), F3(4, 2, 1))
    boule(x, y-s*.10, z, s*.19, m, (1, .8, 1), F3(8, 6, 4), F3(6, 4, 3))
def guirlande(P, r, n, boules=1):   # la guirlande de sapin : des aiguilles en bouquets autour d'un cordon
    C = np.array(courbe(P, 12)); lisr(P, r*.55, 'vert', F3(6, 5, 4), F3(6, 4, 2))
    if LOIN: return
    R = np.random.default_rng(len(C)+n)
    for i in range(F_(n, n//2)):
        p = C[min(len(C)-1, int(i/F_(n, n//2)*len(C)))]
        for k in range(F_(4, 3)): a = R.uniform(0, 2*pi); e = p+np.array([R.uniform(-1, 1)*r, -abs(math.cos(a))*r*1.3, math.sin(a)*r*1.4]); tube([tuple(p), tuple(e)], r*.16, 'vert2' if k % 2 else 'vert', 3, L=9)
        if boules and i % 9 == 4: boule(p[0], p[1]-r*1.1, p[2]-r*.4, r*.52, 'or_' if i % 2 else 'rouge', nu=F_(8, 6), nv=F_(6, 4))
def chalet():
    G.objet(N('m_chalet')); w, d = W/2, D/2; h = Z0+H; hr = Z0+HR
    [B(-w-.05+i*(W+.1)/12, -w-.05+(i+1)*(W+.1)/12-.008, -d-.05, d+.05, .06, Z0, 'b1' if i % 2 else 'b0') for i in range(12)] if not LOIN else B(-w, w, -d, d, 0, Z0, 'b1'); [B(x-.09, x+.09, -d, d, 0, .07, 'bs') for x in (-1.2, 0, 1.2)]
    LOIN or (B(-w+.02, w-.02, d-.050, d-.040, Z0, h, 'bs', 0), [B(s*(w-.045)-.005, s*(w-.045)+.005, -d+.05, d-.05, Z0, h, 'bs', 0) for s in S2], [G.add([(-w+.03, y+(.012 if y < 0 else -.045), h), (w-.03, y+(.012 if y < 0 else -.045), h), (0, y+(.012 if y < 0 else -.045), hr-.02)], [np.array([[0, 1, 2], [0, 2, 1]])], 'bs', L=9) for y in (-d+.05, d-.05)]); planches(-w, w, d-E/2, Z0, h); [planches(-d, d, s*(w-E/2), Z0, h, 'x', r=s+2) for s in S2]; planches(-w+.08, w-.08, -d+E/2, Z0, CM, r=3); 
    for y in (-d+.05, d-.05):   # les pignons, planche à planche
        n = 6 if not LOIN else 1
        for i in range(n): a, b = i/n, (i+1)/n; G.add([(-w*(1-a), y-.03, h+(hr-h)*a), (w*(1-a), y-.03, h+(hr-h)*a), (w*(1-b), y-.03, h+(hr-h)*b-.006), (-w*(1-b), y-.03, h+(hr-h)*b-.006)], [np.arange(4)[None]], ('b0', 'b2', 'b1')[i % 3], L=9)
    [(B(s*(w-.08)-.08, s*(w-.08)+.08, -d-.01, -d+.16, Z0, h, 'bf', .015), B(s*(w-.05)-.07, s*(w-.05)+.07, d-.14, d+.02, Z0, h, 'bf', .015)) for s in S2]; B(-w, w, -d-.01, -d+.16, h-.24, h, 'bf', .015); B(-w-.06, w+.06, -d-.42, -d+.14, CM, CM+.07, 'bf', .02); [lisr([(x, -d+.02, .62), (x, -d-.20, .74), (x, -d-.34, CM)], .035, 'bs', F3(6, 5, 3), F3(4, 3, 1)) for x in (-1.25, 0, 1.25)]
    # le volet relevé, ses jambes de force
    a = .42; c, s_ = math.cos(a), math.sin(a); n = 6 if not LOIN else 1; [nappe([[(x, -d-u*c+(-.02*s_ if k else 0), h+.05-u*s_+(.045 if k else 0)) for x in (-w+.05, w-.05)] for u in (i/n*1.02, (i+1)/n*1.02-.008)], ('b0', 'b2', 'b1')[i % 3], vers=(0, -.4, 1 if k else -1), L=9) for i in range(n) for k in (0, 1)]; [tube([(q*(w-.2), -d-.02, 1.75), (q*(w-.2), -d-.90, h-.36)], .022, 'fer', F3(6, 4, 3), L=9) for q in S2]
    # le toit : les bardeaux, puis la neige épaisse qui déborde et ses glaçons
    y0, y1 = -d-.52, d+.32; p = math.atan2(HR-H, w); lp = math.hypot(w, HR-H)+.45
    for q in S2:
        P = lambda u, e: (q*(u*math.cos(p)-(-e)*math.sin(p)), hr+.03-u*math.sin(p)+e*math.cos(p)); nappe([[(P(u, 0)[0], y, P(u, 0)[1]) for y in (y0, y1)] for u in (0, lp)], 'bf', vers=(-q*.2, 0, -1), L=9)
        if not LOIN:
            for i in range(7): u0, u1 = lp*i/7, lp*(i+1)/7+.05; nappe([[(P(u, e)[0], y, P(u, e)[1]) for y in np.linspace(y0-.02, y1+.02, 2)] for u, e in ((u0, .03), (u1, .055), (u1, .02))], 'bs' if i % 2 else 'bf', vers=(q*.4, 0, 1), L=9)
        ny, nu = F3(17, 10, 4), F3(7, 5, 3); X = np.linspace(y0-.05, y1+.05, ny); U = list(np.linspace(-.02, lp+.04, nu)); ep = lambda u, y: .19+.05*math.sin(y*3.1+q)+.03*math.sin(y*7+u*5); bos = lambda u, y, k: (P(u, ep(u, y)*k))
        nappe([[(bos(u, y, 1)[0], y, bos(u, y, 1)[1]) for y in X] for u in U]+[[(P(lp+.10, .10)[0], y, P(lp+.10, .10)[1]-.04*math.sin(y*5)) for y in X], [(P(lp+.06, .0)[0], y, P(lp+.06, .0)[1]-.07-.05*math.sin(y*5)) for y in X], [(P(lp-.05, .06)[0], y, P(lp-.05, .06)[1]) for y in X]], 'neige', vers=(q*.35, 0, 1), L=9)
        for y, v in ((X[0], -1), (X[-1], 1)): nappe([[(P(u, ep(u, y) if e is None else e)[0], y+v*(.06 if e == .08 else 0), P(u, ep(u, y) if e is None else e)[1]) for u in U] for e in (.0, .08, None)], 'neige2', vers=(0, v, 0), L=9)
        LOIN or [lathe(P(lp+.06, 0)[0], y, P(lp+.06, 0)[1]-.05-l, [(0, 0), (.010, l*.4), (.024, l)], 'neige2', F_(6, 4), L=9) for y, l in ((y0+.12+i*.21, .10+.16*abs(math.sin(i*2.7))) for i in range(F_(14, 7)))]
    lisr([(0, y0-.06, hr+.17), (0, 0, hr+.21), (0, y1+.05, hr+.17)], .13, 'neige', F3(9, 6, 4), F3(5, 3, 1))
    # dedans : le plan de travail, les étagères ; dehors : la guirlande et ses nœuds, le feston, les étoiles découpées
    B(-w+.12, w-.12, d-.62, d-.12, Z0, 1.05, 'b1'); [B(-w+.18, w-.18, d-.36, d-.10, z, z+.035, 'bf') for z in (1.42, 1.84)]; LOIN or [lisr([(x, d-.12, z-.16), (x, d-.20, z-.10), (x, d-.33, z)], .012, 'fer', 4, 3) for x in (-1.1, 0, 1.1) for z in (1.42, 1.84)]
    guirlande([(-w-.36, y0-.02, h-.12), (-w*.5, y0-.03, h+.42), (0, y0-.03, hr-.06), (w*.5, y0-.03, h+.42), (w+.36, y0-.02, h-.12)], .12, 46); [noeud(x, y0-.12, z, .24) for x, z in ((-w-.10, h+.12), (0, hr-.02), (w+.10, h+.12))]
    guirlande([(-w+.1, -d-.05, h-.06), (-w*.5, -d-.08, h-.30), (0, -d-.08, h-.08), (w*.5, -d-.08, h-.30), (w-.1, -d-.05, h-.06)], .07, 30); LOIN or [noeud(x, -d-.12, h-.08, .13) for x in (-w+.1, 0, w-.1)]
    if not LOIN:   # le bas du comptoir : le sapin découpé, le cœur et les étoiles chantournés
        for x, k in ((-1.0, 0), (0, 1), (1.0, 0)): m = 'vert' if k else 'rouge'; [G.add([(x+q[0]*.17, -d-.012, .60+q[1]*.17) for q in T_], [np.arange(len(T_))[None]], m, L=9) for T_ in ([[(-1, -.7), (1, -.7), (0, .35)], [(-.8, -.05), (.8, -.05), (0, .85)], [(-.55, .5), (.55, .5), (0, 1.35)]] if k else [[(math.sin(t)*(1 if i % 2 == 0 else .45), math.cos(t)*(1 if i % 2 == 0 else .45)) for i, t in enumerate(-np.arange(10)*pi/5)]])]
    G.objet(N('lum_noel')); C = np.array(courbe([(-w-.36, y0-.14, h-.20), (-w*.5, y0-.15, h+.34), (0, y0-.15, hr-.14), (w*.5, y0-.15, h+.34), (w+.36, y0-.14, h-.20)], 12)); k = F3(26, 18, 10); [boule(*C[int(i/(k-1)*(len(C)-1))], .026, 'ampoule', nu=F3(6, 5, 4), nv=F3(4, 4, 3)) for i in range(k)]; [boule(x, -.3, 1.98, .055, 'ampoule', nu=F3(8, 6, 4), nv=F3(6, 4, 3)) for x in (-.9, 0, .9)]; [boule(x, -d-.2, h-.12-.18*abs(math.sin(x*2.2)), .022, 'ampoule', nu=5, nv=3) for x in np.linspace(-w+.2, w-.2, F3(15, 9, 5))]
def bouteille(x, y, z, m, h=.30): lathe(x, y, z, [(.040, 0), (.042, .01), (.042, h*.58), (.016, h*.76), (.015, h*.96), (.019, h*.97), (.019, h)], m, F3(9, 6, 4), L=9); LOIN or lathe(x, y, z+h*.2, [(.0435, 0), (.0435, h*.26)], 'papier', F_(9, 6), L=9)
def bocal(x, y, z, m, r=.075, h=.20): lathe(x, y, z, [(r*.9, 0), (r, h*.1), (r, h*.75), (r*.7, h*.88), (r*.78, h*.90), (r*.78, h*1.04), (0, h*1.08)], m, F3(10, 7, 4), L=9); LOIN or lathe(x, y, z+h*.88, [(r*.82, 0), (r*.82, h*.16), (0, h*.24)], 'or_', F_(10, 7), L=9)
def tasse(x, y, z, m, p): lathe(x, y, z, [(.034, 0), (.044, .03), (.046, .10), (.038, .10), (.036, .088), (0, .088)], m, F3(10, 7, 4), L=9); LOIN or (lisr([(x+.044, y, z+.08), (x+.078, y, z+.07), (x+.07, y, z+.03), (x+.042, y, z+.025)], .007, m, 4, 3), boule(x, y, z+.088, .034, p, (1, 1, .16), 8, 4))
def panier(x, y, z, r=.19): lathe(x, y, z, [(r*.72, 0), (r*.95, .06), (r, .13), (r*1.08, .14), (r*1.04, .16), (r*.9, .13), (r*.7, .03), (0, .03)], 'pain2', F3(18, 12, 6), L=9); LOIN or [tube([((r*1.02)*math.cos(a)+x, (r*1.02)*math.sin(a)+y, z+.045*k+.02) for a in np.linspace(0, 2*pi, 13)], .008, 'marronc', 3, L=9) for k in (0, 1, 2)]
R_ = np.random.default_rng(5); ET = [1.455, 1.875]; YE = D/2-.23; YC = -D/2-.12; ZC = CM+.07
def etals():
    rg = np.linspace(-1.15, 1.15, F3(13, 9, 6))
    def marmite(x, m): lathe(x, YC+.14, ZC, [(.20, 0), (.235, .04), (.245, .30), (.265, .31), (.265, .335), (.235, .335), (.23, .27), (0, .27)], 'cuivre', F3(22, 14, 7), L=9); boule(x, YC+.14, ZC+.27, .23, m, (1, 1, .05), F3(16, 10, 6), 4); LOIN or [lisr([(x+q*.25, YC+.14, ZC+.26), (x+q*.33, YC+.14, ZC+.24), (x+q*.25, YC+.14, ZC+.17)], .012, 'fer', 5, 3) for q in S2]; LOIN or (lisr([(x+.05, YC+.10, ZC+.27), (x+.12, YC+.05, ZC+.50), (x+.16, YC-.02, ZC+.55)], .010, 'acier', 5, 3))
    G.objet(N('m_et_vin')); [bouteille(x, YE, z, 'vin' if (i+j) % 3 else 'vert') for j, z in enumerate(ET) for i, x in enumerate(rg)]; marmite(-1.0, 'vin'); [tasse(-.42+.13*i, YC-.05+.14*j, ZC, ('rouge', 'creme', 'vert2')[(i+j) % 3], 'vin') for i in range(F3(6, 4, 3)) for j in (0, 1)]; panier(.95, YC+.05, ZC); LOIN or [boule(.95+.09*math.cos(a), YC+.05+.09*math.sin(a), ZC+.13, .058, 'jaune' if a < 3 else 'pain2', nu=F_(10, 6), nv=F_(7, 4)) for a in np.arange(6)*pi/3]
    G.objet(N('m_et_choco')); [bocal(x, YE, z, ('choco', 'marronc', 'creme')[(i+j) % 3]) for j, z in enumerate(ET) for i, x in enumerate(rg)]; marmite(-1.0, 'choco')
    for i in range(F3(6, 4, 3)):
        for j in (0, 1): tasse(-.42+.15*i, YC-.05+.15*j, ZC, ('creme', 'rouge')[(i+j) % 2], 'choco'); LOIN or [boule(-.42+.15*i, YC-.05+.15*j, ZC+.10+.022*k, .034-.009*k, 'glace', (1, 1, .8), 7, 5) for k in range(3)]
    panier(.95, YC+.05, ZC); LOIN or [lisr([(.95+.08*math.cos(a)-.05, YC+.05+.07*math.sin(a), ZC+.12), (.95+.08*math.cos(a), YC+.02+.07*math.sin(a), ZC+.16), (.95+.08*math.cos(a)+.05, YC+.05+.07*math.sin(a), ZC+.12)], [.012, .032, .012], 'pain2', 6, 3) for a in np.arange(6)*pi/3]
    G.objet(N('m_et_crepe')); [bocal(x, YE, z, ('choco', 'rouge2', 'jaune', 'creme')[(i+j) % 4], .06, .17) for j, z in enumerate(ET) for i, x in enumerate(rg)]
    for x in (-.85, -.25): lathe(x, YC+.12, ZC, [(.20, 0), (.22, .03), (.22, .08), (.235, .085), (.235, .11), (0, .11)], 'fer', F3(24, 14, 7), L=9); lathe(x, YC+.12, ZC+.112, [(.205, 0), (.205, .006), (.12, .010), (0, .008)], 'pain2', F3(20, 12, 6), L=9); LOIN or tube([(x-.05, YC-.02, ZC+.13), (x+.10, YC-.18, ZC+.16)], .009, 'bf', 5, L=9)
    lathe(.35, YC+.05, ZC, [(.20, 0), (.21, .01)], 'creme', F3(20, 12, 6), L=9); LOIN or [lathe(.35+.006*(i % 3), YC+.05, ZC+.012+.009*i, [(.16, 0), (.165, .004), (0, .008)], 'pain2' if i % 2 else 'pain', F_(16, 10), L=9) for i in range(9)]; [B(.72+.17*(i % 3), .86+.17*(i % 3), YC-.10+.17*(i//3), YC+.04+.17*(i//3), ZC, ZC+.035, 'pain', .01) for i in range(6)]
    G.objet(N('m_et_epice')); 
    def coeur(x, y, z, s, m='pain'): pts = [(x+s*.0625*16*math.sin(t)**3, y, z+s*.0625*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))) for t in np.linspace(0, 2*pi, F3(17, 11, 8))[:-1]]; G.add(pts, [np.arange(len(pts))[None]], m, L=9); LOIN or tube([(q[0]*.84+x*.16, y-.006, q[2]*.84+z*.16) for q in pts+pts[:1]], .006, 'glace', 3, L=9)
    [(coeur(x, YE-.06, z+.10, .085) if (i+j) % 2 else B(x-.07, x+.07, YE-.05, YE+.05, z, z+.11+.03*(i % 2), 'pain', .015)) for j, z in enumerate(ET) for i, x in enumerate(rg)]
    [B(-1.1+.30*i, -.86+.30*i, YC-.12, YC+.02, ZC, ZC+.10, ('pain', 'pain2')[i % 2], .015) for i in range(4)]; LOIN or [coeur(-1.15+.21*i, -D/2-.14, 1.84-.05*(i % 2), .10) for i in range(12)]; LOIN or [tube([(-1.15+.21*i, -D/2-.14, 1.90), (-1.15+.21*i, -D/2-.10, 2.12)], .004, 'rouge', 3, L=9) for i in range(12)]
    if not LOIN:   # la petite maison de pain d'épices, son toit de glace
        B(.30, .66, YC-.10, YC+.20, ZC, ZC+.20, 'pain', .01); [nappe([[(.48+q*.24*t, y, ZC+.40-.21*t+e) for y in (YC-.15, YC+.25)] for t, e in ((0, .02), (1, .02), (1, -.01))], 'glace', vers=(q, 0, 1), L=9) for q in S2]; G.add([(.30, YC-.102, ZC+.20), (.66, YC-.102, ZC+.20), (.48, YC-.102, ZC+.38)], [np.array([[0, 1, 2]])], 'pain', L=9); B(.44, .52, YC-.112, YC-.10, ZC, ZC+.13, 'choco', .004); [boule(.48+q*.22, YC-.16, ZC+.21, .018, ('rouge', 'vert3')[q > 0], nu=6, nv=4) for q in S2]; [boule(.48+.045*i-.11, YC-.16, ZC+.40-abs(i-2.5)*.036, .014, ('rouge', 'jaune', 'vert3')[i % 3], nu=6, nv=4) for i in range(6)]
    panier(1.05, YC+.05, ZC); LOIN or [boule(1.05+.09*math.cos(a), YC+.05+.09*math.sin(a), ZC+.13, .045, 'pain2', (1, 1, .6), 8, 5) for a in np.arange(6)*pi/3]
    G.objet(N('m_et_marron')); [bocal(x, YE, z, ('marronc', 'marron')[(i+j) % 2], .07, .16) if (i+j) % 3 else B(x-.08, x+.08, YE-.06, YE+.06, z, z+.13, 'papier', .01) for j, z in enumerate(ET) for i, x in enumerate(rg)]
    lathe(-.95, YC+.16, ZC, [(.24, 0), (.27, .05), (.27, .16), (.30, .17), (.30, .20), (.26, .20), (.25, .14), (0, .14)], 'fer', F3(20, 12, 7), L=9); k = F3(34, 18, 7); [boule(-.95+.22*math.sqrt(i/k)*math.cos(i*2.4), YC+.16+.22*math.sqrt(i/k)*math.sin(i*2.4), ZC+.16+.02*math.sin(i), .034, 'marron' if i % 3 else 'marronc', (1, .9, .8), F3(7, 5, 4), F3(5, 4, 3)) for i in range(k)]
    for i in range(F3(7, 5, 3)):   # les cornets de papier
        x = -.35+.17*i; lathe(x, YC, ZC, [(.012, 0), (.062, .16), (.058, .16), (0, .13)], 'papier', F3(9, 6, 4), L=9); LOIN or [boule(x+.028*math.cos(a), YC+.028*math.sin(a), ZC+.165, .026, 'marron', nu=6, nv=4) for a in (0, 2.1, 4.2)]
    panier(1.05, YC+.05, ZC); LOIN or [boule(1.05+.10*math.sqrt(i/14)*math.cos(i*2.4)*1.3, YC+.05+.13*math.sqrt(i/14)*math.sin(i*2.4), ZC+.13, .034, 'marronc', nu=6, nv=4) for i in range(14)]
    G.objet(N('m_et_bonbon')); [bocal(x, YE, z, ('rose', 'bleu', 'jaune', 'vert3', 'blanc', 'rouge')[(i+2*j) % 6]) for j, z in enumerate(ET) for i, x in enumerate(rg)]
    for q in range(4): panier(-1.1+.50*q, YC+.05, ZC); LOIN or [boule(-1.1+.50*q+.15*math.sqrt(i/16)*math.cos(i*2.4), YC+.05+.15*math.sqrt(i/16)*math.sin(i*2.4), ZC+.125+.012*(i % 3), .032, ('rose', 'bleu', 'jaune', 'vert3', 'rouge', 'blanc')[(i+q) % 6 if q % 2 else (q*2+i % 2) % 6], (1, 1, .85), 6, 4) for i in range(F_(16, 9))]
    for i in range(F3(9, 5, 0)):   # les sucres d'orge et les pommes d'amour
        x = .78+.07*i; lisr([(x, YC+.12, ZC), (x, YC+.12, ZC+.26), (x+.03, YC+.12, ZC+.32), (x+.07, YC+.12, ZC+.29)], .012, 'rouge' if i % 2 else 'blanc', 5, 3); i < 5 and (tube([(.80+.13*i, YC-.10, ZC), (.80+.13*i, YC-.10, ZC+.17)], .006, 'papier', 4, L=9), boule(.80+.13*i, YC-.10, ZC+.20, .046, 'rouge', nu=9, nv=6))
def deco():
    G.objet(N('m_noeud')); noeud(0, -.08, 0, .95); lisr([(-.1, -.06, .05), (-.75, -.05, .22), (-1.5, -.05, .10)], .05, 'or_', F3(6, 5, 3), 3); lisr([(.1, -.06, .05), (.75, -.05, .22), (1.5, -.05, .10)], .05, 'or_', F3(6, 5, 3), 3); guirlande([(-1.55, -.04, .12), (-.8, -.05, .26), (0, -.04, .05), (.8, -.05, .26), (1.55, -.04, .12)], .11, 34)
    G.objet(N('m_bac')); r = 3.2; n = F3(48, 30, 14); lathe(0, 0, 0, [(r-.05, 0), (r, .06), (r, .20), (r-.14, .26), (r-.18, 1.05), (r-.02, 1.14), (r+.06, 1.22), (r+.06, 1.36), (r-.06, 1.42), (r-.30, 1.42), (r-.34, 1.28)], 'or_', n, L=9); lathe(0, 0, 1.28, [(r-.32, 0), (0, .10)], 'terre', n, L=9)
    for i in range(F3(16, 16, 8)):
        with G.at(0, 0, 0, rz=i*2*pi/F3(16, 16, 8)): LOIN or (lisr([(-.52, -r+.10, .92), (-.26, -r+.02, .66), (0, -r-.01, .58), (.26, -r+.02, .66), (.52, -r+.10, .92)], [.03, .07, .10, .07, .03], 'orf', 6, 4), boule(-.6, -r+.12, .95, .09, 'rouge', nu=8, nv=6), feuille((0, -r+.02, .56), (0, -.2, -1), .2, .1, 'orf') if False else None)
    G.objet(N('m_panneau')); [(B(s*4.6-.13, s*4.6+.13, -.13, .13, 0, 5.3, 'bf', .03), lathe(s*4.6, 0, 5.3, [(.20, 0), (.20, .06), (.08, .12), (.16, .28), (.14, .40), (0, .50)], 'or_', F3(14, 9, 5), L=9), noeud(s*4.6, -.18, 4.0, .36), guirlande([(s*4.6-.1, -.16, .3), (s*4.6+.12, -.16, 1.4), (s*4.6-.12, -.16, 2.5), (s*4.6+.1, -.16, 3.6)], .10, 40)) for s in S2]; planches(-4.3, 4.3, 0, 3.2, 5.4, n=9, ep=.09); [(B(-4.45, 4.45, y-.03, y+.03, z, z+.12, 'bs', .02)) for y in (-.06, .06) for z in (3.14, 5.36)]; guirlande([(-4.5, -.1, 5.4), (-2.2, -.12, 5.62), (0, -.1, 5.75), (2.2, -.12, 5.62), (4.5, -.1, 5.4)], .16, 90); lisr([(-4.5, 0, 5.52), (0, 0, 5.80), (4.5, 0, 5.52)], .12, 'neige', F3(8, 6, 4), F3(6, 4, 2))
    G.objet(N('m_pot')); h = .52; [B(-.30+i*.10, -.205+i*.10, y-.012, y+.012, .08, h, 'vert' if i % 2 else 'vert2') for i in range(6) for y in (-.31, .31)] if not LOIN else B(-.3, .3, -.3, .3, .05, h, 'vert'); LOIN or [B(x-.012, x+.012, -.30+i*.10, -.205+i*.10, .08, h, 'vert' if i % 2 else 'vert2') for i in range(6) for x in (-.31, .31)]; B(-.29, .29, -.29, .29, h-.06, h-.03, 'terre', 0); [(B(sx*.31-.045, sx*.31+.045, sy*.31-.045, sy*.31+.045, 0, h+.06, 'vert', .012), boule(sx*.31, sy*.31, h+.11, .058, 'or_', nu=F3(10, 7, 5), nv=F3(7, 5, 3))) for sx in S2 for sy in S2]
def etoile(): 
    G.objet(N('lum_etoile')); P = [(math.sin(i*pi/5)*(.80 if i % 2 == 0 else .32), math.cos(i*pi/5)*(.80 if i % 2 == 0 else .32)) for i in range(10)]
    for i in range(10): a, b = P[i], P[(i+1) % 10]; [G.add([(0, s*.20, 0), (a[0], 0, a[1]), (b[0], 0, b[1])], [np.array([[0, 1, 2] if s < 0 else [0, 2, 1]])], 'ampoule', L=9) for s in S2]
# ------------------------------------------------------------------ la grande roue (rayon 32, l'axe selon y, le centre à l'origine)
def poutre(a, b, r, m, n=4): tube([tuple(a), tuple(b)], r, m, n, L=9)
def treillis(P, Q, r, m, n=3):   # deux membrures et leurs diagonales
    for i in range(len(P)-1): (poutre(P[i], Q[i+1], r, m, n) if i % 2 else poutre(Q[i], P[i+1], r, m, n))
def roue():
    G.objet(N('roue')); R, m = 32., 'blancroue'; NS = 48; an = np.arange(NS+1)*2*pi/NS; C = lambda r, y, a: (r*math.cos(a), y, r*math.sin(a)); s3 = F3(6, 4, 3)
    for y in (-1.2, 1.2): tube([C(R, y, a) for a in an], .15, m, s3, L=9); tube([C(R-1.5, y, a) for a in an], .11, m, s3, L=9); tube([C(R*.55, y, a) for a in an], .10, m, s3, L=9); LOIN or treillis([C(R, y, a) for a in an], [C(R-1.5, y, a) for a in an], .05, m)
    for i in range(NS):
        a = an[i]; i % (1 if not LOIN else 4) == 0 and (poutre(C(R, -1.2, a), C(R, 1.2, a), .07, m, 4), poutre(C(R-1.5, -1.2, a), C(R-1.5, 1.2, a), .05, m, 3)); LOIN or poutre(C(R, -1.2 if i % 2 else 1.2, a), C(R, 1.2 if i % 2 else -1.2, an[i+1]), .045, m, 3)
    for i in range(24):
        a = i*pi/12+pi/24*0
        for y in S2:
            p0, p1 = np.array(C(1.0, y*1.9, a)), np.array(C(R-1.5, y*1.2, a)); poutre(p0, p1, .075, m, F3(5, 4, 3))
            if not LOIN: t = np.array([-math.sin(a), 0, math.cos(a)]); [poutre(p0+t*q*.9*0+(p1-p0)*.0, p1+t*q*2.0, .026, 'acierf', 3) for q in S2]
        LOIN or [poutre(C(R*f, -1.45, a), C(R*f, 1.45, a), .045, m, 3) for f in (.3, .55, .78)]
        lathe_ = [boule(*C(R, y*1.36, a), .22, 'or_', nu=F3(8, 6, 4), nv=F3(6, 4, 3)) for y in S2]
    with G.at(0, 0, 0, rx=pi/2) if False else G.at(0, 0, 0): [tube([(0, -2.3, 0), (0, 2.3, 0)], .62, 'acierf', F3(18, 12, 7), L=9)]; [boule(0, y*2.2, 0, 1.25, m, (1, .28, 1), F3(24, 14, 8), F3(12, 8, 4)) for y in S2]; LOIN or [[boule(1.0*math.cos(a), y*2.44, 1.0*math.sin(a), .10, 'or_', nu=6, nv=4) for a in np.arange(12)*pi/6] for y in S2]
    G.objet(N('pieds')); HY = 37.   # les pieds en treillis, les haubans, la plate-forme, l'escalier, les barrières, la caisse
    for sy in S2:
        for sx in S2:
            a, b = np.array([sx*14., sy*5.72, .3]), np.array([sx*.5, sy*2.7, HY]); d = (b-a)/np.linalg.norm(b-a); u = np.cross(d, [0, 1, 0]); u /= np.linalg.norm(u); v = np.cross(d, u); Q = [np.array(q) for q in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; k = F3(18, 12, 2); T = np.linspace(0, 1, k+1); f = lambda q, t: a+(b-a)*t+(u*q[0]+v*q[1])*(.62-.28*t)
            [tube([tuple(f(q, t)) for t in (0, 1)], .13 if not LOIN else .2, m, F3(6, 4, 3), L=9) for q in Q]; LOIN or [treillis([f(Q[i], t) for t in T], [f(Q[(i+1) % 4], t) for t in T], .05, m) for i in range(4)]; B(a[0]-1.1, a[0]+1.1, a[1]-1.1, a[1]+1.1, 0, .75, 'acierf', .05)
        [poutre((-14*(1-t)-.5*t, sy*(5.72*(1-t)+2.7*t), .3+(HY-.3)*t), (14*(1-t)+.5*t, sy*(5.72*(1-t)+2.7*t), .3+(HY-.3)*t), .12, m, 4) for t in (.33, .62)]
    B(-15.5, 15.5, -4.6, 4.6, 0, .42, 'velours2', .04); [B(-15.6, 15.6, y-.10, y+.10, .30, .50, 'or_', .02) for y in (-4.6, 4.6)]; [B(-3.5+.0, 3.5, -4.6-.34*(i+1), -4.6-.34*i, 0, .42-.14*(i+1), 'velours', .02) for i in range(2)]
    for x0, x1 in ((-15.2, -3.7), (3.7, 15.2)):
        for y in (-4.5, 4.5):
            n = F3(24, 16, 5); X = np.linspace(x0, x1, n+1); [tube([(x0, y, z), (x1, y, z)], .035, m, F3(6, 4, 3), L=9) for z in (.62, 1.42)]; [tube([(x, y, .42), (x, y, 1.45)], .022, m, F3(5, 4, 3), L=9) for x in X]; LOIN or [(volute(x+(x1-x0)/n*.5, y, 1.02, .16, 1 if i % 2 else -1, 'or_', .05, 'xz')) for i, x in enumerate(X[:-1])]
def garde(P, h=1.0, n=1.1):   # une rambarde dorée : la main courante, les balustres, une volute entre chaque
    P = [np.array(p, float) for p in P]
    for a, b in zip(P, P[1:]):
        l = np.linalg.norm((b-a)[:2]); k = max(1, round(l/(n if not LOIN else 2.2))); [tube([tuple(a+[0, 0, z]), tuple(b+[0, 0, z])], r, 'or_', F3(8, 6, 4), L=9) for z, r in ((h, .045), (.14, .022))]
        for i in range(k+1): q = a+(b-a)*i/k; lathe(*q, [(.06, 0), (.06, .05), (.03, .10), (.045, h*.45), (.028, h*.60), (.028, h*.95), (.05, h)], 'or_', F3(9, 6, 4), L=9); LOIN or boule(q[0], q[1], q[2]+h+.07, .06, 'or_', nu=F_(9, 6), nv=F_(6, 4))
        if not LOIN:
            v = (b-a)/k; an = math.atan2(v[1], v[0])
            for i in range(k):
                q = a+v*(i+.5)
                with G.at(*q, rz=an): [volute(s*.17, 0, .55, .16, s, 'or_', .05, 'xz') for s in S2]; boule(0, 0, .40, .045, 'rouge', nu=7, nv=5)
def quai():   # le quai d'embarquement et son escalier ; le portique ; la caisse aux tickets
    G.objet(N('quai')); YQ = 1.5; B(-4.5, 4.5, -6, -1.1, 0, YQ-.05, 'velours2', .03); n = F3(24, 16, 1); [B(-4.6+i*9.2/n, -4.6+(i+1)*9.2/n-.012, -6.05, -1.05, YQ-.05, YQ+.06, ('b0', 'b1', 'b2')[i % 3], .008) for i in range(n)]; B(-4.62, 4.62, -6.10, -6.0, YQ-.16, YQ+.07, 'or_', .02)
    LOIN or [profil([(x-.62, .22), (x+.62, .22), (x+.62, 1.25), (x-.62, 1.25)], [(0, 6.0), (0, 6.03), (.05, 6.05), (.10, 6.0)], 'or_', L=9) for x in (-3.7, -2.3, 2.3, 3.7)]
    for i in range(8): h = YQ*(8-i)/8; B(-1.5, 1.5, -6-.5*(i+1), -6-.5*i, 0, h-.05, 'velours', 0); B(-1.55, 1.55, -6-.5*(i+1)-.03, -6-.5*i, h-.05, h, 'b2', .012); LOIN or B(-.9, .9, -6-.5*(i+1)-.035, -6-.5*i+.0, h, h+.008, 'velours', .003)
    for s in S2: garde([(s*4.45, -1.2, YQ+.06), (s*4.45, -5.95, YQ+.06), (s*1.6, -5.95, YQ+.06), (s*1.6, -10, .02)])
    for s in S2: lathe(s*1.62, -6.0, YQ, [(.20, 0), (.20, .12), (.13, .20), (.11, .3), (.10, 2.6), (.16, 2.7), (.13, 2.8), (.20, 3.0), (.20, 3.1)], 'or_', F3(16, 10, 6), L=9); LOIN or [lisr([(s*1.62+.125*math.cos(a+t*9), -6+.125*math.sin(a+t*9), YQ+.3+2.3*t) for t in np.linspace(0, 1, 12)], .025, 'velours', 5, 2) for a in (0, pi)]; boule(s*1.62, -6, YQ+4.18, .17, 'or_', nu=F3(12, 8, 5), nv=F3(9, 6, 4))
    B(-1.95, 1.95, -6.08, -5.92, YQ+3.05, YQ+4.0, 'velours2', .03); lisr([(-2.0, -6, YQ+4.0), (-1.2, -6, YQ+4.12), (0, -6, YQ+4.75), (1.2, -6, YQ+4.12), (2.0, -6, YQ+4.0)], .07, 'or_', F3(8, 6, 4), F3(6, 4, 3)); [tube([(-1.98, -6, z), (1.98, -6, z)], .055, 'or_', F3(8, 6, 4), L=9) for z in (YQ+3.05, YQ+4.0)]; LOIN or [(volute(s*.55, -6, YQ+4.25, .22, s, 'or_', .06, 'xz'), volute(s*1.2, -6, YQ+4.12, .13, -s, 'or_', .05, 'xz')) for s in S2]; boule(0, -6, YQ+4.95, .16, 'ampoule', nu=F3(10, 7, 4), nv=F3(7, 5, 3))
    LOIN or [boule(x, -6.09, z, .032, 'ampoule', nu=6, nv=4) for x in np.linspace(-1.85, 1.85, 17) for z in (YQ+3.13, YQ+3.92)]
    G.objet(N('caisse')); k = 8; an = np.arange(k)*2*pi/k+pi/8; r = 1.18; lathe(0, 0, 0, [(r+.06, 0), (r+.06, .10), (r, .14), (r, .92), (r+.06, .96), (r+.10, 1.04), (r-.1, 1.06)], 'velours', 8, L=9)
    for i, a in enumerate(an):
        with G.at(0, 0, 0, rz=a): LOIN or profil([(-.32, .24), (.32, .24), (.32, .84), (-.32, .84)], [(0, r*.925), (0, r*.945), (.03, r*.955), (.06, r*.925)], 'or_', L=9)
        c, s = math.cos(a+pi/8), math.sin(a+pi/8); lathe((r)*c, (r)*s, 1.04, [(.055, 0), (.04, .08), (.035, 1.2), (.06, 1.3)], 'or_', F3(9, 6, 4), L=9)
    lathe(0, 0, 2.28, [(1.42, 0), (1.42, .24), (1.36, .28)], 'velours2', 8, L=9); lathe(0, 0, 2.26, [(1.45, 0), (1.45, .05)], 'or_', 8, L=9); n = 16
    for i in range(n): a0, a1 = 2*pi*i/n+pi/8, 2*pi*(i+1)/n+pi/8; q = lambda rr, z, a: (rr*math.cos(a), rr*math.sin(a), z); nappe([[q(rr, z, a) for a in (a0, a1)] for rr, z in ((.03, 3.75), (.35, 3.25), (.85, 2.80), (1.55, 2.52), (1.58, 2.34))], 'velours' if i % 2 else 'creme', vers=(math.cos((a0+a1)/2), math.sin((a0+a1)/2), .8), L=9, double=True)
    lathe(0, 0, 3.7, [(.10, 0), (.06, .08), (.12, .18), (.06, .30), (0, .42)], 'or_', F3(12, 8, 5), L=9); B(-.55, .55, -r-.30, -r+.20, 1.05, 1.11, 'or_', .02); LOIN or (B(-.35, -.15, -r-.1, -r+.05, 1.11, 1.25, 'papier', .01), B(.1, .42, -r-.05, -r+.15, 1.11, 1.36, 'velours2', .02), [boule(1.46*math.cos(a), 1.46*math.sin(a), 2.42, .035, 'ampoule', nu=6, nv=4) for a in np.arange(24)*pi/12])
def nacelle():   # la banquette de velours capitonné, l'ombrelle à festons, les tiges torsadées (repère : le pivot à l'origine)
    G.objet(N('nacelle')); s6 = F3(8, 6, 4)
    for s in S2: lisr([(s*.95, 0, .02), (s*.97, 0, -.9), (s*.95, 0, -1.9), (s*.93, -.05, -2.45)], .034, 'or_', s6, F3(5, 3, 2)); lisr([(s*.94, -.42, -2.02), (s*.96, -.46, -1.86), (s*.95, -.10, -1.80), (s*.95, .28, -1.62), (s*.94, .38, -1.42)], [.05, .06, .05, .05, .035], 'or_', s6, F3(5, 3, 2)); LOIN or [volute(s*.95, .02, -2.12, .15, -1, 'or_', .05, 'yz'), volute(s*.95, -.26, -2.06, .10, 1, 'or_', .04, 'yz')]
    P = [(-.46, -2.24), (-.44, -2.12), (.10, -2.13), (.26, -2.02), (.36, -1.50), (.40, -1.36), (.46, -1.38), (.42, -1.90), (.34, -2.22), (-.46, -2.24)]; nx = F3(19, 11, 5); X = np.linspace(-.90, .90, nx)
    nappe([[(x, y-(.018*abs(math.sin(x*14)) if 1 <= i <= 4 else 0), z+(.022*abs(math.sin(x*14)) if 1 <= i <= 4 else 0)) for x in X] for i, (y, z) in enumerate(P)], 'velours', vers=(0, -.4, 1), L=9); [G.add([(s*.90, y, z) for y, z in P[:-1]], [np.arange(9)[None] if s > 0 else np.arange(9)[::-1][None]], 'velours2', L=9) for s in S2]; lisr([(-.92, .42, -1.38), (-.5, .42, -1.26), (0, .42, -1.18), (.5, .42, -1.26), (.92, .42, -1.38)], .035, 'or_', s6, F3(5, 3, 1)); LOIN or [boule(x, .26+.09*(z > -1.8), z, .018, 'or_', nu=6, nv=4) for x in np.arange(-7, 8, 2)*pi/28 for z in (-1.95, -1.65)]
    B(-.92, .92, -.72, -.30, -2.58, -2.53, 'orf', .01); [tube([(s*.90, -.60, -2.55), (s*.92, -.44, -2.20)], .02, 'or_', 5, L=9) for s in S2]; lisr([(-.95, -.10, -1.80), (-.88, -.44, -1.88), (0, -.50, -1.86), (.88, -.44, -1.88), (.95, -.10, -1.80)], .028, 'or_', s6, F3(6, 4, 2))
    k = F3(16, 16, 8); r = 1.28
    for i in range(k):   # l'ombrelle : seize côtes bombées, rouge et crème, un feston au bord de chacune
        a0, a1 = 2*pi*i/k, 2*pi*(i+1)/k; am = (a0+a1)/2; m = 'velours' if i % 2 else 'creme'; g = lambda rr, z: [(rr*math.cos(a)*(1 if a != am else .975), rr*math.sin(a)*(1 if a != am else .975), z) for a in (a0, am, a1)]
        nappe([g(.05, .42), g(r*.45, .33), g(r*.80, .13), g(r, -.06)], m, vers=(0, 0, 1), L=9, double=True); LOIN or nappe([g(r, -.06), [(r*math.cos(a)*1.005, r*math.sin(a)*1.005, -.12-(.09 if a == am else 0)) for a in (a0, am, a1)]], m, vers=(math.cos(am), math.sin(am), 0), L=9, double=True)
    lathe(0, 0, .38, [(.09, 0), (.10, .05), (.04, .09), (.075, .16), (.05, .23), (0, .30)], 'or_', F3(12, 8, 5), L=9); tube([(-.97, 0, .02), (.97, 0, .02)], .045, 'or_', s6, L=9)
# ------------------------------------------------------------------ la tour Eiffel (318 m en 1990, à l'échelle 1/1)
def eiffel():
    G.objet(N('eiffel')); m = 'eiffel'
    HB = [(0, 62.4, 25.0), (28, 47.5, 21.), (57.6, 35.2, 16.), (86, 25.2, 12.2), (115.7, 18.4, 9.8), (150, 12.6, 0), (190, 8.9, 0), (230, 6.6, 0), (276, 4.9, 0)]; hz = [a for a, *_ in HB]; ext = lambda z: float(np.interp(z, hz, [b for _, b, _ in HB])); lg = lambda z: float(np.interp(z, hz[:5], [c for *_, c in HB[:5]]))
    ext = (lambda z, X=np.array(hz), Y=np.log(np.array([b for _, b, _ in HB])): float(np.exp(np.interp(z, X, Y))))
    def panneau(A, B_, C, D_, r, n):   # un caisson de croisillons entre deux membrures AB (bas) et CD (haut)
        A, B_, C, D_ = map(np.array, (A, B_, C, D_)); poutre(A, D_, r, m, 3); poutre(B_, C, r, m, 3); poutre(C, D_, r, m, 3)
        if n > 1 and not LOIN and not MOB: M1, M2, M3, M4 = (A+B_)/2, (C+D_)/2, (A+C)/2, (B_+D_)/2; [poutre(p, q, r*.6, 'eiffelf', 3) for p, q in ((M1, M3), (M1, M4), (M2, M3), (M2, M4))]
    for sx in S2:
        for sy in S2:   # les quatre piliers, jusqu'au deuxième étage
            q = lambda i, z: (sx*(ext(z)-(lg(z) if i in (1, 2) else 0)), sy*(ext(z)-(lg(z) if i in (2, 3) else 0)), z)
            for z0, z1, n in ((0, 57.6, F3(9, 7, 3)), (57.6, 115.7, F3(9, 7, 3))):
                Z = np.linspace(z0, z1, n+1)
                for i in range(4): tube([q(i, z) for z in Z], .85 if z0 == 0 else .62, m, F3(4, 4, 3), L=99); [panneau(q(i, a), q((i+1) % 4, a), q(i, b), q((i+1) % 4, b), .30 if z0 == 0 else .24, 2) for a, b in zip(Z, Z[1:])]
            x, y = sx*49.9, sy*49.9; B(x-15.5, x+15.5, y-15.5, y+15.5, -.5, 2.2, 'marronc' if False else 'acierf', .3); B(x-13.5, x+13.5, y-13.5, y+13.5, 2.2, 4.4, 'acierf', .3)
    Z = 115.7+(276-115.7)*(np.linspace(0, 1, F3(27, 18, 8))**.90); q = lambda i, z: ((ext(z), ext(z)), (-ext(z), ext(z)), (-ext(z), -ext(z)), (ext(z), -ext(z)))[i % 4]+(z,)
    for i in range(4): tube([q(i, z) for z in Z], .50, m, F3(4, 4, 3), L=99); [panneau(q(i, a), q(i+1, a), q(i, b), q(i+1, b), .20, 2) for a, b in zip(Z, Z[1:])]; LOIN or [tube([tuple((np.array(q(i, z))*(1-f)+np.array(q(i+1, z))*f)) for z in Z], .26, m, 3, L=99) for f in (.30, .70)]
    for a in range(4):
        with G.at(0, 0, 0, rz=a*pi/2):   # la grande arche décorative, entre les pieds ; les galeries des étages
            n = F3(28, 20, 10); T = np.linspace(.10, pi-.10, n+1); R = 37.2; y = lambda z: -ext(z)+1.0; ar = lambda r, t: (r*math.cos(t), y(max(0, 8+r*math.sin(t)*1.06)), 8+r*math.sin(t)*1.06); [tube([ar(r, t) for t in T], .45, m, F3(4, 4, 3), L=99) for r in (R, R+4.2)]; LOIN or [(poutre(ar(R, t), ar(R+4.2, t), .16, m, 3), poutre(ar(R, t), ar(R+4.2, t2), .13, 'eiffelf', 3), poutre(ar(R+4.2, t), ar(R, t2), .13, 'eiffelf', 3)) for t, t2 in zip(T, T[1:])]
            for z, e, h in ((57.6, 36.6, 5.4), (115.7, 20.6, 4.2)):
                B(-e, e, -e, -e+.8, z-h, z-h*.55, m, 0); B(-e-.6, e+.6, -e-.8, -e+.6, z, z+.6, m, 0); B(-e-.6, e+.6, -e-.75, -e-.6, z+1.6, z+1.8, m, 0); k = F3(36, 24, 8); X = np.linspace(-e, e, k+1); [poutre((x, -e, z-h*.55), (x, -e-.6, z), .16, m, 3) for x in X]; LOIN or [poutre((x, -e-.68, z+.5), (x, -e-.68, z+1.7), .09, m, 3) for x in X]; LOIN or [poutre((p, -e, z-h*.55), (q_, -e-.5, z), .10, 'eiffelf', 3) for p, q_ in zip(X, X[1:])]
                nappe([[(x, -e+.8, zz) for x in (-e, e)] for zz in (z+.6, z+4.2)], 'eiffelf', vers=(0, -1, 0), L=99); [poutre((x, -e+.7, z+.6), (x, -e+.7, z+4.6), .16, m, 3) for x in X[::2]]; B(-e, e, -e+.2, -e+1.2, z+4.2, z+4.8, m, 0)
    [B(-e, e, -e, e, z-.5, z+.3, 'eiffelf', 0) for z, e in ((57.6, 36.), (115.7, 20.))]; tour(RECT(5.2, 5.2), [(0, 270), (3.1, 275.4), (3.3, 276), (3.3, 279.6), (2.6, 280.2), (1.6, 280.4), (1.2, 283.6), (2.0, 284.2), (-1.0, 286)], m); lathe(0, 0, 285.5, [(3.4, 0), (3.2, 2.4), (3.6, 2.6), (3.0, 4.4), (1.6, 6.2), (1.0, 6.8), (1.0, 11.), (.7, 11.2), (.55, 22), (.28, 22.2), (.2, 32.5), (0, 32.6)], m, F3(12, 10, 6), L=99)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(5); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'chalet,etals,deco,etoile,roue,quai,nacelle,eiffel').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'noel'), sols=dict(m_noeud=None, nacelle=None, roue=None, quai=0, lum_noel=None, lum_etoile=None), vu=('lum_noel', 'lum_etoile'), r_l=.05, clair=.38)

# S.O.S. Fantômes : le glouton vert (le corps et sa gueule grande ouverte, les deux bras), le géant de guimauve (le torse et son col marin, la tête et son béret, les bras, les mains, les jambes, le foulard), le piège
#   python fantomes.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut ; glouton : haut de 1.2 environ, centré ; géant : 2.4 de haut, les pieds à 0 (le jeu le grandit dix fois)
import os; _I = os.path.dirname(os.path.abspath(__file__)); exec(open(_I+'/commun.py').read())
for n, c, r, m in (('vert', '#5fae22', .25, 0), ('vert2', '#8fd23c', .25, 0), ('gorge', '#5c1220', .35, 0), ('gorge2', '#1c0408', .5, 0), ('langue', '#d4506a', .25, 0), ('dent', '#efe2b0', .3, 0), ('oeilb', '#f4efdc', .12, 0), ('iris', '#c8641a', .12, 0), ('pupille', '#0a0806', .1, 0), ('ongle', '#c8d88a', .4, 0), ('gui', '#fbf8f2', .6, 0), ('gui2', '#f0ebe2', .6, 0), ('marine', '#1c2a5c', .8, 0), ('blancg', '#ffffff', .7, 0), ('rougef', '#d01f2a', .6, 0), ('noirg', '#14131a', .2, 0), ('bleuo', '#2f78c8', .1, 0), ('boucheg', '#8e2436', .4, 0), ('roseg', '#f6c0bc', .6, 0), ('pn', '#1d1e22', .45, 0), ('pj', '#f2c21c', .45, 0), ('pa', '#c2c7cd', .28, .85), ('pr', '#ff2418', .15, 0), ('pg', '#3b3e45', .5, .2)): mat(n, c, rough=r, metal=m)
S2 = (-1, 1); sin, cos = math.sin, math.cos; li_ = lambda P, n: np.array(courbe(P, n)); A_ = np.array
def argile(nom, b0, b1, pas, m, nf, f, quoi=None):
    c = nom+str(pas)
    if c not in CP: g = Glaise(b0, b1, pas); f(g); CP[c] = g.peau(2)
    V, F = CP[c]; V, F = reduire(V, F, F3(nf, int(nf*.3), max(300, int(nf*.12))))
    if quoi is None: G.add(V, F, m, L=9, ang=180); return
    K = quoi(V[F].mean(1)); [G.add(V, F[K == k], m[k], L=9, ang=180) for k in range(len(m)) if (K == k).any()]
def bruit(g, n, amp, graine=1):   # des bosselures douces
    X, Y, Z = np.meshgrid(*g.ax, indexing='ij', sparse=True); R = np.random.default_rng(graine)
    for _ in range(n): k = R.normal(size=3)*R.uniform(8, 22); p = R.uniform(0, 6.3); g.D = (g.D+amp/n**.5*np.sin(X*k[0]+Y*k[1]+Z*k[2]+p)).astype('f4')
# ================================================================== le glouton
def _gl(g):
    g.ell((0, .03, .16), (.27, .27, .30), .01); g.ell((0, .02, -.16), (.36, .33, .27), .10); g.ell((0, .13, -.04), (.31, .28, .36), .08); g.meche([(0, .08, -.30), (.02, .14, -.46), (.07, .24, -.58), (.16, .34, -.62)], [.24, .17, .085, .012], .06, 9)
    for q in S2:
        g.ell((q*.185, -.135, .030), (.115, .120, .115), .05); g.ell((q*.200, -.095, -.115), (.120, .125, .085), .04); g.ell((q*.105, -.215, .330), (.090, .055, .040), .030); g.meche([(q*.015, -.262, .300), (q*.09, -.275, .338), (q*.185, -.205, .318)], [.020, .034, .020], .018, 7); g.ell((q*.30, .02, -.02), (.10, .13, .11), .05)
    g.ell((0, -.275, .175), (.088, .070, .052), .035); [g.ell((q*.062, -.290, .158), (.036, .040, .032), .018) for q in S2]
    for q in S2: g.ell((q*.092, -.262, .245), (.060, .060, .050), .020, True); g.ell((q*.040, -.350, .148), (.016, .030, .014), .010, True)
    # la gueule : un four, des lèvres épaisses
    g.ell((0, -.30, -.005), (.200, .285, .118), .020, True); g.ell((0, -.16, -.03), (.135, .16, .105), .03, True)
    A = np.linspace(0, 2*pi, 27); g.meche([(.208*cos(a)*(1+.05*cos(2*a)), -.262+.105*cos(a)**2*1.05-.030*(sin(a) < 0)*abs(sin(a)), -.005+.122*sin(a)) for a in A], [.030+.010*(sin(a) < 0) for a in A], .014, 3)
    for k, (z, r, e) in enumerate(((-.165, .335, .034), (-.245, .372, .038), (-.330, .345, .034), (-.405, .270, .028))):   # les bourrelets du ventre
        g.meche([(r*1.02*cos(a), .025+.97*r*sin(a), z-.030*cos(a*2)+.012*sin(a*3+k)) for a in np.linspace(0, 2*pi, 25)], [e]*25, .030, 3)
    for k in range(5): z = .36-.13*k; w = .27*math.sqrt(max(.1, 1-((z-.16)/.32)**2)) if z > -.05 else .30; g.meche([(w*.86, .13, z), (w*.62, .31+.05*sin(pi*k/4), z-.03), (0, .345+.06*sin(pi*k/4), z-.045), (-w*.62, .31+.05*sin(pi*k/4), z-.03), (-w*.86, .13, z)], [.012, .040, .046, .040, .012], .035, 5)
    R = np.random.default_rng(6)
    for _ in range(46): a, z = R.uniform(-pi, pi), R.uniform(-.40, .40); d = A_((cos(a), sin(a), 0)); t = np.linspace(.05, .60, 111); from_ = d*t[:, None]+A_((0, .02, z)); q = (from_-g.mn)/g.pas; i = np.clip(q.astype(int), 0, A_(g.D.shape)-1); w = np.where(g.D[tuple(i.T)] < 0)[0]; e = R.uniform(.008, .020); (len(w) and abs(a+pi/2) > .75) and g.ell(tuple(from_[w[-1]]), (e, e, e*.8), .012)
    bruit(g, 5, .006, 3)
def glouton():
    G.objet(N('gl_corps')); argile('glc', (-.48, -.46, -.70), (.48, .52, .52), .0085, 'vert', 30000, _gl)   # (la gueule et le ventre plus clair sont peints dans le jeu)
    for q in S2:   # les yeux exorbités, veinés
        X, Y, Z = q*.092, -.232, .248; boule(X, Y, Z, .054, 'oeilb', nu=F3(26, 16, 8), nv=F3(16, 10, 6)); d = A_((q*-.10, -1, -.06)); d /= np.linalg.norm(d); c = A_((X, Y, Z)); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u); w = np.cross(u, d)
        for r0, r1, m, e in ((0, .0125, 'pupille', .0022), (.0125, .0250, 'iris', .0014)): nappe([[tuple(c+(d*math.sqrt(max(0, .054**2-r*r))+u*r*cos(a)+w*r*sin(a))*(1+e/.054)) for a in np.linspace(0, 2*pi, F3(25, 15, 9))] for r in np.linspace(r0+1e-5, r1, 4)], m, double=True)
        if not LOIN: R = np.random.default_rng(9+q); [lisr([tuple(c+(lambda v: v/np.linalg.norm(v)*.0545)(d*cos(t)+(u*cos(a+k_*t)+w*sin(a+k_*t))*sin(t))) for t in (1.35, 1.0, .72, .56)], [.0011, .0008, .0004], 'langue', 3, 2) for a, k_ in zip(np.linspace(0, 6.28, F3(11, 6, 3)), R.normal(size=11)*.5)]
    Rd = np.random.default_rng(2)
    for haut in (1, 0):   # les dents, de travers
        n = 9 if haut else 8
        for i in range(n):
            a = (i/(n-1)*2-1)*1.18; L = Rd.uniform(.040, .062)*(1.15 if i in (2, 6) else 1); w = .0205*(1 if abs(a) > .3 else 1.12); x = .176*sin(a); y = -.262+.120*(1-cos(a)); z = (-.005+.098*cos(a*.92)**.5*.96) if haut else (-.005-.100*cos(a*.92)**.5*.92)
            s_ = -1 if haut else 1
            with G.at(x, y, z, rz=a*.9, rx=Rd.normal()*.10, ry=Rd.normal()*.10): nappe([[(w*k*f(c_), .55*w*k*f(s2), s_*L*t) for c_, s2 in ((cos(b), sin(b)) for b in np.linspace(0, 2*pi, F3(13, 9, 6)))] for t, k in ((-.25, .86), (.25, 1.), (.70, .94), (.93, .70), (1.0, .05))], 'dent', double=True)
    argile('gll', (-.16, -.50, -.20), (.16, .10, .05), .0058, 'langue', 3600, lambda g: (g.meche([(0, .02, -.075), (0, -.12, -.066), (.006, -.26, -.070), (.018, -.375, -.118)], [.070, .082, .072, .030], .02, 9), g.meche([(0, 0, .010), (0, -.12, .022), (.006, -.25, .010), (.014, -.33, -.030)], [.006, .010, .010, .004], .02, 7, True), bruit(g, 4, .003)))
f = lambda c: np.sign(c)*abs(c)**.72
def gbras(q):   # un bras : l'épaule en (0, 0, 0), le bras vers l'avant et le côté, trois gros doigts et le pouce
    G.objet(N('gl_bras%d' % (0 if q < 0 else 1)))
    def m_(g):
        g.meche([(0, 0, 0), (q*.10, -.035, -.050), (q*.175, -.090, -.070)], [.088, .068, .052], .03, 9); g.meche([(q*.175, -.090, -.070), (q*.205, -.185, -.020), (q*.195, -.265, .040)], [.054, .046, .036], .025, 9); g.ell((q*.192, -.300, .066), (.046, .040, .030), .02)
        for i, (dx, l) in enumerate(((-.034, .095), (0, .110), (.034, .092))): x = q*.192+dx; g.meche([(x, -.315, .072), (x+dx*.35, -.315-l*.55, .098), (x+dx*.5, -.315-l*.95, .070), (x+dx*.5, -.315-l*1.02, .038)], [.020, .0185, .0160, .0125], .006, 7)
        g.meche([(q*.152, -.290, .060), (q*.125, -.330, .080), (q*.118, -.368, .070)], [.020, .017, .012], .008, 6); [g.meche([(q*(.150+.02*k), -.055-.06*k, -.13+.02*k), (q*(.200+.01*k), -.075-.06*k, -.050+.02*k)], [.004, .010], .012, 4) for k in range(3)]; bruit(g, 4, .004, 7)
    argile('glb%d' % q, (-.36, -.48, -.20), (.36, .12, .18), .0062, 'vert', 6000, m_)
    for dx, l in ((-.034, .095), (0, .110), (.034, .092)): boule(q*.192+dx*1.5, -.315-l*1.02-.006, .032, .0095, 'ongle', (1, .7, 1.3), F3(9, 6, 4), F3(6, 4, 3))
# ================================================================== le géant de guimauve
Y_ = lambda x, z, r: 0
def gtorse():
    G.objet(N('sp_torse'))
    def t_(g):
        g.ell((0, 0, 1.02), (.520, .455, .440), .01); g.ell((0, .010, 1.42), (.430, .360, .260), .10); g.ell((0, .02, .74), (.440, .390, .240), .09); [g.ell((q*.30, .01, 1.50), (.170, .185, .150), .07) for q in S2]
        A = np.linspace(0, 2*pi, 33); [g.meche([(r*cos(a), .012+r*.86*sin(a), z+.012*sin(a)) for a in A], [e]*33, .020, 3, True) for z, r, e in ((1.265, .510, .016), (.772, .490, .016))]
        g.ell((0, -.462, .985), (.026, .020, .026), .020, True); bruit(g, 4, .008, 5)
    argile('spt', (-.64, -.60, .44), (.64, .60, 1.80), .0165, 'gui', 16000, t_)
    # le grand col marin : deux pans devant, le carré derrière, ses trois liserés
    def pan(u, t, e=0.):   # u : autour du cou, de -1 à 1 (0 : dans le dos) ; t : du cou au bord
        a = pi/2+u*(pi-.10); s = abs(u); r0 = (.215, .200); L_ = .30+.16*sm_(1-s*2.2)+.10*sm_((s-.60)/.35); x = cos(a)*(r0[0]+L_*t*(1.10-.55*sm_((s-.74)/.26))); y = sin(a)*(r0[1]+L_*t*.92); zz = 1.660-.02*t
        # posé sur les épaules : la hauteur suit une argile simple
        k = 1-(x/.500)**2-((y-.01)/.420)**2; z = 1.385+.275*math.sqrt(max(0, k)) if k > 0 else 1.385-.40*min(1.2, -k*1.2); return (x*(1+e*.6), .01+(y-.01)*(1+e*.6), z+.035+e*.9)
    sm_ = lambda q: (lambda w: w*w*(3-2*w))(min(1, max(0, q))); U = np.linspace(-1, 1, F3(57, 29, 15)); nappe([[pan(u, t) for u in U] for t in np.linspace(0, 1, F3(12, 7, 5))], 'marine', double=True)
    for t in (.76, .86, .95): lisr([pan(u, t, .010) for u in U], .0085, 'blancg', F3(6, 5, 3), 1)
    lisr([pan(u, 0, .004) for u in U], .024, 'marine', F3(8, 6, 4), 1); lisr([pan(u, 1, .0) for u in U], .010, 'marine', F3(6, 5, 3), 1)
def gfoulard():
    G.objet(N('sp_foulard'))   # le nœud et ses deux pans (origine : le nœud)
    argile('spf', (-.24, -.16, -.46), (.24, .12, .14), .0072, 'rougef', 4600, lambda g: (g.ell((0, 0, 0), (.066, .050, .056), .01), [g.meche([(0, 0, -.01), (q*.055, -.030, -.12), (q*.105, -.012, -.27), (q*.130, .010, -.40)], [.034, .046, .052, .010], .016, 9) for q in S2], [g.meche([(0, .01, .015), (q*.11, .02, .055), (q*.20, .05, .10)], [.036, .040, .020], .014, 7) for q in S2], [g.meche([(q*.012, -.050, -.04), (q*.075, -.075, -.18), (q*.115, -.055, -.33)], [.004, .009, .004], .010, 6, True) for q in S2]))
def gtete():   # la tête (origine : le cou), le sourire, le béret de matelot à rubans
    G.objet(N('sp_tete'))
    def t_(g):
        g.ell((0, 0, .235), (.262, .245, .225), .01); g.ell((0, -.02, .135), (.270, .240, .150), .08); g.cone((0, .01, -.06), (0, .01, .06), .195, .185, .05); [g.ell((q*.150, -.165, .165), (.098, .080, .080), .045) for q in S2]; g.ell((0, -.232, .222), (.040, .034, .030), .024); g.ell((0, -.195, .045), (.100, .065, .045), .035)
        for q in S2: g.ell((q*.090, -.236, .288), (.048, .030, .036), .020, True); g.meche([(q*.040, -.236, .338), (q*.095, -.235, .372), (q*.155, -.190, .352)], [.010, .020, .010], .020, 6)
        g.meche([(-.150, -.215, .150), (-.080, -.258, .112), (0, -.268, .102), (.080, -.258, .112), (.150, -.215, .150)], [.004, .020, .026, .020, .004], .010, 7, True); [g.meche([(q*.150, -.205, .128), (q*.166, -.210, .152), (q*.160, -.205, .178)], [.004, .010, .004], .012, 5) for q in S2]
    argile('sph', (-.36, -.34, -.10), (.36, .32, .50), .0085, 'gui', 15000, t_)
    lisr([(-.152, -.206, .152), (-.115, -.236, .124), (-.060, -.252, .106), (0, -.256, .100), (.060, -.252, .106), (.115, -.236, .124), (.152, -.206, .152)], [.004, .011, .014, .015, .014, .011, .004], 'boucheg', F3(9, 6, 4), F3(5, 3, 2)); [boule(q*.166, -.212, .176, .052, "roseg", (.95, .80, .82), F3(18, 11, 6), F3(12, 8, 5)) for q in S2]
    for q in S2:
        X, Y, Z = q*.088, -.208, .290; boule(X, Y, Z, .040, 'blancg', (1, .72, 1.12), F3(20, 12, 7), F3(12, 8, 5)); boule(X-q*.004, Y-.0205, Z, .0205, 'bleuo', (1, .55, 1.1), F3(14, 9, 6), F3(9, 6, 4)); boule(X-q*.004, Y-.0285, Z, .0115, 'noirg', (1, .5, 1.1), F3(11, 7, 5), F3(7, 5, 3)); LOIN or boule(X-q*.004+.006, Y-.0335, Z+.008, .0040, 'blancg', nu=7, nv=5); lisr([(q*.036, -.250, .352), (q*.075, -.262, .376), (q*.125, -.238, .384), (q*.165, -.200, .362)], [.006, .0125, .0120, .004], 'noirg', F3(8, 6, 4), F3(5, 3, 2))
    with G.at(-.040, .035, .432, ry=-.20, rx=.06):   # le béret, penché
        k = F3(44, 24, 12); lathe(0, 0, 0, [(.205, -.030), (.212, -.020), (.212, .040), (.205, .048)], 'marine', k); [lathe(0, 0, z, [(.2125, 0), (.2155, .003), (.2125, .006)], 'blancg', k) for z in (-.016, .030)]
        argile('spb', (-.32, -.32, .02), (.32, .32, .22), .0088, 'blancg', 5000, lambda g: (g.ell((0, 0, .098), (.282, .282, .064), .01), g.ell((0, 0, .058), (.215, .215, .030), .02), [g.meche([(.13*cos(a), .13*sin(a), .162), (.24*cos(a), .24*sin(a), .128), (.272*cos(a), .272*sin(a), .096)], [.003, .007, .003], .012, 5, True) for a in np.arange(12)*pi/6])); boule(0, 0, .172, .030, 'rougef', nu=F3(14, 9, 6), nv=F3(9, 6, 4))
        mot = 'CHAMALLOW'
        if not LOIN:
            for i, ch in enumerate(mot):
                a0 = -pi/2+(i-(len(mot)-1)/2)*.150; [lisr([(.2140*cos(a0+(x-.45)*.100), .2140*sin(a0+(x-.45)*.100), -.006+.030*z) for x, z in ((u, v), (u2, v2))], .0026, 'blancg', 4, 1) for u, v, u2, v2 in TR[ch]]
        for q, l in ((-1, .30), (1, .38)): P = li_([(q*.02, .212, .005), (q*.04, .265, -.06), (q*.065, .285, -.06-l*.5), (q*.055, .310, -.06-l)], F3(6, 4, 2)); nappe([[tuple(p+A_((w*.024, .004*w*w, 0))) for w in (-1, 0, 1)] for p in P], 'marine', double=True)
TR = dict(A=((0, 0, .5, 1), (.5, 1, 1, 0), (.2, .38, .8, .38)), C=((.9, .9, .4, 1), (.4, 1, 0, .5), (0, .5, .4, 0), (.4, 0, .9, .1)), H=((0, 0, 0, 1), (.9, 0, .9, 1), (0, .5, .9, .5)), L=((0, 0, 0, 1), (0, 0, .8, 0)), M=((0, 0, 0, 1), (0, 1, .5, .4), (.5, .4, 1, 1), (1, 1, 1, 0)), O=((.45, 1, 0, .5), (0, .5, .45, 0), (.45, 0, .9, .5), (.9, .5, .45, 1)), W=((0, 1, .25, 0), (.25, 0, .5, .7), (.5, .7, .75, 0), (.75, 0, 1, 1)))
def gbrasg(q):
    i = 0 if q < 0 else 1; G.objet(N('sp_bras%d' % i))   # l'épaule en 0, le bras pend
    argile('spu', (-.22, -.22, -.50), (.22, .22, .20), .0110, 'gui', 3600, lambda g: (g.ell((0, 0, -.02), (.170, .168, .160), .01), g.ell((0, 0, -.250), (.155, .155, .160), .045), g.ell((0, 0, -.40), (.105, .105, .070), .03)))
    G.objet(N('sp_avant%d' % i))   # le coude en 0 ; la manche bouffie, la main à quatre doigts ronds
    def m_(g):
        g.ell((0, 0, -.120), (.150, .150, .150), .01); g.ell((0, 0, -.245), (.126, .126, .040), .02); g.ell((0, -.005, -.350), (.086, .115, .105), .025)
        for y, l in ((-.078, .125), (-.018, .145), (.044, .130)): g.meche([(0, y, -.400), (0, y*1.12, -.400-l*.55), (-q*.022, y*1.12, -.400-l)], [.043, .042, .036], .012, 6)
        g.meche([(-q*.030, -.090, -.320), (-q*.055, -.155, -.360), (-q*.060, -.175, -.420)], [.042, .040, .032], .016, 6)
    argile('spv%d' % q, (-.20, -.26, -.62), (.20, .20, .08), .0092, 'gui', 6000, m_)
def gjambe(q):
    i = 0 if q < 0 else 1; G.objet(N('sp_cuisse%d' % i))   # la hanche en 0
    argile('spc', (-.29, -.29, -.44), (.29, .29, .22), .0125, 'gui', 3600, lambda g: (g.ell((0, 0, -.02), (.235, .240, .190), .01), g.ell((0, 0, -.235), (.222, .228, .135), .035), g.ell((0, 0, -.35), (.150, .150, .070), .03)))
    G.objet(N('sp_tibia%d' % i))   # le genou en 0 ; le pied rond
    argile('spd', (-.27, -.40, -.36), (.27, .27, .12), .0120, ['gui', 'gui2'], 4600, lambda g: (g.ell((0, 0, -.075), (.212, .218, .125), .01), g.ell((0, .005, -.215), (.180, .185, .065), .03), g.ell((0, -.085, -.275), (.185, .262, .105), .03), setattr(g, 'D', np.maximum(g.D, -.318-g.ax[2][None, None]).astype('f4'))), lambda C: (C[:, 2] < -.312).astype(int))
# ================================================================== le piège à fantômes : la caisse rayée, ses volets, ses roues, la poignée
def piege():
    G.objet(N('pg_corps')); B = lambda *a, b=.006: bx(*a, b if not LOIN else 0, L=9); B(-.24, .24, -.13, .13, .030, .125, 'pn')
    for s in S2:
        for i in range(8): x = -.228+i*.058; G.add([(x, s*.1312, .040), (x+.029, s*.1312, .040), (x+.052, s*.1312, .115), (x+.023, s*.1312, .115)], [A_([[0, 1, 2, 3]] if s < 0 else [[3, 2, 1, 0]])], 'pj', L=9)
        B(-.236, .236, s*.118-.010, s*.118+.010, .122, .134, 'pg', b=.003); [lathe_x0(x, s*.125, .032, .032, s) for x in (-.18, .18)]
        for x in S2: B(x*.232-.010, x*.232+.010, s*.104-.010, s*.104+.010, .122, .140, 'pa', b=.003)
    B(.236, .300, -.090, .090, .040, .112, 'pg'); [boule(.302, y, .090, .010, m, (.6, 1, 1), F3(10, 7, 5), F3(7, 5, 3)) for y, m in ((-.055, 'pr'), (-.025, 'pj'), (.055, 'pr'))]; LOIN or [B(.300, .304, -.066+i*.018, -.056+i*.018, .050, .070, 'pa', b=.001) for i in range(8)]
    lisr([(-.240, -.060, .085), (-.320, -.058, .095), (-.335, 0, .096), (-.320, .058, .095), (-.240, .060, .085)], .011, 'pn', F3(10, 7, 4), F3(5, 3, 2)); B(-.262, -.238, -.045, .045, .046, .076, 'pa', b=.003)
    B(-.212, .212, -.102, .102, .112, .1265, 'gorge2', b=.001) if False else nappe([[(x, y, .1262) for x in (-.212, .212)] for y in (-.102, .102)], 'pg', double=True)
    G.objet(N('pg_volet'))   # un volet, sa charnière en 0, couché vers +y
    B(-.210, .210, .002, .100, -.004, .008, 'pa', b=.002); [B(-.190+i*.076, -.140+i*.076, .018, .086, .0075, .0115, 'pg', b=.002) for i in range(6 if not LOIN else 0)]; lisr([(-.212, 0, 0), (.212, 0, 0)], .0065, 'pn', 6, 1)
def lathe_x0(x, y, z, r, s):
    with G.at(x, y, z, rx=-s*pi/2): lathe(0, 0, 0, [(r, 0), (r, .020), (r*.55, .024), (r*.30, .028), (0, .028)], 'pn', F3(18, 11, 7)); lathe(0, 0, .022, [(r*.55, 0), (r*.40, .006), (0, .007)], 'pa', F3(12, 8, 5))
# ================================================================== le paquetage et la lance, à part : pour le joueur (les mêmes que dans gens.py)
from contextlib import nullcontext
_GE = open(_I+'/gens.py').read(); pi = math.pi; FOU = False; S2 = (-1, 1); os_ = lambda *a: nullcontext()
for n, c, r, m in (('pnoir', '#1b1c21', .55, .1), ('pack', '#474a51', .5, .15), ('pack2', '#2c2e34', .55, .1), ('cadre', '#4a4d55', .4, .5), ('alu', '#c3c7cd', .28, .85), ('cuivre', '#c4813e', .3, .85), ('lent', '#ff2418', .12, 0), ('jaune', '#f2c21c', .5, 0), ('jauneh', '#d9ac22', .5, 0), ('rouge', '#d8231e', .4, 0), ('rougeh', '#a81f1c', .45, 0), ('orange', '#f07a1a', .45, 0), ('vertf', '#3fae4a', .45, 0), ('bleul', '#3f9be8', .3, 0), ('violet', '#7a4fc0', .45, 0)): mat(n, c, rough=r, metal=m)
exec(_GE[_GE.index("def _tuyau("):_GE.index("def _houppe(")].replace("G.objet('buste')", "G.objet(N('pk_sac'))").replace("G.objet('canon')", "G.objet(N('pk_lance'))"))
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; piege()   # (26/12 : le glouton et le géant gardent leurs images d'origine dans le jeu ; leurs sculptures restent ici, sans servir)
    if 'monstres' in sys.argv: glouton(); [gbras(q) for q in S2]; gtorse(); gfoulard(); gtete(); [gbrasg(q) for q in S2]; [gjambe(q) for q in S2]
    _sac(); _lance(.18)
tout(False); tout(True)
if __name__ == '__main__': finition('fantomes', sols={n: None for n in G.objs if not n.startswith('pg')}, r_l=.03, clair=.12)

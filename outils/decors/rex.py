# Le Grand Rex (Auguste Bluysen, 1932), au coin du boulevard Poissonnière : la tour d'angle à gradins, ses baies cannelées et sa rotonde, l'entrée courbe, la marquise à ampoules, les deux ailes, leurs portes, le Rex Club
#   python rex.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant (la façade est à y = 0), z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/hauteville.py').read().split('\n# ------------------------------------------------------------------ Saint-Vincent-de-Paul')[0])
for n, c, k in (('cr', '#efe4cb', dict(tex='platre', ech=2.6)), ('cr2', '#f7efdc', dict(tex='platre', ech=2.2)), ('cr3', '#dccfb4', dict(tex='platre', ech=2.4)), ('rr', '#b3161f', {}), ('rrf', '#7c0d14', {}), ('gr_n', '#1a1a1e', {}), ('gr_n2', '#2b2b31', {}), ('lai', '#d2a243', dict(metal=.7, rough=.3)), ('lai2', '#a87a2a', dict(metal=.7, rough=.35)), ('amp', '#fff0c4', {}), ('vit', '#3b4652', {}), ('vit2', '#5a6873', {}), ('dal_v', '#e9c98c', {}), ('dal_v2', '#c89c58', {}), ('mar_r', '#7a2a22', {}), ('mar_c', '#d9c3a0', {}), ('tap', '#8f1019', {}), ('org', '#d5481f', {}), ('tur', '#2fcfd0', {}), ('alu', '#a9adb2', {}), ('zin', '#8b949d', {}), ('puce', '#e2b04a', {})): mat(n, c, **k)
_lire('hauteville.py', 'lathe_y0(', '\ndef ') if 'lathe_y0' not in globals() else None
R0, YC = 9.35, 3.68   # l'arrondi de l'entrée : son rayon, son centre (dans le repère de la tour)
arc = lambda r, a: (r*math.sin(a), YC-r*math.cos(a))
A4 = pi/4
def courbe_mur(r, z0, z1, m, a0=-A4, a1=A4, n=None, L=2.): nappe([[(*arc(r, a), z) for a in np.linspace(a0, a1, n or F3(41, 21, 11))] for z in (z0, z1)], m, vers=(0, -1, 0), L=L)
def courbe_prof(prof, m, a0=-A4, a1=A4, n=None): nappe([[(*arc(r, a), z) for a in np.linspace(a0, a1, n or F3(41, 21, 11))] for r, z in prof], m, vers=(0, -1, 0), L=9)   # une moulure qui suit l'arrondi
def cannele_(x, y, r, z0, z1, m, n=16, a0=-pi/2, a1=pi/2):   # un fût engagé, à cannelures
    A = np.linspace(a0, a1, n*F3(4, 2, 1)+1); k = .055*r if not LOIN else 0; nappe([[(x+(r-k*(1-abs(math.cos((a-a0)/(a1-a0)*pi*n))))*math.sin(a), y-(r-k*(1-abs(math.cos((a-a0)/(a1-a0)*pi*n))))*math.cos(a), z) for a in A] for z in (z0, z1)], m, vers=(0, -1, 0), L=4)
def filets(x0, x1, z, m='cr2', n=3, h=.07, e=.06, y=0): [lz(x0, x1, y-e, y+.01, z+k*h*2.1, z+k*h*2.1+h, m, .012, L=4) for k in range(n)]   # les « lignes de vitesse »
def gradins(x0, x1, y0, y1, z, H, m='cr', n=4, r=.32):   # les redents Art déco, du plus large au plus étroit
    for k in range(n): lz(x0+k*r, x1-k*r, y0+k*r, y1-k*r*.5, z+k*H/n, z+(k+1)*H/n, m, .03, L=3); lz(x0+k*r-.05, x1-k*r+.05, y0+k*r-.05, y1-k*r*.5, z+(k+1)*H/n-.11, z+(k+1)*H/n, 'cr2', .02, L=4)
def eventail(x, y, z, w, h, m='cr2'):   # l'éventail : rayons, godrons, perles
    n = F3(11, 7, 5)
    for k in range(n):
        a = -1.35+2.7*k/(n-1); p = (x+w*math.sin(a)*.98, y-.05, z+h*math.cos(a)*.98); q = (x+w*.18*math.sin(a), y-.09, z+h*.18*math.cos(a)); tube([q, p], [.035, .075], m, F3(7, 5, 3), L=9); LOIN or boule(p[0], y-.06, p[2], .085, m, (1, .7, 1), 8, 5)
    boule(x, y-.05, z+.03, w*.17, m, (1, .6, 1), F3(14, 9, 6), F3(8, 5, 3))
# ------------------------------------------------------------------ la tour
def grille_cercles(x, w, z0, z1, y):   # le claustra de la baie : montants, disques concentriques, dalles de verre
    lz(x-w, x+w, y+.10, y+.14, z0, z1, 'dal_v', .0, L=1.2); n = int(round((z1-z0)/(2*w))); h = (z1-z0)/n
    for k in range(n):
        zc = z0+(k+.5)*h
        for j, (r, m, e) in enumerate(((.94, 'cr2', .05), (.66, 'lai2', .035), (.40, 'cr2', .035))): tube([(x+w*r*math.sin(a), y+.04, zc+w*r*math.cos(a)) for a in np.linspace(0, 2*pi, F3(25, 15, 9))], e, m, F3(6, 4, 3), L=9)
        boule(x, y+.03, zc, w*.17, 'lai', (1, .5, 1), F3(12, 8, 5), F3(6, 4, 3)); LOIN or [tube([(x+w*.20*math.sin(a), y+.05, zc+w*.20*math.cos(a)), (x+w*.92*math.sin(a), y+.05, zc+w*.92*math.cos(a))], .018, 'cr3', 4, L=9) for a in np.arange(8)*pi/4]
        lz(x-w, x+w, y-.02, y+.10, zc+h/2-.045, zc+h/2+.045, 'cr2', .012, L=9)
        if not LOIN: [lz(x+s*w*.80-.09, x+s*w*.80+.09, y+.02, y+.10, zc+t*h*.40-.09, zc+t*h*.40+.09, 'lai2', .02, L=9) for s in S2 for t in S2]
def tour_():
    G.objet(N('p_rexT')); F = -3.0; w, B = 7.0, 4.8
    for s in S2:   # le corps, plein sur les côtés ; les baies sont en creux
        lz(*sorted((s*5.05, s*w)), F, 3.6, 7.0, 28.2, 'cr', .10, L=3); cannele_(s*6.05, F+.02, .46, 7.6, 26.6, 'cr2', 9); [lz(s*6.05-.62, s*6.05+.62, F-.52, F+.02, z, z+.34, 'cr2', .05, L=9) for z in (7.2, 26.6)]
        lz(*sorted((s*w, s*(w+.02))), F+.4, 3.2, 7.4, 27.4, 'cr3', 0, L=4); [lz(*sorted((s*w, s*(w+.10))), F+.8+k*.95, F+1.25+k*.95, 8.4, 26.8, 'cr2', .03, L=4) for k in range(6)]
    lz(-5.05, 5.05, F+.45, 3.6, 7., 28.2, 'cr3', 0, L=4); lz(-5.05, 5.05, F, F+.5, 24.2, 28.2, 'cr', .05, L=3); lz(-5.05, 5.05, F, F+.5, 6.6, 7.8, 'cr', .05, L=3)
    for x in (-3.36, 0, 3.36):
        grille_cercles(x, 1.12, 7.8, 24.2, F+.32); [lz(*sorted((x+s*1.14, x+s*1.24)), F-.02, F+.45, 7.8, 24.2, 'rr', .02, L=4) for s in S2]; eventail(x, F, 24.9, 1.15, 1.75)
        lz(x-1.3, x+1.3, F-.14, F+.02, 7.56, 7.82, 'cr2', .04, L=9)
    for x in (-1.68, 1.68, -5.04, 5.04): cannele_(x, F+.05, .40, 7.6, 24.6, 'cr', 8); lathe(x, F+.05, 24.6, [(.44, 0), (.50, .08), (.50, .20), (.40, .30), (.46, .55), (.30, .85), (.12, 1.15), (0, 1.2)], 'cr2', F3(16, 10, 6), L=9)
    filets(-w, w, 27.35, n=3, h=.10, e=.09, y=F)
    # les épaules, en gradins, de part et d'autre
    for s in S2:
        a, b = sorted((s*w, s*11.0)); lz(a, b, -.4, 3.4, 7.0, 25.2, 'cr', .10, L=3); gradins(*sorted((s*w-.02*s, s*11.0)), -.4, 3.4, 25.2, 2.4, 'cr', 4, .42); u0, u1 = sorted((s*7.35, s*10.65))
        profil([(u0, 9.6), (u1, 9.6), (u1, 24.4), (u0, 24.4)], [(0, .40), (0, .56), (.10, .62), (.18, .58), (.24, .42)], 'cr2', L=4); lz(u0+.2, u1-.2, -.44, -.38, 9.8, 24.2, 'gr_n', .0, L=4); filets(a, b, 8.0, n=4, h=.10, e=.08, y=-.4)
    # la corniche, puis la rotonde à deux étages
    for z, e, h, m in ((28.2, .25, .28, 'cr2'), (28.48, .55, .22, 'cr'), (28.70, .85, .34, 'cr2'), (29.04, .60, .20, 'cr')): lz(-w-e, w+e, F-e, 3.6, z, z+h, m, .05, L=3)
    LOIN or [lz(x-.13, x+.13, F-.78, F-.2, 28.46, 28.70, 'cr2', .03, L=9) for x in np.linspace(-w-.3, w+.3, 31)]
    y0 = 1.0; seg = F3(48, 28, 16); lathe(0, y0, 29.24, [(6.2, 0), (6.2, .22), (5.9, .30), (5.9, .52)], 'cr2', seg, L=9)
    for R, z, h, n in ((5.2, 29.76, 5.4, 16), (3.75, 36.0, 4.4, 12)):
        lathe(0, y0, z, [(R-.55, 0), (R-.55, h)], 'dal_v', seg, L=2, ferme=False)
        for k in range(n):
            a = 2*pi*(k+.5)/n; x, y = R*math.sin(a), y0-R*math.cos(a)
            with G.at(x, y, 0, rz=a): cannele_(0, .05, .40, z+.3, z+h-.5, 'cr2', 7); lz(-.46, .46, -.42, .30, z, z+.30, 'cr', .04, L=9); lz(-.48, .48, -.44, .30, z+h-.5, z+h-.26, 'cr', .04, L=9); boule(0, -.02, z+h+.62, .30, 'cr2', (1, 1, 1.25), F3(12, 8, 5), F3(8, 5, 3))
            b = 2*pi*k/n; q = .55*R*math.sin(pi/n)
            with G.at((R-.5)*math.sin(b), y0-(R-.5)*math.cos(b), 0, rz=b): LOIN or [lz(-q*1.5, q*1.5, -.06, .02, zz, zz+.07, 'lai2', .01, L=9) for zz in np.arange(z+.8, z+h-.5, .62)]; lz(-.045, .045, -.08, .02, z+.1, z+h-.3, 'lai2', .01, L=9)
        lathe(0, y0, z+h-.26, [(R+.30, 0), (R+.62, .14), (R+.62, .36), (R+.40, .44), (R+.40, .56), (0, .60)], 'cr2', seg, L=3)
    lathe(0, y0, 40.7, [(3.5, 0), (3.5, .25), (3.0, .32), (3.0, .62), (2.5, .70), (2.5, 1.0), (0, 1.1)], 'cr', seg, L=3)
    G.objet(N('p_rexL'))   # les trois lettres du sommet, sur leur charpente de fer, bordées d'ampoules
    for t, a in (('R', -.62), ('E', 0), ('X', .62)):
        r = 4.05
        with G.at(r*math.sin(a), y0-r*math.cos(a), 41.4, rz=a):
            lettres(t, 0, .0, 1.1, 4.0, .42, 'puce', 'LiberationSans-Bold.ttf'); lettres(t, 0, -.42, 1.16, 3.88, .05, 'rr', 'LiberationSans-Bold.ttf')
            for x in (-.95, .95): tube([(x, .10, -.6), (x, .10, 5.0)], .06, 'gr_n', F3(6, 5, 3), L=9); tube([(x, .12, 4.4), (x*.8, 1.7, -.4)], .045, 'gr_n', F3(6, 5, 3), L=9)
            for z in (.95, 3.0, 4.95): tube([(-1.2, .12, z), (1.2, .12, z)], .045, 'gr_n', F3(6, 5, 3), L=9)
            LOIN or [tube([(-.95, .10, z), (.95, .10, z+2.05)], .03, 'gr_n', 4, L=9) for z in (.95, 2.9)]
    G.objet(N('i_rexA'))
    traits = {'R': [[(-1.05, 1.35), (-1.05, 4.85)], [(-1.05, 4.85), (.35, 4.85), (.85, 4.45), (.85, 3.65), (.35, 3.2), (-1.05, 3.2)], [(.05, 3.2), (.98, 1.35)]], 'E': [[(1.0, 1.35), (-.95, 1.35), (-.95, 4.85), (1.0, 4.85)], [(-.95, 3.15), (.75, 3.15)]], 'X': [[(-1.05, 1.35), (1.05, 4.85)], [(-1.05, 4.85), (1.05, 1.35)]]}
    for t, a in (('R', -.62), ('E', 0), ('X', .62)):
        with G.at(4.05*math.sin(a), y0-4.05*math.cos(a), 41.4, rz=a):
            for L_ in traits[t]:
                for p, q in zip(L_, L_[1:]):
                    d = math.dist(p, q); n = max(1, int(d/F3(.24, .34, .6)))
                    for k in range(n): u = k/n; boule(p[0]+(q[0]-p[0])*u, -.52, p[1]+(q[1]-p[1])*u, .075 if not LOIN else .12, 'amp', nu=F3(8, 6, 4), nv=F3(5, 4, 2))
# ------------------------------------------------------------------ l'entrée d'angle et sa marquise
def porte_double(x, y, h=2.75, w=1.06):   # deux battants de laiton et de verre : cadre, barre de poussée, poignée soleil, plinthe
    for s in S2:
        a, b = sorted((x+s*.012, x+s*w)); [lz(p, p+.075, y-.05, y+.03, 0, h, 'lai', .012, L=9) for p in (a, b-.075)]; [lz(a, b, y-.05, y+.03, q, q+e, 'lai', .012, L=9) for q, e in ((0, .26), (h-.09, .09), (1.02, .05))]
        if LOIN: continue
        lz(a+.05, b-.05, y-.062, y-.05, .05, .21, 'lai2', .004, L=9); tube([(x+s*.13, y-.10, .82), (x+s*.13, y-.10, 1.62)], .020, 'lai', 8, L=9); [tube([(x+s*.13, y-.10, q), (x+s*.13, y-.02, q)], .012, 'lai', 6, L=9) for q in (.88, 1.56)]
        tube([(x+s*.10, y-.05, 1.22)]+[(x+s*(.10+.30*math.sin(t)), y-.05, 1.22+.30*math.cos(t)) for t in np.linspace(0, pi, 9)]+[(x+s*.10, y-.05, 1.22)], .010, 'lai2', 4, L=9); [tube([(x+s*.12, y-.05, 1.22), (x+s*(.12+.27*math.sin(t)), y-.05, 1.22+.27*math.cos(t))], .008, 'lai2', 4, L=9) for t in np.linspace(.3, pi-.3, 5)]
def lustre(x, y, z, r=.5):
    tube([(x, y, z), (x, y, z+1.0)], .015, 'lai', 5, L=9)
    for k, (q, h) in enumerate(((1., 0), (.72, -.16), (.42, -.32))): lathe(x, y, z+h, [(r*q, 0), (r*q+.03, .03), (r*q, .14), (r*q-.03, .03)], 'lai' if k == 0 else 'amp', F3(18, 11, 7), L=9)
def entree():
    G.objet(N('b_ssH'))   # le hall, derrière les portes : le tapis, les marches, le comptoir du contrôle, les colonnes, les lustres, les cadres
    r1 = 8.95; nappe([[(*arc(r, a), .02) for a in np.linspace(-A4, A4, F3(25, 15, 9))] for r in (9.3, 5.0)], 'mar_c', vers=(0, 0, 1), L=1.2); nappe([[(x, y, .034) for x in (-1.6, 1.6)] for y in (-5.4, -1.2)], 'tap', vers=(0, 0, 1), L=1.2); [lz(*sorted((s*1.6, s*1.68)), -5.3, -1.2, .03, .045, 'lai', .004, L=9) for s in S2]
    nappe([[(*arc(r, a), 4.35) for a in np.linspace(-A4, A4, F3(25, 15, 9))] for r in (9.3, 3.0)], 'cr2', vers=(0, 0, -1), L=1.2); lz(-6.2, 6.2, .35, .45, 0, 4.35, 'mar_r', 0, L=1.2)
    for s in S2: nappe([[(s*6.45, -2.9, z), (s*5.6, .4, z)] for z in (0, 4.35)], 'mar_c', vers=(-s, 0, 0), L=1.2)
    for k in range(4): lz(-2.6, 2.6, -1.2+.30*k, .4, .15*k, .15*(k+1), 'tap', .015, L=9); LOIN or lz(-2.6, 2.6, -1.215+.30*k, -1.19+.30*k, .15*(k+1)-.03, .15*(k+1)+.003, 'lai', .004, L=9)
    porte_double(0, .28, 2.95, 1.15); lz(-1.5, 1.5, .24, .36, 2.95+.0, 3.6, 'lai2', .02); lettres('GRANDE SALLE', 0, .235, 3.12, .26, .02, 'cr2', 'LiberationSans-Bold.ttf', 1.1)
    for s in S2:
        for x, y in ((2.95, -1.1), (4.7, -1.1)): lathe(s*x, y, 0, [(.30, 0), (.30, .18), (.22, .24), (.22, 3.5), (.34, 3.72), (.42, 4.1), (.42, 4.35)], 'mar_r', F3(20, 12, 7), L=1.2); LOIN or [lathe(s*x, y, q, [(.235, 0), (.25, .02), (.235, .05)], 'lai', 18, L=9) for q in (.26, 3.42)]
        lustre(s*3.7, -2.8, 3.35, .55); lz(*sorted((s*3.1, s*4.6)), .22, .34, 1.1, 3.1, 'lai', .03); lz(*sorted((s*3.2, s*4.5)), .20, .24, 1.2, 3.0, 'tap', .01); eventail(s*3.85, .20, 1.7, .5, .9, 'lai')
        lz(*sorted((s*3.2, s*4.9)), -2.5, -1.9, 0, 1.02, 'mar_r', .04); lz(*sorted((s*3.12, s*4.98)), -2.58, -1.82, 1.02, 1.09, 'lai', .015); lz(*sorted((s*3.7, s*4.2)), -2.35, -2.05, 1.09, 1.32, 'gr_n', .03)
    lustre(0, -3.6, 3.2, .8)
    G.objet(N('p_rexE'))   # la façade vitrée : sept doubles portes entre des piles de marbre, l'imposte, la frise
    n = 7; d = 2*A4/n
    for k in range(n+1):
        a = -A4+k*d; x, y = arc(R0, a)
        with G.at(x, y, 0, rz=a): lz(-.13, .13, -.10, .16, 0, 3.55, 'mar_r', .03, L=3); lz(-.15, .15, -.12, .16, 0, .30, 'gr_n', .02); lz(-.045, .045, -.125, -.09, .30, 3.5, 'lai', .012, L=9)
    for k in range(n):
        a = -A4+(k+.5)*d; x, y = arc(R0, a)
        with G.at(x, y, 0, rz=a):
            e = R0*math.sin(d/2)-.12; porte_double(0, .02, 2.6, e*.985); lz(-e, e, -.05, .06, 2.62, 2.74, 'lai', .015); lz(-e, e, -.05, .06, 3.40, 3.55, 'lai', .015); LOIN or [lz(x-.012, x+.012, -.03, .03, 2.74, 3.40, 'lai', .004, L=9) for x in np.linspace(-e, e, 7)[1:-1]]; lz(-e, e, -.02, .20, -.0, .04, 'lai2', .01)
    courbe_prof([(9.30, 3.55), (9.52, 3.58), (9.52, 3.70), (9.42, 3.75), (9.42, 4.35), (9.50, 4.40)], 'gr_n')
    G.objet(N('verre_rexE')); courbe_mur(9.33, .1, 3.5, 'vit2')
    G.objet(N('p_rexM'))   # la marquise courbe : le dessous à caissons et ampoules, le bandeau noir, la rive rouge à filets de laiton
    MARQ = [(9.42, 4.40), (10.15, 4.55), (10.35, 4.62), (10.35, 5.92), (10.46, 5.98), (10.46, 6.10), (10.38, 6.14), (10.38, 6.92), (10.46, 6.96), (10.46, 7.10), (10.20, 7.20), (9.2, 7.30), (5.2, 7.36)]
    for (r, z), (q, t), m in zip(MARQ, MARQ[1:], ('cr2', 'lai', 'gr_n', 'lai', 'lai', 'lai', 'rrf', 'lai', 'lai', 'rr', 'rr', 'zin')): courbe_prof([(r, z), (q, t)], m)
    lettres_arc('LE GRAND REX', 10.36, 5.02, .56, .06, 'puce', .088)
    courbe_mur(9.2, 7.2, 7.65, 'cr2')
    for k in range(5):
        with G.at(-3.4+1.7*k, -5.3, 7.33):
            lathe(0, 0, 0, [(.20, 0), (.20, .05), (.06, .08), (.06, .16)], 'gr_n', F3(14, 9, 6), L=9); [tube([(0, 0, .14), (s*.27, 0, .18), (s*.27, 0, .48)], .022, 'gr_n', F3(6, 5, 3), L=9) for s in S2]
            with G.at(0, 0, .48, rx=-.42): lathe(0, 0, -.26, [(0, 0), (.13, .02), (.20, .12), (.25, .42), (.27, .52), (.24, .52), (.21, .44)], 'gr_n2', F3(18, 11, 7), L=9); lathe(0, 0, .18, [(.22, 0), (0, .03)], 'dal_v', F3(16, 10, 6), L=9); LOIN or [lz(-.26, .26, -.004, .004, .02+q*.05, .035+q*.05, 'gr_n', .002, L=9) for q in range(3)]
    G.objet(N('i_rexM'))
    for r, z, m in ((10.43, 6.04, F3(120, 60, 24)), (10.43, 7.03, F3(120, 60, 24)), (9.98, 4.47, F3(60, 30, 12)), (9.68, 4.42, F3(60, 30, 12))):
        for a in np.linspace(-A4, A4, m): x, y = arc(r+(.05 if r > 10.1 else 0), a); boule(x, y, z-(0 if r > 10.1 else .03), .038 if not LOIN else .07, 'amp', nu=F3(8, 6, 4), nv=F3(6, 4, 2))
def lettres_arc(t, r, z, h, e, m, pas):   # des lettres posées une à une sur l'arrondi
    for i, c in enumerate(t):
        if c != ' ': a = (i-(len(t)-1)/2)*pas; x, y = arc(r, a); G.st.append((rot(a, 'z'), np.array([x, y, 0.]))); lettres(c, 0, 0, z, h, e, m, 'LiberationSans-Bold.ttf'); G.st.pop()
# ------------------------------------------------------------------ les ailes
W = 19.0
def entree_film(x):   # une double porte sous l'affiche, son cadre de laiton, ses appliques
    lz(x-1.30, x+1.30, -.02, .10, 0, 3.22, 'mar_r', .03, L=2); lz(x-1.12, x+1.12, -.05, -.015, 0, 3.02, 'gr_n2', .005, L=2); porte_double(x, -.06, 2.9, 1.08); lz(x-1.2, x+1.2, -.14, 0, 3.02, 3.20, 'lai', .02); lz(x-1.25, x+1.25, -.34, 0, -.0, .035, 'mar_c', .01)
    profil([(x-.96, 3.36), (x+.96, 3.36), (x+.96, 5.84), (x-.96, 5.84)], [(0, .0), (0, .13), (.03, .16), (.07, .13), (.075, .05)], 'lai', L=9); lz(x-.90, x+.90, -.05, 0, 3.42, 5.78, 'gr_n', .004, L=9)
    if not LOIN: tube([(x, -.10, 5.86), (x, -.34, 5.98)], .014, 'lai', 5, L=9); lathe(x, -.36, 5.90, [(.09, 0), (.05, .09), (.02, .11)], 'lai', 12, L=9)
def pile_(x): lz(x-.13, x+.13, -.16, .02, 0, 5.9, 'cr2', .03, L=3); lz(x-.16, x+.16, -.19, .02, 0, .42, 'gr_n', .02, L=9); LOIN or [lz(x-.10+k*.075, x-.075+k*.075, -.175, -.155, .6, 5.7, 'cr3', .006, L=9) for k in range(3)]
def marquise_droite(x0, x1):
    M = [(0, 6.0), (1.70, 6.02), (1.75, 5.98), (1.86, 5.98), (1.86, 6.10), (1.78, 6.14), (1.78, 6.92), (1.86, 6.96), (1.86, 7.10), (1.60, 7.20), (0, 7.30)]
    for (a, z), (b, t), m in zip(M, M[1:], ('cr2', 'lai', 'lai', 'lai', 'lai', 'rrf', 'lai', 'lai', 'rr', 'rr')): nappe([[(x, -p, q) for x in np.linspace(x0, x1, 12)] for p, q in ((a, z), (b, t))], m, vers=(0, -1 if t >= z else 0, 0 if t > z+.03 else 1 if a > b else -1), L=9)
    for x in (x0, x1): G.add([(x, -a, z) for a, z in M], [np.arange(len(M))[None], np.arange(len(M))[::-1][None]], 'rr', L=9)
def ampoules(x0, x1):
    for x in np.arange(x0+.1, x1, F3(.15, .3, .9)): [boule(x, y, z, .038 if not LOIN else .07, 'amp', nu=F3(8, 6, 4), nv=F3(6, 4, 2)) for y, z in ((-1.88, 6.04), (-1.88, 7.03))]
    for x in np.arange(x0+.2, x1, F3(.36, .6, 1.4)): boule(x, -1.0, 5.985, .038 if not LOIN else .07, 'amp', nu=F3(8, 6, 4), nv=F3(6, 4, 2))
def socle(x0, x1): lz(x0, x1, .0, .25, 0, 7.3, 'cr', 0, L=3); lz(x0, x1, -.05, .02, 0, .42, 'gr_n', .015, L=3)
def aile_b():   # le boulevard : le grand mur aveugle, son cadre, les lettres rouges ; les six portes ; le Rex Club
    G.objet(N('p_rexB')); socle(-W, W); [entree_film(-16+2.9*k) for k in range(6)]; [pile_(-17.45+2.9*k) for k in range(7)]; marquise_droite(-W+.6, 10.6)
    lz(-W, W, 0, .5, 7.2, 22.0, 'cr', 0, L=2.4); [lz(-W, W, 12.0, 16., 0, 22.0, 'cr3', 0, L=6) for _ in (0,)]; nappe([[(x, y, 21.6) for x in (-W, W)] for y in (.4, 16)], 'zin', vers=(0, 0, 1), L=6)
    for s in S2: lz(*sorted((s*(W-.3), s*W)), .4, 16., 0, 22., 'cr', 0, L=3)
    filets(-W, W, 7.9, n=4, h=.13, e=.12); filets(-W, W, 20.6, n=3, h=.13, e=.12); lz(-W-.08, W+.08, -.30, .5, 21.55, 21.85, 'cr2', .05, L=4); lz(-W-.04, W+.04, -.16, .5, 21.85, 22.35, 'cr', .05, L=4)
    x0, x1 = -14.2, 14.2; profil([(x0, 9.4), (x1, 9.4), (x1, 19.9), (x0, 19.9)], [(0, 0), (0, .16), (.16, .20), (.34, .20), (.42, .10), (.46, 0)], 'rr', L=4)
    for t, x in (('R', -8.2), ('E', 0), ('X', 8.2)): lettres(t, x, 0, 11.2, 7.0, .30, 'rr', 'LiberationSans-Bold.ttf'); lettres(t, x, -.30, 11.35, 6.7, .02, 'rrf', 'LiberationSans-Bold.ttf')
    for s in S2:   # les faisceaux de pilastres, aux deux bouts, et leur couronnement en gradins
        for k in range(4): x = s*(15.2+k*.95); lz(x-.30, x+.30, -.34+.05*k, .02, 8.9, 20.4, 'cr2', .05, L=3); lathe(x, -.02, 20.0, [(.30, 0), (.30, .4), (0, .45)], 'cr2', F3(12, 8, 5), L=9)
        gradins(*sorted((s*14.6, s*W)), -.1, 1.8, 22.3, 1.8, 'cr', 4, .35)
    # la haute enseigne en drapeau, au bout
    lz(18.0, 18.35, -2.0, -.30, 9.2, 21.4, 'rr', .04, L=3); [lz(17.95, 18.40, -2.05+e, -2.0+e+.03, 9.15, 21.45, 'lai', .01, L=4) for e in (0, 1.70)]; [tube([(18.17, -.32, z), (18.17, .05, z)], .06, 'gr_n', F3(8, 5, 4), L=9) for z in (10.2, 15.3, 20.4)]
    for k, t in enumerate('REX'):
        for s in S2:
            with G.at(18.175+s*.175, -1.15, 0, rz=s*pi/2): lettres(t, 0, 0, 17.8-3.7*k, 2.7, .05, 'cr2', 'LiberationSans-Bold.ttf')
    G.objet(N('p_rexC')); X = 14.6   # le Rex Club : la casquette, les soleils, l'entrée laquée, la grille à losanges
    lz(X-4., X+4., -3.0, 0, 3.75, 5.65, 'gr_n', .04, L=3); lz(X-3.9, X+3.9, -2.9, -.05, 3.72, 3.76, 'org', .004, L=2); lz(X-3.96, X+3.96, -3.04, -2.99, 3.83, 5.57, 'rr', .01, L=3); [lz(X-4.02, X+4.02, -3.06, -2.98, z, z+.07, 'alu', .01, L=4) for z in (3.74, 5.60)]
    lettres('REX CLUB', X, -3.04, 4.22, .98, .10, 'tur', 'LiberationSans-Bold.ttf', 1.02)
    for s in S2:
        with G.at(X+s*4.0, -1.5, 4.7, rz=s*pi/2):
            n = F3(36, 24, 12); [tube([(a*math.sin(t), -.04, a*math.cos(t)), (b*math.sin(t), -.04, b*math.cos(t))], .022, 'tur', F3(5, 4, 3), L=9) for t, a, b in ((2*pi*k/n, .34+.04*(k % 2), .72+.07*(k % 3)) for k in range(n))]; lettres('rex', 0, -.03, -.10, .24, .03, 'tur', 'LiberationSans-Bold.ttf')
    lz(X-3.9, X+3.9, -.06, .02, 0, 3.75, 'org', .01, L=2); lz(X-2.6, X-.9, -.12, -.04, 0, 2.6, 'gr_n', .03); porte_double(X-1.75, -.13, 2.5, .80); [lz(X-1.75+s*.95-.08, X-1.75+s*.95+.08, -.45, 0, 0, 3.75, 'org', .03) for s in S2]
    lz(X+.2, X+3.6, -.10, -.05, 0, 3.2, 'gr_n2', .01)
    if not LOIN: q = .28; [tube([(X+.2+a*q, -.13, b*q), (X+.2+(a+1)*q, -.13, (b+1 if (a+b) % 2 else b-1)*q if True else 0)], .010, 'alu', 4, L=9) for a in range(12) for b in range(1, 11)]
    lz(X+.1, X+3.7, -.20, 0, 3.2, 3.5, 'gr_n', .02)
    G.objet(N('i_rexB')); ampoules(-W+.6, 10.6); [boule(X-3.4+a*.62, -2.6+b*.6, 3.70, .05, 'amp', nu=F3(8, 6, 4), nv=F3(6, 4, 2)) for a in range(12) for b in range(4)]
def fen_bande(x, z, w, h, n):   # une fenêtre métallique à petits bois, dans son cadre en saillie
    profil([(x-w, z), (x+w, z), (x+w, z+h), (x-w, z+h)], [(0, -.12), (0, .10), (-.14, .10), (-.14, 0)], 'cr2', L=9); lz(x-w, x+w, .07, .10, z, z+h, 'vit', 0, L=3); [lz(p-.025, p+.025, .02, .08, z, z+h, 'gr_n2', .006, L=9) for p in np.linspace(x-w, x+w, n+1)]; [lz(x-w, x+w, .02, .08, z+h*q-.02, z+h*q+.02, 'gr_n2', .006, L=9) for q in (0.01, .33, .66, .99)]; lz(x-w-.2, x+w+.2, -.24, .04, z-.16, z, 'cr2', .03, L=9)
def aile_r():   # la rue Poissonnière : les bandes de fenêtres, l'auvent à ailettes, les gradins
    G.objet(N('p_rexR')); socle(-W, W); [entree_film(14-2.9*k) for k in range(6)]; [pile_(15.45-2.9*k) for k in range(7)]; marquise_droite(-3.4, W+.4)
    trous = []; [trous.append((x, 8.6, .80, 1.75)) for x in (6.6, 9.0, 11.4)]; [trous.append((x, z, 2.1, 1.7)) for x in (-15.6, -10.2, -4.8) for z in (8.6, 11.9, 15.2)]
    X = sorted({-W, W, *[t[0]+s*t[2] for t in trous for s in S2]}); Z = sorted({7.2, 20., *[t[1] for t in trous], *[t[1]+t[3] for t in trous]})
    for a, b in zip(X, X[1:]):
        for c, d in zip(Z, Z[1:]):
            if not any(abs((a+b)/2-t[0]) < t[2] and t[1] < (c+d)/2 < t[1]+t[3] for t in trous): nappe([[(a, 0, z), (b, 0, z)] for z in (c, d)], 'cr', vers=(0, -1, 0), L=2.4)
    for x, z, w, h in trous: fen_bande(x, z, w, h, 2 if w < 1 else 6)
    lz(-W, W, .12, 16, 0, 19.9, 'cr3', 0, L=5); nappe([[(x, y, 19.95) for x in (-W, W)] for y in (0, 16)], 'zin', vers=(0, 0, 1), L=6)
    for x in (-18.3, -12.9, -7.5, -2.1): lz(x-.34, x+.34, -.28, .02, 7.9, 18.6, 'cr2', .05, L=3); lathe(x, -.02, 18.6, [(.34, 0), (.30, .3), (0, .4)], 'cr2', F3(12, 8, 5), L=9)
    filets(-W, W, 7.6, n=3, h=.10, e=.10); filets(-W, W, 18.0, n=3, h=.12, e=.11)
    x0, x1, p, z0, z1 = 5.2, 12.8, 2.0, 12.5, 14.6; G.add([(x0, 0, z0), (x0, -p, z1-.4), (x0, -p, z1), (x0, 0, z1), (x1, 0, z0), (x1, -p, z1-.4), (x1, -p, z1), (x1, 0, z1)], [np.array([[0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 2, 1, 0][::1], [4, 7, 6, 5]])], 'cr', L=3, dehors=True)
    for x in np.linspace(x0+.25, x1-.25, 9): G.add([(x+s*.08, y, z) for s in S2 for y, z in ((0, z0-.4), (-p-.12, z1-.62), (-p-.12, z1+.22), (0, z1+.22))], [np.array([[0, 1, 2, 3], [4, 7, 6, 5], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3]])], 'cr2', L=3, dehors=True)
    for z, e, h, m in ((19.4, .22, .25, 'cr2'), (19.65, .12, .5, 'cr')): lz(-W-.05, W+.05, -e, .4, z, z+h, m, .04, L=4)
    gradins(-6., W, .8, 9., 20., 3.6, 'cr', 4, .9); gradins(4.6, 13.4, .0, 2.2, 20.1, 1.6, 'cr2', 3, .5)
    for x, y, w, h in ((-14, 6, 1.4, 1.6), (-9.5, 9, 1., 2.2)): lz(x-w, x+w, y-w, y+w, 19.9, 19.9+h, 'zin', .04, L=3); LOIN or [lz(x-w-.02, x+w+.02, y-w-.03, y-w+.02, 20.1+k*.2, 20.18+k*.2, 'gr_n2', .01, L=9) for k in range(int(h/.2)-2)]
    G.objet(N('i_rexR')); ampoules(-3.4, W+.4)
def rex(): tour_(); entree(); aile_b(); aile_r()
LAMPES['b_ssH'] = [(0, -3.6, 2.6), (-3.7, -2.8, 2.7), (3.7, -2.8, 2.7)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'rex').split(',')]
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]   # (seulement les couleurs employées)
if __name__ == '__main__': finition('rex', sols={n: None for n in G.objs}, vu=('verre_rexE', 'i_rexA', 'i_rexM', 'i_rexB', 'i_rexR'), r_l=.06, clair=.14)

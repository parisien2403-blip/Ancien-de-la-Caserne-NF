# Le Corbier, les terrasses : la véranda du Yéti, la pergola de la Picoraille, la tonnelle, et le petit chalet de la Fontaine de l'Ours
#   python corbier_yeti.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_piscine.py').read().split('\ndef bassin():')[0])
for n, c, k in (('laq', '#f2f2ee', {}), ('nuitb', '#1d2c62', {}), ('bleup', '#1f4fb0', {}), ('madr', '#a4653c', dict(tex='bardage', ech=2.0)), ('madf', '#6d3d22', dict(tex='bardage', ech=2.0)), ('pierre', '#d8cfba', dict(tex='taille', ech=.9)), ('voilg', '#b4b5b2', {}), ('ardo', '#1d2421', {}), ('craie', '#f0eee4', {}), ('craij', '#f2cf5a', {})): mat(n, c, **k)
_s = open(os.path.dirname(os.path.abspath(__file__))+'/corbier_piscine.py').read(); exec(_s[_s.index('def toitb('):_s.index('\ndef jeux():')])   # (le toit de bardeaux, le même qu'à la piscine)
_s = open(os.path.dirname(os.path.abspath(__file__))+'/corbier_promenade.py').read(); exec(_s[_s.index('def fleur('):_s.index('\ndef mobilier():')])   # (les fleurs et les feuilles)
SB, SEI = 'LiberationSans-Bold.ttf', 'LiberationSerif-BoldItalic.ttf'
def lambrequin(w, y, z, h, m, k=9, m2='blanc_'):   # la toile à festons, son galon
    P = 3 if LOIN else 9; X = [(-w+2*w*(i+t)/k, t) for i in range(k) for t in np.linspace(0, 1, P)]
    for s in S2: nappe([[(x, y+s*.004-.012*math.sin(t*pi), zz) for x, t in X] for zz in (z,)]+[[(x, y+s*.004-.02*math.sin(t*pi), z-h-.07*math.sqrt(max(0, 1-(2*t-1)**2))) for x, t in X]], m, vers=(0, s, 0), L=9)
    LOIN or nappe([[(x, y-.012-.02*math.sin(t*pi), z-h-dz-.07*math.sqrt(max(0, 1-(2*t-1)**2))) for x, t in X] for dz in (-.035, -.015)], m2, vers=(0, -1, 0), L=9)
def poteau(x, y, h, r=.055, m='laq'): lz(x-r, x+r, y-r, y+r, 0, h, m, .012, L=9); lz(x-r-.05, x+r+.05, y-r-.05, y+r+.05, 0, .018, 'ac', .004, L=9); LOIN or [boule(x+a*(r+.028), y+b*(r+.028), .024, .013, 'ac', (1, 1, .6), 6, 4) for a in S2 for b in S2]
def veranda():   # une travée de 3,6 m : le mur est à y = 0, la façade vitrée à y = -6,2
    w, D = 1.8, 6.2; pente = lambda y: 2.72+(y+D)*.085
    G.objet(N('p_ver')); poteau(-w, -D, 2.62); lz(-w, w, -D-.06, -D+.06, 2.58, 2.74, 'laq', .012, L=9); lz(-w, w, -D-.16, -D-.06, 2.68, 2.76, 'laq', .02, L=9); lz(-w, w, -D-.03, -D+.03, .10, .62, 'laq', .01, L=9); lz(-w, w, -D-.05, -D+.05, .62, .68, 'laq', .012, L=9)
    LOIN or [lz(-w+.10+i*1.16, -w+1.18+i*1.16, -D-.045, -D-.03, .16, .56, 'laq', .012, L=9) for i in range(3)]
    for x in (-w, -.6, .6): tube([(x, -D, pente(-D)+.02), (x, 0, pente(0)+.02)], .038, 'laq', 4, L=9)
    for x in (-.6, .6): lz(x-.025, x+.025, -D-.025, -D+.025, .66, 2.6, 'laq', .006, L=9)
    [lz(-w, w, y-.03, y+.03, pente(y)-.05, pente(y)+.02, 'laq', .006, L=9) for y in (-4.1, -2.05, -.05)]; tube([(-w, -D+.1, .66), (-w, 0, .66)], .001, 'laq', 3) if False else None
    G.objet(N('verre_ver')); [lz(a+.03, b-.03, -D-.004, -D+.004, .69, 2.57, 'toi_', 0, L=9) for a, b in ((-w, -.6), (-.6, .6), (.6, w))]
    G.objet(N('verre_vert')); nappe([[(x, y, pente(y)+.06) for x in (-w, w)] for y in (-D-.12, 0)], 'toi_', vers=(0, 0, 1), L=9); nappe([[(x, y, pente(y)+.055) for x in (-w, w)] for y in (-D-.12, 0)], 'toi_', vers=(0, 0, -1), L=9)
    G.objet(N('p_verb'))   # le bout : le poteau d'angle, le bas plein, les montants (façade tournée vers +x)
    poteau(0, -D, 2.62); [lz(-.03, .03, y-.03, y+.03, .1, pente(y), 'laq', .008, L=9) for y in (-4.1, -2.05, -.05)]; lz(-.03, .03, -D, 0, .10, .62, 'laq', .01, L=9); lz(-.05, .05, -D, 0, .62, .68, 'laq', .012, L=9); tube([(0, -D, pente(-D)), (0, 0, pente(0))], .045, 'laq', 4, L=9)
    G.objet(N('p_vpot')); poteau(0, 0, 2.72, .058)   # le dernier poteau d'une rangée
    G.objet(N('p_lamy')); lambrequin(w, -D-.18, 2.70, .30, 'rouge_', 10); lz(-w, w, -D-.20, -D-.14, 2.69, 2.73, 'laq', .01, L=9); lettres('LE YÉTI', 0, -D-.205, 2.475, .19, .008, 'blanc_', SB)
    LOIN or [flocon_(s*1.05, -D-.21, 2.545, .085) for s in S2]
def flocon_(x, y, z, r):
    for a in np.arange(0, 3.1, pi/3): c, s = math.cos(a), math.sin(a); tube([(x-r*c, y, z-r*s), (x+r*c, y, z+r*s)], .008, 'blanc_', 4, L=9)
def pergola():   # une travée de 2,9 m, 5,7 m de profondeur ; les lames orientables, le lambrequin bleu
    w, D = 1.45, 5.7; Z = lambda y: 2.86-y*.0-(-y)*.030
    G.objet(N('p_perg')); poteau(-w, -D, 2.68, .06); lz(-w, w, -D-.07, -D+.07, 2.66, 2.84, 'laq', .014, L=9); lz(-w, w, -.10, 0, 2.86, 3.02, 'laq', .012, L=9)
    G.add([(-w-.045, -D, 2.72), (-w+.045, -D, 2.72), (-w+.045, 0, 2.88), (-w-.045, 0, 2.88), (-w-.045, -D, 2.88), (-w+.045, -D, 2.88), (-w+.045, 0, 3.04), (-w-.045, 0, 3.04)], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7], [3, 2, 1, 0]])], 'laq', L=9, ang=20, dehors=True)
    if not LOIN: tube([(-w, -D, 2.1), (-w+.55, -D, 2.66)], .03, 'laq', 6, L=9); tube([(w, -D, 2.1), (w-.55, -D, 2.66)], .03, 'laq', 6, L=9)
    n = 11 if LOIN else 27
    for i in range(n): y = -D+.18+i*(D-.32)/(n-1); z = 2.96+(y+D)/D*.16; q = .085 if not LOIN else .18; G.add([(-w+.05, y-q, z-.035), (w-.05, y-q, z-.035), (w-.05, y+q, z+.035), (-w+.05, y+q, z+.035), (-w+.05, y-q, z-.022), (w-.05, y-q, z-.022), (w-.05, y+q, z+.048), (-w+.05, y+q, z+.048)], [np.array([[3, 2, 1, 0], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]])], 'laq', L=9, ang=20, dehors=True)
    G.objet(N('p_lamb')); lambrequin(w, -D-.10, 2.86, .36, 'bleup', 8)
    for i, t in enumerate(('BAR', 'PIZZERIA', 'RESTAURANT', 'LA PICORAILLE')): G.objet(N(f'p_lb{i}')); lettres(t, 0, -D-.128, 2.575, (.24, .24, .24, .22)[i], .010, 'blanc_', SB)
    G.objet(N('p_guir'))   # un rang de guirlande guinguette : le fil, les douilles (les ampoules à part)
    cat = lambda t: -.20*4*t*(1-t); X = np.linspace(0, 1, F_(13, 7)); tube([(-w+2*w*t, 0, cat(t)) for t in X], .007, 'nrm', 4, L=9); [lathe(-w+2*w*t, 0, cat(t)-.075, [(.018, 0), (.022, .03), (.014, .06)], 'nrm', 6, L=9) for t in (.1, .3, .5, .7, .9)]
    G.objet(N('lum_guir')); [boule(-w+2*w*t, 0, cat(t)-.11, .045, 'lampe_', nu=9, nv=6) for t in (.1, .3, .5, .7, .9)]
    G.objet(N('p_tonn'))   # la tonnelle bleu nuit : quatre poteaux, le toit qui se creuse, son petit chapeau
    [poteau(a*1.4, b*1.4, 2.25, .035) for a in S2 for b in S2]; f = lambda t: 2.22+.95*(1-t)**1.0-.10*math.sin(pi*t); nt = F_(9, 4)
    for k in range(4):
        with G.at(0, 0, 0, rz=k*pi/2):
            for s in S2: nappe([[(1.55*t*u, -1.55*t+(.0), f(t)-.05*math.sin(t*pi)*(1-u*u)+s*.004) for u in np.linspace(-1, 1, nt)] for t in np.linspace(.12, 1, nt)], 'nuitb', vers=(0, 0, s), L=9)
            lambrequin(1.55, -1.555, 2.225, .20, 'nuitb', 8); lz(-1.4, 1.4, -1.43, -1.37, 2.16, 2.22, 'laq', .008, L=9); nappe([[(.32*t*u, -.32*t, 3.32-.20*t) for u in (-1, 0, 1)] for t in (.02, .5, 1)], 'nuitb', vers=(0, -.3, 1), L=9)
    boule(0, 0, 3.36, .05, 'laiton', nu=10, nv=7)
def chalet():   # le chalet bas : une travée de 2,425 m, 3,1 m de haut ; la pierre, les madriers, la fenêtre et ses volets
    w = 1.2125; H = 3.1
    def socle(a, b):
        if LOIN: lz(a, b, -.06, .2, 0, 1.0, 'pierre', 0, L=.9)
        else:
            g = np.random.default_rng(int((a+3)*97)); z = 0
            for j, h in enumerate((.22, .19, .24, .18, .17)):
                x = a
                while x < b-.02:
                    l = min(g.uniform(.24, .52), b-x); l = b-x if b-x-l < .14 else l; e = g.uniform(0, .03); lz(x+.006, x+l-.006, -.085+e, .1, z+.006, z+h-.006, 'pierre', .022, L=.9); x += l
                z += h
            nappe([[(x, -.045, zz) for x in (a, b)] for zz in (0, 1.0)], 'bet2', vers=(0, -1, 0), L=9)
        lz(a, b, -.13, .1, 1.0, 1.06, 'margp', .015, L=1.1)
    def rondins(a, b, z0, z1, m='madr'):
        n = max(1, round((z1-z0)/.17)); h = (z1-z0)/n
        for i in range(n):
            z = z0+(i+.5)*h
            if LOIN and i % 2: continue
            hh = h*(2 if LOIN else 1); K = np.linspace(-pi/2, pi/2, F_(7, 3)); zc = z+(h/2 if LOIN else 0); lisse_(a, b, zc, hh, K, m)
    def lisse_(a, b, zc, hh, K, m):   # un demi-rondin : le fil du bois court le long (la planche peinte est debout : on la couche)
        n = len(K); V = [(x, -.02-.075*math.cos(t), zc+hh/2*math.sin(t)) for t in K for x in (a, b)]; o = NR.uniform(0, 1); c = .10*NR.integers(0, 9); G.add(V, [np.array([[2*i, 2*i+1, 2*i+3, 2*i+2] for i in range(n-1)])], m, uv=[(c+.075*i/(n-1), o+(x-a)/2.) for i in range(n) for x in (a, b)], L=9, ang=80)
    def cadre(a, b, z0, z1, e=.08): profil([(a, z0), (b, z0), (b, z1), (a, z1)], [(0, .0), (0, .13), (e*.25, .15), (e, .13), (e, 0)], 'melf', L=9)
    a, b, z0, z1 = -.62, .62, 1.28, 2.55
    G.objet(N('p_cfen')); socle(-w, w); rondins(-w, a, 1.06, H); rondins(b, w, 1.06, H); rondins(a, b, 1.06, z0); rondins(a, b, z1, H); cadre(a-.04, b+.04, z0-.03, z1+.03); lz(-.03, .03, -.06, 0, z0, z1, 'mel', .008, L=9); lz(a, b, -.05, 0, 2.05, 2.10, 'mel', .008, L=9)
    for s in S2:   # les volets de planches, leur Z, le petit cœur découpé
        x0, x1 = sorted((s*.68, s*1.14)); lames(x0, x1, -.145, -.11, z0-.02, z1+.02, 'fl8', 1 if LOIN else 4, .006, 7)
        if not LOIN: [lz(x0+.02, x1-.02, -.17, -.145, z, z+.075, 'potrf', .008, L=9) for z in (z0+.14, z1-.22)]; tube([(x0+.05, -.155, z0+.22), (x1-.05, -.155, z1-.24)], .034, 'potrf', 4, L=9)
        LOIN or [boule((x0+x1)/2+q*.026, -.147, z1-.09, .034, 'blanc_', (1, .25, 1), 8, 5) for q in S2]+[G.add([((x0+x1)/2-.055, -.155, z1-.10), ((x0+x1)/2+.055, -.155, z1-.10), ((x0+x1)/2, -.155, z1-.165)], [np.array([[2, 1, 0]]), np.array([[0, 1, 2]])], 'blanc_', L=9)]
    g = np.random.default_rng(8); lz(-.60, .60, -.36, -.14, 1.07, 1.25, 'banb', .014, L=.6); lz(-.57, .57, -.33, -.17, 1.18, 1.24, 'terreau', 0, L=9)
    for i in range(14 if LOIN else 44): x, y = g.uniform(-.55, .55), -.25+g.uniform(-.09, .07); z = 1.29+g.uniform(0, .13); feuil(x, y, z-.03, .085, g, 3); fleur(x, y, z+.02, .058, ('fl8', 'fl1', 'fl8', 'blanc_')[i % 4], g)
    LOIN or [lisr([(x, -.35, 1.24), (x+.02, -.42, 1.17), (x+.03, -.43, 1.02)], [.014, .010, .004], 'vrt', 4, 3) for x in np.linspace(-.52, .5, 7)]
    G.objet(N('b_cfen'))   # derrière la vitre : la salle chaude, les rideaux à carreaux relevés, la suspension
    y = .62; nappe([[(x, y, z) for x in (a-.3, b+.3)] for z in (z0-.3, z1+.1)], 'pinf', vers=(0, -1, 0), L=9); LOIN or [lz(x, x+.008, y-.01, y, z0-.3, z1+.1, 'melc', 0, L=9) for x in np.arange(a-.2, b+.3, .16)]
    [nappe([[(s*q, zy, z) for zy in (0.02, y)] for z in (z0-.3, z1+.1)], 'pin', vers=(-s, 0, 0), L=9) for s, q in ((-1, .66), (1, .66))]; nappe([[(x, zy, z0-.02) for x in (a-.05, b+.05)] for zy in (0, y)], 'melc', vers=(0, 0, 1), L=9); nappe([[(x, zy, z1+.05) for x in (a-.05, b+.05)] for zy in (0, y)], 'pin', vers=(0, 0, -1), L=9)
    for s in S2:
        k = 4 if LOIN else 14; nappe([[(s*(.60-(.42-.26*min(1, max(0, (z1-z)/.8)))*t), .05+.018*math.sin(t*20), z) for t in np.linspace(0, 1, k)] for z in np.linspace(z1, z0, F_(7, 3))], 'fl8', vers=(0, -1, 0), L=9)
        LOIN or [nappe([[(s*(.60-(.42-.26*min(1, max(0, (z1-z)/.8)))*t), .042+.018*math.sin(t*20), z-dz) for t in np.linspace(0, 1, k)] for dz in (0, .022)], 'blanc_', vers=(0, -1, 0), L=9) for z in np.arange(z1-.12, z0+.05, -.16)]
    nappe([[(x, .035+.012*math.sin(x*30), z) for x in np.linspace(-.6, .6, F_(25, 5))] for z in (z1, z1-.20)], 'fl8', vers=(0, -1, 0), L=9); lathe(0, .38, 2.12, [(.17, 0), (.07, .13), (.02, .16)], 'fl8', 14, L=9, ferme=False); boule(0, .38, 2.13, .06, 'lampe_', nu=9, nv=6); tube([(0, .38, 2.28), (0, .38, z1+.05)], .007, 'nr', 4, L=9)
    LOIN or (lz(-.28, .28, y-.02, y, 1.62, 2.0, 'melf', .01, L=9), [lathe(x, .42, z0-.02, [(.045, 0), (.055, .09), (.04, .10)], m, 9, L=9) for x, m in ((-.42, 'or_'), (.40, 'or_'))]); LAMPES[G.cur] = [(0, .30, 2.05, .5, .2), (0, -.4, 1.9, .10, .3)]
    G.objet(N('verre_cfen')); lz(a+.03, b-.03, -.03, -.024, z0+.03, z1-.03, 'toi_', 0, L=9)
    G.objet(N('p_cmur')); socle(-w, w); rondins(-w, w, 1.06, H)
    G.objet(N('p_cpor')); socle(-w, -.56); socle(.56, w); rondins(-w, -.52, 1.06, H); rondins(.52, w, 1.06, H); rondins(-.52, .52, 2.24, H); cadre(-.56, .56, 0, 2.26, .10); lames(-.47, .47, -.05, .0, .04, 2.16, 'madf', 2 if LOIN else 6, .006, 9)
    [lz(-.45, .45, -.08, -.05, z, z+.10, 'melf', .01, L=9) for z in (.30, 1.05)]; lz(-.30, .30, -.075, -.045, 1.32, 1.98, 'melf', .012, L=9); nappe([[(x, -.078, z) for x in (-.26, .26)] for z in (1.36, 1.94)], 'lampe_', vers=(0, -1, 0), L=9); lz(-.012, .012, -.085, -.078, 1.36, 1.94, 'melf', .003, L=9); lz(-.26, .26, -.085, -.078, 1.63, 1.655, 'melf', .003, L=9)
    LOIN or (tube([(.38, -.06, .95), (.38, -.13, .98), (.38, -.13, 1.20), (.38, -.06, 1.23)], .014, 'fonte', 6, L=9), [lz(-.47, -.12, -.09, -.08, z, z+.03, 'fonte', .003, L=9) for z in (.335, 1.085)]); lz(-.6, .6, -.42, .0, 0, .05, 'margp', .015, L=1.1)
    G.objet(N('p_cang'))   # l'angle : les bouts de madriers croisés, coupés à longueurs inégales
    n = round((H-1.06)/.17); h = (H-1.06)/n; g = np.random.default_rng(6)
    for i in range(n): z = 1.06+(i+.5)*h; e = .16+g.uniform(0, .08); (tube([(-e, 0, z), (.1, 0, z)], h*.52, 'madr', F_(10, 5), L=2), tube([(0, -e, z+.03), (0, .1, z+.03)], h*.5, 'madf', F_(10, 5), L=2)) if not LOIN or i % 2 else None
    lz(-.09, .1, -.09, .1, 0, 1.06, 'pierre', .03, L=.9)
    G.objet(N('p_ctoit'))   # deux mètres et demi de toit de tôle nervurée (il monte vers +y) : les chevrons, la rive, le chéneau, l'arrêt de neige
    y0, y1 = -2.35, 8.3; zt = lambda y: 3.12+(y+.0)*.085; w2 = w+.002
    G.add([(-w2, y0, zt(y0)), (w2, y0, zt(y0)), (w2, y1, zt(y1)), (-w2, y1, zt(y1)), (-w2, y0, zt(y0)+.05), (w2, y0, zt(y0)+.05), (w2, y1, zt(y1)+.05), (-w2, y1, zt(y1)+.05)], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6]])], 'tole', L=3, ang=20, dehors=True); nappe([[(x, y, zt(y)-.002) for x in (-w2, w2)] for y in (y0, .1)], 'pin', vers=(0, 0, -1), L=.6)
    LOIN or [tube([(x, y0, zt(y0)+.055), (x, y1, zt(y1)+.055)], .022, 'tole', 4, L=9) for x in np.arange(-w+.2, w, .404)]
    [tube([(x, y0+.06, zt(y0)-.07), (x, .1, zt(.1)-.07)], .062, 'melf', 4, L=9) for x in ((0,) if LOIN else (-w+.3, -.3, .3, w-.3))]; lz(-w2, w2, y0-.03, y0+.02, zt(y0)-.16, zt(y0)+.06, 'mel', .01, L=9); LOIN or (lisr([(-w2, y0-.09, zt(y0)-.02), (w2, y0-.09, zt(y0)-.02)], .055, 'zinc_', 8, 1), [tube([(-w2, y0+.75, zt(y0+.75)+z), (w2, y0+.75, zt(y0+.75)+z)], .014, 'ac', 5, L=9) for z in (.13, .21)], [lz(x-.012, x+.012, y0+.72, y0+.78, zt(y0+.75)+.04, zt(y0+.75)+.23, 'ac', .003, L=9) for x in (-.8, 0, .8)])
    G.objet(N('p_crive')); G.add([(x, y, zt(y)+z) for x in (-.03, .03) for y, z in ((y0, -.18), (y0, .08), (y1, .08), (y1, -.18))], [np.array([[0, 1, 2, 3], [7, 6, 5, 4]]), np.array([[i, i+4, (i+1) % 4+4, (i+1) % 4] for i in range(4)])], 'mel', L=9, ang=20, dehors=True)
    G.objet(N('p_cpig'))   # le petit triangle sous le toit, au bout (façade vers -x) : 7,6 m de long
    nappe([[(0, y, z) for z in (3.05, max(3.06, zt(y)))] for y in np.linspace(0, 7.6, 5)], 'madf', vers=(-1, 0, 0), L=2)
    G.objet(N('p_chch')); lz(-.42, .42, -.36, .36, -.6, 1.15, 'pierre', .03, L=.9); lz(-.50, .50, -.44, .44, 1.15, 1.25, 'margp', .02, L=1.1); [lz(a_*.36-.06, a_*.36+.06, b_*.30-.06, b_*.30+.06, 1.25, 1.48, 'pierre', .01, L=.9) for a_ in S2 for b_ in S2]; lz(-.52, .52, -.46, .46, 1.48, 1.56, 'tole', .02, L=9)
def petits():
    G.objet(N('p_voile'))   # la voile d'ombrage : 2,9 m sur 9, tendue en selle, ses mâts et ses câbles
    f = lambda u, v: (-1.45+2.9*u, -4.4+8.8*v, 2.55+.55*u+.30*(2*v-1)**2*(1-u)-.10*math.sin(pi*u)-.16*math.sin(pi*v))
    pin_ = lambda u, v: (lambda p: (p[0]+(.16*math.sin(pi*v) if u < .01 else -.10*math.sin(pi*v) if u > .99 else 0), p[1]+(.18*math.sin(pi*u) if v < .01 else -.18*math.sin(pi*u) if v > .99 else 0), p[2]))(f(u, v))
    U, V_ = np.linspace(0, 1, F_(9, 4)), np.linspace(0, 1, F_(17, 7)); [nappe([[(lambda p: (p[0], p[1], p[2]+s*.004))(pin_(u, v)) for u in U] for v in V_], 'voilg', vers=(0, 0, s), L=9) for s in S2]
    for v in (0, 1): p = f(0, v); tube([(-1.5, p[1]*1.02, 0), (-1.5, p[1]*1.02, 2.98)], .045, 'ac', F_(10, 6), L=9); tube([(-1.5, p[1]*1.02, 2.93), p], .008, 'ac', 4, L=9); lathe(-1.5, p[1]*1.02, 2.98, [(.05, 0), (.05, .01), (0, .03)], 'ac', 9, L=9); lathe(-1.5, p[1]*1.02, 0, [(.11, 0), (.10, .015), (.045, .02)], 'ac', 10, L=9)
    G.objet(N('p_ard'))   # l'ardoise du trottoir, écrite à la craie
    for s in S2:
        with G.at(0, 0, 0, rz=0 if s < 0 else pi):
            G.add([(-.30, -.24, .02), (.30, -.24, .02), (.30, -.03, 1.02), (-.30, -.03, 1.02), (-.30, -.215, .02), (.30, -.215, .02), (.30, -.005, 1.02), (-.30, -.005, 1.02)], [np.array([[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [3, 2, 6, 7], [0, 3, 7, 4], [1, 5, 6, 2]])], 'ardo', L=9, ang=20, dehors=True)
            for A, B in (((-.31, .0), (-.31, 1.05)), ((.31, .0), (.31, 1.05)), ((-.31, .06), (.31, .06)), ((-.31, 1.0), (.31, 1.0))): tube([(A[0], -.245+A[1]*.21, A[1]), (B[0], -.245+B[1]*.21, B[1])], .024, 'melc', 4, L=9)
            if not LOIN:
                for t, z, h, m in (("La Fontaine", .87, .072, 'craij'), ("de l'Ours", .785, .072, 'craij'), ('Crêpes  15 F', .655, .050, 'craie'), ('Omelette  28 F', .57, .050, 'craie'), ('Croque  22 F', .485, .050, 'craie'), ('Tartiflette  45 F', .40, .050, 'craie'), ('Vin chaud  12 F', .315, .050, 'craie'), ('Bon appétit !', .18, .062, 'craij')): lettres(t, 0, -.251+z*.21, z, h, .002, m, SEI)
    G.objet(N('p_menu'))   # le menu dans sa vitrine à petit toit
    [lz(s*.33-.045, s*.33+.045, -.045, .045, 0, 2.02, 'banbf', .012, L=9) for s in S2]; lz(-.30, .30, -.03, .05, 1.12, 1.92, 'banb', .01, L=.6); profil([(-.30, 1.12), (.30, 1.12), (.30, 1.92), (-.30, 1.92)], [(0, .03), (0, .07), (.04, .07), (.05, .03)], 'melf', L=9); nappe([[(x, -.034, z) for x in (-.25, .25)] for z in (1.17, 1.87)], 'crem_', vers=(0, -1, 0), L=9)
    if not LOIN:
        lettres('MENU', 0, -.036, 1.76, .075, .002, 'fl8', 'LiberationSerif-Bold.ttf')
        for i, t in enumerate(('Croûte au fromage  42 F', 'Fondue savoyarde  68 F', 'Diots, polenta  52 F', 'Tarte aux myrtilles  24 F', 'Café, génépi  18 F')): lettres(t, 0, -.036, 1.66-i*.085, .034, .0015, 'nrm', SEI)
    toitb(.52, .30, 2.0, .26)
    G.objet(N('p_crep'))   # l'enseigne CRÊPES, en planche découpée, sur sa potence
    lz(-.78, .78, -.05, .0, -.21, .21, 'banb', .03, L=.6); profil([(-.74, -.17), (.74, -.17), (.74, .17), (-.74, .17)], [(0, .05), (0, .062), (.02, .062), (.03, .05)], 'potr', L=9); lettres('CRÊPES', 0, -.055, -.095, .22, .02, 'jfl', 'LiberationSerif-Bold.ttf'); [tube([(s*.55, -.02, .20), (s*.55, -.02, .42)], .010, 'fonte', 5, L=9) for s in S2]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; veranda(); pergola(); chalet(); petits()
tout(False); tout(True)
VU = [n for n in G.objs if n.startswith(('verre', 'lum_', 'p_lamb', 'p_lamy', 'p_lb', 'p_guir', 'p_voile'))]
finition('yeti', sols={n: (0. if n.startswith(('p_ver', 'p_vpot', 'p_perg', 'p_tonn', 'p_cfen', 'p_cmur', 'p_cpor', 'p_cang', 'p_ard', 'p_menu')) else None) for n in G.objs}, vu=VU, r_l=.05, clair=.14)

# Les immeubles parisiens, travée par travée : chaque étage, chaque balcon, chaque devanture est un morceau que le jeu répète ; deux finesses (près / loin)
#   python haussmann.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y vers l'intérieur (0 = le nu de la façade), z en haut
import sys, os, pickle, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sculpt; from sculpt import *; from sculpt import _maillage
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 32; MOB = 'leger' in sys.argv; t0 = time.time(); S2 = (-1, 1); R_ = np.random.default_rng(7)
P, HE, HR, W, Z0, Z1 = 2.625, 3.15, 4.4, .60, .30, 2.60   # la travée, l'étage, le rez-de-chaussée, la demi-fenêtre, son pied, son linteau
PIER = dict(tex='taille', ech=1.6)
for n, c, k in (('mur', '#e9dfca', dict(tex='assise', ech=P)), ('taille', '#efe6d3', PIER), ('sculpte', '#f3ebda', PIER), ('socle', '#a7a196', PIER), ('fonte', '#191b1c', {}), ('blanc', '#f1eee6', {}), ('voile', '#e6e2d8', {}), ('noir', '#24282e', {}), ('zinc', '#8f9aa5', {}), ('zinc2', '#737e89', {}), ('ardoise', '#4d5661', {}), ('ardoise2', '#5b6570', {}), ('brique', '#a5593d', {}), ('brique2', '#8f4a33', {}), ('pot', '#c4683f', {}), ('teinte', '#ffffff', {}), ('teinte2', '#c9c9c9', {}), ('or', '#d9ad4c', {}), ('chene', '#6d4526', {}), ('chenef', '#4a2d18', {}), ('laiton', '#cfa445', {}), ('email', '#1d3f8f', {}), ('persienne', '#b9bcb6', {}), ('terre', '#a8582f', {}), ('feuille', '#4a7a35', {}), ('feuille2', '#35602a', {}), ('gera', '#d3203a', {}), ('gera2', '#ef5a86', {}), ('etain', '#c4c6c6', {}), ('miroir', '#8fa3ab', {}), ('creme', '#f0e2c4', {}), ('rouge', '#9c1c1f', {}), ('carreau', '#ece6d8', {}), ('carreau2', '#2d2b2b', {}), ('pain', '#c98a3d', {}), ('pain2', '#e0ad62', {}), ('verdure', '#2f5a34', {}), ('ambre', '#a35a16', {}), ('bout', '#2f5c3a', {}), ('lampe', '#fff0c8', {})): mat(n, c, **k)
LIV = ['#8e2a22', '#22406e', '#2f5f3c', '#caa24a', '#5b2a4e', '#e6dcc2', '#7a4a28', '#1f2a33', '#b9552b', '#3f7a86']
for i, c in enumerate(LIV): mat(f'l{i}', c)
LOIN = False; LM = .45; _add = G.add
def _a(V, F, m, uv=None, L=None, ang=42, dehors=False): _add(V, F, m, uv, (L if (L or 0) >= 9 else max(L or 0, LM)*(9 if LOIN else 1))*sculpt.FIN, ang, dehors)
G.add = _a
_bx = bx
def brut(x0, x1, y0, y1, z0, z1, m, L=9): G.add([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [np.array([[0, 4, 5, 1], [4, 6, 7, 5], [2, 0, 1, 3], [1, 5, 7, 3], [0, 2, 6, 4]])], m, L=L, ang=20)   # sans la face arrière
def bx(x0, x1, y0, y1, z0, z1, m, b=.008, L=None): brut(x0, x1, y0, y1, z0, z1, m) if LOIN else _bx(x0, x1, y0, y1, z0, z1, m, b, L)
def mur(z0=Z0, z1=Z1, w=W, h=HE, prof=.30, x0=-P/2, x1=P/2):   # le mur, sa baie, l'ébrasement
    q = lambda a, b, c, d: nappe([[(a, 0, z), (b, 0, z)] for z in (c, d)], 'mur', vers=(0, -1, 0)); q(x0, -w, 0, h); q(w, x1, 0, h); q(-w, w, z1, h); z0 > .01 and q(-w, w, 0, z0)
    for s in S2: nappe([[(s*w, y, z) for y in (0, prof)] for z in (z0, z1)], 'taille', vers=(-s, 0, 0))
    nappe([[(x, y, z1) for y in (0, prof)] for x in (-w, w)], 'taille', vers=(0, 0, -1)); nappe([[(x, y, z0) for y in (0, prof)] for x in (-w, w)], 'taille', vers=(0, 0, 1))
def bande(x0, x1, prof, m='taille', bouts=True):   # une moulure horizontale : prof = [(saillie, z)] de bas en haut
    nappe([[(x, -s, z) for x in (x0, x1)] for s, z in prof], m, vers=(0, -1, 0))
    if bouts: [G.add([(x, 0, prof[0][1])]+[(x, -s, z) for s, z in prof]+[(x, 0, prof[-1][1])], [np.arange(len(prof)+2)[None] if x == x0 else np.arange(len(prof)+2)[::-1][None]], m, L=9) for x in (x0, x1)]
def cadre(w=W, z0=Z0, z1=Z1, l=.17, s=.07, m='taille'):   # le chambranle mouluré, en U renversé
    pts = [(w+l, z0), (w+l, z1+l), (-w-l, z1+l), (-w-l, z0)]; profil(pts, [(0, 0), (0, s)] + ([(l, s), (l, 0)] if LOIN else [(.03, s+.012), (.05, s-.01), (l*.62, s-.018), (l*.72, s-.042), (l, s-.050), (l, -.02)]), m, ferme=False, L=.6)
def acanthe(x, y, z, h, l, m='sculpte', pend=0):   # une feuille d'acanthe plaquée : nervure, lobes, pointe qui se recourbe
    if LOIN: return
    for k, e in ((0, 1.), (1, .74), (-1, .74)):
        N = 5; nappe([[(x+k*l*.30*math.sin(pi*t*.7)+j*l*.24*e*(math.sin(pi*min(1, .18+.82*t))**.7)*(1+.18*math.cos(t*14)), y-(.020+.045*t**2.2)*(1.25-abs(k)*.4)-.014*(1-j*j), z+(1 if not pend else -1)*h*e*(t-.12*max(0, t-.75)*4)) for j in (-1, -.45, 0, .45, 1)] for t in np.linspace(0, 1, N+1)], m, vers=(0, -1, 0), L=9)
def volute(x, y, z, r, s=1, m='sculpte', e=.05, plan='yz', sens=1):
    if LOIN: return
    n = 13; T = np.linspace(0, 1, n); A = T*2.6*pi; Rr = r*(1-.82*T); D = lambda a, q: (x, y+q*math.cos(a)*sens, z+q*math.sin(a)) if plan == 'yz' else (x+s*q*math.cos(a), y, z+q*math.sin(a)*sens); tube([D(a, q) for a, q in zip(A, Rr)], [e*r*4*(1-.6*t) for t in T], m, 6, L=9)
def console(x, z, h=.42, prof=.62, l=.20):   # la console qui porte le balcon : le S, la feuille, les deux volutes
    if LOIN: bx(x-l/2, x+l/2, -prof*.7, .02, z-h, z, 'taille', .02); return
    T = np.linspace(0, 1, 9); C = [(prof*(.98-.72*t**.8)+.035*math.sin(t*2*pi), z-h*t) for t in T]
    for (s0, za), (s1, zb) in zip(C, C[1:]): nappe([[(x+q*l/2, -s0, za) for q in (-1, 1)], [(x+q*l/2, -s1, zb) for q in (-1, 1)]], 'taille', vers=(0, -1, -.3))
    for s in S2: G.add([(x+s*l/2, .02, z)]+[(x+s*l/2, -q, w) for q, w in C]+[(x+s*l/2, .02, z-h)], [np.arange(len(C)+2)[None] if s < 0 else np.arange(len(C)+2)[::-1][None]], 'taille', L=9); volute(x+s*l*.5, -prof*.84, z-.10, .085, e=.045); volute(x+s*l*.5, -prof*.30, z-h+.09, .060, e=.045)
    acanthe(x, -prof*.62, z-h*.18, h*.62, l*1.0, pend=1); bx(x-l/2-.02, x+l/2+.02, -prof-.02, .02, z-.05, z, 'taille', .012)
def fer(x0, x1, y, z0, z1, pas):   # la fonte des balcons : la main courante, la frise de cercles, les balustres à volutes, les fleurons
    n = max(1, round((x1-x0)/pas)); pas = (x1-x0)/n; h = z1-z0; bx(x0, x1, y-.026, y+.026, z1-.035, z1, 'fonte', .010, L=9); bx(x0, x1, y-.014, y+.014, z0, z0+.024, 'fonte', .004, L=9); bx(x0, x1, y-.010, y+.010, z1-.165, z1-.145, 'fonte', .004, L=9)
    if LOIN:
        for i in range(n+1): x = x0+i*pas; nappe([[(x-.016, y, z) for z in (z0, z1)], [(x+.016, y, z) for z in (z0, z1)]], 'fonte', vers=(0, -1, 0)); i < n and nappe([[(x+pas*.5-.055, y, z) for z in (z0+h*.2, z0+h*.62)], [(x+pas*.5+.055, y, z) for z in (z0+h*.2, z0+h*.62)]], 'fonte', vers=(0, -1, 0))
        return
    sg = 4 if MOB else 5; pt = lambda *Q, r=.0085, k=4: lisr(Q, r, 'fonte', sg, k if not MOB else 3)
    for i in range(n+1): x = x0+i*pas; tube([(x, y, z0), (x, y, z1-.02)], .0095, 'fonte', sg, L=9); boule(x, y, z0+h*.44, .022, 'fonte', (1, .8, 1.3), 6, 4)
    for i in range(n):
        x = x0+(i+.5)*pas; a = pas/2-.012; zf = z1-.092; tube([(x+.045*math.cos(t), y, zf+.045*math.sin(t)) for t in np.linspace(0, 2*pi, 11)], .0075, 'fonte', 4, L=9)
        for s in S2:
            pt((x+s*a*.16, y, z0+h*.44), (x+s*a*.80, y, z0+h*.56), (x+s*a*.72, y, z0+h*.74), (x+s*a*.22, y, z0+h*.71), (x+s*a*.34, y, z0+h*.61)); pt((x+s*a*.16, y, z0+h*.44), (x+s*a*.84, y, z0+h*.32), (x+s*a*.72, y, z0+h*.12), (x+s*a*.20, y, z0+h*.15), (x+s*a*.34, y, z0+h*.25))
        boule(x, y, z0+h*.44, .030, 'fonte', (1, .7, 1.2), 7, 5); tube([(x, y, z0+h*.02), (x, y, z0+h*.36), (x, y, z0+h*.52), (x, y, z1-.15)], [.006, .013, .013, .006], 'fonte', 4, L=9)
def gardecorps(y=-.13): fer(-W-.05, W+.05, y, Z0+.05, Z0+.98, .325); [bx(*sorted((s*(W+.05), s*(W+.035))), y, .02, z, z+.02, 'fonte', .003, L=9) for s in S2 for z in ((Z0+.93, Z0+.06) if not LOIN else (Z0+.93,))]
def balcon(prof=.78):   # la dalle moulurée, ses consoles, la fonte
    bande(-P/2, P/2, [(0, -.16), (prof-.10, -.16), (prof-.08, -.11), (prof-.03, -.08), (prof, -.05), (prof, .02), (prof-.02, .05)] if not LOIN else [(0, -.16), (prof, -.10), (prof, .05)], 'taille', False); nappe([[(x, y, .05) for x in (-P/2, P/2)] for y in (-prof+.02, 0)], 'taille', vers=(0, 0, 1)); fer(-P/2, P/2, -prof+.07, .06, 1.0, P/8)
    for s in S2: console(s*.80, -.16, .46, prof*.82, .19)
def mascaron(x, y, z, r):   # une tête feuillue, à la clé
    from glaise import Glaise, reduire
    g = Glaise((-1.1, -.9, -1.35), (1.1, .3, 1.25), .034 if not MOB else .05); E, M = g.ell, g.meche; E((0, 0, .05), (.62, .52, .82), .1); E((0, -.42, -.10), (.13, .22, .24), .10); E((0, -.32, -.62), (.28, .22, .22), .12); E((0, -.50, -.40), (.26, .12, .06), .06); E((0, -.52, -.47), (.18, .10, .035), .04, True)
    for s in S2:
        E((s*.25, -.46, .12), (.15, .13, .09), .08, True); E((s*.25, -.38, .12), (.10, .09, .075), .03); M([(s*.06, -.52, .24), (s*.26, -.54, .32), (s*.46, -.36, .20)], [.07, .08, .04], .06); E((s*.36, -.36, -.18), (.16, .14, .14), .10)
        for q in range(6): a = .2+q*.42; M([(s*.35*math.sin(a), -.36+.05*q, .55*math.cos(a)+.2), (s*.72*math.sin(a), -.42+.05*q, .85*math.cos(a)+.18), (s*(.98*math.sin(a)), -.22+.04*q, 1.05*math.cos(a)+.10)], [.10, .13, .04], .05)
        for q in range(3): M([(s*(.06+.13*q), -.42+.05*q, -.60), (s*(.10+.16*q), -.46+.07*q, -.88), (s*(.03+.18*q), -.34+.06*q, -1.16+.10*q)], [.08, .09, .03], .04)
    V, F = reduire(*g.peau(2), 1500 if not MOB else 420)
    with G.at(x, y, z, sc=r): G.add(V, [F], 'sculpte', L=99, ang=70)
def rideau(y=.30, m='voile'):
    if LOIN: nappe([[(s*x, y, z) for x in (.16, W)] for z in (Z0, Z1)] if False else [[(x, y, z) for x in (-W, W)] for z in (Z0, Z1)], 'noir', vers=(0, -1, 0)); [nappe([[(x, y-.03, z) for x in sorted((s*.22, s*W))] for z in (Z0, Z1)], m, vers=(0, -1, 0)) for s in S2]; return
    nappe([[(x, y+.10, z) for x in (-W, W)] for z in (Z0, Z1)], 'noir', vers=(0, -1, 0))
    for s in S2:   # les voilages retenus par une embrasse
        X = np.linspace(0, 1, 15 if not MOB else 9); nappe([[(s*(W-(W-.04)*u*np.interp(t, [0, .28, .40, 1], [.62, .34, .46, 1.])), y+.022*math.sin(u*19)*(1-.3*t), Z0+.02+(Z1-Z0-.05)*t) for u in X] for t in (0, .14, .28, .40, .6, .8, 1)], m, vers=(0, -1, 0), L=9)
def croisee(y=.20):   # la fenêtre à deux vantaux, ses petits bois, son jet d'eau, la crémone
    m = 'blanc'
    if LOIN:
        [bx(*sorted((s*W, s*(W-.10))), y, y+.04, Z0, Z1, m, .001, L=9) for s in S2]; bx(-.05, .05, y-.01, y+.04, Z0, Z1, m, .001, L=9); [bx(-W, W, y, y+.03, z-.03, z+.03, m, .001, L=9) for z in (Z0+.05, Z0+.85, Z0+1.62, Z1-.05)]; return
    for s in S2:
        f = lambda a, b: sorted((s*a, s*b)); bx(*f(W, W-.05), y-.01, y+.06, Z0, Z1, m, .008, L=9); bx(*f(W-.045, W-.105), y+.005, y+.045, Z0+.05, Z1-.05, m, .012, L=9); bx(*f(.035, .0), y-.006, y+.045, Z0+.05, Z1-.05, m, .012, L=9); bx(*f(W-.05, .0), y+.004, y+.045, Z0+.05, Z0+.17, m, .012, L=9); bx(*f(W-.05, .0), y+.004, y+.045, Z1-.13, Z1-.05, m, .012, L=9); [bx(*f(W-.10, .03), y+.010, y+.038, z-.014, z+.014, m, .007, L=9) for z in (Z0+.80, Z0+1.42)]
        for z in (Z0+.4, Z0+1.2, Z0+2.0): tube([(s*(W-.052), y-.012, z), (s*(W-.052), y-.012, z+.09)], .010, 'laiton', 5, L=9)
    bx(-W, W, y-.01, y+.06, Z0, Z0+.05, m, .008, L=9); bx(-W, W, y-.01, y+.06, Z1-.05, Z1, m, .008, L=9); tube([(0, y-.016, Z0+.12), (0, y-.016, Z1-.10)], .008, 'laiton', 5, L=9); boule(0, y-.028, Z0+.95, .020, 'laiton', (1, .8, 1.4), 7, 5)
def persiennes(y=.06, ouvert=True):   # les persiennes de fer repliées dans l'ébrasement, ou closes
    m = 'persienne'
    if ouvert:
        for s in S2: [bx(*sorted((s*(W-.003-.022*k), s*(W-.018-.022*k))), y-.05+.004*k, y+.13, Z0+.04, Z1-.04, m, .004, L=9) for k in range(1 if LOIN else 3)]
        return
    for k in range(4):
        a = -W+.01+k*(2*W-.02)/4; b = a+(2*W-.02)/4-.012; e = .012*(k % 2); 
        if LOIN: nappe([[(x, y+e, z) for x in (a, b)] for z in (Z0+.03, Z1-.03)], m, vers=(0, -1, 0)); continue
        [bx(p, q, y+e, y+e+.028, Z0+.03, Z1-.03, m, .005, L=9) for p, q in ((a, a+.035), (b-.035, b))]; [bx(a, b, y+e, y+e+.028, z, z+.05, m, .005, L=9) for z in (Z0+.03, Z0+.80, Z0+1.55, Z1-.08)]
        for z in np.arange(Z0+.10, Z1-.10, .055 if not MOB else .11): nappe([[(x, y+e+.022, z+.045*(2 if MOB else 1)) for x in (a+.03, b-.03)], [(x, y+e+.002, z) for x in (a+.03, b-.03)]], m, vers=(0, -1, .5), L=9)
def etages():
    G.objet(N('e0')); mur(); cadre()   # le premier : la clé sculptée, les refends
    if not LOIN:
        for z in np.arange(.30, HE-.3, .315): [bx(*sorted((s*(W+.19), s*(P/2))), -.022, .0, z+.012, z+.303, 'taille', .012, L=.7) for s in S2]
        mascaron(0, -.10, Z1+.12, .155)
    else: bx(-.12, .12, -.16, .0, Z1-.02, Z1+.27, 'sculpte', .02)
    bande(-W-.24, W+.24, [(0, Z0-.16), (.10, Z0-.12), (.15, Z0-.05), (.15, Z0), (0, Z0+.02)]); gardecorps()
    G.objet(N('e1')); mur(.05); bx(-W, W, .06, .30, .04, Z0+.01, 'taille', .012); cadre(z0=.05); balcon()   # le noble : le grand balcon, l'entablement sur ses consoles
    bande(-W-.30, W+.30, [(.04, Z1+.17), (.05, Z1+.25), (.12, Z1+.28), (.20, Z1+.33), (.22, Z1+.39), (0, Z1+.43)])
    for s in S2: console(s*(W+.13), Z1+.19, .30, .17, .11)
    if not LOIN: [acanthe(x, -.05, Z1+.02, .15, .14) for x in (-.22, 0, .22)]; boule(0, -.09, Z1+.10, .035, 'sculpte', (1.6, .8, 1), 8, 6)
    for k, nm in enumerate(('e2', 'e2b')):   # le deuxième : frontons droits et cintrés, alternés
        G.objet(N(nm)); mur(); cadre(l=.15); bande(-W-.24, W+.24, [(0, Z0-.16), (.10, Z0-.12), (.15, Z0-.05), (.15, Z0), (0, Z0+.02)]); gardecorps(); a = W+.31; z = Z1+.16; bande(-a, a, [(.04, z), (.10, z+.03), (.16, z+.08), (.16, z+.12), (0, z+.13)])
        arc = lambda u, h=.24: z+.12+(h*(1-abs(u)) if k == 0 else h*(math.sqrt(max(0, 1-(u*.92)**2))-.392)/.608)
        U = np.linspace(-1, 1, 3 if k == 0 else (7 if LOIN else 13)); nappe([[(a*u, -s, arc(u)+dz) for u in U] for s, dz in (((.03, -.04), (.09, -.02), (.17, .02), (.19, .05), (.19, .08), (0, .11)) if not LOIN else ((.05, -.03), (.19, .04), (0, .11)))], 'taille', vers=(0, -1, .1)); nappe([[(a*u, -.035, z+.10) for u in U], [(a*u, -.035, arc(u)) for u in U]], 'taille', vers=(0, -1, 0))
        if not LOIN: boule(0, -.05, z+.20, .062, 'sculpte', (1, .6, 1.15), 10, 7); [lisr([(s*.07, -.05, z+.19), (s*.18, -.06, z+.235-.03*k*0), (s*.30, -.055, z+.17), (s*.42, -.045, z+.155)], [.020, .024, .018, .006], 'sculpte', 6, 4) for s in S2]; [acanthe(s*(a-.10), -.06, z-.15, .14, .10) for s in S2]
    G.objet(N('e3')); mur(); cadre(l=.14, s=.055); bande(-W-.22, W+.22, [(0, Z0-.14), (.09, Z0-.10), (.13, Z0-.04), (.13, Z0), (0, Z0+.02)]); gardecorps(); bande(-W-.24, W+.24, [(.02, Z1+.15), (.08, Z1+.19), (.13, Z1+.24), (.13, Z1+.28), (0, Z1+.30)])
    if not LOIN: bx(-.09, .09, -.12, 0, Z1-.01, Z1+.17, 'sculpte', .02); acanthe(0, -.10, Z1+.15, .14, .13, pend=1); [bx(*sorted((s*(W+.22), s*(P/2-.10))), -.018, 0, .55, HE-.42, 'taille', .012, L=.7) for s in S2]
    G.objet(N('e4')); mur(.05); bx(-W, W, .06, .30, .04, Z0+.01, 'taille', .012); cadre(z0=.05, l=.13, s=.05); balcon(.66)   # le cinquième : le balcon filant sous la corniche
    if not LOIN: [bx(*sorted((s*(P/2), s*(P/2-.24))), -.05, 0, .05, HE, 'taille', .012, L=.7) for s in S2]; [bx(x-.10, x+.10, -.06, 0, HE-.32, HE-.12, 'sculpte', .02) for x in (-.4, 0, .4)]
    else: [bx(*sorted((s*(P/2), s*(P/2-.24))), -.05, 0, .05, HE, 'taille', .001, L=9) for s in S2]
    G.objet(N('fen')); croisee(); rideau(); persiennes()
    G.objet(N('clos')); persiennes(ouvert=False); nappe([[(x, .14, z) for x in (-W, W)] for z in (Z0, Z1)], 'noir', vers=(0, -1, 0))
    G.objet(N('cord')); bande(-P/2, P/2, [(0, -.14), (.05, -.12), (.08, -.05), (.12, -.02), (.12, .04), (0, .07)], 'taille', False)
    G.objet(N('chaine')); [bx(-(.30 if i % 2 else .22), .22, -.055, .0, i*HE/8+.012, (i+1)*HE/8-.012, 'taille', .016, L=.7) for i in range(8)] if not LOIN else bx(-.26, .22, -.055, 0, 0, HE, 'taille', .001, L=9)
    G.objet(N('goutte')); lathe(0, -.12, 0, [(.055, 0), (.055, HE-.12), (.068, HE-.11), (.068, HE), (.055, HE)] if not LOIN else [(.055, 0), (.055, HE)], 'zinc', 8, L=9); LOIN or [bx(-.075, .075, -.19, .0, z, z+.03, 'zinc2', .006, L=9) for z in (.7, 2.2)]
    G.objet(N('geran')); bx(-.50, .50, -.36, -.16, Z0+.06, Z0+.24, 'terre', .02, L=9)   # la jardinière de géraniums
    for i in range(6 if LOIN else 30 if not MOB else 14):
        x, y, z = R_.uniform(-.48, .48), -.26+R_.uniform(-.15, .10), Z0+R_.uniform(.24, .46); a = R_.uniform(0, 6.3); f = i % 3
        if LOIN: boule(-.4+.16*i, -.26, Z0+.34, .11, ('feuille', 'gera', 'feuille2', 'gera2', 'gera', 'feuille')[i], (1, .8, .9), 5, 3)
        elif f: [nappe([[(x+.055*math.cos(a+q*1.3)*t+.030*k*math.sin(a+q*1.3), y+.055*math.sin(a+q*1.3)*t-.03*k*math.cos(a+q*1.3), z-.02+.03*q-.03*t*t) for k in (-1, 1)] for t in (0, .6, 1)], ('feuille', 'feuille2')[q % 2], vers=(0, -.2, 1), L=9) for q in range(3)]
        else: [boule(x+R_.normal(0, .022), y-.02+R_.normal(0, .02), z+.06+R_.normal(0, .016), .022, ('gera', 'gera2')[i % 2], nu=5, nv=3) for _ in range(5)]
def brq(x0, x1, y0, y1, z0, z1, m, b=0, L=9): G.add([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [np.array([[0, 4, 5, 1], [4, 6, 7, 5], [6, 2, 3, 7], [2, 0, 1, 3], [1, 5, 7, 3], [0, 2, 6, 4]])], m, L=9, ang=20)
def brisis(co=0):
    H1, r = 2.75, 1.05   # le brisis d'ardoise, la lucarne, le membron de zinc
    pt = lambda x, t: (x, -.10+r*(1-max(0, 1-t)**1.25), .22+(H1-.22)*t)
    bd = lambda t: P/2-max(0, pt(0, t)[1]) if co else P/2; X0 = lambda t: -bd(t) if co < 0 else -P/2; X1 = lambda t: bd(t) if co > 0 else P/2; l0 = -.25*co   # (l'arête : la pente se coupe en onglet)
    if co: lisr([(co*(bd(t)-.01), pt(0, t)[1]-.02, pt(0, t)[2]) for t in np.linspace(0, 1, 7 if not LOIN else 3)], .06, 'zinc', 6 if not LOIN else 4, 2 if not LOIN else 1)
    if LOIN: nappe([[pt(x, t) for x in (X0(t), X1(t))] for t in (0, .5, 1)], 'ardoise', vers=(0, -1, .3))
    else:
        rg = 12 if not MOB else 6; nr = 9 if not MOB else 5
        for i in range(rg):
            for j in range(-1, nr):
                t0_, t1_ = i/rg, (i+1.25)/rg; a = max(X0(t0_), -P/2+(j+.5*(i % 2))*P/nr); b = min(X1(t0_), -P/2+(j+1+.5*(i % 2))*P/nr); a1, b1 = max(a, X0(t1_)), min(b, X1(t1_))
                if b-a > .02 and not (abs((a+b)/2-l0) < .50 and i < rg*.72): p, q = pt(0, i/rg), pt(0, (i+1.25)/rg); G.add([(a+.004, p[1]-.022, p[2]), (b-.004, p[1]-.022, p[2]), (max(b1-.004, a1+.005), q[1]+.004, q[2]), (a1+.004, q[1]+.004, q[2]), (a+.004, p[1], p[2]), (b-.004, p[1], p[2])], [np.array([[0, 1, 2, 3], [4, 5, 1, 0]])], ('ardoise', 'ardoise2', 'ardoise')[(i*7+j*3) % 3], L=9)
    bx(-P/2, P/2, -.14, .06, .20, .30, 'zinc', .03, L=9); tube([(X0(1), r-.12, H1+.02), (X1(1), r-.12, H1+.02)], .075, 'zinc', 8, L=9)
    G_ = G.at(l0, 0, 0); G_.__enter__()
    a, za, zb = .46, .55, 2.05; [bx(*sorted((s*a, s*(a+.17))), -.16, .9, .30, zb, 'taille', .015, L=.6) for s in S2]; bx(-a-.17, a+.17, -.16, .25, .28, za, 'taille', .015, L=.6); U = np.linspace(0, pi, 5 if LOIN else 11); e = a+.24   # la lucarne de pierre, son fronton cintré
    nappe([[(e*math.cos(u), -y, zb+.12+(.36+d)*math.sin(u)*1.0) for u in U] for y, d in ((.12, -.10), (.20, -.04), (.27, .02), (.27, .08))], 'taille', vers=(0, -1, 0)); nappe([[(e*math.cos(u), y, zb+.12+.44*math.sin(u)) for u in U] for y in (-.27, 1.1)], 'zinc', vers=(0, 0, 1)); nappe([[(e*.96*math.cos(u), -.12, zb+.10+h*.30*math.sin(u)) for u in U] for h in (0, 1)], 'taille', vers=(0, -1, 0)); bx(-e, e, -.25, .9, zb, zb+.13, 'taille', .02, L=.6)
    if not LOIN: boule(0, -.15, zb+.24, .075, 'sculpte', (1.1, .5, 1.1), 10, 7); [volute(s*(a+.26), -.10, .52, .11, s, plan='xz') for s in S2]; [lisr([(s*(a+.20), -.10, 1.5), (s*(a+.23), -.10, 1.0), (s*(a+.36), -.10, .62)], [.03, .045, .05], 'sculpte', 6, 4) for s in S2]; [volute(s*.17, -.14, zb+.215, .055, s, plan='xz') for s in S2]
    nappe([[(x, .10, z) for x in (-a, a)] for z in (za, zb)], 'noir', vers=(0, -1, 0)); [bx(*sorted((s*a, s*(a-.075))), -.02, .03, za, zb, 'blanc', .008, L=9) for s in S2]; bx(-.035, .035, -.03, .03, za, zb, 'blanc', .008, L=9); [bx(-a, a, -.02, .03, z-.022, z+.022, 'blanc', .006, L=9) for z in ((za+.03, 1.05, 1.55, zb-.03) if not LOIN else (1.3,))]; [nappe([[(x, .07, z) for x in sorted((s*.10, s*a))] for z in (za, zb)], 'voile', vers=(0, -1, 0), L=9) for s in S2]
    G_.__exit__(None, None, None)
def haut():
    G.objet(N('corn')); z = -.62   # la corniche : architrave, denticules, modillons, rosaces, larmier, chéneau
    bande(-P/2, P/2, [(0, z), (.05, z+.02), (.05, z+.10), (.09, z+.14), (.09, z+.20)] if not LOIN else [(0, z), (.09, z+.2)], 'taille', False); bande(-P/2, P/2, [(.09, z+.20), (.12, z+.20), (.12, z+.32), (.16, z+.34)], 'taille', False); bande(-P/2, P/2, [(.16, z+.34), (.62, z+.50), (.66, z+.52), (.66, z+.62), (.70, z+.66), (.76, z+.74), (.78, z+.82), (.20, z+.86)] if not LOIN else [(.16, z+.34), (.66, z+.5), (.78, z+.82), (.2, z+.86)], 'taille', False)
    if not LOIN:
        [bx(x-.045, x+.045, -.175, -.10, z+.215, z+.31, 'taille', .006, L=9) for x in -P/2+(np.arange(20)+.5)*P/20]
        for i in range(6): x = -P/2+(i+.5)*P/6; bx(x-.065, x+.065, -.60, -.14, z+.39, z+.50, 'taille', .02, L=9); volute(x-.066, -.52, z+.42, .045, e=.05); acanthe(x, -.42, z+.40, .14, .13, pend=1); boule(x+P/12, -.40, z+.475, .042, 'sculpte', (1, 1, .5), 8, 5)
    else: [bx(x-.07, x+.07, -.58, -.14, z+.36, z+.50, 'taille', .001, L=9) for x in -P/2+(np.arange(6)+.5)*P/6]
    G.objet(N('toit')); brisis(); G.objet(N('toitd')); brisis(1); G.objet(N('toitg')); brisis(-1)
    G.objet(N('terrasson')); nappe([[(x, y, z) for x in (-P/2, P/2)] for y, z in ((0, 0), (1, 1))], 'zinc', vers=(0, 0, 1)); [bx(x-.022, x+.022, 0, .001, 0, .001, 'zinc2', .0001, L=9) if False else nappe([[(x-.02, 0, 0), (x, 0, .05), (x+.02, 0, 0)], [(x-.02, 1, 1), (x, 1, 1.05), (x+.02, 1, 1)]], 'zinc2', vers=(0, -.2, 1), L=9) for x in -P/2+(np.arange(4)+.5)*P/4]
    G.objet(N('chem')); l, d, h = .42, 1.45, 2.1   # la souche de cheminée, ses mitrons, l'antenne râteau des années 80
    if LOIN: bx(-l, l, -d, d, -1.5, h, 'brique', .001, L=9)
    else:
        bx(-l+.02, l-.02, -d+.02, d-.02, -1.5, h, 'brique2', .01, L=.8); rg = 14 if not MOB else 7; hb = (h+.6)/rg
        for i in range(rg):
            for s in S2: [brq(*sorted((s*(l-.03), s*l)), y0+.008, min(d, y0+2*d/7)-.008, -.6+i*hb+.008, -.6+(i+1)*hb-.008, ('brique', 'brique2', 'brique')[(i+j) % 3], .001, L=9) for j in range(7) for y0 in (-d+j*2*d/7,)]; [brq(x0+.008, x0+l-.008, *sorted((s*(d-.03), s*d)), -.6+i*hb+.008, -.6+(i+1)*hb-.008, ('brique', 'brique2')[(i+j) % 2], .006, L=9) for j in range(2) for x0 in (-l+j*l,)]
    bx(-l-.06, l+.06, -d-.06, d+.06, h, h+.14, 'taille', .02, L=.8); [lathe(0, -d+.28+j*.58, h+.12, [(.15, 0), (.15, .06), (.115, .10), (.105, .42+.10*(j % 2)), (.135, .45+.10*(j % 2)), (.135, .52+.10*(j % 2)), (.10, .52+.10*(j % 2))] if not LOIN else [(.14, 0), (.11, .5)], 'pot', 10 if not LOIN else 6, L=9) for j in range(5)]
    G.objet(N('antenne')); tube([(0, 0, 0), (0, 0, 2.6)], .018, 'etain', 5, L=9); tube([(-.7, 0, 2.45), (.7, 0, 2.45)], .010, 'etain', 4, L=9); LOIN or [tube([(x, -.32+.03*i, 2.45), (x, .32-.03*i, 2.45)], .006, 'etain', 4, L=9) for i, x in enumerate(np.linspace(-.65, .65, 9))]; LOIN or [tube([(-.25, 0, z), (.25, 0, z)], .006, 'etain', 4, L=9) for z in (1.9, 2.05)]
    G.objet(N('dos')); mur(prof=.12); [bx(*sorted((s*W, s*(W-.08))), .08, .12, Z0, Z1, 'blanc', .001, L=9) for s in S2]; bx(-.04, .04, .07, .12, Z0, Z1, 'blanc', .001, L=9); [bx(-W, W, .08, .12, z-.025, z+.025, 'blanc', .001, L=9) for z in (Z0+.8, Z0+1.5)]; nappe([[(x, .13, z) for x in (-W, W)] for z in (Z0, Z1)], 'noir', vers=(0, -1, 0)); [nappe([[(x, .12, z) for x in sorted((s*.25, s*W))] for z in (Z0, Z1)], 'voile', vers=(0, -1, 0), L=9) for s in S2]; bande(-W-.12, W+.12, [(0, Z0-.10), (.09, Z0-.06), (.09, Z0), (0, Z0+.01)]); bx(-W, W, -.05, -.03, Z0+.85, Z0+.89, 'fonte', .004, L=9); bx(-W, W, -.05, -.03, Z0+.45, Z0+.48, 'fonte', .004, L=9)
WB = P/2-.45   # la demi-largeur d'une boutique, entre deux piles
def rez():
    G.objet(N('pile'))   # la pile à bossages, son dé de granit
    n = 8; e = (HR-.95-.42)/n; bx(-.47, .47, -.13, 3.2, 0, .42, 'socle', .03, L=1.); nappe([[(x, -.03, z) for x in (-.45, .45)] for z in (.4, HR-.5)], 'mur', vers=(0, -1, 0))
    if not LOIN: [bx(-.45, .45, -.10, .02, .42+i*e+.014, .42+(i+1)*e-.014, 'taille', .024, L=.6) for i in range(n)]
    else: bx(-.45, .45, -.10, .02, .42, HR-.95, 'taille', .001, L=9)
    [nappe([[(s*.45, y, z) for y in (-.03, 1.6, 3.2)] for z in (.4, HR-.5)], 'mur', vers=(s, 0, 0)) for s in S2]; bande(-.49, .49, [(.10, HR-.95), (.15, HR-.92), (.15, HR-.84), (0, HR-.82)])
    G.objet(N('imposte')); nappe([[(x, -.02, z) for x in (-P/2, P/2)] for z in (3.5, HR)], 'mur', vers=(0, -1, 0)); nappe([[(x, y, 3.5) for x in (-WB, WB)] for y in (-.02, 3.2)], 'taille', vers=(0, 0, -1)); bande(-P/2, P/2, [(.02, HR-.40), (.08, HR-.37), (.08, HR-.30), (.16, HR-.26), (.30, HR-.16), (.32, HR-.13), (.32, HR-.04), (0, HR+.02)], 'taille', False)
    if not LOIN: [bx(x-.05, x+.05, -.22, -.10, HR-.30, HR-.20, 'taille', .01, L=9) for x in -P/2+(np.arange(12)+.5)*P/12]
    # la devanture de bois : soubassement à panneaux, pilastres, vitrage, imposte, entablement de l'enseigne ; « teinte » prend la couleur de la boutique
    for porte in (0, 1):
        G.objet(N('devp' if porte else 'dev')); w = WB; y = -.02
        for s in S2:
            bx(*sorted((s*(w+.12), s*(w-.10))), y-.12, .06, 0, 3.16, 'teinte', .010, L=.8); bx(*sorted((s*(w+.14), s*(w-.12))), y-.15, .06, 0, .30, 'teinte', .012, L=.8); bx(*sorted((s*(w+.15), s*(w-.13))), y-.17, .06, 2.98, 3.16, 'teinte', .02, L=.8)
            if not LOIN:
                with G.at(s*(w+.01), y-.12, 0): profil([(-.07, .42), (.07, .42), (.07, 2.86), (-.07, 2.86)], [(0, 0), (.004, .012), (.016, .012), (.022, .002), (.022, -.012)], 'teinte', L=.8); boule(0, -.012, 2.92, .030, 'or', (1.6, .6, 1), 8, 5); [boule(0, -.014, z, .020, 'or', (1, .6, 1.8), 7, 5) for z in (1.5, 1.75, 1.25)]
        if porte:   # la porte vitrée, son bec-de-cane de laiton, la marche
            a = .46; bx(-w, w, y-.20, .30, 0, .10, 'socle', .02, L=.8)
            for s in S2:
                bx(*sorted((s*w, s*(a+.05))), y, .05, .10, .62, 'teinte', .01, L=.8); bx(*sorted((s*(a+.05), s*(a-.01))), y-.03, .07, .10, 3.0, 'teinte', .01, L=.8); bx(*sorted((s*(a+.01), s*(a-.11))), .03, .075, .10, 2.44, 'teinte2', .01, L=.8)
            bx(-a, a, .03, .075, .10, .72, 'teinte2', .01, L=.8); bx(-a, a, .03, .075, 2.32, 2.42, 'teinte2', .01, L=.8); bx(-a-.05, a+.05, -.03, .08, 2.42, 2.52, 'teinte', .012, L=.8)
            if not LOIN: tube([(-.38, -.02, .95), (-.38, -.05, 1.0), (-.38, -.05, 1.32), (-.38, -.02, 1.37)], .013, 'laiton', 6, L=9); bx(-a+.12, a-.12, .018, .032, .16, .30, 'laiton', .004, L=9); profil([(-a+.13, .36), (a-.13, .36), (a-.13, .64), (-a+.13, .64)], [(0, -.03), (.004, -.018), (.016, -.018), (.022, -.03)], 'teinte', L=.8); bx(-.13, .13, .018, .026, 1.62, 1.78, 'creme', .003, L=9)
        else:
            bx(-w, w, y-.05, .05, .0, .16, 'teinte2', .012, L=.8); bx(-w, w, y, .05, .10, .60, 'teinte', .01, L=.8); bx(-w, w, y-.08, .08, .58, .66, 'teinte', .018, L=.8)
            if not LOIN:
                for i in range(3): c = -w+.1+(2*w-.2)*(i+.5)/3; h = (2*w-.2)/6-.04; profil([(c-h, .22), (c+h, .22), (c+h, .53), (c-h, .53)], [(0, .02), (.006, .040), (.022, .040), (.030, .022), (.05, .034), (.10, .034)], 'teinte', L=.8)
            for x in (-w/3+.02, w/3-.02): bx(x-.022, x+.022, y-.02, .04, .64, 2.62, 'teinte', .010, L=.9)
        bx(-w, w, y-.03, .06, 2.60, 2.67, 'teinte', .012, L=.8); [bx(x-.016, x+.016, y, .04, 2.66, 3.0, 'teinte', .008, L=9) for x in np.linspace(-w, w, 7)[1:-1]] if not LOIN else 0; bx(-w, w, y-.05, .06, 2.98, 3.18, 'teinte', .012, L=.8)
    G.objet(N('bandeau')); bx(-P/2, P/2, -.20, .0, 3.16, 3.62, 'teinte', .001, L=.9); bande(-P/2, P/2, [(.20, 3.60), (.24, 3.62), (.27, 3.67), (.34, 3.72), (.36, 3.75), (.36, 3.80), (.05, 3.84)] if not LOIN else [(.2, 3.6), (.36, 3.75), (.36, 3.8), (.05, 3.84)], 'teinte', False); bande(-P/2, P/2, [(.20, 3.13), (.23, 3.15), (.23, 3.19), (.20, 3.21)], 'teinte', False)
    if not LOIN: [bx(-P/2, P/2, -.208, -.198, z, z+.014, 'or', .002, L=9) for z in (3.245, 3.545)]; [bx(x-.035, x+.035, -.30, -.19, 3.62, 3.70, 'teinte', .01, L=9) for x in -P/2+(np.arange(9)+.5)*P/9]
    G.objet(N('verre_d')); nappe([[(x, .02, z) for x in (-WB+.05, WB-.05)] for z in (.10, 3.0)], 'miroir', vers=(0, -1, 0), L=9)
    G.objet(N('verre_f')); nappe([[(x, .225, z) for x in (-W+.05, W-.05)] for z in (Z0+.05, Z1-.05)], 'miroir', vers=(0, -1, 0), L=9)
    # la banne de toile et ses bras, le lambrequin festonné
    G.objet(N('store')); a = P/2; X = np.linspace(-a, a, 4 if LOIN else 25); T = (0, .5, 1); q = lambda t: (-.24-1.25*t, 3.12-.62*t-.05*math.sin(pi*t)); nappe([[(x, *q(t)) for x in X] for t in T], 'teinte', vers=(0, -.4, 1), L=9 if LOIN else .6)
    n = 1 if LOIN else 8; nappe([[(x, q(1)[0]-.004, q(1)[1]-k*(.20+(.05*abs(math.sin((x+a)/(2*a)*n*pi)) if not LOIN else 0))) for x in (np.linspace(-a, a, 8*n+1) if not LOIN else (-a, a))] for k in (0, .82, 1)], 'teinte2', vers=(0, -1, 0), L=9); bx(-a, a, q(1)[0]-.02, q(1)[0]+.03, q(1)[1]-.015, q(1)[1]+.025, 'blanc', .008, L=9); tube([(-a, -.22, 3.14), (a, -.22, 3.14)], .055, 'blanc', 7, L=9)
    LOIN or [tube([(s*(a-.10), -.22, 2.75), (s*(a-.16), -.80, 2.62), (s*(a-.10), q(1)[0]+.03, q(1)[1])], .014, 'blanc', 5, L=9) for s in S2]
    # la porte cochère : l'encadrement de pierre, les vantaux de chêne sculptés, l'imposte de fonte, les chasse-roues, la plaque d'émail bleu
    G.objet(N('cochere')); w = WB; U = np.linspace(0, pi, 7 if LOIN else 17); r = w-.16; zc = 2.72
    pts = [(r, 0)]+[(r*math.cos(u), zc+r*.62*math.sin(u)) for u in U]+[(-r, 0)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]): nappe([[(x0, y, z0), (x1, y, z1)] for y in (-.05, .42)], 'taille', vers=(-(x0+x1)/2-1e-3, 0, .3*(zc-(z0+z1)/2)-1e-3), L=.8)
    for d, y in ((.0, -.05),): nappe([[(x*(1+k*.0)+math.copysign(k*.17, x) if abs(x) > 1e-3 else x, y-(.06 if 0 < k < 1 else 0), z+k*(.20 if z > zc else 0)) for x, z in pts] for k in (0, .12, .5, .88, 1)] if not LOIN else [[(x+math.copysign(k*.17, x), y, z+k*(.2 if z > zc else 0)) for x, z in pts] for k in (0, 1)], 'taille', vers=(0, -1, 0))
    top = lambda x: zc+r*.62*math.sqrt(max(0, 1-(x/r)**2))+.20; XX = np.linspace(-w, w, 5 if LOIN else 13); nappe([[(x, -.03, min(3.99, top(min(max(x, -r), r)))) for x in XX], [(x, -.03, 4.0) for x in XX]], 'mur', vers=(0, -1, 0)); bx(-.13, .13, -.20, .0, zc+r*.62-.02, zc+r*.62+.44, 'sculpte', .03, L=.6)
    nappe([[(x, .40, z) for x in (-r, r)] for z in (0, zc+r*.62)], 'chenef', vers=(0, -1, 0))
    for s in S2:
        bx(*sorted((s*.012, s*(r-.01))), .30, .38, .04, zc-.18, 'chene', .01, L=.7)
        for z0, z1 in ((.20, .92), (1.04, 1.74), (1.86, 2.42)):
            with G.at(s*r/2, .30, 0): a = r/2-.10; profil([(-a, z0), (a, z0), (a, z1), (-a, z1)], [(0, 0), (.008, .030), (.030, .030), (.045, .004), (.08, .004), (.14, .026)] if not LOIN else [(0, .0), (.03, .03), (.08, .0)], 'chene', L=.8); LOIN or nappe([[(x, -.026, z) for x in (-a+.14, a-.14)] for z in (z0+.14, z1-.14)], 'chene', vers=(0, -1, 0)); LOIN or acanthe(0, -.02, (z0+z1)/2-.16, .30, .20, 'chenef')
        if not LOIN: tube([(s*.12+.055*math.cos(t), .20, 1.36+.075*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .012, 'laiton', 6, L=9); boule(s*.12, .235, 1.44, .035, 'laiton', nu=8, nv=6)
        lathe(s*(w-.02), -.22, 0, [(.13, 0), (.13, .08), (.09, .16), (.075, .42), (.05, .54), (0, .58)], 'fonte', 9 if not LOIN else 6, L=9)
    bx(-r, r, .24, .40, zc-.20, zc-.08, 'chene', .02, L=.8); bx(-.045, .045, .25, .32, .04, zc-.2, 'chenef', .02, L=.8)
    if not LOIN: [tube([(0, .30, zc-.08), (r*.96*math.cos(u), .30, zc-.08+(r*.60)*math.sin(u))], .012, 'fonte', 5, L=9) for u in np.linspace(.15, pi-.15, 9)]; [tube([(k*r*math.cos(u), .29, zc-.08+k*r*.60*math.sin(u)) for u in U], .012, 'fonte', 5, L=9) for k in (.45, .75)]; bx(w-.14, w+.10, -.06, -.02, 2.55, 2.72, 'email', .006, L=9); profil([(w-.13, 2.56), (w+.09, 2.56), (w+.09, 2.71), (w-.13, 2.71)], [(0, .061), (.006, .064), (.012, .061)], 'blanc', L=9)
    nappe([[(x, .36, z) for x in (-r, r)] for z in (zc-.1, zc+r*.62)], 'noir', vers=(0, -1, 0))
def brasserie():
    # la devanture Belle Époque : le soubassement sculpté et sa barre de cuivre, la glace cintrée à la frise gravée, les colonnettes à chapiteau doré
    for porte in (0, 1):
        G.objet(N('brasp' if porte else 'bras')); w = WB; y = -.02
        for s in S2:
            bx(*sorted((s*(w+.13), s*(w-.09))), y-.10, .06, 0, 3.16, 'teinte', .010, L=.8); bx(*sorted((s*(w+.16), s*(w-.11))), y-.20, .06, 0, .74, 'teinte', .016, L=.8); bx(*sorted((s*(w+.17), s*(w-.12))), y-.21, .06, .70, .78, 'teinte', .02, L=.8); bx(*sorted((s*(w+.16), s*(w-.11))), y-.20, .06, 2.92, 3.16, 'teinte', .02, L=.8)
            if LOIN: continue
            x = s*(w+.02); lathe(x, y-.13, .78, [(.075, 0), (.075, .04), (.055, .07), (.048, .12), (.050, .9), (.040, 1.86), (.055, 1.90), (.042, 1.93)], 'teinte', 12, L=.8); [acanthe(x+d, y-.135, 2.70, .20, .13, 'or') for d in (-.045, .045)]; lathe(x, y-.13, 1.45, [(.056, 0), (.062, .02), (.056, .04)], 'or', 10, L=9); profil([(x-.08, .14), (x+.08, .14), (x+.08, .62), (x-.08, .62)], [(0, .20), (.006, .235), (.024, .235), (.034, .205)], 'teinte', L=.8); boule(x, y-.215, .38, .036, 'or', (1, .5, 1.5), 9, 6)
        zt = 2.52; b = lambda t: .34*math.sin(pi*t)   # le haut cintré de la glace
        X = np.linspace(-w, w, 5 if LOIN else 13); nappe([[(x, y-.02, zt+b((x+w)/(2*w))) for x in X], [(x, y-.02, 3.0) for x in X]], 'teinte', vers=(0, -1, 0)); nappe([[(x, q, zt+b((x+w)/(2*w))) for x in X] for q in (y-.02, .05)], 'teinte', vers=(0, 0, -1)); bx(-w, w, y-.06, .06, 2.96, 3.18, 'teinte', .012, L=.8)
        if not LOIN:
            lisr([(x, y-.035, zt+b((x+w)/(2*w))+.01) for x in np.linspace(-w, w, 9)], .018, 'or', 6, 2); acanthe(0, y-.03, 2.84, .22, .22, 'or'); [volute(s*.16, y-.05, 2.93, .06, s=s, e=.030, plan='xz', m='or') for s in S2]
            [lisr([(s*.10, .016, 2.60+q*.0), (s*.26, .016, 2.70), (s*.42, .016, 2.58), (s*.56, .016, 2.62)], .006, 'creme', 4, 4) for s in S2 for q in (0,)]; nappe([[(x, .018, z) for x in (-w, w)] for z in (2.36, 2.375)], 'creme', vers=(0, -1, 0), L=9); nappe([[(x, .018, z) for x in (-w, w)] for z in (2.50, 2.51)], 'creme', vers=(0, -1, 0), L=9); n = 13
            for i in range(n): x = -w+(i+.5)*2*w/n; G.add([(x-.03, .018, 2.4375), (x, .018, 2.395), (x+.03, .018, 2.4375), (x, .018, 2.48)], [np.array([[0, 1, 2, 3]])], 'creme', L=9)
        if porte:
            a = .47; bx(-w, w, y-.22, .30, 0, .10, 'socle', .02, L=.8); [bx(*sorted((s*w, s*(a+.03))), y-.03, .06, .08, .74, 'teinte', .01, L=.8) for s in S2]; [bx(*sorted((s*(a+.05), s*a)), y-.04, .07, .10, 2.56, 'teinte', .01, L=.8) for s in S2]; [bx(*sorted((s*(a+.01), s*(a-.08))), .025, .075, .10, 2.46, 'chene', .012, L=.8) for s in S2]; [bx(*sorted((s*.045, s*.005)), .025, .075, .10, 2.46, 'chene', .012, L=.8) for s in S2]; bx(-a, a, .025, .075, .10, .78, 'chene', .012, L=.8); bx(-a, a, .025, .075, 2.36, 2.46, 'chene', .012, L=.8)
            LOIN or [(tube([(s*.07, -.03, .95), (s*.07, -.06, 1.0), (s*.07, -.06, 1.42), (s*.07, -.03, 1.47)], .014, 'laiton', 7, L=9), bx(*sorted((s*.06, s*.38)), .012, .028, .14, .30, 'laiton', .004, L=9)) for s in S2]
        else:
            bx(-w, w, y-.10, .06, 0, .70, 'teinte', .012, L=.8); bx(-w, w, y-.16, .08, .68, .76, 'teinte', .02, L=.8); bx(-w, w, y-.13, .05, 0, .12, 'teinte2', .012, L=.8); [bx(x-.018, x+.018, y-.02, .04, .74, 2.40, 'laiton', .008, L=9) for x in (-.30, .30)]
            if not LOIN:
                for c, h in ((-.555, .20), (0, .27), (.555, .20)): profil([(c-h, .18), (c+h, .18), (c+h, .60), (c-h, .60)], [(0, .10), (.008, .136), (.026, .136), (.038, .108), (.06, .108)], 'teinte', L=.8); [volute(c+s*.07, y-.125, .39, .055, s=s, e=.035, plan='xz', m='or') for s in S2]
                tube([(-w+.02, .10, 1.52), (w-.02, .10, 1.52)], .014, 'laiton', 7, L=9); XX = np.linspace(-w+.02, w-.02, 31 if not MOB else 17); nappe([[(x, .10+.018*math.sin(x*38), z) for x in XX] for z in (.80, 1.16, 1.51)], 'voile', vers=(0, -1, 0), L=9)   # le brise-bise de lin
    w = WB; G.objet(N('b_bras')); boite('carreau', 'creme')   # la salle : les banquettes de moleskine, les grandes glaces, les nappes blanches, les globes
    for s in S2:
        nappe([[(s*(w-.012), y, z) for y in (.1, 3.2)] for z in (.1, 1.45)], 'chene', vers=(-s, 0, 0)); bx(*sorted((s*w, s*(w-.36))), 1.0, 3.0, .1, .50, 'rouge', .05); bx(*sorted((s*w, s*(w-.12))), 1.0, 3.0, .48, 1.08, 'rouge', .04); bx(*sorted((s*w, s*(w-.05))), .9, 3.1, 1.44, 1.50, 'chenef', .01)
        with G.at(s*(w-.015), 2.0, 2.15, rz=-s*pi/2): nappe([[(x, -.004, z) for x in (-.85, .85)] for z in (-.52, .52)], 'miroir', vers=(0, -1, 0)); profil([(-.92, -.58), (.92, -.58), (.92, .58), (-.92, .58)], [(0, 0), (0, .035), (.03, .05), (.07, .015)], 'or', L=9)
        if not LOIN: tube([(s*(w-.14), 1.0, 1.24), (s*(w-.14), 3.0, 1.24)], .014, 'laiton', 6, L=9); [boule(s*(w-.115), y, z, .014, 'laiton', nu=5, nv=3) for y in np.arange(1.15, 3, .23) for z in (.66, .88)]
    bx(-w, w, 3.0, 3.2, .1, 1.1, 'chene', .02); nappe([[(x, 3.1, z) for x in (-w+.1, w-.1)] for z in (1.35, 2.8)], 'miroir', vers=(0, -1, 0)); profil([(-w+.06, 1.3), (w-.06, 1.3), (w-.06, 2.86), (-w+.06, 2.86)], [(0, -3.1), (0, -3.05), (.05, -3.03), (.10, -3.09)], 'or', L=9)
    for x, y in ((-.36, 1.35), (.36, 1.35), (-.36, 2.35), (.36, 2.35)):
        bx(x-.20, x+.20, y-.28, y+.28, .80, .83, 'blanc', .008); [nappe([[(x+t*.21+.012*math.sin(q*40)*(1-k), y+q, .82-.34*k) for q in np.linspace(-.29, .29, 11 if not LOIN else 2)] for k in (0, 1)], 'blanc', vers=(t, 0, 0), L=9) for t in S2]; [nappe([[(x+q, y+t*.29, .82-.34*k) for q in (-.21, .21)] for k in (0, 1)], 'blanc', vers=(0, t, 0), L=9) for t in S2]; tube([(x, y, .1), (x, y, .8)], .03, 'fonte', 6, L=9)
        if LOIN: continue
        for t in S2: lathe(x, y+t*.16, .832, [(.07, 0), (.10, .008), (.10, .012), (.06, .006), (0, .006)], 'miroir', 14, L=9); lathe(x+.12, y+t*.10, .832, [(.026, 0), (.004, .008), (.004, .07), (.03, .10), (.028, .15)], 'miroir', 8, L=9)
        bouteille(x-.10, y, .83, 0); lathe(x+.02, y, .83, [(.02, 0), (.028, .04), (.018, .08)], 'or', 8, L=9); [boule(x+.02+.02*math.cos(a), y+.02*math.sin(a), .93, .017, 'gera', nu=6, nv=4) for a in (0, 2, 4)]
    tube([(0, 1.7, 2.75), (0, 1.7, 3.42)], .012, 'laiton', 5, L=9)   # le lustre à quatre globes
    for a in np.arange(4)*pi/2+.4: lisr([(0, 1.7, 2.80), (.16*math.cos(a), 1.7+.16*math.sin(a), 2.68), (.28*math.cos(a), 1.7+.28*math.sin(a), 2.80)], .012, 'laiton', 5, 3); boule(.28*math.cos(a), 1.7+.28*math.sin(a), 2.90, .085, 'lampe', nu=10, nv=7)
    LAMPES[N('b_bras')] = [(0, 1.3, 2.5), (0, 2.4, 2.5)]
def fleuriste():
    w = WB; G.objet(N('b_fleur')); boite('carreau', 'verdure'); R = np.random.default_rng(11); C = (('gera', 'l0'), ('l3', 'pain2'), ('gera2', 'creme'), ('blanc', 'creme'), ('l4', 'l6'), ('l8', 'gera'))
    def bouquet(x, y, z, r, k, h=.34):   # le seau de zinc, les feuilles, les têtes de fleurs
        lathe(x, y, z, [(r*.72, 0), (r, h), (r*1.05, h), (r*1.05, h+.015)], 'zinc', 10 if not LOIN else 6, L=9)
        if LOIN: boule(x, y, z+h+r*.7, r*1.25, C[k % 6][0], (1, 1, .8), 7, 4); return
        boule(x, y, z+h+r*.45, r*1.05, 'feuille2', (1, 1, .8), 9, 6)
        for i in range(11 if not MOB else 7): a, q = i*2.4, math.sqrt((i+.5)/11); p = (x+r*1.35*q*math.cos(a), y+r*1.35*q*math.sin(a), z+h+r*(1.55-.75*q*q)); boule(*p, r*.32, C[k % 6][i % 2], (1, 1, .75), 6, 3); i % 3 == 0 and feuille((p[0], p[1], p[2]-.03), (math.cos(a), math.sin(a), .3), r*.6, r*.25, 'feuille')
    for j, (y, z) in enumerate(((.34, .1), (.70, .42), (1.06, .74), (2.9, .95), (2.9, 1.55))):
        j and bx(-w+.02, w-.02, y-.18, y+.18 if j < 3 else 3.2, (z-.34 if j < 3 else z-.04), z, 'latte_' if False else 'chene', .01); [bouquet(x, y, z, .105, i*2+j, .24) for i, x in enumerate(np.linspace(-w+.16, w-.16, 6))]
    bx(-.55, .55, 1.75, 2.25, .1, .98, 'chene', .02); [bouquet(s*.36, 2.0, .98, .09, 2+s, .2) for s in S2]
    if not LOIN:
        for i in range(9): x = -w+.1+i*(2*w-.2)/8; lisr([(x, .32, 3.40), (x+.04, .30, 3.12), (x-.03, .34, 2.86+.12*(i % 3))], .006, 'feuille2', 4, 3); [feuille((x+R.normal(0, .02), .32, 3.34-.07*q), (R.normal(), R.normal(), -.6), .10, .05, ('feuille', 'feuille2')[q % 2]) for q in range(7)]
    globe(0, 1.5, 2.75)
def boite(sol, murs, plafond='creme'):   # la pièce derrière la vitrine
    w = WB-.018; nappe([[(x, y, .10) for x in np.linspace(-w, w, 4)] for y in np.linspace(.05, 3.2, 5)], sol, vers=(0, 0, 1)); nappe([[(x, y, 3.42) for x in np.linspace(-w, w, 4)] for y in np.linspace(.05, 3.2, 5)], plafond, vers=(0, 0, -1)); nappe([[(x, 3.2, z) for x in np.linspace(-w, w, 4)] for z in np.linspace(.1, 3.42, 6)], murs, vers=(0, -1, 0)); [nappe([[(s*w, y, z) for y in np.linspace(.05, 3.2, 5)] for z in np.linspace(.1, 3.42, 6)], murs, vers=(-s, 0, 0)) for s in S2]
    if sol == 'carreau' and not LOIN: [nappe([[(-w+(i+.5+a)*2*w/6, .05+(j+.5+b)*3.15/10, .104) for a in (-.5, .5)] for b in (-.5, .5)], 'carreau2', vers=(0, 0, 1), L=9) for i in range(6) for j in range(10) if (i+j) % 2]
def globe(x, y, z, r=.13): tube([(x, y, z+r), (x, y, 3.42)], .010, 'laiton', 5, L=9); boule(x, y, z, r, 'lampe', nu=12, nv=8); LAMPES[G.cur] = LAMPES.get(G.cur, [])+[(x, y, z-.25)]; lathe(x, y, z+r*.8, [(.05, 0), (.05, .05), (.015, .09)], 'laiton', 8, L=9)
LAMPES = {}
def bouteille(x, y, z, k): h = .27+.04*(k % 3); lathe(x, y, z, [(.036, 0), (.036, h*.58), (.013, h*.76), (.013, h), (.016, h)], ('bout', 'ambre', 'miroir', 'rouge', 'bout')[k % 5], 6, L=9)
def rayon(x0, x1, y, z, h=.24, prof=.18, axe='x', s=1):   # une rangée de livres, tous différents
    u = x0+.01
    while u < x1-.03:
        e = R_.uniform(.022, .055)*(1 if not MOB else 1.9)*(1 if not LOIN else 5); q = h*R_.uniform(.72, .98); d = prof*R_.uniform(.8, 1.); m = f'l{R_.integers(10)}'; e = min(e, x1-u)
        if R_.random() > .05: (brut(u, u+e-.003, y, y+d, z, z+q, m) if axe == 'x' else G.add([(s*(y-d), v, h_) for v in (u, u+e-.003) for h_ in (z, z+q)]+[(s*y, v, z+q) for v in (u, u+e-.003)]+[(s*y, v, z) for v in (u, u+e-.003)], [np.array([[0, 2, 3, 1], [1, 3, 5, 4], [0, 1, 4, 6], [2, 7, 5, 3]])], m, L=9, ang=20, dehors=True))
        u += e
def boutiques():
    w = WB
    G.objet(N('b_cafe')); boite('carreau', 'creme')   # le café : le zinc, le percolateur, les bouteilles devant la glace, la banquette de moleskine rouge
    [nappe([[(s*(w-.012), y, z) for y in (.1, 3.2)] for z in (.1, 1.15)], 'chene', vers=(-s, 0, 0)) for s in S2]; bx(-w, w, 3.05, 3.2, 1.35, 2.75, 'chenef', .02); nappe([[(x, 3.04, z) for x in (-w+.08, w-.08)] for z in (1.42, 2.68)], 'miroir', vers=(0, -1, 0)); [bx(-w+.05, w-.05, 2.88, 3.06, z, z+.03, 'chene', .008) for z in (1.40, 1.82, 2.24)]
    LOIN or [bouteille(x, 2.96, z+.03, int(R_.integers(9))) for z in (1.40, 1.82, 2.24) for x in np.arange(-w+.12, w-.08, .095 if not MOB else .19)]
    bx(-w+.05, w-.3, 2.05, 2.5, .1, 1.14, 'chene', .02); bx(-w+.02, w-.26, 1.98, 2.56, 1.14, 1.20, 'etain', .025); LOIN or [profil_(x, 2.05) for x in (-.5, -.02, .42)]; LOIN or tube([(-w+.06, 1.93, .30), (w-.32, 1.93, .30)], .022, 'laiton', 7, L=9)
    bx(-.62, -.10, 2.14, 2.46, 1.20, 1.62, 'etain', .05); LOIN or [tube([(x, 2.12, 1.40), (x, 2.04, 1.36)], .022, 'noir', 6, L=9) for x in (-.5, -.24)]; LOIN or tube([(.22, 2.3, 1.2), (.22, 2.3, 1.50), (.22, 2.16, 1.55)], .022, 'laiton', 7, L=9); LOIN or [lathe(.36+.08*k, 2.22, 1.20, [(.026, 0), (.006, .02), (.006, .07), (.03, .10), (.028, .16)], 'miroir', 7, L=9) for k in range(3)]
    for x, y in ((-.42, .75), (.44, .95)): gueridon(x, y, .1); [chaise(x+s*.42, y, .1, s*pi/2) for s in S2]
    bx(w-.42, w, 1.4, 2.0, .1, .55, 'rouge', .05); bx(w-.10, w, 1.4, 2.0, .5, 1.1, 'rouge', .04); globe(0, 1.2, 2.75); LOIN or globe(-.4, 2.5, 2.9, .09)
    G.objet(N('b_livre')); boite('chene', 'verdure')   # la librairie : les rayonnages du sol au plafond, la table des bouquins, l'échelle
    for j, z in enumerate(np.arange(.16, 3.05, .31 if not LOIN else .62)):
        bx(-w, w, 2.92, 3.2, z-.03, z, 'chenef', .005, L=.9); rayon(-w+.03, w-.03, 2.95, z, .26 if not LOIN else .5)
        for s in S2: bx(*sorted((s*w, s*(w-.24))), .55, 2.92, z-.03, z, 'chenef', .005, L=.9); rayon(.58, 2.88, w-.02, z, .26 if not LOIN else .5, axe='y', s=s)
    for s in S2: [bx(*sorted((s*w, s*(w-.25))), y-.015, y+.015, .1, 3.1, 'chenef', .005, L=.9) for y in (.55, 1.33, 2.12, 2.9)]
    bx(-.42, .42, .85, 1.75, .78, .84, 'chene', .015); [bx(x-.03, x+.03, y-.03, y+.03, .1, .78, 'chene', .01) for x in (-.36, .36) for y in (.92, 1.68)]
    if not LOIN:
        for i in range(12):
            x, y = -.30+.20*(i % 4), 1.0+.27*(i//4); [bx(x-.07, x+.07, y-.10, y+.10, .84+.03*k, .868+.03*k, f'l{R_.integers(10)}', .003, L=9) for k in range(int(R_.integers(1, 5)))]
        [tube([(.30+.0*k, 2.62-.0*k, .1) if False else (x, 2.35, .1), (x, 2.86, 2.9)], .020, 'chene', 5, L=9) for x in (.12, .48) for k in (0,)]; [tube([(.12, 2.35+.51*t, .1+2.8*t), (.48, 2.35+.51*t, .1+2.8*t)], .014, 'chene', 5, L=9) for t in np.linspace(.1, .9, 8)]
        # les beaux livres en vitrine, sur leurs lutrins
        for i, x in enumerate((-.62, -.32, 0, .32, .62)):
            with G.at(x, .30, .72, rx=-.30): bx(-.11, .11, -.012, .012, 0, .30, f'l{(i*3+1) % 10}', .004, L=9); bx(-.075, .075, -.015, -.011, .20, .25, 'creme', .001, L=9); bx(-.05, .05, -.015, -.011, .05, .14, 'or', .001, L=9)
    bx(-w, w, .12, .50, .1, .70, 'chene', .01); globe(0, 1.3, 2.65)
    G.objet(N('b_souv')); boite('carreau', 'creme')   # les souvenirs : tours Eiffel, cartes postales, assiettes, boules à neige, bérets
    [bx(-w, w, .14+.34*k, .48+.34*k, .1, .55+.26*k, 'rouge', .012) for k in range(3)]
    def eiffel(x, y, z, h, m):
        for sx in S2:
            for sy in S2: tube([(x+sx*h*.20, y+sy*h*.20, z), (x+sx*h*.11, y+sy*h*.11, z+h*.26), (x+sx*h*.045, y+sy*h*.045, z+h*.55), (x, y, z+h)], [h*.040, h*.030, h*.018, h*.008], m, 4, L=9)
        [bx(x-h*a, x+h*a, y-h*a, y+h*a, z+h*q, z+h*(q+.03), m, .002, L=9) for a, q in ((.14, .25), (.07, .53), (.03, .88))]
    if not LOIN:
        for i, x in enumerate(np.arange(-w+.12, w-.05, .19)): eiffel(x, .30, .55, .20+.07*(i % 3), ('laiton', 'noir', 'etain')[i % 3]); lathe(x+.02, .66, .81, [(.05, 0), (.045, .02)], 'noir', 8, L=9); boule(x+.02, .66, .87, .048, 'miroir', nu=9, nv=6); eiffel(x+.02, .66, .83, .07, 'laiton')
        for x in (-.55, -.18, .18, .55): lathe(x, 1.0, 1.07, [(.10, 0), (.13, .03), (.10, .07), (.03, .085), (.01, .11)], ('rouge', 'noir', 'l1', 'creme')[int(x*3+2) % 4], 12, L=9)
        for s in S2:   # les tourniquets de cartes, les assiettes au mur
            for z in np.arange(.75, 2.1, .19):
                for k in range(8): a = k*pi/4; bx_ = (s*.60+.17*math.cos(a), 1.75+.17*math.sin(a)); G.add([(bx_[0]-.06*math.sin(a), bx_[1]+.06*math.cos(a), z), (bx_[0]+.06*math.sin(a), bx_[1]-.06*math.cos(a), z), (bx_[0]+.06*math.sin(a), bx_[1]-.06*math.cos(a), z+.16), (bx_[0]-.06*math.sin(a), bx_[1]+.06*math.cos(a), z+.16)], [np.array([[0, 1, 2, 3]])], f'l{R_.integers(10)}', L=9)
            tube([(s*.60, 1.75, .1), (s*.60, 1.75, 2.35)], .02, 'etain', 6, L=9)
    for i in range(3 if LOIN else 12): x = -.66+(i % 4)*.44; z = 1.35+(i//4)*.55; lathe_ = [(x+r*math.cos(t), 3.17-d, z+r*math.sin(t)) for r, d in ((.17, .03), (.12, 0)) for t in np.linspace(0, 2*pi, 13)]; nappe(np.array(lathe_).reshape(2, 13, 3), ('l1', 'or', 'blanc')[i % 3], vers=(0, -1, 0), L=9); nappe([[(x+r*math.cos(t), 3.165, z+r*math.sin(t)) for t in np.linspace(0, 2*pi, 13)] for r in (.12, .001)], ('blanc', 'l5', 'l9')[i % 3], vers=(0, -1, 0), L=9)
    globe(0, 1.3, 2.75)
    G.objet(N('b_galerie')); boite('chene', 'rouge')   # la galerie d'estampes : les cadres dorés, le chevalet, le guéridon
    def cad(x, z, a, b, k, y=3.17):
        with G.at(x, y, z):
            profil([(-a, -b), (a, -b), (a, b), (-a, b)], [(0, 0), (0, .03), (.02, .045), (.05, .02), (.055, .005)], 'or', L=9); nappe([[(X, -.006, Z) for X in np.linspace(-a+.05, a-.05, 3)] for Z in (-b+.05, -b*.15, b*.25, b-.05)], 'creme', vers=(0, -1, 0), L=9)
            if LOIN: return
            nappe([[(X, -.010, Z+.02*math.sin(X*30+k)) for X in np.linspace(-a+.09, a-.09, 9)] for Z in (-b+.09, -b*.1)], f'l{(k*3+2) % 10}', vers=(0, -1, 0), L=9); [nappe([[(X-.02, -.012, Z), (X+.02, -.012, Z)] for Z in (-b*.12, b*(.1+.45*abs(math.sin(k+X*9))))], f'l{(k+j) % 10}', vers=(0, -1, 0), L=9) for j, X in enumerate(np.linspace(-a+.13, a-.13, 5))]
    for i, (x, z, a, b) in enumerate(((-.50, 2.35, .30, .38), (.30, 2.40, .40, .30), (-.52, 1.45, .28, .34), (.05, 1.55, .22, .30), (.55, 1.50, .24, .36))): cad(x, z, a, b, i)
    for s in S2:
        for i, (y, z) in enumerate(((.95, 2.2), (1.7, 2.2), (2.45, 2.2), (.95, 1.3), (1.7, 1.3), (2.45, 1.3))):
            with G.at(s*(w-.02), y, z, rz=-s*pi/2): cad(0, 0, .27, .36, i+6, 0)
    if not LOIN:
        for x in (-.45, .42): [tube([(x+d, .55+e, .1), (x+d*.2, .62, 1.75)], .016, 'chene', 5, L=9) for d, e in ((-.25, 0), (.25, 0), (0, .45))]; bx(x-.26, x+.26, .50, .56, .80, .83, 'chene', .005, L=9); cad(x, 1.22, .26, .36, int(x*10)+9, .56)
    globe(0, 1.4, 2.8)
    G.objet(N('b_pain')); boite('carreau', 'carreau')   # la boulangerie-crèmerie : les baguettes debout, les miches, les gâteaux derrière la vitre bombée
    bx(-w, w, 3.0, 3.2, .8, .85, 'chene', .01); [bx(-w, w, 2.92, 3.2, z, z+.03, 'chene', .006) for z in (1.35, 1.80, 2.25)]
    if not LOIN:
        for i in range(17 if not MOB else 9): x = -w+.08+i*(1.55/(17 if not MOB else 9)); lisr([(x, 2.98, .86), (x+.01, 3.03, 1.15), (x+R_.normal(0, .015), 3.10, 1.33)], [.026, .034, .02], ('pain', 'pain2')[i % 2], 6, 3)
        for z in (1.38, 1.83, 2.28): [boule(x, 3.03, z+.075, .105, ('pain', 'pain2', 'pain')[int(R_.integers(3))], (1.1, .8, .72), 10, 7) for x in np.arange(-w+.15, w-.1, .245)]
    bx(-w+.04, w-.04, .25, .85, .1, .72, 'creme', .03); bx(-w+.04, w-.04, .25, .85, .72, .76, 'carreau', .01)
    if not LOIN:
        [bx(-w+.06, w-.06, y0, y1, z, z+.012, 'miroir', .003, L=9) for y0, y1, z in ((.45, .85, .98), (.60, .85, 1.20))]
        for i, x in enumerate(np.arange(-w+.14, w-.10, .135)):
            for j, (y, z) in enumerate(((.36, .76), (.54, .76), (.60, .992), (.76, .992), (.72, 1.212))):
                k = (i//2+j) % 5
                if k == 0: lathe(x, y, z, [(.050, 0), (.055, .025), (.045, .03), (0, .032)], 'pain', 9, L=9); [boule(x+.025*math.cos(a), y+.025*math.sin(a), z+.040, .014, 'gera', nu=5, nv=4) for a in np.arange(5)*1.257]
                elif k == 1: bx(x-.052, x+.052, y-.024, y+.024, z, z+.04, 'pain2', .015, L=9); bx(x-.050, x+.050, y-.020, y+.020, z+.036, z+.046, 'chenef', .006, L=9)
                elif k == 2: lisr([(x-.055, y+.025, z+.015), (x-.02, y-.012, z+.032), (x+.02, y-.012, z+.032), (x+.055, y+.025, z+.015)], [.008, .024, .024, .008], 'pain', 6, 3)
                elif k == 3: [bx(x-.045, x+.045, y-.03, y+.03, z+.013*q, z+.013*q+.011, ('pain2', 'creme')[q % 2], .002, L=9) for q in range(4)]
                else: boule(x, y, z+.022, .034, 'pain2', (1, 1, .7), 8, 5); boule(x, y, z+.055, .022, 'creme', (1, 1, .8), 8, 5)
    globe(0, 1.5, 2.7)
def profil_(x, y):
    with G.at(x, y, 0): profil([(-.19, .28), (.19, .28), (.19, 1.02), (-.19, 1.02)], [(0, 0), (.006, .018), (.025, .018), (.035, .002)], 'chenef', L=9)
def gueridon(x, y, z): lathe(x, y, z, [(.21, 0), (.20, .03), (.05, .06), (.028, .12), (.028, .62), (.06, .68), (.10, .70)], 'fonte', 9 if not LOIN else 6, L=9); lathe(x, y, z+.70, [(.30, 0), (.31, .012), (.31, .030), (.29, .036), (0, .036)], 'laiton' if False else 'creme', 16 if not LOIN else 8, L=9); tube([(x+.31*math.cos(t), y+.31*math.sin(t), z+.718) for t in np.linspace(0, 2*pi, 17 if not LOIN else 9)], .012, 'laiton', 5, L=9)
def chaise(x, y, z, a, dossier='rouge'):   # la chaise de bistrot : le rotin cintré, l'assise tressée à damier
    with G.at(x, y, z, rz=a):   # regarde vers -Y
        t_ = lambda *Q, r=.013: lisr(Q, r, 'pain', 5 if not MOB else 4, 4 if not LOIN else 1)
        for s in S2: t_((s*.19, -.19, 0), (s*.18, -.18, .25), (s*.185, -.18, .45)); t_((s*.20, .22, 0), (s*.185, .19, .30), (s*.185, .19, .50), (s*.17, .24, .78), (s*.08, .265, .88), (0, .27, .89)); LOIN or t_((s*.182, -.18, .20), (s*.182, .19, .20), r=.009)
        LOIN or t_((-.18, -.18, .24), (.18, -.18, .24), r=.009)
        n = 1 if LOIN else (7 if not MOB else 4); h = lambda u, v: (u*.20, v*.20, .452-.012*(1-u*u)*(1-v*v)); [nappe([[h(-1+2*(i+a_)/n, -1+2*(j+b)/n) for a_ in (0, 1)] for b in (0, 1)], (dossier, 'creme')[(i+j) % 2], vers=(0, 0, 1), L=9) for i in range(n) for j in range(n)]; nappe([[h(u, v)-np.array([0, 0, .012]) for u in (-1, 1)] for v in (-1, 1)], 'pain', vers=(0, 0, -1), L=9)
        LOIN or tube([(-.2, -.2, .45), (.2, -.2, .45), (.2, .2, .45), (-.2, .2, .45), (-.2, -.2, .45)], .014, 'pain', 5, L=9)
        d = lambda u, v: (u*(.165-.05*max(0, v-.5)), .205+.055*v+.02*(1-u*u), .56+.28*v); [nappe([[d(-1+2*(i+a_)/n, (j+b)/n) for a_ in (0, 1)] for b in (0, 1)], (dossier, 'creme')[(i+j) % 2], vers=(0, -1, 0), L=9) for i in range(n) for j in range(n)]
def terrasse():
    G.objet(N('t_chaise')); chaise(0, 0, 0, 0); G.objet(N('t_chaisev')); chaise(0, 0, 0, 0, 'verdure')
    G.objet(N('t_table')); gueridon(0, 0, 0)
    if not LOIN: lathe(.10, .05, .738, [(.055, 0), (.06, .008), (.02, .01)], 'blanc', 10, L=9); lathe(.10, .05, .746, [(.022, 0), (.032, .02), (.034, .05), (.030, .05), (.028, .035), (0, .034)], 'blanc', 10, L=9); lathe(-.12, .08, .738, [(.040, 0), (.043, .10), (.028, .15), (.034, .19), (.030, .19), (.026, .13), (0, .10)], 'miroir', 10, L=9); lathe(-.03, -.14, .738, [(.055, 0), (.058, .025), (.050, .025), (.048, .010), (0, .010)], 'rouge', 10, L=9)
    G.objet(N('t_ecran')); l = 1.1   # le paravent de terrasse : le bois verni, le verre, la jardinière et ses buis
    [bx(x-.035, x+.035, -.035, .035, 0, 1.12, 'chene', .01, L=.9) for x in (-l/2, l/2)]; [bx(-l/2, l/2, -.03, .03, a, b, 'chene', .008, L=.9) for a, b in ((.04, .12), (.46, .52), (1.04, 1.12))]; nappe([[(x, 0, z) for x in (-l/2, l/2)] for z in (.12, .46)], 'chenef', vers=(0, -1, 0)); LOIN or [profil([(c-.21, .17), (c+.21, .17), (c+.21, .42), (c-.21, .42)], [(0, 0), (.006, .02), (.024, .02), (.034, .002)], 'chene', L=9) for c in (-.26, .26)]
    bx(-l/2, l/2, -.40, -.06, .02, .42, 'verdure', .02, L=.9); LOIN or [bx(-l/2+.03+i*.105, -l/2+.115+i*.105, -.415, -.39, .05, .39, 'verdure', .006, L=9) for i in range(10)]
    for i in range(7 if LOIN else (70 if MOB else 150)):
        if LOIN: boule(-.46+.153*i, -.23, .56, .16, ('feuille2', 'feuille')[i % 2], (1, .9, 1), 6, 4); continue
        x, y, z = R_.uniform(-.52, .52), -.23, .42; a, b = R_.uniform(0, 6.3), R_.uniform(-.4, 1.4); r = .17; q = np.array([x+.10*math.cos(a)*math.cos(b), y+r*math.sin(a)*math.cos(b), z+.10+.20*max(-.3, math.sin(b))]); d = R_.normal(0, 1, 3); d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1)); u /= np.linalg.norm(u)+1e-9; e = .042 if not MOB else .06; f = ('feuille', 'feuille2', 'feuille2', 'verdure')[i % 4]; G.add([q-u*e, q+d*e*.8, q+u*e, q-d*e*.8], [np.array([[0, 1, 2, 3]])], f, L=9)
        if i % 9 == 0: boule(*(q+[0, -.02, .03]), .028, ('gera', 'gera2')[i % 2], nu=6, nv=4)
def dome():   # le dôme d'angle : le tambour et ses œils-de-bœuf, la calotte d'ardoise nervurée de zinc, le lanternon et son épi
    G.objet(N('dome')); R1 = 2.25; n = 24 if not LOIN else 10; lathe(0, 0, .1, [(R1, 0), (R1, .25), (R1-.08, .32), (R1-.08, 1.75), (R1+.02, 1.82), (R1+.14, 1.95), (R1+.16, 2.05), (R1, 2.10)], 'taille', int(n/sculpt.FIN**.6)+1, L=.9)
    for q in range(8):
        a = q*pi/4
        with G.at(0, 0, 0, rz=a):
            if q % 2 == 0:
                with G.at(0, -R1+.02, 1.15, rx=pi/2): lathe(0, 0, 0, [(.62, 0), (.62, .10), (.54, .16), (.46, .13), (.44, .02)], 'taille', 16, L=9); lathe(0, 0, 0, [(.45, .0), (.45, .03)], 'noir', 14, L=9)
                bx(-.02, .02, -R1-.06, -R1, .72, 1.58, 'blanc', .004, L=9); bx(-.43, .43, -R1-.06, -R1, 1.13, 1.17, 'blanc', .004, L=9); LOIN or acanthe(0, -R1-.10, 1.62, .30, .26)
            else: bx(-.16, .16, -R1-.02, -R1+.2, .3, 1.8, 'taille', .02, L=.9)
    p = lambda t: ((R1-.12)*math.cos(t*pi/2*.93)**.85, 2.18+2.7*math.sin(t*pi/2*.93)); m = 12 if not LOIN else 5
    for j in range(m):
        (r0, z0), (r1, z1) = p(j/m), p((j+1.2)/m) if j < m-1 else p(1); k = 32 if not LOIN else 10
        for i in range(k): a0, a1 = (i+.5*(j % 2))*2*pi/k, (i+1+.5*(j % 2))*2*pi/k-(.012 if not LOIN else 0); G.add([((r0+.025)*math.cos(a0), (r0+.025)*math.sin(a0), z0), ((r0+.025)*math.cos(a1), (r0+.025)*math.sin(a1), z0), (r1*math.cos(a1), r1*math.sin(a1), z1), (r1*math.cos(a0), r1*math.sin(a0), z1)], [np.array([[0, 1, 2, 3]])], ('ardoise', 'ardoise2', 'ardoise')[(i*5+j*3) % 3], L=9)
    for q in range(8): a = q*pi/4+pi/8; tube([((p(t)[0]+.03)*math.cos(a), (p(t)[0]+.03)*math.sin(a), p(t)[1]) for t in np.linspace(0, 1, 9 if not LOIN else 4)], .055, 'zinc', 6, L=9)
    lathe(0, 0, 4.72, [(.62, 0), (.62, .12), (.42, .18), (.42, .82), (.58, .90), (.58, .98), (.36, 1.22), (.14, 1.50), (.08, 1.62), (.14, 1.74), (.05, 1.86), (.02, 2.7)], 'zinc', 14, L=9)
def angles():   # ce qui tourne au coin de la rue : l'origine est l'arête, la rue de face vers -y, la rue de côté vers +x
    tour = lambda prof, m='taille': nappe([[(0, -s, z), (s, -s, z), (s, 0, z)] for s, z in prof], m, L=9, vers=(1, -1, 0))
    G.objet(N('coin_corn')); z = -.62; [tour(q) for q in ([(0, z), (.05, z+.02), (.05, z+.10), (.09, z+.14), (.09, z+.20)], [(.09, z+.20), (.12, z+.20), (.12, z+.32), (.16, z+.34)], [(.16, z+.34), (.62, z+.50), (.66, z+.52), (.66, z+.62), (.70, z+.66), (.76, z+.74), (.78, z+.82), (.20, z+.86)])]; nappe([[(x, -y, .24) for x in (0, .77)] for y in (0, .77)], 'zinc', vers=(0, 0, 1)); LOIN or bx(.30, .52, -.52, -.30, z+.36, z+.48, 'taille', .02, L=9)
    G.objet(N('coin_cord')); tour([(0, -.14), (.05, -.12), (.08, -.05), (.12, -.02), (.12, .04), (0, .07)])
    G.objet(N('coin_rdc')); tour([(.02, HR-.40), (.08, HR-.37), (.08, HR-.30), (.16, HR-.26), (.30, HR-.16), (.32, HR-.13), (.32, HR-.04), (0, HR+.02)])
    for nm, prof in (('coin_e1', .78), ('coin_e4', .66)):
        G.objet(N(nm)); tour([(0, -.16), (prof-.10, -.16), (prof-.08, -.11), (prof-.03, -.08), (prof, -.05), (prof, .02), (prof-.02, .05)]); nappe([[(x, -y, .05) for x in (0, prof-.02)] for y in (0, prof-.02)], 'taille', vers=(0, 0, 1)); d = prof-.07; fer(0, d, -d, .06, 1.0, d/2)
        with G.at(d, 0, 0, rz=pi/2): fer(-d, 0, 0, .06, 1.0, d/2)
        lathe(d, -d, .05, [(.03, 0), (.03, .95), (.045, .97), (.05, 1.02), (.03, 1.06), (0, 1.08)], 'fonte', 8 if not LOIN else 4, L=9)
def cote_rue():   # le rez-de-chaussée du côté sans boutique : le bossage, la baie à grille de fer, le soupirail ; le pilier entre deux baies
    n = 8; e = (HR-.95-.42)/n; G.objet(N('pilier')); bx(-.47, .47, -.13, .0, 0, .42, 'socle', .03, L=1.); nappe([[(x, -.03, z) for x in (-.45, .45)] for z in (.4, 3.55)], 'mur', vers=(0, -1, 0)); bande(-.49, .49, [(.10, HR-.95), (.15, HR-.92), (.15, HR-.84), (0, HR-.82)])
    [bx(-.45, .45, -.10, .02, .42+i*e+.014, .42+(i+1)*e-.014, 'taille', .024, L=.6) for i in range(n)] if not LOIN else bx(-.45, .45, -.10, .02, .42, HR-.95, 'taille', .001, L=9)
    G.objet(N('refend')); w, a, b = .52, 1.02, 3.02; mur(a, b, w, 3.52, .30, -WB, WB); cadre(w, a, b, .16, .08); bx(-WB, WB, -.09, .0, 0, .42, 'socle', .03, L=1.); bande(-w-.26, w+.26, [(0, a-.18), (.10, a-.13), (.16, a-.06), (.16, a), (0, a+.02)])
    LOIN or [bx(*sorted((s*x0, s*WB)), -.028, .0, .42+i*e+.012, .42+(i+1)*e-.012, 'taille', .014, L=.7) for s in S2 for i in range(n) for x0 in ((w+.18 if .42+(i+1)*e > a-.2 else .012),)]
    if not LOIN: mascaron(0, -.12, b+.14, .15); [bx(-.30, .30, -.10, -.085, z, z+.02, 'fonte', .003, L=9) for z in (.12, .30)]; nappe([[(x, -.094, z) for x in (-.28, .28)] for z in (.12, .31)], 'noir', vers=(0, -1, 0)); [tube([(x, -.105, .11), (x, -.105, .33)], .010, 'fonte', 5, L=9) for x in np.linspace(-.26, .26, 8)]
    else: bx(-.12, .12, -.16, .0, b-.02, b+.27, 'sculpte', .02)
    nappe([[(x, .22, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0)); [nappe([[(x, .19, z) for x in sorted((s*.12, s*w))] for z in (a, b)], 'voile', vers=(0, -1, 0), L=9) for s in S2]; [bx(*sorted((s*w, s*(w-.07))), .10, .16, a, b, 'blanc', .008, L=9) for s in S2]; bx(-.04, .04, .09, .16, a, b, 'blanc', .008, L=9); [bx(-w, w, .10, .16, z-.03, z+.03, 'blanc', .008, L=9) for z in ((a+.03, a+.7, a+1.35, b-.03) if not LOIN else (a+.9,))]
    for x in np.linspace(-w+.05, w-.05, 7 if not LOIN else 5): tube([(x, -.02, a), (x, -.02, b)], .012 if not LOIN else .016, 'fonte', 6 if not LOIN else 3, L=9)   # la grille : barreaux, traverses, anneaux, volutes, fers de lance
    for z in (a+.20, a+.44, b-.44, b-.20): bx(-w, w, -.035, -.005, z-.012, z+.012, 'fonte', .003, L=9)
    if not LOIN: x_ = np.linspace(-w+.05, w-.05, 7); [tube([((x_[i]+x_[i+1])/2+.055*math.cos(t), -.02, z+.055*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .008, 'fonte', 5, L=9) for i in range(6) for z in (a+.32, b-.32)]; [volute(s*.10, -.03, a+1.0, .10, s, 'fonte', .018, 'xz', q) for s in S2 for q in S2]; boule(0, -.03, a+1.0, .035, 'fonte', nu=8, nv=6)
N = lambda n: n+('_l' if LOIN else '')
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; etages(); haut(); rez(); boutiques(); terrasse(); dome(); brasserie(); fleuriste(); angles(); cote_rue()
tout(False); tout(True)
for n_ in ('dev', 'devp', 'bras', 'brasp', 'bandeau', 'store'):   # ce qui n'est pas peint à la couleur de la boutique (dorures, cuivres, rideaux) : à part, sans teinte
    for q_ in ('', '_l'): A_ = G.objs[n_+q_]; G.objs[n_+'o'+q_] = [e for e in A_ if not e[2].startswith('teinte')]; G.objs[n_+q_] = [e for e in A_ if e[2].startswith('teinte')]
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/haussmann.pkl'; VU = ('verre', 'antenne')
    if MOB:
        A = pickle.load(open(TMP, 'rb')); [D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3))) if n.startswith(VU) else copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith(VU): D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3))); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]] if n[:-2] in D0 else D0[n[:-3]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; bou = n.startswith('b_'); c_.max_bounces = 4 if bou else 2; c_.diffuse_bounces = 3 if bou else 1; pl = []
            fond((1, 1, 1), .25 if bou else 1.)
            if bou: pl = [((-WB, 3.3, 0), (WB, 3.3, 0), (WB, 3.3, 3.6), (-WB, 3.3, 3.6))]; [lampe(q, 60, (1, 1, 1), .16) for q in LAMPES.get(n, [(0, 1.5, 2.5)])]
            elif n not in ('chem', 'terrasson', 'toit', 'toitd', 'toitg', 'dome') and not n.startswith('coin') and n[0] != 't': pl = [((-9, .45, -9), (9, .45, -9), (9, .45, 9), (-9, .45, 9))] if n not in ('pile', 'bandeau', 'imposte', 'store', 'cochere') else [((-9, 0, 0), (9, 0, 0), (9, -9, 0), (-9, -9, 0))]
            elif n[:2] == 't_': pl = [((-9, -9, -.01), (9, -9, -.01), (9, 9, -.01), (-9, 9, -.01))]
            for q in pl: me = bpy.data.meshes.new('fond'); me.from_pydata(q, [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.06).mean(1, keepdims=True)
            if bou: J = np.clip(J*.40/np.median(J), 0, .9)
            D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/haussmann{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

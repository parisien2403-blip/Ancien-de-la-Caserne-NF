# Le Corbier, le bout de la station : la passerelle couverte, le grand escalier de fer, La Bouille et Le Sinoze, le petit cinéma, Le Refuge et son feu de bois
#   python corbier_bout.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_pre.py').read().split('\nR0 = 7.5')[0])
for n, c, k in (('bri', '#a8593c', dict(tex='taille', ech=.5)), ('suie', '#2a2320', {}), ('brs', '#ff9a3a', {}), ('flam', '#ffc65a', {}), ('nuitc', '#16182e', {}), ('orca', '#e8862a', {}), ('lune', '#f2ecc8', {}), ('viob', '#4a2a6a', {}), ('vfan', '#8fd8a0', {}), ('cineb', '#4a1218', {}), ('cinen', '#1c1416', {}), ('dorc', '#d8a83a', {})): mat(n, c, **k)
def decoupe(a, b, y, z, h, m='banb', e=.014, pas=.21, l=.6):   # une balustrade de planches découpées
    n = max(2, round((b-a)/(.6 if LOIN else pas)))
    for i in range(n):
        x = a+(i+.5)*(b-a)/n; r = (b-a)/n/2*.90; s_ = [(0, 1), (.26, 1), (.36, .5), (.48, 1), (.62, 1), (.73, .5), (.84, 1), (1, 1)] if not LOIN else [(0, 1), (1, 1)]; Q = [(x+r*q, z+h*v) for v, q in s_]+[(x-r*q, z+h*v) for v, q in s_[::-1]]; k = len(Q)
        G.add([(u, y-e, v) for u, v in Q]+[(u, y+e, v) for u, v in Q], [np.array([list(range(k))]), np.array([list(range(k, 2*k))[::-1]]), np.array([[j, j+k, (j+1) % k+k, (j+1) % k] for j in range(k)])], m, L=l, ang=20)
def passerelle():   # un module de 3,2 m, au dessin d'origine (10.515) : planches rouge-brun debout, une grande vitre par travée, toit de bardeaux clairs, tablier de béton
    w = 1.6; mat('rgb', '#7e3c22', tex='bardage', ech=2.2); mat('rgc', '#4e2415'); mat('vpa', '#8a9aa4'); mat('vpb', '#b4bfc5'); mat('bar1', '#9a7a60'); mat('bar2', '#7a5a44'); mat('bar3', '#a88a6e')
    G.objet(N('p_pas'))
    lz(-w, w, -1.62, 1.62, -.02, .50, 'bet2', .02, L=1.4)
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r):
            nP = 3 if LOIN else 15; lames(-w, w, -1.64, -1.56, .50, 1.30, 'rgb', nP, .008, 4); lames(-w, w, -1.64, -1.56, 2.36, 2.80, 'rgb', nP, .008, 6); [lames(*q, -1.64, -1.56, 1.30, 2.36, 'rgb', 1 if LOIN else 2, .008, 8) for q in ((-w, -1.10), (1.10, w))]
            [lz(*q, -1.70, -1.56, *z, 'rgc', .012, L=9) for q, z in (((-1.14, 1.14), (1.24, 1.33)), ((-1.14, 1.14), (2.33, 2.42)), ((-1.14, -1.02), (1.33, 2.33)), ((1.02, 1.14), (1.33, 2.33)))]; lz(-1.18, 1.18, -1.74, -1.56, 1.20, 1.245, 'rgc', .01, L=9)
            nappe([[(x, -1.60, z) for x in (-1.02, 1.02)] for z in (1.33, 2.33)], 'vpa', vers=(0, -1, 0), L=9); nappe([[(x, -1.605, z) for x in (-.92, -.42)] for z in (1.41, 2.25)], 'vpb', vers=(0, -1, 0), L=9)
    G.objet(N('p_past')); b, z, h = 2.05, 2.46, 1.24
    for s in S2:
        if LOIN: G.add([(-w, s*b, z), (w, s*b, z), (w, 0, z+h), (-w, 0, z+h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'bar1', L=9); continue
        g = np.random.default_rng(11+s); r = 12; k = 16
        for j in range(r):
            t0, t1 = j/r, min(1, (j+1.15)/r)
            for i in range(k):
                x0 = -w+(i+(j % 2)*.5-.25)*2*w/k; x0, x1 = max(-w, x0+.004), min(w, x0+2*w/k-.004); d = g.uniform(0, .010)
                if x1 > x0: y0, z0, y1, z1 = s*b*(1-t0), z+h*t0+.035+d, s*b*(1-t1), z+h*t1+.012; G.add([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1), (x0, y0, z0-.028), (x1, y0, z0-.028)], [np.array([[0, 1, 2, 3], [4, 5, 1, 0]] if s < 0 else [[3, 2, 1, 0], [0, 1, 5, 4]])], ('bar1', 'bar2', 'bar3')[int(g.integers(3))], L=9)
        G.add([(-w, s*b, z), (w, s*b, z), (w, 0, z+h), (-w, 0, z+h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'rgc', L=9)
    lz(-w, w, -.15, .15, z+h-.06, z+h+.12, 'rgc', .02, L=9); [lz(-w, w, *sorted((s*2.02, s*2.08)), z-.06, z+.05, 'rgc', .01, L=9) for s in S2]
    G.objet(N('p_pasb'))   # le bout côté tour : les planches rouge-brun, le cadre sombre des portes battantes
    for s in S2: lames(*sorted((s*1.12, s*1.64)), -.07, .07, .5, 2.62, 'rgb', 1 if LOIN else 3, .008, 5); lz(*sorted((s*1.03, s*1.13)), -.10, .10, .5, 2.72, 'rgc', .012, L=9)
    lz(-1.13, 1.13, -.10, .10, 2.60, 2.72, 'rgc', .012, L=9); lames(-1.62, 1.62, -.07, .07, 2.62, 3.58, 'rgb', 3 if LOIN else 16, .008, 6)
    G.objet(N('p_pasp')); lz(-.28, .28, -.28, .28, -6.4, 0, 'bet2', .03, L=1.4); lz(-.40, .40, -.40, .40, -.18, 0, 'bet2', .03, L=1.4)   # le pilier (la tête à zéro)
def fosse():   # le grand escalier de fer et sa trémie : la promenade est à z = 0, le bas à -6 ; il descend vers +y
    G.objet(N('gare_esc')); Y0, yA, yB = -6., -5.6, 12.; Z = lambda y: max(Y0, min(0, Y0*(y-yA)/(yB-yA))); nM = 32
    def murb(x, pts, s):   # un mur de béton banché, ses joints creux, ses trous de coffrage
        G.add([(x, y, z) for y, z in pts], [np.array([list(range(len(pts)))]), np.array([list(range(len(pts)))[::-1]])], 'bet2', L=1.4)
    for s in S2:
        murb(s*2.4, [(yA, 0), (1.2, 0), (1.2, Z(1.2)-.5), (yA, -.5)], s); lz(*sorted((s*2.38, s*2.62)), yA, 1.2, -.02, .12, 'sdal', .02, L=1.2)
        murb(s*6., [(1.2, 0), (20, 0), (20, Y0-.3), (yB-1.4, Y0-.3), (1.2, Z(1.2)-.9)], s); lz(*sorted((s*5.98, s*6.25)), 1.2, 20.1, -.02, .12, 'sdal', .02, L=1.2); lz(*sorted((s*2.4, s*6.)), 1.1, 1.3, Z(1.2)-.6, 0, 'bet2', .02, L=1.4)
        LOIN or [lz(*sorted((s*5.97, s*6.01)), y-.015, y+.015, max(Y0, Z(y)), 0, 'gris1', 0, L=9) for y in np.arange(3.6, 20, 2.4)]
    lz(-6, 6, 19.85, 20.15, Y0, 0, 'bet2', .02, L=1.4)
    for k in range(nM):   # les marches de caillebotis : le cadre, les barreaux, le nez
        y, z = yA+(yB-yA)*k/nM, Y0*(k+1)/nM; d = (yB-yA)/nM
        if LOIN: lz(-1.6, 1.6, y, y+d+.04, z-.04, z, 'grf', 0, L=9); continue
        lz(-1.6, 1.6, y-.02, y+.02, z-.05, z+.005, 'jtel' if k in (0, nM-1) else 'grt', .004, L=9); lz(-1.6, 1.6, y+d, y+d+.03, z-.05, z, 'grf', .004, L=9); [lz(-1.6, 1.6, y+.06+j*.085, y+.078+j*.085, z-.035, z-.002, 'grf', 0, L=9) for j in range(6)]; [lz(x-.006, x+.006, y, y+d, z-.03, z-.006, 'grt', 0, L=9) for x in np.arange(-1.4, 1.5, .4)]
    for s in S2:
        poutre((s*1.66, yA, -.20), (s*1.66, yB, Y0-.20), .34, .34, .07, 'grt', (0, 0, 1))
        for q, r in ((1.0, .034), (.62, .016), (.32, .016)): tube([(s*1.72, yA-.25, q), (s*1.72, yA, q), (s*1.72, yB, Y0+q), (s*1.72, yB+.35, Y0+q)], r, 'ac', F_(9, 5), L=9)
        for k in range(11): t = k/10; tube([(s*1.72, yA+(yB-yA)*t, Y0*t-.15), (s*1.72, yA+(yB-yA)*t, Y0*t+1.0)], .024, 'ac', F_(8, 5), L=9)
        for y in np.linspace(yA+.05, 1.1, 5): tube([(s*2.5, y, .1), (s*2.5, y, 1.08)], .026, 'ac', F_(8, 5), L=9); LOIN or lathe(s*2.5, y, .12, [(.06, 0), (.055, .012), (.03, .016)], 'ac', 9, L=9)
        [tube([(s*2.5, yA+.05, z), (s*2.5, 1.1, z)], r, 'ac', F_(9, 5), L=9) for z, r in ((1.08, .034), (.76, .015), (.44, .015))]
    [lz(x-.02, x+.02, 19.5, 19.55, Y0, Y0+1.0, 'blanc_', .004, L=9) for x in np.arange(-5.8, 5.9, .8 if LOIN else .22)]; lz(-6, 6, 19.47, 19.58, Y0+.96, Y0+1.04, 'blanc_', .01, L=9)
    LOIN or [(lathe(s*1.72, yA-.25, 0, [(.05, 0), (.03, .02), (.026, 1.0)], 'ac', 8, L=9)) for s in S2]
def signes():
    G.objet(N('p_tote'))   # le totem de bois : le chapeau, les sommets découpés, les planchettes gravées
    lz(-.60, .60, -.30, .30, -.3, .30, 'pierre', .04, L=.9); [lz(s*.46-.07, s*.46+.07, -.09, .09, .2, 2.75, 'madf', .02, L=2) for s in S2]; lz(-.40, .40, -.05, .05, .42, 2.70, 'madr', .012, L=2)
    X = [(-.34, 2.16), (-.20, 2.42), (-.11, 2.30), (.06, 2.58), (.20, 2.34), (.26, 2.40), (.34, 2.16)]; G.add([(x, -.085, z) for x, z in X]+[(x, -.05, z) for x, z in X], [np.array([list(range(7))[::-1]]), np.array([[j, (j+1) % 7, (j+1) % 7+7, j+7] for j in range(7)])], 'nei', L=9, ang=20, dehors=False)
    lettres('Le Corbier', 0, -.055, 2.00, .115, .014, 'blanc_', SEI)
    for i, (t, m) in enumerate((('Arrêt de bus', 'bleup'), ('Office de tourisme', 'rouge_'), ('Télésièges', 'verp'), ('Piscine', 'gbleu'), ('Galerie marchande', 'jfl'), ('Cinéma', 'rouge_'))): z = 1.68-i*.215; lz(-.38, .38, -.085, -.05, z, z+.175, 'banb', .012, L=.6); lz(-.38, -.33, -.092, -.05, z, z+.175, m, .004, L=9); LOIN or lettres(t, .03, -.085, z+.058, .070 if len(t) < 14 else .054, .006, 'crem_', SB)
    toitb(.80, .42, 2.72, .36)
    G.objet(N('p_pot2'))   # le petit poteau aux quatre flèches de bois
    tube([(0, 0, -.2), (0, 0, 2.7)], .07, 'madf', F_(10, 6), L=2); lathe(0, 0, 2.7, [(.08, 0), (0, .10)], 'melf', 10, L=9)
    for z, t, s, m in ((2.42, 'YÉTI', 1, 'bleup'), (2.12, 'LA BOUILLE', -1, 'jfl'), (1.82, 'GALERIE', 1, 'rouge_'), (1.52, 'LE REFUGE', -1, 'verp')):
        G.add([(s*a, y, z+b) for y in (-.11, -.07) for a, b in ((-.12, -.11), (.80, -.11), (.95, 0), (.80, .11), (-.12, .11))], [np.array([[0, 1, 2, 3, 4]])[:, ::s], np.array([[9, 8, 7, 6, 5]])[:, ::s], np.array([[j, j+5, (j+1) % 5+5, (j+1) % 5] for j in range(5)])[:, ::s]], 'banb', L=.6, ang=20); lz(*sorted((s*.80, s*.84)), -.116, -.07, z-.10, z+.10, m, .003, L=9); LOIN or lettres(t, s*.34, -.11, z-.045, .095, .008, 'crem_', SB)
    G.objet(N('p_barr'))   # 2,2 m de barrière de rondins
    tube([(-1.1, 0, -.3), (-1.1, 0, 1.12)], .085, 'madf', F_(10, 6), L=2); lathe(-1.1, 0, 1.12, [(.085, 0), (.05, .035), (0, .04)], 'pin', F_(10, 6), L=9); [tube([(-1.22, dy, z), (0, dy+.012, z+.012), (1.22, dy, z)], .055, 'mel', F_(9, 5), L=2) for z, dy in ((.45, .05), (.90, -.05))]
    G.objet(N('p_bart')); tube([(0, 0, -.3), (0, 0, 1.12)], .085, 'madf', F_(10, 6), L=2); lathe(0, 0, 1.12, [(.085, 0), (.05, .035), (0, .04)], 'pin', F_(10, 6), L=9)
    G.objet(N('p_balt')); decoupe(-1.15, 1.15, 0, .16, .92); lz(-1.15, 1.15, -.07, .07, 1.05, 1.14, 'melf', .02, L=9); lz(-1.15, 1.15, -.04, .04, .22, .29, 'melf', .012, L=9); lz(-1.22, -1.08, -.08, .08, 0, 1.24, 'madf', .02, L=2); lathe(-1.15, 0, 1.24, [(.09, 0), (.07, .05), (.09, .10), (0, .17)], 'madf', F_(10, 6), L=9)
    G.objet(N('p_sino'))   # l'enseigne du Sinoze : le tonneau, les lettres découpées
    lz(-1.75, 1.75, -.06, .0, 0, 1.15, 'banb', .05, L=.6); profil([(-1.70, .05), (1.70, .05), (1.70, 1.10), (-1.70, 1.10)], [(0, .06), (0, .085), (.03, .085), (.045, .06)], 'dorc', L=9)
    with G.at(-1.18, -.06, .58, rx=pi/2): lathe(0, 0, 0, [(0, .05), (.34, .05), (.36, .09), (.42, .09), (.42, 0)], 'madf', F_(28, 14), L=2); LOIN or [lz(x-.004, x+.004, -.33, .33, .05, .055, 'melf', 0, L=9) for x in (-.18, -.06, .06, .18)]
    lettres('Le Sinoze', .28, -.06, .52, .36, .035, 'crem_', SEI); lettres('PUB  ·  RESTAURANT', .28, -.06, .24, .12, .02, 'dorc', SB)
    for r, n in ((0, 'p_drap'),):   # l'enseigne en drapeau du cinéma (perpendiculaire au mur, vers -y)
        G.objet(N(n)); lz(-.09, .09, -1.55, -.10, -.26, .26, 'cineb', .03, L=9); tube([(0, 0, .34), (0, -1.5, .34)], .022, 'fonte', 7, L=9); [tube([(0, y, .34), (0, y, .24)], .012, 'fonte', 5, L=9) for y in (-.3, -1.35)]
        for s in S2:
            with G.at(0, -.825, 0, rz=s*pi/2): lettres('CINÉMA', 0, -.09, -.115, .23, .02, 'dorc', SB)
    G.objet(N('lum_drap')); [boule(s*.095, -.16-i*.133, z, .022, 'lampe_', nu=7, nv=5) for s in S2 for z in (-.21, .21) for i in range(11)]
    G.objet(N('p_ardm'))   # les deux ardoises du bar
    for x, T_ in ((-.62, ('RACLETTE', '58 F', 'FONDUE', '62 F')), (.62, ('TARTIFLETTE', '49 F', 'VIN CHAUD', '12 F'))): lz(x-.46, x+.46, -.05, 0, 0, .78, 'melf', .014, L=9); lz(x-.42, x+.42, -.056, -.03, .04, .74, 'suie', .003, L=9); LOIN or [lettres(t, x, -.056, .58-i*.155, .085 if i % 2 == 0 else .07, .002, 'crem_' if i % 2 == 0 else 'jfl', SEI) for i, t in enumerate(T_)]
    G.objet(N('p_porc'))   # le porche au pied de la tour : 2,4 m de bandeau de bois, sa sous-face à lames
    w = 1.2; lames(-w, w, -1.80, -1.72, -.24, .26, 'brq', 3 if LOIN else 10, .008, 5); lz(-w, w, -1.86, -1.70, .24, .32, 'zinc_', .015, L=9); lz(-w, w, -1.83, -1.70, -.30, -.22, 'melf', .015, L=9); lz(-w, w, -1.75, 1.75, .10, .26, 'bet2', 0, L=1.4)
    n = 5 if LOIN else 19; [lz(-w, w, -1.72+i*3.45/n+.004, -1.72+(i+1)*3.45/n-.004, -.21, -.17, 'pin', .005, L=.9) for i in range(n)]; lz(-w-.06, -w+.06, -1.72, 1.72, -.27, -.17, 'melf', .012, L=9)
    G.objet(N('lum_porc')); lathe(0, -.4, -.225, [(0, 0), (.10, .004), (.12, .02)], 'lampe_', 14, L=9)
def flanc():   # le mur du bout : dix mètres sur huit, ses planches, ses traverses, son lierre
    G.objet(N('p_flan')); w = 5.05
    for r in (0, pi):
        with G.at(0, 0, 0, rz=r): lames(-w, w, -.24, -.10, 3.3, 8.1, 'brq', 8 if LOIN else 44, .010, 7); lames(-w, w, -.22, -.10, 0, 3.2, 'brf', 8 if LOIN else 44, .010, 9); lz(-w, w, -.30, -.10, 3.16, 3.40, 'melf', .02, L=9); lz(-w, w, -.28, -.10, 5.7, 5.86, 'melf', .02, L=9)
    [lz(s*w-.10, s*w+.10, -.28, .28, 0, 8.1, 'madf', .02, L=2) for s in S2]; lz(-w-.2, w+.2, -.42, .42, 8.1, 8.22, 'zinc_', .02, L=9); fen(-2.6, 6.2, 1.1, 1.2, -.22); fen(2.6, 6.2, 1.1, 1.2, -.22)
def affiche(x, z, i, t):   # six affiches en bas-relief, dessinées par moi
    w, h, e_ = .255, .46, .76; y = -.20; P = lambda u, v: (x+u*w, z+v*h)
    fond = ('nuitc', 'nuitc', 'viob', 'nuitc', 'cinen', 'cineb')[i]
    lz(x-w-.06, x+w+.06, y, y+.06, z-h-.06, z+h+.06, 'dorc', .015, L=9); lz(x-w, x+w, y-.012, y+.02, z-h, z+h, fond, .003, L=9); yf = y-.012
    if LOIN: return
    d = lambda cx, cz, r, m, e=.03, sx=1, sz=1: boule(P(cx, cz)[0], yf, P(cx, cz)[1], r*e_, m, (sx, e/(r*e_), sz), 16, 8); pol = lambda Q, m, e=.012: G.add([(P(u, v)[0], yf-e, P(u, v)[1]) for u, v in Q]+[(P(u, v)[0], yf, P(u, v)[1]) for u, v in Q], [np.array([list(range(len(Q)))]), np.array([[j, j+len(Q), (j+1) % len(Q)+len(Q), (j+1) % len(Q)] for j in range(len(Q))])], m, L=9, ang=20)
    if i == 0:   # l'horloge et l'éclair
        d(0, .15, .21, 'lune', .02); d(0, .15, .185, 'nuitc', .026); [boule(P(0, .15)[0]+.118*math.cos(a), yf-.026, P(0, .15)[1]+.118*math.sin(a), .010, 'lune', nu=6, nv=4) for a in np.linspace(0, 2*pi, 13)[:-1]]; pol([(-.1, .95), (.35, .95), (.10, .35), (.35, .35), (-.25, -.45), (-.02, .15), (-.28, .15)], 'flam', .045)
    elif i == 1:   # le spectre dans la rue
        for q in range(4): pol([(-.95+q*.5, -.55), (-.52+q*.5, -.55), (-.52+q*.5, .1+.3*(q % 2)), (-.95+q*.5, .1+.3*(q % 2))], 'suie', .010); pol([(-.80+q*.5, -.2), (-.68+q*.5, -.2), (-.68+q*.5, -.08), (-.80+q*.5, -.08)], 'flam', .014)
        d(0, .25, .15, 'vfan', .05, 1, 1.15); [d(-.28+q*.19, -.08, .045, 'vfan', .035, 1, 1.5) for q in range(4)]; [d(s*.16, .32, .026, 'suie', .058, 1, 1.4) for s in S2]; d(0, .12, .035, 'suie', .056, 1.5, 1)
    elif i == 2:   # deux yeux dans la boîte cadeau
        pol([(-.7, -.55), (.7, -.55), (.7, .05), (-.7, .05)], 'rouge_', .02); pol([(-.10, -.55), (.10, -.55), (.10, .05), (-.10, .05)], 'dorc', .026); pol([(-.8, .42), (.62, .72), (.70, .55), (-.72, .25)], 'rouge_', .03); pol([(-.62, .05), (.62, .05), (.55, .30), (-.55, .22)], 'suie', .016); [d(s*.22, .14, .036, 'flam', .04) for s in S2]; [pol([(s*.45, .20), (s*1.0, .42), (s*.55, .06)][::-s], 'banb', .03) for s in S2]
    elif i == 3:   # la lune, les chauves-souris, le grand huit
        d(.15, .35, .19, 'lune', .02); [pol([(cx-.30*k, cz+.05*k), (cx-.14*k, cz+.10*k), (cx, cz), (cx+.14*k, cz+.10*k), (cx+.30*k, cz+.05*k), (cx+.13*k, cz-.04*k), (cx, cz-.10*k), (cx-.13*k, cz-.04*k)][::-1], 'suie', .03) for cx, cz, k in ((-.35, .55, 1), (.40, .25, .8), (-.05, .30, .6))]; tube([(*P(u, 0)[:1], yf-.02, P(0, -.35+.22*math.sin(u*5))[1]) for u in np.linspace(-.95, .95, 25)], .012, 'orca', 5, L=9); [tube([(P(u, 0)[0], yf-.012, P(0, -.55)[1]), (P(u, 0)[0], yf-.012, P(0, -.35+.22*math.sin(u*5))[1])], .005, 'orca', 4, L=9) for u in np.linspace(-.9, .9, 13)]
    elif i == 4:   # la citrouille
        [d(q*.17, .10, .15-.02*abs(q), 'orca', .05-.006*abs(q), .62, 1) for q in (-2, -1, 0, 1, 2)]; pol([(-.05, .38), (.06, .38), (.14, .60), (.04, .60)], 'verf', .04); [pol([(s*.12, .16), (s*.38, .16), (s*.25, .34)][::s], 'flam', .062) for s in S2]; pol([(-.42, .0), (-.2, -.10), (-.1, -.02), (.1, -.12), (.2, -.02), (.42, .0), (.2, -.24), (-.2, -.24)][::-1], 'flam', .062)
    else:   # le manoir et la main
        pol([(-.8, -.5), (.8, -.5), (.8, .1), (.45, .1), (.45, .45), (.30, .62), (.15, .45), (.15, .2), (-.15, .2), (-.15, .55), (-.32, .75), (-.5, .55), (-.5, .1), (-.8, .1)], 'suie', .016); [pol([(u-.05, v-.05), (u+.05, v-.05), (u+.05, v+.06), (u-.05, v+.06)], 'flam', .022) for u, v in ((-.32, .42), (.30, .34), (-.6, -.1), (.6, -.1), (0, 0))]; tube([(P(0, -.95)[0], yf-.02, P(0, -.95)[1]), (P(.02, -.5)[0], yf-.03, P(0, -.52)[1])], .035, 'vfan', 9, L=9); [tube([(P(q*.05, 0)[0], yf-.03, P(0, -.5)[1]), (P(q*.13, 0)[0], yf-.035, P(0, -.22+(-.05 if abs(q) > 1 else 0))[1])], .012, 'vfan', 7, L=9) for q in (-2, -1, 0, 1, 2)]
    [lettres(s, x, yf, z-h*(.80 if len(t) == 1 else .70+.17*j), .048 if len(s) < 10 else .036, .006, 'lune', SB) for j, s in enumerate(t)]
def cinema():   # la façade : 5,8 m ; le fronton à ampoules, les deux portes capitonnées, la caisse, les six affiches
    G.objet(N('p_cine')); w = 2.9
    lz(-w, w, -.12, 0, 0, 3.05, 'cinen', .01, L=9); lz(-w, w, -.15, -.10, 0, .42, 'cineb', .012, L=9); lz(-w, w, -.17, -.10, .42, .48, 'dorc', .01, L=9)
    [lz(s*w-.12, s*w+.12, -.26, 0, 0, 3.1, 'cineb', .03, L=9) for s in S2]; lz(-w-.15, w+.15, -.75, 0, 3.05, 3.95, 'cineb', .05, L=9); profil([(-w-.10, 3.10), (w+.10, 3.10), (w+.10, 3.90), (-w-.10, 3.90)], [(0, .75), (0, .80), (.04, .80), (.05, .75)], 'dorc', L=9); lz(-w-.18, w+.18, -.80, 0, 3.95, 4.03, 'dorc', .02, L=9)
    lettres('CINÉMA', 0, -.75, 3.29, .42, .07, 'dorc', 'LiberationSerif-Bold.ttf')
    for s in S2:
        for q in (0,): G.add([(s*2.1+.20*math.cos(a)*(1 if k % 2 == 0 else .42), -.80, 3.50+.20*math.sin(a)*(1 if k % 2 == 0 else .42)) for k, a in enumerate(np.linspace(pi/2, pi/2+2*pi, 11)[:-1])]+[(s*2.1, -.85, 3.50)], [np.array([[k, (k+1) % 10, 10] for k in range(10)])], 'dorc', L=9, ang=10)
        x0, x1 = sorted((s*.03, s*.86)); lz(x0, x1, -.17, -.10, .02, 2.25, 'cineb', .02, L=9); LOIN or [boule(x0+.12+i*.147, -.17, .95+j*.17, .020, 'dorc', (1, .6, 1), 7, 5) for i in range(5) for j in range(3)]
        lz(x0+.12, x1-.12, -.185, -.16, 1.52, 2.12, 'dorc', .012, L=9); nappe([[(x, -.188, z) for x in (x0+.15, x1-.15)] for z in (1.55, 2.09)], 'lampe_', vers=(0, -1, 0), L=9); tube([(s*.10, -.17, .95), (s*.10, -.24, .98), (s*.10, -.24, 1.32), (s*.10, -.17, 1.35)], .018, 'dorc', 7, L=9)
    profil([(-.92, .0), (.92, .0), (.92, 2.32), (-.92, 2.32)], [(-.02, .10), (-.02, .20), (-.09, .22), (-.11, .10)], 'dorc', L=9); lz(-.95, .95, -1.0, -.12, 0, .03, 'cineb', .01, L=9)
    T_ = (('RETOUR', 'VERS LE FUTUR'), ('S.O.S.', 'FANTÔMES'), ('GREMLINS',), ('GÉNÉRATION', 'PERDUE'), ('HALLOWEEN',), ('LE MANOIR',))
    for i, t in enumerate(T_): affiche((-1 if i < 3 else 1)*(1.27+(i % 3)*.625), 1.60, i, t)
    lz(-w+.12, w-.12, -.16, -.10, 2.50, 2.92, 'suie', .01, L=9); LOIN or lettres('CE SOIR 20 H 30  ·  TARIF 32 F  ·  ENFANTS 22 F', 0, -.16, 2.64, .13, .008, 'lune', SB)
    G.objet(N('lum_cine')); n = 12 if LOIN else 30; [boule(-w-.02+(2*w+.04)*i/(n-1), -.79, z, .032, 'lampe_', nu=8, nv=5) for z in (3.16, 3.84) for i in range(n)]; [boule(-2.4+i*.8, -.42, 3.03, .06, 'lampe_', (1, 1, .5), 9, 5) for i in range(7)]
def refuge():   # Le Refuge : l'aile basse, 8,2 m de façade, 6 m de fond ; la salle, le feu de bois, les jambons
    w, D, H = 4.1, 6.0, 3.3
    G.objet(N('p_refu')); por = (-.55, .55); F = [(-3.95, -2.45), (-2.30, -.80), (.80, 2.30), (2.45, 3.95)]
    def socle(a, b):
        g = np.random.default_rng(int((a+9)*13)); lz(a, b, -.02, .2, 0, .80, 'bet2', 0, L=9); z = 0
        if LOIN: lz(a, b, -.06, .1, 0, .8, 'pierre', 0, L=.9); return
        for h in (.29, .25, .26):
            x = a
            while x < b-.02: l = min(g.uniform(.28, .60), b-x); l = b-x if b-x-l < .15 else l; e = g.uniform(0, .03); lz(x+.006, x+l-.006, -.09+e, .1, z+.006, z+h-.006, 'pierre', .025, L=.9); x += l
            z += h
    for a, b in F: socle(a-.10, b+.10); lz(a-.10, b+.10, -.16, .16, .80, .88, 'margp', .02, L=1.1); [lz(*q, -.07, .05, *r, 'melf', .012, L=9) for q, r in (((a-.06, a+.03), (.88, 2.62)), ((b-.03, b+.06), (.88, 2.62)), ((a, b), (2.54, 2.62)), (((a+b)/2-.025, (a+b)/2+.025), (.88, 2.6)), ((a, b), (2.05, 2.10)))]
    for x in (-4.1, -2.37, -.68, .68, 2.37, 4.1): lz(x-.10, x+.10, -.13, .13, 0, 2.75, 'madr', .02, L=2)
    lz(-w, w, -.12, .12, 2.62, H, 'madf', .02, L=2); lz(-w+.15, w-.15, -.20, -.10, 2.72, 3.22, 'verf', .03, L=9); profil([(-w+.18, 2.75), (w-.18, 2.75), (w-.18, 3.19), (-w+.18, 3.19)], [(0, .20), (0, .22), (.025, .22), (.03, .20)], 'dorc', L=9); lettres('Le Refuge', -1.9, -.20, 2.84, .27, .03, 'crem_', SEI); lettres('Grillades au feu de bois', 1.55, -.20, 2.88, .17, .02, 'crem_', SEI)
    porte(0, .95, 2.15, .02, .04); lz(-.62, .62, -.5, .1, 0, .04, 'margp', .015, L=1.1)
    for s in S2:   # les flancs, le dos ; les bacs à fleurs
        with G.at(s*w, D/2, 0, rz=s*pi/2): lames(-D/2, D/2, -.08, .02, .0, H, 'brq', 5 if LOIN else 26, .010, 5); fen(0, 1.1, 1.1, 1.1, -.08)
    with G.at(0, D, 0, rz=pi): lames(-w, w, -.08, .02, 0, H, 'brq', 6 if LOIN else 34, .010, 5)
    with G.at(-.22, D/2-.1, 0): toitb(w+.23, D/2+.85, H-.10, 1.75)
    for s in S2: G.add([(s*(w-.02), 0, H-.05), (s*(w-.02), D, H-.05), (s*(w-.02), D/2, H+1.45)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'madf', L=2, ang=20)
    lz(2.4, 3.3, D-1.6, D-.7, H+.3, H+2.5, 'pierre', .03, L=.9); lz(2.3, 3.4, D-1.7, D-.6, H+2.5, H+2.62, 'margp', .02, L=1.1); [lz(2.85+u*.36-.06, 2.85+u*.36+.06, D-1.15+v*.36-.06, D-1.15+v*.36+.06, H+2.62, H+2.88, 'pierre', .01, L=.9) for u in S2 for v in S2]; lz(2.25, 3.45, D-1.75, D-.55, H+2.88, H+2.96, 'bardo', .02, L=9)
    LOIN or [(tube([(x, -.13, 2.35), (x, -.36, 2.42)], .014, 'fonte', 6, L=9), lathe(x, -.36, 2.12, [(.07, 0), (.10, .02), (.10, .20), (.14, .22), (0, .34)], 'fonte', 6, L=9)) for x in (-.68, .68)]
    G.objet(N('lum_refu')); [lathe(x, -.36, 2.15, [(.085, 0), (.085, .15)], 'lampe_', 6, L=9) for x in (-.68, .68)]
    G.objet(N('b_ssref')); d = 3.4; nappe([[(x, d, z) for x in (-w+.1, w-.1)] for z in (0, H-.1)], 'pinf', vers=(0, -1, 0), L=.6); [nappe([[(s*(w-.1), y, z) for y in (.1, d)] for z in (0, H-.1)], 'pin', vers=(-s, 0, 0), L=.6) for s in S2]; nappe([[(x, y, .05) for x in (-w+.1, w-.1)] for y in (.1, d)], 'carb' if 'carb' in sculpt.MAT else 'banb', vers=(0, 0, 1), L=.9); nappe([[(x, y, H-.12) for x in (-w+.1, w-.1)] for y in (.1, d)], 'pin', vers=(0, 0, -1), L=.6)
    [lz(-w+.1, w-.1, y-.07, y+.07, H-.32, H-.12, 'madf', .02, L=2) for y in (.9, 1.9, 2.9)]; LOIN or [lz(x, x+.01, d-.012, d, 0, H-.1, 'melc', 0, L=9) for x in np.arange(-w+.2, w, .2)]
    # la grande cheminée au fond : le manteau, la hotte, les bûches, la braise, la grille et ses côtes de bœuf
    lz(1.0, 2.6, d-.75, d, .05, .55, 'pierre', .03, L=.9); [lz(x-.12, x+.12, d-.72, d, .55, 1.55, 'pierre', .03, L=.9) for x in (1.12, 2.48)]; lz(.90, 2.70, d-.85, d, 1.55, 1.75, 'madf', .03, L=2); G.add([(1.05, d-.70, 1.75), (2.55, d-.70, 1.75), (2.2, d-.35, H-.12), (1.4, d-.35, H-.12), (1.05, d, 1.75), (2.55, d, 1.75), (2.2, d, H-.12), (1.4, d, H-.12)], [np.array([[0, 1, 2, 3], [1, 5, 6, 2], [4, 0, 3, 7]])], 'crem_', L=9, ang=20); nappe([[(x, d-.02, z) for x in (1.24, 2.36)] for z in (.55, 1.55)], 'suie', vers=(0, -1, 0), L=9)
    g = np.random.default_rng(4); [tube([(1.45+i*.14, d-.55+.1*(i % 2), .62+.05*(i % 3)), (2.0+i*.1, d-.25, .64+.06*((i+1) % 3))], .045, 'suie' if i % 2 else 'madf', F_(9, 5), L=9) for i in range(4)]
    for i in range(6 if LOIN else 16): x, y = 1.8+g.normal(0, .20), d-.40+g.uniform(-.12, .10); h_ = g.uniform(.25, .62)*math.exp(-((x-1.8)/.35)**2); lathe(x, y, .64, [(.05, 0), (.065, h_*.25), (.035, h_*.6), (0, h_)], 'flam' if i % 3 else 'brs', 7, L=9)
    LOIN or ([tube([(1.3+i*.09, d-.68, 1.0), (1.3+i*.09, d-.20, 1.0)], .008, 'fonte', 4, L=9) for i in range(12)], [boule(1.5+i*.30, d-.48, 1.045, .11, 'cineb', (1, .8, .32), 10, 6) for i in range(3)], [lathe(1.1+i*.30, d-.62, 1.75, [(.07, 0), (.09, .10), (.05, .16)], m, 10, L=9) for i, m in enumerate(('dorc', 'verp', 'crem_', 'dorc', 'rouge_'))])
    for i, x in enumerate((-3.4, -2.9, -2.4)): LOIN or (tube([(x, 1.9, H-.2), (x, 1.9, H-.5)], .006, 'corde', 4, L=9), boule(x, 1.9, H-.78, .13, 'cineb', (1, .8, 2.2), 12, 9))   # les jambons
    lz(-3.9, -2.0, 2.5, 3.0, .05, 1.10, 'mel', .02, L=.8); lz(-3.95, -1.95, 2.42, 3.05, 1.10, 1.17, 'melf', .015, L=9); [lz(-3.8, -2.1, d-.26, d, z, z+.03, 'melf', .004, L=9) for z in (1.5, 1.95)]
    for z in (1.53, 1.98): [lathe(-3.7+i*.13, d-.14, z, [(.035, 0), (.036, .16), (.014, .22), (.014, .28)], ('verf', 'cineb', 'dorc', 'verp')[int(g.integers(4))], 7, L=9) for i in range(4 if LOIN else 13)]
    for x, y in ((-3.1, 1.1), (-1.5, 1.1), (1.5, 1.1), (3.1, 1.1), (-.3, 2.3)):
        lz(x-.42, x+.42, y-.36, y+.36, .74, .78, 'fl8', .01, L=9); lz(x-.20, x+.20, y-.37, y+.37, .78, .785, 'blanc_', 0, L=9); lz(x-.05, x+.05, y-.05, y+.05, .05, .74, 'melf', .01, L=9); lathe(x, y, .785, [(.03, 0), (.03, .10), (.012, .11)], 'crem_', 8, L=9); boule(x, y, .92, .016, 'flam', (1, 1, 1.8), 6, 5)
        for s in S2:
            lz(x+s*.68-.19, x+s*.68+.19, y-.19, y+.19, .46, .50, 'melc', .01, L=9); lz(*sorted((x+s*.84, x+s*.88)), y-.19, y+.19, .50, 1.02, 'melc', .015, L=9); [lz(x+s*.68+a*.15-.02, x+s*.68+a*.15+.02, y+b*.15-.02, y+b*.15+.02, .05, .46, 'melc', .004, L=9) for a in S2 for b in S2]; lathe(x+s*.24, y, .785, [(.11, 0), (.12, .012), (.02, .008)], 'blanc_', 14, L=9)
        tube([(x, y, 2.1), (x, y, H-.12)], .007, 'nrm', 4, L=9); lathe(x, y, 1.92, [(.19, 0), (.08, .14), (.02, .20)], 'fl8', F_(14, 8), L=9, ferme=False); boule(x, y, 1.94, .06, 'lampe_', nu=8, nv=5)
    LAMPES[G.cur] = [(-2.3, 1.2, 2.2, 1.0, .3), (2.3, 1.2, 2.2, 1.0, .3), (1.8, d-.6, .9, .9, .2), (0, 1.8, 2.3, .8, .3)]
    G.objet(N('verre_gref')); [lz(a+.03, b-.03, -.01, 0, .90, 2.55, 'toi_', 0, L=9) for a, b in F]
def court():   # le filet de badminton : deux poteaux, la maille, la bande blanche (6,1 m)
    G.objet(N('p_filb')); [(tube([(0, s*3.05, 0), (0, s*3.05, 1.60)], .035, 'verf', 9, L=9), lathe(0, s*3.05, -.02, [(.22, 0), (.20, .06), (.05, .08)], 'verf', 14, L=9)) for s in S2]; n, k = (14, 4) if LOIN else (56, 8); c = lambda y: 1.55-.03*(1-(y/3.05)**2)
    [tube([(0, y, c(y)-.76), (0, y, c(y))], .0035 if not LOIN else .008, 'suie', 3, L=9) for y in np.linspace(-3.05, 3.05, n+1)]; [tube([(0, y, c(y)-.76*q) for y in np.linspace(-3.05, 3.05, 7)], .0035 if not LOIN else .008, 'suie', 3, L=9) for q in np.linspace(.08, 1, k)]
    for s in S2: nappe([[(s*.012, y, c(y)-dz) for y in np.linspace(-3.05, 3.05, 9)] for dz in (0, .075)], 'blanc_', vers=(s, 0, 0), L=9)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; passerelle(); fosse(); signes(); flanc(); cinema(); refuge(); court()
tout(False); tout(True)
_u = {q for o in G.objs.values() for p in o for q in p if isinstance(q, str)}; [MAT.pop(k) for k in list(MAT) if k not in _u and len(_u) > 20]
VU = [n for n in G.objs if n.startswith(('verre', 'lum_', 'p_barr', 'p_bart', 'p_filb', 'p_drap', 'p_past'))]
finition('bout', sols={n: (0. if n.startswith(('p_tote', 'p_pot2', 'p_balt', 'p_flan', 'p_cine', 'p_refu')) else None) for n in G.objs}, vu=VU, r_l=.05, clair=.14)

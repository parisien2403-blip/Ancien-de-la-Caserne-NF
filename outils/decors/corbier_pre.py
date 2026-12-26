# Le Corbier, le pré d'en face : l'office du tourisme et sa grande flèche, la scène, l'accrobranche, le tapis couvert, les télésièges, les cabanes, le portique
#   python corbier_pre.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/corbier_piscine.py').read().split('\ndef bassin():')[0])
_d = os.path.dirname(os.path.abspath(__file__)); _s = open(_d+'/corbier_piscine.py').read(); exec(_s[_s.index('def toitb('):_s.index('\ndef jeux():')]); _s = open(_d+'/corbier_promenade.py').read(); exec(_s[_s.index('def fleur('):_s.index('\ndef mobilier():')])
from PIL import ImageFont
for n, c, k in (('laq', '#f0efe9', {}), ('brq', '#8a3f26', dict(tex='bardage', ech=2.2)), ('brf', '#5b2616', dict(tex='bardage', ech=2.2)), ('madr', '#a4653c', dict(tex='bardage', ech=2.0)), ('madf', '#6d3d22', dict(tex='bardage', ech=2.0)), ('pierre', '#d8cfba', dict(tex='taille', ech=.9)), ('sdal', '#c9bfa8', dict(tex='taille', ech=1.2)), ('alup', '#cfd4d8', {}), ('crg', '#ece4cb', {}), ('vitf', '#1f2c38', {}), ('cou', '#1c1d1f', {}), ('oran', '#d9651c', {}), ('oranf', '#a8480f', {}), ('jtel', '#e6bb22', {}), ('grt', '#8d9499', {}), ('grf', '#565c61', {}), ('corde', '#cdb684', {}), ('herb', '#6f8f42', {}), ('roch', '#a9a498', dict(tex='taille', ech=1.6)), ('nei', '#f4f6f6', {}), ('bleup', '#1f4fb0', {}), ('verp', '#2f8a48', {}), ('rideau', '#e9dcc0', {}), ('lait', '#d8b04a', {}), ('verf', '#2c5a3a', {})): mat(n, c, **k)
SB, SEI = 'LiberationSans-Bold.ttf', 'LiberationSerif-BoldItalic.ttf'; FO = ImageFont.truetype('/usr/share/fonts/truetype/liberation/'+SB, 200)
def arc_lettres(t, R, th, z, h, e, m):   # des lettres taillées, une à une, sur l'anneau
    k = h/.688/200; L_ = FO.getlength(t)*k; s = -L_/2
    for i, c in enumerate(t):
        w = FO.getlength(t[:i+1])*k-FO.getlength(t[:i])*k
        if c != ' ':
            with G.at(0, 0, 0, rz=th+(s+w/2)/R): lettres(c, 0, -R, z, h, e, m, SB)
        s += w
def poutre(A, B, w0, w1, d, m, vx, L=9):   # une poutre d'un point à l'autre, qui s'amincit ; vx : le sens de sa largeur
    A, B, vx = np.array(A, float), np.array(B, float), np.array(vx, float); t = B-A; t /= np.linalg.norm(t); n = np.cross(t, vx); n /= np.linalg.norm(n)
    P = [Q+vx*a*w/2+n*b*d/2 for Q, w in ((A, w0), (B, w1)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    G.add([tuple(p) for p in P], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7], [3, 2, 1, 0]])], m, L=L, ang=20, dehors=True)
def anneau(prof, m, seg=None, L=9): lathe(0, 0, 0, prof, m, seg or F_(72, 36), L=L, ferme=False)
def rnd(R, th): return (R*math.sin(th), -R*math.cos(th))
def logs(a, b, y0, y1, z0, z1, m='madr', r=.085):   # quatre murs de rondins croisés
    n = max(1, round((z1-z0)/(r*2))); h = (z1-z0)/n
    if LOIN: lz(a, b, y0, y1, z0, z1, m, 0, L=2); return
    for i in range(n):
        z = z0+(i+.5)*h; e = .12+.05*((i*7) % 3)
        for y in (y0, y1): tube([(a-e, y, z), (b+e, y, z)], h*.53, m if i % 4 else 'madf', F_(8, 5), L=2)
        for x in (a, b): tube([(x, y0-e, z+h*.12), (x, y1+e, z+h*.12)], h*.53, m if (i+2) % 4 else 'madf', F_(8, 5), L=2)
def fen(x, z, w, h, y, vol='fl8', bac=True, pane='vitn'):   # une fenêtre sur un mur (devant : -y) : le cadre, les croisillons, le rideau, les volets, les fleurs
    nappe([[(x+s*w/2, y-.01, q) for s in S2] for q in (z, z+h)], pane, vers=(0, -1, 0), L=9); profil([(x-w/2, z), (x+w/2, z), (x+w/2, z+h), (x-w/2, z+h)], [(-.05, .0), (-.05, .07), (0, .08), (.04, .06), (.04, 0)], 'melf', L=9) if False else [lz(*q, y-.09, y, *r, 'melf', .01, L=9) for q, r in (((x-w/2-.06, x-w/2+.02), (z-.05, z+h+.05)), ((x+w/2-.02, x+w/2+.06), (z-.05, z+h+.05)), ((x-w/2, x+w/2), (z+h-.02, z+h+.06)), ((x-w/2, x+w/2), (z-.06, z+.02)))]
    lz(x-.018, x+.018, y-.06, y, z, z+h, 'melf', .005, L=9); lz(x-w/2, x+w/2, y-.06, y, z+h*.62, z+h*.62+.035, 'melf', .005, L=9)
    for s in S2:
        k = 3 if LOIN else 9; nappe([[(x+s*(w/2-.02-(.32-.16*min(1, (z+h-q)/(h*.7)))*w*t), y-.018-.010*math.sin(t*16), q) for t in np.linspace(0, 1, k)] for q in np.linspace(z+h-.02, z+.02, F_(5, 3))], 'rideau', vers=(0, -1, 0), L=9)
        if vol: x0, x1 = sorted((x+s*(w/2+.09), x+s*(w/2+.09+w*.48))); lames(x0, x1, y-.13, y-.10, z-.04, z+h+.04, vol, 1 if LOIN else 4, .006, 7); LOIN or [lz(x0+.02, x1-.02, y-.155, y-.13, q, q+.06, 'potrf' if vol == 'fl8' else 'melf', .006, L=9) for q in (z+.10, z+h-.16)]
    if bac:
        g = np.random.default_rng(int(abs(x)*31)+4); lz(x-w/2-.02, x+w/2+.02, y-.32, y-.10, z-.24, z-.07, 'banb', .012, L=.6)
        for i in range(8 if LOIN else 20): a, b = x+g.uniform(-w/2, w/2), y-.21+g.uniform(-.08, .07); q = z-.04+g.uniform(0, .10); feuil(a, b, q-.02, .08, g, 3); fleur(a, b, q+.02, .055, ('fl8', 'fl1', 'blanc_')[i % 3], g)
def porte(x, w, h, y, z=0, m='madf', vitre=True):
    lames(x-w/2, x+w/2, y-.07, y, z, z+h, m, 2 if LOIN else 6, .006, 9); [lz(*q, y-.11, y, *r, 'melf', .012, L=9) for q, r in (((x-w/2-.09, x-w/2), (z, z+h+.09)), ((x+w/2, x+w/2+.09), (z, z+h+.09)), ((x-w/2-.09, x+w/2+.09), (z+h, z+h+.09)))]
    if vitre: lz(x-w*.3, x+w*.3, y-.095, y-.06, z+h*.58, z+h*.90, 'melf', .012, L=9); [lz(x+a*w*.13-w*.10, x+a*w*.13+w*.10, y-.10, y-.09, z+h*q, z+h*(q+.125), 'vitn', 0, L=9) for a in S2 for q in (.605, .75)]
    LOIN or tube([(x+w*.36, y-.07, z+h*.42), (x+w*.36, y-.14, z+h*.44), (x+w*.36, y-.14, z+h*.53), (x+w*.36, y-.07, z+h*.55)], .013, 'fonte', 6, L=9)
R0 = 7.5; AE = -pi/2
def office():
    Z0 = .30; Hv = 3.05
    G.objet(N('gare_off')); lathe(0, 0, -.5, [(10.0, 0), (10.0, .72), (9.96, .80), (9.86, .80)], 'sdal', F_(72, 36), L=1.2, ferme=False); lathe(0, 0, Z0-.004, [(9.9, 0), (0, .004)], 'bet2', F_(72, 36), L=1.4, ferme=False)
    if not LOIN: [poutre((*rnd(7.6, t), Z0+.002), (*rnd(9.85, t), Z0+.002), .014, .014, .004, 'gris1', (math.cos(t), math.sin(t), 0)) for t in np.linspace(0, 2*pi, 49)[:-1]]
    lathe(0, 0, Z0, [(R0+.06, 0), (R0+.06, .40), (R0+.10, .42), (R0+.10, .47), (R0-.06, .47)], 'pierre', F_(72, 36), L=.9, ferme=False)
    n = 28
    for i in range(n):   # les montants, les traverses
        t = AE+(i+.5)*2*pi/n
        with G.at(0, 0, 0, rz=t): lz(-.045, .045, -R0-.05, -R0+.05, Z0+.46, Z0+Hv, 'brf', .01, L=9)
    for z, h in ((Z0+.46, .07), (Z0+2.25, .07), (Z0+Hv-.10, .10)): lathe(0, 0, z, [(R0-.04, 0), (R0+.04, 0), (R0+.04, h), (R0-.04, h)], 'brf', n*2 if not LOIN else n, L=9, ferme=False)
    lathe(0, 0, Z0+Hv, [(R0-.2, 0), (R0+.10, 0), (R0+.14, .10), (R0+.14, .42), (R0+.06, .48)], 'laq', F_(72, 36), L=9, ferme=False); lathe(0, 0, 3.82, [(R0+.06, 0), (R0-.1, -.10), (2, .02), (0, .06)], 'bardo', F_(48, 28), L=9, ferme=False)
    for i in range(24 if not LOIN else 12):   # les consoles
        with G.at(0, 0, 0, rz=(i+.5)*2*pi/(24 if not LOIN else 12)): poutre((0, -R0-.1, 3.62), (0, -9.3, 3.40), .34, .20, .12, 'laq', (0, 0, 1)) if False else lz(-.06, .06, -9.32, -R0, 3.36, 3.58, 'laq', .02, L=9)
    # le grand anneau de planches : la face, la sous-face à lames, le dessus de zinc
    zb, h = 3.02, 1.34; k = 4 if LOIN else 8
    for i in range(k): z = zb+i*h/k; q = .012*(i % 2); lathe(0, 0, z, [(9.42, .004), (9.52+q-i*.012, .010), (9.52+q-(i+1)*.012, h/k-.010), (9.42, h/k-.004)], ('brq', 'brq', 'brf')[i % 3], F_(96, 40), L=2, ferme=False)
    lathe(0, 0, zb-.05, [(9.40, 0), (9.62, 0), (9.62, .05), (9.44, .05)], 'laq', F_(96, 40), L=9, ferme=False); lathe(0, 0, zb+h, [(9.50, 0), (9.54, .04), (9.38, .07), (8.6, .07), (8.6, -.62)], 'zinc_', F_(96, 40), L=9, ferme=False); lathe(0, 0, zb-.01, [(9.45, 0), (R0+.12, .02)], 'pin', F_(72, 36), L=9, ferme=False)
    if not LOIN: [poutre((*rnd(7.65, t), zb-.012), (*rnd(9.40, t), zb-.022), .02, .02, .01, 'pinf', (math.cos(t), math.sin(t), 0)) for t in np.linspace(0, 2*pi, 121)[:-1]]
    arc_lettres('OFFICE DE TOURISME', 9.52, AE, zb+.40, .54, .07, 'blanc_'); arc_lettres('LE CORBIER', 9.52, pi/6, zb+.42, .50, .07, 'blanc_') if not LOIN else None
    with G.at(0, 0, 0, rz=AE-.54):   # le losange rouge et bleu
        for s, m in ((-1, 'rouge_'), (1, 'bleup')): G.add([(0, -9.60, zb+.28), (s*.38, -9.60, zb+.66), (0, -9.60, zb+1.04), (0, -9.50, zb+.28), (s*.38, -9.50, zb+.66), (0, -9.50, zb+1.04)], [np.array([[0, 1, 2]])[:, ::s], np.array([[0, 3, 4, 1], [1, 4, 5, 2]])[:, ::s]], m, L=9, ang=20)
        profil([(0, zb+.24), (.42, zb+.66), (0, zb+1.08), (-.42, zb+.66)], [(0, 9.50), (0, 9.63), (.05, 9.63), (.05, 9.58)], 'blanc_', L=9)
    LOIN or [boule(*rnd(8.55, t), zb-.03, .085, 'lampe_', (1, 1, .35), 10, 5) for t in np.linspace(0, 2*pi, 25)[:-1]]
    # l'entrée : le porche de bois, les deux portes vitrées
    with G.at(0, 0, 0, rz=AE):
        [lz(s*1.75-.09, s*1.75+.09, -R0-1.0, -R0+.05, Z0, 3.0, 'brq', .015, L=2) for s in S2]; lz(-1.95, 1.95, -R0-1.12, -R0+.05, 2.72, 3.02, 'brq', .02, L=2)
        [lz(a-.045, a+.045, -R0-.92, -R0-.82, Z0, 2.72, 'laq', .01, L=9) for a in (-1.62, -.86, 0, .86, 1.62)]; [lz(-1.65, 1.65, -R0-.92, -R0-.82, z, z+.09, 'laq', .01, L=9) for z in (Z0, Z0+2.08)]
        if not LOIN: [tube([(s*.12, -R0-.92, Z0+.85), (s*.12, -R0-1.0, Z0+.88), (s*.12, -R0-1.0, Z0+1.35), (s*.12, -R0-.92, Z0+1.38)], .016, 'lait', 6, L=9) for s in S2]; lettres('le Corbier', 0, -R0-1.13, 2.79, .15, .02, 'blanc_', SEI)
        for i, (r, z) in enumerate(((10.55, .10), (10.2, .20))): lz(-2.2, 2.2, -r, -9.4, z-.6, z, 'sdal', .02, L=1.2)
        lz(-1.5, 1.5, -9.0, -8.6, Z0, Z0+.025, 'cou', .008, L=9)
        for s in S2:   # les rampes inox, la main courante de bois
            P = [(s*2.05, -8.7, Z0+.95), (s*2.05, -9.8, Z0+.95), (s*2.05, -10.75, .95), (s*2.05, -10.95, .80)]; lisr(P, .034, 'mel', F_(10, 6), F_(5, 2), L=9) if False else tube(P, .036, 'mel', F_(10, 6), L=9)
            [tube([(s*2.05, y, z), (s*2.05, y, z+.93)], .022, 'ac', 6, L=9) for y, z in ((-8.75, Z0), (-9.75, Z0), (-10.72, 0))]; LOIN or [tube([(s*2.05, -8.7, Z0+q), (s*2.05, -9.8, Z0+q), (s*2.05, -10.75, q)], .010, 'ac', 5, L=9) for q in (.25, .48, .71)]
    for th in (AE+.52, AE-.52):   # deux grandes jardinières courbes
        g = np.random.default_rng(5)
        with G.at(0, 0, 0, rz=th):
            lz(-1.0, 1.0, -9.25, -8.80, Z0, Z0+.42, 'banb', .02, L=.6); lz(-.95, .95, -9.2, -8.85, Z0+.36, Z0+.41, 'terreau', 0, L=9)
            for i in range(16 if LOIN else 46): x, y = g.uniform(-.9, .9), -9.02+g.uniform(-.16, .16); z = Z0+.50+g.uniform(0, .16); feuil(x, y, z-.05, .10, g, 3); fleur(x, y, z+.02, .07, ('fl8', 'fl1', 'blanc_')[i % 3], g)
    # les trois grands pieds et la flèche
    G.objet(N('gare_fle')); top = 21.0
    for th in (-5*pi/6, pi/2):
        x, y = rnd(12.1, th); vx = (math.cos(th), math.sin(th), 0); ox_, oy_ = rnd(1, th); poutre((x, y, .9), (ox_*.45, oy_*.45, top), 1.7, .62, .34, 'brq', vx, L=2); poutre((x-ox_*.34, y-oy_*.34, .95), (ox_*.12, oy_*.12, top), 1.45, .50, .30, 'laq', vx)
        with G.at(0, 0, 0, rz=th):
            G.add([(a*(1.25 if z < .5 else 1.05), -12.1+b*(.85 if z < .5 else .55), z) for z in (-.8, 1.15) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]])], 'bet2', L=1.4, ang=20, dehors=True); lz(-.95, .95, -12.48, -11.62, 1.12, 1.22, 'grf', .01, L=9)
            LOIN or [boule(a*.80, -12.05+b*.36, 1.24, .05, 'ac', (1, 1, .7), 7, 5) for a in S2 for b in S2]
    x, y = rnd(9.95, -pi/6); tube([(x, y, .3), (0, 0, top)], .34, 'laq', F_(18, 9), L=9); lathe(x, y, -.6, [(.85, 0), (.80, 1.0), (.55, 1.12), (.42, 1.14)], 'bet2', F_(18, 9), L=1.4)
    lathe(0, 0, 20.7, [(0, 0), (1.9, 0), (2.35, .16), (2.45, .34), (2.62, .40), (2.62, .78), (2.40, .86)], 'alup', F_(48, 20), L=9, ferme=False); lathe(0, 0, 21.5, [(2.40, 0), (2.44, .06), (1.35, 2.35), (.06, 5.0), (0, 5.02)], 'alup', F_(32, 16), L=9, ferme=False); tube([(0, 0, 26.3), (0, 0, 28.0)], .03, 'ac', 6, L=9); boule(0, 0, 27.0, .13, 'lait', nu=12, nv=8)
    LOIN or [tube([(*rnd(2.44, t), 21.56), (*rnd(.05, t), 26.5)], .030, 'ac', 4, L=9) for t in np.linspace(0, 2*pi, 17)[:-1]]
    for i in range(18 if LOIN else 36): t = i*2*pi/(18 if LOIN else 36); tube([(*rnd(2.35, t), 20.85), (*rnd(8.6, t), 4.42)], .016 if not LOIN else .022, 'ac', 3, L=9); LOIN or tube([(*rnd(8.38, t), 5.0), (*rnd(8.52, t), 4.62)], .035, 'nrm', 5, L=9)
    # dedans
    G.objet(N('b_ssof')); lathe(0, 0, Z0+.01, [(R0-.05, 0), (0, .001)], 'carb' if 'carb' in sculpt.MAT else 'pin', F_(48, 24), L=.9, ferme=False); lathe(0, 0, Z0+Hv-.02, [(0, 0), (R0-.02, 0)], 'laq', F_(48, 24), L=9, ferme=False); [lathe(0, 0, Z0+Hv-.10, [(r, 0), (r+.10, 0), (r+.10, .08), (r, .08)], 'pin', F_(48, 20), L=9, ferme=False) for r in (3.0, 4.0, 5.0, 6.0, 6.9)]
    lathe(0, 0, Z0, [(2.4, 0), (2.4, Hv)], 'pinf', F_(36, 18), L=.6, ferme=False); lathe(0, 0, Z0, [(2.44, 0), (2.44, .16), (2.40, .18)], 'melf', F_(36, 18), L=9, ferme=False)
    for i, t in enumerate(np.linspace(0, 2*pi, 9)[:-1]):
        with G.at(0, 0, 0, rz=t+AE):   # les affiches, les présentoirs de dépliants autour du pilier
            if i % 2 == 0: u = (i//2) % 4; lz(-.50, .50, -2.50, -2.42, Z0+1.12, Z0+2.52, 'melf', .012, L=9); plan(-.45, .45, Z0+1.17, Z0+2.47, -2.51, 'pl_aff', ((u%4)/4+.002, (u%4+1)/4-.002, 1/3+.002, 2/3-.002)) if not i else [nappe([[(x, -2.51, z) for x in (-.45, .45)] for z in (a, b)], m, vers=(0, -1, 0), L=9) for a, b, m in ((Z0+1.17, Z0+1.75, ('verp', 'nei', 'herb', 'bleup')[u]), (Z0+1.75, Z0+2.47, ('gbleu', 'gbleu', 'jfl', 'rouge_')[u]))]+[G.add([(-.45, -2.516, Z0+1.55), (.45, -2.516, Z0+1.55), (.12, -2.516, Z0+2.25), (-.15, -2.516, Z0+1.95)], [np.array([[0, 1, 2, 3]])], 'nei', L=9)]
            else:
                g = np.random.default_rng(i); lz(-.55, .55, -2.74, -2.42, Z0, Z0+2.0, 'pin', .01, L=.6)
                for q in range(4): lz(-.55, .55, -2.98+q*.05, -2.7, Z0+.35+q*.40, Z0+.38+q*.40, 'mel', .004, L=9); LOIN or [G.add([(-.5+j*.145, -2.92+q*.05, Z0+.39+q*.40), (-.38+j*.145, -2.92+q*.05, Z0+.39+q*.40), (-.38+j*.145, -2.80+q*.05, Z0+.64+q*.40), (-.5+j*.145, -2.80+q*.05, Z0+.64+q*.40)], [np.array([[0, 1, 2, 3]])], ('fl8', 'jfl', 'gbleu', 'verp', 'blanc_', 'oran')[g.integers(6)], L=9) for j in range(7)]
    a_ = np.linspace(-.85, .85, F_(17, 7))   # la banque d'accueil, en arc, face à la porte
    P = lambda r, z: [(*rnd(r, AE+a), Z0+z) for a in a_]; nappe([P(4.55, 0), P(4.55, .98)], 'mel', vers=(-1, 0, 0), L=.8); nappe([P(4.62, .98), P(4.62, 1.04)], 'melf', vers=(-1, 0, 0), L=9); nappe([P(4.62, 1.04), P(3.95, 1.04)], 'pin', vers=(0, 0, 1), L=9); nappe([P(4.0, 0), P(4.0, 1.0)], 'pinf', vers=(1, 0, 0), L=9)
    LOIN or [poutre((*rnd(4.58, AE+a), Z0+.05), (*rnd(4.58, AE+a), Z0+.95), .05, .05, .04, 'melf', (math.cos(AE+a), math.sin(AE+a), 0)) for a in np.linspace(-.8, .8, 11)]
    for a, m, r in ((-.6, 'fl8', .06), (.62, 'verp', .05), (.1, 'lait', .05)): x, y = rnd(4.3, AE+a); lathe(x, y, Z0+1.04, [(r, 0), (r*1.2, .10), (r*.8, .14)], m, 10, L=9)
    with G.at(*rnd(4.3, AE+.35), Z0+1.04, rz=AE+.35): lz(-.20, .20, -.13, .13, 0, .11, 'crg', .02, L=9); lz(-.16, .16, -.02, .12, .11, .30, 'crg', .02, L=9)
    for t in (AE+1.35, AE-1.35, AE+2.2):   # les bancs, les plantes
        with G.at(0, 0, 0, rz=t): lz(-.8, .8, -6.6, -6.15, Z0+.36, Z0+.46, 'fl8', .03, L=9); [lz(s*.6-.04, s*.6+.04, -6.55, -6.2, Z0, Z0+.36, 'melf', .01, L=9) for s in S2]; g = np.random.default_rng(7); lathe(1.25, -6.35, Z0, [(.20, 0), (.26, .36), (.22, .38)], 'rouge_', 14, L=9); [feuil(1.25+g.uniform(-.22, .22), -6.35+g.uniform(-.22, .22), Z0+.5+g.uniform(0, .7), .22, g, 4) for _ in range(6 if LOIN else 16)]
    for a in (-.6, 0, .6): x, y = rnd(4.3, AE+a); tube([(x, y, Z0+2.2), (x, y, Z0+Hv)], .008, 'nrm', 4, L=9); lathe(x, y, Z0+1.98, [(.20, 0), (.08, .15), (.02, .22)], 'fl8', F_(16, 8), L=9, ferme=False); boule(x, y, Z0+2.0, .07, 'lampe_', nu=9, nv=6)
    LAMPES[G.cur] = [(*rnd(4.9, AE+k*pi/3), Z0+2.4, 1.6, .3) for k in range(6)]
    G.objet(N('verre_gof')); lathe(0, 0, 0, [(R0, Z0+.50), (R0, Z0+Hv-.06)], 'toi_', F_(56, 28), L=9, ferme=False)
    with G.at(0, 0, 0, rz=AE): lz(-1.6, 1.6, -R0-.875, -R0-.865, Z0+.08, 2.7, 'toi_', 0, L=9)
def panneaux():
    G.objet(N('p_plan'))   # le plan des pistes, en relief, sous son petit toit
    [lz(s*1.30-.07, s*1.30+.07, -.07, .07, -.4, 2.5, 'madf', .015, L=2) for s in S2]; lz(-1.25, 1.25, -.03, .06, .85, 2.30, 'madr', .01, L=2); [lz(*q, -.09, .0, *r, 'melf', .015, L=9) for q, r in (((-1.25, 1.25), (.83, .92)), ((-1.25, 1.25), (2.22, 2.32)), ((-1.25, -1.16), (.83, 2.3)), ((1.16, 1.25), (.83, 2.3)))]
    f = lambda x, z: .05*max(0, math.sin(x*5+1)*.5+.5)*((z-.95)/1.1)+.03*math.sin(x*11+z*7)*((z-.95)/1.1); hb = lambda x: 1.62+.30*abs(math.sin(x*2.6+.7))+.10*abs(math.sin(x*7)); nappe([[(x, -.034, z) for x in (-1.16, 1.16)] for z in (.92, 2.0)], 'gbleu', vers=(0, -1, 0), L=9)
    X = np.linspace(-1.15, 1.15, F_(31, 13)); K = np.linspace(0, 1, F_(9, 4)); nappe([[(x, -.045-f(x, .92+(hb(x)-.92)*t), .92+(hb(x)-.92)*t) for x in X] for t in K], 'nei', vers=(0, -1, 0), L=9)
    if not LOIN:
        for i, (m, x0) in enumerate((('verp', -.8), ('gbleu', -.35), ('rouge_', .1), ('nrm', .55), ('verp', .9))): P = [(x0+.12*math.sin(t*7+i), 1.0+(hb(x0)-1.1)*t) for t in np.linspace(0, 1, 9)]; tube([(x, -.055-f(x, z), z) for x, z in P], .011, m, 5, L=9); boule(P[-1][0], -.07-f(*P[-1]), P[-1][1], .03, m, nu=8, nv=5)
    lz(-1.16, 1.16, -.05, -.03, 2.0, 2.22, 'blanc_', .003, L=9); lettres('PLAN DES PISTES', 0, -.05, 2.05, .12, .012, 'fl8', SB); toitb(1.6, .45, 2.45, .34)
    G.objet(N('p_wc')); lz(-1.2, 1.2, -.95, .95, -.6, .12, 'pierre', .02, L=.9); logs(-1.05, 1.05, -.8, .8, .12, 2.3); lz(-1.0, 1.0, -.75, .75, .1, 2.3, 'madf', 0, L=2); toitb(1.55, 1.2, 2.3, .75)
    for s, t in ((-1, 'Dames'), (1, 'Messieurs')): porte(s*.52, .70, 1.95, -.89, .12, vitre=False); LOIN or [lz(s*.52-.22, s*.52+.22, -.985, -.955, 1.50, 1.64, 'blanc_', .01, L=9), lettres(t, s*.52, -.985, 1.535, .062, .006, 'bleup', SB)]
    boule(0, -1.0, 2.05, .09, 'lampe_', nu=10, nv=7)
    G.objet(N('p_cab'))   # la cabane du préposé, en rondins
    lz(-1.45, 1.45, -1.35, 1.35, -.9, .10, 'pierre', .03, L=.9); logs(-1.25, 1.25, -1.1, 1.1, .10, 2.35); lz(-1.2, 1.2, -1.05, 1.05, .05, 2.4, 'madf', 0, L=2); porte(-.62, .78, 1.92, -1.19, .10); fen(.62, 1.12, .62, .80, -1.19); toitb(1.8, 1.65, 2.35, .95); tube([(.8, .5, 2.6), (.8, .5, 3.75)], .09, 'fonte', F_(10, 6), L=9); lathe(.8, .5, 3.75, [(.16, 0), (.16, .03), (0, .14)], 'fonte', 10, L=9)
    LOIN or (lz(.2, 1.1, -1.38, -1.34, 2.08, 2.30, 'banb', .01, L=.6), [tube([(1.36, -.6+.12*k, .15), (1.42, -.6+.12*k, 1.85)], .018, m, 5, L=9) for k, m in enumerate(('fl8', 'fl8', 'gbleu', 'gbleu'))])
    G.objet(N('p_pote'))   # le grand poteau aux panneaux rouges
    lathe(0, 0, -.3, [(.16, 0), (.16, .42), (.11, .46)], 'bet2', F_(12, 7), L=1.4); tube([(0, 0, .1), (0, 0, 5.6)], .075, 'grt', F_(12, 6), L=9); boule(0, 0, 5.62, .10, 'lait', nu=10, nv=7)
    for i, (t, s) in enumerate((('PISTES', 1), ('ÉCOLE DE SKI', -1), ('PARKING', 1), ('TÉLÉSIÈGE', -1), ('PISCINE', 1))):
        z = 4.95-i*.44; w = .78; G.add([(s*a+(.12*s), y, z+b) for y in (-.13, -.09) for a, b in ((-w, -.17), (w-.12, -.17), (w+.08, 0), (w-.12, .17), (-w, .17))], [np.array([[0, 1, 2, 3, 4]])[:, ::s], np.array([[9, 8, 7, 6, 5]])[:, ::s], np.array([[j, j+5, (j+1) % 5+5, (j+1) % 5] for j in range(5)])[:, ::s]], 'rouge_', L=9, ang=20); lettres(t, s*.08, -.131, z-.075, .15, .008, 'blanc_', SB)
    G.objet(N('p_port'))   # le portique de bois rouge des remontées, ses grands montants, sa traverse
    for s in S2: lz(s*2.75-.17, s*2.75+.17, -.17, .17, -.9, 3.3, 'potr', .03, L=9); lz(s*2.75-.26, s*2.75+.26, -.26, .26, -.9, .30, 'pierre', .03, L=.9); LOIN or poutre((s*2.75, 0, 2.5), (s*1.95, 0, 3.25), .14, .14, .14, 'potrf', (0, 1, 0))
    lz(-3.3, 3.3, -.14, .14, 3.2, 3.72, 'potr', .04, L=9); lz(-3.4, 3.4, -.30, .30, 3.72, 3.80, 'zinc_', .02, L=9); lettres('LE CORBIER', 0, -.14, 3.33, .27, .03, 'blanc_', SB)
    with G.at(0, 0, 0, rz=pi): lettres('LE CORBIER', 0, -.14, 3.33, .27, .03, 'blanc_', SB)
    G.objet(N('p_tour')); lz(-.10, .10, -.38, .38, -.3, .98, 'alup', .04, L=9); lz(-.12, .12, -.42, .42, .98, 1.04, 'nrm', .02, L=9); lathe(-.13, 0, .84, [(.10, 0), (.10, .10), (0, .12)], 'grf', 10, L=9)
    for k in range(3): a = k*2*pi/3+.4; tube([(-.14, 0, .86), (-.14-.16, .46*math.cos(a), .86+.46*math.sin(a))], .020, 'ac', 7, L=9)
def scene_():
    G.objet(N('p_scene')); W, D = 3.0, 2.0
    lames(-W, W, -D-.02, -D+.03, -.30, .46, 'brq', 4 if LOIN else 22, .008, 5)
    for s in S2:
        with G.at(0, 0, 0, rz=s*pi/2): lames(-D, D, -W-.02, -W+.03, -.30, .46, 'brq', 3 if LOIN else 15, .008, 5)
    with G.at(0, 0, 0, rz=pi): lames(-W, W, -D-.02, -D+.03, -.30, .46, 'brq', 3 if LOIN else 12, .008, 5)
    n = 6 if LOIN else 18; [lz(-W-.06, W+.06, -D-.08+i*(2*D+.16)/n+.004, -D-.08+(i+1)*(2*D+.16)/n-.004, .44, .50, 'platb', .006, L=2) for i in range(n)]
    for s in S2: [lz(s*2.3-.55, s*2.3+.55, -D-.38-.30*k, -D-.02, -.3, .32-.17*k, 'melc', .012, L=.9) for k in range(2)]   # les marches, de chaque côté
    for a in S2:
        for b in S2:
            lz(a*2.8-.10, a*2.8+.10, b*1.8-.10, b*1.8+.10, .5, 3.15, 'madr', .02, L=2); lz(a*2.8-.15, a*2.8+.15, b*1.8-.15, b*1.8+.15, .5, .66, 'pierre', .02, L=.9)
            poutre((a*2.8, b*1.8, 2.45), (a*2.15, b*1.8, 3.1), .10, .12, .12, 'madf', (0, 1, 0)); poutre((a*2.8, b*1.8, 2.45), (a*2.8, b*1.2, 3.1), .10, .12, .12, 'madf', (1, 0, 0))
    [lz(-3.15, 3.15, b*1.8-.10, b*1.8+.10, 3.08, 3.28, 'madf', .02, L=2) for b in S2]; [lz(a*2.8-.10, a*2.8+.10, -2.2, 2.2, 3.10, 3.30, 'madf', .02, L=2) for a in S2]; toitb(3.65, 2.75, 3.22, 1.35)
    for a in S2:   # les pignons, leurs planches découpées
        G.add([(a*2.8, -1.8, 3.28), (a*2.8, 1.8, 3.28), (a*2.8, 0, 4.40)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'madf', L=2, ang=20)
    n = 8 if LOIN else 26   # le lambrequin de bois découpé, sur le devant
    for b in S2:
        for i in range(n): x = -3.5+(i+.5)*7/n; q = 3.5/n; G.add([(x+c*q*.94, b*2.62+e, z) for e in (-.014, .014) for c, z in ((-1, 3.30), (1, 3.30), (1, 3.06), (0, 2.96), (-1, 3.06))], [np.array([[4, 3, 2, 1, 0]]), np.array([[5, 6, 7, 8, 9]]), np.array([[j, j+5, (j+1) % 5+5, (j+1) % 5] for j in range(5)])], 'banb', L=.6, ang=20, dehors=True)
    lz(-1.45, 1.45, -2.72, -2.66, 3.30, 3.66, 'potr', .02, L=9); lettres('LE CORBIER EN FÊTE', 0, -2.72, 3.41, .15, .015, 'jfl', SB)
    # au fond et sur les côtés : la balustrade découpée
    def balu(a, b):
        n = max(2, round((b-a)/(.5 if LOIN else .21)))
        for i in range(n):
            x = a+(i+.5)*(b-a)/n; r = (b-a)/n/2*.92; s_ = [(0, 1), (.25, 1), (.34, .55), (.46, 1), (.62, 1), (.72, .5), (.80, 1), (.86, 1)] if not LOIN else [(0, 1), (.86, 1)]; Q = [(x+r*q, .56+z) for z, q in s_]+[(x-r*q, .56+z) for z, q in s_[::-1]]; m = len(Q); G.add([(u, -.012, v) for u, v in Q]+[(u, .012, v) for u, v in Q], [np.array([list(range(m))]), np.array([list(range(m, 2*m))[::-1]]), np.array([[j, j+m, (j+1) % m+m, (j+1) % m] for j in range(m)])], 'banb', L=9, ang=20)
        lz(a, b, -.05, .05, 1.42, 1.50, 'melf', .015, L=9); lz(a, b, -.03, .03, .60, .66, 'melf', .01, L=9)
    with G.at(0, 1.9, 0, rz=pi): balu(-2.7, 2.7)
    for s in S2:
        with G.at(s*2.88, 0, 0, rz=s*pi/2): balu(-1.7, 1.7)
    G.objet(N('p_batt'))   # la batterie : la grosse caisse, les toms, la caisse claire, le charleston, les cymbales, le tabouret
    def fut(x, y, z, r, h, rx=0, m='fl8'):
        with G.at(x, y, z, rx=rx): lathe(0, 0, 0, [(r, 0), (r, h)], m, F_(26, 12), L=9, ferme=False); [lathe(0, 0, q, [(r+.002, 0), (r+.014, .003), (r+.014, .020), (r+.002, .023)], 'ac', F_(26, 12), L=9, ferme=False) for q in (0, h-.023)]; [lathe(0, 0, q, [(r, 0), (0, .002*s)], 'blanc_', F_(26, 12), L=9, ferme=False) for q, s in ((h-.004, 1), (.004, -1))]; LOIN or [tube([((r+.018)*math.cos(a), (r+.018)*math.sin(a), .02), ((r+.018)*math.cos(a), (r+.018)*math.sin(a), h-.02)], .006, 'ac', 5, L=9) for a in np.linspace(0, 2*pi, 9)[:-1]]
    fut(0, .12, .33, .30, .42, pi/2); LOIN or lettres('LES LOUPIOTS', 0, -.305, .30, .055, .003, 'fl8', SB); fut(-.17, .02, .72, .145, .17, -.25); fut(.17, .02, .72, .155, .18, -.25); fut(-.44, .30, .50, .175, .13); fut(.50, .34, .20, .20, .38)
    for x, y, z, r in ((-.62, .02, 1.12, .23), (.62, .0, 1.18, .25), (-.66, .38, .82, .17), (-.66, .38, .85, .17)): lathe(x, y, z, [(r, 0), (r*.4, .018), (.04, .03), (0, .045)], 'lait', F_(26, 12), L=9, ferme=False); tube([(x, y, .16), (x, y, z+.06)], .011, 'ac', 6, L=9); [tube([(x, y, .30), (x+.20*math.cos(a), y+.20*math.sin(a), 0)], .008, 'ac', 5, L=9) for a in (.3, 2.4, 4.5)]
    for x, y in ((-.44, .30), (.50, .34)): [tube([(x+.14*math.cos(a), y+.14*math.sin(a), .5), (x+.22*math.cos(a), y+.22*math.sin(a), 0)], .008, 'ac', 5, L=9) for a in (.3, 2.4, 4.5)]
    lathe(0, .62, .43, [(.16, 0), (.17, .04), (.14, .08), (0, .085)], 'cou', F_(20, 10), L=9); tube([(0, .62, .1), (0, .62, .43)], .018, 'ac', 7, L=9); [tube([(0, .62, .25), (.2*math.cos(a), .62+.2*math.sin(a), 0)], .010, 'ac', 5, L=9) for a in (.3, 2.4, 4.5)]
    G.objet(N('p_ampl'))   # l'ampli : ses deux étages, la toile, les coins de fer, les boutons
    for z, h in ((.04, .62), (.67, .24)):
        lz(-.36, .36, -.20, .20, z, z+h, 'cou', .02, L=9); lz(-.32, .32, -.212, -.195, z+.04, z+h-.04, 'gris1' if z > .5 else 'filt', .004, L=9)
        LOIN or [boule(a*.34, b*.18, z+(h if c else 0), .035, 'ac', nu=7, nv=5) for a in S2 for b in S2 for c in (0, 1)]
    if not LOIN: [lathe_y(x, -.21, .35+dz, .125, 'nrm') for x in (-.155, .155) for dz in (-.14, .16)]; [boule(-.24+k*.08, -.222, .80, .018, 'lait', (1, .8, 1), 7, 5) for k in range(7)]; tube([(-.12, 0, .91), (-.12, 0, .96), (.12, 0, .96), (.12, 0, .91)], .014, 'cou', 6, L=9)
    G.objet(N('p_micro')); lathe(0, 0, 0, [(.15, 0), (.14, .02), (.02, .035)], 'cou', F_(16, 9), L=9); tube([(0, 0, .02), (0, 0, 1.38)], .010, 'ac', 6, L=9); tube([(0, .02, 1.36), (0, -.16, 1.46)], .009, 'ac', 6, L=9); tube([(0, -.10, 1.44), (0, -.23, 1.485)], .014, 'cou', 7, L=9); boule(0, -.255, 1.495, .030, 'grt', nu=10, nv=7)
    G.objet(N('p_pied')); tube([(0, 0, .5), (0, 0, 3.0)], .026, 'nrm', 8, L=9); [tube([(0, 0, .75), (.42*math.cos(a), .42*math.sin(a), 0)], .018, 'nrm', 6, L=9) for a in (.3, 2.4, 4.5)]; lathe(0, 0, 1.6, [(.04, 0), (.05, .05), (.04, .10)], 'ac', 9, L=9); lz(-.10, .10, -.02, .02, 2.96, 3.02, 'nrm', .006, L=9)
def lathe_y(x, y, z, r, m):
    with G.at(x, y, z, rx=pi/2): lathe(0, 0, 0, [(r, 0), (r*.96, .012), (r*.80, .010), (r*.35, -.03), (r*.28, -.015), (0, -.008)], m, F_(20, 10), L=9, ferme=False)
def jeux_():
    G.objet(N('p_acro'))   # l'accrobranche : quatre mâts inclinés deux à deux, orange, les plates-formes, le filet, le pont de singe, l'échelle
    M_ = [(-3.6, 0), (-1.2, 0), (1.2, 0), (3.6, 0)]
    for x, _ in M_:
        for s in S2: tube([(x, s*1.05, -.5), (x, s*.42, 4.3)], .085, 'oran', F_(12, 6), L=9); lathe(x, s*1.03, -.4, [(.20, 0), (.20, .44), (.10, .48)], 'bet2', F_(12, 7), L=1.4); boule(x, s*.42, 4.32, .10, 'oranf', nu=10, nv=6)
        for z in (1.95, 3.85): y = 1.05-(z+.5)/4.8*.63; tube([(x, -y-.12, z), (x, y+.12, z)], .055, 'oranf', F_(10, 6), L=9)
    for z, y in ((3.85, .47), (1.95, .73)): [tube([(-3.7, s*y, z), (3.7, s*y, z)], .045, 'oranf', F_(9, 5), L=9) for s in S2]
    for a, b in ((-3.65, -2.5), (2.5, 3.65)):   # les deux plates-formes, leurs garde-corps
        n = 3 if LOIN else 8; [lz(a+i*(b-a)/n+.006, a+(i+1)*(b-a)/n-.006, -.80, .80, 1.98, 2.03, 'melc', .008, L=.9) for i in range(n)]
        for s in S2: [tube([(a, s*.74, z), (b, s*.74, z)], .02, 'corde', 6, L=9) for z in (2.4, 2.75, 3.1)]
    # le pont de singe, entre les deux : les rondins pendus à leurs cordes
    n = 7 if LOIN else 13; c = lambda t: 2.0-.30*4*t*(1-t)
    for s in S2: tube([(-2.5+5*t, s*.45, c(t)) for t in np.linspace(0, 1, F_(17, 7))], .018, 'corde', 5, L=9); tube([(-2.5+5*t, s*.60, c(t)+1.0) for t in np.linspace(0, 1, F_(17, 7))], .022, 'corde', 5, L=9)
    for i in range(n): t = (i+.5)/n; x = -2.5+5*t; tube([(x, -.50, c(t)), (x, .50, c(t))], .045, 'melc', F_(9, 5), L=.9); LOIN or [tube([(x, s*.45, c(t)), (x, s*.60, c(t)+1.0)], .010, 'corde', 4, L=9) for s in S2]
    # le grand filet à grimper, tendu à droite ; l'échelle à gauche ; le pneu
    f = lambda u, v: (3.75+.95*(1-v), -.75+1.5*u, 2.0*v); k = 5 if LOIN else 8
    for i in range(k+1): u = i/k; tube([f(u, 0), f(u, 1)], .014, 'corde', 4, L=9); tube([f(0, u), f(1, u)], .014, 'corde', 4, L=9)
    [tube([(-3.75-.75, s*.32, 0), (-3.62, s*.32, 2.05)], .040, 'melc', F_(8, 5), L=.9) for s in S2]; [tube([(-3.75-.75*(1-t), -.32, 2.0*t), (-3.75-.75*(1-t), .32, 2.0*t)], .028, 'mel', F_(8, 5), L=9) for t in np.linspace(.12, .92, 7)]
    with G.at(0, 0, .75, rx=pi/2): lathe(0, 0, -.09, [(.20, 0), (.34, -.01), (.38, .05), (.38, .13), (.34, .19), (.20, .18), (.24, .09), (.20, 0)], 'cou', F_(24, 12), L=9, ferme=False)
    [tube([(a*.05, 0, 1.12), (a*.30, 0, 1.72)], .013, 'corde', 5, L=9) for a in S2]
    for i, m in enumerate(('gr', 'gj', 'gb', 'gv')): n_ = 9; G.add([(-2.2+i*1.25+a, -.50, z) for a, z in ((0, 3.80), (.9, 3.80), (.45, 3.30))], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], m, L=9)
    G.objet(N('p_bonh'))   # le bonhomme de neige en résine : le chapeau, l'écharpe, les boutons, les bras de bois
    lathe(0, 0, 0, [(.85, 0), (.85, .06), (.80, .10), (0, .10)], 'bet2', F_(28, 14), L=1.4); boule(0, 0, .62, .58, 'nei', (1, 1, .95), F_(24, 12), F_(16, 8)); boule(0, 0, 1.38, .42, 'nei', (1, 1, .95), F_(22, 12), F_(14, 8)); boule(0, 0, 1.96, .30, 'nei', nu=F_(20, 10), nv=F_(13, 7))
    lathe(0, 0, 2.18, [(.36, 0), (.36, .03), (.23, .04), (.21, .34), (.20, .36), (0, .36)], 'cou', F_(24, 12), L=9); lathe(0, 0, 2.225, [(.232, 0), (.228, .07)], 'fl8', F_(24, 12), L=9, ferme=False); lathe(0, 0, 1.66, [(.26, 0), (.31, .05), (.27, .11)], 'fl8', F_(24, 12), L=9, ferme=False); poutre((.13, -.30, 1.72), (.20, -.45, 1.22), .13, .16, .04, 'fl8', (1, 0, 0))
    tube([(0, -.26, 1.95), (0, -.40, 1.94), (0, -.56, 1.92)], .0, 'oran', 3) if False else G.add([(.055*math.cos(a), -.27, 1.95+.055*math.sin(a)) for a in np.linspace(0, 2*pi, 9)[:-1]]+[(0, -.60, 1.92)], [np.array([[i, (i+1) % 8, 8] for i in range(8)])], 'oran', L=9, ang=80, dehors=True)
    [boule(s*.10, -.265, 2.06, .034, 'cou', nu=9, nv=6) for s in S2]; [boule(.02*math.sin(i*3), y, z, .036, 'cou', nu=9, nv=6) for i, (y, z) in enumerate(((-.415, 1.42), (-.41, 1.26), (-.575, .78), (-.575, .55)))]; LOIN or [boule(-.13+.043*i, -.27-.012*math.cos((i-3)*.4), 1.86+.012*(i-3)**2*.6, .015, 'cou', nu=6, nv=4) for i in range(7)]
    for s in S2: tube([(s*.36, 0, 1.45), (s*.62, -.05, 1.66), (s*.86, -.08, 1.95)], .024, 'melf', 6, L=9); tube([(s*.72, -.06, 1.78), (s*.90, -.12, 1.78)], .014, 'melf', 5, L=9)
    G.objet(N('p_banr'))   # le banc du chemin : un demi-tronc
    for z, y, r in ((.45, 0, .20),): K = np.linspace(0, pi, F_(9, 5)); nappe([[(x, y-r*math.cos(t), z-r*.75*math.sin(t)) for t in K] for x in (-.9, .9)], 'madf', vers=(0, 0, -1), L=2); nappe([[(x, y+q, z+.002) for q in (-r, r)] for x in (-.9, .9)], 'melc', vers=(0, 0, 1), L=.9); [nappe([[(s*.9, y-r*math.cos(t)*q, z-r*.75*math.sin(t)*q) for t in K] for q in (1, .01)], 'pin', vers=(s, 0, 0), L=9) for s in S2]
    [tube([(s*.6, -.14, 0), (s*.6, .0, .34)], .06, 'madf', F_(8, 5), L=2) or tube([(s*.6, .14, 0), (s*.6, .0, .34)], .06, 'madf', F_(8, 5), L=2) for s in S2]
    g = np.random.default_rng(11)
    for i in range(3):   # trois rochers
        G.objet(N(f'p_roc{i}')); nu, nv = (9, 6) if LOIN else (22, 14); ph = g.uniform(0, 9, 6); V = [np.array(v) for v in g.normal(size=(9, 3))]; V = [v/np.linalg.norm(v) for v in V]; cut = g.uniform(.58, .86, 9)
        def R_c(d):   # un bloc taillé par des plans, arrondi aux arêtes
            r = 1.0+.05*math.sin(d[0]*5+ph[0])*math.sin(d[1]*6+ph[1])+.03*math.sin(d[2]*13+ph[2])
            for v, c_ in zip(V, cut):
                q = float(np.dot(d, v))
                if q > .3: r = min(r, c_/q+.02*math.sin(d[0]*17+d[1]*13))
            return r
        P = []
        for v in np.linspace(-pi/2, pi/2, nv): P.append([(lambda d: tuple(np.array(d)*R_c(d)*np.array((.85, .60, .55))+np.array((0, 0, .18))))((math.cos(v)*math.cos(u), math.cos(v)*math.sin(u), math.sin(v))) for u in np.linspace(0, 2*pi, nu)])
        nappe(P, 'roch', L=1.6)
    G.objet(N('p_mar')); tube([(-.9, 0, .05), (.9, 0, .05)], .10, 'madf', F_(9, 5), L=2); [boule(s*.9, 0, .05, .099, 'pin', (.08, 1, 1), 9, 6) for s in S2]; [tube([(s*.7, -.12, -.2), (s*.7, -.12, .16)], .035, 'madr', 6, L=2) for s in S2]
    G.objet(N('p_dal')); A = np.linspace(0, 2*pi, 10)[:-1]; Q = [((.82+.06*math.sin(a*3+1))*math.copysign(abs(math.cos(a))**.6, math.cos(a)), (.29+.03*math.sin(a*2))*math.copysign(abs(math.sin(a))**.6, math.sin(a))) for a in A]; m = len(Q); G.add([(x, y, -.15) for x, y in Q]+[(x, y, .055) for x, y in Q]+[(x*.96, y*.92, .075) for x, y in Q], [np.array([[j, (j+1) % m, (j+1) % m+m, j+m] for j in range(m)]+[[j+m, (j+1) % m+m, (j+1) % m+2*m, j+2*m] for j in range(m)]), np.array([list(range(2*m, 3*m))])], 'sdal', L=1.2, ang=20)
    G.objet(N('p_gani'))   # la ganivelle : trois mètres de lattes de châtaignier, deux piquets
    [tube([(x, 0, -.4), (x, 0, 1.25)], .045, 'madf', F_(8, 5), L=2) for x in (-1.5, 0)]; n = 14 if LOIN else 34
    for i in range(n): x = -1.5+(i+.5)*3/n; h_ = 1.08+.06*math.sin(i*2.7); G.add([(x+a, y, z) for y in (-.012, .012) for a, z in ((-.022, .06), (.022, .06), (.022, h_), (0, h_+.05), (-.022, h_))], [np.array([[0, 1, 2, 3, 4]]), np.array([[9, 8, 7, 6, 5]]), np.array([[j, j+5, (j+1) % 5+5, (j+1) % 5] for j in range(5)])], 'melc', L=.9, ang=20)
    [tube([(-1.5, y, z), (1.5, y, z)], .005, 'ac', 3, L=9) for z in (.28, .88) for y in (-.018, .018)]
def tapis():   # trois mètres du tapis roulant couvert : les arceaux, le tapis nervuré, ses longerons
    G.objet(N('p_tun')); K = lambda r, n: [(r*math.cos(t), .55+(r*1.05)*math.sin(t)) for t in np.linspace(0, pi, n)]
    for x in ((-1.5,) if LOIN else (-1.5, -.5, .5)): tube([(x, 1.15, -.3)]+[(x, y, z) for y, z in K(1.15, F_(17, 8))]+[(x, -1.15, -.3)], .035, 'alup', F_(7, 4), L=9)
    for a in (0, .5, 1): t = a*pi; tube([(x, 1.15*math.cos(t), .55+1.2*math.sin(t)) for x in (-1.5, 1.5)], .022, 'alup', 5, L=9)
    lz(-1.5, 1.5, -.42, .42, -.2, .18, 'grf', .01, L=9); lz(-1.5, 1.5, -.33, .33, .18, .205, 'cou', 0, L=9); LOIN or [lz(x, x+.03, -.33, .33, .205, .217, 'nrm', 0, L=9) for x in np.arange(-1.48, 1.5, .10)]; [lz(-1.5, 1.5, *sorted((s*.34, s*.46)), .16, .26, 'jtel', .015, L=9) for s in S2]; [lz(-1.5, 1.5, *sorted((s*.48, s*1.12)), -.1, .10, 'melc', .006, L=.9) for s in S2]
    G.objet(N('verre_gtun')); n = F_(17, 8); [nappe([[(x, y*q, .55+(z-.55)*q) for y, z in K(1.17, n)] for x in (-1.5, 1.5)], 'toi_', vers=(0, 0, 1), L=9) for q in (1,)]; [nappe([[(x, s*1.17, z) for z in (.05, .55)] for x in (-1.5, 1.5)], 'toi_', vers=(0, s, 0), L=9) for s in S2]
    G.objet(N('p_tubo'))   # l'entrée du tunnel (tournée vers +x) : le grand cadre rouge, son enseigne, la barrière
    P = [(1.18*math.cos(t), .55+1.24*math.sin(t)) for t in np.linspace(0, pi, F_(17, 8))]; tube([(0, 1.18, -.3)]+[(0, y, z) for y, z in P]+[(0, -1.18, -.3)], .085, 'rouge_', F_(10, 6), L=9); tube([(.0, 1.6, -.3), (.0, 1.6, 1.0), (1.3, 1.6, 1.0), (1.3, 1.6, -.3)], .028, 'ac', 7, L=9); tube([(.0, -1.6, -.3), (.0, -1.6, 1.0), (1.3, -1.6, 1.0), (1.3, -1.6, -.3)], .028, 'ac', 7, L=9)
    with G.at(0, 0, 0, rz=pi/2): lz(-.85, .85, -.12, -.06, 1.98, 2.32, 'rouge_', .04, L=9); lettres('TAPIS', 0, -.12, 2.06, .18, .015, 'blanc_', SB)
def remontees():
    G.objet(N('gare_tel'))   # la gare du grand télésiège (la montée part vers -y) : le quai, les piliers, la machinerie sous sa coque crème
    lz(-4.6, 4.6, -5.0, 4.2, -2.4, 0, 'bet2', .03, L=1.4); lz(-3.6, 3.6, -4.8, -1.0, 0, .02, 'cou', 0, L=9); lz(-3.6, 3.6, -3.25, -3.15, .02, .028, 'jtel', 0, L=9)
    lathe(0, 0, 0, [(.75, 0), (.70, .25), (.42, .32), (.40, 2.25), (.55, 2.35), (.55, 2.45), (0, 2.45)], 'grt', F_(24, 12), L=9)
    for s in S2: lz(s*4.25-.22, s*4.25+.22, -.45, .45, -.2, 3.35, 'grt', .03, L=9); lz(s*4.25-.34, s*4.25+.34, -.60, .60, -.2, .30, 'bet2', .03, L=1.4); lz(s*4.25-.24, s*4.25+.24, -.46, .46, 1.0, 1.25, 'jtel', .02, L=9)
    [lz(-4.6, 4.6, y-.12, y+.12, 3.22, 3.50, 'grf', .02, L=9) for y in (-1.2, 1.2)]; [lz(x-.10, x+.10, -1.6, 1.6, 3.24, 3.46, 'grf', .02, L=9) for x in (-4.3, -2.2, 0, 2.2, 4.3)]; lathe(0, 0, 2.85, [(.42, 0), (.50, .10), (.50, .40)], 'grf', F_(20, 10), L=9)
    nu, nv = F_(28, 14), F_(29, 13); q = lambda c, e: math.copysign(abs(c)**e, c)   # la coque : un galet long, creusé d'une bande vitrée
    def coque(v0, v1, m, g_=0., e=.5): nappe([[(4.75*(1-g_)*q(math.cos(u), .45)*(.80+.20*math.cos(v)**.5 if math.cos(v) > 0 else .8), 1.95*(1-g_*1.6)*q(math.sin(u), .55)*(max(0, math.cos(v))**.45), 4.62+1.15*q(math.sin(v), .75)) for u in np.linspace(0, 2*pi, nu*2)] for v in np.linspace(v0, v1, max(3, int(nv*(v1-v0)/pi)))], m, L=9)
    coque(-pi/2, -.10, 'crg'); coque(-.12, .42, 'vitf', .012); coque(.40, pi/2, 'crg')
    lathe(0, 0, 0, [(0, 0)], 'crg', 4) if False else None
    for s in S2:
        with G.at(0, 0, 0, rz=0 if s < 0 else pi):
            lettres('LE CORBIER', .55, -1.98, 3.92, .36, .05, 'fl8', SB)
            for k, m in enumerate(('verp', 'bleup', 'fl8')): x = -2.55+k*.42; G.add([(x-.26, -1.99, 3.92), (x+.26, -1.99, 3.92), (x, -1.99, 4.36), (x-.26, -1.90, 3.92), (x+.26, -1.90, 3.92), (x, -1.90, 4.36)], [np.array([[0, 1, 2]]), np.array([[0, 3, 4, 1], [1, 4, 5, 2], [2, 5, 3, 0]])], m, L=9, ang=20)
    LOIN or [lz(x-.02, x+.02, s*1.93-.03, s*1.93+.03, 4.55, 5.05, 'crg', .006, L=9) for x in np.arange(-3.2, 3.3, .8) for s in S2]; lathe(1.8, 0, 5.66, [(.30, 0), (.30, .28), (.42, .32), (.42, .38), (0, .50)], 'grf', F_(14, 8), L=9)
    for x in (4.9, 5.35): tube([(x, .1, -.1), (x, .1, 4.6)], .025, 'jtel', 6, L=9)   # l'échelle, la passerelle
    [tube([(4.9, .1, z), (5.35, .1, z)], .016, 'jtel', 5, L=9) for z in np.arange(.3, 4.0, .6 if LOIN else .30)]; lz(4.45, 5.5, -1.3, 1.3, 3.50, 3.56, 'grf', .006, L=9); [tube([(5.45, y, 3.5), (5.45, y, 4.5)], .02, 'jtel', 5, L=9) for y in (-1.25, 0, 1.25)]; [tube([(5.45, -1.25, z), (5.45, 1.25, z)], .02, 'jtel', 5, L=9) for z in (4.0, 4.5)]
    for x in (-3.9, -1.9, 1.9, 3.9): tube([(x, 4.0, -.2), (x, 4.0, .95), (x, 2.9, .95), (x, 2.9, -.2)], .028, 'fl8', 7, L=9)   # les couloirs d'attente
    G.objet(N('gare_pet'))   # la poulie de retour des petits télésièges : le fût, la contre-fiche, le capot orange
    lz(-1.5, 1.5, -1.3, 2.6, -2.2, .0, 'bet2', .03, L=1.4); lathe(0, 0, 0, [(.60, 0), (.55, .22), (.34, .30), (.30, 2.25), (.48, 2.36), (.48, 2.48), (0, 2.48)], 'grt', F_(20, 10), L=9)
    lathe(0, 0, 2.95, [(.95, 0), (1.05, .06), (1.0, .34), (.55, .62), (0, .68)], 'oran', F_(28, 14), L=9); lathe(0, 0, 2.94, [(0, 0), (.95, 0)], 'grf', F_(20, 10), L=9, ferme=False); [poutre((s*.9, 2.3, 0), (s*.12, .1, 2.2), .16, .12, .16, 'grt', (1, 0, 0)) for s in S2]; lz(-1.0, 1.0, 2.1, 2.5, -.1, .25, 'bet2', .02, L=1.4)
    lettres('LE CORBIER', 0, -1.02, 3.04, .13, .03, 'blanc_', SB)
    G.objet(N('p_roue'))   # la grande poulie, sa jante, ses rayons (elle tourne)
    lathe(0, 0, 0, [(2.02, -.10), (2.24, -.10), (2.24, -.04), (2.17, 0), (2.24, .04), (2.24, .10), (2.02, .10), (2.02, -.10)], 'jtel', F_(56, 26), L=9, ferme=False); lathe(0, 0, -.12, [(.42, 0), (.42, .24), (0, .26)], 'jtel', F_(20, 10), L=9); [poutre((.35*math.cos(a), .35*math.sin(a), 0), (2.05*math.cos(a), 2.05*math.sin(a), 0), .16, .11, .13, 'jtel', (0, 0, 1)) for a in np.linspace(0, 2*pi, 9)[:-1]]
    G.objet(N('p_pylf')); lathe(0, 0, 0, [(.42, 0), (.33, 3.0), (.25, 9.0)], 'grt', F_(16, 8), L=9, ferme=False); [tube([(x, .55, .8), (x, .40, 9.0)], .02, 'grf', 4, L=9) for x in (-.17, .17)]; LOIN or [tube([(-.17, .55-.15*(z-.8)/8.2, z), (.17, .55-.15*(z-.8)/8.2, z)], .013, 'grf', 4, L=9) for z in np.arange(1.0, 9, .36)]
    G.objet(N('p_pyls')); lathe(0, 0, -1.2, [(.95, 0), (.92, 1.45), (.80, 1.55), (.5, 1.57)], 'bet2', F_(18, 9), L=1.4); LOIN or [boule(.62*math.cos(a), .62*math.sin(a), .37, .05, 'ac', (1, 1, .8), 6, 4) for a in np.linspace(0, 2*pi, 9)[:-1]]
    G.objet(N('p_pylt'))   # la tête (z = 0 : le câble) : le bras, les balanciers à galets, la passerelle, la lampe
    lz(-2.75, 2.75, -.16, .16, .55, .85, 'grt', .03, L=9); lathe(0, 0, .30, [(.27, 0), (.27, .62), (0, .66)], 'grt', F_(16, 8), L=9); [poutre((s*.2, 0, 1.75), (s*2.2, 0, .85), .08, .08, .08, 'grt', (0, 1, 0)) for s in S2]; tube([(0, 0, .9), (0, 0, 1.8)], .08, 'grt', 8, L=9)
    for s in S2:
        lz(s*2.2-.05, s*2.2+.05, -.10, .10, -.12, .6, 'grf', .015, L=9); [lz(*sorted((s*2.12, s*2.16)), -1.35, 1.35, z, z+.12, 'grf', .01, L=9) for z in (-.22,)]
        for y in np.linspace(-1.2, 1.2, 3 if LOIN else 7):
            with G.at(s*2.2, y, -.17, rz=pi/2):
                with G.at(0, 0, 0, rx=pi/2): lathe(0, 0, -.05, [(.0, 0), (.17, 0), (.17, .025), (.13, .035), (.13, .065), (.17, .075), (.17, .10), (0, .10)], 'cou' if y else 'cou', F_(16, 8), L=9)
        lz(*sorted((s*1.35, s*2.0)), -1.3, 1.3, -.20, -.17, 'grf', .004, L=9); [tube([(s*1.38, y, -.18), (s*1.38, y, .75)], .016, 'jtel', 5, L=9) for y in (-1.25, 1.25)]; tube([(s*1.38, -1.25, .74), (s*1.38, 1.25, .74)], .016, 'jtel', 5, L=9)
    G.objet(N('p_sieg'))   # le siège à trois places (z = 0 : le câble ; devant : -y) : la pince, la suspente courbe, les lattes, les accoudoirs, le repose-pieds
    lz(-.07, .07, -.20, .20, -.10, .07, 'grf', .02, L=9); lisr([(0, 0, -.05), (0, .10, -.45), (0, .40, -1.0), (0, .42, -1.55), (0, .36, -1.75)], .036, 'grt', F_(9, 5), F_(5, 3)); tube([(-1.08, .36, -1.68), (1.08, .36, -1.68)], .032, 'grt', F_(8, 5), L=9)
    for x in (-1.08, -.36, .36, 1.08): lisr([(x, .36, -1.68), (x, .27, -2.18), (x, .12, -2.27), (x, -.34, -2.22)], .024, 'grt', F_(7, 4), F_(4, 2))
    for i in range(3): x0, x1 = -1.06+i*.72, -.38+i*.72; n = 2 if LOIN else 5; [lz(x0, x1, -.33+k*.48/n+.006, -.33+(k+1)*.48/n-.006, -2.235, -2.20, 'bleup', .008, L=9) for k in range(n)]; [lz(x0, x1, .245+k*.02, .275+k*.02, -2.10+k*.42/n+.005, -2.10+(k+1)*.42/n-.005, 'bleup', .008, L=9) for k in range(n)]
    for s in S2: lisr([(s*1.10, .34, -1.78), (s*1.12, .05, -1.82), (s*1.12, -.36, -1.90)], .022, 'grt', F_(7, 4), F_(4, 2)); lisr([(s*1.12, -.36, -1.90), (s*.98, -.42, -2.3), (s*.96, -.46, -2.72)], .018, 'grt', F_(6, 4), F_(4, 2))
    tube([(-1.12, -.38, -1.92), (1.12, -.38, -1.92)], .024, 'jtel', F_(8, 5), L=9); tube([(-.96, -.46, -2.72), (.96, -.46, -2.72)], .022, 'grt', F_(8, 5), L=9)
def chalet_():   # le chalet des caisses : neuf mètres, la pierre, les rondins, le balcon, le grand toit de bardeaux
    G.objet(N('p_chre')); a, b = 4.5, 3.0
    lz(-a, a, -b, b, -2.0, .9, 'pierre', .04, L=.9); logs(-a, a, -b, b, .9, 3.2, r=.10); lz(-a+.05, a-.05, -b+.05, b-.05, .9, 3.25, 'madf', 0, L=2); toitb(a+.95, b+1.3, 3.15, 2.5)
    for s in S2: G.add([(s*(a-.02), -b, 3.2), (s*(a-.02), b, 3.2), (s*(a-.02), 0, 5.0)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'madf', L=2, ang=20)
    lz(-a-.1, a+.1, -b-1.25, -b, .72, .90, 'melc', .02, L=.9); [lz(x-.08, x+.08, -b-1.2, -b-1.04, -2, 3.3, 'madr', .02, L=2) for x in (-a, -1.5, 1.5, a)]
    for x0, x1 in ((-a, -1.5), (1.5, a)):
        n = 5 if LOIN else 15
        for i in range(n): x = x0+(i+.5)*(x1-x0)/n; r = (x1-x0)/n*.45; s_ = [(0, 1), (.25, 1), (.36, .45), (.48, 1), (.62, 1), (.72, .5), (.82, 1)] if not LOIN else [(0, 1), (.82, 1)]; Q = [(x+r*q, .95+z) for z, q in s_]+[(x-r*q, .95+z) for z, q in s_[::-1]]; m = len(Q); G.add([(u, -b-1.14, v) for u, v in Q]+[(u, -b-1.11, v) for u, v in Q], [np.array([list(range(m))]), np.array([list(range(m, 2*m))[::-1]]), np.array([[j, j+m, (j+1) % m+m, (j+1) % m] for j in range(m)])], 'banb', L=9, ang=20)
        lz(x0, x1, -b-1.19, -b-1.05, 1.78, 1.87, 'melf', .015, L=9)
    [lz(-1.4, 1.4, -b-1.25-.32*(k+1), -b-1.2, -2, .72-.20*(k+1), 'sdal', .02, L=1.2) for k in range(7)]
    porte(0, .95, 2.05, -b-.11, .90); [fen(x, 1.75, .95, 1.0, -b-.11) for x in (-3.0, 3.0)]
    for s in S2:   # les deux guichets
        lz(s*1.45-.02, s*1.45+.02, -b-.13, -b-.1, 1.6, 1.62, 'melf', 0, L=9)
    lz(-1.45, 1.45, -b-1.36, -b-1.28, 3.02, 3.42, 'rouge_', .03, L=9); lettres('CAISSES', 0, -b-1.36, 3.12, .22, .02, 'blanc_', SB); lz(2.2, 3.0, .4, 1.2, 4.0, 6.2, 'pierre', .03, L=.9); lz(2.1, 3.1, .3, 1.3, 6.2, 6.32, 'margp', .02, L=1.1); [lz(2.6+u*.33-.06, 2.6+u*.33+.06, .8+v*.33-.06, .8+v*.33+.06, 6.32, 6.55, 'pierre', .01, L=.9) for u in S2 for v in S2]; lz(2.05, 3.15, .25, 1.35, 6.55, 6.63, 'ardp' if 'ardp' in sculpt.MAT else 'bardo', .02, L=9)
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; office(); panneaux(); scene_(); jeux_(); tapis(); remontees(); chalet_()
tout(False); tout(True)
VU = [n for n in G.objs if n.startswith(('verre', 'p_sieg', 'p_roue', 'p_pyl', 'p_micro', 'p_pied', 'p_gani', 'gare_fle'))]
finition('pre', sols={n: (0. if n.startswith(('p_', 'gare_tel', 'gare_pet', 'p_chre', 'gare_off')) and n not in VU else None) for n in G.objs}, vu=VU, r_l=.05, clair=.14)

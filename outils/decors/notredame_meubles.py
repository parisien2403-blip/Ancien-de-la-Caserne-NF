# Tout ce qui meuble Notre-Dame en 1990 : le grand orgue, l'autel de Jean Touret, la chaire, les stalles, la clôture du chœur, le maître-autel et le Vœu de Louis XIII, la Vierge du pilier, les chaises, les couronnes de lumière…
#   python notredame_meubles.py <dossier> [échantillons] [leger|compte]     à lancer après notredame_interieur.py
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *; import dedans, statues
from statues import modele, corps, tete, bras
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); T = 6.2
for n, c in dict(chene='#6b4326', chenef='#452a17', noyer='#7d5230', laiton='#c79a3c', dore='#d9ab48', bronze='#6d4a26', bronze2='#8a6233', etain='#b4b3ab', etainf='#8f8e87', marbre='#ece7dc', marbre2='#c9b9a0', gris='#8d8a86', velours='#7c1018', velours2='#4f0a10', galon='#d2a544', paille='#c9a55c', hetre='#a8713c', cire='#f6ecd2', bleu='#28478c', rouge='#a5281f', vert='#3b6b43', ocre='#c08a35', creme='#e8dcc0', chair='#dca985', brun='#5a3520', nuit='#141210', violet='#43204c', fleur='#fbf7ee', tige='#4c7434').items(): mat(n, c, **(dict(tex='taille', ech=1.6) if n in ('chene', 'chenef', 'noyer', 'marbre', 'marbre2', 'gris') else {}))
for i in range(4): mat(f'may{i}', '#ffffff', tex=f'may{i}', ech=1.)
axe = lambda u, y: G.at(u, y, 0, rz=-pi/2)   # un meuble du côté sud, tourné vers l'axe de la nef (x local : vers l'entrée)
def sans(f, **k):   # reprend un personnage avec une autre tête
    def g():
        o = statues.tete; statues.tete = lambda *a, **q: o(**k)
        try: f()
        finally: statues.tete = o
    return g
# ------------------------------------------------------------------ les personnages propres à l'intérieur
def crucifie():
    for s in (-1, 1):
        lisr([(s*.040, .01, .44), (s*.044, -.030, .28), (s*.032, -.018, .22), (s*.022, .0, .11), (s*.014, -.02, .03)], [.052, .043, .032, .032, .018], 'x', 12, 6); boule(s*.014, -.045, .015, .022, 'x', (.8, 1.6, .7), 9, 6)
        lisr([(s*.085, 0, .765), (s*.22, .012, .80), (s*.34, .016, .845), (s*.455, .02, .885)], [.040, .031, .025, .017], 'x', 10, 6); boule(s*.47, .015, .892, .021, 'x', (1.4, .7, 1), 8, 6)
        [lisr([(s*.02, -.082+.004*k, .68-.028*k), (s*.075, -.055, .655-.03*k), (s*.09, -.01, .665-.03*k)], .0065, 'x', 5, 4) for k in range(4)]
    lisr([(0, .006, .43), (0, -.002, .55), (0, -.014, .68), (0, .002, .775)], [.082, .068, .094, .062], 'x', 18, 6); boule(0, 0, .765, .052, 'x', (1.9, 1, .6), 14, 8)
    with G.at(.022, -.035, .0, ry=.18): tete(barbe=1, z=.86, y=-.03); [boule(.056*math.cos(a), -.03+.06*math.sin(a), .888+.006*math.sin(a*5), .012, 'x', nu=6, nv=4) for a in np.arange(0, 2*pi, .42)]
    [lisr([(-.082, -.02+.0*k, .50-.022*k), (0, -.088, .475-.028*k), (.084, -.03, .50-.02*k)], .017, 'x', 7, 5) for k in range(5)]; [lisr([(.078, -.03-.01*k, .47), (.105+.01*k, -.045, .36), (.09+.012*k, -.03, .25+.02*k)], [.018, .022, .008], 'x', 7, 5) for k in range(3)]; lisr([(-.07, .04, .48), (0, .07, .46), (.07, .04, .48)], .03, 'x', 8)
def mort():   # le Christ descendu de croix, étendu sur les genoux de sa mère
    P = lambda *q: [(x, y, z) for x, y, z in q]
    lisr(P((-.30, -.17, .47), (-.17, -.19, .43), (0, -.185, .40), (.14, -.18, .42)), [.055, .086, .070, .078], 'x', 16, 7)
    for s in (0, 1): lisr(P((.13, -.16-.05*s, .42), (.29, -.20-.04*s, .43), (.38, -.20-.03*s, .24), (.44, -.21-.02*s, .06)), [.058, .045, .036, .020], 'x', 11, 6); boule(.46, -.23-.02*s, .04, .026, 'x', (1.4, .9, .8))
    with G.at(-.36, -.15, .50, ry=-1.15): tete(barbe=1, z=0, y=0)
    lisr(P((-.24, -.23, .45), (-.27, -.28, .28), (-.24, -.30, .08)), [.036, .028, .018], 'x', 9); lisr(P((-.2, -.13, .48), (-.08, -.09, .50), (.02, -.10, .47)), [.036, .028, .02], 'x', 9); [lisr(P((.04+.03*k, -.10, .46), (.05+.03*k, -.25, .43), (.06+.035*k, -.26, .26+.03*k)), .02, 'x', 7) for k in range(4)]
def douleur(): sans(statues.assis(0), barbe=0, cheveux=0, voile=1)()
def prophete(k):   # les figures du bronze de Touret : longues, austères
    def f(): corps(ph=k*1.9, plis=7, manteau=0, larg=.95); tete(barbe=k % 2, voile=1-k % 2, cheveux=k % 2); bras(1, (.14, -.02, .60), (.04, -.11, .56+.05*(k % 3))); bras(-1, (.14, -.02, .60), (.05, -.11, .66-.05*(k % 3))); k % 2 and statues.livre(0, -.13, .62)
    return f
def roi_genoux(): sans(statues.genoux, barbe=0, cheveux=1)(); [lisr([(s*.12, .02, .64), (s*.17, .16, .42), (s*.20, .34, .10), (s*.22, .50, .02)], [.04, .06, .07, .03], 'x', 9) for s in (-1, 0, 1)]
modele('crucifie', crucifie, .0065, 5200, 700); modele('mort', mort, .0075, 3600, 520); modele('douleur', douleur, .009, 3600, 460); modele('roi_g', roi_genoux, .009, 2400, 340); modele('ange_p', statues.ange(0), .011, 520, 110); modele('fig_a', statues.apotre(3), .013, 330, 70); modele('fig_b', statues.apotre(2), .013, 330, 70); modele('fig_c', statues.genoux, .013, 300, 60); modele('fig_d', sans(statues.apotre(4), barbe=0, cheveux=0, voile=1), .013, 330, 70)
for k in range(4): modele(f'pro{k}', prophete(k), .010, 900, 160)
def peint(nom, x, y, z, h, robe, manteau, rz=0, cheveux='brun', nimbe=0):   # un personnage polychrome : robe, manteau, visage, cheveux
    V, F = statues.MOD[nom]; c = V[F].mean(1); th = c[:, 2]/V[:, 2].max(); tt = th > .845; ch = tt & (c[:, 1] < -.012) & (th < .965); mt = ~tt & (((c[:, 0]*1.7+c[:, 2]) > .52)); main = ~tt & (th > .55) & (th < .8) & (c[:, 1] < -.10)
    with G.at(x, y, z, rz=rz):
        for s, m in ((ch | main, 'chair'), (tt & ~ch, cheveux), (mt & ~main, manteau), (~tt & ~mt & ~main, robe)): s.any() and G.add(V*h, [F[s]], m, L=99, ang=62)
        if nimbe: G.add([(h*.105*math.cos(a), .03*h, h*(.91+.105*math.sin(a))) for a in np.arange(16)*pi/8], [np.arange(16)[None]], 'dore', L=9)
def cadre_(x0, x1, y, z0, z1, e, m, f=None):   # un panneau : cadre mouluré en relief, fond
    profil([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(0, 0), (0, e*.5), (e*.35, e*.6), (e*.7, e*.25), (e, .0)], m) if False else None
    for a, b, c, d in ((x0, x1, z0, z0+e), (x0, x1, z1-e, z1), (x0, x0+e, z0+e, z1-e), (x1-e, x1, z0+e, z1-e)): bx(a, b, y-e*.55, y+.01, c, d, m, e*.22)
    if f: bx(x0+e, x1-e, y-.006, y+.012, z0+e, z1-e, f, .003)
def rinceau(x0, x1, y, z, e, m, pas=.34):   # une frise de feuillage
    X = np.arange(x0+pas/2, x1, pas)
    for i, x in enumerate(X): s = 1 if i % 2 else -1; lisr([(x-pas/2, y, z-s*e*.4), (x-pas*.1, y-e*.25, z+s*e*.35), (x+pas*.2, y-e*.3, z+s*e*.1), (x+pas*.05, y-e*.2, z-s*e*.1)], [e*.13, e*.15, e*.12, e*.05], m, 5, 3); boule(x+pas*.05, y-e*.2, z-s*e*.02, e*.17, m, nu=6, nv=4)
def volute(x, y, z, r, m, s=1): lisr([(x+s*r*k*math.cos(a), y, z+r*k*math.sin(a)) for a, k in zip(np.linspace(-1.2, 7.2, 9), np.linspace(1.5, .12, 9))], np.linspace(r*.3, r*.1, 9).tolist(), m, 6, 2)
# ================================================================== le grand orgue : cinq tourelles, les plates-faces, les tuyaux d'étain, l'horloge et les anges (repère : devant = -y, posé sur la tribune)
G.objet('orgue')
def tuyau(x, y, z, h, r):   # le pied conique, la bouche et ses écussons, le corps
    lathe(x, y, z, [(r*.30, 0), (r*.98, r*4.2), (r, r*4.4), (r, h), (r*.86, h), (r*.86, h-.06)], 'etain', 12, L=3); zb = z+r*4.5; bx(x-r*.62, x+r*.62, y-r*1.02, y-r*.6, zb, zb+r*.62, 'nuit', .003)
    if not LEGER: nappe([[(x+r*1.03*math.sin(a)*(1-k*k*.9), y-r*1.03*math.cos(a*(1-k*k*.9))-.004, zb+r*.62+r*1.9*k) for a in np.linspace(-.65, .65, 5)] for k in (0, .4, .75, 1)], 'etainf', vers=(0, -1, 0)); tube([(x-r*.7, y-r*.95, zb+r*.58), (x+r*.7, y-r*.95, zb+r*.58)], r*.07, 'etainf', 4)
def tourelle(x, R, zb, h, n, haut, m='chene'):   # une tourelle ronde : cul-de-lampe, tuyaux en demi-cercle, entablement, couronnement
    y = 0; lathe(x, y, zb-1.25, [(.05, 0), (R*.35, .10), (R*.28, .22), (R*.62, .55), (R*.60, .66), (R*1.02, 1.02), (R*1.12, 1.06), (R*1.12, 1.25)], m, 22); [crochet(x+R*.62*math.cos(a), y+R*.62*math.sin(a), zb-.75, (math.cos(a), math.sin(a), 0), .26, 'chenef') for a in np.linspace(-pi, 0, 7)]; lathe(x, y, zb, [(R*1.12, 0), (R*1.15, .05), (R*1.15, .14), (R*1.02, .2)], 'noyer', 22)
    A = np.linspace(-pi*.98, -pi*.02, n); r = R*pi/n*.485
    for i, a in enumerate(A): tuyau(x+R*.88*math.cos(a), y+R*.88*math.sin(a), zb+.2, h-.55+.5*abs(i-(n-1)/2)/(n/2)*.6, r)
    lathe(x, y+.02, zb+h-.62, [(R*1.04, .62), (R*1.04, .55), (R*1.09, .5)], 'chenef', 22) if False else None
    for i in range(n): a = A[i]; lisr([(x+R*1.0*math.cos(a-.12), y+R*1.0*math.sin(a-.12), zb+h), (x+R*1.03*math.cos(a), y+R*1.03*math.sin(a), zb+h-.38), (x+R*1.0*math.cos(a+.12), y+R*1.0*math.sin(a+.12), zb+h-.1)], [.05, .07, .03], 'noyer', 5, 3)
    lathe(x, y, zb+h-.02, [(R*1.05, 0), (R*1.12, .06), (R*1.12, .24), (R*1.22, .30), (R*1.36, .46), (R*1.38, .56), (R*1.0, .60)], m, 24); [bx(x+R*1.2*math.cos(a)-.04, x+R*1.2*math.cos(a)+.04, y+R*1.2*math.sin(a)-.04, y+R*1.2*math.sin(a)+.04, zb+h+.24, zb+h+.36, 'noyer', .01) for a in np.linspace(-pi, 0, 15)] if not LEGER else 0
    if haut == 'ange': lathe(x, y, zb+h+.58, [(R*.8, 0), (R*.62, .22), (R*.42, .34)], 'chenef', 16); pose('ange', x, y, zb+h+.9, 1.65, 'noyer')
    if haut == 'dome': lathe(x, y, zb+h+.58, [(R*.95, 0), (R*.92, .28), (R*.72, .58), (R*.40, .80), (R*.22, .9), (R*.30, 1.02), (0, 1.4)], 'chenef', 20); [lisr([(x+R*.95*math.cos(a), y+R*.95*math.sin(a), zb+h+.6), (x+R*.74*math.cos(a), y+R*.74*math.sin(a), zb+h+1.15), (x+R*.2*math.cos(a), y+R*.2*math.sin(a), zb+h+1.48)], .045, 'noyer', 5, 4) for a in np.linspace(-pi, 0, 7)]
def plate(x0, x1, zb, h0, h1, n):   # une plate-face entre deux tourelles
    r = (x1-x0)/n*.47; [tuyau(x0+(i+.5)*(x1-x0)/n, .25, zb, h0+(h1-h0)*(i/(n-1)), r) for i in range(n)]
    hm = max(h0, h1)+.35; bx(x0-.05, x1+.05, .02, .55, zb+hm, zb+hm+.42, 'chene', .05); rinceau(x0, x1, .0, zb+hm+.2, .26, 'noyer', .36); [lisr([(x0+(x1-x0)*t, .1, zb+hm), (x0+(x1-x0)*(t+.08), .06, zb+h0+(h1-h0)*t+.08), (x0+(x1-x0)*(t+.16), .1, zb+hm-.05)], [.05, .06, .03], 'noyer', 5, 3) for t in np.arange(0, .9, .16)]
    s = 1 if h1 > h0 else -1; volute((x0+x1)/2, .2, zb+hm+.75, .30, 'noyer', s); lisr([(x0, .2, zb+hm+.45), ((x0+x1)/2, .2, zb+hm+.62), (x1, .2, zb+hm+.45)], .07, 'noyer', 6)
bx(-6.3, 6.3, .15, 3.4, 0, 2.5, 'chene', .05); bx(-6.4, 6.4, .02, 3.4, 2.4, 2.75, 'chene', .08); bx(-6.35, 6.35, .05, 3.4, 0, .28, 'chenef', .05)
for i in range(12): x = -6.2+i*12.4/12; cadre_(x+.09, x+12.4/12-.09, .15, .42, 2.25, .10, 'noyer', 'chenef'); LEGER or (volute(x+.52, .10, 1.62, .15, 'noyer'), volute(x+.52, .10, 1.05, .15, 'noyer', -1))
bx(-1.1, 1.1, -.35, .2, 0, 1.25, 'chenef', .04); bx(-.8, .8, -.75, -.3, .72, .80, 'noyer', .01); [bx(-.62, .62, -.72+.09*k, -.60+.09*k, .80+.07*k, .83+.07*k, 'creme', .004) for k in range(5)]; bx(-.75, .75, -1.35, -1.0, .52, .58, 'chene', .01); [bx(x-.04, x+.04, -1.32, -1.03, 0, .53, 'chene', .01) for x in (-.7, .7)]
bx(-6.1, 6.1, .6, 3.3, 2.7, 6.2, 'chenef', .05); [bx(s*5.2-1.05 if s > 0 else s*5.2-1.05, s*5.2+1.05, .55, 3.3, 2.7, 12.2, 'chenef', .06) for s in (-1, 1)]
[tourelle(s*5.1, 1.0, 3.9, 7.9, 9, 'dome') for s in (-1, 1)]; [tourelle(s*2.45, .72, 3.7, 3.6, 7, None) for s in (-1, 1)]; tourelle(0, .80, 3.5, 2.55, 7, None)
for s in (-1, 1): a, b = sorted((s*3.22, s*4.08)); plate(a, b, 2.8, 3.9 if s > 0 else 5.2, 5.2 if s > 0 else 3.9, 6); a, b = sorted((s*.86, s*1.70)); plate(a, b, 2.8, 2.7 if s > 0 else 3.1, 3.1 if s > 0 else 2.7, 6)
with G.at(0, -.2, 6.95): G.add([(.34*math.cos(a), -.06, .34*math.sin(a)) for a in np.arange(24)*pi/12], [np.arange(24)[None]], 'creme', L=9); cercle(.37, -.06, .055, 'dore', 32); [bx(.27*math.cos(a)-.012, .27*math.cos(a)+.012, -.075, -.055, .27*math.sin(a)-.03, .27*math.sin(a)+.03, 'nuit', .002) for a in np.arange(12)*pi/6]; tube([(0, -.08, 0), (.05, -.08, .24)], .012, 'nuit', 5); tube([(0, -.08, 0), (-.16, -.08, .04)], .014, 'nuit', 5); [volute(s*.55, 0, -.12, .22, 'noyer', s) for s in (-1, 1)]
[pose('ange', s*2.45, .0, 7.95, 1.25, 'noyer', rz=-s*.3) for s in (-1, 1)]
# ================================================================== l'autel de bronze de Jean Touret (1989), sur ses trois marches : les évangélistes et les prophètes
G.objet('autel')
for i, (a, b) in enumerate(((3.5, 3.0), (2.8, 2.4), (2.1, 1.8))): bx(-a, a, -b, b, .25*i, .25*(i+1), 'marbre', .03, L=.7)
bx(-1.45, 1.45, -.55, .55, .75, .83, 'bronze', .02); bx(-1.38, 1.38, -.47, .47, .83, 1.62, 'bronze', .02); bx(-1.66, 1.66, -.72, .72, 1.62, 1.74, 'bronze2', .02)
for s, n in ((1, 0), (-1, pi)):
    for i in range(8): x = -1.19+i*.34; pose(f'pro{i % 4}', *( (x, -.50, .84) if s > 0 else (-x, .50, .84)), .80, 'bronze2', rz=0 if s > 0 else pi)
for s in (-1, 1): [pose(f'pro{k+1}', s*1.42, y, .84, .80, 'bronze2', rz=s*pi/2) for k, y in enumerate((-.26, .04, .34))]
bx(-1.72, 1.72, -.60, .60, 1.742, 1.756, 'fleur', .003); [bx(s*1.725-.006, s*1.725+.006, -.60, .60, 1.25, 1.755, 'fleur', .002) for s in (-1, 1)]; [bx(s*1.728-.007, s*1.728+.007, -.60, .60, 1.27, 1.30, 'dore', .002) for s in (-1, 1)]
for s in (-1, 1): lathe(s*1.35, .25, 1.756, [(.10, 0), (.10, .02), (.03, .05), (.045, .12), (.025, .18), (.025, .30), (.07, .34), (.07, .36)], 'laiton', 14); lathe(s*1.35, .25, 2.11, [(.028, 0), (.028, .26), (.006, .27)], 'cire', 9)
bx(-.20, .20, -.12, .16, 1.756, 1.80, 'velours', .01); bx(-.17, .17, -.10, .13, 1.80, 1.85, 'fleur', .008)
# ================================================================== la chaire de chêne (Viollet-le-Duc) : la colonne, la cuve à huit pans, ses saints, l'escalier, l'abat-voix et sa flèche
G.objet('chaire'); lathe(0, 0, 0, [(.80, 0), (.80, .16), (.70, .22), (.70, .34), (.45, .42), (.38, .60)], 'chenef', 8); [col(.34*math.cos(a), .34*math.sin(a), .42, 1.72, .055, 'noyer', 8) for a in np.arange(8)*pi/4]; lathe(0, 0, .5, [(.24, 0), (.24, 1.2)], 'chene', 12); lathe(0, 0, 1.62, [(.42, 0), (.50, .10), (.48, .16), (.66, .34), (.84, .50), (.92, .54), (.92, .64)], 'chene', 8); [crochet(.62*math.cos(a), .62*math.sin(a), 1.88, (math.cos(a), math.sin(a), 0), .22, 'noyer') for a in np.arange(16)*pi/8]
ap = .80*math.cos(pi/8); w8 = .80*math.sin(pi/8)
for k in range(8):
    a = k*pi/4; am = a+pi/8
    with G.at(ap*math.cos(am), ap*math.sin(am), 0, rz=am+pi/2):
        if k == 3: continue   # (l'entrée, du côté de l'escalier)
        bx(-w8, w8, -.0, .06, 2.24, 3.22, 'chene', .01); o = Og(0, 2.86, .20, .08); tore(o, 0, -.02, .022, 'noyer', 8, 2.36, 5); plein(o, -.004, 'chenef', 2.36); pose(('apotre0', 'apotre1', 'christ', 'apotre2', 'apotre3')[k % 5], 0, -.05, 2.36, .60, 'noyer'); [boule(s*.23, -.01, 3.05, .035, 'noyer', nu=7, nv=5) for s in (-1, 1)]
    col(.86*math.cos(a), .86*math.sin(a), 2.24, 3.2, .035, 'noyer', 7); LEGER or lathe(.86*math.cos(a), .86*math.sin(a), 1.98, [(0, 0), (.04, .06), (.03, .1), (.05, .26)], 'noyer', 7)
for k in range(8):
    if k != 3: a, b = k*pi/4, (k+1)*pi/4; tube([(.86*math.cos(a), .86*math.sin(a), 3.25), (.86*math.cos(b), .86*math.sin(b), 3.25)], .055, 'chenef', 7); tube([(.87*math.cos(a), .87*math.sin(a), 2.27), (.87*math.cos(b), .87*math.sin(b), 2.27)], .045, 'chenef', 6)
bx(-.45, .45, .74, .86, 2.3, 5.1, 'chene', .02); o = Og(0, 4.2, .32, .15); tore(o, 0, .73, .03, 'noyer', 8, 3.4, 5); plein(o, .735, 'chenef', 3.4); bx(-.022, .022, .69, .73, 3.55, 4.35, 'dore', .005); bx(-.17, .17, .69, .73, 4.02, 4.07, 'dore', .005); [volute(s*.56, .8, 4.6, .16, 'noyer', s) for s in (-1, 1)]
lathe(0, 0, 4.95, [(1.02, 0), (1.16, .05), (1.16, .22), (1.24, .30), (1.24, .36), (.95, .42), (.62, .60), (.50, .95), (.30, 1.05), (.26, 1.5), (.14, 1.65), (0, 2.7)], 'chene', 8); lathe(0, 0, 4.93, [(.0, .02), (1.0, .0)], 'noyer', 8)
for k in range(8):
    a = k*pi/4; X, Y = 1.08*math.cos(a), 1.08*math.sin(a); lathe(X, Y, 5.2, [(.07, 0), (.07, .35), (.10, .38), (0, .85)], 'noyer', 6); am = a+pi/8
    with G.at(1.10*math.cos(am), 1.10*math.sin(am), 0, rz=am+pi/2): o = Og(0, 5.32, .30, .1); tore(o, 0, 0, .03, 'noyer', 6, None, 5); boule(0, -.01, 5.42, .07, 'noyer', (1, .5, 1), 8, 5); [boule(q, .0, 4.93, .035, 'noyer', nu=6, nv=4) for q in (-.28, 0, .28)]
    tube([(X*.8, Y*.8, 5.45), (X*.45, Y*.45, 5.95)], .03, 'noyer', 5); LEGER or [crochet(X*q, Y*q, z, (math.cos(a), math.sin(a), 0), .10, 'noyer') for q, z in ((.45, 6.0), (.24, 6.5), (.14, 6.9))]
pose('ange2', 0, 0, 7.55, .85, 'noyer')
for k in range(11): x = -.95-k*.26; z = 2.22-k*.2; bx(x-.17, x+.15, -.66, .16, z-.07, z, 'noyer' if k % 2 else 'chene', .01); bx(x+.09, x+.13, -.62, .12, z-.2, z-.06, 'chenef', .005); [lathe(x, y, z, [(.028, 0), (.018, .1), (.032, .3), (.018, .5), (.026, .86)], 'noyer', 7) for y in (-.62, .12)]
for y in (-.62, .12): tube([(-.85, y, 3.14), (-3.62, y, 1.10)], .042, 'chenef', 8); tube([(-.85, y, 2.10), (-3.62, y, .02)], .07, 'chenef', 6); lathe(-3.70, y, 0, [(.09, 0), (.09, 1.1), (.12, 1.14), (.12, 1.2), (.05, 1.25), (.09, 1.36), (0, 1.48)], 'chene', 8)
# ================================================================== les stalles (8,13 m, posées trois fois de chaque côté) : miséricordes, jouées, hauts dossiers sculptés, dais
G.objet('stalles'); LS = 24.4/3; NS = 11; wS = LS/NS
with axe(5.6, LS):
    bx(0, LS, -.80, .80, 0, .16, 'chenef', .02); bx(0, LS, .68, .82, .1, 4.5, 'chene', .02); bx(0, LS, -.80, -.70, .1, 1.02, 'chene', .02); bx(0, LS, -.86, -.52, 1.0, 1.06, 'noyer', .02)
    for i in range(NS):
        x = i*wS; cadre_(x+.05, x+wS-.05, -.80, .2, .95, .07, 'noyer', 'chenef'); bx(x+.05, x+wS-.05, .20, .66, .56, .61, 'noyer', .02); lathe(x+wS/2, .28, .36, [(.0, 0), (.09, .05), (.16, .16), (.18, .20)], 'noyer', 9); boule(x+wS/2, .17, .47, .06, 'chenef', nu=7, nv=5)
        bx(x-.035, x+.035, .16, .68, .1, 1.12, 'chene', .015); lisr([(x, .68, 1.18), (x, .36, 1.14), (x, .14, 1.17), (x, .08, 1.10)], [.045, .05, .06, .03], 'noyer', 7, 4); boule(x, .14, .80, .06, 'noyer', (.8, .8, 1.3), 8, 5)
        cadre_(x+.06, x+wS-.06, .68, 1.32, 3.75, .08, 'noyer', 'chenef'); tore(Og(x+wS/2, 3.1, .24, .07), 0, .655, .024, 'noyer', 8, 1.75, 5); pose(('fig_a', 'fig_d', 'fig_b', 'ange_p')[i % 4], x+wS/2, .62, 1.85, 1.15, 'noyer'); console(x+wS/2, .66, 1.85, .16, 'chenef'); rinceau(x+.14, x+wS-.14, .655, 1.56, .14, 'noyer', .22); lathe(x, .62, 1.2, [(.05, 0), (.035, .06), (.035, 2.5), (.06, 2.58), (.06, 2.66)], 'noyer', 7)
        boule(x+wS/2, .30, 4.12, .10, 'noyer', (1.6, .6, 1), 9, 6); [volute(x+wS/2+s*.20, .34, 4.16, .07, 'noyer', s) for s in (-1, 1)] if not LEGER else 0; lathe(x, .36, 4.5, [(.05, 0), (.07, .1), (.03, .16), (.06, .28), (0, .42)], 'noyer', 7)
    nappe([[(x, y, z) for x in np.linspace(0, LS, 12)] for y, z in ((.70, 3.8), (.62, 3.98), (.45, 4.0), (.38, 4.06), (.38, 4.26), (.28, 4.32), (.22, 4.44), (.22, 4.52), (.80, 4.52))], 'chene')
G.objet('jouee')   # la joue sculptée qui ferme la rangée
with axe(5.6, 0): bx(-.05, .05, -.88, .84, 0, 1.2, 'chene', .02); bx(-.05, .05, .1, .84, 1.2, 4.55, 'chene', .02); lisr([(0, .1, 4.4), (0, .0, 3.2), (0, -.12, 2.2), (0, -.55, 1.55), (0, -.84, 1.22)], [.06, .08, .09, .08, .07], 'noyer', 8); [volute(0, 0, 0, .1, 'noyer') for _ in ()]; pose('ange_p', 0, -.62, 1.28, 1.0, 'noyer', rz=0); [pose('fig_a', s*.08, .45, 1.7, 1.3, 'noyer', rz=s*pi/2) for s in (-1, 1)]
# ================================================================== la clôture du chœur (XIVe siècle) : la vie du Christ en pierre peinte, face au déambulatoire (trois travées différentes)
for v in range(3):
    G.objet(f'cloture{v}'); R = np.random.default_rng(40+v)
    with G.at(6.75, 0, 0, rz=pi/2):
        bx(.0, T, -.18, .30, 0, .30, 'taille', .04, L=1.); bx(0, T, .05, .30, .3, 5.1, 'nef2' if 'nef2' in MAT else 'mur2', .02, L=1.); cordon_ = lambda z, e, m='taille': nappe([[(x, .05-s, z+h) for x in np.linspace(0, T, 9)] for s, h in ((0, -.12), (e*.5, -.08), (e, .0), (e, .10), (0, .16))], m, vers=(0, -1, 0)); cordon_(2.12, .34); cordon_(4.55, .30)
        n = 8; w = T/n
        for i in range(n): o = Og((i+.5)*w, 1.55, w/2-.07, .12); tore(o, 0, .02, .045, 'taille', 8, None, 5); plein(o, .045, 'abri', .32); col((i+.5)*w-w/2+.02, .0, .3, 1.58, .05, 'taille', 8); LEGER or (cercle(.10, .0, .022, 'taille', 14, 5, (i+.5)*w, 1.62), [boule((i+.5)*w+s*.27, .0, 1.93, .05, 'sculpte', nu=7, nv=5) for s in (-1, 1)])
        nappe([[(x, .03, z) for x in np.linspace(0, T, 13)] for z in np.linspace(2.26, 4.45, 6)], 'bleu', vers=(0, -1, 0)); LEGER or [boule(x+.12*(j % 2), .03, 2.5+.28*j, .028, 'dore', (1, .4, 1), 6, 4) for x in np.arange(.15, T, .30) for j in range(7)]
        C = ['rouge', 'vert', 'ocre', 'creme', 'bleu', 'violet']; x = .30
        for sc_ in range(3):   # trois scènes par travée, un arbre ou une tour entre deux
            c0 = sc_*T/3+T/6; peint('christ' if (sc_+v) % 3 else 'vierge', c0, -.16, 2.28, 1.62, 'rouge' if (sc_+v) % 3 else 'creme', 'bleu', nimbe=1)
            for j, dx in enumerate((-.78, -.42, .42, .78)): q = R.integers(4); kn = q == 2 and abs(dx) < .5; peint(('fig_a', 'fig_b', 'fig_c', 'fig_d')[q], c0+dx, -.14 if abs(dx) < .5 else -.06, 2.28, (1.42 if not kn else 1.35)*(.94+.1*R.random()), C[R.integers(6)], C[R.integers(6)], rz=-np.sign(dx)*(.5 if not kn else 1.1), cheveux=('brun', 'ocre', 'creme')[R.integers(3)], nimbe=int(R.random() < .5))
            if sc_: X = sc_*T/3; lisr([(X, -.04, 2.28), (X+.04, -.06, 2.9), (X-.03, -.05, 3.4)], [.06, .045, .03], 'brun', 7); [boule(X+dx, -.08, z, r, 'vert', (1, .7, .9), 9, 6) for dx, z, r in ((0, 3.75, .24), (-.17, 3.5, .17), (.17, 3.52, .18), (.02, 4.02, .16))]
        nb = 9; wb = T/nb
        for i in range(nb): o = Og((i+.5)*wb, 4.12, wb/2-.03, .10); tore(o, 0, -.20, .035, 'dore', 6, None, 5); crochet((i+.5)*wb, -.2, 4.44, (0, -1, 0), .12, 'sculpte'); lathe(i*wb+.001, -.20, 3.98, [(0, 0), (.05, .06), (.03, .12), (.05, .5), (0, .8)], 'taille', 6)
        nappe([[(x, y, 4.42) for x in (0, T)] for y in (-.25, .05)], 'bleu', vers=(0, 0, -1)); [crochet(x, -.02, 4.72, (0, -1, 0), .20, 'sculpte') for x in np.arange(.2, T, .41)]
        [col(q, -.10, .3, 4.5, .10, 'taille', 8) for q in (.0, T)]
        mur(0, T, 0, 4.7, .31, 'mur2', (0, 1, 0))
# ================================================================== le maître-autel, la croix d'or, le Vœu de Louis XIII : la Pietà de Nicolas Coustou, les deux rois à genoux, les anges de bronze
G.objet('voeu')
bx(-3., 3., -1.6, 1.4, 0, .16, 'marbre', .02, L=.7); bx(-2.7, 2.7, -1.2, 1.4, .16, .32, 'marbre', .02, L=.7); bx(-1.7, 1.7, -.6, .55, .32, 1.32, 'marbre', .03); bx(-1.85, 1.85, -.72, .62, 1.32, 1.46, 'marbre2', .03); cadre_(-1.5, -.62, -.60, .5, 1.22, .07, 'dore', 'gris'); cadre_(.62, 1.5, -.60, .5, 1.22, .07, 'dore', 'gris'); pose('p_priant', 0, -.64, .42, .7, 'dore'); cercle(.36, -.62, .03, 'dore', 28, 6, 0, .87); [lisr([(.38*math.cos(a), -.61, .87+.38*math.sin(a)), (.46*math.cos(a), -.61, .87+.40*math.sin(a))], [.02, .006], 'dore', 5) for a in np.arange(16)*pi/8]
bx(-1.6, 1.6, .20, .55, 1.46, 1.72, 'marbre', .02); rinceau(-1.5, 1.5, .19, 1.59, .16, 'dore', .3)
for x in (-1.35, -.9, -.48, .48, .9, 1.35): lathe(x, .36, 1.72, [(.12, 0), (.12, .03), (.05, .08), (.06, .16), (.03, .22), (.045, .42), (.028, .5), (.03, .74), (.09, .80), (.09, .83)], 'dore', 12); lathe(x, .36, 2.54, [(.026, 0), (.026, .55), (.005, .57)], 'cire', 8)
bx(-1.9, 1.9, 1.95, 3.6, 0, 1.25, 'marbre', .04, L=.8); bx(-2.05, 2.05, 1.8, 3.7, 1.25, 1.42, 'marbre2', .04); cadre_(-1.7, 1.7, 1.95, .22, 1.1, .08, 'dore', 'gris'); rinceau(-1.5, 1.5, 1.90, .66, .4, 'dore', .5)
pose('douleur', 0, 2.95, 1.42, 2.3, 'marbre'); pose('mort', 0, 2.95, 1.42, 2.3, 'marbre'); lisr([(-1.1, 2.6, 1.46), (0, 2.35, 1.5), (1.15, 2.6, 1.46)], .10, 'marbre', 7); [pose('ange_p', s*1.05, 2.75, 1.42, 1.15, 'marbre', rz=-s*.7) for s in (-1, 1)]
[bx(q-.07, q+.07, 3.5, 3.62, 1.4, 6.6, 'dore', .02) for q in (0,)]; bx(-.95, .95, 3.5, 3.62, 5.35, 5.5, 'dore', .02); [lathe(x, 3.56, z, [(0, -.12), (.12, 0), (0, .12)], 'dore', 8) for x, z in ((-1, 5.42), (1, 5.42), (0, 6.7))]
for k in range(28): a = k*2*pi/28; r = 1.25 if k % 2 else .9; tube([(.22*math.cos(a), 3.56, 5.42+.22*math.sin(a)), (r*math.cos(a), 3.56, 5.42+r*math.sin(a))], [.03, .004], 'dore', 4)
G.objet('roi'); bx(-.62, .62, -.75, .95, 0, 1.1, 'marbre', .03); bx(-.72, .72, -.85, 1.05, 1.1, 1.25, 'marbre2', .03); cadre_(-.5, .5, -.75, .2, .95, .06, 'dore', 'gris'); pose('roi_g', 0, .05, 1.25, 1.85, 'marbre'); bx(-.32, .32, -.72, -.42, 1.25, 1.42, 'velours', .05); lathe(0, -.57, 1.42, [(.13, 0), (.14, .02), (.13, .06), (.15, .10)], 'dore', 12); [boule(.145*math.cos(a), -.57+.145*math.sin(a), 1.55, .03, 'dore', nu=6, nv=4) for a in np.arange(8)*pi/4]
G.objet('ange_b'); lathe(0, 0, 0, [(.42, 0), (.42, .12), (.34, .2), (.34, .95), (.40, 1.0), (.40, 1.12)], 'gris', 8); pose('ange2', 0, 0, 1.12, 1.75, 'bronze2')
# ================================================================== la Vierge du pilier et ses fleurs ; les fonts ; le crucifix ; les cierges
G.objet('vierge'); lathe(0, 0, 0, [(.50, 0), (.50, .12), (.42, .18), (.34, .26), (.30, .36), (.30, 1.62), (.34, 1.66), (.31, 1.72), (.40, 1.98), (.46, 2.04), (.46, 2.2)], 'taille', 16); [crochet(.34*math.cos(a), .34*math.sin(a), 1.72, (math.cos(a), math.sin(a), 0), .2, 'sculpte') for a in np.arange(8)*pi/4]; pose('vierge', 0, 0, 2.2, 1.95, 'marbre'); lathe(0, 0, 4.06, [(.115, 0), (.125, .05), (.118, .08)], 'dore', 14); [lathe(.12*math.cos(a), .12*math.sin(a), 4.13, [(.018, 0), (.028, .04), (0, .11)], 'dore', 6) for a in np.arange(8)*pi/4]
for s in (-1, 1):
    X, Y = s*.75, -.35; lathe(X, Y, 0, [(.16, 0), (.20, .2), (.15, .38), (.18, .44)], 'laiton', 12)
    for i in range(14 if not LEGER else 6): a, r, h = i*2.4, .06+.022*i, .95-.018*i+.1*math.sin(i*5); p = (X+r*math.cos(a), Y+r*math.sin(a), h); lisr([(X, Y, .4), (X+r*.5*math.cos(a), Y+r*.5*math.sin(a), h*.7), p], .008, 'tige', 4, 3); [feuille(p, (math.cos(b)*.7, math.sin(b)*.7, .75), .13, .05, 'fleur') for b in a+np.arange(5)*2*pi/5]; feuille((X+r*.4*math.cos(a), Y+r*.4*math.sin(a), h*.6), (math.cos(a), math.sin(a), .6), .22, .05, 'tige')
G.objet('fonts'); bx(-1.5, 1.5, -1.5, 1.5, 0, .14, 'marbre2', .03, L=.7); lathe(0, 0, .14, [(1.15, 0), (1.15, .14), (.62, .16), (.62, .26), (.40, .34), (.30, .46)], 'marbre', 8); lathe(0, 0, .44, [(.26, 0), (.26, .5), (.34, .58), (.72, .82), (.80, .92), (.80, 1.02), (.70, 1.04), (.66, .94), (0, .9)], 'bronze', 24)
[(col(.44*math.cos(a), .44*math.sin(a), .42, 1.10, .05, 'bronze2', 8), pose(('pro0', 'apotre0', 'pro1', 'apotre2')[k % 4], .50*math.cos(a+pi/8), .50*math.sin(a+pi/8), .40, .68, 'bronze2', rz=a+pi/8+pi/2), boule(.80*math.cos(a), .80*math.sin(a), 1.38, .06, 'bronze2', nu=8, nv=5), crochet(.62*math.cos(a), .62*math.sin(a), 1.20, (math.cos(a), math.sin(a), 0), .16, 'bronze2')) for k, a in enumerate(np.arange(8)*pi/4)]
lathe(0, 0, 1.36, [(.66, 0), (.60, .10), (.42, .34), (.20, .44), (.16, .52), (.20, .56), (0, .60)], 'bronze', 16); [lisr([(.66*math.cos(a), .66*math.sin(a), 1.38), (.44*math.cos(a), .44*math.sin(a), 1.72), (.18*math.cos(a), .18*math.sin(a), 1.84)], .025, 'dore', 5) for a in np.arange(8)*pi/4]; boule(0, 0, 2.06, .11, 'dore', (1.3, .8, .8)); pose('ange2', 0, 0, 1.94, .62, 'dore')
G.objet('croix'); H = 7.2; bx(-.75, .75, -.55, .55, 0, .35, 'taille', .05); bx(-.55, .55, -.40, .40, .35, .75, 'taille', .05); bx(-.17, .17, -.07, .13, .7, H, 'chenef', .03); bx(-1.75, 1.75, -.07, .13, 5.35, 5.68, 'chenef', .03); [boule(q*1.75, .03, 5.515, .20, 'dore', (.8, .5, 1)) for q in (-1, 1)]; boule(0, .03, H, .20, 'dore', (1, .5, .9)); bx(-.36, .36, -.13, -.07, 6.45, 6.75, 'creme', .01); [bx(x-.018, x+.018, -.14, -.12, 6.5, 6.7, 'nuit', .003) for x in (-.24, -.08, .08, .22)]
V, F = statues.MOD['crucifie']; c = V[F].mean(1); per = (abs(c[:, 0]-.01) < .135) & (c[:, 2] > .235) & (c[:, 2] < .53) & ((c[:, 2] > .37) | (c[:, 0] > .078)); hv = (c[:, 2] > .80) & (abs(c[:, 0]) < .12); che = hv & ((c[:, 1] > -.045) | (c[:, 2] < .845) | (c[:, 2] > .925))
with G.at(0, -.22, 2.05): [G.add(V*3.85, [F[s]], m, L=99, ang=62) for s, m in ((per, 'creme'), (che & ~per, 'brun'), (~per & ~che, 'chair'))]
G.objet('chandelier'); lathe(0, 0, 0, [(.26, 0), (.26, .05), (.20, .08), (.07, .16), (.09, .24), (.04, .30), (.035, .62), (.08, .68), (.035, .74), (.03, 1.18), (.07, 1.24), (.05, 1.30), (.13, 1.38), (.14, 1.41)], 'laiton', 16); [lisr([(.19*math.cos(a), .19*math.sin(a), .09), (.29*math.cos(a), .29*math.sin(a), .07), (.27*math.cos(a), .27*math.sin(a), .0)], [.03, .035, .03], 'laiton', 6) for a in np.arange(3)*2*pi/3]; lathe(0, 0, 1.41, [(.036, 0), (.036, .66), (.028, .68), (.008, .67)], 'cire', 10); LEGER or [lisr([(.036*math.cos(a), .036*math.sin(a), 2.07), (.040*math.cos(a), .040*math.sin(a), 1.95-.05*k)], [.007, .010], 'cire', 5) for k, a in enumerate((.3, 2., 4.4))]
G.objet('brulot')   # le porte-cierges des fidèles : trois gradins de petites flammes
[bx(s*.62-.025, s*.62+.025, -.3, .3, 0, .06, 'fer', .01) for s in (-1, 1)]; [tube([(s*.62, 0, .03), (s*.62, 0, .85)], .022, 'fer', 6) for s in (-1, 1)]; tube([(-.62, 0, .3), (.62, 0, .3)], .015, 'fer', 6)
for k in range(3): y, z = -.24+.22*k, .82+.13*k; bx(-.70, .70, y-.09, y+.09, z, z+.025, 'laiton', .006); [(lathe(x, y, z+.025, [(.022, 0), (.022, .10+.06*((i*7+k*3) % 4)/3), (.004, .11+.06*((i*7+k*3) % 4)/3)], 'cire', 7), boule(x, y, z+.16+.06*((i*7+k*3) % 4)/3, .016, 'flamme' if 'flamme' in MAT else 'dore', (1, 1, 2.2), 6, 5)) for i, x in enumerate(np.linspace(-.62, .62, 12 if not LEGER else 7))]
G.objet('benitier'); lathe(0, 0, 0, [(.34, 0), (.34, .08), (.22, .16), (.14, .26), (.13, .66), (.18, .72), (.40, .86), (.44, .96), (.44, 1.02), (.38, 1.02), (.34, .94), (0, .92)], 'marbre', 20); [crochet(.26*math.cos(a), .26*math.sin(a), .74, (math.cos(a), math.sin(a), 0), .13, 'marbre') for a in np.arange(8)*pi/4]
# ================================================================== la chaise de paille ; la couronne de lumière ; le tapis
G.objet('chaise')   # le dossier vers l'entrée (-y), on regarde l'autel
for sx in (-1, 1): tube([(sx*.19, .19, 0), (sx*.19, .18, .45)], .016, 'hetre', 6, L=9); lisr([(sx*.19, -.20, 0), (sx*.18, -.18, .45), (sx*.18, -.24, .92)], [.016, .017, .013], 'hetre', 6, 2); [tube([(sx*.19, -.19, z), (sx*.19, .19, z)], .009, 'hetre', 5, L=9) for z in ((.16, .29) if not LEGER else (.2,))]
[tube([(-.19, y, z), (.19, y, z)], .010, 'hetre', 5, L=9) for y, z in ((.19, .22), (-.19, .22))]; bx(-.215, .215, -.20, .215, .435, .475, 'paille', .018)
if not LEGER: [tube([(-.20+.0*k, -.18+.045*k, .478), (0, -.18+.045*k+(.02 if k < 4 else -.02), .474), (.20, -.18+.045*k, .478)], .010, 'paille', 4) for k in range(9)]
for z in ((.60, .74, .885) if not LEGER else (.66, .885)): f = (z-.45)/.47; lisr([(-.18, -.18-.06*f, z), (0, -.205-.06*f, z+.012), (.18, -.18-.06*f, z)], .020 if z > .85 else .013, 'hetre', 6, 2)
bx(-.18, .18, -.30, -.23, .90, .915, 'hetre', .005)
G.objet('lustre')   # suspendue sous l'arcade : la clef est à 10,5 m, la couronne à 5,8 m
[tube([(0, 0, z), (0, 0, z-.2)], .012 if k % 2 else .02, 'laiton', 5, L=9) for k, z in enumerate(np.arange(10.5, 7.3, -.21 if not LEGER else -.8))]; tube([(0, 0, 10.5), (0, 0, 7.2)], .008, 'fer', 5, L=9); boule(0, 0, 7.18, .11, 'dore'); lathe(0, 0, 7.0, [(0, 0), (.10, .06), (.05, .14)], 'dore', 10)
for R, z in ((.78, 5.82), (.42, 6.35)): nappe([[(r*math.cos(a), r*math.sin(a), z+h) for a in np.linspace(0, 2*pi, 33 if not LEGER else 17)] for r, h in ((R-.02, .0), (R+.03, .0), (R+.03, .04), (R, .05), (R, .15), (R+.03, .16), (R+.03, .20), (R-.02, .20), (R-.02, .0))], 'laiton')
for k in range(12):
    a = k*pi/6; X, Y = .84*math.cos(a), .84*math.sin(a); lisr([(.78*math.cos(a), .78*math.sin(a), 5.86), (X*1.08, Y*1.08, 5.84), (X*1.10, Y*1.10, 5.98)], .014, 'laiton', 5, 3); lathe(X*1.10, Y*1.10, 5.98, [(.05, 0), (.05, .015), (.018, .02), (.018, .20), (.004, .21)], 'cire', 7); boule(X*1.10, Y*1.10, 6.225, .022, 'fleur', (1, 1, 1.9), 6, 5); LEGER or lathe(.78*math.cos(a+.26), .78*math.sin(a+.26), 5.70, [(0, 0), (.03, .05), (.012, .12)], 'dore', 6)
    if k % 2 == 0: b = a+.26; tube([(.78*math.cos(b), .78*math.sin(b), 6.0), (.42*math.cos(b), .42*math.sin(b), 6.40)], .008, 'laiton', 4, L=9); tube([(.42*math.cos(b), .42*math.sin(b), 6.5), (.03*math.cos(b), .03*math.sin(b), 7.1)], .008, 'laiton', 4, L=9); lathe(.50*math.cos(a), .50*math.sin(a), 6.45, [(.045, 0), (.045, .015), (.018, .02), (.018, .18), (.004, .19)], 'cire', 7); boule(.50*math.cos(a), .50*math.sin(a), 6.675, .022, 'fleur', (1, 1, 1.9), 6, 5)
G.objet('tapis'); LT = 30.9   # de y = 17,75 à y = 48,65
Yt = np.linspace(0, LT, 63 if not LEGER else 16)
for a, b, z, m in ((-1.1, -1.02, .034, 'galon'), (-1.02, -.94, .035, 'velours2'), (-.94, .94, .035, 'velours'), (.94, 1.02, .035, 'velours2'), (1.02, 1.1, .034, 'galon')): nappe([[(x, y, z) for x in (a, b)] for y in Yt], m, vers=(0, 0, 1), L=9)
for y in np.arange(.5, LT, 1.03):   # semis de losanges et de fleurs de lis d'or
    for e in ((0, .24), (.0, .15)): k = e[1]; [G.add([(p[0]*k, y+p[1]*k*1.25, .038), (q[0]*k, y+q[1]*k*1.25, .038), (q[0]*(k-.025), y+q[1]*(k-.025)*1.25, .038), (p[0]*(k-.025), y+p[1]*(k-.025)*1.25, .038)], [np.array([[0, 1, 2, 3]])], 'galon', L=9) for p, q in (((1, 0), (0, 1)), ((0, 1), (-1, 0)), ((-1, 0), (0, -1)), ((0, -1), (1, 0)))]
    if not LEGER: [G.add([(s+.055*math.cos(a)*r, y+.5+.055*math.sin(a)*r*1.4, .038) for a, r in zip(np.arange(8)*pi/4, (1, .35)*4)], [np.arange(8)[None]], 'galon', L=9) for s in (-.62, 0, .62)]
[tube([(x, y, .03), (x, y+s*.09, .012)], .010, 'galon', 4, L=9) for y, s in ((0, -1), (LT, 1)) for x in np.arange(-1.08, 1.1, .045 if not LEGER else .12)]
# ================================================================== les chapelles : un autel et son retable, un confessionnal ; les grands tableaux
G.objet('autelch')
with axe(16.3, 0):
    bx(-1.6, 1.6, -1.35, .0, 0, .15, 'marbre2', .02, L=.7); bx(-1.1, 1.1, -.85, -.1, .15, 1.05, 'marbre', .03); bx(-1.25, 1.25, -.95, -.05, 1.05, 1.16, 'marbre2', .025); cadre_(-.9, .9, -.85, .28, .95, .07, 'dore', 'gris'); bx(-.03, .03, -.89, -.85, .38, .86, 'dore', .005); bx(-.18, .18, -.89, -.85, .64, .70, 'dore', .005); bx(-1.27, 1.27, -.965, -.94, .86, 1.17, 'fleur', .004)
    bx(-1.1, 1.1, -.30, -.02, 1.16, 1.36, 'marbre', .02); o = Og(0, 2.72, .46, .18); bande(o, [(.16, 0), (.12, -.14), (.04, -.16), (0, -.06), (0, .0)], 'taille', 10, 1.36); plein(o, -.02, 'abri', 1.36); pose('mere', 0, -.18, 1.40, 1.35, 'creme'); [(col(s*.72, -.12, 1.36, 2.85, .07, 'taille', 8), lathe(s*.72, -.12, 2.85, [(.10, 0), (.10, .14), (.05, .2), (0, .6)], 'taille', 7), lathe(s*.92, -.45, 1.16, [(.08, 0), (.03, .05), (.03, .34), (.06, .37)], 'laiton', 10), lathe(s*.92, -.45, 1.53, [(.02, 0), (.02, .24), (.004, .25)], 'cire', 7)) for s in (-1, 1)]; crochet(0, -.1, 3.5, (0, -1, 0), .2, 'sculpte')
G.objet('confess')
with axe(16.3, 0):
    bx(-1.5, 1.5, -1.1, 0, 0, .14, 'chenef', .02); bx(-1.45, 1.45, -.12, 0, .1, 2.7, 'chene', .02); [bx(x-.05, x+.05, -1.0, 0, .1, 2.6, 'chene', .02) for x in (-1.42, -.48, .48, 1.42)]; bx(-1.55, 1.55, -1.1, 0, 2.55, 2.78, 'chene', .05); bx(-1.62, 1.62, -1.18, 0, 2.76, 2.84, 'noyer', .02)
    o = Og(0, 2.0, .36, .14); bx(-.44, .44, -.98, -.94, .14, 1.15, 'chene', .01); cadre_(-.36, .36, -.98, .24, 1.05, .06, 'noyer', 'chenef'); [tube([(x, -.95, 1.15), (x, -.95, 2.4)], .012, 'noyer', 5) for x in np.linspace(-.36, .36, 9)]; tore(o, .04, -.98, .035, 'noyer', 8, 1.2, 5)
    for s in (-1, 1): X = s*.95; nappe([[(X-.42+.84*t, -.90-.035*math.sin(t*38), z) for t in np.linspace(0, 1, 40 if not LEGER else 14)] for z in np.linspace(.2, 2.45, 5)], 'violet', vers=(0, -1, 0)); tube([(X-.44, -.92, 2.44), (X+.44, -.92, 2.44)], .018, 'laiton', 6); tore(Og(X, 2.12, .42, .12), 0, -1.0, .04, 'noyer', 8, 1.9, 5)
    nappe([[(x, y, 2.84+.62*(1-abs(x)/1.5)) for x in (-1.5, 0, 1.5)] for y in (-1.1, 0)], 'chenef', vers=(0, 0, 1)); G.add([(-1.5, -1.1, 2.84), (1.5, -1.1, 2.84), (0, -1.1, 3.46)], [np.array([[0, 1, 2]])], 'chene', L=9); rinceau(-.8, .8, -1.12, 2.98, .22, 'noyer', .3); bx(-.03, .03, -1.1, -1.04, 3.4, 3.95, 'noyer', .008); bx(-.16, .16, -1.1, -1.04, 3.68, 3.74, 'noyer', .008)
for i in range(4):   # les « Mays », dans leurs cadres dorés (2,8 × 3,9 m), dressés contre le mur, face à -y
    G.objet(f'tableau{i}'); w, h, e = 1.4, 1.95, .26; nappe([[(x*w, -.05, z*h) for x in np.linspace(-1, 1, 9)] for z in np.linspace(-1, 1, 12)], f'may{i}', uv=[[((x+1)/2, (z+1)/2) for x in np.linspace(-1, 1, 9)] for z in np.linspace(-1, 1, 12)], vers=(0, -1, 0))
    P = [(-w-e, -h-e), (w+e, -h-e), (w+e, h+e), (-w-e, h+e)]; O = []
    for d, s in ((0, 0), (0, .10), (.05, .15), (.10, .13), (.16, .08), (.22, .09), (.25, .05), (.27, .04)): q = [(x-math.copysign(d, x), -s, z-math.copysign(d, z)) for x, z in P]; O.append([np.array(q[k])+(np.array(q[(k+1) % 4])-np.array(q[k]))*t for k in range(4) for t in (0, .33, .66)]+[np.array(q[0])])
    nappe(O, 'dore', L=9); LEGER or [boule(x, -.13, z, .035, 'dore', nu=6, nv=4) for s in (-1, 1) for x, z in [(q, s*(h+.17)) for q in np.arange(-w, w+.1, .2)]+[(s*(w+.17), q) for q in np.arange(-h, h+.1, .2)]]; [crochet(sx*(w+.16), -.12, sz*(h+.16), (sx*.5, -.5, 0), .22, 'dore') for sx in (-1, 1) for sz in (-1, 1)]
# ================================================================== le bout ouest des bas-côtés : le mur, sa porte murée, la rosace de la tribune
G.objet('bout'); mat('nef', '#e9e2d3', tex='assise', ech=4.)
with G.at(0, 12.72, 0, rz=pi):
    PO = [Og(-9.2, 3.4, 1.0, .4), Og(-13.4, 3.4, 1.0, .4)]; perce(-16.4, -6.7, 0, 18.4, 0, [(o, .3, 0) for o in PO], 'nef')
    for o in PO: bande(o, [(.3, 0), (.22, .08), (.06, .14), (0, .22), (0, .4)], 'taille', 10, 0); tore(o, .18, 0, .055, 'taille', 10, .3, 6); plein(o, .36, 'chene', .02); [bx(o.cx+x-.02, o.cx+x+.02, .31, .37, .05, 3.5, 'chenef', .006, L=2) for x in np.arange(-.9, 1., .3)]; [tube([(o.cx+s*.95, .30, z), (o.cx+s*.2, .29, z)], .028, 'fer', 5) for z in (.7, 2.0, 3.1) for s in (-1, 1)]
    for x in (-9.2, -13.4): cercle(1.15, -.03, .09, 'taille', 34, 7, x, 7.6); [cercle(.36, -.02, .05, 'taille', 16, 5, x+.62*math.cos(a), 7.6+.62*math.sin(a)) for a in np.arange(6)*pi/3]; cercle(.26, -.02, .05, 'taille', 14, 5, x, 7.6)
    nappe([[(x, -s, 11.4+h) for x in np.linspace(-16.4, -6.7, 9)] for s, h in ((0, -.12), (.10, -.06), (.2, .02), (.2, .12), (0, .2))], 'taille', vers=(0, -1, 0))
NOMS = [n for n in G.objs if not n.startswith('_') and n not in ('x',)]; NOMS = [n for n in NOMS if G.objs[n]]
# où chacun est posé pour y prendre sa lumière : (écart à l'axe, distance depuis la façade, hauteur, quart de tour)
l1, l2 = 5.9, 54.4/9
P0 = dict(bout=(0, 0, 0, 0), orgue=(0, 8.6, 13.3, pi), autel=(0, 56, 0, 0), chaire=(-7.2, 52.5, 0, 0), stalles=(0, 67.8+LS, 0, 0), jouee=(0, 67.8, 0, 0), voeu=(0, 112.2, 0, 0), roi=(3.6, 113.9, 0, -.9), ange_b=(4.6, 111, 0, -.8), vierge=(5.2, 66.4, 0, 0), fonts=(0, 16, 0, 0), croix=(0, 60.4, 0, 0), chandelier=(3.4, 52.9, 0, 0), brulot=(9.2, 65.6, 0, 0), benitier=(5.3, 13.6, 0, 0), chaise=(3.8, 34, 0, 0), lustre=(7, 12.6+3.5*l1, 0, 0), tapis=(0, 17.75, 0, 0), autelch=(0, 12.6+2.5*l1, 0, 0), confess=(0, 12.6+3.5*l1, 0, 0), tableau0=(15.55, 48+2.3, 3.9, -pi/2), tableau1=(15.55, 63.6-2.3, 3.9, -pi/2), tableau2=(-15.55, 48+2.3, 3.9, pi/2), tableau3=(-15.55, 63.6-2.3, 3.9, pi/2))
for v in range(3): P0[f'cloture{v}'] = (0, 63.6+(1+v)*l2, 0, 0)
if __name__ == '__main__': assert set(NOMS) == set(P0), set(NOMS) ^ set(P0); dedans.finir(NOMS, OUT, 'meubles', SPP, t0, P0)

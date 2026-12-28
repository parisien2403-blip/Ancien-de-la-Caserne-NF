# L'Ecto-1 qu'on conduit : la caisse de ecto.py, le toit refait d'après les vues données (les deux rampes bleues, la galerie, les bouteilles jaunes et la verte, le canon rouge, le dôme),
#   et le poste de conduite complet : la planche noire, les cadrans, le grand volant à cercle chromé, le boîtier des sirènes, la radio, les lunettes et le bloc-notes
#   python ecto1.py <dossier> [échantillons] [leger|compte]     Repère : +x vers l'avant, +y à gauche, z en haut, 0 au sol
import os, textwrap; _J = os.path.dirname(os.path.abspath(__file__)); _E = open(_J+'/ecto.py').read(); _E = _E[:_E.index("\ntout(False); tout(True)")]
_a = _E.index("    # dedans : le plancher"); _b = _E.index("    # l'échelle (à droite)"); _DED = _E[_a:_b].split('\n'); _E = _E[:_a]+_E[_b:]
_E = _E[:_E.index("def toit():")]
def _r(a, b):
    global _E
    assert _E.count(a) == 1, (a, _E.count(a)); _E = _E.replace(a, b)
_r("PB(.02, s*.35), PB(.30, s*.10), PB(.55, s*.02+.12)", "PB(.02, s*.06), PB(.045, s*.30), PB(.05, s*.60)"); _r("vit(1.07, 'ec', .004);", "vit(1.09, 'ec', .003); vit(1.02, 'eno', .0045);")
exec(_E); _Q = open(_J+'/delorean.py').read().split('\n'); exec('\n'.join(l for l in _Q if l.startswith(('def cable(', 'def boite(')))); vis = lambda x, y, z, r=.004, m='ec': LOIN or MOB or boule(x, y, z, r, m, (.5, 1, 1), 6, 3)
_i = next(i for i, l in enumerate(_Q) if l.startswith('def cyl(')); _k = _i+1
while _Q[_k].startswith(' '): _k += 1
exec('\n'.join(_Q[_i:_k]))
for n, c, r, m in (('epl', '#26282c', .62, 0), ('epl2', '#383b40', .55, 0), ('eno2', '#101114', .45, 0), ('egr', '#8b9096', .35, .7), ('ecr', '#efe6cf', .6, 0), ('ejo', '#e8b51e', .3, 0), ('ev2', '#9cc47e', .32, 0), ('esa', '#c9b78f', .8, 0), ('eol', '#6a6f4a', .5, 0), ('ebo', '#8a6238', .7, 0), ('epa', '#f2efe6', .9, 0), ('efil', '#b8301f', .5, 0),
    ('lro', '#ff2a20', .3, 0), ('lve', '#28e06a', .3, 0), ('lam', '#ffb23a', .3, 0), ('lbl', '#3f7dff', .3, 0), ('lga', '#ffd9a0', .3, 0)): mat(n, c, rough=r, metal=m)
# ------------------------------------------------------------------ le toit, d'après les vues
ZG = lambda x, y: 1.505+.105*(1-abs(min(1, abs(y)/.80))**3.2)**.7*(1.-.35*max(0, (abs(x+.7)-1.2)/1.1)**2)   # le dessus du toit
def projo(x, y, z, r, d=1):   # un phare chromé, son verre
    with G.at(x, y, z, ry=d*pi/2): lathe(0, 0, 0, [(0, -r*1.25), (r*.45, -r*1.12), (r*.80, -r*.65), (r*.98, -r*.1), (r*1.06, 0), (r*1.02, r*.12), (r*.90, r*.10)], 'ec', F3(22, 14, 8), L=9); lathe(0, 0, 0, [(r*.92, r*.06), (r*.55, r*.16), (0, r*.20)], 'eph', F3(18, 12, 8), L=9)
def rampe(x):   # la grande rampe : ses pieds, sa barre chromée, la grille du milieu, les deux verres bleus à facettes (à part)
    z = 1.665; boite(x-.05, x+.05, -.60, .60, z-.035, z, 'ec', .008); [boite(x-.06, x+.06, s*.46-.05, s*.46+.05, 1.545, z-.03, 'ec', .008) for s in S2]
    P = [(-.13, .012), (-.155, .058), (-.10, .135), (.10, .135), (.155, .058), (.13, .012)]; nappe([[(x+a, y, z+b) for a, b in P+P[:1]] for y in np.linspace(-.150, .150, 3)], 'eph', L=9, double=True)
    LOIN or [lisr([(x+a*1.012, y, z+b*1.012) for a, b in P], .0045, 'ec', 5, 1) for y in np.linspace(-.145, .145, F_(17, 7))]
def verres(x):
    z = 1.665; P = A_([(-.13, .008), (-.160, .055), (-.105, .150), (.105, .150), (.160, .055), (.13, .008)])
    for s in S2:
        nappe([[(x+a*k, s*y, z+.075+(b-.075)*k) for a, b in np.r_[P, P[:1]]] for y, k in ((.155, 1), (.575, 1), (.612, .86))], 'ebl', L=9, double=True); G.add([(x+a*.86, s*.612, z+.075+(b-.075)*.86) for a, b in P], [np.arange(6)[None]], 'ebl', L=9, dehors=True)
        LOIN or [boule(x, s*y, z+.075, .052, 'ebl', (1, 1, 1), 12, 8) for y in (.27, .46)]
def toit():
    G.objet(N('ec_toit')); [rampe(x) for x in (.46, -1.96)]; [(projo(.76, s*.42, 1.655, .055), projo(-2.27, s*.42, 1.62, .055, -1), lisr([(.74, s*.42, 1.60), (.74, s*.42, 1.545)], .014, 'ec', 6, 1), lisr([(-2.25, s*.42, 1.57), (-2.25, s*.42, 1.52)], .014, 'ec', 6, 1)) for s in S2]
    # la galerie : deux cadres d'acier noir, les croisillons, le nez qui descend vers l'avant
    zb, zh = 1.70, 1.90; r = .013; c_ = lambda *P, r=r: lisr(P, r, 'en', F3(7, 5, 4), 1)
    for s in S2:
        y = s*.42; c_((-1.69, y, zb), (.17, y, zb)); c_((-1.69, y, zh), (-.22, y, zh)); c_((-.22, y, zh), (.17, y, zb+.02)); [c_((x, y, zb), (x, y, zh)) for x in (-1.69, -1.20, -.71, -.22)]; [c_((x, y, zb-.10), (x, y, zb), r=.016) for x in (-1.55, -.75, .05)]
        if not LOIN: [c_((a, y, zb), (b, y, zh), r=.009) for a, b in ((-1.20, -.71), (-.71, -1.20), (-1.69, -1.20), (-.71, -.22))]
    for x in (-1.69, -1.20, -.71, -.22, .17): c_((x, -.42, zb), (x, .42, zb))
    for x in (-1.69, -.22): c_((x, -.42, zh), (x, .42, zh))
    [projo(.03, s*.235, 1.845, .098) for s in S2]; [c_((-.02, s*.235, 1.75), (-.02, s*.235, zb), r=.016) for s in S2]
    # les bouteilles : la grande verte à droite, les deux jaunes à gauche
    def bout(x0, x1, y, z, r, m):
        with G.at(x0, y, z, ry=pi/2): l = x1-x0; lathe(0, 0, 0, [(0, -r*.62), (r*.45, -r*.55), (r*.80, -r*.32), (r*.97, 0), (r, r*.25), (r, l-r*.25), (r*.97, l), (r*.80, l+r*.32), (r*.45, l+r*.55), (0, l+r*.62)], m, F3(24, 14, 8), L=.4)
        LOIN or [tube([(x, y+r*1.03*math.cos(a), z+r*1.03*math.sin(a)) for a in np.linspace(0, 2*pi, 21)], .009, 'en', 5, L=9) for x in (x0+(x1-x0)*.12, x0+(x1-x0)*.88)]
    bout(-1.60, -.34, -.545, 1.80, .088, 'ev2'); bout(-.68, -.36, .545, 1.81, .092, 'ejo'); bout(-1.60, -1.28, .545, 1.81, .092, 'ejo')
    # les coffrets blancs, leurs ouïes, le plateau gris
    boite(-1.66, -.24, -.38, .38, zb+.015, zb+.035, 'egr', .004); boite(-.66, -.28, -.02, .34, zb+.035, 1.955, 'eph', .012); boite(-.64, -.28, -.35, -.06, zb+.035, 1.915, 'eph', .012); boite(-1.16, -.72, -.21, .21, zb+.035, 2.02, 'eph', .014); boite(-1.18, -.72, -.37, -.24, zb+.035, 1.90, 'egr', .008); boite(-1.62, -1.24, .02, .35, zb+.035, 1.87, 'egr', .010); boite(-1.60, -1.26, -.34, -.04, zb+.035, 1.92, 'eph', .012)
    if not LOIN:
        [boite(-.61+i*.045, -.585+i*.045, -.33, -.09, 1.915, 1.921, 'eg', .001) for i in range(7)]; [boite(-1.60+i*.045, -1.575+i*.045, .05, .32, 1.87, 1.877, 'en', .001) for i in range(8)]; [boite(-1.10+i*.05, -1.075+i*.05, .211, .216, 1.80, 1.95, 'eg', .001) for i in range(7)]
        lathe(-.47, .16, 1.955, [(.075, 0), (.075, .022), (.06, .030), (.055, .018), (0, .018)], 'ec', 22, L=9); [boule(x, y, z, .013, m, (1, 1, .6), 7, 5) for x, y, z, m in ((-.33, .06, 1.96, 'erg'), (-.33, .11, 1.96, 'ejo'), (-1.02, -.215, 1.93, 'erg'), (-.94, -.215, 1.93, 'evt'), (-.86, -.215, 1.93, 'ejo'))]
        for P, m in (([(-.47, -.30, 1.915), (-.55, -.34, 2.0), (-.80, -.30, 1.98), (-.95, -.18, 2.02)], 'en'), ([(-1.4, -.2, 1.92), (-1.25, -.28, 2.0), (-1.1, -.20, 1.99)], 'erg'), ([(-1.4, .2, 1.88), (-1.24, .30, 1.98), (-1.05, .20, 2.0)], 'ejo'), ([(-.36, .30, 1.95), (-.20, .38, 1.98), (.0, .30, 1.90)], 'en')): cable(P, .011, m, 7)
    # le canon rouge sur sa tourelle, le dôme sur son mât, la parabole, l'antenne
    boite(-.88, -.76, -.06, .06, 2.02, 2.27, 'eph', .010); [cyl((-.80, y, 2.215), (-.30, y, 2.215), .024, 'er', F3(16, 10, 6)) for y in (-.032, .032)]; boite(-.80, -.70, -.07, .07, 2.175, 2.255, 'er', .010); LOIN or boite(-.86, -.80, -.063, -.058, 2.07, 2.15, 'en', .002)
    lisr([(-1.58, .16, 1.88), (-1.60, .16, 2.02), (-1.50, .16, 2.10), (-1.50, .16, 2.22)], .020, 'eph', F3(9, 6, 4), 5); lathe(-1.50, .16, 2.20, [(.035, 0), (.085, .008), (.088, .02), (.086, .12), (.070, .175), (.040, .205), (0, .215)], 'eph', F3(24, 14, 8), L=9); [LOIN or lathe(-1.50, .16, 2.20+z, [(.0885, 0), (.0885, .020)], 'er', 24, L=9) for z in (.035, .10)]
    lisr([(-1.48, -.20, 1.92), (-1.48, -.20, 2.00)], .014, 'ec', 6, 1)
    with G.at(-1.47, -.20, 2.03, ry=1.0, rz=.5): lathe(0, 0, 0, [(0, -.018), (.06, -.012), (.12, .022), (.158, .066), (.163, .069), (.154, .068), (.11, .030), (.05, .001), (0, -.004)], 'eph', F3(26, 16, 10), L=9); lisr([(0, 0, 0), (0, 0, .11)], .005, 'er', 5, 1); boule(0, 0, .115, .013, 'er', (1, 1, 1), 7, 5)
    lisr([(-1.62, .20, 1.92), (-1.62, .20, 2.72)], (.006, .003), 'ec', 5, 1); lisr([(1.86, -.86, 1.0), (1.70, -.84, 1.42), (1.42, -.80, 1.72), (1.02, -.76, 1.86)], (.006, .005, .004, .003), 'ec', 5, 5); boule(1.86, -.86, .995, .024, 'ec', (1, 1, 1.2), 9, 6)
    for s in S2: nappe([[(x, s*(FL(3.0, z)*(1-t)+.90*t), z) for x, t in ((2.99, 0), (3.025, .06), (3.045, .35), (3.050, 1.))] for z in np.linspace(.44, .845, F3(9, 6, 4))], 'eb', vers=(1, s, 0), L=.3)   # l'angle de l'aile, jusqu'aux phares
    # les gros projecteurs ronds sur les ailes, les ouïes du capot
    for s in S2: lisr([(1.40, s*.855, .985), (1.385, s*.862, 1.055)], .011, 'ec', 7, 1); boule(1.375, s*.865, 1.115, .066, 'ec', (1.05, 1, 1), F3(18, 12, 7), F3(12, 8, 5)); rond(1.425, s*.865, 1.115, 1, [(.060, -.004), (.062, .008), (.052, .012)], 'ec', 20); rond(1.425, s*.865, 1.115, 1, [(.052, .010), (.03, .018), (0, .020)], 'eph', 18)
    LOIN or [boite(2.02-j*.02+i*.032, 2.034-j*.02+i*.032, -.36+j*.15, -.25+j*.15, 1.0015, 1.008, 'eg', .001) for i in range(12) for j in range(2)]
def feux():
    G.objet(N('ec_bleu')); [verres(x) for x in (.46, -1.96)]
    G.objet(N('ec_rouge')); lathe(-1.42, .26, 1.87, [(.062, 0), (.062, .075), (.046, .125), (0, .140)], 'erg', F3(16, 10, 7), L=9); [rond(3.055, s*.30, .690, 1, [(.040, 0), (.040, .016), (.026, .030), (0, .034)], 'erg', 18) for s in S2]; lathe(-.56, -.20, 1.915, [(.045, 0), (.045, .060), (.03, .090), (0, .100)], 'erg', F3(14, 9, 6), L=9)
# ------------------------------------------------------------------ dedans
VOL = (.655, .40, .835)   # le moyeu du volant
bx_pb = lambda y: 1.52-.50*min(1, abs(y)/.915)**2.6   # le bas du pare-brise
def lettre(mot, x, y, z, h, m, r=.0011):   # un mot lisible du siège : la face vers -x, l'écriture vers -y
    LOIN or MOB or ecrit(mot, lambda u, v, e=0: (x-e*.2, y-u, z+v), h, m, r)
def cadran(x, y, z, r, a=.6):   # un petit cadran rond, sa couronne, son aiguille
    rond(x, y, z, -1, [(r*1.16, -.01), (r*1.18, .006), (r*1.05, .011), (r*.98, .004)], 'ec', 26); rond(x, y, z, -1, [(r, .002), (0, .002)], 'eno2', 22)
    if not LOIN: [lisr([(x-.0028, y+r*.72*math.cos(t), z+r*.72*math.sin(t)), (x-.0028, y+r*.90*math.cos(t), z+r*.90*math.sin(t))], .0010, 'ecr', 3, 1) for t in np.linspace(-.5, pi+.5, 9)]; lisr([(x-.0040, y, z), (x-.0040, y+r*.72*math.cos(a), z+r*.72*math.sin(a))], .0014, 'lro', 4, 1); boule(x-.004, y, z, r*.12, 'ec', (.5, 1, 1), 8, 5)
def molette(x, y, z, r, m='ec', l=.018): rond(x, y, z, -1, [(r*1.1, 0), (r*1.1, .003), (r*.9, .004), (r*.86, l), (r*.6, l+.003), (0, l+.003)], m, 18)
def cabine():
    G.objet(N('ec_cab')); exec(_CAB, globals())
    ys = np.linspace(-.90, .90, F3(27, 17, 9)); q = lambda pr, m, a=-.90, b=.90, L=.2: nappe([[(f(y) if callable(f) else f, y, z) for y in (a+(b-a)*(np.asarray(ys)+.9)/1.8)] for f, z in pr], m, vers=(-1, 0, .6), L=L)
    # la grande planche noire, bombée, du pare-brise jusqu'au bourrelet ; la face ; la lèvre chromée ; le dessous
    k = lambda t: (lambda y: .93+(bx_pb(y)-.03-.93)*t); q(((k(1), .990), (k(.75), .992), (k(.45), .990), (k(.2), .980), (.93, .962), (.905, .940), (.900, .920), (.915, .905)), 'epl'); q(((.915, .905), (.925, .80)), 'epl2'); q(((.925, .805), (.895, .800), (.885, .785), (.888, .765), (.915, .757)), 'ec'); q(((.915, .757), (.93, .70), (1.0, .60), (1.12, .50), (1.16, .30)), 'epl')
    LOIN or lisr([(.902, y, .918) for y in (-.88, -.3, .10)], .0030, 'ec', 4, 2)
    # la casquette des cadrans, son long fronton ; l'écran est posé par le jeu : le grand compteur couché, les deux cadrans ronds
    y0, y1 = .115, .685; S_ = [(y0, .812), (y0-.006, .90), (y0+.02, .968), (y0+.09, .992), ((y0+y1)/2, 1.002), (y1-.09, .992), (y1-.02, .968), (y1+.006, .90), (y1, .812)]; C = A_([(y, z) for y, z in courbe([(y, z, 0) for y, z in S_], F3(5, 3, 1))[:, :2]])
    nappe([[(x, (y-.40)*k_+.40, .81+(z-.81)*k_) for y, z in C] for x, k_ in ((1.06, .90), (.95, .99), (.86, 1), (.832, .995), (.826, .97), (.834, .94), (.872, .925))], 'epl', vers=(0, 0, 1), L=.2, double=True); boite(.872, .93, y0+.012, y1-.012, .815, .975, 'eno2', .002); nappe([[(x, y, z) for y in (y0+.01, y1-.01)] for x, z in ((.90, .822), (.842, .822), (.836, .812), (.845, .802), (.91, .800))], 'ec', vers=(-1, 0, .3), L=.2)
    for y in (.172, .628): [tube([(x, y+q_*math.cos(t), .895+q_*math.sin(t)) for t in np.linspace(0, 2*pi, F3(33, 19, 11))], e, 'ec', F3(8, 6, 4), L=9) for x, q_, e in ((.862, .0545, .0055), (.868, .050, .0035))]
    tour_([(.866, y, z) for y, z in ((.248, .858), (.552, .858), (.552, .945), (.248, .945))], .0042, 'ec', 6)
    lisr([(.93, .40, .78), (VOL[0]+.03, .40, VOL[2]+.005)], .036, 'epl', F3(12, 8, 5), 1); lisr([(.80, .36, .815), (.735, .24, .865), (.725, .20, .885)], .0075, 'ec', F3(8, 6, 4), 3); boule(.724, .196, .887, .014, 'eno2', (1, 1, 1), 10, 7)
    # sous le volant : deux cadrans de course, la rangée de bascules, la clé et son porte-clés
    boite(.90, .95, .40, .60, .640, .735, 'epl', .010); cadran(.898, .545, .688, .036, 1.1); cadran(.898, .455, .688, .036, 2.0); boite(.905, .96, .155, .345, .655, .715, 'eno2', .006); LOIN or [(rond(.904, y, .685, -1, [(.010, 0), (.010, .004), (.006, .006)], 'ec', 12), lisr([(.900, y, .686), (.880, y, .697)], .0036, 'ec', 6, 1), boule(.879, y, .698, .0055, 'ec', (1, 1, 1), 7, 5)) for y in np.linspace(.18, .32, 5)]
    boite(.875, .90, .125, .245, .768, .796, 'egr', .004); LOIN or (lisr([(.874, .175, .782), (.862, .175, .778)], .005, 'ec', 6, 1), tube([(.860, .175+.013*math.cos(t), .762+.015*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .0016, 'ec', 4, L=9), lisr([(.860, .175, .748), (.860, .175, .722)], .0015, 'ec', 4, 1), rond(.862, .175, .698, 1, [(.0265, -.002), (.0265, .002), (0, .002)], 'eph', 22), embleme(lambda u, v, e=0: (.8595-e*.4, .175-u, .698+v), .026))
    # au milieu : l'autoradio éclairé, puis le long panneau de grille chromée jusqu'à la portière
    q(((.908, .905), (.900, .898), (.897, .855), (.900, .812), (.908, .806)), 'egr', -.88, .095); LOIN or [lisr([(.8965, y, .815), (.8945, y, .855), (.8975, y, .896)], .0011, 'ec', 3, 1) for y in np.linspace(-.865, -.275, F_(84, 40))]; LOIN or [lisr([(.8955, -.265, z), (.8955, -.870, z)], .0011, 'ec', 3, 1) for z in np.linspace(.822, .890, F_(8, 5))]
    boite(.884, .91, -.235, .065, .815, .897, 'ec', .008); boite(.880, .89, -.175, .005, .848, .888, 'eno2', .003); nappe([[(.8794, y, z) for y in (-.165, -.005)] for z in (.856, .880)], 'lga', vers=(-1, 0, 0), L=9); LOIN or ([lisr([(.8788, y, .858), (.8788, y, .867)], .0007, 'eno2', 3, 1) for y in np.linspace(-.155, -.015, 15)], lisr([(.8786, -.10, .857), (.8786, -.10, .879)], .0011, 'lro', 4, 1)); [boite(.872, .885, -.166+i*.033, -.140+i*.033, .824, .838, 'ec', .003) for i in range(5)]; [molette(.883, y, .866, .020) for y in (-.205, .036)]
    molette(.894, -.375, .856, .020, 'ec', .012); boite(.888, .90, -.730, -.480, .842, .868, 'egr', .003); lettre('ECTO-1', .8875, -.605, .855, .017, 'eno2', .0013)
    # le boîtier des sirènes : cinq touches de couleur, ses diodes (à part), ses trois molettes ; la C.B. dessous
    boite(.850, 1.0, -.265, .075, .640, .752, 'eno2', .006); [vis(.849, y, z) for y in (-.255, .065) for z in (.649, .743)]
    for i, m in enumerate(('er', 'ejo', 'ecr', 'eph', 'ehu')): y = .043-i*.036; boite(.846, .855, y-.014, y+.014, .666, .706, 'epl2', .002); nappe([[(x, y+s*.0105, z) for s in (-1, 1)] for x, z in ((.848, .669), (.838, .672), (.842, .688), (.834, .701), (.847, .704))], m, vers=(-1, 0, 0), L=9, double=True)
    molette(.849, -.150, .686, .014, 'ec'); molette(.849, -.215, .715, .013, 'ec'); molette(.849, -.215, .670, .013, 'ec'); LOIN or [[lisr([(.8492, y+r*1.35*math.cos(t), z+r*1.35*math.sin(t)), (.8492, y+r*1.6*math.cos(t), z+r*1.6*math.sin(t))], .0008, 'epa', 3, 1) for t in np.linspace(-.6, pi+.6, 9)] for y, z, r in ((-.150, .686, .014), (-.215, .715, .013), (-.215, .670, .013))]; lettre('SIRENES', .849, -.040, .737, .011, 'epa', .0009)
    boite(.870, 1.0, -.225, .040, .555, .628, 'egr', .005); boite(.866, .874, -.130, -.030, .590, .618, 'eno2', .002); [molette(.868, y, .574, .009, 'ec', .012) for y in (-.18, -.145, -.11, -.075, -.04)]; molette(.868, -.195, .604, .013, 'ec', .014); rond(.868, .018, .592, -1, [(.016, 0), (.016, .010), (.010, .012), (0, .012)], 'ec', 16)
    # le micro et son fil en tire-bouchon
    boite(.836, .872, -.335, -.275, .765, .862, 'eno2', .012); LOIN or [boite(.8335, .838, -.325, -.285, .800+i*.009, .805+i*.009, 'epl2', .0005) for i in range(6)]
    if not LOIN:
        A = courbe([(.852, -.305, .765), (.845, -.315, .62), (.835, -.300, .47), (.840, -.20, .405), (.850, -.08, .44), (.855, .018, .575)], F_(16, 9)); n = len(A); w = np.arange(n*F_(5, 3)); u = np.linspace(0, n-1, len(w)); P = np.stack([np.interp(u, np.arange(n), A[:, i]) for i in range(3)], 1); t = u/(n-1)*2*pi*34; tube(P+np.stack([np.cos(t)*.011, np.sin(t)*.009, np.sin(t)*.009], 1), .0036, 'eno2', 5, L=9)
    # posés sur la planche : le poste émetteur, le détecteur de spectres, les fils
    with G.at(1.07, -.075, .986, rz=0): boite(0, .20, -.115, .115, .006, .072, 'eno2', .005); boite(-.003, .004, -.055, .045, .036, .062, 'eol', .001); [molette(0, y, .030, .010, 'eno2', .012) for y in (-.092, .075)]; LOIN or [boite(-.004, .002, -.055+i*.020, -.040+i*.020, .015, .023, 'egr', .001) for i in range(5)]
    with G.at(1.08, -.40, .992, rz=.35):
        boite(-.03, .035, -.075, .085, .004, .044, 'eno2', .010); lisr([(0, -.075, .026), (0, -.125, .026)], (.013, .010), 'eno2', F3(10, 7, 4), 1); [lisr([(s*.012, -.125, .027), (s*.045, -.215, .040)], .0045, 'ec', 6, 1) for s in S2]
    for P, m in (([(1.07, .045, 1.01), (.98, .075, .99), (.900, .088, .93), (.885, .092, .82), (.872, .085, .72), (.88, .06, .66)], 'efil'), ([(1.07, .042, 1.00), (.985, .066, .985), (.905, .080, .92), (.890, .098, .80), (.878, .090, .68), (.90, .05, .60)], 'eno2'), ([(1.10, -.19, 1.005), (1.08, -.26, 1.0), (1.09, -.33, 1.01)], 'eno2'), ([(.88, .09, .66), (.87, .10, .56), (.90, .06, .46), (.96, -.04, .42)], 'efil')): cable(P, .0045, m, 7)
    # le plafond : les pare-soleil, le coffret d'interrupteurs et ses fils, le rétroviseur, la boussole
    for s in S2:
        nappe([[(x, s*(.215+u*.44), z-.010*abs(2*u-1)**6) for u in np.linspace(0, 1, 7)] for x, z in ((.70, 1.470), (.71, 1.458), (.86, 1.450), (.875, 1.457), (.865, 1.468), (.70, 1.474))], 'esa', vers=(-1, 0, -1), L=.2, double=True); lisr([(.875, s*.215, 1.462), (.875, s*.655, 1.462)], .007, 'ec', 6, 1)
        lisr([(1.02, s*.875, 1.0), (.90, s*.835, 1.25), (.735, s*.755, 1.485)], (.030, .026, .028), 'ec', F3(10, 7, 4), 4)
    boite(.66, .84, -.175, .165, 1.432, 1.485, 'epl2', .008); [vis(.659, y, z) for y in (-.165, .155) for z in (1.440, 1.477)]
    if not LOIN:
        for y in (.125, .085, -.055): rond(.659, y, 1.452, -1, [(.010, 0), (.010, .005), (.006, .007)], 'ec', 12); lisr([(.655, y, 1.452), (.632, y, 1.443)], .0036, 'ec', 6, 1); boule(.631, y, 1.4425, .0055, 'ec', (1, 1, 1), 7, 5)
        boite(.652, .662, -.022, .002, 1.440, 1.470, 'er', .003); boite(.655, .661, .06, .15, 1.468, 1.479, 'epa', .001); boite(.655, .661, -.07, .02, 1.474, 1.482, 'epa', .001); [cable([(.70, y, 1.434), (.74, y+d, 1.405), (.82, y+2*d, 1.42), (.90, y*.5-.06, 1.47)], .0045, m, 6) for y, d, m in ((.12, -.02, 'efil'), (.08, .01, 'eno2'), (.04, -.02, 'ejo'), (.0, .02, 'efil'))]
    lisr([(.905, 0, 1.485), (.875, 0, 1.44), (.860, 0, 1.395)], (.011, .009, .007), 'ec', F3(8, 6, 4), 3); M_ = [(-.150, -.022), (-.146, .022), (-.13, .031), (.13, .031), (.146, .022), (.150, -.022), (.135, -.032), (-.135, -.032), (-.150, -.022)]; nappe([[(x, y*k_, 1.365+z*k_) for y, z in M_] for x, k_ in ((.880, .3), (.872, .88), (.856, 1), (.848, 1), (.846, .95))], 'ec', vers=(1, 0, 0), L=9, double=True); nappe([[(.8462, y*k_, 1.365+z*k_) for y, z in M_] for k_ in (.95, .02)], 'egr', vers=(-1, 0, 0), L=9)
    boite(.862, .905, -.245, -.175, 1.385, 1.455, 'eno2', .012); cadran(.861, -.210, 1.418, .027, 1.57)
    # sur la banquette, à droite : le bloc-notes et les grosses lunettes
    with G.at(.44, -.30, .585, rz=-.25, ry=-.04): boite(-.16, .16, -.115, .115, 0, .008, 'ebo', .003); boite(-.145, .115, -.10, .10, .008, .013, 'epa', .001); boite(.105, .150, -.055, .055, .010, .022, 'ec', .004); LOIN or MOB or ([boite(.02-i*.018, .0215-i*.018, -.085, .085-(i % 3)*.02, .0131, .0136, 'eno2', 0) for i in range(8)], boite(.065, .078, -.07, .07, .0131, .0137, 'eno2', 0))
    with G.at(.36, -.64, .60, rz=.5):
        boite(-.075, .075, -.095, .095, 0, .10, 'eol', .014); [rond(.074, y, .055, 1, [(.034, 0), (.034, .05), (.028, .055), (.028, .11), (.031, .113), (.031, .13), (.026, .13), (.024, .12), (0, .118)], 'eno2', 20) for y in (-.045, .045)]; LOIN or [vis(0, y, .10, .008) for y in (-.07, .07)]; lisr([(-.06, -.095, .05), (-.17, -.08, .03), (-.20, .03, .012), (-.12, .11, .02), (-.05, .095, .05)], .010, 'en', F3(7, 5, 4), 5)
    volant(); voyants()
def volant():   # l'origine au moyeu, l'axe vers le conducteur (-x)
    G.objet(N('ec_volant')); R = .200; a = np.linspace(0, 2*pi, F3(52, 30, 14)); tube([(0, R*math.cos(t), R*math.sin(t)) for t in a], .0125, 'eno2', F3(12, 8, 5), L=9); r2 = .142; tube([(-.010, r2*math.cos(t), r2*math.sin(t)) for t in a], .0048, 'ec', F3(8, 6, 4), L=9)
    LOIN or [lisr([(-.0135, (R-.001)*math.cos(t+d), (R-.001)*math.sin(t+d)) for d in (-.02, 0, .02)], .0035, 'epl2', 5, 1) for t in np.arange(40)*2*pi/40]
    for s in S2:
        lisr([(.004, s*.03, 0), (-.004, s*.10, -.006), (0, s*.190, -.012)], (.024, .017, .012), 'ec', F3(12, 8, 5), 3); lisr([(.002, s*.05, -.020), (-.006, s*.12, -.030), (-.010, s*.136, -.036)], .005, 'ec', F3(7, 5, 4), 3)
        with G.at(0, s*.190, -.012): lisr([(0, 0, -.022), (0, s*.003, 0), (0, 0, .022)], .0150, 'ec', F3(10, 7, 4), 2)
    rond(0, 0, 0, -1, [(.050, -.03), (.052, .010), (.046, .024), (.040, .028)], 'ec', 30); rond(0, 0, 0, -1, [(.040, .027), (.022, .035), (0, .037)], 'egr', 26)
    if not LOIN: tour_([(-.0355, y, z) for y, z in ((-.014, .010), (.014, .010), (.012, -.006), (0, -.018), (-.012, -.006))], .0014, 'ec', 4); [lisr([(-.0372, -.012, z), (-.0372, .012, z)], .0015, m, 4, 1) for z, m in ((.004, 'er'), (-.003, 'ecr'))]
def voyants():   # ce qui brille et clignote : les diodes, la radio, le détecteur, les reflets du rétroviseur
    G.objet(N('ec_voy'))
    if LOIN: boule(.86, .06, .73, .004, 'lro', (1, 1, 1), 4, 3); return
    boule(.848, .050, .727, .0065, 'lro', (.6, 1, 1), 9, 6); boule(.848, .015, .727, .0065, 'lve', (.6, 1, 1), 9, 6); nappe([[(.8652, y, z) for y in (-.124, -.036)] for z in (.594, .614)], 'lam', vers=(-1, 0, 0), L=9)
    nappe([[(1.0665, y, z) for y in (-.125, -.035)] for z in (1.025, 1.045)], 'lve', vers=(-1, 0, 0), L=9); [boite(1.066, 1.071, .010+i*.016, .018+i*.016, 1.032, 1.039, m, .001) for i, m in enumerate(('lro', 'lam'))]
    with G.at(1.08, -.40, .992, rz=.35): [boite(-.034, -.028, .02-i*.018, .032-i*.018, .014+j*.013, .022+j*.013, ('lbl', 'lro', 'lve')[(i+j) % 3], .001) for i in range(3) for j in range(2)]; [boule(s*(.018+.0055*i), -.142-i*.0150, .034+i*.0022, .0045, ('lve', 'lro', 'lbl', 'lam')[i % 4], (1, 1, 1), 6, 4) for s in S2 for i in range(5)]
    boule(.658, .045, 1.455, .0075, 'lro', (.6, 1, 1), 8, 5); boite(.652, .658, -.105, -.080, 1.462, 1.476, 'lve', .001); boite(.652, .658, -.150, -.118, 1.438, 1.448, 'lam', .001); [boule(.8455, y, 1.360, .0045, m, (.4, 1, 1), 7, 5) for y, m in ((-.055, 'lbl'), (-.085, 'lro'), (-.10, 'lro'), (-.125, 'lbl'))]
_CAB = textwrap.dedent('\n'.join(l for l in _DED if not l.strip().startswith(('with G.at(.88', 'a = np.linspace', "nappe([[(x, y, z) for y in np.linspace(-.88, .88, 9)] for x, z in ((1.08"))))
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; caisse(); [porte(k, s) for s in S2 for k in (0, 1)]; roue(); toit(); feux(); cabine()
    s_ = '_l' if loin else ''
    for n in [n for n in G.objs if n.startswith(('ec_corps', 'ec_porte')) and n.endswith('_l') == loin]:   # les vitres, à part : on voit au travers
        o = n.replace('ec_corps', 'ec_vitres').replace('ec_porte', 'ec_vitre'); G.objs[o] = [t for t in G.objs[n] if t[2] == 'ev']; G.objs[n] = [t for t in G.objs[n] if t[2] != 'ev']
tout(False); tout(True)
_ec = ecrire
def ecrire(f, objs, extra):
    K = A_([(q['metal'], 1-q['rough']) for q in MAT.values()], float)
    for D in objs.values(): D['U'] = K[D['M']]
    _ec(f, objs, extra)
if __name__ == '__main__': finition('ecto1', sols={n: None for n in G.objs if 'corps' not in n}, r_l=.04, clair=.16)

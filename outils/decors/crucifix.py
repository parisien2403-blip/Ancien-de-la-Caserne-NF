# La grande croix d'or de Notre-Dame et son Christ, modelés à la glaise puis dorés
#   python crucifix.py <dossier> [échantillons] [leger|apercu]     à lancer après notredame_interieur.py
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from gothique import *; import dedans
from glaise import Glaise, reduire
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 48; t0 = time.time(); RN = np.random.default_rng(11)
for n, c in dict(or1='#ffcf62', or2='#f2b542', or3='#dfa948', orp='#ffd070', marbre='#ece7dc', gris='#8d8a86').items(): mat(n, c, **(dict(tex='taille', ech=1.6) if n in ('marbre', 'gris') else {}))
S2 = (-1, 1)
# ------------------------------------------------------------------ la tête (en mètres, grandeur nature ; le visage regarde vers -Y)
def tete_():
    g = Glaise((-.15, -.19, -.30), (.15, .17, .15), .0021 if not LEGER else .0032); E, C, M = g.ell, g.cone, g.meche
    E((0, .012, .030), (.073, .092, .082), .02); E((0, -.030, -.030), (.056, .058, .078), .03); E((0, -.050, -.090), (.034, .036, .026), .03); C((0, .02, -.06), (0, .035, -.20), .050, .056, .03)
    for s in S2:
        E((s*.050, -.052, -.030), (.017, .020, .013), .020); C((s*.050, .000, -.055), (s*.026, -.058, -.094), .016, .015, .025)   # la pommette, la mâchoire
        E((s*.047, -.074, -.066), (.012, .020, .020), .024, True); E((s*.031, -.099, -.006), (.019, .019, .0125), .014, True)   # la joue creuse, l'orbite
        M([(s*.008, -.090, .021), (s*.026, -.089, .019), (s*.048, -.070, .007)], [.0068, .0072, .004], .008)   # l'arcade, relevée au milieu par la douleur
        for q in range(5): M([(s*(.010+.008*q), -.0965+.0007*q*q, .0195-.0004*q*q), (s*(.017+.008*q), -.0965+.0011*q*q, .0215-.0009*q*q)], [.0014, .0008], .0015, 2)   # les sourcils
        E((s*.0305, -.0765, -.0075), (.0145, .0125, .0118), .003)   # l'œil sous la paupière close
        M([(s*.0165, -.0835, -.0095), (s*.024, -.0885, -.0142), (s*.032, -.0885, -.0150), (s*.0435, -.0785, -.0110)], [.0012, .0017, .0010], .0014, 4, True); M([(s*.0165, -.0850, -.0098), (s*.024, -.0898, -.0132), (s*.032, -.0896, -.0139), (s*.0445, -.0790, -.0100)], [.0010, .0016, .0009], .0012, 4)
        M([(s*.017, -.0855, .0015), (s*.030, -.0900, .0048), (s*.044, -.0790, .0005)], [.0011, .0016, .0008], .002, 4, True); M([(s*.018, -.087, -.020), (s*.030, -.0885, -.0245), (s*.041, -.080, -.021)], [.0012, .0018, .0008], .003, 4, True)   # le pli de la paupière, le cerne
        E((s*.0115, -.1035, -.0405), (.0068, .0088, .0062), .004); M([(s*.0165, -.100, -.034), (s*.020, -.094, -.041), (s*.017, -.092, -.047)], [.0016, .0014, .0008], .003, 3, True)
        M([(s*.017, -.093, -.045), (s*.028, -.083, -.060), (s*.033, -.074, -.074)], [.0024, .0022, .0010], .006, 4, True)   # du nez à la bouche
    C((0, -.088, .012), (0, -.1085, -.030), .0072, .0074, .010); E((0, -.1125, -.0365), (.0088, .0092, .0078), .006); [E((s*.0058, -.110, -.0468), (.0034, .0052, .0032), .002, True) for s in S2]
    M([(-.020, -.0965, .036), (0, -.0985, .034), (.020, -.0965, .036)], .0011, .003, 4, True); M([(-.016, -.0945, .046), (0, -.0965, .044), (.016, -.0945, .046)], .0010, .003, 4, True); [M([(s*.0045, -.0965, .012), (s*.0055, -.0975, .024)], .0011, .002, 2, True) for s in S2]   # les rides du front
    E((0, -.080, -.064), (.030, .017, .022), .012); M([(-.022, -.0865, -.0668), (-.009, -.0985, -.0600), (0, -.0990, -.0615), (.009, -.0985, -.0600), (.022, -.0865, -.0668)], [.0022, .0044, .0042, .0044, .0022], .003, 4); M([(-.018, -.0880, -.0722), (0, -.0975, -.0755), (.018, -.0880, -.0722)], [.0026, .0058, .0026], .003, 5)
    M([(-.021, -.0885, -.0672), (-.008, -.1010, -.0668), (.008, -.1010, -.0668), (.021, -.0885, -.0672)], [.0010, .0026, .0010], .0012, 5, True); M([(0, -.1015, -.050), (0, -.1005, -.057)], [.0024, .0018], .003, 2, True)   # les lèvres entrouvertes
    # la barbe et la moustache, mèche à mèche
    for s in S2:
        for q in range(6): M([(s*(.003+.0032*q), -.1005+.0005*q, -.0545-.0008*q), (s*(.014+.0036*q), -.0955+.0013*q, -.0605-.0014*q), (s*(.026+.0020*q), -.0815+.0022*q, -.0760-.0016*q), (s*(.028+.0014*q), -.0800+.0022*q, -.0930-.001*q)], [.0020, .0026, .0022, .0009], .0014, 4)
        for q in range(11):
            t = q/10; x, y, z = s*(.004+.050*t), -.0855+.058*t**1.4, -.094+.040*t**1.3
            for e in range(3): L_ = (.060-.034*t)*(1-.16*e); w = .0045*math.sin(q*1.9+e*2.1); M([(x*(1-.06*e), y+.004*e, z-.004*e), (x*.98+w, y-.0085+.003*e, z-L_*.34), (x*.86-w+s*.004, y-.0100+.004*e, z-L_*.70), (x*.70+s*.0075+w*.7, y-.0035+.004*e, z-L_)], [.0036, .0044, .0036, .0012], .0030, 4)
    for q in range(5): M([((q-2)*.004, -.0915, -.0815), ((q-2)*.0055, -.0945, -.094), ((q-2)*.004, -.094, -.106)], [.0015, .0028, .0012], .0014, 3)
    # les cheveux : la raie au milieu, de longues mèches ondulées jusqu'aux épaules
    E((0, .020, .038), (.079, .093, .087), .006); C((0, .062, .01), (0, .070, -.17), .052, .040, .03)
    for s in S2:
        for q in range(17):
            t = q/16; a = .16+1.42*t; x0 = s*.0095; y0 = -.078+.155*t; z0 = .092+.028*math.sin(pi*min(1, t*1.15))-.012*t; R_ = .080+.004*math.sin(q*2.3); yb = -.060*math.cos(a*1.12)+.022; xb = s*(R_*(.66+.34*math.sin(min(pi/2, a*1.25)))); w = lambda k: .0065*math.sin(q*1.7+k*2.0+s)
            for e in range(2):
                f = 1+.05*e; zb = -.02*e; M([(x0+s*.006*e, y0+.004*e, z0), (xb*.62*f, y0*.72+yb*.28, .083-.006*e), (xb*.98*f, yb+w(0), .036+zb), (xb*1.04*f+s*w(1), yb*.92+.012+w(1), -.022+zb), (xb*1.0*f+s*w(2), yb*.75+.020+w(2), -.082+zb), (xb*1.02*f+s*w(3), yb*.55+.018+w(3), -.140+zb), (xb*(.88+.1*math.sin(q))*f, yb*.5+.012+w(4), -.192-.03*math.sin(q*1.3)+zb)], [.0045, .0062, .0070, .0066, .0062, .0050, .0014], .0018, 4)
    M([(-.052, -.064, .050), (-.060, -.060, .010), (-.054, -.066, -.028), (-.060, -.060, -.075), (-.050, -.064, -.125)], [.003, .0045, .0042, .0038, .0012], .0016, 4)   # une mèche collée à la joue
    return reduire(*g.peau(1), 26000 if not LEGER else 6500)
def couronne_():   # la couronne d'épines : trois ronces tressées
    P = lambda a, d, h: ((.0865+d)*math.cos(a), .012+(.1010+d)*math.sin(a), .050+h+.012*math.sin(a))
    for b in range(4): n = Lf(76, 38); A = np.linspace(0, 2*pi, n+1); tube([P(a, .0048*math.cos(a*7+b*pi/2), .0068*math.sin(a*7+b*pi/2)) for a in A], .0034, 'or3', Lf(7, 5), L=9)
    for i in range(Lf(58, 30)):
        a = i*2.399; b = i*1.7; p = np.array(P(a, .006*math.cos(b), .009*math.sin(b))); d = np.array([math.cos(a)*(.4+.8*math.cos(b)), math.sin(a)*(.4+.8*math.cos(b)), .9*math.sin(b)])+RN.normal(0, .3, 3); d /= np.linalg.norm(d); tube([p, p+d*.009, p+d*.021], [.0026, .0015, .0001], 'or2', 5, L=9)
# ------------------------------------------------------------------ le corps (1,80 m), cloué par les mains et les pieds
def corps_():
    g = Glaise((-.93, -.30, -.18), (.93, .22, 1.90), .0052 if not LEGER else .0075); E, C, M = g.ell, g.cone, g.meche; K = .03
    E((0, .000, 1.28), (.150, .104, .190), K); E((0, .004, 1.07), (.112, .080, .150), .05); E((0, .008, .92), (.142, .100, .100), .06); C((0, .012, 1.44), (-.012, -.030, 1.56), .058, .052, .04)
    for s in S2:
        E((s*.072, -.074, 1.345), (.078, .034, .056), .022); C((s*.150, -.045, 1.385), (s*.215, .000, 1.462), .034, .040, .03)   # le pectoral tendu jusqu'à l'aisselle
        C((s*.018, -.078, 1.432), (s*.155, -.030, 1.478), .0105, .012, .012); E((s*.095, -.010, 1.425), (.075, .055, .040), .03); E((s*.060, -.082, 1.462), (.035, .020, .010), .016, True); C((s*.05, .045, 1.50), (s*.17, .03, 1.475), .040, .045, .04)   # la clavicule et son creux, le trapèze
        C((s*.120, .030, 1.13), (s*.205, .025, 1.42), .040, .036, .04); [C((s*(.138-.004*q), -.052+.010*q, 1.265-.034*q), (s*(.150-.004*q), .000+.006*q, 1.240-.034*q), .012, .010, .012) for q in range(4)]   # le grand dorsal, le dentelé
        E((s*.196, .004, 1.468), (.058, .050, .050), .03); C((s*.205, .004, 1.472), (s*.445, .040, 1.590), .044, .034, .02); E((s*.320, -.004, 1.545), (.080, .027, .030), .018, rot=rot(-s*.46, 'y').tolist()); E((s*.315, .038, 1.505), (.085, .028, .024), .02, rot=rot(-s*.46, 'y').tolist())   # l'épaule, le biceps, le triceps
        E((s*.450, .042, 1.592), (.036, .032, .030), .014); C((s*.450, .040, 1.592), (s*.700, .076, 1.700), .036, .0205, .02); E((s*.530, .040, 1.640), (.075, .028, .026), .018, rot=rot(-s*.41, 'y').tolist()); [M([(s*.62, .044+.008*q, 1.668+.010*(q-1)), (s*.705, .058+.004*q, 1.702+.007*(q-1))], [.0055, .0038], .006, 2) for q in range(3)]
        # la main ouverte, les doigts à demi repliés
        E((s*.752, .074, 1.722), (.046, .0150, .038), .012, rot=rot(-s*.42, 'y').tolist()); E((s*.728, .060, 1.744), (.026, .013, .015), .010)
        for q in range(4): u = np.array([s*math.cos(.42+.13*(q-1.2)), 0, math.sin(.42+.13*(1.2-q)*-1)]); b = np.array([s*.788, .072, 1.738])+np.array([-s*math.sin(.42), 0, math.cos(.42)])*(.028-.0185*q); l = (.030, .034, .032, .025)[q]; M([b-u*.01, b+u*l, b+u*(l*1.75)+[0, -.014, 0], b+u*(l*2.1)+[0, -.034, 0]], [.0088, .0080, .0072, .0058], .0035, 3)
        M([(s*.722, .058, 1.752), (s*.752, .046, 1.782), (s*.782, .034, 1.792)], [.0110, .0092, .0066], .006, 3)
        for q in range(7): z = 1.300-.0335*q; M([(s*(.028+.009*q), -.098+.002*q, z+.004), (s*(.080+.006*q), -.090+.004*q, z-.020), (s*(.128+.001*q), -.052+.004*q, z-.018), (s*.146, .000, z+.006)], [.0040, .0050, .0046, .003], .014, 4)   # les côtes
        M([(s*.012, -.112, 1.205), (s*.055, -.108, 1.145), (s*.100, -.075, 1.090)], [.010, .012, .009], .012, 4); [E((s*.030, -.085, 1.085-.055*q), (.026, .007, .023), .020) for q in range(3)]; C((s*.090, -.070, 1.00), (s*.055, -.098, .90), .010, .010, .02, True); E((s*.112, -.055, .965), (.028, .026, .022), .02)   # l'arc des côtes, le ventre, la hanche
        E((s*.078, -.1065, 1.325), (.0080, .0050, .0080), .004)
        # les jambes, les genoux fléchis et tournés du même côté
        h, kn, an = (s*.080, .004, .90), (s*.050+.030, -.125, .520), (.006+s*.022, -.015-.028*(s < 0), .125); C(h, kn, .080, .050, .04); E((s*.080+.012, -.052, .74), (.052, .046, .135), .03, rot=rot(.30, 'x').T.tolist()); E((kn[0]-s*.022, -.108, .575), (.026, .026, .050), .02); E((kn[0], -.166, .522), (.027, .015, .032), .012); C((kn[0], -.158, .485), (kn[0]-.004, -.148, .455), .016, .012, .014)
        C(kn, an, .046, .027, .03); E((kn[0]+s*.008, -.052, .385), (.038, .040, .095), .025, rot=rot(-.26, 'x').T.tolist()); M([(kn[0]-.002, -.150, .45), (kn[0]-.010, -.112, .30), (an[0], an[1]-.024, .155)], [.012, .010, .008], .012, 5); [E((an[0]+q*.027, an[1]+.004, .118), (.011, .013, .014), .008) for q in S2]
        y = an[1]; x = an[0]*.55; C((x, y+.018, .085), (x, y-.030, .055), .030, .030, .02); C((x, y-.020, .080), (x+s*.004, y-.085, -.045), .030, .024, .02, plat=(0, 1.28)); E((x-s*.004, y-.040, .070), (.024, .024, .030), .018)
        for q in range(5): xx = x+s*.002+(q-2)*.0165*(-s); l = (.040, .036, .032, .028, .023)[q]; r = (.0125, .0090, .0085, .0080, .0076)[q]; M([(xx*.96, y-.082, -.040), (xx, y-.100, -.052-l*.5), (xx, y-.099, -.056-l)], [r*.85, r*.95, r*.9], .004, 3); M([(xx*.8, y-.052, .035), (xx*.95, y-.086, -.030)], [.0035, .0045], .008, 3)
    M([(0, -.118, 1.40), (0, -.104, 1.24), (0, -.100, 1.05), (0, -.104, .95)], [.0050, .0050, .0045, .003], .014, 6, True); [M([(-.055, -.094, z), (0, -.101, z-.004), (.055, -.094, z)], .0030, .010, 4, True) for z in (1.112, 1.058)]; E((0, -.104, 1.015), (.0070, .010, .0095), .010, True); E((0, -.112, 1.196), (.020, .010, .016), .014, True); M([(-.112, -.085, 1.205), (-.092, -.100, 1.190)], [.0030, .0035], .004, 2, True)   # la ligne blanche, le nombril, la plaie du côté droit
    [M([(s*.010, -.085, 1.445), (s*.030, -.050, 1.50), (s*.045-.012, -.012, 1.555)], [.004, .006, .006], .014, 4) for s in S2]
    return reduire(*g.peau(2), 30000 if not LEGER else 7500)
def linge_():   # le linge noué sur la hanche gauche
    g = Glaise((-.24, -.27, .52), (.30, .20, 1.06), .0042 if not LEGER else .0062); E, C, M = g.ell, g.cone, g.meche
    E((0, .002, .885), (.150, .106, .088), .02); [C((s*.082, -.012, .86), (s*.074+.012, -.052, .735), .086, .073, .03) for s in S2]; E((.02, -.05, .66), (.2, .2, .035), .02, True)
    for q in range(8):
        t = q/7; M([(-.150+.010*t, -.030+.02*t, .955-.155*t), (-.085, -.122-.012*math.sin(pi*t), .930-.160*t), (.010, -.146-.020*math.sin(pi*t), .912-.150*t), (.095, -.122-.006*t, .915-.105*t), (.158, -.040, .938-.040*t)], [.0075, .0115, .0095, .0110, .0065], .0045, 6)
        M([(-.150+.010*t, -.030+.02*t, .955-.155*t), (-.130, .060, .945-.14*t), (0, .118, .940-.13*t), (.120, .070, .945-.1*t), (.158, -.040, .938-.04*t)], [.0070, .0085, .0080, .0085, .0060], .0042, 5)
    [M([(-.155, -.020, .972-.012*q), (-.080, -.106, .962-.012*q), (.020, -.122, .948-.010*q), (.150, -.050, .952-.008*q)], [.0085, .0095, .0085], .004, 6) for q in range(3)]
    E((.168, -.050, .940), (.026, .028, .028), .010); [M([(.150, -.070+.02*q, .955), (.182, -.068+.02*q, .945), (.172, -.050+.02*q, .915)], .0065, .003, 4) for q in range(3)]
    for q in range(8): t = q/7; w = .010*math.sin(q*2.1); M([(.165, -.060+.012*t, .925), (.186+.030*t, -.082+.070*t, .850), (.178+.052*t+w, -.076+.085*t, .740), (.192+.050*t-w, -.070+.088*t, .640), (.182+.056*t+w, -.066+.086*t, .570+.045*t)], [.0070, .0110, .0118, .0125, .0085], .0045, 6)
    for q in range(5): t = q/4; M([(.170, -.045, .930), (.215+.01*t, -.05+.05*t, .900-.02*t), (.232+.008*t, -.045+.06*t, .830), (.226, -.04+.06*t, .765+.02*t)], [.0065, .0095, .0100, .0060], .0045, 5)
    return reduire(*g.peau(2), 17000 if not LEGER else 4500)
K_, X0, Y0, Z0 = 1.75, 0., -.275, 2.52   # le Christ, plus grand que nature
G.objet('or_christ')
with G.at(X0, Y0, Z0, sc=K_):
    for (V, F), m, a in ((corps_(), 'orp', 80), (linge_(), 'or1', 70)): G.add(V, [F], m, L=99, ang=a); print(m, len(F), round(time.time()-t0), 's', flush=True)
    with G.at(-.030, -.062, 1.655, rz=-.16, rx=.36, ry=-.30, sc=1.06): V, F = tete_(); ch = 0; G.add(V, [F], 'orp', L=99, ang=80); couronne_(); print('tête', len(F), round(time.time()-t0), 's', flush=True)
def clou(x, y, z, r=.032, d=(0, -1, 0)): p = np.array([x, y, z]); d = np.array(d, float); tube([p-d*.12, p, p+d*.05], [r*.5, r*.5, r*.55], 'or3', 8, L=9); tube([p+d*.05, p+d*.062, p+d*.085], [r*1.35, r*1.35, r*.35], 'or2', 10, L=9)
for s in S2: clou(s*.752*K_, Y0+.066*K_-.012, Z0+1.722*K_)
clou(0, Y0-.118*K_, Z0+.045*K_, .036)
# ------------------------------------------------------------------ la croix : ses moulures, ses rinceaux ciselés, ses bouts en trèfle, sa gloire de rayons
G.objet('or_croix'); ZC, B, W = Z0+1.722*K_, 1.62, .185; HT = 6.75
def bras_(a, b, w, ax):   # une branche : ax = 'z' ou 'x' ; le corps, deux filets, le fond creux et le rinceau
    P = (lambda u, v, y: (v, y, u)) if ax == 'z' else (lambda u, v, y: (u, y, ZC+v)); D_ = (lambda u, v, y: (v, y, u)) if ax == 'z' else (lambda u, v, y: (u, y, v)); n = max(2, int(abs(b-a)/.35)); U = np.linspace(a, b, n+1)
    pr = [(-w, .11), (-w, -.06), (-w+.012, -.085), (-w+.045, -.105), (-w+.060, -.105), (-w+.070, -.088), (-w+.078, -.075), (w-.078, -.075), (w-.070, -.088), (w-.060, -.105), (w-.045, -.105), (w-.012, -.085), (w, -.06), (w, .11), (-w, .11)]
    for i, ((v0, y0), (v1, y1)) in enumerate(zip(pr, pr[1:])): nappe([[P(u, v0, y0) for u in U], [P(u, v1, y1) for u in U]], 'or3' if i == 6 else 'or1', vers=D_(0, (v0+v1)/2 if abs(v0-v1) < 1e-6 or i in (1, 2, 10, 11) else 0, 0) if i in (0, 1, 11, 12) else (0, 1 if i == 13 else -1, 0), L=9)
    L_ = abs(b-a); m = max(1, round(L_/.34)); q = L_/m; a = min(a, b); v = w-.10   # le rinceau de vigne : la tige qui ondule, les vrilles, les feuilles, les grappes
    lisr([P(a+L_*t, v*.62*math.sin(t*m*pi), -.082) for t in np.linspace(0, 1, m*4+1)], .0085, 'or1', 6, 2)
    for i in range(m):
        c = a+q*(i+.5); s = (-1)**i; lisr([P(c, s*v*.62, -.084), P(c+q*.22, s*v*.30, -.090), P(c+q*.08, -s*v*.18, -.090), P(c-q*.12, -s*v*.05, -.090), P(c-q*.03, s*v*.14, -.092)], [.008, .0075, .0065, .006, .0045], 'or1', 6, 4)
        if i % 2: [boule(*P(c-.018*(r-1.5)*0+.026*(j-r/2)*(1 if ax == 'x' else 1), -s*(v*.72-.024*r)*1., -.090), .0155, 'or2', nu=8, nv=6) for r in range(4) for j in range(4-r) if not LEGER or (r+j) % 2 == 0]
        else:
            for t in (-1.15, -.6, 0, .6, 1.15): e = .078*(1-.22*abs(t)); d = np.array(D_(math.sin(t)*e, -s*math.cos(t)*e, 0)); o = np.array(P(c, -s*v*.40, -.086)); nappe([[o+d*k+np.array(D_(math.cos(t), s*math.sin(t), 0))*j*.021*math.sin(pi*min(1, .12+k*.9))+np.array([0, -.012*math.sin(pi*k)-.006*(1-abs(j)), 0]) for j in (-1, 0, 1)] for k in np.linspace(0, 1, 5)], 'or2', vers=(0, -1, 0))
bras_(.62, HT, W, 'z'); bras_(W, B, W, 'x'); bras_(-W, -B, W, 'x');
def trefle(x, z, a):   # le bout en trèfle, son cabochon, sa couronne de feuilles
    c, s = math.cos(a), math.sin(a); Q = lambda u, v: (x+u*c-v*s, z+u*s+v*c)
    for u, v, r in ((.02, .215, .150), (.02, -.215, .150), (.235, 0, .160)):
        X, Z = Q(u, v)
        with G.at(X, 0, Z, rx=pi/2): lathe(0, 0, -.11, [(r, 0), (r, .17), (r-.010, .192), (r-.034, .212), (r-.048, .212), (r-.058, .190), (r-.064, .182), (.062, .182), (.060, .204), (.050, .216), (0, .216)], 'or1', Lf(30, 16), L=9); [boule((r-.041)*math.cos(t), (r-.041)*math.sin(t), .108, .0085, 'or2', nu=6, nv=4) for t in np.arange(Lf(20, 10))*2*pi/Lf(20, 10)]
        for t in np.arange(8)*pi/4: d = np.array([math.cos(t), 0, math.sin(t)]); o = np.array([X, -.078, Z]); w = np.array([-d[2], 0, d[0]]); nappe([[o+d*(.052+.044*k)+w*j*.017*math.sin(pi*min(1, .2+k*.8))+np.array([0, -.014*math.sin(pi*k)-.006*(1-abs(j)), 0]) for j in (-1, 0, 1)] for k in np.linspace(0, 1, 4)], 'or2', vers=(0, -1, 0))
        with G.at(X, -.106, Z): boule(0, 0, 0, .046, 'or1', (1, .55, 1), 16, 10)
trefle(0, HT, pi/2); trefle(B, ZC, 0); trefle(-B, ZC, pi)
for i in range(Lf(64, 40)):   # la gloire, derrière la croisée
    n = Lf(64, 40); a = (i+.5)*2*pi/n; l = (1.02, .72, .88, .66)[i % 4]*1.05; w = .026; d = np.array([math.cos(a), 0, math.sin(a)]); u = np.array([-d[2], 0, d[0]]); o = np.array([0, .03, ZC]); nappe([[o+d*.16-u*w*.3, o+d*.16+np.array([0, -.016, 0]), o+d*.16+u*w*.3], [o+d*l*.8-u*w, o+d*l*.8+np.array([0, -.020, 0]), o+d*l*.8+u*w], [o+d*l-u*.001, o+d*l, o+d*l+u*.001]], 'or2', vers=(0, -1, 0))
tube([(.52*math.cos(t), .015, ZC+.52*math.sin(t)) for t in np.linspace(0, 2*pi, Lf(65, 33))], .020, 'or1', 8, L=9); tube([(.585*math.cos(t), .018, ZC+.585*math.sin(t)) for t in np.linspace(0, 2*pi, Lf(65, 33))], .010, 'or1', 6, L=9)
# le titulus : un parchemin déroulé, INRI
ZT = 6.32; nappe([[(x, -.135-.030*math.cos(x*5.2)+.012, ZT+h+.018*math.sin(x*6)) for x in np.linspace(-.36, .36, Lf(17, 9))] for h in np.linspace(-.115, .115, 4)], 'orp', vers=(0, -1, 0))
for s in S2: tube([(s*(.365+.034*math.cos(t*1.0)*(1-t/14)), -.135+.034*math.sin(t)*(1-t/14), ZT+dz*0) for dz in (0,) for t in (0, .1)], .001, 'or1', 4, L=9); lathe(s*.372, -.125, ZT-.135+s*.018*math.sin(.36*6), [(.030, 0), (.034, .01), (.034, .26), (.030, .27)], 'or1', 14, L=9)
c = bpy.data.curves.new('t', 'FONT'); c.body = 'INRI'; c.font = bpy.data.fonts.load('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'); c.align_x = 'CENTER'; c.size = .215; c.space_character = 1.18; c.extrude = .008; c.bevel_depth = .003; c.resolution_u = Lf(4, 2); o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); by = {}; [by.setdefault(len(p.vertices), []).append(list(p.vertices)) for p in me.polygons]
G.add(np.c_[V[:, 0], -.135-.030*np.cos(V[:, 0]*5.2)+.006-V[:, 2], V[:, 1]+ZT-.072+.018*np.sin(V[:, 0]*6)], [np.array(v) for v in by.values()], 'or3', L=99, ang=35); o.to_mesh_clear(); bpy.data.objects.remove(o)
# l'appui des pieds
bx(-.24, .24, -.30, -.07, Z0-.06*K_-.20, Z0-.06*K_-.13, 'or1', .02); lathe(0, -.13, Z0-.06*K_-.42, [(.01, 0), (.05, .05), (.09, .14), (.13, .21)], 'or2', 14)
# ------------------------------------------------------------------ le socle de marbre et ses bronzes dorés
G.objet('socle_c'); [bx(-a, a, -b, b, z0, z1, 'marbre', .03) for a, b, z0, z1 in ((.95, .75, 0, .14), (.78, .58, .14, .27))]; corniche([(-.40, -.34), (.40, -.34), (.40, .34), (-.40, .34)], [(.16, .27), (.16, .32), (.10, .37), (.03, .41), (0, .46), (0, .86), (.03, .90), (.09, .94), (.12, .97), (.12, 1.02), (-.3, 1.04)], 'marbre', L=.3); nappe([[(-.3, -.342, .52), (.3, -.342, .52)], [(-.3, -.342, .82), (.3, -.342, .82)]], 'gris', vers=(0, -1, 0))
G.objet('or_socle')
with G.at(0, -.342, 0): profil([(-.31, .51), (.31, .51), (.31, .83), (-.31, .83)], [(0, 0), (0, .02), (.012, .026), (.022, .018), (.028, .003)], 'or1', L=.4)
for s in S2:
    for k in range(5): a = .35+.42*k; nappe([[np.array([s*(.05+(.05+.20*t)*math.cos(a*.75)+j*.018*math.sin(pi*min(1, .1+t))*math.sin(a)), -.352-.022*math.sin(pi*t)-.006*(1-abs(j)), .60+(.17*t)*math.sin(a*.75)+j*.018*math.sin(pi*min(1, .1+t))*math.cos(a)]) for j in (-1, 0, 1)] for t in np.linspace(0, 1, 5)], 'or2', vers=(0, -1, 0))
with G.at(0, -.35, .67): boule(0, 0, 0, .065, 'or1', (1, .5, 1), 18, 10); tube([(.092*math.cos(t), 0, .092*math.sin(t)) for t in np.linspace(0, 2*pi, 25)], .009, 'or1', 6, L=9)
lathe(0, 0, 1.02, [(.33, 0), (.33, .03), (.27, .07), (.25, .10)], 'or1', Lf(28, 16)) ; [boule(.30*math.cos(a), .30*math.sin(a), 1.08, .022, 'or2', nu=7, nv=5) for a in np.arange(Lf(24, 12))*2*pi/Lf(24, 12)]
NOMS = ['or_christ', 'or_croix', 'or_socle', 'socle_c']
if 'apercu' in sys.argv:   # une image de contrôle, sans la cathédrale
    scene(); fond((.5, .5, .55), .35); [poser(n) for n in NOMS]; m = bpy.data.materials['cuit']; m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .42; surface((-3, -5, 8), (0, 0, 5), 2, 2, 330, (1, .95, .85)); surface((4, -3, 4), (0, 0, 5), 2, 2, 70, (.8, .9, 1)); sc = bpy.context.scene; sc.cycles.samples = 24; sc.render.resolution_x = sc.render.resolution_y = 760; sc.view_settings.view_transform = 'Standard'
    from mathutils import Vector
    for i, (p, q, f) in enumerate((((-.5, -1.55, 5.15), (-.05, -.4, 5.42), 50), ((0, -8.5, 3.2), (0, 0, 4.1), 40), ((.5, -3.0, 4.2), (0, -.2, 4.55), 46), ((-2.6, -1.3, 5.6), (-1.3, -.2, 5.52), 50))): ca = bpy.data.cameras.new('c'); ca.lens = f; oc = bpy.data.objects.new('c', ca); oc.location = p; oc.rotation_euler = (Vector(q)-Vector(p)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(oc); sc.camera = oc; sc.render.filepath = f"{os.environ.get('TMPDIR', '/tmp')}/cru{i}.png"; bpy.ops.render.render(write_still=True)
    sys.exit()
dedans.finir(NOMS, OUT, 'croix', SPP, t0, {n: (0, 60.4, 0, 0) for n in NOMS})

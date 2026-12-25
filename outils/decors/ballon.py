# Le voyage en ballon de Jules Verne : l'enveloppe de soie, son filet et son soleil d'or, la nacelle-bateau et sa chaudière, les roues, l'hélice ; puis ce qui peuple le ciel : les tours de l'an 2000, les dirigeables, les montgolfières, les oies
#   python ballon.py <dossier du décor> <échantillons> <dossier des matières> [leger|compte|peauballon] [=pièce …] [joindre]     Repère du jeu : y en haut, la proue vers +z
#   k (lu par le jeu) : 0 mat, 1 bois verni, 2 soie, 3 or et laiton, 4 fer, 5 laque, 6 ce qui brûle ou éclaire, 7 verre, 8 corde et osier, 9 fenêtre de ville, 10 soie à recolorer (montgolfières), 11 toile du dirigeable, 12 plume
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/epoque12.py').read().split("# ================================================================== la salle à manger")[0])
from glaise import Glaise, reduire
for n, c, k, t, e in (('toi', '#ffffff', 2, 'toileballon', 1), ('teal', '#1f8478', 2, None, 1), ('creme', '#efe4c8', 2, None, 1), ('or', '#dca33a', 3, None, 1), ('orr', '#c77f2a', 3, None, 1), ('cuiv', '#c4683c', 3, None, 1), ('acier', '#30343c', 4, None, 1), ('noirf', '#1a1b20', 4, None, 1), ('bva', '#ffffff', 1, 'veine', .9), ('bvb', '#a9886c', 1, 'veine', .8), ('bvc', '#6d4a34', 1, 'veine', .8),
    ('lteal', '#14706a', 5, None, 1), ('lrou', '#a81d20', 5, None, 1), ('lcre', '#f1e6cc', 5, None, 1), ('cord', '#c9ab74', 8, None, 1), ('osi', '#a87440', 8, None, 1), ('osj', '#7e5228', 8, None, 1), ('jute', '#b59a68', 0, None, 1), ('cuirb', '#6a3a1e', 5, None, 1), ('feu', '#ff9a38', 6, None, 1), ('lum', '#ffd894', 6, None, 1), ('vit', '#bcd4dc', 7, None, 1), ('emai', '#fbf8ee', 5, None, 1), ('aig', '#20242e', 0, None, 1),
    ('mer', '#2f7fa8', 5, None, 1), ('ter', '#c9a662', 5, None, 1), ('pie', '#efdfc6', 0, None, 1), ('pig', '#d9c4a4', 0, None, 1), ('pir', '#c08a62', 0, None, 1), ('vfe', '#4c5a68', 9, None, 1), ('vdg', '#7fc0b4', 5, None, 1), ('mgo', '#ffffff', 10, None, 1), ('dir', '#e9e2d2', 11, None, 1), ('dib', '#8c2a24', 5, None, 1), ('plb', '#efece4', 12, None, 1), ('plg', '#9c9488', 12, None, 1), ('pln', '#3a3632', 12, None, 1), ('bec', '#e8923a', 12, None, 1)): m_(n, c, k, t, e)
EY = 14.2; NL = .95
def rp(y):   # le profil de la toile (rayon à la hauteur relative y, de -6,6 à 6,6)
    a = math.acos(max(-1, min(1, y/6.6))); c = cos(a); r = sin(a); r *= (1+c*.42) if c < 0 else 1; return r*6.2+(.55*(1-(-c-.88)/.12) if c < -.88 and c > -1 else 0)
def pt(a, y, e=0., g=1.):   # un point de l'enveloppe : quatorze fuseaux gonflés entre leurs coutures
    r = max(1.02, rp(y)) if y < 0 else rp(y); b = g*.034*abs(sin(7*a))**.6*min(1, r/2.6); r = r*(1+b)+e; return (r*cos(a), EY+y, r*sin(a))
def envel():
    n = N_(14*12, 14*5); T = np.linspace(0, 1, N_(58, 26)); ys = [6.6*cos(.035+t*(pi*.93-.035)) for t in T]; A0 = np.linspace(0, TAU, n+1); uv = [[(a/TAU*7, 1-(t)) for a in A0] for t in T]
    NA([[pt(a, y) for a in A0] for y in ys], 'toi', uv=uv, vers='dehors')
    y0 = ys[-1]; r0 = math.hypot(*[pt(.0, y0, 0, 0)[i] for i in (0, 2)])   # la manche d'appendice, en plis, jusqu'au cercle de charge
    yB = EY-8.40; f = lambda a, t: (lambda r: (r*cos(a), EY+y0+(yB-EY-y0)*t, r*sin(a)))((r0+(1.24-r0)*t**1.5+.05*sin(a*14)*sin(pi*min(1, t*1.1)))); nm = N_(113, 43); NA([[f(a, t) for a in np.linspace(0, TAU, nm)] for t in np.linspace(0, 1, N_(12, 6))], 'teal', double=True)
    for t in (.30, .62): anneau((0, EY+y0+(yB-EY-y0)*t, 0), (1, 0, 0), (0, 0, 1), r0+(1.24-r0)*t**1.5+.02, .030, 'or', 48, 6)
    TO(0, yB-.10, 0, [(1.16, 0), (1.24, -.05), (1.36, -.03), (1.43, .03), (1.43, .13), (1.36, .19), (1.24, .20), (1.17, .15), (1.16, 0)], 'or', 56); [boule(1.43*cos(a), -1.43*sin(a), yB-.02, .040, 'orr', nu=9, nv=6) for a in np.arange(N_(28, 14))/N_(28, 14)*TAU]
    # le filet : les cordes en losanges, des nœuds, jusqu'à la grande ceinture
    K = N_(28, 14); yh, yb = 5.9, -1.55; Hy = np.linspace(yh, yb, N_(40, 18))
    for s in S2:
        for k in range(K): LI([pt(k/K*TAU+s*(yh-y)/(yh-yb)*TAU/K*5, y, .030) for y in Hy], .017, 'cord', 4, 1)
    TO(0, EY+6.30, 0, [(.0, .62), (.10, .60), (.16, .50), (.10, .40), (.20, .34), (.42, .30), (.95, .14), (1.42, -.08), (1.46, -.16), (1.40, -.20)], 'or', 40)
    LI([(0, EY+6.9, 0), (0, EY+7.7, 0)], .030, 'or', 6, 1); boule(0, 0, EY+7.75, .09, 'or', nu=12, nv=8)
    # la ceinture : un lambrequin de velours à festons, ses franges et ses glands d'or ; de là partent les suspentes
    y1 = -1.55; F = 28; g = lambda a, t, e=.05: pt(a, y1-t*(.62+.42*abs(cos(a*F/2))**.8), e+.03*sin(pi*t)+.03*t); n2 = N_(F*8, F*4); A2 = np.linspace(0, TAU, n2+1); NA([[g(a, t) for a in A2] for t in np.linspace(0, 1, N_(7, 4))], 'lrou', double=True); LI([g(a, 1, .07) for a in A2], .032, 'or', 5, 1); LI([g(a, .84, .062) for a in A2], .014, 'or', 4, 1)
    for y, r in ((y1+.02, .070), (y1-.10, .030)): LI([pt(a, y, .07) for a in np.linspace(0, TAU, N_(113, 57))], r, 'or', 6, 1)
    for k in range(F):
        a = k/F*TAU; q = g(a, 1, .08); TO(q[0], q[1]-.36, q[2], [(.0, .0), (.075, .0), (.070, .14), (.045, .22), (.060, .27), (.035, .33), (.0, .36)], 'or', 9)
        if not LEG: q = g(a, .42, .09); boule(q[0], -q[2], q[1], .055, 'or', nu=9, nv=6)
    for k in range(N_(28, 14)): a = (k+.5)/N_(28, 14)*TAU; LI([pt(a, y1-.12, .08), pt(a, -3.4, .10), (1.39*cos(a), yB+.06, 1.39*sin(a))], .013, 'cord', 4, 2)
def soleil():   # le grand soleil de bois doré, en relief sur la toile, face à la proue (son centre à l'origine, le devant vers +z)
    c = Glaise((-1.42, -.62, -1.42), (1.42, .20, 1.42), N_(.026, .046)); c.ell((0, .12, 0), (1.18, .30, 1.18), .02)
    c.ell((0, -.02, .42), (.86, .26, .42), .20)
    for q in S2: c.ell((q*.50, -.14, -.22), (.36, .22, .32), .22); c.meche([(q*.14, -.32, .30), (q*.38, -.33, .44), (q*.72, -.20, .30)], [.045, .062, .020], .08); c.ell((q*.38, -.22, .13), (.20, .13, .13), .05); c.meche([(q*.19, -.33, .10), (q*.38, -.37, .05), (q*.58, -.29, .10)], [.012, .022, .010], .02)
    for q in S2: c.meche([(q*.20, -.355, .055), (q*.38, -.385, .025), (q*.57, -.31, .06)], [.010, .016, .008], .015, 5, True)
    c.cone((0, -.24, .30), (0, -.42, -.10), .070, .100, .10); c.ell((0, -.44, -.13), (.115, .10, .085), .06); [c.ell((q*.105, -.36, -.15), (.065, .08, .055), .04) for q in S2]
    c.meche([(-.40, -.26, -.36), (-.18, -.35, -.43), (0, -.37, -.41), (.18, -.35, -.43), (.40, -.26, -.36)], [.018, .050, .042, .050, .018], .04); c.meche([(-.32, -.28, -.45), (0, -.36, -.54), (.32, -.28, -.45)], [.020, .062, .020], .05); c.meche([(-.43, -.27, -.37), (-.2, -.385, -.465), (0, -.405, -.47), (.2, -.385, -.465), (.43, -.27, -.37)], [.010, .013, .013, .013, .010], .012, 5, True)
    c.ell((0, -.24, -.76), (.20, .16, .14), .14); V, F = c.peau(2); V, F = reduire(V, F, N_(9000, 2400)); G.add(V, F, 'or', L=9)
    anneau((0, 0, .02), (1, 0, 0), (0, 1, 0), 1.24, .075, 'orr', 64, 8); [boule(1.24*cos(a), -.09, 1.24*sin(a), .045, 'or', nu=8, nv=5) for a in np.arange(N_(40, 20))/N_(40, 20)*TAU]
    cour = lambda r: -r*r/11.5   # la toile est ronde : les rayons l'épousent
    for k in range(24):
        a = k/24*TAU; u, v = np.array((cos(a), sin(a))), np.array((-sin(a), cos(a))); lg = 2.62 if k % 2 == 0 else 2.12; w0 = .155 if k % 2 == 0 else .125; T = np.linspace(0, 1, N_(16, 8)); on = (lambda t: 0) if k % 2 == 0 else (lambda t: .115*sin(t*pi*2.4)*(.3+t)); R = lambda t: 1.22+(lg-1.22)*t
        P = [[(lambda p: (p[0], p[1], cour(R(t))+.02+h))(u*R(t)+v*(on(t)+s*w0*(1-t)**.8)) for s, h in ((-1, 0), (0, .095*(1-t)+.012), (1, 0))] for t in T]; NA(P, 'or' if k % 2 == 0 else 'orr', double=True)
def nacelle():
    B_ = lambda z: 1.36*max(.0, 1-abs(z/3.58)**2.7)**.55; gun = lambda z: .02+.62*abs(z/3.4)**2.8; quille = lambda z: -.86+.80*abs(z/3.5)**3.2+(.12*max(0, z-2.6)); R_z = np.linspace(-3.5, 3.52, N_(49, 25))
    def hp(z, t, s, e=0.): b = B_(z); y = quille(z)+(gun(z)-quille(z))*t; x = b*max(0, 1-max(0, 1-t)**2.3)**.62+.04*(1-abs(z)/3.6); return (s*(x+e), y, z)
    with AT(0, NL, 0):
        for s in S2:   # la coque à clins : dix virures qui se chevauchent, les rivets de cuivre
            n = 10
            for i in range(n):
                m = 'lteal' if i == n-1 else 'lcre' if i == n-2 else ('bva', 'bvb')[i % 2]; t0, t1 = i/n, (i+1)/n+.012; NA([[hp(z, t0+(t1-t0)*q, s, e) for z in R_z] for q, e in ((-.03, -.01), (0, .032), (.5, .020), (1, .004))], m, double=True)
                if i > 1 and not LEG: [boule(*(lambda p: (p[0], -p[2], p[1]))(hp(z, t0+.018, s, .036)), .011, 'cuiv', nu=6, nv=4) for z in R_z[3:-3:2]]
            for t, r, m in ((.90, .028, 'or'), (.80, .018, 'or'), (1.0, .046, 'or')): LI([hp(z, t, s, .030) for z in R_z], r, m, 6, 1)
            for z in (-2.35, -1.55, .0, 1.5, 2.3):   # les rinceaux dorés de la préceinte
                for q in S2:
                    p = A_(*hp(z+q*.05, .952, s, .040)); volute(tuple(p+A_(0, 0, q*.17)), (0, 0, -q), (0, 1, 0), .068, 1.4, .013, 'or', q, 20); LI([tuple(p+A_(s*.004, -.012, 0)), tuple(p+A_(s*.010, .040, q*.10)), tuple(p+A_(s*.004, .0, q*.30)), tuple(p+A_(0, .024, q*.40))], [.016, .014, .010, .004], 'or', 5, 3)
                p = hp(z, .952, s, .050); boule(p[0], -p[2], p[1], .038, 'or', (.6, 1, 1), 10, 7)
        LI([(0, quille(z)-.03, z) for z in np.linspace(-3.45, 3.5, 25)], .055, 'bvc', 8, 1)
        # la proue : la grande volute sculptée et son étoile ; la poupe, sa lyre et son gouvernail
        LI([(0, -.10, 3.42), (0, .52, 3.62), (0, .98, 3.95), (0, 1.30, 4.02), (0, 1.44, 3.80), (0, 1.32, 3.60), (0, 1.17, 3.68), (0, 1.19, 3.82)], [.10, .13, .115, .095, .080, .065, .050, .035], 'or', 12, 7)
        for s in S2:
            LI([(s*.05, .10, 3.38), (s*.17, .55, 3.40), (s*.13, .95, 3.70), (s*.05, 1.10, 3.98)], [.030, .055, .040, .015], 'or', 8, 6); [G.add(*_f) if False else feuille((s*.06, -(3.46+.10*i), .30+.22*i), (s*.55, -.25, .55), .34-.03*i, .15, 'or') for i in range(4)]
            volute((s*.30, .62, 3.02), (0, 1, 0), (0, 0, 1), .20, 1.6, .030, 'or', 1, 30); LI([(s*.10, .52, 3.44), (s*.26, .66, 3.25), (s*.30, .82, 3.02)], [.04, .035, .030], 'or', 8, 5)
            LI([(s*.12, -.05, -3.40), (s*.30, .55, -3.52), (s*.42, 1.02, -3.66), (s*.24, 1.24, -3.74), (s*.12, 1.02, -3.70)], [.06, .07, .05, .035, .02], 'or', 9, 6)
        LI([(0, .30, 3.55), (0, .95, 4.35), (0, 1.30, 5.15)], [.060, .045, .026], 'bvb', 8, 4); boule(0, -5.18, 1.32, .060, 'or', nu=12, nv=8)
        for k in range(8): a = k/8*TAU; l = .24 if k % 2 == 0 else .14; NA([[(cos(a)*r*l+(-sin(a))*w, 1.32+sin(a)*r*l+cos(a)*w, 5.24+h) for w, h in ((-.030*(1-r), 0), (0, .03*(1-r)), (.030*(1-r), 0))] for r in (0, .5, 1)], 'or', double=True)
        NA([[(q*.022, y, -3.52-w*(.62-.10*abs(y+.25))) for w in (0, .5, 1)] for y in np.linspace(-.72, .28, 9) for q in (1,)], 'bvb', double=True); NA([[(-.022, y, -3.52-w*(.62-.10*abs(y+.25))) for w in (0, .5, 1)] for y in np.linspace(-.72, .28, 9)], 'bvb', double=True); LI([(0, -.75, -3.52), (0, .42, -3.52)], .040, 'or', 8, 1); LI([(0, .40, -3.52), (0, .72, -3.10), (0, .80, -2.55)], .030, 'bvc', 7, 4)
        # le pont, latte après latte, bordé de laiton
        for i in range(15):
            x0 = -1.26+i*.168; zf = [z for z in np.linspace(-3.3, 3.3, 60) if B_(z)*.965 > max(abs(x0), abs(x0+.16))]; zf and B(('bva', 'bvb', 'bva', 'bva')[i*7 % 4], x0+.004, x0+.162, -.075, -.018, zf[0], zf[-1], .006, .5)
        for s in S2: LI([(s*B_(z)*.97, -.012, z) for z in R_z[2:-2]], .022, 'or', 5, 1)
        # la lisse : des balustres tournés, la main courante cirée
        zb = [z for z in np.linspace(-3.0, 3.05, N_(29, 17))]; hr = lambda z: gun(z)+.60
        for s in S2:
            LI([(s*(B_(z)+.02), hr(z), z) for z in np.linspace(-3.28, 3.30, N_(41, 21))], .048, 'bvc', 8, 1); LI([(s*(B_(z)+.02), hr(z)-.055, z) for z in np.linspace(-3.28, 3.30, N_(41, 21))], .018, 'or', 5, 1)
            for z in zb: TO(s*(B_(z)+.015), gun(z), z, [(.030, 0), (.030, .04), (.014, .07), (.020, .14), (.034, .22), (.030, .29), (.013, .37), (.012, .43), (.026, .47), (.014, .50), (.022, .56)], 'or' if zb.index(z) % 4 == 0 else 'lcre', 9)
        # les suspentes de la nacelle, leurs moques, et les deux échelles de corde
        for s in S2:
            for z, a in ((-2.6, -.95), (-1.5, -.45), (.45, .12), (1.6, .55), (2.7, 1.0)): x = s*(B_(z)+.03); LI([(x, gun(z)+.60, z), (s*1.40*cos(a), EY-8.42-NL, 1.40*sin(a))], .018, 'cord', 5, 2); TO(x, gun(z)+.58, z, [(.0, 0), (.055, .03), (.062, .09), (.050, .16), (.0, .19)], 'bvc', 9)
            for d in S2: LI([(s*.60+d*.18, .02, .20), (s*.70+d*.17, EY-8.45-NL, .20)], .015, 'cord', 5, 2)
            for k in range(14): t = (k+.6)/14; LI([(s*(.60+.10*t)-.20, .02+(EY-8.47-NL)*t, .20), (s*(.60+.10*t)+.20, .02+(EY-8.47-NL)*t, .20)], .018, 'bvb', 6, 1)
            for z in (-2.0, -1.1, 1.05, 1.95):   # les sacs de lest
                x = s*(B_(z)+.17); y = gun(z)+.10; TO(x, y-.42, z, [(.0, 0), (.10, .01), (.145, .09), (.150, .20), (.115, .31), (.045, .37), (.055, .42), (.075, .46)], 'jute', 14); anneau((x, y-.05, z), (1, 0, 0), (0, 0, 1), .052, .012, 'cord', 12, 5); LI([(x, y-.03, z), (x-s*.08, gun(z)+.30, z), (x-s*.12, gun(z)+.60, z)], .010, 'cord', 4, 3)
        # l'habitacle et sa boussole ; la malle, le globe, la longue-vue, les cartes
        with AT(0, 0, 2.55): TO(0, -.02, 0, [(.20, 0), (.21, .05), (.13, .09), (.075, .20), (.065, .48), (.11, .60), (.20, .66), (.21, .76), (.19, .78)], 'bvc', 18); [anneau((0, y, 0), (1, 0, 0), (0, 0, 1), r, .014, 'or', 24, 6) for y, r in ((.05, .21), (.63, .15), (.76, .212))]; TO(0, .76, 0, [(.185, 0), (.183, .015), (.0, .018)], 'emai', 20); [cyl((0, .790, 0), (.15*cos(a), .786, .15*sin(a)), .006, 'aig', 4) for a in (.5, .5+pi)]; TO(0, .78, 0, [(.195, 0), (.17, .10), (.10, .17), (.0, .20)], 'vit', 18)
        with AT(-.78, -.02, .42, ry=.35):
            B('cuirb', -.36, .36, .03, .34, -.21, .21, .02); P = [(-.21, .34), (-.19, .43), (-.11, .49), (.0, .51), (.11, .49), (.19, .43), (.21, .34)]; NA([[(x, y, z) for z, y in P] for x in (-.365, .365)], 'cuirb', double=True); [G.add(gj([(x, y, z) for z, y in P]), [np.arange(len(P))[None]], 'cuirb', L=9) for x in (-.365, .365)]
            for x in (-.24, .24): NA([[(x+d, y+.006, z*1.03) for z, y in [(-.215, .02)]+P+[(.215, .02)]] for d in (-.03, .03)], 'bvb', double=True); B('or', x-.035, x+.035, .27, .35, .205, .235, .006)
            for x in S2:
                for z in S2: boule(x*.355, -z*.20, .05, .030, 'or', nu=8, nv=5); boule(x*.355, -z*.20, .33, .030, 'or', nu=8, nv=5)
            for i, (x, z, r) in enumerate(((-.10, .02, .03), (.0, -.06, .036), (.09, .05, .028))): cyl((x-.28, .54+.02*i, z), (x+.30, .54+.02*i, z+.04), r, 'emai', 10); anneau((x, .54+.02*i, z+.02), (0, 1, 0), (0, 0, 1), r+.003, .005, 'lrou', 12, 4)
        with AT(.86, -.02, .30):
            TO(0, 0, 0, [(.17, 0), (.17, .03), (.05, .06), (.03, .22), (.05, .30), (.02, .34)], 'or', 16); boule(0, 0, .56, .20, 'mer', nu=N_(26, 14), nv=N_(16, 9)); anneau((0, .56, 0), (cos(.4), sin(.4), 0), (-sin(.4), cos(.4), 0), .232, .012, 'or', 32, 6); anneau((0, .56, 0), (1, 0, 0), (0, 0, 1), .235, .016, 'bvc', 32, 6)
            g_ = np.random.default_rng(4)
            for _ in range(N_(11, 6)): d = g_.normal(size=3); d /= np.linalg.norm(d); boule(d[0]*.186, -d[2]*.186, .56+d[1]*.186, g_.uniform(.03, .07), 'ter', nu=9, nv=6)
        with AT(-.98, .60, 1.05):   # la longue-vue sur son étrier
            LI([(0, 0, 0), (0, .20, 0)], .020, 'or', 7, 1)
            with AT(0, .26, 0, ry=-1.35, rx=-.16): [cyl((0, 0, a), (0, 0, b), r, m, 14) for a, b, r, m in ((-.42, -.05, .034, 'or'), (-.10, .28, .044, 'cuirb'), (.24, .58, .054, 'or'), (.56, .62, .062, 'or'), (-.46, -.42, .040, 'noirf'), (-.12, -.08, .050, 'or'))]
        # la chaudière : les douves de bois cerclées de laiton, la porte du foyer, le dôme, les tuyaux, les cadrans
        with AT(0, .05, -1.35):
            Rb = .56; yb = .72; nd = 18
            for k in range(nd): a0, a1 = k/nd*TAU+.02, (k+1)/nd*TAU-.02; NA([[((Rb+e)*cos(a), yb+(Rb+e)*sin(a), z) for a, e in ((a0, -.02), (a0, .02), ((a0+a1)/2, .026), (a1, .02), (a1, -.02))] for z in np.linspace(-.88, .88, N_(7, 3))], 'bvb' if k % 2 else 'bvc', vers='dehors')
            for z in (-.86, -.43, 0, .43, .86): anneau((0, yb, z), (1, 0, 0), (0, 1, 0), Rb+.030, .030, 'or', 40, 7)
            for q, z in ((1, .88), (-1, -.88)):
                with AT(0, yb, z, ry=0 if q > 0 else pi): NA([[(r*cos(a), r*sin(a), h) for a in np.linspace(0, TAU, N_(37, 19))] for r, h in ((Rb, 0), (Rb*.98, .04), (Rb*.70, .10), (Rb*.35, .13), (.001, .14))], 'noirf', double=True); [boule(.50*cos(a), -.055, .50*sin(a), .020, 'or', nu=7, nv=5) for a in np.arange(N_(20, 10))/N_(20, 10)*TAU]
            with AT(0, yb-.06, .98):   # le foyer ouvert : la braise, la grille, la porte à charnières
                disque((0, 0, .02), (1, 0, 0), (0, 1, 0), .255, 'feu', 28); anneau((0, 0, .02), (1, 0, 0), (0, 1, 0), .27, .035, 'or', 32, 8); [cyl((x, -math.sqrt(max(0, .066-x*x)), .035), (x, math.sqrt(max(0, .066-x*x)), .035), .012, 'noirf', 6) for x in np.linspace(-.20, .20, 7)]
                with AT(-.30, 0, .02, ry=-2.05): NA([[(.27+r*cos(a), r*sin(a), h) for a in np.linspace(0, TAU, N_(33, 17))] for r, h in ((.27, -.01), (.27, .02), (.20, .035), (.001, .045))], 'acier', double=True); volute((.27, .02, .05), (1, 0, 0), (0, 1, 0), .13, 1.6, .016, 'or', 1, 24); cyl((.48, -.05, .05), (.48, .09, .05), .014, 'or', 7)
            TO(0, yb+Rb-.03, .10, [(.24, 0), (.22, .05), (.17, .08), (.17, .26), (.14, .36), (.06, .43), (.05, .50), (.0, .52)], 'or', 24); TO(0, yb+Rb+.46, .10, [(.018, 0), (.018, .12), (.045, .14), (.045, .26), (.030, .28), (.0, .30)], 'or', 12); LI([(0, yb+Rb+.60, .10), (.16, yb+Rb+.66, .16), (.20, yb+Rb+.40, .30)], .006, 'cord', 4, 4)
            TO(0, yb+Rb-.06, -.52, [(.24, 0), (.21, .08), (.155, .14), (.140, 1.0), (.140, 1.86), (.165, 1.90), (.165, 1.98), (.150, 2.02), (.20, 2.14), (.30, 2.30), (.32, 2.36), (.28, 2.40), (.20, 2.34), (.10, 2.2)], 'noirf', 24); [anneau((0, yb+Rb-.06+h, -.52), (1, 0, 0), (0, 0, 1), r, .022, 'or', 24, 6) for h, r in ((.14, .165), (1.0, .150), (1.94, .172), (2.33, .318))]
            for a in np.arange(12)/12*TAU: cyl((.15*cos(a), yb+Rb+1.90, -.52+.15*sin(a)), (.30*cos(a), yb+Rb+2.27, -.52+.30*sin(a)), .010, 'or', 5)
            for s in S2:
                LI([(s*.17, yb+Rb+.10, .10), (s*.42, yb+Rb+.12, .10), (s*.66, yb+.38, .10), (s*.70, yb-.10, .12), (s*.62, .02, .20)], .030, 'cuiv', 9, 6); [anneau((s*.695, y, .108), (1, 0, 0), (0, 0, 1), .034, .012, 'or', 12, 5) for y in (yb+.15, yb-.12)]
                LI([(s*.30, yb+.50, -.30), (s*.52, yb+.56, -.48), (s*.64, yb+.20, -.62), (s*.60, .02, -.66)], .020, 'cuiv', 7, 6); boule(s*.66, .40, yb+.02, .050, 'lrou', nu=9, nv=6); anneau((s*.76, yb+.02, -.40), (0, 1, 0), (0, 0, 1), .075, .013, 'lrou', 18, 5); cyl((s*.62, yb+.02, -.40), (s*.77, yb+.02, -.40), .012, 'or', 6)
                with AT(s*.27, yb+Rb+.17, .66, ry=s*.18, rx=-.22):   # les manomètres
                    cyl((0, -.22, -.03), (0, -.10, -.02), .016, 'cuiv', 7); cyl((0, 0, -.05), (0, 0, .0), .125, 'or', 26); disque((0, 0, .002), (1, 0, 0), (0, 1, 0), .108, 'emai', 24); anneau((0, 0, .004), (1, 0, 0), (0, 1, 0), .118, .016, 'or', 26, 6); [cyl((.080*cos(a), .080*sin(a), .004), (.098*cos(a), .098*sin(a), .004), .0035, 'aig', 4) for a in np.linspace(-.7, pi+.7, 11)]; LI([(-.02*cos(1.1+s), -.02*sin(1.1+s), .010), (.075*cos(1.1+s), .075*sin(1.1+s), .010)], [.006, .002], 'lrou', 4, 1)
            B('bvc', -.62, .62, -.07, .02, -.95, .95, .02); [NA([[(s*x, y, z+d) for x, y in ((.60, .0), (.58, .22), (.44, .38), (.30, .30), (.18, .22))] for d in (-.05, .05)], 'noirf', double=True) for s in S2 for z in (-.62, .62)]
            [boule(.55+.02*sin(i*3), -.05-.13*(i % 3)+.02, .02+.04*(i//6), .055, 'noirf', (1.1, .9, .7), 7, 5) for i in range(0)]
        LI([(0, -.02, 3.0), (0, 1.0, 3.0), (0, 3.25, 3.0)], [.045, .036, .026], 'bvc', 8, 1); boule(0, -3.0, 3.30, .060, 'or', nu=12, nv=8); [anneau((0, y, 3.0), (1, 0, 0), (0, 0, 1), .048, .012, 'or', 12, 5) for y in (.25, 1.6, 2.15)]
        for s in S2:   # les potences des lanternes, l'essieu
            z = 2.6 if s > 0 else -2.4; LI([(s*B_(z), .55, z), (s*(B_(z)+.10), 1.25, z), (s*(B_(z)+.02), 1.92, z), (s*(B_(z)+.22), 2.06, z), (s*(B_(z)+.36), 1.98, z)], .020, 'noirf', 7, 6)
        cyl((-1.52, .2, .6), (1.52, .2, .6), .050, 'acier', 10); [TO(s*1.30, .02, .6, [(.0, 0), (.12, .0), (.10, .10), (.10, .28), (.12, .36), (.0, .36)], 'or', 12) for s in S2]
def roue():   # une grande roue (axe x, le centre à l'origine) : le bandage, la jante laquée, les rais tournés, le moyeu
    R = 1.05; n = N_(48, 24); A3 = np.linspace(0, TAU, n+1); NA([[(x, r*cos(a), r*sin(a)) for x, r in ((-.055, R-.02), (-.060, R+.04), (.060, R+.04), (.055, R-.02), (-.055, R-.02))] for a in A3], 'acier', vers='dehors'); NA([[(x, r*cos(a), r*sin(a)) for x, r in ((-.048, R-.16), (-.056, R-.13), (-.056, R-.02), (.056, R-.02), (.056, R-.13), (.048, R-.16), (-.048, R-.16))] for a in A3], 'lrou', double=True)
    for s in S2: LI([(s*.058, (R-.075)*cos(a), (R-.075)*sin(a)) for a in A3], .012, 'or', 5, 1)
    for k in range(14):
        a = k/14*TAU; u = A_(0, cos(a), sin(a)); T = [(.13, .040), (.20, .046), (.26, .030), (.34, .024), (.42, .034), (.48, .026), (.70, .024), (.82, .034), (.90, .040)]; TU([tuple(u*r) for r, _ in T], [q for _, q in T], 'lrou', 8); anneau(tuple(u*.42), (1, 0, 0), tuple(np.cross((1, 0, 0), u)), .036, .008, 'or', 10, 4); boule(0, -sin(a)*(R-.075), cos(a)*(R-.075), .030, 'or', (2.1, 1, 1), 7, 5)
    cyl((-.12, 0, 0), (.12, 0, 0), .150, 'lrou', 20); [cyl((s*.10, 0, 0), (s*.17, 0, 0), .110, 'or', 20, .075) for s in S2]; [anneau((s*.118, 0, 0), (0, 1, 0), (0, 0, 1), .150, .018, 'or', 24, 6) for s in S2]; [boule(s*.19, 0, 0, .070, 'or', nu=12, nv=8) for s in S2]
def helice():   # trois pales de noyer verni, gansées de laiton (axe z)
    for k in range(3):
        with AT(rz=k/3*TAU):
            T = np.linspace(0, 1, N_(13, 7)); f = lambda t, u, h: (u*(.06+.13*sin(pi*min(1, t*1.02+.08))**.7)*(1-.0*t), .10+1.05*t, u*.13*(1-t*.75)+h*(1-t*.6)); NA([[f(t, u, h) for u, h in ((-1, 0), (0, .035), (1, 0), (0, -.030), (-1, 0))] for t in T], 'bva', vers='dehors'); LI([f(t, -1, 0) for t in T[5 if not LEG else 2:]], .014, 'or', 5, 1)
    with AT(rx=pi/2): TO(0, -.14, 0, [(.0, 0), (.13, .0), (.15, .06), (.15, .20), (.12, .27), (.05, .36), (.0, .38)], 'or', 20)
def volant():   # le volant de la machine (axe x)
    anneau((0, 0, 0), (0, 1, 0), (0, 0, 1), .42, .045, 'noirf', 40, 9); anneau((.0, 0, 0), (0, 1, 0), (0, 0, 1), .365, .012, 'or', 36, 5); cyl((-.09, 0, 0), (.09, 0, 0), .075, 'or', 16)
    for k in range(6): a = k/6*TAU; LI([(0, .06*cos(a), .06*sin(a)), (0, .22*cos(a+.28), .22*sin(a+.28)), (0, .39*cos(a), .39*sin(a))], [.030, .020, .026], 'noirf', 7, 4)
def lanterne():   # suspendue à l'origine
    anneau((0, -.05, 0), (1, 0, 0), (0, 1, 0), .045, .010, 'or', 16, 5); TO(0, -.30, 0, [(.165, 0), (.175, .03), (.11, .10), (.075, .13), (.085, .16), (.03, .21), (.0, .22)], 'or', 6); TO(0, -.71, 0, [(.0, -.05), (.03, -.04), (.05, 0), (.15, .02), (.155, .05), (.13, .07)], 'or', 6)
    for k in range(6): a = k/6*TAU; cyl((.135*cos(a), -.64, .135*sin(a)), (.155*cos(a), -.30, .155*sin(a)), .011, 'or', 5)
    TO(0, -.62, 0, [(.045, 0), (.050, .08), (.040, .10), (.012, .11)], 'emai', 10); boule(0, 0, -.45, .036, 'feu', (1, 1, 1.9), 9, 7); NA([[(r*cos(a), y, r*sin(a)) for a in np.linspace(0, TAU, 7)] for y, r in ((-.63, .122), (-.31, .142))], 'lum', double=True)
# ------------------------------------------------------------------ les tours de l'an 2000, telles que Jules Verne les a rêvées : la pierre blonde de la Belle Époque montée à cent mètres (demi-largeur 7 à la base)
SOUS = lambda y: N_(3, 4) if y < 15 else 0   # (les premiers étages sont toujours sous les nuages)
def Bf(m, x0, x1, y0, y1, z0, z1, *_):   # l'allégée : le devant, les côtés, le dessus et le dessous, sans chanfrein
    for q in (((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)), ((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1)), ((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)))+((((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0)), ((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1))) if x1-x0 > .8 else ()): G.add(gj(q), [np.arange(4)[None]], m, L=9)
def etage(r, y, h, rez=1, coul='pie'):   # un étage de tour : quatre faces de travées, des pilastres, des allèges sculptées
    b_ = Bf if LEG else B; n = max(3, int(round(r*2/2.1))); w = (r*2-1.6)/n
    for q in range(4):
        with AT(ry=q*pi/2):
            for i in range(n):
                x = -r+.8+w*(i+.5); a, b = x-w*.30, x+w*.30; b_('vfe', a, b, y+.55, y+h-.45, r-.30, r-.26, .003, 9); b_('pig', x-.035, x+.035, y+.55, y+h-.45, r-.26, r-.16, .003, 9)
                if not LEG: b_('or', a, b, y+h*.56, y+h*.56+.09, r-.26, r-.14, .003, 9); NA([[(x+(a-x)*.8, y+.42, r-.02), (x, y+.42, r+.05), (x+(b-x)*.8, y+.42, r-.02)], [(x+(a-x)*.5, y+.10, r-.02), (x, y+.10, r+.02), (x+(b-x)*.5, y+.10, r-.02)]], 'vdg' if (i+int(y)) % 3 == 0 else 'pir', double=True)
                b_(coul, a-.02, b+.02, y, y+.55, r-.30, r-.06, .02, 9)
            for i in range(n+1): x = -r+.8+w*i; b_(coul, x-w*.20, x+w*.20, y, y+h, r-.32, r+.10, .05, 9)
            b_(coul, -r+.05, r-.05, y+h-.45, y+h, r-.34, r-.03, .03, 9)
def coins(r, y0, y1, m='pie'):
    for a in S2:
        for b in S2: B(m, a*r-.85, a*r+.25*a*0+.85, y0, y1, b*r-.85, b*r+.85, .22, 6)
def couronne_(r, y, s=1.):   # la corniche d'un retrait, ses consoles, ses acrotères dorés, ses statues ailées aux angles
    for e, h0, h1, m in ((.15, 0, .5, 'pie'), (.55, .5, .8, 'pig'), (.75, .8, 1.3, 'pie'), (.45, 1.3, 1.5, 'or')): B(m, -r-e, r+e, y+h0, y+h1, -r-e, r+e, .08, 5)
    for q in range(4):
        with AT(ry=q*pi/2):
            for x in np.linspace(-r+.5, r-.5, N_(max(4, int(r*1.6)), max(3, int(r*.7)))): B('pie', x-.16, x+.16, y-.35, y+.75, r, r+.55, .05, 9)
            NA([[(cos(a)*u*1.5*s, y+1.5+sin(a)*u*1.9*s, r+.25-.1*u) for a in np.linspace(0, pi, N_(13, 7))] for u in (.15, .6, 1)], 'or', double=True)
            with AT(r+.2, y+1.5, r+.2, ry=pi/4): TO(0, 0, 0, [(.55*s, 0), (.5*s, .3*s), (.36*s, .6*s), (.44*s, 1.5*s), (.34*s, 2.3*s), (.18*s, 2.7*s), (.24*s, 3.0*s), (.0, 3.35*s)], 'or', 10); [NA([[(e_*s*(.2+1.0*u), (2.4+1.3*sin(u*1.9)-v*(1.5-.4*u))*s, -.1*s-.5*s*u) for v in (0, .5, 1)] for u in np.linspace(0, 1, 5)], 'or', double=True) for e_ in S2]
def toura():   # la tour au dôme de verre vert d'eau
    y = 14.; r = 7.
    for r, y1 in ((7., 52.), (5.9, 72.), (4.6, 84.)):
        n = int(round((y1-y)/3.4)); h = (y1-y)/n; [etage(r, y+i*h, h) for i in range(SOUS(y), n)]; coins(r, y, y1); couronne_(r, y1, r/7*1.0); y = y1+1.5
    TO(0, y, 0, [(4.2, 0), (4.2, .8), (3.9, 1.), (3.9, 1.3)], 'pie', 32)
    for k in range(N_(16, 10)): a = k/N_(16, 10)*TAU; cyl((3.55*cos(a), y+1.2, 3.55*sin(a)), (3.55*cos(a), y+5.0, 3.55*sin(a)), .26, 'pie', 9); NA([[((3.0)*cos(a+d), y+q, 3.0*sin(a+d)) for d in (.06, .32)] for q in (1.6, 4.6)], 'vfe', double=True)
    TO(0, y+5., 0, [(3.7, 0), (4.0, .2), (4.0, .6), (3.7, .8), (3.5, .9)], 'pie', 32); D9 = [(3.5*cos(t)**.9, 5.9+4.2*sin(t)) for t in np.linspace(0, 1.38, N_(12, 7))]; TO(0, y, 0, D9, 'vdg', N_(32, 28))
    for k in range(16): a = k/16*TAU; LI([(r_*cos(a)*1.012, y+h_, r_*sin(a)*1.012) for r_, h_ in D9], .10, 'or', 5, 1)
    TO(0, y+9.9, 0, [(.95, 0), (1.0, .3), (.7, .5), (.7, 1.9), (.95, 2.1), (.6, 2.6), (.18, 3.6), (.10, 6.2), (.0, 7.4)], 'or', 14); [boule(.62*cos(a), -.62*sin(a), y+11.2, .20, 'lum', nu=7, nv=5) for a in np.arange(6)/6*TAU]
def tourb():   # la tour à la flèche d'or : les éventails d'arcs, l'horloge, les terrasses
    y = 14.; r = 7.
    for r, y1 in ((7., 44.), (6.2, 60.), (5.2, 74.), (4.0, 82.)):
        n = int(round((y1-y)/3.4)); h = (y1-y)/n; [etage(r, y+i*h, h, coul='pie' if r > 5 else 'pig') for i in range(SOUS(y), n)]; coins(r, y, y1, 'pir' if r < 6.5 else 'pie'); couronne_(r, y1, r/7*.85); y = y1+1.5
    for q in range(4):
        with AT(ry=q*pi/2):   # la grande horloge de chaque face
            with AT(0, 66.5, 5.35): cyl((0, 0, -.2), (0, 0, .25), 2.0, 'or', 36); disque((0, 0, .27), (1, 0, 0), (0, 1, 0), 1.75, 'lum', 32); [cyl((1.35*cos(a), 1.35*sin(a), .3), (1.62*cos(a), 1.62*sin(a), .3), .05, 'aig', 4) for a in np.arange(12)/12*TAU]; [cyl((0, 0, .34), (l*cos(a), l*sin(a), .34), .07, 'aig', 5, .03) for l, a in ((1.4, 1.2), (.95, 2.9))]
            H = lambda i: 3.9*(1-i/6.2)**1.0
            for i in range(5):   # les éventails d'arcs qui montent, un soleil après l'autre
                w = H(i); yb = y+i*2.5; NA([[(u*w*cos(a), yb+u*(3.3-.15*i)*sin(a), w*(1-.12*u)+.05-.0*a) for a in np.linspace(0, pi, N_(17, 9))] for u in (.62, .84, 1.)], 'or', double=True); NA([[(u*w*cos(a), yb+u*(3.3-.15*i)*sin(a), w*.96-.04) for a in np.linspace(0, pi, N_(17, 9))] for u in (.02, .62)], 'pig', double=True)
                for a in np.linspace(.35, pi-.35, 5): NA([[(w*cos(a+d*u*.8)*(.28+.30*u), yb+(3.3-.15*i)*sin(a+d*u*.8)*(.28+.30*u), w*.97+.03) for d in (-.16, .16)] for u in (0, 1)], 'vfe', double=True)
    for i in range(5): w = 3.9*(1-i/6.2)*.97; B('pig', -w, w, y+i*2.5-.2, y+i*2.5+2.7, -w, w, .05, 5)
    TO(0, y+12.2, 0, [(1.0, 0), (.95, .8), (.55, 2.2), (.40, 3.2), (.44, 3.4), (.22, 5.5), (.10, 9.), (.0, 12.)], 'or', 12); [anneau((0, y+12.2+h, 0), (1, 0, 0), (0, 0, 1), r_, .10, 'or', 16, 6) for h, r_ in ((.8, 1.05), (3.3, .50), (5.5, .30))]
# ------------------------------------------------------------------ le dirigeable (28 m, la proue vers +z)
def dirigeable():
    R = 4.1; L = 14.; pf = lambda t: R*math.sin(pi*t**.80)**.62 if 0 < t < 1 else 0.; zt = lambda t: L-2*L*t; n = 16; m = N_(n*4, n*2); T = np.linspace(.004, .996, N_(41, 21)); P = lambda t, a, e=0.: (lambda r: (r*cos(a), r*sin(a), zt(t)))(pf(t)*(1+.018*abs(sin(a*n/2))**.7)+e); Am = np.linspace(0, TAU, m+1)
    NA([[P(t, a) for a in Am] for t in T], 'dir', vers='dehors', uv=[[(a/TAU, t) for a in Am] for t in T])
    for k in range(n): a = k/n*TAU; LI([P(t, a, .02) for t in np.linspace(.02, .98, N_(30, 14))], .045, 'or', 4, 1)
    for t in np.linspace(.12, .88, N_(9, 5)): LI([P(t, a, .015) for a in Am], .030, 'pig', 4, 1)
    for t, m_1 in ((.30, 'dib'), (.335, 'dib'), (.70, 'dib')): NA([[P(t+d, a, .035) for a in Am] for d in (0, .016)], m_1, double=True)
    with AT(0, 0, L-.35, rx=pi/2): TO(0, 0, 0, [(1.75, -.72), (1.5, -.42), (1.0, -.10), (.45, .16), (.16, .5), (.08, 1.6), (.0, 1.9)], 'or', 24)
    for k in range(4):   # l'empennage : la membrure, la toile, la gouverne
        with AT(rz=k*pi/2): F9 = lambda u, v: (.0, 1.6+u*(3.4-.5*v)+(1-u)*(1.5*(1-v)), -L+1.0+v*6.0*(1-.35*u)+u*.3); [NA([[(e*(1-u*.7)*(1-(2*v-1)**4*.9),)+F9(u, v)[1:] for v in np.linspace(0, 1, 9)] for u in np.linspace(0, 1, 6)], 'dir' if e > 0 else 'dir', double=True) for e in (.14, -.14)]; LI([F9(1, v) for v in np.linspace(0, 1, 9)], .07, 'dib', 5, 1); [LI([F9(u, v) for u in np.linspace(0, 1, 5)], .16*(1-abs(v-.5))+.02, 'dib', 5, 1) for v in (0, .33, .66)]
    with AT(0, -R-.72, 1.5):   # la nacelle : le salon vitré, la galerie de promenade, la timonerie
        prof = lambda z: 1.05*max(0, 1-abs(z/5.4)**3.2)**.5; Zg = np.linspace(-5.3, 5.3, N_(37, 19))
        for s in S2:
            for (y0, y1, m, e) in ((-1.0, -.35, 'bva', 0), (-.35, .42, 'lum', -.05), (.42, .95, 'bva', 0)): NA([[(s*(prof(z)*(1-.28*max(0, -.35-y)/.65)+e), y, z) for z in Zg] for y in (y0, y1)], m, double=True)
            for z in np.arange(-4.6, 4.7, .62): x = s*(prof(z)+.02); cyl((x, -.38, z), (x, .45, z), .055, 'or', 6)
            for y, r in ((-.36, .055), (.44, .055), (-1.0, .04), (.93, .05)): LI([(s*(prof(z)*(1-.28*max(0, -.35-y)/.65)+.03), y, z) for z in Zg], r, 'or', 5, 1)
            LI([(s*(prof(z)+.62), -.10, z) for z in np.linspace(-3.6, 3.6, 13)], .035, 'or', 5, 1); NA([[(s*(prof(z)+d), -.62, z) for d in (-.05, .66)] for z in np.linspace(-3.6, 3.6, 13)], 'bvb', double=True)
            for z in np.linspace(-3.5, 3.5, N_(17, 9)): cyl((s*(prof(z)+.62), -.62, z), (s*(prof(z)+.62), -.10, z), .022, 'or', 5)
            for z in (-3.6, -1.2, 1.2, 3.6): LI([(s*prof(z), .9, z), (s*1.5, 1.6, z), (s*2.0, 2.2, z*1.05)], .045, 'acier', 5, 3)
        NA([[(q*prof(z)*.72, -1.0-.10*(1-q*q), z) for q in np.linspace(-1, 1, 5)] for z in Zg], 'bvb', double=True)
        for z in (-3.0, 0, 3.0): boule(0, -z, -1.22, .13, 'lum', nu=9, nv=6)
    for s in S2:   # les moteurs, sur leurs bras
        for z in (4.2, -4.6): LI([(s*2.9, -2.7, z), (s*4.5, -3.6, z)], .12, 'acier', 7, 1); LI([(s*3.9, -.8, z), (s*4.5, -3.4, z)], .06, 'acier', 5, 1); (lambda c: [cyl((c[0], c[1], z-1.1), (c[0], c[1], z+.9), .48, 'dib', 16, .34), cyl((c[0], c[1], z+.88), (c[0], c[1], z+1.0), .36, 'or', 16), boule(c[0], -(z-1.15), c[1], .20, 'or', nu=10, nv=6)])((s*4.6, -3.7))
def montg():   # une montgolfière (unité : comme l'ancienne, rayon 1,25) ; ses couleurs sont choisies dans le jeu
    n = 20; m = N_(n*5, n*2); pr = [(.34+.93*math.sin(u*pi/2)**1.25, -.42+1.42*u) for u in np.linspace(0, 1, N_(12, 6))]+[(max(.02, 1.27*cos(a)), 1+1.36*sin(a)) for a in np.linspace(0, pi/2*.99, N_(16, 8))[1:]]; Am = np.linspace(0, TAU, m+1)
    NA([[((r*(1+.045*abs(sin(a*n/2))**.65))*cos(a), y, (r*(1+.045*abs(sin(a*n/2))**.65))*sin(a)) for a in Am] for r, y in pr], 'mgo', double=True, uv=[[(a/TAU*n, (y+.42)/2.78) for a in Am] for r, y in pr])
    for k in range(n if not LEG else 10): a = k/(n if not LEG else 10)*TAU; LI([(r*1.004*cos(a), y, r*1.004*sin(a)) for r, y in pr[::2]], .0065, 'or', 3, 1)
    NA([[(lambda r: (r*cos(a), -.42-.17*t*(1+.35*abs(cos(a*10))), r*sin(a)))(.345+.02*t) for a in np.linspace(0, TAU, N_(81, 41))] for t in (0, .5, 1)], 'mgo', double=True, uv=[[(a/TAU*n, .02) for a in np.linspace(0, TAU, N_(81, 41))] for t in (0, .5, 1)])
    for k in range(8): a = k/8*TAU; cyl((.34*cos(a), -.42, .34*sin(a)), (.21*cos(a), -.98, .21*sin(a)), .005, 'cord', 4)
    TO(0, -1.30, 0, [(.0, .01), (.185, .0), (.20, .03), (.228, .30), (.250, .325), (.232, .345), (.205, .32), (.185, .06), (.0, .05)], 'osi', 20)
    for y, r in ((-1.24, .208), (-1.16, .216), (-1.08, .224)): anneau((0, y, 0), (1, 0, 0), (0, 0, 1), r, .010, 'osj', 24, 5)
    for k in range(6): a = k/6*TAU+.3; TO(.255*cos(a), -1.24, .255*sin(a), [(.0, 0), (.032, .02), (.030, .08), (.0, .11)], 'jute', 7)
    TO(0, -.90, 0, [(.05, 0), (.065, .03), (.060, .07), (.035, .08)], 'cuiv', 10); [cyl((.05*cos(a), -.89, .05*sin(a)), (.21*cos(a), -.97, .21*sin(a)), .005, 'acier', 4) for a in (.4, 2.5, 4.6)]
    for q in S2: boule(q*.09, -.02, -.90, .045, 'aig', nu=9, nv=6); boule(q*.09, -.02, -1.0, .062, ('lrou', 'lteal')[q > 0], (1, .8, 1.3), 9, 6)   # deux petits voyageurs
def oie():   # une oie sauvage en vol, le bec vers +z, 1,7 m d'envergure ; les ailes battent dans le jeu (selon |x|)
    c = Glaise((-.12, -.62, -.13), (.12, .52, .16), N_(.0085, .014)); c.ell((0, .06, 0), (.075, .25, .080), .03); c.cone((0, -.14, .015), (0, -.42, .040), .048, .026, .04); c.ell((0, -.46, .046), (.028, .050, .031), .02); c.cone((0, .22, .01), (0, .42, .022), .045, .014, .04); V, F = c.peau(2); V, F = reduire(V, F, N_(1500, 420)); Z = V[F].mean(1); [G.add(V, F[k], m, L=9) for k, m in ((Z[:, 1] < -.30, 'pln'), ((Z[:, 1] >= -.30) & (Z[:, 2] < -.01), 'plb'), ((Z[:, 1] >= -.30) & (Z[:, 2] >= -.01), 'plg')) if k.any()]
    TU([(0, .043, .49), (0, .036, .54), (0, .028, .575)], [.018, .012, .003], 'bec', 7)
    for i in range(7): a = (i-3)*.13; NA([[(sin(a)*l+w*cos(a), .02-.004*abs(i-3), -.36-cos(a)*l) for w in (-.018, .018)] for l in (0, .16)], 'pln' if i % 6 else 'plb', double=True)
    for s in S2:
        fo = lambda u, v: (s*(.05+.80*u), .045+.05*sin(pi*min(1, u*1.3))-.03*v*v, .14-.10*u-.10*u*u-v*(.27-.10*u)); NA([[fo(u, v) for v in np.linspace(0, .55, 4)] for u in np.linspace(0, 1, 11)], 'plg', double=True)
        for i in range(N_(18, 10)):   # les rémiges, l'une après l'autre
            u = (i+.5)/N_(18, 10); p = A_(*fo(u, .42)); d = A_(s*(.05+.75*max(0, u-.45)**1.2), 0, -1.); d /= np.linalg.norm(d); l = .20+.10*max(0, u-.5); w = .026 if not LEG else .045; q = A_(-d[2], 0, d[0])*w; NA([[tuple(p-q), tuple(p+A_(0, .006, 0)), tuple(p+q)], [tuple(p+d*l*.8-q*.8), tuple(p+d*l*.8+A_(0, .002, 0)), tuple(p+d*l*.8+q*.8)], [tuple(p+d*l),]*3], 'pln' if u > .45 or i % 2 else 'plg', double=True)
# ------------------------------------------------------------------ la soie peinte : un fuseau vert d'eau, un fuseau crème, leurs ors (le motif fait deux fuseaux ; quatorze en tout)
def peauballon():
    W, H = 1024, 2048; ss = 2; im = Image.new('RGB', (W*ss, H*ss), '#1f8478'); d = ImageDraw.Draw(im); hm = Image.new('L', (W, H), 128); w, h = W*ss, H*ss; OR, OF, CR, TE, RO = '#d9a441', '#a8701f', '#efe4c8', '#1f8478', '#a81d20'
    d.rectangle((w//2, 0, w, h), fill=CR); yy = lambda v: v*h
    def spir(cx, cy, r, s, sv, c, e, tr=1.5):
        P = [(cx+s*r*(1-t)**1.1*cos(t*tr*TAU), cy+sv*r*(1-t)**1.1*sin(t*tr*TAU)*.62) for t in np.linspace(0, .93, 60)]; d.line(P, fill=c, width=int(e*ss), joint='curve'); d.ellipse((P[-1][0]-e*1.3*ss, P[-1][1]-e*.9*ss, P[-1][0]+e*1.3*ss, P[-1][1]+e*.9*ss), fill=c)
    def feu_(x, y, a, l, la, c): d.polygon([(x+cos(a)*l*t*ss-sin(a)*la*sin(pi*t)**.8*s*ss, y+(sin(a)*l*t+cos(a)*la*sin(pi*t)**.8*s)*ss*.62) for s, T in ((1, np.linspace(0, 1, 14)), (-1, np.linspace(1, 0, 14))) for t in T], fill=c)
    def etoile(x, y, r, c, n=8, k=.38): d.polygon([(x+r*ss*(1 if i % 2 == 0 else k)*cos(i/n*pi-pi/2), y+r*ss*.62*(1 if i % 2 == 0 else k)*sin(i/n*pi-pi/2)) for i in range(2*n)], fill=c)
    for g, (cx, c1, c2) in enumerate(((w*.25, OR, '#f2d694'), (w*.75, TE, OR))):   # l'axe de chaque fuseau : palmettes, rinceaux, étoiles
        for i, v in enumerate(np.arange(.10, .52, .105)):
            y = yy(v); e = 5+2.0*sin(pi*v/.6)
            for s in S2: spir(cx+s*92*ss, y, 74*ss, s, 1, c1, e); spir(cx+s*70*ss, y+.050*h, 46*ss, -s, 1, c1, e*.8); [feu_(cx, y-.012*h, -pi/2+s*b, 62-abs(b)*22, 11, c1 if j % 2 else c2) for j, b in enumerate((.0, .5, 1.0, 1.45))]; feu_(cx+s*20*ss, y+.018*h, pi/2-s*.7, 66, 12, c2)
            d.ellipse((cx-13*ss, y-20*ss, cx+13*ss, y-2*ss), fill=RO); etoile(cx, y+.052*h, 24, c2)
    for y0, y1, c in ((.572, .588, OR), (.592, .664, '#12574f'), (.668, .684, OR)): d.rectangle((0, yy(y0), w, yy(y1)), fill=c)   # la frise de l'équateur : les signes du voyage
    for i in range(8): x = (i+.5)/8*w; (etoile(x, yy(.628), 44, OR, 8, .42), d.ellipse((x-15*ss, yy(.628)-10*ss, x+15*ss, yy(.628)+10*ss), fill='#f7e3a8')) if i % 2 else (d.ellipse((x-34*ss, yy(.628)-24*ss, x+34*ss, yy(.628)+24*ss), fill='#f2d694'), d.ellipse((x-14*ss, yy(.628)-26*ss, x+46*ss, yy(.628)+20*ss), fill='#12574f'))
    for y0, c in ((.045, OR), (.064, RO), (.80, OR), (.86, RO), (.92, OR)): d.rectangle((0, yy(y0), w, yy(y0+.009)), fill=c)
    for i in range(12): [feu_((i+.5)/12*w, yy(.735), pi/2+b, 86, 13, OR if i % 2 else '#f2d694') for b in (-.35, 0, .35)]
    for x in (0, w//2, w): d.rectangle((x-9*ss, 0, x+9*ss, h), fill=OR); d.line((x, 0, x, h), fill=OF, width=3*ss)
    im = im.resize((W, H), 1); a = np.array(im).astype('f4')/255; g = np.random.default_rng(2); tu = lambda f, fy: np.array(Image.fromarray(np.pad(g.random((fy, f)), 2, mode='wrap').astype('f4')).resize(((f+4)*W//f, (fy+4)*H//fy), 3))[2*H//fy:2*H//fy+H, 2*W//f:2*W//f+W]
    fil = tu(256, 64)*.5+tu(32, 512)*.5; pl = tu(8, 32)*.6+tu(16, 128)*.4; a *= (.90+.10*fil+.12*(pl-.5))[..., None]; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).save(f'{MAT_}/toileballon.webp', quality=84, method=6)
    y, x = np.mgrid[0:H, 0:W]; cx = np.minimum(x % (W//2), W//2-x % (W//2)); h_ = -np.exp(-cx/7.)*5+1.2*np.exp(-((cx-14)/3.)**2)*((y//7) % 2)+pl*7*np.exp(-cx/160.)+fil*.7; lo = np.array(im.convert('L')).astype('f4')/255; h_ -= np.exp(-((y % 128)/2.5))*2.2; gx, gy = np.roll(h_, 1, 1)-np.roll(h_, -1, 1), np.roll(h_, 1, 0)-np.roll(h_, -1, 0); M = np.stack([gx*.35, -gy*.35, np.ones_like(h_)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray(((M*.5+.5)*255).astype('u1')).resize((512, 1024), 1).save(f'{MAT_}/toileballon_n.webp', quality=86, method=6)
if 'peauballon' in sys.argv: peauballon(); sys.exit()
OBJ = [('envel', envel), ('soleil', soleil), ('nacelle', nacelle), ('roue', roue), ('helice', helice), ('volant', volant), ('lanterne', lanterne), ('toura', toura), ('tourb', tourb), ('dirigeable', dirigeable), ('montg', montg), ('oie', oie)]; SOL = OBJ[:7]
if __name__ == '__main__':
    PA = [a[1:] for a in sys.argv if a.startswith('=')]; os.makedirs(OUT, exist_ok=True); TMP = lambda n: f"{OUT}/ba-{n}{'-l' if LEG else ''}.pkl"
    if 'joindre' in sys.argv:
        for f, L in (('ballon', OBJ[:7]), ('voyage', OBJ[7:])): D0 = {n: pickle.load(open(TMP(n), 'rb')) for n, _ in L}; c = f"{OUT}/{f}{'-l' if LEG else ''}.bin"; ecrire(c, D0, dict(dedans=1)); print(c, os.path.getsize(c)//1024, 'Ko', {n: len(d['T']) for n, d in D0.items()})
        sys.exit()
    LUMI_ = [i for i, m in enumerate(MAT.values()) if m.get('k') == 6]
    for n, f in OBJ:
        if PA and n not in PA: continue
        rg = np.random.default_rng(sum(map(ord, n))); objet(n); G.objs[n] = []; LD[0] = N_(.9, 2.) if n == 'envel' else N_(3., 6.) if n.startswith('tour') else N_(1.2, 2.5) if n == 'dirigeable' else N_(.32, .8); f(); D = dict(zip('VNUMT', _maillage(n))); print(n, len(D['T']), 'triangles', round(time.time()-t0), 's', flush=True)
        if 'compte' in sys.argv: print(sorted(((int(c), list(MAT)[i]) for i, c in enumerate(np.bincount(D['M'][D['T'][:, 0]])) if c), reverse=True)[:14]); continue
        R = []
        for tour in ((0, 1) if n == 'nacelle' else (0,)):   # 0 : la lumière du ciel, sans rien d'autre (l'ombre douce) ; 1 : la nuit, le foyer et les deux lanternes
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 4; c_.diffuse_bounces = 3; fond((1., 1., 1.), .0 if tour else 1.)
            if tour: lampe((1.66, -2.6, NL+1.55), 26, (1., .74, .42), .10); lampe((-1.74, 2.4, NL+1.55), 26, (1., .74, .42), .10); lampe((0, .10, NL+.72), 9, (1., .45, .16), .12)
            c = cuire(o, SPP); L = remplir(D, lisse(D, c, r=.35 if n.startswith('tour') else .12 if n in ('envel', 'dirigeable') else .05)); k = np.isin(D['M'], LUMI_); L[k] = 1.; R.append(L); print(n, tour, np.percentile(L[~k].mean(1), [2, 25, 50, 75, 98]).round(2), round(time.time()-t0), 's', flush=True)
        D['L'] = R[0]; D['J'] = R[1] if len(R) > 1 else R[0]*0; pickle.dump(D, open(TMP(n), 'wb'))

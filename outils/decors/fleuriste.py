# (10.586) Le grand fleuriste de la place Franz-Liszt, à l'angle de la rue d'Hauteville : toute la façade en boiserie vert foncé, la serre derrière les vitres, et l'étalage sur le large trottoir
#   python fleuriste.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; la façade fait 12,40 m
import os; _s = open(os.path.dirname(os.path.abspath(__file__))+'/commerces.py').read(); exec(_s[:_s.index("\nMETIERS = (")])
FL = ('w_rg', 'w_rs', 'w_jn', 'w_bl', 'w_or', 'w_vi', 'w_pe', 'w_bc')
for n, c in (('f_v', '#1d4a33'), ('f_v2', '#163a28'), ('f_v3', '#2c6446'), ('f_or', '#d9b45a'), ('f_zn', '#9aa2a4'), ('f_zn2', '#7d8688'), ('f_f1', '#3f7a34'), ('f_f2', '#5d9a45'), ('f_f3', '#2f5f2e'), ('f_tc', '#b0633c'), ('f_tc2', '#95502f'), ('f_bo', '#8a6238'), ('f_bo2', '#6e4c2a'), ('f_te', '#3a2a1e'), ('f_so', '#c9c2b2'), ('f_mu', '#dfe6d4'), ('f_ar', '#22272a'), ('f_tr', '#7a6248'), ('w_rg', '#c81f2c'), ('w_rs', '#ee8fb0'), ('w_jn', '#f5c927'), ('w_bl', '#faf7ee'), ('w_or', '#ee7a24'), ('w_vi', '#7e4fa8'), ('w_pe', '#f6bfa2'), ('w_bc', '#6d8fd8')): mat(n, c)
g_ = np.random.default_rng(5)
def feu(x, y, z, a, e, l, w, m): c, s = math.cos(a), math.sin(a); h = math.sin(e); r = math.cos(e); G.add([(x, y, z), (x+l*.5*r*c-w*s, y+l*.5*r*s+w*c, z+l*.55*h), (x+l*r*c, y+l*r*s, z+l*h*.9), (x+l*.5*r*c+w*s, y+l*.5*r*s-w*c, z+l*.55*h)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], m, L=9)   # une feuille
def tete(x, y, z, r, m, t):   # une fleur : la rose (boule), la marguerite (pétales à plat), la tulipe (coupe)
    if LOIN or t == 0: boule(x, y, z, r, m, (1, 1, .85), F_(7, 5), F_(5, 3))
    elif t == 1:
        for i in range(6): a = i*pi/3; feu(x, y, z, a, .25, r*1.5, r*.42, m)
        boule(x, y, z+r*.12, r*.42, 'w_jn' if m != 'w_jn' else 'f_bo', nu=6, nv=3)
    else: lathe(x, y, z-r*.7, [(0, 0), (r*.62, r*.35), (r*.72, r*.95), (r*.45, r*1.75)], m, F_(7, 5), L=9)
def seau(x, y, z, r, h, k, n=15):   # le seau de zinc et son bouquet
    lathe(x, y, z, [(r*.74, 0), (r, h), (r*1.07, h), (r*1.07, h+.012), (r*.9, h+.012)], 'f_zn' if k % 3 else 'f_v3', F_(12, 7), L=9); m, m2 = FL[k % 8], FL[(k*3+1) % 8]; t = k % 3
    boule(x, y, z+h+r*.42, r*1.05, 'f_f1', (1, 1, .85), F_(9, 6), F_(6, 4)); n = F_(n, 6)
    for i in range(n):
        a, q = i*2.4+k, math.sqrt((i+.5)/n); tete(x+r*1.5*q*math.cos(a), y+r*1.5*q*math.sin(a), z+h+r*(1.75-.95*q*q)+g_.uniform(-.015, .015), r*(.36 if not LOIN else .58), m if i % 4 else m2, t)
    LOIN or [feu(x+r*.9*math.cos(a), y+r*.9*math.sin(a), z+h+.02, a, .7, r*1.2, r*.24, ('f_f2', 'f_f1')[i % 2]) for i, a in enumerate(np.arange(0, 2*pi, pi/4))]
def pot(x, y, z, r, h, m='f_tc'): lathe(x, y, z, [(r*.72, 0), (r*.95, h*.80), (r*1.06, h*.80), (r*1.06, h), (r*.92, h), (r*.90, h*.92), (0, h*.92)], m, F_(14, 8), L=9)
def touffe(x, y, z, r, h, n, m=('f_f1', 'f_f2', 'f_f3'), w=.16):   # une plante à grandes feuilles
    for i in range(F_(n, max(6, n//3))): a = i*2.4+g_.uniform(-.2, .2); e = .45+1.0*((i*7) % n)/n; feu(x, y, z, a, e, h*g_.uniform(.75, 1.05) if e > 1 else r*g_.uniform(.9, 1.2), r*w*(1 if not LOIN else 1.7), m[i % 3])
def boulebuis(x, y, z, r):   # la boule de buis taillée : un fond sombre, des petites feuilles partout
    boule(x, y, z, r*.94, 'f_f3', nu=F_(12, 8), nv=F_(9, 6)); n = F_(170, 26)
    for i in range(n): u = 1-2*(i+.5)/n; a = i*2.39996; s = math.sqrt(1-u*u); p = (s*math.cos(a), s*math.sin(a), u); feu(x+p[0]*r*.90, y+p[1]*r*.90, z+p[2]*r*.90, a+g_.uniform(-.8, .8), math.asin(u)*.8+g_.uniform(-.3, .5), r*.30, r*.085, ('f_f1', 'f_f2', 'f_f3')[i % 3])
def facade():
    G.objet(N('fl_fac')); W, H, Z1 = 6.2, 4.4, 3.30; n = 5; e = 2*W/n
    [cube(-W, W, .0, .06, a, b, 'f_v2') for a, b in ((Z1, H),)]; Xp = [-W+i*e for i in range(n+1)]
    for i, x in enumerate(Xp):   # les pilastres : la base, le fût cannelé, le chapiteau, la console
        x0, x1 = max(-W, x-.19), min(W, x+.19); lz(x0, x1, -.12, .10, 0, Z1, 'f_v', .012); lz(x0-.0, x1, -.16, .06, 0, .34, 'f_v2', .015); lz(x0, x1, -.16, .06, 3.02, 3.12, 'f_or', .012); lz(x0, x1, -.17, .06, 3.12, Z1, 'f_v3', .015)
        LOIN or [tube([(q, -.122, .48), (q, -.122, 2.90)], .014, 'f_v2', 5, L=9) for q in np.linspace(x0+.09, x1-.09, 3)]
        i in (0, n) and [lz(x0+.03, x1-.03, -.17-d, .0, Z1+.10*j, Z1+.10*(j+1), 'f_v3', .015) for j, d in enumerate((.04, .10, .18, .22))]
    lz(-W, W, -.13, .06, Z1, 3.95, 'f_v', .012); lz(-W+.35, W-.35, -.15, -.10, Z1+.08, 3.88, 'f_v2', .012); [lz(-W+.35, W-.35, -.158, -.14, a, a+.014, 'f_or', .003) for a in (Z1+.11, 3.84)]
    lettres('FLEURISTE', 0, -.156, Z1+.22, .36, .014, 'f_or', ec=1.12); [lettres(t, s*4.0, -.156, Z1+.25, .20, .010, 'f_or') for s, t in ((-1, 'FLEURS & PLANTES'), (1, 'GERBES · BOUQUETS'))]
    lz(-W, W, -.34, .06, 3.95, 4.05, 'f_v3', .02); lz(-W, W, -.42, .06, 4.05, 4.14, 'f_v', .02); nappe([[(x, y, 4.15+(y+.42)*.35) for x in (-W, W)] for y in (-.42, .06)], 'f_zn2', L=2); lz(-W, W, -.02, .06, 4.14, H, 'f_so', .01)
    for i in range(n):   # les baies : les grandes vitres et leurs petits bois ; la porte double au milieu, ouverte
        a, b = Xp[i]+.19, Xp[i+1]-.19; por = i == 2
        lz(a, b, -.05, .04, 2.60, 2.68, 'f_v3', .01); [lz(q-.018, q+.018, -.04, .03, 2.68, Z1, 'f_v3', .006) for q in np.linspace(a, b, 5)[1:-1]]; plan(a, b, .0, 2.68, Z1, 'c_ver') if False else None
        if por:
            for s in S2:
                with G.at(s*(b-a)/2, .0, 0, rz=-s*1.25): x0, x1 = sorted((0, -s*.92)); [lz(*q, 0, .05, *r, 'f_v3', .008) for q, r in (((x0, x0+.09), (.04, 2.58)), ((x1-.09, x1), (.04, 2.58)), ((x0, x1), (.04, .55)), ((x0, x1), (2.48, 2.58)))]; lz(-s*.80-.015, -s*.80+.015, -.05, 0, 1.0, 1.35, 'f_or', .008)
            cube(a, b, -.10, .10, 0, .04, 'f_so')
        else: lz(a, b, -.07, .05, 0, .46, 'f_v', .012); lz(a+.10, b-.10, -.09, -.05, .10, .38, 'f_v2', .015); lz(a, b, -.09, .06, .46, .52, 'f_v3', .01); [lz(q-.02, q+.02, -.04, .03, .52, 2.62, 'f_v3', .006) for q in (a+.02, (a+b)/2, b-.02)]
    # la serre : le carrelage clair, les murs, les étagères de plantes, les fougères pendues, le comptoir
    D = 3.0; nappe([[(x, y, .03) for x in np.linspace(-W, W, 9)] for y in np.linspace(.06, D, 5)], 'f_so', vers=(0, 0, 1)); nappe([[(x, D, z) for x in np.linspace(-W, W, 9)] for z in np.linspace(0, Z1, 5)], 'f_mu', vers=(0, -1, 0)); nappe([[(x, y, Z1) for x in np.linspace(-W, W, 9)] for y in np.linspace(.06, D, 5)], 'f_mu', vers=(0, 0, -1)); [nappe([[(s*W, y, z) for y in np.linspace(.06, D, 5)] for z in np.linspace(0, Z1, 5)], 'f_mu', vers=(-s, 0, 0)) for s in S2]
    k = 0
    for i in (0, 1, 3, 4):
        a, b = Xp[i]+.25, Xp[i+1]-.25
        for j, (y, z) in enumerate(((.38, .52), (.78, .95))):
            lz(a, b, y-.20, y+.20, z-.04, z, 'f_bo', .008); [seau(x, y, z, .115, .24, k+q, 13) for q, x in enumerate(np.linspace(a+.18, b-.18, 5))]; k += 6
        for z in (1.35, 2.05): lz(a, b, D-.34, D-.02, z-.04, z, 'f_bo', .006); [(pot(x, D-.18, z, .10, .16, 'f_tc' if q % 2 else 'c_bl'), touffe(x, D-.18, z+.15, .22, .42, 12)) for q, x in enumerate(np.linspace(a+.2, b-.2, 4))]
        for x in (a+.45, b-.45): tube([(x, .62, Z1), (x, .62, 2.78)], .006, 'f_ar', 4, L=9); lathe(x, .62, 2.60, [(0, 0), (.13, .08), (.15, .18)], 'f_tr', F_(10, 7), L=9); [feu(x, .62, 2.78, q*2.4, .5-.9*((q*5) % 7)/7, .42, .045, ('f_f1', 'f_f2')[q % 2]) for q in range(F_(20, 9))]
        globe((a+b)/2, 1.6, 2.72)
    lz(-1.0, 1.0, 2.0, 2.5, .03, 1.0, 'f_v3', .02); lz(-1.08, 1.08, 1.94, 2.55, 1.0, 1.05, 'f_bo', .012); caisse(.55, 2.2, 1.05); seau(-.55, 2.2, 1.05, .11, .22, 3); lathe(0, 2.2, 1.05, [(.05, 0), (.05, .55)], 'c_bl', 8, L=9); globe(0, 1.6, 2.72)
def etalage():   # (3,20 m) les gradins de bois couverts de seaux ; l'ardoise
    G.objet(N('fl_eta')); w = 1.6; k = 0
    for j, (y, z, q) in enumerate(((-.75, .16, .13), (-.38, .46, .12), (0, .76, .115))):
        lz(-w, w, y-.20, y+.20, z-.05, z, 'f_bo', .008); lz(-w, w, y-.20, y-.17, z-.16, z-.05, 'f_bo2', .006); [lz(x-.03, x+.03, y-.18, y+.18, 0, z-.05, 'f_bo2', .006) for x in (-w+.05, 0, w-.05)]
        for i, x in enumerate(np.linspace(-w+.18, w-.18, 9)): seau(x, y, z, q, .25, k*3+i*5+j, 16); k += 1
    for x in (-1.0, .05, 1.05): lz(x-.13, x+.13, -1.0, -.985, .20, .42, 'f_ar', .004); LOIN or (lettres(('15 F', '25 F', '40 F')[int(x+1.1)], x, -1.002, .27, .075, .002, 'c_bl', SAN))
def jardiniere():   # (1,60 m) la caisse de petites plantes à repiquer : pensées, géraniums, primevères
    G.objet(N('fl_cai')); lz(-.8, .8, -.35, .35, .30, .48, 'f_bo', .01); [lz(x-.03, x+.03, y-.03, y+.03, 0, .30, 'f_bo2', .005) for x in (-.72, .72) for y in (-.28, .28)]; cube(-.77, .77, -.32, .32, .44, .485, 'f_te')
    for i in range(8):
        for j in range(3):
            x, y = -.70+i*.20, -.22+j*.22; m = FL[(i//2+j*3) % 8]; touffe(x, y, .48, .13, .15, 11, w=.34); [tete(x+.045*math.cos(a), y+.045*math.sin(a), .585+.02*q, .046 if not LOIN else .07, m, (i//2) % 2) for q, a in enumerate(np.arange(0, 6.2, 2.1 if not LOIN else 6.3))]
def arbustes():
    G.objet(N('fl_bui')); lz(-.24, .24, -.24, .24, .04, .46, 'f_v3', .012); [lz(x-.035, x+.035, y-.035, y+.035, 0, .52, 'f_v', .006) for x in (-.22, .22) for y in (-.22, .22)]; [boule(x, y, .55, .035, 'f_v', nu=8, nv=5) for x in (-.22, .22) for y in (-.22, .22)]; cube(-.21, .21, -.21, .21, .42, .45, 'f_te'); tube([(0, 0, .42), (.01, 0, .8), (0, 0, 1.15)], .022, 'f_tr', 6, L=9); boulebuis(0, 0, 1.38, .33); boulebuis(0, 0, .56, .16)
    G.objet(N('fl_oli')); pot(0, 0, 0, .26, .46); cube(-.1, .1, -.1, .1, .40, .425, 'f_te'); tube([(0, 0, .40), (.03, .02, .8), (-.02, 0, 1.2), (0, .02, 1.5)], .026, 'f_tr', 6, L=9); [tube([(0, 0, 1.15), (.2*math.cos(a), .2*math.sin(a), 1.5)], .012, 'f_tr', 4, L=9) for a in np.arange(0, 6.2, 1.25)]
    n = F_(620, 90); boule(0, 0, 1.68, .27, 'f_f3', (1, 1, 1.05), F_(9, 6), F_(6, 4))
    for i in range(n): a = i*2.4; u = 1-2*(i+.5)/n; r = .44*math.sqrt(1-u*u)*g_.uniform(.55, 1.05); feu(r*math.cos(a), r*math.sin(a), 1.68+.46*u, a+g_.uniform(-.7, .7), g_.uniform(-.2, 1), .17 if not LOIN else .26, .034 if not LOIN else .08, ('f_f1', 'f_f2', 'f_f3')[i % 3])
    G.objet(N('fl_pal')); pot(0, 0, 0, .24, .42, 'f_tc2'); cube(-.1, .1, -.1, .1, .36, .385, 'f_te'); tube([(0, 0, .38), (0, 0, .75)], .045, 'f_tr', 7, L=9)
    for i in range(F_(13, 8)):   # le petit palmier : les palmes arquées, leurs folioles
        a = i*2.4; h = .95-.05*i; P = [(q*.75*math.cos(a), q*.75*math.sin(a), .75+h*1.35*q-h*1.15*q*q) for q in np.linspace(0, 1, 9)]; tube(P[::2], .008, 'f_f3', 4, L=9)
        for j, p in enumerate(P[1:]): [feu(*p, a+s*1.05, -.15, .34*(1.15-j/9), .030 if not LOIN else .06, ('f_f1', 'f_f2')[j % 2]) for s in S2]
    G.objet(N('fl_hor')); pot(0, 0, 0, .20, .30, 'f_tc'); touffe(0, 0, .28, .30, .30, 18, w=.24)   # l'hortensia
    for i in range(9): a = i*2.4; q = math.sqrt((i+.3)/9)*.25; x, y, z = q*math.cos(a), q*math.sin(a), .66-.9*q*q*2; m = ('w_bc', 'w_rs')[i % 4 == 3]; boule(x, y, z, .085, m, (1, 1, .8), F_(10, 6), F_(6, 4)); LOIN or [tete(x+.08*math.sin(t)*math.cos(p), y+.08*math.sin(t)*math.sin(p), z+.066*math.cos(t), .020, m if (j % 3) else 'w_bl', 0) for j, (t, p) in enumerate((t, p+t) for t in (.35, .95) for p in np.arange(0, 6.2, 1.05))]
    G.objet(N('fl_ros')); pot(0, 0, 0, .19, .30, 'c_bl'); n = F_(34, 14); [touffe(.12*math.cos(q), .12*math.sin(q), .28+.12*j, .20, .22, 9, w=.26) for j in range(3) for q in (j, j+2.1, j+4.2)]; [tete(.24*math.cos(i*2.4)*(1-.2*(i % 3)), .24*math.sin(i*2.4)*(1-.2*(i % 3)), .42+.40*((i*5) % 17)/17, .045, 'w_rg' if i % 5 else 'w_rs', 0) for i in range(F_(17, 9))]
def chariot():   # la charrette des quatre-saisons, pleine de bouquets
    G.objet(N('fl_cha')); lz(-.95, .95, -.48, .48, .72, .78, 'f_v', .012); [lz(-.95, .95, s*.48-.02, s*.48+.02, .78, .96, 'f_v3', .008) for s in S2]; [lz(s*.95-.02, s*.95+.02, -.48, .48, .78, .96, 'f_v3', .008) for s in S2]; [tube([(.95, s*.36, .75), (1.55, s*.33, .82)], .026, 'f_bo2', 7, L=9) for s in S2]; [lz(.80, .86, s*.40-.03, s*.40+.03, 0, .72, 'f_v', .006) for s in S2]
    for s in S2:
        y = s*.56; tube([(-.25+.42*math.cos(a), y, .42+.42*math.sin(a)) for a in np.linspace(0, 2*pi, F_(33, 17))], .026, 'f_v', F_(7, 4), L=9); lathe(-.25, y, .42, [(.05, -.04), (.05, .04)], 'f_ar', 8, L=9); [tube([(-.25, y, .42), (-.25+.41*math.cos(a), y, .42+.41*math.sin(a))], .012, 'f_or', F_(5, 3), L=9) for a in np.arange(0, 6.2, pi/5)]
    tube([(-.25, -.56, .42), (-.25, .56, .42)], .022, 'f_ar', 6, L=9); [seau(-.76+i*.305, -.30+j*.30, .78, .125, .22, i*3+j*7+1, 16) for i in range(6) for j in range(3)]
def tout(loin): global LOIN, g_; g_ = np.random.default_rng(5); LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; facade(); etalage(); jardiniere(); arbustes(); chariot()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('fleuriste', sols={n: None for n in G.objs}, vu=(), r_l=.05, clair=.18)

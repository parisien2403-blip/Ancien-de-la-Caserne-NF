# La place du Tertre : les parasols de toile, les chevalets et leurs tableaux, les panneaux des peintres, les casiers à toiles, les pliants, la boîte de couleurs, les chaises et les guéridons, les tentes des restaurants, les mâts et les ampoules
#   python tertre.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut, posé au sol
import os, sys, re; ICI = os.path.dirname(os.path.abspath(__file__)); SRC = open(ICI+'/village.py').read(); exec(SRC.split("def tout(loin):")[0])
C_ = lambda r, n, a0=0.: [(r*math.cos(a0+t), r*math.sin(a0+t)) for t in np.linspace(0, 2*pi, n+1)]
def feston(p0, p1, z0, h, m='teinte', n=3, pli=.018):   # un bord de toile, ses festons, son galon
    p0, p1 = np.array(p0), np.array(p1); L_ = np.linalg.norm(p1-p0); d = (p1-p0)/L_; nn = np.array([d[1], -d[0]]); k = n*F_(8, 5) if not LOIN else n*2; U = np.linspace(0, 1, k+1)
    f = lambda u, t: (*(p0+d*L_*u+nn*(pli*math.sin(u*n*2*pi)*t+.02*t)), z0-t*h*(.74+.26*abs(math.sin(u*n*pi))))
    nappe([[f(u, t) for u in U] for t in (0, .5, 1)], m, vers=(nn[0], nn[1], 0), L=9); nappe([[f(u, t) for u in U] for t in (0, .5, 1)], m, vers=(-nn[0], -nn[1], 0), L=9)
    if not LOIN: tube([tuple(np.array(f(u, 1))+np.array([0, 0, .004])) for u in U], .009, 'creme', 4, L=9)
def parasol():
    R, n, zb, zt = 1.30, 8, 2.26, 2.80; G.objet(N('parasol')); m_ = F_(6, 4) if not LOIN else 1; B = C_(R, n, pi/8)
    for i in range(n):   # huit pans tendus entre les baleines, un peu creusés
        a, b = np.array(B[i]), np.array(B[i+1]); f = lambda u, t: (*((a*(1-u)+b*u)*t), zt-(zt-zb)*t**1.12-.055*math.sin(u*pi)*t*(1.2-t*.5)); Q_ = [[f(u, t) for u in np.linspace(0, 1, m_+1)] for t in np.linspace(.06, 1, m_+1)]
        nappe(Q_, 'teinte', vers=(0, 0, 1), L=9); nappe(Q_, 'teinte', vers=(0, 0, -1), L=9); feston(a, b, zb, .20)
    lathe(0, 0, zt-.09, [(.24, 0), (.20, .05), (.06, .14), (.0, .16)], 'teinte', 12 if not LOIN else 6, L=9)
    G.objet(N('parasolo')); lathe(0, 0, 0, [(.27, 0), (.27, .05), (.22, .08), (.05, .10), (.035, .34), (.024, .36)], 'pierre', F_(16, 10) if not LOIN else 6, L=9); lathe(0, 0, .3, [(.022, 0), (.022, 2.42), (.034, 2.47), (.034, 2.50), (.012, 2.56), (.022, 2.60), (0, 2.64)], 'bois', F_(8, 6) if not LOIN else 4, L=9)
    if LOIN: return
    lathe(0, 0, 1.86, [(.024, 0), (.042, .01), (.042, .07), (.024, .08)], 'laiton', 8, L=9); tube([(.03, 0, .30), (.09, 0, .30)], .008, 'laiton', 5, L=9)
    for x, y in B[:-1]: tube([(x*.05, y*.05, zt-.03), (x*.98, y*.98, zb+.004)], .008, 'bois', 4, L=9); tube([(x*.03, y*.03, 1.93), (x*.52, y*.52, zt-.31)], .007, 'bois', 4, L=9)
def peintres():
    for k in range(6): G.objet(N(f'pe{k}')); chevalet(0, 0, 0, 0, (0, 3, 5, 1, 4, 8)[k], h=(.36, .36, .36, .29, .29, .31)[k], port=k < 3)
    G.objet(N('pliant')); [tube([(s*.19, -.16*t, 0), (s*.19, .16*t, .43)], .011, 'fonte', F_(6, 4) if not LOIN else 3, L=9) for s in S2 for t in S2]; [tube([(-.19, y, .43), (.19, y, .43)], .012, 'fonte', 5, L=9) for y in (-.16, .16)]; X = np.linspace(-1, 1, F_(7, 4) if not LOIN else 2)
    LOIN or tube([(-.19, 0, .215), (.19, 0, .215)], .008, 'fonte', 5, L=9); [nappe([[(x*.18, y*.165, .445-.035*(1-y*y)-e) for x in X] for y in X], 'lin', vers=(0, 0, 1 if e == 0 else -1), L=9) for e in (0, .008)]
    G.objet(N('boitep'))   # la boîte de couleurs ouverte sur ses pieds, la palette, les tubes, les pinceaux dans leur pot, le chiffon
    [tube([(s*.17, -.13*t, 0), (s*.15, .10*t, .60)], .011, 'bois', 5 if not LOIN else 3, L=9) for s in S2 for t in S2]; bx(-.23, .23, -.15, .15, .60, .615, 'chene', .003, L=9); [bx(*c, .60, .67, 'chene', .004, L=9) for c in ((-.23, .23, -.15, -.138), (-.23, .23, .138, .15), (-.23, -.218, -.15, .15), (.218, .23, -.15, .15), (-.03, -.02, -.14, .14))]
    with G.at(0, .15, .67, rx=-.30): bx(-.23, .23, -.006, .006, 0, .30, 'chene', .004, L=9); toile(0, .15, .17, .125, 9, y=-.012, cadre_=None)
    if not LOIN:
        [bx(-.20+.026*i, -.182+.026*i, -.12, -.03, .616, .634, c, .006, L=9) for i, c in enumerate(('rouge', 'or', 'verdure', 'creme', 'l8', 'ambre'))]; [bx(-.20+.026*i, -.182+.026*i, .02, .11, .616, .634, c, .006, L=9) for i, c in enumerate(('l8', 'creme', 'rouge', 'pain', 'verdure', 'or'))]
        nappe([[(.10+.10*r*math.cos(t), .11*r*math.sin(t), .676) for t in np.linspace(0, 2*pi, 15)] for r in (.02, 1)], 'pain', vers=(0, 0, 1), L=9); [boule(.10+.07*math.cos(t), .08*math.sin(t), .680, .016, c, (1, 1, .5), 6, 4) for t, c in zip(np.linspace(.4, 5.4, 7), ('rouge', 'or', 'creme', 'verdure', 'l8', 'ambre', 'noir'))]
        lathe(.17, .10, .615, [(.03, 0), (.034, .09), (.030, .09), (.028, .01)], 'zinc', 9, L=9); [tube([(.17+.012*math.cos(t), .10+.012*math.sin(t), .64), (.17+.045*math.cos(t), .10+.045*math.sin(t), .84+.02*math.sin(3*t))], .004, 'bois', 4, L=9) for t in np.linspace(0, 5.3, 6)]
    for b in range(2):   # le casier à toiles : on les feuillette
        G.objet(N(f'bac{b}')); [bx(*sorted((s*.40, s*.36)), *sorted((t*.24, t*.20)), 0, .66, 'bois', .005, L=9) for s in S2 for t in S2]; [bx(-.40, .40, *sorted((t*.235, t*.215)), a, a+.075, 'bois', .004, L=9) for t in S2 for a in (.30, .42, .56)]; [bx(*sorted((s*.395, s*.375)), -.22, .22, a, a+.075, 'bois', .004, L=9) for s in S2 for a in (.30, .42, .56)]; bx(-.38, .38, -.22, .22, .28, .30, 'bois', .002, L=9)
        for i in range(5 if not LOIN else 2):
            with G.at((i % 3-1)*.02, .15-.075*i, .31, rx=-.14-.03*i): toile(0, .27-.012*(i % 2), .33 if i % 2 else .20, .25-.01*(i % 2), (b*5+i*3) % 12 if i % 2 else 12+(b*4+i) % 12, cadre_=None)
    for b in range(4):   # le panneau d'exposition à deux faces : le châssis de bois, le grillage, les tableaux accrochés
        G.objet(N(f'pan{b}'))
        for f_ in (0, 1):
            with G.at(0, 0, 0, rz=f_*pi):
                with G.at(0, -.30, 0, rx=-.16):
                    [bx(*sorted((s*.80, s*.755)), -.018, .018, 0, 1.86, 'bois', .005, L=9) for s in S2]; [bx(-.78, .78, -.014, .014, z, z+.045, 'bois', .004, L=9) for z in (.38, 1.80)]; q4(-.76, .76, .42, 1.80, .012, 'lin')
                    k = b*7+f_*5
                    if b % 2 == 0:
                        for r in range(3):
                            for c in range(3): paysage((c-1)*.49, .66+r*.45, .162, k+r*3+c, y=-.004, cadre_=('or', 'noir', 'creme')[(r+c) % 3], e=.026)
                    else:
                        for r in range(3):
                            for c in range(4): portrait((c-1.5)*.37, .66+r*.45, .195, k+r*4+c, y=-.004, cadre_=('creme', 'bois', 'noir')[(r*2+c) % 3], e=.018)
        LOIN or [tube([(s*.77, -.24, .55), (s*.77, .24, .55)], .006, 'laiton', 4, L=9) for s in S2]
def terrasses():
    G.objet(N('t_ch')); chaise(0, 0, 0, 0); G.objet(N('t_chv')); chaise(0, 0, 0, 0, 'verdure'); G.objet(N('t_chp')); chaisep(0, 0, 0, 0)
    def service():
        return   # (10.605 : la vaisselle est posée par le jeu, cafe.js — la table se vide quand on y est servi)
        lathe(.12, .06, .738, [(.055, 0), (.06, .008), (.02, .01)], 'blanc', 10, L=9); lathe(.12, .06, .746, [(.022, 0), (.032, .02), (.034, .05), (.030, .05), (.028, .035), (0, .034)], 'blanc', 10, L=9); lathe(-.13, .08, .738, [(.05, 0), (.055, .03), (.045, .03), (.04, .012), (0, .012)], 'rouge', 10, L=9); carafe(-.02, .14, .738)
        lathe(-.08, -.12, .738, [(.026, 0), (.033, .09), (.030, .09), (.024, .012), (0, .012)], 'miroir', 8, L=9); bx(.02, .10, -.16, -.11, .738, .742, 'creme', .001, L=9)
    G.objet(N('t_tab')); gueridon(0, 0, 0); service()
    G.objet(N('t_tabr')); gueridon(0, 0, 0); n = F_(24, 14) if not LOIN else 8; T_ = np.linspace(0, 2*pi, n+1); nappe([[(.335*r*math.cos(t), .335*r*math.sin(t), .742) for t in T_] for r in (.02, .5, 1)], 'rouge', vers=(0, 0, 1), L=9)
    nappe([[((.335+.05*u+.022*u*math.sin(6*t))*math.cos(t), (.335+.05*u+.022*u*math.sin(6*t))*math.sin(t), .742-.24*u) for t in T_] for u in (0, .4, 1)], 'rouge', vers='d', L=9)
    if not LOIN: tube([((.385+.022*math.sin(6*t))*math.cos(t), (.385+.022*math.sin(6*t))*math.sin(t), .506) for t in T_], .008, 'creme', 4, L=9)
    with G.at(0, 0, .006): service()
    G.objet(N('t_nap')); table_nappe(0, 0, 0, .34)
def tentes():
    G.objet(N('tente')); n = F_(10, 6) if not LOIN else 3   # le toit de toile, à étirer : 1 × 1 au sol, 1 de haut
    for s in range(4):
        with G.at(0, 0, 0, rz=s*pi/2):
            Q_ = [[(u*.5*t, -.5*t, (1-t)**.86-.07*math.sin(pi*t)*(1-u*u)*.9) for u in np.linspace(-1, 1, n+1)] for t in np.linspace(.0, 1, n+1)]; nappe(Q_, 'teinte', vers=(0, 0, 1), L=9); nappe(Q_, 'teinte', vers=(0, 0, -1), L=9)
    G.objet(N('lamb')); feston((-.5, 0), (.5, 0), 0, .30, n=4, pli=.010); G.objet(N('lambo')); LOIN or tube([(-.5, -.004, 0), (.5, -.004, 0)], .018, 'creme', 6, L=9)
    G.objet(N('mat')); lathe(0, 0, 0, [(.13, 0), (.13, .03), (.085, .06), (.055, .12), (.045, .30), (.052, .32), (.034, .36), (.034, 2.60), (.055, 2.63), (.055, 2.68), (.03, 2.72)] if not LOIN else [(.10, 0), (.04, .2), (.034, 2.72)], 'teinte', F_(10, 7) if not LOIN else 5, L=9)
    G.objet(N('matg')); lathe(0, 0, 0, [(.20, 0), (.20, .05), (.15, .08), (.13, .30), (.15, .33), (.09, .40), (.075, .9), (.09, .93), (.06, .98), (.045, 4.86), (.07, 4.90), (.07, 4.94), (.03, 5.0), (.06, 5.07), (.03, 5.14), (0, 5.2)] if not LOIN else [(.17, 0), (.08, .4), (.045, 5), (0, 5.2)], 'verdure', F_(12, 8) if not LOIN else 5, L=9)
    if not LOIN: [(volute(s*.12, 0, 4.72, .09, s, 'verdure', .03, 'xz'), tube([(0, 0, 4.60), (s*.16, 0, 4.80)], .010, 'verdure', 4, L=9)) for s in S2]
    G.objet(N('grille')); volutes(-.5, .5, 0, .10, 1.02, 7); [tube([(s*.5, 0, 0), (s*.5, 0, 1.06)], .018, 'fonte', 6 if not LOIN else 3, L=9) for s in S2]; LOIN or [boule(s*.5, 0, 1.09, .032, 'fonte', nu=8, nv=6) for s in S2]
    G.objet(N('amp')); lathe(0, 0, -.06, [(.018, 0), (.022, .01), (.022, .05), (.010, .06)], 'noir', 7 if not LOIN else 4, L=9); G.objet(N('lum_amp')); lathe(0, 0, -.165, [(.0, 0), (.026, .012), (.040, .045), (.034, .080), (.016, .108)], 'lampe', 9 if not LOIN else 5, L=9)
    G.objet(N('susp')); lathe(0, 0, -.62, [(.17, 0), (.16, .04), (.07, .10), (.03, .14), (.03, .17)], 'teinte', 12 if not LOIN else 6, L=9); lathe(0, 0, -.62, [(.165, .002), (.15, .035), (.06, .09)], 'creme', 12 if not LOIN else 6, L=9); tube([(0, 0, -.46), (0, 0, 0)], .005, 'noir', 4, L=9); G.objet(N('lum_susp')); boule(0, 0, -.615, .055, 'lampe', nu=8, nv=6)
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; parasol(); peintres(); terrasses(); tentes()
if __name__ == '__main__':
    S_ = "if True:\n"+SRC.split("if __name__ == '__main__':\n")[1]; S_ = S_.replace('/village', '/tertre').replace("('dv', 'dw', 'dvp', 'band', 'cons', 'store', 'storr', 'porte')", "()")
    S_ = S_.replace("VU = (", "VU = ('parasol', 'tente', 'lamb', "); S_ = re.sub(r"elif n\[0\] != 'r'.*?(?=            for q in pl_:)", "else: pl_ = [((-9, -9, -.005), (9, -9, -.005), (9, 9, -.005), (-9, 9, -.005))] if n not in ('lamb', 'lambo', 'amp', 'susp', 'tente') else []\n", S_, flags=re.S); exec(S_)

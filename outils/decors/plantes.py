# Les plantes de Montmartre, feuille à feuille : le buis en boule, le laurier sur tige, le pot de géraniums, le thuya, la haie des stores et sa version fleurie, la jardinière de pierre
#   python plantes.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut, posé au sol
import os, sys, re; ICI = os.path.dirname(os.path.abspath(__file__)); SRC = open(ICI+'/village.py').read(); exec(SRC.split("def tout(loin):")[0])
for n, c in (('terrec', '#b4663e'), ('terrec2', '#8f4c2c'), ('faience', '#e6dfd2'), ('terreau', '#33241a'), ('buis1', '#3c6a2c'), ('buis2', '#2c5423'), ('buis3', '#5c8a3e'), ('laur1', '#2f5f33'), ('laur2', '#4b7d42'), ('thu1', '#33602c'), ('thu2', '#4a7a3a'), ('fl1', '#d8202e'), ('fl2', '#e8668c'), ('fl3', '#f4eee2'), ('fl4', '#efb62a'), ('ger1', '#4c8038'), ('ger2', '#3a6a2e'), ('tronc', '#5c4632')): mat(n, c)
def feuilles(R, P, D_, e, C, larg=.6):   # une nuée de petites feuilles pliées, posées en P, tournées vers D_
    for i, (p, d) in enumerate(zip(P, D_)): p, d = np.array(p), np.array(d)+R.normal(0, .45, 3); d = d/np.linalg.norm(d); u = np.cross(d, R.normal(0, 1, 3)); u /= np.linalg.norm(u); v = np.cross(d, u); k = e*R.uniform(.75, 1.25); G.add([p-u*k*larg, p-v*k, p+u*k*larg, p+v*k+d*k*.35], [np.array([[0, 1, 2, 3]])], C[i % len(C)], L=9)
def boule_f(R, x, y, z, r, C, n, e, a=(1, 1, 1), m='buis2'):   # la boule taillée
    boule(x, y, z, r*.90, m, a, F_(12, 8) if not LOIN else 7, F_(8, 6) if not LOIN else 5)
    if LOIN: return
    t = np.arange(n)+.5; ph = np.arccos(1-2*t/n); th = pi*(1+5**.5)*t; D_ = np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]; r_ = r*R.uniform(.92, 1.05, n)[:, None]; feuilles(R, np.array([x, y, z])+D_*r_*np.array(a), D_, e, C)
def pot(r, h, m='terrec', m2='terrec2'):
    sg = F_(18, 11) if not LOIN else 7; lathe(0, 0, 0, [(r*.70, 0), (r*.74, .02), (r*.93, h*.74), (r*1.06, h*.76), (r*1.08, h*.97), (r*1.02, h), (r*.90, h), (r*.88, h*.88)] if not LOIN else [(r*.72, 0), (r*1.05, h), (r*.9, h)], m, sg, L=9); lathe(0, 0, h*.88, [(r*.89, 0), (0, .012)], 'terreau', sg, L=9)
    if not LOIN: [tube([(r*(.70+.30*t)*math.cos(a), r*(.70+.30*t)*math.sin(a), h*(.12+.5*t)) for a in np.linspace(0, 2*pi, sg+1)], .006, m2, 4, L=9) for t in (.45, .55)]; lathe(0, 0, -.0, [(r*.95, 0), (r*1.0, .03), (r*.92, .03)], m2, sg, L=9)
def gerbe(R, x, y, z, n, r, h, F):   # une touffe de géranium : les tiges, les feuilles rondes, les ombelles
    if LOIN: boule(x, y, z+h*.4, r*.85, 'ger2', (1, 1, .7), 7, 5); [boule(x+r*.6*math.cos(a), y+r*.6*math.sin(a), z+h*.85, r*.26, F[i % len(F)], nu=5, nv=4) for i, a in enumerate(np.arange(4)*1.7)]; return
    a = R.uniform(0, 2*pi, n); q = np.sqrt(R.random(n))*r; P = np.c_[x+q*np.cos(a), y+q*np.sin(a), z+h*(.25+.55*(1-(q/r)**2)*R.uniform(.5, 1, n))]; feuilles(R, P, np.c_[np.cos(a)*.6, np.sin(a)*.6, np.ones(n)], .046, ('ger1', 'ger2', 'ger1'), .95)
    for i in range(max(4, n//13)):
        t, s = i*2.4+R.uniform(0, .5), r*(.25+.75*R.random()); p = np.array([x+s*math.cos(t), y+s*math.sin(t), z+h*(1.02-.3*(s/r)**2)+R.uniform(0, .05)]); tube([(x+(p[0]-x)*.4, y+(p[1]-y)*.4, z), tuple(p)], .004, 'ger2', 3, L=9); f = F[i % len(F)]; D_ = R.normal(0, 1, (F_(15, 8), 3)); D_[:, 2] = np.abs(D_[:, 2]); D_ /= np.linalg.norm(D_, axis=1)[:, None]; feuilles(R, p+D_*.036, D_, .021, (f,), .9)
def plantes():
    R = np.random.default_rng(11); G.objet(N('pl0')); pot(.27, .46); boule_f(R, 0, 0, .80, .37, ('buis1', 'buis2', 'buis3', 'buis1'), F_(520, 230), .034)
    G.objet(N('pl1')); pot(.24, .44, 'faience', 'faience'); tube([(0, 0, .38), (.014, .01, .8), (0, 0, 1.25)], .022, 'tronc', 7 if not LOIN else 4, L=9); boule_f(R, 0, 0, 1.46, .34, ('laur1', 'laur2', 'laur1'), F_(300, 140), .052, m='laur1')
    G.objet(N('pl2')); pot(.21, .34); gerbe(R, 0, 0, .30, F_(110, 55), .30, .34, ('fl1', 'fl2', 'fl1', 'fl3'))
    G.objet(N('pl3')); pot(.30, .54); lathe(0, 0, .46, [(.03, 0), (.25, .10), (.27, .28), (.19, .78), (.09, 1.20), (.0, 1.48)], 'thu1', 11 if not LOIN else 7, L=9)
    if not LOIN: n = F_(620, 270); t = R.random(n)**1.35; a = R.uniform(0, 2*pi, n); r = np.interp(t, [0, .08, .2, .55, .85, 1], [.20, .29, .30, .21, .09, .01])*R.uniform(.94, 1.10, n); feuilles(R, np.c_[r*np.cos(a), r*np.sin(a), .48+t*1.5], np.c_[np.cos(a), np.sin(a), np.full(n, 1.1)], .040, ('thu1', 'thu2', 'thu1'), .42)
    for nom, fl in (('haie', 0), ('haief', 1)):   # 55 cm de verdure dans sa caisse, au bord des stores
        G.objet(N(nom)); bx(-.275, .275, -.15, .15, 0, .17, 'chenef', .006, L=9); LOIN or [bx(-.275, .275, -.158, -.15, z, z+.012, 'tronc', .003, L=9) for z in (.045, .115)]; [boule_f(R, x, y, z, r, ('buis1', 'buis3', 'buis2', 'laur2'), F_(150, 62), .036) for x, y, z, r in ((-.15, .02, .30, .19), (.14, -.01, .33, .20), (0, .05, .38, .17))]
        if fl: gerbe(R, -.10, -.14, .20, F_(56, 26), .17, .24, ('fl1', 'fl2', 'fl1')); gerbe(R, .16, -.13, .20, F_(56, 26), .15, .24, ('fl1', 'fl3', 'fl2'))
    G.objet(N('bacp')); bx(-.5, .5, -.17, .17, .05, .50, 'pierre', .014, L=.6); bx(-.5, .5, -.19, .19, .44, .52, 'pierre', .010, L=.6); bx(-.5, .5, -.15, .15, 0, .06, 'pierre', .006, L=9); [boule_f(R, x, 0, .60, .20, ('buis1', 'buis2', 'buis3'), F_(170, 70), .036, (1, .85, 1)) for x in (-.34, 0, .34)]; LOIN or [gerbe(R, x, -.10, .52, F_(30, 16), .13, .20, ('fl1', 'fl3', 'fl4')) for x in (-.17, .17)]
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; plantes()
if __name__ == '__main__':
    S_ = "if True:\n"+SRC.split("if __name__ == '__main__':\n")[1]; S_ = S_.replace('/village', '/plantes').replace("('dv', 'dw', 'dvp', 'band', 'cons', 'store', 'storr', 'porte')", "()")
    S_ = re.sub(r"elif n\[0\] != 'r'.*?(?=            for q in pl_:)", "else: pl_ = [((-9, -9, -.005), (9, -9, -.005), (9, 9, -.005), (-9, 9, -.005))]\n", S_, flags=re.S); exec(S_)

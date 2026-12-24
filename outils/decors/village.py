# Les maisons du vieux Montmartre, travée par travée : l'enduit au plâtre, le moellon, les persiennes de bois, les garde-corps, les toits de tuiles et de zinc à lucarnes, les devantures de bois, le cabaret, l'atelier
#   python village.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers la rue, z en haut ; travée 2,6 m, étage 3 m, rez-de-chaussée 3,8 m
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/haussmann.py').read().split("N = lambda n: n+(")[0].replace('__file__', "ICI+'/x'"))
N = lambda n: n+('_l' if LOIN else ''); F_ = lambda a, b: a if not LOIN and not MOB else b
END = dict(tex='enduit', ech=3.)
for n, c, k in (('mur', '#ffffff', END), ('taille', '#fdfaf3', END), ('sculpte', '#fbf7ee', END), ('socle', '#a39d90', dict(tex='taille', ech=1.6)), ('pierre', '#ded3bd', dict(tex='taille', ech=1.4)), ('moel', '#ffffff', dict(tex='moellon', ech=2.6)), ('tuile', '#ffffff', dict(tex='tuile', ech=1.8)), ('faite', '#9c553b', {}), ('zinc', '#98a2ab', {}), ('zinc2', '#7e8993', {}), ('bois', '#7a5233', {}), ('boisf', '#4a2f1c', {}), ('tomette', '#a5563a', {}), ('tomettef', '#8a4530', {}), ('lambris', '#7c2a22', {}), ('lambrisv', '#2f5140', {}), ('toile', '#ffffff', dict(tex='toiles', ech=1.)), ('nappeb', '#f4efe4', {}), ('napper', '#c3302c', {}), ('lin', '#e6dcc6', {}), ('ivoire', '#efe5cf', {}), ('charbon', '#1c1d1e', {}), ('paille', '#d2a85c', {}), ('cuivre', '#c87b45', {})): mat(n, c, **k)
mat('taille', '#fdfaf3', **END)
P, HE, HR, W, Z0, Z1 = 2.6, 3.0, 3.8, .50, .42, 2.42; A_ = P/2
pl = lambda pts, m, uv=None: G.add([tuple(p) for p in pts], [np.arange(len(pts))[None]], m, uv, L=9)
q4 = lambda x0, x1, z0, z1, y, m, L=9: nappe([[(x, y, z) for x in (x0, x1)] for z in (z0, z1)], m, vers=(0, -1, 0), L=L)
def baie(m, w=W, z0=Z0, z1=Z1, h=HE, prof=.22, mt=None, d=0.):   # le mur percé d'une fenêtre, l'ébrasement
    for a, b, c, e in ((-A_, -w, 0, h), (w, A_, 0, h), (-w, w, z1, h), (-w, w, 0, z0)):
        if e-c > .01: q4(a, b, d+c, d+e, 0, m, .8)
    mt = mt or m
    for s in S2: nappe([[(s*w, y, d+z) for y in (0, prof)] for z in (z0, z1)], mt, vers=(-s, 0, 0))
    nappe([[(x, y, d+z1) for y in (0, prof)] for x in (-w, w)], mt, vers=(0, 0, -1)); nappe([[(x, y, d+z0) for y in (0, prof)] for x in (-w, w)], mt, vers=(0, 0, 1))
def appui(z=Z0, w=W, m='pierre'):   # l'appui de pierre, son larmier
    if LOIN: bx(-w-.12, w+.12, -.12, .10, z-.09, z, m); return
    nappe([[(x, -s, zz) for x in (-w-.12, w+.12)] for s, zz in ((0, z-.10), (.07, z-.09), (.12, z-.06), (.125, z-.015), (.10, z), (-.12, z+.015))], m, vers=(0, -1, .3)); [bx(*sorted((s*(w+.12), s*(w+.10))), -.12, .01, z-.09, z, m, .008, L=9) for s in S2]
def petitsbois(y=.13, w=W, z0=Z0, z1=Z1, n=3, m='blanc', rid=True, d=0.):   # la fenêtre de bois peint, ses carreaux, ses rideaux
    if LOIN:
        [bx(*sorted((s*w, s*(w-.08))), y, y+.04, z0, z1, m) for s in S2]; bx(-.04, .04, y-.01, y+.04, z0, z1, m); [bx(-w, w, y, y+.03, z-.025, z+.025, m) for z in np.linspace(z0+.03, z1-.03, 3)]
    else:
        for s in S2:
            f = lambda a, b: sorted((s*a, s*b)); bx(*f(w, w-.045), y-.01, y+.06, z0, z1, m, .006, L=9); bx(*f(w-.04, w-.095), y+.004, y+.045, z0+.04, z1-.04, m, .010, L=9); bx(*f(.036, 0), y-.008, y+.045, z0+.04, z1-.04, m, .012, L=9); bx(*f(w-.05, 0), y+.004, y+.045, z0+.04, z0+.15, m, .01, L=9); bx(*f(w-.05, 0), y+.004, y+.045, z1-.10, z1-.04, m, .01, L=9); [bx(*f(w-.09, .03), y+.010, y+.036, z-.013, z+.013, m, .006, L=9) for z in np.linspace(z0+.15, z1-.10, n+1)[1:-1]]
            [tube([(s*(w-.045), y-.012, z), (s*(w-.045), y-.012, z+.08)], .009, 'laiton', 5, L=9) for z in (z0+.35, z1-.4)]
        bx(-w, w, y-.01, y+.06, z0, z0+.045, m, .006, L=9); bx(-w, w, y-.01, y+.06, z1-.045, z1, m, .006, L=9); tube([(0, y-.016, z0+.12), (0, y-.016, z1-.12)], .007, 'laiton', 5, L=9); boule(0, y-.026, z0+(z1-z0)*.42, .018, 'laiton', (1, .8, 1.4), 7, 5)
    q4(-w, w, z0, z1, y+.14, 'noir')
    if not rid: return
    if LOIN: [q4(*sorted((s*.16, s*w)), z0, z1, y+.09, 'voile') for s in S2]; return
    for s in S2: X = np.linspace(0, 1, F_(13, 8)); nappe([[(s*(w-(w-.03)*u*np.interp(t, [0, .30, .42, 1], [.60, .36, .50, 1.])), y+.09+.018*math.sin(u*17)*(1-.3*t), z0+.02+(z1-z0-.05)*t) for u in X] for t in (0, .15, .30, .42, .6, .8, 1)], 'voile', vers=(0, -1, 0), L=9)
    [bx(-w+.05, w-.05, y+.075, y+.08, z1-.42+.0*i, z1-.40, 'nappeb', .001, L=9) for i in range(1)]
def persienne(x0, x1, y, z0, z1, m='teinte'):   # un vantail de bois à lames
    if LOIN: bx(x0, x1, y-.035, y, z0, z1, m); [bx(x0+.05, x1-.05, y-.040, y-.030, z, z+.05, 'teinte2') for z in np.linspace(z0+.1, z1-.15, 7)]; return
    e = .055; zm = z0+(z1-z0)*.46; [bx(a, b, y-.036, y, z0, z1, m, .006, L=9) for a, b in ((x0, x0+e), (x1-e, x1))]; [bx(x0+e-.005, x1-e+.005, y-.034, y-.002, a, b, m, .006, L=9) for a, b in ((z0, z0+.09), (zm-.035, zm+.035), (z1-.07, z1))]
    st = F_(.052, .10)
    for a, b in ((z0+.09, zm-.035), (zm+.035, z1-.07)):
        k = int((b-a)/st); h = (b-a)/k
        for i in range(k): z = a+i*h; nappe([[(x, yy, zz) for x in (x0+e-.004, x1-e+.004)] for yy, zz in ((y-.032, z), (y-.030, z+.008), (y-.006, z+h*1.12))], m, vers=(0, -1, .4), L=9)
    [bx(x0+.002, x0+.13, y-.043, y-.034, z, z+.035, 'fonte', .003, L=9) for z in (z0+.16, z1-.22)]
def volutes(x0, x1, y, z0, z1, n, m='fonte'):   # le garde-corps de fer forgé : barreaux, cœurs et volutes
    bx(x0, x1, y-.022, y+.022, z1-.03, z1, m, .008, L=9); bx(x0, x1, y-.010, y+.010, z0, z0+.02, m, .004, L=9); st = (x1-x0)/n; h = z1-z0
    if LOIN: [bx(x0+i*st-.010, x0+i*st+.010, y-.004, y+.004, z0, z1, m) for i in range(n+1)]; bx(x0, x1, y-.005, y+.005, z0+h*.62, z0+h*.66, m); return
    bx(x0, x1, y-.008, y+.008, z1-.17, z1-.152, m, .003, L=9); sg = F_(5, 4)
    for i in range(n+1): tube([(x0+i*st, y, z0), (x0+i*st, y, z1-.02)], .009, m, sg, L=9)
    for i in range(n):
        x = x0+(i+.5)*st; a = st/2-.012; tube([(x+min(a, .05)*math.cos(t), y, z1-.092+.05*math.sin(t)) for t in np.linspace(0, 2*pi, F_(11, 7))], .007, m, 4, L=9)
        if i % 2 == 0: tube([(x, y, z0), (x, y, z1-.16)], .008, m, 4, L=9); boule(x, y, z0+h*.40, .024, m, (1, .8, 1.4), 6, 4)
        else: [lisr([(x, y, z0+h*.08), (x+s*a*.85, y, z0+h*.24), (x+s*a*.9, y, z0+h*.42), (x+s*a*.35, y, z0+h*.50), (x+s*a*.30, y, z0+h*.38)], .008, m, sg, F_(4, 3)) for s in S2]; [lisr([(x, y, z0+h*.76), (x+s*a*.8, y, z0+h*.72), (x+s*a*.75, y, z0+h*.58), (x+s*a*.25, y, z0+h*.60)], .007, m, sg, F_(4, 3)) for s in S2]
def murs():
    G.objet(N('ea')); baie('mur'); w, b = W, .15   # l'encadrement mouluré au plâtre, la petite corniche
    profil([(w+b, Z0), (w+b, Z1+b), (-w-b, Z1+b), (-w-b, Z0)], [(0, 0), (0, .05)]+([(b, .05), (b, 0)] if LOIN else [(.025, .062), (.045, .042), (.10, .036), (.115, .018), (b, .012), (b, -.02)]), 'taille', ferme=False, L=.6)
    bande(-w-b-.10, w+b+.10, [(.02, Z1+b), (.05, Z1+b+.03), (.13, Z1+b+.09), (.15, Z1+b+.10), (.15, Z1+b+.14), (0, Z1+b+.17)] if not LOIN else [(.02, Z1+b), (.15, Z1+b+.1), (.15, Z1+b+.14), (0, Z1+b+.17)], 'taille')
    if not LOIN: [volute(s*(w+b*.55), -.05, Z1+b-.05, .055, s, 'sculpte', .05, 'yz') for s in S2]; q4(-w+.04, w-.04, .08, Z0-.14, -.004, 'mur'); profil([(-w+.02, .07), (w-.02, .07), (w-.02, Z0-.13), (-w+.02, Z0-.13)], [(0, 0), (.006, .014), (.026, .014), (.034, -.004)], 'taille', L=.8)
    G.objet(N('eao')); appui(w=W+.05)
    G.objet(N('eb')); baie('mur'); [bx(*sorted((s*W, s*(W+.13))), -.022, .02, Z0-.10, Z1+.13, 'taille', .008, L=.8) for s in S2]; bx(-W, W, -.022, .02, Z1, Z1+.13, 'taille', .008, L=.8); G.objet(N('ebo')); appui()   # le simple bandeau
    G.objet(N('ec')); baie('mur'); G.objet(N('eco')); appui()   # le linteau et les harpes de brique
    if LOIN: bx(-W-.14, W+.14, -.02, .02, Z1, Z1+.22, 'brique')
    else:
        nb = 15; [bx(-W-.16+i*(2*W+.32)/nb+.005, -W-.16+(i+1)*(2*W+.32)/nb-.005, -.024, .03, Z1, Z1+.215, ('brique', 'brique2', 'l8', 'brique')[(i*5) % 4], .005, L=9) for i in range(nb)]
        for s in S2: [bx(*sorted((s*W, s*(W+(.22 if (i//3) % 2 else .11)))), -.020, .02, Z0+i*.0705+.004, Z0+(i+1)*.0705-.004, ('brique', 'l8', 'brique2')[(i*7+(s > 0)) % 3], .004, L=9) for i in range(28)]
    G.objet(N('em')); baie('moel', mt='pierre'); G.objet(N('emo')); appui()   # le moellon apparent, sa baie de pierre harpée
    n = 7; e = (Z1-Z0)/n
    for s in S2: [bx(*sorted((s*W, s*(W+(.30 if i % 2 else .19)))), -.030, .02, Z0+i*e+.006, Z0+(i+1)*e-.006, 'pierre', .014 if not LOIN else .001, L=.7) for i in range(n)]
    [bx(a, b, -.032, .02, Z1, Z1+.26, 'pierre', .014 if not LOIN else .001, L=.7) for a, b in ((-W-.26, -.17), (.17, W+.26))]; bx(-.165, .165, -.06, .02, Z1-.02, Z1+.32, 'pierre', .02 if not LOIN else .001, L=.7)
    # derrière et sur les côtés : la petite fenêtre de cour, et le mur aveugle
    G.objet(N('ed')); w = .40; z0, z1 = .75, 2.15; baie('mur', w, z0, z1); G.objet(N('edo')); appui(z0, w); petitsbois(.12, w, z0, z1, 2, rid=False); LOIN or [q4(*sorted((s*.12, s*w)), z0, z1, .20, 'voile') for s in S2]
    G.objet(N('ev')); q4(-A_, A_, 0, HE, 0, 'mur', .9); LOIN or (bx(-.09, .09, -.02, .02, 2.2, 2.38, 'taille', .006, L=9), [bx(-.07, .07, -.026, -.016, 2.22+i*.04, 2.235+i*.04, 'noir', .001, L=9) for i in range(4)])
    G.objet(N('rv')); q4(-A_, A_, .5, HR, 0, 'mur', .9); G.objet(N('rvo')); bx(-A_, A_, -.05, .05, 0, .5, 'socle', .02, L=.8)
    G.objet(N('cord')); bande(-A_, A_, [(0, -.10), (.03, -.09), (.05, -.05), (.085, -.02), (.085, .03), (0, .06)], 'taille', False)
    G.objet(N('corn')); z = -.42; bande(-A_, A_, [(0, z), (.05, z+.02), (.05, z+.10), (.10, z+.15), (.12, z+.22), (.24, z+.30), (.28, z+.32), (.28, z+.40), (0, z+.42)] if not LOIN else [(0, z), (.12, z+.2), (.28, z+.32), (.28, z+.40), (0, z+.42)], 'taille', False)
    if not LOIN: [bx(x-.05, x+.05, -.22, -.04, z+.155, z+.26, 'taille', .012, L=9) for x in -A_+(np.arange(7)+.5)*P/7]
    G.objet(N('corno')); t = np.linspace(0, pi, F_(8, 5)); nappe([[(x, -.36-.085*math.cos(u), .10-.085*math.sin(u)) for u in t] for x in (-A_, A_)], 'zinc', vers=(0, -1, -.5)); nappe([[(x, -.36-.078*math.cos(u), .10-.078*math.sin(u)) for u in t] for x in (-A_, A_)], 'zinc2', vers=(0, .2, 1)); LOIN or [tube([(x, -.36-.092*math.cos(u), .10-.092*math.sin(u)) for u in t], .009, 'zinc2', 4, L=9) for x in (-.9, 0, .9)]; tube([(-A_, -.45, .10), (A_, -.45, .10)], .010, 'zinc', 4, L=9)
def ouvertures():
    G.objet(N('fen')); petitsbois(); G.objet(N('verre_f')); q4(-W+.04, W-.04, Z0+.04, Z1-.04, .155, 'miroir')
    G.objet(N('volet')); [persienne(*sorted((s*(W+.03), s*(W+.51))), -.035, Z0-.0, Z1+.02) for s in S2]
    G.objet(N('voleto')); LOIN or [(bx(s*(W+.44)-.012, s*(W+.44)+.012, -.10, .0, Z0-.05, Z0-.03, 'fonte', .003, L=9), boule(s*(W+.44), -.095, Z0-.005, .026, 'fonte', (1, .7, 1.4), 7, 5), [tube([(s*(W+.015), -.03, z), (s*(W+.015), -.03, z+.09)], .012, 'fonte', 5, L=9) for z in (Z0+.15, Z1-.22)]) for s in S2]
    if LOIN: bx(-W, W, .16, .17, Z0, Z0+.02, 'noir')
    G.objet(N('volc')); [persienne(*sorted((s*.006, s*W)), .045, Z0+.01, Z1-.01) for s in S2]
    G.objet(N('gca')); volutes(-W-.02, W+.02, -.10, Z0+.04, Z0+.88, 6); [bx(*sorted((s*(W+.02), s*(W+.005))), -.10, .02, z, z+.02, 'fonte', .003, L=9) for s in S2 for z in (Z0+.05, Z0+.84)]
    G.objet(N('gcb')); x0, x1, y = -W-.02, W+.02, -.10; a, b = Z0+.42, Z0+.92; bx(x0, x1, y-.02, y+.02, b-.03, b, 'fonte', .008, L=9); bx(x0, x1, y-.009, y+.009, a, a+.018, 'fonte', .003, L=9)   # la petite barre d'appui à losanges
    for i in range(4 if LOIN else 6):
        n = 4 if LOIN else 6; c = x0+(i+.5)*(x1-x0)/n; h = (x1-x0)/n/2; tube([(c-h, y, (a+b)/2), (c, y, b-.03), (c+h, y, (a+b)/2), (c, y, a+.01), (c-h, y, (a+b)/2)], .008, 'fonte', 4, L=9); LOIN or boule(c, y, (a+b)/2, .022, 'fonte', (1, .6, 1), 7, 5)
    [bx(*sorted((s*(W+.02), s*(W+.005))), y, .02, z, z+.02, 'fonte', .003, L=9) for s in S2 for z in (a, b-.03)]
    G.objet(N('balc')); d = .62; bande(-A_, A_, [(0, Z0-.24), (d-.10, Z0-.22), (d-.05, Z0-.17), (d, Z0-.13), (d, Z0-.07), (d-.02, Z0-.05)], 'pierre', False); nappe([[(x, y, Z0-.05) for x in (-A_, A_)] for y in (-d+.02, 0)], 'pierre', vers=(0, 0, 1)); volutes(-A_, A_, -d+.06, Z0-.02, Z0+.90, 14)   # le balcon filant, ses consoles de fonte
    for s in S2: LOIN or (lisr([(s*.86, -.02, Z0-.75), (s*.86, -.16, Z0-.60), (s*.86, -.20, Z0-.42), (s*.86, -d+.14, Z0-.25)], .022, 'fonte', 6, 5), volute(s*.86, -.16, Z0-.38, .10, 1, 'fonte', .045), bx(s*.86-.02, s*.86+.02, -d+.08, 0, Z0-.27, Z0-.24, 'fonte', .004, L=9))
    if LOIN: [bx(s*.86-.03, s*.86+.03, -.35, 0, Z0-.5, Z0-.24, 'fonte') for s in S2]
    G.objet(N('jard')); bx(-.52, .52, -.33, -.13, Z0+.02, Z0+.20, 'terre', .02, L=9); LOIN or bx(-.54, .54, -.345, -.115, Z0+.18, Z0+.21, 'terre', .01, L=9); r = np.random.default_rng(21)   # la jardinière : les géraniums-lierres qui retombent
    if LOIN: [boule(-.44+.147*i, -.25-.05*(i % 2), Z0+.26-.10*(i % 2), .12, ('feuille', 'gera', 'feuille2', 'gera2', 'gera', 'feuille', 'gera2')[i], (1, .9, 1), 5, 3) for i in range(7)]
    else:
        for i in range(F_(120, 46)): p = (r.uniform(-.52, .52), -.23+r.uniform(-.12, .10), Z0+.20); a = r.uniform(0, 6.3); u = r.uniform(.3, 1.); q = (p[0]+.12*u*math.cos(a), p[1]-.16*u*abs(math.sin(a)), p[2]+.20*u*r.uniform(-.9, 1)); feuille(q, (math.cos(a), -abs(math.sin(a))-.2, r.uniform(-.4, .8)), .075*F_(1, 1.5), .07*F_(1, 1.5), ('feuille', 'feuille2')[i % 2], 0, .1)
        for i in range(F_(34, 18)): a = r.uniform(0, 6.3); u = r.uniform(.4, 1.1); q = (r.uniform(-.5, .5)+.06*math.cos(a), -.27-.13*u*abs(math.sin(a)), Z0+.22+.24*u*r.uniform(-.8, 1)); [boule(q[0]+r.normal(0, .020), q[1]+r.normal(0, .018), q[2]+r.normal(0, .016), .021, ('gera', 'gera2', 'gera', 'blanc')[i % 4], nu=5, nv=3) for _ in range(F_(6, 4))]
RH, RD = 2.9, 4.5   # le toit : de l'égout au faîte
def lucarne(m, y0, z0, w=.42, h=1.15, joue='zinc2'):   # le chien-assis : la fenêtre de bois, son petit fronton, ses joues
    [bx(*sorted((s*w, s*(w+.10))), y0-.04, y0+.06, z0, z0+h, 'blanc', .01, L=9) for s in S2]; bx(-w-.14, w+.14, y0-.08, y0+.06, z0-.08, z0, 'blanc', .012, L=9); e = w+.24; zt = z0+h; bx(-w-.12, w+.12, y0-.06, y0+.08, zt, zt+.10, 'blanc', .012, L=9)
    pl([(-e+.06, y0-.03, zt+.10), (e-.06, y0-.03, zt+.10), (0, y0-.03, zt+.46)], 'blanc'); [nappe([[(0, y, zt+.52), (s*(e+.04), y, zt+.05)] for y in (y0-.16, y0+2.4)], m, vers=(s*.4, 0, 1)) for s in S2]; [bx(*sorted((s*(w+.02), s*(w+.09))), y0+.03, y0+2.0, z0-.2, zt+.06, joue, .004, L=9) for s in S2]
    if not LOIN:
        for s in S2: G.add([(0, y0-.17, zt+.53), (s*(e+.05), y0-.17, zt+.05), (s*(e+.05), y0-.17, zt-.03), (0, y0-.17, zt+.44)], [np.array([[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0]])], 'blanc', L=9, ang=20); nappe([[(0, y, zt+.44), (s*(e+.05), y, zt-.03)] for y in (y0-.17, y0-.02)], 'blanc', vers=(0, 0, -1), L=9)
        boule(0, y0-.05, zt+.24, .055, 'blanc', (1, .4, 1), 10, 6)
    with G.at(0, y0, 0): petitsbois(.0, w, z0, zt, 2)
def toits():
    r = np.random.default_rng(9)
    for nm, lu in (('rz', 1), ('rzn', 0)):   # le zinc : le brisis raide à joints debout, le terrasson
        G.objet(N(nm)); pt = [(-.42, .13), (-.10, .20), (.72, 2.05), (.80, 2.12), (RD, RH)]; nappe([[(x, y, z) for x in (-A_, A_)] for y, z in pt], 'zinc', vers=(0, -.4, 1)); tube([(-A_, .74, 2.08), (A_, .74, 2.08)], .055, 'zinc2', F_(8, 4), L=9)
        for i in range(5):
            x = -A_+(i+.5)*P/5
            for (y0, z0), (y1, z1) in ((pt[1], pt[2]), (pt[3], pt[4])):
                if lu and abs(x) < .6 and y0 < .5: continue
                nn = np.array([-(z1-z0), y1-y0]); nn = nn/np.linalg.norm(nn)*.045; G.add([(x-.022, y0, z0), (x-.012, y0+nn[0], z0+nn[1]), (x+.012, y0+nn[0], z0+nn[1]), (x+.022, y0, z0), (x-.022, y1, z1), (x-.012, y1+nn[0], z1+nn[1]), (x+.012, y1+nn[0], z1+nn[1]), (x+.022, y1, z1)], [np.array([[0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [0, 1, 2, 3]])], 'zinc2', L=9, dehors=True)
        if not LOIN: [nappe([[(x, .80+(RD-.80)*t+d_, 2.12+(RH-2.12)*t+e_) for x in (-A_, A_)] for d_, e_ in ((0, 0), (.0, .016), (.10, .036))], 'zinc2', vers=(0, -1, .3), L=9) for t in (.33, .68)]
        tube([(-A_, RD, RH), (A_, RD, RH)], .07, 'zinc2', F_(8, 4), L=9)
        if lu: lucarne('zinc', .02, .55)
    for nm, lu in (('rt', 1), ('rtn', 0)):   # la tuile plate
        G.objet(N(nm)); sl = math.hypot(RD+.42, RH-.10); V = [(x, -.42+(RD+.42)*t, .10+(RH-.10)*t-.05*math.sin(pi*t)) for t in np.linspace(0, 1, 5) for x in (-A_, A_)]; nappe(np.array(V).reshape(5, 2, 3), 'tuile', uv=[(x, sl*t) for t in np.linspace(0, 1, 5) for x in (-A_, A_)], vers=(0, -.4, 1), L=1.3)
        if not LOIN: n = 16; [bx(-A_+i*P/n+.004, -A_+(i+1)*P/n-.004, -.445, -.28, .075+r.normal(0, .004), .115, ('faite', 'tomette', 'tomettef')[i*5 % 3], .004, L=9) for i in range(n)]
        nappe([[(x, -.42, .06), (x, 0, .16)] for x in (-A_, A_)], 'boisf', vers=(0, 0, -1)); n = F_(7, 2); [tube([(-A_+(i+.5)*P/n-P/n*.52, RD, RH-.02), (-A_+(i+.5)*P/n+P/n*.52, RD, RH+.01)], .115, ('faite', 'tomette')[i % 2], F_(9, 5), L=9) for i in range(n)]
        if lu: lucarne('zinc' if False else 'faite', .62, .86, .40, 1.05, 'taille')
    G.objet(N('verre_lz')); q4(-.38, .38, .60, 1.65, .045, 'miroir'); G.objet(N('verre_lt')); q4(-.36, .36, .91, 1.86, .645, 'miroir')
def maison_rdc():
    G.objet(N('rf')); baie('mur', W, 1.0, 2.75, HR); q = [(W+.15, 1.), (W+.15, 2.9), (-W-.15, 2.9), (-W-.15, 1.)]; profil(q, [(0, 0), (0, .04), (.13, .03), (.15, -.01)], 'taille', ferme=False, L=.7); G.objet(N('rfo')); bx(-A_, A_, -.05, .05, 0, .5, 'socle', .02, L=.8); appui(1.0, W+.04); petitsbois(.13, W, 1.0, 2.75, 3)
    for x in np.linspace(-W+.07, W-.07, 7 if not LOIN else 5): tube([(x, -.02, 1.0), (x, -.02, 2.75)], .011 if not LOIN else .014, 'fonte', F_(6, 3), L=9)
    for z in (1.22, 1.9, 2.5): bx(-W, W, -.034, -.006, z-.011, z+.011, 'fonte', .003, L=9)
    LOIN or [volute(s*.11, -.03, 1.56, .095, s, 'fonte', .02, 'xz', q_) for s in S2 for q_ in S2]
    G.objet(N('volr')); [persienne(*sorted((s*(W+.17), s*(W+.66))), -.045, 1.0, 2.78) for s in S2]
    w, zt = .56, 2.78; G.objet(N('rp')); [q4(*sorted((s*w, s*A_)), 0, HR, 0, 'mur', .8) for s in S2]; q4(-w, w, zt, HR, 0, 'mur'); bx(-.98, .98, -.42, .02, 3.04, 3.12, 'taille', .02, L=.8)   # la porte : le chambranle de pierre, l'auvent, les marches
    G.objet(N('rpo')); [bx(*sorted((s*w, s*(w+.20))), -.06, .16, 0, zt, 'pierre', .015, L=.8) for s in S2]; bx(-w-.20, w+.20, -.07, .16, zt, zt+.24, 'pierre', .018, L=.8); [bx(*sorted((s*(w+.20), s*A_)), -.05, .05, 0, .5, 'socle', .02, L=.8) for s in S2]; bx(-.78, .78, -.42, .16, 0, .14, 'socle', .02, L=.8); q4(-w, w, .14, zt, .30, 'noir'); bx(-w, w, .10, .16, 2.24, 2.32, 'boisf', .01, L=9); LOIN or [console(s*.80, 3.04, .34, .36, .09) for s in S2]
    LOIN or [tube([(0, .12, 2.32), (.50*math.cos(u), .12, 2.32+.42*math.sin(u))], .010, 'fonte', 5, L=9) for u in np.linspace(.2, pi-.2, 7)]; LOIN or tube([(.30*math.cos(u), .12, 2.32+.24*math.sin(u)) for u in np.linspace(0, pi, 11)], .010, 'fonte', 5, L=9)
    LOIN or (tube([(.36, .02, 1.14), (.36, -.03, 1.14)], .03, 'laiton', 8, L=9), boule(.36, -.04, 1.14, .038, 'laiton', nu=10, nv=7), bx(-.13, .13, .04, .055, 1.24, 1.30, 'laiton', .004, L=9), tube([(.05*math.cos(t), .02, 1.62+.07*math.sin(t)) for t in np.linspace(-pi*1.05, .05, 9)], .012, 'laiton', 6, L=9), bx(.80, .96, -.02, .01, 1.75, 1.93, 'email', .004, L=9))
    G.objet(N('porte')); bx(-w+.005, w-.005, .08, .13, .14, 2.24, 'teinte', .008, L=.8)
    for s in S2:
        for a, b in ((.26, .92), (1.06, 2.12)):
            with G.at(s*w/2, .08, 0): c = w/2-.06; profil([(-c, a), (c, a), (c, b), (-c, b)], [(0, 0), (.006, .024), (.026, .024), (.038, .002), (.07, .002), (.11, .020)] if not LOIN else [(0, 0), (.03, .02), (.07, 0)], 'teinte', L=.8); LOIN or q4(-c+.11, c-.11, a+.11, b-.11, -.02, 'teinte')
    bx(-.022, .022, .05, .09, .16, 2.22, 'teinte2', .008, L=9)
    G.objet(N('pil')); bx(-.16, .16, -.03, .05, .45, HR, 'taille', .012, L=.8); G.objet(N('pilo')); bx(-.19, .19, -.06, .05, 0, .45, 'socle', .02, L=.8)   # la chaîne d'angle au rez-de-chaussée
def devantures():
    E = A_-.15; y = -.02
    def pilastres():
        for s in S2:
            bx(*sorted((s*A_, s*(E-.01))), y-.13, .06, 0, 3.16, 'teinte', .008, L=.9); bx(*sorted((s*A_, s*(E-.035))), y-.16, .06, 0, .32, 'teinte', .012, L=.9); bx(*sorted((s*A_, s*(E-.045))), y-.18, .06, 3.0, 3.16, 'teinte', .016, L=.9)
            if not LOIN:
                with G.at(s*(A_-.075), y-.13, 0): profil([(-.045, .44), (.045, .44), (.045, 2.86), (-.045, 2.86)], [(0, 0), (.003, .012), (.012, .012), (.018, .002), (.018, -.012)], 'teinte', L=.9); boule(0, -.012, 2.93, .022, 'or', (1.3, .6, 1), 8, 5)
    def imposte(z0=2.56, z1=3.0, n=6): bx(-E, E, y-.03, .05, z0-.035, z0+.035, 'teinte', .01, L=.9); bx(-E, E, y-.05, .06, z1-.02, 3.18, 'teinte', .01, L=.9); LOIN or [bx(x-.013, x+.013, y, .035, z0, z1, 'teinte', .006, L=9) for x in np.linspace(-E, E, n+1)[1:-1]]
    def soubassement(z=.66, n=3):
        bx(-E, E, y-.05, .05, 0, .15, 'teinte2', .01, L=.9); bx(-E, E, y, .05, .10, z-.04, 'teinte', .01, L=.9); bx(-E, E, y-.10, .09, z-.05, z+.02, 'teinte', .018, L=.9)
        if not LOIN:
            for i in range(n): c = -E+(i+.5)*2*E/n; h = E/n-.05; profil([(c-h, .21), (c+h, .21), (c+h, z-.10), (c-h, z-.10)], [(0, .02), (.006, .042), (.022, .042), (.030, .022), (.05, .034), (.09, .034)], 'teinte', L=.9)
    G.objet(N('dv')); pilastres(); soubassement(); imposte(); LOIN or [bx(x-.022, x+.022, y-.02, .04, .66, 2.56, 'teinte', .010, L=.9) for x in (-E/3, E/3)]; LOIN and bx(-.02, .02, y, .03, .66, 2.56, 'teinte')
    G.objet(N('dw')); pilastres(); soubassement(.86, 4); imposte(2.98, 3.02, 1); [bx(x-.016, x+.016, y-.01, .04, .86, 3.0, 'teinte', .007, L=9) for x in np.linspace(-E, E, 7 if not LOIN else 4)[1:-1]]; [bx(-E, E, y-.006, .036, z-.016, z+.016, 'teinte', .007, L=9) for z in np.linspace(.86, 3.0, 6 if not LOIN else 4)[1:-1]]; bx(-.034, .034, y-.03, .045, .86, 3.0, 'teinte', .01, L=.9)   # la vitrine rustique à petits carreaux
    G.objet(N('dvp')); pilastres(); imposte(); a = .47; bx(-A_+.02, A_-.02, y-.26, .30, 0, .09, 'socle', .02, L=.9)
    for s in S2:
        f = lambda p, q: sorted((s*p, s*q)); bx(*f(E, a+.05), y, .05, .09, .66, 'teinte', .01, L=.9); bx(*f(E, a+.05), y-.07, .07, .62, .68, 'teinte', .014, L=.9); bx(*f(a+.06, a-.005), y-.035, .07, .09, 2.56, 'teinte', .01, L=.9); bx(*f(a+.005, a-.10), .025, .07, .09, 2.50, 'teinte2', .01, L=.9); LOIN or [bx(*f(E, a+.05), y, .03, z-.013, z+.013, 'teinte', .006, L=9) for z in (1.32, 1.95)]
        if not LOIN: c = (E+a+.05)/2; h = (E-a-.05)/2-.04; profil([(s*c-h, .19), (s*c+h, .19), (s*c+h, .56), (s*c-h, .56)], [(0, .02), (.005, .04), (.018, .04), (.026, .022)], 'teinte', L=.9)
    bx(-a, a, .025, .07, .09, .74, 'teinte2', .01, L=.9); bx(-a, a, .025, .07, 2.38, 2.50, 'teinte2', .01, L=.9); LOIN or [bx(-a+.09, a-.09, .03, .06, z-.012, z+.012, 'teinte2', .005, L=9) for z in (1.28, 1.83)]; LOIN or bx(-.012, .012, .03, .06, .74, 2.38, 'teinte2', .005, L=9)
    if not LOIN: tube([(-.40, -.025, .95), (-.40, -.06, 1.0), (-.40, -.06, 1.28), (-.40, -.025, 1.33)], .012, 'laiton', 6, L=9); bx(-a+.11, a-.11, .012, .027, .13, .28, 'laiton', .004, L=9); bx(.14, .36, .018, .024, 1.92, 2.18, 'ivoire', .002, L=9); [bx(.17, .33, .013, .019, z, z+.012, 'charbon', .001, L=9) for z in (1.98, 2.02, 2.06, 2.12)]
    G.objet(N('band')); bx(-A_, A_, -.20, 0, 3.16, 3.62, 'teinte', .001, L=.9); bande(-A_, A_, [(.20, 3.60), (.24, 3.62), (.27, 3.67), (.34, 3.72), (.36, 3.75), (.36, 3.80), (.05, 3.84)] if not LOIN else [(.2, 3.6), (.36, 3.75), (.36, 3.8), (.05, 3.84)], 'teinte', False); bande(-A_, A_, [(.20, 3.13), (.23, 3.15), (.23, 3.19), (.20, 3.21)], 'teinte', False)
    if not LOIN: [bx(-A_, A_, -.208, -.198, z, z+.012, 'or', .002, L=9) for z in (3.245, 3.548)]; [bx(x-.03, x+.03, -.30, -.19, 3.62, 3.70, 'teinte', .01, L=9) for x in -A_+(np.arange(10)+.5)*P/10]
    G.objet(N('cons')); bx(-.13, .13, -.24, .02, 3.12, 3.66, 'teinte', .02, L=.8); LOIN or (console(0, 3.70, .52, .34, .20) if False else (volute(-.135, -.22, 3.54, .085, 1, 'teinte', .05), volute(.135, -.22, 3.54, .085, 1, 'teinte', .05), acanthe(0, -.24, 3.16, .34, .22, 'or'), bx(-.16, .16, -.38, .02, 3.66, 3.86, 'teinte', .02, L=.8)))
    G.objet(N('verre_d')); q4(-E, E, .12, 3.0, .022, 'miroir')
    for nm, ray in (('store', 0), ('storr', 1)):   # la banne de toile, unie ou rayée ; son lambrequin festonné, ses bras
        G.objet(N(nm)); a = A_; nr = 13 if ray else 1; q = lambda t: (-.24-1.25*t, 3.12-.60*t-.05*math.sin(pi*t)); T = (0, .25, .5, .75, 1)
        for i in range(nr):
            x0, x1 = -a+i*P/nr, -a+(i+1)*P/nr; m, m2 = (('teinte', 'teinte2') if i % 2 == 0 else ('ivoire', 'ivoire')); XX = np.linspace(x0, x1, 2 if ray or LOIN else 9); nappe([[(x, *q(t)) for x in XX] for t in (T if not LOIN else (0, .5, 1))], m, vers=(0, -.4, 1), L=9 if LOIN else .6); XB = np.linspace(x0, x1, 9 if not LOIN else 2) if ray else np.linspace(-a, a, 97 if not LOIN else 2); nn = 13
            nappe([[(x, q(1)[0]-.004-.006*k, q(1)[1]-k*(.24+(.05*abs(math.sin((x+a)/P*nn*pi)) if not LOIN else 0))) for x in XB] for k in (0, .82, 1)], m2, vers=(0, -1, 0), L=9)
        bx(-a, a, q(1)[0]-.02, q(1)[0]+.03, q(1)[1]-.015, q(1)[1]+.025, 'blanc', .008, L=9); tube([(-a, -.22, 3.14), (a, -.22, 3.14)], .055, 'blanc', 7, L=9); LOIN or [tube([(s*(a-.10), -.22, 2.75), (s*(a-.16), -.80, 2.62), (s*(a-.10), q(1)[0]+.03, q(1)[1])], .014, 'blanc', 5, L=9) for s in S2]
def damier_(x0, x1, y0, y1, z, nx, ny, a, b, L=9): nappe([[(x, y, z) for x in (x0, x1)] for y in (y0, y1)], a, vers=(0, 0, 1), L=.8); LOIN or [nappe([[(x0+(i+u)*(x1-x0)/nx, y0+(j+v)*(y1-y0)/ny, z+.003) for u in (0, 1)] for v in (0, 1)], b, vers=(0, 0, 1), L=9) for i in range(nx) for j in range(ny) if (i+j) % 2]
CEL = [(i % 4/4, 1-(i//4+1)*.1875, .25, .1875) for i in range(12)]+[((i % 6)/6, 1-.5625-(i//6+1)*.21875, 1/6, .21875) for i in range(12)]   # les 24 toiles de la planche
def toile(x, z, a, b, k, y=0, cadre_='or', e=.05):   # une toile peinte (demi-largeur a, demi-hauteur b), son cadre
    u, v, du, dv_ = CEL[k % 24]; g = .012; uv = [(u+du*(g+(1-2*g)*p), v+dv_*(g+(1-2*g)*q)) for p, q in ((0, 0), (1, 0), (1, 1), (0, 1))]; y0_ = y-.022; pl([(x-a, y0_, z-b), (x+a, y0_, z-b), (x+a, y0_, z+b), (x-a, y0_, z+b)], 'toile', uv)
    if cadre_:
        with G.at(x, y, z): profil([(-a-e, -b-e), (a+e, -b-e), (a+e, b+e), (-a-e, b+e)], [(0, 0), (0, .03), (e*.35, .045), (e*.75, .025), (e, .014)] if not LOIN else [(0, 0), (0, .03), (e, .014)], cadre_, L=9)
    else: bx(x-a, x+a, y-.011, y+.012, z-b, z+b, 'lin', .001, L=9)
def paysage(x, z, h, k, **o): toile(x, z, h*4/3, h, k % 12, **o)
def portrait(x, z, h, k, **o): toile(x, z, h*.761, h, 12+k % 12, **o)
def salle(sol, haut, bas, plaf='creme', prof=3.2):   # une pièce continue d'une travée à l'autre
    a = A_; {'tomette': lambda: damier_(-a, a, .05, prof, .10, 10, 12, 'tomette', 'tomettef'), 'damier': lambda: damier_(-a, a, .05, prof, .10, 8, 10, 'creme', 'carreau2'), 'chene': lambda: (nappe([[(x, y, .10) for x in (-a, a)] for y in np.linspace(.05, prof, 5)], 'chene', vers=(0, 0, 1)), LOIN or [bx(-a, a, .05+i*.21, .056+i*.21, .10, .1015, 'chenef', .0005, L=9) for i in range(15)])}[sol]()
    nappe([[(x, y, 3.42) for x in np.linspace(-a, a, 4)] for y in np.linspace(.05, prof, 5)], plaf, vers=(0, 0, -1)); nappe([[(x, prof, z) for x in np.linspace(-a, a, 4)] for z in np.linspace(.1, 3.42, 6)], haut, vers=(0, -1, 0))
    if bas: bx(-a, a, prof-.04, prof, .1, 1.15, bas, .001, L=.7); bx(-a, a, prof-.08, prof, 1.13, 1.20, bas, .015, L=.8); LOIN or [profil_v(x, prof-.04, bas) for x in (-a+P/8, -a+3*P/8, a-3*P/8, a-P/8)]
def profil_v(x, y, m):
    with G.at(x, y, 0): profil([(-.27, .22), (.27, .22), (.27, 1.04), (-.27, 1.04)], [(0, 0), (.006, .018), (.025, .018), (.035, .002)], m, L=9)
def carafe(x, y, z): LOIN or lathe(x, y, z, [(.040, 0), (.046, .02), (.044, .10), (.022, .16), (.024, .22), (.032, .24)], 'miroir', 8, L=9)
def table_nappe(x, y, z, a=.36, m='napper'):   # la table carrée, sa nappe à carreaux, le couvert, la bougie dans la bouteille
    n = F_(10, 6) if not LOIN else 2; zt = z+.75; c = 2*a/n; [pl([(x-a+i*c, y-a+j*c, zt), (x-a+(i+1)*c, y-a+j*c, zt), (x-a+(i+1)*c, y-a+(j+1)*c, zt), (x-a+i*c, y-a+(j+1)*c, zt)], m if (i+j) % 2 == 0 else 'nappeb') for i in range(n) for j in range(n)]
    for s in range(4):
        with G.at(x, y, 0, rz=s*pi/2):
            for i in range(n):
                for k in range(3 if not LOIN else 1): h0, h1 = zt-k*.085*(1 if not LOIN else 3), zt-(k+1)*.085*(1 if not LOIN else 3); f = lambda i_, h: -a-.05*(zt-h)-.018*math.sin(i_*1.9)*(zt-h)/.25; pl([(-a+i*c, f(i, h1), h1), (-a+(i+1)*c, f(i+1, h1), h1), (-a+(i+1)*c, f(i+1, h0), h0), (-a+i*c, f(i, h0), h0)], m if (i+k) % 2 else 'nappeb')
    [bx(x+s*(a-.05)-.02, x+s*(a-.05)+.02, y+t*(a-.05)-.02, y+t*(a-.05)+.02, z, zt-.02, 'bois', .004, L=9) for s in S2 for t in S2]
    if LOIN: return
    for s in S2: lathe(x+s*.19, y, zt, [(.03, 0), (.095, .006), (.105, .014), (.09, .012), (0, .006)], 'blanc', 14, L=9); bx(x+s*.19-.008, x+s*.19+.004, y-.17, y-.12+.0, zt, zt+.006, 'etain', .002, L=9); lathe(x+s*.10, y+.17, zt, [(.028, 0), (.006, .012), (.006, .06), (.034, .10), (.030, .15)], 'miroir', 8, L=9)
    lathe(x, y+.02, zt, [(.036, 0), (.036, .16), (.014, .22), (.014, .27)], 'bout', 9, L=9); tube([(x, y+.02, zt+.26), (x, y+.02, zt+.36)], .012, 'nappeb', 6, L=9); boule(x, y+.02, zt+.38, .012, 'lampe', (1, 1, 2), 6, 5); [tube([(x+.014*math.cos(q), y+.02+.014*math.sin(q), zt+.26), (x+.020*math.cos(q), y+.02+.020*math.sin(q), zt+.20)], .006, 'nappeb', 4, L=9) for q in (0, 2, 4)]
    [boule(x-.05+.07*i, y-.20, zt+.028, .030, 'pain', (1.3, .8, .8), 7, 5) for i in range(2)]
def chaisep(x, y, z, a, m='bois'):   # la chaise paillée
    with G.at(x, y, z, rz=a):
        t_ = lambda *Q, r=.015: tube(Q, r, m, F_(6, 4) if not LOIN else 3, L=9)
        for s in S2: t_((s*.19, -.18, 0), (s*.18, -.17, .45)); t_((s*.18, .18, 0), (s*.175, .18, .46), (s*.18, .235, .92)); LOIN or t_((s*.185, -.17, .20), (s*.178, .18, .20), r=.009)
        LOIN or (t_((-.18, -.175, .26), (.18, -.175, .26), r=.009), t_((-.18, -.175, .14), (.18, -.175, .14), r=.009)); [bx(-.17, .17, .200+.02*i, .214+.02*i, z_, z_+.055, m, .006, L=9) for i, z_ in enumerate((.60, .72, .84))]
        nappe([[(u*.20, v*.19, .462-.014*(1-u*u)*(1-v*v)) for u in np.linspace(-1, 1, F_(5, 3))] for v in np.linspace(-1, 1, F_(5, 3))], 'paille', vers=(0, 0, 1), L=9); [bx(-.20, .20, *sorted((s*.19, s*.165)), .43, .468, 'paille', .008, L=9) for s in S2]; [bx(*sorted((s*.20, s*.175)), -.19, .19, .43, .468, 'paille', .008, L=9) for s in S2]
        if not LOIN: [tube([(s*.19*1.0, t*.18, .470), (0, 0, .458)], .005, 'pain', 4, L=9) for s in S2 for t in S2]
def interieurs():
    a = A_
    G.objet(N('i_cab')); salle('tomette', 'creme', 'lambris')   # le cabaret-restaurant : les poutres, les nappes à carreaux, les toiles laissées par les peintres
    [bx(-a, a, y-.07, y+.07, 3.22, 3.42, 'boisf', .015, L=.8) for y in (.6, 1.5, 2.4)]; bx(-a, a, 2.70, 3.14, .1, .55, 'rouge', .04, L=.7); bx(-a, a, 3.02, 3.15, .5, 1.02, 'rouge', .04, L=.7)
    for x, y in ((-.65, 2.25), (.65, 2.25), (0, .85)): table_nappe(x, y, .1); chaisep(x-.0, y-.55, .1, pi) if y > 2 else [chaisep(x+s*.62, y, .1, s*pi/2) for s in S2]
    paysage(-.70, 2.05, .27, 0, y=3.18); portrait(.02, 2.10, .34, 0, y=3.18); paysage(.74, 2.02, .27, 4, y=3.18); portrait(-.30, 2.92, .20, 3, y=3.18); paysage(.40, 2.86, .19, 10, y=3.18)
    globe(-.65, 1.5, 2.62, .11); globe(.65, 1.5, 2.62, .11)
    G.objet(N('i_bar')); salle('damier', 'creme', 'lambrisv')   # le café : le zinc, les bouteilles, la machine
    bx(-a, a, 3.0, 3.16, 1.28, 2.95, 'boisf', .02, L=.8); nappe([[(x, 2.99, z) for x in (-a, a)] for z in (1.36, 2.88)], 'miroir', vers=(0, -1, 0)); [bx(-a, a, 2.84, 3.01, z, z+.03, 'bois', .008, L=.8) for z in (1.34, 1.80, 2.26)]; LOIN or [bouteille(x, 2.92, z+.03, int(R_.integers(9))) for z in (1.34, 1.80, 2.26) for x in np.arange(-a+.06, a, F_(.10, .19))]
    bx(-a, a, 1.95, 2.42, .1, 1.12, 'lambris', .001, L=.8); bx(-a, a, 1.87, 2.48, 1.12, 1.18, 'etain', .02, L=.8); tube([(-a, 1.82, .32), (a, 1.82, .32)], .022, 'laiton', F_(7, 4), L=9); LOIN or [profil_v(x, 1.95, 'lambris') for x in (-a+P/8, -a+3*P/8, a-3*P/8, a-P/8)]
    for x in (-.9, -.3, .3, .9): lathe(x, 1.55, .1, [(.17, 0), (.16, .02), (.022, .05), (.022, .66), (.15, .68), (.17, .71), (.16, .76), (0, .78)], 'laiton' if False else 'rouge', F_(12, 8) if not LOIN else 6, L=9)
    bx(-.95, -.40, 2.05, 2.38, 1.18, 1.60, 'etain', .05, L=.6); LOIN or ([tube([(x, 2.03, 1.38), (x, 1.95, 1.34)], .02, 'noir', 6, L=9) for x in (-.8, -.55)], [tube([(x, 2.2, 1.18), (x, 2.2, 1.46), (x, 2.06, 1.50)], .022, 'laiton', 7, L=9) for x in (.35, .55)], [lathe(.75+.09*k, 2.12, 1.18, [(.026, 0), (.006, .02), (.006, .07), (.03, .10), (.028, .16)], 'miroir', 7, L=9) for k in range(4)], [lathe(x, 2.1, 1.18, [(.05, 0), (.055, .01), (.02, .012), (.032, .03), (.034, .055), (0, .04)], 'blanc', 9, L=9) for x in (-.2, -.05, .1)])
    for x in (-.65, .65): gueridon(x, .75, .1); [chaise(x+s*.42, .75, .1, s*pi/2) for s in S2]
    globe(-.65, 1.1, 2.70, .12); globe(.65, 1.1, 2.70, .12)
    G.objet(N('i_ate')); salle('chene', 'ivoire', None, 'nappeb')   # la galerie : les toiles dans leurs cadres, le chevalet, la banquette
    bx(-a, a, 3.10, 3.2, .1, .24, 'nappeb', .01, L=.9)
    for i, (x, z, h) in enumerate(((-.82, 2.42, .30), (.02, 2.46, .27), (.84, 2.42, .30))): paysage(x, z, h, i*5+1, y=3.18)
    for i, x in enumerate((-1.02, -.50, .02, .54, 1.04)): portrait(x, 1.42, .29, i*5+2, y=3.18, cadre_=('or', 'boisf')[i % 2])
    for x, k in ((-.72, 6), (.70, 10)): chevalet(x, .62, .1, 0, k, .34)
    bx(-.55, .55, 1.6, 2.0, .42, .54, 'rouge', .04, L=.7); [bx(x-.03, x+.03, y-.03, y+.03, .1, .43, 'bois', .005, L=9) for x in (-.45, .45) for y in (1.68, 1.92)]
    LOIN or [(tube([(x, 2.55, 3.42), (x, 2.55, 3.25)], .012, 'fonte', 5, L=9), lathe(x, 2.60, 3.12, [(.055, 0), (.05, .10), (.02, .15)], 'fonte', 8, L=9)) for x in (-.85, 0, .85)]; globe(0, 1.4, 2.95, .10); LAMPES[G.cur] += [(-.8, 2.4, 2.9), (.8, 2.4, 2.9)]
    G.objet(N('i_vin')); salle('chene', 'creme', None)   # le caviste-épicier : les casiers, les tonneaux, les jambons, les bocaux
    bx(-a, a, 2.80, 3.2, .1, 2.75, 'boisf', .001, L=.8)
    for i in range(7 if not LOIN else 4):
        for j in range(5 if not LOIN else 3): nx, nz = (7, 5) if not LOIN else (4, 3); x, z = -a+(i+.5)*P/nx, .30+(j+.5)*2.35/nz; h = P/nx/2-.03; q4(x-h, x+h, z-2.35/nz/2+.03, z+2.35/nz/2-.03, 2.79, 'noir'); LOIN or [lathe_y(x+dx, 2.62, z+dz, ('bout', 'ambre', 'bout', 'rouge')[(i+j*3+q) % 4]) for q, (dx, dz) in enumerate(((-.09, -.15), (.0, -.15), (.09, -.15), (-.045, -.07), (.045, -.07), (0, .01)))]
    for x in (-.80, .78): lathe(x, 1.55, .1, [(.26, 0), (.31, .18), (.33, .42), (.31, .66), (.26, .84), (.25, .82), (0, .82)], 'bois', F_(16, 9), L=.7); [lathe(x, 1.55, .1, [(r_+.008, z-.025), (r_+.012, z+.025)], 'fonte', F_(16, 9), ferme=False, L=9) for r_, z in ((.30, .14), (.322, .30), (.322, .54), (.30, .70))]; LOIN or [bouteille(x+dx, 1.55+dy, .93, q) for q, (dx, dy) in enumerate(((0, 0), (.12, .05), (-.11, .06), (.03, -.12)))]
    bx(-a+.06, a-.06, .18, .55, .1, .72, 'bois', .015, L=.8)
    for i, x in enumerate(np.arange(-a+.16, a-.1, .19 if not LOIN else .5)):
        k = i % 4
        if k == 0: lathe(x, .36, .72, [(.06, 0), (.065, .02), (.065, .13), (.05, .15), (.055, .16), (.055, .18), (0, .18)], ('l3', 'gera', 'l2')[i % 3], 9, L=9)
        elif k == 1: bouteille(x, .36, .72, i)
        elif k == 2: lathe(x, .36, .72, [(.085, 0), (.09, .03), (.085, .07), (0, .075)], 'pain2', 12, L=9)
        else: bx(x-.06, x+.06, .28, .44, .72, .90, f'l{i % 10}', .006, L=9)
    LOIN or [(tube([(x, 1.0, 3.42), (x, 1.0, 2.95)], .006, 'etain', 4, L=9), boule(x, 1.0, 2.78, .10, ('l8', 'rouge')[i % 2], (.8, .8, 1.8), 10, 7)) for i, x in enumerate((-.9, -.55, .5, .9))]; globe(0, 1.5, 2.75)
def etagere(y0, y1, zs, m='bois', ep=.03): [bx(-A_, A_, y0, y1, z, z+ep, m, .008, L=.8) for z in zs]
def ligne(pas, loinpas, bord=.12): return enumerate(np.arange(-A_+bord, A_-bord+.02, pas if not LOIN else loinpas))
def comptoir(m, dessus, y=1.75, h=1.02): bx(-A_, A_, y, y+.50, .1, h, m, .001, L=.8); bx(-A_, A_, y-.05, y+.55, h, h+.05, dessus, .015, L=.8); LOIN or [profil_v(x, y, m) for x in (-A_+P/8, -A_+3*P/8, A_-3*P/8, A_-P/8)]
def bocal(x, y, z, m, r=.05, h=.17, c='or'): lathe(x, y, z, [(r*.8, 0), (r, .015), (r, h*.72), (r*.62, h*.80), (r*.66, h*.84)], m, F_(12, 8) if not LOIN else 5, L=9); LOIN or (lathe(x, y, z+h*.84, [(r*.72, 0), (r*.66, .02), (r*.16, .035), (r*.20, .055), (0, .065)], c, 9, L=9), bx(x-r*.55, x+r*.55, y-r-.003, y-r*.80, z+h*.22, z+h*.52, 'nappeb' if m != 'blanc' else 'or', .002, L=9))
def chapeau(x, y, z, m, k, ry=0):   # melon, canotier, capeline, béret
    n = F_(18, 11) if not LOIN else 7
    if k == 0: lathe(x, y, z, [(.150, .02), (.155, .012), (.10, 0), (.088, .02), (.092, .07), (.075, .115), (.04, .132), (0, .136)], m, n, L=9); LOIN or lathe(x, y, z, [(.093, .018), (.096, .045)], 'noir', n, ferme=False, L=9)
    elif k == 1: lathe(x, y, z, [(.165, .004), (.165, .012), (.088, .012), (.088, .085), (.080, .09), (0, .09)], 'paille', n, L=9); lathe(x, y, z, [(.091, .016), (.091, .052)], m, n, ferme=False, L=9)
    elif k == 2: nappe([[(x+r_*math.cos(t), y+r_*math.sin(t), z+h+.018*math.sin(3*t)*(r_ > .15)) for t in np.linspace(0, 2*pi, n+1)] for r_, h in ((.225, -.01), (.16, .012), (.092, .018), (.088, .07), (.06, .108), (.001, .115))], m, vers='d', L=9); LOIN or (lathe(x, y, z, [(.093, .02), (.094, .05)], 'nappeb', n, ferme=False, L=9), [boule(x-.09+.035*math.cos(a), y-.06, z+.055+.035*math.sin(a), .022, ('gera2', 'gera')[i % 2], (1, .6, 1), 6, 5) for i, a in enumerate(np.arange(5)*1.257)])
    else: lathe(x, y, z, [(.09, 0), (.095, .025), (.15, .05), (.13, .075), (.05, .09), (0, .09)], m, n, L=9); LOIN or tube([(x, y, z+.085), (x+.006, y, z+.115)], .006, m, 5, L=9)
def bouquet_f(x, y, z, h, r, k, n):   # des tiges, des feuilles, des fleurs serrées
    F = (('gera', 'gera2'), ('ivoire', 'lampe'), ('l2', 'l5'), ('gera2', 'ivoire'), ('ambre', 'lampe'))[k % 5]
    if LOIN: boule(x, y, z+h*.8, r, F[0], (1, 1, .7), 7, 5); return
    boule(x, y, z+h*.55, r*.75, 'feuille2', (1, 1, .9), 8, 6)
    for i in range(n):
        a, q = i*2.4, r*math.sqrt((i+.5)/n); X = x+q*math.cos(a), y+q*math.sin(a), z+h*(.95-.35*(q/r)**2)+.02*math.sin(i*5); boule(*X, .030+.008*math.sin(i*3), F[i % 3 == 0], (1, 1, .75), 5, 4); i % 3 or boule(X[0], X[1], X[2]-.035, .036, 'feuille', (1.1, 1.1, .4), 4, 3)
    [tube([(x+.02*math.cos(a), y+.02*math.sin(a), z), (x+r*.5*math.cos(a), y+r*.5*math.sin(a), z+h*.6)], .005, 'feuille', 4, L=9) for a in np.arange(6)*1.05]
def boutiques90():
    a = A_
    G.objet(N('i_pha')); salle('damier', 'creme', None)   # la pharmacie : le meuble à tiroirs, les pots de faïence, le comptoir de marbre, la balance, la croix
    bx(-a, a, 2.72, 3.2, .1, 1.15, 'chene', .001, L=.8); bx(-a, a, 2.66, 3.2, 1.15, 1.20, 'chenef', .012, L=.8); bx(-a, a, 3.0, 3.2, 1.2, 2.95, 'chenef', .001, L=.8); bx(-a, a, 2.80, 3.2, 2.92, 3.08, 'chene', .03, L=.8); etagere(2.84, 3.02, (1.62, 2.05, 2.48), 'chene'); [bx(x-.035, x+.035, 2.80, 3.02, 1.2, 2.95, 'chene', .01, L=.8) for x in (-a+.035, 0, a-.035)]
    if not LOIN: [(bx(x-.145, x+.145, 2.695, 2.73, z, z+.17, 'chene', .010, L=9), boule(x, 2.685, z+.055, .013, 'laiton', nu=6, nv=5), bx(x-.05, x+.05, 2.689, 2.70, z+.09, z+.13, 'nappeb', .002, L=9)) for i in range(8) for j in range(5) for x, z in ((-a+(i+.5)*P/8, .16+j*.195),)]
    for j, z in enumerate((1.20, 1.65, 2.08, 2.51)): [bocal(x, 2.92, z, ('blanc', 'ambre', 'blanc', 'email')[(j+i*j) % 4], .052, .22+.03*(j % 2)) for i, x in ligne(.137, .5)]
    comptoir('chene', 'nappeb'); bx(-.16, .16, 1.90, 2.12, 1.07, 1.11, 'boisf', .01, L=9); tube([(0, 2.0, 1.1), (0, 2.0, 1.46)], .012, 'laiton', 7, L=9); tube([(-.20, 2.0, 1.44), (0, 2.0, 1.47), (.20, 2.0, 1.44)], .009, 'laiton', 6, L=9)
    for s in S2: lathe(s*.20, 2.0, 1.20, [(0, 0), (.07, .005), (.085, .022), (.08, .022), (0, .008)], 'laiton', 12, L=9); LOIN or [tube([(s*.20, 2.0, 1.44), (s*.20+.075*math.cos(q), 2.0+.075*math.sin(q), 1.222)], .003, 'laiton', 3, L=9) for q in (0, 2.1, 4.2)]
    for x, m in ((-.95, 'l2'), (.92, 'verdure')): lathe(x, 1.98, 1.07, [(.05, 0), (.06, .02), (.03, .06), (.10, .16), (.115, .27), (.05, .40), (.035, .46), (.05, .47), (.035, .52), (0, .56)], m, F_(16, 9) if not LOIN else 6, L=9)
    [bx(x-w, x+w, 2.72, 2.79, 3.12-h, 3.12+h, 'verdure', .01, L=9) for x, w, h in ((0, .15, .05), (0, .05, .15))]; LOIN or [bx(.45+.10*(i % 4), .53+.10*(i % 4), 1.90, 1.98, 1.07+.055*(i//4), 1.12+.055*(i//4), f'l{(i*3) % 10}', .003, L=9) for i in range(11)]
    globe(-.65, 1.2, 2.72, .12); globe(.65, 1.2, 2.72, .12)
    G.objet(N('i_tab')); salle('tomette', 'creme', None)   # le tabac-presse : les paquets rangés, les pipes, les cartes, les journaux et les revues sur leurs présentoirs
    bx(-a, a, 2.96, 3.2, .1, 2.95, 'boisf', .001, L=.8); bx(-a, a, 2.78, 3.2, 2.93, 3.12, 'rouge', .02, L=.8); etagere(2.84, 2.98, np.arange(1.30, 2.75, .20), 'bois', .015)
    for j, z in enumerate(np.arange(1.315, 2.72, .20)):
        for i, x in ligne(.082, .40, .06): m = f'l{(i//3+j*3) % 10}'; brut(x-.036, x+.036, 2.86, 2.93, z, z+.135, m); LOIN or (q4(x-.036, x+.036, z+.095, z+.118, 2.858, 'nappeb'), q4(x-.018, x+.018, z+.03, z+.065, 2.858, 'or'))
    comptoir('lambris', 'etain'); LOIN or ([(tube([(x, 1.95, 1.07), (x, 1.95, 1.17)], .006, 'laiton', 5, L=9), tube([(x-.05, 1.95, 1.18), (x+.02, 1.95, 1.18), (x+.075, 1.95, 1.235)], .008, 'noir', 5, L=9), lathe(x-.055, 1.95, 1.155, [(.016, 0), (.024, .015), (.022, .055), (.015, .055), (.013, .02)], ('bois', 'boisf', 'chene')[i % 3], 9, L=9)) for i, x in enumerate(np.arange(-1.12, -.40, .17))], bx(.30, .62, 1.86, 2.12, 1.07, 1.30, 'charbon', .02, L=9), bx(.33, .59, 1.90, 1.95, 1.30, 1.42, 'etain', .01, L=9), [bx(.33+.065*i, .38+.065*i, 1.84, 1.87, 1.09+.05*j, 1.125+.05*j, 'nappeb', .004, L=9) for i in range(4) for j in range(3)], [bocal(x, 1.95, 1.07, m, .06, .20, 'etain') for x, m in ((-.10, 'rouge'), (.07, 'ambre'), (.85, 'l2'), (1.02, 'gera2'))])
    bx(-a+.05, a-.05, .75, 1.20, .1, .42, 'bois', .01, L=.8)
    for r_ in range(4 if not LOIN else 2):
        y, z = .72+.13*r_, .44+.20*r_; bx(-a+.05, a-.05, y, y+.10, z-.03, z, 'bois', .004, L=.8)
        for i, x in ligne(.255, .5, .17): q = (i*3+r_*5) % 10; dy = .055; pl([(x-.105, y+.02, z), (x+.105, y+.02, z), (x+.105, y+.02+dy, z+.27), (x-.105, y+.02+dy, z+.27)], f'l{q}' if (i+r_) % 3 else 'nappeb'); LOIN or [pl([(x+u0, y+.0165+dy*v0, z+.27*v0), (x+u1, y+.0165+dy*v0, z+.27*v0), (x+u1, y+.0165+dy*v1, z+.27*v1), (x+u0, y+.0165+dy*v1, z+.27*v1)], m) for u0, u1, v0, v1, m in ((-.095, .095, .80, .95, 'noir' if not (i+r_) % 3 else 'nappeb'), (-.095, .01, .25, .72, 'charbon' if not (i+r_) % 3 else f'l{(q+4) % 10}'), (.02, .095, .62, .66, 'etain'), (.02, .095, .50, .54, 'etain'), (.02, .095, .38, .42, 'etain'), (-.095, .095, .10, .15, 'or'))]
    globe(-.65, 1.5, 2.72, .11); globe(.65, 1.5, 2.72, .11)
    G.objet(N('i_cha')); salle('chene', 'ivoire', 'lambrisv')   # la chapellerie : les formes sur leurs pieds de laiton, les cartons ronds, la psyché, les rubans
    etagere(2.72, 3.12, (1.45, 1.98, 2.51), 'chene'); M_ = ('noir', 'l3', 'rouge', 'boisf', 'gera2', 'verdure', 'email', 'lin')
    for j, z in enumerate((1.48, 2.01)): [(tube([(x, 2.92, z), (x, 2.92, z+.16)], .008, 'laiton', 5, L=9), lathe(x, 2.92, z, [(.05, 0), (.045, .012), (0, .016)], 'laiton', 9 if not LOIN else 5, L=9), chapeau(x, 2.92, z+.15, M_[(i*3+j*2) % 8], (i+j) % 4)) for i, x in ligne(.445, .75, .22)]
    for i, x in ligne(.42, .8, .22): q = i % 3; [(lathe(x, 2.92, 2.54+.18*k, [(.17-.03*k, 0), (.17-.03*k, .15), (.18-.03*k, .15), (.18-.03*k, .19), (0, .19)], ('gera2', 'ivoire', 'l2', 'lin')[(i+k) % 4], F_(18, 10) if not LOIN else 7, L=9), LOIN or lathe(x, 2.92, 2.54+.18*k, [(.183-.03*k, .152), (.183-.03*k, .172)], 'or', 14, ferme=False, L=9)) for k in range(1+(q == 1))]
    comptoir('chene', 'chenef', 1.95, .92); [chapeau(x, 2.18, .97, M_[(i*5+1) % 8], (i*3+1) % 4) for i, x in enumerate((-1.0, -.55, .55, 1.0))]
    for x, k, h in ((-.92, 2, 1.12), (-.42, 0, .92), (.10, 1, 1.16), (.60, 3, .90), (1.02, 2, 1.06)): lathe(x, .55, .1, [(.13, 0), (.12, .02), (.02, .04), (.013, .07), (.013, h-.18), (.03, h-.17), (.075, h-.10), (.085, h-.03), (.06, h+.03), (0, h+.05)], 'bois', F_(12, 8) if not LOIN else 5, L=9); chapeau(x, .55, h+.08, M_[int(k*2+h*10) % 8], k)
    with G.at(-.02, 1.55, .1, rz=.25): [bx(s*.27-.02, s*.27+.02, -.02, .02, 0, 1.62, 'bois', .008, L=9) for s in S2]; bx(-.23, .23, -.012, .012, .34, 1.56, 'or', .01, L=9); q4(-.20, .20, .37, 1.53, -.014, 'miroir'); [bx(s*.27-.03, s*.27+.03, -.18, .18, 0, .04, 'bois', .01, L=9) for s in S2]
    globe(-.65, 1.3, 2.72, .12); globe(.65, 1.3, 2.72, .12)
    G.objet(N('i_fle')); salle('tomette', 'ivoire', 'lambrisv')   # le fleuriste : les seaux de zinc en gradins, les bouquets, les suspensions, les rubans, l'établi
    for r_, (y, z) in enumerate(((.42, .1), (.85, .38), (1.28, .66))):
        r_ and bx(-a, a, y-.20, y+.22, .1, z, 'bois', .01, L=.8)
        for i, x in ligne(.36, .65, .19): x += .05*(r_ % 2); lathe(x, y, z, [(.085, 0), (.115, .20), (.122, .205), (.118, .21), (.10, .19), (0, .18)], ('zinc', 'zinc', 'email')[(i+r_) % 3], F_(14, 9) if not LOIN else 6, L=9); bouquet_f(x, y, z+.18, .34, .15, i*2+r_, F_(17, 10))
    comptoir('chene', 'chenef', 2.10, .95); LOIN or ([(tube([(x, 2.25, 1.02), (x+.11, 2.25, 1.02)], .055, m, 12, L=9)) for x, m in ((-1.0, 'gera2'), (-.82, 'or'), (-.64, 'l2'))], lathe(.75, 2.3, 1.0, [(.10, 0), (.13, .12), (.09, .26), (.11, .30), (.09, .29)], 'email', 14, L=9)); LOIN or bouquet_f(.75, 2.3, 1.28, .36, .20, 3, 34)
    etagere(2.92, 3.14, (1.55, 2.10), 'chene'); [(lathe(x, 3.02, z, [(.06, 0), (.085, .10), (.09, .13), (.07, .12), (0, .11)], 'pot', 10 if not LOIN else 5, L=9), bouquet_f(x, 3.02, z+.11, .20, .11, i+j, F_(14, 8))) for j, z in enumerate((1.58, 2.13)) for i, x in ligne(.36, .8, .2)]
    for i, x in enumerate((-.85, 0, .85)): LOIN or tube([(x, 1.1, 3.42), (x, 1.1, 2.86)], .005, 'laiton', 4, L=9); lathe(x, 1.1, 2.72, [(0, 0), (.10, .03), (.14, .12), (.12, .12), (0, .10)], 'paille', 10 if not LOIN else 6, L=9); bouquet_f(x, 1.1, 2.80, .16, .20, i+1, F_(16, 9)); LOIN or [tube([(x+.13*math.cos(t), 1.1+.13*math.sin(t), 2.83), (x+.19*math.cos(t), 1.1+.19*math.sin(t), 2.72), (x+.18*math.cos(t), 1.1+.18*math.sin(t), 2.44+.07*math.sin(t*3))], .012, 'feuille', 4, L=9) for t in np.arange(9)*.698]
    globe(-.42, 1.9, 2.75, .10); globe(.42, 1.9, 2.75, .10)
    G.objet(N('i_fro')); salle('damier', 'carreau', None)   # la fromagerie : les meules sur la paille, les cloches de verre, les chèvres, les mottes de beurre, les faisselles
    bx(-a, a, 3.02, 3.2, .1, 2.95, 'carreau', .001, L=.8); etagere(2.72, 3.05, (1.25, 1.68, 2.11, 2.54), 'bois', .04)
    for j, z in enumerate((1.29, 1.72, 2.15, 2.58)):
        for i, x in ligne(.30, .6, .16):
            k = (i*2+j*3) % 5; m = ('pain2', 'ivoire', 'ambre', 'pain', 'l3')[k]; r = (.135, .12, .125, .14, .11)[k]; h = (.10, .06, .20, .13, .09)[k]; LOIN or lathe(x, 2.88, z, [(r+.012, 0), (r+.016, .012), (0, .014)], 'paille', 12, L=9); lathe(x, 2.88, z+.012, [(r-.008, 0), (r, .012), (r+(.006 if k != 3 else -.004), h/2), (r, h-.012), (r-.012, h), (0, h)], m, F_(16, 10) if not LOIN else 6, L=9); (LOIN or k == 2) or lathe(x, 2.88, z+.012+h, [(r-.02, 0), (r*.55, 0), (r*.55, h*.8 if j < 3 and k != 3 else .02), (0, h*.8 if j < 3 and k != 3 else .02)], m, 12, L=9)
    comptoir('carreau', 'nappeb', 1.25, .92)
    def part(x, y, z, r, h, m, a0, a1):   # la roue entamée : la croûte, la pâte claire
        T = np.linspace(a0, a1, 14 if not LOIN else 7); nappe([[(x+r*math.cos(t), y+r*math.sin(t), z_) for t in T] for z_ in (z, z+h)], m, vers='d', L=9); pl([(x, y, z+h)]+[(x+r*math.cos(t), y+r*math.sin(t), z+h) for t in T], m); [pl([(x, y, z), (x+r*math.cos(t), y+r*math.sin(t), z), (x+r*math.cos(t), y+r*math.sin(t), z+h), (x, y, z+h)][::o], 'ivoire' if m != 'ivoire' else 'nappeb') for t, o in ((a0, 1), (a1, -1))]
    part(-.92, 1.52, .97, .21, .13, 'pain', -.9, 4.0); part(.05, 1.52, .97, .22, .10, 'ambre', -1.0, 3.7); part(.95, 1.52, .97, .19, .15, 'pain2', -.6, 4.2)
    if not LOIN:
        [(lathe(x+dx, 1.50+dy, .97, [(.038, 0), (.040, .03), (.034, .05), (0, .052)], m, 9, L=9)) for x, m in ((-.44, 'nappeb'), (.50, 'charbon')) for dx, dy in ((-.09, -.08), (0, -.08), (.09, -.08), (-.045, .01), (.045, .01), (0, .10))]
        [(tube([(x, 1.42, 1.07), (x, 1.42, 1.20)], .003, 'etain', 4, L=9), bx(x-.05, x+.05, 1.415, 1.42, 1.17, 1.24, 'charbon', .002, L=9), bx(x-.035, x+.035, 1.411, 1.415, 1.195, 1.205, 'nappeb', .001, L=9)) for x in (-.70, -.25, .30, .72)]
    lathe(-.68, .62, .1, [(.20, 0), (.24, .30), (.22, .62), (.20, .62), (.20, .55), (0, .55)], 'bois', F_(14, 9) if not LOIN else 6, L=.7); lathe(-.68, .62, .66, [(.18, 0), (.17, .10), (.10, .17), (0, .19)], 'lampe', F_(14, 9) if not LOIN else 6, L=9); [lathe(x, .60, z, [(.20, 0), (.21, .02), (.215, .09), (.20, .15), (0, .15)], m, F_(18, 10) if not LOIN else 7, L=9) for x, z, m in ((.55, .1, 'pain'), (.55, .25, 'ambre'), (.55, .40, 'pain2'), (1.02, .1, 'pain2'), (1.02, .25, 'pain'))]
    globe(-.65, 1.0, 2.72, .12); globe(.65, 1.0, 2.72, .12)
    G.objet(N('i_cho')); salle('damier', 'ivoire', None)   # le chocolatier : les boîtes enrubannées, les pyramides de bouchées, les bocaux de dragées, les plateaux d'argent
    bx(-a, a, 3.02, 3.2, .1, 2.95, 'chenef', .001, L=.8); etagere(2.74, 3.05, (1.20, 1.62, 2.04, 2.46), 'chene'); C_ = ('rouge', 'or', 'ivoire', 'boisf', 'gera2', 'email', 'verdure')
    for j, z in enumerate((1.23, 1.65, 2.07, 2.49)):
        for i, x in ligne(.27, .6, .15):
            if (i+j) % 3 == 2: bocal(x, 2.88, z, ('gera2', 'ivoire', 'ambre', 'l2')[(i+j) % 4], .075, .28, 'laiton'); continue
            for k in range(2 if not LOIN else 1): w, h = .115-.03*k, .11; m = C_[(i*2+j+k*3) % 7]; bx(x-w, x+w, 2.88-w*.8, 2.88+w*.8, z+h*k, z+h*(k+1), m, .006, L=9); r2 = 'or' if m != 'or' else 'rouge'; LOIN or (bx(x-.012, x+.012, 2.88-w*.8-.003, 2.88+w*.8, z+h*k, z+h*(k+1)+.003, r2, .002, L=9), bx(x-w-.002, x+w+.002, 2.868, 2.892, z+h*k, z+h*(k+1)+.002, r2, .002, L=9))
            LOIN or [boule(x+s*.028, 2.88, z+.235, .026, 'or', (1.2, .5, .8), 7, 5) for s in S2]
    comptoir('chene', 'nappeb', 1.30, .92)
    for i, x in enumerate((-.98, -.50, 0, .50, .98)):
        lathe(x, 1.55, .97, [(.05, 0), (.012, .02), (.012, .09), (.17, .10), (.18, .115), (0, .108)], 'etain', F_(16, 9) if not LOIN else 6, L=9); m = ('boisf', 'chenef', 'pain', 'ivoire', 'chene')[i]
        if LOIN: lathe(x, 1.55, 1.08, [(.13, 0), (0, .16)], m, 6, L=9); continue
        for k, (r_, nk) in enumerate(((.125, 11), (.082, 7), (.040, 4), (0, 1))): [boule(x+r_*math.cos(t), 1.55+r_*math.sin(t), 1.102+.040*k, .027, m if (q+k) % 5 else 'or', (1, 1, .8), 6, 4) for q, t in enumerate(np.arange(nk)*2*pi/nk)]
    bx(-a+.06, a-.06, .30, .75, .1, .62, 'chenef', .015, L=.8); q_ = R_.integers(0, 4, 400)
    for t_, x in enumerate((-.90, -.30, .30, .90)):
        bx(x-.26, x+.26, .33, .72, .62, .645, 'or', .006, L=9)
        LOIN or [bx(x-.215+.072*i-.026, x-.215+.072*i+.026, .385+.075*j-.026, .385+.075*j+.026, .645, .672, ('boisf', 'chenef', 'pain', 'ivoire')[int(q_[t_*40+i*5+j])], .009, L=9) for i in range(7) for j in range(5)]
    globe(-.65, 1.0, 2.75, .12); globe(.65, 1.0, 2.75, .12)
def lathe_y(x, y, z, m): tube([(x, y, z), (x, y+.17, z)], .038, m, F_(7, 5), L=9); tube([(x, y-.09, z), (x, y+.01, z)], .015, m, 5, L=9)
def chevalet(x, y, z, rz, k, h=.36, port=True):   # le chevalet de hêtre, sa toile
    with G.at(x, y, z, rz=rz):
        t = lambda *Q, r=.016: tube(Q, r, 'bois', F_(6, 4) if not LOIN else 3, L=9); [t((s*.34, -.16, 0), (s*.05, .06, 1.86)) for s in S2]; t((0, .62, 0), (0, .07, 1.80)); bx(-.30, .30, -.15, -.06, .80, .84, 'bois', .006, L=9); bx(-.20, .20, -.06, -.02, 1.02 if False else .52, .55, 'bois', .004, L=9)
        with G.at(0, -.085, .86, rx=-.118): (portrait if port else paysage)(0, h, h, k, cadre_=None); LOIN or bx(-.05, .05, -.03, .04, 2*h-.01, 2*h+.05, 'bois', .005, L=9)
def rue():
    G.objet(N('lm')); LOIN or (bx(-.05, .05, -.02, .02, -.30, .42, 'fonte', .006, L=9), lisr([(0, -.02, -.22), (0, -.28, -.12), (0, -.46, .14), (0, -.62, .30), (0, -.70, .30)], .016, 'fonte', 7, 6), tube([(0, 0, .32), (0, -.72, .32)], .014, 'fonte', 6, L=9), volute(0, -.22, .10, .12, 1, 'fonte', .03), volute(0, -.52, .20, .07, 1, 'fonte', .03))   # la lanterne de fer sur sa potence
    if LOIN: bx(-.02, .02, -.72, 0, .30, .34, 'fonte')
    y = -.70; k = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; [tube([(a*.085, y+b*.085, -.26), (a*.15, y+b*.15, .10)], .009, 'fonte', 4, L=9) for a, b in k]; nappe([[(a*r_, y+b*r_, z) for a, b in k+k[:1]] for r_, z in ((.165, .10), (.17, .12), (.06, .26), (.055, .30), (.02, .33))], 'fonte', vers='d', L=9); nappe([[(a*r_, y+b*r_, z) for a, b in k+k[:1]] for r_, z in ((.03, -.33), (.09, -.28), (.095, -.25))], 'fonte', vers='d', L=9)
    G.objet(N('lum_lm')); nappe([[(a*r_, y+b*r_, z) for a, b in k+k[:1]] for r_, z in ((.08, -.25), (.142, .10))], 'lampe', vers='d', L=9)
    G.objet(N('ens')); [tube([(0, 0, z), (0, -.95, z)], .013, 'fonte', 5, L=9) for z in (.46,)]; LOIN or (lisr([(0, 0, .10), (0, -.26, .16), (0, -.44, .34), (0, -.30, .44), (0, -.18, .34)], .012, 'fonte', 6, 5), volute(0, -.70, .37, .075, 1, 'fonte', .03), bx(-.04, .04, -.02, .02, .02, .54, 'fonte', .006, L=9), [tube([(0, y_, .46), (0, y_, .36)], .006, 'fonte', 4, L=9) for y_ in (-.36, -.84)], lathe(0, -.97, .46, [(.02, -.02), (.03, 0), (.0, .04)], 'or', 7, L=9))
    G.objet(N('goutte')); lathe(0, -.10, 0, [(.045, 0), (.045, HE-.12), (.058, HE-.11), (.058, HE), (.045, HE)] if not LOIN else [(.045, 0), (.045, HE)], 'zinc', F_(8, 5), L=9); LOIN or [bx(-.065, .065, -.16, .0, z, z+.03, 'zinc2', .006, L=9) for z in (.7, 2.2)]
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; murs(); ouvertures(); toits(); maison_rdc(); devantures(); interieurs(); boutiques90(); rue()
    w_, s_ = globals()['WB'], set(G.objs); globals()['WB'] = A_+.018; globals()['P'] = 2.625; boutiques(); haut(); globals()['WB'] = w_; globals()['P'] = 2.6; [G.objs.pop(n) for n in list(G.objs) if n not in s_ and n.removesuffix('_l') not in ('b_livre', 'b_souv', 'b_pain', 'chem', 'antenne')]
if __name__ == '__main__':
    OB = {}; ordre = G.objs
    for lo in (False, True):
        avant = {n: G.objs[n] for n in G.objs}; tout(lo)
    for n_ in ('dv', 'dw', 'dvp', 'band', 'cons', 'store', 'storr', 'porte'):   # les dorures, les cuivres, les rayures : sans la teinte de la maison
        for q_ in ('', '_l'):
            E_ = [e for e in G.objs[n_+q_] if not e[2].startswith('teinte')]; G.objs[n_+q_] = [e for e in G.objs[n_+q_] if e[2].startswith('teinte')]
            if E_: G.objs[n_+'o'+q_] = E_
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/village.pkl'; plat = lambda n: D0[n].update(J=np.full((len(D0[n]['V']), 3), .44), L=np.zeros((len(D0[n]['V']), 3))); VU = ('verre', 'antenne', 'lum')
    if MOB:
        A = pickle.load(open(TMP, 'rb')); [plat(n) if n.startswith(VU) else copier(D0[n], A[n] if n in A else A[n.replace('_l', '')]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.startswith(VU): plat(n); continue
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]] if n[:-2] in D0 else D0[n[:-3]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; bou = n[:2] in ('b_', 'i_'); c_.max_bounces = 4 if bou else 2; c_.diffuse_bounces = 3 if bou else 1; pl_ = []; fond((1, 1, 1), .25 if bou else 1.)
            if bou: pl_ = [((-A_, 3.3, 0), (A_, 3.3, 0), (A_, 3.3, 3.6), (-A_, 3.3, 3.6)), ((-A_, 3.3, 0), (-A_, 0, 0), (-A_, 0, 3.6), (-A_, 3.3, 3.6)), ((A_, 3.3, 0), (A_, 0, 0), (A_, 0, 3.6), (A_, 3.3, 3.6))]; [lampe(q, 60 if len(LAMPES.get(n, [0])) < 2 else 34, (1, 1, 1), .16) for q in LAMPES.get(n, [(0, 1.5, 2.5)])]
            elif n[0] != 'r' and n not in ('chem',) or n in ('rf', 'rfo', 'rp', 'rpo', 'rv', 'rvo'):   # le mur derrière la pièce
                yb = .02 if n in ('volet', 'voleto', 'gca', 'gcb', 'balc', 'jard', 'cord', 'corn', 'corno', 'lm', 'ens', 'goutte', 'band', 'bando', 'cons', 'conso', 'store', 'storeo', 'storr', 'storro', 'pil', 'pilo', 'volr') else .45; pl_ = [((-9, yb, -9), (9, yb, -9), (9, yb, 9), (-9, yb, 9))]
                if n in ('rfo', 'rpo', 'rvo', 'dv', 'dw', 'dvp', 'dvpo', 'dvo', 'dwo', 'porte', 'pilo'): pl_ += [((-9, -9, -.01), (9, -9, -.01), (9, 9, -.01), (-9, 9, -.01))]
            for q in pl_: me = bpy.data.meshes.new('fond'); me.from_pydata(q, [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.06).mean(1, keepdims=True)
            if bou: J = np.clip(J*.40/np.median(J), 0, .9)
            D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/village{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

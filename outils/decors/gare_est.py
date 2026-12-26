# (10.550) La gare de l'Est, d'après photos (place du 11-Novembre-1918) : la longue arcade à colonnes sous sa marquise de fer vert, les quatre pavillons, les deux grands pignons à demi-rosace, la terrasse à balustres, l'horloge entre ses deux figures, le corps du milieu ; statues : compositions originales
#   python gare_est.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade (±89,6), -y devant, z en haut
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); _g, _f = open(_d+'/gare_nord.py').read(), open(_d+'/folies.py').read()
exec(_g.split("\ndef pylone(")[0]); exec(_g[_g.index("\ndef flanc_("):_g.index("\n_nv = ")]); exec(_g[_g.index("\n_lz = lz"):_g.index("\ndef tout(loin)")]); _i = _f.index("\ndef lisse_p("); _m = _f[_i+1:].split("\n"); exec("\n".join([_m[0]]+[l for l in __import__("itertools").takewhile(lambda l: l.startswith(" "), _m[1:])])); exec(_f[_f.index("\n_a = " if "\n_a = " in _f else "\ndef _a("):_f.index("\ndef plat_l(")])
for n, c, k in (('gmq', '#7f927b', {}), ('gmq2', '#667a64', {}), ('vmq', '#c9d6cd', dict(refl=.3, rough=.3)), ('cadb', '#ece6d6', {}), ('chd', '#f6e2b0', {}), ('nr_', '#26282a', {}), ('let', '#fbf6e6', {}), ('sge', '#8f877a', {}), ('dr1', '#1c2f7c', {}), ('dr2', '#c0202a', {})): mat(n, c, **k)
bt = lambda a, b, c, d, e, f, m, r=0: _lz(*sorted((a, b)), *sorted((c, d)), e, f, m, 0 if LOIN else r, L=9)
A2.setdefault('T', (.56, [[(0, 1), (.56, 1)], [(.28, 1), (.28, 0)]])); A2.setdefault(' ', (.3, []))
def bande(x0, x1, P, m):   # une moulure droite : (saillie, hauteur)
    X = np.linspace(x0, x1, max(2, int((x1-x0)/(30 if LOIN else 2.4))+1)); nappe([[(x, -d, z) for x in X] for d, z in P], m, vers=(0, -1, 0), L=9); LOIN or [G.add([(x, -d, z) for d, z in P], [np.arange(len(P))[None][:, ::k]], m, L=9) for x, k in ((x0, 1), (x1, -1))]
TER, ZM = 9.15, 7.45     # la terrasse, le haut du mur de l'arcade
def horloge(x, y, z, r):
    lathe_y0(x, y, z, [(r*1.22, 0), (r*1.22, .16), (r*1.08, .26), (r*1.0, .26), (r*.97, .10), (0, .10)], 'pjs'); lathe_y0(x, y-.12, z, [(r*.95, 0), (0, .01)], 'let')
    if not LOIN: [_lz(x+r*.80*math.sin(a)-.03, x+r*.80*math.sin(a)+.03, y-.16, y-.12, z+r*.80*math.cos(a)-.09, z+r*.80*math.cos(a)+.09, 'nr_', 0, 9) for a in np.arange(12)*pi/6]
    tube([(x, y-.18, z), (x+r*.40, y-.18, z+r*.30)], .05, 'nr_', 5, L=9); tube([(x, y-.19, z), (x-r*.12, y-.19, z+r*.76)], .035, 'nr_', 5, L=9)
def assise(x, y, z, h, s=1):   # une figure de femme assise, drapée, couronnée de tours, le bras sur son écu
    k = h/3.; q = lambda a, b, c, r, e=(1, 1, 1): boule(x+s*a*k, y+b*k, z+c*k, r*k, 'pjs', e, F3(14, 9, 6), F3(9, 6, 4))
    lz(x-.75*k, x+.75*k, y-.35*k, y+.65*k, z, z+.95*k, 'pjc'); q(0, -.10, .95, .55, (1.15, 1.0, .55)); [tube([(x+s*a*k, y-.15*k, z+1.0*k), (x+s*a*1.15*k, y-.72*k, z+.88*k), (x+s*a*1.2*k, y-.80*k, z+.05*k)], [.27*k, .25*k, .30*k], 'pjs', F3(9, 7, 5), L=9) for a in (-.26, .26)]
    q(0, .02, 1.55, .42, (1.0, .72, 1.35)); q(0, .0, 2.02, .40, (1.18, .66, .50)); q(0, -.02, 2.30, .13, (1, 1, 1.3)); q(0, -.04, 2.58, .22, (.86, .95, 1.15)); q(0, .02, 2.66, .235, (1, 1, .85))
    lathe(x, y, z+2.76*k, [(.20*k, 0), (.21*k, .05*k), (.20*k, .22*k), (0, .22*k)], 'pjs', F3(12, 8, 6), L=9)
    tube([(x+s*.40*k, y, z+2.05*k), (x+s*.66*k, y-.12*k, z+1.62*k), (x+s*.62*k, y-.46*k, z+1.28*k)], [.13*k, .11*k, .08*k], 'pjs', 6, L=9); tube([(x-s*.40*k, y, z+2.05*k), (x-s*.72*k, y-.18*k, z+1.75*k), (x-s*.80*k, y-.36*k, z+2.10*k)], [.13*k, .11*k, .08*k], 'pjs', 6, L=9); tube([(x-s*.80*k, y-.38*k, z+.2*k), (x-s*.80*k, y-.38*k, z+3.0*k)], .035*k, 'pjs', 5, L=9)
    lathe_y0(x+s*.70*k, y-.42*k, z+.95*k, [(.42*k, 0), (.42*k, .08*k), (.30*k, .12*k), (0, .16*k)], 'pjs')
    if not LOIN: [tube([(x+a*k, y-(.30+.3*abs(math.cos(a*3)))*k-.2*k, z+.92*k), (x+a*1.2*k, y-.98*k, z+.45*k), (x+a*1.3*k, y-.96*k, z+.03*k)], .045*k, 'pjs', 4, L=9) for a in np.linspace(-.42, .42, 7)]
def couchee(x, y, z, k, s):   # une rivière étendue le long de l'arc de l'horloge (la Seine et la Marne), accoudée
    P = lambda *L: [(x+s*a*k, y+b*k, z+c*k) for a, b, c in L]; q = lambda a, b, c, r, e=(1, 1, 1): boule(x+s*a*k, y+b*k, z+c*k, r*k, 'pjs', e, F3(12, 8, 6), F3(8, 6, 4))
    tube(P((.55, 0, 1.55), (.95, -.05, 1.25), (1.35, -.05, .85), (1.75, -.10, .62)), [k*.27, k*.30, k*.25, k*.30], 'pjs', F3(9, 7, 5), L=9); [tube(P((1.72, b, .62), (2.35, b-.08, .62+h), (3.0, b, .22)), [k*.22, k*.17, k*.09], 'pjs', F3(8, 6, 5), L=9) for b, h in ((-.18, .10), (.10, .26))]
    q(.52, 0, 1.72, .27, (1.1, .8, 1.0)); q(.42, -.02, 2.02, .12); q(.34, -.07, 2.24, .18, (.85, .95, 1.2)); q(.42, .03, 2.32, .215, (1.05, 1, .85)); q(.60, .05, 2.24, .13, (1, 1, 1)); tube(P((.24, -.10, 2.40), (.40, -.02, 2.50), (.60, .04, 2.42)), k*.045, 'pjs', 5, L=9); tube(P((.36, -.05, 1.82), (.05, -.12, 1.45), (-.18, -.16, 1.62)), [k*.11, k*.095, k*.06], 'pjs', 6, L=9); tube(P((.78, -.12, 1.78), (1.10, -.34, 1.42), (1.45, -.36, 1.12)), [k*.11, k*.095, k*.06], 'pjs', 6, L=9)
    lathe(x+s*2.0*k, y-.35*k, z+.25*k, [(.10*k, 0), (.24*k, .12*k), (.27*k, .32*k), (.13*k, .50*k), (.18*k, .58*k), (0, .56*k)], 'pjs', F3(12, 8, 6), L=9); [boule(x+s*u*k, y+.02, z+h*k, r*k, 'pjs', e, F3(14, 9, 6), F3(9, 6, 4)) for u, h, r, e in ((.62, 1.50, .33, (1, .85, 1.25)), (1.05, 1.02, .42, (1.1, .9, 1.0)), (1.55, .60, .46, (1.35, .85, .95)), (2.15, .42, .36, (1.7, .85, .95)), (2.75, .20, .22, (1.6, .9, .9)))]; [volute_(x+s*(2.35)*k, y-.1, z-1.25*k, .52*k, s), tube([(x+s*1.5*k, y-.1, z+.25*k), (x+s*2.2*k, y-.1, z-.1*k), (x+s*2.9*k, y-.1, z-1.1*k)], .24*k, 'pjs', 6, L=9)]; LOIN or [tube(P((1.0+.25*i, -.40, 1.1-.16*i), (1.2+.3*i, -.30, .7-.12*i), (1.3+.33*i, -.22, .12)), k*.05, 'pjs', 4, L=9) for i in range(5)]
def cintree(cx, w, zb, hs, y=.42, m='cadb', nx=2, plein=0):   # une croisée cintrée : la vitre, les petits bois
    A = arcade(cx, w, hs, F3(17, 11, 7), zb); G.add([(x, y, z) for x, z in A], [np.arange(len(A))[None]], 've', L=9); e = .05
    bt(cx-w, cx+w, y-.09, y, hs-e, hs+e, m); [bt(cx+a*w-e*(1.5 if a == 0 else 1), cx+a*w+e*(1.5 if a == 0 else 1), y-.08, y, zb, hs, m) for a in ((0,) if nx == 2 else (-.5, 0, .5))]; bt(cx-w, cx+w, y-.07, y, zb, zb+.12, m)
    [bt(cx+q*w, cx+q*(w-.10), y-.09, y, zb, hs, m) for q in S2]
    if LOIN: return
    for r in ((1-.05/w, .55) if w > .9 else (1-.05/w,)): tube([(cx+w*r*math.cos(a), y-.05, hs+w*r*math.sin(a)) for a in np.linspace(0, pi, F3(17, 9, 7))], .045, m, 4, L=9)
    n = 6 if w > .9 else 4; [tube([(cx+w*(.55 if w > .9 else 0)*math.cos(a), y-.05, hs+w*(.55 if w > .9 else 0)*math.sin(a)), (cx+w*.97*math.cos(a), y-.05, hs+w*.97*math.sin(a))], .03, m, 4, L=9) for a in np.arange(1, n)*pi/n]
    h = (hs-zb)/(4 if hs-zb > 2.4 else 3); [bt(cx-w, cx+w, y-.06, y, zb+h*i-.025, zb+h*i+.025, m) for i in range(1, 4 if hs-zb > 2.4 else 3)]
def droite(cx, w, z0, z1, y=.32, m='cadb'):
    bt(cx-w, cx+w, y, y+.03, z0, z1, 've'); [bt(cx+a*w-.05, cx+a*w+.05, y-.07, y, z0, z1, m) for a in (-.95, 0, .95)]; LOIN or [bt(cx-w, cx+w, y-.06, y, z0+(z1-z0)*t-.025, z0+(z1-z0)*t+.025, m) for t in (.02, .34, .67, .98)]
def colonne(x, y):   # la colonne de l'arcade : la base carrée, le tore, le fût lisse, le chapiteau à feuilles
    bt(x-.58, x+.58, y-.58, y+.58, 0, .30, 'pjc'); lathe(x, y, .30, [(.55, 0), (.57, .10), (.50, .18), (.47, .26), (.45, .34), (.42, 3.45), (.46, 3.50), (.46, 3.58), (.40, 3.62), (.52, 4.0)], 'pjc', F3(24, 12, 7), L=9); bt(x-.60, x+.60, y-.60, y+.60, 4.30, 4.58, 'pjs')
    if not LOIN: [boule(x+.47*math.cos(a), y+.47*math.sin(a), 4.12, .12, 'pjs', (.8, .8, 1.5), 6, 4) for a in np.arange(8)*pi/4]
def ecoin(x, y, i):   # l'ornement entre deux arches : l'écu, ses rameaux, la pendeloque
    z = 5.95; lathe_y0(x, y, z, [(.30, 0), (.30, .06), (.22, .11), (0, .13)], 'pjs'); boule(x, y-.05, z-.55, .13, 'pjs', (.8, .6, 1.8), 6, 4)
    if LOIN: return
    [volute_(x+q*.56, y-.02, z-.16, .26, q) for q in S2]; [feuille(x, z-.25, y, -pi/2+q*.45, .42) for q in S2]; boule(x, y-.05, z+.40, .15, 'pjs', (1.2, .6, .8), 7, 5)
def bossage(x, y, z0, z1, q=0, w=.62, pas=.46):   # la chaîne d'angle à refends
    n = max(1, round((z1-z0)/pas)); p = (z1-z0)/n
    if LOIN: bt(x-w, x+w, y-.10, y+.1, z0, z1, 'pjc'); return
    for i in range(n): e = 0 if i % 2 else .16; _lz(x-w+e*(q > 0), x+w-e*(q < 0), y-.12, y+.1, z0+i*p+.02, z0+(i+1)*p-.02, 'pjc', .02, L=9)
def arcades(x0, x1, n, y=0., colo=True, porte_=True):   # l'arcade du rez-de-chaussée : colo : ouverte sur la galerie, ses portes au fond ; sinon des baies vitrées
    p = (x1-x0)/n; R = p/2-.50
    for i in range(n):
        c = x0+(i+.5)*p; G.at(0, y, 0).__enter__(); mur_arc(c-p/2, c+p/2, 0 if not colo else 4.55, ZM, c, R, 4.56, 'pj', .62, 0 if not colo else 4.56, L=2.6); archivolte(c, R, 4.56, 4.56, [(0, 0), (0, .07), (.16, .09), (.18, .14), (.38, .14), (.44, .04), (.46, 0)], 'pjs')
        if not colo: cintree(c, R, .75, 4.56, .50, nx=4); bt(c-R, c+R, .1, .55, 0, .78, 'pjc'); LOIN or [lathe(c+R*a, .12, .06, [(.10, 0), (.10, .06), (.05, .10), (.11, .30), (.05, .54), (.10, .60)], 'pjs', 6, L=9) for a in np.linspace(-.85, .85, 7)]
        G.st.pop()
        if colo:   # le fond de la galerie
            G.objet(N('i_'+CUR[2:])); r = min(R-.12, 1.42); G.at(0, y+4.4, 0).__enter__(); mur_arc(c-p/2, c+p/2, 0, 7.2, c, r, 4.0, 'pjc', .3, 0, L=3); archivolte(c, r, 4.0, 0, [(0, 0), (0, .06), (.18, .08), (.22, 0)], 'pjs'); cintree(c, r, .05, 4.0, .30, nx=4); G.st.pop(); G.objet(N(CUR))
    for i in range(n+1):
        x = x0+i*p
        if colo and 0 < i < n: colonne(x, y+.36); bt(x-.52, x+.52, y-.02, y+.62, 4.55, 4.60, 'pjs')
        elif not colo and 0 < i < n: bt(x-.40, x+.40, y-.10, y+.1, .5, 4.3, 'pjc'); bt(x-.48, x+.48, y-.14, y+.1, 0, .5, 'pjc'); bt(x-.48, x+.48, y-.16, y+.1, 4.28, 4.58, 'pjs')
        if 0 < i < n: ecoin(x, y, i)
    colo and G.objet(N('i_'+CUR[2:]))
    if colo: nappe([[(x, yy, 7.2) for x in np.linspace(x0, x1, max(2, int((x1-x0)/6)))] for yy in (y+.6, y+4.4)], 'pjc', vers=(0, 0, -1), L=5); nappe([[(x, yy, .02) for x in np.linspace(x0, x1, max(2, int((x1-x0)/6)))] for yy in (y-.3, y+4.4)], 'sge', vers=(0, 0, 1), L=5); [bt(q, q+.02*(1 if q == x0 else -1), y+.3, y+4.4, 0, 7.2, 'pjc') for q in (x0, x1)]
    colo and G.objet(N(CUR))
def bandeau(x0, x1, y=0.): bande(x0, x1, [(-y, ZM), (.10-y, ZM+.02), (.10-y, ZM+.30), (.18-y, ZM+.36), (.12-y, ZM+.44), (.12-y, ZM+.78), (.26-y, ZM+.86), (.46-y, ZM+.96), (.50-y, ZM+1.08), (-y, ZM+1.12)], 'pjs')
def garde(x0, x1, y=.25, z=8.55, h=1.0):   # la balustrade et ses dés
    n = max(1, round((x1-x0)/4.1)); p = (x1-x0)/n; [balus(x0+i*p+.22, x0+(i+1)*p-.22, y, z, h) for i in range(n)]; [bt(x0+i*p-.24, x0+i*p+.24, y-.24, y+.24, z, z+h+.05, 'pjs') for i in range(n+1)]
def corniche(x0, x1, z, y=0., s=1.):   # la corniche du haut : la frise, les gros modillons, le larmier
    bande(x0, x1, [(-y, z), (.10-y, z+.03), (.10-y, z+.20), (.04-y, z+.26), (.04-y, z+.70), (.16-y, z+.78), (.62*s-y, z+.90), (.68*s-y, z+1.10), (.80*s-y, z+1.24), (.80*s-y, z+1.32), (-y, z+1.38)], 'pjs'); n = max(1, round((x1-x0)/.72))
    LOIN or [bt(x0+(i+.5)*(x1-x0)/n-.13, x0+(i+.5)*(x1-x0)/n+.13, y-.52*s, y, z+.40, z+.86, 'pjs') for i in range(n)]
def chambranle(c, w, z0, z1, y=0.):   # la fenêtre du second : le cadre, le linteau cintré
    [bt(c+q*w, c+q*(w+.20), y-.09, y+.1, z0, z1, 'pjs') for q in S2]; X = np.linspace(c-w-.34, c+w+.34, F3(9, 5, 3)); f = lambda x, e: z1+e+.20*(1-((x-c)/(w+.34))**2); nappe([[(x, y-s, f(x, e)) for x in X] for e, s in ((0, 0), (.02, .10), (.18, .10), (.24, .20), (.34, .24), (.38, 0))], 'pjs', vers=(0, -1, 0), L=9); bt(c-w-.26, c+w+.26, y-.18, y+.1, z0-.20, z0, 'pjs')
def etages(x0, x1, n, z1=18.0, marge=1.5, balc=1, y=0., angles=(1, 1)):   # les deux étages : les fenêtres cintrées sous leurs tablettes à consoles, le cordon, les fenêtres carrées, la corniche, la balustrade
    p = (x1-x0-2*marge)/n; G.at(0, y, 0).__enter__(); w = min(.72, p*.26); bt(x0, x1, .30, .36, 8.4, z1, 'pjc') if 0 else None; Z = 14.35
    for i in range(n):
        c = x0+marge+(i+.5)*p; a, b = c-p/2-(marge if i == 0 else 0), c+p/2+(marge if i == n-1 else 0); mur_arc(a, b, 8.4, Z, c, w, 12.1, 'pj', .30, 10.0, L=2.6); cintree(c, w, 10.0, 12.1, .28); archivolte(c, w, 12.1, 10.0, [(0, 0), (0, .07), (.16, .09), (.20, 0)], 'pjs')
        bt(c-w-.42, c+w+.42, -.42, .05, 13.42, 13.62, 'pjs', .02); bt(c-w-.34, c+w+.34, -.30, .05, 13.26, 13.42, 'pjs'); [(bt(c+q*(w+.20)-.09, c+q*(w+.20)+.09, -.28, .05, 12.55, 13.26, 'pjs', .03), LOIN or boule(c+q*(w+.20), -.16, 12.5, .12, 'pjs', (.8, .9, 1.2), 6, 4)) for q in S2]
        bt(c-w-.30, c+w+.30, -.34, .05, 9.82, 10.0, 'pjs'); LOIN or [bt(c+q*w*.9-.10, c+q*w*.9+.10, -.24, .05, 9.42, 9.82, 'pjs') for q in S2]
        if balc and not LOIN: [bt(c-w-.1, c+w+.1, -.30, -.26, z, z+.03, 'nr_') for z in (10.12, 10.72)]; [bt(c+t*(w+.08)-.012, c+t*(w+.08)+.012, -.29, -.27, 10.12, 10.72, 'nr_') for t in np.linspace(-1, 1, 11)]
        [nappe([[(q, 0, z) for q in s] for z in (Z, z1)], 'pj', vers=(0, -1, 0), L=2.6) for s in ((a, c-w), (c+w, b))]; [nappe([[(q, 0, z) for q in (c-w, c+w)] for z in s], 'pj', vers=(0, -1, 0), L=2.6) for s in ((Z, 15.35), (17.05, z1))]; [nappe([[(c+q*w, yy, z) for yy in (0, .3)] for z in (15.35, 17.05)], 'pjc', vers=(-q, 0, 0), L=9) for q in S2]; droite(c, w, 15.35, 17.05, .28); chambranle(c, w, 15.35, 17.05)
    bande(x0, x1, [(0, Z), (.08, Z+.03), (.08, Z+.16), (.20, Z+.26), (.22, Z+.36), (0, Z+.42)], 'pjs')
    for q, x, k in ((-1, x0+.62, angles[0]), (1, x1-.62, angles[1])): k and bossage(x, 0, 8.6, z1, -q)
    corniche(x0-.02, x1+.02, z1); G.st.pop()
def pavillon_(c, w, dedans=1):   # un pavillon : 15 m, ses retours sur la terrasse et sur la rue ; dedans : le côté de la grande halle
    a, b = c-w, c+w; arcades(a+1.35, b-1.35, 3, 0, False); [(nappe([[(x, 0, z) for x in s] for z in (0, ZM)], 'pj', vers=(0, -1, 0), L=2.6), bossage((s[0]+s[1])/2, 0, 0, ZM, 0, .66)) for s in ((a, a+1.35), (b-1.35, b))]; bandeau(a-.1, b+.1, -.05); etages(a, b, 3); garde(a+.1, b-.1, .35, 19.35, .95)
    for q, x in ((-1, a), (1, b)):
        with G.at(x, 0, 0, rz=q*pi/2):   # le retour
            L = 17.; u0, u1 = (0, L) if q > 0 else (-L, 0); etages(u0, u1, 3, balc=0, angles=(1, 1)); garde(u0+.1, u1-.1, .35, 19.35, .95); nappe([[(u, .02, z) for u in (u0, u1)] for z in (0, 8.5)], 'pj', vers=(0, -1, 0), L=2.6)
    nappe([[(x, y, 19.4) for x in (a, b)] for y in (0, 17.)], 'zinc2', vers=(0, 0, 1), L=4); LOIN or [(bt(c+q*3.6-.8, c+q*3.6+.8, 9, 10.2, 19.4, 21.2, 'pjc'), [lathe(c+q*3.6+e, 9.6, 21.2, [(.16, 0), (.13, .6), (.17, .62), (.17, .7)], 'pjc', 8, L=9) for e in (-.45, 0, .45)]) for q in S2]
mat('ros', '#cfc7ad')
def halle(c, s):   # la grande halle : l'arcade et sa terrasse, l'horloge, le pignon en retrait et sa demi-rosace, la statue assise au faîte
    H = 17.45; Y = 15.4; a, b = c-H, c+H; arcades(a, b, 9); bandeau(a, b); garde(a+.3, b-.3); nappe([[(x, y, 8.56) for x in (a, b)] for y in (0, Y)], 'sge', vers=(0, 0, 1), L=5)
    E, zE, zA, R, hs = 14.6, 16.9, 22.4, 7.6, 9.6; pente = lambda x: zA-(zA-zE)*abs(x-c)/E; G.at(0, Y, 0).__enter__()
    T = np.linspace(0, pi, F3(41, 23, 13)); C = [(c+R*math.cos(t), hs+R*math.sin(t)) for t in T]; nappe([[(x, 0, z) for x, z in C], [(x, 0, pente(x)) for x, z in C]], 'pj', vers=(0, -1, 0), L=2); [nappe([[(x, 0, 8.5), (x, 0, pente(x))][::1] for x in (c+q*R, c+q*E)], 'pj', vers=(0, -1, 0), L=2) for q in S2]
    archivolte(c, R, hs, 8.5, [(0, -.30), (0, .16), (.10, .24), (.34, .24), (.40, .34), (.95, .34), (1.05, .22), (1.25, .18), (1.30, 0)], 'pjs'); nappe([[(x, y, z) for x, z in [(c+R, 8.5)]+C+[(c-R, 8.5)]] for y in (0, .9)], 'pjc', vers=(0, 0, -1), L=9)
    A = arcade(c, R, hs, F3(29, 15, 9), 8.5); G.add([(x, .8, z) for x, z in A], [np.arange(len(A))[None]], 've', L=9); f = lambda P, r, m='ros': tube([(x, .70, z) for x, z in P], r, m, 4 if LOIN else 5, L=9)   # la demi-rosace de fer
    n = 12; pt = lambda r, t: (c+R*r*math.cos(t), hs+R*r*math.sin(t)); [f([pt(r, t) for t in np.linspace(0, pi, F3(27, 15, 9))], e) for r, e in ((.17, .10), (.975, .13))]; f([(c-R, hs), (c+R, hs)], .13)
    for k in range(n):   # douze pétales : deux branches qui s'écartent du cœur, un bout rond ; dedans, la nervure et ses petits arcs
        t0 = (k+.5)*pi/n; d = pi/n/2; f([pt(.17, t0-d*.95), pt(.76, t0-d*.97)]+[pt(.76+.175*math.sin(a), t0-d*.97*math.cos(a)) for a in np.linspace(.25, pi-.25, F3(9, 6, 4))]+[pt(.76, t0+d*.97), pt(.17, t0+d*.95)], .075); LOIN or [f([pt(.17, t0+q*d), pt(.93, t0+q*d)], .03) for q in (-.36, .36)]; LOIN or [f([pt(q, t0-d*.95), pt(q+.02, t0), pt(q, t0+d*.95)], .03) for q in (.34, .48, .62, .76)]
    for q in S2:
        x = c+q*(R+1.95); bt(x-.55, x+.55, -.30, .1, 8.5, pente(x)-1.0, 'pjc'); bt(x-.68, x+.68, -.42, .1, pente(x)-1.9, pente(x)-1.6, 'pjs'); bt(x-.68, x+.68, -.40, .1, 8.5, 9.6, 'pjc'); bossage(c+q*(E-.65), 0, 8.5, zE-1.2, -q)
        c_ = c+q*(E-2.9); lathe_y0(c_, 0, 11.4, [(.85, 0), (.85, .12), (.62, .16), (.55, .04), (0, .04)], 'pjs'); boule(c_, -.10, 11.4, .34, 'pjs', (1, .6, 1.1), 9, 6); LOIN or [boule(c_+.70*math.cos(t), -.13, 11.4+.70*math.sin(t), .08, 'pjs', (1, .7, 1), 5, 4) for t in np.arange(12)*pi/6]
        # le rampant : la grosse corniche, les arceaux sur consoles
        X = [c+q*(E+.5), c]; Z = lambda x: pente(x) if abs(x-c) <= E else zE-(zA-zE)/E*(abs(x-c)-E); P = [(0, -1.55), (.10, -1.50), (.10, -1.30), (.02, -1.24), (.02, -.42), (.60, -.36), (.66, -.12), (.86, .04), (.86, .20), (.96, .34), (.96, .46), (-3, .56)]; nappe([[(x, -d, Z(x)+h) for x in X[::q]] for d, h in P], 'pjs', vers=(0, -1, -.1), L=9)
        m = F3(16, 16, 0)
        for i in range(m): x = c+q*(.45+(E-.7)*(i+.5)/m); z = Z(x); bt(x-.15, x+.15, -.52, .05, z-1.18, z-.40, 'pjs'); LOIN or (boule(x, -.30, z-1.20, .16, 'pjs', (.9, 1.1, .8), 6, 4), MOB or tube([(x+.45+.29*math.cos(t), -.30, z-.86+.30*math.sin(t)-q*.17) for t in np.linspace(0, pi, 7)], .075, 'pjs', 4, L=9))
        nappe([[(c+q*(E+.9), y, zE+.15), (c, y, zA+.55)] for y in (.5, 44)], 'zinc2', vers=(q*.3, 0, 1), L=5); nappe([[(c+q*E, y, z) for y in (0, 44)] for z in (8.5, zE+.2)], 'pj', vers=(q, 0, 0), L=5)
    for q in S2:   # la petite aile entre le pignon et le pavillon
        x0, x1 = sorted((c+q*E, c+q*(H+.05))); m = (x0+x1)/2; [nappe([[(x, 1.2, z) for x in p_] for z in (8.5, 17.0)], 'pj', vers=(0, -1, 0), L=2.6) for p_ in ((x0, m-.6), (m+.6, x1))]; [nappe([[(x, 1.2, z) for x in (m-.6, m+.6)] for z in p_], 'pj', vers=(0, -1, 0), L=2.6) for p_ in ((8.5, 14.0), (15.7, 17.0))]; G.at(0, 1.2, 0).__enter__(); [nappe([[(m+k*.6, yy, z) for yy in (0, .3)] for z in (14.0, 15.7)], 'pjc', vers=(-k, 0, 0), L=9) for k in S2]; droite(m, .6, 14.0, 15.7, .28); chambranle(m, .6, 14.0, 15.7); corniche(x0, x1, 17.0, 0, .6); garde(x0+.2, x1-.2, .3, 18.35, .8); G.st.pop()
    G.st.pop()
    [lathe(c+q*4.3, 8.2, 8.5, [(3.1, 0), (3.1, .22), (2.9, .30), (2.2, .82), (1.2, 1.14), (0, 1.24)], 'zinc2', F3(24, 14, 8), L=9) for q in S2]; tube([(c+.9, Y+1.2, zA), (c+.9, Y+1.2, zA+9.5)], [.09, .05], 'gmq2', 6, L=9); boule(c+.9, Y+1.2, zA+9.6, .13, 'dore' if 'dore' in MAT else 'let', nu=8, nv=5)
    F = lambda u, h: (c+.9+u*2.7, Y+1.2+.22*math.sin(u*6.5)*u, zA+7.5+h*1.8-.25*u); [nappe([[F(u, h) for u in np.linspace(a, a+1/3, 5)] for h in (0, 1)], m, vers=(0, k, 0), L=9) for k in S2 for a, m in ((0, 'dr1'), (1/3, 'let'), (2/3, 'dr2'))]
    socle(c, Y-.35, zA-.2, 1.7, 1.35, .95); assise(c, Y-.35, zA+1.5, 3.6, s); [volute_(c+q*2.1, Y-.5, zA-.2, .62, q) for q in S2]
    # l'horloge au milieu de la terrasse, la Seine et la Marne
    y = .10; bt(c-2.0, c+2.0, y-.35, y+.5, 8.5, 9.75, 'pjc'); bt(c-1.55, c+1.55, y-.30, y+.45, 9.75, 10.9, 'pjc'); X = np.linspace(0, pi, F3(17, 11, 7)); nappe([[(c+1.62*math.cos(t), yy, 10.9+1.62*math.sin(t)) for t in X] for yy in (y-.42, y+.5)], 'pjs', vers=(0, 0, 1), L=9); G.add([(c+1.60*math.cos(t), y-.30, 10.9+1.60*math.sin(t)) for t in X], [np.arange(len(X))[None]], 'pjc', L=9); horloge(c, y-.32, 10.85, .98); [couchee(c+q*.12, y-.05, 10.95, 1.02, q) for q in S2]
def volute_(x, y, z, r, q): tube([(x+q*r*(1-.8*t)*math.cos(t*8), y, z+r+r*(1-.8*t)*math.sin(t*8)) for t in np.linspace(0, 1, F3(22, 12, 7))], r*.22, 'pjs', 5, L=9)
def milieu():   # le corps du milieu, douze travées
    a, b = -24.4, 24.4; arcades(a, b, 12); bandeau(a, b); garde(a+.3, b-.3); nappe([[(x, y, 8.56) for x in (a, b)] for y in (0, 4.6)], 'sge', vers=(0, 0, 1), L=5); etages(a, b, 12, 17.2, .6, 0, 4.6, (0, 0)); garde(a+.1, b-.1, 4.95, 18.55, .85); nappe([[(x, y, 18.6) for x in (a, b)] for y in (4.6, 17)], 'zinc2', vers=(0, 0, 1), L=5)
def marquise(x0, x1):   # la marquise : les consoles de fer, les pannes, le verre, le chéneau à rosaces
    zw, zf, D = 7.05, 7.95, 4.3; Z = lambda y: zw+(zf-zw)*y/D; n = max(1, round((x1-x0)/4.1)); p = (x1-x0)/n; nappe([[(x, -y, Z(y)+.10) for x in np.linspace(x0, x1, n+1)] for y in (0, D)], 'vmq', vers=(0, 0, 1), L=9); nappe([[(x, -y, Z(y)+.08) for x in np.linspace(x0, x1, n+1)] for y in (0, D)], 'vmq', vers=(0, 0, -1), L=9)
    for y in (.15, 1.5, 2.9, D): _lz(x0, x1, -y-.05, -y+.05, Z(y)-.12, Z(y)+.10, 'gmq', 0, 9)
    _lz(x0, x1, -D-.14, -D+.02, zf-.10, zf+.22, 'gmq', 0, 9); LOIN or [boule(x, -D-.15, zf+.06, .07, 'gmq2', (1, .5, 1), 6, 4) for x in np.arange(x0+.4, x1, .82)]; LOIN or [_lz(x-.018, x+.018, -D, 0, Z(D/2)-.02, Z(D/2)+.02, 'gmq', 0, 9) for x in ()]
    for i in range(n+1):
        x = x0+i*p; e = .06; G.add([(x+s*e, -y, z) for s in S2 for y, z in ((0, zw-.28), (0, zw+.06), (D, zf+.04), (D, zf-.10))], [np.array([[0, 1, 2, 3]]), np.array([[7, 6, 5, 4]]), np.array([[0, 3, 7, 4]])], 'gmq', L=9); T = np.linspace(0, pi/2, F3(9, 6, 4)); tube([(x, -2.0*(1-math.cos(t)), 5.35+1.95*math.sin(t)) for t in T], .065, 'gmq', 5, L=9); bt(x-.07, x+.07, -.12, 0, 5.2, zw, 'gmq')
        if not LOIN: tube([(x, -.55-.36*math.cos(t), 6.55+.36*math.sin(t)) for t in np.linspace(0, 2*pi, 11)], .035, 'gmq2', 4, L=9); boule(x, -D-.2, zf+.34, .13, 'gmq2', (1, .6, 1.3), 6, 4)
    LOIN or [G.add([(x+s*.02, -y, Z(y)+z) for s in S2 for y, z in ((0, .02), (0, .13), (D, .13), (D, .02))], [np.array([[0, 1, 2, 3]]), np.array([[7, 6, 5, 4]]), np.array([[1, 5, 6, 2]]), np.array([[0, 3, 7, 4]])], 'gmq', L=9) for x in np.arange(x0+p/5, x1, p/5)]
def cote(s):   # le long côté (rue d'Alsace, rue du Faubourg-Saint-Martin), derrière le pavillon
    with G.at(s*89.6, 0, 0, rz=s*pi/2):
        u0, u1 = (17., 61.8) if s > 0 else (-61.8, -17.); n = 10; p = (u1-u0)/n; etages(u0, u1, n, 17.2, .8, 0, .15, (1, 1)); nappe([[(u, .75, z) for u in (u0, u1)] for z in (0, ZM)], 'pjc', vers=(0, -1, 0), L=6)
        for i in range(n): c = u0+(i+.5)*p; G.at(0, .15, 0).__enter__(); mur_arc(c-p/2, c+p/2, 0, ZM, c, 1.35, 4.2, 'pj', .55, .8, L=2.6); archivolte(c, 1.35, 4.2, .8, [(0, 0), (0, .06), (.22, .08), (.26, 0)], 'pjs'); cintree(c, 1.35, .8, 4.2, .45, nx=4); G.st.pop()
        for i in range(3): c = (u0-14.2+i*5.0) if s > 0 else (u1+14.2-i*5.0); mur_arc(c-2.5, c+2.5, 0, ZM, c, 1.35, 4.2, 'pj', .5, .8, L=2.6); archivolte(c, 1.35, 4.2, .8, [(0, 0), (0, .06), (.22, .08), (.26, 0)], 'pjs'); cintree(c, 1.35, .8, 4.2, .40, nx=4)
        bandeau(*sorted((s*0, s*61.8))); garde(u0, u1, .5, 18.55, .85)
def moitie(s):
    pavillon_(s*32., 7.55); halle(s*57., s); pavillon_(s*82.05, 7.55); marquise(*sorted((s*24.4, s*89.6))); cote(s)
def lettres():
    T = lambda P, e, ep: tube(P, .055, 'let', F3(6, 5, 4), L=9)
    for s in S2: mot('GARE DE L EST', s*57., -4.62, 8.28, .82, 0, 0, T, A2, larg=8.6); boule(s*57.+1.62, -4.62, 9.0, .09, 'let', (.8, .8, 1.5), 6, 4)
def lumieres(): [lathe(x, 2.4, 6.25, [(0, 0), (.20, .05), (.26, .28), (.12, .44), (.05, .95)], 'chd', F3(10, 8, 5), L=9) for x in np.arange(-72.6, 73, 4.07*(1 if not LOIN else 2)) if not 24 < abs(x) < 40]
def dedans():   # la nuit, derrière les vitres hautes : la halle éclairée
    for s in S2: A = arcade(s*57., 7.4, 9.6, 21, 8.6); G.add([(x, 16.9, z) for x, z in A], [np.arange(len(A))[None]], 'chd', L=9)
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for CUR, f in (('p_geM', lambda: (milieu(), marquise(-24.4, 24.4))), ('p_geG', lambda: moitie(-1)), ('p_geD', lambda: moitie(1))): G.objet(N(CUR)); f()
    G.objet(N('lum_gel')); lettres(); G.objet(N('lum_ge')); lumieres()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('gareE', sols={}, vu=('lum_gel', 'lum_ge'), r_l=.06, clair=.0)

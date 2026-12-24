# Le funiculaire de Montmartre : la voie double, les gares de fonte et de verre, la cabine de bois à gradins
#   python funiculaire.py <dossier> [échantillons] [leger|compte]     Repère : x vers le haut de la butte, -y vers le Sacré-Cœur, z en haut ; la pente monte de 0,42 m par mètre
import os, sys, re; ICI = os.path.dirname(os.path.abspath(__file__)); SRC = open(ICI+'/village.py').read(); exec(SRC.split("def tout(loin):")[0])
for n, c, k in (('fv', '#6f9a52', {}), ('fvf', '#3d5f33', {}), ('fcr', '#f1ead2', {}), ('fno', '#1b1d20', {}), ('fro', '#6b6f74', {}), ('fra', '#b9bec2', {}), ('fbe', '#b9b4a8', dict(tex='taille', ech=2.4)), ('fbo', '#cfc9bb', dict(tex='taille', ech=1.6)), ('ftr', '#5a4838', {}), ('fbal', '#8b857a', {}), ('fbois', '#9c6236', {}), ('fboisf', '#6e4222', {}), ('flai', '#c9a045', {}), ('ftoit', '#8fa39a', {}), ('ffon', '#2f5346', {}), ('ffonf', '#213c33', {}), ('fbr', '#a65f45', {}), ('fbrf', '#8a4b36', {}), ('fcui', '#4a2a1a', {}), ('fbl', '#1d3f78', {}), ('fbla', '#f4f1e6', {}), ('ffeu', '#fff0c8', {})): mat(n, c, **k)
T = .42; YA = 2.07; HS = 5.6*1.15
class pente:   # tout ce qui est modelé là-dedans suit la pente, les montants restant d'aplomb
    def __enter__(s): G.st.append((np.array([[1., 0, 0], [0, 1, 0], [T, 0, 1]]), np.zeros(3)))
    def __exit__(s, *a): G.st.pop()
t_ = lambda P, r, m, k=6: tube(P, r, m, k if not LOIN else 3, L=9)
b_ = lambda *a, b=.006: bx(*a, b, L=9)
def quadr(P, m): G.add([tuple(p) for p in P], [np.array([[0, 1, 2, 3]])], m, L=9)
def rond_y(x, y, z, R, m, e=.05, r=.03, rais=8, moyeu=.07):   # une roue, l'axe en travers
    n = F_(24, 14) if not LOIN else 9; A = np.linspace(0, 2*pi, n+1); nappe([[(x+(R+dr)*math.cos(a), y+dy, z+(R+dr)*math.sin(a)) for a in A] for dr, dy in ((-r*2, -e), (0, -e), (0, e), (-r*2, e), (-r*2, -e))], m, L=9, vers='dehors'); t_([(x, y-e*1.4, z), (x, y+e*1.4, z)], moyeu, m, 8); LOIN or [t_([(x, y, z), (x+R*.95*math.cos(a), y, z+R*.95*math.sin(a))], r*.7, m, 5) for a in np.arange(rais)*2*pi/rais]
def voie():
    D = 66.67/12; h = D/2; G.objet(N('voie'))
    with pente():
        for s in S2:
            y = s*YA; b_(-h, h, y-1.72, y+1.72, -.5, .055, 'fbe', b=.01); [b_(-h, h, *sorted((y+q*1.72, y+q*1.94)), -.5, .19, 'fbo', b=.02) for q in S2]
            for q in S2:   # le rail : le patin, l'âme, le champignon poli
                r = y+q*.72; b_(-h, h, r-.062, r+.062, .115, .130, 'fro', b=.004); LOIN or b_(-h, h, r-.010, r+.010, .13, .20, 'fro', b=.002); b_(-h, h, r-.034, r+.034, .19, .225, 'fra', b=.010)
            n = 9
            for i in range(n):
                x = -h+(i+.5)*D/n; b_(x-.11, x+.11, y-1.18, y+1.18, .03, .117, 'ftr', b=.014)
                if LOIN: continue
                for q in S2:
                    for p in S2: r = y+q*.72+p*.085; b_(x-.045, x+.045, r-.03, r+.03, .115, .148, 'fno', b=.006); boule(x, r+p*.012, .152, .018, 'fro', nu=6, nv=4)
            t_([(-h, y+.05, .245), (h, y+.05, .245)], .022, 'fno', 6)   # le câble, ses poulies de renvoi
            for x in ((-h/2, h/2) if not LOIN else (0,)): rond_y(x, y+.05, .15, .085, 'fro', .055, .02, 5, .03); [b_(x-.10, x+.10, y+.05+p*.10-.015, y+.05+p*.10+.015, .05, .19, 'fno') for p in S2]
        b_(-h, h, -.36, .36, -.5, .10, 'fbal', b=.01); LOIN or [boule(R_.uniform(-h, h), R_.uniform(-.33, .33), .10, R_.uniform(.018, .045), 'fbal', (1, 1, .7), 6, 4) for _ in range(120 if not MOB else 30)]
        for s in S2:   # le garde-corps : montants à boule, lisses, croisillons
            y = s*4.42; [t_([(-h, y, z), (h, y, z)], r, 'ffon', 6) for z, r in ((1.08, .028), (.62, .014), (.18, .016))]
    for s in S2:
        y = s*4.42; n = 4
        for i in range(n):
            x = -h+(i+.5)*D/n; g = T*x; t_([(x, y, g-.6), (x, y, g+1.10)], .026, 'ffon', 7); LOIN or (boule(x, y, g+1.15, .045, 'ffon', nu=9, nv=6), lathe(x, y, g+.0, [(.07, 0), (.07, .04), (.04, .10), (.03, .14)], 'ffon', 9, L=9), [t_([(x, y, g+.62), (x+q*.09, y, g+.80+q*.04), (x, y, g+1.02)], .010, 'ffon', 5) for q in S2])
        m = 14   # l'escalier de service, le long de la voie
        for i in range(m): x = -h+i*D/m; z = T*(x+D/m); b_(x, x+D/m, *sorted((s*4.02, s*4.36)), z-.55, z, 'fbo', b=.012)
    G.objet(N('buto'))
    for s in S2: y = s*YA; b_(-.18, .16, y-1.15, y+1.15, .30, .72, 'ftr', b=.03); [b_(.10, .20, y+q*.72-.09, y+q*.72+.09, -.3, .95, 'fno', b=.02) for q in S2]; [t_([(.2, y+q*.72, .85), (1.1, y+q*.72, .1)], .05, 'fno', 6) for q in S2]; [lathe_x(-.18, y+q*.72, .51) for q in S2]
def lathe_x(x, y, z): t_([(x, y, z), (x-.30, y, z)], .055, 'fro', 9); t_([(x-.30, y, z), (x-.34, y, z)], .15, 'fro', 12); LOIN or t_([(x-.04-.25*i/40, y+.095*math.cos(i*.94), z+.095*math.sin(i*.94)) for i in range(41)], .014, 'fno', 5)
def gare():
    L = 6.9; W = 5.45; G.objet(N('gare')); XP = (-6.4, -2.13, 2.13, 6.4)
    voute = lambda y, z0=HS: z0+1.25*(1-(y/(W+.5))**2)
    for x in XP:
        g = T*x
        for s in S2:   # la colonne de fonte : la base, le fût cannelé, le chapiteau à feuilles, les consoles en volute
            y = s*W; lathe(x, y, g-1.1, [(.24, 0), (.24, 1.30), (.21, 1.36), (.19, 1.40), (.17, 1.52), (.15, 1.60)], 'ffon', 14, L=9); lathe(x, y, g+.5, [(.125, 0), (.10, 2.2), (.095, 4.3)], 'ffon', 12, L=9); [lathe(x, y, g+z, [(.125, 0), (.155, .03), (.155, .07), (.12, .10)], 'flai', 12, L=9) for z in (1.35, 4.55)]
            lathe(x, y, g+4.8, [(.10, 0), (.12, .10), (.19, .34), (.21, .38), (.21, .44)], 'ffon', 12, L=9); LOIN or [lisr([(x+.10*c, y+.10*d, g+4.84), (x+.16*c, y+.16*d, g+5.02), (x+.25*c, y+.25*d, g+5.12), (x+.24*c, y+.24*d, g+5.04)], [.03, .034, .022, .008], 'ffon', 5, 4) for a in np.arange(8)*pi/4 for c, d in [(math.cos(a), math.sin(a))]]
            t_([(x, y, g+5.2), (x, y, g+HS)], .085, 'ffon', 8)
            lisr([(x, y-s*.08, g+4.7), (x, y-s*.35, g+5.6), (x, y-s*1.0, g+6.3), (x, y-s*1.75, g+voute(W-1.75)-.12)], [.05, .045, .04, .03], 'ffon', 7, 7); LOIN or tube([(x, y-s*(.52+.30*(1-i/26)*math.cos(i*.42)), g+6.1+.30*(1-i/26)*math.sin(i*.42)) for i in range(23)], .022, 'ffon', 5, L=9)
            for q in S2: lisr([(x+q*.06, y, g+5.0), (x+q*.30, y, g+5.75+q*.1), (x+q*.95, y, g+HS-.1+q*.40)], [.04, .034, .026], 'ffon', 6, 5)
        # la ferme cintrée : deux membrures et le treillis
        Y = np.linspace(-W, W, 23 if not LOIN else 9); t_([(x, y, g+voute(y)-.06) for y in Y], .045, 'ffon', 6); t_([(x, y, g+voute(y)-.42+.24*(abs(y)/W)**2) for y in Y], .034, 'ffon', 6)
        LOIN or [t_([(x, a, g+voute(a)-.06), (x, b, g+voute(b)-.42+.24*(abs(b)/W)**2)], .014, 'ffon', 4) for a, b in list(zip(Y, Y[1:]))+list(zip(Y[1:], Y))]
        LOIN or (lathe(x, 0, g+voute(0)-1.05, [(.0, 0), (.05, .06), (.09, .16), (.04, .26), (.05, .62)], 'ffon', 10, L=9), t_([(x, 0, g+voute(0)-1.05), (x, 0, g+voute(0)-1.45)], .012, 'fno', 5), lathe(x, 0, g+voute(0)-1.72, [(.34, 0), (.30, .08), (.10, .22), (.05, .30)], 'ffonf', 16, L=9))
    with pente():
        for s in S2:   # la sablière à croisillons, le chéneau, le lambrequin de zinc découpé
            y = s*W; [b_(-L, L, y-.05, y+.05, z, z+.07, 'ffon', b=.01) for z in (HS-.44, HS-.02)]; n = 24 if not LOIN else 8
            for i in range(n):
                a, b = -L+2*L*i/n, -L+2*L*(i+1)/n; t_([(a, y, HS-.40), (b, y, HS)], .014, 'ffon', 4); t_([(b, y, HS-.40), (a, y, HS)], .014, 'ffon', 4); LOIN or boule((a+b)/2, y, HS-.20, .036, 'flai', nu=7, nv=5)
            nappe([[(x, y+s*q, z) for x in (-L-.3, L+.3)] for q, z in ((.40, HS+.12), (.52, HS+.10), (.56, HS+.20), (.60, HS+.20), (.58, HS+.02), (.36, HS+.04))], 'ffonf', L=9, vers='d'); n = 46 if not LOIN else 12
            for i in range(n): c = -L-.2+(i+.5)*(2*L+.4)/n; w = (L+.2)/n*.94; k = 7 if not LOIN else 3; P = [(c+w*math.cos(t), y+s*.57, HS-.10+w*1.3*math.sin(t)-.02) for t in np.linspace(pi, 2*pi, k)]; Q = [(c-w, y+s*.57, HS+.05), (c+w, y+s*.57, HS+.05)]+P[::-1]; [G.add([(a, b+o, d) for a, b, d in Q], [np.arange(len(Q))[None] if (o > 0) else np.arange(len(Q))[::-1][None]], 'ffon', L=9) for o in (.006, -.006)]
        Y = np.linspace(-W-.45, W+.45, 13 if not LOIN else 7); n = 21 if not LOIN else 5   # les petits bois du vitrage, le faîtage et ses fleurons
        [t_([(x, y, voute(y)+.02) for y in Y], .016 if i % 4 else .03, 'ffon', 4) for i, x in enumerate(np.linspace(-L, L, n))]; [t_([(-L, y, voute(y)+.0), (L, y, voute(y)+.0)], .026, 'ffon', 5) for y in np.linspace(-W+.8, W-.8, 7 if not LOIN else 3)]
        b_(-L-.05, L+.05, -.07, .07, voute(0)+.02, voute(0)+.10, 'ffon', b=.02); LOIN or [lisr([(x, 0, voute(0)+.08), (x+q*.10, 0, voute(0)+.20), (x+q*.05, 0, voute(0)+.32), (x, 0, voute(0)+.38)], [.02, .022, .016, .006], 'ffon', 5, 4) for x in np.arange(-L+.3, L, .55) for q in S2]
        # la clôture côté talus : le soubassement de brique, la lisse de pierre
        y = W-.12; b_(-6.3, 6.3, y-.02, y+.18, -.3, .80, 'fbr', b=.01); b_(-6.3, 6.3, y-.06, y+.22, .80, .88, 'fbo', b=.015); LOIN or [b_(-6.3+i*.236+(.118 if j % 2 else 0), -6.3+i*.236+.225+(.118 if j % 2 else 0), y-.032, y, .02+j*.078, .02+j*.078+.068, ('fbr', 'fbrf', 'fbr')[(i*7+j*3) % 3], b=.004) for j in range(10) for i in range(53)]
        n = 12; X = np.linspace(-6.3, 6.3, n+1)
        for i, x in enumerate(X): b_(x-.035, x+.035, y+.0, y+.10, .88, 3.0, 'ffon', b=.008)
        for z in (2.35, 2.98): b_(-6.3, 6.3, y-.0, y+.10, z, z+.06, 'ffon', b=.008)
        LOIN or [t_([(x0+(x1-x0)*(.5+.48*math.cos(t)), y+.05, 2.38+.52*math.sin(t)) for t in np.linspace(0, pi, 11)], .014, 'ffon', 4) for x0, x1 in zip(X, X[1:])]
    for q in S2:   # le fronton de chaque bout : l'arc, les rayons, le panneau émaillé
        x = q*(L+.02); g = T*x; Y = np.linspace(-W-.45, W+.45, 19 if not LOIN else 7); t_([(x, y, g+voute(y)+.02) for y in Y], .06, 'ffon', 7); b_(x-.05, x+.05, -W, W, g+HS-.30, g+HS-.18, 'ffon', b=.02)
        for y in np.linspace(-W+.5, W-.5, 15 if not LOIN else 7): t_([(x, y, g+HS-.2), (x, y*1.0, g+voute(y))], .018, 'ffon', 5)
        LOIN or [t_([(x, y+.34*math.cos(t), g+HS+.42+.0+.34*math.sin(t)) for t in np.linspace(0, 2*pi, 17)], .016, 'ffon', 5) for y in (-3.55, -2.6, 2.6, 3.55)]
        b_(x-.03, x+.09 if q > 0 else x+.03, -2.6, 2.6, g+HS-.92, g+HS-.20, 'fbl', b=.015) if q > 0 else b_(x-.09, x+.03, -2.6, 2.6, g+HS-.92, g+HS-.20, 'fbl', b=.015); X_ = x+q*.095
        for r_, m in ((.05, 'fbla'),): t_([(X_, a, g+HS+b) for a, b in ((-2.5, -.85), (2.5, -.85), (2.5, -.27), (-2.5, -.27), (-2.5, -.85))], .016, m, 5)
        for s in S2: lisr([(x, s*2.6, g+HS-.55), (x, s*2.95, g+HS-.75), (x, s*3.25, g+HS-.55), (x, s*3.05, g+HS-.40), (x, s*2.92, g+HS-.55)], [.03, .034, .03, .024, .012], 'ffon', 6, 6)
    # le banc contre la clôture, la lanterne
    for x in (-3.2, 1.1):
        g = T*(x+1.05); y = W-.55; [b_(x, x+2.1, y-.02+i*.085, y+.05+i*.085, g+.44, g+.475, 'fbois', b=.008) for i in range(4)]; [b_(x, x+2.1, y+.34, y+.37, g+.60+i*.13, g+.70+i*.13, 'fbois', b=.008) for i in range(3)]; [(b_(x+q, x+q+.05, y, y+.34, g-.55 if q < 1 else g-.2, g+.44, 'ffon', b=.01), t_([(x+q+.025, y+.34, g+.40), (x+q+.025, y+.40, g+1.0)], .022, 'ffon', 6)) for q in (.12, 1.93)]
    G.objet(N('verre_gare'))
    with pente():
        Y = np.linspace(-W-.45, W+.45, 13 if not LOIN else 5); nappe([[(x, y, voute(y)+.035) for y in Y] for x in np.linspace(-L, L, 4)], 'miroir', vers=(0, 0, 1), L=9); nappe([[(x, W-.07, z) for x in (-6.3, 6.3)] for z in (.9, 2.98)], 'miroir', vers=(0, -1, 0), L=9)
    G.objet(N('lum_gare')); [boule(x, 0, T*x+voute(0)-1.76, .15, 'ffeu', nu=12, nv=8) for x in XP]
def cabine():
    LC, W, NC = 2.3, 1.15, 4; H = NC*LC/2; yh = lambda x: x*T+LC/2*T+1.05+3.35; G.objet(N('cab')); R = [(i, (i-1.5)*LC-LC/2, (i-1.5)*LC+LC/2) for i in range(NC)]; pan = lambda P, y, s, m: nappe([[(x, s*y, z) for x, z in P[:2]], [(x, s*y, z) for x, z in (P[3], P[2])]], m, vers=(0, s, 0), L=9)
    with pente():   # le châssis : les longerons rivetés, les traverses, les roues, les mâchoires du frein
        for s in S2:
            y = s*.72; b_(-H, H, y-.03, y+.03, .55, .83, 'fno', b=.006); [b_(-H, H, y-.09, y+.09, z, z+.03, 'fno', b=.005) for z in (.54, .81)]; LOIN or [boule(x, y+s*.034, z, .013, 'fro', (1, .6, 1), 6, 3) for x in np.arange(-H+.1, H, .23) for z in (.60, .77)]
            for x in (-3.7, -2.5, 2.5, 3.7): rond_y(x, y, .225+.33, .33, 'fro', .055, .035, 8); LOIN or (b_(x-.13, x+.13, y+s*.09, y+s*.17, .44, .68, 'fno', b=.02), [b_(x-.36, x+.36, y+s*.09, y+s*.13, .72+j*.025, .74+j*.025, 'fro', b=.003) for j in range(4)])
            t_([(-H+.4, s*1.0, .52), (H-.4, s*1.0, .52)], .055, 'fra', 8); LOIN or [t_([(x, s*1.0, .52), (x+.05, s*1.0, .52)], .075, 'flai', 9) for x in np.arange(-3.6, 3.8, 1.2)]
        for x in np.arange(-H+.05, H+.1, 1.13): b_(x-.05, x+.05, -.95, .95, .60, .78, 'fno', b=.01)
        for x in (-2.5, -3.7, 2.5, 3.7): t_([(x, -.8, .555), (x, .8, .555)], .045, 'fro', 7)
    for i, x0, x1 in R:
        f = x1*T+1.05; cx = (x0+x1)/2; ouv = i in (0, 3); q = -1 if i == 0 else 1; sill = f+1.10
        for a, b in ((x0+.03, x0+.10), (x1-.10, x1-.03)): [b_(a, b, *sorted((s*.62, s*.70)), a*T+.8, f, 'fno') for s in S2]
        for s in S2:   # le flanc de lames, ses cadres, ses filets crème
            P = [(x0, x0*T+.42), (x1, x1*T+.42), (x1, sill), (x0, sill)]; pan(P, W, s, 'fv')
            n = 16
            if not LOIN: [b_(x0+j*LC/n-.004, x0+j*LC/n+.004, *sorted((s*W, s*(W+.004))), (x0+j*LC/n)*T+.44, sill-.02, 'fvf', b=.001) for j in range(1, n)]
            for a, b in ((x0+.03, cx-.04), (cx+.04, x1-.03)):
                K = [(a+.05, (a+.05)*T+.66), (b-.05, (b-.05)*T+.66), (b-.05, sill-.13), (a+.05, sill-.13)]
                for e, r, m in ((0, .024, 'fv'), (.055, .008, 'fcr')): Z = [(K[0][0]+e, K[0][1]+e*1.4), (K[1][0]-e, K[1][1]+e*.7), (K[2][0]-e, K[2][1]-e), (K[3][0]+e, K[3][1]-e)]; t_([(x, s*(W+.008), z) for x, z in Z+Z[:1]], r, m, 5)
            with pente(): b_(x0, x1, *sorted((s*(W-.02), s*(W+.035))), .40, .50, 'fvf', b=.012); b_(x0, x1, *sorted((s*(W+.02), s*(W+.045))), .505, .525, 'fcr', b=.004)
            b_(x0, x1, *sorted((s*(W-.05), s*(W+.05))), sill-.02, sill+.045, 'fboisf', b=.014); b_(x0, x1, *sorted((s*(W+.0), s*(W+.02))), sill-.06, sill-.035, 'fcr', b=.004)
            PX = [x0+.045, x1-.045]+([cx-.40, cx+.40] if not ouv else [cx]); zt = f+2.42
            for x in PX: b_(x-.045, x+.045, *sorted((s*(W-.05), s*(W+.035))), sill, yh(x)-.02, 'fv', b=.012); LOIN or (b_(x-.014, x+.014, *sorted((s*(W+.03), s*(W+.045))), sill+.08, zt-.05, 'fcr', b=.004), lathe(x, s*(W+.012), zt-.14, [(.052, 0), (.062, .02), (.062, .05), (.052, .07)], 'flai', 8, L=9))
            if not ouv:   # les croisées, l'imposte
                b_(x0, x1, *sorted((s*(W-.045), s*(W+.03))), zt-.04, zt+.05, 'fv', b=.012); XX = sorted(PX)
                for a, b in zip(XX, XX[1:]):
                    if LOIN: continue
                    a, b = a+.045, b-.045; [b_(*l, *sorted((s*(W-.03), s*(W+.012))), z0, z1, 'fbois', b=.006) for l, z0, z1 in (((a, a+.04), sill+.04, zt-.04), ((b-.04, b), sill+.04, zt-.04), ((a, b), sill+.04, sill+.10), ((a, b), zt-.09, zt-.04))]
                    c, w = (a+b)/2, (b-a)/2; t_([(c+w*.95*math.cos(t), s*(W+.0), zt+.06+min(.42, w*.9)*math.sin(t)) for t in np.linspace(0, pi, 11)], .016, 'fcr', 5)
            else:   # la plate-forme ouverte : la main courante de laiton, les balustres, l'arcade de bois
                t_([(x0+.05, s*W, sill+.28), (x1-.05, s*W, sill+.28)], .024, 'flai', 8); LOIN or [lathe(x, s*W, sill+.04, [(.018, 0), (.026, .05), (.012, .10), (.020, .16), (.012, .22), (.016, .24)], 'flai', 8, L=9) for x in np.linspace(x0+.22, x1-.22, 11)]
                XX = sorted(PX)
                for a, b in zip(XX, XX[1:]): [lisr([(e+d*.04, s*W, zt-.32), (e+d*.10, s*W, zt-.10), (e+d*.32, s*W, zt+.04), (e+d*(b-a)/2, s*W, zt+.07)], [.028, .028, .024, .022], 'fv', 6, 5) for e, d in ((a, 1), (b, -1))]
            # le haut de la paroi, jusque sous le toit
            Q_ = [(x0, zt+.05 if ouv else max(zt+.05, yh(x0)-.34)), (x1, zt+.05 if ouv else yh(x1)-.34), (x1, yh(x1)), (x0, yh(x0))]; (pan([(x0, yh(x0)-.30), (x1, yh(x1)-.30), (x1, yh(x1)), (x0, yh(x0))], W, s, 'fv'), pan([(x0, yh(x0)-.30), (x1, yh(x1)-.30), (x1, yh(x1)), (x0, yh(x0))], W-.03, -s, 'fbois'))
            with pente(): b_(x0, x1, *sorted((s*(W-.04), s*(W+.03))), T*LC/2+4.40-.34, T*LC/2+4.40-.28, 'fcr', b=.008)
        b_(x0, x1, -W, W, f-.05, f, 'fno', b=.005)
        if ouv:   # le bout : le tablier de lames, le phare, le tampon, le frein à volant
            xe = q*H; X_ = lambda d: xe+q*d; zb = xe*T+.42; b_(*sorted((X_(-.03), X_(.03))), -W, W, zb, sill, 'fv', b=.008); b_(*sorted((X_(-.05), X_(.06))), -W-.03, W+.03, sill-.02, sill+.045, 'fboisf', b=.014)
            LOIN or [b_(*sorted((X_(.03), X_(.036))), y-.004, y+.004, zb+.02, sill-.04, 'fvf', b=.001) for y in np.linspace(-W, W, 17)[1:-1]]
            for a, b in ((-W+.08, -.38), (.38, W-.08)): Z = [(a, zb+.14), (b, zb+.14), (b, sill-.13), (a, sill-.13)]; t_([(X_(.038), y, z) for y, z in Z+Z[:1]], .010, 'fcr', 5)
            t_([(X_(.03), 0, sill-.42), (X_(.16), 0, sill-.42)], .17, 'fno', 16); t_([(X_(.16), 0, sill-.42), (X_(.19), 0, sill-.42)], [.19, .175], 'flai', 16); [(t_([(X_(.03), y, zb+.12), (X_(.26), y, zb+.12)], .05, 'fro', 8), t_([(X_(.26), y, zb+.12), (X_(.30), y, zb+.12)], .14, 'fro', 12)) for y in (-.72, .72)]
            t_([(X_(0), -W+.05, sill+.28), (X_(0), W-.05, sill+.28)], .024, 'flai', 8); LOIN or [lathe(xe, y, sill+.04, [(.018, 0), (.026, .05), (.012, .10), (.020, .16), (.012, .22), (.016, .24)], 'flai', 8, L=9) for y in np.linspace(-W+.2, W-.2, 11)]
            [b_(xe-.045, xe+.045, y-.045, y+.045, sill, yh(xe)-.02, 'fv', b=.012) for y in (-W+.03, -.40, .40, W-.03)]; b_(xe-.03, xe+.03, -W, W, yh(xe)-.34, yh(xe)+.0, 'fv', b=.01); b_(*sorted((X_(-.04), X_(.045))), -W, W, yh(xe)-.36, yh(xe)-.30, 'fcr', b=.008)
            if not LOIN:
                xf = X_(-.42); lathe(xf, -.45, f, [(.10, 0), (.10, .04), (.05, .09), (.035, .2), (.035, 1.05), (.055, 1.08), (.03, 1.14)], 'fno', 10, L=9); t_([(xf+.23*math.cos(a), -.45+.23*math.sin(a), f+1.14) for a in np.linspace(0, 2*pi, 21)], .020, 'flai', 6); [t_([(xf, -.45, f+1.14), (xf+.23*math.cos(a), -.45+.23*math.sin(a), f+1.14)], .010, 'flai', 5) for a in np.arange(5)*2*pi/5]; t_([(xf+.23, -.45, f+1.14), (xf+.23, -.45, f+1.26)], .016, 'fbois', 7)
        if i: g = x0*T+1.05; b_(x0-.03, x0+.03, -W, W, g-.05, f+.0, 'fboisf', b=.006); LOIN or [b_(x0-.036, x0-.03, y-.33, y+.33, g+.12, f-.10, 'fcr', b=.002) for y in (-.72, 0, .72)]
        if not ouv: [b_(x0-.03 if i == 1 else x1-.03, x0+.03 if i == 1 else x1+.03, a, b, f if i == 1 else f, yh(x0 if i == 1 else x1)-.05 if z else f+1.05, 'fbois', b=.006) for a, b, z in ((-W, -.80, 1), (.80, W, 1), (-.80, -.40, 0), (.40, .80, 0))]
    # le toit galbé d'un seul tenant, relevé en visière aux deux bouts
    O = T*LC/2+4.40; X = [-H-1.0, -H-.75, -H-.45, -H, H, H+.45, H+.75, H+1.0]; dz = [.42, .20, .06, 0, 0, .05, .18, .38]; Y = np.linspace(-W-.27, W+.27, F_(15, 9) if not LOIN else 7); gal = lambda y: .30*(1-(abs(y)/(W+.27))**2.3)
    dessus = [[(x, y, T*x+O+d+gal(y)+.05) for y in Y] for x, d in zip(X, dz)]; nappe(dessus, 'ftoit', vers=(0, 0, 1), L=9); nappe([[(x, y, z-.06) for x, y, z in l] for l in dessus], 'fbois', vers=(0, 0, -1), L=9)
    for s in S2: t_([l[0 if s < 0 else -1] for l in dessus], .036, 'fcr', 6); LOIN or t_([(x, y+s*.0, z-.075) for x, y, z in [l[0 if s < 0 else -1] for l in dessus]], .016, 'flai', 5)
    [t_([(x, y, z-.01) for x, y, z in l], .040, 'fcr', 6) for l in (dessus[0], dessus[-1])]
    if not LOIN:
        [t_([(x, y, T*x+O+gal(y)+.055) for y in Y], .012, 'ftoit', 4) for x in np.arange(-H, H+.1, .575)]; n = 40
        with pente():
            for s in S2: [G.add([(c-w, y_, O-.02), (c+w, y_, O-.02)]+[(c+w*math.cos(t), y_, O-.10+w*.9*math.sin(t)) for t in np.linspace(0, -pi, 7)], [np.arange(9)[None] if k else np.arange(9)[::-1][None]], 'fcr', L=9) for i in range(n) for k in (0, 1) for c, w, y_ in [(-H+(i+.5)*2*H/n, H/n*.93, s*(W+.262)+(.003 if k else -.003))]]
    # dedans : le plafond de lames, les bancs, les barres de laiton, les poignées de cuir, les tulipes
    G.objet(N('i_cab'))
    with pente(): nappe([[(x, y, O-.06) for y in (-W+.03, W-.03)] for x in (-H, H)], 'fbois', vers=(0, 0, -1), L=9); LOIN or [b_(-H, H, y-.006, y+.006, O-.068, O-.06, 'fboisf', b=.001) for y in np.linspace(-W+.1, W-.1, 13)]
    for i, x0, x1 in R:
        f = x1*T+1.05; cx = (x0+x1)/2; nappe([[(x, y, f+.004) for y in (-W+.03, W-.03)] for x in (x0, x1)], 'fboisf', vers=(0, 0, 1), L=9); LOIN or [b_(x0, x1, y-.012, y+.012, f+.004, f+.012, 'fbois', b=.002) for y in np.linspace(-W+.15, W-.15, 15)]
        if i in (0, 3): continue
        for s in S2:
            pan([(x0, f), (x1, f), (x1, f+1.1), (x0, f+1.1)], W-.02, -s, 'fbois')
            [b_(x0+.1, x1-.1, *sorted((s*(W-.10-j*.085), s*(W-.17-j*.085))), f+.45, f+.48, 'fbois', b=.008) for j in range(5)]; [b_(x0+.1, x1-.1, *sorted((s*(W-.05), s*(W-.075))), f+.58+j*.12, f+.67+j*.12, 'fbois', b=.008) for j in range(4)]; [b_(x-.03, x+.03, *sorted((s*(W-.05), s*(W-.50))), f, f+.45, 'fboisf', b=.01) for x in (x0+.3, cx, x1-.3)]
            t_([(x0+.05, s*.62, f+2.30), (x1-.05, s*.62, f+2.30)], .016, 'flai', 6)
            if not LOIN:
                for x in np.linspace(x0+.35, x1-.35, 4): t_([(x, s*.62, f+2.30), (x, s*.62, f+2.10)], .012, 'fcui', 5); t_([(x+.07*math.sin(a), s*.62, f+2.03+.07*math.cos(a)) for a in np.linspace(0, 2*pi, 13)], .011, 'fbla', 5)
        [t_([(x, 0, f), (x, 0, yh(x)-.08)], .020, 'flai', 8) for x in (cx,)]
        for x in (x0+.55, x1-.55): z = yh(x)-.07; lathe(x, 0, z-.22, [(.10, 0), (.085, .06), (.04, .13), (.03, .22)], 'flai', 10, L=9); boule(x, 0, z-.24, .085, 'ffeu', nu=10, nv=7)
    for q in S2: xe = q*H; t_([(xe+q*.185, 0, xe*T+(T*LC if q < 0 else 0)+1.05+1.10-.42), (xe+q*.215, 0, xe*T+(T*LC if q < 0 else 0)+1.05+1.10-.42)], [.155, .08], 'ffeu', 14)
    G.objet(N('verre_cab'))
    for i, x0, x1 in R[1:3]:
        f = x1*T+1.05
        for s in S2: pan([(x0+.05, f+1.14), (x1-.05, f+1.14), (x1-.05, yh(x1)-.32), (x0+.05, yh(x0)-.32)], W-.012, s, 'miroir')
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; voie(); gare(); cabine()
if __name__ == '__main__':
    S_ = "if True:\n"+SRC.split("if __name__ == '__main__':\n")[1]; S_ = S_.replace('/village', '/funiculaire').replace("('dv', 'dw', 'dvp', 'band', 'cons', 'store', 'storr', 'porte')", "()"); S_ = re.sub(r"if bou: pl_ = .*?(?=            for q in pl_:)", "pl_ = []\n", S_, flags=re.S); exec(S_)

# L'Arc de Triomphe de l'Étoile (Chalgrin, 1806-1836), d'après le monument : 44,8 m sur 22,2 et 49,5 de haut ; la grande arche 29,2 sur 14,6 ; les petites 18,7 sur 8,4
#   python arc.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y vers les Champs-Élysées, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c, k in (('p', '#e6dcc6', dict(tex='assise', ech=5.2)), ('pt', '#ebe2ce', PI_), ('ps', '#efe7d5', PI_), ('pf', '#d3c8b1', PI_), ('po', '#b9ae98', PI_), ('gr', '#8d8b86', PI_), ('bz', '#5b5138', {}), ('bz2', '#8d7a47', {}), ('fte', '#23291f', {}), ('fteo', '#a58a4a', {})): mat(n, c, **k)
LM = 1.3; A, B, HA, LA, HS, LS = 22.4, 11.1, 29.19, 7.31, 18.68, 4.22; ZI = HA-LA; ZS = HS-LS; ZE = 30.6; XP = (A+LA)/2; YP = (B+LS)/2   # demi-longueur, demi-profondeur, arches (haut, demi-largeur), naissances, entablement, milieu des piles
FACES = [(0, 0), (1, pi)]; COTES = [(1, pi/2), (-1, -pi/2)]
IMP = [(0, -1.35), (.16, -1.30), (.16, -.98), (.26, -.92), (.26, -.52), (.42, -.40), (.66, -.22), (.70, -.02), (.62, .06), (0, .16)]
def corps():
    G.objet(N('arc'))
    for _, rz in FACES:   # les deux grandes faces
        with G.at(0, 0, 0, rz=rz):
            with G.at(0, -B, 0):
                mur_arc(-A, A, 0, ZE, 0, LA, ZI, 'p', 0, n=(41, 23, 13), L=2.2)
                archivolte(0, LA, ZI, ZI, [(0, -.02), (0, .10), (.42, .13), (.46, .20), (.95, .23), (1.0, .32), (1.32, .40), (1.40, .46), (1.52, .44), (1.60, 0)] if not LOIN else [(0, 0), (0, .15), (1.0, .3), (1.52, .44), (1.6, 0)], 'pt', n=(45, 23, 13))
                if not LOIN: n = F_(46, 26); [boule((LA+1.18)*math.cos(t), -.40, ZI+(LA+1.18)*math.sin(t), .115, 'ps', (1, .8, 1), 6, 4) for t in np.linspace(.03, pi-.03, n)]; n = F_(38, 20); [boule((LA+.70)*math.cos(t), -.18, ZI+(LA+.70)*math.sin(t), .17, 'ps', (1, .6, 1), 5, 4) for t in np.linspace(.03, pi-.03, n)]
                # la clé : la console à volutes et sa feuille
                bx(-.80, .80, -.95, .1, HA-.15, ZE+.05, 'pt', .05); LOIN or ([volute(s*.82, -.70, ZE-.45, .36, s, 'pt', .05) for s in S2], [volute(s*.82, -.55, HA+.18, .24, s, 'pt', .05) for s in S2]); acanthe(0, -.95, ZE-.2, 1.25, 1.5, 'ps', pend=1)
                for s in S2:   # l'imposte, les socles, les chaînes d'angle
                    a, b = sorted((s*LA, s*A)); moulure(a-.0, b+.0, [(q, ZI+h) for q, h in (IMP if not LOIN else IMP[1::3]+IMP[-1:])], 'pt'); LOIN or [boule(x, -.60, ZI-.34, .10, 'ps', (1, .7, 1), 5, 4) for x in np.arange(a+.2, b, F_(.36, .8))]
                    moulure(a-.0, b+.0, [(.62, 0), (.62, 1.05), (.50, 1.15), (.50, 1.85), (.36, 2.05), (.30, 2.30), (.12, 2.45), (0, 2.5)] if not LOIN else [(.62, 0), (.55, 1.8), (.12, 2.45), (0, 2.5)], 'pt')
                    moulure(a, b, [(.0, ZE-.95), (.12, ZE-.92), (.12, ZE-.70), (.20, ZE-.62), (0, ZE-.55)], 'pt'); profil([(s*XP-5.7, ZI+1.0), (s*XP+5.7, ZI+1.0), (s*XP+5.7, ZE-1.5), (s*XP-5.7, ZE-1.5)], [(0, 0), (0, .16), (.12, .22), (.20, .22), (.30, .10), (.42, .06), (.42, -.02)] if not LOIN else [(0, 0), (0, .2), (.4, .02)], 'pt', L=9)
    for s, rz in COTES:   # les deux petites faces
        with G.at(0, 0, 0, rz=rz):
            with G.at(0, -A, 0):
                mur_arc(-B, B, 0, ZE, 0, LS, ZS, 'p', 0, n=(33, 17, 11), L=2.2)
                archivolte(0, LS, ZS, ZS, [(0, -.02), (0, .10), (.32, .12), (.36, .20), (.72, .22), (.78, .32), (1.0, .36), (1.08, 0)] if not LOIN else [(0, 0), (0, .15), (.9, .33), (1.08, 0)], 'pt', n=(33, 17, 11)); LOIN or [boule((LS+.88)*math.cos(t), -.33, ZS+(LS+.88)*math.sin(t), .10, 'ps', (1, .8, 1), 5, 4) for t in np.linspace(.04, pi-.04, F_(30, 16))]
                bx(-.52, .52, -.72, .1, HS-.1, HS+1.35, 'pt', .04); LOIN or [volute(q*.54, -.52, HS+.95, .26, q, 'pt', .05) for q in S2]; acanthe(0, -.72, HS+1.25, .9, 1.0, 'ps', pend=1)
                moulure(-B, B, [(q, ZI+h) for q, h in (IMP if not LOIN else IMP[1::3]+IMP[-1:])], 'pt'); moulure(-B, B, [(.0, ZE-.95), (.12, ZE-.92), (.12, ZE-.70), (.20, ZE-.62), (0, ZE-.55)], 'pt')
                for q in S2:
                    a, b = sorted((q*LS, q*B)); moulure(a, b, [(.62, 0), (.62, 1.05), (.50, 1.15), (.50, 1.85), (.36, 2.05), (.30, 2.30), (.12, 2.45), (0, 2.5)] if not LOIN else [(.62, 0), (.55, 1.8), (.12, 2.45), (0, 2.5)], 'pt'); moulure(a, b, [(q_*.6, ZS+h*.6) for q_, h in (IMP if not LOIN else IMP[1::3]+IMP[-1:])], 'pt')
                    profil([(q*YP-2.5, 4.4), (q*YP+2.5, 4.4), (q*YP+2.5, ZS-1.9), (q*YP-2.5, ZS-1.9)], [(0, 0), (0, .08), (.10, .12), (.20, .04), (.20, -.08)], 'pt', L=9)
                profil([(-8.6, ZI+1.0), (8.6, ZI+1.0), (8.6, ZE-1.5), (-8.6, ZE-1.5)], [(0, 0), (0, .16), (.12, .22), (.20, .22), (.30, .10), (.42, .06), (.42, -.02)] if not LOIN else [(0, 0), (0, .2), (.4, .02)], 'pt', L=9)
    # le passage : les murs des piles sous la grande arche, percés des petites arches, puis la voûte à caissons
    for s in S2:
        with G.at(s*LA, 0, 0, rz=-s*pi/2):
            mur_arc(-B, B, 0, ZI, 0, LS, ZS, 'p', 0, n=(33, 17, 11), L=2.2); archivolte(0, LS, ZS, ZS, [(0, -.02), (0, .08), (.5, .14), (.9, .22), (1.0, 0)], 'pt', n=(29, 15, 9)); moulure(-B, B, [(q*.8, ZI+h) for q, h in IMP], 'pt', False); [moulure(*sorted((q*LS, q*B)), [(.40, 0), (.40, 1.6), (.12, 1.9), (0, 2.0)], 'pt') for q in S2]
            [profil([(q*YP-2.5, 4.0), (q*YP+2.5, 4.0), (q*YP+2.5, ZI-2.4), (q*YP-2.5, ZI-2.4)], [(0, 0), (0, .06), (.14, .10), (.22, .02)], 'pt', L=9) for q in S2]
    def voute(R, z0, a, b, nz, ny, nom='p'):   # caissons : le quadrillage saillant, le fond en retrait, la rosace
        q = lambda t, y, d: ((R-d)*math.cos(t), y, z0+(R-d)*math.sin(t)); T = np.linspace(0, pi, nz+1); Y = np.linspace(a, b, ny+1); m = .17
        for i in range(nz):
            for j in range(ny):
                t0_, t1 = T[i], T[i+1]; y0, y1 = Y[j], Y[j+1]; dt, dy = (t1-t0_)*m, (y1-y0)*m; k = F3(4, 3, 2); H = lambda e, d: [[q(t, y, d) for t in np.linspace(t0_+dt*e, t1-dt*e, k)] for y in (y0+dy*e, y1-dy*e)]
                C = lambda e, d: [q(t, y0+dy*e, d) for t in np.linspace(t0_+dt*e, t1-dt*e, k)]+[q(t, y1-dy*e, d) for t in np.linspace(t1-dt*e, t0_+dt*e, k)]; c_ = (t0_+t1)/2
                nappe([C(*w) for w in ([(0, 0), (1, 0), (1, -.18), (1.35, -.18), (1.35, -.32), (1.8, -.36), (1.8, -.50)] if not LOIN else [(0, 0), (1, 0), (1.6, -.5)])], 'pt', ferme=True, vers=(-math.cos(c_), 0, -math.sin(c_)), L=9); nappe(H(1.8, -.50) if not LOIN else H(1.6, -.5), 'pf', vers=(-math.cos(c_), 0, -math.sin(c_)), L=9)
                if not LOIN:
                    p = q(c_, (y0+y1)/2, -.46); e = min((y1-y0), R*(t1-t0_))*.24
                    with G.at(*p, ry=-(c_-pi/2)): [boule(e*.62*math.cos(w), e*.62*math.sin(w), -.06, e*.32, 'ps', (1, 1, .6), F_(5, 4), 3) for w in np.arange(F_(6, 5))*2*pi/F_(6, 5)]; boule(0, 0, -.12, e*.30, 'ps', nu=6, nv=4)
    voute(LA, ZI, -B, B, 11, 9)
    for s in S2:   # les petites voûtes, d'une face à l'autre des piles
        with G.at(0, 0, 0, rz=pi/2): voute(LS, ZS, *sorted((-s*LA, -s*A)), 7, 6)
        for q in S2: nappe([[(x, q*LS, z) for x in np.linspace(s*LA, s*A, 6)] for z in (0, ZS)], 'p', vers=(0, -q, 0), L=2.4)
        with G.at(0, 0, 0): [moulure_y(s, q) for q in S2]
def moulure_y(s, q):   # l'imposte court dans les petits passages
    with G.at(0, q*LS, 0, rz=0 if q > 0 else pi): moulure(*sorted((s*LA, s*A)) if q > 0 else sorted((-s*LA, -s*A)), [(a*.55, ZS+h*.6) for a, h in IMP[::2]], 'pt', False)
def haut():
    G.objet(N('haut')); C = RECT(A, B)
    tour(C, [(.0, ZE-.1), (.30, ZE), (.30, ZE+.38), (.40, ZE+.42), (.40, ZE+.84), (.50, ZE+.88), (.62, ZE+1.06), (.62, ZE+1.16), (.12, ZE+1.22)] if not LOIN else [(0, ZE-.1), (.35, ZE), (.62, ZE+1.1), (.12, ZE+1.22)], 'pt')   # l'architrave
    zf = ZE+1.22; tour(C, [(.12, zf), (.12, zf+2.25)], 'pf'); zc = zf+2.25   # le fond de la frise
    K = [(.12, zc), (.30, zc+.06), (.30, zc+.40), (.48, zc+.48), (.48, zc+.95), (1.55, zc+1.02), (1.60, zc+1.55), (1.78, zc+1.66), (2.05, zc+2.02), (2.05, zc+2.16), (.55, zc+2.32)]; tour(C, K if not LOIN else [K[0], K[4], K[5], K[8], K[10]], 'pt')
    if not LOIN:
        for (a, rz, l) in ((B, 0, A), (B, pi, A), (A, pi/2, B), (A, -pi/2, B)):
            with G.at(0, 0, 0, rz=rz):
                n = round(2*(l+.5)/F_(.62, 1.24)); [bx(x-.16, x+.16, -a-1.46, -a-.45, zc+.62, zc+1.0, 'pt', .03, L=9) for x in np.linspace(-l-.4, l+.4, n)]; n = round(2*l/F_(.30, .75)); [boule(x, -a-.36, zc+.24, .13, 'ps', (.8, .7, 1.25), 5, 4) for x in np.linspace(-l, l, n)]
                n = round(2*(l+1.8)/F_(2.6, 2.6)); [(boule(x, -a-1.96, zc+1.80, .24, 'ps', (1, .9, 1.05), F_(9, 6), F_(7, 4)), [boule(x+.26*math.cos(w), -a-1.86, zc+1.82+.26*math.sin(w), .11, 'ps', nu=5, nv=4) for w in np.arange(7)*2*pi/7], boule(x, -a-2.18, zc+1.74, .10, 'ps', nu=6, nv=4)) for x in np.linspace(-l-1.6, l+1.6, n)]   # les mufles de lion
    # la grande frise : le départ et le retour des armées, une foule de deux mètres de haut
    pas = F3(.78, 1.0, 1.9); D_ = (((-A, A), B, 0), ((-B, B), A, pi/2), ((-A, A), B, pi), ((-B, B), A, -pi/2)); k = 0
    for (a, b), d, rz in D_:
        with G.at(0, 0, 0, rz=rz):
            for x in np.arange(a+.3, b-.1, pas):
                if k % 13 == 6: cheval_frise(x+.3, -d-.20, zf+.06)
                i = (k*5+k//7) % 7; statue(f'fr{i}', ((-.75, -.55, -.02), (.75, .45, 2.3)), .034, 300, FRISE[i], 'ps', 110, x, -d-.24, zf+.05, 1.08, rz=.25*math.sin(k*1.9), mir=1 if k % 3 else -1, ec=.62); k += 1
    # l'attique : le mur, les pilastres aux palmes, les trente boucliers, la corniche, le chéneau et ses palmettes
    za = zc+2.32; HT = 8.1; a, b = A-.55, B-.55; Ca = RECT(a, b); tour(Ca, [(0, za-.3), (.0, za), (.42, za), (.42, za+.80), (.30, za+.95), (.10, za+1.10), (0, za+1.15)], 'pt'); tour(Ca, [(0, za+1.15), (0, za+HT)], 'p', L=2.4)
    zt = za+HT; tour(Ca, [(0, zt-1.1), (.16, zt-1.05), (.16, zt-.62), (.34, zt-.50), (.34, zt-.18), (.92, zt-.10), (.98, zt+.28), (1.22, zt+.55), (1.22, zt+.70), (.35, zt+.82)] if not LOIN else [(0, zt-1.1), (.34, zt-.2), (.95, zt-.1), (1.22, zt+.6), (.35, zt+.82)], 'pt'); tour(Ca, [(.35, zt+.82), (.35, zt+1.9), (.45, zt+1.95), (.45, zt+2.15), (-.3, zt+2.15), (-.3, zt+.9)], 'pt'); G.add([(x, y, zt+.95) for x, y in RECT(a, b)], [np.arange(4)[None]], 'po', L=9)
    for d, l, rz, n in ((b, a, 0, 10), (b, a, pi, 10), (a, b, pi/2, 5), (a, b, -pi/2, 5)):
        with G.at(0, -d, 0, rz=0) if False else G.at(0, 0, 0, rz=rz):
            w = 2*l/n
            for i in range(n+1):
                x = -l+i*w+(.22 if i == 0 else -.22 if i == n else 0); bx(x-.52, x+.52, -d-.24, -d+.05, za+1.15, zt-1.05, 'pt', .03, L=2)
                if not LOIN:   # l'épée et les palmes
                    bx(x-.07, x+.07, -d-.34, -d-.22, za+1.7, zt-2.5, 'ps', .02, L=9); bx(x-.30, x+.30, -d-.35, -d-.22, zt-2.55, zt-2.40, 'ps', .03, L=9); boule(x, -d-.30, zt-1.75, .11, 'ps', nu=6, nv=4); tube([(x, -d-.30, zt-2.4), (x, -d-.30, zt-1.8)], .06, 'ps', 5, L=9)
                    for j in range(F_(7, 4)): z_ = za+2.0+j*F_(.62, 1.1); [lisr([(x, -d-.24, z_), (x+s*.24, -d-.34, z_+.26), (x+s*.40, -d-.27, z_+.56)], [.05, .075, .02], 'ps', 5, 2) for s in S2]
            for i in range(n):
                x = -l+(i+.5)*w; z = (za+zt)/2+.05; R = 1.42
                with G.at(x, -d, z, rx=pi/2): lathe(0, 0, 0, [(R, -.05), (R, .16), (R*.93, .24), (R*.86, .24), (R*.82, .14), (R*.45, .22), (R*.40, .30), (0, .34)] if not LOIN else [(R, 0), (R*.9, .22), (0, .3)], 'ps', F3(28, 16, 9), L=9)
                if not LOIN: n_ = F_(22, 12); [boule(x+R*.895*math.cos(w_), -d-.24, z+R*.895*math.sin(w_), .075, 'ps', nu=5, nv=3) for w_ in np.arange(n_)*2*pi/n_]
            n2 = round(2*(l+.4)/F3(1.12, 1.12, 2.24))
            for i in range(n2+1): palmette(-l-.35+i*(2*l+.7)/n2, -d-.42, zt+2.1, 1.05 if i % 2 == 0 else .8, 'ps')
def cheval_frise(x, y, z):
    statue('chf', ((-.75, -1.75, -.02), (.75, 1.5, 2.55)), .05, 900, lambda g: cheval_(Fig(g), 0, .3), 'ps', 100, x, y+.02, z, .78, rz=-pi/2+.1)
def _soldat(k):
    def f(g):
        f = Fig(g); J = (dict(gd=(.16, -.14, .52), pd=(.20, -.14, .07), gg=(-.12, .06, .50), pg=(-.16, .26, .10)), {}, dict(gg=(-.2, -.16, .52), pg=(-.26, -.10, .07)))[k % 3]
        if k in (0, 4): homme(f, dict(J, cd=(.26, -.12, 1.16), md=(.12, -.24, 1.30)), casque=1); f.C((.14, -.22, .9), (.26, -.10, 2.15), .03, .02); jupe(f, (0, 0, 1), .58, .22, .2, n=12, haut=0)
        elif k == 1: homme(f, dict(J, cd=(.36, -.06, 1.56), md=(.40, -.10, 1.92)), femme=1); jupe(f, (0, 0, .98), .05, .27, .22, n=16); f.M([(.40, -.1, 1.98), (.60, -.12, 2.12), (.36, -.12, 2.22)], .05, .02)
        elif k == 2: homme(f, dict(J, cg=(-.34, -.10, 1.24), mg=(-.20, -.28, 1.42)), barbe=1); cape(f, (0, .02, 1.5), .15, .36, .14); jupe(f, (0, 0, 1), .30, .25, .22, n=14)
        elif k == 3: homme(f, dict(J, cd=(.30, -.10, 1.18), md=(.10, -.28, 1.14)), casque=1); f.E((.05, -.30, 1.05), (.17, .15, .15), .02); jupe(f, (0, 0, 1), .60, .22, .2, n=12, haut=0)
        elif k == 5: homme(f, dict(J, cd=(.40, .0, 1.40), md=(.52, -.10, 1.70)), casque=1); [f.M([(.52, .02, 1.62+.09*i), (.30, .06, 1.74+.09*i), (.02, .03, 1.64+.09*i)], [.04, .055, .03], .01) for i in range(5)]; f.C((.53, -.06, .9), (.53, -.06, 2.2), .025)
        else: homme(f, dict(J, h=(.04, -.10, 1.64)), femme=1); jupe(f, (0, 0, .98), .04, .28, .24, n=16); f.E((-.12, -.22, 1.22), (.09, .09, .13), .03); f.E((-.12, -.26, 1.40), (.07, .07, .075), .01)
    return f
FRISE = [_soldat(k) for k in range(7)]
def renommee(g):   # couchée dans l'écoinçon, la trompette aux lèvres (Pradier)
    f = Fig(g, (0, 0, 0), 1.); homme(f, dict(b=(0, 0, .96), t=(.10, -.04, 1.33), h=(.20, -.12, 1.62), gd=(.20, -.14, .54), pd=(.05, .02, .18), gg=(-.02, -.05, .50), pg=(-.22, .04, .10), cd=(.38, -.14, 1.28), md=(.44, -.30, 1.52), cg=(-.24, -.04, 1.20), mg=(-.38, -.18, 1.38)), femme=1, tt=(.7, -1, .1), lon=.4); jupe(f, (0, 0, .96), .06, .24, .16, (-.08, .04), 22, .2, (-.20, .06)); aile(f, (-.04, .08, 1.36), -1, .95, .20, .03, 9); f.C((.32, -.20, 1.58), (.74, -.34, 2.14), .018, .040, .008); f.C((.74, -.34, 2.14), (.82, -.36, 2.24), .045, .10, .01); echarpe(f, [(-.36, -.16, 1.36), (-.56, -.06, 1.10), (-.50, 0, .74)], .04, 3, .06, (1, 0, 0)); f.M([(-.38, -.2, 1.42), (-.52, -.22, 1.62), (-.70, -.2, 1.70)], [.03, .05, .02], .01)
def relief(k):   # les batailles, en haut relief ; k : la composition
    def f(g):
        R = np.random.default_rng(40+k); n = 9 if k < 4 else 14; w = 4.3 if k < 4 else 7.2
        for i in range(n):   # le second rang, presque plat, et ses lances
            x = -w+2*w*(i+.5)/n; q = Fig(g, (x*.68, .10, 0), .95, R.uniform(-.7, .7)); homme(q, dict(cd=(.32, -.04, 1.2+R.uniform(0, .4)), md=(.36, -.14, 1.2+R.uniform(0, .75))), casque=int(R.integers(0, 2)), barbe=1); i % 2 or g.cone((x*.68+.2, .12, .8), (x*.68+R.uniform(-.2, .6), .12, 2.55), .020, .014, .008)
        for i in range(n//3):   # les cavaliers
            x = (-w+2*w*(i+.5)/(n//3))*.62; q = Fig(g, (x, -.12, 0), .80, (1 if (i+k) % 2 else -1)*1.45); cheval_(q, .28, .3); q = Fig(g, (x, -.12, .62), .85, (1 if (i+k) % 2 else -1)*1.1); homme(q, dict(gd=(.36, -.24, .64), pd=(.40, -.10, .22), gg=(-.36, -.24, .64), pg=(-.40, -.10, .22), cd=(.44, -.10, 1.50), md=(.62, -.24, 1.76)), casque=1); lame(q, (.62, -.26, 1.80), (.92, -.40, 2.12), .026); cape(q, (0, .02, 1.5), .7, .4, .2, .3)
        for i in range(n//2):   # ceux qui tombent et ceux qui montent à l'assaut
            x = (-w+2*w*(i+.5)/(n//2))*.70; b = i % 2; q = Fig(g, (x, -.40, 0), .92, R.uniform(-.5, .5), 1 if i % 4 < 2 else -1)
            if b: homme(q, dict(b=(0, 0, .22), t=(.34, -.02, .34), h=(.62, -.08, .48), gd=(-.30, -.12, .46), pd=(-.52, -.10, .08), gg=(-.40, -.06, .16), pg=(-.80, -.06, .07), cd=(.46, -.22, .12), md=(.70, -.32, .07), cg=(.20, -.20, .60), mg=(.06, -.30, .80)), casque=0)
            else: homme(q, dict(t=(.10, -.10, 1.28), h=(.18, -.20, 1.58), gd=(.30, -.28, .60), pd=(.36, -.20, .07), gg=(-.22, .02, .46), pg=(-.44, .10, .08), cd=(.36, -.26, 1.18), md=(.54, -.42, 1.24), cg=(-.10, -.26, 1.10), mg=(.10, -.42, 1.02)), casque=1); q.C((.0, -.44, .98), (1.0, -.52, 1.40), .024, .014); jupe(q, (0, 0, .98), .62, .22, .2, n=12, haut=0)
    return f
def sculptures():
    G.objet(N('groupes'))
    for k, (nom, x, rz) in enumerate((('depart', XP, 0), ('triomphe', -XP, 0), ('resistance', XP, pi), ('paix', -XP, pi))):
        with G.at(0, 0, 0, rz=rz):
            sx = x; y = -B
            bx(sx-4.5, sx+4.5, y-2.75, y+.1, 0, .55, 'pt', .04); 
            with G.at(sx, y-.0, 0): tour(RECT(4.15, 1.3, 0, -1.3), [(.35, .55), (.35, .95), (.18, 1.15), (.05, 1.35), (0, 1.4), (0, 3.55), (.06, 3.62), (.10, 3.8), (.30, 3.98), (.34, 4.18), (.22, 4.3), (0, 4.34)] if not LOIN else [(.35, .55), (.05, 1.35), (0, 3.55), (.34, 4.1), (0, 4.34)], 'pt'); G.add([(a, b, 4.34) for a, b in RECT(4.16, 1.31, 0, -1.3)], [np.arange(4)[None]], 'pt', L=2); LOIN or profil([(-3.6, 1.75), (3.6, 1.75), (3.6, 3.25), (-3.6, 3.25)], [(0, 2.6), (0, 2.66), (.10, 2.66), (.16, 2.60)], 'pt', L=9)
            statue(nom, BOITE, .0195, 23000, GROUPES[nom], 'ps', 1500, sx, y-.62, 4.34, 2.62)
            for i in range(14):   # le fond de rochers et de drapeaux, qui porte le groupe
                a = R_.uniform(-1, 1); boule(sx+a*3.2, y-.1, 4.5+abs(R_.normal(0, 1.2)), R_.uniform(.5, .95), 'ps', (1.1, .55, 1), F3(8, 6, 5), F3(6, 4, 3))
    for k, (x, rz) in enumerate(((XP, 0), (-XP, 0), (XP, pi), (-XP, pi))):
        with G.at(0, 0, 0, rz=rz): nappe([[(x+a, -B-.02, z) for a in (-5.3, 5.3)] for z in (ZI+1.4, ZE-1.9)], 'pf', vers=(0, -1, 0)); statue(f'rel{k}', ((-3.1, -.95, -.02), (3.1, .30, 2.62)), .029, 10000, relief(k), 'ps', 260, x, -B-.02, ZI+1.42, 1.86, ec=.62)
    for k, rz in ((4, pi/2), (5, -pi/2)):
        with G.at(0, 0, 0, rz=rz): nappe([[(a, -A-.02, z) for a in (-8.2, 8.2)] for z in (ZI+1.4, ZE-1.9)], 'pf', vers=(0, -1, 0)); statue(f'rel{k}', ((-5.0, -.95, -.02), (5.0, .30, 2.62)), .034, 14000, relief(k), 'ps', 240, 0, -A-.02, ZI+1.42, 1.86, ec=.62)
    for _, rz in FACES:
        for s in S2:
            with G.at(0, 0, 0, rz=rz):
                with G.at(s*8.85, -B-.30, ZI+4.15, ry=-s*.60): statue('renom', ((-1.35, -.55, -.02), (1.1, .35, 2.45)), .0175, 6500, renommee, 'ps', 1300, 0, 0, 0, 1.98, mir=-s, ec=.60)
def sol_():   # la tombe du Soldat inconnu ; la borne et sa chaîne ; le candélabre
    G.objet(N('tombe')); bx(-.95, .95, -1.9, .45, 0, .14, 'gr', .02); bx(-1.25, 1.25, -2.2, .75, 0, .05, 'po', .02); lathe(0, 1.55, 0, [(.95, 0), (.95, .05), (.90, .09), (.55, .13), (.50, .11), (.22, .12), (.20, .20), (.16, .20), (.15, .10)], 'bz', F3(36, 20, 12), L=9)
    if not LOIN: [bx_r(a) for a in np.arange(16)*pi/8]
    G.objet(N('m_borne')); lathe(0, 0, 0, [(.34, 0), (.34, .12), (.27, .18), (.25, .62), (.29, .66), (.29, .72), (.22, .80), (.10, .88), (0, .90)], 'gr', F3(18, 10, 7), L=9)
    G.objet(N('m_chaine')); P_ = [(-1.5+3*t, 0, .62-.30*(1-(2*t-1)**2)) for t in np.linspace(0, 1, F3(31, 16, 7))]; LOIN and tube(P_, .025, 'fte', 3, L=9); LOIN or [link(P_[i], P_[i+1], i) for i in range(len(P_)-1)]
def link(a, b, i):
    a, b = np.array(a), np.array(b); c = (a+b)/2; d = (b-a); l = np.linalg.norm(d)*.68; d /= np.linalg.norm(d); n = np.array([0, 1., 0]) if i % 2 else np.cross(d, [0, 1., 0]); tube([c+d*l*math.cos(t)+n*.035*math.sin(t) for t in np.linspace(0, 2*pi, 9)], .013, 'fte', 4, L=9)
def bx_r(a):
    with G.at(0, 1.55, .12, rz=a): lisr([(.24, 0, .0), (.55, 0, .03), (.84, 0, .0)], [.045, .032, .006], 'bz2', 5, 2)
def tout(loin):
    global LOIN, R_, LM
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; corps(); haut(); sculptures(); sol_()
tout(False); tout(True)
if __name__ == '__main__': finition('arc', sols=dict(haut=None), r_l=.25)

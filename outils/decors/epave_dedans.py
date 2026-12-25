# (suite d'epave.py) L'intérieur : les mesures sont celles des salles de nautilus.js
def salle(x0, x1, y0, y1, z0, z1, sol=(), haut=(), zm=(), zp=(), xm=(), xp=(), ms='pec', mso='pnt', mh='ros', e=.22):
    def plaque(yA, yB, tr, m):
        x = x0-e
        for a, b, za, zb in sorted(tr): a > x and B(m, x, a, yA, yB, z0-e, z1+e); za > z0-e+.01 and B(m, a, b, yA, yB, z0-e, za); zb < z1+e-.01 and B(m, a, b, yA, yB, zb, z1+e); x = b
        x < x1+e and B(m, x, x1+e, yA, yB, z0-e, z1+e)
    plaque(y0-e, y0, sol, mso); plaque(y1, y1+e, haut, mh); murL(ms, x0, x1, z0-e, z0, y0, y1, sorted(zm)); murL(ms, x0, x1, z1, z1+e, y0, y1, sorted(zp)); murT(ms, x0-e, x0, z0, z1, y0, y1, sorted(xm)); murT(ms, x1, x1+e, z0, z1, y0, y1, sorted(xp))
def dune(x, y, z, rx, ry, rz):   # la vase entrée par les brèches : un tas mou, ridé
    nu, nv = N_(22, 12), N_(8, 5); s = rnd(0, 20); NA([[(x+rx*r*cos(a)*(1+.18*sin(a*3+s)), y-.03+ry*(1-r*r)**1.4*(1+.35*(b1(x+r*cos(a)*2.4, s, z+r*sin(a)*2.4)-.5)), z+rz*r*sin(a)*(1+.16*sin(a*2+s))) for a in np.linspace(0, TAU, nu+1)] for r in np.linspace(1, .001, nv)], 'vas', L=9)
def cale():
    salle(12, 36.2, 5.2, 13.7, -5, 5, haut=[(19.66, 22.84, -1.84, 1.84)], zp=[(30, 36.2, 5.2, 7.8)], ms='rou')
    for s in S2: B('rou', 19.66, 22.84, 13.7, yPont(22)-.02, s*1.84, s*2.04)
    B('rou', 19.46, 19.66, 13.7, yPont(20)-.02, -2.04, 2.04); B('rou', 22.84, 23.04, 13.7, yPont(23)-.02, -2.04, 2.04)
    for x in np.arange(13, 36, 1.2):   # les membrures en cornière, leurs goussets ; les barrots du plafond
        for s in S2:
            if s > 0 and x > 29.6: y0 = 7.9
            else: y0 = 5.2
            B('fer', x-.02, x+.02, y0, 13.7, s*4.68, s*5, .008, 1.2); B('fer', x-.02, x+.12, y0, 13.7, s*4.68, s*4.72, .008, 1.2); NA([[(x, 13.7, s*4.98), (x, 12.6, s*4.98)], [(x, 13.7, s*3.7), (x, 13.4, s*4.1)]], 'fer', double=True)
        if not 19.3 < x < 23.1: poutre((x, 13.56, -5), (x, 13.56, 5), .26)
        else: [poutre((x, 13.56, s*2.05), (x, 13.56, s*5), .26) for s in S2]
    for s in S2:
        for y in (8.4, 11): B('fer', 12, 36.2, y, y+.16, s*4.6, s*4.68, .01, 1.5)
        for y in np.arange(5.6, 8.2, .36):   # les lattes de vaigrage, à moitié parties
            x = 12.2
            while x < (29.5 if s > 0 else 35.8):
                l = rnd(1.6, 3.6)
                if rg.random() < .62:
                    with AT(x+l/2, y, s*4.62, rz=rnd(-.03, .03) if rg.random() < .8 else rnd(-.3, .3)): B('bos', -l/2, l/2-.05, -.09, .09, -.025, .025, .008, 1.2)
                x += l
    for x in (16, 25.5, 31):
        for z in (-2.6, 2.6):
            TO(x, 5.2, z, [(.34, 0), (.34, .05), (.2, .12), (.165, .2), (.16, 8.2), (.22, 8.3), (.34, 8.42), (.34, 8.5)], 'fer', 16); [B('fer', x-.32, x+.32, 13.1, 13.4, z-.02, z+.02, .01)]; [TO(x, y, z, [(.17, 0), (.19, .02), (.19, .1), (.17, .12)], 'fer', 16) for y in (6.4, 9.4, 12)]
        poutre((x, 13.4, -4.9), (x, 13.4, -2.6), .4); poutre((x, 13.4, 2.6), (x, 13.4, 4.9), .4)
    for k in range(17): B('fer', 12.02, 12.14, 5.6+k*.46, 5.63+k*.46, -1.2, -.7, .008)   # l'échelle de fond de cale
    for z in (-1.22, -.68): TU([(12.2, 5.2, z), (12.2, 9, z), (12.2, 13.6, z)], .025, 'fer', 6)
    LI([(21, 14.6, .6), (21.2, 11, .8), (20.6, 8, .2), (21.4, 5.5, .9), (22.3, 5.3, 1.4), (22, 5.3, .2)], .03, 'fen', 6, 8); LI([(20.2, 14.6, -1), (20.3, 12, -1.1), (20.1, 10.2, -.9)], .02, 'fen')
    for i in range(9): dune(rnd(13, 35), 5.2, rnd(-4, 4), rnd(1.5, 3.4), rnd(.2, .6), rnd(1.2, 2.6))
    dune(21.2, 5.2, 0, 3.6, .9, 3)
def couloir():
    salle(30, 140.2, 5.2, 7.8, 4.5, 7, zm=[(29.9, 36.3, 5.2, 7.8)], xp=[(4.5, 7, 5.2, 7.8)], haut=[(108, 111, 4.5, 7)], ms='pei')
    salle(108, 111, 7.8, 8.2, 4.5, 7, sol=[(108, 111, 4.5, 7)], haut=[(108, 111, 4.5, 7)], ms='rou', e=.2)
    for x in np.arange(37.4, 139.6, 2.6):
        107.6 < x < 111.4 or poutre((x, 7.68, 4.5), (x, 7.68, 7), .2)
        for z, s in ((4.5, 1), (7, -1)):
            B('fer', x-.05, x+.05, 5.2, 7.8, z, z+s*.07, .01, 1.3); NA([[(x, 7.6, z+s*.02), (x, 7.2, z+s*.02)], [(x, 7.6, z+s*.36), (x, 7.55, z+s*.3)]], 'fer', double=True)
            t = rg.random(); a = x+.55; b = a+.95   # les portes : fermée, entrouverte, arrachée
            B('noi', a, b, 5.2, 7.2, z, z+s*.008, .001, 9); cadreL(a, b, 5.26, 7.2, z, s, 'boi', .08)
            if t < .5: with_porte(a, z+s*.03, 0, s)
            elif t < .74: with_porte(a, z+s*.04, rnd(.15, .5), s)
            if rg.random() < .7:   # le lambris de soubassement, sa moulure
                c = b+.14; d = x+2.5; d > c+.2 and (B('pec', c, d, 5.25, 6.2, z, z+s*.03, .01, 1.), B('boi', c, d, 6.2, 6.27, z, z+s*.055, .01, 1.))
    for z, y, r in ((6.78, 7.5, .09), (6.52, 7.56, .06), (4.72, 7.52, .05), (4.86, 7.56, .035)):   # les tuyaux, leurs brides, leurs colliers
        P = [(x, y+.05*(b1(x*.2, y, z)-.5)-(.0 if rg.random() < .93 else .12), z) for x in np.arange(36.4, 139.8, 2.2)]; TU(P, r, 'fen' if r < .07 else 'fer', 8, 2.4); [cyl((x-.05, y, z), (x+.05, y, z), r*1.55, 'fer', 10) for x in np.arange(39, 139, 6.6)]; [B('fer', x-.02, x+.02, y, 7.8, z-r*1.2, z+r*1.2, .005) for x in np.arange(38.4, 139, 5.2)]
    for i in range(7): x = rnd(40, 134); l = rnd(1.5, 4); LI([(x, 7.7, 5.2), (x+l*.3, 7.2, 5.3+rnd(-.2, .4)), (x+l*.7, rnd(6.7, 7.1), 5.6), (x+l, 7.7, 5.5+rnd(-.3, .5))], .014, 'fen', 5)
    for k in range(9): B('fer', 108.2+k*.29, 108.5+k*.29, 5.2+k*.33, 5.25+k*.33, 4.72, 6.78, .01)
    for z in (4.7, 6.8): NA([[(108.1, 5.2, z), (110.9, 8.2, z)], [(108.35, 5.0, z), (111.1, 8., z)]], 'fer', double=True); TU([(108.2, 6.1, z), (109.5, 7.5, z), (110.8, 8.9, z)], .03, 'bro', 6)
    for i in range(12):
        with AT(rnd(40, 136), 5.24, rnd(4.9, 6.6), ry=rnd(0, 6), rz=rnd(-.1, .15)): tole(rnd(.4, 1), rnd(.6, 1.3), .02, .4, 'pei' if i % 2 else 'rou')
    for i in range(26): dune(rnd(37, 139), 5.2, rnd(4.9, 6.6), rnd(.8, 2.4), rnd(.07, .24), rnd(.5, 1.1))
def with_porte(a, z, ang, s):
    with AT(a, 5.24, z, ry=-s*ang if s > 0 else ang): porte(.95, 1.94)
def porte(w, h):   # une porte de cabine à panneaux, ses lames d'aération, sa poignée de bronze
    B('boi', 0, w, 0, h, -.02, .02, .006, 1.)
    for s in S2:
        for y0, y1 in ((.12, .74), (1.12, 1.80)): B('bos', .13, w-.13, y0, y1, s*.012, s*.024, .008, 1.); [B('boi', x0, x1, q0, q1, s*.02, s*.034, .006, 1.) for x0, x1, q0, q1 in ((.10, .14, y0-.03, y1+.03), (w-.14, w-.10, y0-.03, y1+.03), (.1, w-.1, y0-.04, y0), (.1, w-.1, y1, y1+.04))]
        for k in range(5): y = .84+k*.045; NA([[(.18, y, s*.021), (w-.18, y, s*.021)], [(.18, y+.03, s*.045), (w-.18, y+.03, s*.045)]], 'boi', double=True)
        cyl((w-.08, 1., s*.02), (w-.08, 1., s*.075), .012, 'bro', 6); boule(w-.08, -s*.09, 1., .028, 'bro', nu=10, nv=6); B('bro', w-.11, w-.05, .9, 1.1, s*.02, s*.026, .004)
def salon():   # le salon au pont D : les colonnes sont des pièces ; ici le sol, le plafond à caissons, les lambris, les pilastres, la vase
    salle(82, 112, 8.2, 10.8, -11, 11, haut=[(87, 92, -3.2, 3.2)], sol=[(108, 111, 4.5, 7)], ms='bos', mh='ros')
    for x in np.arange(83, 112, 1.5):   # le plafond : les barrots nus, et des plaques de staff restées en place
        if 86.7 < x < 92.3: [poutre((x, 10.7, s*3.4), (x, 10.7, s*11), .16) for s in S2]
        else: poutre((x, 10.7, -11), (x, 10.7, 11), .16)
    for x in np.arange(83, 111, 3):
        for z in np.arange(-10.5, 10, 3):
            if (86 < x+1.5 < 93 and abs(z+1.5) < 4.6) or rg.random() < .42: continue
            B('pei', x+.05, x+2.95, 10.60, 10.64, z+.05, z+2.95, .01, 1.); a, b, c, d = x+.3, x+2.7, z+.3, z+2.7
            for q in (0, .22):
                for p in (((a+q, c+q), (b-q, c+q)), ((b-q, c+q), (b-q, d-q)), ((b-q, d-q), (a+q, d-q)), ((a+q, d-q), (a+q, c+q))): cyl((p[0][0], 10.59, p[0][1]), (p[1][0], 10.59, p[1][1]), .035-.08*q, 'pei', 6)
            anneau((x+1.5, 10.59, z+1.5), (1, 0, 0), (0, 0, 1), .42, .03, 'pei', 18); [volute((x+1.5+.62*cx, 10.585, z+1.5+.62*cz), (cx, 0, 0), (0, 0, cz), .22, 1.2, .018, 'pei', 1, 16) for cx in S2 for cz in S2]
    for z0, s in ((-11, 1), (11, -1)):
        for x in np.arange(82.1, 112, 3): B('boi', x-.02, x+.40, 8.2, 10.8, z0, z0+s*.16, .02, 1.); [B('bos', x+.06+q*.1, x+.10+q*.1, 8.6, 10.2, z0+s*.15, z0+s*.175, .008) for q in range(3)]; B('boi', x-.08, x+.46, 10.3, 10.45, z0, z0+s*.24, .02); B('boi', x-.08, x+.46, 8.2, 8.5, z0, z0+s*.22, .02); volute((x+.19, 10.24, z0+s*.18), (1, 0, 0), (0, 1, 0), .11, 1.6, .014, 'dor', 1, 16)
        B('boi', 82, 112, 10.62, 10.78, z0, z0+s*.14, .03, 1.2)
        for x in np.arange(82.7, 111, 3): B('boi', x, x+2.2, 8.2, 8.34, z0, z0+s*.1, .02); B('boi', x+.1, x+2.1, 8.36, 8.40, z0, z0+s*.12, .01)
    for x0, s in ((82, 1), (112, -1)):   # les lambris des extrémités : grands panneaux à cadre sculpté
        for z in np.arange(-10.6, 10.5, 2.35):
            if rg.random() < .2: continue
            a, b = z+.2, z+2.1; [B('boi', x0, x0+s*.06, p, q, r, t, .015, 1.) for p, q, r, t in ((8.5, 8.62, a, b), (10.3, 10.42, a, b), (8.5, 10.42, a, a+.1), (8.5, 10.42, b-.1, b))]; anneau((x0+s*.05, 9.5, z+1.15), (0, 0, .7), (0, 1, 0), .62, .03, 'dor', 24); [volute((x0+s*.05, 10.16, z+1.15+q*.18), (0, 0, q), (0, 1, 0), .15, 1.4, .016, 'dor', 1, 16) for q in S2]
        B('boi', x0, x0+s*.12, 10.62, 10.78, -11, 11, .03, 1.2)
    for i in range(13):
        x, z = rnd(84, 111), rnd(-9.6, 9.6)
        if 91.5 < x < 95 and abs(z) < 3: continue
        dune(x, 8.2, z, rnd(1.2, 3.4), rnd(.12, .42), rnd(1, 2.8))
    for i in range(16):   # les plaques du plafond tombées
        with AT(rnd(83, 111), 8.26, rnd(-10, 10), ry=rnd(0, 6), rz=rnd(-.05, .25), rx=rnd(-.1, .1)): tole(rnd(.5, 1.5), rnd(.6, 1.6), .03, .15, 'pei' if i % 3 else 'boi', .4)
def rampe(a, b, m='fer', plein=.12):   # la rampe de fer forgé, de a à b (elle suit la pente) : volutes, feuilles d'acanthe, médaillons de bronze doré
    a, b = A_(*a), A_(*b); d = b-a; L = math.hypot(d[0], d[2]); u = d/L; n = max(1, round(L/.86)); up = A_(0, 1, 0); g = lambda s, y: a+u*s+up*y; B2 = lambda s0, y0, s1, y1, r, mm: TU([tuple(g(s0, y0)), tuple(g((s0+s1)/2, (y0+y1)/2)), tuple(g(s1, y1))], r, mm, 6)
    for y, r, mm in ((.93, .045, 'boi'), (.88, .018, 'dor'), (.80, .014, m), (.12, .016, m), (.05, .02, m)): TU([tuple(g(s, y)) for s in np.linspace(0, L, max(2, int(L/.9)+1))], r, mm, 8)
    for k in range(n+1): s = L*k/n; B2(s, 0, s, .9, .017, m)
    for k in range(n):
        if rg.random() < plein: continue
        c = L*(k+.5)/n; w = L/n
        for sx in S2:
            volute(tuple(g(c+sx*w*.24, .30)), tuple(u*sx), up, .14, 1.5, .013, m, 1); volute(tuple(g(c+sx*w*.24, .62)), tuple(u*sx), -up, .14, 1.5, .013, m, 1); B2(c+sx*w*.40, .14, c+sx*w*.40, .78, .009, m)
            LI([tuple(g(c+sx*.02, .2)), tuple(g(c+sx*.10, .33)), tuple(g(c+sx*.07, .46))], [.004, .02, .003], 'dor', 5)
        q = np.cross(u, up); q /= np.linalg.norm(q); anneau(tuple(g(c, .46)), tuple(u), tuple(up), .10, .014, 'dor', 16, 5); [boule(*gj([tuple(g(c, .46)+q*.01*z)])[0], .052, 'dor', nu=8, nv=5) for z in (1,)]; [LI([tuple(g(c, .46)), tuple(g(c+.05*cos(t), .46+.05*sin(t))), tuple(g(c+.085*cos(t), .46+.085*sin(t)))], [.004, .014, .003], 'dor', 4, 3) for t in np.arange(6)/6*TAU]
def puits():   # le puits du grand escalier, du pont D à la verrière
    for z in (-3.2, 3.2): B('bos', 87, 92, 11, 14, z, z+.2*np.sign(z)); B('bos', 87, 92, 14, 17, z, z+.05*np.sign(z))
    for x in (87, 92): B('bos', x-.2 if x == 87 else x, x if x == 87 else x+.2, 11, 17, -3.4, 3.4)
    for y in (11.0, 14.0, 17.0, 20.0):   # les corniches et les frises des paliers
        for s in S2: B('boi', 87, 92, y-.34, y-.05, s*3.2, s*3.08, .02, 1.); B('boi', 87, 92, y-.12, y-.04, s*3.2, s*2.98, .02, 1.); [B('boi', x, x+.09, y-.2, y-.13, s*3.1, s*3.02, .01) for x in np.arange(87.05, 91.9, .2)]
        for x, s in ((87, 1), (92, -1)): B('boi', x, x+s*.12, y-.34, y-.05, -3.2, 3.2, .02, 1.); B('boi', x, x+s*.22, y-.12, y-.04, -3.2, 3.2, .02, 1.)
    for s in S2:   # les panneaux de chêne : cadres, chutes de feuilles
        for y0 in (11.3, 14.3):
            for x in np.arange(87.25, 91.6, 1.2):
                if rg.random() < .25: continue
                [B('boi', p, q, r, t, s*3.2, s*3.13, .012) for p, q, r, t in ((x, x+1, y0, y0+.09), (x, x+1, y0+2.1, y0+2.19), (x, x+.09, y0, y0+2.19), (x+.91, x+1, y0, y0+2.19))]; volute((x+.5, y0+1.7, s*3.12), (1, 0, 0), (0, 1, 0), .16, 1.5, .018, 'boi', 1, 16); volute((x+.5, y0+1.7, s*3.12), (-1, 0, 0), (0, 1, 0), .16, 1.5, .018, 'boi', 1, 16); LI([(x+.5, y0+1.6, s*3.12), (x+.52, y0+1.2, s*3.1), (x+.48, y0+.8, s*3.12)], [.05, .035, .01], 'boi', 6)
    with AT(87.03, 12.45, 0, ry=pi/2):   # le grand panneau de l'horloge, au palier : la couronne, les deux figures ne sont plus que des silhouettes de bois
        B('boi', -1.05, 1.05, -.95, 1.35, -.02, .05, .03); B('bos', -.86, .86, -.78, 1.1, .04, .06, .01); anneau((0, .28, .08), (1, 0, 0), (0, 1, 0), .36, .05, 'boi', 26, 8); anneau((0, .28, .1), (1, 0, 0), (0, 1, 0), .27, .018, 'dor', 24); disque((0, .28, .065), (1, 0, 0), (0, 1, 0), .27, 'noi')
        for s in S2: LI([(s*.72, -.62, .09), (s*.66, -.2, .12), (s*.60, .15, .13), (s*.55, .42, .11)], [.13, .12, .10, .05], 'boi', 9); boule(s*.53, -.12, .56, .075, 'boi', nu=10, nv=7); LI([(s*.6, .34, .12), (s*.46, .5, .13), (s*.36, .56, .1)], [.04, .03, .02], 'boi', 6); volute((s*.4, -.55, .08), (s, 0, 0), (0, 1, 0), .24, 1.6, .025, 'boi', 1, 18); volute((s*.35, 1.05, .08), (s, 0, 0), (0, -1, 0), .22, 1.5, .022, 'boi', 1, 18)
    def vol(xa, ya, xb, yb, z0, z1, plein, dech):
        n = round((yb-ya)/.175); dx = (xb-xa)/n; dy = (yb-ya)/n
        for k in range(n):
            x0 = xa+dx*k; y1 = ya+dy*(k+1); B('bos', x0, x0+dx, ya if plein else y1-.32, y1-.03, z0, z1, .008, 1.4); nz = N_(9, 5)
            NA([[(x0+dx*(-.12 if q in (1, 2) else 1.) if True else 0, y1-(.03 if q in (0, 1) else -.012*b1(k, z*3, 1)), z) for z in np.linspace(z0-.02, z1+.02, nz)] for q in (0, 1, 2, 3)], 'pnt' if b1(k*.9, ya, z0) > dech else 'rou')
        rampe((xa, ya+.06, z0+.06), (xb, yb+.06, z0+.06)); rampe((xa, ya+.06, z1-.06), (xb, yb+.06, z1-.06))
    vol(92.7, 8.2, 88.45, 11.02, -1.6, 1.6, True, .4); B('pnt', 87.05, 88.45, 10.7, 11.02, -3.15, 3.15); vol(88.45, 11.02, 91.15, 14., 1.7, 3.15, False, .45); B('pnt', 91.15, 91.95, 13.68, 14, -3.15, 3.15); vol(91.15, 14., 88.45, 17., -3.15, -1.7, False, .5); B('pnt', 87.05, 88.45, 16.68, 17, -3.15, 3.15)
    for s in S2: rampe((87.2, 17.02, s*3.12), (91.9, 17.02, s*3.12), plein=.3); rampe((87.2, 11.05, s*3.12), (88.4, 11.05, s*3.12)) if s < 0 else None
    rampe((91.92, 17.02, -3.1), (91.92, 17.02, 3.1), plein=.3)
    for z in (-1.62, 1.62):   # les pilastres du bas, sculptés, leur pomme de pin
        B('boi', 92.46, 92.76, 8.2, 9.36, z-.15, z+.15, .02); [B('dor', 92.44, 92.78, y, y+.03, z-.17, z+.17, .01) for y in (8.3, 9.2)]; TO(92.61, 9.36, z, [(.2, 0), (.2, .05), (.09, .1), (.07, .16), (.13, .24), (.15, .34), (.12, .46), (.05, .56), (0, .6)], 'dor', 16); [volute((92.78, 8.95, z+q*.06), (0, 0, q), (0, 1, 0), .07, 1.4, .01, 'dor', 1, 14) for q in S2]
    TO(92.75, 8.2, 0, [(.26, 0), (.26, .06), (.18, .12), (.14, .3), (.17, .5), (.12, .8), (.16, .95), (.22, 1.0), (.22, 1.06), (0, 1.07)], 'bro', 18) if False else None
    # la verrière : ses arcs de fer, presque nus, quelques vitres
    R = 3.2
    for x in np.linspace(87.3, 91.7, 7):
        a1 = rnd(.35, .95)*pi if 87.5 < x < 91.5 else pi
        if rg.random() < .8: anneau((x, 20.6, 0), (0, 0, 1), (0, 1, 0), R, .045, 'fer', 24, 6, rnd(0, .1), a1)
        else: anneau((x, 20.6, 0), (0, 0, -1), (0, 1, 0), R, .045, 'fer', 24, 6, 0, .4*pi)
    for t in (.12, .26, .74, .88): TU([(x, 20.6+R*sin(t*pi), R*cos(t*pi)) for x in (87.2, 88.6, 90.2)], .03, 'fer', 6)
    for k in range(9): t = rg.choice([.05, .19, .81, .94]); x = 87.4+.72*int(rg.integers(4)); NA([[(x+i*.66, 20.6+(R-.02)*sin((t+j*.1)*pi), (R-.02)*cos((t+j*.1)*pi)) for i in (0, 1)] for j in (0, .5, 1)], 'v4', double=True)
    dune(90.2, 8.2, -2.4, 1.3, .3, .7); dune(89.5, 8.2, 2.5, 1.6, .35, .6)
DEDANS = [('cale', cale), ('couloir', couloir), ('salon', salon), ('puits', puits)]
LUM = dict(cale=[(12, 36, 5.2, 13.7, -5, 5)], couloir=[(36, 140, 5.2, 7.8, 4.5, 7), (108, 111, 7.4, 9.5, 4.5, 7)], salon=[(82, 112, 8.2, 10.8, -11, -3.4), (82, 112, 8.2, 10.8, 3.4, 11), (93, 112, 8.2, 10.8, -3, 3)], puits=[(87, 92, 8.5, 11, -3, 3), (87, 92, 11.3, 14, -3, 3), (87, 92, 14.3, 17, -3, 3), (87, 92, 17.3, 20, -3, 3), (87, 92, 20.5, 23, -3, 3)])

# (10.567) Le carrefour Poissonnière / La Fayette, d'après photos : au 84-92, l'immeuble arrondi (Le Rallye du Nord, la grande porte cochère verte, la chemiserie) ; en face, l'immeuble aux arcades de pierre dorée (la banque, la boulangerie)
#   python carrefour.py <dossier> [échantillons] [leger|compte|apercu]     Repère : on sculpte à plat (x le long de la façade, -y devant), puis p_ral est cintré le long de sa vraie courbe
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/lamartine_f.py').read().split("\ndef rdc():")[0])
for n, c, k in (('rp', '#e6d3a8', dict(tex='taille', ech=3.2)), ('rp2', '#efdfb8', dict(tex='taille', ech=2.4)), ('rps', '#f3e5c2', {}), ('rjo', '#bda67c', {}), ('rso', '#a79a82', dict(tex='taille', ech=2.2)), ('rfo', '#1e2022', dict(refl=.2, rough=.5)), ('rno', '#17181a', dict(refl=.35, rough=.3)), ('rn2', '#26282b', dict(refl=.3, rough=.35)), ('rvt', '#1d3a30', dict(refl=.22, rough=.4)), ('rv2', '#28493d', dict(refl=.22, rough=.4)), ('ror', '#d8ad55', dict(refl=.4, rough=.35)), ('rba', '#5e4a24', {}), ('rb2', '#79602b', {}), ('rb3', '#3f331f', {}), ('rbl', '#efe9dc', {}), ('rvi', '#55656f', dict(refl=.5, rough=.12)), ('rem', '#1c3c86', {}),
    ('ago', '#cdb283', dict(tex='taille', ech=2.8)), ('ag2', '#dcc496', dict(tex='taille', ech=2.4)), ('ajo', '#9d8658', {}), ('apt', '#f1ebdd', dict(tex='taille', ech=3.6)), ('apm', '#e6dfcd', {}), ('agr', '#9aa0a2', {}), ('ag3', '#7f8588', {}), ('ade', '#6a7075', dict(refl=.15, rough=.5)), ('abl', '#24479a', {}), ('ab2', '#1a3576', {}), ('azn', '#8b949c', {}), ('aar', '#565e68', {}),
    ('imu', '#f1e2c0', {}), ('ibo', '#7c4a28', {}), ('ib2', '#5a331b', {}), ('icu', '#c98a45', {}), ('imi', '#dfe6e4', {}), ('iro', '#a52a28', {}), ('ibl', '#f7f4ea', {}), ('ive', '#3f7a4c', {}), ('icr', '#c1c7ca', {}), ('ipa', '#cf8f45', {}), ('ip2', '#e0ab5e', {}), ('ibb', '#3a5f9c', {}), ('ich', '#d4a37f', {}), ('isl', '#cdbb9c', {}), ('ino', '#22242a', {}), ('imt', '#a85c3c', {}), ('cha', '#f6dda4', {})): mat(n, c, **k)
SCR = '../freefont/FreeSerifBoldItalic.ttf' if os.path.exists('/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf') else SER
def trou(cx, w, zb, zt, fl, m, y=0, p=.30, n=(13, 9, 5)):   # ce qu'il faut pour cintrer le haut d'une baie rectangulaire : les deux écoinçons, le dessous de l'arc
    T = np.linspace(-1, 1, F3(*n)); f = lambda t: (cx+w/2*t, zt-fl*(t*t)); 
    for a, b in zip(T, T[1:]): (x0, z0), (x1, z1) = f(a), f(b); G.add([(x0, y, z0), (x1, y, z1), (x1, y, zt+.001), (x0, y, zt+.001)], [np.array([[0, 1, 2, 3]])], m, L=9); G.add([(x0, y+p, z0), (x1, y+p, z1), (x1, y, z1), (x0, y, z0)], [np.array([[0, 1, 2, 3]])], m, L=9)
def anneau(cx, R, hs, e0, e1, s, m, y=0, n=(25, 15, 9), joints=0):   # un bandeau en demi-cercle, saillant de s ; joints : les claveaux
    T = np.linspace(0, pi, F3(*n)); q = lambda t, r: (cx-r*math.cos(t), hs+r*math.sin(t))
    for a, b in zip(T, T[1:]):
        (x0, z0), (x1, z1), (x2, z2), (x3, z3) = q(a, R+e0), q(b, R+e0), q(b, R+e1), q(a, R+e1)
        nappe([[(x0, y-s, z0), (x1, y-s, z1)], [(x3, y-s, z3), (x2, y-s, z2)]], m, vers=(0, -1, 0), L=9); nappe([[(x3, y, z3), (x2, y, z2)], [(x3, y-s, z3), (x2, y-s, z2)]], m, vers=(x2-cx, 0, z2-hs+.01), L=9); nappe([[(x0, y-s, z0), (x1, y-s, z1)], [(x0, y, z0), (x1, y, z1)]], m, vers=(cx-x1, 0, hs-z1-.01), L=9)
    if joints and not LOIN:
        for t in np.linspace(0, pi, joints+1): (x0, z0), (x1, z1) = q(t, R+e0), q(t, R+e1); u = (.010*math.sin(t), .010*math.cos(t)); nappe([[(x0-u[0], y-s-.004, z0-u[1]), (x0+u[0], y-s-.004, z0+u[1])], [(x1-u[0], y-s-.004, z1-u[1]), (x1+u[0], y-s-.004, z1+u[1])]], 'ajo' if m[0] == 'a' else 'rjo', vers=(0, -1, 0), L=9)
def disque_(cx, R, hs, y, m, n=(25, 15, 9)): T = np.linspace(0, pi, F3(*n)); G.add([(cx+R*math.cos(t), y, hs+R*math.sin(t)) for t in T], [np.arange(len(T))[None]], m, L=9)
def garde(a, b, y, z, h=.92, pas=.34, simple=0):   # la fonte des balcons : la main courante, les cercles, les volutes, les barreaux
    [bt(a, b, y-e, y+e, z+q, z+q+k, 'rfo') for e, q, k in ((.022, h-.035, .035), (.012, .05, .022), (.010, h-.20, .016), (.010, .20, .016))]; n = max(2, round((b-a)/pas)); p = (b-a)/n
    if (simple or MOB) and not LOIN: [tube([(a+p*(i+k/3), y, z+.05), (a+p*(i+k/3), y, z+h-.03)], .008, 'rfo', 3, L=9) for i in range(n) for k in range(3)]; [tube([(a+p*(i+.5)+.075*math.cos(t), y-.006, z+h*.52+.12*math.sin(t)) for t in np.linspace(0, 2*pi, F3(8, 6, 5))], .008, 'rfo', 3, L=9) for i in range(n)]; return
    if LOIN: [bt(a+p*i-.012, a+p*i+.012, y-.006, y+.006, z, z+h, 'rfo') for i in range(n+1)]; [bt(a+p*(i+.5)-.05, a+p*(i+.5)+.05, y-.004, y+.004, z+.26, z+h-.24, 'rfo') for i in range(n)]; return
    for i in range(n+1): tube([(a+p*i, y, z), (a+p*i, y, z+h)], .009, 'rfo', 4, L=9)
    for i in range(n):
        c = a+p*(i+.5); k = F3(8, 6, 5); [tube([(c+r*math.cos(t), y, z+q+r*e*math.sin(t)) for t in np.linspace(0, 2*pi, k)], .0075, 'rfo', 3, L=9) for r, q, e in ((.055, h-.112, 1), (.055, .132, 1))]
        for s in S2: lisr([(c+s*.02, y, z+.22), (c+s*.135, y, z+.34), (c+s*.10, y, z+.47), (c+s*.02, y, z+.44), (c+s*.055, y, z+.37)], .008, 'rfo', 3, F3(2, 2, 1)); lisr([(c+s*.10, y, z+.47), (c+s*.13, y, z+.60), (c+s*.05, y, z+h-.21)], .007, 'rfo', 3, 2)
        boule(c, y-.012, z+.40, .024, 'rfo', (1, .5, 1.5), 6, 4)
def console_(x, z, h, pr, l):   # la grande console sculptée : le dé à rosace, le S, l'acanthe, les gouttes
    bt(x-l/2, x+l/2, -pr, .02, z-h*.30, z, 'rp2', .015)
    if LOIN: bt(x-l*.42, x+l*.42, -pr*.6, .02, z-h, z-h*.30, 'rp2'); return
    bt(x-l/2-.03, x+l/2+.03, -pr-.04, .02, z-.05, z, 'rps', .01); boule(x, -pr-.01, z-h*.165, l*.20, 'rps', (1, .4, 1), 8, 5); [boule(x+l*.24*math.cos(t), -pr-.005, z-h*.165+l*.24*math.sin(t), l*.11, 'rps', (1, .4, 1), 6, 4) for t in np.arange(6)*pi/3]
    T = np.linspace(0, 1, 9); C = [(pr*(.92-.74*t**.75)+.05*math.sin(t*2*pi), z-h*.30-h*.62*t) for t in T]; w = l*.42
    for (s0, za), (s1, zb) in zip(C, C[1:]): nappe([[(x+q*w, -s0, za) for q in S2], [(x+q*w, -s1, zb) for q in S2]], 'rp2', vers=(0, -1, -.3), L=9)
    for s in S2: G.add([(x+s*w, .02, z-h*.3)]+[(x+s*w, -q, v) for q, v in C]+[(x+s*w, .02, z-h*.92)], [np.arange(len(C)+2)[None] if s < 0 else np.arange(len(C)+2)[::-1][None]], 'rp2', L=9); volute(x+s*w, -pr*.74, z-h*.42, .10, m='rps', e=.05); volute(x+s*w, -pr*.22, z-h*.84, .07, m='rps', e=.05)
    acanthe(x, -pr*.70, z-h*.36, h*.50, l*.95, m='rps', pend=1); bt(x-w-.02, x+w+.02, -.16, .02, z-h*.98, z-h*.92, 'rps'); [lathe(x+k*w*.72, -.07, z-h*1.12, [(.035, 0), (.020, h*.14)], 'rps', 6, L=9) for k in (-1, 0, 1)]
def fronton(x, w, z):   # le fronton cintré et ses deux petites consoles
    hw = w/2+.36; n = F3(15, 9, 5); T = np.linspace(-1, 1, n); f = lambda t, e: (x+(hw+e)*t, z+.16+(.36+e)*(1-t*t))
    bt(x-hw, x+hw, -.20, .02, z, z+.10, 'rps'); G.add([(f(t, 0)[0], -.06, f(t, 0)[1]) for t in T], [np.arange(n)[None][:, ::-1]], 'rp2', L=9)
    nappe([[(f(t, e)[0], -s, f(t, e)[1]-(.16 if e < 0 else 0)*0) for t in T] for e, s in ((-.02, .06), (.0, .16), (.05, .24), (.10, .26), (.10, 0))], 'rps', vers=(0, -1, .3), L=9); bt(x-hw, x+hw, -.05, .0, z+.09, z+.18, 'rp2')
    LOIN or [console(x+s*(w/2+.20), z, .34, .17, .13) for s in S2]; LOIN or acanthe(x, -.07, z+.13, .28, .34, m='rps')
def chamb(x, w, z, h, l=.15, s=.05, m='rps'): [bt(x+k*(w/2)+(0 if k > 0 else -l), x+k*(w/2)+(l if k > 0 else 0), -s, .01, z, z+h+l, m) for k in S2]; bt(x-w/2, x+w/2, -s, .01, z+h, z+h+l, m)
def fenetre(x, w, z, h, ouv=0): panneau_(x-w/2, x+w/2, z, z+h, .27, 'rvi'); croisee(x, z, w, h, .20, h-.52 if h > 2.2 else None)
# ------------------------------------------------ l'immeuble arrondi
PTS = [(-193.05, 9.04), (-196.0, 9.07), (-198.55, 9.10), (-200.2, 9.33), (-201.9, 9.80), (-203.5, 10.42), (-205.45, 11.52), (-207.6, 13.45), (-209.4, 15.42), (-210.75, 16.92)]; OR = (-202., 10.)
_P = np.array([(x-OR[0], -(z-OR[1])) for x, z in PTS]); _P = courbe(_P, 24/sculpt.FIN); _s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_P, axis=0), axis=1))]; WR = float(_s[-1])
def cintre(nom, pas):   # toutes les pièces à plat suivent la courbe : on recoupe ce qui est long, puis on plie
    O = []
    for V, T, m, U, ang in G.objs[nom]:
        V = np.asarray(V, float)
        if U is None and np.ptp(V[:, 1]) < .02: U = np.stack([V[:, 0], V[:, 2]], 1)
        for _ in range(8):
            E_ = np.stack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]], 1); c = np.abs(V[E_[..., 0], 0]-V[E_[..., 1], 0]) > pas
            if not c.any(): break
            uq, inv = np.unique(np.sort(E_, 2)[c], axis=0, return_inverse=True); mid = np.full(c.shape, -1); mid[c] = len(V)+inv.ravel(); V = np.concatenate([V, (V[uq[:, 0]]+V[uq[:, 1]])/2]); U = None if U is None else np.concatenate([U, (U[uq[:, 0]]+U[uq[:, 1]])/2]); Q = [T[c.sum(1) == 0]]
            for r in range(3):
                a, b, d = T[:, r], T[:, (r+1) % 3], T[:, (r+2) % 3]; m0, m1 = mid[:, r], mid[:, (r+1) % 3]; k = (c.sum(1) == 1) & c[:, r]; Q += [np.stack([a, m0, d], 1)[k], np.stack([m0, b, d], 1)[k]]; k = (c.sum(1) == 2) & ~c[:, (r+2) % 3]; Q += [np.stack([m0, b, m1], 1)[k], np.stack([a, m0, m1], 1)[k], np.stack([a, m1, d], 1)[k]]
            k = c.all(1); m0, m1, m2 = mid.T; Q += [np.stack(q, 1)[k] for q in ((T[:, 0], m0, m2), (m0, T[:, 1], m1), (m2, m1, T[:, 2]), (m0, m1, m2))]; T = np.concatenate(Q)
        s, e = V[:, 0], .05; pt = lambda v: np.stack([np.interp(v, _s, _P[:, 0]), np.interp(v, _s, _P[:, 1])], 1); sc = np.clip(s, .06, WR-.06); t = pt(sc+e)-pt(sc-e); t /= np.linalg.norm(t, axis=1)[:, None]; p = pt(sc)+t*(s-sc)[:, None]
        O.append((np.c_[p[:, 0]-t[:, 1]*V[:, 1], p[:, 1]+t[:, 0]*V[:, 1], V[:, 2]], T, m, U, ang))
    G.objs[nom] = O
PC_ = WR/2-.10; PAS = 2.88; XB = [PC_+PAS*(i-3) for i in range(7)]; XM = [.24]+[PC_+PAS*(i-2.5) for i in range(6)]+[WR-.24]; ZB1 = 6.10; HT = 23.30
CA = (.30, XM[3]-.32); CH = (XM[4]+.32, WR-.30); RD = 1.30; HS = 3.86
def ral_bas():
    O = [(CA[0], CA[1], 0, 3.30), (CH[0], CH[1], 0, 3.05)]+[(x-.76, x+.76, 3.98, 5.42) for x in XB[:3]]+[(x-.60, x+.60, 3.86, 5.42) for x in XB[4:]]
    # trois pans : le café, la porte, la boutique
    mur(0, PC_-1.75, 0, 3.72, [O[0]], 'rp', ja=.46, jm='rjo', emb='rno'); mur(0, PC_-1.75, 3.72, ZB1, O[2:5], 'rp', ja=.46, jm='rjo', emb='rp2'); mur(PC_+1.75, WR, 0, 3.72, [O[1]], 'rp', ja=.46, jm='rjo', emb='rno'); mur(PC_+1.75, WR, 3.72, ZB1, O[5:], 'rp', ja=.46, jm='rjo', emb='rp2')
    mur_arc(PC_-1.75, PC_+1.75, 0, ZB1, PC_, RD, HS, 'rp', .46, 0, L=1.2)
    for a, b, z0, z1 in O[2:]: trou((a+b)/2, b-a, z0, z1, .20, 'rp2'); fenetre((a+b)/2, b-a, z0, z1-z0); LOIN or [G.add([((a+b)/2+s*(b-a)*.5*t-.007, -.004, z1-.20*t*t), ((a+b)/2+s*(b-a)*.5*t+.007, -.004, z1-.20*t*t), ((a+b)/2+s*(b-a)*.60*t+.007, -.004, z1+.42), ((a+b)/2+s*(b-a)*.60*t-.007, -.004, z1+.42)], [np.array([[0, 1, 2, 3]])], 'rjo', L=9) for s in S2 for t in (.3, .75, 1.)]; bt((a+b)/2-.19, (a+b)/2+.19, -.10, 0, z1-.06, z1+.46, 'rps', .015); LOIN or acanthe((a+b)/2, -.10, z1+.42, .36, .26, m='rps', pend=1)
    for a, b, z0, z1 in O[5:]: garde(a-.02, b+.02, -.14, z0-.02, .62, .30); bt(a-.10, b+.10, -.20, .28, z0-.12, z0, 'rps')
    for a, b, z0, z1 in O[2:5]: bt(a-.10, b+.10, -.10, .28, z0-.12, z0, 'rps')
    [bt(a, b, -.05, 0, 0, .62, 'rso') for a, b in ((0, CA[0]), (CA[1], PC_-RD-.30), (PC_+RD+.30, CH[0]), (CH[1], WR))]
    # la porte cochère : l'archivolte, les vantaux verts, l'imposte de fer forgé
    [bt(PC_+s*(RD+a), PC_+s*(RD+b), -q, .02, 0, HS, 'rps') for s in S2 for a, b, q in ((0, .13, .05), (.13, .30, .11))]; anneau(PC_, RD, HS, 0, .13, .05, 'rps'); anneau(PC_, RD, HS, .13, .30, .11, 'rps'); bt(PC_-.26, PC_+.26, -.34, 0, HS+RD-.02, HS+RD+.56, 'rp2', .02); LOIN or acanthe(PC_, -.34, HS+RD+.50, .44, .40, m='rps', pend=1); LOIN or [volute(PC_+s*.26, -.24, HS+RD+.44, .09, m='rps') for s in S2]
    panneau_(PC_-RD, PC_+RD, .02, HS, .34, 'rvt'); disque_(PC_, RD, HS, .33, 'rvi'); anneau(PC_, RD-.14, HS, 0, .14, .06, 'rvt', y=.33); bt(PC_-RD, PC_+RD, .20, .34, HS-.16, HS+.06, 'rv2', .02); bt(PC_-.055, PC_+.055, .21, .34, .02, HS+RD-.05, 'rv2', .02)
    for s in S2:
        c = PC_+s*.68
        for z, h in ((.24, .74), (1.12, 1.72), (3.02, .52)):
            bt(c-.50, c+.50, .29, .34, z, z+h, 'rv2', .02)
            if not LOIN: bt(c-.42, c+.42, .275, .291, z+.08, z+h-.08, 'rvt', .012); h > .6 and bt(c-.32, c+.32, .25, .276, z+.18, z+h-.18, 'rv2', .03)
        if LOIN: continue
        lisr([(c-.36, .265, 3.40), (c-.18, .24, 3.24), (c, .235, 3.19), (c+.18, .24, 3.24), (c+.36, .265, 3.40)], [.016, .03, .036, .03, .016], 'rv2', 6, 3); [boule(c+e*.38, .26, 3.41, .035, 'rv2', nu=8, nv=5) for e in S2]; [bt(c+e*.38-.018, c+e*.38+.018, .25, .30, 1.2, 2.78, 'rv2') for e in S2]
        for i, t in enumerate(np.linspace(.22, 1.32, 4)): lisr([(PC_+s*r*math.cos(t+q), .29, HS+.10+r*.96*math.sin(t+q)) for r, q in ((.20, 0), (.62, .16), (1.02, -.02), (.86, -.18), (.66, -.06))], .013, 'rfo', 4, 3); lisr([(PC_+s*r*math.cos(t+q), .295, HS+.10+r*.96*math.sin(t+q)) for r, q in ((.30, .10), (.52, -.12), (.40, -.22))], .010, 'rfo', 4, 3)
        bt(PC_+s*(RD+.02), PC_+s*(RD+.34), -.18, .0, 0, .46, 'rso', .02); tube([(PC_+s*(RD+.06), -.20, 0), (PC_+s*(RD-.10), -.26, .30), (PC_+s*(RD+.06), -.18, .60)], .035, 'rfo', 6, L=9)
        lathe_y0(PC_+s*.24, .27, 1.55, [(.06, 0), (.06, .02), (.035, .05), (0, .06)], 'ror')
    LOIN or [bt(PC_-RD-.66, PC_-RD-.38, -.02, 0, 4.02, 4.22, 'rem'), lettres('84', PC_-RD-.52, -.022, 4.065, .11, .002, 'rbl', SAN)]
    # la plaque du notaire, dorée ; les plaques de rue
    LOIN or [lathe_y0(PC_+RD+.62, -.01, 3.98, [(.20, 0), (.19, .04), (.12, .07), (0, .08)], 'ror')]
    for x, l in ((XM[2], ('RUE', 'LA FAYETTE')), (XM[6], ('RUE DU FAUBOURG', 'POISSONNIÈRE'))): bt(x-.48, x+.48, -.03, 0, 4.18, 4.68, 'ive'); bt(x-.45, x+.45, -.034, -.028, 4.21, 4.65, 'rem'); LOIN or [lettres(t, x, -.037, z, .10 if len(t) < 12 else .068, .002, 'rbl', SAN) for t, z in zip(l, (4.48, 4.30))]
    # le grand balcon et ses consoles
    [console_(x, ZB1-.02, 1.18, .80, .40) for x in XM]; bande(-.02, WR+.02, [(0, ZB1-.34), (.06, ZB1-.30), (.06, ZB1-.20), (.16, ZB1-.10), (.20, ZB1-.02), (.20, ZB1)], 'rps')
    bande(-.02, WR+.02, [(.0, ZB1-.03), (.86, ZB1-.03), (.90, ZB1), (.90, ZB1+.06), (.97, ZB1+.10), (.97, ZB1+.17), (0, ZB1+.17)], 'rp2'); garde(.05, WR-.05, -.90, ZB1+.17, .98, .34); [bt(x-.012, x+.012, -.90, 0, ZB1+.17+q, ZB1+.20+q, 'rfo') for x in (.05, WR-.05) for q in (.05, .5, .92)]
def ral_haut():
    zA, zB = ZB1+.17, 10.35; zC = 13.86; w = 1.16
    mur(0, WR, ZB1, zC, [(x-w/2, x+w/2, zA, zA+2.72) for x in XB], 'rp', ja=.46, jm='rjo', emb='rp2') if False else None
    mur(0, WR, ZB1, 9.62, [(x-w/2, x+w/2, zA, zA+2.62) for x in XB], 'rp', jm='rjo', emb='rp2'); mur(0, WR, 9.62, zC, [(x-w/2, x+w/2, zB, zB+2.36) for x in XB], 'rp', emb='rp2')
    for x in XB:
        fenetre(x, w, zA, 2.62); chamb(x, w, zA, 2.62); fronton(x, w, zA+2.62+.17); fenetre(x, w, zB, 2.36); chamb(x, w, zB, 2.36); garde(x-w/2-.16, x+w/2+.16, -.24, zB-.05, .80, .28); bt(x-w/2-.24, x+w/2+.24, -.30, .28, zB-.16, zB-.05, 'rps')
        LOIN or [bt(x+s*(w/2+.15)-.01, x+s*(w/2+.15)+.01, -.24, 0, zB+q, zB+q+.02, 'rfo') for s in S2 for q in (.0, .70)]; bt(x-.17, x+.17, -.09, 0, zB+2.36+.05, zB+2.36+.42, 'rps', .015); LOIN or acanthe(x, -.09, zB+2.36+.40, .30, .24, m='rps', pend=1)
    for i, x in enumerate(XM):   # les pilastres à table, leur chapiteau
        h = .34 if 0 < i < 7 else .22; bt(x-h, x+h, -.10, .01, zA, 12.98, 'rp2'); bt(x-h-.05, x+h+.05, -.15, .01, zA, zA+.62, 'rp2', .015); bt(x-h-.05, x+h+.05, -.15, .01, 12.90, 12.98, 'rps', .01)
        if not LOIN:
            for z0, z1 in ((zA+.80, 9.75), (9.95, 12.75)): [bt(x+k*(h-.09)-.022, x+k*(h-.09)+.022, -.125, -.10, z0, z1, 'rps') for k in S2]; [bt(x-h+.068, x+h-.068, -.125, -.10, z-.022, z+.022, 'rps') for z in (z0, z1)]
            [acanthe(x+k*h*.55, -.12, 13.02, .56, .34, m='rps') for k in (-1, 0, 1)]; [volute(x+s*h*.86, -.18, 13.50, .11, s, 'rps', .06, 'xz') for s in S2]
        bt(x-h-.03, x+h+.03, -.13, .01, 12.98, 13.62, 'rp2'); bt(x-h-.08, x+h+.08, -.22, .01, 13.62, 13.72, 'rps', .01)
    # l'entablement à modillons, le second balcon
    bande(-.02, WR+.02, [(0, 13.72), (.16, 13.74), (.16, 13.90), (.22, 13.94), (.22, 13.98), (0, 13.98)], 'rps'); n = int(WR/.48); LOIN or [bt((i+.5)*WR/n-.085, (i+.5)*WR/n+.085, -.58, 0, 13.96, 14.16, 'rps', .02) for i in range(n)]
    bande(-.02, WR+.02, [(0, 14.15), (.62, 14.15), (.66, 14.18), (.66, 14.24), (.74, 14.28), (.74, 14.35), (0, 14.35)], 'rp2'); garde(.05, WR-.05, -.67, 14.35, .92, .42, 1)
    for z0, z1, zf, hf, d in ((zC, 17.30, 14.38, 2.36, 0), (17.30, 20.30, 17.92, 2.02, 1), (20.30, HT-.3, 20.55, 2.10, 2)):
        mur(0, WR, z0, z1, [(x-w/2, x+w/2, zf, zf+hf) for x in XB], 'rp', emb='rp2')
        for i, x in enumerate(XB):
            fenetre(x, w, zf, hf); chamb(x, w, zf, hf, .13, .04)
            if d == 1: garde(x-w/2, x+w/2, -.05, zf+.02, .62, .29, 1); bt(x-w/2-.18, x+w/2+.18, -.12, .28, zf-.11, zf, 'rps')
            if d == 0: bt(x-w/2-.2, x+w/2+.2, -.18, .01, zf+hf+.17, zf+hf+.27, 'rps', .01)
            if (i*3+d*5) % 11 in (1, 6): [lame_v(x+s*w/4, zf+.02, w/2-.01, hf-.04, .06) for s in S2]
        if d == 0: bande(0, WR, [(0, 17.22), (.06, 17.26), (.06, 17.40), (.12, 17.45), (.12, 17.50), (0, 17.52)], 'rps')
    bande(-.02, WR+.02, [(0, 20.12), (.10, 20.15), (.10, 20.22), (.40, 20.28), (.44, 20.32), (.44, 20.40), (0, 20.42)], 'rps'); garde(.05, WR-.05, -.38, 20.42, .80, .50, 1); LOIN or [bt((i+.5)*WR/28-.06, (i+.5)*WR/28+.06, -.34, 0, 20.12, 20.27, 'rps', .01) for i in range(28)]
    bande(-.04, WR+.04, [(0, HT-.42), (.10, HT-.38), (.10, HT-.24), (.36, HT-.10), (.48, HT), (.48, HT+.10), (0, HT+.14)], 'rps'); LOIN or [brut((i+.5)*WR/60-.05, (i+.5)*WR/60+.05, -.20, 0, HT-.24, HT-.12, 'rps') for i in range(60)]; nappe([[(x, y, z) for x in (0, WR)] for y, z in ((-.44, HT+.11), (.7, HT+.16))], 'azn', vers=(0, 0, 1), L=9)
    for x in XB: lucarne(x, HT+.20, 1.0, 1.55, .20)
    for x in (.22, WR-.22): tube([(x, -.10, 0 if x > 1 else 3.7), (x, -.10, ZB1-.05)], .055, 'lzi', 7, L=9) if False else None
def lucarne(x, q, w, h, y, m='azn'):   # la lucarne cintrée de zinc, sa fenêtre
    n = F3(9, 7, 5); ar = [(x-(w/2+.12)*math.cos(t), q+h+.24*math.sin(t)) for t in np.linspace(0, pi, n)]; C = [(x-w/2-.12, q-.1)]+ar+[(x+w/2+.12, q-.1)]; nappe([[(u, d, v) for u, v in C] for d in (y, y+1.9)], m, vers=None, double=True, L=9); G.add([(u, y, v) for u, v in C], [np.arange(len(C))[None][:, ::-1]], 'rbl', L=9)
    nappe([[(x+(u-x)*e, d, q+h+(v-q-h)*e+(.05 if e > 1 else 0)) for u, v in ar] for e, d in ((.86, y-.02), (.90, y-.08), (1.14, y-.10), (1.14, y+.1))], m, vers=None, double=True, L=9); croisee(x, q, w-.12, h-.05, y-.075, None); bt(x-w/2-.18, x+w/2+.18, -.12+y, y+.1, q-.14, q-.06, m)
def ral_cafe():   # la devanture noire, le store brun et or usé, l'enseigne d'écriture dorée
    a, b = CA; [bt(a-.06, b+.06, -d, .02, z0, z1, m, .01) for d, z0, z1, m in ((.16, 3.24, 3.66, 'rno'), (.18, 3.66, 3.72, 'rn2'), (.20, 3.18, 3.24, 'rn2'))]; X = [a+.12, a+2.15, a+4.05, a+4.95, a+6.9, b-.12]; X[-2] = min(X[-2], b-.9); D = (2, )
    [bt(x-.11, x+.11, -.10, .22, 0, 3.24, 'rno', .015) for x in X]; LOIN or [bt(x-.07, x+.07, -.115, -.10, .75, 2.95, 'rn2', .01) for x in X]
    for i in range(5):
        p, q = X[i]+.11, X[i+1]-.11
        if i in D or i == 4: bt(p, q, .10, .15, .02, .55, 'rno'); [bt(e-.05, e+.05, .08, .16, .02, 2.40, 'rno') for e in (p+.05, q-.05)+((p+q)/2,)*0]; bt(p, q, .075, .155, 2.32, 2.42, 'rno'); LOIN or [bt(q-.20, q-.17, .02, .06, .9, 1.5, 'ror')]
        else: bt(p, q, .02, .20, 0, .72, 'rno', .01); LOIN or [bt(p+.12, q-.12, .004, .02, .14, .60, 'rn2', .012)]; bt(p, q, .06, .16, .72, .79, 'ror'); bt(p, q, .075, .155, 2.40, 2.48, 'rno')
        bt(p, q, .075, .155, 3.10, 3.18, 'rno'); LOIN or [lettres(t, (p+q)/2, .06, 2.62, .20, .004, 'ror', SCR) for t in [('Café', 'Bar', '', 'Brasserie', '')[i]] if t]
    # le store : sept laizes usées, le lambrequin
    n = 14; X0, X1 = a-.05, b+.05; zt, zb, d = 3.24, 2.50, 1.45; col = lambda i: 'rba' if i % 3 == 0 else 'rb2' if i % 3 == 1 else 'rba'
    for i in range(n):
        p, q = X0+(X1-X0)*i/n, X0+(X1-X0)*(i+1)/n; nappe([[(x, -.16-t*(d-.16), zt+(zb-zt)*t-.05*math.sin(t*pi)) for x in (p, q)] for t in np.linspace(0, 1, F3(6, 4, 2))], col(i), vers=(0, -.5, 1), L=9); nappe([[(x, -.16-t*(d-.16), zt+(zb-zt)*t-.05*math.sin(t*pi)-.012) for x in (p, q)] for t in np.linspace(0, 1, 3)], 'rb3', vers=(0, .5, -1), L=9)
    nappe([[(x, -d, z) for x in np.linspace(X0, X1, 15)] for z in (zb-.34, zb)], 'rb3', vers=(0, -1, 0), L=9); nappe([[(x, -d+.01, z) for x in np.linspace(X0, X1, 15)] for z in (zb-.34, zb)], 'rb3', vers=(0, 1, 0), L=9); bt(X0, X1, -d-.02, -d+.02, zb-.02, zb+.02, 'rfo')
    for s, x in ((-1, X0), (1, X1)): G.add([(x, -.16, zt), (x, -d, zb), (x, -d, zb-.34), (x, -.16, zb-.34)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'rba', L=9)
    lettres('Le Rallye du Nord', (X0+X1)/2, -d-.004, zb-.26, .20 if not LOIN else .20, .003, 'ror', SCR); LOIN or [lettres(t, x, -d-.004, zb-.245, .13, .003, 'ror', SCR) for t, x in (('Bar', X0+.8), ('Brasserie', X1-1.05))]
    c = XB[1]-.3; [lettres(t, x, -.17, z, h, .05, 'ror', f) for t, x, z, h, f in (('Le Rallye', c-.15, 3.35, .44, SCR),)]; x = c+2.15; boule(x, -.22, 3.50, .44, 'ror', (1, .10, .46), F3(20, 14, 8), 6); boule(x, -.235, 3.50, .40, 'rb3', (1, .10, .43), F3(20, 14, 8), 6); LOIN or [lettres(t, x, -.278, z, h, .004, 'ror', SER) for t, z, h in (('DU', 3.52, .10), ('NORD', 3.37, .13))]
def ral_boutique():
    a, b = CH; bt(a-.06, b+.06, -.24, .02, 3.02, 3.66, 'rno', .01); bt(a-.10, b+.10, -.32, .02, 3.66, 3.73, 'rn2', .01); bt(a-.06, b+.06, -.26, .02, 2.96, 3.02, 'rn2'); lettres('CHEMISIER', (a+b)/2+.4, -.245, 3.20, .30, .012, 'ror', SER); LOIN or lettres('Sur mesure', a+1.1, -.245, 3.26, .19, .004, 'ror', SCR); LOIN or lettres('Bonneterie', b-1.0, -.245, 3.26, .19, .004, 'ror', SCR)
    w = b-a; X = [a+.10, a+1.75, a+3.65, a+4.75, b-.10]
    for x in X: bt(x-.09, x+.09, -.06, .22, 0, 2.96, 'rno', .012); LOIN or bt(x-.05, x+.05, -.07, -.06, .7, 2.8, 'rn2')
    for i in range(4):
        p, q = X[i]+.09, X[i+1]-.09
        if i == 2: bt(p, q, .10, .16, .02, .30, 'rno'); [bt(e-.05, e+.05, .09, .17, .02, 2.36, 'rno') for e in (p+.05, q-.05)]; bt(p, q, .085, .165, 2.30, 2.40, 'rno'); LOIN or bt(p+.16, p+.19, .02, .06, .85, 1.5, 'ror')
        else: bt(p, q, .02, .20, 0, .58, 'rno', .01); LOIN or bt(p+.12, q-.12, .005, .02, .12, .48, 'rn2', .01); bt(p, q, .06, .16, .58, .64, 'ror')
        bt(p, q, .085, .165, 2.88, 2.96, 'rno')
def mannequin(x, y, z, m, m2, cr=1):   # un buste de vitrine : chemise, col, cravate
    lathe(x, y, z, [(.14, 0), (.14, .02), (.015, .04), (.015, .62)], 'icr', 8, L=9); nappe([[(x+r*1.0*math.cos(t), y+r*.58*math.sin(t), z+h) for t in np.linspace(0, 2*pi, 11)[:-1]] for r, h in ((.155, .60), (.165, .72), (.18, .92), (.215, 1.10), (.20, 1.20), (.10, 1.27), (.06, 1.30), (.055, 1.40))], m, ferme=True, vers='dehors', L=9)
    if not LOIN: bt(x-.022, x+.022, y-.135, y-.105, z+.78, z+1.24, m2); [lisr([(x+s*.20, y, z+1.14), (x+s*.27, y-.02, z+.92), (x+s*.23, y-.07, z+.68)], [.055, .05, .038], m, 6, 3) for s in S2]; boule(x, y, z+1.42, .055, 'ich', nu=8, nv=5)
def ral_dedans():
    a, b = CA; zp = 3.20   # le café : le comptoir de cuivre, les bouteilles, les banquettes rouges, les globes
    bt(a, b, 2.9, 3.0, 0, zp, 'imu'); bt(a, b, .25, 3.0, -.02, .02, 'isl'); bt(a, b, .25, 3.0, zp-.02, zp+.02, 'ibl'); [bt(x-.03, x+.03, .25, 3.0, 0, zp, 'imu') for x in (a, b)]; bt(a, b, 2.86, 2.9, 0, 1.05, 'ibo')
    p, q = a+2.6, a+6.9; bt(p, q, 1.75, 2.15, .02, 1.06, 'ibo'); bt(p-.05, q+.05, 1.68, 2.20, 1.06, 1.12, 'icu'); [bt(x+.03, x+.60, 1.73, 1.75, .18, .94, 'ib2') for x in np.arange(p, q-.3, .66)]; bt(p, q, 2.62, 2.88, 1.32, 1.36, 'ib2'); bt(p, q, 2.62, 2.88, 1.82, 1.86, 'ib2'); bt(p, q, 2.84, 2.87, 1.0, 2.5, 'imi'); bt(p-.1, q+.1, 2.60, 2.9, 2.5, 2.7, 'ibo')
    LOIN or [lathe(x, 2.74, z, [(.034, 0), (.034, .17), (.012, .22), (.012, .29)], ('ive', 'icu', 'iro', 'ibl', 'ino')[k % 5], 6, L=9) for z in (1.36, 1.86) for k, x in enumerate(np.arange(p+.1, q-.05, .15))]
    for x in (a+.75, a+1.75, b-.62): lathe(x, 1.05, 0, [(.20, 0), (.20, .03), (.03, .06), (.03, .72), (.30, .73), (.30, .76), (0, .76)], 'icr' if LOIN else 'ino', 10, L=9); [bt(x+s*.55-.17, x+s*.55+.17, .9, 1.25, .42, .46, 'iro') for s in S2]; LOIN or [bt(x+s*.70-.02, x+s*.70+.02, .9, 1.25, .02, .88, 'ibo') for s in S2]; LOIN or [lathe(x+.10, 1.0, .76, [(.03, 0), (.035, .10)], 'ibl', 7, L=9), lathe(x-.10, 1.1, .76, [(.05, 0), (.05, .015), (.028, .02), (.034, .06)], 'ibl', 7, L=9)]
    if not LOIN:
        for x in np.arange(p+.4, q, .85): lathe(x, 1.35, 0, [(.17, 0), (.17, .02), (.02, .04), (.02, .74), (.16, .75), (.16, .81), (0, .82)], 'iro', 9, L=9)
        lathe(q-.5, 1.95, 1.12, [(.16, 0), (.16, .32), (.10, .40), (0, .42)], 'icr', 10, L=9); lathe(p+.4, 1.95, 1.12, [(.05, 0), (.03, .05), (.03, .34), (.07, .38), (0, .44)], 'icu', 8, L=9)
    [boule(x, 1.6, 2.62, .13, 'cha', nu=8, nv=6) for x in np.arange(a+.9, b, 1.5)]
    a, b = CH; zp = 2.96   # la chemiserie : l'estrade, les bustes, les casiers de chemises pliées
    bt(a, b, 2.4, 2.5, 0, zp, 'imu'); bt(a, b, .25, 2.5, -.02, .02, 'isl'); bt(a, b, .25, 2.5, zp-.02, zp+.02, 'ibl'); [bt(x-.03, x+.03, .25, 2.5, 0, zp, 'imu') for x in (a, b)]; X = [a+.10, a+1.75, a+3.65, a+4.75, b-.10]; KC = ('ibl', 'ibb', 'ich', 'iro', 'ibl', 'icr')
    for i in (0, 1, 3): bt(X[i]+.1, X[i+1]-.1, .25, 1.15, .02, .60, 'isl'); [mannequin(x, .70, .60, KC[(i+k) % 4], ('iro', 'ino', 'ibb', 'ino')[(i+k) % 4]) for k, x in enumerate(np.arange(X[i]+.45, X[i+1]-.25, .72))]
    for x in np.arange(a+.3, b-.6, .56):
        bt(x, x+.52, 2.05, 2.4, .1, 2.5, 'ibo')
        if not LOIN: [[bt(x+.04, x+.48, 2.02, 2.06, z+k*.075, z+k*.075+.06, KC[(int(x*7)+int(z*9)+k) % 6]) for k in range(4)] for z in (.95, 1.40, 1.85)]
    if not LOIN: [[bt(x-.13, x+.13, .36, .52, .60+k*.05, .64+k*.05, KC[(int(x*3)+k) % 6]) for k in range(3)] for i in (0, 1, 3) for x in np.arange(X[i]+.8, X[i+1]-.3, .72)]; [boule(x, 1.3, 2.80, .09, 'cha', nu=8, nv=5) for x in np.arange(a+.8, b, 1.4)]
# ------------------------------------------------ l'immeuble aux arcades
ZR_, HA = 5.15, 13.85
def arcades(W, n, r, quoi, plaque):   # quoi : une lettre par arche (b banque, p porte, k boulangerie, v fenêtre)
    A, B = -W/2, W/2; m0 = .85; P_ = (W-2*m0)/n; KV = min(.52, P_/2-r-.02); C = [A+m0+P_*(i+.5) for i in range(n)]; hs = 3.02; X = [A]+[A+m0+P_*i for i in range(1, n)]+[B]
    for i, c in enumerate(C):
        mur_arc(X[i], X[i+1], 0, ZR_-.35, c, r, hs, 'ago', .42, 0, L=1.4); anneau(c, r, hs, 0, KV, .045, 'ag2', joints=11); q = quoi[i]
        if not LOIN:   # les refends
            for z in np.arange(.62, ZR_-.4, .40):
                e = r+.02 if z < hs else (math.sqrt(max(0, (r+KV+.01)**2-(z-hs)**2)) if z-hs < r+KV+.01 else 0); e = max(e, .0); [pave(*sorted((c+s*e, X[i+(s > 0)])), -.004, z, z+.022, 'ajo') for s in S2] if e else pave(X[i], X[i+1], -.004, z, z+.022, 'ajo')
        m = 'ade' if q == 'p' else 'abl'; anneau(c, r-.12, hs, 0, .12, .07, m, y=.30); bt(c-r, c+r, .20, .32, hs-.06, hs+.08, m)
        if q == 'p':
            panneau_(c-r, c+r, .02, hs, .30, 'ade'); disque_(c, r, hs, .30, 'rvi'); bt(c-.04, c+.04, .22, .30, 0, hs+r-.05, 'ade')
            LOIN or [bt(c+s*r*.5-.36, c+s*r*.5+.36, .26, .30, z, z+h, 'ag3', .02) for s in S2 for z, h in ((.2, .75), (1.1, 1.6))]; LOIN or [tube([(c, .26, hs+.05), (c+(r-.1)*math.cos(t), .26, hs+(r-.1)*math.sin(t))], .014, 'rfo', 4, L=9) for t in np.linspace(.35, pi-.35, 7)]; bt(c-r, c+r, -.10, .42, 0, .10, 'rso')
        else:
            z0 = .10 if q == 'k' else .62; q != 'k' and [bt(c-r, c+r, .0, .40, 0, z0, 'ag2'), bt(c-r-.04, c+r+.04, -.06, .1, z0-.06, z0+.02, 'ag2')]; [bt(x-.045, x+.045, .24, .32, z0, hs, m) for x in (c-r+.045, c-r*.34, c+r*.34, c+r-.045)]; bt(c-r, c+r, .24, .32, z0, z0+.09, m); LOIN or [tube([(c, .28, hs+.05), (c+(r-.1)*math.cos(t), .28, hs+(r-.1)*math.sin(t))], .02, m, 4, L=9) for t in (pi/3, 2*pi/3)]
            bt(c-r-.10, c+r+.10, -.10, .0, hs-.30, hs+.12, 'ab2', .015); t = {'b': 'BANQUE DU FAUBOURG', 'k': 'BOULANGER' if i % 2 == 0 else 'PÂTISSIER'}[q]; LOIN or lettres(t, c, -.105, hs-.17, .155 if q == 'b' else .22, .004, 'rbl', SAN if q == 'b' else SER)
            if q == 'k': nappe([[(x, -y, z) for x in (c-r-.05, c+r+.05)] for y, z in ((.06, hs-.32), (.75, hs-.78))], 'abl', vers=(0, -.5, 1), L=9); nappe([[(x, -y, z-.01) for x in (c-r-.05, c+r+.05)] for y, z in ((.06, hs-.32), (.75, hs-.78))], 'ab2', vers=(0, .5, -1), L=9); bt(c-r-.05, c+r+.05, -.76, -.74, hs-.98, hs-.77, 'ab2')
    [bt(p_, q_, -.05, .0, 0, .55, 'rso') for p_, q_ in zip([A]+[c+r for c in C], [c-r for c in C]+[B])]
    bande(A, B, [(0, ZR_-.38), (.07, ZR_-.34), (.07, ZR_-.20), (.16, ZR_-.12), (.20, ZR_-.04), (.20, ZR_+.02), (0, ZR_+.06)], 'ag2')
    w = 1.10; Z = [(ZR_+.62, 2.02), (ZR_+3.52, 1.78), (ZR_+6.30, 1.55)]; ZF = [ZR_-.35, ZR_+3.12, ZR_+5.92, HA]
    for f, (z, h) in enumerate(Z):
        mur(A, B, ZF[f], ZF[f+1], [(c-w/2, c+w/2, z, z+h) for c in C], 'apt', emb='apm'); bt(A, B, -.05, .0, ZF[f+1]-.10, ZF[f+1]+.02, 'apm') if f < 2 else None
        for i, c in enumerate(C):
            fenetre(c, w, z, h); bt(c-w/2-.10, c+w/2+.10, -.10, .28, z-.09, z, 'apm'); chamb(c, w, z, h, .11, .03, 'apm')
            if f == 0: bande(c-w/2-.28, c+w/2+.28, [(0, z+h+.24), (.10, z+h+.28), (.20, z+h+.36), (.22, z+h+.44), (0, z+h+.50)], 'apm'); LOIN or [console(c+s*(w/2+.12), z+h+.26, .26, .13, .11) for s in S2]
            if f < 2 or (i % 3) == 1: [bt(c-w/2, c+w/2, .02, .045, z+q, z+q+.025, 'rfo') for q in (.10, .46)]; LOIN or [tube([(c-w/2+w*(k+.5)/8, .03, z+.10), (c-w/2+w*(k+.5)/8, .03, z+.47)], .008, 'rfo', 4, L=9) for k in range(8)]
            if f == 2 or (f == 1 and i % 4 == 2): volets(c, z, w, h, (i*3+f) % 5 == 1)
    for z in np.arange(ZR_+.35, HA-.6, .62): LOIN or [bt(*sorted((s*W/2, s*(W/2-(.55 if int(z/.62) % 2 else .38)))), -.035, 0, z, z+.58, 'ag2', .01) for s in S2]   # les chaînes d'angle
    bande(A, B, [(0, HA-.40), (.08, HA-.36), (.08, HA-.22), (.34, HA-.08), (.44, HA), (.44, HA+.10), (0, HA+.14)], 'ag2'); LOIN or [bt(x-.05, x+.05, -.26, 0, HA-.22, HA-.10, 'ag2') for x in np.arange(A+.2, B, .36)]; tube([(A, -.36, HA+.14), (B, -.36, HA+.14)], .07, 'azn', 6, L=9); nappe([[(x, y, z) for x in (A, B)] for y, z in ((-.42, HA+.12), (.7, HA+.16))], 'azn', vers=(0, 0, 1), L=9)
    for i, c in enumerate(C): (c > A+1.6 and c < B-1.6 or i % 2 == 0) and lucarne(c, HA+.42, .86, 1.12, .62, 'aar')   # les lucarnes d'ardoise, les grosses souches
    for x in ((A+W*.27, B-W*.27) if W > 20.3 else (A+W*.30, B-W*.18)): bt(x-1.05, x+1.05, 3.0, 3.6, HA+.5, HA+4.3, 'apm'); bt(x-1.12, x+1.12, 2.94, 3.66, HA+4.2, HA+4.36, 'ag2'); [lathe(x-.85+k*.34, 3.3, HA+4.36, [(.12, 0), (.10, .42), (.13, .44), (0, .44)], 'imt', F3(9, 7, 5), L=9) for k in range(6)]
    if not LOIN and plaque: x = A+.42 if plaque > 0 else B-.42; bt(x-.38, x+.38, -.03, 0, 2.45, 2.82, 'ive'); bt(x-.35, x+.35, -.034, -.028, 2.48, 2.79, 'rem'); [lettres(t, x, -.037, z, h, .002, 'rbl', SAN) for t, z, h in (((('RUE', 2.67, .07), ('LA FAYETTE', 2.54, .08)) if plaque > 0 else (('RUE DU FAUBOURG', 2.67, .052), ('POISSONNIÈRE', 2.54, .068))))]
    x = B-.10 if plaque > 0 else A+.10; tube([(x, -.09, 0), (x, -.09, HA-.2)], .05, 'azn', 7, L=9)
def volets(c, z, w, h, clos):   # les persiennes grises
    for s in S2:
        x0 = c+s*(w/4) if clos else c+s*(w*.75+.03); y = .05 if clos else -.045; [bt(x0+e*(w/4-.03)-.028, x0+e*(w/4-.03)+.028, y, y+.04, z, z+h, 'agr') for e in S2]; [bt(x0-w/4, x0+w/4, y-.003, y+.038, z+q*(h-.07), z+q*(h-.07)+.07, 'agr') for q in (0, .5, 1)]; panneau_(x0-w/4+.03, x0+w/4-.03, z, z+h, y+.028, 'ag3')
        if not LOIN: [nappe([[(p_, y+e, q+f) for p_ in (x0-w/4+.05, x0+w/4-.05)] for e, f in ((.006, 0), (.026, .045))], 'agr', vers=(0, -1, .5), L=9) for q in np.arange(z+.09, z+h-.08, .08 if not MOB else .14)]
def arc_dedans(W, n, r, quoi):
    A = -W/2; P_ = (W-1.7)/n; C = [A+.85+P_*(i+.5) for i in range(n)]
    for i, c in enumerate(C):
        q = quoi[i]; h = 4.2
        if q == 'p': continue
        R = min(P_/2-.05, r+.25); bt(c-R, c+R, 2.2, 2.3, 0, h, 'imu'); bt(c-R, c+R, .33, 2.3, -.02, .03, 'isl'); bt(c-R, c+R, .33, 2.3, h, h+.05, 'ibl'); [bt(c+s*R-.02, c+s*R+.02, .33, 2.3, 0, h, 'imu') for s in S2]; [boule(c+s*.5, 1.2, 3.35, .11, 'cha', nu=8, nv=5) for s in S2]
        if q == 'k':
            bt(c-R+.1, c+R-.1, 1.05, 1.45, .03, 1.05, 'ibo'); bt(c-R+.1, c+R-.1, 1.0, 1.5, 1.05, 1.09, 'ibl'); [bt(c-R+.1, c+R-.1, 1.95, 2.2, z, z+.04, 'ib2') for z in (1.2, 1.65, 2.1)]; k_ = 0
            for x in np.arange(c-R+.22, c+R-.15, .17 if not LOIN else .4): k_ += 1; [lisr([(x, 2.05, z+.05), (x, 2.02, z+.22), (x, 2.08, z+.40)], [.03, .045, .03], ('ipa', 'ip2')[k_ % 2], 6, 2) for z in (1.24, 1.69)]; boule(x, 2.05, 2.21, .085, ('ip2', 'ipa')[k_ % 2], (1, .9, .6), 8, 5); boule(x, 1.18, 1.13, .055, ('ipa', 'iro', 'ibl')[k_ % 3], (1, 1, .7), 7, 4)
        else:
            bt(c-R+.2, c+R-.2, 1.5, 1.9, .03, 1.10, 'ibo'); bt(c-R+.15, c+R-.15, 1.42, 1.95, 1.10, 1.15, 'ib2'); bt(c-.45, c+.45, 2.14, 2.2, 1.5, 2.4, 'ibb'); LOIN or lettres('PRÊTS', c, 2.135, 2.05, .16, .003, 'ibl', SAN); LOIN or lettres('LIVRET', c, 2.135, 1.75, .13, .003, 'ibl', SAN); lathe(c-R+.42, .85, .62, [(.13, 0), (.17, .30)], 'icu', 9, L=9); LOIN or [lisr([(c-R+.42, .85, .9), (c-R+.42+.14*math.cos(t), .85+.12*math.sin(t), 1.35), (c-R+.42+.34*math.cos(t), .85+.26*math.sin(t), 1.30)], [.012, .035, .008], 'ive', 4, 3) for t in np.arange(7)*.9]
            LOIN or [bt(x-.03, x+.03, .4, .44, .7, 2.6, 'ibl') for x in ()]
def croix():   # la barrière parisienne : le cadre, la croix de Saint-André, l'anneau
    [bt(s*.96-.022, s*.96+.022, -.022, .022, -.05, 1.0, 'rfo') for s in S2]; [bt(-.96, .96, -.018, .018, z, z+.04, 'rfo') for z in (.20, .96)]
    for s in S2: G.add([(s*.94, y, z) for y in (-.012, .012) for z in (.22, .265)]+[(-s*.94, y, z) for y in (-.012, .012) for z in (.94, .985)], [np.array([[0, 1, 5, 4], [4, 5, 1, 0], [2, 3, 7, 6], [6, 7, 3, 2], [1, 3, 7, 5], [5, 7, 3, 1], [0, 2, 6, 4], [4, 6, 2, 0]])], 'rfo', L=9)
    LOIN or [tube([(.085*math.cos(t), y, .60+.085*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .014, 'rfo', 5, L=9) for y in (0,)]
AF = (20.6, 6, 1.12, 'bbbpkk', 1); AP = (20.1, 5, 1.30, 'bbbbb', -1)
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for CUR, fs in (('p_ral', (ral_bas, ral_haut, ral_cafe, ral_boutique)), ('i_ral', (ral_dedans,)), ('p_crx', (croix,)), ('p_arf', (lambda: arcades(*AF),)), ('i_arf', (lambda: arc_dedans(*AF[:4]),)), ('p_arp', (lambda: arcades(*AP),)), ('i_arp', (lambda: arc_dedans(*AP[:4]),))): G.objet(N(CUR)); [f() for f in fs]; CUR[2:] == 'ral' and os.environ.get('DROIT') is None and cintre(N(CUR), 2.2 if loin else 1.15)
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
_ct = {}; [_ct.__setitem__(e[2], _ct.get(e[2], 0)+len(e[1])) for e in G.objs['p_ral']]; print(sorted(_ct.items(), key=lambda q: -q[1])[:8]); print('largeur', round(WR, 2), 'restent', sorted(_U-set(MAT)))
if __name__ == '__main__': finition('carrefour', sols={'p_ral': 0, 'p_arf': 0, 'p_arp': 0, 'p_crx': 0}, r_l=.06, clair=.0)

# La place de la Concorde : l'obélisque de Louxor et ses hiéroglyphes, les fontaines de Hittorff, les palais de Gabriel, les huit villes, les chevaux de Marly, la balustrade, la grille des Tuileries, la Madeleine
#   python concorde.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c, k in (('p', '#e4d8bf', dict(tex='assise', ech=4.2)), ('pt', '#ebe1cb', PI_), ('ps', '#f0e7d4', PI_), ('pf', '#d6cab0', PI_), ('po', '#b3a88f', PI_), ('granit', '#dcbcaa', PI_), ('granitf', '#a07866', {}), ('socle', '#a79a8c', PI_), ('dore', '#e3b23c', {}), ('orf', '#b98a2c', {}), ('bz', '#3f6654', {}), ('bz2', '#5b8a72', {}), ('bzf', '#2b463a', {}), ('noir', '#1c2023', {}), ('vitre', '#3d4854', {}), ('vitre2', '#5a6875', {}), ('blanc', '#efece4', {}), ('bois', '#5a3d28', {}), ('marbre', '#ece7dc', PI_), ('zinc', '#7d8893', {}), ('lampe', '#fff0c8', {})): mat(n, c, **k)
LM = .9
def boite_(x0, x1, y0, y1, z0, z1, m, b=.03, L=1.6): bx(x0, x1, y0, y1, z0, z1, m, b, L)
def balustre(x, y, z, h, m, r=1.): lathe(x, y, z, [(.075*r, 0), (.075*r, h*.08), (.045*r, h*.14), (.085*r, h*.34), (.080*r, h*.46), (.040*r, h*.74), (.060*r, h*.86), (.075*r, h*.92), (.075*r, h)], m, F3(10, 6, 4), L=9)
def balustrade_(x0, x1, y, z, h, m='pt', pas=.42, e=.16):
    boite_(x0, x1, y-e, y+e, z, z+h*.18, m); boite_(x0, x1, y-e*1.15, y+e*1.15, z+h*.84, z+h, m); n = max(1, round((x1-x0)/pas))
    if LOIN: bx(x0, x1, y-.05, y+.05, z+h*.18, z+h*.84, 'po', 0); return
    [balustre(x0+(i+.5)*(x1-x0)/n, y, z+h*.18, h*.66, m, 1.15) for i in range(n)]
def colonne(x, y, z, h, r, m='pt', cap='ps', n=16, ordre=1):   # la colonne corinthienne : la base attique, le fût cannelé qui s'amincit, le chapiteau aux deux rangs d'acanthe
    hb, hc = r*1.0, r*2.3; boite_(x-r*1.36, x+r*1.36, y-r*1.36, y+r*1.36, z, z+hb*.32, m, .02); lathe(x, y, z+hb*.32, [(r*1.34, 0), (r*1.36, hb*.14), (r*1.20, hb*.28), (r*1.10, hb*.36), (r*1.16, hb*.52), (r*1.02, hb*.68)], m, F3(20, 12, 7), L=9); z0, z1 = z+hb, z+h-hc; T = (0, .33, 1.) if not LOIN else (0, 1.); R = lambda t: r*(1-.16*max(0, t-.2)/.8)
    if LOIN or MOB: lathe(x, y, z0, [(R(t), (z1-z0)*t) for t in T], m, F3(16, 14, 8), L=9)
    else:
        A = np.linspace(0, 2*pi, n*4+1)
        for q in range(4): S = A[q*n:(q+1)*n+1]; c = S[n//2]; nappe([[(x+R(t)*(1-.075*abs(math.sin(a*n/2))**.7)*math.cos(a), y+R(t)*(1-.075*abs(math.sin(a*n/2))**.7)*math.sin(a), z0+(z1-z0)*t) for a in S] for t in T], m, vers=(math.cos(c), math.sin(c), 0), L=9)
    rt = R(1.); lathe(x, y, z1, [(rt*1.08, 0), (rt*1.08, hc*.05), (rt*.96, hc*.08), (rt*.98, hc*.5), (rt*1.30, hc*.84), (rt*1.36, hc*.88)], cap, F3(16, 10, 6), L=9); a_ = rt*1.52; boite_(x-a_, x+a_, y-a_, y+a_, z1+hc*.88, z1+hc, cap, .02)
    if LOIN: return
    for rg, (zf, hf, dec) in enumerate(((.06, .40, 0), (.26, .46, .5))):
        k = F_(8, 6)
        for i in range(k): a = (i+dec)*2*pi/k; c, s = math.cos(a), math.sin(a); lisr([(x+rt*.98*c, y+rt*.98*s, z1+hc*zf), (x+rt*1.12*c, y+rt*1.12*s, z1+hc*(zf+hf*.6)), (x+rt*1.42*c, y+rt*1.42*s, z1+hc*(zf+hf*.95)), (x+rt*1.52*c, y+rt*1.52*s, z1+hc*(zf+hf*.78))], [rt*.24, rt*.30, rt*.17, rt*.07], cap, F_(5, 4), F_(3, 2))
    for i in range(4): a = pi/4+i*pi/2; c, s = math.cos(a), math.sin(a); lisr([(x+rt*1.0*c, y+rt*1.0*s, z1+hc*.55), (x+rt*1.5*c, y+rt*1.5*s, z1+hc*.86), (x+rt*1.86*c, y+rt*1.86*s, z1+hc*.80), (x+rt*1.70*c, y+rt*1.70*s, z1+hc*.68)], [rt*.12, rt*.14, rt*.16, rt*.06], cap, 5, F_(3, 2))
# ------------------------------------------------------------------ l'obélisque
SIG = 'abcdefghijkl'
def signe(k, x, z, y, m='granitf'):   # les hiéroglyphes, taillés en creux (rendus par un filet d'ombre) : le soleil, l'œil, le roseau, l'eau, la chouette, le vase, l'ankh, le scarabée…
    r = .0; L_ = lambda *P: lisr([(x+a, y, z+b) for a, b in P], .021, m, 3, 2) if len(P) > 2 else tube([(x+a, y, z+b) for a, b in P], .021, m, 3, L=9); C = lambda cx, cz, q, n=8: tube([(x+cx+q*math.cos(t), y, z+cz+q*math.sin(t)) for t in np.linspace(0, 2*pi, n+1)], .020, m, 3, L=9)
    if k == 0: C(0, 0, .13); C(0, 0, .03, 5)
    elif k == 1: L_((-.19, 0), (0, .09), (.19, 0)); L_((-.19, 0), (0, -.08), (.19, 0)); C(0, 0, .05, 6)
    elif k == 2: [L_((d, -.16), (d+.03, .05), (d+.09, .16), (d, .10), (d, -.16)) for d in (-.10, .06)]
    elif k == 3: [tube([(x-.19+.063*i, y, z+q+(.035 if i % 2 else -.035)) for i in range(7)], .020, m, 3, L=9) for q in (-.08, .06)]
    elif k == 4: L_((-.08, -.16), (-.12, .04), (-.04, .15), (.08, .14), (.09, .03), (.03, -.02), (.15, -.15)); C(.02, .10, .03, 5)
    elif k == 5: L_((-.07, .15), (-.05, .06), (-.12, -.05), (-.06, -.16), (.06, -.16), (.12, -.05), (.05, .06), (.07, .15), (-.07, .15))
    elif k == 6: C(0, .09, .065, 7); L_((0, .02), (0, -.17)); L_((-.11, -.01), (.11, -.01))
    elif k == 7: L_((-.09, -.08), (-.10, .06), (0, .14), (.10, .06), (.09, -.08), (0, -.13), (-.09, -.08)); [L_((s*.10, .02), (s*.18, .08)) for s in S2]; L_((0, .12), (0, -.12))
    elif k == 8: L_((-.18, -.10), (.18, -.10)); L_((-.18, .03), (.18, .03)); [L_((d, -.10), (d, .03)) for d in (-.12, 0, .12)]
    elif k == 9: L_((-.17, -.14), (-.05, -.14), (-.05, .02), (.05, .10), (.17, .05)); L_((-.05, .02), (-.16, .13))
    elif k == 10: L_((-.16, .12), (.16, .12), (.16, -.12), (-.16, -.12), (-.16, .12)); L_((0, .02), (0, -.12))
    else: L_((-.15, -.13), (-.02, -.12), (.10, .02), (.12, .14), (.17, .10)); L_((-.02, -.12), (-.08, .06), (-.15, .10))
def obelisque():
    G.objet(N('obel')); R_o = np.random.default_rng(1836); zb = 9.4; H = 20.4
    for k in range(3): boite_(*(lambda q: (-q, q, -q, q))(4.2-.62*k), .02+.32*k, .02+.32*(k+1), 'socle', .03, 2)
    tour(RECT(2.0, 2.0), [(.42, .98), (.42, 1.45), (.30, 1.62), (.12, 1.80), (0, 1.90)], 'socle'); tour(RECT(2.0, 2.0), [(0, 1.90), (0, 7.6), (.10, 7.66), (.14, 7.84), (.34, 8.02), (.40, 8.22), (.40, 8.44), (.10, 8.60)], 'socle'); boite_(-1.95, 1.95, -1.95, 1.95, 8.55, 9.4, 'socle', .06, 2)
    tour(RECT(1.32, 1.32), [(0, 9.38), (.10, 9.40), (.10, 9.52)], 'orf', L=9)
    w = lambda t: 1.22-.42*t   # le fût de granit rose, qui s'amincit ; le pyramidion doré
    C = [[(s0*w(t), s1*w(t), zb+H*t) for t in np.linspace(0, 1, 2 if LOIN else 9)] for s0, s1 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for i in range(4): n = ((0, -1, 0), (1, 0, 0), (0, 1, 0), (-1, 0, 0))[i]; nappe([C[i], C[(i+1) % 4]], 'granit', vers=n, L=1.4)
    P0 = [(s0*w(1)*1.03, s1*w(1)*1.03, zb+H) for s0, s1 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; ap = (0, 0, zb+H+3.0); [G.add([P0[i], P0[(i+1) % 4], ap], [np.array([[0, 1, 2]])], 'dore', L=9) for i in range(4)]; G.add(P0, [np.arange(4)[::-1][None]], 'orf', L=9)
    for f in range(4):   # trois colonnes de hiéroglyphes par face, les cartouches de Ramsès ; en bas, les offrandes au dieu Amon
        with G.at(0, 0, 0, rz=f*pi/2):
            if not LOIN:
                for c in (-1, 0, 1):
                    X = lambda z: c*w((z-zb)/H)*.62; Y = lambda z: -w((z-zb)/H)-.004
                    for s in S2: tube([(X(z)+s*w((z-zb)/H)*.27, Y(z), z) for z in (zb+3.3, zb+H-.5)], .018, 'granitf', 3, L=9)
                    z = zb+3.7; k0 = int(R_o.integers(99))
                    while z < zb+H-.8:
                        t = (z-zb)/H; e = w(t)/1.22
                        with G.at(X(z), Y(z), z, sc=e*1.25):
                            if k0 % 9 == 4: tube([(.17*math.cos(a)*1., 0, .28+.44*math.sin(a)) for a in np.linspace(0, 2*pi, 15)], .024, 'granitf', 3, L=9); [signe(int(R_o.integers(12)), 0, q, 0) for q in (.08, .42)]; tube([(-.2, 0, -.19), (.2, 0, -.19)], .024, 'granitf', 3, L=9); dz = 1.30
                            elif MOB and k0 % 2: dz = .46
                            else: signe(int(R_o.integers(12)), 0, 0, 0); dz = .46
                        z += dz*e*1.02; k0 += 1
                for s in S2: lisr([(s*.30, -w(.1)-.01, zb+.5), (s*.28, -w(.1)-.02, zb+1.2), (s*.34, -w(.1)-.02, zb+1.9), (s*.30, -w(.1)-.01, zb+2.3)], [.05, .10, .13, .07], 'granitf', 5, 3); boule(s*.30, -w(.1), zb+2.5, .11, 'granitf', (1, .4, 1.1), 7, 5); lisr([(s*.32, -w(.1)-.02, zb+1.9), (s*.12, -w(.1)-.03, zb+1.75), (s*.02, -w(.1)-.02, zb+1.95)], [.05, .04, .03], 'granitf', 5, 2)
            with G.at(0, -2.005, 0):   # les dessins d'or du piédestal : l'abattage, le transport et l'érection, les cabestans
                q = lambda *P: tube([(x, -.004, z) for x, z in P], .022, 'dore', 3, L=9)
                q((-1.75, 2.15), (1.75, 2.15), (1.75, 7.35), (-1.75, 7.35), (-1.75, 2.15))
                if not LOIN:
                    if f % 2 == 0:
                        q((-1.4, 2.9), (1.4, 2.9)); q((-1.1, 3.0), (.9, 6.3)); q((-.92, 2.95), (1.08, 6.22)); q((.9, 6.3), (1.2, 6.55), (1.08, 6.22)); [q((.3+.1*i, 2.9), (1.05-.05*i, 6.2-.5*i)) for i in range(5)]; [q((-1.35+.28*i, 2.9), (-1.35+.28*i, 3.35), (-1.2+.28*i, 3.35), (-1.2+.28*i, 2.9)) for i in range(3)]; q((-1.4, 4.4), (.2, 6.9)); q((-1.4, 4.4), (-1.4, 2.9)); [q((-1.4, 4.4), (-1.4+.5*i, 2.9)) for i in (1, 2)]
                    else:
                        for r in range(9): L_ = 2.6-(r % 3)*.35; q(*[(x, 6.6-r*.44+.02*(j % 2)) for j, x in enumerate(np.linspace(-L_/2, L_/2, 2))]); [tube([(x-.05, -.004, 6.68-r*.44), (x+.04, -.004, 6.78-r*.44)], .020, 'dore', 3, L=9) for x in np.arange(-L_/2+.1, L_/2, .19)]
# ------------------------------------------------------------------ les fontaines
def triton(k):   # assis sur sa proue, le poisson dans les bras qui crache l'eau (k : homme ou femme)
    def f(g):
        f = Fig(g, (0, .10, 0), 1.); fe = k % 2; homme(f, dict(b=(0, .12, .62), t=(0, .02, 1.02), h=(.02, -.06, 1.34), gd=(.24, -.34, .66), pd=(.20, -.42, .20), gg=(-.24, -.34, .62), pg=(-.22, -.44, .16), cd=(.34, -.16, .88), md=(.14, -.42, .98), cg=(-.34, -.16, .84), mg=(-.14, -.42, .92)), femme=fe, barbe=1-fe, tt=(.1, -1, .05), lon=.5)
        g.meche([(.04, -.30, .72), (.02, -.44, .92), (0, -.62, 1.12), (0, -.80, 1.24)], [.07, .13, .12, .07], .03, 6); g.meche([(.04, -.30, .72), (.10, -.18, .52), (.24, -.16, .40)], [.06, .04, .07], .02, 4); [g.ell((s*.07, -.74, 1.26), (.02, .02, .02), .004) for s in S2]; g.ell((0, -.84, 1.26), (.05, .05, .035), .008, True)
        echarpe(f, [(.20, .10, .66), (0, -.10, .72), (-.22, -.10, .64), (-.30, .12, .40), (-.34, .20, .10)], .040, 4, .05); [f.M([(s*.16, .22, .55), (s*.36, .38, .34), (s*.30, .52, .12), (s*.52, .62, .18)], [.12, .10, .06, .02], .03, 6) for s in S2]
        for i in range(7): a = i*.9; f.M([(.08*math.cos(a), .02+.05*math.sin(a), 1.46), (.13*math.cos(a), .02+.08*math.sin(a), 1.54)], [.02, .012], .008, 2)
    return f
def fleuve(k):   # les grandes figures assises autour du pied (le Rhin, le Rhône, les moissons ; l'Océan, la Méditerranée, les pêches)
    def f(g):
        f = Fig(g, (0, 0, 0), 1.); fe = k % 2; homme(f, dict(b=(0, .10, .66), t=(0, .04, 1.08), h=(.03*(k-1), -.02, 1.42), gd=(.18, -.36, .70), pd=(.18, -.34, .10), gg=(-.18, -.34, .62), pg=(-.24, -.22, .08), cd=(.38, -.02, .92), md=(.44, -.24, 1.06), cg=(-.36, .02, .88), mg=(-.28, -.26, .78)), femme=fe, barbe=1-fe, tt=(.2, -1, 0), lon=.6)
        for i in range(12): a = i/12*pi+pi; f.M([(.18*math.cos(a), -.10+.08*math.sin(a), .74), (.24*math.cos(a), -.36+.10*math.sin(a), .64), (.27*math.cos(a), -.42+.12*math.sin(a), .30), (.30*math.cos(a), -.40+.16*math.sin(a), .03)], [.04, .05, .045, .03], .012, 5)
        f.C((.46, -.28, .06), (.46, -.26, 1.62), .022, .020, .01); fe and [f.M([(.46, -.26, 1.5), (.46+.12*math.cos(a), -.26+.1*math.sin(a), 1.72)], [.03, .012], .01, 3) for a in np.arange(6)]; fe or [f.M([(.46, -.26, 1.56), (.46+d, -.26, 1.62), (.46+d*1.1, -.26, 1.80)], [.02, .02, .008], .01, 3) for d in (-.11, 0, .11)]; f.C((-.34, -.30, .62), (-.40, -.16, .40), .12, .09, .02)
    return f
def genie(g): f = Fig(g); homme(f, dict(gd=(.12, -.10, .52), cd=(.28, .02, 1.56), md=(.18, -.02, 1.86), cg=(-.28, .02, 1.56), mg=(-.18, -.02, 1.86)), femme=1, lon=.4); jupe(f, (0, 0, .98), .04, .20, .17, n=16); aile(f, (.05, .08, 1.36), 1, .42, .18, .06, 5, 2); aile(f, (-.05, .08, 1.36), -1, .42, .18, .06, 5, 2)
def cygne(x, y, z, a, h, m): 
    with G.at(x, y, z, rz=a): boule(0, 0, h*.30, h*.34, m, (.8, 1.35, .75), F3(9, 6, 4), F3(6, 4, 3)); lisr([(0, -h*.36, h*.34), (0, -h*.62, h*.70), (0, -h*.46, h*1.02), (0, -h*.70, h*.98)], [h*.12, h*.075, h*.075, h*.03], m, F3(6, 4, 3), F3(4, 2, 1))
def vasque(r, z0, z1, rp, m='bz'):   # la vasque de fonte : la coupe à godrons, la rive d'or, les mufles qui versent
    n = F3(56, 32, 14); H = z1-z0; lathe(0, 0, z0, [(rp, 0), (rp*1.3, H*.10), (r*.55, H*.30), (r*.85, H*.62), (r*.97, H*.86), (r*1.0, H*.92), (r*1.04, H*.94), (r*1.05, H*1.03), (r*.98, H*1.05), (r*.94, H*.90), (r*.5, H*.72)], m, n, L=9)
    lathe(0, 0, z0, [(r*1.045, H*.935), (r*1.065, H*.96), (r*1.065, H*1.02), (r*1.045, H*1.045)], 'dore', n, L=9)
    if LOIN: return
    k = round(r*F_(9, 5)); [lisr([(rp*1.3*math.cos(a), rp*1.3*math.sin(a), z0+H*.06), (r*.55*math.cos(a), r*.55*math.sin(a), z0+H*.27), (r*.86*math.cos(a), r*.86*math.sin(a), z0+H*.60)], [r*.012, r*.028, r*.040], 'bz2', 4, 2) for a in np.arange(k)*2*pi/k]
    k = round(r*F_(3.4, 2.4)); [(boule(r*1.07*math.cos(a), r*1.07*math.sin(a), z0+H*.90, r*.045+.05, 'dore', nu=F_(8, 5), nv=F_(6, 4)), [boule((r*1.07)*math.cos(a+s*.03), (r*1.07)*math.sin(a+s*.03), z0+H*.99, r*.016+.02, 'dore', nu=5, nv=3) for s in S2]) for a in np.arange(k)*2*pi/k]
def fontaine():
    G.objet(N('font')); R0 = 12.05; n = F3(72, 44, 20)
    lathe(0, 0, 0, [(R0+.62, 0), (R0+.62, .22), (R0+.44, .30), (R0+.40, .66), (R0+.52, .74), (R0+.58, .86), (R0+.50, 1.0), (R0-.10, 1.02), (R0-.16, .92), (R0-.14, .30)], 'pt', n, L=9); [bx(-.42, .42, -R0-.70, -R0+.16, 0, 1.12, 'pt', .03) if False else None for _ in ()]
    for a in np.arange(12)*pi/6:
        with G.at(0, 0, 0, rz=a): boite_(-.44, .44, -R0-.72, -R0+.18, 0, 1.12, 'pt', .03); boite_(-.50, .50, -R0-.78, -R0+.24, 1.12, 1.26, 'ps', .04); LOIN or profil([(-.30, .28), (.30, .28), (.30, .92), (-.30, .92)], [(0, R0+.72), (0, R0+.75), (.04, R0+.75), (.07, R0+.72)], 'ps', L=9)
    for i in range(6):   # tritons et néréides, sur leurs proues, tournés vers la vasque
        a = (i+.5)*pi/3
        with G.at(7.2*math.cos(a), 7.2*math.sin(a), 0, rz=a-pi/2): lisr([(0, 1.0, .35), (0, .2, .85), (0, -.9, .80), (0, -1.45, 1.05), (0, -1.40, 1.45), (0, -1.15, 1.40)], [.40, .62, .46, .20, .13, .05], 'bzf', F3(10, 7, 4), F3(4, 2, 1)); LOIN or [volute(s*.42, -.55, .92, .20, s, 'dore', .05, 'yz') for s in S2]; statue(f'trit{i % 2}', ((-.70, -1.05, -.02), (.75, .90, 1.75)), .017, 7000, triton(i), 'bz2', 1100, 0, -.12, 1.0, 1.18)
        with G.at(7.2*math.cos(a), 7.2*math.sin(a), 0, rz=a-pi/2): LOIN or boule(0, -1.16, 2.50, .07, 'dore', nu=7, nv=5)
    lathe(0, 0, .4, [(2.75, 0), (2.75, .35), (2.55, .45), (2.45, .60), (1.35, .72), (1.20, 1.0), (1.10, 2.4), (1.30, 2.9), (1.55, 3.2)], 'pt', F3(36, 20, 10), L=9)
    for i in range(6):   # les six grandes figures, sous la vasque ; entre elles, les cygnes et les dauphins
        a = i*pi/3+.2
        with G.at(1.62*math.cos(a), 1.62*math.sin(a), 0, rz=a+pi/2): statue(f'fleu{i % 4}', ((-.62, -.75, -.02), (.70, .55, 1.95)), .018, 6500, fleuve(i % 4), 'bz', 1000, 0, 0, 1.0, 1.50)
        b = a+pi/6; cygne(2.62*math.cos(b), 2.62*math.sin(b), 1.0, b+pi/2, .75, 'dore')
    vasque(4.8, 3.6, 5.28, 1.3); lathe(0, 0, 4.7, [(.95, 0), (.95, .25), (.60, .45), (.42, .9), (.38, 1.9), (.60, 2.4), (.95, 2.85)], 'bzf', F3(24, 14, 8), L=9)
    for i in range(4):
        a = i*pi/2+.5
        with G.at(.78*math.cos(a), .78*math.sin(a), 0, rz=a+pi/2): statue('genie', ((-.62, -.35, -.02), (.62, .40, 2.1)), .018, 4500, genie, 'bz2', 900, 0, 0, 5.05, 1.20)
    vasque(2.55, 7.3, 8.42, .7); lathe(0, 0, 8.1, [(.55, 0), (.50, .5), (.30, .75), (.42, 1.0), (.62, 1.12), (.62, 1.22), (.30, 1.28), (.22, 1.55), (.34, 1.72), (.10, 1.86), (0, 1.9)], 'dore', F3(20, 12, 7), L=9); feuilles_c(0, 0, 8.55, .34, .55, 10, 'dore')
def feuilles_c(x, y, z, r, h, n, m):
    LOIN or [lisr([(x+r*math.cos(a), y+r*math.sin(a), z), (x+r*1.2*math.cos(a), y+r*1.2*math.sin(a), z+h*.6), (x+r*1.7*math.cos(a), y+r*1.7*math.sin(a), z+h)], [h*.08, h*.14, h*.03], m, 4, 2) for a in np.arange(n)*2*pi/n]
# ------------------------------------------------------------------ les palais de Gabriel
PB, HR_, HC_, HE_, HB_ = 38/11, 7.5, 11., 2.4, 1.4
def entable(x0, x1, z, bouts=False, y=0):
    with G.at(0, y, 0):
        moulure(x0, x1, [(0, z), (.12, z), (.12, z+.32), (.20, z+.34), (.20, z+.70), (.32, z+.80), (.14, z+.86), (.14, z+1.40), (.30, z+1.48), (.30, z+1.66), (1.02, z+1.74), (1.05, z+2.02), (1.28, z+2.26), (1.28, z+2.36), (.1, z+2.44)] if not LOIN else [(0, z), (.2, z+.4), (.14, z+1.4), (1.02, z+1.74), (1.28, z+2.3), (.1, z+2.44)], 'pt', bouts, 9)
        if not LOIN: k = round((x1-x0)/.62); [boite_(x0+(i+.27)*(x1-x0)/k, x0+(i+.73)*(x1-x0)/k, -.96, -.28, z+1.50, z+1.72, 'pt', .02, 9) for i in range(k)]; k = round((x1-x0)/.31); [boule(x0+(i+.5)*(x1-x0)/k, -.24, z+1.42, .10, 'ps', (.8, .6, 1.1), 4, 3) for i in range(k)]
def arcade_rez(x0, x1, cx, w, hs):   # le rez-de-chaussée à arcades et bossages
    mur_arc(x0, x1, 0, HR_-.6, cx, w, hs, 'p', .9, n=(17, 11, 7)); hz = np.arange(.62, HR_-.7, .62)
    if not LOIN:
        for z in hz:
            u = w if z < hs else (math.sqrt(max(0, w*w-(z-hs)**2)) if z < hs+w else 0); e = .32
            for a, b in (((x0, cx-u-e*0), (cx+u, x1)) if u > 0 else ((x0, x1),)): b-a > .05 and boite_(a, b, -.004, .03, z-.035, z+.035, 'po', 0, 9) if False else (b-a > .05 and nappe([[(x, -.003, z+q) for x in (a, b)] for q in (-.03, .03)], 'po', vers=(0, -1, 0), L=9))
        archivolte(cx, w, hs, hs, [(0, 0), (0, .07), (.26, .10), (.30, 0)], 'pt', n=(17, 11, 7)); bx(cx-.22, cx+.22, -.24, .05, hs+w-.08, hs+w+.62, 'ps', .03); acanthe(cx, -.24, hs+w+.55, .5, .36, 'ps', pend=1)
    A = arcade(cx, w, hs, F3(13, 9, 7)); G.add([(x, .85, z) for x, z in [(cx+w, 0)]+A+[(cx-w, 0)]], [np.arange(len(A)+2)[None]], 'vitre', L=9)
    if not LOIN: [bx(cx+q-.03, cx+q+.03, .78, .86, 0, hs+(w*.8 if abs(q) < .1 else 0), 'bois', .008, L=9) for q in (-w*.5, 0, w*.5)]; [bx(cx-w, cx+w, .78, .86, z-.04, z+.04, 'bois', .008, L=9) for z in (.1, 1.1, hs)]
    moulure(x0, x1, [(0, HR_-.62), (.14, HR_-.56), (.14, HR_-.30), (.34, HR_-.16), (.38, HR_), (0, HR_+.04)], 'pt', False, 9)
def fenetre_p(cx, y, z, w, h, fr=0):
    with G.at(0, y, 0):
        nappe([[(cx+s*w, -.004, z+q) for s in S2] for q in (0, h)], 'vitre', vers=(0, -1, 0), L=9); profil([(cx-w, z), (cx+w, z), (cx+w, z+h), (cx-w, z+h)], [(0, 0), (0, .10), (.12, .14), (.24, .12), (.28, 0)], 'pt', L=9)
        if LOIN: return
        [bx(cx+q-.035, cx+q+.035, -.05, .0, z, z+h, 'blanc', .008, L=9) for q in (-w+.03, 0, w-.03)]; [bx(cx-w, cx+w, -.045, 0, z+h*t-.025, z+h*t+.025, 'blanc', .005, L=9) for t in (.02, .25, .5, .75, .98)]
        if fr: moulure(cx-w-.42, cx+w+.42, [(0, z+h+.30), (.14, z+h+.36), (.42, z+h+.52), (.46, z+h+.64), (0, z+h+.68)], 'pt', True, 9); [console(cx+s*(w+.30), z+h+.34, .55, .34, .2) if False else volute(cx+s*(w+.30), -.14, z+h+.10, .16, s, 'ps', .06) for s in S2]; acanthe(cx, -.10, z+h+.02, .32, .40, 'ps')
def palais():
    p = PB; z = HR_
    G.objet(N('pa_b')); arcade_rez(-p/2, p/2, 0, 1.12, 3.9); y1 = 3.0   # une travée de la colonnade
    nappe([[(x, y, z) for x in (-p/2, p/2)] for y in (0, y1)], 'po', vers=(0, 0, 1)); nappe([[(x, y1, q) for x in (-p/2, p/2)] for q in (z, z+HC_)], 'p', vers=(0, -1, 0)); nappe([[(x, y, z+HC_) for x in (-p/2, p/2)] for y in (0, y1)], 'pt', vers=(0, 0, -1)); LOIN or profil([(-p/2+.45, 0), (p/2-.45, 0), (p/2-.45, y1-.6), (-p/2+.45, y1-.6)], [(0, 0)]*2, 'pt', L=9) if False else None
    fenetre_p(0, y1, z+.9, .78, 4.3, 1); fenetre_p(0, y1, z+7.3, .72, 2.2); LOIN or [lisr([(s*.75, y1-.06, z+6.75), (s*.35, y1-.16, z+6.45), (0, y1-.12, z+6.42)], [.05, .10, .10], 'ps', 5, 3) for s in S2]
    balustrade_(-p/2+.45, p/2-.45, -.02, z, 1.15, 'pt', .36, .15); colonne(-p/2, .30, z, HC_, .48); entable(-p/2, p/2, z+HC_, y=-.18); balustrade_(-p/2, p/2, -.05, z+HC_+HE_+.02, HB_, 'pt', .40, .16)
    G.objet(N('pa_c')); colonne(0, .30, z, HC_, .48)   # la colonne qui ferme le rang
    G.objet(N('pa_p')); w = 6.0   # le pavillon : trois arcades, quatre colonnes, le fronton sculpté, les trophées
    [arcade_rez(x-2., x+2., x, 1.12, 3.9) for x in (-4, 0, 4)]; nappe([[(x, .5, q) for x in np.linspace(-w, w, 7)] for q in (z, z+HC_)], 'p', vers=(0, -1, 0)); [nappe([[(s*w, y, q) for y in (0, .5)] for q in (z, z+HC_)], 'p', vers=(s, 0, 0)) for s in S2]; nappe([[(x, y, z) for x in (-w, w)] for y in (-.4, .5)], 'po', vers=(0, 0, 1))
    for x in (-3.6, 0, 3.6): fenetre_p(x, .5, z+.9, .82, 4.3, 1); fenetre_p(x, .5, z+7.3, .76, 2.2)
    for x in (-5.35, -1.85, 1.85, 5.35): boite_(x-.72, x+.72, -.78, .5, z, z+1.1, 'pt', .03); colonne(x, -.05, z+1.1, HC_-1.1, .46)
    [balustrade_(a, b, -.05, z, 1.1, 'pt', .36, .14) for a, b in ((-4.6, -2.6), (-1.1, 1.1), (2.6, 4.6))]; entable(-w-.1, w+.1, z+HC_, True, -.55); zf = z+HC_+HE_
    q = 3.0; Q = [(-w-1.3, zf), (w+1.3, zf), (0, zf+q)]; G.add([(-w-.3, -.55, zf+.02), (w+.3, -.55, zf+.02), (0, -.55, zf+q-.35)], [np.array([[0, 1, 2]])], 'pf', L=9)
    for s in S2:
        a = math.atan2(q, w+1.3); l = math.hypot(q, w+1.3)
        with G.at(s*(w+1.3), -.55, zf, rz=0 if s < 0 else 0, ry=0): nappe([[(-s*t*(w+1.3)+0, -e, t*q+d) for t in (0, 1)] for e, d in ((0, -.30), (.35, -.26), (.35, -.02), (1.05, .06), (1.25, .36), (0, .42), (-3.4, .42))], 'pt', vers=(0, -1, .2), L=9)
    statue('relP', ((-3.1, -.75, -.02), (3.1, .25, 1.75)), .030, 6500, tympan, 'ps', 260, 0, -.60, zf+.10, 1.42, ec=.6)
    LOIN or [(lathe(s*(w+.4), -.7, zf+.45, [(.55, 0), (.55, .25), (.22, .35), (.60, .75), (.62, 1.05), (.35, 1.35), (.42, 1.45), (.10, 1.7), (0, 1.75)], 'ps', F_(14, 8), L=9)) for s in S2]
    nappe([[(x, y, zf+.02) for x in (-w-.2, w+.2)] for y in (-.6, 3.)], 'po', vers=(0, 0, 1))
def tympan(g):
    f = Fig(g, (0, -.10, 0), .95); homme(f, dict(b=(0, .05, .50), t=(0, -.02, .92), h=(0, -.10, 1.24), gd=(.24, -.30, .56), pd=(.22, -.24, .06), gg=(-.24, -.30, .54), pg=(-.22, -.24, .06), cd=(.42, -.10, .98), md=(.66, -.16, 1.18), cg=(-.38, -.10, .84), mg=(-.56, -.24, .74)), femme=1, lon=.5); jupe(f, (0, 0, .52), .04, .36, .30, (0, -.1), 16)
    for s in S2:
        f = Fig(g, (s*1.15, -.05, 0), .85, 0, s); homme(f, dict(b=(0, 0, .24), t=(-.22, -.02, .56), h=(-.34, -.08, .86), gd=(.34, -.14, .42), pd=(.66, -.10, .08), gg=(.40, -.04, .20), pg=(.86, -.04, .08), cd=(-.10, -.14, .32), md=(.06, -.26, .22), cg=(-.52, -.08, .42), mg=(-.66, -.18, .20)), barbe=s > 0, femme=s < 0); echarpe(f, [(-.2, -.1, .36), (.1, -.14, .34), (.40, -.18, .40), (.7, -.12, .14)], .05, 4, .05)
        for i in range(9): t = i/8; g.meche([(s*(1.7+1.2*t), .02, .02), (s*(1.75+1.2*t+.1*math.sin(i*2)), -.10, .55*(1-t*.75)), (s*(1.85+1.15*t), -.06, .75*(1-t*.8))], [.05, .07, .02], .02, 3)
        g.ell((s*1.95, -.10, .24), (.22, .08, .24), .02); g.ell((s*2.4, -.10, .16), (.14, .08, .16), .02)
# ------------------------------------------------------------------ les villes de France, les chevaux de Marly
def ville(k):
    def f(g):
        f = Fig(g); m = k % 2; homme(f, dict(b=(0, .10, .66), t=(0, .02, 1.10), h=(.02, -.03, 1.44), gd=(.20, -.34, .70), pd=(.20, -.40, .10), gg=(-.20, -.32, .68), pg=(-.22, -.26, .08), cd=(.40, -.04, .96), md=(.46, -.26, 1.12 if m else .84), cg=(-.38, .0, .90), mg=(-.34, -.30, .76)), femme=1, lon=.7, tt=(.25 if m else -.3, -1, 0))
        for i in range(18): a = i/18*pi+pi; w = .5+.5*math.sin(i*2.4); f.M([(.19*math.cos(a), -.04+.09*math.sin(a), .78), (.29*math.cos(a), -.32+.12*math.sin(a), .70-.03*w), (.31*math.cos(a), -.42+.13*math.sin(a), .36), (.36*math.cos(a), -.40+.20*math.sin(a), .03)], [.035, .045+.012*w, .040+.014*w, .035], .010, 5)
        echarpe(f, [(.18, -.06, 1.24), (0, -.14, 1.04), (-.20, -.06, .84), (-.30, .10, .66)], .038, 4, .05); [f.M([(.09*math.cos(a), -.01+.10*math.sin(a), 1.58), (.10*math.cos(a), -.01+.11*math.sin(a), 1.665)], .024, .006, 2) for a in np.arange(8)*pi/4]; f.C((0, -.01, 1.55), (0, -.01, 1.61), .100, .104, .01)   # la couronne murale
        (f.C((.48, -.30, .10), (.48, -.28, 2.0), .020, .018, .008), f.C((.48, -.28, 1.95), (.48, -.28, 2.12), .05, .01, .01)) if m else f.M([(.44, -.30, .80), (.52, -.44, .72), (.70, -.46, .84), (.72, -.40, 1.02)], [.11, .09, .06, .02], .02, 5); f.E((-.36, -.34, .56), (.09, .16, .20), .03)
    return f
def marly(g):   # le cheval cabré retenu par son palefrenier (Guillaume Coustou)
    cheval_(Fig(g, (0, .25, .22), 1.), .52, .35); f = Fig(g, (.62, -.62, .10), 1.0, .5); homme(f, dict(b=(0, .10, .92), t=(-.06, .16, 1.32), h=(-.12, .10, 1.64), gd=(.20, -.18, .60), pd=(.32, -.30, .10), gg=(-.18, .22, .48), pg=(-.26, .52, .08), cd=(.16, -.02, 1.66), md=(-.12, -.10, 1.94), cg=(-.38, -.02, 1.44), mg=(-.46, -.22, 1.72)), tt=(-.6, -.6, .5)); jupe(f, (0, .10, .94), .60, .20, .18, n=12, haut=0)
    [g.ell((R_m.uniform(-.55, .55), R_m.uniform(-.5, 1.1), R_m.uniform(0, .30)), (R_m.uniform(.2, .36),)*3, .08) for _ in range(16)]; [g.meche([(R_m.uniform(-.4, .4), .6+R_m.uniform(-.3, .3), .2), (R_m.uniform(-.4, .4), .7, .7), (R_m.uniform(-.3, .3), .8, 1.0)], [.08, .06, .02], .02, 4) for _ in range(6)]
R_m = np.random.default_rng(1745)
def statues_():
    for k in range(4):   # quatre poses pour les huit guérites
        G.objet(N(f'm_ville{k}')); a, b = 1.55, 1.75; tour(RECT(a, b), [(.22, 0), (.22, .40), (.10, .55), (0, .62), (0, 3.0), (.08, 3.06), (.12, 3.22), (.42, 3.34), (.48, 3.62), (.30, 3.72), (.10, 3.80)], 'pt'); boite_(-1.3, 1.3, -1.5, 1.5, 3.7, 4.25, 'pt', .05)
        for r in range(4):
            with G.at(0, 0, 0, rz=r*pi/2): d = b if r % 2 == 0 else a; e = (a if r % 2 == 0 else b)-.38; profil([(-e, .95), (e, .95), (e, 2.75), (-e, 2.75)], [(0, d), (0, d+.05), (.07, d+.06), (.13, d)], 'ps', L=9); LOIN or (lisr([(-e*.8, -d-.03, 2.45), (-e*.4, -d-.10, 2.15), (0, -d-.08, 2.05), (e*.4, -d-.10, 2.15), (e*.8, -d-.03, 2.45)], [.04, .11, .13, .11, .04], 'ps', 6, 4))
        statue(f'ville{k}', ((-.62, -.72, -.02), (.80, .50, 2.15)), .0175, 9000, ville(k), 'ps', 1400, 0, .15, 4.22, 1.75)
    for s in S2:
        G.objet(N('m_marlyg' if s < 0 else 'm_marlyd')); a, b = 1.15, 1.85; tour(RECT(a, b), [(.30, 0), (.30, .45), (.12, .62), (0, .70), (0, 2.9), (.10, 2.96), (.14, 3.10), (.36, 3.22), (.40, 3.42), (.05, 3.52)], 'pt'); G.add([(x, y, 3.5) for x, y in RECT(a+.1, b+.1)], [np.arange(4)[None]], 'pt', L=9); [(lambda d, e: profil([(-e, 1.0), (e, 1.0), (e, 2.65), (-e, 2.65)], [(0, d), (0, d+.05), (.07, d+.06), (.13, d)], 'ps', L=9))(b, a-.3)]
        statue('marly', ((-1.05, -1.55, -.10), (1.15, 1.55, 3.1)), .021, 16000, marly, 'marbre', 1500, 0, .10, 3.46, 1.28, mir=s)
# ------------------------------------------------------------------ les bords : la balustrade des quais, la grille des Tuileries, celle de l'obélisque
def lance(x, y, h, z=0, m='noir', r=.016, d='dore'): tube([(x, y, z), (x, y, z+h)], r, m, F3(6, 4, 3), L=9); boule(x, y, z+h+.05, r*2.4, d, (1, 1, 2.8), F3(6, 5, 4), F3(5, 3, 2))
def bords():
    G.objet(N('m_balq')); balustrade_(-1.7, 1.7, 0, 0, 1.12, 'pt', .30, .20); boite_(-2.0, -1.7, -.28, .28, 0, 1.18, 'pt', .03); boite_(1.7, 2.0, -.28, .28, 0, 1.18, 'pt', .03)
    G.objet(N('m_gri')); [lance(-.94+.156*i, 0, 1.22 if i % 2 else 1.12) for i in range(13 if not LOIN else 7)]; [bx(-1., 1., -.018, .018, z, z+.035, 'noir', .004, L=9) for z in (.12, .96)]; LOIN or [tube([(-.94+.156*i+.078+.055*math.cos(t), 0, .84+.055*math.sin(t)) for t in np.linspace(0, 2*pi, 9)], .009, 'dore', 4, L=9) for i in range(12)]
    G.objet(N('m_tuil')); boite_(-2., 2., -.30, .30, 0, .75, 'pt', .03); [lance(-1.88+.15*i, 0, 2.5, .75, r=.018) for i in range(26 if not LOIN else 10)]; [bx(-2., 2., -.022, .022, z, z+.05, 'noir', .004, L=9) for z in (.95, 2.0, 2.75)]; LOIN or [volute(-1.8+.30*i, 0, 2.38, .12, 1 if i % 2 else -1, 'dore', .05, 'xz') for i in range(13)]
    G.objet(N('m_pilt')); tour(RECT(.75, .75), [(.12, 0), (.12, .5), (0, .62), (0, 4.0), (.08, 4.06), (.34, 4.30), (.38, 4.55), (.06, 4.65)], 'pt'); G.add([(x, y, 4.64) for x, y in RECT(.8, .8)], [np.arange(4)[None]], 'pt', L=9); [(lambda r: G.st)(0)]; lathe(0, 0, 4.64, [(.45, 0), (.45, .14), (.20, .28), (.55, .70), (.62, 1.05), (.40, 1.32), (.48, 1.42), (.12, 1.75), (0, 1.85)], 'ps', F3(18, 11, 6), L=9)
    G.objet(N('m_porte')); boite = [bx(s*.02 if s > 0 else -2.6, 2.6 if s > 0 else -.02, -.03, .03, z, z+.07, 'noir', .006, L=9) for s in S2 for z in (.12, 1.3, 3.6)]; [lance(-2.5+.156*i, 0, 3.7+.9*math.sin(pi*i/32), .1, r=.018) for i in range(33 if not LOIN else 1)]; LOIN or [(volute(s*(.45+.5*i), 0, 1.85, .22, s, 'dore', .05, 'xz'), volute(s*(.45+.5*i), 0, 3.1, .20, -s, 'dore', .05, 'xz')) for s in S2 for i in range(4)]; boule(0, 0, 5.0, .30, 'dore', (1.3, .4, 1), F_(10, 6), F_(7, 4)); LOIN or [lisr([(s*.2, 0, 4.9), (s*.6, 0, 5.3), (s*1.0, 0, 4.9), (s*1.4, 0, 5.05)], [.05, .06, .05, .02], 'dore', 6, 4) for s in S2]
# ------------------------------------------------------------------ la Madeleine
def madeleine():   # le temple : le podium, le grand escalier, la colonnade corinthienne tout autour, le fronton du Jugement dernier (Lemaire)
    G.objet(N('made')); W, Lg, ZP, HK = 21.5, 74., 7., 19.; [boite_(-W-.2, W+.2, -12.6+.9*k, -11.7+.9*k if k < 13 else 0, 0 if k == 0 else .5*k-.02, .5*(k+1), 'pt', .02, 4) for k in range(14)]
    [boite_(*sorted((s*(W+.2), s*(W-3.2))), -12.75, 0, 0, 5.6, 'pt', .05, 3) for s in S2]; tour(RECT(W, Lg/2, 0, Lg/2-1), [(.5, 0), (.5, .9), (.2, 1.2), (0, 1.3), (0, 6.2), (.3, 6.5), (.3, 7.), (-4, 7.)], 'p'); C_ = 1.0
    nx, ny = 8, 15; X = np.linspace(-W+1.6, W-1.6, nx); Y = np.linspace(.6, Lg-3, ny); [colonne(x, .6, ZP, HK, C_, n=14) for x in X]; [colonne(s*(W-1.6), y, ZP, HK, C_, n=12) for s in S2 for y in Y[1:]]; [colonne(x, Y[1], ZP, HK, C_, n=12) for x in X[1:-1]] if not LOIN else None
    a = W-5.2; nappe([[(x, 9.5, z) for x in np.linspace(-a, a, 12)] for z in (ZP, ZP+HK)], 'p', vers=(0, -1, 0)); [nappe([[(s*a, y, z) for y in np.linspace(9.5, Lg-3, 14)] for z in (ZP, ZP+HK)], 'p', vers=(s, 0, 0)) for s in S2]; bx(-2.6, 2.6, 9.2, 9.6, ZP, ZP+10.4, 'bzf', .05); profil([(-2.6, ZP), (2.6, ZP), (2.6, ZP+10.4), (-2.6, ZP+10.4)], [(0, -9.4), (0, -9.0), (.4, -8.9), (.8, -9.0), (.9, -9.4)], 'pt', L=9)
    LOIN or [profil([(s*1.25-.95, ZP+z), (s*1.25+.95, ZP+z), (s*1.25+.95, ZP+z+2.2), (s*1.25-.95, ZP+z+2.2)], [(0, -9.2), (0, -9.10), (.08, -9.08), (.16, -9.16)], 'bz2', L=9) for s in S2 for z in (.5, 3.0, 5.5, 8.0)]
    for s in S2:   # les niches et leurs saints, sous la colonnade
        for y in Y[1:]-(Y[1]-Y[0])/2:
            with G.at(s*a, y, 0, rz=s*pi/2): A_n = arcade(0, .95, ZP+5.6, F3(11, 8, 5), ZP+2.0); G.add([(x, -.02, z) for x, z in A_n], [np.arange(len(A_n))[None]], 'po', L=9); LOIN or archivolte(0, .95, ZP+5.6, ZP+2.0, [(0, 0), (0, .12), (.25, .16), (.3, 0)], 'pt', n=(11, 8, 5)); LOIN or statue('fr1' if int(y) % 2 else 'fr6', ((-.75, -.55, -.02), (.75, .45, 2.3)), .034, 500, saint(int(y) % 2), 'ps', 200, 0, -.22, ZP+2.0, 2.0)
    z = ZP+HK; tour(RECT(W-.55, Lg/2-1.0, 0, Lg/2-1.4), [(-.9, z), (0, z), (0, z+.7), (.10, z+.74), (.10, z+1.4), (.28, z+1.6), (.05, z+1.66), (.05, z+2.9), (.30, z+3.05), (1.3, z+3.2), (1.35, z+3.6), (1.7, z+4.0), (0, z+4.1)], 'pt'); z += 4.05; nappe([[(x, y, ZP+HK) for x in np.linspace(-W+1, W-1, 9)] for y in np.linspace(-.2, Lg-3, 9)], 'pf', vers=(0, 0, -1))
    k = round(2*W/1.15); LOIN or [boite_(-W+(i+.28)*2*W/k, -W+(i+.72)*2*W/k, -2.0, -.7, z-1.0, z-.72, 'pt', .03, 9) for i in range(k)]; LOIN or [boule(x, -.55, z-2.0, .5, 'ps', (1.6, .3, .7), 8, 5) for x in np.linspace(-W+1.6, W-1.6, 15)]
    q = 6.4; e = W+1.3; G.add([(-W+.4, -.35, z), (W-.4, -.35, z), (0, -.35, z+q-.6)], [np.array([[0, 1, 2]])], 'pf', L=9)
    for s in S2: nappe([[(s*(e-t*e), y, z+t*q+d) for t in (0, 1)] for y, d in ((-.35, -.5), (-.8, -.42), (-.8, 0), (-1.9, .12), (-2.2, .62), (-2.2, .72), (Lg-3, .72))], 'pt', vers=(0, -1, .3), L=9)
    [statue('relP', ((-3.1, -.75, -.02), (3.1, .25, 1.75)), .030, 6500, tympan, 'ps', 260, x, -.4, z+.1, h, ec=.7) for x, h in ((0, 3.1), (-9.6, 1.35), (9.6, 1.35))]; G.add([(-W, Lg-3, z), (W, Lg-3, z), (0, Lg-3, z+q)], [np.array([[0, 2, 1]])], 'p', L=9)
def saint(k):
    def f(g): f = Fig(g); homme(f, dict(cd=(.34, -.10, 1.2), md=(.22, -.30, 1.36)) if k else dict(cg=(-.32, -.08, 1.2), mg=(-.12, -.30, 1.2)), barbe=1-k, femme=k, lon=.5); jupe(f, (0, 0, .98), .03, .25, .21, n=18); cape(f, (0, .02, 1.5), .10, .34, .10)
    return f
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; Q = os.environ.get('PIECES', 'obelisque,fontaine,palais,statues_,bords,madeleine').split(','); [globals()[q]() for q in Q]
tout(False); tout(True)
if __name__ == '__main__': finition('concorde', sols=dict(pa_c=None), r_l=.10)

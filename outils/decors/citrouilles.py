# Halloween : les citrouilles évidées (la côte ronde, la chair, le couvercle découpé, la queue torse), trois visages taillés au couteau et une citrouille entière
#   python citrouilles.py <dossier> [échantillons] [leger|compte]     cN : la peau ; cN_i : la chair, éclairée du dedans par le jeu
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c, r in (('peauc', '#d9661a', .42), ('peauc2', '#b04a10', .5), ('chair', '#ffc66a', .7), ('queue', '#6d6a34', .8), ('queue2', '#4a4a24', .8), ('cire', '#f4ead0', .5), ('meche', '#1a1410', .9)): mat(n, c, rough=r)
def poly(X, Z, P):   # la distance signée à un polygone (dedans : négatif)
    d = np.full(np.broadcast(X, Z).shape, 9., 'f4'); s = np.ones(d.shape, bool)
    for (ax, az), (bx_, bz) in zip(P, P[1:]+P[:1]):
        ex, ez = bx_-ax, bz-az; wx, wz = X-ax, Z-az; t = np.clip((wx*ex+wz*ez)/(ex*ex+ez*ez), 0, 1); d = np.minimum(d, np.hypot(wx-ex*t, wz-ez*t)); c = ((Z >= az) != (Z >= bz)) & (wx*ez*np.sign(ez) < ex*wz*np.sign(ez)); s ^= c
    return np.where(s, d, -d)
def bouche(xs, haut, bas): return [(x, haut[i]) for i, x in enumerate(xs)]+[(x, bas[i]) for i, x in reversed(list(enumerate(xs)))]
MI = lambda P: [(-x, z) for x, z in P]
xs = np.linspace(-.125, .125, 11); ar = lambda x, z0, c: z0+c*(x/.125)**2
VIS = {'c1': [[(-.100, .178), (-.030, .172), (-.070, .238)], [(.100, .178), (.030, .172), (.070, .238)], [(-.018, .142), (.018, .142), (0, .172)], bouche(xs, [ar(x, .098, .050)-(.026 if i in (3, 7) else 0) for i, x in enumerate(xs)], [ar(x, .060, .078)+(.026 if i == 5 else 0) for i, x in enumerate(xs)])],
       'c2': [[(-.112, .232), (-.024, .180), (-.040, .164), (-.098, .176)], [(.112, .232), (.024, .180), (.040, .164), (.098, .176)], [(-.012, .134), (0, .152), (.012, .134)], bouche(xs, [ar(x, .100, .042)-(.022 if i % 2 else 0) for i, x in enumerate(xs)], [ar(x, .056, .076)+(.022 if i % 2 == 0 and 0 < i < 10 else 0) for i, x in enumerate(xs)])],
       'c3': [[(-.066+.034*math.cos(a), .196+.044*math.sin(a)) for a in np.linspace(0, 2*pi, 14)[:-1]], [(.066+.034*math.cos(a), .196+.044*math.sin(a)) for a in np.linspace(0, 2*pi, 14)[:-1]], [(.052*math.cos(a), .094+.048*math.sin(a)) for a in np.linspace(0, 2*pi, 16)[:-1]]], 'c0': []}
VIS = {n: [[(x*1.04, z+(.030 if n != 'c3' else .022)) for x, z in P] for P in L_] for n, L_ in VIS.items()}   # (le visage remonte : le bas de la citrouille fuit vers le sol)
def dehors(X, Y, Z, kx=1., kz=1.):
    rh = np.sqrt(X*X+Y*Y); th = np.arctan2(Y, X); c = np.abs(np.cos(th*5.5+.35*np.sin(th*2)))**.55; cr = 1-.115*(1-c)*np.clip(rh/.06, 0, 1); z = Z-.158*kz; z = z+(.034*np.exp(-(rh/.052)**2))*np.where(z > 0, 1, -1)
    return (np.sqrt((rh/(.205*kx*cr))**2+(z/(.158*kz*(.93+.07*c)))**2)-1)*.150
def citrouille(n):
    kx, kz = dict(c1=(1., 1.), c2=(1.06, .92), c3=(.88, 1.14), c0=(.95, .86))[n]; cle = n+str(MOB)
    if cle not in CP:
        g = Glaise((-.25, -.25, -.02), (.25, .25, .40), .0042 if not MOB else .0062); X, Y, Z = np.meshgrid(*g.ax, indexing='ij'); D = dehors(X, Y, Z, kx, kz); ep = .023
        if VIS[n]:
            H = np.maximum(D, -(D+ep)); H = np.maximum(H, -np.maximum(np.abs((Z-.262*kz)-.55*(np.hypot(X, Y)-.105))-.0022, Z*0-(Z-.20*kz)))   # le couvercle, coupé en biais
            for P in VIS[n]: H = np.maximum(H, -np.maximum(poly(X/kx, Z/kz, [(float(a), float(b)) for a, b in P]), Y+.02))
            D = H
        g.D = D.astype('f4'); CP[cle] = g.peau(1)
    V, F = CP[cle]; V, F = reduire(V, F, F3(11000, 3600, 500)); C = V[F].mean(1); d = dehors(C[:, 0], C[:, 1], C[:, 2], kx, kz); th = np.arctan2(C[:, 1], C[:, 0]); cr = np.abs(np.cos(th*5.5+.35*np.sin(th*2)))**.55; dd = d < -.0045
    G.objet(N(n)); G.add(V, F[~dd], 'peauc', L=9); zt = .316*kz-.034
    P = [(.0, 0, zt-.012), (.004, .002, zt+.020), (.016, .006, zt+.048), (.040, .010, zt+.066)]; lisr(P, [.034, .020, .017, .021], 'queue', F3(11, 8, 5), F3(6, 4, 2)); LOIN or [lisr([(p[0]+r*math.cos(a+i*.35), p[1]+r*math.sin(a+i*.35), p[2]) for i, (p, r) in enumerate(zip(P, (.034, .020, .017, .020)))], [.006, .0042, .0036, .0040], 'queue2', 4, 4) for a in np.arange(6)*pi/3]
    if VIS[n]: G.objet(N(n+'_i')); G.add(V, F[dd], 'chair', L=9); lathe(0, 0, .022, [(0, 0), (.026, 0), (.026, .062), (.022, .066), (0, .063)], 'cire', F3(14, 9, 6), L=9)
def tout(loin):
    global LOIN
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; [citrouille(n) for n in VIS]
tout(False); tout(True)
if __name__ == '__main__': finition('citrouilles', sols={}, r_l=.02, clair=.10, sol0=0)

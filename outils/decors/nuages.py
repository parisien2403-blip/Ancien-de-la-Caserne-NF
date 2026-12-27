# (10.596) La Tête dans les Nuages, 5 boulevard des Italiens : la grande devanture aux cadres blancs, le ciel de verre et ses lettres, le nuage lumineux autour de l'entrée ; les mascottes (un petit nuage aviateur) sont inventées ; tout est redessiné d'après des photos
#   python nuages.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade (23,36 m), -y devant (la rue), z en haut. Trois morceaux : p_nu, i_nu (ce qu'on voit derrière les vitres), lum_nu (ce qui brille)
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime.py').read().split("# ---- la façade")[0])
for n, c, k in (('nbl', '#f4f6f8', dict(refl=.12, rough=.5)), ('nb2', '#d9dfe4', {}), ('nb3', '#aab4bc', {}), ('nnr', '#121218', dict(refl=.2, rough=.4)), ('nn2', '#23232c', {}), ('nn3', '#3a3a46', {}), ('nci', '#3f8fc4', {}), ('nc2', '#5aa8d6', {}), ('nc3', '#86c3e4', {}), ('nc4', '#c4e2f2', {}), ('nli', '#c9b8ff', {}), ('nl2', '#b19cf5', {}), ('nl3', '#e6dcff', {}), ('nvi', '#6a3fd0', {}), ('nv2', '#3b2478', {}), ('nro', '#e0283c', {}), ('nr2', '#a01528', {}), ('nja', '#ffc92e', {}), ('nor', '#ff8a2a', {}), ('nve', '#35c46a', {}), ('nv3', '#1d6b62', dict(refl=.12, rough=.5)), ('nv4', '#2b8a7c', dict(refl=.12, rough=.5)), ('ntu', '#28d6e0', {}), ('nro2', '#ff4fa8', {}), ('nbu', '#2a62e0', {}), ('nb4', '#173a94', {}), ('nme', '#c3c9cf', dict(refl=.6, rough=.2)), ('nm2', '#7e868e', dict(refl=.5, rough=.3)), ('nch', '#3a2418', {}), ('ncu', '#8a5530', {}), ('npa', '#f3c9a4', {}), ('nbo', '#a8683a', {})): mat(n, c, **k)
SAN = 'LiberationSans-Bold.ttf'; ITA = 'LiberationSerif-BoldItalic.ttf'; SAI = 'LiberationSans-BoldItalic.ttf'; AFR = np.arange
NUA = ((0, .10, .30), (-.36, .02, .22), (.36, .02, .22), (-.18, .24, .23), (.20, .25, .24), (-.17, -.16, .22), (.18, -.16, .22))   # les ronds d'un nuage de 1 m de large
def nuage(cx, cz, w, y, m, ep=0, bord=None):   # un nuage à plat, son bord et son épaisseur
    k = F3(25, 17, 9)
    for e, q in ((.030, bord), (0, m)) if bord else ((0, m),):
        for i, (a, b, r) in enumerate(NUA):
            ovale(cx+a*w, cz+b*w, (r+e)*w, (r+e)*w, y-ep-(.004 if not e and bord else 0)-.0003*i, q, n=(25, 17, 9))
            if ep and (e or not bord): nappe([[(cx+a*w+(r+e)*w*math.cos(t), v, cz+b*w+(r+e)*w*math.sin(t)) for t in np.linspace(0, 2*pi, k)] for v in (y-ep, y)], q, vers=None, double=True, L=9)
def trait(P, r, y, m, n=5):   # un trait de pinceau à plat, arrondi
    O = courbe([(x, 0, z) for x, z in P], F3(n, 3, 2)); T = np.gradient(O, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; nappe([[(p[0]-t[2]*r*s, y, p[2]+t[0]*r*s) for p, t in zip(O, T)] for s in (1, -1)], m, vers=(0, -1, 0), L=9)
def insigne(cx, cz, w, y, m, tr, bord=None, ep=0):   # le nuage qui sourit et son nom
    nuage(cx, cz, w, y, m, ep, bord); y = y-ep-.010
    if not LOIN: [lettres(t, cx+a*w, y, cz+b*w, h*w, .001, tr, ITA) for t, a, b, h in (('la Tête', -.04, .19, .17), ('dans les', .05, .085, .085), ('Nuages', .02, -.10, .19))]
    trait([(cx-.17*w, cz-.20*w), (cx, cz-.29*w), (cx+.17*w, cz-.20*w)], .012*w, y, tr)
def nimbus(x, y, z, h, a=0, k=0, salut=1):   # la mascotte : un petit nuage rond, son casque d'aviateur, ses lunettes, son écharpe, ses bottes
    e = h/1.5; C = (('nor', 'nro', 'nbu'), ('nbu', 'nja', 'nro'), ('nve', 'nro2', 'nvi'))[k % 3]; q = lambda i, j, l: (F3(i, j, l))
    with G.at(x, y, z, rz=a, sc=e):
        for X, Y, Z, r in ((0, 0, .78, .36), (-.27, .02, .70, .24), (.27, .02, .70, .24), (-.14, .06, .54, .24), (.14, .06, .54, .24), (0, .16, .72, .27), (0, -.10, .60, .24)): boule(X, Y, Z, r, 'nbl', nu=q(18, 11, 7), nv=q(12, 7, 5))
        for s in S2:   # les yeux, les joues, les bottes, les gants
            boule(s*.115, -.325, .84, .075, 'nnr', (.8, .4, 1.15), nu=q(12, 8, 5), nv=q(8, 5, 3)); boule(s*.10, -.352, .875, .022, 'nbl', nu=6, nv=4); boule(s*.23, -.285, .73, .05, 'nro2', (1, .35, .7), nu=q(10, 7, 5), nv=q(6, 4, 3))
            lathe(s*.15, -.02, .0, [(.115, 0), (.12, .04), (.085, .12), (.085, .27), (.10, .28), (.10, .32), (.06, .33)], C[1], q(14, 9, 6), L=9); boule(s*.15, -.12, .06, .095, C[1], (1, 1.2, .72), nu=q(12, 8, 5), nv=q(8, 5, 3)); boule(s*.15, -.12, .02, .098, 'nn2', (1.02, 1.22, .3), nu=q(12, 8, 5), nv=4)
            up = salut and s > 0; p = [(s*.42, .0, .72), (s*.55, -.04, .86 if up else .60), (s*.57, -.08, 1.06 if up else .46)]; lisr(p, [.055, .05, .05], 'nbl', q(9, 6, 4), 4); X, Y, Z = p[-1]; boule(X, Y, Z+(.05 if up else -.04), .085, C[2], nu=q(12, 8, 5), nv=q(8, 5, 3)); boule(X-s*.07, Y-.03, Z+.02, .035, C[2], nu=7, nv=5)
        trait3 = [(-.12, -.352, .705), (-.05, -.366, .665), (.05, -.366, .665), (.12, -.352, .705)]; lisr(trait3, .013, 'nr2', q(6, 5, 3), q(5, 3, 1))
        nappe([[(math.cos(t)*.385*math.cos(f), .03+math.sin(t)*.40*math.cos(f), .86+.36*math.sin(f)) for t in np.linspace(0, 2*pi, q(29, 17, 9))] for f in np.linspace(.42, pi/2, q(9, 6, 4))], C[0], vers='dehors', L=9)   # le casque de cuir
        [boule(s*.36, .02, .93, .10, C[0], (.6, 1, 1.3), nu=q(12, 8, 5), nv=q(8, 5, 3)) for s in S2]; tube([(.385*math.cos(t), .03+.40*math.sin(t), 1.015) for t in np.linspace(0, 2*pi, q(33, 19, 10))], .022, 'nch', 5, L=9)
        for s in S2:
            with G.at(s*.125, -.325, 1.055, rx=-.35): lathe_y0(0, 0, 0, [(.105, 0), (.112, .03), (.092, .05), (.088, .035)], 'nme'); lathe_y0(0, -.034, 0, [(.090, 0), (0, .012)], 'ntu')
        tube([(.40*math.cos(t), .02+.40*math.sin(t), .50+.03*math.sin(t)) for t in np.linspace(0, 2*pi, q(29, 17, 9))], .058, C[1], q(9, 6, 4), L=9); lisr([(.22, -.33, .50), (.27, -.40, .36), (.24, -.38, .20)], [.06, .07, .075], C[1], q(9, 6, 4), 4)
# ---- la façade
A, B, ZH = -11.68, 11.68, 7.40; PX = (-11.32, -5.80, 5.80, 11.32)
def facade_n():
    for x in PX: bt(x-.36, x+.36, -.10, .40, 0, 6.95, 'nbl', .012); bt(x-.40, x+.40, -.14, 0, 0, .22, 'nb3', .01)
    bt(A, B, -.12, .40, 6.72, 7.10, 'nbl', .01); bande(A, B, [(.12, 7.08), (.20, 7.12), (.26, 7.20), (.36, 7.26), (.36, 7.36), (0, 7.42)], 'nbl'); bt(A, B, -.13, -.10, 6.80, 6.84, 'nb3')
    for a, b in ((-10.96, -6.16), (6.16, 10.96)):   # les côtés : la vitrine haute du rez-de-chaussée, la rangée de fenêtres au-dessus
        bt(a, b, -.06, .30, 3.42, 3.84, 'nbl', .01); bt(a, b, -.02, .16, .0, .12, 'nb3', .006); n = 4
        for i in range(n+1): x = a+(b-a)*i/n; bt(max(a, x-.06), min(b, x+.06), -.05, .08, .1, 3.45, 'nbl', .008)
        bt(a, b, -.03, .06, 2.62, 2.70, 'nbl', .006)
        for i in range(6): x = a+(b-a)*i/5; bt(max(a, x-.07), min(b, x+.07), -.05, .10, 3.8, 6.75, 'nbl', .008)
        for i in range(5): x = a+(b-a)*(i+.5)/5; w = (b-a)/5; [bt(*sorted((x+s*(w/2-.07), x+s*(w/2-.11))), .0, .05, 3.95, 6.6, 'nb2') for s in S2]; [bt(x-w/2+.07, x+w/2-.07, .0, .05, z, z+.04, 'nb2') for z in (3.95, 5.75, 6.56)]
    # le grand ciel de verre, au milieu : les vitres, leurs joints
    bt(-5.44, 5.44, -.06, .30, 3.30, 3.62, 'nbl', .01); bt(-5.44, 5.44, -.05, .10, 6.60, 6.74, 'nbl', .008)
    X = [-5.44, -3.30, -1.10, 1.10, 3.30, 5.44]; [bt(x-.05, x+.05, -.05, .10, .02, 3.32, 'nbl', .008) for x in X if abs(x) > 1.2]; [bt(*sorted((s*1.10, s*1.24)), -.05, .10, .02, 3.32, 'nbl', .008) for s in S2]
    [bt(a, b, -.03, .07, 2.62, 2.70, 'nbl', .006) for a, b in zip(X, X[1:])]; [bt(a, b, -.03, .07, .02, .14, 'nb3', .006) for a, b in zip(X, X[1:]) if a != -1.10]
    bt(-1.10, 1.10, -.12, .30, 0, .02, 'nm2', .004)   # les portes coulissantes, ouvertes au milieu
    for s in S2: [bt(*sorted((s*q, s*(q+.05))), .02, .06, .03, 2.62, 'nme', .004) for q in (.52, 1.05)]; bt(*sorted((s*.52, s*1.10)), .02, .06, .03, .12, 'nme', .004); LOIN or bt(*sorted((s*.55, s*.58)), -.03, .02, .9, 1.4, 'nme', .004)
    if not LOIN:   # les horaires, peints sur la vitre
        for i, t in enumerate(('OUVERT TOUS LES JOURS', 'Lundi – Jeudi   11h – 0h30', 'Vendredi   11h – 2h', 'Samedi   10h – 2h', 'Dimanche   10h – 0h30')): lettres(t, 4.36, -.010, 2.22-i*.17, .085 if i else .10, .001, 'nbl', SAN)
        insigne(4.36, 1.05, .95, -.008, 'nn3', 'nbl')
def ciel():   # le reflet du ciel sur la grande vitre, les lettres blanches
    n = F3(23, 13, 7); Z = np.linspace(3.62, 6.62, F3(9, 6, 4)); f = lambda u: ('nci', 'nci', 'nci', 'nc2')[min(3, int(u*4))]
    for j in range(len(Z)-1): nappe([[(x, -.012, z) for x in np.linspace(-5.4, 5.4, 9)] for z in Z[j:j+2]], f((j+.5)/(len(Z)-1)), vers=(0, -1, 0), L=9)
    R = np.random.default_rng(7)
    for i, (x, z, w) in enumerate(((-4.2, 6.1, 1.5), (3.6, 4.15, 1.9), (4.6, 6.2, 1.2), (-3.4, 4.0, 1.4), (.4, 6.25, 1.2), (-.6, 3.95, 1.0))): nuage(x, z, w, -.016-.0005*i, 'nc3' if z < 5 else 'nc4')
    LOIN or [bt(x-.012, x+.012, -.022, -.012, 3.62, 6.60, 'nb3') for x in (-3.3, -1.1, 1.1, 3.3)]
    lettres('LA TÊTE DANS', -.35, -.03, 5.28, .84, .12, 'nbl', SAN); lettres('LES NUAGES', .55, -.03, 4.05, .84, .12, 'nbl', SAN)
def arche():   # l'arche de nuages lumineux autour de l'entrée ; le nuage à son nom
    P = [(-1.95, .35, 1.0), (-2.15, 1.05, 1.15), (-1.90, 1.80, 1.10), (-1.70, 2.55, 1.25), (-.85, 3.05, 1.35), (.15, 3.10, 1.2)]
    for i, (x, z, w) in enumerate(P): nuage(x, z, w, -.16-.05*(i % 2), ('nli', 'nl3', 'nl2')[i % 3], .12, 'nbl')
    for i, (x, z, w) in enumerate(((2.0, .30, .9), (2.15, .95, 1.0))): nuage(x, z, w, -.18-.04*i, ('nl3', 'nli')[i], .12, 'nbl')
    insigne(1.45, 3.00, 1.75, -.30, 'nl3', 'nv2', 'nbl', .14)
def dedans():   # derrière les vitres : la salle sombre, les bornes, les mascottes, les hexagones de lumière
    D = 3.2
    for a, b in ((-10.96, -6.16), (-5.44, 5.44), (6.16, 10.96)):
        G.add([(a, .1, .02), (b, .1, .02), (b, D, .02), (a, D, .02)], [np.array([[0, 1, 2, 3]])], 'nr2', L=9); quad_(a, b, D, .02, 3.40, 'nv2'); nappe([[(x, y, 3.40) for x in (a, b)] for y in (.1, D)], 'nnr', vers=(0, 0, -1), L=9)
        for s, x in ((1, a), (-1, b)): nappe([[(x, y, z) for y in (.1, D)] for z in (.02, 3.4)], 'nn2', vers=(s, 0, 0), L=9)
        if a < -5.5 or a > 5: quad_(a, b, 2.2, 3.84, 6.72, 'nv2'); nappe([[(x, y, 6.70) for x in (a, b)] for y in (.1, 2.2)], 'nnr', vers=(0, 0, -1), L=9)
    nimbus(-9.16, .85, .05, 1.75, .15, 0); nimbus(-6.80, .95, .05, 1.55, -.2, 1); nimbus(7.96, .85, .05, 1.75, .2, 2); nimbus(-4.45, .9, .05, 1.45, 0, 1)
    for i, x in enumerate((-10.3, -8.55, -6.75, -3.5, 2.0, 2.85, 6.8, 8.9, 9.8, 10.5)):   # des bornes, de face, au fond
        c = ('nro', 'nbu', 'nve', 'nor', 'nvi')[i % 5]; bt(x-.36, x+.36, 2.35, 3.05, .02, 1.95, 'nnr', .02); [bt(*sorted((x+s*.34, x+s*.38)), 2.30, 3.05, .02, 1.98, c, .01) for s in S2]; bt(x-.34, x+.34, 2.12, 2.4, .85, .98, c, .02); quad_(x-.30, x+.30, 2.345, 1.08, 1.55, 'nn3')
def feux_n():
    for i, x in enumerate((-10.3, -8.55, -6.75, -3.5, 2.0, 2.85, 6.8, 8.9, 9.8, 10.5)): c = ('ntu', 'nro2', 'nja', 'nve', 'nor')[i % 5]; quad_(x-.27, x+.27, 2.34, 1.11, 1.52, c); quad_(x-.33, x+.33, 2.33, 1.68, 1.90, ('nja', 'nl3', 'nro2', 'nor', 'ntu')[i % 5]); LOIN or [ovale(x+.13*math.sin(q*2+i), 1.30+.12*math.cos(q*3+i), .05, .05, 2.335, ('nro', 'nbu', 'nbl')[q % 3], n=(9, 7, 5)) for q in range(3)]
    for a, b, z, D in ((-10.8, -6.3, 3.36, 2.9), (-5.3, 5.3, 3.36, 2.9), (6.3, 10.8, 3.36, 2.9), (-10.8, -6.3, 6.66, 2.0), (6.3, 10.8, 6.66, 2.0)):   # les hexagones du plafond
        r = .62; k = int((b-a)/(r*3**.5))
        for j in range(2 if D > 2.5 else 1):
            for i in range(k):
                cx = a+(i+.5+.5*(j % 2))*r*3**.5; cy = .8+j*r*1.5
                if cx > b-.4: continue
                for t in (range(6) if not LOIN else (0, 1, 2)): p0, p1 = [(cx+r*math.sin((t+u)*pi/3), cy+r*math.cos((t+u)*pi/3)) for u in (0, 1)]; dx, dy = p1[0]-p0[0], p1[1]-p0[1]; l = math.hypot(dx, dy); nx, ny = -dy/l*.022, dx/l*.022; nappe([[(p[0]+s*nx, p[1]+s*ny, z) for p in (p0, p1)] for s in (1, -1)], 'nl3', vers=(0, 0, -1), L=9); nappe([[(p[0], p[1], z+h) for p in (p0, p1)] for h in (0, -.03)], 'nl3', double=True, L=9)
    [boule(x, -.02, 3.33, .03, 'nja', nu=6, nv=4) for x in AFR(-5.2, 5.3, .5)] if not LOIN else 0
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    G.objet(N('p_nu')); facade_n(); G.objet(N('i_nu')); dedans(); G.objet(N('lum_nu')); ciel(); arche(); feux_n()
if __name__ == '__main__':
    tout(False); tout(True)
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    finition('nuages', sols={}, vu=('i_nu', 'lum_nu'), r_l=.06, clair=.0)

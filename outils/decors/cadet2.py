# (10.552) La rue Cadet, d'après photos : le Grand Orient de France (n° 16 : la façade d'aluminium de 1973, ses voiles et son auvent gravé), l'Hôtel Opéra Cadet (n° 24 : la grille de métal bronze), l'immeuble à bandeaux du bas de la rue
#   python cadet2.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade, -y devant, z en haut
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/gare_est.py').read().split("\nTER, ZM = ")[0])
for n, c, k in (('alu', '#b6babc', dict(refl=.25, rough=.38)), ('alu2', '#8d9295', dict(refl=.2, rough=.45)), ('aluf', '#6f7477', {}), ('brz', '#45413b', dict(refl=.12, rough=.5)), ('brz2', '#2b2926', {}), ('vfu', '#39434a', dict(refl=.5, rough=.12)), ('cim', '#a7a8a4', {}), ('cim2', '#84867f', {}), ('crep', '#d9d2c2', {}), ('boir', '#8a4e26', {}), ('ocr', '#d9a62a', {}), ('cha_', '#f7dfae', {}), ('rid', '#e6ddca', {})): mat(n, c, **k)
W1, N1 = 30., 16
def orient():   # seize voiles d'aluminium qui s'évasent vers la rue, au-dessus d'un auvent courbe ; dessous, la galerie vitrée en retrait
    a, b = -W1/2, W1/2; p = W1/N1; zb, zh = 5.35, 21.6
    bt(a, b, .70, .80, 0, .18, 'aluf'); nappe([[(x, .02-.62*math.sin(t*pi/2)**1.2 if t < 1 else -.60, 4.02+1.33*t) for x in np.linspace(a, b, 5)] for t in np.linspace(0, 1, F3(9, 6, 3))], 'alu', vers=(0, -1, 0), L=9)   # l'auvent, qui bombe
    nappe([[(x, y, 4.02) for x in (a, b)] for y in (.02, 1.6)], 'alu2', vers=(0, 0, -1), L=9); nappe([[(x, y, zb) for x in (a, b)] for y in (-.60, .3)], 'alu2', vers=(0, 0, 1), L=9)
    for s in S2: bt(s*W1/2, s*(W1/2-1.5), .1, 1.6, 0, 4.02, 'alu2')
    if not LOIN:
        [boule(x, .75, 4.03, .17, 'cha_', (1, 1, .25), 10, 5) for x in np.arange(a+p*1.5, b-p, p*2)]; [bt(x-.006, x+.006, -.612, -.55, 4.75, zb, 'aluf') for x in np.arange(a+p*2, b, p*2)]
        for x in np.arange(a+p, b-p/2, p): tube([(x, .72-.95*math.sin(t), 3.05+.95*(1-math.cos(t))) for t in np.linspace(0, pi/2, 9)], .045, 'alu', 4, L=9)   # les quarts de cercle qui portent l'auvent
        for x in np.arange(a+p*1.5, b-p, p): bt(x-.40, x+.40, .55, .60, 0, .02, 'aluf')
    for i in range(1, N1-1):
        x = a+p*i; bt(x-.05, x+.05, .62, .78, 0, 4.0, 'alu'); [bt(x+.05, x+p-.05, .66, .74, z-.035, z+.035, 'alu') for z in (.45, 2.95)]; bt(x+.05, x+p-.05, .70, .72, .2, 3.98, 'vfu')
        if i % 5 == 2 and not LOIN: bt(x+p/2-.03, x+p/2+.03, .62, .74, .2, 2.95, 'alu'); [bt(x+p/2+s*.12-.02, x+p/2+s*.12+.02, .52, .58, .9, 1.7, 'alu') for s in S2]
    bt(a+p*(N1-1)-.05, a+p*(N1-1)+.05, .62, .78, 0, 4.0, 'alu')
    nz = F3(26, 15, 9); Z = np.linspace(0, 1, nz); av = lambda t: -.55*(1-t)**3.2-.10   # le galbe : très en avant au pied, presque plat en haut
    for i in range(N1):   # chaque voile : un pan plat qui se tourne, sa tranche, et la fente vitrée sur le côté
        x0 = a+p*i; q = lambda t: x0+p*(.34+.16*(1-t)**2)
        nappe([[(q(t), av(t)-.34, zb+(zh-zb)*t), (x0+p, .06-.10*(1-t), zb+(zh-zb)*t)] for t in Z], 'alu', vers=(.2, -1, 0), L=9)
        nappe([[(q(t), av(t)-.34, zb+(zh-zb)*t), (q(t)+.02, .32, zb+(zh-zb)*t)] for t in Z], 'alu2', vers=(-1, 0, 0), L=9)
        nappe([[(x0, .26, z), (x0+p*.55, .26, z)] for z in (zb, zh)], 'vfu', vers=(0, -1, 0), L=9)
        for f in range(5):
            z = zb+(zh-zb)*(f+1)/5; bt(x0, x0+p*.5, .16, .30, z-.55, z, 'alu2')
            if not LOIN: bt(x0, x0+p*.5, .18, .28, z-.60, z-.55, 'aluf')
        if not LOIN:
            for t in np.arange(1, 15)/15:   # les joints des tôles
                z = zb+(zh-zb)*t; tube([(q(t), av(t)-.348, z), (x0+p, .052-.10*(1-t), z)], .010, 'aluf', 3, L=9)
            boule(x0+p*.62, -.30, zh+.18, .16, 'cha_', (1, 1, .3), 10, 5)
    bt(a, b, -.62, 1.2, zh+.22, zh+.62, 'alu'); nappe([[(x, y, zh+.22) for x in (a, b)] for y in (-.62, .4)], 'alu2', vers=(0, 0, -1), L=9); [bt(s*W1/2, s*(W1/2-.12), -.2, 1.2, 0, zh+.62, 'cim') for s in S2]; bt(a, b, .3, .5, zb, zh+.3, 'aluf')
    if not LOIN:   # le drapeau tricolore sur sa hampe
        tube([(3.4, -.55, 5.7), (3.4, -2.15, 7.3)], .03, 'pjc', 6, L=9); [nappe([[(3.4+.10*math.sin(3*u+v)*v*2, -.75-1.25*u, 5.95+1.2*u-1.0*v-.05*math.sin(4*u)) for u in np.linspace(k/3, (k+1)/3, 5)] for v in np.linspace(0, 1, 5)], m, vers=(s, 0, 0), L=9) for k, m in enumerate(('dr1', 'pjc', 'dr2')) for s in S2]
def orient_in(): a = W1/2-1.7; bt(-a, a, 1.55, 1.6, .1, 3.98, 'rid'); LOIN or ([bt(x-.5, x+.5, 1.35, 1.52, 1.2, 2.5, 'boir') for x in np.arange(-a+2, a, 3.75)], [bt(x-.42, x+.42, 1.33, 1.36, 1.28, 2.42, 'cha_') for x in np.arange(-a+2, a, 3.75)], [bt(x-.7, x+.7, 1.0, 1.4, .1, .95, 'boir') for x in np.arange(-a+3.8, a, 7.5)])
W2 = 22.2
def bronze():   # la trame de métal bronze : les poteaux, les planchers, les garde-corps à barreaux, les baies coulissantes ; en bas, la brasserie et l'entrée de l'hôtel
    a, b = -W2/2, W2/2; n = 7; p = W2/n; h = 3.0; z0 = 4.15; NE = 6; zh = z0+NE*h
    bt(a, b, .9, 1.0, 0, zh, 'brz2')
    for i in range(n+1): x = min(max(a+p*i, a+.09), b-.09); bt(x-.09, x+.09, -.10, .95, 0, zh, 'brz'); LOIN or [bt(x+s*.17-.02, x+s*.17+.02, -.22, -.06, z0+.2, zh-.2, 'brz2') for s in S2 if a < x+s*.17 < b]
    for f in range(NE+1): z = z0+f*h; bt(a, b, -.14, .95, z-.20, z+.05, 'brz'); LOIN or bt(a, b, -.20, -.12, z-.05, z+.02, 'brz2')
    for f in range(NE):
        z = z0+f*h+.05
        for i in range(n):
            x0, x1 = a+p*i+.09, a+p*(i+1)-.09; w = x1-x0; bt(x0, x1, .55, .58, z, z+2.7, 'vfu'); [bt(x-.035, x+.035, .48, .58, z, z+2.72, 'brz') for x in (x0+.035, (x0+x1)/2, x1-.035)]; bt(x0, x1, .48, .58, z+2.62, z+2.75, 'brz')
            if (i*3+f*5) % 4 < 2: bt(x0+.1, x0+w*.42, .60, .62, z+.1, z+2.6, 'rid')
            bt(x0, x1, -.05, 0., z+.92, z+1.0, 'brz2')
            if not LOIN: [bt(x-.012, x+.012, -.035, -.012, z+.05, z+.93, 'brz2') for x in np.linspace(x0+.05, x1-.05, 17)]
            else: bt(x0, x1, -.03, -.02, z+.1, z+.9, 'brz')
    bt(a, b, -.24, 1.4, zh, zh+.55, 'brz')
    for i in range(n):
        x0, x1 = a+p*i+.09, a+p*(i+1)-.09; c = (x0+x1)/2; hot = i in (5,)
        bt(x0, x1, .30, .33, .5 if not hot else .05, 3.35, 'vfu'); bt(x0, x1, .18, .36, 3.30, 3.42, 'boir'); bt(x0, x1, .12, .36, 3.42, 3.95, 'brz2')
        if hot: [bt(x-.05, x+.05, .16, .36, 0, 3.35, 'brz') for x in (x0+.05, c-.02, x1-.05)]; bt(x0-.2, x1+.2, -1.25, .3, 3.55, 3.72, 'brz'); LOIN or [bt(c+s*.16-.02, c+s*.16+.02, .10, .14, .8, 1.9, 'ocr') for s in S2]; continue
        bt(x0, x1, .16, .38, 0, .50, 'boir'); [bt(x-.05, x+.05, .18, .36, .4, 3.35, 'boir') for x in np.linspace(x0+.05, x1-.05, 4)]; LOIN or [bt(x-.38, x+.38, .13, .17, .12, .40, 'boir') for x in np.linspace(x0+.55, x1-.55, 3)]
        nappe([[(x, .1-1.25*t, 3.62-.62*t) for x in np.linspace(x0, x1, 6)] for t in (0, 1)], 'ocr', vers=(0, -1, 1), L=9); nappe([[(x, .1-1.25*t, 3.60-.62*t) for x in np.linspace(x0, x1, 6)] for t in (0, 1)], 'ocr', vers=(0, 1, -1), L=9)
        for s in S2: nappe([[(x, -1.15-.004*s, 3.00-z) for x in np.linspace(x0, x1, 25)] for z in (0, .20)], 'ocr', vers=(0, -s, 0), L=9)
        if not LOIN: [tube([(x, .1, 3.0), (x, -1.13, 2.98)], .015, 'brz2', 4, L=9) for x in (x0+.05, x1-.05)]
def bronze_in():
    a, b = -W2/2, W2/2; bt(a+.1, b-.1, .84, .88, .1, 3.4, 'cha_'); p = W2/7
    if LOIN: return
    for i in range(7):
        c = a+p*(i+.5)
        if i == 5: bt(c-1.0, c+1.0, .55, .80, .05, 1.1, 'boir'); [bt(c-.8+k*.2, c-.66+k*.2, .80, .83, 1.7, 1.95, 'ocr') for k in range(9)]; continue
        bt(c-1.3, c+1.3, .62, .80, .05, 1.15, 'dr2'); [lathe(c+q, .52, .05, [(.2, 0), (.03, .04), (.03, .70), (.30, .72), (.30, .75), (0, .76)], 'pjc', 14, L=9) for q in (-.8, .8)]; lathe(c, .6, 2.5, [(0, 0), (.20, .02), (.10, .26), (.01, .30), (.01, .9)], 'ocr', 14, L=9)
W3 = 18.5
def bandeaux():   # l'immeuble des années soixante-dix : les bandeaux de ciment strié, les fenêtres en longueur, le rez-de-chaussée à claustra
    a, b = -W3/2, W3/2; h = 3.05; z0 = 3.6; NE = 5; zh = z0+NE*h; bt(a, b, .75, .85, 0, zh, 'cim2')
    for f in range(NE):
        z = z0+f*h; bt(a, b, -.38, .7, z-.12, z+1.28, 'cim'); bt(a, b, -.42, .7, z+1.28, z+1.34, 'cim2'); bt(a, b, .10, .13, z+1.34, z+2.93, 'vfu')
        if not LOIN: [bt(x-.018, x+.018, -.392, -.375, z-.10, z+1.26, 'cim2') for x in np.arange(a+.12, b, .24)]
        for i in range(13): x = a+W3*i/12; x = min(max(x, a+.14), b-.14); bt(x-.14, x+.14, -.22, .3, z+1.34, z+2.93, 'cim2')
        for i in range(12): c = a+W3*(i+.5)/12; [bt(c+s*.58-.03, c+s*.58+.03, .03, .13, z+1.34, z+2.93, 'pjc') for s in S2]; bt(c-.6, c+.6, .03, .13, z+1.34, z+1.42, 'pjc'); bt(c-.6, c+.6, .03, .13, z+2.85, z+2.93, 'pjc'); (i*7+f*3) % 5 < 2 and bt(c-.55, c+.1, .15, .17, z+1.4, z+2.9, 'rid')
    bt(a, b, -.42, 1.2, zh-.12, zh+.75, 'cim'); bt(a, b-4.2, -.02, .5, 0, 1.55, 'cim'); bt(a, b-4.2, -.06, .5, 1.55, 1.62, 'cim2'); bt(a, b-4.2, .42, .45, 1.6, 3.5, 'vfu')
    for x in np.arange(a+.1, b-4.2, .30 if not LOIN else .6): bt(x-.03, x+.03, .02, .22, 1.62, 3.5, 'boir')
    bt(b-4.2, b-4.0, -.02, .75, 0, 3.5, 'cim'); [bt(b-4.0+k*1.0, b-3.06+k*1.0, .55, .58, .05, 2.9, 'vfu') for k in range(4)]; [bt(b-4.0+k*1.0-.03, b-4.0+k*1.0+.03, .48, .6, 0, 3.5, 'aluf') for k in range(1, 5)]; bt(b-4.0, b, .48, .6, 2.9, 3.0, 'aluf')
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for CUR, f in (('p_goF', orient), ('p_hoc', bronze), ('p_imb', bandeaux), ('i_goF', orient_in), ('i_hoc', bronze_in)): G.objet(N(CUR)); f()
    G.objet(N('b_goL'))
    if not LOIN: mot('GRAND ORIENT DE FRANCE', 0, -.62, 4.42, .50, 0, 0, lambda P, e, ep: tube(P, .032, 'aluf', F3(5, 4, 4), L=9), A2, larg=17.5)
    else: bt(-8, 8, -.62, -.61, 4.6, 4.75, 'aluf')
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('cadet2', sols={}, vu=('i_goF', 'i_hoc', 'b_goL'), r_l=.06, clair=.0)

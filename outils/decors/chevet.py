# (10.553) Le chevet de Saint-Vincent-de-Paul, d'après photos (rue Fénelon, rue de Belzunce) : le grand mur à pilastres, son attique, le fronton et sa croix, la petite abside ronde ; la nef et ses bas-côtés
#   python chevet.py <dossier> [échantillons] [leger|compte|apercu]     Repère : celui de vincent.py (x à droite, le portique vers -y, le chevet vers +y), le sol de la place à 0
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nVOL = ")[0])
Y0, YA, YN, H = 34., 69., 75., 10.9; Z1, Z2 = ZP+12.8, 30.2
ENT = [(0, -.1), (.28, 0), (.30, .42), (.42, .52), (.36, .60), (.36, .92), (.70, 1.06), (.78, 1.28), (0, 1.42)]   # architrave, frise, corniche
_pil = pilastre
def bande(x0, x1, P, m='pjc'): X = np.linspace(x0, x1, max(2, int((x1-x0)/(30 if LOIN else 3.))+1)); nappe([[(x, -d, z) for x in X] for d, z in P], m, vers=(0, -1, 0), L=9); LOIN or [G.add([(x, -d, z) for d, z in P], [np.arange(len(P))[None][:, ::k]], m, L=9) for x, k in ((x0, 1), (x1, -1))]
def pilastre(x, w, z0, z1, y=0, e=.24, fin=0):   # sur les côtés : sans cannelures
    if fin or LOIN: _pil(x, w, z0, z1, y, e); return
    lz(x-w/2, x+w/2, y-e, y+.02, z0, z1, 'pjc', .02, L=5.); [lz(x-w/2-d, x+w/2+d, y-e-d, y+.02, a, b, 'pjs', .02, L=9) for d, a, b in ((.10, z0, z0+.42), (.05, z0+.42, z0+.62), (.05, z1-.78, z1-.66), (.12, z1-.26, z1))]
def bande_(x0, x1, z, P=ENT, m='pjc', k=1.): bande(x0, x1, [(d*k, z+h) for d, h in P], m)
def fenetre_(x, z0, z1, w):
    lz(x-w, x+w, -.03, 0, z0, z1, 'nri', 0, L=9); profil([(x-w, z0), (x+w, z0), (x+w, z1), (x-w, z1)], [(0, .02), (0, .14), (-.14, .16), (-.20, 0)], 'pjc', L=9); lz(x-w-.35, x+w+.35, -.34, 0, z0-.34, z0-.14, 'pjc', 0 if LOIN else .02, L=9)
    if not LOIN: [lz(x+q*w-.03, x+q*w+.03, -.07, -.02, z0, z1, 'fnt', 0, L=9) for q in (-.34, .34)]; [lz(x-w, x+w, -.07, -.02, z0+(z1-z0)*t-.025, z0+(z1-z0)*t+.025, 'fnt', 0, L=9) for t in (.2, .4, .6, .8)]
def cadre(x0, x1, z0, z1): profil([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], [(0, 0), (.04, .06), (.12, .07), (.18, 0)], 'pjc', L=9)
def corps():
    bx(-W, W, Y0, YA, 0, Z1+.1, 'pj', .02, 3); bx(-H, H, Y0, YN, 0, Z2, 'pj', .02, 3); bx(-W-.34, W+.34, Y0, YA+.34, 0, 2.1, 'pjc', .03, 2.6); bx(-H-.34, H+.34, Y0, YN+.34, 0, 2.1, 'pjc', .03, 2.6)
    C = [(W, Y0), (W, YA), (H, YA), (H, YN), (-H, YN), (-H, YA), (-W, YA), (-W, Y0)]
    for s in S2:
        with G.at(s*W, (Y0+YA)/2, 0, rz=s*pi/2):   # les bas-côtés
            L_ = (YA-Y0)/2; bande_(-L_, L_, Z1); bande_(-L_, L_, 2.1, [(.34, 0), (.24, .14), (.10, .2), (0, .22)]); bande_(-L_, L_, ZP+.9, [(0, -.3), (.16, -.2), (.18, .1), (0, .2)]); X = np.linspace(-L_+.7, L_-.7, 8); [(pilastre(x, 1.0, ZP+1.1, Z1, 0, .24), pilastre(x, 1.0, 2.3, ZP+.6, 0, .18)) for x in X]
            for a, b in zip(X[:-1], X[1:]): c = (a+b)/2; fenetre_(c, ZP+4., ZP+9.6, 1.0); cadre(c-1.35, c+1.35, 3.3, ZP-.4)
        with G.at(s*(W+H)/2, YA, 0, rz=pi):   # leur mur du fond
            l = (W-H)/2; bande_(-l-.78*(s > 0), l+.78*(s < 0), Z1); bande_(-l, l, ZP+.9, [(0, -.3), (.16, -.2), (.18, .1), (0, .2)]); [pilastre(x, 1.0, ZP+1.1, Z1, 0, .24) for x in (-l+.62, l-.62)]; [pilastre(x, 1.0, 2.3, ZP+.6, 0, .18) for x in (-l+.62, l-.62)]; cadre(-2.1, 2.1, ZP+2.2, Z1-1.2); cadre(-2.1, 2.1, 3.3, ZP-.4)
        with G.at(s*H, (Y0+YN)/2, 0, rz=s*pi/2):   # l'étage des fenêtres
            L_ = (YN-Y0)/2; bande_(-L_, L_, Z2-1.4, k=1.); X = np.linspace(-L_+.6, L_-.6, 9); [pilastre(x, .9, Z1+2.6, Z2-1.4, 0, .2) for x in X]; [fenetre_((a+b)/2, Z1+3.4, Z2-2.2, 1.05) for a, b in zip(X[:-1], X[1:])]
        with G.at(s*H, (YA+YN)/2, 0, rz=s*pi/2): bande_(-3, 3, Z1); bande_(-3, 3, ZP+.9, [(0, -.3), (.16, -.2), (.18, .1), (0, .2)]); cadre(-1.8, 1.8, ZP+2.2, Z1-1.2)
    with G.at(0, YN, 0, rz=pi):   # le grand mur du fond
        a = H+.78; bande_(-a, a, Z1); LOIN or denticules(-H, H, -.42, Z1+.66); bande_(-H, H, ZP+.9, [(0, -.3), (.16, -.2), (.18, .1), (0, .2)]); bande_(-H, H, Z1+1.42, [(.10, 0), (.10, .5), (0, .55)])
        [(pilastre(x, 1.25, ZP+1.1, Z1, 0, .30, 1), pilastre(x, 1.25, 2.3, ZP+.6, 0, .22, 1)) for x in (-H+.75, -5.6, 5.6, H-.75)]; [(cadre(*sorted((s*6.8, s*8.9)), ZP+2.2, Z1-1.2), cadre(*sorted((s*6.8, s*8.9)), 3.3, ZP-.4)) for s in S2]
        [pilastre(x, 1.15, Z1+2.1, Z2-1.4, 0, .22, 1) for x in (-H+.7, -3.9, 3.9, H-.7)]; fenetre_(0, Z1+3.0, Z2-2.6, 1.25); [cadre(*sorted((s*5.0, s*9.0)), Z1+2.9, Z2-2.3) for s in S2]; bande_(-a, a, Z2-1.4); LOIN or denticules(-H, H, -.42, Z2-.74)
        # le fronton, ses deux rampants, la croix
        zf = Z2+.02; hf = 4.5; G.add([(-H-.3, -.02, zf), (H+.3, -.02, zf), (0, -.02, zf+hf-.3)], [np.arange(3)[None]], 'pj', L=3)
        for s in S2:
            P = [(.05, -.55), (.32, -.45), (.36, -.12), (.78, .06), (.86, .34), (0, .42)]; nappe([[(s*x, -d, zf+hf*(1-x/(H+.86))+h) for x in np.linspace(H+.86, 0, F3(8, 4, 2))] for d, h in P], 'pjc', vers=(0, -1, .3), L=3)
            if not LOIN: [lz(s*x-.13, s*x+.13, -.60, -.30, zf+hf*(1-x/(H+.86))-.24, zf+hf*(1-x/(H+.86))+.0, 'pjs', 0, L=9) for x in np.arange(.5, H, .62)]
        lathe(0, .6, zf+hf+.3, [(.42, 0), (.42, .35), (.28, .45), (.24, .8), (0, .82)], 'pjc', F3(16, 10, 6), L=9); lz(-.11, .11, .49, .71, zf+hf+1.0, zf+hf+3.0, 'pjc', .02, L=9); lz(-.66, .66, .49, .71, zf+hf+2.1, zf+hf+2.32, 'pjc', .02, L=9)
        LOIN or [boule(x, -.30, zf+1.55, r, 'pjs', (1, .5, 1), 14, 9) for x, r in ((0, .62),)]
def abside():   # la petite abside ronde, plaquée sur le mur : son soubassement, ses cordons, sa corniche, son toit de zinc à côtes et sa crête de palmettes
    R = 4.2; n = F3(48, 26, 14); lathe(0, YN, 0, [(R+.45, 0), (R+.45, 1.9), (R+.30, 2.1), (R+.06, 2.3), (R, 2.4), (R, 8.2), (R+.16, 8.3), (R+.18, 8.8), (R+.02, 9.0), (R, 9.1), (R, 15.7), (R+.16, 15.8), (R+.18, 16.3), (R+.05, 16.4), (R+.05, 16.9), (R+.45, 17.1), (R+.55, 17.4), (R+.55, 17.6), (R+.2, 17.7)], 'pjc', n, L=2.6)
    lathe(0, YN, 17.68, [(R+.5, 0), (R*.75, .75), (R*.4, 1.35), (0, 1.75)], 'zinc2', n, L=9)
    if LOIN: return
    for a in np.linspace(.06, pi-.06, 15): tube([(math.cos(a)*(R+.46), YN+math.sin(a)*(R+.46), 17.72), (math.cos(a)*R*.4, YN+math.sin(a)*R*.4, 19.07)], .035, 'zinc2', 5, L=9); boule(math.cos(a)*(R+.42), YN+math.sin(a)*(R+.42), 17.92, .16, 'pjs', (.8, .8, 1.6), 8, 6)
    for a in np.linspace(.12, pi-.12, 23): lz(math.cos(a)*(R+.28)-.10, math.cos(a)*(R+.28)+.10, YN+math.sin(a)*(R+.28)-.10, YN+math.sin(a)*(R+.28)+.10, 16.92, 17.12, 'pjs', 0, L=9)
    for a in (.55, pi/2, pi-.55):
        with G.at(math.cos(a)*(R+.02), YN+math.sin(a)*(R+.02), 0, rz=a+pi/2): cadre(-1.1, 1.1, 10.0, 15.0); cadre(-1.1, 1.1, 3.2, 7.4)
def toits():
    for s in S2:
        nappe([[(s*x, y, z) for y in (Y0, YA+.7)] for x, z in ((W+.7, Z1+1.4), (H-.1, Z1+2.5))], 'zinc2', vers=(s*.2, 0, 1), L=9); nappe([[(s*x, y, z) for y in (Y0, YN+.5)] for x, z in ((H+.75, Z2+.02), (0, Z2+4.6))], 'zinc2', vers=(s*.4, 0, 1), L=9)
        if not LOIN: [tube([(s*(H+.7), y, Z2+.06), (0, y, Z2+4.63)], .03, 'zinc2', 4, L=9) for y in np.arange(Y0+1, YN, 1.6)]
        G.add([(s*(W+.2), YA, Z1+1.4), (s*H, YA, Z1+1.4), (s*H, YA, Z1+2.45)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'pj', L=3)
    lz(-.14, .14, Y0, YN, Z2+4.55, Z2+4.75, 'zinc2', 0, L=9)
def grille():   # la grille de fer au pied du chevet
    P = [(W+2.0, YA-14), (W+2.0, YA+2.0), (H+2.0, YA+2.0), (H+2.0, YN+2.0), (5.6, YN+2.0), (4.6, YN+4.4), (2.4, YN+6.1), (0, YN+6.6)]; P = P+[(-x, y) for x, y in P[::-1][1:]]
    for (a, b), (c, d) in zip(P[:-1], P[1:]):
        l = math.hypot(c-a, d-b); n = max(1, round(l/2.2)); zs = lambda y: max(0, 6.88*(1-(lambda t: t*t*(3-2*t))(min(1, max(0, (y-38)/42)))))+.12
        with G.at(0, 0, 0): [tube([(a, b, zs(b)+h), (c, d, zs(d)+h)], .022, 'fnt', 4, L=9) for h in (.32, 1.42)]; tube([(a, b, zs(b)+.08), (c, d, zs(d)+.08)], .13, 'pjc', 4, L=9)
        for i in range(n): t = i/n; x, y = a+(c-a)*t, b+(d-b)*t; tube([(x, y, zs(y)), (x, y, zs(y)+1.72)], .04, 'fnt', 6, L=9); boule(x, y, zs(y)+1.78, .07, 'fnt', (1, 1, 1.2), 6, 5)
        if not LOIN: m = round(l/.17); [tube([(a+(c-a)*j/m, b+(d-b)*j/m, zs(b+(d-b)*j/m)+.12), (a+(c-a)*j/m, b+(d-b)*j/m, zs(b+(d-b)*j/m)+1.58)], [.012, .012], 'fnt', 3, L=9) for j in range(m)]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; G.objet(N('p_chv')); corps(); abside(); toits(); G.objet(N('p_chg')); grille()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('chevet', sols={'p_chv': None}, r_l=.06, clair=.10)

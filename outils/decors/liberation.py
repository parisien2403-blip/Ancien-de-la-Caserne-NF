# Le 26 août 1944 sur les Champs-Élysées : les véhicules de la 2e division blindée, sculptés d'après les vrais modèles (char M4A2, half-track M3, automitrailleuse M8, jeep, motocyclette)
#   python liberation.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant, z en haut ; dans P : (x, hauteur, avant)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/commun.py').read())
for n, c in dict(olive='#66703c', olive2='#566032', olive3='#737d48', acier='#6c6c66', acierf='#3a3a38', gomme='#262523', patin='#33322f', phare='#fff0cc', verre='#8fa0a6', toile='#a2966a', toile2='#857a52', bois='#8a5c32', blanc='#f2eee0', bleu='#27439c', rouge='#c5252d', cuir='#6a3c1e', noir='#161616', laiton='#c09a48', feu='#3e7030', feu2='#5c9444', rose='#e0587e', jaune='#f0c030', chrome='#a8aca8').items(): mat(n, c)
P = lambda x, y, zg: (x, -zg, y)
B = lambda x0, x1, zg0, zg1, y0, y1, m, b=.008: bx(min(x0, x1), max(x0, x1), -zg1, -zg0, y0, y1, m, b if not LOIN else 0, L=9)
S_ = lambda *q: F3(*q)
T_ = lambda Q, r, m, s=8, k=0: (lisr([P(*q) for q in Q], r, m, F3(s, max(5, s-3), 4), F3(k, max(2, k//2), 2)) if k else tube([P(*q) for q in Q], r, m, F3(s, max(5, s-3), 4), L=9))
def sections(L, m, n=None):   # (avant, bas, haut, demi-largeur, carré<1<rond, x)
    n = n or S_(24, 16, 10); a = np.arange(n)*2*pi/n; f = lambda c, e: np.sign(c)*np.abs(c)**e; nappe([[P(cx+w*f(np.cos(t), e), (b+h)/2+(h-b)/2*f(np.sin(t), e), z) for t in a] for z, b, h, w, e, cx in L], m, ferme=True, vers='dehors', L=9)
def coque(L, m, bouts=True):   # une caisse de tôle : des sections polygonales [(avant, [(x, y)...])], symétriques
    O = []
    for z, Q in L: q = [(x, y) for x, y in Q]; O.append([P(x, y, z) for x, y in q]+[P(-x, y, z) for x, y in q[::-1]])
    for a, b in zip(O, O[1:]):
        for i in range(len(a)): j = (i+1) % len(a); G.add([a[i], a[j], b[j], b[i]], [np.array([[0, 1, 2, 3]])], m, L=.6)
    if bouts: [G.add(q, [np.arange(len(q))[None]], m, L=.6) for q in (O[0], O[-1])]
def plaque(Q, m, e=.03):   # une tôle plane à quatre coins, son épaisseur
    Q = [np.array(P(*q)) for q in Q]; n = np.cross(Q[1]-Q[0], Q[2]-Q[0]); n = n/np.linalg.norm(n)*e; R = [q+n for q in Q]; G.add([*Q, *R], [np.array([[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], m, L=.6)
def axe(x, y, z, prof, m, s=None, sens=1):   # un tour dont l'axe est en travers : prof = [(rayon, x)]
    with G.at(*P(x, y, z), ry=pi/2*sens): lathe(0, 0, 0, prof, m, s or S_(26, 16, 10), L=9, ferme=False)
def disque(x, y, z, r, l, m, s=None): axe(x, y, z, [(0, -l/2), (r*.93, -l/2), (r, -l/2+r*.05), (r, l/2-r*.05), (r*.93, l/2), (0, l/2)], m, s)
def rivets(Q, r=.014, m='olive2'): LOIN or [boule(*P(*q), r, m, (1, 1, 1), 6, 4) for q in Q]
def phare(x, y, z, r=.085):
    with G.at(*P(x, y, z), rx=pi/2): lathe(0, 0, 0, [(.01, -r*1.1), (r*.7, -r*.8), (r, -.01), (r*1.04, .012), (r*.90, .016)], 'olive2', S_(18, 11, 7), L=9, ferme=False); lathe(0, 0, 0, [(r*.92, .010), (r*.5, .026), (0, .030)], 'phare', S_(18, 11, 7), L=9)
    LOIN or [T_([(x+q*r*1.35, y-r*1.1, z-.02), (x+q*r*1.35, y+r*1.0, z+.03), (x+q*r*.5, y+r*1.45, z+.04)], .007, 'olive2', 5, 3) for q in S2]
def jerrican(x, y, z, a=0):
    with G.at(*P(x, y, z), rz=a):
        bx(-.085, .085, -.17, .17, 0, .43, 'olive3', .02 if not LOIN else 0, L=9)
        if not LOIN: [tube([(q*.086, -.13, .06+.30*t), (q*.086, .13, .36-.30*t)], .008, 'olive2', 4, L=9) for q in S2 for t in (0, 1)]; [tube([(u, -.09, .43), (u, -.09, .475), (u, .09, .475), (u, .09, .43)], .010, 'olive2', 5, L=9) for u in (-.05, 0, .05)]
def rouleau(x0, x1, y, z, r, m='toile'):   # une bâche roulée, ses sangles
    n = S_(9, 6, 3); T_([(x0+(x1-x0)*i/(n-1), y+.012*math.sin(i*1.9), z+.010*math.cos(i*2.3)) for i in range(n)], r, m, 12, 2); LOIN or [axe(x0+(x1-x0)*t, y, z, [(r*1.05, -.018), (r*1.09, -.018), (r*1.09, .018), (r*1.05, .018)], 'cuir', 14) for t in (.2, .5, .8)]
def sac(x, y, z, s=1., m='toile2'):
    sections([(z-.13*s, y+.06*s, y+.26*s, .11*s, .8, x), (z-.11*s, y, y+.34*s, .16*s, .7, x), (z+.08*s, y, y+.34*s, .16*s, .7, x), (z+.12*s, y+.05*s, y+.27*s, .12*s, .8, x)], m, S_(14, 9, 6)); LOIN or [T_([(x+q*.08*s, y+.02, z+.115*s), (x+q*.08*s, y+.20*s, z+.135*s), (x+q*.08*s, y+.345*s, z+.02), (x+q*.08*s, y+.345*s, z-.08*s)], .009, 'cuir', 4, 3) for q in S2]
def fleur(p, m, r=.055):
    c = np.array(P(*p)); d = R_.normal(0, .5, 3)+[0, -.3, .9]; d /= np.linalg.norm(d); u = np.cross(d, [1, .2, 0]); u /= np.linalg.norm(u); v = np.cross(d, u)
    if LOIN: boule(*c, r*.9, m, nu=5, nv=4); return
    for i in range(7): a = i*2*pi/7; e = u*math.cos(a)+v*math.sin(a); f = np.cross(d, e); G.add([c, c+e*r*.6+f*r*.36+d*r*.18, c+e*r*1.15+d*r*.05, c+e*r*.6-f*r*.36+d*r*.18], [np.array([[0, 1, 2, 3]])], m, L=9)
    boule(*(c+d*r*.12), r*.32, 'jaune' if m != 'jaune' else 'cuir', nu=6, nv=4)
def bouquet(x, y, z, n=9, r=.16):   # les fleurs jetées par la foule
    for i in range(S_(n, n, 4)): a = i*2.4; k = math.sqrt((i+.5)/n)*r; fleur((x+k*math.cos(a), y+.05*(1-k/r)+.02, z+k*math.sin(a)), ('rouge', 'blanc', 'bleu', 'rose', 'jaune')[i % 5])
    for i in range(S_(9, 5, 0)): a = i*2.1; c = np.array(P(x, y+.015, z)); d = np.array([math.cos(a), math.sin(a), .10]); w = np.array([-math.sin(a), math.cos(a), 0])*.030; G.add([c, c+d*r*.7+w, c+d*r*1.5, c+d*r*.7-w], [np.array([[0, 1, 2, 3]])], 'feu' if i % 2 else 'feu2', L=9)
def insigne(x, y, z, r, s):   # le disque bleu, la carte de France, la croix de Lorraine — sur un flanc (s : le côté)
    e = lambda k: x+s*(.004+.004*k); A = np.linspace(0, 2*pi, S_(33, 21, 13))[:-1]; add = lambda Q, k, m: G.add([P(e(k), y+b*r, z-s*a*r) for a, b in Q], [np.arange(len(Q))[None]], m, L=9); add([(math.cos(a), math.sin(a)) for a in A], 0, 'blanc'); add([(.93*math.cos(a), .93*math.sin(a)) for a in A], .4, 'bleu')
    add([(.05, .80), (.30, .58), (.66, .40), (.56, .05), (.60, -.45), (.25, -.52), (.05, -.70), (-.42, -.58), (-.40, -.10), (-.78, .28), (-.38, .34), (-.30, .52)], .8, 'blanc'); [add([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], 1.3, 'rouge') for a0, a1, b0, b1 in ((-.05, .07, -.48, .50), (-.18, .20, .20, .31), (-.27, .29, -.06, .05))]
def boucle_(C, pas):   # la chenille : le chemin fermé autour des galets [(z, y, r)], rééchantillonné
    n = len(C); L = []
    for i in range(n):
        (z0, y0, r0), (z1, y1, r1) = C[i], C[(i+1) % n]; d = math.hypot(z1-z0, y1-y0); a = math.atan2(y1-y0, z1-z0)-math.asin(max(-1, min(1, (r1-r0)/d)))*0; o = a-pi/2-math.asin(max(-1, min(1, (r0-r1)/d)))*0; L.append((z0+r0*math.cos(o), y0+r0*math.sin(o), z1+r1*math.cos(o), y1+r1*math.sin(o), o))
    Q = []
    for i in range(n):
        z0, y0, z1, y1, o = L[i]; Q += [(z0, y0), (z1, y1)]; cz, cy, r = C[(i+1) % n]; o2 = L[(i+1) % n][4]; k = max(2, int((((o2-o)+pi) % (2*pi)-pi)/.25)+1); Q += [(cz+r*math.cos(o+((o2-o+pi) % (2*pi)-pi)*t), cy+r*math.sin(o+((o2-o+pi) % (2*pi)-pi)*t)) for t in np.linspace(0, 1, k+1)[1:-1]]
    Q = np.array(Q+[Q[0]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; N = int(round(s[-1]/pas)); u = np.arange(N)*s[-1]/N; f = lambda t: np.array([np.interp(t % s[-1], s, Q[:, 0]), np.interp(t % s[-1], s, Q[:, 1])]); return [(f(t), (lambda d: d/np.linalg.norm(d))(f(t+.02)-f(t-.02))) for t in u]
def chenille(x, w, C, pas=.152, e=.035):
    M = boucle_(C, pas)
    if LOIN: Q = M[::2]+[M[0]]; nappe([[P(x+u*w/2, *(p+np.array([t[1], -t[0]])*0)[::-1]) for p, t in Q] for u in S2], 'patin', double=True, L=9); return
    for p, t in M:
        n = np.array([t[1], -t[0]]); c = lambda a, h, u: P(x+u*w/2, *(p+t*a+n*h)[::-1]); h = pas*.45
        G.add([c(-h, -e*.3, -1), c(h, -e*.3, -1), c(h, -e*.3, 1), c(-h, -e*.3, 1), c(-h, e, -1), c(h, e, -1), c(h, e, 1), c(-h, e, 1)], [np.array([[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'patin', L=9)
        if FIN_: G.add([c(-h*.25, e, -.92), c(h*.25, e, -.92), c(h*.25, e, .92), c(-h*.25, e, .92), c(-h*.15, e*1.7, -.92), c(h*.15, e*1.7, -.92), c(h*.15, e*1.7, .92), c(-h*.15, e*1.7, .92)], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'gomme', L=9)
        for u in S2: G.add([c(-h*.4, -e*.3, u*.98), c(h*.4, -e*.3, u*.98), c(0, -e*2.2, u*1.02), c(0, -e*.3, u*1.10)], [np.array([[0, 1, 2]]), np.array([[1, 3, 2]]), np.array([[3, 0, 2]])], 'acierf', L=9)
def barbotin(x, y, z, r, w=.34, dents=13):
    for q in S2: disque(x+q*w/2, y, z, r*.86, .025, 'olive2'); LOIN or [B(x+q*w/2-.012, x+q*w/2+.012, z+r*.94*math.cos(a)-.035, z+r*.94*math.cos(a)+.035, y+r*.94*math.sin(a)-.035, y+r*.94*math.sin(a)+.035, 'acier', .004) for a in np.arange(dents)*2*pi/dents]
    disque(x, y, z, r*.45, w, 'olive2'); disque(x+math.copysign(w/2+.03, x), y, z, r*.38, .06, 'olive'); rivets([(x+math.copysign(w/2+.062, x), y+r*.27*math.sin(a), z+r*.27*math.cos(a)) for a in np.arange(8)*pi/4], .016, 'acier')
def galet(x, y, z, r, w=.22): axe(x, y, z, [(0, -w/2), (r*.30, -w/2-.01), (r*.42, -w*.30), (r*.74, -w*.34), (r*.78, -w/2), (r*.97, -w/2), (r, -w*.42), (r, w*.42), (r*.97, w/2), (r*.78, w/2), (r*.74, w*.34), (r*.42, w*.30), (r*.30, w/2+.01), (0, w/2)], 'gomme', S_(24, 14, 9)); LOIN or [axe(x, y, z, [(0, q*(w/2+.012)), (r*.31, q*(w/2+.012)), (r*.43, q*w*.31), (r*.75, q*w*.35)], 'olive', S_(20, 12, 8)) for q in S2]
def outils(x, y, z, l=1.1):   # la pelle, la pioche
    T_([(x, y, z), (x, y, z-l)], .017, 'bois', 7); nappe([[P(x+u*(.055+.045*t)*(1 if t < .8 else .7), y+.012+.02*u*u, z+.02+.24*t) for u in np.linspace(-1, 1, 5)] for t in (0, .3, .8, 1)], 'acierf', double=True, L=9); T_([(x-.16, y, z-.25), (x-.16, y, z-l+.05)], .019, 'bois', 7); LOIN or T_([(x-.42, y+.02, z-.30), (x-.16, y+.045, z-.20), (x+.10, y+.02, z-.30)], [.010, .024, .010], 'acierf', 6, 4)
def mitrailleuse(x, y, z, k=1., a=.12):   # la .50 sur son pivot
    d = lambda t, h=0: (x, y+t*math.sin(a)+h, z+t*math.cos(a)); T_([(x, y-.30, z), (x, y, z)], .028*k, 'acierf', 8); B(x-.045, x+.045, z-.42*k, z+.22*k, y-.02, y+.10, 'acierf', .01); T_([d(.2*k, .04), d(1.25*k, .04)], .019, 'acierf', 8); T_([d(.22*k, .04), d(.62*k, .04)], .034, 'acierf', 9); B(x-.17, x-.05, z-.10, z+.14, y-.05, y+.10, 'olive2', .006); LOIN or [T_([(x+q*.03, y+.04, z-.42*k), (x+q*.09, y+.03, z-.50*k), (x+q*.09, y+.08, z-.52*k)], .010, 'acierf', 5) for q in S2]
def antenne(x, y, z, h=2.2): T_([(x, y, z), (x, y+.12, z)], .026, 'noir', 8); T_([(x, y+.1, z), (x, y+h*.6, z-.05), (x, y+h, z-.20)], [.010, .007, .004], 'acierf', 5, 4)
# ======================================================================= le char M4A2 « Sherman »
def sherman():
    G.objet(N('sherman')); X = 1.10
    for s in S2:
        x = s*X; Z = [-1.95, -1.42, -.42, .11, 1.11, 1.64]; chenille(x, .41, [(-2.45, .62, .30), (-1.95, .29, .275), (1.64, .29, .275), (2.32, .80, .32), (1.4, 1.00, .10), (-1.7, .98, .10)]); barbotin(x, .80, 2.32, .315, .33); galet(x, .62, -2.45, .285, .24); LOIN or [B(x-.04, x+.04, -2.45+.17*math.cos(a)-.03, -2.45+.17*math.cos(a)+.03, .62+.17*math.sin(a)-.03, .62+.17*math.sin(a)+.03, 'olive2', .004) for a in np.arange(6)*pi/3]
        for z in Z: galet(x, .29, z, .255, .23)
        for k in range(3):   # les trois bogies : le corps moulé, les ressorts en volute, le rouleau de retour
            zc = (Z[2*k]+Z[2*k+1])/2; xi = s*(X-.02); sections([(zc-.30, .40, .52, .13, .6, xi), (zc-.16, .34, .80, .16, .6, xi), (zc, .32, .90, .17, .6, xi), (zc+.16, .34, .80, .16, .6, xi), (zc+.30, .40, .52, .13, .6, xi)], 'olive2', S_(14, 9, 6)); disque(xi+s*.10, .93, zc-.18, .085, .28, 'acier', S_(14, 9, 6)); LOIN or [disque(xi+s*.165, .62, zc+q*.10, .055, .04, 'acierf', 12) for q in S2]; rivets([(xi+s*.17, y, zc+q*.05) for y in (.40, .50, .74, .82) for q in S2], .016, 'acier')
    c = lambda w, b, h, wh: [(w, b), (w, 1.02), (wh, 1.04), (wh, h-.10), (wh-.10, h)]
    coque([(-2.62, [(.86, .95), (.86, 1.02), (1.28, 1.04), (1.28, 1.68), (1.18, 1.78)]), (-2.50, c(.86, .50, 1.80, 1.31)), (1.05, c(.86, .44, 1.86, 1.31)), (1.35, c(.86, .44, 1.80, 1.31)), (2.30, [(.86, .44), (.86, 1.02), (1.31, 1.04), (1.31, 1.16), (1.21, 1.22)])], 'olive')
    # le carter de transmission en trois pièces boulonnées, son arrondi
    nappe([[P(x, .80+.40*math.sin(a), 2.28+.40*math.cos(a)) for a in np.linspace(-pi/2, pi/2+.35, S_(15, 9, 6))] for x in np.linspace(-.90, .90, S_(9, 5, 3))], 'olive3', vers='dehors', L=9); LOIN or [[nappe([[P(x+u*.028, .80+.43*math.sin(a), 2.28+.43*math.cos(a)) for a in np.linspace(-pi/2, pi/2+.2, 13)] for u in S2], 'olive', double=True, L=9), rivets([(x+u*.045, .80+.415*math.sin(a), 2.28+.415*math.cos(a)) for a in np.linspace(-1.2, 1.4, 8) for u in S2], .018, 'acier')] for x in (-.30, .30, -.88, .88)]
    gl = lambda x, t, e=0: (x, 1.80-.60*t+.045+e, 1.36+.93*t+.03+e*.6)
    for q in S2:   # les capots des pilotes, leurs trappes, les phares et leurs arceaux
        sections([(1.10, 1.62, 1.93, .30, .55, q*.50), (1.42, 1.50, 1.92, .30, .5, q*.50), (1.66, 1.42, 1.80, .29, .5, q*.50), (1.78, 1.40, 1.66, .26, .6, q*.50)], 'olive3', S_(16, 10, 6)); B(q*.50-.23, q*.50+.23, 1.02, 1.40, 1.925, 1.965, 'olive2', .012); LOIN or T_([(q*.42, 1.99, 1.2), (q*.42, 2.02, 1.2), (q*.58, 2.02, 1.2), (q*.58, 1.99, 1.2)], .011, 'acierf', 5); phare(q*.98, 1.42, 2.10); T_([(q*.60, .72, 2.68), (q*.60, .62, 2.78), (q*.60, .52, 2.68)], .030, 'acier', 8, 3)
    boule(*P(.50*-1, 1.42, 1.86), .14, 'olive2', (1, 1, 1), S_(14, 9, 6), S_(9, 6, 4)); T_([(-.50, 1.43, 1.92), (-.50, 1.46, 2.35)], .024, 'acierf', 8)
    for i in range(S_(7, 7, 0)):   # les patins de rechange sur le glacis
        x = -.24+i*.080; a, b = gl(x, .58), gl(x, .88); plaque([(x-.034, *a[1:]), (x+.034, *a[1:]), (x+.034, *b[1:]), (x-.034, *b[1:])], 'patin', -.05)
    B(-1.20, -.98, 1.95, 2.20, 1.30, 1.40, 'olive2'); bouquet(.25, 1.50, 1.90, 9, .17)
    # la plage arrière : les grilles du moteur, les outils, le câble, les sacs
    B(-.80, .80, -2.38, -1.42, 1.86, 1.90, 'olive2'); LOIN or [B(-.74, .74, z, z+.035, 1.90, 1.925, 'acierf', .003) for z in np.linspace(-2.32, -1.50, 13)]; outils(1.10, 1.90, -.95, 1.0); outils(-.98, 1.90, -.95, .9); rouleau(-.72, .72, 1.98, -2.50, .13); sac(-.95, 1.84, -2.32, 1.); sac(.98, 1.84, -2.30, .9, 'toile'); [jerrican(q*1.10, 1.84, -1.92) for q in S2]
    LOIN or T_([(1.33, 1.70, 1.0), (1.35, 1.62, .4), (1.35, 1.66, -.4), (1.35, 1.60, -1.2), (1.33, 1.70, -2.0)], .018, 'acier', 7, 6); [insigne(s*1.312, 1.42, -.55, .30, s) for s in S2]; rivets([(s*1.315, 1.10, z) for s in S2 for z in np.linspace(-2.4, 1.2, 15)], .013)
    # la tourelle moulée
    y = 1.86; axe_ = np.linspace(0, 1, 2); lathe(0, .15, y-.02, [(1.0, 0), (1.0, .07), (.96, .08)], 'olive2', S_(40, 24, 14), L=9, ferme=False)
    A = np.linspace(0, 2*pi, S_(45, 27, 15)); R = lambda a: 1.0+.10*math.cos(a)**2+.10*max(0, math.cos(a+pi))**3; nappe([[P(k*R(a)*math.sin(a)*.93, y+h+(.02 if k > .5 else 0)*math.cos(a), -.15+k*R(a)*math.cos(a)*1.02) for a in A] for k, h in ((.97, .06), (1.04, .20), (1.05, .36), (1.0, .55), (.90, .68), (.72, .76), (.40, .80), (.001, .81))], 'olive', vers='dehors', L=9)
    sections([(-1.78, y+.24, y+.58, .52, .6, 0), (-1.60, y+.18, y+.68, .62, .6, 0), (-1.0, y+.16, y+.74, .70, .6, 0)], 'olive', S_(18, 11, 7)); rouleau(-.55, .55, y+.42, -1.92, .12, 'toile2')
    sections([(.70, y+.12, y+.66, .62, .55, 0), (.98, y+.14, y+.62, .56, .5, 0), (1.06, y+.20, y+.56, .50, .5, 0)], 'olive3', S_(18, 11, 7)); sections([(1.02, y+.23, y+.53, .17, .8, 0), (1.22, y+.27, y+.50, .13, 1, 0)], 'olive2', S_(16, 10, 6)); T_([(0, y+.385, 1.15), (0, y+.40, 3.25)], .062, 'olive', 14); T_([(0, y+.40, 3.12), (0, y+.40, 3.27)], .075, 'olive2', 14); LOIN or T_([(0, y+.40, 3.262), (0, y+.40, 3.276)], .040, 'noir', 12); T_([(.27, y+.38, 1.05), (.27, y+.38, 1.32)], .020, 'acierf', 7)
    lathe(.38, .42, y+.74, [(.36, 0), (.36, .13), (.31, .15), (.27, .15), (.27, .02)], 'olive2', S_(26, 16, 9), L=9, ferme=False); [plaque([(.38+q*.05, y+.88, -.42-.28), (.38+q*.05, y+.88, -.42+.28), (.38+q*.34, y+1.10, -.42+.20), (.38+q*.34, y+1.10, -.42-.20)], 'olive2', .03) for q in (1,)]; plaque([(.12, y+.90, -.14), (.62, y+.90, -.14), (.55, y+1.16, -.05), (.18, y+1.16, -.05)], 'olive2', .03)
    B(-.62, -.18, -.52, -.08, y+.76, y+.80, 'olive2'); lathe(-.45, -.35, y+.70, [(.12, 0), (.12, .10), (.07, .15), (0, .15)], 'olive3', S_(14, 9, 6), L=9); mitrailleuse(.38, y+1.22, -.02, 1.); antenne(-.52, y+.72, -1.25, 2.4); bouquet(-.18, y+.80, .40, 7, .13); LOIN or [T_([(q*.98, y+.22, -.3), (q*1.05, y+.26, -.3), (q*1.05, y+.26, -.6), (q*.98, y+.22, -.6)], .012, 'acierf', 5) for q in S2]
# ======================================================================= le half-track M3
def pneu(r, l, m='olive', n=8, cran=30):   # une roue, axe en x, centrée : le pneu à crampons, le voile bombé, les écrous
    s = S_(34, 20, 12); axe(0, 0, 0, [(r*.60, -l*.42), (r*.72, -l*.50), (r*.92, -l*.50), (r*.985, -l*.34), (r, 0), (r*.985, l*.34), (r*.92, l*.50), (r*.72, l*.50), (r*.60, l*.42)], 'gomme', s); [axe(0, 0, 0, [(r*.61, q*l*.42), (r*.60, q*l*.34), (r*.40, q*l*.18), (r*.30, q*l*.30), (r*.20, q*l*.46), (0, q*l*.48)], m, s) for q in S2]
    if LOIN: return
    for i in range(S_(cran, cran//2, 0)): a = i*2*pi/S_(cran, cran//2, 1); [G.add([P(q*x, r*k*math.sin(a+d), r*k*math.cos(a+d)) for x, k, d in ((l*.05, 1.0, 0), (l*.05, 1.0, .09), (l*.46, .93, .16), (l*.46, .93, .07), (l*.05, 1.03, .01), (l*.05, 1.03, .08), (l*.44, .965, .15), (l*.44, .965, .08))], [np.array([[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'gomme', L=9) for q in S2]
    [boule(*P(q*l*.27, r*.30*math.sin(a), r*.30*math.cos(a)), r*.035, 'acier', nu=6, nv=4) for a in np.arange(n)*2*pi/n for q in S2]
def aile(x, y, z, r, w, a0, a1, m='olive', e=.02): nappe([[P(x+u*w/2, y+r*math.sin(a), z+r*math.cos(a)) for u in S2] for a in np.linspace(a0, a1, S_(13, 8, 5))], m, double=True, L=9); LOIN or [T_([(x+u*w/2, y+r*math.sin(a), z+r*math.cos(a)) for a in np.linspace(a0, a1, 9)], .010, m, 5) for u in S2]
def halftrack():
    G.objet(N('halftrack'))
    for s in S2:
        x = s*.94; chenille(x, .31, [(-2.70, .50, .27), (-2.25, .20, .165), (-1.05, .20, .165), (-.55, .56, .27), (-1.6, .84, .06)], .105, .022); barbotin(x, .56, -.55, .265, .20, 11); galet(x, .50, -2.70, .25, .20); [galet(x+q*.08, .205, z, .150, .09) for z in (-2.25, -1.85, -1.45, -1.05) for q in S2]; sections([(-2.05, .26, .46, .06, .6, x), (-1.65, .30, .72, .09, .6, x), (-1.25, .26, .46, .06, .6, x)], 'olive2', S_(12, 8, 5)); B(x-.17, x+.17, -2.95, -.35, .89, .93, 'olive')
        # l'aile avant, le marchepied, le coffre
        aile(x-.01*s, .46, 1.62, .60, .36, .15, 2.75); B(x-.17, x+.17, .10, 1.05, .56, .60, 'olive2'); phare(s*.70, 1.22, 2.02, .08); insigne(s*1.112, 1.50, -1.35, .26, s)
        plaque([(s*1.10, .93, .30), (s*1.10, .93, -2.85), (s*1.10, 1.92, -2.85), (s*1.10, 1.92, .10)], 'olive', .03*s); plaque([(s*1.10, .72, .98), (s*1.10, .72, .32), (s*1.10, 1.92, .32), (s*1.10, 1.92, .78)], 'olive3', .032*s); rivets([(s*1.115, y, z) for z in np.linspace(-2.75, .1, 14) for y in (.98, 1.87)]+[(s*1.115, y, z) for z in (.38, .74) for y in np.linspace(.85, 1.85, 6)], .014)
        T_([(s*1.17, 1.30, -2.75), (s*1.17, 1.30, -.9)], .011, 'olive2', 6); LOIN or [T_([(s*1.12, 1.30, z), (s*1.17, 1.30, z)], .010, 'olive2', 5) for z in (-2.7, -1.8, -.95)]; [disque(s*1.17, 1.13, z, .125, .07, 'olive3', S_(16, 10, 6)) for z in (-2.45, -2.14, -1.83)]; jerrican(s*1.22, .92, -.12); rouleau(s*1.17, s*1.17+.001, 1.70, -.4, .10) if False else T_([(s*1.20, 1.62, -.70), (s*1.21, 1.64, -1.3), (s*1.20, 1.60, -1.9)], .105, 'toile' if s > 0 else 'toile2', 12, 4)
    # la caisse, le plancher, les bancs, l'arrière et ses sacs
    B(-1.10, 1.10, -2.88, .95, .86, .93, 'olive2'); plaque([(-1.10, .93, -2.86), (1.10, .93, -2.86), (1.10, 1.92, -2.86), (-1.10, 1.92, -2.86)], 'olive', .03); [B(q*.62, q*1.06, -2.80, -.40, 1.26, 1.32, 'toile2', .01) for q in S2]; [B(q*.60, q*.64, -2.80, -.40, .93, 1.28, 'olive2') for q in S2]; B(-.42, .42, -2.96, -2.86, .95, 1.80, 'olive3'); [sac(q*.78, 1.30, -3.00, 1.1, 'toile' if q > 0 else 'toile2') for q in S2]; [jerrican(q*.62, .86, -3.06, pi/2) for q in S2]
    # le capot blindé, la calandre à volets, le rouleau, le pare-chocs
    coque([(.98, [(.66, .72), (.66, 1.40), (.46, 1.56)]), (2.10, [(.60, .70), (.60, 1.28), (.42, 1.42)])], 'olive'); LOIN or [plaque([(-.50, .78+.085*i, 2.10), (.50, .78+.085*i, 2.10), (.50, .84+.085*i, 2.155), (-.50, .84+.085*i, 2.155)], 'olive2', .012) for i in range(6)]; rivets([(q*.665, y, z) for q in S2 for y in (.80, 1.35) for z in np.linspace(1.08, 2.0, 6)]); T_([(0, 1.565, 1.0), (0, 1.43, 2.08)], .014, 'olive2', 6)
    B(-1.02, 1.02, 2.30, 2.40, .52, .68, 'olive2'); disque(0, .52, 2.62, .16, 1.70, 'olive3', S_(22, 14, 8)); [T_([(q*.92, .52, 2.62), (q*.92, .56, 2.35)], .035, 'olive2', 8) for q in S2]; LOIN or [disque(x_, .52, 2.62, .168, .03, 'olive2', 22) for x_ in (-.6, -.2, .2, .6)]
    plaque([(-1.08, 1.40, .98), (1.08, 1.40, .98), (1.06, 1.95, .74), (-1.06, 1.95, .74)], 'olive', .035); plaque([(-1.02, 1.97, .76), (1.02, 1.97, .76), (1.02, 2.02, 1.24), (-1.02, 2.02, 1.24)], 'olive3', .03); [B(q*.18, q*.82, 1.18, 1.22, 2.055, 2.075, 'noir', .003) for q in S2]; [B(q*.16, q*.86, .85, .87, 1.62, 1.78, 'verre', .003) for q in S2]
    LOIN or (T_([(-.45+.19*math.cos(a), 1.50+.16*math.sin(a), .52-.10*math.sin(a)) for a in np.linspace(0, 2*pi, 21)], .014, 'noir', 6), T_([(-.45, 1.50, .52), (-.45, 1.20, .80)], .018, 'noir', 6)); [B(q*.18, q*.78, -.10, .32, 1.10, 1.24, 'toile2', .02) for q in S2]; [B(q*.18, q*.78, -.16, -.08, 1.20, 1.66, 'toile2', .02) for q in S2]
    # l'anneau de la mitrailleuse, les arceaux
    T_([(.42+.40*math.cos(a), 2.18, .10+.40*math.sin(a)) for a in np.linspace(0, 2*pi, S_(29, 17, 10))], .030, 'olive2', 8); [T_([(.42+.40*math.cos(a), 2.18, .10+.40*math.sin(a)), (.42+.46*math.cos(a), 1.90, .10+.44*math.sin(a))], .020, 'olive2', 6) for a in (.3, 2.6, 4.7)]; mitrailleuse(.42, 2.48, .40, .95, .10); antenne(-.98, 1.92, -2.6, 2.2); bouquet(0, 1.53, 1.45, 11, .20); bouquet(-.75, 1.95, -2.80, 6, .11)
# ======================================================================= l'automitrailleuse M8
def am():
    G.objet(N('am')); c = lambda w, b, m_, h, wh, t: [(w, b), (wh, m_), (wh, m_+.25), (t, h)]
    coque([(-2.42, [(.52, .72), (.80, .92), (.80, 1.22), (.62, 1.38)]), (-2.10, c(.62, .52, .92, 1.46, .92, .72)), (-.30, c(.62, .48, .92, 1.56, .95, .84)), (1.10, c(.62, .48, .92, 1.56, .95, .80)), (1.75, c(.60, .52, .92, 1.34, .88, .66)), (2.35, [(.34, .62), (.58, .88), (.58, .98), (.40, 1.06)])], 'olive')
    for s in S2:
        aile(s*1.08, .50, 1.55, .66, .36, .10, 2.7); aile(s*1.08, .50, -.72, .66, .36, .5, 1.62); aile(s*1.08, .50, -1.82, .66, .36, 1.52, 2.8); B(s*.90, s*1.26, -1.82, -.72, 1.155, 1.175, 'olive'); B(s*.92, s*1.24, -.25, 1.02, .68, 1.12, 'olive3', .02); rivets([(s*1.245, y, z) for y in (.74, 1.06) for z in np.linspace(-.18, .95, 6)]); phare(s*.62, 1.30, 1.98, .075); insigne(s*1.243, .90, .40, .20, s); B(s*.10, s*.52, 1.30, 1.62, 1.50, 1.70, 'olive3', .03); B(s*.18, s*.44, 1.62, 1.635, 1.56, 1.62, 'noir', .002)
    outils(.86, 1.42, -.9, .9); rouleau(-.6, .6, 1.52, -2.18, .12); [jerrican(q*.35, .95, -2.56, pi/2) for q in S2]; sac(-.70, 1.44, -1.75, .9); LOIN or [B(-.50, .50, z, z+.03, 1.47, 1.495, 'acierf', .003) for z in np.linspace(-1.95, -1.15, 11)]
    y = 1.56; A = np.arange(S_(20, 12, 8)); n = len(A); nappe([[P(r*math.sin(a*2*pi/n), y+h, .12+r*math.cos(a*2*pi/n)) for a in A] for r, h in ((.80, 0), (.82, .10), (.74, .52), (.70, .52), (.72, .10))], 'olive', ferme=True, double=True, L=9); sections([(.62, y+.12, y+.46, .34, .55, 0), (.92, y+.15, y+.43, .26, .5, 0)], 'olive3', S_(16, 10, 6)); T_([(0, y+.29, .85), (0, y+.31, 2.15)], .040, 'olive2', 12); T_([(0, y+.31, 2.02), (0, y+.31, 2.17)], .052, 'olive2', 12); T_([(.20, y+.29, .85), (.20, y+.30, 1.12)], .018, 'acierf', 7); mitrailleuse(0, y+.86, -.52, .85); antenne(.60, 1.5, -1.6, 2.3); bouquet(-.15, 1.58, 1.10, 8, .15)
# ======================================================================= la jeep
def jeep():
    G.objet(N('jeep')); X = .74; B(-.60, .60, -1.42, .52, .50, .56, 'olive2'); [B(q*.36, q*.42, -1.60, 1.62, .40, .50, 'olive2') for q in S2]
    for s in S2:   # les flancs échancrés, l'aile avant plate, le passage de roue
        x = s*X; Q = [(-1.52, .56), (-1.52, 1.06), (-.62, 1.06), (-.52, .98), (-.45, .72), (-.38, .66), (.28, .66), (.38, .72), (.48, 1.02), (.56, 1.06), (.72, 1.06), (.72, .56)]; [G.add([P(x+d, y, z) for z, y in Q], [np.arange(len(Q))[None]], 'olive', L=9) for d in (0, -s*.03)]; nappe([[P(x-(1-u)*s*.03, y, z) for z, y in Q+Q[:1]] for u in (0, 1)], 'olive', double=True, L=9); T_([(x, y+.008, z) for z, y in Q[1:10]], .012, 'olive2', 6)
        plaque([(s*.44, 1.00, .70), (s*.76, .98, .70), (s*.76, .97, 1.62), (s*.44, .99, 1.62)], 'olive', .025*s); plaque([(s*.44, .99, 1.62), (s*.76, .97, 1.62), (s*.76, .72, 1.72), (s*.44, .74, 1.72)], 'olive', .025*s); plaque([(s*.76, .98, .70), (s*.76, .97, 1.62), (s*.76, .88, 1.64), (s*.76, .62, .74)], 'olive', .02*s) if False else None
        B(s*.44, s*.74, -1.40, -.62, .98, 1.02, 'olive2', .01); insigne(s*(X+.002), .84, -1.02, .13, s)
    coque([(.72, [(.52, .60), (.52, 1.04), (.40, 1.12)]), (1.58, [(.44, .60), (.44, 1.00), (.34, 1.06)])], 'olive'); T_([(0, 1.125, .74), (0, 1.065, 1.57)], .010, 'olive2', 5)
    # la calandre emboutie à neuf fentes, les phares, le pare-chocs
    B(-.60, .60, 1.58, 1.61, .60, 1.04, 'olive'); LOIN or [B(-.27+.0675*i-.014, -.27+.0675*i+.014, 1.608, 1.618, .66, .98, 'noir', .002) for i in range(9)]; [phare(q*.42, .90, 1.62, .078) for q in S2]; [boule(*P(q*.50, .72, 1.62), .035, 'phare', nu=9, nv=6) for q in S2]; B(-.72, .72, 1.74, 1.80, .46, .60, 'olive2'); [T_([(q*.30, .54, 1.60), (q*.30, .54, 1.76)], .030, 'olive2', 7) for q in S2]
    # le pare-brise, le volant, les sièges, la banquette
    [T_([(q*.70, 1.06, .72), (q*.68, 1.55, .58)], .020, 'olive2', 8) for q in (-1, 0, 1)]; T_([(-.68, 1.55, .58), (.68, 1.55, .58)], .020, 'olive2', 8); T_([(-.70, 1.12, .70), (.70, 1.12, .70)], .020, 'olive2', 8); [plaque([(q*.03, 1.14, .695), (q*.67, 1.14, .695), (q*.66, 1.53, .585), (q*.03, 1.53, .585)], 'verre', .004) for q in S2]
    T_([(-.34+.19*math.cos(a), 1.12+.15*math.sin(a), .34-.12*math.sin(a)) for a in np.linspace(0, 2*pi, S_(23, 13, 8))], .013, 'noir', 7); T_([(-.34, 1.12, .34), (-.34, .74, .62)], .016, 'noir', 6); LOIN or [T_([(-.34, 1.12, .34), (-.34+.18*math.cos(a), 1.12+.14*math.sin(a), .34-.11*math.sin(a))], .007, 'acier', 4) for a in (0, 2.1, 4.2)]
    for q in S2: B(q*.14, q*.58, -.42, .02, .66, .78, 'toile2', .025); B(q*.14, q*.58, -.50, -.42, .74, 1.14, 'toile2', .025); T_([(q*.15, .60, -.46), (q*.15, 1.14, -.49), (q*.57, 1.14, -.49), (q*.57, .60, -.46)], .012, 'olive2', 6)
    B(-.42, .42, -1.32, -.94, .70, .82, 'toile2', .025); B(-.42, .42, -1.42, -1.34, .78, 1.14, 'toile2', .025); [T_([(q*.70, 1.05, -1.20), (q*.74, 1.14, -1.45), (q*.74, 1.13, -.80)], .014, 'olive2', 6, 3) for q in S2]
    # l'arrière : la tôle, la roue de secours, le jerrican, les outils au flanc
    B(-X, X, -1.55, -1.51, .52, 1.06, 'olive'); jerrican(-.44, .58, -1.66, 0)
    with G.at(*P(.22, .84, -1.68), rz=pi/2): pneu(.34, .16, 'olive2', 5, 26)
    T_([(-.77, .82, .62), (-.77, .80, -.35)], .015, 'bois', 6); LOIN or T_([(-.785, .90, -.30), (-.785, .80, -.36), (-.785, .74, -.30)], .022, 'acierf', 6, 3); antenne(-.66, 1.06, -1.45, 1.7); bouquet(0, 1.09, 1.15, 10, .18)
# ======================================================================= la motocyclette de liaison
def moto():
    G.objet(N('moto')); q_ = lambda *a: [(0, *a)]
    T_([(0, .92, .46), (0, .86, .10), (0, .58, -.38)], .020, 'olive2', 9, 3); T_([(0, .84, .46), (0, .34, .24), (0, .30, -.16), (0, .36, -.62)], .020, 'olive2', 9, 4); [T_([(s*.06, .36, -.66), (s*.09, .55, -.40), (s*.04, .72, -.10)], .015, 'olive2', 8, 3) for s in S2]
    for s in S2: T_([(s*.075, .34, .74), (s*.075, .62, .62), (s*.07, .98, .47)], .019, 'olive2', 9); T_([(s*.055, .50, .68), (s*.055, .98, .50)], .012, 'chrome', 7); T_([(s*.03, 1.02, .45), (s*.22, 1.08, .40), (s*.38, 1.03, .22), (s*.40, 1.02, .08)], .014, 'olive2', 8, 4); T_([(s*.39, 1.022, .20), (s*.40, 1.02, .06)], .020, 'noir', 8); T_([(s*.10, .30, -.02), (s*.26, .29, .02)], .020, 'noir', 7); T_([(s*.10, .34, -.62), (s*.10, .20, -.62)], .014, 'olive2', 6)
    sections([(.42, .84, .93, .04, 1, 0), (.36, .74, 1.0, .11, .8, 0), (.14, .72, 1.01, .145, .75, 0), (-.06, .74, .95, .09, .8, 0), (-.14, .76, .88, .03, 1, 0)], 'olive', S_(20, 12, 8)); disque(0, .985, .20, .035, .02, 'chrome', 12)
    sections([(-.52, .82, .90, .05, 1, 0), (-.46, .80, .94, .15, .8, 0), (-.30, .80, .92, .165, .8, 0), (-.14, .81, .90, .09, .9, 0), (-.04, .83, .88, .03, 1, 0)], 'cuir', S_(18, 11, 7)); [T_([(s*.10, .80, -.44), (s*.10, .68, -.44)], .020, 'acier', 7) for s in S2]
    for z, a in ((.10, .40), (-.08, -.40)):   # les deux cylindres en V et leurs ailettes
        d = np.array([math.cos(a), math.sin(a)]); LOIN or [(lambda o: G.at(*P(0, o[0], o[1]), rx=a).__enter__())(np.array([.42, .01])+d*(.03+.030*k)) and None for k in ()]; b0 = np.array([.42, .01]); T_([(0, *(b0)), (0, *(b0+d*.27))], .060, 'acierf', 12); LOIN or [T_([(0, *(b0+d*t)), (0, *(b0+d*(t+.008)))], .088, 'acier', 14) for t in np.linspace(.05, .26, 8)]
    disque(0, .38, .01, .125, .16, 'acier', S_(20, 12, 8)); sections([(-.32, .30, .46, .07, .7, 0), (-.14, .28, .48, .08, .7, 0)], 'acierf', S_(12, 8, 5)); T_([(.10, .56, .12), (.13, .34, .06), (.13, .28, -.3), (.13, .32, -.82)], .024, 'acierf', 9, 4); T_([(.13, .30, -.40), (.13, .32, -.88)], .040, 'acierf', 10)
    aile(0, .33, .74, .385, .13, .25, 2.75); aile(0, .33, -.66, .385, .14, .55, 3.0); phare(0, .96, .62, .085); B(-.05, .05, -1.03, -1.01, .55, .60, 'rouge', .004)
    for s in S2: sections([(-.98, .50, .74, .055, .6, s*.17), (-.94, .44, .78, .075, .5, s*.17), (-.58, .44, .78, .075, .5, s*.17), (-.54, .50, .74, .055, .6, s*.17)], 'cuir', S_(14, 9, 6)); LOIN or [T_([(s*.25, .46, z), (s*.255, .70, z), (s*.20, .79, z)], .008, 'noir', 4, 3) for z in (-.86, -.66)]
    B(-.16, .16, -.98, -.58, .775, .79, 'olive2'); nappe([[P(x*(.24-.05*t*t), 1.02+.44*t, .52-.10*t+.05*abs(x)*-1) for x in np.linspace(-1, 1, S_(9, 6, 4))] for t in np.linspace(0, 1, S_(6, 4, 3))], 'verre', double=True, L=9); bouquet(0, 1.06, .40, 5, .07)
def roues():
    for n, r, l, k, c in (('r_ht', .46, .24, 6, 30), ('r_am', .50, .26, 6, 28), ('r_jeep', .36, .17, 5, 26)): G.objet(N(n)); pneu(r, l, 'olive', k, c)
    G.objet(N('r_moto')); s = S_(34, 20, 12); r = .33; axe(0, 0, 0, [(r-.055, -.030), (r-.025, -.042), (r, -.012), (r, .012), (r-.025, .042), (r-.055, .030), (r-.055, -.030)], 'gomme', s); axe(0, 0, 0, [(r-.050, -.032), (r-.066, -.026), (r-.070, 0), (r-.066, .026), (r-.050, .032)], 'olive2', s); disque(0, 0, 0, .07, .11, 'olive2', S_(16, 10, 6)); LOIN or [T_([(q*.035, .06*math.sin(a+.5*q), .06*math.cos(a+.5*q)), (0, (r-.066)*math.sin(a), (r-.066)*math.cos(a))], .0028, 'chrome', 3) for i, a in enumerate(np.arange(S_(32, 20, 1))*2*pi/S_(32, 20, 1)) for q in ((1,) if i % 2 else (-1,))]
def tout(loin):
    global LOIN, R_, FIN_
    LOIN = loin; R_ = np.random.default_rng(44); sculpt.FIN = .5 if (loin or MOB) else 1.; FIN_ = not loin and not MOB; [globals()[q]() for q in os.environ.get('PIECES', 'sherman,halftrack,am,jeep,moto,roues').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition('vehicules', sols=dict(r_ht=None, r_am=None, r_jeep=None, r_moto=None, r_ht_l=None, r_am_l=None, r_jeep_l=None, r_moto_l=None), r_l=.04, clair=.22, sol0=0)

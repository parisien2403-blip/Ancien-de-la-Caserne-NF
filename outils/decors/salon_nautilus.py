# L'intérieur du Nautilus : le grand salon du capitaine Nemo (la grande baie, la bibliothèque, l'orgue, la fontaine au bénitier, les vitrines, la voûte aux verrières) et sa coursive ; modelé et éclairé d'avance : L les lampes, J la mer par la baie
#   python salon_nautilus.py <dossier> [échantillons] [leger|compte]     Repère : x du jeu (l'orgue vers +x), y = -z du jeu (la baie vers +y), le sol à 0
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from math import atan2, hypot
LOIN = LOIN or MOB; S2 = (1, -1); LX, LZ, HM, HV = 7., 3., 3.4, 1.65; RB, YB2 = 1.55, 1.65
# la famille de chaque matière (k), lue par la lumière du jeu : 0 mat, 1 bois ciré, 2 velours, 3 or poli, 4 bronze, 5 cuir et laque, 6 ce qui éclaire, 7 nacre et marbre, 8 parquet ciré
def m_(n, c, k, **o): mat(n, c, rough=.8, **o); MAT[n]['k'] = k
for n, c in (('pal', '#54281a'), ('pal2', '#6c3620'), ('pal3', '#3c1b12'), ('lou', '#8a5430')): m_(n, c, 1, tex='veine', ech=.55); m_(n+'h', c, 1, tex='veine', ech=.55)
for n, c in (('or1', '#d9a548'), ('or2', '#b8842f'), ('lai', '#c99a4a')): m_(n, c, 3)
for n, c in (('brz', '#5a3a24'), ('brz2', '#7a5030'), ('fer', '#33302e'), ('cui', '#8a4a2c')): m_(n, c, 4)
for n, c in (('vel', '#8c1220'), ('vel2', '#a81c2a'), ('velb', '#17405a'), ('gal', '#d0a050')): m_(n, c, 2)
for n, c in (('laq', '#1c4a4a'), ('laqf', '#123234'), ('cuir', '#5c1a16'), ('ebn', '#1a1210'), ('ivo', '#efe4c8')): m_(n, c, 5)
m_('dam', '#2f6a66', 0, tex='damas', ech=.9); m_('pap', '#efe2c0', 0); m_('cire', '#f4e6c4', 0); m_('feutre', '#1c3c34', 2); m_('corde', '#c8a868', 0)
for n, c in (('lum', '#ffdca0'), ('flam', '#ffc060'), ('opa', '#ffe8c0')): m_(n, c, 6)
for n, c in (('nac', '#f0dccc'), ('nac2', '#e8b8a0'), ('mar', '#e6dcca'), ('mar2', '#46605a'), ('cor', '#d8442c'), ('cor2', '#f0a0a0'), ('per', '#fff4ea'), ('coq', '#c88a54'), ('coq2', '#7a3a24'), ('eau', '#5ad0c8')): m_(n, c, 7)
for i, c in enumerate(('#6a1c1a', '#1f3a2e', '#20284a', '#6e4420', '#4a1826', '#7c5a2a', '#2e201a', '#3e4a3c')): m_('liv%d' % i, c, 5)
m_('at', '#ffffff', 0, tex='nautilus'); m_('atb', '#ffffff', 5, tex='nautilus'); m_('par', '#ffffff', 8, tex='nautilus'); m_('tap', '#ffffff', 2, tex='nautilus'); m_('peau', '#ffffff', 5, tex='nautilus')
AT = lambda px, py, w, h: (lambda a, b: ((px+w*a)/2048, 1-(py+h*(1-b))/2048))
def img(px, py, w, h, P, m='at', e=.006, vers=None, n=(5, 4)):   # un morceau de la planche peinte tendu sur P(a, b)
    f = AT(px, py, w, h); A, B = np.linspace(0, 1, n[0]), np.linspace(0, 1, n[1]); nappe([[P(a, b) for a in A] for b in B], m, uv=[f(e+(1-2*e)*a, e+(1-2*e)*b) for b in B for a in A], vers=vers, L=9)
def pl(x0, x1, y0, y1, z0, z1, m, b=.006, L=.6): bx(x0, x1, y0, y1, z0, z1, m, b, L)
def volu(cx, y, cz, r, a0, s, e, m, tours=1.35, n=None, dep=0): t = np.linspace(0, 1, n or F_(20 if r < .12 else 28, 11)); q = r*(1-t)**1.15; P = [(cx+a*cos(a0+s*b*tours*2*pi), y-dep*sin(pi*b), cz+a*sin(a0+s*b*tours*2*pi)) for a, b in zip(q, t)]; tube(P, e*(.6+.5*np.sin(pi*np.clip(t*1.05+.05, 0, 1))), m, 5 if r < .12 else F_(7, 4)); boule(cx, y-dep*0, cz, e*1.9, m, nu=7, nv=4)
def feu_(x, y, z, a, l, w, m, dy=.03):   # une feuille d'algue en applique (plan x, z)
    T = np.linspace(0, 1, F_(7, 5)); d = A_(cos(a), 0, sin(a)); n = A_(-sin(a), 0, cos(a)); nappe([[tuple(A_(x, y, z)+d*l*t+n*(s*w*sin(pi*t**.8)*.5+.10*l*sin(t*3))-A_(0, dy*(1-abs(s))*sin(pi*t)+.004, 0)) for s in (-1, -.5, 0, .5, 1)] for t in T], m, vers=(0, -1, 0), L=9)
def rinceau(x0, x1, z, h, y, m, n=None):   # un rinceau d'algues qui court, en relief
    n = n or max(1, round((x1-x0)/(h*2.1))); p = (x1-x0)/n; tube([(x0+p*n*t, y-.006, z+h*.20*sin(t*n*pi*1.0)*(1)) for t in np.linspace(0, 1, F_(12, 6)*n+1)], h*.040, m, F_(6, 4))
    for i in range(n):
        s = 1 if i % 2 == 0 else -1; cx = x0+(i+.5)*p; volu(cx, y, z-s*h*.10, h*.34, s*2.4, s, h*.045, m, dep=.004); LOIN or [feu_(cx+q*p*.34, y, z+s*h*(.16 if q > 0 else -.02), s*(pi/2-q*.7), h*.34, h*.16, m, .012) for q in S2]
def coquille(x, y, z, r, m, n=9, dy=.35, rx=0):   # une coquille Saint-Jacques, en applique : l'ombilic en bas
    A = np.linspace(-1.25, 1.25, n*(4 if r < .13 else F_(6, 3))+1 if not LOIN else n*2+1); T = np.linspace(.06, 1, 5 if r < .13 else F_(8, 5)); nappe([[(x+r*t*sin(a)*(1+.03*cos(a*n*2.51)), y-r*dy*sin(pi*t*.86+.1)*(1-.12*(a/1.25)**2)-r*.05*cos(a*n*2.51)*t, z+r*t*cos(a)*1.02) for a in A] for t in T], m, vers=(0, -1, .1), L=9); [boule(x+s*r*.17, y-r*.10, z+r*.03, r*.13, m, (1.3, .7, .7), 8, 5) for s in S2]
def nautile_(x, y, z, r, m, ep=.42, sy=1, rz=0, rx=0, m2=None, tours=2.4):   # un vrai nautile enroulé, dans le plan (x, z)
    with G.at(x, y, z, rz=rz, rx=rx):
        A = np.linspace(-tours*2*pi, 0, F_(64, 30)); R_1 = r*np.exp(.178*A); C = A_(0, 0, 0); P = []; W_ = np.linspace(0, 2*pi, F_(15, 9))
        for a, q in zip(A, R_1): c = A_(q*.60*cos(a), 0, q*.60*sin(a)); d = A_(cos(a), 0, sin(a)); P.append([tuple(c+d*q*.42*cos(w)+A_(0, sy*q*ep*sin(w), 0)) for w in W_])
        nappe(P, m, vers='dehors', L=9)
        if m2: [tube([tuple(A_(*P[i][j])*1.0+(A_(*P[i][j])-A_(R_1[i]*.6*cos(A[i]), 0, R_1[i]*.6*sin(A[i])))*.03) for j in range(0, len(W_)//2+1)], r*.018, m2, 4) for i in range(len(A)-F_(24, 11), len(A)-1, F_(3, 2))]
def perles(P, r, m, n): P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; [boule(*[np.interp(q, d, P[:, k]) for k in range(3)], r, m, nu=5, nv=3) for q in np.linspace(0, d[-1], n)]
def cadre_(x, z, w, h, px, py, pw, ph, y=0, m='or1', inc=.04, ep=.10):   # un tableau : la toile, le grand cadre doré sculpté
    img(px, py, pw, ph, lambda a, b: (x-w/2+w*a, y-.035-inc*b, z-h/2+h*b), 'at', vers=(0, -1, 0), n=(F_(9, 5), F_(7, 4)))
    q = [(x-w/2, z-h/2), (x+w/2, z-h/2), (x+w/2, z+h/2), (x-w/2, z+h/2)]; e = ep; PRO = [(.004, .03), (-.10*e, .045), (-.18*e, .040), (-.30*e, .052), (-.62*e, .085), (-.80*e, .088), (-.92*e, .070), (-e, .045), (-e, 0)]
    with G.at(0, y, 0): profil(q, PRO, m, L=9)
    [coquille(x+a*(w/2+e*.45), y-.075, z+b*(h/2+e*.45)-.02, e*.62, m, 5, .3) for a in S2 for b in S2]
    if not LOIN: [rinceau(x-w/2+.06, x+w/2-.06, z+b*(h/2+e*.55), e*.62, y-.088, m) for b in S2]; perles([(x-w/2-.012, y-.050, z-h/2-.012), (x+w/2+.012, y-.050, z-h/2-.012), (x+w/2+.012, y-.050, z+h/2+.012), (x-w/2-.012, y-.050, z+h/2+.012), (x-w/2-.012, y-.050, z-h/2-.012)], .0065, m, int((w+h)*2/F_(.042, .09)))
def capiton(P, nu, nv, m, dep, vers, bout='or2', grille=None):   # le capitonné : P(a, b, h) donne un point ; des losanges et leurs boutons
    gu, gv = grille or (F_(nu*7, nu*4), F_(nv*7, nv*4)); A, B = np.linspace(0, 1, gu+1), np.linspace(0, 1, gv+1)
    f = lambda a, b: min(1, (abs(sin(pi*(a*nu+b*nv)/1.))*abs(sin(pi*(a*nu-b*nv)/1.)))**.42*1.05); nappe([[P(a, b, dep*f(a, b)) for a in A] for b in B], m, vers=vers, L=9)
    [boule(*P(i/(2*nu)*1., j/(2*nv), dep*.10), .011, bout, nu=7, nv=4) for j in range(1, 2*nv) for i in range(1, 2*nu) if (i+j) % 2 == 0 and (i % 2 == 0) == (j % 2 == 0) and (i % 2 == 0)] if not LOIN else 0
FACES = dict(baie=(0, LZ, 0, LX), bib=(0, -LZ, pi, LX), orgue=(LX, 0, -pi/2, LZ), fond=(-LX, 0, pi/2, LZ)); mur = lambda n: G.at(FACES[n][0], FACES[n][1], 0, rz=FACES[n][2])
RIB = (-5.6, -4., -2.4, -.8, .8, 2.4, 4., 5.6); V_ = lambda x, t, h=0: (x, (LZ-h)*cos(t), HM+(HV-h)*sin(t)); PORTE = (-2.62, -1.64, 2.05)   # la porte, en z du jeu
# ================================================================== la coque de la pièce : le parquet, les murs, la voûte
objet('sol'); X_ = np.arange(-7, 7); Y_ = np.arange(-3, 3)
for x in X_:
    for y in Y_: f = AT(0, 1652, 396, 396); n = F_(6, 3); T = np.linspace(0, 1, n+1); nappe([[(x+a, y+b, 0) for a in T] for b in T], 'par', uv=[f(.004+.992*(a if (x+y) % 2 else b), .004+.992*(b if (x+y) % 2 else a)) for b in T for a in T], vers=(0, 0, 1), L=9)
r_ = AT(1024, 860, 448, 448); T = np.linspace(0, 2*pi, F_(49, 29)); Q = np.linspace(0, 1, F_(8, 5)); nappe([[(1.02*q*cos(a), 2.0-.18+1.02*.82*q*sin(a)*0+1.0*q*sin(a)*.0+.0, .004) for a in T] for q in Q], 'par') if False else None
nappe([[(4.75+.95*q*cos(a), .95+.95*q*sin(a), .005) for a in T] for q in Q], 'par', uv=[r_(.5+.485*q*cos(a), .5+.485*q*sin(a)) for q in Q for a in T], vers=(0, 0, 1), L=9)   # la rose des vents, à l'avant
objet('tapis'); f = AT(0, 0, 1200, 800); A, B = np.linspace(0, 1, F_(56, 26)), np.linspace(0, 1, F_(38, 18)); g_ = lambda a, b: .016+.004*bruit(A_([a*9, b*7, 3]).reshape(1, 3))[0]
nappe([[(-3.9+5.4*a, -2.15+3.6*b, g_(a, b)) for a in A] for b in B], 'tap', uv=[f(.003+.994*a, .004+.992*b) for b in B for a in A], vers=(0, 0, 1), L=9)
for x, s in ((-3.9, -1), (1.5, 1)): [tube([(x, -2.15+3.6*(i+.5)/F_(150, 60), .012), (x+s*(.055+.02*R_.random()), -2.15+3.6*(i+.5)/F_(150, 60)+R_.normal(0, .008), .006)], .006, 'corde', 4) for i in range(F_(150, 60))]
objet('murs')
def pan(u0, u1, z0, z1, m, y=0, pas=.22, trou=None):
    nu, nz = max(2, int((u1-u0)/pas*F_(1, .55))+1), max(2, int((z1-z0)/pas*F_(1, .55))+1); nappe([[(u, y, z) for u in np.linspace(u0, u1, nu)] for z in np.linspace(z0, z1, nz)], m, vers=(0, -1, 0), L=9)
def lambris(u0, u1, h=1.02, n=None):   # le palissandre : plinthe, panneau à table saillante, baguette d'or, coquille au centre, cimaise
    pl(u0, u1, -.05, .0, 0, .15, 'pal3h', .012, .5); pl(u0, u1, -.036, 0, .15, .185, 'pal2h', .012, .5); pl(u0, u1, -.024, .0, .16, h, 'pal', .002, .5); n = n or max(1, round((u1-u0)/.70)); w = (u1-u0)/n
    pl(u0, u1, -.085, 0, h, h+.030, 'palh', .012, .5); pl(u0, u1, -.060, 0, h-.035, h, 'pal2h', .012, .5); tube([(u, -.062, h-.045) for u in np.linspace(u0, u1, 9)], .008, 'or1', F_(7, 4)); tube([(u, -.040, .195) for u in np.linspace(u0, u1, 9)], .006, 'or1', F_(7, 4))
    for i in range(n):
        a, b = u0+i*w+.055, u0+(i+1)*w-.055; q = [(a, .25), (b, .25), (b, h-.09), (a, h-.09)]
        with G.at(0, -.024, 0): profil(q, [(0, 0), (0, .018), (.012, .026), (.026, .022), (.034, .008), (.05, .004)], 'pal2', L=9); e = .062; profil([(a+e, .25+e), (b-e, .25+e), (b-e, h-.09-e), (a+e, h-.09-e)], [(0, .002), (.004, .008), (.010, .008), (.014, .002)], 'or1', L=9)
        e = .095; pl(a+e, b-e, -.046, -.02, .25+e, h-.09-e, 'lou', .014, .4)
        if b-a > .3 and not LOIN: cx, cz = (a+b)/2, (.25+h-.09)/2; coquille(cx, -.046, cz-.07, .11, 'or1', 7); [volu(cx+s*.155, -.050, cz-.03, .055, pi/2*(1-s)+s*2.2, -s, .0085, 'or1') for s in S2]
def travee(u0, u1, haut=HM-.16, bas=1.05, m='dam', orne=True):   # au-dessus : le damas bleu-vert tendu dans sa baguette d'or
    pan(u0, u1, bas, haut, m); e = .07; q = [(u0+e, bas+e), (u1-e, bas+e), (u1-e, haut-e), (u0+e, haut-e)]; profil(q, [(0, 0), (0, .016), (.010, .024), (.022, .022), (.030, .006), (.036, 0)], 'or1', L=9)
    if orne and not LOIN: [volu(x+s*.075, -.018, z+t*.075, .055, (0 if s > 0 else pi)+t*s*pi/2, s*t, .008, 'or1', 1.1) for x, s in ((u0+e+.03, 1), (u1-e-.03, -1)) for z, t in ((bas+e+.03, 1), (haut-e-.03, -1))]
def pilastre(u, z0=0, z1=HM-.16, w=.20, y=0):   # un pilastre de bronze, rivé, son chapiteau à volutes
    pl(u-w/2-.03, u+w/2+.03, y-.13, y, z0, z0+.17, 'brz', .012, .5); pl(u-w/2, u+w/2, y-.09, y, z0+.17, z1-.24, 'brz2', .012, .4); [tube([(u+s*(w/2-.03), y-.092, z) for z in np.linspace(z0+.2, z1-.27, 9)], .009, 'or1', F_(7, 4)) for s in S2]
    n = F_(17, 0); [boule(u, y-.092, z, .013, 'or2', (1, .6, 1), 7, 4) for z in np.linspace(z0+.26, z1-.34, n)] if n else 0
    pl(u-w/2-.02, u+w/2+.02, y-.12, y, z1-.255, z1-.22, 'or1', .010, 9); coquille(u, y-.095, z1-.215, .115, 'or1', 7, .4); [volu(u+s*(w/2+.005), y-.11, z1-.085, .062, pi/2, -s, .015, 'or1', 1.3) for s in S2]; pl(u-w/2-.05, u+w/2+.05, y-.17, y, z1-.03, z1+.0, 'or2', .010, 9)
def entable(u0, u1, trous=()):   # la corniche de bronze et d'or sous la voûte : denticules, perles, vague
    z = HM-.16; P = [(0, z), (.045, z+.004), (.05, z+.03), (.03, z+.045), (.03, z+.10), (.06, z+.115), (.10, z+.125), (.12, z+.15), (.12, z+.175), (0, z+.18)]
    cs = [u0]+[q for t in trous for q in t]+[u1]
    for a, b in zip(cs[::2], cs[1::2]):
        nappe([[(u, -s, h) for u in np.linspace(a, b, max(2, int((b-a)/.3)))] for s, h in P], 'brz2', vers=(0, -1, 0), L=9); tube([(u, -.052, z+.017) for u in np.linspace(a, b, max(2, int((b-a)/.5)))], .010, 'or1', F_(7, 4)); tube([(u, -.118, z+.165) for u in np.linspace(a, b, max(2, int((b-a)/.5)))], .010, 'or1', F_(7, 4))
        if not LOIN: k = int((b-a)/.16); tube([(a+(b-a)*t, -.037, z+.073+.017*sin(t*k*2*pi)) for t in np.linspace(0, 1, k*6+1)], .0065, 'or1', 4); [boule(a+(i+.75)*(b-a)/k, -.036, z+.083, .0085, 'or1', nu=5, nv=3) for i in range(k)]
def applique(u, z):   # une applique : la coquille, deux bras, deux tulipes d'opaline
    coquille(u, -.03, z-.10, .13, 'or1', 7, .45); lathe_ = None
    for s in S2:
        P = [(u, -.07, z-.04), (u+s*.08, -.16, z-.12), (u+s*.20, -.17, z-.06), (u+s*.20, -.17, z+.05)]; lisr(P, [.013, .011, .009, .010], 'or1', F_(7, 5), 6); lathe(u+s*.20, -.17, z+.05, [(0, 0), (.03, .004), (.022, .018), (.034, .03), (.030, .036)], 'or1', F_(14, 8)); volu(u+s*.105, -.165, z-.085, .035, 0, s, .007, 'or1') if not LOIN else 0
        G.cur, c0 = 'lumieres', G.cur; lathe(u+s*.20, -.17, z+.085, [(.028, 0), (.052, .03), (.058, .07), (.048, .11), (.056, .135), (.050, .137), (.040, .10), (.02, .02)], 'opa', F_(16, 9)); G.cur = c0; LUMI.append((*(G.st[-1][0]@A_(u+s*.20, -.22, z+.17)+G.st[-1][1]), 5.5, .06))
LUMI = []; objet('lumieres'); objet('murs')
with mur('baie'):   # le mur de la baie : les pans de part et d'autre, l'écoinçon percé rond
    for u0, u1 in ((-7, -5.7), (-5.5, -4.1), (-3.9, -2.5), (2.5, 3.9), (4.1, 5.5), (5.7, 7)): lambris(u0, u1); travee(u0, u1)
    T = np.linspace(0, 2*pi, F_(97, 49)); C_ = []
    for a in T: d = (cos(a), sin(a)); t = min(2.52/max(abs(d[0]), 1e-6), ((HM-YB2) if d[1] > 0 else YB2)/max(abs(d[1]), 1e-6)); C_.append((d, t))
    nappe([[(d[0]*(RB*(1-k)+t*k), 0, YB2+d[1]*(RB*(1-k)+t*k)) for d, t in C_] for k in np.linspace(0, 1, F_(9, 6))], 'laqf', vers=(0, -1, 0), L=9)
    [pilastre(s*u) for s in S2 for u in (2.4, 4., 5.6)]; entable(-7, 7, ((-.80, .80),)); [applique(s*3.2+0, 2.15) for s in ()]
    cadre_(-4.8, 2.12, 1.14, .75, 1200, 0, 848, 560); cadre_(4.8, 2.12, 1.10, .73, 0, 1312, 512, 340); [applique(s*6.35, 2.1) for s in S2]
with mur('bib'):   # côté bibliothèque (u = -x)
    for u0, u1 in ((5.7, 7), (.7, .75), (-.7, .7), (-2.3, -.9), (-3.9, -2.5), (-5.5, -4.1), (-7, -5.7)): u1-u0 > .2 and (lambris(u0, u1), travee(u0, u1))
    pan(.7, 5.7, 0, HM-.16, 'pal3'); [pilastre(u) for u in (-.8, -2.4, -4., -5.6)]; [pilastre(u) for u in (.8, 5.6)]; entable(-7, 7)
    cadre_(0, 2.10, .98, .66, 512, 1312, 512, 340); cadre_(-1.6, 2.35, .98, .66, 1024, 1312, 512, 340); cadre_(-3.2, 2.35, .98, .66, 1536, 1312, 512, 340); cadre_(-4.8, 2.15, .92, .65, 1200, 560, 424, 300); applique(-6.35, 2.1); applique(6.35, 2.1)
with mur('orgue'):   # la cloison de l'avant (u = z du jeu), percée de la porte
    a, b, h = PORTE; pan(-3, a, 0, HM, 'laqf', .02); pan(b, 3, 0, HM, 'laqf', .02); pan(a, b, h, HM, 'laqf', .02); entable(-3, 3); lambris(2.0, 3); travee(2.0, 3); lambris(b+.1, -1.12)
    A = np.linspace(0, pi, F_(25, 13)); nappe([[(3*cos(q)*k, 0, HM+HV*sin(q)*k) for q in A] for k in np.linspace(0, 1, F_(8, 5))], 'laqf', vers=(0, -1, 0), L=9)
    with G.at(0, 0, 0): profil([(a, 0), (b, 0), (b, h), (a, h)], [(0, 0), (0, .06), (-.02, .075), (-.05, .080), (-.075, .06), (-.09, .02), (-.09, 0)], 'or2', L=9)
    coquille((a+b)/2, -.05, h+.075, .19, 'or1', 9); [volu((a+b)/2+s*.30, -.05, h+.15, .10, 0 if s < 0 else pi, s, .018, 'or1') for s in S2]; [boule(u, -.082, z, .012, 'or1', nu=7, nv=4) for u in (a-.045, b+.045) for z in np.linspace(.1, h, F_(12, 6))]
with mur('fond'):   # la cloison de l'arrière (u = -z du jeu) : le tableau des instruments, derrière l'échelle
    for u0, u1 in ((-3, -1.25), (1.25, 3)): lambris(u0, u1, n=2); travee(u0, u1)
    pan(-1.25, 1.25, 0, HM-.16, 'pal3'); [pilastre(u) for u in (-1.2, 1.2)]; entable(-3, 3); A = np.linspace(0, pi, F_(25, 13)); nappe([[(3*cos(q)*k, 0, HM+HV*sin(q)*k) for q in A] for k in np.linspace(0, 1, F_(8, 5))], 'laqf', vers=(0, -1, 0), L=9)
    cadre_(2.15, 2.05, .80, .56, 1624, 560, 424, 300); cadre_(-2.15, 2.05, .80, .56, 1200, 560, 424, 300); pl(-.92, .92, -.07, 0, .55, 2.75, 'pal', .02, .25)
    with G.at(0, -.07, 0): profil([(-.92, .55), (.92, .55), (.92, 2.75), (-.92, 2.75)], [(0, 0), (0, .02), (.02, .035), (.05, .03), (.07, .004)], 'or2', L=9)
    for i, x, z, r in ((0, 0, 1.75, .27), (6, -.56, 2.12, .19), (7, .56, 2.12, .19), (1, -.56, 1.55, .19), (2, .56, 1.55, .19), (9, -.30, 1.13, .15), (4, .30, 1.13, .15), (5, 0, 2.42, .19), (3, -.62, .98, .14), (10, .62, .98, .14)):
        img(1536+128*(i % 4), 860+128*(i//4), 128, 128, lambda a, b: (x+r*a_c(a, b)[0], -.092, z+r*a_c(a, b)[1]), 'atb', 0, (0, -1, 0)) if False else None
        T = np.linspace(0, 2*pi, F_(29, 17)); f = AT(1536+128*(i % 4), 860+128*(i//4), 128, 128); nappe([[(x+r*k*cos(q), -.095, z+r*k*sin(q)) for q in T] for k in (0, .5, 1)], 'atb', uv=[f(.5+.47*k*cos(q), .5+.47*k*sin(q)) for k in (0, .5, 1) for q in T], vers=(0, -1, 0), L=9)
        nappe([[(x+(r+e)*cos(q), -.07-s, z+(r+e)*sin(q)) for q in T] for e, s in ((-.006, .022), (0, .05), (.018, .058), (.034, .046), (.044, .02), (.044, 0))], 'or1', vers=(0, -1, 0), L=9)
        a = R_.uniform(.9, 2.2)*pi; tube([(x-.2*r*cos(a), -.106, z-.2*r*sin(a)), (x+.78*r*cos(a), -.106, z+.78*r*sin(a))], [r*.030, r*.012], 'ebn', 5); boule(x, -.107, z, r*.07, 'or1', nu=8, nv=5)
    [tube([(x, -.09, z0), (x, -.09, z1)], .012, 'cui', F_(8, 5)) for x, z0, z1 in ((-.56, .55, .84), (.0, .55, 1.44), (.56, .55, .84), (-.30, .55, .98), (.30, .55, .98))]
objet('voute')
XV = [-7]+list(RIB)+[7]
for i in range(len(XV)-1):   # la voûte, travée par travée : deux caissons laqués à rinceaux d'or, la verrière au faîte
    a, b = XV[i], XV[i+1]; T0 = 1.18; e = .10
    for s in S2:
        t = lambda k: (k*T0 if s > 0 else pi-k*T0); nappe([[V_(x, t(k)) for x in np.linspace(a, b, F_(8, 4))] for k in np.linspace(0, 1, F_(13, 7))], 'laqf', vers=(0, -s*.6, -.6), L=9)
        for k0, k1 in ((.06, .47), (.53, .95)):
            x0, x1 = a+e+.04, b-e-.04; q = [[V_(x, t(k), h) for x, k in ((x0, k0), (x1, k0), (x1, k1), (x0, k1), (x0, k0))] for h in (0,)]
            n = F_(7, 4); BD = [(x0+(x1-x0)*j/n, k0) for j in range(n)]+[(x1, k0+(k1-k0)*j/n) for j in range(n)]+[(x1-(x1-x0)*j/n, k1) for j in range(n)]+[(x0, k1-(k1-k0)*j/n) for j in range(n+1)]; cx, ck = (x0+x1)/2, (k0+k1)/2
            nappe([[V_(cx+(x-cx)*(1-ex/((x1-x0)/2)), t(ck+(k-ck)*(1-ex/.55)), h) for x, k in BD] for ex, h in ((0, 0), (0, .035), (.015, .048), (.035, .044), (.05, .015), (.055, .0))], 'or2', vers=(0, -s*.6, -.6), L=9)
            nappe([[V_(x, t(k), .006) for x in np.linspace(x0+.05, x1-.05, F_(7, 4))] for k in np.linspace(k0+.04, k1-.04, F_(6, 4))], 'laq', vers=(0, -s*.6, -.6), L=9)
            if not LOIN:   # l'arabesque : deux grandes volutes affrontées, des feuilles d'algue, une perle
                w = (x1-x0)/2; hk = (k1-k0)/2; pt = lambda u, v, h=.014: V_(cx+u*w, t(ck+v*hk), h)
                for q in S2:
                    for v0, r0, sg, a0 in ((-.05, .46, 1, -pi/2), (.02, .22, -1, pi/2)): tt = np.linspace(0, 1, 22); cu = .46 if r0 > .3 else .80; tube([pt(q*(cu+r0*(1-z)**1.1*cos(a0+sg*z*2.7*pi)*.92), v0+r0*1.35*(1-z)**1.1*sin(a0+sg*z*2.7*pi)) for z in tt], .010+.006*np.sin(pi*tt), 'or1', 4); boule(*pt(q*cu, v0, .016), .020, 'or1', nu=6, nv=4)
                    for u, v, a1 in ((.12, .62, 1.0), (.12, -.66, -1.0), (.30, .74, .5), (.92, .62, 1.9), (.92, -.62, -1.9)): P = [pt(q*(u+.26*z*cos(a1)+.03*j*sin(pi*z)*sin(a1)*6*.35), v+.42*z*sin(a1)-.03*j*sin(pi*z)*cos(a1)*3, .012+.02*(1-abs(j))*sin(pi*z)) for z in np.linspace(0, 1, 6) for j in (-1, 0, 1)]; nappe(np.array(P).reshape(6, 3, 3), 'or1', vers=(0, -s*.6, -.6), L=9)
                boule(*pt(0, 0, .02), .045, 'nac', (1, 1, 1), 10, 7); [boule(*pt(.10*cos(z), .19*sin(z), .012), .014, 'or1', nu=6, nv=4) for z in np.arange(8)*pi/4]
    # la verrière : quatre carreaux d'opaline dans leur résille d'or
    objet('lumieres'); TT = np.linspace(T0+.05, pi-T0-.05, F_(10, 6)); xs = np.linspace(a+.12, b-.12, 5)
    if i > 0:
        nappe([[V_(x, q, -.05) for x in np.linspace(a+.1, b-.1, 5)] for q in TT], 'lum', vers=(0, 0, -1), L=9)
        objet('voute'); [tube([V_(x, q, .0) for q in np.linspace(T0, pi-T0, F_(11, 6))], .016 if k in (0, 4) else .010, 'or1', F_(7, 4)) for k, x in enumerate(xs)]; [tube([V_(x, q, .0) for x in np.linspace(a+.12, b-.12, 5)], .010, 'or1', F_(7, 4)) for q in (pi/2, T0+.20, pi-T0-.20)]
        if not LOIN: [tube([V_(xs[k]+(xs[k+1]-xs[k])*(.5+.5*cos(z)*.92), pi/2+w*.115+.095*sin(z), .0) for z in np.linspace(0, 2*pi, 17)], .006, 'or1', 4) for k in range(4) for w in S2]
    else:   # le puits de la trappe, au-dessus de l'échelle
        objet('voute'); C = (-6.3, 0); T = np.linspace(0, 2*pi, F_(37, 21)); nappe([[V_(x, q) for x in np.linspace(a, b, 6)] for q in TT], 'laqf', vers=(0, 0, -1), L=9)
        nappe([[(C[0]+r*cos(q), r*sin(q), z) for q in T] for r, z in ((.60, HM+HV-.10), (.60, HM+HV-.16), (.55, HM+HV-.19), (.48, HM+HV-.18), (.45, HM+HV-.14), (.45, HM+HV+.0))], 'or2', vers=(0, 0, -1), L=9); objet('lumieres'); nappe([[(C[0]+.44*k*cos(q), .44*k*sin(q), HM+HV-.10) for q in T] for k in (0, .5, 1)], 'lum', vers=(0, 0, -1), L=9)
    objet('voute')
    for s in S2:   # les lisses de bronze qui bordent la verrière et le rang de rivets
        q = T0 if s > 0 else pi-T0; nappe([[V_(x, q+s*dq, h) for x in np.linspace(a, b, 5)] for dq, h in ((-.030, 0), (-.030, .04), (-.012, .055), (.018, .055), (.030, .03), (.030, -.05))], 'brz2', vers=(0, 0, -1), L=9); [boule(*V_(x, q-s*.004, .056), .011, 'or1', nu=6, nv=4) for x in np.linspace(a+.1, b-.1, 8)] if not LOIN else 0
for x in RIB:   # les grandes membrures : l'âme de bronze ajourée, les semelles dorées, les rivets, et leur console en tentacule
    T = np.linspace(.0, pi, F_(49, 25)); PR = [(-.085, 0), (-.085, .05), (-.035, .065), (-.035, .15), (-.075, .165), (-.080, .195), (-.05, .215), (.05, .215), (.080, .195), (.075, .165), (.035, .15), (.035, .065), (.085, .05), (.085, 0)]
    nappe([[V_(x+u, q, h) for q in T] for u, h in PR], 'brz2', vers=(0, 0, -1), L=9); [tube([V_(x+s*.058, q, .216) for q in T], .010, 'or1', F_(6, 4)) for s in S2]
    if not LOIN: [boule(*V_(x+s*.036, q, .108), .013, 'or2', nu=5, nv=2) for s in S2 for q in np.linspace(.12, pi-.12, 30)]; [boule(*V_(x, q, .220), .020, 'or1', nu=7, nv=5) for q in np.linspace(.2, pi-.2, 13)]
    for s in S2:   # la console : un tentacule de bronze qui s'enroule, ses ventouses
        y0 = s*(LZ-.12); t = np.linspace(0, 1, F_(34, 16)); a = 1.2+t*2.5*pi; r = .30*(1-t)**1.05+.012; cx, cz = s*(LZ-.42), HM-.02; P = [(x, s*(LZ-.13), HM-.62), (x, s*(LZ-.14), HM-.40)]+[(x, cx+s*q*cos(z-.9), cz+q*sin(z-.9)) for q, z in zip(r, a-.4)]
        tube(P[2:], np.linspace(.055, .016, len(P)-2), 'brz', F_(9, 6)); LOIN or [boule(x, P[2+j][1]*1+s*(P[2+j][1]-cx)*0+(cx-P[2+j][1])*.16, P[2+j][2]+(cz-P[2+j][2])*.16, .017*(1-j/40), 'or1', nu=6, nv=4) for j in range(1, 26, 2)]
objet('tuyaux')   # les tuyaux de cuivre sous la corniche et leurs colliers
for s, y, z, r in ((1, 2.80, HM+.23, .045), (1, 2.72, HM+.34, .028), (-1, 2.80, HM+.23, .045), (-1, 2.72, HM+.34, .028)):
    if s < 0 or 1: tube([(x, s*y*.985, z) for x in np.linspace(-7, 7, F_(29, 15))], r, 'cui', F_(10, 6)); [lathe_x(x, s*y*.985, z, r) if False else tube([(x-.03, s*y*.985, z), (x+.03, s*y*.985, z)], r*1.35, 'or2', F_(12, 7)) for x in np.arange(-6.6, 6.8, .8)]
# ================================================================== la baie : le grand cercle de bronze sculpté
objet('baie'); T = np.linspace(0, 2*pi, F_(97, 49)); RG = [(RB-.02, .30), (RB-.02, -.02), (RB+.02, -.10), (RB+.06, -.13), (RB+.10, -.12), (RB+.13, -.17), (RB+.20, -.20), (RB+.27, -.17), (RB+.30, -.09), (RB+.30, 0)]   # (rayon, saillie en y)
with G.at(0, LZ, 0):
    nappe([[(r*cos(a), y, YB2+r*sin(a)) for a in T] for r, y in RG], 'or2', vers=(0, -1, 0), L=9)
    rg = lambda a, r, y: (r*cos(a), y, YB2+r*sin(a)); tube([rg(a, RB+.065, -.135) for a in T], .014, 'or1', F_(8, 5)); n = F_(96, 48); [boule(*rg(i*2*pi/n, RB+.012, -.105), .014, 'or1', nu=7, nv=4) for i in range(n)]
    for i in range(16):   # les gros écrous, entre les vagues
        a = (i+.5)*pi/8; c = A_(*rg(a, RB+.20, -.20)); lathe_n = [(.0, .050), (.022, .046), (.040, .030), (.044, .0)]; u, v = A_(cos(a), 0, sin(a)), A_(-sin(a), 0, cos(a)); nn = F_(12, 7); nappe([[tuple(c+u*r*cos(q)+v*r*sin(q)-A_(0, h, 0)) for q in np.linspace(0, 2*pi, nn)] for r, h in lathe_n], 'brz2', vers=(0, -1, 0), L=9)
        if not LOIN: b = i*pi/8; tube([tuple(A_(*rg(b-.13+.26*t, RB+.20+.045*sin(t*2*pi), -.205))) for t in np.linspace(0, 1, 9)], .011, 'or1', 5); [boule(*rg(b+s*.075, RB+.20-s*.03, -.200), .014, 'nac', nu=7, nv=5) for s in S2]
    for a, r in ((pi/2, .27), (-pi/2, .22), (0, .22), (pi, .22)):   # quatre coquilles aux points cardinaux
        c = rg(a, RB+.10, -.17)
        with G.at(c[0], c[1], c[2], ry=-(a-pi/2)): coquille(0, 0, -.04, r, 'or1', 11, .42); [volu(s*r*.95, -.0, .07, r*.42, 0 if s < 0 else pi, s, .018, 'or1') for s in S2]
    for k in range(3): a = pi/2+k*2*pi/3; tube([rg(a, RB*.40, .12), rg(a, RB, .12)], .024, 'or2', F_(9, 5)); boule(*rg(a, RB*.42, .10), .050, 'or1', nu=F_(12, 7), nv=F_(8, 5))   # les trois rayons, l'anneau
    tube([rg(a, RB*.42, .12) for a in T[::F_(2, 2)]], .028, 'or2', F_(9, 6)); LOIN or tube([rg(a, RB*.42, .088) for a in T[::2]], .008, 'or1', 5)
objet('lame')   # une lame de l'iris : le pivot à l'origine, la lame s'étend vers -x (rayon RB+.12)
R2 = RB+.12; al = 2*pi/12*1.5; OUTL = []
for i in range(F_(14, 8)+1): u = i/F_(14, 8); OUTL.append((A_(R2*cos(al*0+0)*u*1., 0, 0)*0, u))
nb = F_(14, 9); BD0 = [(cos(al*(1-(1-u)**1.6)*.55+al*.45*u)*R2*u*.98, sin(al*(1-(1-u)**1.6)*.55+al*.45*u)*R2*u*.98) for u in np.linspace(0, 1, nb)]; BD1 = [(R2*u, 0) for u in np.linspace(0, 1, nb)]
for y, v in ((0, -1), (.012, 1)): nappe([[(A_(*p)*(1-k)+A_(*q)*k)[0]-R2 if False else ((1-k)*p[0]+k*q[0])*(1 if u_ < 0 else 1)-R2 for k in ()] for u_ in ()] or [[(((1-k)*q[0]+k*p[0])*hypot(*(q if hypot(*q) else (1, 0)))/max(hypot((1-k)*q[0]+k*p[0], (1-k)*q[1]+k*p[1]), 1e-6)-R2, y, ((1-k)*q[1]+k*p[1])*hypot(*(q if hypot(*q) else (1, 0)))/max(hypot((1-k)*q[0]+k*p[0], (1-k)*q[1]+k*p[1]), 1e-6)) for k in np.linspace(0, 1, F_(9, 6))] for p, q in zip(BD0[1:], BD1[1:])], 'brz2', vers=(0, v, 0), L=9)
tube([(x-R2, -.004, z) for x, z in BD0[1:]], .014, 'or2', F_(7, 4)); tube([(x-R2, -.004, z) for x, z in BD1[1:]], .008, 'or2', 4)
for r in (.45, .62, .80, .93): a = al*(.28+.24*r); [boule(r*R2*cos(b)-R2, -.004, r*R2*sin(b), .017, 'or1', (1, .7, 1), 7, 4) for b in np.arange(.10, a*1.05, .13/r)]
if not LOIN: [tube([(r*R2*cos(b)-R2, -.003, r*R2*sin(b)) for b in np.linspace(.05, al*(1-(1-r)**1.6)*.55+al*.45*r-.03, 9)], .006, 'brz', 4) for r in (.54, .71, .87)]
# ------------------------------------------------ les rideaux de velours, la rambarde de vagues
objet('rideaux')
for s in S2:
    U, Z = np.linspace(0, 1, F_(44, 22)), np.linspace(0, 1, F_(34, 16)); zt, zb, za = 3.12, .03, 1.22; rnd = R_.random(9)
    def rd(u, k):
        z = zt+(zb-zt)*k; e = np.exp(-((z-za)/.42)**2); larg = .86*(1-.62*np.exp(-((z-za)/.55)**2) if z > za else 1-.62*np.exp(-((z-za)/.42)**2)); x = 2.62+(u-.5)*larg+.13*e+(.05*(1-k)); pli = .070*(1-.45*e)*sin(u*2*pi*5.5+.5*sin(k*3)+rnd[0]*6)+.022*sin(u*2*pi*11+rnd[1]*6+k*2); return (s*x, LZ-.30-pli-.05*e*0, z+.02*sin(u*2*pi*5.5)*(k > .98))
    nappe([[rd(u, k) for u in U] for k in Z], 'vel', vers=(0, -1, 0), double=False, L=9); [tube([tuple(A_(*rd(u, k))+A_(0, -.004, 0)) for k in Z], .012, 'gal', F_(6, 4)) for u in ((0,) if s > 0 else (0,))]; tube([tuple(A_(*rd(u, .985))+A_(0, -.004, 0)) for u in U], .012, 'gal', F_(6, 4))
    P = [tuple(A_(*rd(u, (zt-za)/(zt-zb)))+A_(0, -.035, .05*sin(u*pi)*-1)) for u in np.linspace(-.05, 1.05, 13)]; lisr(P, .020, 'gal', F_(7, 5), 3); x0 = s*2.84; lisr([(x0, LZ-.30, za), (s*2.98, LZ-.14, za+.10), (s*2.95, LZ-.05, za+.12)], .016, 'gal', F_(7, 5), 4)   # l'embrasse, son gland
    gx, gy = s*2.60, LZ-.44; lisr([(gx, gy, za-.02), (gx+.01, gy-.02, za-.12)], .010, 'gal', 6, 3); lathe(gx+.01, gy-.02, za-.24, [(.0, .13), (.024, .115), (.032, .09), (.022, .07), (.030, .055), (.040, -.06), (.036, -.07), (0, -.068)], 'gal', F_(16, 8)); tube([(s*2.14, LZ-.30, 3.17), (s*3.16, LZ-.30, 3.17)], .022, 'or1', F_(9, 5)); [nautile_(s*q, LZ-.30, 3.17, .075, 'or1', rz=0 if s*w > 0 else pi) for q, w in ((2.09, -1), (3.22, 1))]; [tube([(s*(2.24+.105*i)+.022*cos(a)*0, LZ-.30+.034*cos(a), 3.165+.034*sin(a)) for a in np.linspace(0, 2*pi, 10)], .005, 'or1', 4) for i in range(9)]
objet('rambarde')
yR = LZ-.75
for x in np.linspace(-2.1, 2.1, 7): lathe(x, yR, 0, [(.055, 0), (.055, .015), (.030, .03), (.018, .07), (.016, .36), (.028, .40), (.016, .44), (.016, .80), (.026, .85), (.018, .90)], 'or1', F_(14, 7))
tube([(x, yR, .93) for x in np.linspace(-2.18, 2.18, 21)], .027, 'pal2', F_(12, 7)); tube([(x, yR, .90) for x in np.linspace(-2.16, 2.16, 21)], .010, 'or1', 5); [boule(s*2.20, yR, .93, .042, 'or1', nu=F_(12, 7), nv=F_(8, 5)) for s in S2]; tube([(x, yR, .10) for x in (-2.1, 0, 2.1)], .009, 'or1', 5)
for i in range(6):
    x0 = -2.1+.7*i; [lisr([(x0+s_*.0+(.35-s_*.33)*1, yR, .11), (x0+.35-s_*.12, yR, .34), (x0+.35-s_*.30, yR, .60), (x0+.35-s_*.02, yR, .86)], .0095, 'or1', F_(7, 4), 6) for s_ in S2]; [volu(x0+.35+s_*.17, yR, .24, .085, pi/2, s_, .010, 'or1', 1.4) for s_ in S2]; [volu(x0+.35+s_*.17, yR, .70, .080, -pi/2, s_, .010, 'or1', 1.4) for s_ in S2]; coquille(x0+.35, yR+.01, .43, .085, 'or1', 7, .3)
# ================================================================== la bibliothèque : cinq mètres de palissandre
objet('biblio'); LIV = []
with mur('bib'):
    B0, B1, PR_ = .92, 5.48, .40; N3 = 3; w = (B1-B0)/N3; pl(B0, B1, -PR_-.02, 0, 0, .12, 'pal3h', .012, .5)
    for i in range(N3+1):   # les montants : demi-colonnes torses et leurs chapiteaux
        u = B0+i*w; pl(u-.05, u+.05, -PR_, 0, .12, 2.62, 'pal', .008, .4); t = np.linspace(0, 1, F_(60, 26)); [tube([(u+.016*cos(q*14*pi+z), -PR_-.012+.016*sin(q*14*pi+z), 1.02+1.40*q) for q in t], .017, 'pal2', F_(6, 4)) for z in (0, 2*pi/3, 4*pi/3)]; lathe(u, -PR_-.012, .92, [(.05, 0), (.05, .03), (.036, .05), (.044, .07), (.032, .10)], 'or1', F_(14, 7)); lathe(u, -PR_-.012, 2.42, [(.030, 0), (.044, .02), (.034, .04), (.050, .09), (.058, .12)], 'or1', F_(14, 7)); pl(u-.06, u+.06, -PR_-.055, 0, .12, .92, 'pal2', .010, .4); LOIN or coquille(u, -PR_-.055, .50, .085, 'or1', 7)
    for i in range(N3):
        a, b = B0+i*w+.05, B0+(i+1)*w-.05; pl(a, b, -PR_+.02, 0, .12, .90, 'pal3', .006, .4); [pl(a+.01+(b-a)/2*q, a+(b-a)/2*(q+1)-.01, -PR_-.005, -PR_+.02, .16, .86, 'pal', .008, .4) for q in (0, 1)]; pl(a-.05, b+.05, -PR_-.05, 0, .90, .94, 'palh', .012, .4)
        for q in (0, 1):   # les portes basses, leur médaillon de bronze
            x0, x1 = a+.03+(b-a)/2*q, a+(b-a)/2*(q+1)-.03
            with G.at(0, -PR_-.005, 0): profil([(x0, .20), (x1, .20), (x1, .82), (x0, .82)], [(0, 0), (.004, .012), (.02, .014), (.034, .002)], 'or1', L=9)
            cx = (x0+x1)/2; pl(x0+.06, x1-.06, -PR_-.020, -PR_, .26, .76, 'lou', .010, .3); nautile_(cx, -PR_-.03, .50, .105, 'or1', .28, rz=0 if q else pi, m2='or2') if not LOIN else coquille(cx, -PR_-.02, .45, .1, 'or1', 5); boule(x1-.015 if q == 0 else x0+.015, -PR_-.025, .52, .014, 'or1', nu=9, nv=6)
        pan(a, b, .94, 2.62, 'pal3', -.02); zs = (.94, 1.36, 1.78, 2.20); [pl(a, b, -PR_+.03, 0, z-.022, z, 'palh', .004, .3) for z in zs[1:]]; [tube([(x, -PR_+.028, z-.011) for x in (a, (a+b)/2, b)], .006, 'or1', 5) for z in zs[1:]]
        for j, z in enumerate(zs):   # les livres, un à un
            x = a+.012; hm = .335 if j < 3 else .33
            while x < b-.05:
                if R_.random() < .045 and x < b-.32:   # un objet : un coquillage, un sablier, une pile couchée
                    q = R_.integers(0, 3); c = x+.11
                    if q == 0: nautile_(c, -.24, z+.105, .12, 'nac', .5, m2='coq'); lathe(c, -.24, z, [(.06, 0), (.05, .01), (.012, .016), (.012, .03)], 'or1', 10)
                    elif q == 1: [lathe(c, -.24, z+zz, [(.055, 0), (.055, .014), (.0, .014)], 'pal2', F_(14, 8)) for zz in (0, .19)]; lathe(c, -.24, z+.014, [(.03, 0), (.045, .03), (.040, .06), (.006, .088), (.040, .116), (.045, .146), (.03, .176)], 'nac', F_(14, 8)); [tube([(c+.048*cos(q_), -.24+.048*sin(q_), z), (c+.048*cos(q_), -.24+.048*sin(q_), z+.2)], .004, 'or1', 4) for q_ in (0, 2.1, 4.2)]
                    else: [pl(c-.10+.01*(k % 2), c+.10+.012*(k % 3), -.36, -.10, z+.032*k, z+.032*k+.030, 'liv%d' % ((k*3+i) % 8), .006, 9) for k in range(4)]
                    x += .24; continue
                e = R_.choice([.026, .032, .040, .052], p=[.25, .35, .28, .12]); h = min(hm, R_.uniform(.22, .335)); d = R_.uniform(.19, .25); k = R_.integers(0, 32); pen = .10 if R_.random() < .05 else 0; yf = -PR_+.075+R_.uniform(0, .02); f = AT(396+20*k, 1852, 20, 196); A = np.linspace(-1, 1, F_(5, 3))
                nappe([[(x+e/2+e/2*q+pen*zz*.5, yf-.010*(1-q*q), z+zz*h) for q in A] for zz in (0, .5, 1)], 'peau', uv=[f(.5+.44*q, zz*.98+.01) for zz in (0, .5, 1) for q in A], vers=(0, -1, 0), L=9)
                nappe([[(x+e/2+e/2*q+pen*.5, y, z+h-.004*(1-abs(q))) for q in (-1, 1)] for y in (yf, yf+d)], 'pap', vers=(0, 0, 1), L=9); q8 = 'liv%d' % (k % 8); [nappe([[(xx+pen*zz*.5, y, z+zz*h) for y in (yf, yf+d)] for zz in (0, 1)], q8, vers=(sg, 0, 0), L=9) for xx, sg in ((x, -1), (x+e, 1))]; x += e+.0015+pen*h*.3
        # le fronton : l'arc, la coquille, les volutes ; au centre, le grand nautile d'or
    pl(B0-.09, B1+.09, -PR_-.06, 0, 2.62, 2.66, 'palh', .012, .4); pl(B0-.07, B1+.07, -PR_-.03, 0, 2.66, 2.78, 'pal2h', .010, .4); rinceau(B0, B1, 2.72, .085, -PR_-.034, 'or1'); nappe([[(u, -s, z) for u in np.linspace(B0-.12, B1+.12, 9)] for s, z in ((PR_+.03, 2.78), (PR_+.05, 2.79), (PR_+.08, 2.82), (PR_+.12, 2.84), (PR_+.12, 2.87), (0, 2.88))], 'pal', vers=(0, -1, .2), L=9); tube([(u, -PR_-.122, 2.855) for u in np.linspace(B0-.12, B1+.12, 7)], .010, 'or1', 6)
    cu = (B0+B1)/2; nautile_(cu, -PR_*.7, 3.06, .20, 'or1', .30, m2='or2'); [volu(cu+s*.42, -PR_*.7, 2.99, .14, 0 if s < 0 else pi, s, .022, 'or1', 1.5) for s in S2]; [lathe(cu+s*1.55, -PR_*.6, 2.88, [(.07, 0), (.05, .02), (.03, .04), (.085, .10), (.10, .16), (.075, .23), (.035, .26), (.045, .28), (.03, .29), (0, .285)], 'mar2', F_(20, 10)) for s in S2]
    # l'échelle de bibliothèque, sur son rail
    tube([(u, -PR_-.075, 2.60) for u in np.linspace(B0, B1, 9)], .014, 'or1', F_(8, 5)); eu = 1.55; [tube([(eu+s*.19, -PR_-.55, .03), (eu+s*.19, -PR_-.09, 2.62)], .020, 'pal2', F_(8, 5)) for s in S2]; [tube([(eu-.19, -PR_-.55+.46*t, .03+2.59*t), (eu+.19, -PR_-.55+.46*t, .03+2.59*t)], .015, 'pal', F_(8, 5)) for t in np.linspace(.09, .93, 9)]; [lisr([(eu+s*.19, -PR_-.09, 2.62), (eu+s*.19, -PR_-.05, 2.67), (eu+s*.19, -PR_-.055, 2.60)], .012, 'or1', 6, 4) for s in S2]; [lathe(eu+s*.19, -PR_-.55, 0, [(.0, 0), (.022, .004), (.026, .02), (.022, .04)], 'or1', 10) for s in S2]
# ================================================================== l'orgue
objet('orgue'); TUY = []
with mur('orgue'), G.at(.36, 0, 0):
    pl(-1.36, 1.36, -.95, 0, 0, .96, 'pal3', .02, .3); pl(-1.42, 1.42, -1.0, 0, 0, .12, 'pal', .02, .4); pl(-1.40, 1.40, -.99, 0, .94, .98, 'palh', .014, .4)
    for a, b in ((-1.30, -.62), (.62, 1.30)):
        with G.at(0, -.95, 0): profil([(a, .18), (b, .18), (b, .88), (a, .88)], [(0, 0), (.004, .02), (.02, .024), (.04, .004)], 'or1', L=9)
        pl(a+.07, b-.07, -.972, -.94, .25, .81, 'lou', .012, .3); c = (a+b)/2; coquille(c, -.97, .42, .17, 'or1', 9); [volu(c+s*.20, -.975, .55, .08, 0 if s < 0 else pi, s, .012, 'or1') for s in S2]
    pl(-.58, .58, -.955, -.55, .10, .16, 'ebn', .01, 9); pan(-.58, .58, .12, .72, 'ebn', -.952)
    for i in range(27): x = -.55+i*1.1/26; n_ = i % 12 in (1, 3, 6, 8, 10); pl(x-.015, x+.015, -1.32 if not n_ else -1.18, -.95, .035 if not n_ else .06, .058 if not n_ else .095, 'ebn' if n_ else 'pal2h', .004, 9)   # le pédalier
    for m in range(3):   # trois claviers en gradins, chaque touche à part
        y, z = -1.12+.145*m, .905+.105*m; pl(-.90, .90, y-.02, y+.20, z-.045, z-.012, 'pal2h', .006, .4); nW = 42; wW = 1.70/nW
        for i in range(nW):
            x = -.85+(i+.5)*wW; pl(x-wW*.46, x+wW*.46, y-.012, y+.13, z-.012, z+.010, 'ivo', .003, 9)
            if i % 7 in (0, 1, 3, 4, 5) and i < nW-1: pl(x+wW*.24, x+wW*.76, y+.045, y+.13, z+.010, z+.026, 'ebn', .004, 9)
        [pl(*sorted((s*.86, s*.93)), y-.03, y+.20, z-.05, z+.035, 'pal2', .010, 9) for s in S2]
    for s in S2:   # les jambages et leurs tirants de jeux, en porcelaine
        with G.at(s*1.13, -.80, .98, rz=s*.42):
            pl(-.17, .17, -.06, .12, 0, .62, 'pal', .012, .3); [(tube([(-.105+q*.07, -.06, .07+r*.12), (-.105+q*.07, -.115, .07+r*.12)], .009, 'ebn', 6), lathe_y(-.105+q*.07, -.115, .07+r*.12, .020)) for r in range(5) for q in range(4)] if False else [(tube([(-.105+q*.07, -.06, .07+r*.12), (-.105+q*.07, -.112, .07+r*.12)], .008, 'ebn', 5), boule(-.105+q*.07, -.118, .07+r*.12, .020, 'ivo', (1, .45, 1), F_(10, 6), F_(6, 4))) for r in range(5) for q in range(4)]
        lathe(s*1.36, -1.0, .0, [(.10, 0), (.10, .04), (.075, .07), (.062, .12), (.055, .50), (.066, .80), (.085, .86), (.075, .90), (.10, .96), (.10, .99)], 'or2', F_(20, 10)); nautile_(s*1.36, -1.0, 1.10, .13, 'or1', .5, rz=pi if s > 0 else 0, m2='or2')
    # le pupitre ajouré, la partition, les bougeoirs
    pl(-.55, .55, -.74, -.70, 1.24, 1.27, 'palh', .008, 9)
    with G.at(0, -.70, 1.26, rx=-.22): pl(-.52, .52, 0, .02, 0, .40, 'pal2', .010, .3); profil([(-.52, 0), (.52, 0), (.52, .40), (-.52, .40)], [(0, 0), (.004, .014), (.018, .014), (.026, .002)], 'or1', L=9)
    for s in S2:
        P = [(s*.62, -.78, 1.22), (s*.74, -.98, 1.20), (s*.72, -1.02, 1.34)]; lisr(P, [.016, .012, .012], 'or1', F_(8, 5), 7); lathe(s*.72, -1.02, 1.34, [(0, 0), (.055, .012), (.050, .020), (.016, .022), (.018, .05), (.014, .052)], 'or1', F_(16, 9)); lathe(s*.72, -1.02, 1.38, [(.013, 0), (.013, .13), (.009, .137), (0, .134)], 'cire', F_(10, 6))
        G.cur = 'lumieres'; lathe(s*.72, -1.02, 1.515, [(0, 0), (.008, .010), (.010, .022), (.005, .042), (0, .056)], 'flam', 9); G.cur = 'orgue'; LUMI.append((*(G.st[-1][0]@A_(s*.72, -1.06, 1.60)+G.st[-1][1]), 3.2, .03))
    # le banc
    pl(-.62, .62, -1.72, -1.38, .46, .50, 'palh', .012, .3); capiton(lambda a, b, h: (-.60+1.2*a, -1.71+.32*b, .50+.05*(1-(2*a-1)**10)*(1-(2*b-1)**6)+h), 6, 2, 'vel', .022, (0, 0, 1))
    for s in S2: pl(*sorted((s*.52, s*.60)), -1.68, -1.42, 0, .46, 'pal', .012, .3); [volu(s*.56, -1.55+q*.14, .10, .06, pi/2, -q, .014, 'or1') for q in S2] if False else None; coquille(s*.40, -1.69, .34, .09, 'or1', 7) if not LOIN else 0
    # le buffet : trois tourelles de tuyaux d'étain doré, leurs couronnements
    pl(-1.44, 1.44, -.62, 0, .98, 1.72, 'pal3', .01, .3); pl(-1.48, 1.48, -.68, 0, 1.72, 1.80, 'pal', .016, .4); rinceau(-1.40, 1.40, 1.655, .10, -.625, 'or1')
    def tuyau(x, y, z0, h, r):
        lathe(x, y, z0, [(.012, 0), (r*.98, .20), (r, .21), (r, h), (r*.92, h), (r*.90, h-.10)], 'or1', F_(16, 8), ferme=False); q = np.linspace(-.55, .55, 5); zb = z0+.23
        nappe([[(x+r*1.01*sin(a), y-r*1.01*cos(a), zb+.10*k*(1 if k < 1 else 1-.25*(a/.55)**2)) for a in q] for k in (0, .5, 1)], 'ebn', vers=(0, -1, 0), L=9); tube([(x+r*1.02*sin(a), y-r*1.03*cos(a), zb+.105*(1-.22*(a/.55)**2)) for a in q], r*.10, 'or2', 5); tube([(x+r*1.02*sin(a), y-r*1.06*cos(a), zb-.006) for a in q], r*.12, 'or2', 5)
        LOIN or tube([(x+r*1.02*cos(a), y+r*1.02*sin(a), z0+h-.05) for a in np.linspace(0, 2*pi, 15)], r*.10, 'or2', 4)
    for c, n, L_, h0, h1, zc in ((0, F_(13, 9), 1.02, 1.35, 2.30, 4.30), (-1.06, F_(7, 5), .62, 1.02, 1.62, 3.62), (1.06, F_(7, 5), .62, 1.02, 1.62, 3.62)):
        for i in range(n): u = 2*i/(n-1)-1; r = L_/n*.46; tuyau(c+u*(L_/2-r), -.44-.14*(1-u*u), 1.80, h0+(h1-h0)*(1-abs(u))**(1 if c == 0 else 1), r)
        if not LOIN: [tuyau(c+(2*i/(n-2)-1)*(L_/2-L_/n), -.28, 1.80, h0+(h1-h0)*.8*(1-abs(2*i/(n-2)-1))+.12, L_/n*.30) for i in range(n-1)]
        A = np.linspace(0, pi, F_(21, 11)); w2 = L_/2+.03; zz = zc-w2   # l'arc ajouré au-dessus
        PQ = [(0, 0), (0, .05), (.03, .07), (.07, .06), (.09, .02), (.09, -.08)]; nappe([[(c+(w2+e)*cos(a), -.50-s, zz+(w2+e)*sin(a)) for a in A] for e, s in PQ], 'or2', vers=(0, -1, 0), L=9)
        [volu(c+s*w2*.55, -.52, zz+w2*.42, w2*.40, pi/2, s, .018, 'or1', 1.5) for s in S2]; coquille(c, -.54, zz+w2+.02, .15 if c == 0 else .12, 'or1', 9)
    pan(-1.44, 1.44, 1.80, 3.5, 'velb', -.12)
    for u, h in ((-.57, 4.0), (.57, 4.0), (-1.44, 3.36), (1.44, 3.36)): lathe(u, -.52, 1.80, [(.065, 0), (.065, .03), (.048, .06), (.040, .10), (.036, h-1.98), (.055, h-1.94), (.045, h-1.90), (.070, h-1.82), (.070, h-1.80)], 'pal', F_(16, 9)); t = np.linspace(0, 1, F_(40, 18)); tube([(u+.042*cos(q*8*pi), -.52+.042*sin(q*8*pi), 1.94+(h-2.0-1.94+1.80)*q) for q in t], .009, 'or1', 5); nautile_(u, -.52, h+.09, .085, 'or1', .5, rz=0 if u > 0 else pi)
    f = AT(796, 1652, 200, 200); T = np.linspace(0, 2*pi, F_(33, 17)); nappe([[(.25*k*cos(q), -.62+.02*k*k, 4.40+.25*k*sin(q)) for q in T] for k in (0, .5, 1)], 'atb', uv=[f(.5+.47*k*cos(q), .5+.47*k*sin(q)) for k in (0, .5, 1) for q in T], vers=(0, -1, 0), L=9); nappe([[((.25+e)*cos(q), -.58-s, 4.40+(.25+e)*sin(q)) for q in T] for e, s in ((-.008, .02), (0, .05), (.025, .06), (.05, .03), (.05, -.03))], 'or1', vers=(0, -1, 0), L=9)
    for i in range(F_(13, 7)): a = pi*i/F_(12, 6); lisr([(.29*cos(a), -.56, 4.40+.29*sin(a)), (.36*cos(a+.10), -.58, 4.40+.36*sin(a+.10)), (.44*cos(a-.04), -.55, 4.40+.44*sin(a-.04))], [.022, .020, .004], 'or1', 6, 4)   # la couronne d'algues
objet('toiles')
with mur('orgue'), G.at(.36, 0, 0):
    with G.at(0, -.725, 1.27, rx=-.22): f = lambda a, b: (-.27+.54*a, -.006-.018*abs(sin(pi*a))**.5*.6, .02+.27*b); img(396, 1652, 400, 200, f, 'at', vers=(0, -1, 0), n=(F_(13, 7), 4))
# ================================================================== le mobilier
def pied(x, y, h=.16): lathe(x, y, 0, [(.0, 0), (.022, .004), (.030, .025), (.018, .05), (.034, .09), (.040, h)], 'or2', F_(14, 8))
objet('canape')   # le grand canapé en gondole, face à la baie ; (0, z = 1.45)
with G.at(0, -1.45, 0):   # la baie vers +y
    W, D = 1.42, .46; dos = lambda a: (W*1.02*sin(a), .28-(D+.30)*cos(a)*1.0)   # l'arc du dossier, a de -1.35 à 1.35
    Aq = 1.32; sm_ = lambda t: t*t*(3-2*t); hb = lambda a: .92-.30*sm_(min(1, abs(a)/Aq))
    capiton(lambda a, b, h: (lambda q: (q[0]*(1-.10*b*0-h/W*.8), q[1]+h*1.0+.10*(1-b), .44+(hb((a-.5)*2*Aq)-.44)*b))(dos((a-.5)*2*Aq)), 11, 2, 'vel', .055, (0, 1, .2))
    A = np.linspace(-Aq, Aq, F_(41, 21)); nappe([[(dos(a)[0]*(1+k*.13), dos(a)[1]-k*.13*cos(a), z) for a in A] for k, z in ((1, .14), (1.08, .5), (1, .74))], 'vel', vers='dehors', L=9)
    P = [(dos(a)[0]*1.065, dos(a)[1]-.065*cos(a), hb(a)+.02) for a in A]; Pn = np.array(P); [nappe([[(p[0]*(1+e/W), p[1]-e*cos(a), p[2]+h) for p, a in zip(P, A)] for e, h in ((-.085, -.05), (-.07, .02), (-.03, .055), (.03, .055), (.07, .02), (.085, -.05), (.07, -.12))], 'pal2', vers=(0, 0, 1), L=9)]; tube([(p[0]*(1-.055/W), p[1]+.055*cos(a), p[2]-.02) for p, a in zip(P, A)], .012, 'or1', F_(7, 4))
    coquille(0, P[len(P)//2][1]+.10, .93, .15, 'or1', 9, .4) if False else None
    with G.at(0, P[len(P)//2][1]+.0, .96, rz=pi): coquille(0, -.05, 0, .16, 'or1', 9, .4); [volu(s*.22, -.05, .06, .08, 0 if s < 0 else pi, s, .015, 'or1') for s in S2]
    for s in S2: volu(s*W*.985, .30, .60, .075, pi/2, s, .024, 'or1', 1.4); [pied(s*W*.9, .22), pied(s*W*.95, -.10), pied(s*W*.45, .30), pied(s*W*.6, -.40)]
    F_as = lambda a, b, h: (lambda q: (q[0]*(.955)*(b)+(q[0]*.93)*(1-b), (q[1]+.05)*(1-b)+.34*b+.06*b*cos((a-.5)*pi), .40+.075*(1-(2*b-1)**8)*(1-abs(2*a-1)**12)+h))(dos((a-.5)*2*Aq*.985)); capiton(F_as, 12, 4, 'vel2', .030, (0, 0, 1))
    A = np.linspace(0, 1, F_(33, 17)); nappe([[tuple(A_(*F_as(a, 1, 0)[:2], z)+A_(0, e, 0)) for a in A] for z, e in ((.42, .0), (.40, .025), (.34, .03), (.31, .02))], 'vel', vers=(0, 1, 0), L=9); nappe([[tuple(A_(*F_as(a, 1, 0)[:2], z)+A_(0, e, 0)) for a in A] for z, e in ((.31, .02), (.30, .035), (.24, .03), (.17, .022), (.14, .0))], 'pal2', vers=(0, 1, 0), L=9)
    Q = [tuple(A_(*F_as(a, 1, 0)[:2], .305)+A_(0, .036, 0)) for a in A]; perles(Q, .009, 'or1', F_(90, 40))
objet('fauteuil')   # un fauteuil crapaud, l'avant vers -y ; à l'origine
A = np.linspace(-1.75, 1.75, F_(29, 15)); fd = lambda a, r: (r*sin(a), r*cos(a)); hf = lambda a: .88-.24*(abs(a)/1.75)**1.6
capiton(lambda a, b, h: (lambda q: (fd(q, .33-h+.03*b)[0], fd(q, .33-h+.03*b)[1], .42+(hf(q)-.42)*b))((a-.5)*3.5), 8, 2, 'vel', .045, (0, -1, .1))
nappe([[(*fd(a, r), z) for a in A] for r, z in ((.40, .14), (.44, .40), (.42, .62))], 'vel', vers='dehors', L=9); nappe([[(*fd(a, r), hf(a)+h) for a in A] for r, h in ((.33, -.05), (.335, .02), (.36, .05), (.40, .05), (.43, .02), (.435, -.05), (.425, -.30))], 'vel2', vers=(0, 0, 1), L=9)
capiton(lambda a, b, h: (lambda q, r: (r*sin(q)*.99, r*cos(q)*.98-.04*b*(cos(q) < 0), .40+.09*(1-b**6)+h))((a-.5)*2*pi, .345*max(b, .02)), 8, 1, 'vel2', .022, (0, 0, 1), grille=(F_(40, 22), F_(9, 6)))
nappe([[(r*sin(q), r*cos(q), z) for q in np.linspace(0, 2*pi, F_(37, 21))] for r, z in ((.35, .43), (.375, .38), (.37, .30), (.355, .28))], 'vel', vers='dehors', L=9); nappe([[(r*sin(q), r*cos(q), z) for q in np.linspace(0, 2*pi, F_(37, 21))] for r, z in ((.355, .29), (.38, .275), (.375, .20), (.35, .16))], 'pal2', vers='dehors', L=9); n = F_(56, 0); [boule(.384*sin(q), .384*cos(q), .282, .0075, 'or1', nu=6, nv=4) for q in np.arange(n)*2*pi/max(n, 1)]; [pied(.27*cos(q), .27*sin(q), .18) for q in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4)]
objet('table')   # le bureau de Nemo : (x = -4.55, z = 1.35) ; le plateau de cuir, les cartes, le sextant, la lampe, le compas
with G.at(-4.55, -1.32, 0):
    TW, TD = .92, .46; nappe([[(x, y, .78) for x in (-TW, TW)] for y in (-TD, TD)], 'pal', vers=(0, 0, 1), L=.2); nappe([[(sx, sy, z) for sx, sy in ((-TW-e, -TD-e), (TW+e, -TD-e), (TW+e, TD+e), (-TW-e, TD+e), (-TW-e, -TD-e))] for e, z in ((0, .78), (.02, .775), (.025, .755), (.01, .735), (-.02, .72))], 'pal2h', vers='dehors', L=.3); pl(-TW+.10, TW-.10, -TD+.08, TD-.08, .779, .783, 'cuir', .001, .2)
    with G.at(0, 0, 0): [tube([(a, b, .785), (c, d, .785)], .005, 'or1', 4) for a, b, c, d in ((-TW+.1, -TD+.08, TW-.1, -TD+.08), (-TW+.1, TD-.08, TW-.1, TD-.08), (-TW+.1, -TD+.08, -TW+.1, TD-.08), (TW-.1, -TD+.08, TW-.1, TD-.08))]
    pl(-TW+.04, TW-.04, -TD+.04, TD-.04, .64, .74, 'pal', .008, .3); [(pl(x-.24, x+.24, s*(TD-.04)-.008, s*(TD-.04)+.008, .66, .725, 'pal2h', .006, 9), coquille(x, s*(TD-.03), .675, .032, 'or1', 5) if s < 0 else 0) for x in (-.56, 0, .56) for s in S2]
    for sx in S2:
        for sy in S2: x, y = sx*(TW-.09), sy*(TD-.09); lisr([(x, y, .66), (x+sx*.04, y+sy*.03, .56), (x+sx*.01, y+sy*.0, .34), (x-sx*.02, y-sy*.01, .16), (x+sx*.02, y+sy*.02, .04)], [.050, .044, .028, .020, .026], 'pal2', F_(10, 6), 6); boule(x+sx*.02, y+sy*.02, .035, .036, 'or1', nu=10, nv=7); LOIN or coquille(x+sx*.03, y-.05 if sy < 0 else y+.04, .54, .06, 'or1', 5)
    # le sextant sur son socle, le compas dans son cardan, la lampe d'opaline, la longue-vue, la plume
    with G.at(.60, .16, .785, rz=.5):
        pl(-.10, .10, -.06, .06, 0, .022, 'pal2h', .006, 9); q = np.linspace(-pi*5/6, -pi/6, 15); tube([(.13*cos(a), 0, .20+.13*sin(a)) for a in q], .007, 'or1', 6); [tube([(0, 0, .20), (.13*cos(a), 0, .20+.13*sin(a))], .005, 'or1', 5) for a in (q[0], q[-1], -pi/2+.2)]; tube([(-.05, -.01, .14), (.09, -.01, .16)], [.012, .016], 'or2', 9); [boule(x, 0, z, .012, 'or1', nu=7, nv=5) for x, z in ((0, .20), (.05, .08), (-.05, .08))]; tube([(0, 0, .02), (0, 0, .08)], .007, 'or1', 6)
    lathe(-.66, .20, .783, [(.075, 0), (.075, .012), (.03, .03), (.014, .06), (.022, .10), (.012, .13), (.012, .24), (.03, .25)], 'or1', F_(20, 10)); G.cur = 'lumieres'; lathe(-.66, .20, 1.05, [(.13, 0), (.135, .02), (.10, .085), (.05, .115), (.045, .115), (.09, .08), (.12, .015)], 'opa', F_(24, 12)); G.cur = 'table'; lathe(-.66, .20, 1.045, [(.137, 0), (.140, .008), (.135, .014)], 'or1', F_(24, 12)); LUMI.append((-5.21, -1.12, 1.02, 7, .05))
    tube([(-.36, -.30, .81), (-.10, -.33, .81)], .022, 'cuir', F_(12, 7)); [tube([(a, -.30-.115*(a+.36), .81), (b, -.30-.115*(b+.36), .81)], r, 'or1', F_(12, 7)) for a, b, r in ((-.38, -.35, .026), (-.24, -.22, .025), (-.11, -.02, .017), (-.02, 0, .020))]
    lathe(.36, .27, .783, [(.045, 0), (.045, .02), (.036, .045), (.020, .05), (.022, .06), (0, .058)], 'velb', F_(14, 8)); lisr([(.36, .27, .83), (.40, .28, .95), (.47, .30, 1.06)], [.003, .004, .001], 'pap', 5, 4); [feuille((.40+.02*k, .28+.005*k, .93+.03*k), (.7, .2+s*.5, .9), .07, .02, 'pap') for k in range(4) for s in S2]
objet('toiles')
with G.at(-4.55, -1.32, 0):
    img(1036, 1652, 512, 396, lambda a, b: (-.33+.66*a, -.22+.50*b, .787+.05*max(0, a-.93)*8*a+.012*(sin(a*7)*sin(b*5)*.3+.3)), 'at', vers=(0, 0, 1), n=(F_(19, 9), F_(11, 6)))
with mur('fond'): pass
# ------------------------------------------------ la fontaine : le grand bénitier sur ses dauphins de bronze (x = 3.3, z = .95)
objet('fontaine')
FX, FY = 3.35, -1.35
with G.at(FX, FY, 0):
    for q, (r, z0, z1) in enumerate(((.62, 0, .09), (.50, .09, .16))): n = 8; nappe([[(rr*cos(a), rr*sin(a), z) for a in np.arange(9)*pi/4+pi/8] for rr, z in ((r, z0), (r, z1-.02), (r-.025, z1), (0.001, z1))], ('mar2', 'mar')[q], vers='dehors', L=.16)
    for k in range(3):   # trois dauphins, la tête en bas, la queue sous la vasque
        a = k*2*pi/3+.5; P = []; t = np.linspace(0, 1, F_(16, 9))
        for q in t: r = .30-.20*sin(pi*q*.9)+.14*q*q; b = a+q*1.5; P.append((r*cos(b), r*sin(b), .20+.52*q+.05*sin(q*pi)))
        tube(P, .085*np.sin(np.clip(t*.86+.12, 0, 1)*pi)**.75+.012, 'brz2', F_(12, 7)); p = A_(*P[0]); d = A_(cos(a-.4), sin(a-.4), -.10); boule(*(p+d*.03), .068, 'brz2', (1, 1, .9), F_(12, 7), F_(8, 5)); tube([tuple(p+d*.06), tuple(p+d*.15)], [.032, .016], 'brz2', F_(8, 5)); [boule(*(p+d*.05+A_(-d[1], d[0], 0)*s*.045+A_(0, 0, .025)), .011, 'or1', nu=7, nv=5) for s in S2]
        e = A_(*P[-1]); u = A_(-sin(a+1.5), cos(a+1.5), 0); [nappe([[tuple(e+(u*s*.13*w+A_(cos(a+1.5), sin(a+1.5), 0)*.05*w+A_(0, 0, .05*w*w-.02*h))*1) for h in (-1, 0, 1)] for w in (0, .4, .8, 1.)], 'brz2', vers=(0, 0, 1), L=9) for s in S2]; m = A_(*P[len(P)//2]); LOIN or feuille(tuple(m), (cos(a+.7), sin(a+.7), .5), .13, .07, 'brz2')
    # la vasque : une valve de bénitier aux six grandes côtes, sa nacre dedans
    N_ = F_(97, 49); A = np.linspace(0, 2*pi, N_); rb = lambda a, k: (.62+.085*cos(a*9)*k**1.6)*(1+.10*cos(2*a)); K_ = np.linspace(.0, 1, F_(12, 7))
    nappe([[(rb(a, k)*k*cos(a), rb(a, k)*k*.86*sin(a), .74+.30*k**2.2+.050*cos(a*9)*k**3) for a in A] for k in K_], 'nac', vers=(0, 0, 1), L=9); nappe([[((rb(a, k)+.012)*k*cos(a), (rb(a, k)+.012)*k*.86*sin(a), .70+.30*k**2.0+.050*cos(a*9)*k**3) for a in A] for k in K_], 'mar', vers=(0, 0, -1), L=9); tube([(rb(a, 1)*1.008*cos(a), rb(a, 1)*1.008*.86*sin(a), 1.035+.050*cos(a*9)) for a in A], .016, 'nac2', F_(7, 4))
    LOIN or [tube([((rb(a, k)+.02)*k*cos(a), (rb(a, k)+.02)*k*.86*sin(a), .70+.30*k**2.0+.050*cos(a*9)*k**3-.008) for a in A], .009, 'mar', 5) for k in (.62, .74, .85, .94)]
    lathe(0, 0, .74, [(.05, 0), (.03, .05), (.045, .09), (.02, .13), (.035, .20), (.05, .23), (.02, .24)], 'or1', F_(18, 9)); [(boule(.30*cos(a), .26*sin(a), .80, .024, 'per', nu=9, nv=6), boule(.34*cos(a+.4), .30*sin(a+.4), .815, .018, 'per', nu=8, nv=5)) for a in np.arange(5)*1.26]
objet('eau'); T = np.linspace(0, 2*pi, F_(49, 25))
with G.at(FX, FY, 0): nappe([[(.52*k*(1+.05*cos(a*9)*k)*cos(a), .52*.86*k*(1+.05*cos(a*9)*k)*sin(a), .955) for a in T] for k in np.linspace(0, 1, F_(9, 5))], 'eau', vers=(0, 0, 1), L=9)
# ------------------------------------------------ les vitrines à coquillages (x = 1.6 et 3.2, au mur), le globe (x = 4.8), le scaphandre (x = 6.3)
def conque(x, y, z, r, m, m2, rz=0, rx=0):   # un grand buccin : la spire et ses épines
    with G.at(x, y, z, rz=rz, rx=rx):
        A = np.linspace(0, 5.2*2*pi, F_(110, 50)); s = np.exp(-.115*A); W_ = np.linspace(0, 2*pi, F_(10, 6)); nappe([[tuple(A_(r*q*.52*cos(a), r*q*.52*sin(a), r*(1.75-1.75*q))+(A_(cos(a), sin(a), 0)*cos(w)+A_(0, 0, 1)*sin(w))*r*q*.46) for w in W_] for a, q in zip(A, s)], m, vers='dehors', L=9); LOIN or [tube([tuple(A_(r*q*.9*cos(a), r*q*.9*sin(a), r*(1.75-1.75*q)+r*q*.12)), tuple(A_(r*q*1.35*cos(a), r*q*1.35*sin(a), r*(1.75-1.75*q)+r*q*.38))], [r*q*.10, .001], m2, 5) for a, q in zip(A[::5], s[::5]) if q > .2]
def corail(x, y, z, h, m, g, n=4, a0=pi/2, inc=0, e=.012):
    def br(p, d, l, e, k):
        q = p+d*l; tube([tuple(p), tuple((p+q)/2+g.normal(0, l*.06, 3)), tuple(q)], [e, e*.85, e*.7], m, F_(6, 4)); 
        if k: [br(q, (lambda v: v/np.linalg.norm(v))(d+g.normal(0, .55, 3)*A_(1, .5, .6)+A_(0, 0, .15)), l*g.uniform(.62, .85), e*.70, k-1) for _ in range(2 if LOIN else g.integers(2, 4))]
        else: boule(*q, e*.9, m, nu=5, nv=3)
    br(A_(x, y, z), A_(0, 0, 1), h*.34, e, n-(1 if LOIN else 0))
def etoile(x, y, z, r, m): [(tube([(x, y, z+.012), (x+r*cos(a)*.5, y+r*sin(a)*.5, z+.012), (x+r*cos(a), y+r*sin(a), z+.004)], [r*.24, r*.15, r*.03], m, F_(7, 5)), LOIN or [boule(x+r*k*cos(a), y+r*k*sin(a), z+.012+r*.17*(1-k), r*.035, 'per', nu=5, nv=3) for k in (.2, .4, .6, .8)]) for a in np.arange(5)*2*pi/5+.3]
objet('vitrines')
with mur('bib'):
    for u, sd in ((-1.6, 1), (-3.2, 2)):
        g = np.random.default_rng(sd); W, D = .66, .52
        with G.at(u, -D/2-.06, 0):
            for sx in S2:
                for sy in S2: x, y = sx*(W-.06), sy*(D/2-.05); lisr([(x, y, .80), (x+sx*.03, y+sy*.02, .68), (x, y, .40), (x-sx*.015, y-sy*.01, .16), (x+sx*.015, y+sy*.015, .03)], [.042, .038, .024, .018, .026], 'pal2', F_(9, 6), 5); boule(x+sx*.015, y+sy*.015, .03, .030, 'or1', nu=9, nv=6)
            pl(-W, W, -D/2, D/2, .72, .86, 'pal', .012, .25); [coquille(x, -D/2-.002, .755, .05, 'or1', 7) for x in (-.4, 0, .4)]; rinceau(-W+.04, W-.04, .742, .03, -D/2-.004, 'or1') if False else None; pl(-W+.02, W-.02, -D/2+.02, D/2-.02, .858, .866, 'velb', .002, .12)
            for sx in S2:
                for sy in S2: tube([(sx*(W-.015), sy*(D/2-.015), .86), (sx*(W-.015), sy*(D/2-.015), 1.30)], .010, 'or1', F_(8, 5))
            for z in (.868, 1.30): tube([(sx*(W-.015), sy*(D/2-.015), z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .010, 'or1', F_(7, 4))
            pl(-W+.01, W-.01, D/2-.06, D/2-.03, 1.24, 1.29, 'or2', .008, 9); LUMI.append((*(G.st[-2][0]@(G.st[-1][0]@A_(0, -.02, 1.24)+G.st[-1][1])+G.st[-2][1]), 2.6, .05))
            z = .867; L_ = [lambda x, y: conque(x, y, z+.055, .062, 'coq' if sd == 1 else 'nac2', 'nac', 1.1, 1.35), lambda x, y: corail(x, y, z, .30, 'cor' if sd == 1 else 'nac', g), lambda x, y: nautile_(x, y, z+.085, .095, 'nac', .46, m2='coq2', rz=.4), lambda x, y: etoile(x, y, z, .085, 'cor' if sd == 2 else 'coq'), lambda x, y: corail(x, y, z, .24, 'cor2', g)]
            for i, x in enumerate((-.50, -.25, .02, .28, .50)): L_[(i*(1 if sd == 1 else 2)+sd) % 5](x, .03 if i % 2 else -.02)
            for x, y, m in ((-.38, -.15, 'nac'), (.15, -.16, 'nac2'), (.40, -.14, 'nac')):
                with G.at(x, y, z+.012, rx=-1.05): coquille(0, 0, 0, .062, m, 9, .3)
            for x, y in ((-.12, -.14), (-.06, -.17), (-.09, -.10), (.55, -.12)): boule(x, y, z+.012, .012, 'per', nu=9, nv=6)
objet('verre_vit')
with mur('bib'):
    for u in (-1.6, -3.2):
        with G.at(u, -.26-.06, 0): W, D = .645, .245; nappe([[(sx*W, sy*D, z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for z in (.875, 1.295)], 'nac', vers='dehors', L=9); nappe([[(x, y, 1.302) for x in (-W, W)] for y in (-D, D)], 'nac', vers=(0, 0, 1), L=9)
objet('globe')   # le grand globe dans son berceau de palissandre
with G.at(4.95, -2.15, 0):
    R0_ = .40; ZG = .98; f = AT(0, 800, 1024, 512); U, V__ = np.linspace(0, 1, F_(49, 25)), np.linspace(.004, .996, F_(27, 15)); inc = .41; rt = rot(inc, 'y')
    G.cur = 'toiles'; nappe([[tuple(rt@A_(R0_*sin(pi*v)*cos(2*pi*u), R0_*sin(pi*v)*sin(2*pi*u), -R0_*cos(pi*v))+A_(0, 0, ZG)) for u in U] for v in V__], 'atb', uv=[f(u, v) for v in V__ for u in U], vers='dehors', L=9); G.cur = 'globe'
    q = np.linspace(0, 2*pi, F_(61, 31)); nappe([[tuple(rt@A_(r*cos(a), y, r*sin(a))+A_(0, 0, ZG)) for a in q] for r, y in ((.415, -.014), (.445, -.014), (.445, .014), (.415, .014), (.415, -.014))], 'or1', L=9); nappe([[(r*cos(a), r*sin(a), ZG+z) for a in q] for r, z in ((.425, .012), (.56, .012), (.57, 0), (.55, -.035), (.45, -.04), (.425, -.02))], 'pal2h', vers='dehors', L=9); [tube([(r*cos(a), r*sin(a), ZG+.014) for a in q], .006, 'or1', 5) for r in (.445, .545)]; [boule(.495*cos(a), .495*sin(a), ZG+.012, .008, 'or1', nu=6, nv=4) for a in np.arange(F_(36, 12))*2*pi/F_(36, 12)]
    for k in range(4): a = k*pi/2+pi/4; c, s = cos(a), sin(a); lisr([(.52*c, .52*s, ZG-.03), (.56*c, .56*s, .78), (.42*c, .42*s, .56), (.34*c, .34*s, .34), (.46*c, .46*s, .14), (.54*c, .54*s, .035)], [.040, .046, .036, .024, .024, .030], 'pal2', F_(10, 6), 6); boule(.54*c, .54*s, .035, .038, 'or1', nu=10, nv=7); lisr([(.36*c, .36*s, .32), (.18*c, .18*s, .26), (0, 0, .30)], .018, 'pal', 7, 5)
    lathe(0, 0, .20, [(0, 0), (.03, .01), (.05, .05), (.03, .09), (.07, .13), (.05, .17), (0, .20)], 'or1', F_(16, 9)); lathe(0, 0, ZG-.47, [(0, 0), (.02, .0), (.03, .03), (0, .05)], 'or1', 10)
objet('scaphandre')   # le casque de cuivre et sa collerette, sur une colonne de marbre (x = 6.3, z = 2.3)
with G.at(6.30, -2.30, 0, rz=-pi/4-.5):
    lathe(0, 0, 0, [(.26, 0), (.26, .06), (.22, .09), (.19, .12), (.17, .16), (.155, .5), (.15, .86), (.18, .90), (.16, .93), (.23, .97), (.23, 1.01), (0, 1.01)], 'mar2', F_(28, 14)); z = 1.01
    lathe(0, 0, z, [(.21, 0), (.24, .015), (.24, .03), (.20, .07), (.155, .11), (.15, .14), (.165, .145), (.165, .165), (.145, .175)], 'cui', F_(32, 16)); [boule(.222*cos(a), .222*sin(a), z+.045, .013, 'or1', nu=8, nv=5) for a in np.arange(12)*pi/6]; boule(0, 0, z+.30, .175, 'cui', (1, 1, 1.02), F_(30, 16), F_(20, 11)); lathe(0, 0, z+.468, [(.03, 0), (.03, .02), (.014, .03), (.014, .05), (0, .052)], 'or1', 12)
    for a in (-pi/2, -pi/2+1.35, -pi/2-1.35):   # les trois hublots grillagés
        d = A_(cos(a), sin(a), .03); d /= np.linalg.norm(d); u = np.cross(d, (0, 0, 1.)); u /= np.linalg.norm(u); v = np.cross(u, d); c = A_(0, 0, z+.31)+d*.158; q = np.linspace(0, 2*pi, F_(29, 15)); r = .078 if a == -pi/2 else .060
        nappe([[tuple(c+u*(r+e)*cos(b)+v*(r+e)*sin(b)+d*h) for b in q] for e, h in ((-.012, .02), (-.010, .045), (.004, .054), (.018, .046), (.022, .0))], 'or1', vers=tuple(d), L=9); nappe([[tuple(c+u*r*k*cos(b)+v*r*k*sin(b)+d*(.024+.012*(1-k*k))) for b in q] for k in (0, .5, 1)], 'ebn', vers=tuple(d), L=9); [tube([tuple(c+u*x*r+v*r*sqrt(1-x*x)*s+d*.05) for s in S2], .005, 'or1', 5) for x in (-.4, 0, .4)]; [tube([tuple(c+v*x*r+u*r*sqrt(1-x*x)*s+d*.052) for s in S2], .005, 'or1', 5) for x in (-.4, 0, .4)]; [boule(*(c+u*(r+.008)*cos(b)+v*(r+.008)*sin(b)+d*.052), .008, 'or2', nu=6, nv=4) for b in np.arange(8)*pi/4]
    lisr([(.10, .13, z+.36), (.20, .20, z+.34), (.26, .16, z+.18), (.24, .10, z+.02)], .018, 'cuir', F_(9, 6), 7); LUMI.append((5.9, -2.0, 2.4, 0, .1)) if False else None
objet('echelle')   # l'échelle de la trappe : les limons de laiton, les barreaux torsadés
for s in S2: tube([(-6.3, s*.25, z) for z in np.linspace(0, HM+HV-.12, 12)], .024, 'or1', F_(10, 6)); lathe(-6.3, s*.25, 0, [(.07, 0), (.07, .02), (.045, .035), (.032, .08), (.026, .10)], 'or2', F_(16, 9)); [boule(-6.3, s*.25, z, .034, 'or2', (1, 1, .6), 9, 6) for z in np.arange(.2, 4.9, .33)]
for z in np.arange(.2, 4.9, .33): tube([(-6.3, y, z) for y in (-.25, .25)], .016, 'or1', F_(9, 5)); LOIN or tube([(-6.3+.017*cos(t*30), -.20+.40*t, z+.017*sin(t*30)) for t in np.linspace(0, 1, 40)], .005, 'or2', 4)
objet('lustre')   # le lustre-poulpe : huit bras qui portent huit globes d'opaline
with G.at(0, 0, 0):
    ZL = 4.10; tube([(0, 0, HM+HV-.02), (0, 0, ZL+.30)], .014, 'or1', F_(8, 5)); lathe(0, 0, HM+HV-.10, [(.03, 0), (.06, .02), (.16, .05), (.18, .08)], 'or2', F_(20, 10)); LOIN or [tube([(.022*cos(t*26), .022*sin(t*26), ZL+.32+.60*t) for t in np.linspace(0, 1, 40)], .006, 'or2', 4)]
    P = [(.012, .34), (.05, .325), (.13, .27), (.175, .19), (.17, .11), (.12, .04), (.09, 0), (.10, -.04), (.07, -.08), (0, -.10)]; lathe(0, 0, ZL, [(r, z) for r, z in P[::-1]], 'brz2', F_(26, 13)); [(boule(.145*cos(a), .145*sin(a), ZL+.09, .034, 'or1', (1, 1, 1), 10, 7), boule(.170*cos(a), .170*sin(a), ZL+.09, .016, 'ebn', nu=8, nv=5)) for a in (pi/2+.45, pi/2-.45, -pi/2+.45, -pi/2-.45)]
    for k in range(8):
        a = k*pi/4+pi/8; c, s = cos(a), sin(a); L_ = .74 if k % 2 else .62; dz = 0 if k % 2 else -.10; P = [(.08*c, .08*s, ZL-.02), (.24*c, .24*s, ZL-.16+dz), (L_*.72*c, L_*.72*s, ZL-.20+dz), (L_*c, L_*s, ZL-.06+dz), (L_*.98*c, L_*.98*s, ZL+.08+dz)]; O = courbe(P, F_(8, 7)); r = np.linspace(.045, .016, len(O)); tube(O, r, 'brz2', F_(10, 6)); LOIN or [boule(*(O[j]+A_(0, 0, -r[j]*.9)), r[j]*.42, 'or1', (1, 1, .5), 7, 4) for j in range(3, len(O)-6, 2)]
        e = O[-1]; b = np.linspace(0, 2.6*pi, F_(20, 11)); tube([tuple(e+(A_(c, s, 0)*(-.05+(.05-.017*q/pi)*cos(q))+A_(0, 0, 1)*(.05-.017*q/pi)*sin(q))) for q in b], np.linspace(.015, .006, len(b)), 'brz2', 6); g = O[int(len(O)*.72)]; lathe(g[0], g[1], g[2]+.02, [(.02, 0), (.045, .015), (.04, .03)], 'or1', 12); G.cur = 'lumieres'; boule(g[0], g[1], g[2]+.115, .082, 'opa', nu=F_(18, 10), nv=F_(12, 7)); G.cur = 'lustre'; LUMI.append((g[0], g[1], g[2]-.10, 5.0, .08))
# ------------------------------------------------ la coursive derrière la porte : x de 7 à 11.2, z de -2.87 à -1.39
objet('coursive'); y0, y1, CL, CH = 1.39, 2.87, 4.2, 2.25; ym = (y0+y1)/2
nappe([[(7+CL*a, y, .002) for a in np.linspace(0, 1, 15)] for y in np.linspace(y0, y1, 5)], 'pal2h', vers=(0, 0, 1), L=9); nappe([[(7+CL*a, y, CH) for a in np.linspace(0, 1, 15)] for y in np.linspace(y0, y1, 5)], 'laqf', vers=(0, 0, -1), L=9); [nappe([[(7+CL*a, y, z) for a in np.linspace(0, 1, 15)] for z in np.linspace(0, CH, 8)], 'laq', vers=(0, s, 0), L=9) for y, s in ((y0, 1), (y1, -1))]; nappe([[(7+CL, y, z) for y in np.linspace(y0, y1, 5)] for z in np.linspace(0, CH, 7)], 'laqf', vers=(-1, 0, 0), L=9); nappe([[(7.0, y, z) for y in (y, y+.3)] for y, z in ()], 'laqf') if False else None
pl(7, 7+CL, ym-.34, ym+.34, .002, .014, 'vel', .004, .3); [tube([(7, ym+s*.33, .015), (7+CL, ym+s*.33, .015)], .008, 'gal', 5) for s in S2]
for x in (7.55, 8.85, 10.15): [nappe([[(x+u, ym+(y1-ym-h)*cos(a), 1.52+(CH-1.52-h)*sin(a)) if 0 < a < pi else (x+u, ym+(y1-ym-h)*(1 if a <= 0 else -1), 1.52+(a if a <= 0 else pi-a)*1.0) for a in np.r_[np.linspace(-1.5, 0, 4), np.linspace(.1, pi-.1, F_(15, 9)), np.linspace(pi, pi+1.5, 4)]] for u, h in ((-.05, 0), (-.05, .07), (-.03, .09), (.03, .09), (.05, .07), (.05, 0))], 'or2', vers=(0, 0, -1), L=9)]
for s in S2: yy = ym+s*(y1-ym); pl(7, 7+CL, *sorted((yy, yy-s*.03)), 0, .9, 'pal', .004, .4); pl(7, 7+CL, *sorted((yy, yy-s*.06)), .9, .94, 'palh', .010, .4); [tube([(x, yy-s*.08, z) for x in np.linspace(7, 7+CL, 8)], r, 'cui', F_(9, 6)) for z, r in ((2.02, .035), (1.92, .022))]
q = np.linspace(0, 2*pi, F_(33, 17)); nappe([[(11.2-s, ym+(.28+e)*cos(a), 1.4+(.28+e)*sin(a)) for a in q] for e, s in ((-.01, .0), (0, .04), (.03, .06), (.07, .04), (.08, 0))], 'or1', vers=(-1, 0, 0), L=9)
for x in (8.2, 9.5): lathe(x, ym, CH-.20, [(.0, 0), (.06, .02), (.085, .08), (.08, .13)], 'or2', F_(16, 9)) if False else None; G.cur = 'lumieres'; boule(x, ym, CH-.10, .085, 'opa', (1, 1, .8), F_(16, 9), F_(10, 6)); G.cur = 'coursive'; lathe(x, ym, CH-.06, [(.10, 0), (.12, .03), (.12, .06)], 'or1', F_(18, 10)); LUMI.append((x, ym, CH-.28, 9, .08))
objet('porte')   # la porte : les gonds à l'origine, elle s'étend vers -y (de 0 à .98), l'épaisseur vers -x ; hauteur 2.05
pl(-.035, .035, -.98, 0, .0, 2.05, 'brz2', .012, .25)
for z0, z1 in ((.12, .95), (1.80, 1.96)):
    for s in S2:
        with G.at(s*.035, -.49, 0, rz=pi/2*(1 if s > 0 else -1)): profil([(-.40, z0), (.40, z0), (.40, z1), (-.40, z1)], [(0, 0), (.004, .014), (.02, .016), (.032, .002)], 'or1', L=9); z1-z0 > .5 and (coquille(0, -.0, .42, .16, 'or1', 9), [volu(q_*.20, -.004, .56, .09, 0 if q_ < 0 else pi, q_, .013, 'or1') for q_ in S2])
q = np.linspace(0, 2*pi, F_(33, 17)); [nappe([[(s*(.035+h), -.49+(.20+e)*cos(a), 1.40+(.20+e)*sin(a)) for a in q] for e, h in ((-.02, .004), (-.012, .026), (.006, .036), (.03, .026), (.04, 0))], 'or1', vers=(s, 0, 0), L=9) for s in S2]; [boule(s*.062, -.49+.215*cos(a), 1.40+.215*sin(a), .012, 'or2', nu=7, nv=4) for s in S2 for a in np.arange(12)*pi/6]
for s in S2: lisr([(s*.04, -.89, 1.02), (s*.10, -.89, 1.02), (s*.105, -.82, 1.02), (s*.095, -.72, 1.0)], [.014, .013, .012, .009], 'or1', F_(9, 5), 6); lathe(s*.036, -.89, 1.02, [(0, 0)], 'or1', 8) if False else None
[lathe(0, .0, z, [(.05, 0), (.05, .14), (.03, .16), (0, .17)], 'or2', F_(12, 7)) for z in (.25, 1.70)]; G.cur = 'lumieres2'; G.objs.setdefault('lumieres2', []); nappe([[(s*.036, -.49+.185*k*cos(a), 1.40+.185*k*sin(a)) for a in q] for s in (-1,) for k in (0, 1)], 'lum', vers=(-1, 0, 0), L=9)
objet('socle')   # le socle du robot (Titanic) : à l'origine, haut de .57, rayon .5
lathe(0, 0, 0, [(.62, 0), (.62, .05), (.58, .07), (.60, .10), (.53, .13), (.50, .17), (.47, .42), (.52, .46), (.50, .49), (.56, .52), (.56, .56), (.52, .57), (0, .57)], 'pal2', F_(48, 24)); [tube([(r*cos(a), r*sin(a), z) for a in np.linspace(0, 2*pi, F_(49, 25))], .010, 'or1', F_(7, 4)) for r, z in ((.625, .05), (.535, .135), (.525, .46), (.565, .54))]; [(lambda c: None)(0) for _ in ()]
for i in range(8):
    a = i*pi/4
    with G.at(.485*cos(a), .485*sin(a), .20, rz=a+pi/2): coquille(0, -.0, .0, .11, 'or1', 7, .35); LOIN or volu(.16, .0, .12, .045, 0, 1, .009, 'or1')
if __name__ == '__main__':
    G.objs = {k: v for k, v in G.objs.items() if v}; NOMS = list(G.objs); tx0 = {n: m['tex'] for n, m in MAT.items()}; D0 = {}
    for n in NOMS:
        D0[n] = dict(zip('VNUMT', _maillage(n))); nm = list(MAT); h = np.isin(D0[n]['M'], [i for i, q in enumerate(nm) if q.endswith('h') and MAT[q]['tex'] == 'veine']); D0[n]['U'][h] = D0[n]['U'][h][:, ::-1]
    print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), len(LUMI), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/salon_nautilus.pkl'; HORS = ('fauteuil', 'porte', 'socle', 'lame'); VU = ('lumieres', 'lumieres2', 'verre_vit'); plein = lambda D: D.update(J=np.full((len(D['V']), 3), .35), L=np.full((len(D['V']), 3), 1.))
    if MOB: A = pickle.load(open(TMP, 'rb')); [plein(D0[n]) if n in VU else copier(D0[n], A[n]) for n in NOMS]
    elif 'ecrit' in sys.argv: D0 = pickle.load(open(TMP, 'rb'))   # (déjà éclairé : on réécrit seulement le fichier)
    else:
        def poser_(n): o, D = poser(n); D['U'] = D0[n]['U']; D0[n] = D; return o
        scene(); c_ = bpy.context.scene.cycles; c_.max_bounces = 5; c_.diffuse_bounces = 4; O = {n: poser_(n) for n in NOMS if n not in HORS and n not in VU}; me = O.pop('x', None)
        FA = [bpy.data.objects.new('f%d' % i, None) for i in ()]; fo, Df = poser('fauteuil'); FAUT = [(-2.05, .80, -.60), (2.15, .62, .55)]
        for i, (x, z, a) in enumerate(FAUT): o = fo if i == 0 else bpy.data.objects.new('f2', fo.data); o.location = (x, -z, 0); o.rotation_euler = (0, 0, a+pi); i and bpy.context.scene.collection.objects.link(o)
        pl_ = bpy.data.meshes.new('po'); pl_.from_pydata([(6.96, 1.64, 0), (6.96, 2.62, 0), (6.96, 2.62, 2.05), (6.96, 1.64, 2.05)], [], [(0, 1, 2, 3)]); po = bpy.data.objects.new('po', pl_); bpy.context.scene.collection.objects.link(po)
        CH_ = (1., .70, .40); LP = [lampe(p[:3], p[3]*3.2, CH_, p[4]) for p in LUMI]+[surface(((XV[i]+XV[i+1])/2, 0, HM+HV-.16), ((XV[i]+XV[i+1])/2, 0, 0), 1.2, 1.0, 26, (1., .80, .55)) for i in range(1, 9)]+[surface((-6.3, 0, HM+HV-.15), (-6.3, 0, 0), .6, .6, 20, (1., .84, .6))]
        MR = [surface((0, LZ+.25, YB2), (0, 0, YB2-.25), 2.6, 2.6, 420, (1, 1, 1))]
        def tour_(cle, noms): [D0[n].__setitem__(cle, lisse(D0[n], remplir(D0[n], cuire(O[n], SPP)), r=.045)) for n in noms]; print(cle, {n: np.percentile(D0[n][cle].mean(1), [5, 50, 95]).round(2).tolist() for n in noms}, round(time.time()-t0), 's', flush=True)
        for cle in 'LJ':
            for q in LP: q.hide_render = cle == 'J'
            for q in MR: q.hide_render = cle == 'L'
            fond((1., .75, .5), .05 if cle == 'L' else 0.); tour_(cle, list(O))
        for n in HORS:
            scene(); o = poser_(n); O[n] = o; fond((1., .78, .52), .22); surface((-.4, -.9, 2.8), (0, 0, .4), 1.6, 1.6, 34, CH_); surface((1.6, .8, 2.2), (0, 0, .5), .8, .8, 12, CH_); tour_('L', [n]); [setattr(q.data, 'energy', 0) for q in bpy.context.scene.objects if q.type == 'LIGHT']; fond((1, 1, 1), .10); surface((0, -2.6, 1.5) if n != 'lame' else (0, -2.5, .5), (0, 0, .5), 2., 2., 120, (1, 1, 1)); tour_('J', [n])
        for n in VU: plein(D0[n]) if n in D0 else 0
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/salon{'-l' if MOB else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

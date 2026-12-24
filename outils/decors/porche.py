# Le portail de la caserne, 82 rue du Faubourg-Poissonnière : sculpté d'après le vrai (l'arc à bossages piqués, le navire de Paris, les claustras, les casques, l'inscription)
#   python porche.py <dossier> [échantillons] [leger]     Repère : x à droite, y vers l'intérieur (0 = le nu de la façade), z en haut
import sys, os, pickle, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sculpt; from sculpt import *; from sculpt import _maillage
LEGER = 'leger' in sys.argv; sculpt.FIN = .5 if LEGER else 1.
OUT = sys.argv[1]; SPP = int(sys.argv[2]) if len(sys.argv) > 2 else 64; NR = np.random.default_rng(3); t0 = time.time()
mat('piquee', '#efe9dd', tex='piquee', ech=1.); mat('piquee2', '#e4ddcf', tex='piquee', ech=1.); mat('piquee3', '#f6f1e6', tex='piquee', ech=1.)
mat('taille', '#f1ebdf', tex='taille', ech=1.2); mat('sculpte', '#f6f1e7', tex='taille', ech=1.2); mat('joint', '#a89c86', tex='taille', ech=1.2); mat('ombre', '#5c5347', tex='taille', ech=1.2)
K_ = 6.8/900; px = lambda c, r: ((c-433)*K_, 4.4+(812-r)*K_)   # (un point de la photo de référence, en mètres)
Z0, R, F0, XB = 6.0, 2.55, -.55, 4.1    # la naissance de l'arc, son rayon, le nu du frontispice, son bord
def pierre(poly, y0, y1, m, j=.011, b=.022, md='taille', L=.2):
    """un bloc : son contour (x, z), du devant y0 au fond y1 ; joint creux j, arête abattue b"""
    P = np.asarray(poly, float); c = P.mean(0); s = .5*((P[:, 0]*np.roll(P[:, 1], -1)-np.roll(P[:, 0], -1)*P[:, 1]).sum()); P = P if s > 0 else P[::-1]; n = len(P)
    def rentre(e):
        O = []
        for i in range(n):
            d0 = P[i]-P[i-1]; d1 = P[(i+1) % n]-P[i]; d0 = d0/np.linalg.norm(d0); d1 = d1/np.linalg.norm(d1); n0, n1 = np.array([-d0[1], d0[0]]), np.array([-d1[1], d1[0]]); O.append(P[i]+(n0+n1)/max(.35, 1+n0@n1)*e)
        return np.array(O)
    A, B = rentre(j), rentre(j+b); v = lambda Q, y: np.c_[Q[:, 0], np.full(n, y), Q[:, 1]]; i = np.arange(n); k = (i+1) % n
    G.add(np.r_[v(A, y1), v(A, y0+b*.7)], [np.stack([i, k, k+n, i+n], 1)], md, L=.3); G.add(np.r_[v(A, y0+b*.7), v(B, y0)], [np.stack([i, k, k+n, i+n], 1), (i+n)[None]], m, L=L, ang=25)
def rect(x0, x1, z0, z1): return [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
tm = lambda: ('piquee', 'piquee', 'piquee2', 'piquee3')[int(NR.integers(4))]
av = lambda: F0-NR.uniform(0, .022)
# ------------------------------------------------------------------ l'arc : les claveaux se raccordent aux assises, en escalier
G.objet('porche'); HA = .44; ZJ = [Z0+HA*j for j in range(10)]; RE = np.interp(range(10), [0, 4, 9], [3.45, 3.62, 4.22]); XV = [math.sqrt(r*r-(z-Z0)**2) for r, z in zip(RE, ZJ)]; HAUT = ZJ[9]
arc = lambda a, b, n=4: [(R*math.cos(t), Z0+R*math.sin(t)) for t in np.linspace(a, b, n)]
for s in (-1, 1):
    m_ = lambda P: [(s*x, z) for x, z in P]; an = [math.atan2(z-Z0, x) for x, z in zip(XV, ZJ)]
    for j in range(9):
        pierre(m_(arc(an[j+1], an[j])+[(XV[j], ZJ[j]), (XV[j], ZJ[j+1]), (XV[j+1], ZJ[j+1])]), av(), .0, tm())
        x0 = XV[j]; lg = XB-x0; c = [x0, XB] if lg < 1.15 else [x0, x0+lg*(.42 if j % 2 else .6), XB]
        for a, b in zip(c, c[1:]): pierre(m_(rect(a, b, ZJ[j], ZJ[j+1])), av(), .0, tm())
    a1, a2 = math.atan2(HAUT-Z0, .90), math.atan2(HAUT-Z0, .27); pierre(m_(arc(a1, an[9], 3)+[(XV[9], HAUT), (.90, HAUT)]), av()-.02, .0, tm()); pierre(m_(arc(a2, a1, 3)+[(.90, HAUT), (.27, HAUT)]), av()-.03, .0, tm())
    # l'imposte : un gros quart de rond creux qui porte l'arc
    U = np.linspace(0, pi/2, 10); C = [(2.72+.42*(1-math.cos(u)), 5.96-.42*math.sin(u)) for u in U]; pierre(m_([(XB+.02, 5.985), (2.60, 5.985), (2.60, 5.95)]+C[1:-1]+[(3.14, 5.54), (XB+.02, 5.54)]), F0-.05, .0, 'taille', 0, .012)
    pierre(m_(rect(2.42, 2.9, 5.47, 5.985)), -.33, 0, 'taille', 0, .01); 
    # les piédroits
    z = 5.54; k = 0
    while z > .5:
        z1 = max(.42, z-HA) if z-HA > .6 else .42; xi = 2.42 if z <= 4.45 else 2.86; c = [xi, XB] if k % 2 else [xi, xi+(XB-xi)*.56, XB]
        for a, b in zip(c, c[1:]): pierre(m_(rect(a, b, z1, z)), av(), .0, tm())
        z = z1; k += 1
    pierre(m_(rect(2.40, XB+.05, 0, .42)), F0-.06, 0, 'taille', 0, .02); pierre(m_(rect(2.40, 2.88, 4.4, 5.5)), -.30, 0, 'taille', 0, .008)
    nappe([[(s*XB-s*.012, F0+.05, z), (s*XB-s*.012, 0, z)] for z in (0, HAUT)], 'joint', vers=(s, 0, 0)); 
    nappe([[(s*(2.43 if z < 4.45 else 2.87), F0+.04, z), (s*XB-s*.012, F0+.04, z)] for z in (0, 4.44, 4.46, 5.6)], 'joint', vers=(0, -1, 0))
    nappe([[(s*(R+.012)*math.cos(t), F0+.04, Z0+(R+.012)*math.sin(t)), (s*min(XB-.012, 6*math.cos(t)), F0+.04, min(HAUT, Z0+6*math.sin(t)))] for t in np.linspace(0, pi/2, 40)], 'joint', vers=(0, -1, 0))
# la clé, qui monte jusque dans la corniche
pierre([(-.19, Z0+R-.13), (.19, Z0+R-.13), (.33, 10.86), (-.33, 10.86)], F0-.17, 0, 'piquee3', 0, .03)
# la corniche qui coiffe le frontispice
P0 = [(0, HAUT), (.03, HAUT+.01), (.03, HAUT+.09), (.06, HAUT+.12), (.10, HAUT+.19), (.10, HAUT+.25), (.20, HAUT+.36), (.24, HAUT+.40), (.24, HAUT+.52), (.20, HAUT+.56), (.0, HAUT+.68)]
with G.at(0, 0, 0):
    B_ = XB; nappe([[(-B_-s, 0, z), (-B_-s, F0-s, z)]+[(x, F0-s, z) for x in np.linspace(-3.6, 3.6, 25)]+[(B_+s, F0-s, z), (B_+s, 0, z)] for s, z in P0], 'taille', vers=(0, -1, 0), L=.4)
    nappe([[(-B_, F0, HAUT+.68), (B_, F0, HAUT+.68)], [(-B_, 0, HAUT+.72), (B_, 0, HAUT+.72)]], 'taille', vers=(0, 0, 1))
    for x in np.arange(-3.96, 4, .22):
        if abs(x) > .42: bx(x-.06, x+.06, F0-.17, F0-.02, HAUT+.13, HAUT+.25, 'taille', .012)
# ------------------------------------------------------------------ le tympan : l'archivolte, les claustras de pierre
nappe([[(r*math.cos(t), -.02, Z0+r*math.sin(t)) for r in (.0, 1.3, R+.02)] for t in np.linspace(0, pi, 41)], 'ombre', vers=(0, -1, 0))
T_ = np.linspace(0, pi, 61); nappe([[(r*math.cos(t), y, Z0+r*math.sin(t)) for t in T_] for r, y in ((R+.01, -.33), (R-.05, -.35), (R-.06, -.32), (R-.17, -.31), (R-.18, -.34), (R-.215, -.34), (R-.225, -.30), (R-.225, -.02))], 'taille', vers=(0, -1, 0))
RI = R-.2
for s in (-1, 1):
    for x in np.arange(1.03+.31, 2.35, .31): h = math.sqrt(max(0, RI*RI-x*x)); h > .1 and bx(s*x-.042, s*x+.042, -.27, -.02, Z0, Z0+h, 'taille', .012)
    for z in np.arange(.325, 2.3, .335):
        h = math.sqrt(max(0, RI*RI-z*z))
        if h > 1.02: bx(*sorted((s*1.0, s*h)), -.24, -.02, Z0+z-.042, Z0+z+.042, 'taille', .012)
        for x in np.arange(1.34, 2.35, .31):
            if x*x+z*z < (RI-.05)**2: bx(s*x-.052, s*x+.052, -.295, -.2, Z0+z-.075, Z0+z+.02, 'taille', .014)   # (le petit tenon à chaque croisement)
    bx(*sorted((s*.97, s*1.04)), -.33, -.02, Z0, Z0+2.10, 'taille', .012)
# le bandeau sous l'arc, et la table de l'inscription
pierre(rect(-2.46, 2.46, 5.47, 5.99), -.33, 0, 'taille', 0, .012); [bx(-2.5, 2.5, y, 0, a, b, 'taille', .01) for y, a, b in ((-.38, 5.93, 6.02), (-.36, 5.44, 5.50))]; nappe([[(-.02+x*.0, -.332, z), (-.012, -.332, z)] for x, z in ((0, 5.52), (0, 5.92))], 'joint', vers=(0, -1, 0))
bx(-2.42, 2.42, -.22, 0, 4.40, 5.46, 'taille', .01); profil([(-2.32, 4.47), (2.32, 4.47), (2.32, 5.40), (-2.32, 5.40)], [(0, .22), (0, .265), (.02, .275), (.045, .27), (.06, .245), (.075, .24)], 'taille'); nappe([[(-2.25, -.24, 4.54), (2.25, -.24, 4.54)], [(-2.25, -.24, 5.33), (2.25, -.24, 5.33)]], 'taille', vers=(0, -1, 0))
def texte(t, x, z, h, m='sculpte', ec=1.0):
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(POLICE); c.align_x = 'CENTER'; c.size = 1; c.space_character = ec; c.extrude = .10; c.bevel_depth = .018; c.bevel_resolution = 1; c.resolution_u = 2 if LEGER else 5; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; hh = V[:, 1].max()-V[:, 1].min(); k = h/hh; V = np.c_[V[:, 0]*k+x, -.24-(V[:, 2]+.1)*.17, (V[:, 1]-V[:, 1].min())*k+z]
    by = {}; [by.setdefault(len(f), []).append(f) for f in F]; G.add(V, [np.array(v) for v in by.values()], m, L=.5, ang=35); o.to_mesh_clear(); bpy.data.objects.remove(o)
POLICE = os.environ.get('POLICE', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf')
texte('CASERNE', px(418, 0)[0], px(0, 716)[1], .235, ec=1.08); texte('DE', px(341, 0)[0], px(0, 742)[1], .135); texte('LA', px(490, 0)[0], px(0, 742)[1], .135); texte('NOUVELLE', px(279, 0)[0], px(0, 786)[1], .225, ec=1.05); texte('FRANCE', px(580, 0)[0], px(0, 791)[1], .225, ec=1.08)
# les deux casques et leurs lambrequins
def volute(x, z, r, s, y, e, m='sculpte', t=2.1, a0=0): P = [(x+s*r*math.exp(-.20*u)*math.cos(u+a0), y-.012*u, z+r*math.exp(-.20*u)*math.sin(u+a0)) for u in np.linspace(0, t*2*pi, int(22*t))]; tube(P, np.linspace(e, e*.45, len(P)), m, 8)
for c in (208, 627):
    x, z = px(c, 712)
    with G.at(x, -.25, z):
        boule(0, -.02, 0, .20, 'sculpte', (1, .62, .95), 24, 14); nappe([[(r*math.cos(t), -.03-.13*math.sin(max(0, -math.sin(t)))-.0, -.075+h+.045*math.sin(t)*(r/.24)) for t in np.linspace(pi, 2*pi, 25)] for r, h in ((.19, .035), (.235, .02), (.25, .0), (.245, -.02), (.19, -.03))], 'sculpte', vers='dehors')
        boule(0, -.06, -.115, .115, 'ombre', (1.05, .75, .8), 18, 10); lisr([(-.13, -.10, -.10), (0, -.175, -.17), (.13, -.10, -.10)], [.012, .018, .012], 'sculpte', 8); lisr([(0, -.02, .19), (0, -.115, .14), (0, -.155, .02), (0, -.165, -.05)], [.02, .022, .02, .014], 'sculpte', 8); [boule(q*.155, -.10, -.02, .022, 'sculpte') for q in (-1, 1)]
        for s in (-1, 1): volute(s*.205, .15, .065, s, -.03, .024, t=1.3, a0=-1.2); volute(s*.235, -.0, .055, s, -.03, .022, t=1.2, a0=-1.5); volute(s*.20, -.17, .07, s, -.03, .024, t=1.3, a0=1.2); lisr([(s*.15, -.05, .11), (s*.24, -.05, .07), (s*.20, -.05, -.06), (s*.25, -.05, -.10), (s*.15, -.05, -.20)], [.02, .026, .022, .024, .012], 'sculpte', 8)
# ------------------------------------------------------------------ le navire de Paris, sur sa table
bx(-.98, 1.0, -.30, -.02, Z0, 8.42, 'sculpte', .015); profil([(-.97, 6.02), (.99, 6.02), (.99, 8.40), (-.97, 8.40)], [(0, .30), (0, .345), (.03, .35), (.045, .335), (.05, .30)], 'taille'); Y = -.30
def q(c, r, y=0): x, z = px(c, r); return (x, Y-y, z)
# la coque : des sections bombées, ses bordages, ses préceintes
S = np.linspace(0, 1, 29 if not LEGER else 15); cx_ = lambda u: 333+u*176; haut = lambda u: np.interp(u, [0, .12, .35, .6, .85, 1], [441, 456, 470, 470, 462, 452]); bas = lambda u: np.interp(u, [0, .06, .16, .32, .55, .8, .93, 1], [452, 484, 508, 521, 524, 519, 506, 478]); gon = lambda u: .20*(1-abs(2*u-1)**3.2)**.6+.015
W = np.linspace(0, 1, 13); nappe([[q(cx_(u)+(4*math.sin(w*pi) if u > .9 else 0), haut(u)+(bas(u)-haut(u))*w, gon(u)*(.62+.55*math.sin(min(1, w*1.05)*pi*.62))*(1-w**5*.9)) for u in S] for w in W], 'sculpte', vers=(0, -1, 0), L=.2)
for w, e in ((0, .017), (.14, .010), (.30, .014), (.46, .007), (.60, .007), (.74, .007)): tube([q(cx_(u), haut(u)+(bas(u)-haut(u))*w, gon(u)*(.62+.55*math.sin(min(1, w*1.05)*pi*.62))*(1-w**5*.9)+.004) for u in S], e, 'sculpte', 7)
nappe([[q(cx_(u), haut(u)+d, y) for u in S] for d, y in ((2, .0), (2, .10))], 'sculpte', vers=(0, 0, 1))
for u in np.linspace(.16, .84, 9): boule(*q(cx_(u), haut(u)+(bas(u)-haut(u))*.22, gon(u)*.98+.008), .015, 'sculpte', nu=8, nv=5)
lisr([q(345, 470, .05), q(336, 448, .09), q(322, 436, .07), q(312, 432, .05)], [.03, .03, .022, .012], 'sculpte'); lisr([q(330, 440, .07), q(305, 414, .06), q(300, 398, .05)], [.016, .013, .006], 'sculpte')   # l'étrave, le beaupré
# le château arrière et sa galerie à balustres, le gouvernail
for r0, r1, a, b, y in ((447, 456, 474, 547, .20), (425, 430, 478, 545, .19), (456, 474, 486, 541, .16)): (xa, za), (xb, zb) = px(a, r1), px(b, r0); bx(xa, xb, Y-y, Y, za, zb, 'sculpte', .01)
for c in np.arange(481, 545, 7.5): x, z = px(c, 447); lathe(x, Y-.165, z, [(.012, 0), (.021, .03), (.012, .07), (.018, .12), (.014, .13)], 'sculpte', 8)
x, z = px(480, 446); bx(x, px(543, 0)[0], Y-.12, Y, z, px(0, 428)[1], 'ombre', .004); lisr([q(505, 470, .07), q(512, 500, .08), q(520, 530, .06)], [.035, .04, .03], 'sculpte')
for c, r in ((492, 465), (508, 465), (524, 465)): x, z = px(c, r); bx(x-.03, x+.03, Y-.175, Y-.15, z-.04, z+.035, 'ombre', .006)
# les mâts, les hunes, les vergues
for c0, r0, c1, r1, e in ((368, 462, 376, 292, .021), (437, 466, 446, 276, .026), (505, 440, 516, 300, .020)): lisr([q(c0, r0, .05), q(c1, r1, .04)], [e, e*.6], 'sculpte'); boule(*q(c1, r1-2, .045), .022, 'sculpte')
def voile(hg, hd, bd, bg, y, cre, m='sculpte', plis=5):
    """une voile gonflée : ses quatre coins (photo), sa vergue, ses laizes, ses ris"""
    nu, nv = (15, 13) if not LEGER else (9, 7); hg, hd, bd, bg = [np.array(p, float) for p in (hg, hd, bd, bg)]; O = []
    f = lambda u, v: q(*((1-v)*((1-u)*hg+u*hd)+v*((1-u)*bg+u*bd)+np.array([-9*math.sin(v*pi)*(1-.5*u), 7*math.sin(u*pi)*v*v*-1.2])), y+cre*math.sin(pi*min(1, .10+v*.86))**.75*(.35+.65*math.sin(pi*min(1, max(0, .06+u*.88)))**.6)+.007*math.sin(u*plis*2*pi)*(1-v)**1.5)
    U, V_ = np.linspace(0, 1, nu*2-1), np.linspace(0, 1, nv); nappe([[f(u, v) for u in U] for v in V_], m, L=.3, vers=(0, -1, 0)); nappe([[(p[0], p[1]+.028, p[2]) for p in [f(u, v) for u in U]] for v in V_], m, L=.3, vers=(0, 1, 0))
    tube([f(0, v) for v in V_], .011, m, 7); tube([f(1, v) for v in V_], .011, m, 7); tube([f(u, 1) for u in U], .013, m, 7); [tube([(lambda p: (p[0], p[1]-.003, p[2]))(f(u, v)) for u in U], .0045, m, 5) for v in (.30, .86)]
    a, b = np.array(f(0, 0)), np.array(f(1, 0)); d = (b-a)*.09; tube([a-d, (a+b)/2+[0, -.012, .012], b+d], np.array([.010, .021, .010]), m, 8)
voile((491, 317), (541, 317), (546, 356), (478, 362), .05, .11); voile((489, 362), (547, 359), (536, 421), (468, 416), .06, .14)
voile((352, 306), (394, 297), (391, 341), (346, 351), .05, .12); voile((347, 350), (396, 337), (402, 420), (329, 437), .07, .19)
voile((419, 288), (478, 283), (487, 318), (411, 322), .08, .12); voile((411, 324), (480, 319), (481, 380), (397, 390), .09, .17); voile((402, 391), (479, 383), (473, 446), (411, 448), .10, .18)
# les haubans en échelle
for (a0, a1, ra), (b0, b1, rb) in (((381, 389, 368), (376, 413, 462)), ((452, 458, 440), (428, 463, 468)), ((497, 503, 418), (484, 512, 426))):
    n = 6 if rb-ra > 40 else 5
    for k in range(n+1): u = k/n; tube([q(a0+(a1-a0)*u, ra, .035), q(b0+(b1-b0)*u, rb, .13)], .0055, 'sculpte', 5)
    for v in np.linspace(.12, .95, 9 if rb-ra > 40 else 3): tube([q(a0+(b0-a0)*v, ra+(rb-ra)*v, .037+.095*v), q(a1+(b1-a1)*v, ra+(rb-ra)*v, .037+.095*v)], .0045, 'sculpte', 5)
for a, b in (((376, 294), (446, 280)), ((446, 280), (516, 302)), ((376, 294), (302, 400)), ((516, 302), (545, 425))): tube([q(*a, .04), q((a[0]+b[0])/2, (a[1]+b[1])/2+4, .035), q(*b, .05)], .005, 'sculpte', 5)
[nappe([[q(c0+l*u, r0-h*v+3*math.sin(u*5+v*2), .03+.012*math.sin(u*9)*v) for u in np.linspace(0, 1, 9)] for v in (0, .5, 1)], 'sculpte', vers=(0, -1, 0)) for c0, r0, l, h in ((377, 291, -26, 9), (447, 275, 26, 9))]   # les flammes
# la mer : des vagues ourlées, la table, les grosses volutes
for k, (r, y, a, n) in enumerate(((520, .10, 6, 9), (530, .15, 6, 8), (540, .19, 5, 7))):
    C = np.linspace(338, 522, 60); nappe([[q(c, r+(0 if w == 0 else 7 if w == 1 else 22)-a*abs(math.sin((c-338)/184*n*pi+k))*(w < 1.5), y*(1 if w else .75)+(.02 if w == 1 else 0)) for c in C] for w in (0, 1, 2)], 'sculpte', vers=(0, -1, 0)); tube([q(c, r-a*abs(math.sin((c-338)/184*n*pi+k)), y*.80) for c in C], .012, 'sculpte', 6)
C = np.linspace(-1, 1, 25); nappe([[q(426+c*62, r+3*c*c, y) for c in C] for r, y in ((533, .15), (535, .245), (540, .255), (551, .19), (560, .235), (565, .24), (568, .15))], 'sculpte', vers=(0, -1, 0)); nappe([[q(426+c*78, r, y) for c in C] for r, y in ((566, .12), (570, .20), (586, .23), (596, .17), (597, 0))], 'sculpte', vers=(0, -1, 0))
for s, c in ((-1, 333), (1, 519)):
    x, z = px(c, 541)
    with G.at(x, Y-.02, z, rx=pi/2): lathe(0, 0, 0, [(.165, 0), (.165, .14), (.15, .17), (.12, .17), (.11, .15)], 'sculpte', 30)
    P = [(x+s*(.138-.0088*u)*math.cos(u+.6), Y-.17-.008*u, z+(.138-.0088*u)*math.sin(u+.6)) for u in np.linspace(0, 12.6, 70)]; tube(P, np.linspace(.024, .012, 70), 'sculpte', 8); boule(x, Y-.26, z, .036, 'sculpte')
    lisr([(x+s*.02, Y-.10, z-.13), (x-s*.12, Y-.13, z-.22), (x-s*.27, Y-.14, z-.27), (x-s*.33, Y-.12, z-.2), (x-s*.27, Y-.12, z-.14)], [.05, .055, .045, .03, .015], 'sculpte', 10); boule(x+s*.03, Y-.07, z-.30, .10, 'sculpte', (1.25, 1, .8)); boule(x+s*.16, Y-.05, z-.32, .07, 'sculpte', (1.2, 1, .8)); lisr([(x-s*.10, Y-.10, z+.14), (x-s*.02, Y-.13, z+.20), (x+s*.10, Y-.10, z+.17)], [.02, .03, .008], 'sculpte')
# ================================================================== l'ombre douce du ciel
D0 = dict(zip('VNUMT', _maillage('porche')))
if 'compte' in sys.argv: print(len(D0['V']), 'sommets', len(D0['T']), 'triangles'); sys.exit()
if LEGER: A = pickle.load(open('/tmp/porche.pkl', 'rb')); copier(D0, A['porche']); nom = 'porche-l'; RES = {'porche': D0}
else:
    scene(); fond((1, 1, 1), 1.); o, D = poser('porche'); me = bpy.data.meshes.new('sol'); me.from_pydata([(-30, -30, 0), (30, -30, 0), (30, .0, 0), (-30, .0, 0), (-30, .0, 30), (30, .0, 30)], [], [(0, 1, 2, 3), (3, 2, 5, 4)]); sol = bpy.data.objects.new('sol', me); bpy.context.scene.collection.objects.link(sol); me.materials.append(bpy.data.materials['cuit'])
    c = cuire(o, SPP); D['J'] = remplir(D, c); D['J'] = np.repeat(np.clip(lisse(D, D['J'], r=.03).mean(1, keepdims=True), 0, 1.2), 3, 1); D['L'] = D['J']*0; RES = {'porche': D}; pickle.dump(RES, open('/tmp/porche.pkl', 'wb')); nom = 'porche'; print('lumière', np.percentile(D['J'], [2, 25, 50, 75, 98]).round(3))
os.makedirs(OUT, exist_ok=True); ecrire(f'{OUT}/{nom}.bin', RES, {}); print(nom, os.path.getsize(f'{OUT}/{nom}.bin')//1024, 'Ko', len(RES['porche']['V']), 'sommets', len(RES['porche']['T']), 'triangles', round(time.time()-t0), 's')

# Le bar du sous-sol : le vestibule au carrelage, l'escalier vu d'en bas, la grande pièce (parquet à chevrons, comptoir, tables et fauteuils, baby-foot, borne d'arcade, télé et console)
#   python cave.py <dossier> [échantillons] [leger|compte]     Repère : celui de construireSousSol (x du jeu, y = -z du jeu, le sol à 0)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/fetes.py').read().split("\ndef fetes():")[0])
H = 3.1; VX, VY, GX, G0, G1 = 2.6, 2.4, 3.8, 2.7, 9.4; HP = 2.3
for n, c in (('pk1', '#5b3219'), ('pk2', '#6a3c1f'), ('pk3', '#4c2813'), ('pk4', '#754625'), ('pk5', '#623519'), ('pie', '#cfc3aa'), ('bld', '#c99452'), ('bl2', '#b57f42'), ('bvt', '#2c7a3c'), ('bv2', '#338746'), ('bro2', '#74201b'), ('br3', '#8b2a22'), ('sng', '#b9b8bd'), ('snf', '#716f78'), ('snv', '#5d4f93'), ('ard', '#23282a'), ('pea2', '#e3b48c'), ('bie', '#d9942a'), ('mou', '#fbf4e0'), ('vab', '#1d5a3a'), ('vbi', '#f1efe2'), ('fon2', '#8f938f')): mat(n, c)
def rect(x0, x1, y0, y1, z, m, p=.55): nappe([[(x, y, z) for x in np.linspace(x0, x1, max(2, int((x1-x0)/p)+1))] for y in np.linspace(y0, y1, max(2, int((y1-y0)/p)+1))], m, vers=(0, 0, 1), L=9)
def embr(d, c0, c1, c, s, u0, u1, z1, l=.11): ebras(d, c0, c1, u0, u1, 0, z1, 'plb'); encadr(d, c, s, u0, u1, 0, z1, l, .022, 'plb')
def applique(z=2.3):   # la platine de laiton, les volutes, la coupe d'opaline (face à -y)
    lathe_t((0, 0, z), (0, -1, 0), [(.175, 0), (.180, .010), (.170, .022), (.160, .026)], 'lai'); A = np.linspace(0, PI2, F3(7, 5, 4)); T = np.linspace(0, 2*pi, F3(23, 15, 9)); nappe([[(.158*math.cos(q)*math.cos(t), -.026-.14*math.sin(q), z+.158*math.cos(q)*math.sin(t)) for t in T] for q in A], 'lampe', vers=(0, -1, 0), L=9); boule(0, -.168, z, .013, 'lai', nu=8, nv=5)
    [lisr([(w*.07, -.012, z-.17), (w*.14, -.04, z-.22), (w*.09, -.05, z-.27), (w*.035, -.03, z-.22)], .008, 'lai', 6, 4) for w in S2]; lathe_t((0, 0, z-.235), (0, -1, 0), [(.026, 0), (.026, .016), (.010, .040), (0, .045)], 'lai')
def plafonnier(n, x, y):
    lathe(x, y, H-.05, [(.16, 0), (.22, .004), (.25, .018), (.32, .014), (.37, .028), (.42, .05)], 'plb', F3(32, 18, 10), L=9); LOIN or [boule(x+.285*math.cos(a), y+.285*math.sin(a), H-.036, .022, 'plb', (1, 1, .6), 6, 3) for a in np.arange(14)*pi/7]
    lathe(x, y, H-.10, [(.175, 0), (.19, .010), (.185, .035), (.15, .05)], 'lai', F3(26, 16, 9), L=9); lathe(x, y, H-.195, [(0, 0), (.06, .005), (.12, .028), (.16, .065), (.172, .10)], 'lampe', F3(26, 16, 9), L=9); lathe(x, y, H-.212, [(0, 0), (.010, .005), (.015, .016), (0, .022)], 'lai', 9, L=9); LAMPES[n] += [(x, y, H-.5)]
# ---------- le vestibule ----------
def vestibule():
    n = 'b_ssV'; G.objet(N(n)); LAMPES[n] = []
    rect(-VX, VX, -VY, VY, 0, 'gre'); rect(-.65, .65, VY, G0, 0, 'gre'); rect(-.7, .7, -VY-.16, -VY, 0, 'gre'); bx(VX-.01, VX+.14, -.8, .8, -.05, .004, 'pie', .006, .5)
    a, b = VX-.35, VY-.35
    for e, m in ((0, 'grr'), (.2, 'grb')): p, q = a-e, b-e; [rect(*r, .0025, m) for r in ((-p, p, -q, -q+.1), (-p, p, q-.1, q), (-p, -p+.1, -q+.1, q-.1), (p-.1, p, -q+.1, q-.1))]
    for i in range(-6, 7):   # la petite étoile, carreau par carreau
        for j in range(-6, 7):
            x, y, r = abs(i), abs(j), math.hypot(i, j); m = 'grr' if 5.5 <= r < 6.45 else 'grb' if min(x, y) == 0 and r <= 4 or max(x, y) <= 1 else 'cr3' if x == y and x <= 3 else None
            if m: rect(i*.1-.05, i*.1+.05, j*.1-.05, j*.1+.05, .003, m)
    mur_v('y', -VX, 1, -VY, VY); mur_v('y', VX, -1, -VY, VY, [(-.8, .8, 0, HP)]); mur_v('x', VY, -1, -VX, VX, [(-.65, .65, 0, HP)]); mur_v('x', -VY, 1, -VX, VX, [(-.7, .7, 0, HP)])
    embr('y', VX, VX+.12, VX, -1, -.8, .8, HP, .13); embr('x', VY, G0, VY, -1, -.65, .65, HP); embr('x', -VY-.16, -VY, -VY, 1, -.7, .7, HP)
    [face_m('x', -VY-.155, -1, *sorted((s*.70, s*.97)), 0, 3.18, 'cre') for s in S2]; face_m('x', -VY-.155, -1, -.7, .7, HP, 3.18, 'cre')   # (le revers, côté couloir)
    nappe([[(x, y, H) for x in np.linspace(-VX, VX, 9)] for y in np.linspace(-VY, VY, 9)], 'plb', vers=(0, 0, -1), L=9); corniche_p(-VX, VX, -VY, VY, H, .5); plafonnier(n, 0, 0); LAMPES[n] += [(0, 0, 1.9)]
    with G.at(-VX, 0, 0, rz=PI2):
        panneaux(-2.3, 2.3, 1.42, 2.72, 3)
        # le portemanteau de chêne et ses patères de laiton, une casquette oubliée ; le radiateur de fonte
        lz(-2.12, -.95, -.024, 0, 1.66, 1.80, 'la2', .010); lz(-2.15, -.92, -.05, 0, 1.80, 1.825, 'laf', .008)
        for k in range(5): u = -2.0+k*.232; lathe_t((u, -.024, 1.73), (0, -1, 0), [(.022, 0), (.022, .006), (.010, .012)], 'lai'); lisr([(u, -.03, 1.73), (u, -.085, 1.72), (u, -.105, 1.755), (u, -.10, 1.79)], .007, 'lai', 6, 4); boule(u, -.10, 1.80, .013, 'lai', nu=7, nv=5); lisr([(u, -.03, 1.715), (u, -.06, 1.68), (u, -.075, 1.70)], .006, 'lai', 6, 3)
        with G.at(-1.35, -.13, 1.70, rx=.35) if False else G.at(-1.536, -.13, 1.71): lathe(0, 0, 0, [(.098, 0), (.100, .035), (.118, .065), (.112, .085), (.05, .092), (0, .092)], 'lib', F3(20, 12, 8), L=9); nappe([[(r*math.sin(t), -r*math.cos(t), z) for t in np.linspace(-1.1, 1.1, 9)] for r, z in ((.098, .005), (.150, -.018), (.150, -.022), (.098, 0))], 'nr', L=9); tube([(.1*math.sin(t), -.1*math.cos(t), .018) for t in np.linspace(-1.2, 1.2, 9)], .004, 'orf', 5, L=9)
        for k in range(11):
            u = .72+k*.085
            for y in (-.075, -.165): lathe(u, y, .10, [(.0, 0), (.028, .012), (.030, .05), (.019, .09), (.019, .60), (.030, .65), (.028, .70), (0, .715)], 'fon2', F3(9, 6, 5), L=9)
            lz(u-.020, u+.020, -.165, -.075, .135, .185, 'fon2', .010); lz(u-.020, u+.020, -.165, -.075, .735, .785, 'fon2', .010)
        [lathe(u, y, 0, [(.026, 0), (.026, .02), (.012, .05), (.016, .12)], 'fon2', 8, L=9) for u in (.72, 1.57) for y in (-.075, -.165)]; tube([(.66, -.12, .16), (.58, -.12, .16), (.58, -.12, 0)], .013, 'fon2', 8, L=9); lathe(.58, -.12, .16, [(.022, -.02), (.022, .03), (.030, .035), (.030, .075), (0, .08)], 'lai', F3(12, 8, 6), L=9)
        # le tableau de liège et ses papiers
        lz(1.02, 2.06, -.012, 0, 1.52, 2.24, 'car1', .002); profil([(1.02, 1.52), (2.06, 1.52), (2.06, 2.24), (1.02, 2.24)], [(.01, 0), (.01, .026), (-.02, .032), (-.035, .012)], 'la2', L=9)
        for x, z, w, h, m, t in ((.88, 1.98, .24, .33, 'pa2', 'AVIS'), (1.20, 1.93, .22, .30, 'blc', 'BAL'), (1.50, 2.02, .26, .20, 'jau', 'TOURNOI'), (1.50, 1.73, .24, .30, 'pap', '1990'), (.90, 1.66, .22, .16, 'rep', 'BAR'), (1.20, 1.66, .20, .15, 'pa2', 'FOOT')):
            x += .34; lz(x-w/2, x+w/2, -.0145, -.012, z-h/2, z+h/2, m, .0005); lettres(t, x, -.0145, z+h/2-.062, .034, .001, 'rou' if m != 'rep' else 'nr', 'LiberationSans-Bold.ttf'); boule(x, -.018, z+h/2-.012, .007, ('rou', 'ble', 'jau')[int(x*50) % 3], nu=6, nv=4)
            LOIN or [lz(x-w/2+.025, x+w/2-.025-.03*(q % 3), -.0152, -.0144, z+h/2-.095-q*.026, z+h/2-.089-q*.026, 'gri', .0002) for q in range(int((h-.10)/.026))]
    with G.at(0, VY, 0): [panneaux(*sorted((s*.92, s*2.42)), 1.42, 2.72, 1) for s in S2]; plaque_f('BAR', 0, 2.55, .34)
    with G.at(0, -VY, 0, rz=pi): [panneaux(*sorted((s*.97, s*2.42)), 1.42, 2.72, 1) for s in S2]; plaque_f('SALLE DES FÊTES', 0, 2.55, .74); 
    with G.at(VX, 0, 0, rz=-PI2): [panneaux(*sorted((s*1.07, s*2.3)), 1.42, 2.72, 1) for s in S2]; plaque_f('SORTIE', 0, 2.58, .40)
    lathe(2.25, 2.05, 0, [(.11, 0), (.12, .02), (.115, .03), (.13, .50), (.137, .52), (.127, .52), (.11, .04), (0, .04)], 'lai', F3(22, 14, 9), L=9)   # le porte-parapluies
    for a, m in ((.4, 'nr'), (2.4, 'cog')): P = np.array((2.25+.05*math.cos(a), 2.05+.05*math.sin(a), .05)); Q = np.array((2.25+.10*math.cos(a), 2.05+.10*math.sin(a), .78)); d = Q-P; lathe_t(P, d, [(.006, 0), (.012, .08), (.030, .45), (.026, .58), (.010, .62)], m); lisr([Q-d*.05, Q+(0, 0, .06), Q+(.02, 0, .12), Q+(.06, 0, .11), Q+(.065, 0, .06)], .011, 'la2', 7, 4)
    extincteur(-1.75, -VY+.03, pi)
def montee():   # le couloir et l'escalier de la salle des fêtes, vus d'en bas
    n = 'b_ssE'; G.objet(N(n)); LAMPES['b_inF'] = []
    with G.at(0, -20.45, 1.53, rz=pi):
        escalier()
        for s in S2: face_m('y', s*1.0, -s, -15.02, -12.4, 0, 3.4, 'cre'); lames('y', s*1.0, -s, -14.98, -12.5, 1.15)
    LAMPES[n] = [(-x, -20.45-y, z+1.53) for x, y, z in LAMPES.pop('b_inF')]+[(0, -7.2, 4.2)]
# ---------- la grande pièce ----------
def parquet():
    rect(-GX, GX, G0, G1, -.004, 'laf'); W_, b, bo = .475, .118, .19; x0, x1, y0, y1 = -GX+bo, GX-bo, G0+bo, G1-bo; nc = round((x1-x0)/W_); W_ = (x1-x0)/nc; J = .0016; cy = lambda y: min(y1, max(y0, y))
    for c in range(nc):
        for k in range(int((y1-y0)/b)+6):
            y = y0-W_+k*b; a, d = (y, y+W_) if c % 2 else (y+W_, y); P = [(x0+c*W_+J, cy(a+J), 0), (x0+(c+1)*W_-J, cy(d+J), 0), (x0+(c+1)*W_-J, cy(d+b-J), 0), (x0+c*W_+J, cy(a+b-J), 0)]
            if max(P[3][1]-P[0][1], P[2][1]-P[1][1]) > .004: G.add(P, [np.array([[0, 1, 2, 3]])], 'pk'+str(1+int(R_.integers(5))), L=9)
    for e, m in ((.19, 'pk3'), (.125, 'pk4'), (.10, 'laf')):   # l'encadrement
        p, q0, q1 = GX-.19+e, G0+.19-e, G1-.19+e; w = {'pk3': .064, 'pk4': .024, 'laf': .098}[m]; [rect(*r, 0, m, .7) for r in ((-p, p, q0, q0+w), (-p, p, q1-w, q1), (-p, -p+w, q0+w, q1-w), (p-w, p, q0+w, q1-w))]
def vantail_c(s, w):   # le battant de chêne rabattu contre le mur (face à -y)
    lz(*sorted((0, s*w)), -.045, -.004, .01, HP-.03, 'la2', .006, .7); [(lz(*sorted((s*.10, s*(w-.10))), -.056, -.045, z0, z1, 'la3', .010), lz(*sorted((s*.16, s*(w-.16))), -.064, -.052, z0+.06, z1-.06, 'la2', .012)) for z0, z1 in ((.16, .88), (1.02, 2.14))]
    lz(*sorted((s*(w-.065), s*(w-.025))), -.052, -.045, .92, 1.20, 'lai', .003); lisr([(s*(w-.045), -.05, 1.10), (s*(w-.045), -.095, 1.10), (s*(w-.09), -.10, 1.10), (s*(w-.15), -.095, 1.095)], .008, 'lai', 6, 4); [lathe_t((s*.004, -.024, z), (0, 0, 1), [(.010, 0), (.010, .10)], 'lai') for z in (.25, 1.15, 2.0)]
WY0, WY1, WZ0, WZ1 = 4.575, 5.625, 1.40, 2.55
def fenetre():
    with G.at(GX, (WY0+WY1)/2, 0, rz=-PI2):
        w = (WY1-WY0)/2; [lz(*sorted((s*w, s*(w+.012))), -.004, .32, WZ0, WZ1, 'cre', .002, .5) for s in S2]; lz(-w, w, -.004, .32, WZ1, WZ1+.012, 'cre', .002, .5); lz(-w-.10, w+.10, -.05, .32, WZ0-.035, WZ0, 'la2', .010, .5); lz(-w-.07, w+.07, -.035, 0, WZ0-.10, WZ0-.035, 'la1', .012)
        profil([(w, WZ0), (w, WZ1), (-w, WZ1), (-w, WZ0)], [(-.11, 0), (-.105, .020), (-.09, .034), (-.05, .026), (-.02, .030), (0, .018), (0, 0)], 'plb', ferme=False, L=.8)
        q = lambda a, b, z0, z1, m='la1', e=.022: lz(a, b, .15-e, .15+e, z0, z1, m, .005); [q(*sorted((s*w, s*(w-.05))), WZ0, WZ1) for s in S2]; q(-w, w, WZ0, WZ0+.06); q(-w, w, WZ1-.05, WZ1); q(-.035, .035, WZ0, WZ1, 'la1', .030); [q(*sorted((s*.035, s*(w-.05))), z-.010, z+.010, 'la2', .014) for s in S2 for z in (WZ0+.40, WZ0+.75)]; tube([(0, .11, WZ0+.05), (0, .11, WZ1-.05)], .007, 'lai', 7, L=9); boule(0, .085, WZ0+.52, .022, 'lai', (1.3, .8, .8), 8, 6)
        tube([(-w-.20, -.105, WZ1+.13), (w+.20, -.105, WZ1+.13)], .012, 'lai', 8, L=9); [(boule(s*(w+.215), -.105, WZ1+.13, .024, 'lai', nu=9, nv=6), tube([(s*(w+.12), 0, WZ1+.13), (s*(w+.12), -.105, WZ1+.13)], .008, 'lai', 6, L=9)) for s in S2]
        for s in S2:   # les rideaux de velours, retenus par une embrasse
            nx = F3(23, 13, 7); Z = np.linspace(WZ1+.12, WZ0-.28, F3(11, 7, 5)); pin = lambda z: 1-.52*math.exp(-((z-WZ0-.22)/.30)**2)
            nappe([[(s*(w+.17-(u*.34)*pin(z)), -.105-.018*math.sin(u*31)*pin(z), z) for u in np.linspace(0, 1, nx)] for z in Z], 'vel', vers=(0, -1, 0), L=9, double=True); lisr([(s*(w+.18), -.02, WZ0+.24), (s*(w+.17), -.14, WZ0+.21), (s*(w+.04), -.14, WZ0+.21), (s*(w-.02), -.06, WZ0+.24)], .010, 'orn', 6, 4)
def murs_c():
    mur_v('y', -GX, 1, G0, G1); mur_v('x', G1, -1, -GX, GX); mur_v('x', G0, 1, -GX, GX, [(-.65, .65, 0, HP)])
    face_m('y', GX, -1, G0, WY0, LA-.05, H, 'cre'); face_m('y', GX, -1, WY1, G1, LA-.05, H, 'cre'); face_m('y', GX, -1, WY0, WY1, LA-.05, WZ0, 'cre'); face_m('y', GX, -1, WY0, WY1, WZ1, H, 'cre'); lames('y', GX, -1, G0, G1)
    encadr('x', G0, 1, -.65, .65, 0, HP, .11, .022, 'plb')
    with G.at(0, G0, 0, rz=pi): [vantail_c_at(s) for s in S2]; plaque_f('VESTIAIRE', 0, 2.55, .52) if 0 else None
    nappe([[(x, y, H) for x in np.linspace(-GX, GX, 13)] for y in np.linspace(G0, G1, 12)], 'plb', vers=(0, 0, -1), L=9); corniche_p(-GX, GX, G0, G1, H, .55)
    for y in (6.35,):
        nappe([[(x, y+e, z) for x in np.linspace(-GX, GX, 13)] for e, z in ((-.17, H), (-.155, H-.035), (-.13, H-.05), (-.13, H-.21), (-.105, H-.25), (.105, H-.25), (.13, H-.21), (.13, H-.05), (.155, H-.035), (.17, H))], 'plb', vers=(0, 0, -1), L=9)
        for s in S2: x = s*GX; P = [(0, 0), (.30, 0), (.29, -.04), (.20, -.07), (.14, -.15), (.07, -.20), (.06, -.26), (0, -.29)]; [G.add([(x-s*e, y+w*.085, H-.25+z) for e, z in P], [np.array([list(range(len(P)))]) if w*s < 0 else np.array([list(range(len(P)))[::-1]])], 'plb', L=9) for w in S2]; nappe([[(x-s*e, y+w, H-.25+z) for w in (-.085, .085)] for e, z in P[1:]], 'plb', vers=(-s, 0, -1), L=9)
    [plafonnier('b_ssC', 0, y) for y in (4.45, 7.9)]
    for x, rz, Y in ((-GX, PI2, (5.05, 8.75)), (GX, -PI2, (4.05, 6.85, 9.0))):
        for y in Y:
            with G.at(x, y, 0, rz=rz): applique(2.42)
            LAMPES['b_ssC'] += [(x-np.sign(x)*.45, y, 2.42)]
def vantail_c_at(s):
    with G.at(s*.66, 0, 0): vantail_c(s, .64)
def bouteilles_r(a, b, y, z, pas=.10):
    n = int((b-a)/pas)
    for q in range(n): R_.random() < .07 or bouteille(a+.05+q*(b-a-.10)/max(1, n-1), y+.02*(q % 2), z, int(R_.integers(60)))
def comptoir():
    w = 1.075
    with G.at(-2.725, 4.15, 0, rz=pi):   # (à gauche du repère : le bout ouvert, vers la porte)
        lz(-w, w, -.27, .30, .10, 1.04, 'aca', .006, .5); lz(-w, w, -.23, .30, 0, .12, 'ac3', .006, .8); lz(-w-.02, w, -.32, .32, .95, 1.035, 'ac2', .016, .8); nd = 4; dw = 2*w/nd
        for k in range(nd): u = -w+(k+.5)*dw; lz(u-dw/2+.07, u+dw/2-.07, -.285, -.26, .20, .89, 'ac2', .008); lz(u-dw/2+.11, u+dw/2-.11, -.296, -.28, .25, .84, 'ac3', .010); lz(u-dw/2+.15, u+dw/2-.15, -.304, -.29, .29, .80, 'aca', .012); lathe_t((u, -.300, .545), (0, -1, 0), [(.070, 0), (.070, .010), (.058, .016), (.050, .008), (.026, .010), (.015, .018), (0, .020)], 'ac2'); LOIN or [lisr([(u+q*.07, -.304, .545), (u+q*.105, -.310, .545+t*.06), (u+q*.10, -.310, .545+t*.16), (u+q*.05, -.310, .545+t*.18), (u+q*.04, -.310, .545+t*.12)], [.011, .010, .009, .007, .005], 'ac2', 4, F3(3, 2, 1)) for q in S2 for t in S2]
        for k in range(nd+1): u = min(w-.05, max(-w+.05, -w+k*dw)); lz(u-.045, u+.045, -.31, -.26, .12, .95, 'aca', .008); lathe(u, -.322, .20, [(.036, 0), (.038, .03), (.025, .05), (.030, .20), (.032, .36), (.023, .57), (.036, .60), (.038, .65)], 'ac2', F3(14, 9, 6), L=9); lz(u-.05, u+.05, -.365, -.26, .12, .20, 'aca', .008); lz(u-.05, u+.05, -.365, -.26, .85, .95, 'aca', .010)
        T = ((.35, 1.035), (.35, 1.095), (.34, 1.11), (-.37, 1.11), (-.41, 1.104), (-.425, 1.08), (-.41, 1.055), (-.37, 1.04), (-.29, 1.035)); nappe([[(x, y, z) for x in np.linspace(-w-.07, w, 9)] for y, z in T], 'ac3', L=9); G.add([(-w-.07, y, z) for y, z in T], [np.array([list(range(len(T)))[::-1]])], 'ac3', L=9, dehors=False); lz(-w-.02, w, -.32, -.27, 1.1105, 1.114, 'cui2', .001, .8)
        tube([(x, -.50, .20) for x in np.linspace(-w, w-.01, 5)], .024, 'lai', F3(12, 8, 5), L=9); lathe_t((-w, -.50, .20), (-1, 0, 0), [(.034, 0), (.038, .02), (.024, .045), (0, .05)], 'lai'); [(tube([(u, -.50, .20), (u, -.34, .23), (u, -.30, .24)], .012, 'lai', 7, L=9), lathe_t((u, -.30, .24), (0, -1, 0), [(.032, 0), (.026, .012), (.014, .016)], 'lai')) for u in (-w+.27, w-.27)]
        z = 1.11; lz(-.34, .34, .0, .20, z, z+.020, 'alu', .006); LOIN or [lz(-.31, .31, .02+q*.03, .032+q*.03, z+.018, z+.024, 'gri', .002) for q in range(5)]; lathe(0, .17, z, [(.060, 0), (.060, .02), (.036, .05), (.032, .26)], 'lai', F3(16, 10, 6), L=9); lathe_ax((0, .17, z+.30), (1, 0, 0), .052, .40, 'lai'); [lathe_t((q*.20, .17, z+.30), (q, 0, 0), [(.060, 0), (.060, .02), (.028, .04), (0, .045)], 'lai') for q in S2]
        for q, m in ((-1, 'cog'), (1, 'vrd')): tube([(q*.12, .12, z+.30), (q*.12, .06, z+.295), (q*.12, .045, z+.235)], .011, 'chr', 7, L=9); lathe(q*.12, .10, z+.345, [(.010, 0), (.015, .04), (.022, .11), (.018, .14), (0, .145)], m, F3(12, 8, 6), L=9)
        demi(-.12, .10, z+.022); demi(.52, -.10, z); demi(.70, -.04, z, .5); [verre_r(-.86+(q % 5)*.080, .13+(q//5)*.080, z) for q in range(10)]; lathe(.92, -.10, z, [(.055, 0), (.07, .025), (.055, .022), (.045, .008), (0, .008)], 'jau', F3(18, 11, 7), L=9); [lathe(-.55, -.14, z+q*.004, [(.052, 0), (.052, .004), (0, .004)], ('car1', 'blc')[q % 2], F3(16, 10, 6), L=9) for q in range(5)]; soucoupe(-.78, -.12, z, 1)
        lathe(.86, .13, z, [(.04, 0), (.05, .01), (.045, .12), (.05, .13), (.045, .13), (.04, .02), (0, .02)], 'chr', F3(16, 10, 7), L=9); [tube([(.86+.015*math.cos(a), .13+.015*math.sin(a), z+.02), (.86+.055*math.cos(a), .13+.055*math.sin(a), z+.23)], .0035, ('rou', 'blc', 'ble', 'jau')[i % 4], 5, L=9) for i, a in enumerate(np.arange(8)*.78)]
    tabouret(-2.95, 4.87); tabouret(-2.15, 4.87)
    for x in (-3.15, -2.3):   # les suspensions de laiton et d'opaline, au-dessus du comptoir
        lathe(x, 4.05, H-.04, [(.05, 0), (.055, .02), (.02, .04)], 'lai', F3(14, 9, 6), L=9); tube([(x, 4.05, H-.04), (x, 4.05, 2.36)], .006, 'lai', 6, L=9); lathe(x, 4.05, 2.26, [(.05, 0), (.045, .05), (.018, .08), (.012, .11)], 'lai', F3(14, 9, 6), L=9); lathe(x, 4.05, 2.12, [(.150, 0), (.146, .03), (.115, .085), (.055, .135), (.045, .145)], 'lampe', F3(24, 15, 9), L=9); lathe(x, 4.05, 2.115, [(.153, 0), (.156, .008), (.150, .016)], 'lai', F3(24, 15, 9), L=9); LAMPES['b_ssC'] += [(x, 4.05, 1.95)]
def demi(x, y, z, k=.86):   # un demi de bière, sa mousse
    lathe(x, y, z, [(.026, 0), (.028, .012), (.030, .11*k), (.0305, .115*k)], 'bie', F3(12, 8, 6), L=9); lathe(x, y, z+.115*k, [(.0305, 0), (.033, .012), (.026, .024), (0, .027)], 'mou', F3(12, 8, 6), L=9); lathe(x, y, z+.115*k, [(.033, 0), (.035, .035+.1*(1-k))], 'vdo', F3(12, 8, 6), L=9)
def etageres():
    w = 1.15
    with G.at(-2.55, G0, 0, rz=pi):
        lz(-w, w, -.40, 0, 0, .98, 'aca', .006, .5); lz(-w-.02, w+.02, -.43, 0, .98, 1.02, 'ac3', .012, .7); lz(-w, w, -.405, -.38, 0, .10, 'ac3', .006, .8); nd = 5; dw = 2*w/nd
        for q in range(nd): u = -w+(q+.5)*dw; cadre_b(u-dw/2+.03, u+dw/2-.03, .13, .70, -.40, -1, 'ac2', 'ac3'); lz(u-dw/2+.03, u+dw/2-.03, -.414, -.40, .74, .94, 'ac2', .008); lz(u-dw/2+.07, u+dw/2-.07, -.420, -.41, .775, .905, 'aca', .008); boule(u, -.432, .84, .014, 'lai', nu=8, nv=6); boule(u+(dw/2-.07)*(1 if q % 2 == 0 else -1), -.435, .45, .013, 'lai', nu=8, nv=6)
        nappe([[(x, -.012, zz) for x in np.linspace(-w+.08, w-.08, 7)] for zz in np.linspace(1.02, 2.52, 5)], 'miroir', vers=(0, -1, 0), L=9)
        for u in (-w+.055, 0, w-.055): lz(u-.055, u+.055, -.09, 0, 1.02, 2.50, 'aca', .008, .8); LOIN or [lz(u-.030+q*.024, u-.018+q*.024, -.098, -.085, 1.12, 2.40, 'ac2', .004) for q in range(3)]; lz(u-.07, u+.07, -.115, 0, 2.42, 2.50, 'ac2', .012)
        C = ((0, 2.50), (-.12, 2.50), (-.12, 2.58), (-.15, 2.60), (-.17, 2.65), (-.22, 2.68), (-.23, 2.71), (0, 2.71)); nappe([[(x, y_, zz) for x in np.linspace(-w-.03, w+.03, 5)] for y_, zz in C], 'aca', L=9); [G.add([(s*(w+.03), y_, zz) for y_, zz in C], [np.array([list(range(8))[::int(s)]])], 'aca', L=9) for s in S2]; lettres('BIÈRES · VINS · LIMONADES', 0, -.123, 2.516, .046, .003, 'orf', 'LiberationSerif-Bold.ttf', 1.35)
        for i, zz in enumerate((1.45, 1.80, 2.13)):
            for s in S2:
                u0, u1 = sorted((s*.07, s*(w-.11))); lz(u0, u1, -.23, -.02, zz, zz+.020, 'ac2', .006, .8); tube([(u0, -.225, zz+.05), (u1, -.225, zz+.05)], .0045, 'lai', 6, L=9); [tube([(q, -.225, zz+.02), (q, -.225, zz+.05)], .0045, 'lai', 5, L=9) for q in (u0+.03, u1-.03)]
                if i == 0 and s > 0: [verre_s(u0+.06+q*.095, -.13, zz+.020) for q in range(int((u1-u0)/.095))]
                else: bouteilles_r(u0, u1, -.13, zz+.020)
        bouteilles_r(-1.02, -.35, -.17, 1.02, .13); caisse(.55, -.22, 1.02); pile_t(-.05, -.20, 1.02, 4); pile_t(.05, -.26, 1.02, 3); lathe(.95, -.24, 1.02, [(.075, 0), (.095, .02), (.105, .19), (.115, .20), (.10, .20), (.09, .16), (0, .16)], 'chr', F3(20, 12, 8), L=9); [boule(.95+.05*math.cos(a), -.24+.05*math.sin(a), 1.19, .028, 'fa1', nu=6, nv=4) for a in (0, 1.6, 3, 4.6)]
def table_c(x0, x1, y0, y1):
    lz(x0, x1, y0, y1, .735, .775, 'ac3', .012, .4); lz(x0+.05, x1-.05, y0+.05, y1-.05, .655, .737, 'aca', .006, .6); e = .055
    [rect(*r, .7755, 'cui2', .7) for r in ((x0+e, x1-e, y0+e, y0+e+.008), (x0+e, x1-e, y1-e-.008, y1-e), (x0+e, x0+e+.008, y0+e, y1-e), (x1-e-.008, x1-e, y0+e, y1-e))]
    for x in (x0+.075, x1-.075):
        for y in (y0+.075, y1-.075): lz(x-.030, x+.030, y-.030, y+.030, .56, .70, 'aca', .005); lathe(x, y, .03, [(.018, 0), (.024, .03), (.020, .06), (.030, .30), (.032, .44), (.020, .47), (.034, .50), (.026, .53)], 'aca', F3(12, 8, 5), L=9); lathe(x, y, 0, [(.020, 0), (.022, .02), (.018, .035)], 'lai', F3(10, 7, 5), L=9)
def fauteuil(x, y, rz):   # le fauteuil club pivotant, dos à +y : cuir rouge capitonné, clous de laiton, pied de fonte
    with G.at(x, y, 0, rz=rz):
        lathe(0, 0, 0, [(.215, 0), (.22, .012), (.20, .026), (.08, .045), (.034, .07), (.030, .30), (.06, .34)], 'fer', F3(24, 15, 9), L=9); lathe(0, 0, .33, [(.24, 0), (.275, .02), (.285, .06), (.27, .085)], 'bro2', F3(26, 16, 10), L=9); lathe(0, 0, .40, [(.262, 0), (.280, .030), (.272, .070), (.20, .098), (.05, .106), (0, .100)], 'br3', F3(26, 16, 10), L=9); boule(0, 0, .505, .012, 'bro2', nu=7, nv=4)
        nt = F3(25, 15, 9); T = np.linspace(-.12*pi, 1.12*pi, nt); hz = lambda t: .80+.055*math.sin(max(0, min(pi, t))); cap = lambda i, j: .012*(abs(math.sin(i*pi/4)) if not LOIN else .5)
        R = [(.285, .36), (.30, .46), (.31, .58), (.312, .70), None]; ext = [[((r)*math.cos(t), r*math.sin(t), z) for t in T] for r, z in ((.285, .36), (.302, .46), (.310, .60), (.310, .72))]+[[(.306*math.cos(t), .306*math.sin(t), hz(t)) for t in T]]
        inn = [[((.262-cap(i, 0))*math.cos(t), (.262-cap(i, 0))*math.sin(t), hz(t)) for i, t in enumerate(T)]]+[[((.250-cap(i+4*(k % 2), 0))*math.cos(t), (.250-cap(i+4*(k % 2), 0))*math.sin(t), z) for i, t in enumerate(T)] for k, z in enumerate((.72, .62, .52, .44))]
        nappe(ext, 'bro2', L=9); nappe(inn, 'br3', L=9); [G.add([ext[a][i] for a in range(5)]+[inn[a][i] for a in range(5)], [np.array([[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]][:1])[:, ::s]], 'bro2', L=9) for i, s in ((0, 1), (-1, -1))]
        lisr([(.284*math.cos(t), .284*math.sin(t), hz(t)+.004) for t in T[::2 if nt > 9 else 1]], .036, 'bro2', F3(9, 7, 5), F3(3, 2, 1)); [boule(.284*math.cos(T[i]), .284*math.sin(T[i]), hz(T[i])+.004, .037, 'bro2', nu=8, nv=6) for i in (0, -1)]
        LOIN or [boule(.3125*math.cos(t), .3125*math.sin(t), .385, .0065, 'lai', nu=5, nv=3) for t in np.linspace(0, pi, 19)]; LOIN or [boule(.243*math.cos(t), .243*math.sin(t), z, .007, 'bro2', nu=5, nv=3) for z, o in ((.68, 0), (.57, .5)) for t in (np.arange(6)+.5+o)*pi/7]
def meubles():
    for y in (5.7, 7.6): table_c(3.05, 3.8, y-.6, y+.6); [fauteuil(2.62, y+d, PI2+.12*q) for d, q in ((-.33, 1), (.33, -1))]
    for x in (-1.1, 1.1): table_c(x-.6, x+.6, 8.65, 9.4); [fauteuil(x+d, 8.24, pi+.10*q) for d, q in ((-.33, 1), (.33, -1))]
    z = .776   # sur les tables : le damier et ses pions, les demis, le cendrier, les cartes, le journal
    X, Y, c = -1.28, 8.86, .034; lz(X-.015, X+.355, Y-.015, Y+.355, z-.001, z+.010, 'aca', .004); [rect(X+i*c, X+(i+1)*c, Y+j*c, Y+(j+1)*c, z+.0106, ('ivo', 'la2')[(i+j) % 2]) for i in range(10) for j in range(10)] if not LOIN else rect(X, X+.34, Y, Y+.34, z+.011, 'la1')
    LOIN or [lathe(X+(i+.5)*c, Y+(j+.5)*c, z+.0106, [(.013, 0), (.014, .003), (.013, .006), (0, .0055)], 'blc' if j < 3 else 'nr', 9, L=9) for j in (0, 1, 2, 5, 7, 8, 9) for i in range(10) if (i+j) % 2 and (i*7+j*3) % 11 != 0]
    demi(-1.45, 8.80, z); demi(-.70, 8.85, z, .45); lathe(-.72, 9.12, z, [(.055, 0), (.07, .025), (.055, .022), (.045, .008), (0, .008)], 'jau', F3(18, 11, 7), L=9); 
    for i, (x, y, a, m) in enumerate(((.86, 8.86, .2, 'rou'), (.90, 8.88, .45, 'nr'), (.945, 8.88, .7, 'rou'), (.98, 8.86, .95, 'nr'), (1.15, 9.02, -.4, 'nr'), (1.21, 9.05, .6, 'rou'), (1.32, 8.84, 2.8, 'rou'), (1.36, 8.85, 3.0, 'nr'))):
        with G.at(x, y, z+.0008*i, rz=a): rect(-.031, .031, -.044, .044, .001, 'blc'); LOIN or [nappe([[(u+s*.006*(1-abs(v)), w+v*.009, .0016) for s in S2] for v in (-1, 0, 1)], m, vers=(0, 0, 1), L=9) for u, w in ((-.013, -.02), (.013, .02), (0, 0), (.013, -.02), (-.013, .02))]
    lz(1.05, 1.114, 9.12, 9.21, z, z+.016, 'ble', .002); demi(.72, 8.95, z); demi(1.55, 9.0, z, .7); lathe(1.45, 9.18, z, [(.055, 0), (.07, .025), (.055, .022), (.045, .008), (0, .008)], 'ble', F3(18, 11, 7), L=9)
    with G.at(3.33, 5.45, z, rz=.25-PI2): lz(-.145, .145, -.20, .20, 0, .008, 'blc', .003); lettres_plat('LE JOURNAL', 0, .135, .0085, .042)
    soucoupe(3.30, 5.98, z, 1); lathe(3.55, 5.86, z, [(.055, 0), (.07, .025), (.055, .022), (.045, .008), (0, .008)], 'jau', F3(18, 11, 7), L=9); demi(3.55, 6.1, z, .6)
def lettres_plat(t, x, y, z, h):
    from_ = len(G.objs) if 0 else 0; lz(x-.125, x+.125, y, y+.035, z-.0004, z+.0004, 'nr', .0001); LOIN or [lz(x-.125+c*.086, x-.047+c*.086, y-.030-q*.014, y-.024-q*.014, z-.0004, z+.0003, 'gri', .0001) for c in range(3) for q in range(20) if not (c == 1 and 3 < q < 11)]; lz(x-.039, x+.039, y-.175, y-.075, z-.0004, z+.0004, 'fon2', .0001)
def babyfoot():
    L_, W_ = .725, .38
    with G.at(2.25, 4.30, 0):   # la caisse de hêtre, les bouts arrondis, les flancs ; le tapis, les buts, les huit barres, les vingt-deux joueurs
        k = F3(9, 6, 4); arc = [(s*(L_-.15)+.15*math.cos(a)*1., W_*0+a) for s in (1,) for a in (0,)]; tour = [(x, -W_) for x in np.linspace(-L_+.10, L_-.10, 5)]+[(L_-.10+.10*math.cos(a), -W_+.10+.10*math.sin(a)) for a in np.linspace(-PI2, 0, k)][1:]+[(L_-.10+.10*math.cos(a), W_-.10+.10*math.sin(a)) for a in np.linspace(0, PI2, k)]+[(x, W_) for x in np.linspace(L_-.10, -L_+.10, 5)][1:]+[(-L_+.10+.10*math.cos(a), W_-.10+.10*math.sin(a)) for a in np.linspace(PI2, pi, k)][1:]+[(-L_+.10+.10*math.cos(a), -W_+.10+.10*math.sin(a)) for a in np.linspace(pi, 1.5*pi, k)]
        ri = lambda e: [(x-np.sign(x)*min(abs(x), e), y-np.sign(y)*min(abs(y), e)) for x, y in tour]
        def ceint(e0, z0, e1, z1, m): nappe([[(x, y, z) for x, y in ri(e)+ri(e)[:1]] for e, z in ((e0, z0), (e1, z1))], m, L=9)
        ceint(.03, .52, 0, .56, 'bl2'); ceint(0, .56, 0, 1.02, 'bld'); ceint(0, 1.02, .012, 1.045, 'vro'); ceint(.012, 1.045, .040, 1.045, 'vro'); ceint(.040, 1.045, .040, .905, 'bl2'); [ceint(-.003, z, -.003, z+.022, 'vro') for z in (.60, .94)]
        G.add([(x, y, .52) for x, y in ri(.03)], [np.array([list(range(len(tour)))[::-1]])], 'bl2', L=9); a, b = L_-.045, W_-.045; rect(-a, a, -b, b, .905, 'bvt', .20)
        [rect(-a+q*2*a/8, -a+(q+1)*2*a/8, -b, b, .9054, 'bv2') for q in range(0, 8, 2)]; l = lambda x0, x1, y0, y1: rect(x0, x1, y0, y1, .906, 'blc'); l(-a+.01, a-.01, -b+.02, -b+.026); l(-a+.01, a-.01, b-.026, b-.02); l(-.003, .003, -b+.02, b-.02); [l(*sorted((s*(a-.01), s*(a-.016))), -b+.02, b-.02) for s in S2]
        for s in S2: l(*sorted((s*(a-.17), s*(a-.176))), -.17, .17); [l(*sorted((s*(a-.01), s*(a-.176))), *sorted((t*.17, t*.164))) for t in S2]; lz(*sorted((s*(a-.004), s*(a+.012))), -.10, .10, .906, .985, 'nr', .002); [lathe(s*(a-.008), t*.10, .905, [(.006, 0), (.006, .085)], 'blc', 6, L=9) for t in S2]; tube([(s*(a-.008), -.10, .99), (s*(a-.008), .10, .99)], .006, 'blc', 6, L=9)
        T = np.linspace(0, 2*pi, F3(29, 17, 11)); nappe([[(r*math.cos(t), r*math.sin(t), .9062) for t in T] for r in (.092, .098)], 'blc', vers=(0, 0, 1), L=9); boule(.08, -.05, .924, .017, 'ivo', nu=10, nv=7)
        for k_, (n, bleu) in enumerate(zip((1, 2, 5, 3, 3, 5, 2, 1), (0, 0, 1, 0, 1, 0, 1, 1))):
            x = -.525+(k_+.5)*1.05/8; s = -1 if bleu else 1; m, m2 = ('ble', 'blc') if bleu else ('rou', 'blc'); t = .10*math.sin(k_*2.3); tube([(x, -s*(W_+.12), 1.0), (x, s*(W_+.36), 1.0)], .008, 'chr', F3(9, 7, 5), L=9); lathe_t((x, s*(W_+.36), 1.0), (0, s, 0), [(.013, 0), (.022, .015), (.024, .06), (.020, .10), (.022, .125), (.012, .135), (0, .136)], 'nr'); lathe_t((x, -s*(W_+.12), 1.0), (0, -s, 0), [(.014, 0), (.014, .02), (0, .026)], 'nr'); [lathe_t((x, q*W_, 1.0), (0, q, 0), [(.020, 0), (.020, .006), (.012, .012)], 'chr') for q in S2]; [lathe_t((x, q*(W_-.075), 1.0), (0, 1, 0), [(.014, 0), (.014, .024)], 'nr') for q in S2]
            for j in range(n):
                y = -(.60)/2+(j+.5)*.60/n; f = s_ = 1 if not bleu else -1   # (les rouges regardent vers +x)
                with G.at(x, y, 1.0, ry=t*.6): bx(-.014, .014, -.020, .020, -.028, .032, m, .007, 9); bx(-.0145, .0145, -.0205, .0205, -.030, -.006, m2, .005, 9); [bx(-.010, .010, w*.011-.0085, w*.011+.0085, -.068, -.026, 'pea2' if not LOIN else m, .004, 9) for w in S2]; bx(-.011+f*.004, .011+f*.006, -.020, .020, -.088, -.064, 'nr', .005, 9); boule(0, 0, .050, .0165, 'pea2', nu=F3(9, 7, 5), nv=F3(7, 5, 4)); LOIN or boule(-f*.003, 0, .055, .0170, 'nr' if (j+k_) % 3 else 'la2', (1, 1, .85), 8, 5); LOIN or [tube([(0, w*.020, .020), (f*.004, w*.027, -.004), (f*.006, w*.020, -.020)], .005, m, 5, L=9) for w in S2]
        for s in S2:   # le compteur à boules, les pieds, la porte aux pièces
            tube([(s*(L_-.055), -.20, 1.10), (s*(L_-.055), .20, 1.10)], .004, 'chr', 5, L=9); [tube([(s*(L_-.055), q*.20, 1.04), (s*(L_-.055), q*.20, 1.10)], .005, 'chr', 5, L=9) for q in S2]; [boule(s*(L_-.055), -.185+q*.024+(.10 if q > 3 else 0), 1.10, .0115, 'rou' if s > 0 else 'ble', nu=7, nv=5) for q in range(10)]
            for t in S2: P, Q = np.array((s*(L_-.17), t*(W_-.10), .54)), np.array((s*(L_-.12), t*(W_-.03), .03)); d = P-Q; nappe([[tuple(Q+d*v+np.array((a_, b_, 0))*(1+.35*v)) for a_, b_ in ((-.032, -.032), (.032, -.032), (.032, .032), (-.032, .032), (-.032, -.032))] for v in (0, 1)], 'bl2', L=9); lathe(*Q[:2], 0, [(.030, 0), (.030, .012), (.012, .018), (.012, .04)], 'chr', F3(12, 8, 6), L=9)
        lz(-.11, .11, -W_-.010, -W_, .66, .86, 'alu', .005); lz(-.028, .028, -W_-.016, -W_-.008, .79, .835, 'nr', .003); lz(-.004, .004, -W_-.019, -W_-.014, .798, .828, 'chr', .001); lettres('1 F', 0, -W_-.010, .735, .026, .002, 'nr', 'LiberationSans-Bold.ttf'); lathe_t((.0, -W_-.010, .70), (0, -1, 0), [(.012, 0), (.012, .008), (0, .010)], 'chr'); lettres('BABY-FOOT', -.42, -W_, .74, .060, .003, 'rou', 'LiberationSerif-Bold.ttf', 1.1); lettres('PARIS', .42, -W_, .74, .060, .003, 'rou', 'LiberationSerif-Bold.ttf', 1.2)
    for x in (1.95, 2.60):   # les abat-jour d'émail vert
        lathe(x, 4.30, H-.04, [(.05, 0), (.055, .02), (.02, .04)], 'lai', F3(14, 9, 6), L=9); tube([(x, 4.30, H-.04), (x, 4.30, 2.38)], .006, 'nr', 6, L=9); lathe(x, 4.30, 2.14, [(.19, 0), (.193, .006), (.150, .07), (.075, .13), (.045, .15), (.040, .23), (.012, .25)], 'vab', F3(26, 16, 10), L=9); lathe(x, 4.30, 2.142, [(.188, 0), (.145, .064), (.05, .12), (0, .125)], 'vbi', F3(26, 16, 10), L=9); boule(x, 4.30, 2.18, .045, 'lampe', nu=F3(12, 9, 6), nv=F3(8, 6, 4)); LAMPES['b_ssC'] += [(x, 4.30, 2.05)]
BPR = [(.76, .05), (.76, .86), (.88, .93), (.88, 1.02), (.60, 1.10), (.50, 1.50), (.66, 1.60), (.66, 1.90), (.56, 1.95)]   # le profil de la borne (profondeur, hauteur) : le même dans matrice.js
def borne():
    w = .35; q = lambda x, u, z: (x, -u, z)
    with G.at(-3.79, 7.6, 0, rz=PI2):
        for s in S2: nappe([[q(s*w, 0, z), q(s*w, u, z)] for u, z in BPR], 'nr', vers=(s, 0, 0), L=9); nappe([[q(s*(w-.022), u, z), q(s*(w-.022), .3, z)] for u, z in BPR], 'nr', vers=(-s, 0, 0), L=9); [nappe([[q(s*(w-.011)+e, u+.004, z) for u, z in BPR] for e in S2[0]*np.array((-.013, .013))], 'vro', L=9, double=True)]
        i = w-.022; nappe([[q(x, u, z) for x in (-i, 0, i)] for u, z in ((.735, .05), (.735, .86), (.845, .925), (.845, 1.005))], 'nr', vers=(0, -1, 0), L=9); nappe([[q(x, u, z) for x in np.linspace(-i, i, 5)] for u, z in ((.850, 1.008), (.60, 1.078))], 'vr2', vers=(0, 0, 1), L=9); tube([q(-i, .848, 1.006), q(i, .848, 1.006)], .010, 'nr', 7, L=9)
        nappe([[q(x, u, z) for x in (-i, 0, i)] for u, z in ((.60, 1.078), (.52, 1.10), (.42, 1.49), (.48, 1.50), (.63, 1.60), (.63, 1.62))], 'nr', vers=(0, -1, .2), L=9); nappe([[q(x, u, z) for x in (-w, w)] for u, z in ((.66, 1.90), (.56, 1.95), (0, 1.95))], 'nr', vers=(0, 0, 1), L=9); nappe([[q(x, .64, z) for x in (-i, i)] for z in (1.61, 1.90)], 'lampe' if 0 else 'nr', vers=(0, -1, 0), L=9); [lz(-i, i, -.665, -.635, z, z+.018, 'vro', .004) for z in (1.60, 1.885)]
        # le cadre de l'écran, les haut-parleurs, la porte aux pièces, les pieds
        pe = lambda x, t, h=0: (x, -(.52-.10*t)-h, 1.10+.39*t+h*.25); [nappe([[pe(a, t, h) for t in np.linspace(.03, .97, 4)] for a, h in ((s*.325, 0), (s*.30, .035), (s*.268, .012))], 'gri', L=9, double=True) for s in S2]; [nappe([[pe(a, t, h) for a in np.linspace(-.27, .27, 4)] for t, h in Q], 'gri', L=9, double=True) for Q in (((.02, 0), (.06, .035), (.085, .012)), ((.98, 0), (.945, .035), (.915, .012)))]
        for s in S2: nappe([[q(s*.17+a, .50+.13*b, 1.513+.087*b) for a in (-.07, .07)] for b in (.15, .85)], 'gri', vers=(0, -1, -1), L=9); LOIN or [lz(s*.17-.055, s*.17+.055, -(.50+.13*b)-.004, -(.50+.13*b)+.004, 1.506+.087*b, 1.512+.087*b, 'fer', .001) for b in np.linspace(.22, .78, 6)]
        lz(-.17, .17, -.752, -.733, .16, .56, 'gri', .008); lz(-.15, .15, -.758, -.75, .18, .54, 'fer', .004); [(lz(s*.07-.040, s*.07+.040, -.768, -.756, .40, .50, 'nr', .005), lz(s*.07-.024, s*.07+.024, -.773, -.766, .43, .475, 'lvl', .004), lz(s*.07-.003, s*.07+.003, -.7745, -.772, .436, .470, 'nr', .0005), lz(s*.07-.026, s*.07+.026, -.766, -.756, .22, .28, 'nr', .003)) for s in S2]; lettres('2 F', -.07, -.768, .405, .014, .001, 'blc', 'LiberationSans-Bold.ttf'); lettres('2 F', .07, -.768, .405, .014, .001, 'blc', 'LiberationSans-Bold.ttf'); lathe_t((0, -.758, .33), (0, -1, 0), [(.012, 0), (.012, .006), (0, .008)], 'chr')
        pc = lambda u: 1.008+(.85-u)*.28
        for s in S2:   # les manettes, les boutons
            x = s*.17; lathe(x-.055, -.73, pc(.73), [(.030, -.004), (.030, .006), (.012, .012), (.006, .016), (.006, .07)], 'chr', F3(14, 9, 6), L=9); boule(x-.055, -.73, pc(.73)+.085, .021, 'rou' if s < 0 else 'ble', nu=F3(12, 9, 6), nv=F3(8, 6, 4)); [lathe(x+a, -u, pc(u), [(.019, -.004), (.019, .007), (.014, .008), (.014, .014), (0, .015)], m, F3(14, 9, 6), L=9) for a, u, m in ((.015, .75, 'jau'), (.060, .72, 'blc'), (.105, .72, 'rou'))]; lathe(x*.35, -.64, pc(.64), [(.013, -.004), (.013, .006), (0, .007)], 'blc', F3(12, 8, 6), L=9)
        [lathe(a*.29, -b, 0, [(.028, 0), (.028, .015), (.010, .022), (.010, .06)], 'chr', F3(10, 7, 5), L=9) for a in S2 for b in (.08, .68)]
def console():
    z = .776
    with G.at(3.42, 7.6, 0, rz=-PI2):   # la télévision (face à -y du repère), l'écran bombé est posé à part
        F_ = [(-.31, z+.012), (.31, z+.012), (.31, z+.512), (-.31, z+.512)]; nappe([[(x*k_, y, z+.262+(zz-z-.262)*k_) for x, zz in F_+F_[:1]] for y, k_ in ((-.225, .985), (-.232, 1), (.02, 1), (.06, .97), (.20, .78), (.30, .62))], 'vin', L=9); G.add([(x*.62, .30, z+.262+(zz-z-.262)*.62) for x, zz in F_], [np.array([[1, 0, 3, 2]])], 'vin', L=9)
        cx, cz, a, b = -.02, z+.30, .25, .185; K = [(cx-a, cz-b), (cx+a, cz-b), (cx+a, cz+b), (cx-a, cz+b)]; R4 = [(-.305, z+.017), (.305, z+.017), (.305, z+.507), (-.305, z+.507)]; nappe([[(x+(p-x)*t, y, zz+(r-zz)*t) for (x, zz), (p, r) in zip(K+K[:1], R4+R4[:1])] for t, y in ((0, -.226), (.18, -.238), (.8, -.236), (1, -.225))], 'vi2', L=9)
        [lathe_t((-.20+k*.035, -.234, z+.055), (0, -1, 0), [(.009, 0), (.009, .008), (0, .010)], 'gri') for k in range(5)]; lz(.17, .175, -.240, -.232, z+.05, z+.056, 'lvl', .001); LOIN or [lz(.03+k*.012, .036+k*.012, -.239, -.232, z+.035, z+.080, 'nr', .001) for k in range(9)]; [lathe(x, y, z-.002, [(.018, 0), (.018, .016)], 'nr', 8, L=9) for x in (-.25, .25) for y in (-.18, .15)]
        lathe(0, .02, z+.512, [(.07, 0), (.07, .012), (.02, .02), (0, .02)], 'nr', F3(16, 10, 6), L=9); [tube([(0, .02, z+.525), (s*.26, .05, z+.86)], .0035, 'chr', 5, L=9) for s in S2]; [boule(s*.26, .05, z+.86, .007, 'chr', nu=6, nv=4) for s in S2]
        # la console : la coque grise, la trappe, les boutons ; la manette et son fil ; les cartouches ; la canette
        with G.at(0, -.34, z): lz(-.12, .12, -.10, .10, 0, .045, 'sng', .010); lz(-.10, .10, -.075, .095, .040, .068, 'sng', .010); lz(-.070, .070, -.010, .070, .066, .073, 'snf', .004); lz(-.055, .055, .015, .035, .070, .076, 'nr', .002); [lz(x-.020, x+.020, -.055, -.030, .066, .078, 'snv', .004) for x in (-.060, .060)]; lz(-.018, .018, -.055, -.030, .066, .074, 'snf', .003); [lz(x-.018, x+.018, -.106, -.096, .012, .034, 'snf', .003) for x in (-.06, .02)]; [lathe_t((-.074+k*.007, -.105, .023), (0, -1, 0), [(.002, 0), (0, .001)], 'nr') for k in range(5)]; lz(.092, .098, -.1015, -.098, .030, .034, 'lvl', .001); lz(-.050, .050, .018, .032, .070, .118, 'snf', .004); lz(-.040, .040, .0145, .018, .080, .112, 'rou', .002)
        with G.at(.30, -.42, z, rz=.4): lz(-.065, .065, -.026, .026, .002, .020, 'sng', .007); [lathe(s*.055, 0, 0, [(.030, 0), (.034, .005), (.034, .015), (.029, .021), (0, .022)], 'sng', F3(18, 12, 8), L=9) for s in S2]; [lathe(.055+a, b, .021, [(.0065, 0), (.0065, .004), (0, .005)], m, 8, L=9) for a, b, m in ((.013, 0, 'rou'), (-.013, 0, 'vrd'), (0, .013, 'ble'), (0, -.013, 'jau'))]; lz(-.069, -.041, -.0045, .0045, .020, .026, 'nr', .001); lz(-.0595, -.0505, -.014, .014, .020, .026, 'nr', .001); [lz(x-.007, x+.007, -.003, .003, .020, .023, 'snf', .001) for x in (-.012, .010)]
        lisr([(.29, -.39, z+.012), (.24, -.34, z+.004), (.27, -.27, z+.004), (.20, -.30, z+.004), (.10, -.455, z+.005), (-.02, -.47, z+.012), (-.05, -.445, z+.022)], .003, 'nr', 5, 5)
        [lz(.45-.06+.006*k, .45+.06+.006*k, -.32, -.24, z+k*.021, z+k*.021+.019, m, .003) for k, m in enumerate(('snf', 'sng', 'snf'))]; [lz(.45-.045+.006*k, .45+.045+.006*k, -.3215, -.3195, z+k*.021+.004, z+k*.021+.016, m, .0005) for k, m in enumerate(('ble', 'jau', 'rou'))]
        lathe(-.26, -.32, z, [(.028, 0), (.033, .006), (.033, .108), (.028, .118), (.026, .115), (0, .114)], 'rou', F3(18, 12, 8), L=9); lathe(-.26, -.32, z+.0, [(.0335, .045), (.0335, .056)], 'blc', F3(18, 12, 8), L=9); lettres('COLA', -.26, -.353, z+.066, .020, .001, 'blc', 'LiberationSans-Bold.ttf'); lz(-.268, -.252, -.33, -.315, z+.115, z+.118, 'chr', .001)
        for u, w, h, zc in ((-.75, .55, .74, 1.72), (0, .80, .46, 1.90), (.75, .55, .74, 1.72)): cadre_n(-u, zc, w, h)
def cadre_n(u, z, w, h, m='nr'): 
    with G.at(0, .38, 0): profil([(u-w/2, z-h/2), (u+w/2, z-h/2), (u+w/2, z+h/2), (u-w/2, z+h/2)], [(.022, 0), (.022, .018), (.004, .024), (-.004, .016), (-.004, 0)], m, L=9)
def decor_murs():
    with G.at(-GX, 0, 0, rz=PI2): profil_c_(6.15, 1.75, 1.32, .96); panneaux(2.95, 4.75, 1.42, 2.72, 1)
    with G.at(GX, 0, 0, rz=-PI2): panneaux(-9.25, -8.75, 1.42, 2.1, 1) if 0 else None
    with G.at(0, G0, 0, rz=pi): cadre_s(-2.3, 1.95, TB[0], TB[1])
    with G.at(0, G1, 0):
        horloge_k(0, 2.36); panneaux(-3.55, -1.95, 1.42, 2.72, 1); panneaux(1.95, 3.55, 1.42, 2.72, 1); [panneaux(*sorted((s*.38, s*1.75)), 1.42, 2.72, 1) for s in S2]
        # l'ardoise des prix, en francs
        lz(-3.15, -2.35, -.018, 0, 1.52, 2.62, 'ard', .003); profil([(-3.15, 1.52), (-2.35, 1.52), (-2.35, 2.62), (-3.15, 2.62)], [(.012, 0), (.012, .034), (-.016, .040), (-.040, .018)], 'la2', L=9); lettres('CONSOMMATIONS', -2.75, -.018, 2.50, .052, .002, 'blc', 'LiberationSerif-Bold.ttf')
        for k, (t, p) in enumerate((('Café', '4 F'), ('Chocolat', '7 F'), ('Limonade', '6 F'), ('Diabolo menthe', '7 F'), ('Jus de fruits', '8 F'), ('Demi pression', '9 F'), ('Panaché', '9 F'), ('Croque-monsieur', '18 F'), ('Sandwich beurre', '12 F'))):
            zz = 2.385-k*.092; m = 'blc' if k % 3 else 'jau'; lettres_g(t, -3.09, zz, .044, m); lettres_g(p, -2.41, zz, .044, m, True); LOIN or [lz(-2.72+q*.024, -2.716+q*.024, -.0195, -.018, zz+.004, zz+.008, 'blc', .0002) for q in range(8 if len(p) < 4 else 6)]
        # deux plaques d'émail et le calendrier
        for u, t, t2, m, mt in ((-1.06, 'BIÈRE', 'À LA PRESSION', 'vab', 'orf'), (1.06, 'LIMONADE', 'BIEN FRAÎCHE', 'lib', 'blc')): lz(u-.40, u+.40, -.016, 0, 1.78, 2.36, m, .010); profil([(u-.375, 1.805), (u+.375, 1.805), (u+.375, 2.335), (u-.375, 2.335)], [(0, .015), (.001, .020), (.010, .020), (.012, .015)], mt, L=9); lettres(t, u, -.016, 2.10, .135 if len(t) < 7 else .078, .005, mt, 'LiberationSerif-Bold.ttf', 1.05); lettres(t2, u, -.016, 1.92, .058, .004, mt, 'LiberationSans-Bold.ttf'); [lathe_t((u+a*.36, -.016, z), (0, -1, 0), [(.008, 0), (.008, .003), (0, .005)], 'chr') for a in S2 for z in (1.82, 2.32)]
        lz(2.50, 2.98, -.010, 0, 1.55, 2.25, 'blc', .002); lz(2.50, 2.98, -.012, -.009, 2.02, 2.25, 'rou', .002); lettres('1990', 2.74, -.012, 2.085, .115, .002, 'blc', 'LiberationSans-Bold.ttf'); LOIN or [(lz(2.53+c*.150, 2.665+c*.150, -.0112, -.0098, 1.955-r*.094, 1.975-r*.094, 'ble', .0002), [lz(2.533+c*.150+i*.019, 2.546+c*.150+i*.019, -.0112, -.0098, 1.940-r*.094-j*.012, 1.947-r*.094-j*.012, 'rou' if i == 6 else 'gri', .0001) for i in range(7) for j in range(5) if (i+j*7) < 31]) for c in range(3) for r in range(4)]; lathe_t((2.74, -.010, 2.235), (0, -1, 0), [(.006, 0), (.006, .006), (0, .008)], 'lai')
def profil_c_(u, z, w, h): profil([(u-w/2, z-h/2), (u+w/2, z-h/2), (u+w/2, z+h/2), (u-w/2, z+h/2)], [(.012, 0), (.012, .035), (-.01, .045), (-.05, .045), (-.07, .025), (-.085, .030), (-.09, 0)], 'aca', L=9)
def lettres_g(t, x, z, h, m, droite=False):   # une ligne d'écriture calée à gauche (ou à droite), le pied des lettres à z
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FT+'LiberationSerif-Italic.ttf'); c.align_x = 'RIGHT' if droite else 'LEFT'; c.size = 1; c.extrude = .5; c.resolution_u = 1 if (LOIN or MOB) else 2; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; k = h*1.35; V = np.c_[V[:, 0]*k+x, -.018-(V[:, 2]+.5)*.0015, V[:, 1]*k+z]; by = {}; [by.setdefault(len(q), []).append(q) for q in F]; G.add(V, [np.array(v) for v in by.values()], m, L=9, ang=30); o.to_mesh_clear(); bpy.data.objects.remove(o)
def salle_c():
    n = 'b_ssC'; G.objet(N(n)); LAMPES[n] = []; parquet(); murs_c(); fenetre(); comptoir(); etageres(); meubles(); babyfoot(); borne(); console(); decor_murs()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(7); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; vestibule(); montee(); salle_c()
SANS_FOND = True
vus = set(); ajoute_ = G.add
def note(V, F, m, *a, **k): vus.add(m); return ajoute_(V, F, m, *a, **k)
G.add = note; tout(True); G.objs.clear(); LAMPES.clear(); tout(False); G.add = ajoute_
for m_ in [m for m in MAT if m not in vus]: del MAT[m_]
if __name__ == '__main__': finition('cave', sols={n: None for n in G.objs}, r_l=.05, clair=.16)

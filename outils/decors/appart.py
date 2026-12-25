# L'appartement de l'escalier Z : le couloir et ses renfoncements, la cuisine, les trois chambres, la salle de bain, les toilettes, le premier salon
#   python appart.py <dossier> 24 [compte] ; puis « 8 leger » (la version téléphone reprend la lumière de la version fine)     SEUL=ch1,wc : ne refaire que ces pièces
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/appart_commun.py').read())
HT = 3.4; H4 = .68; ZM0, ZM1 = 0., 1.05; E = .1; XC = 1.
P = dict(ch1=-2.1, ch2=-5.6, ch3=-2.1, sdb=-5.6, wc=2.1, cuisine=5.25, entree=8.4, salon=8.2, salon2=9.8)
# ------------------------------------------------------------------ les murs, vus de l'intérieur de chaque pièce
class Piece:
    def __init__(s, x0, x1, z0, z1, y, pap, sol, pl=None): s.x0, s.x1, s.z0, s.z1, s.y, s.pap, s.sol, s.h = x0+E, x1-E, z0+E, z1-E, y, pap, sol, HT-y; s.t = {k: [] for k in ('x0', 'x1', 'z0', 'z1')}
    def repere(s, c): return dict(x0=((s.x0, 0), pi/2, -s.z1, -s.z0, -1), x1=((s.x1, 0), -pi/2, s.z0, s.z1, 1), z0=((0, -s.z0), 0, s.x0, s.x1, 1), z1=((0, -s.z1), pi, -s.x1, -s.x0, -1))[c]   # position, angle, début, fin, sens
    def mur(s, c): (x, y), rz, a, b, sg = s.repere(c); return G.at(x, y, s.y, rz)
def murs(R, plinthe=True, L=.11, bas=None):
    for c in ('x0', 'x1', 'z0', 'z1'):
        _, _, a, b, sg = R.repere(c); T = sorted((sg*q[0]-q[1]/2, sg*q[0]+q[1]/2, q[2], q[2]+q[3]) for q in R.t[c])
        with R.mur(c):
            X = sorted({a, b, *[v for t in T for v in t[:2] if a < v < b]}); Z = sorted({0, R.h, *[min(R.h, max(0, v)) for t in T for v in t[2:]]})
            for u, v in zip(X, X[1:]):
                for p, q in zip(Z, Z[1:]):
                    if v-u < 1e-3 or q-p < 1e-3 or any(t[0]-1e-6 <= u and v <= t[1]+1e-6 and t[2]-1e-6 <= p and q <= t[3]+1e-6 for t in T): continue
                    nx, nz = max(2, int((v-u)/.3)+1), max(2, int((q-p)/.3)+1); xs, zs = np.linspace(u, v, nx), np.linspace(p, q, nz); nappe([[(xx, 0, zz) for xx in xs] for zz in zs], R.pap, [(xx, zz) for zz in zs for xx in xs], L=L, vers=(0, -1, 0))
            if plinthe:
                X = [a]+[v for t in T if t[2] < .05 for v in (t[0]-.095, t[1]+.095)]+[b]; [plinthe_(u, v) for u, v in zip(X[::2], X[1::2]) if v-u > .03]
def plinthe_(u, v, h=.13): nappe([[(x, -s, z) for x in np.linspace(u, v, max(2, int((v-u)/.4)+1))] for s, z in ((0, 0), (.020, 0), (.020, h-.035), (.016, h-.022), (.009, h-.016), (.011, h-.006), (.004, h), (0, h))], 'boiserie', vers=(0, -1, .1), L=.4)
def sol(R, x0=None, x1=None, z0=None, z1=None, y=None, m=None, L=.14): x0, x1, z0, z1 = (q if q is not None else r for q, r in zip((x0, x1, z0, z1), (R.x0, R.x1, R.z0, R.z1))); y = R.y if y is None else y; xs, ys = np.linspace(x0, x1, max(2, int((x1-x0)/.3)+1)), np.linspace(-z1, -z0, max(2, int((z1-z0)/.3)+1)); nappe([[(x, q, y+.004) for x in xs] for q in ys], m or R.sol, [(x, q) for q in ys for x in xs], L=L, vers=(0, 0, 1))
CORN = [(0, -.200), (.010, -.196), (.010, -.180), (.020, -.172), (.026, -.160), (.022, -.148), (.022, -.136), (.032, -.110), (.055, -.080), (.088, -.058), (.110, -.050), (.110, -.040), (.122, -.036), (.132, -.022), (.146, -.018), (.146, -.004), (.150, 0)]
def corniche_(R, riche=0, k=1.):
    C = [(R.x0, -R.z0), (R.x1, -R.z0), (R.x1, -R.z1), (R.x0, -R.z1)]; corniche(C, [(s*k, HT+z*k) for s, z in CORN], 'platre')
    if LEGER or not riche: return
    for c in ('x0', 'x1', 'z0', 'z1'):   # un rang de perles, et des feuilles d'eau dans la gorge
        _, _, a, b, _ = R.repere(c); l = b-a
        with R.mur(c):
            n = int((l-.3*k)/(.05 if riche > 1 else .07)); [boule(a+.15*k+(l-.3*k)*(i+.5)/n, -.024*k, R.h-.154*k, .0115*k, 'platre', nu=6, nv=4) for i in range(n)]
            if riche > 1:
                n = int((l-.36)/.13)
                for i in range(n):
                    x = a+.18+(l-.36)*(i+.5)/n; U = np.linspace(-1, 1, 5); nappe([[(x+u*.046*math.sin(pi*min(1, .22+t*.72)), -(.028+.075*t**1.6)-.010*(1-u*u)*math.sin(pi*min(1, t+.12))-.004*(abs(u) < .1), R.h-.128+.070*t**.8) for u in U] for t in np.linspace(0, 1, 6)], 'platre', vers=(0, -1, -.6))
def plafond(R, L=.2): xs, ys = np.linspace(R.x0, R.x1, max(2, int((R.x1-R.x0)/.4)+1)), np.linspace(-R.z1, -R.z0, max(2, int((R.z1-R.z0)/.4)+1)); nappe([[(x, q, HT-.004) for x in xs] for q in ys], 'plafond', L=L, vers=(0, 0, -1))
LUM = {}   # pièce -> [(x, y, z, force)]
def ampoule(piece, x, z, ros=0, f=1.):   # la petite ampoule ambrée, vissée au plafond ; ros : la rosace de plâtre
    y = -z
    if ros:
        with G.at(x, y, HT-.004, rx=pi, sc=ros):
            lathe(0, 0, 0, [(.44, 0), (.44, .012), (.425, .022), (.405, .022), (.395, .012), (.345, .010), (.335, .020), (.320, .020), (.310, .010), (.150, .012), (.140, .026), (.118, .030), (.100, .020), (.070, .024), (.058, .040), (0, .042)], 'platre', 60, ferme=False)
            for i in range(12):
                with G.at(rz=i*pi/6): U = np.linspace(-1, 1, 5); nappe([[(.150+.158*t, u*.036*math.sin(pi*min(1, t*.85+.12))**.7, .012+.020*math.sin(pi*t**.7)*(1-.45*u*u)) for u in U] for t in np.linspace(0, 1, 7)], 'platre', vers=(0, 0, 1)); boule(.368, 0, .014, .015, 'platre', (1, 1.5, .6), 8, 5); boule(.368*math.cos(pi/12), .368*math.sin(pi/12), .013, .008, 'platre', nu=6, nv=4)
    h = HT-.044*ros; lathe(x, y, h-.012, [(.036, .012), (.036, .004), (.030, 0), (0, 0)][::-1], 'douille', 20); lathe(x, y, h-.066, [(.016, 0), (.020, .004), (.020, .040), (.024, .046), (.024, .056)], 'douille', 16); lathe(x, y, h-.150, [(0, 0), (.014, .003), (.026, .016), (.030, .034), (.027, .052), (.019, .068), (.014, .080), (.014, .088)], 'ampoule', 18); LUM.setdefault(piece, []).append((x, y, h-.125, f))
def porte(R, c, q, w, gond=None, h=2.1, ep=.1, amb=True):   # chambranle de ce côté, ébrasement ; gond : -1/1, le battant ouvert dans la pièce
    with R.mur(c):
        _, _, _, _, sg = R.repere(c); a = sg*q; chambranle(a-w/2, a+w/2, h); ebrasement(a-w/2, a+w/2, h, ep) if amb else 0
def battant(xg, zg, y, w, rot, h=2.06):
    with G.at(xg, -zg, y, rz=rot): vantail(w, h)
def fenetre(R, c, q, w, z0, h, rad=True):   # l'embrasure, la croisée à petits bois, la crémone, l'appui, le radiateur dessous
    with R.mur(c):
        sg = R.repere(c)[4]
        with G.at(sg*q, 0, 0):
            for a, b in ((-w/2-.004, -w/2+.0), (w/2, w/2+.004)): bx(a-.0, b+.0, 0, .12, z0, z0+h, 'boiserie', .001)
            with G.at(0, .055, 0): croisee(w, h, z0)
            chamb = [(-w/2, z0-.03), (w/2, z0-.03), (w/2, z0+h), (-w/2, z0+h)]; profil(chamb, [(-e, s) for e, s in CHAMB][::-1], 'boiserie', L=.4); bx(-w/2-.12, w/2+.12, -.075, .02, z0-.045, z0-.012, 'boiserie', .010); nappe([[(x, -s, z) for x in (-w/2-.10, w/2+.10)] for s, z in ((0, z0-.11), (.020, z0-.10), (.026, z0-.07), (.045, z0-.05), (.050, z0-.045))], 'boiserie', vers=(0, -1, -.4))
            plan_([(-w/2, 0, z0+h), (w/2, 0, z0+h), (w/2, .12, z0+h), (-w/2, .12, z0+h)], 'boiserie', (0, 0, -1))
            if rad: radiateur(w-.12, min(.5, z0-.15), -.005)
def lucarne(R, c, q, w, z0, h):
    with R.mur(c):
        with G.at(R.repere(c)[4]*q, 0, 0):
            e = .045; [bx(*s, .02, .07, *z, 'boiserie', .008) for s, z in (((-w/2, -w/2+e), (z0, z0+h)), ((w/2-e, w/2), (z0, z0+h)), ((-w/2, w/2), (z0, z0+e)), ((-w/2, w/2), (z0+h-e, z0+h)))]; profil([(-w/2, z0), (w/2, z0), (w/2, z0+h), (-w/2, z0+h)], [(-e_, s*.8) for e_, s in CHAMB][::-1], 'boiserie', L=.4)
            [plan_([(s*w/2, 0, z0), (s*w/2, .07, z0), (s*w/2, .07, z0+h), (s*w/2, 0, z0+h)], 'boiserie', (-s, 0, 0)) for s in S2]; plan_([(-w/2, 0, z0), (w/2, 0, z0), (w/2, .07, z0), (-w/2, .07, z0)], 'boiserie', (0, 0, 1)); plan_([(-w/2, .046, z0), (w/2, .046, z0), (w/2, .046, z0+h), (-w/2, .046, z0+h)], 'jourv', (0, -1, 0)); lisr([(0, .015, z0+h-.02), (0, -.02, z0+h-.03), (0, -.035, z0+h-.10)], .005, 'laiton', 6, 4); anneau(0, -.036, z0+h-.115, .014, .003, 'laiton', 'y', 14, 5)
mt('jourv', '#dfe8ec', .5, .25)
JOUR = {}   # pièce -> [(x, y, z, vers, sx, sz, force)]
# ------------------------------------------------------------------ la plomberie
def croisillon(x, y, z, axe='y', r=.034, m='chrome'):   # un robinet à croisillon, tourné vers -y ou vers le haut
    with G.at(x, y, z, rx=0 if axe == 'y' else -pi/2):
        tournage((0, 0, 0), (0, -.045, 0), [(.017, 0), (.020, .1), (.014, .3), (.013, .8), (.016, .85), (.016, 1)], m, 14)
        for k in range(4): a = k*pi/2+pi/4; tube([(0, -.050, 0), (r*math.cos(a), -.050, r*math.sin(a))], [.0065, .0045], m, 7); boule(r*math.cos(a), -.050, r*math.sin(a), .0075, m, nu=8, nv=5)
        boule(0, -.052, 0, .010, 'email', (1, .5, 1), 10, 5)
def bouteille(x, y, z, r, h, m, bouchon='emailC', col=.4): lathe(x, y, z, [(r*.9, 0), (r, .01), (r, h*.62), (r*.86, h*.70), (r*col, h*.78), (r*col, h*.86)], m, 18); lathe(x, y, z+h*.86, [(r*(col+.12), 0), (r*(col+.12), h*.12), (r*col, h*.14)], bouchon, 14)
mt('serv', '#7fa9c9', .02, .95, tex='laine', ech=.12); mt('serv2', '#d98f8a', .02, .95, tex='laine', ech=.12); mt('serv3', '#e9dfc8', .02, .95, tex='laine', ech=.12); mt('savon', '#c9d3a0', .3, .4); mt('plastB', '#4a86b8', .4, .3); mt('plastV', '#6aa06a', .4, .3); mt('plastR', '#c8443c', .4, .3); mt('sham', '#2a7a8c', .4, .3)
def lavabo(verres=1):   # le lavabo sur colonne, contre le mur (y=0), au sol ; son miroir, sa tablette, ses serviettes
    U = np.linspace(0, 2*pi, fi(44, 24), endpoint=False); sq = lambda a, b, e=.42: (a*np.sign(np.cos(U))*np.abs(np.cos(U))**e, b*np.sign(np.sin(U))*np.abs(np.sin(U))**e)
    R = []
    for a, b, cy, z in ((.10, .085, -.17, .60), (.16, .13, -.18, .665), (.245, .185, -.205, .735), (.272, .207, -.215, .775), (.282, .213, -.216, .80), (.282, .213, -.216, .835), (.275, .207, -.216, .846), (.262, .196, -.216, .849), (.228, .140, -.238, .845), (.215, .128, -.240, .825), (.190, .112, -.238, .765), (.130, .080, -.232, .722), (.030, .025, -.228, .712)): X, Y = sq(a, b, .42 if a > .2 else .7); R.append(np.stack([X, np.minimum(Y+cy, -.002), np.full(len(U), z)], 1))
    nappe(np.array(R), 'email', ferme=True, vers=None, L=.05); G.objs[G.cur][-1] = (*[G.objs[G.cur][-1][0], G.objs[G.cur][-1][1][:, ::1]], *G.objs[G.cur][-1][2:]); lathe(0, -.228, .706, [(.026, 0), (.026, .008), (.018, .010), (.010, .007)], 'chrome', 18); lathe(0, -.228, .714, [(.013, 0), (.013, .006), (0, .008)], 'noir', 12)
    lathe(0, -.165, 0, [(.125, 0), (.125, .025), (.105, .05), (.088, .12), (.080, .35), (.088, .55), (.105, .63)], 'email', 28); bx(-.27, .27, -.018, 0, .845, .875, 'email', .008)   # la colonne, le dosseret
    lathe(0, -.055, .846, [(.026, 0), (.022, .012), (.016, .02), (.016, .055), (.020, .062), (.014, .074), (0, .078)], 'chrome', 18); lisr([(0, -.06, .895), (0, -.10, .925), (0, -.155, .915), (0, -.172, .885)], [.013, .012, .011, .012], 'chrome', 10); [(lathe(s*.115, -.055, .846, [(.024, 0), (.020, .010), (.013, .018), (.013, .034)], 'chrome', 16), croisillon(s*.115, -.055, .870, 'z')) for s in S2]; tube([(0, -.052, .92), (0, -.050, .955)], .004, 'chrome', 6); boule(0, -.050, .960, .008, 'chrome', nu=8, nv=5)
    galbe(-.215, -.135, -.150, -.095, .848, .872, 'savon', .012, .6, 20); bx(-.24, .24, -.115, -.004, 1.105, 1.117, 'glace', .003); [lisr([(s*.21, -.002, 1.10), (s*.21, -.06, 1.095), (s*.21, -.10, 1.104)], .005, 'chrome', 6, 4) for s in S2]; tube([(-.235, -.112, 1.140), (.235, -.112, 1.140)], .0035, 'chrome', 6); [tube([(s*.235, -.112, 1.140), (s*.235, -.004, 1.140)], .0035, 'chrome', 6) for s in S2]
    lathe(.13, -.06, 1.118, [(.028, 0), (.031, .005), (.034, .09), (.032, .09), (.028, .008), (0, .006)], 'verre', 20, ferme=False)   # la tablette : le verre, les brosses à dents, le dentifrice, les flacons
    for k, (m, a) in enumerate((('plastB', .25), ('plastR', -.2), ('plastV', .05))): tube([(.13, -.06+.01*(k-1), 1.126), (.13+a*.18, -.06+.012*(k-1), 1.29)], .0032, m, 6); bx(.13+a*.18-.006, .13+a*.18+.006, -.066+.012*(k-1), -.054+.012*(k-1), 1.272, 1.300, 'blancL', .002)
    bouteille(-.16, -.06, 1.118, .022, .14, 'sham'); bouteille(-.10, -.055, 1.118, .018, .10, 'verre', 'or', .5); galbe(-.03, .07, -.085, -.055, 1.118, 1.140, 'plastR', .010, .6, 16)
    G.add([(-.25, -.012, 1.20), (.25, -.012, 1.20), (.25, -.012, 1.80), (-.25, -.012, 1.80)], [np.array([[0, 1, 2, 3]])], 'glace', L=.3); profil([(-.262, 1.188), (.262, 1.188), (.262, 1.812), (-.262, 1.812)], [(0, 0), (0, .016), (.004, .020), (.012, .020), (.024, .011)], 'chrome'); [boule(sx*.225, -.014, z, .009, 'chrome', (1, .5, 1), 10, 5) for sx in S2 for z in (1.235, 1.765)]
def serviette(x, z, w, h, m, y=0):   # une serviette pliée sur sa barre
    tube([(x-w/2-.05, y-.075, z), (x+w/2+.05, y-.075, z)], .009, 'chrome', 10); [(tube([(x+s*(w/2+.05), y, z), (x+s*(w/2+.05), y-.075, z)], .007, 'chrome', 8), lathe_mur(x+s*(w/2+.05), y, z)) for s in S2]
    U = np.linspace(-.5, .5, fi(19, 9)); pr = [(-.052, z-h*.8), (-.056, z-h*.4), (-.060, z-.02)]+[(-.075-.017*math.cos(t), z+.017*math.sin(t)) for t in np.linspace(pi, 0, 7)][::-1][::-1]+[(-.094, z-.03), (-.097, z-h*.35), (-.099, z-h*.7), (-.099, z-h)]; pr[3:10] = [(-.075+.015*math.cos(t), z+.016*math.sin(t)) for t in np.linspace(0, pi, 7)]
    nappe([[(x+u*w, y+a-.004*math.sin(u*19+k*.2)*(k > 9), b) for u in U] for k, (a, b) in enumerate(pr)], m, [(u*w, k*.08) for k in range(len(pr)) for u in U], L=.06, vers=(0, -1, 0)); [tube([(x+u*w, y-.1, z-h), (x+u*w+NR.normal(0, .002), y-.1, z-h-.018)], .0016, m, 4) for u in np.linspace(-.49, .49, 0 if LEGER else int(w/.012))]
def lathe_mur(x, y, z): tournage((x, y, z), (x, y-.012, z), [(.020, 0), (.020, .4), (.013, 1)], 'chrome', 14)
# ================================================================== le couloir, le placard et le renfoncement des manteaux
def linge(x0, x1, y0, y1, z, h, m):   # une pièce de linge pliée : les plis arrondis devant
    U = np.linspace(-1, 1, fi(9, 5)); cx, w = (x0+x1)/2, (x1-x0)/2; pr = [(y1, z), (y0+h/2, z)]+[(y0+h/2-h/2*math.sin(t), z+h/2-h/2*math.cos(t)) for t in np.linspace(.3, pi-.3, fi(6, 4))]+[(y0+h/2, z+h), (y1, z+h)]; e = lambda u: 1-.06*abs(u)**6
    nappe([[(cx+u*w*(1-.02*(k % 3 == 1)), a+.006*math.sin(u*5+z*40), b+.004*math.sin(u*7+z*70)*(b > z)) for u in U] for k, (a, b) in enumerate(pr)], m, [(u*w, k*.05) for k in range(len(pr)) for u in U], L=.12); [nappe([[(cx+s*w, a, z), (cx+s*w, a, z+h)] for a in (y0+h*.25, y1)], m, vers=(s, 0, 0), L=.2) for s in S2]
    LEGER or tube([(cx-w*.99, y0+.004, z+h*.5), (cx+w*.99, y0+.004, z+h*.5)], .0028, m, 5)
LINGE = {n: c for n, c in zip('abcdefghijkl', ('#33446a', '#8f959d', '#7c343a', '#e9e4d8', '#486da0', '#d9bb9f', '#34353a', '#f1ece2', '#64785a', '#c5d2e0', '#a8483a', '#e2d5ba'))}; [mt('li_'+n, c, .02, .95, tex='lin', ech=.25) for n, c in LINGE.items()]
HAB = dict(ha=('#33363d', 0), hb=('#4a3426', 1), hc=('#2d3b58', 0), hd=('#454a52', 1), he=('#34483a', 0), hf=('#2b2b30', 1), hg=('#5c3034', 0))
for n, (c, cu) in HAB.items(): mt(n, c, .5 if n in ('hb', 'hf') else .04, .32 if n in ('hb', 'hf') else .9, tex=None if n in ('hb', 'hf') else 'lin', ech=.2)
def vetement(n, L, court, k):   # un manteau (ou un blouson) sur son cintre : les épaules, le corps qui tombe en plis, les manches, le col, les revers, les boutons
    nu = fi(48, 26); A = np.arange(nu)*2*pi/nu; R = []; T_ = np.linspace(0, 1, fi(16, 9)); w0 = .205
    for t in T_:
        z = -.055-(L-.055)*t; ep = min(1, t*9)**.5; a = (w0*(.42+.58*ep)+(.030 if not court else .012)*t-(.018*math.sin(pi*min(1, t*2.2)) if not court else 0)); b = (.050+.030*ep+.018*t); r = 1+(.05+.10*t*(not court))*np.sin(A*7+k+2*t)*(np.abs(np.sin(A)) > .15)*min(1, t*2); R.append(np.stack([a*np.cos(A)*r**.3, b*np.sin(A)*r+.004*np.sin(A*3+k), np.full(nu, z)-.045*(1-ep)*0-.05*np.abs(np.cos(A))**2*(t < .01)], 1))
    nappe(np.array(R), n, np.array([(a*.17, -q[0][2]) for q in R for a in A]), ferme=True, vers='dehors', L=.09); q = np.array(R[0]); G.add(q, [np.arange(nu)[None]], n)
    for s in S2:   # la manche, un peu pliée, son revers
        P = [(s*.185, 0, -.085), (s*.232, -.008, -.17), (s*.250, -.018, -.34), (s*.246, -.038, -.52), (s*.238, -.055, -.645)]; lisr(P, [.052, .060, .055, .050, .046], n, 14, 4); C = courbe(P, 4); tube([C[-2], C[-1]+(C[-1]-C[-2])*.15], [.049, .049], n, 14); boule(s*.263, -.045, -.60, .008, 'corne', (.5, 1, 1), 8, 5)
        cx = s*.034; nappe([[(s*(.012+.006*t), -.094-.022*t*(1-t)-.006*(t > .1), -.075-.30*t) for t in np.linspace(0, 1, 9)], [(s*(.075+.055*math.sin(pi*min(1, t*1.25+.12))*(1-t*.5)-.05*t), -.090-.004*t, -.060-.285*t) for t in np.linspace(0, 1, 9)]], n, vers=(0, -1, 0), L=.08) if not court else 0   # le revers
        if not court: bx(s*.115-.062, s*.115+.062, -.112, -.094, -.62, -.585, n, .006)
        else: tube([(s*.105, -.098, -.42), (s*.060, -.100, -.30)], .0035, 'laiton', 6)
    lisr([(-.075, -.050, -.065), (-.083, .015, -.030), (-.040, .060, -.012), (.040, .060, -.012), (.083, .015, -.030), (.075, -.050, -.065)], [.016, .022, .024, .024, .022, .016], n, 10, 4)   # le col
    if court: tube([(0, -.101, -.10), (0, -.104, -L+.02)], .0045, 'laiton', 6); nappe([[((w0+.004+.012*(j == 1))*math.cos(a), .092*math.sin(a)*1.04, -L+d) for a in np.append(A, A[0])] for j, d in enumerate((.055, .02, -.012))], n, vers='dehors')
    else: tube([(.012, -.103, -.36), (.012, -.112, -L+.03)], .0022, 'noir', 4); [boule(-.030, -.107-.004*i, -.42-i*.15, .0125, 'corne', (1, .45, 1), 10, 5) for i in range(4)]
    lisr([(-.20, 0, -.075), (-.10, 0, -.040), (0, 0, -.022), (.10, 0, -.040), (.20, 0, -.075)], [.009, .012, .013, .012, .009], 'pin', 8, 4); tube([(0, 0, -.02), (0, 0, .004)], .003, 'chrome', 6); anneau(0, 0, .022, .020, .003, 'chrome', 'x', 18, 6, (1, 1), -pi/2, pi*1.05)
mt('corne', '#2a2320', .5, .3)
def couloir():
    G.objet('couloir'); R = Piece(-XC, XC, -6.3, 10.6, 0, 'papC', 'carr'); tr = lambda c, w, y=0, h=2.1: (c, w, y, h)
    R.t.update(x0=[tr(P['ch1'], .85), tr(P['ch2'], .85), tr(P['wc'], .75, H4), tr(P['salon'], .9, H4), tr(P['salon2'], .9, H4)], x1=[tr(P['ch3'], .85), tr(P['sdb'], .8), tr(1.925, 1.73, H4, 2.25), tr(P['cuisine'], .85, H4), tr(P['entree'], .9, H4)], z0=[tr(0, .8)]); murs(R, False)
    corniche_(R, 1); plafond(R); sol(R, z1=ZM0+.02); sol(R, z0=ZM1, y=H4); W = R.x1
    for c in ('x0', 'x1', 'z0', 'z1'):   # les plinthes, à deux niveaux
        _, _, a, b, sg = R.repere(c); T = sorted((sg*q[0]-q[1]/2-.095, sg*q[0]+q[1]/2+.095) for q in R.t[c])
        with R.mur(c):
            for lo, hi, y in (((min(sg*-6.2, sg*0.), max(sg*-6.2, sg*0.), 0), (min(sg*ZM1, sg*10.5), max(sg*ZM1, sg*10.5), H4)) if c[0] == 'x' else ((a, b, 0 if c == 'z0' else H4),)):
                X = [lo]+[v for t in T if t[0] < hi and t[1] > lo for v in t]+[hi]
                with G.at(0, 0, y): [plinthe_(u, v) for u, v in zip(X[::2], X[1::2]) if v-u > .03]
            if c[0] == 'x':   # le limon des marches
                q = [(sg*(ZM1-k*(ZM1-ZM0)/4), H4-k*H4/4) for k in range(5)]; V = [(q[0][0]+sg*.02, q[0][1]+.14), (q[-1][0]-sg*.02, .14), (q[-1][0]-sg*.02, 0), (q[0][0]+sg*.02, H4)]; G.add([(x, -.020, z) for x, z in V]+[(x, 0, z) for x, z in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1]])], 'boiserie', dehors=True)
    for k in range(4):   # les quatre marches : contremarche, giron, nez rond, et leurs tringles de laiton
        z1 = ZM1-k*(ZM1-ZM0)/4; z0 = z1-(ZM1-ZM0)/4; y = H4-k*H4/4; bx(-W, W, -z1-.01, -z0-.004, max(0, y-H4/4-.02), y-.03, 'parq', .002, L=.2); bx(-W, W, -z1-.012, -z0+.018, y-.032, y, 'parq', .012, L=.2); tube([(-W, -z0+.012, y-.040), (W, -z0+.012, y-.040)], .007, 'acajouF', 8)
    for c, n, w, y in (('x0', 'ch1', .85, 0), ('x0', 'ch2', .85, 0), ('x0', 'wc', .75, H4), ('x0', 'salon', .9, H4), ('x0', 'salon2', .9, H4), ('x1', 'ch3', .85, 0), ('x1', 'sdb', .8, 0), ('x1', 'cuisine', .85, H4)):
        with R.mur(c):
            a = R.repere(c)[4]*P[n]
            with G.at(0, 0, y): chambranle(a-w/2, a+w/2, 2.1); ebrasement(a-w/2, a+w/2, 2.1, .2); bx(a-w/2, a+w/2, 0, .2, -.006, .008, 'acajou', .003, L=.2)   # (le seuil de bois)
            if n in ('salon', 'salon2'): [lathe(a+(1 if n == 'salon' else -1)*(w/2-.006), .185, y+z, [(.010, 0), (.010, .085), (.006, .092), (0, .096)], 'fer', 10) for z in (.25, 1.05, 1.85)]
    with R.mur('x1'):   # la baie du renfoncement, encadrée jusqu'en bas
        with G.at(1.925, 0, H4): chambranle(-.865, .865, 2.25)
    with R.mur('x1'):   # la porte d'entrée : fermée, tapissée comme les murs ; judas, serrure, verrou, chaîne
        with G.at(P['entree'], 0, H4):
            chambranle(-.45, .45, 2.1); ebrasement(-.45, .45, 2.1, .045); nappe([[(x, .036, z) for x in np.linspace(-.44, .44, 5)] for z in np.linspace(.01, 2.09, 9)], 'papC', [(x, z) for z in np.linspace(.01, 2.09, 9) for x in np.linspace(-.44, .44, 5)], vers=(0, -1, 0), L=.12); profil([(-.44, .008), (.44, .008), (.44, 2.09), (-.44, 2.09)], [(0, -.036), (0, -.020), (.008, -.016), (.020, -.016), (.026, -.036)], 'boiserie', L=.4)
            tournage((0, .034, 1.52), (0, .012, 1.52), [(.020, 0), (.020, .5), (.013, 1)], 'laiton', 16); boule(0, .013, 1.52, .009, 'glace', (1, .5, 1), 10, 5); bx(-.415, -.300, .008, .034, .90, 1.10, 'noir', .006); bx(-.425, -.405, .004, .034, .87, 1.13, 'laiton', .003); bequille(-.352, 1.02, 1, 'laiton', 1, .008); bx(-.42, -.30, .010, .034, 1.27, 1.36, 'laiton', .006); tube([(-.45, .010, 1.315), (-.29, .010, 1.315)], .009, 'laiton', 10); boule(-.33, .000, 1.315, .013, 'laiton'); [boule(-.40+.08*(i % 2), .009, 1.283+.064*(i//2), .005, 'laiton', (1, .5, 1), 8, 4) for i in range(4)]
            bx(-.40, -.22, .020, .034, 1.44, 1.475, 'laiton', .003); [anneau(-.24-.016*i, .012+.004*(i % 2), 1.45-.035*math.sin(pi*i/9), .010, .0025, 'laiton', 'y' if i % 2 else 'x', 10, 5) for i in range(10)]; [lathe(.438, .02, z-.05, [(.011, 0), (.011, .10), (.006, .108), (0, .112)], 'laiton', 10) for z in (.25, 1.05, 1.85)]; bx(-.45, .45, -.02, .04, -.004, .012, 'acajou', .004, L=.2)
    ampoule('couloir', 0, -3.85); ampoule('couloir', 0, 6)
    # le renfoncement : la barre de penderie et les vêtements
    M = Piece(XC, 1.9, ZM1, 2.8, H4, 'peint', 'carr'); M.x0 = XC-.1; M.t['x0'] = [(1.925, 1.65, -.1, 9)]; murs(M); sol(M); plafond(M); corniche_(M, 0, .7); z0, z1 = M.z0, M.z1; xr, zr = 1.45, H4+1.82; plan_([(XC-.1, -ZM1-.1, H4), (XC+.0, -ZM1-.1, H4), (XC, -ZM1-.1, H4+2.25), (XC-.1, -ZM1-.1, H4+2.25)], 'peint', (0, -1, 0))
    nappe([[(XC, -z1, zz), (XC, -z0, zz)] for zz in (H4+2.25, HT)], 'peint', vers=(1, 0, 0)); tube([(xr, -z0, zr), (xr, -z1, zr)], .014, 'chrome', 14); [tournage((xr, -z, zr), (xr, -z-s*.014, zr), [(.032, 0), (.032, .5), (.022, 1)], 'chrome', 16) for z, s in ((z0, 1), (z1, -1))]
    for i, (n, L) in enumerate(zip(HAB, (1.08, .68, 1.12, .70, 1.05, .66, 1.10))):
        with G.at(xr, -(z0+.11+i*(z1-z0-.22)/6), zr-.018, rz=-pi/2+NR.uniform(-.12, .12)): vetement(n, L, HAB[n][1], i*1.7)
    bx(XC+.45, 1.78, -z1+.06, -z0-.06, H4+2.02, H4+2.045, 'pin', .004); [lisr([(1.79, -z, H4+1.90), (1.60, -z, H4+2.0), (1.50, -z, H4+2.018)], .007, 'fer', 6, 4) for z in (z0+.3, z1-.3)]   # la planche à chapeaux
    # le placard du bout : ses étagères et leur linge plié
    K = Piece(-.8, .8, -8.1, -6.3, 0, 'peint', 'parq'); K.t['z1'] = [(0, .8, 0, 2.1)]; murs(K); sol(K); plafond(K); porte(K, 'z1', 0, .8, ep=.2)
    with R.mur('z0'): chambranle(-.4, .4, 2.1)
    battant(-.37, -6.41, 0, .74, pi/2); yf = -K.z0; r = np.random.default_rng(12); N_ = list(LINGE)
    for y in (.5, 1.1, 1.7, 2.3): bx(-.70, .70, yf-.50, yf-.002, y-.024, y, 'pin', .004); [bx(s*.69-.012, s*.69+.012, yf-.46, yf-.002, y-.055, y-.024, 'pin', .003) for s in S2]
    for y, L_ in ((.5, ((-.45, 6, 1), (0, 5, 1), (.45, 7, 0))), (1.1, ((-.48, 5, 0), (-.08, 6, 0), (.36, 4, 1))), (1.7, ((-.45, 4, 0), (0, 3, 0), (.42, 5, 0))), (2.3, ((-.35, 3, 1), (.30, 4, 1)))):
        for x, k, g in L_:
            z = y
            for _ in range(k): h = r.uniform(.040, .072); w = (.21 if g else .165)*r.uniform(.94, 1.04); d = .36 if g else .30; xx = x+r.uniform(-.012, .012); f = yf-.475+r.uniform(0, .025); linge(xx-w, xx+w, f, f+d, z, h, 'li_'+N_[int(r.integers(0, 12))]); z += h*.985
# ================================================================== la cuisine
def cuisine():
    G.objet('cuisine'); R = Piece(XC, 5.5, 3.15, 7.35, H4, 'papK', 'damier'); c = P['cuisine']; R.t.update(x0=[(c, .85, 0, 2.1)], x1=[(c, 1.6, .8, 1.55)]); murs(R); corniche_(R, 1); plafond(R); sol(R); porte(R, 'x0', c, .85, amb=False); fenetre(R, 'x1', c, 1.6, .8, 1.55); ampoule('cuisine', 3.25, c, .9); JOUR['cuisine'] = [(5.62, -c, H4+1.6, (3.5, -c, H4+.4), 1.45, 1.45, 1.)]
    with G.at(5.5-E-.5, -(3.15+E+.3), H4):   # l'évier en grès sur son meuble à deux portes
        bx(-.49, .49, -.28, .30, .10, .82, 'boiserie', .004, L=.3); bx(-.49, .49, -.24, .30, 0, .10, 'noir', .003, L=.4)
        for s in S2: a, b = sorted((s*.012, s*.482)); bx(a, b, -.302, -.28, .115, .805, 'boiserie', .004, L=.3); panneau(a+.05, b-.05, .165, .755, -.302, 'boiserie'); tournage((s*.055, -.302, .62), (s*.055, -.330, .62), [(.008, 0), (.006, .4), (.015, .75), (.012, 1)], 'chrome', 14)
        X0, X1, Y0, Y1, zh, zb = -.44, .16, -.22, .20, 1.04, .895; ext = [(-.5, -.3), (.5, -.3), (.5, .3), (-.5, .3)]
        arr = lambda a, b, c_, d, r, n=6: [(b-r+r*math.cos(t), d-r+r*math.sin(t)) for t in np.linspace(0, pi/2, n)]+[(a+r+r*math.cos(t), d-r+r*math.sin(t)) for t in np.linspace(pi/2, pi, n)]+[(a+r+r*math.cos(t), c_+r+r*math.sin(t)) for t in np.linspace(pi, 1.5*pi, n)]+[(b-r+r*math.cos(t), c_+r+r*math.sin(t)) for t in np.linspace(1.5*pi, 2*pi, n)]
        g = lambda e, r, z, q=(-.5, .5, -.3, .3): [(x, y, z) for x, y in arr(q[0]+e, q[1]-e, q[2]+e, q[3]-e, r)]; nappe([g(.010, .02, .825), g(0, .025, .835), g(0, .025, zh-.012), g(.004, .024, zh-.003), g(.012, .02, zh)], 'email', ferme=True, vers='dehors'); q = (X0, X1, Y0, Y1); cuve = [g(-.012, .062, zh, q), g(-.003, .055, zh-.004, q), g(.004, .050, zh-.02, q), g(.012, .050, zb+.03, q), g(.030, .045, zb+.004, q), g(.12, .035, zb, q)]
        nappe([g(.012, .02, zh), g(-.012, .062, zh, q)], 'email', ferme=True, vers=(0, 0, 1)); nappe(cuve, 'email', ferme=True, vers=(0, 0, 1)); G.add(np.array(cuve[-1]), [np.arange(24)[None]], 'email'); lathe((X0+X1)/2, -.01, zb+.001, [(.040, 0), (.038, .005), (.026, .003), (.024, -.004), (0, -.004)], 'chrome', 20); [bx(X1+.055+i*.036, X1+.073+i*.036, -.20, .19, zh-.002, zh+.006, 'emailC', .004) for i in range(7)]
        yy = .285; xr = (X0+X1)/2; tournage((xr-.16, yy-.02, 1.20), (xr+.16, yy-.02, 1.20), [(.016, 0), (.018, .05), (.018, .95), (.016, 1)], 'chrome', 16); [(tournage((xr+s*.15, yy+.01, 1.20), (xr+s*.15, yy-.045, 1.20), [(.028, 0), (.028, .15), (.018, .25), (.018, 1)], 'chrome', 16), croisillon(xr+s*.15, yy-.045, 1.20)) for s in S2]; lisr([(xr, yy-.03, 1.21), (xr, yy-.035, 1.34), (xr, yy-.09, 1.42), (xr, yy-.18, 1.41), (xr, yy-.215, 1.33)], [.013, .012, .011, .011, .013], 'chrome', 12, 8)
        nappe([[(x, .2865, z) for x in np.linspace(-.5, .5, 6)] for z in np.linspace(zh-.01, zh+.60, 5)], 'faience', [(x, z-zh) for z in np.linspace(zh-.01, zh+.60, 5) for x in np.linspace(-.5, .5, 6)], vers=(0, -1, 0)); bx(-.505, .505, .282, .30, zh+.60, zh+.615, 'emailC', .005)
        galbe(.36, .44, .16, .22, zh, zh+.03, 'savon', .012, .6, 18); bouteille(.30, .21, zh, .030, .20, 'plastV'); galbe(-.485, -.450, .06, .16, zh, zh+.035, 'eponge', .006, .5, 16)
mt('eponge', '#e3b93c', 0, 1, tex='laine', ech=.05)
# ================================================================== les chambres
def chambres():
    for n, R, t in (('ch1', Piece(-5.5, -XC, -3.85, 0, 0, 'papN', 'parq'), dict(x1=[(P['ch1'], .85, 0, 2.1)], x0=[(-1.9, 1.8, .6, 2.)])), ('ch2', Piece(-5.5, -XC, -8.4, -3.85, 0, 'papF', 'parq'), dict(x1=[(P['ch2'], .85, 0, 2.1)], x0=[(-6.1, 1.8, .6, 2.)])), ('ch3', Piece(XC, 5.5, -4.55, 0, 0, 'peint', 'parq'), dict(x0=[(P['ch3'], .85, 0, 2.1)], x1=[(-1.9, 1.8, .6, 2.)]))):
        G.objet(n); R.t.update(t); murs(R); corniche_(R, 1); plafond(R); sol(R); g = n != 'ch3'; zf = -6.1 if n == 'ch2' else -1.9; porte(R, 'x1' if g else 'x0', P[n], .85, amb=False); fenetre(R, 'x0' if g else 'x1', zf, 1.8, .6, 2.); s = -1 if g else 1; battant(s*1.1, P[n]-.395, 0, .79, pi if g else 0)
        ampoule(n, s*3.25, dict(ch1=-1.9, ch2=-6.1, ch3=-1.9)[n], 1.); JOUR[n] = [(s*5.62, -zf, 1.65, (s*3, -zf, .3), 1.6, 1.85, 1.)]
# ================================================================== la salle de bain
def salle_de_bain():
    G.objet('sdb'); R = Piece(XC, 6.8, -6.65, -4.55, 0, 'peint', 'carr'); c = P['sdb']; R.t.update(x0=[(c, .8, 0, 2.1)], x1=[(c, .5, 1.75, .45)]); murs(R); corniche_(R, 0, .8); plafond(R); sol(R); porte(R, 'x0', c, .8, amb=False); battant(1.1, c+.37, 0, .74, 0); lucarne(R, 'x1', c, .5, 1.75, .45); ampoule('sdb', 3.9, c); JOUR['sdb'] = [(6.62, -c, 1.98, (4, -c, .6), .42, .38, .35)]
    with G.at(2.7, 6.55, 0):
        nappe([[(x, -.004, z) for x in np.linspace(-.45, .45, 6)] for z in np.linspace(.75, 1.17, 4)], 'faience', [(x, z-.75) for z in np.linspace(.75, 1.17, 4) for x in np.linspace(-.45, .45, 6)], vers=(0, -1, 0)); lavabo()
        serviette(.80, 1.15, .46, .62, 'serv', 0); serviette(1.40, 1.15, .40, .50, 'serv2', 0)
    x0, x1, y0, y1 = 5.7, 6.7, 4.65, 6.55; ym = (y0+y1)/2   # la douche : le receveur de grès, la faïence, le mélangeur, la pomme, le rideau
    f = lambda e, z: [(x0+e, y0, z), (x0+e, y1, z)]; nappe([[(x0-.04, y, 0) for y in (y1, y0)], [(x0-.04, y, .155) for y in (y1, y0)], [(x0-.032, y, .172) for y in (y1, y0)], [(x0-.015, y, .180) for y in (y1, y0)], [(x0+.045, y, .180) for y in (y1, y0)], [(x0+.060, y, .172) for y in (y1, y0)], [(x0+.068, y, .15) for y in (y1, y0)], [(x0+.080, y, .06) for y in (y1, y0)], [(x0+.12, y, .038) for y in (y1, y0)]], 'email', vers=(-.4, 0, 1))
    xs, ys = np.linspace(x0+.12, x1, 9), np.linspace(y0, y1, 13); nappe([[(x, y, .038-.010*math.exp(-((x-6.2)**2+(y-ym)**2)*9)) for x in xs] for y in ys], 'email', vers=(0, 0, 1)); lathe(6.2, ym, .027, [(.045, 0), (.043, .005), (.030, .003), (0, .003)], 'chrome', 22); [bx(5.9+i*.07, 5.93+i*.07, ym-.55, ym-.18, .036, .042, 'emailC', .003) for i in range(8)]; [bx(5.9+i*.07, 5.93+i*.07, ym+.18, ym+.55, .036, .042, 'emailC', .003) for i in range(8)]
    for q in (((x1-.006, y1, y0), (-1, 0, 0), 'y'), ((y0+.006, x0-.03, x1), (0, 1, 0), 'x'), ((y1-.006, x0-.03, x1), (0, -1, 0), 'x')):   # la faïence, sur les trois murs, sous la lucarne
        (v, a, b), d, ax = q; h = 1.70 if ax == 'y' else 2.05; U = np.linspace(a, b, fi(30, 14)); Z = np.linspace(.04, h, fi(30, 14)); nappe([[((v, u, z) if ax == 'y' else (u, v, z)) for u in U] for z in Z], 'faience', [(u, z) for z in Z for u in U], vers=d); tube([((v, u, h) if ax == 'y' else (u, v, h)) for u in (a, b)], .008, 'emailC', 8)
    with G.at(6.2, y1-.006, 0):
        tournage((-.09, -.045, 1.10), (.09, -.045, 1.10), [(.018, 0), (.021, .1), (.021, .9), (.018, 1)], 'chrome', 16); [(tournage((s*.075, 0, 1.10), (s*.075, -.05, 1.10), [(.030, 0), (.030, .15), (.016, .3), (.016, 1)], 'chrome', 16), croisillon(s*.12, -.045, 1.10)) for s in S2]; tube([(0, -.045, 1.12), (0, -.045, 2.02)], .010, 'chrome', 10); lisr([(0, -.045, 2.02), (0, -.06, 2.14), (0, -.16, 2.19), (0, -.27, 2.15)], .010, 'chrome', 10, 6); tournage((0, -.265, 2.155), (0, -.30, 2.085), [(.012, 0), (.018, .3), (.060, .75), (.064, 1)], 'chrome', 24); [boule(.018*q*math.cos(a), -.302-.010*0+.016*q*math.sin(a), 2.083+.009*q*math.sin(a), .0028, 'noir', nu=5, nv=3) for q in (1, 2, 3) for a in np.arange(q*5)*2*pi/(q*5)]; bx(-.02, .02, -.05, 0, 1.74, 1.77, 'chrome', .005)
        bx(.17, .37, -.115, 0, 1.18, 1.19, 'acier', .003); tube([(.17, -.115, 1.215), (.37, -.115, 1.215)], .003, 'chrome', 6); [tube([(x, -.115, 1.19), (x, -.115, 1.215)], .003, 'chrome', 5) for x in (.17, .37)]; bouteille(.22, -.06, 1.19, .026, .17, 'sham'); bouteille(.29, -.055, 1.19, .024, .14, 'plastV'); galbe(.32, .37, -.09, -.04, 1.19, 1.215, 'savon', .01, .6, 16)
    xt = x0-.02; tube([(xt, y0, 2.05), (xt, y1, 2.05)], .012, 'chrome', 12); [tournage((xt, y, 2.05), (xt, y-s*.012, 2.05), [(.028, 0), (.028, .5), (.018, 1)], 'chrome', 16) for y, s in ((y0, -1), (y1, 1))]; U = np.linspace(0, 1, fi(81, 45)); l = .86   # le rideau, plissé, tiré à moitié
    am = lambda t: .034+.016*t; T_ = np.linspace(0, 1, fi(15, 8)); nappe([[(xt+am(t)*math.sin(u*9*2*pi+.4*math.sin(t*3))+.008*math.sin(u*31+t*2), y0+.04+l*u+.015*math.sin(u*9*4*pi)*t, 2.02-1.80*t+.006*math.cos(u*18*pi)*(t < .01)) for u in U] for t in T_], 'rideauD', [(u*2.2, t*1.8) for t in T_ for u in U], L=.12); [anneau(xt, y0+.04+l*(i+.5)/10, 2.040, .021, .0028, 'chrome', 'x', 14, 5) for i in range(10)]
    tb = 4.9   # le tapis de bain, le tabouret de liège et la corbeille
    nappe([[(tb+u*.24, ym+v*.36, .008+.016*(1-max(abs(u), abs(v))**14)) for u in np.linspace(-1, 1, 13)] for v in np.linspace(-1, 1, 19)], 'serv3', [(u*.24, v*.36) for v in np.linspace(-1, 1, 19) for u in np.linspace(-1, 1, 13)], vers=(0, 0, 1), L=.08)
mt('rideauD', '#9cc6da', .12, .6, tex='lin', ech=.5)
# ================================================================== les toilettes
def toilettes():
    G.objet('wc'); R = Piece(-6., -XC, 1.5, 2.7, H4, 'peint', 'carr'); c = P['wc']; R.t.update(x1=[(c, .75, 0, 2.1)], x0=[(c, .45, 1.75, .45)]); murs(R); corniche_(R, 0, .7); plafond(R); sol(R); porte(R, 'x1', c, .75, amb=False); battant(-1.1, c-.345, H4, .69, pi); lucarne(R, 'x0', c, .45, 1.75, .45); ampoule('wc', -3.5, c); JOUR['wc'] = [(-5.84, -c, H4+1.98, (-4, -c, H4+.6), .38, .38, .35)]
    with G.at(-2.6, -1.6, H4): lavabo(); serviette(.62, 1.15, .34, .46, 'serv3', 0)
    xf = -5.9; W = .497; d = .5   # le coffrage, sa porte à deux battants
    with G.at(xf+d, -c, H4, rz=pi/2):
        bx(-W, W, 0, d, 0, 1.05, 'peint', .003, L=.15); bx(-W, W, -.022, d, 1.05, 1.08, 'boiserie', .010, L=.3)
        for s in S2: a, b = sorted((s*.004, s*(W-.03))); bx(a, b, -.018, 0, .04, 1.01, 'boiserieF', .004, L=.3); panneau(a+.05, b-.05, .09, .96, -.018, 'boiserieF'); tournage((s*.035, -.018, .90), (s*.035, -.046, .90), [(.008, 0), (.006, .4), (.015, .75), (.012, 1)], 'chrome', 14)
        profil([(-W+.002, .012), (W-.002, .012), (W-.002, 1.04), (-W+.002, 1.04)], [(0, 0), (0, .020), (.008, .025), (.020, .022), (.026, .010), (.028, 0)], 'boiserieF', L=.4)
        U = np.linspace(0, 2*pi, fi(48, 26), endpoint=False)   # la cuvette : le pied, la vasque ovale, l'eau, la lunette, l'abattant relevé
        ov = lambda a, b, cy, z, e=1.: np.stack([a*np.cos(U), cy-b*np.sin(U)*np.where(np.sin(U) > 0, 1.08, .92), np.full(len(U), z)], 1); cy = -.29
        nappe(np.array([ov(.125, .165, -.21, 0), ov(.125, .165, -.21, .03), ov(.100, .140, -.20, .07), ov(.088, .125, -.19, .16), ov(.105, .150, -.215, .24), ov(.155, .205, -.26, .32), ov(.182, .235, cy, .375), ov(.186, .240, cy, .395), ov(.180, .234, cy, .404), ov(.140, .192, cy, .404), ov(.130, .180, cy, .39), ov(.115, .160, cy, .33), ov(.080, .110, -.27, .27)])[::-1], 'email', ferme=True, vers=None); nappe(np.array([ov(.108, .150, -.285, .305), ov(.001, .001, -.285, .305)]), 'eau', ferme=True, vers=(0, 0, 1))
        a_ = [.118, .128, .152, .176, .186, .184]; nappe(np.array([ov(.120, .172, cy, .408), ov(.122, .174, cy, .422), ov(.134, .186, cy, .432), ov(.165, .218, cy, .430), ov(.186, .240, cy, .420), ov(.188, .242, cy, .408)]), 'boisB', ferme=True, vers=(0, 0, 1)); [tube([(s*.075, -.055, .425), (s*.11, -.055, .425)], .010, 'chrome', 10) for s in S2]
        with G.at(0, -.045, .43, rx=-pi/2+.13): V = np.array([ov(.150, .190, -.235, .010), ov(.184, .230, -.235, .006), ov(.190, .236, -.235, 0), ov(.184, .230, -.235, -.010), ov(.120, .150, -.235, -.014)]); nappe(V, 'boisB', ferme=True); [G.add(V[i], [np.arange(len(U))[None]], 'boisB') for i in (0, -1)]
        lisr([(0, -.02, .27), (0, .04, .29)], .045, 'email', 14, 3)
        with G.at(-W+.012, -.62, 0, rz=pi/2): lisr([(-.06, -.005, .74), (-.06, -.05, .74), (.06, -.05, .74), (.06, -.005, .74)], .005, 'chrome', 6, 3); tournage((-.052, -.052, .70), (.052, -.052, .70), [(.018, 0), (.052, .001), (.052, .999), (.018, 1)], 'papierT', 24); nappe([[(x, -.1035, .70), (x, -.1045, .60)] for x in (-.052, .052)], 'papierT', vers=(0, -1, 0))   # le papier
        lathe(W-.11, -.18, 0, [(.055, 0), (.060, .01), (.050, .10), (.042, .13), (.046, .135)], 'email', 20); tube([(W-.11, -.18, .10), (W-.10, -.18, .42)], .008, 'emailC', 8); boule(W-.10, -.18, .43, .014, 'emailC')   # la brosse
    # la cage du lapin : le bac, les barreaux, la paille, le biberon, la gamelle, le foin (le lapin vit à part)
    cx, cy, LX, LY, HB, HC = -3.75, -(1.5+E+.24), .76, .44, .13, .44
    with G.at(cx, cy, H4):
        q = lambda e, z: [(-LX/2+e, -LY/2+e, z), (LX/2-e, -LY/2+e, z), (LX/2-e, LY/2-e, z), (-LX/2+e, LY/2-e, z)]; nappe([q(.020, 0), q(.004, .012), q(-.004, HB-.012), q(-.012, HB-.006), q(-.012, HB), q(0, HB), q(.012, .04)], 'bacL', ferme=True, vers='dehors'); nappe([[(x, y, .045+.012*math.sin(x*23)*math.sin(y*31)) for x in np.linspace(-LX/2+.012, LX/2-.012, 15)] for y in np.linspace(-LY/2+.012, LY/2-.012, 9)], 'paille_', vers=(0, 0, 1)); r = np.random.default_rng(7)
        for _ in range(fi(260, 70)): x, y, a = r.uniform(-LX/2+.03, LX/2-.03), r.uniform(-LY/2+.03, LY/2-.03), r.uniform(0, pi); l = r.uniform(.03, .065); tube([(x-l*math.cos(a), y-l*math.sin(a), .054+r.uniform(0, .012)), (x+l*math.cos(a), y+l*math.sin(a), .056+r.uniform(0, .014))], .0016, 'paille_' if r.random() < .6 else 'foin', 3)
        b = lambda *p: tube(p, .0024, 'chrome', 5); nx, ny = 26, 14; [b((-LX/2+i*LX/nx, s*LY/2, HB), (-LX/2+i*LX/nx, s*LY/2, HB+HC)) for i in range(nx+1) for s in S2]; [b((s*LX/2, -LY/2+i*LY/ny, HB), (s*LX/2, -LY/2+i*LY/ny, HB+HC)) for i in range(ny+1) for s in S2]; [b((-LX/2, -LY/2+i*LY/ny, HB+HC), (LX/2, -LY/2+i*LY/ny, HB+HC)) for i in range(ny+1)]
        for z in (HB+.005, HB+HC*.5, HB+HC): P_ = [(-LX/2, -LY/2, z), (LX/2, -LY/2, z), (LX/2, LY/2, z), (-LX/2, LY/2, z), (-LX/2, -LY/2, z)]; [tube([a, c_], .0036, 'chrome', 6) for a, c_ in zip(P_, P_[1:])]
        [bx(s*LX/2-.012, s*LX/2+.012, t*.12-.014, t*.12+.014, HB-.02, HB+.03, 'bacL', .004) for s in S2 for t in S2]; [tube(p, .0032, 'chrome', 6) for p in (((-.03, -.18, HB+HC+.004), (.27, -.18, HB+HC+.004)), ((-.03, .02, HB+HC+.004), (.27, .02, HB+HC+.004)), ((-.03, -.18, HB+HC+.004), (-.03, .02, HB+HC+.004)), ((.27, -.18, HB+HC+.004), (.27, .02, HB+HC+.004)))]; bx(.10, .14, -.195, -.175, HB+HC, HB+HC+.012, 'bacL', .003)
        lathe(-.25, LY/2-.045, HB+.22, [(0, 0), (.026, .008), (.030, .02), (.030, .15), (.024, .165), (.018, .17)], 'verre', 16); lathe(-.25, LY/2-.045, HB+.12, [(.004, 0), (.006, .05), (.030, .065), (.032, .10)], 'plastR', 14); lathe(-.22, -.08, .05, [(.056, 0), (.060, .006), (.054, .034), (.049, .035), (.044, .014), (0, .012)], 'plastR', 24, ferme=False); [boule(-.22+r.normal(0, .018), -.08+r.normal(0, .018), .066+r.uniform(0, .008), .0055, 'granule', (1, 1, .8), 6, 4) for _ in range(fi(60, 20))]
        [lisr([(.30+r.normal(0, .02), LY/2-.05+r.normal(0, .012), HB+.14), (.30+r.normal(0, .045), LY/2-.06+r.normal(0, .02), HB+.24), (.30+r.normal(0, .07), LY/2-.05+r.normal(0, .03), HB+.34+r.uniform(-.04, .04))], .0013, 'foin', 3, 2) for _ in range(fi(70, 25))]; [b((.22+i*.032, LY/2-.10, HB+.12), (.22+i*.032, LY/2-.11, HB+.30)) for i in range(6)]
mt('boisB', '#f6f3ea', .6, .14); mt('papierT', '#f6f1e8', 0, 1); mt('bacL', '#8f9cad', .3, .4); mt('paille_', '#d9c27c', .02, .95); mt('foin', '#a4ae66', .02, .95); mt('granule', '#8c6a3c', 0, 1)
# ================================================================== le premier salon
def salon1():
    G.objet('salon1'); R = Piece(-7., -XC, 4.65, 9., H4, 'peint', 'parq'); R.t.update(x1=[(P['salon'], .9, 0, 2.1)], x0=[(6.8, 1.9, .5, 2.1)]); murs(R); corniche_(R, 2, 1.12); plafond(R); sol(R); porte(R, 'x1', P['salon'], .9, amb=False); fenetre(R, 'x0', 6.8, 1.9, .5, 2.1); ampoule('salon1', -4, 6.8, 1.25); JOUR['salon1'] = [(-7.12, -6.8, H4+1.6, (-4, -6.8, H4+.3), 1.7, 1.95, 1.)]
couloir(); cuisine(); chambres(); salle_de_bain(); toilettes(); salon1()
# ================================================================== la cuisson : chaque pièce seule, d'abord sa lampe, puis le jour de sa fenêtre ; et le reflet de la pièce
CENTRES = dict(couloir=(0, -2.6, 2.1), cuisine=(3.2, -5.2, 2.), ch1=(-3.2, 1.9, 1.4), ch2=(-3.2, 6.1, 1.4), ch3=(3.2, 2.3, 1.4), sdb=(3.9, 5.6, 1.4), wc=(-3.4, -2.1, 2.), salon1=(-4, -6.8, 2.))
CIB = dict(couloir=(.46, .05), cuisine=(.60, .22), ch1=(.52, .24), ch2=(.52, .24), ch3=(.50, .24), sdb=(.60, .10), wc=(.55, .10), salon1=(.46, .22))
PK = os.environ.get('TMPDIR', '/tmp')+'/appart.pkl'; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in G.objs}; print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), 'triangles', round(time.time()-T0), 's', flush=True)
if 'compte' in sys.argv: sys.exit()
seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; RP = pickle.load(open(PK, 'rb')) if os.path.exists(PK) else {}
for n in D0:
    if LEGER: copier(D0[n], RP[n]); continue
    if seul and n not in seul and n in RP: D0[n] = RP[n]; continue
    scene(); o, D = rendre_teintes(lambda: poser(n)); D['U'] = D0[n]['U']; LA = [lampe(p[:3], 60*p[3], CH, .035) for p in LUM[n]]; SU = [surface(q[:3], q[3], q[4], q[5], 90*q[6], JO) for q in JOUR.get(n, [])]
    for nom, l, j in (('L', 1, 0), ('J', 0, 1)):
        for q in LA: q.data.energy = 60*l
        for q, r in zip(SU, JOUR.get(n, [])): q.data.energy = 90*j*r[6]
        fond((1., .80, .57) if l else JO, .02 if l or SU else .3); D[nom] = normer(lisse(D, remplir(D, cuire(o, int(128*Q)))), CIB[n][1-l], D)
    for q in LA: q.data.energy = 60
    for q in SU: q.data.energy = 10
    sc = bpy.context.scene; cam = bpy.data.cameras.new('c'); cam.type = 'PANO'; cam.panorama_type = 'EQUIRECTANGULAR'; oc = bpy.data.objects.new('c', cam); oc.location = CENTRES[n]; oc.rotation_euler = (pi/2, 0, 0); sc.collection.objects.link(oc); sc.camera = oc; sc.render.resolution_x, sc.render.resolution_y = 512, 256; sc.cycles.samples = int(48*Q); sc.cycles.use_denoising = True; sc.render.image_settings.file_format = 'OPEN_EXR'; ex = os.environ.get('TMPDIR', '/tmp')+'/env_ap.exr'; sc.render.filepath = ex
    mb = bpy.data.materials.new('gl'); mb.use_nodes = True; mb.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = (1, .72, .4, 1); mb.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9
    for p in LUM[n]: bpy.ops.mesh.primitive_uv_sphere_add(radius=.06, location=p[:3], segments=16, ring_count=8); s = bpy.context.object; s.data.materials.append(mb); s.visible_shadow = s.visible_diffuse = False
    bpy.ops.render.render(write_still=True); e = bpy.data.images.load(ex); A = np.empty(512*256*4, 'f4'); e.pixels.foreach_get(A); A = A.reshape(256, 512, 4)[..., :3]; A *= .30/max(np.median(A), 1e-4); from PIL import Image; os.makedirs(OUT, exist_ok=True); Image.fromarray(enc(A)[::-1]).save(f'{OUT}/reflet_{n}.webp', quality=86, method=6)
    D0[n] = D; print(n, len(D['V']), 'L', D['L'].mean(0).round(2), 'J', D['J'].mean(0).round(2), round(time.time()-T0), flush=True)
if not LEGER: pickle.dump(D0, open(PK, 'wb'))
GAIN = dict(couloir=.62, cuisine=.64, ch1=.62, ch2=.62, ch3=.64, sdb=.64, wc=.64, salon1=.70); D0 = {n: accorder(dict(D0[n]), list(MAT), GAIN[n]) for n in D0}
ex = dict(lumieres={n: [[p[0], p[2], -p[1]] for p in L] for n, L in LUM.items()}, centres={n: [c[0], c[2], -c[1]] for n, c in CENTRES.items()}); f = f"{OUT}/pieces{'-l' if LEGER else ''}.bin"; ecrire(f, D0, ex); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-T0), 's')

# Les deux chiens de « Bella Notte » : modelés dans la glaise, la toison mèche par mèche, puis un squelette (24 os) pour qu'ils marchent, s'assoient, mangent et clignent des yeux.   chiens.py <sortie> belle|clochard [leger]
import sys, os, math, json, struct, gzip; import numpy as np; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); from glaise import Glaise, reduire
OUT, QUI = sys.argv[1:3]; LG = 'leger' in sys.argv; M_ = QUI == 'clochard'; R = np.random.default_rng(5+M_); fi = lambda a, b: b if LG else a; A3 = lambda *v: np.array(v, float); os.makedirs(OUT, exist_ok=True)
# y en haut, z vers l'avant ; les articulations
OS = [('H', -1, (0, .38, -.17)), ('S', 0, (0, .39, -.02)), ('C', 1, (0, .385, .11)), ('N', 2, (0, .43, .185)), ('T', 3, (0, .565, .270)), ('J', 4, (0, .553, .315)), ('OG', 4, (.050, .628, .268)), ('OD', 4, (-.050, .628, .268)), ('Q1', 0, (0, .415, -.240)), ('Q2', 8, (0, .47, -.31))]
for s in (1, -1): k = len(OS); OS += [('A1', 2, (s*.062, .37, .125)), ('A2', k, (s*.064, .245, .098)), ('A3', k+1, (s*.064, .095, .125))]
for s in (1, -1): k = len(OS); OS += [('P1', 0, (s*.062, .35, -.165)), ('P2', k, (s*.076, .235, -.115)), ('P3', k+1, (s*.070, .120, -.245))]
OEIL = A3(.0325, .614, .3235) if not M_ else A3(.0310, .617, .3275); OS += [('PG', 4, tuple(OEIL)), ('PD', 4, tuple(OEIL*[-1, 1, 1]))]
SEG = {0: ((0, .385, -.20), (0, .385, -.09), .070), 1: ((0, .38, -.07), (0, .38, .04), .072), 2: ((0, .375, .06), (0, .375, .16), .080), 3: ((0, .44, .175), (0, .54, .255), .050), 4: ((0, .60, .275), (0, .575, .40), .045), 5: ((0, .546, .335), (0, .538, .41), .010)}
for b, s in ((10, 1), (13, -1)): SEG[b] = ((s*.062, .35, .125), (s*.064, .255, .10), .034); SEG[b+1] = ((s*.064, .235, .10), (s*.064, .11, .122), .022); SEG[b+2] = ((s*.064, .08, .127), (s*.064, .02, .15), .024)
for b, s in ((16, 1), (19, -1)): SEG[b] = ((s*.064, .335, -.16), (s*.074, .25, -.122), .044); SEG[b+1] = ((s*.076, .225, -.12), (s*.071, .135, -.235), .022); SEG[b+2] = ((s*.070, .105, -.245), (s*.070, .02, -.215), .020)
def dseg(P, a, b): a, b = A3(*a), A3(*b); u = b-a; t = np.clip((P-a) @ u/(u @ u), 0, 1); return np.linalg.norm(P-a-t[:, None]*u, axis=1)
def poids(P, perm):   # chaque os tire à lui ce qui est près de lui
    W = np.zeros((len(P), len(OS)))
    for b in perm: a, c, r = SEG[b]; W[:, b] = 1/(np.maximum(dseg(P, a, c)-r, 0)+.010)**4
    for b, s in ((10, 1), (11, 1), (12, 1), (13, -1), (14, -1), (15, -1), (16, 1), (17, 1), (18, 1), (19, -1), (20, -1), (21, -1)):
        if b in perm: W[:, b] *= np.clip(P[:, 0]*s/.03+.35, 0, 1)
    if 5 in perm: g = P[:, 2] > .315; bas = np.clip((.5525-P[:, 1])/.003, 0, 1)*np.clip((P[:, 2]-.312)/.02, 0, 1); W[:, 5] = 0; W /= W.sum(1, keepdims=True); W = W*(1-bas[:, None]); W[:, 5] += bas
    return W/W.sum(1, keepdims=True)
PAS = fi(.0024, .0042); g = Glaise((-.13, -.01, -.33), (.13, .74, .47), PAS); e, c, S2 = g.ell, g.cone, (1, -1)
# le corps
e((0, .375, .07), (.074, .096, .135), .03); e((0, .372, -.06), (.062, .074, .13), .05); e((0, .385, -.165), (.068, .076, .082), .05); e((0, .348, .160), (.052, .068, .058), .04); c((0, .395, .12), (0, .560, .258), .064, .046, .05)
for s in S2:
    e((s*.050, .365, .125), (.034, .070, .050), .03); c((s*.060, .35, .125), (s*.064, .245, .098), .036, .024, .03); c((s*.064, .245, .098), (s*.064, .10, .125), .023, .0175, .015); c((s*.064, .10, .125), (s*.064, .035, .130), .018, .020, .012); e((s*.064, .020, .146), (.026, .020, .034), .012)
    for i in (-1.5, -.5, .5, 1.5): e((s*.064+i*.0105, .016, .172-abs(i)*.004), (.0085, .013, .016), .006); g.ell((s*.064+i*.0105, .010, .190-abs(i)*.004), (.003, .003, .006), .003)
    e((s*.052, .345, -.160), (.040, .075, .066), .03); c((s*.064, .33, -.155), (s*.076, .235, -.118), .046, .028, .03); c((s*.076, .235, -.118), (s*.070, .125, -.240), .027, .0165, .018); c((s*.070, .125, -.243), (s*.070, .035, -.225), .0170, .019, .012); e((s*.070, .020, -.205), (.025, .020, .035), .012); e((s*.070, .128, -.252), (.012, .014, .012), .012)
    for i in (-1.5, -.5, .5, 1.5): e((s*.070+i*.0100, .016, -.178-abs(i)*.004), (.0082, .013, .016), .006)
# la tête : le crâne, le stop, les joues, l'arcade, le museau, les babines, la truffe
lo = .018 if M_ else 0.; e((0, .610, .272), (.060, .056, .068), .03); [e((s*.034, .588, .300), (.031, .032, .040), .025) for s in S2]; [e((s*.022, .640, .316), (.022, .013, .022), .018) for s in S2]
c((0, .582, .325), (0, .574, .398+lo), .032, .0265, .024); [e((s*.0135, .566, .388+lo), (.0165, .0175, .034), .012) for s in S2]; e((0, .591, .395+lo), (.012, .009, .030), .012); c((0, .546, .315), (0, .5395, .392+lo), .020, .0125, .012)
g.meche([(0, .553, .432+lo), (0, .5525, .400+lo), (0, .5525, .360)], .0022, .003, 6, True, (1, .9)); [g.meche([(0, .5525, .425+lo), (s*.016, .552, .412+lo), (s*.027, .5525, .380), (s*.032, .557, .348)], [.0026, .0026, .0024, .0014], .003, 7, True) for s in S2]; e((0, .5525, .395+lo), (.020, .0024, .030), .003, True)
[e((s*.0335, .614, .342), (.0195, .0178, .015), .008, True) for s in S2]; [g.meche([(s*.014, .604, .347), (s*.030, .5955, .347), (s*.049, .606, .331)], .0034, .006, 7) for s in S2]
e((0, .585, .425+lo), (.0150, .0115, .0115), .004); [e((s*.0070, .5845, .4355+lo), (.0030, .0024, .0045), .003, True) for s in S2]; [e((s*.0125, .5835, .432+lo), (.0014, .0014, .006), .002, True) for s in S2]; g.meche([(0, .578, .4365+lo), (0, .566, .430+lo)], .0009, .002, 4, True)
def coiffe(P):   # le sens du poil
    D = np.tile(A3(0, -.55, -.85), (len(P), 1)); j = P[:, 1] < .27; D[j] = (0, -1, -.25); po = (P[:, 2] > .10) & (P[:, 1] < .50) & (P[:, 1] > .27); D[po] = (0, -1, -.25); t = np.clip((P[:, 1]-.50)/.05, 0, 1)*(P[:, 2] > .19); h = P-A3(0, .590, .440); h[:, 1] *= .8; h /= np.linalg.norm(h, axis=1, keepdims=True)+1e-9; v = D*(1-t[:, None])+h*t[:, None]; return v/np.linalg.norm(v, axis=1, keepdims=True)
def normales(V, F): t = F if F.shape[1] == 3 else np.concatenate([F[:, :3], F[:, [0, 2, 3]]]); n = np.cross(V[t[:, 1]]-V[t[:, 0]], V[t[:, 2]]-V[t[:, 0]]); N = np.zeros_like(V); [np.add.at(N, t[:, i], n) for i in range(3)]; return N/(np.linalg.norm(N, axis=1, keepdims=True)+1e-12)
def tang(N, D): D = D-(D*N).sum(1, keepdims=True)*N; return D/(np.linalg.norm(D, axis=1, keepdims=True)+1e-9)
VB, FB = g.peau(1); NB = normales(VB, FB); DB = tang(NB, coiffe(VB)); vis = lambda P: (P[:, 2] > .325) & (P[:, 1] > .525)
def longueur(P):   # la longueur des mèches, partie par partie
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; ptr = np.clip((.33-y)/.03, 0, 1)*(y > .27)*(z < .12); poit = np.clip((z-.13)/.03, 0, 1)*np.clip((.50-y)/.04, 0, 1)*(y > .27); arr = np.where(z > 0, np.clip((.115-z)/.02, 0, 1), np.clip((-.13-z)/.04, 0, 1))*(y < .30)*(y > .05)
    L = .030*ptr+.036*poit+.028*arr if not M_ else .024+.016*ptr+.020*poit+.012*arr; t = (y > .53)*(z > .20); L = np.where(t, .006*(z < .30) if not M_ else .020*(z < .30)+.012*(z >= .30), L); L = np.where(vis(P)*(y > .56) if M_ else vis(P), 0, L); return np.where(y < .035, 0, L)
LB = longueur(VB); ok = np.nonzero(LB > .010)[0]; pr = LB[ok]/LB[ok].sum()
for i in R.choice(ok, fi(1500, 420) if M_ else fi(720, 220), p=pr):
    p, n, d, l = VB[i], NB[i], DB[i]+R.normal(0, .16, 3), LB[i]*R.uniform(.8, 1.35); a = R.uniform(.5, 1); g.meche([p-n*.004, p+d*l*.45+n*(.0045 if M_ else .003)*a, p+d*l+n*.0015+A3(0, -.12*l, 0)], [.0062*a+PAS*.6, .0052*a+PAS*.5, .0012+PAS*.15], .0035, 4)
if M_:   # les moustaches, la barbiche, les sourcils en bataille, l'épi
    for i in range(fi(90, 40)): s = R.choice(S2); u = R.random(); p = A3(s*(.012+.016*u), .566-.010*R.random(), .425+lo-.075*u); q = p+A3(s*(.010+.016*u), -.022-.014*R.random(), .004-.022*u); g.meche([p, (p+q)/2+A3(s*.006, .004, .002), q], [.0046, .0040, .0012], .003, 4)
    for i in range(fi(60, 26)): u = R.uniform(-1, 1); p = A3(.013*u, .541, .400+lo-R.uniform(0, .045)); g.meche([p, p+A3(.004*u, -.018, .006), p+A3(.008*u, -.036-.012*R.random(), .001)], [.0048, .0040, .0011], .003, 4)
    for i in range(fi(46, 22)): s = R.choice(S2); u = R.random(); p = A3(s*(.014+.030*u), .634+.006*math.sin(u*3), .338-.012*u); q = p+A3(s*(.004+.014*u), .005-.012*u, .021-.006*u); g.meche([p-A3(0, .001, .005), (p+q)/2+A3(0, .006, 0), q], [.0042, .0038, .0011], .003, 4)
    for i in range(fi(60, 26)): u = R.uniform(-1, 1); p = A3(.030*u, .660-.008*u*u, .275+R.uniform(-.03, .03)); g.meche([p, p+A3(.008*u, .018, .012), p+A3(.018*u+R.normal(0, .006), .026+.012*R.random(), .030)], [.0052, .0044, .0012], .003, 4)
PV, PF, PC, PL, PK, PW, PD = [], [], [], [], [], [], []
def met(V, F, C, L, K, W, D=None, N=None):
    n = sum(map(len, PV)); F = np.asarray(F); F = F if F.shape[1] == 3 else np.concatenate([F[:, :3], F[:, [0, 2, 3]]]); PV.append(np.asarray(V, float)); PF.append(F+n); m = len(V); f = lambda a, d: np.broadcast_to(np.asarray(a, float), (m, d)) if np.ndim(a) < 2 else a
    PC.append(f(C, 3)); PL.append(np.broadcast_to(np.asarray(L, float), (m,))); PK.append(np.full(m, K)); PW.append(W); PD.append(D if D is not None else np.zeros((m, 3)))
un = lambda n, b: np.eye(len(OS))[np.full(n, b)]
TB = R.random((64, 64, 64)); 
def bru(P): i = np.floor(P).astype(int); f = P-i; f = f*f*(3-2*f); a = lambda x, y, z: TB[(i[:, 0]+x) % 64, (i[:, 1]+y) % 64, (i[:, 2]+z) % 64]; m = lambda u, v, t: u+(v-u)*t; return m(m(m(a(0, 0, 0), a(1, 0, 0), f[:, 0]), m(a(0, 1, 0), a(1, 1, 0), f[:, 0]), f[:, 1]), m(m(a(0, 0, 1), a(1, 0, 1), f[:, 0]), m(a(0, 1, 1), a(1, 1, 1), f[:, 0]), f[:, 1]), f[:, 2])
def robe(P):   # les couleurs de la robe
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; b = bru(P*38)*.5+bru(P*90)*.5-.5; li = lambda a, c, v: np.clip((v-a)/(c-a), 0, 1); mel = lambda A, B, t: A*(1-t[:, None])+B*t[:, None]; o = lambda *v: np.tile(A3(*v), (len(P), 1))
    if M_: C = mel(o(.52, .51, .53), o(.27, .27, .30), li(.37, .46, y+b*.10)*(z < .22)); clair = np.maximum.reduce([li(.40, .33, y+b*.06)*li(.10, .16, z), li(.10, .05, y+b*.05), li(.335, .30, y+b*.05)*li(.060, .045, x)*(np.abs(z) < .15)*(y > .26)*.8]); C = mel(C, o(.80, .78, .75), clair); t = y > .50; C[t] = mel(C, mel(o(.44, .43, .46), o(.30, .30, .33), li(.63, .66, y)), li(.50, .54, y))[t]; C = mel(C, o(.84, .82, .78), np.maximum(li(.345, .385, z+b*.03)*(y > .50), np.exp(-((x-.030)/.018)**2-((y-.640)/.010)**2)*(z > .325)))
    else: C = mel(o(.80, .53, .27), o(.66, .39, .17), li(.40, .46, y+b*.08)*(z < .2)); clair = np.maximum.reduce([li(.44, .36, y+b*.06)*li(.10, .165, z), li(.115, .06, y+b*.05), li(.335, .30, y+b*.05)*li(.060, .045, x)*(np.abs(z) < .15)*(y > .26)]); C = mel(C, o(.95, .85, .68), clair); C = mel(C, o(.96, .87, .71), np.maximum(li(.350, .392, z+b*.03)*(y > .50), np.exp(-(x/.011)**2)*(z > .25)*(y > .60)*.85))
    return np.clip(C*(1+b[:, None]*.30), 0, 1)
V, F = g.peau(1); V, F = reduire(V, F, fi(34000, 11000)); N = normales(V, F); C = robe(V); L = np.where(vis(V), .0045, .013) if not M_ else np.where(vis(V)*(V[:, 1] > .57), .0060, .020); L = np.where((V[:, 1] < .24) & (V[:, 1] > .0), L*.62, L); L *= np.clip(V[:, 1]/.03, .12, 1); L *= 1-(0 if M_ else .50)*np.clip((V[:, 1]-.52)/.04, 0, 1)*np.clip((V[:, 2]-.20)/.05, 0, 1); L *= 1-.45*np.exp(-((V[:, 1]-.5525)/.010)**2)*(V[:, 2] > .34); dc = np.abs((V-A3(0, .480, .192)) @ (A3(0, .160, .138)/.2113)); L *= 1 if M_ else np.clip((dc-.008)/.022, .06, 1)
K = np.zeros(len(V)); tru = (((V-A3(0, .585, .426+lo))/A3(.0170, .0135, .0150))**2).sum(1) < 1.; ch = N[:, 1]*0+(np.abs(V[:, 1]-.5525) < .0042)*(V[:, 2] > .345)*(np.abs(N[:, 1]) > .55); oe = np.min([np.linalg.norm(V-OEIL*[s, 1, 1], axis=1) for s in S2], 0); L = np.where(tru | (ch > 0), 0, L*np.clip((oe-.0190)/.012, .0, 1)); C[tru] = (.075, .055, .055); C[ch > 0] = (.20, .09, .09); bord = np.clip((.0218-oe)/.003, 0, 1)[:, None]; C = C*(1-bord)+A3(.09, .05, .04)*bord; gr = (V[:, 1] < .016) & (np.abs(V[:, 2]) > .185-.02*(V[:, 2] < 0)); C[gr] = (.10, .08, .08)
met(V, F, C, L, 0, poids(V, range(22) if False else [0, 1, 2, 3, 4, 5]+list(range(10, 22))), tang(N, coiffe(V)))
PK[-1][tru] = 1
# les oreilles : longues et ondulées chez elle, courtes et cassées chez lui
for s, b in ((1, 6), (-1, 7)):
    q = Glaise((-.16, .38, .18), (.16, .76, .38), PAS); X = lambda *v: A3(v[0]*s, v[1], v[2])
    if M_:
        q.meche([X(.034, .645, .262), X(.047, .688, .262), X(.060, .706, .276), X(.074, .690, .300), X(.078, .664, .314)], [.017, .019, .018, .016, .008], .012, 7, False, (0, .55))
        for i in range(fi(90, 40)): u = R.random(); p = X(.044+.030*u+R.normal(0, .005), .700-.030*u*u+R.normal(0, .008), .262+.044*u+R.normal(0, .009)); q.meche([p, p+X(.010, -.010, .008), p+X(.012, -.030-.012*R.random(), .012)], [.0052, .0044, .0012], .004, 4)
    else:
        q.meche([X(.044, .634, .262), X(.068, .622, .264), X(.084, .575, .272), X(.089, .520, .282), X(.086, .470, .290)], [.013, .022, .031, .036, .026], .012, 8, False, (0, .30))
        for i in range(fi(170, 60)): u = R.random(); w = R.uniform(-1, 1); p = X(.066+.024*min(1, u*1.6)+.006, .618-.120*u, .270+.016*u+w*(.014+.018*u)); l = R.uniform(.045, .080); f = R.uniform(0, 6); q.meche([p, p+X(.006+.003*math.sin(f), -l*.35, w*.004), p+X(.003, -l*.7, w*.008+.004*math.sin(f+2)), p+X(.000, -l, w*.007)], [.0058, .0056, .0046, .0012], .0035, 4, False, (0, .7))
    v, f_ = q.peau(1); v, f_ = reduire(v, f_, fi(11000, 3400)); n = normales(v, f_); t = np.clip((np.abs(v[:, 0])-.042)/.020, 0, 1) if not M_ else np.clip((v[:, 1]-.648)/.022, 0, 1); W = un(len(v), 4)*(1-t[:, None])+un(len(v), b)*t[:, None]; cl = np.tile(A3(.31, .30, .33) if M_ else A3(.52, .29, .12), (len(v), 1))*(1+(bru(v*60)-.5)[:, None]*.4); met(v, f_, cl, .014 if M_ else .011, 0, W, tang(n, np.tile(A3(0, -1, .15), (len(v), 1))))
# la queue
q = Glaise((-.10, .30, -.52), (.10, .74, -.18), PAS); Tq = [(0, .400, -.215), (0, .425, -.262), (0, .475, -.312), (0, .540, -.340), (0, .600, -.335)]; q.meche(Tq, [.021, .017, .014, .011, .004], .01, 7); To = np.array(Tq)
for i in range(fi(150, 60)): u = R.random()*3.9; j = int(u); p = To[j]+(To[j+1]-To[j])*(u-j); d = To[j+1]-To[j]; d /= np.linalg.norm(d); l = R.uniform(.035, .065)*(1 if u > .8 else .6); a = R.normal(0, .6); v = A3(math.sin(a)*.5, -.45, -.65)+d*.75; q.meche([p, p+v*l*.5+A3(0, .004, 0), p+v*l], [.0068, .0056, .0012], .004, 4)
v, f_ = q.peau(1); v, f_ = reduire(v, f_, fi(8000, 2600)); n = normales(v, f_); t = np.clip((v[:, 1]-.43)/.06, 0, 1)[:, None]; h_ = np.clip((v[:, 2]+.262)/.03, 0, 1)[:, None]; W = (un(len(v), 8)*(1-t)+un(len(v), 9)*t)*(1-h_)+un(len(v), 0)*h_; met(v, f_, np.tile(A3(.40, .40, .43) if M_ else A3(.80, .54, .29), (len(v), 1))*(1+(bru(v*60)-.5)[:, None]*.4), .015, 0, W, tang(n, np.tile(A3(0, .4, -.7), (len(v), 1))))
# les yeux (le pôle regarde devant), les paupières, les cils
def sphere(ce, r, nu, nv, v0=0, v1=math.pi): U = np.arange(nu)*2*math.pi/nu; T = np.linspace(v0, v1, nv); P = np.stack([np.sin(T)[:, None]*np.cos(U), np.sin(T)[:, None]*np.sin(U), np.cos(T)[:, None]*np.ones(nu)], -1).reshape(-1, 3); j, i = np.mgrid[0:nv-1, 0:nu]; j, i = j.ravel(), i.ravel(); k = (i+1) % nu; return P*r+ce, np.stack([j*nu+i, (j+1)*nu+i, (j+1)*nu+k, j*nu+k], 1), np.repeat(T, nu)
for s, b in ((1, 22), (-1, 23)):
    o = OEIL*[s, 1, 1]; a = s*.20; Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); P, f_, T = sphere(A3(0, 0, 0), .0176, fi(28, 18), fi(26, 16)); P[:, 2] += .0011*np.exp(-(T/.45)**2); ir = A3(.42, .23, .08) if not M_ else A3(.36, .22, .09); C = np.where((T < .30)[:, None], A3(.008, .006, .006), np.where((T < .74)[:, None], ir*(.55+.9*np.clip((T-.3)/.44, 0, 1))[:, None], np.where((T < .82)[:, None], A3(.03, .02, .015), A3(.86, .82, .76)))); met(P @ Ry.T+o, f_, C, 0, 2, un(len(P), 4))
    nu, nv = fi(26, 16), fi(18, 11); U = np.linspace(-.12, math.pi+.12, nu); T = np.linspace(.0, 1.0, nv); L_, f_ = [], []
    for q_, r in ((0, .0186), (1, .0194)):
        for t in T: ph = t*2.7; L_.append(np.stack([np.cos(U), np.full(nu, math.sin(ph))*np.sin(np.clip(U, 0, math.pi))+0, np.cos(ph)*np.sin(np.clip(U, 0, math.pi))], 1)*r)
    L_ = np.concatenate(L_); id_ = lambda q_, j, i: (q_*nv+j)*nu+i
    for j in range(nv-1):
        for i in range(nu-1): f_ += [(id_(1, j, i), id_(1, j, i+1), id_(1, j+1, i+1), id_(1, j+1, i)), (id_(0, j, i+1), id_(0, j, i), id_(0, j+1, i), id_(0, j+1, i+1))]
    f_ += [(id_(0, 0, i), id_(0, 0, i+1), id_(1, 0, i+1), id_(1, 0, i)) for i in range(nu-1)]; c0 = A3(.62, .37, .17) if not M_ else A3(.34, .33, .36); j_ = np.tile(np.repeat(np.arange(nv), nu), 2); C = np.where((j_ < 1)[:, None], A3(.07, .04, .03), c0); a0 = .62; Rx = np.array([[1, 0, 0], [0, math.cos(a0), math.sin(a0)], [0, -math.sin(a0), math.cos(a0)]]); met(L_ @ Rx.T+o, f_, C, .0012, 0, un(len(L_), b), np.tile(A3(0, .8, -.5), (len(L_), 1)))
    if not M_:   # ses longs cils
        for i in range(9): u = .55+.24*i; u = u if s > 0 else math.pi-u; u = math.pi-u; p = A3(math.cos(u), 0, math.sin(u))*.0191; d = A3(math.cos(u)*.8, .50, math.sin(u)); n_ = 5; Q = [p+d*l*.0100+A3(0, l*l*.0055, 0) for l in np.linspace(0, 1, n_)]; r_ = np.linspace(.00055, .00012, n_); Pq = np.concatenate([[q_+A3(math.cos(a), math.sin(a), 0)*r for a in (0, 2.1, 4.2)] for q_, r in zip(Q, r_)]); met(Pq @ Rx.T+o, [(j*3+i_, j*3+(i_+1) % 3, (j+1)*3+(i_+1) % 3, (j+1)*3+i_) for j in range(n_-1) for i_ in range(3)], A3(.03, .02, .02), 0, 3, un(len(Pq), b))
if not M_:   # son collier de cuir bleu, sa boucle, sa médaille d'or
    dn = A3(0, .160, .138); dn /= np.linalg.norm(dn); o = A3(0, .480, .192); ex = A3(1, 0, 0); ey = np.cross(dn, ex); na = fi(64, 32); pr_ = [(.0560, -.0085), (.0600, -.0085), (.0612, -.0055), (.0612, .0055), (.0600, .0085), (.0560, .0085)]; U = np.arange(na)*2*math.pi/na; P = np.concatenate([o+dn*h+(np.cos(U)[:, None]*ex*1.02+np.sin(U)[:, None]*ey*1.04)*(r+.0062) for r, h in pr_]); met(P, [(j*na+i, j*na+(i+1) % na, (j+1)*na+(i+1) % na, (j+1)*na+i) for j in range(5) for i in range(na)], A3(.06, .20, .62), 0, 3, un(len(P), 3))
    av = ey if ey[2] > 0 else -ey; m = o+av*.0735-A3(0, .016, 0); T_ = [(.0002, .0022), (.0100, .0022), (.0112, .0030), (.0125, .0022), (.0125, -.0022), (.0002, -.0022)]; n_ = av*.96+A3(0, .28, 0); n_ /= np.linalg.norm(n_); f2 = np.cross(n_, ex); U = np.arange(28)*2*math.pi/28; P = np.concatenate([m+n_*h+(np.cos(U)[:, None]*ex+np.sin(U)[:, None]*f2)*r for r, h in T_]); met(P, [(j*28+i, j*28+(i+1) % 28, (j+1)*28+(i+1) % 28, (j+1)*28+i) for j in range(5) for i in range(28)], A3(.92, .66, .18), 0, 4, un(len(P), 3))
V = np.concatenate(PV); T = np.concatenate(PF); N = normales(V, T); C, L, K, W, D = map(np.concatenate, (PC, PL, PK, PW, PD)); io = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, io, 1); w = w/w.sum(1, keepdims=True); mn, ex_ = V.min(0), np.ptp(V, axis=0); B = bytearray(); H = dict(n=len(V), i=int(T.size), p0=mn.tolist(), pe=ex_.tolist(), lm=.03, os=[[a, b, [round(x, 5) for x in p]] for a, b, p in OS])
for k, a in (('pos', (np.c_[(V-mn)/ex_, np.zeros(len(V))]*65535+.5).astype('<u2')), ('nor', np.round(np.c_[N, np.zeros(len(V))]*127).astype('i1')), ('sens', np.round(np.c_[D, np.zeros(len(V))]*127).astype('i1')), ('col', (np.c_[np.clip(C, 0, 1), np.clip(L/.03, 0, 1)]*255+.5).astype('u1')), ('os_', io.astype('u1')), ('pds', (w*255+.5).astype('u1')), ('gen', np.c_[K, K, K, K].astype('u1')), ('idx', T.astype('<u4').ravel())): B += b'\0'*(-len(B) % 4); H[k] = len(B); B += a.tobytes()
j = json.dumps(H).encode(); j += b' '*(-len(j) % 4); f = f"{OUT}/{QUI}{'-l' if LG else ''}.bin"; open(f, 'wb').write(gzip.compress(struct.pack('<I', len(j))+j+bytes(B), 9, mtime=0)); print(QUI, len(V), 'sommets', len(T), 'triangles', os.path.getsize(f)//1024, 'Ko')

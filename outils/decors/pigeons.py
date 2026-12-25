# Les pigeons de Paris, ceux de tous les jours : corps, tête, ailes repliées, ailes ouvertes, en quatre morceaux légers (la même anatomie que Victor)
#   python pigeons.py <fichier.bin>     Repère du jeu : y en haut, z vers l'avant ; les pivots : tête (0, .2, .05), ailes (±.06, .19, .04)
import sys, struct, json, numpy as np, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glaise import Glaise, reduire
A3 = lambda *v: np.array(v, float); R = np.random.default_rng(3); li = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1)); mel = lambda A, B, t: A*(1-np.reshape(t, (-1, 1)))+B*np.reshape(t, (-1, 1))
def normales(V, F): n = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); N = np.zeros_like(V); [np.add.at(N, F[:, i], n) for i in range(3)]; return N/(np.linalg.norm(N, axis=1, keepdims=True)+1e-12)
def plumage(P, N):
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; C = np.tile(A3(.56, .595, .65), (len(P), 1)); C = mel(C, A3(.46, .49, .56), li(-.01, .05, z)*li(.13, .17, y)); C = mel(C, A3(.86, .87, .89), li(-.055, -.080, z)*li(.125, .145, y))
    ang = .5+.5*np.sin(np.arctan2(P[:, 0], z-.05)*3+y*60); C = mel(C, mel(np.tile(A3(.08, .36, .24), (len(P), 1)), A3(.40, .18, .42), ang*li(.27, .215, y)), li(.195, .225, y)*li(.300, .288, y)); C = mel(C, A3(.33, .37, .44), li(.292, .304, y)); return C*(.70+.30*np.clip(N[:, 1]*.9+.75, 0, 1))[:, None]
def nettoie(g, n): V, F = g.peau(2); return reduire(V, F, n)
P = {}
def met(nom, V, F, C, o=(0, 0, 0), N=None): P.setdefault(nom, []).append((np.asarray(V, float)-A3(*o), np.asarray(F, int), np.asarray(C, float), normales(np.asarray(V, float), np.asarray(F, int)) if N is None else N))
def tige(nom, a, b, r0, r1, c, o=(0, 0, 0), n=5):
    a, b = A3(*a), A3(*b); d = (b-a)/np.linalg.norm(b-a); u = np.cross(d, A3(0, 0, 1) if abs(d[2]) < .8 else A3(1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u); T = np.linspace(0, 2*np.pi, n, endpoint=False); Q = np.array([p+(u*np.cos(t)+v*np.sin(t))*r for p, r in ((a, r0), (b, r1)) for t in T])
    met(nom, Q, [f for i in range(n) for f in ((i, (i+1) % n, n+(i+1) % n), (i, n+(i+1) % n, n+i))], np.tile(A3(*c), (2*n, 1)), o)
def plume(nom, p, d, n, l, w, col, o, bout=None):
    d = d/np.linalg.norm(d); t = np.cross(n, d); t /= np.linalg.norm(t); V = np.array([p-t*w*.5, p+t*w*.5, p+d*l*.55+t*w, p+d*l*.55-t*w, p+d*l*.93+t*w*.62, p+d*l*.93-t*w*.62, p+d*l]); c = np.tile(col, (7, 1)); c[4:] = bout if bout is not None else col*.9
    F = [(0, 1, 2), (0, 2, 3), (3, 2, 4), (3, 4, 5), (5, 4, 6)]; N = np.tile(n/np.linalg.norm(n), (7, 1))+t*np.array([-.3, .3, .35, -.35, .3, -.3, 0])[:, None]; met(nom, V, F, c, o, N/np.linalg.norm(N, axis=1, keepdims=True))
g = Glaise((-.11, .05, -.15), (.11, .30, .15), .0034); g.cone((0, .128, -.082), (0, .172, .020), .042, .074, .04); g.ell((0, .182, .040), (.073, .078, .070), .04); g.cone((0, .200, .046), (0, .232, .052), .058, .044, .03); [g.ell((s*.034, .108, -.004), (.024, .032, .028), .02) for s in (1, -1)]
V, F = nettoie(g, 760); met('corps', V, F, plumage(V, normales(V, F)))
for i in range(7): f = (i-3)/3; plume('corps', A3(f*.014, .126-.003*abs(f), -.090), A3(f*.16, -.20, -1), A3(f*.25, 1, -.15), .150-.010*f*f, .017, A3(.42, .45, .51), (0, 0, 0), A3(.07, .07, .08))
for s in (1, -1):
    tige('corps', (s*.034, .100, -.004), (s*.037, .014, .002), .0068, .0046, (.78, .30, .28))
    for a, l in ((-.5, .034), (0, .040), (.5, .034), (np.pi, .020)): tige('corps', (s*.037, .010, .002), (s*.037+np.sin(a)*l, .003, .002+np.cos(a)*l), .0048, .0022, (.74, .28, .27), n=4)
OT = (0, .2, .05); g = Glaise((-.07, .17, -.02), (.07, .375, .14), .0026); g.cone((0, .205, .046), (0, .292, .056), .054, .034, .02); g.ell((0, .326, .064), (.0335, .0330, .0385), .015)
V, F = nettoie(g, 520); met('tete', V, F, plumage(V, normales(V, F)), OT); tige('tete', (0, .3190, .096), (0, .3110, .124), .0082, .0020, (.17, .16, .17), OT, 6); 
def bille(nom, c, r, col, o):
    V = [A3(*c)+A3(np.cos(a)*np.cos(b), np.sin(b), np.sin(a)*np.cos(b))*r for b in np.linspace(-1.3, 1.3, 5) for a in np.linspace(0, 2*np.pi, 8, endpoint=False)]; V = np.array(V); F = [f for j in range(4) for i in range(8) for f in ((j*8+i, (j+1)*8+i, (j+1)*8+(i+1) % 8), (j*8+i, (j+1)*8+(i+1) % 8, j*8+(i+1) % 8))]; met(nom, V, F, np.tile(A3(*col), (len(V), 1)) if not callable(col) else col(V), o)
bille('tete', (0, .3265, .0985), .0072, (.86, .84, .82), OT)
for s in (1, -1): bille('tete', (s*.0262, .3345, .0800), .0078, lambda V, s=s: np.where((np.linalg.norm(V-A3(s*.0335, .3350, .0828), axis=1) < .0052)[:, None], A3(.02, .01, .01), A3(.92, .42, .08)), OT)
GR = A3(.62, .655, .71)
for s, q in ((-1, 'G'), (1, 'D')):
    o = (s*.06, .19, .04); a = A3(-s*.16, -.38, -.91); a /= np.linalg.norm(a); b = A3(s*.10, .92, -.38); b = b-(b @ a)*a; b /= np.linalg.norm(b); n0 = np.cross(a, b); n0 = n0 if n0[0]*s > 0 else -n0; c0 = A3(s*.0605, .168, -.028)   # l'aile repliée : l'épaule ronde, deux barres noires, la pointe sombre croisée sur la queue
    g = Glaise(np.minimum(c0-.12, c0+.12), np.maximum(c0-.12, c0+.12), .0032); g.ell(c0, (.098, .052, .0180), .005, rot=np.array([a, b, n0]).T); V, F = nettoie(g, 420); u, v = (V-c0) @ a/.098, (V-c0) @ b/.052; N = normales(V, F); C = np.tile(GR, (len(V), 1))*(.80+.25*np.sin(u*26+np.abs(v)*5)[:, None]*.3)
    for u0, w in ((.22, .075), (.56, .085)): C[np.abs(u-u0+v*.22) < w] = A3(.10, .11, .15)
    met('aile'+q, V, F, C*(.72+.28*np.clip(N[:, 1]+.8, 0, 1))[:, None], o); [plume('aile'+q, c0+a*(.055+.010*i)+n0*(.010-.0022*i)-b*(.004*i), a-b*.05*i, n0, .105-.004*i, .013, A3(.20, .20, .24), o, A3(.09, .09, .11)) for i in range(4)]
    # l'aile ouverte : l'os, les couvertures, onze rémiges en éventail
    for i in range(11):
        t = i/10; p = A3(s*(.012+.165*t), .004+.012*np.sin(t*3), .018-.030*t*t); an = .10+1.15*t**1.5; d = A3(s*np.sin(an), 0, -np.cos(an)); plume('vol'+q, p, d, A3(-s*.05, 1, 0), .112+.052*t*(1.35-t)*2, .0195, GR*(1-.38*t), (0, 0, 0), A3(.12, .12, .15))
    for r_, (l, w, h, c) in enumerate(((.070, .019, .004, A3(.13, .14, .18)), (.052, .018, .007, GR), (.034, .017, .010, GR*1.08))):
        for i in range(8): t = i/7; p = A3(s*(.006+.155*t), .004+.012*np.sin(t*3)+h, .022-.028*t*t); an = .08+.95*t**1.5; plume('vol'+q, p, A3(s*np.sin(an), -.04, -np.cos(an)), A3(-s*.05, 1, 0), l, w, c, (0, 0, 0), c*.9)

# ———————— les moineaux du vieux monsieur (le mâle : calotte grise, nuque marron, bavette noire ; la femelle, plus claire) et les mouettes de la Seine ; mêmes morceaux, préfixes mo_, mf_, me_
def ombre(C, N): return C*(.70+.30*np.clip(N[:, 1]*.9+.75, 0, 1))[:, None]
def oiseau(px, pas, corps, tete, OT, coul, bec, oeil, patte, queue, aile, vol):
    k = aile['l']; g = Glaise(*corps[0], pas); [g.ell(c, r, m) for c, r, m in corps[1]]; V, F = nettoie(g, corps[2]); N = normales(V, F); met(px+'corps', V, F, ombre(coul(V, N, 0), N))
    for i in range(queue['n']): f = (i-(queue['n']-1)/2)/((queue['n']-1)/2); plume(px+'corps', A3(f*queue['w']*.8, *queue['p']), A3(f*.16, queue['d'], -1), A3(f*.25, 1, .1), queue['l'], queue['w'], A3(*queue['c']), (0, 0, 0), A3(*queue['b']))
    for s in (1, -1):
        x, y0, z, l, r = patte['x'], patte['y'], patte['z'], patte['l'], patte['r']; tige(px+'corps', (s*x, y0, z), (s*x*1.05, .004, z+.02*l/.03), r, r*.75, patte['c'], n=4); [tige(px+'corps', (s*x*1.05, .003, z+.02*l/.03), (s*x*1.05+np.sin(a)*l, .001, z+.02*l/.03+np.cos(a)*l*q), r*.8, r*.35, patte['c'], n=3) for a, q in ((-.5, 1), (0, 1.1), (.5, 1), (np.pi, .7))]
    g = Glaise(*tete[0], pas*.8); [g.ell(c, r, m) for c, r, m in tete[1]]; V, F = nettoie(g, tete[2]); N = normales(V, F); met(px+'tete', V, F, ombre(coul(V, N, 1), N), OT); tige(px+'tete', bec['a'], bec['b'], bec['r'], bec['r']*.2, bec['c'], OT, 6)
    for s in (1, -1): bille(px+'tete', (s*oeil[0], oeil[1], oeil[2]), oeil[3], (.02, .015, .012), OT); bille(px+'tete', (s*(oeil[0]+oeil[3]*.55), oeil[1]+oeil[3]*.45, oeil[2]+oeil[3]*.45), oeil[3]*.38, (.95, .95, .95), OT)
    for s, q in ((-1, 'G'), (1, 'D')):
        o = A3(s*aile['o'][0], *aile['o'][1:]); a = A3(-s*.10, aile['p'], -1); a /= np.linalg.norm(a); b = A3(s*.16, 1, aile['p']); b -= (b @ a)*a; b /= np.linalg.norm(b); n0 = np.cross(a, b); n0 = n0 if n0[0]*s > 0 else -n0; c0 = o+a*k*.42-b*aile['h']*.25
        g = Glaise(np.minimum(c0-k*.75, c0+k*.75), np.maximum(c0-k*.75, c0+k*.75), pas); g.ell(c0, (k*.56, aile['h'], aile['e']), pas, rot=np.array([a, b, n0]).T); V, F = nettoie(g, aile['n']); N = normales(V, F); u, v = (V-c0) @ a/(k*.56), (V-c0) @ b/aile['h']; met(px+'aile'+q, V, F, ombre(aile['col'](u, v), N), o)
        for i in range(4): plume(px+'aile'+q, c0+a*k*(.22+.06*i)+n0*aile['e']*(.5-.12*i), a-b*.05*i, n0, k*.62-.02*k*i, aile['h']*.24, A3(*aile['r']), o, A3(*aile['rb']))
        sp, n = vol['s'], vol['n']   # l'aile ouverte : x le long de l'envergure, en léger S
        for i in range(n):
            t = i/(n-1); p_ = A3(s*sp*.62*t, sp*.05*np.sin(t*3), vol['c']*(.18-.30*t*t)); an = .06+1.30*t**1.7; d = A3(s*np.sin(an), 0, -np.cos(an)); plume(px+'vol'+q, p_, d, A3(-s*.05, 1, 0), vol['c']*(.86+.55*t*t*vol['pt']), sp*.62/n*.95, A3(*vol['col'](t)), (0, 0, 0), A3(*vol['bout'](t)))
        for r_, (l, h, c) in enumerate(vol['couv']):
            for i in range(9): t = i/8; p_ = A3(s*sp*.60*t, sp*.05*np.sin(t*3)+h, vol['c']*(.20-.30*t*t)); an = .06+1.05*t**1.7; plume(px+'vol'+q, p_, A3(s*np.sin(an), -.04, -np.cos(an)), A3(-s*.05, 1, 0), l*vol['c'], sp*.62/9*.75, A3(*c), (0, 0, 0), A3(*c)*.86)
bk = lambda P, f: .5+.5*np.sin(P[:, 0]*f+np.sin(P[:, 2]*f*1.3)*2)*np.sin(P[:, 1]*f*1.1+P[:, 2]*f*.7)
def moineau(male):
    def coul(P, N, tete):
        x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; C = np.tile(A3(.70, .66, .60), (len(P), 1)); dos = li(.052, .062, y-.25*z); C = mel(C, mel(np.tile(A3(.50, .33, .20), (len(P), 1)), A3(.20, .13, .09), li(.55, .75, .5+.5*np.sin(P[:, 0]*520))), dos)
        if tete:
            C = np.tile(A3(.80, .77, .72), (len(P), 1)); C = mel(C, A3(.42, .40, .40) if male else A3(.47, .38, .30), li(.0905, .0955, y)); C = mel(C, A3(.42, .20, .10) if male else A3(.55, .45, .35), li(.0785, .084, y)*li(.036, .026, z)*(y < .0955)); C = mel(C, A3(.08, .06, .05) if male else A3(.70, .66, .60), li(.079, .074, y)*li(.036, .044, z)*li(.013, .009, x)); C = mel(C, A3(.07, .05, .05) if male else A3(.45, .36, .28), li(.0040, .0022, np.abs(y-.0885+.0*z))*li(.034, .044, z)*(x > .004))
        elif male: C = mel(C, A3(.09, .07, .06), li(.050, .056, y)*li(.030, .037, z)*li(.017, .011, x))
        return C
    br, br2 = A3(.45, .27, .15), A3(.17, .11, .08)
    aile = lambda u, v: np.where((np.abs(u+.38+.1*v) < .07)[:, None], A3(.90, .87, .80), np.where((np.sin(v*9+u*2) > .35)[:, None], br2, br)) 
    oiseau('mo_' if male else 'mf_', .0019, (((-.04, .008, -.06), (.04, .09, .06)), [((0, .045, -.008), (.0255, .0245, .036), .01), ((0, .052, .018), (.0250, .0260, .024), .01), ((0, .068, .024), (.0180, .018, .018), .01), ((0, .046, -.038), (.012, .011, .018), .01)], 420), (((-.03, .055, -.005), (.03, .115, .065)), [((0, .0850, .030), (.0185, .0170, .0205), .004), ((0, .070, .025), (.0165, .014, .016), .01)], 340), (0, .066, .020), coul,
        dict(a=(0, .0850, .0485), b=(0, .0825, .0640), r=.0056, c=(.13, .11, .11) if male else (.45, .36, .26)), (.0150, .0890, .0395, .0031), dict(x=.0105, y=.026, z=-.002, l=.014, r=.0016, c=(.62, .42, .34)), dict(n=5, w=.0085, p=(.044, -.046), d=-.10, l=.050, c=(.33, .24, .17), b=(.20, .14, .10)),
        dict(o=(.0225, .0600, .012), l=.058, h=.0165, e=.0058, p=-.28, n=200, col=aile, r=(.28, .19, .13), rb=(.16, .11, .08)), dict(s=.120, n=9, c=.040, pt=.5, col=lambda t: A3(.36, .25, .17)*(1-.3*t), bout=lambda t: (.17, .12, .09), couv=((.55, .0014, (.88, .84, .76)), (.42, .0024, (.42, .25, .14)))))
moineau(True); moineau(False)
def coul_me(P, N, tete): C = np.tile(A3(.95, .95, .94), (len(P), 1)); return C if tete else mel(C, A3(.62, .66, .71), li(.155, .175, P[:, 1]+P[:, 2]*.12)*li(.10, .06, P[:, 2]))
oiseau('me_', .0052, (((-.11, .03, -.19), (.11, .28, .17)), [((0, .130, -.030), (.066, .062, .115), .03), ((0, .148, .055), (.062, .064, .070), .03), ((0, .190, .085), (.040, .044, .042), .03), ((0, .125, -.115), (.030, .028, .055), .03)], 620), (((-.07, .15, .03), (.07, .29, .21)), [((0, .236, .115), (.040, .039, .046), .01), ((0, .200, .098), (.037, .036, .038), .02)], 460), (0, .19, .09), coul_me,
    dict(a=(0, .230, .155), b=(0, .219, .208), r=.0095, c=(.90, .68, .10)), (.0310, .2430, .1340, .0062), dict(x=.026, y=.075, z=-.008, l=.036, r=.0036, c=(.88, .52, .36)), dict(n=7, w=.018, p=(.126, -.120), d=-.04, l=.125, c=(.96, .96, .95), b=(.94, .94, .93)),
    dict(o=(.058, .168, .040), l=.175, h=.044, e=.0135, p=-.10, n=320, col=lambda u, v: np.where((u > .78)[:, None], A3(.16, .16, .18), A3(.64, .68, .73)), r=(.10, .10, .11), rb=(.05, .05, .06)), dict(s=.62, n=13, c=.115, pt=.9, col=lambda t: A3(.66, .70, .75)*(1-.05*t) if t < .72 else A3(.55, .58, .62), bout=lambda t: (.95, .95, .95) if t < .70 else (.06, .06, .07), couv=((.62, .004, (.64, .68, .73)), (.42, .008, (.68, .72, .77)))))
H, B = {}, b''
for k, L in P.items():
    n = 0; V, F, C, N = [], [], [], []
    for v, f, c, m in L: V.append(v); F.append(f+n); C.append(c); N.append(m); n += len(v)
    V, F, C, N = map(np.concatenate, (V, F, C, N)); H[k] = [len(V), len(F)]; B += np.round(V*60000).astype('<i2').tobytes()+np.round(np.clip(N, -1, 1)*127).astype('i1').tobytes()+np.round(np.clip(C, 0, 1)*255).astype('u1').tobytes(); B += b'\0'*(len(B) % 2)+F.astype('<u2').tobytes()
h = json.dumps(H).encode(); h += b' '*(-(len(h)+4) % 4); open(sys.argv[1], 'wb').write(struct.pack('<I', len(h))+h+B); print(H, (len(B)+len(h))//1024, 'Ko')

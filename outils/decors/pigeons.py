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
H, B = {}, b''
for k, L in P.items():
    n = 0; V, F, C, N = [], [], [], []
    for v, f, c, m in L: V.append(v); F.append(f+n); C.append(c); N.append(m); n += len(v)
    V, F, C, N = map(np.concatenate, (V, F, C, N)); H[k] = [len(V), len(F)]; B += np.round(V*60000).astype('<i2').tobytes()+np.round(np.clip(N, -1, 1)*127).astype('i1').tobytes()+np.round(np.clip(C, 0, 1)*255).astype('u1').tobytes(); B += b'\0'*(len(B) % 2)+F.astype('<u2').tobytes()
h = json.dumps(H).encode(); h += b' '*(-(len(h)+4) % 4); open(sys.argv[1], 'wb').write(struct.pack('<I', len(h))+h+B); print(H, (len(B)+len(h))//1024, 'Ko')

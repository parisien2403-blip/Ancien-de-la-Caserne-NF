# Les bêtes du « Secret de Notre-Dame » : Hugo le rat brun, le petit rat gris, le chat roux et le chat gris (la peau, un squelette, la fourrure), Victor le pigeon (chaque plume posée une à une, les ailes repliées et les ailes ouvertes).
#   python betes.py <sortie> hugo|raton|chatroux|chatgris|victor [leger]      Repère : y en haut, z vers l'avant
import sys, os, math, json, struct, gzip; import numpy as np; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); from glaise import Glaise, reduire
OUT, QUI = sys.argv[1:3]; LG = 'leger' in sys.argv; R = np.random.default_rng(sum(map(ord, QUI))); fi = lambda a, b: b if LG else a; A3 = lambda *v: np.array(v, float); os.makedirs(OUT, exist_ok=True); S2 = (1, -1); sin, cos, pi = math.sin, math.cos, math.pi
RAT, CHAT, PIG = QUI in ('hugo', 'raton'), QUI.startswith('chat'), QUI == 'victor'; OS, SEG = [], {}
def os_(n, pa, p, a=None, b=None, r=.01, cote=0): OS.append((n, [o[0] for o in OS].index(pa) if pa else -1, tuple(map(float, p)))); a is not None and SEG.__setitem__(len(OS)-1, (a, b, r, cote)); return len(OS)-1
ix = lambda n: [o[0] for o in OS].index(n)
def dseg(P, a, b): a, b = A3(*a), A3(*b); u = b-a; t = np.clip((P-a) @ u/max(u @ u, 1e-12), 0, 1); return np.linalg.norm(P-a-t[:, None]*u, axis=1)
def poids(P, noms=None):
    W = np.zeros((len(P), len(OS)))
    for b, (a, c, r, co) in SEG.items():
        if noms and OS[b][0] not in noms: continue
        W[:, b] = 1/(np.maximum(dseg(P, a, c)-r, 0)+EPS)**4
        if co: W[:, b] *= np.clip(P[:, 0]*co/(EPS*3)+.3, 0, 1)
    return W/W.sum(1, keepdims=True)
def normales(V, F): t = F if F.shape[1] == 3 else np.concatenate([F[:, :3], F[:, [0, 2, 3]]]); n = np.cross(V[t[:, 1]]-V[t[:, 0]], V[t[:, 2]]-V[t[:, 0]]); N = np.zeros_like(V); [np.add.at(N, t[:, i], n) for i in range(3)]; return N/(np.linalg.norm(N, axis=1, keepdims=True)+1e-12)
def tang(N, D): D = np.broadcast_to(D, N.shape); D = D-(D*N).sum(1, keepdims=True)*N; return D/(np.linalg.norm(D, axis=1, keepdims=True)+1e-9)
PV, PF, PC, PL, PK, PW, PD, PN = [[] for _ in range(8)]
def met(V, F, C, L, K, W, D=None, N=None):
    n = sum(map(len, PV)); F = np.asarray(F); F = F if F.shape[1] == 3 else np.concatenate([F[:, :3], F[:, [0, 2, 3]]]); V = np.asarray(V, float); PV.append(V); PF.append(F+n); m = len(V); f = lambda a, d: np.broadcast_to(np.asarray(a, float), (m, d)) if np.ndim(a) < 2 else a
    PC.append(f(C, 3)); PL.append(np.broadcast_to(np.asarray(L, float), (m,))); PK.append(np.broadcast_to(K, (m,)).astype(float)); PW.append(W); PD.append(D if D is not None else np.zeros((m, 3))); PN.append(N if N is not None else normales(V, PF[-1]-n))
un = lambda n, b: np.eye(len(OS))[np.full(n, ix(b) if isinstance(b, str) else b)]
TB = R.random((64, 64, 64))
def bru(P): i = np.floor(P).astype(int); f = P-i; f = f*f*(3-2*f); a = lambda x, y, z: TB[(i[:, 0]+x) % 64, (i[:, 1]+y) % 64, (i[:, 2]+z) % 64]; m = lambda u, v, t: u+(v-u)*t; return m(m(m(a(0, 0, 0), a(1, 0, 0), f[:, 0]), m(a(0, 1, 0), a(1, 1, 0), f[:, 0]), f[:, 1]), m(m(a(0, 0, 1), a(1, 0, 1), f[:, 0]), m(a(0, 1, 1), a(1, 1, 1), f[:, 0]), f[:, 1]), f[:, 2])
li = lambda a, c, v: np.clip((v-a)/(c-a), 0, 1); mel = lambda A, B, t: A*(1-t[:, None])+np.asarray(B)*t[:, None]
def tubes(P, r, nb, C, K, W, L=0):   # un boudin le long d'une courbe
    P = np.array(P, float); r = np.broadcast_to(r, (len(P),)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True)+1e-12; u = A3(0, 1, 0) if abs(T[0][1]) < .8 else A3(1, 0, 0); V = []
    for p, t, q in zip(P, T, r): u = u-(u @ t)*t; u /= np.linalg.norm(u); v = np.cross(t, u); V += [p+q*(cos(a)*u+sin(a)*v) for a in np.arange(nb)*2*pi/nb]
    n = len(P); met(np.array(V), [(j*nb+i, j*nb+(i+1) % nb, (j+1)*nb+(i+1) % nb, (j+1)*nb+i) for j in range(n-1) for i in range(nb)], C, L, K, W if np.ndim(W) == 2 else un(n*nb, W))
def cr(P, n=6):
    P = [np.array(p, float) for p in P]; Q = [2*P[0]-P[1], *P, 2*P[-1]-P[-2]]; O = []
    for i in range(1, len(Q)-2): a, b, c, d = Q[i-1:i+3]; O += [.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.arange(n)/n]
    return np.array(O+[P[-1]])
def yeux(OE, r, ir, tour, paup, pup=.30, irr=.74, regard=.20, plus=0., sc=(.88, .85, .80), fente=False, a0=.62, larg=.12):   # l'œil (le pôle regarde devant) et sa paupière
    for s, b in ((1, 'PG'), (-1, 'PD')):
        o = OE*[s, 1, 1]; a = s*regard; Ry = np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]]); nu, nv = fi(30, 18), fi(30, 18); U = np.arange(nu)*2*pi/nu; T = np.linspace(0, pi, nv); P = np.stack([np.sin(T)[:, None]*np.cos(U), np.sin(T)[:, None]*np.sin(U), np.cos(T)[:, None]*np.ones(nu)], -1).reshape(-1, 3); T = np.repeat(T, nu); j, i = np.mgrid[0:nv-1, 0:nu]; j, i = j.ravel(), i.ravel(); k = (i+1) % nu
        tp = np.hypot(P[:, 0]*(2.6 if fente else 1), P[:, 1]*(.95 if fente else 1)); C = np.where((T > 1.5)[:, None], sc, np.where((tp < sin(pup))[:, None], A3(.012, .009, .009), np.where((T < irr)[:, None], A3(*ir)*(.50+.95*np.clip(T/irr, 0, 1)**1.5)[:, None], np.where((T < irr+.09)[:, None], A3(*ir)*.18, sc)))); P = P*r; P[:, 2] += r*.05*np.exp(-(T/.45)**2)
        met(P @ Ry.T+o, np.stack([j*nu+i, (j+1)*nu+i, (j+1)*nu+k, j*nu+k], 1), C, 0, 2, un(len(P), 'T'))
        nu, nv = fi(24, 14), fi(16, 10); U = np.linspace(-larg, pi+larg, nu); T = np.linspace(0, 1, nv); L_, f_ = [], []
        for q_, rr in ((0, r*1.045), (1, r*1.10)):
            for t in T: ph = t*2.7; L_.append(np.stack([np.cos(U), sin(ph)*np.sin(np.clip(U, 0, pi)), cos(ph)*np.sin(np.clip(U, 0, pi))], 1)*rr)
        L_ = np.concatenate(L_); id_ = lambda q_, j, i: (q_*nv+j)*nu+i
        for j in range(nv-1):
            for i in range(nu-1): f_ += [(id_(1, j, i), id_(1, j, i+1), id_(1, j+1, i+1), id_(1, j+1, i)), (id_(0, j, i+1), id_(0, j, i), id_(0, j+1, i), id_(0, j+1, i+1))]
        f_ += [(id_(0, 0, i), id_(0, 0, i+1), id_(1, 0, i+1), id_(1, 0, i)) for i in range(nu-1)]; j_ = np.tile(np.repeat(np.arange(nv), nu), 2); C = np.where((j_ < 1)[:, None], tour, paup); Rx = np.array([[1, 0, 0], [0, cos(a0), sin(a0)], [0, -sin(a0), cos(a0)]]); met(L_ @ Rx.T @ Ry.T+o, f_, C, .0008+plus, 0 if not PIG else 1, un(len(L_), b), np.tile(A3(0, .8, -.5), (len(L_), 1)))
exec(open(f'{ICI}/betes_{"rat" if RAT else "chat" if CHAT else "pigeon"}.py').read())
V = np.concatenate(PV); T = np.concatenate(PF); N, C, L, K, W, D = map(np.concatenate, (PN, PC, PL, PK, PW, PD)); io = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, io, 1); w = w/w.sum(1, keepdims=True); mn, ex_ = V.min(0), np.ptp(V, axis=0); B = bytearray(); H = dict(n=len(V), i=int(T.size), p0=mn.tolist(), pe=ex_.tolist(), lm=.03, os=[[a, b, [round(x, 5) for x in p]] for a, b, p in OS])
for k, a in (('pos', (np.c_[(V-mn)/ex_, np.zeros(len(V))]*65535+.5).astype('<u2')), ('nor', np.round(np.c_[N, np.zeros(len(V))]*127).astype('i1')), ('sens', np.round(np.c_[D, np.zeros(len(V))]*127).astype('i1')), ('col', (np.c_[np.clip(C, 0, 1), np.clip(L/.03, 0, 1)]*255+.5).astype('u1')), ('os_', io.astype('u1')), ('pds', (w*255+.5).astype('u1')), ('gen', np.c_[K, K, K, K].astype('u1')), ('idx', T.astype('<u4').ravel())): B += b'\0'*(-len(B) % 4); H[k] = len(B); B += a.tobytes()
j = json.dumps(H).encode(); j += b' '*(-len(j) % 4); f = f"{OUT}/{QUI}{'-l' if LG else ''}.bin"; open(f, 'wb').write(gzip.compress(struct.pack('<I', len(j))+j+bytes(B), 9, mtime=0)); print(QUI, len(V), 'sommets', len(T), 'triangles', os.path.getsize(f)//1024, 'Ko', flush=True)

# Les bruits de l'appartement hanté : de vrais enregistrements libres (CC0, voir CREDITS plus bas), nettoyés, superposés, avec l'écho d'un appartement vide
#   python hante_sons.py <dossier ESC-50/audio> <dossier public/sons/hante>
import sys, glob, os, wave, subprocess, numpy as np; from scipy import signal as sg
SRC, OUT = sys.argv[1:3]; SR = 44100; R = np.random.default_rng(1979); PI2 = 2*np.pi; os.makedirs(OUT, exist_ok=True)
def lire(n): w = wave.open(glob.glob(f'{SRC}/{n}-*.wav')[0]); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)/32768
def T(d): return np.arange(int(d*SR))/SR
def co(x, a, b, fi=.004, fo=.03): y = x[int(a*SR):int(b*SR)].copy(); i, o = int(fi*SR), int(fo*SR); y[:i] *= np.linspace(0, 1, i); y[-o:] *= np.linspace(1, 0, o)**1.5; return y
def pb(x, f, o=2): return sg.sosfilt(sg.butter(o, f, 'low', fs=SR, output='sos'), x)
def ph(x, f, o=2): return sg.sosfilt(sg.butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sg.sosfilt(sg.butter(o, (a, b), 'band', fs=SR, output='sos'), x)
def nor(x, p=.9): return x/(np.abs(x).max()+1e-9)*p
def vit(x, r): return np.interp(np.arange(0, len(x)-1, r), np.arange(len(x)), x)   # plus lent et plus grave si r < 1
def mix(d, *q):   # (son, instant, volume)
    o = np.zeros(int(d*SR))
    for x, t, v in q: i = int(t*SR); n = min(len(x), len(o)-i); n > 0 and o.__setitem__(slice(i, i+n), o[i:i+n]+x[:n]*v)
    return o
def bruit(d): return R.normal(size=int(d*SR))
def salle(rt, d=None, haut=5200, seed=0):   # l'écho : quelques retours nets puis la traîne, plus sourde en mourant
    g = np.random.default_rng(seed); t = T(d or rt*1.2); n = g.normal(size=len(t)); a = pb(n, haut)*np.exp(-6.9*t/rt)*.8+pb(n, 900)*np.exp(-6.9*t/(rt*1.35)); a[:int(.012*SR)] *= .15; a /= np.sqrt((a**2).sum())
    for k in range(9): i = int((.005+.034*g.random())*SR); a[i] += g.choice((-1, 1))*.34*(1-k/14)
    return a
PIECE, COULOIR, LOIN = salle(.55, seed=1), salle(1.25, haut=3800, seed=2), salle(2.6, haut=2400, seed=3)
def echo(x, ir, m): y = np.concatenate([x, np.zeros(len(ir))]); w = sg.fftconvolve(x, ir)[:len(y)]; w = np.pad(w, (0, len(y)-len(w))); return y*(1-m)+w*m*1.1*np.sqrt((x**2).mean()/((w**2).mean()+1e-12))*np.sqrt(len(y)/len(x))
def dur(x, k): return np.tanh(x*k)/np.tanh(k)
def fin(x, seuil=.0012): n = np.nonzero(np.abs(x) > seuil)[0]; e = min(len(x), n[-1]+int(.02*SR)); y = x[:e].copy(); o = min(len(y)//3, int(.12*SR)); y[-o:] *= np.linspace(1, 0, o)**2; return y
def ecr(nom, x, p=.92, q=80):
    x = nor(x, p); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', f'{q}k', '-map_metadata', '-1', f'{OUT}/{nom}.mp3'], input=(x*32767).astype('<i2').tobytes(), check=True); print(f'{nom:12s} {len(x)/SR:5.2f}s', flush=True)
def sub(d, a, b, k=6): t = T(d); return np.sin(PI2*np.cumsum(b+(a-b)*np.exp(-t*k))/SR)*np.exp(-t*3.2/d)*np.minimum(1, t/.004)
def coups(x, seuil=.28, ecart=.16):   # les instants où ça frappe
    e = np.sqrt(np.convolve(x**2, np.ones(220)/220, 'same')); e /= e.max(); r = []; i = 0
    while i < len(e):
        if e[i] > seuil: r.append(max(0, i-int(.006*SR))); i += int(ecart*SR)
        else: i += 40
    return r
# ————————————————————————————————————————— les bois : portes, coups, pas
def grince():
    A, G, S_, C, B = lire('1-51805-A'), lire('1-51805-G'), lire('3-94355-A'), lire('4-132839-A'), lire('5-173568-A')
    for i, (x, r) in enumerate(((co(A, .42, 2.2), .86), (co(S_, .28, 2.55), .74), (co(C, 0, 2.7, .05, .5), .80), (co(B, .05, .92), .82), (co(G, .05, 2.45), .62))): y = ph(vit(x, r), 90); y = nor(y)+.35*nor(pb(vit(x, r*.5)[:len(y)] if len(vit(x, r*.5)) >= len(y) else np.pad(vit(x, r*.5), (0, len(y)-len(vit(x, r*.5)))), 700)); ecr(f'grince{i+1}', fin(echo(nor(pb(y, 7500)), COULOIR, .34)))
def claque():   # une vraie porte lourde qu'on claque : l'air chassé, le battant et son cadre, le pêne, la cloison qui vibre, puis toute la cage d'escalier
    H, D = lire('4-261068-A'), lire('2-118624-A'); ch, cd = coups(H, .3, .10), coups(D, .4, .12);
    for i, (r, o_) in enumerate(((.80, 0), (.70, 3))):
        h = lambda k, q: nor(vit(co(H, ch[k % len(ch)]/SR, ch[k % len(ch)]/SR+.17, .0005, .09), q)); b = nor(vit(co(D, cd[i]/SR, cd[i]/SR+.20, .0005, .10), r))
        air = bp(bruit(.16), 180, 1100)*np.linspace(0, 1, int(.16*SR))**3; vib = np.zeros(int(.5*SR)); [vib.__setitem__(slice(int(u*SR), int(u*SR)+400), R.normal(size=400)*np.exp(-np.arange(400)/70)*np.exp(-u*9)) for u in np.cumsum(R.uniform(.014, .030, 16))]
        y = mix(1.2, (nor(air), 0, .16), (b, .16, .9), (h(o_, r), .16, 1.), (h(o_+1, r*.82), .163, .8), (nor(ph(h(o_+2, 1.15), 1400)), .16, .55), (nor(bp(vib, 700, 3600)), .175, .20), (h(o_+2, 1.25), .235, .20), (sub(.30, 120, 62, 9), .16, .42))
        y = ph(y, 45); ecr(f'claque{i+1}', fin(mix(3.2, (echo(dur(nor(y), 1.15), COULOIR, .24), 0, 1), (echo(nor(y), LOIN, 1.), .03, .30))), .96, 112)
def coup():
    A, B, C = lire('5-256512-A'), lire('4-261068-A'), lire('3-180147-A')
    for i, (x, n, r) in enumerate(((A, 0, .72), (B, 0, .78), (C, 2, .66), (A, 3, .60))): c = coups(x)[n]/SR; b = nor(vit(co(x, c, min(5, c+.42), .001, .2), r)); ecr(f'coup{i+1}', fin(echo(dur(mix(.9, (b, 0, .8), (nor(bp(b, 220, 1800)), 0, .75), (sub(.7, 96, 36), 0, .7)), 1.9), LOIN, .30)))
def frappe():   # trois coups sur le bois de la porte, tout près
    for i, (n, r, g) in enumerate((('3-154378-A', .90, .52), ('1-103999-A', .80, .60), ('5-235644-A', .86, .40), ('3-144510-A', .92, .30))):
        x = lire(n); c = coups(x, .3, .10); q = []; k = 3 if i < 2 else 4 if i == 2 else 6
        for j in range(k): a = c[j % len(c)]/SR; b = nor(vit(co(x, a, a+.16, .001, .08), r*R.uniform(.96, 1.03))); q += [(b, .02+g*j*R.uniform(.96, 1.04), R.uniform(.82, 1)), (sub(.16, 130, 62), .02+g*j, .42)]
        ecr(f'frappe{i+1}', fin(echo(dur(mix(.3+g*k, *q), 1.3), COULOIR, .26)))
def pas():
    W, Z = lire('4-198962-B'), lire('5-51149-A'); n = 0
    for x, r, idx in ((Z, .94, (0, 1, 2, 3)), (W, .98, (1, 3, 4, 5))):
        c = coups(x, .22, .28)
        for j in idx:
            if j < len(c): n += 1; a = c[j]/SR; b = nor(vit(co(x, a, min(5, a+.40), .002, .16), r)); ecr(f'pas{n}', fin(echo(mix(.55, (b, 0, 1), (sub(.12, 110, 58), .003, .35)), PIECE, .30)), q=64)
    P = lire('1-223162-A'); [ecr(f'petit{i+1}', fin(echo(mix(.3, (nor(ph(vit(co(P, .02, .24, .001, .1), r), 160)), 0, 1)), PIECE, .32)), q=64) for i, r in enumerate((1.25, 1.42, 1.34))]   # pieds nus d'enfant qui court
def gratte():   # des ongles sur du bois : les traits de scie d'un menuisier, ralentis, coupés court
    x = lire('1-9886-A'); e = np.sqrt(np.convolve(x**2, np.ones(2205)/2205, 'same')); K = lire('2-123712-A')
    pk = sg.find_peaks(e, distance=int(.25*SR), height=e.max()*.08)[0]
    for i in range(3):
        q = []; t = .02
        for j in range(5): p = pk[(i*3+j*2) % len(pk)]/SR; a = max(0, p-.13); b = nor(ph(vit(co(x, a, min(4.98, a+R.uniform(.20, .30)), .02, .08), R.uniform(.50, .66)), 420)); cl = np.zeros(len(b)); [cl.__setitem__(int(u), R.uniform(.3, 1)) for u in np.arange(0, len(b), SR/R.uniform(34, 52))]; cl = sg.fftconvolve(cl, np.exp(-T(.006)*900)*R.normal(size=int(.006*SR)))[:len(b)]; q += [(b*(.55+.45*np.sin(PI2*41*np.arange(len(b))/SR)), t, .8), (nor(bp(cl, 900, 5200)), t, .6)]; t += R.uniform(.24, .46)
        ecr(f'gratte{i+1}', fin(echo(nor(mix(t+.4, *q)), PIECE, .28)))
def craque():
    x, k = lire('3-103401-D'), lire('3-103401-A'); ecr('craque1', fin(echo(nor(vit(co(x, 0, 1.45, .01, .3), .70)), COULOIR, .36))); ecr('craque2', fin(echo(nor(vit(co(k, .3, 1.0, .01, .3), .66)), COULOIR, .36))); ecr('craque3', fin(echo(nor(vit(co(x, 3.2, 4.0, .01, .3), .60)), COULOIR, .40)))
# ————————————————————————————————————————— elle : le souffle, le râle, le cri de cordes
def ha():
    A, B, C = lire('1-30709-A'), lire('2-54962-A'), lire('3-112557-B')
    for i, (x, r) in enumerate(((co(A, 2.0, 3.1, .10, .3), .80), (co(B, .05, 1.35, .06, .5), .84), (co(A, 0, 1.0, .1, .3), .74), (co(C, .02, 1.75, .05, .3), .86))): y = nor(vit(ph(x, 140), r)); rv = echo(y[::-1], COULOIR, 1.)[::-1]; ecr(f'ha{i+1}', fin(echo(nor(mix(len(rv)/SR, (nor(rv), 0, .28), (y, len(COULOIR)/SR, 1.)))[int((len(COULOIR)/SR-.40)*SR):], PIECE, .22)))
def rale():   # elle : une plainte (des cris de chat très ralentis, la vieille astuce de cinéma), un ronflement de gorge, un souffle tout près
    A, B, C = lire('3-146965-A'), lire('3-146972-A'), lire('3-146964-A'); G1, G2 = lire('3-151557-B'), lire('5-233312-A'); S1, S2 = lire('2-54961-A'), lire('1-30709-C')
    for i, (p, r, g, rg, h, rh, vp, vg) in enumerate(((co(A, .75, 3.4, .25, .9), .60, co(G1, 1.45, 3.0, .15, .4), .80, co(S1, .55, 2.3, .1, .4), .70, .62, .85), (co(C, .78, 3.4, .2, 1.), .50, co(G2, 3.2, 4.35, .10, .25), .62, co(S2, 1., 1.9, .1, .3), .50, .85, .60), (co(B, .75, 3.3, .2, .9), .44, co(G1, 1.45, 3.0, .15, .4), .58, co(S1, .55, 2.3, .1, .4), .55, .50, 1.))):
        n = int(3.7*SR); t = np.arange(n)/SR; w = 1+.03*np.interp(t, np.linspace(0, 3.7, 30), R.normal(size=30)); f = lambda x, q: np.interp(np.cumsum(w*q), np.arange(len(x)), x, right=0)
        pl = nor(bp(f(p, r), 110, 3400)); pl2 = nor(bp(f(p, r*.944), 110, 2600)); go = nor(bp(f(g, rg), 70, 3000)); so = nor(ph(f(h, rh), 500))
        y = mix(3.9, (pl, .10, vp), (pl2, .16, vp*.45), (go, 0, vg), (so, 0, .42))*np.interp(np.arange(int(3.9*SR))/SR, (0, .3, 2.6, 3.65, 3.9), (0, 1, 1, 0, 0)); ecr(f'rale{i+1}', fin(echo(dur(nor(y), 1.35), PIECE, .24)), .95, 112)
def sursaut():   # tout d'un coup : l'impact, les cordes frottées qui dérapent, le bois qui hurle
    G = lire('1-51805-G'); D = lire('5-256512-A'); c = coups(D)[0]/SR
    for i, base in enumerate((311., 277., 349.)):
        t = T(2.1); o = np.zeros(len(t))
        for k in range(16): f = base*2**(R.integers(0, 3)+R.uniform(-.09, .09)+(k % 4)*.083); gl = f*(1+R.choice((-1, 1))*R.uniform(.02, .10)*(1-np.exp(-t*R.uniform(1, 3))))*(1+.006*np.sin(PI2*R.uniform(5, 8)*t+R.uniform(0, 6))); p = np.cumsum(gl)/SR+R.random(); s = 2*(p % 1)-1; o += s*R.uniform(.5, 1)*(1+.35*np.repeat(R.normal(size=len(t)//300+1), 300)[:len(t)])
        o = bp(o, 380, 6800)*np.exp(-t*1.55)*np.minimum(1, t/.006); cri = nor(vit(co(G, .9, 1.9, .002, .4), 1.9-.2*i)); cri2 = nor(vit(co(G, .9, 1.9, .002, .4), 1.25)); im = nor(vit(co(D, c, c+.4, .001, .2), .62))
        y = mix(2.3, (nor(o), 0, 1.15), (cri, .0, .85), (cri2, .01, .70), (im, 0, .6), (nor(bp(im, 250, 2000)), 0, .5), (sub(1.1, 130, 30, 5), 0, .62), (nor(bruit(.09)*np.exp(-T(.09)*55)), 0, .5)); ecr(f'sursaut{i+1}', fin(echo(dur(nor(y), 2.4), LOIN, .30)), .97, 96)
# ————————————————————————————————————————— le dehors, les objets
def tonnerre():
    for i, (n, a, r) in enumerate((('3-144891-B', 1.12, .78), ('4-156993-A', .75, .74), ('4-161519-A', 1.3, .8))): x = co(lire(n), a, 5, .003, 1.4); ecr(f'tonnerre{i+1}', fin(echo(dur(nor(pb(vit(x, r), 2600)), 1.6), LOIN, .22)), q=72)
def modes(d, fs, am, de): t = T(d); return sum(a*np.exp(-t*k)*np.sin(PI2*f*t+R.uniform(0, 6)) for f, a, k in zip(fs, am, de))
def lib(n):   # l'autre banque : github.com/Robj1925/free-sfx-library (CC0 aussi) ; son dossier sounds/lavender-cc0-sounds dans la variable SFX
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.environ['SFX']+'/'+n if n[0] != '/' else n, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(float); return nor(x, 1)
BM, SF, S2, RP, CR = '100-CC0-wood-metal-SFX/', '100-CC0-SFX/', '100-cc0-sfx-2/sfx100v2_', '80-CC0-RPG-SFX/', '80-CC0-creature-SFX/'
def cle():   # un vrai trousseau : on le ramasse, il tinte, il se tait dans la main
    k = lambda i: lib(f'{BM}keys_0{i}.ogg')
    for n, q in enumerate((((k(3), 0, .8), (k(7), .30, .9), (k(1), .86, .5)), ((k(2), 0, .75), (k(6), .34, .9), (k(4), .80, .4)), ((k(5), 0, .85), (k(2), .42, .6)))): ecr(f'cle{n+1}', fin(echo(dur(mix(1.7, *q), 1.2), PIECE, .14)), .92, 112)
def serrure():   # la clé cherche le trou, entre cran par cran, deux tours, le pêne recule dans sa gâche
    ko, lo, l2, a, b = lib(SF+'key_open_01.ogg'), lib(BM+'lock_open_01.ogg'), lib(S2+'lock_open_01.ogg'), lib(RP+'lock_01.ogg'), lib(RP+'lock_03.ogg')
    ecr('serrure', fin(echo(dur(mix(2.6, (lib(BM+'keys_05.ogg'), 0, .30), (vit(ko, .9), .22, .45), (vit(l2, .80), .55, .75), (vit(lo, .78), 1.15, .95), (vit(a, .72), 1.72, .8), (sub(.16, 150, 70), 1.93, .55), (vit(b, .7), 1.90, .7)), 1.25), COULOIR, .16)), .94, 112)
def verrou():   # la porte fermée quand on insiste : la poignée qu'on abaisse, le pêne qui bute, le battant qui cogne dans son cadre
    p = [lib(RP+'lock_01.ogg'), lib(RP+'lock_02.ogg'), lib(RP+'lock_03.ogg'), lib(S2+'door_02.ogg'), lib(S2+'door_05.ogg')]; bois = [lib(S2+'door_01.ogg'), lib(S2+'door_04.ogg'), lib(SF+'door_close_02.ogg')]; D = lire('4-261068-A'); c = coups(D, .3, .10)
    for n, ts in enumerate(((0, .34, .58, .80), (0, .27, .46, .66, .85, 1.03), (0, .42, .95))):
        q = []
        for j, t in enumerate(ts):
            r = R.uniform(.74, .86); v = R.uniform(.75, 1); q += [(vit(p[(j+n) % 5], r), t, .75*v), (vit(bois[(j+n) % 3], r*.92), t+.055, .60*v), (nor(pb(vit(co(D, c[(j+n) % len(c)]/SR, c[(j+n) % len(c)]/SR+.16, .0005, .10), r), 900)), t+.06, .70*v), (sub(.12, 120, 62), t+.06, .35*v)]
        ecr(f'verrou{n+1}', fin(echo(dur(mix(ts[-1]+.9, *q), 1.35), COULOIR, .18)), .94, 112)
def fer():   # une bricole en métal qu'on déplace : couvercle, boîte, anneaux, chaîne
    for n, (x, y) in enumerate(((RP+'metal_01.ogg', BM+'metal_open_01.ogg'), (RP+'metal_02.ogg', BM+'metal_close_01.ogg'), (RP+'metal_03.ogg', RP+'metal_01.ogg'))): ecr(f'fer{n+1}', fin(echo(mix(1.4, (lib(x), 0, .8), (lib(y), .26, .45)), PIECE, .2)), .9, 96)
def hurle():   # elle court : un vrai cri de femme (scream-1 du paquet npm game-sound-effects, OpenGameArt, CC0), doublé plus bas et râpeux, dans le couloir
    x = nor(lib(os.environ['CRI']), 1); g = nor(lib(CR+'scream_01.ogg'), 1); n = int(2.05*SR/.93); bas = vit(x, .70); y = mix(3.1, (vit(x, .93), 0, .85), (ph(bas, 300), .03, .42), (bp(vit(g, .62), 250, 3800), .02, .42), (vit(x, 1.012)*.9, .05, .22))
    ecr('hurle', fin(echo(dur(nor(y), 1.7), COULOIR, .26)), .97, 128)
def braise():   # la cigarette qui s'écrase dans le papier : le grésillement serré, puis quelques craquements
    x = ph(lire('4-181563-A'), 1500); d = 4.2; t = T(d); y = co(x, .2, .2+d, .02, .8)[:len(t)]; e = np.clip(t/.25, 0, 1)*np.clip((d-t)/2.2, 0, 1); f = ph(bruit(d), 3800)*(.35+.65*np.abs(pb(R.normal(size=len(t)), 14))*18); ecr('braise', fin(mix(d, (nor(y)*e, 0, .9), (nor(f)*e**2, 0, .16))), .8)
def platre():   # la statue de plâtre qui se brise sur le parquet : le choc sourd, la terre cuite qui éclate, les morceaux qui roulent
    A, B, C, H = lire('5-233605-A'), lire('5-233607-A'), lire('4-204777-A'), lire('4-261068-A'); o = lambda x: (coups(x, .22, .10) or [0])[0]/SR; m = lambda x, r, l, hc: pb(vit(co(x, o(x), min(5, o(x)+l), .001, .3), r), hc)
    c = coups(H)[0]/SR; b = nor(vit(co(H, c, min(5, c+.42), .001, .2), .70)); ecr('platre', fin(echo(dur(mix(2.6, (b, 0, .85), (sub(.4, 130, 48), 0, .55), (nor(m(A, .52, .9, 3200)), .004, .60), (nor(m(B, .46, 1.1, 2600)), .010, .45), (nor(m(C, .60, 1.2, 3000)), .19, .26), (nor(pb(b, 900)), .21, .30)), 1.5), PIECE, .22)), .93)
def fouille():
    L = lire('3-94342-A'); K = lire('3-103401-A')
    for i, (a, b, z) in enumerate(((.05, 1.1, .3), (2.7, 3.7, 1.9))): ecr(f'fouille{i+1}', fin(echo(mix(1.5, (nor(bp(co(L, a, b, .04, .3), 500, 6500)), 0, .8), (nor(vit(co(K, z, z+.55, .02, .2), .9)), .35, .35), (sub(.09, 160, 80), .85, .4)), PIECE, .24)), q=72)
def telephone():   # le poste à cadran : un vrai mécanisme à deux timbres de laiton. Une sonnerie = 1,5 s, puis la cloche qui meurt
    x = ph(lire('3-139958-A'), 420); c = co(x, .62, 3.3, .004, .5); d = lire('3-132340-A'); k = co(ph(d, 420), .3, 1.84, .004, .02); y = mix(3.2, (nor(c), 0, .8), (nor(vit(c, 1.122)), .021, .50), (nor(k), 0, .10)); ecr('telephone', fin(echo(nor(pb(y, 8500)), COULOIR, .14)), .9, 112)
def tele():
    d = 6.; n = bruit(d+.5); t = T(d+.5); F = lire('4-143118-A'); x = ph(n, 1600)*.55+bp(n, 300, 900)*.25; x *= 1+.35*np.sin(PI2*50*t)+.25*np.interp(t, np.linspace(0, d+.5, 60), R.normal(size=60)); x = nor(x)*.55; cr = np.zeros(len(t)); cr[R.integers(0, len(t), 90)] = R.uniform(-1, 1, 90); x += bp(sg.fftconvolve(cr, np.exp(-np.arange(400)/60))[:len(t)], 400, 5000)*1.4; m = int(.5*SR); w = np.linspace(0, 1, m); y = x[:int(d*SR)].copy(); y[:m] = y[:m]*np.sqrt(w)+x[-m:]*np.sqrt(1-w); ecr('neige', np.concatenate([y, y[:SR]]), .6, 72)   # une boucle de 6 s, et une seconde de rab
    b = co(lire('2-118624-A'), .02, .20, .001, .1); z = T(1.3); ecr('eteint', fin(echo(mix(1.6, (nor(vit(b, 1.5)), 0, .8), (sub(.35, 90, 40), 0, .6), (np.sin(PI2*np.cumsum(300+9200*np.exp(-z*5))/SR)*np.exp(-z*4.2), .02, .16), (nor(ph(bruit(.5), 2500)*np.exp(-T(.5)*11)), .02, .22)), PIECE, .2)))
def lampe():
    t = T(2.3); on = np.repeat(R.random(60) < .62, len(t)//60+1)[:len(t)].astype(float); on = pb(on, 90); h = np.tanh(4*np.sin(PI2*100*t))+.5*np.sin(PI2*300*t)+.35*np.sin(PI2*700*t); F = nor(vit(co(lire('4-143118-A'), 2.0, 4.6, .02, .1), 1.1))[:len(t)]; cr = np.zeros(len(t)); cr[np.nonzero(np.abs(np.diff(on, prepend=0)) > .004)[0][::97]] = 1; y = nor(bp(h, 90, 3800)*on)*.5+np.pad(F, (0, len(t)-len(F)))*.5+nor(bp(sg.fftconvolve(cr, R.normal(size=500)*np.exp(-np.arange(500)/90))[:len(t)], 900, 7000))*.6; ecr('lampe', fin(echo(y, PIECE, .22)))
def camion():   # un jouet à friction sur le parquet, son petit deux-tons nasillard
    d = 4.; t = T(d); w = nor(vit(co(lire('3-96606-A'), 0, 5), 1.0))[:0]; roul = bp(bruit(d), 160, 900)*(1+.6*np.abs(np.sin(PI2*7.3*t)))+.5*bp(bruit(d), 1500, 3800)*np.abs(np.sin(PI2*31*t))**4; f = np.where((t*1.55).astype(int) % 2, 435., 488.)*1.5; p = np.cumsum(pb(f, 60))/SR; si = bp(np.sign(np.sin(PI2*p)), 700, 3200)*np.exp(-T(d)*0)*(.8+.2*np.sin(PI2*13*t)); m = np.minimum(1, t/.2)*np.minimum(1, (d-t)/.5); ecr('camion', fin(echo(dur((nor(roul)*.55+nor(si)*.34)*m, 1.3), PIECE, .26)))
def goutte(): 
    for i, (n, a) in enumerate((('4-188293-A', .32), ('3-156907-A', .40), ('4-188293-B', .82))): x = lire(n); c = coups(x, .4, .3)[0]/SR; ecr(f'goutte{i+1}', fin(echo(nor(vit(co(x, c, c+.32, .001, .15), .78)), LOIN, .34)), q=64)
def rire():
    x, y = lire('4-164243-A'), lire('1-72695-A'); ecr('rire1', fin(echo(nor(bp(vit(co(x, .1, 1.35, .01, .2), .97), 260, 4200)), LOIN, .62))); ecr('rire2', fin(echo(nor(bp(vit(co(x, 2.1, 3.2, .01, .3), .90), 260, 3600)), LOIN, .68)))
def boite():   # une boîte à musique : un air à nous, huit mesures, le ressort s'épuise
    A = [(76, 1), (72, 1), (69, 1), (71, 2), (68, 1), (69, 1), (72, 1), (76, 1), (77, 2), (76, 1), (74, 1), (71, 1), (68, 1), (72, 2), (69, 1), (65, 1), (69, 1), (68, 1), (69, 3)]; q = []; t = .1; s = .30
    for i, (m, l) in enumerate(A):
        for k, v in ((m, 1.), (m-12 if i % 3 == 0 else None, .5)):
            if k: f = 440*2**((k-69)/12)*2*R.uniform(.994, 1.004)*(1-.0016*i); q.append((nor(modes(1.9, (f, f*2.76, f*5.4), (1, .28, .09), (2.6, 6, 14))+.15*ph(bruit(1.9), 4000)*np.exp(-T(1.9)*300)), t+R.uniform(0, .012), v))
        t += s*l; s *= 1.022+.0032*i
    me = bp(bruit(t+1.5), 1800, 5000)*(np.sin(PI2*11*T(t+1.5))**8); ecr('boite', fin(echo(nor(mix(t+2, *q))+np.pad(nor(me)*.03, (0, max(0, int((t+2)*SR)-len(me))))[:int((t+2)*SR)], COULOIR, .34)))
def coeur(): 
    b = lambda d, a, z, k: sub(d, a, z)*k+pb(bruit(d), 130)*np.exp(-T(d)*22)*2.*k; ecr('coeur', fin(dur(nor(pb(mix(.62, (b(.24, 74, 40, 1), .005, 1), (b(.20, 88, 48, .75), .20, 1)), 420)), 3.2)), q=64)
def montee():   # après la clé : tout l'appartement aspire, puis rien
    d = 5.6; t = T(d); w = lire('5-179496-B'); w = np.concatenate([w, w[::-1]])[:len(t)]; k = nor(vit(lire('1-51805-G')[int(.1*SR):int(2.4*SR)], .42))[::-1]; h = vit(lire('2-54961-A')[int(.5*SR):int(3*SR)], .5)[::-1]; c = np.zeros(len(t))
    for f in (46.2, 49.0, 92.9, 98.4, 146.8, 155.5, 311, 329, 622, 667): c += np.sin(PI2*np.cumsum(f*(1+.10*(t/d)**2))/SR+R.uniform(0, 6))*(50/f)**.45
    y = mix(d, (nor(w), 0, .4), (nor(c), 0, .75), (k, d-len(k)/SR if len(k)/SR < d else 0, .35), (nor(h), max(0, d-len(h)/SR), .45))*(t/d)**2.2; y[-int(.02*SR):] *= np.linspace(1, 0, int(.02*SR)); e = echo(dur(nor(y), 1.6), LOIN, .22)[:int((d+2)*SR)]; e[int(d*SR):] *= np.linspace(1, 0, len(e)-int(d*SR))**2; ecr('montee', e)
def fond():   # 48 secondes en boucle : le vent dans la cage d'escalier, un bourdon qui respire, l'horloge derrière le mur, le bois qui travaille
    d, z = 48., 5.; n = int((d+z)*SR); t = np.arange(n)/SR; W = [nor(pb(lire(q), 900)) for q in ('5-179496-A', '3-117504-A', '3-117504-B')]; v = np.zeros(n); u = 0.; k = 0
    while u < d+z-1: x = vit(W[k % 3], .5); m = int(2.5*SR); e = np.ones(len(x)); e[:m] = np.sin(np.linspace(0, np.pi/2, m)); e[-m:] = np.cos(np.linspace(0, np.pi/2, m)); x = x*e; i = int(u*SR); l = min(len(x), n-i); v[i:i+l] += x[:l]; u += len(x)/SR-2.5; k += 1
    si = nor(bp(v, 250, 420, 1))*(.5+.5*np.sin(PI2*t/12)); b = sum(np.sin(PI2*f*t+p)*(.6+.4*np.sin(PI2*t*j/d)) *a for f, a, p, j in ((36.7, 1, 0, 5), (38.0, .8, 1, 7), (55.1, .55, 2, 3), (58.3, .4, 3, 8), (110.4, .12, 1, 4), (116.9, .10, 2, 6))); o = nor(v)*.30+si*.10+nor(b)*.42
    h = lire('1-62849-A'); c = coups(h, .4, .4); q = []; [q.append((nor(pb(co(h, c[i % 2]/SR, c[i % 2]/SR+.09, .001, .05), 1500)), .4+i, .055)) for i in range(int(d+z)-1)]
    for tt, nm, a, bb, r, vv in ((6.3, '3-103401-D', 0, 1.2, .5, .17), (15.1, '1-51805-C', .1, 1.6, .55, .12), (22.7, '3-180147-A', 1.0, 1.5, .5, .20), (30.4, '3-103401-A', 1.85, 2.8, .5, .15), (37.2, '4-205526-A', .9, 1.9, .55, .10), (42.6, '3-103401-D', 3.2, 4.1, .45, .16)): q.append((echo(nor(vit(co(lire(nm), a, bb, .02, .3), r)), LOIN, .75), tt, vv))
    o += mix(d+z, *q)[:n]; m = int(z*SR); w = np.linspace(0, 1, m); y = o[:int(d*SR)].copy(); y[:m] = y[:m]*np.sin(w*np.pi/2)+o[-m:]*np.cos(w*np.pi/2); ecr('fond', np.concatenate([y, y[:SR]]), .8, 72)
# ————————————————————————————————————————— le lavabo : le siphon qui remonte, le sang qui déborde (fins de chasse d'eau, eau versée, gorgées, une paille au fond d'un verre), ralentis pour l'épaisseur
BAIN = salle(.85, haut=6000, seed=9)
def _tuyau(x):   # la bonde et son siphon : deux résonances graves, l'aigu mangé
    return .80*nor(pb(x, 4200))+.45*nor(bp(x, 150, 330))+.35*nor(bp(x, 420, 760))
def _glous():
    q = [('5-202020-A', 2.84, 3.36, .60), ('5-202020-A', 3.30, 3.78, .52), ('5-197913-A', 3.64, 4.10, .60), ('5-197913-A', 4.02, 4.46, .50), ('4-172377-A', 2.14, 2.48, .46), ('4-168868-A', 1.86, 2.60, .52), ('4-168868-A', 2.60, 3.30, .46), ('4-168868-A', 3.05, 3.80, .55), ('4-188191-A', .34, .86, .50), ('1-87565-A', 1.36, 1.66, .50), ('1-87565-A', 2.77, 3.04, .46), ('1-87565-A', 4.13, 4.44, .52), ('2-122763-A', 3.96, 4.24, .50), ('4-210593-A', 2.52, 2.86, .50), ('1-28005-A', 2.14, 2.90, .55), ('1-28005-A', 3.0, 3.9, .50)]
    return [nor(_tuyau(ph(vit(co(lire(n), a, b, .008, .10), min(.82, r*1.32)), 60)), .8) for n, a, b, r in q]
def _nappe(src, d, r, grain=1.3):   # une matière continue faite de morceaux fondus
    o = np.zeros(int((d+3)*SR)); t = 0; k = 0
    while t < d: n, a, b = src[k % len(src)]; u = R.uniform(a, max(a+.01, b-grain*r)); y = vit(co(lire(n), u, min(4.99, u+grain*r), .001, .001), r); w = np.sin(np.linspace(0, np.pi, len(y)))**.7; i = int(t*SR); o[i:i+len(y)] += nor(y, 1)*w; t += grain*.42; k += 1
    return nor(o[:int(d*SR)], 1)
def lavabo():
    G = _glous(); d = 23.; t = T(d); q = []
    q += [(G[9], .15, .75), (G[4], .95, .60), (G[12], 2.0, .70), (G[0], 2.75, .72), (G[10], 3.75, .75), (G[8], 4.35, .62), (G[2], 5.1, .80), (G[5], 5.8, .72), (G[13], 6.6, .75), (G[1], 7.05, .82), (G[14], 7.7, .75), (G[3], 8.35, .85), (G[11], 8.85, .8), (G[7], 9.2, .85), (G[6], 9.75, .9), (G[0], 10.15, .9), (G[15], 10.7, .7)]
    q += [(G[12], 12.4, .5), (G[9], 13.9, .45), (G[2], 15.6, .42), (G[10], 17.8, .38), (G[4], 19.4, .3)]
    lit = pb(_nappe([('1-28005-A', .4, 1.85), ('5-202020-A', 2.8, 3.8), ('4-126046-A', 3., 4.9)], d, .46), 620); mont = np.clip(t/10.4, 0, 1)**1.6*np.clip((14-t)/3.5, 0, 1)
    eau = pb(_nappe([('1-51436-A', 1., 5.), ('4-182839-A', .8, 5.), ('4-168868-A', 0, 2.)], d, .58), 2600); cou = np.clip((t-10.3)/.5, 0, 1)*np.exp(-np.clip(t-11.6, 0, None)/4.2)*np.clip((22.6-t)/2, 0, 1)
    S = lire('4-174797-A'); P = lire('5-207781-A'); q += [(nor(pb(vit(co(S, .98, 1.9, .004, .5), .55), 2600)), 10.35, .85), (nor(pb(vit(co(P, .08, 1.9, .03, .8), .62), 2400)), 10.55, .60), (nor(pb(vit(co(S, 3.66, 4.5, .004, .5), .62), 2200)), 11.75, .38)]
    y = mix(d, *q)+lit*mont*.22+eau*cou*.40; ecr('lavabo', fin(echo(dur(nor(ph(y, 45)), 1.35), BAIN, .13))[:int(23.2*SR)], .94, 96)
def glou():
    G = _glous(); [ecr(f'glou{i+1}', fin(echo(dur(mix(2.2, *((G[k], .02+t, v) for k, t, v in L)), 1.2), BAIN, .14)), .9) for i, L in enumerate((((12, 0, .9), (4, .42, .6)), ((9, 0, .9), (2, .5, .6)), ((10, 0, .9),), ((13, 0, .8), (8, .5, .7))))]
def vidange():   # on tire la bonde : ça descend en tournant, puis le dernier hoquet
    G = _glous(); d = 3.4; t = T(d); e = pb(_nappe([('1-28005-A', .4, 1.85), ('5-202020-A', 2.8, 3.8), ('5-197913-A', .85, 1.8)], d, .62, .9), 2200)*np.clip(t/.25, 0, 1)*np.clip((2.3-t)/1.1, 0, 1)
    ecr('vidange', fin(echo(dur(mix(d, (e, 0, .42), (G[2], .5, .5), (G[0], 1.15, .7), (G[3], 1.7, .9), (G[1], 2.2, .75)), 1.3), BAIN, .14)), .92)
for f in (grince, claque, coup, frappe, pas, gratte, craque, ha, rale, sursaut, tonnerre, cle, serrure, verrou, fer, hurle, braise, platre, fouille, telephone, tele, lampe, camion, goutte, rire, boite, coeur, montee, fond, lavabo, glou, vidange):
    if len(sys.argv) < 4 or f.__name__ in sys.argv[3:]: f()

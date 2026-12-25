# Les peintures du Nautilus, faites pour le jeu : le grand tapis, la mappemonde, les plans du navire, la carte du globe, quatre marines à l'huile, la rose des vents de marqueterie, les cadrans, le portulan, la partition, le médaillon, les dos de livres
#   python nautilus_peint.py <dossier des matières>     Planche 2048 × 2048 (dessinée en double)
import sys, os, json, numpy as np, math
from math import sin, cos, pi
from PIL import Image, ImageDraw, ImageFilter, ImageFont
OUT = sys.argv[1]; K = 2; R = np.random.default_rng(1867); FD = '/usr/share/fonts/truetype/'
pol = lambda t, s='BoldItalic': ImageFont.truetype(FD+'freefont/FreeSerif%s.ttf' % s, int(t*K))
PL = Image.new('RGB', (2048, 2048), (90, 60, 40))
def bruit(h, w, f, o=5, g=None):   # du bruit fractal, de 0 à 1
    g = g or R; A = np.zeros((h, w)); s = 0
    for k in range(o):
        n = max(2, int(f*2**k)); m = max(2, int(f*2**k*w/h)); q = np.asarray(Image.fromarray(g.random((n+1, m+1)).astype('f4')).resize((w, h), Image.BICUBIC)); A += q*.5**k; s += .5**k
    A /= s; return np.clip((A-A.min())/(np.ptp(A)+1e-9), 0, 1)
def feuille_(w, h, c=(228, 208, 164), vieux=1.): # un vieux papier
    B = bruit(h*K, w*K, 3)[..., None]; F = bruit(h*K, w*K, 40, 3)[..., None]; y, x = np.mgrid[-1:1:h*K*1j, -1:1:w*K*1j]; b = np.clip(np.maximum(abs(x), abs(y))**8+.35*np.hypot(x, y)**4*.4, 0, 1)[..., None]*vieux; A = np.array(c)*(1-.18*(B-.4)-.10*(F-.5)); A = A*(1-.55*b)+np.array([120, 74, 34])*.55*b; I = Image.fromarray(np.clip(A, 0, 255).astype('u1')); return I, ImageDraw.Draw(I, 'RGBA')
def poser_(I, x, y, w, h): PL.paste(I.convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
k_ = lambda P: [(x*K, y*K) for x, y in P]
def trait(d, P, c, e): d.line(k_(P), fill=c, width=max(1, int(e*K)), joint='curve')
def rond(d, x, y, r, f=None, o=None, e=1, ry=None): ry = ry or r; d.ellipse([(x-r)*K, (y-ry)*K, (x+r)*K, (y+ry)*K], fill=f, outline=o, width=max(1, int(e*K)))
def vol(x, y, r, a0, s, n=30, tours=1.4): return [(x+r*(1-t)**1.1*cos(a0+s*t*tours*2*pi), y+r*(1-t)**1.1*sin(a0+s*t*tours*2*pi)) for t in np.linspace(0, .97, n)]
# ------------------------------------------------ le tapis : la mer brodée — champ grenat, médaillon bleu nuit au nautile d'or, bordures à vagues et à poulpes
def tapis(w=1200, h=800):
    I = Image.new('RGB', (w*K, h*K), (112, 20, 28)); d = ImageDraw.Draw(I); OR, CR, BL, BN, VT, RO = (206, 158, 72), (232, 214, 172), (38, 66, 104), (18, 30, 58), (58, 104, 92), (112, 20, 28)
    for m, c in ((0, BN), (16, OR), (20, BN), (26, (146, 34, 36)), (52, OR), (56, BL), (128, OR), (133, BN), (139, CR), (142, (146, 34, 36)), (162, OR), (166, RO)): d.rectangle([m*K, m*K, (w-m)*K-1, (h-m)*K-1], fill=c)
    # la bordure large : une vague qui court, des coquilles dans chaque creux
    def bord(x0, y0, ux, uy, L):
        n = round(L/64); p = L/n; X = lambda a, b: (x0+ux*a-uy*b, y0+uy*a+ux*b)
        for i in range(n):
            a = i*p; trait(d, [X(a+p*t, 72-26*sin(t*2*pi)) for t in np.linspace(0, 1, 24)], OR, 4); trait(d, [X(a+p*t, 72-26*sin(t*2*pi)+7) for t in np.linspace(0, 1, 24)], VT, 3)
            for s, q in ((1, .25), (-1, .75)):
                cx, cy = X(a+p*q, 72+s*13); [trait(d, [(cx, cy), (cx+13*cos(b), cy+13*sin(b))], CR if j % 2 else OR, 3) for j, b in enumerate(np.linspace(0, 2*pi, 11)[:-1])]; rond(d, cx, cy, 4.5, (146, 34, 36)); V = [X(a+p*q+u, 72-s*(24)+v) for u, v in ((0, -4), (0, 4))]; [rond(d, *v, 3, CR) for v in V]
    for a in ((74, 20, 1, 0, w-148), (w-20, 74, 0, 1, h-148), (w-74, h-20, -1, 0, w-148), (20, h-74, 0, -1, h-148)): bord(*a)
    for x in (92, w-92):
        for y in (92, h-92): rond(d, x, y, 34, BN, OR, 4); [trait(d, [(x, y), (x+27*cos(b), y+27*sin(b))], OR if i % 2 else CR, 5) for i, b in enumerate(np.arange(8)*pi/4)]; rond(d, x, y, 9, (146, 34, 36), OR, 2)
    for L, q in (((w, 39), 0), ((w, h-39), 0), ((39, h), 1), ((w-39, h), 1)):   # le petit galon : des perles et des losanges
        n = int((w if not q else h)/22)
        for i in range(2, n-2): a = (i+.5)*22; x, y = (a, L[1]) if not q else (L[0], a); d.polygon(k_([(x-7, y), (x, y-7), (x+7, y), (x, y+7)]), fill=OR if i % 2 else VT); rond(d, x, y, 2.4, CR)
    # le champ : des rinceaux d'algues d'or, symétriques
    def sym(f):
        for sx in (1, -1):
            for sy in (1, -1): f(lambda x, y: (w/2+sx*x, h/2+sy*y))
    def algues(M):
        def tige(P, c, e): Q = np.array(P, float); t = np.linspace(0, 1, 60); i = t*(len(Q)-1); trait(d, [M(np.interp(j, range(len(Q)), Q[:, 0]), np.interp(j, range(len(Q)), Q[:, 1])) for j in i], c, e)
        for x, y, r, a, s in ((120, 205, 46, 2.6, 1), (215, 190, 44, -.6, -1), (310, 215, 38, 2.4, 1), (385, 150, 46, 3.2, -1), (392, 55, 40, 1.4, 1), (300, 120, 34, .2, 1), (230, 95, 26, 2, -1)):
            P = vol(x, y, r, a, s); trait(d, [M(*p) for p in P], OR, 4.5); trait(d, [M(*p) for p in vol(x, y, r*.86, a, s)], (150, 100, 44), 1.6)
            for j in range(4, 24, 3): u, v = P[j]; n = np.array([u-x, v-y]); n = n/(np.hypot(*n)+1e-6); q = r*(1-j/30)*.42+5; d.polygon(k_([M(u, v), M(u+n[0]*q*.6-n[1]*q*.45, v+n[1]*q*.6+n[0]*q*.45), M(u+n[0]*q, v+n[1]*q), M(u+n[0]*q*.4+n[1]*q*.3, v+n[1]*q*.4-n[0]*q*.3)]), fill=(VT, BL, VT, CR)[j % 4])
            rond(d, *M(x, y), 6, CR, OR, 2)
        for x, y in ((165, 140), (262, 160), (345, 185), (350, 95), (415, 205), (95, 160), (425, 105)): [rond(d, *M(x+6*cos(b), y+6*sin(b)), 4, (188, 74, 60)) for b in np.arange(5)*2*pi/5]; rond(d, *M(x, y), 3.2, CR)
    sym(algues)
    for rx, ry, c in ((232, 150, OR), (226, 145, BN), (212, 134, CR), (209, 131, BL), (176, 108, OR), (172, 105, BN)): d.polygon(k_([(w/2+rx*(1+.055*cos(16*a))*cos(a), h/2+ry*(1+.055*cos(16*a))*sin(a)) for a in np.linspace(0, 2*pi, 400)]), fill=c)
    for i in range(32): a = i*2*pi/32; rond(d, w/2+194*cos(a), h/2+121*sin(a), 5.5, OR if i % 2 else (188, 74, 60), CR, 1)
    q = lambda a: 92*math.exp(.21*(a-0)*1.0)/math.exp(.21*4.6*pi/2*1.0)   # le nautile : la spirale et ses cloisons
    A = np.linspace(-2.6*pi, .62*pi+pi, 240); r = 96*np.exp(.178*(A-A[-1])); P = [(w/2-6+u*cos(a), h/2+6+u*sin(a)*.96) for u, a in zip(r, A)]; P2 = [(w/2-6+u*.33*cos(a), h/2+6+u*.33*sin(a)*.96) for u, a in zip(r, A)]; d.polygon(k_(P[-125:]+P[-125:][::-1][:1]), fill=(196, 146, 66))
    for i in range(16, 239, 9): trait(d, [P[i], ((P[i][0]*.45+P[max(0, i-68)][0]*.55)+4, (P[i][1]*.45+P[max(0, i-68)][1]*.55)), P[max(0, i-74)]], BN, 2.2)
    trait(d, P, CR, 5); trait(d, [P[-1], (w/2-6+20, h/2+2)], CR, 5)
    A_ = np.asarray(I.resize((w, h), Image.LANCZOS), float); j, i = np.mgrid[0:h, 0:w]; n = R.normal(0, 1, (h, w)); A_ *= (.90+.10*((j % 3) != 0)*((i % 2) == 0)+.05*n)[..., None]; A_ *= (1-.16*(bruit(h, w, 5)-.4)-.10*(np.asarray(Image.fromarray(R.random((h//2, 24)).astype('f4')).resize((w, h)))-.5))[..., None]; return Image.fromarray(np.clip(A_, 0, 255).astype('u1'))
# ------------------------------------------------ les cartes
CONT = json.load(open(os.environ.get('CONT', os.path.dirname(os.path.abspath(__file__))+'/continents.json')))
def cote(P, n=4, e=.16):   # des côtes découpées : on brise chaque segment
    g = np.random.default_rng(3); P = [np.array(p, float) for p in P]+[np.array(P[0], float)]
    for k in range(n):
        O = []
        for a, b in zip(P, P[1:]): t = b-a; O += [a, (a+b)/2+np.array([-t[1], t[0]])*g.normal(0, e)]
        P = O+[P[-1]]
    return P[:-1]
COTES = [cote(P) for P in CONT]; TERRE = ((214, 190, 128), (196, 196, 132), (222, 176, 142), (206, 182, 118), (188, 186, 126), (222, 214, 186), (226, 220, 200))
def mappemonde(w=848, h=560):
    I, d = feuille_(w, h); ENC = (66, 40, 20); r = h*.355; cy = h*.555
    for m, e in ((8, 3), (13, 1), (26, 1)): d.rectangle([m*K, m*K, (w-m)*K, (h-m)*K], outline=ENC, width=int(e*K))
    for i in range(int((w-52)/14)): d.rectangle([(26+i*14)*K, 14*K, (26+i*14+7)*K, 26*K], fill=(*ENC, 190)); d.rectangle([(26+i*14)*K, (h-26)*K, (26+i*14+7)*K, (h-14)*K], fill=(*ENC, 190))
    for cx, l0 in ((w*.262, -90), (w*.738, 70)):
        def pr(lo, la): L, P = math.radians(lo-l0), math.radians(la); return cos(P)*sin(L), sin(P), cos(P)*cos(L)
        rond(d, cx, cy, r+12, (206, 176, 116), ENC, 2); rond(d, cx, cy, r, (176, 186, 164), ENC, 2.4); C = Image.new('L', I.size); ImageDraw.Draw(C).ellipse([(cx-r)*K, (cy-r)*K, (cx+r)*K, (cy+r)*K], fill=255); J = I.copy(); e = ImageDraw.Draw(J, 'RGBA')
        for i in range(260): a, b = R.uniform(0, 2*pi), R.uniform(0, 1)**.5*r; x, y = cx+b*cos(a), cy+b*sin(a); trait(e, [(x-5, y), (x-2, y-2), (x+1, y), (x+4, y-1.5)], (70, 90, 90, 90), .8)
        for q, P in enumerate(COTES):
            V = [pr(lo, la) for lo, la in P]; V = [(x, y) if z > 0 else (x/(math.hypot(x, y)+1e-6), y/(math.hypot(x, y)+1e-6)) for x, y, z in V] if any(z > 0 for *_, z in V) else []
            if len(V) < 3: continue
            U = [(cx+x*r, cy-y*r) for x, y in V]
            for g, a in ((9, 40), (6, 60), (3, 90)): trait(e, U+U[:1], (60, 84, 84, a), g)
            e.polygon(k_(U), fill=TERRE[q % 7]); trait(e, U+U[:1], ENC, 1.3); b = np.array(U); m, M = b.min(0), b.max(0)
            for _ in range(int(np.prod(M-m)/420)):   # de petites montagnes, des forêts
                x, y = R.uniform(m, M); px = J.getpixel((int(np.clip(x*K, 0, w*K-1)), int(np.clip(y*K, 0, h*K-1))))
                if abs(px[0]-TERRE[q % 7][0])+abs(px[2]-TERRE[q % 7][2]) < 8: trait(e, [(x-4, y+2), (x, y-3), (x+4, y+2)], (90, 60, 34), .9); trait(e, [(x, y-3), (x+1.5, y+1)], (90, 60, 34), .8)
        for la in range(-75, 90, 15): trait(e, [(cx+x*r, cy-y*r) for x, y, z in (pr(lo, la) for lo in np.linspace(l0-90, l0+90, 60))], (90, 60, 34, 90) if la else (150, 40, 30, 200), .7 if la else 1.4)
        for lo in range(l0-90, l0+91, 15): trait(e, [(cx+x*r, cy-y*r) for x, y, z in (pr(lo, la) for la in np.linspace(-90, 90, 60))], (90, 60, 34, 90), .7)
        I.paste(J, mask=C); d = ImageDraw.Draw(I, 'RGBA'); rond(d, cx, cy, r, None, ENC, 2.4)
        for i in range(72): a = i*pi/36; trait(d, [(cx+(r+(5 if i % 2 else 2))*cos(a), cy+(r+(5 if i % 2 else 2))*sin(a)), (cx+(r+11)*cos(a), cy+(r+11)*sin(a))], ENC, 1.6 if i % 6 == 0 else .8)
    for x, y, t in ((w*.5, h*.165, 'MAPPEMONDE'), ): d.rounded_rectangle([(x-168)*K, (y-52)*K, (x+168)*K, (y+4)*K], 16*K, fill=(196, 158, 92), outline=ENC, width=2*K); d.text((x*K, (y-24)*K), t, font=pol(40), fill=ENC, anchor='mm')
    d.text((w/2*K, (h*.196)*K), 'des routes sous-marines du Nautilus', font=pol(17, 'Italic'), fill=ENC, anchor='mm')
    for x, y, t in ((w*.5, h*.86, 28), ): [d.polygon(k_([(x, y), (x+t*.24*cos(a+pi/8), y+t*.24*sin(a+pi/8)), (x+t*(1 if i % 2 == 0 else .62)*cos(a), y+t*(1 if i % 2 == 0 else .62)*sin(a))]), fill=(150, 44, 32) if i % 2 == 0 else ENC) for i, a in enumerate(np.arange(8)*pi/4)]; rond(d, x, y, t+4, None, ENC, 1.4)
    P = [(w*.10, h*.42), (w*.19, h*.52), (w*.27, h*.66), (w*.36, h*.60), (w*.40, h*.46)]; Q = np.array(P); t = np.linspace(0, 4, 60); [trait(d, [(np.interp(a, range(5), Q[:, 0]), np.interp(a, range(5), Q[:, 1])+5*sin(a*3)), (np.interp(a+.04, range(5), Q[:, 0]), np.interp(a+.04, range(5), Q[:, 1])+5*sin(a*3+.12))], (160, 30, 24), 2.4) for a in t[::2]]
    return I
def globe(w=1024, h=512):
    I, d = feuille_(w, h, (170, 176, 150), .0); ENC = (62, 38, 18)
    for q, P in enumerate(COTES):
        U = [((lo+180)/360*w, (90-la)/180*h) for lo, la in P]; [trait(d, U+U[:1], (60, 84, 84, a), g) for g, a in ((12, 40), (7, 60), (4, 90))]; d.polygon(k_(U), fill=TERRE[q % 7]); trait(d, U+U[:1], ENC, 1.5)
    for lo in range(0, 360, 15): trait(d, [(lo/360*w, 0), (lo/360*w, h)], (90, 60, 34, 120), 1)
    for la in range(-75, 90, 15): trait(d, [(0, (90-la)/180*h), (w, (90-la)/180*h)], (90, 60, 34, 120) if la else (160, 40, 30), 1 if la else 2.4)
    for t, lo, la in (('OCÉAN PACIFIQUE', -150, 5), ('OCÉAN ATLANTIQUE', -35, 25), ('MER DES INDES', 78, -22), ('AFRIQUE', 20, 8), ('EUROPE', 22, 50), ('ASIE', 95, 48), ('AMÉRIQUE', -100, 42)): d.text(((lo+180)/360*w*K, (90-la)/180*h*K), t, font=pol(15, 'Italic'), fill=ENC, anchor='mm')
    return I
def plan(k, w=424, h=300):   # l'encre brune : l'élévation et le pont, ou les coupes
    I, d = feuille_(w, h, (222, 200, 154)); E = (74, 44, 22); [trait(d, [(x, 8), (x, h-8)], (110, 74, 40, 46), .6) for x in range(8, w, 16)]; [trait(d, [(8, y), (w-8, y)], (110, 74, 40, 46), .6) for y in range(8, h, 16)]
    def coque(cx, cy, L, r, dessus):
        X = np.linspace(0, 1, 60); H = r*np.sin(pi*X**.92)**.62; f = lambda s: [(cx-L/2+L*x, cy+s*y) for x, y in zip(X, H)]; d.polygon(k_(f(-1)+f(1)[::-1]), fill=(150, 92, 52, 70)); trait(d, f(-1), E, 1.5); trait(d, f(1), E, 1.5); [trait(d, [(cx-L/2+L*x, cy-y), (cx-L/2+L*x, cy+y)], (*E, 150), .7) for x, y in zip(X[3::4], H[3::4])]; trait(d, [(cx-L*.55, cy), (cx+L*.64, cy)], (*E, 160), .7)
        trait(d, [(cx+L*.49, cy-3), (cx+L*.63, cy), (cx+L*.49, cy+3)], E, 1.3); [trait(d, [(cx-L*.5, cy), (cx-L*.545, cy+s*r*.7), (cx-L*.525, cy+s*r*.72), (cx-L*.48, cy+s*r*.1)], E, 1.2) for s in (1, -1)]; rond(d, cx-L*.02, cy, r*.55, (240, 224, 180), E, 1.3) if not dessus else None
        if not dessus: trait(d, [(cx+L*.2+r*.55*cos(a), cy-r*.95+r*.5*sin(a)) for a in np.linspace(pi, 2*pi, 12)], E, 1.3); [rond(d, cx-L*.36+i*L*.075, cy+r*.1, 2.2, None, E, .9) for i in range(4)]
        [trait(d, [(cx-L*.4+i*L*.1, cy-r*.35), (cx-L*.4+i*L*.1+L*.05, cy-r*.35)], (*E, 130), .7) for i in range(8)]
    if k == 0: coque(w*.46, h*.38, w*.68, 34, 0); coque(w*.46, h*.70, w*.68, 27, 1)
    else:
        for i in range(3):
            x, y, r = w*(.19+.31*i), h*.44, 48-5*i; rond(d, x, y, r, (150, 92, 52, 60), E, 1.6); rond(d, x, y, r-4, None, E, .8); trait(d, [(x-r*.92, y+r*.38), (x+r*.92, y+r*.38)], E, 1.2); trait(d, [(x-r*.95, y-r*.3), (x+r*.95, y-r*.3)], (*E, 150), .8); [trait(d, [(x+r*cos(a), y+r*sin(a)), (x+(r-7)*cos(a), y+(r-7)*sin(a))], E, .9) for a in np.arange(16)*pi/8]; [d.rectangle([(x+u-6)*K, (y+r*.38-13)*K, (x+u+6)*K, (y+r*.38)*K], outline=E, width=K) for u in (-20, 0, 20)]
        coque(w*.5, h*.80, w*.6, 17, 0)
    d.text((w/2*K, 24*K), ('Élévation & pont du « Nautilus »', 'Coupes de la coque')[k], font=pol(19), fill=E, anchor='mm'); d.text(((w-22)*K, (h-18)*K), 'Cap. N. — 1867', font=pol(11, 'Italic'), fill=E, anchor='rm'); d.rectangle([7*K, 7*K, (w-7)*K, (h-7)*K], outline=E, width=2*K); [trait(d, [(30+i*20, h-20), (50+i*20, h-20)], E, 4 if i % 2 else 1.4) for i in range(5)]; return I
def portulan(w=512, h=396):   # la carte marine de la table : les lignes de vent, la côte, les sondes
    I, d = feuille_(w, h, (232, 214, 172)); E = (70, 42, 22); N_ = [(w*.3, h*.62), (w*.72, h*.3), (w*.8, h*.78)]
    for x, y in N_: [trait(d, [(x, y), (x+700*cos(a), y+700*sin(a))], (150, 50, 40, 90) if i % 4 == 0 else (90, 70, 40, 70), .7) for i, a in enumerate(np.arange(32)*pi/16)]
    P = cote([(0, 0), (w*.62, 0), (w*.50, h*.16), (w*.36, h*.22), (w*.28, h*.40), (w*.12, h*.46), (0, h*.60)], 6, .13); [trait(d, P+P[:1], (60, 90, 96, a), g) for g, a in ((22, 34), (14, 44), (7, 70))]; d.polygon(k_(P), fill=(216, 186, 124)); trait(d, P+P[:1], E, 1.6)
    J = cote([(w*.55, h*.55), (w*.63, h*.50), (w*.67, h*.60), (w*.59, h*.66)], 5, .15); [trait(d, J+J[:1], (60, 90, 96, a), g) for g, a in ((14, 40), (7, 70))]; d.polygon(k_(J), fill=(206, 170, 110)); trait(d, J+J[:1], E, 1.4)
    for _ in range(90): x, y = R.uniform(w*.3, w-20), R.uniform(h*.3, h-20); d.text((x*K, y*K), str(R.integers(12, 480)), font=pol(8, 'Italic'), fill=(*E, 170), anchor='mm')
    x, y = N_[2]; [d.polygon(k_([(x, y), (x+9*cos(a+pi/16), y+9*sin(a+pi/16)), (x+q*cos(a), y+q*sin(a)), (x+9*cos(a-pi/16), y+9*sin(a-pi/16))]), fill=c) for i, a in enumerate(np.arange(16)*pi/8) for q, c in (((40, (150, 44, 32)) if i % 4 == 0 else (30, (44, 74, 96)) if i % 2 == 0 else (20, E)),)]; rond(d, x, y, 43, None, E, 1.2)
    Q = [(w*.36, h*.86), (w*.45, h*.74), (w*.52, h*.72), (w*.60, h*.76), (w*.70, h*.62), (w*.62, h*.44), (w*.72, h*.3)]; q = np.array(Q); t = np.arange(0, 6, .1); [trait(d, [tuple(np.interp(a, range(7), q[:, j]) for j in (0, 1)), tuple(np.interp(a+.055, range(7), q[:, j]) for j in (0, 1))], (170, 28, 22), 2.4) for a in t]; d.text((w*.20*K, h*.17*K), 'TERRA', font=pol(24, 'Italic'), fill=E, anchor='mm'); d.text((w*.47*K, h*.90*K), 'Atlantis ?', font=pol(20), fill=(150, 30, 24), anchor='mm'); return I
# ------------------------------------------------ les marines, à l'huile
_t = open(os.path.dirname(os.path.abspath(__file__))+'/toiles.py').read(); _a = _t.index('def fl('); _b = _t.index('def vue('); exec(_t[_a:_b])
def marine(k, w=512, h=340):
    y, x = np.mgrid[0:h, 0:w]; hz = int(h*(.56, .60, .52, .64)[k]); u = np.clip(y/hz, 0, 1)[..., None]; N = bruit(h, w, 3, 6); C = (((38, 50, 74), (112, 118, 122), (214, 176, 116)), ((96, 60, 66), (226, 128, 70), (255, 214, 132)), ((20, 30, 60), (52, 80, 120), (150, 178, 190)), ((70, 100, 130), (150, 178, 190), (244, 226, 188)))[k]; c = [np.array(q, float) for q in C]
    S = c[0]*(1-u)**1+c[1]*u; S = S*(1-u**4)+c[2]*u**4; n = np.clip((N-.48)*3.2, 0, 1)[..., None]; S = S*(1-.75*n)+(c[2]*(1-.5*u)*.9+np.array([30, 28, 34])*u*.5)*.75*n; n2 = np.clip((bruit(h, w, 5, 5)-.55)*4, 0, 1)[..., None]; S = S*(1-.5*n2)+c[0]*.55*.5*n2; sx, sy = ((.72, .34), (.30, .86), (.66, .26), (.24, .5))[k]; sx, sy = sx*w, sy*hz
    g = np.exp(-((x-sx)**2+(y-sy)**2)/(2*(26, 40, 20, 34)[k]**2))[..., None]; S += (c[2]+30)*g*(.5, .8, .9, .6)[k]
    v = np.clip((y-hz)/(h-hz), 0, 1)[..., None]; W_ = bruit(h, w, 6, 5); om = np.sin((y-hz)**.72*(2.2, 1.6, 1.8, 1.7)[k]+N*9+x*.02+W_*5)[..., None]; M_ = c[1]*.55*(1-v)+np.array(((14, 34, 40), (40, 30, 46), (8, 18, 40), (24, 62, 74))[k])*v; M_ = M_*(1+.28*om)+c[2]*.34*np.clip(om-.62, 0, 1)*2; r = np.exp(-((x-sx)/(18+50*v[..., 0]))**2)[..., None]; M_ += c[2]*r*(.25+.45*np.clip(om, 0, 1)); A = np.where(y[..., None] < hz, S, M_)
    I = Image.fromarray(np.clip(A, 0, 255).astype('u1')).resize((w*2, h*2)); d = ImageDraw.Draw(I, 'RGBA'); f = lambda P, col: d.polygon([(a*2, b*2) for a, b in P], fill=col); l = lambda P, col, e: d.line([(a*2, b*2) for a, b in P], fill=col, width=int(e*2))
    def navire(cx, cy, s, inc, voi, co=(30, 20, 16)):
        q = lambda a, b: (cx+s*(a*cos(inc)-b*sin(inc)), cy-s*(b*cos(inc)+a*sin(inc))); f([q(*p) for p in ((-52, 8), (-48, -10), (38, -12), (52, 10), (40, 6), (-36, 5), (-40, 14), (-52, 14))], co); l([q(-49, 2), q(47, 3)], (190, 150, 90, 200), 1.2*s**.5); [f([q(-40+i*8, -3), q(-36+i*8, -3), q(-36+i*8, 0), q(-40+i*8, 0)], (12, 8, 8)) for i in range(10)]; l([q(48, 9), q(78, 22)], co, 2*s)
        for mx, H in ((-30, 74), (0, 90), (28, 78)):
            l([q(mx, 0), q(mx, H)], co, 2.2*s)
            for i, (b, e, lg) in enumerate(((.10, .40, 21), (.43, .68, 17), (.71, .90, 12))): P = [q(mx-lg, H*e), q(mx+lg, H*e), q(mx+lg*1.15+5, H*(b+e)/2-1), q(mx+lg*1.1, H*b), q(mx-lg*1.1, H*b), q(mx-lg*.9+5, H*(b+e)/2)]; f(P, voi); f([P[1], P[2], P[3], q(mx+lg*.4, H*b), q(mx+lg*.6, H*e)], (0, 0, 0, 50))
            l([q(mx-14, 0), q(mx, H*.9), q(mx+14, 0)], (*co, 160), .7)
        f([q(30, 60), q(76, 21), q(46, 14)], voi)
    if k == 0: navire(w*.36, h*.60, 1.25, .16, (206, 190, 160, 250)); [f([(a, h*.62), (a+70, h*.62-R.uniform(20, 46)), (a+150, h*.63), (a+120, h*.70), (a+20, h*.70)], (20, 44, 50, 190)) for a in (90, 210, 20)]; [l([(a, b), (a+R.uniform(10, 40), b-R.uniform(-3, 9))], (226, 232, 226, 170), 1.8) for a, b in zip(R.uniform(60, 330, 80), R.normal(h*.635, 9, 80))]
    if k == 1: navire(w*.62, h*.62, 1.05, .0, (96, 52, 44, 250)); navire(w*.16, h*.605, .42, 0, (120, 70, 56, 240)); navire(w*.88, h*.60, .3, 0, (140, 84, 60, 230))
    if k == 2: f([(w*.02, h*.54), (w*.06, h*.40), (w*.16, h*.34), (w*.24, h*.42), (w*.30, h*.54)], (12, 14, 22)); f([(w*.135, h*.36), (w*.148, h*.10), (w*.182, h*.10), (w*.195, h*.36)], (150, 150, 158)); f([(w*.14, h*.10), (w*.19, h*.10), (w*.165, h*.045)], (90, 30, 26)); f([(w*.165, h*.075), (w, h*.0), (w, h*.20)], (255, 236, 170, 70)); f([(w*.165, h*.075), (w, h*.06), (w, h*.14)], (255, 244, 200, 90)); d.ellipse([(w*.165-7)*2, (h*.075-7)*2, (w*.165+7)*2, (h*.075+7)*2], fill=(255, 250, 220)); [l([(a, b), (a+R.uniform(6, 26), b-3)], (200, 214, 230, 180), 1.6) for a, b in zip(R.uniform(0, w*.34, 60), R.normal(h*.55, 5, 60))]
    if k == 3:   # la baleine blanche et la chaloupe
        f([(w*.52+u, v_) for u, v_ in ((-90, h*.72), (-70, h*.60), (-20, h*.50), (40, h*.50), (95, h*.60), (120, h*.72))], (206, 210, 204)); f([(w*.52+u, v_) for u, v_ in ((-90, h*.72), (-60, h*.67), (30, h*.64), (120, h*.72))], (120, 136, 140)); d.ellipse([(w*.52-44)*2, h*.60*2, (w*.52-36)*2, (h*.60+7)*2], fill=(20, 20, 26)); [l([(w*.50+q*.2, h*.50), (w*.50+q*.6, h*.36), (w*.50+q*1.5, h*.30)], (240, 246, 246, 190), 3) for q in (-16, -8, 0, 8, 16)]; f([(w*.12, h*.76), (w*.32, h*.74), (w*.30, h*.82), (w*.15, h*.83)], (56, 32, 20)); [(l([(w*(.15+.035*i), h*.755), (w*(.15+.035*i)+4, h*.69)], (30, 24, 26), 6), d.ellipse([(w*(.15+.035*i)-1)*2, h*.655*2, (w*(.15+.035*i)+9)*2, (h*.655+11)*2], fill=(190, 140, 110)), l([(w*(.16+.035*i), h*.74), (w*(.12+.045*i), h*.86)], (120, 84, 50), 1.6)) for i in range(4)]; navire(w*.86, h*.60, .55, .05, (220, 206, 176, 250))
    O = peindre(np.asarray(I.resize((w, h), Image.LANCZOS), float), w, h, 'midi', .55); O = np.clip(O.astype(float)*np.array([.96, .90, .78]), 0, 255); return Image.fromarray(O.astype('u1'))
# ------------------------------------------------ la marqueterie : la rose des vents (448²) et le carreau de parquet (396²)
def bois(P, d, c, a, n=26):   # une pièce de bois : sa teinte, son fil dans la direction a
    q = np.array(P, float); m, M = q.min(0), q.max(0); L = Image.new('L', d.im.size if False else TAI, 0); ImageDraw.Draw(L).polygon(k_(P), fill=255); w, h = int((M[0]-m[0])*K)+2, int((M[1]-m[1])*K)+2
    if w < 3 or h < 3: return
    y, x = np.mgrid[0:h, 0:w]; t = x*-sin(a)+y*cos(a); s = x*cos(a)+y*sin(a); g = np.sin(t*.55/K*2+3*np.sin(s*.012/K*2+R.uniform(0, 6))+R.uniform(0, 6))*.5+.5; f = R.random(4000)[(np.abs(t*2).astype(int)+R.integers(0, 999)) % 4000]; T = np.array(c)*(1+R.normal(0, .05))*(.86+.16*g+.14*f)[..., None]; C = Image.fromarray(np.clip(T, 0, 255).astype('u1')); CUR.paste(C, (int(m[0]*K), int(m[1]*K)), L.crop((int(m[0]*K), int(m[1]*K), int(m[0]*K)+w, int(m[1]*K)+h))); trait(ImageDraw.Draw(CUR), P+P[:1], (34, 18, 10), .9)
ACJ, PAL, CIT, EBN, NOY = (134, 66, 34), (92, 42, 26), (212, 160, 84), (44, 26, 20), (150, 92, 50)
def rose(w=448):
    global CUR, TAI; CUR = Image.new('RGB', (w*K, w*K), PAL); TAI = CUR.size; c = w/2; p = lambda r, a: (c+r*cos(a), c+r*sin(a)); bois([(0, 0), (w, 0), (w, w), (0, w)], None, PAL, 0)
    for i in range(48): a, b = i*pi/24, (i+1)*pi/24; bois([p(214, a), p(214, b), p(196, b), p(196, a)], None, CIT if i % 2 else EBN, a+pi/2)
    for i in range(32): a, b = i*pi/16, (i+1)*pi/16; bois([p(196, a), p(196, b), p(168, b), p(168, a)], None, ACJ if i % 2 else NOY, a)
    for i in range(24): a = i*pi/12; bois([p(168, a), p(168, a+pi/12), (c, c)], None, PAL if i % 2 else (112, 54, 30), a)
    for L, l, o in ((118, 26, pi/16), (118, 26, 3*pi/16), (146, 34, pi/8), (164, 44, 0)):
        for i in range(8 if o in (pi/16, 3*pi/16) else 8 if o else 4):
            a = o+i*(pi/4 if o in (pi/16, 3*pi/16) else pi/4 if o and o != pi/8 else pi/4 if o == pi/8 else pi/2)
            if o == pi/8 and False: pass
            for s, q in ((1, CIT), (-1, EBN)): bois([p(L, a), p(l, a+s*pi/8), (c, c)], None, q, a)
    for i in range(4):
        a = pi/4+i*pi/2
        for s, q in ((1, CIT), (-1, ACJ)): bois([p(150, a), p(46, a+s*pi/6), (c, c)], None, q, a)
    for i in range(4):
        a = i*pi/2
        for s, q in ((1, (226, 178, 100)), (-1, EBN)): bois([p(168, a), p(40, a+s*pi/6), (c, c)], None, q, a)
    d = ImageDraw.Draw(CUR); [rond(d, c, c, r, None, (206, 158, 72), 2.4) for r in (214, 196, 168)]; rond(d, c, c, 17, (206, 158, 72), EBN, 2); rond(d, c, c, 9, EBN); return CUR
def parquet(w=396):   # le carreau : un point de Versailles, cadre et diagonales tressées
    global CUR, TAI; CUR = Image.new('RGB', (w*K, w*K), ACJ); TAI = CUR.size; e = 34; c = w/2
    for P, a in ((((0, 0), (w, 0), (w-e, e), (e, e)), 0), (((w, 0), (w, w), (w-e, w-e), (w-e, e)), pi/2), (((w, w), (0, w), (e, w-e), (w-e, w-e)), 0), (((0, w), (0, 0), (e, e), (e, w-e)), pi/2)): bois(list(P), None, PAL, a)
    n = 5; p = (w-2*e)/n
    for i in range(n):
        for j in range(n):
            x, y = e+i*p, e+j*p; m = 9; q = (i+j) % 2; bois([(x+m, y+m), (x+p-m, y+m), (x+p-m, y+p-m), (x+m, y+p-m)], None, (NOY, ACJ)[q], pi/4*(1 if q else -1)); 
    for i in range(n+1):
        for j in range(n): x, y = e+i*p, e+j*p; bois([(max(e, x-9), y+9), (min(w-e, x+9), y+9), (min(w-e, x+9), y+p-9), (max(e, x-9), y+p-9)], None, (150, 78, 40), pi/2); bois([(y+9, max(e, x-9)), (y+p-9, max(e, x-9)), (y+p-9, min(w-e, x+9)), (y+9, min(w-e, x+9))], None, (150, 78, 40), 0)
        for j in range(n+1): x, y = e+i*p, e+j*p; bois([(max(e, x-9), max(e, y-9)), (min(w-e, x+9), max(e, y-9)), (min(w-e, x+9), min(w-e, y+9)), (max(e, x-9), min(w-e, y+9))], None, EBN if (i+j) % 2 else CIT, 0)
    return CUR
# ------------------------------------------------ les cadrans (128² chacun) : profondeur, cap, pression, vapeur… ; le télégraphe ; la partition ; le médaillon ; les livres
DIAL = [('PROFONDEUR', 'mètres', 0, 1000, 5), ('PRESSION', 'atmosphères', 0, 100, 5), ('ÉLECTRICITÉ', 'volts', 0, 250, 5), ('VITESSE', 'nœuds', 0, 50, 5), ('AIR', 'réservoirs', 0, 10, 5), ('', '', 0, 0, 0), ('BAROMÈTRE', '', 700, 800, 5), ('', '', 1, 12, 0), ('TÉLÉGRAPHE', '', 0, 0, 1), ('TEMPÉRATURE', 'degrés', -10, 40, 5), ('LOCH', 'milles', 0, 500, 5), ('INCLINAISON', '', -45, 45, 6)]
def cadran(i, w=128):
    KK = 4; I = Image.new('RGB', (w*KK, w*KK), (120, 84, 40)); d = ImageDraw.Draw(I); c = w/2; t, u, a, b, n = DIAL[i]; E = (40, 24, 14); f = lambda s, k='BoldItalic': ImageFont.truetype(FD+'freefont/FreeSerif%s.ttf' % k, int(s*KK)); L = lambda P, col, e: d.line([(x*KK, y*KK) for x, y in P], fill=col, width=int(e*KK)); O = lambda r, fi, o=None, e=1: d.ellipse([(c-r)*KK, (c-r)*KK, (c+r)*KK, (c+r)*KK], fill=fi, outline=o, width=int(e*KK)); p = lambda r, q: (c+r*cos(q), c+r*sin(q))
    O(64, (238, 226, 192)); y, x = np.mgrid[-1:1:w*KK*1j, -1:1:w*KK*1j]; A = np.asarray(I, float)*(1-.24*np.clip(np.hypot(x, y), 0, 1)**3)[..., None]; I = Image.fromarray(A.astype('u1')); d = ImageDraw.Draw(I); O(60, None, E, 1.2); O(47, None, E, .5)
    if i == 5:   # la rose de compas
        [L([p(47, q*pi/36), p(56 if q % 2 else 60, q*pi/36)], E, .6 if q % 6 else 1.4) for q in range(72)]; [d.polygon([(x*KK, y*KK) for x, y in (p(44 if j % 2 == 0 else 30, j*pi/4), p(9, j*pi/4+s*pi/8), (c, c))], fill=(150, 40, 30) if s > 0 else E) for j in range(8) for s in (1, -1)]; [d.text((p(37, q)[0]*KK*0+(c+52*cos(q))*KK, (c+52*sin(q))*KK), z, font=f(12), fill=(150, 30, 24), anchor='mm') for z, q in (('N', -pi/2), ('E', 0), ('S', pi/2), ('O', pi))]; return I
    if i == 7: [d.text(((c+45*cos(q*pi/6-pi/2))*KK, (c+45*sin(q*pi/6-pi/2))*KK), z, font=f(13, 'Bold'), fill=E, anchor='mm') for q, z in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI'))]; [L([p(56, q*pi/30), p(60, q*pi/30)], E, .6 if q % 5 else 1.4) for q in range(60)]; return I
    if i == 8:
        for q, (z, col) in enumerate((('TOUTE', (54, 96, 70)), ('DEMI', (54, 96, 70)), ('LENTE', (54, 96, 70)), ('STOP', (150, 40, 30)), ('LENTE', (46, 66, 106)), ('DEMI', (46, 66, 106)), ('TOUTE', (46, 66, 106)))):
            a0 = pi+q*pi/7; d.pieslice([(c-58)*KK, (c-58)*KK, (c+58)*KK, (c+58)*KK], math.degrees(a0), math.degrees(a0+pi/7), fill=col, outline=(226, 190, 110), width=3); T = Image.new('L', (150, 60)); ImageDraw.Draw(T).text((75, 30), z, font=f(8, 'Bold'), fill=255, anchor='mm'); T = T.rotate(-math.degrees(a0+pi/14)-90+180-180, expand=True, resample=Image.BICUBIC); x, y = p(43, a0+pi/14); I.paste((244, 228, 180), (int(x*KK-T.width/2), int(y*KK-T.height/2)), T)
        O(22, (60, 34, 20), (226, 190, 110), 1); d.text((c*KK, (c+36)*KK), 'EN AVANT', font=f(10, 'Bold'), fill=E, anchor='mm'); d.text((c*KK, (c+47)*KK), 'EN ARRIÈRE', font=f(8, 'Bold'), fill=E, anchor='mm'); return I
    for q in range(51): z = .75*pi+q*1.5*pi/50; L([p(47, z), p(60 if q % 10 == 0 else 55 if q % 5 == 0 else 51.5, z)], E, 1.6 if q % 10 == 0 else .6)
    for q in range(6): z = .75*pi+q*1.5*pi/5; x, y = p(37, z); d.text((x*KK, y*KK), str(int(a+(b-a)*q/5)), font=f(11, 'Bold'), fill=E, anchor='mm')
    d.arc([(c-50)*KK, (c-50)*KK, (c+50)*KK, (c+50)*KK], 1.95*180, 2.25*180, fill=(170, 34, 24), width=5*KK//2); d.text((c*KK, (c+15)*KK), t, font=f(9 if len(t) < 9 else 7, 'Bold'), fill=E, anchor='mm'); d.text((c*KK, (c+23)*KK), u, font=f(7, 'Italic'), fill=E, anchor='mm'); return I
def partition(w=400, h=200):
    I, d = feuille_(w, h, (238, 226, 194), .5); E = (36, 24, 16); trait(d, [(w/2, 4), (w/2, h-4)], (120, 90, 54, 150), 2)
    for p0 in (16, w/2+12):
        for s in range(4):
            y = 26+s*43; [trait(d, [(p0, y+l*5), (p0+w/2-30, y+l*5)], E, .6) for l in range(5)]; [trait(d, [(p0+q*(w/2-30)/3, y), (p0+q*(w/2-30)/3, y+20)], E, .8) for q in range(4)]; d.text(((p0+7)*K, (y+10)*K), '&', font=pol(25), fill=E, anchor='mm'); L = None
            for i in range(14):
                x = p0+22+i*10.4; v = y+10-8*sin(i*.7+s*1.3+p0)+R.integers(-1, 2)*2.5; rond(d, x, v, 2.8, E, None, 1, 2); trait(d, [(x+2.4, v), (x+2.4, v-14)], E, .8)
                if i % 4: trait(d, [L, (x+2.4, v-14)], E, 2.2)
                L = (x+2.4, v-14)
    d.text((w*.25*K, 10*K), 'Iron under the Seine', font=pol(12), fill=E, anchor='mm'); return I
def medaillon(w=200):
    I = Image.new('RGB', (w*K, w*K), (16, 34, 58)); d = ImageDraw.Draw(I); c = w/2; [rond(d, c, c, r, f, (214, 168, 80), e) for r, f, e in ((98, (22, 46, 76), 5), (84, (14, 30, 54), 2))]; [trait(d, vol(c+66*cos(a), c+66*sin(a), 15, a, 1), (214, 168, 80), 2.6) for a in np.arange(8)*pi/4]; d.text((c*K, (c+2)*K), 'N', font=pol(112, 'Bold'), fill=(232, 190, 104), anchor='mm'); return I
def livres(w=640, h=196):   # 32 dos de cuir, de 20 px, leurs nerfs et leurs dorures
    I = Image.new('RGB', (w*K, h*K)); d = ImageDraw.Draw(I); C = ((92, 24, 22), (34, 56, 44), (30, 38, 66), (104, 62, 30), (70, 22, 34), (128, 92, 46), (44, 30, 24), (60, 72, 60)); G_ = (222, 176, 92)
    for i in range(32):
        c = np.array(C[i % 8])*R.uniform(.8, 1.25); x0 = i*20
        for a in range(20*K): d.line([(x0*K+a, 0), (x0*K+a, h*K)], fill=tuple(int(v) for v in np.clip(c*(.62+.5*sin(pi*(a+.5)/(20*K))**.7), 0, 255)))
        for y in (16, 44, 84, 124, 158): d.rectangle([x0*K, y*K, (x0+20)*K, (y+4)*K], fill=tuple(int(v) for v in c*1.25)); trait(d, [(x0+1, y-2), (x0+19, y-2)], G_, 1); trait(d, [(x0+1, y+6), (x0+19, y+6)], G_, 1)
        d.rectangle([(x0+2)*K, 52*K, (x0+18)*K, 78*K], fill=(120, 26, 22) if i % 8 not in (0, 4) else (24, 40, 34)); [trait(d, [(x0+4, 57+q*5), (x0+R.integers(11, 17), 57+q*5)], G_, 1.6) for q in range(4)]
        for y in (30, 104, 142, 176): a = i % 3; [trait(d, [(x0+10+6*cos(b), y+6*sin(b)), (x0+10-6*cos(b), y-6*sin(b))], G_, 1.2) for b in np.arange(3+a)*pi/(3+a)]
    A = np.asarray(I, float)*(.86+.24*bruit(h*K, w*K, 10, 4))[..., None]; return Image.fromarray(np.clip(A, 0, 255).astype('u1'))
poser_(tapis(), 0, 0, 1200, 800); poser_(mappemonde(), 1200, 0, 848, 560); [poser_(plan(k), 1200+424*k, 560, 424, 300) for k in (0, 1)]; poser_(globe(), 0, 800, 1024, 512); poser_(rose(), 1024, 860, 448, 448); [poser_(cadran(i), 1536+128*(i % 4), 860+128*(i//4), 128, 128) for i in range(12)]; [poser_(marine(k), 512*k, 1312, 512, 340) for k in range(4)]
poser_(parquet(), 0, 1652, 396, 396); poser_(partition(), 396, 1652, 400, 200); poser_(medaillon(), 796, 1652, 200, 200); poser_(livres(), 396, 1852, 640, 196); poser_(portulan(), 1036, 1652, 512, 396)
[ (lambda I: PL.paste(I, (x, 1652)))(Image.fromarray(np.clip(np.array(c)*(.72+.5*bruit(396, 250, 3, 6)[..., None]), 0, 255).astype('u1'))) for x, c in ((1548, (120, 160, 150)), (1798, (150, 96, 60))) ]   # deux enduits : la laque bleu-vert, le cuivre
PL.save(f'{OUT}/nautilus.webp', quality=90, method=6)
L = np.asarray(PL.convert('L').filter(ImageFilter.GaussianBlur(.7)), float); gy, gx = np.gradient(L); n = np.stack([-gx*.02, gy*.02, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(f'{OUT}/nautilus_n.webp', quality=70, method=6); print('ok')

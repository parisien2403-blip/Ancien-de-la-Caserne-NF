# La grande mosaïque du chœur du Sacré-Cœur, composée pour le jeu d'après l'ordonnance de la vraie : le Christ aux bras ouverts, le cœur d'or, la Vierge, saint Michel, Jeanne d'Arc, la France, le pape, la foule des saints
#   python mosaique.py <dossier des matières>     Planche 2048 × 1280 : en haut le demi-disque de la voûte (2048 × 1024, centre en bas au milieu), dessous la frise de l'inscription (2048 × 256)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W, H = 2048, 1280; R = np.random.default_rng(4); im = Image.new('RGB', (W, H), (20, 40, 92)); d = ImageDraw.Draw(im); CX, CY = 1024, 1024
OR, ORF, ORC = (214, 164, 58), (150, 100, 30), (250, 222, 130); BL, BF, BC = (28, 62, 132), (14, 30, 78), (74, 128, 190); BLANC, OMB = (244, 240, 228), (176, 182, 200); PEAU, PEAUF = (232, 190, 152), (176, 118, 84)
def cr(P, n=10, ferme=True):
    P = np.array(P, float); m = len(P); O = []
    for i in range(m if ferme else m-1):
        a, b, c, e = (P[(i+k) % m] if ferme else P[min(max(i+k, 0), m-1)] for k in (-1, 0, 1, 2)); O += [tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3)) for t in np.arange(n)/n]
    return O if ferme else O+[tuple(P[-1])]
class V:   # un repère local : centre, échelle, miroir
    def __init__(s, x, y, k=1., m=1): s.x, s.y, s.k, s.m = x, y, k, m
    def p(s, P): return [(s.x+s.m*s.k*a, s.y-s.k*b) for a, b in P]
    def f(s, P, c, t=None, l=3): Q = cr(s.p(P)); d.polygon(Q, fill=c); t and d.line(Q+Q[:1], fill=t, width=max(2, int(l*s.k)), joint='curve')
    def g(s, P, c): d.polygon(s.p(P), fill=c)
    def l(s, P, c, l=3): d.line(cr(s.p(P), 10, False), fill=c, width=max(2, int(l*s.k)), joint='curve')
    def o(s, x, y, a, b, c, t=None, l=3): X, Y = s.p([(x, y)])[0]; d.ellipse([X-a*s.k, Y-b*s.k, X+a*s.k, Y+b*s.k], fill=c, outline=t, width=max(2, int(l*s.k)) if t else 0)
def visage(v, x, y, r, ch=(92, 56, 32), barbe=0, long=1, voile=None, nimbe=1, coif=None):   # un visage d'icône : l'ovale, l'arête du nez, les yeux cernés
    if nimbe: v.o(x, y+r*.1, r*1.95, r*1.95, OR, ORF, r*.12); v.o(x, y+r*.1, r*1.72, r*1.72, ORC, None)
    if voile: v.f([(x-r*1.15, y-r*1.3), (x-r*1.2, y+r*.3), (x-r*.6, y+r*1.35), (x+r*.6, y+r*1.35), (x+r*1.2, y+r*.3), (x+r*1.15, y-r*1.3)], voile, BF, r*.09)
    elif long: v.f([(x-r*1.05, y-r*1.25), (x-r*1.1, y+r*.4), (x-r*.5, y+r*1.25), (x+r*.5, y+r*1.25), (x+r*1.1, y+r*.4), (x+r*1.05, y-r*1.25), (x, y-r*.9)], ch)
    else: v.f([(x-r*.95, y+r*.1), (x-r*.7, y+r*1.1), (x, y+r*1.3), (x+r*.7, y+r*1.1), (x+r*.95, y+r*.1), (x, y)], ch)
    v.f([(x-r*.72, y+r*.35), (x-r*.4, y+r*.95), (x+r*.4, y+r*.95), (x+r*.72, y+r*.35), (x+r*.6, y-r*.5), (x, y-r*1.08), (x-r*.6, y-r*.5)], PEAU, PEAUF, r*.06)
    if barbe: v.f([(x-r*.66, y-r*.05), (x-r*.3, y-r*.38), (x+r*.3, y-r*.38), (x+r*.66, y-r*.05), (x+r*.5, y-r*.85), (x, y-r*1.45), (x-r*.5, y-r*.85)], ch); v.f([(x-r*.24, y-r*.52), (x, y-r*.45), (x+r*.24, y-r*.52), (x, y-r*.62)], (176, 84, 70))
    else: v.f([(x-r*.22, y-r*.55), (x, y-r*.48), (x+r*.22, y-r*.55), (x, y-r*.66)], (190, 92, 78))
    v.l([(x+r*.02, y+r*.42), (x-r*.10, y-r*.20), (x+r*.10, y-r*.22)], PEAUF, r*.10)
    for s in (-1, 1): v.l([(x+s*r*.52, y+r*.38), (x+s*r*.32, y+r*.50), (x+s*r*.12, y+r*.40)], (84, 50, 34), r*.11); v.o(x+s*r*.32, y+r*.20, r*.17, r*.10, BLANC); v.o(x+s*r*.31, y+r*.20, r*.085, r*.10, (40, 28, 24)); v.l([(x+s*r*.50, y+r*.20), (x+s*r*.32, y+r*.32), (x+s*r*.14, y+r*.20)], (84, 50, 34), r*.06)
    if coif == 'tiare': v.f([(x-r*.8, y+r*.75), (x-r*.72, y+r*1.7), (x, y+r*2.6), (x+r*.72, y+r*1.7), (x+r*.8, y+r*.75)], BLANC, ORF, r*.08); [v.l([(x-r*w, y+r*h), (x, y+r*(h-.08)), (x+r*w, y+r*h)], OR, r*.2) for w, h in ((.78, .95), (.72, 1.5), (.5, 2.05))]
    if coif == 'mitre': v.f([(x-r*.75, y+r*.7), (x-r*.7, y+r*1.5), (x, y+r*2.3), (x+r*.7, y+r*1.5), (x+r*.75, y+r*.7)], BLANC, ORF, r*.08); v.l([(x, y+r*.8), (x, y+r*2.1)], OR, r*.2)
    if coif == 'couronne': v.g([(x-r*.8, y+r*.75), (x-r*.95, y+r*1.6), (x-r*.45, y+r*1.15), (x, y+r*1.75), (x+r*.45, y+r*1.15), (x+r*.95, y+r*1.6), (x+r*.8, y+r*.75)], OR)
def plis(v, P0, P1, c, n=6, l=4, c2=None):   # les plis d'une robe, d'un bord haut (P0) à un bord bas (P1)
    for i in range(n): t = (i+.5)/n; a = np.array(P0[0])*(1-t)+np.array(P0[1])*t; b = np.array(P1[0])*(1-t)+np.array(P1[1])*t; m = (a+b)/2+(np.sin(i*2.1)*6, 0); v.l([a, m, b], c if i % 2 or not c2 else c2, l)
# ---------------------------------------------------------------- le ciel : bleu profond, les rayons d'or, les étoiles, les nuées
yy, xx = np.mgrid[0:1024, 0:W]; r_ = np.hypot(xx-CX, yy-560)/1100; th = np.arctan2(yy-560, xx-CX); A = np.array(BL)*(1-r_[..., None]*.75)+np.array(BF)*(r_[..., None]*.75); ray = (np.cos(th*36) > .45)*np.clip(1.05-r_*1.55, 0, 1)*.55; A = A*(1-ray[..., None])+np.array(OR)*ray[..., None]
im.paste(Image.fromarray(np.clip(A, 0, 255).astype('u1')), (0, 0)); d = ImageDraw.Draw(im)
for _ in range(170):
    x, y = R.uniform(40, W-40), R.uniform(20, 640)
    if np.hypot(x-CX, y-CY) < 985 and abs(x-CX) > 330: k = R.uniform(6, 12); d.polygon([(x+k*(1 if i % 2 else .36)*np.cos(i*np.pi/4), y+k*(1 if i % 2 else .36)*np.sin(i*np.pi/4)) for i in range(8)], fill=ORC)
# la main du Père, la colombe, tout en haut
v = V(CX, 116); v.o(0, 0, 86, 60, OR, ORF, 5); v.o(0, 0, 70, 46, BC); v.f([(-52, 10), (-16, 20), (0, 34), (16, 20), (52, 10), (20, 2), (8, -26), (0, -34), (-8, -26), (-20, 2)], BLANC, OMB, 3); v.o(0, 22, 9, 8, BLANC)
# les nuées qui portent les personnages, à gauche et à droite, étage par étage
for q in (-1, 1):
    for y, x0, x1, c in ((640, 420, 930, (196, 206, 224)), (800, 300, 990, (212, 200, 176)), (965, 200, 1010, (190, 176, 150))):
        for x in np.arange(x0, x1, 34): X = CX+q*x; d.ellipse([X-34, y-18+8*np.sin(x*.05), X+34, y+26+8*np.sin(x*.05)], fill=c, outline=(130, 140, 168), width=3)
# ---------------------------------------------------------------- la foule : trois étages de saints et de fidèles, les plus loin les plus petits
ROB = [((166, 42, 44), (110, 22, 30)), ((40, 88, 156), (20, 48, 100)), ((70, 124, 72), (36, 78, 44)), ((232, 222, 198), (160, 150, 140)), ((126, 70, 132), (78, 38, 88)), ((196, 142, 60), (132, 86, 30)), ((92, 62, 44), (56, 36, 26)), ((222, 208, 160), (166, 140, 84))]
def saint(x, y, k, i, m=1, genou=0):
    v = V(x, y, k, m); c, f = ROB[i % 8]; c2, f2 = ROB[(i*3+1) % 8]; h = 150 if not genou else 104
    v.f([(-44, -6), (-40, h*.45), (-30, h*.86), (0, h*.96), (30, h*.86), (38, h*.45), (46, -6), (0, -12)], c, f, 3); plis(v, [(-24, h*.62), (24, h*.62)], [(-38, 0), (38, 0)], f, 6, 3.4)
    v.f([(-46, 0), (-44, h*.5), (-26, h*.88), (-4, h*.7), (-16, h*.36), (-20, 0)], c2, f2, 3); v.l([(-34, 6), (-32, h*.5), (-16, h*.78)], f2, 3); v.l([(-4, h*.7), (-16, h*.36), (-20, 0)], OR, 3.5)
    v.f([(-6, h*.58), (18, h*.70), (30, h*.60), (14, h*.50)], c, f, 3); v.f([(16, h*.60), (22, h*.82), (30, h*.80), (28, h*.58)], PEAU, PEAUF, 2)
    a = i % 7; ch = [(92, 56, 32), (60, 40, 30), (150, 110, 62), (190, 186, 180)][i % 4]; visage(v, 0, h*1.10, 21, ch, barbe=a in (0, 3, 4), long=a in (2, 5), voile=(238, 232, 220) if a == 6 else c2 if a == 1 else None, coif={3: 'mitre', 5: 'couronne'}.get(a))
    if a == 4: v.l([(36, -4), (38, h*1.3)], ORF, 5); v.l([(24, h*1.12), (50, h*1.12)], ORF, 5)
    if a == 0: v.f([(26, h*.62), (52, h*.74), (56, h*.52), (30, h*.42)], (150, 40, 36), ORC, 3)
    if a == 2: v.l([(30, h*.5), (42, h*1.05)], (70, 120, 60), 5); [v.o(42-j*4, h*(1.02-.1*j), 7, 4, (96, 150, 78)) for j in range(4)]
for q in (-1, 1):
    n = 0
    for y, k, X, dy in ((640, .74, np.arange(455, 900, 62), .10), (800, .98, np.arange(395, 965, 80), .05), (968, 1.18, np.arange(560, 1010, 92), .02)):
        for j, x in enumerate(X):
            Y = y+(x-X[0])*dy
            if np.hypot(x, CY-(Y-190*k)) < 1000: saint(CX+q*x, Y, k*(1+.04*np.sin(j*2.3)), n+(0 if q > 0 else 3), -q); n += 1
# ---------------------------------------------------------------- le Christ, immense, en robe blanche, les bras ouverts, le cœur rayonnant
v = V(CX, 1010, 2.5)
for a in np.linspace(0, 2*np.pi, 48, endpoint=False): r0, r1 = 118, 178+26*(int(a*24/np.pi+.5) % 2); v.g([(r0*np.cos(a-.03), 190+r0*np.sin(a-.03)), (r1*np.cos(a), 190+r1*np.sin(a)), (r0*np.cos(a+.03), 190+r0*np.sin(a+.03))], OR)
v.o(0, 205, 122, 134, (236, 196, 96), ORF, 3); v.o(0, 205, 109, 121, (250, 226, 150))
# ---------------------------------------------------------------- les cinq grandes figures, à genoux de part et d'autre
def ailes(v, c=BLANC): [v.f([(s*20, 150), (s*70, 235), (s*118, 250), (s*112, 160), (s*84, 60), (s*46, 40)], c, OMB, 4) for s in (-1, 1)]; [v.l([(s*(34+i*13), 170), (s*(56+i*14), 130-i*4), (s*(50+i*9), 66+i*4)], (150, 164, 196), 4) for s in (-1, 1) for i in range(5)]
def agenou(x, y, k, m, c, f, c2, f2, **vis):   # de trois quarts, tourné vers le Christ
    v = V(x, y, k, m); v.f([(-92, -4), (-70, 40), (-34, 70), (-36, 130), (-14, 176), (22, 172), (34, 120), (46, 66), (62, 20), (64, -6), (0, -14)], c, f, 4); plis(v, [(-20, 120), (26, 120)], [(-74, 4), (54, 0)], f, 8, 4)
    v.f([(-96, -4), (-78, 60), (-40, 128), (-18, 180), (4, 168), (-10, 110), (-30, 60), (-34, -2)], c2, f2, 4); [v.l([(-80+i*18, 6), (-56+i*12, 72), (-24+i*6, 150)], f2, 4) for i in range(3)]; v.l([(4, 168), (-10, 110), (-30, 60), (-34, -2)], OR, 5)
    v.f([(4, 150), (44, 150), (78, 168), (74, 146), (40, 122), (8, 122)], c, f, 4); v.f([(70, 172), (98, 192), (104, 182), (78, 150)], PEAU, PEAUF, 3); visage(v, 6, 206, 27, **vis); return v
agenou(CX-292, 880, 1.12, 1, BC, BL, (36, 72, 150), BF, voile=(44, 84, 166)); v = V(CX+292, 880, 1.12, -1); ailes(v); agenou(CX+292, 880, 1.12, -1, (214, 176, 84), ORF, (176, 44, 44), (112, 22, 28), ch=(176, 130, 66), long=1)
v = agenou(CX-500, 968, 1.18, 1, (172, 182, 196), (92, 102, 122), (236, 232, 222), OMB, ch=(80, 52, 34), long=0); v.l([(92, -10), (96, 330)], ORF, 6); v.f([(96, 322), (190, 312), (232, 290), (186, 272), (96, 262)], BLANC, OMB, 4); [v.o(120+i*28, 296, 6, 8, OR) for i in range(3)]
v = agenou(CX+500, 968, 1.18, -1, (240, 232, 208), ORF, (204, 156, 60), (140, 92, 30), barbe=0, long=0, ch=(200, 196, 188), coif='tiare'); v.o(108, 206, 24, 24, BC, OR, 4); v.l([(86, 210), (130, 210)], OR, 4); v.l([(108, 232), (108, 262)], OR, 5); v.l([(96, 250), (120, 250)], OR, 5)
v = V(CX, 1010, 2.5)
for s in (-1, 1):   # les bras, les manches larges, les mains
    v.f([(s*20, 256), (s*62, 262), (s*112, 262), (s*150, 268), (s*152, 246), (s*134, 206), (s*118, 176), (s*98, 196), (s*60, 214), (s*24, 206)], BLANC, OMB, 2.4); [v.l([(s*(34+i*17), 252-i*.5), (s*(48+i*17), 232-i*3), (s*(56+i*14), 214-i*3.5)], OMB, 2.6) for i in range(5)]; v.l([(s*151, 266), (s*148, 238), (s*132, 206), (s*118, 177)], OR, 4)
    v.f([(s*148, 266), (s*170, 272), (s*192, 280), (s*194, 274), (s*186, 268), (s*195, 266), (s*193, 261), (s*182, 260), (s*170, 252), (s*150, 252)], PEAU, PEAUF, 1.6); v.o(s*171, 263, 3, 3, (176, 40, 40))
v.f([(-48, -4), (-46, 80), (-36, 170), (-40, 238), (-22, 268), (22, 268), (40, 238), (36, 170), (46, 80), (50, -4), (0, -10)], BLANC, OMB, 2.6); plis(v, [(-26, 160), (26, 160)], [(-44, 0), (44, 0)], OMB, 9, 2.6, (206, 208, 216)); [v.l([(s*30, 250), (s*22, 210), (s*12, 172)], OMB, 2.4) for s in (-1, 1)]
v.f([(-36, 166), (0, 158), (36, 166), (35, 156), (0, 148), (-35, 156)], OR, ORF, 1.6); v.l([(6, 152), (10, 100), (8, 70)], OR, 4); v.l([(-46, 0), (0, -6), (48, 0)], OR, 5); [v.f([(s*8, -2), (s*10, 6), (s*24, 4), (s*26, -8), (s*12, -12)], PEAU, PEAUF, 1.4) for s in (-1, 1)]
v.f([(-14, 262), (0, 246), (14, 262), (8, 274), (-8, 274)], PEAU, PEAUF, 1.4); visage(v, 0, 294, 21.5, (112, 66, 34), barbe=1, long=1)
v.l([(-42, 296), (-38, 296)], (170, 40, 40), 4); v.l([(38, 296), (42, 296)], (170, 40, 40), 4)
for a in np.linspace(0, 2*np.pi, 20, endpoint=False): v.g([(6*np.cos(a-.2), 212+6*np.sin(a-.2)), ((26 if int(a*10/np.pi+.5) % 2 else 18)*np.cos(a), 212+(26 if int(a*10/np.pi+.5) % 2 else 18)*np.sin(a)), (6*np.cos(a+.2), 212+6*np.sin(a+.2))], OR)
v.f([(0, 200), (-11, 211), (-9, 221), (0, 217), (9, 221), (11, 211)], (206, 40, 38), ORC, 2)
# la bordure de la voûte
for r, c, l in ((1016, ORF, 16), (1004, OR, 12), (985, (150, 36, 36), 22), (968, OR, 9)): d.arc([CX-r, CY-r, CX+r, CY+r], 180, 360, fill=c, width=l)
for a in np.linspace(np.pi, 2*np.pi, 90): x, y = CX+975*np.cos(a), CY+975*np.sin(a); d.ellipse([x-6, y-6, x+6, y+6], fill=ORC)
# ---------------------------------------------------------------- la frise : l'inscription latine, lettres bleues sur or
d.rectangle([0, 1024, W, H], fill=OR)
for y, h, c in ((1024, 14, ORF), (1038, 26, (28, 62, 132)), (1064, 8, ORC), (1232, 8, ORC), (1240, 26, (28, 62, 132)), (1266, 14, ORF)): d.rectangle([0, y, W, y+h], fill=c)
for x in np.arange(16, W, 32): [d.polygon([(x, y-10), (x+11, y), (x, y+10), (x-11, y)], fill=ORC) for y in (1051, 1253)]
f = ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf', 82); t = 'SACRATISSIMO CORDI JESV · GALLIA PŒNITENS ET DEVOTA'
while d.textlength(t, font=f) > W-90: f = f.font_variant(size=f.size-2)
d.text((W/2, 1149), t, font=f, fill=(20, 40, 96), anchor='mm')
# ---------------------------------------------------------------- les tesselles : chaque carreau prend une couleur, varie un peu, le joint sombre entre deux
A = np.asarray(im.filter(ImageFilter.GaussianBlur(1.1)), float); P = 5.4; ny, nx = int(H/P)+2, int(W/P)+2; jx, jy = R.uniform(-.24, .24, (2, ny, nx)); D1 = np.full((H, W), 9e9); D2 = D1.copy(); K = np.zeros((H, W), int); Y, X = np.mgrid[0:H, 0:W]; gy, gx = (Y/P).astype(int), (X/P).astype(int)
for a in (-1, 0, 1):
    for b in (-1, 0, 1):
        i, j = np.clip(gy+a, 0, ny-1), np.clip(gx+b, 0, nx-1); cx, cy = (j+.5+jx[i, j]+.5*(i % 2)-.25)*P, (i+.5+jy[i, j])*P; q = np.maximum(np.abs(X-cx), np.abs(Y-cy))+.25*np.hypot(X-cx, Y-cy); m = q < D1; D2 = np.where(m, D1, np.minimum(D2, q)); K = np.where(m, i*nx+j, K); D1 = np.where(m, q, D1)
ky, kx = np.divmod(np.arange(ny*nx), nx); cy, cx = np.clip((ky+.5+jy.ravel())*P, 0, H-1).astype(int), np.clip((kx+.5+jx.ravel()+.5*(ky % 2)-.25)*P, 0, W-1).astype(int); C = A[cy, cx]; dor = np.clip((C[:, 0]-C[:, 2]-70)/60, 0, 1)*(C[:, 1] > 120); C = C*(R.normal(1, .07, len(C))[:, None])+R.normal(0, 5, C.shape); C *= (1+dor*np.where(R.random(len(C)) < .28, R.uniform(.15, .5, len(C)), R.uniform(-.14, .06, len(C))))[:, None]
B = C[K]; joint = np.clip((D2-D1)/1.3, 0, 1)[..., None]; B = B*(.52+.48*joint); Image.fromarray(np.clip(B, 0, 255).astype('u1')).save(sys.argv[1]+'/mosaique.webp', quality=86, method=6); Image.fromarray(np.full((8, 8, 3), (128, 128, 255), 'u1')).save(sys.argv[1]+'/mosaique_n.webp')

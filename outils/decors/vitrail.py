# Les vitraux du Sacré-Cœur : huit lancettes à grand personnage, peintes comme un carton de verrier (couleurs pures, plombs noirs, dais d'architecture, médaillon au pied)      python vitrail.py <dossier des matières>
import sys, os, numpy as np; from PIL import Image, ImageDraw, ImageFilter
W, H = 2048, 1024; w = 256; R = np.random.default_rng(9); s_ = open(os.path.dirname(os.path.abspath(__file__))+'/mosaique.py').read(); im = Image.new('RGB', (W, H), (16, 24, 70)); d = ImageDraw.Draw(im)
exec(s_[s_.index("OR, ORF, ORC"):s_.index("# ------")]); PB = (10, 9, 10); BLs = [(24, 44, 150), (30, 70, 178), (18, 32, 118), (40, 96, 196)]; RGs = [(176, 20, 30), (204, 40, 34), (140, 12, 36)]
ROB = [((190, 28, 36), (30, 62, 170)), ((36, 84, 190), (240, 236, 222)), ((44, 130, 74), (196, 40, 40)), ((226, 176, 60), (120, 40, 130)), ((240, 236, 222), (188, 30, 40)), ((130, 52, 140), (40, 140, 90)), ((30, 110, 170), (214, 150, 50)), ((120, 74, 46), (236, 226, 200))]
for i in range(8):
    x0 = i*w; cx = x0+w/2
    for a in range(9):   # le fond : des losanges de bleus, chacun son ton
        for b in range(34):
            x, y = x0+(a-.0)*32, b*32; c = BLs[R.integers(4)] if i % 2 == 0 else [(150, 22, 34), (176, 30, 40), (126, 14, 40), (40, 60, 160)][R.integers(4)]
            for ox, oy in ((0, 0), (16, 16)): d.polygon([(x+ox, y+oy-16), (x+ox+16, y+oy), (x+ox, y+oy+16), (x+ox-16, y+oy)], fill=tuple(int(q*R.uniform(.8, 1.2)) for q in c), outline=PB)
    # le dais : arcs, gâble, pinacles d'or et de verre blanc
    for s in (-1, 1): d.rectangle(sorted((cx+s*92, cx+s*76))[0:1]+[250]+sorted((cx+s*92, cx+s*76))[1:]+[790], fill=(236, 220, 170), outline=PB, width=3); [d.rectangle([min(cx+s*94, cx+s*74), y, max(cx+s*94, cx+s*74), y+10], fill=OR, outline=PB, width=2) for y in range(250, 790, 90)]; d.polygon([(cx+s*96, 250), (cx+s*84, 170), (cx+s*72, 250)], fill=OR, outline=PB)
    d.polygon([(cx-76, 262), (cx, 120), (cx+76, 262)], fill=(238, 222, 172), outline=PB); d.pieslice([cx-62, 196, cx+62, 330], 180, 360, fill=OR, outline=PB, width=3); d.pieslice([cx-50, 208, cx+50, 330], 180, 360, fill=BLs[2] if i % 2 else (150, 20, 34), outline=PB, width=3); d.rectangle([cx-50, 268, cx+50, 300], fill=BLs[2] if i % 2 else (150, 20, 34)); d.ellipse([cx-12, 162, cx+12, 186], fill=(200, 36, 40), outline=PB, width=3)
    # le saint
    c, c2 = ROB[i]; f = tuple(int(q*.55) for q in c); f2 = tuple(int(q*.6) for q in c2); v = V(cx, 780, 2.55, 1 if i % 2 else -1)
    v.f([(-26, 0), (-24, 70), (-19, 140), (0, 156), (19, 140), (25, 70), (28, 0)], c, PB, 1.6); [v.l([(-20+j*8, 2), (-15+j*6, 60), (-10+j*4, 118)], f, 1.1) for j in range(6)]
    v.f([(-29, 6), (-27, 80), (-20, 142), (-4, 152), (6, 118), (18, 70), (4, 50), (-8, 28), (-12, 4)], c2, PB, 1.6); [v.l([(-24+j*5, 14), (-20+j*5, 70), (-12+j*3, 130)], f2, 1.1) for j in range(4)]; v.l([(-4, 152), (6, 118), (18, 70), (4, 50), (-8, 28), (-12, 4)], ORC, 1.4)
    v.f([(2, 104), (16, 116), (20, 108), (8, 96)], PEAU, PB, 1.1); v.o(0, 176, 25, 25, OR, PB, 1.4); visage(v, 0, 174, 12.5, [(92, 56, 32), (150, 110, 62), (60, 40, 30), (196, 192, 186)][i % 4], barbe=i in (0, 2, 3, 6), long=i in (1, 5, 7), voile=(236, 232, 222) if i == 1 else None, nimbe=0, coif={3: 'mitre', 4: 'couronne', 6: 'tiare'}.get(i))
    q = i % 4
    if q == 0: v.l([(26, 0), (26, 168)], OR, 2.6); v.f([(26, 168), (20, 178), (26, 190), (32, 178)], OR, PB, 1.)
    elif q == 1: v.l([(18, 90), (26, 150)], (60, 150, 80), 1.6); [v.f([(26+a, 150+b), (22+a, 158+b), (26+a, 166+b), (30+a, 158+b)], BLANC, PB, .8) for a, b in ((0, 0), (-7, -10), (6, -12))]
    elif q == 2: v.f([(6, 84), (28, 90), (28, 120), (6, 114)], (170, 40, 40), PB, 1.4); v.l([(11, 92), (23, 95), (23, 112)], ORC, 1.4)
    else: v.l([(27, 0), (27, 160)], OR, 2.6); v.l([(27, 160), (20, 176), (32, 182), (36, 168)], OR, 2.6)
    # le socle, le médaillon du bas, la bordure
    d.rectangle([cx-92, 782, cx+92, 806], fill=(238, 222, 172), outline=PB, width=3); d.ellipse([cx-66, 826, cx+66, 958], fill=OR, outline=PB, width=4); d.ellipse([cx-56, 836, cx+56, 948], fill=(30, 60, 170) if i % 2 else (180, 26, 36), outline=PB, width=4)
    if i % 3 == 0: v = V(cx, 928, 2.6); v.f([(0, 0), (-16, 14), (-14, 26), (0, 20), (14, 26), (16, 14)], (226, 40, 44), PB, 1.4); v.l([(0, 20), (0, 32)], ORC, 2)
    elif i % 3 == 1: d.rectangle([cx-7, 850, cx+7, 934], fill=ORC, outline=PB, width=3); d.rectangle([cx-30, 872, cx+30, 886], fill=ORC, outline=PB, width=3)
    else: v = V(cx, 926, 2.4); v.f([(-20, 14), (-6, 20), (6, 30), (24, 26), (10, 14), (4, 4), (-8, 6)], BLANC, PB, 1.4); v.o(16, 25, 1.4, 1.4, PB)
    for y in range(0, H, 24):
        for s in (0, 1): X = x0+s*(w-22); d.rectangle([X, y, X+22, y+24], fill=[(196, 28, 36), (28, 60, 170), (40, 130, 80)][(y//24+s) % 3], outline=PB, width=2); d.ellipse([X+6, y+7, X+16, y+17], fill=ORC, outline=PB)
    for y in (0, H-14): d.rectangle([x0, y, x0+w, y+14], fill=(196, 28, 36), outline=PB, width=2)
    for y in range(128, H, 128): d.line([(x0, y), (x0+w, y)], fill=PB, width=4)
A = np.asarray(im.filter(ImageFilter.GaussianBlur(.7)), float); g = np.asarray(Image.fromarray((R.random((64, 128))*255).astype('u1')).resize((W, H), 3), float)/255; g2 = np.asarray(Image.fromarray((R.random((512, 1024))*255).astype('u1')).resize((W, H), 3), float)/255
A = A*(.72+.40*g+.16*g2)[..., None]; Image.fromarray(np.clip(A, 0, 255).astype('u1')).save(sys.argv[1]+'/vitrail.webp', quality=88, method=6); Image.fromarray(np.full((8, 8, 3), (128, 128, 255), 'u1')).save(sys.argv[1]+'/vitrail_n.webp')

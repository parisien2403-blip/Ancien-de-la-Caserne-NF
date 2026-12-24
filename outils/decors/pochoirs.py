# Les pochoirs des murs de Montmartre : quatre dessins originaux, à la bombe, dans l'esprit des pochoiristes parisiens des années 80 (aucune image reprise)
#   python pochoirs.py <sortie.webp>      Planche 2048 × 896 : quatre dessins de 512 × 896, fond transparent
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
K = 2; W, H = 512*K, 896*K; rng = np.random.default_rng(12); NOIR, ROUGE, BLANC, JAUNE = (24, 22, 24), (190, 34, 36), (240, 234, 220), (238, 190, 60)
def cr(P, n=14, ferme=True):   # une courbe douce par les points
    P = np.array(P, float); m = len(P); O = []
    for i in range(m if ferme else m-1):
        a, b, c, d = (P[(i+k) % m] if ferme else P[min(max(i+k, 0), m-1)] for k in (-1, 0, 1, 2))
        O += [tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)) for t in np.arange(n)/n]
    return O if ferme else O+[tuple(P[-1])]
class Mur:
    def __init__(s): s.im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    def bombe(s, f, c, bave=0, voile=.35):   # une passe de bombe à travers le pochoir : le bord net, le nuage autour, la peinture inégale, les coulures
        m = Image.new('L', (W, H), 0); f(ImageDraw.Draw(m)); a = np.asarray(m, float)/255; fl = np.asarray(m.filter(ImageFilter.GaussianBlur(16*K)), float)/255; g = np.asarray(Image.fromarray((rng.random((H//4, W//4))*255).astype('u1')).resize((W, H), 3).filter(ImageFilter.GaussianBlur(3)), float)/255
        gr = rng.random((H, W)); A = np.maximum(a*(.90+.10*g), np.where(gr < fl*voile*.5, .75, 0)*(a < .5)); d = np.clip((rng.random((H, W))-.985)*66, 0, 1)*a; A = A*(1-.6*d)
        ys, xs = np.nonzero(a > .9)
        for _ in range(bave):
            i = rng.integers(len(ys)); x, y = xs[i], ys[i]
            while y < H-1 and a[y, x] > .5: y += 1
            l = int(rng.uniform(30, 120)*K); w = int(rng.uniform(1.5, 3)*K); A[y:y+l, max(0, x-w):x+w] = np.maximum(A[y:y+l, max(0, x-w):x+w], .9)
        q = np.array(c)[None, None]*(.90+.16*g[..., None]); s.im = Image.alpha_composite(s.im, Image.fromarray(np.dstack([np.clip(q, 0, 255), A*255]).astype('u1')))
p = lambda P: [(x*K, y*K) for x, y in P]; forme = lambda P: (lambda d: d.polygon(p(cr(P)), fill=255)); poly = lambda *Q: (lambda d: [d.polygon(p(P), fill=255) for P in Q]); rond = lambda *Q: (lambda d: [d.ellipse([(x-a)*K, (y-b)*K, (x+a)*K, (y+b)*K], fill=255) for x, y, a, b in Q])
def trait(P, r, ferme=False):
    def f(d):
        O = cr(P, 20, ferme); R = np.interp(np.linspace(0, 1, len(O)), np.linspace(0, 1, len(r)), r) if isinstance(r, (list, tuple)) else [r]*len(O); [d.ellipse([(x-q)*K, (y-q)*K, (x+q)*K, (y+q)*K], fill=255) for (x0, y0), (x1, y1), q in zip(O, O[1:], R) for x, y in [(x0+(x1-x0)*t, y0+(y1-y0)*t) for t in np.linspace(0, 1, 5)]]
    return f
ens = lambda *F: (lambda d: [f(d) for f in F])
def chat():   # le chat noir sur le croissant, les toits et le moulin
    m = Mur()
    def lune(d): d.ellipse([70*K, 150*K, 440*K, 520*K], fill=255); d.ellipse([150*K, 110*K, 480*K, 440*K], fill=0)
    m.bombe(lune, JAUNE, 6); m.bombe(rond(*[(x, y, r, r) for x, y, r in ((90, 110, 5), (420, 90, 7), (330, 60, 4), (460, 560, 5), (60, 580, 6), (240, 80, 5))]), BLANC, 0, .9)
    m.bombe(ens(forme([(214, 470), (196, 400), (206, 330), (236, 285), (262, 262), (300, 270), (322, 330), (330, 400), (336, 470), (300, 486), (250, 486)]), forme([(222, 214), (232, 186), (262, 176), (296, 186), (308, 216), (298, 250), (264, 266), (232, 250)]), poly([(222, 214), (218, 150), (256, 182)], [(274, 180), (308, 148), (309, 214)]), trait([(326, 462), (390, 470), (420, 430), (400, 380), (430, 345)], [13, 13, 12, 10, 6]), trait([(238, 380), (232, 480)], [16, 13]), trait([(272, 390), (270, 486)], [16, 13])), NOIR, 5)
    m.bombe(ens(forme([(236, 214), (246, 206), (257, 214), (246, 221)]), forme([(272, 214), (283, 206), (294, 214), (283, 221)])), JAUNE, 0, .1); m.bombe(rond((247, 214, 2.5, 7), (283, 214, 2.5, 7)), NOIR, 0, 0); m.bombe(trait([(232, 268), (264, 280), (298, 268)], 6), ROUGE, 0, .1); m.bombe(rond((264, 290, 8, 8)), JAUNE, 0, .1)
    toits = [(20, 850), (20, 720), (70, 680), (120, 720), (120, 760), (170, 760), (170, 690), (225, 640), (280, 690), (280, 740), (330, 740), (330, 700), (380, 655), (430, 700), (430, 760), (492, 760), (492, 850)]; m.bombe(ens(poly(toits, [(84, 700), (84, 640), (104, 640), (104, 712)], [(394, 674), (394, 610), (414, 610), (414, 690)], [(204, 660), (212, 570), (238, 570), (246, 660)], [(206, 572), (225, 545), (244, 572)]), *[trait([(225, 575), (225+78*np.cos(a), 575+78*np.sin(a))], 4) for a in (.5, .5+np.pi/2, .5+np.pi, .5+3*np.pi/2)]), NOIR, 7)
    m.bombe(poly(*[[(x, y), (x+16, y), (x+16, y+24), (x, y+24)] for x, y in ((50, 740), (84, 780), (200, 700), (236, 700), (200, 760), (360, 720), (392, 780), (300, 780), (452, 790))]), JAUNE, 0, .1); return m.im
def cancan():   # la danseuse du quadrille, le jupon qui vole
    m = Mur(); m.bombe(forme([(250, 430), (150, 400), (60, 440), (40, 540), (90, 640), (190, 690), (300, 690), (420, 640), (470, 540), (440, 430), (340, 400)]), BLANC, 4)
    m.bombe(ens(*[trait([(260, 440), (250+(x-250)*.6, 520), (x, 640-abs(x-255)*.35)], [3, 5, 8]) for x in range(70, 460, 40)], trait([(48, 545), (90, 640), (190, 690), (300, 690), (420, 640), (465, 545)], 9)), ROUGE, 3, .2)
    m.bombe(forme([(196, 440), (206, 380), (190, 320), (214, 290), (262, 282), (304, 296), (316, 330), (298, 385), (312, 440), (254, 462)]), ROUGE, 2); m.bombe(ens(trait([(232, 660), (226, 750), (236, 836)], [26, 19, 12]), forme([(222, 822), (250, 822), (280, 850), (278, 862), (222, 862)]), trait([(300, 600), (390, 470), (430, 330)], [26, 20, 13]), forme([(418, 340), (442, 330), (470, 270), (462, 250), (440, 268), (420, 310)])), NOIR, 6)
    m.bombe(ens(trait([(208, 320), (140, 350), (96, 440)], [13, 11, 9]), trait([(306, 320), (372, 350), (396, 440)], [13, 11, 9]), forme([(222, 214), (236, 176), (268, 172), (294, 196), (292, 236), (266, 262), (238, 254)]), trait([(258, 250), (258, 296)], 13)), (226, 178, 150), 1, .2)
    m.bombe(ens(forme([(214, 210), (206, 160), (240, 128), (290, 134), (314, 176), (302, 214), (286, 190), (248, 186), (230, 200)]), rond((258, 116, 26, 24)), trait([(236, 220), (246, 216)], 2.5), trait([(268, 220), (280, 216)], 2.5), trait([(204, 330), (222, 310)], 4)), NOIR, 1, .2); m.bombe(ens(trait([(246, 244), (258, 249), (270, 243)], 3.5), rond((292, 138, 13, 13), (308, 126, 8, 8))), ROUGE, 0, .1); return m.im
def accordeon():   # le musicien à la casquette, les notes qui s'envolent
    m = Mur(); m.bombe(ens(forme([(150, 560), (142, 430), (160, 330), (210, 296), (300, 296), (352, 330), (372, 430), (362, 560), (256, 580)]), trait([(212, 560), (200, 700), (196, 830)], [42, 32, 25]), trait([(304, 560), (318, 700), (326, 830)], [42, 32, 25]), forme([(166, 826), (222, 826), (222, 862), (140, 862), (146, 842)]), forme([(300, 826), (354, 826), (376, 842), (382, 862), (300, 862)])), NOIR, 7)
    m.bombe(ens(forme([(208, 220), (212, 172), (256, 158), (300, 172), (306, 222), (288, 268), (256, 284), (224, 268)]), trait([(256, 270), (256, 304)], 18)), (222, 176, 146), 1, .2); m.bombe(ens(forme([(194, 186), (200, 142), (256, 120), (316, 140), (322, 180), (340, 192), (296, 190), (240, 178)]), trait([(230, 246), (256, 236), (282, 246)], 6), trait([(228, 212), (242, 208)], 3), trait([(270, 208), (284, 212)], 3)), NOIR, 0, .1)
    pl = [(130+i*21, 420+(14 if i % 2 else 0)) for i in range(13)]; m.bombe(poly([(120, 400), (160, 392), (160, 560), (120, 552)], [(352, 392), (392, 400), (392, 552), (352, 560)]), ROUGE, 3); m.bombe(poly(*[[(162+i*19, 404+(8 if i % 2 else 0)), (178+i*19, 404+(0 if i % 2 else 8)), (178+i*19, 548-(0 if i % 2 else 8)), (162+i*19, 548-(8 if i % 2 else 0))] for i in range(10)]), BLANC, 0, .1); m.bombe(rond(*[(140, 416+i*18, 5, 5) for i in range(8)], *[(372, 416+i*18, 5, 5) for i in range(8)]), JAUNE, 0, .1)
    m.bombe(ens(rond((116, 480, 17, 22), (396, 480, 17, 22))), (222, 176, 146), 0, .1); m.bombe(ens(trait([(160, 340), (112, 400), (104, 462)], [25, 21, 17]), trait([(352, 340), (400, 400), (410, 462)], [25, 21, 17])), NOIR, 2, .2); m.bombe(poly([(222, 296), (290, 296), (256, 352)]), ROUGE, 1, .1)
    for x, y, c in ((70, 250, ROUGE), (430, 220, JAUNE), (400, 90, ROUGE), (100, 110, JAUNE)): m.bombe(ens(rond((x, y, 15, 11)), trait([(x+13, y), (x+13, y-62)], 3.5), trait([(x+13, y-62), (x+34, y-44), (x+32, y-24)], [5, 4, 2])), c, 1, .5)
    return m.im
def gamin():   # le gamin de la Butte, qui peint un arc-en-ciel d'un coup de pinceau
    m = Mur(); C = [(214, 52, 48), (240, 140, 40), (244, 206, 70), (90, 170, 90), (60, 130, 200), (110, 80, 160)]
    for i, c in enumerate(C): r = 254-i*21; m.bombe(trait([(330+(r*1.02)*np.cos(t)*.92-60, 440+r*np.sin(t)*1.18) for t in np.linspace(-.42, -np.pi*.98, 9)], 11.5), c, 3, .30)
    m.bombe(ens(forme([(190, 640), (200, 560), (240, 520), (296, 524), (326, 570), (322, 650), (256, 668)]), trait([(312, 560), (372, 500), (420, 420)], [19, 15, 12]), trait([(204, 570), (166, 620), (176, 670)], [18, 15, 13]), trait([(226, 650), (216, 740), (206, 826)], [30, 22, 16]), trait([(288, 650), (306, 740), (318, 826)], [30, 22, 16]), forme([(180, 826), (222, 822), (224, 858), (160, 858)]), forme([(304, 822), (344, 826), (366, 858), (302, 858)])), NOIR, 6)
    m.bombe(ens(forme([(212, 470), (216, 424), (256, 408), (296, 424), (302, 470), (282, 512), (256, 522), (228, 510)]), rond((424, 408, 13, 14))), (226, 180, 150), 1, .2); m.bombe(ens(forme([(200, 440), (206, 398), (256, 378), (312, 396), (322, 430), (354, 444), (300, 444), (244, 432)]), trait([(236, 460), (246, 457)], 3), trait([(270, 457), (282, 460)], 3), trait([(238, 488), (258, 497), (278, 486)], 3.5), trait([(410, 440), (446, 356)], 5)), NOIR, 0, .1)
    m.bombe(ens(poly([(214, 528), (300, 528), (294, 550), (222, 550)]), trait([(292, 540), (330, 548), (350, 580)], [10, 9, 5])), ROUGE, 1, .1); m.bombe(forme([(438, 362), (462, 370), (474, 326), (462, 300), (444, 330)]), C[0], 2, .4); m.bombe(poly([(92, 780), (158, 780), (150, 858), (100, 858)]), (150, 152, 150), 0, .2); m.bombe(forme([(88, 786), (124, 772), (162, 786), (124, 796)]), C[4], 5, .2); return m.im
out = Image.new('RGBA', (2048, 896), (0, 0, 0, 0))
for i, f in enumerate((chat, cancan, accordeon, gamin)): out.paste(f().resize((512, 896), 3), (512*i, 0))
out.save(sys.argv[1], quality=88, method=6)

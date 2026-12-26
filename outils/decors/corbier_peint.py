# Les enseignes et les affiches du Corbier, peintes à la main (aucune photo) : python corbier_peint.py <dossier matieres>
import sys, math, os, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]; K = 2; FD = '/usr/share/fonts/'; R = np.random.default_rng(5)
import subprocess; CH = {}
def police(q, t):
    if q not in CH: CH[q] = subprocess.run(['fc-match', '-f', '%{file}|%{index}', q], capture_output=True, text=True).stdout.split('|')
    return ImageFont.truetype(CH[q][0], int(t), index=int(CH[q][1] or 0) & 0xffff)
SA, SN, SE, SI, FI = 'Inter Display:style=Black', 'Inter Display:style=Medium', 'Liberation Serif:bold', 'Liberation Serif:bold:italic', 'Caladea:bold:italic'
def ecrit(d, x, y, t, f, taille, c, lmax=None, anc='mm', ombre=None, esp=0):
    F = police(f, taille); l = d.textlength(t, font=F)
    if lmax and l > lmax: F = police(f, taille*lmax/l)
    if ombre: d.text((x+taille*.05, y+taille*.06), t, font=F, fill=ombre, anchor=anc)
    d.text((x, y), t, font=F, fill=c, anchor=anc)
# ---- seize rangs d'enseignes (2048 × 128) ; un rang peut être coupé en deux ou en quatre
W = H = 2048; im = Image.new('RGB', (W*K, H*K), (60, 36, 22)); d = ImageDraw.Draw(im)
def bois(x0, y0, x1, y1, c, n=4):
    h = (y1-y0)/n
    for i in range(n):
        q = 1+R.normal(0, .05); d.rectangle([x0, y0+i*h, x1, y0+(i+1)*h], fill=tuple(int(min(255, v*q)) for v in c))
        for _ in range(26): y = y0+(i+R.random())*h; x = R.uniform(x0, x1); l = R.uniform(80, 700); k = R.uniform(.82, 1.12); d.line([(x, y), (min(x1, x+l), y+R.normal(0, 3))], fill=tuple(int(min(255, v*q*k)) for v in c), width=2)
        d.line([(x0, y0+i*h), (x1, y0+i*h)], fill=tuple(int(v*.45) for v in c), width=4)
def rang(r, a, b, fond, texte, coul, f=SA, t=74, cadre=None, planches=0, sous=None, deco=None, ombre=None):
    x0, x1, y0, y1 = a*W*K, b*W*K, r*128*K, (r+1)*128*K
    if planches: bois(x0, y0, x1, y1, fond, planches)
    else: d.rectangle([x0, y0, x1, y1], fill=fond)
    if cadre: d.rectangle([x0+8, y0+8, x1-9, y1-9], outline=cadre, width=9)
    cx, cy = (x0+x1)/2, (y0+y1)/2; m = 150*K if deco else 30*K
    if deco: deco(x0+86*K, cy); deco(x1-86*K, cy)
    ecrit(d, cx, cy-(17*K if sous else 0), texte, f, t*K, coul, (x1-x0)-2*m, ombre=ombre)
    if sous: ecrit(d, cx, cy+38*K, sous, SN, 26*K, coul, (x1-x0)-2*m)
def cime(c, n=(250, 250, 246)):
    def f(x, y): s = 40*K; d.polygon([(x-s*1.5, y+s*.9), (x-s*.45, y-s*.7), (x-s*.05, y-.1*s), (x+s*.45, y-s*1.0), (x+s*1.5, y+s*.9)], fill=c); d.polygon([(x-s*.45, y-s*.7), (x-s*.75, y-s*.22), (x-s*.5, y-s*.32), (x-s*.32, y-s*.12), (x-s*.18, y-s*.28)], fill=n); d.polygon([(x+s*.45, y-s), (x+s*.12, y-s*.36), (x+s*.38, y-s*.42), (x+s*.55, y-s*.18), (x+s*.84, y-s*.36)], fill=n)
    return f
def flocon(c):
    def f(x, y):
        for k in range(6):
            a = k*math.pi/3; q = 42*K; ex, ey = math.cos(a), math.sin(a); d.line([(x, y), (x+ex*q, y+ey*q)], fill=c, width=7*K//1)
            for s in (-1, 1): b = a+s*.9; d.line([(x+ex*q*.55, y+ey*q*.55), (x+ex*q*.55+math.cos(b)*q*.32, y+ey*q*.55+math.sin(b)*q*.32)], fill=c, width=6*K)
    return f
def croix(c):
    def f(x, y): s = 40*K; d.rectangle([x-s, y-s*.34, x+s, y+s*.34], fill=c); d.rectangle([x-s*.34, y-s, x+s*.34, y+s], fill=c)
    return f
def skis(c):
    def f(x, y):
        for s in (-1, 1): d.line([(x-s*34*K, y+44*K), (x+s*30*K, y-38*K), (x+s*40*K, y-46*K)], fill=c, width=9*K, joint='curve')
    return f
def tartelette(x, y): d.pieslice([x-46*K, y-30*K, x+46*K, y+50*K], 0, 180, fill=(214, 160, 90)); [d.ellipse([x+u*K-15*K, y-12*K-15*K, x+u*K+15*K, y-12*K+15*K], fill=(188, 40, 62)) for u in (-32, -11, 11, 32)]
def etoile(c):
    def f(x, y): d.polygon([(x+(46 if k % 2 == 0 else 19)*K*math.sin(k*math.pi/5), y-(46 if k % 2 == 0 else 19)*K*math.cos(k*math.pi/5)) for k in range(10)], fill=c)
    return f
cr, ro, bl, ve = (246, 242, 232), (196, 32, 40), (26, 56, 134), (30, 104, 58)
rang(0, 0, 1, (112, 66, 36), 'LES ROCHES BLANCHES', cr, SE, 84, (232, 200, 130), 3, 'Bar  ·  Restaurant  ·  Pizzeria  ·  Terrasse au soleil', cime((214, 222, 232)), (50, 26, 14))
rang(1, 0, .5, cr, 'SHERPA', bl, SA, 86, ro, 0, 'Supermarché d’altitude', cime(ro)); rang(1, .5, 1, cr, 'GALERIE MARCHANDE', (52, 58, 66), SA, 60, (120, 126, 132), 0, 'Le Corbier  1550 m', cime((90, 108, 126)))
rang(2, 0, .5, cr, 'SKISET', ro, SA, 92, None, 0, 'Location de skis', skis(ro)); rang(2, .5, 1, cr, 'VÊTEMENTS · LOCATION', ro, SA, 60, None, 0, 'Combinaisons, anoraks, après-ski')
rang(3, 0, .5, (216, 78, 38), 'LOCATION DE SKIS', cr, SA, 64, None, 0, 'Alpin · Fond · Monoski', skis(cr)); rang(3, .5, 1, (226, 92, 40), 'quasar', cr, SI, 100, cr, 0, None, etoile((255, 214, 90)))
rang(4, 0, .5, bl, 'INTERSPORT', cr, SA, 80, cr, 0, 'Location · Réparation'); rang(4, .5, 1, bl, 'INTERSPORT', cr, SA, 80, cr, 0, 'Front de neige')
rang(5, 0, 1, ve, 'PHARMACIE', cr, SE, 92, (176, 212, 170), 0, None, croix((236, 250, 236)))
rang(6, 0, 1, (58, 44, 40), 'Pâtisserie « La Gourmande »', (244, 226, 188), FI, 82, (196, 156, 92), 0, 'Salon de thé  ·  Glaces  ·  Chocolats', tartelette)
rang(7, 0, .5, (238, 184, 36), 'JACK ★ CIRCUS', ro, SA, 76, ro, 0, 'Crêpes · Gaufres · Barbe à papa', etoile(bl), (255, 236, 150)); rang(7, .5, 1, (96, 26, 20), 'Le Refuge', (250, 220, 160), FI, 90, (214, 150, 70), 0, 'Bar de nuit')
rang(8, 0, 1, (30, 72, 158), 'LA PICORAILLE', cr, SE, 86, (240, 206, 110), 0, 'Bar  ·  Pizzeria au feu de bois  ·  Fondue  ·  Raclette', None)
rang(9, 0, .5, (38, 38, 46), 'SPORT 2000', cr, SA, 80, ro, 0, 'Location · Entretien', flocon(ro)); rang(9, .5, 1, (184, 104, 42), 'CAISSE DES REMONTÉES', cr, SA, 54, cr, 0, 'Forfaits · Journée · Semaine')
rang(10, 0, 1, (188, 28, 34), 'ÉCOLE DU SKI FRANÇAIS', cr, SA, 74, cr, 0, 'Cours collectifs  ·  Leçons particulières  ·  Jardin des neiges', etoile((250, 226, 150)))
rang(11, 0, .5, (92, 54, 30), 'SOUVENIRS', (244, 214, 150), SE, 80, (200, 150, 80), 3, 'Cadeaux · Cartes postales', flocon(cr)); rang(11, .5, 1, (106, 62, 34), 'Tabac · Presse', cr, SE, 74, (220, 70, 50), 3)
rang(12, 0, 1, (108, 60, 32), 'LE YÉTI', cr, SA, 92, (222, 60, 40), 3, 'Crêpes  ·  Pizzas  ·  Spécialités savoyardes', flocon(cr), (40, 20, 12))
rang(13, 0, .5, (28, 92, 160), 'PISCINE', cr, SA, 86, cr, 0, 'Solarium  ·  27°'); rang(13, .5, 1, (112, 66, 36), 'FROMAGERIE', (250, 228, 160), SE, 76, (232, 200, 130), 3, 'Beaufort · Tomme · Reblochon')
rang(14, 0, .5, (112, 66, 36), 'LE WAGON', cr, SE, 82, (190, 50, 40), 3, 'Restaurant savoyard'); rang(14, .5, 1, (200, 226, 240), 'IGLOO', (30, 80, 140), SA, 88, (30, 80, 140), 0, 'Discothèque', flocon((255, 255, 255)))
rang(15, 0, 1, (128, 34, 30), 'OFFICE DU TOURISME', cr, SA, 80, None, 0, 'Le Corbier  ·  Vallée de l’Arvan  ·  Savoie', cime((232, 236, 240)))
im = im.resize((W, H), Image.LANCZOS); a = np.asarray(im, float); y, x = np.mgrid[0:H, 0:W]; n = np.asarray(Image.fromarray(R.integers(0, 255, (128, 128)).astype('u1')).resize((W, H), Image.BICUBIC), float)/255; a *= (.93+.11*n)[..., None]; g = R.normal(0, 2.2, (H, W, 1)); yy = (y % 128)/128; a *= (1-.12*np.exp(-yy*14)-.10*np.exp(-(1-yy)*12))[..., None]
Image.fromarray((a+g).clip(0, 255).astype('u1')).save(f'{OUT}/corbierens.webp', quality=88, method=6)
# ---- douze affiches (512 × 682) : la montagne, les courses, la fondue, le plan des pistes
AW, AH = 512, 682; im = Image.new('RGB', (2048*K, 2048*K), (240, 236, 224)); d = ImageDraw.Draw(im)
FINI = im.copy(); AV = []
def range_():
    if AV: FINI.paste(im.crop(AV[-1]), AV[-1][:2])
def fond(i, haut, bas):   # (chaque affiche est mise de côté dès qu'elle est finie : rien ne déborde sur la voisine)
    range_(); AV.append(((i % 4)*AW*K, (i//4)*AH*K, (i % 4+1)*AW*K, (i//4+1)*AH*K)); x0, y0 = (i % 4)*AW*K, (i//4)*AH*K; a = np.linspace(0, 1, AH*K)[:, None, None]; im.paste(Image.fromarray((np.array(haut)*(1-a)+np.array(bas)*a).repeat(AW*K, 1).astype('u1')), (x0, y0)); return x0, y0, AW*K, AH*K
def chaine(x0, y0, w, h, b, amp, c, neige=None, s=0):
    g = np.random.default_rng(s); N = 9; X = np.linspace(0, w, N); Y = [b*h-amp*h*(.35+.65*g.random()) if i % 2 else b*h-amp*h*.25*g.random() for i in range(N)]; P = [(x0+x, y0+y_) for x, y_ in zip(X, Y)]
    d.polygon(P+[(x0+w, y0+h), (x0, y0+h)], fill=c)
    if neige:
        for i in range(1, N-1, 2):
            (ax, ay), (px, py), (bx_, by_) = P[i-1], P[i], P[i+1]; q = .5; d.polygon([(px, py), (px+(bx_-px)*q, py+(by_-py)*q), (px+(bx_-px)*.28, py+(by_-py)*.36), (px+w*.008, py+(by_-py)*.62), (px+(ax-px)*.25, py+(ay-py)*.34), (px+(ax-px)*q, py+(ay-py)*q)], fill=neige)
            d.polygon([(px, py), (px+(ax-px)*q, py+(ay-py)*q), (px+(ax-px)*.25, py+(ay-py)*.34), (px+w*.008, py+(by_-py)*.62)], fill=tuple(int(v*.80) for v in neige[:2])+(int(neige[2]*.92),))
def sapin(x, y, h, c): [d.polygon([(x-h*.24*(1-k*.22), y-h*k*.24), (x, y-h*(k*.24+.40)), (x+h*.24*(1-k*.22), y-h*k*.24)], fill=c) for k in range(3)]
def skieur(x, y, s, c, sens=1):   # penché dans la courbe, bâtons en arrière
    q = lambda u, v: (x+sens*u*s, y+v*s); d.line([q(-1.3, 1.15), q(1.2, .80), q(1.45, .62)], fill=(30, 30, 40), width=int(s*.12)); d.line([q(-1.1, 1.35), q(1.4, 1.0), q(1.65, .82)], fill=(200, 40, 40), width=int(s*.12))
    d.line([q(.1, .95), q(.45, .45), q(-.15, .1)], fill=(32, 40, 70), width=int(s*.30), joint='curve'); d.polygon([q(-.42, .18), q(.10, .24), q(.50, -.62), q(.02, -.72)], fill=c); d.line([q(.30, -.5), q(.72, -.12), q(.95, -.30)], fill=c, width=int(s*.20), joint='curve'); d.line([q(.95, -.30), q(-.5, .55)], fill=(40, 40, 40), width=int(s*.05)); d.ellipse([*sorted_(q(.22, -1.12), q(.70, -.64))], fill=(236, 190, 156)); d.pieslice([*sorted_(q(.18, -1.18), q(.72, -.66))], 180, 360, fill=(240, 200, 40)); d.line([q(.34, -.90), q(.72, -.88)], fill=(20, 20, 30), width=int(s*.13))
sorted_ = lambda a, b: (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
T = lambda x0, y0, w, u, v, t, f, k, c, lm=.88, om=None: ecrit(d, x0+w*u, y0+AH*K*v, t, f, k*K, c, w*lm, ombre=om)
x0, y0, w, h = fond(0, (40, 116, 196), (190, 224, 244)); chaine(x0, y0, w, h, .62, .42, (84, 104, 150), (252, 252, 250), 3); chaine(x0, y0, w, h, .76, .16, (238, 244, 250), None, 5); d.polygon([(x0, y0+h*.86), (x0+w, y0+h*.62), (x0+w, y0+h), (x0, y0+h)], fill=(250, 252, 254)); skieur(x0+w*.52, y0+h*.66, 74*K, (214, 40, 46)); [d.line([(x0+w*.02, y0+h*(.87+i*.012)), (x0+w*.42, y0+h*(.755+i*.012))], fill=(196, 212, 232), width=6) for i in (0, 2)]; T(x0, y0, w, .5, .10, 'LE CORBIER', SA, 86, (255, 255, 255), om=(24, 60, 120)); T(x0, y0, w, .5, .93, 'SAVOIE · 1550 – 2265 m', SA, 40, (24, 60, 120))
x0, y0, w, h = fond(1, (252, 246, 226), (244, 222, 176)); d.rectangle([x0+w*.06, y0+h*.05, x0+w*.94, y0+h*.95], outline=(150, 40, 30), width=10); T(x0, y0, w, .5, .15, 'Soirée', FI, 84, (150, 40, 30)); T(x0, y0, w, .5, .27, 'FONDUE', SE, 110, (96, 48, 24), .8); d.ellipse([x0+w*.24, y0+h*.46, x0+w*.76, y0+h*.60], fill=(170, 44, 36)); d.pieslice([x0+w*.24, y0+h*.36, x0+w*.76, y0+h*.74], 0, 180, fill=(170, 44, 36)); d.ellipse([x0+w*.27, y0+h*.47, x0+w*.73, y0+h*.585], fill=(250, 212, 104)); [d.line([(x0+w*(.42+.09*i), y0+h*.52), (x0+w*(.30+.22*i), y0+h*.36)], fill=(70, 60, 56), width=10) for i in range(3)]; d.line([(x0+w*.76, y0+h*.52), (x0+w*.90, y0+h*.48)], fill=(120, 30, 24), width=30); T(x0, y0, w, .5, .82, 'Tous les mardis — 95 F', SE, 46, (96, 48, 24)); T(x0, y0, w, .5, .89, 'Accordéon et vin chaud', SI, 38, (150, 40, 30))
x0, y0, w, h = fond(2, (16, 24, 66), (60, 60, 130)); [d.ellipse([q0, q1, q0+r, q1+r], fill=(255, 255, 240)) for q0, q1, r in zip(R.uniform(x0, x0+w, 70), R.uniform(y0, y0+h*.6, 70), R.uniform(3, 9, 70))]; chaine(x0, y0, w, h, .74, .34, (34, 44, 92), (150, 166, 214), 8); P = [(x0+w*(.5+.32*math.sin(t*5)*t), y0+h*(.46+.50*t)) for t in np.linspace(.05, 1, 60)]; d.line(P, fill=(255, 190, 80), width=16); [d.ellipse([p[0]-13, p[1]-13, p[0]+13, p[1]+13], fill=(255, 240, 190)) for p in P[::3]]; T(x0, y0, w, .5, .12, 'DESCENTE', SA, 92, (255, 236, 180)); T(x0, y0, w, .5, .22, 'AUX FLAMBEAUX', SA, 60, (255, 236, 180)); T(x0, y0, w, .5, .93, '31 décembre · 18 h', SA, 42, (255, 255, 255))
x0, y0, w, h = fond(3, (214, 234, 246), (246, 250, 252)); T(x0, y0, w, .5, .07, 'PLAN DES PISTES', SA, 52, (26, 56, 134)); chaine(x0, y0, w, h*.9, .52, .34, (176, 200, 224), (255, 255, 255), 12)
for i, c in enumerate(((40, 150, 70), (36, 96, 190), (200, 40, 44), (30, 30, 34), (36, 96, 190), (40, 150, 70))): g = np.random.default_rng(60+i); u = .12+.15*i; P = [(x0+w*(u+.05*math.sin(t*6+i)+(.5-u)*.35*t), y0+h*(.36+.44*t)) for t in np.linspace(0, 1, 30)]; d.line(P, fill=c, width=12, joint='curve'); d.line([(P[0][0]+30, P[0][1]), (P[-1][0]+60, P[-1][1])], fill=(90, 90, 96), width=4)
[sapin(x0+R.uniform(.05, .95)*w, y0+R.uniform(.62, .84)*h, 40*K*R.uniform(.7, 1.2), (52, 108, 74)) for _ in range(26)]; d.rectangle([x0+w*.06, y0+h*.86, x0+w*.94, y0+h*.96], fill=(255, 255, 255)); [(d.line([(x0+w*(.10+.21*i), y0+h*.91), (x0+w*(.15+.21*i), y0+h*.91)], fill=c, width=14), ecrit(d, x0+w*(.165+.21*i), y0+h*.91, t, SN, 22*K, (40, 40, 40), anc='lm')) for i, (c, t) in enumerate((((40, 150, 70), 'verte'), ((36, 96, 190), 'bleue'), ((200, 40, 44), 'rouge'), ((30, 30, 34), 'noire')))]
x0, y0, w, h = fond(4, (250, 206, 60), (244, 140, 40)); [d.polygon([(x0+w*.5, y0+h*.52), (x0+w*.5+w*1.2*math.cos(a), y0+h*.52+w*1.2*math.sin(a)), (x0+w*.5+w*1.2*math.cos(a+.16), y0+h*.52+w*1.2*math.sin(a+.16))], fill=(252, 224, 120)) for a in np.arange(0, 6.28, .32)]; im.paste(im.crop((x0, y0, x0+w, y0+h)), (x0, y0)); skieur(x0+w*.46, y0+h*.52, 92*K, (30, 84, 180)); T(x0, y0, w, .5, .12, 'SLALOM', SA, 110, (180, 30, 36)); T(x0, y0, w, .5, .86, 'Coupe des vacanciers', SA, 46, (110, 30, 20)); T(x0, y0, w, .5, .93, 'inscriptions à l’École de ski', SN, 32, (110, 30, 20))
x0, y0, w, h = fond(5, (244, 244, 240), (226, 232, 236)); d.rectangle([x0, y0, x0+w, y0+h*.18], fill=(200, 32, 40)); T(x0, y0, w, .5, .09, 'LOCATION', SA, 84, (255, 255, 255))
for i, (a, b) in enumerate((('Skis + chaussures', '62 F'), ('Monoski', '85 F'), ('Ski de fond', '45 F'), ('Luge', '18 F'), ('Raquettes', '30 F'), ('Casque enfant', '12 F'))): yy = y0+h*(.27+.105*i); ecrit(d, x0+w*.08, yy, a, SN, 34*K, (40, 44, 52), anc='lm'); ecrit(d, x0+w*.92, yy, b, SA, 40*K, (200, 32, 40), anc='rm'); d.line([(x0+w*.08, yy+h*.045), (x0+w*.92, yy+h*.045)], fill=(190, 196, 200), width=3)
T(x0, y0, w, .5, .94, 'le jour, caution demandée', SN, 26, (110, 114, 120))
x0, y0, w, h = fond(6, (120, 182, 220), (230, 240, 230)); chaine(x0, y0, w, h, .56, .30, (120, 128, 150), (250, 250, 250), 21); chaine(x0, y0, w, h, .66, .12, (108, 150, 70), None, 22); chaine(x0, y0, w, h, .80, .06, (134, 176, 78), None, 23); [d.ellipse([a_, b_, a_+16, b_+16], fill=c) for a_, b_, c in zip(R.uniform(x0, x0+w, 120), R.uniform(y0+h*.80, y0+h*.99, 120), [((250, 210, 50), (240, 240, 250), (80, 90, 210), (230, 90, 120))[i % 4] for i in range(120)])]
bx_, by_ = x0+w*.5, y0+h*.72; d.ellipse([bx_-90*K, by_-46*K, bx_+80*K, by_+46*K], fill=(150, 84, 44)); d.ellipse([bx_+54*K, by_-70*K, bx_+124*K, by_-14*K], fill=(140, 76, 40)); [d.rectangle([bx_+q*K, by_+20*K, bx_+(q+16)*K, by_+92*K], fill=(130, 70, 38)) for q in (-74, -40, 26, 54)]; d.ellipse([bx_+70*K, by_-46*K, bx_+124*K, by_-20*K], fill=(240, 226, 206)); d.polygon([(bx_+66*K, by_-66*K), (bx_+58*K, by_-96*K), (bx_+80*K, by_-70*K)], fill=(236, 226, 200)); d.ellipse([bx_+44*K, by_-6*K, bx_+70*K, by_+26*K], fill=(214, 170, 60)); T(x0, y0, w, .5, .11, 'L’ÉTÉ', SE, 100, (255, 255, 255), om=(40, 90, 130)); T(x0, y0, w, .5, .21, 'au Corbier', FI, 70, (255, 255, 255), om=(40, 90, 130))
x0, y0, w, h = fond(7, (250, 250, 246), (250, 250, 246)); T(x0, y0, w, .5, .08, 'GRAND LOTO', SA, 72, (26, 56, 134))
for r in range(5):
    for c in range(5): q = R.integers(1, 90); X, Y = x0+w*(.10+.16*c), y0+h*(.17+.115*r); d.rectangle([X, Y, X+w*.15, Y+h*.105], outline=(26, 56, 134), width=4, fill=(255, 226, 120) if (r*5+c) % 3 == 0 else (255, 255, 255)); ecrit(d, X+w*.075, Y+h*.052, str(q), SA, 42*K, (200, 32, 40))
T(x0, y0, w, .5, .82, 'Vendredi 20 h 30', SA, 46, (26, 56, 134)); T(x0, y0, w, .5, .90, '1er lot : une paire de skis', SN, 36, (60, 60, 66))
x0, y0, w, h = fond(8, (36, 92, 70), (24, 66, 52)); T(x0, y0, w, .5, .10, 'LE BUREAU', SE, 66, (244, 226, 170)); T(x0, y0, w, .5, .18, 'DES GUIDES', SE, 66, (244, 226, 170)); chaine(x0, y0, w, h, .82, .46, (74, 128, 108), (240, 246, 240), 31); d.line([(x0+w*.2, y0+h*.86), (x0+w*.34, y0+h*.62), (x0+w*.46, y0+h*.50)], fill=(230, 90, 40), width=8); [d.ellipse([q0-14, q1-34, q0+14, q1], fill=(230, 60, 40)) for q0, q1 in ((x0+w*.2, y0+h*.86), (x0+w*.34, y0+h*.62), (x0+w*.46, y0+h*.50))]; T(x0, y0, w, .5, .94, 'Aiguilles d’Arves 3514 m', SI, 42, (244, 226, 170))
x0, y0, w, h = fond(9, (244, 214, 222), (252, 240, 232)); T(x0, y0, w, .5, .12, 'La Gourmande', FI, 76, (130, 36, 52)); d.ellipse([x0+w*.12, y0+h*.62, x0+w*.88, y0+h*.80], fill=(255, 255, 255), outline=(200, 170, 170), width=5); d.pieslice([x0+w*.2, y0+h*.40, x0+w*.8, y0+h*.86], 0, 180, fill=(206, 146, 78)); d.ellipse([x0+w*.2, y0+h*.54, x0+w*.8, y0+h*.71], fill=(224, 170, 96)); [d.ellipse([x0+w*(.5+.24*math.cos(a)*r_)-26, y0+h*(.625+.06*math.sin(a)*r_)-26, x0+w*(.5+.24*math.cos(a)*r_)+26, y0+h*(.625+.06*math.sin(a)*r_)+26], fill=(58, 50, 110)) for r_ in (1, .66, .3) for a in np.arange(0, 6.28, .42/r_)]; T(x0, y0, w, .5, .26, 'Tarte aux myrtilles', SE, 46, (90, 50, 60)); T(x0, y0, w, .5, .91, 'maison · 16 F la part', SN, 36, (90, 50, 60))
x0, y0, w, h = fond(10, (30, 30, 36), (60, 20, 60)); [d.polygon([(x0+w*.5, y0+h*.32), (x0+w*(.5+1.4*math.sin(a)), y0+h*1.1), (x0+w*(.5+1.4*math.sin(a+.10)), y0+h*1.1)], fill=c) for a, c in zip(np.linspace(-1, .9, 7), ((190, 40, 120), (40, 90, 190), (220, 170, 40), (60, 170, 90), (190, 40, 120), (40, 90, 190), (220, 170, 40)))]; d.ellipse([x0+w*.34, y0+h*.20, x0+w*.66, y0+h*.44], fill=(200, 206, 216)); [d.line([(x0+w*.34, y0+h*(.22+.025*i)), (x0+w*.66, y0+h*(.22+.025*i))], fill=(110, 116, 130), width=3) for i in range(9)]; T(x0, y0, w, .5, .11, 'DISCO IGLOO', SA, 76, (255, 230, 90)); T(x0, y0, w, .5, .90, 'jusqu’à l’aube · entrée 50 F', SN, 40, (255, 255, 255))
x0, y0, w, h = fond(11, (250, 248, 240), (238, 236, 226)); d.rectangle([x0, y0, x0+w, y0+h*.14], fill=(26, 56, 134)); T(x0, y0, w, .5, .07, 'MÉTÉO DES NEIGES', SA, 46, (255, 255, 255))
for i, (a, b) in enumerate((('Station 1550 m', '80 cm'), ('Sommet 2265 m', '165 cm'), ('Température', '– 6 °'), ('Vent', 'faible'), ('Avalanche', '2 / 5'))): yy = y0+h*(.24+.12*i); ecrit(d, x0+w*.08, yy, a, SN, 36*K, (50, 54, 60), anc='lm'); ecrit(d, x0+w*.92, yy, b, SE, 42*K, (26, 56, 134), anc='rm'); d.line([(x0+w*.08, yy+h*.05), (x0+w*.92, yy+h*.05)], fill=(180, 180, 176), width=3)
flocon((120, 170, 214))(x0+w*.5, y0+h*.90)
range_(); im = FINI.resize((2048, 2048), Image.LANCZOS); im.save(f'{OUT}/corbieraff.webp', quality=86, method=6)
for n in ('ens', 'aff'): Image.new('RGB', (64, 64), (128, 128, 255)).save(f'{OUT}/corbier{n}_n.webp', quality=80); print(n, os.path.getsize(f'{OUT}/corbier{n}.webp')//1024)

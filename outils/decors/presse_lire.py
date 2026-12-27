# (10.598) Les couvertures et les unes du kiosque en grand, pour les lire (public/decors/presse) ; tiré de presse.py
# La presse du kiosque, à Paris en 1990 : vingt-quatre couvertures de magazines et quatre unes de journaux, titres inventés, dessinés à la main
#   python presse.py <dossier des matières> [aperçu]     Planche 1024 : trois rangées de huit couvertures (128×176), puis quatre journaux (256×400) à partir de 528
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
K = 6; W = 1024; im = Image.new('RGB', (W*K, W*K), (236, 230, 214)); D = ImageDraw.Draw(im); FL = '/usr/share/fonts/truetype/liberation/'; R = np.random.default_rng(1990); X0 = Y0 = 0
F = lambda s, f='LiberationSans-Bold.ttf': ImageFont.truetype(FL+f, int(s*K)); SE = 'LiberationSerif-Bold.ttf'; SI = 'LiberationSerif-BoldItalic.ttf'; NA = 'LiberationSans-Bold.ttf'
P = lambda *p: [((X0+a)*K, (Y0+b)*K) for a, b in p]
def el(x, y, a, b, c, o=None, w=1): D.ellipse(P((x-a, y-b), (x+a, y+b)), fill=c, outline=o, width=int(w*K))
def po(c, *p): D.polygon(P(*p), fill=c)
def re(x0, y0, x1, y1, c, r=0): D.rounded_rectangle(P((x0, y0), (x1, y1)), r*K, fill=c)
def li(c, w, *p): D.line(P(*p), fill=c, width=int(w*K), joint='curve')
def tx(t, x, y, h, c, f='LiberationSans-Bold.ttf', larg=118, a='mm'):
    while D.textlength(t, font=F(h, f)) > larg*K: h -= .5
    D.text(((X0+x)*K, (Y0+y)*K), t, font=F(h, f), fill=c, anchor=a)
N, B, G = (24, 24, 30), (250, 248, 240), (120, 124, 130)
def ballon(): el(64, 98, 34, 34, B, N, 1.5); po(N, *[(64+11*np.sin(a), 98-11*np.cos(a)) for a in np.arange(5)*2*np.pi/5]); [(li(N, 1.5, (64+11*np.sin(a), 98-11*np.cos(a)), (64+24*np.sin(a), 98-24*np.cos(a))), po(N, *[(64+q*np.sin(a+e), 98-q*np.cos(a+e)) for q, e in ((24, -.22), (32.5, -.30), (33.5, 0), (32.5, .30), (24, .22))])) for a in np.arange(5)*2*np.pi/5]
def auto(): re(16, 96, 112, 116, (206, 30, 34), 6); po((206, 30, 34), (34, 97), (48, 78), (82, 78), (98, 97)); po((186, 214, 230), (40, 95), (50, 81), (64, 81), (64, 95)); po((186, 214, 230), (68, 95), (68, 81), (80, 81), (90, 95)); [(el(x, 116, 11, 11, N), el(x, 116, 5, 5, G)) for x in (38, 90)]; re(106, 100, 113, 106, (250, 226, 120))
def robe(): el(64, 62, 7, 9, (226, 180, 148)); el(64, 56, 9, 7, (70, 36, 24)); po((30, 70, 150), (52, 74), (76, 74), (72, 98), (96, 146), (32, 146), (56, 98)); re(55, 95, 73, 100, (240, 196, 60)); li((226, 180, 148), 5, (53, 76), (40, 96), (54, 100)); li((226, 180, 148), 5, (75, 76), (90, 90), (102, 72))
def tele(): re(22, 64, 106, 126, (108, 66, 36), 5); re(29, 71, 84, 119, (150, 196, 210), 9); [el(95, y, 5, 5, (226, 200, 150)) for y in (80, 96)]; li(N, 2, (50, 46), (64, 63), (84, 44)); re(36, 128, 44, 136, N); re(84, 128, 92, 136, N); po((236, 90, 60), (48, 82), (48, 108), (70, 95))
def guitare(): el(52, 118, 20, 18, (204, 40, 30)); el(60, 98, 15, 14, (204, 40, 30)); li((70, 40, 20), 6, (58, 104), (92, 56)); re(88, 46, 100, 58, (204, 40, 30), 2); re(46, 110, 60, 116, B); [li(B, .5, (54+q, 112+q*.7), (91+q, 58+q*.7)) for q in (-1.5, 0, 1.5)]
def plat(): el(64, 104, 42, 26, B, G, 1.5); el(64, 104, 32, 18, (236, 230, 214)); el(56, 102, 17, 10, (150, 70, 34)); [el(80+q % 2*8, 98+q*4, 4, 4, (90, 150, 60)) for q in range(4)]; el(48, 114, 5, 4, (220, 60, 40)); li(G, 3, (14, 82), (14, 126)); li(G, 3, (114, 82), (114, 126))
def pyr(): el(98, 68, 12, 12, (252, 236, 160)); po((214, 160, 84), (8, 140), (56, 72), (104, 140)); po((170, 116, 58), (56, 72), (104, 140), (70, 140)); re(0, 138, 128, 150, (232, 196, 124)); li(N, 1.5, (100, 138), (104, 118), (110, 112)); el(106, 110, 8, 3, (50, 110, 60))
def poisson(): po((90, 140, 160), (90, 98), (114, 82), (108, 98), (114, 116)); el(60, 98, 36, 17, (110, 160, 176)); el(36, 94, 4, 4, B); el(35, 94, 2, 2, N); [D.arc(P((x-6, 88), (x+6, 108)), -60, 60, fill=(60, 100, 120), width=K) for x in (54, 64, 74, 84)]; li(N, 1, (16, 46), (24, 98))
def grille():
    [re(20+x*11, 56+y*11, 30+x*11, 66+y*11, N if (x*7+y*5+x*y) % 6 == 0 else B) for x in range(8) for y in range(8)]; [tx(chr(65+int(R.integers(0, 26))), 25+x*11, 61.5+y*11, 7, (50, 70, 140)) for x in range(8) for y in range(8) if (x*7+y*5+x*y) % 6 and R.random() < .35]
def marteau(): li((166, 110, 56), 8, (38, 138), (78, 76)); po(G, (58, 60), (96, 84), (88, 96), (66, 82), (52, 78)); li(G, 5, (92, 136), (54, 92)); re(86, 118, 100, 142, (206, 40, 30), 4)
def pellicule(): re(26, 76, 86, 118, N, 4); [el(x, 66, 14, 14, G, N, 1) for x in (42, 70)]; po(G, (86, 90), (106, 78), (106, 116), (86, 104)); li(N, 3, (46, 118), (34, 146)); li(N, 3, (66, 118), (78, 146))
def saturne(): [el(int(R.integers(4, 124)), int(R.integers(40, 150)), .8, .8, B) for _ in range(60)]; el(64, 98, 26, 26, (228, 186, 120)); re(39, 92, 89, 95, (196, 140, 84)); D.arc(P((16, 86), (112, 112)), -20, 200, fill=(240, 220, 170), width=4*K)
def ordi(): re(28, 62, 100, 112, (222, 214, 194), 3); re(35, 68, 86, 105, (16, 40, 28)); [tx(t, 38, 74+q*8, 6, (110, 240, 130), a='lm') for q, t in enumerate(('10 CLS', '20 PRINT', '30 GOTO 10'))]; re(20, 116, 108, 134, (222, 214, 194), 2); [re(25+q*8, 119+r*5, 31+q*8, 122+r*5, G) for q in range(10) for r in range(3)]
def velo():
    for x in (38, 92): el(x, 116, 18, 18, None, N, 2)
    li((236, 196, 30), 4, (38, 116), (54, 90), (84, 90), (62, 116), (38, 116)); li((236, 196, 30), 4, (62, 116), (52, 82)); li((236, 196, 30), 4, (92, 116), (82, 80)); li(N, 3, (76, 78), (90, 78), (92, 86)); li(N, 4, (46, 81), (58, 81))
def pomme(): el(54, 104, 22, 24, (200, 40, 40)); el(74, 104, 22, 24, (200, 40, 40)); li((90, 56, 30), 3, (64, 84), (68, 68)); po((90, 160, 70), (68, 74), (84, 62), (92, 72), (78, 80)); el(48, 96, 5, 8, (240, 130, 120))
def ourson(): [el(x, 74, 10, 10, (160, 100, 50)) for x in (44, 84)]; el(64, 126, 28, 26, (176, 114, 60)); el(64, 90, 26, 24, (186, 124, 66)); el(64, 98, 11, 9, (232, 200, 150)); el(64, 94, 4, 3, N); [el(x, 84, 3, 3, N) for x in (54, 74)]; el(64, 128, 15, 15, (232, 200, 150))
def cheval(): po((122, 72, 40), (44, 148), (48, 108), (66, 80), (74, 62), (80, 72), (98, 98), (94, 110), (78, 106), (86, 148)); po(N, (44, 126), (46, 104), (64, 76), (72, 64), (62, 96), (54, 122)); el(80, 84, 2, 2, N)
def appareil(): re(20, 78, 108, 124, N, 5); re(48, 68, 80, 80, N, 3); el(64, 101, 20, 20, G); el(64, 101, 14, 14, (40, 60, 90)); el(59, 96, 4, 4, B); re(88, 84, 100, 90, (240, 230, 170))
def fauteuil(): re(30, 76, 98, 112, (60, 120, 110), 10); re(22, 96, 40, 128, (46, 100, 92), 6); re(88, 96, 106, 128, (46, 100, 92), 6); re(38, 106, 90, 124, (80, 146, 132), 4); [re(x, 128, x+4, 138, (90, 56, 30)) for x in (28, 96)]; li((230, 180, 60), 2, (110, 138), (110, 62)); po((250, 220, 130), (100, 62), (120, 62), (115, 48), (105, 48))
def tour(): [li((90, 60, 44), 3, (64-s*(4+26*q**2.2), 60+84*q), (64-s*(4+26*(q+.2)**2.2), 60+84*(q+.2))) for s in (-1, 1) for q in np.arange(0, 1, .2)]; re(50, 104, 78, 108, (90, 60, 44)); re(42, 122, 86, 127, (90, 60, 44)); [li((90, 60, 44), 1, (64-w, y), (64+w, y-8)) for w, y in ((6, 80), (7, 92), (10, 102))]; li((90, 60, 44), 2, (64, 46), (64, 62))
def laine(): [el(x, y, 17, 17, c) for x, y, c in ((44, 114, (210, 60, 90)), (82, 114, (60, 130, 190)), (63, 88, (240, 190, 60)))]; [D.arc(P((x-17, y-9+q*6), (x+17, y+9+q*6)), 200, 340, fill=B, width=K) for x, y in ((44, 114), (82, 114), (63, 88)) for q in (-1, 0, 1)]; li(G, 2, (30, 60), (94, 134)); li(G, 2, (98, 60), (34, 134))
def tulipes(): [(li((70, 130, 60), 3, (x, 148), (x, y+10)), el(x, y, 9, 12, c), po(c, (x-9, y-2), (x-7, y-16), (x, y-6), (x+7, y-16), (x+9, y-2))) for x, y, c in ((34, 92, (220, 50, 60)), (64, 80, (250, 190, 50)), (94, 94, (170, 70, 160)))]
def moto(): [el(x, 118, 16, 16, None, N, 5) for x in (34, 96)]; po((30, 80, 170), (46, 102), (58, 84), (84, 86), (90, 102), (70, 112)); re(34, 86, 58, 93, N, 3); li(G, 3, (96, 118), (84, 80), (76, 74)); re(56, 104, 76, 118, G, 2); li(G, 3, (74, 118), (28, 122))
def raquette(): el(54, 84, 22, 28, None, (190, 50, 40), 4); [li(B, .7, (54+q*5, 58), (54+q*5, 110)) for q in range(-3, 4)]; [li(B, .7, (34, 84+q*6), (74, 84+q*6)) for q in range(-3, 4)]; li((90, 50, 30), 6, (60, 110), (74, 146)); el(94, 118, 9, 9, (214, 230, 70))
MAG = [('MONDIAL', 'ITALIE 90', ballon, (40, 130, 80), B, 'Le guide des 24 équipes'), ('AUTO-ROUTE', '', auto, (236, 196, 60), N, 'Au volant des 16 soupapes'), ('ÉLÉGANTE', '', robe, (244, 214, 214), (170, 30, 80), 'Les robes du printemps'), ('TÉLÉ-SEMAINE', '', tele, (206, 40, 44), B, 'Tous vos programmes'), ('ROCK STAR', '', guitare, (26, 26, 34), (250, 220, 60), 'Le poster géant'), ('BONNE TABLE', '', plat, (232, 210, 168), (130, 40, 30), '40 recettes à 20 francs'), ('GRAND LARGE', '', pyr, (96, 164, 206), B, 'Égypte : le Nil à la voile'), ('PÊCHE EN RIVIÈRE', '', poisson, (204, 226, 214), (20, 80, 80), "L'ouverture de la truite"),
       ('MOTS EN GRILLE', '', grille, (250, 206, 90), (30, 50, 120), '64 pages · 8 F'), ('SYSTÈME BRICO', '', marteau, (240, 226, 190), (190, 60, 20), 'Une bibliothèque en 2 jours'), ("L'ÉCRAN", '', pellicule, (222, 224, 230), (180, 20, 30), 'Les films de Noël'), ('CIEL ET ESPACE NOIR', '', saturne, (14, 18, 44), (240, 220, 160), 'Un télescope en orbite'), ('MICRO PASSION', '', ordi, (120, 170, 190), N, 'Programmez en Basic'), ('LA ROUE LIBRE', '', velo, (220, 234, 244), (30, 60, 130), "Les cols de l'été"), ('SANTÉ DU JOUR', '', pomme, (226, 240, 212), (40, 110, 50), 'Une pomme, et la forme !'), ('PETIT OURSON', '', ourson, (250, 214, 120), (200, 60, 60), 'Découpages et comptines'),
       ('AU GALOP', '', cheval, (206, 222, 180), (90, 50, 30), 'Mon premier poney'), ('PHOTO CLUB', '', appareil, (230, 226, 216), (200, 40, 30), '12 reflex au banc'), ('INTÉRIEURS', '', fauteuil, (244, 232, 214), (40, 90, 84), 'Petits espaces, grandes idées'), ('PARIS FLÂNERIES', '', tour, (246, 206, 160), (140, 40, 40), 'Les passages couverts'), ('TRICOT FACILE', '', laine, (236, 226, 240), (160, 40, 90), '18 modèles expliqués'), ('MON JARDIN', '', tulipes, (214, 236, 214), (30, 100, 50), 'Plantez vos bulbes'), ('DEUX TEMPS', '', moto, (240, 236, 226), (20, 60, 150), 'Essai : 125 contre 125'), ('SMASH', '', raquette, (196, 104, 62), B, 'Roland-Garros en couleurs')]
for k, (t, u, f, fond, c, s) in enumerate(MAG):
    X0, Y0 = (k % 8)*128, (k//8)*176; re(0, 0, 128, 176, fond); po(tuple(int(q*.93) for q in fond), (0, 176), (128, 60), (128, 176)); f(); tx(t, 64, 19, 27, c, (SE, 'LiberationSans-Bold.ttf', SI, NA)[k % 4]); u and tx(u, 64, 42, 15, (250, 220, 60), NA); re(0, 154, 128, 176, c); tx(s, 64, 165, 10.5, fond, NA); tx(f'N° {90+k*7} · {8+k*3 % 14} F', 124, 35 if not u else 146, 6.5, c, NA, a='rm'); [re(6+q*1.6, 141, 6.8+q*1.6+(q*5 % 3)*.3, 150, N) for q in range(13)]
UNES = [('LE COURRIER DU BOULEVARD', SE, "L'ALLEMAGNE RÉUNIFIÉE", 'Une nuit de fête à Berlin', 0), ("LA GAZETTE DU FAUBOURG", SI, 'TUNNEL SOUS LA MANCHE', 'Français et Anglais se serrent la main', 1), ("L'ÉCHO SPORTIF", 'LiberationSans-Bold.ttf', 'QUEL MATCH !', 'Le Parc des Princes debout', 2), ('PARIS-SOIRÉE', NA, 'LE TGV À 515 KM/H', 'Record du monde battu', 3)]
for k, (t, f, u, s, i) in enumerate(UNES):
    X0, Y0 = k*256, 528; pa = [(240, 236, 224), (238, 232, 216), (250, 224, 90), (242, 240, 232)][k]; re(0, 0, 256, 400, pa); re(0, 0, 0, 0, N)
    if i > 1: re(6, 8, 250, 52, (200, 30, 34)); tx(t, 128, 30, 38, B, f, 232)
    else: tx(t, 128, 30, 38, N, f, 244)
    li(N, 1.5, (6, 58), (250, 58)); tx('PARIS · ANNÉE 1990 · 5 FRANCS', 128, 65, 8, N, SE); li(N, .8, (6, 72), (250, 72)); tx(u, 128, 94, 32, N, NA if i > 1 else SE, 242); tx(s, 128, 118, 15, (70, 70, 70), SI, 240)
    x0, y0, x1, y1 = 8, 132, 166, 240; re(x0, y0, x1, y1, (176, 174, 166)); g = (90, 90, 88)
    if i == 0: [re(20+q*26, 176, 30+q*26, 226, g) for q in range(6)]; re(12, 164, 162, 176, g); re(56, 150, 118, 164, g); [el(12+q*7.6, 232+(q*5 % 4), 5, 6, (40, 40, 40)) for q in range(20)]
    elif i == 1: el(87, 196, 46, 46, (60, 60, 58)); el(87, 196, 36, 36, (200, 198, 190)); [(el(x, 184, 8, 9, (50, 50, 50)), re(x-11, 193, x+11, 232, (50, 50, 50), 4)) for x in (68, 106)]; li((50, 50, 50), 6, (76, 204), (98, 204))
    elif i == 2: re(8, 214, 166, 240, (130, 130, 126)); X0 += 24; Y0 += 86; ballon(); X0 -= 24; Y0 -= 86
    else: po(B, (14, 214), (54, 178), (166, 172), (166, 220), (24, 222)); po((40, 40, 40), (34, 194), (58, 182), (76, 181), (64, 196)); li((60, 60, 60), 4, (18, 212), (166, 206)); li((60, 60, 60), 2, (8, 228), (166, 226))
    def col(x, y, w, h): [li((110, 108, 102), 1.1, (x, q), (x+w*(1 if R.random() > .16 else R.uniform(.4, .9)), q)) for q in np.arange(y, y+h, 3.6)]
    [(tx(m, 174, 138+q*54, 11, N, NA, 76, 'lm'), col(174, 148+q*54, 74, 36)) for q, m in enumerate(('MÉTRO : LA GRÈVE', 'NEIGE SUR PARIS'))]; [(tx(m, 8+q*82, 254, 12, N, SE, 76, 'lm'), col(8+q*82, 266, 76, 122)) for q, m in enumerate(('Les Halles', 'Bourse : +2 %', 'Mots croisés'))]

import os; O='/home/user/ancien-de-la-caserne-nf/public/decors/presse'; os.makedirs(O, exist_ok=True)
for k in range(24):
    x, y = (k%8)*128*K, (k//8)*176*K
    if k in (0,3,4,5,8,10,11,12,13,15,16,19): im.crop((x,y,x+128*K,y+176*K)).resize((640,880),Image.LANCZOS).save(f'{O}/m{k}.webp',quality=84)
for k in range(4): im.crop((k*256*K,528*K,(k+1)*256*K,928*K)).resize((900,1406),Image.LANCZOS).save(f'{O}/j{k}.webp',quality=82)

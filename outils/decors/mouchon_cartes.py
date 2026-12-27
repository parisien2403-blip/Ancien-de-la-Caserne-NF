"""(10.610) Chez Mouchon : la planche des cartes, des affiches et des autocollants de vitrine, composée avec les dessins de mouchon_dessins.py ($MO) ; et la fresque réduite.
   python mouchon_cartes.py   ->  public/decors/rue/mouchon-cartes.webp + mouchon-cartes.json {nom:[x,y,l,h]}, mouchon-fresque.webp"""
import os, json, math, sys; import numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.environ['MO']; ICI = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(ICI, '../../public/decors/rue'); LG = os.path.join(ICI, '../../public/fonts/LuckiestGuy.ttf'); SAN = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'; NB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F = lambda p, t: ImageFont.truetype(p, t)
def im(n, w=None, h=None):
    a = Image.open(f'{D}/{n}.png').convert('RGBA'); a = a.crop(a.getbbox()); k = min((w or 1e9)/a.width, (h or 1e9)/a.height); return a.resize((max(1, round(a.width*k)), max(1, round(a.height*k))), Image.LANCZOS)
def pose(I, a, cx, cy): I.alpha_composite(a, (round(cx-a.width/2), round(cy-a.height/2)))
def mot(I, x, y, t, p, s, c, bord=None, b=0, anc='mm', larg=None):
    f = F(p, s)
    while larg and f.getlength(t) > larg and s > 8: s -= 1; f = F(p, s)
    ImageDraw.Draw(I).text((x, y), t, font=f, fill=c, anchor=anc, stroke_width=b, stroke_fill=bord); return s
def fond(w, h, a, b=None):   # un dégradé doux
    a = np.array([int(a[i:i+2], 16) for i in (1, 3, 5)], float); b = np.array([int(b[i:i+2], 16) for i in (1, 3, 5)], float) if b else a; t = np.linspace(0, 1, h)[:, None, None]; k = np.broadcast_to(a+(b-a)*t, (h, w, 3)).astype(np.uint8); I = Image.fromarray(k).convert('RGBA'); return I
def arc_texte(I, cx, cy, r, t, p, s, c, bord, b, a0=-90, ec=1.0, bas=False):   # un mot en arche
    f = F(p, s); L = [f.getlength(q)*ec for q in t]; A = sum(L)/r; a = -A/2
    for q, l in zip(t, L):
        m = a+l/r/2; a += l/r; g = Image.new('RGBA', (s*3, s*3)); ImageDraw.Draw(g).text((s*1.5, s*1.5), q, font=f, fill=c, anchor='mm', stroke_width=b, stroke_fill=bord); th = m if not bas else -m; g = g.rotate(-math.degrees(th), resample=Image.BICUBIC); x = cx+r*math.sin(m); y = cy-r*math.cos(m) if not bas else cy+r*math.cos(m); pose(I, g, x, y)
P = {}
# ---- les six tableaux de la carte (prix de 1990, inventés)
def tableau(k, titre, L, imgs, sous=''):
    W, H = 680, 390; I = fond(W, H, *(('#0d4a34', '#0a3a2a'), ('#152a6a', '#101f52'))[k % 2]); d = ImageDraw.Draw(I); d.rectangle((5, 5, W-6, H-6), outline='#ffd23c', width=4); d.rectangle((0, 0, W-1, 62), fill='#ffd23c'); mot(I, W/2, 34, titre, LG, 44, '#c8202c', '#ffffff', 3, larg=W-40); n = len(L); y0 = 84; pas = min(33, (H-y0-14)/n); x1 = 470
    for i, (t, p) in enumerate(L): y = y0+pas*(i+.5)-4; mot(I, 20, y, t, SAN, 23, '#ffffff', anc='lm', larg=350); mot(I, x1, y, p, SAN, 24, '#ffe14a', anc='rm')
    h = (H-76)/len(imgs)
    for i, q in enumerate(imgs): pose(I, im(q, 186, h-10), 578, 70+h*(i+.5))
    P[f'c{k}'] = I
tableau(0, 'SANDWICHES & AMÉRICAINS', [('Merguez', '15,00'), ('Saucisse', '14,00'), ('Jambon beurre', '11,00'), ('Fricadelle', '14,00'), ('Pâté cornichons', '11,00'), ('Steak haché', '16,00'), ('Cervelas', '14,00'), ('Savoyard', '19,00'), ('AMÉRICAIN : avec les frites', '+ 5,00')], ['plat_americain', 'plat_merguez', 'plat_bagnat'])
tableau(1, 'NOS HAMBURGERS', [('Hamburger', '12,00'), ('Cheese burger', '14,00'), ('Royal burger', '19,00'), ('Poulet Mouchon', '20,00'), ('Hot dog', '12,00'), ('Hot dog fromage', '14,00'), ('Croque-monsieur', '14,00'), ('Croque-madame', '17,00')], ['plat_double', 'plat_hotdog'])
tableau(2, 'LES MENUS MOUCHON', [('Menu Burger', '32,00'), ('Menu Américain', '34,00'), ('Menu Poulet', '36,00'), ('Menu Fricadelle', '30,00'), ('Menu Croque', '30,00'), ('Menu Enfant', '25,00'), ('Avec une MONTAGNE de frites', ''), ('et une boisson, sur un plateau !', '')], ['plat_mont', 'plat_canette'])
tableau(3, 'PAINS PIZZAS & PANINIS', [('Pain pizza jambon', '17,00'), ('Pain pizza maroilles', '18,00'), ('Pain pizza chèvre', '18,00'), ('Pain pizza lardons', '18,00'), ('Panini jambon fromage', '16,00'), ('Panini maroilles', '17,00'), ('Panini steak cheddar', '19,00')], ['plat_painpizza', 'plat_croque'])
tableau(4, 'PAINS BAGNATS & ASSIETTES', [('Pain bagnat thon', '17,00'), ('Pain bagnat crabe', '17,00'), ('Printanier poulet', '16,00'), ('Carbonnade frites', '39,00'), ('Steak à cheval frites', '38,00'), ('Omelette aux lardons', '28,00'), ('Brochette de bœuf', '16,00')], ['plat_bagnat', 'plat_brochette', 'plat_oeuf'])
tableau(5, 'FRITES & BOISSONS', [('Petite frite', '6,00'), ('Moyenne frite', '8,00'), ('GRANDE frite', '11,00'), ('Fondue de maroilles', '5,00'), ('Sauce au choix', '2,00'), ('Cola, orangeade', '8,00'), ('Limonade, eau', '6,00'), ('Glace à l’italienne', '9,00')], ['plat_cornet', 'plat_orangeade'])
# ---- les petites cartes des bonshommes
for n, t, c in (('frites', 'FRITES', '#ffffff'), ('carbonnade', 'CARBONNADE', '#fff2c0'), ('sandwich', 'SANDWICH', '#ffffff'), ('brochette', 'BROCHETTE', '#ffe8d0'), ('croque', 'CROQUE-MONSIEUR', '#e2f2ff'), ('fricandelle', 'FRICADELLE', '#ffe0ec'), ('hamburger', 'HAMBURGER', '#fff6c8'), ('strasbourg', 'STRASBOURG', '#ffffff'), ('merguez', 'MERGUEZ', '#fff0d0'), ('hotdog', 'HOT DOG', '#e4ffe0')):
    I = fond(196, 236, c); d = ImageDraw.Draw(I); K = dict(frites='#d8202c', carbonnade='#1f8a4a', sandwich='#ff7a1c', brochette='#d8401c', croque='#1f7ac8', fricandelle='#d8207a', hamburger='#e0a000', strasbourg='#ff6a1c', merguez='#d88a00', hotdog='#2a9a3a')[n]; d.rectangle((4, 4, 191, 231), outline=K, width=6); pose(I, im('bon_'+n, 176, 178), 98, 98); mot(I, 98, 210, t, LG, 26, K, larg=172); P['b_'+n] = I
# ---- les enseignes de la salle
I = Image.new('RGBA', (420, 420)); d = ImageDraw.Draw(I); d.ellipse((2, 2, 417, 417), fill='#ffffff'); d.ellipse((14, 14, 405, 405), fill='#1c86d8'); d.ellipse((74, 74, 345, 345), fill='#fff3c4'); pose(I, im('bon_frites', 250, 262), 210, 212); arc_texte(I, 210, 210, 163, 'LA FRITE', LG, 58, '#ffe14a', '#0b3a78', 4); arc_texte(I, 210, 210, 163, "C'EST LA FÊTE !", LG, 44, '#ffffff', '#0b3a78', 4, bas=True); P['rond'] = I
I = fond(720, 190, '#ffffff'); d = ImageDraw.Draw(I); d.rectangle((0, 128, 720, 190), fill='#1c78c8'); mot(I, 360, 66, 'MAISON MOUCHON', LG, 92, '#ffd21c', '#15151a', 7, larg=640); mot(I, 360, 163, 'SNACK - FRITES', LG, 50, '#ffffff', '#0b3a78', 3); P['maison'] = I
I = fond(1240, 74, '#c8202c'); mot(I, 620, 39, 'VENTE À EMPORTER OU À CONSOMMER SUR PLACE', LG, 48, '#ffffff', '#7a0f18', 3, larg=1190); P['strip'] = I
# ---- les affiches (sans personne de réel)
I = fond(300, 420, '#1a1030', '#c83a1c'); d = ImageDraw.Draw(I); d.ellipse((60, 90, 240, 270), fill='#ffc62a'); [d.rectangle((60, 190+i*17, 240, 196+i*17), fill='#e0702a') for i in range(5)]; d.polygon([(0, 420), (300, 420), (176, 262), (124, 262)], fill='#26222e'); [d.polygon([(150-w, y), (150+w, y), (150+w*1.4, y+h), (150-w*1.4, y+h)], fill='#ffe9a0') for y, w, h in ((272, 2, 14), (300, 4, 24), (346, 6, 40), (404, 9, 16))]; [d.polygon([(x, 262), (x+18, 262), (x+14, 262-h), (x+6, 262-h)], fill='#3a1a2a') for x, h in ((20, 46), (44, 24), (236, 34), (262, 60))]; d.rectangle((10, 10, 289, 409), outline='#ffe9a0', width=3); mot(I, 150, 44, 'LA ROUTE', LG, 46, '#ffffff', '#1a1030', 4); mot(I, 150, 84, 'DE LA FRITE', LG, 32, '#ffd23c', '#1a1030', 4); P['a_route'] = I
def bonhomme(d, c, s, x, y, J):   # une silhouette articulée : la liste des membres (points) et leur épaisseur
    for w, pts in J:
        q = [(x+a*s, y+b*s) for a, b in pts]; d.line(q, fill=c, width=round(w*s), joint='curve'); [d.ellipse((a-w*s/2, b-w*s/2, a+w*s/2, b+w*s/2), fill=c) for a, b in q]
I = fond(300, 420, '#ff8a1c', '#c8201c'); d = ImageDraw.Draw(I); [d.polygon([(150, 210), (150+400*math.cos(a), 210+400*math.sin(a)), (150+400*math.cos(a+.12), 210+400*math.sin(a+.12))], fill='#ffa63a') for a in np.arange(0, 6.28, .26)]; bonhomme(d, '#1c1230', 1.0, 140, 230, [(40, [(0, -46), (6, 10)]), (24, [(4, 14), (46, 48), (22, 98)]), (24, [(-2, 14), (-34, 58), (-72, 86)]), (18, [(10, -56), (52, -96), (76, -140)]), (18, [(-10, -52), (-46, -30), (-40, 6)]), (36, [(8, -92), (9, -90)])]); d.ellipse((190, 40, 252, 102), fill='#ff7a1c', outline='#5a1c08', width=4); d.line((221, 40, 221, 102), fill='#5a1c08', width=3); d.line((190, 71, 252, 71), fill='#5a1c08', width=3); mot(I, 150, 368, 'BASKET', LG, 62, '#ffffff', '#1c1230', 5); mot(I, 150, 402, 'TOUT LE QUARTIER JOUE', SAN, 17, '#ffffff'); P['a_basket'] = I
I = fond(300, 420, '#12243a', '#0a6a8a'); d = ImageDraw.Draw(I); d.polygon([(150, -40), (0, 420), (300, 420)], fill='#1c5a7a'); d.polygon([(150, -40), (70, 420), (230, 420)], fill='#2a86a8'); bonhomme(d, '#0a0f1a', 1.0, 146, 236, [(42, [(0, -40), (0, 14)]), (24, [(-8, 18), (-34, 66), (-52, 120)]), (24, [(8, 18), (36, 60), (30, 120)]), (18, [(16, -50), (56, -84), (92, -120)]), (18, [(-14, -48), (-46, -20), (-10, -2)]), (36, [(-2, -86), (0, -84)])]); d.line((190, 356, 150, 150), fill='#c8d0d8', width=5); d.ellipse((139, 134, 159, 158), fill='#e8eef4'); mot(I, 150, 40, "SOIRÉE ROCK", LG, 42, '#ff5a9a', '#0a0f1a', 4); mot(I, 150, 390, 'SAMEDI, TOUTE LA NUIT', SAN, 18, '#ffffff'); P['a_rock'] = I
I = fond(300, 420, '#f8f0dc'); d = ImageDraw.Draw(I); d.rectangle((0, 0, 300, 96), fill='#1c78c8'); mot(I, 150, 48, 'BIEN FRAIS !', LG, 46, '#ffffff', '#0b3a78', 4); pose(I, im('plat_canette', 130, 230), 96, 250); pose(I, im('plat_orangeade', 130, 230), 206, 268); mot(I, 150, 396, 'COLA, ORANGEADE : 8 F', SAN, 20, '#c8202c'); d.rectangle((3, 3, 296, 416), outline='#c8202c', width=6); P['a_frais'] = I
I = Image.new('RGBA', (240, 240)); d = ImageDraw.Draw(I); d.ellipse((2, 2, 237, 237), fill='#f4f4f0'); d.ellipse((12, 12, 227, 227), fill='#d0141e'); mot(I, 120, 106, 'Cola', '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf', 92, '#ffffff'); mot(I, 120, 168, 'glacé', '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf', 40, '#ffffff'); P['cola'] = I
# ---- les autocollants des vitrines (à jour)
for n, t, bon, cote in (('v_g', 'FRITERIE', 'bon_frites', ('plat_hamburger', 'plat_canette')), ('v_d', 'BUVETTE', 'bon_hotdog', ('plat_americain', 'plat_cornet'))):
    I = Image.new('RGBA', (700, 480)); arc_texte(I, 350, 640, 545, t, LG, 118, '#ffc81c', '#b8201c', 7, ec=1.10); s = 1 if n == 'v_g' else -1; pose(I, im(bon, 270, 330), 350, 306); pose(I, im(cote[0], 210, 160), 350-s*232, 392); pose(I, im(cote[1], 150, 190), 350+s*232, 374); P[n] = I
# ---- la planche
W = 2048; x = y = hl = 2; C = {}; Q = []
for n, a in sorted(P.items(), key=lambda t: -t[1].height):
    if x+a.width+2 > W: x = 2; y += hl+4; hl = 0
    C[n] = [x, y, a.width, a.height]; Q.append((a, x, y)); x += a.width+4; hl = max(hl, a.height)
A = Image.new('RGBA', (W, y+hl+2))
for a, x, y in Q: A.paste(a, (x, y))
A.save(f'{R}/mouchon-cartes.webp', quality=86, method=6); json.dump(C, open(f'{D}/cartes.json', 'w')); print(A.size, os.path.getsize(f'{R}/mouchon-cartes.webp')//1024, 'Ko'); print(json.dumps([A.size, C], separators=(',', ':')))
if os.path.exists(f'{D}/fresque.png'):   # la fresque : les lettres du peintre sur la boîte et sur le socle, puis le même grain de mur
    I = Image.open(f'{D}/fresque.png').convert('RGBA'); g = Image.new('RGBA', I.size)
    a = Image.new('RGBA', (300, 170)); mot(a, 150, 85, 'Cola', '/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf', 128, '#fff6ea', '#7a0f14', 3); pose(g, a.rotate(3, resample=Image.BICUBIC), 455, 420)
    a = Image.new('RGBA', (1300, 240)); mot(a, 656, 130, 'CHEZ MOUCHON', LG, 176, '#0b3a78', '#0b3a78', 6, larg=1240); mot(a, 650, 122, 'CHEZ MOUCHON', LG, 176, '#ffe14a', '#c8202c', 6, larg=1240); pose(g, a.rotate(1.2, resample=Image.BICUBIC), 985, 690)
    n = np.asarray(Image.fromarray((np.random.default_rng(2).random((I.height//2, I.width//14))*255).astype(np.uint8)).resize(I.size, Image.BICUBIC), float)/255; k = np.asarray(g, float).copy(); k[..., :3] *= (.86+.26*n)[..., None]; k[..., 3] *= .93; I.alpha_composite(Image.fromarray(np.clip(k, 0, 255).astype(np.uint8))); I = I.convert('RGB').crop((8, 10, I.width-10, I.height-8)); I.resize((1800, 622), Image.LANCZOS).save(f'{R}/mouchon-fresque.webp', quality=86, method=6); print('fresque', os.path.getsize(f'{R}/mouchon-fresque.webp')//1024, 'Ko')

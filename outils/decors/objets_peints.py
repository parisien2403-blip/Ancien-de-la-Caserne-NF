# La planche peinte des objets de l'appartement : 3 paysages et 3 portraits à l'huile, le journal, les mots croisés, les cadrans, le Minitel, les étiquettes
#   python objets_peints.py <dossier des vues : p0-p2.jpg (objets_paysages.py), t1_0-t3_0.jpg (nos personnages sculptés)> <sortie.webp>     Planche 2048
import sys, os; sys.argv = [sys.argv[0], *sys.argv[1:3]]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from toiles import *; from PIL import ImageFont; import colorsys
F = '/usr/share/fonts/truetype/'; po = lambda n, t: ImageFont.truetype(F+dict(s='liberation/LiberationSerif-Bold.ttf', si='liberation/LiberationSerif-Italic.ttf', sr='liberation/LiberationSerif-Regular.ttf', a='liberation/LiberationSans-Bold.ttf', ar='liberation/LiberationSans-Regular.ttf', m='liberation/LiberationMono-Bold.ttf')[n], t)
P = Image.new('RGB', (2048, 2048), '#d8ccb0'); r = np.random.default_rng(9); bruit = lambda I, k: Image.fromarray(np.clip(np.asarray(I, float)+r.normal(0, k, (*I.size[::-1], 1)), 0, 255).astype('u1'))
def vernis(A, j=.13):   # le vernis jauni, les bords assombris, les fines craquelures
    A = A.astype(float); h, w = A.shape[:2]; y, x = np.mgrid[-1:1:h*1j, -1:1:w*1j]; v = np.clip(1.06-.30*(x*x+y*y)**1.3, .4, 1)[..., None]; A = (A*(1-j)+A*np.array([1.08, .92, .58])*j*1.05)*v; C = Image.new('L', (w, h), 0); d = ImageDraw.Draw(C)
    for _ in range(230):
        px, py, a = r.uniform(0, w), r.uniform(0, h), r.uniform(0, 6.3)
        for _ in range(r.integers(3, 9)): a += r.normal(0, .8); q = px+np.cos(a)*9, py+np.sin(a)*9; d.line((px, py, *q), fill=int(r.uniform(14, 44)), width=1); px, py = q
    return np.clip(A*(1-np.asarray(C, float)[..., None]/255), 0, 255).astype('u1')
def portrait(n, w, h, boite, robe=None, fond=((92, 74, 50), (24, 16, 11))):
    A = vue(n, *boite); B = np.asarray(Image.open(f'{SRC}/{n}.jpg').convert('RGB'), float)[3, 3]; I = Image.fromarray(A.astype('u1')).resize((w*2, h*2), Image.LANCZOS); A = np.asarray(I, float); m = np.clip((np.abs(A-B).max(2)-7)/9, 0, 1); m = np.asarray(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.MedianFilter(7)).filter(ImageFilter.GaussianBlur(1.6)), float)[..., None]/255
    y, x = np.mgrid[0:1:2j*h, 0:1:2j*w]; g = np.exp(-(((x-.34)/.42)**2+((y-.42)/.45)**2))[..., None]; Fd = np.array(fond[0])*g+np.array(fond[1])*(1-g); Fd = Fd+fl(r.normal(128, 60, (2*h, 2*w, 1)).repeat(3, 2), 14)-128
    if robe is not None: L = A.mean(2, keepdims=True); k = np.clip((A[..., :1]-A[..., 1:2]*1.7-8)/16, 0, 1)*np.clip((A[..., 2:3]-A[..., 1:2])/8, 0, 1)*(y > .40)[..., None]; A = A*(1-k)+np.array(robe)*(L/92)*k
    lum = np.clip(1.22-.75*np.clip(x-.30, 0, 1)-.42*np.clip(y-.55, 0, 1)*1.6, .3, 1.25)[..., None]; A = A*lum*np.array([1.05, .97, .84]); A = A*m+Fd*(1-m); O = peindre(A, w, h, 'doux', .55).astype(float); D = np.asarray(Image.fromarray(np.clip(A, 0, 255).astype('u1')).resize((w, h), Image.LANCZOS), float); return vernis(O*.62+D*.38, .20)
_t = teinte
def teinte(A, st):
    if st != 'doux': return _t(A, st)
    L = A.mean(2, keepdims=True); return np.clip((L+(A-L)*1.12-110)*1.06+112, 0, 255)
import toiles; toiles.teinte = teinte
def paysage(k, w, h, gain, tt): A = vue(f'p{k}'); L = A.mean(2, keepdims=True); A = np.clip(((L+(A-L)*1.15)-118)*gain+122, 0, 255)*np.array(tt); O = peindre(A, w, h, 'doux', .85).astype(float); D = np.asarray(Image.fromarray(np.clip(A, 0, 255).astype('u1')).resize((w, h), Image.LANCZOS), float); return vernis(O*.93+D*.07)
for k, (g, t) in enumerate(((1.3, (1.12, .98, .80)), (1.05, (1., .97, .86)), (1.12, (1.08, .98, .84)))): I = Image.fromarray(paysage(k, 680, 472, g, t)); ImageDraw.Draw(I).text((560, 436), ('E. Vauclin', 'L. Hamont', 'A. Drieu')[k], font=po('si', 17), fill=(44, 22, 10), stroke_width=0); P.paste(I, (k*683, 0))
for k, a in enumerate((('t1_0', 400, 528, (.08, .0, .92, 1), (44, 62, 122)), ('t2_0', 400, 528, (.06, .0, .90, 1)), ('t3_0', 400, 528, (.08, .0, .92, 1)))): P.paste(Image.fromarray(portrait(*a)), (k*403, 476))
def lignes(d, x0, y0, x1, y1, pas, c, ep=2):   # du texte fin : des mots, des alinéas
    y = y0
    while y < y1:
        x = x0+(8 if r.random() < .14 else 0); fin = x1 if r.random() > .14 else x0+(x1-x0)*r.uniform(.3, .8)
        while x < fin-4: l = min(r.uniform(4, 17), fin-x); d.line((x, y, x+l, y), fill=c, width=ep); x += l+3
        y += pas
# le journal plié en deux (840 × 620)
I = Image.new('RGB', (840, 620), '#e6dec8'); d = ImageDraw.Draw(I); d.text((420, 44), 'LE COURRIER DE PARIS', font=po('s', 66), fill='#1c1a19', anchor='mm'); d.rectangle((20, 84, 820, 87), fill='#1c1a19'); d.text((24, 92), 'Édition spéciale — avril 1986', font=po('sr', 17), fill='#2a2724'); d.text((816, 92), 'N° 14 382 — 4,50 F', font=po('sr', 17), fill='#2a2724', anchor='ra'); d.rectangle((20, 114, 820, 115), fill='#1c1a19')
d.text((24, 124), 'Le PSG champion !', font=po('s', 58), fill='#1c1a19'); d.text((24, 188), 'Paris fête son premier titre de champion de France', font=po('si', 25), fill='#2a2724'); A = Image.new('L', (784, 540), 60); q = ImageDraw.Draw(A); [q.ellipse((x-13, y-13, x+13, y+13), fill=int(r.uniform(90, 190))) for y in range(20, 330, 24) for x in range((y//24 % 2)*12, 784, 25)]; [q.polygon([(x, y), (x+110, y+26), (x+108, y+92), (x-2, y+66)], fill=235) for x, y in ((70, 70), (560, 120), (300, 20))]; q.rectangle((0, 350, 784, 540), fill=150); [q.polygon([(i*90, 350), (i*90+45, 350), (i*110-60, 540), (i*110-115, 540)], fill=176) for i in range(10)]
q.ellipse((300, 130, 484, 180), fill=252); q.polygon([(300, 155), (484, 155), (440, 330), (412, 372), (412, 420), (460, 448), (460, 480), (324, 480), (324, 448), (372, 420), (372, 372), (344, 330)], fill=236); q.polygon([(318, 170), (350, 170), (372, 320), (352, 318)], fill=255); q.polygon([(440, 170), (470, 170), (432, 330), (416, 330)], fill=120); [q.arc((x, 160, x+90, 290), a0, a1, fill=225, width=15) for x, a0, a1 in ((246, 60, 300), (448, 240, 120))]; q.rectangle((310, 480, 474, 520), fill=40); A = A.filter(ImageFilter.GaussianBlur(1.5)).resize((392, 270), Image.LANCZOS); A = np.asarray(A, float); y, x = np.mgrid[0:270, 0:392]; tr = 128+118*np.sin((x+y)*1.05)*np.sin((x-y)*1.05); A = np.where(A*1.15 > tr, 214, 52).astype('u1'); I.paste(Image.merge('RGB', [Image.fromarray(A)]*3).filter(ImageFilter.GaussianBlur(.6)), (24, 226)); d.text((24, 500), 'La coupe, hier soir au Parc des Princes.', font=po('si', 16), fill='#2a2724')
for x in (432, 628): lignes(d, x, 236, x+180, 390, 8, '#5b554c')
d.text((432, 404), 'Météo : gris et frais', font=po('s', 32), fill='#1c1a19'); [lignes(d, x, 450, x+180, 606, 8, '#5b554c') for x in (432, 628)]; [lignes(d, x, 528, x+184, 606, 8, '#5b554c') for x in (24, 232)]; P.paste(bruit(I, 5), (1208, 476))
# les mots croisés (300 × 400) : une vraie grille
I = Image.new('RGB', (300, 400), '#f1e9d3'); d = ImageDraw.Draw(I); d.rectangle((0, 0, 300, 44), fill='#b8302a'); d.text((150, 23), 'MOTS CROISÉS', font=po('a', 27), fill='#fff6e4', anchor='mm'); G_ = ['CASERNE#', 'ANE#OURS', 'LUTECE#E', 'E#OPERA#', 'PARIS#LA', 'I#I#SOIR', 'NOEL#RUE', '#RUE#SEL']
for j, l in enumerate(G_):
    for i, c in enumerate(l):
        x, y = 30+i*30, 58+j*30; d.rectangle((x, y, x+30, y+30), fill='#1d1b1a' if c == '#' else '#fffdf5', outline='#1d1b1a')
        if c != '#' and (j < 5 or (i+j) % 3 == 0): d.text((x+15+r.normal(0, 1.3), y+16+r.normal(0, 1.3)), c, font=po('si', 24), fill='#2c3f9a', anchor='mm')
d.text((24, 306), 'HORIZONTALEMENT', font=po('a', 11), fill='#1d1b1a'); d.text((156, 306), 'VERTICALEMENT', font=po('a', 11), fill='#1d1b1a'); [lignes(d, x, 324, x+120, 392, 7, '#6b655a') for x in (24, 156)]; P.paste(bruit(I, 4), (0, 1008))
# les cadrans (256) : la cuisine, l'émail à cartouches, le laiton gravé, l'émail à fleurs
def cad(i, fond, f): I = Image.new('RGB', (768, 768), fond); d = ImageDraw.Draw(I); f(d, I); P.paste(I.resize((256, 256), Image.LANCZOS), (304+i*258, 1100))
def tour(d, n, f):
    for i in range(n): a = i/n*2*np.pi-np.pi/2; f(i, 384+np.cos(a)*1j*0+np.cos(a), 0, a)
def trait(d, a, r0, r1, e, c='#161616'): d.line((384+r0*np.cos(a), 384+r0*np.sin(a), 384+r1*np.cos(a), 384+r1*np.sin(a)), fill=c, width=e)
def heures(d, R_, L_, f, c, tourne=0):
    for i, t in enumerate(L_):
        a = (i+1)/12*2*np.pi-np.pi/2; J = Image.new('L', (150, 150), 0); ImageDraw.Draw(J).text((75, 75), t, font=f, fill=255, anchor='mm'); J = J.rotate(-(i+1)*30 if tourne else 0, Image.BICUBIC); yield J, (int(384+R_*np.cos(a)-75), int(384+R_*np.sin(a)-75)), c
ROM = 'I II III IIII V VI VII VIII IX X XI XII'.split(); ARA = [str(i) for i in range(1, 13)]
def aig(d, h, m, c='#141a2c', L=(150, 236)):   # les aiguilles « à pomme »
    for a, l, e in (((h+m/60)/12, L[0], 11), (m/60, L[1], 8)): a = a*2*np.pi-np.pi/2; trait(d, a, -36, l, e, c); x, y = 384+l*.68*np.cos(a), 384+l*.68*np.sin(a); d.ellipse((x-19, y-19, x+19, y+19), outline=c, width=8)
    d.ellipse((366, 366, 402, 402), fill=c)
def c0(d, I):
    for i in range(60): trait(d, i/60*2*np.pi, 344 if i % 5 else 322, 362, 5 if i % 5 else 13)
    [I.paste(c, p, J) for J, p, c in heures(d, 268, ARA, po('a', 76), '#161616')]; d.text((384, 250), 'QUARTZ', font=po('ar', 26), fill='#444', anchor='mm')
def c1(d, I):
    d.ellipse((6, 6, 762, 762), fill='#f6f1e2'); [d.ellipse((384-q, 384-q, 384+q, 384+q), outline='#b88a34', width=5) for q in (366, 218)]
    for i in range(12): a = i/12*2*np.pi; x, y = 384+292*np.cos(a), 384+292*np.sin(a); d.ellipse((x-62, y-62, x+62, y+62), fill='#fffdf4', outline='#b88a34', width=5)
    [I.paste(c, p, J) for J, p, c in heures(d, 292, ROM, po('s', 58), '#1f3478', 1)]
    for i in range(16): a = i/16*2*np.pi; x, y = 384+118*np.cos(a), 384+118*np.sin(a); d.ellipse((x-22, y-22, x+22, y+22), outline='#c9a24a', width=5); trait(d, a, 60, 180, 3, '#d8bc78')
    aig(d, 10, 9)
def c2(d, I):
    for q in range(384, 0, -4): k = .5+.5*np.sin(q*.5); d.ellipse((384-q, 384-q, 384+q, 384+q), fill=(int(196+20*k), int(152+18*k), int(72+14*k)))
    d.ellipse((24, 24, 744, 744), outline='#6d4a16', width=6); d.ellipse((190, 190, 578, 578), outline='#6d4a16', width=5); [trait(d, i/60*2*np.pi, 340, 358, 4, '#3c2608') for i in range(60)]; [I.paste(c, p, J) for J, p, c in heures(d, 270, ROM, po('s', 80), '#2c1a06', 1)]
    for i in range(24): a = i/24*2*np.pi; trait(d, a, 40, 182, 3, '#8c6222')
    aig(d, 3, 42, '#17120c')
def c3(d, I):
    d.ellipse((6, 6, 762, 762), fill='#fbf8ee'); [trait(d, i/60*2*np.pi, 338, 354, 4 if i % 5 else 9) for i in range(60)]; [I.paste(c, p, J) for J, p, c in heures(d, 274, ROM, po('s', 84), '#1a1a1a', 1)]
    for i in range(10):
        a = i/10*2*np.pi; x, y = 384+150*np.cos(a), 384+150*np.sin(a); [d.ellipse((x+15*np.cos(q)-12, y+15*np.sin(q)-12, x+15*np.cos(q)+12, y+15*np.sin(q)+12), fill=('#c8405a', '#3c62b0')[i % 2]) for q in np.arange(5)*1.2566]; d.ellipse((x-8, y-8, x+8, y+8), fill='#f0c840'); a += .31; x, y = 384+150*np.cos(a), 384+150*np.sin(a); d.ellipse((x-15, y-8, x+15, y+8), fill='#4c8a48')
    aig(d, 8, 20)
[cad(i, f, g) for i, (f, g) in enumerate((('#faf8f1', c0), ('#b88a34', c1), ('#c89a4a', c2), ('#c89a4a', c3)))]
# l'écran du Minitel (512 × 384) : la page d'accueil en mosaïque
I = Image.new('RGB', (512, 384), '#0b0d0c'); d = ImageDraw.Draw(I); g = ['#%02x%02x%02x' % (v, v, v) for v in (70, 110, 150, 190, 225)]
[d.rectangle((i*32, 22, i*32+31, 52), fill=g[(i*3) % 5]) for i in range(16)]; d.text((256, 96), '3615', font=po('m', 78), fill='#f0f0ea', anchor='mm'); d.text((256, 160), 'COMPOSEZ LE CODE DU SERVICE', font=po('m', 25), fill='#cfcfc8', anchor='mm'); [d.text((60, 206+i*32), t, font=po('m', 24), fill='#e6e6de') for i, t in enumerate(('1  ANNUAIRE        ENVOI', '2  MÉTÉO           SUITE', '3  TRAINS         RETOUR', '4  CINÉMAS         GUIDE'))]; d.rectangle((0, 346, 512, 372), fill='#bdbdb6'); d.text((256, 359), 'CONNEXION / FIN', font=po('m', 21), fill='#111', anchor='mm')
A = np.asarray(I, float); A[::3] *= .72; P.paste(Image.fromarray(np.clip(np.asarray(Image.fromarray(A.astype('u1')).filter(ImageFilter.GaussianBlur(.7)), float)*1.1+6, 0, 255).astype('u1')), (0, 1412))
# les touches du Minitel : 60 cases de 32 ; puis les touches de fonction (96 × 32)
d = ImageDraw.Draw(P); T = list('1234567890')+list('AZERTYUIOP')+list('QSDFGHJKLM')+['⇧']+list("WXCVBN,.'")+list('*#;:-?←→↑↓'); [(d.rectangle((516+(i % 20)*32, 1412+(i//20)*32, 547+(i % 20)*32, 1443+(i//20)*32), fill='#d9cfb8'), d.text((532+(i % 20)*32, 1428+(i//20)*32), t if t != '⇧' else '^', font=po('a', 19), fill='#3c3226', anchor='mm')) for i, t in enumerate(T)]; [(d.rectangle((516+i*96, 1512, 611+i*96, 1543), fill='#8c7a5e' if i < 6 else '#4c7a58'), d.text((564+i*96, 1528), t, font=po('a', 14), fill='#fbf4e2', anchor='mm')) for i, t in enumerate(('Sommaire', 'Guide', 'Annul.', 'Corr.', 'Retour', 'Suite', 'Envoi', 'Cx / Fin'))]
# les étiquettes des épices (128 × 96), l'INRI, le paquet de papier, la boîte aux allumettes
for i, t in enumerate('SEL POIVRE THYM LAURIER PAPRIKA CUMIN ORIGAN CANNELLE MUSCADE CURRY'.split()): x, y = 516+(i % 10)*130, 1552; d.rectangle((x, y, x+127, y+95), fill='#f3e8cb'); d.rectangle((x+4, y+4, x+123, y+91), outline='#8a5f2c', width=3); d.rectangle((x+10, y+10, x+117, y+85), outline='#8a5f2c', width=1); d.text((x+64, y+44), t.capitalize(), font=po('s', 27 if len(t) < 7 else 22), fill='#3a1f0e', anchor='mm'); d.line((x+38, y+66, x+90, y+66), fill='#8a5f2c', width=2); d.ellipse((x+59, y+61, x+69, y+71), fill='#b03a26')
d.rectangle((516, 1652, 643, 1703), fill='#efe3c6'); d.text((580, 1678), 'INRI', font=po('s', 44), fill='#2c1c10', anchor='mm')
I = Image.new('RGB', (512, 300), '#e9f1fa'); q = ImageDraw.Draw(I); q.rectangle((0, 0, 512, 120), fill='#2c62ae'); [q.ellipse((x-34, 92+8*(i % 2), x+34, 156+8*(i % 2)), fill='#e9f1fa') for i, x in enumerate(range(0, 540, 52))]; q.text((256, 58), 'Doux Coton', font=po('si', 72), fill='#ffffff', anchor='mm'); q.text((256, 205), '12 ROULEAUX', font=po('a', 44), fill='#2c62ae', anchor='mm'); q.text((256, 256), 'double épaisseur — 18 F 50', font=po('ar', 26), fill='#5b7fae', anchor='mm'); P.paste(I, (660, 1690))
P.save(OUT, quality=80, method=6); print(os.path.getsize(OUT)//1024, 'Ko')

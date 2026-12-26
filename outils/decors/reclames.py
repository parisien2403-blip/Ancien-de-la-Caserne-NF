# Les vieilles réclames peintes sur les pignons de Montmartre (marques inventées) : six murs peints, passés par la pluie et le soleil
#   python reclames.py sortie.webp      planche 3 × 2, chaque mur 682 × 852 ; la transparence laisse voir l'enduit
import sys, math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
K = 2; W, H = 682*K, 852*K; F = '/usr/share/fonts/'; POL = dict(gras=F+'opentype/inter/InterDisplay-Bold.otf', noir=F+'opentype/inter/Inter-ExtraBold.otf', serif=F+'truetype/liberation/LiberationSerif-Bold.ttf', itas=F+'truetype/liberation/LiberationSerif-BoldItalic.ttf')
def texte(im, t, x, y, larg, haut, coul, pol='noir', ombre=None, ang=0, arc=0):   # le mot, étiré à la largeur et à la hauteur voulues, comme au pochoir
    f = ImageFont.truetype(POL[pol], 260); b = f.getbbox(t); m = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8), 0); ImageDraw.Draw(m).text((4-b[0], 4-b[1]), t, font=f, fill=255); m = m.resize((int(larg*K), int(haut*K)), Image.LANCZOS)
    if arc: a = np.asarray(m); h, w = a.shape; o = np.zeros((h+int(abs(arc)*K), w), np.uint8); s = lambda i: int(arc*K*(1-(2*i/w-1)**2)) if arc > 0 else int(-arc*K*(2*i/w-1)**2); [o.__setitem__((slice(h+int(abs(arc)*K)-h-s(i) if arc > 0 else s(i), (h+int(abs(arc)*K)-h-s(i) if arc > 0 else s(i))+h), i), a[:, i]) for i in range(w)]; m = Image.fromarray(o)
    if ang: m = m.rotate(ang, Image.BICUBIC, True)
    px, py = int(x*K-m.width/2), int(y*K-m.height/2)
    if ombre: im.paste(Image.new('RGB', m.size, ombre), (px+5*K, py+5*K), m)
    im.paste(Image.new('RGB', m.size, coul), (px, py), m)
P_ = lambda d, pts, c: d.polygon([(x*K, y*K) for x, y in pts], fill=c); E_ = lambda d, x, y, a, b, c: d.ellipse([(x-a)*K, (y-b)*K, (x+a)*K, (y+b)*K], fill=c); R_ = lambda d, x0, y0, x1, y1, c, r=0: d.rounded_rectangle([x0*K, y0*K, x1*K, y1*K], r*K, fill=c)
def tour(prof, cx, y0): return [(cx-r, y0+y) for r, y in prof]+[(cx+r, y0+y) for r, y in prof[::-1]]   # une silhouette tournée
def cadre(d, c, e=9, m=16): d.rectangle([m*K, m*K, W-m*K, H-m*K], outline=c, width=e*K)
def quinquina(im, d):
    d.rectangle([0, 0, W, H], fill='#1f3f63'); E_(d, 341, 400, 285, 285, '#e8a02c'); E_(d, 341, 400, 236, 236, '#f0c25a')
    for i in range(24): a = i*math.pi/12; P_(d, [(341+math.cos(a+s)*r, 400+math.sin(a+s)*r) for s, r in ((-.05, 236), (.05, 236), (0, 285))], '#1f3f63')
    B = [(24, 0), (24, 26), (20, 30), (20, 120), (30, 150), (66, 196), (72, 230), (72, 520), (64, 532)]; P_(d, tour(B, 270, 120), '#3a1712'); P_(d, [(270+20, 150), (270+20, 240), (270+66, 316), (270+72, 350), (270+72, 640), (270+44, 640), (270+44, 356), (270+36, 320), (270+6, 270), (270+6, 150)], '#6a2a1a'); R_(d, 246, 112, 294, 150, '#a8241c', 4); P_(d, [(198, 400), (342, 400), (342, 556), (198, 556)], '#f3e6c4'); d.rectangle([206*K, 408*K, 334*K, 548*K], outline='#a8241c', width=4*K); texte(im, 'DORVAL', 270, 452, 108, 34, '#a8241c', 'serif'); E_(d, 270, 510, 22, 22, '#e8a02c'); P_(d, [(270, 490), (276, 504), (290, 510), (276, 516), (270, 530), (264, 516), (250, 510), (264, 504)], '#1f3f63')
    P_(d, [(388, 420), (548, 420), (520, 560), (416, 560)], '#cfe0e6'); P_(d, [(397, 462), (539, 462), (518, 552), (418, 552)], '#b3301e'); P_(d, [(397, 462), (430, 462), (442, 552), (418, 552)], '#d8573c'); R_(d, 460, 560, 476, 634, '#cfe0e6'); E_(d, 468, 640, 62, 12, '#cfe0e6')
    texte(im, 'QUINQUINA', 341, 62, 590, 74, '#f6ecd2', 'noir', '#0f2238'); texte(im, 'DORVAL', 341, 726, 570, 120, '#f6ecd2', 'noir', '#a8241c'); texte(im, 'l’ami de l’appétit', 341, 812, 380, 42, '#f0c25a', 'itas'); cadre(d, '#f0c25a', 6, 12)
def chocolat(im, d):
    d.rectangle([0, 0, W, H], fill='#e7c26a'); P_(d, [(0, 852), (0, 560), (682, 380), (682, 852)], '#7a2618')
    for i in range(3): x = 250+i*82; pts = [(x+math.sin(t*5+i)*20*(1-t*.3)+s*(10*(1-t)+1), 330-t*150) for s in (-1, 1) for t in (np.linspace(0, 1, 30) if s < 0 else np.linspace(1, 0, 30))]; P_(d, pts, '#fbf0d4')
    P_(d, tour([(150, 0), (146, 60), (120, 120), (76, 160), (60, 172)], 332, 350), '#f8f0de'); E_(d, 332, 350, 150, 28, '#e6d6b8'); E_(d, 332, 352, 136, 22, '#4a1f12'); d.arc([460*K, 366*K, 548*K, 458*K], -95, 130, fill='#f8f0de', width=20*K); E_(d, 332, 536, 206, 26, '#f8f0de'); E_(d, 332, 530, 150, 14, '#d8c6a4'); d.arc([186*K, 330*K, 478*K, 500*K], 30, 150, fill='#a8322a', width=7*K)
    for i in range(3):
        for j in range(2): x, y = 470+i*52-j*14, 566+j*48; P_(d, [(x, y), (x+46, y-8), (x+40, y+36), (x-6, y+44)], '#3a170e'); P_(d, [(x+7, y+5), (x+38, y), (x+34, y+29), (x+3, y+36)], '#5a2817')
    texte(im, 'CHOCOLAT', 341, 82, 600, 96, '#7a2618', 'noir', '#fbf0d4'); texte(im, 'VALMORIN', 341, 706, 610, 104, '#f6dfa0', 'noir', '#3a100a'); texte(im, 'se croque, se boit, se partage', 341, 806, 540, 40, '#fbf0d4', 'itas'); cadre(d, '#7a2618', 7, 11)
def savon(im, d):
    d.rectangle([0, 0, W, H], fill='#9cc4d2'); P_(d, [(0, 560)]+[(x, 560-190*math.exp(-((x-360)/190)**2)) for x in range(0, 683, 8)]+[(682, 560)], '#3f7a86'); R_(d, 0, 556, 682, 852, '#f4ecd6')
    P_(d, [(326, 380), (394, 380), (384, 268), (336, 268)], '#f4ecd6'); P_(d, [(330, 268), (390, 268), (360, 226)], '#b03a2c')
    for i in range(4): a = i*math.pi/2+.5; u, v = math.cos(a), math.sin(a); P_(d, [(360+u*14-v*3, 268+v*14+u*3), (360+u*132-v*3, 268+v*132+u*3), (360+u*132+v*26, 268+v*132-u*26), (360+u*30+v*22, 268+v*30-u*22)], '#f4ecd6'); [d.line([((360+u*t)*K, (268+v*t)*K), ((360+u*t+v*24)*K, (268+v*t-u*24)*K)], fill='#3f7a86', width=3*K) for t in range(40, 132, 15)]
    r = np.random.default_rng(3)
    for i in range(26): x, y, q = r.uniform(30, 650), r.uniform(150, 520), r.uniform(7, 26); d.ellipse([(x-q)*K, (y-q)*K, (x+q)*K, (y+q)*K], outline='#eaf6f8', width=3*K); d.arc([(x-q*.6)*K, (y-q*.6)*K, (x+q*.6)*K, (y+q*.6)*K], 190, 260, fill='#ffffff', width=4*K)
    P_(d, [(176, 510), (470, 510), (520, 474), (226, 474)], '#f0d68a'); P_(d, [(176, 510), (470, 510), (470, 610), (176, 610)], '#dcb654'); P_(d, [(470, 510), (520, 474), (520, 574), (470, 610)], '#b88e36'); texte(im, 'EXTRA PUR', 323, 562, 220, 44, '#8a6620', 'noir')
    texte(im, 'SAVON', 341, 80, 560, 96, '#a8342a', 'noir', '#f4ecd6'); texte(im, 'LA BUTTE', 341, 696, 580, 100, '#1f5662', 'noir', '#c4dce0'); texte(im, 'blanchit sans frotter', 341, 798, 430, 44, '#a8342a', 'itas'); cadre(d, '#1f5662', 6, 12)
def charbons(im, d):
    d.rectangle([0, 0, W, H], fill='#d9b77a'); R_(d, 0, 0, 682, 176, '#2c4a38'); R_(d, 0, 676, 682, 852, '#2c4a38'); texte(im, 'A. BOURDAIN', 341, 92, 580, 88, '#f2dfae', 'serif', '#13261b')
    texte(im, 'BOIS', 200, 266, 280, 104, '#2a1c14', 'noir', '#b08a4c'); texte(im, '&', 398, 268, 72, 92, '#a83222', 'serif'); d.line([460*K, 268*K, 640*K, 268*K], fill='#a83222', width=5*K); [E_(d, 480+i*36, 268, 8, 8, '#a83222') for i in range(5)]
    texte(im, 'CHARBONS', 341, 404, 610, 118, '#2a1c14', 'noir', '#b08a4c'); texte(im, 'VINS EN FÛTS', 341, 530, 520, 74, '#a83222', 'noir'); texte(im, 'Livraison à domicile', 341, 622, 500, 52, '#2a1c14', 'itas'); texte(im, 'au fond de la cour', 341, 734, 430, 48, '#f2dfae', 'itas'); P_(d, [(120, 806), (500, 806), (500, 794), (562, 812), (500, 830), (500, 818), (120, 818)], '#f2dfae')
def cirage(im, d):
    d.rectangle([0, 0, W, H], fill='#e2b52e'); E_(d, 341, 430, 260, 260, '#b5321f'); E_(d, 341, 430, 246, 246, '#e2b52e'); E_(d, 341, 430, 232, 232, '#b5321f')
    P_(d, [(190, 610), (170, 560), (236, 500), (262, 430), (300, 372), (356, 340), (398, 306), (446, 300), (478, 326), (486, 352), (470, 384), (474, 440), (452, 510), (404, 560), (350, 578), (280, 584)], '#15151a'); P_(d, [(478, 322), (560, 344), (484, 358)], '#f0a020'); E_(d, 448, 330, 10, 10, '#f0c040'); E_(d, 450, 330, 5, 5, '#15151a'); P_(d, [(286, 424), (396, 400), (410, 460), (350, 530), (238, 566)], '#34343e'); [d.line([((290+i*20)*K, (446+i*4)*K), ((262+i*26)*K, (548-i*8)*K)], fill='#15151a', width=4*K) for i in range(5)]; [d.line([(x*K, 572*K), ((x+8)*K, 640*K)], fill='#f0a020', width=8*K) for x in (344, 384)]; R_(d, 238, 636, 520, 690, '#15151a', 10); R_(d, 228, 624, 530, 648, '#3a3a44', 8)
    texte(im, 'CIRAGE', 341, 84, 540, 104, '#15151a', 'noir', '#f6dd80'); texte(im, 'LE MERLE', 341, 738, 590, 84, '#15151a', 'noir', '#f6dd80'); texte(im, 'brille même sous la pluie', 341, 812, 430, 36, '#8a2414', 'itas'); cadre(d, '#15151a', 6, 8)
def galeries(im, d):
    d.rectangle([0, 0, W, H], fill='#efe3c8'); texte(im, 'AUX GALERIES', 341, 90, 580, 80, '#23315a', 'serif', '#c8b890'); texte(im, 'DE LA BUTTE', 341, 188, 520, 74, '#23315a', 'serif', '#c8b890')
    n = 8; bx = [341-250*math.cos(math.pi*i/n) for i in range(n+1)]; cote = lambda i: [(341+(bx[i]-341)*math.sin(t), 456-196*math.cos(t)) for t in np.linspace(0, math.pi/2, 16)]
    for i in range(n): P_(d, cote(i)+[(bx[i]+(bx[i+1]-bx[i])*t, 456-22*math.sin(math.pi*t)) for t in np.linspace(0, 1, 10)]+cote(i+1)[::-1], '#b8261e' if i % 2 else '#d8443a')
    d.line([341*K, 244*K, 341*K, 640*K], fill='#23315a', width=9*K); d.arc([341*K-9*K//2, 606*K, 401*K, 676*K], 0, 180, fill='#23315a', width=9*K); r = np.random.default_rng(5)
    for i in range(70): x, y = r.uniform(30, 650), r.uniform(240, 640); (abs(x-341) > 250 or y < 456-196*math.sqrt(max(0, 1-((x-341)/250)**2))) and d.line([x*K, y*K, (x-7)*K, (y+24)*K], fill='#7f9cb4', width=3*K)
    texte(im, 'PARAPLUIES · GANTS', 341, 714, 560, 46, '#b8261e', 'noir'); texte(im, 'Nouveautés de la saison', 341, 788, 520, 50, '#23315a', 'itas'); cadre(d, '#23315a', 6, 12)
def bruit(n, h, w, r): return np.asarray(Image.fromarray((r.random((max(2, h//n), max(2, w//n)))*255).astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float)/255
def patine(im, k):   # les couleurs fanées, l'enduit qui revient, les coulures, les fissures
    im = im.resize((682, 852), Image.LANCZOS); a = np.asarray(im).astype(float)/255; h, w, _ = a.shape; r = np.random.default_rng(70+k); g = a.mean(2, keepdims=True); a = g+(a-g)*.80; a = a*.86+.09; n = sum(bruit(s, h, w, r)*p for s, p in ((90, .4), (34, .25), (12, .2), (4, .15))); c = np.asarray(Image.fromarray((r.random((3, w//3))*255).astype('uint8')).resize((w, h), Image.BICUBIC)).astype(float)/255; y = np.linspace(0, 1, h)[:, None]
    a *= (1-.14*(n[..., None]-.5)*2); a *= (1-.16*np.clip(c-.62, 0, 1)*3*(1-y*.5))[..., None]; al = np.ones((h, w))*.93; al -= np.clip((n-.60)/.12, 0, 1)*.62; al -= np.clip((bruit(3, h, w, r)-.86)/.1, 0, 1)*.35; al -= np.clip((y-.86)/.14, 0, 1)*np.clip(n*1.8-.3, 0, 1)*.6
    m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    for i in range(5):
        x, q = r.uniform(0, w), r.uniform(0, h*.6); P = [(x, q)]
        for j in range(26): x += r.normal(0, 7); q += r.uniform(6, 18); P.append((x, q))
        d.line(P, fill=230, width=2)
    al -= np.asarray(m)/255*.7; [a.__setitem__((slice(q, q+2), slice(None)), a[q:q+2]*.93) for q in range(142, h, 142)]; e = np.minimum(np.minimum(np.arange(w)[None], np.arange(w)[None, ::-1]), np.minimum(np.arange(h)[:, None], np.arange(h)[::-1, None])); al *= np.clip((e-n*9)/5, 0, 1)
    return Image.fromarray((np.dstack([a, np.clip(al, 0, 1)]).clip(0, 1)*255).astype('uint8'), 'RGBA')
out = Image.new('RGBA', (2046, 1704))
for k, f in enumerate((quinquina, chocolat, savon, charbons, cirage, galeries)): im = Image.new('RGB', (W, H)); f(im, ImageDraw.Draw(im)); out.paste(patine(im, k), (k % 3*682, k//3*852))
out.save(sys.argv[1], quality=76, alpha_quality=60, method=6); fond = Image.new('RGBA', out.size, '#e6dfd0'); fond.alpha_composite(out); fond.convert('RGB').resize((1023, 852)).save(sys.argv[1]+'.jpg')

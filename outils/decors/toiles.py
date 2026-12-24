# Les toiles des peintres du Tertre : 24 tableaux peints au coup de pinceau, d'après des vues de nos propres décors sculptés (aucune photo)
#   python toiles.py <dossier des vues> <sortie.webp>     Planche 2048 : 3 rangs de 4 paysages (512×384), puis 2 rangs de 6 portraits (341×448)
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = sys.argv[1:3]; R = np.random.default_rng(5)
def fl(A, r): return np.asarray(Image.fromarray(np.clip(A, 0, 255).astype('u1')).filter(ImageFilter.GaussianBlur(r)), float)
def teinte(A, st):   # la manière : le midi, la neige, l'automne, le fauve, la nuit bleue, le gris d'Utrillo
    L = A.mean(2, keepdims=True)
    if st == 'neige': k = np.clip((A[..., 1:2]-A[..., 2:3]+20)/60, 0, 1)*np.clip(L/90, 0, 1); A = A*(1-k)+np.array([236, 238, 246])*k*(.75+.25*L/255); A = A*.86+np.array([150, 165, 190])*.14
    elif st == 'automne': g = np.clip((A[..., 1:2]-np.maximum(A[..., 0:1], A[..., 2:3]))/40+.2, 0, 1); A = A*(1-g)+(L*np.array([1.75, 1.02, .38])+12)*g
    elif st == 'fauve': A = L+(A-L)*2.5; A = A*np.array([1.06, 1., 1.08])+8
    elif st == 'gris': A = L+(A-L)*.62; A = (A-128)*.92+150
    elif st == 'bleu': A = L+(A-L)*1.7; A = A*np.array([.92, 1., 1.25])+14
    else: A = L+(A-L)*1.55; A = (A-118)*1.08+128
    return np.clip(A, 0, 255)
def peindre(A, w, h, st, fin=1.):
    S = 2; W, H = w*S, h*S; A = teinte(np.asarray(Image.fromarray(np.clip(A, 0, 255).astype('u1')).resize((W, H), Image.LANCZOS), float), st); im = Image.new('RGB', (W, H), tuple(int(v) for v in A.mean((0, 1))*.55+70)); d = ImageDraw.Draw(im)
    for r in (22*fin, 11*fin, 5.5*fin, 3.2*fin):
        B = fl(A, r*.55); L = fl(np.repeat(A.mean(2)[..., None], 3, 2), r*.8)[..., 0]; gy, gx = np.gradient(L); C = np.asarray(im, float); er = np.abs(C-B).sum(2); p = r*.85; ys, xs = np.mgrid[p/2:H:p, p/2:W:p]; pts = np.stack([xs.ravel(), ys.ravel()], 1); pts += R.normal(0, p*.35, pts.shape); R.shuffle(pts)
        for x, y in pts:
            i, j = int(np.clip(y, 0, H-1)), int(np.clip(x, 0, W-1))
            if r < 20*fin and er[i, j] < (34 if r > 8 else 46 if r > 4 else 62): continue
            g = np.hypot(gx[i, j], gy[i, j]); a = np.arctan2(gx[i, j], -gy[i, j]) if g > .25 else .5+.7*np.sin(x*.006+y*.004); a += R.normal(0, .14); l = r*R.uniform(1.6, 3.4); c = B[i, j]*R.uniform(.93, 1.08)+R.normal(0, 6, 3); P = [(x-l*np.cos(a), y-l*np.sin(a)), (x+R.normal(0, r*.25), y+R.normal(0, r*.25)), (x+l*np.cos(a), y+l*np.sin(a))]; e = max(2, int(r*R.uniform(.7, 1.15)))
            c1 = tuple(int(v) for v in np.clip(c, 0, 255)); d.line(P, fill=c1, width=e, joint='curve'); [d.ellipse((q[0]-e/2, q[1]-e/2, q[0]+e/2, q[1]+e/2), fill=c1) for q in (P[0], P[2])]
            if r > 5: n = np.array([-np.sin(a), np.cos(a)])*e*.28; d.line([(q[0]-n[0], q[1]-n[1]) for q in P], fill=tuple(int(v) for v in np.clip(c*1.07+7, 0, 255)), width=max(1, e//5))   # le poil du pinceau
    O = np.asarray(im.resize((w, h), Image.LANCZOS), float); t = np.add.outer(np.arange(h), np.arange(w)*0); O += ((np.arange(h)[:, None]+np.arange(w)[None]) % 2 == 0)[..., None]*2.2; return np.clip(O, 0, 255).astype('u1')
def vue(n, x0=0, y0=0, x1=1, y1=1): I = Image.open(f'{SRC}/{n}.jpg').convert('RGB'); W, H = I.size; return np.asarray(I.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H))), float)
def bouquet(k):   # une nature morte : le vase, les fleurs, la table
    I = Image.new('RGB', (341*2, 448*2), ('#8f9f8a', '#b59a6a', '#6f86a0')[k]); d = ImageDraw.Draw(I); r = np.random.default_rng(k+3)
    for _ in range(260): x, y = r.uniform(0, 682), r.uniform(0, 640); b = np.array(I.getpixel((int(x), int(y))))+r.normal(0, 12, 3); d.ellipse((x-60, y-40, x+60, y+40), fill=tuple(int(v) for v in np.clip(b, 0, 255)))
    d.rectangle((0, 650, 682, 896), fill=('#7a4a2c', '#ece2cc', '#5a3a48')[k]); d.ellipse((190, 760, 520, 830), fill=('#5a3420', '#c4b698', '#3c2634')[k]); d.polygon([(270, 560), (420, 560), (450, 700), (410, 800), (280, 800), (240, 700)], fill=('#3c6a9a', '#e8e4da', '#b8863a')[k]); d.polygon([(285, 570), (325, 570), (315, 790), (290, 780), (258, 700)], fill=('#86aed0', '#ffffff', '#e8c070')[k])
    for _ in range(90): a, l = r.uniform(-2.9, -.25), r.uniform(120, 320); x, y = 345+l*np.cos(a), 540+l*np.sin(a); d.line((345, 570, x, y), fill='#3f6a34', width=7); d.ellipse((x-34, y-15, x+34, y+15), fill=('#4a7a3a', '#2f5a30', '#7a9a4a')[_ % 3])
    PAL = (('#d8322c', '#f0a030', '#f6e2c0', '#c81e50'), ('#e8407a', '#f4c0d0', '#ffffff', '#a02a5a'), ('#f2c62a', '#e88a1a', '#fff0b0', '#c85a14'))[k]
    for i in range(46): a, l = r.uniform(-3.05, -.1), 330*r.uniform(.1, 1)**.6; x, y = 345+l*np.cos(a)*.92, 500+l*np.sin(a); s = r.uniform(26, 50); c = PAL[r.integers(4)]; [d.ellipse((x+s*.7*np.cos(q)-s*.55, y+s*.7*np.sin(q)-s*.55, x+s*.7*np.cos(q)+s*.55, y+s*.7*np.sin(q)+s*.55), fill=c) for q in np.arange(6)*1.047]; d.ellipse((x-s*.35, y-s*.35, x+s*.35, y+s*.35), fill=('#5a2a14', '#f6d060')[i % 2])
    return np.asarray(I, float)
Pa = [('ta_0', 0, 0, 1, 1, 'midi'), ('tb_0', 0, 0, 1, .92, 'midi'), ('ta_3', 0, .05, 1, 1, 'gris'), ('tc_0', 0, 0, 1, 1, 'bleu'), ('tb_0', .12, 0, .88, .7, 'neige'), ('ta_1', 0, .15, 1, .9, 'fauve'), ('tb_2', 0, 0, 1, .9, 'midi'), ('tc_1', 0, .1, 1, 1, 'bleu'), ('ta_2', 0, 0, 1, 1, 'automne'), ('tb_3', 0, 0, .85, .75, 'automne'), ('ta_0', 0, .2, .55, .85, 'fauve'), ('tb_1', 0, 0, .8, .8, 'gris')]
Po = [('tb_0', .30, 0, .70, .62, 'midi'), ('ta_0', .38, 0, .92, .95, 'automne'), 0, ('tb_1', .1, 0, .65, .98, 'midi'), ('tc_0', .42, .05, .95, 1, 'bleu'), ('ta_3', .45, .1, 1, 1, 'fauve'), 1, ('tb_2', 0, 0, .56, .98, 'neige'), ('ta_1', .3, .1, .75, .8, 'gris'), ('tb_0', .32, .0, .68, .55, 'fauve'), 2, ('tc_2', 0, .05, .55, 1, 'bleu')]
if __name__ == '__main__':
    O = np.zeros((2048, 2048, 3), 'u1')
    for i, (n, *q, st) in enumerate(Pa): O[(i//4)*384:(i//4+1)*384, (i % 4)*512:(i % 4+1)*512] = peindre(vue(n, *q), 512, 384, st)
    for i, e in enumerate(Po): A, st = (bouquet(e), 'midi') if isinstance(e, int) else (vue(e[0], *e[1:5]), e[5]); x0, x1 = round((i % 6)*2048/6), round((i % 6+1)*2048/6); O[1152+(i//6)*448:1152+(i//6+1)*448, x0:x1] = peindre(A, x1-x0, 448, st)
    Image.fromarray(O).save(OUT, quality=74, method=6)

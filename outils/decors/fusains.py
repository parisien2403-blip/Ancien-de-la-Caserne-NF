# Les fusains de la galerie du peintre : douze vues de notre Montmartre sculpté, reprises trait par trait au charbon (aucune photo)
#   python fusains.py <sortie.webp> vue1.jpg … vue12.jpg      Planche 1024 × 768 : quatre par rang, 256 chacun
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = np.random.default_rng(3); T = 256; S = 3; N = T*S; out = Image.new('RGB', (1024, 768))
g_ = lambda A, r: np.asarray(Image.fromarray(np.clip(A, 0, 255).astype('u1')).filter(ImageFilter.GaussianBlur(r)), float)
for n, f in enumerate(sys.argv[2:14]):
    im = Image.open(f).convert('RGB'); w, h = im.size; c = min(w, h); cx = {0: .51, 1: .52, 2: .50, 3: .46, 4: .50, 5: .50, 6: .50}.get(n, .5)*w; x0 = int(np.clip(cx-c/2, 0, w-c)); A = np.asarray(im.crop((x0, 0, x0+c, c)).resize((N, N), Image.LANCZOS).convert('L'), float)
    lo, hi = np.percentile(A, [3, 92]); L = np.clip((A-lo)/(hi-lo), 0, 1)**.85*255; yy, xx = np.mgrid[0:N, 0:N]/N
    bord = np.clip(np.minimum(np.minimum(xx, 1-xx), np.minimum(yy, 1-yy))/.13+.35*g_(R.random((N, N))*255, 18)/255*4-.75, 0, 1)   # le dessin s'arrête avant le bord de la feuille
    papier = 236+(g_(R.random((N, N))*255, 1.2)-127)*.16; grain = g_(R.random((N, N))*255, .9); grain = (grain-grain.mean())/grain.std()
    F = np.zeros((N, N)); B = g_(L, 5)   # l'estompe, puis les hachures de plus en plus serrées dans l'ombre
    F += np.clip((205-B)/205, 0, 1)*.34
    for a, seuil, k in ((.9, 190, .30), (.75, 135, .34), (2.2, 95, .36), (.4, 55, .40)):
        H = Image.new('L', (N, N), 0); d = ImageDraw.Draw(H); u = np.array([np.cos(a), np.sin(a)]); v = np.array([-u[1], u[0]])
        for t in np.arange(-N, N, 7.5):
            s = -N
            while s < N:
                l = R.uniform(40, 130); p = np.array([N/2, N/2])+v*(t+R.normal(0, 1.4))+u*s; q = p+u*l+v*R.normal(0, 3); m = (p+q)/2; i, j = int(m[1]), int(m[0])
                if 0 <= i < N and 0 <= j < N and B[i, j] < seuil: d.line([tuple(p), tuple(q)], fill=int(R.uniform(130, 255)), width=int(R.integers(2, 5)))
                s += l*.92
        h_ = np.asarray(H.filter(ImageFilter.GaussianBlur(.8)), float)/255; F += h_*k*np.clip((seuil+18-g_(L, 2.5))/40, 0, 1)
    for r, k in ((1.6, 1.15), (4.0, .75)):   # le contour appuyé
        D = g_(L, r)-g_(L, r*1.9); F += np.clip((-D-3)/20, 0, 1)*k
    F = F*np.clip(1+grain*.30, .25, 1.6)*bord; F = 1-np.exp(-1.35*F)
    X = papier[..., None]*np.array([1., .985, .945])*(1-F[..., None])+np.array([34, 31, 30])*F[..., None]; J = Image.fromarray(np.clip(X, 0, 255).astype('u1')).resize((T, T), Image.LANCZOS); out.paste(J, ((n % 4)*T, n//4*T))
out.save(sys.argv[1], quality=90, method=6)

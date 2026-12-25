# Les matières claires du passage, que chaque boutique teinte à sa couleur : bois veiné, bois peint à la brosse, papier peint à ramages, cuir
#   python bois_jouffroy.py <dossier des matières>
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = np.random.default_rng(9); T = 2*np.pi
def bruit(N, fx, fy, o=4):   # sans couture ; fx, fy : le nombre de cases en large et en haut
    O = np.zeros((N, N)); s = 0; a = 1
    for k in range(o):
        n, m = fx*2**k, fy*2**k
        if n > N or m > N: break
        g = R.random((m, n)); u, v = np.arange(N)*n/N, np.arange(N)*m/N; x0, y0 = u.astype(int), v.astype(int); t, w = u-x0, (v-y0)[:, None]; t = t*t*(3-2*t); w = w*w*(3-2*w); A, B = g[y0], g[(y0+1) % m]; f = lambda Q: Q[:, x0]*(1-t)+Q[:, (x0+1) % n]*t; O += a*(f(A)*(1-w)+f(B)*w); s += a; a *= .55
    return O/s
def ecrire(n, C, h, f=2.): Image.fromarray(np.clip(C*255, 0, 255).astype('u1')).save(f'{sys.argv[1]}/{n}.webp', quality=86); gx, gy = np.roll(h, 1, 1)-np.roll(h, -1, 1), np.roll(h, 1, 0)-np.roll(h, -1, 0); M = np.stack([gx*f, -gy*f, np.ones_like(h)], 2); M /= np.linalg.norm(M, axis=2)[..., None]; Image.fromarray(((M+1)*127.5).astype('u1')).save(f'{sys.argv[1]}/{n}_n.webp', quality=86)
N = 1024; Y, X = np.mgrid[0:N, 0:N]/N
# le bois verni : des planches, leurs flammes, les pores
P = 6; pl = np.floor(X*P).astype(int); u = X*P-pl; d = R.random(P)[pl]; c = .5+.3*(R.random(P)[pl]-.5); w = bruit(N, 6, 2, 4); an = np.sin(T*((u-c)**2*9+.9*w*2+.28*np.cos(T*Y+d*9)+d*5)*3.2); pores = np.clip((bruit(N, 256, 10, 2)-.60)*4, 0, 1); fin = bruit(N, 128, 4, 3); j = np.minimum(u, 1-u); V = .80+.13*an*(.5+.7*w)+.18*(fin-.5)-.30*pores+.10*(d-.5); V *= np.clip(j/.012, .62, 1); C = np.stack([V*1.06+.02, V, V*.93-.01], 2); ecrire('veine', C, V*.6+np.clip(j/.02, 0, 1)*.4, 2.4)
# le bois peint : les coups de brosse, les coulures, quelques éclats
b = bruit(N, 200, 5, 3); g = bruit(N, 4, 4, 5); e = np.clip((bruit(N, 40, 26, 4)-.80)*22, 0, 1); V = .93+.13*(b-.5)+.14*(g-.5)-.30*e; ecrire('peint', np.stack([V, V*.995, V*.985], 2), b*.35-e*.5+g*.2, 2.2)
# le papier peint : des rinceaux et des fleurs, ton sur ton
K = 2; im = Image.new('L', (N*K, N*K), 0); D = ImageDraw.Draw(im); L = N*K
def motif(cx, cy, s):
    for ox in (-L, 0, L):
        for oy in (-L, 0, L):
            x, y = cx+ox, cy+oy; pt = lambda a, r: (x+s*r*np.cos(a), y+s*r*np.sin(a))
            for q in range(8): a = q*T/8; D.ellipse([pt(a, .30)[0]-s*.12, pt(a, .30)[1]-s*.12, pt(a, .30)[0]+s*.12, pt(a, .30)[1]+s*.12], fill=190)
            D.ellipse([x-s*.15, y-s*.15, x+s*.15, y+s*.15], fill=255)
            for m in (-1, 1):
                for v in (-1, 1):
                    A = np.linspace(0, 4.4, 40); Q = [(x+m*s*(.42+.62*np.exp(-.28*t)*np.sin(t)), y+v*s*(.62+.55*np.exp(-.28*t)*(1-np.cos(t)))) for t in A]; D.line(Q, fill=210, width=int(s*.055), joint='curve'); D.ellipse([Q[-1][0]-s*.07, Q[-1][1]-s*.07, Q[-1][0]+s*.07, Q[-1][1]+s*.07], fill=230)
                    for t in (8, 14, 20, 27): p = Q[t]; f = A[t]+(0 if t % 2 else 1.4); D.polygon([p, (p[0]+m*s*.20*np.cos(f+.4), p[1]+v*s*.20*np.sin(f+.4)), (p[0]+m*s*.34*np.cos(f), p[1]+v*s*.34*np.sin(f)), (p[0]+m*s*.20*np.cos(f-.4), p[1]+v*s*.20*np.sin(f-.4))], fill=170)
            for v in (-1, 1): D.polygon([(x, y+v*s*.45), (x+s*.16, y+v*s*.80), (x, y+v*s*1.18), (x-s*.16, y+v*s*.80)], fill=200); D.line([(x, y+v*s*.5), (x, y+v*s*1.1)], fill=60, width=int(s*.03))
for i in range(4):
    for k in range(4): motif((i+.5*(k % 2)+.25)*L/4, (k+.5)*L/4, L/11.5)
M = np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)).resize((N, N), 1), float)/255; tr = bruit(N, 256, 256, 1); V = .97-.13*M+.05*(tr-.5)+.06*(bruit(N, 3, 3, 4)-.5); ecrire('damas', np.stack([V, V*.99, V*.965], 2), M*.4+tr*.12, 1.6)
# le cuir et le velours : un grain serré
n = 512; pts = R.random((1400, 2)); y, x = np.mgrid[0:n, 0:n]/n; F1 = np.full((n, n), 9.); F2 = F1.copy()
for a, b in pts: 
    i0, j0, r = int(a*n), int(b*n), 30; I, J_ = np.arange(i0-r, i0+r) % n, np.arange(j0-r, j0+r) % n; q = ((np.arange(-r, r)[:, None])**2+(np.arange(-r, r)[None])**2)/900.; G1, G2 = F1[np.ix_(I, J_)], F2[np.ix_(I, J_)]; F2[np.ix_(I, J_)] = np.where(q < G1, G1, np.minimum(G2, q)); F1[np.ix_(I, J_)] = np.minimum(G1, q)
h = np.clip((np.sqrt(F2)-np.sqrt(F1))/.14, 0, 1); V = .80+.17*h+.10*(bruit(n, 4, 4, 4)-.5); ecrire('cuirj', np.stack([V]*3, 2), h, 1.6)

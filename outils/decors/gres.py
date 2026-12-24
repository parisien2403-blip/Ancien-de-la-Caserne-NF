# Les carrelages des cuisines et des mess : le grès cérame crème de 10 cm (quelques carreaux bleus et bruns), la faïence blanche de 15 cm ; peints par calcul
#   python gres.py <dossier des matières>      gres : 1,60 m de côté ; faience : 1,20 m
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); a_ = sys.argv[1]; sys.argv = ['x', a_]; exec(open(ICI+'/pierres.py').read().split('# --- la pierre lisse')[0])
def carreaux(nom, n, teintes, joint, dj, var, bomb, q):
    b = np.round(np.linspace(0, N, n+1)).astype(int); T, H, D = np.zeros((N, N, 3)), np.zeros((N, N)), np.zeros((N, N))
    for i in range(n):
        for j in range(n):
            y0, y1, x0, x1 = b[i], b[i+1], b[j], b[j+1]; Y, X = np.mgrid[y0:y1, x0:x1]; d = np.minimum(np.minimum(X-x0, x1-1-X), np.minimum(Y-y0, y1-1-Y)).astype(float); D[y0:y1, x0:x1] = d; c = teintes(R)*(1+R.normal(0, var)); T[y0:y1, x0:x1] = c; a, e = R.normal(0, .35, 2); H[y0:y1, x0:x1] = a*(X-x0)/(x1-x0)+e*(Y-y0)/(y1-y0)
    g1, g2, g3 = bruit(N, N, 5, 5, 5), bruit(N, N, 120, 120, 3), bruit(N, N, 26, 26, 4); jt = np.clip(1-(D+(g3-.5)*1.2-dj)/1.6, 0, 1); ar = np.clip((D-dj)/bomb, 0, 1)**.5
    C = T*(.95+.10*g2)[..., None]*(.95+.10*g3)[..., None]; J = np.array(joint, float)*(.8+.4*g2)[..., None]; C = C*(1-jt[..., None])+J*jt[..., None]; C *= (.93+.13*g1)[..., None]; sauve(C, nom, 84); normale(ar*2.6+H*.8+.25*g2, 1.0, nom)
rg = []; P1 = np.array([(222, 207, 168), (214, 197, 155), (228, 215, 180), (206, 188, 146), (218, 200, 160)], float)
carreaux('gres', 16, lambda R: (rg.append(0), np.array((52, 84, 122.)) if len(rg) == 53 else np.array((122, 58, 44.)) if len(rg) == 188 else P1[R.integers(5)])[1], (112, 98, 78), 2.0, .035, 7, 84)
carreaux('faience', 8, lambda R: np.array((243, 242, 234.)), (176, 172, 160), 2.0, .012, 12, 84)
# le plâtre peint, propre : à peine un voile, le grain du rouleau (2 m)
g1, g2, g3 = bruit(N, N, 3, 3, 5), bruit(N, N, 160, 160, 2), bruit(N, N, 40, 40, 4); sauve(np.array((248, 246, 240.))*(.955+.075*g1)[..., None]*(.985+.03*g3)[..., None], 'platre', 84); normale(g2*.55+g3*.8, .55, 'platre')
# l'inox brossé : le fil du métal en travers, les reflets larges de la pièce (1,4 m)
f = R.random((N, N)); F = np.fft.fft2(f); fx, fy = np.fft.fftfreq(N)[None], np.fft.fftfreq(N)[:, None]; b = np.real(np.fft.ifft2(F*np.exp(-2*(np.pi*46*fx)**2-2*(np.pi*.7*fy)**2))); b = (b-b.mean())/b.std(); y = np.arange(N)/N*2*np.pi; r = .5+.22*np.sin(y+.6)+.16*np.sin(2*y+2)+.10*np.sin(5*y+1); r = r[:, None]+.10*(bruit(N, N, 4, 2, 3)-.5)
C = teinte(np.clip(r, 0, 1), (150, 155, 161), (252, 253, 255))*(1+.030*b)[..., None]; sauve(C, 'inox', 84); normale(b*.25, .8, 'inox')
# le granito des escaliers : ciment gris-crème, éclats de marbre blancs, noirs et rouges, poli (1,2 m)
T = np.array((196, 188, 172.))*(.94+.12*bruit(N, N, 6, 6, 4))[..., None]; H = np.zeros((N, N)); Y, X = np.mgrid[-9:10, -9:10]
for _ in range(15000):
    y, x = R.integers(N, size=2); a = R.random()*3.14; l, w = R.uniform(1.6, 6.5), R.uniform(1.4, 4.5); u = X*np.cos(a)+Y*np.sin(a); v = -X*np.sin(a)+Y*np.cos(a); k = np.clip((1-np.maximum(np.abs(u)/l+np.abs(v)/w*.5, np.abs(v)/w))*4, 0, 1)[..., None]; c = np.array([(232, 226, 212), (222, 212, 192), (92, 86, 80), (150, 84, 64), (168, 160, 146), (206, 184, 150)][R.choice(6, p=[.34, .2, .14, .08, .14, .1])], float)*R.uniform(.9, 1.06); I = np.ix_((y+np.arange(-9, 10)) % N, (x+np.arange(-9, 10)) % N); T[I] = T[I]*(1-k)+c*k
sauve(T, 'granito', 84); normale(bruit(N, N, 60, 60, 4)*.6, .5, 'granito')
# le tatami de judo : la toile gaufrée façon paille de riz (1 m), en gris clair, que l'on teinte en vert, rouge ou bleu
Y, X = np.mgrid[0:N, 0:N]/N; W_ = np.sin(X*2*np.pi*42)*.5+.5; V_ = (np.sin(Y*2*np.pi*84+np.pi*(np.floor(X*42) % 2))*.5+.5); H = W_**.6*(.55+.45*V_); T = np.array((226, 226, 222.))*(.80+.20*H+.05*(bruit(N, N, 5, 5, 4)-.5))[..., None]
sauve(T, 'tatami', 84); normale(H, .9, 'tatami')

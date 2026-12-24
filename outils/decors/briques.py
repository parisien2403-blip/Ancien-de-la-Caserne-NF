# La brique de Paris, appareil flamand (panneresse, boutisse), joints clairs ; peinte par calcul. 1 carreau = 0,98 m : 14 assises
#   python briques.py <dossier des matières>
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); a_ = sys.argv[1]; sys.argv = ['x', a_]; exec(open(ICI+'/pierres.py').read().split('# --- la pierre lisse')[0])
T = np.zeros((N, N, 3)); H = np.zeros((N, N)); D_ = np.full((N, N), 99.); ys = np.round(np.linspace(0, N, 15)).astype(int); TE = np.array([(158, 74, 54), (146, 64, 47), (170, 86, 62), (134, 56, 44), (120, 50, 42), (164, 78, 50), (152, 70, 58)], float)
for j in range(14):
    a, b = ys[j], ys[j+1]; x = int((j % 2)*N/6+(j*0))
    for k in range(3):
        for l in (2/9, 1/9):
            w = int(round(N*l)); X_ = np.arange(x, x+w); d = np.minimum(np.minimum(X_-x, x+w-1-X_)[None], np.minimum(np.arange(a, b)-a, b-1-np.arange(a, b))[:, None]).astype(float); D_[a:b, X_ % N] = d; c = TE[R.integers(7)]*(1+R.normal(0, .06)); T[a:b, X_ % N] = c if R.random() > .06 else np.array((96, 46, 44)); H[a:b, X_ % N] = R.normal(0, .5); x += w
g1, g2, g3 = bruit(N, N, 5, 5, 5), bruit(N, N, 110, 110, 3), bruit(N, N, 30, 30, 4); D_ += (g3-.5)*5; jt = np.clip(1-(D_-3.4)/2.2, 0, 1); ar = np.clip((D_-3)/7, 0, 1)**.6
C = T*(.86+.30*g2)[..., None]*(.90+.2*g3)[..., None]; J_ = np.array((168, 150, 130.))*(.82+.22*g2)[..., None]; C = C*(1-jt[..., None])+J_*jt[..., None]; C *= (.86+.24*g1)[..., None]; C = C*(1-.10*np.clip((g3-.6)*4, 0, 1))[..., None]+np.array((230, 222, 210))*(.10*np.clip((g3-.6)*4, 0, 1))[..., None]
sauve(C, 'brique', 82); normale(ar*3.2+.7*g2+H*.35, 1.2, 'brique')

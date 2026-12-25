# L'ardoise des toits de Paris, clouée en rangs, chaque pierre d'un gris différent ; peinte par calcul. 1 carreau = 1,5 m : 12 rangs de 9 ardoises
#   python ardoise.py <dossier des matières>
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); a_ = sys.argv[1]; sys.argv = ['x', a_]; exec(open(ICI+'/pierres.py').read().split('# --- la pierre lisse')[0])
T = np.zeros((N, N, 3)); H = np.zeros((N, N)); TE = np.array([(84, 93, 108), (96, 105, 120), (74, 82, 98), (104, 110, 120), (88, 94, 112), (70, 78, 90), (98, 102, 108), (92, 98, 104)], float)
NR_, NC = 12, 9; hr = N/NR_; wc = N/NC; YY, XX = np.mgrid[0:N, 0:N].astype(float); g3 = bruit(N, N, 40, 40, 4); YY2 = (YY+(g3-.5)*6) % N; r = np.floor(YY2/hr).astype(int) % NR_; fy = YY2/hr % 1; xo = (XX+(r % 2)*wc/2) % N; c = np.floor(xo/wc).astype(int) % NC; fx = xo/wc % 1
K = R.integers(0, len(TE), (NR_, NC)); L_ = R.normal(1, .09, (NR_, NC)); P_ = R.normal(0, .5, (NR_, NC)); T = TE[K[r, c]]*L_[r, c][..., None]
bx_ = np.minimum(fx, 1-fx)*wc; jt = np.clip(1-bx_/3.2, 0, 1); bas = np.clip((fy-.93)/.07, 0, 1); omb = np.clip(1-fy/.16, 0, 1)   # (le pied de l'ardoise du dessus fait de l'ombre sur celle d'en dessous)
g1, g2 = bruit(N, N, 5, 5, 5), bruit(N, N, 120, 30, 4); C = T*(.84+.30*g2)[..., None]*(.88+.22*g1)[..., None]; C *= (1-.55*jt)[..., None]*(1-.50*omb)[..., None]*(1+.22*bas)[..., None]
m_ = np.clip((bruit(N, N, 9, 9, 5)-.62)*5, 0, 1)*.35; C = C*(1-m_[..., None])+np.array((118, 122, 92.))*m_[..., None]
sauve(C, 'ardoise', 82); normale((fy*3.2+P_[r, c]*(fx-.5)*2+.5*g2)*(1-jt), 1.1, 'ardoise')

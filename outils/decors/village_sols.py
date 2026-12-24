# Les matières du vieux Montmartre, peintes par calcul (aucune photo) : l'enduit au plâtre (3 m), le moellon (2,6 m), les tuiles plates (1,8 m)
#   python village_sols.py <dossier>
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/sols.py').read().split('g1, g2, g3 =')[0]); R = np.random.default_rng(31)
g0, g1, g2, g3 = bruit(2, 2, 6), bruit(5, 5, 6), bruit(48, 48, 4), bruit(230, 230, 2); s_ = lambda x: np.clip(x, 0, 1)**2*(3-2*np.clip(x, 0, 1))
# --- l'enduit : taloché à la main, presque blanc (la maison le teinte), des reprises, des coulures, un fin faïençage
tal = bruit(14, 9, 4); rep = s_((bruit(3, 4, 5)-.57)*14); coul = s_((bruit(2, 40, 3)-.52)*4)*s_((g0-.45)*4)
f = np.abs(bruit(6, 6, 5)-.5); fis = np.clip(1-f/.0045, 0, 1)*s_((bruit(4, 4, 3)-.56)*9)
C = hx('#f4efe4')[None, None]*(.90+.10*g1+.10*(tal-.5)+.07*(g2-.5)+.05*(g3-.5))[..., None]; C = C*(1-rep[..., None]*(1-np.array([.955, .945, .925]))); C = C*(1-coul[..., None]*(1-np.array([.90, .885, .86]))); C = C*(1-.38*fis[..., None]); sauve(C, 'enduit', 86); normale(.9*tal+.35*g2+.10*g3-.12*rep-.35*fis, 2.6, 'enduit', 78)
# --- le moellon : pierres de Montmartre, mal équarries, joints gras
I, E, U, V_, n = pierres(2.6, .1857, .16, .44, .10, .075, .30); P = np.array([hx(c) for c in ('#cdbd9b', '#bba985', '#d9cbab', '#ad9b7c', '#c6b392', '#b8a48c', '#d2c1a4')])[R.integers(0, 7, n)]*R.uniform(.88, 1.10, (n, 1)); a = s_((E-.010)/.022)
C = P[I]*(.78+.26*g2+.16*(g3-.5)+.14*g1)[..., None]; C = hx('#d3c7ae')*(.82+.22*g2)[..., None]*(1-a[..., None])+C*a[..., None]; C *= (1-.30*np.exp(-((E-.012)/.007)**2))[..., None]; sauve(C, 'moellon', 84)
normale(a*(.75-.5*(U**2+V_**2))+.16*(g2-.5)*a+.05*(g3-.5)+(U*(R.random(n)-.5)[I]+V_*(R.random(n)-.5)[I])*.34*a, 3.6, 'moellon')
# --- les tuiles plates : rangs décalés, terre cuite passée, mousses
T = 1.8; nr, nc = 12, 11; Y, X = np.mgrid[0:N, 0:N]/N; y = (1-Y)*nr; r = np.floor(y).astype(int) % nr; fy = y % 1; x = X*nc+.5*(r % 2)+(bruit(24, 24, 2)-.5)*.05; c = np.floor(x).astype(int) % nc; fx = x % 1; k = r*nc+c; m = nr*nc
P = np.array([hx(q) for q in ('#a05a3e', '#8f4c36', '#b06a48', '#7e4433', '#9a6248', '#a8735a', '#6f463a')])[R.integers(0, 7, m)]*R.uniform(.86, 1.12, (m, 1)); jo = s_(np.minimum(fx, 1-fx)/.045); bas = np.clip(fy/.10, 0, 1)
C = P[k]*(.80+.25*g2+.18*(g3-.5))[..., None]; mo = s_((g1-.53)*7)*s_((g2-.35)*3); C = C*(1-.55*mo[..., None])+hx('#6d7048')*.55*mo[..., None]; C = C*(.38+.62*jo)[..., None]*(.45+.55*bas)[..., None]; C = C*(1-.22*np.clip((fy-.55)/.45, 0, 1))[..., None]; sauve(C, 'tuile', 84)
normale((1-fy)*.95*jo+.30*(R.random(m)-.5)[k]*jo+.10*g2, 3.2, 'tuile')

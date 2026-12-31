# La grande grotte sous la caserne (10.655) : le hall d'un grand hôtel tombé au fond d'une faille, comme dans la cachette de « Génération perdue » (d'après les trois images du propriétaire du jeu) :
#   l'autel aux cent bougies sous le rai de lune, la fontaine aux bougies, l'affiche contre la roche, le mobile d'os et de plumes, les bidons en feu, les rideaux rouges à franges, la façade renversée.
#   python repaire.py <dossier> [échantillons] [leger|compte]     Repère local : (0, 0, 0) = (12, 94, -1.80) des souterrains ; l'entrée au sud, la sortie au nord
import os; ICI1 = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI1+'/dessous.py').read().split("if __name__ == '__main__':")[0]); MAT_ = dict(MAT)
OX, OY = 12., 94.; AX, AY = 10., 11.6; FL = []; OB_ = []; RG = np.random.default_rng(87)
for n, c in (('rro', '#6d5a48'), ('rr2', '#5a4a3e'), ('rso', '#5b4a3a'), ('rst', '#7d6e5a'), ('rs2', '#695b47'), ('rci', '#e9dcb6'), ('rc2', '#d9c79a'), ('rla', '#a87f36'), ('rl2', '#6f5426'), ('rve', '#52090e'), ('rv2', '#36060b'), ('rcr', '#9a8763'), ('ror', '#94692a'), ('rma', '#8f826b'), ('rm2', '#746a57'), ('rno', '#15130f'), ('rbo', '#5a3a22'), ('rb2', '#3a2517'),
    ('rro3', '#6b3318'), ('rfe', '#43302a'), ('rbr', '#ff8a2a'), ('rar', '#8b8e92'), ('rgr', '#4c5054'), ('rno2', '#24262a'), ('ros', '#cdbd97'), ('rpl', '#e9e1cf'), ('rpr', '#a33a24'), ('rtu', '#2f7f86'), ('rta', '#541517'), ('rtb', '#1a243a'), ('rtc', '#8c6a38'), ('rbl', '#8fb0ff'), ('rvi', '#141a24'), ('rgv', '#24452f'), ('rgb', '#5b3a1c')): mat(n, c, refl=.1)
_nappe = nappe
def nappe(P, m, uv=None, ferme=False, L=None, double=False, vers=None):   # double : l'endroit et l'envers, à trois millimètres l'un de l'autre, chacun avec sa lumière
    if not double: return _nappe(P, m, uv, ferme, L, False, vers)
    P = np.asarray(P, float); du = np.gradient(P, axis=1); dv = np.gradient(P, axis=0); n = np.cross(du, dv); n /= np.linalg.norm(n, axis=2)[..., None]+1e-9; nj, ni = P.shape[:2]; j, i = np.mgrid[0:nj-1, 0:ni-(0 if ferme else 1)]; j, i = j.ravel(), i.ravel(); k = (i+1) % ni; F = np.stack([j*ni+i, j*ni+k, (j+1)*ni+k, (j+1)*ni+i], 1)
    G.add((P+n*.0016).reshape(-1, 3), [F], m, uv, L); G.add((P-n*.0016).reshape(-1, 3), [F[:, ::-1]], m, uv, L)
def loc(x=0, y=0, z=0, rz=0, **k): return G.at(x, y, z, rz=rz, **k)
def flamme(x, y, z, e=1.):   # une flamme : la pile des repères dit où elle tombe
    p = np.array([x, y, z], float)
    for R_, t in reversed(G.st): p = R_@p+t
    FL.append((*p, e))
def obst(*a): OB_.append(tuple(round(float(v), 2) for v in a))   # (x, y, r) un rond ; (x0, y0, x1, y1) une boîte ; en local
rayon = lambda t: 1/np.sqrt((np.cos(t)/AX)**2+(np.sin(t)/AY)**2)
def bord(x, y): t = math.atan2(y, x); return float(rayon(t))-math.hypot(x, y)
sol = lambda x, y: .030*nz(x, y, 0, .7)+.014*nz(x, y, 3, 2.6)
def grotte():   # la paroi : des plis de roche qui montent, se penchent et se referment ; la faille au-dessus de l'autel
    nt, nv = F3(300, 170, 60), F3(92, 52, 20); T = np.linspace(0, 2*pi, nt, endpoint=False); V_ = np.linspace(0, 1, nv); P = np.zeros((nv, nt, 3))
    for j, v in enumerate(V_):
        if v < .5: z = -.25+v/.5*3.9; k = 1+.035*math.sin(v*2*pi)
        else: a = (v-.5)/.5*pi/2; z = 3.65+3.7*math.sin(a); k = math.cos(a)**.82
        R_ = rayon(T)*k; X, Y = R_*np.cos(T), R_*np.sin(T); pl = nz(np.cos(T)*7, np.sin(T)*7, z*.22, 1.2); p2 = nz(X, Y, z*.6, 1.7); p3 = nz(X, Y, z, 4.2); d = 1.10*(1-np.abs(pl)*1.5)*np.clip((z+.3)/1.6, .25, 1)+.30*p2+.10*p3
        d *= 1-np.exp(-((np.abs(X)/1.9)**4+((np.abs(Y)-AY)/3.2)**4))*(z < 3.2)*np.clip((3.4-z)/.8, 0, 1); d = np.clip(d, -.5, 1.5); q = np.maximum(.02, R_-d*np.clip(k*1.4, 0, 1)); P[j] = np.stack([q*np.cos(T), q*np.sin(T), z-.25*d*(v > .5)+.4*nz(X, Y, 2, .5)*(v > .55)], 1)
    i, j = np.meshgrid(np.arange(nt), np.arange(nv-1)); i, j = i.ravel(), j.ravel(); k = (i+1) % nt; F = np.stack([j*nt+i, (j+1)*nt+i, (j+1)*nt+k, j*nt+k], 1); C_ = P.reshape(-1, 3)[F].mean(1)
    tr = (np.abs(C_[:, 0]) < 1.12) & (C_[:, 2] < 2.10) & (np.abs(C_[:, 1]) > 9.2); u, w = C_[:, 0]+4.0-.30*(C_[:, 1]-7), C_[:, 1]-6.6; fa = (C_[:, 2] > 3.9) & ((u/(1.05+.35*np.sin(C_[:, 1]*3.1)))**2+(w/2.6)**2 < 1)
    F = F[~(tr | fa)]; G.add(P.reshape(-1, 3), [F], 'rro', L=9, ang=70); return P
def sols_g():
    n = F3(150, 92, 34); x = np.linspace(-AX-.3, AX+.3, n); y = np.linspace(-AY-.3, AY+.3, int(n*1.15)); X, Y = np.meshgrid(x, y, indexing='ij'); K = np.hypot(X/AX, Y/AY) < 1.04; K = K[:-1, :-1] & K[1:, 1:]; i, j = np.nonzero(K); m = len(y); G.add(np.c_[X.ravel(), Y.ravel(), sol(X.ravel(), Y.ravel())], [np.stack([i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1], 1)], 'rso', L=9, ang=60)
def rocher(x, y, z, r, s=(1, 1, .7), m='rro', g=0, n=None):   # un bloc de roche, ses pans et ses creux
    n = n or F3(26, 16, 8); t = np.arange(n)*2*pi/n; f = np.linspace(-pi/2, pi/2, max(5, n*2//3)); o = g*7.3+x*3+y; P = []
    for a in f:
        c, q = np.cos(a), np.sin(a); d = np.stack([c*np.cos(t), c*np.sin(t), np.full(n, q)], 1); u = np.abs(d)**2.6; k = u.sum(1)**(-1/2.6); e = 1+.16*nz(d[:, 0]*2+o, d[:, 1]*2, d[:, 2]*2, 1.1)+.06*nz(d[:, 0]*5+o, d[:, 1]*5, d[:, 2]*5, 1.4); P.append(np.array([x, y, z])+d*(k*e)[:, None]*r*np.array(s))
    nappe(P, m, ferme=True, L=9, vers='dehors')
def cire(x, y, z, h, r=.022, m='rci', fl=1, coul=0):   # une bougie, ses coulures, sa mèche
    h *= RG.uniform(.92, 1.08); lathe(x, y, z, [(r*1.25, 0), (r, .012), (r*.98, h*.6), (r, h-.004), (r*.55, h-.010), (0, h-.012)], m, F3(9, 7, 5), L=9)
    if coul or RG.random() < .5: [lisr([(x+r*math.cos(a), y+r*math.sin(a), z+h-.003), (x+r*1.12*math.cos(a), y+r*1.12*math.sin(a), z+h*(1-q)), (x+r*1.05*math.cos(a), y+r*1.05*math.sin(a), z+h*(1-q)-.015)], [.004, .0055, .003], m, 5, F3(3, 2, 1)) for a, q in ((RG.uniform(0, 6), RG.uniform(.15, .6)) for _ in range(F3(3, 1, 0)))]
    if fl: tube([(x, y, z+h-.012), (x+.001, y, z+h+.010)], .0014, 'rno', 4, L=9); flamme(x, y, z+h+.030, .8+r*9)
def flaque(x, y, z, r, m='rc2'): a = RG.uniform(0, 6); n = F3(14, 9, 6); nappe([[(x+r*q*(1+.25*math.sin(3*t+a))*math.cos(t), y+r*q*(1+.25*math.sin(2*t-a))*math.sin(t), z+.010*(1-q*q)+.002) for t in np.arange(n)*2*pi/n] for q in (1., .7, .3, .01)], m, ferme=True, L=9, vers=(0, 0, 1))
def candelabre(x, y, z, h, etages, m='rla', rz=0):   # un grand candélabre de laiton : le pied à griffes, le fût tourné, les bras en volutes ; étages : [(hauteur, rayon, bras)]
    with loc(x, y, z, rz):
        for a in np.arange(3)*2*pi/3+.3: lisr([(.02*math.cos(a), .02*math.sin(a), .16), (.10*math.cos(a), .10*math.sin(a), .13), (.15*math.cos(a), .15*math.sin(a), .04), (.20*math.cos(a), .20*math.sin(a), .012)], [.020, .017, .014, .020], m, F3(8, 6, 4), F3(5, 3, 1)); boule(.20*math.cos(a), .20*math.sin(a), .016, .026, m, (1, 1, .7), F3(8, 6, 5), F3(6, 4, 3))
        pr = [(.035, .10), (.050, .14), (.030, .18), (.022, .22)]; k = .22
        while k < h-.12: pr += [(.018, k+.02), (.030, k+.05), (.034, k+.075), (.026, k+.10), (.016, k+.13), (.014, k+.26)]; k += .30
        pr = [(r, q) for r, q in pr if q < h]+[(.016, h)]; lathe(0, 0, 0, pr, m, F3(14, 9, 6), L=9)
        for q, R_, n in etages:
            boule(0, 0, q, .034, m, (1, 1, 1.2), F3(10, 7, 5), F3(7, 5, 3))
            for a in np.arange(n)*2*pi/n+q:
                c, s = math.cos(a), math.sin(a); lisr([(0, 0, q), (R_*.35*c, R_*.35*s, q-.075), (R_*.75*c, R_*.75*s, q-.05), (R_*c, R_*s, q+.03)], [.013, .011, .010, .009], m, F3(7, 5, 4), F3(6, 4, 2)); MOB or lisr([(R_*.45*c, R_*.45*s, q-.07), (R_*.55*c, R_*.55*s, q-.01), (R_*.44*c, R_*.44*s, q+.012), (R_*.40*c, R_*.40*s, q-.02)], [.007, .006, .005, .004], m, 5, 4)
                lathe(R_*c, R_*s, q+.03, [(.010, 0), (.034, .012), (.036, .018), (.020, .020), (.017, .045), (.020, .050), (0, .050)], m, F3(10, 7, 5), L=9); cire(R_*c, R_*s, q+.075, RG.uniform(.11, .20), .013)
        lathe(0, 0, h, [(.012, 0), (.040, .014), (.042, .020), (.019, .024), (.018, .050), (0, .050)], m, F3(10, 7, 5), L=9); cire(0, 0, h+.045, RG.uniform(.16, .24), .015)
def velours(P0, P1, zb, m='rve', plis=9, amp=.09, frange=1, creux=0., n=None, serre=0):   # un pan de velours suspendu entre deux points ; creux : la ligne du haut fait la chaînette ; serre : retenu par une embrasse
    n = n or F3(plis*8, plis*5, plis*3); P0, P1 = np.array(P0, float), np.array(P1, float); d = P1-P0; u = d[:2]/np.linalg.norm(d[:2]); no = np.array([u[1], -u[0]]); f = RG.uniform(0, 6); R_ = []
    for v in np.linspace(0, 1, F3(20, 12, 7)):
        l = []
        for a in np.linspace(0, 1, n):
            zt = P0[2]+d[2]*a-creux*4*a*(1-a); zz = zt+(zb-zt)*v; s = serre*math.exp(-((v-.62)/.16)**2); b = a+(.12-a)*s*.8; q = P0[:2]+d[:2]*b; k = amp*(.35+.65*v)*(1-.6*s)*(math.sin(a*plis*2*pi+f+.6*math.sin(v*3+a*5))+.35*math.sin(a*plis*4.7*pi+f*2)); l.append((*(q+no*k), zz+.02*math.sin(a*plis*2*pi+f)*v))
        R_.append(l)
    nappe(R_, m, L=9, double=True); B = np.array(R_[-1])
    if frange: tube(B+[0, 0, .012], .014, 'ror', F3(6, 5, 4), L=9); [tube([p, p-[0, 0, .10]], [.0075, .004], 'ror', 4, L=9) for p in B[::F3(1, 2, 4)]]
    return np.array(R_[0])
def colonne_torse(x, y, z, h, r=.085):   # une colonne torse, comme aux autels baroques
    lathe(x, y, z, [(r*1.8, 0), (r*1.8, .05), (r*1.35, .08), (r*1.2, .12)], 'rcr', F3(20, 12, 7), L=9); lathe(x, y, z+h-.16, [(r*1.0, 0), (r*1.3, .03), (r*1.3, .06), (r*1.9, .14), (r*1.9, .16)], 'ror', F3(20, 12, 7), L=9); n = F3(16, 10, 6); H = np.linspace(.10, h-.14, F3(46, 26, 12)); nappe([[(x+.030*math.cos(q*16)+r*(1+.12*math.cos(3*(t-q*16)))*math.cos(t), y+.030*math.sin(q*16)+r*(1+.12*math.cos(3*(t-q*16)))*math.sin(t), z+q) for t in np.arange(n)*2*pi/n] for q in H], 'rcr', ferme=True, L=9, vers='dehors')
def autel():
    # les rochers qui le portent, la grande dalle, l'étoffe rouge sombre en festons
    for i, (x, y, r) in enumerate(((-6.0, 8.0, .72), (-5.1, 7.55, .62), (-4.2, 7.45, .66), (-3.3, 7.5, .60), (-2.4, 7.8, .70), (-1.9, 8.7, .75), (-6.4, 8.8, .8), (-4.8, 8.7, .9), (-3.2, 8.7, .9), (-4.0, 9.6, 1.0), (-2.3, 9.6, .9), (-5.6, 9.4, .9))): rocher(x, y, .22, r, (1.05, .95, .78), ('rro', 'rr2')[i % 2], i)
    X0, X1, Y0, Y1, H = -6.2, -1.9, 7.25, 9.6, .93; nappe([[(x, y+.10*math.sin(x*2.1), H+.018*nz(x, y, 0, 1.6)) for x in np.linspace(X0, X1, F3(40, 22, 10))] for y in np.linspace(Y0+.02, Y1, F3(14, 8, 4))], 'rv2', L=9, vers=(0, 0, 1))
    xs = np.linspace(X0-.05, X1+.05, F3(120, 66, 26)); R_ = []
    for v in np.linspace(0, 1, F3(12, 8, 5)): R_.append([(x, Y0+.10*math.sin(x*2.1)+.03-.10*v-.05*v*math.sin(x*17+math.sin(x*4))-.03*math.sin(v*3), H+.012-(.30+.30*abs(math.sin((x-X0)/(X1-X0)*pi*4)))*v) for x in xs])
    nappe(R_, 'rve', L=9, double=True); B = np.array(R_[-1]); tube(B, .013, 'ror', F3(6, 5, 4), L=9); [tube([p, p-[0, 0, .075]], [.007, .004], 'ror', 4, L=9) for p in B[::F3(1, 2, 4)]]
    # les gradins du fond : trois marches de caisses et de pierre, couvertes de cire
    for j, (y, h) in enumerate(((8.35, .22), (8.95, .46), (9.45, .74))): [bx(x, x+.66, y-.02, y+.62, H-.05, H+h, ('rst', 'rs2')[(i+j) % 2], .02, 9) for i, x in enumerate(np.arange(X0+.25, X1-.6, .68))]
    N_ = F3(1, 1, 1); G_ = lambda y: 0 if y < 8.33 else .22 if y < 8.93 else .46 if y < 9.43 else .74
    for x, y in [(x+RG.uniform(-.07, .07), y+RG.uniform(-.05, .05)) for y, n in ((7.42, 17), (7.75, 14), (8.08, 12), (8.55, 14), (9.12, 13), (9.65, 11)) for x in np.linspace(X0+.35, X1-.35, n)]:
        h = RG.choice([.07, .11, .16, .24, .34], p=[.2, .3, .25, .15, .10]); r = RG.uniform(.018, .038); z = H+.012+G_(y); cire(x, y, z, h, r, ('rci', 'rci', 'rc2')[int(RG.random()*3)]); RG.random() < .5 and flaque(x, y, z-.002, r*2.4)
    for x, y, h, e in ((-5.7, 8.0, 1.05, [(.80, .20, 5)]), (-5.05, 8.7, 1.25, [(.95, .20, 5)]), (-4.35, 9.2, 1.45, [(1.0, .24, 6), (1.25, .15, 4)]), (-3.6, 8.75, 1.2, [(.90, .20, 5)]), (-2.35, 8.9, 1.5, [(.95, .30, 8), (1.22, .21, 6), (1.42, .12, 4)]), (-4.75, 7.9, .7, [(.52, .16, 4)]), (-3.2, 7.95, .75, [(.55, .16, 4)])): candelabre(x, y, H+G_(y), h, e, ('rla', 'ror')[int(RG.random()*2)], RG.uniform(0, 1))
    for x, y, h in ((-5.95, 9.5, 1.5), (-5.35, 9.62, 1.75), (-4.0, 9.75, 1.55), (-3.1, 9.62, 1.8), (-2.75, 9.4, 1.3), (-6.05, 9.0, 1.15)): lathe(x, y, H+G_(y), [(.10, 0), (.10, .03), (.045, .07), (.028, .12), (.040, h*.4), (.022, h*.46), (.026, h*.85), (.060, h-.03), (.062, h)], 'rla', F3(12, 8, 5), L=9); cire(x, y, H+G_(y)+h, .34, .024)
    colonne_torse(-2.05, 8.15, H, 1.35); boule(-2.05, 8.15, H+1.44, .10, 'ror', (1, 1, 1), F3(16, 10, 6), F3(10, 7, 4))
    for x, y in ((-5.4, 6.75), (-4.3, 6.6), (-3.1, 6.65), (-2.0, 6.9)): lathe(x, y, sol(x, y), [(.13, 0), (.13, .03), (.07, .07), (.035, .14), (.050, .34), (.030, .40), (.035, .64), (.085, .70), (.088, .73)], 'rla', F3(14, 9, 6), L=9); cire(x, y, sol(x, y)+.73, .22, .032)
    for i in range(7): bx(-7.25+i*.02, -6.35, 6.5+i*.32, 6.86+i*.32, -.1, .15+i*.15, ('rst', 'rs2')[i % 2], .02, 9)   # les marches qui montent dans la roche
    for x, y, r in ((-7.45, 6.9, .42), (-7.5, 7.7, .6), (-6.2, 6.75, .30)): rocher(x, y, .2, r, g=x)
    obst(-7.9, 6.35, -1.2, 11)
def fontaine(x0=.6, y0=-.8):
    with loc(x0, y0):
        n = F3(56, 34, 18); lathe(0, 0, -.05, [(1.86, 0), (1.86, .10), (1.72, .14), (1.66, .30), (1.72, .42), (1.82, .48), (1.82, .56), (1.50, .57), (1.46, .50), (1.44, .22), (0, .20)], 'rma', n, L=9)
        for a in np.arange(F3(18, 12, 9))*2*pi/F3(18, 12, 9): c, s = math.cos(a), math.sin(a); boule(1.70*c, 1.70*s, .27, .075, 'rm2', (1, 1, 1.5), F3(10, 7, 5), F3(8, 5, 4))
        lathe(0, 0, .12, [(.42, 0), (.40, .10), (.22, .22), (.17, .42), (.24, .56), (.20, .62), (.62, .74), (.76, .84), (.78, .88), (.70, .86), (.30, .78), (.15, .80), (.12, 1.05), (.17, 1.16), (.42, 1.24), (.50, 1.31), (.44, 1.30), (.12, 1.26), (.09, 1.44), (.05, 1.50)], 'rm2', F3(34, 20, 12), L=9)
        for i in range(F3(16, 10, 6)): a = RG.uniform(0, 6.28); r = RG.uniform(.15, .55); rocher(r*math.cos(a), r*math.sin(a), .25+RG.uniform(0, .25), RG.uniform(.10, .20), m=('rma', 'rm2')[i % 2], g=i, n=F3(12, 9, 6))
        # la chimère du sommet : un gros poisson de pierre, la gueule ouverte
        g_ = [(.0, .05), (.07, .10), (.11, .20), (.10, .30), (.06, .40), (.03, .47), (.09, .53), (.0, .50)]; lathe(0, 0, 1.58, g_, 'rma', F3(16, 10, 6), L=9); [lisr([(0, 0, 1.72), (.12*math.cos(a), .12*math.sin(a), 1.80), (.19*math.cos(a), .19*math.sin(a), 1.95)], [.05, .035, .008], 'rm2', 6, 4) for a in (0, 2.1, 4.2)]
        for i in range(F3(24, 24, 24)): a = i*2*pi/24+RG.uniform(-.06, .06); r = RG.uniform(1.58, 1.74); h = RG.choice([.06, .10, .15, .21]); q = RG.uniform(.026, .046); cire(r*math.cos(a), r*math.sin(a), .52, h, q, ('rci', 'rc2')[i % 2], coul=1); flaque(r*math.cos(a), r*math.sin(a), .518, q*2.2)
        for z, r, m in ((.985, .68, 11), (1.415, .42, 7)): [cire(r*math.cos(a), r*math.sin(a), z, RG.uniform(.05, .13), RG.uniform(.018, .030), coul=1) for a in np.arange(m)*2*pi/m+z]
        for z, r, m in ((.90, .77, F3(26, 14, 8)), (1.36, .49, F3(18, 10, 6))): [lisr([(r*math.cos(a), r*math.sin(a), z+.09), ((r+.015)*math.cos(a), (r+.015)*math.sin(a), z), ((r+.01)*math.cos(a), (r+.01)*math.sin(a), z-RG.uniform(.05, .20))], [.012, .012, .004], 'rci', 5, 2) for a in RG.uniform(0, 6.28, m)]   # la cire a coulé partout
        # le fatras dans le bassin : bois flotté, bouteilles, papiers, coquillages, vieux os de seiche
        for i in range(F3(46, 26, 12)): a = RG.uniform(0, 6.28); r = RG.uniform(.6, 1.35); b = RG.uniform(0, 3.14); l = RG.uniform(.15, .42); z = .24+RG.uniform(0, .18); c, s = math.cos(b)*l/2, math.sin(b)*l/2; x, y = r*math.cos(a), r*math.sin(a); lisr([(x-c, y-s, z), (x+.02, y+.03, z+.05), (x+c, y+s, z+RG.uniform(0, .12))], [.012, .016, .007], ('ros', 'rbo', 'ros', 'rb2')[i % 4], F3(6, 5, 4), F3(4, 2, 1))
        for i in range(F3(14, 8, 4)): a = RG.uniform(0, 6.28); r = RG.uniform(.7, 1.3); (bouteille if i % 3 else canette)(r*math.cos(a), r*math.sin(a), .30, ('gvb', 'gmb', 'gro')[i % 3], pi/2)
        for i in range(F3(12, 7, 3)): a = RG.uniform(0, 6.28); r = RG.uniform(.7, 1.3); papier(r*math.cos(a), r*math.sin(a), .34, ('gpa', 'rpr', 'gpa')[i % 3], .22, .05)
    obst(x0, y0, 1.95)
def poste(x, y, z, rz):   # le gros poste à cassettes, gris, deux haut-parleurs, la poignée, l'antenne
    with loc(x, y, z, rz):
        bx(-.33, .33, -.085, .085, 0, .34, 'rar', .012, 9); bx(-.325, .325, -.094, -.080, .008, .332, 'rgr', .004, 9)
        for s in S2:
            with G.at(s*.215, -.094, .135, rx=pi/2): lathe(0, 0, 0, [(.098, -.004), (.098, .010), (.088, .014), (.084, .004), (.050, -.004), (.030, .004), (0, .010)], 'rno2', F3(28, 18, 10), L=9); lathe(0, 0, .004, [(.104, 0), (.104, .008), (.097, .010)], 'rar', F3(28, 18, 10), L=9, ferme=False)
        bx(-.095, .095, -.104, -.092, .045, .175, 'rno2', .004, 9); bx(-.080, .080, -.107, -.103, .075, .160, 'rvi', .002, 9); [boule(s*.030, -.108, .115, .013, 'rar', (1, .3, 1), 10, 6) for s in S2]; [bx(-.092+i*.031, -.066+i*.031, -.112, -.098, .020, .038, 'rar', .002, 9) for i in range(6)]
        bx(-.31, .31, -.100, -.093, .255, .300, 'rvi', .002, 9); bx(.05, .056, -.103, -.099, .257, .298, 'gro', .0005, 9); [bx(-.30+i*.03, -.298+i*.03, -.102, -.099, .262, .262+(.010 if i % 5 else .018), 'rpl', .0002, 9) for i in range(21)]
        for i, a in enumerate((-.29, -.24, .24, .29)):
            with G.at(a, -.094, .238, rx=pi/2): lathe(0, 0, 0, [(.017, 0), (.016, .018), (0, .019)], 'rar', F3(12, 8, 6), L=9)
        tube([(-.29, 0, .33), (-.29, -.01, .405), (.29, -.01, .405), (.29, 0, .33)], .013, 'rno2', F3(8, 6, 4), L=9); tube([(.26, .06, .33), (.44, .07, .80)], [.004, .002], 'rar', 5, L=9); boule(.44, .07, .80, .006, 'rar', (1, 1, 1), 6, 4)
# la chaîne hi-fi de la salle de judo (dojo.py), la même, descendue là on ne sait comment
for n, c in (('org', '#e2802a'), ('blu', '#2c56a8'), ('gris', '#8d9093'), ('gom', '#2a2c30'), ('cot', '#d8d3c2'), ('alu', '#a9adb0'), ('jau', '#ecc62a'), ('ecn', '#14201a'), ('lcd', '#7ef0a0'), ('pav_', '#3a332c'), ('foc', '#4a2c18'), ('enc', '#14110f'), ('sce', '#c02a20')): mat(n, c, refl=.1)
def lettres(*a, **k): pass
def lathe_t(p, d, prof, m, seg=None):
    if len(prof) > 4 and prof[0][0] > .02: seg = F3(30, 18, 10)
    with G.at(*p, rx=pi/2): lathe(0, 0, 0, prof, m, seg or F3(16, 10, 6), L=9)
def lz(x0, x1, y0, y1, z0, z1, m, b=.004): bx(x0, x1, y0, y1, z0, z1, m, min(b, .3*min(x1-x0, y1-y0, z1-z0)), 9)
exec('\n'.join(l for l in open(ICI1+'/dojo.py').read().split('def balance():')[0].split('def appareil(')[1].join(['def appareil(', '']).split('\n')))
def bidon(x, y, feu, rz=0):   # un bidon de deux cents litres, rouillé, percé
    z = sol(x, y); lathe(x, y, z, [(.285, 0), (.295, .012), (.288, .03), (.288, .27), (.302, .29), (.288, .31), (.288, .57), (.302, .59), (.288, .61), (.288, .85), (.300, .865), (.300, .88), (.276, .88), (.274, .60 if feu else .84), (0, .58 if feu else .84)], 'rro3' if feu else 'rfe', F3(40, 24, 12), L=9)
    if feu: [boule(x+.20*math.sqrt(RG.random())*math.cos(a), y+.20*math.sqrt(RG.random())*math.sin(a), z+.61, .045, ('rbr', 'rno')[i % 2], (1, 1, .7), 7, 5) for i, a in enumerate(RG.uniform(0, 6.28, F3(22, 12, 6)))]; [tube([(x+.10*math.cos(a), y+.10*math.sin(a), z+.55), (x+.31*math.cos(a), y+.31*math.sin(a), z+1.02)], .022, 'rb2', 6, L=9) for a in (.4, 2.3, 4.1)]
    obst(x, y, .42)
def mobile():   # l'attrape-rêves géant : bois flotté, cordes, os, étoiles de mer, plumes, rubans ; pivot : la corde du haut
    lisr([(0, 0, 3.4), (.01, 0, 2.2), (0, 0, 1.55)], .010, 'gco', 6, 4); lisr([(-.62, .02, 1.50), (-.2, -.03, 1.60), (.25, .03, 1.55), (.70, 0, 1.66)], [.018, .028, .026, .012], 'rbo', F3(9, 6, 5), F3(8, 5, 2)); lisr([(-.05, -.40, 1.38), (.02, 0, 1.52), (.05, .42, 1.34)], [.012, .022, .010], 'ros', F3(8, 6, 4), F3(6, 4, 2))
    def fil(x, y, z0, l): lisr([(x, y, z0), (x+.01, y, z0-l/2), (x, y, z0-l)], .0025, 'gco', 4, 2); return z0-l
    def osx(x, y, z, l, a):
        c, s = math.cos(a)*l/2, math.sin(a)*l/2; lisr([(x-c, y, z-s), (x, y+.01, z), (x+c, y, z+s)], [.013, .009, .013], 'ros', F3(7, 5, 4), 3); [boule(x+e*c+.008*q, y, z+e*s, .017, 'ros', (1, 1, 1), 7, 5) for e in S2 for q in S2]
    def etoile(x, y, z, r, a):
        for k in range(5): b = a+k*2*pi/5; lisr([(x, y, z), (x+r*.55*math.cos(b), y-.01, z+r*.55*math.sin(b)), (x+r*math.cos(b), y, z+r*math.sin(b))], [.024, .017, .005], 'rpr' if r > .09 else 'ros', F3(7, 5, 4), 3)
    def plume(x, y, z, l, m): lisr([(x, y, z), (x+.01, y, z-l)], [.003, .001], 'rpl', 4, 1); n = F3(12, 8, 4); nappe([[(x+w*.030*math.sin(pi*min(1, .12+t*.9))+.01*t, y+.006*abs(w), z-.02-t*l) for w in (-1, 0, 1)] for t in np.linspace(0, 1, n)], m, L=9, double=True)
    def anneau(x, y, z, r):
        tube([(x+r*math.cos(t), y+.004*math.sin(9*t), z+r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(33, 21, 13))], .009, 'rb2', F3(7, 5, 4), L=9); A_ = np.arange(9)*2*pi/9
        for k, (p, q) in enumerate(((1., .70), (.70, .42), (.42, .16))): [tube([(x+r*p*math.cos(a+k*.35), y, z+r*p*math.sin(a+k*.35)), (x+r*q*math.cos(a+d), y, z+r*q*math.sin(a+d))], .0016, 'gco', 4, L=9) for a in A_ for d in (k*.35-.35, k*.35+.35)]
        boule(x, y, z, .013, 'rtu', (1, 1, 1), 8, 6); [plume(x+r*math.cos(a), y, z+r*math.sin(a)-.10, RG.uniform(.14, .22), m) for a, m in ((-2.2, 'rpl'), (-1.57, 'rpr'), (-.95, 'rpl'))]
    osx(-.48, 0, fil(-.48, 0, 1.51, .22), .26, .3); osx(-.34, .02, fil(-.34, .02, 1.55, .52), .22, -.4); etoile(-.56, -.02, fil(-.56, -.02, 1.5, .75), .12, .4); anneau(-.12, -.02, fil(-.12, -.02, 1.58, .40)-.16, .16); etoile(.30, 0, fil(.30, 0, 1.55, .30), .13, 1.); osx(.46, .01, fil(.46, .01, 1.6, .62), .28, .8); osx(.16, .03, fil(.16, .03, 1.56, .95), .20, .1); anneau(.60, .03, fil(.60, .03, 1.64, .28)-.10, .10); etoile(-.05, -.36, fil(-.05, -.36, 1.40, .45), .08, .2); etoile(.05, .38, fil(.05, .38, 1.35, .5), .085, .9)
    [plume(x, y, z, l, m) for x, y, z, l, m in ((-.30, 0, 1.50, .30, 'rpl'), (.02, .10, 1.44, .34, 'rno2'), (.40, -.02, 1.5, .28, 'rpr'), (.68, 0, 1.6, .36, 'rpl'), (-.6, .02, 1.46, .28, 'rno2'))]
    for x, l, m in ((-.42, .95, 'rve'), (.22, 1.25, 'rtc'), (.52, .85, 'rpr'), (.08, .8, 'rtu')): nappe([[(x+w*.016+.03*math.sin(t*7+x*9), .02*math.cos(t*6)+w*.006, 1.56-t*l) for w in (-1, 1)] for t in np.linspace(0, 1, F3(16, 9, 5))], m, L=9, double=True)
def branche(x, y, z, h, g=1, m='rb2'):   # une grande branche morte, dressée
    R = np.random.default_rng(g); lisr([(x, y, z), (x+.05, y+.02, z+h*.35), (x-.04, y+.04, z+h*.7), (x+.08, y, z+h)], [.045, .036, .024, .008], m, F3(9, 6, 4), F3(8, 5, 2))
    for i in range(F3(13, 9, 5)): q = R.uniform(.3, .95); a = R.uniform(0, 6.28); l = h*.36*(1.25-q)*R.uniform(.7, 1.3); c, s = math.cos(a), math.sin(a); x0, z0 = x+.03*math.sin(q*6), z+h*q; lisr([(x0, y, z0), (x0+c*l*.5, y+s*l*.5, z0+l*.22), (x0+c*l*.8+.03, y+s*l*.8, z0+l*.55), (x0+c*l, y+s*l, z0+l*.6)], [.016, .011, .007, .002], m, F3(6, 5, 4), F3(5, 3, 1)); [lisr([(x0+c*l*u, y+s*l*u, z0+l*u*.55), (x0+c*l*u+.09*math.cos(a+w), y+s*l*u+.09*math.sin(a+w), z0+l*u*.55+.10)], [.005, .0015], m, 4, 1) for u, w in ((.5, 1), (.75, -1.2))]
def facade():   # un morceau de la façade du grand hôtel, tombé de travers contre la roche : fenêtres noires, corniche, pilastres ; la face vers -y
    W, H = 5.4, 4.3; pl = lambda x0, x1, z0, z1, y0=0, y1=.24, m='rst', b=.01: bx(x0, x1, y0, y1, z0, z1, m, b, 9)
    xs = [-2.7, -1.95, -1.05, -.45, .45, 1.05, 1.95, 2.7]; zs = [0, .45, 1.75, 2.35, 3.65, 4.3]
    for i in range(7):
        for j in range(5):
            if i in (1, 3, 5) and j in (1, 3): continue
            if (i, j) in ((0, 4), (6, 4), (6, 3)): continue
            pl(xs[i], xs[i+1], zs[j], zs[j+1], m=('rst', 'rs2')[(i*3+j) % 2] if j in (0,) else 'rst', b=.004)
    for a in (-1.5, 0, 1.5):
        for z0 in (.45, 1.75+.60):
            w = .45; pl(a-w-.10, a-w, z0-.04, z0+1.34, -.05, .1, 'rcr'); pl(a+w, a+w+.10, z0-.04, z0+1.34, -.05, .1, 'rcr'); pl(a-w-.16, a+w+.16, z0+1.30, z0+1.42, -.10, .1, 'rcr'); pl(a-w-.14, a+w+.14, z0-.12, z0-.02, -.12, .1, 'rcr'); pl(a-w, a+w, z0, z0+1.30, .17, .19, 'rvi', .001)
            for x in (a-.02, ): pl(x, x+.04, z0, z0+1.3, .08, .13, 'rbo', .003)
            for z in (z0+.42, z0+.86): pl(a-w, a+w, z, z+.035, .09, .125, 'rbo', .003)
            nappe([[(a+q*.24, -.10, z0+1.42), (a+q*.24*.2, -.10, z0+1.42+.20*(1-abs(q)))] for q in np.linspace(-1, 1, 7)], 'rcr', L=9, double=True)
    for x in (-2.35, -.75, .75, 2.35): nappe([[(x+.13*math.cos(t), -.10*math.sin(t)-.01, z) for t in np.linspace(0, pi, F3(17, 11, 6))] for z in (.20, 3.70)], 'rcr', L=9, vers=(0, -1, 0)); pl(x-.18, x+.18, .02, .20, -.15, .05, 'rcr'); pl(x-.19, x+.19, 3.70, 3.86, -.16, .05, 'rcr')
    moulure(-2.75, 2.1, [(0, 3.86), (.10, 3.88), (.12, 3.98), (.22, 4.04), (.30, 4.14), (.30, 4.22), (0, 4.24)], 'rcr', L=.4)
def colonne(l, r=.24): lathe(0, 0, 0, [(r*1.35, 0), (r*1.35, .10), (r*1.15, .13), (r*1.22, .19), (r*1.02, .24)]+[(r*(1-.12*t), .24+(l-.24)*t) for t in (0, .3, .6, .9, 1.)], 'rcr', F3(40, 24, 12), L=9, can=16)
def coussin(x0, x1, y0, y1, z0, z1, m, e=.36):
    n, k = F3(28, 18, 10), F3(11, 8, 5); f = lambda c: math.copysign(abs(c)**e, c); cx, cy, cz = (x0+x1)/2, (y0+y1)/2, (z0+z1)/2; nappe([[(cx+(x1-x0)/2*f(math.cos(b))*f(math.cos(a)), cy+(y1-y0)/2*f(math.cos(b))*f(math.sin(a)), cz+(z1-z0)/2*f(math.sin(b))) for a in np.arange(n)*2*pi/n] for b in np.linspace(-pi/2+.02, pi/2-.02, k)], m, ferme=True, L=9, vers='dehors')
def canape(l=1.9, m='rve'):   # le velours râpé, le bois doré ; face vers -y
    [lathe(x, y, 0, [(.035, 0), (.045, .05), (.025, .14)], 'rl2', F3(10, 7, 5), L=9) for x in (-l/2+.10, l/2-.10) for y in (-.34, .32)]; bx(-l/2, l/2, -.38, .38, .13, .26, 'rbo', .02, 9); n = max(1, round(l/.62)); [coussin(-l/2+.13+i*(l-.26)/n, -l/2+.13+(i+1)*(l-.26)/n, -.40, .24, .25, .46, m) for i in range(n)]; [coussin(-l/2+.13+i*(l-.26)/n, -l/2+.13+(i+1)*(l-.26)/n, .16, .40, .40, .95, m) for i in range(n)]
    for s in S2: coussin(*sorted((s*l/2, s*(l/2-.19))), -.40, .36, .22, .66, m); 
    lisr([(-l/2+.05, .30, .84), (-l/4, .30, 1.0), (0, .30, 1.08), (l/4, .30, 1.0), (l/2-.05, .30, .84)], [.03, .035, .05, .035, .03], 'ror', F3(9, 6, 4), F3(8, 5, 3))
def tapis(x, y, rz, w, l, c=('rta', 'rtb', 'rtc')):   # un vieux tapis d'Orient : bordures, médaillons, franges
    with loc(x, y, 0, rz):
        def pz(u, v): c_, s_ = math.cos(rz), math.sin(rz); return .062+.030*nz(x+u*c_-v*s_, y+u*s_+v*c_, 0, .7)
        def rect(a, b, e, m): nx, ny = F3(18, 11, 5), F3(26, 16, 7); nappe([[(u, v, pz(u, v)+e) for u in np.linspace(-a, a, nx)] for v in np.linspace(-b, b, ny)], m, L=9, vers=(0, 0, 1))
        def los(u, v, r, e, m): G.add([(u-r, v, pz(u, v)+e), (u, v-r*1.3, pz(u, v)+e), (u+r, v, pz(u, v)+e), (u, v+r*1.3, pz(u, v)+e)], [np.array([[0, 1, 2, 3]])], m, L=9)
        rect(w/2, l/2, 0, c[0]); rect(w/2-.08, l/2-.08, .003, c[1]); rect(w/2-.20, l/2-.20, .006, c[2]); rect(w/2-.24, l/2-.24, .009, c[0])
        for i, v in enumerate(np.linspace(-l/2+.55, l/2-.55, 3)): los(0, v, .34, .014, c[1]); los(0, v, .24, .018, c[2]); los(0, v, .13, .022, c[0])
        for s in S2: [los(s*(w/2-.14), v, .045, .009, c[2]) for v in np.linspace(-l/2+.16, l/2-.16, F3(17, 13, 7))]; [los(u, s*(l/2-.14), .045, .009, c[2]) for u in np.linspace(-w/2+.16, w/2-.16, F3(9, 7, 4))]; [tube([(u, s*l/2, pz(u, s*l/2)+.004), (u+RG.uniform(-.015, .015), s*(l/2+.07), pz(u, s*l/2)-.012)], .004, 'rcr', 4, L=9) for u in np.linspace(-w/2, w/2, F3(34, 18, 0) or 1)]
def lit():   # le lit à colonnes, ses voiles rouges, ses coussins ; la tête vers -x
    for x in (-1.0, 1.0):
        for y in (-.72, .72): lathe(x, y, 0, [(.05, 0), (.06, .08), (.035, .14), (.050, .34), (.030, .42)]+[(.030-.006*t, .42+1.55*t) for t in (0, .5, 1)]+[(.055, 2.02), (.03, 2.08), (0, 2.14)], 'rb2', F3(12, 8, 5), L=9)
    for a, b in (((-1, -.72), (1, -.72)), ((1, -.72), (1, .72)), ((1, .72), (-1, .72)), ((-1, .72), (-1, -.72))): tube([(*a, 1.98), (*b, 1.98)], .020, 'rb2', 6, L=9)
    bx(-1.0, 1.0, -.70, .70, .22, .34, 'rbo', .01, 9); coussin(-.97, .97, -.68, .68, .33, .56, 'rcr', .22); coussin(-.92, -.55, -.60, -.05, .53, .72, 'rve'); coussin(-.92, -.55, .05, .60, .53, .72, 'ror'); coussin(-.62, -.34, -.25, .30, .54, .70, 'rtu')
    nappe([[(x, y, (.575 if abs(y) < .70 else .575-(abs(y)-.70)*2.2)+.018*math.sin(x*11+y*3)+.012*math.sin(y*17)) for x in np.linspace(-.25, 1.02, F3(26, 15, 8))] for y in np.linspace(-.84, .84, F3(30, 18, 9))], 'rta', L=9, double=True, vers=(0, 0, 1))
    velours((-1.0, .74, 1.98), (1.0, .74, 1.98), .18, 'rve', 8, .05); velours((-1.02, -.74, 1.98), (-1.02, .74, 1.98), .18, 'rv2', 7, .05); velours((1.0, -.76, 1.98), (.15, -.76, 1.98), .16, 'rve', 4, .05, serre=1); velours((-1.0, -.76, 1.98), (-.3, -.76, 1.98), .16, 'rve', 4, .05, serre=1); velours((-1.02, -.77, 2.0), (1.02, -.77, 2.0), 1.70, 'rv2', 9, .03, creux=.06)
    for i in range(F3(30, 18, 0)): x = 1.03; y = -.70+i*1.4/29; [boule(x, y, 1.94-j*.075, .0085, ('ror', 'rpr', 'rtu')[(i+j) % 3], (1, 1, 1), 5, 4) for j in range(F3(int(9+4*math.sin(i)), 6, 0))]   # le rideau de perles
def miroir():   # le grand miroir baroque, brisé : le cadre de rocaille blanc, les éclats encore en place ; face vers -y, debout
    R = np.random.default_rng(4); n = F3(72, 42, 22); T_ = np.linspace(0, 2*pi, n, endpoint=False); f = lambda t, k: ((.62+k)*math.copysign(abs(math.cos(t))**.7, math.cos(t)), 1.02+(.86+k)*math.copysign(abs(math.sin(t))**.75, math.sin(t)))
    P = [[(f(t, k*(1+.35*math.sin(t*9)+.2*math.sin(t*17+1)))[0], y*(1+.5*math.sin(t*13)), f(t, k*(1+.35*math.sin(t*9)+.2*math.sin(t*17+1)))[1]) for t in T_] for k, y in ((-.03, -.01), (0, -.07), (.05, -.05), (.08, -.10), (.13, -.06), (.17, -.02), (.17, .05), (-.03, .05))]; nappe(P, 'rpl', ferme=True, L=9, double=True)
    for t in np.linspace(0, 2*pi, F3(22, 14, 8), endpoint=False)+.1:   # les rinceaux
        x, z = f(t, .13); a = t+R.uniform(-.4, .4); lisr([(x, -.06, z), (x+.09*math.cos(a), -.09, z+.09*math.sin(a)), (x+.13*math.cos(a+.9), -.08, z+.13*math.sin(a+.9)), (x+.08*math.cos(a+1.6), -.07, z+.10*math.sin(a+1.6))], [.030, .024, .015, .008], 'rpl', F3(7, 5, 4), F3(5, 3, 1))
    for i in range(3): a = (i-1)*.5+pi/2; feu = [(.10*math.cos(a)*k, -.10-.03*math.sin(k*2), 1.98+.13*k*math.sin(a)) for k in (0, .8, 1.6, 2.3)]; lisr(feu, [.06, .05, .03, .008], 'rpl', F3(8, 6, 4), 3)
    G.add([(x, .02, z) for x, z in [f(t, 0) for t in T_]], [np.arange(n)[None]], 'rbo', L=9)
    for _ in range(9): a = R.uniform(0, 2*pi); x0, z0 = f(a, -.01); x1, z1 = f(a+R.uniform(.25, .6), -.01); q = R.uniform(.35, .8); G.add([(x0, -.004, z0), (x1, -.004, z1), ((x0+x1)/2*q, -.004-.02*R.random(), 1.02+((z0+z1)/2-1.02)*q)], [np.array([[0, 1, 2]])], 'rar', L=9)
def lustre_tombe():   # le grand lustre de l'hôtel, tombé et resté là : deux couronnes de bras en volutes, les pampilles, la chaîne au sol
    lathe(0, 0, 0, [(.02, 0), (.10, .03), (.14, .10), (.07, .17), (.05, .24), (.12, .34), (.15, .44), (.08, .54), (.045, .62), (.07, .72), (.05, .82), (.03, 1.0), (.05, 1.06), (0, 1.10)], 'rla', F3(22, 14, 8), L=9)
    for q, R_, n, d in ((.36, .92, 10, 0), (.66, .55, 6, .3)):
        for a in np.arange(n)*2*pi/n+d:
            c, s_ = math.cos(a), math.sin(a); lisr([(.08*c, .08*s_, q), (R_*.35*c, R_*.35*s_, q-.20), (R_*.72*c, R_*.72*s_, q-.18), (R_*c, R_*s_, q+.04), (R_*.94*c, R_*.94*s_, q+.10)], [.024, .021, .018, .015, .010], 'rla', F3(9, 6, 4), F3(7, 4, 2)); lisr([(R_*.5*c, R_*.5*s_, q-.20), (R_*.60*c, R_*.60*s_, q-.06), (R_*.45*c, R_*.45*s_, q-.02), (R_*.42*c, R_*.42*s_, q-.10)], [.012, .010, .008, .005], 'ror', F3(6, 5, 4), F3(5, 3, 1))
            lathe(R_*c, R_*s_, q+.04, [(.012, 0), (.050, .015), (.056, .024), (.026, .028), (.022, .06), (.028, .07), (0, .07)], 'rla', F3(14, 8, 5), L=9); cire(R_*c, R_*s_, q+.105, RG.uniform(.16, .26), .017, coul=1); LOIN or [boule(R_*c*k, R_*s_*k, q+w, .013, 'rcr', (1, 1, 1.7), 6, 4) for k, w in ((1., -.03), (.72, -.24), (.5, -.26))]
    lisr([(0, 0, 1.08), (.10, .06, .9), (.45, .35, .55), (.7, .7, .05), (1.1, .8, .02), (1.3, 1.2, .02)], .014, 'rfe', 6, F3(6, 4, 2))
def pan_mur(w, h, g):   # un pan de l'hôtel, son plâtre et ses briques, cassé en haut ; face vers -y
    R = np.random.default_rng(g); n = F3(34, 20, 10); m = F3(26, 16, 8); ht = [h*(.93+.07*math.sin(i*.33+g))+R.uniform(-.05, .04) for i in range(n)]
    X = np.linspace(-w/2, w/2, n); nappe([[(x+(.05*nz(x, v*3, g, 2) if i in (0, n-1) else 0), -.02*nz(x, v*h, g, 1.4), ht[i]*v) for i, x in enumerate(X)] for v in np.linspace(0, 1, m)], 'rs2', L=9, vers=(0, -1, 0)); nappe([[(x, -.02*nz(x, h, g, 1.4)*(1-k)+.30*k, ht[i]) for i, x in enumerate(X)] for k in (0, 1)], 'rro', L=9, vers=(0, 0, 1)); [nappe([[(X[i], y, ht[i]*v) for y in (0, .30)] for v in (0, .5, 1)], 'rro', L=9, vers=(q, 0, 0)) for i, q in ((0, -1), (-1, 1))]
    moulure(-w/2+.02, w/2-.02, [(0, .10), (.05, .11), (.06, .22), (.03, .26), (0, .28)], 'rcr', L=.4); moulure(-w/2+.05, w/2-.3, [(0, h*.80), (.03, h*.805), (.04, h*.825), (0, h*.83)], 'rcr', L=.4)
AFF = [(-8.05, .75, .06, pi/2-.10, -.10), (1.75, 2.15, 1.62)]   # l'affiche : le pan (x, y, z, rz, rx), puis (largeur, hauteur, centre)
def tout_():
    grotte(); sols_g(); autel(); fontaine()
    # l'encadrement des deux passages
    for s in S2:
        y0, y1 = (s*11.65-.45, s*11.65+.45)
        for q in S2:
            z = -.1; j = 0
            while z < 1.98: h = RG.uniform(.28, .40); a, b = sorted((q*(.83+RG.uniform(-.02, .02)), q*RG.uniform(1.30, 1.62))); bx(a, b, y0, y1, z, min(2.0, z+h-.006), ('rst', 'rs2')[j % 2], .025, 9); z += h; j += 1
        bx(-1.66, 1.66, y0-.04, y1+.04, 1.94, 2.34, 'rst', .03, 9); [rocher(q*1.75, s*11.2, z, r, g=q*s+z) for q in S2 for z, r in ((.2, .62), (1.2, .5))]
    # le long des parois : des blocs tombés
    for i in range(F3(44, 34, 20)):
        t = RG.uniform(0, 6.28); r = rayon(t)-RG.uniform(.5, 1.3); x, y = r*math.cos(t), r*math.sin(t)
        if abs(x) < 2.2 and abs(y) > 8 or (x < -.8 and y > 5.5): continue
        rocher(x, y, .1, RG.uniform(.25, .75), (1, 1, RG.uniform(.6, 1.)), ('rro', 'rr2')[i % 2], i)
    for i in range(F3(120, 60, 16)): x, y = RG.uniform(-8.5, 8.5), RG.uniform(-10, 10); bord(x, y) > 1.2 and math.hypot(x-.6, y+.8) > 2.1 and rocher(x, y, sol(x, y)+.01, RG.uniform(.02, .07), m=('rst', 'rro')[i % 2], g=i, n=F3(8, 6, 5))
    # les rideaux du fond, à droite : la tringle dorée suit la roche
    pts = [(1.75, 10.15), (3.2, 9.85), (4.6, 9.15), (5.8, 8.1), (6.7, 6.9)]; lisr([(x, y, 3.02) for x, y in pts], .030, 'ror', F3(10, 7, 5), F3(8, 5, 3))
    for i, ((a, b), (c, d)) in enumerate(zip(pts, pts[1:])): velours((a, b, 3.0), (c, d, 3.0), .10, ('rve', 'rcr', 'rve', 'rv2')[i], 6, .08, serre=i in (1,)); velours((a, b-.10, 3.05), (c, d-.10, 3.05), 2.52, 'rv2' if i % 2 else 'rve', 5, .05, creux=.10)
    velours((-9.0, 4.6, 3.6), (-7.0, 7.4, 3.2), 1.9, 'rve', 6, .10, creux=.55); velours((-8.9, 4.4, 3.5), (-8.7, 4.9, 3.5), .5, 'rve', 3, .07)
    with loc(-7.75, 3.95, .0, pi/2-.55), G.at(0, 0, .02, rx=-.13): miroir()
    velours((-7.75, 4.35, 2.75), (-6.95, 5.35, 2.35), .55, 'rv2', 4, .07, creux=.12); velours((-8.2, 3.3, 2.6), (-7.3, 4.6, 2.62), 2.02, 'rve', 5, .05, creux=.22); cire(-7.1, 3.6, sol(-7.1, 3.6), .22, .03, coul=1); cire(-6.95, 3.8, sol(-6.95, 3.8), .12, .034, coul=1)
    a, b, c, d, e = AFF[0]
    with G.at(a, b, c, rz=d, rx=e): pan_mur(2.7, 2.95, 2)
    with G.at(-7.9, -2.35, -.05, rz=pi/2+.16, rx=-.07):   # une arche de l'hôtel, aveugle
        mur_arc(-1.15, 1.15, 0, 2.7, 0, .62, 1.55, 'rst', .30, n=(25, 13, 7)); archivolte(0, .62, 1.55, 0, [(0, 0), (0, .05), (.05, .07), (.12, .05), (.14, 0)], 'rcr', n=(25, 13, 7)); bx(-.75, .75, .24, .30, 0, 2.3, 'rno', .002, 9); bx(-.10, .10, -.11, .06, 2.10, 2.40, 'rcr', .02, 9); [lathe(x, .12, .02, [(.05, 0), (.05, .05), (.03, .08), (.065, .28), (.028, .46), (.05, .54), (.05, .60)], 'rcr', F3(14, 9, 6), L=9) for x in np.linspace(-.48, .48, 5)]; bx(-.62, .62, .04, .20, .60, .70, 'rcr', .01, 9)
    obst(-9.5, -3.6, -7.35, 2.2); obst(-7.7, 3.95, .75)
    # la dalle du poste, les bancs de pierre
    for x, y, w, d, h, a in ((-5.4, -2.0, 1.7, .8, .42, pi/2+.2), (-3.9, -3.3, 1.2, .6, .34, -.5), (4.0, -2.9, 1.3, .6, .36, .7)):
        with loc(x, y, 0, a): bx(-w/2, w/2, -d/2, d/2, h-.12, h, 'rst', .035, 9); [rocher(s*w*.32, 0, h*.35, h*.62, (1, .8, .75), 'rs2', x+s, F3(16, 10, 6)) for s in S2]
        obst(x, y, max(w, d)/2+.12)
    
    with loc(-5.4, -2.0, .42, pi/2+.2): hifi(); [cire(s*(.64+.07*i), -.22+.13*i, 0, .16-.04*i, .026, coul=1) for s in S2 for i in range(3)]
    with loc(-3.9, -3.3, .34, pi-.5): poste(0, .05, 0, 0); [cire(s*(.42+.07*i), -.12+.13*i, 0, .07+.05*i, .026, coul=1) for s in S2 for i in range(2)]
    [cire(4.2+i*.10, -2.75+.08*i, .36, .07+.05*(i % 2), .025, coul=1) for i in range(4)]
    with loc(-4.95, -1.72, .42, .9): [bx(-.055+i*.002, .055, -.035, .035, i*.017, .016+i*.017, ('rno2', 'rar', 'gro')[i], .002, 9) for i in range(3)]   # les cassettes
    bidon(6.4, -4.2, 1); bidon(7.2, -3.3, 0); bidon(6.7, 4.9, 1); bidon(-7.6, -3.9, 1)
    with loc(-3.4, 2.4, .02): branche(0, 0, -.05, 2.5, 3); [rocher(.22*math.cos(a), .22*math.sin(a), .06, .16, g=a) for a in (0, 1.6, 3.1, 4.7)]
    obst(-3.4, 2.4, .45); branche(-7.9, 2.9, 0, 3.0, 8); branche(7.7, -6.2, 0, 2.7, 5, 'ros')
    with G.at(8.55, .6, -.25, rz=-pi/2-.10, rx=-.13, ry=.09): facade()
    obst(7.6, -2.4, 11, 3.6)
    with G.at(2.6, 5.9, .02, rz=.3, rx=.06, ry=-.05): lustre_tombe()
    obst(2.6, 5.9, 1.12)
    for i in range(F3(70, 40, 14)):   # le bois flotté, les éclats de plâtre
        t = RG.uniform(0, 6.28); q = rayon(t)*RG.uniform(.28, .86); x, y = q*math.cos(t), q*math.sin(t)
        if abs(x) < 1.0 and abs(y) > 3 or math.hypot(x-.6, y+.8) < 2.1: continue
        b = RG.uniform(0, 3.14); l = RG.uniform(.12, .5); c, d = l/2*math.cos(b), l/2*math.sin(b); z = sol(x, y)+.012
        if i % 5 < 3: lisr([(x-c, y-d, z), (x+.03, y-.02, z+.025), (x+c, y+d, z)], [.010, .016, .005], ('ros', 'rb2', 'rbo')[i % 3], F3(6, 5, 4), 2)
        else: rocher(x, y, z, RG.uniform(.05, .13), (1.2, .8, .4), 'rcr', i, F3(9, 7, 5))
    with loc(5.3, 1.6, 0, -pi/2+.15): canape()
    obst(5.3, 1.6, 1.05); 
    with loc(3.9, 4.6, 0, -.55): canape(.86, 'rtb')
    obst(3.9, 4.6, .62)
    with loc(-2.7, 4.7, 0, 2.5): canape(.86, 'rve')
    obst(-2.7, 4.7, .62); tapis(3.6, 1.7, .15, 2.0, 3.0); tapis(-1.1, 5.1, 1.45, 1.9, 2.9, ('rta', 'rno2', 'rcr')); tapis(-5.4, -4.6, .5, 1.8, 2.7, ('rtb', 'rta', 'rtc'))
    with loc(-6.0, -6.5, 0, .62): lit()
    obst(-6.0, -6.5, 1.45)
    with G.at(3.2, -7.6, .27, rz=.5, ry=pi/2): colonne(2.6)
    obst(4.3, -7.0, 1.0); obst(3.4, -7.5, .6)
    with G.at(6.1, -7.3, -.08, rx=.08): colonne(1.7, .27)
    obst(6.1, -7.3, .5)
    for x, y, h, e in ((-2.35, 6.05, 1.65, [(1.05, .34, 6), (1.42, .22, 5)]), (-3.6, -5.2, 1.35, [(1.05, .30, 6)]), (3.0, -5.0, 1.45, [(.95, .34, 7), (1.25, .20, 5)]), (5.9, 3.2, 1.3, [(1.0, .26, 5)]), (-6.9, .6, 1.25, [(.95, .26, 5)]), (-1.75, -9.6, 1.5, [(1.1, .28, 5)]), (1.8, -9.5, 1.4, [(1.05, .26, 5)])): candelabre(x, y, sol(x, y), h, e, 'rla', RG.uniform(0, 1)); obst(x, y, .34)
    # des bougies par terre, par petits groupes, dans la cire
    for x, y, n in ((-1.2, 6.0, 5), (1.3, 5.9, 5), (-7.9, -.6, 6), (-7.7, 1.9, 5), (-4.6, 4.5, 5), (4.9, -5.7, 5), (-1.9, -6.6, 4), (2.2, 8.7, 6), (6.9, 2.4, 0), (4.4, 6.7, 5)):
        flaque(x, y, sol(x, y), .20) if n else 0
        for _ in range(n): a = RG.uniform(0, 6.28); r = RG.uniform(.02, .20); u, v = x+r*math.cos(a), y+r*math.sin(a); cire(u, v, sol(u, v), RG.choice([.06, .10, .16, .22]), RG.uniform(.022, .038), coul=1)
        n and obst(x, y, .26)
    # la caisse aux radios, les piles de vieux disques, les revues, les cordes et les racines qui pendent
    with loc(-6.95, -2.5, 0, 1.4): bx(-.45, .45, -.25, .25, 0, .42, 'rbo', .01, 9); bx(-.30, .05, -.12, .10, .42, .64, 'rb2', .01, 9); bx(-.27, -.02, -.128, -.12, .47, .60, 'rcr', .003, 9); [boule(.02, -.125, .50+i*.06, .014, 'ror', (1, .5, 1), 8, 5) for i in range(2)]; bx(.12, .40, -.10, .10, .42, .56, 'gro', .012, 9)
    obst(-6.95, -2.5, .55)
    with loc(-4.6, -1.0, 0, .3): [bx(-.16+RG.uniform(-.01, .01), .155, -.16, .155, i*.006, .0055+i*.006, ('rno2', 'rcr', 'rpr', 'rtb', 'rar')[i % 5], .0008, 9) for i in range(F3(26, 14, 6))]
    for x, y, n in ((-4.4, -4.2, 5), (2.9, 2.9, 5), (-6.4, -.6, 6), (4.9, -3.9, 5), (-1.4, 3.6, 4), (5.0, 5.8, 5), (-2.4, -7.6, 4)): dechets(x, y, sol(x, y), n); [papier(x+RG.uniform(-.5, .5), y+RG.uniform(-.5, .5), sol(x, y)+.01, ('gpa', 'rpr', 'rcr')[int(RG.random()*3)], .26, .015) for _ in range(3)]
    for i in range(F3(26, 16, 7)): t = RG.uniform(0, 6.28); r = rayon(t)*RG.uniform(.35, .72); x, y = r*math.cos(t), r*math.sin(t); z = 6.3*math.sqrt(max(.05, 1-(r/rayon(t))**2))+.9; l = RG.uniform(.8, 2.6); lisr([(x, y, z), (x+.08, y+.03, z-l*.5), (x-.05, y, z-l)], [.018, .012, .004], ('rb2', 'gco')[i % 3 == 0], F3(6, 5, 4), F3(6, 4, 2))
    return
def ciel(): G.add([(-6.6, 3.2, 8.4), (-1.2, 3.2, 8.4), (-1.2, 10.8, 8.4), (-6.6, 10.8, 8.4)], [np.array([[3, 2, 1, 0]])], 'rbl', L=9)
if __name__ == '__main__':
    t1 = time.time(); sculpt.FIN = 1.; LOIN = False; G.objet('r_g'); nz_ = nz; tout_(); vider(); G.objet('r_mob'); mobile(); G.objet('lum_r'); ciel()
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]; NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, 'flammes', len(FL), len(MAT), round(time.time()-t1), 's', flush=True); json.dump(dict(aff=AFF, f=[[round(float(v), 3) for v in q] for q in FL], o=OB_), open(OUT+'/repaire.json', 'w'), separators=(',', ':'))
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/repaire.pkl'; im = {n: i for i, n in enumerate(MAT)}
    if MOB: A_ = pickle.load(open(TMP, 'rb')); [copier(D0[q], A_[q]) for q in NOMS if q != 'lum_r']
    else:
        gr = {}
        for x, y, z, e in FL: gr.setdefault((round(x/1.1), round(y/1.1), round(z/.8)), []).append((x, y, z, e))
        FEU = [(6.4, -4.2), (6.7, 4.9), (-7.6, -3.9)]; P_ = []
        for quoi in range(3):
            scene(); fond((1, 1, 1), 0); o, D = poser('r_g'); D0['r_g'] = D if quoi == 0 else D0['r_g']
            if quoi == 0: [lampe(tuple(np.mean(np.array(q)[:, :3], 0)+[0, 0, .06]), 5.2*sum(v[3] for v in q), (1, 1, 1), .10) for q in gr.values()]
            elif quoi == 1: surface((-4.4, 7.6, 7.6), (-3.2, 4.6, 0), 1.6, 3.0, 1500, (1, 1, 1)); surface((-6.4, -1.0, 5.6), (-4.6, .6, 0), .6, .6, 160, (1, 1, 1))
            else: [lampe((x, y, 1.35), 150, (1, 1, 1), .22) for x, y in FEU]
            c_ = bpy.context.scene.cycles; c_.max_bounces = 5; c_.diffuse_bounces = 4; c = cuire(o, SPP); print(quoi, 'cuit', round(time.time()-t1), 's', flush=True)
            if quoi: D['enf'] = D0['r_g'].get('enf', None) if D0['r_g'].get('enf', None) is not None else D.pop('enf', None)
            c = remplir(D, c) if D.get('enf', 0) is not None else c; J = lisse(D, c, r=.06).mean(1); print(np.percentile(J, [2, 25, 50, 75, 98]).round(4)); P_.append(2.5*(1-np.exp(-J*.8))+.002)
        D0['r_g']['J'] = np.stack(P_, 1); scene(); fond((1, 1, 1), 1.); o, D = poser('r_mob'); c = cuire(o, SPP); D['J'] = np.repeat(np.clip(c.mean(1, keepdims=True), .04, 1.1), 3, 1); D0['r_mob'] = D; [d.setdefault('L', np.zeros((len(d['V']), 3))) for d in D0.values()]; pickle.dump({k: {a: b for a, b in v.items() if a != 'enf'} for k, v in D0.items()}, open(TMP, 'wb'))
    for n, D in D0.items():
        L_ = np.zeros((len(D['V']), 3))
        for m, q in (('rro', 1.), ('rr2', 1.), ('rso', .64), ('rst', .16), ('rs2', .16), ('rcr', .16), ('rma', .16), ('rm2', .16), ('rla', .45), ('rl2', .45), ('ror', .45), ('rci', .30), ('rc2', .30), ('rve', .08), ('rv2', .08), ('rta', .08), ('rtb', .08), ('rtc', .08)):
            if m in im: L_[D['M'] == im[m]] = q
        D['L'] = L_
    D0['lum_r']['J'] = np.ones((len(D0['lum_r']['V']), 3)); D = D0.pop('r_g')
    def part(D, k): T = D['T'][k]; u, inv = np.unique(T, return_inverse=True); return {a: (inv.reshape(-1, 3) if a == 'T' else b[u] if hasattr(b, '__len__') and len(b) == len(D['V']) else b) for a, b in D.items() if a != 'enf'}
    c = D['V'][D['T']].mean(1); k = (c[:, 0] > 0)*1+(c[:, 1] > 0)*2; D0.update({f'r{i}': part(D, k == i) for i in range(4)}); f = f"{OUT}/repaire{'-l' if MOB else ''}.bin"; ecrire(f, D0, {'dedans': 1}); print({n: len(d['T']) for n, d in D0.items()}, f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t1), 's')

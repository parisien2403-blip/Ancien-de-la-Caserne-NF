# Victor : le corps et la tête dans la glaise, puis les plumes, une à une ; les ailes repliées (AF) et les ailes ouvertes (V1, V2, V3), la queue, les pattes roses
EPS = .008; EL = .030
os_('H', None, (0, .160, -.010), (0, .130, -.075), (0, .165, .010), .062); os_('C', 'H', (0, .185, .035), (0, .185, .040), (0, .195, .050), .066); os_('N', 'C', (0, .232, .052), (0, .235, .054), (0, .275, .056), .046); os_('N2', 'N', (0, .278, .056), (0, .282, .056), (0, .298, .058), .038); os_('T', 'N2', (0, .306, .058), (0, .325, .064), (0, .322, .100), .030)
os_('J', 'T', (0, .3150, .096)); os_('Q', 'H', (0, .118, -.095)); OEIL = A3(.0230, .3345, .0820)
for s, c in ((1, 'g'), (-1, 'd')): os_('L1'+c, 'H', (s*.034, .100, -.005)); os_('L2'+c, 'L1'+c, (s*.036, .060, -.016)); os_('L3'+c, 'L2'+c, (s*.038, .012, .002)); os_('AF'+c, 'H', (s*.062, .205, .030)); os_('V1'+c, 'H', (s*.050, .212, .030)); os_('V2'+c, 'V1'+c, (s*.150, .218, -.014)); os_('V3'+c, 'V2'+c, (s*.248, .221, .036))
os_('PG', 'T', OEIL); os_('PD', 'T', OEIL*[-1, 1, 1])
PAS = fi(.0024, .0036); g = Glaise((-.11, .05, -.15), (.11, .375, .15), PAS); e, c = g.ell, g.cone
c((0, .128, -.082), (0, .172, .020), .042, .074, .04); e((0, .182, .040), (.073, .078, .070), .04); c((0, .215, .050), (0, .292, .056), .058, .034, .04); e((0, .326, .064), (.0335, .0330, .0385), .015); [e((s*.034, .108, -.004), (.024, .032, .028), .02) for s in S2]
NOIR, CIRE, PATTE = A3(.22, .20, .21), A3(.93, .91, .90), A3(.86, .36, .34)
def coiffe(P): D = np.tile(A3(0, -.40, -.92), (len(P), 1)); av = li(-.01, .05, P[:, 2])*(P[:, 1] < .30); D = mel(D, A3(0, -1, -.10), av); h = P-A3(0, .322, .112); h /= np.linalg.norm(h, axis=1, keepdims=True)+1e-9; t = li(.292, .312, P[:, 1]); return mel(D, h, t)
def plumage(P):   # la couleur, et ce qui chatoie
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; b = bru(P*60)-.5; C = np.tile(A3(.60, .635, .69), (len(P), 1)); C = mel(C, A3(.50, .52, .58), li(-.01, .05, z)*li(.13, .17, y)); C = mel(C, A3(.70, .73, .77), li(.13, .10, y)); C = mel(C, A3(.88, .89, .91), li(-.055, -.080, z)*(y > .13)); co = li(.218, .232, y+b*.02)*li(.306, .296, y+b*.01); C = mel(C, A3(.36, .41, .49), li(.296, .306, y)); C = mel(C, np.stack([.10+0*y, .20+0*y, li(.285, .222, y+b*.03)*.55], 1), co); return np.clip(C*(1+b[:, None]*.16), 0, 1), co
V, F = g.peau(2); V, F = reduire(V, F, fi(9000, 3200)); N = normales(V, F); C, co = plumage(V); BASE = [o[0] for o in OS if o[0] in ('H', 'C', 'N', 'N2', 'T')]; oe = np.min([np.linalg.norm(V-OEIL*[s, 1, 1], axis=1) for s in S2], 0); C = mel(C*.86, A3(.55, .40, .38), li(.0165, .0135, oe)); met(V, F, C, .015, np.where(co > .5, 7, 6), poids(V, BASE), tang(N, coiffe(V)))
PQ = []   # les plumes : (racine, sens, normale, longueur, demi-largeur, couleurs, genre, poids)
def plume(p, d, n, l, w, col, k, W, lev=.10, nj=5, ni=5, cou=0., po=3.):
    d = d/np.linalg.norm(d); n = n-(n @ d)*d; n /= np.linalg.norm(n); t_ = np.cross(n, d); Vq, Cq, Lq, Nq = [], [], [], []
    for j in range(nj):
        t = j/(nj-1); la = w*(.35+t*2.6 if t < .25 else max(.10, 1-((t-.25)/.75)**po)**.5)
        for i in range(ni): v = i/(ni-1)*2-1; Vq.append(p+d*l*t*(1-.10*v*v*t)+t_*(la*v+cou*t*t*l)+n*(l*lev*(t-.45*t*t)-la*.26*v*v)); Lq.append(EL*(.5+.5*v)); Nq.append(n+t_*v*.32+d*(.10 if t < .8 else .22)); Cq.append(col(t) if callable(col) else col)
    Nq = np.array(Nq); Nq /= np.linalg.norm(Nq, axis=1, keepdims=True); m = nj*ni; F_ = [(j*ni+i, j*ni+i+1, (j+1)*ni+i+1, (j+1)*ni+i) for j in range(nj-1) for i in range(ni-1)]; met(np.array(Vq), F_, np.array(Cq), np.array(Lq), k, np.tile(W, (m, 1)), np.tile(d, (m, 1)), Nq)
VB, FB = g.peau(2); NB = normales(VB, FB); DB = tang(NB, coiffe(VB)); CB, cB = plumage(VB); WB = poids(VB, BASE); pris = np.zeros((0, 3)); prr = np.zeros(0)
for i in R.permutation(len(VB)):
    p = VB[i]; y, z, x = p[1], p[2], abs(p[0]); tete = y > .300
    if tete and (z > .094 or min(np.linalg.norm(p-OEIL*[s, 1, 1]) for s in S2) < .0175): continue
    if y < .30 and .135 < y < .21 and x > .055 and z < .005: continue   # (sous l'aile repliée)
    ta = (.0062 if tete else .0100 if y > .215 else .0160)*fi(1, 1.55)
    if len(pris) and (np.linalg.norm(pris-p, axis=1) < .62*ta).any(): continue
    pris = np.vstack([pris, p]); prr = np.append(prr, ta); cl = CB[i]*R.uniform(.92, 1.08); plume(p+NB[i]*.0006, DB[i]+R.normal(0, .06, 3), NB[i], ta*(1.75 if not tete else 1.9), ta*.62, (lambda t, cl=cl: np.clip(cl*(.84+.26*t), 0, 1)), 7 if cB[i] > .5 else 6, WB[i], .13, 4, 4)
print(len(pris), 'plumes de couverture', flush=True)
# la queue
for i in range(12): f = (i-5.5)/5.5; plume(A3(f*.016, .124-.004*abs(f), -.095), A3(f*.20, -.20, -1), A3(f*.25, 1, -.15), .150-.012*f*f, .0165, (lambda t: A3(.50, .53, .59)*(1 if t < .74 else .42)+(A3(.05, .05, .05) if t > .92 else 0)), 6, un(1, 'Q')[0], .02, 7, 5, 0, 6)
for i in range(16): f = (i % 8-3.5)/3.5; u = i//8; plume(A3(f*.026, .148-.012*u-.010*f*f, -.080-.018*u), A3(f*.18, -.42, -1), A3(f*.5, 1, -.2), .048, .013, A3(.86, .87, .90), 6, un(1, 'H')[0]*.5+un(1, 'Q')[0]*.5, .08, 5, 5)
for i in range(10): f = (i % 5-2)/2; u = i//5; plume(A3(f*.026, .104-.004*u, -.078-.022*u), A3(f*.15, -.05, -1), A3(f*.5, -1, 0), .052, .014, A3(.70, .73, .78), 6, un(1, 'H')[0]*.5+un(1, 'Q')[0]*.5, .05, 4, 4)
# les ailes repliées
GR, BA = A3(.665, .700, .755), A3(.155, .165, .205)
for s, c in ((1, 'g'), (-1, 'd')):
    a = A3(-s*.16, -.38, -.91); a /= np.linalg.norm(a); b = A3(s*.10, .92, -.38); b = b-(b @ a)*a; b /= np.linalg.norm(b); n0 = np.cross(a, b)*-s; n0 = n0 if n0[0]*s > 0 else -n0; o = A3(s*.0605, .168, -.028); W = un(1, 'AF'+c)[0]
    surf = lambda u, v: (o+a*.098*u+b*.054*v*math.sqrt(max(.05, 1-.75*max(0, u)**2))+n0*.0215*math.sqrt(max(.02, 1-.80*u*u-.55*v*v)), n0*math.sqrt(max(.05, 1-.80*u*u-.55*v*v))+a*.55*u+b*.75*v)
    q = Glaise(np.minimum(o-.12, o+.12), np.maximum(o-.12, o+.12), PAS*1.1); q.ell(o, (.094, .050, .0170), .005, rot=np.array([a, b, n0]).T); v_, f_ = q.peau(2); v_, f_ = reduire(v_, f_, fi(1800, 700)); met(v_, f_, GR*.8, .015, 6, un(len(v_), 'AF'+c), np.tile(a, (len(v_), 1)))
    def pf(u, v, l, w, col, dv=0, lev=.05, nj=5, ex=0): p, n = surf(u, v); plume(p+n*(.0004+ex), a+b*dv, n, l, w, col, 6, W, lev, nj, 5)
    for i in range(7): k = i/6; pf(.44-.05*k, -.62+.20*k, .150-.030*k, .0125, (lambda t: A3(.215, .220, .255)*(1.35 if t < .3 else 1)), .16-.05*k, -.015, 8, .001*k)   # les rémiges primaires, sombres, vers la queue
    for i in range(10): k = i/9; pf(.12+.10*math.sin(k*pi), -.55+1.25*k, .098-.026*k, .0165, (lambda t, k=k: GR*.98 if t < .60 or t > .86 else BA), .08-.20*k, .0, 9, .0015+.0010*k)   # les secondaires et leur barre
    for i in range(9): k = i/8; pf(-.16+.10*math.sin(k*pi), -.62+1.30*k, .060-.010*k, .0155, (lambda t, k=k: GR*1.02 if t < .56 or t > .90 or k > .84 else BA), .10-.24*k, .02, 8, .0030)   # les grandes couvertures : la seconde barre
    nl = fi(7, 4)
    for r_ in range(nl):
        for i in range(fi(8, 5)): k = (i+.5*(r_ % 2))/fi(7.5, 4.5); u = -.06-.86*(r_+.3)/nl; v = (-.86+1.75*k)*math.sqrt(max(.03, 1-u*u)); pf(u, v, fi(.034, .050)-.012*r_/nl, fi(.0118, .019)-.0030*r_/nl, GR*R.uniform(.95, 1.07), .10-.22*k, .10, 5, .0034)
    # l'aile ouverte
    A = [A3(s*.050, .212, .030), A3(s*.150, .218, -.014), A3(s*.248, .221, .036), A3(s*.325, .221, .034)]; up = A3(0, 1, 0); w3 = [un(1, f'V{i+1}{c}')[0] for i in range(3)]; q = Glaise(np.minimum(A[0], A[3])-.03, np.maximum(A[0], A[3])+[.03, .03, .03], PAS*1.1); q.D[:] = 9
    q = Glaise((min(0, s*.36), .18, -.05), (max(0, s*.36), .25, .07), PAS*1.1); q.cone(A[0], A[1], .0180, .0125, .01); q.cone(A[1], A[2], .0120, .0085, .01); q.cone(A[2], A[3], .0085, .0040, .006); v_, f_ = q.peau(2); v_, f_ = reduire(v_, f_, fi(1500, 600)); X = v_[:, 0]*s; t1, t2 = li(.135, .165, X)[:, None], li(.238, .258, X)[:, None]; h = li(.062, .040, X)[:, None]; W_ = (w3[0]*(1-t1)+w3[1]*t1)*(1-t2)+w3[2]*t2; met(v_, f_, GR*.95, .015, 6, W_, np.tile(A3(s*.3, 0, -1), (len(v_), 1)))
    di = lambda an: A3(s*sin(an), 0, -cos(an))
    for f_, y0, no in ((1, .0016, up),):
        for i in range(10): k = i/9; p = A[2]+(A[3]-A[2])*k-up*(.0015+.0009*i); plume(p, di(.28+1.13*k**1.05), up, .150+.050*math.sin(k*2.2), .0155-.0030*k, (lambda t: A3(.52, .55, .61) if t < .62 else A3(.24, .25, .29)), 6, w3[2], .03, 8, 5, s*-.05, 5)
        for i in range(11): k = i/10; p = A[1]+(A[2]-A[1])*k-up*.0008*i; plume(p, di(.02+.26*k), up, .128+.016*k, .0165, (lambda t: GR if t < .66 or t > .88 else BA), 6, w3[1], .02, 8, 5, 0, 5)
        for i in range(6): k = i/5; p = A[0]+(A[1]-A[0])*(.10+.86*k); plume(p, di(-.10+.12*k), up, .100+.026*k, .0180, GR*.98, 6, w3[0], .02, 6, 5, 0, 4)
    for r_, (l, w, dz) in enumerate(((.072, .0140, -.004), (.050, .0125, .002), (.032, .0105, .008))):
        for i in range(fi(26, 15)):
            k = (i+.5*(r_ % 2))/fi(25.5, 14.5)*2.96; j = min(2, int(k)); p = A[j]+(A[j+1]-A[j])*(k-j); wj = w3[j]
            for sg in (1, -1):
                if sg < 0 and r_ == 1: continue
                plume(p+up*sg*(.0035+.0022*r_)+A3(0, 0, dz), di(.02+.09*k+(.55*(k-2) if k > 2 else 0)), up*sg, l*(1-.10*(k > 2)), w*fi(1, 1.5), (lambda t, r_=r_, k=k, sg=sg: (BA if r_ == 0 and sg > 0 and t > .72 and k < 2 else GR*(1.0 if sg > 0 else 1.18))), 6, wj, .05, 5, 4)
# les pattes roses, écaillées, les ongles
for s, c in ((1, 'g'), (-1, 'd')):
    q = Glaise((s*.036-.045, -.004, -.05), (s*.036+.045, .12, .06), fi(.0011, .0018)); q.cone((s*.034, .100, -.005), (s*.036, .060, -.016), .0100, .0062, .004); q.cone((s*.036, .060, -.016), (s*.038, .010, .002), .0050, .0046, .004); [q.cone((s*.036, .060-.0085*i, -.0160+.0030*i+.0008), (s*.0362, .0595-.0085*i, -.0155+.0030*i+.0008), .0058, .0058, .002) for i in range(6)]
    for an, l in ((-.55, .034), (0, .042), (.55, .034), (pi, .024)):
        d = A3(sin(an)*s, 0, cos(an)); p = A3(s*.038, .0060, .002)
        for i in range(4): q.ell(p+d*l*(i+.7)/4+A3(0, -.0010*i*.6, 0), (.0040, .0036, .0040), .0022); 
        q.cone(p, p+d*l, .0034, .0028, .002)
    v_, f_ = q.peau(2); v_, f_ = reduire(v_, f_, fi(2600, 1000)); t1, t2 = li(.066, .054, v_[:, 1])[:, None], li(.018, .009, v_[:, 1])[:, None]; W_ = (un(len(v_), 'L1'+c)*(1-t1)+un(len(v_), 'L2'+c)*t1)*(1-t2)+un(len(v_), 'L3'+c)*t2; met(v_, f_, mel(np.tile(PATTE, (len(v_), 1))*(.85+.3*bru(v_*300))[:, None], A3(.62, .65, .71), li(.080, .092, v_[:, 1])), 0, 5, W_)
    for an, l in ((-.55, .034), (0, .042), (.55, .034), (pi, .024)): d = A3(sin(an)*s, 0, cos(an)); p = A3(s*.038, .0052, .002)+d*(l+.001); tubes([p, p+d*.0045+A3(0, .0004, 0), p+d*.0088-A3(0, .0036, 0)], [.0021, .0016, .0003], 6, (.16, .14, .14), 3, 'L3'+c)
# le bec, la cire blanche, l'œil d'or
q = Glaise((-.02, .29, .08), (.02, .345, .145), fi(.0008, .0012)); q.meche([(0, .3190, .092), (0, .3185, .110), (0, .3155, .124), (0, .3095, .131)], [.0088, .0062, .0044, .0014], .002, 7); v_, f_ = q.peau(2); v_, f_ = reduire(v_, f_, fi(900, 400)); met(v_, f_, NOIR, 0, 1, un(len(v_), 'T'))
q = Glaise((-.02, .29, .08), (.02, .345, .145), fi(.0008, .0012)); q.meche([(0, .3125, .090), (0, .3105, .110), (0, .3090, .124)], [.0072, .0046, .0012], .002, 7); v_, f_ = q.peau(2); v_, f_ = reduire(v_, f_, fi(600, 300)); met(v_, f_, NOIR*.85, 0, 1, un(len(v_), 'J'))
q = Glaise((-.02, .29, .08), (.02, .345, .145), fi(.0008, .0012)); [q.ell((s*.0048, .3255, .1010), (.0062, .0050, .0085), .002) for s in S2]; v_, f_ = q.peau(2); v_, f_ = reduire(v_, f_, fi(700, 300)); met(v_, f_, CIRE, 0, 5, un(len(v_), 'T'))
yeux(OEIL, .0128, (.95, .42, .06), A3(.16, .12, .12), A3(.46, .50, .57), pup=.50, irr=.92, regard=.42, sc=(.95, .94, .92), a0=.80)

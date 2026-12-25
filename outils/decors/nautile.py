# Le Nautilus du capitaine Nemo, vu du dehors : l'éperon torsadé, les tôles rivetées une à une, la crête, la cage du timonier en coquille de nautile, le fanal, les baies ouvragées, le pont de teck, la queue et l'hélice ; deux finesses
#   python nautile.py <dossier> [échantillons] [leger|compte]     Repère : x vers l'avant, -y à tribord du jeu (+z), z en haut ; l'axe de la coque à l'origine
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0])
S2 = (1, -1); L_, R0 = 26., 2.3
PAT = ['#5d3a28', '#6b422c', '#7a4a30', '#8a5434', '#99603a', '#a86c42', '#b57a4c', '#4a3126', '#3b2a24', '#54504a', '#456058', '#527a6c', '#6a9484', '#86ab98', '#2c2724', '#7c5a44']   # le cuivre : du brun au rouge, puis le vert-de-gris, puis le noir de l'eau
for i, c in enumerate(PAT): mat('cu%d' % i, c, rough=.8)
for n, c in (('fer', '#3a3836'), ('fer2', '#24221f'), ('laiton', '#c89a48'), ('laiton2', '#9c7434'), ('teck', '#8a6242'), ('teck2', '#76512f'), ('teck3', '#9a7250'), ('bache', '#5c5a4c'), ('corde', '#b8a076'), ('creux', '#1a1512')): mat(n, c, rough=.8)
def ray(x):
    u = x/L_+.5
    if u <= 0 or u >= 1: return 0.
    r = R0*sin(pi*u**.92)**.62; return r*(1-(u-.8)*1.2) if u > .8 else r
def pc(x, th, h=0.):   # un point de la coque : th = 0 en haut, vers -y (tribord du jeu)
    r = ray(x)+h; return A_(x, -r*sin(th), r*cos(th))
def rivet(p, n, r, m, nu=6):
    n = n/np.linalg.norm(n); u = np.cross(n, (1., 0, 0) if abs(n[0]) < .9 else (0, 1., 0)); u /= np.linalg.norm(u); v = np.cross(n, u); a = np.arange(nu)*2*pi/nu
    V = [p+r*(np.cos(t)*u+np.sin(t)*v) for t in a]+[p+r*.72*(np.cos(t)*u+np.sin(t)*v)+n*r*.55 for t in a]+[p+n*r*.80]; F = [np.array([(i, (i+1) % nu, nu+(i+1) % nu, nu+i) for i in range(nu)]), np.array([(nu+i, nu+(i+1) % nu, 2*nu) for i in range(nu)])]; G.add(np.array(V), F, m, L=9, ang=80)
def balaye(C, N, prof, m, ferme=False, L=.3):   # un profil (côté, saillie) promené le long d'une courbe C, saillie selon N
    C, N = np.asarray(C, float), np.asarray(N, float); T = np.gradient(C, axis=0)
    if ferme: T = (np.roll(C, -1, 0)-np.roll(C, 1, 0))
    T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; B = np.cross(N, T); B /= np.linalg.norm(B, axis=1)[:, None]+1e-9; nappe([C+B*a+N*b for a, b in prof], m, ferme=ferme, L=L, vers=N.mean(0) if np.linalg.norm(N.mean(0)) > .3 else 'dehors')
def volute(o, u, v, n, r, tours, e, m, sens=1, r1=.10, nn=None):   # une spirale de laiton posée à plat, renflée vers le cœur
    o, u, v, n = map(A_, (o, u, v, n)) if False else [np.array(q, float) for q in (o, u, v, n)]; k = nn or F_(54, 26); t = np.linspace(0, 1, k); a = sens*t*tours*2*pi; q = r*(1-t)**1.25+r*r1*t
    P = o+(q*np.cos(a))[:, None]*u+(q*np.sin(a))[:, None]*v+n*(e*.6); tube(P, e*(.55+.55*np.sin(pi*np.clip(t*1.1, 0, 1))**.5), m, F_(8, 5)); boule(*P[-1], e*1.9, m, nu=F_(10, 7), nv=F_(7, 5))
def repere(x, th):   # le plan qui touche la coque : le bout, l'avant, la montée, la normale
    p = pc(x, th); n = A_(0, -sin(th), cos(th)); d = (ray(x+.05)-ray(x-.05))/.1; t = A_(1, 0, 0)+n*d; t /= np.linalg.norm(t); n = n-t*(n @ t); n /= np.linalg.norm(n); return p, t, np.cross(n, t)*(1 if sin(th) < 0 else -1), n
# ------------------------------------------------------------ les tôles
objet('coque'); XS = np.concatenate([np.linspace(-12.75, 11.3, F_(150, 70))]); lathe_ = [(max(ray(x)-.012, .01), x) for x in XS]
nappe([[(x, -r*sin(a), r*cos(a)) for a in np.linspace(0, 2*pi, F_(65, 33))] for r, x in lathe_], 'cu14', L=.5, vers='dehors')
STA = [-12.6]+list(np.linspace(-11.7, 11.2, F_(24, 17))); 
for i in range(len(STA)-1):
    x0, x1 = STA[i], STA[i+1]; xm = (x0+x1)/2; n = max(6, int(round(2*pi*ray(xm)/(1.02 if not LOIN else 1.5))))
    for k in range(n):
        a0 = (k+(i % 2)*.5)/n*2*pi; da = 2*pi/n; am = a0+da/2; h = .016+.010*R_.random(); jx, ja = .010, .010/max(ray(xm), .4); bas = (1-cos(am))/2
        q = int(np.clip(R_.normal(4.2-4.6*bas**1.5, 1.1), 0, 6)); 
        if bas > .86 and R_.random() < .7: q = [7, 8, 14][R_.integers(3)]
        nu, nv = F_(6, 4), F_(5, 3); U = [0]+list(np.linspace(0, 1, nu))+[1]; W_ = [0]+list(np.linspace(0, 1, nv))+[1]
        P = [[pc(x0+jx+(x1-x0-2*jx)*(w+(.012 if a == 1 else -.012 if a == nv else 0)), a0+ja+(da-2*ja)*(u+(.012 if b == 1 else -.012 if b == nu else 0)), (-.012 if a in (0, nv+1) or b in (0, nu+1) else h*(.55+.65*w))) for b, u in enumerate(U)] for a, w in enumerate(W_)]
        nappe(P, 'cu%d' % q, L=.42, vers=pc(xm, am)-A_(xm, 0, 0))
        if ray(xm) > .55:
            lg = ray(xm)*da; m = 'cu%d' % min(6, q+1) if q < 7 else 'cu7'
            for t in np.linspace(.06, .94, max(3, int(lg/(.125 if not LOIN else .26)))): p = pc(x1-.055, a0+da*t, h*1.18); rivet(p, p-A_(p[0], 0, 0), .0165, m, F_(6, 4))
            for t in np.linspace(.08, .86, F_(7, 3)): p = pc(x0+(x1-x0)*t, a0+.052/ray(xm), h*(.6+.6*t)); rivet(p, p-A_(p[0], 0, 0), .0165, m, F_(6, 4))
# ------------------------------------------------------------ le fer : les cercles, la quille en scie, la crête
objet('fer')
for x in (-9, -5, 0, 5, 8.5):
    a = np.linspace(0, 2*pi, F_(97, 49))[:-1]; C = np.array([pc(x, t) for t in a]); N = np.array([(0, -sin(t), cos(t)) for t in a]); balaye(C, N, [(-.115, -.01), (-.115, .036), (-.095, .046), (-.040, .046), (-.030, .092), (.030, .092), (.040, .046), (.095, .046), (.115, .036), (.115, -.01)], 'fer', True, .5)
    for t in np.linspace(0, 2*pi, F_(56, 24), endpoint=False):
        for s in S2: p = pc(x+s*.068, t, .045); rivet(p, p-A_(p[0], 0, 0), .020, 'fer2', F_(6, 4))
def dents(X, th, h, w, m, sens=1, k=F_(1, 1)):   # une crête de fer dentée : des dents couchées vers l'arrière, à la lame affûtée
    up = A_(0, -sin(th), cos(th)); si = A_(0, cos(th), sin(th))
    for i in range(len(X)-1):
        a, b = X[i], X[i+1]; H = h(i/(len(X)-1)); pa, pb = pc(a, th, -.05), pc(b, th, -.05); tip = pc(a-sens*.10*(b-a), th, H); mid = pc(a+(b-a)*.46, th, H*.62); ga, gb = pc(a, th, H*.40), pc(b, th, H*.40)
        for s in S2: G.add(np.array([pa+si*s*w, pb+si*s*w, gb+si*s*w*.55, mid+si*s*w*.32, tip, ga+si*s*w*.55]), [np.array([(0, 1, 2, 3)][:1] if s < 0 else [(3, 2, 1, 0)]), np.array([(0, 3, 4)] if s < 0 else [(4, 3, 0)]), np.array([(0, 4, 5)] if s < 0 else [(5, 4, 0)])], m, L=.3)
        G.add(np.array([gb+si*w*.55, gb-si*w*.55, mid-si*w*.32, mid+si*w*.32, tip]), [np.array([(0, 1, 2, 3)]), np.array([(3, 2, 4)])], m, L=.3); G.add(np.array([pa+si*w, ga+si*w*.55, ga-si*w*.55, pa-si*w, tip]), [np.array([(0, 1, 2, 3)]), np.array([(1, 4, 2)])], m, L=.3)
    for s in S2: tube([pc(x, th, .020)+si*s*(w+.02) for x in np.linspace(X[0], X[-1], F_(24, 12))], .035, 'laiton2', F_(8, 5))
dents(np.linspace(-9.36, -.42, 13), pi, lambda t: .30+.16*sin(pi*t), .085, 'fer'); dents(np.linspace(2.82, 11.0, 13), pi, lambda t: .46-.26*t, .085, 'fer')
dents(np.linspace(6.75, 12.0, 11), 0, lambda t: .58-.40*t, .070, 'fer'); dents(np.linspace(-11.5, -7.5, 7), 0, lambda t: .16+.26*t, .060, 'fer')
# l'éperon : une corne de narval en fer forgé, torsadée ; sa collerette de feuilles
nt, na = F_(70, 34), F_(20, 11); P = []
for j in range(nt+1):
    t = j/nt; r = .335*(1-t)**.80+.012; x = 12.2+4.5*t; P.append([(x, -r*(1+.13*cos(2*a-t*22)*(1-t*.4))*sin(a), r*(1+.13*cos(2*a-t*22)*(1-t*.4))*cos(a)) for a in np.linspace(0, 2*pi, na)])
nappe(P, 'fer', vers='dehors', L=.4)
# les ailerons de plongée, comme des nageoires
objet('cuivre')
def nageoire(B, D, E, no, ep, nr, m='cu3', mr='laiton'):   # une nageoire : B, la racine (a, b) ; D(t), la longueur des rayons ; E(t), leur direction ; membrane creusée entre des rayons de laiton
    a, b = [np.array(q, float) for q in B]; no = np.array(no, float); nu, nv = nr*F_(6, 4), F_(10, 6); al = []
    for s in S2:
        P = []
        for j in range(nv+1):
            v = j/nv; r = []
            for i in range(nu+1):
                t = i/nu; e = E(t); l = D(t)*(1-.075*(1-abs(2*((t*nr) % 1)-1)**1.6)*v**2); cr = sin(pi*((t*nr) % 1)) if 0 < i < nu else 0; q = a+(b-a)*t+e*l*v; r.append(q+no*s*(ep*(1-v)**.8*.5+.006-.010*cr))
            P.append(r)
        nappe(P, m, vers=no*s, L=.3)
    for i in range(nr+1):
        t = i/nr; e = E(t); p = a+(b-a)*t; l = D(t); Q = [p+e*l*v for v in np.linspace(-.02, 1.02, F_(9, 5))]; tube(Q, np.linspace(.040, .014, len(Q))*(1 if ep > .05 else .8), mr, F_(8, 5)); boule(*Q[-1], .024, mr, nu=F_(8, 5), nv=F_(6, 4))
def dirv(*v): v = np.array(v, float); return v/np.linalg.norm(v)
for s in S2:
    z = -.55; y = -s*sqrt(max(0, ray(7.5)**2-z*z)); nageoire(((8.15, y+s*.10, z), (6.9, y+s*.10, z)), lambda t: 1.35-.35*t-.25*(1-t)**3, lambda t: dirv(.10-.95*t, -s, -.10), (0, 0, 1), .10, 6)
    with G.at(7.55, y+s*.02, z, rx=s*pi/2): lathe(0, 0, -.12, [(.30, 0), (.30, .10), (.24, .16), (.20, .16)], 'laiton', F_(24, 14))
for q, h, k in ((1, 2.05, 1.), (-1, 1.85, 1.)): nageoire(((-10.3, 0, q*(ray(-10.3)-.12)), (-12.35, 0, q*(ray(-12.35)-.02))), lambda t, h=h: h*(.72+.42*sin(pi*(.25+.62*t))), lambda t, q=q: dirv(-.62-.95*t, 0, q*(1.05-.62*t)), (0, 1, 0), .11, 8)
for s in S2: nageoire(((-10.5, s*(ray(-10.5)-.10), 0), (-12.35, s*(ray(-12.35)-.02), 0)), lambda t: 1.55*(.72+.42*sin(pi*(.25+.62*t))), lambda t, s=s: dirv(-.62-.95*t, s*(1.05-.62*t), 0), (0, 0, 1), .10, 7)
nappe([[(x, -(ray(x)*(.985)+h)*sin(a), (ray(x)*(.985)+h)*cos(a)) for a in np.linspace(0, 2*pi, F_(41, 21))] for x, h in ((-12.30, .0), (-12.32, .05), (-12.5, .06), (-12.75, .10), (-12.95, .16), (-13.02, .12), (-13.02, -.0))], 'laiton', vers='dehors')
# le caisson du pont : les flancs cannelés, les ouïes
for s in S2:
    X = np.linspace(-6.05, 5.05, F_(150, 60)); nappe([[(x, -s*(.80+.16*t+.022*(1-abs(((x*2.2) % 1)*2-1))**.6*(1 if .1 < t < .92 else 0)), 1.45+.80*t) for x in X] for t in np.linspace(0, 1, F_(9, 5))], 'cu2', L=.4, vers=(0, -s, 0))
    for x in np.arange(-5.2, 4.9, 1.45):
        if abs(x-1.6) < .7: continue
        for j in range(4): lisr([(x-.24, -s*.93, 1.72+j*.105), (x, -s*(.965), 1.755+j*.105), (x+.24, -s*.93, 1.72+j*.105)], .017, 'laiton2', 6, 4)
    lisr([(-6.05, -s*.975, 2.245), (-.5, -s*.975, 2.245), (5.05, -s*.975, 2.245)], .036, 'laiton', 8, 8)
nappe([[(-6.05-.10*sin(pi*t)*0, y, z) for y in np.linspace(-.95, .95, 5)] for z in (1.3, 2.25) for t in (0,)], 'cu2', double=True); nappe([[(5.05, y, z) for y in np.linspace(-.95, .95, 5)] for z in (1.3, 2.25)], 'cu2', double=True)
# ------------------------------------------------------------ le laiton : baies, hublots, mains courantes, écoutille
objet('laiton')
def ovale(x, th, a, b, prof, m='laiton', bo=16):   # un cadre ovale posé sur la coque
    p, u, v, n = repere(x, th); t = np.linspace(0, 2*pi, F_(65, 33)); O = []
    for e, h in prof: O.append([p+u*(a+e)*cos(q)+v*(b+e)*sin(q)+n*h for q in t])
    nappe(O, m, vers=n, L=.4)
    return p, u, v, n
VIT = []
for s in S2:
    for x in (-1.6, 1.8):
        th = s*(pi/2-.087); p, u, v, n = ovale(x, th, .93, .62, [(-.05, .0), (-.045, .07), (0, .10), (.03, .16), (.09, .175), (.14, .14), (.155, .09), (.19, .085), (.21, .055), (.235, .05), (.25, -.12)])
        for k in range(18): q = k/18*2*pi; w = p+u*(1.115)*cos(q)+v*(.805)*sin(q)+n*.085; rivet(w, n, .034, 'laiton2', F_(8, 5))
        tube([p+u*.42*cos(q)+v*.30*sin(q)+n*.115 for q in np.linspace(0, 2*pi, F_(33, 17))], .024, 'laiton', F_(8, 5))
        for k in range(6): q = k/6*2*pi+pi/6; A, B = p+u*.42*cos(q)+v*.30*sin(q)+n*.115, p+u*.91*cos(q)+v*.61*sin(q)+n*.09; C = (A+B)/2+(u*-sin(q)+v*cos(q))*.055; lisr([A, C, B], [.022, .017, .024], 'laiton', F_(7, 5), 6)
        VIT.append((p, u, v, n, .93, .62, .055)); sg = 1
        for d in S2:   # deux grandes volutes, comme l'écume autour de la baie
            o = p+u*d*1.62+v*.10-n*(.02 if abs(x+d*1.62) < 5 else .06); volute(o, u*-d, v, n, .40, 1.9, .034, 'laiton', -1); lisr([p+u*d*1.18-v*.30+n*.03, p+u*d*1.45-v*.52-n*.02, p+u*d*1.95-v*.42-n*.05, p+u*d*2.12-v*.05-n*.05], [.030, .038, .030, .008], 'laiton', F_(8, 5), 6); lisr([p+u*d*.72+v*.62+n*.02, p+u*d*1.15+v*.70-n*.04, p+u*d*1.62+v*.50-n*.02], [.012, .032, .026], 'laiton', F_(8, 5), 6)
HUB = []
for s in S2:
    for x in np.arange(-8, 8.01, 1.4):
        if abs(x+1.6) < 1.3 or abs(x-1.8) < 1.3 or ray(x) < 1.2: continue
        th = s*math.acos(.95/ray(x)) if ray(x) > .96 else s*.4; p, u, v, n = ovale(x, th, .13, .13, [(-.012, .02), (-.008, .06), (.02, .085), (.055, .075), (.065, .045), (.085, .040), (.095, -.04)]); HUB.append((p, u, v, n, .135, .135, .05))
        for k in range(8): q = k/8*2*pi; rivet(p+(u*cos(q)+v*sin(q))*.195+n*.042, n, .012, 'laiton2', F_(6, 4))
        lisr([p-u*.20+v*.10+n*.03, p+v*.255+n*.075, p+u*.20+v*.10+n*.03], [.008, .020, .008], 'laiton', F_(7, 5), 6)   # (la paupière, contre la pluie)
nappe([[(12.02+x, -r*sin(a), r*cos(a)) for a in np.linspace(0, 2*pi, F_(41, 21))] for x, r in ((-.55, ray(11.4)-.04), (-.5, .74), (-.38, .77), (-.28, .72), (-.10, .60), (.05, .52), (.10, .56), (.18, .55), (.22, .46), (.55, .40), (.60, .43), (.68, .43), (.72, .36))], 'laiton', vers='dehors', L=.3)
for k in range(9):   # la collerette de feuilles
    a = k/9*2*pi; e = A_(0, -sin(a), cos(a)); w = A_(0, cos(a), sin(a)); P = []
    for t in np.linspace(0, 1, F_(9, 5)): c = A_(12.0-1.05*t, 0, 0)+e*(max(ray(12.0-1.05*t), .52)+.055+.05*sin(pi*t)+.06*t**3); l = .19*sin(pi*min(1, .12+.88*t)**.7)+.01; P.append([c+w*l*q+e*(-.035*q*q+.018*(1-abs(q))) for q in np.linspace(-1, 1, 5)])
    nappe(P, 'laiton', double=True, vers=e); tube([q[2]+e*.012 for q in P], np.linspace(.016, .006, len(P)), 'laiton2', 5)
for z in (-.95, .95):
    X = np.arange(-5.8, 4.95, 1.1)
    if z > 0: tube([(-6.0, z, 2.33+.70-.10), (-5.9, z, 2.33+.70)]+[(x, z, 3.03) for x in np.linspace(-5.8, 4.7, 12)]+[(4.82, z, 3.02), (4.92, z, 2.90), (4.92, z, 2.34)], .030, 'laiton', F_(9, 6)); tube([(x, z, 2.70) for x in np.linspace(-5.8, 4.9, 12)], .015, 'laiton2', F_(6, 4))
    else:   # côté quai, le passage de la passerelle : la main courante s'arrête en crosse de chaque côté
        X = [x for x in X if not .95 < x < 2.25]; tube([(-6.0, z, 2.33+.70-.10), (-5.9, z, 2.33+.70)]+[(x, z, 3.03) for x in np.linspace(-5.8, .84, 9)]+[(.96, z, 3.02), (1.03, z, 2.92), (1.03, z, 2.34)], .030, 'laiton', F_(9, 6)); tube([(2.17, z, 2.34), (2.17, z, 2.92), (2.24, z, 3.02)]+[(x, z, 3.03) for x in np.linspace(2.36, 4.7, 5)]+[(4.82, z, 3.02), (4.92, z, 2.90), (4.92, z, 2.34)], .030, 'laiton', F_(9, 6)); tube([(x, z, 2.70) for x in np.linspace(-5.8, 1.03, 8)], .015, 'laiton2', F_(6, 4)); tube([(x, z, 2.70) for x in np.linspace(2.17, 4.9, 4)], .015, 'laiton2', F_(6, 4)); [boule(x, z, 3.045, .042, 'laiton', nu=F_(12, 7), nv=F_(8, 5)) for x in (1.03, 2.17)]
    
    for x in X: lathe(x, z, 2.31, [(.058, 0), (.058, .02), (.030, .04), (.021, .08), (.024, .36), (.034, .385), (.024, .41), (.019, .62), (.034, .68), (.042, .72), (.034, .76), (0, .775)], 'laiton', F_(12, 7))
lathe(1.6, 0, 2.30, [(.62, 0), (.62, .045), (.585, .06), (.53, .075), (.52, .185), (.505, .20), (.455, .20), (.445, .18), (.445, -.3)], 'laiton', F_(48, 24), ferme=False)
for k in range(16): a = k/16*2*pi; rivet(A_(1.6+.585*cos(a), .585*sin(a), 2.355), A_(0, 0, 1), .018, 'laiton2', F_(6, 4))
for x, z in ((4.3, .62), (4.3, -.62), (-5.3, .62), (-5.3, -.62)):   # les bittes d'amarrage
    bx(x-.24, x+.24, z-.09, z+.09, 2.33, 2.365, 'laiton2', .01); [lathe(x+q*.13, z, 2.36, [(.050, 0), (.038, .03), (.036, .15), (.062, .185), (.062, .205), (.03, .225), (0, .228)], 'laiton', F_(14, 8)) for q in S2]
for s in S2:   # les échelons des flancs
    for j in range(8): a = .46+j*.150; [None]; p0, p1 = pc(3.72, s*a, .09), pc(4.08, s*a, .09); lisr([pc(3.72, s*a, .0), p0, p1, pc(4.08, s*a, 0)], .017, 'laiton', F_(6, 4), 3)
def ecrit(t, x0, th, h, m, e=.03, f='LiberationSerif-Bold.ttf'):   # des lettres de laiton qui épousent la coque
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load('/usr/share/fonts/truetype/liberation/'+f); c.align_x = 'CENTER'; c.size = 1; c.space_character = 1.25; c.extrude = .5; c.bevel_depth = .0; c.resolution_u = 1 if LOIN else 3; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; k = h/(V[:, 1].max()-V[:, 1].min()); sg = 1 if sin(th) > 0 else -1; W_ = np.array([pc(x0+sg*v[0]*k, th-sg*v[1]*k/ray(x0), .030+(v[2]+.5)*e) for v in V]); by = {}; [by.setdefault(len(q), []).append(q) for q in F]; G.add(W_, [np.array(v) for v in by.values()], m, L=.3, ang=30); o.to_mesh_clear(); bpy.data.objects.remove(o)
for s in S2: ecrit('NAUTILUS', 9.95, s*1.02, .30, 'laiton')
# ------------------------------------------------------------ le pont de teck
objet('pont')
for k in range(9):
    y0 = -.945+k*.21; X = [-6.0]+sorted(R_.uniform(-5, 4.3, 3))+[5.0]
    for a, b in zip(X[:-1], X[1:]): bx(a+.004, b-.004, y0+.005, y0+.205, 2.235, 2.331, ('teck', 'teck2', 'teck3')[R_.integers(3)], .010, .6); [boule(x, y0+.05+q*.11, 2.331, .010, 'laiton2', (1, 1, .35), F_(7, 5), F_(4, 3)) for x in (a+.06, b-.06) for q in (0, 1)]
for i in range(F_(9, 6)): r = .30-.024*i; tube([(-4.55+r*cos(a), .02+r*sin(a), 2.352+.0*i) for a in np.linspace(0, 2*pi, F_(33, 17))], .017, 'corde', F_(7, 4))   # le cordage lové
# le canot dans son logement, sous sa bâche cloutée
P = []
for t in np.linspace(-1, 1, F_(33, 17)): w = .60*(1-abs(t)**2.4)**.6+.004; h = .34*(1-abs(t)**3)**.6; P.append([(-2.35+1.55*t, w*sin(a), 2.33+(h+.018*cos(t*28))*max(0, cos(a))**.75) for a in np.linspace(-pi/2, pi/2, F_(19, 11))])
nappe(P, 'bache', vers=(0, 0, 1)); T_ = np.linspace(0, 2*pi, F_(65, 33)); tube([(-2.35+1.57*(abs(cos(a))**1.0)*np.sign(cos(a)), .62*np.sign(sin(a))*abs(sin(a))**.62, 2.345) for a in T_], .026, 'teck2', F_(8, 5))
for t in np.linspace(-.8, .8, 6): w = .60*(1-abs(t)**2.4)**.6; h = .34*(1-abs(t)**3)**.6+.012; tube([(-2.35+1.55*t, w*1.02*sin(a), 2.33+(h+.022*cos(t*28)+.012)*max(0, cos(a))**.75) for a in np.linspace(-pi/2, pi/2, F_(17, 9))], .010, 'corde', 5)
# ------------------------------------------------------------ la cage du timonier : un casque en coquille de nautile
objet('cage')
with G.at(5.6, 0, 2.2):
    CR = lambda h: float(np.interp(h, [-.95, -.3, 0, .18, .55, 1.05, 1.45, 1.80, 2.05, 2.20, 2.26], [1.20, 1.12, 1.04, .98, .90, .86, .80, .64, .42, .20, .02]))
    H = np.linspace(-.95, 2.26, F_(40, 22)); nappe([[(CR(h)*(1+.018*abs(cos(8*a)))*cos(a)*1.06, CR(h)*(1+.018*abs(cos(8*a)))*sin(a), h) for a in np.linspace(0, 2*pi, F_(97, 49))] for h in H], 'cu4', vers='dehors', L=.3)
    for h, e in ((.05, .055), (.42, .030), (1.42, .040)): tube([((CR(h)*1.02+.01)*cos(a)*1.06, (CR(h)*1.02+.01)*sin(a), h) for a in np.linspace(0, 2*pi, F_(49, 25))], e, 'laiton', F_(9, 6))
    for k in range(F_(40, 20)): a = k/F_(40, 20)*2*pi; r = CR(.22)*1.02; rivet(A_(r*cos(a)*1.06, r*sin(a), .22), A_(cos(a), sin(a), .1), .020, 'laiton2', F_(6, 4))
    for k in range(8):   # les nervures de la coquille
        a = (k+.5)/8*2*pi; tube([(CR(h)*1.03*cos(a)*1.06, CR(h)*1.03*sin(a), h) for h in np.linspace(1.42, 2.20, F_(9, 6))], np.linspace(.030, .014, F_(9, 6)), 'laiton', F_(7, 5))
    boule(0, 0, 2.26, .085, 'laiton', nu=F_(14, 9), nv=F_(9, 6)); lisr([(0, 0, 2.3), (-.02, 0, 2.48), (-.10, 0, 2.60), (-.05, 0, 2.70), (.03, 0, 2.65)], [.026, .020, .016, .013, .008], 'laiton', F_(8, 5), 6)
    LENT = []
    for a, r in ((.62, .315), (-.62, .315), (1.68, .225), (-1.68, .225), (pi, .20)):
        h = 1.0; n = A_(cos(a), sin(a), .06); n /= np.linalg.norm(n); u = np.cross((0, 0, 1.), n); u /= np.linalg.norm(u); v = np.cross(n, u); p = A_(CR(h)*cos(a)*1.06, CR(h)*sin(a), h); t = np.linspace(0, 2*pi, F_(45, 23)); e0 = .10+r*.22
        nappe([[p+(u*cos(q)+v*sin(q))*(r+e)+n*g for q in t] for e, g in ((-.03, e0-.05), (-.02, e0+.01), (.02, e0+.035), (.055, e0+.02), (.065, e0-.03), (.05, e0-.05), (.055, -.05), (.12, -.10))], 'laiton', vers=n); LENT.append((p+n*(e0-.02)+A_(5.6, 0, 2.2), u, v, n, r-.02, r-.02, r*.30))
        for k in range(10): q = k/10*2*pi; rivet(p+(u*cos(q)+v*sin(q))*(r+.035)+n*(e0+.028), n, .017, 'laiton2', F_(6, 4))
        if r > .3: lisr([p-u*(r+.12)+v*.10+n*(e0-.05), p+v*(r+.13)+n*(e0+.10), p+u*(r+.12)+v*.10+n*(e0-.05)], [.014, .042, .014], 'laiton', F_(9, 5), 8)   # le sourcil
    for s in S2:   # sur chaque flanc arrière, la grande spirale du nautile et ses cloisons
        a = s*2.42; n = A_(cos(a), sin(a), 0); u = np.cross((0, 0, 1.), n)*s; v = A_(0, 0, 1.); o = A_(CR(.92)*cos(a)*1.06, CR(.92)*sin(a), .92)+n*.02; volute(o, u, v, n, .40, 2.6, .040, 'laiton', 1, .08, F_(80, 36))
        for k in range(9): b = k*.62; q = .40*(1-b/(2.6*2*pi))**1.25; lisr([o+(u*cos(b)+v*sin(b))*q+n*.02, o+(u*cos(b+.35)+v*sin(b+.35))*q*.82+n*.03, o+(u*cos(b+.30)+v*sin(b+.30))*q*.62+n*.02], .010, 'laiton2', 5, 4)
# ------------------------------------------------------------ le fanal
objet('phare')
with G.at(-6.6, 0, 2.1):
    lathe(0, 0, -.75, [(.80, 0), (.78, .55), (.74, .75), (.70, .80), (.68, 1.0), (.72, 1.06), (.72, 1.14), (.60, 1.20), (.56, 1.42), (.62, 1.48), (.62, 1.56), (.50, 1.60)], 'cu3', F_(40, 20)); [tube([(r*cos(a), r*sin(a), z) for a in np.linspace(0, 2*pi, F_(41, 21))], e, 'laiton', F_(8, 5)) for r, z, e in ((.72, .35, .040), (.625, .77, .034), (.60, 1.62, .034))]
    for k in range(8): a = k/8*2*pi; tube([(r*cos(a), r*sin(a), z) for r, z in ((.60, .78), (.585, 1.0), (.585, 1.4), (.60, 1.62))], .022, 'laiton', F_(7, 5)); lisr([(.60*cos(a), .60*sin(a), .84), (.62*cos(a+.2), .62*sin(a+.2), .98), (.60*cos(a+.39), .60*sin(a+.39), .84)], .012, 'laiton', 5, 5)
    lathe(0, 0, 1.60, [(.66, 0), (.66, .05), (.52, .14), (.42, .30), (.30, .40), (.16, .46), (.10, .54), (.13, .58), (.08, .64), (.03, .70), (.02, .98), (0, 1.0)], 'cu4', F_(40, 20)); [boule(.64*cos(a), .64*sin(a), 1.67, .036, 'laiton', nu=F_(9, 6), nv=F_(6, 4)) for a in np.linspace(0, 2*pi, 13)[:-1]]
objet('lentille')   # la lentille à échelons, au centre du fanal (autour de l'origine)
lathe(0, 0, -.38, [(.02, 0), (.34, .02)]+[q for i in range(7) for q in ((.40+.07*sin(pi*(i+.15)/7), .05+i*.097), (.36+.07*sin(pi*(i+.95)/7), .05+(i+.92)*.097))]+[(.34, .74), (.02, .76)], 'laiton', F_(40, 20))
# ------------------------------------------------------------ ce qui bouge : la trappe, l'hélice, la porte du sas
objet('trappe')   # la charnière à l'origine ; le centre à y = -.45
lathe(0, -.45, .10, [(.50, 0), (.505, .03), (.48, .055), (.36, .085), (.18, .105), (0, .11)], 'laiton', F_(44, 22)); [tube([(r*cos(a), -.45+r*sin(a), z) for a in np.linspace(0, 2*pi, F_(41, 21))], e, 'laiton2', F_(7, 4)) for r, z, e in ((.43, .172, .012), (.27, .198, .010))]
# dessous : le joint de cuir, les nervures en étoile, le volant de verrouillage
nappe([[(r*cos(a), -.45+r*sin(a), z) for a in np.linspace(0, 2*pi, F_(41, 21))] for r, z in ((.47, .098), (.455, .070), (.41, .066), (.395, .088), (.20, .074), (.02, .070))], 'cu3', vers=(0, 0, -1), L=.4); tube([(.434*cos(a), -.45+.434*sin(a), .066) for a in np.linspace(0, 2*pi, F_(41, 21))], .018, 'bache', F_(7, 4)); tube([(.20*cos(a), -.45+.20*sin(a), .005) for a in np.linspace(0, 2*pi, F_(33, 17))], .020, 'laiton', F_(8, 5)); lathe(0, -.45, -.02, [(0, 0), (.03, .01), (.045, .04), (.03, .10)], 'laiton', F_(14, 8)); [tube([(.03*cos(a), -.45+.03*sin(a), .010), (.20*cos(a), -.45+.20*sin(a), .005)], .013, 'laiton', 6) for a in np.arange(5)*2*pi/5]; [tube([(.06*cos(a), -.45+.06*sin(a), .062), (.38*cos(a), -.45+.38*sin(a), .076)], .016, 'laiton2', 5) for a in np.arange(10)*2*pi/10]
for k in range(16): a = k/16*2*pi; rivet(A_(.452*cos(a), -.45+.452*sin(a), .068), A_(0, 0, -1), .011, 'laiton2', F_(6, 4))
for k in range(12): a = k/12*2*pi; rivet(A_(.465*cos(a), -.45+.465*sin(a), .158), A_(0, 0, 1), .015, 'laiton2', F_(6, 4))
tube([(.19*cos(a), -.45+.19*sin(a), .275) for a in np.linspace(0, 2*pi, F_(33, 17))], .022, 'laiton', F_(8, 5)); [tube([(0, -.45, .262), (.19*cos(a), -.45+.19*sin(a), .275)], .013, 'laiton', 6) for a in np.arange(5)*2*pi/5]; lathe(0, -.45, .20, [(.05, 0), (.03, .02), (.035, .07), (0, .09)], 'laiton', F_(12, 7)); [bx(x-.05, x+.05, -.12, .03, .10, .15, 'laiton2', .012) for x in (-.16, .16)]
objet('helice')   # l'axe à l'origine, le long de x
nappe([[(x, -r*sin(a), r*cos(a)) for a in np.linspace(0, 2*pi, F_(29, 15))] for x, r in ((.46, .22), (.40, .30), (.20, .33), (0, .32), (-.18, .28), (-.36, .20), (-.50, .11), (-.58, .02))], 'laiton', vers='dehors')
for k in range(5):
    a = k/5*2*pi; e, w = A_(0, -sin(a), cos(a)), A_(0, cos(a), sin(a)); P = []; nj = F_(14, 8)
    for s in S2:
        P = []
        for j in range(nj+1):
            t = j/nj; r = .24+1.36*t; pas_ = .95*(1-t)+.42*t; c = .13+.50*sin(pi*min(1, .10+.86*t)**.85)*(1-.1*t); ba = .42*t*t; row = []
            for q in np.linspace(-1, 1, F_(9, 5)): d = q*c*.62; row.append(e*r*cos((d*cos(pas_)-ba)/max(r, .4))+w*r*sin((d*cos(pas_)-ba)/max(r, .4))+A_(d*sin(pas_)-.10*t, 0, 0)+A_(cos(pas_), 0, 0)*s*(.030*(1-t)+.008)*(1-q*q)**.5)
            P.append(row)
        nappe(P, 'laiton', vers=A_(s, 0, 0)+w*-.4*s, L=.3)
objet('sas_an')   # l'anneau de la trappe du ventre (l'origine au centre, la coque au-dessus)
t = np.linspace(0, 2*pi, F_(73, 37)); nappe([[(.95*1.35*cos(q)*(1+e/1.15), .95*sin(q)*(1+e/.95), h) for q in t] for e, h in ((-.10, .10), (-.09, -.04), (-.05, -.09), (.03, -.10), (.08, -.07), (.10, -.03), (.16, -.02), (.17, .12))], 'laiton', vers=(0, 0, -1), L=.4)
for k in range(22): q = k/22*2*pi; rivet(A_(1.415*cos(q), 1.068*sin(q), -.032), A_(0, 0, -1), .030, 'laiton2', F_(7, 5))
objet('sas_po')   # la porte du sas : bombée, nervurée, son volant dessous
nappe([[(1.24*k*cos(q), .92*k*sin(q), -.03-.10*(1-k*k)) for q in t] for k in np.linspace(.001, 1, F_(9, 5))], 'cu3', vers=(0, 0, -1), L=.3); [tube([(1.24*k*cos(q), .92*k*sin(q), -.035-.10*(1-k*k)) for k in np.linspace(.36, .97, F_(8, 5))], .026, 'laiton2', F_(7, 5)) for q in np.arange(8)*pi/4+pi/8]; tube([(1.24*.95*cos(q), .92*.95*sin(q), -.05) for q in t], .035, 'laiton', F_(8, 5))
tube([(.34*cos(q), .34*sin(q), -.24) for q in np.linspace(0, 2*pi, F_(33, 17))], .034, 'laiton', F_(9, 6)); [tube([(0, 0, -.20), (.34*cos(a), .34*sin(a), -.24)], .020, 'laiton', 6) for a in np.arange(5)*2*pi/5]; lathe(0, 0, -.28, [(0, 0), (.07, .02), (.07, .06), (.05, .16)], 'laiton', F_(16, 9))
objet('pass')   # un élément de la passerelle : 1,25 m vers -y, les lattes de teck, les garde-corps en vagues de laiton
for k in range(9): y = -.07-k*.1385; bx(-.46, .46, y-.060, y+.060, -.045, .0, ('teck', 'teck2', 'teck3')[k % 3], .008, .5)
for s in S2:
    bx(s*.49-.022, s*.49+.022, -1.27, .0, -.075, .012, 'laiton2', .008, .5); tube([(s*.49, -.02, .86), (s*.49, -.63, .87), (s*.49, -1.25, .86)], .020, 'laiton', F_(8, 5))
    for y in (-.03, -.635, -1.24): lathe(s*.49, y, 0, [(.028, 0), (.028, .02), (.015, .05), (.014, .40), (.022, .43), (.014, .46), (.013, .80), (.026, .86), (.020, .90), (0, .915)], 'laiton', F_(12, 7))
    for y0 in (-.03, -.635): lisr([(s*.49, y0-.60*t, .10+.62*t+.10*sin(2*pi*t)) for t in np.linspace(0, 1, 9)], .011, 'laiton', F_(7, 5), 3); lisr([(s*.49, y0-.60*t, .72-.62*t+.10*sin(2*pi*t)) for t in np.linspace(0, 1, 9)], .011, 'laiton', F_(7, 5), 3); boule(s*.49, y0-.30, .415, .030, 'laiton2', (.7, 1, 1), F_(10, 6), F_(7, 4))
# ------------------------------------------------------------ les verres (bombés) : la baie du salon, les hublots, les lentilles
objet('verres')
for i, (p, u, v, n, a, b, c) in enumerate(VIT+HUB+LENT):
    nu, nv = (F_(33, 21), F_(7, 5)) if i < 4 else (F_(19, 11), F_(4, 3)); T_ = np.linspace(0, 2*pi, nu); K_ = np.linspace(0, 1, nv); q0 = 0 if i < 4 else 1 if i < 4+len(HUB) else 2; d0 = .045 if i < 4 else .02 if q0 == 1 else 0
    P = np.array([[p+u*a*k*cos(q)+v*b*k*sin(q)+n*(d0+c*(1-k*k)) for q in T_] for k in K_]); UV = np.array([[(.5+.5*k*cos(q)*(1 if u[0] >= 0 else -1), .5+.5*k*sin(q)*np.sign(v[2] or 1)) for q in T_] for k in K_])*np.array([.333, 1])+np.array([q0/3., 0]); nappe(P, 'laiton', uv=UV.reshape(-1, 2), vers=n, L=9)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/nautile.pkl'; MOBI = {'trappe', 'helice', 'sas_po', 'lentille', 'verres', 'pass'}; FIXE = [n for n in NOMS if n not in MOBI]
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        def cuit(o, D): c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.05).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0
        scene(); O = {n: poser(n) for n in FIXE}; c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.)
        for n in FIXE: cuit(*O[n]); D0[n] = O[n][1]; print(n, np.percentile(D0[n]['J'], [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        for n in MOBI: scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; fond((1, 1, 1), 1.); cuit(o, D); D0[n] = D
        pickle.dump(D0, open(TMP, 'wb'))
    # la patine : sommet par sommet, le vert-de-gris coule des joints et des creux, le ventre noircit
    ix = {n: i for i, n in enumerate(MAT)}; cu = np.array([ix['cu%d' % i] for i in range(16)]); inv = {v: k for k, v in enumerate(cu)}
    for n in ('coque', 'cuivre', 'cage', 'phare', 'sas_po'):
        D = D0[n]; V = D['V']; me = np.isin(D['M'], cu); a = np.arctan2(-V[:, 1], V[:, 2]); co = bruit(np.c_[V[:, 0]*3.4, np.sin(a)*2.2+7, np.cos(a)*1.4+9])*.65+bruit(np.c_[V[:, 0]*9.5, np.sin(a)*3+3, np.cos(a)*2+4])*.35; ta = bruit(V*1.7+11)*.6+bruit(V*5.1+5)*.4; J = D['J'][:, 0]/max(np.median(D['J'][:, 0]), 1e-3)
        q = np.array([inv.get(m, 0) for m in D['M']]); base = me & (q < 7); q2 = q.copy(); q2[base & (ta < .34)] = np.maximum(q[base & (ta < .34)]-1, 0); D['M'] = np.where(me, cu[q2], D['M'])
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/nautile{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

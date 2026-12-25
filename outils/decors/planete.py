# Là-haut, quand le ballon a quitté la Terre : le tout petit monde lavande, ses cratères, ses deux volcans, ses herbes folles, la rose, le vieux biplan et son pilote le renard ; deux finesses
#   python planete.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers nous, z en haut
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/fous.py").read().split("SH, W = ")[0]+"\n"+[l for l in open(ICI+"/fous.py") if l.startswith("disque")][0])
from math import sqrt
from glaise import Glaise, reduire
for n, c in (('sol0', '#a9b4e6'), ('sol1', '#c3cbf4'), ('sol2', '#8c96d2'), ('sol3', '#d9dcff'), ('creux', '#7580bf'), ('volc', '#6b5560'), ('volc2', '#8a6c70'), ('lave', '#ff7a2a'), ('braise', '#ffd070'), ('herbe', '#4fa37a'), ('herbe2', '#79c795'), ('fleur0', '#ffd86a'), ('fleur1', '#ff9ec2'), ('fleur2', '#ffffff'), ('tige', '#2f7a42'), ('feuil', '#3f9450'), ('rose', '#c4122e'), ('rose2', '#e8385a'), ('socle', '#9a6a3a'), ('laiton', '#d2a044'), ('rouge', '#b92a1c'), ('rougef', '#8c1c14'), ('creme', '#efe4c8'), ('cremef', '#d8c9a4'), ('boisa', '#8a5a30'), ('boisa2', '#5e3a1e'), ('acier', '#8c929c'), ('noira', '#1d1b1d'), ('cuir', '#6a3e22'), ('roux', '#dc6f28'), ('roux2', '#b8541c'), ('blancr', '#fbf2e2'), ('nez', '#17100f'), ('vitre', '#9cc8e0'), ('lin', '#f6f1e6')): mat(n, c, rough=.8)
objet = lambda n: G.objet(n)
R0 = np.random.default_rng(21); RA = 3.2
def argile(b0, b1, pas, m, nf, f): g = Glaise(b0, b1, pas); f(g); V, F = g.peau(2); V, F = reduire(V, F, nf); G.add(V, F, m, L=9)
# ================================================================== le petit monde
CR = [(np.array(d)/np.linalg.norm(d), r, p) for d, r, p in (((.9, -.7, .15), .34, .20), ((-.35, -.95, .10), .30, .17), ((.25, -.9, -.55), .42, .24), ((-.9, -.2, -.2), .36, .2), ((.8, .5, -.3), .40, .22), ((-.5, .8, .1), .33, .18), ((.1, .9, .5), .26, .14), ((-.75, -.65, .55), .17, .10), ((.95, .1, .55), .20, .11), ((.35, -.80, .62), .15, .08), ((-.2, -.3, -1), .5, .25), ((.62, -.62, -.12), .13, .07), ((-.62, -.72, -.28), .15, .08))]
VO = [(np.array(d)/np.linalg.norm(d), h, r) for d, h, r in (((-.62, -.36, 1), .62, .60), ((-.42, .72, 1), .42, .44))]
ang = lambda d, c: np.arccos(np.clip(d@c, -1, 1))
def haut(d):   # la hauteur du sol dans la direction d
    h = .05*(np.sin(d[..., 0]*5.1+1)*np.sin(d[..., 1]*4.3)*np.sin(d[..., 2]*4.7+2))+.018*np.sin(d[..., 0]*17+3*np.sin(d[..., 1]*9))*np.sin(d[..., 2]*15+2)+.007*np.sin(d[..., 1]*41+d[..., 0]*23)*np.sin(d[..., 2]*37)
    for c, r, p in CR: x = ang(d, c)/r; h = h-np.where(x < 1, p*(1-x**2.4), 0)+np.where((x >= 1) & (x < 1.6), p*.42*np.sin(np.clip((x-1)/.6, 0, 1)*pi)*np.exp(-(x-1)*2), 0)+np.where(x < 1, p*.05*np.sin(x*9), 0)
    for c, H, r in VO: x = ang(d, c)*RA/r; h = h+np.where(x < 1, H*(1-np.clip(x, .22, 1))**1.35/(.78**1.35)-np.where(x < .22, .16*(1-(x/.22)**2), 0), 0)+np.where(x < 1, .015*np.sin(x*30), 0)
    return h
objet('monde'); nu, nv = F_(200, 110), F_(116, 64); ph = np.linspace(-pi/2, pi/2, nv+1); th = np.linspace(0, 2*pi, nu+1); D = np.stack([np.cos(ph)[:, None]*np.cos(th)[None], np.cos(ph)[:, None]*np.sin(th)[None], np.repeat(np.sin(ph)[:, None], nu+1, 1)], -1); H = haut(D); V = (D*(RA+H)[..., None]).reshape(-1, 3)
j, i = np.mgrid[0:nv, 0:nu]; j, i = j.ravel(), i.ravel(); F = np.stack([j*(nu+1)+i, j*(nu+1)+i+1, (j+1)*(nu+1)+i+1, (j+1)*(nu+1)+i], 1); C = D[j, i]; bru = np.sin(C[:, 0]*3.7+1.3*np.sin(C[:, 2]*5))+np.sin(C[:, 1]*4.4+1.7*np.sin(C[:, 0]*6))+.7*np.sin(C[:, 2]*8+2*np.sin(C[:, 1]*7)); K = np.digitize(bru, (-1.1, .1, 1.25))
dv = np.min([ang(C, c)*RA/r for c, _, r in VO], 0); dc = np.min([ang(C, c)/r for c, r, _ in CR], 0); K = np.where(dc < .72, 4, K); K = np.where(dv < .86, np.where((np.sin(C[:, 0]*60+C[:, 1]*50) > .2), 5, 6), K); K = np.where(dv < .19, 7, K)
for k, m in enumerate(('sol2', 'sol0', 'sol1', 'sol3', 'creux', 'volc', 'volc2', 'lave')):
    if (K == k).any(): G.add(V, [F[K == k]], m, L=9, ang=80)
def base(d): d = np.asarray(d, float); d = d/np.linalg.norm(d); u = np.cross((0, 0, 1.), d) if abs(d[2]) < .98 else np.array((1., 0, 0)); u /= np.linalg.norm(u); return d*(RA+haut(d)), u, np.cross(d, u), d
n = 0
while n < F_(260, 80):   # les herbes folles, les petites fleurs, les cailloux
    d = R0.normal(size=3); d /= np.linalg.norm(d)
    if min(ang(d, c)/r for c, r, _ in CR) < 1.25 or min(ang(d, c)*RA/r for c, _, r in VO) < 1.15 or d[2] < -.75 or ang(d, np.array((0, 0, 1.))) < .11: continue
    n += 1; p, u, v, w = base(d); q = R0.random()
    if q < .62:
        for k in range(F_(5, 3)): a = R0.random()*6.28; e = (u*cos(a)+v*sin(a)); l = .05+.07*R0.random(); lisr([p-w*.01+e*.008, p+w*l*.6+e*l*.18, p+w*l+e*l*.55], [.0052, .0040, .0008], ('herbe', 'herbe2')[k % 2], 4, 2)
    elif q < .86:
        l = .07+.05*R0.random(); e = u*R0.normal()*.02+v*R0.normal()*.02; t = p+w*l+e; lisr([p-w*.01, p+w*l*.5+e*.3, t], .0035, 'herbe', 4, 2); m = f'fleur{int(R0.integers(3))}'
        for k in range(6): a = k*pi/3; f = u*cos(a)+v*sin(a); boule(*(t+f*.014), .0105, m, nu=6, nv=4)
        boule(*(t+w*.004), .0085, 'fleur0' if m != 'fleur0' else 'fleur2', nu=6, nv=4)
    else: boule(*(p+w*.004), .018+.03*R0.random(), ('sol3', 'sol2')[int(q*99) % 2], (1.2, .9, .8), 7, 5)
for c, Hh, r in VO:   # la coulée de braise au bord du cratère
    p, u, v, w = base(c)
    for a, l in ((.6, .55), (2.5, .34), (4.4, .42)):
        P_l = []
        for t in np.linspace(.16, .16+l, 7): dd = c+(u*cos(a+.35*sin(t*9))+v*sin(a+.35*sin(t*9)))*t*r/RA; dd /= np.linalg.norm(dd); P_l.append(dd*(RA+haut(dd)+.004))
        lisr(P_l, [.030, .026, .020, .022, .016, .012, .006], 'lave', 7, 3); lisr([q*1.0025 for q in P_l[:5]], [.013, .011, .008, .006, .002], 'braise', 5, 3)
# ================================================================== la rose
objet('rose'); lathe(0, 0, 0, [(0, .045), (.235, .045), (.25, .035), (.255, .018), (.275, .012), (.28, 0), (.28, -.03), (0, -.03)], 'socle', F_(40, 20)); tube([(.262*cos(a), .262*sin(a), .028) for a in np.linspace(0, 2*pi, 41)], .006, 'laiton', 6)
TG = [(0, 0, .04), (.012, -.006, .16), (-.006, .004, .30), (.004, 0, .44)]; lisr(TG, [.010, .008, .007, .008], 'tige', 8, 7)
for k in range(9): z = .08+k*.037; a = k*2.4; p = np.array((.008*sin(z*20), 0, z)); d = np.array((cos(a), sin(a), .35)); lisr([p, p+d*.012, p+d*.020-(0, 0, .003)], [.0042, .0024, .0004], 'tige', 5, 2)
for z, a, l in ((.13, .5, .15), (.20, 2.9, .13), (.27, 4.7, .12)):   # les feuilles : trois folioles
    d = np.array((cos(a), sin(a), .55)); b = np.array((0, 0, z)); lisr([b, b+d*l*.5], .0032, 'tige', 5, 2); [feuille(b+d*l*.5*(1 if k == 0 else .8), (cos(a+k*.95), sin(a+k*.95), .30), l*(.62 if k == 0 else .46), l*.36, 'feuil', .2*k) for k in (0, 1, -1)]
def petale(a, q, H, m):   # un pétale galbé, ourlé vers le dehors
    w = .62+.30*(1-q); R = .010+.040*q; ouv = .04+1.10*q*q; O = []
    for v in np.linspace(0, 1, F_(9, 6)):
        L_ = w*sin(pi*min(1, .16+v*.66))*1.55; l = []
        for u in np.linspace(-1, 1, F_(9, 6)): r = R*(.35+.65*sin(min(1, v*1.5)*1.57))+ouv*v*v*.034; y = H*v*(1-.16*u*u)-ouv*.024*max(0, v-.72)/.28*(1+.5*u*u)+.002*sin(u*7+a*3)*v; l.append((sin(a+u*L_)*r, cos(a+u*L_)*r, .435+y))
        O.append(l)
    nappe(O, m, double=True, L=9)
for i in range(F_(30, 18)): q = i/(F_(30, 18)-1); petale(i*2.4, q, .068+.010*sin(q*3), 'rose2' if q > .72 and i % 2 else 'rose')
for k in range(5): a = k*2*pi/5; feuille((0, 0, .440), (cos(a), sin(a), -.25), .055, .022, 'tige')
# ================================================================== le biplan (le nez vers -y), sans l'hélice
objet('avion')
def coque(P, m, seg=F_(26, 14)):   # le fuselage : des sections (y, demi-largeur, demi-hauteur, z, carré)
    nappe([[(b*np.sign(cos(a))*abs(cos(a))**e, y, z+h*np.sign(sin(a))*abs(sin(a))**e) for a in np.linspace(0, 2*pi, seg+1)] for y, b, h, z, e in P], m, vers='dehors', L=.12)
coque([(-1.18, .02, .02, 0, 1), (-1.17, .17, .17, 0, 1), (-1.06, .235, .235, 0, 1), (-.86, .25, .255, 0, .95), (-.80, .25, .26, 0, .9)], 'acier'); coque([(-.80, .245, .255, 0, .9), (-.45, .245, .26, 0, .8), (0, .235, .25, .005, .75), (.5, .175, .19, .03, .75), (1.0, .10, .125, .06, .8), (1.34, .035, .07, .09, .9), (1.36, .01, .02, .09, 1)], 'rouge')
tube([(0, -1.17, 0), (0, -1.30, 0)], .045, 'noira', 12); [tube([(.17*cos(a), -1.185, .17*sin(a)), (.205*cos(a), -1.10, .205*sin(a))], .020, 'noira', 7) for a in np.arange(9)*2*pi/9]
for y in (-.80, -.86): tube([(.253*np.sign(cos(a))*abs(cos(a))**.92, y, .262*np.sign(sin(a))*abs(sin(a))**.92) for a in np.linspace(0, 2*pi, 33)], .007, 'laiton', 5)
for q in S2: [lisr([(q*.20, -.98, -.10+.06*k), (q*.30, -.94, -.12+.06*k), (q*.33, -.62, -.16+.04*k)], .018, 'noira', 7, 4) for k in range(3)]
def aile(z, l, y0, c, diedre):   # l'aile entoilée : le profil, les nervures, les bouts ronds
    n = F_(26, 12)
    for face in (0, 1):
        O = []
        for i in range(n+1):
            x = -l+2*l*i/n; u = abs(x)/l; cc = c*sqrt(max(.0, 1-max(0, (u-.86)/.14)**2))+.004; rib = .0035*max(0, cos(x*2*pi/.22))**6
            O.append([(x, y0-c/2+(c-cc)/2+cc*t, z+diedre*abs(x)+(1 if face else -1)*((.042 if face else .012)*sin(pi*t**.55)*(cc/c)+(rib if 0 < t < 1 else 0))) for t in np.linspace(0, 1, 9)])
        nappe(O, 'creme' if face else 'cremef', L=9, vers=(0, 0, 1 if face else -1))
aile(.47, 1.72, -.38, .56, .035); aile(-.22, 1.56, -.26, .52, .05)
for q in S2:
    for x, dy in ((.62, 0), (1.32, 0)):
        for y in (-.52, -.18): lisr([(q*x, y+.06, -.20+.05*x), (q*x, y, .47+.035*x)], [.014, .014], 'boisa', 7, 1)
        lisr([(q*x, -.46, -.17), (q*(x+.02), -.24, .49)], .0035, 'acier', 4, 1)
    lisr([(q*.62, -.35, -.19), (q*1.32, -.35, .50)], .0035, 'acier', 4, 1); lisr([(q*1.32, -.35, -.15), (q*.62, -.35, .48)], .0035, 'acier', 4, 1); [lisr([(q*.17, y, .22), (q*.28, y-.05, .47)], .013, 'boisa', 7, 1) for y in (-.50, -.15)]
    for r, m in ((.17, 'rouge'), (.115, 'creme'), (.06, 'vitre')): disque(q*1.10, 0, 0, .001, 'creme') if 0 else nappe([[(q*1.12+r*k*cos(a), -.38+r*k*sin(a), .47+.035*1.12+.0445+.002*(3-['rouge', 'creme', 'vitre'].index(m))*0+.0016*(1+['rouge', 'creme', 'vitre'].index(m))-.010*abs(sin(a)*r/.17)) for a in np.linspace(0, 2*pi, 25)] for k in (.01, 1)], m, vers=(0, 0, 1), L=9)
    lisr([(q*.15, -.72, -.22), (q*.36, -.66, -.56)], .017, 'boisa', 7, 1); lisr([(q*.15, -.38, -.22), (q*.36, -.62, -.56)], .017, 'boisa', 7, 1)
    with G.at(q*.41, -.64, -.58, ry=pi/2): tube([(.135*cos(a), .135*sin(a), 0) for a in np.linspace(0, 2*pi, F_(31, 17))], .034, 'noira', 9); lathe(0, 0, -.02, [(0, -.004), (.03, 0), (.11, .008), (.11, .032), (.03, .040), (0, .044)], 'creme', F_(22, 12))
lisr([(-.41, -.64, -.58), (0, -.64, -.575), (.41, -.64, -.58)], .014, 'acier', 7, 1)
nappe([[(x, 1.02+.34*t-(.10*(1-(x/.52)**2) if t == 0 else 0), .10+.012*sin(pi*t)) for x in np.linspace(-.52, .52, 13)] for t in np.linspace(0, 1, 5)], 'creme', double=True); nappe([[(.010*sin(pi*t)*s, .98+.40*t+.10*k*(1-t)*0, .13+(.40*k)*sqrt(max(0, 1-(max(0, .55-t)/.55)**2*.9))) for t in np.linspace(0, 1, 9)] for s in (1,) for k in np.linspace(0, 1, 7)], 'rouge', double=True); lisr([(0, 1.24, .02), (0, 1.36, -.10)], [.014, .010], 'boisa2', 6, 1)
# le poste : le bourrelet de cuir, le pare-brise, le tableau
tube([(.155*cos(a), .16+.23*sin(a), .245+.012*cos(a*2)) for a in np.linspace(0, 2*pi, F_(37, 19))], .026, 'cuir', 9); nappe([[(.14*k*cos(a), .16+.21*k*sin(a), .235-.03*(1-k)) for a in np.linspace(0, 2*pi, 25)] for k in (.01, 1)], 'noira', vers=(0, 0, 1)); nappe([[(x, -.10-.07*(1-(x/.15)**2)+.05*t, .25+.15*t) for x in np.linspace(-.15, .15, 9)] for t in (0, .5, 1)], 'vitre', double=True); lisr([(-.15, -.05, .40), (0, -.12, .405), (.15, -.05, .40)], .007, 'laiton', 5, 5)
def renard(g):   # le buste, la tête, le museau, les joues
    g.ell((0, .20, .30), (.115, .090, .12), .02); g.ell((0, .16, .52), (.108, .098, .096), .02); g.cone((0, .10, .495), (0, -.045, .470), .058, .024, .03); [g.ell((q*.062, .115, .488), (.052, .055, .046), .02) for q in S2]; [g.cone((q*.062, .185, .58), (q*.098, .190, .700), .046, .008, .014) for q in S2]
argile((-.18, -.09, .16), (.18, .34, .74), .0050 if not LOIN else .008, 'roux', F_(5200, 1300), renard)
argile((-.13, -.08, .40), (.13, .17, .53), .0045 if not LOIN else .007, 'blancr', F_(2200, 600), lambda g: (g.cone((0, .075, .474), (0, -.047, .463), .050, .0215, .02), [g.ell((q*.066, .092, .472), (.047, .048, .038), .02) for q in S2], g.ell((0, .115, .43), (.075, .055, .05), .02)))
argile((-.15, .04, .48), (.15, .30, .65), .0050 if not LOIN else .008, 'cuir', F_(2600, 700), lambda g: (g.ell((0, .182, .535), (.114, .096, .098), .01),))
boule(0, -.060, .479, .0165, 'nez', (1.15, .8, .9), 12, 8)
for q in S2:
    boule(q*.040, .069, .528, .0165, 'nez', (1, .7, 1.1), 12, 8); boule(q*.036, .058, .534, .0045, 'lin', nu=6, nv=4); lisr([(q*.058, .062, .552), (q*.040, .056, .558), (q*.022, .062, .548)], .0040, 'roux2', 5, 4)
    with G.at(q*.045, .098, .598, rx=-.95): tube([(.034*cos(a), .028*sin(a), 0) for a in np.linspace(0, 2*pi, 21)], .0075, 'laiton', 7); nappe([[(.030*k*cos(a), .025*k*sin(a), .004) for a in np.linspace(0, 2*pi, 17)] for k in (.01, 1)], 'vitre', vers=(0, 0, 1))
    feuille((q*.066, .150, .600), (q*.30, -.02, 1), .085, .040, 'nez', 0); [lisr([(q*.018, -.030, .472), (q*.075, -.045, .478+.012*k)], [.0011, .0004], 'lin', 3, 1) for k in (-1, 0, 1)]
    lisr([(q*.10, .17, .34), (q*.13, .05, .27), (q*.05, -.03, .27)], [.040, .036, .028], 'cuir', F_(10, 6), 6)
lisr([(-.10, .10, .425), (0, .055, .405), (.10, .10, .425), (.10, .22, .43), (0, .27, .435), (-.10, .22, .43), (-.10, .10, .425)], .032, 'lin', F_(10, 6), 5)
objet('helice')   # l'axe au centre, les pales dans le plan x-z
for s in S2: nappe([[(s*(.03+.47*t), -.018*cos(pi*u)*(1-.5*t)+(u-.5)*.075*(1-.6*t), (u-.5)*(.05+.10*sin(pi*min(1, t*1.05+.05))**.8)) for u in np.linspace(0, 1, 7)] for t in np.linspace(0, 1, F_(13, 7))], 'boisa', double=True, L=9); nappe([[(s*(.41+.09*t), -.016*cos(pi*u)*(1-.5*(.8+.2*t))-.003+(u-.5)*.075*(1-.6*(.8+.2*t)), (u-.5)*(.05+.10*sin(pi*min(1, (.8+.2*t)*1.05+.05))**.8)*1.02) for u in np.linspace(0, 1, 7)] for t in (0, .5, 1)], 'laiton', double=True, L=9)
with G.at(0, 0, 0, rx=pi/2): lathe(0, 0, -.03, [(.07, 0), (.075, .03), (.06, .07), (.03, .11), (0, .12)], 'rougef', F_(22, 12))
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/planete.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.03 if n == 'monde' else .012).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/planete{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

# La faune des mers du Nautilus : six poissons (chirurgien jaune, papillon cuivré, clown, chirurgien bleu, anthias, sardine) et trois méduses (lune, compas, couronne), modelés ; leur peau est peinte ici
#   python faune.py <dossier du décor> 0 <dossier des matières> [leger]     Poissons : la tête vers +x, de -1.5 à 1, y en haut dans le jeu ; k (matière) : 0 le corps, 1 une nageoire. Méduses : le bord de l'ombrelle à y = 0, rayon 1 ; k : 0 l'ombrelle, 1 les gonades, 2 les bras, 3 les tentacules ; J.r = la place le long du filament, J.g = une phase
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from PIL import Image, ImageFilter
MAT_ = sys.argv[3]; LEG = 'leger' in sys.argv; LW, LH = 1024, 640   # la planche : 2 colonnes, 3 rangées de 1024 x 640 (2048 x 2048)
for n, c, k in (('corps', '#ffffff', 0), ('nage', '#ffffff', 1), ('omb', '#ffffff', 0), ('gon', '#ffffff', 1), ('bras', '#ffffff', 2), ('ten', '#ffffff', 3)): mat(n, c, rough=.6, tex='faune' if n in ('corps', 'nage') else None); MAT[n]['k'] = k
N_ = lambda a, b: b if LEG else a
def lisse_(P, n):   # une courbe douce par les points (x, y)
    P = np.array(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        for t in np.linspace(0, 1, 12, endpoint=False): a, b, c, d = Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o = np.array(o+[P[-1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]; u = np.linspace(0, s[-1], n); return np.c_[np.interp(u, s, o[:, 0]), np.interp(u, s, o[:, 1])]
# le haut et le bas du corps (x croissant), l'épaisseur ; les nageoires : (bord libre, attache) ; la queue
ESP = [
 dict(nom='jaune', h=[(-.95, .055), (-.8, .15), (-.4, .42), (.1, .50), (.55, .36), (.86, .13), (1., -.04)], b=[(-.95, -.055), (-.8, -.15), (-.4, -.42), (.1, -.50), (.55, -.39), (.86, -.20), (1., -.075)], e=.135, oe=(.60, .14, .075),
  F=[([(.55, .34), (.3, .62), (-.1, .74), (-.5, .64), (-.84, .24)], [(.55, .30), (.2, .45), (-.3, .43), (-.6, .26), (-.82, .12)]), ([(.2, -.46), (-.1, -.72), (-.5, -.65), (-.84, -.24)], [(.2, -.44), (-.1, -.45), (-.5, -.34), (-.82, -.12)])], Q=([(-1.42, .56), (-1.36, .25), (-1.31, 0), (-1.36, -.25), (-1.42, -.56)], .055), P=(.30, -.04, .34, .20)),
 dict(nom='papillon', h=[(-.9, .07), (-.72, .22), (-.3, .45), (.15, .48), (.46, .29), (.62, .09), (.80, .05), (1., .02)], b=[(-.9, -.07), (-.72, -.22), (-.3, -.45), (.15, -.46), (.46, -.27), (.62, -.07), (.80, -.04), (1., -.02)], e=.12, oe=(.47, .10, .052),
  F=[([(.32, .38), (.1, .60), (-.2, .68), (-.55, .68), (-.86, .30)], [(.32, .36), (.1, .46), (-.25, .43), (-.55, .30), (-.80, .15)]), ([(.0, -.46), (-.3, -.62), (-.6, -.58), (-.82, -.30)], [(.0, -.45), (-.3, -.42), (-.55, -.30), (-.80, -.15)])], Q=([(-1.22, .29), (-1.29, .12), (-1.31, 0), (-1.29, -.12), (-1.22, -.29)], .07), P=(.18, -.04, .30, .18)),
 dict(nom='clown', h=[(-.92, .10), (-.8, .15), (-.4, .32), (.1, .385), (.55, .34), (.86, .18), (.97, .02)], b=[(-.92, -.10), (-.8, -.15), (-.4, -.30), (.1, -.365), (.55, -.31), (.86, -.17), (.97, -.03)], e=.19, oe=(.72, .10, .068),
  F=[([(.45, .35), (.33, .54), (.12, .52), (-.04, .43)], [(.45, .33), (.3, .36), (.12, .37), (-.04, .36)]), ([(-.04, .43), (-.2, .57), (-.52, .54), (-.78, .24)], [(-.04, .36), (-.25, .34), (-.5, .26), (-.76, .15)]), ([(-.12, -.34), (-.33, -.57), (-.64, -.47), (-.78, -.20)], [(-.12, -.33), (-.33, -.30), (-.55, -.23), (-.76, -.15)])], Q=([(-1.20, .40), (-1.40, .30), (-1.47, 0), (-1.40, -.30), (-1.20, -.40)], .10), P=(.36, -.08, .40, .30)),
 dict(nom='bleu', h=[(-.93, .07), (-.75, .22), (-.3, .43), (.15, .45), (.55, .37), (.86, .19), (1., -.0)], b=[(-.93, -.07), (-.75, -.22), (-.3, -.40), (.15, -.41), (.55, -.34), (.86, -.19), (1., -.045)], e=.145, oe=(.67, .11, .062),
  F=[([(.52, .38), (.2, .56), (-.2, .58), (-.6, .45), (-.86, .14)], [(.52, .36), (.2, .44), (-.2, .43), (-.6, .28), (-.84, .13)]), ([(.1, -.41), (-.3, -.57), (-.7, -.37), (-.86, -.14)], [(.1, -.40), (-.3, -.39), (-.6, -.28), (-.84, -.13)])], Q=([(-1.48, .50), (-1.36, .24), (-1.32, 0), (-1.36, -.24), (-1.48, -.50)], .07), P=(.36, -.05, .34, .18)),
 dict(nom='anthias', h=[(-.93, .055), (-.7, .125), (-.2, .25), (.35, .275), (.8, .17), (1., .0)], b=[(-.93, -.055), (-.7, -.12), (-.2, -.235), (.35, -.245), (.8, -.15), (1., -.045)], e=.14, oe=(.74, .065, .054),
  F=[([(.45, .27), (.41, .60), (.26, .37), (-.1, .40), (-.5, .33), (-.76, .13)], [(.45, .25), (.38, .26), (.2, .27), (-.15, .25), (-.5, .175), (-.74, .11)]), ([(-.05, -.24), (-.38, -.44), (-.72, -.14)], [(-.05, -.23), (-.35, -.20), (-.70, -.12)])], Q=([(-1.60, .62), (-1.36, .20), (-1.27, 0), (-1.36, -.20), (-1.60, -.62)], .055), P=(.42, -.05, .34, .16)),
 dict(nom='sardine', h=[(-.95, .035), (-.7, .085), (-.2, .165), (.3, .185), (.75, .125), (1., .01)], b=[(-.95, -.035), (-.7, -.085), (-.2, -.185), (.3, -.205), (.75, -.135), (1., -.03)], e=.085, oe=(.80, .03, .050),
  F=[([(.12, .19), (-.02, .35), (-.12, .27), (-.20, .18)], [(.12, .18), (.02, .175), (-.08, .17), (-.18, .16)]), ([(-.35, -.16), (-.48, -.23), (-.72, -.10)], [(-.35, -.15), (-.5, -.125), (-.70, -.08)])], Q=([(-1.45, .36), (-1.24, .13), (-1.10, 0), (-1.24, -.13), (-1.45, -.36)], .035), P=(.52, -.09, .24, .08))]
hb = lambda E, x: (np.interp(x, *lisse_(E['h'], 160).T), np.interp(x, *lisse_(E['b'], 160).T))
UV = lambda i, x, y: (((i % 2)*LW+(np.asarray(x)+1.65)/2.70*LW)/2048, 1-((i//2)*LH+(.80-np.asarray(y))/1.60*LH)/2048)
for i, E in enumerate(ESP):   # ——— les poissons
    objet('poisson%d' % i); nx, na = N_(26, 13), N_(17, 9); xs = np.r_[np.linspace(-.95, .78, nx-5), np.linspace(.84, E['h'][-1][0], 5)]; H_, B_ = hb(E, xs); A = np.linspace(0, 2*pi, na); P = []; U = []
    for x, h, b in zip(xs, H_, B_):
        s = np.clip((x+.95)/1.95, 0, 1); w = E['e']*(.16+.84*sin(pi*min(1, s*.86+.07))**.7)*min(1, (abs(h-b)/.10)**.6); m, r = (h+b)/2, (h-b)/2
        for a in A: c, z = cos(a), sin(a); y = m+r*c; P.append((x, -w*np.sign(z)*abs(z)**.86, y)); U.append(tuple(float(q) for q in UV(i, x, y)))
    nappe(np.array(P).reshape(len(xs), na, 3), 'corps', uv=U, vers='dehors', L=9)
    def nag(L_, pl, k=N_(3, 2)):   # une nageoire : la membrane entre l'attache et le bord libre, un peu ondulée
        R = [[(p*(1-t)+q*t) for p, q in L_] for t in np.linspace(0, 1, k+1)]; nappe([[tuple(pl(p, t)) for p in r] for r, t in zip(R, np.linspace(0, 1, k+1))], 'nage', uv=[tuple(float(q) for q in UV(i, *p)) for r in R for p in r], vers=(0, -1, 0), L=9)
    for lib, att in E['F']: n = N_(13, 7); nag(list(zip(lisse_(att, n), lisse_(lib, n))), lambda p, t: (p[0], .012*sin(p[0]*16)*t, p[1]))
    lib, r = E['Q']; n = N_(13, 7); nag([(np.array((-.93, r-2*r*j/(n-1))), q) for j, q in enumerate(lisse_(lib, n))], lambda p, t: (p[0], .010*sin(p[1]*22)*t, p[1]))
    x, y, L_, w = E['P']; hx, bx_ = hb(E, x)
    for s in S2:   # les pectorales et les pelviennes, écartées
        e0 = E['e']*.86; F = [(np.array((x, y+.10*L_-.20*L_*j/4)), np.array((x-L_*(.80+.20*sin(pi*j/4)), y+w*(.55-1.30*j/4)))) for j in range(5)]; nag(F, lambda p, t, s=s: (p[0], -s*(e0+.20*t*L_/.34*(.6+.4*t)), p[1]), 2)
        F = [(np.array((x+.02-.12*j/3, bx_+.012)), np.array((x-.14-.20*j/3, bx_-w*(1.15-.5*j/3)))) for j in range(4)]; nag(F, lambda p, t, s=s: (p[0], -s*(.03+.07*t), p[1]), 1)
def meduse(nom, haut, lobes, frange, bras, ten, lb, lt, larg):   # ——— les méduses
    objet(nom); A = np.linspace(0, 2*pi, N_(lobes*6, lobes*2 if lobes > 10 else lobes*3)+1); T = np.linspace(0, 1, N_(15, 8)); D = []
    prof = lambda t: (sin(t*pi*.53)**.92*(1 if t < .9 else 1-.05*((t-.9)/.1)**2), haut*(cos(t*pi*.5)**.80 if t < 1 else 0))
    nappe([[(prof(t)[0]*(1+frange*.5*t**6*cos(a*lobes))*cos(a), prof(t)[0]*(1+frange*.5*t**6*cos(a*lobes))*sin(a), prof(t)[1]-frange*(t**7)*(.5+.5*cos(a*lobes))) for a in A] for t in T], 'omb', uv=[(a/(2*pi), t) for t in T for a in A], vers='dehors', L=9)
    nappe([[(.94*sin(t*pi/2)*cos(a), .94*sin(t*pi/2)*sin(a), haut*.52*cos(t*pi/2)+.01) for a in A[::2]] for t in np.linspace(0, 1, N_(8, 5))], 'omb', uv=[(a/(2*pi), 2+t) for t in np.linspace(0, 1, N_(8, 5)) for a in A[::2]], vers='dehors', L=9)
    for k in range(4):   # les quatre gonades en fer à cheval
        a0 = k*pi/2+pi/4; t = np.linspace(-2.3, 2.3, N_(16, 8)); tube([(.34*cos(a0)+.17*cos(a0+pi+q), .34*sin(a0)+.17*sin(a0+pi+q), haut*.60+.02*cos(q*3)) for q in t], [.045*cos(q/2.3*1.35)+.012 for q in t], 'gon', N_(7, 4))
    for k in range(bras):   # les bras : un ruban froncé, de plus en plus fin
        a0 = k*2*pi/bras+.4; T_ = np.linspace(0, 1, N_(26, 12)); W_ = np.linspace(-1, 1, N_(5, 3)); c, s = cos(a0), sin(a0)
        nappe([[(.15*c+(-s)*q*larg*(1-t)**.7+c*.055*abs(q)*sin(t*46+q*2+k)*(1-.5*t), .15*s+c*q*larg*(1-t)**.7+s*.055*abs(q)*sin(t*46+q*2+k)*(1-.5*t), haut*.42-lb*t) for q in W_] for t in T_], 'bras', uv=[(k+.5+.5*q, t) for t in T_ for q in W_], vers=(c, s, 0), L=9)
    for k in range(N_(ten, ten//2)):
        a0 = (k+.5)*2*pi/N_(ten, ten//2); T_ = np.linspace(0, 1, N_(18, 9)); l = lt*(.72+.28*sin(k*2.4)); c, s = cos(a0), sin(a0); r = .93
        nappe([[(r*c-s*q*.011*(1-.7*t), r*s+c*q*.011*(1-.7*t), -.02-l*t) for q in (-1, 1)] for t in T_], 'ten', uv=[(k/ten*7.3 % 1, t) for t in T_ for q in (0, 1)], vers=(c, s, 0), L=9)
meduse('meduse0', .62, 16, .07, 4, 40, 1.9, 1.5, .13); meduse('meduse1', .80, 8, .13, 4, 16, 4.6, 5.2, .17); meduse('meduse2', .95, 12, .16, 8, 24, 2.6, 3.4, .10)
# ================================================================== la peau
def peau():
    from math import tau; I = np.zeros((2048, 2048, 3), 'f4'); H = np.zeros((2048, 2048), 'f4'); hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-k[..., None])+b*k[..., None]; sm = lambda a, b, x: (lambda u: u*u*(3-2*u))(np.clip((x-a)/(b-a), 0, 1))
    g = np.random.default_rng(5); br = np.array(Image.fromarray((g.random((80, 128))*255).astype('u1')).resize((LW, LH), 3))/255.; br2 = np.array(Image.fromarray((g.random((320, 512))*255).astype('u1')).resize((LW, LH), 3))/255.
    x = np.linspace(-1.65, 1.05, LW)[None]*np.ones((LH, 1)); y = np.linspace(.80, -.80, LH)[:, None]*np.ones((1, LW)); bande = lambda c, w, f=.012: sm(-w-f, -w+f, x-c)*(1-sm(w-f, w+f, x-c))
    for i, E in enumerate(ESP):
        h, b = hb(E, x[0]); h, b = h[None], b[None]; m, r = (h+b)/2, np.maximum((h-b)/2, .01); s = (y-m)/r; co = (1-sm(.985, 1.03, np.abs(s)))*sm(-.955, -.94, x); d = s*.5+.5   # s : -1 le ventre, 1 le dos
        # les écailles : un réseau de croissants ; les rayons des nageoires
        px = .043 if i != 5 else .030; u, v = x/px, y/(px*.62); v0 = np.round(v); u0 = np.round(u-(v0 % 2)*.5)+(v0 % 2)*.5; de = np.hypot(u-u0+.25, (v-v0)*1.1); ec = np.clip(1-de*1.15, 0, 1); bord = np.exp(-((de-.60)/.11)**2)
        ang = np.arctan2(y, x+.35*np.sign(-x-.95)*0+(.1 if i else .1)); ray = .5+.5*np.sin(np.where(x < -.93, np.arctan2(y, x+.70)*62, (x+.35*np.abs(y))*105)); ray2 = ray**3
        N, Fi = {0: ('#ffd400', '#f7bd00'), 1: ('#f6f1e4', '#f2ebda'), 2: ('#ff7208', '#ff7a10'), 3: ('#1c58ee', '#1a4ad8'), 4: ('#ff6a48', '#ff7f62'), 5: ('#cfdbe2', '#aeb9b4')}[i]; C = np.ones((LH, LW, 3))*hx(N); F = np.ones((LH, LW, 3))*hx(Fi)
        ty = np.zeros((LH, LW))
        if i == 0: C = mx(C, hx('#fff27a'), .55*sm(.1, -.7, s)); C = mx(C, hx('#c98f00'), .45*sm(.4, 1., s)); C = mx(C, hx('#fffbe6'), sm(.022, .012, np.hypot((x+.83)/3., y))); F = mx(F, hx('#fff0a0'), .5*ray2); C = mx(C, hx('#b98a10'), .30*sm(.72, .95, x))
        if i == 1:
            for c, w in ((.50, .050), (.22, .070), (-.12, .075), (-.44, .075)):
                cc = c+.05*(y/.5)**2-.02; q = sm(-w-.016, -w-.006, x-cc)*(1-sm(w+.006, w+.016, x-cc)); o = sm(-w+.004, -w+.014, x-cc)*(1-sm(w-.014, w-.004, x-cc)); f = np.exp(-((x-cc)/.007)**2)*.55
                for K in (C, F): K[:] = mx(mx(mx(K, hx('#1a120c'), q), hx('#f07a08'), o), hx('#ffd890'), f*o)
            q = sm(-.88, -.86, x)*(1-sm(-.80, -.78, x)); C = mx(C, hx('#17110c'), q); q = np.hypot(x+.50, y-.52); F = mx(F, hx('#ffffff'), sm(.080, .072, q)); F = mx(F, hx('#0a0808'), sm(.062, .054, q)); q = sm(-1.01, -1.0, x)*(1-sm(-.965, -.955, x)); F = mx(F, hx('#17110c'), q); F = mx(F, hx('#c8d6d2'), .5*sm(-1.05, -1.2, x)); C = mx(C, hx('#d8d4c4'), .4*sm(-.2, -.9, s))
        if i == 2:
            C = mx(C, hx('#ffa03c'), .6*sm(.0, -.8, s)); C = mx(C, hx('#d84a00'), .5*sm(.3, 1., s)); bo = np.zeros_like(x)
            for c, w, k in ((.49, .070, .12), (-.06, .085, -.14), (-.80, .045, 0)):
                cc = c+k*(1-np.minimum(1, (y/.36)**2)); q = np.abs(x-cc); C = mx(C, hx('#0d0a0a'), sm(w+.030, w+.018, q)); C = mx(C, hx('#fdfdf8'), sm(w+.006, w-.006, q)); F = mx(F, hx('#0d0a0a'), sm(w+.030, w+.018, q)*(x > -.95)); F = mx(F, hx('#fdfdf8'), sm(w+.006, w-.006, q)*(x > -.95)*(c > -.7))
            F = mx(F, hx('#0d0a0a'), np.maximum(sm(.44, .50, np.abs(y))*(x > -.95), np.maximum(sm(-1.32, -1.38, x), sm(.30, .37, np.abs(y))*(x < -.95))))
        if i == 3:
            C = mx(C, hx('#4a90ff'), .5*sm(-.1, -.9, s)); q = lambda P: Image.fromarray(np.zeros((LH, LW), 'u1')); im = Image.new('L', (LW, LH)); from PIL import ImageDraw; dr = ImageDraw.Draw(im); pt = lambda P: [((a+1.65)/2.7*LW, (.8-c)/1.6*LH) for a, c in P]
            ex = lisse_([(.66, .28), (.3, .39), (-.1, .40), (-.5, .31), (-.88, .09), (-.72, .03), (-.38, .11), (-.22, .0), (-.46, -.14), (-.32, -.22), (.0, -.08), (.26, .13), (.62, .17), (.66, .28)], 160); dr.polygon(pt(ex), fill=255); q = np.array(im.filter(ImageFilter.GaussianBlur(3)))/255.; C = mx(C, hx('#06061a'), q)
            q = sm(.10, .02, np.abs(y)-(-.70-x)*.38)*sm(-.70, -.76, x); C = mx(C, hx('#ffcc10'), q); F = mx(F, hx('#06061a'), .85*sm(.0, .06, np.where(y > 0, y-np.interp(x, [-.86, -.6, -.2, .2, .52], [.10, .40, .53, .50, .33]), -y-np.interp(x, [-.86, -.7, -.3, .1], [.10, .32, .52, .37])))*(x > -.95)); q = (x < -.93); F = np.where(q[..., None], mx(np.ones_like(F)*hx('#ffcb0c'), hx('#0a0a18'), sm(.10, .13, np.abs(y)-(-.93-x)*.55)), F)
        if i == 4: C = mx(C, hx('#ffc070'), .7*sm(.1, -.8, s)); C = mx(C, hx('#d8304a'), .5*sm(.2, 1., s)); C = mx(C, hx('#ffd84a'), .55*ec*(br > .35)); q = np.exp(-((y-(.03-.10*np.clip((.82-x)/.45, 0, 1)))/.012)**2)*(x > .36)*(x < .84); C = mx(C, hx('#b048f0'), q); F = mx(F, hx('#ffd070'), .45*ray2); F = mx(F, hx('#c850e0'), .6*sm(-1.40, -1.58, x))
        if i == 5: C = mx(C, hx('#f4f8f6'), .6*sm(.1, -.6, s)); C = mx(C, hx('#16384c'), .93*sm(.30, .62, s+.05*(br-.5))); C = mx(C, hx('#4fa8a4'), .6*np.exp(-((s-.36)/.10)**2)); C = mx(C, hx('#d8b860'), .30*np.exp(-((s-.16)/.08)**2)); [C.__setitem__(slice(None), mx(C, hx('#1a3038'), .6*sm(.020, .012, np.hypot(x-c, (y-.045))))) for c in np.arange(-.3, .6, .13)]
        C *= (.86+.30*ec-.30*bord*(.4+.6*(x < .5)))[..., None]*(.92+.16*br2)[..., None]; F *= (.80+.34*ray)[..., None]*(.92+.16*br2)[..., None]
        ou = .50 if i != 5 else .60; q = np.abs(x-(ou-.075*(1-np.minimum(1, ((y+.02)/(.8*r))**2)))); C *= (1-.42*np.exp(-(q/.012)**2)*(np.abs(s) < .82))[..., None]   # l'ouïe
        xb = E['h'][-1][0]; yb = (E['h'][-1][1]+E['b'][-1][1])/2; q = np.exp(-((y-yb+.10*(xb-x))/.008)**2)*(x > xb-(.14 if i != 1 else .05)); C *= (1-.7*q)[..., None]   # la bouche
        ox, oy, R = E['oe']; q = np.hypot(x-ox, y-oy); C = mx(C, hx('#2a1a10'), .55*sm(R*1.25, R*1.05, q)); iris = {0: '#e08a18', 1: '#5a3a18', 2: '#e8620a', 3: '#20242c', 4: '#e05020', 5: '#d8dccc'}[i]; C = mx(C, hx(iris)*(.7+.5*np.sin(np.arctan2(y-oy, x-ox)*23)[..., None]*.4), sm(R, R*.94, q)); C = mx(C, hx('#ffe9b0'), .7*np.exp(-((q-R*.62)/(R*.07))**2)); C = mx(C, hx('#030305'), sm(R*.60, R*.54, q)); C = mx(C, hx('#ffffff'), sm(R*.20, R*.12, np.hypot(x-ox-R*.24, y-oy-R*.28)))
        oeil = sm(R*1.1, R*.9, q); T = np.where((co > .5)[..., None], C, F); a, c = (i % 2)*LW, (i//2)*LH; I[c:c+LH, a:a+LW] = T; H[c:c+LH, a:a+LW] = np.where(co > .5, (ec*.9-.5*bord)*(1-oeil)+oeil*1.2*np.sqrt(np.clip(1-(q/R)**2, 0, 1)), ray*1.1)
    Image.fromarray((np.clip(I, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(MAT_+'/faune.webp', quality=88, method=6); H = np.array(Image.fromarray(H).filter(ImageFilter.GaussianBlur(1.0))) if False else H; gy, gx = np.gradient(H); n = np.stack([-gx*3.2, gy*3.2, np.ones_like(H)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); Image.fromarray(((n*.5+.5)*255+.5).astype('u1')).save(MAT_+'/faune_n.webp', quality=84, method=6)
if __name__ == '__main__':
    D0 = {}; G.objs = {k: v for k, v in G.objs.items() if v}
    for n in G.objs: D0[n] = D = dict(zip('VNUMT', _maillage(n))); m = n[0] == 'm'; D['L'] = np.ones((len(D['V']), 3)); t = D['U'][:, 1] if m else np.zeros(len(D['V'])); D['J'] = np.c_[np.clip(t, 0, 3), D['U'][:, 0] % 1 if m else t, t*0]
    print({n: len(d['T']) for n, d in D0.items()}); os.makedirs(OUT, exist_ok=True); f = f"{OUT}/faune{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko')
    if not LEG: peau(); print('peau', round(time.time()-t0), 's')

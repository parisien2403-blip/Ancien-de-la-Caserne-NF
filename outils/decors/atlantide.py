# L'Atlantide : la porte monumentale et ses tritons, la gardienne au trident, les temples, les rotondes aux dômes d'écailles d'or, la colonnade, l'enceinte et ses tours, la façade aux arcades, la terrasse, le grand escalier, l'acropole et la tour de lumière ; et ses marbres, peints
#   python atlantide.py <dossier du décor> <échantillons> <dossier des matières> [leger|compte|peau]     Repère : celui du jeu (x ; -y = son z ; z en haut), l'origine de chaque pièce est celle du jeu
#   k : 0 marbre, 1 marbre usé, 2 or, 3 lumière, 4 bronze, 5 lapis, 6 cristal, 7 nacre, 8 marbre des statues (presque sans veines)
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+"/peintre.py").read().split("for n, c in (('hetre'")[0]); from PIL import Image
MAT_ = sys.argv[3]; LEG = 'leger' in sys.argv; N_ = lambda a, b: b if LEG else a; rg = np.random.default_rng(5); S2 = (1, -1); TAU = 2*pi
def m_(n, c, k, tex=None, ech=6.): mat(n, c, rough=.6, tex=tex, ech=ech); MAT[n]['k'] = k
for n, c, k, t, e in (('mb', '#dfe6ea', 0, 'marbremer', 7.), ('ms', '#eef2f4', 0, 'marbremer', 5.), ('ma', '#cfd9df', 0, 'assisemer', 8.), ('mu', '#a9b7bd', 1, 'assisemer', 8.), ('mv', '#a3b2b6', 1, 'marbremer', 6.), ('or', '#f2b23c', 2, None, 1), ('lu', '#ffd890', 3, None, 1), ('br', '#4f8f7c', 4, None, 1), ('la', '#1c4fa8', 5, None, 1), ('cr', '#8afff4', 6, None, 1), ('na', '#f4e4ea', 7, None, 1), ('st', '#eef2f4', 8, 'marbremer', 5.)): m_(n, c, k, t, e)
_a0 = G.add; LD = [N_(3.2, 5.)]; G.add = lambda V, F, m, uv=None, L=None, ang=42, dehors=False: _a0(V, F, m, uv, (L or LD[0])*sculpt.FIN, ang, dehors)
_c = open(ICI+'/commun.py').read(); exec(_c[_c.index('def moulure('):_c.index('RECT = ')])
# ------------------------------------------------------------------ les marbres peints (ils se raccordent)
def peau():
    g = np.random.default_rng(8); n = 1024
    def tu(f): a = g.random((f, f)); a = np.pad(a, 3, mode='wrap'); k = n//f; return np.array(Image.fromarray(a.astype('f4')).resize(((f+6)*k, (f+6)*k), 3))[3*k:3*k+n, 3*k:3*k+n]
    fb = lambda f: .5*tu(f)+.27*tu(f*2)+.15*tu(f*4)+.08*tu(min(512, f*8)); hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)**2.2; mx = lambda a, b, k: a*(1-k[..., None])+b*k[..., None]
    def sortir(nom, C, H, f): gx, gy = np.roll(H, 1, 1)-np.roll(H, -1, 1), np.roll(H, 1, 0)-np.roll(H, -1, 0); M = np.stack([gx*f, -gy*f, np.ones_like(H)], -1); M /= np.linalg.norm(M, axis=-1, keepdims=True); Image.fromarray((np.clip(C, 0, 1)**(1/2.2)*255+.5).astype('u1')).save(f'{MAT_}/{nom}.webp', quality=86, method=6); Image.fromarray(((M*.5+.5)*255+.5).astype('u1')).save(f'{MAT_}/{nom}_n.webp', quality=84, method=6)
    def marbre():
        v = lambda f, e: np.exp(-(np.abs(fb(f)-.5)/e)**1.); C = np.ones((n, n, 3))*hx('#e9eef0'); C = mx(C, hx('#c3d3dc'), np.clip((fb(4)-.42)*2.4, 0, .75)); C = mx(C, hx('#7f9db0'), v(4, .012)*.62); C = mx(C, hx('#5f7f96'), v(8, .007)*.5); C = mx(C, hx('#c8a86a'), v(2, .004)*.45); C *= (.90+.2*fb(32))[..., None]
        al = np.clip((fb(8)-.55)*6, 0, 1)*np.clip((fb(32)-.40)*5, 0, 1); C = mx(C, hx('#6d8f6a'), al*.42); H = fb(8)*2.5+fb(64)*1.6; tr = np.clip((tu(128)-.86)*14, 0, 1); C *= (1-.35*tr)[..., None]; H -= tr*1.8; return C, H, al
    C, H, _ = marbre(); sortir('marbremer', C, H, .30)
    C, H, _ = marbre(); y, x = np.mgrid[0:n, 0:n]; R = 6; h = n/R; J = np.zeros((n, n)); T = np.ones((n, n))   # l'appareil : six assises, des blocs inégaux, les joints creusés, les arêtes mangées
    us = (fb(32)-.5)*16
    for r in range(R):
        o = g.random()*n; cu = np.sort((np.arange(4)+.5*g.random(4))*n/4+o) % n; y0 = r*h; k = (y >= y0) & (y < y0+h); dx = np.min([np.minimum(np.abs(x-c), n-np.abs(x-c)) for c in cu], 0); dy = np.minimum(y-y0, y0+h-y); d = np.minimum(dx, dy)+us; J = np.where(k, np.clip(1-d/7, 0, 1), J)
        so = np.sort(cu); T = np.where(k, np.array([.88, .97, 1.05, .93, 1.02])[(np.searchsorted(so, x) % 4+r) % 5], T)
    C *= T[..., None]; C = mx(C, hx('#3d5450'), J**1.3*.72); H -= J*7; H += np.clip(1-np.abs(J-.25)*4, 0, 1)*.8; sortir('assisemer', C, H, .42)
if 'peau' in sys.argv: peau(); sys.exit()
# ------------------------------------------------------------------ les motifs : modelés une fois dans la glaise, posés partout (tournés vers -y, hauteur 1)
MO = {}
def motif(n, b0, b1, pas, nf, f, lis=2): g = Glaise(b0, b1, pas*N_(1, 1.7)); f(g); V, F = g.peau(lis); V, F = reduire(V, F, N_(nf, max(90, nf//4))); MO[n] = (np.array(V), np.array(F)); [MO.__setitem__(n+q, tuple(np.array(a) for a in reduire(V, F, max(70, int(len(F)*t))))) for q, t in (('1', .42), ('2', .17))]
def pose(n, x, y, z, h, m, rz=0, mir=False, rx=0, ry=0, pl=1.):
    m = 'st' if m == 'ms' else m; n += '' if h > 8.4 else '1' if h > 2.1 else '2'; V, F = MO[n]; V = V*h*np.array([-1 if mir else 1, pl, 1]); F = F[:, ::-1] if mir else F
    with G.at(x, y, z, rz=rz, rx=rx, ry=ry): G.add(V, [F], m, L=999, ang=62)
def hippo(g):   # l'hippocampe : le cheval des mers, la crinière en vagues, la longue queue enroulée ; il va vers +x
    c, e, me = g.cone, g.ell, g.meche; e((.05, 0, .52), (.22, .13, .17), .04); c((.16, 0, .58), (.32, 0, .84), .125, .075, .05); c((.32, 0, .85), (.52, 0, .76), .075, .042, .03); e((.53, 0, .75), (.045, .042, .04), .02); [me([(.30, s*.03, .90), (.28, s*.045, .97), (.32, s*.04, .985)], [.022, .006], .01) for s in S2]; [e((.40, s*.052, .845), (.016, .012, .014), .006) for s in S2]
    for i in range(9): t = i/8; p = np.array([.34-.30*t, 0, .95-.36*t]); me([p, p+[-.07, 0, .035], p+[-.13, 0, -.01], p+[-.12, 0, -.05]], [.034, .026, .008], .012)
    for s, (a, b) in zip(S2, (((.42, .52), (.50, .34)), ((.36, .42), (.50, .26)))): me([(.18, s*.07, .50), (a[0], s*.08, a[1]), (b[0], s*.07, b[1])], [.066, .042, .026], .02); e((b[0]+.015, s*.07, b[1]-.03), (.034, .03, .03), .01)
    Q = [(.02, 0, .46), (-.18, 0, .30), (-.40, 0, .20), (-.64, 0, .24), (-.76, 0, .44), (-.64, 0, .62), (-.50, 0, .54), (-.52, 0, .42)]; me(Q, [.16, .145, .115, .09, .07, .05, .034, .018], .03, 9); me([(-.60, 0, .13), (-.40, 0, .06), (-.18, 0, .16)], [.02, .05, .02], .02); me([(-.52, 0, .42), (-.40, 0, .50), (-.36, 0, .62)], [.018, .05, .008], .01, plat=(1, .5)); me([(-.52, 0, .42), (-.42, 0, .36), (-.30, 0, .40)], [.018, .045, .008], .01, plat=(1, .5))
    for i in range(6): t = i/5; me([(-.02-.36*t, -.12+.03*t, .46-.24*t), (-.08-.36*t, -.13+.03*t, .34-.20*t)], [.012, .012], .008)
def dauphin(g):   # le dauphin qui bondit vers +x
    c, e, me = g.cone, g.ell, g.meche; me([(-.52, 0, .10), (-.30, 0, .42), (.02, 0, .60), (.32, 0, .48), (.44, 0, .30)], [.03, .085, .15, .12, .06], .03, 9); me([(.42, 0, .32), (.53, 0, .15)], [.045, .018], .02); me([(-.02, 0, .72), (-.12, 0, .88), (-.20, 0, .86)], [.06, .03, .008], .02, plat=(1, .5)); [me([(.18, s*.10, .46), (.10, s*.18, .30), (.02, s*.20, .22)], [.05, .035, .008], .02) for s in S2]; [me([(-.50, 0, .12), (-.60, s*.10, .02), (-.70, s*.17, .0)], [.035, .035, .008], .015) for s in S2]; me([(-.50, 0, .12), (-.66, 0, .10), (-.74, 0, .18)], [.03, .04, .008], .015); [e((.37, s*.085, .42), (.016, .01, .014), .005) for s in S2]
def visage_(g, o, r, barbe=0, k=1.):   # un visage de statue antique : o le centre, r le demi-diamètre du crâne
    P = lambda x, y, z: (o[0]+x*r, o[1]+y*r, o[2]+z*r); c = lambda a, b, ra, rb=None, q=.06, **w: g.cone(P(*a), P(*b), ra*r, None if rb is None else rb*r, q*r, **w); e = lambda a, b, q=.06, **w: g.ell(P(*a), [v*r for v in b], q*r, **w); me = lambda L, R, q=.04, n=5, **w: g.meche([P(*a) for a in L], [v*r for v in R] if isinstance(R, (list, tuple)) else R*r, q*r, n, **w)
    e((0, .08, .12), (.80, .96, .98), .1); e((0, -.22, -.18), (.68, .74, .98), .2); e((0, -.68, -.90), (.27, .24, .20), .22); [e((s*.42, -.50, -.30), (.26, .28, .30), .2) for s in S2]
    [e((s*.33, -.98, .16), (.25, .17, .14), .14, creuse=True) for s in S2]; c((0, -.88, .30), (0, -1.09, -.20), .070, .092, .08); e((0, -1.11, -.23), (.085, .085, .07), .05); [e((s*.090, -1.0, -.26), (.060, .07, .045), .04) for s in S2]
    for s in S2: e((s*.33, -.75, .15), (.185, .165, .115), .02); me([(s*.12, -.85, .13), (s*.22, -.905, .215), (s*.35, -.92, .245), (s*.48, -.85, .215), (s*.58, -.74, .12)], [.026, .034, .036, .034, .022], .035, 7); me([(s*.13, -.85, .11), (s*.24, -.895, .055), (s*.38, -.89, .045), (s*.55, -.76, .11)], [.022, .026, .026, .020], .035, 7); me([(s*.08, -.93, .36), (s*.32, -.97, .44), (s*.62, -.72, .30)], [.04, .055, .025], .06)
    me([(-.30, -.80, -.55), (-.09, -.965, -.495), (0, -.965, -.515), (.09, -.965, -.495), (.30, -.80, -.55)], [.016, .046, .040, .046, .016], .02); me([(-.25, -.82, -.575), (0, -.955, -.635), (.25, -.82, -.575)], [.018, .062, .018], .02); me([(-.31, -.83, -.555), (0, -1.01, -.56), (.31, -.83, -.555)], [.010, .012, .010], .012, creuse=True)
    [me([(s*.80, .02, .20), (s*.90, .10, .06), (s*.80, .02, -.16)], [.05, .06, .04], .03) for s in S2]
    return P, c, e, me
def masque(g):   # le vieux dieu des mers : la barbe et les cheveux en vagues
    P, c, e, me = visage_(g, (0, 0, .60), .235)
    for s in S2:
        for i in range(7): t = i/6; a = -.30-1.5*t; me([(s*(.10+.12*i*.6), -.55+.3*t, 1.05-.12*t), (s*(.62+.34*t), -.45+.2*t, 1.25-.35*t), (s*(1.05+.12*sin(i*2)), -.25, .90-.42*i*.5), (s*(.95+.25*(i % 2)), -.20, .45-.40*i*.6)], [.10, .13, .11, .03], .05)
        for i in range(6): x = .10+.14*i; me([(s*x*.9, -.72+.5*x, -.72+.35*x), (s*(x+.10), -.78+.5*x, -1.15+.2*x), (s*(x*.7+.02), -.62+.4*x, -1.60+.5*x), (s*(x*1.1+.10), -.55+.3*x, -2.05+.75*x)], [.10, .13, .10, .03], .05)
        me([(s*.03, -.98, -.47), (s*.30, -.90, -.56), (s*.55, -.62, -.78), (s*.62, -.60, -.95)], [.045, .075, .05, .015], .03)
def sirene(g, homme=1):   # le triton : le torse, la barbe, la conque ; la queue s'enroule sur le socle
    c, e, me = g.cone, g.ell, g.meche; me([(0, .02, .50), (.02, .03, .36), (.14, .0, .22), (.10, -.12, .10), (-.12, -.15, .07), (-.24, -.02, .08), (-.16, .13, .08), (.06, .17, .07), (.24, .10, .10), (.33, .02, .22), (.31, .0, .34)], [.105, .112, .110, .098, .085, .075, .066, .055, .043, .032, .016], .02, 9)
    for s in S2: me([(.31, 0, .33), (.31+s*.06, -.02, .41), (.31+s*.13, -.02, .43)], [.02, .032, .006], .012, plat=(1, .5))
    for i in range(7): t = i/6; a = pi*(.25+.25*i); me([(.11*cos(a), .02-.10*sin(a) if sin(a) > 0 else .02-.09*sin(a), .50), (.15*cos(a), .02-.14*sin(a), .43), (.17*cos(a), .02-.16*sin(a), .385)], [.026, .030, .006], .012)
    e((0, .01, .56), (.105, .078, .085), .04); c((0, .01, .58), (0, -.002, .70), .098, .125, .04, plat=(1, .72)); [e((s*.062, -.066, .715), (.066, .036, .045), .02) for s in S2]; [e((s*.028, -.078, .60+.036*i), (.026, .012, .016), .010) for s in S2 for i in range(3)]; [e((s*.150, .0, .755), (.052, .050, .050), .03) for s in S2]; c((0, .01, .76), (0, -.005, .84), .046, .040, .03)
    me([(.155, 0, .755), (.235, -.02, .665), (.150, -.135, .72), (.085, -.155, .80)], [.044, .037, .030, .022], .015); me([(-.155, 0, .755), (-.235, -.01, .64), (-.225, -.09, .54)], [.044, .037, .024], .015); e((.075, -.155, .815), (.028, .026, .026), .012); e((-.225, -.10, .525), (.026, .030, .028), .012)
    P, c2, e2, me2 = visage_(g, (0, -.012, .895), .070)
    for s in S2:
        for i in range(6): t = i/5; me2([(s*(.08+.1*i), -.6+.32*i*.6, 1.08-.10*t), (s*(.80+.1*t), -.35+.5*t, .75-.2*t), (s*(.95+.2*(i % 2)), -.05+.5*t, -.10), (s*(1.15-.1*t), .10+.45*t, -.95-.2*(i % 3))], [.13, .16, .15, .04], .07)
        if homme:
            for i in range(4): x = .10+.17*i; me2([(s*x, -.80+.4*x, -.80+.4*x), (s*(x+.08), -.80+.4*x, -1.25+.3*x), (s*x*.8, -.70+.4*x, -1.75+.6*x)], [.13, .14, .04], .06)
    me([(.07, -.17, .875), (.06, -.185, .80), (.11, -.20, .745), (.17, -.19, .75)], [.016, .034, .050, .058], .012); [me([(.06+.02*i, -.215+.004*i, .80-.02*i), (.10+.02*i, -.24, .78-.02*i)], [.008, .008], .006) for i in range(4)]
def pieuvre(g):
    g.ell((0, 0, .62), (.20, .13, .24), .04); g.ell((0, -.05, .42), (.15, .10, .10), .05); [g.ell((s*.085, -.13, .45), (.034, .028, .034), .01) for s in S2]
    for i in range(8): s = S2[i % 2]; t = (i//2)/3; g.meche([(s*.06, -.04, .38), (s*(.20+.12*t), -.05, .30-.10*t+.1*(t < .3)), (s*(.42-.12*t), -.05, .20+.34*(1-t)-.14*t), (s*(.46-.24*t), -.05, .42*(1-t)+.02), (s*(.36-.20*t), -.05, .36*(1-t)+.05)], [.058, .05, .038, .024, .010], .012, 8)
def poisson(g): g.meche([(-.34, 0, .5), (0, 0, .52), (.36, 0, .5)], [.05, .17, .05], .02, 8, plat=(1, .6)); [g.meche([(-.32, 0, .5), (-.52, 0, .5+s*.18)], [.04, .03], .02, plat=(1, .5)) for s in S2]; g.meche([(.05, 0, .66), (-.10, 0, .80), (-.2, 0, .74)], [.05, .035, .01], .02, plat=(1, .5)); g.ell((.24, -.08, .54), (.025, .02, .025), .005)
motif('hippo', (-.95, -.24, -.05), (.65, .24, 1.05), .014, 1500, hippo); motif('dauphin', (-.85, -.28, -.08), (.62, .28, .98), .015, 800, dauphin); motif('masque', (-.42, -.42, -.02), (.42, .30, 1.02), .011, 3000, masque); motif('triton', (-.36, -.34, -.05), (.48, .28, 1.06), .0075, 9000, sirene); [MO.__setitem__('tritonp'+q, tuple(np.array(a) for a in reduire(*MO['triton'], N_(nf, nf//3)))) for q, nf in (('', 2400), ('1', 1300), ('2', 700))]; motif('pieuvre', (-.62, -.22, -.08), (.62, .18, .92), .014, 1300, pieuvre); motif('poisson', (-.62, -.16, .2), (.46, .16, .92), .02, 320, poisson)
def coquille(x, y, z, h, m, rz=0, n=None, cr=.30, bas=0):   # la coquille Saint-Jacques, côtes et charnière, debout, tournée vers -y
    n = n or N_(11, 7); gr = h > 1.8 and not LEG; A = np.linspace(-1.28, 1.28, n*(4 if gr else 2)+1); R = np.linspace(0, 1, 7 if gr else 4)
    with G.at(x, y, z, rz=rz, rx=bas): nappe([[(h*(.06+.94*r)*sin(a)*.92, -h*cr*(sin(pi*min(1, r*.95)**.8)*.8+.05)-h*.045*r*cos(a*n*pi/1.28), h*(.02+.96*r*(1+.035*cos(a*n*pi/1.28)*r))*cos(a)*.98+h*.02) for a in A] for r in R], m, vers=(0, -1, 0), L=999); bx(-h*.20, h*.20, -h*.10, h*.02, -h*.02, h*.10, m, .02*h, 999)
def trident(x, y, z, h, m, r=.02, orn=1):   # debout, h : la longueur ; les pointes barbelées
    lathe(x, y, z, [(0, 0), (r*h*.9, 0), (r*h, h*.02), (r*h, h*.74), (r*h*1.9, h*.75), (r*h*2.2, h*.765), (r*h*1.2, h*.785), (r*h*1.2, h*.80)], m, N_(12, 7), 999)
    for s in S2: lisr([(x, y, z+h*.80), (x+s*h*.055, y, z+h*.80), (x+s*h*.088, y, z+h*.845), (x+s*h*.082, y, z+h*.93)], [r*h*1.0, r*h*1.1, r*h*.95, r*h*.7], m, N_(8, 5), 4)
    for dx, z0, z1 in ((0, .80, 1.), (.082, .92, .975), (-.082, .92, .975)): X = x+dx*h; tube([(X, y, z+h*z0), (X, y, z+h*(z1-.045))], r*h*.75, m, N_(8, 5)); G.add([(X-h*.022, y, z+h*(z1-.055)), (X, y-h*.010, z+h*(z1-.05)), (X+h*.022, y, z+h*(z1-.055)), (X, y+h*.010, z+h*(z1-.05)), (X, y, z+h*z1)], [np.array([[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]), np.array([[3, 2, 1, 0]])], m, L=999)
def flots(P0, d, l, n, h, m, no, r=.09):   # la frise des flots : n vagues enroulées sur la longueur l, contre une face de normale no
    d, no = A_(*d), A_(*no); p = l/n; A = np.linspace(0, 1, N_(9, 5))
    for i in range(n):
        o = A_(*P0)+d*p*i; Q = [o+d*p*(.0+.62*t)+A_(0, 0, h*(.10+.78*t**1.7)) for t in np.linspace(0, 1, 3)]+[o+d*p*(.70+.24*(1-.62*u)*sin(u*4.9))+A_(0, 0, h*(.62+.30*(1-.62*u)*cos(u*4.9))) for u in A[1:]]; tube([q+no*r*h*.5 for q in Q], np.linspace(1.25, .55, len(Q))*r*h, m, 4 if not LEG else 5, 999)
def flots_r(R, z, n, h, m, r=.09, a0=0, a1=TAU, dedans=False):   # la même, sur un cercle
    for i in range(n): a = a0+(a1-a0)*(i+.5)/n; w = (a1-a0)*R/n; s = -1 if dedans else 1; flots((R*cos(a)+sin(a)*w/2, R*sin(a)-cos(a)*w/2, z), (-sin(a), cos(a), 0), w, 1, h, m, (s*cos(a), s*sin(a), 0), r)
def anneau(prof, m, seg=64, a0=None, a1=None, L=None):   # une moulure circulaire : prof [(rayon, z)] de bas en haut, le dehors devant
    f = a0 is None; A = np.linspace(0, TAU, N_(seg, max(12, seg*5//9))+1)[:-1] if f else np.linspace(a0, a1, N_(seg, max(4, seg//2))+1); n = len(A); V = np.array([(r*cos(a), r*sin(a), z) for r, z in prof for a in A]); F = [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for j in range(len(prof)-1) for i in range(n if f else n-1)]; G.add(V, [np.array(F)], m, L=L)
def ecailles(R, z, n, rang, m, h=None, pt=None):   # le dôme d'écailles : R(t) rayon, z(t) hauteur, t de 0 à 1
    rang = N_(rang, rang*3//5); n = N_(n, n*3//5)
    anneau([(R(t)*.985, z(t)) for t in np.linspace(0, 1, N_(9, 6))], m, n)
    for j in range(rang):
        t0, t1 = j/rang, (j+1.45)/rang
        if t1 > 1.08: break
        nj = max(6, int(n*max(.25, R(t0)/R(0)))); w = TAU/nj*.54
        for i in range(nj):
            a = TAU*(i+.5*(j % 2))/nj; p = lambda t, da, e: (max(.02, R(min(1, t))+e)*cos(a+da), max(.02, R(min(1, t))+e)*sin(a+da), z(min(1, t))); e = .045*R(0)*.5
            G.add([p(t1, 0, .0), p(t0+.55*(t1-t0), -w, e*.4), p(t0+.18*(t1-t0), -w*.72, e*.9), p(t0, 0, e*1.35), p(t0+.18*(t1-t0), w*.72, e*.9), p(t0+.55*(t1-t0), w, e*.4), p(t0+.45*(t1-t0), 0, e*1.15)], [np.array([[6, 0, 1], [6, 1, 2], [6, 2, 3], [6, 3, 4], [6, 4, 5], [6, 5, 0]])], m, L=999, ang=50)
def bloc(x, y, z, a, b, c, m='mu', jeu=.08, rz=0, rx=0, ry=0):   # un bloc taillé, aux arêtes cassées
    with G.at(x, y, z, rz=rz, rx=rx, ry=ry): bx(-a/2, a/2, -b/2, b/2, 0, c, m, min(a, b, c)*(.06+jeu*rg.random()), 999)
def pan(l, h, z0, m, no=8., haut=None):   # un parement tendu, face vers -y, à y = 0, x de -l/2 à l/2
    nx, nz = max(2, int(l/N_(2.4, 5)))+1, max(2, int(h/N_(2.4, 5)))+1; nappe([[(x, 0, z0+h*t) for x in np.linspace(-l/2, l/2, nx)] for t in np.linspace(0, 1, nz)], m, vers=(0, -1, 0))
def baie(cx, zb, w, hs, y, pr, m, fond_, cadre='ms', lat=True, cote=1):   # une baie cintrée posée sur un mur (y : le nu, vers -y) : le cadre saillant, l'ébrasement, le fond qui brille ou s'enfonce, la grille d'or
    n = N_(11, 6); A = np.linspace(0, pi, n); C = [(cx+w, zb)]+[(cx+w*cos(a), hs+w*sin(a)) for a in A]+[(cx-w, zb)]; e = w*.24
    O = lambda q: [(cx+w+q, zb)]+[(cx+(w+q)*cos(a), hs+(w+q)*sin(a)) for a in A]+[(cx-w-q, zb)]
    nappe([[(x, y-d, z) for x, z in O(q)] for q, d in ((e, 0), (e, pr), (e*.62, pr*1.15), (e*.45, pr*.8), (0, pr*.8), (0, .03))], cadre, vers=None if False else (0, -1, 0)); G.add([(cx, y-.03, (zb+hs)/2)]+[(x, y-.03, z) for x, z in C], [np.array([[0, i+2, i+1] for i in range(len(C)-1)]+[[0, 1, len(C)]])], fond_, L=999)
    bx(cx-w-e*1.3, cx+w+e*1.3, y-pr*1.7, y, zb-e*.7, zb, cadre, .04*w, 999); boule(cx, y-pr*1.05, hs+w+e*.5, e*.75, 'or', nu=N_(10, 6), nv=N_(7, 4))
    if lat and not LEG:
        for i in (-1, 0, 1): x = cx+i*w*.5; tube([(x, y-.10*w, zb), (x, y-.10*w, hs+(w*w-(x-cx)**2)**.5)], w*.035, 'or', 5, 999)
        for q in np.linspace(zb+w*.6, hs, max(2, int((hs-zb)/(w*1.1)))): tube([(cx-w, y-.10*w, q), (cx+w, y-.10*w, q)], w*.03, 'or', 5, 999)
def grecque(x0, x1, y, z, h, m, n=None):   # la grecque, sur une face vers -y
    n = n or max(1, round((x1-x0)/(h*1.5))); p = (x1-x0)/n; e = h*.10
    for i in range(n):
        X = x0+p*i; Q = [(0, 0), (.80, 0), (.80, 1), (.25, 1), (.25, .38), (.52, .38), (.52, .68)]
        for (a, b), (c, d) in zip(Q, Q[1:]): bx(X+min(a, c)*p-e, X+max(a, c)*p+e, y-e*1.4, y, z+min(b, d)*(h-2*e), z+max(b, d)*(h-2*e)+2*e, m, 0.01, 999)
def entab(R4, z, h, m='ms', fr='la', flot=None, haut=1.):   # l'entablement d'un rectangle (coins dans le sens inverse des aiguilles) : l'architrave à trois bandeaux, la frise de lapis, la corniche
    tour(R4, [(0, z), (0, z+h*.17), (.05*haut, z+h*.17), (.05*haut, z+h*.34), (.10*haut, z+h*.34), (.10*haut, z+h*.44), (.17*haut, z+h*.46), (.17*haut, z+h*.50), (.04*haut, z+h*.50)], m, 4.); tour(R4, [(.04*haut, z+h*.50), (.04*haut, z+h*.80)], fr, 4.); tour(R4, [(.04*haut, z+h*.80), (.16*haut, z+h*.82), (.20*haut, z+h*.87), (.46*haut, z+h*.88), (.48*haut, z+h*.96), (.56*haut, z+h), (0, z+h)], m, 4.)
RC = lambda a0, a1, b0, b1: [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]
# ------------------------------------------------------------------ les pièces
def colonne(loin=False):   # 10 m : la plinthe, le tore, le fût cannelé et galbé, le chapiteau aux coquilles et aux volutes d'écume
    bx(-.95, .95, -.95, .95, 0, .34, 'ms', .04, 999); s = N_(24, 12) if not loin else 10; lathe(0, 0, .34, [(.93, 0), (.95, .10), (.86, .20), (.78, .24), (.80, .34), (.74, .42)] if not loin else [(.93, 0), (.76, .42)], 'ms', s, 999)
    if loin: lathe(0, 0, .7, [(.70, 0), (.60, 8.1), (.60, 8.3), (.92, 9.0), (.92, 9.3)], 'mb', s, 999); return
    nc = N_(20, 12); A = np.linspace(0, TAU, nc*N_(4, 2), endpoint=False); T = (0, .02, .3, .65, .97, 1.) if not LEG else (0, .4, 1.); R = lambda t: .70-.12*t**1.6
    nappe([[(R(t)*(1-(.075 if .01 < t < .99 else 0)*abs(sin(a*nc/2))**.7)*cos(a), R(t)*(1-(.075 if .01 < t < .99 else 0)*abs(sin(a*nc/2))**.7)*sin(a), .76+7.85*t) for a in A] for t in T], 'mb', ferme=True, vers='dehors', L=999)
    lathe(0, 0, 8.55, [(.58, 0), (.67, .05), (.67, .12), (.59, .17), (.60, .30), (.70, .70), (.86, 1.0)], 'or' if False else 'ms', s, 999); lathe(0, 0, 8.55, [(.60, .02), (.685, .05), (.685, .12), (.60, .15)], 'or', s, 999, ferme=False)
    if not LEG:
        for k in range(8): a = k*pi/4; coquille(.60*cos(a), .60*sin(a), 8.70, .62 if k % 2 else .80, 'ms', rz=a+pi/2, n=5, cr=.22)
        for k in range(4):
            a = pi/4+k*pi/2; e = A_(cos(a), sin(a), 0); Q = [e*(.62+.32*t)+A_(0, 0, 8.95+.40*t) for t in (0, .5)]+[e*(1.02+.16*(1-.7*u)*cos(1.9-u*7.5))+A_(0, 0, 9.33+.16*(1-.7*u)*sin(1.9-u*7.5)) for u in np.linspace(0, 1, 11)]; tube(Q, np.linspace(.085, .05, len(Q)), 'ms', 5, 999); boule(*(e*1.02+A_(0, 0, 9.33)), .06, 'or', nu=6, nv=4)
    bx(-.98, .98, -.98, .98, 9.56, 10., 'ms', .05, 999); LEG or [pose('poisson', .985*cos(a), .985*sin(a), 9.60, .34, 'or', rz=a+pi/2, pl=.4) for a in np.arange(4)*pi/2]
def brisee():
    bx(-.95, .95, -.95, .95, 0, .34, 'mv', .08, 999); s = N_(24, 12); lathe(0, 0, .34, [(.93, 0), (.95, .10), (.86, .20), (.78, .24), (.80, .34), (.72, .42)], 'mv', s, 999); nc = N_(20, 12); A = np.linspace(0, TAU, nc*N_(4, 2), endpoint=False)
    H = lambda a: 4.6+.55*sin(a+1)+.35*sin(3*a)+.18*sin(7*a+2); nappe([[((.70-.05*t)*(1-.075*abs(sin(a*nc/2))**.7)*cos(a), (.70-.05*t)*(1-.075*abs(sin(a*nc/2))**.7)*sin(a), .76+(H(a)-.76)*t) for a in A] for t in (0, .5, 1)]+[[(.30*cos(a), .30*sin(a), H(a)*.5+2.3+.18*sin(5*a)) for a in A]]+[[(.01*cos(a), .01*sin(a), 4.5) for a in A]], 'mv', ferme=True, vers='dehors', L=999)
def tambours():   # la colonne couchée, 8 m le long de x : les tambours ont roulé
    nc = N_(20, 10); A = np.linspace(0, TAU, nc*N_(4, 2), endpoint=False)
    for x, l, y, rz, r in ((-3.1, 2.1, .05, .04, .72), (-.7, 2.2, -.10, -.09, .70), (1.7, 1.9, .16, .16, .68), (3.7, 1.2, -.35, .6, .66)):
        with G.at(x, y, r*.72, rz=rz, ry=pi/2): nappe([[(r*q*(1-(.075 if 0 < abs(z) < .49*l and q == 1 else 0)*abs(sin(a*nc/2))**.7)*cos(a), r*q*(1-.075*abs(sin(a*nc/2))**.7*(q == 1))*sin(a), z) for a in A] for q, z in ((.05, -l/2), (.93, -l/2), (1, -l/2+.06), (1, l/2-.06), (.93, l/2), (.05, l/2))], 'mv', ferme=True, vers='dehors', L=999)
def fronton(w, h, y, groupe=1):   # le triangle, face vers -y (l'arête basse à z = 0, la demi-largeur w) : le tympan de lapis, les rampants, la scène
    G.add([(-w, y+.02, 0), (w, y+.02, 0), (0, y+.02, h)], [np.array([[0, 1, 2]])], 'la'); e = .34*h/4.5
    for s in S2:
        a = A_(s*w*1.02, 0, 0); b = A_(0, 0, h*1.02); no = A_(s*h, 0, w); no = no/np.linalg.norm(no); nappe([[tuple(p+no*o+A_(0, y-d, 0)) for p in (a, a*.5+b*.5, b)] for o, d in ((-e*1.5, 0), (-e*1.5, .5*e), (-e*.5, .6*e), (-e*.35, 1.3*e), (e*.5, 1.5*e), (e*.7, 1.9*e), (e*1.1, 1.9*e), (e*1.1, 0))], 'ms', vers=(0, -1, 0), L=999)
    if groupe:
        coquille(0, y-.05, h*.05, h*.62, 'na', cr=.18, n=9); pose('masque', 0, y-h*.10, h*.12, h*.50, 'ms', pl=.8)
        for s in S2:
            pose('hippo', s*w*.40, y-h*.05, h*.04, h*.50, 'ms', mir=s > 0, pl=.8); LEG or (pose('dauphin', s*w*.66, y-h*.03, h*.03, h*.27, 'ms', mir=s < 0), coquille(s*w*.80, y-.02, h*.03, h*.12, 'or', n=5), pose('poisson', s*w*.21, y-h*.04, h*.42, h*.18, 'or', mir=s > 0))
def tuiles(w, h, x0, x1, z, dech=0):   # les deux versants de marbre et leurs couvre-joints, les antéfixes en coquille ; la longueur suit x
    n = N_(int((x1-x0)/1.55), int((x1-x0)/4))
    for s in S2:
        nappe([[(x, s*w*(1-t)*1.03, z+h*t) for x in np.linspace(x0, x1, N_(9, 4))] for t in np.linspace(0, 1, N_(5, 2))], 'mb' if not dech else 'mv', vers=(0, s*h, w), L=999)
        for i in range(n+1):
            x = x0+(x1-x0)*i/n; q = 1. if not dech else rg.uniform(.35, 1.); tube([(x, s*w*1.05, z+.10), (x, s*w*(1-q), z+h*q+.12)], .12, 'ms' if not dech else 'mv', 5, 999)
            if not LEG and i % 2 == 0: coquille(x, s*w*1.05, z-.05, .75, 'ms', rz=pi if s > 0 else 0, n=5, cr=.2)
    if not dech: tube([(x0, 0, z+h+.10), (x1, 0, z+h+.10)], .20, 'ms', 6, 999); LEG or [boule(x, 0, z+h+.38, .17, 'or', nu=7, nv=5) for x in np.linspace(x0+1, x1-1, 13)]
def cella(x0, x1, w2, z0, h):   # la chambre du dieu : la porte ouverte, au fond la lumière ; les murs restent plats (les fresques s'y peignent)
    nappe_ = lambda a, b, vers, m='ma': nappe([[tuple(A_(*a)*(1-u)+A_(*b)*u+A_(0, 0, z0+h*t)) for u in np.linspace(0, 1, N_(7, 3))] for t in np.linspace(0, 1, N_(5, 2))], m, vers=vers)
    for s in S2: nappe_((x0, s*w2, 0), (x1, s*w2, 0), (0, s, 0)); nappe_((x1, s*1.35, 0), (x1, s*w2, 0), (1, 0, 0))
    nappe_((x0, -w2, 0), (x0, w2, 0), (-1, 0, 0)); nappe([[(x1, y, z) for y in (-1.35, 1.35)] for z in (z0+6.2, z0+h)], 'ma', vers=(1, 0, 0)); tour(RC(x0, x1, -w2, w2), [(.0, z0+h-1.1), (.05, z0+h-1.1), (.07, z0+h-.25), (.3, z0+h-.1), (.3, z0+h), (0, z0+h)], 'la', 4.)
    for s in S2: nappe([[(x, s*1.35, z) for x in (x1-3.4, x1)] for z in (z0, z0+6.2)], 'ma', vers=(0, -s, 0)); bx(x1-1.1, x1-.05, s*1.30-.05*(s > 0), s*1.30+.05*(s < 0), z0, z0+6.1, 'br', .02, 999); LEG or [bx(x1-.95, x1-.2, s*1.24-.03, s*1.24+.03, z0+.5+1.9*k, z0+2.1+1.9*k, 'or', .02, 999) for k in range(3)]; bx(x1-.05, x1+.34, s*1.72-.36, s*1.72+.36, z0, z0+6.3, 'ms', .05, 999)
    nappe([[(x, y, z0+6.2) for y in (-1.35, 1.35)] for x in (x1-3.4, x1)], 'ma', vers=(0, 0, -1)); G.add([(x1-3.4, -1.35, z0), (x1-3.4, 1.35, z0), (x1-3.4, 1.35, z0+6.2), (x1-3.4, -1.35, z0+6.2)], [np.array([[0, 1, 2, 3]])], 'lu', L=999)
    bx(x1-.05, x1+.55, -2.5, 2.5, z0+6.2, z0+7.0, 'ms', .06, 999); coquille(x1+.30, 0, z0+7.0, 1.5, 'or', rz=pi/2, n=9, cr=.2); pose('tritonp', x1-2.6, 0, z0, 3.6, 'or', rz=pi/2)
def temple(d=28., w=18.):
    for k in range(3):   # les trois degrés, chacun recoupé en marches devant
        a, b = d/2+3-.75*k, w/2+3-.75*k; tour(RC(-a, a, -b, b), [(0, -3.2 if k == 0 else .8*k-.02), (.0, .8*k+.62), (.07, .8*k+.66), (.07, .8*k+.80), (-.8, .8*k+.80)], 'ma' if k == 0 else 'mb', 4.)
    nappe([[(x, y, 1.6) for x in np.linspace(-d/2-.8, d/2+.8, N_(15, 6))] for y in np.linspace(-w/2-.8, w/2+.8, N_(11, 5))], 'mb', vers=(0, 0, 1)); [bx(d/2+.5, d/2+3.2+.42*j, -2.6-.02*j, 2.6+.02*j, -1.2, 1.36-.26*j, 'mb', .03, 999) for j in range(6)]
    cella(-.37*d, .25*d, .28*w, 1.6, 9.6); z = 11.6; a, b = d/2+1, w/2+1; entab(RC(-a, a, -b, b), z, 1.55)
    for s in S2: G.add([(-a, s*b, z), (a, s*b, z), (a, s*(b-2), z), (-a, s*(b-2), z)], [np.array([[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0]])[:, ::-1]], 'ms'); G.add([(s*a, -b+2, z), (s*a, b-2, z), (s*(a-2), b-2, z), (s*(a-2), -b+2, z)], [np.array([[0, 1, 2, 3] if s > 0 else [3, 2, 1, 0]])[:, ::-1]], 'ms')
    nappe([[(x, y, z+.35) for x in np.linspace(-a+1, a-1, N_(11, 4))] for y in np.linspace(-b+1, b-1, N_(9, 3))], 'la', vers=(0, 0, -1))
    if not LEG:   # le plafond à caissons, une étoile d'or dans chacun
        for i in range(10): x = -d/2+d*i/9; bx(x-.22, x+.22, -b+1, b-1, z+.02, z+.36, 'ms', .02, 999)
        for y in [s*q for s in S2 for q in (w*.36, w*.5)]+[0]: bx(-a+1, a-1, y-.22, y+.22, z+.02, z+.36, 'ms', .02, 999)
        [boule(-d/2+d*(i+.5)/9, s*w*.43, z+.33, .28, 'or', (1, 1, .3), 8, 4) for i in range(9) for s in S2]
        for s in S2: flots((-a if s < 0 else a, s*(b+.05), z+.80), (1 if s < 0 else -1, 0, 0), 2*a, 24, .42, 'or', (0, s, 0)); flots((s*(a+.05), -b if s > 0 else b, z+.80), (0, 1 if s > 0 else -1, 0), 2*b, 16, .42, 'or', (s, 0, 0))
    else: tour(RC(-a, a, -b, b), [(.05, z+.92), (.09, z+.96), (.09, z+1.08), (.05, z+1.12)], 'or', 9.)
    h = w*.26
    for s in S2:
        with G.at(s*a, 0, z+1.55, rz=s*pi/2): fronton(b, h, 0, 1)
        with G.at(s*(a+.4), 0, z+1.55+h, rz=s*pi/2): coquille(0, 0, .2, 2.3, 'or', n=9, cr=.15); LEG or [pose('dauphin', q*b*.96, .2, -h+.35, 1.7, 'or', mir=q > 0) for q in S2]
    tuiles(b, h, -a-.3, a+.3, z+1.62)
def temple_r(d=30., w=20.):
    for k in range(3): a, b = d/2+3-.75*k, w/2+3-.75*k; tour(RC(-a, a, -b, b), [(0, -3.2 if k == 0 else .8*k-.02), (.0, .8*k+.62), (.07, .8*k+.66), (.07, .8*k+.80), (-.8, .8*k+.80)], 'mu' if k == 0 else 'mv', 4.)
    nappe([[(x, y, 1.6+.10*sin(x*.7+y)*sin(y*.6)) for x in np.linspace(-d/2-.8, d/2+.8, N_(15, 6))] for y in np.linspace(-w/2-.8, w/2+.8, N_(11, 5))], 'mv', vers=(0, 0, 1)); x0, x1, w2 = -.37*d, .25*d, .28*w
    def mur_(p, q, f):   # un mur de grands blocs, ébréché
        p, q = A_(*p), A_(*q); l = np.linalg.norm(q-p); n = int(l/N_(2.0, 3.2)); u = (q-p)/l; rz = math.atan2(u[1], u[0])
        for i in range(n):
            H = f((i+.5)/n)*(.75+.5*rg.random()); z = 1.6
            while z < 1.6+H: hb = N_(1.5, 2.4); c = p+u*(l*(i+.5)/n+(.35 if int(z/1.5) % 2 else -.2)); bloc(c[0], c[1], z, l/n*1.02, .9, hb*.99, 'mu', .05, rz=rz); z += hb
    [mur_((x0, s*w2, 0), (x1, s*w2, 0), lambda t: 2+7.5*t**1.3) for s in S2]; mur_((x0, -w2, 0), (x0, w2, 0), lambda t: 1.6); [mur_((x1, s*1.8, 0), (x1, s*w2, 0), lambda t: 8.5) for s in S2]; bx(x1-.4, x1+.5, -2.6, 2.6, 1.6+7.4, 1.6+8.3, 'mv', .06, 999); coquille(x1+.5, 0, 9.9, 1.4, 'mv', rz=pi/2)
    z = 11.6; a, b, c0 = d/2+1, w/2+1, .02*d; entab(RC(c0, a, -b, b), z, 1.55, 'mv', 'la'); nappe([[(x, y, z+.1) for x in np.linspace(c0, a-.2, 7)] for y in np.linspace(-b+.2, b-.2, 7)], 'mv', vers=(0, 0, -1)); h = w*.26
    LEG or [flots((s*0+(c0 if s < 0 else a), s*(b+.05), z+.80), (1 if s < 0 else -1, 0, 0), a-c0, 12, .42, 'or', (0, s, 0)) for s in S2]; LEG or flots((a+.05, -b, z+.80), (0, 1, 0), 2*b, 18, .42, 'or', (1, 0, 0))
    with G.at(a, 0, z+1.55, rz=pi/2): fronton(b, h, 0, 1)
    tuiles(b, h, c0+1.5, a+.3, z+1.62, 1)
    for i in range(N_(34, 12)): t = rg.random(); bloc(-d*.5+rg.random()*d*.55, (rg.random()-.5)*w*1.5, rg.uniform(-.3, 1.5) if False else 1.45, rg.uniform(.7, 2.6), rg.uniform(.6, 1.5), rg.uniform(.5, 1.3), 'mv', .1, rg.random()*3, rg.uniform(-.3, .3), rg.uniform(-.3, .3))
    with G.at(-d*.30, w*.72, .1, rz=.35, rx=.3): bx(-d*.22, d*.22, -1.2, 1.2, 0, 1.5, 'mv', .12, 999); LEG or flots((-d*.22, -1.22, .5), (1, 0, 0), d*.44, 10, .5, 'or', (0, -1, 0))
def rotonde():
    anneau([(8.6, -3), (8.6, .28), (8.25, .30), (8.25, .62), (7.9, .64), (7.9, .98), (7.6, 1.0), (7.55, 1.5), (7.62, 1.6), (7.0, 1.6), (3.0, 1.62), (.02, 1.62)], 'mb', 56); LEG or [boule(6.95*cos(a), 6.95*sin(a), 1.62, .16, 'la', (1, 1, .2), 6, 3) for a in np.arange(60)*TAU/60]
    anneau([(5.35, 10.1), (6.85, 10.1), (6.85, 10.35), (6.93, 10.36), (6.93, 10.55), (7.0, 10.57), (7.0, 10.62), (6.88, 10.63)], 'ms', 56); anneau([(6.88, 10.63), (6.88, 11.15)], 'la', 56); anneau([(6.88, 11.15), (7.05, 11.18), (7.35, 11.25), (7.38, 11.42), (6.5, 11.5), (6.3, 11.9)], 'ms', 56); flots_r(6.9, 10.66, N_(40, 20), .44, 'or'); LEG or [coquille(7.15*cos(a), 7.15*sin(a), 11.4, .85, 'ms', rz=a+pi/2, n=5, cr=.2) for a in np.arange(20)*TAU/20]
    R = lambda t: 6.25*max(0, 1-t**2.2)**.5+.30*t; Z = lambda t: 11.8+6.0*t; ecailles(R, Z, 40, 13, 'or'); T = np.linspace(0, 1, N_(7, 4)); anneau([(5.35, 10.1)]+[(max(.02, 5.35*(1-t**2.2)**.5), 10.6+5.6*t) for t in T], 'la', 40, L=9)
    F = G.objs[G.cur][-1]; G.objs[G.cur][-1] = (F[0], F[1][:, ::-1], F[2], F[3], F[4])   # (le ciel de lapis, vu d'en bas)
    if not LEG: [boule(R_*.97*cos(a), R_*.97*sin(a), 10.6+5.6*t-.05, .10, 'or', (1, 1, .5), 5, 3) for t in (.18, .38, .58, .76) for R_ in (5.35*(1-t**2.2)**.5,) for a in np.arange(int(18*(1-t)+4))*TAU/int(18*(1-t)+4)+t*3]
    lathe(0, 0, 17.6, [(.9, 0), (.95, .2), (.45, .45), (.40, .8), (.62, 1.0), (.62, 1.15), (.2, 1.3), (.12, 2.2), (.0, 2.5)], 'or', 14, 999); LEG or [pose('hippo', .9*cos(a), .9*sin(a), 17.55, .8, 'or', rz=a) for a in np.arange(3)*TAU/3]
    lathe(0, 0, 1.6, [(1.9, 0), (1.9, .25), (1.6, .35), (1.0, .8), (.8, 1.5), (.95, 2.0), (1.5, 2.3), (1.55, 2.5)], 'ms', 24, 999); [pose('dauphin', 1.35*cos(a), 1.35*sin(a), 1.9, 1.3, 'br', rz=a) for a in np.arange(3)*TAU/3]
    for a in (0, pi/2, pi, -pi/2): coquille(1.05*cos(a), 1.05*sin(a), 3.9, 1.9, 'na', rz=a+pi/2, n=9, cr=.28, bas=.55)
    boule(0, 0, 5., 1.05, 'lu', nu=N_(20, 12), nv=N_(13, 8))
def obelisque(h=20.):
    bx(-2.4, 2.4, -2.4, 2.4, -2, .55, 'ma', .1, 999); bx(-2., 2., -2., 2., .55, 1.15, 'ms', .08, 999); bx(-1.55, 1.55, -1.55, 1.55, 1.15, 1.7, 'la', .06, 999); b, t = 1.18, .80; H = h-1.7
    G.add([(s*b, q*b, 1.7) for s, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]+[(s*t, q*t, h) for s, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [np.array([[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)])], 'ms'); G.add([(s*t*1.06, q*t*1.06, h) for s, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]+[(0, 0, h+2.3)], [np.array([[i, (i+1) % 4, 4] for i in range(4)])], 'or', L=999)
    for f in range(4):   # les signes d'or, gravés de haut en bas
        with G.at(rz=f*pi/2):
            for k in range(N_(9, 5)):
                u = (k+.5)/N_(9, 5); z = 1.9+H*u; w = b+(t-b)*(z-1.7)/H; y = -w-.01; s = w*.95; q = (k*3+f*2) % 6
                if q == 0: pose('dauphin', 0, y, z-.5*s, s*1.0, 'or', pl=.35)
                elif q == 1: flots((-s*.6, y, z-.2), (1, 0, 0), s*1.2, 2, s*.7, 'or', (0, -1, 0), .12)
                elif q == 2: trident(0, y, z-s*.7, s*1.5, 'or', .04)
                elif q == 3: pose('pieuvre', 0, y, z-s*.5, s*1.05, 'or', pl=.4)
                elif q == 4: coquille(0, y, z-s*.45, s*.95, 'or', n=7, cr=.14)
                else: pose('hippo', .1, y, z-s*.5, s*1.05, 'or', pl=.4)
    if not LEG: [pose('dauphin', q*1.9, s*1.9, 1.1, 1.1, 'br', rz=math.atan2(s, q)) for s in S2 for q in S2]
def brasero():
    lathe(0, 0, 0, [(1.35, -.6), (1.35, .3), (1.15, .42), (.95, .5), (.95, .8), (.6, 1.0), (.34, 1.3), (.30, 2.4), (.42, 3.0), (.62, 3.5)], 'ms', 18, 999); lathe(0, 0, 3.4, [(.42, 0), (.9, .3), (1.55, .85), (1.80, 1.45), (1.92, 1.5), (1.92, 1.66), (1.72, 1.68), (1.45, 1.2), (.7, .85), (.02, .8)], 'br', N_(24, 14), 999, ferme=False); anneau([(1.9, 4.86), (1.97, 4.9), (1.97, 5.05), (1.9, 5.09)], 'or', 24); lathe(0, 0, 4.2, [(1.4, .45), (1.0, .62), (.02, .75)], 'lu', 14, 999, ferme=False)
    [pose('hippo', .62*cos(a), .62*sin(a), .95, 2.1, 'br', rz=a) for a in np.arange(3)*TAU/3+.5]; LEG or [coquille(1.66*cos(a), 1.66*sin(a), 4.3, .55, 'or', rz=a+pi/2, n=5, cr=.2) for a in np.arange(8)*TAU/8]
def porte():   # les pylônes à y = ±18 ; on vient de -x ; le passage entre -12 et 12
    for s in S2:
        with G.at(0, s*18, 0):
            tour(RC(-7.6, 7.6, -7.6, 7.6), [(0, -8), (0, 1.2), (.15, 1.3), (.15, 1.7), (0, 1.8), (-.35, 2.4), (-.35, 2.7), (-1.6, 3.0)], 'ma', 5.); tour(RC(-6, 6, -6, 6), [(0, 3), (0, 33.2)], 'ma', 3.4); tour(RC(-6, 6, -6, 6), [(0, 33.2), (.15, 33.4), (.15, 34), (.4, 34.1), (.4, 34.5), (1., 34.8), (1.1, 35.6), (1.3, 36), (0, 36)], 'ms', 5.)
            for z in (13.2, 23.6): tour(RC(-6, 6, -6, 6), [(0, z), (.35, z+.1), (.35, z+.35), (.1, z+.45), (.1, z+1.35), (.4, z+1.5), (.45, z+1.8), (0, z+1.9)], 'ms', 5.); [flots((-6 if f < 2 else 6, 0, 0), (1, 0, 0), 1, 0, 1, 'or', (0, -1, 0)) for f in ()]
            for f in range(4):
                with G.at(rz=f*pi/2):   # chaque face : la frise d'or, une niche, un relief
                    for z in (13.6, 24.0): flots((-6, -6.12, z+.05), (1, 0, 0), 12, N_(12, 7), .75, 'or', (0, -1, 0), .10)
                    if f == 1: continue
                    pose('hippo', .6, -6.05, 25.7, 5.6, 'ms', pl=.6); LEG or [coquille(q*4.5, -6.02, 30.9, 1.3, 'or', n=7, cr=.2) for q in S2]
                    if f % 2 == 0: pose('pieuvre', 0, -6.05, 15.8, 6.4, 'ms', pl=.6); baie(0, 4.2, 2.1, 9.2, -6, .35, 'ms', 'lu')
            # la niche du triton, tournée vers le large (-x) et vers la cité (+x)
            for e in S2:
                with G.at(e*6, 0, 0, rz=e*pi/2): baie(0, 3.6, 3.0, 9.4, 0, .4, 'ms', 'la', lat=False); bx(-2.6, 2.6, -2.2, 0, 2.6, 4.2, 'ms', .1, 999); pose('triton', 0, -1.35, 4.2, 9.3, 'ms', mir=s*e > 0)
            for e in S2:   # les grandes colonnes d'angle
                for q in S2:
                    with G.at(e*6.75, q*4.6, 2.9):
                        A = np.linspace(0, TAU, N_(64, 20), endpoint=False); lathe(0, 0, 0, [(1.35, 0), (1.38, .5), (1.15, .8), (1.22, 1.1), (1.02, 1.4)], 'ms', 18, 999); nappe([[((.98-.16*t)*(1-.08*abs(sin(a*8))**.7)*cos(a), (.98-.16*t)*(1-.08*abs(sin(a*8))**.7)*sin(a), 1.4+27.2*t) for a in A] for t in np.linspace(0, 1, N_(9, 4))], 'mb', ferme=True, vers='dehors', L=999); lathe(0, 0, 28.5, [(.85, 0), (1.02, .1), (1.02, .3), (.88, .4), (.95, 1.), (1.35, 1.9)], 'or', 18, 999); LEG or [coquille(.95*cos(a), .95*sin(a), 29.1, 1.2, 'ms', rz=a+pi/2, n=5, cr=.2) for a in np.arange(8)*TAU/8]; bx(-1.35, 1.35, -1.35, 1.35, 30.3, 31.1, 'ms', .06, 999)
    n = N_(28, 14); A = np.linspace(0, pi, n+1); zc = 36   # l'arc : l'intrados à caissons, les claveaux
    for e in S2:
        O = [(12*cos(a), zc+12*sin(a)) for a in A]; E_ = [(max(-24, min(24, 24*cos(a)*1.5)), 50 if .55 < a < 2.6 else zc+14*min(1, sin(a)*2.0)) for a in A]; nappe([[(e*5, y, z) for y, z in O], [(e*5, (y+p)/2, (z+q)/2) for (y, z), (p, q) in zip(O, E_)], [(e*5, p, q) for p, q in E_]], 'ma', vers=(e, 0, 0))
        nappe([[(e*(5+d), (12+r)*cos(a), zc+(12+r)*sin(a)) for a in A] for r, d in ((0, 0), (0, .5), (.35, .6), (.5, .45), (1.3, .45), (1.45, .75), (1.9, .75), (2.0, 0))], 'ms', vers=(e, 0, 0), L=999)
        for i in range(N_(15, 9)): a = pi*(i+.5)/N_(15, 9); boule(e*5.5, 12.9*cos(a), zc+12.9*sin(a), .40, 'or', (.5, 1, 1), 8, 5)
        with G.at(e*5.3, 0, 47.2, rz=e*pi/2): bx(-1.8, 1.8, -1.0, .3, -.6, 3.6, 'ms', .15, 999); pose('masque', 0, -1.0, -1.6, 5.4, 'or'); [pose('dauphin', q*7.6, -.1, -3.2+0, 4.2, 'ms', mir=q > 0, pl=.6) for q in S2]; [(pose('hippo', q*18.4, .3, -9.6, 9.2, 'ms', mir=q > 0, pl=.5), coquille(q*21.6, .3, -2.2, 3.4, 'or', n=9)) for q in S2]
    nappe([[(x, 12*cos(a), zc+12*sin(a)) for x in np.linspace(-5, 5, 4)] for a in A], 'la', vers=(0, 0, -1) if False else None)
    F = G.objs[G.cur][-1]; V, T = F[0], F[1]; c = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); d = -V[T].mean(1)+A_(0, 0, zc); d[:, 0] = 0; k = (c*d).sum(1) < 0; T = np.where(k[:, None], T[:, ::-1], T); G.objs[G.cur][-1] = (V, T, *F[2:])
    for x in (-5, -1.67, 1.67, 5): nappe([[(x+q, (12-p)*cos(a), zc+(12-p)*sin(a)) for a in A] for q, p in ((-.35, 0), (-.35, .3), (.35, .3), (.35, 0))], 'ms', L=999)
    for a in A[1:-1:2]: tube([(-5, 11.9*cos(a), zc+11.9*sin(a)), (5, 11.9*cos(a), zc+11.9*sin(a))], .28, 'ms', 5, 999); LEG or [boule(x, 11.85*cos(a+pi/n), zc+11.85*sin(a+pi/n), .5, 'or', (1, .5, .5), 8, 5) for x in (-3.3, 0, 3.3)]
    entab(RC(-5.2, 5.2, -24.4, 24.4), 49.6, 2.6, haut=1.7)
    for e in S2:
        LEG or flots((e*5.35, -e*24.4, 50.95), (0, e, 0), 48.8, 34, .72, 'or', (e, 0, 0))
        with G.at(e*5.0, 0, 52.2, rz=e*pi/2): fronton(24.6, 9., 0, 1)
    LEG and tour(RC(-5.2, 5.2, -24.4, 24.4), [(.08, 51.0), (.2, 51.1), (.2, 51.5), (.08, 51.6)], 'or', 9.)
    with G.at(rz=pi/2): tuiles(5.3, 0.01, 0, .01, 0) if False else None
    for s in S2: nappe([[(x, s*24.8*(1-t), 52.2+9.*t) for x in (-5.2, 5.2)] for t in np.linspace(0, 1, 6)], 'mb', vers=(0, s*9., 24.6)); [pose('triton', e*3.2, s*22.6, 52.9, 6.5, 'or', rz=e*pi/2, mir=s*e > 0) for e in S2]
    with G.at(0, 0, 61.2, rz=pi/2): lathe(0, 0, 0, [(2.0, -.6), (2.0, .3), (1.3, .6), (1.1, 1.2)], 'ms', 18, 999); [coquille(0, s*.35, .9, 3.6, 'or', rz=0 if s < 0 else pi, n=11, cr=.25) for s in S2]; boule(0, 0, 3.0, 1.05, 'lu', nu=16, nv=10)
LM_ = 34.9
def mur(brise=0):   # 34,9 m le long de z du jeu (donc y ici), 4 m d'épaisseur ; le dehors à +x
    if brise:
        n = N_(15, 9)
        for i in range(n):
            y = -LM_/2+LM_*(i+.5)/n; H = 2+3.4+3*sin(i*.9)+2.6*abs(cos(i*2.3))+5*(abs(i-n/2)/(n/2))**3; z = -3.
            while z < H: hb = N_(1.9, 2.8); [bloc(e*1.0+rg.uniform(-.1, .1), y+(.4 if int(z) % 2 else -.4), z, 2.0, LM_/n*1.03, hb*.99, 'mu', .05) for e in S2]; z += hb
        [bloc(s*rg.uniform(2.5, 8), rg.uniform(-15, 15), rg.uniform(-.2, .3)+2., rg.uniform(1, 2.8), rg.uniform(1, 2.2), rg.uniform(.8, 1.7), 'mu', .09, rg.random()*3, rg.uniform(-.5, .5), rg.uniform(-.4, .4)) for s in S2 for _ in range(N_(13, 6))]; return
    for e in S2:
        with G.at(e*2, 0, 0, rz=e*pi/2):
            pan(LM_, 24, -4, 'ma'); moulure(-LM_/2, LM_/2, [(0, 2.2), (.7, 2.2), (.7, 3.2), (.4, 3.5), (.4, 3.9), (0, 4.1)], 'ms', False, 9); moulure(-LM_/2, LM_/2, [(0, 15.2), (.3, 15.3), (.3, 15.6), (.06, 15.7)], 'ms', False, 9); moulure(-LM_/2, LM_/2, [(.06, 15.7), (.06, 17.2)], 'la', False, 9); moulure(-LM_/2, LM_/2, [(.06, 17.2), (.35, 17.3), (.45, 17.7), (1.0, 18.1), (1.05, 18.7), (1.2, 19), (0, 19)], 'ms', False, 9); flots((-LM_/2, -.06, 15.8), (1, 0, 0), LM_, N_(20, 10), 1.25, 'or', (0, -1, 0), .09)
            for i in range(4):
                x = -LM_/2+LM_*(i+.5)/4; baie(x, 4.4, 2.0, 10.4, 0, .4, 'ma', ('lu', 'la')[i % 2], lat=i % 2 == 0)
                if i % 2: pose('tritonp', x, -.8, 4.4, 6.6, 'ms', mir=i > 1)
                X = -LM_/2+LM_*i/4; bx(X-.65, X+.65, -.75, 0, 4., 15.2, 'ms', .06, 999); LEG or (pose('masque', X, -.72, 12.6, 1.9, 'ms', pl=.6), grecque(X-.45, X+.45, -.75, 5., .8, 'or', 1))
    nappe([[(x, y, 19) for x in (-3.2, 3.2)] for y in np.linspace(-LM_/2, LM_/2, 7)], 'ma', vers=(0, 0, 1))
    for i in range(N_(13, 7)): y = -LM_/2+LM_*(i+.5)/N_(13, 7); coquille(2.75, y, 18.9, 1.75, 'ms', rz=pi/2, n=7, cr=.14); LEG or coquille(-2.75, y, 18.9, 1.75, 'ms', rz=-pi/2, n=7, cr=.14)
def tourm():   # la tour de l'enceinte : 30 m, le chemin de ronde, les fenêtres allumées ; sa coiffe d'écailles à part
    anneau([(6.6, -4), (6.6, 2.4), (6.2, 2.8), (6.2, 3.4), (5.5, 3.8)], 'ma', 32); anneau([(5.5, 3.8), (5.05, 27)], 'ma', 32); [anneau([(r, z), (r+.35, z+.1), (r+.35, z+.4), (r, z+.6)], 'ms', 32) for r, z in ((5.32, 13.2), (5.12, 23.6))]; anneau([(5.05, 27), (5.3, 27.2), (5.3, 27.6), (6.2, 29.2), (6.35, 29.3), (6.35, 30.2), (6.6, 30.4), (6.6, 31), (6.0, 31.1), (.05, 31.1)], 'ms', 32); flots_r(5.18, 24.4, N_(18, 10), 1.5, 'or')
    for k in range(6):
        a = k*TAU/6+.3
        for z, w, h in ((6, 1.0, 10), (16, .9, 20)):
            with G.at((5.55-.018*z)*cos(a), (5.55-.018*z)*sin(a), 0, rz=a+pi/2): baie(0, z, w, h, .16, .45, 'ma', 'lu')
    for k in range(N_(16, 10)): a = k*TAU/N_(16, 10); coquille(6.2*cos(a), 6.2*sin(a), 30.9, 1.7, 'ms', rz=a+pi/2, n=5, cr=.12); LEG or bx(0, .01, 0, .01, 0, .01, 'ms')
def coiffe():   # posée au sommet de la tour (z = 0)
    anneau([(4.7, 0), (4.7, 2.2), (5.0, 2.4), (5.3, 2.8), (5.3, 3.1), (4.6, 3.2)], 'ms', 28); [baie_ for baie_ in ()]
    for k in range(8):
        a = k*TAU/8
        with G.at(4.7*cos(a), 4.7*sin(a), 0, rz=a+pi/2): baie(0, .35, .55, 1.3, .06, .2, 'ms', 'lu', lat=False)
    ecailles(lambda t: 4.9*(1-t)**.72+.25*t, lambda t: 3.1+7.4*t**1.15, 30, 12, 'or'); lathe(0, 0, 10.3, [(.5, 0), (.55, .2), (.25, .4), (.4, .7), (.4, .9), (.1, 1.1), (.0, 2.4)], 'or', 10, 999)
def arcades():   # 80 m le long de y ; la face à +x (x de 0 à 4, les colonnes devant)
    with G.at(4, 0, 0, rz=pi/2):
        for et in range(2):
            z0 = 1+16*et; y0 = 2+16*et
            for k in range(8):
                cx = -35+10*k; n = N_(13, 7); A = np.linspace(0, pi, n); C = [(cx+3.4, y0)]+[(cx+3.4*cos(a), y0+8+3.4*sin(a)) for a in A]+[(cx-3.4, y0)]; E_ = [(cx+5, y0-1)]+[(cx+5*max(-1, min(1, 1.5*cos(a))), y0+8+7*min(1, 1.6*sin(a))) for a in A]+[(cx-5, y0-1)]
                nappe([[(x, 0, z) for x, z in C], [(x, 0, z) for x, z in E_]], 'ma', vers=(0, -1, 0)); G.add([(cx-5, 0, y0-1), (cx+5, 0, y0-1), (cx+5, 0, y0), (cx-5, 0, y0)], [np.array([[0, 1, 2, 3]])], 'ma')
                nappe([[(x, 0, z) for x, z in C], [(x, 3.4, z) for x, z in C]], 'ma', L=4.); F = G.objs[G.cur][-1]; V, T = F[0], F[1]
                nappe([[(cx+(3.4+q)*cos(a), -d, y0+8+(3.4+q)*sin(a)) for a in A] for q, d in ((0, 0), (0, .25), (.3, .35), (.75, .35), (.9, .1), (.9, 0))], 'ms', vers=(0, -1, 0), L=999); boule(cx, -.4, y0+11.8, .5, 'or', nu=8, nv=5); f = (k+et) % 2
                G.add([(cx, 3.3, y0+4)]+[(x, 3.3, z) for x, z in C], [np.array([[0, i+2, i+1] for i in range(len(C)-1)]+[[0, 1, len(C)]])], 'la' if f else 'lu', L=999); bx(cx-3.4, cx+3.4, .6, 3.4, y0-.2, y0+.5, 'ms', .05, 999)
                if f: pose('triton', cx, 2.0, y0+.5, 7.2, 'ms', mir=k > 3)
                elif not LEG:
                    for i in (-2, -1, 0, 1, 2): tube([(cx+i*1.1, 2.9, y0), (cx+i*1.1, 2.9, y0+8+(3.4**2-(i*1.1)**2)**.5)], .09, 'or', 5, 999)
                    for q in np.arange(1.6, 9, 1.8): tube([(cx-3.4, 2.9, y0+q), (cx+3.4, 2.9, y0+q)], .08, 'or', 5, 999)
                LEG or [pose('dauphin', cx+s*3.9, -.05, y0+10.6, 1.9, 'ms', mir=s > 0, pl=.6) for s in S2]
            for k in range(9):   # la colonne engagée
                with G.at(-40+10*k, -.55, z0): bx(-1, 1, -1, .6, 0, .9, 'ms', .06, 999); A = np.linspace(pi, TAU, N_(29, 11)); nappe([[((.72-.1*t)*(1-.07*abs(sin(a*9))**.7)*cos(a), (.72-.1*t)*(1-.07*abs(sin(a*9))**.7)*sin(a), .9+11.4*t) for a in A] for t in np.linspace(0, 1, N_(5, 3))], 'mb', vers=(0, -1, 0), L=999); lathe(0, 0, 12.2, [(.64, 0), (.76, .1), (.76, .3), (.66, .4), (.75, .8), (1.05, 1.5)], 'ms', 14, 999); LEG or [coquille(.72*cos(a), .72*sin(a), 12.6, .95, 'or', rz=a+pi/2, n=5, cr=.2) for a in (-pi/2, -pi/4, -3*pi/4)]; bx(-1.1, 1.1, -1.1, .6, 13.6, 14.2, 'ms', .05, 999)
            z = 15.1+16*et+(1.0 if et else 0)*0; moulure(-41, 41, [(1.0, z), (1.0, z+.4), (1.15, z+.45), (1.15, z+.6), (1.0, z+.6)], 'ms', True, 9); moulure(-41, 41, [(1.0, z+.6), (1.0, z+1.3)], 'la', True, 9); moulure(-41, 41, [(1.0, z+1.3), (1.5, z+1.45), (1.9, z+1.7), (1.95, z+2.0), (0, z+2.05)], 'ms', True, 9); flots((-41, -1.0, z+.65), (1, 0, 0), 82, N_(64, 30), .6, 'or', (0, -1, 0))
        pan(82, 3, 33.0, 'ma'); [baie_ for baie_ in ()]; moulure(-41, 41, [(0, 35.8), (.3, 35.9), (.7, 36.2), (.7, 36.6), (0, 36.7)], 'ms', True, 9)
        for k in range(9): (pose('tritonp', -40+10*k, .2, 36.6, 4.6, 'or', mir=k % 2 == 0) if k % 2 == 0 else coquille(-40+10*k, 0, 36.6, 2.4, 'ms', n=9))
        nappe([[(x, y, 36.6) for x in np.linspace(-41, 41, 12)] for y in (0, 4)], 'ma', vers=(0, 0, 1)); nappe([[(x, 4, z) for x in np.linspace(-41, 41, 14)] for z in np.linspace(-3, 36.6, 8)], 'ma', vers=(0, 1, 0)); [nappe([[(s*41, y, z) for y in (0, 4)] for z in np.linspace(-3, 36.6, 8)], 'ma', vers=(s, 0, 0)) for s in S2]; pan(82, 4.2, -3, 'ma')
        for i in range(8): with_ = -35+10*i; LEG or baie(with_, 6, 1.5, 13, -4, .3, 'ma', 'lu') if False else None
def entabl():   # une travée de la colonnade : 9,9 m le long de y, centrée, z de -.8 à .95
    l = 9.95; tour(RC(-1.4, 1.4, -l/2, l/2), [(0, -.8), (0, -.4), (.07, -.4), (.07, -.05), (.16, .0), (.16, .08), (.03, .08)], 'ms', 5.); nappe([[(x, y, -.8) for x in (-1.4, 1.4)] for y in (-l/2, 0, l/2)], 'ms', vers=(0, 0, -1)); tour(RC(-1.4, 1.4, -l/2, l/2), [(.03, .08), (.03, .55)], 'la', 5.); tour(RC(-1.4, 1.4, -l/2, l/2), [(.03, .55), (.2, .58), (.4, .65), (.42, .85), (.5, .95), (0, .97), (-1.38, 1.0)], 'ms', 5.)
    for s in S2: flots((s*1.43, -s*l/2, .10), (0, s, 0), l, N_(9, 5), .42, 'or', (s, 0, 0)); coquille(s*1.5, 0, .95, 1.1, 'ms', rz=s*pi/2, n=7, cr=.18); LEG or [boule(s*1.45, y, 1.1, .2, 'or', nu=7, nv=5) for y in (-3.3, -1.65, 1.65, 3.3)]
def terrasse():   # un quinzième de tour (15 degrés) du mur de la terrasse, r 75, autour de l'origine
    a1 = TAU/48; anneau([(77.4, -4), (77.2, .1), (76.9, .3), (75.9, .5), (75.7, 2.6), (76.1, 2.8), (76.5, 3.1), (76.6, 3.5), (71.9, 3.52), (71.9, -2)], 'ma', 12, -a1, a1); anneau([(76.25, 3.5), (76.25, 3.8), (75.65, 3.8), (75.65, 3.5)], 'ms', 12, -a1, a1); anneau([(76.35, 4.75), (76.4, 5.05), (75.5, 5.05), (75.55, 4.75)], 'ms', 12, -a1, a1); n = N_(26, 12)
    for i in range(n): a = -a1+2*a1*(i+.5)/n; lathe(75.95*cos(a), 75.95*sin(a), 3.8, [(.14, 0), (.10, .1), (.20, .35), (.17, .55), (.08, .75), (.14, .95)], 'ms', N_(8, 6), 999, ferme=False)
    with G.at(75.95*cos(a1), 75.95*sin(a1), 3.5, rz=a1): bx(-.75, .75, -.75, .75, 0, 2.0, 'ms', .06, 999); bx(-.9, .9, -.9, .9, 2.0, 2.25, 'ms', .05, 999); boule(0, 0, 2.95, .62, 'or', nu=N_(14, 9), nv=N_(9, 6)); 
    for j, t in enumerate((-.75, -.25, .25, .75)):
        a = a1*t
        with G.at(75.78*cos(a), 75.78*sin(a), 0, rz=a+pi/2): bx(-2.1, 2.1, -.10, .2, .7, 2.45, 'la', .03, 999); pose(('dauphin', 'poisson', 'pieuvre', 'dauphin')[j], 0, -.10, .72, 1.6, 'ms', mir=j > 1, pl=.6)
    flots_r(76.05, 2.62, 0, .3, 'or')
def acropole():   # le rocher taillé, le grand escalier (vers -x), la tour de lumière à quatre étages
    anneau([(33, -4), (32.6, 1.2), (31.6, 1.6), (31.4, 2.2), (30.6, 2.5)], 'ma', 72); anneau([(30.6, 2.5), (28.9, 17.6)], 'ma', 72, L=3.6); anneau([(28.9, 17.6), (29.3, 17.7), (29.3, 18.2), (28.9, 18.4)], 'ms', 72); anneau([(28.9, 18.4), (28.85, 20.6)], 'la', 72); anneau([(28.85, 20.6), (29.3, 20.7), (29.5, 21.2), (30.2, 21.6), (30.3, 22.4), (30.6, 23), (28.6, 23.05)], 'ms', 72); anneau([(28.6, 23.05), (22, 23.05), (18, 23.05), (8, 23.05)], 'mb', 72, L=4.); flots_r(28.9, 18.5, N_(90, 44), 1.9, 'or')
    for k in range(20):
        a = pi+TAU*(k+.5)/20
        if abs(k-9.5) > 8.0: continue
        with G.at(30.95*cos(a), 30.95*sin(a), 0, rz=a+pi/2, rx=-.112):
            f = k % 3
            if f == 0: baie(0, 4., 2.2, 11, .3, .5, 'ma', 'la', lat=False); pose('triton', 0, -.9, 4., 8., 'ms', mir=k % 2 == 0)
            else: baie(0, 5., 1.7, 11.5, .3, .5, 'ma', 'lu')
        b = a+TAU/40
        with G.at(30.9*cos(b), 30.9*sin(b), 0, rz=b+pi/2, rx=-.112): bx(-.9, .9, -.7, .6, 2.4, 17.6, 'ms', .08, 999); LEG or (pose('masque', 0, -.7, 13.4, 3.2, 'ms', pl=.6), pose('hippo', .1, -.72, 6., 1.9, 'or', pl=.5))
    nb = N_(100, 48)
    for i in range(nb):
        a = pi+.52+(TAU-1.04)*(i+.5)/nb; lathe(29.4*cos(a), 29.4*sin(a), 23.3, [(.16, 0), (.12, .1), (.22, .4), (.18, .6), (.09, .85), (.15, 1.1)], 'ms', N_(7, 5), 999, ferme=False)
    [anneau(p, 'ms', 72, pi+.50, pi+TAU-.50) for p in ([(29.75, 23.0), (29.75, 23.3), (29.05, 23.3)], [(29.05, 24.4), (29.8, 24.4), (29.85, 24.75), (28.95, 24.75), (28.95, 24.4)])]
    # l'escalier : 54 marches, de x = -62 à -28 ; ses joues, ses socles
    n = N_(54, 36); P = [(-63.5, -3)]
    for i in range(n): x = -63.+35.*i/n; z = .4+22.65*(i+1)/n; P += [(x, P[-1][1]), (x, z)]
    P += [(-21, 23.07)]; nappe([[(x, y, z) for y in np.linspace(-13, 13, N_(7, 4))] for x, z in P], 'mb', vers=(-1, 0, 1), L=999); zs = lambda x: .4+22.65*(x+63)/35
    for s in S2:
        nappe([[(x, s*(13+q), zs(x)+1.0+d) for x in np.linspace(-63.5, -29, 14)] for q, d in ((0, -1.3), (0, .25), (-.15, .3), (-.15, .55), (3.35, .55), (3.35, .3), (3.2, .25), (3.2, -1), (3.2, -26))], 'ms', vers=(0, 0, 1) if False else None, L=4.); nappe([[(-63.5, s*y, z) for y in (13, 16.2)] for z in (-3, 1.6)], 'ma', vers=(-1, 0, 0))
        F = G.objs[G.cur][-2]; V, T = F[0], F[1]; c = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); m0 = A_(0, s*14.6, 0); d = V[T].mean(1)-m0; d[:, 0] = 0; d[:, 2] = np.where(np.abs(c[:, 2]) > np.abs(c[:, 1]), 9, 0); d[:, 1] = np.where(np.abs(c[:, 2]) > np.abs(c[:, 1]), 0, d[:, 1]); k = (c*d).sum(1) < 0; G.objs[G.cur][-2] = (V, np.where(k[:, None], T[:, ::-1], T), *F[2:])
        for k in range(4):
            a = 58-10*k; h = 64-a-.2; bx(-a-2.1, -a+2.1, s*15.5-2.1, s*15.5+2.1, -3, h-.6, 'ma', .1, 999); bx(-a-2.4, -a+2.4, s*15.5-2.4, s*15.5+2.4, h-.6, h, 'ms', .1, 999)
            with G.at(-a, s*(15.5+2.1), 0, rz=0 if s < 0 else pi): pose('hippo', .3, -.02, h-4.6, 3.4, 'ms', pl=.5)
            with G.at(-a-2.1, s*15.5, 0, rz=-pi/2): pose('masque', 0, -.05, h-3.6, 2.6, 'or', pl=.6)
        pose('triton', -65.5, s*17.5, 1.8, 11., 'ms', rz=-pi/2, mir=s < 0); bx(-68., -63., s*17.5-2.6, s*17.5+2.6, -4, 1.8, 'ma', .12, 999)
    # la tour
    for q, (r0, r1, h, z, nb) in enumerate(((16, 17, 10, 23, 12), (11, 12, 12, 33, 12), (7.5, 8.2, 10, 45, 8), (4.5, 5, 8, 55, 8))):
        sg = (64, 52, 40, 32)[q]; anneau([(r1+.7, z), (r1+.7, z+.5), (r1+.1, z+.8), (r0+.05, z+h-1.5)], 'ma', sg, L=3.4); large = 3.2 if q < 2 else 1.1; e = r1+large-r0
        anneau([(r0+.03, z+h-1.5), (r0+.05, z+h), (r1+large-.5, z+h), (r1+large-.5, z+h+.3), (r1+large-.4, z+h+.32)], 'ms', sg); anneau([(r1+large-.4, z+h+.32), (r1+large-.4, z+h+.95)], 'la', sg); anneau([(r1+large-.4, z+h+.95), (r1+large, z+h+1.05), (r1+large+.35, z+h+1.35), (r1+large+.35, z+h+1.6), (r1+large-.3, z+h+1.65), ((10.6, 7.4, 4.3, 4.2)[q], z+h+1.7)], 'ms', sg); flots_r(r1+large-.38, z+h+.36, N_((52, 40, 26, 18)[q], (30, 24, 16, 10)[q]), .55, 'or')
        for k in range(nb):
            a = k*TAU/nb+q*.3; rr = r1+.12
            with G.at(rr*cos(a), rr*sin(a), z+.8, rz=a+pi/2, rx=-(r1-r0)/(h-2.3)): baie(0, .7, (1.35, 1.2, 1.0, .8)[q], h*.62-.8, -.02, .35, 'ma', 'lu'); 
            if q < 3: b = a+TAU/nb/2; R_ = r1+large+.1; (pose('tritonp', R_*cos(b), R_*sin(b), z+h+1.65, 3.2, 'or', rz=b+pi/2, mir=k % 2 == 0) if k % 2 == 0 else coquille(R_*cos(b), R_*sin(b), z+h+1.6, 1.5, 'ms', rz=b+pi/2, n=7))
            if q > 1: b = a+TAU/nb/2; bx_ = r1+.2; lathe(bx_*cos(b), bx_*sin(b), z+.6, [(.62, 0), (.62, .4), (.45, .6), (.40, h-2.6), (.5, h-2.5), (.62, h-1.8), (.75, h-1.3)], 'mb', N_(12, 7), 999)
    ecailles(lambda t: 4.6*max(0, 1-t**1.7)**.6+.9*t, lambda t: 64.6+6.4*t, 34, 12, 'or'); lathe(0, 0, 70.8, [(1.3, 0), (1.4, .3), (.9, .6), (.7, 1.6), (1.0, 2.0), (1.0, 2.3), (.5, 2.5)], 'or', 16, 999)
    for k in range(4): a = k*pi/2+pi/4; e = A_(cos(a), sin(a), 0); lisr([e*.6+A_(0, 0, 72.8), e*2.2+A_(0, 0, 73.8), e*3.0+A_(0, 0, 76.), e*2.3+A_(0, 0, 78.2)], [.34, .30, .24, .06], 'or', 7, 6)
def arche(ruine=0):   # l'arc : 14 m de large le long de x, 15 de haut, 2,4 d'épaisseur ; l'ouverture de 8
    n = N_(13, 9); m = 'mu' if ruine else 'ma'
    for s in S2:
        z = -3.
        while z < 7.6: hb = N_(1.5, 2.6); bloc(s*5.5+rg.uniform(-.06, .06), rg.uniform(-.06, .06), z, 3., 2.5, hb*.985, m, .04); z += hb
        bx(s*5.5-1.75, s*5.5+1.75, -1.5, 1.5, 7.5, 8.1, 'mv' if ruine else 'ms', .08, 999); LEG or [pose('masque', s*5.5, y_*1.24, 4.2, 2.1, 'mv', rz=0 if y_ < 0 else pi, pl=.6) for y_ in S2]
    for i in range(n):   # les claveaux
        a0, a1 = pi*i/n, pi*(i+1)/n
        if ruine and i in (n//2+1, n//2+2): continue
        e = 2.6 if not ruine else rg.uniform(1.9, 2.7); d = 1.2+(.18 if i % 2 else 0); Q = [(4*cos(a0), 8.1+4*sin(a0)), ((4+e)*cos(a0), 8.1+(4+e)*sin(a0)), ((4+e)*cos(a1), 8.1+(4+e)*sin(a1)), (4*cos(a1), 8.1+4*sin(a1))]; V = [(x, y, z) for y in (-d, d) for x, z in Q]; G.add(V, [np.array([[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], 'mv', L=999, dehors=True)
    if not ruine: bx(-7.4, 7.4, -1.3, 1.3, 14.6, 15.2, 'ms', .06, 999); bx(-7.8, 7.8, -1.7, 1.7, 15.2, 16.1, 'ms', .1, 999); [bloc(s*6.0, 0, 11.4, 2.2, 2.3, 3.2, 'ma', .04) for s in S2]; [coquille(0, y*1.45, 11.9, 3., 'or', rz=0 if y < 0 else pi, n=9) for y in S2]
    else: [bloc(rg.uniform(-7, 7), s*rg.uniform(1.8, 5), rg.uniform(.1, .5), rg.uniform(1, 2.4), rg.uniform(.9, 1.8), rg.uniform(.8, 1.5), 'mu', .1, rg.random()*3, rg.uniform(-.5, .5), rg.uniform(-.4, .4)) for s in S2 for _ in range(N_(5, 3))]; bloc(6.3, .02, 8.1, 1.7, 2.1, 1.9, 'mu', .1); bloc(-6.6, .02, 8.1, 1.5, 2.1, 3.4, 'mu', .1)
def cristal():   # une gerbe : hauteur 1 pour la plus grande
    for x, y, h, r, rx, ry in ((0, 0, 1., .13, .04, -.03), (.20, .05, .66, .10, -.10, .28), (-.17, .10, .74, .095, -.16, -.24), (.04, -.20, .55, .085, .32, .05), (-.16, -.14, .42, .07, .28, -.32), (.24, -.16, .36, .06, .3, .42), (.05, .22, .47, .075, -.36, .08)):
        with G.at(x, y, -.05, rx=rx, ry=ry): lathe(0, 0, 0, [(r*.8, 0), (r, h*.12), (r*.92, h*.80), (.002, h)], 'cr', 6, 999, ferme=False)
def corps_d(g, Y=0.):   # la gardienne (en mètres, les pieds à 0) : la robe aux grands plis, le rabat, le manteau en écharpe, les bras
    c, e, me = g.cone, g.ell, g.meche; c((0, .2, 27), (0, .3, 1), 2.9, 4.6, .5, plat=(1, .86)); c((-1.4, -.5, 25), (-1.9, -2.3, 13.5), 1.9, 1.75, .8); c((-1.9, -2.3, 13.5), (-2.0, -1.5, 1.), 1.7, 1.5, .8); c((1.5, -.2, 25), (1.7, -.9, 1.), 2.0, 1.7, .8); [me([(x, -2.6, .55), (x*1.15, -4.7, .35)], [.95, .62], .3) for x in (-2.0, 1.7)]
    n = 40; r = np.random.default_rng(3)
    for i in range(n):   # les plis : profonds en bas, serrés à la taille
        a = TAU*i/n+.05*r.normal(); q = .75+.5*r.random(); k = 1+.10*(i % 2); f = lambda R, z, d=0.: (R*cos(a+d)*1.0, .25+R*.88*sin(a+d), z); pl = 1-.35*max(0, 1-abs(((a-(-pi/2-.45)+pi) % TAU)-pi)/.5); me([f(2.75, 28), f(3.25*pl+.35, 21, .02), f(4.0*pl+.5, 11, .05*sin(i*2.)), f(5.0*k, 1.5, .08*sin(i*3.)), f(5.5*k, -.1, .10*sin(i*3.))], [.16, .30*q, .42*q, .55*q, .62*q], .22, 7)
        if i % 2 == 0: b = a+TAU/n/2; h = lambda R, z: (R*cos(b), .25+R*.88*sin(b), z); me([h(4.6, 14), h(5.4, 6), h(6.0, -.2)], [.10, .30, .42], .20, 6, creuse=True)
    e((0, .1, 27.4), (3.15, 2.55, 2.6), .6)
    for i in range(26): a = TAU*i/26; q = .7+.6*r.random(); zb = 21.6+1.3*(i % 3)*.6+.6*sin(a*2); f = lambda R, z: (R*cos(a), .1+R*.82*sin(a), z); me([f(2.75, 29.2), f(3.45, 27), f(3.9, 24.6), f(4.25, zb)], [.16, .30*q, .38*q, .46*q], .2, 6)   # le rabat
    c((0, .1, 28.6), (0, -.05, 33.6), 2.45, 3.05, .7, plat=(1, .78)); e((0, .0, 34.8), (3.55, 2.35, 2.9), .7); [e((s*1.42, -1.75, 34.3), (1.32, 1.12, 1.3), .5) for s in S2]; [e((s*3.75, .05, 36.9), (1.55, 1.45, 1.35), .7) for s in S2]; c((0, .15, 36.6), (0, -.05, 41.), 1.42, 1.12, .5); [me([(s*.35, -1.75, 37.1), (s*1.8, -1.6, 37.7), (s*3.4, -.6, 38.0)], [.16, .2, .14], .2) for s in S2]
    for s in S2:   # la tunique : les plis en éventail, de l'épaule au creux de la poitrine
        for i in range(6): t = i/5; me([(s*(3.3-.9*t), -.9-.3*t, 37.7-.1*t), (s*(2.7-1.2*t), -2.45-.35*t, 35.6-.2*t), (s*(1.7-1.3*t), -2.55-.2*t, 33.0-.4*t), (s*(1.6-1.2*t), -2.3, 29.6)], [.13, .22, .20, .12], .14, 6)
        for i in range(5): t = i/4; me([(s*3.4, .6+.5*t, 37.6-.5*t), (s*(3.2-.4*t), 1.9, 34), (s*(2.6-1.4*t), 2.2, 30)], [.15, .24, .16], .16)
    for i in range(9):   # le manteau : de l'épaule gauche à la hanche droite, puis le pan qui tombe
        t = i/8; me([(-3.5+1.2*t, -.7-.8*t, 37.9-.2*t), (-1.7+.9*t, -2.95-.35*sin(t*3), 35.0-2.6*t), (1.4+.4*t, -3.05-.2*(i % 2), 31.2-3.4*t), (3.7, -1.3, 28.2-3.4*t), (3.7, 1.3, 26.6-1.9*t), (1.2, 2.9, 27.2-1.5*t), (-2.2, 2.6, 31-1.2*t), (-3.7+.3*t, .9, 36.6-.4*t)], [.20, .24, .25, .26, .26, .26, .25, .22], .05, 7)
    for i in range(6): t = i/5; me([(-3.9+.25*t, .9+.45*t, 37.4), (-4.9+.4*t, 1.5+.5*t, 28), (-5.2+.5*t, 1.6+.7*t, 17), (-5.5+.6*t, 1.7+.8*t, 7.5+1.4*(i % 2))], [.36, .50, .56, .50], .22, 8)
    c((-1.5, 2.8, 31), (-1.6, 3.4, 12), 1.3, 1.6, .6, plat=(1, .5))
    # les bras : l'un levé vers le trident, l'autre qui tient le bouclier
    for A, B, C, t in (((4.35, .0, 37.1), (6.75, -.45, 42.7), (7.75, -.95, 48.3), 1), ((-4.35, 0, 37.0), (-6.5, -.35, 31.2), (-7.2, -2.7, 27.0), 0)):
        c(A, B, 1.40, 1.08, .4); c(B, C, 1.12, .70, .3); m = tuple((np.array(A)*.55+np.array(B)*.45)); e(m, (1.42, 1.32, 1.5), .4)
        for i in range(7): a = TAU*i/7; o = A_(.0, 1.05*cos(a), 1.05*sin(a)); me([A_(*A)+o*1.25, A_(*A)*.6+A_(*B)*.4+o*1.42+A_(0, 0, -.35), A_(*A)*.42+A_(*B)*.58+o*1.62+A_(0, 0, -.8)], [.16, .28, .20], .16)
    e((7.85, -1.0, 49.2), (.78, .62, .85), .2); [me([(7.25, -1.0+.0, 48.75+.38*i), (7.55, -1.75, 48.8+.38*i), (8.2, -1.75, 48.85+.38*i), (8.42, -1.2, 48.85+.36*i)], [.22, .23, .21, .16], .06) for i in range(4)]; me([(7.35, -.7, 48.6), (7.3, -1.45, 48.45), (7.75, -1.75, 48.5)], [.26, .25, .18], .06)
    e((-7.25, -2.95, 26.4), (.7, .7, .8), .2); [me([(-7.3-.3*i+.45, -3.0, 26.0), (-7.35-.3*i+.45, -3.7, 25.8), (-7.35-.3*i+.45, -3.9, 26.4)], [.2, .2, .15], .06) for i in range(4)]
def tete_d(g):
    P, c, e, me = visage_(g, (0, -.10, 43.0), 2.42); e((0, .25, .25), (.96, 1.02, .98), .1)
    for s in S2:   # les cheveux ondés, partagés au milieu, ramenés en chignon ; deux longues mèches sur les épaules
        for i in range(11): t = i/10; x0 = .03+.05*t; me([(s*x0, -.80+1.1*t, .98+.24*sin(t*2.6)), (s*(.42+.12*t), -.72+1.08*t, .92-.10*t+.12*sin(t*3)), (s*(.80+.12*sin(t*2)), -.40+.95*t, .42-.12*t+.05*(i % 2)), (s*(.98-.1*t), .10+.65*t, .02-.1*t), (s*(.62-.3*t), .80+.32*t, -.10)], [.08, .125, .13, .12, .08], .05, 6)
        for i in range(3): me([(s*(.90+.05*i), .05+.12*i, -.02), (s*(1.02+.04*i), .10+.1*i, -.55), (s*(.88+.12*i), -.02+.08*i, -1.15), (s*(1.12+.12*i), -.35+.1*i, -1.75), (s*(1.00+.10*i), -.72+.06*i, -2.45), (s*(1.12+.06*i), -.92, -3.1-.2*i)], [.09, .12, .11, .12, .10, .02], .05, 6)
    e((0, 1.18, .22), (.52, .42, .46), .1); [me([(.5*cos(a), 1.2+.30*sin(a*2)*.3, .22+.46*sin(a)), (.30*cos(a+1), 1.62, .22+.28*sin(a+1)), (0, 1.66, .22)], [.09, .11, .08], .04) for a in np.arange(7)*TAU/7]
def deesse():
    for r, z0, z1 in ((14.0, -5, 1.0), (13.2, 1.0, 2.0), (12.4, 2.0, 3.0)): anneau([(r, z0), (r, z1-.2), (r-.12, z1), (r-1.2, z1)], 'mb', 56)
    anneau([(11.7, 3.0), (11.75, 3.5), (11.3, 3.8), (10.4, 4.0), (10.4, 8.9), (10.9, 9.1)], 'ma', 56); anneau([(10.9, 9.1), (10.9, 10.1)], 'la', 56); anneau([(10.9, 10.1), (11.2, 10.2), (11.5, 10.5), (11.5, 10.8), (10.6, 11.0), (4., 11.05)], 'ms', 56); flots_r(10.92, 9.15, N_(36, 18), .9, 'or')
    for k in range(12):
        a = k*TAU/12
        with G.at(10.4*cos(a), 10.4*sin(a), 0, rz=a+pi/2): pose(('hippo', 'pieuvre', 'dauphin')[k % 3], 0, -.05, 4.4, 4.0, 'ms', pl=.6)
        b = a+TAU/24; lathe(10.9*cos(b), 10.9*sin(b), 3.8, [(.62, 0), (.62, .3), (.46, .5), (.40, 4.3), (.6, 4.6), (.72, 5.2)], 'ms', N_(12, 7), 999)
    with G.at(0, 0, 11):
        for f, b0, b1, p, nf in ((corps_d, (-9.4, -5.6, -.4), (9.6, 5.8, 51.), .19, 26000), (tete_d, (-3.6, -3.4, 34.6), (3.6, 4.6, 47.), .050, 17000)):
            g = Glaise(b0, b1, p*N_(1, 1.5)); f(g); V, F = g.peau(2); V, F = reduire(V, F, N_(nf, nf//5)); G.add(V, [F], 'st', L=999, ang=62)
        anneau([(3.0, 29.0), (3.2, 29.1), (3.2, 29.7), (3.0, 29.8)], 'or', 32); F = G.objs[G.cur][-1]; V = F[0]; V[:, 1] *= .84; [boule(3.15*cos(a), 3.15*.84*sin(a)-.05, 11+29.4 if False else 29.4, .36, 'la', nu=8, nv=5) for a in np.arange(12)*TAU/12]; coquille(0, -2.75, 28.7, 1.7, 'or', n=9)
        trident(7.95, -1.0, 7.5, 50.5, 'or', .0085); lathe(7.95, -1.0, .0, [(.7, 0), (.7, .3), (.43, .7), (.43, 7.8)], 'or', 12, 999)
        for k in range(13): a = -1.32+k*.22; l = 2.6+1.2*(k % 2 == 0); G.add([(2.55*sin(a-.05), -.2, 43.9+2.75*cos(a-.05)), (2.55*sin(a+.05), -.2, 43.9+2.75*cos(a+.05)), ((2.6+l)*sin(a), -.3, 43.9+(2.8+l)*cos(a)), (2.6*sin(a), -.55, 43.9+2.8*cos(a)), (2.6*sin(a), .15, 43.9+2.8*cos(a))], [np.array([[0, 3, 2], [3, 1, 2], [1, 4, 2], [4, 0, 2]])], 'or', L=999)
        A = np.linspace(-.25, pi+.25, N_(33, 15)); nappe([[(r_*2.46*cos(a), -.10-r_*2.40*sin(a)*.98, 43.95+z+.55*max(0, sin(a))**2) for a in A] for r_, z in ((1.0, 0), (1.05, .05), (1.06, .62), (1.02, .70), (.98, .62))], 'or', L=999); coquille(0, -2.62, 44.75, 1.5, 'or', n=9); boule(0, -2.95, 45.15, .30, 'lu', nu=10, nv=7)
        [anneau_ for anneau_ in ()]; [lathe_b(p, d, r) for p, d, r in (((7.35, -.75, 46.1), (1., -.5, 5.6), .98), ((-6.85, -1.55, 29.1), (-.7, -2.35, -4.2), .98))]
        # le bouclier rond : la pieuvre d'or, les flots sur le bord
        with G.at(-8.5, -4.2, 25., rz=-.35, rx=-.2):
            A = np.linspace(0, TAU, N_(56, 26), endpoint=False)
            for pr, m in (([(.05, -1.25), (3.2, -1.05)], 'la'), ([(3.2, -1.05), (3.25, -1.35), (3.7, -1.3), (3.75, -.95)], 'or'), ([(3.75, -.95), (5.4, -.45)], 'la'), ([(5.4, -.45), (5.45, -.85), (6.3, -.55), (6.4, -.1), (6.1, .15), (3.5, -.45), (.05, -.7)], 'or')): nappe([[(r*cos(a), y, r*sin(a)) for a in A] for r, y in pr], m, ferme=True, L=999)
            pose('pieuvre', 0, -1.1, -2.6, 5.4, 'or', pl=.8)
            for i in range(N_(16, 9)):
                with G.at(ry=i*TAU/N_(16, 9)): flots((-.85, -.75, 4.05), (1, 0, 0), 1.7, 1, 1.1, 'or', (0, -1, 0), .10)
def lathe_b(p, d, r):   # un bracelet d'or autour du bras
    d = A_(*d); d /= np.linalg.norm(d); u = np.cross(d, (0, 1, .1)); u /= np.linalg.norm(u); v = np.cross(d, u); A = np.linspace(0, TAU, N_(20, 10), endpoint=False); nappe([[tuple(A_(*p)+d*z+(u*cos(a)+v*sin(a))*r*q) for a in A] for z, q in ((-.45, .9), (-.45, 1.12), (-.2, 1.2), (.2, 1.2), (.45, 1.12), (.45, .9))], 'or', ferme=True, L=999)
OBJ = [('colonne', colonne), ('colonne_l', lambda: colonne(True)), ('brisee', brisee), ('tambours', tambours), ('temple', temple), ('temple_r', temple_r), ('rotonde', rotonde), ('obelisque', obelisque), ('brasero', brasero), ('porte', porte), ('mur', mur), ('mur_r', lambda: mur(1)), ('tour', tourm), ('coiffe', coiffe), ('arcades', arcades), ('entabl', entabl), ('terrasse', terrasse), ('acropole', acropole), ('arche', arche), ('arche_r', lambda: arche(1)), ('cristal', cristal), ('deesse', deesse)]
if __name__ == '__main__':
    PA = [a[1:] for a in sys.argv if a.startswith('=')]; PART = [a for a in sys.argv if a in ('p0', 'p1', 'p2')]   # =nom : une seule pièce ; p0, p1, p2 : un tiers du travail, assemblé ensuite par « joindre »
    import pickle; TMP = f"{OUT}/at{'-l' if LEG else ''}"; os.makedirs(OUT, exist_ok=True)
    if 'joindre' in sys.argv:
        D0 = {}; [D0.update(pickle.load(open(f'{TMP}.{p}', 'rb'))) for p in ('p0', 'p1', 'p2')]
        for n, D in D0.items():   # les sommets enfouis reprennent la lumière d'à côté ; un mur qui ne voit que la moitié de l'eau n'est pas dans l'ombre pour autant
            J = remplir(D, D['J'])[:, :1]; nz = D['N'][:, 2:3]; J = np.clip(J/(.5+.5*nz+.5*(1-nz)*.42)*1.02, 0, 1.1); D['J'] = np.repeat(J, 3, 1); print(n, np.percentile(J, [2, 25, 50, 98]).round(2), round(time.time()-t0), 's', flush=True)
        f = f"{OUT}/atlantide{'-l' if LEG else ''}.bin"; ecrire(f, D0, dict(dedans=1)); print(f, os.path.getsize(f)//1024, 'Ko', sum(len(d['T']) for d in D0.values()), 'triangles'); sys.exit()
    LOT = dict(p0=('deesse', 'porte', 'colonne', 'colonne_l', 'brisee', 'tambours', 'cristal'), p1=('acropole', 'temple', 'rotonde', 'obelisque', 'brasero'), p2=('temple_r', 'mur', 'mur_r', 'tour', 'coiffe', 'arcades', 'entabl', 'terrasse', 'arche', 'arche_r'))
    for n, f in OBJ:
        if (PA and n not in PA) or (PART and n not in LOT[PART[0]]): continue
        objet(n); f()
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in G.objs if G.objs[n]}; print({n: len(d['T']) for n, d in D0.items()}, sum(len(d['T']) for d in D0.values()), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    for n in D0:
        scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.)
        if n not in ('cristal', 'colonne', 'colonne_l', 'mur', 'entabl', 'terrasse'): bpy.ops.mesh.primitive_plane_add(size=300, location=(0, 0, -.6 if n in ('temple', 'temple_r', 'rotonde', 'porte', 'mur_r', 'tour') else -.05)); bpy.context.object.name = 'sol'
        c = cuire(o, SPP); J = lisse(D, c, r=.9).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J*1.06, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
    pickle.dump(D0, open(f"{TMP}.{PART[0] if PART else 'essai'}", 'wb'))

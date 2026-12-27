# (10.595) Le Pizza Hut du boulevard de Bonne-Nouvelle, près de l'impasse du Memphis : la devanture noire, l'enseigne ronde au toit blanc, la véranda vitrée sur le large trottoir ; d'après des photos du lieu, remis en 1990 (tout est redessiné)
#   python pizzahut.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la façade (14,27 m), -y devant (la rue), z en haut. Trois morceaux : p_ph (la boiserie, la véranda), i_ph (la salle vue de la rue), lum_ph (ce qui brille)
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/freetime.py').read().split("# ---- la façade")[0])
for n, c, k in (('qno', '#1d1d20', dict(refl=.16, rough=.42)), ('qn2', '#2b2b2f', dict(refl=.14, rough=.45)), ('qn3', '#111113', dict(refl=.2, rough=.35)), ('qbl', '#fbfaf5', {}), ('qro', '#c81f2b', dict(refl=.1, rough=.5)), ('qr2', '#8f151e', {}), ('qme', '#b9bfc4', dict(refl=.6, rough=.22)), ('qm2', '#7f868c', dict(refl=.5, rough=.3)), ('qna', '#f7f5ef', {}), ('qn4', '#e6e2d8', {}), ('qbo', '#7c4a2a', dict(refl=.1, rough=.5)), ('qb2', '#5e3620', {}), ('qor', '#c79a4a', dict(refl=.45, rough=.3)), ('qlu', '#fff2cc', {}), ('qve', '#dfe9ec', dict(refl=.4, rough=.08)), ('qvi', '#5e1020', {}),
    ('qbr', '#a5523a', {}), ('qcr', '#f0e2c6', {}), ('qpa', '#d69a4c', {}), ('qp2', '#b8742f', {}), ('qfr', '#f4cf6c', {}), ('qsa', '#b5301c', {}), ('qpe', '#a32820', {}), ('qvt', '#4d8a38', {}), ('qja', '#f2c437', {}), ('qrs', '#e59a93', {}), ('qmb', '#6a4028', {}), ('qbu', '#2f6a3a', {}), ('qb3', '#3f8046', {}), ('qte', '#8c5638', {}), ('qfo', '#ff9a3c', {}), ('qeb', '#2a63b8', {})): mat(n, c, tex=k.pop('tex', None), **k)
ITA = 'LiberationSerif-BoldItalic.ttf'; AFR = np.arange
def chapeau(cx, cz, r, y, m='qbl'):   # le toit blanc de l'enseigne : le faîte plat, les deux pans qui s'évasent
    k = F3(17, 13, 9); X = np.linspace(-.80, .80, k); hi = np.interp(X, [-.80, -.66, -.50, -.38, -.30, -.20, .20, .30, .38, .50, .66, .80], [-.06, .02, .12, .24, .42, .47, .47, .42, .24, .12, .02, -.06]); lo = np.interp(X, [-.80, -.58, -.36, 0, .36, .58, .80], [-.08, -.27, -.19, -.30, -.19, -.27, -.08])
    nappe([[(cx+r*x, y, cz+r*z) for x, z in zip(X, q)] for q in (hi, lo)], m, vers=(0, -1, 0), L=9); quad_(cx-r*.26, cx+r*.26, y-.002, cz+r*.40, cz+r*.44, 'qro') if not LOIN else None
def disque(cx, cz, r, y, ep=0, m='qro'):
    ovale(cx, cz, r, r, y-ep, m, n=(33, 21, 13)); chapeau(cx, cz+r*.06, r, y-ep-.004); LOIN or nappe([[(cx+q*math.cos(t), y-ep-.003, cz+q*math.sin(t)) for t in np.linspace(0, 2*pi, F3(37, 23, 13))] for q in (r*.955, r*.915)], 'qbl', vers=(0, -1, 0), L=9)
    if ep: nappe([[(cx+r*math.cos(t), v, cz+r*math.sin(t)) for t in np.linspace(0, 2*pi, F3(33, 21, 13))] for v in (y-ep, y)], 'qr2', vers=None, L=9, double=True)
def logo(cx, cz, w, h, y, ep=0, mot=1):   # le petit panneau : le rond rouge, le nom
    if not mot or w < h*1.6: disque(cx, cz, min(h, w)*.48, y, ep); return
    r = h*.46; T = w-2*r-.04; disque(cx-w/2+r, cz, r, y, ep); lettres('Pizza Hut', cx-w/2+2*r+.07+T/2, y-.004, cz-h*.16, min(h*.46, T*.205), .002, 'qbl', ITA)
SORTES = (('Cheese Lovers', ('qfr', 'qbl', 'qfr')), ('Pepperoni', ('qpe', 'qpe', 'qpe')), ('Bacon Lovers', ('qrs', 'qpe', 'qfr')), ('Veggie Lovers', ('qvt', 'qsa', 'qn3')), ('Suprême', ('qpe', 'qvt', 'qmb')), ('Hawaïenne', ('qja', 'qrs', 'qja')), ('Italien', ('qrs', 'qcr', 'qvt')), ('Poulet', ('qcr', 'qvt', 'qcr')), ('Cheeseburger', ('qmb', 'qsa', 'qja')), ('Margherita', ('qsa', 'qvt', 'qbl')), ('Meat Lovers', ('qmb', 'qpe', 'qrs')))
def pizza_v(cx, cz, r, y, s=0, seed=3, el=.62):   # la pizza d'une affiche, vue de trois quarts
    R = np.random.default_rng(seed+s); C = SORTES[s % 11][1]; ovale(cx, cz-r*.06, r*1.12, r*1.12*el, y, 'qn3', n=(27, 17, 11)); ovale(cx, cz, r, r*el, y-.002, 'qp2', n=(27, 17, 11)); ovale(cx, cz+r*.02, r*.97, r*.95*el, y-.003, 'qpa', n=(27, 17, 11)); ovale(cx, cz+r*.03, r*.84, r*.83*el, y-.004, 'qsa', n=(25, 15, 9)); ovale(cx, cz+r*.035, r*.79, r*.78*el, y-.005, 'qfr', n=(25, 15, 9))
    for k in range(F3(30, 18, 7)): a = k*2.4; d = r*.70*math.sqrt((k+.5)/F3(30, 18, 7)); m = C[k % 3]; q = r*(.125 if m == 'qpe' else .075); ovale(cx+d*math.cos(a), cz+r*.035+d*el*math.sin(a), q, q*el*(1 if m == 'qpe' else .7), y-.006-.0002*k, m, n=(9, 7, 5))
    LOIN or [plat_([(cx+r*.80*math.cos(a+.012), cz+r*.035+r*.80*el*math.sin(a+.012)), (cx+r*.80*math.cos(a-.012), cz+r*.035+r*.80*el*math.sin(a-.012)), (cx, cz+r*.035)][::-1], y-.0135, 'qp2') for a in AFR(6)*pi/3+.3]
def pizza_h(x, y, z, r, s=0, plaque=1):   # la pizza posée
    C = SORTES[s % 11][1]; k = F3(24, 16, 9); plaque and lathe(x, y, z, [(r*1.05, 0), (r*1.16, .022), (r*1.13, .024), (r*1.03, .006), (0, .006)], 'qn3', k, L=9); lathe(x, y, z+.006, [(r*.97, 0), (r, .010), (r*.97, .026), (r*.88, .024), (r*.85, .016)], 'qpa', k, L=9); lathe(x, y, z+.021, [(r*.86, 0), (0, .001)], 'qfr', k, L=9)
    for i in range(F3(18, 10, 4)): a = i*2.4; d = r*.74*math.sqrt((i+.5)/F3(18, 10, 4)); m = C[i % 3]; q = r*(.12 if m == 'qpe' else .08); lathe(x+d*math.cos(a), y+d*math.sin(a), z+.021, [(q, 0), (q*.95, .005), (0, .006)], m, F3(9, 6, 5), L=9)
def affiche(cx, z0, w, h, y, k):   # une grande image de pizza sur fond noir ou rouge, son nom
    m = ('qn3', 'qr2')[k % 2]; quad_(cx-w/2, cx+w/2, y, z0, z0+h, m); s = (1, 4, 3, 5, 10, 9)[k % 6]; pizza_v(cx, z0+h*.44, w*.40, y-.003, s, k); LOIN or (lettres(SORTES[s][0].upper(), cx, y-.004, z0+h*.84, min(h*.085, w*1.12/len(SORTES[s][0])), .001, 'qbl', SAN), lettres('pâte épaisse, cuite à la plaque', cx, y-.004, z0+h*.775, h*.032, .001, 'qfr', SAN)); disque(cx, z0+h*.095, w*.075, y-.004)
def verre(x, y, z, m=0):   # le verre à pied
    lathe(x, y, z, [(.034, 0), (.032, .003), (.004, .006), (.004, .075), (.030, .098), (.037, .125), (.033, .165), (.031, .165), (.034, .125), (.028, .102), (0, .095)], 'qve', F3(12, 8, 5), L=9); m and lathe(x, y, z+.098, [(.029, 0), (.035, .025), (0, .026)], 'qvi', F3(10, 7, 5), L=9)
def chaise_x(x, y, a):   # la chaise de bistrot noire, au dossier croisé ; assis, on regarde vers -y local
    with G.at(x, y, 0, rz=a):
        lathe(0, 0, .435, [(.195, 0), (.205, .012), (.200, .030), (.17, .036), (0, .030)], 'qn2', F3(18, 11, 7), L=9)
        for s in S2: tube([(s*.155, -.15, .435), (s*.185, -.195, 0)], .014, 'qn3', F3(7, 5, 3), L=9)
        d = [(-.19, .235, 0), (-.165, .165, .44), (-.185, .215, .70), (-.15, .255, .86), (0, .268, .895), (.15, .255, .86), (.185, .215, .70), (.165, .165, .44), (.19, .235, 0)]; lisr(d, .0145, 'qn3', F3(7, 5, 3), F3(4, 3, 1))
        for s in S2: lisr([(s*.168, .175, .47), (s*.02, .232, .66), (-s*.155, .247, .83)], .010, 'qn3', F3(6, 4, 3), F3(3, 2, 1))
        LOIN or lisr([(.16*math.cos(t), .02+.16*math.sin(t), .20) for t in np.linspace(0, 2*pi, 9)], .008, 'qn3', 5, 2)
def table_n(x, y, w, d, k=0, net=()):   # la nappe blanche et ses plis, les verres, les couverts, la carte ; net : les places où un plateau est déjà posé
    n = F3(9, 6, 2); h = .27; e = [(x-w/2+w*i/n, y-d/2) for i in range(n)]+[(x+w/2, y-d/2+d*i/n) for i in range(n)]+[(x+w/2-w*i/n, y+d/2) for i in range(n)]+[(x-w/2, y+d/2-d*i/n) for i in range(n+1)]
    def bas(i, p): c = i/n; u = abs(c-round(c)); a = np.array(p)-np.array((x, y)); q = a/np.linalg.norm(a); r = .018+.030*(1 if u < .02 else .35+.35*math.cos(i*2.3+k)); return (p[0]+q[0]*r, p[1]+q[1]*r, .762-h-(.10 if u < .02 else 0))
    nappe([[(a, b, .764) for a, b in e], [bas(i, p) for i, p in enumerate(e)]], 'qna', vers=None, L=9, double=True); carre = [(x-w/2, y-d/2, .764), (x+w/2, y-d/2, .764), (x+w/2, y+d/2, .764), (x-w/2, y+d/2, .764)]; G.add(carre, [np.array([[0, 1, 2, 3]])], 'qna', L=9)
    lathe(x, y, 0, [(.23, 0), (.21, .025), (.05, .05), (.035, .10), (.035, .72)], 'qn3', F3(14, 9, 6), L=9)
    if LOIN: return
    v = [(x-w*.42, y), (x+w*.42, y)] if w > 1 else [(x+.02, y-d*.38), (x-.02, y+d*.38)]; [verre(a, b, .764, (k+i) % 2) for i, (a, b) in enumerate(v)]
    lathe(x+(.0 if w > 1 else .0), y, .764, [(.028, 0), (.028, .05), (.018, .06), (.010, .085), (0, .085)], ('qro', 'qja')[k % 2], F3(10, 7, 5), L=9); bx(x-.075, x-.045, y-.02, y+.02, .764, .83, 'qme', .006, 9)
def couverts(x, y, a):   # la serviette, le couteau, la fourchette (à plat)
    if LOIN: return
    with G.at(x, y, .7645, rz=a): bx(-.215, -.165, -.09, .09, 0, .003, 'qro', .001, 9); bx(-.198, -.190, -.085, .085, .003, .0055, 'qme', .001, 9); bx(-.182, -.174, -.085, .085, .003, .0055, 'qme', .001, 9)
def lampe_p(x, y, z, h, r=.27):   # la grosse suspension de métal
    tube([(x, y, z+.40), (x, y, h)], .008, 'qn3', 5, L=9); lathe(x, y, z, [(r, 0), (r*.985, .03), (r*.90, .12), (r*.66, .23), (r*.34, .30), (r*.20, .32), (r*.17, .40), (0, .41)], 'qme', F3(28, 16, 9), L=9); nappe([[(x+q*math.cos(t), y+q*math.sin(t), z+e) for t in np.linspace(0, 2*pi, F3(29, 17, 9))] for q, e in ((r*.985, .004), (r*.86, .115), (r*.3, .27))], 'qbl', vers=(0, 0, -1), L=9)
def buis(x, y, r, seed, h=.52):   # le bac noir et sa boule de buis
    bx(x-.24, x+.24, y-.24, y+.24, 0, h, 'qno', .015, .8); bx(x-.26, x+.26, y-.26, y+.26, h-.06, h, 'qn2', .01, 9); R = np.random.default_rng(seed); boule(x, y, h+r*.9, r*.90, 'qbu', nu=F3(14, 10, 7), nv=F3(10, 7, 5))
    for i in range(F3(260, 110, 24)):
        a, b = R.random()*6.283, math.acos(1-1.9*R.random()); n = np.array([math.sin(b)*math.cos(a), math.sin(b)*math.sin(a), math.cos(b)]); p = np.array([x, y, h+r*.9])+n*r*(.93+.12*R.random()); t = np.cross(n, [.3, .2, .9]); t /= np.linalg.norm(t); u = np.cross(n, t); s = .030*F3(1, 1.5, 2.6)*(.7+.6*R.random()); t = t+n*.5; G.add([tuple(p-u*s*.6), tuple(p+t*s*.2-u*0+t*s), tuple(p+u*s*.6), tuple(p-t*s)], [np.array([[0, 3, 2, 1]]), np.array([[0, 1, 2, 3]])], ('qbu', 'qb3', 'qb3')[i % 3], L=9)
# ---- la façade
WF, A, B, YV, ZV = 14.25, -7.125, 7.125, -1.90, 2.66   # la véranda : 1,90 m devant, 2,66 m sous la gouttière
VX = [-6.55, -5.15, -3.75, -2.35, -.95, .95, 2.35, 3.75, 5.15, 6.55]
def facade_p():
    for s in S2:   # les deux piliers noirs, leurs panneaux moulurés
        x0, x1 = sorted((s*6.55, s*7.125)); bt(x0, x1, -.12, .36, 0, 4.18, 'qno', .01); bt(x0-.02, x1+.02, -.16, 0, 0, .30, 'qn3', .01); [cadre(x0+.10, x1-.10, z0, z1, -.12) for z0, z1 in ((.42, 1.5), (1.62, 3.05))]
    bt(A, B, -.14, .36, 3.10, 4.18, 'qno', .012); bt(A, B, -.17, -.10, 3.12, 3.17, 'qor', .006); bt(A, B, -.17, -.10, 4.08, 4.12, 'qor', .006)
    bande(A, B, [(.10, 4.16), (.18, 4.20), (.24, 4.28), (.34, 4.33), (.34, 4.40), (0, 4.42)], 'qno')
    # le toit de la véranda : les travées de verre fumé, les chevrons, la gouttière
    nappe([[(x, y, z) for x in np.linspace(-6.62, 6.62, 10)] for y, z in ((YV-.06, ZV+.10), (-.14, 3.10))], 'qn2', vers=(0, -.3, 1), L=9); nappe([[(x, y, z) for x in np.linspace(-6.62, 6.62, 10)] for y, z in ((YV-.06, ZV+.06), (-.14, 3.06))], 'qbl', vers=(0, .3, -1), L=9)
    for x in VX: tube([(x, YV-.05, ZV+.12), (x, -.14, 3.12)], .032, 'qn3', F3(6, 5, 3), L=9)
    bt(-6.64, 6.64, YV-.12, YV+.06, ZV-.10, ZV+.14, 'qn3', .015); bt(-6.66, 6.66, YV-.14, YV-.10, ZV+.10, ZV+.14, 'qn2', .006)
    for i in range(int(13.2/.42)) if not LOIN else (): x = -6.6+(i+.5)*13.2/int(13.2/.42); c = 'qro' if i % 2 else 'qbl'; plat_([(x-.21, ZV+.09), (x-.21, ZV-.22), (x-.12, ZV-.265), (x, ZV-.28), (x+.12, ZV-.265), (x+.21, ZV-.22), (x+.21, ZV+.09)][::-1], YV-.145, c)   # le lambrequin rouge et blanc
    if LOIN: [quad_(-6.6+i*13.2/31, -6.6+(i+1)*13.2/31, YV-.145, ZV-.26, ZV+.09, 'qro' if i % 2 else 'qbl') for i in range(31)]
    # les montants, le soubassement, les traverses, les portes
    for a, b in zip(VX, VX[1:]):
        if a == -.95: continue
        bt(a, b, YV-.02, YV+.10, 0, .46, 'qno', .008); bt(a, b, YV-.05, YV+.12, .46, .51, 'qn3', .008); LOIN or cadre(a+.10, b-.10, .09, .38, YV-.02); bt(a, b, YV+.005, YV+.055, 2.06, 2.11, 'qn3'); c = (a+b)/2; bt(c-.02, c+.02, YV+.005, YV+.055, 2.11, ZV-.08, 'qn3')
    for x in VX: bt(x-.045, x+.045, YV-.03, YV+.08, 0, ZV, 'qn3', .008)
    for s in S2:   # les côtés vitrés
        bt(*sorted((s*6.50, s*6.60)), YV, 0, 0, .46, 'qno', .008); bt(*sorted((s*6.48, s*6.62)), YV, 0, .46, .51, 'qn3', .008); bt(*sorted((s*6.52, s*6.58)), YV, 0, 2.06, 2.11, 'qn3'); bt(*sorted((s*6.52, s*6.58)), -.97, -.92, .5, 2.95, 'qn3'); G.add([(s*6.55, YV, ZV-.05), (s*6.55, 0, ZV-.05), (s*6.55, 0, 3.09)], [np.array([[0, 1, 2]]), np.array([[2, 1, 0]])], 'qn2', L=9)
    bt(-.95, .95, YV-.10, YV+.12, 0, .025, 'qm2', .004); bt(-.95, .95, YV+.005, YV+.055, 2.24, 2.30, 'qn3')
    for s in S2:   # la porte à deux battants : l'un ouvert vers le dedans
        q0, q1 = sorted((s*.015, s*.90)); [bt(*sorted((s*q, s*(q+.055))), YV+.01, YV+.05, .03, 2.24, 'qn2') for q in (.015, .85)]; [bt(q0, q1, YV+.01, YV+.05, z, z+h, 'qn2') for z, h in ((.03, .22), (2.17, .07))]; LOIN or tube([(s*.11, YV+.01, .85), (s*.11, YV-.06, .88), (s*.11, YV-.06, 1.34), (s*.11, YV+.01, 1.37)], .014, 'qme', 6, L=9)
    [buis(s*1.42, YV-.45, .30, 5+s) for s in S2]
    # le porte-menu de cuivre, l'enseigne ronde en drapeau
    with G.at(-2.55, YV-.42, 0): lathe(0, 0, 0, [(.17, 0), (.16, .02), (.02, .035), (.02, 1.15)], 'qor', F3(14, 9, 6), L=9); G.add([(-.20, .10, 1.12), (.20, .10, 1.12), (.20, .22, 1.66), (-.20, .22, 1.66)], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], 'qor', L=9); G.add([(-.175, .098, 1.15), (.175, .098, 1.15), (.175, .208, 1.63), (-.175, .208, 1.63)], [np.array([[0, 1, 2, 3]])], 'qcr', L=9)
    [bt(6.72, 6.76, -.55, -.10, z, z+.035, 'qn3') for z in (3.42, 3.98)]; nappe([[(x, -.92+.42*math.cos(t), 3.72+.42*math.sin(t)) for t in np.linspace(0, 2*pi, F3(33, 21, 13))] for x in (6.66, 6.82)], 'qn3', vers=None, double=True, L=9)
    for x in (-5.2, -1.7, 1.7, 5.2) if not LOIN else (): tube([(x, -.20, 4.30), (x, -.52, 4.40), (x, -.66, 4.30)], .012, 'qor', 5, L=9); lathe(x, -.68, 4.16, [(.10, 0), (.085, .06), (.03, .13), (.015, .16)], 'qor', F3(12, 8, 6), L=9)
def cadre(x0, x1, z0, z1, y):   # une moulure rectangulaire
    [bt(a, b, y-.018, y, c, d, 'qn2', .004) for a, b, c, d in ((x0, x1, z0, z0+.03), (x0, x1, z1-.03, z1), (x0, x0+.03, z0, z1), (x1-.03, x1, z0, z1))]
def enseignes_p():
    disque(-2.10, 3.64, .47, -.145, .06); lettres('Pizza Hut', .12, -.145, 3.44, .50, .05, 'qbl', ITA)
    for s in S2:
        with G.at(6.74+s*.082, -.92, 0, rz=s*pi/2): disque(0, 3.72, .40, 0)
    LOIN or [lettres(t, x, -.148, 3.28, .085, .003, 'qor', SAN) for t, x in (('PIZZAS PÂTE ÉPAISSE', -5.15), ('SUR PLACE & À EMPORTER', 5.0))]
    LOIN or [boule(x, -.68, 4.15, .045, 'qlu', nu=8, nv=5) for x in (-5.2, -1.7, 1.7, 5.2)]
    bt(-.80, .80, YV-.01, YV+.02, 2.34, 2.54, 'qn3'); LOIN or lettres('ENTRÉE', 0, YV-.013, 2.39, .10, .002, 'qlu', SAN)
def salle_p():   # vue de la rue : la véranda et le devant de la salle
    D = 3.0; G.add([(-6.5, YV+.06, .025), (6.5, YV+.06, .025), (6.5, D, .025), (-6.5, D, .025)], [np.array([[0, 1, 2, 3]])], 'qbo', L=9); quad_(-6.5, 6.5, D, .025, 3.35, 'qbr'); quad_(-6.5, 6.5, D-.004, .025, 1.0, 'qb2'); quad_(-6.5, 6.5, D-.006, 1.0, 1.05, 'qor'); nappe([[(x, y, 3.35) for x in (-6.5, 6.5)] for y in (-.1, D)], 'qcr', vers=(0, 0, -1), L=9)
    for s in S2: nappe([[(s*6.5, y, z) for y in (0, D)] for z in (.025, 3.35)], 'qbr', vers=(-s, 0, 0), L=9)
    LOIN or [quad_(x, x+.012, y0, .0255, .026, 'qb2') for x, y0 in ()]
    for i, x in enumerate((-5.6, -3.7, 3.7, 5.6)):   # les tables de la véranda
        table_n(x, -1.02, .80, .74, i); [chaise_x(x+q*.62, -1.02, -q*pi/2) for q in S2]; [couverts(x+q*.20, -1.02, -q*pi/2) for q in S2]; (i in (1, 2)) and pizza_h(x, -1.02, .766, .15, 4+i)
    for i, x in enumerate((-4.6, -2.2, 2.2, 4.6)): table_n(x, 1.35, .80, .74, i+4); [chaise_x(x+q*.62, 1.35, -q*pi/2) for q in S2]
    [lampe_p(x, 1.35, 2.02, 3.35, .25) for x in (-4.6, -2.2, 2.2, 4.6)]
    for i, x in enumerate((-5.3, -3.4, 3.4, 5.3)): bt(x-.62, x+.62, D-.05, D-.01, 1.38, 2.72, 'qn3'); affiche(x, 1.42, 1.16, 1.26, D-.055, i)
    bt(-1.9, 1.9, 2.55, 2.95, .025, 1.02, 'qn3'); bt(-1.95, 1.95, 2.50, D, 1.02, 1.07, 'qme'); logo(0, .55, 1.5, .46, 2.545); bt(-1.5, 1.5, 2.86, 2.98, 1.55, 2.55, 'qme'); quad_(-1.35, 1.35, 2.855, 1.75, 2.10, 'qfo'); [pizza_h(x, 2.72, 1.07, .16, 1+i) for i, x in enumerate((-1.3, -.75, .8, 1.35))]
def feux_p(): [boule(x, 1.35, 2.08, .06, 'qlu', nu=8, nv=5) for x in (-4.6, -2.2, 2.2, 4.6)]; [boule(x, y, 2.62+.42*(y-YV)/1.9, .028, 'qlu', nu=6, nv=4) for x in AFR(-6.2, 6.3, .62) for y in ((-1.55, -.55) if not LOIN else (-1.0,))]
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    G.objet(N('p_ph')); facade_p(); G.objet(N('i_ph')); salle_p(); G.objet(N('lum_ph')); enseignes_p(); feux_p()
if __name__ == '__main__':
    tout(False); tout(True)
    _U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
    finition('pizzahut', sols={}, vu=('i_ph', 'lum_ph'), r_l=.06, clair=.0)

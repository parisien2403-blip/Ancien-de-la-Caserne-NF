# Le ravalement de la rue du Faubourg-Poissonnière : l'échafaudage tubulaire (cadres, colliers, planchers de bois, garde-corps, échelles), ses pieds réglables, la poulie et son seau, la bâche de l'entreprise
#   python chantier.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant (le mur est à y = 0), z en haut ; une travée : 2,30 m de large, 2 m de haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/hauteville.py').read().split('\n# ------------------------------------------------------------------ Saint-Vincent-de-Paul')[0])
for n, c, k in (('galv', '#a9aeb1', {}), ('coll', '#7d8286', {}), ('pla', '#a98d62', {}), ('pla2', '#917650', {}), ('pla3', '#bda078', {}), ('ech_r', '#b5402c', {}), ('bac', '#dfe6ee', {}), ('bab', '#1d3f73', {}), ('bar', '#c0232c', {}), ('cor', '#c8b48c', {}), ('sea', '#4b5257', {}), ('gra', '#8d8678', {})): mat(n, c, **k)
_lire('hauteville.py', 'lathe_y0(', '\ndef ')
YI, YE, W_, H_ = -.52, -1.40, 2.30, 2.00
def tb(a, b, r=.0242, m='galv'): tube([a, b], r, m, F3(9, 6, 4), L=3)
def collier(x, y, z):
    if LOIN: return
    lathe(x, y, z-.03, [(.026, 0), (.037, .004), (.037, .056), (.026, .06)], 'coll', F3(9, 6, 4), L=9); bx(x+.028, x+.062, y-.016, y+.016, z-.018, z+.018, 'coll', .004, 9); boule(x+.066, y, z, .012, 'coll', nu=6, nv=4)
def cadre():
    G.objet(N('m_echm'))
    for y in (YI, YE): tb((0, y, 0), (0, y, H_)); lathe(0, y, H_-.09, [(.0242, 0), (.031, .008), (.031, .15), (.0242, .158)], 'coll', F3(9, 6, 4), L=9)
    tb((0, YI+.10, 1.94), (0, YE-.10, 1.94)); tb((0, YI, 1.02), (0, YE, 1.02), .018)
    for y in (YI, YE): collier(0, y, 1.90); collier(0, y, 1.02)
    if not LOIN: tb((0, YI, 1.90), (0, -.02, 1.90), .016); lathe(0, -.03, 1.90, [(0, 0), (.05, 0), (.05, .012), (0, .012)], 'coll', 8, L=9)   # (l'amarrage au mur)
def travee():
    G.objet(N('m_ech')); h = W_/2
    for z, y in ((1.94, YI), (1.94, YE), (1.02, YE), (.54, YE)): tb((-h, y, z), (h, y, z))
    n, y0, y1 = 4, YI-.03, YE+.05; w = (y1-y0)/n
    for k in range(n):
        a, b = sorted((y0+k*w, y0+(k+1)*w)); d = R_.uniform(-.004, .004); m = ('pla', 'pla2', 'pla3', 'pla')[k]; bx(-h+.012, h-.012, a+.006, b-.006, 1.968+d, 2.008+d, m, .004, 3)
        if not LOIN: [bx(*sorted((s*(h-.10), s*(h-.055))), a+.004, b-.004, 1.966+d, 2.0105+d, 'galv', .001, 9) for s in S2]; [bx(x-.0015, x+.0015, a+.02+.03*q, a+.023+.03*q, 2.008+d, 2.0095+d, 'pla2', .0004, 9) for q in range(0)]
    bx(-h+.012, h-.012, YE+.028, YE+.052, 0.01, .16, 'pla2', .003, 3)
    if not LOIN: [bx(*sorted((s*(h-.12), s*(h-.06))), YE+.024, YE+.056, .008, .162, 'galv', .001, 9) for s in S2]
def diagonale(): G.objet(N('m_echd')); h = W_/2; tb((-h, YE-.05, .03), (h, YE-.05, 1.97), .021); collier(-h+.02, YE-.03, .06); collier(h-.02, YE-.03, 1.94)
def echelle():
    G.objet(N('m_eche')); x0, y = -.45, YI-.20; f = lambda t, s: (x0+.95*t, y+s*.19, .02+1.98*t+.0)
    for s in S2: tube([f(0, s), f(1.18, s)], .017, 'ech_r', F3(7, 5, 4), L=9)
    for k in range(F3(7, 7, 4)): t = (k+.5)/F3(7, 7, 4); tube([f(t, -1), f(t, 1)], .012, 'galv', F3(6, 5, 3), L=9)
def pied():
    G.objet(N('m_echp'))
    for y in (YI, YE):
        bx(-.16, .16, y-.12, y+.12, 0, .045, 'pla2', .006, 9); bx(-.075, .075, y-.075, y+.075, .045, .053, 'coll', .002, 9); lathe(0, y, .053, [(.018, 0), (.018, .30)], 'coll', F3(8, 6, 4), L=9); lathe(0, y, .23, [(.02, 0), (.045, .004), (.045, .026), (.02, .03)], 'coll', F3(10, 7, 5), L=9); tb((0, y, .25), (0, y, .36))
        if not LOIN: lz(-.10, .10, y-.012, y+.012, .238, .252, 'coll', .003, L=9)
    n = F3(12, 12, 4)   # le ruban rouge et blanc, à hauteur d'homme
    if n: [lathe(0, YE, .36+1.2*k/n, [(.0262, 0), (.0262, 1.2/n)], 'bar' if k % 2 else 'bac', F3(9, 6, 4), L=9) for k in range(n)]
def poulie():   # tout en haut : la potence, la poulie, la corde et le seau qui pend
    G.objet(N('m_echt')); y = YE-.62; tb((0, YE+.1, 1.2), (0, y-.06, 1.2)); tb((0, YE, .55), (0, y+.10, 1.18), .018); collier(0, YE, 1.2); collier(0, YE, .56); tb((0, YE, 0), (0, YE, 1.35))
    with G.at(0, y, 1.02, ry=pi/2): lathe(0, 0, -.025, [(0, 0), (.11, 0), (.095, .018), (.095, .032), (.11, .05), (0, .05)], 'ech_r', F3(18, 12, 7), L=9)
    tube([(0, y, 1.02), (0, y, 1.2)], .012, 'coll', 5, L=9); B = -7.2; tube([(0, y-.10, 1.02), (0, y-.10, B+.42)], .009, 'cor', F3(5, 4, 3), L=9); tube([(0, y+.10, 1.02), (0, y+.13, -3), (0, YE-.03, -6.2)], .009, 'cor', F3(5, 4, 3), L=9)
    lathe(0, y-.10, B, [(0, 0), (.105, 0), (.112, .01), (.150, .27), (.158, .275), (.158, .29), (.146, .29), (.12, .24)], 'sea', F3(18, 12, 7), L=9); lathe(0, y-.10, B+.235, [(0, 0), (.13, 0)], 'gra', F3(14, 9, 6), L=9)
    tube([(.152*math.cos(a), y-.10, B+.28+.14*math.sin(a)) for a in np.linspace(0, pi, F3(13, 9, 5))], .006, 'coll', 4, L=9)
def bache():   # la bâche tendue au garde-corps : le bandeau, les lettres, les œillets et les sandows, quelques plis
    G.objet(N('m_echb')); w, h, y = 2.18, .98, YE-.045; f = lambda x, z: (x, y-.012*math.sin(x*2.1+.6)*math.sin(z*3.)-.006*math.sin(x*7.+z*4.), z)
    nx, nz = F3(28, 14, 6), F3(12, 6, 3)
    def bout(z0, z1, m, n): nappe([[f(x, z) for x in np.linspace(-w, w, nx)] for z in np.linspace(z0, z1, n)], m, vers=(0, -1, 0), L=2)
    bout(0, .10, 'bar', 2); bout(.10, h-.20, 'bac', nz); bout(h-.20, h, 'bab', 3); nappe([[(p[0], p[1]+.006, p[2]) for p in [f(x, z) for x in np.linspace(-w, w, nx)]] for z in np.linspace(0, h, 3)], 'bac', vers=(0, 1, 0), L=2)
    lettres('RAVALEMENT', 0, y-.022, .38, .27, .004, 'bab', 'LiberationSans-Bold.ttf', 1.12); lettres('PIERRE  ·  ENDUITS  ·  ZINGUERIE', 0, y-.022, .19, .095, .004, 'bab', 'LiberationSans-Bold.ttf', 1.08); lettres('MAISON FONDÉE EN 1921', 0, y-.022, h-.145, .085, .004, 'bac', 'LiberationSans-Bold.ttf', 1.15)
    if not LOIN: [(lathe_y0(x, y-.018, z, [(.026, 0), (.026, .005), (.013, .005)], 'coll'), tube([(x, y-.02, z), (x, YE, z+s*.09)], .006, 'nr', 4, L=9)) for x in np.linspace(-w+.06, w-.06, 7) for z, s in ((h-.05, 1), (.05, -1))]
def mat_metro():   # le mât Dervaux des années trente : le socle, la hampe à bagues, le caisson « MÉTRO » en lettres blanches sur fond rouge, le globe laiteux
    G.objet(N('m_mta')); lathe(0, 0, 0, [(.20, 0), (.20, .10), (.17, .14), (.15, .55), (.17, .60), (.13, .66), (.075, .78), (.07, 2.30), (.095, 2.33), (.095, 2.40), (.06, 2.44), (.055, 2.60)], 'fonte', F3(20, 12, 7), L=3)
    LOIN or [tube([(.152*math.cos(a), .152*math.sin(a), .18), (.146*math.cos(a), .146*math.sin(a), .52)], .012, 'fonte', 4, L=9) for a in np.linspace(0, 2*pi, 9)[:-1]]
    bx(-.52, .52, -.075, .075, 2.60, 3.06, 'fonte', .02, 3)
    for s in S2:
        with G.at(0, 0, 0, rz=0 if s < 0 else pi): bx(-.485, .485, -.084, -.074, 2.635, 3.025, 'bar', .004, 9); lettres('MÉTRO', 0, -.084, 2.735, .215, .010, 'bac', 'LiberationSans-Bold.ttf', 1.02); [bx(-.45, .45, -.090, -.083, z, z+.012, 'bac', .002, 9) for z in (2.665, 2.985)]
    lathe(0, 0, 3.06, [(.075, 0), (.05, .03), (.045, .10), (.10, .14), (.105, .17)], 'fonte', F3(14, 9, 6), L=9); lathe(0, 0, 3.61, [(.05, 0), (.03, .03), (0, .06)], 'fonte', F3(12, 8, 5), L=9)
    G.objet(N('lum_mta')); boule(0, 0, 3.42, .20, 'lampe', nu=F3(16, 10, 7), nv=F3(10, 7, 4))
def chantier(): mat_metro(); cadre(); travee(); diagonale(); echelle(); pied(); poulie(); bache()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.; chantier()
tout(False); tout(True)
if __name__ == '__main__': finition('chantier', vu=('lum_mta',), sols={n: None for n in G.objs}, r_l=.05, clair=.18)

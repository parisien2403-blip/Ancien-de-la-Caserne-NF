# Les maisons de plâtre du faubourg Poissonnière : l'enduit lissé, le chambranle nu, l'appui à barreaux, les persiennes de bois rabattues au mur, la corniche simple (d'après les vues de rue Panoramax)
#   python faubourg.py <dossier> [échantillons] [leger|compte|apercu]     Les travées, les rez-de-chaussée et les toits sont ceux de haussmann.py : ici, seulement ce qui change
import haussmann as H, sculpt; from haussmann import *; from sculpt import *; from sculpt import _maillage; from haussmann import bx
mat('platre_f', '#efe9dd', tex='enduit', ech=3.); mat('nu_f', '#f4efe5', tex='enduit', ech=2.); mat('volet', '#ffffff')
PW = P/2
def paroi():
    q = lambda a, b, c, d: nappe([[(a, 0, z), (b, 0, z)] for z in (c, d)], 'platre_f', vers=(0, -1, 0)); q(-PW, -W, 0, HE); q(W, PW, 0, HE); q(-W, W, Z1, HE); q(-W, W, 0, Z0)
    for s in S2: nappe([[(s*W, y, z) for y in (0, .30)] for z in (Z0, Z1)], 'nu_f', vers=(-s, 0, 0))
    nappe([[(x, y, Z1) for y in (0, .30)] for x in (-W, W)], 'nu_f', vers=(0, 0, -1)); nappe([[(x, y, Z0) for y in (0, .30)] for x in (-W, W)], 'nu_f', vers=(0, 0, 1))
def chambranle(l=.13, s=.03):
    [bx(*sorted((s_*W, s_*(W+l))), -s, .0, Z0, Z1+l, 'nu_f', .008) for s_ in S2]; bx(-W, W, -s, .0, Z1, Z1+l, 'nu_f', .008)
    H.bande(-W-.18, W+.18, [(0, Z0-.10), (.06, Z0-.08), (.10, Z0-.04), (.10, Z0), (0, Z0+.015)], 'nu_f')
def appui():   # la barre d'appui : deux lisses, des barreaux ronds, une frise de losanges
    y = -.05; [bx(-W+.005, W-.005, y-.012, y+.012, z, z+.024, 'fonte', .004, L=9) for z in (Z0+.10, Z0+.78, Z0+.98)]
    n = 6 if LOINF[0] else 11
    for x in np.linspace(-W+.06, W-.06, n): tube([(x, y, Z0+.10), (x, y, Z0+.79)], .009 if not LOINF[0] else .014, 'fonte', 5 if not LOINF[0] else 3, L=9)
    if not LOINF[0]:
        X = np.linspace(-W+.06, W-.06, 9)
        for a, b in zip(X, X[1:]): m = (a+b)/2; tube([(a, y, Z0+.89), (m, y, Z0+.965), (b, y, Z0+.89), (m, y, Z0+.815), (a, y, Z0+.89)], .007, 'fonte', 4, L=9)
        tube([(-W, y, Z0+1.01), (W, y, Z0+1.01)], .020, 'fonte', 7, L=9)
def vantail(x0, x1, y0, ep=.036, sens=1):   # une persienne de bois : le cadre, la traverse, les lames inclinées, les pentures, l'arrêt
    y1 = y0+ep; z0, z1 = Z0+.03, Z1-.02; zm = Z0+1.02
    [bx(a, b, y0, y1, z0, z1, 'volet', .006, L=9) for a, b in ((x0, x0+.07), (x1-.07, x1))]; [bx(x0+.06, x1-.06, y0, y1, a, b, 'volet', .006, L=9) for a, b in ((z0, z0+.12), (zm, zm+.09), (z1-.08, z1))]
    if LOINF[0]: nappe([[(x, y0+.012, z) for x in (x0+.06, x1-.06)] for z in (z0, z1)], 'volet', vers=(0, -1, 0), L=9); [bx(x0+.07, x1-.07, y0+.002, y0+.014, z, z+.05, 'volet', .001, L=9) for z in np.arange(z0+.18, z1-.12, .16)]; return
    for a, b in ((z0+.12, zm), (zm+.09, z1-.08)):
        n = round((b-a)/(.052 if not MOB else .078)); e = (b-a)/n
        for i in range(n): z = a+i*e; nappe([[(x, y0+.004, z+.002) for x in (x0+.066, x1-.066)], [(x, y1-.004, z+e*1.15) for x in (x0+.066, x1-.066)]], 'volet', vers=(0, -1, .6), L=9); nappe([[(x, y0+.004, z+.002) for x in (x0+.066, x1-.066)], [(x, y0+.006, z-.008) for x in (x0+.066, x1-.066)]], 'volet', vers=(0, -1, 0), L=9)
    for z in (z0+.06, z1-.05): bx(x0+.02 if sens < 0 else x0-.01, x1+.01 if sens < 0 else x1-.02, y0-.007, y0, z-.016, z+.016, 'fonte', .003, L=9)
LOINF = [False]
def faire(loin):
    LOINF[0] = H.LOIN = loin; H.R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; N = lambda n: n+('_l' if loin else '')
    G.objet(N('fb_e')); paroi(); chambranle(); appui()
    if not loin: tube([(PW-.07, -.012, z) for z in (0, HE)], .010, 'zinc2', 4, L=9)   # le câble qui descend le long du mur
    G.objet(N('fb_f')); H.croisee(); H.rideau()
    G.objet(N('fb_v')); [vantail(*sorted((s*(W+.015), s*(W+.625))), -.080, sens=s) for s in S2]
    if not loin: [bx(s*(W+.60)-.02, s*(W+.60)+.02, -.12, -.03, Z0-.02, Z0+.03, 'fonte', .006, L=9) for s in S2]
    G.objet(N('fb_c')); vantail(-W+.01, -.006, .05, sens=-1); vantail(.006, W-.01, .05); nappe([[(x, .15, z) for x in (-W, W)] for z in (Z0, Z1)], 'noir', vers=(0, -1, 0))
    G.objet(N('fb_cord')); H.bande(-PW, PW, [(0, -.10), (.035, -.09), (.06, -.05), (.06, .03), (0, .06)], 'nu_f', False)
    G.objet(N('fb_corn')); H.bande(-PW, PW, [(0, -.42), (.05, -.40), (.05, -.30), (.09, -.26), (.12, -.18), (.24, -.12), (.34, -.09), (.36, -.02), (.40, .02), (.40, .08), (0, .10)], 'nu_f', False)
    H.bande(-PW, PW, [(.30, .07), (.43, .09), (.47, .15), (.47, .20), (.44, .20), (.42, .12), (.0, .11)], 'zinc', False)
    if not loin: [bx(x-.015, x+.015, -.48, -.05, .19, .21, 'zinc2', .002, L=9) for x in np.arange(-PW+.33, PW, .65)]
for k in list(G.objs): del G.objs[k]
faire(False); faire(True)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/faubourg.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        for n in NOMS:
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); y = .45 if n != 'fb_v' else 0
            me = bpy.data.meshes.new('fond'); me.from_pydata([(-9, y, -9), (9, y, -9), (9, y, 9), (-9, y, 9)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.06).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/faubourg{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

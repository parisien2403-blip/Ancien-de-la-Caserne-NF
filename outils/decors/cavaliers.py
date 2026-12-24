# Les deux cavaliers du Sacré-Cœur (Hippolyte Lefebvre, 1927) : Jeanne d'Arc, l'épée au ciel ; Saint Louis, l'épée tenue comme une croix et la couronne d'épines
#   python cavaliers.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y vers l'avant, z en haut ; le cheval est celui du parvis de Notre-Dame (parvis.py), les cavaliers sont neufs
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__)); exec(open(ICI+'/parvis.py').read().split("def statue():")[0])
def cavalier(k):
    G.objet(N(('jeanne', 'louis')[k])); n5 = lambda a, b=5: a if not LOIN and not MOB else b
    with G.at(0, 0, 0, sc=1.7):
        glaise('cheval', ((-.52, -1.72, -.02), (.52, 1.42, 2.42)), .024, 9000, cheval, 'vdg'); glaise('emp', ((-.75, -.62, .88), (.62, .40, 2.46)), .021, 6000, corps_empereur, 'vdg')
        with G.at(0, -.055, 2.435, sc=.140): glaise('teteJ', ((-1.1, -1.2, -1.7), (1.1, 1.0, 1.15)), .055, 3000, lambda g: visage(g, False, False), 'vdg', ang=70)
        def tapis(u, v): t = (u-.5)*2; a = t*1.62; return ((.375+.02*abs(t))*math.sin(a), -.24+.56*v, 1.215+.40*math.cos(a)-(abs(t) > .6)*(abs(t)-.6)*(.55+.5*k))
        drap(tapis, n5(24, 10), n5(6, 3), 'vdg2', .02); [ruban([tapis(u, v) for u in np.linspace(0, 1, n5(14, 7))], .014, k=1) for v in (.03, .97)]
        for s in S2:   # la bride, les rênes, le poitrail
            ruban([(0, -1.085, 2.185), (s*.112, -1.12, 2.10), (s*.128, -1.27, 1.86), (s*.098, -1.43, 1.60)], .013); ruban([(0, -1.475, 1.735), (s*.098, -1.41, 1.70), (s*.095, -1.33, 1.63), (0, -1.33, 1.60)], .012); ruban([(s*.098, -1.43, 1.60), (s*.20, -1.06, 1.60), (s*.215, -.72, 1.74), (.13+s*.04, -.42, 1.80)], .013); ruban([(0, -.880, 1.26), (s*.18, -.80, 1.30), (s*.325, -.52, 1.36), (s*.345, -.22, 1.42)], .023)
            lisr([(s*.37, -.22, 1.40), (s*.395, -.28, 1.12)], .012, 'vdg3', 5, 1)
        # la selle à haut troussequin
        nappe([[(.25*math.sin(a), y, 1.50+.10*math.cos(a)+h) for a in np.linspace(-1.5, 1.5, n5(12, 6))] for y, h in ((.20, -.02), (.25, .22), (.29, .24), (.31, -.04))], 'vdg2')
        x, y = -.565, -.365
        if k == 0:   # Jeanne : l'armure de plates, la jupe d'acier, l'épée brandie, l'oriflamme roulé
            for j in range(5): r = .205+.022*j; tube([(r*math.cos(a), .02+r*.82*math.sin(a), 1.90-.065*j) for a in np.linspace(0, 2*pi, n5(25, 9))], .020, 'vdg3', n5(6, 4), L=9)
            for s in S2:
                for j in range(3): boule(s*(.255+.022*j), .02, 2.17-.055*j, .118, 'vdg3', (1, 1, .42), n5(14, 7), n5(8, 4))
                boule(s*.37, -.38, 1.49, .098, 'vdg3', (1, 1, 1.05), n5(12, 7), n5(8, 4))
            tube([(0, -.158, 1.86), (0, -.178, 2.02), (0, -.142, 2.14)], .014, 'vdg3', 5); lathe(0, -.01, 2.225, [(.135, 0), (.145, .03), (.11, .06), (.098, .065)], 'vdg3', n5(18, 8), L=9)
            G.add([(x+a*w, y+b*.009, z) for z, w in ((2.52, .034), (3.62, .024)) for a, b in ((-1, 0), (0, -1), (1, 0), (0, 1))]+[(x, y, 3.78)], [np.array([[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]), np.array([[4+i, 4+(i+1) % 4, 8] for i in range(4)])], 'vdg3', L=9, ang=10, dehors=True)
            lisr([(x-.17, y, 2.47), (x, y, 2.50), (x+.17, y, 2.47)], [.018, .026, .018], 'vdg3', 7, 2); tube([(x, y, 2.20), (x, y, 2.50)], .020, 'vdg3', 7); boule(x, y, 2.17, .036, 'vdg3', nu=9, nv=6)
        else:   # Saint Louis : le grand manteau, la couronne fleurdelisée, l'épée tenue comme une croix, la couronne d'épines contre la poitrine
            def manteau(u, v): t = (u-.5)*2; w = v**.85; pl_ = math.sin(t*15+1.2*v)*(.010+.040*v); a = t*(1.45+.10*w); R = .235+.27*w; return (R*math.sin(a)*(1+pl_*.6), .10+.86*w*(1-.12*t*t)+.03*math.cos(a)+pl_*math.cos(a)*.6, 2.205-.66*w**1.05-(1-math.cos(a))*(.05+.52*w)+pl_*.75*math.cos(a))
            drap(manteau, n5(50, 16), n5(20, 6)); ruban([manteau(u, 1.) for u in np.linspace(0, 1, n5(24, 9))], .018, k=2)
            lathe(0, -.040, 2.520, [(.100, 0), (.116, .004), (.116, .026), (.107, .032), (.110, .060), (.100, .062)], 'vdg3', n5(20, 9), L=9)
            for q in range(8): a = q*pi/4; c, d = math.cos(a), math.sin(a); h = .06 if q % 2 else .11; lisr([(.108*c, -.04+.108*d, 2.575), (.114*c, -.04+.114*d, 2.575+h*.5), (.120*c, -.04+.120*d, 2.575+h)], [.012, .024, .004], 'vdg3', n5(6, 4), 2)
            G.add([(x+a*w, y+b*.009, z) for z, w in ((2.22, .036), (1.28, .026)) for a, b in ((-1, 0), (0, -1), (1, 0), (0, 1))]+[(x, y, 1.14)], [np.array([[i, (i+1) % 4, 4+(i+1) % 4, 4+i] for i in range(4)]), np.array([[4+i, 4+(i+1) % 4, 8] for i in range(4)])], 'vdg3', L=9, ang=10, dehors=True)
            tube([(x, y, 2.20), (x, y, 2.80)], .020, 'vdg3', 7); lisr([(x-.19, y, 2.56), (x, y, 2.585), (x+.19, y, 2.56)], [.020, .027, .020], 'vdg3', 7, 2); boule(x, y, 2.83, .040, 'vdg3', nu=9, nv=6)
            q = np.random.default_rng(5)
            for j in range(3): lisr([(.13+(.105+.010*math.sin(5*t+j*2))*math.cos(t), -.47+.03*math.sin(3*t+j), 1.86+(.105+.010*math.cos(4*t+j*2))*math.sin(t)) for t in np.linspace(0, 2*pi, n5(15, 9))], .011, 'vdg2', 5, 2)
            LOIN or MOB or [tube([(.13+.105*math.cos(t), -.47, 1.86+.105*math.sin(t)), (.13+.105*math.cos(t)+q.normal(0, .03), -.47+q.normal(0, .035), 1.86+.105*math.sin(t)+q.normal(0, .03))], [.006, .001], 'vdg2', 4) for t in np.linspace(0, 6.2, 26)]
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(9); sculpt.FIN = .5 if (loin or MOB) else 1.; cavalier(0); cavalier(1)
tout(False)
if __name__ == '__main__':
    NOMS = [n for n in G.objs if G.objs[n]]; D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; print({n: len(d['T']) for n, d in D0.items()}, round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv: sys.exit()
    TMP = os.environ.get('TMPDIR', '/tmp')+'/cavaliers.pkl'
    if MOB: A = pickle.load(open(TMP, 'rb')); [copier(D0[n], A[n]) for n in NOMS]
    else:
        seul = [q for q in os.environ.get('SEUL', '').split(',') if q]; VX = pickle.load(open(TMP, 'rb')) if seul else {}
        for n in NOMS:
            if n.endswith('_l'): copier(D0[n], D0[n[:-2]]); continue
            if seul and n in VX and n not in seul: D0[n] = VX[n]; continue
            scene(); o, D = poser(n); c_ = bpy.context.scene.cycles; c_.max_bounces = 2; c_.diffuse_bounces = 1; fond((1, 1, 1), 1.); z = -.01 if n != '?' else .13; me = bpy.data.meshes.new('fond'); me.from_pydata([(-9, -9, z), (9, -9, z), (9, 9, z), (-9, 9, z)], [], [(0, 1, 2, 3)]); bpy.context.scene.collection.objects.link(bpy.data.objects.new('fond', me))
            c = remplir(D, cuire(o, SPP)); J = lisse(D, c, r=.03).mean(1, keepdims=True); D['J'] = np.repeat(np.clip(J, 0, 1.2), 3, 1); D['L'] = D['J']*0; D0[n] = D; print(n, np.percentile(J, [2, 50, 98]).round(3), round(time.time()-t0), 's', flush=True)
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); f = f"{OUT}/cavaliers{'-l' if MOB else ''}.bin"; ecrire(f, D0, {}); print(f, os.path.getsize(f)//1024, 'Ko', round(time.time()-t0), 's')

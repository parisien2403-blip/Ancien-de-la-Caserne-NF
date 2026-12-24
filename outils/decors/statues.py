# L'atelier des statues : chaque personnage est modelé pièce par pièce (drapé, bras, tête, attribut), puis fondu en une seule pierre. Hauteur 1, tourné vers -Y.
from sculpt import *; import sculpt, os, pickle
MOD = {}
def modele(nom, f, vox=.009, nf=2000, leger=600, lis=1):
    """nom -> (sommets, triangles) ; f() pose les pièces ; la version légère a moins de facettes"""
    F0 = sculpt.FIN; sculpt.FIN = 1.; cur, st = G.cur, G.st; G.st = []; G.objs['_t'] = []; G.cur = '_t'; f(); P = G.objs.pop('_t'); G.cur, G.st = cur, st; sculpt.FIN = F0
    V, T, o = [], [], 0
    for v, t, *_ in P: V.append(v); T.append(t+o); o += len(v)
    me = bpy.data.meshes.new('m'); me.from_pydata(np.concatenate(V).tolist(), [], np.concatenate(T).tolist()); ob = bpy.data.objects.new('m', me); bpy.context.scene.collection.objects.link(ob)
    m = ob.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = vox; m = ob.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = lis
    dg = bpy.context.evaluated_depsgraph_get(); n = len(ob.evaluated_get(dg).data.polygons)*2; m = ob.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, (nf if F0 == 1 else leger)/max(1, n)); dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg).data; e.calc_loop_triangles()
    MOD[nom] = (np.array([v.co[:] for v in e.vertices]), np.array([t.vertices[:] for t in e.loop_triangles])); bpy.data.objects.remove(ob)
def pose(nom, x, y, z, h, m, rz=0, ry=0, rx=0):
    V, T = MOD[nom]
    with G.at(x, y, z, rz=rz, ry=ry, rx=rx): G.add(V*h, [T], m, L=99, ang=62)
# ------------------------------------------------------------------ le corps drapé
def corps(debout=True, plis=11, larg=1., ph=0, manteau=1, bas=0.):
    Z = np.linspace(bas, .845, 34); th = np.linspace(0, 2*pi, 80, endpoint=False); a = np.interp(Z, [0, .08, .3, .5, .62, .72, .79, .825, .845], [.150, .138, .122, .116, .112, .126, .130, .085, .045])*larg; b = np.interp(Z, [0, .08, .3, .5, .62, .72, .79, .825, .845], [.112, .102, .092, .088, .080, .084, .070, .052, .040])*larg; O = []
    for z, p, q in zip(Z, a, b):
        am = .24*np.interp(z, [0, .2, .55, .70, .8], [1, .95, .55, .18, 0]); w = np.abs(np.sin((th*plis+ph+z*3.5*np.sin(th+ph))/2))**.6*2-1; w2 = np.sin(th*(plis//2)+2*ph+z*7); k = 1+am*(w*.75+w2*.35); O.append(np.stack([p*k*np.cos(th), q*k*np.sin(th), np.full(80, z)], 1))
    O = np.array(O); nappe(O, 'x', ferme=True); G.add(O[0], [np.arange(80)[::-1][None]], 'x', L=9); G.add(O[-1], [np.arange(80)[None]], 'x', L=9)
    if manteau:   # les grands plis en biais, de l'épaule à la hanche, et les pans qui tombent
        s = 1 if manteau > 0 else -1
        for i in range(6): t = i/5; lisr([(s*(.115-.02*t), -.045, .775-.05*t), (s*(.03-.03*t), -.092, .66-.10*t), (-s*(.06+.02*t), -.095, .57-.125*t), (-s*.118, -.05, .54-.13*t)], [.010, .015, .016, .009], 'x', 6, 5)
        for i in range(4): x = -s*(.118-.022*i); lisr([(x, -.046-.012*i, .57-.03*i), (x*1.03, -.062-.011*i, .34), (x*1.08, -.066-.011*i, .10+.035*i)], [.016, .022, .019], 'x', 6, 5)
    for s in (-1, 1): boule(s*.05, -.115, .012, .03, 'x', (.85, 1.7, .62), 10, 7)
def tete(barbe=1, cheveux=1, couronne=0, voile=0, mitre=0, aur=0, z=.915, x=0, y=-.008, e=1.):
    with G.at(x, y, z, sc=e):
        boule(0, 0, 0, .052, 'x', (.92, 1.08, 1.28), 18, 14); tube([(0, .008, -.10), (0, .004, -.04)], .028, 'x', 10); lisr([(0, -.052, .022), (0, -.076, -.006), (0, -.060, -.014)], [.008, .012, .008], 'x', 6, 3); boule(0, -.045, -.034, .014, 'x', (1.2, .8, .5), 8, 5); boule(0, -.040, -.056, .015, 'x', (1, .9, .8), 8, 5)
        for s in (-1, 1): lisr([(s*.006, -.056, .020), (s*.022, -.060, .028), (s*.038, -.038, .018)], [.006, .007, .004], 'x', 6, 3); boule(s*.021, -.050, .008, .0095, 'x', (1.2, .7, .8), 7, 5); boule(s*.028, -.038, -.016, .015, 'x', (1, .7, 1), 8, 5)
        if cheveux:
            boule(0, .024, .016, .058, 'x', (1., .95, 1.14), 16, 12)
            for s in (-1, 1):
                for k in range(4): lisr([(s*(.046+.004*k), -.008+.02*k, .036), (s*(.060+.002*k), -.004+.02*k, 0), (s*(.056+.004*k), -.002+.022*k, -.038), (s*(.066+.002*k), -.004+.022*k, -.076)], [.012, .015, .014, .009], 'x', 6, 5)
        if barbe:
            for k in range(-3, 4): lisr([(k*.0125, -.042+abs(k)*.004, -.040), (k*.013, -.054+abs(k)*.004, -.068), (k*.009, -.050+abs(k)*.003, -.098-.014*(3-abs(k))*.6)], [.012, .013, .006], 'x', 6, 4)
        if voile:
            Z = np.linspace(-.13, .068, 14); th = np.linspace(-.18*pi, 1.18*pi, 26); nappe([[((.060+.032*max(0, -u)/.13+.004*math.sin(t*9))*math.cos(t)*(max(0, 1-(max(0, u-.02)/.052)**2))**.5, (.066+.02*max(0, -u)/.13)*math.sin(t)*(max(0, 1-(max(0, u-.02)/.052)**2))**.5-.012, u) for t in th] for u in Z], 'x'); nappe([[((.074+.032*max(0, -u)/.13+.004*math.sin(t*9))*math.cos(t)*(max(0, 1-(max(0, u-.02)/.060)**2))**.5, (.080+.02*max(0, -u)/.13)*math.sin(t)*(max(0, 1-(max(0, u-.02)/.060)**2))**.5-.012, u) for t in th] for u in Z], 'x'); boule(0, .022, .010, .066, 'x', (1.04, .98, 1.14), 16, 12); lisr([(0, .02, -.02), (0, .02, -.13)], [.066, .085], 'x', 14); [lisr([(s*.05, -.02, .04), (s*.066, -.03, -.03), (s*.085, -.035, -.12)], [.010, .013, .013], 'x', 6) for s in (-1, 1)]
        if couronne:
            lathe(0, .004, .040, [(.060, 0), (.066, .004), (.066, .022), (.061, .024), (.058, .008)], 'x', 24)
            for k in range(8): a = k*pi/4+pi/8; X, Y_ = .063*math.cos(a), .004+.063*math.sin(a); boule(X, Y_, .070, .011, 'x', (1, 1, 1.3), 7, 5); boule(X, Y_, .087, .0075, 'x', (1, 1, 1.5), 6, 4)
        if aur: lathe_ = [(.135*math.cos(t), .062, .135*math.sin(t)) for t in np.linspace(0, 2*pi, 40)]; tube(lathe_, .010, 'x', 6); G.add([(.13*math.cos(t), y_, .13*math.sin(t)) for y_ in (.055, .070) for t in np.linspace(0, 2*pi, 30, endpoint=False)], [np.arange(30)[None], np.arange(30, 60)[::-1][None], np.array([[i, 30+i, 30+(i+1) % 30, (i+1) % 30] for i in range(30)])], 'x', L=9)
def bras(s, coude, main, r=.034, manche=1):
    lisr([(s*.112, 0, .775), (s*coude[0], coude[1], coude[2]), (s*main[0], main[1], main[2])], [r*1.12, r*1.05, r*.72], 'x', 10, 7); boule(s*main[0], main[1], main[2], .022, 'x', (1, .9, 1.25), 9, 7)
    if manche:
        for k in range(3): lisr([(s*(coude[0]*.96), coude[1]-.008*k, coude[2]-.01), (s*((coude[0]+main[0])/2), (coude[1]+main[1])/2, (coude[2]+main[2])/2-.06-.035*k), (s*main[0], main[1]+.012, main[2]-.035-.02*k)], [.014, .016, .008], 'x', 6, 5)
def livre(x, y, z, a=0): 
    with G.at(x, y, z, ry=a): bx(-.035, .035, -.014, .014, -.048, .048, 'x', .004); bx(-.038, .038, -.017, -.012, -.05, .05, 'x', .002)
def sceptre(x, y, z0, z1): tube([(x, y, z0), (x, y, z1)], .0095, 'x', 7); [boule(x+dx, y, z1+dz, r, 'x', (1, 1, 1.5), 8, 6) for dx, dz, r in ((0, .022, .016), (-.017, .008, .010), (.017, .008, .010))]
# ------------------------------------------------------------------ les personnages
def rois(k):
    def f():
        corps(ph=k*1.7, plis=(11, 13, 10, 12)[k % 4], manteau=(1, -1, 1, -1, 1, 1, -1)[k]); tete(barbe=k not in (2, 5), couronne=1); s = -1 if k % 2 else 1
        if k % 3 == 0: bras(s, (.158, -.015, .60), (.105, -.105, .615)); sceptre(s*.108, -.118, .30, .86); bras(-s, (.155, 0, .59), (.045, -.112, .56))
        elif k % 3 == 1: bras(s, (.160, -.01, .60), (.080, -.118, .665)); boule(s*.080, -.135, .70, .024, 'x'); bras(-s, (.155, 0, .585), (.085, -.092, .50)); sceptre(-s*.088, -.108, .34, .74)
        else: bras(s, (.158, 0, .59), (.050, -.115, .63)); lisr([(s*.05, -.10, .64), (0, -.10, .72), (-s*.05, -.085, .775)], .008, 'x', 6); bras(-s, (.165, .0, .60), (.150, -.05, .455)); tube([(-s*.150, -.06, .47), (-s*.13, -.085, .06)], .011, 'x', 6); tube([(-s*.185, -.052, .455), (-s*.115, -.068, .465)], .009, 'x', 6)
        lisr([(-.108, -.03, .625), (0, -.088, .60), (.108, -.03, .625)], .011, 'x', 6)
    return f
def apotre(k):
    def f():
        corps(ph=k*2.3, plis=(12, 10, 13)[k % 3], manteau=1 if k % 2 else -1); tete(barbe=k != 3, aur=0); s = 1 if k % 2 else -1
        bras(s, (.152, 0, .60), (.055, -.112, .62)); livre(s*.048, -.128, .645, s*.18)
        if k == 0: bras(-s, (.158, -.02, .60), (.10, -.105, .66)); tube([(-s*.10, -.12, .60), (-s*.10, -.12, .80)], .010, 'x', 6); lathe(-s*.10, -.12, .795, [(.0, 0), (.026, .01), (.026, .03), (0, .04)], 'x', 8); bx(-s*.10-.002, -s*.10+.030, -.126, -.114, .61, .65, 'x', .003)   # Pierre, sa clé
        elif k == 1: bras(-s, (.160, -.01, .60), (.11, -.10, .58)); tube([(-s*.11, -.112, .58), (-s*.115, -.10, .03)], .014, 'x', 6); tube([(-s*.155, -.108, .60), (-s*.065, -.112, .60)], .010, 'x', 6)   # Paul, l'épée
        elif k == 2: bras(-s, (.162, 0, .61), (.13, -.09, .62)); tube([(-s*.13, -.10, .06), (-s*.13, -.10, .92)], .010, 'x', 6)   # le bâton du pèlerin
        else: bras(-s, (.150, -.02, .59), (.075, -.115, .70))
    return f
def christ(): corps(ph=.4, plis=12, manteau=1); tete(barbe=1, aur=1); bras(1, (.150, 0, .60), (.055, -.112, .60)); livre(.052, -.128, .625, .15); bras(-1, (.158, -.03, .62), (.105, -.125, .745)); [tube([(-.105+d, -.128, .755), (-.105+d*1.2, -.130, .795)], .006, 'x', 5) for d in (-.007, .007)]
def vierge():
    corps(ph=1.1, plis=13, manteau=-1); tete(barbe=0, cheveux=0, voile=1, couronne=1); bras(1, (.158, -.01, .61), (.075, -.115, .60)); bras(-1, (.150, 0, .60), (.085, -.10, .56)); sceptre(-.088, -.115, .46, .72)
    with G.at(.085, -.105, .60, sc=.46): corps(ph=.3, plis=9, bas=.12, manteau=0); tete(barbe=0, e=1.25); bras(-1, (.15, -.04, .62), (.09, -.14, .72)); bras(1, (.15, 0, .60), (.06, -.12, .58)); boule(.06, -.14, .60, .035, 'x')
def aile(s, ouv=1.):
    for i in range(9): t = i/8; lisr([(s*.05, .055, .74-.02*i), (s*(.12+.05*ouv), .085, .86-.055*i), (s*(.16+.09*ouv-.05*t), .075, .70-.075*i), (s*(.15+.06*ouv-.06*t), .055, .52-.055*i)], [.016, .020, .017, .006], 'x', 6, 5)
def ange(chand=1):
    def f():
        corps(ph=.9, plis=12, manteau=0); tete(barbe=0); [aile(s) for s in (-1, 1)]
        if chand: bras(1, (.15, -.03, .61), (.03, -.125, .66)); bras(-1, (.15, -.03, .60), (.03, -.125, .53)); tube([(0, -.14, .34), (0, -.14, .84)], .012, 'x', 8); lathe(0, -.14, .84, [(.012, 0), (.034, .012), (.034, .02), (.012, .024), (.012, .075), (0, .10)], 'x', 10); boule(0, -.14, .58, .021, 'x'); lathe(0, -.14, .30, [(.045, 0), (.03, .02), (.012, .05)], 'x', 10)
        else: bras(1, (.15, -.03, .60), (.02, -.12, .66), manche=1); bras(-1, (.15, -.03, .60), (.02, -.12, .66))
    return f
def denis():   # saint Denis, qui porte sa tête
    corps(ph=.2, plis=11, manteau=0); tube([(0, .0, .80), (0, 0, .865)], .034, 'x', 10); bras(1, (.158, -.03, .59), (.045, -.13, .585)); bras(-1, (.158, -.03, .59), (.045, -.13, .585))
    with G.at(0, -.130, .655): tete(barbe=1, z=0, y=0, e=.92); lathe(0, .004, .045, [(.052, 0), (.055, .02), (.04, .06), (0, .10)], 'x', 10)
    nappe([[(x, -.10-.02*math.cos(x*20)-.004, z) for x in np.linspace(-.07, .07, 9)] for z in (.50, .22)], 'x'); lisr([(-.07, -.095, .48), (0, -.12, .16), (.07, -.095, .48)], .012, 'x', 6)
def nu(femme):
    def f():
        for s in (-1, 1): lisr([(s*.052, .005, .47), (s*.058, -.014, .30), (s*.052, .0, .24), (s*.052, .012, .13), (s*.050, .004, .02)], [.062, .050, .037, .038, .022], 'x', 12, 6); boule(s*.052, -.030, .016, .028, 'x', (.9, 1.7, .6), 10, 6)
        lisr([(0, .004, .47), (0, -.002, .58), (0, -.004, .70), (0, .002, .785)], [.092, .072 if femme else .082, .092 if femme else .102, .075], 'x', 18, 6); boule(0, 0, .775, .06, 'x', (1.9, 1, .55), 14, 8); tube([(0, .004, .76), (0, .002, .88)], .034, 'x', 12); tete(barbe=0 if femme else 1); bras(1, (.150, -.01, .60), (.03, -.10, .50), r=.028, manche=0); bras(-1, (.150, -.02, .60), (.06, -.10, .68), r=.028, manche=0); boule(-.06, -.12, .70, .026, 'x')
        if femme: [boule(s*.040, -.082, .70, .032, 'x') for s in (-1, 1)]; [lisr([(s*.05, .02, .93), (s*.075, .035, .80), (s*.06, .055, .62)], [.018, .024, .012], 'x', 7) for s in (-1, 1)]
        [boule(.03+.02*math.cos(a)*q, -.105, .475+.035*math.sin(a)*q, .022, 'x', (1, .5, 1.3), 7, 5) for q in (.4, 1) for a in np.arange(0, 6.2, 1.25)]; lisr([(.12, .06, .0), (.10, .07, .25), (.13, .06, .5)], [.035, .022, .014], 'x', 8)
    return f
def assis(kind=0):   # assis, de face : le Christ juge, un roi, la Vierge
    def f():
        bx(-.20, .20, -.05, .16, 0, .30, 'x', .01)
        th = np.linspace(0, 2*pi, 56, endpoint=False); O = [np.stack([(a*(1+.10*np.sin(th*11+z*8)))*np.cos(th), y+b*(1+.10*np.sin(th*11+z*8))*np.sin(th), np.full(56, z)], 1) for z, a, b, y in ((0, .17, .10, -.12), (.15, .155, .09, -.12), (.33, .165, .10, -.10), (.38, .16, .13, -.05), (.42, .13, .10, .02), (.56, .115, .085, .04), (.70, .135, .075, .04), (.75, .09, .055, .04), (.77, .04, .04, .04))]; nappe(np.array(O), 'x', ferme=True); G.add(O[0], [np.arange(56)[::-1][None]], 'x', L=9); G.add(O[-1], [np.arange(56)[None]], 'x', L=9)
        for s in (-1, 1): lisr([(s*.08, .02, .38), (s*.09, -.14, .37), (s*.085, -.17, .20), (s*.075, -.17, .02)], [.055, .058, .042, .03], 'x', 10); boule(s*.07, -.21, .015, .03, 'x', (.9, 1.6, .6), 8, 5)
        for i in range(5): lisr([(-.09, -.15, .34-.045*i), (0, -.165, .26-.05*i), (.09, -.15, .34-.045*i)], .012, 'x', 6, 4)
        with G.at(0, .045, -.075): tete(barbe=kind < 2, voile=kind == 2, cheveux=kind != 2, couronne=kind in (1, 2), aur=kind == 0)
        with G.at(0, .04, -.075):
            if kind == 0: [bras(s, (.19, -.03, .62), (.20, -.10, .80)) for s in (-1, 1)]
            elif kind == 1: bras(1, (.16, -.04, .60), (.08, -.17, .54)); bras(-1, (.16, -.04, .60), (.10, -.16, .62)); sceptre(-.10, -.18, .45, .86)
            else: bras(1, (.16, -.05, .58), (.07, -.17, .56)); bras(-1, (.16, -.05, .58), (.07, -.17, .50))
        if kind == 2:
            with G.at(0, -.13, .30, sc=.40): corps(ph=.3, plis=9, bas=.2, manteau=0); tete(barbe=0, e=1.25); bras(-1, (.15, -.04, .62), (.09, -.14, .74)); bras(1, (.15, 0, .60), (.06, -.12, .58))
    return f
def genoux():
    th = np.linspace(0, 2*pi, 48, endpoint=False); O = [np.stack([a*(1+.09*np.sin(th*9+z*9))*np.cos(th), y+b*(1+.09*np.sin(th*9+z*9))*np.sin(th), np.full(48, z)], 1) for z, a, b, y in ((0, .15, .24, .05), (.12, .13, .20, .04), (.25, .11, .12, 0), (.45, .11, .085, 0), (.62, .125, .075, 0), (.68, .08, .05, 0), (.70, .04, .04, 0))]; nappe(np.array(O), 'x', ferme=True); G.add(O[0], [np.arange(48)[::-1][None]], 'x', L=9); G.add(O[-1], [np.arange(48)[None]], 'x', L=9)
    with G.at(0, 0, -.15): tete(barbe=0); [bras(s, (.145, -.05, .60), (.02, -.15, .68)) for s in (-1, 1)]
def ressuscite():   # sorti du tombeau, les bras levés
    bx(-.24, .24, -.10, .12, 0, .26, 'x', .01); bx(-.27, .27, -.13, .15, .24, .29, 'x', .008); lisr([(0, .0, .25), (0, 0, .50), (0, 0, .70)], [.085, .075, .075], 'x', 12)
    with G.at(0, 0, -.12): tete(barbe=0); [bras(s, (.18, -.05, .72), (.13, -.11, .90), manche=0) for s in (-1, 1)]
def diable():
    lisr([(0, .02, .30), (0, .0, .48), (0, -.02, .66), (0, -.02, .76)], [.075, .085, .095, .06], 'x', 12); [lisr([(s*.05, .02, .34), (s*.10, -.06, .24), (s*.07, .02, .12), (s*.08, -.05, .0)], [.055, .045, .03, .028], 'x', 9) for s in (-1, 1)]; tete(barbe=1, z=.84); [lisr([(s*.03, 0, .89), (s*.075, .01, .96), (s*.06, -.02, 1.02)], [.016, .012, .004], 'x', 7) for s in (-1, 1)]; [bras(s, (.17, -.05, .60), (.11, -.14, .60), manche=0) for s in (-1, 1)]; [aile(s, .4) for s in (-1, 1)]; lisr([(0, .07, .32), (.10, .12, .20), (.18, .08, .28)], [.02, .014, .006], 'x', 7)
# ------------------------------------------------------------------ les bêtes de pierre
def plumes(s, x0, y0, z0, lg, n=8, rg=3):
    for r in range(rg):
        for i in range(n): t = i/(n-1); lisr([(s*(x0+.03*r), y0+.10*t, z0-.10*t-.05*r), (s*(x0+.07+.02*r), y0+.12+.20*t, z0-.13-.16*t-.16*r), (s*(x0+.03+.02*r), y0+.17+.26*t, z0-.30-.20*t-.16*r)], [.030, .036, .010], 'x', 6, 4)
def stryge():   # la stryge : accoudée, le menton dans les mains, la langue tirée, les cornes, les ailes
    lisr([(0, .16, .12), (0, .18, .34), (0, .08, .56), (0, -.03, .66)], [.20, .21, .185, .12], 'x', 18, 7)
    for s in (-1, 1):
        lisr([(s*.13, .10, .16), (s*.20, -.14, .26), (s*.17, -.12, .08), (s*.17, -.20, .02)], [.105, .085, .055, .045], 'x', 10); [lisr([(s*.17+d, -.20, .03), (s*.17+d*1.4, -.29, .035), (s*.17+d*1.5, -.32, .0)], [.022, .018, .006], 'x', 6, 3) for d in (-.035, 0, .035)]
        lisr([(s*.17, .02, .60), (s*.21, -.17, .44), (s*.17, -.22, .36), (s*.11, -.215, .60)], [.075, .062, .055, .042], 'x', 10); lisr([(s*.11, -.215, .60), (s*.085, -.20, .70)], [.045, .032], 'x', 8); [lisr([(s*(.075+.022*j), -.235, .64), (s*(.08+.024*j), -.215, .73)], [.013, .009], 'x', 5, 3) for j in range(4)]
        lisr([(s*.05, -.10, .90), (s*.095, -.075, .99), (s*.075, -.10, 1.07)], [.030, .022, .006], 'x', 8); lisr([(s*.10, -.06, .83), (s*.17, -.03, .87), (s*.20, -.01, .92)], [.030, .024, .005], 'x', 7); lisr([(s*.012, -.235, .855), (s*.05, -.225, .875), (s*.09, -.17, .855)], [.018, .022, .012], 'x', 7); boule(s*.048, -.215, .835, .018, 'x'); lisr([(s*.03, -.24, .77), (s*.08, -.19, .78), (s*.10, -.13, .80)], [.02, .022, .012], 'x', 7)
        plumes(s, .15, .10, .66, 1)
    boule(0, -.09, .82, .115, 'x', (.95, 1.05, 1.0), 20, 14); lisr([(0, -.20, .86), (0, -.265, .82), (0, -.245, .795)], [.018, .028, .018], 'x', 8); boule(0, -.20, .755, .055, 'x', (1.2, .9, .6), 12, 8); lisr([(0, -.23, .765), (0, -.275, .75), (0, -.28, .715)], [.020, .018, .010], 'x', 7); bx(-.30, .30, -.30, .36, -.06, .02, 'x', .012)
def oiseau():   # le grand oiseau au bec crochu
    lisr([(0, .16, .16), (0, .12, .40), (0, .02, .62), (0, -.05, .80)], [.15, .19, .14, .085], 'x', 18, 7); boule(0, -.09, .88, .095, 'x', (.9, 1.15, .95), 18, 12); lisr([(0, -.15, .90), (0, -.28, .87), (0, -.36, .78), (0, -.35, .72)], [.055, .045, .026, .006], 'x', 9)
    for s in (-1, 1): boule(s*.065, -.145, .91, .020, 'x'); lisr([(s*.02, -.17, .945), (s*.075, -.12, .95), (s*.10, -.03, .92)], [.014, .020, .008], 'x', 6); lisr([(s*.09, .05, .20), (s*.11, -.08, .14), (s*.11, -.12, .02)], [.07, .05, .032], 'x', 9); [lisr([(s*.11+d, -.12, .03), (s*.11+d*1.7, -.22, .035), (s*.11+d*1.8, -.26, 0)], [.02, .017, .005], 'x', 6, 3) for d in (-.035, 0, .035)]; plumes(s, .12, .04, .68, 1, 9, 4)
    [lisr([(x, -.02-.10*(1-z)*.6, z), (x, -.10-.05*math.sin(z*5), z-.05)], [.028, .010], 'x', 6, 3) for z in np.arange(.36, .74, .07) for x in np.arange(-.10, .11, .05)]; bx(-.27, .27, -.28, .38, -.06, .02, 'x', .012)
def lion():   # le fauve accroupi, la gueule ouverte
    lisr([(0, .26, .20), (0, .12, .30), (0, -.06, .46), (0, -.12, .62)], [.18, .175, .165, .12], 'x', 18, 7); boule(0, -.18, .74, .115, 'x', (.95, 1.05, 1), 18, 12); lisr([(0, -.24, .77), (0, -.37, .745)], [.075, .045], 'x', 10); lisr([(0, -.20, .66), (0, -.33, .625)], [.055, .034], 'x', 9); boule(0, -.40, .765, .024, 'x')
    for s in (-1, 1):
        lisr([(s*.12, -.06, .46), (s*.13, -.14, .22), (s*.13, -.20, .03)], [.075, .05, .042], 'x', 9); lisr([(s*.14, .24, .20), (s*.19, .06, .22), (s*.17, .10, .04), (s*.17, .0, .02)], [.11, .08, .045, .04], 'x', 9); [lisr([(s*.13+d, -.21, .03), (s*.13+d*1.4, -.29, .0)], [.022, .007], 'x', 6, 3) for d in (-.03, 0, .03)]; lisr([(s*.07, -.14, .83), (s*.11, -.11, .91)], [.035, .008], 'x', 7); boule(s*.05, -.275, .80, .018, 'x'); [lisr([(s*.022*j, -.375+.02*j, .725), (s*.022*j, -.385+.02*j, .685)], [.010, .002], 'x', 5, 2) for j in (0, 1, 2)]
    [lisr([(.11*math.cos(a), -.12, .72+.13*math.sin(a)), (.17*math.cos(a+.2), -.05, .70+.19*math.sin(a+.2)), (.19*math.cos(a+.5), .02, .62+.17*math.sin(a+.5))], [.034, .032, .008], 'x', 6, 4) for a in np.arange(-1.2, 4.4, .38)]; lisr([(0, .40, .10), (.16, .42, .05), (.26, .28, .06), (.24, .12, .10)], [.035, .028, .024, .034], 'x', 8); bx(-.28, .28, -.32, .44, -.06, .02, 'x', .012)
def cornu():   # le démon à barbiche, ailes de chauve-souris
    lisr([(0, .16, .14), (0, .15, .36), (0, .05, .58), (0, -.02, .72)], [.17, .18, .165, .09], 'x', 18, 7); boule(0, -.07, .84, .10, 'x', (.9, 1.1, 1.15), 18, 12); lisr([(0, -.15, .85), (0, -.23, .80), (0, -.20, .77)], [.02, .03, .018], 'x', 8); lisr([(0, -.15, .74), (0, -.20, .67), (0, -.19, .60)], [.045, .032, .008], 'x', 8)
    for s in (-1, 1):
        lisr([(s*.05, -.06, .93), (s*.12, .02, 1.02), (s*.17, .02, .95), (s*.15, -.04, .89)], [.035, .030, .020, .006], 'x', 8); boule(s*.04, -.155, .87, .017, 'x'); lisr([(s*.12, .08, .16), (s*.18, -.14, .28), (s*.15, -.10, .08), (s*.15, -.20, .02)], [.10, .08, .05, .042], 'x', 9); lisr([(s*.15, .02, .62), (s*.22, -.10, .46), (s*.13, -.24, .32)], [.07, .055, .038], 'x', 9)
        for i in range(5): lisr([(s*.13, .10, .66), (s*(.27+.02*i), .16+.06*i, .74-.06*i), (s*(.22+.01*i), .24+.05*i, .34-.05*i)], [.03, .02, .008], 'x', 6)
        nappe([[(s*(.13+.13*u), .11+.14*u+.05*v*u, .64-.36*v+.10*u*(1-v)) for u in np.linspace(0, 1, 6)] for v in np.linspace(0, 1, 6)], 'x'); nappe([[(s*(.13+.13*u), .135+.14*u+.05*v*u, .64-.36*v+.10*u*(1-v)) for u in np.linspace(0, 1, 6)] for v in np.linspace(0, 1, 6)][::-1], 'x')
    bx(-.27, .27, -.28, .36, -.06, .02, 'x', .012)
def gargouille():   # longue de 1, elle jaillit du mur (vers -Y) et crache l'eau
    lisr([(0, .12, 0), (0, -.15, .01), (0, -.42, .0), (0, -.66, .035)], [.095, .092, .078, .06], 'x', 14, 8); boule(0, -.76, .055, .075, 'x', (.9, 1.25, .95), 16, 11); lisr([(0, -.80, .075), (0, -.96, .06)], [.050, .026], 'x', 9); lisr([(0, -.78, .01), (0, -.92, -.035)], [.040, .022], 'x', 8)
    for s in (-1, 1): lisr([(s*.06, -.22, -.02), (s*.12, -.36, -.07), (s*.09, -.50, -.055), (s*.08, -.56, -.09)], [.05, .036, .026, .02], 'x', 8); lisr([(s*.07, .02, 0), (s*.13, -.08, -.07), (s*.09, -.02, -.12)], [.055, .04, .022], 'x', 8); lisr([(s*.04, -.72, .11), (s*.085, -.63, .15), (s*.07, -.55, .14)], [.022, .016, .004], 'x', 6); boule(s*.045, -.83, .10, .014, 'x'); [lisr([(s*.05, -.20-.04*i, .06), (s*.15, -.12-.02*i, .13-.03*i), (s*.13, .04+.0*i, .06-.045*i)], [.022, .018, .006], 'x', 6) for i in range(5)]
    [boule(0, y, .095-.02*abs(y+.3), .026, 'x', (.6, 1, 1.3), 6, 5) for y in np.arange(-.62, .05, .085)]
def atelier():
    for k in range(7): modele(f'roi{k}', rois(k), .0085, 1250, 220)
    for k in range(5): modele(f'apotre{k}', apotre(k), .0085, 1700, 300)
    modele('christ', christ, .0085, 2600, 420); modele('vierge', vierge, .0075, 3000, 450); modele('ange', ange(1), .0085, 1700, 320); modele('ange2', ange(0), .009, 900, 150); modele('denis', denis, .008, 2200, 380); modele('adam', nu(0), .0085, 1700, 320); modele('eve', nu(1), .0085, 1700, 320)
    modele('juge', assis(0), .010, 1700, 260); modele('roi_assis', assis(1), .010, 900, 200); modele('mere', assis(2), .009, 1900, 300); modele('priant', genoux, .010, 700, 160); modele('ressus', ressuscite, .012, 420, 110); modele('diable', diable, .010, 1000, 240)
    for k, (n, f) in enumerate((('stryge', stryge), ('oiseau', oiseau), ('lion', lion), ('cornu', cornu))): modele(n, f, .010, 2800, 420, 1)
    modele('gargouille', gargouille, .009, 1500, 260, 1)
if __name__ == '__main__':   # planche d'essai
    import sys; mat('x', '#d9cfba'); atelier(); G.objs = {}; G.objet('p'); mat('p', '#d9cfba'); N = ['roi0', 'roi1', 'roi2', 'roi3', 'apotre0', 'apotre1', 'christ', 'vierge', 'ange', 'denis', 'adam', 'eve', 'juge', 'roi_assis', 'mere', 'priant', 'ressus', 'diable', 'stryge', 'oiseau', 'lion', 'cornu', 'gargouille', 'ange2']
    for i, n in enumerate(N): pose(n, (i % 8)*.62, 0, -(i//8)*1.25, 1, 'p', rz=.35 if i > 17 else .12)
    A = {n: _m for n, _m in MOD.items()}; print({n: len(a[1]) for n, a in A.items()}); V, T, m, U, a = [], [], 0, 0, 0; o = 0
    for v, t, *_ in G.objs['p']: V.append(v); T.append(t+o); o += len(v)
    V, T = np.concatenate(V), np.concatenate(T); scene(); fond((.75, .82, .95), .45); me = bpy.data.meshes.new('p'); me.from_pydata(V.tolist(), [], T.tolist()); me.set_sharp_from_angle(angle=math.radians(62)); me.polygons.foreach_set('use_smooth', np.ones(len(T), bool)); mm = bpy.data.materials.new('m'); mm.use_nodes = True; mm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.62, .55, .44, 1); me.materials.append(mm); ob = bpy.data.objects.new('p', me); sc = bpy.context.scene; sc.collection.objects.link(ob)
    s = bpy.data.lights.new('s', 'SUN'); s.energy = 3.2; s.angle = .03; so = bpy.data.objects.new('s', s); so.rotation_euler = (.8, .25, -.7); sc.collection.objects.link(so); c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = 5.1; co = bpy.data.objects.new('c', c); co.location = (2.17, -8, -.75); co.rotation_euler = (pi/2, 0, 0); sc.collection.objects.link(co); sc.camera = co; sc.render.resolution_x = 1600; sc.render.resolution_y = 1200; sc.cycles.samples = 14; sc.cycles.use_denoising = False; sc.render.image_settings.file_format = 'JPEG'; sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True)

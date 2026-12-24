# La lumière de l'intérieur de Notre-Dame, calculée d'avance dans la cathédrale entière : le jour par les vitraux (J), le soir par les couronnes de lumière et les cierges (L)
import os, sys, pickle, time; from gothique import *; from gothique import _maillage; import sculpt
T = 6.2; NEF = [(12.6, 48., 6), (63.6, 118., 9)]; TR0, LT, YA = 48., 15.6, 118.
def places():
    """[(morceau, x, y, retourné, étirement)] : la cathédrale entière"""
    P = [('revers', 0, 0, 1, 1), ('verre_o', 0, 0, 1, 1), ('sol_o', 0, 0, 1, 1), ('croisee', 0, TR0, 1, 1), ('abside', 0, YA, 1, 1), ('verre_h', 0, YA, 1, 1), ('sol_a', 0, YA, 1, 1)]
    for a, b, n in NEF:
        l = (b-a)/n; e = l/T
        for s in (1, -1): P += [(m, 0, a+i*l, s, e) for i in range(n) for m in ('baie', 'verre_b', 'sol_b')]
        P += [('voute', 0, a+2*i*l, 1, e) for i in range(n//2)]+([('voute1', 0, b-l, 1, e)] if n % 2 else [])
    for s in (1, -1): P += [(m, 0, TR0, s, 1) for m in ('bras', 'verre_r', 'sol_c')]
    return P
def lampes():
    L = [(s*7., y, 5.6, 260, .35) for a, b, n in NEF for i in range(n) for s in (1, -1) for y in (a+(i+.5)*(b-a)/n,)]   # les couronnes de lumière sous les arcades
    L += [(s*5.9, y, 18.9, 520, .5) for a, b, n in NEF for i in range(0, n, 1) for s in (1, -1) for y in (a+(i+.5)*(b-a)/n,)]   # les projecteurs cachés sur le cordon, tournés vers la voûte
    L += [(x, y, 6., 420, .4) for x in (-11, 11) for y in (52, 60)]+[(x, 55.8, 19., 900, .6) for x in (-9, 9)]+[(0, 7, 6, 300, .4), (-4, 11, 14.2, 260, .4), (4, 11, 14.2, 260, .4), (0, 116, 5, 420, .4)]+[(11*math.cos(a), YA+11*math.sin(a), 6, 220, .4) for a in np.arange(.3, pi, .5)]
    return L
def finir(NOMS, OUT, nom, SPP, t0, meubles=None):
    """meubles : {morceau: (x, y, z, rz)} posés dans l'édifice déjà calculé (intérieur chargé depuis le cache)"""
    TMP = os.environ.get('TMPDIR', '/tmp')+f'/nd_{nom}.pkl'
    D0 = {n: dict(zip('VNUMT', _maillage(n))) for n in NOMS}; R = {}
    for m, *_ in places(): R[m] = R.get(m, 0)+1
    print({n: (len(d['V']), len(d['T'])) for n, d in D0.items()}, 'avec les reprises', sum(len(d['T'])*R.get(n, 1) for n, d in D0.items()), round(time.time()-t0), 's', flush=True)
    if 'compte' in sys.argv:
        import gothique
        for k, v in sorted(gothique.QUI.items(), key=lambda q: -q[1])[:26]: print(k, v)
        sys.exit()
    if LEGER:
        A = pickle.load(open(TMP, 'rb')); nom += '-l'
        for n in NOMS:
            if n.startswith('verre'): D0[n].update(J=np.full((len(D0[n]['V']), 3), .6), L=np.zeros((len(D0[n]['V']), 3)))
            else: copier(D0[n], A[n])
    else:
        scene(); fond((.75, .85, 1.), .03); bpy.context.scene.cycles.max_bounces = 5; col = bpy.context.scene.collection; ME = {}
        em = bpy.data.materials.new('verre'); em.use_nodes = True; N, K = em.node_tree.nodes, em.node_tree.links; at = N.new('ShaderNodeAttribute'); at.attribute_name = 'teinte'; mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = .62; K.new(at.outputs['Color'], mx.inputs[6]); mx.inputs[7].default_value = (.92, .90, .86, 1); E = N.new('ShaderNodeEmission'); K.new(mx.outputs[2], E.inputs[0]); K.new(E.outputs[0], N['Material Output'].inputs[0])
        arch = list(NOMS) if meubles is None else [n for n in ('baie', 'voute', 'voute1', 'croisee', 'bras', 'abside', 'revers', 'sol_b', 'sol_c', 'sol_a', 'sol_o', 'verre_b', 'verre_r', 'verre_h', 'verre_o')]
        if meubles is not None:   # l'édifice déjà cuit, simplifié en un maillage gris
            A = pickle.load(open(os.environ.get('TMPDIR', '/tmp')+'/nd_interieur.pkl', 'rb')); cs = {}
            for n in arch: d = A[n]; me = bpy.data.meshes.new(n); me.from_pydata(d['V'].tolist(), [], d['T'].tolist()); a = me.color_attributes.new('teinte', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[d['C']*.9, np.ones(len(d['V']))].astype('f4').ravel()); me.materials.append(sculpt._mateb()); ME[n] = me
        for n in NOMS:
            o, D = poser(n); ME[n] = o.data; D0[n] = D; bpy.data.objects.remove(o)
        for n, me in ME.items():
            if n.startswith('verre'): me.materials.clear(); me.materials.append(em)
        ref = {}
        for m, x, y, s, e in places():
            if m not in ME: continue
            o = bpy.data.objects.new(m, ME[m]); o.location = (x, y, 0); o.scale = (s, e, 1); col.objects.link(o); ref.setdefault(m, []).append(o)
        for m, (x, y, z, rz) in (meubles or {}).items(): o = bpy.data.objects.new(m, ME[m]); o.location = (x, y, z); o.rotation_euler = (0, 0, rz); col.objects.link(o); ref[m] = [o]
        P = [lampe((x, y, z), E_, (1., .74, .46), r) for x, y, z, E_, r in lampes()]; CLE = {'baie': 3, 'sol_b': 3, 'voute': 1}; SEUL = [q for q in os.environ.get('SEUL', '').split(',') if q]; VIEUX = pickle.load(open(TMP, 'rb')) if SEUL else {}   # SEUL=baie,bras : ne refait que ces morceaux
        for phase, cle in ((0, 'J'), (1, 'L')):
            E.inputs[1].default_value = 0 if phase else 7.; fond((.75, .85, 1.) if not phase else (1., .7, .45), .03 if not phase else .008)
            for q in P: q.hide_render = not phase
            for n in NOMS:
                D = D0[n]
                if SEUL and n not in SEUL: D[cle] = VIEUX[n][cle]; continue
                if n.startswith('verre'): D[cle] = np.full((len(D['V']), 3), .6); continue
                o = ref[n][min(CLE.get(n, 0), len(ref[n])-1)]; c = cuire(o, SPP); c = remplir(D, c); D[cle] = lisse(D, c, r=.35 if meubles is None else .06); print(n, cle, np.percentile(D[cle].mean(1), [2, 25, 50, 75, 98]).round(3), round(time.time()-t0), 's', flush=True)
        cs = np.array([m['c'] for m in MAT.values()])
        for n in NOMS: D0[n]['C'] = cs[D0[n]['M']]
        pickle.dump(D0, open(TMP, 'wb'))
    os.makedirs(OUT, exist_ok=True); ecrire(f'{OUT}/{nom}.bin', D0, dict(dedans=1)); print(nom, os.path.getsize(f'{OUT}/{nom}.bin')//1024, 'Ko', round(time.time()-t0), 's')

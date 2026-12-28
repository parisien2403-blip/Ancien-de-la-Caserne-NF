# La Dame aux coquelicots, dans l'appartement hanté (escalier C) : une adulte inventée pour le jeu, maigre, trempée, la chemise de nuit de coton qui colle, les longs cheveux roux noircis par l'eau en travers du visage. Lu par gens.py
#   La forme vient de dame.npz, fabriqué par dame/ (corps, parts, robe, cheveux, assemble) : l'anatomie libre de droits (CC0) de MakeHuman, déformée ; un vrai calcul de tissu pour la chemise ; des mèches qui coulent sur la peau
#   Les pores, les veines, l'eau, les yeux, les fils des cheveux et la trame du tissu sont dessinés au pixel par la matière (public/hante.js, « peauDame »)
def hantee():
    import json
    for n in ('cou', 'main0', 'main1', 'doigts0', 'doigts1', 'pouce0', 'pouce1', 'pied0', 'pied1', 'phal0', 'phal1'): OS.append(n); IO[n] = len(OS)-1
    B = np.load(os.path.join(ICI, 'dame.npz')); I = json.loads(str(B['os'])); assert I['OS'] == OS; L = {k: tuple(v) for k, v in I['os'].items()}; l_ = '_l' if LEG else ''
    _mats9('#c9c6ba', '#c9c6ba', '#7b8f9f', peau=('#cdc4b4', .34, 0, 0, 1), blanc=('#c9b48c', .06, 0, 0, 5), dent=('#8a7a52', .18, 0, 0, 0), bouche=('#3a0c0e', .16, 0, 0, 0), cheveu=('#33120b', .26, 0, 0, 2), cheveu2=('#1c0a07', .34, 0, 0, 2), sourcil=('#1a0d09', .4, 0, 0, 0))
    gs = lambda p, c, r: np.exp(-(((p-A_(c))/A_(r))**2).sum(1))[:, None]
    def teint(p):   # le teint : l'orbite brûlée de violet, les joues creuses, les lèvres noires et bleues, les doigts et les pieds sombres
        T = np.ones((len(p), 3)); ex, ey, ez = L['oeil1']
        for q in S2:
            T *= 1-.86*gs(p, (q*ex, -.135, ez-.002), (.0215, .030, .0165))*A_([.62, .90, .74]); T *= 1-.42*gs(p, (q*(ex-.002), -.13, ez-.021), (.019, .03, .009))*A_([.50, .95, .60]); T *= 1-.55*gs(p, (q*(ex-.012), -.135, ez-.003), (.007, .03, .007))*A_([.3, 1, .9])
            T *= 1-.50*gs(p, (q*.050, -.095, 1.592), (.020, .035, .024))*A_([.8, 1, .85]); T *= 1-.35*gs(p, (q*.062, -.075, 1.69), (.022, .04, .025))*A_([.8, 1, .8]); T *= 1-.75*gs(p, (q*.0085, -.150, 1.6035), (.0050, .015, .0035)); T *= 1-.40*gs(p, (q*.075, -.03, 1.64), (.012, .03, .03))*A_([.4, 1, .8])
        T *= 1-.62*gs(p, (0, -.150, 1.580), (.026, .022, .0085))*A_([.55, .95, .70]); T *= 1-.80*gs(p, (0, -.145, 1.580), (.027, .030, .0016)); T *= 1-.25*gs(p, (0, -.160, 1.612), (.012, .014, .012))*A_([.2, 1, .8])
        T *= 1-.45*sm((1.56-p[:, 2])/.05)[:, None]*sm((p[:, 2]-1.40)/.04)[:, None]*A_([.5, .75, .6])*.6
        m = np.abs(p[:, 0]) > .125; k = m*sm((.835-p[:, 2])/.12); T *= 1-.72*k[:, None]*A_([.75, .95, .82]); T *= 1-.35*(m*sm((.90-p[:, 2])/.08))[:, None]*A_([.4, .8, .6]); T *= 1-.70*(~m*sm((.13-p[:, 2])/.13))[:, None]*A_([.72, .88, 1]); return T
    def pose(n, m, te=None):
        V, T, U = (B[n+k].astype(float) for k in ('_V', '_T', '_U')); T = T.astype(int); ref = {}
        def f(v):   # les os de chaque sommet (le modeleur peut les avoir renumérotés : on les retrouve à leur place)
            if len(v) == len(V) and np.abs(v-V).max() < 1e-6: u = U
            else:
                from mathutils.kdtree import KDTree
                if 'k' not in ref: ref['k'] = KDTree(len(V)); [ref['k'].insert(p, i) for i, p in enumerate(V)]; ref['k'].balance()
                u = U[[ref['k'].find(p)[1] for p in v]]
            return u[:, 0]/32., u[:, 1]
        with os_('bassin', f, te): G.add(V, T, m, L=9, ang=100)
    G.objet('tete'); pose('tete'+l_, 'peau', teint); pose('yeux', 'blanc'); pose('dents_h', 'dent'); pose('dents_b', 'dent'); pose('langue', 'bouche'); LEG or pose('cils', 'sourcil'); pose('sourcils', 'sourcil')
    G.objet('jambes'); pose('jambes'+l_, 'peau', teint)
    for b in '01': G.objet('main'+b); pose('main'+b+l_, 'peau', teint)
    G.objet('robe'); pose('robe'+l_, 'ton', lambda p: 1-.55*sm((.46-p[:, 2])/.30)[:, None]*A_([.72, .88, 1.]))
    G.objet('cheveux'); pose('calotte'+l_, 'cheveu2'); pose('meches'+l_, 'cheveu')
    return dict(os={k: L[k] for k in OS}, taille=1.76)

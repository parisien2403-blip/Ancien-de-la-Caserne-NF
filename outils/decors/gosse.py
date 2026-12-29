# Le petit garçon devant la télévision, dans l'appartement hanté (escalier C) : un enfant inventé pour le jeu, assis en tailleur, le pyjama long de flanelle à rayures, pâle et triste. Lu par gens.py
#   La forme vient de gosse.npz, fabriqué par gosse/ (corps, parts, tissu, cheveux, monter) : la tête, les mains et les pieds sont ceux de MakeHuman (CC0), déformés ; sous le pyjama il n'y a rien ; le tissu est calculé, pli par pli
#   Les rayures, les coutures, la peau et les yeux sont dessinés au pixel par la matière (public/hante.js, « peauGosse ») ; gosse/patron.py range à part la place de chaque point sur le patron
def gosse():
    import json
    for n in ('cou', 'main0', 'main1', 'doigts0', 'doigts1', 'pouce0', 'pouce1', 'pied0', 'pied1', 'phal0', 'phal1'): OS.append(n); IO[n] = len(OS)-1
    B = np.load(os.path.join(ICI, 'gosse.npz')); I = json.loads(str(B['os'])); assert I['OS'] == OS; L = {k: tuple(v) for k, v in I['os'].items()}; l_ = '_l' if LEG else ''; R, t0 = B['R'], B['t']
    _mats9('#a7b9c8', '#a7b9c8', '#4a2f1c', peau=('#dccbc0', .46, 0, 0, 1), blanc=('#d8d4cc', .06, 0, 0, 5), dent=('#d8cdb4', .25, 0, 0, 0), bouche=('#5a2a2a', .3, 0, 0, 0), cheveu2=('#24160d', .7, 0, 0, 2), sourcil=('#4a3222', .6, 0, 0, 0), bouton=('#d9d0b8', .28, 0, 0, 0))
    gs = lambda p, c, r: np.exp(-(((p-A_(c))/A_(r))**2).sum(1))[:, None]
    def teint(P):   # le teint : pâle ; le bleu sous les yeux, les paupières rougies d'avoir pleuré, les lèvres décolorées
        p = (P-t0)@R; T = np.ones((len(p), 3))
        for q in S2:
            T *= 1-.34*gs(p, (q*.0255, -.010, -.0125), (.0125, .02, .0052))*A_([.62, .85, .42]); T *= 1-.22*gs(p, (q*.0275, -.01, .001), (.0185, .02, .0125))*A_([.40, .95, .80]); T *= 1-.25*gs(p, (q*.0145, -.012, -.001), (.0045, .02, .006))*A_([.1, 1, .8])
            T *= 1-.10*gs(p, (q*.034, -.005, -.032), (.016, .03, .014))*A_([0, 1, .75]); T *= 1-.20*gs(p, (q*.082, .06, -.012), (.014, .03, .026))*A_([0, 1, .85]); T *= 1-.60*gs(p, (q*.0062, -.031, -.0330), (.0032, .012, .0022))
        b_ = p.copy(); b_[:, 2] += 10*p[:, 0]**2; T *= 1-.30*gs(b_, (0, -.032, -.0583), (.0150, .02, .0072))*A_([.18, 1, .75]); T *= 1-.66*gs(b_, (0, -.030, -.0585), (.0150, .012, .0011))*A_([.7, 1, .95]); T *= 1-.10*gs(p, (0, -.040, -.024), (.009, .012, .008))*A_([0, 1, .8]); return T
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
    G.objet('tete'); pose('tete'+l_, 'peau', teint); pose('yeux', 'blanc'); pose('dents_h', 'dent'); pose('dents_b', 'dent'); pose('langue', 'bouche'); pose('sourcils', 'sourcil')
    for b in '01': G.objet('main'+b); pose('main'+b+l_, 'peau'); G.objet('jambes'); pose('pied'+b+l_, 'peau')
    G.objet('robe'); pose('veste'+l_, 'ton'); pose('pantalon'+l_, 'ton2'); pose('col', 'ton'); pose('boutons', 'bouton')
    G.objet('cheveux'); pose('calotte'+l_, 'cheveu2')
    return dict(os={k: L[k] for k in OS}, taille=.72)

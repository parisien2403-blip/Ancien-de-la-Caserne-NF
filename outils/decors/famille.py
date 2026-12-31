# Les laissez-passer 1 à 4 enfants, refaits comme de vrais enfants, avec leurs coupes de cheveux et leurs habits des photos de famille (sculptés : aucune photo n'est collée ni lue). Lu par gens.py
#   La forme vient de famille/<nom>.npz, fabriqué par famille/ (qui : les réglages ; corps, parts, tissu, cheveux, monter) : la tête et les mains sont celles de MakeHuman (CC0), déformées ; sous les habits il n'y a rien ; le tissu est calculé, pli par pli
#   La peau, les yeux, les mailles, les carreaux et les dessins sont peints au pixel par la matière (public/sculpte.js, « SC_famille »), d'après la place de chaque point sur le patron (famille/patron.py)
FAM = dict(
    garcon1=dict(ton='#7e0f20', ton2='#5d5f9c', cheveu='#6f5330', peau='#f0c3a4', levre=(.95, .74, .70), joue=.30, sourcil='#8a673f', col='#7e0f20', tige='#e9e7e0', lacet='#f2f0ea'),
    garcon2=dict(ton='#a4bad4', ton2='#2a3350', cheveu='#1c1512', peau='#e9b794', levre=(.92, .54, .50), joue=.34, sourcil='#1c120d', col='#d9d2c8', tige='#e4e0d6', lacet='#f2f0ea'),
    garcon3=dict(ton='#ead5a8', ton2='#6a4a34', cheveu='#3a2417', peau='#efc0a0', levre=(.94, .62, .58), joue=.36, sourcil='#3a2418', col='#1c4aa6', tige='#a8242c', lacet='#f2f0ea'),
    copain1=dict(ton='#17181c', ton2='#8fb2d8', cheveu='#7a5636', peau='#efc2a4', levre=(.94, .66, .62), joue=.30, sourcil='#6e4c30', col='#17181c', tige='#17181b', lacet='#202124'),
    copain2=dict(ton='#dcdcda', ton2='#8fb2d8', cheveu='#5c3e26', peau='#f0c0a4', levre=(.94, .60, .56), joue=.44, sourcil='#50341f', col='#d6d6d4', tige='#17181b', lacet='#202124'),
    copain3=dict(ton='#17181c', ton2='#8fb2d8', cheveu='#1a1210', peau='#a8744e', levre=(.86, .58, .54), joue=.18, sourcil='#1a100c', col='#17181c', tige='#17181b', lacet='#202124'),
    copain4=dict(ton='#17181c', ton2='#8fb2d8', cheveu='#8a4824', peau='#f4cbb0', levre=(.96, .66, .62), joue=.36, sourcil='#7c4426', col='#17181c', tige='#17181b', lacet='#202124'),
    fille4=dict(ton='#dc8fa6', ton2='#211d24', cheveu='#6a3820', peau='#f2cbb2', levre=(.94, .68, .64), joue=.30, sourcil='#7a4527', col='#dc8fa6', tige='#efede8', lacet='#e39cb1'))
# les tenues d'hiver (h : la doudoune, le bonnet, l'écharpe, les gants) et de chasse (c : la combinaison)
HIV = dict(garcon1=('#8c1226', '#3a4468', '#3f66c0', '#3a4a7a'), garcon2=('#3f78b4', '#232b44', '#e08a34', '#3a3230'), garcon3=('#1f7a52', '#3a2c24', '#ead5a8', '#5a3424'), fille4=('#d8688c', '#3a2a48', '#f2e8e2', '#7a3a5a'))
def famille(nom, src=None):
    te = nom[-1] if nom[-1] in 'hcb' else ''; nom = nom.rstrip('hcb')
    import json
    from mathutils.kdtree import KDTree
    for n in ('cou', 'main0', 'main1', 'doigts0', 'doigts1', 'pouce0', 'pouce1', 'pied0', 'pied1', 'phal0', 'phal1'): OS.append(n); IO[n] = len(OS)-1
    F = dict(FAM[nom]); B = np.load(os.path.join(ICI, 'famille', nom+'.npz')); I = json.loads(str(B['os'])); assert I['OS'] == OS; L = {k: tuple(v) for k, v in I['os'].items()}; l_ = '_l' if LEG else ''; t0 = B['t']; K = 1.30*float(B['k'])
    if te == 'h': F['ton'], F['ton2'], F['col'], F['tige'] = HIV[nom]; F['lacet'] = '#d8d2c6'
    if te == 'c': F['ton'] = F['ton2'] = '#24325c'; F['col'] = '#f08a22'; F['tige'] = '#20222a'; F['lacet'] = '#3a3c44'
    if te == 'b': F.update(ton='#17181c', ton2='#8fb2d8', col='#17181c', tige='#17181b', lacet='#202124')   # le bomber noir, le jean bleu ciel, les chaussures noires
    _mats9(F['ton'], F['ton2'], F['cheveu'], peau=(F['peau'], .46, 0, 0, 1), blanc=('#e6e2dc', .06, 0, 0, 5), dent=('#e6decb', .25, 0, 0, 0), bouche=('#6a2f2f', .3, 0, 0, 0), cheveu2=(F['cheveu'], .7, 0, 0, 2), sourcil=(F['sourcil'], .6, 0, 0, 0), col=(F['col'], .8, 0, 0, 3), tige=(F['tige'], .55, 0, 0, 3), semelle=('#ece8de', .6, 0, 0, 0), lacet=(F['lacet'], .8, 0, 0, 0), monture=('#cfa48c', .22, .5, 0, 0), gant=(F['col'] if te == 'h' else '#24262c', .85, 0, 0, 0), noirc=('#1b1d24', .5, 0, 0, 3), **({'teeb': ('#e6e4df', .9, 0, 0, 3)} if te == 'b' else {}), semn=('#1c1c20', .7, 0, 0, 0), branche=('#c22c36', .28, 0, 0, 0))
    gs = lambda p, c, r: np.exp(-(((p-A_(c))/A_(r))**2).sum(1))[:, None]; kl = KDTree(len(B['tete'+l_+'_V'])); [kl.insert(p, i) for i, p in enumerate(B['tete'+l_+'_V'].astype(float))]; kl.balance(); ec = abs(L['oeil1'][0])/K
    def teint(P):   # le teint : les joues roses, les oreilles, le bout du nez, les lèvres, l'ombre au bord des paupières
        p = (P-t0)/K; T = np.ones((len(p), 3)); lv = A_([B['tete'+l_+'_L'][kl.find(q)[1]] for q in P])[:, None]
        for q in S2:
            T *= 1-F['joue']*gs(p, (q*.036, -.015, -.032), (.0165, .03, .0145))*A_([.10, .95, .80]); T *= 1-.20*gs(p, (q*.080, .055, -.012), (.014, .03, .026))*A_([0, 1, .85]); T *= 1-.16*gs(p, (q*ec, -.010, -.0125), (.0125, .02, .0050))*A_([.55, .9, .75]); T *= 1-.18*gs(p, (q*ec*1.03, -.01, .0085), (.0170, .02, .0060))*A_([.35, .95, .85]); T *= 1-.22*gs(p, (q*ec*.55, -.012, -.001), (.0045, .02, .006))*A_([.1, 1, .8]); T *= 1-.22*gs(p, (q*.0060, -.031, -.0345), (.0030, .012, .0020))
        T *= 1-.13*gs(p, (0, -.040, -.026), (.0095, .014, .008))*A_([0, 1, .8]); k = sm((lv-.45)/.35); return T*(1-k+k*A_(F['levre']))
    def pose(n, m, tei=None, ep=0):
        if n+'_V' not in B: return
        V, T, U = (B[n+k].astype(float) for k in ('_V', '_T', '_U')); T = T.astype(int)
        if ep:   # un gant : la main, un rien plus grosse
            nn = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); No = np.zeros_like(V); [np.add.at(No, T[:, i], nn) for i in range(3)]; V = V+ep*No/(np.linalg.norm(No, axis=1)[:, None]+1e-12)
        ref = {}
        def f(v):   # les os de chaque sommet
            if len(v) == len(V) and np.abs(v-V).max() < 1e-6: u = U
            else:
                if 'k' not in ref: ref['k'] = KDTree(len(V)); [ref['k'].insert(p, i) for i, p in enumerate(V)]; ref['k'].balance()
                u = U[[ref['k'].find(p)[1] for p in v]]
            return u[:, 0]/32., u[:, 1]
        with os_('bassin', f, tei): G.add(V, T, m, L=9, ang=100)
    G.objet('tete'); pose('tete'+l_, 'peau', teint); pose('yeux', 'blanc'); pose('dents_h', 'dent'); pose('dents_b', 'dent'); pose('langue', 'bouche'); pose('sourcils', 'sourcil'); pose('monture', 'monture'); pose('branche', 'branche'); pose('calotte'+l_, 'cheveu2')
    for b in '01': G.objet('main'+b); pose('main'+b+l_, 'gant' if te in tuple('hc') else 'peau', None, .0030 if te in tuple('hc') else 0)
    G.objet('robe')
    if te == 'h':
        pose('doudoune'+l_, 'ton'); pose('echarpe', 'col'); pose('pan', 'col'); G.objet('coiffe'); pose('bonnet', 'ton'); pose('revers', 'col'); pose('pompon', 'col')
    elif te == 'b': pose('teeb', 'teeb'); pose('bomber'+l_, 'ton'); pose('colb', 'col')
    elif te == 'c': pose('combi'+l_, 'ton'); pose('colc', 'col'); pose('ceinture', 'noirc')
    else: pose('veste'+l_, 'ton'); pose('col', 'col'); pose('chemise', 'col'); pose('bord', 'ton'); pose('roule', 'ton'); pose('tourcap', 'ton'); pose('sac', 'ton')
    G.objet('jambes'); pose('pantalon'+l_, 'ton2')
    for b in '01': pose('tige'+b, 'tige'); pose('semelle'+b, 'semn' if te in ('b', 'c') or nom[:4] == 'copa' else 'semelle'); pose('lacets'+b, 'lacet')
    return dict(os={k: L[k] for k in OS}, taille=1.58, fam=dict(ec=ec, r=I['r_oeil']/float(B['k']), k=K, t=[float(x) for x in t0], cheville=L['tibia0'][2]-L['pied0'][2], pied=L['pied0'][2]))
if NOM.rstrip('hcb') in FAM and NOM[:4] in ('garc', 'fill', 'copa'): globals()[NOM] = lambda: famille(NOM)

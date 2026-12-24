# Les murs de brique des deuxième et troisième cours et de la rue en pente : un jeu de travées, de remplissages et de détails qui s'assemblent à la longueur voulue
#   python murs.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, y vers l'intérieur (0 = le nu du mur), z en haut. Le module : .98 m (la tuile de brique)
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cour.py').read().split('\ndef tout(')[0])
M_ = .98; W_ = 1.96; E_ = 2.94; D = .26
for n, c in dict(tuil='#a5462c', tuil2='#b5523a', tuil3='#8e3b26', terc='#b8603c', email='#14234a', emailb='#efece2', bleuf='#31424c', gris_='#8d9196').items(): mat(n, c)
def troue(w, a, b, h=E_): trouer(-W_/2, W_/2, 0, h, w, a, b, 'briq', D)
def arc_brique(w, b, h=.25, n=13):   # l'arc plat : les briques posées en rayons, la clé de pierre
    for i in range(F3(n, n, 5)):
        k = F3(n, n, 5); u = lambda t, z: ((-w-.16+2*(w+.16)*t)*(1+.10*z/h)); a, c = i/k, (i+1)/k
        if abs((a+c)/2-.5) < .5/k and not LOIN: m, y, z1 = 'pb3', -.075, h+.07
        else: m, y, z1 = 'briqc', -.03, h
        V = [(u(a, 0)+.005, 0), (u(c, 0)-.005, 0), (u(c, z1)-.005, z1), (u(a, z1)+.005, z1)]; G.add([(x, y, b+z) for x, z in V]+[(x, 0, b+z) for x, z in V], [np.array([[0, 1, 2, 3], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]])], m, L=1, ang=20)
def tableau_(w, a, b, m='pb'): [nappe([[(s*w, y, z) for y in (-.01, D)] for z in (a, b)], m, vers=(-s, 0, 0), L=.7) for s in S2]; nappe([[(x, y, b) for y in (-.01, D)] for x in (-w, w)], m, vers=(0, 0, -1), L=.7)
def panneaux(x0, x1, z, y, m, e=.06):   # un vantail plein : les montants, les traverses, les tables moulurées
    [lz(p, q, y, y+.05, z[0], z[-1], m, .006) for p, q in ((x0, x0+.09), (x1-.09, x1))]; [lz(x0+.09, x1-.09, y, y+.05, c-.05, c+.05, m, .006) for c in z]
    for c, d in zip(z, z[1:]):
        lz(x0+.09, x1-.09, y+.025, y+.05, c+.05, d-.05, m, .003); LOIN or profil([(x0+.12, c+.08), (x1-.12, c+.08), (x1-.12, d-.08), (x0+.12, d-.08)], [(0, y+.025), (0, y+.008), (.02, y-.002), (.045, y+.012), (.05, y+.025)], m, L=9)
def fenetres():
    w, a, b = .70, .62, 2.36
    G.objet(N('br_a')); troue(w, a, b); encadre(w, a, b, .14, .07); croisee(w, a, b, (.30, .54, .78)); appui_fer(w, a+.06, a+.72, -.07)   # la travée des cours : l'encadrement blanc, l'appui de fer à volutes
    [rideaux(f'br_ri{k}', w, a, b, k) for k in range(3)]; vitre('verre_ba', w, a, b)
    G.objet(N('br_b')); troue(w, a, b); arc_brique(w, b); croisee(w, a, b, (.36, .68)); bande(-w-.16, w+.16, [(.04, a-.12), (.09, a-.08), (.13, a-.05), (.13, a), (0, a+.03)], 'pb'); [lz(s*(w-.02)-.06, s*(w-.02)+.06, -.08, 0, a-.30, a-.12, 'pb', .016) for s in S2]   # la travée à bandeaux : l'arc plat de brique et sa clé
    lz(-w, w, -.03, 0, .06, a-.34, 'briqc', .006, L=1); [lz(-w-.01, w+.01, -.05, -.02, a+z, a+z+.02, 'fonte', .003) for z in (.16, .34)]; [lz(s*(w-.01)-.01, s*(w-.01)+.01, -.05, 0, a+.02, a+.37, 'fonte', .003) for s in S2]
    w, a, b = .70, .62, 2.40; G.objet(N('br_g')); troue(w, a, b); encadre(w, a, b, .16, .08); croisee(w, a, b, (.36, .68))   # au rez-de-chaussée : les barreaux de fer
    for x in np.linspace(-w+.09, w-.09, F3(9, 7, 5)): tube([(x, -.045, a+.03), (x, -.045, b-.03)], .011, 'fonte', 6 if not LOIN else 3, L=9); LOIN or boule(x, -.045, a+(b-a)*.5, .021, 'fonte', nu=6, nv=4)
    [lz(-w, w, -.056, -.034, a+(b-a)*t-.015, a+(b-a)*t+.015, 'fonte', .003) for t in (.10, .5, .90)]; [rideaux(f'br_rg{k}', w, a, b, k) for k in range(2)]; vitre('verre_bg', w, a, b)
def portes():
    w, h = .56, 2.42
    G.objet(N('br_p')); troue(w, 0, h); tableau_(w, 0, h); profil([(w+.17, 0), (w+.17, h+.17), (-w-.17, h+.17), (-w-.17, 0)], [(0, 0), (0, .06), (.02, .085), (.05, .06), (.11, .055), (.12, .085), (.17, .085), (.17, 0)], 'pb', ferme=False, L=.6)   # la porte d'escalier : chêne, imposte vitrée, marquise de pierre sur consoles
    bande(-w-.30, w+.30, [(.06, h+.17), (.12, h+.22), (.20, h+.27), (.24, h+.32), (.24, h+.38), (0, h+.43)], 'pb'); [console(s*(w+.09), h+.27, .30, .16, .12) for s in S2]; nappe([[(x, D-.005, z) for x in (-w, w)] for z in (0, h)], 'noir', vers=(0, -1, 0), L=9)
    lz(-w, w, .10, .18, 2.02, 2.09, 'chene', .008); [lz(-w+2*w*i/4-.012, -w+2*w*i/4+.012, .12, .16, 2.09, h, 'chene', .003) for i in range(5)]; nappe([[(x, .15, z) for x in (-w, w)] for z in (2.09, h)], 'miroir', vers=(0, -1, 0), L=9); [panneaux(*sorted((s*.006, s*w)), (.05, .78, 1.05, 1.97), .11, 'chene') for s in S2]
    lz(-w-.02, w+.02, -.16, D, 0, .035, 'socle', .008); lz(-w+.02, w-.02, .098, .108, .03, .20, 'laiton', .002); [boule(s*.07, .07, 1.02, .032, 'laiton', nu=10, nv=6) for s in S2]; LOIN or lz(-.36, -.20, .095, .108, 1.03, 1.07, 'laiton', .002)
    w, h = .86, 2.46; G.objet(N('br_v')); troue(w, 0, h); tableau_(w, 0, h); profil([(w+.10, 0), (w+.10, h+.14), (-w-.10, h+.14), (-w-.10, 0)], [(0, 0), (0, .06), (.02, .08), (.08, .08), (.10, 0)], 'pb', ferme=False, L=.6); nappe([[(x, D-.005, z) for x in (-w, w)] for z in (0, h)], 'noir', vers=(0, -1, 0), L=9)   # la porte vitrée de fer
    bande(-w-.12, w+.12, [(.05, h+.14), (.14, h+.20), (.18, h+.26), (.18, h+.31), (0, h+.35)], 'pb'); lz(-w, w, .08, .14, 2.06, 2.13, 'bleuf', .006); lz(-w, w, .08, .14, h-.05, h, 'bleuf', .004)
    for s in S2:
        for p, q in ((.005, .075), (w-.07, w)): lz(*sorted((s*p, s*q)), .08, .14, .02, h, 'bleuf', .006)
        for z, e in ((.02, .06), (.60, .06), (1.99, .07)): lz(*sorted((s*.07, s*(w-.07))), .085, .135, z, z+e, 'bleuf', .005)
        lz(*sorted((s*.07, s*(w-.07))), .10, .13, .08, .60, 'bleuf', .004); LOIN or [tube([(s*x, .09, .66), (s*x, .09, 1.99)], .008, 'fonte', 5, L=9) for x in (.25, .43, .61)]; lisr([(s*.10, .08, .98), (s*.10, .02, 1.0), (s*.10, .02, 1.30), (s*.10, .08, 1.32)], [.012]*4, 'laiton', 6, 5)
    G.objet(N('verre_bv')); nappe([[(x, .125, z) for x in (-w+.07, w-.07)] for z in (.66, 2.0)], 'miroir', vers=(0, -1, 0), L=9); nappe([[(x, .125, z) for x in (-w+.07, w-.07)] for z in (2.13, h-.05)], 'miroir', vers=(0, -1, 0), L=9)
def pleins():
    for i, l in enumerate((1.96, .98, .49, .245)):
        for j, h in enumerate((2.94, .98, .245)): G.objet(N(f'br_m{i}{j}')); nappe([[(x, 0, z) for x in (-l/2, l/2)] for z in (0, h)], 'briq', vers=(0, -1, 0), L=1.2)
def passage_(nm, w, b):   # l'encadrement d'un passage carré : les chaînes de pierre, la plate-bande appareillée, le cartouche
    G.objet(N(nm)); X = w+.49; n = round(b/.44); e = b/n; H = b+.98
    [nappe([[(s*w, y, z) for y in (-.09, D+.04)] for z in np.linspace(0, b, 9)], 'pb', vers=(-s, 0, 0), L=.7) for s in S2]; nappe([[(x, y, b) for y in (-.09, D+.04)] for x in np.linspace(-w, w, 9)], 'pb', vers=(0, 0, -1), L=.7); nappe([[(x, 0, z) for x in (-X, X)] for z in (b, H)], 'briq', vers=(0, -1, 0), L=1.2)
    for s in S2: nappe([[(s*x, 0, z) for x in (w, X)] for z in (0, b)], 'briq', vers=(0, -1, 0), L=1.2); [lz(*sorted((s*w, s*(X if i % 2 else X-.16))), -.10, 0, i*e+.005, (i+1)*e-.005, PB(), .022, L=.6) for i in range(n)]
    platebande(w, b, 13, .50, -.10, .10); bande(-X, X, [(.04, b+.62), (.10, b+.68), (.16, b+.73), (.16, b+.80), (0, b+.85)], 'pb', False)
def details():
    P = W_; G.objet(N('br_pl')); lz(-P/2, P/2, -.06, 0, 0, .50, 'socle', .012, L=.7); bande(-P/2, P/2, [(.06, .50), (.05, .54), (.02, .58), (0, .59)], 'pb2', False)
    G.objet(N('br_sb')); [[lz(-P/2+P*(j+(.5 if i % 2 else 0))/2+.004, min(P/2, -P/2+P*(j+1+(.5 if i % 2 else 0))/2)-.004, -.06, 0, .49*i+.004, .49*(i+1)-.004, 'socle' if i < 1 else PB(), .012, L=.7) for j in range(2)] for i in range(3)]; nappe([[(x, -.03, z) for x in (-P/2, P/2)] for z in (0, 1.47)], 'joint', vers=(0, -1, 0), L=1.2)
    G.objet(N('br_ba')); bande(-P/2, P/2, [(.0, -.02), (.04, .0), (.04, .24), (.09, .29), (.13, .34), (.13, .41), (0, .46)], 'pb', False)
    G.objet(N('br_co')); corn_(P, 8)
    G.objet(N('br_ch')); [lz(-.245, (.245 if i % 2 else .06), -.045, 0, i*.42+.004, (i+1)*.42-.004, PB(), .014, L=.7) for i in range(7)]
    G.objet(N('br_dx')); tube([(0, -.10, 0), (0, -.10, E_)], .052, 'zinc2', F3(10, 7, 4), L=1.5); [tube([(0, -.10, z), (0, -.10, z+.05)], .062, 'zinc2', F3(10, 7, 4), L=9) for z in (.0, 1.45)]; LOIN or [lz(-.075, .075, -.10, 0, z, z+.025, 'fonte', .003) for z in (.10, 1.55)]
    T = ('tuil', 'tuil', 'tuil2', 'tuil3'); global mansarde_t; G.objet(N('br_to')); mansarde(P, 3.2, 1.6, 0, T); G.objet(N('br_tl')); mansarde(P, 3.2, 1.6, 1, T)
    G.objet(N('m_sou')); w, d, h = .85, .36, 1.7; lz(-w, w, -d, d, 0, h, 'briq', .006, L=1); [bande_t(w, d, z) for z in (.25, h)]; [(tube([(x, 0, h+.12), (x, 0, h+.55)], .10, 'terc', F3(12, 8, 5), L=9), tube([(x, 0, h+.52), (x, 0, h+.58)], .125, 'terc', F3(12, 8, 5), L=9)) for x in np.linspace(-w+.2, w-.2, 5)]
    G.objet(N('br_s')); w, a, b = .23, 0, .70; profil([(w+.09, a-.09), (w+.09, b+.09), (-w-.09, b+.09), (-w-.09, a-.09)], [(0, 0), (0, .05), (.02, .07), (.07, .06), (.09, 0)], 'pb', ferme=True, L=.6); nappe([[(x, -.012, z) for x in (-w, w)] for z in (a, b)], 'noir', vers=(0, -1, 0), L=9); lz(-.014, .014, -.045, -.012, a, b, 'blanc', .004); lz(-w, w, -.045, -.012, .33, .36, 'blanc', .004); bande(-w-.14, w+.14, [(.05, a-.15), (.12, a-.11), (.12, a-.07), (0, a-.05)], 'pb'); G.objet(N('verre_bs')); nappe([[(x, -.03, z) for x in (-w, w)] for z in (a, b)], 'miroir', vers=(0, -1, 0), L=9)
def bande_t(w, d, z): lz(-w-.06, w+.06, -d-.06, d+.06, z, z+.12, 'pb', .02)
def murs(): fenetres(); portes(); pleins(); passage_('br_q', 2.4, 4.4); passage_('br_r', 3.0, 4.4); details()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(82); sculpt.FIN = .5 if (loin or MOB) else 1.; [globals()[q]() for q in os.environ.get('PIECES', 'murs').split(',')]
tout(False); tout(True)
if __name__ == '__main__': finition(os.environ.get('NOM', 'murs'), sols={n: None for n in G.objs}, vu=('verre_ba', 'verre_bg', 'verre_bv', 'verre_bs'), r_l=.05, clair=.18)

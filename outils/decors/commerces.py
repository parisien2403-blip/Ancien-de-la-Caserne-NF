# (10.556) Les métiers de Paris en 1990, chacun sa vitrine garnie : pharmacie, boucherie, coiffeur, quincaillerie, pressing, laverie, fromagerie, caviste, cordonnerie, opticien, jouets, horlogerie, télévisions, tabac-presse, agence, tissus, luminaires, cristaux, charcuterie, photo, bagages ;
#   les enseignes en drapeau (la croix verte, la tête de bœuf, la clé, les lunettes…) ; et la porte des écoles
#   python commerces.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x à droite, -y devant (les boutiques : y vers le fond, la vitre à y = 0), z en haut
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/cours.py').read().split('\ndef cours(')[0])
def _lire(f, a, b): t = open(ICI+'/'+f).read(); i = t.index('\ndef '+a)+1; exec(compile('\n'*t[:i].count('\n')+t[i:t.index(b, i)], ICI+'/'+f, 'exec'), globals())   # (une recette d'un autre atelier)
_lire('haussmann.py', 'boite(', 'LAMPES = {}'); _lire('hauteville.py', 'lettres(', '# ----'); LAMPES = {}; WB = 2.625/2-.45; FT = '/usr/share/fonts/truetype/liberation/'; SAN, SER = 'LiberationSans-Bold.ttf', 'LiberationSerif-Bold.ttf'
_lt = lettres
def lettres(t, x, y, z, h, e, m, f='LiberationSerif-Bold.ttf', ec=1., L=9):   # les petites : peintes, à plat (sans épaisseur)
    if h > .30: _lt(t, x, y, z, h, e, m, f, ec, L); return
    if LOIN and h < .08: return
    c = bpy.data.curves.new('t', 'FONT'); c.body = t; c.font = bpy.data.fonts.load(FT+f); c.align_x = 'CENTER'; c.size = 1; c.space_character = ec; c.dimensions = '2D'; c.fill_mode = 'FRONT'; c.resolution_u = 2 if h > .06 and not MOB else 1; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me = o.to_mesh(); V = np.array([v.co[:] for v in me.vertices]); F = [list(p.vertices) for p in me.polygons]; k = h/(V[:, 1].max()-V[:, 1].min()); V = np.c_[V[:, 0]*k+x, np.full(len(V), y-e), (V[:, 1]-V[:, 1].min())*k+z]; by = {}
    for q in F: n_ = np.cross(V[q[1]]-V[q[0]], V[q[2]]-V[q[0]]); by.setdefault(len(q), []).append(q if n_[1] < 0 else q[::-1])
    G.add(V, [np.array(v) for v in by.values()], m, L=L); o.to_mesh_clear(); bpy.data.objects.remove(o)
def globe(x, y, z, r=.13): tube([(x, y, z+r), (x, y, 3.42)], .010, 'c_lai', 5, L=9); boule(x, y, z, r, 'lampe', nu=12, nv=8); LAMPES.setdefault(G.cur, []).append((x, y, z-.25)); lathe(x, y, z+r*.8, [(.05, 0), (.05, .05), (.015, .09)], 'c_lai', 8, L=9)
def neons(*Y): [(lz(-.6, .6, y-.05, y+.05, 3.36, 3.41, 'lampe', .005), LAMPES.setdefault(G.cur, []).append((0, y, 3.1))) for y in Y]
for n, c, k in (('carreau', '#efe9dc', {}), ('carreau2', '#9aa39f', {}), ('creme', '#f1e8d2', dict(tex='platre', ech=2)), ('lampe', '#ffefc8', {}), ('c_lai', '#c99a3c', {}), ('c_or', '#e2b23c', {}), ('c_ac', '#aab0b5', {}), ('c_chr', '#cfd5da', {}), ('c_bl', '#f6f5f0', {}), ('c_bl2', '#dfe2e0', {}), ('c_nr', '#17181b', {}), ('c_gr', '#5b6067', {}), ('c_rg', '#c4212b', {}), ('c_rgf', '#7d1720', {}), ('c_vt', '#1f8a4a', {}), ('c_vtf', '#1c4a34', {}), ('c_bu', '#2456a8', {}), ('c_buf', '#1b2c54', {}), ('c_bc', '#8fc0e0', {}), ('c_jn', '#f2c62a', {}), ('c_or2', '#ea7e22', {}), ('c_rs', '#e58aa6', {}), ('c_vio', '#6b4a94', {}), ('c_bge', '#d9c39a', {}), ('c_ch', '#a8743c', {}), ('c_chf', '#5c3a1e', {}), ('c_cui', '#7a4422', {}), ('c_cuin', '#33241c', {}), ('c_vi', '#a63a3a', {}), ('c_vi2', '#d98c84', {}), ('c_vi3', '#8a2a2c', {}), ('c_gras', '#f0e2cf', {}), ('c_sau', '#8c3a2a', {}), ('c_fr', '#f3dc8e', {}), ('c_fr2', '#e0a83c', {}), ('c_fr3', '#f8f3e2', {}), ('c_cr', '#8a6a3a', {}), ('c_vb', '#1d3b28', {}), ('c_vb2', '#3f5a2c', {}), ('c_bor', '#4a1420', {}), ('c_eau', '#bfe0ea', {}), ('c_ver', '#dbeef2', {}), ('c_ecr', '#6fa8d8', {}), ('c_ecr2', '#d87a4a', {}), ('c_ecr3', '#7ac06a', {}), ('c_mir', '#b9cdd6', {}), ('c_pea', '#d9a585', {}), ('c_mbr', '#ece9e2', {}), ('c_pi', '#ece4d2', dict(tex='taille', ech=1.4)), ('c_pi2', '#f4eddd', dict(tex='taille', ech=1.4)), ('c_por', '#2c4a63', {}), ('c_por2', '#22394d', {}), ('c_vic', '#ffffff', {})):
    try: mat(n, c, **k)
    except Exception: mat(n, c)
COU = ('c_rg', 'c_bu', 'c_jn', 'c_vt', 'c_bl', 'c_or2', 'c_vio', 'c_bc', 'c_rs', 'c_bge', 'c_buf', 'c_nr')
g_ = np.random.default_rng(56); U = lambda a, b: float(g_.uniform(a, b)); co = lambda i: COU[int(i) % len(COU)]
def cube(x0, x1, y0, y1, z0, z1, m): G.add([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), (x0, y1, z1), (x1, y1, z1), (x0, y1, z0), (x1, y1, z0)], [np.array([[0, 1, 2, 3], [3, 2, 5, 4], [1, 7, 5, 2], [6, 0, 3, 4]])], m, L=9)
def plan(x0, x1, y, z0, z1, m): G.add([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [np.array([[0, 1, 2, 3]])], m, L=9)
def disq(x, y, z, r, m, n=20, d=0.): a = np.linspace(0, 2*pi, F_(n, max(8, n//2)), endpoint=False); G.add([(x+r*math.cos(t), y, z+r*math.sin(t)) for t in a], [np.arange(len(a))[None]], m, L=9)
def roue(x, y, z, pr, m, n=18):
    with G.at(x, y, z, rx=pi/2): lathe(0, 0, 0, pr, m, F_(n, max(7, n//2)), L=9)
def etag(Z, y0=2.86, y1=3.19, m='c_bl2', e=.02): [cube(-WB, WB, y0, y1, z-e, z, m) for z in Z]
def comptoir(x0, x1, y0, y1, h, m, d='c_ch'): lz(x0, x1, y0, y1, .1, h, m, .015); lz(x0-.03, x1+.03, y0-.04, y1+.04, h, h+.04, d, .01)
def caisse(x, y, z): lz(x-.17, x+.17, y-.16, y+.16, z, z+.14, 'c_gr', .02); lz(x-.15, x+.15, y-.02, y+.13, z+.14, z+.26, 'c_gr', .02); plan(x-.11, x+.11, y-.022, z+.17, z+.23, 'c_vb'); LOIN or [cube(x-.13+.05*i, x-.095+.05*i, y-.13+.04*j, y-.10+.04*j, z+.14, z+.15, 'c_bl') for i in range(5) for j in range(2)]
def balance(x, y, z): lz(x-.14, x+.14, y-.12, y+.12, z, z+.09, 'c_bl', .02); lathe(x, y, z+.09, [(.03, 0), (.03, .03), (.13, .04), (.14, .06)], 'c_ac', F_(16, 8), L=9); lz(x-.13, x+.13, y+.10, y+.14, z+.09, z+.36, 'c_bl', .01); plan(x-.10, x+.10, y+.098, z+.22, z+.33, 'c_eau')
def etiq(x, y, z, t, m='c_bl', c='c_nr', h=.030): plan(x-len(t)*h*.36-.012, x+len(t)*h*.36+.012, y, z, z+h*1.7, m); LOIN or lettres(t, x, y-.001, z+h*.35, h, .002, c, SAN)
def boites(Z, y, x0, x1, hm=.24, lm=(.07, .15), cols=COU, p=.16):   # des boîtes bien rangées, chacune son étiquette
    for z in Z:
        x = x0
        while x < x1-.04:
            l = min(U(*lm)*(2.6 if LOIN else 1), x1-x); h = U(hm*.55, hm); m = cols[int(U(0, len(cols)))]; cube(x, x+l-.006, y, y+p, z, z+h, m); LOIN or plan(x+l*.16, x+l*.80, y-.002, z+h*.35, z+h*.72, 'c_bl' if m != 'c_bl' else cols[int(U(0, len(cols)))]); x += l
def cadre(x, z, a, b, y, m, f): cube(x-a, x+a, y-.02, y, z-b, z+b, m); plan(x-a+.025, x+a-.025, y-.022, z-b+.025, z+b-.025, f)
def buste(x, y, z, h, m='c_nr'): lathe(x, y, z, [(h*.22, 0), (h*.22, h*.05), (h*.08, h*.10), (h*.08, h*.25), (h*.30, h*.45), (h*.26, h*.62), (h*.10, h*.78), (h*.09, h), (0, h*1.02)], m, F_(14, 8), L=9)
def tenue(x, y, z, l, h, m, rz=0, housse=False):   # un vêtement sur son cintre
    with G.at(x, y, z, rz=rz):
        for d in ((-.02, .02) if not housse else (-.035, .035)): nappe([[(q*l*(.36 if k == 0 else .5+.05*k), d, -h*[0, .10, .6, 1.][k]) for q in np.linspace(-1, 1, 3)] for k in range(4)], m, vers=(0, d, 0), L=9)
        for q in S2: nappe([[(q*l*(.36 if k == 0 else .5+.05*k), d, -h*[0, .10, .6, 1.][k]) for d in (-.02, .02)] for k in range(4)], m, vers=(q, 0, 0), L=9)
        LOIN or tube([(-l*.34, 0, 0), (0, 0, .05), (l*.34, 0, 0)], .006, 'c_ac', 3, L=9); tube([(0, 0, .05), (0, 0, .12)], .005, 'c_ac', 3, L=9)
def ours(x, y, z, h, m): boule(x, y, z+h*.32, h*.26, m, (1, .85, 1.1), 10, 7); boule(x, y-h*.03, z+h*.72, h*.20, m, nu=10, nv=7); LOIN or ([boule(x+s*h*.16, y, z+h*.89, h*.075, m, nu=7, nv=5) for s in S2], [boule(x+s*h*.24, y-h*.10, z+h*.42, h*.085, m, (1, 1.3, 1), 7, 5) for s in S2], [boule(x+s*h*.17, y-h*.22, z+h*.10, h*.10, m, (1, 1.5, 1), 7, 5) for s in S2], boule(x, y-h*.20, z+h*.68, h*.08, 'c_bge', nu=7, nv=5), boule(x, y-h*.27, z+h*.70, h*.028, 'c_nr', nu=6, nv=4), [boule(x+s*h*.075, y-h*.185, z+h*.78, h*.022, 'c_nr', nu=6, nv=4) for s in S2])
def piece(n, sol, murs): G.objet(N(n)); boite(sol, murs, 'c_bl2' if murs != 'creme' else 'creme')
def pharmacie():
    w = WB; piece('b_phar', 'carreau', 'c_bl'); Z = (1.0, 1.32, 1.64, 1.96, 2.28); etag(Z, m='c_vt', e=.03); boites(Z, 2.90, -w+.03, w-.03, .22, (.06, .12), ('c_bl', 'c_bl', 'c_bc', 'c_vt', 'c_bl', 'c_rs', 'c_or2', 'c_bl', 'c_bu'))
    for i in range(4 if LOIN else 9):   # les tiroirs d'apothicaire et les pots de faïence
        e = 2*w/(4 if LOIN else 9); [(cube(-w+i*e+.01, -w+(i+1)*e-.01, 2.84, 3.19, .16+j*.27, .16+(j+1)*.27-.02, 'c_ch'), LOIN or (plan(-w+i*e+.04, -w+(i+1)*e-.04, 2.838, .30+j*.27, .35+j*.27, 'c_bl'), boule(-w+(i+.5)*e, 2.83, .24+j*.27, .014, 'c_lai', nu=6, nv=4))) for j in range(3)]
    [lathe(x, 3.0, 2.62, [(.06, 0), (.085, .06), (.09, .16), (.06, .24), (.07, .26), (.075, .27), (.05, .31), (.015, .34), (0, .36)], 'c_bl', F_(12, 7), L=9) for x in np.linspace(-.66, .66, 5)]; cube(-w, w, 2.86, 3.19, 2.59, 2.62, 'c_vt'); LOIN or [cube(x-.05, x+.05, 2.905, 2.912, 2.70, 2.77, 'c_bu') for x in np.linspace(-.66, .66, 5)]
    comptoir(-w+.03, w-.36, 1.75, 2.15, 1.0, 'c_bl', 'c_vt'); caisse(-.45, 1.95, 1.04); lz(.05, .30, 1.82, 2.02, 1.04, 1.30, 'c_ac', .01); boites((1.04,), 1.80, -.20, .02, .14, (.05, .08))
    lz(w-.30, w-.06, .95, 1.25, .1, .16, 'c_gr', .02); lz(w-.22, w-.14, 1.18, 1.26, .16, 1.62, 'c_bl', .02); roue(w-.18, 1.17, 1.55, [(.12, -.03), (.12, .03), (0, .035)], 'c_bl'); disq(w-.18, 1.13, 1.55, .10, 'c_eau')
    for x, m, r in ((-.52, 'c_vt', .85), (.0, 'c_or2', .8), (.52, 'c_rg', .85)): lathe(x, .55, .72, [(.02, 0), (.12*r, .02), (.05, .09), (.16*r, .22), (.16*r, .34), (.05, .46), (.05, .52), (.08, .54), (.03, .60), (.07, .68), (0, .76)], m, F_(18, 9), L=9)   # les boules à eau colorée
    lz(-w, w, .14, .85, .1, .70, 'c_bl', .01); boites((.71,), .20, -w+.10, w-.10, .16, (.08, .14), ('c_bl', 'c_bc', 'c_rs', 'c_vt')); LOIN or [cube(x-.12, x+.12, .50, .515, 1.55, 1.95, m) for x, m in ((-.28, 'c_vt'), (.28, 'c_bc'))]
    if not LOIN: lettres('VACCINS', -.28, .498, 1.82, .032, .002, 'c_bl', SAN); lettres('-20%', .28, .498, 1.72, .06, .002, 'c_bl', SAN); [plan(x-.08, x+.08, .498, 1.62, 1.68, 'c_bl') for x in (-.28, .28)]
    neons(.9, 2.3)
def boucherie():
    w = WB; piece('b_bouch', 'carreau', 'c_bl'); [cube(-w+.005, w-.005, 3.17, 3.19, z, z+.05, 'c_rg') for z in (1.05, 2.9)]
    if not LOIN: [plan(x-.003, x+.003, 3.185, 1.1, 2.9, 'c_bl2') for x in np.arange(-w+.15, w, .15)]; [plan(-w, w, 3.184, z-.003, z+.003, 'c_bl2') for z in np.arange(1.25, 2.9, .15)]
    for y, z in ((2.7, 2.62), (.62, 2.72)): tube([(-w, y, z), (w, y, z)], .018, 'c_chr', 7, L=9)
    def croc(x, y, z): tube([(x, y, z+.03), (x+.02, y, z), (x, y, z-.05)], .006, 'c_chr', 4, L=9)
    for i, x in enumerate(np.linspace(-.66, .66, 6)):   # les gigots, les longes, les jambons à la barre du fond
        croc(x, 2.7, 2.62); t = i % 3
        if t == 0: lathe(x, 2.7, 1.72, [(0, 0), (.10, .06), (.15, .24), (.12, .50), (.05, .70), (.035, .84), (0, .86)], 'c_vi', F_(12, 7), L=9); boule(x+.03, 2.62, 1.92, .09, 'c_gras', (1, .6, 1.4), 8, 6)
        elif t == 1: lz(x-.09, x+.09, 2.62, 2.78, 1.62, 2.56, 'c_vi2', .05); LOIN or [cube(x-.085, x+.085, 2.612, 2.62, 1.70+j*.11, 1.73+j*.11, 'c_vi3') for j in range(7)]
        else: lathe(x, 2.7, 1.86, [(0, 0), (.12, .08), (.14, .28), (.09, .50), (.04, .62), (0, .70)], 'c_cui', F_(12, 7), L=9)
    for i, x in enumerate(np.linspace(-.72, .72, F_(13, 6))): croc(x, .62, 2.72); m = ('c_sau', 'c_vi3', 'c_sau', 'c_gras')[i % 4]; [boule(x, .62, 2.58-.15*j, .032, m, (1, 1, 2.3), 6, 5) for j in range(2+i % 2)]
    comptoir(-w+.02, w-.36, 1.70, 2.20, 1.0, 'c_mbr', 'c_mbr'); balance(.10, 1.95, 1.04); lz(-.62, -.22, 1.78, 2.12, 1.04, 1.12, 'c_ch', .015); LOIN or (lz(-.55, -.40, 1.86, 1.98, 1.12, 1.20, 'c_vi', .04), cube(-.36, -.20, 1.90, 1.905, 1.12, 1.22, 'c_chr'), cube(-.20, -.10, 1.89, 1.915, 1.18, 1.21, 'c_nr'))
    lz(-w, w, .10, .95, .1, .72, 'c_mbr', .01); cube(-w+.03, w-.03, .13, .92, .72, .735, 'c_vtf')   # l'étal : les plateaux, le persil
    for j, y in enumerate((.32, .70)):
        for i, x in enumerate((-.60, -.20, .20, .60)):
            z = .74+.10*j; lz(x-.17, x+.17, y-.15, y+.15, z, z+.03, 'c_ac', .008); t = (i+j*2) % 4
            if t == 0: [boule(x-.10+.10*(k % 3), y-.06+.12*(k//3), z+.06, .055, 'c_vi', (1, 1, .55), 8, 5) for k in range(6)]
            elif t == 1: lz(x-.13, x+.13, y-.08, y+.08, z+.03, z+.15, 'c_vi3', .05); LOIN or [tube([(x-.10+.05*k, y-.085, z+.04), (x-.10+.05*k, y, z+.158), (x-.10+.05*k, y+.085, z+.04)], .005, 'c_gras', 3, L=9) for k in range(5)]
            elif t == 2: [lz(x-.12+.08*k, x-.05+.08*k, y-.10, y+.10, z+.03, z+.07, 'c_vi2', .02) for k in range(3)]
            else: [tube([(x-.13, y-.09+.05*k, z+.055), (x, y-.08+.05*k, z+.065), (x+.13, y-.09+.05*k, z+.055)], .024, 'c_sau', 6, L=9) for k in range(4)]
            etiq(x, y-.16, z+.03, ('49 F', '78 F', '62 F', '38 F', '95 F', '54 F', '45 F', '69 F')[j*4+i]); LOIN or [boule(x+.19, y-.12+.05*k, z+.03, .03, 'c_vt', nu=6, nv=4) for k in range(5)]
    neons(1.2, 2.5)
def coiffeur():
    w = WB; piece('b_coif', 'carreau', 'c_rs' if False else 'creme'); lz(-w+.03, w-.03, 2.9, 3.18, .80, .85, 'c_nr', .01)
    for k, x in enumerate((-.43, .43)):   # les postes : la glace ronde aux ampoules, le fauteuil à pompe, le casque
        lz(x-.33, x+.33, 3.12, 3.18, 1.0, 2.35, 'c_nr', .02); plan(x-.28, x+.28, 3.115, 1.05, 2.30, 'c_mir'); LOIN or [boule(x+s*.305, 3.10, z, .026, 'lampe', nu=7, nv=5) for s in S2 for z in np.linspace(1.12, 2.24, 6)]
        lathe(x, 2.15, .1, [(.24, 0), (.24, .03), (.05, .06), (.05, .38)], 'c_chr', F_(16, 8), L=9); lz(x-.26, x+.26, 1.90, 2.42, .48, .62, 'c_rgf', .05); lz(x-.24, x+.24, 1.84, 1.94, .60, 1.16, 'c_rgf', .05); [lz(x+s*.29-.035, x+s*.29+.035, 1.95, 2.36, .74, .80, 'c_nr', .02) for s in S2]; [tube([(x+s*.29, 2.1, .60), (x+s*.29, 2.1, .74)], .014, 'c_chr', 5, L=9) for s in S2]
        for i in range(2 if LOIN else 7): q = x-.27+i*.085; lathe(q, 3.02, .85, [(.026, 0), (.026, .13), (.01, .15), (.01, .19)], co(i*5+k*3), 7, L=9)
    tube([(0, 2.4, .12), (0, 2.4, 1.60)], .022, 'c_chr', 7, L=9); lathe(0, 2.3, 1.45, [(.19, 0), (.21, .06), (.20, .20), (.13, .32), (0, .36)], 'c_bl', F_(18, 9), L=9); lathe(0, 2.3, 1.44, [(.185, 0), (.02, .02)], 'c_gr', 14, L=9)
    lz(-w, w, .15, .55, .1, .58, 'c_nr', .01)   # la vitrine : les têtes à perruque, sans visage, les flacons, les photos de coupes stylisées
    for i, (x, m) in enumerate(((-.58, 'c_fr2'), (0, 'c_cuin'), (.58, 'c_cui'))):
        lathe(x, .36, .58, [(.09, 0), (.09, .02), (.04, .05), (.045, .16), (.05, .20)], 'c_bl', F_(12, 7), L=9); boule(x, .36, .90, .105, 'c_bl', (.9, 1, 1.25), 12, 8); boule(x, .40, .96, .135, m, (1., .95, 1.1), 12, 8); LOIN or [boule(x+.12*math.cos(a), .39+.07*math.sin(a), .90-.05*(q % 2), .055, m, nu=7, nv=5) for q, a in enumerate(np.linspace(-.2, pi+.2, 8 if i == 1 else 5))]
    for i, x in enumerate((-.30, .30)): boites((.58,), .28, x-.10, x+.12, .20, (.05, .07), ('c_rs', 'c_bl', 'c_vio', 'c_or'))
    for s in S2: cadre(s*.60, 2.05, .19, .26, .32, 'c_nr', 'c_bc' if s > 0 else 'c_rs'); LOIN or (boule(s*.60, .305, 2.02, .075, 'c_pea', (.85, .12, 1.15), 10, 6), boule(s*.60, .308, 2.08, .10, 'c_cuin' if s > 0 else 'c_fr2', (1, .10, .85), 10, 6))
    neons(1.0, 2.5)
def quincaillerie():
    w = WB; piece('b_quin', 'c_ch', 'c_bge'); n = 5 if LOIN else 10
    for j in range(5):   # le mur de tiroirs, un échantillon cloué sur chacun
        for i in range(n): e = 2*w/n; x0 = -w+i*e; z = .16+.24*j; cube(x0+.008, x0+e-.008, 2.86, 3.19, z, z+.22, 'c_ch'); LOIN or (boule(x0+e/2, 2.85, z+.05, .013, 'c_lai', nu=6, nv=4), cube(x0+e/2-.03, x0+e/2+.03, 2.85, 2.86, z+.10, z+.14+.03*((i+j) % 2), ('c_lai', 'c_ac', 'c_nr')[(i*2+j) % 3]))
    etag((1.42, 1.80, 2.18, 2.56), 2.9, m='c_chf'); boites((1.42, 2.18), 2.93, -w+.03, w-.03, .28, (.10, .18), ('c_rg', 'c_vt', 'c_bge', 'c_bu', 'c_jn', 'c_ac'))
    for z in (1.80, 2.56): [lathe(x, 3.04, z, [(.075, 0), (.08, .02), (.08, .19), (.085, .20), (.03, .22), (0, .24)], m, F_(12, 7), L=9) for x, m in zip(np.linspace(-.72, .72, 8), ('c_ac', 'c_bl', 'c_rg', 'c_ac', 'c_bl', 'c_bu', 'c_jn', 'c_ac'))]
    comptoir(-w+.03, w-.40, 1.75, 2.2, .96, 'c_ch', 'c_chf'); caisse(-.50, 1.98, 1.0); lz(-.10, .16, 1.86, 2.08, 1.0, 1.08, 'c_vt', .02); LOIN or tube([(.03, 1.97, 1.08), (.03, 1.97, 1.32), (-.05, 1.97, 1.36)], .012, 'c_ac', 5, L=9)
    lz(-w, w, .12, .85, .1, .64, 'c_vtf', .01)   # la vitrine : les casseroles, la boîte à outils, l'arrosoir, les cocottes
    for i, x in enumerate((-.66, -.34)): r = .13-.02*i; lathe(x, .55, .64, [(r, 0), (r*1.02, .13), (r*1.05, .14), (r*.95, .13), (r*.94, .01), (0, .012)], 'c_or2' if i == 0 else 'c_ac', F_(18, 9), L=9); tube([(x+r, .55, .75), (x+r+.17, .50, .78)], .012, 'c_nr', 5, L=9)
    lathe(.02, .60, .64, [(.12, 0), (.15, .05), (.15, .16), (.155, .17), (.10, .20), (.03, .22), (.03, .24), (0, .25)], 'c_rg', F_(18, 9), L=9); lz(.24, .58, .35, .55, .64, .80, 'c_rg', .015); tube([(.30, .45, .80), (.30, .45, .87), (.52, .45, .87), (.52, .45, .80)], .012, 'c_nr', 5, L=9)
    lathe(.70, .68, .64, [(.10, 0), (.10, .22), (.06, .25)], 'c_ac', F_(14, 8), L=9); tube([(.61, .68, .70), (.50, .62, .90)], .016, 'c_ac', 5, L=9); tube([(.70, .68, .88), (.70, .68, 1.0), (.82, .68, .92), (.80, .68, .74)], .010, 'c_ac', 5, L=9)
    LOIN or [boule(-.62+.08*k, .24, .66, .034, co(k), (1, 1, .6), 7, 5) for k in range(16)]
    tube([(-w, .50, 2.62), (w, .50, 2.62)], .014, 'c_ac', 6, L=9)   # pendus : les seaux, les pelles, les passoires, le plumeau
    for i, x in enumerate((-.66, -.40, -.14, .14, .40, .66)):
        t = i % 3
        if t == 0: lathe(x, .5, 2.12, [(.085, 0), (.12, .24), (.125, .25), (.115, .24), (.08, .01)], co(i), F_(14, 8), L=9); tube([(x-.12, .5, 2.36), (x-.08, .5, 2.52), (x, .5, 2.60), (x+.08, .5, 2.52), (x+.12, .5, 2.36)], .006, 'c_ac', 4, L=9)
        elif t == 1: tube([(x, .5, 2.60), (x, .5, 2.05)], .013, 'c_ch', 6, L=9); lz(x-.09, x+.09, .485, .515, 1.80, 2.05, 'c_gr', .02)
        else: tube([(x, .5, 2.60), (x, .5, 2.15)], .010, 'c_ch', 6, L=9); boule(x, .5, 2.05, .09, 'c_jn', (1, 1, 1.4), 10, 7)
    for i in range(3): x = w-.10-.07*i; tube([(x, 1.35+.05*i, .1), (x-.03, 1.45+.05*i, 1.55)], .013, 'c_ch', 5, L=9); lz(x-.11, x+.05, 1.30+.05*i, 1.38+.05*i, .1, .24, ('c_bge', 'c_rg', 'c_cr')[i], .02)
    globe(0, 1.3, 2.8)
def pressing():
    w = WB; piece('b_pres', 'carreau', 'c_bl'); lz(-w+.02, -.02, 2.35, 3.15, .1, 2.35, 'c_bc', .03); roue(-.44, 2.33, 1.45, [(.31, -.02), (.33, .02), (.33, .06), (.26, .08), (.25, .03), (0, .03)], 'c_chr', 24); disq(-.44, 2.29, 1.45, .25, 'c_buf'); LOIN or [boule(-.44+.13*math.cos(k*1.3), 2.32, 1.38+.10*math.sin(k*1.3), .08, m, (1, .3, .8), 8, 5) for k, m in enumerate(('c_bl', 'c_rg', 'c_bge', 'c_bu'))]; plan(-.75, -.13, 2.345, 2.02, 2.22, 'c_gr'); LOIN or [disq(-.66+.14*i, 2.34, 2.12, .03, ('c_rg', 'c_vt', 'c_jn', 'c_bl')[i], 10) for i in range(4)]
    for y, z in ((2.7, 2.55), (1.55, 2.60)): tube([(0 if y > 2 else -w, y, z), (w, y, z)], .018, 'c_chr', 7, L=9)
    [tenue(x, 2.7, 2.42, .34, 1.15, m, pi/2-.25, True) for x, m in zip(np.linspace(.08, .80, F_(9, 5)), ('c_nr', 'c_bge', 'c_bl', 'c_buf', 'c_rs', 'c_gr', 'c_bl', 'c_vtf', 'c_cui'))]; [tenue(x, 1.55, 2.47, .34, .95+.2*(i % 2), m, pi/2-.35, True) for i, (x, m) in enumerate(zip(np.linspace(-.78, .78, F_(13, 6)), ('c_bl', 'c_buf', 'c_bge', 'c_gr', 'c_bl', 'c_rgf', 'c_nr', 'c_bc', 'c_bl', 'c_cr', 'c_buf', 'c_bl2', 'c_nr')))]
    comptoir(-w+.02, w-.38, 1.0, 1.42, 1.0, 'c_bc', 'c_bl'); caisse(-.55, 1.2, 1.04); [lz(-.22, .10, 1.08, 1.34, 1.04+.05*k, 1.085+.05*k, ('c_bl', 'c_bc', 'c_bl2', 'c_rs')[k % 4], .015) for k in range(5)]; etiq(.30, 1.05, 1.06, '48 H')
    plan(-.62, .62, .30, 1.95, 2.35, 'c_bu'); lettres('NETTOYAGE À SEC', 0, .298, 2.20, .075, .002, 'c_bl', SAN); LOIN or (lettres('Costume 45 F', 0, .298, 2.10, .045, .002, 'c_jn', SAN), lettres('Chemise 12 F  -  Jupe 25 F', 0, .298, 2.01, .045, .002, 'c_jn', SAN))
    lz(-w, w, .15, .50, .1, .58, 'c_bl', .01); [boites((.58,), .25, x-.13, x+.13, .20, (.07, .11), ('c_bc', 'c_bu', 'c_jn', 'c_rg')) for x in (-.55, .55)]; lathe(0, .33, .58, [(.12, 0), (.16, .12), (.17, .20), (.15, .19), (0, .10)], 'c_ch', F_(16, 8), L=9); neons(.8, 2.1)
def laverie():
    w = WB; piece('b_lave', 'carreau', 'c_bl')
    for k in range(3):   # la rangée de machines, les séchoirs au-dessus
        x = -.565+.565*k; lz(x-.27, x+.27, 2.45, 3.15, .1, 1.05, 'c_bl', .02); roue(x, 2.44, .55, [(.19, -.02), (.20, .02), (.20, .05), (.155, .06), (.15, .02)], 'c_chr', 20); disq(x, 2.425, .55, .155, 'c_buf'); [boule(x+.07*math.cos(a+k), 2.43, .50+.06*math.sin(a+k), .06, co(int(a*2)+k*3), (1, .25, .8), 7, 5) for a in (0, 2, 4)]; plan(x-.24, x+.24, 2.445, .86, 1.0, 'c_bc'); LOIN or (disq(x+.15, 2.44, .93, .035, 'c_nr', 12), plan(x-.20, x-.02, 2.44, .90, .96, 'c_bl'))
        lz(x-.27, x+.27, 2.55, 3.15, 1.12, 2.15, 'c_jn', .02); roue(x, 2.54, 1.60, [(.21, -.02), (.22, .02), (.22, .05), (.175, .06), (.17, .02)], 'c_chr', 20); disq(x, 2.525, 1.60, .175, 'c_nr'); plan(x-.24, x+.24, 2.545, 1.95, 2.08, 'c_bl')
    lettres('LAVERIE AUTOMATIQUE', 0, 3.19, 2.62, .10, .01, 'c_bu', SAN); etiq(-.45, 3.18, 2.36, 'LAVAGE 15 F', 'c_jn'); etiq(.45, 3.18, 2.36, 'SÉCHAGE 2 F', 'c_jn')
    lz(-w+.05, w-.45, 1.05, 1.40, .48, .54, 'c_ch', .012); [tube([(x, y, .1), (x, y, .48)], .016, 'c_chr', 5, L=9) for x in (-.72, .33) for y in (1.1, 1.35)]; lz(w-.30, w-.02, 1.6, 2.1, .1, 1.5, 'c_or2', .02); etiq(w-.16, 1.59, 1.2, 'LESSIVE 3 F', h=.022)
    for x, m in ((-.5, 'c_bc'), (.05, 'c_rg')): lathe(x, 1.22, .54, [(.12, 0), (.16, .20), (.17, .21), (.15, .20), (0, .14)], m, F_(12, 7), L=9); [boule(x+U(-.07, .07), 1.22+U(-.06, .06), .74, .07, co(k*3), (1, 1, .6), 7, 5) for k in range(3)]
    plan(-.72, .10, .10, 1.95, 2.40, 'c_bu'); lettres('OUVERT', -.31, .098, 2.24, .085, .002, 'c_bl', SAN); lettres('7 h à 22 h', -.31, .098, 2.10, .06, .002, 'c_jn', SAN); neons(.8, 1.9)
def fromagerie():
    w = WB; piece('b_from', 'carreau', 'creme'); Z = (.95, 1.35, 1.75, 2.15); etag(Z, 2.7, m='c_ch', e=.03)
    def meule(x, y, z, r, h, m='c_fr2', cr='c_cr'): lathe(x, y, z, [(r*.96, 0), (r, h*.1), (r, h*.9), (r*.96, h), (0, h)], m, F_(18, 9), L=9)
    for j, z in enumerate(Z):
        for i, x in enumerate(np.linspace(-.62, .62, 4 if j % 2 else 3)): meule(x, 2.95, z, .20 if not j % 2 else .15, .13 if j % 2 else .20, ('c_fr2', 'c_cr', 'c_fr', 'c_or2')[(i+j) % 4])
    [lathe(x, 2.6, 2.70+.0*i, [(0, 0), (.06, .03), (.085, .12), (.05, .22), (.03, .26), (.045, .32), (.02, .36), (0, .37)], 'c_fr', F_(12, 7), L=9) for i, x in enumerate((-.6, -.3, 0, .3, .6))]; tube([(-w, 2.6, 3.08), (w, 2.6, 3.08)], .015, 'c_ac', 5, L=9)
    comptoir(-w+.02, w-.38, 1.65, 2.1, 1.0, 'c_mbr', 'c_mbr'); balance(-.10, 1.85, 1.04); meule(-.55, 1.88, 1.04, .19, .14, 'c_fr'); LOIN or tube([(-.72, 1.75, 1.20), (-.38, 1.75, 1.20)], .010, 'c_ch', 5, L=9)
    for k in range(3): z = .62+.13*k; y = .22+.27*k; lz(-w, w, y-.12, y+.17, .1, z, 'c_ch', .008); cube(-w+.02, w-.02, y-.11, y+.15, z, z+.012, 'c_fr')   # les gradins sur leur paille
    for k in range(3):
        z = .632+.13*k; y = .22+.27*k
        for i, x in enumerate(np.linspace(-.68, .68, 6)):
            t = (i*2+k) % 5
            if t == 0: [lathe(x-.05+.10*q, y, z, [(.05, 0), (.052, .025), (.048, .035), (0, .036)], 'c_fr3', F_(12, 7), L=9) for q in range(2)]
            elif t == 1: G.add([(x-.10, y-.08, z), (x+.10, y-.08, z), (x, y+.12, z), (x-.10, y-.08, z+.09), (x+.10, y-.08, z+.09), (x, y+.12, z+.09)], [np.array([[0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]), np.array([[3, 4, 5]])], 'c_fr', L=9); LOIN or [boule(x-.06+.05*q, y-.081, z+.045+.02*(q % 2), .012, 'c_fr2', (1, .2, 1), 6, 4) for q in range(4)]
            elif t == 2: [lathe(x-.07+.07*q, y+.02*(q % 2), z, [(.032, 0), (.028, .055), (.02, .062), (0, .063)], ('c_fr3', 'c_gr', 'c_fr3')[q], F_(10, 6), L=9) for q in range(3)]
            elif t == 3: meule(x, y, z, .095, .075, 'c_or2')
            else: meule(x, y, z, .10, .06, 'c_fr3'); LOIN or [boule(x+U(-.07, .07), y+U(-.07, .07), z+.06, .012, 'c_bu', (1, 1, .3), 5, 3) for q in range(7)]
            etiq(x, y-.125, z-.03, ('32 F', '89 F', '12 F', '78 F', '56 F', '18 F')[(i+k) % 6], h=.024)
    globe(0, 1.25, 2.7)
def caviste():
    w = WB; piece('b_vins', 'c_chf', 'c_bge'); ny = 4 if LOIN else 9; nz = 4 if LOIN else 9; e = 2*w/ny*1.; r = min(e, .19)/2*.80
    for j in range(nz):   # le casier : les bouteilles couchées, on voit les culs et les capsules
        z = .22+j*(2.2/nz)
        for i in range(ny): x = -w+(i+.5)*e; roue(x, 2.86, z+.08, [(r, -.02), (r, .02), (r*.35, .015) if (i*3+j) % 4 else (r*.55, .10), (0, .02) if (i*3+j) % 4 else (r*.4, .22), (0, .22) if not (i*3+j) % 4 else (0, .0)], ('c_vb', 'c_bor', 'c_vb2', 'c_vb')[(i+j*2) % 4], 10)
    [cube(-w, w, 2.80, 3.19, .16+j*(2.2/nz), .18+j*(2.2/nz), 'c_ch') for j in range(nz+1)]; [cube(x-.012, x+.012, 2.80, 3.19, .1, 2.4, 'c_ch') for x in np.linspace(-w, w, ny+1)[::(1 if LOIN else 3)]]
    def bout(x, y, z, k, h=.30): m = ('c_vb', 'c_vb2', 'c_bor', 'c_fr2', 'c_vb')[k % 5]; lathe(x, y, z, [(.037, 0), (.038, h*.55), (.014, h*.74), (.013, h*.98), (.016, h)], m, F_(9, 6), L=9); LOIN or (lathe(x, y, z+h*.18, [(.0385, 0), (.0385, h*.26)], ('c_bl', 'c_fr3', 'c_bge')[k % 3], 9, L=9), lathe(x, y, z+h*.82, [(.0145, 0), (.0165, h*.19), (0, h*.195)], ('c_rgf', 'c_or', 'c_vt', 'c_nr')[k % 4], 8, L=9))
    [bout(x, 3.0, 2.44, k, .34) for k, x in enumerate(np.arange(-w+.08, w, .19 if LOIN else .115))]
    for x, y in ((-.52, 2.05), (.52, 1.9)): lathe(x, y, .1, [(.21, 0), (.26, .25), (.27, .42), (.26, .60), (.21, .84), (.19, .82), (0, .82)], 'c_ch', F_(20, 10), L=9); [lathe(x, y, .1+z, [(q, 0), (q, .035)], 'c_nr', F_(20, 10), L=9) for z, q in ((.05, .228), (.22, .262), (.58, .265), (.75, .232))]; [bout(x+.09*math.cos(a), y+.09*math.sin(a), .92, k) for k, a in enumerate((.3, 2.3, 4.4))]
    comptoir(-.24, .24, 2.2, 2.55, .98, 'c_chf', 'c_ch'); caisse(0, 2.38, 1.02)
    for i, x in enumerate((-.57, 0, .57)):   # la vitrine : les caisses de bois ouvertes
        y = .42; lz(x-.24, x+.24, y-.20, y+.18, .1, .60, 'c_chf', .01); cube(x-.23, x+.23, y-.18, y+.14, .60, .74, 'c_bge'); LOIN or lettres(('MÉDOC', 'SANCERRE', 'BEAUNE')[i], x, y-.181, .645, .045, .002, 'c_nr', SER); [bout(x-.16+.08*q, y-.05+.08*(q % 2), .72, i*2+q, .32) for q in range(5)]; etiq(x, y-.205, .48, ('42 F', '36 F', '65 F')[i])
    LOIN or [boule(-.70+U(-.05, .05)+.028*(k % 4), .75+U(-.02, .02), 1.15-.035*(k//4)+U(-.01, .01), .021, 'c_vio', nu=6, nv=4) for k in range(18)]
    globe(0, 1.35, 2.75)
def cordonnerie():
    w = WB; piece('b_cord', 'c_ch', 'c_bge'); plan(-w+.05, .10, 3.18, 1.25, 2.75, 'c_rg')   # le tableau des clés
    for j in range(4 if LOIN else 9):
        for i in range(5 if LOIN else 13): x = -w+.11+i*(.85/(5 if LOIN else 13)); z = 2.64-j*(1.36/(4 if LOIN else 9)); m = ('c_lai', 'c_ac', 'c_lai', 'c_chr')[(i+j) % 4]; disq(x, 3.172, z, .022, m, 10); cube(x-.006, x+.006, 3.168, 3.175, z-.10, z-.01, m)
    etag((1.2, 1.55, 1.90, 2.25, 2.6), 2.92, 3.19, 'c_ch') if False else [cube(.16, w, 2.90, 3.19, z-.02, z, 'c_ch') for z in (1.2, 1.55, 1.9, 2.25, 2.6)]
    def soulier(x, y, z, l, m, t=0, rz=0):   # la semelle, l'empeigne, le talon ; t = 1 : la botte, 2 : l'escarpin
        with G.at(x, y, z, rz=rz):
            h = .02 if t < 2 else .055; cube(-l*.5, l*.5, -l*.16, l*.16, 0, .010, 'c_cuin') if t < 2 else None; boule(l*.20, 0, .028, l*.30, m, (1.05, .52, .42), 9, 6); boule(-l*.20, 0, .04+h*.6, l*.24, m, (1.15, .58, .62), 9, 6); lz(-l*.48, -l*.26, -l*.12, l*.12, 0, .03+h*.6, 'c_cuin', .004)
            if t == 1: lathe(-l*.22, 0, .06, [(l*.20, 0), (l*.17, .10), (l*.21, .27), (l*.19, .27), (l*.15, .1)], m, F_(12, 7), L=9)
    [soulier(x, 3.02, z, .24, ('c_nr', 'c_cui', 'c_cuin', 'c_rgf')[(i+j) % 4], (0, 2, 1)[(i+j) % 3], pi/2-pi) for j, z in enumerate((1.2, 1.55, 1.9, 2.25)) for i, x in enumerate((.32, .66))]
    lz(-w+.05, .20, 2.2, 2.7, .1, .92, 'c_vtf', .02); [roue(x, 2.18, 1.10, [(.13, -.05), (.13, .05), (.03, .05), (.03, .09)], m, 18) for x, m in ((-.66, 'c_gr'), (-.40, 'c_nr'), (-.14, 'c_bge'))]; tube([(-w+.08, 2.24, 1.10), (.16, 2.24, 1.10)], .022, 'c_ac', 6, L=9); lz(-.02, .18, 2.2, 2.5, .92, 1.25, 'c_vt', .02)
    comptoir(-w+.02, w-.40, 1.25, 1.62, 1.0, 'c_ch', 'c_chf'); caisse(-.58, 1.42, 1.04); [soulier(.05+.20*k, 1.42, 1.04, .25, ('c_cui', 'c_nr')[k], 0, -.4) for k in range(2)]
    [lz(-w, w, .14+.26*k, .42+.26*k, .1, .56+.15*k, 'c_chf', .01) for k in range(2)]; [soulier(x, .28+.26*k, .56+.15*k, .25, ('c_nr', 'c_cui', 'c_rgf', 'c_cuin', 'c_bge', 'c_buf')[(i+k*2) % 6], (0, 2, 0, 1, 2, 0)[(i+k) % 6], -.9) for k in range(2) for i, x in enumerate(np.linspace(-.66, .66, 5))]
    plan(-.60, .60, .20, 2.02, 2.36, 'c_jn'); lettres('CLÉS MINUTE', 0, .198, 2.22, .085, .002, 'c_nr', SAN); lettres('TALONS · RESSEMELAGE', 0, .198, 2.09, .055, .002, 'c_rg', SAN); globe(0, 1.6, 2.8)
def opticien():
    w = WB; piece('b_opti', 'c_ch', 'c_bl')
    def lun(x, y, z, r, m, v='c_bc'):
        for s in S2: tube([(x+s*r*1.15+r*math.cos(a), y, z+r*.82*math.sin(a)) for a in np.linspace(0, 2*pi, F_(11 if r < .05 else 19, 6))], r*.14, m, F_(4, 3), L=9); LOIN and r < .05 or disq(x+s*r*1.15, y+.002, z, r*.9, v, 14); LOIN or tube([(x+s*r*2.1, y, z+r*.2), (x+s*r*2.1, y+r*3.2, z+r*.1)], r*.10, m, 4, L=9)
        tube([(x-r*.18, y, z+r*.2), (x+r*.18, y, z+r*.2)], r*.13, m, 4, L=9)
    for s in S2:
        plan(s*.45-.36, s*.45+.36, 3.18, 1.0, 2.7, 'c_mir')
        for j in range(4 if LOIN else 8): z = 1.10+j*(1.55/(4 if LOIN else 8)); cube(s*.45-.34, s*.45+.34, 3.06, 3.17, z-.05, z-.04, 'c_ver'); [lun(s*.45-.22+.22*i, 3.08, z, .030, ('c_nr', 'c_cui', 'c_or', 'c_rg', 'c_ac', 'c_bu')[(i+j*2) % 6]) for i in range(3)]
    lz(-.17, .17, 2.4, 2.44, 1.35, 2.15, 'c_bl', .01)
    if not LOIN: [lettres(t, 0, 2.399, 2.02-.165*i, h, .002, 'c_nr', SAN, 1.3) for i, (t, h) in enumerate((('Z', .11), ('E D', .085), ('H C U', .066), ('L F O N', .050), ('P T Z B D', .036)))]
    tube([(0, 2.45, .1), (0, 2.45, 1.4)], .02, 'c_chr', 6, L=9); comptoir(-w+.05, .30, 1.60, 2.0, .80, 'c_bl', 'c_ver'); [lun(x, 1.72, .87, .03, m) for x, m in ((-.6, 'c_nr'), (-.35, 'c_or'), (-.1, 'c_cui'), (.15, 'c_ac'))]; lathe(-.45, 1.85, .84, [(.09, 0), (.02, .02), (.02, .22)], 'c_chr', 10, L=9); disq(-.45, 1.84, 1.18, .12, 'c_mir')
    [lz(-w, w, .16+.24*k, .42+.24*k, .1, .60+.14*k, 'c_bl', .01) for k in range(3)]; [lun(x, .28+.24*k, .66+.14*k, .034, ('c_nr', 'c_cui', 'c_or', 'c_rgf', 'c_ac', 'c_bu')[(i*2+k) % 6], ('c_bc', 'c_gr', 'c_bc')[(i+k) % 3]) for k in range(3) for i, x in enumerate(np.linspace(-.70, .70, 6))]
    lun(0, .30, 2.05, .19, 'c_nr'); [tube([(x, .30, 2.24), (x, .30, 3.4)], .004, 'c_ac', 3, L=9) for x in (-.22, .22)]; neons(.8, 2.2)
def jouets():
    w = WB; piece('b_joue', 'c_ch', 'c_bc'); Z = (.55, 1.0, 1.45, 1.9, 2.35); etag(Z, 2.8, m='c_bl', e=.03)
    boites((.10, 1.0, 1.9), 2.88, -w+.03, w-.03, .34, (.18, .30)); [ours(x, 3.0, z, .30, m) for z, L_ in ((.55, ('c_cr', 'c_bge', 'c_cui', 'c_bl')), (1.45, ('c_bge', 'c_rs', 'c_cr', 'c_cui'))) for x, m in zip((-.62, -.21, .21, .62), L_)]; [boule(x, 3.0, 2.48, .12, m, nu=12, nv=8) for x, m in ((-.65, 'c_rg'), (-.33, 'c_jn'), (0, 'c_bu'), (.33, 'c_vt'), (.65, 'c_or2'))]
    lz(-w, w, .14, .95, .1, .60, 'c_vt', .01); R = [(.62*math.cos(a), .55+.30*math.sin(a), .615) for a in np.linspace(0, 2*pi, F_(33, 15))]   # le train électrique
    [tube([(x*q, .55+(y-.55)*q, z) for x, y, z in R], .006, 'c_ac', 3, L=9) for q in (1.03, .93)]
    for k, m in enumerate(('c_rg', 'c_bu', 'c_bu', 'c_bu')):
        a = -1.95+k*.42; x, y = .608*math.cos(a), .55+.294*math.sin(a)
        with G.at(x, y, .625, rz=math.atan2(.294*math.cos(a), -.608*math.sin(a))): lz(-.105, .105, -.036, .036, .02, .10, m, .01); LOIN or (cube(-.09, .09, -.037, .037, .062, .085, 'c_bl'), [boule(q, s*.03, .015, .015, 'c_nr', nu=6, nv=4) for q in (-.07, .07) for s in S2])
    for i in range(6): cube(-.16+.11*(i % 3)+.03*(i//3), -.07+.11*(i % 3)+.03*(i//3), .50, .59, .60+.09*(i//3), .69+.09*(i//3), co(i)); LOIN or lettres('PARIS!'[i], -.115+.11*(i % 3)+.03*(i//3), .499, .62+.09*(i//3), .05, .002, 'c_bl' if co(i) != 'c_bl' else 'c_rg', SAN)
    ours(.68, .82, .60, .42, 'c_cr'); ours(-.68, .85, .60, .34, 'c_bge'); lathe(.30, .72, .60, [(0, 0), (.02, .03), (.11, .10), (.12, .13), (.03, .17), (.012, .26), (0, .27)], 'c_rg', F_(16, 8), L=9)
    for x, y, m, n_ in ((-.45, 1.0, 'c_rg', 'c_jn'), (.42, 1.1, 'c_vt', 'c_rg')): G.add([(x, y, 2.75), (x+.26, y, 2.42), (x, y, 1.95), (x-.26, y, 2.42)], [np.array([[0, 2, 1]]), np.array([[0, 3, 2]])], m, L=9); tube([(x, y-.004, 2.75), (x, y-.004, 1.95)], .008, n_, 4, L=9); tube([(x-.26, y-.004, 2.42), (x+.26, y-.004, 2.42)], .008, n_, 4, L=9); tube([(x, y, 1.95), (x+.05, y, 1.8), (x-.04, y, 1.65), (x+.02, y, 1.5)], .006, n_, 3, L=9)
    comptoir(-.10, w-.05, 1.9, 2.25, .9, 'c_jn', 'c_rg'); caisse(.5, 2.08, .94); globe(-.2, 1.5, 2.75); globe(.45, .9, 2.95, .09)
def horlogerie():
    w = WB; piece('b_horl', 'c_chf', 'c_rgf')
    def cadran(x, y, z, r, m, f='c_bl', h=(10, 10)): roue(x, y, z, [(r, -.03), (r*1.05, 0), (r, .03), (r*.88, .022), (r*.86, .012)], m, 22); disq(x, y-.013, z, r*.87, f, 22); [tube([(x, y-.018, z), (x+l*r*math.sin(a), y-.018, z+l*r*math.cos(a))], r*.03, 'c_nr', 3, L=9) for a, l in ((h[0]*pi/6+h[1]*pi/360, .45), (h[1]*pi/30, .70))]; LOIN or [cube(x+r*.76*math.sin(a)-r*.025, x+r*.76*math.sin(a)+r*.025, y-.017, y-.014, z+r*.76*math.cos(a)-r*.05, z+r*.76*math.cos(a)+r*.05, 'c_nr') for a in np.arange(12)*pi/6]
    for x, z, r, m in ((-.60, 2.45, .20, 'c_ch'), (-.12, 2.50, .16, 'c_or'), (.30, 2.40, .22, 'c_nr'), (.70, 2.55, .12, 'c_rg'), (-.68, 1.92, .13, 'c_lai'), (-.30, 1.95, .19, 'c_bl'), (.12, 1.90, .13, 'c_bu'), (.62, 1.92, .20, 'c_ch')): cadran(x, 3.14, z, r, m)
    lz(-.80, -.42, 2.86, 3.15, .1, 1.62, 'c_chf', .02) if False else None
    for x in (-.55, .58): lz(x-.17, x+.17, 2.95, 3.16, .1, 1.62, 'c_ch', .02); plan(x-.10, x+.10, 2.945, .35, 1.12, 'c_nr'); tube([(x, 2.94, 1.10), (x+.03, 2.94, .62)], .008, 'c_or', 4, L=9); roue(x+.03, 2.94, .55, [(.055, 0), (0, .012)], 'c_or', 14); cadran(x, 2.93, 1.38, .125, 'c_or')
    comptoir(-w+.05, w-.40, 1.75, 2.15, .92, 'c_chf', 'c_ver'); [buste(x, 1.92, .96, .22, 'c_bl') for x in (-.6, -.25, .1)]
    [lz(-w, w, .14+.24*k, .40+.24*k, .1, .62+.13*k, 'c_buf', .01) for k in range(3)]   # le velours bleu : les bagues, les montres, les colliers
    for i, x in enumerate((-.60, -.20, .20, .60)): buste(x, .76, .88, .26, 'c_nr'); LOIN or [boule(x+.068*math.sin(a), .76-.068*math.cos(a), 1.02+.03*math.cos(a)*-1, .009, ('c_or', 'c_bl', 'c_or', 'c_chr')[i], nu=5, nv=4) for a in np.linspace(-1.5, 1.5, 11)]
    if not LOIN: [(lathe(x, .50, .75, [(.022, 0), (.024, .05), (.015, .06), (0, .06)], 'c_bl', 8, L=9), lathe(x, .50, .785, [(.0245, 0), (.027, .006), (.0245, .012)], 'c_or', 10, L=9), boule(x, .472, .795, .008, ('c_ver', 'c_rg', 'c_bu', 'c_vt')[i % 4], nu=5, nv=4)) for i, x in enumerate(np.linspace(-.74, .74, 11))]; [(tube([(x, .25, .66), (x, .24, .70), (x, .28, .72), (x, .32, .69)], .010, ('c_cui', 'c_nr', 'c_ac', 'c_or')[i % 4], 5, L=9), roue(x, .237, .70, [(.021, 0), (.021, .008), (0, .009)], 'c_or' if i % 2 else 'c_chr', 12)) for i, x in enumerate(np.linspace(-.74, .74, 12))]
    [etiq(x, .138, .55, t, h=.026) for x, t in ((-.5, '490 F'), (0, '1 250 F'), (.5, '890 F'))]; globe(-.42, 1.1, 2.8, .10); globe(.42, 1.1, 2.8, .10)
def televisions():
    w = WB; piece('b_tele', 'c_gr', 'c_bl'); g = np.random.default_rng(3)
    def poste(x, y, z, l, h, i):   # un tube de 1990 : le coffre, l'écran bombé, les boutons, l'image qui brille
        lz(x-l/2, x+l/2, y, y+l*.75, z, z+h, 'c_nr' if i % 3 else 'c_chf', .02); a, b = l*.40, h*.38; xe = x-l*.05; E_ = ('c_ecr', 'c_ecr3', 'c_ecr2', 'c_ecr')[i % 4]; k = F_(7, 3); nappe([[(xe+a*u, y-.004-.018*(1-u*u)*(1-v*v), z+h*.52+b*v) for u in np.linspace(-1, 1, k)] for v in np.linspace(-1, 1, k)], E_, vers=(0, -1, 0), L=9)
        if LOIN: return
        q = lambda u0, u1, v0, v1, m: plan(xe+a*u0, xe+a*u1, y-.026, z+h*.52+b*v0, z+h*.52+b*v1, m)
        if i % 4 == 0: q(-.95, .95, -.95, -.2, 'c_vt'); q(-.02, .02, -.95, -.2, 'c_bl'); [q(u, u+.06, -.75+.1*j, -.5+.1*j, m) for j, (u, m) in enumerate(((-.6, 'c_rg'), (-.2, 'c_bl'), (.3, 'c_rg'), (.6, 'c_bl')))]
        elif i % 4 == 1: q(-.95, .95, -.95, -.4, 'c_vtf'); boule(xe+a*.4, y-.020, z+h*.52+b*.45, h*.07, 'c_jn', (1, .1, 1), 10, 6)
        elif i % 4 == 2: q(-.95, .95, -.95, -.5, 'c_buf'); boule(xe, y-.020, z+h*.52-b*.05, h*.13, 'c_pea', (.85, .1, 1.1), 10, 6); q(-.4, .4, -.75, -.35, 'c_rgf')
        else: [q(-.95+.27*j, -.95+.27*(j+1), -.95, .95, m) for j, m in enumerate(('c_bl', 'c_jn', 'c_bc', 'c_vt', 'c_vio', 'c_rg', 'c_bu'))]
        [boule(x+l*.44, y-.004, z+h*(.75-.12*j), .012, 'c_ac', nu=6, nv=4) for j in range(3)]
    Z = (.62, 1.20, 1.78, 2.36); etag(Z, 2.55, m='c_nr', e=.03); [poste(-.57+.57*i, 2.60, z, .50, .42, j*3+i*2+(j % 2)) for j, z in enumerate(Z[:3]) for i in range(3)]; boites((2.36,), 2.7, -w+.05, w-.05, .26, (.32, .45), ('c_gr', 'c_nr', 'c_ac'))
    lz(-w, w, .16, 1.0, .1, .58, 'c_gr', .01); poste(-.45, .30, .58, .62, .50, 0); poste(.10, .42, .58, .36, .32, 3); lz(.36, .80, .34, .66, .58, .70, 'c_nr', .01); lz(.36, .80, .34, .66, .71, .80, 'c_ac', .01); plan(.40, .62, .338, .73, .78, 'c_vb'); lz(.44, .70, .38, .60, .82, 1.0, 'c_nr', .01); etiq(.57, .335, .60, 'MAGNÉTOSCOPE 2 990 F', h=.020); etiq(-.45, .285, .60, '3 490 F', 'c_jn'); etiq(.10, .41, .60, '1 890 F', 'c_jn')
    for s in S2: lz(s*.70-.13, s*.70+.13, 1.3, 1.6, .1, 1.05, 'c_nr', .02); [roue(s*.70, 1.29, z, [(r, 0), (r*.9, .01), (r*.25, -.01), (0, 0)], 'c_gr', 16) for z, r in ((.40, .10), (.68, .10), (.90, .05))]
    neons(.7, 1.9)
def presse():
    w = WB; piece('b_pres2', 'c_ch', 'creme')
    def une(x, y, z, a, h, i, rx=0):   # une couverture : le bandeau, l'image, les titres
        with G.at(x, y, z, rx=rx): plan(-a/2, a/2, 0, 0, h, co(i*5+2)); LOIN or (plan(-a*.45, a*.45, -.002, h*.78, h*.95, 'c_bl' if co(i*5+2) != 'c_bl' else 'c_rg'), plan(-a*.40, a*.15, -.002, h*.12, h*.70, co(i*3+1)), plan(a*.20, a*.44, -.002, h*.45, h*.52, 'c_bl'), plan(a*.20, a*.40, -.002, h*.30, h*.36, 'c_bl'))
    plan(-w, .02, 3.17, 1.05, 2.8, 'c_chf'); n = 4 if LOIN else 9   # le mur de cigarettes
    [(cube(-w+.03+i*(.82/n), -w+.03+(i+.86)*(.82/n), 3.06, 3.16, 1.10+j*.165, 1.10+j*.165+.105, ('c_bl', 'c_rg', 'c_bu', 'c_jn', 'c_vt', 'c_bl', 'c_nr', 'c_bc')[(i*3+j) % 8]), LOIN or plan(-w+.035+i*(.82/n), -w+.02+(i+.86)*(.82/n), 3.058, 1.115+j*.165, 1.145+j*.165, ('c_rg', 'c_bl', 'c_bl', 'c_rgf')[(i+j) % 4])) for i in range(n) for j in range(10)]
    for j in range(6): cube(.08, w, 2.95-.10*(5-j)*.8, 3.19, .30+.38*j-.02, .30+.38*j, 'c_ch'); [une(.17+i*.150, 2.94-.10*(5-j)*.8, .30+.38*j, .15, .30, i+j*3, -.18) for i in range(5)]
    comptoir(-w+.03, -.02, 2.0, 2.45, 1.05, 'c_rg', 'c_ch'); caisse(-.60, 2.25, 1.09); boites((1.09,), 2.06, -.40, -.05, .12, (.05, .08)); lz(-.16, -.05, 1.985, 2.0, .3, .95, 'c_bl', .002); etiq(-.42, 1.98, .60, 'TIMBRES · LOTO', 'c_jn', 'c_rg', .036)
    lathe(.42, 1.35, .1, [(.20, 0), (.20, .03), (.02, .05), (.02, 1.75)], 'c_ac', 10, L=9)   # le tourniquet des cartes postales
    for z in np.arange(.55, 1.7, .22):
        for k in range(6): a = k*pi/3+.3; x, y = .42+.17*math.cos(a), 1.35+.17*math.sin(a); G.add([(x-.07*math.sin(a), y+.07*math.cos(a), z), (x+.07*math.sin(a), y-.07*math.cos(a), z), (x+.07*math.sin(a), y-.07*math.cos(a), z+.13), (x-.07*math.sin(a), y+.07*math.cos(a), z+.13)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], ('c_bc', 'c_bu', 'c_or2', 'c_vt', 'c_rs')[(k*2+int(z*10)) % 5], L=9)
    [lz(-w, w, .14+.20*k, .36+.20*k, .1, .55+.22*k, 'c_chf', .008) for k in range(3)]; [une(x, .16+.20*k, .56+.22*k, .20, .27, i*2+k*5+1, -.22) for k in range(3) for i, x in enumerate(np.linspace(-.72, .72, 7))]
    lathe(-.72, .85, .99, [(.02, 0), (.05, .03), (.045, .08), (.02, .10)], 'c_cui', 8, L=9); globe(0, 1.55, 2.8)
def agence():
    w = WB; piece('b_agen', 'c_gr', 'c_bl'); plan(-.60, .60, 3.18, 1.55, 2.65, 'c_bc'); n_ = 14
    if not LOIN: [G.add([(x+a*math.cos(t)*(1+.25*math.sin(3*t+x*9)), 3.176, z+b*math.sin(t)*(1+.2*math.cos(2*t+x*7))) for t in np.linspace(0, 2*pi, n_, endpoint=False)], [np.arange(n_)[None]], m, L=9) for x, z, a, b, m in ((-.34, 2.30, .14, .13, 'c_vt'), (-.24, 1.90, .07, .16, 'c_vt'), (.02, 2.34, .06, .06, 'c_jn'), (.05, 2.02, .10, .17, 'c_or2'), (.32, 2.34, .19, .13, 'c_jn'), (.46, 1.84, .07, .05, 'c_vt'))]
    lz(-.60, .35, 1.75, 2.3, .78, .82, 'c_ch', .01); [lz(x-.02, x+.02, 1.80, 2.25, .1, .78, 'c_nr', .005) for x in (-.55, .30)]; lz(-.45, -.10, 1.95, 2.25, .82, 1.12, 'c_bge', .03); plan(-.42, -.13, 1.945, .87, 1.08, 'c_vb'); lz(-.46, -.09, 1.80, 1.92, .82, .85, 'c_bge', .01); lz(.08, .26, 1.85, 2.02, .82, .88, 'c_rg', .02); LOIN or tube([(.07, 1.90, .90), (.12, 1.90, .93), (.22, 1.90, .93), (.27, 1.90, .90)], .018, 'c_rg', 6, L=9)
    for x, y, a in ((-.28, 2.65, 1), (-.45, 1.35, -1), (.10, 1.35, -1)): lz(x-.22, x+.22, y-.20, y+.20, .48, .56, 'c_buf', .03); lz(x-.21, x+.21, y+a*.19-.03, y+a*.19+.03, .60, 1.05, 'c_buf', .03); [tube([(x+s*.18, y+q*.16, .1), (x+s*.18, y+q*.16, .48)], .013, 'c_chr', 5, L=9) for s in S2 for q in S2]
    lathe(.62, 2.6, .1, [(.13, 0), (.17, .26), (.16, .27), (0, .24)], 'c_bl', F_(14, 8), L=9); [lisr([(.62, 2.6, .34), (.62+.14*math.cos(a), 2.6+.14*math.sin(a), .95+.1*(k % 3)), (min(.84, .62+.33*math.cos(a)), 2.6+.30*math.sin(a), 1.02+.16*(k % 3))], [.012, .035, .006], 'c_vt', 4, 3) for k, a in enumerate(np.linspace(0, 6.0, F_(13, 6)))]
    for i in range(4):   # les panneaux d'annonces de la vitrine, suspendus à leurs fils
        x = -.63+.42*i; [tube([(x+q*.15, .22, .72), (x+q*.15, .22, 3.4)], .003, 'c_ac', 3, L=9) for q in S2]
        for j in range(3): z = 2.36-.52*j; cube(x-.175, x+.175, .21, .22, z-.21, z+.21, 'c_bl'); k = i*3+j; plan(x-.15, x+.15, .208, z-.02, z+.18, 'c_bc'); LOIN or (plan(x-.10+.02*(k % 3), x+.07+.02*(k % 3), .206, z-.02, z+.10+.02*(k % 2), ('c_pi2', 'c_bge', 'c_vi2')[k % 3]), G.add([(x-.12+.02*(k % 3), .205, z+.10+.02*(k % 2)), (x+.09+.02*(k % 3), .205, z+.10+.02*(k % 2)), (x-.015+.02*(k % 3), .205, z+.16)], [np.array([[0, 1, 2]])], ('c_gr', 'c_vi', 'c_buf')[k % 3], L=9), [plan(x-.08+.05*q, x-.055+.05*q, .204, z+.02, z+.06, 'c_buf') for q in range(3)], lettres(('2 PIÈCES', '3 PIÈCES', 'STUDIO', 'LOFT')[k % 4], x, .207, z-.09, .034, .002, 'c_nr', SAN), lettres(('890 000 F', '1 450 000 F', '3 200 F/MOIS', '5 400 F/MOIS')[(k*3) % 4], x, .207, z-.16, .030, .002, 'c_rg', SAN))
    lz(-w, w, .15, .50, .1, .52, 'c_bl', .01); neons(.9, 2.3)
def tissus():
    w = WB; piece('b_tiss', 'c_ch', 'creme'); T_ = ('c_rg', 'c_bu', 'c_jn', 'c_vt', 'c_bge', 'c_or2', 'c_vio', 'c_bc', 'c_rs', 'c_rgf', 'c_buf', 'c_vtf', 'c_bl')
    nz, nx = (4, 5) if LOIN else (8, 9)
    for j in range(nz):
        z = .20+j*(2.6/nz); cube(-w, w, 2.7, 3.19, z-.05, z-.03, 'c_ch'); [roue(-w+(i+.5)*2*w/nx, 2.72, z+1.1/nz, [(.95/nz if nz > 4 else .09, 0), (.95/nz if nz > 4 else .09, .01), (.03, .02), (.03, .005), (0, .005)] if False else [(min(.088, w/nx*.95), -.3), (min(.088, w/nx*.95), .02), (.028, .025), (.026, .0), (0, .0)], T_[(i*3+j*5) % 13], 12) for i in range(nx)]
    lz(-w+.04, w-.40, 1.55, 2.15, .84, .90, 'c_ch', .012); [lz(x-.03, x+.03, y-.03, y+.03, .1, .84, 'c_ch', .006) for x in (-.75, .38) for y in (1.62, 2.08)]; [tube([(-.72, 1.70+.17*k, .98), (.30, 1.70+.17*k, .98)], .075, T_[k*4+1], F_(12, 7), L=9) for k in range(3)]; nappe([[(-.45+.75*u, 1.53-.02*math.sin(u*9), z) for u in np.linspace(0, 1, 9)] for z in (.95, .6, .30)], T_[1], double=True, L=9)
    lz(-w, w, .14, .80, .1, .50, 'c_ch', .01)
    for i, x in enumerate((-.62, -.21, .21, .62)):   # les coupons drapés de la vitrine, chacun sur son rouleau debout
        m = T_[(i*5+2) % 13]; tube([(x, .62, .5), (x, .62, 1.75+.12*(i % 2))], .055, m, F_(12, 7), L=9); X = np.linspace(-.19, .19, F_(15, 7)); nappe([[(x+q*(.35+.65*t), .60-.40*t**1.4+.022*math.cos(q*50)*(.3+t), 1.70+.12*(i % 2)-1.17*t**.8) for q in X] for t in np.linspace(0, 1, F_(7, 4))], m, double=True, L=9); LOIN or [nappe([[(x+(q+d)*(.35+.65*t), .592-.40*t**1.4+.022*math.cos(q*50)*(.3+t), 1.70+.12*(i % 2)-1.17*t**.8) for d in (0, .02)] for t in np.linspace(.05, 1, 6)], T_[(i*5+9) % 13], vers=(0, -1, .2), L=9) for q in (-.15, -.05, .05, .13)]
        etiq(x, .19, .51, ('45 F/m', '89 F/m', '120 F/m', '65 F/m')[i], h=.024)
    with G.at(.62, 1.25, .1): lathe(0, 0, 0, [(.16, 0), (.16, .02), (.02, .05), (.02, .75)], 'c_chf', 10, L=9); lathe(0, 0, .72, [(.02, 0), (.15, .02), (.17, .16), (.12, .34), (.16, .50), (.13, .64), (.05, .72), (.045, .80), (0, .82)], 'c_bge', F_(16, 9), L=9)
    globe(0, 1.35, 2.8)
def luminaires():
    w = WB; piece('b_lumi', 'c_ch', 'c_rgf')
    def lustre(x, y, z, r, n, m='c_or'):
        tube([(x, y, z), (x, y, 3.42)], .008, m, 4, L=9); lathe(x, y, z-.30, [(0, 0), (.035, .03), (.02, .07), (.045, .14), (.018, .22), (.03, .30), (0, .32)], m, F_(10, 6), L=9)
        for k in range(n):
            a = 2*pi*k/n; c, s = math.cos(a), math.sin(a); lisr([(x, y, z-.18), (x+c*r*.5, y+s*r*.5, z-.27), (x+c*r, y+s*r, z-.14)], .009, m, 4, 3); lathe(x+c*r, y+s*r, z-.14, [(.03, 0), (.008, .012), (.009, .07)], m, 6, L=9); boule(x+c*r, y+s*r, z-.04, .020, 'lampe', (1, 1, 1.7), 6, 5)
            if not LOIN: [boule(x+c*r*q, y+s*r*q, z-.24-.03*(1-q), .012, 'c_ver', (1, 1, 1.8), 5, 4) for q in (.45, .75, 1.)]
    lustre(-.45, 1.0, 2.85, .27, 8); lustre(.45, 1.1, 2.75, .24, 6, 'c_lai'); lustre(0, 2.0, 2.90, .32, 8, 'c_chr'); lustre(-.55, 2.6, 2.7, .2, 6)
    def lampe_(x, y, z, h, m, a, r): lathe(x, y, z, [(r*.55, 0), (r*.55, .015), (r*.2, .04), (r*.42, h*.30), (r*.15, h*.52), (.012, h*.62)], m, F_(12, 7), L=9); lathe(x, y, z+h*.60, [(r, 0), (r*.62, h*.40), (r*.60, h*.40), (r*.97, 0)], a, F_(18, 9), L=9); boule(x, y, z+h*.70, r*.25, 'lampe', nu=7, nv=5)
    [lz(-w, w, .15+.38*k, .55+.38*k, .1, .55+.26*k, 'c_chf', .01) for k in range(2)]; [lampe_(x, .34, .55, .46, m, a, .15) for x, m, a in ((-.62, 'c_bu', 'c_fr3'), (-.05, 'c_or', 'c_rg'), (.55, 'c_bl', 'c_vtf'))]; [lampe_(x, .74, .81, .56, m, a, .16) for x, m, a in ((-.35, 'c_vt', 'c_fr'), (.28, 'c_lai', 'c_rs'), (.72, 'c_rgf', 'c_fr3'))]
    for x, a in ((-.58, 'c_fr'), (.58, 'c_fr3')): lathe(x, 2.3, .1, [(.16, 0), (.16, .03), (.018, .05), (.016, 1.45)], 'c_lai', 10, L=9); lathe(x, 2.3, 1.45, [(.24, 0), (.13, .28), (.125, .28), (.23, 0)], a, F_(18, 9), L=9)
    etag((1.2, 1.75), 2.9, m='c_chf'); [lampe_(x, 3.03, z, .42, ('c_or', 'c_bu', 'c_bl', 'c_rg')[(i+j) % 4], ('c_fr3', 'c_fr', 'c_rs')[(i+2*j) % 3], .12) for j, z in enumerate((1.2, 1.75)) for i, x in enumerate((-.30, .05, .38))]
    LAMPES[G.cur] = [(-.45, 1.0, 2.4), (.45, 1.1, 2.3), (0, 2.1, 2.4)]
def cristaux():
    w = WB; piece('b_cris', 'c_ch', 'c_buf'); Z = (.80, 1.15, 1.50, 1.85, 2.20, 2.55); etag(Z, 2.86, m='c_ver', e=.015)
    def verre(x, y, z, h, m='c_ver'): lathe(x, y, z, [(h*.24, 0), (h*.03, h*.05), (h*.03, h*.45), (h*.22, h*.62), (h*.24, h*.85), (h*.20, h), (h*.19, h*.98), (h*.18, h*.65), (0, h*.52)], m, F_(10, 6), L=9)
    def assiette(x, y, z, r, a, b): roue(x, y, z, [(r, .0), (r*.98, .02), (r*.70, .008)], a, 18); roue(x, y, z, [(r*.70, .008), (0, .004)], 'c_bl', 18); LOIN or (roue(x, y-.003, z, [(r*.92, .018), (r*.80, .012)], b, 18), disq(x, y-.024, z, r*.78, 'c_bl', 18), disq(x, y-.026, z, r*.24, b, 10))
    for j, z in enumerate(Z):
        if j % 2: [assiette(x, 3.08, z+.14, .13, 'c_bl', m) for x, m in zip(np.linspace(-.70, .70, 6), ('c_bu', 'c_or', 'c_rg', 'c_vt', 'c_or', 'c_bu'))]
        else: [verre(x, 3.0, z, .20, ('c_ver', 'c_eau', 'c_bc', 'c_rs')[j//2 % 4 if i % 3 else 0]) for i, x in enumerate(np.linspace(-.76, .76, F_(13, 6)))]
    lathe(0, 1.55, .1, [(.30, 0), (.06, .08), (.06, .62), (.52, .66), (.54, .70), (0, .70)], 'c_ch', F_(24, 12), L=9); nappe([[(r*math.cos(t), 1.55+r*math.sin(t), .81-(.0 if r < .56 else .22+.03*math.cos(t*10))) for t in np.linspace(0, 2*pi, F_(41, 17))] for r in (.01, .55, .585)], 'c_bl', double=True, L=9)
    for k in range(4): a = k*pi/2+pi/4; x, y = .34*math.cos(a), 1.55+.34*math.sin(a); lathe(x, y, .815, [(.06, 0), (.12, .015), (.115, .018), (0, .006)], 'c_bl', F_(16, 8), L=9); LOIN or (lathe(x, y, .822, [(.112, 0.01), (.095, .008)], 'c_bu', 16, L=9), verre(x*.55+.07, 1.55+(y-1.55)*.55, .815, .19), verre(x*.55-.04, 1.55+(y-1.55)*.55+.05, .815, .16))
    lathe(0, 1.55, .815, [(.06, 0), (.08, .06), (.05, .16), (.09, .26), (.085, .26), (.04, .15), (0, .05)], 'c_eau', F_(14, 8), L=9)
    [lz(-w, w, .14+.28*k, .44+.28*k, .1, .58+.18*k, 'c_bl', .01) for k in range(2)]
    for i, x in enumerate((-.64, -.32, 0, .32, .64)):
        if i % 2: lathe(x, .30, .58, [(.06, 0), (.08, .05), (.09, .15), (.05, .22), (.035, .28), (.06, .33), (.055, .33), (.03, .27), (0, .2)], ('c_eau', 'c_bl', 'c_bc')[i % 3], F_(16, 8), L=9)
        else: [assiette(x, .34, .72, .13, 'c_bl', ('c_bu', 'c_or', 'c_rg')[i//2])]
        verre(x+.10, .56, .76, .22); verre(x-.08, .56, .76, .24)
    lathe(-.55, .62, .76, [(.09, 0), (.11, .07), (.10, .14), (.03, .17), (.03, .19), (0, .21)], 'c_bl', F_(16, 8), L=9) if False else None
    globe(0, 1.55, 2.55); globe(-.5, .8, 2.95, .08); globe(.5, .8, 2.95, .08)
def charcuterie():
    w = WB; piece('b_char', 'carreau', 'c_bl'); tube([(-w, 2.55, 2.75), (w, 2.55, 2.75)], .018, 'c_chr', 7, L=9); tube([(-w, .55, 2.72), (w, .55, 2.72)], .018, 'c_chr', 7, L=9); etag((1.1, 1.5, 1.9), 2.9, m='c_ver'); boites((1.1, 1.5, 1.9), 2.95, -w+.03, w-.03, .26, (.08, .12), ('c_fr2', 'c_vt', 'c_rg', 'c_bl', 'c_or2', 'c_cui'))
    for i, x in enumerate(np.linspace(-.72, .72, F_(12, 6))): L_ = .34+.10*(i % 3); m = ('c_sau', 'c_gras', 'c_rgf', 'c_cui')[i % 4]; tube([(x, .55, 2.72), (x, .55, 2.66)], .004, 'c_bge', 3, L=9); lathe(x, .55, 2.66-L_, [(0, 0), (.028, .02), (.034, L_*.5), (.028, L_-.02), (0, L_)], m, F_(9, 6), L=9)
    for i, x in enumerate((-.66, -.33, 0, .33, .66)): lathe(x, 2.55, 2.0, [(0, 0), (.11, .06), (.14, .24), (.10, .46), (.045, .60), (.03, .70), (0, .72)], ('c_cui', 'c_sau', 'c_bge')[i % 3], F_(12, 7), L=9)
    comptoir(-w+.02, w-.36, 1.6, 2.1, 1.0, 'c_mbr', 'c_mbr'); lz(-.70, -.32, 1.68, 2.02, 1.04, 1.12, 'c_ac', .02); roue(-.50, 1.80, 1.28, [(.15, -.01), (.15, .01), (.03, .02)], 'c_chr', 20); lz(-.36, -.22, 1.72, 1.98, 1.10, 1.36, 'c_rg', .03); balance(.18, 1.85, 1.04)
    lz(-w, w, .10, .95, .1, .74, 'c_mbr', .01)
    for j, y in enumerate((.30, .68)):   # les terrines, les pâtés en croûte, les salades, les quiches, la choucroute
        for i, x in enumerate((-.62, -.21, .21, .62)):
            z = .75+.09*j; t = (i+j*3) % 6; q = ('34 F', '58 F', '46 F', '29 F', '75 F', '39 F', '52 F', '88 F')[i+j*4]
            if t == 0: lz(x-.15, x+.15, y-.08, y+.08, z, z+.12, 'c_cr', .02); lz(x-.13, x+.13, y-.065, y+.065, z+.11, z+.135, 'c_vi2', .01)
            elif t == 1: lz(x-.16, x+.16, y-.07, y+.07, z+.01, z+.14, 'c_fr2', .035); LOIN or (plan(x-.125, x+.125, y-.072, z+.035, z+.115, 'c_vi2'), [boule(x-.09+.06*k, y-.072, z+.07, .015, 'c_vt', (1, .1, 1), 6, 4) for k in range(4)])
            elif t in (2, 5): lathe(x, y, z, [(.08, 0), (.16, .07), (.17, .08), (.15, .07), (0, .06)], 'c_bl', F_(16, 8), L=9); [boule(x+U(-.09, .09), y+U(-.09, .09), z+.085, .034, (('c_rg', 'c_vt', 'c_fr'), ('c_or2', 'c_bl', 'c_vt'))[t == 5][k % 3], nu=6, nv=4) for k in range(F_(18, 7))]
            elif t == 3: lathe(x, y, z, [(.15, 0), (.17, .04), (.165, .05), (.15, .04), (0, .042)], 'c_cr', F_(18, 9), L=9); lathe(x, y, z+.040, [(.15, 0), (0, .006)], 'c_fr', F_(18, 9), L=9); LOIN or [boule(x+U(-.1, .1), y+U(-.1, .1), z+.046, .014, 'c_vi2', (1, 1, .4), 5, 3) for k in range(12)]
            else: lz(x-.17, x+.17, y-.13, y+.13, z, z+.02, 'c_ac', .006); [lz(x-.15+.06*k, x-.095+.06*k, y-.10, y+.10, z+.02, z+.03+.006*k, 'c_vi2', .004) for k in range(5)]
            etiq(x, y-.17, z+.0, q, h=.028)
    neons(1.2, 2.3)
def photo():
    w = WB; piece('b_phot', 'c_gr', 'c_bl'); Z = (1.0, 1.35, 1.70, 2.05, 2.40); etag(Z, 2.88, m='c_ver')
    def app(x, y, z, k, e=1.): lz(x-.075*e, x+.075*e, y-.022*e, y+.022*e, z, z+.09*e, ('c_nr', 'c_ac', 'c_nr')[k % 3], .008*e); lz(x-.028*e, x+.028*e, y-.02*e, y+.02*e, z+.09*e, z+.118*e, 'c_nr', .006*e); roue(x, y-.022*e, z+.045*e, [(.036*e, 0), (.036*e, .04*e), (.030*e, .045*e), (.026*e, .03*e), (0, .03*e)], 'c_nr', 14); LOIN or (disq(x, y-.056*e, z+.045*e, .025*e, 'c_buf', 12), boule(x+.055*e, y, z+.095*e, .010*e, 'c_chr', nu=6, nv=4))
    [app(x, 3.0, z, i+j) for j, z in enumerate(Z[:3]) for i, x in enumerate(np.linspace(-.68, .68, 6))]; boites(Z[3:], 2.95, -w+.03, w-.03, .14, (.07, .10), ('c_jn', 'c_vt', 'c_jn', 'c_rg', 'c_bl')); lz(-w, w, 2.86, 3.19, .1, .9, 'c_jn', .01)
    comptoir(-w+.03, w-.38, 1.75, 2.12, .95, 'c_jn', 'c_ver'); caisse(-.52, 1.94, .99); lz(-.15, .28, 1.80, 2.06, .99, 1.05, 'c_bl', .01)
    tube([(.62, 1.3, 1.30), (.62, 1.3, 1.22)], .02, 'c_nr', 5, L=9); [tube([(.62, 1.3, 1.22), (.62+.20*math.cos(a), 1.3+.20*math.sin(a), .1)], .012, 'c_nr', 5, L=9) for a in (.5, 2.6, 4.7)]; app(.62, 1.3, 1.30, 0, 1.7)
    P_ = (('c_bc', 'c_vt', 'c_jn'), ('c_or2', 'c_vio', 'c_jn'), ('c_bc', 'c_bl', 'c_bl'), ('c_bc', 'c_bge', 'c_rg'))
    for i, x in enumerate((-.62, -.20, .22, .64)):   # les agrandissements : la mer, le couchant, la montagne, le sable
        a, b = (.17, .13) if i % 2 else (.13, .17); z = 2.05-.10*(i % 2); q = P_[i]; cadre(x, z, a, b, .34, ('c_ch', 'c_nr', 'c_or', 'c_bl')[i], q[0]); LOIN or (plan(x-a+.025, x+a-.025, .316, z-b+.025, z-b*.15, q[1]), boule(x+a*.3, .315, z+b*.35, .028, q[2], (1, .1, 1), 10, 5)); tube([(x, .34, z+b), (x, .34, 3.4)], .003, 'c_ac', 3, L=9)
    [lz(-w, w, .15+.26*k, .43+.26*k, .1, .60+.15*k, 'c_nr', .01) for k in range(2)]; [app(x, .28+.26*k, .60+.15*k, i+k, 1.15) for k in range(2) for i, x in enumerate(np.linspace(-.66, .66, 5))]; [etiq(x, .145, .52, t, 'c_jn', h=.024) for x, t in ((-.55, '1 490 F'), (0, '890 F'), (.55, '2 750 F'))]
    plan(-.70, .70, .20, 1.40, 1.62, 'c_jn'); lettres('VOS PHOTOS EN 1 HEURE', 0, .198, 1.48, .062, .002, 'c_rg', SAN); neons(.9, 2.3)
def bagages():
    w = WB; piece('b_baga', 'c_ch', 'c_bge'); etag((1.05, 1.62, 2.19), 2.72, m='c_chf', e=.03)
    def valise(x, y, z, l, h, p, m, t=0): lz(x-l/2, x+l/2, y-p/2, y+p/2, z, z+h, m, .035); LOIN or ([cube(x+s*l*.28-.014, x+s*l*.28+.014, y-p/2-.004, y+p/2+.004, z-.001, z+h+.004, 'c_cuin') for s in S2], [cube(x+s*l*.28-.02, x+s*l*.28+.02, y-p/2-.012, y-p/2, z+h*.62, z+h*.72, 'c_lai') for s in S2], [boule(x+a*l*.47, y-p/2+.012, z+h*(.06 if b < 0 else .94), .022, 'c_lai', nu=6, nv=4) for a in S2 for b in S2]); lisr([(x-.06, y, z+h), (x-.055, y, z+h+.045), (x+.055, y, z+h+.045), (x+.06, y, z+h)], .010, 'c_cuin', 5, 3)
    def sac(x, y, z, l, h, m): nappe([[(x+l/2*(1-.25*t)*math.cos(a), y+l*.18*math.sin(a), z+h*t) for a in np.linspace(0, 2*pi, F_(17, 9))] for t in (0, .15, .8, 1)], m, L=9); lisr([(x-l*.25, y-.02, z+h*.95), (x-l*.2, y-.02, z+h*1.45), (x+l*.2, y-.02, z+h*1.45), (x+l*.25, y-.02, z+h*.95)], .010, m, 5, 4); LOIN or lz(x-.03, x+.03, y-l*.19, y-l*.17, z+h*.45, z+h*.62, 'c_lai', .004)
    C_ = ('c_cui', 'c_buf', 'c_rgf', 'c_cuin', 'c_vtf', 'c_cr')
    for j, z in enumerate((.10, 1.05, 1.62, 2.19)): [(valise(x, 2.95, z, .46, .34, .20, C_[(i+j*2) % 6]) if (i+j) % 2 == 0 else sac(x, 2.95, z, .36, .26, C_[(i+j*2+1) % 6])) for i, x in enumerate((-.56, 0, .56))]
    comptoir(-w+.03, w-.42, 1.8, 2.15, .92, 'c_ch', 'c_chf'); caisse(-.5, 1.98, .96); sac(.10, 1.95, .96, .30, .22, 'c_rgf'); lz(-w, w, .12, .85, .1, .54, 'c_chf', .01)
    valise(-.52, .62, .54, .52, .38, .20, 'c_cui'); valise(-.52, .62, .925, .42, .28, .17, 'c_rgf'); valise(.02, .66, .54, .40, .30, .17, 'c_buf'); sac(.02, .64, .845, .30, .22, 'c_cr'); sac(.55, .60, .54, .42, .32, 'c_cuin'); [sac(x, .28, .54, .22, .16, m) for x, m in ((-.66, 'c_rg'), (-.30, 'c_vtf'), (.10, 'c_cui'), (.42, 'c_nr'), (.72, 'c_bge'))]
    tube([(-w, .55, 2.66), (w, .55, 2.66)], .014, 'c_lai', 5, L=9); [(sac(x, .55, 2.12, .24, .24, C_[(i*2+1) % 6]), tube([(x-.05, .53, 2.47), (x, .55, 2.66), (x+.05, .53, 2.47)], .006, 'c_cuin', 3, L=9)) for i, x in enumerate((-.62, -.21, .21, .62))]
    for i in range(3): x = .72-.07*i; tube([(x, 1.2, .1), (x, 1.2, .82)], [.012, .035], ('c_nr', 'c_rgf', 'c_buf')[i], 7, L=9); lisr([(x, 1.2, .82), (x, 1.2, .95), (x+.05, 1.2, .97), (x+.06, 1.2, .90)], .010, 'c_ch', 5, 3)
    globe(0, 1.4, 2.8)
# ------------------------------------------------------------------ les enseignes en drapeau (accrochées au mur à x = 0, y = 0 ; elles avancent vers la rue, -y ; l'axe à z = 0)
def enseignes():
    def potence(l=.75, z=.34): tube([(0, 0, z), (0, -l, z)], .016, 'c_nr', 6, L=9); lz(-.05, .05, -.02, .02, z-.16, z+.10, 'c_nr', .006); LOIN or lisr([(0, -.02, z-.14), (0, -.20, z-.12), (0, -.34, z-.02)], .010, 'c_nr', 5, 4); [tube([(0, -y, z), (0, -y, z-.10)], .007, 'c_nr', 4, L=9) for y in (l*.45, l*.92)]
    def yz(f):   # un motif dessiné de face, mis dans le plan de la rue (vu des deux côtés)
        with G.at(0, -.50, 0, rz=pi/2): f()
    CR = lambda e, r=.30, q=.105: [(-q-e, -r-e), (q+e, -r-e), (q+e, -q-e), (r+e, -q-e), (r+e, q+e), (q+e, q+e), (q+e, r+e), (-q-e, r+e), (-q-e, q+e), (-r-e, q+e), (-r-e, -q-e), (-q-e, -q-e)]
    G.objet(N('en_phar')); tube([(0, 0, .0), (0, -.20, .0)], .03, 'c_ac', 6, L=9); lz(-.06, .06, -.03, .02, -.14, .14, 'c_ac', .006)
    def croix():
        P = CR(.03); n = len(P); G.add([(x, -.07, z) for x, z in P]+[(x, .07, z) for x, z in P], [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)])], 'c_vtf', L=9)
        for s in S2: Q = [(x, s*.068, z) for x, z in P]; o = [0, 1, 2, 11], [10, 3, 4, 9], [8, 5, 6, 7]; [G.add([Q[i] for i in f], [np.array([[0, 1, 2, 3] if s < 0 else [3, 2, 1, 0]])], 'c_vtf', L=9) for f in o]
    yz(croix); G.objet(N('lum_phar'))
    def tubes():
        for s in S2: [tube([(x, s*.082, z) for x, z in CR(e)+CR(e)[:1]], .012, 'c_vic', F_(5, 3), L=9) for e in (0., -.055)]
    yz(tubes)
    G.objet(N('en_bouch')); potence(.62, .36)
    def boeuf(): boule(0, 0, .02, .15, 'c_or', (.78, .62, 1.25), F_(16, 9), F_(11, 7)); boule(0, 0, -.15, .10, 'c_or', (.95, .8, .8), F_(12, 8), 7); [(lisr([(s*.08, 0, .14), (s*.20, 0, .17), (s*.25, 0, .27), (s*.20, 0, .34)], [.035, .032, .022, .006], 'c_or', F_(7, 4), 4), boule(s*.17, 0, .07, .06, 'c_or', (1.3, .5, .7), 8, 6)) for s in S2]; LOIN or [boule(s*.05, q*.085, -.15, .016, 'c_nr', nu=6, nv=4) for s in S2 for q in S2]
    with G.at(0, -.28, 0): boeuf()
    G.objet(N('en_cord')); potence()
    def cle(): tube([(.13*math.cos(a), 0, .13+.11*math.sin(a)) for a in np.linspace(0, 2*pi, F_(19, 9))], .030, 'c_or', F_(8, 5), L=9); tube([(0, 0, .02), (0, 0, -.42)], .028, 'c_or', F_(8, 5), L=9); [lz(.02, .14, -.02, .02, z, z+.06, 'c_or', .006) for z in (-.40, -.28)]
    yz(cle)
    G.objet(N('en_opti')); potence()
    def lun(): [(tube([(s*.17+.14*math.cos(a), 0, .05+.12*math.sin(a)) for a in np.linspace(0, 2*pi, F_(19, 9))], .022, 'c_nr', F_(7, 4), L=9), roue(s*.17, .004, .05, [(.13, -.004), (.13, .004), (0, .004)], 'c_bc', 16), roue(s*.17, .0, .05, [(0, -.004), (.13, -.004)], 'c_bc', 16)) for s in S2]; tube([(-.04, 0, .09), (.04, 0, .09)], .018, 'c_nr', 5, L=9)
    yz(lun)
    G.objet(N('en_horl')); tube([(0, 0, 0), (0, -.26, 0)], .022, 'c_nr', 6, L=9); lz(-.06, .06, -.02, .02, -.14, .14, 'c_nr', .006)
    def hor():
        for s in S2:
            with G.at(0, 0, 0, rz=0 if s < 0 else pi): roue(0, -.05, 0, [(.27, -.05), (.28, .02), (.25, .03), (.235, .01)], 'c_nr', 28); disq(0, -.062, 0, .237, 'c_bl', 28); [cube(.20*math.sin(a)-.008, .20*math.sin(a)+.008, -.066, -.063, .20*math.cos(a)-.022, .20*math.cos(a)+.022, 'c_nr') for a in np.arange(12)*pi/6]; tube([(0, -.068, 0), (.10*math.sin(5.3), -.068, .10*math.cos(5.3))], .009, 'c_nr', 3, L=9); tube([(0, -.068, 0), (.17*math.sin(1.05), -.068, .17*math.cos(1.05))], .007, 'c_nr', 3, L=9)
    yz(hor)
    G.objet(N('en_coif')); lz(-.05, .05, -.05, .0, -.34, .34, 'c_chr', .01); lathe(0, -.14, -.36, [(.0, 0), (.05, .01), (.085, .05), (.085, .09)], 'c_chr', F_(14, 8), L=9); lathe(0, -.14, .28, [(.085, 0), (.085, .04), (.05, .08), (0, .11)], 'c_chr', F_(14, 8), L=9); K = F_(15, 7); lathe(0, -.14, -.27, [(.07, 0), (.07, .55)], 'c_bl', F_(16, 8), L=9)
    for k, m in ((0, 'c_rg'), (1, 'c_bu'), (2, 'c_rg'), (3, 'c_bu')): nappe([[(.0725*math.cos(t*4.6+k*pi/2+q), -.14+.0725*math.sin(t*4.6+k*pi/2+q), -.27+.55*t) for q in (0, .30, .6)] for t in np.linspace(0, 1, K)], m, double=True, L=9)
    [tube([(0, 0, z), (0, -.12, z)], .014, 'c_chr', 5, L=9) for z in (-.32, .32)]
    G.objet(N('en_quin')); potence()
    def outils(): [(tube([(-s*.20, .015*s, -.20), (s*.16, .015*s, .20)], .022, 'c_or', 6, L=9)) for s in S2]; lz(.08, .26, -.04, .04, .16, .25, 'c_or', .01); tube([(-.16+.07*math.cos(a), -.015, .25+.07*math.sin(a)) for a in np.linspace(-.3, 4.4, F_(12, 6))], .026, 'c_or', 5, L=9)
    yz(outils)
    G.objet(N('en_vins')); potence()
    def raisin(): [boule((i-(5-j)/2+.5)*.078, .02*((i+j) % 2), .14-j*.085, .046, 'c_or', nu=F_(9, 6), nv=F_(7, 4)) for j in range(5) for i in range(5-j)]; [boule(s*.11, 0, .24, .08, 'c_vtf', (1.2, .25, .7), 8, 5) for s in S2]
    yz(raisin)
    G.objet(N('en_pain')); potence()
    def epi_(): tube([(0, 0, -.34), (0, 0, .22)], .014, 'c_or', 5, L=9); [boule(s*.062, 0, .20-.075*k, .055, 'c_or', (.65, .6, 1.1), F_(8, 6), 6) for k in range(5) for s in S2]; boule(0, 0, .27, .05, 'c_or', (.7, .6, 1.3), 8, 6); [lisr([(s*.0, 0, -.12), (s*.12, 0, -.05), (s*.20, 0, -.16)], [.01, .024, .004], 'c_or', 4, 3) for s in S2]
    yz(epi_)
    G.objet(N('en_from')); potence()
    def fro(): A = np.linspace(.35, 5.4, F_(18, 9)); P = [(0, 0)]+[(.24*math.cos(a), .24*math.sin(a)) for a in A]; n = len(P); G.add([(x, -.05, z) for x, z in P]+[(x, .05, z) for x, z in P], [np.array([[i, (i+1) % n, n+(i+1) % n, n+i] for i in range(n)])], 'c_fr2', L=9); [G.add([(0, s*.05, 0), (P[i][0], s*.05, P[i][1]), (P[i+1][0], s*.05, P[i+1][1])], [np.array([[0, 1, 2] if s < 0 else [2, 1, 0]])], 'c_fr', L=9) for i in range(1, n-1) for s in S2]; [disq(x, s*.052, z, r, 'c_fr2', 10) for x, z, r in ((-.10, .08, .035), (-.02, -.13, .028), (.04, .15, .03)) for s in (-1,)]
    yz(fro)
# ------------------------------------------------------------------ l'école : la porte de pierre à fronton, le mur aux hautes fenêtres grillagées, la grille
def ecole():
    P = 2.625/2; H = 4.4
    def mur(ouv):   # la travée de pierre, à refends, autour de son ouverture [demi-largeur, bas, haut]
        a, z0, z1 = ouv; R = .06; k = 7 if not LOIN else 3
        for (x0, x1, b, t) in ((-P, -a, .0, H), (a, P, .0, H), (-a, a, z1, H), (-a, a, 0, z0)):
            if x1-x0 < .01 or t-b < .01: continue
            n = max(1, round((t-b)/(H/k))); [lz(x0, x1, -.10, .05, b+(t-b)*i/n+(.008 if i else 0), b+(t-b)*(i+1)/n-.008, 'c_pi', .010, L=2) for i in range(n)]; cube(x0, x1, -.085, .0, b, t, 'c_pi')
        for x in S2: nappe([[(x*a, y, z) for y in (-.10, .32)] for z in (z0, z1)], 'c_pi', vers=(-x, 0, 0), L=2)
        nappe([[(x, y, z1) for y in (-.10, .32)] for x in (-a, a)], 'c_pi', vers=(0, 0, -1), L=2)
    for cote in (0, 1):   # la porte (la grande, et celle au nom du côté)
        if cote: continue
        G.objet(N('ec_porte')); mur((.92, 0, 3.05)); cube(-.92, .92, .30, .31, 0, 3.05, 'c_nr')
        for s in S2: lz(*sorted((s*.92, s*1.16)), -.20, -.08, 0, 3.05, 'c_pi2', .015, L=2); lz(*sorted((s*.90, s*1.20)), -.24, -.08, 0, .30, 'c_pi2', .02, L=2); lz(*sorted((s*.90, s*1.20)), -.24, -.08, 2.94, 3.10, 'c_pi2', .02, L=2); LOIN or lisr([(s*1.04, -.22, 3.06), (s*1.04, -.34, 3.14), (s*1.04, -.40, 3.30), (s*1.04, -.30, 3.36)], [.05, .06, .05, .03], 'c_pi2', 6, 4)
        lz(-1.26, 1.26, -.16, -.08, 3.05, 3.62, 'c_pi2', .02, L=2); lz(-1.32, 1.32, -.42, -.08, 3.62, 3.76, 'c_pi2', .03, L=2); lz(-1.28, 1.28, -.34, -.08, 3.56, 3.64, 'c_pi2', .02, L=2)
        G.add([(-1.28, -.36, 3.76), (1.28, -.36, 3.76), (0, -.36, 4.28), (-1.28, -.05, 3.76), (1.28, -.05, 3.76), (0, -.05, 4.28)], [np.array([[0, 1, 2]]), np.array([[1, 4, 5, 2], [3, 0, 2, 5]])], 'c_pi2', L=2)
        LOIN or (lisr([(-1.14, -.40, 3.80), (0, -.40, 4.24), (1.14, -.40, 3.80)], .022, 'c_pi2', 4, 1), boule(0, -.36, 3.95, .11, 'c_pi2', (1, .35, 1), 14, 8), [lisr([(s*.10, -.38, 3.86), (s*.26, -.39, 3.86), (s*.36, -.38, 3.95)], [.02, .035, .008], 'c_vt' if False else 'c_pi2', 5, 4) for s in S2]); LOIN or lettres('RF', 0, -.40, 3.915, .085, .01, 'c_pi', SER)
        lettres('LIBERTÉ · ÉGALITÉ · FRATERNITÉ', 0, -.162, 3.10, .075, .012, 'c_gr', SER)
        for s in S2:   # les deux vantaux de bois peint, leurs panneaux, l'imposte vitrée
            x0, x1 = sorted((s*.01, s*.90)); lz(x0, x1, .14, .20, .02, 2.42, 'c_por', .008); xm = (x0+x1)/2
            for z0, z1 in ((.18, .92), (1.06, 2.28)): lz(xm-.32, xm+.32, .115, .14, z0, z1, 'c_por2', .012); lz(xm-.25, xm+.25, .095, .12, z0+.07, z1-.07, 'c_por', .015)
            lathe(s*.11, .10, 1.05, [(.03, 0), (.04, .02), (.02, .05)], 'c_lai', 10, L=9) if LOIN else (roue(s*.12, .10, 1.10, [(.035, 0), (.045, .02), (.03, .05), (0, .055)], 'c_lai', 12), lz(xm-.30, xm+.30, .108, .116, .06, .16, 'c_lai', .003))
        lz(-.90, .90, .12, .20, 2.42, 2.52, 'c_por2', .01); [lz(x-.02, x+.02, .13, .18, 2.52, 3.03, 'c_por', .005) for x in (-.88, -.45, 0, .45, .88)]; cube(-.90, .90, .17, .175, 2.52, 3.03, 'c_eau'); lz(-1.0, 1.0, -.30, .32, .0, .035, 'c_pi2', .01, L=2)
        if not LOIN: lz(1.18-.0, 1.18+.0+.001, 0, 0, 0, 0, 'c_nr') if False else None
    G.objet(N('ec_fen')); mur((.72, 1.25, 3.35)); lz(-.88, .88, -.20, .06, 1.13, 1.25, 'c_pi2', .02, L=2); lz(-.86, .86, -.15, -.08, 3.35, 3.55, 'c_pi2', .02, L=2); lz(-.92, .92, -.24, -.08, 3.55, 3.63, 'c_pi2', .02, L=2)
    [lz(*q, .16, .22, *r, 'c_bl', .006) for q, r in (((-.72, -.65), (1.25, 3.35)), ((.65, .72), (1.25, 3.35)), ((-.035, .035), (1.25, 3.35)), ((-.65, .65), (1.25, 1.33)), ((-.65, .65), (3.28, 3.35)), ((-.65, .65), (2.62, 2.68)), ((-.65, .65), (1.95, 1.985)))]
    [tube([(x, -.02, 1.27), (x, -.02, 2.60)], .010, 'c_gr', 4, L=9) for x in np.linspace(-.63, .63, F_(12, 6))]; [tube([(-.70, -.02, z), (.70, -.02, z)], .012, 'c_gr', 4, L=9) for z in (1.42, 2.02, 2.55)]
    G.objet(N('i_ecf')); cube(-.70, .70, .24, .245, 1.25, 3.35, 'c_fr3')   # derrière les carreaux : la classe, les dessins d'enfants scotchés, les découpages
    for i, (x, z, m, t) in enumerate(((-.50, 1.45, 'c_jn', 0), (-.20, 1.52, 'c_bc', 1), (.20, 1.42, 'c_rs', 2), (.50, 1.50, 'c_vt', 0), (-.45, 2.10, 'c_bl', 1), (.45, 2.12, 'c_bl', 2))):
        plan(x-.13, x+.13, .232, z, z+.34, 'c_bl' if m != 'c_bl' else 'c_jn')
        if LOIN: plan(x-.09, x+.09, .230, z+.08, z+.26, m); continue
        if t == 0: plan(x-.07, x+.07, .230, z+.04, z+.17, 'c_rg'); G.add([(x-.09, .230, z+.17), (x+.09, .230, z+.17), (x, .230, z+.27)], [np.array([[0, 1, 2]])], 'c_bu', L=9); disq(x+.09, .230, z+.29, .025, 'c_jn', 10)
        elif t == 1: disq(x, .230, z+.20, .055, 'c_jn', 12); [plan(x-.006+.085*math.cos(a), x+.006+.085*math.cos(a), .230, z+.19+.085*math.sin(a), z+.21+.085*math.sin(a), 'c_or2') for a in np.linspace(0, 6.28, 9)[:-1]]; plan(x-.11, x+.11, .230, z+.03, z+.08, 'c_vt')
        else: [disq(x+.035*math.cos(a), .230, z+.20+.035*math.sin(a), .028, 'c_rg' if i % 2 else 'c_vio', 8) for a in np.linspace(0, 6.28, 7)[:-1]]; disq(x, .228, z+.20, .02, 'c_jn', 8); plan(x-.006, x+.006, .230, z+.03, z+.16, 'c_vt')
    LOIN or [G.add([(x-.05, .20, 3.25), (x+.05, .20, 3.25), (x, .20, 3.13)], [np.array([[0, 2, 1]])], co(i), L=9) for i, x in enumerate(np.linspace(-.55, .55, 8))]
    G.objet(N('i_ecl')); cube(-.70, .70, .24, .245, 1.25, 3.35, 'c_fr3'); plan(-.62, .62, .232, 1.36, 2.16, 'c_vtf'); LOIN or ([plan(x0, x1, .230, z, z+.018, 'c_bl') for x0, x1, z in ((-.52, -.05, 2.02), (-.52, -.15, 1.92), (-.52, .02, 1.82), (.12, .50, 1.60), (.12, .40, 1.50))], tube([(.30+.13*math.cos(t), .229, 1.90+.13*math.sin(t)) for t in np.linspace(0, 2*pi, 17)], .006, 'c_bl', 4, L=9), plan(.17, .43, .228, 1.896, 1.904, 'c_bl'))   # au lycée : le tableau vert, la leçon à la craie
    nappe([[(-.62+.40*u, .222+.012*math.sin(u*25), z) for u in np.linspace(0, 1, F_(13, 5))] for z in (1.95, 3.30)], 'c_bge', double=True, L=9)
    G.objet(N('ec_drap'))   # le drapeau, sur sa hampe, dans l'écusson RF
    lathe(0, -.06, -.16, [(0, 0), (.10, .02), (.16, .12), (.16, .28), (.12, .34), (0, .35)], 'c_or' if False else 'c_buf', F_(14, 8), L=9)
    for q, m in ((-.05, 'c_bu'), (0, 'c_bl'), (.05, 'c_rg')): lz(q-.025, q+.025, -.235, -.20, -.02, .10, m, .002)
    for s in S2:
        d = np.array((s*.55, -.75, 1.05)); tube([(0, -.15, .05), tuple(np.array((0, -.15, .05))+d)], .016, 'c_ch', F_(7, 4), L=9); e = np.array((0, -.15, .05))+d; boule(*e, .03, 'c_or', (1, 1, 1.6), 8, 6); n = F_(9, 4)
        for k, m in enumerate(('c_bu', 'c_bl', 'c_rg')): nappe([[tuple(np.array((0, -.15, .05))+d*(.95-.55*v)+np.array((s*(.17*(k+u)*.75), .03*math.sin((k+u)*4+v*3), -.17*(k+u)*.95))) for v in np.linspace(0, 1, n)] for u in np.linspace(0, 1, F_(5, 3))], m, double=True, L=9)
    G.objet(N('ec_plq')); lz(-1.16, 1.16, -.02, .0, -.17, .17, 'c_buf', .008); [cube(*q, -.026, -.02, *r, 'c_bl') for q, r in (((-1.13, 1.13), (.135, .145)), ((-1.13, 1.13), (-.145, -.135)), ((-1.13, -1.12), (-.14, .14)), ((1.12, 1.13), (-.14, .14)))]
def rue_ecole():   # devant l'école : la barrière de trottoir à croix de Saint-André, le panneau des enfants, le banc de pierre n'y est pas
    G.objet(N('ec_bar')); [tube([(s*.72, 0, 0), (s*.72, 0, 1.0)], .024, 'c_vb', F_(8, 5), L=9) for s in S2]; [boule(s*.72, 0, 1.03, .036, 'c_vb', nu=8, nv=6) for s in S2]; [tube([(-.72, 0, z), (.72, 0, z)], .018, 'c_vb', F_(7, 4), L=9) for z in (.18, .92)]; tube([(0, 0, .18), (0, 0, .92)], .014, 'c_vb', 5, L=9)
    [tube([(a, 0, .18), (b, 0, .92)], .012, 'c_vb', 5, L=9) for x in (-.72, 0) for a, b in ((x, x+.72), (x+.72, x))]; LOIN or [tube([(x+.055*math.cos(t), 0, .55+.055*math.sin(t)) for t in np.linspace(0, 2*pi, 13)], .010, 'c_vb', 5, L=9) for x in (-.36, .36)]
    G.objet(N('ec_pan')); tube([(0, 0, 0), (0, 0, 2.75)], .03, 'c_ac', F_(9, 6), L=9); T3 = lambda r, z0: [(-r, z0), (r, z0), (0, z0+r*1.732)]
    for r, z, y, m in ((.36, 2.06, -.034, 'c_bl'), (.345, 2.069, -.037, 'c_rg'), (.255, 2.12, -.040, 'c_bl')): G.add([(x, y, h) for x, h in T3(r, z)], [np.array([[0, 1, 2]])], m, L=9)
    G.add([(x, -.030, h) for x, h in T3(.36, 2.06)], [np.array([[0, 2, 1]])], 'c_ac', L=9)
    for x, e in ((-.055, 1.), (.065, .82)): z = 2.145; disq(x, -.043, z+.155*e, .024*e, 'c_nr', 10); G.add([(x-.03*e, -.043, z+.055*e), (x+.03*e, -.043, z+.055*e), (x+.018*e, -.043, z+.13*e), (x-.018*e, -.043, z+.13*e)], [np.array([[0, 1, 2, 3]])], 'c_nr', L=9); [G.add([(x+q*.008*e-.007, -.043, z+.06*e), (x+q*.008*e+.007, -.043, z+.06*e), (x+q*.032*e+.007, -.043, z), (x+q*.032*e-.007, -.043, z)], [np.array([[3, 2, 1, 0]])], 'c_nr', L=9) for q in S2]
    plan(-.30, .30, -.034, 1.84, 2.0, 'c_bl'); LOIN or lettres('ÉCOLE', 0, -.036, 1.885, .075, .002, 'c_nr', SAN)
METIERS = (pharmacie, boucherie, coiffeur, quincaillerie, pressing, laverie, fromagerie, caviste, cordonnerie, opticien, jouets, horlogerie, televisions, presse, agence, tissus, luminaires, cristaux, charcuterie, photo, bagages, enseignes, ecole, rue_ecole)
def tout(loin):
    global LOIN, R_, NR, g_
    LOIN = loin; sculpt.FIN = .5 if (loin or MOB) else 1.; R_ = np.random.default_rng(5)
    for i, f in enumerate(METIERS):
        if os.environ.get('QUE') and f.__name__ not in os.environ['QUE'].split(','): continue
        g_ = np.random.default_rng(100+i); f()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U] if 'MAT' in globals() else None
if __name__ == '__main__': finition('commerces', sols={n: None for n in G.objs if not n.startswith('b_')}, vu=('lum_phar', 'i_ecf', 'i_ecl'), r_l=.05, clair=.18)

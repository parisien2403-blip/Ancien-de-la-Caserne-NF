# (10.565) Le lycée Lamartine, l'intérieur, d'après photos et vue aérienne : le passage du portail, la véranda, la cour pavée, l'escalier de pierre, le jardin, la grande cour et le long bâtiment de briques, le bâtiment vert
#   python lamartine.py <dossier> [échantillons] [leger|compte|apercu]     Repère : x le long de la rue, y vers le fond (= -z du jeu), z en haut ; la cour basse à 0, la grande cour à 2,4 m
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); exec(open(_d+'/lamartine_f.py').read().split("\ndef tout(loin)")[0])
for n, c, k in (('bqr', '#ffffff', dict(tex='brique', ech=1.05)), ('bqs', '#e9c9bb', dict(tex='brique', ech=1.05)), ('pie', '#efe4cb', dict(tex='taille', ech=2.4)), ('pie2', '#dccdae', dict(tex='taille', ech=1.8)), ('meu', '#b8a88c', dict(tex='taille', ech=1.4)), ('vfe', '#dcdcd2', {}), ('vfe2', '#b9b9ae', {}), ('tea', '#1f6f6c', {}), ('tea2', '#2f8a84', {}), ('ora', '#c4513a', {}), ('lie1', '#3f6b2c', {}), ('lie2', '#557f35', {}), ('lie3', '#2f5424', {}), ('lie4', '#6d9440', {}), ('tro', '#5a4a3a', {}), ('bcr', '#cfc8b8', dict(tex='taille', ech=2.4)), ('bcr2', '#a9a293', dict(tex='taille', ech=2.)), ('boi', '#8a5a34', {}), ('boi2', '#6b4425', {}), ('pal', '#7f9a3a', {}), ('pal2', '#a8b445', {}), ('pal3', '#c9b84a', {}), ('ter', '#b5613c', {}), ('rou', '#a5302a', {}), ('zin', '#9aa1a5', dict(refl=.2, rough=.5)), ('ard', '#565d68', {}), ('car1', '#cfc3a6', {}), ('car2', '#7c5746', {}), ('fle1', '#d8465a', {}), ('fle2', '#f0c040', {}), ('fle3', '#f4eee4', {}), ('net', '#f2efe6', {}), ('mar', '#f3efe6', {}), ('gri', '#7c7f80', {}), ('lam_', '#ffeec6', {})): mat(n, c, **k)
H2 = 2.4
def ouv_arc(x0, x1, z0, z1, O, m, y=0, p=.30, jm='pie2', st='pie', fl=.18):   # un pan de briques percé de baies à arc surbaissé, harpées de pierre ; O : (centre, largeur, bas, haut)
    mur(x0, x1, z0, z1, [(c-w/2, c+w/2, q, r+fl) for c, w, q, r in O], m, y, p, emb=st)
    for c, w, q, r in O:
        n = F3(9, 7, 5); T = np.linspace(-1, 1, n); f = lambda t, e=0: (c+(w/2+e)*t, r+fl*(1-t*t)+e)
        for i in range(n-1):
            (a0, b0), (a1, b1) = f(T[i]), f(T[i+1]); G.add([(a0, y+.004, b0), (a1, y+.004, b1), (a1, y+.004, r+fl+.004), (a0, y+.004, r+fl+.004)], [np.array([[0, 1, 2, 3]])], st, L=9); G.add([(a0, y+p, b0), (a1, y+p, b1), (a1, y, b1), (a0, y, b0)], [np.array([[0, 1, 2, 3]])], st, L=9)
            (a2, b2), (a3, b3) = f(T[i+1], .20), f(T[i], .20); G.add([(a0, y-.035, b0), (a1, y-.035, b1), (a2, y-.035, b2), (a3, y-.035, b3)], [np.array([[0, 1, 2, 3]])], st if (i % 2 or LOIN) else 'bqs', L=9); G.add([(a3, y-.035, b3), (a2, y-.035, b2), (a2, y, b2), (a3, y, b3)], [np.array([[0, 1, 2, 3]])], st, L=9)
        bt(c-.09, c+.09, y-.07, y, r+fl-.02, r+fl+.26, st)
        for s in S2:   # les harpes : longue, courte
            for k, z in enumerate(np.arange(q, r-.02, .30)): h_ = min(.30, r-z); w_ = .30 if k % 2 == 0 else .16; panneau_(*sorted((c+s*w/2, c+s*(w/2+w_))), z, z+h_-.012, y-.022, st, .6); LOIN or G.add([(c+s*(w/2+w_), y-.022, z), (c+s*(w/2+w_), y, z), (c+s*(w/2+w_), y, z+h_-.012), (c+s*(w/2+w_), y-.022, z+h_-.012)], [np.array([[0, 1, 2, 3]] if s > 0 else [[3, 2, 1, 0]])], st, L=9)
        bt(c-w/2-.14, c+w/2+.14, y-.10, y+p, q-.12, q, st)
def fen(c, w, q, r, y, fl=.18, imp=True, rid=1):   # la croisée blanche dans sa baie, l'imposte cintrée
    panneau_(c-w/2, c+w/2, q, r+fl, y+.06, 'lvi'); [bt(x-.035, x+.035, y, y+.06, q, r+(fl if abs(x-c) < .1 else .02), 'lbl') for x in (c-w/2+.035, c, c+w/2-.035)]; [bt(c-w/2, c+w/2, y-.004, y+.05, z, z+.06, 'lbl') for z in (q, r-.06)+((q+(r-q)*.70,) if imp else ())]
    if not LOIN: [bt(c-w/2, c+w/2, y+.02, y+.05, z, z+.028, 'lbl') for z in (q+(r-q)*.24, q+(r-q)*.47)]; tube([(c+w/2*t, y+.02, r+fl*(1-t*t)-.02) for t in np.linspace(-1, 1, 7)], .03, 'lbl', 4, L=9)
    if rid: [panneau_(*sorted((c+s*w*.10, c+s*w*.46)), q+.05, q+(r-q)*(.66 if rid == 1 else .34), y+.052, 'lri', .6) for s in S2]
def arriere():   # le dos de l'hôtel, blanc, ses persiennes et ses lucarnes (il regarde la cour)
    with G.at(0, 6.5, 0, rz=pi):
        a, b = -10.4, 10.2; w = 1.08; X = [8.6, 6.0, 3.4, .75, -2.0, -4.7, -7.4]; O = [(x-w/2, x+w/2, 3.98, 6.65) for x in X]
        GF = [(-2.65-1.35, -2.65+1.35, 0, 3.0), (3.0, 4.0, 0, 2.6), (5.5, 6.5, .9, 2.7), (8.1, 9.1, .9, 2.7), (-6.3, -5.2, .9, 2.7), (-8.9, -7.9, 0, 2.6)]
        mur(a, b, 0, ZB, GF, 'lcr', ja=.46, emb='lcr2'); mur(a, b, ZB, ZE, O, 'lcr', ja=.46, emb='lcr2'); bande(a, b, [(0, 3.42), (.05, 3.46), (.05, 3.56), (.12, 3.62), (.15, 3.75), (0, 3.80)], 'lcr2'); bande(a, b, [(0, ZE-.22), (.05, ZE-.18), (.16, ZE+.02), (.26, ZE+.14), (.26, ZE+.20), (0, ZE+.24)], 'lcr2'); tube([(a, -.30, ZE+.27), (b, -.30, ZE+.27)], .085, 'lzi', 8, L=9); 
        for p, q in ((-10.4, -8.9), (-7.9, -4.0), (-1.3, 3.0), (4.0, 10.2)): bt(p, q, -.03, 0, 0, .5, 'lpl')
        for p, q, r, s_ in GF[2:5]: croisee((p+q)/2, r, q-p, s_-r, .22)
        for (p, q, r, s_), m in ((GF[1], 'lvo2'), (GF[5], 'rou')): porte_p(p, q, s_, m)
        for i, x in enumerate(X):
            if i in (1, 4, 5): croisee(x, 3.98, w, 2.67, .16, 1.9); [lame_v(x+s*(w*.75+.03), 3.98, w/2, 2.67, -.05) for s in S2]
            else: [lame_v(x+s*w/4, 3.98, w/2-.012, 2.67, .02) for s in S2]
            LOIN or bt(x-w/2-.05, x+w/2+.05, -.05, .02, 3.93, 3.98, 'lcr2')
        for x in (-9.3, 2.1): tube([(x, -.11, 0), (x, -.11, ZE)], .07, 'ltu', 9, L=9)
        y0, y1, z0 = .02, 1.15, ZE+.24; P = ((y0, z0), (y0+.55, z0+1.55), (y1, ZT)); nappe([[(x, y, z) for x in np.linspace(a, b, 13)] for y, z in P], 'lar', vers=(0, -1, .4), L=9); nappe([[(x, y, z) for x in np.linspace(a, b, 7)] for y, z in ((y1, ZT), (3.2, ZT+.75))], 'lzi', vers=(0, .1, 1), L=9)
        for k, t in enumerate(np.arange(.06, .97, .10 if not MOB else .2)):
            z = z0+(ZT-z0)*t; y = float(np.interp(z, (z0, z0+1.55, ZT), (y0, y0+.55, y1))); LOIN or nappe([[(x, y+e, z+f) for x in (a, b)] for e, f in ((-.012, 0), (-.006, .016))], 'lar2', vers=(0, -1, .3), L=9)
        for i, x in enumerate(X): lucarne(x, i in (0, 3, 6))
        for x in (-6.0, 5): bt(x-.75, x+.75, 2.6, 3.2, ZT+.2, ZT+1.9, 'lcr2'); [lathe(x-.55+k*.36, 2.9, ZT+1.9, [(.11, 0), (.09, .40), (.12, .42), (0, .42)], 'arb2', 9, L=9) for k in range(4)]
def lucarne(x, ferme):
    w, q, h, yf = .82, ZE+.62, 1.45, .02; n = F3(11, 7, 5); T = np.linspace(0, pi, n); ar = [(x-(w/2+.12)*math.cos(t), q+h+.26*math.sin(t)) for t in T]; C = [(x-w/2-.12, q-.12)]+ar+[(x+w/2+.12, q-.12)]
    nappe([[(u, y, v) for u, v in C] for y in (yf, 1.35)], 'lzi', double=True, L=9); G.add([(u, yf, v) for u, v in C], [np.arange(len(C))[None][:, ::-1]], 'lbl', L=9)
    nappe([[(x+(u-x)*e, y, q+h-.02+(v-q-h)*e+(.05 if e > 1 else 0)) for u, v in ar] for e, y in ((.86, yf-.02), (.90, yf-.08), (1.12, yf-.10), (1.12, yf+.1))], 'lbl', double=True, L=9); bt(x-w/2-.18, x+w/2+.18, -.12, .1, q-.16, q-.08, 'lbl')
    if ferme: [lame_v(x+s*w/4, q, w/2-.01, h-.04, yf-.05) for s in S2]
    else: croisee(x, q, w, h-.04, yf-.05); [lame_v(x+s*(w*.75+.02), q, w/2, h-.04, yf-.09) for s in S2]
def passage():   # sous le porche : les murs, le plafond à caissons, les vantaux vus de dedans, les boîtes aux lettres, l'horloge de la loge
    a, b = PO-1.42, PO+1.42
    for s, x in ((1, a), (-1, b)):
        G.add([(x, y, z) for y, z in ((.3, 0), (6.5, 0), (6.5, 3.05), (.3, 3.05))], [np.array([[0, 1, 2, 3]] if s > 0 else [[3, 2, 1, 0]])], 'lcr', L=.6); bt(*sorted((x, x+s*.04)), .3, 6.5, 0, .9, 'lcr2'); bt(*sorted((x, x+s*.07)), .3, 6.5, .9, .97, 'lcr2'); bt(*sorted((x, x+s*.05)), .3, 6.5, 0, .14, 'lpl'); bt(*sorted((x, x+s*.10)), .3, 6.5, 2.93, 3.05, 'lcr2')
    G.add([(a, .3, 3.05), (b, .3, 3.05), (b, 6.6, 3.05), (a, 6.6, 3.05)], [np.array([[3, 2, 1, 0]])], 'lbl', L=.6); G.add([(a, .2, .004), (b, .2, .004), (b, 6.5, .004), (a, 6.5, .004)], [np.array([[0, 1, 2, 3]])], 'car1', L=.6)
    if not LOIN: [bt(a+.1+(i+(j % 2)*.5)*.40, a+.1+(i+(j % 2)*.5)*.40+.19, .45+j*.2, .45+j*.2+.19, .003, .006, 'car2') for i in range(7) for j in range(30) if a+.3+(i+(j % 2)*.5)*.40 < b-.05]
    for s in S2:
        c = PO+s*.71; G.add([(c+.70, .38, .03), (c-.70, .38, .03), (c-.70, .38, 3.02), (c+.70, .38, 3.02)], [np.array([[0, 1, 2, 3]])], 'lpv', L=.4); [bt(c-.52, c+.52, .38, .41, z, z+h, 'lpv2') for z, h in ((.22, .72), (1.10, 1.18), (2.40, .4))]; bt(c-.70, c+.70, .38, .43, 1.98, 2.03, 'lfe')
    bt(PO-.05, PO+.05, .38, .44, .03, 3.02, 'lpv2'); bt(a, b, .36, .46, 1.02, 1.08, 'lfe')
    for i in range(3): bt(a+.02, a+.16, 2.0+i*.32, 2.28+i*.32, 1.25, 1.62, 'lpv2'); bt(a+.16, a+.17, 2.06+i*.32, 2.22+i*.32, 1.5, 1.53, 'lor')
    bt(b-.10, b, 1.6, 3.1, 1.0, 2.2, 'lbo'); bt(b-.115, b-.10, 1.68, 3.02, 1.08, 2.12, 'lri'); [bt(b-.12, b-.115, 1.74+i*.32, 2.0+i*.32, 1.2+(i % 2)*.42, 1.52+(i % 2)*.42, ('lbl', 'fle2', 'lbl', 'pal2')[i]) for i in range(4)]
    bt(b-.10, b, 3.6, 4.5, 0, 2.3, 'boi'); [bt(b-.12, b-.10, 3.7, 4.4, z, z+h, 'boi2') for z, h in ((.2, .7), (1.05, 1.1))]; bt(b-.135, b-.09, 3.75, 4.35, 1.95, 2.10, 'lem')
    with G.at(b-.13, 4.05, 0, rz=-pi/2): LOIN or lettres('LOGE', 0, -.012, 1.985, .075, .002, 'lbl', SAN)
VX0, VX1, VY1, VH, VR = 0., 9.9, 13., 2.9, 3.95
def veranda():   # la véranda de fer et de verre, son toit à croupe, ses portes ouvertes
    f = lambda x: x; yb, yr = 6.55, 9.7; mt = 'vfe'
    def pan(p0, p1, n, sauf=None):   # un côté vitré : le soubassement plein, les montants, les traverses
        (x0, y0), (x1, y1) = p0, p1; l = math.hypot(x1-x0, y1-y0)
        with G.at(x0, y0, 0, rz=math.atan2(y1-y0, x1-x0)):
            w = l/n
            [bt(i*w-.035, i*w+.035, -.04, .04, 2.28 if sauf and i in sauf[1:] else 0, VH, mt) for i in range(n+1)]
            for i in range(n):
                if sauf and i in sauf: bt(i*w, (i+1)*w, -.03, .03, 2.28, 2.36, mt); 
                else:
                    bt(i*w+.03, (i+1)*w-.03, -.015, .015, .06, .80, mt); LOIN or [bt(i*w+.12, (i+1)*w-.12, s*.015, s*.027, .16, .70, 'vfe2') for s in S2]; bt(i*w, (i+1)*w, -.035, .035, .78, .86, mt); bt(i*w, (i+1)*w, -.035, .035, 0, .08, mt); [bt(i*w, (i+1)*w, -.014, .014, z, z+.03, mt) for z in (1.32, 1.80, 2.28)]; bt((i+.5)*w-.012, (i+.5)*w+.012, -.014, .014, .86, VH, mt)
                if not LOIN: [tube([(i*w+s_*0+(w if s_ < 0 else 0), 0, 2.42), (i*w+(w if s_ < 0 else 0)+s_*.10, 0, 2.66), (i*w+(w if s_ < 0 else 0)+s_*.34, 0, 2.84)], .012, mt, 4, L=9) for s_ in S2]
            bt(-.05, l+.05, -.06, .06, VH-.08, VH+.04, mt)
    pan((VX0, VY1), (VX1, VY1), 9, (4, 5)); pan((VX0, 6.6), (VX0, VY1), 6)
    # le toit : le faîte, les chevrons, les pannes
    F0, F1 = (VX0+1.6, yr, VR), (VX1-1.6, yr, VR); E = lambda x, y, z, x2, y2, z2, r=.022: tube([(x, y, z), (x2, y2, z2)], r, mt, 4, L=9)
    E(*F0, *F1, .04); [E(*F0, VX0, y, z, .035) for y, z in ((VY1, VH), (yb, 3.35))]; [E(*F1, VX1, y, z, .035) for y, z in ((VY1, VH), (yb, 3.35))]
    n = F3(20, 12, 7)
    for i in range(n+1):
        x = VX0+(VX1-VX0)*i/n; t = min(1, (x-VX0)/1.6, (VX1-x)/1.6); y = VY1+(yr-VY1)*t; z = VH+(VR-VH)*t; E(x, VY1, VH, x, y, z, .016); y = yb+(yr-yb)*t; z = 3.35+(VR-3.35)*t; E(x, yb, 3.35, x, y, z, .016)
    for k in range(1, 4): t = k/4; [E(VX0+1.6*t, ya+(yr-ya)*t, za+(VR-za)*t, VX1-1.6*t, ya+(yr-ya)*t, za+(VR-za)*t, .014) for ya, za in ((VY1, VH), (yb, 3.35))]
    for y in np.linspace(yb, VY1, 8)[1:-1]:
        t = 1-abs(y-yr)/((VY1-yr) if y > yr else (yr-yb)); za = np.interp(y, (yb, VY1), (3.35, VH)); [E(x, y, za, x+s*1.6*t, y, za+(VR-za)*0+ (VR-za)*t, .014) for x, s in ((VX0, 1), (VX1, -1))]
    tube([(VX0-.08, VY1+.10, VH), (VX1, VY1+.10, VH)], .055, 'vfe2', 7, L=9); tube([(VX0-.02, VY1+.10, 0), (VX0-.02, VY1+.10, VH)], .04, 'vfe2', 7, L=9)
    for s, x in ((-1, 4.40), (1, 6.60)):   # les deux vantaux ouverts vers la cour
        with G.at(x, VY1, 0, rz=pi/2-s*.25):
            [bt(u-.03, u+.03, -.025, .025, .03, 2.26, mt) for u in (.03, 1.02)]; [bt(0, 1.05, -.025, .025, z, z+.05, mt) for z in (.03, .84, 2.21)]; bt(.05, 1.0, -.012, .012, .08, .84, mt); LOIN or [bt(0, 1.05, -.012, .012, z, z+.025, mt) for z in (1.3, 1.75)]; LOIN or bt(.51, .54, -.012, .012, .88, 2.2, mt); LOIN or lathe_y0(.95, -.03, 1.05, [(.03, 0), (.03, .02), (0, .03)], 'lor')
    # le sol de grès, le caillebotis, les bacs, les bancs, le globe
    G.add([(VX0, 6.5, .006), (VX1, 6.5, .006), (VX1, VY1, .006), (VX0, VY1, .006)], [np.array([[0, 1, 2, 3]])], 'car1', L=.7)
    if not LOIN: [bt(VX0+.1+(i+(j % 2)*.5)*.5, VX0+.1+(i+(j % 2)*.5)*.5+.245, 6.6+j*.25, 6.6+j*.25+.245, .004, .009, 'car2') for i in range(19) for j in range(25) if not (4.3 < VX0+.3+(i+(j % 2)*.5)*.5 < 6.8 and j > 21)]; [bt(4.4+k*.10, 4.45+k*.10, 12.2, 12.95, .006, .02, 'boi2') for k in range(22)]
    for x in (2.65, 7.3): tube([(x, yr, VR), (x, yr, VR-.75)], .010, 'lfe', 4, L=9)
def ailebrique():   # l'aile droite : le rez-de-chaussée de pierre à portes-fenêtres, deux étages de briques, l'ardoise ; l'escalier de béton en vis
    # la face regarde vers x négatif, en x = 10
    with G.at(10., 31., 0, rz=-pi/2):   # u : de y = 31 (0) vers y = 6,5 (24,5)
        L_ = 24.5; X = [2.2, 5.1, 8.0, 10.9, 13.8, 16.7, 19.6, 22.5]; bas = [x for x in X if x > 10]
        mur(0, L_, 0, 3.6, [(x-.62, x+.62, .32, 2.75) for x in bas], 'pie', emb='pie2', ja=.45, jm='ljo'); bande(0, L_, [(0, 3.5), (.08, 3.55), (.10, 3.66), (0, 3.74)], 'pie')
        for x in bas: croisee(x, .32, 1.24, 2.43, .20, 1.85); LOIN or bt(x-.8, x+.8, -.62, 0, 0, .16, 'pie2'); LOIN or bt(x-.7, x+.7, -.32, 0, .16, .32, 'pie2')
        for z, h in ((3.7, 3.7), (7.4, 3.6)):
            ouv_arc(0, L_, z, z+h, [(x, 1.16, z+.75, z+2.85) for x in X], 'bqr'); [fen(x, 1.16, z+.75, z+2.85, .16, rid=1+(i % 2)) for i, x in enumerate(X)]; bande(0, L_, [(0, z+h-.28), (.05, z+h-.26), (.05, z+h-.10), (.09, z+h-.08), (.09, z+h), (0, z+h+.03)], 'pie')
        bande(0, L_, [(0, 10.95), (.10, 11.0), (.22, 11.12), (.30, 11.26), (0, 11.3)], 'pie'); nappe([[(x, y, z) for x in (0, L_)] for y, z in ((-.28, 11.28), (3.2, 13.6))], 'ard', vers=(0, -1, 1), L=9); LOIN or [bt(0, L_, -.32+t*3.48-.01, -.32+t*3.48+.01, 11.29+t*2.32, 11.30+t*2.32, 'lar2') for t in np.arange(.08, 1, .10)]
        for s, x in ((-1, 0), (1, L_)):
            G.add([(x, y, z) for y, z in ((0, 0), (0, 11.2), (3.2, 13.6), (3.2, 0))], [np.array([[0, 1, 2, 3]] if s < 0 else [[3, 2, 1, 0]])], 'bqr', L=1.4); [panneau_(*sorted((x, x-s*(.42 if k % 2 else .28))), z, z+.33, -.025, 'pie', .6) for k, z in enumerate(np.arange(3.75, 10.9, .345))]
        tube([(12.35, -.12, 0), (12.35, -.12, 11.1)], .06, 'zin', 7, L=9); tube([(.3, -.12, 2.4), (.3, -.12, 11.1)], .06, 'zin', 7, L=9)
        # la petite porte bleu-vert, dans le lierre
        bt(6.3, 7.2, -.04, .0, .2, 2.3, 'tea2'); LOIN or [bt(6.32+k*.147, 6.33+k*.147, -.045, -.04, .2, 2.3, 'tea') for k in range(1, 6)]; bt(6.2, 7.3, -.07, 0, 2.3, 2.42, 'pie2')
        # l'escalier de secours en vis, tout en béton
        cx, cy = 1.55, -1.35; tube([(cx, cy, 2.4), (cx, cy, 11.2)], .16, 'bcr', F3(12, 8, 6), L=9); nm = 48 if not (LOIN or MOB) else 24; dz = 8.4/nm
        for k in range(nm):
            t = pi/2+k*2*pi*2.35/nm; dt = 2*pi*2.35/nm; z = 2.5+k*dz; P = [(cx+r*math.cos(q), cy+r*math.sin(q)) for r, q in ((.14, t), (1.15, t), (1.15, t+dt), (.14, t+dt))]
            for zz, o in ((z, 1), (z-.13-dz, 0)): G.add([(x, y, zz) for x, y in P], [np.array([[0, 1, 2, 3]] if o else [[3, 2, 1, 0]])], 'bcr', L=9)
            G.add([(*P[0], z), (*P[1], z), (*P[1], z-.13-dz), (*P[0], z-.13-dz)], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'bcr2', L=9)
            q0, q1 = t, t+dt; G.add([(cx+1.17*math.cos(q), cy+1.17*math.sin(q), zz) for q, zz in ((q0, z-.3), (q1, z+dz-.3), (q1, z+dz+.85), (q0, z+.85))], [np.array([[0, 1, 2, 3], [3, 2, 1, 0]])], 'bcr', L=9)
def basse():   # le bâtiment bas de gauche : le crépi clair, la vigne, le zinc
    with G.at(-3., 10., 0, rz=pi/2):   # u : de y = 10 (0) vers y = 26 (16)
        X = [1.6, 4.4, 7.2, 10.0, 12.8]; mur(0, 16, 0, 5.4, sorted([(x-.55, x+.55, .9, 2.6) for x in X if x != 7.2]+[(6.65, 7.75, 0, 2.5)]), 'lcr', emb='lcr2'); LOIN or [pave(0, 16, -.003, z, z+.012, 'ljo') for z in (3.0, 3.06)]; bt(0, 16, -.03, 0, 0, .5, 'lpl') if False else None
        for x in X: (croisee(x, .9, 1.1, 1.7, .18) if x != 7.2 else porte_p(6.65, 7.75, 2.5, 'lpv2')); [lame_v(x+s*.26, 3.35, .5, 1.5, -.05) for s in S2]; bt(x-.62, x+.62, -.08, 0, 3.27, 3.35, 'lcr2')
        bande(0, 16, [(0, 5.2), (.10, 5.25), (.24, 5.4), (0, 5.46)], 'lcr2'); nappe([[(x, y, z) for x in np.linspace(0, 16, 5)] for y, z in ((-.24, 5.44), (3.4, 7.1), (7., 5.44))], 'zin', vers=(0, 0, 1), L=9); LOIN or [tube([(x, -.24, 5.46), (x, 3.4, 7.12)], .015, 'zin', 3, L=9) for x in np.arange(.4, 16, .65)]
        G.add([(16, y, z) for y, z in ((0, 0), (0, 5.44), (3.4, 7.1), (7, 5.44), (7, 0))][::-1], [np.array([[0, 1, 2, 3, 4]])[:, ::1]], 'lcr', L=1.); G.add([(0, y, z) for y, z in ((0, 0), (0, 5.44), (3.4, 7.1), (7, 5.44), (7, 0))], [np.array([[0, 1, 2, 3, 4]])], 'lcr', L=1.)
SX, SY = 5.6, 20.4
def escalier():   # le grand escalier de pierre : quinze marches qui s'évasent, les limons qui s'enroulent, la rampe
    n = 15; lar = lambda y: np.interp(y, (0, 1.4, 5.4), (3.3, 2.45, 1.9))
    for k in range(n):
        y = k*.36; z = (k+1)*.16; w = lar(y); q = F3(9, 7, 4); C = [(SX-w, y+.36), (SX-w, y+.06)]+[(SX+w*t, y-.10*(1-t*t)*(k < 5)) for t in np.linspace(-.97, .97, q)]+[(SX+w, y+.06), (SX+w, y+.42), (SX-w, y+.42)]; C = [(a, SY+b) for a, b in C]
        G.add([(a, b, z) for a, b in C], [np.arange(len(C))[None]], 'pie2', L=.6); nappe([[(a, b, zz) for a, b in C[1:-2]] for zz in (z-.16, z-.045)], 'pie2', vers=(0, -1, 0), L=9); nappe([[(a, b-e, zz) for a, b in C[1:-2]] for e, zz in ((0, z-.045), (.03, z-.04), (.03, z-.005), (0, z))], 'pie', vers=(0, -1, .2), L=9)
    for s in S2:
        P = [(SX+s*(lar(y)+.17), SY+y, .16*(y/.36)+.62 if y > .3 else .55) for y in np.linspace(-.25, 5.6, F3(16, 11, 7))]
        for m, (a, b) in (('pie', (-.17, .17)),): nappe([[(x+o, y, zz) for x, y, z in P for zz in [z if e else 0]] for o, e in ((a, 0), (a, 1), (0, 1), (b, 1), (b, 0))], m, double=True, L=.7)
        c = (SX+s*(lar(0)+.17+.10), SY-.32); lathe(*c, 0, [(.42, 0), (.42, .10), (.34, .16), (.30, .52), (.36, .56), (.36, .64), (0, .66)], 'pie', F3(20, 12, 8), L=9); boule(*c, .80, .17, 'pie', nu=F3(12, 8, 6), nv=F3(8, 6, 4))
        [tube([(x, y, z), (x, y, z+.62)], .014, 'lfe', 4, L=9) for x, y, z in P[3:]]; tube([(x, y, z+.62) for x, y, z in P[2:]], .024, 'tea', 6, L=9); LOIN or tube([(x, y, z+.30) for x, y, z in P[3:]], .010, 'lfe', 4, L=9)
def murets():   # les murs de soutènement de part et d'autre de l'escalier, la grille du jardin
    for a, b in ((-3., 2.9), (8.6, 10.)): panneau_(a, b, 0, 1.25, SY+.02, 'meu', .5); bt(a, b, SY-.05, SY+.35, 1.25, 1.36, 'pie2')
    G.add([(-3., SY+.3, 1.3), (3.1, SY+.3, 1.3), (3.4, 26., H2), (-3., 26., H2)], [np.array([[0, 1, 2, 3]])], 'tro', L=.8); G.add([(8.2, SY+.3, 1.3), (10., SY+.3, 1.3), (10., 26., H2), (7.8, 26., H2)], [np.array([[0, 1, 2, 3]])], 'tro', L=.8)
    for a, b in ((-3., 3.5), (7.7, 10.)): grille_j(a, b, 26.05)
def grille_j(a, b, y): n = max(2, round((b-a)/.14)); [tube([(a+(b-a)*i/n, y, H2), (a+(b-a)*i/n, y, H2+(1.0 if i % 8 else 1.1))], .009 if i % 8 else .02, 'lfe', 4, L=9) for i in range(0, n+1, 1 if not LOIN else 4)]; [bt(a, b, y-.012, y+.012, H2+z, H2+z+.03, 'lfe') for z in (.12, .92)]
WB = 4.28
def travee(porte=0):   # une travée du long bâtiment : deux fenêtres par étage, la brique et la pierre, la marquise, l'ardoise et ses châssis blancs
    a, b = -WB/2, WB/2; X = (-.93, .93); w = 1.22
    for f, z in enumerate((0, 4.05, 8.1)):
        h = 4.05; q, r = z+(.95 if f else .95), z+3.12
        O = [(x, w, q, r) for x in X]
        if f == 0 and porte: O = [(X[0], w, q, r), (X[1], 1.5, .02, 2.95)]
        ouv_arc(a, b, z, z+h, O, 'bqr'); [fen(c, ww, qq, rr, .14, rid=(0, 1, 2)[(i+f+porte) % 3]) for i, (c, ww, qq, rr) in enumerate(O) if qq > .5 or f]
        if f == 0 and porte: porte_p(X[1]-.75, X[1]+.75, 2.4, 'lpv2', .16); panneau_(X[1]-.7, X[1]+.7, 2.45, 3.1, .15, 'lvi'); bt(X[1]-.75, X[1]+.75, .10, .16, 2.38, 2.46, 'lbl')
        bande(a, b, [(0, z+h-.30), (.05, z+h-.28), (.05, z+h-.10), (.10, z+h-.07), (.10, z+h), (0, z+h+.03)], 'pie'); LOIN or f == 0 and porte or panneau_(-.22, .22, q-.12, q+.10, -.03, 'pie')
        if f: [bt(x-w/2-.02, x+w/2+.02, -.04, -.015, z+1.42, z+1.45, 'lfe') for x in X]
    bt(a, b, -.05, 0, 0, .75, 'pie2') if not porte else [bt(p, q, -.05, 0, 0, .75, 'pie2') for p, q in ((a, X[1]-.75), (X[1]+.75, b))]
    LOIN or [panneau_(*sorted((s*WB/2, s*(WB/2-(.30 if k % 2 else .17)))), z, z+.32, -.025, 'pie', .6) for s in S2 for k, z in enumerate(np.arange(.8, 11.6, .34)) if not any(abs(z+.16-q) < .3 for q in (3.9, 7.95, 12))]
    # la longue marquise mince, sur ses consoles
    nappe([[(x, y, z) for x in (a, b)] for y, z in ((0, 3.62), (-1.15, 3.42))], 'zin', double=True, L=9); bt(a, b, -1.19, -1.13, 3.36, 3.46, 'bcr2'); [tube([(x, 0, 2.95), (x, -.55, 3.12), (x, -1.12, 3.40)], .02, 'lfe', 4, L=9) for x in (a+.02,)]
    # la corniche, le comble, le bandeau de châssis blancs
    z0 = 12.15; bande(a, b, [(0, z0-.35), (.12, z0-.30), (.20, z0-.12), (.38, z0), (.38, z0+.12), (0, z0+.16)], 'pie'); LOIN or [bt(x-.07, x+.07, -.30, 0, z0-.30, z0-.05, 'pie') for x in np.arange(a+.2, b, .43)]
    nappe([[(x, y, z) for x in (a, b)] for y, z in ((-.05, z0+.14), (.85, z0+3.1))], 'ard', vers=(0, -1, .3), L=9); nappe([[(x, y, z) for x in (a, b)] for y, z in ((.80, z0+3.1), (4.6, z0+4.4))], 'zin', vers=(0, -.3, 1), L=9); LOIN or [tube([(x, .8, z0+3.12), (x, 4.6, z0+4.42)], .015, 'zin', 3, L=9) for x in np.arange(a+.3, b, .7)]
    LOIN or [nappe([[(x, -.05+.9*t-.012+e, z0+.14+2.96*t+g) for x in (a, b)] for e, g in ((0, 0), (.004, .016))], 'lar2', vers=(0, -1, .3), L=9) for t in np.arange(.06, 1, .085)]
    c0, c1, q, r = -1.45, 1.45, z0+.75, z0+2.35; bt(c0-.10, c1+.10, .02, 1.0, q-.10, r+.12, 'lbl'); bt(c0-.22, c1+.22, -.10, 1.4, r+.12, r+.20, 'zin'); panneau_(c0, c1, q, r, .015, 'lvi'); [bt(x-.035, x+.035, -.02, .02, q, r, 'lbl') for x in np.linspace(c0, c1, 6)]; [bt(c0, c1, -.024, .016, z, z+.05, 'lbl') for z in (q, q+1.05, r-.05)]
def pignon():   # le bout du long bâtiment : la travée de la grande baie cintrée
    travee(0)
def vert():   # le bâtiment bas de fer peint bleu-vert, garni de briques, au bout de la cour
    with G.at(11.3, 50., H2, rz=-pi/2):
        L_ = 19.; n = 8; w = L_/n
        for i in range(n):
            a, b = i*w, (i+1)*w; panneau_(a, b, 0, .95, 0, 'bqr'); panneau_(a, b, .95, 2.75, .05, 'lvi'); panneau_(a, b, 2.75, 3.55, 0, 'ora'); panneau_(a, b, 3.55, 5.2, .05, 'lvi')
            [bt(x-.03, x+.03, -.02, .05, z, z+1.72, 'tea2') for x in np.linspace(a, b, 5)[1:-1] for z in (.98, 3.55)]; [bt(a, b, -.03, .05, z, z+.05, 'tea2') for z in (.93, 1.9, 2.72, 3.52, 4.4, 5.15)]; LOIN or [panneau_(a+.2+k*w/2, a+w/2-.1+k*w/2, 1.0, 1.75, .045, 'lri', .8) for k in range(2) if (i+k) % 3]
        [bt(i*w-.08, i*w+.08, -.10, .08, 0, 5.3, 'tea') for i in range(n+1)]; bt(-.1, L_+.1, -.45, .3, 5.28, 5.42, 'tea'); nappe([[(x, y, z) for x in (-.1, L_+.1)] for y, z in ((-.45, 5.44), (8.2, 5.9))], 'zin', vers=(0, 0, 1), L=9); G.add([(0, 0, 0), (0, 0, 5.3), (0, 8, 5.8), (0, 8, 0)], [np.array([[0, 1, 2, 3]])], 'bqr', L=1.4)
        lettres('PRÉAU', w*4.5, -.012, 3.02, .26, .01, 'lbl', SAN)
def panier():   # le panneau de basket : le mât coudé, la planche, le cercle, le filet
    tube([(0, 0, 0), (0, 0, 2.7), (0, -.25, 3.15), (0, -1.0, 3.35)], .06, 'gri', F3(10, 7, 5), L=9); bt(-.62, .62, -1.06, -1.02, 2.95, 3.85, 'lbl'); [bt(p, q, -1.066, -1.06, z, z_, 'rou') for p, q, z, z_ in ((-.60, .60, 2.97, 3.01), (-.60, .60, 3.79, 3.83), (-.60, -.56, 2.97, 3.83), (.56, .60, 2.97, 3.83), (-.26, .26, 3.12, 3.15), (-.26, .26, 3.46, 3.49), (-.26, -.23, 3.12, 3.49), (.23, .26, 3.12, 3.49))]
    T = np.linspace(0, 2*pi, F3(19, 13, 9)); tube([(.225*math.cos(t), -1.32+.225*math.sin(t), 3.05) for t in T], .012, 'ora', 5, L=9); bt(-.05, .05, -1.10, -1.06, 3.0, 3.06, 'ora')
    if not LOIN: [tube([((.225-.075*k)*math.cos(t+k*s*.6), -1.32+(.225-.075*k)*math.sin(t+k*s*.6), 3.04-.42*k) for k in (0, .5, 1)], .005, 'net', 3, L=9) for t in T[:-1:2] for s in S2]
def feuil(P, n, u, r, m):   # une feuille : un losange plié, tourné vers n
    n = np.asarray(n, float); n /= np.linalg.norm(n); u = np.asarray(u, float); u = u-n*(u@n); u /= np.linalg.norm(u)+1e-9; v = np.cross(n, u); P = np.asarray(P, float); G.add([P-u*r, P+v*r*.72-n*r*.18, P+u*r, P-v*r*.72-n*r*.18], [np.array([[0, 3, 2], [0, 2, 1]])], m, L=9)
LI = ('lie1', 'lie2', 'lie3', 'lie2', 'lie4')
def lierre(graine=3):   # un pan de lierre, deux mètres sur deux mètres et demi ; il regarde vers -y
    R = np.random.default_rng(graine); n = F3(420, 190, 60); r0 = F3(.085, .125, .21)
    for i in range(n): x, z = R.uniform(-1.1, 1.1), R.uniform(0, 2.55); e = .10+.12*math.sin(x*3+1)*math.sin(z*2.6)+R.uniform(0, .12); feuil((x+.10*math.sin(z*5), -e, z+.12*math.sin(x*6)*(z > 2.2)), (R.normal(0, .45), -1, R.normal(.35, .4)), (R.normal(0, .5), 0, -1), r0*R.uniform(.7, 1.25), LI[i % 5])
def buisson(graine, h, fl=None):   # un massif : des feuilles sur un galet
    R = np.random.default_rng(graine); n = F3(380, 170, 55); r0 = F3(.075, .11, .2); boule(0, 0, h*.48, h*.40, 'lie3', (1.05, 1.05, 1.05), F3(10, 8, 6), F3(7, 5, 4))
    for i in range(n):
        d = R.normal(0, 1, 3); d /= np.linalg.norm(d); d[2] = abs(d[2])*1. if R.random() < .75 else -abs(d[2])*.5; k = 1+.14*math.sin(d[0]*5+graine)*math.cos(d[1]*4); P = d*np.array([.56, .56, .54])*h*k+[0, 0, h*.48]; feuil(P, d+R.normal(0, .35, 3), R.normal(0, 1, 3), r0*R.uniform(.7, 1.3), fl[i % len(fl)] if fl and i % 5 == 0 else LI[(i+graine) % 5])
def palmier():   # le palmier dans son bac de bois
    bt(-.42, .42, -.42, .42, .06, .72, 'boi'); [bt(s*.40-.05, s*.40+.05, t*.40-.05, t*.40+.05, 0, .82, 'boi2') for s in S2 for t in S2]; [bt(-.45, .45, -.45, .45, z, z+.05, 'lfe') for z in (.18, .58)]; bt(-.38, .38, -.38, .38, .70, .74, 'tro'); R = np.random.default_rng(8)
    tube([(0, 0, .7), (.03, .02, 1.1), (.02, 0, 1.45)], .11, 'tro', F3(9, 7, 5), L=9); n = F3(17, 13, 9)
    for i in range(n):
        a = i*2.4; up = .55+.75*(1-i/n)+R.uniform(-.1, .1); l = R.uniform(1.15, 1.6); p = [np.array([.02+math.cos(a)*l*t*math.cos(up*(1-t*.9)), math.sin(a)*l*t*math.cos(up*(1-t*.9)), 1.45+l*(math.sin(up)*t*1.25-.62*t*t)]) for t in np.linspace(0, 1, F3(13, 9, 6))]; m = 'pal3' if i in (3, 9) else 'pal' if i % 2 else 'pal2'
        tube([tuple(q) for q in p], [.014*(1-.7*k/len(p)) for k in range(len(p))] if False else .010, m, 3, L=9)
        for k in range(1, len(p)):
            d = p[k]-p[k-1]; d /= np.linalg.norm(d); s_ = np.cross(d, (0, 0, 1)); s_ /= np.linalg.norm(s_)+1e-9; lf = .42*math.sin(pi*min(1, .18+.82*k/len(p)))+.05
            for j in ((0, .5) if not (LOIN or MOB) else (0,)):
                o = p[k-1]+(p[k]-p[k-1])*j
                for s in S2: e = o+s_*s*lf*.85+d*lf*.55+np.array([0, 0, -.22*lf]); w = d*.022*(1 if not LOIN else 2.); G.add([o-w, o+w, e], [np.array([[0, 1, 2], [2, 1, 0]])], m, L=9)
def arceau_j():   # l'arceau de fer du jardin et son rosier
    T = np.linspace(0, pi, F3(17, 11, 7))
    for y in (-.45, .45): tube([(-.95, y, 0), (-.95, y, 1.7)]+[(-.95*math.cos(t), y, 1.7+.75*math.sin(t)) for t in T]+[(.95, y, 1.7), (.95, y, 0)], .018, 'lfe', 5, L=9)
    [tube([(-.95*math.cos(t), -.45, 1.7+.75*math.sin(t)), (-.95*math.cos(t), .45, 1.7+.75*math.sin(t))], .010, 'lfe', 4, L=9) for t in T[::2]]; [tube([(s*.95, -.45, z), (s*.95, .45, z)], .010, 'lfe', 4, L=9) for s in S2 for z in (.4, .8, 1.2, 1.6)]
    R = np.random.default_rng(5); n = F3(210, 100, 36)
    for i in range(n): t = R.uniform(-.55, pi*.8); x, z = (-.95*math.cos(t), 1.7+.75*math.sin(t)) if t > 0 else (-.95, 1.7+t*3); feuil((x+R.normal(0, .07), R.uniform(-.5, .5), max(.1, z)+R.normal(0, .07)), (x+R.normal(0, .5), R.normal(0, .6), .6), R.normal(0, 1, 3), F3(.06, .09, .15), LI[i % 5] if i % 6 else ('fle1', 'fle3')[i % 12 // 6])
def banc_c():   # le banc de bois de la cour, sur ses pieds de fonte
    for s in S2: bt(s*.75-.03, s*.75+.03, -.36, -.02, 0, .05, 'lfe'); tube([(s*.75, -.05, .03), (s*.75, -.08, .42), (s*.75, .02, .86)], .022, 'lfe', 5, L=9); tube([(s*.75, -.36, .03), (s*.75, -.34, .42), (s*.75, -.05, .42)], .022, 'lfe', 5, L=9)
    [bt(-.95, .95, -.42+k*.095, -.345+k*.095, .43, .465, 'boi') for k in range(4)]; [bt(-.95, .95, -.045+k*.018, -.015+k*.018, .58+k*.13, .68+k*.13, 'boi') for k in range(3)]
def table_v():   # la table de lecture de la véranda, ses livres, ses cahiers
    bt(-.8, .8, -.42, .42, .70, .745, 'boi'); [bt(s*.72-.03, s*.72+.03, t*.36-.03, t*.36+.03, 0, .70, 'boi2') for s in S2 for t in S2]; [bt(x-.11, x+.11, y-.15, y+.15, .745, .745+h, m) for x, y, h, m in ((-.5, .1, .05, 'rou'), (-.47, .12, .0+.09, 'lem'), (.1, -.1, .012, 'lbl'), (.42, .14, .06, 'tea2'), (.38, .1, .10, 'fle2'))]
def socle(): bt(-.36, .36, -.32, .32, 0, .14, 'pie2'); bt(-.30, .30, -.26, .26, .14, 1.16, 'pie'); bt(-.35, .35, -.31, .31, 1.16, 1.26, 'pie2'); bt(-.22, .22, -.27, -.255, .66, .92, 'lno'); LOIN or [lettres(t, 0, -.275, z, h, .002, 'lor', SER) for t, z, h in (('LAMARTINE', .80, .043), ('1790 – 1869', .71, .04))]
def lustre():   # les globes de la véranda et du passage (posés dans le repère du lieu)
    [boule(x, y, z, .16, 'lam_', nu=F3(14, 9, 7), nv=F3(9, 6, 4)) for x, y, z in ((2.65, 9.7, 3.08), (7.3, 9.7, 3.08), (PO, 3.2, 2.85))]
FS = (('p_arr', (arriere,)), ('p_pas', (passage,)), ('p_ver', (veranda,)), ('p_ail', (ailebrique,)), ('p_bas', (basse, murets)), ('p_esc', (escalier,)), ('p_ver2', (vert,)), ('lum_lus', (lustre,)))
def buste():   # Lamartine en marbre : le front haut, les cheveux en mèches vers l'arrière, le col relevé, la redingote drapée
    g = lambda u, v, a, b, s, t: math.exp(-((u-a)/s)**2-((v-b)/t)**2); nu, nv = F3(64, 36, 16), F3(46, 26, 12); O = []; z0 = 1.86
    for j in range(nv+1):
        ph = pi*j/nv; r_ = []
        for i in range(nu+1):
            t = 2*pi*i/nu-pi; h = math.cos(ph); s = math.sin(ph); f = math.cos(t); x = .078*s*math.sin(t)*(1-.16*max(0, -h)**1.3); y = -.098*s*f; z = .128*h; av = max(0, f)   # t = 0 : le visage
            d = .030*g(t, h, 0, -.17, .15, .10)+.020*g(t, h, 0, -.02, .11, .14)+.010*g(t, h, 0, .22, .55, .08)-.013*(g(t, h, .42, .06, .22, .10)+g(t, h, -.42, .06, .22, .10))+.005*(g(t, h, .42, .04, .13, .055)+g(t, h, -.42, .04, .13, .055))+.008*g(t, h, 0, -.41, .26, .045)+.007*g(t, h, 0, -.52, .22, .04)-.005*g(t, h, 0, -.465, .30, .018)+.016*g(t, h, 0, -.76, .34, .13)+.006*(g(t, h, .62, -.22, .22, .16)+g(t, h, -.62, -.22, .22, .16))
            ch = min(1, max(0, (h-(.52-.05*math.cos(3*t)) if f > .35 else (h+.62 if f < -.1 else h+.12+(f+.1)*1.2))/.10)); d += ch*(.020+.007*math.sin(t*9+h*7)+.005*math.sin(t*17-h*11)+(.010 if abs(math.sin(t)) > .8 else 0)); n = np.array([math.sin(t)*s, -f*s, h]); r_.append(tuple(np.array([x, y, z0+z])+n*d))
        O.append(r_)
    nappe(O[::-1], 'mar', L=9)
    for s in S2: boule(s*.086, .006, z0-.012, .026, 'mar', (.45, .8, 1.15), F3(10, 7, 5), F3(8, 5, 4))
    T = np.linspace(0, 2*pi, F3(49, 29, 13)); an = lambda z, a, b, dy=0, pli=0: [(a*math.cos(t), dy+b*math.sin(t)+pli*math.sin(t*13+z*20)*.5, z) for t in T]
    nappe([an(1.60, .062, .066, .01), an(1.70, .056, .060, .006), an(1.80, .058, .062, 0)], 'mar', double=True, L=9)
    nappe([an(1.26, .10, .09), an(1.30, .11, .10), an(1.33, .16, .11, 0, .004), an(1.42, .235, .13, .01, .008), an(1.52, .245, .125, .015, .008), an(1.58, .20, .105, .018, .006), an(1.62, .12, .085, .016, .003), an(1.645, .070, .070, .012)], 'mar', double=True, L=9)
    for s in S2:   # le col, les revers
        nappe([[(s*(.012+.070*math.sin(q)), .014-.080*math.cos(q), z+.022*math.sin(q)) for q in np.linspace(.15, pi, 11)] for z in (1.615, 1.73)], 'mar', double=True, L=9); nappe([[(s*x, -float(np.interp(z, (1.33, 1.42, 1.52, 1.58, 1.62), (.112, .122, .112, .090, .072)))*math.sqrt(1-(x/.24)**2)-.004-.012*k*(1-k)*4-.006*k, z+.035*k) for k in np.linspace(0, 1, 7) for x in [.012+(.030+.075*(z-1.36)/.24)*k]] for z in np.linspace(1.35, 1.60, 9)], 'mar', double=True, L=9)
    [boule(s*.026, -.092, 1.635, .020, 'mar', (1.4, .8, .8), F3(9, 6, 4), F3(6, 4, 3)) for s in S2]; boule(0, -.098, 1.635, .012, 'mar', nu=7, nv=5); lathe(0, 0, 1.255, [(.13, 0), (.13, .02), (.09, .045), (.10, .06), (0, .06)], 'mar', F3(24, 14, 8), L=9)
FI = (('p_tra', lambda: travee(0)), ('p_trb', lambda: travee(1)), ('p_pan', panier), ('p_li1', lambda: lierre(3)), ('p_li2', lambda: lierre(11)), ('p_bu1', lambda: buisson(2, 1.0)), ('p_bu2', lambda: buisson(7, 1.35, ('fle1', 'fle3'))), ('p_bu3', lambda: buisson(5, .62, ('fle2', 'fle1', 'fle3'))), ('p_pal', palmier), ('p_arc', arceau_j), ('p_ban', banc_c), ('p_tab', table_v), ('p_soc', lambda: (socle(), buste())))
def tout(loin):
    global LOIN, R_, NR, CUR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    if not loin:
        for CUR, fs in FS: G.objet(N(CUR)); [f() for f in fs]
    for CUR, f in FI: G.objet(N(CUR)); f()
tout(False); tout(True)
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('lamartine', sols={}, vu=('lum_lus',), r_l=.06, clair=.0)

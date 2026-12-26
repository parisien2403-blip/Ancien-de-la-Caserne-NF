# (10.538) Le quartier, du Grand Rex à la gare du Nord, d'après la BD TOPO de l'IGN : chaque façade sur rue (place, longueur, angle, étages, rue), les corps d'immeubles, la chaussée, les trottoirs,
#   les passages piétons, les voitures garées, les réverbères, les arbres, le réseau de circulation et le tour des îlots (les passants).
#   python plan.py <dossier des json IGN> <sortie.bin> [apercu.png]      Repère : x le long de la rue La Fayette (vers l'est), z vers le sud ; l'origine : la place Franz-Liszt
import json, math, sys, gzip, random, os
from collections import defaultdict
from shapely.geometry import *; from shapely.ops import unary_union, linemerge; from shapely.strtree import STRtree; from shapely.prepared import prep
DOS, SORTIE = sys.argv[1], sys.argv[2]; A = math.atan2(140.6, 365.1); O = (652441., 6864400.); ca, sa = math.cos(A), math.sin(A); random.seed(9)
R = lambda q: ((q[0]-O[0])*ca+(q[1]-O[1])*sa, (q[0]-O[0])*sa-(q[1]-O[1])*ca)
ZONE = Polygon([(-1090, 545), (-764, 756), (-279, 889), (-142, 588), (60, 259), (222, 318), (262, 400), (330, 402), (428, 470), (560, 442), (596, 396), (530, 385), (415, 262), (478, 180), (565, 45), (664, -2), (642, -224), (322, -337), (-101, -296), (-636, -245), (-868, -268), (-912, -222), (-884, -60), (-912, 60)])   # (10.550 : jusqu'à la gare de l'Est, et toute la rue Lamartine)
GE = (459.8, 343.75); GU = (.72884, .68468); GL = lambda x, z: ((x-GE[0])*GU[0]+(z-GE[1])*GU[1], -(x-GE[0])*GU[1]+(z-GE[1])*GU[0]); GM = lambda u, v: (GE[0]+u*GU[0]-v*GU[1], GE[1]+u*GU[1]+v*GU[0])   # le repère de la gare de l'Est : u le long de la façade, v devant
def poly(p): return Polygon([R(q) for q in p[0]], [[R(q) for q in r] for r in p[1:]]).buffer(0)
B = []; GR = ZONE.buffer(150)
for f in json.load(open(DOS+'/batiment.json'))['features']:
    g = f['geometry']; h = f['properties']['hauteur'] or 12
    if f['properties']['construction_legere']: continue
    for q in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        p = poly(q)
        if p.geom_type == 'Polygon' and p.area > 14 and GR.contains(p.centroid): B.append([p, h])
P0 = lambda x, y: Point(*R((x, y)))
EGL = Point(75, -105)
def special(p, h):   # les monuments sculptés à part
    u, v = GL(p.centroid.x, p.centroid.y)
    if abs(u) < 106 and -400 < v < 30: return True   # la gare de l'Est, ses quais
    if p.contains(EGL) or h in (47.2, 47.9) and p.distance(EGL) < 70: return True
    dx, dz = p.centroid.x-50.47, p.centroid.y+73.96
    if abs(dx*.861+dz*.508) < 24 and -16 < dx*.508-dz*.861 < 84: return True
    return p.centroid.distance(Point(-.6, 36.5)) < 4 or p.area < 45 and p.distance(Point(5, 38)) < 6
B = [b for b in B if not special(*b)]
_t = STRtree([b[0] for b in B])
def veranda(i):   # les vérandas des cafés et les avancées basses, minces, collées à un vrai immeuble : pas des maisons (la terrasse les remplace)
    p, h = B[i]; return h <= 12 and p.area < 260 and p.buffer(-2.3).is_empty and any(B[j][1] > h+4 and B[j][0].buffer(.4).intersection(p.boundary).length > .22*p.length for j in _t.query(p.buffer(.5)) if j != i)
_v = [i for i in range(len(B)) if veranda(i)]; print(len(_v), 'vérandas'); B = [b for i, b in enumerate(B) if i not in set(_v)]
r1 = lambda x: round(x, 2)
U = unary_union([p.buffer(.2, join_style=2) for p, h in B]).buffer(-.2, join_style=2); BLOCS = [g for g in U.geoms if g.area > 40]; TB = STRtree(BLOCS); UP = prep(U)
RU, NOMS = [], []
OKN = ('Route à 1 chaussée', 'Route à 2 chaussées', 'Rond-point', 'Bretelle')
for f in json.load(open(DOS+'/troncon_de_route.json'))['features']:
    p = f['properties']; c = f['geometry']['coordinates']; c = [R(q[:2]) for q in (c if isinstance(c[0][0], (int, float)) else c[0])]; l = LineString(c)
    if not GR.intersects(l) or str(p['position_par_rapport_au_sol']) not in ('0', 'None'): continue
    nom = p['nom_voie_ban_gauche'] or p['nom_voie_ban_droite'] or p['nom_collaboratif_gauche'] or ''
    if p['nature'] not in OKN or (not nom and not (p['largeur_de_chaussee'] or 0) >= 5) : continue
    _m = l.interpolate(.5, normalized=True); _u, _v = GL(_m.x, _m.y)
    if abs(_u) < 75 and 0 < _v < 39: continue   # (la boucle des taxis : la cour pavée de la gare de l'Est)
    if ' Fénelon' in nom or 'Bossuet' in nom: continue   # les rampes de l'église : sculptées avec elle
    if l.intersection(U).length > .3*l.length: continue   # (les passages couverts, les cours)
    RU.append([l, p['largeur_de_chaussee'] or 4, p['sens_de_circulation'], nom])
print(len(B), 'bâtiments', len(BLOCS), 'îlots', len(RU), 'tronçons')
def demi(l):
    D = sorted(l.interpolate(t, normalized=True).distance(U) for t in (.2, .35, .5, .65, .8)); return D[2]
CH, ROUTES = [], []
for r in RU:
    l, w, s, n = r; D = demi(l); t = max(1.3, min(4.6, D*.34)); h = max(1.7, min(D-t, w/2+2.4)); r.append(h); CH.append(l.buffer(h, cap_style=1))
CHA = unary_union(CH); CHA = CHA.buffer(1.8).buffer(-1.8-2.4).buffer(2.4).union(unary_union([r[0].buffer(max(r[4], 2.3), cap_style=1) for r in RU if r[3] in ('Rue Lamartine', 'rue claude rodier') or 'Lamartine' in r[3]]))   # (la rue Lamartine est étroite)
CENTRES = unary_union([r[0] for r in RU]+[LineString([(16, -80), (67, -157)]), LineString([(66, -30), (119, -126)]), LineString([GM(-84, 14), GM(84, 14)])]); COUR = Polygon([GM(-90, -8), GM(90, -8), GM(90, 20), GM(62, 33), GM(-62, 33), GM(-90, 20)])
EU, ER = (.508, -.861), (.861, .508); EO = (46.3+EU[0]*8.2, -66.9+EU[1]*8.2)   # le repère de l'église : lx à droite, ly vers le fond, 0 au nu du portail (relevé sur l'orthophoto)
VM = lambda P: [(EO[0]+ER[0]*a+EU[0]*b, EO[1]+ER[1]*a+EU[1]*b) for a, b in P]; EL = lambda x, z: ((x-EO[0])*ER[0]+(z-EO[1])*ER[1], (x-EO[0])*EU[0]+(z-EO[1])*EU[1])
CARRE = Polygon(VM([(-39.2, -48.6), (-16.5, -65.4), (2.3, -71.7), (34.1, -54.7), (39, -49), (44, -40), (52, -36), (52, 124), (-44, 91.8), (-44, -44)]))   # l'église, son escalier et ses rampes : à part
CHA = CHA.difference(CARRE).difference(COUR)
# --- les façades
IN = prep(ZONE.buffer(70)); fac, corps, S_ = [], [], {}; noms = []
CAS = next(poly(c if isinstance(c[0][0], list) else [c]) for f in json.load(open(DOS+'/zone_d_activite_ou_d_interet.json'))['features'] if 'Caserne' in (f['properties'].get('toponyme') or '') for c in (f['geometry']['coordinates'] if f['geometry']['type'] == 'MultiPolygon' else [f['geometry']['coordinates']])).buffer(1); print('caserne', [round(v) for v in CAS.bounds], round(CAS.area)); TR = STRtree([r[0] for r in RU])
def rue_de(m): i = TR.nearest(Point(m)); n = RU[i][3]; noms.append(n) if n not in noms else None; return noms.index(n)
for p, h in B:
    if CENTRES.distance(p) > 33 or not IN.contains(p.centroid): continue
    bl = max((BLOCS[i] for i in TB.query(p)), key=lambda b: b.intersection(p).area, default=None)
    if bl is None or bl.intersection(p).area < 5: continue
    bord = bl.exterior.buffer(.45); q = p.simplify(.55); c = list(q.exterior.coords); c = c[::-1] if q.exterior.is_ccw else c; nE = max(2, min(6, round((h-4.4)/3.15))); br = CAS.contains(p.representative_point()); mien = []
    for a, b in zip(c, c[1:]):
        W = math.dist(a, b)
        if W < 1.5: continue
        m = ((a[0]+b[0])/2, (a[1]+b[1])/2); t = ((b[0]-a[0])/W, (b[1]-a[1])/W); n = (t[1], -t[0])
        if q.contains(Point(m[0]+n[0]*.3, m[1]+n[1]*.3)): n = (-n[0], -n[1])
        if not bord.contains(Point(m)) or CENTRES.distance(Point(m)) > 34 or UP.intersects(LineString([(m[0]+n[0]*.6, m[1]+n[1]*.6), (m[0]+n[0]*2.3, m[1]+n[1]*2.3)])): continue
        mien.append((a, b, m, n, W))
    if not mien: continue
    for a, b, m, n, W in mien:
        k = max(1, round(W/19)); ru = rue_de(m)
        for j in range(k): u = (j+.5)/k; fac.append([round(a[0]+(b[0]-a[0])*u, 2), round(a[1]+(b[1]-a[1])*u, 2), round(math.atan2(n[0], n[1]), 4), round(W/k, 2), nE, 9 if br else 0, ru])
        for v in (a, b): S_.setdefault((round(v[0], 1), round(v[1], 1)), []).append((n, nE))
    corps.append((p.simplify(.3), nE, bl, br))
# --- les bouts de rue : le quartier s'arrête, la rue continue en décor derrière des barrières, et une façade ferme la vue
bouts, BD = [], ZONE.buffer(3).exterior
for l, w, s, n, h in RU:
    if l.length < 6: continue
    X = l.intersection(BD)
    for q in ([X] if X.geom_type == 'Point' else list(getattr(X, 'geoms', []))):
        if q.geom_type != 'Point': continue
        u = l.project(q); a, b = l.interpolate(max(0, u-1.5)), l.interpolate(min(l.length, u+1.5)); t = (b.x-a.x, b.y-a.y); L_ = math.hypot(*t) or 1; t = (t[0]/L_, t[1]/L_)
        if ZONE.contains(Point(q.x+t[0]*6, q.y+t[1]*6)): t = (-t[0], -t[1])
        if any(math.dist((q.x, q.y), b[:2]) < 5 for b in bouts): continue
        D = max(3, min(24, q.distance(U))); bouts.append([round(q.x, 2), round(q.y, 2), round(math.atan2(-t[0], -t[1]), 3), round(D, 2)])
        for d in (58, 44, 32):
            x, z = q.x+t[0]*d, q.y+t[1]*d; D2 = min(20, Point(x, z).distance(U))+2.5
            f_ = LineString([(x-t[1]*D2, z+t[0]*D2), (x+t[1]*D2, z-t[0]*D2)])
            if D2 < 4 or f_.distance(ZONE) < 24 or U.contains(Point(x, z)): continue
            ry = math.atan2(-t[0], -t[1]); k = max(1, round(D2*2/16)); W = D2*2/k; e = 5
            for j in range(k): v = -D2+(j+.5)*W; fac.append([round(x-t[1]*v, 2), round(z+t[0]*v, 2), round(ry, 4), round(W, 2), e, 0, rue_de((x, z))])
            p = Polygon([(x+t[0]*c-t[1]*b, z+t[1]*c+t[0]*b) for b, c in ((-D2, 0), (D2, 0), (D2, 12), (-D2, 12))]).buffer(0); corps.append((p, e, p, False)); break
print(len(bouts), 'bouts de rue')
_o = {(a, b): k for a, b, k in json.loads(gzip.open(os.path.dirname(os.path.abspath(__file__))+'/ordre.json.gz').read())}; _n = max(_o.values()); fac.sort(key=lambda f: _o.get((f[0], f[1]), 1 << 30))   # (chaque façade garde son numéro d'avant : c'est lui qui donne son commerce)
for f in fac:
    k = _o.get((f[0], f[1])); _n += k is None; f.append(_n if k is None else k)
print('façades nouvelles', sum((f[0], f[1]) not in _o for f in fac), 'perdues', len(set(_o)-{(f[0], f[1]) for f in fac}), 'dernier', _n)
coins = [[v[0], v[1], *[round(x, 3) for x in (*L[0][0], *L[1][0])], min(L[0][1], L[1][1])] for v, L in S_.items() if len(L) == 2 and -.6 < L[0][0][0]*L[1][0][0]+L[0][0][1]*L[1][0][1] < .985]
r1 = lambda x: round(x, 2)
def geoms(g): return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon']
anneaux = lambda g: [[v for x, z in p.exterior.coords[:-1] for v in (r1(x), r1(z))] for p in geoms(g) if p.area > .8]
def trous(g, a=.5): return [[[v for x, z in r.coords[:-1] for v in (r1(x), r1(z))] for r in [p.exterior, *p.interiors] if Polygon(r).area > .3] for p in geoms(g) if p.area > a]
CO = []; TAM = prep(CENTRES.buffer(22)); T22 = CENTRES.buffer(22)
for p, nE, bl, br in corps:
    q = p if p.area < 700 else p.intersection(T22); CO.append([nE, 1 if br else 0, *[anneaux(q.intersection(bl.buffer(-e, join_style=2)).simplify(.1)) for e in (3.35, .46, 1.0)]])
print(len(fac), 'façades', len(CO), 'corps', len(coins), 'coins', len(noms), 'rues')
# --- le sol, par dalles de 120 m (on ne dessine que ce qui est autour)
SOL = ZONE.buffer(90).intersection(CENTRES.buffer(34)).difference(U.buffer(.02)).difference(CARRE).difference(Polygon([GM(-101, -62), GM(-89.6, -62), GM(-89.6, .6), GM(89.6, .6), GM(89.6, -62), GM(101, -62), GM(101, -300), GM(-101, -300)])); CHA = CHA.intersection(SOL)
# le métro Poissonnière : le trottoir de la rue La Fayette, élargi comme en vrai (relevé sur photos), et les cinq trémies, de vrais trous dans le sol [centre, demi-longueur, demi-largeur]
CHA = CHA.difference(Polygon([(-197, 6.6), (-192, 5.1), (-161, 5.1), (-155.5, 7.2), (-155.5, 12), (-197, 12)]).buffer(1.2).buffer(-1.2)); TREM = [(-183.7, 6.2, 0), (-167.7, 6.2, 0), (-181.5, -8.4, .36), (-588.5, -14.5, math.pi/2), (274, -117, math.pi/2), (426.65, 346.91, -2.3874)]; _tr = lambda q, a, b: Polygon([(q[0]+u*math.cos(q[2])-v*math.sin(q[2]), q[1]+u*math.sin(q[2])+v*math.cos(q[2])) for u, v in ((-a, -b), (a, -b), (a, b), (-a, b))]); TROU = unary_union([_tr(q, 3.2, .78) for q in TREM])
TRO = SOL.difference(CHA); print('trémies', [round(_tr(q, 3.45, 1.0).difference(TRO).area, 2) for q in TREM], [round(CHA.distance(_tr(q, 3.4, .98)), 2) for q in TREM]); TRO = TRO.difference(TROU); DAL = 120; dalles = []
x0, z0, x1, z1 = SOL.bounds
for i in range(math.floor(x0/DAL), math.ceil(x1/DAL)):
    for j in range(math.floor(z0/DAL), math.ceil(z1/DAL)):
        b = box(i*DAL, j*DAL, (i+1)*DAL, (j+1)*DAL); c, t = CHA.intersection(b).simplify(.08), TRO.intersection(b).simplify(.08)
        if c.area+t.area > 1: dalles.append([i, j, trous(c), trous(t)])
_g = lambda u, v: (317.2+u*math.cos(-.6765)+v*math.sin(-.6765), -141.8-u*math.sin(-.6765)+v*math.cos(-.6765))   # (repère de la gare du Nord)
paves = trous(CHA.intersection(Polygon([_g(-88, -4), _g(88, -4), _g(88, 26), _g(20, 30), _g(-6, 46), _g(-30, 40), _g(-88, 30)])).simplify(.08))   # la place de la gare, en pavés
pavesT = trous(COUR.intersection(TRO).simplify(.08))   # la cour de la gare de l'Est
bords = [[v for x, z in r.simplify(.08).coords for v in (r1(x), r1(z))] for p in geoms(CHA) for r in [p.exterior, *p.interiors]]
ARC = [(-25.5, -4.9), (-23.7, -13.2), (-20.3, -18.2), (-15.2, -21.4), (-8.9, -22.4), (-6.8, -22.4)]   # le mur du rond-point haut
JAR = [(-33.9, -6.3), (-32.6, -15.7), (-30.7, -23.5), (-30.9, -30.6), (-34.2, -37.8), (-35, -42.5), (-34, -47.4), (-30.8, -52.4), (-26.2, -55.7), (-20.3, -57.5), (-14.2, -57.5), (-8.4, -57.1), (-6.8, -48.6)]   # le mur des jardins
def lisse_(P, n=5):   # une courbe qui passe par les points
    P = [P[0]]+P+[P[-1]]; o = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for i in range(n): t = i/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    return o+[P[-1]]
AR2, JA2 = lisse_(ARC), lisse_(JAR[:-1])+[JAR[-1]]; JG = Polygon(JA2+AR2[::-1]).buffer(0); JD = Polygon([(-a, b) for a, b in JG.exterior.coords]).buffer(0)
EGS = Polygon([(-18.9, 1.5), (18.9, 1.5), (18.9, 60), *[(18.9*math.cos(a), 60+18.9*math.sin(a)) for a in [k*math.pi/16 for k in range(17)]], (-18.9, 60)]).buffer(0)
CL = Polygon([EL(*q) for q in CARRE.exterior.coords]); UL = unary_union([Polygon([EL(*q) for q in g.exterior.coords]).buffer(0) for g in BLOCS if g.distance(CARRE) < 5])
JAL = unary_union([JG, JD]); SE = CL.difference(UL).difference(JAL).difference(EGS); TRE = SE.intersection(UL.buffer(1.9)).difference(box(-30, -70, 30, 60)); RUE_ = SE.difference(TRE); CEN = box(-7.0, -60, 7.0, -22); HAUT = Polygon(AR2+[(-a, b) for a, b in AR2[::-1]]).buffer(0).union(box(-25.5, -4.9, 25.5, 1.5)); PAR = RUE_.intersection(unary_union([CEN, box(-60, -90, 60, -48)])).difference(HAUT); RUE_ = RUE_.difference(PAR).difference(HAUT)
def bandes(g, pas): x0, y0, x1, y1 = g.bounds; o = []; [o.extend(trous(g.intersection(box(x0-1, y0+k*pas, x1+1, y0+(k+1)*pas)), .02)) for k in range(math.ceil((y1-y0)/pas))]; return o
PL_ = [(-18.1, 1.5), (-18.1, -3), (-17.5, -6.3), (-14.9, -10.8), (-10.4, -13.6), (-3.1, -14.9)]; PL_ = lisse_(PL_)
EGLISE = dict(rue=bandes(RUE_, 2), trot=bandes(TRE, 2), parvis=trous(PAR.difference(box(-7, -48.0, 7, -22))), haut=trous(HAUT.difference(Polygon(PL_+[(-a, b) for a, b in PL_[::-1]]).buffer(0))), jardin=bandes(JG, 1.5), mur=[[r1(v) for q in JA2 for v in q], [r1(v) for q in AR2 for v in q]], socle=[r1(v) for q in PL_ for v in q], carre=[r1(v) for q in CARRE.exterior.coords[:-1] for v in q])
LIBE = CARRE.difference(U.buffer(.35)).difference(Polygon(VM([(a, b) for a, b in EGS.exterior.coords]))); [globals().__setitem__('LIBE', LIBE.difference(Polygon(VM(list(g.exterior.coords))).buffer(.4))) for g in (JG, JD)]
LIBRE = ZONE.buffer(3).intersection(SOL.union(CARRE).buffer(.02)).buffer(-.37).difference(CARRE).union(LIBE).buffer(.05).buffer(-.05).difference(TROU.buffer(.42))
LIBRE = max(geoms(LIBRE), key=lambda g: g.area)
# --- les carrefours, les passages piétons
ND = defaultdict(list)
for i, r in enumerate(RU):
    c = list(r[0].coords); ND[(round(c[0][0], 1), round(c[0][1], 1))].append((i, 0)); ND[(round(c[-1][0], 1), round(c[-1][1], 1))].append((i, 1))
CR = {k: v for k, v in ND.items() if len(v) >= 3}; zeb, feux = [], []; CRM = MultiPoint([Point(k) for k in CR])
for k, v in CR.items():
    if not ZONE.contains(Point(k)): continue
    for i, bout in v:
        l, w, s, n, h = RU[i]
        if l.length < 26 or h < 2: continue
        d = 4.
        while d < 16:   # où la chaussée retrouve sa largeur, après l'angle
            q = l.interpolate(d if bout == 0 else l.length-d); q2 = l.interpolate(d+.5 if bout == 0 else l.length-d-.5); t = (q2.x-q.x, q2.y-q.y); L = math.hypot(*t) or 1; t = (t[0]/L, t[1]/L); tr = LineString([(q.x-t[1]*(h+1.2), q.y+t[0]*(h+1.2)), (q.x+t[1]*(h+1.2), q.y-t[0]*(h+1.2))])
            if tr.intersection(CHA).length < 2*h+.6: break
            d += 1.
        else: continue
        d += 2.2; q = l.interpolate(d if bout == 0 else l.length-d); zeb.append([r1(q.x), r1(q.y), round(math.atan2(t[0], t[1]), 3), r1(h*2)])
        if w >= 5 or h > 4: feux.append([r1(q.x-t[1]*(h+.5)+t[0]*2.2), r1(q.y+t[0]*(h+.5)+t[1]*2.2), round(math.atan2(t[0], t[1]), 3)])
ZE = unary_union([Point(z[0], z[1]).buffer(z[3]/2+3.6) for z in zeb])
# --- les voitures garées, les réverbères, les arbres, le mobilier : le long des bordures
gar, rev, arb, mob, pris, pla = [], [], [], [], [], []
BOUL = ('Boulevard', 'Avenue', 'Square', 'Place')
for l, w, s, n, h in RU:
    if l.length < 14 or not ZONE.buffer(60).intersects(l) or 'Place Napoléon' in n: continue
    grand = n.startswith('Boulevard'); fay = 'Fayette' in n
    sens = {'Sens direct': 1, 'Sens inverse': -1}.get(s, 0); cotes = [] if h < 2.1 else [1 if sens >= 0 else -1] if h < 2.6 or fay else [-1, 1]; _r = random.Random(int(abs(l.coords[0][0]*31+l.coords[0][1]*17+l.length*7)))
    for sg in cotes:   # (10.550) on se gare dans le sens de la rue, d'un seul côté quand elle est étroite ou qu'il y a le couloir de bus ; des files serrées, une place de livraison de temps en temps, rien près des carrefours et des passages piétons
        d = 7; k = _r.randrange(9); plein = .62 if grand else .7 if fay else .9
        while d < l.length-7:
            liv = k % 11 == 5; mob = k % 19 == 12; lg = 8.2 if liv else 5.3; q, q2 = l.interpolate(d), l.interpolate(d+.4); t = (q2.x-q.x, q2.y-q.y); L = math.hypot(*t) or 1; t = (t[0]/L, t[1]/L); no = (-t[1]*sg, t[0]*sg); x, z = q.x+no[0]*(h-1.05), q.y+no[1]*(h-1.05); f = sens or sg; cap = round(math.atan2(-t[1]*f, t[0]*f), 3); a_ = lg/2-.15
            car = Polygon([(x+t[0]*a+no[0]*b, z+t[1]*a+no[1]*b) for a, b in ((-a_, -.95), (a_, -.95), (a_, .9), (-a_, .9))]); lib = ZE.distance(Point(x, z)) > lg/2 and CRM.distance(Point(x, z)) > 9.5 and CHA.contains(car) and TROU.distance(car) > 1 and not any((x-a)**2+(z-b)**2 < 26 for a, b in pris)
            if lib: pris.append((x, z)); pla.append([r1(x), r1(z), cap, 1 if liv else 2 if mob else 0]); (_r.random() < (.55 if liv else plein) and gar.append([r1(x), r1(z), cap, 1 if liv else 2 if mob else 0])); k += 1
            d += lg+(.0 if lib else -3.2)
    for sg in (-1, 1):
        pas = 9 if grand else 27; d = 3+(pas/2 if sg > 0 else 0); i = 0
        while d < l.length-2:
            q, q2 = l.interpolate(d), l.interpolate(d+.4); t = (q2.x-q.x, q2.y-q.y); L = math.hypot(*t) or 1; t = (t[0]/L, t[1]/L); no = (t[1]*sg*-1, t[0]*sg); e = h+(.75 if not grand else 1.3); x, z = q.x+no[0]*e, q.y+no[1]*e; pt = Point(x, z)
            if TRO.contains(pt.buffer(.35)) and CRM.distance(pt) > 6 and U.distance(pt) > 1.0 and not any((x-a[0])**2+(z-a[1])**2 < (36 if grand else 140) for a in rev+arb):
                cap = round(math.atan2(-no[0], -no[1]), 3)
                if grand and U.distance(pt) > 3.2 and i % 3: arb.append([r1(x), r1(z)]); (i % 6 == 1 and mob.append([0, r1(x+t[0]*3), r1(z+t[1]*3), cap]))
                else: rev.append([r1(x), r1(z), cap, 1 if (grand or fay) and U.distance(pt) > 2.6 else 0]); (random.random() < .4 and mob.append([1, r1(x+t[0]*1.4), r1(z+t[1]*1.4), cap]))
                i += 1
            d += pas
# --- le tour des îlots, pour les passants ; le réseau, pour les voitures
LP = prep(LIBRE); tours = []
for b in BLOCS:
    if b.area < 300 or not ZONE.buffer(20).intersects(b): continue
    r = b.buffer(1.55).exterior.simplify(.25); d, L, cur = 0, r.length, []; pts = [r.interpolate(k*r.length/max(4, round(r.length/4))) for k in range(max(4, round(r.length/4))+1)]
    for q in pts+[None]:
        if q is not None and LP.contains(q): cur += [r1(q.x), r1(q.y)]
        else: (len(cur) > 16 and tours.append(cur)); cur = []
res = []
for i, (l, w, s, n, h) in enumerate(RU):
    if ZONE.buffer(60).intersects(l) and h > 1.6: noms.append(n) if n not in noms else None; res.append([[v for x, z in l.simplify(.15).coords for v in (r1(x), r1(z))], {'Sens direct': 1, 'Sens inverse': -1}.get(s, 0), r1(h), noms.index(n)])
# --- le square Montholon : la grille aux angles coupés, les pelouses, les allées de sable, les massifs, les arbres (d'après la photo aérienne)
def square():
    X0, X1, Z0, Z1, K = -418.5, -345., -71.5, -16., 5.; TOUR = Polygon([(X0+K, Z0), (X1-K, Z0), (X1, Z0+K), (X1, Z1-K), (X1-K, Z1), (X0+K, Z1), (X0, Z1-K), (X0, Z0+K)]); cx, cz = -382., -44.
    ent = [((X0+K/2, Z1-K/2), (-.7071, .7071)), ((X1-K/2, Z1-K/2), (.7071, .7071)), ((-372., Z0), (0, -1)), ((X0+K/2, Z0+K/2), (-.7071, -.7071))]   # les quatre entrées, tournées vers la rue
    anneau = TOUR.buffer(-3.4).difference(TOUR.buffer(-6.6)); rond = Point(cx, cz).buffer(8.5, 24); voies = unary_union([LineString([p, (p[0]-n[0]*5.4, p[1]-n[1]*5.4)]).buffer(1.55, cap_style=2) for p, n in ent]+[LineString([(cx+a*7, cz+b*7), (cx+a*60, cz+b*60)]).buffer(1.5) for a, b in ((-.72, .55), (.72, .55), (.35, -.93), (-.75, -.5))]); kio = Point(-354.8, -60.2).buffer(4.6, 16); jeu = Polygon([(-361.5, -38.5), (-350.2, -38.5), (-350.2, -31), (-361.5, -31)]); ouv = unary_union([anneau, rond, voies, kio, jeu]).intersection(TOUR)
    herbe = [g for g in TOUR.buffer(-.25).difference(ouv).buffer(-.35).buffer(.35, 4).geoms if g.area > 2]; ceint = TOUR.buffer(-.25).difference(TOUR.buffer(-3.3)); pel = [g for g in herbe if g.distance(TOUR.exterior) > 3]
    ligne = lambda r: [v for x, z in r.coords[:-1] for v in (r2(x), r2(z))]; r2 = lambda v: round(v, 2); GR = []; C = list(TOUR.exterior.coords)
    for a, b in zip(C, C[1:]):   # la grille : des panneaux d'environ deux mètres, sauf devant les portillons
        L = math.dist(a, b); u = ((b[0]-a[0])/L, (b[1]-a[1])/L); ouvs = [t for p, n in ent for t in [(p[0]-a[0])*u[0]+(p[1]-a[1])*u[1]] if abs((p[0]-a[0])*u[1]-(p[1]-a[1])*u[0]) < .05 and 0 < t < L]; bo = [0]+[v for t in ouvs for v in (t-1.72, t+1.72)]+[L]
        for i in range(0, len(bo), 2):
            l = bo[i+1]-bo[i]; n = max(1, round(l/2)); e = l/n; [GR.append([r2(a[0]+u[0]*(bo[i]+(k+.5)*e)), r2(a[1]+u[1]*(bo[i]+(k+.5)*e)), round(math.atan2(-u[1], u[0]), 4), r2(e)]) for k in range(n)]
    MA = [g for g in herbe if g.distance(TOUR.exterior) <= 3]; bu = []; UM = unary_union(MA); q = random.Random(7)
    for i in range(int((X1-X0)/.95)):
        for j in range(int((Z1-Z0)/.95)):
            x, z = X0+(i+.5+q.random()*.5-.25)*.95, Z0+(j+.5+q.random()*.5-.25)*.95
            if UM.buffer(-.45).contains(Point(x, z)) and TOUR.buffer(-1.05).contains(Point(x, z)): bu.append([r2(x), r2(z), r2(.6+q.random()*.6)])
    AR, UP = [], unary_union(pel+MA); 
    for _ in range(4000):
        x, z = X0+q.random()*(X1-X0), Z0+q.random()*(Z1-Z0); p = Point(x, z)
        if UP.buffer(-.8).contains(p) and all(math.dist((x, z), a) > 7.2 for a in AR): AR.append((r2(x), r2(z)))
    arc = [];
    for g in pel:
        r = max(getattr(g.buffer(-.12), 'geoms', [g.buffer(-.12)]), key=lambda t: t.area).exterior; n = max(3, round(r.length/.5))
        for k in range(n): a, b = r.interpolate(k*r.length/n), r.interpolate((k+1)*r.length/n); arc.append([r2((a.x+b.x)/2), r2((a.y+b.y)/2), round(math.atan2(-(b.y-a.y), b.x-a.x), 3)])
    ban = [[r2(cx+math.cos(a)*7.2), r2(cz+math.sin(a)*7.2), round(math.atan2(-math.cos(a), -math.sin(a)), 3)] for a in (.05, 1.15, 2.0, 3.05, 4.0, 5.3)]+[[-352.6, -29.6, 3.1416], [-358.6, -29.6, 3.1416], [-395, Z0+6.2, 3.1416], [-385, Z0+6.2, 3.1416], [X0+6.2, -48, -1.5708], [X0+6.2, -36, -1.5708], [-392, Z1-6.2, 0], [-372, Z1-6.2, 0]]
    dans = lambda x, z: TOUR.buffer(.5).contains(Point(x, z)); global rev, arb, mob; rev = [a for a in rev if not dans(a[0], a[1])]; arb = [a for a in arb if not dans(a[0], a[1])]; mob = [a for a in mob if not dans(a[1], a[2])]
    lam = [[r2(cx+a*9.6), r2(cz+b*9.6)] for a, b in ((-1, -.1), (1, .1), (.1, 1), (-.25, -1))]+[[X0+7.2, Z1-7.2], [X1-7.2, Z1-7.2], [X0+7.2, Z0+7.2], [-368.2, Z0+7.2]]
    return dict(tour=ligne(TOUR.exterior), herbe=[ligne(g.simplify(.03).exterior) for g in pel+MA], massifs=[ligne(g.simplify(.03).exterior) for g in MA], grille=GR, portes=[[r2(p[0]), r2(p[1]), round(math.atan2(n[0], n[1]), 4)] for p, n in ent], buissons=bu, arbres=AR, arceaux=arc, bancs=ban, lampes=lam, kiosque=[-354.8, -60.2], monument=[cx, cz], jeux=[-356.5, -34.8])
SQUARE = square()
feux = [([-188.5, 5.5, *f[2:]] if math.hypot(f[0]+188.24, f[1]-6.62) < 1.2 else f) for f in feux]   # (le feu au bord du trottoir, pas devant l'escalier du métro)
R_ = dict(fac=fac, corps=CO, coins=coins, dalles=dalles, bords=bords, paves=paves, pavesT=pavesT, places=pla, libre=trous(LIBRE.simplify(.06)), zebres=zeb, feux=feux, garees=gar, reverberes=rev, arbres=arb, mobilier=mob, tours=tours, reseau=res, noms=noms, bouts=bouts, eglise=EGLISE, square=SQUARE)
b = gzip.compress(json.dumps(R_, separators=(',', ':'), ensure_ascii=False).encode(), 9); open(SORTIE, 'wb').write(b)
print({k: len(v) for k, v in R_.items()}, 'travées', sum(max(1, round(f[3]/2.625)) for f in fac), len(b)//1024, 'Ko', 'zone', [round(v) for v in SOL.bounds])
if len(sys.argv) > 3:
    from PIL import Image, ImageDraw, ImageFont
    s = 1.5; X0, Z0 = x0-10, z0-10; im = Image.new('RGB', (int((x1-X0+10)*s), int((z1-Z0+10)*s)), '#7a9a5a'); d = ImageDraw.Draw(im); P = lambda x, z: ((x-X0)*s, (z-Z0)*s); pp = lambda r: [P(*r[i:i+2]) for i in range(0, len(r), 2)]
    for k, col in ((3, '#cfc8ba'), (2, '#55565a')):
        for D_ in dalles:
            for g in D_[k]: d.polygon(pp(g[0]), fill=col); [d.polygon(pp(r), fill='#8a8a7a') for r in g[1:]] if 0 else None
    for D_ in dalles:
        for g in D_[2]: d.polygon(pp(g[0]), fill='#55565a')
    for g in trous(TRO): [d.polygon(pp(r), fill='#cfc8ba') for r in g[1:] if Polygon([r[i:i+2] for i in range(0, len(r), 2)]).area < 600 and not U.contains(Polygon([r[i:i+2] for i in range(0, len(r), 2)]).representative_point())] if 0 else None
    for e, br, a, b, c in CO: [d.polygon(pp(r), fill='#c98a6a' if br else '#e6dab8', outline='#a89a78') for r in b]
    for f in fac: n = (math.sin(f[2]), math.cos(f[2])); u = (n[1], -n[0]); d.line([P(f[0]-u[0]*f[3]/2, f[1]-u[1]*f[3]/2), P(f[0]+u[0]*f[3]/2, f[1]+u[1]*f[3]/2)], fill='red', width=2)
    for x, z, c, _ in gar: d.line([P(x-math.cos(c)*2, z+math.sin(c)*2), P(x+math.cos(c)*2, z-math.sin(c)*2)], fill='#2f6fff', width=2)
    for x, z in arb: d.ellipse([P(x-2, z-2), P(x+2, z+2)], fill='#2f8a2f')
    for x, z, c, k in rev: d.ellipse([P(x-1, z-1), P(x+1, z+1)], fill='#ffb000')
    for x, z, c, w in zeb: d.line([P(x-math.cos(c)*w/2, z+math.sin(c)*w/2), P(x+math.cos(c)*w/2, z-math.sin(c)*w/2)], fill='white', width=3)
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 11)
    vu = set()
    for l, w, sn, n, h in RU:
        if n in vu or not ZONE.intersects(l): continue
        vu.add(n); q = l.interpolate(.5, normalized=True); d.text(P(q.x, q.y), n.replace('Rue ', '').replace('Boulevard', 'Bd'), fill='#600080', font=F)
    im.save(sys.argv[3]); print(im.size)

# (10.597) La place Blanche et le boulevard de Clichy, devant le Moulin Rouge, d'après la BD TOPO de l'IGN : tiré de plan.py (même méthode, mêmes sorties), le Moulin Rouge et ses voisins immédiats à part (moulin.py)
#   python pigalle.py <dossier des json IGN> <sortie.bin> [apercu.png]      Repère : x le long du boulevard de Clichy (vers l'est), z vers le sud ; l'origine au milieu de la place, décalée de (3000, 3000)
import json, math, sys, gzip, random, os
from collections import defaultdict
from shapely.geometry import *; from shapely.ops import unary_union, linemerge; from shapely.strtree import STRtree; from shapely.prepared import prep
DOS, SORTIE = sys.argv[1], sys.argv[2]; A = math.atan2(-11.6, 32.4); O = (651045., 6865080.); K0 = 3000.; ca, sa = math.cos(A), math.sin(A); random.seed(9)
R = lambda q: (K0+(q[0]-O[0])*ca+(q[1]-O[1])*sa, K0+(q[0]-O[0])*sa-(q[1]-O[1])*ca)
ZONE = Polygon([(K0+a, K0+b) for a, b in ((-92, -27), (-34, -27), (12, -27), (40, -62), (56, -56), (40, -20), (92, -14), (92, 50), (60, 47), (62, 78), (42, 82), (24, 38), (4, 34), (-14, 78), (-34, 72), (-24, 28), (-78, 40), (-92, 34))])
def poly(p): return Polygon([R(q) for q in p[0]], [[R(q) for q in r] for r in p[1:]]).buffer(0)
B = []; GR = ZONE.buffer(150)
for f in json.load(open(DOS+'/batiment.json'))['features']:
    g = f['geometry']; h = f['properties']['hauteur'] or 12
    if f['properties']['construction_legere']: continue
    for q in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
        p = poly(q)
        if p.geom_type == 'Polygon' and p.area > 14 and GR.contains(p.centroid): B.append([p, h])
MR = Polygon([(K0+a, K0+b) for a, b in ((-32.6, -18.05), (-32.6, -45), (1.5, -45), (1.5, -18.05), (-3.15, -18.05), (-3.15, -11.3), (-3.15, -18.05), (-3.15, -24.7), (-8.85, -24.7), (-8.85, -18.05))]).buffer(0)   # le Moulin Rouge (moulin.py), et le renfoncement de son porche, où l'on entre
DERR = Polygon([(K0+a, K0+b) for a, b in ((-60, -45), (25, -45), (25, -10), (-60, -10))])
def special(p, h): return p.intersection(MR).area > .45*p.area
B = [q for p, h in B for q in ([(g, 12.) for g in getattr(p.difference(DERR), "geoms", [p.difference(DERR)]) if g.area > 20] if p.area > 900 and p.intersection(MR).area > 150 else [(p, h)])]; B = [b for b in B if not special(*b)]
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
    if l.intersection(U).length > .3*l.length: continue   # (les passages couverts, les cours)
    RU.append([l, p['largeur_de_chaussee'] or 4, p['sens_de_circulation'], nom])
print(len(B), 'bâtiments', len(BLOCS), 'îlots', len(RU), 'tronçons')
def demi(l):
    D = sorted(l.interpolate(t, normalized=True).distance(U) for t in (.2, .35, .5, .65, .8)); return D[2]
CH, ROUTES = [], []
for r in RU:
    l, w, s, n = r; D = demi(l); t = max(1.3, min(4.6, D*.34)); h = max(1.7, min(D-t, w/2+2.4)); r.append(h); CH.append(l.buffer(h, cap_style=1))
CHA = unary_union(CH); CHA = CHA.buffer(1.8).buffer(-1.8-2.4).buffer(2.4)
CENTRES = unary_union([r[0] for r in RU])
# --- les façades
IN = prep(ZONE.buffer(70)); fac, corps, S_ = [], [], {}; noms = []
TR = STRtree([r[0] for r in RU])
def rue_de(m): i = TR.nearest(Point(m)); n = RU[i][3]; noms.append(n) if n not in noms else None; return noms.index(n)
for p, h in B:
    if CENTRES.distance(p) > 33 or not IN.contains(p.centroid): continue
    bl = max((BLOCS[i] for i in TB.query(p)), key=lambda b: b.intersection(p).area, default=None)
    if bl is None or bl.intersection(p).area < 5: continue
    bord = bl.exterior.buffer(.45); q = p.simplify(.55); c = list(q.exterior.coords); c = c[::-1] if q.exterior.is_ccw else c; nE = max(2, min(6, round((h-4.4)/3.15))); br = False; mien = []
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
for k, f in enumerate(fac): f.append(7000+k)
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
SOL = ZONE.buffer(90).intersection(CENTRES.buffer(34)).difference(U.buffer(.02)); PLACE = Point(K0+15.5, K0+9.0).buffer(8.5)   # le terre-plein rond de la grille du métro, au milieu de la place
CHA = CHA.intersection(SOL).difference(PLACE).difference(Polygon([(K0+a, K0+b) for a, b in ((-62, -19), (21, -24), (21, -14.2), (-8, -14.3), (-28, -14.8), (-62, -15.9))])); TROU = Polygon([(K0+a, K0+b) for a, b in ((-28.6, .0), (-23.7, .0), (-23.7, 3.0), (-28.6, 3.0))]); TRO = SOL.difference(CHA).difference(TROU); DAL = 120; dalles = []
x0, z0, x1, z1 = SOL.bounds
for i in range(math.floor(x0/DAL), math.ceil(x1/DAL)):
    for j in range(math.floor(z0/DAL), math.ceil(z1/DAL)):
        b = box(i*DAL, j*DAL, (i+1)*DAL, (j+1)*DAL); c, t = CHA.intersection(b).simplify(.08), TRO.intersection(b).simplify(.08)
        if c.area+t.area > 1: dalles.append([i, j, trous(c), trous(t)])
paves = pavesT = []
bords = [[v for x, z in r.simplify(.08).coords for v in (r1(x), r1(z))] for p in geoms(CHA) for r in [p.exterior, *p.interiors]]
LIBRE = ZONE.buffer(3).intersection(SOL.buffer(.02)).buffer(-.37).difference(MR.buffer(.3)).buffer(.05).buffer(-.05)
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
            liv = k % 11 == 5; mb_ = k % 19 == 12; lg = 8.2 if liv else 5.3; q, q2 = l.interpolate(d), l.interpolate(d+.4); t = (q2.x-q.x, q2.y-q.y); L = math.hypot(*t) or 1; t = (t[0]/L, t[1]/L); no = (-t[1]*sg, t[0]*sg); x, z = q.x+no[0]*(h-1.05), q.y+no[1]*(h-1.05); f = sens or sg; cap = round(math.atan2(-t[1]*f, t[0]*f), 3); a_ = lg/2-.15
            car = Polygon([(x+t[0]*a+no[0]*b, z+t[1]*a+no[1]*b) for a, b in ((-a_, -.95), (a_, -.95), (a_, .9), (-a_, .9))]); lib = ZE.distance(Point(x, z)) > lg/2 and CRM.distance(Point(x, z)) > 9.5 and CHA.contains(car) and not any((x-a)**2+(z-b)**2 < 26 for a, b in pris)
            if lib: pris.append((x, z)); pla.append([r1(x), r1(z), cap, 1 if liv else 2 if mb_ else 0]); (_r.random() < (.55 if liv else plein) and gar.append([r1(x), r1(z), cap, 1 if liv else 2 if mb_ else 0])); k += 1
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
_dv = lambda q: -34 < q[0]-K0 < 21 and -19 < q[1]-K0 < -9; _me = lambda q: math.hypot(q[0]-K0+25, q[1]-K0-1.5) < 5.5; arb = [q for q in arb if not _dv(q) and not _me(q)]; rev = [q for q in rev if not _dv(q) and not _me(q)]; mob = [q for q in mob if not _dv(q[1:]) and not _me(q[1:])]; gar = [q for q in gar if not _dv(q)]; pla = [q for q in pla if not _dv(q)]
R_ = dict(fac=fac, corps=CO, coins=coins, dalles=dalles, bords=bords, paves=paves, pavesT=pavesT, places=pla, libre=trous(LIBRE.simplify(.06)), zebres=zeb, feux=feux, garees=gar, reverberes=rev, arbres=arb, mobilier=mob, tours=tours, reseau=res, noms=noms, bouts=bouts)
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
if len(sys.argv) > 3:
    from PIL import Image, ImageDraw
    k = 7; X0, Z0 = K0-110, K0-75; im = Image.new('RGB', (230*k, 165*k), '#222'); d = ImageDraw.Draw(im); T = lambda c: [((x-X0)*k, (z-Z0)*k) for x, z in c]
    def rempl(g, col): [[d.polygon(T(q.exterior.coords), fill=col) for q in __import__('shapely').constrained_delaunay_triangles(p).geoms] if hasattr(__import__('shapely'), 'constrained_delaunay_triangles') else d.polygon(T(p.exterior.coords), fill=col) for p in geoms(g)]
    rempl(SOL, '#bba'); rempl(CHA, '#777'); rempl(LIBRE, '#8b8'); rempl(CHA.intersection(LIBRE), '#575')
    for p, h in B: d.polygon(T(p.exterior.coords), fill='#855', outline='#caa'); d.text(T([(p.centroid.x, p.centroid.y)])[0], str(h), fill='#fff')
    for f in fac: a = f[2]; w = f[3]/2; d.line(T([(f[0]-math.cos(a)*w, f[1]+math.sin(a)*w), (f[0]+math.cos(a)*w, f[1]-math.sin(a)*w)]), fill='#ff0'); d.text(T([(f[0], f[1])])[0], str(f[7]), fill='#ff0')
    d.polygon(T(MR.exterior.coords), outline='#f00'); [d.ellipse([q-4 for q in T([p[:2]])[0]]+[q+4 for q in T([p[:2]])[0]], fill='#0f0') for p in arb]; [d.ellipse([q-3 for q in T([p[:2]])[0]]+[q+3 for q in T([p[:2]])[0]], fill='#fd0') for p in rev]
    [d.line(T(r[0].coords), fill='#0ff') for r in RU]; [d.ellipse([q-6 for q in T([b[:2]])[0]]+[q+6 for q in T([b[:2]])[0]], fill='#f0f') for b in bouts]; im.save(sys.argv[3])

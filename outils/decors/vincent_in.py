# L'intérieur de Saint-Vincent-de-Paul : la nef à deux étages de colonnes, la grande procession peinte, la charpente de bois peint, les doubles bas-côtés, l'arc triomphal, l'abside à fond d'or et sa verrière ronde, le baldaquin doré, la chaire, l'orgue
#   python vincent_in.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, y vers l'autel (y = -z du jeu), le sol à 0
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/vincent.py').read().split("\nW, ZP, YB_ =")[0])
_i = open(ICI+'/vincent.py').read(); exec(_i[_i.index("def pilastre("):_i.index("\ndef niche(")]); _a = sys.argv; sys.argv = ['x', 'x', '8', 'compte']; _k = open(ICI+'/notredame_meubles.py').read(); _m0 = dict(MAT); G0 = G
_vo = volute; exec(_k[_k.index("def sans("):_k.index("# ------------------------------------------------------------------ les personnages propres")]); exec(_k[_k.index("def crucifie("):_k.index("def mort(")].replace("G.at(.022, -.035, .0, ry=.18)", "G.at(-.12, -.035, .0, ry=.18)").replace("boule(.056*math.cos(a), -.03", "boule(.004+.056*math.cos(a), -.03")); exec(_k[_k.index("def roi_genoux("):_k.index("modele('crucifie'")]); exec(_k[_k.index("def peint("):_k.index("def cadre_(")]); exec(_k[_k.index("def rinceau("):_k.index("# ===", _k.index("def rinceau("))]); sys.argv = _a
volute = _vo; from statues import tete, corps, bras
for n, c, k in (('pie', '#bfa67a', dict(tex='taille', ech=1.5)), ('pi2', '#cdb88f', dict(tex='taille', ech=1.5)), ('col', '#c4ab84', dict(tex='granito', ech=.62)), ('cob', '#d8ccb2', dict(tex='granito', ech=.62)), ('stuc', '#b99c68', dict(tex='platre', ech=2.)), ('sol1', '#b9ad98', dict(tex='dalle', ech=2.)), ('sol2', '#5b5650', dict(tex='granito', ech=1.4)), ('sol3', '#8e4a3a', dict(tex='granito', ech=1.4)), ('boi', '#4b2f1b', {}), ('bo2', '#6a4326', {}), ('bo3', '#33200f', {}), ('bpb', '#2f4668', {}), ('bpr', '#7c2f22', {}), ('bpv', '#48603c', {}), ('orp', '#a8742a', {}), ('orb', '#c8953c', {}), ('orf', '#7d5520', {}), ('brz', '#4a3b2a', {}), ('br2', '#7a5c30', {}), ('mbl', '#d0c5b0', dict(tex='granito', ech=.5)), ('mbr', '#7a4a42', dict(tex='granito', ech=1.4)), ('mbv', '#55624f', dict(tex='granito', ech=1.4)), ('lave', '#ffffff', dict(tex='vincent', ech=1.)), ('chair', '#dca985', {}), ('brun', '#5a3520', {}), ('dore', '#c8953c', {}), ('chene', '#5f3c20', {}), ('chenef', '#3f2714', {}), ('noyer', '#7d5230', {}), ('paille', '#c9a55c', {}), ('etain', '#b4b3ab', {}), ('etainf', '#8f8e87', {}), ('nuit', '#141210', {}), ('cire', '#f6ecd2', {}), ('vlr', '#7c1018', {}), ('nir', '#17171a', {}), ('gl', '#fff3d0', {}), ('gj', '#f0cf62', {}), ('gb', '#f6f1df', {}), ('gvr', '#a8322c', {}), ('gvb', '#2f56a8', {}), ('gvv', '#3f8050', {}), ('gvo', '#d99a34', {}), ('gvi', '#7a4a90', {}), ('gvc', '#cfc0a0', {}), ('gch', '#e6b794', {}), ('fnt', '#1f2a26', {})): mat(n, c, **k)
HN, YA, YC, RA_ = 8., 44., 49., 7.7; Z1, Z2, Z3, Z4 = 9.2, 10.2, 13.1, 20.6; XB, XM = 12.7, 17.2; ZS = 1.0; NB = 11; PAS = 4.
YK = [PAS*i for i in range(1, NB)]
def fut(x, y, z, h, r, m, n=16): lathe(x, y, z, [(r*1.36, 0), (r*1.38, r*.16), (r*1.20, r*.30), (r*1.12, r*.38), (r*1.18, r*.54), (r*1.02, r*.70), (r, r*.8), (r*.99, h*.35), (r*.86, h)], m, F3(n, 11, 7), L=2.2)
def chap_i(x, y, z, r, rz=0):   # le chapiteau ionique : les oves, les volutes, le tailloir
    with G.at(x, y, z, rz=rz):
        lathe(0, 0, 0, [(r*.88, 0), (r*.95, r*.06), (r*.88, r*.12), (r*1.05, r*.42), (r*.98, r*.55)], 'pi2', F3(16, 10, 7), L=9); lz(-r*1.12, r*1.12, -r*1.0, r*1.0, r*.55, r*.86, 'pi2', .02); lz(-r*1.30, r*1.30, -r*1.18, r*1.18, r*.86, r*1.05, 'pi2', .02)
        for s in S2:
            tube([(s*r*1.10, -r*1.02, r*.42), (s*r*1.10, r*1.02, r*.42)], r*.40, 'pi2', F3(12, 8, 6), L=9)
            if not (LOIN or MOB): [tube([(s*(r*1.10)+s*r*.40*math.exp(-.17*u)*math.cos(u+pi/2), f*r*1.05, r*.42+r*.40*math.exp(-.17*u)*math.sin(u+pi/2)) for u in np.linspace(0, 3.6*pi, 20)], r*.06, 'pi2', 4, L=9) for f in S2]
def col_i(x, y, z, h, r, m='col', rz=0): bx(x-r*1.4, x+r*1.4, y-r*1.4, y+r*1.4, z, z+r*.3, 'pi2', .02, 9); fut(x, y, z+r*.3, h-r*1.35, r, m); chap_i(x, y, z+h-r*1.05, r, rz)
def col_c(x, y, z, h, r):   # l'étage : la colonne corinthienne, plus claire
    bx(x-r*1.4, x+r*1.4, y-r*1.4, y+r*1.4, z, z+r*.3, 'pi2', .02, 9); fut(x, y, z+r*.3, h-r*2.7, r, 'cob', 14); z1 = z+h-r*2.4; lathe(x, y, z1, [(r*.86, 0), (r*.88, r*1.0), (r*1.2, r*1.9), (r*1.25, r*2.0)], 'pi2', F3(12, 8, 6), L=9); bx(x-r*1.4, x+r*1.4, y-r*1.4, y+r*1.4, z1+r*2.05, z1+r*2.4, 'pi2', .02, 9)
    if LOIN: return
    for q, (zf, hf, dec, k) in enumerate(((.05, .85, 0, F_(8, 6)), (.55, 1.0, .5, F_(8, 6)))): [lisr([(x+r*.86*math.cos(a), y+r*.86*math.sin(a), z1+r*zf), (x+r*1.02*math.cos(a), y+r*1.02*math.sin(a), z1+r*(zf+hf*.65)), (x+r*1.38*math.cos(a), y+r*1.38*math.sin(a), z1+r*(zf+hf*.85))], [r*.24, r*.26, r*.08], 'pi2', 4, F_(3, 2)) for a in (np.arange(k)+dec)*2*pi/k]
    [boule(x+r*1.32*sx, y+r*1.32*sy, z1+r*1.72, r*.22, 'pi2', nu=7, nv=5) for sx in S2 for sy in S2]
def cote_x(s, u):   # un repère collé au côté s : x local vers l'autel (ou vers l'entrée), -y local vers l'axe
    return G.at(s*u, 0, 0, rz=-s*pi/2)
def sol():
    n = 22
    for i in range(int(XM*2/1.72)):
        for j in range(int(YA/1.76)): x0, y0 = -XM+i*1.72, j*1.76; nappe([[(x, y, 0) for x in (x0, x0+1.72)] for y in (y0, y0+1.76)], 'sol1', vers=(0, 0, 1), L=9)
        if LOIN: break
    if LOIN: nappe([[(x, y, 0) for x in (-XM, XM)] for y in (0, YA)], 'sol1', vers=(0, 0, 1), L=9)
    for x in np.arange(-6.02, 6.1, 1.72):   # les cabochons noirs et rouges, la bande de l'allée
        LOIN or [G.add([(x+d*math.cos(a), y+d*math.sin(a), .004) for a in np.arange(4)*pi/2], [np.arange(4)[None]], ('sol2', 'sol3')[int(round(x/1.72+y/1.76)) % 2], L=9) for y in np.arange(1.76, YA-.5, 1.76) for d in (.30,)]
    for s in S2:
        a, b = sorted((s*1.25, s*1.45)); nappe([[(x, y, .005) for x in (a, b)] for y in np.linspace(.6, YA-3, 26)], 'sol2', vers=(0, 0, 1), L=9)
        a, b = sorted((s*HN+.75, s*HN-.75)); nappe([[(x, y, .0045) for x in (a, b)] for y in np.linspace(0, YA, 24)], 'sol3', vers=(0, 0, 1), L=9)
    LOIN or [(lz(-.42, .42, y, y+1.1, .002, .010, 'nir', 0), [lz(-.40, .40, y+.04+.075*k, y+.075+.075*k, .008, .014, 'fnt', 0) for k in range(14)], [lz(u-.012, u+.012, y, y+1.1, .010, .016, 'fnt', 0) for u in (-.4, -.2, 0, .2, .4)]) for y in np.arange(6, 38, 7.9)]   # les bouches de chaleur
def nef(s):
    r1 = .64
    for y in YK: col_i(s*HN, y, 0, Z1, r1, rz=pi/2)
    [col_i(s*XB, y, 0, Z1, .52, rz=pi/2) for y in YK]; [col_c(s*HN, y, Z3, Z4-Z3, .40) for y in YK]
    with cote_x(s, HN):   # la face vers la nef ; u = position le long de la nef (signe selon le côté)
        a, b = sorted((-s*0, -s*-0)); U0, U1 = (-YA, 0) if s < 0 else (0, YA)
        U0, U1 = (0, YA) if s < 0 else (-YA, 0); nb = 24
        P = lambda prof, m: nappe([[(u, -e, z) for u in np.linspace(U0, U1, nb)] for e, z in prof], m, vers=(0, -1, 0), L=9)
        P([(.62, Z1), (.62, Z1+.28)], 'pie'); P([(.62, Z1+.28), (.68, Z1+.30), (.68, Z1+.58), (.74, Z1+.62), (.84, Z1+.74), (.84, Z1+.80), (.60, Z1+.86), (.60, Z2+.02)], 'pi2'); nappe([[(u, e, Z1) for u in np.linspace(U0, U1, nb)] for e in (-.62, .62)], 'pi2', vers=(0, 0, -1), L=9)
        LOIN or [lz(u-.07, u+.07, -.80, -.70, Z1+.60, Z1+.70, 'pi2', .01) for u in np.arange(U0+.1, U1, .30)]
        # la procession d'Hippolyte Flandrin : saints et saintes en marche vers l'autel, sur fond d'or
        y0 = 1120 if s < 0 else 1340; e_ = Z3-Z2-.16; lg = e_/220*2048; v = lambda k: 1-(y0+220*(1-k))/2048
        nappe([[(u, -.60, z) for u in np.linspace(U0, U1, 45)] for z in np.linspace(Z2, Z3-.16, 5)], 'lave', uv=[[(u/lg*(1 if s < 0 else 1), v(.004+.992*k)) for u in np.linspace(U0, U1, 45)] for k in np.linspace(0, 1, 5)], vers=(0, -1, 0), L=9)
        P([(.60, Z3-.18), (.66, Z3-.16), (.70, Z3-.06), (.82, Z3+.02), (.86, Z3+.14), (.50, Z3+.16)], 'pi2'); nappe([[(u, e, Z3+.15) for u in np.linspace(U0, U1, nb)] for e in (-.6, 9.)], 'bo2', vers=(0, 0, 1), L=9)
        for k in range(NB):   # la balustrade de bronze de la tribune
            c = U0+PAS*(k+.5); LOIN or [lz(c-1.55, c+1.55, -.06, .06, Z3+z, Z3+z+.07, 'br2', .01) for z in (.22, 1.02)]; LOIN or [(tube([(c+u, 0, Z3+.25), (c+u+.36, 0, Z3+1.04)], .022, 'br2', 4, L=9), tube([(c+u+.36, 0, Z3+.25), (c+u, 0, Z3+1.04)], .022, 'br2', 4, L=9), boule(c+u+.18, 0, Z3+.64, .06, 'orp', nu=6, nv=4)) for u in np.arange(-1.5, 1.2, .38)]
        P([(.42, Z4), (.42, Z4+.3), (.48, Z4+.32), (.48, Z4+.6), (.70, Z4+.76), (.78, Z4+.95), (0, Z4+1.0)], 'pi2'); nappe([[(u, e, Z4) for u in np.linspace(U0, U1, nb)] for e in (-.42, .42)], 'pi2', vers=(0, 0, -1), L=9)
        LOIN or [rosace(u, Z4+.46, .13, -.49, 'orp', 6) for u in np.arange(U0+.5, U1, 1.0)]
        # derrière : le mur haut et ses fenêtres
        with G.at(0, 4.7, 0):
            nappe([[(u, 0, z) for u in np.linspace(U0, U1, nb)] for z in (Z3, Z3+1.8)], 'stuc', vers=(0, -1, 0), L=9); nappe([[(u, 0, z) for u in np.linspace(U0, U1, nb)] for z in (Z4-1.2, Z4+1.)], 'stuc', vers=(0, -1, 0), L=9)
            for k in range(NB): c = U0+PAS*(k+.5); [nappe([[(u, 0, z) for u in q] for z in (Z3+1.8, Z4-1.2)], 'stuc', vers=(0, -1, 0), L=2) for q in ((c-2, c-1.1), (c+1.1, c+2))]; profil([(c-1.1, Z3+1.8), (c+1.1, Z3+1.8), (c+1.1, Z4-1.2), (c-1.1, Z4-1.2)], [(-.12, 0), (-.12, .06), (0, .08), (.02, -.25)], 'pi2', L=9)
            nappe([[(u, e, Z4) for u in (U0, U1)] for e in (-4.7, 0)], 'stuc', vers=(0, 0, -1), L=9)
def plafond_bas(s):   # les caissons de bois peint des bas-côtés
    z = Z1+.35
    for xa, xb in ((HN+.6, XB), (XB, XM)):
        a, b = sorted((s*xa, s*xb)); nappe([[(x, y, z+.55) for x in (a, b)] for y in np.linspace(0, YA, 12)], 'bpr', vers=(0, 0, -1), L=9)
        for k in range(NB+1): bx(a, b, PAS*k-.22, PAS*k+.22, z-.10, z+.6, 'boi', .02, 9); LOIN or [rosace_b((a+b)/2+q, PAS*k, z-.10, .13) for q in (-1.1, 0, 1.1)]
        if LOIN: continue
        for k in range(NB):
            for i in range(1, 3): u = a+(b-a)*i/3; bx(u-.09, u+.09, PAS*k+.22, PAS*(k+1)-.22, z+.12, z+.58, 'bo2', .01, 9)
            for j in range(1, 3): yy = PAS*(k+j/3); bx(a, b, yy-.09, yy+.09, z+.12, z+.58, 'bo2', .01, 9)
            for i in range(3):
                for j in range(3): cx, cy = a+(b-a)*(i+.5)/3, PAS*(k+(j+.5)/3); G.add([(cx+.42*math.cos(t), cy+.40*math.sin(t), z+.535) for t in np.arange(12)*pi/6], [np.arange(12)[None], np.arange(12)[::-1][None]], ('bpb', 'bpv')[(i+j+k) % 2], L=9); rosace_b(cx, cy, z+.53, .24)
    a, b = sorted((s*(XB-.5), s*(XB+.5))); bx(a, b, 0, YA, Z1, Z1+.95, 'bo2', .03, 4)
def rosace_b(x, y, z, r): A = np.arange(12)*pi/6; G.add([(x+r*(1 if i % 2 else .55)*math.cos(a), y+r*(1 if i % 2 else .55)*math.sin(a), z-.015) for i, a in enumerate(A)]+[(x, y, z-.05)], [np.array([[(i+1) % 12, i, 12] for i in range(12)])], 'orp', L=9, ang=20); G.add([(x+r*.3*math.cos(a), y+r*.3*math.sin(a), z-.03) for a in A[::2]]+[(x, y, z-.03-r*.3)], [np.array([[(i+1) % 6, i, 6] for i in range(6)])], 'orb', L=9)
def charpente():
    zt = Z4+1.; H_ = 4.6; l = HN+.1
    for s in S2:   # les deux versants, leurs caissons peints
        nappe([[(s*l*(1-t), y, zt+.5+H_*t) for t in np.linspace(0, 1, 5)] for y in np.linspace(0, YA, 24)], 'boi', vers=(-s*.5, 0, -1), L=9); nappe([[(s*x, y, z) for y in np.linspace(0, YA, 24)] for x, z in ((l, zt-.05), (l, zt+.55))], 'bo2', vers=(-s, 0, 0), L=9)
        dx, dz = -s*l, H_; n = math.hypot(dx, dz); nx, nz = s*H_/n*-1, -l/n
        for t in np.linspace(.0, 1, 7): x, z = s*l*(1-t), zt+.5+H_*t; tube([(x+nx*.1, 0, z+nz*.1), (x+nx*.1, YA, z+nz*.1)], .13, 'bo2', 4, L=4)
        if LOIN: continue
        for k in range(NB*2):   # les chevrons, les caissons : bleu, rouge, vert et or
            y = PAS*k/2; tube([(s*l+nx*.06, y, zt+.5+nz*.06), (nx*.06, y, zt+.5+H_+nz*.06)], .09, 'bo2', 4, L=2)
            for q in range(6):
                t = (q+.5)/6; x, z = s*l*(1-t)+nx*.02, zt+.5+H_*t+nz*.02; tx, tz = dx/n, dz/n; m = ('bpb', 'bpr', 'bpv')[(q+k) % 3]; w, h = .62, .80
                f = lambda a, b, e: (x+tx*a+nx*e, y+PAS/4+b, z+tz*a+nz*e); G.add([f(-w, -h, 0), f(w, -h, 0), f(w, h, 0), f(-w, h, 0)], [np.arange(4)[None], np.arange(4)[::-1][None]], m, L=9)
                for a in (0, 1): c, sn = (1, 0) if a else (0, 1); G.add([f(-.42*c-.05*sn, -.42*sn-.05*c, .015), f(.42*c-.05*sn, .42*sn-.05*c, .015), f(.42*c+.05*sn, .42*sn+.05*c, .015), f(-.42*c+.05*sn, -.42*sn+.05*c, .015)], [np.arange(4)[None], np.arange(4)[::-1][None]], 'orp', L=9)
                p = f(0, 0, .03); boule(*p, .11, 'orb', nu=6, nv=4)
    for k in range(NB+1):   # les fermes : l'entrait, le poinçon, les contrefiches, le décor d'or
        y = min(max(PAS*k, .3), YA-.3); bx(-l, l, y-.26, y+.26, zt, zt+.52, 'boi', .03, 3); tube([(0, y, zt+.5), (0, y, zt+.4+H_)], .19, 'boi', 6, L=9)
        for s in S2: tube([(s*l, y, zt+.35), (0, y, zt+H_+.2)], .20, 'boi', 4, L=9); tube([(0, y, zt+.8), (s*l*.5, y, zt+H_*.52)], .13, 'bo2', 4, L=9); tube([(s*l*.5, y, zt+.5), (s*l*.5, y, zt+H_*.55)], .13, 'bo2', 4, L=9); lz(*sorted((s*l, s*(l-1.1))), y-.22, y+.22, zt-.35, zt+.02, 'bo2', .05)
        if LOIN: continue
        for f in S2: [(lz(x-.52, x+.52, *sorted((y+f*.262, y+f*.268)), zt+.10, zt+.42, ('bpb', 'bpr')[i % 2], 0), lz(x-.06, x+.06, *sorted((y+f*.268, y+f*.274)), zt+.12, zt+.40, 'orp', 0), lz(x-.40, x+.40, *sorted((y+f*.268, y+f*.274)), zt+.22, zt+.30, 'orp', 0)) for i, x in enumerate(np.arange(-7.2, 7.3, 1.2))]
        [lz(-l, l, y-.27, y+.27, zt+z, zt+z+.035, 'orp', 0) for z in (.03, .455)]
def bas_mur(s):   # le mur des chapelles : les boiseries, les grandes verrières, les pilastres
    with cote_x(s, XM):
        U0 = 0 if s < 0 else -YA
        for k in range(NB):
            c = U0+PAS*(k+.5); lz(c-2, c+2, -.02, .3, 0, 3.0, 'chenef', 0, 2); [nappe([[(u, 0, z) for u in q] for z in (3.0, Z1+.95)], 'stuc', vers=(0, -1, 0), L=1.6) for q in ((c-2, c-1.05), (c+1.05, c+2))]; [nappe([[(u, 0, z) for u in (c-1.05, c+1.05)] for z in q], 'stuc', vers=(0, -1, 0), L=2) for q in ((3.0, 3.5), (8.2, Z1+.95))]
            profil([(c-1.05, 3.5), (c+1.05, 3.5), (c+1.05, 8.2), (c-1.05, 8.2)], [(-.30, 0), (-.30, .06), (-.10, .12), (-.02, .10), (.02, -.28)], 'pi2', L=9); pilastre(c-2, .95, .0, Z1, 0, .20); lz(c-2, c+2, -.12, 0, 2.9, 3.08, 'chene', .02); lz(c-2, c+2, -.08, 0, 0, .28, 'chene', .02)
            if LOIN: continue
            for q in range(4): u = c-1.12+q*.75; profil([(u-.29, .45), (u+.29, .45), (u+.29, 2.7), (u-.29, 2.7)], [(0, .02), (0, .06), (.03, .08), (.08, .03)], 'noyer', L=9)
            if k % 3 == 1:   # le confessionnal : ses trois loges, ses rideaux, son fronton
                lz(c-1.35, c+1.35, -1.0, 0, 0, .14, 'chene', .02); [lz(u-.07, u+.07, -1.0, 0, .1, 2.55, 'chene', .02) for u in (c-1.3, c-.45, c+.45, c+1.3)]; lz(c-1.45, c+1.45, -1.1, 0, 2.5, 2.75, 'chene', .04); lz(c-.42, c+.42, -.92, -.86, .1, 1.1, 'noyer', .01); [nappe([[(u0+.86*t-.0, -.80-.045*math.sin(t*26), z) for t in np.linspace(0, 1, 19)] for z in (.35 if abs(u0-c) > .5 else 1.1, 2.45)], 'vlr', vers=(0, -1, 0), L=9) for u0 in (c-1.29, c-.43, c+.43)]; G.add([(c-.7, -.9, 2.75), (c+.7, -.9, 2.75), (c, -.9, 3.3)], [np.array([[0, 1, 2]])], 'chene', L=9); tube([(c, -.88, 3.2), (c, -.88, 3.7)], .03, 'orp', 5, L=9); tube([(c-.15, -.88, 3.52), (c+.15, -.88, 3.52)], .03, 'orp', 5, L=9)
            elif k % 3 == 2: lathe(c, -.75, 0, [(.42, 0), (.42, .12), (.30, .2), (.28, 1.0), (.38, 1.1), (.40, 1.22), (0, 1.22)], 'mbl', F3(14, 9, 6), L=9); statue(('ap0', 'ap1', 'vier')[k//3 % 3] if k//3 % 3 < 2 else 'ap0', ((-.75, -.55, -.02), (.75, .45, 2.3)), .034, 1700, saint(k//3 % 2), 'mbl', 400, c, -.75, 1.22, 1.0, mir=-1 if k > 5 else 1)
            else:   # une station du chemin de croix, et le banc d'œuvre
                profil([(c-.55, 1.35), (c+.55, 1.35), (c+.55, 2.55), (c-.55, 2.55)], [(0, .10), (0, .18), (.08, .20), (.14, .08)], 'orp', L=9); lz(c-.5, c+.5, -.11, -.08, 1.4, 2.5, 'orf', 0); [relief_(('p0', 'p1', 'pf')[q], c-.28+.28*q, -.13, 1.45, .90, (.5, 0, -.5)[q], 'orp') for q in range(3)]; tube([(c+.05, -.2, 1.55), (c+.38, -.2, 2.42)], .025, 'orb', 4, L=9)
        if s < 0: pass
def relief_(n, x, y, z, h, rz, m): V_, T_ = statues.MOD[n]; k = h/V_[:, 2].max(); G.at(x, y, z, rz=rz).__enter__(); G.add(V_*k, [T_], m, L=99, ang=62); G.st.pop()
def arc_t(R, y0, y1, z, m, vers_y=-1, n=33): A = np.linspace(0, pi, F3(n, 21, 11)); nappe([[(r*math.cos(a), y, z+r*math.sin(a)) for a in A] for r, y in ((R, y1), (R, y0))], m, L=9)
ZA = 12.4; RG = 6.5
def triomphe():
    """le mur de l'arc : les deux piles, l'archivolte peinte, les anges des écoinçons, l'inscription, les médaillons"""
    A = np.linspace(0, pi, F3(37, 21, 11)); zt = Z4+6.2
    with G.at(0, YA, 0):
        for s in S2:
            a, b = sorted((s*RG, s*HN)); lz(a, b, 0, 1.4, 0, ZA-.9, 'pie', .02, 1.6); [pilastre(s*(RG+HN)/2, 1.2, 1.0, 9.1, 0, .16)]; tour([(a, 0), (b, 0), (b, 1.4), (a, 1.4)], [(0, ZA-1.6), (.10, ZA-1.5), (.10, ZA-1.1), (.30, ZA-.9), (.36, ZA-.5), (.40, ZA-.3), (0, ZA)], 'pi2', 9); lz(a, b, 0, 1.4, ZA-1., ZA+.02, 'pi2', .02)
            nappe([[(s*x, 0, z) for x in (RG, HN+.1)] for z in (ZA, zt)], 'stuc', vers=(0, -1, 0), L=2)
        nappe([[(RG*math.cos(a), 0, z) for a in A] for z in (0,)]+[], 'stuc') if False else nappe([[((RG+.02)*math.cos(a), 0, ZA+RG*math.sin(a)) for a in A], [((RG+.02)*math.cos(a), 0, zt) for a in A]], 'stuc', vers=(0, -1, 0), L=1.6)
        nappe([[(r*math.cos(a), y, ZA+r*math.sin(a)) for a in A] for r, y in ((RG+1.02, 0), (RG+1.0, -.14), (RG+.86, -.18), (RG+.80, -.10), (RG+.20, -.10), (RG+.14, -.18), (RG, -.18), (RG, 0))], 'pi2', L=9); nappe([[(r*math.cos(a), -.105, ZA+r*math.sin(a)) for a in A] for r in (RG+.78, RG+.22)], 'bpb', vers=(0, -1, 0), L=9)
        for i in range(5): a, b = A[i*(len(A)-1)//5], A[(i+1)*(len(A)-1)//5]; c = (a+b)/2; S_ = np.linspace(a, b, F3(8, 5, 3)); nappe([[(RG*math.cos(t), y, ZA+RG*math.sin(t)) for t in S_] for y in (0, 1.4)], 'bpr', vers=(-math.cos(c), 0, -math.sin(c)), L=9)
        LOIN or [(G.add([((RG+.5)*math.cos(t)+.21*math.cos(q), -.115, ZA+(RG+.5)*math.sin(t)+.21*math.sin(q)) for q in np.arange(12)*pi/6], [np.arange(12)[None], np.arange(12)[::-1][None]], ('orb', 'bpr')[i % 2], L=9), boule((RG+.5)*math.cos(t), -.12, ZA+(RG+.5)*math.sin(t), .10, ('bpr', 'orb')[i % 2], (1, .5, 1), 8, 5)) for i, t in enumerate(np.linspace(.05, pi-.05, 33))]
        LOIN or [[boule((RG-.05)*math.cos(t), y, ZA+(RG-.05)*math.sin(t), .16, 'orp', nu=8, nv=5) for y in (.35, .7, 1.05)] for t in np.linspace(.06, pi-.06, 27)]
        for s in S2:   # les anges volants des écoinçons
            with G.at(s*5.9, -.10, ZA+6.15, ry=s*.75): relief_('ang', 0, 0, -.9, 2.1, -s*.35, 'pi2')
        z = ZA+RG+1.15; lz(-HN, HN, -.10, 0, z, z+.9, 'pi2', .02, 3); lettres('GLORIA IN EXCELSIS DEO', 0, -.10, z+.22, .46, .03, 'orf', 'LiberationSerif-Bold.ttf', 1.35); bande(-HN, HN, [(0, z+.9), (.22, z+.98), (.36, z+1.15), (.38, z+1.3), (0, z+1.4)], 'pi2')
        z += 2.15; lz(-HN, HN, -.03, 0, z-.72, z+.72, 'bpb', 0, 3); LOIN or [(lathe_y0(x, -.03, z, [(.58, 0), (.58, .08), (.48, .10), (.46, .02), (0, .02)], 'orp'), relief_(('a0', 'a1', 'fem', 'a2', 'a3', 'fem', 'a4')[i], x, .02, z-1.42, 1.72, 0, 'pi2') if False else boule(x, -.06, z+.05, .20, 'chair', (.85, .5, 1.15), 10, 7), boule(x, -.04, z+.12, .23, 'brun', (.9, .45, 1.1), 10, 7) if False else boule(x, -.05, z-.32, .28, ('vlr', 'bpv', 'orf')[i % 3], (1.1, .35, .6), 10, 6)) for i, x in enumerate(np.linspace(-6.6, 6.6, 7))]
        [lz(-HN, HN, -.09, 0, z+q, z+q+.10, 'orp', .02, 9) for q in (-.80, .72)]
    for s in S2: nappe([[(s*x, YA, z) for x in np.linspace(HN-.1, HN+4.8, 5)] for z in np.linspace(Z1+.9, Z4+1, 7)], 'stuc', vers=(0, -1, 0), L=9)
    # le bout des bas-côtés : les deux autels
    for s in S2:
        a, b = sorted((s*(HN-.1), s*XM)); nappe([[(x, YA, z) for x in np.linspace(a, b, 8)] for z in np.linspace(0, Z1+.95, 7)], 'stuc', vers=(0, -1, 0), L=9)
        with G.at(s*12.7, YA, 0):
            [lz(-2.6+.3*k, 2.6-.3*k, -2.4+.4*k, 0, .16*k, .16*k+.16, 'mbl', .02, 2) for k in range(2)]; lz(-1.3, 1.3, -1.35, -.35, .32, 1.30, 'mbl', .02); lz(-1.42, 1.42, -1.45, -.25, 1.28, 1.40, 'mbl', .03); [col_i(q*1.9, -.55, .32, 5.0, .20, 'mbr') for q in S2]; lz(-2.4, 2.4, -.9, 0, 5.32, 5.8, 'pi2', .04); G.add([(-2.5, -.85, 5.8), (2.5, -.85, 5.8), (0, -.85, 7.0)], [np.array([[0, 1, 2]])], 'pi2', L=9); lz(-1.5, 1.5, -.12, -.02, 1.4, 5.2, 'bpb' if s < 0 else 'mbv', 0, 2); [lz(-1.0+.7*k, -.4+.7*k, -1.37, -1.34, .5, 1.15, 'orp', .02) for k in range(3)]
            relief_('vie' if s < 0 else 'a2', 0, -.62, 1.9, 2.6, 0, 'mbl'); lathe(0, -.62, 1.4, [(.5, 0), (.5, .1), (.4, .2), (.4, .4), (.5, .5), (0, .5)], 'mbl', 14, L=9); [cierge_(q*x, -1.0, 1.4, .8) for q in S2 for x in (.75, 1.1)]
def cierge_(x, y, z, h, m='orb'): lathe(x, y, z, [(.10, 0), (.10, .03), (.03, .10), (.05, h*.35), (.022, h*.45), (.022, h*.62), (.07, h*.66), (.07, h*.68), (0, h*.68)], m, F3(9, 7, 5), L=9); lathe(x, y, z+h*.68, [(.024, 0), (.022, h*.55), (0, h*.56)], 'cire', 6, L=9)
def cyl(R, z0, z1, m, uv=None, n=10, nz=2, ext=1.6):   # le mur rond de l'abside et ses retours droits jusqu'à l'arc, vu de dedans
    PH = np.linspace(-pi/2, pi/2, F3(41, 25, 13)); L_ = pi*R+2*ext; Q = [(-R, YC-ext+ext*t, i) for i, t in enumerate((0,))]+[(R*math.sin(p), YC+R*math.cos(p), 0) for p in PH]+[(R, YC-ext, 0)]; S_ = np.cumsum([0]+[math.dist(Q[i][:2], Q[i+1][:2]) for i in range(len(Q)-1)]); k = max(1, (len(Q)-1)//F3(10, 6, 4))
    for i in range(0, len(Q)-1, k): q = range(i, min(i+k, len(Q)-1)+1); c = Q[(q[0]+q[-1])//2]; nappe([[(Q[j][0], Q[j][1], z) for j in q] for z in np.linspace(z0, z1, nz)], m, uv=[[(uv[0]+(uv[1]-uv[0])*S_[j]/S_[-1], uv[2]+(uv[3]-uv[2])*t) for j in q] for t in np.linspace(0, 1, nz)] if uv else None, vers=(-c[0], YC-1-c[1], 0), L=9)
def anneau(prof, m, ext=1.6):   # une moulure qui suit l'abside : (rayon, z)
    PH = np.linspace(-pi/2, pi/2, F3(41, 25, 13)); nappe([[(-R, YC-ext, z)]+[(R*math.sin(p), YC+R*math.cos(p), z) for p in PH]+[(R, YC-ext, z)] for R, z in prof], m, L=9); nappe([[(-R, YC-ext, z)]+[(R*math.sin(p), YC+R*math.cos(p), z) for p in PH]+[(R, YC-ext, z)] for R, z in prof[::-1]], m, L=9)
def or_uv(a, b, i, j): return ((25+165*(.03+.94*abs((a*3.0+i) % 2-1)))/2048, 1-(50+230*(.03+.94*abs((b*2.0+j) % 2-1)))/2048)
def abside():
    ext = YC-YA-1.4; z0 = ZS; h = 7.2; R = RA_
    nappe([[(x, y, z0) for x in np.linspace(-9, 9, 12)] for y in np.linspace(YA-3.2, YC+9, 12)], 'sol1', vers=(0, 0, 1), L=9); [lz(-HN+.7 if k else -HN+.7, HN-.7, YA-3.2-.36*k, YA-3.1-.36*k+.4, 0, ZS-.2*k, 'mbl', .02, 1.6) for k in range(5)]
    cyl(R+.55, z0, z0+h, 'brz', ext=ext); PC = np.linspace(-pi/2+.10, pi/2-.10, 11)
    for p in PC: col_i((R-.15)*math.sin(p), YC+(R-.15)*math.cos(p), z0, h, .42, rz=-p)
    if not LOIN:   # les grilles de bronze doré entre les colonnes
        for a, b in zip(PC, PC[1:]):
            m_ = (a+b)/2; w = (R+.45)*(b-a)/2
            with G.at((R+.45)*math.sin(m_), YC+(R+.45)*math.cos(m_), z0, rz=-m_): [tube([(x, -.02, 1.6), (x, -.02, 6.9)], .016, 'br2', 4, L=9) for x in np.linspace(-w, w, 9)]; [tube([(-w, -.02, z), (w, -.02, z)], .016, 'br2', 4, L=9) for z in np.arange(1.6, 7, .30)]; [boule(x, -.04, z, .035, 'orp', nu=5, nv=3) for x in np.linspace(-w, w, 9)[1:-1:2] for z in np.arange(1.9, 6.9, .6)]; lz(-w, w, -.10, .1, 0, 1.55, 'mbr', .02); lz(-w+.2, w-.2, -.12, -.09, .3, 1.3, 'mbv', .02)
    z = z0+h; anneau([(R+.55, z), (R-.55, z), (R-.55, z+.32), (R-.62, z+.36), (R-.62, z+.62), (R-.85, z+.80), (R-.90, z+.98), (R+.0, z+1.02)], 'pi2', ext); zf = z+1.0
    cyl(R, zf, zf+1.95, 'lave', uv=(0, 1, 1-1118/2048, 1-902/2048), ext=ext, nz=3); zc = zf+1.95; anneau([(R, zc), (R-.08, zc+.05), (R-.10, zc+.25), (R-.42, zc+.42), (R-.48, zc+.62), (R+.02, zc+.72)], 'pi2', ext)
    if not LOIN: [boule((R-.32)*math.sin(p), YC+(R-.32)*math.cos(p), zc+.30, .07, 'pi2', nu=6, nv=4) for p in np.linspace(-pi/2, pi/2, 90)]
    # le cul-de-four : le Christ en majesté, à fond d'or
    zd = zc+.65; E_ = np.linspace(0, pi/2, F3(25, 17, 9)); K = F3(8, 6, 4); LM = math.radians(68); globals().update(ZD=zd)
    lim = lambda e: min(pi/2, LM/max(.05, math.cos(e))**.6)
    P_ = lambda p, e: (R*math.cos(e)*math.sin(p), YC+R*math.cos(e)*math.cos(p), zd+R*math.sin(e))
    for k in range(K):
        a, b = -1+2*k/K, -1+2*(k+1)/K; T = np.linspace(a, b, F3(9, 6, 4)); c = P_((a+b)/2*pi/2, .5); rows = [e for e in E_ if e <= math.radians(56.5)]; nappe([[P_(t*lim(e), e) for t in T] for e in rows], 'lave', uv=[[(.5+t*lim(e)/LM*.5*math.cos(e)**.6*.998, 1-(886-884*e/math.radians(57))/2048) for t in T] for e in rows], vers=(-c[0], YC-c[1], zd-c[2]), L=9)
        hi = [rows[-1]]+[e for e in E_ if e > rows[-1]]; nappe([[P_(t*pi/2, e) for t in T] for e in hi], 'lave', uv=[[or_uv(t, e, 0, 0) for t in T] for e in hi], vers=(-c[0], YC-c[1], -4), L=9)
    for s in S2: nappe([[P_(s*(lim(e)+(pi/2-lim(e))*q), e) for q in np.linspace(0, 1, 4)] for e in E_ if e <= math.radians(56.5)], 'lave', uv=[[or_uv(q, e, 0, 0) for q in np.linspace(0, 1, 4)] for e in E_ if e <= math.radians(56.5)], vers=(-s, 0, -.3), L=9)
    AA = np.linspace(0, pi, F3(33, 21, 11))
    for i in range(6): q = AA[i*(len(AA)-1)//6:(i+1)*(len(AA)-1)//6+2]; c = q[len(q)//2]; nappe([[(R*math.cos(t), y, zd+R*math.sin(t)) for t in q] for y in np.linspace(YA+1.4, YC, 4)], 'lave', uv=[[or_uv(t, y*.3, 0, 0) for t in q] for y in np.linspace(YA+1.4, YC, 4)], vers=(-math.cos(c), 0, -math.sin(c)), L=9)
    if not LOIN: [[(boule((R-.03)*math.cos(t), y, zd+(R-.03)*math.sin(t), .10, 'orb', nu=6, nv=4)) for t in np.linspace(.1, pi-.1, 24)] for y in (YA+2.3, YA+3.4)]
    G.add([(x, YA+1.4, z_) for x, z_ in [(-HN-.8, ZA), (-RG, ZA)]], [], 'pie') if False else [nappe([[(s*x, YA+1.4, z_) for x in (RG-.1, HN+.8)] for z_ in (0, zt_)], 'pie', vers=(0, 1, 0), L=9) for s in S2 for zt_ in (ZA+7,)]; nappe([[((RG)*math.cos(a), YA+1.4, ZA+RG*math.sin(a)) for a in AA], [((R+.6)*math.cos(a), YA+1.4, zd+(R+.6)*math.sin(a)) for a in AA]], 'pie', L=9)
    # le cadre de la verrière ronde
    with G.at(*CV_[0], rx=CV_[1]):
        for r, z_, m in ((2.78, .0, 'brz'), (2.62, .08, 'orp'), (2.95, .02, 'br2')): tube([(r*math.cos(a), r*math.sin(a), z_) for a in np.linspace(0, 2*pi, F3(49, 29, 15))], .10, m, 6, L=9)
        LOIN or [boule(2.86*math.cos(a), 2.86*math.sin(a), -.06, .06, 'orb', nu=6, nv=4) for a in np.linspace(0, 2*pi, 60)]
def sommet(): zd = ZS+7.2+1.0+1.95+.65; e = math.radians(72); r = (RA_**2-2.75**2)**.5-.12; return ((0, YC+r*math.cos(e), zd+r*math.sin(e)), -(pi/2-e))
CV_ = sommet()
def verriere():   # la verrière ronde : les rayons, le plomb, le verre blanc et jaune (la lumière vient de derrière)
    with G.at(*CV_[0], rx=CV_[1]):
        n = F3(40, 40, 20); Rg = np.linspace(.0, 2.62, 7); h = lambda r: .55*(1-(r/2.62)**2)
        for i in range(n):
            a, b = i*2*pi/n, (i+1)*2*pi/n
            for k in range(6): r0, r1 = max(Rg[k], .001), Rg[k+1]; G.add([(r*math.cos(t), r*math.sin(t), h(r)) for r, t in ((r0, a), (r1, a), (r1, b), (r0, b))], [np.array([[0, 1, 2, 3]]), np.array([[3, 2, 1, 0]])], ('gj' if i % 4 == 0 or k in (0, 5) else 'gb' if (i+k) % 3 else 'gl'), L=9)
        for i in range(n if not LOIN else 0): a = i*2*pi/n; tube([(r*math.cos(a), r*math.sin(a), h(r)-.02) for r in Rg[1:]], .018, 'nir', 4, L=9)
        LOIN or [tube([(r*math.cos(a), r*math.sin(a), h(r)-.02) for a in np.linspace(0, 2*pi, 41)], .016, 'nir', 4, L=9) for r in Rg[1:6]]
def vitraux():   # les saints des bas-côtés (Maréchal, de Metz) ; les fenêtres hautes, en verre blanc
    for s in S2:
        with cote_x(s, XM):
            U0 = 0 if s < 0 else -YA
            for k in range(NB):
                c = U0+PAS*(k+.5); y = .26; q = lambda a, b, z0, z1, m, e=0: G.add([(a, y-e, z0), (b, y-e, z0), (b, y-e, z1), (a, y-e, z1)], [np.arange(4)[None], np.arange(4)[::-1][None]], m, L=9); q(c-1.05, c+1.05, 3.5, 8.2, 'nir'); pal = ('gvr', 'gvb', 'gvv', 'gvo', 'gvi')
                nz, nx = 14, 6
                for i in range(nz): z = 3.52+i*4.66/nz; [q(u, u+.13, z+.012, z+4.66/nz-.012, pal[(i+j+k) % 5], .01) for j, u in enumerate((c-1.02, c-.87, c+.74, c+.89))]
                for i in range(nx): u = c-.72+i*.24; [q(u+.008, u+.232, z, z+.15, pal[(i+j+k) % 5], .01) for j, z in enumerate((3.53, 3.70, 7.85, 8.02))]
                cx = (92, 172, 248, 328, 408, 488, 1560, 1640, 1728, 1804, 1884)[(k*4+(s > 0)*5) % 11]; U = np.linspace(c-.72, c+.72, 7); ZZ = np.linspace(3.88, 7.84, 15); nappe([[(u, y-.012, z) for u in U] for z in ZZ], 'lave', uv=[[((cx-68+136*(u-c+.72)/1.44)/2048, 1-(884-392*(z-3.88)/3.96)/2048) for u in U] for z in ZZ], vers=(0, -1, 0), L=9)
                LOIN or [tube([(c+.72*math.cos(a)*.98, y-.02, 5.9+1.94*math.sin(a)) for a in np.linspace(0, 2*pi, 25)], .012, 'nir', 4, L=9), [tube([(u+.05*math.sin(k+i), y-.02, 3.88), (u-.04, y-.02, 5.2+.3*math.sin(i*2+k)), (u+.06*math.cos(i+k), y-.02, 6.6), (u, y-.02, 7.84)], .011, 'nir', 4, L=9) for i, u in enumerate(U[1:-1:2])], [tube([(c-.72, y-.02, z+.10*math.sin(i*3+k)), (c, y-.02, z-.08), (c+.72, y-.02, z+.10*math.cos(i*2+k))], .011, 'nir', 4, L=9) for i, z in enumerate(ZZ[1:-1:2])]]
        with cote_x(s, HN+4.7+.0):
            U0 = 0 if s < 0 else -YA
            for k in range(NB): c = U0+PAS*(k+.5); G.add([(c-1.1, .2, Z3+1.8), (c+1.1, .2, Z3+1.8), (c+1.1, .2, Z4-1.2), (c-1.1, .2, Z4-1.2)], [np.arange(4)[None], np.arange(4)[::-1][None]], 'gb', L=9); LOIN or [tube([(c+u, .17, Z3+1.8), (c+u, .17, Z4-1.2)], .025, 'nir', 4, L=9) for u in (-.55, 0, .55)]; LOIN or [tube([(c-1.1, .17, z), (c+1.1, .17, z)], .02, 'nir', 4, L=9) for z in np.arange(Z3+2.4, Z4-1.2, .7)]
GLO = []
def lustre_(x, y, z, R, n, haut):   # la couronne de bronze à boules de verre, sa longue chaîne
    tube([(x, y, z+.9), (x, y, haut)], .014, 'br2', 4, L=9); lathe(x, y, z-.25, [(.02, 0), (.10, .08), (.05, .18), (.12, .30), (.06, .5), (.04, 1.15)], 'orp', F3(10, 7, 5), L=9); tube([(x+R*.62*math.cos(a), y+R*.62*math.sin(a), z+.12) for a in np.linspace(0, 2*pi, 17)], .025, 'orp', 5, L=9)
    for i in range(n): a = i*2*pi/n; p = lambda r, h: (x+r*math.cos(a), y+r*math.sin(a), z+h); lisr([p(.05, .1), p(R*.5, -.12), p(R*.95, -.02), p(R, .16)], .018, 'orp', 5, F3(4, 3, 2)); lathe(*p(R, .16), [(.055, 0), (.03, .03), (.02, .06)], 'orp', 6, L=9); GLO.append(p(R, .29))
def candelabre(x, y, z, h=2.6):   # les torchères du chœur : cinq boules de lumière
    lathe(x, y, z, [(.26, 0), (.26, .08), (.14, .2), (.17, .34), (.06, .5), (.05, h*.55), (.09, h*.6), (.04, h*.66), (.04, h)], 'orb', F3(12, 8, 6), L=9); GLO.append((x, y, z+h+.13))
    for i in range(4): a = i*pi/2+pi/4; p = lambda r, k: (x+r*math.cos(a), y+r*math.sin(a), z+h*k); lisr([p(.03, .66), p(.22, .62), p(.40, .72), p(.42, .82)], .018, 'orb', 5, F3(4, 3, 2)); GLO.append((x+.42*math.cos(a), y+.42*math.sin(a), z+h*.82+.13))
def lumieres():
    for s in S2:
        for y in np.arange(2*PAS+2, YA-4, PAS*2): lustre_(s*(HN+.0), y, 3.9, .62, 6, Z1)
        for y in np.arange(PAS+2, YA-3, PAS*3): lustre_(s*XB, y, 4.1, .5, 5, Z1)
        for p in (.42, .78, 1.14): candelabre(s*5.9*math.sin(p)*1.02, YC+5.6*math.cos(p)-.2, ZS)
        candelabre(s*4.6, YA-2.0, ZS, 2.3)
def baldaquin():
    y0 = YA+3.6; z = ZS
    [lz(-4.4+.35*k, 4.4-.35*k, y0-3.2+.36*k, y0+3.2, z+.18*k, z+.18*k+.18, 'mbl', .02, 2) for k in range(4)]; z += .72
    # l'autel de marbre et la Cène d'or
    lz(-2.0, 2.0, y0-1.9, y0-.9, z, z+1.0, 'mbr', .02); lz(-2.12, 2.12, y0-2.0, y0-.85, z+.98, z+1.12, 'mbl', .03); lz(-1.75, 1.75, y0-1.92, y0-1.89, z+.12, z+.92, 'orf', .02); G.at(0, y0-1.93, 0).__enter__(); profil([(-1.78, z+.10), (1.78, z+.10), (1.78, z+.94), (-1.78, z+.94)], [(0, 0), (0, .05), (.05, .06), (.08, 0)], 'orb', L=9); LOIN or [relief_('p%d' % (i % 2), x, -.02, z+.16, .66 if i != 6 else .74, -.6*math.copysign(1, x) if i != 6 else 0, 'orb') for i, x in enumerate(np.linspace(-1.55, 1.55, 13))]; lz(-1.6, 1.6, -.12, 0, z+.34, z+.40, 'orb', .01); G.st.pop()
    lz(-3.6, 3.6, y0-.9, y0+1.6, z, z+1.75, 'mbr', .03, 2); lz(-3.7, 3.7, y0-1.0, y0+1.7, z+1.7, z+1.88, 'mbl', .04, 2); [lz(x-.42, x+.42, y0-.95, y0-.89, z+.3, z+1.5, 'mbv', .02) for x in (-3.0, -2.0, 2.0, 3.0)]; [profil_y(x, y0-.95, z+.3, z+1.5) for x in (-3.0, -2.0, 2.0, 3.0)]
    n0 = len(G.objs[G.cur]); zb = z+1.88; lz(-.62, .62, y0-.75, y0+.4, zb, zb+1.25, 'orp', .03); lz(-.34, .34, y0-.80, y0-.74, zb+.2, zb+1.05, 'orb', .03); lathe(0, y0-.15, zb+1.25, [(.70, 0), (.72, .08), (.62, .14), (.60, .4), (.42, .75), (.18, .95), (.14, 1.05), (0, 1.06)], 'orp', F3(18, 11, 7), L=9); LOIN or rinceau(-.6, .6, y0-.78, zb+1.14, .16, 'orb', .24)
    # le Christ en croix, la Vierge et saint Jean (Rude)
    zc = zb+2.25; yc = y0+.05; lz(-.17, .17, yc, yc+.18, zc, zc+4.1, 'orp', .02); lz(-1.35, 1.35, yc, yc+.18, zc+2.85, zc+3.18, 'orp', .02); lz(-.36, .36, yc-.03, yc+.02, zc+3.45, zc+3.65, 'orb', .01); lettres('INRI', 0, yc-.03, zc+3.49, .11, .01, 'nir'); relief_c('crucifie', 0, yc-.10, zc+.55, 2.75)
    for s in S2: lathe(s*1.45, y0-.2, zb, [(.48, 0), (.48, .15), (.40, .22), (.40, .36), (0, .36)], 'orp', 14, L=9); relief_('vie' if s < 0 else 'a1', s*1.45, y0-.2, zb+.36, 2.45, -s*.25, 'orb')
    # les huit colonnes d'or, l'entablement, les arcs, les frontons
    for sx in S2:
        for dx in (0, .62):
            for y in (y0-.35, y0+1.15):
                x = sx*(2.45+dx); lathe(x, y, zb, [(.30, 0), (.30, .16), (.20, .24), (.23, .30), (.19, .38), (.18, 1.5), (.21, 1.54), (.21, 1.62), (.18, 1.66), (.165, 3.7), (.17, 3.75), (.25, 4.15), (.27, 4.2)], 'orp', F3(14, 9, 6), L=9); LOIN or [[boule(x+.185*math.cos(a+q*.4), y+.185*math.sin(a+q*.4), zb+.55+q*.30, .045, 'orb', nu=5, nv=4) for a in np.arange(6)*pi/3] for q in range(11)]; LOIN or [lisr([(x+.17*math.cos(a), y+.17*math.sin(a), zb+3.75), (x+.22*math.cos(a), y+.22*math.sin(a), zb+4.0), (x+.31*math.cos(a), y+.31*math.sin(a), zb+4.06)], [.05, .06, .02], 'orb', 4, 2) for a in np.arange(7)*2*pi/7]
        a, b = sorted((sx*2.05, sx*3.45)); lz(a, b, y0-.75, y0+1.55, zb+4.2, zb+4.55, 'orp', .03); lz(a-.08, b+.08, y0-.83, y0+1.63, zb+4.95, zb+5.12, 'orb', .04); lz(a, b, y0-.72, y0+1.52, zb+4.5, zb+5.0, 'gvc', .02); relief_('ang', sx*3.25, y0-.55, zb+5.12, 1.55, -sx*.3, 'orb')
    ze = zb+5.1; Ra = 2.1; A = np.linspace(0, pi, F3(25, 15, 9)); 
    for y, d in ((y0-.70, -1), (y0+1.5, 1)): nappe([[(r*math.cos(a), y+d*e, ze+r*math.sin(a)) for a in A] for r, e in ((Ra+.44, 0), (Ra+.42, .10), (Ra+.32, .13), (Ra+.28, .06), (Ra+.10, .06), (Ra+.06, .12), (Ra, .10), (Ra, -.4))], 'orb', L=9); nappe([[(r*math.cos(a), y+d*e, ze+r*math.sin(a)) for a in A] for r, e in ((Ra+.44, 0), (Ra+.42, .10), (Ra+.32, .13), (Ra+.28, .06), (Ra+.10, .06), (Ra+.06, .12), (Ra, .10), (Ra, -.4))][::-1], 'orb', L=9); nappe([[((Ra+.4)*math.cos(a), y, ze+(Ra+.4)*math.sin(a)) for a in A], [(2.9*np.sign(math.cos(a))*min(1, abs(math.cos(a))*1.45), y, ze+2.72) for a in A]], 'gvc', vers=(0, d, 0), L=9)
    for i in range(4): q = A[i*(len(A)-1)//4:(i+1)*(len(A)-1)//4+1]; c = q[len(q)//2]; nappe([[(Ra*math.cos(a), y, ze+Ra*math.sin(a)) for a in q] for y in (y0-.7, y0+1.5)], 'bpb', vers=(-math.cos(c), 0, -math.sin(c)), L=9)
    LOIN or [[boule((Ra-.02)*math.cos(a), y, ze+(Ra-.02)*math.sin(a), .07, 'orb', nu=6, nv=4) for y in (y0-.2, y0+.4, y0+1.0)] for a in np.linspace(.12, pi-.12, 15)]; [lz(*sorted((s*2.1, s*3.05)), y0-.7, y0+1.5, ze, ze+2.72, 'gvc', .02) if False else lz(*sorted((s*2.62, s*2.95)), y0-.7, y0+1.5, ze, ze+2.72, 'gvc', .02) for s in S2]
    zf = ze+2.72; lz(-3.15, 3.15, y0-.92, y0+1.72, zf, zf+.18, 'orb', .04); G.add([(-3.1, y0-.80, zf+.18), (3.1, y0-.80, zf+.18), (0, y0-.80, zf+1.3)], [np.array([[0, 1, 2]])], 'gvc', L=9)
    for s in S2: nappe([[(s*3.25*(1-t), y, zf+.18+t*1.22+d) for t in (0, 1)] for y, d in ((y0-.78, -.1), (y0-.95, 0), (y0-.98, .16), (y0+1.75, .16), (y0+1.7, 0))], 'orb', vers=(s*.3, -.4, 1), L=9); LOIN or [palmette(s*3.2*(1-t), y0-.95, zf+.32+t*1.22, .24, 'orb') for t in np.linspace(.03, .92, 9)]
    lathe_y0(0, y0-.80, zf+.62, [(.26, 0), (.26, .06), (.18, .07), (0, .03)], 'orp'); zf += 1.5; lathe(0, y0-.7, zf, [(.18, 0), (.10, .1), (.16, .22), (0, .34)], 'orb', 9, L=9); tube([(0, y0-.7, zf+.3), (0, y0-.7, zf+1.0)], .05, 'orb', 6, L=9); tube([(-.24, y0-.7, zf+.74), (.24, y0-.7, zf+.74)], .05, 'orb', 6, L=9)
    [cierge_(s*x, y0-.72, zb, 1.5) for s in S2 for x in (.85, 1.95, 2.75)]
    Q = G.objs[G.cur]
    for i in range(n0, len(Q)): V = np.array(Q[i][0], float); Q[i] = (np.array([0, y0, zb])+(V-[0, y0, zb])*[.90, .90, .80], *Q[i][1:])   # (à l'échelle : on voit le Christ en majesté au-dessus)
    for s in S2:   # les deux anges agenouillés
        lz(*sorted((s*3.7, s*5.1)), y0-2.6, y0-1.4, ZS, ZS+1.35, 'mbr', .03); lz(*sorted((s*3.62, s*5.18)), y0-2.68, y0-1.32, ZS+1.30, ZS+1.46, 'orb', .04); LOIN or [(profil_y(s*4.4+q*.31, y0-2.6, ZS+.35, ZS+1.05) if False else lathe_y0(s*4.4+q*.40, y0-2.6, ZS+.68, [(.17, 0), (.17, .04), (.11, .05), (0, .02)], 'orp')) for q in (-1, 0, 1)]; relief_('gen', s*4.35, y0-2.0, ZS+1.46, 1.55, -s*1.2, 'orb')
        for q in S2: nappe([[(s*4.35+s*(.12+.42*t)+.02*j, y0-2.0+q*(.10+.20*math.sin(t*2.4)), ZS+1.46+.85-.9*t*t*.9+w*(.22+.55*math.sin(pi*min(1, .25+t*.8)))) for t in np.linspace(0, 1, 7)] for w in (1, .3, -.4) for j in (0,)], 'orp', double=True, L=9)
def profil_y(x, y, z0, z1):
    with G.at(0, y, 0): profil([(x-.44, z0-.02), (x+.44, z0-.02), (x+.44, z1+.02), (x-.44, z1+.02)], [(0, 0), (0, .04), (.05, .05), (.08, 0)], 'orp', L=9)
def relief_c(n, x, y, z, h): V_, T_ = statues.MOD[n]; k = h/1.0; G.at(x, y, z).__enter__(); G.add(V_*k, [T_], 'orb', L=99, ang=62); G.st.pop()
def choeur():   # la clôture de marbre, les stalles, la chaire, les chaises, l'orgue
    for s in S2:
        a, b = sorted((s*1.7, s*(HN-.75))); yy = YA-3.35; lz(a, b, yy, yy+.24, ZS, ZS+.85, 'mbr', .02, 2); lz(a-.05, b+.05, yy-.06, yy+.30, ZS+.82, ZS+.96, 'mbl', .03, 3)
        for x in np.arange(a+.5, b-.2, .98): LOIN or (profil_y(x, yy, ZS+.12, ZS+.72), lathe_y0(x, yy, ZS+.42, [(.20, 0), (.20, .04), (.13, .05), (0, .02)], 'orp'))
        for i, p in enumerate(np.linspace(.50, 1.40, F3(8, 8, 4))):   # les stalles, en rond
            with G.at(s*5.15*math.sin(p)*1.12, YC+4.6*math.cos(p)+.6, ZS, rz=-s*p): lz(-.36, .36, -.35, .30, 0, .16, 'chenef', .01); lz(-.36, .36, .22, .30, .16, 1.75, 'chene', .01); [lz(q*.36-.035, q*.36+.035, -.30, .28, .16, 1.10, 'chene', .02) for q in S2]; lz(-.33, .33, -.22, .22, .52, .58, 'noyer', .01); lz(-.42, .42, .05, .36, 1.75, 1.90, 'chene', .03); LOIN or (lz(-.26, .26, .205, .225, .70, 1.62, 'noyer', .01), boule(0, .19, 1.2, .10, 'chenef', (1, .4, 1.3), 8, 5))
    # la chaire : la cuve à huit pans, ses saints, l'abat-voix, l'escalier
    with G.at(6.55, 22.0, 0):
        lathe(0, 0, 0, [(.75, 0), (.75, .2), (.42, .5), (.34, 1.2), (.40, 1.7), (.85, 2.15), (1.02, 2.3), (1.02, 2.42)], 'chene', 8, L=9); lathe(0, 0, 2.42, [(.94, 0), (.94, 1.02), (1.06, 1.08), (1.10, 1.22), (.90, 1.24), (.88, .1), (0, .1)], 'chene', 8, L=9)
        for i in range(8):
            a = i*pi/4+pi/8
            with G.at(.865*math.cos(a), .865*math.sin(a), 0, rz=a+pi/2): profil([(-.27, 2.5), (.27, 2.5), (.27, 3.36), (-.27, 3.36)], [(0, .0), (0, .05), (.04, .06), (.07, .01)], 'noyer', L=9); LOIN or relief_(('p0', 'pf', 'p1', 'pf')[i % 4], 0, -.05, 2.56, .74, 0, 'noyer')
            LOIN or lathe(.96*math.cos(i*pi/4), .96*math.sin(i*pi/4), 2.42, [(.06, 0), (.04, .08), (.04, .9), (.07, 1.0)], 'chenef', 7, L=9)
        lz(.72, .92, -.5, .5, 3.4, 6.6, 'chene', .03); lz(.68, .73, -.36, .36, 3.7, 6.3, 'noyer', .02); lathe(-.05, 0, 6.5, [(0, 0), (1.25, 0), (1.32, .1), (1.30, .3), (1.42, .42), (1.40, .52), (.9, .72), (.45, 1.25), (.25, 1.4), (.3, 1.55), (0, 1.8)], 'chene', 8, L=9); LOIN or [palmette(1.3*math.cos(a)-.05, 1.3*math.sin(a), 7.0, .32, 'orp', rz=a+pi/2) for a in np.arange(8)*pi/4+pi/8]; boule(-.05, 0, 6.45, .12, 'orb', (1, 1, 1.4), 10, 7)
        for k in range(12): y = -.95-.24*k; zz = 2.42-.2*k; lz(-.42, .42, y-.26, y, zz-.24, zz, 'chene', .01); LOIN or [tube([(q*.40, y-.13, zz), (q*.40, y-.13, zz+.95)], .022, 'noyer', 5, L=9) for q in S2]
        [tube([(q*.40, -1.0, 3.42), (q*.40, -3.85, 1.03)], .04, 'chene', 6, L=9) for q in S2]
    for s in S2:   # les chaises de paille, tournées vers l'autel
        for j, y in enumerate(np.arange(7.0, 37.5, 1.15)):
            for i in range(7):
                x = s*(1.95+.72*i)
                if (s > 0 and 17.6 < y < 23.6 and x > 5.2) or 23.6 < y < 25.6: continue
                chaise_(x+R_.uniform(-.03, .03), y+R_.uniform(-.04, .04), R_.uniform(-.05, .05))
def chaise_(x, y, rz):
    if LOIN: lz(x-.2, x+.2, y-.2, y+.2, .42, .47, 'paille', 0); lz(x-.2, x+.2, y-.22, y-.19, .47, .95, 'bo2', 0); return
    with G.at(x, y, 0, rz=rz):
        lz(-.20, .20, -.19, .20, .42, .46, 'paille', .0); [G.add([(a+u, b+v, z) for z in (0, h) for u, v in ((-.016, -.016), (.016, -.016), (.016, .016), (-.016, .016))], [np.array([[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]])], 'bo2', L=9) for a, b, h in ((-.18, -.18, .96), (.18, -.18, .96), (-.18, .18, .43), (.18, .18, .43))]
        for z, h in ((.60, .05), (.76, .05), (.90, .07)): G.add([(-.17, -.18, z), (.17, -.18, z), (.17, -.18, z+h), (-.17, -.18, z+h)], [np.arange(4)[None], np.arange(4)[::-1][None]], 'bo2', L=9)
        G.add([(-.18, .17, .2), (.18, .17, .2), (.18, .17, .24), (-.18, .17, .24)], [np.arange(4)[None], np.arange(4)[::-1][None]], 'bo2', L=9)
def entree():   # le mur du fond : le grand tambour de chêne, la tribune, l'orgue en deux buffets de part et d'autre de la rose
    with G.at(0, 0, 0, rz=pi):   # -y local : vers la nef
        nappe([[(x, 0, z) for x in np.linspace(-XM, XM, 20)] for z in np.linspace(0, Z1+1, 6)], 'stuc', vers=(0, -1, 0), L=9); nappe([[(x, 0, z) for x in np.linspace(-HN-4.7, HN+4.7, 12)] for z in np.linspace(Z1+1, Z4+6.4, 8)], 'stuc', vers=(0, -1, 0), L=9)
        lz(-2.2, 2.2, -1.5, 0, 0, 5.0, 'chene', .03, 2); lz(-2.4, 2.4, -1.7, 0, 4.9, 5.35, 'chene', .06); [lz(s*.6-.55, s*.6+.55, -1.53, -1.49, .1, 3.2, 'noyer', .01) for s in S2]
        with G.at(0, -1.53, 0): [[profil([(s*.6-.44, a), (s*.6+.44, a), (s*.6+.44, b), (s*.6-.44, b)], [(0, 0), (0, .03), (.04, .04), (.08, 0)], 'chenef', L=9) for a, b in ((.3, 1.25), (1.4, 3.0))] for s in S2]; [pilastre(s*1.72, .5, 0, 4.9, 0, .10) if False else lz(s*1.72-.25, s*1.72+.25, -.10, 0, 0, 4.9, 'chene', .03) for s in S2]; profil([(-1.2, 3.45), (1.2, 3.45), (1.2, 4.65), (-1.2, 4.65)], [(0, 0), (0, .04), (.05, .05), (.10, 0)], 'noyer', L=9); lettres('SAINT VINCENT DE PAUL', 0, 0, 3.98, .15, .02, 'orp'); lathe_y0(.12, 0, 1.35, [(.05, 0), (.05, .07), (0, .08)], 'orb')
        for s in S2:   # les pilastres, les tableaux de marbre, les portes des bas-côtés
            [pilastre(s*x, .9, 0, Z1-.1, 0, .16) for x in (5.55, 7.55, 9.3, 16.4)]; profil([(s*4.35-.75, 1.4), (s*4.35+.75, 1.4), (s*4.35+.75, 5.6), (s*4.35-.75, 5.6)], [(0, 0), (.04, .07), (.12, .08), (.18, 0)], 'pi2', L=9); lz(s*4.35-.58, s*4.35+.58, -.05, 0, 1.6, 5.4, 'mbv', .01, 2); lz(-XM if s < 0 else HN+1.8, -HN-1.8 if s < 0 else XM, -.10, 0, 0, 1.1, 'chene', .02, 2)
            lz(s*12.7-1.4, s*12.7+1.4, -.20, 0, 0, 4.4, 'chene', .03); lz(s*12.7-1.65, s*12.7+1.65, -.34, 0, 4.35, 4.7, 'chene', .05); [profil([(s*12.7+q*.66-.52, a), (s*12.7+q*.66+.52, a), (s*12.7+q*.66+.52, b), (s*12.7+q*.66-.52, b)], [(0, .19), (0, .25), (.05, .26), (.10, .19)], 'noyer', L=9) for q in S2 for a, b in ((.3, 1.3), (1.5, 2.8), (3.0, 4.1))]; profil([(s*12.7-1.7, 5.3), (s*12.7+1.7, 5.3), (s*12.7+1.7, 8.0), (s*12.7-1.7, 8.0)], [(0, 0), (0, .12), (.10, .14), (.18, .05)], 'orp', L=9)
            i = 0 if s < 0 else 1; nappe([[(u, -.03, z) for u in (s*12.7-1.6, s*12.7+1.6)] for z in (5.4, 7.9)], 'lave', uv=[[((560+496*i+4+488*a)/2048, 1-(1560+204-200*b)/2048) for a in (0, 1)] for b in (0, 1)], vers=(0, -1, 0), L=9)
        for s in S2: lathe(s*3.6, -1.0, 0, [(.34, 0), (.34, .1), (.16, .2), (.13, .75), (.2, .85), (.50, .98), (.54, 1.12), (.46, 1.13), (.30, 1.02), (0, 1.0)], 'mbl', F3(20, 12, 7), L=9)   # les bénitiers
        lz(-HN+.6, HN-.6, -3.6, 0, Z1-.05, Z3-.2, 'chene', .04, 3); bande_l(-HN+.6, HN-.6, 3.6); LOIN or [profil_z(x) for x in np.arange(-6.6, 6.7, 1.2)]; [col_i(s*3.4, -3.0, 0, Z1-.05, .44) for s in S2]
        z = Z3-.2; lathe_y0(0, 0, z+5.2, [(2.0, 0), (2.02, .16), (1.86, .22), (1.72, .18), (1.62, .02)], 'pi2')
        for s in S2:
            c = s*4.7; lz(c-2.1, c+2.1, -2.3, -.05, z, z+2.4, 'chene', .03, 2); lz(c-2.25, c+2.25, -2.45, 0, z+2.3, z+2.6, 'chene', .06); zb = z+2.6; lz(c-2.05, c+2.05, -1.5, -.05, zb, zb+5.6, 'chenef', .02, 3)
            for x0, w, h in ((-1.45, .55, 5.2), (0, .62, 4.0), (1.45, .55, 5.2)):
                n = F3(5, 5, 3)
                for i in range(n): u = (i+.5)/n*2-1; r = w/n*.92; k = 1-.28*abs(u); x = c+x0+u*w; tuyau_(x, -1.72-.30*(1-u*u), zb, h*k, r)
                lz(c+x0-w-.08, c+x0+w+.08, -2.12, -.1, zb+h+.02, zb+h+.36, 'chene', .05); lathe(c+x0, -1.3, zb+h+.36, [(w*.8, 0), (w*.7, .25), (w*.3, .5), (w*.12, .6), (0, .95)], 'chene', F3(12, 8, 6), L=9)
            for q in S2: [tuyau_(c+q*(.72+.0)+i*.13-.06, -1.62, zb, 3.0+.35*i*q, .055) for i in range(2)]
            relief_('ang', c, -1.7, zb+4.95, 1.7, 0, 'noyer')
def tuyau_(x, y, z, h, r):
    lathe(x, y, z, [(r*.3, 0), (r, r*4.2), (r, h), (0, h)], 'etain', F3(10, 7, 5), L=4); LOIN or (lz(x-r*.6, x+r*.6, y-r*1.02, y-r*.7, z+r*4.6, z+r*5.2, 'nuit', 0))
def bande_l(x0, x1, y):
    with G.at(0, -y, 0): bande(x0, x1, [(0, Z1+.1), (.12, Z1+.16), (.14, Z1+.4), (0, Z1+.5)], 'noyer'); bande(x0, x1, [(0, Z3-.5), (.16, Z3-.42), (.22, Z3-.22), (0, Z3-.14)], 'noyer')
def profil_z(x):
    with G.at(0, -3.6, 0): profil([(x-.48, Z1+.75), (x+.48, Z1+.75), (x+.48, Z3-.75), (x-.48, Z3-.75)], [(0, 0), (0, .05), (.05, .07), (.10, 0)], 'noyer', L=9); lathe_y0(x, 0, (Z1+Z3)/2, [(.28, 0), (.28, .05), (.2, .06), (0, .03)], 'orp')
def rose():
    with G.at(0, 0, 0, rz=pi):
        z = Z3+5.; n = 16; pal = ('gvr', 'gvb', 'gvo', 'gvb')
        for i in range(n):
            a, b = i*2*pi/n, (i+1)*2*pi/n
            for k, (r0, r1) in enumerate(((.02, .4), (.42, .9), (.92, 1.3), (1.32, 1.66))): G.add([(r*math.cos(t), -.04, z+r*math.sin(t)) for r, t in ((r0, a+.03), (r1, a+.03), (r1, b), (r0, b))], [np.arange(4)[None], np.arange(4)[::-1][None]], pal[(i+k) % 4] if k != 3 else 'gj', L=9)
def globes(): [boule(*p, .115, 'gl', nu=F3(10, 7, 5), nv=F3(7, 5, 4)) for p in GLO]
def flammes(): pass
def vincent_in():
    GLO.clear(); G.objet(N('b_inV')); LAMPES['b_inV'] = [(x, y, z) for y in (8, 20, 32) for x, z in ((0, 15), (-12.5, 5.5), (12.5, 5.5))]+[(0, 41, 11), (0, 46.5, 15.5), (-4.5, 45.8, 5), (4.5, 45.8, 5), (0, 3, 6)]
    sol(); [(nef(s), plafond_bas(s), bas_mur(s)) for s in S2]; charpente(); triomphe(); abside(); lumieres(); baldaquin(); choeur(); entree()
    G.objet(N('v_vit')); vitraux(); rose(); G.objet(N('v_ciel')); verriere(); G.objet(N('v_glo')); globes()
def tout(loin):
    global LOIN, R_, NR
    LOIN = loin; R_ = np.random.default_rng(5); NR = np.random.default_rng(84); sculpt.FIN = .5 if (loin or MOB) else 1.
    for n, f in [*[(f'a{k}', statues.apotre(k)) for k in range(5)], ('fem', sans(statues.apotre(4), barbe=0, cheveux=0, voile=1)), ('p0', statues.apotre(0)), ('p1', statues.apotre(3)), ('pf', sans(statues.apotre(4), barbe=0, cheveux=0, voile=1)), ('gen', statues.genoux), ('ang', statues.ange(0)), ('vie', statues.vierge), ('crucifie', crucifie)]:
        if n not in statues.MOD: k = 4200 if n in ('crucifie', 'ang', 'vie', 'gen') else 360 if n[0] == 'p' else 1500; modele(n, f, .0085, k, 420)
    vincent_in()
SANS_FOND = True
tout(False); [G.objs.__setitem__(n, G.objs.pop(n)) for n in list(G.objs)]
_U = {e[2] for o in G.objs.values() for e in o}; [MAT.pop(q) for q in list(MAT) if q not in _U]
if __name__ == '__main__': finition('vincent_in', sols={n: None for n in G.objs}, vu=('v_vit', 'v_ciel', 'v_glo'), r_l=.05, clair=.10)

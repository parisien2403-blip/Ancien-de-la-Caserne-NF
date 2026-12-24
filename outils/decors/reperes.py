# Les repères de Montmartre : Saint-Pierre, le Passe-Muraille, le Lapin Agile et ses vignes, le moulin de la Galette, l'édicule Guimard des Abbesses
#   python reperes.py <dossier> [échantillons] [leger|compte]     Repère : x à droite, -y devant, z en haut, posé au sol
import os, sys, re; ICI = os.path.dirname(os.path.abspath(__file__)); SRC = open(ICI+'/village.py').read(); exec(SRC.split("def tout(loin):")[0])
from glaise import Glaise, reduire
_pv = open(ICI+'/parvis.py').read(); exec("CACHE = {}\n"+_pv[_pv.index("def glaise("):_pv.index("def cheval(")]); exec(_pv[_pv.index("def poing("):_pv.index("def tete(")])
_mo = open(ICI+'/mobilier.py').read(); exec(_mo[_mo.index("def ecusson("):_mo.index("    for s in S2:   # la tige végétale")].replace("'m_metro'", "'abb'"))
for n, c, k in (('bronze', '#5c4a35', {}), ('bronze2', '#46382a', {}), ('bronze3', '#b08a55', {}), ('pdt', '#eadcc0', dict(tex='assise', ech=3.2)), ('pdt2', '#f0e5cd', dict(tex='taille', ech=2.)), ('rose', '#eeb39c', END), ('planche', '#6e5238', {}), ('planche2', '#5c432d', {}), ('guim', '#3f6b52', {}), ('guimf', '#2c5040', {}), ('faience', '#eef0ea', {}), ('bleu', '#1f4a8c', {}), ('terrev', '#7b5d3e', {}), ('herbe', '#5f8a3a', {}), ('gravier', '#cbb996', {}), ('lapin', '#c9a57c', {}), ('vitrail', '#33425c', {})): mat(n, c, **k)
def arc(cx, w, hs, n): return [(cx+w*math.cos(t), hs+w*math.sin(t)) for t in np.linspace(0, pi, n)]
def mur_arc(x0, x1, z0, z1, cx, w, hs, m='pdt', prof=.55, zb=None):   # un pan de mur percé d'une baie en plein cintre
    zb = z0 if zb is None else zb; A = arc(cx, w, hs, F_(17, 9) if not LOIN else 7); q4(x0, cx-w, z0, z1, 0, m, .8); q4(cx+w, x1, z0, z1, 0, m, .8); zb > z0 and q4(cx-w, cx+w, z0, zb, 0, m, .8)
    nappe([[(x, 0, z) for x, z in A], [(x, 0, z1) for x, z in A]], m, vers=(0, -1, 0), L=.8); C = [(cx+w, zb)]+A+[(cx-w, zb)]
    for (a, b), (c, d) in zip(C, C[1:]): nappe([[(a, 0, b), (c, 0, d)], [(a, prof, b), (c, prof, d)]], m, vers=(cx-(a+c)/2, 0, hs-(b+d)/2 if (b+d)/2 > hs else 0), L=.8)
def archivolte(cx, w, hs, zb, e=.24, s=.10, m='pdt2'):
    P_ = [(cx+w+e, zb)]+[(cx+(w+e)*math.cos(t), hs+(w+e)*math.sin(t)) for t in np.linspace(0, pi, F_(17, 9) if not LOIN else 7)]+[(cx-w-e, zb)]; profil(P_, [(0, 0), (0, s)]+([] if LOIN else [(e*.3, s+.02), (e*.36, s-.02), (e*.7, s-.03)])+[(e, s*.5), (e, 0)], m, ferme=False, L=.6)
def pilastre(x, z0, z1, w=.36, s=.14):
    bx(x-w, x+w, -s, 0, z0+.5, z1-.55, 'pdt2', .02, L=.8); bx(x-w-.08, x+w+.08, -s-.08, 0, z0, z0+.34, 'pdt2', .02, L=.8); LOIN or bx(x-w-.04, x+w+.04, -s-.05, 0, z0+.34, z0+.5, 'pdt2', .04, L=.8)
    bx(x-w-.05, x+w+.05, -s-.05, 0, z1-.55, z1-.42, 'pdt2', .02, L=.8); bx(x-w-.12, x+w+.12, -s-.12, 0, z1-.14, z1, 'pdt2', .02, L=.8); LOIN or [volute(x+q*(w+.02), -s-.06, z1-.27, .12, q, 'pdt2', .06, 'xz') for q in S2]; LOIN or [boule(x+q*.16, -s-.05, z1-.28, .05, 'pdt2', nu=8, nv=6) for q in (-1, 0, 1)]
def entablement(x0, x1, z, s=.45):
    bande(x0, x1, [(-.02, z-.02), (.14, z), (.14, z+.26), (.18, z+.28), (.18, z+.72), (.26, z+.78), (s, z+.92), (s, z+1.02), (s+.08, z+1.12), (0, z+1.18)] if not LOIN else [(-.02, z-.02), (.14, z), (.18, z+.72), (s, z+.92), (s+.08, z+1.12), (0, z+1.18)], 'pdt2')
    if not LOIN: n = int((x1-x0)/.24); [bx(x0+(i+.25)*(x1-x0)/n, x0+(i+.75)*(x1-x0)/n, -.32, -.16, z+.79, z+.90, 'pdt2', .008, L=9) for i in range(n)]
def vantaux(cx, w, hs, m, n=4):   # la porte à deux vantaux, ses panneaux en relief
    y = .42; A = arc(cx, w, hs, 13); pl([(cx+w, y, 0)]+[(x, y, z) for x, z in A]+[(cx-w, y, 0)], m)
    if LOIN: return
    bx(cx-.02, cx+.02, y-.03, y, 0, hs+w, 'noir', .002, L=9); bx(cx-w, cx+w, y-.07, y, hs-.07, hs+.05, m, .02, L=9)
    for s in S2:
        for i in range(n): h = (hs-.25)/n; a, b = cx+s*w/2, .14+h*(i+.5); profil([(a-w*.38, b-h*.42), (a+w*.38, b-h*.42), (a+w*.38, b+h*.42), (a-w*.38, b+h*.42)], [(0, 0), (.0, .05), (.05, .05), (.09, .01)], m, L=9); boule(a, y-.0, b+h*.10, h*.12, m, (1, .5, 1.1), 8, 6) if m == 'bronze' else None; (lathe(a, y-.01, b-h*.33, [(h*.17, 0), (h*.10, h*.28), (h*.05, h*.36)], m, 8, L=9), [lisr([(a+q*h*.10, y-.03, b), (a+q*h*.24, y-.04, b-h*.05), (a+q*h*.20, y-.04, b+h*.12)], h*.035, m, 5, 3) for q in S2]) if m == 'bronze' else None
        boule(cx+s*.09, y-.07, 1.15, .045, 'laiton', nu=8, nv=6)
def saint_pierre():   # la façade de 1775, simple et claire : trois portails, les pilastres, le grand vitrail, le fronton
    G.objet(N('sp')); L_ = 7.; H1, H2 = 6.6, 12.2
    mur_arc(-2.5, 2.5, 0, H1, 0, 1.35, 3.25); [mur_arc(*sorted((s*2.5, s*L_)), 0, H1, s*4.75, .95, 2.45) for s in S2]; archivolte(0, 1.35, 3.25, .0, .30, .14); [archivolte(s*4.75, .95, 2.45, 0, .22, .10) for s in S2]
    vantaux(0, 1.35, 3.25, 'bronze', 4); [vantaux(s*4.75, .95, 2.45, 'bronze2', 3) for s in S2]
    [pilastre(s*x, 0, H1) for s in S2 for x in (2.55, 6.6)]; entablement(-L_-.05, L_+.05, H1); LOIN or [profil([(s*4.75-.9, 4.35), (s*4.75+.9, 4.35), (s*4.75+.9, 5.75), (s*4.75-.9, 5.75)], [(0, 0), (0, .05), (.05, .06), (.10, .01)], 'pdt2', L=9) for s in S2]
    z = H1+1.18; mur_arc(-3.6, 3.6, z, H2, 0, 1.05, z+2.35, zb=z+.55); archivolte(0, 1.05, z+2.35, z+.55, .24, .12); y = .40; A = arc(0, 1.05, z+2.35, 13); pl([(1.05, y, z+.55)]+[(a, y, b) for a, b in A]+[(-1.05, y, z+.55)], 'vitrail')
    if not LOIN:
        for a in np.linspace(-.7, .7, 5): tube([(a, y-.02, z+.55), (a, y-.02, z+2.35+math.sqrt(1.05**2-a*a))], .016, 'charbon', 4, L=9)
        [bx(-1.05, 1.05, y-.03, y, b-.012, b+.012, 'charbon', .002, L=9) for b in np.arange(z+.95, z+3.2, .40)]; R3 = ('l6', 'or', 'rouge', 'bleu', 'verdure')
        for i in range(6):
            for j in range(6):
                a, b = -1.05+.35*(i+.5), z+.75+.40*j
                if a*a+max(0, b-z-2.35)**2 < .8: pl([(a+.13*math.cos(t), y-.012, b+.15*math.sin(t)) for t in np.linspace(0, 2*pi, 7)[:-1]], R3[(i*2+j*3) % 5])
    [pilastre(s*3.15, z, H2, .32, .12) for s in S2]; bande(-3.75, 3.75, [(-.02, H2-.02), (.12, H2), (.12, H2+.36), (.40, H2+.56), (.46, H2+.72), (0, H2+.78)], 'pdt2'); zf = H2+.78   # le fronton et sa gloire
    pl([(-3.6, 0, zf), (3.6, 0, zf), (0, 0, zf+1.75)], 'pdt2')
    for s in S2: nappe([[(s*4.05*(1-t), -y_, zf+1.95*t+h-.02) for y_, h in ((0, 0), (.12, .02), (.38, .16), (.46, .30), (0, .38))] for t in (0, 1)], 'pdt2', vers=(0, -1, .5), L=.8)
    boule(0, -.02, zf+.62, .30, 'pdt2', (1, .35, 1), 12, 8); LOIN or [bx(-.012, .012, -.05, .0, 0, 0, 'pdt2') if 0 else tube([(.34*math.cos(t), -.02, zf+.62+.34*math.sin(t)), ((.60+.14*(i % 2))*math.cos(t), -.01, zf+.62+(.55+.1*(i % 2))*math.sin(t))], .022, 'pdt2', 4, L=9) for i, t in enumerate(np.linspace(0, 2*pi, 17)[:-1])]
    bx(-.07, .07, -.05, .07, zf+2.2, zf+3.5, 'pdt2', .02, L=.8); bx(-.42, .42, -.05, .07, zf+2.85, zf+3.0, 'pdt2', .02, L=.8); bx(-.22, .22, -.2, .2, zf+1.95, zf+2.25, 'pdt2', .03, L=.8)
    for s in S2:   # les ailerons à volutes
        U = np.linspace(0, 1, 9 if not LOIN else 4); top = [(3.6+3.1*u, z+.35+3.4*(1-u)**2.2) for u in U]; nappe([[(s*a, 0, z) for a, _ in top], [(s*a, 0, b) for a, b in top]], 'pdt', vers=(0, -1, 0), L=.8); nappe([[(s*a, y_, b+.02) for a, b in top] for y_ in (-.22, .5)], 'pdt2', vers=(s*.3, 0, 1), L=.8); nappe([[(s*a, -.22, b+e) for a, b in top] for e in (-.22, .02)], 'pdt2', vers=(0, -1, 0), L=.8); LOIN or volute(s*6.45, -.06, z+.62, .34, s, 'pdt2', .24, 'xz')
    [bx(*sorted((s*L_, s*(L_-.02))), 0, 6., 0, z, 'pdt', .001, L=.8) for s in S2]; nappe([[(a, y_, z+.02+(.0 if y_ == 0 else .0)) for a in (-L_, L_)] for y_ in (0, 1.5)], 'zinc', vers=(0, 0, 1), L=.8)   # la nef derrière
    for s in S2: nappe([[(s*3.6, y_, b) for y_ in (0, 9)] for b in (z, zf)], 'pdt', vers=(s, 0, 0), L=.8); nappe([[(s*3.95*(1-t), y_, zf+1.95*t+.22) for y_ in (0, 9)] for t in (0, 1)], 'tuile', vers=(s*.4, 0, 1), L=.8)
    pl([(-3.6, 9, z), (3.6, 9, z), (3.6, 9, zf), (0, 9, zf+1.95), (-3.6, 9, zf)], 'pdt')
    for i in range(2 if not LOIN else 1): bx(-7.2+.0*i, 7.2, -.62+.30*i, 0, .15*i, .15*(i+1), 'pdt2', .015, L=.8)
def passe(g):   # l'homme de bronze qui sort du mur : modèle original, visage inventé
    E, M, C = g.ell, g.meche, g.cone
    # le veston : la poitrine, la taille, les pans qui s'évasent
    E((-.01, .02, 1.50), (.285, .20, .22), .10); C((-.01, .03, 1.42), (.0, .05, 1.08), .235, .225, .10, plat=(1, .82)); C((.0, .05, 1.08), (.0, .06, .84), .235, .275, .08, plat=(1, .85)); [E((-.01+s*.235, .03, 1.60), (.135, .135, .115), .08) for s in S2]; C((-.02, .0, 1.62), (-.03, -.06, 1.82), .125, .095, .05)
    M([(-.17, .0, 1.70), (-.12, -.13, 1.705), (-.03, -.185, 1.63)], [.034, .038, .022], .012); M([(.12, .02, 1.70), (.07, -.13, 1.705), (-.02, -.185, 1.63)], [.034, .038, .022], .012)   # le col de chemise
    for s in S2:
        M([(-.02+s*.11, -.13, 1.70), (-.02+s*.175, -.185, 1.58), (-.02+s*.10, -.225, 1.40), (-.01, -.232, 1.24)], [.026, .046, .040, .012], .010); M([(-.02+s*.175, -.175, 1.60), (-.02+s*.215, -.17, 1.55), (-.02+s*.15, -.205, 1.52)], [.016, .024, .012], .008)   # les revers, leur cran
        M([(-.0+s*.09, -.205, 1.02), (s*.19, -.165, 1.03)], [.020, .020], .008)   # les poches
    M([(-.02, -.19, 1.62), (-.02, -.215, 1.50), (-.015, -.232, 1.34)], [.034, .026, .040], .008); [E((.012, -.242-.004*i, h), (.019, .014, .019), .003) for i, h in enumerate((1.22, 1.11, 1.00))]; M([(-.005, -.235, 1.24), (.0, -.245, 1.05), (.03, -.24, .83)], [.007, .009, .010], .006, creuse=True)
    # le bras droit tendu, la manche plissée, la manchette, la main ouverte qui tâte l'air
    C((-.25, .03, 1.60), (-.44, -.22, 1.40), .122, .098, .05); C((-.44, -.22, 1.40), (-.44, -.56, 1.60), .096, .076, .03); C((-.44, -.55, 1.595), (-.44, -.60, 1.625), .062, .058, .008); E((-.44, -.685, 1.68), (.052, .072, .062), .02)
    for q in range(4): M([(-.484+.030*q, -.735, 1.715), (-.494+.036*q, -.80, 1.765+.008*(q in (1, 2))), (-.498+.039*q, -.855, 1.775+.016*(q in (1, 2))), (-.498+.041*q, -.895, 1.755+.018*(q in (1, 2)))], [.021, .019, .017, .013], .006)
    M([(-.395, -.655, 1.69), (-.350, -.70, 1.735), (-.325, -.755, 1.760)], [.023, .021, .015], .010)
    for q in range(5): M([(-.32-.035*q, -.0-.05*q, 1.70-.045*q), (-.37-.03*q, -.10-.05*q, 1.62-.045*q), (-.33-.028*q, -.12-.045*q, 1.47-.035*q)], [.008, .016, .006], .016)
    for q in range(3): M([(-.52, -.30-.09*q, 1.45+.05*q), (-.45, -.33-.09*q, 1.38+.055*q), (-.36, -.30-.09*q, 1.45+.05*q)], [.006, .013, .006], .012)
    C((.24, .05, 1.58), (.37, .16, 1.30), .120, .100, .05)   # l'autre bras reste dans la pierre
    C((.60, .16, 1.02), (.60, -.07, 1.06), .078, .072, .02); C((.60, -.06, 1.058), (.60, -.10, 1.065), .056, .054, .008); E((.60, -.165, 1.075), (.056, .074, .046), .02); [M([(.555+.030*q, -.215, 1.09), (.550+.033*q, -.285, 1.085), (.549+.034*q, -.33, 1.045)], [.020, .018, .012], .006) for q in range(4)]; M([(.645, -.14, 1.08), (.690, -.19, 1.085), (.700, -.245, 1.065)], [.022, .019, .013], .008)
    # la jambe qui franchit le mur : le pantalon, son pli, le revers, la chaussure ; l'autre s'efface
    C((-.10, .08, .92), (-.12, -.34, .78), .175, .135, .06); C((-.12, -.34, .78), (-.12, -.27, .24), .130, .112, .03); C((-.12, -.27, .25), (-.12, -.27, .19), .122, .124, .006); C((.13, .17, .92), (.14, .19, .20), .150, .115, .05)
    M([(-.11, -.44, .86), (-.12, -.480, .74), (-.12, -.395, .48), (-.12, -.385, .22)], [.010, .013, .010, .008], .014)
    E((-.12, -.27, .115), (.075, .105, .075), .03); E((-.12, -.42, .085), (.070, .150, .058), .04); C((-.12, -.24, .025), (-.12, -.50, .025), .082, .070, .008, plat=(2, .35)); [M([(-.165, -.36-.05*q, .135-.012*q), (-.12, -.37-.05*q, .152-.014*q), (-.075, -.36-.05*q, .135-.012*q)], .009, .004) for q in range(3)]
    for q in range(6): M([(-.23+.01*q, -.30-.03*q, .90-.025*q), (-.12, -.465+.004*q, .84-.045*q), (.0-.01*q, -.30, .88-.035*q)], [.008, .016, .006], .014)
    for q in range(3): M([(.20, -.10, 1.30-.10*q), (.12, -.19, 1.25-.09*q), (.05, -.225, 1.22-.06*q)], [.006, .012, .005], .030); M([(-.21, -.08, 1.26-.10*q), (-.13, -.19, 1.22-.09*q), (-.06, -.225, 1.20-.06*q)], [.006, .012, .005], .030)
def bronzes():
    G.objet(N('pm')); glaise('passe', ((-.66, -.96, -.02), (.80, .30, 1.95)), .0135, 18000, passe, 'bronze')
    with G.at(-.035, -.115, 1.925, rz=-.14, rx=.06, sc=.150): glaise('teteP', ((-1.1, -1.2, -1.7), (1.1, 1.0, 1.15)), .05, 5200, lambda g: visage(g, False, True), 'bronze', ang=70); glaise('chevP', ((-1.0, -1.0, -.4), (1.0, 1.1, 1.2)), .06, 1600, cheveux, 'bronze2', ang=70)
def cheveux(g):   # les cheveux courts, coiffés en arrière
    for q in range(11):
        a = -1.25+q*.25; g.meche([(.52*math.sin(a), -.60*math.cos(a)*.95, .62), (.60*math.sin(a), -.25*math.cos(a), .96), (.62*math.sin(a), .25, .95), (.56*math.sin(a), .66, .55), (.50*math.sin(a), .72, .05)], [.05, .11, .13, .13, .06], .04)
    for s in S2: g.meche([(s*.60, -.30, .45), (s*.66, -.12, .30), (s*.66, .18, .22), (s*.55, .50, .05)], [.05, .08, .11, .08], .04)
def fenetre_verte(x, z0, w, h, y=0.):   # la petite fenêtre du cabaret, ses contrevents verts
    with G.at(x, y, 0):
        q4(-w, w, z0, z0+h, -.004, 'noir'); profil([(-w, z0), (w, z0), (w, z0+h), (-w, z0+h)], [(0, 0), (0, .03), (.05, .03), (.05, 0)], 'blanc', L=9); LOIN or ([bx(-.012, .012, -.025, 0, z0, z0+h, 'blanc', .002, L=9)]+[bx(-w, w, -.022, 0, z0+h*k/3-.01, z0+h*k/3+.01, 'blanc', .002, L=9) for k in (1, 2)]+[nappe([[(s*(w-(w-.02)*u*(.45+.5*abs(t-.4))), -.012, z0+h*t) for u in (0, .5, 1)] for t in np.linspace(0, 1, 6)], 'napper', vers=(0, -1, 0), L=9) for s in S2])
        for s in S2:
            a, b = sorted((s*(w+.06), s*(2*w+.02))); bx(a, b, -.055, -.015, z0-.02, z0+h+.02, 'lambrisv', .006, L=9); LOIN or ([bx(a+.02, b-.02, -.075, -.05, z0+h*k, z0+h*k+.09, 'lambrisv', .006, L=9) for k in (.12, .78)]+[bx((a+b)/2-.004, (a+b)/2+.004, -.058, -.05, z0, z0+h, 'noir', .001, L=9)])
        bx(-w-.10, w+.10, -.12, 0, z0-.08, z0, 'pierre', .015, L=9)
def lapin_agile():
    G.objet(N('lap')); W_, D_, H_ = 5.2, 6.5, 3.5   # la maisonnette rose, la porte verte, le toit de tuiles, les deux lucarnes
    q4(-W_, W_, 0, H_, 0, 'rose', .8); [nappe([[(s*W_, y, z) for y in (0, D_)] for z in (0, H_)], 'rose', vers=(s, 0, 0), L=.8) for s in S2]; q4(-W_, W_, 0, .55, -.03, 'moel', .8); [pl([(s*W_, 0, H_), (s*W_, D_, H_), (s*W_, D_/2, H_+2.9)], 'rose') for s in S2]
    n = F_(9, 5) if not LOIN else 2
    for y0, y1, vv in ((-.45, D_/2, -1), (D_+.45, D_/2, 1)): nappe([[(x, y0+(y1-y0)*t, H_-.12+3.06*t-.10*math.sin(pi*t)+(0 if LOIN else .02*math.sin(x*1.7+t*4))) for x in np.linspace(-W_-.3, W_+.3, n*2)] for t in np.linspace(0, 1, n)], 'tuile', vers=(0, vv, 1), L=.8)
    [bx(-W_-.3, W_+.3, a, b, H_-.24, H_-.12, 'boisf', .01, L=9) for a, b in ((-.45, -.38),)]; tube([(-W_-.3, D_/2, H_+2.92), (W_+.3, D_/2, H_+2.92)], .11, 'faite', 7 if not LOIN else 4, L=9)
    [fenetre_verte(x, 1.05, .42, 1.25) for x in (-3.9, -1.75, 3.6)]
    with G.at(1.05, 0, 0): bx(-.55, .55, -.06, .02, 0, 2.25, 'lambrisv', .01, L=9); LOIN or ([profil([(-.44, a), (.44, a), (.44, b), (-.44, b)], [(0, .06), (0, .085), (.04, .085), (.08, .065)], 'lambrisv', L=9) for a, b in ((.15, .85), (.95, 1.5))]+[q4(-.40, .40, 1.62, 2.12, -.075, 'miroir')]+[boule(.42, -.11, 1.05, .04, 'laiton', nu=8, nv=6)]); bx(-.75, .75, -.55, 0, 0, .16, 'pierre', .02, L=9); LOIN or ([nappe([[(x, y, z) for x in (-.8, .8)] for y, z in ((-.75, 2.42), (0, 2.78))], 'tuile', vers=(0, -1, 1), L=.8), bx(-.82, .82, -.78, -.70, 2.34, 2.43, 'boisf', .01, L=9)]+[tube([(s*.68, 0, 1.95), (s*.68, -.62, 2.40)], .03, 'boisf', 5, L=9) for s in S2])
    for x in (-2.6, 2.6):   # les lucarnes
        with G.at(x, .55, 0): z = H_+.55; bx(-.55, .55, 0, 1.7, z, z+1.15, 'rose', .001, L=.8); q4(-.34, .34, z+.15, z+1.0, -.012, 'noir'); profil([(-.34, z+.15), (.34, z+.15), (.34, z+1.0), (-.34, z+1.0)], [(0, .0), (0, .04), (.05, .04), (.05, 0)], 'blanc', L=9); bx(-.012, .012, -.03, 0, z+.15, z+1.0, 'blanc', .002, L=9); [nappe([[(s*.74*(1-t), y, z+1.02+.55*t) for y in (-.2, 2.4)] for t in (0, 1)], 'tuile', vers=(s*.5, 0, 1), L=.8) for s in S2]; pl([(-.55, -.002, z+1.15), (.55, -.002, z+1.15), (0, -.002, z+1.55)], 'rose')
    for x, y in ((-4.2, D_/2), (4.4, D_/2+.3)): bx(x-.42, x+.42, y-.3, y+.3, H_+2.2, H_+4.1, 'brique', .02, L=.8); bx(x-.5, x+.5, y-.38, y+.38, H_+4.0, H_+4.16, 'pierre', .02, L=.8); [lathe(x+q*.22, y, H_+4.16, [(.10, 0), (.08, .32), (.10, .36)], 'pot', 8 if not LOIN else 5, L=9) for q in S2]
    if not LOIN:   # l'enseigne : le lapin qui saute de la casserole, sa bouteille (dessin original)
        with G.at(-.35, -.045, 2.30):
            bx(-.62, .62, -.02, .02, 0, .98, 'creme', .006, L=9); profil([(-.62, 0), (.62, 0), (.62, .98), (-.62, .98)], [(0, .02), (0, .045), (-.05, .045), (-.05, 0)], 'boisf', L=9); r = lambda c, a, b, m, y=-.026, k=12, t0=0.: pl([(c[0]+a*math.cos(t)*math.cos(t0)-b*math.sin(t)*math.sin(t0), y, c[1]+a*math.cos(t)*math.sin(t0)+b*math.sin(t)*math.cos(t0)) for t in np.linspace(0, 2*pi, k+1)[:-1]], m)
            pl([(-.30, -.025, .10), (.22, -.025, .10), (.28, -.025, .38), (-.36, -.025, .38)], 'cuivre'); bx(.24, .56, -.032, -.022, .30, .35, 'boisf', .002, L=9); r((-.04, .38), .32, .05, 'boisf', -.028); r((-.02, .50), .15, .20, 'lapin', -.030); r((.06, .74), .12, .10, 'lapin', -.032); [r((a, .88), .032, .11, 'lapin', -.031, t0=b) for a, b in ((.0, .25), (.07, -.05))]; r((.10, .76), .014, .018, 'noir', -.036, 7); r((.17, .72), .016, .012, 'gera2', -.036, 6); [r((a, .50), .10, .03, 'lapin', -.034, t0=b) for a, b in ((.14, .5), (-.16, -.5))]; r((-.02, .55), .16, .035, 'gera', -.035, t0=.1); pl([(.20, -.036, .52), (.26, -.036, .52), (.26, -.036, .70), (.24, -.036, .74), (.24, -.036, .82), (.22, -.036, .82), (.22, -.036, .74), (.20, -.036, .70)], 'bout')
    G.objet(N('palis'))   # la palissade de rondins croisés, 2 m
    [tube([(x, .02*(i % 2), 0), (x+.02*math.sin(i*3), 0, 1.12+.05*math.sin(i*2.3))], .045, 'planche', F_(7, 5) if not LOIN else 4, L=9) for i, x in enumerate((-1., 0, 1.))]; [tube([(-1.05, -.03, z), (1.05, -.03, z+.02)], .032, 'planche2', F_(6, 4) if not LOIN else 3, L=9) for z in (.28, .95)]; [tube([(x+s*.46, -.02+.03*s, .28), (x-s*.46, -.02+.03*s, .95)], .026, 'planche', F_(6, 4) if not LOIN else 3, L=9) for x in (-.5, .5) for s in S2]
def vignes():
    G.objet(N('cep')); r_ = np.random.default_rng(3)   # trois mètres de rang : les piquets, les fils, les ceps tordus, les pampres, le raisin
    [bx(x-.03, x+.03, -.03, .03, 0, 1.45, 'planche', .006, L=9) for x in (-1.5, 1.45)]; LOIN or [tube([(-1.5, 0, z), (1.5, 0, z)], .005, 'fonte', 3, L=9) for z in (.7, 1.05, 1.38)]
    for x in np.arange(-1.2, 1.3, .6): lisr([(x, 0, 0), (x+.05, .03, .25), (x-.04, -.02, .5), (x+.02, 0, .74)], [.040, .032, .034, .022], 'boisf', F_(6, 4) if not LOIN else 3, 3 if not LOIN else 1)
    for i in range(F_(150, 60) if not LOIN else 16): x, z = r_.uniform(-1.5, 1.5), .62+r_.uniform(0, .95); s = r_.choice((-1, 1)); l = r_.uniform(.13, .20)*(1 if not LOIN else 3.); feuille((x, s*.06, z), (r_.uniform(-.8, .8), s, r_.uniform(-.9, .5)), l, l*.95, ('feuille', 'feuille2', 'herbe')[i % 3])
    LOIN or [boule(x+a, s*.10, z-.05*b, .024, 'l5', nu=5, nv=4) for x, s, z in ((-1., -1, .75), (-.3, -1, .8), (.5, -1, .74), (1.1, -1, .8), (.1, 1, .76)) for a, b in ((0, 0), (.03, .6), (-.03, .5), (.01, 1.4), (-.015, 2.2), (.02, 2.9))]
    G.objet(N('coteau')); nx, ny = (15, 13) if not LOIN else (5, 5); h = lambda x, y: 6.*max(0, min(1, (y+1)/17))**1.05+(0 if LOIN else .06*math.sin(x*1.3+y)*math.sin(y*2.1)); nappe([[(x, y, h(x, y)) for x in np.linspace(-15, 15, nx)] for y in np.linspace(-1, 17, ny)], 'terrev', vers=(0, 0, 1), L=9); [nappe([[(x, y+e, h(x, y+e)+.03) for x in np.linspace(-15, 15, nx)] for e in (-.45, .45)], 'herbe', vers=(0, 0, 1), L=9) for y in np.arange(.8, 16.5, 1.6)]
    G.objet(N('cour')); nappe([[(x, y, .02) for x in np.linspace(-9, 6, 4)] for y in np.linspace(-6, 1, 3)], 'gravier', vers=(0, 0, 1), L=9)
def moulin():   # le moulin de bois sur son pivot : la cage de planches, le toit courbe, l'escalier de queue, les ailes à claire-voie
    G.objet(N('moul')); n = 12 if not LOIN else 7; lathe(0, 0, 0, [(3.3, 0), (3.0, 2.6), (3.15, 2.7), (3.15, 2.85), (2.6, 2.9)], 'moel', n*2, L=.8); [bx(-3.2, 3.2, y-.14, y+.14, 2.85, 3.10, 'planche2', .02, L=9) for y in np.linspace(-2.6, 2.6, 5)]
    w, d, z0, z1 = 1.75, 2.2, 3.1, 8.2
    for (ax, ay), (bx_, by) in (((-w, -d), (w, -d)), ((w, -d), (w, d)), ((w, d), (-w, d)), ((-w, d), (-w, -d))):
        a, b = np.array((ax, ay)), np.array((bx_, by)); L__ = np.linalg.norm(b-a); m_ = int(L__/.24) if not LOIN else 4; u = (b-a)/L__; v = (u[1], -u[0], 0)
        for i in range(m_): p, q = a+(b-a)*i/m_, a+(b-a)*(i+.94)/m_; e = .02*(i % 2); o = np.array(v[:2])*e; pl([(*(p+o), z0), (*(q+o), z0), (*(q+o), z1), (*(p+o), z1)], ('planche', 'planche2', 'planche')[i % 3])
        for z in (z0, z0+2.4, z1-.1): c = np.array(v[:2])*.06; tube([(*(a+c), z), (*(b+c), z)], .07, 'planche2', 4, L=9)
    k = F_(9, 6) if not LOIN else 4; R4 = [((w+.25)*math.cos(t), z1+1.9*math.sin(t)**.8) for t in np.linspace(0, pi, k)]; nappe([[(x, y, z) for x, z in R4] for y in (-d-.35, d+.35)], 'planche2', vers='d', L=9); [pl([(x, y, z) for x, z in (R4 if s < 0 else R4[::-1])], 'planche') for s, y in ((-1, -d-.02), (1, d+.02))]
    fenetre_y = -d-.03; q4(-.35, .35, 4.2, 5.0, fenetre_y, 'noir'); LOIN or (bx(-.42, .42, fenetre_y-.05, fenetre_y+.02, 4.12, 4.20, 'blanc', .01, L=9), bx(-.42, .42, fenetre_y-.05, fenetre_y+.02, 5.0, 5.08, 'blanc', .01, L=9), bx(-.02, .02, fenetre_y-.03, fenetre_y+.02, 4.2, 5.0, 'blanc', .004, L=9))
    [bx(-.5, .5, d+.3+i*.30, d+.65+i*.30, 2.9-i*.26, 2.96-i*.26, 'planche', .008, L=9) for i in range(11 if not LOIN else 5)]; [tube([(s*.5, d, 3.9), (s*.5, d+3.6, .9)], .04, 'planche2', 4, L=9) for s in S2]
    zc = 8.35; tube([(0, -d+.4, zc), (0, -d-1.05, zc-.0)], .20, 'planche2', 8 if not LOIN else 5, L=9); boule(0, -d-1.05, zc, .30, 'fonte', nu=10 if not LOIN else 6, nv=7 if not LOIN else 4)
    for i in range(4):
        with G.at(0, -d-.95, zc, ry=i*pi/2+.42):
            bx(-.085, .085, -.07, .07, 0, 6.9, 'planche2', .01, L=9); LOIN or [bx(-.14, .95, -.02, .02, z-.025, z+.025, 'planche', .004, L=9) for z in np.arange(1.3, 6.9, .36)]; [bx(x-.025, x+.025, -.03, .03, 1.25, 6.85, 'planche', .004, L=9) for x in ((.42, .93) if not LOIN else (.45, .9))]
            if LOIN: [bx(-.1, .95, -.01, .01, z, z+.10, 'planche') for z in np.arange(1.4, 6.8, .9)]
    [tube([(s*3.0, y, 3.1), (s*3.0, y, 4.0)], .035, 'planche', 4, L=9) for s in S2 for y in (np.linspace(-2.6, 2.6, 7) if not LOIN else (-2.6, 2.6))]; [tube([(s*3.0, -2.7, 4.0), (s*3.0, 2.7, 4.0)], .04, 'planche2', 4, L=9) for s in S2]
def abbesses():   # l'édicule d'Hector Guimard : la balustrade à écussons, les quatre tiges de fonte, la marquise de verre en éventail
    metro()
    for x, y, h in ((-1.75, 2.4, 3.05), (1.75, 2.4, 3.05), (-1.75, -2.3, 2.75), (1.75, -2.3, 2.75)):
        s = -1 if x > 0 else 1; k = 1 if y > 0 else -1; k = -k; lisr([(x, y, 0), (x, y, .6), (x+s*.02, y, 1.5), (x, y, 2.3), (x-s*.05, y, h), (x-s*.16, y+.0, h+.30)], [.19, .12, .070, .062, .085, .05], 'guim', F_(12, 7) if not LOIN else 5, 5 if not LOIN else 1)
        if LOIN: continue
        for a in np.arange(5)*2*pi/5: c, d = math.cos(a), math.sin(a); lisr([(x+.18*c, y+.18*d, .02), (x+.13*c, y+.13*d, .5), (x+.085*c, y+.085*d, 1.2), (x+.066*c, y+.066*d, 1.8)], [.042, .032, .020, .006], 'guim', 6, 4)
        for q in S2: lisr([(x, y, h-.55), (x+q*.20, y+.02, h-.22), (x+q*.42, y+.02, h+.10), (x+q*.34, y, h+.24), (x+q*.22, y, h+.14)], [.040, .030, .024, .018, .008], 'guim', 6, 5); lisr([(x, y, h-.45), (x, y+q*.24, h-.16), (x, y+q*.55, h+.10)], [.036, .028, .014], 'guim', 6, 4)
    # la marquise : la rive ondulée, le faîte qui se relève vers l'entrée (game : le nord), les nervures
    def toit(u, v): x = (u*2-1)*2.35; y = -3.05+6.2*v; return (x, y, 3.05+.42*v+.42*(1-abs(u*2-1)**1.7)+.16*(math.cos((u*2-1)*pi*3)*.12))
    U, Vv = np.linspace(0, 1, F_(15, 9) if not LOIN else 5), np.linspace(0, 1, F_(8, 5) if not LOIN else 3); rive = [toit(0, v) for v in Vv]+[(lambda p: (p[0], p[1]+.40*math.sin(pi*u), p[2]+.10*math.sin(pi*u)))(toit(u, 1)) for u in U[1:-1]]+[toit(1, v) for v in Vv[::-1]]; tube(rive, .060, 'guim', F_(7, 5) if not LOIN else 4, L=9); tube([toit(u, 0) for u in U], .055, 'guim', F_(7, 5) if not LOIN else 4, L=9); tube([toit(.5, v) for v in Vv], .045, 'guim', 5 if not LOIN else 3, L=9)
    LOIN or ([tube([tuple(np.array(toit(u, v))-(0, 0, .02)) for v in Vv], .020, 'guim', 4, L=9) for u in np.linspace(0, 1, 11)[1:-1]]+[tube([tuple(np.array(toit(u, v))-(0, 0, .035)) for u in U], .026, 'guim', 4, L=9) for v in (.33, .66)]+[tube([p, (p[0], p[1], p[2]-.10)], .012, 'guimf', 4, L=9) for p in rive[::2]])
    y = 3.28; lisr([(-1.62, y, 3.02), (-.9, y, 3.16), (0, y, 3.20), (.9, y, 3.16), (1.62, y, 3.02)], .035, 'guim', 6 if not LOIN else 4, 3 if not LOIN else 1); lisr([(-1.62, y, 2.62), (-.9, y, 2.50), (0, y, 2.47), (.9, y, 2.50), (1.62, y, 2.62)], .035, 'guim', 6 if not LOIN else 4, 3 if not LOIN else 1); X = np.linspace(-1.60, 1.60, 13 if not LOIN else 5); nappe([[(x, y+.004, 2.835+q*(.175+.17*(1-(x/1.62)**2)-.01)) for x in X] for q in (-1, 1)], 'creme', vers=(0, 1, 0), L=9); nappe([[(x, y-.02, 2.835+q*(.175+.17*(1-(x/1.62)**2)-.01)) for x in X] for q in (-1, 1)], 'guimf', vers=(0, -1, 0), L=9)
    [tube([(s*1.62, y, 2.60), (s*1.70, 2.42, 2.55)], .03, 'guim', 5 if not LOIN else 3, L=9) for s in S2]; [tube([(s*1.62, y, 3.02), (s*1.72, 2.42, 3.05)], .03, 'guim', 5 if not LOIN else 3, L=9) for s in S2]
    G.objet(N('verre_abb')); nappe([[tuple(np.array(toit(u, v))+(0, 0, .02)) for u in U] for v in Vv], 'miroir', vers=(0, 0, 1), L=9)
    G.objet(N('lum_abb')); [boule(-1.1+i*.55, -2.48, -.45, .10, 'lampe', nu=10 if not LOIN else 6, nv=7 if not LOIN else 4) for i in range(5)]; [boule(s*1.45, 2.42, 2.62, .11, 'lampe', (1, 1, 1.4), 10 if not LOIN else 6, 7 if not LOIN else 4) for s in S2]
def tout(loin):
    global LOIN, R_
    LOIN = loin; R_ = np.random.default_rng(7); sculpt.FIN = .5 if (loin or MOB) else 1.; saint_pierre(); bronzes(); lapin_agile(); vignes(); moulin(); abbesses()
if __name__ == '__main__':
    S_ = "if True:\n"+SRC.split("if __name__ == '__main__':\n")[1]; S_ = S_.replace('/village', '/reperes').replace("('dv', 'dw', 'dvp', 'band', 'cons', 'store', 'storr', 'porte')", "()").replace("VU = (", "VU = ('coteau', 'cour', 'cep', ")
    S_ = re.sub(r"elif n\[0\] != 'r'.*?(?=            for q in pl_:)", "else: pl_ = ([((-9, .03, 0), (9, .03, 0), (9, .03, 9), (-9, .03, 9))] if n == 'pm' else [])+([((-19, -19, -.005), (19, -19, -.005), (19, 19, -.005), (-19, 19, -.005))] if n != 'abb' else [])\n", S_, flags=re.S); exec(S_)

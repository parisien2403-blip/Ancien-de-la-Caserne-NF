# Les objets de l'inventaire de l'appartement (10.527) : le Minitel, les poupées, les pendules, les crucifix, les miroirs, le cheval à bascule, les plantes, les tableaux, le sapin, la crèche…
#   python appart_objets.py <dossier> 24 lot1 [compte] ; puis « 8 leger lot1 » (lot1 : les meubles et la maison ; lot2 : le mur ; lot3 : les plantes ; lot4 : Noël)     SEUL=minitel : ne recuire que celui-là
# Chaque objet est dans son repère : le sol (ou le centre, au mur) à z=0, sa face vers -y. La planche peinte : objets_peints.py
import os; exec(open(os.path.dirname(os.path.abspath(__file__))+'/appart_commun.py').read()); from glaise import Glaise, reduire
LOT = next((a for a in sys.argv if a.startswith('lot')), 'lot1'); RN = np.random.default_rng(int(LOT[3])*7)
mt('pl', B_, .12, .55, tex='objets', moy='#b8a988'); mt('plV', B_, .55, .16, tex='objets', moy='#d8cfae'); mt('ecran', B_, .9, .06, tex='objets', moy='#202422')
def feuillet(P, m, c, vers): a, b, w, h = c; plan_(P, m, vers, [(a/2048, 1-(b+h)/2048), ((a+w)/2048, 1-(b+h)/2048), ((a+w)/2048, 1-b/2048), (a/2048, 1-b/2048)], L=.25)   # un dessin de la planche (x, y, largeur, hauteur) : bas-gauche, bas-droite, haut-droite, haut-gauche
def face(x0, x1, z0, z1, y, c, m='pl'): feuillet([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], m, c, (0, -1, 0))
def rond(x, y, z, r, c, m='plV', n=40, bomb=.004):   # un cadran bombé
    a, b, w, h = c; n = fi(n, 24); A = np.arange(n)*2*pi/n; q = [(x, y-bomb, z)]+[(x+r*k*math.cos(t), y-bomb*(1-k*k), z+r*k*math.sin(t)) for k in (.5, 1) for t in A]; uv = [((a+w/2)/2048, 1-(b+h/2)/2048)]+[((a+w/2+w*.495*k*math.cos(t))/2048, 1-(b+h/2-h*.495*k*math.sin(t))/2048) for k in (.5, 1) for t in A]; i = np.arange(n); j = (i+1) % n; G.add(q, [np.stack([np.zeros(n, int), 1+i, 1+j], 1), np.stack([1+i, 1+n+i, 1+n+j, 1+j], 1)], m, uv=uv, L=9)
def acanthe(x, y, z, a, l, w, m, h=.35, lobes=4, n=9):   # une feuille d'acanthe en relief sur le plan de face, qui part vers l'angle a
    T = np.linspace(0, 1, fi(n*2, n)); Q = np.linspace(-1, 1, fi(7, 5)); ca, sa = math.cos(a), math.sin(a); O = []
    for t in T:
        ww = w*.5*(math.sin(pi*min(1, t*.86+.14))**.6)*(1-.24*abs(math.sin(lobes*pi*t))); O.append([(x+ca*l*t-sa*ww*q, y-w*h*((1-abs(q)**1.6)*math.sin(pi*min(1, t+.12))**.5*(1-.25*(abs(q) < .18))+.55*t**3), z+sa*l*t+ca*ww*q) for q in Q])
    nappe(O, m, vers=(0, -1, 0), L=9)
def volute(x, y, z, a, s, r, m, sens=1, n=16):   # un rinceau qui s'enroule
    P = []; p = np.array([x, z]); th = a
    for i in range(n): p = p+np.array([math.cos(th), math.sin(th)])*s*(1-i/n*.75)/n*2.2; th += sens*(.12+i/n*.9); P.append((p[0], y, p[1]))
    tube([(x, y, z), *P], [r*(1-.55*i/n) for i in range(n+1)], m, 6); boule(*P[-1], r*1.25, m, nu=8, nv=5)
def tourne(x, y, z0, h, r, m, prof=None): lathe(x, y, z0, [(q*r, p*h) for q, p in (prof or [(.7, 0), (.85, .03), (.85, .06), (.55, .10), (.5, .14), (.8, .30), (.95, .42), (.7, .60), (.55, .70), (.9, .74), (.9, .77), (.6, .80)])], m, 16, L=9)
def pied_c(x, y, h, w, m): tourne(x, y, 0, h, w, m); bx(x-w, x+w, y-w, y+w, h*.80, h, m, .003, L=.3)   # un pied tourné, son dé
def aiguille(x, y, z, a, l, w, m): c, s = math.sin(a), math.cos(a); G.add([(x-s*w, y, z+c*w), (x+s*w, y, z-c*w), (x+c*l, y, z+s*l)], [np.array([[0, 1, 2]])], m)
mt('mir', '#dfe6ea', 2.1, .01, 1); Q_ = Q
exec(open(ICI+f'/appart_objets_{LOT}.py').read())
Q = Q_; finir_meubles('objets'+LOT[3], sans_ombre=SANS, cibles=CIBLES)

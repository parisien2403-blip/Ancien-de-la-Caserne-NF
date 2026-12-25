# Le jardin de coraux de la balade (une colonie de chaque sorte, à semer et à illuminer), et la grande fresque aux dauphins des temples de l'Atlantide
#   python jardin.py <dossier du décor> <échantillons> <dossier des matières> [leger|fresque]
import os, sys; ICI = os.path.dirname(os.path.abspath(__file__))
def fresque(dst):
    import numpy as np; from PIL import Image, ImageDraw, ImageFilter; from math import sin, cos, pi, hypot; g = np.random.default_rng(12); W, H, Q = 2048, 768, 2; hx = lambda c: tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
    im = Image.new('RGB', (W*Q, H*Q), hx('#e6d3a6')); d = ImageDraw.Draw(im)
    def sp(P, n=14, f=False):
        P = [np.array(p, float) for p in P]; R = [P[-1], *P, P[0], P[1]] if f else [2*P[0]-P[1], *P, 2*P[-1]-P[-2]]; o = []
        for i in range(1, len(R)-2):
            a, b, c, e = R[i-1:i+3]; o += [.5*(2*b+(c-a)*t+(2*a-5*b+4*c-e)*t*t+(3*b-a-3*c+e)*t**3) for t in np.linspace(0, 1, n, endpoint=False)]
        return o+([] if f else [P[-1]])
    po = lambda P, c: d.polygon([(float(x)*Q, float(y)*Q) for x, y in P], fill=hx(c))
    def li(P, w, c):   # un trait de pinceau : il s'affine aux deux bouts
        n = len(P)
        for i, (x, y) in enumerate(P): t = i/max(1, n-1); r = Q*w*(.35+.65*sin(pi*min(1, max(.02, t*1.02)))**.5)/2; d.ellipse((x*Q-r, y*Q-r, x*Q+r, y*Q+r), fill=hx(c))
    dens = lambda P: [tuple(np.array(a)+(np.array(b)-np.array(a))*k/6) for a, b in zip(P, P[1:]) for k in range(6)]
    # la mer en larges vagues, les rochers fleuris
    for y0, c, am in ((150, '#2f7fa6', 16), (300, '#2a72a0', 20), (455, '#22628f', 18)): po([(0, H)]+[(x, y0+am*sin(x/93+y0)+am*.6*sin(x/41+2*y0)) for x in range(0, W+9, 8)]+[(W, H)], c); li(dens([(x, y0+am*sin(x/93+y0)+am*.6*sin(x/41+2*y0)-4) for x in range(0, W+9, 8)]), 5, '#f0e6cc')
    for k in range(5): y = 210+k*78; [li(dens(sp([(x+g.integers(40), y), (x+34, y-9), (x+68, y), (x+100, y-7)], 6)), 2.6, '#6fb0c6') for x in range(20+37*k, W, 230)]
    def rocher(x, l, h, c, c2): P = sp([(x-l, 690), (x-l*.7, 690-h*.5), (x-l*.25, 690-h*.8), (x+l*.1, 690-h), (x+l*.55, 690-h*.6), (x+l, 690)], 10); po(P+[(x+l, 700), (x-l, 700)], c); li(dens([(a+6, b+12) for a, b in P[6:-8]]), 4, c2); li(dens(P), 4, '#5a2c22')
    for x, l, h, c in ((90, 150, 130, '#c2714a'), (420, 120, 80, '#d8a452'), (700, 170, 110, '#b85a44'), (1040, 130, 70, '#d8a452'), (1400, 170, 125, '#c2714a'), (1740, 140, 85, '#b85a44'), (1990, 130, 120, '#d8a452')): rocher(x, l, h, c, '#eac68a')
    for i in range(26):   # les algues
        x = 40+i*78+g.integers(30); h = 70+g.integers(80); s = g.choice([-1, 1]); T = sp([(x, 690), (x+s*14, 690-h*.35), (x-s*8, 690-h*.7), (x+s*10, 690-h)], 8); li(dens(T), 5, '#3f6b3c'); [po(sp([T[j], T[j]+np.array([z*16, -14]), T[j]+np.array([z*26, -6]), T[j]+np.array([z*14, 4])], 5, True), ('#4f8048', '#2f5a3a')[j % 2]) for j in range(4, len(T)-1, 4) for z in (-1, 1)]
    def dauphin(x, y, s, an, m=1):
        ca, sa = cos(an), sin(an); f = lambda P: [(x+m*s*(a*ca-b*sa), y+s*(a*sa+b*ca)) for a, b in P]
        dos = sp([(-150, 10), (-110, -14), (-50, -44), (20, -52), (80, -34), (118, -8), (160, 4)]); ven = sp([(160, 4), (120, 14), (60, 28), (-10, 30), (-80, 24), (-150, 10)]); mi = sp([(160, 4), (112, 2), (50, -10), (-20, -14), (-90, -2), (-150, 10)])
        po(f(sp([(-140, 8), (-178, -36), (-214, -44), (-190, -4), (-206, 44), (-172, 30)], 8, True)), '#17405f'); po(f(sp([(-14, -48), (-34, -92), (-62, -100), (-52, -66), (-46, -42)], 8, True)), '#17405f'); po(f(dos+ven), '#f4ead2'); po(f(dos+mi[::1]), '#1f5a84'); li(dens(f(mi)), 7*s, '#e0a03a'); li(dens(f([(a, b+7) for a, b in mi[6:-6]])), 3*s, '#1c3a4c')
        po(f(sp([(52, 20), (34, 62), (10, 84), (14, 50), (22, 26)], 8, True)), '#17405f'); li(dens(f(dos)), 3.2*s, '#12283a'); li(dens(f(ven)), 3.2*s, '#12283a'); a, b = f([(96, -12)])[0]; r = 7*s*Q; d.ellipse((a*Q-r, b*Q-r, a*Q+r, b*Q+r), fill=hx('#f4ead2')); r *= .5; d.ellipse((a*Q-r, b*Q-r, a*Q+r, b*Q+r), fill=hx('#12283a')); li(dens(f(sp([(158, 6), (128, 8), (104, 12)], 6))), 2.4*s, '#12283a')
    def poiss(x, y, s, c, m=1): f = lambda P: [(x+m*s*a, y+s*b) for a, b in P]; B = sp([(40, 0), (14, -18), (-24, -10), (-44, 0), (-24, 10), (14, 18)], 8, True); po(f([(-36, 0), (-64, -18), (-56, 0), (-64, 18)]), c); po(f(B), c); li(dens(f(B)), 2.2, '#4a1c18'); [li(dens(f([(q, -11), (q-5, 0), (q, 11)])), 2.4, '#f4e2b4') for q in (-14, 0, 13)]; a, b = f([(26, -3)])[0]; d.ellipse((a*Q-5, b*Q-5, a*Q+5, b*Q+5), fill=hx('#1a1010'))
    def poulpe(x, y, s):
        for k in range(8):
            z = 1 if k < 4 else -1; i = k % 4; L = [(z*18, 30), (z*(60+34*i), 62-26*i), (z*(118+26*i), 96-62*i), (z*(150+10*i), 60-72*i)]; e = L[-1]; r = 34-3*i; L += [(e[0]-z*r*.4+z*r*cos(q)*(1-q/9), e[1]-r*.2+r*sin(q)*(1-q/9)) for q in (.6, 1.6, 2.6, 3.6, 4.6, 5.6)]; P = [(x+s*a, y+s*b) for a, b in sp(L, 10)]; n = len(P)
            for c, w0 in (('#5a1c1c', 27), ('#c4523a', 21)):
                for j, (a, b) in enumerate(dens(P)): r = Q*s*w0*(1-.80*j/(6*n))/2; d.ellipse((a*Q-r, b*Q-r, a*Q+r, b*Q+r), fill=hx(c))
            for j in range(6, n-4, 4): a, b = P[j]; r = Q*s*(6-4*j/n); d.ellipse((a*Q-r, b*Q-r, a*Q+r, b*Q+r), fill=hx('#f2d6ae'))
        for c, u in (('#5a1c1c', 1.06), ('#c4523a', 1.)): po([(x+s*u*a, y+s*(u*(b+35)-35)) for a, b in sp([(0, 46), (-40, 26), (-34, -10), (-58, -60), (-34, -112), (0, -122), (34, -112), (58, -60), (34, -10), (40, 26)], 10, True)], c)
        for z in (-1, 1): a, b = x+z*20*s, y+2*s; [d.ellipse(((a-r*s)*Q, (b-r*s)*Q, (a+r*s)*Q, (b+r*s)*Q), fill=hx(c)) for r, c in ((15, '#f4ead2'), (8, '#1a1010'), (2.6, '#f4ead2'))]
        [li(dens(sp([(x-26*s+j*4*s, y-(40+14*j)*s), (x, y-(46+14*j)*s), (x+26*s-j*4*s, y-(40+14*j)*s)], 6)), 3, '#8a2c22') for j in range(5)]
    def argonaute(x, y, s): S_ = [(x+s*(r*cos(q)), y+s*(r*sin(q))) for q, r in ((q, 62*np.exp(-.17*q)) for q in np.linspace(0, 13, 90))]; po([(x+s*62*cos(q)*(1 if q < pi else 1), y+s*58*sin(q)) for q in np.linspace(0, 2*pi, 50)], '#f0dcae'); li(S_, 5, '#8a3a22'); [li(dens([(x+s*24*cos(q), y+s*24*sin(q)), (x+s*58*cos(q+.25), y+s*56*sin(q+.25))]), 3, '#c8743a') for q in np.linspace(.2, 6, 15)]; [li(dens(sp([(x+s*50, y-s*20), (x+s*(80+14*j), y-s*(50+10*j)), (x+s*(70+30*j), y-s*(90-14*j))], 8)), 5, '#b85a44') for j in range(3)]
    dauphin(250, 300, 1.15, -.22); dauphin(560, 470, .92, .12); dauphin(1460, 280, 1.15, -.20, -1); dauphin(1770, 455, .95, .10, -1); dauphin(1140, 215, .70, -.28); poulpe(985, 440, 1.12); argonaute(1650, 610, .62); argonaute(330, 575, .58)
    for x, y, s, c, m in ((90, 420, .95, '#c4523a', 1), (150, 465, .8, '#d8963a', 1), (430, 215, .8, '#d8963a', 1), (700, 300, .95, '#c4523a', 1), (755, 345, .75, '#d8963a', 1), (1255, 330, .9, '#d8963a', -1), (1300, 540, .95, '#c4523a', -1), (1225, 580, .75, '#d8963a', -1), (1930, 330, .95, '#c4523a', -1), (1890, 380, .75, '#d8963a', -1), (1640, 190, .75, '#c4523a', -1)): poiss(x, y, s, c, m)
    for x, y in ((610, 640), (1180, 655), (1530, 640), (840, 660)): [li(dens([(x, y), (x+24*cos(q), y+24*sin(q))]), 3, '#2a1420') for q in np.linspace(0, 6.1, 18)]; d.ellipse(((x-11)*Q, (y-11)*Q, (x+11)*Q, (y+11)*Q), fill=hx('#4a2040'))
    # les frises : la vague en volutes, les rosettes
    for y0, y1 in ((0, 104), (690, H)): d.rectangle((0, y0*Q, W*Q, y1*Q), fill=hx('#ecdcb2'))
    for y, h, c in ((0, 12, '#7a2c22'), (90, 8, '#7a2c22'), (100, 5, '#1f5a84'), (690, 5, '#1f5a84'), (697, 7, '#7a2c22'), (756, 12, '#7a2c22')): d.rectangle((0, y*Q, W*Q, (y+h)*Q), fill=hx(c))
    for x in range(0, W, 128): li([(x+40+(30*np.exp(-.11*q))*cos(q+2.6)*1.05, 52+(30*np.exp(-.11*q))*sin(q+2.6)) for q in np.linspace(0, 12.5, 90)], 8, '#1f5a84'); li(dens(sp([(x+15, 68), (x-14, 84), (x-52, 62), (x-62, 34), (x-88+0, 22)], 8)), 8, '#1f5a84'); po([(x+40+5*cos(q), 52+5*sin(q)) for q in np.linspace(0, 6.2, 12)], '#c4523a')
    for x in range(32, W, 64): [po(sp([(x, 730), (x+22*cos(q-.26), 730+22*sin(q-.26)), (x+25*cos(q), 730+25*sin(q)), (x+22*cos(q+.26), 730+22*sin(q+.26))], 4, True), ('#1f5a84', '#c4523a')[k % 2]) for k, q in enumerate(np.linspace(0, 2*pi, 8, endpoint=False))]; po([(x+7*cos(q), 730+7*sin(q)) for q in np.linspace(0, 6.2, 14)], '#e0a03a')
    A = np.asarray(im.resize((W, H), Image.LANCZOS), float)/255
    def tu(f, r=1.): a = g.random((max(2, int(f*H/W))+3, f+3)); return np.asarray(Image.fromarray((a*255).astype('u1')).resize((W, H), 3), float)/255
    fb = lambda f: .5*tu(f)+.27*tu(f*2)+.15*tu(f*4)+.08*tu(f*8); n1, n2, n3 = fb(10), fb(40), fb(7); pl = np.array(hx('#d9c8a4'))/255
    A = A*(.80+.40*n2[..., None]); u = np.clip((n1-.56)*7, 0, 1)*(.35+.65*(n2 > .47)); A = A*(1-.55*u[..., None])+pl*.55*u[..., None]   # le pigment s'efface
    fis = np.exp(-np.abs(fb(9)-.5)/.0035)*.7+np.exp(-np.abs(fb(15)-.47)/.003)*.5; tr = np.clip((n3*.6+n2*.4-.655)*60, 0, 1); bo = np.clip(1-np.abs((n3*.6+n2*.4-.655)*60-.3)*1.4, 0, 1); st = np.array(hx('#9aa6a8'))/255; A = A*(1-tr[..., None])+st*(.7+.5*tu(200)[..., None])*tr[..., None]; A *= (1-.55*np.clip(fis, 0, 1)*(1-tr))[..., None]; A *= (1-.5*bo*(tr > .1))[..., None]
    Image.fromarray((np.clip(A, 0, 1)*255+.5).astype('u1')).save(dst, quality=87, method=6)
    h = np.asarray(Image.fromarray(((1-tr)*(1-.5*np.clip(fis, 0, 1))*200+n2*40).astype('u1')).filter(ImageFilter.GaussianBlur(1.1)), float)/255; gy, gx = np.gradient(h); N = np.stack([-gx*7, gy*7, np.ones_like(h)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); Image.fromarray(((N*.5+.5)*255+.5).astype('u1')).save(dst.replace('.webp', '_n.webp'), quality=82, method=6)
if 'fresque' in sys.argv: fresque(sys.argv[3]+'/fresque.webp'); sys.exit()
SRC = open(ICI+'/recif.py').read(); exec(SRC.split("Z = lambda T:")[0].replace('__file__', "(ICI+'/recif.py')"))
for i, (sp_, s, c) in enumerate((('cerf', 1.0, 0), ('gorg', 1.1, 0), ('cerv', .85, 0), ('tube', .85, 0), ('mou', .95, 0), ('anem', .9, 0), ('chou', .9, 0), ('tonn', .8, 0), ('gorg', 1.0, 1), ('cerf', .9, 1))):
    G.objet('co%d' % i); rg = np.random.default_rng(20+i); FAB[sp_]((0, 0, -.04), (0, 0, 1.), s, '%s%d' % (sp_, c % len(COU[sp_])))
exec("if __name__ == '__main__':"+SRC.split("if __name__ == '__main__':")[1].replace('recif', 'jardin'))

"""Les titres en relief des bornes (police Luckiest Guy) ; et la moto de Moto Éclair."""
from bornes_lib import *
from scipy.ndimage import distance_transform_edt
T = {'orage': ("L'ORAGE", '#b89aff', '#5a2ad0'), 'galaxie': ('GALAXIE 12', '#6af0ff', '#1a5ad0'), 'casse': ('CASSE\nNUAGES', '#ffd23c', '#e84a1c'), 'bulle': ('BULLE & CO', '#ff9ae0', '#c81e8a'), 'course': ('TURBO\nNUAGE', '#ffd23c', '#e0182c'), 'moto': ('MOTO\nÉCLAIR', '#8af0ff', '#1a4ae0'), 'plume': ('NINJA\nPLUME', '#ffb02e', '#c81e3c'), 'vent': ('SUPER\nVENT', '#b8f4ff', '#1a7ad0'), 'serpent': ('SERPENTIN', '#c8ff5a', '#1a8a3a'), 'dragon': ('DRAGONNEAU', '#ffb84a', '#c0201c'), 'chevalier': ('CHEVALIER', '#f0f4ff', '#4a5ab0'), 'donjon': ('LE DONJON', '#ffc84a', '#7a2ab0'), 'palet': ('NUAGE\nHOCKEY', '#ffffff', '#1a6ae0'), 'taupes': ('TAPE\nTAUPES', '#ffe14a', '#3a9a1c'), 'paniers': ('PANIERS', '#ffa02a', '#7a2ad0'), 'pince': ('LA PINCE', '#ffe0f4', '#e02a8a')}
F = os.path.join(ICI, '../../public/fonts/')
for k, (t, c, o) in T.items():
    neuf(56); studio(bord1='#ffffff', bord2='#ffffff', f=1.15); L = t.split('\n'); n = max(map(len, L)); camera((0, -20, -3.2), larg=max(n*.84+1.0, 5.4))
    for j, l in enumerate(L):
        g = G(l=(0, 0, ((len(L)-1)/2-j)*1.24), r=(0, -.045*(1 if j % 2 == 0 else -1), 0))
        a = texte(l, mat(c, .16, vernis=1, e=.10), 1.35, .10, g, l=(0, -.16, 0), police=''); a.data.font = bpy.data.fonts.load(F+'LuckiestGuy.ttf', check_existing=True); a.data.bevel_depth = .045; a.data.bevel_resolution = 4; a.data.space_character = 1.06
    a = rendu(600, 330); f = Image.fromarray(a); A = f.getchannel('A'); H = np.zeros((354, 624), np.uint8); H[8:338, 12:612] = np.asarray(A); fr = Image.new('RGBA', (624, 354)); fr.paste(f, (12, 8))
    def gros(r, dy=0):   # les lettres grossies de r points : le liseré, puis le bord de nuit
        d = distance_transform_edt(H < 128); m = np.clip(r+.5-d, 0, 1); return np.roll(m, dy, 0)
    R = np.zeros((354, 624, 4)); c1, c0 = (np.array([int(q[i:i+2], 16) for i in (1, 3, 5)], float) for q in (o, '#140e30')); nuit = np.maximum.reduce([gros(12, q) for q in range(0, 9)]); lis = gros(7); yy = np.linspace(1.25, .75, 354)[:, None, None]; R[..., :3] = c0; R[..., 3] = nuit*255; R[..., :3] += (np.clip(c1*yy, 0, 255)-R[..., :3])*lis[..., None]; a = Image.fromarray(R.astype(np.uint8), 'RGBA'); a.alpha_composite(fr); a = np.asarray(a); al = a[..., 3]; y, x = np.nonzero(al > 3); a = a[y.min():y.max()+1, x.min():x.max()+1]; Image.fromarray(a).save(f'{DEST}/titre-{k}.webp', quality=86, method=6); print(k, a.shape, flush=True)

"""Les mêmes décors sous une autre lumière, pour les bornes jumelles (Galaxie 12, Bulle & Co, Dragonneau, Le Donjon)."""
from PIL import Image
import numpy as np, colorsys, os, sys
D = os.environ.get('BORNES_DEST') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/images/bornes')
for n, h, s, v in (('orage-fond', -.20, 1.1, 1.05), ('casse-fond', .30, .85, .92), ('serpent-fond', .56, .9, .85), ('donjon-fond', -.16, 1.0, 1.0)):
    i = Image.open(f'{D}/{n}.webp'); a = i.getchannel('A') if i.mode == 'RGBA' else None; q = np.asarray(i.convert('RGB').convert('HSV')).astype(float); q[..., 0] = (q[..., 0]+h*255) % 256; q[..., 1] = np.clip(q[..., 1]*s, 0, 255); q[..., 2] = np.clip(q[..., 2]*v, 0, 255); o = Image.fromarray(q.astype('uint8'), 'HSV').convert('RGB')
    if a: o.putalpha(a)
    o.save(f'{D}/{n}-2.webp', quality=84, method=6)

# Les montagnes du Corbier : calcule le relief, le peint, l'écrit pour le jeu        python cimes.py <dossier public/decors/corbier> [garde]
import sys, os, subprocess, gzip, numpy as np; from PIL import Image; ICI = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1]; T = os.environ.get('TMPDIR', '/tmp')+'/cimes'; os.makedirs(T, exist_ok=True); os.makedirs(D, exist_ok=True); X = T+'/cimes'
subprocess.check_call(['gcc', '-O3', '-march=native', '-ffast-math', '-fopenmp', ICI+'/cimes.c', '-o', X, '-lm']); 'garde' in sys.argv or subprocess.check_call([X, 'relief', T]); W, H = 8192, 1024
subprocess.check_call([X, 'vue', T, str(W), str(H), '-8', '32'])
C = np.fromfile(T+'/couleur.rgba', 'u1').reshape(H, W, 4)[..., :3]; N = np.fromfile(T+'/normale.rgba', 'u1').reshape(H, W, 4)[..., :3]
for n, A, q in (('cimes', C, 80), ('cimes_n', N, 84)): im = Image.fromarray(A); im.save(f'{D}/{n}.webp', quality=q, method=6); im.resize((4096, 512), Image.LANCZOS).save(f'{D}/{n}-l.webp', quality=q, method=6)
for n, a, r in (('cimes', 1536, 112), ('cimes-l', 768, 80)): subprocess.check_call([X, 'maille', T, str(a), str(r)]); h = np.fromfile(T+'/maille.i16', '<i2').reshape(r, a); d = np.diff(h.astype('i4'), axis=1, prepend=0).astype('<i2'); open(f'{D}/{n}.bin', 'wb').write(gzip.compress(d.tobytes(), 9, mtime=0))
print({f: os.path.getsize(D+'/'+f)//1024 for f in sorted(os.listdir(D)) if f.startswith('cimes')})

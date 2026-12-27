# Écrit public/empreintes.json : l'empreinte (SHA-256, 10 premiers chiffres) des fichiers que l'appareil garde d'une mise à jour à l'autre (voir public/sw.js). À lancer à chaque publication.
import os, json, hashlib
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public'); E = {}
for d, _, fs in os.walk(P):
    for f in fs:
        c = os.path.join(d, f); u = '/'+os.path.relpath(c, P).replace(os.sep, '/')
        if f.endswith(('.html', '.mp3', '.mp4', '.webmanifest', '.map', '.apk')) or u in ('/sw.js', '/version.json', '/empreintes.json') or os.path.basename(f).startswith(('_', '.')) or u.startswith(('/api/', '/videos/')): continue
        E[u] = hashlib.sha256(open(c, 'rb').read()).hexdigest()[:10]
E['v'] = json.load(open(os.path.join(P, 'version.json')))['version']
json.dump(E, open(os.path.join(P, 'empreintes.json'), 'w'), separators=(',', ':'), sort_keys=True, ensure_ascii=False); print(len(E), 'empreintes', os.path.getsize(os.path.join(P, 'empreintes.json'))//1024, 'Ko')

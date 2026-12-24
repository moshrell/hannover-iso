"""Karte für die Website zusammenstellen: python3 tools/site.py [../kravets-site]   →  public/vorschau/karte-3d/
t/ Kacheln, m/ Modelle (4 Byte Länge + Kopf als JSON + gzip), g/ Standbilder, daten.js für den Browser, lm.json für src/components/HannoverKarte.astro."""
import sys, os, json, shutil, glob, hashlib, struct, base64, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = R + '/blender/web'; Z = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else R + '/../kravets-site') + '/public/vorschau/karte-3d'
shutil.rmtree(Z, ignore_errors=True); [os.makedirs(f'{Z}/{d}') for d in ('t', 'm', 'g')]
t = open(W + '/data.js').read(); D = json.loads(t[t.index('{'):t.rindex('}') + 1]); H = hashlib.md5()
for l in range(len(D['S'])): shutil.copytree(f'{W}/tiles/{l}', f'{Z}/t/{l}')
for f in sorted(glob.glob(W + '/pakete/k_*.json')):
    j = json.load(open(f)); z = base64.b64decode(j['b']); L = [base64.b64decode(x) for x in j.get('l', [])]; k = json.dumps({**j['kopf'], **({'teile': [len(z), *map(len, L)]} if L else {})}, separators=(',', ':')).encode(); open(f"{Z}/m/{os.path.basename(f)[2:-5]}.bin", 'wb').write(struct.pack('<I', len(k)) + k + z + b''.join(L))      # hinter dem Netz: Lichtkarten Abend und Nacht (webp), Längen in kopf.teile
for f in glob.glob(W + '/karten/*.webp'): shutil.copy(f, Z + '/g/')
for f in ('tex_d.webp', 'tex_n.webp'): shutil.copy(f'{W}/{f}', Z)
shutil.copy(R + '/blender/dreid.js', Z); [shutil.copy(f'{R}/blender/site/{f}', Z) for f in ('karte3d.js', 'karte3d.css')]
for f in sorted(glob.glob(Z + '/**/*', recursive=True)):
    if os.path.isfile(f): H.update(open(f, 'rb').read())
mt = open(R + '/landmarks/meta.js').read(); LM = json.loads(mt[mt.index('window.LMETA=') + 13:].rstrip().rstrip(';'))
lm = {n: {k: v for k, v in {**m, **LM.get(n, {})}.items() if k in ('title', 'fact', 'kat', 'year', 'arch', 'addr', 'seo', 'studio', 'rank')} for n, m in D['lm'].items()}
H.update(json.dumps([lm, D['labels'], D['clocks']], sort_keys=True).encode())
aus = {'v': H.hexdigest()[:8], 'S': D['S'], 'T': D['T'], 'box': D['box'], 't': [' '.join(sorted(f[:-5] for f in os.listdir(f'{Z}/t/{l}'))) for l in range(len(D['S']))], 'labels': {l['name']: [l['x'], l['y']] for l in D['labels']}, 'clocks': D['clocks'], 'lm': lm}
open(Z + '/daten.js', 'w').write('window.K3D=' + json.dumps(aus, ensure_ascii=False, separators=(',', ':')) + ';\n'); json.dump({'v': aus['v'], 'lm': lm}, open(Z + '/lm.json', 'w'), ensure_ascii=False, separators=(',', ':'))
open(Z + '/.htaccess', 'w').write('''# Dateien der Hannover-Karte (Seite: /hannover-karte/). Bilder und Modelle tragen ?v=..., daher lange haltbar
<IfModule mod_headers.c>
  Header always set X-Robots-Tag "noindex, nofollow"
  Header set Cache-Control "no-cache"
  <FilesMatch "\\.(webp|bin)$">
    Header set Cache-Control "public, max-age=2592000"
  </FilesMatch>
</IfModule>
<IfModule mod_mime.c>
  AddType application/octet-stream .bin
</IfModule>
''')
print(Z, aus['v'], round(sum(os.path.getsize(f) for f in glob.glob(Z + '/**/*', recursive=True) if os.path.isfile(f)) / 1e6), 'MB')

sys.path.insert(0, R + '/tools'); import route; route.anwenden(Z)
import subprocess; subprocess.run([sys.executable, R + '/tools/teilen.py', Z], check=True)      # Vorschaubilder für geteilte Links

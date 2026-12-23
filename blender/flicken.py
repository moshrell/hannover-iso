"""Fertige Pakete nachbessern (schwarze Stellen), ohne neu zu backen: python3 blender/flicken.py <name,name|alle>"""
import sys, json, gzip, base64, glob, os, re, numpy as np; HERE = os.path.dirname(os.path.abspath(__file__))
q = open(os.path.join(HERE, 'koerper.py')).read(); ns = {'np': np}; exec(q[q.index('def flicken('):q.index('def koerper(')], ns)      # dieselbe Funktion, ohne Blender zu laden
def lauf(n):
    f = f'{HERE}/web/pakete/k_{n}.json'; k = json.load(open(f)); h = k['kopf']; d = bytearray(gzip.decompress(base64.b64decode(k['b']))); N = h['n']; o = 13 * N; M = h.get('maxi', 6.)
    P = np.frombuffer(d, np.uint16, 3 * N).reshape(-1, 3) / 65535 * h['sk']; Nn = np.frombuffer(d, np.int8, 3 * N, 6 * N).reshape(-1, 3) / 127.; L = [(np.frombuffer(d, np.uint8, 3 * N, o + i * 3 * N).reshape(-1, 3) / 255.) ** 2 * M for i in (0, 1)]
    a, b = ns['flicken'](P, Nn, *L); z = int((a != L[0]).any(1).sum())
    for i, x in enumerate((a, b)): d[o + i * 3 * N:o + (i + 1) * 3 * N] = np.round(np.sqrt(np.clip(x, 0, M) / M) * 255).astype(np.uint8).tobytes()
    k['b'] = base64.b64encode(gzip.compress(bytes(d), 6)).decode(); json.dump(k, open(f, 'w'), separators=(',', ':')); print(n, 'nachgebessert', z, 'von', N)
for n in ([os.path.basename(f)[2:-5] for f in sorted(glob.glob(f'{HERE}/web/pakete/k_*.json'))] if sys.argv[1] == 'alle' else sys.argv[1].split(',')): lauf(n)

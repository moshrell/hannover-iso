"""Ferner Boden (ab 125 m, 12-m-Felder, Licht je Eckpunkt) zeigt im gebackenen Paket Kacheln: jede Ecke hat vier verschiedene Werte. Hier bekommen Ecken an derselben Stelle denselben Mittelwert, die Lichtkreise laufen weich aus.
Aufruf nach koerper.py: python3 blender/bodenglatt.py <name> …   (nur Umgebungsnetz, das Gebäude bleibt unberührt; zweimal schadet nicht)"""
import importlib.machinery, math, sys, os, json, gzip, base64, numpy as np, cv2
from scipy.spatial import cKDTree
R = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get('WEB_AUS') or os.path.join(R, 'web')
for name in sys.argv[1:]:
    f = f'{W}/pakete/k_{name}.json'; k = json.load(open(f)); h = k['kopf']; um = h['um']; b = bytearray(gzip.decompress(base64.b64decode(k['b']))); n, i = um['n'], um['i']; a = len(b) - n * 22 - i * 4
    P = np.frombuffer(b, np.uint16, n * 3, a).reshape(-1, 3).astype(float) / 65535 * um['sk'] + um['lo']; o = a + n * 13; E = [np.frombuffer(b, np.uint8, n * 3, o + j * n * 3).reshape(-1, 3).astype(float) for j in (0, 1)]; M = np.frombuffer(b, np.uint8, n * 3, o + 6 * n).reshape(-1, 3)
    fr = np.flatnonzero((M[:, 0] & 128) == 0); _, g = np.unique(np.round(P[fr] * 5).astype(np.int64), axis=0, return_inverse=True); g = g.ravel(); z = np.bincount(g)
    # Stelle am Rand zum fein gerechneten Boden: Wert aus dem Lichtbild nehmen, sonst zeigt der Übergang bei 125 m eine Kante
    na = np.flatnonzero((M[:, 0] & 128) > 0); G = np.stack([np.bincount(g, P[fr, c]) / z for c in (0, 1)], 1); dn, w = cKDTree(P[na, :2]).query(G); rand = dn < 4.; e1, e0 = E[0][na[w]].astype(int), E[1][na[w]].astype(int); uv = np.stack([e1[:, 0] * 256 + e1[:, 1], e1[:, 2] * 256 + e0[:, 0]], 1) / 65535; B = [cv2.blur((cv2.imdecode(np.frombuffer(base64.b64decode(l), np.uint8), 1)[..., ::-1] / 255.) ** 2, (3, 3)) for l in k['l']]
    for j in (0, 1):
        L = (E[j][fr] / 255) ** 2; m = np.stack([np.bincount(g, L[:, c]) / z for c in range(3)], 1); H_, B_ = B[j].shape[:2]; m[rand] = B[j][np.clip((uv[rand, 1] * H_).astype(int), 0, H_ - 1), np.clip((uv[rand, 0] * B_).astype(int), 0, B_ - 1)]; m = np.clip(m[g], 0, 1); q = E[j].astype(np.uint8); q[fr] = np.round(np.sqrt(m) * 255).astype(np.uint8); b[o + j * n * 3:o + (j + 1) * n * 3] = q.tobytes()
    lp = os.path.join(R, 'lichtplan', name + '.py'); sys.path.insert(0, R); H = getattr(importlib.machinery.SourceFileLoader('lp', lp).load_module(), 'HOEFE', None) if 'HOEFE' in open(lp, encoding='utf8').read() else None
    if H: c, s = math.cos(h['phi']), math.sin(h['phi']); h['glanz'] = [[round(x * c - y * s, 2), round(-(x * s + y * c), 2), z, *q] for x, y, z, *q in H]       # eigene Lichthöfe aus dem Lichtplan
    k['b'] = base64.b64encode(gzip.compress(bytes(b), 9)).decode(); json.dump(k, open(f, 'w'), separators=(',', ':')); print(name, 'Boden geglättet:', len(fr), 'Ecken,', len(z), 'Stellen')

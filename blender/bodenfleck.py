"""Einzelne farbige Quadrate im fernen Boden großer Gebäude entfernen (ein verrauschter Lichtwert an einer von mehreren Ecken derselben Stelle): jede Stelle bekommt den Median ihrer Ecken und, wenn sie dann noch deutlich aus der Umgebung fällt, den der Nachbarstellen.
Aufruf nach koerper.py und bodenglatt.py: python3 blender/bodenfleck.py <name> …   Betrifft nur Boden weiter als 120 m vom Mittelpunkt, das Gebäude bleibt unberührt."""
import sys, os, json, gzip, base64, numpy as np
from scipy.spatial import cKDTree
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web/pakete')
for name in sys.argv[1:]:
    f = f'{W}/k_{name}.json'; j = json.load(open(f)); h = j['kopf']; b = bytearray(gzip.decompress(base64.b64decode(j['b']))); u = h['um']; n, i = u['n'], u['i']; a = len(b) - n * 22 - i * 4
    P = np.frombuffer(b, np.uint16, n * 3, a).reshape(-1, 3) / 65535 * u['sk'] + u['lo']; M = np.frombuffer(b, np.uint8, n * 3, a + n * 19).reshape(-1, 3)[:, 0]; fr = np.flatnonzero(((M & 128) == 0) & (np.hypot(P[:, 0], P[:, 1]) > 120)); neu = 0
    _, g = np.unique(np.round(P[fr, :2]).astype(int), axis=0, return_inverse=True); g = g.ravel(); X = np.stack([np.bincount(g, P[fr, c]) / np.bincount(g) for c in (0, 1)], 1); T = cKDTree(X).query(X, k=min(9, len(X)))[1]
    for k in (0, 1):
        o = a + n * (13 + 3 * k); R = np.frombuffer(b, np.uint8, n * 3, o).reshape(-1, 3).copy(); m = np.stack([[np.median(R[fr[g == q], c]) for c in range(3)] for q in range(len(X))]); s = np.median(m[T], 1); weg = np.abs(m - s).max(1) > 12; m[weg] = s[weg]; alt = R[fr].copy(); R[fr] = np.round(m[g]).astype(np.uint8); neu += int((np.abs(alt.astype(int) - R[fr]).max(1) > 6).sum()); b[o:o + n * 3] = R.tobytes()
    j['b'] = base64.b64encode(gzip.compress(bytes(b), 9)).decode(); json.dump(j, open(f, 'w'), separators=(',', ':')); print(name, 'Stellen', len(X), 'geänderte Ecken', neu)

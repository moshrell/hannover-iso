"""Ferner Boden (ab 125 m, 12-m-Felder, Licht je Eckpunkt) zeigt im gebackenen Paket Kacheln: jede Ecke hat vier verschiedene Werte. Hier bekommen Ecken an derselben Stelle denselben Mittelwert, die Lichtkreise laufen weich aus.
Aufruf nach koerper.py: python3 blender/bodenglatt.py <name> …   (nur Umgebungsnetz, das Gebäude bleibt unberührt; zweimal schadet nicht)"""
import importlib.machinery, math, sys, os, json, gzip, base64, numpy as np, cv2
from scipy.spatial import cKDTree; import shapely, shapely.ops
R = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get('WEB_AUS') or os.path.join(R, 'web')
def umlegen(h, b):       # Bodenstücke aus dem Gebäudenetz ('rf' auf 2 cm Höhe, z. B. Beton unter den Masten) ins Bodennetz: nur das verschwindet am Rand im Dunkeln, im Gebäudenetz bliebe eine harte Kante stehen
    W_ = ((np.uint16, 3), (np.int8, 3), (np.float16, 2), (np.uint8, 3), (np.uint8, 3), (np.uint8, 3)); o = 0; T = []
    for k in (h, h['um']):
        A = []
        for t, c in W_: A.append(np.frombuffer(b, t, k['n'] * c, o).reshape(-1, c)); o += k['n'] * c * np.dtype(t).itemsize
        A.append(np.frombuffer(b, np.uint32, k['i'], o).reshape(-1, 3)); o += k['i'] * 4; T.append(A)
    H, U = T; um = h['um']; P = H[0] / 65535 * h['sk'] + h['lo']; rf = next((i for i, m in enumerate(h['mats']) if m[0] == 'rf'), -1); ja = (abs(P[:, 2] - .02) < .012) & (H[1][:, 2] > 120) & ((H[5][:, 0] & 127) == rf); J = ja[H[6]].all(1)
    if not J.any() or 'lod' in h: return b
    # Rand 30 cm nach außen: der Boden daneben hat dort im Lichtbild einen dunklen Strich (halb verdeckte Bildpunkte)
    Q0 = shapely.unary_union(shapely.polygons(P[H[6][J]][:, :, :2])).buffer(.02).buffer(-.02); v = np.unique(H[6][J]); pt = shapely.points(P[v][:, :2]); rd = shapely.distance(pt, Q0.boundary) < .06; GR = Q0.buffer(.3, join_style=2).boundary; P[v[rd], :2] = [shapely.ops.nearest_points(GR, q_)[0].coords[0] for q_ in pt[rd]]
    neu = np.zeros(h['n'], np.int64); neu[v] = np.arange(len(v)) + um['n']; q = np.clip(np.round((P[v] - um['lo']) / um['sk'] * 65535), 0, 65535).astype(np.uint16); U = [np.concatenate([a, q if i == 0 else H[i][v]]) for i, a in enumerate(U[:6])] + [np.concatenate([U[6], neu[H[6][J]].astype(np.uint32)])]
    # derselbe Belag wie ringsum, und der grobe Boden darunter kommt weg (sonst liegen zwei gleiche Flächen 4 cm übereinander)
    bod = np.bincount(T[1][5][:, 0] & 127).argmax(); U[5] = U[5].copy(); s = U[5][um['n']:, 0]; U[5][um['n']:, 0] = (s & 128) | bod; Q = shapely.unary_union(shapely.polygons(P[H[6][J]][:, :, :2])).buffer(.05); A = U[0][:, :2] / 65535 * um['sk'] + um['lo'][:2]; alt = np.arange(len(U[6])) < len(T[1][6]); D = np.zeros(len(U[6]), bool); D[alt] = shapely.covers(Q, shapely.polygons(A[U[6][alt]])); U[6] = U[6][~D]
    I = H[6][~J]; w = np.unique(I); neu[w] = np.arange(len(w)); H = [a[w] for a in H[:6]] + [neu[I].astype(np.uint32)]
    for k, A in ((h, H), (um, U)): k['n'], k['i'] = len(A[0]), A[6].size
    print('  zum Boden gelegt:', int(J.sum()), 'Dreiecke'); return bytearray(b''.join(a.tobytes() for A in (H, U) for a in A))
for name in sys.argv[1:]:
    f = f'{W}/pakete/k_{name}.json'; k = json.load(open(f)); h = k['kopf']; um = h['um']; b = umlegen(h, bytearray(gzip.decompress(base64.b64decode(k['b'])))); n, i = um['n'], um['i']; a = len(b) - n * 22 - i * 4
    P = np.frombuffer(b, np.uint16, n * 3, a).reshape(-1, 3).astype(float) / 65535 * um['sk'] + um['lo']; o = a + n * 13; E = [np.frombuffer(b, np.uint8, n * 3, o + j * n * 3).reshape(-1, 3).astype(float) for j in (0, 1)]; M = np.frombuffer(b, np.uint8, n * 3, o + 6 * n).reshape(-1, 3)
    fr = np.flatnonzero((M[:, 0] & 128) == 0); _, g = np.unique(np.round(P[fr] * 5).astype(np.int64), axis=0, return_inverse=True); g = g.ravel(); z = np.bincount(g)
    # Stelle am Rand zum fein gerechneten Boden: Wert aus dem Lichtbild nehmen, sonst zeigt der Übergang bei 125 m eine Kante
    na = np.flatnonzero((M[:, 0] & 128) > 0); G = np.stack([np.bincount(g, P[fr, c]) / z for c in (0, 1)], 1); dn, w = cKDTree(P[na, :2]).query(G); rand = dn < 4.; e1, e0 = E[0][na[w]].astype(int), E[1][na[w]].astype(int); uv = np.stack([e1[:, 0] * 256 + e1[:, 1], e1[:, 2] * 256 + e0[:, 0]], 1) / 65535; B = [cv2.blur((cv2.imdecode(np.frombuffer(base64.b64decode(l), np.uint8), 1)[..., ::-1] / 255.) ** 2, (3, 3)) for l in k['l']]
    for j in (0, 1):
        L = (E[j][fr] / 255) ** 2; m = np.stack([np.bincount(g, L[:, c]) / z for c in range(3)], 1); H_, B_ = B[j].shape[:2]; m[rand] = B[j][np.clip((uv[rand, 1] * H_).astype(int), 0, H_ - 1), np.clip((uv[rand, 0] * B_).astype(int), 0, B_ - 1)]; dk = m.max(1) < 2e-4; d_, w_ = cKDTree(G[~dk]).query(G[dk], k=4) if dk.any() and not dk.all() else (0, 0); m[dk] = (m[~dk][w_] / (d_ + .1)[..., None]).sum(1) / (1 / (d_ + .1)).sum(1)[:, None] if dk.any() and not dk.all() else m[dk]; m = np.clip(m[g], 0, 1)       # Ecken unter einem aufgelegten Bodenstück sind schwarz und zögen einen dunklen Saum nach außen: Wert der Nachbarn; q = E[j].astype(np.uint8); q[fr] = np.round(np.sqrt(m) * 255).astype(np.uint8); b[o + j * n * 3:o + (j + 1) * n * 3] = q.tobytes()
    lp = os.path.join(R, 'lichtplan', name + '.py'); sys.path.insert(0, R); H = getattr(importlib.machinery.SourceFileLoader('lp', lp).load_module(), 'HOEFE', None) if 'HOEFE' in open(lp, encoding='utf8').read() else None
    if H: c, s = math.cos(h['phi']), math.sin(h['phi']); h['glanz'] = [[round(x * c - y * s, 2), round(-(x * s + y * c), 2), z, *q] for x, y, z, *q in H]       # eigene Lichthöfe aus dem Lichtplan
    k['b'] = base64.b64encode(gzip.compress(bytes(b), 9)).decode(); json.dump(k, open(f, 'w'), separators=(',', ':')); print(name, 'Boden geglättet:', len(fr), 'Ecken,', len(z), 'Stellen')

"""Dichtheitsprüfung der 3D-Körper: Strahlen von allen Seiten; wo ein getroffener Punkt kaum Himmel sieht, schaut man durch einen Spalt ins Innere.
Aufruf: python3 blender/dicht.py <name,name|alle> [Raster m, 0.12]   → Liste der Stellen (Ort im Modell-System von modelle/*.py, Blickrichtung, Größe)"""
import sys, os, json, gzip, base64, math, glob; import numpy as np
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
WEB = os.path.join(os.environ.get('WEB_AUS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web'), 'pakete')
def lade(n):
    d = json.load(open(f'{WEB}/k_{n}.json')); k = d['kopf']; b = gzip.decompress(base64.b64decode(d['b'])); N, I = k['n'], k['i']; P = np.frombuffer(b, np.uint16, N * 3).reshape(-1, 3) / 65535. * k['sk'] + k['lo']; o = N * 6 + N * 3 + N * 4 + N * 3 + N * 3
    M = np.frombuffer(b, np.uint8, N * 3, o).reshape(-1, 3)[:, 0] & 127; J = np.frombuffer(b, np.uint32, I, o + N * 3).reshape(-1, 3); return k, P.astype(np.float32), J, M
def pruefe(n, h=.12):
    k, P, J, M = lade(n); T = P[J]; S = rs.EmbreeScene(); TriangleMesh(S, T); nam = [m[0] for m in k['mats']]; bo = (nam + ['boden']).index('boden'); H = k['h']; c = (P[M != bo].min(0) + P[M != bo].max(0)) / 2; R = float(np.linalg.norm(P[M != bo].max(0) - P[M != bo].min(0)) / 2) + 1; h = max(h, R / 420)
    rng = np.random.default_rng(1); phi = k['phi']; A = []
    kn = rng.normal(size=(96, 3)).astype(np.float32); kn /= np.linalg.norm(kn, axis=1, keepdims=True)
    for el in (4, 22, 45):
        for j in range(16 if el < 45 else 8):
            az = (j + .37) * 2 * math.pi / (16 if el < 45 else 8); e = math.radians(el); d = -np.array([math.cos(az) * math.cos(e), math.sin(az) * math.cos(e), math.sin(e)]); u = np.cross(d, [0, 0, 1.]); u /= np.linalg.norm(u); v = np.cross(u, d)
            g = np.arange(-R, R, h); X, Y = np.meshgrid(g, g); O = (c - d * R * 2 + X[..., None] * u + Y[..., None] * v).reshape(-1, 3).astype(np.float32); O = O + (rng.random((len(O), 1)) - .5).astype(np.float32) * h * u.astype(np.float32)
            Dn = np.tile(d.astype(np.float32), (len(O), 1)); r = S.run(O, Dn, output=1); f = r['primID']; ok = np.flatnonzero(f >= 0); ok = ok[M[J[f[ok], 0]] != bo]; q = O[ok] + Dn[ok] * (r['tfar'][ok] - .03)[:, None]; ok2 = q[:, 2] > .3; q = q[ok2]; fi = f[ok][ok2]
            # Vorauswahl mit 12 Strahlen, dann 48
            nn = np.cross(T[fi, 1] - T[fi, 0], T[fi, 2] - T[fi, 0]); nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9; nn[(nn @ d) > 0] *= -1; idx = np.arange(len(q)); fr = np.zeros(len(q)); ct = 0
            for a, b in ((0, 8), (8, 32), (32, 96)):
                D = np.repeat(kn[None, a:b], len(idx), 0); s = np.sign((D * nn[idx][:, None]).sum(-1)); s[s == 0] = 1; D = (D * s[..., None]).astype(np.float32); p = np.repeat(q[idx][:, None], b - a, 1); hit = np.concatenate([S.run(p.reshape(-1, 3)[i:i + 2000000].astype(np.float32), D.reshape(-1, 3)[i:i + 2000000]) for i in range(0, len(idx) * (b - a), 2000000)]) if len(idx) else np.zeros(0)
                fr[idx] += (hit.reshape(-1, b - a) < 0).sum(1); idx = idx[fr[idx] <= 0]
            if len(idx): A.append(np.concatenate([q[idx], O[ok][ok2][idx] * 0 + d, np.full((len(idx), 1), h * h)], 1))
    if not A: print(n, 'dicht'); return []
    A = np.concatenate(A); from scipy.cluster.hierarchy import fcluster, linkage
    # Ort der Öffnung ist unbekannt, der getroffene Innenpunkt reicht zum Finden: Raster 2.5 m
    K = {}
    for a in A: K.setdefault(tuple(np.round(a[:3] / 2.5).astype(int)), []).append(a)
    out = []; co, si = math.cos(-phi), math.sin(-phi)      # zurück ins Modell-System (x längs, y quer; Paket hat y gespiegelt)
    for L in K.values():
        L = np.array(L); m = np.median(L[:, :3], 0); w = L[:, 6].sum(); x, y = m[0], -m[1]; dd = L[:, 3:6]; j = int(np.argmax([(dd @ e).sum() for e in dd[:: max(1, len(dd) // 20)]])) * max(1, len(dd) // 20); e = dd[j]; out.append((w, round(x * co - y * si, 1), round(x * si + y * co, 1), round(m[2], 1), len({tuple(np.round(q, 2)) for q in dd}), [round(float(t), 1) for t in m], round(math.degrees(math.atan2(-e[1], -e[0]))), round(math.degrees(math.asin(-e[2])))))
    out.sort(key=lambda t: -t[0]); print(f'{n}: Fläche {sum(o[0] for o in out):.2f} m², Stellen {len(out)}'); [print('   %.2f m²  x %.1f y %.1f z %.1f  Blicke %d  Paket %s  von az %d el %d' % o) for o in out[:int(os.environ.get('N', 14))]]; return out
if __name__ == '__main__':
    L = sorted(os.path.basename(f)[2:-5] for f in glob.glob(WEB + '/k_*.json')) if sys.argv[1] == 'alle' else sys.argv[1].split(',')
    for n in L: pruefe(n, float(sys.argv[2]) if len(sys.argv) > 2 else .12); sys.stdout.flush()

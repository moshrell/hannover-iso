"""Raum, in den die Kamera der Karte nicht darf (Mauern und alles, was man von außen nicht erreicht): grobes Raster je Gebäude, liegt als Bitfeld im Kopf des Pakets (kopf.sperre).
Aufruf: python3 blender/sperre.py <name,name|alle>     (koerper.py ruft es am Ende selbst auf)"""
import sys, os, json, gzip, base64, glob; import numpy as np; from scipy import ndimage as nd
WEB = os.path.join(os.environ.get('WEB_AUS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'web'), 'pakete')
def feld(k, P, J, M):
    bo = ([m[0] for m in k['mats']] + ['boden']).index('boden'); T = P[J[(M[J[:, 0]] & 127) != bo]]; T = T[T[:, :, 2].max(1) > 1.];      # flache Plätze und Stufen sperren nicht
    lo = P[M != bo].min(0); hi = P[M != bo].max(0); lo[2] = 0; c = max(.5, float((hi - lo).max()) / 280); zu = max(1, round(1.5 / c)); r = zu + 3; lo = lo - r * c; n = np.ceil((hi - lo) / c).astype(int) + r + 1; V = np.zeros(n, bool)
    e = np.maximum(np.linalg.norm(T[:, 1] - T[:, 0], axis=1), np.linalg.norm(T[:, 2] - T[:, 0], axis=1)); st = np.maximum(1, np.ceil(e / (c * .5))).astype(int)
    for s in np.unique(st):          # Dreiecke fein abtasten
        t = T[st == s]; u, v = np.meshgrid(np.arange(s + 1) / s, np.arange(s + 1) / s); g = u + v <= 1 + 1e-9; u, v = u[g], v[g]
        for i in range(0, len(t), 20000):
            q = t[i:i + 20000]; p = (q[:, None, 0] + (q[:, 1] - q[:, 0])[:, None] * u[None, :, None] + (q[:, 2] - q[:, 0])[:, None] * v[None, :, None]).reshape(-1, 3); I = np.clip(((p - lo) / c).astype(int), 0, n - 1); V[I[:, 0], I[:, 1], I[:, 2]] = True
    # Öffnungen unter etwa 3 m gelten als zu; rundum bleibt mindestens eine Zelle Abstand zur Mauer (sonst schneidet der Bildrand sie an)
    k3 = np.ones((3, 3, 3), bool); D = nd.binary_dilation(V, k3, iterations=zu); L, _ = nd.label(~D); aussen = nd.binary_dilation(L == L[0, 0, -1], k3, iterations=zu); Z = ~aussen | nd.binary_dilation(V, k3)
    return lo, c, n, Z
def schreibe(n):
    from dicht import lade
    k, P, J, M = lade(n); lo, c, d, Z = feld(k, P, J, M); f = f'{WEB}/k_{n}.json'; D = json.load(open(f)); D['kopf']['sperre'] = {'lo': [round(float(x), 2) for x in lo], 'c': round(c, 4), 'n': [int(x) for x in d], 'b': base64.b64encode(gzip.compress(np.packbits(Z.ravel(), bitorder='little').tobytes(), 9)).decode()}; json.dump(D, open(f + '.t', 'w'), separators=(',', ':')); os.replace(f + '.t', f)
    print('Sperre', n, [int(x) for x in d], 'Zelle %.2f m' % c, 'zu %.0f %%' % (Z.mean() * 100), len(D['kopf']['sperre']['b']) // 1024, 'KB')
if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    for n in (sorted(os.path.basename(f)[2:-5] for f in glob.glob(WEB + '/k_*.json')) if sys.argv[1] == 'alle' else sys.argv[1].split(',')): schreibe(n)

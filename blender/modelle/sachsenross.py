# Sachsenross vor dem Welfenschloss (1876, Friedrich Wilhelm Wolff, gestorben 1887): steigendes Bronzepferd mit grüner Patina auf hohem Steinsockel
# Netz aus sachsenross_plastik.py. Höhen aus den Rundumfotos 2021-01-01_150353/150620 geschätzt (Kamera in Höhe des Sockels): Sockel 3 m, Pferd 3,6 m; nur angesehen
from modell import *
BLICK = -2.25
S, D, P = 'sg', 'hex:8a8274', 'hex:5f9c86'
def bau(B):
    def block(prof, L, W, mat):       # Rechteckprofil [(z, Überstand)…]; L, W = halbe Länge und Breite
        for (z0, e0), (z1, e1) in zip(prof, prof[1:]):
            A, C = [[(-L - e, W + e, z), (L + e, W + e, z), (L + e, -W - e, z), (-L - e, -W - e, z)] for z, e in ((z0, e0), (z1, e1))]
            for i in range(4): B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], mat)
        z, e = prof[-1]; B.f([(-L - e, W + e, z), (L + e, W + e, z), (L + e, -W - e, z), (-L - e, -W - e, z)], mat)
    block([(0, 0), (.2, 0)], 3.35, 2.95, D); block([(.2, 0), (.4, 0)], 2.65, 2.25, D)
    block([(.4, .22), (.86, .22), (.9, .17), (.98, .13), (1.02, .06), (1.1, .03), (1.12, 0), (2.92, -.05), (2.95, .0), (3.02, .03), (3.08, .13), (3.14, .2), (3.27, .22), (3.3, .19)], 1.45, 1.02, S)
    block([(3.3, 0), (3.36, 0), (3.38, -.03), (3.45, -.03), (3.47, -.06), (3.5, -.06)], 1.32, .78, P)
    r = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sachsenross.npz')); k = '0' if B.karte else ''; V = r['v' + k] - [.22, 0, 0]
    B.net.grid([tuple(B.T((p[0], -p[1], 3.5 + p[2]))) for p in V], [tuple(int(i) for i in t) for t in r['f' + k]], P, [(float(p[0]), float(p[2])) for p in V], 0, True)

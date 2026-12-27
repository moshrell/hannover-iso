"""Schmale waagerechte Ringe (Oberkanten von Brüstungen, Bändern, Attiken) aus der Lichtkarte halten: jeder Ring belegt dort das Rechteck um den ganzen Bau, bei weitläufigen Anlagen wird das Bild höher als 4096 Punkte und öffnet sich auf dem Handy nicht.
umfaerben(B, {'be': 'stamm', …}): solche Flächen bekommen im Betrachter ein Material, das die Lichtkarte auslässt (NICHT in lichtkarte.py), Licht je Eckpunkt; die Farbe setzt FARBE im Lichtplan. Auf der Karte bleibt das alte Material. Aufruf am Ende von bau(B)."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def umfaerben(B, paare, pmin=700, voll=.4, mm=.2):
    N = B.net
    if B.karte: return 0
    A = np.array(N.v, float); nam = {i: n for n, i in N.mats.items()}; G = {}; zahl = 0; neu = {}
    for i, (f, m) in enumerate(zip(N.f, N.m)):
        if nam[m] not in paare: continue
        q = A[list(f)]
        if np.ptp(q[:, 2]) < .02: G.setdefault((m, round(float(q[0, 2]) / .03)), []).append(i)
    for (m, _), L in G.items():
        E = np.concatenate([np.round(A[list(N.f[i])][:, :2] * 50) for i in L]).astype(np.int64); w = np.repeat(np.arange(len(L)), [len(N.f[i]) for i in L]); _, e = np.unique(E, axis=0, return_inverse=True); e = e.ravel(); n = len(L)
        _, lab = connected_components(coo_matrix((np.ones(len(w)), (w, n + e)), shape=(n + e.max() + 1,) * 2), directed=False)
        for k in np.unique(lab[:n]):
            J = [L[i] for i in np.flatnonzero(lab[:n] == k)]; P = np.concatenate([A[list(N.f[i])][:, :2] for i in J]); r = np.ptp(P, 0) / mm; fl = 0.
            for i in J: q = A[list(N.f[i])][:, :2]; x, y = q[:, 0], q[:, 1]; fl += abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))) / 2
            if r[0] * r[1] > pmin and fl / mm ** 2 < voll * r[0] * r[1]: neu.update({i: paare[nam[m]] for i in J}); zahl += len(J)
    for i, n in neu.items():
        if n not in N.mats: N.mats[n] = max(N.mats.values()) + 1
        N.m[i] = N.mats[n]
    return zahl

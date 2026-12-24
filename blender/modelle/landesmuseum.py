# Landesmuseum (Stier, 1897–1902): Neurenaissance, vier Flügel um einen Hof; Grundriss/Höhen LGLN, Gliederung nach Luftaufnahmen
from modell import *
BLICK = -2.35
def versatz(pts, e, zu):       # Grundriss-Zug parallel nach außen (rechts der Laufrichtung Westen → Süden → Osten → Norden), Ecken auf Gehrung
    n = len(pts); r = []
    for i in range(n):
        N = []
        for a, b in ((i - 1, i), (i, i + 1)):
            if not zu and (a < 0 or b >= n): continue
            d = np.array(pts[b % n], float) - pts[a % n]; d /= np.linalg.norm(d); N.append(np.array([-d[1], d[0]]))
        m = N[0] if len(N) < 2 else (N[0] + N[1]) / (1 + N[0] @ N[1]); r.append(tuple(np.array(pts[i], float) + m * e))
    return r
def kranz(B, pts, prof, mat, zu=True, deckel=True):       # Gesims mit Gehrung: prof [(Ausladung, z)…] von unten nach oben; oben bis zur Wand geschlossen
    n = len(pts); R = [versatz(pts, e, zu) for e, z in prof]; k = n if zu else n - 1
    for (A, (_, za)), (C, (_, zb)) in zip(zip(R, prof), list(zip(R, prof))[1:]):
        for i in range(k): j = (i + 1) % n; B.f([(*A[i], za), (*A[j], za), (*C[j], zb), (*C[i], zb)], mat)
    if not zu:
        for i in (0, -1): B.f([(*r[i], z) for r, (_, z) in zip(R, prof)] + [(*pts[i], prof[-1][1])], mat)
def saeule_k(B, x, y, z0, z1, r, mat, ion=False, quer=False):       # kannelierte Säule: Plinthe, Wulst, Schaft mit 16 Kanneluren und Schwellung, Kapitell (dorisch oder ionisch mit Voluten)
    B.kasten(x - r * 1.35, y - r * 1.35, z0, r * 2.7, r * 2.7, r * .45, mat); B.dreh(x, y, [(z0 + r * .45, r * 1.3), (z0 + r * .7, r * 1.3), (z0 + r * .85, r * 1.1)], mat, 12); za, zb, n = z0 + r * .8, z1 - r * (1.05 if ion else .95), 16
    Z = [(za, 1.), (za + (zb - za) * .4, .98), (zb, .84)]; R = [[(x + r * f * q * math.cos(a), y + r * f * q * math.sin(a), z) for i in range(n) for a, q in ((2 * pi * i / n, 1.), (2 * pi * (i + .3) / n, .91), (2 * pi * (i + .7) / n, .91))] for z, f in Z]
    for A, C in zip(R, R[1:]):
        for i in range(3 * n): j = (i + 1) % (3 * n); B.f([A[i], A[j], C[j], C[i]], mat)
    B.dreh(x, y, [(zb - .02, r * .86), (zb + r * .15, r * .92), (zb + r * .2, r * .86), (zb + r * .5, r * (1.05 if ion else 1.3)), (z1 - r * .3, r * (1.05 if ion else 1.36))], mat, 12); B.kasten(x - r * 1.4, y - r * 1.4, z1 - r * .34, r * 2.8, r * 2.8, r * .36, mat)
    if ion:
        for k in (-1, 1): c = (0, k * r * 1.12) if quer else (k * r * 1.12, 0); e = (r * 1.1, 0) if quer else (0, r * 1.1); B.stab((x + c[0] - e[0], y + c[1] - e[1], z1 - r * .72), (x + c[0] + e[0], y + c[1] + e[1], z1 - r * .72), r * .38, mat, 10); [B.f([(x + c[0] + v * e[0] + (0 if quer else r * .38 * math.cos(a)), y + c[1] + v * e[1] + (r * .38 * math.cos(a) if quer else 0), z1 - r * .72 + r * .38 * math.sin(a)) for a in np.linspace(0, 2 * pi, 11)[:-1]], mat) for v in (-1, 1)]
def bogenloch(c, r, z0, zs, n=14): return [(c - r, z0)] + [(c - r * math.cos(a), zs + r * math.sin(a)) for a in np.linspace(0, pi, n + 1)] + [(c + r, z0)]
def vase(B, x, y, z, h, mat): B.dreh(x, y, [(z, h * .2), (z + h * .08, h * .2), (z + h * .14, h * .09), (z + h * .28, h * .08), (z + h * .38, h * .2), (z + h * .55, h * .36), (z + h * .78, h * .37), (z + h * .84, h * .33), (z + h * .92, h * .42), (z + h, h * .44), (z + h, h * .34), (z + h * .85, .02)], mat, 14)
def kern(B, x0, x1, y0, y1, z0, z1):       # lichtdichter Kern hinter den Fenstern: sonst leuchten ihre Rückseiten die Wände von innen an und das Einbrennen hält die Innenseite für außen (dunkle Felder)
    Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; B.net.face([B.T(p) for p in ((*a, z0), (*b, z0), (*b, z1), (*a, z1))], 'dark')
    for z in (z0, z1): B.net.face([B.T((*p, z)) for p in Q], 'dark')
def bau(B):
    D, H, S, K, R = 'sg', 'st', 'sl', 'cu', 'gru'
    zt = 17.8
    def att(pts, z, ab=5.2, zu=False, v=True, tief=-.45):      # Hauptgesims und gemauerte Attika mit Pfosten und Vasen
        kranz(B, pts, [(0, z - 1.05), (.2, z - 1.), (.2, z - .78), (.55, z - .5), (.55, z - .2), (.7, z - .1), (.7, z + .05), (tief, z + .16)], H, zu)
        kranz(B, pts, [(-.02, z + .05), (-.02, z + .25), (-.1, z + .3), (-.1, z + .85), (.02, z + .92), (.02, z + 1.08), (-.45, z + 1.08), (-.45, z + .05)], H, zu); q = pts + (pts[:1] if zu else [])
        for a, b in zip(q, q[1:]):
            L = math.dist(a, b); u = (np.array(b) - a) / L; m = np.array([-u[1], u[0]]); n = max(1, round(L / ab))
            for i in range(n + 1): p = np.array(a) + u * min(max(L * i / n, .36), L - .36) - m * .22; B.kasten(p[0] - .35, p[1] - .35, z, .7, .7, 1.25, H); B.kasten(p[0] - .42, p[1] - .42, z + 1.2, .84, .84, .14, H); vase(B, p[0], p[1], z + 1.32, 1.05, 'dh') if v else 0
    def front(n, rand=1.2, gross=False, z1=17.6, stuck=True):
        def f(L):
            e = (L - 2 * rand) / n; t = [ges(.9)] + fugen((1.8, 2.7, 3.6), L, [(rand + e * (i + .5), min(2.2, e * .52) * .8 + .55) for i in range(n)]) + [ges(5.5), ges(6.1), ges(12.7), ges(z1 - 1.2)]
            for i in range(n):
                u = rand + e * (i + .5); w = min(2.2, e * .52); t += fen(u, 1.6, w * .8, 2.6, 's', 3, 3, R) + bogen(u, 1.6, w * .8, 2.6, .25, 's') + [*fen(u, 6.9, w, 3.4, 'r', 3, 3, R), *fen(u, 10.4, w, w / 2, 'b', 4, 1, R), *bogen(u, 6.9, w, 3.5 + w / 2, .25), *auf(u, 10.35 + w / 2 + .1, .4, .8, H), *fen(u, 13.5, w * .82, 1.9, 'r', 3, 2, R)]
                if stuck: t += pil(u - e / 2, 6.1, 12.6, .55, H) + auf(u - e / 2, 13., .6, 3.2, H) + (pil(u + e / 2, 6.1, 12.6, .55, H) + auf(u + e / 2, 13., .6, 3.2, H) if i == n - 1 else [])
            return t
        return f
    def bild(u, w=2.9, r_=0):       # Bogenfenster mit Schlussstein und Kartusche, darüber Relief (Zementguss) oder Medaillon
        s = 2.1; q = [*fen(u, 5.7, s, 2.95, 'r', 3, 3, R), *fen(u, 8.65, s, s / 2, 'b', 3, 1, R), *bogen(u, 5.7, s, 4., .22), *bogen(u, 5.7, s, 4., .48), *auf(u, 9.6, .55, .95, H), *auf(u, 10.55, 1.3, .3, H), *auf(u, 5.35, s + .9, .25, H)]
        return q + (auf(u, 11.7, 3., 3., H) + auf(u, 11.8, 2.8, 2.8, 'sb', 'o') + relief_(u, 12.05, 1.7, 2.35, H, H, 5)[2:] if r_ else tafel(u, 11.75, w, 2.75, H, H, int(u * 3)))
    def tafel(*a): q = relief_(*a); q[0] = {**q[0], 'c': 'sb'}; return q      # Figurenfries vor dunklerem Grund
    def sockel(L, us, z=4.2): return [ges(.9), *fugen((1.65, 2.4, 3.15, 3.9), L, [(u, 2.6) for u in us])] + [q for u in us for q in fen(u, 1.45, 2.1, 2.2, 'r', 3, 2, R)]
    def stuetze(x, y, z0=4.2):       # Postament mit ionischer Säule
        B.kasten(x - .62, y - .55, z0, 1.24, 1.12, 1.85, D); B.kasten(x - .7, y - .55, z0, 1.4, 1.2, .3, H); B.kasten(x - .7, y - .55, z0 + 1.7, 1.4, 1.2, .2, H); saeule_k(B, x, y, z0 + 1.88, 15., .44, H, True)
    def pilaster(x, y, z0, z1, w=.9, d=.3): B.kasten(x - w / 2, y - .1, z0, w, d + .1, z1 - z0, D); B.kasten(x - w * .6, y - .1, z0, w * 1.2, d + .2, .4, H); B.kasten(x - w * .6, y - .1, z1 - .55, w * 1.2, d + .2, .55, H)
    X0, X1, Y0, Y1 = -41.6, 40.6, -30.8, 31.4; hx0, hx1, hy0, hy1 = -23.4, 22., -13.4, 13.4
    # Außenwände der Flügel (zurückliegend zwischen den Pavillons)
    d = 1.2; F = [((-32., Y1 - d), (-11.2, Y1 - d), 5), ((9.8, Y1 - d), (31.6, Y1 - d), 5), ((X1 - d, 13.), (X1 - d, -13.4), 6), ((31.6, Y0 + d), (8.6, Y0 + d), 5), ((-8.8, Y0 + d), (-32., Y0 + d), 5), ((X0 + d, -13.4), (X0 + d, 13.), 6)]
    for j, (a, b, n) in enumerate(F):
        L = math.dist(a, b)
        if j > 1: B.wand(a, b, 0, zt, D, [front(n)]); att([a, b], zt); continue
        e = (L - 1.8) / n; us = [.9 + e * (i + .5) for i in range(n)]; y = a[1]; yb = y + 1.; ab = [(a[0] - .1, yb), (b[0] + .1, yb)]       # Südflügel: Sockelgeschoss tritt vor, darauf Postamente und Säulen
        B.wand(*ab, 0, 4.2, D, [lambda l: sockel(l, [u + .1 for u in us])]); kranz(B, ab, [(0, 3.95), (.16, 4.), (.16, 4.2), (-1.05, 4.3)], H, False); B.wand(a, b, 4.1, zt, D, [ges(11.2), ges(14.85), *[q for u in us for q in bild(u, e * .62)]])
        for i in range(n + 1): stuetze(a[0] + .9 + e * i, y + .5) if 0 < i < n else pilaster(a[0] + (.75 if i == 0 else L - .75), y, 4.2, 15.)
        kranz(B, [a, b], [(0, 14.95), (.95, 14.95), (.95, 15.4), (1.02, 15.45), (1.02, 15.62), (.95, 15.66), (.95, zt - .9)], H, False); att([(a[0], y + .95), (b[0], y + .95)], zt, tief=-1.05)
    # Hofwände
    hof = [((hx0, hy1), (hx0, hy0), 6), ((hx0, hy0), (hx1, hy0), 8), ((hx1, hy0), (hx1, hy1), 6), ((hx1, hy1), (hx0, hy1), 8)]
    for a, b, n in hof: B.wand(a, b, 0, zt, 'pls', [front(n, stuck=False)]); kranz(B, [a, b], [(0, zt - .6), (.12, zt - .55), (.3, zt - .2), (.3, zt + .15), (-.4, zt + .2)], H, False)
    G = sg.box(X0 + d, Y0 + d, X1 - d, Y1 - d).difference(sg.box(hx0, hy0, hx1, hy1)); [B.f([(*V[i], zt) for i in t], 'ter') for V, T, _ in felder(G) for t in T]; B.f([(hx0, hy0, .1), (hx1, hy0, .1), (hx1, hy1, .1), (hx0, hy1, .1)], 'pave')
    # Oberlichtdächer: weiß gestrichene Glassättel
    def ober(x0, x1, y0, y1, laengs):
        z0, z1, z2 = zt, 19., 21.2; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; B.zug(E, z0, z1, 'pls'); m = (y0 + y1) / 2 if laengs else (x0 + x1) / 2; A, C = ((x0, m, z2), (x1, m, z2)) if laengs else ((m, y0, z2), (m, y1, z2)); X = lambda a, b, z: (a, b, z) if laengs else (b, a, z); a0, a1, b0, b1 = (x0, x1, y0, y1) if laengs else (y0, y1, x0, x1)
        for s, b in ((1, b1 + .3), (-1, b0 - .3)):
            B.f([X(a0, b, z1 - .02), X(a1, b, z1 - .02), X(a1, b - s * .5, z1 - .02), X(a0, b - s * .5, z1 - .02)], 'zugd'); B.leiste([X(a0, b, z1 + .02), X(a1, b, z1 + .02)], .14, .06, 'zugd', X(0, s, 0))
            B.f([X(a0, b, z1), X(a1, b, z1), X(a1, m, z2), X(a0, m, z2)], 'mil', .5); n = int((a1 - a0) / 1.5); [B.leiste([X(a0 + (a1 - a0) * i / n, b, z1 + .02), X(a0 + (a1 - a0) * i / n, m, z2 + .02)], .1, .07, 'zugd', X(0, s * .4, 1)) for i in range(n + 1)]
        for a in (a0, a1): B.f([X(a, b0 - .3, z1), X(a, b1 + .3, z1), X(a, m, z2)], 'pls'); B.f([X(a, b0 - .3, z1), X(a, m, z2), X(a, b1 + .3, z1)], 'pls')
        B.leiste([A, C], .4, .15, 'blei')
    ober(-32., -11.4, 20.2, 28.8, True); ober(10., 31.6, 20.2, 28.8, True); ober(-32., -8.8, -23., -14., True); ober(8.6, 31.6, -23., -14., True); ober(-33., -24., -13.4, 13.4, False); ober(22.6, 31., -13.4, 13.4, False)
    # ---- Eckpavillons ----
    zp = 20.6
    for x0, x1 in ((X0, -31.8), (31.4, X1)):
        for y0, y1 in ((12.8, Y1), (Y0, -13.2)):
            E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; sued = y1 > 0
            B.zug(E, 0, zp, D, lambda i, L: [*([ges(11.2), *bild(L / 2, r_=1)] if i == 0 and sued else front(2 if L < 12 else 4, 1.3, True, 17.6)(L)), *[auf(v, 0, .9, zp - .4, H) for v in (.45, L - .45)], *fen(L / 2, 18., 1.9, 1.9, 'r', 3, 2, R), *bogen(L / 2, 18., 1.9, 1.9, .2, 'r')])
            kranz(B, E, [(0, 16.7), (.18, 16.75), (.18, 16.95), (.5, 17.2), (.5, 17.45), (0, 17.6)], H); kranz(B, E, [(0, zp - .75), (.28, zp - .7), (.28, zp - .1), (.7, zp + .16), (.7, zp + .4), (-1.2, zp + .42)], H)
            if sued:       # Säulenstellung vor dem Bogenfenster
                w = 3.55; yb = y1 + 1.05; P = [(cx - w, y1 - .1), (cx - w, yb), (cx + w, yb), (cx + w, y1 - .1)]; B.zug(P, 0, 4.2, D, lambda i, L: sockel(L, [L / 2]) if L > 4 else [ges(.9)], False); kranz(B, P, [(0, 3.95), (.16, 4.), (.16, 4.2), (-1.05, 4.3)], H, False); B.f([(*p, 4.22) for p in P], H); [stuetze(cx + k * 2.75, y1 + .55) for k in (-1, 1)]
                B.f([(*p, 15.) for p in P], H); kranz(B, P, [(0, 15.), (0, 15.4), (.07, 15.45), (.07, 15.62), (0, 15.66), (0, 16.7), (.18, 16.75), (.18, 16.95), (.5, 17.2), (.5, 17.45), (.4, 17.6), (-1.1, 17.75)], H, False); B.f([(*p, 17.6) for p in P], H); [(B.kasten(cx + k * 2.95 - .4, y1 + .3, 17.6, .8, .8, .8, H)) for k in (-1, 1)]
            zz = zp + .4; r = [(cx, y1 - 3.6, 24.6), (cx, y0 + 3.6, 24.6)]; Q = [(*p, zz) for p in E]; B.f([Q[0], Q[1], r[0]], S); B.f([Q[1], Q[2], r[1], r[0]], S); B.f([Q[2], Q[3], r[1]], S); B.f([Q[3], Q[0], r[0], r[1]], S); B.leiste(r, .5, .2, K); [B.leiste([Q[i], r[0] if i < 2 else r[1]], .3, .12, K, (Q[i][0] - cx, Q[i][1] - cy, 6)) for i in range(4)]
            for (nx, ny), (px, py) in (((1, 0), (x1, cy)), ((-1, 0), (x0, cy)), ((0, 1), (cx, y1)), ((0, -1), (cx, y0))):       # Segmentgiebel mit Kupferkalotte
                n = np.array([nx, ny, 0.]); t = np.array([-ny, nx, 0.]); c = np.array([px, py, zz]); q = [(2.2 * math.cos(w), 2. * math.sin(w)) for w in np.linspace(0, pi, 13)]
                B.platte(c + n * .1, -t if np.cross(-t, [0, 0, 1.]) @ n > 0 else t, (0, 0, 1), sg.Polygon([(-2.2, 0)] + q[::-1]), D); B.leiste([tuple(c + n * .1 + t * a + [0, 0, b]) for a, b in q], .4, .35, H, tuple(n)); q2 = [(1.7 * math.cos(w), 1.5 * math.sin(w)) for w in np.linspace(0, pi, 11)]
                for i in range(12): a, b = q[i], q[i + 1]; B.f([tuple(c + n * .1 + t * a[0] + [0, 0, a[1]]), tuple(c + n * .1 + t * b[0] + [0, 0, b[1]]), tuple(c - n * 2.6 + [0, 0, 1.])], K); B.dreh(px + nx * .1, py + ny * .1, [(zz + .35, .05), (zz + .6, .45), (zz + 1., .55), (zz + 1.35, .4), (zz + 1.5, .05)], H, 8) if i == 0 else None
                B.dreh(px, py, [(zz + 2., .3), (zz + 2.3, .16), (zz + 2.7, .3), (zz + 3.1, .05)], H, 8)
            for p in E: B.kasten(p[0] - .5, p[1] - .5, zz, 1., 1., 1.2, H); B.dreh(*p, [(zz + 1.2, .4), (zz + 1.5, .2), (zz + 2., .45), (zz + 2.5, .35), (zz + 3.2, .06)], H, 8)
    # ---- Mittelpavillon Süd (Eingang) ----
    x0, x1, y0, y1 = -11.2, 9.8, 13., 33.; zm = 25.4; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; AX = (-5.5, 0, 5.5)
    def mit(i, L):
        m = L / 2; q = [t for z in np.arange(1.05, 21.8, .75) for u in (.63, L - .63) for t in auf(u, z, 1.2, .64, D)]
        if i == 0: return [*ges(22.4)(L), *q, *[t for k in AX for t in [*fen(m + k, 12.75, 3.1, 5.35, 'r', 4, 5, R, 'hi'), *fen(m + k, 18.1, 3.1, 1.55, 'b', 4, 1, R, 'hi'), *bogen(m + k, 12.75, 3.1, 6.9, .22), *bogen(m + k, 12.75, 3.1, 6.9, .5), *auf(m + k, 19.5, .6, 1., H), *tafel(m + k, 20.55, 4.1, 1.7, H, H, int(k) + 9)]]]
        return [ges(20.6), ges(22.4)] + ([*q, *front(3 if L < 21 else 4, 1.4)(L)] + [t for k in range(int(L / 2.6)) for t in fen(1.3 + (L - 2.6) * (k + .5) / int(L / 2.6), 20.9, 1.2, 1.3, 'r', 2, 2, R)] if i != 2 else [])
    [B.wand(E[i], E[(i + 1) % 4], 10.9 if i == 0 else 0, zm, D, [(lambda L, i=i: [q for q in mit(i, L) if i or min(b for g in q['s'] for a, b in g['p']) > 10.95])]) for i in range(4)]; [B.wand((a, y1), (b, y1), 0, 11., D, [lambda L: [ges(.9), *[q for z in np.arange(1.05, 10.2, .75) for q in auf(.63, z, 1.1, .64, D)]]]) for a, b in ((x0, cx - 9.1), (cx + 9.1, x1))]
    # vorgezogenes Quadergeschoss mit drei tiefen Rundbögen, Tür in der Mitte
    xa, xb, yv, z0 = cx - 9.2, cx + 9.2, 34.2, .9; V = [(xa, y1 - .1), (xa, yv), (xb, yv), (xb, y1 - .1)]; rr, zs = 1.7, 6.9; m = xb - cx
    B.loch(V[1], V[2], 0, [(0, 0), (2 * m, 0), (2 * m, 11.), (0, 11.)], [bogenloch(m + k, rr, z0 - .06, zs) for k in AX], 1.15, D); [B.wand(V[a], V[a + 1], 0, 11., D, [q for z in np.arange(1.05, 10., .75) for q in auf(.63, z, 1.2, .64, D)]) for a in (0, 2)]
    B.wand((xa + .1, yv - 1.1), (xb - .1, yv - 1.1), 0, 10., H, [lambda L: [t for k in AX for t in [*(fen(L / 2 + k, 1.7, 2.9, 2.1, 'r', 3, 2, R) if k else [*auf(L / 2, z0, 2.8, 3.25, 'gru'), *[q for v in (-.68, .68) for q in fen(L / 2 + v, 1.15, 1.05, 2.2, 'r', 1, 2, 'gru', 'hi') + fen(L / 2 + v, 3.5, 1.05, .5, 'r', 1, 1, 'gru', 'hi')]]), *fen(L / 2 + k, 4.6, 2.9, 2.3, 'r', 3, 3, R, 'hi'), *fen(L / 2 + k, 6.9, 2.9, 1.45, 'b', 3, 1, R, 'hi')]]])
    ln = lambda p, q, w=.11, h=.05, mat=H: B.leiste([(p[0], yv, p[1]), (q[0], yv, q[1])], w, h, mat, (0, 1, 0))
    for z in np.arange(1.65, 10.4, .75):       # Quaderfugen um die Bögen
        h = 2.55 if z < zs else math.sqrt(max(0, 2.55 ** 2 - (z - zs) ** 2)); g = [xa] + [x for k in AX for x in (cx + k - (h if z >= zs else rr), cx + k + (h if z >= zs else rr))] + [xb]; [ln((a, z), (b, z)) for a, b in zip(g[::2], g[1::2]) if b - a > .15]
    for k in AX:
        c = cx + k; pol = lambda r, w: (c - r * math.cos(w), zs + r * math.sin(w)); [B.leiste([(pol(r, w)[0], yv, pol(r, w)[1]) for w in np.linspace(0, pi, 17)], b, h, H, (0, 1, 0)) for r, b, h in ((rr + .16, .3, .12), (2.55, .16, .1))]; [ln(pol(rr + .3, w), pol(2.5, w)) for w in np.linspace(0, pi, 12)[1:-1]]
        B.prisma([(c - .42, yv - .1), (c + .42, yv - .1), (c + .42, yv + .38), (c - .42, yv + .38)], 8.5, 10.3, H, H, H); B.dreh(c, yv + .38, [(8.8, .05), (9.1, .3), (9.5, .36), (9.9, .28), (10.1, .05)], H, 8); B.kasten(c - rr, yv - 1.15, 4., 2 * rr, .3, .5, H)
    kranz(B, V, [(0, 10.45), (.12, 10.5), (.12, 10.7), (.45, 10.95), (.45, 11.2), (-1.3, 11.32)], H, False); B.f([(*p, 11.22) for p in V], H)
    ks = (-8.2, -2.75, 2.75, 8.2)
    for k in ks: B.kasten(cx + k - .72, y1 - .1, 11.2, 1.44, 1.25, 1.75, D); B.kasten(cx + k - .8, y1 - .1, 12.85, 1.6, 1.32, .22, H); saeule_k(B, cx + k, y1 + .56, 13.05, 22.45, .5, H, True)
    for a, b in zip(ks, ks[1:]): B.balustrade([(cx + a + .9, y1 + .85), (cx + b - .9, y1 + .85)], 11.25, 1.05, H, .42, False)
    # Gebälk mit Inschrift, umlaufendes Hauptgesims, Attika
    e = 9.; ye = y1 + 1.12; G_ = [(cx - e, y1 - .1), (cx - e, ye), (cx + e, ye), (cx + e, y1 - .1)]; B.f([(*p, 22.45) for p in G_], H); kranz(B, G_, [(0, 22.45), (0, 22.95), (.08, 23.), (.08, 23.15), (0, 23.2), (0, 24.4)], H, False); B.schrift((cx, ye, 23.52), (0, 1), .5, 'MUSEUM DER PROVINZ HANNOVER', 'gold', 0., 'serif', .05)
    U = [(x0, y1), (cx - e, y1), (cx - e, ye), (cx + e, ye), (cx + e, y1), (x1, y1), (x1, y0), (x0, y0)]; kranz(B, U, [(0, 24.3), (.18, 24.35), (.18, 24.55), (.6, 24.85), (.6, 25.1), (.78, 25.2), (.78, 25.42), (-1.2, 25.6)], H); B.f([(*p, 25.5) for p in E], 'rf')
    A = [(x0 + .1, y1 + .55), (x1 - .1, y1 + .55), (x1 - .1, y0 + .1), (x0 + .1, y0 + .1)]; kranz(B, A, [(0, 25.4), (0, 25.8), (-.1, 25.85), (-.1, 26.75), (.05, 26.85), (.05, 27.05), (-.5, 27.05), (-.5, 25.4)], H)
    for (ax, ay), (bx, by) in zip(A, A[1:] + A[:1]):
        L = math.dist((ax, ay), (bx, by)); u = np.array([bx - ax, by - ay]) / L; w = np.array([-u[1], u[0]])
        for t in (.12, .31, .5, .69, .88): p = np.array([ax, ay]) + u * L * t - w * .24; B.kasten(p[0] - .42, p[1] - .42, 25.45, .84, .84, 1.8, H); vase(B, p[0], p[1], 27.23, 1.1 if t in (.31, .69) else .75, 'dh')
    for px, py in A:        # Ecktürmchen
        px, py = px + (1.25 if px < cx else -1.25), py + (1.25 if py < cy else -1.25); B.kasten(px - .95, py - .95, 25.4, 1.9, 1.9, 2.5, D); B.kasten(px - 1.05, py - 1.05, 27.8, 2.1, 2.1, .22, H); B.dreh(px, py, [(28., .85), (28.2, .9), (28.4, .62), (29.5, .55), (29.7, .7), (29.9, 1.), (30.15, 1.02), (30.35, .6), (30.6, .72), (30.95, .7), (31.25, .4), (31.4, .2), (31.6, .27), (31.8, .2), (32.05, .03)], H, 12); [B.kasten(px + .78 * k - .16, py + .78 * l - .16, 28., .32, .32, 1.1, H) for k in (-1, 1) for l in (-1, 1)]
    Q = [(x0 + .9, y1 - .1), (x1 - .9, y1 - .1), (x1 - .9, y0 + .9), (x0 + .9, y0 + .9)]; B.pyramide(Q, 25.5, (cx, cy, 31.1), S, 0); B.dreh(cx, cy, [(30.7, .5), (31.3, .35), (31.6, .15), (33., .02)], K, 8)
    # Freitreppe mit Wangen und Handläufen
    B.kasten(cx - 8.4, y1 - .1, 0, 16.8, 3.4, z0, H, 'pave'); [B.kasten(cx - 8.4, 36.2, 0, 16.8, .1 + .36 * (i + 1), z0 - .15 * (i + 1), H) for i in range(5)]
    for k in (-1, 1):
        c = cx + k * 8.8; B.kasten(c - .45, yv - .1, 0, .9, 4.3, 1.05, H); B.kasten(c - .55, yv - .1, 1., 1.1, 4.4, .18, H); c = cx + k * 2.6
        B.stab((c, 36., 1.8), (c, 38., .95), .035, 'iron', 6); [B.stab((c, y, zz), (c, y, zz + .92), .03, 'iron', 6) for y, zz in ((36.05, .85), (37.95, .02))]
    # Rotunde zum Hof
    A = [(cx + 8.8 * math.cos(w), y0 - 8.6 * math.sin(w)) for w in np.linspace(0, pi, 12)]; B.zug(A, 0, 20.6, 'pls', lambda i, L: [ges(9.4), ges(16.6), ges(20.2), *fen(L / 2, 10.6, 1.6, 4.8, 'r', 3, 5, R, 'hi'), *auf(.15, 9.6, .4, 7., H), *auf(L - .15, 9.6, .4, 7., H)], False); O = [(cx + 9.4 * math.cos(w), y0 - 9.2 * math.sin(w), 20.6) for w in np.linspace(0, pi, 12)]; [B.f([O[i], O[i + 1], (cx, y0, 22.6)], 'blei') for i in range(11)]; B.leiste(O, .5, .3, H)
    A = [(cx + 11. * math.cos(w), y0 - 10.8 * math.sin(w)) for w in np.linspace(0, pi, 14)]; B.zug(A, 0, 5.6, 'dark', lambda i, L: fen(L / 2, .3, L - .15, 5., 'r', 2, 3, 'ws', 'hi'), False); I = [(cx + 8.8 * math.cos(w), y0 - 8.6 * math.sin(w), 8.6) for w in np.linspace(0, pi, 14)]; [B.f([(*A[i], 5.6), (*A[i + 1], 5.6), I[i + 1], I[i]], 'glh') for i in range(13)]; [B.leiste([(*A[i], 5.62), I[i]], .1, .1, 'ws') for i in range(14)]; B.leiste([(*p, 5.6) for p in A], .16, .12, 'ws')
    # ---- Mittelpavillon Nord ----
    x0, x1, y0, y1 = -8.8, 8.6, -33., -13.4; zn = 19.4; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    B.zug(E, 0, zn, D, lambda i, L: [*(front(3, 1.6)(L) if L < 19 else front(4, 1.4)(L)), ges(zn - .3), *[q for u in ([1., 2.2, L - 1., L - 2.2]) for q in auf(u, 6.2, .75, 10.9, H)]]); att([(x1, y0), (x0, y0)], zn, 4.4); B.zug(E, zn, zn + .5, H)
    q0 = [(*p, zn + .3) for p in E]; g = 4.; q1 = [(x0 + g, y1 - g, 23.), (x1 - g, y1 - g, 23.), (x1 - g, y0 + g, 23.), (x0 + g, y0 + g, 23.)]; [B.f([q0[i], q0[(i + 1) % 4], q1[(i + 1) % 4], q1[i]], S) for i in range(4)]; [B.f([q1[i], q1[(i + 1) % 4], (cx, cy, 25.4)], 'mil', .5) for i in range(4)]; [B.leiste([q0[i], q1[i], (cx, cy, 25.4)], .25, .12, 'blei', (q0[i][0] - cx, q0[i][1] - cy, 12)) for i in range(4)]
    # Hofanbau Ost
    B.kasten(13.6, -11., 0, 8.6, 24.6, 4.6, 'be', 'rf')
    for q in [(-10.4, 9, 13.8, 31.7, 0.3, 25), (-31, -12, 14.1, 29.5, 0.3, 17.5), (10.6, 30.8, 14.1, 29.5, 0.3, 17.5), (-31.2, -9.6, -28.9, -14.1, 0.3, 17.5), (9.4, 30.8, -28.9, -14.1, 0.3, 17.5), (22.7, 38.7, -12.6, 12.2, 0.3, 17.5), (-39.7, -24.1, -12.6, 12.2, 0.3, 17.5), (-40.8, -32.6, 13.6, 30.6, 0.3, 20.4), (32.2, 39.8, 13.6, 30.6, 0.3, 20.4), (-40.8, -32.6, -30, -14, 0.3, 20.4), (32.2, 39.8, -30, -14, 0.3, 20.4), (-8, 7.8, -32.2, -14.2, 0.3, 19.2)]: kern(B, *q)

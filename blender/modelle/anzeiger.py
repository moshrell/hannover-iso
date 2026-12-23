# Anzeiger-Hochhaus (Höger, 1927/28): Klinkerexpressionismus, Kupferkuppel; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = 1.05
def bau(B):
    D, K = 'kl', 'cu'; X, Y0, Y1 = 12.5, -12.2, 12.4; n = 10; e = 2 * X / n; Z = [8.2 + 3.2 * i for i in range(8)]; top = 38.4
    def pfeiler(a, b, k, z0, z1, neon=False, spitz=True, r=(0, 1)):       # dreieckige Klinkerpfeiler mit Zacken
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]])
        for i in range(k + 1):
            c = a + u * L * i / k; w = .42 if 0 < i < k else .3; c = c + u * (w * .7 if i == 0 else -w * .7 if i == k else 0); P = [tuple(c - u * w), tuple(c + m * .55), tuple(c + u * w)]; q = [tuple(c + u * w), tuple(c - u * w)]
            for s, t in zip(P, P[1:]): s, t = (s, t); B.f([(*s, z0), (*t, z0), (*t, z1), (*s, z1)][::1 if _aus(s, t, m) else -1], D)
            for z in np.arange(z0 + .8, z1 - .5, 1.6): B.leiste([(*P[0], z), (*P[1], z), (*P[2], z)], .14, .07, D, (*m, 0))
            if spitz: g = c + m * .55; B.f([(*P[0], z1), (*P[1], z1), (*c, z1 + 1.5)], D); B.f([(*P[1], z1), (*P[2], z1), (*c, z1 + 1.5)], D); B.f([(*P[2], z1), (*P[0], z1), (*c, z1 + 1.5)], D)
            if neon and 0 < i < k: g = c + m * .6; B.leiste([(*g, 8.), (*g, z1 + .2)], .09, .08, 'neon', (*m, 0))
    def zacken(u, w, h):            # Portal mit abgetreppten Klinkerzacken
        k = 6; P = [(u - w / 2, 0), (u + w / 2, 0)]
        for i in range(k): x = w / 2 * (1 - i / k); z = h * .52 + h * .48 * i / k; P += [(u + x, z), (u + x - w / 2 / k * .9, z + h * .48 / k * .5)]
        return P + [(u - (x - u), z) for x, z in P[2:][::-1]]
    def seite(k, vorn=False, m=n):
        def f(L):
            q = L / m; t = [ges(33.), ges(7.3)]
            for i in range(m):
                u = q * (i + .5); w = min(1.5, q * .62)
                for z in Z: t += fen(u, z, w, 2., 'r', 3 if w > 1.2 else 2, 4, 'ws')
                t += fen(u, 33.6, .42, 3.4, 'r', 1, 7, 'ws')
            if vorn:
                g = 7; q = L / g
                for i in range(g): u = q * (i + .5); P = zacken(u, 2.5, 6.6); t += [{'c': 'dark', 's': [{'p': P}]}, *fen(u, .2, 1.9, 2.9, 'r', 2, 1, 'dark', 'hi')]; [t.extend(lin([(u + (x - u) * j + 0, z * (1 + (j - 1) * .5)) for x, z in P[1:] + P[:1]])) for j in (1.14, 1.3)]
            else: t += [x for z in (.9, 4.1) for i in range(m) for x in fen(L / m * (i + .5), z, min(1.5, L / m * .62), 2.1, 'r', 3, 3, 'ws')]
            return t
        return f
    E = [(-X, Y1), (X, Y1), (X, Y0), (-X, Y0)]
    for i in range(4): a, b = E[i], E[(i + 1) % 4]; B.wand(a, b, 0, top, D, [seite(i, i == 2)]); pfeiler(a, b, n, 7.2 if i == 2 else 0, top, i == 2)
    B.f([(*p, top - .6) for p in E], 'rf')
    # Schultern mit verglasten Eckgeschossen
    for s in (1, -1):
        x0, x1 = (X, 16.2) if s > 0 else (-16.2, -X); y0, y1 = Y0 + .5, 3.6; q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
        def sch(i, L, s=s):
            k = max(1, round(L / 2.3)) if L > 5 else 2; t = [ges(23.6), ges(30.4)]
            for j in range(k): t += [x for z in Z[:5] + [.9, 4.1] for x in fen(L / k * (j + .5), z, min(1.35, L / k * .66), 2., 'r', 2, 4, 'ws')]
            return t + [x for z in (24.2, 27.4) for x in auf(L / 2, z - .1, L - .25, 2.7, 'ws') + [y for j in range(max(1, round(L / 1.9))) for y in fen(L / max(1, round(L / 1.9)) * (j + .5), z + .15, L / max(1, round(L / 1.9)) - .3, 2.2, 'r', 3, 4, 'ws')]]
        for i in ((0, 1, 2) if s > 0 else (0, 2, 3)): a, b = q[i], q[(i + 1) % 4]; B.wand(a, b, 0, 31., D, [sch(i, math.dist(a, b))]); pfeiler(a, b, max(2, round(math.dist(a, b) / 2.3)) if math.dist(a, b) > 5 else 2, 0, 23.4, False, False)
        B.f([(*p, 30.8) for p in q], 'rf'); B.leiste([(*p, 31.) for p in q], .4, .15, D, None, True)
    # ---- Kuppel ----
    R = 10.6; O = B.ecke(0, 0, R + .1, 24); B.zug(O[::-1], top - .6, 40.6, K); B.dreh(0, 0, [(40.4, R + .2), (40.7, R + .5), (41., R + .5), (41.1, R)], K, 48)
    P = [(41. + 10.3 * math.sin(t), R * math.cos(t)) for t in np.linspace(0, pi / 2 * .985, 15)]; B.dreh(0, 0, P, K); B.dreh(0, 0, [(P[-1][0], .3), (P[-1][0] + .02, .01)], K)
    for i in range(36): a = 2 * pi * i / 36; Q = [(r * math.cos(a), r * math.sin(a), z) for z, r in P[:-2]]; [B.leiste([p, q], .13, .09, K, (math.cos(a) * .7, math.sin(a) * .7, .7)) for p, q in zip(Q, Q[1:])]
    for z, r in P[2:-2:2]: B.leiste([(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(0, 2 * pi, 49)], .1, .07, K)
    for i in range(8):
        a = pi / 8 + i * pi / 4; r = 3.4 if i % 2 else 2.; z = 41 + 10.3 * math.sqrt(1 - (r / R) ** 2); c = np.array([math.cos(a), math.sin(a)]); t = np.array([-c[1], c[0]]); p = c * r; B.f([(*(p - t * .5), z - .15), (*(p + t * .5), z - .15), (*(p + t * .5 - c * .1), z + .55), (*(p - t * .5 - c * .1), z + .55)][::-1], 'dark'); B.f([(*(p - t * .5 - c * .1), z + .55), (*(p + t * .5 - c * .1), z + .55), (*(p + t * .4 - c * 1.3), z + .35), (*(p - t * .4 - c * 1.3), z + .35)][::-1], K); [B.f([(*(p + t * k * .5), z - .15), (*(p + t * k * .5 - c * .1), z + .55), (*(p + t * k * .4 - c * 1.3), z + .3)], K) for k in (1, -1)]
    # Leuchtschrift
    for i, ch in enumerate('ANZEIGER'): B.schrift((X - e * (i + 1.5) - e * .0, Y0 - .62, top - .9), (0, -1), 1.75, ch, 'ltr', 1., 'sans', .15)
    B.leiste([(X - 2, Y0 - .7, 7.35), (-X + 2, Y0 - .7, 7.35)], .12, .1, 'dark', (0, -1, 0)); B.schrift((0, Y0 - .66, 7.4), (0, -1), .95, 'HANNOVERSCHE ALLGEMEINE ZEITUNG', 'ltr', 1., 'sans', .14)
def _aus(s, t, m): u = np.array(t) - np.array(s); return (-u[1] * m[0] + u[0] * m[1]) > 0

# Wangenheim-Palais (Laves, 1832): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -2.1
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
def silhouette(B, x, y, z, P, d, mat, u=(1, 0)):       # flache Plastik aus Umriss: Mitte (x, y), Fuß z, Dicke d, Richtung u
    u = np.array(u, float); m = np.array([-u[1], u[0]]); c = np.array([x, y]) + m * d / 2; B.loch(c - u * 5, c + u * 5, z, [(5 + a, b) for a, b in P], [], d, mat)
def kern(B, x0, x1, y0, y1, z0, z1):       # lichtdichter Kern hinter den Fenstern: sonst leuchten ihre Rückseiten die Wände von innen an und das Einbrennen hält die Innenseite für außen (dunkle Felder)
    Q = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; B.net.face([B.T(p) for p in ((*a, z0), (*b, z0), (*b, z1), (*a, z1))], 'dark')
    for z in (z0, z1): B.net.face([B.T((*p, z)) for p in Q], 'dark')
def bau(B):
    D, H = 'plg', 'st'; X, y0, y1 = 25.4, -9.4, 9.; zt, zf = 16.4, 21.2; x0 = -25.8; F = 'gru'
    AX = [2.55 + i * 4.05 for i in range(4)]; L0 = X - x0; m = L0 / 2
    def achse(u, w=1.65, mitte=False, tor=False):
        t = [*fen(u, 1.75, w, 3., 'r', 2, 4, F), *auf(u, 1.5, w + .5, .22, H)] if not tor else []
        t += [*auf(u, 7.2, w + .9, 3.5, H), *fen(u, 7.35, w, 3.1, 'r', 2, 4, F), *(ges(10.95, u - w * .5 - .55, u + w * .5 + .55)(0)), *fen(u, 12.4, w * .92, 2.1, 'r', 2, 3, F), *auf(u, 12.15, w + .4, .22, H)]
        return t
    band = lambda L, lo: fugen((1.9, 2.55, 3.2, 3.85, 4.5, 5.1), L, lo)
    gem = [ges(1.2), ges(5.7), ges(6.2), ges(6.9), ges(14.95), ges(15.9)]
    ecke = lambda L: [q for u in (.45, L - .45) for q in auf(u, 1.2, .9, 13.7, H)]
    def sued(L):
        us = AX + [L - u for u in AX]; mi = [m + k * 3.25 for k in (-2, -1, 0, 1, 2)]
        return [ges(1.2, 0, m - 1.3), ges(1.2, m + 1.3, L)] + gem[1:] + ecke(L) + [q for u in (m - 8.6, m + 8.6) for q in auf(u, 1.2, .6, 13.7, H)] + band(L, [(u, 2.3) for u in us] + [(m, 17.4)]) + [q for u in us for q in achse(u)] + [q for u in mi for q in achse(u, 1.6, True, True)] + [q for u in (mi[0], mi[1], mi[3], mi[4]) for q in fen(u, 1.75, 1.6, 3., 'r', 2, 4, F, 'hi')] + auf(m, .5, 2.5, 4.75, H) + auf(m, .55, 1.9, 4.3, 'holz') + [q for k in (-.45, .45) for z, h in ((.8, .8), (1.85, 1.6)) for q in auf(m + k, z, .66, h, 'holz')] + fen(m, 3.75, 1.7, .95, 'r', 3, 1, F, 'hi') + [q for u in (mi[0], mi[1], mi[3], mi[4]) for q in feld(u, .85, 1.3, .45, H, H)] + [q for i in range(26) for q in auf(m - 8.2 + 16.4 * (i + .5) / 26, 15.15, .34, .6, H, 'b')]
    nordw = lambda L: gem + ecke(L) + [q for u in AX + [L - u for u in AX] for q in achse(u)]; yr, r0, r1 = -10.4, -7., 6.6
    B.wand((x0, y1), (X, y1), 0, zt, D, [sued]); B.wand((X, y0), (x0, y0), 0, zt, D, [nordw]); B.wand((r1, yr), (r0, yr), 0, zt, D, [lambda L: gem + ecke(L) + [q for u in (L / 2 - 4.7, L / 2 - 1.6, L / 2 + 1.6, L / 2 + 4.7) for q in achse(u, 1.5)]]); [B.wand(p, q, 0, zt, D, [gem]) for p, q in (((r1, y0 + .1), (r1, yr)), ((r0, yr), (r0, y0 + .1)))]; B.wand((X, y1), (X, y0), 0, zt, D, [lambda L: gem + ecke(L) + band(L, [(3. + i * 4.1, 2.3) for i in range(4)]) + [q for i in range(4) for q in achse(3. + i * 4.1)]])
    B.wand((x0, y0), (x0, y1), 0, zt, D, [lambda L: gem + ecke(L) + band(L, [(2.6, 2.3), (9.2, 9.6), (L - 2.6, 2.3)]) + [q for u in (2.6, L - 2.6) for q in achse(u)] + [q for u in (6.8, 11.6) for q in fen(u, 1.75, 1.65, 3., 'r', 2, 4, F)] + [q for u in (7., 11.4) for q in fen(u, 12.4, 1.5, 2.1, 'r', 2, 3, F)]])
    # Hauptgesims mit Konsolen
    E = [(x0, y1), (X, y1), (X, y0), (r1, y0), (r1, yr), (r0, yr), (r0, y0), (x0, y0)]
    kranz(B, E, [(0, zt - .78), (.16, zt - .74), (.16, zt - .6), (.26, zt - .56), (.26, zt - .16), (.82, zt - .16), (.82, zt - .02), (.95, zt + .02), (.95, zt + .06), (-.6, zt + .42)], H)
    for a, b in zip(E, E[1:] + E[:1]):
        a, b = np.array(a), np.array(b); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); k = max(1, int(L / .62))
        for j in range(k): c = a + u * L * (j + .5) / k + n * .2; B.prisma([tuple(c - u * .13), tuple(c + u * .13), tuple(c + u * .13 + n * .55), tuple(c - u * .13 + n * .55)], zt - .42, zt - .14, H, H, H)
    B.sattel(x0, X, y0, y1, zt + .5, zf + .1, 'hb', 1., True, (9.6, 9.6))
    # Dreiecksgiebel vorn und hinten
    for s, y, c, w, h in ((1, y1, -.2, 8.6, 3.4), (-1, yr, (r0 + r1) / 2, 6.8, 2.7)):
        a, b = (c - s * w, y), (c + s * w, y); n = (0, s, 0); B.wand(a, b, zt, zt + h + .3, D, [], [(0, h + .3), (w, .05), (2 * w, h + .3)]); e = w + .9; fz = h / w; ap = zt + .3 + h
        B.leiste([(c - e, y - s * .05, ap - fz * e), (c, y - s * .05, ap), (c + e, y - s * .05, ap - fz * e)], .62, .85, H, n); B.leiste([(c - e, y, ap - fz * e + .26), (c, y, ap + .26), (c + e, y, ap - fz * e + .26)], .2, .98, H, n)
        tief = (h + .4) / ((zf - zt - .4) / 9.2) + 1.6; [B.f([(c + k * (e + .05), y + s * 1., ap - fz * e + .38), (c, y + s * 1., ap + .4), (c, y - s * tief, ap + .4), (c + k * (e + .05), y - s * .6, ap - fz * e + .38)], 'hb') for k in (-1, 1)]; B.leiste([(c, y + s * 1., ap + .4), (c, y - s * tief, ap + .4)], .34, .1, 'hb')
        k = int(2 * w / .62)
        for i in range(1, k): x = c - w + 2 * w * i / k; z = ap - fz * abs(x - c) - .33; B.kasten(x - .12, y - .05 if s > 0 else y - .5, z - .2, .24, .55, .3, H, H, H)
        if s > 0:      # Wappen zwischen Löwe und Einhorn
            z = zt + .55; B.kasten(c - 1.3, y - .1, z - .05, 2.6, .5, .16, 'or')
            B.loch((c - 5, y + .3), (c + 5, y + .3), z + .1, [(4.62, .3), (4.62, 1.15), (5.38, 1.15), (5.38, .3), (5.2, .08), (5, 0), (4.8, .08)], [], .32, 'or'); B.loch((c - 5, y + .26), (c + 5, y + .26), z + 1.28, [(4.68, 0), (5.32, 0), (5.42, .34), (5.2, .2), (5.1, .44), (5, .5), (4.9, .44), (4.8, .2), (4.58, .34)], [], .28, 'gold')
            tier = [(.42, .25), (.62, .5), (.45, .62), (.5, .78), (.75, .85), (.62, 1.1), (.5, 1.25), (.62, 1.42), (.55, 1.65), (.72, 1.85), (.95, 1.8), (1.12, 1.55), (1.08, 1.2), (1.15, .85), (1.1, .6), (1.4, .75), (1.5, 1.1), (1.62, 1.15), (1.6, .75), (1.35, .45), (1.15, .35), (1.12, .05), (.8, .05), (.85, .3), (.68, .3), (.6, .05), (.4, .05)]
            for k in (-1, 1): silhouette(B, c, y + .24, z + .06, [(k * p * .82, q * .92) for p, q in tier], .26, 'gold')
    for i in range(-2, 3):      # Dreiecksverdachungen der fünf mittleren Fenster
        x = -.2 + i * 3.25; B.leiste([(x - 1.42, y1, 11.12), (x, y1, 11.78), (x + 1.42, y1, 11.12)], .16, .36, H, (0, 1, 0)); B.f([(x - 1.4, y1 + .12, 11.1), (x + 1.4, y1 + .12, 11.1), (x, y1 + .12, 11.76)], H)
    # Dachflächenfenster, Schornstein, Schneefang
    nd = (zf + .1 - zt - .5) / 9.2
    for x, y in [(x, -7.6) for x in (-17.6, -14.2, -10.8, -8.2, 6., 8.4, 12.6, 15.3)] + [(x, 7.2) for x in (-15.5, -11.9, -8.4)]:
        s = 1 if y > 0 else -1; g = lambda v, o: (x + v, y, 0) ; P = [(x + v, y + s * w, zt + .5 + nd * ((y1 - y - w) if s > 0 else (y - w - y0)) + .16) for v, w in ((-.5, .6), (.5, .6), (.5, -.6), (-.5, -.6))]; B.f(P if s > 0 else P[::-1], 'glh'); B.leiste([(p[0], p[1], p[2] - .12) for p in P], .14, .16, 'blei', (0, s * nd, 1), True)
    B.kasten(7.2, -1.3, zf - 1.2, 1., 1., 2., 'pl', 'kb')
    # ---- Säulenvorhalle mit Balkon ----
    ya = y1 + 2.1; c = -.2
    for v in (-8.45, -4.9, -1.65, 1.65, 4.9, 8.45): saeule_k(B, c + v, ya - .42, .55, 5.5, .4, H)
    for v in (-8.45, 8.45): B.kasten(c + v - .42, y1 - .1, .55, .84, .5, 4.95, H); B.kasten(c + v - .5, y1 - .1, 5.2, 1., .6, .3, H); B.kasten(c + v - .5, y1 - .1, .55, 1., .6, .3, H)
    B.kasten(c - 9.3, y1 - .1, 0, 18.6, 2.6, .55, H); [B.kasten(c - 2.4 - .3 * i, ya + .1, 0, 4.8 + .6 * i, .3 + .32 * (i + 1), .55 - .18 * (i + 1), H) for i in range(2)]
    q = [(c - 9., y1 - .1), (c - 9., ya + .1), (c + 9., ya + .1), (c + 9., y1 - .1)]; B.f([(*p, 5.5) for p in q], H); kranz(B, q, [(0, 5.5), (0, 5.72), (.05, 5.75), (.05, 5.82), (0, 5.85), (0, 6.12), (.12, 6.17), (.35, 6.3), (.35, 6.42), (-.6, 6.47)], H, False); B.f([(*p, 6.44) for p in q], 'pave')
    for i in range(27): x = c - 8.7 + 17.4 * i / 26; B.kasten(x - .1, ya, 5.98, .2, .32, .16, H, H, H)
    [B.dreh(c + v, ya + .1, [(5.86, .02), (5.88, .1), (5.98, .13), (6.06, .1), (6.08, .02)], H, 8) for v in np.linspace(-8.4, 8.4, 14)]; g = versatz(q, .22, False); g[0] = (c - 9.22, y1); g[3] = (c + 9.22, y1)
    def gitter(P, z):       # vergoldetes Gussgeländer
        for a, b in zip(P, P[1:]):
            L = math.dist(a, b); k = max(1, round(L / .55)); a, b = np.array(a), np.array(b); u = (b - a) / L; n = np.array([-u[1], u[0], 0]); [B.leiste([(*a, z + v), (*b, z + v)], .07, .07, 'gold') for v in (.08, .95)]
            for j in range(k): p, q = a + u * L * j / k, a + u * L * (j + 1) / k; B.leiste([(*p, z + .1), (*q, z + .92)], .05, .04, 'gold', n); B.leiste([(*q, z + .1), (*p, z + .92)], .05, .04, 'gold', n); B.stab((*p, z), (*p, z + 1.), .035, 'gold', 5)
    gitter(g, 6.45); [(B.dreh(c + v, ya - 1.2, [(4.5, .1), (4.6, .26), (5., .28), (5.05, .1)], 'clock', 8), B.stab((c + v, ya - 1.2, 5.), (c + v, ya - 1.2, 5.55), .025, 'iron', 5)) for v in (-6.6, 0, 6.6)]
    # ---- Runder Wintergarten nach Westen ----
    cy, r = -.2, 4.7; A = [(x0 - r * math.sin(t), cy - r * math.cos(t)) for t in np.linspace(0, pi, 12)]; R = [(x0 - 6.6 * math.sin(t), cy - 6.6 * math.cos(t)) for t in np.linspace(0, pi, 16)]
    B.f([(*p, 5.9) for p in R][::-1], H); B.zug(R, 5.9, 6.45, H, None, False); B.f([(*p, 6.45) for p in R], 'pave'); gitter(R, 6.45); [silhouette(B, x0, cy + k, 4.3, [(-.1, 0), (.3, .02), (.7, .5), (1.6, .95), (2.9, 1.2), (4.6 + (.9 if abs(k) < 2 else 0), 1.35), (4.6 + (.9 if abs(k) < 2 else 0), 1.65), (-.1, 1.65)], .42, H, (-1, 0)) for k in (-3.6, -1.2, 1.2, 3.6)]
    B.zug(A, 6.4, 11.4, H, lambda i, L: [*fen(L / 2, 7.1, L * .72, 3.4, 'r', 2, 4, F, 'hi'), ges(6.9), ges(10.8), *auf(.1, 6.9, .28, 3.9, H), *auf(L - .1, 6.9, .28, 3.9, H)], False)
    for p in A[1:-1]: B.dreh(x0 + (p[0] - x0) * 1.05, cy + (p[1] - cy) * 1.05, [(6.95, .2), (7.2, .15), (10.3, .13), (10.6, .22), (10.8, .22)], H, 10)
    O = [(x0 - 5.3 * math.sin(t), cy - 5.3 * math.cos(t), 11.4) for t in np.linspace(0, pi, 16)]; B.leiste(O, .5, .3, H); kranz(B, [p[:2] for p in O], [(-.75, 11.34), (.2, 11.34), (.28, 11.4), (.28, 11.72), (-.3, 11.76)], H, False); [B.f([O[i], O[i + 1], (x0, cy, 12.1)], 'blei') for i in range(15)]
    # Verbindungsbau Nord (gekürzt)
    q = [(-5.2, -10.3), (-5.2, -18.), (3.2, -18.), (3.2, -10.3)][::-1]; B.zug(q, 0, 7.2, D, lambda i, L: [ges(.9), ges(3.8), *[t for z in (1.4, 4.5) for t in reihe(3 if L < 8 else 3, z, 1.2, 1.8, r=F)(L)]], False); kranz(B, q, [(0, 6.85), (.1, 6.9), (.3, 7.1), (.3, 7.3), (-.4, 7.35)], H, False); B.f([(*p, 7.3) for p in q], 'rf')
    for q in [(-25, 24.7, -8.6, 8.3, 0.3, 16.2)]: kern(B, *q)

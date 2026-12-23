# Wangenheim-Palais (Laves, 1832): Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -2.1
def bau(B):
    D, H = 'plg', 'st'; X, y0, y1 = 25.4, -9.4, 9.; zt, zf = 16.4, 21.2; x0 = -25.8; F = 'gru'
    AX = [2.55 + i * 4.05 for i in range(4)]; L0 = X - x0; m = L0 / 2
    def achse(u, w=1.65, mitte=False, tor=False):
        t = [*fen(u, 1.75, w, 3., 'r', 2, 4, F), *auf(u, 1.5, w + .5, .22, H)] if not tor else []
        t += [*auf(u, 7.2, w + .9, 3.5, H), *fen(u, 7.35, w, 3.1, 'r', 2, 4, F), *auf(u, 10.85, w + 1.2, .28, H), *fen(u, 12.4, w * .92, 2.1, 'r', 2, 3, F), *auf(u, 12.15, w + .4, .22, H)]
        if mitte: t += lin([(u - w * .85, 11.15), (u, 11.85), (u + w * .85, 11.15)], True)
        return t
    band = lambda L, lo: fugen((1.9, 2.55, 3.2, 3.85, 4.5, 5.1), L, lo)
    gem = [ges(1.2), ges(5.7), ges(6.2), ges(6.9), ges(14.95), ges(15.9)]
    ecke = lambda L: [q for u in (.45, L - .45) for q in auf(u, 1.2, .9, 13.7, H)]
    def sued(L):
        us = AX + [L - u for u in AX]; mi = [m + k * 3.25 for k in (-2, -1, 0, 1, 2)]
        return gem + ecke(L) + [q for u in (m - 8.6, m + 8.6) for q in auf(u, 1.2, .6, 13.7, H)] + band(L, [(u, 2.3) for u in us] + [(m, 17.4)]) + [q for u in us for q in achse(u)] + [q for u in mi for q in achse(u, 1.6, True, True)] + [q for u in (mi[0], mi[1], mi[3], mi[4]) for q in fen(u, 1.75, 1.6, 3., 'r', 2, 4, F, 'hi')] + tuer(m, .3, 1.9, 4.6, 'r', 'holz') + fen(m, 3.6, 1.9, 1.2, 'r', 3, 1, F, 'hi') + [q for i in range(26) for q in auf(m - 8.2 + 16.4 * (i + .5) / 26, 15.15, .34, .6, H, 'b')]
    nordw = lambda L: gem + ecke(L) + [q for u in AX + [m - 6., m - 2.4, m + 2.4, m + 6.] + [L - u for u in AX] for q in achse(u)]
    B.wand((x0, y1), (X, y1), 0, zt, D, [sued]); B.wand((X, y0), (x0, y0), 0, zt, D, [nordw]); B.wand((X, y1), (X, y0), 0, zt, D, [lambda L: gem + ecke(L) + band(L, [(3. + i * 4.1, 2.3) for i in range(4)]) + [q for i in range(4) for q in achse(3. + i * 4.1)]])
    B.wand((x0, y0), (x0, y1), 0, zt, D, [lambda L: gem + ecke(L) + band(L, [(2.6, 2.3), (9.2, 9.6), (L - 2.6, 2.3)]) + [q for u in (2.6, L - 2.6) for q in achse(u)] + [q for u in (6.8, 11.6) for q in fen(u, 1.75, 1.65, 3., 'r', 2, 4, F)] + [q for u in (7., 11.4) for q in fen(u, 12.4, 1.5, 2.1, 'r', 2, 3, F)]])
    # Hauptgesims mit Konsolen
    E = [(x0, y1), (X, y1), (X, y0), (x0, y0)]
    for i in range(4):
        a, b = np.array(E[i]), np.array(E[(i + 1) % 4]); L = math.dist(a, b); u = (b - a) / L; n = np.array([-u[1], u[0]]); k = int(L / .62); B.leiste([(*(a - u * .5), zt - .05), (*(b + u * .5), zt - .05)], .4, .95, H, (*n, 0)); B.leiste([(*a, zt - .55), (*b, zt - .55)], .35, .3, H, (*n, 0))
        for j in range(k): c = a + u * L * (j + .5) / k; B.prisma([tuple(c - u * .13), tuple(c + u * .13), tuple(c + u * .13 + n * .78), tuple(c - u * .13 + n * .78)], zt - .42, zt - .16, H)
    B.sattel(x0, X, y0, y1, zt + .5, zf + .1, 'hb', 1., True, (9.6, 9.6))
    # Dreiecksgiebel vorn und hinten
    for s, y in ((1, y1), (-1, y0)):
        a, b = ((-8.8, y + s * .12), (8.4, y + s * .12)); a, b = (a, b) if s > 0 else (b, a); c = -.2; B.wand(a, b, zt, zt + 3.7, D, [], [(0, 3.7), (8.6, .3), (17.2, 3.7)]); n = (0, s, 0); B.leiste([(c - 9.4, y, zt + .2), (c, y, zt + 4.), (c + 9.4, y, zt + .2)], .5, .9, H, n); [B.f([(c + k * 9.4, y + s * .95, zt + .35), (c, y + s * .95, zt + 4.2), (c, y - s * 6.6, zt + 4.2), (c + k * 9.4, y, zt + .35)][::1 if k * s > 0 else -1], 'hb') for k in (-1, 1)]
        if s > 0:      # Wappen mit Löwe und Einhorn
            B.dreh(c, y + .3, [(zt + 1., .5), (zt + 1.5, .62), (zt + 2.1, .5), (zt + 2.5, .35), (zt + 2.8, .05)], 'sg', 10); [B.dreh(c + k * 1.2, y + .28, [(zt + .9, .4), (zt + 1.5, .34), (zt + 2., .3), (zt + 2.4, .08)], 'sg', 8) for k in (-1, 1)]
            for i in range(27): x = c - 8.3 + 16.6 * i / 26; h = (8.6 - abs(x - c)) / 8.6 * 3.4; B.kasten(x - .1, y + .1, zt + h - .15 + .1, .2, .5, .22, H)
    # ---- Säulenvorhalle mit Balkon ----
    ya = y1 + 2.1
    for x in (-8.6, -7.4, -4., -2., 1.6, 3.6, 7., 8.2): B.saeule(x, ya - .4, .55, 5.55, .37, H)
    for x in (-8.5, 8.1): B.kasten(x - .4, y1, .55, .8, .5, 5., H)
    B.kasten(-9.3, y1, 0, 18.2, 2.3, .55, H); [B.kasten(-2.6 - .3 * i, ya + .2, 0, 4.8 + .6 * i, .35 * (3 - i) * -1 + 1.4, .55 - .17 * i, H) for i in range(3)]
    B.kasten(-9.2, y1, 5.5, 18., 2.35, .75, H); B.prisma([(-9.5, y1), (8.9, y1), (8.9, ya + .55), (-9.5, ya + .55)], 6.25, 6.45, H); g = [(-9.2, y1), (-9.2, ya + .3), (8.7, ya + .3), (8.7, y1)]
    def gitter(P, z):
        for a, b in zip(P, P[1:]):
            L = math.dist(a, b); k = max(1, round(L / .55)); a, b = np.array(a), np.array(b); u = (b - a) / L; n = np.array([-u[1], u[0], 0]); [B.leiste([(*a, z + v), (*b, z + v)], .07, .07, 'gold') for v in (.08, .95)]
            for j in range(k): p, q = a + u * L * j / k, a + u * L * (j + 1) / k; B.leiste([(*p, z + .1), (*q, z + .92)], .05, .04, 'gold', n); B.leiste([(*q, z + .1), (*p, z + .92)], .05, .04, 'gold', n); B.stab((*p, z), (*p, z + 1.), .035, 'gold', 5)
    gitter(g, 6.45); [B.dreh(x, ya - 1.2, [(4.6, .1), (4.7, .26), (5.1, .28), (5.15, .1)], 'clock', 8) for x in (-5.8, 0, 5.6)]
    # ---- Runder Wintergarten nach Westen ----
    cy, r = -.2, 4.7; A = [(x0 - r * math.sin(t), cy - r * math.cos(t)) for t in np.linspace(0, pi, 12)]; R = [(x0 - 6.6 * math.sin(t), cy - 6.6 * math.cos(t)) for t in np.linspace(0, pi, 16)]
    B.f([(*p, 5.9) for p in R][::-1], H); B.zug(R, 5.9, 6.45, H, None, False); B.f([(*p, 6.45) for p in R], 'pave'); gitter(R, 6.45); [B.leiste([(x0, cy + k, 4.6), (x0 - 2.4, cy + k * 1.15, 5.8), (x0 - 5.6, cy + k * 1.2, 5.9)], .4, .4, H, (0, 0, -1)) for k in (-3.6, -1.2, 1.2, 3.6)]
    B.zug(A, 6.4, 11.4, H, lambda i, L: [*fen(L / 2, 7.1, L * .72, 3.4, 'r', 2, 4, F, 'hi'), ges(6.9), ges(10.8), *auf(.1, 6.9, .28, 3.9, H), *auf(L - .1, 6.9, .28, 3.9, H)], False)
    for p in A[1:-1]: B.dreh(x0 + (p[0] - x0) * 1.05, cy + (p[1] - cy) * 1.05, [(6.95, .2), (7.2, .15), (10.3, .13), (10.6, .22), (10.8, .22)], H, 10)
    O = [(x0 - 5.3 * math.sin(t), cy - 5.3 * math.cos(t), 11.4) for t in np.linspace(0, pi, 16)]; B.leiste(O, .5, .3, H); [B.f([O[i], O[i + 1], (x0, cy, 12.1)], 'blei') for i in range(15)]
    # Verbindungsbau Nord
    B.kasten(-5.4, -13., 0, 9., 3.8, 7.6, 'be', 'rf')

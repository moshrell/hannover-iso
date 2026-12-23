# Opernhaus (Laves, 1845–52): Sandstein, Altan mit Dichterfiguren, hoher Bühnen- und Saalbau; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -1.2
def bau(B):
    D, H, P, K = 'sg', 'st', 'pls', 'cu'
    def zahn(pts, z, n, mat=H, a=.62, h=.32, t=.42):       # Zahnschnitt/Konsolen unter dem Hauptgesims
        for p, q in zip(pts, pts[1:]):
            L = math.dist(p, q); k = max(1, round(L / a)); u = (np.array(q) - p) / L; m = np.array([-u[1], u[0]])
            for i in range(k): c = np.array(p) + u * L * (i + .5) / k; e = u * a * .24; B.prisma([tuple(c - e), tuple(c + e), tuple(c + e + m * t), tuple(c - e + m * t)], z, z + h, mat)
    def sims(pts, z, mat=H, a=.75, zu=False): B.leiste([(*p, z) for p in pts], .55, a * .5, mat, None, zu); [B.leiste([(*p, z + .5), (*q, z + .5)], .55, a, mat, (-(q[1] - p[1]) / math.dist(p, q), (q[0] - p[0]) / math.dist(p, q), 0)) for p, q in zip(pts, pts[1:])]
    def rund(u, z, w, h, k=.42): return bogen(u, z, w, h, .22) + bogen(u, z, w, h, k + .1) + auf(u - w / 2 - k / 2 - .05, z + h - w / 2 - .3, k + .2, .28, H) + auf(u + w / 2 + k / 2 + .05, z + h - w / 2 - .3, k + .2, .28, H)
    def flug(n, z1=19.):          # Flügelwand: gequadertes EG mit Rundbögen, OG mit Fenster und Lünette
        def f(L):
            e = (L - 1.6) / n; t = fugen((1.9, 2.9, 3.9, 4.9, 5.9), L, [(.8 + e * (i + .5), min(2.3, e * .5) + 1.1) for i in range(n)]) + [ges(.9), ges(8.7), ges(9.6), ges(14.9), ges(z1 - 1.5)]
            for i in range(n):
                u = .8 + e * (i + .5); w = min(2.3, e * .5); t += [*fen(u, 1.1, w, 3.7, 'r', 3, 4, 'dark'), *fen(u, 4.8, w, w / 2, 'b', 4, 1, 'dark'), *rund(u, 1.1, w, 3.7 + w / 2)]
                t += [*fen(u, 10.4, w * .9, 4., 'r', 3, 4, 'dark'), *fen(u, 14.75, w * .9, w * .45, 'b', 4, 1, 'dark'), *rund(u, 10.4, w * .9, 4.35 + w * .45), auf(u, 10., w * 1.35, .28, H)]
            return t
        return f
    x0, x1, y0, y1, X = -42., 42., -31., 25.4, 15.6; zt = 19.
    pw = [(x0, y0), (x0, y1), (-X, y1)]; pe = [(X, y1), (x1, y1), (x1, y0)]
    B.wand((x0, y0), (x0, y1), 0, zt, D, [flug(9)]); B.wand((x0, y1), (-X, y1), 0, zt, D, [flug(4)]); B.wand((X, y1), (x1, y1), 0, zt, D, [flug(4)]); B.wand((x1, y1), (x1, y0), 0, zt, D, [flug(9)]); B.wand((x1, y0), (X, y0), 0, zt, D, [flug(4)]); B.wand((-X, y0), (x0, y0), 0, zt, D, [flug(4)])
    # Mittelrisalit mit Vorhalle an den Längsseiten
    for s in (1, -1):
        xx = x1 if s > 0 else x0; q = [(xx, 1.6 + 0), (xx + s * 2.2, 1.6), (xx + s * 2.2, -7.2), (xx, -7.2)]; q = q if s > 0 else q[::-1]; B.zug(q, 0, 8.8, D, lambda i, L: [ges(7.8)] + ([*tuer(L / 2, .3, 2.8, 6., 'b', 'dark'), *rund(L / 2, .3, 2.8, 6., .5), pil(1., .3, 7.6, .7, H), pil(L - 1., .3, 7.6, .7, H)] if L > 4 else []), False); B.prisma([(min(xx, xx + s * 2.6), 2.), (max(xx, xx + s * 2.6), 2.), (max(xx, xx + s * 2.6), -7.6), (min(xx, xx + s * 2.6), -7.6)], 8.8, 9.3, H)
    for p in (pw, pe, [(x1, y0), (X, y0)], [(-X, y0), (x0, y0)]): zahn(p, zt - .75, 0); sims(p, zt - .15)
    # Dächer der Flügel: Kupferschräge außen, flache Mitte, Höfe
    for s in (1, -1):
        F = lambda x, y, z: (s * x, y, z); q = [F(X, y1 + .5, zt + .3), F(42.5, y1 + .5, zt + .3), F(42.5, y0 - .5, zt + .3), F(X, y0 - .5, zt + .3)]; r = [F(X, y1 - 6, 21.7), F(36., y1 - 6, 21.7), F(36., y0 + 6, 21.7), F(X, y0 + 6, 21.7)]
        for i in range(3): f = [q[i], q[i + 1], r[i + 1], r[i]]; B.f(f if s > 0 else f[::-1], K)
        for i in (1, 2): B.leiste([q[i], r[i]], .3, .12, K, (s, .5 if i == 1 else -.5, 1))
        h = [(24., -4., 32., 4., 10.)] if s > 0 else [(-34., -22., -26., -11.6, 16.), (-33.4, -4.4, -26.6, 4., 10.)]; G = sg.box(min(X * s, 36 * s), y0 + 6, max(X * s, 36 * s), y1 - 6)
        for a, b, c, d, zz in h: G = G.difference(sg.box(a, b, c, d)); B.zug([(a, b), (c, b), (c, d), (a, d)], zz, 21.7, P, lambda i, L: [t for z in ((11.5, 16.5) if zz < 12 else (17.6,)) for t in reihe(3, z, 1.2, 2.4, nx=2)(L)]); B.f([(a, b, zz), (c, b, zz), (c, d, zz), (a, d, zz)], 'court')
        for V, T, _ in felder(G): [B.f([(*V[i], 21.7) for i in t], 'rf') for t in T]
        for i in range(5): B.kasten(s * (19 + (i * 7) % 11) - 1, -24 + i * 8.7, 21.7, 2.2, 1.6, 1.1, 'zugd')
        B.kasten(s * 20 - .4, 6, 21.7, .8, 11., .9, 'zugd')
    # ---- Vorderer Trakt (Foyer) mit Säulengliederung und Balustrade ----
    y2 = 34.2; zf = 18.6; AX = [-11.8, -6., 0, 6., 11.8]
    def foy(i, L):
        if L > 20: u = [a + X for a in AX]; so = [.75, 1.95, X - 9.55, X - 8.35, X - 3.6, X - 2.4]; so = so + [L - v for v in so]
        else: u = [L / 2]; so = [.75, 1.95, L - .75, L - 1.95]
        t = [ges(8.7), ges(9.6), ges(zf - 1.4)]
        for v in u: t += [*fen(v, .5, 2.7, 4.6, 'r', 3, 4, 'dark', 'hi'), *fen(v, 5.3, 2.7, 1.35, 'b', 4, 1, 'dark', 'hi'), *rund(v, .5, 2.7, 6.15, .5), *fen(v, 10.2, 2.5, 4.2, 'r', 4, 4, 'ws', 'hi'), *fen(v, 14.5, 2.5, 1.25, 'b', 4, 1, 'dark', 'hi'), *rund(v, 10.2, 2.5, 5.55, .45)]
        return t + [q for v in so for q in pil(v, .5, 8.6, .8, H)]
    q = [(-X, y1), (-X, y2), (X, y2), (X, y1)]; B.zug(q, 0, zf, D, foy, False)
    for x in (-X + .75, -X + 1.95, -9.55, -8.35, -3.6, -2.4, 2.4, 3.6, 8.35, 9.55, X - 1.95, X - .75): B.saeule(x, y2 + .5, 9.6, 17.2, .42, H)
    for s in (1, -1): [B.saeule(s * (X + .5), y, 9.6, 17.2, .42, H) for y in (y2 - .75, y2 - 1.95, y1 + 2., y1 + .9)]
    k = [(-X - 1., y1), (-X - 1., y2 + 1.), (X + 1., y2 + 1.), (X + 1., y1)]; B.zug(k, 17.2, 18., H, None, False); B.f([(*p, 17.2) for p in k][::-1], H); B.zug(k, 8.7, 9.6, H, None, False); B.f([(*p, 9.6) for p in k], H); zahn(k, 17.9, 0, a=.9, h=.5, t=.5); sims(k, 18.5); B.f([(*p, 18.9) for p in k], K)
    kb = [(-X - .7, y1), (-X - .7, y2 + .7), (X + .7, y2 + .7), (X + .7, y1)]; B.balustrade(kb, 18.95, 1.15, H, .42, False)
    for x in (-X - .7, -9., -3., 3., 9., X + .7): B.kasten(x - .45, y2 + .25, 18.95, .9, .9, 1.45, H); B.dreh(x, y2 + .7, [(20.4, .28), (20.6, .16), (20.9, .3), (21.3, .55), (21.6, .5), (21.75, .6), (21.8, .1)], 'dh', 12)
    # ---- Altan: Säulenhalle mit Figuren ----
    ya = 42.4; za = 8.7; cz = 7.7; V = [(-X - .9, y2), (-X - .9, ya), (X + .9, ya), (X + .9, y2)]
    for x in (-X + .2, -X + 1.7, -9.3, -8., -3.7, -2.4, 2.4, 3.7, 8., 9.3, X - 1.7, X - .2): B.saeule(x, ya - .9, .5, cz, .58, H)
    for s in (1, -1): [B.saeule(s * (X - .1), y, .5, cz, .58, H) for y in (ya - 2.4, y2 + 2.1, y2 + .8)]
    B.zug(V, cz, za, H, lambda i, L: [ges(cz + .35)], False); B.f([(*p, cz) for p in V][::-1], 'pl'); sims(V, za - .1, a=.6); B.f([(*p, za + .2) for p in V], 'pave'); B.kasten(-X - 1.6, y2, 0, 2 * X + 3.2, ya - y2 + .5, .5, H); B.kasten(-X + 1, ya + .4, 0, 2 * X - 2, .8, .3, H)
    for x in (-X + .3, -X + 2., -9.4, -7.8, -3.8, -2.2, 2.2, 3.8, 7.8, 9.4, X - 2., X - .3): figur(B, x, ya - .6, za + .2, 2.7, 'dh')
    for x in AX: B.dreh(x, (y2 + ya) / 2, [(6.2, .1), (6.3, .34), (7.1, .4), (7.2, .12)], 'clock', 8); B.stab((x, (y2 + ya) / 2, 7.2), (x, (y2 + ya) / 2, 7.7), .03, 'iron')
    # ---- Rückseite ----
    q = [(X, y0), (X, -40.4), (-X, -40.4), (-X, y0)]; B.zug(q, 0, 19.6, D, lambda i, L: flug(5 if L > 20 else 2, 19.6)(L), False); zahn(q, 18.9, 0); sims(q, 19.5); B.f([(*p, 19.8) for p in q], K); B.kasten(-30, -37.6, 0, 14.4, 6.6, 8., D, 'rf')
    # ---- Hoher Saal- und Bühnenbau ----
    zh, zr = 30.4, 35.6
    def hoch(n): return lambda L: [ges(21.8), ges(29.)] + [t for i in range(n) for u in [1.6 + (L - 3.2) * (i + .5) / n] for t in [*fen(u, 22.9, 2.2, 4.6, 'b', 3, 5, 'dark'), *rund(u, 22.9, 2.2, 4.6, .35), auf(u - (L - 3.2) / n / 2, 21.9, .5, 7., 'pl')]]
    B.wand((X, y1), (X, y0), 19., zh, P, [hoch(11)]); B.wand((-X, y0), (-X, y1), 19., zh, P, [hoch(11)]); E = [(X, y1), (X, y0)], [(-X, y0), (-X, y1)]
    for s, y in ((1, y1), (-1, y0)):
        a, b = ((-X, y), (X, y)) if s > 0 else ((X, y), (-X, y)); L = 2 * X; B.giebel(a, b, 18.6, zh, zr, P, [ges(21.8), ges(28.3), *[t for v in AX for t in [*fen(v + X, 22.6, 2.4, 4.8, 'b', 4, 5, 'dark'), *rund(v + X, 22.6, 2.4, 4.8, .4)]], *lin([(1.6, zh + .5), (X, zr - 1.0), (L - 1.6, zh + .5)], True)])
        n = (0, s, 0); zahn([a, b], zh - .75, 0, a=.8, h=.4, t=.55); B.leiste([(*a, zh - .1), (*b, zh - .1)], .5, .8, H, n); B.leiste([(-X - .7, y, zh + .1), (0, y, zr + .4), (X + .7, y, zh + .1)], .65, .85, H, n); B.leiste([(-X - .8, y + s * .4, zh + .5), (0, y + s * .4, zr + .8), (X + .8, y + s * .4, zh + .5)], .9, .1, K)
        for x in (-X, X): B.dreh(x, y, [(zh + .6, .7), (zh + 1., .75), (zh + 1.4, .5), (zh + 2.2, .45), (zh + 2.6, .1)], 'dh', 8)
        # Lyra mit Greifen
        yy = y - s * .2; B.kasten(-1.6, yy - .5, zr + .6, 3.2, 1., .8, K); [B.leiste([(k * .2, yy, zr + 1.4), (k * .75, yy, zr + 2.), (k * .6, yy, zr + 2.9), (k * .85, yy, zr + 3.4)], .16, .16, K, n) for k in (-1, 1)]; B.leiste([(-.75, yy, zr + 3.1), (.75, yy, zr + 3.1)], .14, .14, K, n); [B.stab((k * .22, yy, zr + 1.5), (k * .22, yy, zr + 3.1), .03, K) for k in (-1, 0, 1)]
        for k in (-1, 1): B.dreh(k * 1.7, yy, [(zr + 1.3, .35), (zr + 1.9, .42), (zr + 2.4, .22), (zr + 2.8, .25), (zr + 3.1, .05)], K, 7); B.f([(k * 1.8, yy, zr + 2.), (k * 3., yy, zr + 2.9), (k * 2.6, yy, zr + 1.6)], K); B.f([(k * 1.8, yy, zr + 2.), (k * 2.6, yy, zr + 1.6), (k * 3., yy, zr + 2.9)], K)
    B.schrift((0, y1 + .08, 29.1), (0, 1), .6, 'ERNESTVS · AVGVSTVS · I · REX · CONDIDIT · ARTI · ET · MVSIS · MDCCCLII')
    for p in E: zahn(p, zh - .75, 0, a=.8, h=.4, t=.55); sims(p, zh - .15, a=.8)
    for s in (1, -1): f = [(s * (X + .9), y1 + .6, zh + .4), (s * (X + .9), y0 - .6, zh + .4), (0, y0 - .6, zr + .75), (0, y1 + .6, zr + .75)]; B.f(f if s > 0 else f[::-1], K); [B.leiste([(s * (X + .8), y, zh + .5), (0, y, zr + .8)], .1, .08, K, (s * .3, 0, 1)) for y in np.arange(y0 + 1.5, y1, 2.4)]
    B.leiste([(0, y0 - .6, zr + .75), (0, y1 + .6, zr + .75)], .5, .16, K)
    for x, y, a, b in ((-7, -18, 4., 7.), (5, -14, 5., 3.), (-10, 10, 2.4, 2.4), (8, 14, 2.4, 2.4), (6, -26, 4., 2.)): z = zr - abs(x) / X * (zr - zh); B.kasten(x - a / 2, y - b / 2, z - .8, a, b, 1.9, K)
    B.stab((0, y1 - .5, zr + 3), (0, y1 - .5, zr + 9), .06, 'ws')

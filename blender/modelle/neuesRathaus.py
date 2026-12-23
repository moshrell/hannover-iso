# Neues Rathaus (Eggert/Halmhuber, 1901–13): Grundriss und Höhen aus Höhenmodell/Luftbild (LGLN, z = 0 ist der Platz im Norden), Gliederung nach Fotos aller Seiten (Wikimedia Commons)
from modell import *
BLICK = -1.1
def bau(B):
    D, H, S, K, R = 'sg', 'st', 'tl', 'cu', 'gru'
    zt, zW, zN, zS = 18.4, 29.2, 28.2, 31.; T0 = .9          # Traufe; Firste der Seiten-, Nord- und Südflügel; Höhe von Terrasse und Altanboden
    # ---- Einzelteile ----
    def fe(u, z, w, h, art='b', nx=2, lit=None, quad=True, r=R):       # Fenster mit verzahnter Werksteinrahmung
        return [*fen(u, z, w, h, art, nx, max(2, round(h / .95)), r, lit), *bogen(u, z, w, h, .2, art), *([q for s in (-1, 1) for k in range(int((h - w * .4) / .55)) for q in auf(u + s * (w / 2 + (.42 if k % 2 else .3)), z + .55 * k, .84 if k % 2 else .6, .36, H)] if quad else []), *auf(u, z - .26, w + .9, .24, H)]
    def kreuz(u, z, w, h, nx=2): return [*auf(u, z - .1, w + .7, h + .3, H), *fen(u, z, w, h, 'r', nx, 2, H, None, .16), *auf(u, z - .3, w + 1., .24, H), *auf(u, z + h + .2, w + 1., .2, H)]       # steinernes Kreuzfenster
    def zier(u, z, w):      # Kielbogen mit Kreuzblume
        return lin([(u - w / 2, z), (u - w * .34, z + w * .2), (u - w * .14, z + w * .34), (u, z + w * .8), (u + w * .14, z + w * .34), (u + w * .34, z + w * .2), (u + w / 2, z)]) + auf(u, z + w * .72, .4, .55, H, 'o') + auf(u, z + w * .3, w * .16, w * .2, 'dh', 'o')
    def fug(L, lo=(), z1=6.9): return fugen(np.arange(1.9, z1, .62), L, lo)
    ban = [ges(.8), ges(2.6), ges(7.1), ges(7.5), ges(11.5), ges(13.1), ges(zt - .8), ges(zt - .15)]
    def achse(u, gross, balk=True):       # eine Fensterachse der Flügel: Keller, Erdgeschoss, zwei Obergeschosse
        w = 2.2 if gross else 1.6; t = [*fe(u, .5, 1.5, 1.45, 's', 2, None, False), *fe(u, 3.4, 1.9, 3., 'b', 2), *fe(u, 8.1, w, 2.95, 'b', 3 if gross else 2), *fe(u, 13.6, w, 2.75, 'b', 3 if gross else 2)]
        if gross: t += relief_(u, 11.75, 3.7, 1.15, 'dh', H) + [q for k in (-1, 1) for q in auf(u + k * 1.95, 13.1, .34, 4.4, H) + auf(u + k * 1.95, 17.1, .55, .4, H)] + (auf(u, 7.05, 3.3, .85, H) + [q for k in range(5) for q in auf(u + (k - 2) * .55, 7.2, .34, .5, 'dh')] if balk else [])
        return t
    def wand_(n, rand=0., start=True): return lambda L: [*ban, *fug(L, [(rand + (L - 2 * rand) * (i + .5) / n, 2.8) for i in range(n)])] + [q for i in range(n) for q in achse(rand + (L - 2 * rand) * (i + .5) / n, (i % 2 == 0) == start)]
    def frei(M, n, P, z0, kern=D, teile=(), rand=H, dick=.8, kopf=True):      # freistehender Giebel: M Mitte im Grundriss, n nach außen, P halber Umriss [(x, z)…] von der Traufe zur Spitze
        M, n = np.array(M, float), np.array(n, float); w = max(p[0] for p in P); u = np.array([n[1], -n[0]]); a, b = M - u * w, M + u * w
        if not _aus(a, b, n): u = -u; a, b = b, a
        zm = max(p[1] for p in P); pr = [(w - x, zm - z) for x, z in P] + [(w + x, zm - z) for x, z in P[::-1]]; q = [pr[0]]
        for p in pr[1:]:
            if math.dist(p, q[-1]) > 1e-3: q.append(p)
        L = 2 * w; B.wand(a, b, z0, zm, kern, teile, q + [(L, zm - z0), (0, zm - z0)]); zu = min(p[1] for p in P); B.wand(b - n * dick, a - n * dick, zu - .4, zm, kern, [], [(L - x, y) for x, y in q[::-1]] + [(L, zm - zu + .4), (0, zm - zu + .4)])
        Q = [(*(a + u * x), zm - y) for x, y in q]
        for p, r in zip(Q, Q[1:]): B.f([p, r, (*(np.array(r[:2]) - n * dick), r[2]), (*(np.array(p[:2]) - n * dick), p[2])], rand); B.f([p, r, (*(np.array(r[:2]) - n * dick), r[2]), (*(np.array(p[:2]) - n * dick), p[2])][::-1], rand)
        B.leiste([(x + n[0] * .04, y + n[1] * .04, z - .16) for x, y, z in Q], .34, .2, rand, (*n, 0)); B.leiste([(x - n[0] * dick / 2, y - n[1] * dick / 2, z + .05) for x, y, z in Q], dick + .3, .16, rand)
        if kopf: c = M - n * dick / 2; B.dreh(*c, [(zm, .45), (zm + .35, .36), (zm + .6, .55), (zm + 1., .5), (zm + 1.3, .16), (zm + 1.9, .04)], rand, 8)
        return a, b, u
    def obelisk(x, y, z, h, b=.7): B.kasten(x - b * .7, y - b * .7, z, b * 1.4, b * 1.4, h * .22, H); B.pyramide([(x - b / 2, y + b / 2), (x + b / 2, y + b / 2), (x + b / 2, y - b / 2), (x - b / 2, y - b / 2)], z + h * .22, (x, y, z + h), H, 0)
    def dach2(M, n, w, z0, zf, tief, zv=None):       # Querdach hinter einem Giebel
        M, n = np.array(M, float), np.array(n, float); u = np.array([n[1], -n[0]]); zv = zf if zv is None else zv
        for k in (-1, 1): f = [(*(M + u * k * w - n * .3), z0), (*(M - n * .3), zf), (*(M - n * tief), zf), (*(M + u * k * w - n * tief), z0)]; B.f(f, S); B.f(f[::-1], S)
        B.leiste([(*(M - n * .4), zf), (*(M - n * tief), zf)], .32, .12, S)
    def steingaube(p, n, z=zt - .1, b=3., tief=5.6):       # Zwerchhaus: Quaderrahmen, Bogenfenster, geschweifter Aufsatz, Voluten
        P = [(b / 2, z), (b / 2, z + 2.9), (b / 2 + .12, z + 2.95), (b / 2 + .12, z + 3.2), (b * .36, z + 3.4), (b * .27, z + 4.1), (b * .25, z + 4.9), (b * .31, z + 5.), (b * .31, z + 5.25), (b * .16, z + 5.7), (0, z + 6.3)]
        a, c, u = frei(p, n, P, z, D, [*fe(b / 2, z + .5, 1.35, 2.1, 'b', 2, None, True), *relief_(b / 2, z + 3.35, 1.1, 1.2, 'dh', H), *auf(.2, z, .36, 2.9, H), *auf(b - .2, z, .36, 2.9, H), ges(z + 3.05)], H, .5); n = np.array(n, float); p = np.array(p, float)
        for q, k in ((a, -1), (c, 1)):
            f = [(*q, z), (*(q - n * tief), z), (*(q - n * tief), z + 2.9), (*q, z + 2.9)]; B.f(f, D); B.f(f[::-1], D); v = np.array(q) + u * k * .32; B.dreh(*v, [(z, .42), (z + .5, .46), (z + 1.1, .3), (z + 1.5, .34), (z + 1.8, .1)], H, 7)
        dach2(p, n, b / 2 + .2, z + 2.75, z + 4.7, tief)
    def holzgaube(p, n, z=zt + .15, b=2.6, tief=4.6):       # Holzgaube mit drei Fenstern, Ziegeldach und Kupferspitze
        n = np.array(n, float); p = np.array(p, float) - n * .25; u = np.array([n[1], -n[0]]); a, c = p - u * b / 2, p + u * b / 2; a, c = (a, c) if _aus(a, c, n) else (c, a)
        B.wand(a, c, z, z + 3., 'dach' if False else 'holz', [q for i in range(3) for q in fen(b * (i + .5) / 3, z + .25, b / 3 - .22, 1.25, 'r', 1, 2, 'ws')] + lin([(b * .5, z + 2.3), (b * .3, z + 1.8)]) + lin([(b * .5, z + 2.3), (b * .7, z + 1.8)]), [(0, 1.3), (b / 2, 0), (b, 1.3), (b, 3.), (0, 3.)])
        for q in (a, c): f = [(*q, z), (*(q - n * tief), z), (*(q - n * tief), z + 1.7), (*q, z + 1.7)]; B.f(f, 'holz'); B.f(f[::-1], 'holz')
        dach2(p + n * .5, n, b / 2 + .35, z + 1.5, z + 3.15, tief); B.dreh(*(p + n * .1), [(z + 3.1, .2), (z + 3.4, .28), (z + 3.7, .1), (z + 5.4, .02)], K, 6)
    def reiter(x, y, z, r=.9, h=5.):        # Dachreiter aus Kupfer
        O = B.ecke(x, y, r)[::-1]; B.zug(O, z, z + h * .3, K, lambda i, L: lam(L / 2, z + .3, L * .6, h * .2, 'b')); B.dreh(x, y, [(z + h * .3, r * 1.3), (z + h * .36, r * 1.25), (z + h * .5, r * .75), (z + h * .56, r * .4), (z + h * .7, r * .16), (z + h, .03)], K, 8)
    def krone(x, y, z, r=.55): B.dreh(x, y, [(z, r), (z + .3, r * 1.15), (z + .5, r * .7), (z + 1., r * .95), (z + 1.4, r * .8), (z + 1.8, r * .2), (z + 2.2, .04)], H, 8)
    # ================= Seitenflügel West und Ost =================
    xo, xi, yA, yB = 64.4, 51.2, -33.8, 32.; xf = 57.6; yR = (-8.6, 6.6)
    for s in (-1, 1):
        X = lambda v: s * v; kant = lambda p, q: (p, q) if s < 0 else (q, p)
        for a, b in ((yA + 13., yR[0]), (yR[1], yB - 13.)): B.wand(*kant((X(xo), a), (X(xo), b)), 0, zt, D, [wand_(3, .3)])
        # Risalit mit Zwillingsgiebel
        xr = xo + 1.1; m = sum(yR) / 2; l = yR[1] - yR[0]; B.wand(*kant((X(xr), yR[0]), (X(xr), yR[1])), 0, zt + .6, D, [lambda L: [*ban, *fug(L, [(L * k, 3.2) for k in (.17, .5, .83)]), *[q for k in (.17, .83) for q in achse(L * k, True)], *tuer(L / 2, .2, 2.4, 5., 'b', 'holz'), *[q for k in (.3, .7) for q in bogen(L / 2, .2, 2.4, 5., k)], *zier(L / 2, 5.3, 3.), *[q for k in (-1.15, 1.15) for z, h in ((8.1, 3.), (13.4, 3.1)) for q in fe(L / 2 + k, z, 1.5, h, 'b', 2, 'hi')]]]); [B.wand(*((p, q) if (v == yR[0]) == (s < 0) else (q, p)), 0, zt + .6, D, [ges(.8), ges(7.1), ges(7.5), ges(zt - .15)]) for v in yR for p, q in (((X(xo - .3), v), (X(xr), v)),)]
        for k in (-1, 1):
            y = m + k * l / 4; w = l / 4; frei((X(xr), y), (s, 0), [(w, zt + .5), (w, zt + 2.), (w * .86, zt + 2.2), (w * .74, zt + 4.2), (w * .5, zt + 6.6), (w * .42, zt + 8.4), (w * .5, zt + 8.6), (w * .5, zt + 9.), (w * .26, zt + 10.4), (0, zt + 11.2)], zt + .4, D, [*[q for v in (-.9, .9) for q in fe(w + v, zt + 1.7, 1.2, 2.5, 'b', 2)], *fe(w, zt + 6., .9, 1.7, 'b', 1, None, False), ges(zt + 5.2), ges(zt + 1.2)]); dach2((X(xr), y), (s, 0), w, zt + 1.4, zt + 9., 9.)
        for y in (yR[0], m, yR[1]): B.kasten(X(xr) - .7 if s > 0 else X(xr) - .5, y - .6, 0 if y != m else zt - .9, 1.2, 1.2, zt + .5 if y != m else 1.4, H); obelisk(X(xr) + (-.1 if s > 0 else .1), y, zt + .5, 5.2)
        for y in (yA + 13., yB - 13.): B.kasten(X(xo) - .35, y - .3, 0, .7, .6, zt - .1, H)
        for y in (-18.6, -12.2, 10.2, 16.4): steingaube((X(xo), y), (s, 0))
        for y in (-15.4, 13.3): holzgaube((X(xo), y), (s, 0))
        B.wand(*kant((X(xi), yB), (X(xi), yA))[::1], 0, zt, 'plg'); B.sattel(min(X(xo), X(xi)), max(X(xo), X(xi)), yA + .6, yB - .6, zt, zW, S, .45, False)
        # ---- Eckpavillons: Giebel nach Norden und Süden, dreiseitiger Erker ----
        for y, sy in ((yA, -1), (yB, 1)):
            w = (xo - xi) / 2 + .1; M = (X((xo + xi) / 2), y); n = (0, sy); L = 2 * w
            te = [*ban, *fug(L, [(L / 2, 6.8)]), *[q for k in (-1.7, 1.7) for q in fe(w + k, .5, 1.6, 1.45, 's', 2, None, False) + fe(w + k, 3.3, 1.9, 3.1, 'b', 3)], *[q for k in (-5.3, 5.3) for q in relief_(w + k, 11.8, 1.5, 1.1, 'dh', H) + auf(w + k * 1.13, 7.6, .5, 10.7, H)], *fe(w, zt + 1.9, 1.9, 2.9, 'b', 3), *zier(w, zt + 5.1, 3.4), *[q for k in (-1.55, 1.55) for q in auf(w + k, zt + 1.6, .4, 3.8, H) + auf(w + k, zt + 5.2, .6, .4, H)], ges(zt + 1.3), ges(zt + 9.)]
            frei(M, n, [(w, zt), (w, zt + 2.), (w * .9, zt + 2.1), (w * .82, zt + 3.2), (w * .66, zt + 5.4), (w * .5, zt + 7.6), (w * .4, zt + 9.8), (w * .4, zt + 10.3), (w * .48, zt + 10.4), (w * .48, zt + 10.8), (w * .3, zt + 10.9), (w * .27, zt + 12.6), (w * .34, zt + 12.7), (w * .34, zt + 13.), (w * .14, zt + 13.6), (0, zt + 14.2)], 0, D, te); B.dreh(M[0], y + sy * .1, [(zt + 11.1, .02), (zt + 11.12, .5), (zt + 11.5, .55), (zt + 12.1, .3), (zt + 12.4, .05)], 'brz', 8)
            for k in (-1, 1): obelisk(M[0] + k * w * .86, y - sy * .4, zt + 2., 5.6); B.kasten(M[0] + k * (w - .1) - .55, y - .5, 0, 1.1, 1., zt + 1.9, H)
            for k in (-1, 1): a, b = (M[0] + k * w, y), (M[0] + k * w, y - sy * 13.); f = (a, b) if (sy > 0) == (k > 0) else (b, a); B.wand(f[0], f[1], 0, zt + .1, D, [wand_(3, .4)] if k == s else [ges(zt - .15)])
            E = [(M[0] - 3.4, y), (M[0] - 1.9, y + sy * 1.5), (M[0] + 1.9, y + sy * 1.5), (M[0] + 3.4, y)]; E = E if sy > 0 else E[::-1]
            B.zug(E, 7.4, zt + .2, D, lambda i, q: [ges(8.), ges(11.5), ges(13.1), ges(zt - .7), *(kreuz(q / 2, 8.5, 2.4, 2.7, 3) + relief_(q / 2, 11.75, 3.2, 1.15, 'dh', H) + fe(q / 2, 13.7, 2.4, 2.8, 'b', 3, 'hi', False) if q > 3 else kreuz(q / 2, 8.5, 1., 2.7, 1) + relief_(q / 2, 11.75, 1.7, 1.1, 'dh', H) + fe(q / 2, 13.7, 1.1, 2.6, 'b', 1, None, False))], False)
            B.f([(*p, zt + .2) for p in E], 'rf'); B.balustrade(E, zt + .2, 1., H, .4, False); q = [(*p, 7.4) for p in E]; c = (M[0], y, 5.2); [B.f([q[i], c, q[i + 1]], H) for i in range(3)]; B.leiste([(*p, 7.5) for p in E], .5, .4, H)
    [reiter(x, y, z, .9, 6.) for x, y, z in ((-57.6, -1., zW + .4), (57.4, -1., zW + .4), (-56.8, 20.6, zW - .6), (54.4, 23., 26.), (-28.4, 27.8, zS - .6), (-28., -23.8, zN - .6), (27.8, -23.4, zN - .6), (47.2, -23.4, zN - .6))]
    # ================= Nordflügel =================
    yn, yni = -32.3, -19.4
    for s in (-1, 1):
        a, b = sorted((s * 20.9, s * xi)); B.wand((b, yn), (a, yn), 0, zt, D, [wand_(7, .25)]); e = (b - a - .5) / 7
        for i in range(7): x = b - .25 - e * (i + .5); (steingaube if i % 2 == 0 else holzgaube)((x, yn), (0, -1))
        B.sattel(min(s * 13.8, s * xf), max(s * 13.8, s * xf), yn, yni, zt, zN, S, .45)
    # ---- Mittelbau: Wand zwischen den Rundtürmen, großer Giebel ----
    yg = -35.2; XG = 14.2; zc = 17.6
    def mitte_n(L):
        m = L / 2; t = [ges(7.1), ges(7.5), ges(11.5), ges(13.1), ges(zc - .7), ges(zc), ges(.8, 0, m - 10.6), ges(.8, m + 10.6, L), *fug(L, [(m - 12.3, 3.2), (m, 21.), (m + 12.3, 3.2)])]
        for k in (-12.2, -7., 7., 12.2): t += (fe(m + k, 3.2, 2.3, 3.4, 'b', 3) + fe(m + k, .5, 1.4, 1.2, 'r', 2, None, False) if abs(k) > 9 else []) + fe(m + k, 8.6, 2.2, 2.7, 'b', 3) + relief_(m + k, 11.75, 4., 1.15, 'dh', H) + fe(m + k, 13.8, 2.2, 2.7, 'b', 3)
        t += [*fe(m, 8.6, 4.2, 4.6, 'b', 4, 'hi', True), *[q for k in (-4.45, 4.45, -9.6, 9.6) for q in auf(m + k, 7.6, .6, 10., H)]]
        return t
    B.wand((XG, yg), (-XG, yg), 0, zc + .3, D, [mitte_n]); [B.wand(p, q, 0, zc + .3, D) for p, q in (((XG, yn + 1.), (XG, yg)), ((-XG, yg), (-XG, yn + 1.)))]
    B.sattel(-XG, XG, yg + .4, yni, zc + .3, 31., S, .5); [B.f([(k * XG, yg + .4, zc + .3), (k * XG, yni, zc + .3), (k * XG, (yg + .4 + yni) / 2, 31.)][::k], D) for k in (-1, 1)]
    GP = [(8.7, zc), (8.7, 21.7), (8.1, 22.3), (7.2, 23.7), (6.3, 25.3), (5.5, 27.1), (4.9, 28.9), (4.6, 30.1), (4.4, 30.2), (4.4, 33.9), (4.9, 34.), (4.9, 34.5), (3.7, 34.6), (3.6, 36.4), (3., 36.9), (2.7, 38.), (2.7, 39.3), (3.1, 39.4), (3.1, 39.8), (1.9, 40.), (1.7, 41.3), (1., 41.9), (0, 43.)]
    w = 8.7; gt = [ges(20.5, 0, 2 * w), ges(28.7), ges(34.), *relief_(w - 6.4, 18.3, 3.6, 2.1, 'dh', H, 5), *relief_(w + 6.4, 18.3, 3.6, 2.1, 'dh', H, 9), *[q for k in (-3.1, 3.1) for z in np.arange(20.7, 25., .62) for q in auf(w + k, z, 1. if int(z * 2) % 2 else .8, .5, H)],
        *fen(w, 20.8, 2., 3.9, 'b', 2, 4, H, 'hi', .16), *[q for k in (-1.95, 1.95) for q in fen(w + k, 20.8, 1.3, 3.2, 'b', 1, 3, H, 'hi', .16) + bogen(w + k, 20.8, 1.3, 3.2, .3)], *bogen(w, 20.8, 2., 3.9, .32), *bogen(w, 20.8, 2., 3.9, .65), *auf(w, 25., .7, 1.1, H, 'o'), *[q for k in (-1.7, 1.7) for q in auf(w + k, 28.0, .9, .8, H)], *auf(w, 27.7, 4., .4, H),
        *[q for k in (-1, 1) for z in (24.4, 27.) for q in fen(w + k * 2.9, z, .28, 1., 'r', 1, 1, H, 'off')], *[q for k in (-3.3, 3.3) for q in auf(w + k, 29.3, 1.7, 4., 'dh', 'b')], {'c': 'dark', 's': [{'p': [(w + x, 34.9 + y) for x, y in _o(2., 3.4)]}]}, *bogen(w, 34.9, 2., 3.4, .3), ges(38.8), *relief_(w, 39.9, 2., 1.2, 'dh', H, 3)]
    frei((0, yg - .1), (0, -1), GP, zc - .1, D, gt, H, 1.2, False); f_ = [(9., 23.4), (0, 35.9)]
    for k in (-1, 1):
        for (xa, za_), (xb, zb_) in zip([(8.75, 21.3), (4.7, 29.7)], [(4.7, 29.7), (0, 35.9)]): f = [(k * xa, yg + .3, za_), (k * xb, yg + .3, zb_), (k * xb, yni - 3., zb_), (k * xa, yni - 3., za_)]; B.f(f, S); B.f(f[::-1], S)
    B.leiste([(0, yg + 1., 35.9), (0, yni - 3., 35.9)], .36, .14, S); [B.f([(-8.75, yni - 3., 21.3), (8.75, yni - 3., 21.3), (4.7, yni - 3., 29.7), (0, yni - 3., 35.9), (-4.7, yni - 3., 29.7)][::k], S) for k in (1, -1)]
    B.uhr((0, yg - .3, 31.35), (0, -1, 0), 1.75, 'uhrd', True, 'gold'); B.leiste([(2.12 * math.cos(q), yg - .28, 31.35 + 2.12 * math.sin(q)) for q in np.linspace(0, 2 * pi, 41)[:-1]], .34, .16, 'gold', (0, -1, 0), True); B.leiste([(2.42 * math.cos(q), yg - .2, 31.35 + 2.42 * math.sin(q)) for q in np.linspace(0, 2 * pi, 41)[:-1]], .24, .2, H, (0, -1, 0), True)
    B.dreh(0, yg - .25, [(35.5, .72), (35.7, .66), (36.2, .5), (36.8, .4), (37.1, .1)], 'brz', 14); B.kasten(-1.3, yg - .7, 34.5, 2.6, .7, .3, H); [B.saeule(k * 1.75, yg - .35, 34.6, 38.7, .22, H) for k in (-1, 1)]
    for k in (-1, 1):
        plastik(B, 'figur', k * 3.3, yg - .45, 29.3, 3.1, (0, -1), H); B.kasten(k * 3.3 - .55, yg - .8, 28.9, 1.1, .8, .4, H); plastik(B, 'figur', k * 2.6, yg - .4, 34.6, 2.5, (0, -1), H); obelisk(k * 4.5, yg + .4, 34.6, 2.6, .5); obelisk(k * 2.9, yg + .4, 39.8, 2.4, .45); krone(k * 6.3, yg + .3, 25.3, .5)
        B.balustrade([(k * 1.95 + .75, yg - .6), (k * 1.95 - .75, yg - .6)], 20.6, .95, H, .3, False)
        x = k * 9.6; B.kasten(x - 1.15, yg - .55, zc - 1.2, 2.3, 2.3, 7.9, D, H); [B.leiste([(x - 1.15, yg - .55, z), (x + 1.15, yg - .55, z), (x + 1.15, yg + 1.75, z), (x - 1.15, yg + 1.75, z)], .3, .22, H, None, True) for z in (zc + .1, 21.6, 24.2)]      # Ecktürmchen mit Kupferhaube
        for n, p in (((0, -1), (x, yg - .56)), ((k, 0), (x + k * 1.16, yg + .6))): u = np.array([n[1], -n[0]]); q = [(*(np.array(p) + np.array(n) * .03 + u * a), z) for a, z in ((-.42, 22.), (.42, 22.), (.42, 23.8), (-.42, 23.8))]; B.f(q, 'dark'); B.f(q[::-1], 'dark')
        for (z0, r0), (z1, r1) in zip([(24.3, 1.55), (24.7, 1.35), (25.5, .75), (26.6, .32), (30.8, .03)], [(24.7, 1.35), (25.5, .75), (26.6, .32), (30.8, .03)]): A, C = [[(x - r, yg + .6 + r, z), (x + r, yg + .6 + r, z), (x + r, yg + .6 - r, z), (x - r, yg + .6 - r, z)] for r, z in ((r0, z0), (r1, z1))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], K) for i in range(4)]
        [B.dreh(x + a * 1.35, yg + .6 + b * 1.35, [(24.5, .16), (25.2, .12), (25.9, .02)], K, 6) for a in (-1, 1) for b in (-1, 1)]
    plastik(B, 'figur', 0, yg + .3, 42.9, 1.9, (0, -1), H)
    # ---- Altan: drei Bögen auf fünf Stufen, Balkon, Baldachin mit Kupferhaube ----
    XA, yb = 10.4, -40.2; za = 8.3; tief = yg - yb; o = lambda u, w, h: [(u + x, z) for x, z in _o(w, h)]; BG = ((-6.9, 3.5, 5.3), (0, 4.7, 5.6), (6.9, 3.5, 5.3))
    for i in range(6): e = .36 * i; B.prisma([(-XA - 1. - e, yg + .2), (XA + 1. + e, yg + .2), (XA + 1. + e, yb - 1.1 - e), (-XA - 1. - e, yb - 1.1 - e)], 0, T0 - .15 * i, 'dh', 'pave' if i == 0 else 'dh')
    B.loch((XA, yb), (-XA, yb), T0, [(0, 0), (2 * XA, 0), (2 * XA, za - T0), (0, za - T0)], [o(XA - k, w, h) for k, w, h in BG], 1.3, D)
    for p, q in (((XA, yg), (XA, yb)), ((-XA, yb), (-XA, yg))): B.loch(p, q, T0, [(0, 0), (tief, 0), (tief, za - T0), (0, za - T0)], [o(tief / 2, 2.9, 5.)], 1.2, D)
    for k, w, h in BG:
        for g, br in ((.14, .24), (.55, .5)): P = _o(w + 2 * g, h + g); B.leiste([(k + x, yb - .04, T0 + z) for x, z in P[1:] + P[:1]], br, .14 if g < .3 else .2, H, (0, -1, 0))
        B.kasten(k - .34, yb - .4, T0 + h - .1, .68, .4, 1.05, H); r = 1.; B.dreh(k, yb + tief * .55, [(6., .05), (5.9, .32), (5.2, .4), (4.9, .1)], 'lampe', 8); B.stab((k, yb + tief * .55, 6.), (k, yb + tief * .55, 7.4), .03, 'iron', 5)
    for x in (-10., -4.4, 4.4, 10.): B.kasten(x - .7, yb - .45, T0, 1.4, .5, za - T0, H); [B.leiste([(x - .72, yb - .47, T0 + z), (x + .72, yb - .47, T0 + z)], .05, .04, 'dh', (0, -1, 0)) for z in np.arange(.6, 7., .6)]; B.kasten(x - .85, yb - .6, 4.9, 1.7, .65, .3, H); B.dreh(x, yb - .3, [(9.4, .5), (9.7, .62), (10.1, .45), (10.4, .1)], H, 9)
    B.f([(XA, yg, 7.5), (XA, yb, 7.5), (-XA, yb, 7.5), (-XA, yg, 7.5)], 'pl'); [B.leiste([(x, yb, 7.4), (x, yg, 7.4)], .8, .5, H, (0, 0, -1)) for x in (-4.4, 4.4)]; B.prisma([(-XA - .35, yg), (XA + .35, yg), (XA + .35, yb - .55), (-XA - .35, yb - .55)], za - .35, za, H, 'pave')
    B.wand((XA - 1., yg - .05), (-XA + 1., yg - .05), T0, 7.4, D, [lambda L: [*[q for k, w, h in BG for q in ([*auf(L / 2 - k, T0, w * .92, h * .98, H, 'b'), {'c': 'dark', 's': [{'p': [(L / 2 - k + x, T0 + .05 + y) for x, y in _o(w * .78, h * .9)]}]}, *([*fen(L / 2 - k, T0 + .1, 2.6, 3., 'r', 2, 1, 'gold', 'hi'), *auf(L / 2 - k, T0 + 3.15, 3.4, .2, 'gold'), *fen(L / 2 - k, T0 + 3.4, 3., 1.5, 'r', 4, 2, 'iron', 'hi')] if k == 0 else [q for i in range(7) for q in lin([(L / 2 - k + (i - 3) * .36, T0 + .1), (L / 2 - k + (i - 3) * .36, T0 + 4.2)])] + lin([(L / 2 - k - 1.2, T0 + 2.4), (L / 2 - k + 1.2, T0 + 2.4)]))])]]])
    [B.balustrade(q, za, 1., H, .34, False) for q in ([(XA + .1, yg), (XA + .1, yb - .3), (4.9, yb - .3)], [(-4.9, yb - .3), (-XA - .1, yb - .3), (-XA - .1, yg)], [(3.7, yb - .55), (-3.7, yb - .55)])]; B.prisma([(-3.9, yb), (3.9, yb), (3.9, yb - .8), (-3.9, yb - .8)], za - .5, za, H)
    [B.f([(x0, yb - .5, z0), (x1, yb - .5, z0), (x1, yb - .8, z1), (x0, yb - .8, z1)][::-1], H) for x0, x1, z0, z1 in ((-3.4, 3.4, 7.1, 7.85),)]; [B.dreh(x, yb - .55, [(6.9, .1), (7.2, .3), (7.6, .34), (7.8, .2)], H, 8) for x in np.linspace(-2.8, 2.8, 7)]
    for k in (-1, 1):         # Standfiguren auf Säulen, Löwen auf den Treppenwangen
        x = k * (XA + .5); B.kasten(x - .8, yb - .9, T0, 1.6, 1.6, 3.1, H); B.saeule(x, yb - .1, T0 + 3.1, 11.4, .5, H); plastik(B, 'figur', x, yb - .1, 11.4, 3.4, (k * .25, -1), 'dh'); x = k * (XA + .3); B.kasten(x - 1.05, yb - 3.2, .1, 2.1, 2.3, 1.15, H); B.kasten(x - 1.15, yb - 3.3, 1.2, 2.3, 2.5, .15, H); plastik(B, 'loewe', x, yb - 1.8, 1.35, 2.35, (k * .15, -1), 'st')
    yf, yh = yb + .15, yg; ze = 14.; bw = 4.15
    for x in (-bw, bw): B.kasten(x - .5, yf - .5, za, 1., 1., ze - za, D); B.kasten(x - .65, yf - .65, za, 1.3, 1.3, 1.1, H); B.kasten(x - .62, yf - .62, ze - .7, 1.24, 1.24, .7, H); B.kasten(x - .4, yh - .5, za, .8, .6, ze - za, D)
    for x in (-2.15, 2.15): B.kasten(x - .5, yf - .5, za, 1., 1., 1., H); B.saeule(x, yf, za + 1., ze, .36, H)
    B.zug([(bw + .55, yh), (bw + .55, yf - .55), (-bw - .55, yf - .55), (-bw - .55, yh)], ze, 16.4, H, lambda i, L: [ges(ze + .35), ges(ze + .7), ges(16.2), *(relief_(1.15, ze + .85, 1.5, 1.15, 'dh', H, 2) + relief_(L - 1.15, ze + .85, 1.5, 1.15, 'dh', H, 4) if L > 7 else relief_(L / 2, ze + .85, 2.6, 1.15, 'dh', H, 6))], False); B.f([(bw + .5, yh, ze), (bw + .5, yf - .5, ze), (-bw - .5, yf - .5, ze), (-bw - .5, yh, ze)], 'pl')
    P = [(2.7, ze + .5), (2.7, 16.1), (2.9, 16.2), (2.75, 16.7), (2.1, 17.5), (1.3, 18.2), (.6, 18.9), (0, 20.)]; frei((0, (yf + yh) / 2 - .1 - ((yh - yf) / 2 + .7) * 1.12 - .12), (0, -1), P, ze + .4, H, [*relief_(2.9, ze + .75, 3.6, 2.7, 'dh', H, 8), *auf(2.9, 17.6, .9, 1.1, 'dh', 'o'), *auf(2.9, 17.75, .5, .8, H, 'o')], H, 1.5, True)
    yc = (yf + yh) / 2 - .1; ry = (yh - yf) / 2 + .7; pr = [(1.12, 16.35), (1.08, 16.55), (1.0, 17.3), (.92, 18.2), (.80, 19.1), (.62, 19.9), (.40, 20.5), (.22, 21.2), (.11, 22.1), (.08, 22.8)]
    for (r0, z0), (r1, z1) in zip(pr, pr[1:]): A, C = [[(-(bw + .55) * r, yc + ry * r, z), ((bw + .55) * r, yc + ry * r, z), ((bw + .55) * r, yc - ry * r, z), (-(bw + .55) * r, yc - ry * r, z)] for r, z in ((r0, z0), (r1, z1))]; [B.f([A[i], A[(i + 1) % 4], C[(i + 1) % 4], C[i]], K) for i in range(4)]; [B.leiste([A[i], C[i]], .22, .13, K, (A[i][0], A[i][1] - yc, 4)) for i in range(4)]; [B.leiste([tuple(np.array(A[i]) + (np.array(A[(i + 1) % 4]) - A[i]) * v), tuple(np.array(C[i]) + (np.array(C[(i + 1) % 4]) - C[i]) * v)], .07, .06, K, (*(np.array(A[i][:2]) + A[(i + 1) % 4][:2] - [0, 2 * yc]), 6)) for i in range(4) for v in (.2, .4, .6, .8)]
    B.leiste([(-(bw + .55) * 1.12, yc + ry * 1.12, 16.35), ((bw + .55) * 1.12, yc + ry * 1.12, 16.35), ((bw + .55) * 1.12, yc - ry * 1.12, 16.35), (-(bw + .55) * 1.12, yc - ry * 1.12, 16.35)], .3, .3, K, None, True); B.dreh(0, yc, [(22.7, .5), (22.9, .62), (23.1, .4), (23.3, .34), (23.7, .52), (24.2, .56), (24.7, .42), (25.1, .08)], K, 9)
    # ---- Rundtürme ----
    for cx, s in ((-17.7, -1), (17.6, 1)):
        cy = -34.; r = 3.75; O = B.ecke(cx, cy, r, 16)[::-1]; f16 = 2 * r * math.tan(pi / 16)
        B.zug(O, 0, 20.3, D, lambda i, L: [ges(.8), ges(2.6), ges(6.9), ges(11.4), ges(13.1), ges(17.4), ges(17.7), *fugen(np.arange(1.2, 6.8, .62), L, [(L / 2, 1.3)] if i % 2 == 0 else []), *relief_(L / 2, 11.65, L * .96, 1.25, 'dh', H, i), *([*fen(L / 2, 3.6, .8, 2., 'b', 1, 2, R), *bogen(L / 2, 3.6, .8, 2., .2), *kreuz(L / 2, 8.2, 1., 2.6, 2), *fe(L / 2, 13.6, 1.05, 2.7, 'b', 2, None, False), *auf(L / 2, .5, .8, 1., 'dark')] if i % 2 == 0 else [*auf(.1, 7.4, .24, 9.9, H), *auf(L - .1, 7.4, .24, 9.9, H), *auf(L / 2, 18.4, .5, .9, H, 'o')])])
        B.dreh(cx, cy, [(6.9, r), (7.2, r + .55), (7.4, r + .6), (7.5, r + .1)], H, 16); B.dreh(cx, cy, [(17.3, r), (17.7, r + .45), (17.9, r + .45), (18., r + .02)], H, 16); B.dreh(cx, cy, [(19.9, r + .02), (20.2, r + .3), (20.4, r + .3), (20.45, 0)], H, 16)
        q = B.ecke(cx, cy, r + .42, 16); B.balustrade([p for p in q if (p[1] - cy) < -2.2], 7.45, .85, H, .32, False)
        rk = 2.75; B.dreh(cx, cy, [(20.4, rk), (24.3, rk)], 'dh', 8); A8 = [(cx + (r - .45) * math.cos(pi / 8 + i * pi / 4) / math.cos(pi / 8), cy + (r - .45) * math.sin(pi / 8 + i * pi / 4) / math.cos(pi / 8)) for i in range(8)][::-1]      # offene Laube mit Maßwerkbögen
        for i in range(8):
            a, b = A8[i], A8[(i + 1) % 8]; L = math.dist(a, b); B.loch(a, b, 20.45, [(0, 0), (L, 0), (L, 4.1), (0, 4.1)], [o(L / 2, L - .95, 3.5)], .5, D); B.saeule(*(np.array(a) * 1.0), 20.45, 23.1, .3, H); m_ = (np.array(a) + b) / 2; n = m_ - [cx, cy]; n /= np.linalg.norm(n); u = (np.array(b) - a) / L; B.balustrade([tuple(np.array(a) + u * .5), tuple(np.array(b) - u * .5)], 20.45, .75, H, .3, False); P = lambda x, z: (*(m_ + u * x + n * .02), z)
            [B.leiste([P(.38 * math.cos(t) + c, zz + .38 * math.sin(t)) for t in np.linspace(0, 2 * pi, 11)[:-1]], .12, .1, H, (*n, 0), True) for c, zz in ((-.42, 23.), (.42, 23.), (0, 23.5))]; B.leiste([P(-.9, 22.55), P(.9, 22.55)], .12, .1, H, (*n, 0)); w_ = L - .95 + .3; z_ = _o(w_, 3.65); B.leiste([P(x, 20.45 + z) for x, z in z_[1:] + z_[:1] if z > .8], .26, .14, H, (*n, 0))
        B.dreh(cx, cy, [(24.4, r - .4), (24.6, r), (24.9, r + .45), (25.2, r + .5)], H, 16); pf = [(25.1, r + .75), (25.5, r + .3), (26.4, 3.35), (27.6, 2.85), (29.2, 2.4), (30.8, 2.1)]; B.dreh(cx, cy, pf, K, 8); rp = lambda pf, b=.2: [B.leiste([(cx + a / math.cos(pi / 8) * math.cos(pi / 8 + i * pi / 4), cy + a / math.cos(pi / 8) * math.sin(pi / 8 + i * pi / 4), z) for z, a in pf], b, .13, K, (math.cos(pi / 8 + i * pi / 4), math.sin(pi / 8 + i * pi / 4), .5)) for i in range(8)]; rp(pf)
        [B.leiste([(cx + a * math.cos(q) - a * math.tan(pi / 8) * v * math.sin(q), cy + a * math.sin(q) + a * math.tan(pi / 8) * v * math.cos(q), z) for z, a in pf], .07, .06, K, (math.cos(q), math.sin(q), .5)) for i in range(8) for q in (i * pi / 4,) for v in (-.5, 0, .5)]
        for i in range(4): q = i * pi / 2 + pi / 4; B.gaube((cx + 2.75 * math.cos(q), cy + 2.75 * math.sin(q), 28.), (math.cos(q), math.sin(q)), .8, .7, 1., K, K, [lam(.4, 28.1, .45, .55, 'b')])
        B.dreh(cx, cy, [(30.7, 2.1), (30.9, 2.45), (31.1, 2.45), (31.15, 0)], H, 8); G8 = [(cx + 2.4 * math.cos(pi / 8 + i * pi / 4), cy + 2.4 * math.sin(pi / 8 + i * pi / 4)) for i in range(8)]; [B.leiste([(*p, z) for p in G8], .07, .06, 'iron', None, True) for z in (31.6, 32.1)]; [B.stab((*p, 31.1), (*p, 32.15), .04, 'iron', 5) for p in G8]
        B.zug(B.ecke(cx, cy, 1.65)[::-1], 31.1, 34., D, lambda i, L: [ges(33.8), *auf(.12, 31.1, .22, 2.7, H), *auf(L - .12, 31.1, .22, 2.7, H), *(auf(L / 2, 31.2, .7, 2., 'dark', 'r') if i % 2 else [])]); B.dreh(cx, cy, [(33.9, 1.7), (34.1, 2.05), (34.3, 2.05)], H, 8); pf = [(34.3, 2.15), (34.6, 1.95), (35.3, 1.65), (36.1, 1.05), (36.7, .5), (37.4, .26), (39., .14), (43.4, .04)]; B.dreh(cx, cy, pf, K, 8); rp(pf[:5], .12); B.dreh(cx, cy, [(41.2, .05), (41.4, .3), (41.7, .34), (42., .1)], 'gold', 8); B.fahne(cx, cy, 43.1, 1.1)
        q = math.atan2(-1, s * .75); n = np.array([math.cos(q), math.sin(q)]); p = np.array([cx, cy]) + n * (r + .5); u = np.array([n[1], -n[0]]); P = [(1.25, 0), (1.25, 3.2), (1., 3.9), (.4, 4.6), (0, 5.9)]; a, b, _u = frei(p, n, P, 0, H, [*tuer(1.25, .2, 1.1, 2.6, 'g', 'holz'), *bogen(1.25, .2, 1.1, 2.6, .18, 'g'), *zier(1.25, 2.9, 1.8)], H, .9, True); [B.f([(*e, 0), (*(e - n * 1.2), 0), (*(e - n * 1.2), 3.2), (*e, 3.2)][::k], H) for e in (a, b) for k in (1, -1)]      # Seitenpförtchen
    # ================= Südfront =================
    ys, yM, cX = 38., 41.5, -.3; XM = 18.4; zm = 22.8
    def seit(L): return [ges(.8), ges(2.6), ges(6.8), ges(7.6), ges(zt - .8), ges(zt - .15), *fug(L, [(L * (i + .5) / 3, 4.2) for i in range(3)], 6.6)] + [q for i in range(3) for u in [L * (i + .5) / 3] for q in [*fen(u - .7, .5, 1.1, 1.4, 'r', 2, 1, R), *fen(u + .7, .5, 1.1, 1.4, 'r', 2, 1, R), *auf(u, 1.95, 3., .2, H), *fe(u, 3.2, 3.2, 2.9, 'b', 4), *auf(u, 6.75, 4.3, .95, H), *[v for k in range(6) for v in auf(u + (k - 2.5) * .6, 6.95, .36, .55, 'dh')], *[v for k in (-1, 1) for v in auf(u + k * 1.8, 6.1, .4, .7, H)],
        *auf(u, 8., 4.3, 6.1, H, 'b'), *[v for k in (-.88, .88) for v in fen(u + k, 8.1, 1.5, 3.4, 'b', 2, 4, R, 'hi') + bogen(u + k, 8.1, 1.5, 3.4, .12)], *_luen(u, 11.75, 3.3, R), *[v for g in (.12, .4, .75) for v in bogen(u, 8.1, 3.5, 5.6, g)], *zier(u, 14., 3.6)]]
    for s in (-1, 1): a, b = sorted((s * XM + cX, s * 36.3)); B.wand((a, ys), (b, ys), 0, zt, D, [seit]); e = (b - a) / 3; B.wand(*(((s * 36.3, 34.), (s * 36.3, ys)) if s < 0 else ((s * 36.3, ys), (s * 36.3, 34.))), 0, zt, D, [ges(.8), ges(6.8), ges(7.6), ges(zt - .8)]); [steingaube((a + e * (i + .5), ys), (0, 1), zt - .1, 3.1, 6.) for i in range(3)]; [B.balustrade([(a + e * i + .2, ys - .2), (a + e * i + e / 2 - 1.7, ys - .2)], zt, .8, H, .5, False) for i in range(1, 3)]
    def mitte(L):
        us = [L / 2 + k * 10.6 for k in (-1, 0, 1)]; t = [ges(.8), ges(7.3), ges(8.2), ges(18.5), ges(18.95), ges(zm - .8), ges(zm - .1), *fug(L, [(u, 7.) for u in us], 6.8), *[q for u in us for s in (-1, 1) for k, z in enumerate(np.arange(8.6, 13.4, .62)) for q in auf(u + s * 3.25, z, 1.15 if k % 2 else .8, .42, H)]]
        for u in us:
            t += [*auf(u, T0 - .1, 6.6, 6.1, H, 'b'), {'c': 'dark', 's': [{'p': [(u + x, T0 + y) for x, y in _o(5.2, 5.4)]}]}, *fen(u, T0 + .1, 2.2, 3., 'r', 2, 1, 'gold', 'hi'), *[v for k in (-1, 1) for v in fen(u + k * 1.75, T0 + .1, 1.1, 3., 'r', 1, 1, 'holz', 'hi')], *_luen(u, T0 + 3.25, 4.6, 'holz'), *[q for k in (.15, .5, .9) for q in bogen(u, T0, 5.2, 5.4, k)], *auf(u, 5.9, .9, 1.4, H, 'o')]
            t += [*fen(u, 8.8, 5.3, 7.3, 'b', 1, 1, H, 'hi'), *_mass(u, 8.8, 5.3, 7.3, H), *[q for k in (.16, .5, .95) for q in bogen(u, 8.8, 5.3, 7.3, k)], *zier(u, 16.2, 4.)]
            t += [q for k in (-2.5, 0, 2.5) for q in fen(u + k, 19.35, 1.6, 2.1, 'r', 2, 2, R) + auf(u + k - 1.25, 19.1, .55, 2.7, H)] + auf(u + 3.75, 19.1, .55, 2.7, H) + auf(u, 19.05, 8., .2, H) + auf(u, 21.6, 8., .3, H)
        return t + [q for v in (.9, L / 2 - 5.3, L / 2 + 5.3, L - .9) for q in auf(v, 0, 1.7, 7.2, H) + auf(v, 18.9, 1.3, 3.6, H)]
    B.wand((-XM + cX, yM), (XM + cX, yM), 0, zm, D, [mitte]); [B.wand(p, q, 0, zm, D, [lambda L: [ges(.8), ges(7.3), ges(8.2), ges(18.5), ges(zm - .8), ges(zm - .1)]]) for p, q in (((-XM + cX, ys - 6.), (-XM + cX, yM)), ((XM + cX, yM), (XM + cX, ys - 6.)))]
    for i, x in enumerate((-XM + .9, -5.3, 5.3, XM - .9)):         # Wandsäulen mit Standbildern unter Baldachinen
        x += cX; B.kasten(x - .9, yM, 0, 1.8, 1., 7.6, H); B.kasten(x - .75, yM, 7.6, 1.5, 1., 1.1, H); B.saeule(x, yM + .5, 8.7, 13.9, .46, H); plastik(B, 'figur', x, yM + .5, 13.9, 2.9, (0, 1), 'dh'); B.dreh(x, yM + .45, [(17., .3), (17.2, .65), (17.7, .62), (17.8, .4), (18.4, .1)], H, 8); krone(x, yM - .3, 25.2, .42); B.kasten(x - .75, yM - .7, zm, 1.5, .8, 2.4, H)
    for k in (-1, 0, 1):        # Balkone vor den großen Fenstern, Giebel mit Figurennische
        u = cX + k * 10.6; B.prisma([(u - 4., yM), (u + 4., yM), (u + 4., yM + 1.), (u - 4., yM + 1.)], 7.55, 7.9, H); B.balustrade([(u - 4., yM + .85), (u - 1.9, yM + .85)], 7.9, .85, H, .9, False); B.balustrade([(u - 1.9, yM + .85), (u + 1.9, yM + .85)], 7.9, .85, H, .32, False); B.balustrade([(u + 1.9, yM + .85), (u + 4., yM + .85)], 7.9, .85, H, .9, False)
        for q in (-3.6, -1.5, 1.5, 3.6): B.f([(u + q - .22, yM + .85, 7.55), (u + q + .22, yM + .85, 7.55), (u + q + .22, yM + .05, 6.2), (u + q - .22, yM + .05, 6.2)][::-1], H); [B.f([(u + q + v * .22, yM, 7.55), (u + q + v * .22, yM + .85, 7.55), (u + q + v * .22, yM + .05, 6.2)][::w], H) for v in (-1, 1) for w in (-1, 1)]
        P = [(5.25, zm), (5.25, 25.), (4.6, 25.3), (3.95, 26.4), (3.35, 27.8), (2.9, 29.4), (2.6, 30.6), (2.3, 30.7), (2.3, 31.5), (2.6, 31.6), (2.6, 31.95), (1.8, 32.), (1.75, 33.), (1.1, 33.5), (.45, 34.), (0, 34.7)]; g = 5.25
        frei((u, yM - .05), (0, 1), P, zm - .1, D, [*auf(g, 23.3, 3.6, 4.9, H, 'b'), *auf(g, 23.7, 1.5, 3.4, 'dh', 'b'), *[q for i in range(9) for a in [pi * (i + .5) / 9] for q in auf(g + 1.35 * math.cos(a), 26.35 + 1.35 * math.sin(a) - .25, .42, .5, H, 'o')], *[q for v in (-1.35, 1.35) for q in auf(g + v, 23.9, .5, 2.2, H, 'o')], *auf(g, 29., 2.8, 1.6, H), *auf(g, 29.2, 2.3, 1.2, 'dh'), ges(30.9), *bogen(g, 32., 2., 1.3, .1, 'b'), *[q for v in (-3.3, 3.3) for q in fen(g + v, 24.6, .22, 1.1, 'r', 1, 1, H, 'off')]], H, .8, True)
        plastik(B, 'figur', u, yM + .25, 23.7, 2.7, (0, 1), 'dh') if k < 1 else None; B.kasten(u - .7, yM - .05, 23.2, 1.4, .7, .5, H); dach2((u, yM), (0, 1), 5.1, zm + .2, 33., 10.)
        for v in (-1, 1): B.dreh(u + v * 2.75, yM - .4, [(31.9, .02), (30.75, .02), (30.8, .3), (31.2, .34), (31.5, .1)], H, 7); B.dreh(u + v * 4.9, yM - .4, [(25., .4), (25.4, .34), (25.8, .44), (26.1, .1)], H, 7)
    yF = 31.5; zF = 34.6
    for q in ([(-XM + cX, yM + .4, zm - .4), (XM + cX, yM + .4, zm - .4), (XM + cX, yF, zF), (-XM + cX, yF, zF)], [(XM + cX, 17.6, 21.), (-XM + cX, 17.6, 21.), (-XM + cX, yF, zF), (XM + cX, yF, zF)]): B.f(q, S)
    B.leiste([(-XM + cX, yF, zF), (XM + cX, yF, zF)], .4, .14, S); B.leiste([(-XM + cX, yM + .4, zm - .4), (XM + cX, yM + .4, zm - .4)], .2, .2, K, (0, 1, 0))
    for s in (-1, 1):           # gestaffelte Schildgiebel mit Voluten und Kupfertürmchen
        x = cX + s * XM; a = yM; pr = [(yM, zm), (yM, 25.2), (39.9, 25.4), (39., 27.4), (38.3, 27.5), (38.2, 29.), (37., 29.3), (36., 31.4), (35.2, 31.5), (35.1, 33.), (34., 33.3), (33.2, 35.6), (yF + .9, 35.8), (yF - .9, 35.8), (29.8, 35.6), (28.4, 33.3), (26.6, 32.9), (25., 30.), (23.4, 29.6), (21.4, 26.8), (19.6, 26.2), (17.6, 22.6), (17.6, 21.)]
        for e, w in ((x + s * .35, s), (x - s * .35, -s)): n_ = [(e, y, z) for y, z in pr] + [(e, 17.6, 17.), (e, yM, 17.)]; B.platte((e, 0, 0), (0, 1, 0), (0, 0, 1), sg.Polygon([(y, z) for _, y, z in n_]).buffer(0), D, 0., (w, 0, 0))
        [B.f([(x + .35, *p), (x + .35, *q), (x - .35, *q), (x - .35, *p)][::k], H) for p, q in zip(pr, pr[1:]) for k in (1, -1)]; B.leiste([(x, y, z + .05) for y, z in pr], .95, .16, H); [B.dreh(x, y, [(z, .4), (z + .5, .3), (z + .9, .42), (z + 1.3, .3), (z + 1.6, .05)], H, 7) for y, z in ((40.8, 25.2), (38.4, 28.6), (35.4, 32.6), (28.6, 33.2), (24.4, 29.8))]; B.f([(x, 17.6, 0), (x, yM, 0), (x, yM, 18.), (x, 17.6, 18.)], D)
        O = B.ecke(x, yF, 1.05)[::-1]; B.zug(O, 34., 38.4, H, lambda i, L: [ges(38.2), *(auf(L / 2, 36.2, .45, 1.5, 'dark', 'b') if i % 2 else [])]); B.dreh(x, yF, [(38.4, 1.3), (38.7, 1.25), (39.4, .95), (40.2, .4), (40.7, .16), (43.4, .03)], K, 8)
        b0, b1 = sorted((x, s * 36.6)); B.sattel(b0, b1, 17.5, ys, zt, zS, S, .45); b0, b1 = sorted((s * 36., s * xf)); B.sattel(b0, b1, 17.5, 31.2, zt, 28., S, .45); [B.f([(e, 17.5, zt), (e, ys, zt), (e, (17.5 + ys) / 2, zS)][::k], D) for e in (s * 36.5,) for k in (1, -1)]
        b0, b1 = sorted((s * 45.8, s * xi)); B.wand((b0, 31.2), (b1, 31.2), 0, zt, D, [wand_(1)])
    # Terrasse mit Freitreppe und geschwungener Brüstung
    TE = [(-37.6, 37.), (-37.6, 45.6), (-24.8, 45.6), (-23.6, 48.2), (-20.2, 49.8), (-12.6, 49.8), (11., 49.8), (19., 49.8), (22.2, 48.4), (23.8, 45.8), (36.4, 45.8), (36.4, 37.)]; P_ = sg.Polygon(TE); B.zug(TE[::-1] if P_.exterior.is_ccw else TE, 0, T0, 'dh') if False else [B.f([(*a, 0), (*b, 0), (*b, T0), (*a, T0)], 'dh') for a, b in zip(TE, TE[1:])]
    for V, T, _ in felder(P_): [B.f([(*V[i], T0) for i in t], 'pave') for t in T]
    B.balustrade(TE[1:6], T0, 1., H, .5, False); B.balustrade(TE[6:11], T0, 1., H, .5, False); [B.kasten(-12.4, 49.75 + .42 * i, 0, 23.2, .44, T0 - .15 * (i + 1), H) for i in range(5)]; [B.kasten(x - .6, 49.3, 0, 1.2, 3., 1.4, H) for x in (-13., 11.4)]
    for x in np.linspace(-15., -4., 4): B.stab((x, 45.6, T0), (x, 45.6, 3.6), .04, 'zugs', 5); B.pyramide([(x - 1.6, 47.2), (x + 1.6, 47.2), (x + 1.6, 44.), (x - 1.6, 44.)], 3.1, (x, 45.6, 3.8), 'ws', 0)      # Schirme des Gartensaals
    # ================= Höfe und Mitteldeck =================
    hw = lambda n: (lambda L: [ges(7.2), ges(12.8), ges(zt - .3), *[q for i in range(n) for u in [L * (i + .5) / n] for q in [*fen(u, 2., 1.6, 3.8, 'b', 2, 4, R), *bogen(u, 2., 1.6, 3.8, .2), *fen(u, 8.2, 1.6, 3.4, 'b', 2, 3, R), *bogen(u, 8.2, 1.6, 3.4, .2), *fen(u, 13.6, 1.5, 2.8, 'b', 2, 3, R)]]])
    zd = 20.9
    for s in (-1, 1):
        E = [(s * 32., 17.5), (s * xi, 17.5), (s * xi, yni), (s * 32., yni)]; E = E if s < 0 else E[::-1]; E = [E[i] for i in (0, 1, 2, 3)]
        for i in range(4): a, b = E[i], E[(i + 1) % 4]; B.wand(a, b, 0, zt if abs(a[0] - b[0]) > 1 or abs(a[0]) > 40 else zd + .4, 'plg', [hw(4 if abs(a[0] - b[0]) > 1 else 8)])
        B.f([(-s * -xi, 17.5, .05), (s * 32., 17.5, .05), (s * 32., yni, .05), (s * xi, yni, .05)], 'pave')
        t = -s; [B.f([(s * 50.8, y, 17.), (s * 55., y, 17.), (s * 55., y, 21.4), (s * 50.8, y, 21.4)][::k], 'plg') for y in (8.6, -10.8) for k in (1, -1)]; q = [(s * xi, 8.6), (s * 46.6, 8.6), (s * 46.6, -10.8), (s * xi, -10.8)]; q = q if t > 0 else q[::-1]; B.zug(q, 0, 21.4, 'plg', lambda i, L: [*hw(4 if L > 8 else 1)(L), *(reihe(4, 17.6, 1.5, 2.6, 'b', .8, nx=2, r=R)(L) if L > 8 else [])], False); m = -1.1
        for v in (1, -1): y = m + v * 10.; [B.f([(s * 57., y, 21.3), (s * 46.2, y, 21.3), (s * 49.6, m, 31.4), (s * 57., m, 31.4)][::k], S) for k in (1, -1)]
        [B.f([(s * 46.2, m + 10., 21.3), (s * 46.2, m - 10., 21.3), (s * 49.6, m, 31.4)][::k], S) for k in (1, -1)]; [B.f([(s * 57., m + 10., 21.3), (s * 57., m - 10., 21.3), (s * 57., m, 31.4)][::k], S) for k in (1, -1)]
        for y in (-9.4, 7.2): O = B.ecke(s * 47.2, y, 2.)[::-1]; B.zug(O, 0, 21.6, 'plg', lambda i, L: [ges(7.2), ges(12.8), ges(21.4), *[q for z in (3., 9., 14.6) for q in fen(L / 2, z, .8, 2.6, 'b', 1, 3, R)]]); B.dreh(s * 47.2, y, [(21.6, 2.3), (22., 2.45), (22.6, 2.4), (24.2, 1.7), (25.2, .7), (26., .3), (28.4, .03)], K, 8)
        O = B.ecke(s * 41., -19.6, 2.8)[::-1]; B.zug(O, 0, 20.4, 'plg', lambda i, L: [ges(7.2), ges(12.8), *[q for z in (3., 9., 14.6) for q in fen(L / 2, z, 1., 2.6, 'b', 1, 3, R)]]); B.pyramide(B.ecke(s * 41., -19.6, 2.8), 20.4, (s * 41., -20.4, 26.4), S, .4)
        B.sattel(min(s * 32.2, s * 29.), max(s * 32.2, s * 29.), yni, 17.5, zd, 23.6, S, .3, False)
    B.f([(-32., 18.2, zd), (32., 18.2, zd), (32., yni - .4, zd), (-32., yni - .4, zd)], 'rf'); [B.wand(p, q, 15., zd + .5, 'plg') for p, q in (((-32., 17.8), (32., 17.8)),)]
    B.f([(-32., 17.6, 12.), (32., 17.6, 12.), (32., 17.6, 21.2), (-32., 17.6, 21.2)][::-1], D)
    # Glaspyramide (Ostdeck), Technik
    gx0, gx1, gy0, gy1 = 18.6, 27.4, -7.4, 5.6; gx, gz = (gx0 + gx1) / 2, 24.6; B.zug([(gx0, gy1), (gx1, gy1), (gx1, gy0), (gx0, gy0)], zd, zd + .9, 'zugd'); r0, r1 = gy0 + 4.4, gy1 - 4.4
    for q in ([(gx0, gy1), (gx1, gy1), (gx, r1)], [(gx1, gy1), (gx1, gy0), (gx, r0), (gx, r1)], [(gx1, gy0), (gx0, gy0), (gx, r0)], [(gx0, gy0), (gx0, gy1), (gx, r1), (gx, r0)]): B.f([(*p, zd + .9 if p[0] != gx else gz) for p in q], 'glh', .4)
    for y in np.linspace(gy0, gy1, 10): t = min(max(y, r0), r1); [B.leiste([(x, y, zd + .95), (gx, t, gz + .05)], .1, .08, 'ws', (x - gx, 0, 4)) for x in (gx0, gx1)]
    B.kasten(16., -18.8, zd, 5., 4.4, 3.4, 'zugs', 'rf'); [B.kasten(15.4 + 3.6 * i, y, zd, 2.6, 2.2, 1.3, 'zugd') for i in range(2) for y in (9.4, 13.)]; B.kasten(-27.4, 10.6, zd, 11.6, 6.6, .4, 'be'); [B.stab((-27., y, zd + 1.2), (-16.4, y, zd + 1.2), .28, 'zugs', 8) for y in (11.6, 13.2, 14.8)]; [B.kasten(-16. , -2.6 + 2.3 * i, zd, 1.7, 1.9, 1., 'zugs') for i in range(4)]
    # rote Dächer zwischen Kuppelturm und Flügeln
    for sy, y0, y1 in ((-1, -13., yni + .4), (1, 12.4, 17.8)):
        for k in (-1, 1): [B.f(q[::w], c) for w in (1, -1) for q, c in (([(k * 5.4, y0, zd), (k * 5.4, y1, zd), (k * 5.4, y1, 27.6), (k * 5.4, y0, 27.6)], D), ([(k * 5.6, y0, 34.), (k * 5.6, y1, 27.8), (k * 10., y0, 25.4)], S), ([(k * 5.6, y1, 27.8), (k * 8.2, y1 - sy * 1., 25.), (k * 10., y0, 25.4)], S))]
        q = [(-5.6, y0, 34.), (5.6, y0, 34.), (5.6, y1, 27.8), (-5.6, y1, 27.8)]; B.f(q, S); B.f(q[::-1], S); q = [(-5.5, y1, zd), (5.5, y1, zd), (5.5, y1, 27.8), (-5.5, y1, 27.8)]; B.f(q, D); B.f(q[::-1], D)
    # ================= Südtürme (quadratisch) =================
    for cx in (-41., 40.6):
        cy, h = 31.6, 5.; E = lambda e: [(cx - e, cy + e), (cx + e, cy + e), (cx + e, cy - e), (cx - e, cy - e)]; ez = [q for v in (.6,) for q in ()]
        def tw(i, L): return [*ban, ges(36.), ges(35.3), *fug(L, [(L / 2, 3.2)]), *[q for u in (.62, L - .62) for k, z in enumerate(np.arange(9., 35., .72)) for q in auf(u, z, 1.2 - (k % 2) * .4, .5, H)], *fe(L / 2, 2.4, 2., 4.6, 'b', 2), *fe(L / 2, 10.4, 2.4, 4.4, 'b', 3), *[q for k in (-1.5, 0, 1.5) for q in fen(L / 2 + k, 17., 1.1, 2.6, 'r', 1, 3, R)], *fen(L / 2, 23.4, .6, 2., 'r', 1, 2, 'dark'), *fen(L / 2, 27.6, .6, 2., 'r', 1, 2, 'dark'), *[q for k in (-.6, .6) for q in fen(L / 2 + k, 31.6, .8, 1.6, 'r', 1, 2, R)], *zier(L / 2, 33.3, 2.4), *bogenfries(34.4, .3, L - .3, .9)]
        B.zug(E(h), 0, 36.4, D, tw); B.prisma(E(h + .4), 36.4, 36.8, H); B.prisma(E(h + .75), 36.8, 37.3, H); g = E(h + .55)
        for i in range(4): a, b = np.array(g[i]), np.array(g[(i + 1) % 4]); u = (b - a) / math.dist(a, b); L = math.dist(a, b); B.balustrade([tuple(a), tuple(a + u * L * .3)], 37.3, 1., H, .45, False); B.balustrade([tuple(b - u * L * .3), tuple(b)], 37.3, 1., H, .45, False)
        for p in g: B.kasten(p[0] - .6, p[1] - .6, 37.3, 1.2, 1.2, 1.5, H); B.dreh(*p, [(38.8, .6), (39.4, .75), (40., .5), (40.5, .15)], 'dh', 8)
        e = 4.1; B.zug(E(e), 37.2, 42.4, D, lambda i, L: [*[q for k in (-.95, .95) for q in lam(L / 2 + k, 38., 1.4, 3., 'b') + bogen(L / 2 + k, 38., 1.4, 3., .18)], *lam(L / 2, 41., 1.3, 1.3, 'o'), *bogen(L / 2, 37.8, 3.8, 4.4, .25), *[q for u in (.4, L - .4) for q in auf(u, 37.3, .8, 5., H)]])
        for i in range(4):      # Kupferhelm mit Giebelchen
            p, q = E(e + .45)[i], E(e + .45)[(i + 1) % 4]; a, b = E(3.1)[i], E(3.1)[(i + 1) % 4]; c, d = E(1.9)[i], E(1.9)[(i + 1) % 4]; B.f([(*p, 42.3), (*q, 42.3), (*b, 45.2), (*a, 45.2)], K); B.f([(*a, 45.2), (*b, 45.2), (*d, 49.4), (*c, 49.4)], K); [B.leiste([(*p, 42.3), (*a, 45.2), (*c, 49.4)], .24, .14, K, (p[0] - cx, p[1] - cy, 2)) for _ in (0,)]; M = (np.array(E(e)[i]) + E(e)[(i + 1) % 4]) / 2; n = (M - [cx, cy]) / e; u = np.array([n[1], -n[0]]); B.f([(*(M - u * 2.3 + n * .1), 42.3), (*(M + u * 2.3 + n * .1), 42.3), (*(M + n * .1), 45.6)], D); B.f([(*(M + u * 2.3 + n * .1), 42.3), (*(M - u * 2.3 + n * .1), 42.3), (*(M + n * .1), 45.6)], D); B.leiste([(*(M - u * 2.5 + n * .1), 42.1), (*(M + n * .1), 45.9), (*(M + u * 2.5 + n * .1), 42.1)], .5, .3, H, (*n, 0)); [B.f([(*(M + u * k * 2.4), 42.3), (*M, 45.7), (*(M - n * 2.2), 45.7)][::q], K) for k in (-1, 1) for q in (1, -1)]
        B.prisma(E(2.2), 49.4, 49.8, H); O = B.ecke(cx, cy, 1.7)[::-1]; [B.stab((*p, 49.8), (*p, 53.), .26, H, 8) for p in O]; B.dreh(cx, cy, [(49.8, .9), (53., .9)], 'dh', 8); B.dreh(cx, cy, [(52.8, 1.8), (53., 2.2), (53.4, 2.2)], H, 8); B.dreh(cx, cy, [(53.4, 2.1), (54.2, 2.), (55.2, 1.4), (55.8, .5), (56.4, .22), (60.6, .05)], K, 8); B.fahne(cx, cy, 60.4, 1.4)
    # ================= Kuppelturm =================
    h, c = 12.9, 7.4; P8 = [(-c, h), (c, h), (h, c), (h, -c), (c, -h), (-c, -h), (-h, -c), (-h, c)]; zk = 61.4
    def turm(i, L):
        m = L / 2; t = [ges(24.), ges(43.6), ges(44.3), ges(56.), ges(zk - .8), ges(zk - .2)]
        if L > 10:
            t += [*auf(m, 21.2, 11.4, 14.6, H, 'b'), *[q for k, w_, h_ in ((-3.3, 2.4, 10.6), (0, 3.2, 13.), (3.3, 2.4, 10.6)) for q in fen(m + k, 21.6, w_, h_, 'b', 3, 9, R, 'hi')], *[q for k in (.1, .5, 1.) for q in bogen(m, 21.4, 9.4, 13.8, k)], *[q for k in (-1.1, 1.1) for q in fen(m + k, 39.6, .6, 2.2, 'b', 1, 2, 'dark') + bogen(m + k, 39.6, .6, 2.2, .14)]]
            t += [*auf(m, 46.6, 6.8, 9.6, H), *[q for k in (-2., 0, 2.) for q in lam(m + k, 47., 1.6, 5., 'b') + bogen(m + k, 47., 1.6, 5., .16)], *[q for k in (-1., 1.) for q in lam(m + k, 52.6, 1.5, 1.5, 'o')], *lam(m, 54.2, 1.2, 1.2, 'o')]
            t += [q for s in (-1, 1) for q in auf(m + s * 5.4, 57., 3.3, 3.8, H) + [v for k in (-.75, .75) for v in fen(m + s * 5.4 + k, 57.6, 1.1, 2.6, 'b', 1, 3, 'dark') + bogen(m + s * 5.4 + k, 57.6, 1.1, 2.6, .15)]] + [q for s in (-1, 1) for k, z in enumerate(np.arange(24.6, 56., .75)) for q in auf(m + s * (m - .55), z, 1.1 - (k % 2) * .4, .5, H)] + [q for s in (-1, 1) for q in auf(m + s * 3.7, 44.6, .7, 16.6, H)]
        else: t += [*[q for z, hh in ((28., 6.), (47., 5.)) for q in fe(m, z, 1.5, hh, 'b', 2)], *fen(m, 57.4, 1.6, 3., 'b', 2, 3, 'dark'), *bogen(m, 57.4, 1.6, 3., .2), *bogenfries(55., .2, L - .2, .8)]
        return t
    B.zug(P8, 20.6, zk, D, turm); Q8 = lambda e: [(x * (1 + e / h), y * (1 + e / h)) for x, y in P8]; B.prisma(Q8(.4), zk, zk + .4, H); B.prisma(Q8(.8), zk + .4, zk + .8, H)
    for j, n in enumerate(((0, 1), (1, 0), (0, -1), (-1, 0))):       # Uhrengiebel
        n = np.array(n, float); u = np.array([-n[1], n[0]]); a, b = n * (h + 1.15) - u * 4.2, n * (h + 1.15) + u * 4.2; a, b = (a, b) if _aus(a, b, n) else (b, a); B.wand(a, b, 56.4, 68.4, H, [*auf(4.2, 56.8, 7., 8., D)], [(0, 3.6), (4.2, 0), (8.4, 3.6), (8.4, 12.), (0, 12.)]); [B.f([(*(p), 56.4), (*(p - n * 4.2), 56.4), (*(p - n * 4.2), 64.8), (*p, 64.8)][::q], D) for p in (a, b) for q in (1, -1)]; M = n * (h + 1.15)
        B.leiste([(*(M - u * 4.7), 64.4), (*M, 68.9), (*(M + u * 4.7), 64.4)], .7, .5, H, (*n, 0)); [B.f([(*(M + u * k * 4.5), 64.8), (*M, 68.6), (*(M - n * 6.5), 68.6), (*(M + u * k * 4.5 - n * 4.), 64.8)][::q], K) for k in (-1, 1) for q in (1, -1)]
        B.leiste([(*(M + n * .05 + u * 3.55 * math.cos(w)), 60.6 + 3.55 * math.sin(w)) for w in np.linspace(0, 2 * pi, 37)[:-1]], .5, .28, H, (*n, 0), True); B.uhr((*(M + n * .16), 60.6), (*n, 0), 2.9, 'uhrg', True, 'gold'); B.dreh(*(M - n * .3), [(68.6, .5), (69.2, .7), (69.8, .5), (71.2, .06)], H, 8)
        [B.f([(*(M + n * .3 + u * 2.3 * math.sin(w)), 60.6 + 2.3 * math.cos(w)), ] and [(*(M + n * .24 + u * (r * math.sin(w) + s * .3 * math.cos(w))), 60.6 + r * math.cos(w) - s * .3 * math.sin(w)) for r, s in ((2.05, -1), (2.05, 1), (2.75, 1), (2.75, -1))][::q], 'gold') for w in np.linspace(0, 2 * pi, 13)[:-1] for q in (1, -1)]
    for sx in (-1, 1):
        for sy in (-1, 1):      # Ecktürmchen und Giebel der Schrägseiten, runde Treppentürme
            q = np.array([sx, sy]) * (h + c) / 2; n = np.array([sx, sy]) / math.sqrt(2); u = np.array([-n[1], n[0]]); a, b = q + n * .3 - u * 2.5, q + n * .3 + u * 2.5; a, b = (a, b) if _aus(a, b, n) else (b, a); frei(tuple((a + b) / 2), n, [(2.5, zk + 1.), (2.4, zk + 1.7), (1.6, 64.), (1.2, 65.4), (1.25, 65.9), (.6, 66.8), (0, 67.8)], 60.8, D, [*fen(2.5, 62.2, 1.1, 2.4, 'b', 1, 3, 'dark')], H, .7)
            for s in (-1, 1): p = q + u * s * (h - c) / math.sqrt(2); B.kasten(p[0] - .7, p[1] - .7, zk + .6, 1.4, 1.4, 4.4, H); B.pyramide([(p[0] - .7, p[1] + .7), (p[0] + .7, p[1] + .7), (p[0] + .7, p[1] - .7), (p[0] - .7, p[1] - .7)], zk + 5., (*p, zk + 9.4), H, .1)
            p = np.array([sx * 12.9, sy * 12.9]); O = B.ecke(*p, 2.4, 10)[::-1]; B.zug(O, 20.6, 45.6, D, lambda i, L: [ges(24.), ges(34.), ges(43.6), *([v for z in (26., 31., 37.) for v in fen(L / 2, z, .5, 1.8, 'b', 1, 2, 'dark')] if i % 2 else []), *lam(L / 2, 44., .8, 1.2, 'b')]); B.dreh(*p, [(45.6, 2.7), (46., 2.7), (46.2, 2.5), (47.6, 2.4), (49., 1.8), (49.8, .9), (50.2, .5), (50.8, .55), (51.6, .1)], H, 10)
    # Kuppel mit Rippen und Luken
    R0 = 11.6; pr = [(zk + .8, R0)] + [(zk + 1.4 + 15.2 * math.sin(w) ** .94, R0 * math.cos(w) ** .82) for w in np.linspace(.05, 1.26, 13)]; f8 = 1 / math.cos(pi / 8); B.dreh(0, 0, pr, K, 8)
    for i in range(8):
        w = i * pi / 4 + pi / 8; B.leiste([(r * f8 * math.cos(w), r * f8 * math.sin(w), z) for z, r in pr], .55, .28, K, (math.cos(w), math.sin(w), .4)); n = np.array([math.cos(w - pi / 8), math.sin(w - pi / 8)]); u = np.array([-n[1], n[0]])
        for k in np.linspace(-.8, .8, 9): B.leiste([(*(n * r + u * r * math.tan(pi / 8) * k), z) for z, r in pr], .12, .09, K, (*n, .4))
        z, r = pr[9]; B.gaube((*(n * (r + .5)), z - .8), n, 1., 1., 1.4, K, K, [lam(.5, z - .6, .6, .8, 'b')])
    # Laterne in drei Geschossen
    zl, rl = pr[-1]; B.dreh(0, 0, [(zl - .3, rl + .2), (zl, rl + .8), (zl + .5, rl + .8)], H, 8); E = lambda r: B.ecke(0, 0, r)[::-1]; z = zl + .5
    B.zug(E(rl - .1), z, z + 4., D, lambda i, L: [*[q for k in (-.6, .6) for q in lam(L / 2 + k * L * .33, z + .8, L * .24, 2.2, 'r')], ges(z + .4), ges(z + 3.7)]); B.dreh(0, 0, [(z + 3.9, rl), (z + 4.1, rl + .6), (z + 4.5, rl + .6)], H, 8); B.balustrade(E(rl + .3), z + 4.5, .9, H, .5); z += 4.5; r = rl - 1.
    [B.stab((*p, z), (*p, z + 5.2), .32, H, 8) for p in E(r)]; B.dreh(0, 0, [(z, 1.2), (z + 5.2, 1.2)], 'dh', 8); [B.dreh(*p, [(z + .9, .3), (z + 1.5, .35), (z + 2.6, .06)], H, 7) for p in E(rl + .3)]
    for a, b in zip(E(r), E(r)[1:] + E(r)[:1]): a, b = np.array(a), np.array(b); B.leiste([(*(a + (b - a) * j / 8), z + 3.6 + 1.2 * math.sin(pi * j / 8) ** .6) for j in range(9)], .35, .4, H, (*(a + b), 0))
    B.dreh(0, 0, [(z + 5., r + .2), (z + 5.2, r + .7), (z + 5.7, r + .7)], H, 8); z += 5.7; B.dreh(0, 0, [(z, r + .3), (z + .6, r + .2), (z + 1.6, r - .5), (z + 2.4, 1.), (z + 3., .55), (z + 5., .35)], K, 8); [B.dreh(*p, [(z, .16), (z + 1., .14), (z + 3., .03)], K, 6) for p in E(r + .4)]
    B.dreh(0, 0, [(z + 5., .3), (z + 5.4, .62), (z + 6., .7), (z + 6.6, .5), (z + 7., .15)], 'gold'); B.stab((0, 0, z + 7.), (0, 0, 98.6), .06, 'iron')
def _aus(s, t, m): u = np.array(t) - np.array(s); return (-u[1] * m[0] + u[0] * m[1]) > 0
def _o(w, h):
    import modell; return modell._bo(w, h, 'b')
def _luen(u, z, w, r):       # Halbkreisfenster mit Strahlensprossen
    q = fen(u, z, w, w / 2 + .02, 'b', 1, 1, r, 'hi'); q.append({'c': f'mul r:{r}', 'b': .1, 's': [{'z': False, 'p': [(u, z), (u + w / 2 * math.cos(a), z + w / 2 * math.sin(a))]} for a in np.linspace(0, pi, 7)[1:-1]] + [{'z': False, 'p': [(u + w * .24 * math.cos(a), z + w * .24 * math.sin(a)) for a in np.linspace(0, pi, 9)]}]}); return q
def _mass(u, z, w, h, r):        # großes Saalfenster: Mittelbogen, Seitenbahnen, Kranz aus Rundöffnungen
    s = z + h - w / 2; a = w * .3; S = []
    for k in (-1, 1): S += [{'z': False, 'p': [(u + k * a, z), (u + k * a, s)]}, {'z': False, 'p': [(u + k * a, s), (u + k * w / 2, s)]}, {'z': False, 'p': [(u + k * a, z + 1.5), (u + k * w / 2, z + 1.5)]}]
    S.append({'z': False, 'p': [(u + a * math.cos(t), s + a * math.sin(t)) for t in np.linspace(pi, 0, 13)]}); R = (a + w / 2) / 2; c = (w / 2 - a) * .46
    S += [{'z': True, 'p': [(u + R * math.cos(t) + c * math.cos(v), s + R * math.sin(t) + c * math.sin(v)) for v in np.linspace(0, 2 * pi, 11)[:-1]]} for t in np.linspace(.17, pi - .17, 9)]
    fein = [{'z': False, 'p': [(u + x, z), (u + x, s + math.sqrt(a * a - x * x))]} for x in (-a / 3, a / 3)] + [{'z': False, 'p': [(u - a, z + y), (u + a, z + y)]} for y in np.arange(1.1, s - z + .2, 1.1)]
    return [{'c': f'mul r:{r}', 's': S, 'b': .2}, {'c': 'mul r:gru', 's': fein, 'b': .07}]

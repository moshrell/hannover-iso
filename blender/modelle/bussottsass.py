# Busstop Königsworther Platz (1994, Ettore Sottsass): Terrazzosockel als U, darauf gelbe Kreuzgitter und eine weiße Dachplatte
# Maße aus dem Größenvergleich mit Personen; Fotos Busstop_Königsw_Platz_nachts.jpg, BUSSTOPS_Koenigsworther_Platz_Mitte_Hannover_Germany_01.jpg (Wikimedia Commons, nur angesehen)
from modell import *
BLICK = -2.6
TZ, FL, GE, WE = 'hex:cfc9ba', 'hex:2c2a29', 'hex:d9b400', 'ws'
X, Y0, Y1, BS, H0, H1 = 5.0, -3.0, 3.3, 2.05, 1.12, 3.62       # Sockel: halbe Breite, hinten, vorne; Schenkelbreite; Sockelhöhe; Unterkante Dach
def bau(B):
    rn = np.random.default_rng(5)
    B.f([(-3.2, 4.9, .012), (-3.0, -2.2, .012), (3.0, -2.2, .012), (3.2, 4.9, .012)], 'hex:4d5a4c')
    def terr(a, b, c, n, dichte=17):       # Terrazzofläche: Ecke a, Kanten b und c, Außenseite n; große dunkle Kiesel darauf
        a, b, c, n = (np.array(q, float) for q in (a, b, c, n)); lb, lc = np.linalg.norm(b), np.linalg.norm(c); u, v = b / lb, c / lc; P = [a, a + b, a + b + c, a + c]
        if np.cross(b, c) @ n > 0: P = P[::-1]
        nb, nc = max(1, round(lb / .58)), max(1, round(lc / .56))
        for i in range(nb):
            for j in range(nc): q = [a + b * (i + p) / nb + c * (j + r) / nc for p, r in ((0, 0), (1, 0), (1, 1), (0, 1))]; q = [m + (np.mean(q, 0) - m) * .012 for m in q]; B.f([tuple(m) for m in (q if np.cross(b, c) @ n <= 0 else q[::-1])], TZ)
        k = int(lb * lc * dichte)
        for _ in range(k):
            r = rn.uniform(.022, .062); p = a + u * rn.uniform(r * 1.3, lb - r * 1.3) + v * rn.uniform(r * 1.3, lc - r * 1.3) + n * .011; w = rn.uniform(0, 6.28); m = 6; e = [r * rn.uniform(.65, 1.15) for _ in range(m)]
            Q = [tuple(p + u * e[i] * math.cos(w + i * 2 * pi / m) + v * e[i] * math.sin(w + i * 2 * pi / m)) for i in range(m)]; nn = np.cross(u, v) @ n; B.net.face([B.T(q) for q in (Q if nn < 0 else Q[::-1])], FL)
    # Umriss des U und Sitzstufen innen
    xi = X - BS; yh = Y0 + 1.55
    B.kasten(-X + .07, Y0 + .07, 0, 2 * X - .14, yh - Y0 - .14, .38, 'dark', 'dark'); B.kasten(-X + .07, Y0 + .07, .38, 2 * X - .14, yh - Y0 - .66, H0 - .46, 'dark', 'dark'); [B.kasten(min(s * (X - .07), s * (xi + .6)), yh, 0, X - xi - .67, Y1 - yh - .07, H0 - .08, 'dark', 'dark') for s in (-1, 1)]
    terr((-X, Y0, .02), (2 * X, 0, 0), (0, 0, H0 - .02), (0, -1, 0))
    for s in (-1, 1):
        terr((s * X, Y0, .02), (0, Y1 - Y0, 0), (0, 0, H0 - .02), (s, 0, 0)); terr((s * xi, Y1, .02), (s * BS, 0, 0), (0, 0, H0 - .02), (0, 1, 0))
        # Schenkel oben, innen Sitznische: Rückenlehne 0,5 m eingerückt, Sitz auf 0,46 m
        ya, yb = yh + .75, Y1 - .85; r = .52
        terr((s * xi, yh, H0), (s * BS, 0, 0), (0, ya - yh, 0), (0, 0, 1)); terr((s * xi, yb, H0), (s * BS, 0, 0), (0, Y1 - yb, 0), (0, 0, 1)); terr((s * (xi + r), ya, H0), (s * (BS - r), 0, 0), (0, yb - ya, 0), (0, 0, 1))
        terr((s * xi, yh, .02), (0, ya - yh, 0), (0, 0, H0 - .02), (-s, 0, 0)); terr((s * xi, yb, .02), (0, Y1 - yb, 0), (0, 0, H0 - .02), (-s, 0, 0)); terr((s * xi, ya, .02), (0, yb - ya, 0), (0, 0, .44), (-s, 0, 0)); terr((s * xi, ya, .46), (s * r, 0, 0), (0, yb - ya, 0), (0, 0, 1)); terr((s * (xi + r), ya, .46), (0, yb - ya, 0), (0, 0, H0 - .46), (-s, 0, 0))
        terr((s * xi, ya, .46), (s * r, 0, 0), (0, 0, H0 - .46), (0, 1, 0)); terr((s * xi, yb, .46), (s * r, 0, 0), (0, 0, H0 - .46), (0, -1, 0))
        terr((s * X, Y0, H0), (-s * BS, 0, 0), (0, yh - Y0, 0), (0, 0, 1))
    a, r = xi - .7, .5
    terr((-xi, Y0, H0), (2 * xi, 0, 0), (0, yh - Y0 - r, 0), (0, 0, 1)); [terr((s * xi, yh - r, H0), (-s * .7, 0, 0), (0, r, 0), (0, 0, 1)) for s in (-1, 1)]; [terr((s * xi, yh, .02), (-s * .7, 0, 0), (0, 0, H0 - .02), (0, 1, 0)) for s in (-1, 1)]
    terr((-a, yh, .02), (2 * a, 0, 0), (0, 0, .44), (0, 1, 0)); terr((-a, yh - r, .46), (2 * a, 0, 0), (0, r, 0), (0, 0, 1)); terr((-a, yh - r, .46), (2 * a, 0, 0), (0, 0, H0 - .46), (0, 1, 0)); [terr((s * a, yh - r, .46), (0, r, 0), (0, 0, H0 - .46), (-s, 0, 0)) for s in (-1, 1)]
    # gelbe Kreuzgitter: hinten vier Kreuze, seitlich je zwei; Stäbe 0,46 m breit, 0,34 m tief, an den Enden senkrecht gekappt
    def gitter(p, q, n):
        p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); u = (q - p) / L; w = L / n; m = np.array([-u[1], u[0]]); h = H1 - H0; b, t = .235, .17; k = h - .5
        W = lambda x, z, d: (*(p + u * x + m * d), H0 + z); G = sg.Polygon()
        for i in range(n):
            for s in (0, 1):
                x0, x1 = w * i, w * (i + 1); x0, x1 = (x0, x1) if s else (x1, x0); G = G.union(sg.LineString([(x0, -.3), (x0, .12), (x1, h - .12), (x1, h + .3)]).buffer(b, cap_style=2, join_style=2))
        G = G.intersection(sg.box(-b, 0, L + b, h)).buffer(-.001)
        for d, s in ((t, 1), (-t, -1)): B.platte((*(p + m * d), H0), (*u, 0), (0, 0, 1), G, GE, 0., (*(m * s), 0))
        for g in (G.geoms if hasattr(G, 'geoms') else [G]):
            for R in [sg.polygon.orient(g).exterior, *sg.polygon.orient(g).interiors]:
                C = list(R.coords); [B.f([W(*C[i], -t), W(*C[i + 1], -t), W(*C[i + 1], t), W(*C[i], t)], GE) for i in range(len(C) - 1) if math.dist(C[i], C[i + 1]) > .004 and not (C[i][1] < .01 and C[i + 1][1] < .01) and not (C[i][1] > h - .01 and C[i + 1][1] > h - .01)]
    gx, gy0, gy1 = 3.72, -2.35, 2.35
    gitter((-gx + .5, gy0), (gx - .5, gy0), 4); [gitter((s * gx, gy0 + .28), (s * gx, gy1), 2) for s in (-1, 1)]
    # Glasscheiben nur als Kanten: das Gitter dahinter bleibt sichtbar
    for s in (-1, 1): [B.stab((s * (gx - .34), y, H0), (s * (gx - .34), y, H1 - .02), .014, 'zugs', 5) for y in (gy0 + .4, gy1 + .25)]
    [B.stab((x, gy0 + .34, H0), (x, gy0 + .34, H1 - .02), .014, 'zugs', 5) for x in (-3.3, 0, 3.3)]
    for x in (-.93, .93):
        B.kasten(x - .9, gy0 + .38, 1.42, 1.8, .09, .62, 'zugs'); B.f([(x - .8, gy0 + .475, 1.5), (x + .8, gy0 + .475, 1.5), (x + .8, gy0 + .475, 1.96), (x - .8, gy0 + .475, 1.96)], 'clock', .7)
    # Dachplatte
    DX, D0, D1 = 5.55, -3.75, 4.2; B.kasten(-DX, D0, H1, 2 * DX, D1 - D0, .34, WE, WE, WE); [B.f([(x - .05, D0 + 1.6, H1 - .012), (x + .05, D0 + 1.6, H1 - .012), (x + .05, D1 - 1.6, H1 - .012), (x - .05, D1 - 1.6, H1 - .012)], 'hex:b8b6ae') for x in (-1.85, 1.85)]
    # Bodenleuchten auf dem Sockel, die das Dach anstrahlen
    for x, y in [(s * 4.55, y) for s in (-1, 1) for y in (-2.4, 0, 2.9)] + [(-1.6, -2.75), (1.6, -2.75)]: B.kasten(x - .13, y - .09, H0 + .012, .26, .18, .05, 'tm'); B.f([(x - .1, y - .06, H0 + .067), (x + .1, y - .06, H0 + .067), (x + .1, y + .06, H0 + .067), (x - .1, y + .06, H0 + .067)][::-1], 'spot')

# Welfenmausoleum im Berggarten Herrenhausen (Laves, 1842–47): Umriss OSM w31359756, x entlang der Achse, +x = Süden (Portikus zur Lindenallee), −x = Norden (Apsis), +y = Westen, −y = Osten
# Fotos (Wikimedia Commons, nur angesehen): Welfs_mausoleum_Berggarten_…_Germany (Front nah), 2023-04-06_Welfenmausoleum_03/_05 (Front fern), …_02 (Portikus schräg), …_01 (Westseite: Bogenfenster, Gruftgitter), Hannover,_Welfenmausoleum;
# Stahlstich Höfer/Lange (Ostseite wie Westseite, geschlossene Vorhalle hinter dem Portikus). Höhen aus der Breite von 12,9 m gemessen: Hauptgesims 11,0 m, Dachspitze rund 14 m (die 9 m in OSM passen nicht zu den Fotos)
# Ohne Foto: Apsis und Nordseite (Höhe und Dach der Apsis angenommen)
from modell import *
from modell import _bo
BLICK = 4.95
S, D, CU, G = 'pls', 'sb', 'cu', 'patd'
YC = .05; X0, X1, HB = -9.6, 3.4, 6.45      # Hauptbau
XF, XW, HP, HE_ = 13.15, 9.95, 4.45, 4.55     # Portikus: Vorderkante Gebälk, Türwand, halbe Breite Wand / Gebälk
ZB, ZA_, ZG, ZO = .52, 5.02, 6.24, 6.50      # Stylobat, Unterkante Architrav, Unterkante und Oberkante Geison
def bau(B):
    Y = lambda y: YC + y
    def saeule(x, y):       # dorisch, ohne Basis, 20 Kanneluren, leichte Schwellung
        n = 40; h = ZA_ - ZB; Z = [(0, .435), (.25, .425), (.5, .40), (.75, .362), (.915, .325)]; V, UV = [], []
        for q, r in Z:
            for i in range(n + 1): t = 2 * pi * i / n; R = r * (1 if i % 2 == 0 else .915); V.append(tuple(B.T((x + R * math.cos(t), y + R * math.sin(t), ZB + q * h)))); UV.append((t * r, q * h))
        B.net.grid(V, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(len(Z) - 1) for i in range(n)], S, UV, 0, False)
        z = ZB + .915 * h; B.dreh(x, y, [(z - .03, .30), (z - .02, .345), (z + .02, .345), (z + .03, .335), (z + .09, .40), (z + .16, .49), (z + .20, .505), (z + .21, .45)], S); B.kasten(x - .53, y - .53, z + .20, 1.06, 1.06, ZA_ - z - .19, S)
    # ---- Stufen ----
    for i in range(4):
        e = .40 * (3 - i) + .28; B.prisma([(X1 - .3, Y(-HE_ - e)), (XF + e, Y(-HE_ - e)), (XF + e, Y(HE_ + e)), (X1 - .3, Y(HE_ + e))] if i == 3 else [(XW - 1.4 - .4 * (3 - i), Y(-HE_ - e)), (XF + e, Y(-HE_ - e)), (XF + e, Y(HE_ + e)), (XW - 1.4 - .4 * (3 - i), Y(HE_ + e))], 0, .13 * (i + 1), D)
    # ---- Säulen ----
    for y in (-4.09, -1.43, 1.43, 4.09): saeule(XF - .46, Y(y))
    # ---- Vorhalle: geschlossene Seitenwände mit Anten, Türwand ----
    for s in (-1, 1):
        a, b = (X1 - .2, Y(s * HP)), (XW, Y(s * HP)); a, b = (a, b) if s > 0 else (b, a); B.wand(a, b, ZB - .05, ZA_ + .1, S)
        B.kasten(XW - .82, Y(s * HP) - .42 + (.05 if s > 0 else -.05) - s * .33, ZB - .02, .98, .84, ZA_ - ZB - .16, S); B.kasten(XW - .89, Y(s * HP) - .49 + s * .05 - s * .33, ZA_ - .20, 1.12, .98, .24, S); B.kasten(XW - .87, Y(s * HP) - .47 + s * .05 - s * .33, ZB - .02, 1.08, .94, .24, S)
    B.wand((XW, Y(HP)), (XW, Y(-HP)), ZB - .05, ZA_ + .4, S); B.f([(X1 - .2, Y(-HP), .5), (XW, Y(-HP), .5), (XW, Y(HP), .5), (X1 - .2, Y(HP), .5)], D)
    n = (1, 0, 0)
    # Bronzetür mit Steinrahmen: zwei Flügel, je Rundfeld, hohes Kranzfeld, Rundfeld
    B.kasten(XW - .1, Y(-1.30), ZB, .20, .26, 3.72, S); B.kasten(XW - .1, Y(1.04), ZB, .20, .26, 3.72, S); B.kasten(XW - .1, Y(-1.30), ZB + 3.42, .215, 2.60, .30, S); B.kasten(XW - .1, Y(-1.40), ZB + 3.70, .30, 2.80, .13, S)
    B.f([(XW + .03, Y(1.05), ZB), (XW + .03, Y(-1.05), ZB), (XW + .03, Y(-1.05), ZB + 3.43), (XW + .03, Y(1.05), ZB + 3.43)], G)
    R = lambda y, z: (XW + .03, Y(y), ZB + z); kr = lambda y, z, a, b, w, h=.03, m=G: B.leiste([R(y + a * math.cos(t), z + b * math.sin(t)) for t in np.linspace(0, 2 * pi, 21)], w, h, m, n)
    for s in (-1, 1):
        m = s * .52
        for y in (m - .46, m + .46): B.leiste([R(y, .02), R(y, 3.40)], .10, .05, G, n)
        for z in (.09, 1.10, 2.32, 3.34): B.leiste([R(m - .41, z), R(m + .41, z)], .14 if z in (1.10, 2.32) else .12, .045, G, n)
        kr(m, .60, .33, .36, .06); kr(m, .60, .15, .16, .07); kr(m, 2.83, .33, .36, .06); kr(m, 2.83, .15, .16, .07); kr(m, 1.71, .27, .43, .09); kr(m, 1.71, .12, .22, .05)
    B.leiste([R(0, .02), R(0, 3.40)], .05, .07, G, n); [B.dreh(XW + .11, Y(s * .13), [(ZB + 1.62, .02), (ZB + 1.66, .06), (ZB + 1.72, .06), (ZB + 1.76, .02)], 'gold', 8) for s in (-1, 1)]
    for s in (-1, 1):       # Bronzetafeln
        B.kasten(XW - .1, Y(s * 2.62) - .40, ZB + .72, .14, .80, .95, G); B.leiste([(XW + .04, Y(s * 2.62) + p, ZB + q) for p, q in ((-.35, .77), (.35, .77), (.35, 1.62), (-.35, 1.62), (-.35, .77))], .05, .02, G, n); [B.leiste([(XW + .04, Y(s * 2.62) - .24, ZB + 1.45 - .1 * i), (XW + .04, Y(s * 2.62) + .24, ZB + 1.45 - .1 * i)], .025, .01, 'blei', n) for i in range(6)]
    # ---- Gebälk: Architravbalken, Decke, Triglyphenfries, Geison ----
    xi = X1 - .2; B.kasten(XF - .9, Y(-HE_), ZA_, .9, 2 * HE_, .36, S, None, S)
    for s in (-1, 1): y0 = Y(HE_ - .9) if s > 0 else Y(-HE_); B.kasten(xi, y0, ZA_, XF - .9 - xi + .02, .9, .36, S, None, S)
    B.kasten(XW - .02, Y(-HE_ + .02), ZA_ + .30, XF - XW - .02, 2 * HE_ - .04, .1, S, None, S); B.kasten(xi, Y(-HE_), ZA_ + .358, XF - xi, 2 * HE_, ZG - ZA_ - .34, S)
    seiten = [((XF, Y(HE_)), (0, -1), 2 * HE_, (1, 0, 0), 10), ((xi, Y(HE_)), (1, 0), XF - xi, (0, 1, 0), 11), ((XF, Y(-HE_)), (-1, 0), XF - xi, (0, -1, 0), 11)]
    for a, u, L, nn, k in seiten:
        q = lambda x, z: (a[0] + u[0] * x, a[1] + u[1] * x, z); zf = ZA_ + .60
        B.leiste([q(-.03, zf - .03), q(L + .03, zf - .03)], .08, .06, S, nn); B.leiste([q(-.03, ZG - .035), q(L + .03, ZG - .035)], .07, .07, S, nn)
        for i in range(k):
            x = .27 + (L - .54) * i / (k - 1); [B.leiste([q(x + o, zf + .01), q(x + o, ZG - .07)], .125, .05, S, nn) for o in (-.165, 0, .165)]; B.leiste([q(x - .23, zf - .105), q(x + .23, zf - .105)], .07, .045, S, nn)
    xg, yg = XF + .42, HE_ + .42; B.kasten(xi, Y(-yg), ZG, xg - xi, 2 * yg, ZO - ZG, S, None, S)
    # ---- Giebel und Dach des Portikus ----
    zf = 7.98; xt = XF + .02
    B.f([(xt, Y(yg - .04), ZO - .01), (xt, Y(-yg + .04), ZO - .01), (xt, Y(0), zf - .06)], 'hex:c9bda4')
    for s in (-1, 1):
        o = lambda x, y, z: (x, Y(s * y), z); th = .30; A = [(yg, ZO + .02), (0, zf + .02), (0, zf + .02 + th), (yg, ZO + .02 + .12)]
        F = [[o(x, *p) for p in (A[0], (0, zf - .20), A[2], A[3])] for x in (xg, xi)]; B.f(F[0], S); B.f([o(xi, yg, ZO + .02), o(xg, yg, ZO + .02), o(xg, 0, zf - .20), o(xi, 0, zf - .20)], S); B.f([o(xi, yg, ZO - .01), o(xg, yg, ZO - .01), o(xg, yg, ZO + .15), o(xi, yg, ZO + .15)], S)
        z = lambda y: ZO + .17 + (zf + .34 - ZO - .17) * (1 - y / yg); B.f([o(xi, yg + .06, z(yg + .06)), o(xg + .04, yg + .06, z(yg + .06)), o(xg + .04, 0, z(0)), o(xi, 0, z(0))], CU); B.f([o(xg + .04, yg + .06, z(yg + .06)), o(xg + .04, 0, z(0)), o(xg + .04, 0, z(0) - .07), o(xg + .04, yg + .06, z(yg + .06) - .07)], CU); B.f([o(xi, yg + .06, z(yg + .06)), o(xg + .04, yg + .06, z(yg + .06)), o(xg + .04, yg + .06, z(yg + .06) - .07), o(xi, yg + .06, z(yg + .06) - .07)], CU); B.f([o(xi, yg + .06, z(yg + .06) - .07), o(xg + .04, yg + .06, z(yg + .06) - .07), o(xg + .04, yg - .3, z(yg + .06) - .04), o(xi, yg - .3, z(yg + .06) - .04)], CU)
        for i in range(13): x = xi + .45 + .78 * i; B.leiste([o(x, yg, z(yg)), o(x, .05, z(.05))], .05, .05, CU, (0, s * .3, 1))
    B.leiste([(xi, Y(0), zf + .35), (xg, Y(0), zf + .35)], .22, .07, CU); B.kasten(XF - .05, Y(-.22), zf + .1, .46, .44, .42, D); B.kasten(XF - .11, Y(-.28), zf + .5, .58, .56, .08, D)
    # ---- Hauptbau: Quadermauer, Sockel, Bogenfenster und Gruftgitter an beiden Seiten ----
    y0, y1 = Y(-HB), Y(HB); ZH = 8.86
    B.prisma([(X0 - .14, y0 - .14), (X1 + .14, y0 - .14), (X1 + .14, y1 + .14), (X0 - .14, y1 + .14)], 0, .62, D)
    f = lambda L: fen(L / 2, 6.02, 2.66, 2.36, 'b', 3, 2, 'iron', 'dim', .09)
    B.wand((X0, y0), (X0, y1), 0, ZH + .1, D); B.wand((X1, y1), (X1, y0), 0, ZH + .1, D); xm = (X0 + X1) / 2
    for s in (-1, 1):
        a, b = (X0, Y(s * HB)), (X1, Y(s * HB)); a, b = (a, b) if s > 0 else (b, a); N = (0, s, 0); yy = Y(s * HB); B.wand(a, b, 0, ZH + .1, D, f)
        B.leiste([(xm + x, yy, 6.02 + z) for x, z in ((-1.62, 0), (-1.62, 2.70), (1.62, 2.70), (1.62, 0))], .20, .07, D, N); B.leiste([(xm + x, yy, 6.02 + z) for x, z in _bo(2.98, 2.52, 'b')[1:] + _bo(2.98, 2.52, 'b')[:1]], .16, .05, S, N); B.kasten(xm - 1.85, yy - (.16 if s < 0 else .1), 5.78, 3.7, .26, .24, S)
        # Gruftfenster
        ya = yy + s * .25; B.kasten(xm - 1.02, min(yy - s * .1, ya), 0, 2.04, .35, 1.42, S); B.kasten(xm - 1.14, min(yy - s * .1, ya + s * .09), 1.42, 2.28, .44, .15, D)
        B.f([(xm - .48, ya + s * .02, .22), (xm + .48, ya + s * .02, .22), (xm + .48, ya + s * .02, 1.12), (xm - .48, ya + s * .02, 1.12)], 'dark'); w = .48
        for k in range(-3, 5):
            for d in (1, -1):
                P = [(x, z) for x, z in ((k * .24 - .48 + t * .9, .22 + t * .9) for t in np.linspace(0, 1, 19)) if -w <= x <= w]
                if len(P) > 1: B.leiste([(xm + d * P[0][0], ya + s * .021, P[0][1]), (xm + d * P[-1][0], ya + s * .021, P[-1][1])], .028, .02 if d > 0 else .035, 'iron', N)
        B.leiste([(xm + x, ya, z) for x, z in ((-.52, .18), (.52, .18), (.52, 1.16), (-.52, 1.16), (-.52, .18))], .09, .05, S, N)
    # Band, geriefelte Hohlkehle, Deckplatte, Attika
    ring = lambda e, z: [(X0 - e, y1 + e, z), (X1 + e, y1 + e, z), (X1 + e, y0 - e, z), (X0 - e, y0 - e, z)]
    B.prisma([p[:2] for p in ring(.10, 0)], ZH - .10, ZH + .10, D)
    pr = [(ZH + .10, .07), (ZH + .34, .09), (ZH + .58, .17), (ZH + .76, .30), (ZH + .86, .44)]
    for (za, a), (zo, o) in zip(pr, pr[1:]):
        p, q = ring(a, za), ring(o, zo); [B.f([p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i]], D) for i in range(4)]
    for i in range(4):
        A = np.array(ring(0, 0)[i]); E = np.array(ring(0, 0)[(i + 1) % 4]); L = math.dist(A, E); u = (E - A) / L; N = np.array([-u[1], u[0], 0.]); N = N if N[:2] @ (A[:2] - [(X0 + X1) / 2, YC]) > 0 else -N; k = 40
        for j in range(k): c = A + u * L * (j + .5) / k; B.leiste([tuple(c + N * e + [0, 0, z]) for z, e in pr[:-1]], .15, .05, D, tuple(N + [0, 0, -.35]))
    B.prisma([p[:2] for p in ring(.50, 0)], ZH + .85, ZH + 1.20, D, None, D); B.prisma([p[:2] for p in ring(-.12, 0)], ZH + 1.18, 11.0, D); B.prisma([p[:2] for p in ring(-.04, 0)], 10.86, 11.02, D, None, D)
    # ---- Zeltdach aus Kupfer mit Stehfalzen ----
    zt, zs, h = 11.08, 13.95, HB - .55; Q = [(xm - h, Y(h)), (xm + h, Y(h)), (xm + h, Y(-h)), (xm - h, Y(-h))]; sp = (xm, Y(0), zs)
    B.prisma([p[:2] for p in ring(-.45, 0)], 11.0, zt + .02, CU, None)
    for i in range(4):
        a, b = np.array((*Q[i], zt)), np.array((*Q[(i + 1) % 4], zt)); B.f([tuple(a), tuple(b), sp], CU); m = (a + b) / 2; v = np.array(sp) - m; nn = np.array([m[0] - xm, m[1] - YC, 0]); nn = nn / np.linalg.norm(nn) * .44 + [0, 0, .9]
        for j in range(1, 14): t = j / 14; g = 1 - abs(2 * t - 1); p = a + (b - a) * t; B.leiste([tuple(p), tuple(p + v * g * .985)], .06, .05, CU, tuple(nn))
        B.leiste([tuple(a), sp], .18, .08, CU, (a[0] - xm, a[1] - YC, 6.))
    # ---- Apsis (Nordseite, angenommen: Halbrund bis zur Höhe des Portikusgesimses, halbes Kegeldach) ----
    r, cx = 3.95, X0 + .25; T = np.linspace(pi / 2, 3 * pi / 2, 21); P = lambda q, t, z=None: (cx + q * math.cos(t), Y(q * math.sin(t))) + (() if z is None else (z,)); ls = r * (T[1] - T[0])
    for i, (a, b) in enumerate(zip(T, T[1:])):
        B.u0 = (20 - i) * ls; B.wand(P(r, b), P(r, a), 0, 6.3, D); B.u0 = 0.
        for ra, za, ro, zo, m in ((r + .14, 0, r + .14, .55, D), (r + .14, .55, r - .05, .62, D), (r - .05, 5.55, r + .07, 5.55, D), (r + .07, 5.55, r + .07, 5.72, D), (r + .07, 5.72, r - .05, 5.72, D), (r - .05, 6.22, r + .35, 6.24, D), (r + .35, 6.24, r + .35, 6.5, D), (r + .40, 6.48, 0, 7.75, CU), (r + .40, 6.48, r + .30, 6.42, CU)):
            B.f([P(ra, b, za), P(ra, a, za), P(ro, a, zo), P(ro, b, zo)] if ro else [P(ra, b, za), P(ra, a, za), (X0 + .1, Y(0), zo)], m)
        if i % 2 == 0: B.leiste([P(r + .36, a, 6.50), (X0 - .1, Y(.05 * math.sin(a)), 7.71)], .05, .05, CU, (math.cos(a) * .3, math.sin(a) * .3, 1))

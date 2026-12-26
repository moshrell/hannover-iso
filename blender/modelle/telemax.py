# Telemax (1992, 282 m): Betonschaft mit Plattformen; Höhen LGLN, Gliederung und Licht nach Fotos (Wikimedia Commons, Google Earth): 2021-10-28_Telemax_02, Hannover_-_Fernsehturm_Spitze (Nacht), Telemax_Daemmerung
from modell import *
BLICK = -1.0
def bau(B):
    D, G, S = 'pln', 'zugd', 'zugs'; x0, x1, y0, y1 = -4.4, 6.4, -3.4, 8.2; cx, cy = 1., 2.4; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    # ---- Fuß: flaches Zeltdach über dem Sockelgeschoss ----
    F = [(-17., 17.), (16., 17.), (16., -15.), (-17., -15.)]; B.zug(F, 0, 4.15, 'be', lambda i, L: [ges(3.8), *[q for k in range(8) for q in fen(L / 8 * (k + .5), .9, 2.8, 2.2, 'r', 3, 1, G)]]); r0 = [(p[0] * 1.04, p[1] * 1.04, 3.9) for p in F]; r1 = [(x0 - 2.6, y1 + 2.6, 8.4), (x1 + 2.6, y1 + 2.6, 8.4), (x1 + 2.6, y0 - 2.6, 8.4), (x0 - 2.6, y0 - 2.6, 8.4)]
    [B.f([r0[i], r0[(i + 1) % 4], r1[(i + 1) % 4], r1[i]], S) for i in range(4)]; [B.f([r0[i], r0[(i + 1) % 4], (F[(i + 1) % 4][0] * .97, F[(i + 1) % 4][1] * .97, 3.9), (F[i][0] * .97, F[i][1] * .97, 3.9)], S) for i in range(4)]
    [B.leiste([r0[i], r1[i]], .3, .12, G, (r0[i][0], r0[i][1], 20)) for i in range(4)]
    for i in range(4): a, b, c, d = map(np.array, (r0[i], r0[(i + 1) % 4], r1[(i + 1) % 4], r1[i])); [B.leiste([tuple(a + (b - a) * t), tuple(d + (c - d) * t)], .08, .07, G) for t in np.linspace(0, 1, 22)[1:-1]]
    B.zug([(p[0], p[1]) for p in r1], 8.4, 9.6, 'be'); B.f([(p[0], p[1], 9.6) for p in r1], 'rf'); Ev = [(3.65, 19.), (11.85, 19.), (11.85, 16.8), (3.65, 16.8)]; B.zug(Ev, 0, 3.4, S, lambda i, L: tuer(L / 2, .15, 2.4, 2.4, 'r', G) + [q for u in (1.6, L - 1.6) for q in fen(u, .5, 1.6, 2., 'r', 1, 2, G, 'hi')] if i == 0 else []); B.f([(*p, 3.4) for p in Ev], 'rf'); B.kasten(3.3, 16.9, 3.25, 8.9, 3.4, .3, G); B.kasten(5.6, 19., 0, 4.3, 1.4, .15, 'be')
    B.karte or B.prisma([(-24., 18.), (26., 18.), (26., -16.5), (-24., -16.5)], -.4, 0., 'nass')      # Pflaster unter den Plattformen: stadtbild.py spart den Boden unter allem Auskragenden aus
    def antenne(x, y, z, r, zf, a=None):       # Richtfunkantenne: Trommel mit gewölbter Haube, zeigt nach außen, am Rohrmast
        a = math.atan2(y - cy, x - cx) if a is None else a; c, s = math.cos(a), math.sin(a); K = lambda d, q, w: (x + c * d - s * q * math.cos(w), y + s * d + c * q * math.cos(w), z + q * math.sin(w)); n = 18; W = np.linspace(0, 2 * pi, n + 1); B.stab((x, y, zf), (x, y, z + r * .7), .09, G, 6)
        for (d0, q0), (d1, q1), m in (((.08, .15), (.12, r * .7), S), ((.12, r * .7), (.3, r), S), ((.3, r), (.85, r), 'ws'), ((.85, r), (.98, r * .75), D), ((.98, r * .75), (1.04, .02), D)): [B.net.face([B.T(p) for p in (K(d0, q0, u), K(d0, q0, v), K(d1, q1, v), K(d1, q1, u))], m, None, 0., False) for u, v in zip(W, W[1:])]
    def seite(i): a, b = np.array(E[i]), np.array(E[(i + 1) % 4]); L = math.dist(a, b); u = (b - a) / L; return a, b, L, u, np.array([-u[1], u[0]])
    # ---- Schaft: Plattenverkleidung mit waagerechten Fugen, ohne Fenster ----
    B.zug(E, 9.4, 128.6, D, lambda i, L: [q for z in np.arange(11.4, 128., 2.55) for q in lin([(.05, z), (L - .05, z)])])
    for i, U in ((0, (.63,)), (1, (.25, .5, .75))):       # kleine Luken unter der Kabine
        a, b, L, u, m = seite(i)
        for k in U: c = a + u * L * k + m * .03; B.f([(*(c + u * s * .4), z) for s, z in ((-1, 102.3), (1, 102.3), (1, 103.2), (-1, 103.2))], 'dark'); B.leiste([(*(a + u * (L * k + s * .47) + m * .01), z) for s, z in ((-1, 102.23), (1, 102.23), (1, 103.27), (-1, 103.27))], .12, .1, S, (*m, 0), True)
    for z, w, s in ((84., 3., 1), (80.6, 2.2, -1), (89.4, 2.6, -1), (96., 2.2, 1)):       # kleine Montagebühnen
        a, b = (x1, x1 + w) if s > 0 else (x0 - w, x0); B.kasten(a, cy - 2.6, z, w, 5.2, .25, G, None, G); [B.leiste([(p[0], p[1], z + 1.2), (q[0], q[1], z + 1.2)], .06, .06, 'iron') for p, q in zip([(a, cy - 2.6), (b, cy - 2.6), (b, cy + 2.6)], [(b, cy - 2.6), (b, cy + 2.6), (a, cy + 2.6)])]; antenne((a + b) / 2, cy + 2.1, z + 1.35, .85, z + .2, pi / 2)
    B.kasten(x0 - 1.6, y1 - .3, 89.4, 9.4, 1.9, .25, G, None, G); B.leiste([(x0 - 1.6, y1 + 1.55, 90.6), (x0 + 7.8, y1 + 1.55, 90.6)], .06, .06, 'iron')
    # ---- Betriebskabine: Würfel, seitlich verschoben, je Seite 3 × 3 Paneele mit einer runden Leuchte in der Mitte ----
    ka, kb, kc, kd, kz, kt = 1.2, 19.2, -6.9, 10.7, 107.2, 125.2; K = [(ka, kd), (kb, kd), (kb, kc), (ka, kc)]
    for i in range(4): B.f([(*K[i], kz), (*K[(i + 1) % 4], kz), (*K[(i + 1) % 4], kt), (*K[i], kt)], 'glf')
    B.f([(*p, kz) for p in K], S); B.f([(*p, kt) for p in K], G)
    for t in np.linspace(0, 1, 10)[1:-1]: B.leiste([(ka + (kb - ka) * t, kc + .1, kz), (ka + (kb - ka) * t, kd - .1, kz)], .1, .06, G, (0, 0, -1)); B.leiste([(ka + .1, kc + (kd - kc) * t, kz), (kb - .1, kc + (kd - kc) * t, kz)], .1, .08, G, (0, 0, -1))
    for i in range(4):
        a, b = np.array(K[i]), np.array(K[(i + 1) % 4]); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); P = lambda s, z, e=0.: (*(a + u * s + m * e), z); H = kt - kz
        for k in range(16):
            w, h = (.2, .1) if k % 5 == 0 else (.07, .04); s = L * k / 15; z = kz + H * k / 15; s = min(max(s, .1), L - .1); z = min(max(z, kz + .1), kt - .1); B.leiste([P(s, kz), P(s, kt)], w, h, S, (*m, 0)); B.leiste([P(0, z), P(L, z)], w, h + .02, S, (*m, 0))
        for p in range(3 if i < 3 else 0):       # die vierte Seite steckt mit allen Leuchten im Schaft
            for q in range(3): s, z = L * (p + .5) / 3, kz + H * (q + .5) / 3; B.f([P(s + x * .6, z + y * .6, .09) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], S); B.f([P(s + .42 * math.cos(w), z + .42 * math.sin(w), .13) for w in np.linspace(0, 2 * pi, 17)[:-1]], 'scheinw')
    # Konsole mit rundem Loch gegenüber
    for y in (y1 - 1., y0 + 1.):
        Kx = sg.Polygon([(x0 + .2, 107.), (x0 + .2, 128.), (-17., 128.), (-17., 125.6)]).difference(sg.Point(-9., 121.4).buffer(2.3)); [B.platte((0, y + s * .35, 0), (1, 0, 0), (0, 0, 1), Kx, D, 0, (0, s, 0)) for s in (1, -1)]
        for p, q in (((x0 + .2, 107.), (-17., 125.6)), ((-17., 125.6), (-17., 128.))): B.f([(p[0], y - .35, p[1]), (p[0], y + .35, p[1]), (q[0], y + .35, q[1]), (q[0], y - .35, q[1])], D)
        C = list(Kx.interiors[0].coords); [B.f([(p[0], y - .35, p[1]), (p[0], y + .35, p[1]), (q[0], y + .35, q[1]), (q[0], y - .35, q[1])], D) for p, q in zip(C, C[1:])]
    # ---- Plattformen: Gitterrost auf Trägerrost, am Rand Fachwerk ----
    def buehne(xa, xb, ya, yb, z, h, e):
        P = [(xa, yb), (xb, yb), (xb, ya), (xa, ya)]; B.prisma(P, z, z + .16, G, G, G); j = h * .55
        for t in np.arange(xa + e, xb - .3, e): B.kasten(t - .09, ya + .3, z - .42, .18, yb - ya - .6, .4, S, None, S)
        for t in np.arange(ya + e, yb - .3, e): B.kasten(xa + .3, t - .07, z - .34, xb - xa - .6, .14, .3, S, None, S)
        for i in range(4):
            a, b = np.array(P[i]), np.array(P[(i + 1) % 4]); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); k = round(L / (h * 1.5)); o = lambda s: (*(a + u * s - m * .1), z + .02); w = lambda s: (*(a + u * min(max(s, j), L - j) - m * j), z - h)
            B.leiste([(*(a - m * .02), z + .08), (*(b - m * .02), z + .08)], .3, .12, S, (*m, 0)); B.stab(w(0), w(L), .11, S, 6)
            for q in range(k): s = L * q / k; g = L / k; B.stab(o(s), w(s + g / 2), .07, S, 5); B.stab(w(s + g / 2), o(s + g), .07, S, 5)
            for v in (.75, 1.25): B.leiste([(*(a - m * .1), z + v), (*(b - m * .1), z + v)], .05, .05, 'iron')
            for q in range(round(L / 2.5)): p = a + u * L * q / round(L / 2.5) - m * .1; B.stab((*p, z + .1), (*p, z + 1.25), .035, 'iron', 4)
        for i in range(4):       # Streben vom Schaft
            a, b, L, u, m = seite(i); t = {0: yb - y1, 1: xb - x1, 2: y0 - ya, 3: x0 - xa}[i]
            for k in (.12, .5, .88): p = a + u * L * k; B.stab((*(p - m * .1), z - h * 1.9), (*(p + m * t * .55), z - .4), .13, S, 6)
    Z = [139.6, 148.8, 158., 167.2, 176.4, 185.6]; buehne(-20., 22.4, -13., 15.2, 128.4, 2.7, 3.5)
    for x, y, s in ((-16., -9., 2.), (-13., 12., 1.6), (17., 12., 1.4), (18.6, -9., 1.8), (-7., -10., 1.3), (-17.6, 2., 2.2)): antenne(x, y, 128.8 + s * 1.05, s, 128.5)
    B.kasten(-15., -6.6, 128.56, 3.4, 6., 4.2, S); B.dreh(18.5, 3., [(128.5, .5), (130.2, .5), (130.8, .05)], 'ws')
    for i, z in enumerate(Z):
        buehne((-14.6, -11.6)[i] if i < 2 else -8.8, 11.4, cy - 10.4, cy + 10.4, z, 1.35, 2.55)
        for k in range(3): a = i * 1.3 + k * 2.1; x, y = cx + 8.6 * math.cos(a), cy + 8.8 * math.sin(a); (k < 2 or i % 2) and antenne(x, y, z + 1.5, .95, z + .14)
    # ---- Oberer Schaft: dunkle offene Luken, die weißen Wände werden angestrahlt ----
    SP = {0: (.73,), 1: (.25, .6), 2: (.3, .73), 3: (.3, .68)}
    for i in range(4):
        a, b, L, u, m = seite(i); W = [z for z0_ in [128.4, *Z[:-1]] for z in ([z0_ + 1.2, z0_ + 5.2] if z0_ > 130 else [z0_ + 1.6, z0_ + 6.6])] + [187.1, 191.1, 195.1]; H = [oeff(L * k, z - 128.6, 2.3, 2.3, 'r') for k in SP[i] for z in W]
        B.loch(a, b, 128.6, [(0, 0), (L, 0), (L, 72.4), (0, 72.4)], H, .7, D)
        for z in [q for z0_ in [128.4, *Z[:-1]] for q in (z0_ + .75, z0_ + 4.15, z0_ + 8.05)] + [186.6, 190.2, 194.2, 198.2]: B.leiste([(*(a + u * .06), z), (*(b - u * .06), z)], .06, .025, S, (*m, 0))
    I = .77; Q = [(x0 + I, y1 - I), (x1 - I, y1 - I), (x1 - I, y0 + I), (x0 + I, y0 + I)]; [B.f([(*Q[i], 128.8), (*Q[(i + 1) % 4], 128.8), (*Q[(i + 1) % 4], 200.6), (*Q[i], 200.6)], 'dark') for i in range(4)]
    B.kasten(x0 - .25, y0 - .25, 200.9, x1 - x0 + .5, y1 - y0 + .5, .7, D, 'rf', D); B.prisma([(x0 - .2, y0 + .4), (x0 - 1.7, y0 + 1.2), (x0 - 1.7, y1 - 1.2), (x0 - .2, y1 - .4)], 200.2, 201.5, D, D, D)
    # ---- Antennenmast rot-weiß: unten breiter Gitterkäfig, oben Rohr ----
    ym = cy - 1.
    def gitter(z0, z1, w0, w1, st, mat):
        Q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; W = lambda z: w0 + (w1 - w0) * (z - z0) / (z1 - z0); k = max(1, round((z1 - z0) / st))
        for i in range(4):
            a, b = Q[i], Q[(i + 1) % 4]; P = lambda e, z: (cx + e[0] * W(z), ym + e[1] * W(z), z); B.stab(P(a, z0), P(a, z1), .17, mat, 6)
            for j in range(k): u, v = z0 + (z1 - z0) * j / k, z0 + (z1 - z0) * (j + 1) / k; B.stab(P(a, u), P(b, v), .08, mat, 5); B.stab(P(b, u), P(a, v), .08, mat, 5); B.stab(P(a, v), P(b, v), .08, mat, 5)
    for z0, z1, w0, w1, m in ((201.6, 213.4, 2.5, 2.35, 'rot'), (213.4, 225.4, 2.35, 2.2, 'ws'), (225.4, 237.6, 1.95, 1.8, 'rot'), (237.6, 249.4, 1.8, 1.6, 'ws')): gitter(z0, z1, w0, w1, 2.95, m); B.stab((cx, ym, z0), (cx, ym, z1), .62, m, 10); [B.stab((cx + s * 1.1, ym + t * 1.1, z0 + .3), (cx + s * 1.1, ym + t * 1.1, z1 - .3), .16, m, 6) for s in (-1, 1) for t in (-1, 1)]
    for z, r in ((225.4, 2.6), (249.4, 2.1)): B.dreh(cx, ym, [(z - .12, .5), (z - .1, r), (z + .1, r), (z + .12, .5)], 'rot', 12)
    for a, b, r, m in ((249.4, 257.6, .72, 'ws'), (257.6, 265.6, .66, 'rot'), (265.6, 273.8, .58, 'ws'), (273.8, 281.6, .5, 'rot')): B.stab((cx, ym, a), (cx, ym, b), r, m, 14)
    B.dreh(cx, ym, [(281.5, .3), (281.55, .95), (281.7, .95), (281.8, .4), (282., .02)], 'rot', 12)
    for x, y, z in ((cx + .85, ym, 281.7), (cx - .85, ym, 281.7), (cx, ym - .85, 281.7), (cx, ym + .85, 281.7), (x0 - .1, y1 + .1, 201.6), (x1 + .1, y0 - .1, 201.6), (-19.7, 15., 128.7), (22.2, 15., 128.7), (22.2, -12.8, 128.7), (-19.7, -12.8, 128.7), (-8.6, cy + 10.2, 167.5), (11.2, cy - 10.2, 167.5)): B.kasten(x - .2, y - .2, z, .4, .4, .4, 'dbr')

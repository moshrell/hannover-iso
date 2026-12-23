# Telemax (1992, 282 m): Betonschaft mit Plattformen; Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = -.6
def bau(B):
    D, G = 'pln', 'zugd'; x0, x1, y0, y1 = -4.4, 6.4, -3.4, 8.2; cx, cy = 1., 2.4; E = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]
    # ---- Fuß: flaches Zeltdach über dem Sockelgeschoss ----
    F = [(-17., 17.), (16., 17.), (16., -15.), (-17., -15.)]; B.zug(F, 0, 4.15, 'be', lambda i, L: [ges(3.8), *[q for k in range(8) for q in fen(L / 8 * (k + .5), .9, 2.8, 2.2, 'r', 3, 1, 'zugd')]]); r0 = [(p[0] * 1.04, p[1] * 1.04, 3.9) for p in F]; r1 = [(x0 - 2.6, y1 + 2.6, 8.4), (x1 + 2.6, y1 + 2.6, 8.4), (x1 + 2.6, y0 - 2.6, 8.4), (x0 - 2.6, y0 - 2.6, 8.4)]
    [B.f([r0[i], r0[(i + 1) % 4], r1[(i + 1) % 4], r1[i]], 'zugs') for i in range(4)]; [B.f([r0[i], r0[(i + 1) % 4], (F[(i + 1) % 4][0] * .97, F[(i + 1) % 4][1] * .97, 3.9), (F[i][0] * .97, F[i][1] * .97, 3.9)], 'zugs') for i in range(4)];      # Dachuntersicht geschlossen
    [B.leiste([r0[i], r1[i]], .3, .12, G, (r0[i][0], r0[i][1], 20)) for i in range(4)]
    for i in range(4): a, b, c, d = map(np.array, (r0[i], r0[(i + 1) % 4], r1[(i + 1) % 4], r1[i])); [B.leiste([tuple(a + (b - a) * t), tuple(d + (c - d) * t)], .08, .07, G) for t in np.linspace(0, 1, 22)]
    B.zug([(p[0], p[1]) for p in r1], 8.4, 9.6, 'be'); B.f([(p[0], p[1], 9.6) for p in r1], 'rf'); Ev = [(3.65, 19.), (11.85, 19.), (11.85, 16.8), (3.65, 16.8)]; B.zug(Ev, 0, 3.4, 'zugs', lambda i, L: tuer(L / 2, .15, 2.4, 2.4, 'r', 'zugd') + [q for u in (1.6, L - 1.6) for q in fen(u, .5, 1.6, 2., 'r', 1, 2, 'zugd', 'hi')] if i == 0 else []); B.f([(*p, 3.4) for p in Ev], 'rf'); B.kasten(3.3, 16.9, 3.25, 8.9, 3.4, .3, 'zugd'); B.kasten(5.6, 19., 0, 4.3, 1.4, .15, 'be')      # Eingang mit Vordach, überdeckt genau zwei Fensterachsen
    def antenne(x, y, z, r, zf, a=None):       # Richtfunkantenne: Trommel mit gewölbter Haube, zeigt nach außen, am Rohrmast
        a = math.atan2(y - cy, x - cx) if a is None else a; c, s = math.cos(a), math.sin(a); K = lambda d, q, w: (x + c * d - s * q * math.cos(w), y + s * d + c * q * math.cos(w), z + q * math.sin(w)); n = 18; W = np.linspace(0, 2 * pi, n + 1); B.stab((x, y, zf), (x, y, z + r * .7), .09, G, 6)
        for (d0, q0), (d1, q1), m in (((.08, .15), (.12, r * .7), 'zugs'), ((.12, r * .7), (.3, r), 'zugs'), ((.3, r), (.85, r), 'ws'), ((.85, r), (.98, r * .75), 'pln'), ((.98, r * .75), (1.04, .02), 'pln')): [B.net.face([B.T(p) for p in (K(d0, q0, u), K(d0, q0, v), K(d1, q1, v), K(d1, q1, u))], m, None, 0., False) for u, v in zip(W, W[1:])]
    # ---- Schaft ----
    def schaft(za, ze, loch):
        zl = np.arange(math.ceil(za / 3.) * 3., ze, 3.) if loch else [132., 135.4] + [z + d for z in (139.6, 148.8, 158., 167.2, 176.4) for d in (1.5, 5., 6.9)] + [187.1, 190.55, 193.65, 196.4, 200.4]       # oben liegen die Fugen zwischen den Leuchtnischen
        def f(i, L):
            t = [q for z in zl for q in lin([(.05, z), (L - .05, z)])] + [q for u in (L * .33, L * .67) for q in lin([(u, za), (u, ze)])]
            for z in np.arange(math.ceil(za / 9.) * 9. + 3.4, ze - 2, 9.): t += fen(L / 2, z, 1., 1., 'r', 1, 1, 'zugd', 'hi') if loch else []
            return t
        B.zug(E, za, ze, D, f)
    schaft(9.4, 129., True)
    for z, w, s in ((84., 3., 1), (80.6, 2.2, -1), (89.4, 2.6, 1), (105., 2.6, -1)):       # kleine Montagebühnen
        a, b = (x1, x1 + w) if s > 0 else (x0 - w, x0); B.kasten(a, cy - 2.6, z, w, 5.2, .25, G); [B.leiste([(p[0], p[1], z + 1.2), (q[0], q[1], z + 1.2)], .06, .06, 'iron') for p, q in zip([(a, cy - 2.6), (b, cy - 2.6), (b, cy + 2.6)], [(b, cy - 2.6), (b, cy + 2.6), (a, cy + 2.6)])]; antenne((a + b) / 2, cy + 2.1, z + 1.35, .85, z + .2, pi / 2)
    # Betriebsgeschosse seitlich am Schaft
    K = [(5.6, 10.4), (17., 10.4), (17., -5.4), (5.6, -5.4)]
    def kab(i, L):
        n = 6; t = [q for k in range(1, n) for q in lin([(L * k / n, 106.), (L * k / n, 127.)])] + [q for z in (111.4, 116.8, 122.2) for q in lin([(0, z), (L, z)])]
        return t + [q for k in range(n) for z in (107.6, 113., 118.4, 123.6) if (k + int(z)) % 2 == 0 for q in fen(L * (k + .5) / n, z, 1.1, 1.1, 'r', 1, 1, 'zugd', 'hi')]
    B.zug(K, 106., 127.4, 'sf', kab); B.f([(*p, 106.) for p in K][::-1], G); B.f([(*p, 127.4) for p in K], 'zugs'); B.zug([(p[0] + (.3 if p[0] > 9 else 0), p[1] + (.3 if p[1] > 0 else -.3)) for p in K], 105.4, 106.3, D)
    # Konsole mit rundem Loch gegenüber
    for y in (y1 - 1., y0 + 1.): Kx = sg.Polygon([(x0, 109.), (x0, 128.), (-15., 128.), (-15., 125.)]).difference(sg.Point(-8., 122.).buffer(2.1)); B.platte((0, y + .35, 0), (1, 0, 0), (0, 0, 1), Kx, D, 0, (0, 1, 0)); B.platte((0, y - .35, 0), (1, 0, 0), (0, 0, 1), Kx, D, 0, (0, -1, 0)); [B.f([(*p0, y - .35, p1), (*p0, y + .35, p1), (*q0, y + .35, q1), (*q0, y - .35, q1)], D) for p0, p1, q0, q1 in (((x0,), 109., (-15.,), 125.), ((-15.,), 125., (-15.,), 128.4))]; C = [(-8 + 2.1 * math.cos(w), 122 + 2.1 * math.sin(w)) for w in np.linspace(0, 2 * pi, 21)]; [B.f([(p[0], y - .35, p[1]), (p[0], y + .35, p[1]), (q[0], y + .35, q[1]), (q[0], y - .35, q[1])][::s], D) for p, q in zip(C, C[1:]) for s in (1, -1)]
    # ---- Plattformen: Gitterroste auf schrägen Trägern ----
    def buehne(xa, xb, ya, yb, z, h, hang=1.):
        P = [(xa, yb), (xb, yb), (xb, ya), (xa, ya)]; I = [(x0, y1), (x1, y1), (x1, y0), (x0, y0)]; B.prisma(P, z, z + .35, G, 'zugs')
        for i in range(4):
            a, b, c, d = np.array(P[i]), np.array(P[(i + 1) % 4]), np.array(I[(i + 1) % 4]), np.array(I[i]); m = max(3, round(math.dist(a, b) / 2.6)); B.f([(*d, z - h), (*c, z - h), (*b, z), (*a, z)][::1], G)
            for k in range(m + 1): t = k / m; B.leiste([(*(d + (c - d) * t), z - h), (*(a + (b - a) * t), z - .02)], .22, .2, 'zugs', (0, 0, -1)); p = a + (b - a) * t; B.stab((*p, z + .3), (*p, z + 1.5), .05, 'iron', 5)
            for v in (.9, 1.5): B.leiste([(*a, z + v), (*b, z + v)], .07, .07, 'iron')
    buehne(-19., 17.6, -12.4, 14., 128.4, 3.2)
    for x, y, s in ((-16., -9., 2.), (-13., 11., 1.6), (13., 11.4, 1.4), (13.6, -9., 1.8), (-7., -10., 1.3), (-17., 2., 2.2)): antenne(x, y, 129.2 + s * 1.05, s, 128.6)
    B.kasten(-15., -7., 128.7, 3.4, 6., 9.4, G); B.kasten(-11.4, -8.4, 128.7, 2., 2.6, 19., 'zugs')
    schaft(128.4, 201., False)
    for i, z in enumerate((139.6, 148.8, 158., 167.2, 176.4, 185.6)):
        w = 1.; buehne(cx - 9.8, cx + 9.8, cy - 13. * .8, cy + 13. * .8, z, 2.3)
        for q in range(4):          # beleuchtete Nischen im Schaft
            a, b = np.array(E[q]), np.array(E[(q + 1) % 4]); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]])
            for k in (.24, .5, .76): c = a + u * L * k + m * .05; B.f([(*(c - u * .75), z + 2.), (*(c + u * .75), z + 2.), (*(c + u * .75), z + 4.4), (*(c - u * .75), z + 4.4)][::-1], 'lant'); B.leiste([(*(c - u * .85), z + 1.9), (*(c + u * .85), z + 1.9), (*(c + u * .85), z + 4.5), (*(c - u * .85), z + 4.5)], .18, .14, G, (*m, 0), True)
        for k in range(3): a = i * 1.3 + k * 2.1; x, y = cx + 8.4 * math.cos(a), cy + 9. * math.sin(a); antenne(x, y, z + 1.6, .95, z + .3)
    for q in range(4):
        a, b = np.array(E[q]), np.array(E[(q + 1) % 4]); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]])
        for zz in (191.1, 194.1): [B.leiste([(*(a + u * L * k - u * .9 + m * .05), zz - .1), (*(a + u * L * k + u * .9 + m * .05), zz - .1), (*(a + u * L * k + u * .9 + m * .05), zz + 2.), (*(a + u * L * k - u * .9 + m * .05), zz + 2.)], .18, .14, G, (*m, 0), True) for k in (.25, .5, .75)]; [B.f([(*(a + u * L * k - u * .8 + m * .05), zz), (*(a + u * L * k + u * .8 + m * .05), zz), (*(a + u * L * k + u * .8 + m * .05), zz + 1.9), (*(a + u * L * k - u * .8 + m * .05), zz + 1.9)][::-1], 'lant') for k in (.25, .5, .75)]
        B.schrift((*(a + u * L / 2 + m * .06), 196.9), m, 3., 'T', 'lpi', 1., 'serif', .3)
    B.prisma([(x0 - .4, y1 + .4), (x1 + .4, y1 + .4), (x1 + .4, y0 - .4), (x0 - .4, y0 - .4)], 201., 201.6, D)
    # ---- Antennenmast rot-weiß ----
    def gitter(z0, z1, w0, w1, st, mat):
        Q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; W = lambda z: w0 + (w1 - w0) * (z - z0) / (z1 - z0); k = max(1, round((z1 - z0) / st))
        for i in range(4):
            a, b = Q[i], Q[(i + 1) % 4]; P = lambda e, z: (cx + e[0] * W(z), cy - 1. + e[1] * W(z), z); B.stab(P(a, z0), P(a, z1), .16, mat, 6)
            for j in range(k): u, v = z0 + (z1 - z0) * j / k, z0 + (z1 - z0) * (j + 1) / k; B.stab(P(a, u), P(b, v), .08, mat, 5); B.stab(P(b, u), P(a, v), .08, mat, 5); B.stab(P(a, v), P(b, v), .08, mat, 5)
    for i in range(6): z = 201.6 + i * 8.2; gitter(z, z + 8.2, 2.1 - i * .1, 2. - i * .1, 2.7, 'rot' if i % 2 == 0 else 'ws')
    B.stab((cx, cy - 1, 201.6), (cx, cy - 1, 252.), .5, 'ws', 8); z = 250.8
    for i, (a, b, r) in enumerate(((250.8, 257., .75), (257., 263., .7), (263., 269., .6), (269., 275., .5), (275., 282., .4))): B.stab((cx, cy - 1, a), (cx, cy - 1, b), r, 'rot' if i % 2 == 0 else 'ws', 12)
    for z, r in ((201.8, 5.6), (226., 2.6), (250.6, 1.6), (281.8, .3)): [B.kasten(cx + r * math.cos(a) - .4, cy - 1 + r * math.sin(a) - .4, z, .8, .8, .8, 'nav-r') for a in np.linspace(pi / 4, 2 * pi + pi / 4, 5)[:-1]]

# Anzeiger-Hochhaus (Höger, 1927/28): Klinkerexpressionismus, Kupferkuppel; Grundriss/Höhen LGLN, Gliederung nach Fotos (Wikimedia Commons)
from modell import *
BLICK = 1.05
def bau(B):
    D, K = 'kl', 'cu'; X, Y0, Y1 = 12.5, -12.2, 12.4; n = 10; e = 2 * X / n; Z = [8.2 + 3.2 * i for i in range(8)]; top = 38.4; ZP = 7.85      # ZP = Oberkante der Portalzone
    def pfeiler(a, b, k, z0, z1, neon=False, spitz=True, ohne=()):       # dreieckige Klinkerpfeiler mit Zacken; z0 = Zahl oder Funktion der Nummer
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]])
        for i in range(k + 1):
            if i in ohne: continue
            zu = z0(i) if callable(z0) else z0; w = .42 if 0 < i < k else .3; c = a + u * L * i / k + u * (w * .7 if i == 0 else -w * .7 if i == k else 0); P = [tuple(c - u * w - m * .05), tuple(c + m * .55), tuple(c + u * w - m * .05)]
            for s, t in zip(P, P[1:]): B.f([(*s, zu), (*t, zu), (*t, z1), (*s, z1)], D)
            B.f([(*p, zu) for p in P], D); zz = z1 + (1.15 if spitz else 0); g = c + m * .55; B.f([(*P[0], z1), (*P[1], z1), (*P[2], z1)], D)
            for z in np.arange(max(zu, .2) + .6, z1 - .5, 1.6): B.leiste([(*P[0], z), (*P[1], z), (*P[2], z)], .14, .07, D, (*m, 0))
            if spitz: h = c - m * .3; B.f([(*P[0], z1), (*P[1], z1), (*g, zz)], D); B.f([(*P[1], z1), (*P[2], z1), (*g, zz)], D); B.f([(*P[0], z1), (*g, zz), (*h, z1)], D); B.f([(*P[2], z1), (*h, z1), (*g, zz)], D)
            if neon and 0 < i < k: g = c + m * .6; B.leiste([(*g, 11.5), (*g, z1 - .1)], .09, .08, 'neon', (*m, 0))
    def fe(u, z, w): return fen(u, z, w, 2., 'r', 2, 4, 'ws')
    def seite(vorn, weg=None):
        def f(L):
            q = L / n; t = [] if vorn else [ges(7.3)]
            for i in range(n):
                u = q * (i + .5); zu = weg(u) if weg else 0
                for z in Z if vorn else [.9, 4.1] + Z: t += fe(u, z, 1.35) if z >= zu else []
                t += fen(u, 33.4, .42, 2.7, 'r', 1, 5, 'ws')
            return t
        return f
    # ---- Portale: abgetreppte Klinkeröffnungen, tief, mit Steinplatten und Laterne im Scheitel ----
    def portal(a, b, mitten, k):
        a, b = np.array(a, float), np.array(b, float); L = math.dist(a, b); u = (b - a) / L; m = np.array([-u[1], u[0]]); Q = lambda x, z, d: (*(a + u * x - m * d), z)
        S = [(1.8, 3.35), (1.5, 4.45), (1.2, 5.55), (.9, 6.6), (.6, 7.2)]
        def zack(x, ab, z0=0.):
            r = []; l = z0
            for w, z in S: r += [(x + w * k - ab, l), (x + w * k - ab, z - ab)]; l = z - ab
            return r + [(2 * x - p, z) for p, z in r[::-1]]
        G0 = sg.box(0, 0, L, ZP); G = [G0, G0]
        for x in mitten: G = [g.difference(sg.Polygon(zack(x, ab))) for g, ab in zip(G, (0, .2))]
        for g, d in zip(G, (0., .55)): B.platte(Q(0, 0, d), (*u, 0), (0, 0, 1), g, D, 0., (*m, 0))
        for x in mitten:
            for ab, d0, d1 in ((0, 0., .55), (.2, .55, 1.15)):
                P = zack(x, ab)
                for p, q in zip(P, P[1:]): B.f([Q(*p, d0), Q(*q, d0), Q(*q, d1), Q(*p, d1)], D)
            w = 1.8 * k + .1; d0, d1 = 1.15, 2.9; zd = 7.25; A = sg.box(x - w, 0, x + w, zd).difference(sg.Polygon(zack(x, .2))); B.platte(Q(0, 0, 1.15), (*u, 0), (0, 0, 1), A, D, 0., (*m, 0))
            for s in (-w, w): B.f([Q(x + s, 0, d0), Q(x + s, 0, d1), Q(x + s, zd, d1), Q(x + s, zd, d0)], D)
            B.f([Q(x - w, zd, d0), Q(x + w, zd, d0), Q(x + w, zd, d1), Q(x - w, zd, d1)], D); B.f([Q(x - w, .06, -.1), Q(x + w, .06, -.1), Q(x + w, .06, d1), Q(x - w, .06, d1)], 'pave')
            g = 2 * w / 3; B.wand(Q(x - w, 0, d1)[:2], Q(x + w, 0, d1)[:2], 0, zd, 'dark', [fen(g * (i + .5), .12, g - .16, 2.7, 'r', 1, 1, 'iron', 'hi') for i in range(3)] + [fen(w, 3.9, 2 * w - .5, 2.9, 'r', 3, 2, 'iron', 'dim')])
            for (w0, z), (w1, _) in zip(S, S[1:]):      # Steinplatten unter jeder Stufe
                for s in (1, -1): c = [x + s * (w1 * k - .06), x + s * (w0 * k + .1)]; P = [Q(c[0], 0, -.1)[:2], Q(c[1], 0, -.1)[:2], Q(c[1], 0, .62)[:2], Q(c[0], 0, .62)[:2]]; B.prisma(P, z - .05, z + .06, 'dh', None, 'dh')
                for s in (1, -1):
                    for j in (.3, .62): p = Q(x + s * (w0 * k + .12 + j * .4), 0, 0)[:2]; B.prisma([tuple(np.array(p) + u * i * .055 + m * l) for i, l in ((-1, -.02), (1, -.02), (1, .05), (-1, .05))], z + .25 + j * .7, z + .36 + j * .7, 'gold')
            p = Q(x, 0, -.32)[:2]; B.dreh(*p, [(7.05, .24), (7.12, .3), (7.3, .3), (7.4, .42), (7.7, .46), (7.85, .46)], 'dh', 8); B.dreh(*p, [(6.35, .2), (7.06, .22)], 'lant', 6); B.dreh(*p, [(6.05, .02), (6.25, .2), (6.36, .24)], 'iron', 6)
    E = [(-X, Y1), (X, Y1), (X, Y0), (-X, Y0)]; ys = 3.6
    B.wand(E[0], E[1], 0, top, D, [seite(False)]); pfeiler(E[0], E[1], n, 0, top)
    LS = Y1 - Y0; B.wand(E[1], E[2], 0, top, D, [seite(False, lambda u: 31. if Y1 - u < ys + .9 else 0)]); B.wand(E[3], E[0], 0, top, D, [seite(False, lambda u: 31. if Y0 + u < ys + .9 else 0)])
    pfeiler(E[1], E[2], n, lambda i: 30.6 if Y1 - LS * i / n < ys + .6 else 0, top); pfeiler(E[3], E[0], n, lambda i: 30.6 if Y0 + LS * i / n < ys + .6 else 0, top)
    B.wand(E[2], E[3], ZP, top, D, [seite(True)]); portal(E[2], E[3], [e * (2 * i + 1) for i in range(5)], 1.); pfeiler(E[2], E[3], n, lambda i: ZP - .15 if i % 2 else 0, top, True)
    B.f([(*p, top - .6) for p in E], 'rf')
    for x, y, w, d in ((-X, Y0, 2 * X, .35), (-X, Y1 - .35, 2 * X, .35), (-X, Y0, .35, 2 * Y1 - .3), (X - .35, Y0, .35, 2 * Y1 - .3)): B.kasten(x + .02, y + .02, top - .65, w - .04, d - .02, .69, D)       # Brüstung mit Dicke
    # Schultern mit verglasten Eckgeschossen
    for s in (1, -1):
        xi, xa = s * (X - .1), s * 16.2; y0, y1 = Y0 + .5, ys; w_ = [((xi, y1), (xa, y1)), ((xa, y1), (xa, y0)), ((xa, y0), (xi, y0))]; w_ = w_ if s > 0 else [(q, p) for p, q in w_]
        for i, (a, b) in enumerate(w_):
            L = math.dist(a, b); vorn = i == 2; g = max(1, round(L / 2.3)) if L > 5 else 2; m = max(1, round(L / 1.9)); innen = (0 if (i == 0) == (s > 0) else 2) if i != 1 else None
            t = [ges(23.6), ges(30.4)] + [x for j in range(g) for z in (Z[:5] if vorn else [.9, 4.1] + Z[:5]) for x in fe(L / g * (j + .5), z, min(1.3, L / g * .66))]
            t += [x for z in (24.2, 27.4) for x in auf(L / 2, z - .1, L - .1, 2.7, 'ws') + [y for j in range(m) for y in fen(L / m * (j + .5), z + .2, L / m - .34, 2.1, 'r', 2, 3, 'ws')]]
            B.wand(a, b, ZP if vorn else 0, 31., D, t); pfeiler(a, b, g, (lambda i: ZP - .15 if i == 1 else 0) if vorn else 0, 23.4, False, False, (innen,))
            if vorn: portal(a, b, [L / 2], .74)
        xl, xr = sorted((xi, xa)); B.f([(xl, y0, 30.8), (xr, y0, 30.8), (xr, y1, 30.8), (xl, y1, 30.8)], 'rf')
        for x, y, w, d in ((xl - .1, y0 - .15, xr - xl + .25, .45), (xl - .1, y1 - .3, xr - xl + .25, .45), ((xa - .3) if s > 0 else xa - .15, y0 - .15, .45, y1 - y0 + .3)): B.kasten(x, y, 30.7, w, d, .45, D, None, D)
    # ---- Kuppel ----
    R = 10.6; O = B.ecke(0, 0, R + .1, 24); B.zug(O[::-1], top - .6, 40.6, K); B.dreh(0, 0, [(40.4, R), (40.4, R + .3), (40.7, R + .5), (41., R + .5), (41.1, R - .1)], K, 48)
    P = [(41. + 10.3 * math.sin(t), R * math.cos(t)) for t in np.linspace(0, pi / 2 * .985, 15)]; B.dreh(0, 0, P, K); B.dreh(0, 0, [(P[-1][0], .3), (P[-1][0] + .02, .01)], K)
    for i in range(36): a = 2 * pi * i / 36; Q = [(r * math.cos(a), r * math.sin(a), z) for z, r in P[:-2]]; [B.leiste([p, q], .13, .09, K, (math.cos(a) * .7, math.sin(a) * .7, .7)) for p, q in zip(Q, Q[1:])]
    for z, r in P[2:-2:2]: B.leiste([(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(0, 2 * pi, 49)], .1, .07, K)
    for i in range(4):       # spitzbogige Lüftungsluken am Scheitel
        a = pi / 4 + i * pi / 2; c = np.array([math.cos(a), math.sin(a)]); g = np.array([-c[1], c[0]]); r = 2.7; z = 50.6; S = [(-.5, 0), (.5, 0), (.5, .75), (.32, 1.15), (0, 1.55), (-.32, 1.15), (-.5, .75)]; V = lambda p, d, k=1.: (*(c * (r - d) + g * p[0] * k), z + p[1] * k)
        B.f([V(p, .12, .8) for p in S], 'dark'); T_ = list(zip(S, S[1:] + S[:1]))
        for p, q in T_: B.f([V(p, 0), V(q, 0), V(q, 0, .78), V(p, 0, .78)], K); B.f([V(p, 0, .78), V(q, 0, .78), V(q, .14, .78), V(p, .14, .78)], K); B.f([V(p, 0), V(q, 0), V(q, 2., .5), V(p, 2., .5)], K)
        B.f([V(p, 2., .5) for p in S], K)
    # Leuchtschrift
    for i, ch in enumerate('ANZEIGER'): B.schrift((X - e * (i + 1.5), Y0, 36.55), (0, -1), 1.4, ch, 'ltr', 1., 'sans', .16)
    B.leiste([(11., Y0 - .62, 10.42), (-11., Y0 - .62, 10.42)], .08, .08, 'dark', (0, -1, 0)); B.schrift((0, Y0 - .64, 10.5), (0, -1), .7, 'HANNOVERSCHE ALLGEMEINE ZEITUNG', 'ltr', 1., 'sans', .14)

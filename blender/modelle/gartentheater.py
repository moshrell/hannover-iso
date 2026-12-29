# Gartentheater im Großen Garten Herrenhausen (um 1690): ansteigende Bühne zwischen Heckenkulissen, vergoldete Figuren, Eibenkegel, Lindenreihen, Brüstung mit Treppen am Bühnenende
# Lage: Eibenkegel und Heckengänge aus OSM (node 12773988…–…9152, way 225488973 ff.), Maße und Haltungen nach Hannover-Herrenhausen.jpg, HhsenGroGar_Theater.jpg, Theaterbühne_Herrenhäuser_Gärten.jpg (Wikimedia Commons, nur angesehen); Bühnenanstieg 1,45 m (ICOMOS-Heft)
# Frei ergänzt: Rückseite (nur altes Bild um 1900), Ränge: Ziegelstufen mit Steinkante und Linden dahinter nach 1785-_Hannover_-_Herrenhausen…20050502.JPG, Stuhlreihen nach HhsenGroGar_Theater.jpg (Zahl der Reihen ungefähr). Karte: y = zum Bühnenende (Süden), −y = Zuschauer
from modell import *
BLICK = 1.36; NEIG = .40; RAHMEN = (0, -1, 2.4, 31)
KIES, HE, EI, LI, MA, WE = 'hex:8d8068', 'hex:35522a', 'hex:22381f', 'hex:48682f', 'sg', 'ws'
YV, YH = -6., 45.; Z = lambda y: 1.0 + 1.45 * min(1, max(0, (y - YV) / (YH - YV)))
KEG = [(-1.2, 5.9), (6.9, 5.2), (14.5, 4.55), (22.2, 3.95), (30.2, 3.3), (38., 2.7)]       # (y, halbe Weite) der Eibenkegel
W = lambda y: 5.85 - (y + 1.2) * .0815
TON = {HE: (HE, 'hex:3d5e2f', 'hex:2d4724'), EI: (EI, 'hex:294226', 'hex:1c2f1a'), LI: (LI, 'hex:557a38', 'hex:3c5828')}; _z = np.random.default_rng(4)
def laub(B, P, F, mat, uv=None):       # Blattwerk: kleine Dreiecke in drei nahen Grüntönen
    V, U = [tuple(B.T(p)) for p in P], uv or [(p[0] + p[1], p[2]) for p in P]; D = [q for f in F for q in ([[f[0], f[i], f[i + 1]] for i in range(1, len(f) - 1)] if len(f) < 5 and not B.karte else [f])]; w = _z.integers(0, 3, len(D))
    for k in range(3): B.net.grid(V, [d for d, i in zip(D, w) if i == k], TON[mat][k], U, 0, False)
def hecke(B, q, z0, z1, mat=HE, e=.36, st=.085, rn=None):       # geschnittene Hecke über Viereck q (im Kreis), Oberfläche leicht zerzaust
    rn = rn or np.random.default_rng(int(abs(q[0][0] * 31 + q[0][1] * 17)) + 5); q = [np.array(p, float) for p in q]; h = (e if not B.karte else 2.)
    def fl(a, b, c, d):       # a→b unten, d→c oben
        n, m = max(1, round(max(math.dist(a, b), math.dist(d, c)) / h)), max(1, round(max(math.dist(a, d), math.dist(b, c)) / h)); N = np.cross(b - a, d - a); N /= np.linalg.norm(N); P = []
        for j in range(m + 1):
            for i in range(n + 1): s, t = i / n, j / m; P.append((a * (1 - s) + b * s) * (1 - t) + (d * (1 - s) + c * s) * t + N * (rn.uniform(-st, st) if 0 < i < n and 0 < j < m else 0))
        laub(B, P, [[j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i] for j in range(m) for i in range(n)], mat)
    Zf = z0 if callable(z0) else (lambda y: z0); O = [np.array((*p, Zf(p[1]) - .1)) for p in q]; U = [np.array((*p, (z1(p[1]) if callable(z1) else z1))) for p in q]
    if sg.Polygon(q).exterior.is_ccw: O, U = O[::-1], U[::-1]
    for i in range(4): j = (i + 1) % 4; fl(O[j], O[i], U[i], U[j])
    fl(U[1], U[0], U[3], U[2])
def kegel(B, x, y, z, h, r, saat):
    rn = np.random.default_rng(saat); n, m = (20, 12) if not B.karte else (8, 2); P = [(x + (r * (1 - t) ** .85 + .10) * (1 + rn.uniform(-.05, .05)) * math.cos(2 * pi * i / n), y + (r * (1 - t) ** .85 + .10) * (1 + rn.uniform(-.05, .05)) * math.sin(2 * pi * i / n), z + h * t) for t in np.linspace(0, 1, m) for i in range(n)]
    laub(B, P, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)] + [[(m - 1) * n + i for i in range(n)]], EI)
def linde(B, x, y, z, saat, g=1.):       # g = Größe der Krone
    rn = np.random.default_rng(saat); B.stab((x, y, z), (x, y, z + 3.1), .11, 'stamm', 7); n, m = (26, 15) if not B.karte else (7, 4); P = []
    for j in range(m):
        t = -pi / 2 + pi * (j + .15) / (m - .7); [P.append((x + g * 1.25 * math.cos(t) ** .6 * math.cos(2 * pi * i / n) * rn.uniform(.86, 1.1), y + g * (1.6 if g == 1 else 1.25) * math.cos(t) ** .6 * math.sin(2 * pi * i / n) * rn.uniform(.88, 1.08), z + 4.1 + g * 1.25 * math.sin(t) * rn.uniform(.9, 1.08))) for i in range(n)]
    laub(B, P, [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(m - 1) for i in range(n)] + [[i for i in range(n)][::-1], [(m - 1) * n + i for i in range(n)]], LI)
def stuhl(B, x, y, z, w):       # schwarzer Metallstuhl mit Armlehnen; w = Blickrichtung
    c, s = math.cos(w), math.sin(w); P = lambda u, v, h: (x + u * c - v * s, y + u * s + v * c, z + h); m = 'tm'      # u nach vorn, v quer
    def tafel(a, b, d, e, t): B.f([a, b, d, e], m); B.f([tuple(np.array(q) + t) for q in (e, d, b, a)], m)
    n = np.array((c, s, 0.)); tafel(P(-.20, -.23, .43), P(.23, -.23, .45), P(.23, .23, .45), P(-.20, .23, .43), np.array((0, 0, -.03))); tafel(P(-.21, -.23, .47), P(-.21, .23, .47), P(-.31, .23, .86), P(-.31, -.23, .86), n * .03)
    if B.karte: return
    for v in (-.26, .26):
        for a, b in (((.23, v, 0), (.21, v, .64)), ((-.27, v, 0), (-.23, v, .64)), ((-.25, v, .64), (.22, v, .64))): B.stab(P(*a), P(*b), .016, m, 3)
def bau(B):
    r = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gartentheater.npz'))
    def fig(k, x, y, z, w, s=1.):       # w = Blickrichtung (Winkel in der Karte)
        V, F = r['v_' + k], r['f_' + k]; c, q = math.cos(w), math.sin(w); B.net.grid([tuple(B.T((x + s * (p[1] * c - p[0] * q), y + s * (p[1] * q + p[0] * c), z + s * p[2]))) for p in V], [tuple(int(i) for i in t) for t in F], 'gold', [(float(p[0]), float(p[2])) for p in V], 0, True)
    # Boden: Parkett mit flachen Rängen, Bühne als ansteigende Kiesfläche
    B.prisma([(-21, YV), (21, YV), (21, -21), (-21, -21)], 0, .03, KIES)
    cy = -21.; n = 28; SH = .42
    for i in range(5):       # Ränge als flache Halbringe mit Steinkante
        a, b = 10.5 + 2.1 * i, 10.5 + 2.1 * (i + 1); h = .03 + SH * i; A = [math.pi + math.pi * j / n for j in range(n + 1)]; p = lambda q, t, z: (q * math.cos(t), cy + q * math.sin(t), z)
        for s, t in zip(A, A[1:]):
            B.f([p(a, s, h), p(a, t, h), p(b, t, h), p(b, s, h)], KIES)
            if i: B.f([p(a, s, h - SH), p(a, t, h - SH), p(a, t, h - .07), p(a, s, h - .07)], 'bk'); B.f([p(a - .05, s, h - .09), p(a - .05, t, h - .09), p(a - .05, t, h + .02), p(a - .05, s, h + .02)], MA); B.f([p(a - .05, s, h - .09), p(a - .05, t, h - .09), p(a, t, h - .09), p(a, s, h - .09)], MA); B.f([p(a - .05, s, h + .02), p(a - .05, t, h + .02), p(a + .38, t, h + .02), p(a + .38, s, h + .02)], MA)
        if i:
            for t in (A[0], A[-1]): B.f([p(a, t, 0), p(b, t, 0), p(b, t, h), p(a, t, h)], 'bk')
    for s, t in zip(A, A[1:]): h = .03 + SH * 4; B.f([p(21., s, 0), p(21., t, 0), p(21., t, h + .75), p(21., s, h + .75)], 'bk'); B.f([p(20.7, s, h), p(20.7, t, h), p(20.7, t, h + .75), p(20.7, s, h + .75)], 'bk'); B.f([p(20.62, s, h + .77), p(20.62, t, h + .77), p(21.08, t, h + .77), p(21.08, s, h + .77)], MA)       # Rückwand
    for j in range(11): t = math.pi + math.pi * (j + .5) / 11; linde(B, 19.75 * math.cos(t), cy + 19.75 * math.sin(t), .03 + SH * 4, j + 300, .74)       # Lindenreihe über den Stufen
    for r_ in range(12):       # Stuhlreihen im Parkett, Blick zur Bühne
        y = -9.6 - .98 * r_
        for q in range(-17, 18): stuhl(B, q * .64, y, .03, pi / 2)
    for r_, z in ((9.3, .03), (8.3, .03), (7.3, .03), (11.6, .03 + SH), (13.7, .03 + 2 * SH)):       # hinten im Bogen, zwei Reihen auf den Stufen
        k = int(math.pi * r_ / .66)
        for j in range(k):
            t = math.pi + math.pi * (j + .5) / k; x, y = r_ * math.cos(t), cy + r_ * math.sin(t)
            if y < -21.4 or r_ > 10: stuhl(B, x, y, z, math.atan2(-6 - y, -x * .55))
    B.f([(10.5 * math.cos(t), cy + 10.5 * math.sin(t), .03) for t in np.linspace(pi, 2 * pi, n + 1)], KIES)
    X = lambda y: 17.5 - (y - YV) * .045
    for y0, y1 in zip(np.linspace(YV, YH, 11), np.linspace(YV, YH, 11)[1:]): B.f([(-X(y0), y0, Z(y0)), (X(y0), y0, Z(y0)), (X(y1), y1, Z(y1)), (-X(y1), y1, Z(y1))], KIES)
    B.wand((X(YV), YV), (-X(YV), YV), 0, 1.0, 'bk'); [B.f([(s * X(YV), YV, 0), (s * X(YH), YH, 0), (s * X(YH), YH, Z(YH)), (s * X(YV), YV, 1.)], MA) for s in (-1, 1)]
    # niedrige Hecke vor der Bühne: Mitte zurückgesetzt; dahinter die beiden Fechter auf großen Sockeln
    hecke(B, [(-6.4, YV - .1), (6.4, YV - .1), (6.4, YV - 1.1), (-6.4, YV - 1.1)], 0, 1.08); [hecke(B, [(s * 6.4, YV - 1.), (s * 17.3, YV - 1.), (s * 17.3, YV - 2.), (s * 6.4, YV - 2.)][::s], 0, 1.05) for s in (-1, 1)]
    for s in (-1, 1):
        x, y, z = s * 8., YV + .55, 1.0
        for e, a, b in ((.95, 0, .16), (.88, .16, .24), (.78, .24, 1.22), (.86, 1.22, 1.30), (.94, 1.30, 1.42)): B.kasten(x - e * 1.02, y - e * .82, z + a, 2 * e * 1.02, 2 * e * .82, b - a, WE)
        fig('e', x, y, z + 1.42, -pi / 2 if s < 0 else pi / 2, 1.12)
        plastik(B, 'figur', s * 15.6, YV + 1.2, 1.55, 1.9, (0, -1), WE); B.kasten(s * 15.6 - .4, YV + .8, 1.0, .8, .8, .55, WE)
    # Eibenkegel und Figuren im Wechsel
    for i, (y, w) in enumerate(KEG):
        for s in (-1, 1):
            kegel(B, s * w, y, Z(y) - .03, 2.35, .72, i * 7 + s + 2); y1 = y + 3.55; w1 = W(y1) + .75; z = Z(y1)
            for a, b, m in ((0, .1, .36), (.1, .2, .33), (1.08, 1.2, .38), (1.2, 1.28, .41)): B.kasten(s * w1 - m, y1 - m, z + a, 2 * m, 2 * m, b - a, WE)
            B.dreh(s * w1, y1, [(z + .2, .29), (z + .3, .25), (z + .55, .23), (z + .72, .27), (z + .8, .32), (z + 1.0, .33), (z + 1.08, .30)], WE, 8); fig('abcdba'[(i + (s > 0) * 2) % 6], s * w1, y1, z + 1.28, pi if s > 0 else 0.)
    # Linden und Heckenkulissen mit Gängen, außen durchgehende Hecke
    for i in range(12):
        y = .6 + 3.85 * i
        for s in (-1, 1): linde(B, s * (W(y) + 2.75), y, Z(y), i * 11 + s + 90)
    for i in range(12):
        y0 = -.6 + 3.85 * i; y1 = y0 + 2.75
        if y1 > YH: break
        for s in (-1, 1): a, b = W(y0) + 4.0, W(y1) + 4.0; hecke(B, [(s * a, y0), (s * (X(y0) - 2.3), y0), (s * (X(y1) - 2.3), y1), (s * b, y1)], Z, lambda y: Z(y) + 2.9)
    for s in (-1, 1): ys = np.linspace(YV + 2.6, YH - 1, 5); [hecke(B, [(s * (X(a) - 1.1), a), (s * (X(a) - .1), a), (s * (X(b) - .1), b), (s * (X(b) - 1.1), b)], Z, lambda y: Z(y) + 3.2) for a, b in zip(ys, ys[1:])]; hecke(B, [(s * 20, -20), (s * 21, -20), (s * 21, YV + 2), (s * 20, YV + 2)], 0, 3.)
    # Bühnenende: Brüstung mit zwei Figuren, Wasserglocke, dahinter Mauer mit Bögen, zwei Treppen und Becken
    zh = Z(YH); xh = X(YH)
    for s in (-1, 1): B.balustrade([(s * .95, YH - .25), (s * 4.2, YH - .25)], zh, 1.0, MA, .3, False); B.kasten(s * .95 - .42, YH - .62, zh, .84, .74, 1.18, MA); fig('ac'[s > 0], s * .95, YH - .25, zh + 1.18, -pi / 2)
    B.dreh(0, YH + .9, [(1.6, .75), (2.05, .8), (2.2, .72), (2.2, .1), (2.75, .08)], MA); B.dreh(0, YH + .9, [(2.3, .62), (2.55, .60), (2.8, .5), (2.98, .28), (3.04, .04)], 'hex:9fc4d6')
    H = [oeff(xh - 4.2 + u, .25, w, h, 'b') for u, w, h in ((1.9, 1.3, 1.6), (4.2, 1.7, 1.85), (6.5, 1.3, 1.6))]; B.loch((-xh, YH), (xh, YH), 0, [(0, 0), (2 * xh, 0), (2 * xh, zh), (0, zh)], H, .7, MA) if False else B.wand((-xh, YH), (xh, YH), 0, zh, MA, [auf(xh + u, .25, w, h, 'dark', 'b') + bogen(xh + u, .25, w, h, .14) for u, w, h in ((-2.4, 1.2, 1.6), (0, 1.6, 1.85), (2.4, 1.2, 1.6))] + [ges(zh - .15)])
    for s in (-1, 1):
        for i in range(14): a = 4.3 + .36 * i; B.kasten(s * a if s > 0 else -a - .36, YH, 0, .36, 1.7, zh - zh / 14 * (i + .0) - .001, MA)
        p, q = (s * 4.2, YH + 1.7, zh), (s * 9.35, YH + 1.7, .15); B.leiste([(*p[:2], p[2] + .95), (*q[:2], q[2] + .95)], .3, .14, MA); B.kasten(q[0] - .25, q[1] - .25, 0, .5, .5, 1.3, MA); B.kasten(p[0] - .25, p[1] - .25, 0, .5, .5, zh + 1.1, MA)
        for i in range(13): t = (i + .5) / 13; x, z = p[0] + (q[0] - p[0]) * t, p[2] + (q[2] - p[2]) * t; B.dreh(x, p[1], [(z, .05), (z + .3, .1), (z + .6, .055), (z + .9, .06)], MA, 6)
    B.dreh(0, YH + 2.6, [(0, 3.3), (.35, 3.3), (.38, 3.05), (.2, 3.0)], MA); B.dreh(0, YH + 2.6, [(.24, 3.02), (.25, .02)], 'hex:27485a')

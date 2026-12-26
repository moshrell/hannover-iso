# Struckmeyersche Mühle (Erdholländer, 1878, ohne Flügel): Maße OSM und LGLN (DOM1), Form nach Fotos (Wikimedia Commons), Zustand nach der Restaurierung (Foto September 2026). x = Stirnseite der Haube (Ostnordost)
# Fenster: Türseite, Stirnseite und Gegenseite je eine Achse mit drei Öffnungen belegt; vierte Seite nur unten (dort steht auf den Fotos Gebüsch davor)
from modell import *
from modell import _bo
import shapely
BLICK = .9; KIRCHE = 0
H, D, FU, E, BR = 'sd', 'hex:4a4946', 'hrw', 'hex:211d1d', 'hex:3a322a'       # Gewände, Dachbahn, Fugenmörtel
STEIN = ('hex:a8957a', 'hex:98866b', 'hex:b5a07a', 'hex:8a7c67', 'hex:a08a62', 'hex:7d7466', 'sd', 'hex:b0a28a', 'sd')
RP = [(0, 4.85), (1.5, 4.82), (3., 4.67), (4., 4.45), (5., 4.2), (6.5, 3.85), (7.5, 3.64), (8.5, 3.46), (9.4, 3.4)]
R = lambda z: float(np.interp(z, *zip(*RP)))       # Turmradius: unten fast senkrecht, darüber geböscht
RM = 4.3; TA = -math.radians(85)
OEF = [(TA, .06, 1.2, 2.85, 1), (TA, 4.5, .7, .98, 0), (TA, 7.15, .52, .58, 0)] + [(a, z, w, h, 0) for a in (math.radians(5), pi) for z, w, h in ((1.5, .72, 1.), (4.5, .7, .98), (7.15, .52, .58))] + [(pi / 2, 1.5, .72, 1., 0)]
def umriss(w, h):       # Öffnung mit flachem Stichbogen; die kleinen oben gerade
    if h < .7: return [(-w / 2, 0), (w / 2, 0), (w / 2, h), (0, h), (-w / 2, h)]
    k = 6; f = w * .1; return [(-w / 2, 0), (w / 2, 0)] + [(w / 2 * math.cos(pi * i / k), h - f + f * math.sin(pi * i / k)) for i in range(k + 1)]
def auf_turm(u, z, e=0.): a = u / RM; r = R(z) + e; return (r * math.cos(a), r * math.sin(a), z)
def mauer(B):       # Bruchstein mit breiten hellen Fugen: eine geschlossene Haut, jeder Stein steht 2 cm vor dem Mörtel
    P = 2 * pi * RM; u0 = math.radians(-220) * RM; rn = np.random.default_rng(3); ZO = 8.52; mitte = lambda a: ((a * RM - u0) % P) + u0
    loecher = [sg.Polygon([(mitte(a) + RM * math.asin(x / R(z + y)), z + y) for x, y in umriss(w, h)]).buffer(0) for a, z, w, h, t in OEF]; L = so.unary_union(loecher); quader = []
    for a, z, w, h, t in OEF:       # größere Eckquader neben den Öffnungen, Sturz aus einem Stück
        m = mitte(a); k = RM / R(z + h / 2); b = w / 2 * k; n = max(2, round(h / .36)); dz = h / n
        for i in range(n):
            for s in (-1, 1): q = (.5 if (i + (s > 0)) % 2 else .33) * (.8 if h < .7 else 1); quader.append(sg.box(*sorted((m + s * (b - .06), m + s * (b + q)))[:1], z + i * dz, sorted((m + s * (b - .06), m + s * (b + q)))[1], z + (i + 1) * dz))
        if h < .7: quader.append(sg.box(m - b - .24, z + h - .06, m + b + .24, z + h + .24))
        else:
            for i in range(5): x0, x1 = m - b - .08 + (2 * b + .16) * i / 5, m - b - .08 + (2 * b + .16) * (i + 1) / 5; quader.append(sg.box(x0, z + h - .1, x1, z + h + .27))
    frei = so.unary_union([L] + quader); S = []; z = .14; ZS = 1.5
    while z < ZO + .3:
        hz = rn.uniform(.21, .32) if z > 1.2 else rn.uniform(.3, .4); u = u0 + rn.uniform(0, .4); e = 0
        while u < u0 + P - .16: b = rn.uniform(.28, .70) * (1.25 if z < 1.2 else 1); S.append((u + b / 2, z + rn.uniform(-.07, .07))); u += b
        z += hz
    S = [p for p in S if not frei.buffer(-.02).contains(sg.Point(p))]; n = len(S); A = np.array([(u + k * P, z * ZS) for k in (-1, 0, 1) for u, z in S]); vor = shapely.voronoi_polygons(shapely.MultiPoint(A), extend_to=sg.box(u0 - P, -2, u0 + 2 * P, 16), ordered=True); band = sg.box(u0 - P, -.04, u0 + 2 * P, ZO); zellen = [(shapely.affinity.scale(g, 1, 1 / ZS, origin=(0, 0)).intersection(band), 0) for g in list(vor.geoms)[n:2 * n]]
    um = [so.unary_union([shapely.affinity.translate(frei, d) for d in (-P, 0, P)])]; G = []
    for g, _ in zellen: G.append(g.difference(um[0]))
    belegt = L
    for q in quader: r = q.difference(belegt); belegt = belegt.union(q); G.append(r)
    T_ = [p for g in G for p in (g.geoms if hasattr(g, 'geoms') else [g]) if p.geom_type == 'Polygon' and p.area > .0006]
    for p in shapely.coverage_simplify(T_, .014, simplify_boundary=False): stein(B, p, rn)
    nx = 34; nz = 11       # durchgehende Mörtelschicht 2,5 cm dahinter: auch an den Stößen verschieden geteilter Kanten kein Blick nach innen
    for i in range(nx):
        for j in range(nz):
            g = sg.box(u0 + P * i / nx, -.04 + (ZO + .04) * j / nz, u0 + P * (i + 1) / nx, -.04 + (ZO + .04) * (j + 1) / nz).difference(L)
            for q in (g.geoms if hasattr(g, 'geoms') else [g]):
                if q.geom_type == 'Polygon' and q.area > 1e-4:
                    for T in shapely.constrained_delaunay_triangles(q).geoms: C = list(sg.polygon.orient(T, 1.).exterior.coords)[:3]; B.net.grid([tuple(B.T(auf_turm(u, z, -.025))) for u, z in C], [(2, 1, 0)], FU, [tuple(c) for c in C])
def stein(B, p, rn):       # Mörtel steigt vom Zellrand (Fugenmitte) zum Stein an: benachbarte Zellen teilen sich den Rand, es gibt weder Spalt noch doppelte Fläche
    p = sg.polygon.orient(sg.Polygon(p.exterior), 1.); m = STEIN[int(rn.integers(len(STEIN)))]; C = [np.array(c) for c in list(p.exterior.coords)[:-1]]; n = len(C); o = rn.uniform(.012, .028); I = []
    for k in range(n):
        a, b, c = C[k - 1], C[k], C[(k + 1) % n]; u, v = (b - a) / np.linalg.norm(b - a), (c - b) / np.linalg.norm(c - b); n0, n1 = np.array([-u[1], u[0]]), np.array([-v[1], v[0]]); g = n0 + n1; I.append(b + g * min(.034 / max(1 + n0 @ n1, .35), .07))
    G = sg.Polygon(I); T3 = lambda T, e, mat: B.net.grid([tuple(B.T(auf_turm(u, z, e))) for u, z in T], [(2, 1, 0)], mat, [tuple(c) for c in T])
    ecken = lambda g: [list(sg.polygon.orient(T, 1.).exterior.coords)[:3] for T in shapely.constrained_delaunay_triangles(g).geoms]
    if not G.is_valid or not G.exterior.is_ccw or G.area < .006 or not p.contains(G):       # verwinkelte Zellen neben den Quadern: Stein als Schrumpfform, Mörtel als Ring
        G = max(getattr(p.buffer(-.034, join_style=2), 'geoms', [p.buffer(-.034, join_style=2)]), key=lambda g: g.area)
        if G.is_empty or G.area < .006: [T3(T, .004, FU) for T in ecken(p)]; return
        G = sg.Polygon(G.exterior); [T3(T, .004, FU) for g in (lambda a: getattr(a, 'geoms', [a]))(p.difference(G)) if g.geom_type == 'Polygon' for T in ecken(g)]; K = list(sg.polygon.orient(G, 1.).exterior.coords)[:-1]; I = [np.array(k) for k in K]; C = I; n = len(I)
    B.net.grid([tuple(B.T(auf_turm(*c, 0))) for c in C] + [tuple(B.T(auf_turm(*c, o))) for c in I], [(k + n, (k + 1) % n + n, (k + 1) % n, k) for k in range(n)], FU, [tuple(c) for c in C + I]); [T3(T, o, m) for T in ecken(G)]
def oeffnung(B, a, z, w, h, tuer_, lit):       # Laibung in der Mauerstärke, dunkles Eisengitter, dahinter Glas
    B.system(0, 0, a - pi / 2); U = umriss(w, h); n = len(U)
    if B.karte: B.f([(p[0], R(z + p[1]) + .05, z + p[1]) for p in U], 'wn', lit); B.system(); return      # Karte: Turm ohne Löcher, Fenster davor
    y1 = R(z + h) - (.42 if tuer_ else .32); y = lambda p: math.sqrt(max(R(z + p[1]) ** 2 - p[0] ** 2, .1))
    for p, q in zip(U, U[1:] + U[:1]): B.f([(p[0], y(p), z + p[1]), (q[0], y(q), z + q[1]), (q[0], y1 - .02, z + q[1]), (p[0], y1 - .02, z + p[1])], H)
    B.f([(p[0], y1, z + p[1]) for p in U], 'wn', lit); G = sg.Polygon(U); e = y1 + .06; nx, nz = (5, 11) if tuer_ else (4, 5) if h > .7 else (4, 4)
    for i in range(1, nx): u = -w / 2 + w * i / nx; t = max(q[1] for q in G.intersection(sg.LineString([(u, -1), (u, h + 1)])).coords); B.kasten(u - .013, e, z, .026, .026, t, E)
    for i in range(1, nz): B.kasten(-w / 2, e + .03, z + h * .97 * i / nz - .012, w, .02, .024, E)
    if tuer_:       # Rahmen, Mittelstoß und Schloss der Gittertür
        for s in (-1, 1): B.kasten(s * (w / 2 - .035) - .035, e - .02, z, .07, .07, h - .13, E)
        B.kasten(-w / 2, e - .02, z, w, .07, .07, E); B.kasten(-w / 2, e - .02, z + 1.02, w, .075, .06, E); B.kasten(w / 2 - .17, e + .02, z + .98, .1, .07, .17, E)
    B.system()
P0 = [(8.6, 4.24), (9.1, 4.25), (9.7, 4.13), (10.4, 3.78), (11.1, 3.16), (11.7, 2.36), (12.15, 1.45), (12.5, .74), (12.85, .33), (13.2, .16)]
F0 = [(8.6, 2.62), (9.1, 2.42), (9.7, 2.17), (10.3, 1.93), (10.85, 1.71), (11.3, 1.52), (11.62, 1.4), (11.72, .9), (11.76, .4), (11.78, 0.)]
def linie(K, k, m):       # Stützpunkte verfeinern (Catmull-Rom in z und Halbmesser)
    Q = np.array(K, float); r = []
    for i in range(len(Q) - 1):
        a, b, c, d = Q[max(i - 1, 0)], Q[i], Q[i + 1], Q[min(i + 2, len(Q) - 1)]
        for j in range(m): t = j / m; r.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) if k else b + (c - b) * t)
    return np.array(r + [Q[-1]])
def haube(B):
    m = 1 if B.karte else 2; P, F = linie(P0, 1, m), linie(F0, 0, m); N = len(P); X = lambda z: 4.85 - .26 * (z - 8.6); q = 6 if B.karte else 10; hn = 14 if B.karte else 24
    def seite(i, s, k):       # vom Halbkreis hinten (k = 0) zur Stirnfläche (k = 1); oben läuft der First erst flach und schwingt sich dann zur Spitze auf
        e = 1 + 1.9 * min(1, max(0, (i / (N - 1) - .35) / .3)); g = (1 - k) ** e; z = F[i][0] + (P[i][0] - F[i][0]) * g; r = P[i][1]; return np.array([X(F[i][0]) * k, s * (F[i][1] + (r - F[i][1]) * (1 - k ** 1.7)), z])
    K = [lambda i, a=pi / 2 + pi * j / hn: np.array([P[i][1] * math.cos(a), P[i][1] * math.sin(a), P[i][0]]) for j in range(hn + 1)]
    Sp = [lambda i, k=1 - j / q: seite(i, 1, k) for j in range(q)] + K + [lambda i, k=(j + 1) / q: seite(i, -1, k) for j in range(q)]; W = len(Sp)
    V = [Sp[j](i) for i in range(N) for j in range(W)]; V3 = np.array(V).reshape(N, W, 3); B.net.grid([tuple(B.T(p)) for p in V], [(i * W + j, i * W + j + 1, (i + 1) * W + j + 1, (i + 1) * W + j) for i in range(N - 1) for j in range(W - 1)], D, [(j * .4, i * .3) for i in range(N) for j in range(W)], 0, True)
    B.net.grid([tuple(B.T(V3[N - 1, j])) for j in range(W)] , [(j, j + 1, W - 2 - j, W - 1 - j) for j in range(q)] + [(q, j + 1, j) for j in range(q + 1, W - 1 - q)], D, [(0, 0)] * W)       # Scheitel und schmaler First
    def aussen(i, j):
        a, b = V3[min(i + 1, N - 1), j] - V3[max(i - 1, 0), j], V3[i, min(j + 1, W - 1)] - V3[i, max(j - 1, 0)]; n = np.cross(b, a); l = np.linalg.norm(n); n = n / l if l > 1e-6 else np.array([0, 0, 1.]); return n if n @ (V3[i, j] - [0, 0, 9.5]) > 0 else -n
    if not B.karte:       # Stöße der Dachbahnen: flache Deckstreifen, gleicher Ton etwas dunkler
        for j in [q // 2] + [q + 2 + 4 * t for t in range(6)] + [W - 1 - q // 2]:
            for i in range(N - 5):
                a, b = V3[i, j], V3[i + 1, j]; na, nb = aussen(i, j), aussen(i + 1, j); t = lambda p, n: np.cross(n, (b - a) / np.linalg.norm(b - a)) * .035
                B.f([tuple(x) for x in (a + na * .014 - t(a, na), a + na * .014 + t(a, na), b + nb * .014 + t(b, nb), b + nb * .014 - t(b, nb))], 'hex:3a3936')
    # Stirnfläche: Trapez mit gekipptem Streifen oben, Bullauge, Deckstreifen
    ST = [V3[i, 0] for i in range(N)]; SR = [V3[i, W - 1] for i in range(N)]
    for i in range(N - 1): B.f([tuple(SR[i]), tuple(ST[i]), tuple(ST[i + 1]), tuple(SR[i + 1])][:4 if i < N - 2 else 3], D)
    for S_, s in ((ST, 1), (SR, -1)): [B.leiste([tuple(a), tuple(b)], .12, .05, 'hex:3a3936', (1, s * .5, .3)) for a, b in zip(S_[:6 * m], S_[1:])]
    zp = lambda z, y, e=0.: (X(z) + e, y, z)
    for a, b in ((zp(11.18, 1.5, .02), zp(11.18, -1.5, .02)), (zp(8.7, 1.05, .02), zp(11.15, .95, .02)), (zp(8.7, -1.05, .02), zp(11.15, -.95, .02))): B.leiste([a, b], .06, .02, 'hex:3a3936', (1, 0, .26))
    z = 10.62; w = np.array([-.26, 0, 1.]); w /= np.linalg.norm(w); no = np.array([1, 0, .26]) / math.hypot(1, .26); c = np.array(zp(z, 0)); KR = lambda r, e, t: tuple(c + np.array([0, 1, 0]) * r * math.cos(t) + w * r * math.sin(t) + no * e); T = np.linspace(0, 2 * pi, 25)
    for a, b in zip(T, T[1:]):
        for r0, e0, r1, e1 in ((.37, .0, .37, .07), (.37, .07, .29, .07), (.29, .07, .29, .02)): B.f([KR(r0, e0, a), KR(r0, e0, b), KR(r1, e1, b), KR(r1, e1, a)], 'eds')
    B.f([KR(.3, .03, t) for t in T[:-1]], 'glh')
    # Traufe: Stirnbrett, Untersicht, Rinne bis an die Stirnfläche
    U = [V3[0, j] for j in range(W)]; ru = lambda p, r, z: (p[0] * (1 + r / np.linalg.norm(p[:2])), p[1] * (1 + r / np.linalg.norm(p[:2])), z)
    for a, b in zip(U, U[1:]):
        B.f([ru(a, -.03, 8.62), ru(b, -.03, 8.62), ru(b, -.03, 8.42), ru(a, -.03, 8.42)], BR); B.f([ru(a, -.03, 8.42), ru(b, -.03, 8.42), ru(b, -.13, 8.42), ru(a, -.13, 8.42)], BR); B.f([ru(a, -.13, 8.42), ru(b, -.13, 8.42), ru(b, -.13, 8.8), ru(a, -.13, 8.8)], BR)
        B.f([ru(a, -.1, 8.7), ru(b, -.1, 8.7), (0, 0, 8.78)], BR)
        k = [(.0, 8.68), (.0, 8.58), (.045, 8.525), (.105, 8.525), (.15, 8.58), (.15, 8.69), (.125, 8.69), (.125, 8.6), (.02, 8.6)]
        for (r0, z0), (r1, z1) in zip(k, k[1:]): B.f([ru(a, r0, z0), ru(b, r0, z0), ru(b, r1, z1), ru(a, r1, z1)], 'blei')
    for p, v in ((U[0], 1), (U[0], -1), (U[-1], 1), (U[-1], -1)): B.f([ru(p, r, z) for r, z in ((-.13, 8.8), (-.13, 8.42), (-.03, 8.42), (.0, 8.58), (.045, 8.525), (.105, 8.525), (.15, 8.58), (.15, 8.69), (.0, 8.69))][::v], 'blei')
    B.f([ru(U[0], -.1, 8.7), ru(U[-1], -.1, 8.7), (0, 0, 8.78)], BR)
    for y in (-2.15, 0, 2.15): B.kasten(2.2, y - .15, 8.2, 2.78 - .12 * (y != 0), .3, .36, 'holz', 'holz', 'holz')       # drei Balkenköpfe unter der Stirn
    B.kasten(3.35, -2.3, 8.22, .16, 4.6, .3, 'holz', 'holz', 'holz')
    B.dreh(0, 0, [(13.12, .2), (13.2, .19), (13.34, .1), (13.4, .09), (13.42, .13), (13.46, .13), (13.48, .15), (13.54, .21), (13.63, .245), (13.72, .22), (13.8, .13), (13.85, .02)], 'blei')
def bau(B):
    if B.karte: B.dreh(0, 0, [(z, R(z)) for z in (0, 1.5, 3., 4., 5., 6.5, 7.5, 8.52)], 'rst')
    else: mauer(B)
    B.dreh(0, 0, [(8.5, R(8.5) - .02), (8.52, R(8.5) + .015), (9.4, 3.4)], 'sd'); B.dreh(0, 0, [(-.05, 5.), (.05, 4.99), (.09, 4.9), (.1, 4.8)], 'dh')
    for a, z, w, h, t in OEF: oeffnung(B, a, z, w, h, t, .75 if t else {1.5: .6, 4.5: .7}.get(z, .4))
    haube(B); B.system(0, 0, TA - pi / 2); B.kasten(-.85, 4.6, 0, 1.7, .75, .06, H, H); B.system()
